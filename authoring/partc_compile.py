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
from partc_data2 import CORRECTION, HARD_VOCAB, IDIOMS, PASSAGES2, SPELLING  # noqa: E402

SRC = "Original practice item"


def vocab_items(rng, table=VOCAB, prefix="V", diff="medium"):
    out = []
    for i, (w, syn, ant, cl) in enumerate(table):
        pool = [e for e in table if e[3] != cl and e[0] != w]
        # synonym question: antonym is a deliberate trap distractor
        ds = [ant] + [e[1] for e in rng.sample(pool, 2)]
        out.append(make_q(f"C3.2-{prefix}{i * 2 + 1:03d}", "C3.2", f"Choose the word closest in meaning to '{w.upper()}'.", syn, ds,
                          f"'{w}' means '{syn}'; '{ant}' is its opposite.", rng=rng, topic="Synonyms", source=SRC, status="reviewed", difficulty=diff))
        da = [syn] + [e[2] for e in rng.sample(pool, 2)]
        out.append(make_q(f"C3.2-{prefix}{i * 2 + 2:03d}", "C3.2", f"Choose the word most nearly OPPOSITE in meaning to '{w.upper()}'.", ant, da,
                          f"The opposite of '{w}' is '{ant}'; '{syn}' is a synonym.", rng=rng, topic="Antonyms", source=SRC, status="reviewed", difficulty=diff))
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


def passage_items(rng, passages=PASSAGES, diff="medium"):
    out, stimuli = [], {}
    for p in passages:
        sid = f"C3.1-{p['id']}"
        stimuli[sid] = {"type": "passage", "title": p["title"], "text": p["text"]}
        for j, (topic, q, c, d, e) in enumerate(p["questions"]):
            out.append(make_q(f"{sid}-Q{j + 1}", "C3.1", q, c, d, e, rng=rng, topic=topic, stimulus=sid, source=SRC, status="reviewed", difficulty=diff))
    return out, stimuli


def batch2_items(rng):
    vocab = vocab_items(rng, HARD_VOCAB, "X", "hard")
    for i, (idiom, meaning, wrong) in enumerate(IDIOMS):
        vocab.append(make_q(f"C3.2-I{i + 1:03d}", "C3.2", f"What does the idiom '{idiom}' mean?", meaning, wrong,
                            f"'{idiom}' means {meaning}.", rng=rng, topic="Idioms and phrases", source=SRC, status="reviewed", difficulty="hard"))
    for i, (word, wrong) in enumerate(SPELLING):
        vocab.append(make_q(f"C3.2-P{i + 1:03d}", "C3.2", "Choose the correctly spelt word.", word, wrong,
                            f"The correct spelling is '{word}'.", rng=rng, topic="Spelling", source=SRC, status="reviewed", difficulty="hard"))
    syntax = [make_q(f"C3.3-E{i + 1:03d}", "C3.3", q, c, d, e, rng=rng, topic=topic, source=SRC, status="reviewed", difficulty="hard")
              for i, (topic, q, c, d, e) in enumerate(CORRECTION)]
    comp, stimuli = passage_items(rng, PASSAGES2, "hard")
    return vocab, syntax, comp, stimuli


def main():
    rng = random.Random("partc")
    vocab = vocab_items(rng) + one_word_items(rng) + confusable_items(rng)
    syntax = syntax_items(rng)
    comp, stimuli = passage_items(rng)
    dump_json(CONTENT / "authored" / "C3.2-vocabulary.json", {"questions": vocab})
    dump_json(CONTENT / "authored" / "C3.3-syntax.json", {"questions": syntax})
    dump_json(CONTENT / "authored" / "C3.1-comprehension.json", {"questions": comp})
    v2, s2, c2, st2 = batch2_items(random.Random("partc-b2"))
    dump_json(CONTENT / "authored" / "C-batch-002.json", {"questions": v2 + s2 + c2})
    stimuli.update(st2)
    print(f"batch 2: vocabulary/idioms/spelling {len(v2)}, correction {len(s2)}, comprehension {len(c2)}")
    sf = CONTENT / "stimuli.json"
    existing = load_json(sf)["stimuli"] if sf.exists() else {}
    existing.update(stimuli)
    dump_json(sf, {"stimuli": existing})
    print(f"vocabulary {len(vocab)}, syntax {len(syntax)}, comprehension {len(comp)} ({len(stimuli)} passages)")


if __name__ == "__main__":
    main()
