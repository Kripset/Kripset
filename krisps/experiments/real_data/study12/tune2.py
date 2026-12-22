"""Development pairs only: the first posterior grid stopped at its edge, so extend it; add the plan's N9e average;
and give ridge a fair extra chance (old-change feature, finer penalties)."""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
import json
M,Y,g,_=dev(); u=np.unique(g); R=5
def cvp(f):
    E=np.zeros((R,)+M[:,HI].shape)
    for r in range(R):
        p=np.random.default_rng(1200+r).permutation(u)
        for k in range(5):
            te=np.isin(g,p[k::5]); E[r][te]=f(M[~te],Y[~te],g[~te],Y[te],M[te][:,A])-M[te][:,HI]
    return np.array([(E**2).mean(0)[g==b].mean() for b in u])
T0=json.load(open(H/"tuning.json")); res={}
def one(k,p): return lambda *a: fit_predict(k,p,*a)
for s in [0,.0025,.005,.01,.02,.03]:
    for e in [1e-6,1e-4,4e-4,1.6e-3]: res[f"posterior {s} {e}"]=cvp(one("posterior",dict(logit=False,shrink=s,eps=e)))
for a in [5,15,20,30,50,70]: res[f"ridge+dP {a}"]=cvp(one("ridge",dict(logit=False,dP=True,alpha=a)))
P=dict(logit=False,shrink=.02,eps=1e-6); B=T0["N9b per-score"]["par"]; K=T0["N9d kernel residual"]["par"]
res["N9e posterior+N9b"]=cvp(lambda *a:.5*fit_predict("posterior",P,*a)+.5*fit_predict("resridge",B,*a))
res["N9e posterior+N9d"]=cvp(lambda *a:.5*fit_predict("posterior",P,*a)+.5*fit_predict("resrbf",K,*a))
for k,v in res.items(): print(f"{k:28s}{100*v.mean()**.5:.3f}")
json.dump({k:float(100*v.mean()**.5) for k,v in res.items()},open(H/"tuning2.json","w"),indent=1)
