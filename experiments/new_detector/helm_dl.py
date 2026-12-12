import json,re,os,sys,urllib.request,concurrent.futures as cf
API="https://storage.googleapis.com/storage/v1/b/crfm-helm-public/o"
RAW="https://storage.googleapis.com/crfm-helm-public/"
def lst(prefix):
    out=[];tok=None
    while True:
        u=f"{API}?prefix={prefix}&delimiter=/&maxResults=1000"+(f"&pageToken={tok}" if tok else "")
        d=json.load(urllib.request.urlopen(u,timeout=60)); out+=d.get('prefixes',[]); tok=d.get('nextPageToken')
        if not tok: return out
rel=[p for p in lst("lite/benchmark_output/runs/")]
KEEP=re.compile(r'^(mmlu:|med_qa:|commonsense:|legalbench:|gsm:|math:)')
jobs=[]
for r in rel:
    for p in lst(r):
        name=p.rstrip('/').split('/')[-1]
        if KEEP.match(name): jobs.append((r.rstrip('/').split('/')[-1],name,p))
print(len(jobs),flush=True)
def get(j):
    v,name,p=j; fn=f"/tmp/helm/{v}__{name.replace('/','_')}.json"
    if os.path.exists(fn): return 0
    try:
        data=urllib.request.urlopen(RAW+urllib.parse.quote(p+"per_instance_stats.json"),timeout=120).read()
        open(fn,'wb').write(data); return 1
    except Exception as e: return str(e)[:80]
import urllib.parse
with cf.ThreadPoolExecutor(16) as ex:
    res=list(ex.map(get,jobs))
print(sum(1 for r in res if r==1),[r for r in res if isinstance(r,str)][:5])
