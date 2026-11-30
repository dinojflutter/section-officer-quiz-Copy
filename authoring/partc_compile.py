"""Compile Part C source data into content/authored/C-*.json and content/stimuli.json.

Usage: python authoring/partc_compile.py
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from qlib import CONTENT, dump_json, load_json, make_q  # noqa: E402
from partc_data import CONFUSABLES, ONE_WORD, PASSAGES, SYNTAX, VOCAB  # noqa: E402

SRC = "Original practice item"


def vocab_items(rng):
    out = []
    for i, (w, syn, ant, cl) in enumerate(VOCAB):
        pool = [e for e in VOCAB if e[3] != cl and e[0] != w]
        # synonym question: antonym is a deliberate trap distractor
        ds = [ant] + [e[1] for e in rng.sample(pool, 2)]
        out.append(make_q(f"C3.2-V{i * 2 + 1:03d}", "C3.2", f"Choose the word closest in meaning to '{w.upper()}'.", syn, ds,
                          f"'{w}' means '{syn}'; '{ant}' is its opposite.", rng=rng, topic="Synonyms", source=SRC, status="reviewed"))
        da = [syn] + [e[2] for e in rng.sample(pool, 2)]
        out.append(make_q(f"C3.2-V{i * 2 + 2:03d}", "C3.2", f"Choose the word most nearly OPPOSITE in meaning to '{w.upper()}'.", ant, da,
                          f"The opposite of '{w}' is '{ant}'; '{syn}' is a synonym.", rng=rng, topic="Antonyms", source=SRC, status="reviewed"))
    return out


def one_word_items(rng):
    out = []
    for i, (defn, word, fam) in enumerate(ONE_WORD):
        same = [e[1] for e in ONE_WORD if e[2] == fam and e[1] != word]
        other = [e[1] for e in ONE_WORD if e[2] != fam]
        ds = rng.sample(same, min(2, len(same)))
        ds += rng.sample([x for x in other if x not in ds], 3 - len(ds))
        out.append(make_q(f"C3.2-W{i + 1:03d}", "C3.2", f"Choose the one word for: {defn}.", word, ds,
                          f"'{word.capitalize()}' means: {defn[0].lower() + defn[1:]}.", rng=rng, topic="One-word substitution", source=SRC, status="reviewed"))
    return out


def confusable_items(rng):
    return [make_q(f"C3.2-H{i + 1:03d}", "C3.2", f"Fill in the blank with the correct word: {s}", c, d, e, rng=rng,
                   topic="Homophones and confusable words", fmt="fill", source=SRC, status="reviewed")
            for i, (s, c, d, e) in enumerate(CONFUSABLES)]


def syntax_items(rng):
    out = []
    for i, (topic, q, c, d, e) in enumerate(SYNTAX):
        text = q if "___" not in q else f"Fill in the blank: {q}"
        out.append(make_q(f"C3.3-S{i + 1:03d}", "C3.3", text, c, d, e, rng=rng, topic=topic,
                          fmt="fill" if "___" in q else "mcq", source=SRC, status="reviewed"))
    return out


def passage_items(rng):
    out, stimuli = [], {}
    for p in PASSAGES:
        sid = f"C3.1-{p['id']}"
        stimuli[sid] = {"type": "passage", "title": p["title"], "text": p["text"]}
        for j, (topic, q, c, d, e) in enumerate(p["questions"]):
            out.append(make_q(f"{sid}-Q{j + 1}", "C3.1", q, c, d, e, rng=rng, topic=topic, stimulus=sid, source=SRC, status="reviewed"))
    return out, stimuli


def main():
    rng = random.Random("partc")
    vocab = vocab_items(rng) + one_word_items(rng) + confusable_items(rng)
    syntax = syntax_items(rng)
    comp, stimuli = passage_items(rng)
    dump_json(CONTENT / "authored" / "C3.2-vocabulary.json", {"questions": vocab})
    dump_json(CONTENT / "authored" / "C3.3-syntax.json", {"questions": syntax})
    dump_json(CONTENT / "authored" / "C3.1-comprehension.json", {"questions": comp})
    sf = CONTENT / "stimuli.json"
    existing = load_json(sf)["stimuli"] if sf.exists() else {}
    existing.update(stimuli)
    dump_json(sf, {"stimuli": existing})
    print(f"vocabulary {len(vocab)}, syntax {len(syntax)}, comprehension {len(comp)} ({len(stimuli)} passages)")


if __name__ == "__main__":
    main()
