# Section Officer Paper I – Blogger Quiz Starter

## What is included
- `questions.json`: 50 original English practice MCQs (25 General Awareness, 15 Aptitude, 10 English).
- `app.js`: quiz engine: random question/option order, 50-question practice, subject practice, timer, answer palette, local resume, negative marking and post-submission explanations.
- `styles.css`: responsive styles.
- `blogger-page-import.xml`: Blogger Atom import file containing the one-page quiz shell.
- `manifest.json`: exam configuration and bank count.

## Important exam pattern
The Section Officer (Gazetted Third Class), non-technical, Paper I Administrative Aptitude Test syllabus used for this starter states:
- 100 MCQs, 100 marks, 90 minutes
- General Awareness: 50
- Aptitude Test: 30
- English Language Competence: 20
- Pass mark: 45
- Negative marking: 20% of the mark for each wrong answer (0.20 per wrong answer)
Check the latest PSC notice/syllabus before each exam cycle. Judicial service and other posts may have separate syllabuses.

## Publish the question bank on GitHub Pages
1. Create a public GitHub repository named `section-officer-quiz`.
2. Upload `app.js`, `styles.css`, `questions.json`, and `manifest.json` to the repository root.
3. In GitHub: Settings -> Pages -> Build and deployment -> Deploy from a branch -> `main` / root -> Save.
4. Wait until GitHub Pages gives you a published URL, for example:
   `https://YOUR-USERNAME.github.io/section-officer-quiz/`
5. Open `blogger-page-import.xml` in a text editor and replace:
   `https://YOUR-GITHUB-USERNAME.github.io/section-officer-quiz/`
   with your actual GitHub Pages base URL.
6. Import the XML into Blogger (instructions below).

## Import the one-page quiz into Blogger
1. Back up your Blogger theme first: Blogger -> Theme -> dropdown arrow -> Backup.
2. Back up blog content: Settings -> Manage blog -> Back up content.
3. Blogger -> Settings -> Manage blog -> Import content.
4. Select `blogger-page-import.xml`. Turn off automatic publishing if you want to review first.
5. Find the imported page `section-officer-first-paper`, edit if needed, and publish.
6. Open the page on desktop and mobile and test all modes.

## Adding more questions later
Append new question objects to the `questions` array in `questions.json`. Keep IDs unique. Each question must use:
- `id`: unique string, e.g. `GA051`
- `part`: `A`, `B`, or `C`
- `subject`, `topic`, `difficulty`
- `question`
- `options`: exactly four objects, each with a unique `id` and `text`
- `answer`: zero-based index into the original `options` array (0–3)
- `explanation`
- `source`

Do not manually shuffle the options in the JSON. The app shuffles them at attempt start and keeps the correct answer linked to the option ID.

Example:
```json
{
  "id": "GA051",
  "part": "A",
  "subject": "Polity and Governance",
  "topic": "Constitution",
  "difficulty": "medium",
  "question": "Example question?",
  "options": [
    {"id": "GA051_O1", "text": "Option one"},
    {"id": "GA051_O2", "text": "Option two"},
    {"id": "GA051_O3", "text": "Option three"},
    {"id": "GA051_O4", "text": "Option four"}
  ],
  "answer": 2,
  "explanation": "Explain why the third option is correct.",
  "source": "Source title or official reference"
}
```

After updating `questions.json`, commit the change to GitHub. The Blogger page does not need to be edited again.

## Mode availability
- 50-question Random Practice unlocks at 50 questions.
- Full Mock Test unlocks automatically at 100 questions.
- Subject practice selects up to 20 questions from the selected subject.
- With the starter 50-question bank, the full 100-question mock is intentionally locked until at least 100 unique questions exist. Add the next batch before advertising a full mock test.

## Technical limitations
- This is a free, client-side starter. Answers are downloaded to the browser, so this is a practice tool, not a secure high-stakes examination.
- Attempt resume is stored in the visitor's browser local storage; it does not sync between devices.
- GitHub Pages is static hosting and subject to GitHub's terms and usage limits. If the site becomes a commercial service or traffic grows significantly, review the hosting terms and move the data to an appropriate host if needed.
- No user accounts, server-side scoring, or centralized performance tracking are included.

## Sources
- PSC Section Officer syllabus PDF (syllabus and examination scheme): https://www.bidhyamandir.com/wp-content/uploads/2026/04/Section-Officer-First-Syllabus-2081.pdf
- Blogger import help: https://support.google.com/blogger/answer/41387
- GitHub Pages setup: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- GitHub Pages limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
