import json, itertools
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import brentq
from scipy.stats import norm as N
H=Path(__file__).resolve().parent; D=H.parent/"data/epoch/bd"
B=["gpqa_diamond","frontiermath","math_level_5","otis_mock_aime_2024_2025","simpleqa_verified","swe_bench_verified","chess_puzzles","mystery_game_puzzles"]; tau=.02
L=[]
for b in B:
    d=pd.read_csv(D/f"{b}.csv"); d["b"]=b; L.append(d[["Model version","mean_score","stderr","Release date","Organization","b"]])
d=pd.concat(L).dropna(); d=d[d.stderr>0].drop_duplicates(["Model version","b"])
m=pd.read_csv(D/"model_metadata.csv").dropna(subset=["model_version","model_group"]).drop_duplicates("model_version").set_index("model_version").model_group
d["grp"]=d["Model version"].map(m).fillna(d["Model version"])
n=d.groupby(["grp","Model version"]).b.nunique().reset_index().sort_values(["grp","b","Model version"],ascending=[True,False,True]).drop_duplicates("grp")
d=d[d["Model version"].isin(n["Model version"])]; pop=d.groupby("b").size()
P=[]
for o,x in d.groupby("Organization"):
    gs=x.groupby("grp")["Release date"].min().reset_index().sort_values(["Release date","grp"]).grp.tolist()
    for a,c in zip(gs,gs[1:]):
        u,v=[x[x.grp==k].set_index("b") for k in (a,c)]; s=sorted(set(u.index)&set(v.index))
        if len(s)>=3: P.append(dict(org=o,old=a,new=c,g={k:float(v.mean_score[k]-u.mean_score[k]) for k in s},s={k:float(np.hypot(v.stderr[k],u.stderr[k])) for k in s}))
def crit(r,a): return brentq(lambda c:N.sf(c)+N.sf(2*r+c)-a,-1e-9,12)
def pdec(G,s,a):
    r=tau/s;c=crit(r,a);z=N.isf(a); C=max(0,N.cdf((tau-G)/s-z)-N.cdf((-tau-G)/s+z)) if r>z else 0
    return N.cdf((-tau-G)/s-c)+N.sf((tau-G)/s+c)+C
def ver(G,s,a):
    r=tau/s;c=crit(r,a); return abs(G)>tau+c*s or abs(G)<tau-N.isf(a)*s
R=[]
for p in P:
    k=list(p["g"]);a=.10/len(k);T=[q for q in P if q["org"]!=p["org"]]
    val={b:np.mean([pdec(q["g"][b],q["s"][b],a) for q in T if b in q["g"]] or [0]) for b in k}
    wid={b:np.median([q["s"][b] for q in T if b in q["g"]] or [9]) for b in k}
    dv={b:bool(ver(p["g"][b],p["s"][b],a)) for b in k}; av=np.mean(list(dv.values()))
    o={"value":sorted(k,key=lambda b:(-val[b],b)),"width":sorted(k,key=lambda b:(wid[b],b)),"popular":sorted(k,key=lambda b:(-pop[b],b))}
    r=dict(org=p["org"],m=len(k),random_first=av,random_auc=av*(len(k)+1)/2/len(k),first=o["value"][0],first_w=o["width"][0],first_p=o["popular"][0])
    for n_,x in o.items(): r[n_+"_first"]=float(dv[x[0]]); r[n_+"_auc"]=float(np.cumsum([dv[b] for b in x]).mean()/len(k))
    R.append(r)
R=pd.DataFrame(R); R.to_csv(H/"study10_pairs.csv",index=False); O=R.drop(columns=["first","first_w","first_p"]).groupby("org").mean()
def flip(x):
    x=x[np.abs(x)>1e-12]; n=len(x)
    if n==0: return 1.
    if n<=18: S=np.array(list(itertools.product([1,-1],repeat=n)))
    else: S=np.vstack([np.ones(n),np.random.default_rng(10).choice([1,-1],(200000,n))])
    return float(((S@x)>=x.sum()-1e-12).mean())
out=dict(pairs=len(R),orgs=len(O),pair_means=R.filter(regex="_first$|_auc$").drop(columns=["first"],errors="ignore").mean().to_dict(),org_means=O.filter(regex="_first$|_auc$").mean().to_dict(),
 p_first={c:flip((O.value_first-O[c+"_first"]).to_numpy()) for c in ("random","popular","width")},p_auc={c:flip((O.value_auc-O[c+"_auc"]).to_numpy()) for c in ("random","popular","width")},
 first_choice=R["first"].value_counts().to_dict(),first_popular=R.first_p.value_counts().to_dict(),pairs_per_org=R.org.value_counts().to_dict())
out["pass"]=bool(out["orgs"]>=8 and out["p_first"]["random"]<.025 and out["p_first"]["popular"]<.025)
json.dump(out,open(H/"study10_results.json","w"),indent=1);print(json.dumps(out,indent=1))
