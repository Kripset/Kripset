"""Study 12 verdict test on the fresh pairs. Run once. Calibrated and fitted on development pairs only."""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
import verdicts as V; from common import *
import json
F=json.load(open(H/"frozen.json")); D=dev()[:3]; fr=load(pd.read_csv(S/"data/olb/fresh_pairs.csv"),pd.read_csv(S/"data/olb_sub/fresh_subtask_scores.csv",index_col=0))[:3]
base=V.fit_predict
def fp(kind,par,M,Y,g,Yt,Pt):           # "blind" baseline: assumes every new model changed by the average amount, whatever its scores
    return Yt[:,HI]-wts(g)@(Y-M)[:,HI] if kind=="blind" else base(kind,par,M,Y,g,Yt,Pt)
V.fit_predict=fp; out={}; raw={}
for m,f in {"Krisps":F["candidate"],"tuned ridge":F["tuned ridge"],"blind":["blind",{}]}.items():
    for tau in(.02,.05):
        _,o=V.evaluate(f,D,fr,tau)
        for q in o: out[f"{m} tau={tau} {q}"]=V.summary(o[q]); raw[m,tau,q]=o[q][1].mean(1)
I=np.random.default_rng(4).integers(0,len(raw["Krisps",.02,"verdict"]),(10000,len(raw["Krisps",.02,"verdict"])))
def df(a,b): d=raw[a]-raw[b]; return dict(points=100*d.mean(),ci=(100*np.quantile(d[I].mean(1),[.025,.975])).tolist())
for tau in(.02,.05):
    out[f"tau={tau} new minus old rule"]=df(("Krisps",tau,"verdict"),("Krisps",tau,"interval")); out[f"tau={tau} Krisps minus ridge"]=df(("Krisps",tau,"verdict"),("tuned ridge",tau,"verdict")); out[f"tau={tau} Krisps minus blind"]=df(("Krisps",tau,"verdict"),("blind",tau,"verdict"))
json.dump(out,open(H/"study12_verdicts.json","w"),indent=1,default=float)
for k,v in out.items(): print(k,{a:(np.round(b,1).tolist() if not isinstance(b,dict) else b) for a,b in v.items()})
