"""Import questions from a CSV file (e.g. exported from Google Sheets) into content/imported/<name>.json.

Usage:  python tools/import_csv.py authoring/templates/questions-template.csv
Then:   python tools/validate.py   and   python tools/build.py

Columns (header row required; extra columns are ignored; *_np columns are optional):
  id            optional – left blank, an id is generated from the file name
  unit          A1.1 … A1.8, B2.1 … B2.5, C3.1 … C3.3   (see syllabus/syllabus.json)
  level         1 or 2
  format        mcq | statements | match | assertion | order | odd | fill
  difficulty    easy | medium | hard
  topic         short topic label, e.g. "Constitution"
  question, question_np
  option_a … option_d        (answers are English only)
  answer        A, B, C or D  (the correct option as written in the sheet; the app shuffles options)
  explanation               (English only)
  source        where the fact was checked, e.g. "Constitution of Nepal, Article 76"
  asOf          for current affairs (unit A1.8): month the fact is valid for, e.g. 2082-08
  past_exam, past_year   for real past-paper questions, e.g. "PSC Section Officer" / "2081"
  stimulus      id of a passage in content/stimuli.json (comprehension only)
  status        draft | reviewed | verified   (default: draft – drafts are NOT published)
Line breaks inside a cell are kept; you can also type \\n for a line break.
"""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qlib import CONTENT, UNITS, dump_json  # noqa: E402


def cell(row, key):
    return (row.get(key) or "").replace("\\n", "\n").strip()


def main(path):
    path = Path(path)
    slug = re.sub(r"[^A-Za-z0-9]+", "-", path.stem).strip("-")[:24]
    out, problems = [], []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for n, row in enumerate(csv.DictReader(fh), start=2):
            row = {k.strip().lower(): v for k, v in row.items() if k}
            if not cell(row, "question"):
                continue
            unit = cell(row, "unit").upper()
            if unit not in UNITS:
                problems.append(f"row {n}: unknown unit {unit!r}")
                continue
            ans = cell(row, "answer").upper()
            if ans not in ("A", "B", "C", "D"):
                problems.append(f"row {n}: answer must be A, B, C or D")
                continue
            qid = cell(row, "id") or f"{unit}-{slug}-{n:04d}"
            opts = []
            for k, letter in enumerate("abcd"):
                o = {"id": f"{qid}_O{k + 1}", "text": cell(row, f"option_{letter}")}
                if cell(row, f"option_{letter}_np"):
                    o["text_np"] = cell(row, f"option_{letter}_np")
                opts.append(o)
            q = {
                "id": qid, "unit": unit, "part": unit[0], "subject": UNITS[unit]["name"],
                "topic": cell(row, "topic") or UNITS[unit]["name"],
                "level": int(cell(row, "level") or 1), "format": cell(row, "format") or "mcq",
                "difficulty": cell(row, "difficulty") or "medium",
                "question": cell(row, "question"), "options": opts, "answer": "ABCD".index(ans),
                "explanation": cell(row, "explanation"), "source": cell(row, "source"),
                "status": cell(row, "status") or "draft",
            }
            for key in ("question_np", "explanation_np", "asOf", "stimulus"):
                if cell(row, key.lower()):
                    q[key] = cell(row, key.lower())
            if cell(row, "past_exam"):
                q["pastPaper"] = {"exam": cell(row, "past_exam"), "year": cell(row, "past_year")}
            out.append(q)
    target = CONTENT / "imported" / f"{slug}.json"
    dump_json(target, {"importedFrom": path.name, "questions": out})
    print(f"Imported {len(out)} questions -> {target.relative_to(CONTENT.parent)}")
    for p in problems:
        print("SKIPPED", p)
    print("Next: python tools/validate.py  (drafts are not published until status is reviewed/verified)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    else:
        main(sys.argv[1])
