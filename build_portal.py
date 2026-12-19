#!/usr/bin/env python3
"""
build_portal.py — Software Design Patterns (Labs 1–7) Quiz & Code Trainer
Covers:
  Lab 1 (Foundation): OOP 4 Pillars, Abstract Class vs Interface
  Lab 2 (SOLID & Creational): SOLID Principles, Singleton, Prototype
  Lab 3 (Creational & Proxy): Factory Method, Abstract Factory, Builder, Proxy
  Lab 4 (Structural): Decorator, Facade, Adapter
  Lab 5 (Structural & Behavioral): Bridge, Flyweight, Strategy
  Lab 6 (Behavioral I): Chain of Responsibility, Command, Mediator
  Lab 7 (Behavioral II): Memento, Observer, State

Run: py build_portal.py
Then open: index.html
"""
import json
import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

import data_lab1_patterns
import data_lab2_patterns
import data_lab3_patterns
import data_lab4_patterns
import data_lab5_patterns
import data_lab6_patterns
import data_lab7_patterns
import data_quiz_scenarios
import data_arabic_guides

ALL_RAW_PATTERNS = (
    data_lab1_patterns.LAB1_PATTERNS
    + data_lab2_patterns.LAB2_PATTERNS
    + data_lab3_patterns.LAB3_PATTERNS
    + data_lab4_patterns.LAB4_PATTERNS
    + data_lab5_patterns.LAB5_PATTERNS
    + data_lab6_patterns.LAB6_PATTERNS
    + data_lab7_patterns.LAB7_PATTERNS
)

PATTERNS_WITH_ARABIC = []
for p in ALL_RAW_PATTERNS:
    item = dict(p)
    item["arabic"] = data_arabic_guides.ARABIC_GUIDES[p["id"]]
    PATTERNS_WITH_ARABIC.append(item)

LABS_META = [
    {"lab": 1, "short": "Lab 1", "title": "OOP Review", "subtitle": "4 Pillars · Abstract vs Interface"},
    {"lab": 2, "short": "Lab 2", "title": "SOLID & Creational", "subtitle": "SOLID · Singleton · Prototype"},
    {"lab": 3, "short": "Lab 3", "title": "Creational & Proxy", "subtitle": "Factory · Abstract Factory · Builder · Proxy"},
    {"lab": 4, "short": "Lab 4", "title": "Structural I", "subtitle": "Decorator · Facade · Adapter"},
    {"lab": 5, "short": "Lab 5", "title": "Bridge, Flyweight & Strategy", "subtitle": "Bridge · Flyweight · Strategy"},
    {"lab": 6, "short": "Lab 6", "title": "Behavioral I", "subtitle": "Chain of Resp · Command · Mediator"},
    {"lab": 7, "short": "Lab 7", "title": "Behavioral II", "subtitle": "Memento · Observer · State"},
]

ALL_DATA = {
    "subject": "Software Design Patterns — Labs 1–7",
    "subtitle": "Scenario Recognition + Java Implementation Quiz Trainer",
    "labs": LABS_META,
    "patterns": PATTERNS_WITH_ARABIC,
    "scenarios": data_quiz_scenarios.QUIZ_SCENARIOS,
    "code_blanks": data_quiz_scenarios.CODE_BLANKS,
    "mcqs": data_quiz_scenarios.RAPID_MCQS,
    "decision_guide": data_quiz_scenarios.DECISION_GUIDE,
}

DATA_JSON = json.dumps(ALL_DATA, ensure_ascii=False).replace("</script>", "<\\/script>")

