"""Number-series bank in PSC exam style (unit B2.1, topic "Number series").

Every term is computed by code. Each question is checked against a small solver:
if another simple rule (AP, GP, constant 2nd/3rd difference, x*m+c, Fibonacci) also fits
the shown terms but predicts a different answer, the question is rejected as ambiguous.

Question kinds
  next     What comes next?                     (about 55%)
  missing  Find the missing number (?)           (about 27%)
  wrong    Find the wrong number in the series   (about 18%)

Wrong options are "traps": answers produced by plausible but wrong rules
(repeating the last difference, continuing the other half of an alternating series,
the neighbouring square, and so on), topped up with close numbers.

Usage: python generators/number_series.py [--count 3000]
Writes content/generated/B2.1-series.json (deterministic for a given seed).
"""
import random
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, load_json, make_q, norm  # noqa: E402

SEED = 2082
UNIT = "B2.1"
TOPIC = "Number series"
SRC = "Generated practice item in PSC exam style (answer computed by script)"
MAX_TERM = 250000
PRIMES = [p for p in range(2, 400) if all(p % d for d in range(2, int(p ** .5) + 1))]
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def op_txt(sym, v):
    return f"{sym} {v}"


def apply(x, sym, v):
    if sym == "+":
        return x + v
    if sym == "−":
        return x - v
    if sym == "×":
        return x * v
    if sym == "÷":
        return None if x % v else x // v
    raise ValueError(sym)


def run_ops(a, ops):
    """ops: list of (sym, v) for each step. Returns terms and labels (expression for each term)."""
    terms, labels = [a], [None]
    for sym, v in ops:
        nxt = apply(terms[-1], sym, v)
        if nxt is None:
            return None, None
        labels.append(f"{terms[-1]} {sym} {v}")
        terms.append(nxt)
    return terms, labels


def run_chain(a, chain):
    """chain: list of lists of (sym, v) applied in turn within one step, e.g. [("×", 2), ("+", 1)]."""
    terms, labels = [a], [None]
    for step in chain:
        x, expr = terms[-1], str(terms[-1])
        for sym, v in step:
            x = apply(x, sym, v)
            if x is None:
                return None, None
            expr += f" {sym} {v}"
        labels.append(expr)
        terms.append(x)
    return terms, labels


def ok(terms):
    return terms and all(isinstance(t, int) and 0 < t <= MAX_TERM for t in terms)


def word_list(xs):
    return ", ".join(map(str, xs))


# ---------------------------------------------------------------- pattern families
# each returns dict(terms, labels, rule, diff, traps=fn(terms_shown_until_answer, answer_index) -> list) or None

def f_ap(rng, L):
    a = rng.randint(2, 120)
    d = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 17, 19, 21, 25])
    if rng.random() < 0.3:
        a, d = a + d * (L + 2), -d
    terms, labels = run_ops(a, [("+" if d > 0 else "−", abs(d))] * (L - 1))
    word = "increases" if d > 0 else "decreases"
    return dict(terms=terms, labels=labels, rule=f"each term {word} by {abs(d)}", diff="easy")


def f_gp(rng, L):
    r = rng.choice([2, 2, 3, 3, 4, 5])
    a = rng.randint(1, 9)
    if rng.random() < 0.35:  # dividing series
        top = a * r ** (L - 1)
        terms, labels = run_ops(top, [("÷", r)] * (L - 1))
        return dict(terms=terms, labels=labels, rule=f"each term is divided by {r}", diff="easy")
    terms, labels = run_ops(a, [("×", r)] * (L - 1))
    return dict(terms=terms, labels=labels, rule=f"each term is multiplied by {r}", diff="easy")


def f_linear(rng, L):
    m = rng.choice([2, 2, 3])
    c = rng.choice([1, 2, 3, 4, 5, 6, -1, -2, -3])
    a = rng.randint(2, 12)
    step = [("×", m), ("+" if c > 0 else "−", abs(c))]
    terms, labels = run_chain(a, [step] * (L - 1))
    return dict(terms=terms, labels=labels, rule=f"each term = previous term × {m} {'+' if c > 0 else '−'} {abs(c)}", diff="medium")


