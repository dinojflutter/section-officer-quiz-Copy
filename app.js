/* Section Officer Paper I – practice engine v2
 * Data: data/index.json + data/units/<UNIT>.json + data/mocks/mock-NNN.json + data/past/<slug>.json
 * Embed options on the <script> tag:
 *   data-base="https://…/section-officer-quiz-Copy/"   (default: folder of this script)
 *   data-unit="A1.3"     open practice for one syllabus unit (for topic-wise Blogger posts)
 *   data-topic="Number series"   with data-unit: a practice page for one topic only (unseen questions first)
 *   data-mode="mock"     open straight to the full-mock picker
 *   data-repo="https://github.com/<user>/<repo>"   enables the "Report an error" link
 */
(function () {
  "use strict";
  const script = document.currentScript;
  const root = document.getElementById("section-officer-quiz");
  if (!root || !script) return;
  const BASE = (script.dataset.base || new URL(".", script.src).href).replace(/\/?$/, "/");
  const REPO = script.dataset.repo || "https://github.com/dinojflutter/section-officer-quiz-Copy";
  const START_UNIT = script.dataset.unit || "";
  const START_MODE = script.dataset.mode || "";
  const START_TOPIC = script.dataset.topic || "";  // with data-unit: practise one topic only, e.g. data-unit="B2.1" data-topic="Number series"
  const KEY = "soQuiz_v2_", SAVE = KEY + "attempt", LANG = KEY + "lang", STATS = KEY + "stats", HIST = KEY + "history";

  const state = { index: null, mode: null, title: "", questions: [], stimuli: {}, i: 0, answers: {}, marked: {}, startedAt: 0, duration: 0, submitted: false, timer: null };
  const cache = {};
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const store = { get: (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } }, set: (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } }, del: k => localStorage.removeItem(k) };
  const lang = "en";  // questions are shown in English only
  const fmt = s => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
  const remaining = () => Math.max(0, state.duration - Math.floor((Date.now() - state.startedAt) / 1000));
  const unitInfo = c => (state.index.units.find(u => u.code === c) || { code: c, name: c, name_np: "" });
  const PART = { A: "General Awareness", B: "Aptitude Test", C: "English Language Competence" };

  root.innerHTML = `<div class="so-shell">
    <header class="so-header"><div class="so-kicker">LOK SEWA AAYOG · EXAM PREPARATION</div><h1>Section Officer – First Paper</h1>
      <p>Administrative Aptitude Test · Online Practice</p></header>
    <div id="so-alert" class="so-alert" role="status"></div>
    <main id="so-main"><div class="so-loading">Loading question bank…</div></main>
    <footer class="so-footer">Independent learning resource. Not affiliated with or endorsed by the Public Service Commission of Nepal.</footer></div>`;
  const main = root.querySelector("#so-main"), alertBox = root.querySelector("#so-alert");
  const alert = (m, k = "info") => { alertBox.className = `so-alert show ${k}`; alertBox.textContent = m; };
  const clearAlert = () => { alertBox.className = "so-alert"; alertBox.textContent = ""; };

  async function getJSON(path) {
    const url = BASE + path + (state.index ? `?v=${state.index.version}` : `?t=${Math.floor(Date.now() / 600000)}`);
    if (cache[url]) return cache[url];
    const r = await fetch(url);
    if (!r.ok) throw new Error(`Could not load ${path} (${r.status}).`);
    return (cache[url] = await r.json());
  }

  /* ---------- text helpers ---------- */
  const bi = (en, np, cls = "") => {
    if (lang === "np" && np) return `<span class="${cls}">${esc(np)}</span>`;
    if (lang === "both" && np && np !== en) return `<span class="${cls}">${esc(en)}</span><span class="so-np ${cls}">${esc(np)}</span>`;
    return `<span class="${cls}">${esc(en)}</span>`;
  };
  const qText = q => {
    if (lang !== "both" || !q.question_np) return bi(q.question, q.question_np);
    const a = q.question.split("\n"), b = q.question_np.split("\n");
    let k = 0; while (k < a.length - 1 && k < b.length - 1 && a[a.length - 1 - k] === b[b.length - 1 - k]) k++;
    if (!k) return bi(q.question, q.question_np);
    return bi(a.slice(0, -k).join("\n"), b.slice(0, -k).join("\n")) + `<span class="so-shared">${esc(a.slice(-k).join("\n"))}</span>`;
  };
  const tableHtml = t => !t ? "" : `<div class="so-table-wrap"><table class="so-table ${t.kind === "match" ? "so-match" : ""}">${t.caption ? `<caption>${bi(t.caption, t.caption_np)}</caption>` : ""}
    <thead><tr>${t.head.map(h => `<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>${t.rows.map(r => `<tr>${r.map((c, i) => i ? `<td>${esc(c)}</td>` : `<th>${esc(c)}</th>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  const stimulusHtml = q => { const s = q.stimulus && state.stimuli[q.stimulus]; return s ? `<details class="so-passage" open><summary>Read the passage${s.title ? `: ${esc(s.title)}` : ""}</summary><p>${esc(s.text)}</p></details>` : ""; };
  const figureHtml = q => q.figure ? `<div class="so-figure">${q.figure}</div>` : "";  // trusted: SVG from our own repo, validated in CI
  const optionBody = (o, reveal) => o.svg ? `<span class="so-opt-svg">${o.svg}</span>${reveal ? `<small class="so-muted">${esc(o.text)}</small>` : ""}` : bi(o.text, o.text_np);

  /* ---------- home ---------- */
  function home() {
    stopTimer(); state.questions = []; state.submitted = false; clearAlert();
    if (START_TOPIC && START_UNIT) return topicPanel();  // topic page never leaves its topic
    const ix = state.index, saved = store.get(SAVE, null), stats = store.get(STATS, {}), hist = store.get(HIST, []);
    const parts = { A: 0, B: 0, C: 0 }; ix.units.forEach(u => parts[u.part] += u.count);
    const weak = ix.units.map(u => ({ u, s: stats[u.code] })).filter(x => x.s && x.s.n >= 10).map(x => ({ ...x, p: x.s.c / x.s.n })).sort((a, b) => a.p - b.p).slice(0, 4);
    main.innerHTML = `
      <section class="so-summary">
        <div class="so-stat"><strong>${ix.units.length}</strong><span>Syllabus units covered</span></div>
        <div class="so-stat"><strong>${ix.mocks.count}</strong><span>Full mock papers</span></div>
        <div class="so-stat"><strong>90 min</strong><span>100 MCQ · pass 45 · −0.2 per wrong</span></div>
      </section>
      ${saved ? `<div class="so-resume"><div><strong>Unfinished attempt found</strong><p>${esc(saved.title || "")} – continue where you stopped.</p></div><button class="so-btn so-btn-primary" id="so-resume">Resume</button><button class="so-btn so-btn-light" id="so-discard">Discard</button></div>` : ""}
      <section class="so-section"><div class="so-section-heading"><div><span class="so-eyebrow">CHOOSE YOUR MODE</span><h2>Start practising</h2></div></div>
        <div class="so-mode-grid">
          <button class="so-mode-card${store.get(KEY + "fullSeen", false) ? "" : " so-hint"}" id="so-full"><span class="so-mode-icon">▤</span><strong>Full Mock Test</strong><span>100 questions · 90 minutes</span><small>Follows the PSC Table of Specification</small></button>
          <button class="so-mode-card" id="so-quick"><span class="so-mode-icon">⤨</span><strong>Quick Practice</strong><span>50 questions · 45 minutes</span><small>Half-length balanced paper</small></button>
          <button class="so-mode-card" id="so-unit"><span class="so-mode-icon">▣</span><strong>Unit-wise Practice</strong><span>20 questions · ${ix.units.length} syllabus units</span><small>Target your weak areas</small></button>
          ${ix.past.length ? `<button class="so-mode-card" id="so-past"><span class="so-mode-icon">⌛</span><strong>Past Papers</strong><span>${ix.past.length} set(s)</span><small>Real PSC questions</small></button>` : ""}
        </div></section>
      ${weak.length ? `<section class="so-section"><div class="so-section-heading"><div><span class="so-eyebrow">YOUR PROGRESS ON THIS DEVICE</span><h2>Units to revise</h2></div></div>
        <div class="so-unit-list">${weak.map(w => `<button class="so-unit-row" data-unit="${w.u.code}"><b>${w.u.code}</b><span>${esc(w.u.name)}</span><em>${Math.round(w.p * 100)}% of ${w.s.n}</em></button>`).join("")}</div></section>` : ""}
      ${hist.length ? `<section class="so-section"><span class="so-eyebrow">RECENT ATTEMPTS</span><div class="so-history">${hist.slice(0, 5).map(h => `<span>${esc(h.date)} · ${esc(h.title)} · <b>${h.score}/${h.max}</b></span>`).join("")}</div></section>` : ""}
      <section class="so-section"><div class="so-section-heading"><div><span class="so-eyebrow">OFFICIAL EXAM STRUCTURE</span><h2>Paper I distribution</h2></div></div>
        <div class="so-part-list">${["A", "B", "C"].map(p => `<div><span class="so-part-badge">${p}</span><div><strong>${PART[p]}</strong><small>${ix.units.filter(u => u.part === p).map(u => `${u.name} (${u.perPaper})`).join(" · ")}</small></div><b>${ix.parts[p].questions} marks</b></div>`).join("")}</div></section>
      <div class="so-note"><strong>Scoring:</strong> +1 for a correct answer, −0.20 for a wrong answer, 0 for no answer. Part A has 60% Level I (simple) and 40% Level II (statements, match, assertion–reason, order) questions, as in the official specification.</div>`;
    on("#so-full", () => { store.set(KEY + "fullSeen", true); startRandomMock(); }); on("#so-quick", () => startMock(null, true)); on("#so-unit", () => unitPicker());
    on("#so-past", pastPicker); on("#so-resume", resume); on("#so-discard", () => { store.del(SAVE); home(); });
    main.querySelectorAll("[data-unit]").forEach(b => b.onclick = () => unitPicker(b.dataset.unit));
  }
  const on = (sel, fn) => { const el = main.querySelector(sel); if (el) el.onclick = fn; };

  // Full mock: go straight to Question 1 of a paper not yet attempted on this device
  function startRandomMock() {
    const n = state.index.mocks.count, done = new Set(store.get(KEY + "mocksDone", []));
    const left = Array.from({ length: n }, (_, i) => i + 1).filter(i => !done.has(i));
    const pick = left.length ? left : Array.from({ length: n }, (_, i) => i + 1);
    startMock(pick[Math.floor(Math.random() * pick.length)], false);
  }

  function mockPicker() {
    const n = state.index.mocks.count, done = new Set(store.get(KEY + "mocksDone", []));
    main.innerHTML = `<section class="so-panel"><button class="so-back" id="so-back">← Back</button><span class="so-eyebrow">FULL MOCK TEST</span><h2>Choose a mock paper</h2>
      <p class="so-muted">Each paper has 100 questions in the official unit-wise distribution. Ticked papers are ones you have already attempted on this device.</p>
      <div class="so-mock-grid"><button class="so-btn so-btn-primary" data-mock="0">Random unattempted paper</button>${Array.from({ length: n }, (_, k) => `<button class="${done.has(k + 1) ? "done" : ""}" data-mock="${k + 1}">${k + 1}${done.has(k + 1) ? " ✓" : ""}</button>`).join("")}</div></section>`;
    on("#so-back", home);
    main.querySelectorAll("[data-mock]").forEach(b => b.onclick = () => {
      let k = Number(b.dataset.mock);
      if (!k) { const left = Array.from({ length: n }, (_, i) => i + 1).filter(i => !done.has(i)); k = (left.length ? shuffle(left) : [1 + Math.floor(Math.random() * n)])[0]; }
      startMock(k, false);
    });
  }

  async function startMock(k, quick) {
    loading();
    try {
      k = k || 1 + Math.floor(Math.random() * state.index.mocks.count);
      const m = await getJSON(`data/mocks/mock-${String(k).padStart(3, "0")}.json`);
      let qs = m.questions;
      if (quick) {
        const byUnit = {}; qs.forEach(q => (byUnit[q.unit] = byUnit[q.unit] || []).push(q));
        qs = []; Object.entries(byUnit).forEach(([u, list]) => qs.push(...shuffle(list).slice(0, Math.ceil(list.length / 2))));
        qs = qs.slice(0, 50);
      }
      begin(quick ? "quick" : "full", quick ? "Quick Practice" : `Mock Paper ${k}`, qs, m.stimuli, quick ? 45 * 60 : 90 * 60, k);
    } catch (e) { fail(e); }
  }

  function unitPicker(preselect) {
    const ix = state.index;
    main.innerHTML = `<section class="so-panel">${START_UNIT && preselect === START_UNIT ? "" : `<button class="so-back" id="so-back">← Back</button>`}<span class="so-eyebrow">UNIT-WISE PRACTICE</span><h2>Choose a syllabus unit</h2>
      <p class="so-muted">20 random questions from the unit, 1 minute each. In Part A you can practise only Level II (statement, match, assertion, order) questions.</p>
      ${["A", "B", "C"].map(p => `<h3>Part ${p}: ${PART[p]}</h3><div class="so-subject-grid">${ix.units.filter(u => u.part === p).map(u => `
        <div class="so-subject-button ${u.code === preselect ? "pre" : ""}"><strong>${u.code} ${esc(u.name)}</strong><span>${esc(u.part === "A" ? "Level I and Level II questions" : PART[u.part])}</span>
        <div class="so-row">${u.count ? `<button class="so-btn so-btn-primary" data-go="${u.code}">Practise</button>${u.level2 >= 10 ? `<button class="so-btn so-btn-light" data-go2="${u.code}">Level II only</button>` : ""}` : `<small class="so-muted">Coming soon</small>`}</div></div>`).join("")}</div>`).join("")}</section>`;
    on("#so-back", home);
    main.querySelectorAll("[data-go]").forEach(b => b.onclick = () => startUnit(b.dataset.go, false));
    main.querySelectorAll("[data-go2]").forEach(b => b.onclick = () => startUnit(b.dataset.go2, true));
    const pre = main.querySelector(".pre"); if (pre) pre.scrollIntoView({ block: "center" });
  }

  async function startUnit(code, l2) {
    loading();
    try {
      const d = await getJSON(`data/units/${code}.json`);
      let pool = l2 ? d.questions.filter(q => q.level === 2) : d.questions;
      let picked;
      if (code === "C3.1") {  // keep passages together
        const groups = {}; pool.forEach(q => (groups[q.stimulus || q.id] = groups[q.stimulus || q.id] || []).push(q));
        picked = shuffle(Object.values(groups)).slice(0, 4).flat();
      } else {  // rotate through topics so one large topic cannot fill the whole set
        const byTopic = {}; shuffle(pool).forEach(q => (byTopic[q.topic || ""] = byTopic[q.topic || ""] || []).push(q));
        const lists = shuffle(Object.values(byTopic)); picked = [];
        for (let k = 0; picked.length < 20 && lists.some(l => l.length); k = (k + 1) % lists.length) if (lists[k].length) picked.push(lists[k].pop());
      }
      const u = unitInfo(code);
      begin("unit", `${code} ${u.name}${l2 ? " (Level II)" : ""}`, picked, d.stimuli, picked.length * 60, null);
    } catch (e) { fail(e); }
  }

  /* ---------- one-topic practice page (data-topic) ---------- */
  function topicPanel() {
    const u = unitInfo(START_UNIT), saved = store.get(SAVE, null);
    main.innerHTML = `<section class="so-panel"><span class="so-eyebrow">TOPIC PRACTICE · ${esc(u.code)} ${esc(u.name)}</span><h2>${esc(START_TOPIC)}</h2>
      <p class="so-muted">Each set gives you new questions first, with 1 minute per question, +1 for a correct answer and −0.20 for a wrong one. After you submit, every question shows the answer with a step-by-step explanation.</p>
      ${saved ? `<div class="so-resume"><div><strong>Unfinished attempt found</strong><p>${esc(saved.title || "")} – continue where you stopped.</p></div><button class="so-btn so-btn-primary" id="so-resume">Resume</button><button class="so-btn so-btn-light" id="so-discard">Discard</button></div>` : ""}
      <div class="so-row"><button class="so-btn so-btn-primary" data-n="20">Start 20 questions</button><button class="so-btn so-btn-primary" data-n="50">Start 50 questions</button></div></section>`;
    main.querySelectorAll("[data-n]").forEach(b => b.onclick = () => startTopic(Number(b.dataset.n)));
    on("#so-resume", resume); on("#so-discard", () => { store.del(SAVE); home(); });
  }

  async function startTopic(n) {
    loading();
    try {
      const slug = START_TOPIC.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
      let d;  // a dedicated page set (data/topics/<slug>.json) if it exists, else the topic's questions in the unit file
      try { d = await getJSON(`data/topics/${slug}.json`); } catch (e) { d = await getJSON(`data/units/${START_UNIT}.json`); }
      const pool = d.questions.filter(q => (q.topic || "") === START_TOPIC);
      const SEEN = KEY + "seen_" + START_UNIT + "_" + START_TOPIC;
      let seen = new Set(store.get(SEEN, []));
      let fresh = pool.filter(q => !seen.has(q.id));
      if (fresh.length < n) { seen = new Set(); fresh = pool; }  // whole topic done: start a new round
      const picked = shuffle(fresh).slice(0, n);
      picked.forEach(q => seen.add(q.id)); store.set(SEEN, [...seen]);
      begin("unit", `${START_TOPIC} – ${picked.length} questions`, picked, d.stimuli, picked.length * 60, null);
    } catch (e) { fail(e); }
  }

  function pastPicker() {
    main.innerHTML = `<section class="so-panel"><button class="so-back" id="so-back">← Back</button><span class="so-eyebrow">PAST PAPERS</span><h2>Choose a paper</h2>
      <div class="so-subject-grid">${state.index.past.map(p => `<button class="so-subject-button" data-past="${esc(p.slug)}"><strong>${esc(p.name)}</strong><span>Past paper</span></button>`).join("")}</div></section>`;
    on("#so-back", home);
    main.querySelectorAll("[data-past]").forEach(b => b.onclick = async () => {
      loading();
      try { const d = await getJSON(`data/past/${b.dataset.past}.json`); begin("past", d.name, d.questions, d.stimuli, Math.round(d.questions.length * 0.9) * 60, null); } catch (e) { fail(e); }
    });
  }

  /* ---------- attempt ---------- */
  function begin(mode, title, qs, stimuli, duration, mockNo) {
    if (!qs.length) return alert("No questions available for this selection yet.", "warning"), home();
    const order = { A: 0, B: 1, C: 2 };
    const list = mode === "unit" && qs[0].unit !== "C3.1" ? qs : qs.slice().sort((a, b) => order[a.part] - order[b.part]);
    Object.assign(state, { mode, title, mockNo, stimuli: stimuli || {}, questions: list.map(q => ({ ...q, shuffled: shuffle(q.options) })), i: 0, answers: {}, marked: {}, startedAt: Date.now(), duration, submitted: false });
    clearAlert(); save(); renderQuestion(); runTimer();
  }
  const save = () => { if (!state.submitted && state.questions.length) store.set(SAVE, { mode: state.mode, title: state.title, mockNo: state.mockNo, questions: state.questions, stimuli: state.stimuli, i: state.i, answers: state.answers, marked: state.marked, startedAt: state.startedAt, duration: state.duration }); };
  function resume() {
    const x = store.get(SAVE, null);
    if (!x || !Array.isArray(x.questions)) { store.del(SAVE); return home(); }
    Object.assign(state, x, { submitted: false });
    if (remaining() <= 0) return submit(true);
    renderQuestion(); runTimer();
  }
  const stopTimer = () => { if (state.timer) clearInterval(state.timer); state.timer = null; };
  function runTimer() {
    stopTimer();
    state.timer = setInterval(() => { const el = root.querySelector("#so-timer"); if (el) el.textContent = fmt(remaining()); if (remaining() <= 0) submit(true); }, 1000);
  }

  function renderQuestion() {
    const q = state.questions[state.i], n = state.questions.length, answered = Object.keys(state.answers).length;
    const u = unitInfo(q.unit);
    main.innerHTML = `
      <div class="so-test-top"><div><span class="so-eyebrow">${esc(state.title.toUpperCase())}</span><h2>Question ${state.i + 1} <span class="so-muted">of ${n}</span></h2></div>
        <div class="so-timer-box"><small>TIME LEFT</small><strong id="so-timer">${fmt(remaining())}</strong></div></div>
      <div class="so-progress"><span style="width:${Math.round(answered / n * 100)}%"></span></div>
      <div class="so-test-layout"><section class="so-question-panel">
        <div class="so-question-meta"><span>Part ${q.part} · ${esc(u.code)} ${esc(u.name)}</span><span>${q.level === 2 ? "Level II" : "Level I"} · ${esc(q.difficulty)}</span></div>
        ${stimulusHtml(q)}
        <h3 class="so-q">${qText(q)}</h3>${figureHtml(q)}${tableHtml(q.table)}
        <div class="so-options ${q.shuffled[0].svg ? "so-options-fig" : ""}">${q.shuffled.map((o, k) => `<button class="so-option ${state.answers[q.id] === o.id ? "selected" : ""}" data-option="${esc(o.id)}"><span class="so-option-letter">${String.fromCharCode(65 + k)}</span><span class="so-option-text">${optionBody(o, false)}</span><span class="so-option-check">${state.answers[q.id] === o.id ? "✓" : ""}</span></button>`).join("")}</div>
        <div class="so-question-actions"><button class="so-btn so-btn-light" id="so-clear">Clear response</button><button class="so-btn so-btn-light" id="so-mark">${state.marked[q.id] ? "Remove review mark" : "Mark for review"}</button></div>
        <div class="so-nav"><button class="so-btn so-btn-light" id="so-prev" ${state.i === 0 ? "disabled" : ""}>← Previous</button><span>${answered} answered · ${n - answered} left</span><button class="so-btn so-btn-primary" id="so-next">${state.i === n - 1 ? "Review test" : "Next →"}</button></div>
      </section>
      <aside class="so-palette"><strong>Question palette</strong><p><span class="so-dot so-dot-answered"></span> Answered <span class="so-dot so-dot-marked"></span> Review</p>
        <div class="so-palette-grid">${state.questions.map((qq, k) => `<button class="${k === state.i ? "current" : ""} ${state.answers[qq.id] ? "answered" : ""} ${state.marked[qq.id] ? "marked" : ""}" data-jump="${k}">${k + 1}</button>`).join("")}</div>
        <button class="so-btn so-btn-submit" id="so-submit">Submit test</button><button class="so-btn so-btn-light so-quit" id="so-quit">Quit to menu</button></aside></div>`;
    const go = k => { state.i = k; save(); renderQuestion(); };
    main.querySelectorAll("[data-option]").forEach(b => b.onclick = () => { state.answers[q.id] = b.dataset.option; save(); renderQuestion(); });
    on("#so-clear", () => { delete state.answers[q.id]; save(); renderQuestion(); });
    on("#so-mark", () => { state.marked[q.id] = !state.marked[q.id]; save(); renderQuestion(); });
    on("#so-prev", () => go(Math.max(0, state.i - 1)));
    on("#so-next", () => state.i === n - 1 ? review() : go(state.i + 1));
    main.querySelectorAll("[data-jump]").forEach(b => b.onclick = () => go(Number(b.dataset.jump)));
    on("#so-submit", review);
    on("#so-quit", () => { if (confirm("Leave this attempt? It stays saved and you can resume it from the menu.")) { stopTimer(); home(); } });
  }

  function review() {
    const n = state.questions.length, a = Object.keys(state.answers).length;
    main.innerHTML = `<section class="so-panel"><span class="so-eyebrow">BEFORE YOU SUBMIT</span><h2>Review your attempt</h2>
      <div class="so-summary"><div class="so-stat"><strong>${a}</strong><span>Answered</span></div><div class="so-stat"><strong>${n - a}</strong><span>Unanswered</span></div><div class="so-stat"><strong>${Object.values(state.marked).filter(Boolean).length}</strong><span>Marked for review</span></div></div>
      <p class="so-muted">Remember the negative marking: a wrong answer costs 0.2 marks, a blank costs nothing.</p>
      <div class="so-review-actions"><button class="so-btn so-btn-light" id="so-return">Return to test</button><button class="so-btn so-btn-primary" id="so-confirm">Confirm submission</button></div></section>`;
    on("#so-return", renderQuestion); on("#so-confirm", () => submit(false));
  }

  function submit(auto) {
    if (state.submitted) return;
    state.submitted = true; state.lastAuto = auto; stopTimer(); store.del(SAVE);
    const stats = store.get(STATS, {});
    let c = 0, w = 0;
    state.questions.forEach(q => {
      const ch = state.answers[q.id], ok = ch === q.options[q.answer].id;
      if (ch) { ok ? c++ : w++; }
      const s = stats[q.unit] = stats[q.unit] || { n: 0, c: 0 };
      if (ch) { s.n++; if (ok) s.c++; }
    });
    store.set(STATS, stats);
    const score = Math.round((c - w * 0.2) * 10) / 10;
    const hist = store.get(HIST, []); hist.unshift({ date: new Date().toISOString().slice(0, 10), title: state.title, score, max: state.questions.length }); store.set(HIST, hist.slice(0, 20));
    if (state.mode === "full" && state.mockNo) { const d = new Set(store.get(KEY + "mocksDone", [])); d.add(state.mockNo); store.set(KEY + "mocksDone", [...d]); }
    renderResult(auto);
  }

  function renderResult(auto) {
    const qs = state.questions, max = qs.length;
    let c = 0, w = 0, b = 0; const byUnit = {};
    qs.forEach(q => {
      const ch = state.answers[q.id], ok = ch === q.options[q.answer].id;
      const u = byUnit[q.unit] = byUnit[q.unit] || { n: 0, c: 0, w: 0 };
      u.n++; if (!ch) b++; else if (ok) { c++; u.c++; } else { w++; u.w++; }
    });
    const score = Math.round((c - w * 0.2) * 10) / 10;
    const full = state.mode === "full", pass = full && score >= 45;
    main.innerHTML = `<section class="so-result"><span class="so-eyebrow">ATTEMPT COMPLETED</span><h2>${auto ? "Time is up" : "Your result"}</h2>
        <div class="so-score-circle ${full ? (pass ? "pass" : "fail") : ""}"><strong>${score}</strong><span>out of ${max}</span></div>
        <div class="so-result-grid"><div><strong>${c}</strong><span>Correct</span></div><div><strong>${w}</strong><span>Wrong (−${(w * 0.2).toFixed(1)})</span></div><div><strong>${b}</strong><span>Unanswered</span></div></div>
        <p class="so-muted">${full ? (pass ? "Above the official pass mark of 45. Well done." : "Below the official pass mark of 45. Revise your weakest units below.") : `Practice score on a ${max}-question scale.`}</p>
        <button class="so-btn so-btn-primary" id="so-home">Back to practice menu</button></section>
      <section class="so-section"><span class="so-eyebrow">UNIT-WISE PERFORMANCE</span><div class="so-unit-list">${Object.entries(byUnit).sort().map(([k, v]) => `<button class="so-unit-row" data-unit="${k}"><b>${k}</b><span>${esc(unitInfo(k).name)}</span><em>${v.c}/${v.n} correct${v.w ? ` · ${v.w} wrong` : ""}</em></button>`).join("")}</div></section>
      <section class="so-section"><div class="so-section-heading"><div><span class="so-eyebrow">LEARN FROM YOUR ATTEMPT</span><h2>Answer review</h2></div></div>
      ${qs.map((q, i) => {
        const ch = state.answers[q.id], cid = q.options[q.answer].id, ok = ch === cid;
        const issue = `${REPO}/issues/new?title=${encodeURIComponent(`Error in question ${q.id}`)}&body=${encodeURIComponent(`Question ID: ${q.id}\nUnit: ${q.unit}\n\nWhat is wrong (and the correct answer with a source):\n`)}`;
        return `<article class="so-explanation ${ok ? "is-correct" : ch ? "is-wrong" : "is-blank"}"><div class="so-expl-head"><strong>Q${i + 1}. ${esc(q.unit)} · ${esc(q.topic || "")}</strong><span>${ok ? "Correct" : ch ? "Incorrect" : "Not answered"}</span></div>
          ${stimulusHtml(q).replace("<details class=\"so-passage\" open>", "<details class=\"so-passage\">")}<h3 class="so-q">${qText(q)}</h3>${figureHtml(q)}${tableHtml(q.table)}
          <div class="so-expl-options">${q.shuffled.map((o, j) => `<div class="${o.id === cid ? "right-answer" : o.id === ch ? "your-wrong" : ""}"><b>${String.fromCharCode(65 + j)}.</b> ${optionBody(o, true)} ${o.id === cid ? "✓" : ""} ${o.id === ch && !ok ? "(your answer)" : ""}</div>`).join("")}</div>
          <p><strong>Explanation:</strong> ${bi(q.explanation, q.explanation_np)}</p>
          <small class="so-muted">${esc(q.source || "")}${q.pastPaper ? ` · ${esc(q.pastPaper.exam)} ${esc(q.pastPaper.year)}` : ""} · <a href="${issue}" target="_blank" rel="noopener">Report an error</a></small></article>`;
      }).join("")}</section>`;
    on("#so-home", home);
    main.querySelectorAll("[data-unit]").forEach(x => x.onclick = () => unitPicker(x.dataset.unit));
    window.scrollTo({ top: root.getBoundingClientRect().top + window.scrollY - 20, behavior: "smooth" });
  }

  const loading = () => { main.innerHTML = `<div class="so-loading">Loading questions…</div>`; };
  const fail = e => { main.innerHTML = `<section class="so-panel so-error"><h2>Questions could not be loaded</h2><p>${esc(e.message)}</p><button class="so-btn so-btn-primary" id="so-home">Back</button></section>`; on("#so-home", home); };

  getJSON("data/index.json").then(ix => {
    state.index = ix;
    if (START_TOPIC && START_UNIT && ix.units.some(u => u.code === START_UNIT)) topicPanel();
    else if (START_UNIT && ix.units.some(u => u.code === START_UNIT)) unitPicker(START_UNIT);
    else if (START_MODE === "mock") startRandomMock();
    else home();
  }).catch(e => {
    main.innerHTML = `<section class="so-panel so-error"><h2>Question bank could not be loaded</h2><p>${esc(e.message)}</p><p>Check that GitHub Pages is published and that the script URL in the Blogger post is correct.</p></section>`;
  });
})();
