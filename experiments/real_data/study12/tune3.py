"""Development pairs only: strongest ridge we can build (change feature added, wider and finer penalties, per score)."""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
import json
M,Y,g,_=dev(); u=np.unique(g); R=5
def cvB(k,p):
    E=np.zeros((R,)+M[:,HI].shape)
    for r in range(R):
        q=np.random.default_rng(1200+r).permutation(u)
        for j in range(5):
            te=np.isin(g,q[j::5]); E[r][te]=fit_predict(k,p,M[~te],Y[~te],g[~te],Y[te],M[te][:,A])-M[te][:,HI]
    s=(E**2).mean(0); return np.array([s[g==b].mean(0) for b in u])
AL=[3,10,30,50,70,100,150,200,300,500,1000]; frozen={}
for lg in [False,True]:
    S=np.array([cvB("ridge",dict(logit=lg,dP=True,alpha=a)).mean(0) for a in AL])
    i=S.mean(1).argmin(); print(lg,"shared",AL[i],100*S[i].mean()**.5)
    pa=dict(logit=lg,dP=True,alpha=[AL[j] for j in S.argmin(0)]); v=cvB("ridge",pa).mean(); print(lg,"per score",100*v**.5)
    for nm,p,s in [("shared",dict(logit=lg,dP=True,alpha=AL[i]),S[i].mean()),("per score",pa,v)]: frozen[f"{nm} {lg}"]=(s,p)
k=min(frozen,key=lambda k:frozen[k][0]); s,p=frozen[k]; print("strongest ridge:",k)
T=json.load(open(H/"tuning.json")); c=cvB("posterior",dict(logit=False,shrink=.02,eps=1e-6)).mean(1); r=cvB("ridge",p).mean(1)
I=np.random.default_rng(0).integers(0,len(u),(10000,len(u))); d=c-r
print("DEV posterior vs strongest ridge %.1f%%"%(100*d.mean()/r.mean()),100*np.quantile(d[I].mean(1)/r[I].mean(1),[.025,.975]),"wins",(d<0).sum())
json.dump({"candidate":["posterior",dict(logit=False,shrink=.02,eps=1e-6)],"tuned ridge":["ridge",p],"kernel ridge":["rbf",T["kernel ridge"]["par"]],"ridge (Study 11)":["ridge",dict(alpha=10.)],
 "population":["population",{}],"unchanged":["unchanged",{}],"mean_shift":["mean_shift",{}],"anchored":["anchored",{}]},open(H/"frozen.json","w"),indent=1)