def f_alt_ops(rng, L):
    mul = ("×", rng.choice([2, 2, 3]))
    add = (rng.choice(["+", "+", "−"]), rng.randint(1, 9))
    pair = [mul, add] if rng.random() < 0.5 else [add, mul]
    a = rng.randint(2, 15)
    terms, labels = run_ops(a, [pair[i % 2] for i in range(L - 1)])
    return dict(terms=terms, labels=labels,
                rule=f"the operations {op_txt(*pair[0])} and {op_txt(*pair[1])} are applied alternately", diff="medium")


def f_alt_add(rng, L):
    p, q = rng.randint(2, 15), rng.randint(2, 15)
    if p == q:
        return None
    sym2 = rng.choice(["+", "−"])
    a = rng.randint(5, 60)
    pair = [("+", p), (sym2, q)]
    terms, labels = run_ops(a, [pair[i % 2] for i in range(L - 1)])
    return dict(terms=terms, labels=labels, rule=f"the steps + {p} and {sym2} {q} are applied alternately", diff="medium")


def f_diff_ap(rng, L):
    d0, e = rng.randint(1, 8), rng.choice([1, 2, 2, 3, 4, 5])
    a = rng.randint(1, 40)
    diffs = [d0 + i * e for i in range(L - 1)]
    terms, labels = run_ops(a, [("+", d) for d in diffs])
    return dict(terms=terms, labels=labels,
                rule=f"the differences are {word_list(diffs[:4])}, …, increasing by {e} each time", diff="medium")


def f_diff_gp(rng, L):
    d0, r = rng.randint(1, 5), rng.choice([2, 2, 3])
    a = rng.randint(1, 30)
    diffs = [d0 * r ** i for i in range(L - 1)]
    terms, labels = run_ops(a, [("+", d) for d in diffs])
    return dict(terms=terms, labels=labels,
                rule=f"the differences are {word_list(diffs[:4])}, …, each difference being {r} times the previous one", diff="hard")


def f_diff_sq(rng, L):
    k0, a = rng.randint(1, 6), rng.randint(1, 40)
    cube = rng.random() < 0.3
    p = 3 if cube else 2
    diffs = [(k0 + i) ** p for i in range(L - 1)]
    terms, labels = run_ops(a, [("+", d) for d in diffs])
    kind = "cubes" if cube else "squares"
    shown = ", ".join(f"{k0 + i}{str(p).translate(SUP)}" for i in range(3))
    return dict(terms=terms, labels=labels,
                rule=f"the differences are {kind} of consecutive numbers ({shown}, …)", diff="hard")


def f_diff_prime(rng, L):
    i0, a = rng.randint(0, 6), rng.randint(1, 50)
    diffs = PRIMES[i0:i0 + L - 1]
    terms, labels = run_ops(a, [("+", d) for d in diffs])
    return dict(terms=terms, labels=labels,
                rule=f"the differences are consecutive prime numbers ({word_list(diffs[:4])}, …)", diff="hard")


POWER_FORMS = [
    ("k²", lambda k: k * k, "squares of consecutive numbers", "easy"),
    ("k² + 1", lambda k: k * k + 1, "(square of the number) + 1", "medium"),
    ("k² − 1", lambda k: k * k - 1, "(square of the number) − 1", "medium"),
    ("k² + 2", lambda k: k * k + 2, "(square of the number) + 2", "medium"),
    ("k³", lambda k: k ** 3, "cubes of consecutive numbers", "easy"),
    ("k³ + 1", lambda k: k ** 3 + 1, "(cube of the number) + 1", "medium"),
    ("k³ − 1", lambda k: k ** 3 - 1, "(cube of the number) − 1", "medium"),
    ("k(k + 1)", lambda k: k * (k + 1), "product of two consecutive numbers, k × (k + 1)", "medium"),
    ("k² + k", None, None, None),  # same as k(k+1); skipped
    ("k³ + k", lambda k: k ** 3 + k, "(cube of the number) + the number", "hard"),
    ("k³ − k", lambda k: k ** 3 - k, "(cube of the number) − the number", "hard"),
    ("k² + k²", None, None, None),
]
POWER_FORMS = [f for f in POWER_FORMS if f[1]]


