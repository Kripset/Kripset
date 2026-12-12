import json,os,re,glob,pandas as pd
MET={'gsm':'final_number_exact_match','math':'math_equiv_chain_of_thought'}
rows=[]
for fn in glob.glob('/tmp/helm/*.json'):
    v,name=os.path.basename(fn)[:-5].split('__',1)
    model=re.search(r'model=([^,]+)',name).group(1)
    scen=re.sub(r',?model=[^,]+','',name)
    fam=scen.split(':')[0]; met=MET.get(fam,'exact_match')
    try: d=json.load(open(fn))
    except Exception: continue
    for x in d:
        if x.get('train_trial_index',0)!=0: continue
        st={}
        for s in x['stats']:
            n=s['name']
            if n.get('perturbation'): continue
            if 'mean' in s: st[(n['name'],n.get('split'))]=s['mean']
        val=None
        for (k,sp),m in st.items():
            if k==met and sp=='test': val=m
        if val is None: continue
        ntok=next((m for (k,sp),m in st.items() if k=='num_output_tokens' and sp=='test'),None)
        rows.append((v,scen,model,x['instance_id'],val,ntok))
df=pd.DataFrame(rows,columns=['release','scenario','model','instance','correct','ntok'])
df.to_parquet('/tmp/work/helm_items.parquet') if False else df.to_csv('/tmp/work/helm_items.csv.gz',index=False)
print(df.shape, df.model.nunique(), df.scenario.nunique()); print(df.groupby('model').release.first().to_string())
