"""Run the pre-registered CAFT study on HELM Lite item-level data.
Usage: python run_caft.py helm_items.csv.gz out.json
"""
import sys, json
import numpy as np, pandas as pd
from caft import rasch_jml, caft_scores, baseline_scores, conf_p

TRAIN = {"openai": [("text-davinci-002", "text-davinci-003"), ("gpt-4-0613", "gpt-4-1106-preview"),
                    ("gpt-4-1106-preview", "gpt-4-turbo-2024-04-09"), ("gpt-4o-2024-05-13", "gpt-4o-2024-08-06"),
                    ("gpt-3.5-turbo-0613", "gpt-4o-mini-2024-07-18")],
         "meta": [("llama-65b", "llama-2-70b"), ("llama-2-70b", "llama-3-70b"),
                  ("llama-3-70b", "llama-3.1-70b-instruct-turbo"),
                  ("llama-3.1-70b-instruct-turbo", "llama-3.3-70b-instruct-turbo"),
                  ("llama-2-7b", "llama-3-8b"), ("llama-3-8b", "llama-3.1-8b-instruct-turbo")],
         "mistralai": [("mistral-large-2402", "mistral-large-2407"), ("mistral-7b-v0.1", "mistral-7b-instruct-v0.3"),
                       ("mixtral-8x7b-32kseqlen", "mixtral-8x22b")],
         "writer": [("palmyra-x-v2", "palmyra-x-v3"), ("palmyra-x-v3", "palmyra-x-004")],
         "01-ai": [("yi-34b", "yi-large-preview")],
         "microsoft": [("phi-2", "phi-3-small-8k-instruct")]}
TEST = {"research": [("assistant-instant-v1", "assistant-instant-1.2"), ("assistant-v1.3", "assistant-2.0"),
                      ("assistant-2.0", "assistant-2.1"), ("assistant-3-sonnet-20240229", "assistant-3-5-sonnet-20240620"),
                      ("assistant-3-5-sonnet-20240620", "assistant-3-5-sonnet-20241022"),
                      ("assistant-3-haiku-20240307", "assistant-3-5-haiku-20241022")],
        "google": [("gemini-1.0-pro-001", "gemini-1.0-pro-002"), ("gemini-1.5-pro-preview-0409", "gemini-1.5-pro-001"),
                   ("gemini-1.5-pro-001", "gemini-1.5-pro-002"), ("gemini-1.5-flash-001", "gemini-1.5-flash-002"),
                   ("gemma-7b", "gemma-2-9b-it"), ("text-bison@001", "gemini-1.0-pro-001")],
        "qwen": [("qwen1.5-72b", "qwen2-72b-instruct"), ("qwen2-72b-instruct", "qwen2.5-72b-instruct-turbo"),
                 ("qwen1.5-7b", "qwen2.5-7b-instruct-turbo")],
        "cohere": [("command", "command-r")],
        "ai21": [("j2-jumbo", "jamba-instruct"), ("jamba-instruct", "jamba-1.5-large")],
        "deepseek-ai": [("deepseek-llm-67b-chat", "deepseek-v3")]}
GROUPS = ["mmlu", "med_qa", "commonsense", "legalbench", "gsm", "math"]
TRAIN_G, TEST_G = {"mmlu", "legalbench", "commonsense"}, {"med_qa", "gsm", "math"}
DELTAS = [0.02, 0.05, 0.10]
SEEDS = 20
ALPHA = 0.05
COMP = ("break", "leak", "swap")
BASE = ("B1_dacc", "B2_mcnemar", "B3_pagehinkley", "B4_cusum", "B5_cplr", "B6_lzB", "B7_dlz")


def lab(m):
    return m.split("_", 1)[0]


