"""One-off: convert the v1 questions.json (250 items) into content/legacy/<unit>.json."""
import collections
import sys

from qlib import CONTENT, UNITS, dump_json, load_json

SUBJECT_UNIT = {
    "Geography": "A1.1",
    "History and Culture": "A1.2",
    "History, Culture and Social System": "A1.2",
    "Polity and Governance": "A1.3",
    "Economic Development": "A1.4",
    "General Issues": "A1.5",
    "Environment and Sustainable Development": "A1.5",
    "Science and Technology": "A1.6",
    "International Affairs": "A1.7",
    "Verbal reasoning": "B2.1",
    "Quantitative aptitude": "B2.3",
    "General mental ability": "B2.4",
    "Data interpretation": "B2.5",
}
DROP_DUPLICATES = {"GA055", "GA063", "GA091", "GA093", "GA095", "GA126", "GA133", "GA144", "GA161", "GA165", "GA172", "GA199"}
NEEDS_REVIEW = {
    "GA001": "Was duplicated by GA055 with answer Koshi (GA055 removed). Depends on catchment inside Nepal vs whole basin; reword before publishing.",
    "GA055": "Conflicts with GA001. Reword to specify 'within Nepal' or 'total basin area'.",
    "GA182": "Nepal-UK diplomatic relations date from 1816; 1923 is the Treaty of Friendship. Fix the answer.",
}


def unit_for(q):
    if q["subject"] == "English":
        t = q["topic"].lower()
        if "vocab" in t:
            return "C3.2"
        if "compreh" in t:
            return "C3.1"
        return "C3.3"
    return SUBJECT_UNIT[q["subject"]]


def main(src):
    qs = load_json(src)["questions"]
    out = collections.defaultdict(list)
    for q in qs:
        if q["id"] in DROP_DUPLICATES:
            continue
        unit = unit_for(q)
        new = {
            "id": q["id"], "unit": unit, "part": unit[0], "subject": UNITS[unit]["name"],
            "topic": q["topic"], "level": 1, "format": "mcq", "difficulty": q["difficulty"],
            "question": q["question"], "options": q["options"], "answer": q["answer"],
            "explanation": q["explanation"], "source": q["source"],
            "status": "draft" if q["id"] in NEEDS_REVIEW else "legacy",
        }
        if q["id"] in NEEDS_REVIEW:
            new["reviewNote"] = NEEDS_REVIEW[q["id"]]
        out[unit].append(new)
    for unit, items in out.items():
        dump_json(CONTENT / "legacy" / f"{unit}.json", {"questions": items})
    print({u: len(v) for u, v in sorted(out.items())})


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "questions.json")
