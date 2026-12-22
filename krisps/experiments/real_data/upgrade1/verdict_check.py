# Exact (closed-form) wrong-verdict probability for the three-way verdict test.
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
a=0.10; z1=norm.ppf(1-a); z2=norm.ppf(1-a/2)
def crit(r,s):
    # split s of directional budget to "degraded" side; solve (cL,cU) on a common scale k
    # constraints at G=-tau and G=+tau must both be <= a; find smallest k with cL=k+dL, cU=k+dU
    dL=norm.ppf(1-a*s)-norm.ppf(1-a/2) if 0<s<1 else 0; dU=norm.ppf(1-a*(1-s))-norm.ppf(1-a/2) if 0<s<1 else 0
    f=lambda k: max(norm.cdf(-(k+dL))+norm.sf(2*r+k+dU), norm.cdf(-2*r-(k+dL))+norm.sf(k+dU))-a
    k=brentq(f,-10,10); return k+dL,k+dU
def probs(G,s,tau,cL,cU):
    deg=norm.cdf((-tau-s*cL-G)/s); imp=norm.sf((tau+s*cU-G)/s)
    con=max(0,norm.cdf((tau-s*z1-G)/s)-norm.cdf((-tau+s*z1-G)/s))
    return deg,imp,con
tau=0.02
for r in [0.5,1,2,4]:
    s=tau/r
    for split in [0.5,0.8]:
        cL,cU=crit(r,split); worst=0
        for G in np.linspace(-6*tau,6*tau,2401):
            d,i,c=probs(G,s,tau,cL,cU)
            wrong = (i+c) if G<-tau else (d+c) if G>tau else (d+i)
            worst=max(worst,wrong)
        print(f"tau/sigma={r:3}: split={split} cL={cL:.3f} cU={cU:.3f} (interval rule uses {z2:.3f}; TOST uses {z1:.3f}) worst wrong-verdict prob={worst:.4f}")
