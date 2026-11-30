"""Shared helpers for the Section Officer question bank (stdlib only)."""
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SYLLABUS = json.loads((ROOT / "syllabus" / "syllabus.json").read_text(encoding="utf-8"))
UNITS = {u["code"]: u for u in SYLLABUS["units"]}
CONTENT = ROOT / "content"
DATA = ROOT / "data"

NP_DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def np_num(x):
    """Convert Arabic digits in a value to Devanagari digits."""
    return str(x).translate(NP_DIGITS)


def norm(text):
    """Normalised key for duplicate detection."""
    return re.sub(r"[\W_]+", "", str(text).lower())


def make_q(qid, unit, question, correct, distractors, explanation, *, rng=None,
           question_np=None, correct_np=None, distractors_np=None, explanation_np=None,
           level=1, fmt="mcq", difficulty="medium", source="Generated practice item",
           status="generated", topic=None, table=None, figure=None, stimulus=None,
           option_svgs=None):
    """Build one question dict. The correct option is placed at a random position."""
    rng = rng or random
    texts = [str(correct)] + [str(d) for d in distractors]
    if len(texts) != 4 or len(set(texts)) != 4:
        raise ValueError(f"{qid}: need 4 distinct options, got {texts}")
    np_texts = None
    if correct_np is not None:
        np_texts = [str(correct_np)] + [str(d) for d in distractors_np]
    svgs = option_svgs  # list aligned with texts (correct first) or None
    order = list(range(4))
    rng.shuffle(order)
    options = []
    for pos, src in enumerate(order):
        o = {"id": f"{qid}_O{pos + 1}", "text": texts[src]}
        if np_texts:
            o["text_np"] = np_texts[src]
        if svgs:
            o["svg"] = svgs[src]
        options.append(o)
    q = {
        "id": qid,
        "unit": unit,
        "part": unit[0],
        "subject": UNITS[unit]["name"],
        "topic": topic or UNITS[unit]["name"],
        "level": level,
        "format": fmt,
        "difficulty": difficulty,
        "question": question,
        "options": options,
        "answer": order.index(0),
        "explanation": explanation,
        "source": source,
        "status": status,
    }
    if question_np:
        q["question_np"] = question_np
    if explanation_np:
        q["explanation_np"] = explanation_np
    if table:
        q["table"] = table
    if figure:
        q["figure"] = figure
    if stimulus:
        q["stimulus"] = stimulus
    return q


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump_json(path, obj, compact=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if compact:
        text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    else:
        text = json.dumps(obj, ensure_ascii=False, indent=1)
    path.write_text(text + "\n", encoding="utf-8")


def iter_content():
    """Yield (file, question) for every authored + generated question file."""
    for f in sorted(CONTENT.rglob("*.json")):
        if f.name == "stimuli.json":
            continue
        doc = load_json(f)
        for q in doc.get("questions", []):
            yield f, q


def load_stimuli():
    f = CONTENT / "stimuli.json"
    return load_json(f).get("stimuli", {}) if f.exists() else {}
