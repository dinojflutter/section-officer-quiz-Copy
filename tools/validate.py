"""Validate every question in content/ and print a coverage report.

Usage:  python tools/validate.py          (exit code 1 if any error)
        python tools/validate.py --quiet  (errors + summary only)
"""
import collections
import re
import sys

from qlib import SYLLABUS, UNITS, iter_content, load_stimuli, norm

STATUSES = {"verified", "reviewed", "generated", "legacy", "draft"}
FORMATS = set(SYLLABUS["formats"])
UNSAFE = re.compile(r"<\s*script|\bon\w+\s*=|javascript:|<\s*iframe|<\s*foreignObject", re.I)


def main():
    quiet = "--quiet" in sys.argv
    errors, warnings = [], []
    stimuli = load_stimuli()
    ids = {}
    keys = {}
    per_unit = collections.Counter()
    level2 = collections.Counter()
    status = collections.Counter()
    answer_pos = collections.Counter()
    longest_correct = 0
    total = 0

    for sid, s in stimuli.items():
        if UNSAFE.search(str(s)):
            errors.append(f"stimulus {sid}: unsafe markup")

    for f, q in iter_content():
        total += 1
        where = f"{f.relative_to(f.parents[1])}:{q.get('id', '?')}"
        e = lambda msg: errors.append(f"{where}: {msg}")
        qid = q.get("id")
        if not qid:
            e("missing id")
            continue
        if qid in ids:
            e(f"duplicate id (also in {ids[qid]})")
        ids[qid] = where
        unit = q.get("unit")
        if unit not in UNITS:
            e(f"unknown unit {unit!r}")
            continue
        if q.get("part") != unit[0]:
            e("part does not match unit")
        for field in ("question", "explanation", "source"):
            if not str(q.get(field, "")).strip():
                e(f"empty {field}")
        if q.get("level") not in (1, 2):
            e("level must be 1 or 2")
        if q.get("format") not in FORMATS:
            e(f"unknown format {q.get('format')!r}")
        if q.get("status") not in STATUSES:
            e(f"bad status {q.get('status')!r}")
        opts = q.get("options")
        if not isinstance(opts, list) or len(opts) != 4:
            e("needs exactly 4 options")
            continue
        oids = [o.get("id") for o in opts]
        if len(set(oids)) != 4 or not all(oids):
            e("option ids missing or repeated")
        texts = [str(o.get("text", "")).strip() for o in opts]
        has_svg = all(o.get("svg") for o in opts)
        if not has_svg and (len(set(texts)) != 4 or not all(texts)):
            e(f"option texts empty or repeated: {texts}")
        ans = q.get("answer")
        if not isinstance(ans, int) or not 0 <= ans <= 3:
            e("answer must be an integer 0-3")
            continue
        for blob in [q.get("figure", "")] + [o.get("svg", "") for o in opts] + [str(q.get("table", ""))]:
            if blob and UNSAFE.search(blob):
                e("unsafe markup in figure/svg/table")
        st = q.get("stimulus")
        if st and st not in stimuli:
            e(f"stimulus {st!r} not found in content/stimuli.json")
        if unit == "A1.8" and not q.get("asOf"):
            warnings.append(f"{where}: current-affairs item without asOf date")
        if q.get("pastPaper") and not {"exam", "year"} <= set(q["pastPaper"]):
            e("pastPaper needs exam and year")

        key = norm(q["question"]) + "|" + norm(q.get("figure", "")) + "|" + norm(str(q.get("table", ""))) + "|" + norm(q.get("stimulus", "")) + "|" + "|".join(sorted(norm(t) for t in texts))
        if key in keys:
            e(f"duplicate content of {keys[key]}")
        keys[key] = where

        per_unit[unit] += 1
        status[q["status"]] += 1
        answer_pos[ans] += 1
        if q.get("level") == 2:
            level2[unit] += 1
        if not has_svg:
            lens = [len(t) for t in texts]
            if lens[ans] == max(lens) and lens.count(max(lens)) == 1 and max(lens) > 1.5 * sorted(lens)[-2]:
                longest_correct += 1

    print(f"\nQuestions: {total}   errors: {len(errors)}   warnings: {len(warnings)}")
    print(f"Status: {dict(status)}")
    if total:
        print("Answer position A/B/C/D: " + " / ".join(f"{answer_pos[i] * 100 // total}%" for i in range(4)))
        print(f"Correct option is conspicuously the longest: {longest_correct} ({longest_correct * 100 // total}%)")
    print(f"\n{'Unit':6} {'Name':40} {'Have':>6} {'Target':>7} {'Lvl2':>5}")
    parts = collections.Counter()
    for code, u in UNITS.items():
        parts[u["part"]] += per_unit[code]
        bar = "#" * min(30, per_unit[code] * 30 // u["target"])
        print(f"{code:6} {u['name'][:40]:40} {per_unit[code]:6} {u['target']:7} {level2[code]:5}  {bar}")
    print(f"\nPart totals: {dict(parts)}   grand target: {sum(u['target'] for u in UNITS.values())}")
    if not quiet:
        for w in warnings[:30]:
            print("WARN ", w)
        if len(warnings) > 30:
            print(f"WARN  ... {len(warnings) - 30} more")
    for err in errors[:100]:
        print("ERROR", err)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
