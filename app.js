(function () {
  "use strict";
  const script = document.currentScript;
  const dataUrl = (script && script.dataset.questions) || new URL("questions.json", script.src).href;
  const root = document.getElementById("section-officer-quiz");
  if (!root) return;

  const STORAGE_KEY = "sectionOfficerQuizAttempt_v1";
  const state = { bank: [], mode: null, questions: [], index: 0, answers: {}, marked: {}, startedAt: 0, duration: 0, submitted: false, timerId: null };
  const escapeHtml = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" }[c]));
  const shuffle = (arr) => {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  };
  const partName = p => ({A:"General Awareness",B:"Aptitude Test",C:"English Language Competence"}[p] || p);
  const subjectNames = () => [...new Set(state.bank.map(q => q.subject))].sort();
  const remaining = () => Math.max(0, state.duration - Math.floor((Date.now() - state.startedAt) / 1000));
  const fmt = s => `${String(Math.floor(s/60)).padStart(2,"0")}:${String(s%60).padStart(2,"0")}`;
  const save = () => {
    if (!state.submitted && state.questions.length) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        mode:state.mode, questions:state.questions, index:state.index, answers:state.answers,
        marked:state.marked, startedAt:state.startedAt, duration:state.duration
      }));
    }
  };
  const clearSaved = () => localStorage.removeItem(STORAGE_KEY);

  root.innerHTML = `
    <div class="so-shell">
      <header class="so-header">
        <div class="so-kicker">LOK SEWA AAYOG · EXAM PREPARATION</div>
        <h1>Section Officer – First Paper</h1>
        <p>Administrative Aptitude Test · English Practice</p>
      </header>
      <div id="so-alert" class="so-alert" role="status"></div>
      <main id="so-main"><div class="so-loading">Loading question bank…</div></main>
      <footer class="so-footer">Independent learning resource. Not affiliated with or endorsed by the Public Service Commission of Nepal.</footer>
    </div>`;

  const main = root.querySelector("#so-main");
  const alertBox = root.querySelector("#so-alert");
  const alert = (msg, kind="info") => { alertBox.className = `so-alert show ${kind}`; alertBox.textContent = msg; };
  const clearAlert = () => { alertBox.className = "so-alert"; alertBox.textContent = ""; };

  function home() {
    if (state.timerId) clearInterval(state.timerId);
    state.timerId = null;
    const counts = {A:0,B:0,C:0};
    state.bank.forEach(q => counts[q.part] = (counts[q.part] || 0) + 1);
    const saved = localStorage.getItem(STORAGE_KEY);
    const partCounts = {A:0,B:0,C:0}; state.bank.forEach(q => partCounts[q.part]++);
    const canFull = partCounts.A>=50 && partCounts.B>=30 && partCounts.C>=20;
    const canRandom = partCounts.A>=25 && partCounts.B>=15 && partCounts.C>=10;
    main.innerHTML = `
      <section class="so-summary">
        <div class="so-stat"><strong>${state.bank.length}</strong><span>Questions loaded</span></div>
        <div class="so-stat"><strong>100</strong><span>Official test questions</span></div>
        <div class="so-stat"><strong>90 min</strong><span>Official test duration</span></div>
      </section>
      ${saved ? `<div class="so-resume"><div><strong>Unfinished attempt found</strong><p>You can continue your previous test on this browser.</p></div><button class="so-btn so-btn-primary" id="so-resume">Resume attempt</button><button class="so-btn so-btn-light" id="so-discard">Discard</button></div>` : ""}
      <section class="so-section">
        <div class="so-section-heading"><div><span class="so-eyebrow">CHOOSE YOUR MODE</span><h2>Start practising</h2></div></div>
        <div class="so-mode-grid">
          <button class="so-mode-card" id="so-full" ${!canFull?"disabled":""}>
            <span class="so-mode-icon">▤</span><strong>Full Mock Test</strong><span>100 questions · 90 minutes</span>
            <small>${!canFull?`Needs 50 Part A, 30 Part B and 20 Part C questions; loaded: ${partCounts.A}/${partCounts.B}/${partCounts.C}`:"Exam-style simulation"}</small>
          </button>
          <button class="so-mode-card" id="so-random" ${!canRandom?"disabled":""}>
            <span class="so-mode-icon">⤨</span><strong>Random Practice</strong><span>50 questions · 45 minutes</span><small>Balanced across all three parts</small>
          </button>
          <button class="so-mode-card" id="so-subject">
            <span class="so-mode-icon">▣</span><strong>Subject-wise Practice</strong><span>Choose a subject</span><small>Practise a focused topic</small>
          </button>
        </div>
      </section>
      <section class="so-section">
        <div class="so-section-heading"><div><span class="so-eyebrow">OFFICIAL EXAM STRUCTURE</span><h2>Paper I distribution</h2></div></div>
        <div class="so-part-list">
          <div><span class="so-part-badge">A</span><div><strong>General Awareness</strong><small>Geography, history, governance, economy, environment, science, international affairs and current affairs</small></div><b>50 marks</b></div>
          <div><span class="so-part-badge">B</span><div><strong>Aptitude Test</strong><small>Verbal, non-verbal, quantitative, analytical reasoning and data interpretation</small></div><b>30 marks</b></div>
          <div><span class="so-part-badge">C</span><div><strong>English Language Competence</strong><small>Comprehension, vocabulary and syntactic ability</small></div><b>20 marks</b></div>
        </div>
      </section>
      <div class="so-note"><strong>Scoring:</strong> +1 for a correct answer, −0.20 for an incorrect answer and 0 for an unanswered question. Answers and explanations appear after submission. The full official pattern is 100 questions in 90 minutes; the 50-question practice is a shortened exercise.</div>
      <section class="so-section"><div class="so-section-heading"><div><span class="so-eyebrow">QUESTION BANK</span><h2>Available subjects</h2></div></div>
        <div class="so-chip-list">${subjectNames().map(s=>`<span class="so-chip">${escapeHtml(s)}</span>`).join("")}</div>
      </section>`;
    clearAlert();
    main.querySelector("#so-full")?.addEventListener("click", () => start("full"));
    main.querySelector("#so-random")?.addEventListener("click", () => start("random"));
    main.querySelector("#so-subject")?.addEventListener("click", subjectPicker);
    main.querySelector("#so-resume")?.addEventListener("click", resume);
    main.querySelector("#so-discard")?.addEventListener("click", () => { clearSaved(); home(); });
  }

  function subjectPicker() {
    main.innerHTML = `<section class="so-panel"><button class="so-back" id="so-back">← Back</button><span class="so-eyebrow">FOCUSED REVISION</span><h2>Choose a subject</h2><p class="so-muted">The system will randomly select up to 20 questions from your chosen subject.</p><div class="so-subject-grid">${subjectNames().map((s,i)=>`<button class="so-subject-button" data-subject="${escapeHtml(s)}"><strong>${escapeHtml(s)}</strong><span>${state.bank.filter(q=>q.subject===s).length} questions</span></button>`).join("")}</div></section>`;
    main.querySelector("#so-back").onclick = home;
    main.querySelectorAll("[data-subject]").forEach(b => b.onclick = () => start("subject", b.dataset.subject));
  }

  function selectBalanced(count) {
    const groups = ["A","B","C"].map(p => shuffle(state.bank.filter(q=>q.part===p)));
    const targets = [Math.round(count*.5), Math.round(count*.3), count-Math.round(count*.5)-Math.round(count*.3)];
    let picked = [];
    groups.forEach((g,i)=>picked.push(...g.slice(0,targets[i])));
    if (picked.length < count) {
      const used = new Set(picked.map(q=>q.id));
      picked.push(...shuffle(state.bank.filter(q=>!used.has(q.id))).slice(0,count-picked.length));
    }
    return shuffle(picked.slice(0,count));
  }

  function start(mode, subject) {
    let selected;
    if (mode==="full") {
      const pc={A:0,B:0,C:0}; state.bank.forEach(q=>pc[q.part]++); if(pc.A<50||pc.B<30||pc.C<20) return alert("A full mock needs at least 50 General Awareness, 30 Aptitude and 20 English questions. Add the missing questions to GitHub first.","warning");
      selected = selectBalanced(100);
      state.duration = 90*60;
    } else if (mode==="random") {
      const pc={A:0,B:0,C:0}; state.bank.forEach(q=>pc[q.part]++); if(pc.A<25||pc.B<15||pc.C<10) return alert("Random practice needs at least 25 General Awareness, 15 Aptitude and 10 English questions.","warning");
      selected = selectBalanced(50);
      state.duration = 45*60;
    } else {
      selected = shuffle(state.bank.filter(q=>q.subject===subject)).slice(0,20);
      state.duration = Math.max(10, selected.length*60);
    }
    state.mode=mode; state.questions=selected.map(q=>({...q, shuffledOptions:shuffle(q.options)}));
    state.index=0; state.answers={}; state.marked={}; state.startedAt=Date.now(); state.submitted=false;
    clearAlert(); save(); renderQuestion(); runTimer();
  }

  function resume() {
    try {
      const x=JSON.parse(localStorage.getItem(STORAGE_KEY));
      if (!x || !Array.isArray(x.questions)) throw new Error("Invalid saved attempt");
      Object.assign(state,{mode:x.mode,questions:x.questions,index:x.index||0,answers:x.answers||{},marked:x.marked||{},startedAt:x.startedAt,duration:x.duration,submitted:false});
      if (remaining()<=0) return submit(true);
      renderQuestion(); runTimer();
    } catch(e) { clearSaved(); alert("The saved attempt could not be restored. Please start a new test.","warning"); home(); }
  }

  function runTimer() {
    if (state.timerId) clearInterval(state.timerId);
    state.timerId=setInterval(()=>{
      const el=root.querySelector("#so-timer");
      if(el) el.textContent=fmt(remaining());
      if(remaining()<=0) submit(true);
    },1000);
  }

  function renderQuestion() {
    const q=state.questions[state.index], n=state.questions.length;
    const answered=Object.keys(state.answers).length;
    const progress=Math.round((answered/n)*100);
    main.innerHTML=`
      <div class="so-test-top">
        <div><span class="so-eyebrow">${state.mode==="full"?"FULL MOCK TEST":state.mode==="random"?"RANDOM PRACTICE":"SUBJECT PRACTICE"}</span><h2>Question ${state.index+1} <span class="so-muted">of ${n}</span></h2></div>
        <div class="so-timer-box"><small>TIME LEFT</small><strong id="so-timer">${fmt(remaining())}</strong></div>
      </div>
      <div class="so-progress"><span style="width:${progress}%"></span></div>
      <div class="so-test-layout">
        <section class="so-question-panel">
          <div class="so-question-meta"><span>${escapeHtml(partName(q.part))}</span><span>${escapeHtml(q.subject)} · ${escapeHtml(q.difficulty)}</span></div>
          <h3>${escapeHtml(q.question)}</h3>
          <div class="so-options">${q.shuffledOptions.map(o=>`<button class="so-option ${state.answers[q.id]===o.id?"selected":""}" data-option="${escapeHtml(o.id)}"><span class="so-option-letter">${String.fromCharCode(65+q.shuffledOptions.findIndex(z=>z.id===o.id))}</span><span>${escapeHtml(o.text)}</span><span class="so-option-check">${state.answers[q.id]===o.id?"✓":""}</span></button>`).join("")}</div>
          <div class="so-question-actions"><button class="so-btn so-btn-light" id="so-clear-answer">Clear response</button><button class="so-btn so-btn-light" id="so-mark">${state.marked[q.id]?"Remove review mark":"Mark for review"}</button></div>
          <div class="so-nav"><button class="so-btn so-btn-light" id="so-prev" ${state.index===0?"disabled":""}>← Previous</button><span>${answered} answered · ${n-answered} unanswered</span><button class="so-btn so-btn-primary" id="so-next">${state.index===n-1?"Review test":"Next →"}</button></div>
        </section>
        <aside class="so-palette"><strong>Question palette</strong><p><span class="so-dot so-dot-answered"></span> Answered <span class="so-dot so-dot-marked"></span> Review</p><div class="so-palette-grid">${state.questions.map((qq,i)=>`<button class="${i===state.index?"current":""} ${state.answers[qq.id]?"answered":""} ${state.marked[qq.id]?"marked":""}" data-jump="${i}">${i+1}</button>`).join("")}</div><button class="so-btn so-btn-submit" id="so-submit">Submit test</button></aside>
      </div>`;
    main.querySelectorAll("[data-option]").forEach(b=>b.onclick=()=>{state.answers[q.id]=b.dataset.option;save();renderQuestion();});
    main.querySelector("#so-clear-answer").onclick=()=>{delete state.answers[q.id];save();renderQuestion();};
    main.querySelector("#so-mark").onclick=()=>{state.marked[q.id]=!state.marked[q.id];save();renderQuestion();};
    main.querySelector("#so-prev").onclick=()=>{state.index=Math.max(0,state.index-1);save();renderQuestion();};
    main.querySelector("#so-next").onclick=()=>{if(state.index===n-1) review();else{state.index++;save();renderQuestion();}};
    main.querySelectorAll("[data-jump]").forEach(b=>b.onclick=()=>{state.index=Number(b.dataset.jump);save();renderQuestion();});
    main.querySelector("#so-submit").onclick=review;
  }

  function review() {
    const n=state.questions.length, answered=Object.keys(state.answers).length;
    main.innerHTML=`<section class="so-panel"><span class="so-eyebrow">BEFORE YOU SUBMIT</span><h2>Review your attempt</h2><div class="so-summary"><div class="so-stat"><strong>${answered}</strong><span>Answered</span></div><div class="so-stat"><strong>${n-answered}</strong><span>Unanswered</span></div><div class="so-stat"><strong>${Object.values(state.marked).filter(Boolean).length}</strong><span>Marked for review</span></div></div><p class="so-muted">Once submitted, your answers cannot be changed. Correct answers and explanations will be displayed on the result page.</p><div class="so-review-actions"><button class="so-btn so-btn-light" id="so-return">Return to test</button><button class="so-btn so-btn-primary" id="so-confirm-submit">Confirm submission</button></div></section>`;
    main.querySelector("#so-return").onclick=renderQuestion;
    main.querySelector("#so-confirm-submit").onclick=()=>submit(false);
  }

  function submit(auto) {
    if(state.submitted) return;
    state.submitted=true;
    if(state.timerId) clearInterval(state.timerId);
    state.timerId=null; clearSaved();
    let correct=0,wrong=0,blank=0;
    state.questions.forEach(q=>{
      const chosen=state.answers[q.id];
      if(!chosen) blank++;
      else if(chosen===q.options[q.answer].id) correct++;
      else wrong++;
    });
    const score=correct-(wrong*.2), max=state.questions.length;
    const pct=Math.max(0,(score/max)*100);
    const fmtScore=(Number.isInteger(score)?score:score.toFixed(1));
    main.innerHTML=`
      <section class="so-result">
        <span class="so-eyebrow">ATTEMPT COMPLETED</span><h2>${auto?"Time is up":"Your result"}</h2>
        <div class="so-score-circle"><strong>${fmtScore}</strong><span>out of ${max}</span></div>
        <div class="so-result-grid"><div><strong>${correct}</strong><span>Correct</span></div><div><strong>${wrong}</strong><span>Incorrect</span></div><div><strong>${blank}</strong><span>Unanswered</span></div></div>
        <div class="so-score-breakdown"><span>Correct: +${correct.toFixed(1)}</span><span>Wrong: −${(wrong*.2).toFixed(1)}</span><span>Accuracy: ${max?Math.round(correct/(correct+wrong||1)*100):0}%</span></div>
        <p class="so-muted">${state.mode==="full"?"Official screening benchmark: 45/100.":`Practice score shown on a ${max}-question scale.`} Negative marking: 0.20 for each wrong answer.</p>
        <button class="so-btn so-btn-primary" id="so-home">Back to practice menu</button>
      </section>
      <section class="so-section"><div class="so-section-heading"><div><span class="so-eyebrow">LEARN FROM YOUR ATTEMPT</span><h2>Answer review</h2></div></div>
      ${state.questions.map((q,i)=>{
        const chosen=state.answers[q.id], correctId=q.options[q.answer].id, ok=chosen===correctId;
        return `<article class="so-explanation ${ok?"is-correct":chosen?"is-wrong":"is-blank"}"><div class="so-expl-head"><strong>Q${i+1}. ${escapeHtml(q.subject)}</strong><span>${ok?"Correct":chosen?"Incorrect":"Not answered"}</span></div><h3>${escapeHtml(q.question)}</h3><div class="so-expl-options">${q.shuffledOptions.map((o,j)=>`<div class="${o.id===correctId?"right-answer":o.id===chosen?"your-wrong":""}"><b>${String.fromCharCode(65+j)}.</b> ${escapeHtml(o.text)} ${o.id===correctId?"✓":""} ${o.id===chosen && !ok?"(Your answer)":""}</div>`).join("")}</div><p><strong>Explanation:</strong> ${escapeHtml(q.explanation)}</p><small>${escapeHtml(q.source||"")}</small></article>`;
      }).join("")}</section>`;
    main.querySelector("#so-home").onclick=home;
    window.scrollTo({top:root.getBoundingClientRect().top+window.scrollY-20,behavior:"smooth"});
  }

  fetch(dataUrl, {cache:"no-store"})
    .then(r=>{if(!r.ok) throw new Error("Could not load question data ("+r.status+").");return r.json();})
    .then(data=>{
      if(!data || !Array.isArray(data.questions)) throw new Error("Question data format is invalid.");
      const seen=new Set();
      state.bank=data.questions.filter(q=>q.id && !seen.has(q.id) && (seen.add(q.id),true) && Array.isArray(q.options) && q.options.length===4 && Number.isInteger(q.answer) && q.answer>=0 && q.answer<4 && q.options.every(o=>o.id && typeof o.text==="string"));
      if(!state.bank.length) throw new Error("No valid questions were found in the database.");
      home();
      if(state.bank.length<100) alert(`Starter bank loaded: ${state.bank.length} questions. Full mock tests unlock automatically when at least 100 unique questions are uploaded.`,"info");
    })
    .catch(err=>{
      main.innerHTML=`<section class="so-panel so-error"><h2>Question bank could not be loaded</h2><p>${escapeHtml(err.message)}</p><p>Check that the GitHub Pages question file is published and that the data URL in the Blogger script tag is correct.</p></section>`;
    });
})();