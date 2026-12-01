# Section Officer Paper I – Question Bank and Quiz

A practice system for Lok Sewa Aayog **Section Officer (शाखा अधिकृत), Stage I, Paper I: Administrative Aptitude Test**.

- The quiz runs on a Blogger page.
- The question bank lives in this GitHub repository and is served free through GitHub Pages.
- Questions are shown in English and Nepali. Answer options and explanations are in English only.

## The exam this follows

The official PSC syllabus (approved 2081/03/20) sets the format:
- 100 multiple-choice questions, 90 minutes
- pass mark 45
- −0.2 marks for each wrong answer

| Part | Units and questions per paper |
|---|---|
| A General Awareness (50) | Units 1.1–1.7: 6 each (geography, history and culture, polity, economy, environment, science, international affairs). Unit 1.8, current affairs: 8. |
| B Aptitude (30) | Verbal, non-verbal, quantitative, mental ability, data interpretation: 6 each |
| C English (20) | Comprehension 5, vocabulary 7, syntax 8 |

Part A follows the Level split in the syllabus's Table of Specification:
- **Level I (60%):** simple four-option questions.
- **Level II (40%):** statement pairs, match the following, assertion–reason and chronological order.

The full syllabus, as data, is in [syllabus/syllabus.json](syllabus/syllabus.json).

## How it fits together

```
content/  (source questions, edited by you or produced by scripts)
   │   python tools/validate.py   checks every question; any error blocks publishing
   │   python tools/build.py      splits the bank into small files
   ▼
data/  (published files that the quiz downloads)
   index.json                 counts and version
   units/A1.3.json …          one file per syllabus unit
   mocks/mock-001.json …      100 ready-made 100-question papers in the official distribution
   past/<exam-year>.json      real past papers, created when such questions exist
   ▼
app.js + styles.css  (loaded by the Blogger page)
```

The quiz downloads only what the chosen mode needs. A full mock is one file of roughly 70 KB, not the whole bank.

| Folder | What it holds |
|---|---|
| `content/legacy/` | The original 250 questions, migrated. 3 are marked `draft`: they had a wrong or conflicting answer. |
| `content/generated/` | About 2,450 Part B questions from `generators/partb.py`. The script computes every answer. |
| `content/authored/` | Written batches: Part A batch 1 (Level II formats), and Part C vocabulary, syntax and comprehension. |
| `content/stimuli.json` | Comprehension passages. |
| `authoring/` | The source scripts for authored batches, plus the CSV template. |
| `tools/` | The validator, builder, CSV importer and Preeti→Unicode converter. |

## Adding questions (the normal workflow)

1. Copy [authoring/templates/questions-template.csv](authoring/templates/questions-template.csv) into a Google Sheet. Fill one row per question:
   - Write the **question** in English, and in Nepali in `question_np`.
   - Write the **options and explanation in English only**.
   - Set `answer` to A, B, C or D.
   - In `source`, record where you checked the fact.
2. Download the sheet as CSV into `authoring/`, then run:
   ```
   python tools/import_csv.py authoring/my-batch.csv
   python tools/validate.py
   ```
3. Imported rows start as `status: draft`, and drafts are **not published**. After checking each question, change `status` to `reviewed` (or `verified` after a second person checks it).
4. Commit and push. The GitHub Action re-validates, rebuilds `data/` and commits it. The Blogger page picks up the new data within about 10 minutes.

You can also run `python tools/build.py` locally and commit `data/` yourself.

### Past papers

Real PSC papers are worth more than any other source. To add one:

1. Fill `past_exam`, for example `PSC Section Officer`, and `past_year`, for example `2081`. The quiz then lists the paper under **Past Papers** automatically.
2. Convert the Nepali text, because old PSC PDFs use the Preeti font:
   ```
   python tools/preeti2unicode.py --pdf paper.pdf > paper.txt
   python tools/preeti2unicode.py --text "nf]s ;]jf cfof]u"      →  लोक सेवा आयोग
   ```
   Always proofread the converted text.

### Current affairs (unit A1.8, 8 questions per paper)

