"""Pre-registered CAFT-2 test on fresh HELM MMLU data (52 subjects). See PREREG_DETECTOR_v2.md.
Usage: python run_caft2.py helm_mmlu_items.csv.gz out.json
"""
import sys, json
import numpy as np, pandas as pd
from caft import rasch_jml, conf_p, baseline_scores
from run_caft import TRAIN, TEST, lab
from explore_candidates import features

ALPHA = 0.05
DELTAS = [0.02, 0.05, 0.10]
SEEDS = 20
BREAK = ("C1_tbreak_cond", "C7_neg_lossslope")
LEAK = ("C4_tleak_rasch", "C2_tleak_cond")
BASE = ("B1_dacc", "B2_mcnemar", "B3_pagehinkley", "B4_cusum", "B5_cplr", "B6_lzB", "B7_dlz")


def main(path, out):
    d = pd.read_csv(path)
    subs = sorted(d.subject.unique())
    blk = {s: i % 4 for i, s in enumerate(subs)}
    d["block"] = d.subject.map(blk)
    d["item"] = d.subject + "|" + d.instance.astype(str)
    d = d.sort_values("release").drop_duplicates(["model", "item"], keep="last")
    mats = {k: d[d.block == k].pivot(index="model", columns="item", values="correct") for k in range(4)}
    models = sorted(d.model.unique())
    bc = {}

    def diff(k, excl):
        key = (k, tuple(sorted(excl)))
        if key not in bc:
            M = mats[k]
            bc[key] = pd.Series(rasch_jml(M.loc[[m for m in M.index if lab(m) not in excl]].values), index=M.columns)
        return bc[key]

    def scores(yA, yB, b, seed=0):
        f = features(yA, yB, b)
        f.update(baseline_scores(yA, yB, b, np.random.default_rng(seed)))
        return f

    units = []
    for split, D in (("train", TRAIN), ("test", TEST)):
        for lb, pairs in D.items():
            for a, bb in pairs:
                A, B = f"{lb}_{a}", f"{lb}_{bb}"
                for k in range(4):
                    M = mats[k]
                    if A not in M.index or B not in M.index:
                        continue
                    row = M.loc[[A, B]].T.join(diff(k, {lb}).rename("b")).dropna()
                    if len(row) < 200:
                        continue
                    yA, yB, b = row.iloc[:, 0].values.astype(float), row.iloc[:, 1].values.astype(float), row.b.values
                    units.append(dict(split=split, lab=lb, A=A, B=B, k=k, n=len(yA), accA=yA.mean(), accB=yB.mean(),
                                      y=(yA, yB, b), s=scores(yA, yB, b)))
    cal = [u["s"] for u in units if u["split"] == "train"]
    calv = {c: np.array([s[c] for s in cal]) for c in BREAK + LEAK + BASE}

    def side(s, cols):
        return np.mean([(calv[c] < s[c]).mean() for c in cols])
    cal_b = np.array([side(s, BREAK) for s in cal]); cal_l = np.array([side(s, LEAK) for s in cal])

    def decide(s):
        pb, pl = conf_p(side(s, BREAK), cal_b), conf_p(side(s, LEAK), cal_l)
        r = {"CAFT2": 2 * min(pb, pl) <= ALPHA, "attr": "break" if pb <= pl else "leak"}
        for c in BASE:
            r[c] = conf_p(s[c], calv[c]) <= ALPHA
        return r

    dets = ["CAFT2"] + list(BASE)
    test = [u for u in units if u["split"] == "test"]
    rec = {"n_cal": len(cal), "n_test": len(test)}
    nul = [decide(u["s"]) for u in test]
    rec["null"] = {c: [int(sum(r[c] for r in nul)), len(nul)] for c in dets}
    rec["null_flagged"] = [dict(A=u["A"], B=u["B"], block=u["k"], attr=r["attr"], accA=u["accA"], accB=u["accB"])
                           for u, r in zip(test, nul) if r["CAFT2"]]
    for kind in ("break", "leak"):
        for dl in DELTAS:
            hits = {c: 0 for c in dets}; tot = alarms = ok = 0
            for ui, u in enumerate(test):
                yA, yB, b = u["y"]
                m = int(round(dl * len(yB)))
                pool = np.where(yB == (1 if kind == "break" else 0))[0]
                if len(pool) < m or m == 0:
                    continue
                for sd in range(SEEDS):
                    rng = np.random.default_rng(1000 * ui + sd + int(dl * 1e4))
                    y2 = yB.copy(); y2[rng.choice(pool, m, replace=False)] = 0 if kind == "break" else 1
                    r = decide(scores(yA, y2, b, sd)); tot += 1
                    for c in dets:
                        hits[c] += int(r[c])
                    if r["CAFT2"]:
                        alarms += 1; ok += int(r["attr"] == kind)
            rec[f"{kind}_{dl}"] = {"hits": hits, "n": tot, "alarms": alarms, "attr_ok": ok}
    hits = {c: 0 for c in dets}; tot = 0; sw = []
    for u in test:
        M = mats[u["k"]]; best = None
        for C in models:
            if lab(C) == u["lab"] or C not in M.index:
                continue
            r2 = M.loc[[u["A"], u["B"], C]].T.join(diff(u["k"], {u["lab"], lab(C)}).rename("b")).dropna()
            if len(r2) < 200:
                continue
            gap = abs(r2.iloc[:, 2].mean() - r2.iloc[:, 1].mean())
            if gap <= 0.03 and (best is None or gap < best[0]):
                best = (gap, C, r2)
        if best is None:
            continue
        r2 = best[2]
        r = decide(scores(r2.iloc[:, 0].values.astype(float), r2.iloc[:, 2].values.astype(float), r2.b.values))
        tot += 1
        for c in dets:
            hits[c] += int(r[c])
        sw.append(dict(A=u["A"], B=u["B"], C=best[1], block=u["k"], caft2=bool(r["CAFT2"])))
    rec["swap"] = {"hits": hits, "n": tot, "pairs": sw}
    rec["units"] = [{k: v for k, v in u.items() if k not in ("y",)} for u in units]
    json.dump(rec, open(out, "w"), indent=1, default=float)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
