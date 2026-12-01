"""Build the published data/ folder from content/.

Outputs
  data/index.json            counts, unit list, mock + past-paper listing, version
  data/units/<UNIT>.json     every published question of one syllabus unit
  data/mocks/mock-NNN.json   100-question papers following the official Table of Specification
  data/past/<slug>.json      past-paper sets (questions carrying a pastPaper tag)

Usage: python tools/build.py [--mocks 100]
"""
import collections
import datetime
import hashlib
import json
import random
import re
import shutil
import sys

from qlib import DATA, SYLLABUS, UNITS, dump_json, iter_content, load_stimuli

PUBLISH = {"verified", "reviewed", "generated", "legacy"}
SEED = 2081
TOPIC_CAP = 2  # max questions from one topic per unit in a paper
# Questions are published in English + Nepali; answer options and explanations in English only.
ANSWERS_ENGLISH_ONLY = True
# Site shows questions in English only (Nepali text stays in content/ for possible later use).
QUESTIONS_ENGLISH_ONLY = True


def stimuli_for(questions, stimuli):
    return {s: stimuli[s] for s in sorted({q["stimulus"] for q in questions if q.get("stimulus")}) if s in stimuli}


class Pool:
    """Draws without replacement and reshuffles when exhausted, so mocks cover the whole bank."""

    def __init__(self, items, rng):
        self.items, self.rng, self.queue = list(items), rng, []

    def take(self, n, exclude, topics=None, cap=TOPIC_CAP):
        """Take n items; at most `cap` per topic within one paper/unit so big topic tables cannot dominate."""
        out, skipped = [], []
        guard = 0
        while len(out) < n and self.items and guard < 4 * len(self.items) + 10:
            guard += 1
            if not self.queue:
                self.queue = self.items[:]
                self.rng.shuffle(self.queue)
            q = self.queue.pop()
            if q["id"] in exclude:
                continue
            t = q.get("topic")
            if topics is not None and topics[t] >= cap and len(skipped) < 3 * len(self.items):
                skipped.append(q)
                continue
            out.append(q)
            exclude.add(q["id"])
            if topics is not None:
                topics[t] += 1
        self.queue = skipped + self.queue  # skipped items stay available for later papers
        return out