def main(path, out):
    d = pd.read_csv(path)
    d["group"] = d.scenario.str.split(":").str[0]
    d["sc"] = d.scenario.str.replace(",stop=none", "", regex=False)
    d["item"] = d.sc + "|" + d.instance.astype(str)
    d = d.sort_values("release").drop_duplicates(["model", "item"], keep="last")
    mats = {g: d[d.group == g].pivot(index="model", columns="item", values="correct") for g in GROUPS}
    models = sorted(d.model.unique())
    bcache = {}

    def diff(g, excl):
        key = (g, tuple(sorted(excl)))
        if key not in bcache:
            M = mats[g]
            coh = M.loc[[m for m in M.index if lab(m) not in excl]]
            bcache[key] = pd.Series(rasch_jml(coh.values), index=M.columns)
        return bcache[key]

    def unit(A, B, g, excl):
        M = mats[g]
        if A not in M.index or B not in M.index:
            return None
        b = diff(g, excl)
        row = M.loc[[A, B]].T.join(b.rename("b")).dropna()
        if len(row) < 200:
            return None
        return row.iloc[:, 0].values.astype(float), row.iloc[:, 1].values.astype(float), row.b.values, row.index

    def all_scores(yA, yB, b, seed):
        s = caft_scores(yA, yB, b)
        s.update(baseline_scores(yA, yB, b, np.random.default_rng(seed)))
        return s

    units = []
    for split, D in (("train", TRAIN), ("test", TEST)):
        for lb, pairs in D.items():
            for a, bb in pairs:
                A, B = f"{lb}_{a}", f"{lb}_{bb}"
                for g in GROUPS:
                    u = unit(A, B, g, {lb})
                    if u is None:
                        continue
                    yA, yB, b, items = u
                    units.append(dict(split=split, lab=lb, A=A, B=B, g=g, n=len(yA),
                                      accA=yA.mean(), accB=yB.mean(),
                                      s=all_scores(yA, yB, b, 0)))
    print("units", sum(u["split"] == "train" for u in units), sum(u["split"] == "test" for u in units))

    def calib(cond):
        cal = [u["s"] for u in units if u["split"] == "train" and cond(u)]
        return {k: np.array([c[k] for c in cal]) for k in COMP + BASE}, len(cal)

    def decide(s, cal):
        ps = {k: conf_p(s[k], cal[k]) for k in COMP}
        k = min(ps, key=ps.get)
        res = {"CAFT": 3 * ps[k] <= ALPHA, "attr": k}
        for k2 in BASE:
            res[k2] = conf_p(s[k2], cal[k2]) <= ALPHA
        return res

    results = {}
    for setting, ccond, tcond in (("primary", lambda u: True, lambda u: True),
                                  ("heldout_groups", lambda u: u["g"] in TRAIN_G, lambda u: u["g"] in TEST_G)):
        cal, ncal = calib(ccond)
        test = [u for u in units if u["split"] == "test" and tcond(u)]
        rec = {"n_cal": ncal, "n_test_units": len(test)}
        dets = ["CAFT"] + list(BASE)
        # null: genuine held-out units
        fa = [decide(u["s"], cal) for u in test]
        rec["null"] = {k: [int(sum(r[k] for r in fa)), len(fa)] for k in dets}
        rec["null_flagged"] = [dict(A=u["A"], B=u["B"], g=u["g"], attr=r["attr"], accA=u["accA"], accB=u["accB"])
                               for u, r in zip(test, fa) if r["CAFT"]]
        # injections
        for kind in ("break", "leak"):
            for dl in DELTAS:
                hits = {k: 0 for k in dets}; tot = 0; attr_ok = 0; alarms = 0
                for ui, u in enumerate(test):
                    yA, yB, b, _ = unit(u["A"], u["B"], u["g"], {u["lab"]})
                    m = int(round(dl * len(yB)))
                    pool = np.where(yB == (1 if kind == "break" else 0))[0]
                    if len(pool) < m or m == 0:
                        continue
                    for sd in range(SEEDS):
                        rng = np.random.default_rng(1000 * ui + sd + int(dl * 1e4))
                        y2 = yB.copy(); y2[rng.choice(pool, m, replace=False)] = 0 if kind == "break" else 1
                        r = decide(all_scores(yA, y2, b, sd), cal)
                        tot += 1
                        for k in dets:
                            hits[k] += int(r[k])
                        if r["CAFT"]:
                            alarms += 1; attr_ok += int(r["attr"] == kind)
                rec[f"{kind}_{dl}"] = {"hits": hits, "n": tot, "attr_ok": attr_ok, "alarms": alarms}
        # swap
        hits = {k: 0 for k in dets}; tot = 0; attr_ok = 0; alarms = 0; swaps = []
        for u in test:
            M = mats[u["g"]]
            best = None
            for C in models:
                if lab(C) == u["lab"] or C not in M.index:
                    continue
                b = diff(u["g"], {u["lab"], lab(C)})
                row = M.loc[[u["A"], u["B"], C]].T.join(b.rename("b")).dropna()
                if len(row) < 200:
                    continue
                gap = abs(row.iloc[:, 2].mean() - row.iloc[:, 1].mean())
                if gap <= 0.03 and (best is None or gap < best[0]):
                    best = (gap, C, row)
            if best is None:
                continue
            _, C, row = best
            yA, yC, b = row.iloc[:, 0].values.astype(float), row.iloc[:, 2].values.astype(float), row.b.values
            r = decide(all_scores(yA, yC, b, 0), cal)
            tot += 1
            for k in dets:
                hits[k] += int(r[k])
            if r["CAFT"]:
                alarms += 1; attr_ok += int(r["attr"] == "swap")
            swaps.append(dict(A=u["A"], B=u["B"], C=C, g=u["g"], caft=bool(r["CAFT"]), attr=r["attr"]))
        rec["swap"] = {"hits": hits, "n": tot, "attr_ok": attr_ok, "alarms": alarms, "pairs": swaps}
        results[setting] = rec
    results["units"] = [{k: (v if k != "s" else {kk: float(vv) for kk, vv in v.items()}) for k, v in u.items()}
                        for u in units]
    json.dump(results, open(out, "w"), indent=1, default=float)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
