#!/usr/bin/env python3
"""Download short sentences from Tatoeba (CC BY 2.0 FR) for each quiz language.

Usage:
    python3 tools/fetch_tatoeba.py OUT_DIR

Writes OUT_DIR/<lang_id>.json = [[sentence, english_or_null], ...] for build_data.py.
Raw downloads are cached in OUT_DIR/raw/.
"""
import bz2
import csv
import json
import os
import random
import sys
import unicodedata
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from languages import LANGUAGES  # noqa: E402

BASE = "https://downloads.tatoeba.org/exports/per_language"
PER_LANG = 60          # sentences kept per language (build_data picks a spread of these)
csv.field_size_limit(10 ** 7)

# Our id -> Tatoeba code(s) to try, when they differ from our id.
CODES = {
    "ydd": ["yid"], "oci": ["oci"], "srd": ["srd"], "srp_cyrl": ["srp"], "srp_latn": ["srp"],
    "lav": ["lvs", "lav"], "sqi": ["sqi"], "nep": ["npi", "nep"], "fas": ["pes"], "pus": ["pus", "pbt"],
    "aze": ["aze", "azj"], "uzb": ["uzb"], "mon": ["mon", "khk"], "mon_mong": [],
    "zho_hans": ["cmn"], "zho_hant": ["cmn", "yue"], "msa": ["zsm", "msa"], "mlg": ["plt", "mlg"],
    "ara": ["ara", "arb"], "orm": ["orm", "gaz"], "zgh": ["zgh", "tzm"], "swa": ["swh", "swa"],
    "twi": ["twi", "aka"], "kon": ["kon", "kng"], "kau": ["kau", "knc"], "iku": ["iku"],
    "oji": ["oji", "ojb"], "que": ["que", "quz"], "aym": ["aym", "ayr"], "grn": ["grn", "gug"],
    "nah": ["nah", "nhn", "ngu", "nch"], "fuc": ["fuc", "fuv"], "kea": ["kea"], "tgl": ["tgl"],
    "nya": ["nya"], "kin": ["kin"], "ell": ["ell"], "hye": ["hye"],
}

# Script check: the Unicode-name prefix most letters must have.
SCRIPT_PREFIX = {
    "Latin": ("LATIN",), "Cyrillic": ("CYRILLIC",), "Greek": ("GREEK",), "Armenian": ("ARMENIAN",),
    "Georgian": ("GEORGIAN",), "Hebrew": ("HEBREW",), "Arabic": ("ARABIC",), "Thaana": ("THAANA",),
    "Devanagari": ("DEVANAGARI",), "Bengali": ("BENGALI",), "Gujarati": ("GUJARATI",),
    "Gurmukhi": ("GURMUKHI",), "Tamil": ("TAMIL",), "Kannada": ("KANNADA",), "Malayalam": ("MALAYALAM",),
    "Thai": ("THAI",), "Lao": ("LAO",), "Khmer": ("KHMER",), "Burmese": ("MYANMAR",), "Tibetan": ("TIBETAN",),
    "Hangul": ("HANGUL",), "Han (Simplified)": ("CJK",), "Han (Traditional)": ("CJK",),
    "Kanji + Kana": ("CJK", "HIRAGANA", "KATAKANA"), "Ge'ez (Ethiopic)": ("ETHIOPIC",),
    "Tifinagh": ("TIFINAGH",), "Mongolian": ("MONGOLIAN",), "Yi": ("YI",), "Cherokee": ("CHEROKEE",),
    "Canadian Syllabics": ("CANADIAN SYLLABICS",),
}

SIMP = set("这个们来说时会为国学对过还没样么经发问见关东车长门马鸟书买卖钱电话边认让请谁让开间听觉页语难欢迎热线")
TRAD = set("這個們來說時會為國學對過還沒樣麼經發問見關東車長門馬鳥書買賣錢電話邊認讓請誰開間聽覺頁語難歡迎熱線")


def script_ok(text, script):
    want = SCRIPT_PREFIX.get(script)
    letters = [c for c in text if c.isalpha()]
    if not want or not letters:
        return bool(letters)
    hits = sum(1 for c in letters if unicodedata.name(c, "").startswith(want))
    return hits / len(letters) >= 0.8


def han_variant(text):
    s = sum(c in SIMP for c in text)
    t = sum(c in TRAD for c in text)
    return "s" if s > t else "t" if t > s else None


def fetch(url, dest):
    if os.path.exists(dest):
        return dest
    try:
        urllib.request.urlretrieve(url, dest + ".part")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    os.replace(dest + ".part", dest)
    return dest


def read_tsv_bz2(path):
    with bz2.open(path, "rt", encoding="utf-8", newline="") as f:
        yield from csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
    raw = os.path.join(out, "raw")
    os.makedirs(raw, exist_ok=True)

    print("English sentences…")
    eng = {row[0]: row[2] for row in read_tsv_bz2(
        fetch(f"{BASE}/eng/eng_sentences.tsv.bz2", os.path.join(raw, "eng_sentences.tsv.bz2")))}

    rng = random.Random(42)
    for (lid, _files, name, _fam, _br, script, _c) in LANGUAGES:
        if lid == "eng":
            codes = ["eng"]
        else:
            codes = CODES.get(lid, [lid])
        rows = []
        for code in codes:
            sp = fetch(f"{BASE}/{code}/{code}_sentences.tsv.bz2", os.path.join(raw, f"{code}_sentences.tsv.bz2"))
            if not sp:
                continue
            links = {}
            if code != "eng":
                lp = fetch(f"{BASE}/{code}/{code}-eng_links.tsv.bz2", os.path.join(raw, f"{code}-eng_links.tsv.bz2"))
                if lp:
                    for r in read_tsv_bz2(lp):
                        if len(r) >= 2 and r[1] in eng:
                            links.setdefault(r[0], eng[r[1]])
            for r in read_tsv_bz2(sp):
                if len(r) < 3:
                    continue
                text = r[2].strip()
                if not script_ok(text, script):
                    continue
                if script.startswith("Han ("):
                    v = han_variant(text)
                    if v != ("s" if "Simplified" in script else "t"):
                        continue
                rows.append([text, None if code == "eng" else links.get(r[0])])
            if rows:
                break
        # Prefer sentences with an English translation, medium length, no duplicates.
        seen, uniq = set(), []
        for t, en in rows:
            if t not in seen:
                seen.add(t)
                uniq.append([t, en])
        dense = script.startswith("Han") or script == "Kanji + Kana"
        lo, hi = (6, 40) if dense else (20, 120)
        good = [x for x in uniq if lo <= len(x[0]) <= hi]
        with_en = [x for x in good if x[1]]
        pick = with_en if len(with_en) >= PER_LANG else with_en + [x for x in good if not x[1]]
        rng.shuffle(pick)
        pick = pick[:PER_LANG]
        if pick:
            with open(os.path.join(out, f"{lid}.json"), "w", encoding="utf-8") as f:
                json.dump(pick, f, ensure_ascii=False)
        print(f"{lid:10} {name:32} {len(uniq):7} sentences -> kept {len(pick)}"
              f" ({sum(1 for x in pick if x[1])} with English)")


if __name__ == "__main__":
    main()