def build_mocks(by_unit, n_mocks, rng):
    pools = collections.defaultdict(lambda: Pool([], rng))
    for code, qs in by_unit.items():
        if code == "C3.1":
            continue
        if UNITS[code]["part"] == "A":
            pools[(code, 1)] = Pool([q for q in qs if q["level"] == 1], rng)
            pools[(code, 2)] = Pool([q for q in qs if q["level"] == 2], rng)
        pools[(code, 0)] = Pool(qs, rng)
    # comprehension: whole passages with >= 5 questions
    passages = collections.defaultdict(list)
    for q in by_unit.get("C3.1", []):
        passages[q.get("stimulus", "")].append(q)
    passage_pool = Pool([{"id": k, "qs": v} for k, v in passages.items() if k and len(v) >= 5], rng)

    mocks = []
    for m in range(n_mocks):
        used, paper, short = set(), [], []
        for code, u in UNITS.items():
            need = u["perPaper"]
            if code == "C3.1":
                p = passage_pool.take(1, set())
                got = rng.sample(p[0]["qs"], 5) if p else []
                used.update(q["id"] for q in got)
            elif u["part"] == "A":
                topics = collections.Counter()
                l2 = round(need * 0.4)
                got = pools[(code, 2)].take(l2, used, topics)
                got += pools[(code, 1)].take(need - len(got), used, topics)
                if len(got) < need:
                    got += pools[(code, 0)].take(need - len(got), used, topics)
            else:
                got = pools[(code, 0)].take(need, used, collections.Counter())
            paper += got
            if len(got) < need:
                short.append((u["part"], need - len(got)))
        # fill shortfalls from the same part so each part keeps its official size
        for part, missing in short:
            extra = [q for c, qs in by_unit.items() if UNITS[c]["part"] == part for q in qs if q["id"] not in used]
            rng.shuffle(extra)
            seen_topics, picked = set(), []
            for q in extra:  # one per topic so the filler is varied
                if q.get("topic") not in seen_topics:
                    picked.append(q)
                    seen_topics.add(q.get("topic"))
                if len(picked) == missing:
                    break
            for q in picked:
                used.add(q["id"])
                paper.append(q)
        order = {"A": 0, "B": 1, "C": 2}
        paper.sort(key=lambda q: (order[q["part"]], q["unit"]))
        mocks.append({"complete": not short and len(paper) == 100, "questions": paper})
    return mocks


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def main():
    n_mocks = int(sys.argv[sys.argv.index("--mocks") + 1]) if "--mocks" in sys.argv else 100
    stimuli = load_stimuli()
    by_unit = collections.defaultdict(list)
    past = collections.defaultdict(list)
    page_only = collections.defaultdict(list)
    for _, q in iter_content():
        if q.get("status") not in PUBLISH:
            continue
        q = dict(q)
        q.pop("status", None)
        q.pop("reviewNote", None)
        if QUESTIONS_ENGLISH_ONLY:
            q.pop("question_np", None)
            if q.get("table"):
                q["table"] = {k: v for k, v in q["table"].items() if k != "caption_np"}
        if ANSWERS_ENGLISH_ONLY:
            q.pop("explanation_np", None)
            q["options"] = [{k: v for k, v in o.items() if k != "text_np"} for o in q["options"]]
        if q.get("pageOnly"):  # questions for one dedicated Blogger page only (data/topics/<slug>.json)
            page_only[q["pageOnly"]].append(q)
            continue
        by_unit[q["unit"]].append(q)
        if q.get("pastPaper"):
            pp = q["pastPaper"]
            past[f"{pp['exam']} {pp['year']}"].append(q)

    if DATA.exists():
        shutil.rmtree(DATA)
    digest = hashlib.sha1()
    units_index = []
    for code, u in UNITS.items():
        qs = sorted(by_unit.get(code, []), key=lambda q: q["id"])
        blob = {"unit": code, "count": len(qs), "questions": qs, "stimuli": stimuli_for(qs, stimuli)}
        dump_json(DATA / "units" / f"{code}.json", blob, compact=True)
        digest.update(json.dumps(blob, sort_keys=True).encode())
        units_index.append({
            "code": code, "part": u["part"], "name": u["name"], "name_np": u["name_np"],
            "perPaper": u["perPaper"], "count": len(qs),
            "level2": sum(1 for q in qs if q["level"] == 2),
        })

    rng = random.Random(SEED)
    mocks = build_mocks(by_unit, n_mocks, rng)
    for i, m in enumerate(mocks, 1):
        dump_json(DATA / "mocks" / f"mock-{i:03d}.json",
                  {"id": i, "complete": m["complete"], "questions": m["questions"],
                   "stimuli": stimuli_for(m["questions"], stimuli)}, compact=True)

    past_index = []
    for name, qs in sorted(past.items()):
        slug = slugify(name)
        dump_json(DATA / "past" / f"{slug}.json",
                  {"name": name, "questions": qs, "stimuli": stimuli_for(qs, stimuli)}, compact=True)
        past_index.append({"slug": slug, "name": name, "count": len(qs)})

    for slug, qs in sorted(page_only.items()):
        qs = sorted(qs, key=lambda q: q["id"])
        dump_json(DATA / "topics" / f"{slug}.json", {"topic": slug, "questions": qs, "stimuli": stimuli_for(qs, stimuli)}, compact=True)
        print(f"Page-only set {slug}: {len(qs)} questions (not used in mocks or unit practice)")

    total = sum(len(v) for v in by_unit.values())
    index = {
        "schemaVersion": "2.0",
        "version": digest.hexdigest()[:10],
        "generated": datetime.date.today().isoformat(),
        "exam": SYLLABUS["exam"],
        "pattern": SYLLABUS["pattern"],
        "parts": SYLLABUS["parts"],
        "total": total,
        "units": units_index,
        "mocks": {"count": len(mocks), "complete": sum(m["complete"] for m in mocks)},
        "past": past_index,
    }
    dump_json(DATA / "index.json", index)

    # Backward compatibility: browsers holding the cached v1 app.js request /questions.json.
    # Serve them a text-only subset in the v1 shape so they never hit a 404.
    compat_rng = random.Random(SEED)
    simple = [q for qs in by_unit.values() for q in qs
              if not q.get("figure") and not q.get("table") and not q.get("stimulus") and not any(o.get("svg") for o in q["options"])]
    compat = []
    for part, n in (("A", 150), ("B", 90), ("C", 60)):
        pool = [q for q in simple if q["part"] == part]
        compat += compat_rng.sample(pool, min(n, len(pool)))
    dump_json(DATA.parent / "questions.json", {"schemaVersion": "1.0-compat", "questionCount": len(compat), "questions": compat}, compact=True)
    print(f"Built {total} questions in {len(units_index)} units, {len(mocks)} mocks "
          f"({index['mocks']['complete']} complete), {len(past_index)} past-paper sets. version {index['version']}")


if __name__ == "__main__":
    main()
