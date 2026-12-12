import time, sys, json, os, urllib.request, urllib.parse, concurrent.futures as cf, pandas as pd
S=sys.argv[1]; OUT=os.path.join(S,'data/olb_sub/raw')
d=pd.read_csv(os.path.join(S,'data/olb/fresh_pairs.csv'))
models=sorted(set(d['fullname'])|set(d['Base Model']))
def get(m):
  for a in range(8):
    r=get1(m)
    if '429' not in r[1]: return r
    time.sleep(30*(a+1))
  return r
def get1(m):
    fn=os.path.join(OUT, m.replace('/','__')+'.json')
    if os.path.exists(fn): return m,'cached'
    try:
        u='https://huggingface.co/api/datasets/open-llm-leaderboard/results/tree/main/'+urllib.parse.quote(m)
        t=json.load(urllib.request.urlopen(u,timeout=60))
        fs=sorted(x['path'] for x in t if x['path'].endswith('.json') and 'results_' in x['path'])
        if not fs: return m,'nofile'
        u2='https://huggingface.co/datasets/open-llm-leaderboard/results/resolve/main/'+urllib.parse.quote(fs[-1])
        b=urllib.request.urlopen(u2,timeout=120).read()
        json.loads(b); open(fn,'wb').write(b); return m,'ok %d files'%len(fs)
    except Exception as e: return m,'err '+str(e)[:80]
with cf.ThreadPoolExecutor(3) as ex:
    res=list(ex.map(get,models))
from collections import Counter
print(len(models), Counter(r.split()[0] for _,r in res))
for m,r in res:
    if not r.startswith(('ok','cached')): print(m,r)
