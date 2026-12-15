# -*- coding: utf-8 -*-
"""V8: in the ODD branch (c_eta=0) the zeros of P_xi are NOT the spectrum of any D'_w:
   one eigenvalue escapes to infinity as u -> oo, and the rest converge to the roots of P_xi."""
import numpy as np
rng=np.random.default_rng(161803)
N=5; idx=np.arange(-N,N+1).astype(float)
def mks():
    h=rng.normal(size=N); a=np.concatenate([h[::-1],[rng.normal()],h])
    g=rng.normal(size=N); b=np.concatenate([-g[::-1],[0.0],g])
    return idx,a,b
def loew(lam,a,b):
    n=len(lam); Q=np.empty((n,n))
    for i in range(n):
        for j in range(n): Q[i,j]=a[i] if i==j else (b[i]-b[j])/(lam[i]-lam[j])
    return Q
def Pc(coef,lam):
    n=len(lam); acc=np.zeros(n)
    for k in range(n):
        pj=np.array([1.0])
        for j in range(n):
            if j!=k: pj=np.polymul(pj,[-1.0,lam[j]])
        acc[n-len(pj):]+=coef[k]*pj
    return acc
found=0
while found<3:
    lam,a,b=mks(); Q=loew(lam,a,b); ev,V=np.linalg.eigh(Q)
    if ev[1]-ev[0]<1e-6: continue
    xi=V[:,0]
    if np.linalg.norm(xi[::-1]+xi)>1e-8: continue        # keep ODD ground states only
    found+=1
    n=len(lam); ce=xi.sum(); cb=b@xi
    Pa=np.trim_zeros(Pc(xi,lam),'f'); Pb=np.trim_zeros(Pc(b*xi,lam),'f')
    tgt=np.sort(np.roots(Pa))
    print(f"\ninstance {found}: c_eta={ce:+.2e}  c_beta={cb:+.3f}   deg P_xi={len(Pa)-1}, deg P_bxi={len(Pb)-1}  (n={n})")
    print(f"   roots of P_xi (the zeros of hat-xi): {np.array2string(tgt.real,precision=4)}")
    D=np.diag(lam); Dxi=D@xi; eta=np.ones(n)
    for u in (0.0,1e1,1e3,1e5):
        w=u*eta+(1.0/cb)*b
        Dp=D-np.outer(Dxi,w)
        sp=np.sort(np.linalg.eigvals(Dp).real)
        print(f"   u={u:>9.0e}: Sp(D'_w) = {np.array2string(sp,precision=4,max_line_width=200)}")
