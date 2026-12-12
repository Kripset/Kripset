import numpy as np, pandas as pd, re
from pathlib import Path
H=Path(__file__).resolve().parent; S=H.parent
src=(S/"study8/run_study8.py").read_text(); ns={}; exec(src[src.index("BBH = ["):src.index("sc = pd")],{"np":np},ns)
C,COLS=ns["C"],ns["COLS"]; N=np.array([COLS[c] for c in C],float)
A=[C.index("ifeval"),C.index("mmlu_pro")]; HI=[i for i in range(len(C)) if i not in A]
def load(pr,sc):
    pr=pr[["fullname","Base Model"]].drop_duplicates(); pr=pr[pr.fullname.isin(sc.index)&pr["Base Model"].isin(sc.index)]
    M,Y=sc.loc[pr["Base Model"],C].to_numpy(),sc.loc[pr.fullname,C].to_numpy(); ok=~(np.isnan(M).any(1)|np.isnan(Y).any(1))
    return M[ok],Y[ok],pr["Base Model"].to_numpy()[ok],pr.fullname.to_numpy()[ok]
def dev():
    pr=pd.read_csv(S/"data/olb/olb_pairs.csv"); return load(pr[pr["Base Model"]!="mistral-community/Mixtral-8x22B-v0.1"],pd.read_csv(S/"data/olb_sub/subtask_scores.csv",index_col=0))
def wts(g): _,i,n=np.unique(g,return_inverse=True,return_counts=True); return 1/n[i]/len(n)
def T(X,logit,n): 
    if not logit: return X
    X=np.clip(X,.5/n,1-.5/n); return np.log(X/(1-X))
def iT(X,logit): return 1/(1+np.exp(-X)) if logit else X
def fit_predict(kind,par,Mtr,Ytr,gtr,Yte,Pte):
    """Pte: surviving old scores of the test rows. Returns estimated hidden old scores."""
    lg=par.get("logit",False); w=wts(gtr); nh=N[HI]; m,y=T(Mtr,lg,N),T(Ytr,lg,N); yt=T(Yte,lg,N); pt=T(Pte,lg,N[A])
    if kind=="population": return np.tile(w@Mtr[:,HI],(len(Yte),1))
    if kind=="unchanged": return Yte[:,HI]
    if kind=="mean_shift": return Yte[:,HI]-w@(Ytr-Mtr)[:,HI]
    if kind=="anchored":
        d=Ytr-Mtr; mu=w@d; D=d-mu; X=D[:,A]; Spp=(X*w[:,None]).T@X; B=((D[:,HI]*w[:,None]).T@X)@np.linalg.inv(Spp+.1*np.trace(Spp)/2*np.eye(2))
        return Yte[:,HI]-mu[HI]-((Yte[:,A]-Pte)-mu[A])@B.T
    if kind=="posterior":
        d=y-m; mum,mud=w@m,w@d; a=par["shrink"]
        def cov(X): s=(X*w[:,None]).T@X; return (1-a)*s+a*np.diag(np.diag(s))+1e-6*np.eye(len(s))
        Sm,Sd=cov(m-mum),cov(d-mud)
        # observe y = m + d and m_A
        So=np.block([[Sm+Sd,Sm[:,A]],[Sm[A],Sm[np.ix_(A,A)]+par.get("eps",1e-6)*np.eye(2)]]); K=np.c_[Sm[HI],Sm[np.ix_(HI,A)]]@np.linalg.inv(So)
        return iT(mum[HI]+np.c_[yt-mum-mud,pt-mum[A]]@K.T,lg)
    res=kind.startswith("res"); F=np.c_[y,m[:,A]]; Ft=np.c_[yt,pt]
    if par.get("dP"): F=np.c_[F,(y-m)[:,A]]; Ft=np.c_[Ft,yt[:,A]-pt]
    mu=w@F; sd=np.sqrt(w@(F-mu)**2)+1e-9; F=(F-mu)/sd; Ft=(Ft-mu)/sd
    Z=(m-y)[:,HI] if res else m[:,HI]; zm=w@Z; Z=Z-zm; n=len(F); W=w*n
    al=np.broadcast_to(np.asarray(par["alpha"],float),(len(HI),))
    if kind.endswith("ridge"): G,Gt=F@F.T,Ft@F.T
    else:
        ga=par["gamma"]/F.shape[1]; q=(F**2).sum(1); G=np.exp(-ga*(q[:,None]+q-2*F@F.T)); Gt=np.exp(-ga*((Ft**2).sum(1)[:,None]+q-2*Ft@F.T))
    r=np.sqrt(W); U=r[:,None]*G*r; ev,V=np.linalg.eigh(U); VZ=V.T@(r[:,None]*Z)
    co=r[:,None]*(V@(VZ/(np.maximum(ev,0)[:,None]+al))); p=zm+Gt@co
    if res: p=p+yt[:,HI]
    return iT(p,lg)
