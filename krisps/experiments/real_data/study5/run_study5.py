import re, string, json, numpy as np, pandas as pd
from pathlib import Path
from scipy.stats import norm as N
from scipy.optimize import brentq
H = Path(__file__).resolve().parent; G = H.parent / "data/llmdrift/generation"
TAU, FW, K = 0.02, 0.10, 8; A = FW / K
def yesno(s):
    s = str(s).lower(); return "yes" if re.search(r"\[yes\]", s) else ("no" if re.search(r"\[no\]", s) else "undetermined")
def box(s):
    m = re.search(r"boxed\{[0-9]\}", str(s).lower().replace(".", "")); return m[0] if m else "undetermined"
def nrm(s):
    if isinstance(s, float): return ""
    s = "".join(c for c in str(s).lower() if c not in set(string.punctuation)); return " ".join(re.sub(r"\b(a|an|the)\b", " ", s).split())
def last(pat, s, flags=re.I):
    m = re.findall(pat, str(s), flags); return m[-1].lower() if m else None
def letter(s):
    m = re.findall(r"[A-Ea-e]", str(s)); return m[0].lower() if m else None
def usmle_letter(a):
    m = re.findall(r"\(([A-E])\)|answer is:?\s*\(?([A-E])\b|answer:\s*\(?([A-E])\b", str(a), re.I)
    if not m: return None
    return [x for x in m[-1] if x][0].lower()
STRICT = {
    "PRIME_FULL": lambda r: int(yesno(r.answer) == str(r.ref_answer).strip().lower()),
    "COUNTAHAPPYNUMBER": lambda r: int(box(r.answer) == box(r.ref_answer) and box(r.answer) != "undetermined"),
    "USMLE": lambda r: int(("the answer is " + str(r.ref_answer).lower()) in str(r.answer).lower()),
    "HOTPOTQA": lambda r: int(nrm(r.answer) == nrm(r.ref_answer)),
}
LENIENT = {
    "PRIME_FULL": lambda r: int(last(r"\b(yes|no)\b", r.answer) == str(r.ref_answer).strip().lower()),
    "COUNTAHAPPYNUMBER": lambda r: int((last(r"(?<![0-9])([0-9])(?![0-9])", r.answer) or "x") == (re.findall(r"[0-9]", box(r.ref_answer)) or ["y"])[0]),
    "USMLE": lambda r: int(usmle_letter(r.answer) == letter(r.ref_answer)),
    "HOTPOTQA": lambda r: int(nrm(r.ref_answer) != "" and nrm(r.ref_answer) in nrm(r.answer)),
}
PAIRS = {"gpt-4": ("gpt-4-0314", "gpt-4-0613"), "gpt-3.5": ("gpt-3.5-turbo-0301", "gpt-3.5-turbo-0613")}
def cdir(r):
    return brentq(lambda c: N.cdf(-c) + N.sf(2 * r + c) - A, 0, 12)
def verdict(d):
    m, s = d.mean(), d.std(ddof=1) / np.sqrt(len(d))
    if s == 0: return "undecided"
    c, z1 = cdir(TAU / s), N.ppf(1 - A)
    return "degraded" if m < -TAU - c * s else "improved" if m > TAU + c * s else "continuous" if -TAU + z1 * s < m < TAU - z1 * s else "undecided"
rows = []
for t in STRICT:
    d = pd.read_csv(G / f"{t}_EVAL.csv"); d["ver"] = d.model.str.split("/").str[-1]
    d["S"] = d.apply(STRICT[t], axis=1).astype(float); d["L"] = d.apply(LENIENT[t], axis=1).astype(float)
    tab = d.groupby(["ver", "id"])[["S", "L"]].mean().unstack(0)
    for fam, (o, n) in PAIRS.items():
        x = tab.dropna(subset=[("S", o), ("S", n)])
        So, Sn, Lo, Ln = (x[(h, v)].to_numpy() for h, v in [("S", o), ("S", n), ("L", o), ("L", n)])
        di = (Ln - Sn) - (Lo - So); z = N.ppf(1 - 0.05 / (2 * K)); se = di.std(ddof=1) / np.sqrt(len(di))
        b, lo, hi = di.mean(), di.mean() - z * se, di.mean() + z * se
        rows.append(dict(task=t, fam=fam, n=len(di), S_old=So.mean(), S_new=Sn.mean(), L_old=Lo.mean(), L_new=Ln.mean(),
                         b_old=(Lo - So).mean(), b_new=(Ln - Sn).mean(), b=b, b_lo=lo, b_hi=hi,
                         P51=bool((lo > 0 or hi < 0) and abs(b) > TAU), verdict_S=verdict(Sn - So), verdict_L=verdict(Ln - Lo)))
R = pd.DataFrame(rows); R["P52_flip"] = R.verdict_S != R.verdict_L
pd.set_option("display.width", 250); print(R.round(3).to_string(index=False))
print("P5.1 fires on", int(R.P51.sum()), "of", len(R), "units; P5.2 verdict changes on", int(R.P52_flip.sum()))
R.to_csv(H / "study5_results.csv", index=False)