def f_power(rng, L):
    form, fn, desc, diff = rng.choice(POWER_FORMS)
    step = rng.choice([1, 1, 1, 2])
    k0 = rng.randint(1, 12 if "³" not in form else 5)
    if step == 2 and k0 % 2 == 0 and rng.random() < 0.5:
        k0 += 1
    ks = [k0 + i * step for i in range(L)]
    terms = [fn(k) for k in ks]

    def lab(k):
        return form.replace("k³", f"{k}³").replace("k²", f"{k}²").replace("k(k + 1)", f"{k} × {k + 1}").replace("+ k", f"+ {k}").replace("− k", f"− {k}")
    labels = [lab(k) for k in ks]
    which = "consecutive numbers" if step == 1 else ("consecutive odd numbers" if k0 % 2 else "consecutive even numbers")
    rule = f"the terms are {desc} for {which} {k0}, {k0 + step}, {k0 + 2 * step}, …"
    return dict(terms=terms, labels=labels, rule=rule, diff=diff if step == 1 else "hard", form=True)


def f_primes(rng, L):
    i0 = rng.randint(0, 25)
    every = rng.choice([1, 1, 2])
    ps = PRIMES[i0::every][:L]
    if rng.random() < 0.35:  # squares of primes
        terms = [p * p for p in ps]
        labels = [f"{p}²" for p in ps]
        return dict(terms=terms, labels=labels, rule="the terms are squares of consecutive prime numbers"
                    if every == 1 else "the terms are squares of alternate prime numbers", diff="hard", form=True)
    labels = [f"prime number {p}" for p in ps]
    rule = "the terms are consecutive prime numbers" if every == 1 else "the terms are alternate prime numbers (every second prime is skipped)"
    return dict(terms=ps, labels=labels, rule=rule, diff="medium" if every == 1 else "hard", form=True)


def f_fib(rng, L):
    a, b = rng.randint(1, 9), rng.randint(1, 12)
    three = rng.random() < 0.3
    terms = [a, b] if not three else [a, b, rng.randint(1, 9)]
    labels = [None] * len(terms)
    while len(terms) < L:
        prev = terms[-3:] if three else terms[-2:]
        terms.append(sum(prev))
        labels.append(" + ".join(map(str, prev)))
    rule = "each term is the sum of the previous three terms" if three else "each term is the sum of the previous two terms"
    return dict(terms=terms, labels=labels, rule=rule, diff="hard" if three else "medium", start=3 if three else 2)


def f_mul_inc(rng, L):
    k0 = rng.choice([1, 2])
    plus = rng.random() < 0.45
    a = rng.randint(1, 6)
    chain = []
    for i in range(L - 1):
        k = k0 + i
        chain.append([("×", k), ("+", k)] if plus else [("×", k)])
    terms, labels = run_chain(a, chain)
    if plus:
        rule = f"each term = previous term × n + n, where n = {k0}, {k0 + 1}, {k0 + 2}, …"
    else:
        rule = f"the multipliers increase by one each time: × {k0}, × {k0 + 1}, × {k0 + 2}, …"
    return dict(terms=terms, labels=labels, rule=rule, diff="hard")


def f_double_plus_inc(rng, L):
    m = rng.choice([2, 2, 3])
    c0 = rng.randint(1, 3)
    a = rng.randint(1, 8)
    chain = [[("×", m), ("+", c0 + i)] for i in range(L - 1)]
    terms, labels = run_chain(a, chain)
    return dict(terms=terms, labels=labels,
                rule=f"each term = previous term × {m} + n, where n = {c0}, {c0 + 1}, {c0 + 2}, …", diff="hard")


def f_add_mul_inc(rng, L):
    # +1, ×1, +2, ×2, +3, ×3 … (classic PSC pattern), or ×1 +1 ×2 +2
    a = rng.randint(1, 9)
    ops, k = [], rng.choice([1, 2])
    add_first = rng.random() < 0.6
    while len(ops) < L - 1:
        ops += [("+", k), ("×", k)] if add_first else [("×", k), ("+", k)]
        k += 1
    ops = ops[:L - 1]
    terms, labels = run_ops(a, ops)
    first = "+ n then × n" if add_first else "× n then + n"
    return dict(terms=terms, labels=labels, rule=f"the operations follow the order {first}, with n = 1, 2, 3, … increasing after each pair"
                if ops[0][1] == 1 else f"the operations follow the order {first}, with n = 2, 3, 4, … increasing after each pair", diff="hard")


