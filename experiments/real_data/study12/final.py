"""Study 12 final test. Run once on fresh pairs. Methods come from frozen.json; nothing is tuned here."""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
import json
F=json.load(open(H/"frozen.json")); M,Y,g,_=dev(); Mt,Yt,gt,nt=load(pd.read_csv(S/"data/olb/fresh_pairs.csv"),pd.read_csv(S/"data/olb_sub/fresh_subtask_scores.csv",index_col=0))
assert not (set(gt)|set(nt))&(set(g)|set(_))
u=np.unique(gt); n=len(u); rng=np.random.default_rng(12); I=rng.integers(0,n,(10000,n)); out=dict(pairs=len(gt),old_models=n)
# connected groups: old models linked through shared ancestry inside the fresh set
par={x:x for x in set(gt)|set(nt)}
def f(x):
    while par[x]!=x: x=par[x]
    return x
for a,b in zip(gt,nt): par[f(a)]=f(b)
comp=np.array([f(b) for b in u]); cu=np.unique(comp); out["linked_groups"]=len(cu)
def agg(E): return np.array([E[gt==b].mean() for b in u])
def cmp(a,b,idx=I):
    d=a-b; bs=a[idx].mean(1)/b[idx].mean(1)-1; return dict(rmse_a=float(100*a.mean()**.5),rmse_b=float(100*b.mean()**.5),change_pct=float(100*(a.mean()/b.mean()-1)),ci=[float(x) for x in 100*np.quantile(bs,[.025,.975])],
        diff_ci=[float(x) for x in 1e4*np.quantile(d[idx].mean(1),[.025,.975])],p_one_sided=float((1+(d[idx].mean(1)>=0).sum())/(len(idx)+1)),wins=int((d<0).sum()),of=len(a))
P={k:fit_predict(k0,p,M,Y,g,Yt,Mt[:,A]) for k,(k0,p) in F.items()}; e={k:agg(((v-Mt[:,HI])**2).mean(1)) for k,v in P.items()}
out["rmse"]={k:float(100*v.mean()**.5) for k,v in e.items()}; out["mean_abs_error"]={k:float(100*agg(abs(v-Mt[:,HI]).mean(1)).mean()) for k,v in P.items()}
c=e["candidate"]; out["vs"]={k:cmp(c,v) for k,v in e.items() if k!="candidate"}
w=out["vs"]; out["W1"]=w["tuned ridge"]["diff_ci"][1]<0; out["W2"]=w["population"]["diff_ci"][1]<0; out["W3"]=w["kernel ridge"]["diff_ci"][1]<0
# sensitivity: resample linked groups
gs=[np.where(comp==x)[0] for x in cu]; d=c-e["tuned ridge"]; bs=[]
for _b in range(10000):
    ix=np.concatenate([gs[j] for j in rng.integers(0,len(gs),len(gs))]); bs.append(c[ix].mean()/e["tuned ridge"][ix].mean()-1)
out["W1_linked_group_ci"]=[float(x) for x in 100*np.quantile(bs,[.025,.975])]
# region 1: small changes
thr=np.median(abs(Y-M)[:,A].mean(1)); s=abs(Yt-Mt)[:,A].mean(1)<thr
def sub(mask):
    uu=np.unique(gt[mask]); ag=lambda E:np.array([E[mask&(gt==b)].mean() for b in uu]); J=rng.integers(0,len(uu),(10000,len(uu)))
    return cmp(*[ag(((P[k]-Mt[:,HI])**2).mean(1)) for k in ("candidate","tuned ridge")],J)
out["R1 small changes"]=sub(s); out["R1 large changes (for contrast)"]=sub(~s)
# region 2: 15 development families
A2=np.zeros((50,n)); B2=A2.copy(); db=np.unique(g)
for r in range(50):
    k=np.isin(g,np.random.default_rng(5000+r).choice(db,15,False))
    for X,m in ((A2,"candidate"),(B2,"tuned ridge")): X[r]=agg(((fit_predict(*F[m],M[k],Y[k],g[k],Yt,Mt[:,A])-Mt[:,HI])**2).mean(1))
out["R2 15 families"]=cmp(A2.mean(0),B2.mean(0))
# region 3: average over descendants
mu=[b for b in u if (gt==b).sum()>1]; J=rng.integers(0,len(mu),(10000,len(mu)))
t=[np.array([((P[k][gt==b].mean(0)-Mt[gt==b][0][HI])**2).mean() for b in mu]) for k in ("candidate","tuned ridge")]; out["R3 several descendants"]=cmp(*t,J)
ps=sorted((out[k]["p_one_sided"],k) for k in out if k.startswith("R") and "contrast" not in k); m=0
for i,(p,k) in enumerate(ps): m=max(m,min(1,p*(3-i))); out[k]["holm_p"]=m
json.dump(out,open(H/"study12_results.json","w"),indent=1); print(json.dumps(out,indent=1))
