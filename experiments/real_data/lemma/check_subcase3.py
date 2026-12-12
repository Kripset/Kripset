"""Numerical check of the completed proof of Lemma N3, case C(iii): |G|<=t, t>z_l, l<=a<=1/4. Deterministic grid, closed forms."""
import numpy as np
from scipy.stats import norm as N
from scipy.optimize import brentq
def c(t,x): return brentq(lambda s:N.sf(s)+N.sf(2*t+s)-x,-1e-9,12,xtol=1e-14)
w=dict(lemma=-9.,pair_u=-9.,pair_v=-9.,key_u=-9.,key_v=-9.); n=0
for l in (1e-5,1e-4,1e-3,1.25e-3,5e-3,.02,.05,.1,.2,.25):
    z=N.isf(l)
    for t in z+np.r_[1e-9,1e-4,.01,.05,.1,.3,.6,1,2,4,8,16]:
        cl=c(t,l); G=np.linspace(0,t,1501); u,v=t-G,t+G
        for a in np.unique(np.r_[l,np.geomspace(l,.25,15)]):
            a=min(max(a,l),.25); ca=c(t,a)
            Du=N.sf(ca+u)-N.sf(cl+u); Dv=N.sf(ca+v)-N.sf(cl+v)
            Pu=N.sf(u-z)-N.sf(u+cl); Pv=N.sf(v-z)-N.sf(v+cl)
            w['lemma']=max(w['lemma'],(Du+Dv-a*(Pu+Pv)-a*l).max())
            w['pair_u']=max(w['pair_u'],(Du-a*Pu-a*l).max()); w['pair_v']=max(w['pair_v'],(Dv-a*Pv).max())
            w['key_u']=max(w['key_u'],(2*N.sf(u)-N.sf(u-z)-l).max()); w['key_v']=max(w['key_v'],(2*N.sf(v)-N.sf(v-z)).max()); n+=len(G)
print(n,'points; max(left-right), all must be <= ~1e-15:',w)
