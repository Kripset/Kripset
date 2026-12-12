"""Build fresh (old, new) pairs from names and lineage only. No scores are read."""
import json, pandas as pd, numpy as np
from pathlib import Path
D=Path(__file__).resolve().parents[1]/"data/olb"
o=pd.read_parquet(D/"olb.parquet").drop_duplicates("fullname"); names=set(o.fullname); low={x.lower():x for x in names}
pr=pd.read_csv(D/"olb_pairs.csv"); used=set(pr.fullname)|set(pr["Base Model"])
tags=json.load(open(D/"lineage.json"))["tags"]; rows=[]; why={}
for _,r in o.iterrows():
    n=r.fullname; t=[x[len("base_model:"):] for x in tags.get(n,[]) if x.startswith("base_model:")]
    par={x.split(":",1)[-1] for x in t}; rel={x.split(":",1)[0] for x in t if ":" in x}
    src="hub"
    if not par and isinstance(r["Base Model"],str) and "/" in r["Base Model"]: par={r["Base Model"]}; src="leaderboard"
    par={low.get(p.lower(),p) for p in par}-{n}
    if len(par)!=1: why["no or several parents"]=why.get("no or several parents",0)+1; continue
    p=par.pop()
    k="parent not on leaderboard" if p not in names else "new model used before" if n in used else "old model used before" if p in used else "ok"
    why[k]=why.get(k,0)+1
    if k=="ok": rows.append((n,p,src,",".join(sorted(rel))))
f=pd.DataFrame(rows,columns=["fullname","Base Model","source","relation"]); f.to_csv(D/"fresh_pairs.csv",index=False)
print(why); print(len(f),"pairs",f["Base Model"].nunique(),"old models; also new elsewhere:",f["Base Model"].isin(f.fullname).sum()); print(f.source.value_counts().to_dict(),f.relation.value_counts().to_dict()); print(f["Base Model"].value_counts().to_string())