This unit is empty on purpose. Current-affairs questions must be recent and checked against reliable sources, so they are not generated. Until you add them, mock papers fill those 8 slots from other Part A units.

To add them:
- Add about 100 a month through the CSV.
- Set `asOf` to the month each fact is valid for, for example `2082-08`.
- Retire stale items by changing them back to `draft`.

### More Part B questions

```
python generators/partb.py --per-unit 800
```

The output is the same every time for a given seed. To add new kinds of questions, write new templates in `generators/partb.py`.

## Blogger embed codes

**Main page** (the existing page). Bump `v=` after big updates so browsers fetch the new engine:
```html
<div id="section-officer-quiz"></div>
<link rel="stylesheet" href="https://dinojflutter.github.io/section-officer-quiz-Copy/styles.css?v=3">
<script src="https://dinojflutter.github.io/section-officer-quiz-Copy/app.js?v=3"></script>
```

**Topic page for one unit.** One Blogger post per unit gives Google 16 more pages to index:
```html
<h2>Polity and Governance MCQ – Section Officer Paper I</h2>
<p>Write 150–300 words introducing the unit here; this text is what Google indexes.</p>
<div id="section-officer-quiz"></div>
<link rel="stylesheet" href="https://dinojflutter.github.io/section-officer-quiz-Copy/styles.css?v=3">
<script src="https://dinojflutter.github.io/section-officer-quiz-Copy/app.js?v=3" data-unit="A1.3"></script>
```

**Topic page (one topic only)**, e.g. number series. New questions are shown first on each device:
```html
<div id="section-officer-quiz"></div>
<link rel="stylesheet" href="https://dinojflutter.github.io/section-officer-quiz-Copy/styles.css?v=4">
<script src="https://dinojflutter.github.io/section-officer-quiz-Copy/app.js?v=4" data-unit="B2.1" data-topic="Number series"></script>
```

### Number series bank

`python generators/number_series.py --count 3000` writes `content/generated/B2.1-series.json`:
17 PSC-style pattern families (differences in AP/GP/squares/cubes/primes, ×m±c, alternating operations,
squares/cubes ± c, primes, Fibonacci, increasing multipliers, two interleaved series …), three kinds
(next term, missing term, wrong term), trap distractors from plausible wrong rules, and a built-in check
that rejects a series if another simple rule fits the shown terms with a different answer.
Mocks still take at most 2 per paper (TOPIC_CAP).

Other script options:
- `data-mode="mock"` opens straight on the mock-paper list.
- `data-repo="https://github.com/<user>/<repo>"` sets where the "Report an error" links point.

## Quiz features

- Full mock (100 questions, 90 minutes), quick practice (50 questions, 45 minutes), unit-wise practice (20 questions; "Level II only" in Part A) and past papers.
- Question text in English, Nepali or both, chosen by the visitor. Options and explanations in English.
- Comprehension passages, data tables, and figures for non-verbal reasoning (SVG).
- Negative marking, a pass/fail check against 45, a unit-wise score breakdown, and a "units to revise" list based on the visitor's history on that device.
- Resume after closing the browser, and a "Report an error" link on every explanation, which opens a pre-filled GitHub issue.

## Testing locally

```
python -m http.server 8000
```

Then open http://localhost:8000/test-page.html.

## Roadmap to 10,000+ questions

| Part | Now | Target | How to close the gap |
|---|---|---|---|
| A (units 1.1–1.7) | ~320 | 4,550 | CSV batches written from the Constitution, Economic Survey, Census 2078, the 16th Plan and MoFA. Keep about 40% Level II. |
| A1.8 Current affairs | 0 | 950 | About 100 a month, dated with `asOf`. |
| B | ~2,450 | 2,500 | Done; add templates for variety. |
| C | ~630 | 2,000 | More passages (5 questions each) and syntax items. |
| Past papers | 0 | 1,000–2,000 | Tag them; they show up automatically. |

## Disclaimer

This is an independent learning resource, not affiliated with the Public Service Commission of Nepal. Check the latest PSC syllabus and notices before each exam cycle.
