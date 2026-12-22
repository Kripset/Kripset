"""Study 12 selection step: grouped cross-validation on the DEVELOPMENT pairs only."""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
import itertools, json
M,Y,g,_=dev(); u=np.unique(g); print(len(g),"pairs",len(u),"old models")
R=5; FOLDS=[]
for r in range(R):
    p=np.random.default_rng(1200+r).permutation(u)
    for k in range(5): FOLDS.append((r,np.isin(g,p[k::5])))
def cv(kind,par):
    E=np.zeros((R,)+M[:,HI].shape)
    for r,te in FOLDS: E[r][te]=fit_predict(kind,par,M[~te],Y[~te],g[~te],Y[te],M[te][:,A])-M[te][:,HI]
    return (E**2).mean(0)                      # pair x score
def base(E): return np.array([E[g==b].mean(0) for b in u])  # old model x score
AL=[.3,1,3,10,30,100,300,1000]; GA=[.03,.1,.3,1]; out={}
def rec(name,kind,grid):
    best=None; per={}
    for par in grid:
        B=base(cv(kind,par)); s=B.mean()
        if best is None or s<best[0]: best=(s,par,B)
        if "alpha" in par: per.setdefault((par.get("logit"),par.get("dP"),par.get("gamma")),[]).append((par["alpha"],B.mean(0)))
    out[name]=best; print(f"{name:28s} rmse {100*best[0]**.5:.3f}  {best[1]}",flush=True); return per
def G(**k): return [dict(zip(k,v)) for v in itertools.product(*k.values())]
for b in ["population","unchanged","mean_shift","anchored"]: rec(b,b,[{}])
rec("ridge_study11","ridge",[dict(alpha=10.)])
def persc(name,kind,per):
    gr=[]
    for k,v in per.items():
        a=[x for x,_ in v]; s=np.array([z for _,z in v]); gr.append({kk:vv for kk,vv in dict(logit=k[0],dP=k[1],gamma=k[2]).items() if vv is not None}|dict(alpha=[a[i] for i in s.argmin(0)]))
    rec(name,kind,gr)
p=rec("tuned ridge","ridge",G(logit=[False,True],dP=[False],alpha=AL)); persc("tuned ridge, per score","ridge",p)
rec("kernel ridge","rbf",G(logit=[False,True],dP=[False],gamma=GA,alpha=[.03,.1]+AL[:6]))
p=rec("N9a residual ridge","resridge",G(logit=[False,True],dP=[False,True],alpha=AL)); persc("N9b per-score","resridge",p)
rec("N9c posterior","posterior",G(logit=[False,True],shrink=[0.02,.05,.1,.2,.35,.5,.7],eps=[1e-6]))
rec("N9d kernel residual","resrbf",G(logit=[False,True],dP=[False,True],gamma=GA,alpha=[.03,.1]+AL[:6]))
ref=out[min(["tuned ridge","tuned ridge, per score","ridge_study11"],key=lambda k:out[k][0])][2].mean(1); rng=np.random.default_rng(0); I=rng.integers(0,len(u),(10000,len(u)))
for k,v in out.items():
    d=v[2].mean(1)-ref; b=d[I].mean(1)/ref.mean(); print(f"{k:28s} MSE vs best ridge {100*d.mean()/ref.mean():+6.1f}% [{100*np.quantile(b,.025):+.1f},{100*np.quantile(b,.975):+.1f}] wins {int((d<0).sum())}/{len(u)}")
json.dump({k:dict(rmse=float(100*v[0]**.5),par=v[1]) for k,v in out.items()},open(H/"tuning.json","w"),indent=1)
