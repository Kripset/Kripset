import numpy as np
from scipy.stats import norm
from krisps.verdict import c_of
def probs(G,t,a):
    c=c_of(np.array(t),a).item(); z=norm.isf(a)
    pD=norm.cdf(-t-c-G); pI=norm.sf(t+c-G)
    lo,hi=-t+z,t-z
    pC=np.clip(norm.cdf(hi-G)-norm.cdf(lo-G),0,None) if hi>lo else 0*G
    wrong=np.where(G<-t,pI+pC,np.where(G>t,pD+pC,pD+pI))
    return wrong,pD+pI+pC
worst=-9;arg=None; worst_raw=-9
ts=np.concatenate([np.linspace(0.005,6,240),[8,10,15,20,40]])
for t in ts:
  G=np.concatenate([np.linspace(-t-9,t+9,6001),np.linspace(-t-0.05,-t+0.05,201),np.linspace(t-0.05,t+0.05,201),[-t,t,-t-1e-9,t+1e-9]])
  for ell in [1e-5,1e-4,5e-4,0.00125,0.0025,0.005,0.01,0.02]:
    eL,dL=probs(G,t,ell)
    for a in np.unique(np.concatenate([[ell],ell*np.array([1.01,1.1,1.5,2,4]),np.linspace(0.005,0.25,25)])):
      if a<ell or a>0.25: continue
      eA,_=probs(G,t,a)
      d=(eA-eL)-a*(1-dL)
      i=np.argmax(d)
      worst_raw=max(worst_raw,d[i])
      rel=d[i]/(a*ell)
      if rel>worst: worst=rel;arg=(t,ell,a,G[i],d[i])
print("max raw excess:",worst_raw)
print("max excess/(a*ell):",worst,arg)
