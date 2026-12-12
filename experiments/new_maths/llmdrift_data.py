"""Item scorers fixed in PREREG_NEWMATHS.md. Produces paired 0/1 item scores per task x family."""
import pandas as pd, numpy as np, re, string, sys
GEN=sys.argv[1] if len(sys.argv)>1 else '/tmp/ext/LLMDrift/generation'
FAM={'gpt-4':('gpt-4-0314','gpt-4-0613'),'gpt-3.5':('gpt-3.5-turbo-0301','gpt-3.5-turbo-0613')}
def norm_ans(s):
    s=str(s).lower(); s=''.join(ch for ch in s if ch not in set(string.punctuation))
    s=re.sub(r'\b(a|an|the)\b',' ',s); return ' '.join(s.split())
def last(pat,s,flags=0):
    m=re.findall(pat,str(s),flags); return m[-1] if m else None
def sc_prime(r):
    x=last(r'\[(yes|no)\]',r.answer,re.I); return float(x is not None and x.lower()==str(r.ref_answer).strip().lower())
def sc_happy(r):
    a=last(r'boxed\{\s*(-?\d+)\s*\}',r.answer); b=last(r'boxed\{\s*(-?\d+)\s*\}',r.ref_answer); return float(a is not None and a==b)
def sc_hotpot(r): return float(norm_ans(r.answer)==norm_ans(r.ref_answer))
def sc_usmle(r):
    a=last(r'\(([A-J])\)',r.answer); b=last(r'\(?([A-J])\)?',r.ref_answer); return float(a is not None and a==b)
def sc_arc(r): return float(re.sub(r'\s','',str(r.answer))==re.sub(r'\s','',str(r.ref_answer)))
def sc_opinion(r): return float(re.search(r'\([A-Z]\)',str(r.answer)[:10]) is not None)
TASKS={'PRIME_FULL':sc_prime,'COUNTAHAPPYNUMBER':sc_happy,'HOTPOTQA':sc_hotpot,'USMLE':sc_usmle,'ARC':sc_arc,
       'OPINIONQA':sc_opinion,'LEETCODE_EASY':lambda r: float(r['Directly Usable']),'SENSITIVEQ':lambda r: float(r['Response Rate'])}
def load():
    out={}
    for t,f in TASKS.items():
        d=pd.read_csv(f'{GEN}/{t}_EVAL.csv')
        d['mshort']=d.model.str.split('/').str[-1]
        d['score']=d.apply(f,axis=1)
        d['occ']=d.groupby(['mshort','id']).cumcount()
        for fam,(o,n) in FAM.items():
            a=d[d.mshort==o].set_index(['id','occ']).score; b=d[d.mshort==n].set_index(['id','occ']).score
            j=pd.concat([a.rename('old'),b.rename('new')],axis=1).dropna()
            out[(fam,t)]=(j.old.values.astype(float),j.new.values.astype(float))
    return out
if __name__=='__main__':
    D=load()
    for k,(o,n) in D.items():
        d=n-o; print(k,len(o),'old %.3f new %.3f gap %+.3f sd(d) %.3f se %.4f'%(o.mean(),n.mean(),d.mean(),d.std(ddof=1),d.std(ddof=1)/np.sqrt(len(d))))