HTML = f"""<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>SW Design Patterns — Labs 1–7 Quiz &amp; Code Trainer</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet"/>
  <style>
    :root {{
      --bg-primary: #090d1a;
      --bg-card: #111827;
      --accent-cyan: #06b6d4;
    }}
    * {{ font-family: 'Inter', sans-serif; }}
    .rtl-ar, .rtl-ar * {{ font-family: 'Cairo', 'Inter', sans-serif; }}
    .rtl-ar {{ direction: rtl; text-align: right; }}
    code, pre, textarea.code-editor, .mono {{ font-family: 'JetBrains Mono', monospace; direction: ltr; }}
    body {{ background: var(--bg-primary); color: #e2e8f0; }}
    .card-3d {{ perspective: 1000px; }}
    .card-inner {{ transition: transform 0.55s; transform-style: preserve-3d; position: relative; }}
    .card-inner.flipped {{ transform: rotateY(180deg); }}
    .card-front, .card-back {{ backface-visibility: hidden; position: absolute; inset: 0; }}
    .card-back {{ transform: rotateY(180deg); }}
    ::-webkit-scrollbar {{ width: 6px; height: 6px; }}
    ::-webkit-scrollbar-track {{ background: #1e293b; }}
    ::-webkit-scrollbar-thumb {{ background: var(--accent-cyan); border-radius: 3px; }}
    .fade-in {{ animation: fadeIn 0.22s ease; }}
    @keyframes fadeIn {{ from {{ opacity:0; transform:translateY(6px); }} to {{ opacity:1; transform:translateY(0); }} }}
  </style>
</head>
<body>
  <div id="app"></div>

  <script>
  const ALL_DATA = {DATA_JSON};

  const STATE = {{
    activeTab: 'arabic', // arabic | labs | scenarios | blanks | rapid | cheatsheet
    arabicFilter: 'all', // all | 1..7
    activeLab: 1,
    activePatternIdx: {{ 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0 }},
    patternSubTab: 'arabic', // arabic | overview | blueprint | slides | flashcards
    flashcardIdx: 0,
    flashcardFlipped: false,
    masteredCards: new Set(JSON.parse(localStorage.getItem('sw_dp_mastered') || '[]')),

    // Scenario -> Pattern + Code Trainer
    scenarioFilter: 'all', // all | 1..7 | unsolved
    scenarioIdx: 0,
    scenarioGuess: {{}}, // id -> patternId
    scenarioCode: JSON.parse(localStorage.getItem('sw_dp_code') || '{{}}'),
    scenarioSolutionOpen: new Set(),
    scenarioChecklist: JSON.parse(localStorage.getItem('sw_dp_checks') || '{{}}'),
    solvedScenarios: new Set(JSON.parse(localStorage.getItem('sw_dp_solved') || '[]')),

    // Code Blanks
    blankFilter: 'all',
    blankInputs: {{}},
    blankChecked: {{}},
    blankHints: new Set(),

    // Rapid MCQs
    rapidFilter: 'all',
    rapidAnswers: {{}},
    rapidQuestions: [],
    rapidSubmitted: false,
    timerSeconds: 0,
    timerInterval: null,

    // Cheat Sheet category filter
    cheatFilter: 'all', // all | Foundation | Creational | Structural | Behavioral

    // Search
    searchOpen: false,
    searchQuery: '',
    copiedKey: null,
  }};

  function escHtml(s) {{
    return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
  }}

  function copyCode(key, text) {{
    navigator.clipboard.writeText(text).then(() => {{
      STATE.copiedKey = key;
      renderApp();
      setTimeout(() => {{
        if (STATE.copiedKey === key) {{ STATE.copiedKey = null; renderApp(); }}
      }}, 1400);
    }});
  }}

  function renderCodeBlock(key, code, label) {{
    const isCopied = STATE.copiedKey === key;
    return `<div class="rounded-xl border border-slate-700 bg-slate-950 overflow-hidden my-3">
      <div class="flex items-center justify-between px-3.5 py-2 bg-slate-900 border-b border-slate-800">
        <span class="text-xs font-mono text-cyan-400">${{label || 'Java'}}</span>
        <button onclick="copyByKey('${{key}}')" class="text-xs px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700">
          ${{isCopied ? '✓ Copied' : '📋 Copy'}}
        </button>
      </div>
      <pre class="p-4 text-xs md:text-sm text-emerald-300 overflow-x-auto leading-relaxed"><code>${{escHtml(code)}}</code></pre>
    </div>`;
  }}

  const CODE_REGISTRY = {{}};
  function registerCode(key, code) {{
    CODE_REGISTRY[key] = code;
    return key;
  }}
  function copyByKey(key) {{
    if (CODE_REGISTRY[key] !== undefined) copyCode(key, CODE_REGISTRY[key]);
  }}

  function getLabFilterOptions(countFn) {{
    const opts = [['all', `All (${{countFn('all')}})`]];
    ALL_DATA.labs.forEach(l => {{
      const c = countFn(String(l.lab));
      if (c > 0) opts.push([String(l.lab), `${{l.short}} (${{c}})`]);
    }});
    return opts;
  }}

  function renderArabicGuideCard(pat, showJumpButtons) {{
    const ar = pat.arabic;
    const labList = ALL_DATA.patterns.filter(p => p.lab === pat.lab);
    const labIdx = labList.findIndex(p => p.id === pat.id);
    return `<div class="rtl-ar rounded-2xl border border-cyan-500/30 bg-slate-900/80 p-5 md:p-6 space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <span class="text-xs font-bold px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300">${{ar.type_ar}}</span>
          <h3 class="text-xl md:text-2xl font-extrabold text-white mt-1.5">${{pat.icon}} ${{ar.title_ar}}</h3>
        </div>
        ${{showJumpButtons ? `<div class="flex gap-2 flex-wrap" dir="ltr">
          <button onclick="jumpToPatternView(${{pat.lab}}, ${{labIdx}}, 'blueprint')" class="px-3 py-1.5 rounded-lg bg-violet-700 hover:bg-violet-600 text-white text-xs font-semibold">🧱 Java Blueprint</button>
          <button onclick="jumpToPatternView(${{pat.lab}}, ${{labIdx}}, 'slides')" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-cyan-300 border border-slate-700 text-xs font-semibold">💻 Slide Code</button>
        </div>` : ''}}
      </div>

      <div class="rounded-xl bg-cyan-950/25 border border-cyan-500/30 p-4">
        <div class="text-cyan-300 font-bold text-sm mb-1">💡 الفكرة ببساطة:</div>
        <p class="text-slate-200 text-sm md:text-base leading-relaxed">${{ar.simple_idea}}</p>
      </div>

      <div class="rounded-xl bg-emerald-950/20 border border-emerald-500/30 p-4">
        <div class="text-emerald-300 font-bold text-sm mb-1">🎯 إزاي تلقطه في سؤال الامتحان بسرعة؟</div>
        <p class="text-slate-200 text-sm md:text-base leading-relaxed">${{ar.spot_in_exam}}</p>
      </div>

      <div class="space-y-2.5">
        <div class="text-violet-300 font-bold text-sm">📝 خطوات الفهم وكتابة الكود (خطوة بخطوة):</div>
        <ol class="space-y-2">
          ${{ar.steps.map(st => `
            <li class="rounded-xl bg-black/30 border border-slate-800 p-3.5">
              <div class="text-amber-300 font-bold text-sm mb-1">${{st.step}}</div>
              <p class="text-slate-300 text-xs md:text-sm leading-relaxed">${{st.detail}}</p>
            </li>`).join('')}}
        </ol>
      </div>

      <div class="rounded-xl bg-rose-950/25 border border-rose-500/35 p-3.5">
        <div class="text-rose-300 font-bold text-sm mb-1">⚠️ تركّاية الامتحان (أوعى تتلخبط!):</div>
        <p class="text-slate-200 text-xs md:text-sm leading-relaxed">${{ar.watch_out}}</p>
      </div>
    </div>`;
  }}

  function renderArabicTab() {{
    const list = ALL_DATA.patterns.filter(p => STATE.arabicFilter === 'all' || String(p.lab) === STATE.arabicFilter);
    const filterOpts = getLabFilterOptions(k => k === 'all' ? ALL_DATA.patterns.length : ALL_DATA.patterns.filter(p => String(p.lab) === k).length);
    return `<div class="fade-in space-y-5">
      <div class="rtl-ar rounded-2xl border border-emerald-500/30 bg-emerald-950/15 p-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-emerald-300 font-extrabold text-xl md:text-2xl">📖 الشرح المبسط بالعربي وبالخطوات (Labs 1–7)</h2>
          <p class="text-slate-300 text-sm mt-1">افهم فكرة كل مفهوم وباترن ببساطة من Lab 1 لـ Lab 7، إزاي تلقطه من وصف السؤال، وخطوات كتابة كود الـ Java بالترتيب.</p>
        </div>
        <div class="flex gap-1.5 flex-wrap" dir="ltr">
          ${{filterOpts.map(([k,lbl]) => `
            <button onclick="setArabicFilter('${{k}}')" class="px-3 py-1.5 rounded-lg text-xs font-bold transition ${{STATE.arabicFilter===k ? 'bg-emerald-600 text-white' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'}}">${{lbl}}</button>
          `).join('')}}
        </div>
      </div>

      <div class="space-y-6">
        ${{list.map(pat => renderArabicGuideCard(pat, true)).join('')}}
      </div>
    </div>`;
  }}

  function renderLabPatterns(labNum) {{
    const list = ALL_DATA.patterns.filter(p => p.lab === labNum);
    const idx = STATE.activePatternIdx[labNum] || 0;
    const pat = list[idx] || list[0];
    const labMeta = ALL_DATA.labs.find(l => l.lab === labNum);

    const subTabs = [
      ['arabic', '📖 شرح بالعربي'],
      ['overview', '🎯 Spot & Rules'],
      ['blueprint', '🧱 Blueprint & Skeleton'],
      ['slides', '💻 Slide Java Code'],
      ['flashcards', '🃏 Flashcards'],
    ];

    let bodyHtml = '';
    if (STATE.patternSubTab === 'arabic') {{
      bodyHtml = `<div class="fade-in">${{renderArabicGuideCard(pat, false)}}</div>`;
    }} else if (STATE.patternSubTab === 'overview') {{
      bodyHtml = `<div class="space-y-4 fade-in">
        <div class="rounded-2xl border border-cyan-500/30 bg-cyan-950/20 p-5">
          <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
            <span class="text-xs font-mono uppercase tracking-wider px-2.5 py-0.5 rounded bg-cyan-500/20 text-cyan-300">Lab ${{pat.lab}} · ${{pat.category}}</span>
          </div>
          <h2 class="text-2xl font-black text-white mb-2">${{pat.icon}} ${{pat.name}}</h2>
          <p class="text-slate-300 leading-relaxed">${{pat.tagline}}</p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <div class="rounded-2xl border border-emerald-500/30 bg-emerald-950/15 p-5">
            <h3 class="text-emerald-400 font-bold text-base mb-3">🔍 How to Spot It in a Quiz Question</h3>
            <ul class="space-y-2.5">
              ${{pat.when_to_spot.map(w => `<li class="flex gap-2 text-sm text-slate-300"><span class="text-emerald-400 mt-0.5">▸</span><span>${{w}}</span></li>`).join('')}}
            </ul>
          </div>
          <div class="rounded-2xl border border-amber-500/30 bg-amber-950/15 p-5">
            <h3 class="text-amber-400 font-bold text-base mb-3">⚡ Exam Rules &amp; Traps to Remember</h3>
            <ul class="space-y-2.5">
              ${{pat.key_notes.map(k => `<li class="flex gap-2 text-sm text-slate-300"><span class="text-amber-400 mt-0.5">▸</span><span>${{k}}</span></li>`).join('')}}
            </ul>
          </div>
        </div>
      </div>`;
    }} else if (STATE.patternSubTab === 'blueprint') {{
      const k = registerCode(`skel_${{pat.id}}`, pat.skeleton_code);
      bodyHtml = `<div class="space-y-4 fade-in">
        <div class="rounded-2xl border border-violet-500/30 bg-violet-950/15 p-5">
          <h3 class="text-violet-300 font-bold text-lg mb-3">🧱 Step-by-Step Code Writing Recipe</h3>
          <ol class="space-y-2.5">
            ${{pat.blueprint_steps.map(st => `<li class="text-sm text-slate-200 bg-black/25 rounded-lg p-3 border border-slate-800">${{st}}</li>`).join('')}}
          </ol>
        </div>
        <div>
          <h3 class="text-white font-bold text-base mb-1">📝 Reusable Java Template (Memorize This Structure!)</h3>
          ${{renderCodeBlock(k, pat.skeleton_code, `${{pat.name}} — Java Blueprint`)}}
        </div>
      </div>`;
    }} else if (STATE.patternSubTab === 'slides') {{
      bodyHtml = `<div class="space-y-5 fade-in">
        ${{pat.slide_examples.map((ex, ei) => {{
          const k = registerCode(`slide_${{pat.id}}_${{ei}}`, ex.code);
          return `<div class="rounded-2xl border border-slate-700 bg-slate-900/70 p-5">
            <h3 class="text-white font-bold text-lg mb-2">${{ex.title}}</h3>
            <p class="text-slate-300 text-sm mb-3 bg-black/30 p-3 rounded-xl border border-slate-800"><span class="text-cyan-400 font-semibold">Problem:</span> ${{ex.problem}}</p>
            ${{renderCodeBlock(k, ex.code, `${{pat.name}} · Slide Solution`)}}
          </div>`;
        }}).join('')}}
      </div>`;
    }} else if (STATE.patternSubTab === 'flashcards') {{
      const cards = pat.flashcards;
      const cIdx = ((STATE.flashcardIdx % cards.length) + cards.length) % cards.length;
      const card = cards[cIdx];
      const mKey = `${{pat.id}}_${{cIdx}}`;
      const isMastered = STATE.masteredCards.has(mKey);
      bodyHtml = `<div class="fade-in max-w-2xl mx-auto">
        <div class="text-center mb-4 text-slate-400 text-sm">Card ${{cIdx + 1}} / ${{cards.length}} · <span class="text-emerald-400 font-semibold">${{STATE.masteredCards.size}} mastered</span></div>
        <div class="card-3d h-64 cursor-pointer mb-5" onclick="flipCard()">
          <div class="card-inner ${{STATE.flashcardFlipped ? 'flipped' : ''}} h-full">
            <div class="card-front h-full rounded-2xl border border-cyan-500/40 bg-gradient-to-br from-slate-800 to-slate-900 flex flex-col items-center justify-center p-8">
              <span class="text-xs uppercase tracking-widest text-cyan-400 mb-2">Click to Flip</span>
              <h3 class="text-white text-xl md:text-2xl font-bold text-center">${{card.title}}</h3>
            </div>
            <div class="card-back h-full rounded-2xl border border-violet-500/40 bg-gradient-to-br from-violet-900/30 to-slate-900 flex items-center justify-center p-8">
              <p class="text-slate-200 text-center leading-relaxed">${{card.content}}</p>
            </div>
          </div>
        </div>
        <div class="flex gap-3 justify-center">
          <button onclick="prevCard()" class="px-4 py-2 rounded-lg bg-slate-700 hover:bg-slate-600 text-white text-sm">◀ Prev</button>
          <button onclick="markMastered('${{mKey}}')" class="px-4 py-2 rounded-lg ${{isMastered ? 'bg-emerald-700' : 'bg-slate-700 hover:bg-emerald-700'}} text-white text-sm transition">${{isMastered ? '✓ Mastered' : 'Mark Mastered'}}</button>
          <button onclick="nextCard()" class="px-4 py-2 rounded-lg bg-slate-700 hover:bg-slate-600 text-white text-sm">Next ▶</button>
        </div>
      </div>`;
    }}

    return `<div class="space-y-5">
      <!-- Lab 1-7 Switcher -->
      <div class="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-7 gap-2">
        ${{ALL_DATA.labs.map(l => `
          <button onclick="selectLab(${{l.lab}})" class="p-2.5 rounded-xl border text-left transition ${{l.lab === labNum ? 'bg-cyan-600/20 border-cyan-400 text-white shadow' : 'bg-slate-900/70 border-slate-800 text-slate-400 hover:border-slate-600 hover:text-slate-200'}}">
            <div class="text-xs font-mono ${{l.lab === labNum ? 'text-cyan-300 font-bold' : 'text-slate-500'}}">${{l.short}}</div>
            <div class="text-xs font-bold truncate mt-0.5">${{l.title}}</div>
          </button>`).join('')}}
      </div>

      <!-- Pattern Selector + Sub-tabs -->
      <div class="flex flex-wrap items-center justify-between gap-3 bg-slate-900/70 p-3 rounded-2xl border border-slate-800">
        <div class="flex gap-2 flex-wrap items-center">
          <span class="text-xs font-mono text-slate-400 px-2">${{labMeta.short}} · ${{labMeta.title}}:</span>
          ${{list.map((p, i) => `
            <button onclick="selectPattern(${{labNum}}, ${{i}})" class="px-3.5 py-2 rounded-xl text-xs md:text-sm font-bold transition ${{i===idx ? 'bg-cyan-600 text-white shadow' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'}}">
              ${{p.icon}} ${{p.name}}
            </button>`).join('')}}
        </div>
        <div class="flex gap-1.5 flex-wrap">
          ${{subTabs.map(([k, lbl]) => `
            <button onclick="setPatternSubTab('${{k}}')" class="px-3 py-1.5 rounded-lg text-xs font-semibold transition ${{STATE.patternSubTab===k ? 'bg-violet-600 text-white' : 'bg-slate-800 text-slate-400 hover:text-slate-200'}}">${{lbl}}</button>
          `).join('')}}
        </div>
      </div>
      ${{bodyHtml}}
    </div>`;
  }}

  function getFilteredScenarios() {{
    return ALL_DATA.scenarios.filter(s => {{
      if (STATE.scenarioFilter === 'unsolved') return !STATE.solvedScenarios.has(s.id);
      if (STATE.scenarioFilter !== 'all') return String(s.lab) === STATE.scenarioFilter;
      return true;
    }});
  }}

  function renderScenarios() {{
    const list = getFilteredScenarios();
    const filterOpts = [
      ...getLabFilterOptions(k => k === 'all' ? ALL_DATA.scenarios.length : ALL_DATA.scenarios.filter(s => String(s.lab) === k).length),
      ['unsolved', 'Unsolved']
    ];
    if (list.length === 0) {{
      return `<div class="rounded-2xl border border-slate-700 bg-slate-900 p-8 text-center">
        <p class="text-emerald-400 font-bold text-lg mb-2">🎉 All scenarios in this filter are marked solved!</p>
        <button onclick="setScenarioFilter('all')" class="px-4 py-2 rounded-lg bg-cyan-600 text-white text-sm">Show All Scenarios</button>
      </div>`;
    }}
    const idx = Math.min(STATE.scenarioIdx, list.length - 1);
    const sc = list[idx];
    const guessed = STATE.scenarioGuess[sc.id];
    const isCorrect = guessed === sc.correct_pattern;
    const isSolved = STATE.solvedScenarios.has(sc.id);
    const userCode = STATE.scenarioCode[sc.id] !== undefined ? STATE.scenarioCode[sc.id] : sc.starter_code;
    const solOpen = STATE.scenarioSolutionOpen.has(sc.id);
    const checks = STATE.scenarioChecklist[sc.id] || [];
    const solKey = registerCode(`sc_sol_${{sc.id}}`, sc.solution_code);

    const patButtons = ALL_DATA.patterns
      .filter(p => p.id !== 'abstract_vs_interface')
      .map(p => [p.id, `${{p.icon}} ${{p.name}}`, p.lab]);

    return `<div class="fade-in space-y-5">
      <!-- Top Control Bar -->
      <div class="rounded-2xl border border-cyan-500/30 bg-slate-900/80 p-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-cyan-300 font-bold text-lg">🎯 Scenario → Pattern + Write Java Code</h2>
          <p class="text-slate-400 text-xs">Read the problem description, identify the best pattern/principle, then write the Java implementation below.</p>
        </div>
        <div class="flex items-center gap-1.5 flex-wrap">
          ${{filterOpts.map(([k,lbl]) => `
            <button onclick="setScenarioFilter('${{k}}')" class="px-2.5 py-1.5 rounded-lg text-xs font-semibold ${{STATE.scenarioFilter===k ? 'bg-cyan-600 text-white' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'}}">${{lbl}}</button>
          `).join('')}}
          <span class="text-xs px-3 py-1.5 rounded-lg bg-emerald-500/15 text-emerald-300 border border-emerald-500/30 font-semibold">
            Solved: ${{STATE.solvedScenarios.size}} / ${{ALL_DATA.scenarios.length}}
          </span>
        </div>
      </div>

      <!-- Scenario Selector Pills -->
      <div class="flex gap-1.5 flex-wrap">
        ${{list.map((item, i) => {{
          const done = STATE.solvedScenarios.has(item.id);
          return `<button onclick="jumpScenario(${{i}})" class="px-2.5 py-1.5 rounded-lg text-xs font-mono border transition ${{i===idx ? 'bg-violet-600 border-violet-400 text-white font-bold' : done ? 'bg-emerald-950/40 border-emerald-500/40 text-emerald-300' : 'bg-slate-900 border-slate-700 text-slate-400 hover:text-white'}}">
            ${{done ? '✓ ' : ''}}${{item.id}} <span class="opacity-60">L${{item.lab}}</span>
          </button>`;
        }}).join('')}}
      </div>

      <!-- Active Scenario Card -->
      <div class="rounded-2xl border border-slate-700 bg-slate-900/70 p-6 space-y-5">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div class="flex items-center gap-2">
            <span class="text-xs font-mono px-2.5 py-0.5 rounded bg-violet-500/20 text-violet-300">${{sc.id}} · Lab ${{sc.lab}}</span>
            <span class="text-xs px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">${{sc.difficulty}}</span>
          </div>
          <div class="flex gap-2">
            <button onclick="prevScenario()" class="px-3 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-300">◀ Prev</button>
            <button onclick="nextScenario()" class="px-3 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-300">Next ▶</button>
          </div>
        </div>

        <div>
          <h3 class="text-white font-black text-xl mb-2">${{sc.title}}</h3>
          <div class="rounded-xl bg-black/40 border border-slate-700 p-4 text-slate-200 leading-relaxed">
            ${{sc.description}}
          </div>
        </div>

        <!-- Step 1: Identify Pattern -->
        <div>
          <h4 class="text-amber-300 font-bold text-sm uppercase tracking-wider mb-2.5">Step 1 — Which Pattern or Principle Fits Best?</h4>
          <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-2">
            ${{patButtons.map(([pid, label, pLab]) => {{
              let cls = 'border-slate-700 bg-slate-800/70 text-slate-200 hover:border-cyan-400';
              if (guessed) {{
                if (pid === sc.correct_pattern) cls = 'border-emerald-500 bg-emerald-900/35 text-emerald-200';
                else if (pid === guessed) cls = 'border-rose-500 bg-rose-900/35 text-rose-200';
                else cls = 'border-slate-800 bg-slate-900/40 text-slate-500';
              }}
              return `<button onclick="guessScenario('${{sc.id}}', '${{pid}}')" class="p-2.5 rounded-xl border text-xs font-bold transition text-left flex items-center justify-between gap-1 ${{cls}}">
                <span class="truncate">${{label}}</span>
                <span class="text-[10px] font-mono opacity-60 shrink-0">L${{pLab}}</span>
              </button>`;
            }}).join('')}}
          </div>

          ${{guessed ? `<div class="mt-3 p-4 rounded-xl border ${{isCorrect ? 'border-emerald-500/40 bg-emerald-950/25' : 'border-rose-500/40 bg-rose-950/25'}}">
            <p class="text-sm font-bold ${{isCorrect ? 'text-emerald-300' : 'text-rose-300'}} mb-1">
              ${{isCorrect ? '✓ Correct Pattern!' : '✗ Not quite — look closely at the trigger:'}}
            </p>
            <p class="text-slate-200 text-sm">${{isCorrect ? sc.why : (sc.wrong_reasons[guessed] || sc.why)}}</p>
          </div>` : ''}}
        </div>

        <!-- Step 2: Write Java Code + Self-Check -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 pt-2 border-t border-slate-800">
          <div class="lg:col-span-2 space-y-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <h4 class="text-cyan-300 font-bold text-sm uppercase tracking-wider">Step 2 — Write the Java Code</h4>
              <div class="flex gap-2">
                <button onclick="resetScenarioCode('${{sc.id}}')" class="px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-xs text-slate-300 border border-slate-700">↺ Reset</button>
                <button onclick="toggleScenarioSolution('${{sc.id}}')" class="px-3 py-1 rounded text-xs font-semibold ${{solOpen ? 'bg-slate-700 text-slate-200' : 'bg-amber-600 hover:bg-amber-500 text-white'}}">
                  ${{solOpen ? 'Hide Reference Code ▲' : 'Show Reference Java Solution ▼'}}
                </button>
              </div>
            </div>
            <textarea id="code_editor_${{sc.id}}"
              class="code-editor w-full h-80 p-4 rounded-xl bg-slate-950 border border-slate-700 text-emerald-300 text-xs md:text-sm leading-relaxed focus:outline-none focus:border-cyan-400"
              spellcheck="false"
              oninput="saveScenarioCode('${{sc.id}}', this.value)"
              onkeydown="handleEditorTab(event, '${{sc.id}}')">${{escHtml(userCode)}}</textarea>
          </div>

          <div class="space-y-3">
            <h4 class="text-violet-300 font-bold text-sm uppercase tracking-wider">Required Classes Checklist</h4>
            <div class="space-y-2 bg-slate-950/60 p-3.5 rounded-xl border border-slate-800">
              ${{sc.checklist.map((item, ci) => {{
                const checked = checks.includes(ci);
                return `<label class="flex items-start gap-2.5 text-xs text-slate-300 cursor-pointer hover:text-white">
                  <input type="checkbox" ${{checked ? 'checked' : ''}} onchange="toggleCheck('${{sc.id}}', ${{ci}})" class="mt-0.5 accent-emerald-500"/>
                  <span class="${{checked ? 'line-through text-slate-500' : ''}}">${{item}}</span>
                </label>`;
              }}).join('')}}
            </div>
            <button onclick="toggleSolvedScenario('${{sc.id}}')" class="w-full py-2.5 rounded-xl font-bold text-sm transition ${{isSolved ? 'bg-emerald-700 text-white' : 'bg-slate-800 hover:bg-emerald-700 text-slate-200 border border-slate-700'}}">
              ${{isSolved ? '✓ Marked as Mastered' : 'Mark Scenario Solved'}}
            </button>
          </div>
        </div>

        ${{solOpen ? `<div class="pt-2">
          <h4 class="text-emerald-400 font-bold text-sm mb-1">✓ Reference Java Implementation (${{sc.correct_pattern.toUpperCase()}})</h4>
          ${{renderCodeBlock(solKey, sc.solution_code, `${{sc.id}} — Complete Java Solution`)}}
        </div>` : ''}}
      </div>
    </div>`;
  }}

  function normBlank(v) {{
    return String(v || '').trim().toLowerCase().replace(/\\s+/g, '');
  }}

  function renderBlanks() {{
    const items = ALL_DATA.code_blanks.filter(b => STATE.blankFilter === 'all' || String(b.lab) === STATE.blankFilter);
    const filterOpts = getLabFilterOptions(k => k === 'all' ? ALL_DATA.code_blanks.length : ALL_DATA.code_blanks.filter(b => String(b.lab) === k).length);
    return `<div class="fade-in space-y-5">
      <div class="rounded-2xl border border-amber-500/30 bg-amber-950/15 p-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-amber-300 font-bold text-lg">🧩 Fill-the-Code Blanks (Java Syntax &amp; Pattern Structure)</h2>
          <p class="text-slate-400 text-xs">Drill the exact Java keywords, interfaces, and delegates across Labs 1–7.</p>
        </div>
        <div class="flex gap-1.5 flex-wrap">
          ${{filterOpts.map(([k,lbl]) => `
            <button onclick="setBlankFilter('${{k}}')" class="px-2.5 py-1.5 rounded-lg text-xs font-semibold ${{STATE.blankFilter===k ? 'bg-amber-600 text-white' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'}}">${{lbl}}</button>
          `).join('')}}
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        ${{items.map(b => {{
          const val = STATE.blankInputs[b.id] || '';
          const status = STATE.blankChecked[b.id];
          const showHint = STATE.blankHints.has(b.id);
          return `<div class="rounded-2xl border border-slate-700 bg-slate-900/70 p-5 flex flex-col justify-between space-y-3">
            <div>
              <div class="flex items-center justify-between mb-2">
                <span class="text-xs font-mono px-2 py-0.5 rounded bg-amber-500/20 text-amber-300">Lab ${{b.lab}} · ${{b.pattern}}</span>
                ${{status === 'correct' ? '<span class="text-xs text-emerald-400 font-bold">✓ Correct</span>' : status === 'wrong' ? '<span class="text-xs text-rose-400 font-bold">✗ Check Answer</span>' : ''}}
              </div>
              <h3 class="text-white font-bold text-base mb-2">${{b.title}}</h3>
              <pre class="p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs text-cyan-300 overflow-x-auto mb-3"><code>${{escHtml(b.snippet)}}</code></pre>
              <p class="text-slate-300 text-xs mb-2">${{b.prompt}}</p>
            </div>
            <div>
              <div class="flex gap-2 mb-2">
                <input type="text" value="${{escHtml(val)}}" oninput="updateBlankInput('${{b.id}}', this.value)" onkeydown="if(event.key==='Enter') checkBlank('${{b.id}}')" placeholder="Type exact token..." class="flex-1 px-3 py-2 rounded-lg bg-black/50 border border-slate-600 text-white font-mono text-sm focus:outline-none focus:border-cyan-400"/>
                <button onclick="checkBlank('${{b.id}}')" class="px-4 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-white text-xs font-bold">Check</button>
                <button onclick="toggleBlankHint('${{b.id}}')" class="px-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs">Hint</button>
              </div>
              ${{showHint ? `<div class="text-xs text-amber-300 bg-amber-900/20 border border-amber-500/30 rounded-lg p-2 mb-2">💡 ${{b.hint}}</div>` : ''}}
              ${{status !== undefined ? `<div class="text-xs rounded-lg p-2.5 ${{status==='correct' ? 'bg-emerald-900/25 border border-emerald-500/40 text-emerald-200' : 'bg-rose-900/20 border border-rose-500/30 text-rose-200'}}">
                <span class="font-bold">Answer: <code>${{b.answers[0]}}</code></span> — ${{b.explanation}}
              </div>` : ''}}
            </div>
          </div>`;
        }}).join('')}}
      </div>
    </div>`;
  }}

  function initRapid() {{
    STATE.rapidQuestions = [...ALL_DATA.mcqs].sort(() => Math.random() - 0.5);
  }}

  function formatTime(sec) {{
    return `${{String(Math.floor(sec/60)).padStart(2,'0')}}:${{String(sec%60).padStart(2,'0')}}`;
  }}

  function renderRapid() {{
    if (STATE.rapidQuestions.length === 0) initRapid();
    const pool = STATE.rapidQuestions.filter(q => STATE.rapidFilter === 'all' || String(q.lab) === STATE.rapidFilter);
    const filterOpts = getLabFilterOptions(k => k === 'all' ? ALL_DATA.mcqs.length : ALL_DATA.mcqs.filter(q => String(q.lab) === k).length);
    let scoreHtml = '';
    if (STATE.rapidSubmitted && pool.length > 0) {{
      let ok = 0;
      pool.forEach(q => {{ if (STATE.rapidAnswers[q.id] === q.ans) ok++; }});
      const pct = Math.round((ok / pool.length) * 100);
      scoreHtml = `<div class="p-6 rounded-2xl border border-cyan-500/40 bg-cyan-950/20 text-center">
        <p class="text-4xl font-black text-cyan-400">${{pct}}% <span class="text-lg font-normal text-slate-300">(${{ok}} / ${{pool.length}})</span></p>
      </div>`;
    }}

    return `<div class="fade-in space-y-5">
      <div class="rounded-2xl border border-violet-500/30 bg-slate-900/80 p-4 flex flex-wrap items-center justify-between gap-3">
        <div class="flex gap-1.5 flex-wrap items-center">
          ${{filterOpts.map(([k,lbl]) => `
            <button onclick="setRapidFilter('${{k}}')" class="px-3 py-1.5 rounded-full text-xs font-semibold ${{STATE.rapidFilter===k ? 'bg-cyan-600 text-white' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'}}">${{lbl}}</button>
          `).join('')}}
        </div>
        <div class="flex items-center gap-2">
          <span class="font-mono text-sm px-3 py-1.5 rounded-lg bg-black/40 border border-slate-700 text-amber-300">⏱ ${{formatTime(STATE.timerSeconds)}}</span>
          <button onclick="startTimer(15*60)" class="px-2.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 border border-slate-700">15m</button>
          <button onclick="stopTimer()" class="px-2.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-400 border border-slate-700">Stop</button>
          <button onclick="reshuffleRapid()" class="px-3 py-1.5 rounded-lg bg-violet-700 hover:bg-violet-600 text-xs font-bold text-white">🔀 Reshuffle</button>
        </div>
      </div>

      <div class="space-y-4">
        ${{pool.map(q => {{
          const chosen = STATE.rapidAnswers[q.id];
          const answered = chosen !== undefined;
          return `<div class="rounded-xl border border-slate-700 bg-slate-900/70 p-5">
            <div class="flex items-center gap-2 mb-2">
              <span class="text-xs font-mono text-slate-400">${{q.id}}</span>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-cyan-500/15 text-cyan-300">Lab ${{q.lab}}</span>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-400">${{q.pattern}}</span>
            </div>
            <p class="text-white font-semibold mb-4 leading-relaxed">${{q.q}}</p>
            <div class="space-y-2">
              ${{q.options.map((opt, oi) => {{
                let cls = 'border border-slate-600 bg-slate-800/50 hover:border-cyan-400 cursor-pointer';
                if (answered) {{
                  if (oi === q.ans) cls = 'border border-emerald-500 bg-emerald-900/25';
                  else if (oi === chosen) cls = 'border border-rose-500 bg-rose-900/25';
                  else cls = 'border border-slate-800 bg-slate-900/30 opacity-50';
                }}
                const letter = ['A','B','C','D'][oi];
                const click = answered ? '' : `onclick="answerRapid('${{q.id}}', ${{oi}})"`;
                return `<div class="rounded-lg p-3 ${{cls}} flex items-center justify-between" ${{click}}>
                  <div><span class="text-slate-400 font-mono mr-2">${{letter}}.</span><span class="text-slate-200 text-sm">${{opt}}</span></div>
                  ${{answered && oi === q.ans ? '<span class="text-emerald-400 font-bold">✓</span>' : ''}}
                  ${{answered && oi === chosen && oi !== q.ans ? '<span class="text-rose-400 font-bold">✗</span>' : ''}}
                </div>`;
              }}).join('')}}
            </div>
            ${{answered ? `<div class="mt-3 p-3 rounded-lg bg-cyan-950/30 border border-cyan-500/30 text-xs text-cyan-200"><span class="font-bold text-cyan-400">Explanation:</span> ${{q.explanation}}</div>` : ''}}
          </div>`;
        }}).join('')}}
      </div>

      <button onclick="submitRapid()" class="w-full py-4 rounded-xl bg-gradient-to-r from-cyan-600 to-violet-600 text-white font-bold text-lg hover:opacity-90">
        Submit Rapid Quiz
      </button>
      ${{scoreHtml}}
    </div>`;
  }}

  function renderCheatSheet() {{
    const g = ALL_DATA.decision_guide;
    const rows = g.quick_matrix.filter(r => STATE.cheatFilter === 'all' || r.cat === STATE.cheatFilter);
    const catOpts = [
      ['all', `All (${{g.quick_matrix.length}})`],
      ['Foundation', 'OOP & SOLID'],
      ['Creational', 'Creational'],
      ['Structural', 'Structural'],
      ['Behavioral', 'Behavioral'],
    ];
    return `<div class="fade-in space-y-6">
      <div class="rounded-2xl border border-emerald-500/30 bg-emerald-950/15 p-5">
        <div class="flex flex-wrap items-center justify-between gap-3 mb-4">
          <div>
            <h2 class="text-emerald-300 font-bold text-xl">🧭 Master Decision Matrix (Labs 1–7)</h2>
            <p class="text-slate-400 text-sm">Lock onto the right concept or GoF pattern in 10 seconds and recall its exact Java signature.</p>
          </div>
          <div class="flex gap-1.5 flex-wrap">
            ${{catOpts.map(([k,lbl]) => `
              <button onclick="setCheatFilter('${{k}}')" class="px-3 py-1.5 rounded-lg text-xs font-semibold ${{STATE.cheatFilter===k ? 'bg-emerald-600 text-white' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'}}">${{lbl}}</button>
            `).join('')}}
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-sm">
            <thead>
              <tr class="text-left text-slate-400 border-b border-slate-700">
                <th class="p-2.5">Pattern / Topic</th>
                <th class="p-2.5">Lab / Type</th>
                <th class="p-2.5">Question Trigger Clues</th>
                <th class="p-2.5">Java Code Signature</th>
              </tr>
            </thead>
            <tbody>
              ${{rows.map((r, i) => `
                <tr class="${{i%2===0 ? 'bg-black/25' : ''}} border-b border-slate-800/70">
                  <td class="p-2.5 font-bold text-cyan-300 whitespace-nowrap">${{r.pattern}}</td>
                  <td class="p-2.5 text-xs text-slate-400 whitespace-nowrap">${{r.lab}} · ${{r.cat}}</td>
                  <td class="p-2.5 text-slate-300">${{r.trigger}}</td>
                  <td class="p-2.5"><code class="text-xs text-amber-300 bg-black/40 px-2 py-1 rounded">${{escHtml(r.java_signature)}}</code></td>
                </tr>`).join('')}}
            </tbody>
          </table>
        </div>
      </div>

      <div class="rounded-2xl border border-rose-500/30 bg-rose-950/15 p-5">
        <h2 class="text-rose-300 font-bold text-xl mb-3">⚠️ Confusable Pairs — Exam Traps</h2>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          ${{g.confusable_pairs.map(cp => `
            <div class="rounded-xl border border-slate-700 bg-slate-900/70 p-4">
              <h3 class="text-amber-300 font-bold text-base mb-1.5">${{cp.pair}}</h3>
              <p class="text-slate-300 text-sm leading-relaxed">${{cp.diff}}</p>
            </div>`).join('')}}
        </div>
      </div>
    </div>`;
  }}

  function getSearchHits() {{
    const q = STATE.searchQuery.trim().toLowerCase();
    if (!q) return [];
    const hits = [];
    ALL_DATA.patterns.forEach((p) => {{
      const blob = JSON.stringify(p).toLowerCase();
      if (blob.includes(q)) {{
        const labIdx = ALL_DATA.patterns.filter(x => x.lab === p.lab).indexOf(p);
        hits.push({{ badge: `Lab ${{p.lab}} · ${{p.name}}`, title: p.tagline, action: `jumpPattern(${{p.lab}}, ${{labIdx}})` }});
      }}
    }});
    ALL_DATA.scenarios.forEach((s) => {{
      if ((s.title + ' ' + s.description + ' ' + s.correct_pattern).toLowerCase().includes(q)) {{
        hits.push({{ badge: `${{s.id}} · Lab ${{s.lab}} Scenario`, title: s.title, action: `jumpSearchScenario('${{s.id}}')` }});
      }}
    }});
    ALL_DATA.mcqs.forEach(m => {{
      if ((m.q + ' ' + m.explanation + ' ' + m.pattern).toLowerCase().includes(q)) {{
        hits.push({{ badge: `${{m.id}} · Lab ${{m.lab}} MCQ`, title: m.q, action: `jumpSearchRapid()` }});
      }}
    }});
    return hits.slice(0, 20);
  }}

  function renderSearchModal() {{
    if (!STATE.searchOpen) return '';
    const hits = getSearchHits();
    return `<div class="fixed inset-0 z-50 bg-black/75 backdrop-blur-sm flex items-start justify-center pt-20 px-4" onclick="if(event.target===this) toggleSearch(false)">
      <div class="w-full max-w-2xl rounded-2xl bg-slate-900 border border-slate-700 shadow-2xl overflow-hidden">
        <div class="p-4 border-b border-slate-800 flex items-center gap-2">
          <span>🔍</span>
          <input id="global_search_input" type="text" value="${{escHtml(STATE.searchQuery)}}" oninput="updateSearch(this.value)" placeholder="Search SOLID, Singleton, Factory, Proxy, Decorator, Command, Memento, Observer, State..." class="flex-1 bg-transparent text-white text-sm focus:outline-none"/>
          <button onclick="toggleSearch(false)" class="text-xs px-2 py-1 rounded bg-slate-800 text-slate-400">ESC</button>
        </div>
        <div class="max-h-96 overflow-y-auto divide-y divide-slate-800">
          ${{STATE.searchQuery.trim()==='' ? `<div class="p-6 text-center text-slate-500 text-sm">Type a pattern name, principle, class, or keyword across Labs 1–7.</div>` :
            hits.length===0 ? `<div class="p-6 text-center text-slate-500 text-sm">No matches found.</div>` :
            hits.map(h => `<div onclick="${{h.action}}" class="p-3.5 hover:bg-slate-800/80 cursor-pointer">
              <span class="text-[11px] font-mono text-cyan-400">${{h.badge}}</span>
              <p class="text-slate-200 text-sm mt-0.5">${{h.title}}</p>
            </div>`).join('')}}
        </div>
      </div>
    </div>`;
  }}

  function renderApp() {{
    const tabs = [
      ['arabic', '📖 الشرح بالعربي'],
      ['labs', '📚 Labs 1–7 Explorer'],
      ['scenarios', '🎯 Scenario + Code Quiz'],
      ['blanks', '🧩 Fill Code Blanks'],
      ['rapid', '⚡ Rapid ID Quiz'],
      ['cheatsheet', '🧭 Cheat Sheet'],
    ];

    document.getElementById('app').innerHTML = `
    <div class="min-h-screen pb-16">
      <header class="sticky top-0 z-40 bg-slate-900/95 backdrop-blur border-b border-slate-800">
        <div class="max-w-7xl mx-auto px-4 py-3 flex items-center justify-between gap-3">
          <div>
            <h1 class="text-cyan-400 font-black text-lg md:text-xl">⚙️ SW Design Patterns <span class="text-slate-200 font-semibold">Labs 1–7 Hub</span></h1>
            <p class="text-slate-400 text-xs">OOP · SOLID · Creational · Structural · Behavioral + Java Implementation Trainer</p>
          </div>
          <div class="flex items-center gap-3">
            <span class="hidden md:inline text-xs text-slate-400">${{ALL_DATA.patterns.length}} Topics · ${{ALL_DATA.scenarios.length}} Code Scenarios · ${{ALL_DATA.code_blanks.length}} Blanks · ${{ALL_DATA.mcqs.length}} MCQs</span>
            <button onclick="toggleSearch(true)" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-xs text-slate-300">🔍 Search <span class="hidden sm:inline text-slate-500 ml-1">Ctrl+K</span></button>
          </div>
        </div>
        <div class="max-w-7xl mx-auto px-4 flex gap-1 overflow-x-auto pb-1">
          ${{tabs.map(([k, lbl]) => `
            <button onclick="setMainTab('${{k}}')" class="px-3.5 py-2 rounded-t-lg text-xs md:text-sm font-medium whitespace-nowrap transition ${{STATE.activeTab===k ? 'bg-slate-800 text-cyan-400 border-b-2 border-cyan-400' : 'text-slate-400 hover:text-slate-200'}}">${{lbl}}</button>
          `).join('')}}
        </div>
      </header>

      <main class="max-w-7xl mx-auto px-4 py-6">
        ${{STATE.activeTab === 'arabic' ? renderArabicTab() :
          STATE.activeTab === 'labs' ? renderLabPatterns(STATE.activeLab) :
          STATE.activeTab === 'scenarios' ? renderScenarios() :
          STATE.activeTab === 'blanks' ? renderBlanks() :
          STATE.activeTab === 'rapid' ? renderRapid() :
          renderCheatSheet()}}
      </main>

      <div class="fixed bottom-4 right-4 bg-slate-800/90 backdrop-blur rounded-xl px-4 py-2 border border-slate-700 text-xs text-slate-300 shadow-lg">
        🎯 Scenarios Solved: <span class="text-emerald-400 font-bold">${{STATE.solvedScenarios.size}}/${{ALL_DATA.scenarios.length}}</span>
      </div>
      ${{renderSearchModal()}}
    </div>`;
  }}

  // Actions
  function setMainTab(t) {{ STATE.activeTab = t; renderApp(); window.scrollTo(0,0); }}
  function setArabicFilter(f) {{ STATE.arabicFilter = f; renderApp(); }}
  function setCheatFilter(f) {{ STATE.cheatFilter = f; renderApp(); }}
  function selectLab(lab) {{ STATE.activeLab = lab; STATE.flashcardIdx = 0; STATE.flashcardFlipped = false; renderApp(); }}
  function jumpToPatternView(lab, idx, sub) {{
    STATE.activeTab = 'labs';
    STATE.activeLab = lab;
    STATE.activePatternIdx[lab] = idx;
    STATE.patternSubTab = sub;
    renderApp();
    window.scrollTo(0, 0);
  }}
  function selectPattern(lab, idx) {{ STATE.activePatternIdx[lab] = idx; STATE.flashcardIdx = 0; STATE.flashcardFlipped = false; renderApp(); }}
  function setPatternSubTab(t) {{ STATE.patternSubTab = t; STATE.flashcardIdx = 0; STATE.flashcardFlipped = false; renderApp(); }}
  function flipCard() {{ STATE.flashcardFlipped = !STATE.flashcardFlipped; renderApp(); }}
  function nextCard() {{ STATE.flashcardIdx++; STATE.flashcardFlipped = false; renderApp(); }}
  function prevCard() {{ STATE.flashcardIdx--; STATE.flashcardFlipped = false; renderApp(); }}
  function markMastered(key) {{
    STATE.masteredCards.has(key) ? STATE.masteredCards.delete(key) : STATE.masteredCards.add(key);
    localStorage.setItem('sw_dp_mastered', JSON.stringify([...STATE.masteredCards]));
    renderApp();
  }}

  function setScenarioFilter(f) {{ STATE.scenarioFilter = f; STATE.scenarioIdx = 0; renderApp(); }}
  function jumpScenario(i) {{ STATE.scenarioIdx = i; renderApp(); }}
  function prevScenario() {{ const n = getFilteredScenarios().length; STATE.scenarioIdx = (STATE.scenarioIdx - 1 + n) % n; renderApp(); }}
  function nextScenario() {{ const n = getFilteredScenarios().length; STATE.scenarioIdx = (STATE.scenarioIdx + 1) % n; renderApp(); }}
  function guessScenario(id, pid) {{ STATE.scenarioGuess[id] = pid; renderApp(); }}
  function saveScenarioCode(id, val) {{
    STATE.scenarioCode[id] = val;
    localStorage.setItem('sw_dp_code', JSON.stringify(STATE.scenarioCode));
  }}
  function resetScenarioCode(id) {{
    delete STATE.scenarioCode[id];
    localStorage.setItem('sw_dp_code', JSON.stringify(STATE.scenarioCode));
    renderApp();
  }}
  function handleEditorTab(e, id) {{
    if (e.key === 'Tab') {{
      e.preventDefault();
      const el = e.target;
      const start = el.selectionStart, end = el.selectionEnd;
      el.value = el.value.substring(0, start) + '    ' + el.value.substring(end);
      el.selectionStart = el.selectionEnd = start + 4;
      saveScenarioCode(id, el.value);
    }}
  }}
  function toggleScenarioSolution(id) {{
    STATE.scenarioSolutionOpen.has(id) ? STATE.scenarioSolutionOpen.delete(id) : STATE.scenarioSolutionOpen.add(id);
    renderApp();
  }}
  function toggleCheck(id, ci) {{
    const arr = STATE.scenarioChecklist[id] || [];
    const pos = arr.indexOf(ci);
    if (pos >= 0) arr.splice(pos, 1); else arr.push(ci);
    STATE.scenarioChecklist[id] = arr;
    localStorage.setItem('sw_dp_checks', JSON.stringify(STATE.scenarioChecklist));
    renderApp();
  }}
  function toggleSolvedScenario(id) {{
    STATE.solvedScenarios.has(id) ? STATE.solvedScenarios.delete(id) : STATE.solvedScenarios.add(id);
    localStorage.setItem('sw_dp_solved', JSON.stringify([...STATE.solvedScenarios]));
    renderApp();
  }}

  function setBlankFilter(f) {{ STATE.blankFilter = f; renderApp(); }}
  function updateBlankInput(id, val) {{ STATE.blankInputs[id] = val; }}
  function checkBlank(id) {{
    const b = ALL_DATA.code_blanks.find(x => x.id === id);
    if (!b) return;
    const u = normBlank(STATE.blankInputs[id]);
    const ok = b.answers.some(a => normBlank(a) === u);
    STATE.blankChecked[id] = ok ? 'correct' : 'wrong';
    renderApp();
  }}
  function toggleBlankHint(id) {{
    STATE.blankHints.has(id) ? STATE.blankHints.delete(id) : STATE.blankHints.add(id);
    renderApp();
  }}

  function setRapidFilter(f) {{ STATE.rapidFilter = f; renderApp(); }}
  function answerRapid(id, oi) {{ STATE.rapidAnswers[id] = oi; renderApp(); }}
  function reshuffleRapid() {{ STATE.rapidAnswers = {{}}; STATE.rapidSubmitted = false; initRapid(); renderApp(); }}
  function submitRapid() {{ STATE.rapidSubmitted = true; renderApp(); }}
  function startTimer(sec) {{
    stopTimer(false);
    STATE.timerSeconds = sec;
    STATE.timerInterval = setInterval(() => {{
      if (STATE.timerSeconds > 0) {{ STATE.timerSeconds--; renderApp(); }}
      else {{ stopTimer(true); }}
    }}, 1000);
    renderApp();
  }}
  function stopTimer(rerender = true) {{
    if (STATE.timerInterval) clearInterval(STATE.timerInterval);
    STATE.timerInterval = null;
    if (rerender) renderApp();
  }}

  function toggleSearch(open) {{
    STATE.searchOpen = open;
    renderApp();
    if (open) setTimeout(() => {{ const el = document.getElementById('global_search_input'); if (el) el.focus(); }}, 20);
  }}
  function updateSearch(val) {{
    STATE.searchQuery = val;
    renderApp();
    const el = document.getElementById('global_search_input');
    if (el) {{ el.focus(); el.setSelectionRange(val.length, val.length); }}
  }}
  function jumpPattern(lab, idx) {{
    STATE.searchOpen = false;
    STATE.activeTab = 'labs';
    STATE.activeLab = lab;
    STATE.activePatternIdx[lab] = idx;
    STATE.patternSubTab = 'overview';
    renderApp();
  }}
  function jumpSearchScenario(id) {{
    STATE.searchOpen = false;
    STATE.activeTab = 'scenarios';
    STATE.scenarioFilter = 'all';
    const idx = ALL_DATA.scenarios.findIndex(s => s.id === id);
    if (idx >= 0) STATE.scenarioIdx = idx;
    renderApp();
  }}
  function jumpSearchRapid() {{
    STATE.searchOpen = false;
    STATE.activeTab = 'rapid';
    renderApp();
  }}

  document.addEventListener('keydown', (e) => {{
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {{
      e.preventDefault();
      toggleSearch(!STATE.searchOpen);
    }} else if (e.key === 'Escape' && STATE.searchOpen) {{
      toggleSearch(false);
    }}
  }});

  renderApp();
  </script>
</body>
</html>"""

out_path = os.path.join(CURRENT_DIR, "index.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(HTML)

size_kb = len(HTML.encode("utf-8")) / 1024
print(f"Generated {out_path} ({size_kb:.1f} KB)")
print(f"Patterns: {len(ALL_DATA['patterns'])}")
print(f"Scenarios: {len(ALL_DATA['scenarios'])}")
print(f"Code Blanks: {len(ALL_DATA['code_blanks'])}")
print(f"Rapid MCQs: {len(ALL_DATA['mcqs'])}")