def f_times_1_5(rng, L):
    a = 2 ** (L - 1) * rng.randint(1, 3)
    terms, labels = run_chain(a, [[("×", 3), ("÷", 2)]] * (L - 1))
    return dict(terms=terms, labels=labels, rule="each term is 1.5 times the previous term (× 3 ÷ 2)", diff="hard")


def _sub(rng, n, kind):
    """A short subsequence for interleaving: returns (terms, labels, description)."""
    if kind == "ap":
        a, d = rng.randint(1, 50), rng.choice([2, 3, 4, 5, 6, 7, 9, 10, 11])
        if rng.random() < 0.3:
            a, d = a + d * (n + 1), -d
        t, lab = run_ops(a, [("+" if d > 0 else "−", abs(d))] * (n - 1))
        return t, lab, f"{'+' if d > 0 else '−'} {abs(d)} each time"
    if kind == "gp":
        a, r = rng.randint(1, 7), rng.choice([2, 3])
        t, lab = run_ops(a, [("×", r)] * (n - 1))
        return t, lab, f"× {r} each time"
    if kind == "sq":
        k0 = rng.randint(1, 9)
        return [(k0 + i) ** 2 for i in range(n)], [f"{k0 + i}²" for i in range(n)], "squares of consecutive numbers"
    if kind == "cube":
        k0 = rng.randint(1, 4)
        return [(k0 + i) ** 3 for i in range(n)], [f"{k0 + i}³" for i in range(n)], "cubes of consecutive numbers"
    k0 = rng.randint(0, 10)
    ps = PRIMES[k0:k0 + n]
    return ps, [f"prime number {p}" for p in ps], "consecutive prime numbers"


