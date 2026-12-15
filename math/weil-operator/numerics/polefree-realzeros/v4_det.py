# -*- coding: utf-8 -*-
"""V4 (corrected): the determinant identity requires the normalisation <w,xi>=1."""
import numpy as np, mpmath as mp
rng=np.random.default_rng(7)
mp.mp.dps=60

def loewner(lam,a,b):
    n=len(lam)
    return mp.matrix([[a[i] if i==j else (b[i]-b[j])/(lam[i]-lam[j]) for j in range(n)] for i in range(n)])

def Pval(coef,lam,s):
    n=len(lam); tot=mp.mpf(0)
    for k in range(n):
        pr=mp.mpf(1)
        for j in range(n):
            if j!=k: pr*= (lam[j]-s)
        tot += coef[k]*pr
    return tot

worst_norm=worst_unnorm=mp.mpf(0)
for trial in range(80):
    n=int(rng.integers(5,10))
    lam=[mp.mpf(float(x)) for x in rng.choice(np.arange(-15,16),size=n,replace=False)]
    a=[mp.mpf(float(x)) for x in rng.normal(size=n)]
    b=[mp.mpf(float(x)) for x in rng.normal(size=n)]
    Q0=loewner(lam,a,b); E,V=mp.eigsy(Q0)
    k=min(range(n),key=lambda k:E[k]); mu1=E[k]
    xi=mp.matrix([V[i,k] for i in range(n)])
    eta=mp.matrix([mp.mpf(1)]*n); beta=mp.matrix(b); D=mp.diag(list(lam))
    c_eta=sum(eta[i]*xi[i] for i in range(n)); c_beta=sum(beta[i]*xi[i] for i in range(n))
    # normalised w = u*eta + v*beta  with  u*c_eta + v*c_beta = 1
    v=mp.mpf(float(rng.normal()))
    u=(1-v*c_beta)/c_eta
    w=u*eta+v*beta
    Dxi=D*xi
    Dp=D-mp.matrix([[Dxi[i]*w[j] for j in range(n)] for i in range(n)])
    for _ in range(5):
        s=mp.mpf(float(rng.normal()*7))
        det=mp.det(Dp-s*mp.eye(n))
        pred=-s*(u*Pval(list(xi),lam,s)+v*Pval([b[i]*xi[i] for i in range(n)],lam,s))
        worst_norm=max(worst_norm, abs(det-pred)/max(mp.mpf(1),abs(det)))
        # unnormalised general form (no <w,xi>=1 needed)
        pr=mp.mpf(1)
        for j in range(n): pr*=(lam[j]-s)
        pred2=pr-Pval([w[i]*lam[i]*xi[i] for i in range(n)],lam,s)
        worst_unnorm=max(worst_unnorm, abs(det-pred2)/max(mp.mpf(1),abs(det)))
print("V4a  general rank-one determinant   det(D'_w-s) = prod(lam-s) - P_{w.lam.xi}(s)      : max rel err", mp.nstr(worst_unnorm,5))
print("V4b  normalised form  <w,xi>=1  =>  det(D'_w-s) = -s[u P_xi(s) + v P_{b xi}(s)]      : max rel err", mp.nstr(worst_norm,5))
