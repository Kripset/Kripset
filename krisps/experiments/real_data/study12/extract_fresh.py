"""Pull the 37 scores for fresh models. Drops runs made with an item limit. Prints counts only, no scores."""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
import json
f=pd.read_csv(S/"data/olb/fresh_pairs.csv"); rows=[]; miss=0; lim=[]
for m in sorted(set(f.fullname)|set(f["Base Model"])):
    p=S/"data/olb_sub/raw"/(m.replace("/","__")+".json")
    if not p.exists(): miss+=1; continue
    j=json.load(open(p)); r=j["results"]
    if j.get("config",{}).get("limit") not in (None,0): lim.append(m); continue
    row={"model":m}
    for k,v in r.items():
        if not k.startswith("leaderboard_"): continue
        for met in ("acc_norm,none","exact_match,none","acc,none","prompt_level_strict_acc,none"):
            if met in v: row[k[12:]]=v[met]; break
    rows.append(row)
d=pd.DataFrame(rows).set_index("model"); d.to_csv(S/"data/olb_sub/fresh_subtask_scores.csv")
a=load(f,d); print("models",len(d),"missing files",miss,"limited",lim,"usable pairs",len(a[2]),"old models",len(set(a[2])))
