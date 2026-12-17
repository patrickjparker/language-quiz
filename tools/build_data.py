#!/usr/bin/env python3
"""Build data.js for the language quiz from the UDHR corpus.

Usage:
    python3 tools/build_data.py path/to/udhr2  [path/to/tatoeba_dir]

udhr2 is the NLTK "udhr2" corpus (Universal Declaration of Human Rights in ~380
languages, plain-text Unicode), downloadable from:
    https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/udhr2.zip

Optional tatoeba_dir: a folder with per-language Tatoeba exports
(<iso3>_sentences.tsv) to mix short everyday sentences in. See README.
"""
import collections
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from languages import LANGUAGES, STREET_VIEW_COUNTRIES  # noqa: E402

MAX_SAMPLES = 40
SPLIT = re.compile(r"[\s፡]+")
DENSE_SCRIPTS = {"Han (Simplified)", "Han (Traditional)", "Kanji + Kana"}
SENT_END = re.compile(r"(?<=[.!?;।॥۔።။។჻。！？；])\s*")


# ---------------------------------------------------------------- parsing UDHR
ROMAN = {v: i + 1 for i, v in enumerate(
    "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX "
    "XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX".split())}


def _digits(s):
    for w in SPLIT.split(s):
        if w.strip(".:()") in ROMAN:
            return ROMAN[w.strip(".:()")]
    out = ""
    for ch in s:
        d = unicodedata.digit(ch, None)
        if d is not None:
            out += str(d)
        elif out:
            break
    return int(out) if out else None


def _lines(path):
    with open(path, encoding="utf-8") as f:
        return [l.strip() for l in f.read().split("\n")[1:] if l.strip()]


def _is_short(l):
    return len(l) <= 40 and len(SPLIT.split(l)) <= 5


def _by_number(L):
    arts, cur, last = {}, None, 0
    for l in L:
        n = _digits(l) if (len(l) <= 60 and len(SPLIT.split(l)) <= 8) else None
        if n and last < n <= last + 3 and n <= 30:
            cur = last = n
            arts[n] = []
            continue
        if cur:
            arts[cur].append(l)
    return {k: v for k, v in arts.items() if v}


def _keys(l):
    w = [x for x in SPLIT.split(l) if x]
    if not w:
        return []
    if len(w) == 1:
        return [("first", w[0][:1]), ("last", w[0][-1:])]
    return [("first", w[0].lower()), ("last", w[-1].lower().rstrip(".:"))]


def _by_keyword(L):
    c = collections.Counter(k for l in L if _is_short(l) for k in set(_keys(l)))
    if not c:
        return {}
    best, n = c.most_common(1)[0]
    if n < 20:
        return {}
    arts, cur = {}, 0
    for l in L:
        if _is_short(l) and best in _keys(l):
            cur += 1
            arts[cur] = []
            continue
        if 0 < cur <= 30:
            arts[cur].append(l)
    return {k: v for k, v in arts.items() if v and k <= 30}


ENG_LENS = {}  # article -> length of the English text, used to check alignment


def _corr(xs, ys):
    n = len(xs)
    if n < 5:
        return -1
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sx = sum((x - mx) ** 2 for x in xs) ** 0.5
    sy = sum((y - my) ** 2 for y in ys) ** 0.5
    return sxy / (sx * sy) if sx and sy else -1


def _realign(arts):
    """Shift article numbers if lengths correlate better with English that way."""
    if not ENG_LENS:
        return arts
    best, best_c = 0, -2
    for shift in (-2, -1, 0, 1, 2):
        keys = [a for a in arts if (a + shift) in ENG_LENS]
        c = _corr([sum(map(len, arts[a])) for a in keys], [ENG_LENS[a + shift] for a in keys])
        if c > best_c + (0.05 if shift else 0):
            best, best_c = shift, c
    return {a + best: v for a, v in arts.items() if 1 <= a + best <= 30}


def parse_udhr(path):
    """Return ({article_no: [paragraphs]}, aligned) for a UDHR file."""
    L = _lines(path)
    best = max((fn(L) for fn in (_by_number, _by_keyword)), key=len)
    if len(best) >= 20:
        arts = _realign(best)
        ks = [a for a in arts if a in ENG_LENS]
        c = _corr([sum(map(len, arts[a])) for a in ks], [ENG_LENS[a] for a in ks])
        if not ENG_LENS or c >= 0.6:  # otherwise alignment is doubtful: drop English refs
            return arts, True
    if len(L) <= 3:  # file only contains Article 1
        return {1: [s for l in L if not _is_short(l) for s in SENT_END.split(l) if s.strip()]}, "a1"
    # Fallback: unaligned paragraphs (no English reference available).
    paras = [l for l in L if not _is_short(l)]
    if len(paras) < 5:  # a single long paragraph: split it into sentences
        paras = [s for l in paras for s in SENT_END.split(l) if s.strip()]
    return {0: paras}, False


