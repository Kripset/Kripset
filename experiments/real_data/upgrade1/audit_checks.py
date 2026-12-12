# Pratt / Yu-Hoff closed-form endpoint equations (paper, after Lemma 2.2)
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
a=0.10
from scipy.special import expit
def g(w): return norm.ppf(a*w)-norm.ppf(a*(1-w))
def ginv(v):
    G=lambda u: g(expit(u))-v
    if G(-690)>=0: return expit(-690)
    if G(36)<=0: return expit(36)
    return expit(brentq(G,-690,36))
def fab(y,s,mu,t2):
    w=lambda th: ginv(2*s*(th-mu)/t2)
    U=brentq(lambda th: th-(y+s*norm.ppf(1-a*w(th))), y-80*s, y+80*s)
    L=brentq(lambda th: th-(y+s*norm.ppf(a*(1-w(th)))), y-80*s, y+80*s)
    return L,U
s=1.0; mu=0.0
print("check A: FAB width vs |y-mu| (sigma=1); z-interval width = %.3f"%(2*norm.ppf(1-a/2)))
for t in [0.5,1,2]:
    print(" tau=",t, [round(U-L,2) for L,U in (fab(y,s,mu,t*t) for y in [0,1,2,4,8,16])], "  for y = 0,1,2,4,8,16")
rng=np.random.default_rng(7); n=2000
print("check B: MC coverage per fixed theta (tau=1)")
for th in [0,1,3,6,12]:
    ys=th+rng.standard_normal(n); c=np.mean([L<th<U for L,U in (fab(y,s,mu,1.0) for y in ys)])
    print(f" theta={th:>2}: {c:.4f}  (target 0.9000, MC se {np.sqrt(.09/n):.4f})")
