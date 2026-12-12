"""Find model lineage (base_model tags) on the Hugging Face Hub for leaderboard models. Metadata only, no scores."""
import json, time, sys, urllib.request, urllib.parse, urllib.error, pandas as pd, re
o=pd.read_parquet('data/olb/olb.parquet').drop_duplicates('fullname'); n=set(o.fullname)
out='data/olb/lineage.json'
try: L=json.load(open(out))
except Exception: L={'done':[], 'tags':{}}
au=sorted({x.split('/')[0] for x in n}); print(len(au),'authors',flush=True)
for i,a in enumerate(au):
    if a in L['done']: continue
    u='https://huggingface.co/api/models?limit=1000&full=true&author='+urllib.parse.quote(a)
    while u:
        for k in range(8):
            try: r=urllib.request.urlopen(u,timeout=90); break
            except urllib.error.HTTPError as e:
                if e.code!=429: r=None; break
                time.sleep(60)
            except Exception: time.sleep(10); r=None
        if r is None: break
        for m in json.load(r):
            if m['id'] in n: L['tags'][m['id']]=[t for t in m.get('tags',[]) if t.startswith('base_model:')]
        g=re.search(r'<([^>]+)>; rel="next"',r.headers.get('link') or ''); u=g.group(1) if g else None; time.sleep(.65)
    L['done'].append(a)
    if i%50==0: json.dump(L,open(out,'w')); print(i,len(L['tags']),flush=True)
json.dump(L,open(out,'w')); print('end',len(L['tags']),sum(bool(v) for v in L['tags'].values()))
