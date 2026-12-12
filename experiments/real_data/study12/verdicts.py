"""Study 12, verdict part. NEW: calibrate the chance of a WRONG VERDICT directly, not the width of an interval.
For one family, margin lam: drop if d<-tau-lam*s, gain if d>tau+lam*s, no change if |d|+lam*s<=tau.
Every verdict set shrinks as lam grows, so each calibration family has a critical lam_f = smallest lam with no wrong verdict.
The conformal quantile of lam_f bounds P(any wrong verdict for a new exchangeable family) by alpha."""
import sys, math; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
import json
CAP={"BBH":"bbh_","MATH":"math_","MUSR":"musr_","GPQA":"gpqa_"}; W=np.array([[COLS[c] if c.startswith(p) else 0 for c in C] for p in CAP.values()],float); W/=W.sum(1,keepdims=True); WH=W[:,HI]
AL,EPS=.10,1e-12
def critical(d,t,s,tau):
    """d estimated gap, t true gap (n x 4) -> smallest lam with no wrong verdict (supremum of lam at which some verdict is wrong)."""
    drop=np.where(t>=-tau,(-tau-d)/s,-np.inf); gain=np.where(t<=tau,(d-tau)/s,-np.inf); same=np.where(abs(t)>tau,(tau-abs(d))/s,-np.inf)
    return np.maximum(0,np.maximum(np.maximum(drop,gain),same).max(1)+1e-9)
def decide(d,s,lam,tau): return np.where(d<-tau-lam*s,-1,np.where(d>tau+lam*s,1,np.where(abs(d)+lam*s<=tau,0,9)))
def quant(R): r=math.ceil((len(R)+1)*(1-AL)); return np.sort(R)[r-1] if r<=len(R) else np.inf
def oof(F,M,Y,g,seed):
    o=np.zeros((len(g),len(HI))); p=np.random.default_rng(seed).permutation(np.unique(g))
    for k in range(5): te=np.isin(g,p[k::5]); o[te]=fit_predict(*F,M[~te],Y[~te],g[~te],Y[te],M[te][:,A])
    return o
def evaluate(F,tr,te,tau,reps=200,seed=0):
    """tr, te: (M,Y,g). Calibration errors are out of fold on tr; the estimator for te is fitted on all of tr."""
    M,Y,g=tr; Mt,Yt,gt=te; gapc=(Y-M)@W.T; gapt=(Yt-Mt)@W.T; u,ut=np.unique(g),np.unique(gt); rng=np.random.default_rng(seed)
    dt=Yt@W.T-fit_predict(*F,M,Y,g,Yt,Mt[:,A])@WH.T; T=np.where(gapt<-tau,-1,np.where(gapt>tau,1,0)); O=[oof(F,M,Y,g,seed+j) for j in range(4)]; res={m:[[],[],[]] for m in("verdict","interval")}
    for r in range(reps):
        dc=Y@W.T-O[r%4]@WH.T; e=dc-gapc; s=np.sqrt(wts(g)@e**2); ix=np.array([rng.choice(np.where(g==b)[0]) for b in u])
        for m,R in(("verdict",critical(dc[ix],gapc[ix],s,tau)),("interval",(abs(e[ix])/s).max(1))):
            L=decide(dt,s,quant(R),tau); w=((L!=9)&(L!=T)); a=lambda x:np.array([x[gt==b].mean(0) for b in ut]); res[m][0].append(a(w.any(1))); res[m][1].append(a(L!=9)); res[m][2].append(a(w))
    return ut,{m:[np.mean(x,0) for x in v] for m,v in res.items()}
def summary(v):
    f,d,w=v; I=np.random.default_rng(3).integers(0,len(f),(10000,len(f))); dm=d.mean(1)
    return dict(any_wrong=100*f.mean(),any_wrong_ci=(100*np.quantile(f[I].mean(1),[.025,.975])).tolist(),decided=100*dm.mean(),decided_ci=(100*np.quantile(dm[I].mean(1),[.025,.975])).tolist(),
        wrong_share_of_issued=100*w.sum()/max(d.sum(),1e-9),decided_by_cap=dict(zip(CAP,(100*d.mean(0)).round(1).tolist())))
def nested_dev():
    M,Y,g,_=dev(); u=np.unique(g); F=json.load(open(H/"frozen.json"))
    for m in("candidate","tuned ridge"):
        for tau in(.02,.05):
            acc={k:[[],[],[]] for k in("verdict","interval")}
            for rep in range(4):
                p=np.random.default_rng(77+rep).permutation(u)
                for k in range(5):
                    te=np.isin(g,p[k::5]); _,o=evaluate(F[m],(M[~te],Y[~te],g[~te]),(M[te],Y[te],g[te]),tau,40,rep)
                    for q in acc: [acc[q][i].append(o[q][i]) for i in range(3)]
            for q in acc: print(m,tau,q,{k:np.round(v,1) if not isinstance(v,dict) else v for k,v in summary([np.concatenate(x) for x in acc[q]]).items()},flush=True)
if __name__=="__main__": nested_dev()
