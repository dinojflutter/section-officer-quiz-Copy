"""Part B (Aptitude Test) generators. Every answer is computed by code, so items are correct by construction.

Usage: python generators/partb.py [--per-unit 500]
Writes content/generated/B2.1.json ... B2.5.json (deterministic: same seed -> same file).
"""
import datetime
import math
import random
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, make_q, norm, np_num  # noqa: E402

SEED = 2081
SRC = "Generated practice item (answer computed by script)"


def nd(correct, rng, spread=None, positive=True, integer=True):
    """Three distinct numeric distractors near the correct answer."""
    out = set()
    spread = spread or max(2, abs(correct) // 5 or 2)
    tries = 0
    while len(out) < 3 and tries < 200:
        tries += 1
        delta = rng.randint(1, spread) * rng.choice([-1, 1])
        v = correct + delta
        if not integer:
            v = round(v, 2)
        if v != correct and (not positive or v > 0):
            out.add(v)
    while len(out) < 3:
        out.add(correct + len(out) + 10)
    return [fmt(v) for v in out]


def fmt(v):
    if isinstance(v, float):
        return str(int(v)) if v == int(v) else f"{v:g}"
    return str(v)


# ---------------------------------------------------------------- B2.1 Verbal reasoning
WORDS = ["NEPAL", "RIVER", "MONEY", "PAPER", "HOUSE", "TABLE", "CHAIR", "WATER", "LIGHT", "PLANT", "BRAIN", "OFFICE",
         "MARKET", "SCHOOL", "FOREST", "GARDEN", "BUDGET", "POLICY", "SYSTEM", "NATION", "COURT", "LEDGER", "STATE",
         "CLOUD", "STONE", "TIGER", "HONEY", "MANGO", "DRIVE", "GRADE", "FIELD", "PRIDE", "SMART", "QUIET", "WORLD",
         "BLACK", "GREEN", "SOUND", "NORTH", "SOUTH", "TRAIN", "PILOT", "MOTOR", "CABLE", "MEDAL", "VOTER", "AGENT"]
DIRS8 = ["North", "North-East", "East", "South-East", "South", "South-West", "West", "North-West"]
DIRS8_NP = ["उत्तर", "उत्तर-पूर्व", "पूर्व", "दक्षिण-पूर्व", "दक्षिण", "दक्षिण-पश्चिम", "पश्चिम", "उत्तर-पश्चिम"]
NAMES = ["Ram", "Sita", "Hari", "Gita", "Shyam", "Mina", "Bikash", "Asha", "Dipak", "Kamala", "Suresh", "Rita",
         "Prakash", "Sarita", "Anil", "Puja", "Rajan", "Laxmi", "Nabin", "Sunita"]
NAMES_NP = {"Ram": "राम", "Sita": "सीता", "Hari": "हरि", "Gita": "गीता", "Shyam": "श्याम", "Mina": "मिना",
            "Bikash": "विकास", "Asha": "आशा", "Dipak": "दीपक", "Kamala": "कमला", "Suresh": "सुरेश", "Rita": "रीता",
            "Prakash": "प्रकाश", "Sarita": "सरिता", "Anil": "अनिल", "Puja": "पूजा", "Rajan": "राजन", "Laxmi": "लक्ष्मी",
            "Nabin": "नवीन", "Sunita": "सुनिता"}


def t_number_series(rng):
    kind = rng.choice(["ap", "gp", "sq", "cube", "mc", "second", "alt"])
    if kind == "ap":
        a, d = rng.randint(2, 60), rng.choice([3, 4, 6, 7, 9, 11, 12, 13, 15])
        s = [a + i * d for i in range(6)]
        rule, rule_np = f"each term increases by {d}", f"प्रत्येक पद {np_num(d)} ले बढ्छ"
    elif kind == "gp":
        a, r = rng.randint(1, 7), rng.choice([2, 3])
        s = [a * r ** i for i in range(6)]
        rule, rule_np = f"each term is multiplied by {r}", f"प्रत्येक पदलाई {np_num(r)} ले गुणन गरिन्छ"
    elif kind == "sq":
        n = rng.randint(2, 15)
        s = [(n + i) ** 2 for i in range(6)]
        rule, rule_np = f"squares of consecutive numbers starting from {n}", f"{np_num(n)} देखि क्रमागत सङ्ख्याका वर्ग"
    elif kind == "cube":
        n = rng.randint(1, 6)
        s = [(n + i) ** 3 for i in range(6)]
        rule, rule_np = f"cubes of consecutive numbers starting from {n}", f"{np_num(n)} देखि क्रमागत सङ्ख्याका घन"
    elif kind == "mc":
        a, m, c = rng.randint(1, 6), 2, rng.choice([1, 2, 3, -1])
        s = [a]
        for _ in range(5):
            s.append(s[-1] * m + c)
        rule = f"each term = previous term × {m} {'+' if c > 0 else '−'} {abs(c)}"
        rule_np = f"प्रत्येक पद = अघिल्लो पद × {np_num(m)} {'+' if c > 0 else '−'} {np_num(abs(c))}"
        if s[1] <= s[0]:
            return None
    elif kind == "second":
        a, d, e = rng.randint(1, 30), rng.randint(1, 6), rng.choice([1, 2, 3])
        s = [a]
        for i in range(5):
            s.append(s[-1] + d + i * e)
        rule = f"differences are {d}, {d + e}, {d + 2 * e}, … (increasing by {e})"
        rule_np = f"अन्तरहरू {np_num(d)}, {np_num(d + e)}, {np_num(d + 2 * e)}, … ({np_num(e)} ले बढ्दै)"
    else:
        a, d1, b, d2 = rng.randint(1, 20), rng.randint(2, 5), rng.randint(30, 60), rng.randint(2, 5)
        s = []
        for i in range(3):
            s += [a + i * d1, b - i * d2]
        rule = f"two alternating series: {a}, {a + d1}, {a + 2 * d1}, … and {b}, {b - d2}, {b - 2 * d2}, …"
        rule_np = f"एकान्तर दुई शृङ्खला: {np_num(a)}, {np_num(a + d1)}, … र {np_num(b)}, {np_num(b - d2)}, …"
    missing_mid = rng.random() < 0.35 and kind != "alt"
    if missing_mid:
        k = rng.randint(1, 4)
        shown = [str(x) if i != k else "?" for i, x in enumerate(s[:6])]
        ans = s[k]
        q = f"Find the missing number in the series: {', '.join(shown)}"
        qn = f"दिइएको शृङ्खलामा छुटेको सङ्ख्या पत्ता लगाउनुहोस्: {', '.join(shown)}"
    else:
        ans = s[5]
        q = f"What comes next in the series? {', '.join(map(str, s[:5]))}, ?"
        qn = f"दिइएको शृङ्खलामा अर्को सङ्ख्या कुन हुन्छ? {', '.join(map(str, s[:5]))}, ?"
    return dict(q=q, qn=qn, c=ans, d=nd(ans, rng, max(3, abs(ans) // 8)),
                e=f"The rule is: {rule}. Hence the answer is {ans}.", en=f"नियम: {rule_np}। त्यसैले उत्तर {np_num(ans)} हो।",
                topic="Number series", diff="medium" if kind in ("second", "alt", "mc") else "easy")


def t_letter_series(rng):
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if rng.random() < 0.5:
        step = rng.choice([2, 3, 4, 5])
        start = rng.randint(0, 25 - step * 5)
        seq = [A[start + i * step] for i in range(6)]
        q_items = ", ".join(seq[:5])
        ans = seq[5]
        wrong = {A[(start + 5 * step + k) % 26] for k in (-1, 1, 2, -2)} - {ans}
        rule = f"each letter moves {step} places forward"
        rule_np = f"प्रत्येक अक्षर {np_num(step)} स्थान अगाडि सर्छ"
    else:
        start = rng.randint(0, 8)
        step = rng.choice([1, 2])
        seq = [A[start + i * step] + A[25 - start - i * step] for i in range(5)]
        q_items = ", ".join(seq[:4])
        ans = seq[4]
        a1, a2 = ans
        wrong = {a1 + A[(A.index(a2) + 1) % 26], A[(A.index(a1) + 1) % 26] + a2, a2 + a1, a1 + A[(A.index(a2) - 2) % 26]} - {ans}
        rule = f"first letters move {step} forward, second letters move {step} backward from Z"
        rule_np = f"पहिलो अक्षर {np_num(step)} अगाडि र दोस्रो अक्षर Z बाट {np_num(step)} पछाडि सर्छ"
    wrong = list(wrong)[:3]
    if len(wrong) < 3:
        return None
    return dict(q=f"Which letter group comes next? {q_items}, ?", qn=f"अर्को अक्षर समूह कुन हुन्छ? {q_items}, ?",
                c=ans, d=wrong, e=f"Rule: {rule}. Answer: {ans}.", en=f"नियम: {rule_np}। उत्तर: {ans}।",
                topic="Letter series", diff="easy")


def shift(word, k):
    return "".join(chr((ord(ch) - 65 + k) % 26 + 65) for ch in word)


def t_coding(rng):
    w1, w2 = rng.sample(WORDS, 2)
    if rng.random() < 0.7:
        k = rng.choice([1, 2, 3, -1, -2])
        c1, ans = shift(w1, k), shift(w2, k)
        wrong = [shift(w2, k + 1), shift(w2, k - 1 if k - 1 != 0 else k + 2), shift(w2, -k)[::-1]]
        how = f"each letter is shifted {abs(k)} place{'s' if abs(k) > 1 else ''} {'forward' if k > 0 else 'backward'}"
        how_np = f"प्रत्येक अक्षर {np_num(abs(k))} स्थान {'अगाडि' if k > 0 else 'पछाडि'} सारिएको छ"
    else:
        k = rng.choice([1, 2])
        c1, ans = shift(w1[::-1], k), shift(w2[::-1], k)
        wrong = [w2[::-1], shift(w2, k), shift(w2[::-1], k + 1)]
        how = f"the word is reversed and each letter is shifted {k} place{'s' if k > 1 else ''} forward"
        how_np = f"शब्दलाई उल्टो क्रममा लेखी प्रत्येक अक्षर {np_num(k)} स्थान अगाडि सारिएको छ"
    if len({ans, *wrong}) < 4:
        return None
    return dict(q=f"In a certain code, {w1} is written as {c1}. How is {w2} written in that code?",
                qn=f"कुनै सङ्केतमा {w1} लाई {c1} लेखिन्छ भने सोही सङ्केतमा {w2} लाई कसरी लेखिन्छ?",
                c=ans, d=wrong, e=f"In the code, {how}. So {w2} → {ans}.", en=f"सङ्केतमा {how_np}। त्यसैले {w2} → {ans}।",
                topic="Coding-decoding", diff="medium")


def t_alphabet_position(rng):
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if rng.random() < 0.5:
        n = rng.randint(3, 22)
        ans = A[::-1][n - 1]
        q = f"If the English alphabet is written in reverse order, which letter will be {ordinal(n)} from the left?"
        qn = f"अङ्ग्रेजी वर्णमालालाई उल्टो क्रममा लेख्दा बायाँबाट {np_num(n)}औँ अक्षर कुन हुन्छ?"
        e = f"In reverse order, the {ordinal(n)} letter from the left is the {ordinal(27 - n)} letter of the normal alphabet: {ans}."
        en = f"उल्टो क्रममा बायाँबाट {np_num(n)}औँ अक्षर सामान्य क्रमको {np_num(27 - n)}औँ अक्षर हो: {ans}।"
        idx = 26 - n
    else:
        n, m = rng.randint(5, 15), rng.randint(2, 9)
        side = rng.choice(["right", "left"])
        idx = n - 1 + (m if side == "right" else -m)
        if not 0 <= idx < 26:
            return None
        ans = A[idx]
        q = f"Which letter is {ordinal(m)} to the {side} of the {ordinal(n)} letter from the left in the English alphabet?"
        qn = f"अङ्ग्रेजी वर्णमालामा बायाँबाट {np_num(n)}औँ अक्षरको {'दायाँ' if side == 'right' else 'बायाँ'} तर्फ {np_num(m)}औँ अक्षर कुन हो?"
        e = f"The {ordinal(n)} letter is {A[n - 1]}; moving {m} to the {side} gives position {idx + 1}: {ans}."
        en = f"{np_num(n)}औँ अक्षर {A[n - 1]} हो; {np_num(m)} स्थान सर्दा {np_num(idx + 1)}औँ स्थान: {ans}।"
    wrong = [A[(idx + k) % 26] for k in (1, -1, 2)]
    return dict(q=q, qn=qn, c=ans, d=wrong, e=e, en=en, topic="Alphabet test", diff="easy")


def ordinal(n):
    return f"{n}{'th' if 11 <= n % 100 <= 13 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25), (15, 20, 25)]


def t_direction_distance(rng):
    a, b, c = rng.choice(TRIPLES)
    k = rng.randint(1, 3)
    # walk: first leg y, turn, leg x, optionally a back-leg that cancels part of y
    first_dir = rng.choice([0, 2, 4, 6])  # N E S W
    turn = rng.choice([2, -2])  # right / left 90
    extra = rng.randint(2, 9)
    legs = [(first_dir, b + extra), ((first_dir + turn) % 8, a), ((first_dir + 4) % 8, extra)]
    vec = {0: (0, 1), 2: (1, 0), 4: (0, -1), 6: (-1, 0)}
    x = sum(vec[d][0] * L for d, L in legs) * k
    y = sum(vec[d][1] * L for d, L in legs) * k
    dist = c * k
    assert round(math.hypot(x, y)) == dist
    ang = (math.degrees(math.atan2(x, y)) + 360) % 360
    dir_idx = round(ang / 45) % 8
    name = rng.choice(NAMES)
    turn_word = "right" if turn == 2 else "left"
    turn_np = "दायाँ" if turn == 2 else "बायाँ"
    steps_en = f"{name} walks {legs[0][1] * k} km towards {DIRS8[legs[0][0]]}, turns {turn_word} and walks {legs[1][1] * k} km, then turns {turn_word} again and walks {legs[2][1] * k} km."
    steps_np = f"{NAMES_NP[name]} {DIRS8_NP[legs[0][0]]} तर्फ {np_num(legs[0][1] * k)} कि.मि. हिँड्छन्, {turn_np} मोडिएर {np_num(legs[1][1] * k)} कि.मि. हिँड्छन्, फेरि {turn_np} मोडिएर {np_num(legs[2][1] * k)} कि.मि. हिँड्छन्।"
    if rng.random() < 0.6:
        return dict(q=steps_en + " How far is the person from the starting point?",
                    qn=steps_np + " उनी सुरु बिन्दुबाट कति टाढा छन्?",
                    c=f"{dist} km", d=[f"{(a + b) * k} km", f"{(b + extra) * k} km", f"{(c + 1) * k} km"],
                    e=f"Net displacement is {abs(x)} km and {abs(y)} km at right angles; distance = √({abs(x)}² + {abs(y)}²) = {dist} km.",
                    en=f"कुल विस्थापन {np_num(abs(x))} र {np_num(abs(y))} कि.मि. समकोणमा छ; दूरी = {np_num(dist)} कि.मि.।",
                    topic="Direction and distance", diff="medium")
    wrong_idx = [(dir_idx + s) % 8 for s in (2, 4, -2)]
    return dict(q=steps_en + " In which direction is the person now from the starting point?",
                qn=steps_np + " उनी अहिले सुरु बिन्दुबाट कुन दिशामा छन्?",
                c=DIRS8[dir_idx], d=[DIRS8[i] for i in wrong_idx], cn=DIRS8_NP[dir_idx], dn=[DIRS8_NP[i] for i in wrong_idx],
                e=f"Net movement: {abs(x)} km {'East' if x > 0 else 'West'} and {abs(y)} km {'North' if y > 0 else 'South'}, so the person is {DIRS8[dir_idx]} of the start.",
                en=f"कुल चाल: {np_num(abs(x))} कि.मि. {'पूर्व' if x > 0 else 'पश्चिम'} र {np_num(abs(y))} कि.मि. {'उत्तर' if y > 0 else 'दक्षिण'}; त्यसैले {DIRS8_NP[dir_idx]}।",
                topic="Direction and distance", diff="medium")


def t_facing(rng):
    start = rng.randrange(8)
    moves = [(rng.choice([45, 90, 135, 180]), rng.choice(["clockwise", "anticlockwise"])) for _ in range(rng.randint(2, 3))]
    cur = start
    for deg, way in moves:
        cur = (cur + (deg // 45) * (1 if way == "clockwise" else -1)) % 8
    if cur == start:
        return None
    desc = ", then ".join(f"{d}° {w}" for d, w in moves)
    desc_np = ", त्यसपछि ".join(f"{np_num(d)}° {'घडीको दिशामा' if w == 'clockwise' else 'घडीको विपरीत दिशामा'}" for d, w in moves)
    wrong = list({(cur + s) % 8 for s in (1, -1, 2, 4)} - {cur})[:3]
    return dict(q=f"A man is facing {DIRS8[start]}. He turns {desc}. Which direction is he facing now?",
                qn=f"एक व्यक्ति {DIRS8_NP[start]} तर्फ फर्केका छन्। उनी {desc_np} घुम्छन्। अब उनी कुन दिशातर्फ फर्केका छन्?",
                c=DIRS8[cur], d=[DIRS8[i] for i in wrong], cn=DIRS8_NP[cur], dn=[DIRS8_NP[i] for i in wrong],
                e=f"Count 45° steps (clockwise +, anticlockwise −) from {DIRS8[start]}: the final direction is {DIRS8[cur]}.",
                en=f"{DIRS8_NP[start]} बाट ४५° का पाइला गन्दा (घडीको दिशा +, विपरीत −) अन्तिम दिशा {DIRS8_NP[cur]} हुन्छ।",
                topic="Direction sense", diff="medium")


def t_ranking(rng):
    name = rng.choice(NAMES)
    nn = NAMES_NP[name]
    kind = rng.randrange(3)
    if kind == 0:
        p, q = rng.randint(5, 30), rng.randint(5, 30)
        ans = p + q - 1
        return dict(q=f"{name} is {ordinal(p)} from the top and {ordinal(q)} from the bottom in a class. How many students are there in the class?",
                    qn=f"एउटा कक्षामा {nn} माथिबाट {np_num(p)}औँ र तलबाट {np_num(q)}औँ स्थानमा छन्। कक्षामा जम्मा कति विद्यार्थी छन्?",
                    c=ans, d=[p + q, p + q + 1, p + q - 2], e=f"Total = {p} + {q} − 1 = {ans}.", en=f"जम्मा = {np_num(p)} + {np_num(q)} − १ = {np_num(ans)}।",
                    topic="Ranking order", diff="easy")
    if kind == 1:
        n, k = rng.randint(20, 60), rng.randint(4, 18)
        ans = n - k + 1
        return dict(q=f"In a row of {n} students, {name} is {ordinal(k)} from the left end. What is {name}'s position from the right end?",
                    qn=f"{np_num(n)} जना विद्यार्थीको लाइनमा {nn} बायाँबाट {np_num(k)}औँ स्थानमा छन्। दायाँबाट उनको स्थान कति हो?",
                    c=ordinal(ans), d=[ordinal(n - k), ordinal(n - k + 2), ordinal(n - k - 1)],
                    cn=f"{np_num(ans)}औँ", dn=[f"{np_num(n - k)}औँ", f"{np_num(n - k + 2)}औँ", f"{np_num(n - k - 1)}औँ"],
                    e=f"Position from right = {n} − {k} + 1 = {ans}.", en=f"दायाँबाट स्थान = {np_num(n)} − {np_num(k)} + १ = {np_num(ans)}।",
                    topic="Ranking order", diff="easy")
    a, b = rng.randint(6, 20), rng.randint(6, 20)
    between = rng.randint(3, 9)
    other = rng.choice([x for x in NAMES if x != name])
    ans = a + b + between
    return dict(q=f"In a row, {name} is {ordinal(a)} from the left and {other} is {ordinal(b)} from the right. If there are {between} students between them and {name} is to the left of {other}, how many students are in the row?",
                qn=f"एउटा लाइनमा {nn} बायाँबाट {np_num(a)}औँ र {NAMES_NP[other]} दायाँबाट {np_num(b)}औँ स्थानमा छन्। उनीहरूबीच {np_num(between)} जना छन् र {nn} {NAMES_NP[other]} को बायाँ छन् भने लाइनमा जम्मा कति जना छन्?",
                c=ans, d=[ans - 1, ans + 1, ans - 2], e=f"Total = {a} + {between} + {b} = {ans}.", en=f"जम्मा = {np_num(a)} + {np_num(between)} + {np_num(b)} = {np_num(ans)}।",
                topic="Ranking order", diff="medium")


FUNCS = [
    ("x²", lambda x: x * x), ("x³", lambda x: x ** 3), ("x² + 1", lambda x: x * x + 1), ("x² − 1", lambda x: x * x - 1),
    ("2x + 1", lambda x: 2 * x + 1), ("3x − 1", lambda x: 3 * x - 1), ("x(x + 1)", lambda x: x * (x + 1)),
    ("x³ + 1", lambda x: x ** 3 + 1), ("x² + x", lambda x: x * x + x), ("x² + 2", lambda x: x * x + 2), ("4x", lambda x: 4 * x),
    ("x² − x", lambda x: x * x - x), ("2x²", lambda x: 2 * x * x),
]


def t_number_analogy(rng):
    name, f = rng.choice(FUNCS)
    x1, x2, x3 = rng.sample(range(2, 13), 3)
    matches = [n for n, g in FUNCS if g(x1) == f(x1) and g(x2) == f(x2) and g(x3) != f(x3)]
    if matches:
        return None
    ans = f(x3)
    return dict(q=f"Find the missing number: {x1} : {f(x1)} :: {x2} : {f(x2)} :: {x3} : ?",
                qn=f"छुटेको सङ्ख्या पत्ता लगाउनुहोस्: {x1} : {f(x1)} :: {x2} : {f(x2)} :: {x3} : ?",
                c=ans, d=nd(ans, rng, max(3, ans // 10)), e=f"The rule is x → {name}; for {x3} the answer is {ans}.",
                en=f"नियम x → {name}; {np_num(x3)} का लागि उत्तर {np_num(ans)}।", topic="Number analogy", diff="medium")


def is_prime(n):
    return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))


def t_odd_number(rng):
    kind = rng.randrange(3)
    if kind == 0:
        primes = [p for p in range(11, 100) if is_prime(p)]
        trick = [51, 57, 87, 91, 69, 77, 93, 39, 49, 33, 63, 81]
        group, odd = rng.sample(primes, 3), rng.choice(trick)
        why, why_np = f"all others are prime numbers; {odd} is composite", f"अरू सबै रूढ सङ्ख्या हुन्; {np_num(odd)} संयुक्त सङ्ख्या हो"
    elif kind == 1:
        sq = [n * n for n in range(4, 20)]
        group = rng.sample(sq, 3)
        odd = rng.choice(sq) + rng.choice([1, 2, -1, 3])
        if odd in sq:
            return None
        why, why_np = f"all others are perfect squares; {odd} is not", f"अरू सबै पूर्ण वर्ग हुन्; {np_num(odd)} होइन"
    else:
        m = rng.choice([6, 7, 8, 9, 11, 13])
        group = [m * k for k in rng.sample(range(3, 15), 3)]
        odd = m * rng.randint(3, 14) + rng.randint(1, m - 1)
        why, why_np = f"all others are multiples of {m}; {odd} is not", f"अरू सबै {np_num(m)} का गुणज हुन्; {np_num(odd)} होइन"
    if odd in group:
        return None
    return dict(q="Which number does not belong to the group?", qn="समूहमा नमिल्ने सङ्ख्या कुन हो?",
                c=odd, d=group, e=f"Odd one out: {odd} — {why}.", en=f"नमिल्ने सङ्ख्या {np_num(odd)} — {why_np}।",
                topic="Classification", diff="medium")


# ---------------------------------------------------------------- B2.2 Non-verbal reasoning (SVG)
SVG_OPEN = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{pw}" height="{ph}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'


def svg(body, w=100, h=100, pw=None, ph=None):
    return SVG_OPEN.format(w=w, h=h, pw=pw or w, ph=ph or h) + body + "</svg>"


ASYM = "FGJKLNPQRSZ234579"


def text_svg(s, transform=""):
    w = 24 * len(s) + 16
    cx, cy = w / 2, 30
    t = f' transform="translate({cx} {cy}) {transform} translate({-cx} {-cy})"' if transform else ""
    return svg(f'<g{t}><text x="{cx}" y="42" text-anchor="middle" font-family="monospace" font-size="34" fill="currentColor" stroke="none">{s}</text></g>', w=w, h=60, pw=w, ph=60)


def t_mirror(rng):
    n = rng.randint(4, 6)
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    s = "".join(rng.choice(chars) for _ in range(n))
    if sum(ch in ASYM for ch in s) < 2 or s == s[::-1]:
        return None
    water = rng.random() < 0.4
    fig = text_svg(s)
    mirror, wimg, rot, rev = text_svg(s, "scale(-1 1)"), text_svg(s, "scale(1 -1)"), text_svg(s, "scale(-1 -1)"), text_svg(s[::-1])
    if water:
        opts = [(wimg, "Water image (flipped top-to-bottom)"), (mirror, "Mirror image (flipped left-to-right)"),
                (rot, "Rotated 180°"), (rev, "Letters in reverse order, not flipped")]
        q, qn = "Which option shows the correct water image of the given figure?", "दिइएको चित्रको सही पानी-छाया (water image) कुन हो?"
        e, en = "A water image flips the figure top-to-bottom; left and right stay unchanged.", "पानी-छायामा चित्र माथि-तल उल्टिन्छ; दायाँ-बायाँ उस्तै रहन्छ।"
    else:
        opts = [(mirror, "Mirror image (flipped left-to-right)"), (wimg, "Water image (flipped top-to-bottom)"),
                (rot, "Rotated 180°"), (rev, "Letters in reverse order, not flipped")]
        q, qn = "A mirror is placed vertically on the right of the figure. Which option shows its mirror image?", "दिइएको चित्रको दायाँपट्टि ठाडो ऐना राख्दा देखिने ऐना-छाया कुन हो?"
        e, en = "A vertical mirror flips the figure left-to-right: the order of characters reverses and each character is laterally inverted.", "ठाडो ऐनाले चित्रलाई दायाँ-बायाँ उल्टाउँछ: अक्षरको क्रम उल्टिन्छ र प्रत्येक अक्षर पनि उल्टिन्छ।"
    return dict(q=q, qn=qn, c=opts[0][1], d=[o[1] for o in opts[1:]], svgs=[o[0] for o in opts], figure=fig, e=e, en=en,
                topic="Mirror and water images", diff="medium")


def arrow_svg(angle, corner=None, size=70):
    dot = ""
    if corner is not None:
        cx, cy = [(15, 15), (85, 15), (85, 85), (15, 85)][corner]
        dot = f'<circle cx="{cx}" cy="{cy}" r="6" fill="currentColor" stroke="none"/>'
    return svg(f'<rect x="4" y="4" width="92" height="92" rx="6" stroke-width="1.5"/>{dot}'
               f'<g transform="rotate({angle} 50 50)"><line x1="50" y1="78" x2="50" y2="24"/><polyline points="38,36 50,22 62,36"/></g>',
               pw=size, ph=size)


def t_rotation_series(rng):
    a0, step = rng.choice(range(0, 360, 45)), rng.choice([45, 90, 135, -45, -90])
    use_dot = rng.random() < 0.6
    c0, cstep = rng.randrange(4), rng.choice([1, -1])
    frames = [arrow_svg((a0 + i * step) % 360, (c0 + i * cstep) % 4 if use_dot else None) for i in range(4)]
    ans_a, ans_c = (a0 + 4 * step) % 360, (c0 + 4 * cstep) % 4
    cands = [(ans_a, ans_c), ((ans_a + 45) % 360, ans_c), ((ans_a + 180) % 360, ans_c)]
    cands.append((ans_a, (ans_c + 1) % 4) if use_dot else ((ans_a - 90) % 360, ans_c))
    if len(set(cands)) < 4:
        return None
    labels = [f"Arrow at {a}°" + (f", dot in corner {c + 1}" if use_dot else "") for a, c in cands]
    fig = svg("".join(f'<g transform="translate({i * 110} 0)">{f.replace(SVG_OPEN.format(w=100, h=100, pw=70, ph=70), "").replace("</svg>", "")}</g>' for i, f in enumerate(frames)) +
              '<text x="455" y="62" font-size="40" fill="currentColor" stroke="none" font-family="sans-serif">?</text>', w=490, h=100, pw=343, ph=70)
    rule = f"the arrow rotates {abs(step)}° {'clockwise' if step > 0 else 'anticlockwise'} each step"
    rule_np = f"तीर प्रत्येक पटक {np_num(abs(step))}° {'घडीको दिशामा' if step > 0 else 'घडीको विपरीत दिशामा'} घुम्छ"
    if use_dot:
        rule += f" and the dot moves one corner {'clockwise' if cstep > 0 else 'anticlockwise'}"
        rule_np += f" र थोप्लो एक कुना {'घडीको दिशामा' if cstep > 0 else 'विपरीत दिशामा'} सर्छ"
    return dict(q="Which figure comes next in the series?", qn="शृङ्खलामा अर्को चित्र कुन हुन्छ?", figure=fig,
                c=labels[0], d=labels[1:], svgs=[arrow_svg(a, c if use_dot else None) for a, c in cands],
                e=f"In the series, {rule}.", en=f"शृङ्खलामा {rule_np}।", topic="Figure series", diff="medium")


def polygon_svg(sides, rot=0, size=70, filled=False):
    pts = []
    for i in range(sides):
        t = math.radians(rot - 90 + 360 * i / sides)
        pts.append(f"{50 + 38 * math.cos(t):.1f},{50 + 38 * math.sin(t):.1f}")
    fill = ' fill="currentColor" fill-opacity="0.25"' if filled else ""
    return svg(f'<polygon points="{" ".join(pts)}"{fill}/>', pw=size, ph=size)


def strip(s):
    return s[s.index(">") + 1:-len("</svg>")]


def t_polygon_series(rng):
    n0 = rng.randint(3, 5)
    fill_alt = rng.random() < 0.5
    frames = [polygon_svg(n0 + i, filled=fill_alt and i % 2 == 0) for i in range(4)]
    ans = n0 + 4
    cands = [ans, ans + 1, ans - 1, ans - 2] if ans - 2 != n0 + 3 else [ans, ans + 1, ans - 1, ans + 2]
    cands = list(dict.fromkeys(cands))
    if len(cands) < 4 or min(cands) < 3:
        return None
    fill_next = fill_alt and True  # frame index 4 is even -> filled
    fig = svg("".join(f'<g transform="translate({i * 110} 0)">{strip(f)}</g>' for i, f in enumerate(frames)) +
              '<text x="455" y="62" font-size="40" fill="currentColor" stroke="none" font-family="sans-serif">?</text>', w=490, h=100, pw=343, ph=70)
    names = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 6: "hexagon", 7: "heptagon", 8: "octagon", 9: "nonagon", 10: "decagon"}
    return dict(q="Which figure comes next in the series?", qn="शृङ्खलामा अर्को चित्र कुन हुन्छ?", figure=fig,
                c=f"{names[ans].capitalize()} ({ans} sides)", d=[f"{names[x].capitalize()} ({x} sides)" for x in cands[1:]],
                svgs=[polygon_svg(x, filled=fill_next) for x in cands],
                e=f"Each figure has one more side than the previous one, so the next figure has {ans} sides" + (" and is shaded (shading alternates)." if fill_alt else "."),
                en=f"प्रत्येक चित्रमा अघिल्लोभन्दा एउटा भुजा बढी छ, त्यसैले अर्को चित्रमा {np_num(ans)} भुजा हुन्छन्।",
                topic="Figure series", diff="easy")


def t_count_squares(rng):
    n = rng.randint(2, 6)
    ans = sum(k * k for k in range(1, n + 1))
    step = 90 / n
    lines = "".join(f'<line x1="{5 + i * step:.1f}" y1="5" x2="{5 + i * step:.1f}" y2="95"/><line x1="5" y1="{5 + i * step:.1f}" x2="95" y2="{5 + i * step:.1f}"/>' for i in range(n + 1))
    return dict(q=f"How many squares are there in the given figure (a {n} × {n} grid)?", qn=f"दिइएको चित्र ({np_num(n)} × {np_num(n)} जाली) मा जम्मा कति वर्ग छन्?",
                figure=svg(lines, pw=150, ph=150), c=ans, d=[n * n, ans + 1, ans - n],
                e=f"Squares of every size: " + " + ".join(f"{k}²" for k in range(n, 0, -1)) + f" = {ans}.",
                en="सबै आकारका वर्ग: " + " + ".join(f"{np_num(k)}²" for k in range(n, 0, -1)) + f" = {np_num(ans)}।",
                topic="Figure counting", diff="medium")


def t_count_triangles(rng):
    m, h = rng.randint(1, 5), rng.randint(0, 2)
    ans = (h + 1) * (m + 1) * (m + 2) // 2
    apex, L, R = (50, 6), (6, 94), (94, 94)
    body = f'<polygon points="50,6 6,94 94,94"/>'
    for i in range(1, m + 1):
        x = 6 + 88 * i / (m + 1)
        body += f'<line x1="50" y1="6" x2="{x:.1f}" y2="94"/>'
    for j in range(1, h + 1):
        y = 6 + 88 * j / (h + 1) * 0.999
        t = (y - 6) / 88
        body += f'<line x1="{50 - 44 * t:.1f}" y1="{y:.1f}" x2="{50 + 44 * t:.1f}" y2="{y:.1f}"/>'
    if len({ans, ans + 1, ans - 1, ans + m + 1}) < 4:
        return None
    desc = f"{m} line{'s' if m > 1 else ''} from the top vertex to the base" + (f" and {h} line{'s' if h > 1 else ''} parallel to the base" if h else "")
    return dict(q=f"How many triangles are there in the given figure ({desc})?", qn="दिइएको चित्रमा जम्मा कति त्रिभुज छन्?",
                figure=svg(body, pw=150, ph=150), c=ans, d=[ans + 1, ans - 1 if ans > 2 else ans + 3, ans + m + 1],
                e=f"With {m + 2} lines meeting at the apex there are C({m + 2},2) = {(m + 1) * (m + 2) // 2} triangles in each of the {h + 1} horizontal layer(s): total {ans}.",
                en=f"शीर्षमा मिल्ने {np_num(m + 2)} रेखाले प्रत्येक तहमा {np_num((m + 1) * (m + 2) // 2)} त्रिभुज बनाउँछन्; {np_num(h + 1)} तह: जम्मा {np_num(ans)}।",
                topic="Figure counting", diff="medium" if h else "easy")


def dots_svg(n, size=60):
    pos = [(25, 25), (75, 25), (25, 75), (75, 75), (50, 50), (50, 20), (50, 80), (20, 50), (80, 50)]
    body = '<rect x="4" y="4" width="92" height="92" rx="6" stroke-width="1.5"/>' + "".join(
        f'<circle cx="{x}" cy="{y}" r="7" fill="currentColor" stroke="none"/>' for x, y in pos[:n])
    return svg(body, pw=size, ph=size)


def t_dot_matrix(rng):
    base, dr, dc = rng.randint(1, 3), rng.choice([1, 2]), rng.choice([1, 2])
    grid = [[base + r * dr + c * dc for c in range(3)] for r in range(3)]
    ans = grid[2][2]
    if ans > 9:
        return None
    cells = ""
    for r in range(3):
        for c in range(3):
            inner = strip(dots_svg(grid[r][c])) if (r, c) != (2, 2) else '<text x="50" y="66" text-anchor="middle" font-size="44" fill="currentColor" stroke="none" font-family="sans-serif">?</text><rect x="4" y="4" width="92" height="92" rx="6" stroke-width="1.5"/>'
            cells += f'<g transform="translate({c * 105} {r * 105})">{inner}</g>'
    cands = [x for x in [ans, ans - 1, ans + 1 if ans < 9 else ans - 3, ans - 2] if 1 <= x <= 9]
    cands = list(dict.fromkeys(cands))[:4]
    if len(cands) < 4:
        return None
    return dict(q="Which figure completes the matrix?", qn="खाली कोठामा कुन चित्र आउँछ?", figure=svg(cells, w=310, h=310, pw=186, ph=186),
                c=f"{ans} dots", d=[f"{x} dots" for x in cands[1:]], svgs=[dots_svg(x) for x in cands],
                e=f"Dots increase by {dc} along each row and by {dr} down each column, so the missing cell has {ans} dots.",
                en=f"प्रत्येक पङ्क्तिमा थोप्ला {np_num(dc)} ले र प्रत्येक स्तम्भमा {np_num(dr)} ले बढ्छन्; त्यसैले {np_num(ans)} थोप्ला।",
                topic="Figure matrix", diff="medium")


def t_odd_figure(rng):
    same, odd = rng.sample([3, 4, 5, 6, 7, 8], 2)
    rots = rng.sample([0, 15, 30, 45, 60, 75], 4)
    figs = [polygon_svg(odd, rots[0])] + [polygon_svg(same, r) for r in rots[1:]]
    labels = [f"{odd}-sided figure"] + [f"{same}-sided figure (rotated {r}°)" for r in rots[1:]]
    return dict(q="Which figure is different from the others?", qn="अरूभन्दा फरक चित्र कुन हो?",
                c=labels[0], d=labels[1:], svgs=figs,
                e=f"Three figures have {same} sides (only rotated); the odd one has {odd} sides.",
                en=f"तीनवटा चित्रमा {np_num(same)} भुजा छन् (केवल घुमाइएको); फरक चित्रमा {np_num(odd)} भुजा छन्।",
                topic="Classification of figures", diff="easy")



# Venn diagram relationship types: (key, label, svg body)
VENN_SHAPES = {
    "nested": ("One inside another inside another", '<circle cx="50" cy="50" r="44"/><circle cx="50" cy="56" r="28"/><circle cx="50" cy="62" r="13"/>'),
    "two_in_one": ("Two separate circles inside a bigger circle", '<circle cx="50" cy="50" r="44"/><circle cx="32" cy="52" r="15"/><circle cx="68" cy="52" r="15"/>'),
    "disjoint": ("Three separate circles", '<circle cx="20" cy="50" r="15"/><circle cx="50" cy="50" r="15"/><circle cx="80" cy="50" r="15"/>'),
    "overlap3": ("Three mutually overlapping circles", '<circle cx="38" cy="40" r="24"/><circle cx="62" cy="40" r="24"/><circle cx="50" cy="62" r="24"/>'),
    "overlap2_sep": ("Two overlapping circles and one separate circle", '<circle cx="28" cy="50" r="20"/><circle cx="52" cy="50" r="20"/><circle cx="85" cy="50" r="12"/>'),
    "in_overlap": ("One circle inside another, both overlapped by a third", '<circle cx="40" cy="50" r="32"/><circle cx="34" cy="50" r="14"/><circle cx="70" cy="50" r="24"/>'),
}
VENN_SETS = {
    "nested": [("Kathmandu", "Nepal", "Asia"), ("Sparrow", "Bird", "Animal"), ("Rose", "Flower", "Plant"), ("Lalitpur", "Bagmati Province", "Nepal"),
               ("Ward", "Municipality", "District"), ("Mango", "Fruit", "Food"), ("Cobra", "Snake", "Reptile"), ("Section Officer", "Gazetted officer", "Civil servant")],
    "two_in_one": [("Men", "Women", "Human beings"), ("Boys", "Girls", "Students"), ("Cows", "Goats", "Animals"), ("Rivers", "Lakes", "Water bodies"),
                   ("Pens", "Pencils", "Stationery"), ("Tea", "Coffee", "Beverages"), ("Wheat", "Rice", "Cereals")],
    "disjoint": [("Cats", "Tables", "Rivers"), ("Pens", "Mountains", "Rice"), ("Buses", "Mangoes", "Doctors"), ("Chairs", "Clouds", "Lions"), ("Books", "Tigers", "Oceans")],
    "overlap3": [("Doctors", "Women", "Singers"), ("Players", "Students", "Musicians"), ("Teachers", "Writers", "Parents"), ("Farmers", "Voters", "Women")],
    "overlap2_sep": [("Teachers", "Women", "Cars"), ("Doctors", "Mothers", "Rivers"), ("Students", "Athletes", "Tables"), ("Engineers", "Singers", "Mountains")],
    "in_overlap": [("Mothers", "Women", "Teachers"), ("Fathers", "Men", "Doctors"), ("Sisters", "Women", "Students"), ("Rhinos", "Animals", "Endangered species")],
}


def t_venn(rng):
    key = rng.choice(list(VENN_SETS))
    items = rng.choice(VENN_SETS[key])
    others = rng.sample([k for k in VENN_SHAPES if k != key], 3)
    keys = [key] + others
    q = f"Which diagram best represents the relationship among: {', '.join(items)}?"
    qn = f"तलका बीचको सम्बन्ध कुन चित्रले सबैभन्दा राम्रोसँग देखाउँछ: {', '.join(items)}?"
    return dict(q=q, qn=qn, c=VENN_SHAPES[key][0], d=[VENN_SHAPES[k][0] for k in others],
                svgs=[svg(VENN_SHAPES[k][1], pw=90, ph=90) for k in keys],
                e=f"Correct diagram: {VENN_SHAPES[key][0].lower()}.", en="सेटहरूको सम्बन्ध (भित्र, छुट्टै वा आंशिक साझा) हेरेर चित्र छान्नुहोस्।",
                topic="Venn diagrams", diff="easy")


# ---------------------------------------------------------------- B2.3 Quantitative aptitude
def t_percent_of(rng):
    p = rng.choice(range(5, 100, 5))
    n = rng.randint(2, 60) * 20
    ans = p * n // 100
    if p * n % 100:
        return None
    return dict(q=f"What is {p}% of {n}?", qn=f"{np_num(n)} को {np_num(p)}% कति हुन्छ?", c=ans, d=nd(ans, rng, max(3, ans // 6)),
                e=f"{p}/100 × {n} = {ans}.", en=f"{np_num(p)}/१०० × {np_num(n)} = {np_num(ans)}।", topic="Percentage", diff="easy")


def t_percent_change(rng):
    a = rng.randint(4, 50) * 20
    p = rng.choice([5, 10, 12, 15, 20, 25, 30, 40, 50])
    up = rng.random() < 0.5
    b = a * (100 + p) // 100 if up else a * (100 - p) // 100
    if a * p % 100:
        return None
    item = rng.choice([("a bag", "एउटा झोला"), ("a kilogram of rice", "एक किलो चामल"), ("a book", "एउटा किताब"), ("a bus ticket", "एउटा बस टिकट")])
    return dict(q=f"The price of {item[0]} changed from Rs. {a} to Rs. {b}. What is the percentage {'increase' if up else 'decrease'}?",
                qn=f"{item[1]}को मूल्य रु. {np_num(a)} बाट रु. {np_num(b)} भयो। मूल्य कति प्रतिशतले {'बढ्यो' if up else 'घट्यो'}?",
                c=f"{p}%", d=[f"{x}%" for x in nd(p, rng, 5)],
                e=f"Change = {abs(b - a)}; {abs(b - a)}/{a} × 100 = {p}%.", en=f"परिवर्तन = {np_num(abs(b - a))}; {np_num(abs(b - a))}/{np_num(a)} × १०० = {np_num(p)}%।",
                topic="Percentage change", diff="easy")


def t_successive(rng):
    x, y = rng.choice([10, 20, 25, 30, 40, 50]), rng.choice([10, 20, 25, 30, 40, 50])
    net = Fraction((100 + x) * (100 - y), 100) - 100
    if net.denominator != 1:
        return None
    net = int(net)
    if net == 0:
        word, word_np, c = "no change", "कुनै परिवर्तन हुँदैन", "No change"
    else:
        word = f"{abs(net)}% {'increase' if net > 0 else 'decrease'}"
        c = word[0].upper() + word[1:]
    d = list({f"{abs(x - y)}% {'increase' if x - y > 0 else 'decrease'}" if x != y else "No change",
              f"{abs(net) + 2}% {'increase' if net >= 0 else 'decrease'}", f"{abs(net)}% {'decrease' if net > 0 else 'increase'}",
              f"{x + y}% increase"} - {c})[:3]
    if len(d) < 3:
        return None
    return dict(q=f"A salary is first increased by {x}% and then decreased by {y}%. What is the net change?",
                qn=f"तलबलाई पहिले {np_num(x)}% ले बढाएर त्यसपछि {np_num(y)}% ले घटाइयो भने कुल परिवर्तन कति हुन्छ?",
                c=c, d=d, e=f"Net factor = {100 + x}/100 × {100 - y}/100 → {net:+d}% overall.",
                en=f"कुल गुणक = {np_num(100 + x)}/१०० × {np_num(100 - y)}/१०० → {np_num(net)}%।", topic="Successive percentage", diff="medium")


def t_profit_loss(rng):
    kind = rng.randrange(3)
    if kind == 0:
        cp = rng.randint(5, 80) * 20
        p = rng.choice([5, 10, 12, 15, 20, 25, -5, -10, -15, -20])
        if cp * p % 100:
            return None
        sp = cp + cp * p // 100
        w = "profit" if p > 0 else "loss"
        return dict(q=f"An article bought for Rs. {cp} is sold for Rs. {sp}. What is the {w} percentage?",
                    qn=f"रु. {np_num(cp)} मा किनेको सामान रु. {np_num(sp)} मा बेचियो। {'नाफा' if p > 0 else 'नोक्सान'} प्रतिशत कति हो?",
                    c=f"{abs(p)}%", d=[f"{x}%" for x in nd(abs(p), rng, 4)],
                    e=f"{w.capitalize()} = {abs(sp - cp)}; {abs(sp - cp)}/{cp} × 100 = {abs(p)}%.",
                    en=f"{'नाफा' if p > 0 else 'नोक्सान'} = {np_num(abs(sp - cp))}; {np_num(abs(sp - cp))}/{np_num(cp)} × १०० = {np_num(abs(p))}%।",
                    topic="Profit and loss", diff="easy")
    if kind == 1:
        cp = rng.randint(5, 80) * 20
        p = rng.choice([10, 15, 20, 25, 30, 40])
        sp = cp * (100 + p) // 100
        if cp * p % 100:
            return None
        return dict(q=f"A shopkeeper buys an item for Rs. {cp} and wants a profit of {p}%. At what price should it be sold?",
                    qn=f"एक पसलेले रु. {np_num(cp)} मा सामान किनेर {np_num(p)}% नाफा राख्न चाहन्छन् भने कति मूल्यमा बेच्नुपर्छ?",
                    c=f"Rs. {sp}", d=[f"Rs. {x}" for x in nd(sp, rng, max(10, sp // 10))],
                    e=f"SP = {cp} × (100 + {p})/100 = Rs. {sp}.", en=f"बिक्री मूल्य = {np_num(cp)} × (१०० + {np_num(p)})/१०० = रु. {np_num(sp)}।",
                    topic="Profit and loss", diff="easy")
    mp = rng.randint(5, 60) * 100
    d1 = rng.choice([10, 20, 25])
    d2 = rng.choice([0, 5, 10])
    sp = Fraction(mp * (100 - d1) * (100 - d2), 10000)
    if sp.denominator != 1:
        return None
    sp = int(sp)
    disc = f"{d1}%" + (f" and a further {d2}%" if d2 else "")
    disc_np = f"{np_num(d1)}%" + (f" र थप {np_num(d2)}%" if d2 else "")
    return dict(q=f"The marked price of a television is Rs. {mp}. A discount of {disc} is given. What is the selling price?",
                qn=f"एउटा टेलिभिजनको अङ्कित मूल्य रु. {np_num(mp)} छ। {disc_np} छुट दिइयो भने बिक्री मूल्य कति हुन्छ?",
                c=f"Rs. {sp}", d=[f"Rs. {mp * (100 - d1 - d2) // 100}" if d2 else f"Rs. {mp - d1 * 10}", f"Rs. {sp + 100}", f"Rs. {sp - 50}"],
                e=f"SP = {mp} × (100 − {d1})/100" + (f" × (100 − {d2})/100" if d2 else "") + f" = Rs. {sp}." + (" Successive discounts are not simply added." if d2 else ""),
                en=f"बिक्री मूल्य = रु. {np_num(sp)}।" + (" क्रमिक छुटलाई सिधै जोडिँदैन।" if d2 else ""), topic="Discount", diff="medium" if d2 else "easy")


def t_interest(rng):
    p = rng.randint(2, 50) * 1000
    r = rng.choice([5, 8, 10, 12, 15, 20])
    t = rng.randint(2, 5)
    if rng.random() < 0.6:
        si = p * r * t // 100
        return dict(q=f"What is the simple interest on Rs. {p} at {r}% per annum for {t} years?",
                    qn=f"रु. {np_num(p)} को वार्षिक {np_num(r)}% ब्याजदरले {np_num(t)} वर्षको साधारण ब्याज कति हुन्छ?",
                    c=f"Rs. {si}", d=[f"Rs. {x}" for x in nd(si, rng, max(50, si // 8))],
                    e=f"SI = P × R × T / 100 = {p} × {r} × {t} / 100 = Rs. {si}.", en=f"साधारण ब्याज = {np_num(p)} × {np_num(r)} × {np_num(t)} / १०० = रु. {np_num(si)}।",
                    topic="Simple interest", diff="easy")
    r = rng.choice([5, 10, 20])
    a = Fraction(p) * Fraction(100 + r, 100) ** 2
    if a.denominator != 1:
        return None
    ci = int(a) - p
    si = p * r * 2 // 100
    return dict(q=f"What is the compound interest on Rs. {p} for 2 years at {r}% per annum, compounded annually?",
                qn=f"रु. {np_num(p)} को वार्षिक {np_num(r)}% चक्रीय ब्याजदरले (वार्षिक चक्रीय) २ वर्षको चक्रीय ब्याज कति हुन्छ?",
                c=f"Rs. {ci}", d=[f"Rs. {si}", f"Rs. {ci + p * r // 100}", f"Rs. {ci - 50}"],
                e=f"Amount = {p} × (1 + {r}/100)² = {int(a)}; CI = {int(a)} − {p} = Rs. {ci}.", en=f"मिश्रधन = {np_num(int(a))}; चक्रीय ब्याज = रु. {np_num(ci)}।",
                topic="Compound interest", diff="medium")


def t_average(rng):
    kind = rng.randrange(3)
    if kind == 0:
        nums = [rng.randint(10, 99) for _ in range(5)]
        s = sum(nums)
        if s % 5:
            nums[0] += 5 - s % 5
            s = sum(nums)
        ans = s // 5
        return dict(q=f"What is the average of {', '.join(map(str, nums))}?", qn=f"{', '.join(map(str, nums))} को औसत कति हुन्छ?",
                    c=ans, d=nd(ans, rng, 4), e=f"Sum = {s}; average = {s}/5 = {ans}.", en=f"योगफल = {np_num(s)}; औसत = {np_num(ans)}।", topic="Average", diff="easy")
    if kind == 1:
        n, avg, new = rng.randint(5, 30), rng.randint(20, 60), rng.randint(1, 5)
        x = avg + new * (n + 1)
        return dict(q=f"The average age of {n} students is {avg} years. When the teacher's age is included, the average increases by {new} year{'s' if new > 1 else ''}. What is the teacher's age?",
                    qn=f"{np_num(n)} विद्यार्थीको औसत उमेर {np_num(avg)} वर्ष छ। शिक्षकको उमेर थप्दा औसत {np_num(new)} वर्षले बढ्छ भने शिक्षकको उमेर कति हो?",
                    c=f"{x} years", d=[f"{v} years" for v in (avg + new * n, x + 1, avg + new)],
                    e=f"Teacher = new average × (n+1) − old total = {avg + new}×{n + 1} − {avg}×{n} = {x}.",
                    en=f"शिक्षक = {np_num(avg + new)}×{np_num(n + 1)} − {np_num(avg)}×{np_num(n)} = {np_num(x)}।", topic="Average", diff="medium")
    n = rng.randint(10, 100)
    ans = Fraction(n + 1, 2)
    if ans.denominator != 1:
        return None
    return dict(q=f"What is the average of the first {n} natural numbers?", qn=f"पहिलो {np_num(n)} प्राकृतिक सङ्ख्याहरूको औसत कति हुन्छ?",
                c=int(ans), d=[n // 2, int(ans) + 1, n], e=f"Average = (n + 1)/2 = {int(ans)}.", en=f"औसत = (n + १)/२ = {np_num(int(ans))}।",
                topic="Average", diff="easy")


def t_ratio(rng):
    a, b = rng.sample(range(1, 10), 2)
    if math.gcd(a, b) != 1:
        return None
    if rng.random() < 0.5:
        total = (a + b) * rng.randint(5, 60)
        x = total * b // (a + b)
        return dict(q=f"Rs. {total} is divided between A and B in the ratio {a} : {b}. What is B's share?",
                    qn=f"रु. {np_num(total)} लाई A र B बीच {np_num(a)} : {np_num(b)} को अनुपातमा बाँड्दा B को भाग कति हुन्छ?",
                    c=f"Rs. {x}", d=[f"Rs. {total * a // (a + b)}", f"Rs. {x + (a + b)}", f"Rs. {total // 2}" if total // 2 not in (x, total * a // (a + b)) else f"Rs. {x - 5}"],
                    e=f"B = {b}/({a}+{b}) × {total} = Rs. {x}.", en=f"B = {np_num(b)}/{np_num(a + b)} × {np_num(total)} = रु. {np_num(x)}।", topic="Ratio", diff="easy")
    k, n = rng.randint(2, 8), rng.randint(2, 10)
    c, d = rng.sample(range(1, 10), 2)
    # present ages a*k, b*k; after n years ratio (a*k+n):(b*k+n)
    A, B = a * k, b * k
    g = math.gcd(A + n, B + n)
    return dict(q=f"The present ages of P and Q are in the ratio {a} : {b}. After {n} years the ratio will be {(A + n) // g} : {(B + n) // g}. What is P's present age?",
                qn=f"P र Q को हालको उमेरको अनुपात {np_num(a)} : {np_num(b)} छ। {np_num(n)} वर्षपछि अनुपात {np_num((A + n) // g)} : {np_num((B + n) // g)} हुनेछ। P को हालको उमेर कति हो?",
                c=f"{A} years", d=[f"{v} years" for v in (B, A + n, A + a)] if len({A, B, A + n, A + a}) == 4 else [f"{v} years" for v in (A + 1, A + 2, A + 3)],
                e=f"Let ages be {a}x and {b}x. ({a}x + {n}) : ({b}x + {n}) = {(A + n) // g} : {(B + n) // g} gives x = {k}, so P = {A} years.",
                en=f"उमेर {np_num(a)}x र {np_num(b)}x मान्दा x = {np_num(k)}; त्यसैले P = {np_num(A)} वर्ष।", topic="Ratio and ages", diff="medium")


WORK_PAIRS = [(a, b) for a in range(4, 41) for b in range(a + 1, 61) if (a * b) % (a + b) == 0]


def t_time_work(rng):
    if rng.random() < 0.55:
        a, b = rng.choice(WORK_PAIRS)
        ans = a * b // (a + b)
        return dict(q=f"A can finish a work in {a} days and B can finish it in {b} days. In how many days can they finish it working together?",
                    qn=f"A ले एउटा काम {np_num(a)} दिनमा र B ले {np_num(b)} दिनमा सक्छन्। दुवै मिलेर काम गर्दा कति दिनमा सकिन्छ?",
                    c=f"{ans} days", d=[f"{x} days" for x in {(a + b) // 2, ans + 2, ans - 1 if ans > 2 else ans + 3} - {ans}][:3] or ["1 day"],
                    e=f"Together = ab/(a + b) = {a}×{b}/{a + b} = {ans} days.", en=f"सँगै = {np_num(a)}×{np_num(b)}/{np_num(a + b)} = {np_num(ans)} दिन।",
                    topic="Time and work", diff="medium")
    m1, d1 = rng.randint(4, 30), rng.randint(4, 30)
    m2 = rng.choice([x for x in range(2, 60) if (m1 * d1) % x == 0 and x != m1] or [m1 * 2])
    ans = m1 * d1 // m2
    return dict(q=f"{m1} workers can build a wall in {d1} days. How many days will {m2} workers take to build the same wall, working at the same rate?",
                qn=f"{np_num(m1)} जना कामदारले एउटा पर्खाल {np_num(d1)} दिनमा बनाउँछन्। उही दरमा {np_num(m2)} जनाले कति दिनमा बनाउँछन्?",
                c=f"{ans} days", d=[f"{x} days" for x in nd(ans, rng, max(2, ans // 3))],
                e=f"Work = {m1} × {d1} = {m1 * d1} worker-days; {m1 * d1}/{m2} = {ans} days.", en=f"काम = {np_num(m1 * d1)} कामदार-दिन; {np_num(m1 * d1)}/{np_num(m2)} = {np_num(ans)} दिन।",
                topic="Time and work", diff="easy")


def t_speed(rng):
    kind = rng.randrange(3)
    if kind == 0:
        v = rng.choice(range(18, 145, 18))
        ans = v * 5 // 18
        return dict(q=f"A speed of {v} km/h is equal to how many metres per second?", qn=f"{np_num(v)} कि.मि./घण्टा गति कति मिटर/सेकेन्ड बराबर हुन्छ?",
                    c=f"{ans} m/s", d=[f"{x} m/s" for x in nd(ans, rng, 4)], e=f"Multiply by 5/18: {v} × 5/18 = {ans} m/s.",
                    en=f"५/१८ ले गुणन: {np_num(v)} × ५/१८ = {np_num(ans)} मि./से.।", topic="Speed, time and distance", diff="easy")
    if kind == 1:
        v = rng.choice(range(36, 109, 18))
        L = v * 5 // 18 * rng.randint(6, 20)
        t = L * 18 // (v * 5)
        return dict(q=f"A train {L} m long runs at {v} km/h. How long will it take to pass an electric pole?",
                    qn=f"{np_num(L)} मिटर लामो रेल {np_num(v)} कि.मि./घण्टाको गतिमा चल्छ। बिजुलीको खम्बा पार गर्न कति समय लाग्छ?",
                    c=f"{t} seconds", d=[f"{x} seconds" for x in nd(t, rng, 4)], e=f"Speed = {v} × 5/18 = {v * 5 // 18} m/s; time = {L}/{v * 5 // 18} = {t} s.",
                    en=f"गति = {np_num(v * 5 // 18)} मि./से.; समय = {np_num(L)}/{np_num(v * 5 // 18)} = {np_num(t)} सेकेन्ड।", topic="Speed, time and distance", diff="medium")
    v1, v2 = rng.sample([30, 40, 45, 50, 60, 72, 80, 90], 2)
    d = v1 * v2 // math.gcd(v1, v2) * rng.choice([1, 2])
    avg = Fraction(2 * v1 * v2, v1 + v2)
    if avg.denominator != 1:
        return None
    return dict(q=f"A bus travels from Kathmandu to a town at {v1} km/h and returns at {v2} km/h. What is the average speed for the whole journey?",
                qn=f"एउटा बस काठमाडौँबाट एउटा सहरसम्म {np_num(v1)} कि.मि./घण्टा र फर्कँदा {np_num(v2)} कि.मि./घण्टाको गतिमा चल्छ। पूरा यात्राको औसत गति कति हो?",
                c=f"{int(avg)} km/h", d=[f"{(v1 + v2) / 2:g} km/h", f"{int(avg) + 2} km/h", f"{int(avg) - 3} km/h"] if (v1 + v2) / 2 != int(avg) else None,
                e=f"For equal distances, average speed = 2v₁v₂/(v₁ + v₂) = {int(avg)} km/h (not the simple mean).",
                en=f"समान दूरीका लागि औसत गति = २v₁v₂/(v₁ + v₂) = {np_num(int(avg))} कि.मि./घण्टा।", topic="Speed, time and distance", diff="medium")


def t_fraction(rng):
    if rng.random() < 0.5:
        b = rng.choice([2, 4, 5, 8, 10, 16, 20, 25, 40])
        a = rng.choice([x for x in range(1, b) if math.gcd(x, b) == 1])
        ans = a / b
        return dict(q=f"What is {a}/{b} expressed as a decimal?", qn=f"{np_num(a)}/{np_num(b)} लाई दशमलवमा लेख्दा कति हुन्छ?",
                    c=f"{ans:g}", d=[x for x in dict.fromkeys([f"{ans + 0.1:g}", f"{ans / 10:g}", f"{ans + 0.05:g}", f"{ans * 10:g}"]) if x != f"{ans:g}"][:3],
                    e=f"{a} ÷ {b} = {ans:g}.", en=f"{np_num(a)} ÷ {np_num(b)} = {ans:g}।", topic="Fraction and decimal", diff="easy")
    b = rng.choice([3, 4, 5, 6, 8, 12])
    a = rng.choice([x for x in range(1, b) if math.gcd(x, b) == 1])
    n = b * rng.randint(3, 40)
    ans = a * n // b
    return dict(q=f"What is {a}/{b} of {n}?", qn=f"{np_num(n)} को {np_num(a)}/{np_num(b)} भाग कति हुन्छ?", c=ans, d=nd(ans, rng, max(3, ans // 5)),
                e=f"{n} ÷ {b} × {a} = {ans}.", en=f"{np_num(n)} ÷ {np_num(b)} × {np_num(a)} = {np_num(ans)}।", topic="Fraction", diff="easy")


def t_lcm_hcf(rng):
    g = rng.randint(2, 15)
    a, b = rng.sample(range(2, 12), 2)
    if math.gcd(a, b) != 1:
        return None
    x, y = g * a, g * b
    if rng.random() < 0.5:
        return dict(q=f"What is the HCF of {x} and {y}?", qn=f"{np_num(x)} र {np_num(y)} को म.स. (HCF) कति हो?", c=g,
                    d=list({g * 2, g + 1, max(1, g - 1), min(a, b)} - {g})[:3], e=f"{x} = {g}×{a}, {y} = {g}×{b} with {a}, {b} co-prime, so HCF = {g}.",
                    en=f"{np_num(x)} = {np_num(g)}×{np_num(a)}, {np_num(y)} = {np_num(g)}×{np_num(b)}; म.स. = {np_num(g)}।", topic="HCF and LCM", diff="easy")
    lcm = g * a * b
    return dict(q=f"What is the LCM of {x} and {y}?", qn=f"{np_num(x)} र {np_num(y)} को ल.स. (LCM) कति हो?", c=lcm,
                d=list({x * y, lcm * 2, lcm + g} - {lcm})[:3], e=f"LCM = (x × y)/HCF = {x * y}/{g} = {lcm}.",
                en=f"ल.स. = (x × y)/म.स. = {np_num(x * y)}/{np_num(g)} = {np_num(lcm)}।", topic="HCF and LCM", diff="easy")


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAYS_NP = ["सोमबार", "मङ्गलबार", "बुधबार", "बिहीबार", "शुक्रबार", "शनिबार", "आइतबार"]
MONTHS_NP = ["जनवरी", "फेब्रुअरी", "मार्च", "अप्रिल", "मे", "जुन", "जुलाई", "अगस्ट", "सेप्टेम्बर", "अक्टोबर", "नोभेम्बर", "डिसेम्बर"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def t_calendar(rng):
    if rng.random() < 0.5:
        d = datetime.date(rng.randint(1950, 2035), rng.randint(1, 12), rng.randint(1, 28))
        w = d.weekday()
        wrong = [(w + s) % 7 for s in (1, -1, 2)]
        return dict(q=f"What day of the week is {d.day} {MONTHS[d.month - 1]} {d.year}?",
                    qn=f"सन् {np_num(d.year)} {MONTHS_NP[d.month - 1]} {np_num(d.day)} तारिख हप्ताको कुन बार पर्छ?",
                    c=DAYS[w], d=[DAYS[i] for i in wrong], cn=DAYS_NP[w], dn=[DAYS_NP[i] for i in wrong],
                    e=f"Counting odd days (or using a reference date) gives {DAYS[w]}.", en=f"विषम दिन गणना गर्दा {DAYS_NP[w]} पर्छ।",
                    topic="Calendar", diff="hard")
    y = rng.randint(1990, 2040)
    leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    d0 = datetime.date(y, 1, 1).weekday()
    d1 = datetime.date(y, 12, 31).weekday()
    wrong = list({(d1 + s) % 7 for s in (1, -1, 3)} - {d1})[:3]
    return dict(q=f"1 January {y} was a {DAYS[d0]}. What day of the week was 31 December {y}?",
                qn=f"सन् {np_num(y)} को जनवरी १ तारिख {DAYS_NP[d0]} थियो। सोही वर्षको डिसेम्बर ३१ तारिख कुन बार थियो?",
                c=DAYS[d1], d=[DAYS[i] for i in wrong], cn=DAYS_NP[d1], dn=[DAYS_NP[i] for i in wrong],
                e=f"{y} is {'a leap year (366 days = 52 weeks + 2 days), so 31 December is one day after' if leap else 'an ordinary year (365 days = 52 weeks + 1 day), so 31 December falls on the same day as'} 1 January: {DAYS[d1]}.",
                en=f"{np_num(y)} {'अधिवर्ष हो' if leap else 'सामान्य वर्ष हो'}; त्यसैले डिसेम्बर ३१ {DAYS_NP[d1]} पर्छ।", topic="Calendar", diff="medium")


# ---------------------------------------------------------------- B2.4 General mental ability
NOUNS = ["pens", "books", "tables", "chairs", "doctors", "teachers", "rivers", "trees", "cars", "birds", "clerks", "officers",
         "mangoes", "flowers", "students", "players", "phones", "laptops", "roads", "bridges", "lions", "cats", "papers", "files"]
NOUNS_NP = {"pens": "कलम", "books": "किताब", "tables": "टेबल", "chairs": "कुर्सी", "doctors": "डाक्टर", "teachers": "शिक्षक",
            "rivers": "नदी", "trees": "रुख", "cars": "कार", "birds": "चरा", "clerks": "खरिदार", "officers": "अधिकृत", "mangoes": "आँप",
            "flowers": "फूल", "students": "विद्यार्थी", "players": "खेलाडी", "phones": "फोन", "laptops": "ल्यापटप", "roads": "सडक",
            "bridges": "पुल", "lions": "सिंह", "cats": "बिरालो", "papers": "कागज", "files": "फाइल"}
# (premise1, premise2, conclusion I, conclusion II, answer key)   terms: A B C
SYLLOGISMS = [
    ("All {A} are {B}.", "All {B} are {C}.", "All {A} are {C}.", "Some {C} are {A}.", "both"),
    ("All {A} are {B}.", "Some {B} are {C}.", "Some {A} are {C}.", "Some {C} are {B}.", "II"),
    ("Some {A} are {B}.", "All {B} are {C}.", "Some {A} are {C}.", "All {C} are {A}.", "I"),
    ("No {A1} is a {B1}.", "All {C} are {B}.", "No {C1} is a {A1}.", "Some {A} are {C}.", "I"),
    ("All {A} are {B}.", "No {B1} is a {C1}.", "No {A1} is a {C1}.", "Some {C} are {A}.", "I"),
    ("Some {A} are {B}.", "Some {B} are {C}.", "Some {A} are {C}.", "No {A1} is a {C1}.", "either"),
    ("Some {A} are {B}.", "No {B1} is a {C1}.", "Some {A} are not {C}.", "All {C} are {A}.", "I"),
    ("All {A} are {B}.", "All {A} are {C}.", "Some {B} are {C}.", "All {C} are {B}.", "I"),
    ("No {A1} is a {B1}.", "No {B1} is a {C1}.", "No {A1} is a {C1}.", "Some {A} are {C}.", "either"),
    ("All {A} are {B}.", "Some {C} are not {B}.", "Some {C} are not {A}.", "All {B} are {A}.", "I"),
    ("Some {A} are {B}.", "Some {B} are {C}.", "All {A} are {C}.", "Some {C} are {B}.", "II"),
    ("All {A} are {B}.", "All {C} are {B}.", "All {A} are {C}.", "Some {A} are {C}.", "neither"),
]
SYL_OPTS = {"I": "Only conclusion I follows", "II": "Only conclusion II follows", "both": "Both I and II follow",
            "neither": "Neither I nor II follows", "either": "Either I or II follows"}
SYL_OPTS_NP = {"I": "निष्कर्ष I मात्र मिल्छ", "II": "निष्कर्ष II मात्र मिल्छ", "both": "दुवै निष्कर्ष मिल्छन्",
               "neither": "कुनै पनि निष्कर्ष मिल्दैन", "either": "निष्कर्ष I वा II मध्ये एउटा मिल्छ"}


SING_TO_PL = {(w[:-2] if w.endswith("oes") else w[:-1]): w for w in NOUNS}


def syl_np(sent):
    tr = lambda w: NOUNS_NP.get(w) or NOUNS_NP[SING_TO_PL[w]]
    for pat, out in ((r"^All (\w+) are (\w+)\.$", "सबै {} {} हुन्।"), (r"^Some (\w+) are not (\w+)\.$", "केही {} {} होइनन्।"),
                     (r"^Some (\w+) are (\w+)\.$", "केही {} {} हुन्।"), (r"^No (\w+) is an? (\w+)\.$", "कुनै पनि {} {} होइन।")):
        m = re.match(pat, sent)
        if m:
            return out.format(tr(m.group(1)), tr(m.group(2)))
    raise ValueError(sent)


def t_syllogism(rng):
    p1, p2, c1, c2, key = rng.choice(SYLLOGISMS)
    A, B, C = rng.sample(NOUNS, 3)
    sing = lambda w: w[:-2] if w.endswith("oes") else w[:-1]
    f = dict(A=A, B=B, C=C, A1=sing(A), B1=sing(B), C1=sing(C))
    p1, p2, c1, c2 = (s.format(**f) for s in (p1, p2, c1, c2))
    n1, n2, m1, m2 = (syl_np(x) for x in (p1, p2, c1, c2))
    p1, p2, c1, c2 = (re.sub(r"\ba ([aeiou])", r"an \1", x) for x in (p1, p2, c1, c2))
    if rng.random() < 0.5 and key != "either":
        c1, c2 = c2, c1
        m1, m2 = m2, m1
        key = {"I": "II", "II": "I"}.get(key, key)
    others = [k for k in SYL_OPTS if k != key]
    rng.shuffle(others)
    others = others[:3]
    return dict(q=f"Statements: {p1} {p2}\nConclusions: I. {c1}  II. {c2}\nWhich conclusion(s) logically follow from the statements?",
                qn=f"कथन: {n1} {n2}\nनिष्कर्ष: I. {m1}  II. {m2}\nकथनबाट कुन निष्कर्ष तार्किक रूपमा निस्कन्छ?",
                c=SYL_OPTS[key], d=[SYL_OPTS[k] for k in others], cn=SYL_OPTS_NP[key], dn=[SYL_OPTS_NP[k] for k in others],
                e="Draw Venn diagrams for the statements and test each conclusion in every possible case. "
                  + {"either": "The two conclusions are complementary (one must be true), so 'either I or II' follows.",
                     "both": "Both conclusions hold in every possible diagram.", "neither": "Neither conclusion holds in every possible diagram."}.get(key, f"Only conclusion {key} holds in every possible diagram."),
                en="कथनलाई भेन चित्रमा राखेर हरेक सम्भावनामा निष्कर्ष जाँच्नुहोस्। सही उत्तर: " + SYL_OPTS_NP[key] + "।",
                topic="Syllogism", diff="hard")


def t_clock(rng):
    h, m = rng.randint(1, 12), rng.choice(range(0, 60, 5))
    ang = abs(30 * h - 5.5 * m)
    ang = min(ang, 360 - ang)
    if ang in (0, 180):
        return None
    wrong = {abs(30 * h - 6 * m) % 360, ang + 15, abs(ang - 30) or 45, ang + 5}
    wrong = [w for w in wrong if w != ang and w > 0][:3]
    if len(wrong) < 3:
        return None
    return dict(q=f"What is the angle between the hour hand and the minute hand of a clock at {h}:{m:02d}?",
                qn=f"घडीमा {np_num(h)}:{np_num(f'{m:02d}')} बज्दा घण्टा र मिनेटको सुईबीचको कोण कति हुन्छ?",
                c=f"{ang:g}°", d=[f"{w:g}°" for w in wrong], e=f"Angle = |30H − 5.5M| = |30×{h} − 5.5×{m}| = {ang:g}° (taking the smaller angle).",
                en=f"कोण = |३०H − ५.५M| = {ang:g}°।", topic="Clock", diff="medium")


def t_cube(rng):
    n = rng.randint(3, 7)
    kind = rng.choice(["three", "two", "one", "none"])
    vals = {"three": 8, "two": 12 * (n - 2), "one": 6 * (n - 2) ** 2, "none": (n - 2) ** 3}
    labels = {"three": "exactly three faces", "two": "exactly two faces", "one": "exactly one face", "none": "no face"}
    labels_np = {"three": "ठ्याक्कै तीन सतह", "two": "ठ्याक्कै दुई सतह", "one": "ठ्याक्कै एक सतह", "none": "कुनै पनि सतह नरङ्गिएका"}
    ans = vals[kind]
    wrong = list(dict.fromkeys(v for k, v in vals.items() if k != kind and v != ans))
    wrong += [ans + 4, ans + 6, ans + 8]
    wrong = list(dict.fromkeys(w for w in wrong if w != ans))[:3]
    return dict(q=f"A cube painted on all faces is cut into {n ** 3} identical small cubes ({n} × {n} × {n}). How many small cubes have {labels[kind]} painted?",
                qn=f"सबै सतह रङ्गिएको घनलाई {np_num(n ** 3)} वटा ({np_num(n)} × {np_num(n)} × {np_num(n)}) बराबर साना घनमा काटियो। {labels_np[kind]} रङ्गिएका साना घन कति छन्?",
                c=ans, d=wrong, e=f"For n = {n}: three faces = 8 (corners), two faces = 12(n−2) = {vals['two']}, one face = 6(n−2)² = {vals['one']}, none = (n−2)³ = {vals['none']}.",
                en=f"n = {np_num(n)}: तीन सतह = ८, दुई सतह = {np_num(vals['two'])}, एक सतह = {np_num(vals['one'])}, कुनै नहुने = {np_num(vals['none'])}।",
                topic="Cubes and dice", diff="medium")


OPS = [("a² + b²", lambda a, b: a * a + b * b), ("(a + b)²", lambda a, b: (a + b) ** 2), ("a × b + a + b", lambda a, b: a * b + a + b),
       ("a² − b²", lambda a, b: a * a - b * b), ("a × b − (a + b)", lambda a, b: a * b - a - b), ("(a − b)²", lambda a, b: (a - b) ** 2),
       ("a² + b", lambda a, b: a * a + b), ("2a + 3b", lambda a, b: 2 * a + 3 * b), ("a × b × 2", lambda a, b: 2 * a * b)]


def t_operation(rng):
    name, f = rng.choice(OPS)
    pairs = [tuple(sorted(rng.sample(range(2, 10), 2), reverse=True)) for _ in range(3)]
    if len(set(pairs)) < 3:
        return None
    (a1, b1), (a2, b2), (a3, b3) = pairs
    if any(g(a1, b1) == f(a1, b1) and g(a2, b2) == f(a2, b2) and g(a3, b3) != f(a3, b3) for n, g in OPS):
        return None
    ans = f(a3, b3)
    return dict(q=f"If {a1} ★ {b1} = {f(a1, b1)} and {a2} ★ {b2} = {f(a2, b2)}, then {a3} ★ {b3} = ?",
                qn=f"यदि {a1} ★ {b1} = {f(a1, b1)} र {a2} ★ {b2} = {f(a2, b2)} भए {a3} ★ {b3} = ?",
                c=ans, d=nd(ans, rng, max(3, abs(ans) // 6), positive=False), e=f"The rule is a ★ b = {name}; so {a3} ★ {b3} = {ans}.",
                en=f"नियम: a ★ b = {name}; त्यसैले {np_num(ans)}।", topic="Mathematical operations", diff="medium")


def t_order(rng):
    people = rng.sample(NAMES, rng.randint(4, 5))
    trait = rng.choice([("taller", "shorter", "tallest", "shortest", "अग्ला", "होचा", "सबैभन्दा अग्लो", "सबैभन्दा होचो"),
                        ("older", "younger", "oldest", "youngest", "उमेरमा ठूला", "उमेरमा साना", "उमेरमा सबैभन्दा ठूलो", "उमेरमा सबैभन्दा सानो")])
    more, less, most, least, more_np, less_np, most_np, least_np = trait
    clues, clues_np = [], []
    for x, y in zip(people, people[1:]):  # people[0] is the most
        if rng.random() < 0.5:
            clues.append(f"{x} is {more} than {y}.")
            clues_np.append(f"{NAMES_NP[x]} {NAMES_NP[y]}भन्दा {more_np} छन्।")
        else:
            clues.append(f"{y} is {less} than {x}.")
            clues_np.append(f"{NAMES_NP[y]} {NAMES_NP[x]}भन्दा {less_np} छन्।")
    idx = list(range(len(clues)))
    rng.shuffle(idx)
    clues, clues_np = [clues[i] for i in idx], [clues_np[i] for i in idx]
    ask = rng.choice(["most", "least", "second"])
    ans = {"most": people[0], "least": people[-1], "second": people[1]}[ask]
    word = {"most": most, "least": least, "second": f"second {most}"}[ask]
    word_np = {"most": most_np, "least": least_np, "second": f"दोस्रो {most_np}"}[ask]
    wrong = [p for p in people if p != ans][:3]
    return dict(q=" ".join(clues) + f" Who is the {word}?", qn=" ".join(clues_np) + f" {word_np} को हो?",
                c=ans, d=wrong, cn=NAMES_NP[ans], dn=[NAMES_NP[w] for w in wrong],
                e=f"Arranging from {most} to {least}: {' > '.join(people)}. Answer: {ans}.",
                en=f"क्रम: {' > '.join(NAMES_NP[p] for p in people)}। उत्तर: {NAMES_NP[ans]}।", topic="Ordering and ranking", diff="medium")


# (template_en, template_np, answer_en, answer_np, distractors_en, distractors_np) – speaker is female (F) or male (M)
BLOOD = [
    ("Pointing to a man, {F} said, \"He is the son of my father's only son.\" How is the man related to {F}?",
     "एक पुरुषतर्फ देखाउँदै {Fn}ले भनिन्, \"उनी मेरो बुबाको एक मात्र छोराका छोरा हुन्।\" ती पुरुष {Fn}का को हुन्?",
     "Nephew", "भतिजा", ["Son", "Brother", "Cousin"], ["छोरा", "दाजुभाइ", "काकाको छोरा"]),
    ("Pointing to a man, {M} said, \"He is the son of my father's only son.\" How is the man related to {M}?",
     "एक पुरुषतर्फ देखाउँदै {Mn}ले भने, \"उनी मेरो बुबाको एक मात्र छोराका छोरा हुन्।\" ती पुरुष {Mn}का को हुन्?",
     "Son", "छोरा", ["Nephew", "Brother", "Grandson"], ["भतिजा", "दाजुभाइ", "नाति"]),
    ("{M} is the brother of {F}. {F} is the daughter of {M2}. How is {M2} related to {M}?",
     "{Mn} {Fn}का दाजुभाइ हुन्। {Fn} {M2n}की छोरी हुन्। {M2n} {Mn}का को हुन्?",
     "Father", "बुबा", ["Brother", "Uncle", "Grandfather"], ["दाजुभाइ", "काका", "हजुरबुबा"]),
    ("{F}'s mother is the only daughter of {M}'s father. How is {M} related to {F}?",
     "{Fn}की आमा {Mn}का बुबाकी एक मात्र छोरी हुन्। {Mn} {Fn}का को हुन्?",
     "Maternal uncle", "मामा", ["Father", "Brother", "Paternal uncle"], ["बुबा", "दाजुभाइ", "काका"]),
    ("Introducing a woman, {M} said, \"Her mother is the only daughter of my mother.\" How is {M} related to the woman?",
     "एक महिलाको परिचय दिँदै {Mn}ले भने, \"उनकी आमा मेरी आमाकी एक मात्र छोरी हुन्।\" {Mn} ती महिलाका को हुन्?",
     "Maternal uncle", "मामा", ["Father", "Brother", "Grandfather"], ["बुबा", "दाजुभाइ", "हजुरबुबा"]),
    ("{M} is the father of {M2}. {M2} is the husband of {F}. How is {F} related to {M}?",
     "{Mn} {M2n}का बुबा हुन्। {M2n} {Fn}का श्रीमान् हुन्। {Fn} {Mn}की को हुन्?",
     "Daughter-in-law", "बुहारी", ["Daughter", "Sister", "Niece"], ["छोरी", "दिदीबहिनी", "भतिजी"]),
    ("{F} is the sister of {M}. {M} is the son of {F2}. How is {F2} related to {F}?",
     "{Fn} {Mn}की दिदीबहिनी हुन्। {Mn} {F2n}का छोरा हुन्। {F2n} {Fn}की को हुन्?",
     "Mother", "आमा", ["Sister", "Aunt", "Grandmother"], ["दिदीबहिनी", "काकी", "हजुरआमा"]),
    ("Pointing to a photograph, {M} said, \"His father is the only son of my grandfather.\" Whose photograph is it, if {M} has no brother?",
     "एउटा फोटोतर्फ देखाउँदै {Mn}ले भने, \"उनका बुबा मेरा हजुरबुबाका एक मात्र छोरा हुन्।\" {Mn}का दाजुभाइ छैनन् भने फोटो कसको हो?",
     "His own", "आफ्नै", ["His father's", "His son's", "His cousin's"], ["बुबाको", "छोराको", "काकाको छोराको"]),
    ("{M}'s father is the brother of {F}'s mother. How is {M} related to {F}?",
     "{Mn}का बुबा {Fn}की आमाका दाजुभाइ हुन्। {Mn} {Fn}का को हुन्?",
     "Cousin", "ममेरा/फुपेरा दाजुभाइ", ["Brother", "Nephew", "Uncle"], ["दाजुभाइ", "भतिजा", "मामा"]),
    ("{F} is the wife of {M}. {M2} is the only son of {M}'s father. How is {M2} related to {F}?",
     "{Fn} {Mn}की श्रीमती हुन्। {M2n} {Mn}का बुबाका एक मात्र छोरा हुन्। {M2n} {Fn}का को हुन्?",
     "Husband", "श्रीमान्", ["Brother-in-law", "Son", "Father-in-law"], ["देवर/जेठाजु", "छोरा", "ससुरा"]),
    ("{M} is the grandson of {M2}. {F} is the only daughter-in-law of {M2}. How is {F} related to {M}?",
     "{Mn} {M2n}का नाति हुन्। {Fn} {M2n}की एक मात्र बुहारी हुन्। {Fn} {Mn}की को हुन्?",
     "Mother", "आमा", ["Aunt", "Sister", "Grandmother"], ["काकी", "दिदीबहिनी", "हजुरआमा"]),
    ("{F}'s brother {M} is the only son of {M2}. {F2} is {M2}'s wife. How is {F2} related to {F}?",
     "{Fn}का दाजुभाइ {Mn} {M2n}का एक मात्र छोरा हुन्। {F2n} {M2n}की श्रीमती हुन्। {F2n} {Fn}की को हुन्?",
     "Mother", "आमा", ["Aunt", "Grandmother", "Sister"], ["काकी", "हजुरआमा", "दिदीबहिनी"]),
]
FEMALE = ["Sita", "Gita", "Mina", "Asha", "Kamala", "Rita", "Sarita", "Puja", "Laxmi", "Sunita"]
MALE = ["Ram", "Hari", "Shyam", "Bikash", "Dipak", "Suresh", "Prakash", "Anil", "Rajan", "Nabin"]


def t_blood(rng):
    te, tn, a, an, d, dn = rng.choice(BLOOD)
    F, F2 = rng.sample(FEMALE, 2)
    M, M2 = rng.sample(MALE, 2)
    f = dict(F=F, F2=F2, M=M, M2=M2, Fn=NAMES_NP[F], F2n=NAMES_NP[F2], Mn=NAMES_NP[M], M2n=NAMES_NP[M2])
    return dict(q=te.format(**f), qn=tn.format(**f), c=a, d=d, cn=an, dn=dn,
                e=f"Trace the relationship step by step from the statement: the answer is {a.lower()}.",
                en=f"कथनबाट क्रमशः सम्बन्ध पहिल्याउँदा उत्तर: {an}।", topic="Blood relations", diff="medium")


# ---------------------------------------------------------------- B2.5 Data interpretation
DI_SETS = [
    ("Production of rice (in thousand tonnes) in five districts", "पाँच जिल्लामा धान उत्पादन (हजार टनमा)",
     ["Jhapa", "Morang", "Sunsari", "Saptari", "Bara"], ["2079", "2080", "2081"]),
    ("Number of tourists (in thousands) arriving by month", "महिनाअनुसार आएका पर्यटक (हजारमा)",
     ["Baishakh", "Jestha", "Ashadh", "Shrawan", "Bhadra"], ["2079", "2080", "2081"]),
    ("Students enrolled (in hundreds) in five colleges", "पाँच क्याम्पसमा भर्ना भएका विद्यार्थी (सयमा)",
     ["College P", "College Q", "College R", "College S", "College T"], ["Year 1", "Year 2", "Year 3"]),
    ("Sales of a company (Rs. in lakh) by product", "उत्पादनअनुसार कम्पनीको बिक्री (रु. लाखमा)",
     ["Soap", "Oil", "Biscuit", "Noodles", "Tea"], ["Q1", "Q2", "Q3"]),
    ("Electricity generated (in GWh) by five hydropower projects", "पाँच जलविद्युत आयोजनाले उत्पादन गरेको बिजुली (GWh मा)",
     ["Project A", "Project B", "Project C", "Project D", "Project E"], ["2079", "2080", "2081"]),
]


def t_di(rng):
    title, title_np, rows, cols = rng.choice(DI_SETS)
    data = [[rng.randint(4, 30) * 5 for _ in cols] for _ in rows]
    table = {"caption": title, "caption_np": title_np, "head": [""] + cols, "rows": [[r] + v for r, v in zip(rows, data)]}
    kind = rng.randrange(5)
    i = rng.randrange(len(rows))
    if kind == 0:
        ans = sum(data[i])
        return dict(q=f"Study the table. What is the total for {rows[i]} over the three periods?", qn=f"तालिका अध्ययन गर्नुहोस्। तीन अवधिमा {rows[i]} को जम्मा कति हो?",
                    c=ans, d=nd(ans, rng, 15), e=f"{' + '.join(map(str, data[i]))} = {ans}.", en=f"{' + '.join(map(str, data[i]))} = {np_num(ans)}।", table=table, topic="Table", diff="easy")
    if kind == 1:
        j = rng.randrange(len(cols))
        s = sum(r[j] for r in data)
        ans = s / len(rows)
        return dict(q=f"Study the table. What is the average for {cols[j]} across the five rows?", qn=f"तालिका अध्ययन गर्नुहोस्। {cols[j]} को पाँचवटा पङ्क्तिको औसत कति हो?",
                    c=f"{ans:g}", d=[f"{x:g}" for x in (ans + 5, ans - 5, s / 3)] if s / 3 not in (ans, ans + 5, ans - 5) else [f"{ans + 5:g}", f"{ans - 5:g}", f"{ans + 10:g}"],
                    e=f"Sum = {s}; average = {s}/5 = {ans:g}.", en=f"योगफल = {np_num(s)}; औसत = {ans:g}।", table=table, topic="Table", diff="easy")
    if kind == 2:
        a, b = data[i][0], data[i][1]
        if a == b or (b - a) * 100 % a:
            return None
        p = (b - a) * 100 // a
        w = "increase" if p > 0 else "decrease"
        return dict(q=f"Study the table. What is the percentage {w} for {rows[i]} from {cols[0]} to {cols[1]}?",
                    qn=f"तालिका अध्ययन गर्नुहोस्। {rows[i]} मा {cols[0]} देखि {cols[1]} सम्म कति प्रतिशत {'वृद्धि' if p > 0 else 'कमी'} भयो?",
                    c=f"{abs(p)}%", d=[f"{x}%" for x in nd(abs(p), rng, 10)],
                    e=f"({b} − {a})/{a} × 100 = {p}%.", en=f"({np_num(b)} − {np_num(a)})/{np_num(a)} × १०० = {np_num(p)}%।", table=table, topic="Table", diff="medium")
    if kind == 3:
        tot = [sum(r) for r in data]
        best = max(tot)
        if tot.count(best) > 1:
            return None
        k = tot.index(best)
        wrong = [rows[x] for x in range(len(rows)) if x != k][:3]
        return dict(q="Study the table. Which row has the highest total over the three periods?", qn="तालिका अध्ययन गर्नुहोस्। तीन अवधिको जम्मा सबैभन्दा बढी कुन पङ्क्तिको छ?",
                    c=rows[k], d=wrong, e=f"Totals: {', '.join(f'{r} {t}' for r, t in zip(rows, tot))}. Highest: {rows[k]}.",
                    en=f"जम्मा: {', '.join(f'{r} {np_num(t)}' for r, t in zip(rows, tot))}। सबैभन्दा बढी: {rows[k]}।", table=table, topic="Table", diff="medium")
    j = rng.randrange(len(rows))
    if j == i:
        return None
    a, b = data[i][2], data[j][2]
    g = math.gcd(a, b)
    ans = f"{a // g} : {b // g}"
    d = list(dict.fromkeys([f"{b // g} : {a // g}", f"{a // g + 1} : {b // g}", f"{a // g} : {b // g + 1}"]))
    if ans in d or len(d) < 3:
        return None
    return dict(q=f"Study the table. What is the ratio of {rows[i]} to {rows[j]} in {cols[2]}?", qn=f"तालिका अध्ययन गर्नुहोस्। {cols[2]} मा {rows[i]} र {rows[j]} को अनुपात कति हो?",
                c=ans, d=d, e=f"{a} : {b} = {ans}.", en=f"{np_num(a)} : {np_num(b)} = {ans}।", table=table, topic="Table", diff="easy")


DS_OPTS = ["Statement I alone is sufficient", "Statement II alone is sufficient", "Either statement alone is sufficient",
           "Both statements together are needed", "Neither statement is sufficient even together"]
DS_OPTS_NP = ["कथन I मात्र पर्याप्त छ", "कथन II मात्र पर्याप्त छ", "कुनै एक कथन मात्र पनि पर्याप्त छ",
              "दुवै कथन सँगै चाहिन्छ", "दुवै कथन सँगै पनि पर्याप्त छैनन्"]


def t_ds(rng):
    s, d = rng.randint(10, 60), rng.randint(2, 9)
    a = rng.randint(2, 9)
    cases = [
        (f"What is the value of x? I. x + y = {s}  II. x − y = {d}", f"x को मान कति हो? I. x + y = {np_num(s)}  II. x − y = {np_num(d)}", 3),
        (f"What is the value of x? I. {a}x = {a * d}  II. x + y = {s}", f"x को मान कति हो? I. {np_num(a)}x = {np_num(a * d)}  II. x + y = {np_num(s)}", 0),
        (f"What is the area of a square? I. Its side is {d} cm.  II. Its perimeter is {4 * d} cm.", f"एउटा वर्गको क्षेत्रफल कति हो? I. यसको भुजा {np_num(d)} से.मि. छ।  II. यसको परिमिति {np_num(4 * d)} से.मि. छ।", 2),
        (f"What is Ram's age? I. Ram is {d} years older than Hari.  II. Hari is {s} years old.", f"रामको उमेर कति हो? I. राम हरिभन्दा {np_num(d)} वर्ष जेठा छन्।  II. हरि {np_num(s)} वर्षका छन्।", 3),
        (f"What is the value of x? I. x + y = {s}  II. 2x + 2y = {2 * s}", f"x को मान कति हो? I. x + y = {np_num(s)}  II. २x + २y = {np_num(2 * s)}", 4),
        (f"How many students are in the class? I. Boys are {s}.  II. Girls are {d} more than boys.", f"कक्षामा कति विद्यार्थी छन्? I. केटा {np_num(s)} जना छन्।  II. केटी केटाभन्दा {np_num(d)} जना बढी छन्।", 3),
        (f"What is the speed of the car? I. It covers {s * 2} km in 2 hours.  II. It covers {s} km in 1 hour.", f"कारको गति कति हो? I. यसले २ घण्टामा {np_num(s * 2)} कि.मि. पार गर्छ।  II. यसले १ घण्टामा {np_num(s)} कि.मि. पार गर्छ।", 2),
        (f"Is x an even number? I. x is divisible by 4.  II. x is a prime number greater than 2.", "x जोर सङ्ख्या हो? I. x लाई ४ ले निःशेष भाग जान्छ।  II. x २ भन्दा ठूलो रूढ सङ्ख्या हो।", 2),
        (f"What is the cost of one pen? I. {a} pens cost Rs. {a * s}.  II. A pen costs Rs. {d} more than a pencil.", f"एउटा कलमको मूल्य कति हो? I. {np_num(a)} वटा कलमको मूल्य रु. {np_num(a * s)} हो।  II. एउटा कलम पेन्सिलभन्दा रु. {np_num(d)} महँगो छ।", 0),
        (f"What is the cost of one pencil? I. {a} pens cost Rs. {a * s}.  II. A pen costs Rs. {d} more than a pencil.", f"एउटा पेन्सिलको मूल्य कति हो? I. {np_num(a)} वटा कलमको मूल्य रु. {np_num(a * s)} हो।  II. एउटा कलम पेन्सिलभन्दा रु. {np_num(d)} महँगो छ।", 3),
    ]
    q, qn, k = rng.choice(cases)
    others = [i for i in range(5) if i != k]
    rng.shuffle(others)
    others = others[:3]
    expl = ["I gives a unique value; II alone does not.", "II gives a unique value; I alone does not.", "Each statement alone gives a unique answer.",
            "Neither alone fixes the answer, but together they do.", "Both statements carry the same information, so the answer cannot be fixed."][k]
    return dict(q="Data sufficiency: " + q.replace("  II.", "\nII.").replace("? I.", "?\nI."), qn="तथ्याङ्क पर्याप्तता: " + qn.replace("  II.", "\nII.").replace("? I.", "?\nI."),
                c=DS_OPTS[k], d=[DS_OPTS[i] for i in others], cn=DS_OPTS_NP[k], dn=[DS_OPTS_NP[i] for i in others],
                e=expl, en="सही उत्तर: " + DS_OPTS_NP[k] + "।", topic="Data sufficiency", diff="medium")


# ---------------------------------------------------------------- driver
PLAN = {
    "B2.1": [(t_number_series, 5), (t_letter_series, 2), (t_coding, 4), (t_alphabet_position, 1), (t_direction_distance, 3),
             (t_facing, 1), (t_ranking, 2), (t_number_analogy, 3), (t_odd_number, 2)],
    "B2.2": [(t_mirror, 3), (t_rotation_series, 3), (t_polygon_series, 1), (t_count_squares, 1), (t_count_triangles, 1),
             (t_dot_matrix, 2), (t_odd_figure, 1), (t_venn, 2)],
    "B2.3": [(t_percent_of, 1), (t_percent_change, 1), (t_successive, 2), (t_profit_loss, 3), (t_interest, 3), (t_average, 2),
             (t_ratio, 3), (t_time_work, 3), (t_speed, 3), (t_fraction, 1), (t_lcm_hcf, 1), (t_calendar, 2)],
    "B2.4": [(t_syllogism, 4), (t_clock, 2), (t_cube, 1), (t_operation, 3), (t_order, 2), (t_blood, 2)],
    "B2.5": [(t_di, 4), (t_ds, 2)],
}
# per-template ceilings keep small parameter spaces from dominating a unit
CAPS = {t_venn: 38, t_mirror: 260, t_rotation_series: 260, t_count_squares: 5, t_count_triangles: 15, t_polygon_series: 14, t_odd_figure: 30, t_dot_matrix: 40, t_blood: 120,
        t_cube: 20, t_clock: 140, t_facing: 120, t_lcm_hcf: 50, t_percent_of: 40, t_fraction: 50, t_alphabet_position: 60, t_letter_series: 80}


def generate(unit, target, rng):
    plan = PLAN[unit]
    weights = [w for _, w in plan]
    seen, out, counts = set(), [], {}
    tries = 0
    while len(out) < target and tries < target * 60:
        tries += 1
        fn = rng.choices([f for f, _ in plan], weights)[0]
        if counts.get(fn, 0) >= CAPS.get(fn, 10 ** 9):
            continue
        r = fn(rng)
        if not r or r.get("d") is None:
            continue
        key = norm(r["q"] + r.get("figure", "") + str(r.get("table", "")) + "|".join(sorted(map(str, [r["c"], *r["d"]]))))
        if key in seen:
            continue
        try:
            q = make_q(f"{unit}-{len(out) + 1:04d}", unit, r["q"], r["c"], r["d"], r["e"], rng=rng,
                       question_np=r.get("qn"), explanation_np=r.get("en"),
                       correct_np=r.get("cn"), distractors_np=r.get("dn"),
                       difficulty=r.get("diff", "medium"), topic=r.get("topic"), source=SRC,
                       table=r.get("table"), figure=r.get("figure"), option_svgs=r.get("svgs"))
        except ValueError:
            continue
        seen.add(key)
        counts[fn] = counts.get(fn, 0) + 1
        out.append(q)
    return out, {f.__name__: n for f, n in counts.items()}


def main():
    per = int(sys.argv[sys.argv.index("--per-unit") + 1]) if "--per-unit" in sys.argv else 500
    for unit in PLAN:
        rng = random.Random(f"{SEED}-{unit}")
        qs, counts = generate(unit, per, rng)
        dump_json(CONTENT / "generated" / f"{unit}.json", {"generator": "generators/partb.py", "seed": SEED, "questions": qs})
        print(unit, len(qs), counts)


if __name__ == "__main__":
    main()
