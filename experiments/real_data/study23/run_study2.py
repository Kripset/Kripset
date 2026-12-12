"""Study 2 (H2): per-capability verdicts on real GPT version changes (LLMDrift).

Scoring reimplements the authors' published rules (src/analysis/utils.py) so no
downloaded code is executed.
"""
import re, string, json
from pathlib import Path
import numpy as np, pandas as pd
from river import drift

HERE = Path(__file__).resolve().parent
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


def label(g):
    return "degraded" if g < -TAU else ("improved" if g > TAU else "continuous")


rows = []
for fam, (old, new) in PAIRS.items():
    for rep in range(SPLITS):
        rng = np.random.default_rng(rep)
        for t, tab in tables.items():
            x = tab[[old, new]].dropna().to_numpy()
            idx = rng.permutation(len(x)); a, b = x[idx[: len(x) // 2]], x[idx[len(x) // 2:]]
            diff_a = a[:, 1] - a[:, 0]
            truth = label(np.mean(b[:, 1] - b[:, 0]))
            boots = rng.choice(diff_a, size=(BOOT, len(diff_a))).mean(1)
            lo, hi = np.quantile(boots, [ALPHA / K / 2, 1 - ALPHA / K / 2])
            if hi < -TAU: kv = "degraded"
            elif lo > TAU: kv = "improved"
            elif lo >= -TAU and hi <= TAU: kv = "continuous"
            else: kv = "undecided"
            nv = label(diff_a.mean())
            stream = np.concatenate([a[:, 0], a[:, 1]])
            det = {}
            for name, f in [("adwin", drift.ADWIN), ("page_hinkley", drift.PageHinkley)]:
                dd = f(); hit = False
                for j, v in enumerate(stream):
                    dd.update(v)
                    if dd.drift_detected and j >= len(a):
                        hit = True; break
                det[name] = hit
            for m, v in [("krisps_verdict", kv), ("naive_point", nv)]:
                rows.append(dict(fam=fam, task=t, rep=rep, method=m, verdict=v, truth=truth, n=len(x)))
            for m, h in det.items():
                rows.append(dict(fam=fam, task=t, rep=rep, method=m, verdict="change" if h else "no_change", truth=truth, n=len(x)))

r = pd.DataFrame(rows)
dirm = r[r.method.isin(["krisps_verdict", "naive_point"])].copy()
dirm["decided"] = dirm.verdict != "undecided"
dirm["error"] = dirm.decided & (dirm.verdict != dirm.truth)
dirm["wrong_direction"] = ((dirm.verdict == "degraded") & (dirm.truth == "improved")) | ((dirm.verdict == "improved") & (dirm.truth == "degraded"))
per_task = dirm.groupby(["fam", "task", "method"]).agg(
    n=("n", "first"), decided=("decided", "mean"), error_rate=("error", "mean"),
    wrong_direction=("wrong_direction", "mean")).reset_index()
per_task["truth_mode"] = per_task.apply(lambda q: r[(r.fam == q.fam) & (r.task == q.task)].truth.mode()[0], axis=1)
overall = dirm.groupby("method").agg(decided=("decided", "mean"), error_rate=("error", "mean"),
                                     wrong_direction=("wrong_direction", "mean"))
st = r[r.method.isin(["adwin", "page_hinkley"])].copy()
st["changed_truth"] = st.truth != "continuous"
stream = st.groupby(["method", "changed_truth"]).apply(lambda q: (q.verdict == "change").mean()).unstack()
pd.set_option("display.width", 200)
lv = pd.DataFrame([(f, t, *v) for (f, t), v in levels.items()], columns=["fam", "task", "acc_old", "acc_new", "items"])
print(lv.round(3).to_string(index=False))
print("\nOverall (all tasks, both families, 200 splits):\n", overall.round(3))
print("\nPer task:\n", per_task.round(3).to_string(index=False))
print("\nStream detectors, detection rate by whether truth changed (False=continuous, True=changed):\n", stream.round(3))
per_task.to_csv(HERE / "study2_per_task.csv", index=False)
lv.to_csv(HERE / "study2_levels.csv", index=False)
overall.to_csv(HERE / "study2_overall.csv")
stream.to_csv(HERE / "study2_stream.csv")
