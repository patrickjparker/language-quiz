/* Language Recognition Quiz — plain JS, no build step. Data comes from data.js (window.LANG_DATA). */
(() => {
  "use strict";
  const DATA = window.LANG_DATA;
  const LANGS = DATA.languages;
  const BY_ID = Object.fromEntries(LANGS.map(l => [l.id, l]));
  const STORE_KEY = "language-quiz-v1";
  const $ = sel => document.querySelector(sel);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // ------------------------------------------------------------------ state
  const defaults = {
    selected: [], svOnly: false, similar: true, mode: "language", showName: false, statsMode: "language",
    stats: {}, confusions: {},        // "Guess the language"
    cstats: {}, cconf: {},            // "Guess the country"
  };
  let state;
  try { state = { ...defaults, ...JSON.parse(localStorage.getItem(STORE_KEY) || "{}") }; }
  catch { state = { ...defaults }; }
  state.selected = new Set(state.selected.filter(id => BY_ID[id]));
  const save = () => localStorage.setItem(STORE_KEY, JSON.stringify({ ...state, selected: [...state.selected] }));

  const visible = l => !state.svOnly || l.streetView;
  const pool = () => LANGS.filter(l => state.selected.has(l.id) && visible(l));
  const accuracy = id => { const s = state.stats[id]; return s && s.seen ? s.correct / s.seen : null; };

  // ------------------------------------------------------------------ tabs
  function show(view) {
    document.querySelectorAll(".tab").forEach(b => b.classList.toggle("active", b.dataset.view === view));
    document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === "view-" + view));
    if (view === "quiz") startQuiz();
    if (view === "stats") renderStats();
    if (view === "select") renderSelect();
  }
  document.querySelectorAll(".tab").forEach(b => b.addEventListener("click", () => show(b.dataset.view)));
  document.addEventListener("click", e => {
    const g = e.target.closest("[data-goto]");
    if (g) { e.preventDefault(); show(g.dataset.goto); }
  });

  // ------------------------------------------------------------------ selection view
  // Group: family -> branch -> languages (family order = order of first appearance in data)
  const groups = [];
  for (const l of LANGS) {
    let f = groups.find(g => g.name === l.family);
    if (!f) groups.push(f = { name: l.family, branches: [] });
    let b = f.branches.find(x => x.name === l.branch);
    if (!b) f.branches.push(b = { name: l.branch, langs: [] });
    b.langs.push(l);
  }
  const openFamilies = new Set();

  function matches(l, q) {
    if (!q) return true;
    const hay = [l.name, l.family, l.branch, l.script, ...l.countries].join(" ").toLowerCase();
    return q.split(/\s+/).every(w => hay.includes(w));
  }
  function shownLangs() {
    const q = $("#search").value.trim().toLowerCase();
    return LANGS.filter(l => visible(l) && matches(l, q));
  }

  function setBox(box, langs) {
    const n = langs.filter(l => state.selected.has(l.id)).length;
    box.checked = n > 0 && n === langs.length;
    box.indeterminate = n > 0 && n < langs.length;
  }

  function accBadge(id) {
    const a = accuracy(id);
    if (a === null) return "";
    const hue = Math.round(a * 120);
    return `<span class="acc" style="background:hsl(${hue} 60% 50% / .18)" title="${state.stats[id].correct}/${state.stats[id].seen} correct">${Math.round(a * 100)}%</span>`;
  }

  function renderSelect() {
    const shown = new Set(shownLangs().map(l => l.id));
    const searching = $("#search").value.trim() !== "";
    const root = $("#families");
    root.innerHTML = "";
    for (const f of groups) {
      const fLangs = f.branches.flatMap(b => b.langs).filter(l => shown.has(l.id));
      if (!fLangs.length) continue;
      const det = document.createElement("details");
      det.className = "family";
      det.open = searching || openFamilies.has(f.name);
      det.addEventListener("toggle", () => { if (!searching) det.open ? openFamilies.add(f.name) : openFamilies.delete(f.name); });
      const nSel = fLangs.filter(l => state.selected.has(l.id)).length;
      det.innerHTML = `<summary><input type="checkbox" class="fam-box"> ${esc(f.name)}
        <span class="count">${nSel}/${fLangs.length}</span></summary>`;
      const fBox = det.querySelector(".fam-box");
      setBox(fBox, fLangs);
      fBox.addEventListener("click", e => { e.stopPropagation(); toggleMany(fLangs, fBox.checked); });

      const showBranches = f.branches.length > 1 || f.branches[0].name !== f.name;
      for (const b of f.branches) {
        const bLangs = b.langs.filter(l => shown.has(l.id));
        if (!bLangs.length) continue;
        const wrap = document.createElement("div");
        wrap.className = "branch";
        if (showBranches) {
          const head = document.createElement("label");
          head.className = "branch-head";
          head.innerHTML = `<input type="checkbox"> ${esc(b.name)}`;
          const bBox = head.querySelector("input");
          setBox(bBox, bLangs);
          bBox.addEventListener("change", () => toggleMany(bLangs, bBox.checked));
          wrap.appendChild(head);
        }
        const grid = document.createElement("div");
        grid.className = "langs";
        for (const l of bLangs) {
          const lab = document.createElement("label");
          lab.className = "lang";
          lab.title = "Seen in: " + l.countries.join(", ");
          lab.innerHTML = `<input type="checkbox" ${state.selected.has(l.id) ? "checked" : ""}>
            <span>${esc(l.name)}${l.streetView ? " 📷" : ""}</span>
            <span class="script">${esc(l.script)}</span>${accBadge(l.id)}`;
          lab.querySelector("input").addEventListener("change", e => toggleMany([l], e.target.checked));
          grid.appendChild(lab);
        }
        wrap.appendChild(grid);
        det.appendChild(wrap);
      }
      root.appendChild(det);
    }
    if (!root.children.length) root.innerHTML = `<p class="muted">No languages match.</p>`;
    const p = pool().length;
    $("#sel-count").textContent = `${p} language${p === 1 ? "" : "s"} in quiz`;
    $("#start").disabled = p < 1;
  }

  function toggleMany(langs, on) {
    for (const l of langs) on ? state.selected.add(l.id) : state.selected.delete(l.id);
    save();
    renderSelect();
  }

  $("#search").addEventListener("input", renderSelect);
  $("#sv-only").checked = state.svOnly;
  $("#sv-only").addEventListener("change", e => { state.svOnly = e.target.checked; save(); renderSelect(); });
  $("#sel-visible").addEventListener("click", () => toggleMany(shownLangs(), true));
  $("#sel-none").addEventListener("click", () => { state.selected.clear(); save(); renderSelect(); });
  $("#start").addEventListener("click", () => show("quiz"));

  // ------------------------------------------------------------------ countries
  const base = c => c.split(" (")[0];
  const COUNTRY_LANGS = {};            // country -> languages used there (all languages, not just selected)
  const SV_COUNTRIES = new Set();
  for (const l of LANGS) {
    for (const c of l.countries) (COUNTRY_LANGS[base(c)] ||= new Set()).add(l);
    for (const c of l.svCountries) SV_COUNTRIES.add(base(c));
  }
  const ALL_COUNTRIES = Object.keys(COUNTRY_LANGS);
  const countryOk = c => !state.svOnly || SV_COUNTRIES.has(c);
  const langCountries = l => [...new Set(l.countries.map(base))];
  const eligibleCountries = l => langCountries(l).filter(countryOk);
  const regionOf = (l, country) => {
    const hit = l.countries.find(c => base(c) === country && c.includes(" ("));
    return hit ? hit.slice(hit.indexOf("(") + 1, -1) : "";
  };
  const svMark = c => SV_COUNTRIES.has(base(c)) ? " 📷" : "";

  // ------------------------------------------------------------------ quiz
  let quiz = null; // { key, pool, current, answered, score, total, streak, recent }
  const lastSample = {};
  const statsFor = mode => mode === "country" ? [state.cstats, state.cconf] : [state.stats, state.confusions];

  $("#similar").checked = state.similar;
  $("#similar").addEventListener("change", e => { state.similar = e.target.checked; save(); });
  $("#showname").checked = state.showName;
  $("#showname").addEventListener("change", e => {
    state.showName = e.target.checked; save();
    if (quiz && quiz.current) renderPrompt();
  });
  function setMode(mode) {
    state.mode = mode; save();
    document.querySelectorAll("#mode-seg button").forEach(b => b.classList.toggle("on", b.dataset.mode === mode));
    $("#showname-wrap").classList.toggle("hidden", mode !== "country");
    startQuiz();
  }
  document.querySelectorAll("#mode-seg button").forEach(b => b.addEventListener("click", () => setMode(b.dataset.mode)));

  function quizPool() {
    const p = pool();
    return state.mode === "country" ? p.filter(l => eligibleCountries(l).length) : p;
  }

  function startQuiz() {
    document.querySelectorAll("#mode-seg button").forEach(b => b.classList.toggle("on", b.dataset.mode === state.mode));
    $("#showname-wrap").classList.toggle("hidden", state.mode !== "country");
    const p = quizPool();
    const need = state.mode === "country" ? 1 : 2;
    const ok = p.length >= need;
    $("#empty-msg").textContent = need === 1 ? "Pick at least one language" : "Pick at least two languages";
    $("#quiz-empty").classList.toggle("hidden", ok);
    $("#quiz-card").classList.toggle("hidden", !ok);
    if (!ok) return;
    const key = state.mode + "|" + state.svOnly + "|" + p.map(l => l.id).sort().join(",");
    if (!quiz || quiz.key !== key) {
      quiz = { key, mode: state.mode, pool: p, score: 0, total: 0, streak: 0, recent: [] };
      nextQuestion();
    }
    updateScore();
  }

  // Weighted pick: languages you miss come up more; unseen ones are mid-weight.
  // In country mode, languages used in many countries are easy, so they come up less.
  function weight(l) {
    const [stats] = statsFor(quiz.mode);
    const s = stats[l.id] || { seen: 0, correct: 0 };
    const acc = (s.correct + 1) / (s.seen + 2);
    const w = 1 + 16 * (1 - acc) ** 2;
    return quiz.mode === "country" ? w / Math.sqrt(eligibleCountries(l).length) : w;
  }
  function weightedPick(items, w) {
    const ws = items.map(w), total = ws.reduce((a, b) => a + b, 0);
    let r = Math.random() * total;
    for (let i = 0; i < items.length; i++) { r -= ws[i]; if (r <= 0) return items[i]; }
    return items[items.length - 1];
  }
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  function pickFromTiers(candidates, tiers, n) {
    const out = [];
    for (const t of tiers) {
      const c = shuffle(candidates.filter(x => t(x) && !out.includes(x)));
      out.push(...c.slice(0, n - out.length));
      if (out.length >= n) break;
    }
    return out;
  }

  function languageDistractors(answer, n) {
    const others = quiz.pool.filter(l => l.id !== answer.id);
    if (!state.similar) return shuffle(others).slice(0, n);
    return pickFromTiers(others, [
      l => l.branch === answer.branch && l.family === answer.family,
      l => l.family === answer.family,
      l => l.script === answer.script,
      () => true,
    ], n);
  }

  // Wrong countries: never one where the language is used at all.
  function countryDistractors(answer, n) {
    const used = new Set(langCountries(answer));
    const cands = ALL_COUNTRIES.filter(c => !used.has(c) && countryOk(c));
    if (!state.similar) return shuffle(cands).slice(0, n);
    const langsIn = c => [...COUNTRY_LANGS[c]];
    return pickFromTiers(cands, [
      c => langsIn(c).some(l => l.family === answer.family && l.branch === answer.branch),
      c => langsIn(c).some(l => l.family === answer.family),
      c => langsIn(c).some(l => l.script === answer.script),
      () => true,
    ], n);
  }

  function nextQuestion() {
    const avoid = quiz.recent.slice(-Math.min(3, quiz.pool.length - 1));
    const cands = quiz.pool.filter(l => !avoid.includes(l.id));
    const answer = weightedPick(cands.length ? cands : quiz.pool, weight);
    quiz.recent.push(answer.id);

    let idx;
    do { idx = Math.floor(Math.random() * answer.samples.length); }
    while (answer.samples.length > 1 && idx === lastSample[answer.id]);
    lastSample[answer.id] = idx;

    let options, correct;
    if (quiz.mode === "country") {
      const right = shuffle(eligibleCountries(answer))[0];
      options = shuffle([right, ...countryDistractors(answer, 3)]).map(c => ({ id: c, label: c + svMark(c) }));
      correct = new Set(langCountries(answer));
    } else {
      const langs = shuffle([answer, ...languageDistractors(answer, Math.min(3, quiz.pool.length - 1))]);
      options = langs.map(l => ({ id: l.id, label: l.name }));
      correct = new Set([answer.id]);
    }
    quiz.current = { answer, sample: answer.samples[idx], options, correct };
    quiz.answered = false;

    renderPrompt();
    const sEl = $("#sample");
    sEl.textContent = quiz.current.sample.t;
    sEl.classList.toggle("vertical", answer.script === "Mongolian");
    const box = $("#options");
    box.innerHTML = "";
    options.forEach((o, i) => {
      const b = document.createElement("button");
      b.className = "opt";
      b.innerHTML = `<span class="key">${i + 1}</span> ${esc(o.label)}`;
      b.addEventListener("click", () => answerWith(o));
      box.appendChild(b);
    });
    $("#feedback").classList.add("hidden");
    $("#next").classList.add("hidden");
    $("#pool-info").textContent = `${quiz.pool.length} language${quiz.pool.length === 1 ? "" : "s"} in pool`;
  }

  function renderPrompt() {
    const a = quiz.current.answer;
    $("#prompt").innerHTML = quiz.mode === "country"
      ? (state.showName && !quiz.answered
          ? `Where would you see this <b>${esc(a.name)}</b> text?`
          : `Which country would you see this in?`)
      : `Which language is this?`;
  }

  function englishLine(sample) {
    let en = "";
    if (sample.en) en = sample.en;
    else if (sample.a && DATA.english[sample.a]) {
      const paras = DATA.english[sample.a];
      en = paras[sample.p] || paras[0];
    }
    return en
      ? `<p class="en">“${esc(en)}”${sample.a ? ` <span class="muted small">— UDHR Article ${sample.a}${sample.cut ? " (full paragraph; the sample is an excerpt)" : ""}</span>` : ""}</p>`
      : `<p class="muted small">No English reference for this sample.</p>`;
  }

  function answerWith(choice) {
    if (quiz.answered) return;
    quiz.answered = true;
    const { answer, sample, options, correct } = quiz.current;
    const right = correct.has(choice.id);

    quiz.total++;
    if (right) { quiz.score++; quiz.streak++; } else quiz.streak = 0;
    const [stats, conf] = statsFor(quiz.mode);
    const s = stats[answer.id] || (stats[answer.id] = { seen: 0, correct: 0 });
    s.seen++; if (right) s.correct++;
    if (!right) {
      const k = answer.id + ">" + choice.id;
      conf[k] = (conf[k] || 0) + 1;
    }
    save();

    [...$("#options").children].forEach((b, i) => {
      b.disabled = true;
      if (correct.has(options[i].id)) b.classList.add("correct");
      else if (options[i].id === choice.id) b.classList.add("wrong");
    });

    const countries = answer.countries.map(c => esc(c) + svMark(c)).join(", ");
    let html;
    if (quiz.mode === "country") {
      const rightOpt = options.find(o => correct.has(o.id));
      const region = regionOf(answer, rightOpt.id);
      const picked = right ? "" : (() => {
        const there = [...COUNTRY_LANGS[choice.id]].map(l => l.name);
        return `<p class="muted">${esc(answer.name)} isn't used in <b>${esc(choice.id)}</b>. There you'd see ${esc(there.slice(0, 5).join(", "))}${there.length > 5 ? "…" : ""}.</p>`;
      })();
      html = `
        <div class="verdict ${right ? "good" : "bad"}">${right ? "✓ Correct" : "✗ Not quite"} — ${esc(rightOpt.id)}${region ? ` <span class="muted">(${esc(region)})</span>` : ""}</div>
        <p>The language is <b>${esc(answer.name)}</b> · ${esc(answer.family)} › ${esc(answer.branch)} · ${esc(answer.script)} script</p>
        <p><b>Used in:</b> ${countries}</p>
        ${picked}`;
    } else {
      const ch = BY_ID[choice.id];
      html = `
        <div class="verdict ${right ? "good" : "bad"}">${right ? "✓ Correct" : "✗ Not quite"} — ${esc(answer.name)}</div>
        <p>${esc(answer.family)} › ${esc(answer.branch)} · <b>Script:</b> ${esc(answer.script)}</p>
        <p><b>Seen in:</b> ${countries}</p>
        ${right ? "" : `<p class="muted">You picked <b>${esc(ch.name)}</b> (${esc(ch.family)} › ${esc(ch.branch)}, seen in ${esc(ch.countries.slice(0, 4).join(", "))}${ch.countries.length > 4 ? "…" : ""}).</p>`}`;
    }
    const fb = $("#feedback");
    fb.innerHTML = html + englishLine(sample);
    fb.classList.remove("hidden");
    renderPrompt();
    $("#next").classList.remove("hidden");
    $("#next").focus();
    updateScore();
  }

  function updateScore() {
    if (!quiz) return;
    const pct = quiz.total ? ` (${Math.round(100 * quiz.score / quiz.total)}%)` : "";
    $("#score").textContent = `${quiz.score} / ${quiz.total}${pct}`;
    $("#streak").textContent = quiz.streak >= 3 ? `🔥 ${quiz.streak} in a row` : "";
  }

  $("#next").addEventListener("click", nextQuestion);
  document.addEventListener("keydown", e => {
    if (!$("#view-quiz").classList.contains("active") || !quiz || e.target.matches("input[type=search]")) return;
    if (e.key === " " && e.target.matches("input, button")) return;  // let space toggle/click as usual
    if (!quiz.answered && /^[1-4]$/.test(e.key)) {
      const opt = quiz.current.options[+e.key - 1];
      if (opt) answerWith(opt);
    } else if (quiz.answered && (e.key === "Enter" || e.key === " ")) {
      e.preventDefault();
      nextQuestion();
    }
  });

  // ------------------------------------------------------------------ stats
  function renderStats() {
    const mode = state.statsMode;
    document.querySelectorAll("#stats-seg button").forEach(b => b.classList.toggle("on", b.dataset.mode === mode));
    $("#conf-head").textContent = mode === "country" ? "You guessed (country)" : "You guessed";
    const [stats, confusions] = statsFor(mode);
    const rows = Object.entries(stats)
      .filter(([id, s]) => BY_ID[id] && s.seen)
      .sort((a, b) => a[1].correct / a[1].seen - b[1].correct / b[1].seen || b[1].seen - a[1].seen);
    $("#stats-table tbody").innerHTML = rows.length ? rows.map(([id, s]) => {
      const a = s.correct / s.seen;
      return `<tr><td>${esc(BY_ID[id].name)}</td><td>${s.seen}</td>
        <td><span class="bar" style="width:${Math.max(2, a * 80)}px;background:hsl(${a * 120} 60% 45%)"></span>${Math.round(a * 100)}% <span class="muted small">(${s.correct}/${s.seen})</span></td></tr>`;
    }).join("") : `<tr><td colspan="3" class="muted">No answers yet.</td></tr>`;

    const conf = Object.entries(confusions)
      .map(([k, n]) => {
        const [a, b] = k.split(">");
        return { a: BY_ID[a], b: mode === "country" ? b : BY_ID[b] && BY_ID[b].name, n };
      })
      .filter(x => x.a && x.b).sort((x, y) => y.n - x.n).slice(0, 25);
    $("#confusion-table tbody").innerHTML = conf.length
      ? conf.map(x => `<tr><td>${esc(x.a.name)}</td><td>${esc(x.b)}</td><td>${x.n}</td></tr>`).join("")
      : `<tr><td colspan="3" class="muted">No mistakes yet.</td></tr>`;
  }
  document.querySelectorAll("#stats-seg button").forEach(b => b.addEventListener("click", () => {
    state.statsMode = b.dataset.mode; save(); renderStats();
  }));
  $("#reset-stats").addEventListener("click", () => {
    const label = state.statsMode === "country" ? "Guess the country" : "Guess the language";
    if (!confirm(`Reset all "${label}" stats?`)) return;
    if (state.statsMode === "country") { state.cstats = {}; state.cconf = {}; }
    else { state.stats = {}; state.confusions = {}; }
    save(); renderStats();
  });

  // ------------------------------------------------------------------ boot
  if (!state.selected.size) openFamilies.add("Indo-European");
  renderSelect();
})();
