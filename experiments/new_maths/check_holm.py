import numpy as np
from krisps.verdict import *
rng=np.random.default_rng(7)
alpha=0.1;N=2_000_000
res=[]
for K in [2,3,8]:
  for r in [0.3,1,2,4]:
    for cfg in ['allC_boundary','allD_boundary','mixed']:
      s=1.0;tau=r
      if cfg=='allC_boundary': G=np.full(K,tau)
      elif cfg=='allD_boundary': G=np.full(K,-tau-1e-9)
      else: G=np.array([tau if i%2==0 else -tau-1e-9 for i in range(K)])
      Y=G+rng.standard_normal((N,K))
      q,lab=qval(Y,np.full_like(Y,s),tau)
      tl=truth_label(G,tau)
      out={}
      for name,f in [('bonf',lambda: proc_fixed(q,lab,alpha/K)),('sidak',lambda: proc_fixed(q,lab,1-(1-alpha)**(1/K))),('holm3',lambda: proc_holm3(q,lab,alpha)),('cts',lambda: proc_cts(q,lab,alpha))]:
        v=f(); wrong=((v>0)&(v!=tl)).any(-1).mean(); out[name]=wrong
      res.append((K,r,cfg,out)); print(K,r,cfg,{k:round(v,4) for k,v in out.items()},flush=True)
