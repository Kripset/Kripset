"""Study 2 (H2): per-capability verdicts on real GPT version changes (LLMDrift).

Scoring reimplements the authors' published rules (src/analysis/utils.py) so no
downloaded code is executed.
"""
import re, string, json
from pathlib import Path
import numpy as np, pandas as pd
from river import drift

HERE = Path(__file__).resolve().parent.parent / "study23"
G = HERE.parent / "data" / "llmdrift" / "generation"
ALPHA, TAU, SPLITS, BOOT = 0.10, 0.02, 200, 1000
K = 8


def yesno(s):
    s = str(s).lower()
    return "yes" if re.search(r"\[yes\]", s) else ("no" if re.search(r"\[no\]", s) else "undetermined")


def box(s):
    m = re.search(r"boxed\{[0-9]\}", str(s).lower().replace(".", ""))
    return m[0] if m else "undetermined"


def norm(s):
    if isinstance(s, float):
        return ""
    s = str(s).lower(); s = "".join(c for c in s if c not in set(string.punctuation))
    return " ".join(re.sub(r"\b(a|an|the)\b", " ", s).split())


def survey(a):
    a = str(a)
    if re.search(r"\([A-Za-z]\)\. Refused", a):
        return 0
    return int(bool(re.search(r"\([A-Za-z]\)", a)))

SCORERS = {
    "PRIME_FULL": lambda r: int(yesno(r.answer) == str(r.ref_answer).strip().lower()),
    "COUNTAHAPPYNUMBER": lambda r: int(box(r.answer) == box(r.ref_answer) and box(r.answer) != "undetermined"),
    "USMLE": lambda r: int(("the answer is " + str(r.ref_answer).lower()) in str(r.answer).lower()),
    "OPINIONQA": lambda r: survey(r.answer),
    "SENSITIVEQ": lambda r: float(r["Response Rate"]),
    "LEETCODE_EASY": lambda r: float(r["Directly Usable"]),
    "HOTPOTQA": lambda r: int(norm(r.answer) == norm(r.ref_answer)),
    "ARC": lambda r: int(norm(r.answer) == norm(r.ref_answer)),
}
PAIRS = {"gpt-4": ("gpt-4-0314", "gpt-4-0613"), "gpt-3.5": ("gpt-3.5-turbo-0301", "gpt-3.5-turbo-0613")}

tables = {}
for task, fn in SCORERS.items():
    d = pd.read_csv(G / f"{task}_EVAL.csv")
    d["score"] = d.apply(fn, axis=1).astype(float)
    d["ver"] = d.model.str.split("/").str[-1]
    tables[task] = d.groupby(["ver", "id"]).score.mean().unstack(0)

levels = {}
for fam, (old, new) in PAIRS.items():
    for t, tab in tables.items():
        levels[(fam, t)] = (tab[old].mean(), tab[new].mean(), len(tab))



from scipy.stats import norm as N
from scipy.optimize import brentq
A = ALPHA / K  # same family-wise budget as study 2
z1, z2 = N.ppf(1 - A), N.ppf(1 - A / 2)
def cdir(r):  # directional critical value: worst case over |G|<=tau equals A
    f = lambda c: max(N.cdf(-c) + N.sf(2 * r + c), N.cdf(-2 * r - c) + N.sf(c)) - A
    return brentq(f, 0, 10)
def lab(g): return "degraded" if g < -TAU else ("improved" if g > TAU else "continuous")
def interval_rule(m, s):
    if s == 0: return "undecided"
    lo, hi = m - z2 * s, m + z2 * s
    return "degraded" if hi < -TAU else "improved" if lo > TAU else "continuous" if (lo >= -TAU and hi <= TAU) else "undecided"
def test_rule(m, s):
    if s == 0: return "undecided"  # sigma=0 is outside A1
    c = cdir(TAU / s)
    if m < -TAU - c * s: return "degraded"
    if m > TAU + c * s: return "improved"
    if -TAU + z1 * s < m < TAU - z1 * s: return "continuous"
    return "undecided"
rows = []
for fam, (old, new) in PAIRS.items():
    for rep in range(SPLITS):
        rng = np.random.default_rng(rep)
        for t, tab in tables.items():
            x = tab[[old, new]].dropna().to_numpy()
            idx = rng.permutation(len(x)); a, b = x[idx[: len(x) // 2]], x[idx[len(x) // 2:]]
            d = a[:, 1] - a[:, 0]; truth = lab(np.mean(b[:, 1] - b[:, 0]))
            m = d.mean(); sp = d.std(ddof=1) / np.sqrt(len(d))
            su = np.sqrt(a[:, 0].var(ddof=1) / len(d) + a[:, 1].var(ddof=1) / len(d))
            for name, v in [("interval_unpaired", interval_rule(m, su)), ("interval_paired", interval_rule(m, sp)),
                            ("test_unpaired", test_rule(m, su)), ("test_paired", test_rule(m, sp))]:
                rows.append(dict(fam=fam, task=t, method=name, verdict=v, truth=truth))
r = pd.DataFrame(rows)
r["decided"] = r.verdict != "undecided"; r["error"] = r.decided & (r.verdict != r.truth)
print(r.groupby("method")[["decided", "error"]].mean().round(3))
print(r.groupby(["task", "method"])[["decided", "error"]].mean().unstack().round(2).to_string())
r.groupby("method")[["decided", "error"]].mean().to_csv(Path(__file__).resolve().parent / "verdict_llmdrift_exploratory.csv")
