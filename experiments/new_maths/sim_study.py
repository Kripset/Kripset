import numpy as np, json
from krisps.verdict import *
rng=np.random.default_rng(20261212)
alpha=0.1;K=8;N=200_000
methods={'bonferroni':lambda q,l: proc_fixed(q,l,alpha/K),
         'sidak':lambda q,l: proc_fixed(q,l,1-(1-alpha)**(1/K)),
         'cts':lambda q,l: proc_cts(q,l,alpha),
         'fvr':lambda q,l: proc_fvr(q,l,alpha),
         'holm_plain':lambda q,l: proc_holm3(q,l,alpha),
         'per_unit':lambda q,l: proc_fixed(q,l,alpha)}
rows=[]
for r in [0.3,1,2,4]:
    tau=r; cfgs={}
    cfgs['all_+tau']=np.full(K,tau)
    cfgs['all_below_-tau']=np.full(K,-tau-1e-9)
    cfgs['alternating']=np.array([tau if i%2==0 else -tau-1e-9 for i in range(K)])
    for m in range(1,8): cfgs[f'{m}_at_+tau_rest_far']=np.array([tau]*m+[-tau-8]*(K-m))
    cfgs['random_near_boundary']=None
    for name,G in cfgs.items():
        if G is None:
            Gm=tau+2*rng.standard_normal((N,K))
        else:
            Gm=np.broadcast_to(G,(N,K))
        Y=Gm+rng.standard_normal((N,K))
        q,lab=qval(Y,np.ones_like(Y),tau)
        tl=truth_label(Gm,tau)
        rec={'tau_over_sigma':r,'config':name}
        for mn,f in methods.items():
            v=f(q,lab); dec=v>0; wrong=dec&(v!=tl)
            R=dec.sum(-1); V=wrong.sum(-1)
            fwer=wrong.any(-1).mean(); fvr=(V/np.maximum(R,1)).mean()
            rec[mn]={'fwer':fwer,'fwer_se':np.sqrt(fwer*(1-fwer)/N),'fvr':fvr,'decided':dec.mean()}
        rows.append(rec)
        print(r,name,{k:(round(v['fwer'],4),round(v['fvr'],4),round(v['decided'],3)) for k,v in rec.items() if isinstance(v,dict)},flush=True)
json.dump(rows,open('sim_results.json','w'),indent=1,default=float)
# pass checks
viol={m:[] for m in methods}
for rec in rows:
    for m in methods:
        x=rec[m]
        if x['fwer']>alpha+3*x['fwer_se']: viol[m].append((rec['tau_over_sigma'],rec['config'],x['fwer']))
fvrv=[(rec['tau_over_sigma'],rec['config'],rec['fvr']['fvr']) for rec in rows if rec['fvr']['fvr']>alpha+3*np.sqrt(alpha*(1-alpha)/N)]
print("FWER violations:",{m:len(v) for m,v in viol.items()})
print("holm violations:",viol['holm_plain'])
print("cts violations:",viol['cts']); print("fvr FVR violations:",fvrv)
