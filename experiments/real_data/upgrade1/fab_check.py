import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
a=0.10
def g(w): return norm.ppf(a*w)-norm.ppf(a*(1-w))
def ginv(v):
    lo,hi=1e-15,1-1e-15
    if v<=g(lo): return lo
    if v>=g(hi): return hi
    return brentq(lambda w:g(w)-v,lo,hi)
def fab(y,s,mu,t2):
    w=lambda th: ginv(2*s*(th-mu)/t2)
    U=brentq(lambda th: th-(y+s*norm.ppf(1-a*w(th))), y-20*s, y+20*s)
    L=brentq(lambda th: th-(y+s*norm.ppf(a*(1-w(th)))), y-20*s, y+20*s)
    return L,U
rng=np.random.default_rng(1); s=0.03; mu=0.0; t2=0.02**2
print("theta  coverage  meanwidth  (z-interval width %.4f)"%(2*norm.ppf(0.95)*s))
for th in [0,0.02,0.05,0.10,0.30]:
    ys=th+s*rng.standard_normal(4000); c=0; wd=0
    for y in ys:
        L,U=fab(y,s,mu,t2); c+=L<th<U; wd+=U-L
    print(f"{th:5.2f}  {c/len(ys):.3f}     {wd/len(ys):.4f}")
