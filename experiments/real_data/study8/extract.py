import sys, os, json, glob, numpy as np, pandas as pd
S=sys.argv[1]; R=os.path.join(S,'data/olb_sub/raw')
rows=[]; nest={}
for f in glob.glob(R+'/*.json'):
    if f.endswith('probe.json'): continue
    m=os.path.basename(f)[:-5].replace('__','/',1)
    r=json.load(open(f))['results']; row={'model':m}
    for k,v in r.items():
        if not k.startswith('leaderboard_'): continue
        t=k[len('leaderboard_'):]
        for met in ('acc_norm,none','exact_match,none','acc,none','prompt_level_strict_acc,none'):
            if met in v:
                a=v[met]; se=v.get(met.replace(',none','_stderr,none'))
                row[t]=a
                if isinstance(se,(int,float)) and se>0 and 0<a<1: nest.setdefault(t,[]).append(round(a*(1-a)/se**2)+1)
                break
    rows.append(row)
d=pd.DataFrame(rows).set_index('model').sort_index()
d.to_csv(os.path.join(S,'study8/subtask_scores.csv'))
from collections import Counter
for t in d.columns: 
    c=Counter(nest.get(t,[])); print(t, d[t].notna().sum(), c.most_common(2))