def f_interleave(rng, L):
    combos = [("ap", "ap"), ("ap", "ap"), ("ap", "gp"), ("gp", "ap"), ("sq", "ap"), ("ap", "sq"), ("sq", "cube"),
              ("prime", "ap"), ("ap", "prime"), ("gp", "gp")]
    k1, k2 = rng.choice(combos)
    n1, n2 = (L + 1) // 2, L // 2
    if (k1, k2) == ("sq", "cube"):  # 1², 2³, 3², 4³ … (classic)
        k0 = rng.randint(1, 3)
        terms = [(k0 + i) ** (2 if i % 2 == 0 else 3) for i in range(L)]
        labels = [f"{k0 + i}{'²' if i % 2 == 0 else '³'}" for i in range(L)]
        return dict(terms=terms, labels=labels, diff="hard", form=True,
                    rule=f"the numbers {k0}, {k0 + 1}, {k0 + 2}, … are squared and cubed alternately", inter=True)
    t1, l1, d1 = _sub(rng, n1, k1)
    t2, l2, d2 = _sub(rng, n2, k2)
    if t1 is None or t2 is None:
        return None
    terms, labels = [], []
    for i in range(L):
        src_t, src_l = (t1, l1) if i % 2 == 0 else (t2, l2)
        terms.append(src_t[i // 2])
        lab = src_l[i // 2]
        labels.append(lab if lab and not lab[0].isdigit() or (lab and "²" in lab) or (lab and "³" in lab) else lab)
    rule = (f"two series are mixed alternately: the 1st, 3rd, 5th … terms follow '{d1}' "
            f"and the 2nd, 4th, 6th … terms follow '{d2}'")
    return dict(terms=terms, labels=labels, rule=rule, diff="hard", form=True, inter=True)


FAMILIES = [  # (function, weight)
    (f_ap, 7), (f_gp, 5), (f_linear, 9), (f_alt_ops, 8), (f_alt_add, 5), (f_diff_ap, 10), (f_diff_gp, 6),
    (f_diff_sq, 7), (f_diff_prime, 5), (f_power, 10), (f_primes, 4), (f_fib, 6), (f_mul_inc, 6),
    (f_double_plus_inc, 5), (f_add_mul_inc, 5), (f_times_1_5, 2), (f_interleave, 10),
]


# ---------------------------------------------------------------- ambiguity solver
def poly_predict(xs, deg):
    """If xs have a constant `deg`-th difference, return the predicted next term, else None."""
    rows = [list(xs)]
    for _ in range(deg):
        r = rows[-1]
        rows.append([b - a for a, b in zip(r, r[1:])])
    last = rows[-1]
    if len(last) < 2 or len(set(last)) != 1:
        return None
    nxt = last[-1]
    for r in reversed(rows[:-1]):
        nxt = r[-1] + nxt
    return nxt


def alt_predictions(xs):
    """Predictions of simple rules that fit ALL shown terms xs."""
    preds = set()
    for deg in (1, 2, 3):
        if len(xs) >= deg + 3:
            p = poly_predict(xs, deg)
            if p is not None:
                preds.add(p)
    if all(x != 0 for x in xs):
        ratios = {Fraction(b, a) for a, b in zip(xs, xs[1:])}
        if len(ratios) == 1:
            r = ratios.pop()
            p = xs[-1] * r
            if p.denominator == 1:
                preds.add(int(p))
    if len(xs) >= 4 and xs[1] != xs[0]:  # x -> m*x + c fitted on first three terms
        m = Fraction(xs[2] - xs[1], xs[1] - xs[0])
        c = xs[1] - m * xs[0]
        if all(m * a + c == b for a, b in zip(xs, xs[1:])):
            p = m * xs[-1] + c
            if p.denominator == 1:
                preds.add(int(p))
    if len(xs) >= 4 and all(xs[i] == xs[i - 1] + xs[i - 2] for i in range(2, len(xs))):
        preds.add(xs[-1] + xs[-2])
    return preds


# ---------------------------------------------------------------- distractors
def digit_swap(n):
    s = str(n)
    if len(s) >= 2 and s[-1] != s[-2]:
        return int(s[:-2] + s[-1] + s[-2])
    return None


def pick_distractors(ans, traps, rng, bad=()):
    out = []
    for t in traps:
        if isinstance(t, int) and t > 0 and t != ans and t not in out and t not in bad:
            out.append(t)
    rng.shuffle(out)
    out = out[:2]
    near = max(1, abs(ans) // 25)
    fill = [ans + near, ans - near, ans + 2 * near, ans - 2 * near, ans + 1, ans - 1, ans + 2, ans - 2,
            ans + 10, ans - 10, digit_swap(ans)]
    fill = [f for f in fill if isinstance(f, int)]
    rng.shuffle(fill)
    for f in fill:
        if len(out) == 3:
            break
        if f > 0 and f != ans and f not in out and f not in bad:
            out.append(f)
    return out if len(out) == 3 else None


def generic_traps(terms, i, fam):
    """Wrong-rule answers for the term at index i given the true terms before it."""
    prev = terms[:i]
    traps = []
    if len(prev) >= 2:
        d = prev[-1] - prev[-2]
        traps.append(prev[-1] + d)                       # repeats the last difference
        if prev[-2] and prev[-1] % prev[-2] == 0:
            traps.append(prev[-1] * (prev[-1] // prev[-2]))  # repeats the last ratio
    if len(prev) >= 3:
        d1, d2 = prev[-2] - prev[-3], prev[-1] - prev[-2]
        traps.append(prev[-1] + d2 + (d2 - d1) + 1)        # off-by-one on the growth of differences
        traps.append(prev[-1] + 2 * d2 - d1 - 1)
    ans = terms[i]
    if fam.get("inter") and len(prev) >= 3:
        other = prev[-1] + (prev[-1] - prev[-3])           # continues the OTHER alternate series
        traps.append(other)
    if i + 1 < len(terms):
        traps.append(terms[i + 1])                          # skips a term
    gap = ans - prev[-1] if prev else 0
    traps += [ans + gap // 2 if gap > 3 else None, ans - 1, ans + 1]
    return [t for t in traps if isinstance(t, int)]


# ---------------------------------------------------------------- question builders
def explain_lines(terms, labels, upto, start=1):
    parts = []
    for i in range(start, upto + 1):
        if labels[i]:
            lab = labels[i]
            parts.append(f"{lab} = {terms[i]}" if not lab.startswith("prime") else f"{terms[i]} ({lab})")
    return "; ".join(parts)


def q_next(fam, rng):
    terms = fam["terms"]
    n_show = len(terms) - 1
    shown, ans = terms[:n_show], terms[n_show]
    alts = alt_predictions(shown)
    if any(p != ans for p in alts):
        return None
    d = pick_distractors(ans, generic_traps(terms, n_show, fam), rng)
    if not d:
        return None
    q = f"What comes next in the series? {word_list(shown)}, ?"
    start = fam.get("start", 0 if fam.get("form") else 1)
    work = explain_lines(terms, fam["labels"], n_show, start)
    e = f"Rule: {fam['rule']}. Working: {work}. So the next number is {ans}."
    return q, ans, d, e


def q_missing(fam, rng):
    terms = fam["terms"]
    k = rng.randint(2, len(terms) - 2)
    ans = terms[k]
    shown = [str(t) if i != k else "?" for i, t in enumerate(terms)]
    traps = generic_traps(terms, k, fam)
    left, right = terms[k - 1], terms[k + 1]
    if (left + right) % 2 == 0:
        traps.append((left + right) // 2)                   # simple average trap
    d = pick_distractors(ans, traps, rng, bad=set(terms))
    if not d:
        return None
    q = f"Find the missing number (?) in the series: {', '.join(shown)}"
    start = fam.get("start", 0 if fam.get("form") else 1)
    work = explain_lines(terms, fam["labels"], len(terms) - 1, start)
    e = f"Rule: {fam['rule']}. Working: {work}. So the missing number is {ans}."
    return q, ans, d, e


def q_wrong(fam, rng):
    terms = fam["terms"]
    k = rng.randint(2, len(terms) - 2)
    true = terms[k]
    delta = rng.choice([1, 2, 3, -1, -2, -3, 10, -10]) if true > 20 else rng.choice([1, 2, -1, 3])
    wrong = true + delta
    if wrong <= 0 or wrong in terms:
        return None
    shown = terms[:k] + [wrong] + terms[k + 1:]
    others = [t for i, t in enumerate(shown) if i != k and i > 0]
    rng.shuffle(others)
    d = []
    for t in others:
        if t not in d and t != wrong:
            d.append(t)
        if len(d) == 3:
            break
    if len(d) < 3:
        return None
    q = f"Find the wrong number in the series: {word_list(shown)}"
    lab = fam["labels"][k]
    how = f" ({lab} = {true})" if lab and not lab.startswith("prime") else ""
    e = (f"Rule: {fam['rule']}. Following this rule, the term in position {k + 1} should be {true}{how}, "
         f"but the series shows {wrong}. So {wrong} is the wrong number.")
    return q, wrong, d, e


def main():
    count = int(sys.argv[sys.argv.index("--count") + 1]) if "--count" in sys.argv else 3000
    rng = random.Random(SEED)
    existing = set()
    for f in (CONTENT / "generated").glob("B2.1.json"):
        for q in load_json(f).get("questions", []):
            existing.add(norm(q["question"]))
    seen, out = set(existing), []
    stats = {}
    tries = 0
    while len(out) < count and tries < count * 80:
        tries += 1
        fn = rng.choices([f for f, _ in FAMILIES], [w for _, w in FAMILIES])[0]
        kind = rng.choices(["next", "missing", "wrong"], [55, 27, 18])[0]
        L = rng.choice([6, 7, 7]) if kind == "next" else 7
        fam = fn(rng, L)
        if not fam or not ok(fam["terms"]) or len(set(fam["terms"])) < len(fam["terms"]) - 1:
            continue
        built = {"next": q_next, "missing": q_missing, "wrong": q_wrong}[kind](fam, rng)
        if not built:
            continue
        q, ans, d, e = built
        key = norm(q)
        if key in seen:
            continue
        try:
            item = make_q(f"{UNIT}-S{len(out) + 1:04d}", UNIT, q, ans, d, e, rng=rng,
                          difficulty=fam["diff"], topic=TOPIC, source=SRC)
        except ValueError:
            continue
        item["pageOnly"] = "number-series"  # shown only on the Number Series Blogger page, not in mocks/unit practice
        seen.add(key)
        out.append(item)
        name = f"{fn.__name__}:{kind}"
        stats[name] = stats.get(name, 0) + 1
    dump_json(CONTENT / "generated" / f"{UNIT}-series.json",
              {"generator": "generators/number_series.py", "seed": SEED, "questions": out})
    fams = {}
    for k, v in stats.items():
        fams[k.split(":")[0]] = fams.get(k.split(":")[0], 0) + v
    kinds = {}
    for k, v in stats.items():
        kinds[k.split(":")[1]] = kinds.get(k.split(":")[1], 0) + v
    print(f"{len(out)} number-series questions ({tries} tries)")
    print("by family:", dict(sorted(fams.items(), key=lambda x: -x[1])))
    print("by kind:", kinds)


if __name__ == "__main__":
    main()
