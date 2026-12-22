import json, urllib.request, urllib.parse, csv, gzip, sys
from concurrent.futures import ThreadPoolExecutor
base="https://storage.googleapis.com/storage/v1/b/crfm-helm-public/o"
LITE={"abstract_algebra","college_chemistry","computer_security","econometrics","us_foreign_policy"}
def ls(prefix):
    out=[];tok=None
    while True:
        q={"prefix":prefix,"delimiter":"/","maxResults":1000}
        if tok:q["pageToken"]=tok
        d=json.load(urllib.request.urlopen(base+"?"+urllib.parse.urlencode(q),timeout=60))
        out+=d.get("prefixes",[]);tok=d.get("nextPageToken")
        if not tok:return out
rels=[p.rstrip('/').split('/')[-1] for p in ls("mmlu/benchmark_output/runs/")]
runs={}
for r in rels:
    for p in ls(f"mmlu/benchmark_output/runs/{r}/"):
        name=p.rstrip('/').split('/')[-1]
        if "model=" not in name or "subject=" not in name: continue
        subj=name.split("subject=")[1].split(",")[0]; model=name.split("model=")[1].split(",")[0]
        if subj in LITE: continue
        runs[(model,subj)]=(r,p)   # later releases overwrite; order of rels arbitrary -> fix below
print(len(rels),"releases",len(runs),"runs",flush=True)
def fetch(k):
    r,p=runs[k]
    url="https://storage.googleapis.com/crfm-helm-public/"+urllib.parse.quote(p+"per_instance_stats.json")
    try:
        d=json.load(urllib.request.urlopen(url,timeout=120))
    except Exception as e:
        return k,None
    rows=[]
    for it in d:
        if it.get("perturbation"): continue
        for s in it["stats"]:
            if s["name"]["name"]=="exact_match" and not s["name"].get("perturbation"):
                if "mean" in s: rows.append((it["instance_id"],s["mean"]))
                break
    return k,(r,rows)
with gzip.open("/tmp/work/helm_mmlu_items.csv.gz","wt",newline="") as f:
    w=csv.writer(f);w.writerow(["release","subject","model","instance","correct"])
    done=0
    with ThreadPoolExecutor(32) as ex:
        for k,res in ex.map(fetch,list(runs)):
            done+=1
            if res:
                for iid,c in res[1]: w.writerow([res[0],k[1],k[0],iid,c])
            if done%500==0: print(done,flush=True)
print("done")