# ---------------------------------------------------------------- samples
def clean(text):
    text = re.sub(r"^\(?[0-9a-z]{1,2}[.)]\s+", "", text)  # "1. ", "(a) "
    return re.sub(r"\s+", " ", text).strip()


def snippet(text, dense):
    hi = 80 if dense else 220
    lo = 8 if dense else 25
    if len(text) <= hi:
        return text, False
    # first sentence(s) that fit
    out = ""
    for part in SENT_END.split(text):
        if not part:
            continue
        cand = (out + " " + part).strip() if out and not dense else out + part
        if len(cand) > hi:
            break
        out = cand
    if len(out) >= lo:
        return out, True
    cut = text[:hi]
    if not dense and " " in cut:
        cut = cut[: cut.rfind(" ")]
    return cut.rstrip(",;:、，") + "…", True


def spread(items, n):
    if len(items) <= n:
        return items
    step = len(items) / n
    return [items[int(i * step)] for i in range(n)]


def udhr_samples(udhr_dir, files, dense):
    per_file = []
    for f in files:
        arts, aligned = parse_udhr(os.path.join(udhr_dir, f + ".txt"))
        items = []
        for a in sorted(arts):
            for p, para in enumerate(arts[a]):
                t = clean(para)
                if len(t) < (6 if dense else 20):
                    continue
                s, cut = snippet(t, dense)
                item = {"t": s, "src": "udhr"}
                if aligned == "a1":
                    item["a"], item["p"] = 1, 0
                elif aligned:
                    item["a"], item["p"] = a, p
                if cut:
                    item["cut"] = 1
                items.append(item)
        per_file.append(items)
    # interleave merged files (e.g. Portugal + Brazil Portuguese)
    merged, seen = [], set()
    for group in zip(*[iter_pad(x) for x in per_file]) if len(per_file) > 1 else [[i] for i in per_file[0]]:
        for it in group:
            if it and it["t"] not in seen:
                seen.add(it["t"])
                merged.append(it)
    return merged


def iter_pad(lst, n=200):
    return list(lst) + [None] * (n - len(lst))


def tatoeba_samples(tdir, lang_id, dense, limit=25):
    """Short everyday sentences from Tatoeba (optional)."""
    if not tdir:
        return []
    path = os.path.join(tdir, f"{lang_id}.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)  # [[text, english_or_null], ...]
    out = []
    for text, en in rows:
        if len(text) < (4 if dense else 15) or len(text) > (60 if dense else 160):
            continue
        item = {"t": text, "src": "tatoeba"}
        if en:
            item["en"] = en
        out.append(item)
    return spread(out, limit)


# ---------------------------------------------------------------- main
def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    udhr_dir = sys.argv[1]
    tdir = sys.argv[2] if len(sys.argv) > 2 else None

    eng, _ = parse_udhr(os.path.join(udhr_dir, "eng.txt"))
    ENG_LENS.update({a: sum(map(len, ps)) for a, ps in eng.items()})
    english = {str(a): [clean(p) for p in ps] for a, ps in eng.items()}

    langs, report = [], []
    for (lid, files, name, family, branch, script, countries) in LANGUAGES:
        dense = script in DENSE_SCRIPTS
        tat = tatoeba_samples(tdir, lid, dense)
        ud = udhr_samples(udhr_dir, files, dense)
        samples = tat + spread(ud, MAX_SAMPLES - len(tat))
        if not samples:
            report.append(f"  !! {lid}: no samples, skipped")
            continue
        sv_countries = [c for c in countries if c.split(" (")[0] in STREET_VIEW_COUNTRIES]
        langs.append({
            "id": lid, "name": name, "family": family, "branch": branch, "script": script,
            "countries": countries, "svCountries": sv_countries, "streetView": bool(sv_countries),
            "samples": samples,
        })
        if len(samples) < 10:
            report.append(f"  {lid}: only {len(samples)} samples")

    data = {
        "source": "UDHR texts via the NLTK udhr2 corpus" + (" + Tatoeba (CC BY 2.0 FR)" if tdir else ""),
        "english": english,
        "languages": langs,
    }
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data.js")
    with open(out, "w", encoding="utf-8") as f:
        f.write("// Generated by tools/build_data.py -- do not edit by hand.\n")
        f.write("window.LANG_DATA = ")
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    print(f"Wrote {out}: {len(langs)} languages, "
          f"{sum(len(l['samples']) for l in langs)} samples, "
          f"{sum(l['streetView'] for l in langs)} in Street View countries")
    print("\n".join(report))


if __name__ == "__main__":
    main()
