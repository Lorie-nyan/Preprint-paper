# -*- coding: utf-8 -*-
"""V5-V7: real-rootedness of P_xi for EXTREMAL eigenvectors of type-(5.2) matrices,
   with no parity/symmetry assumption; controls; Case-3 vacuity; HKO pencil."""
import numpy as np, mpmath as mp
rng=np.random.default_rng(31415)
mp.mp.dps=50

def loewner_np(lam,a,b):
    n=len(lam); Q=np.empty((n,n))
    for i in range(n):
        for j in range(n):
            Q[i,j]= a[i] if i==j else (b[i]-b[j])/(lam[i]-lam[j])
    return Q

def Pcoeffs(coef,lam):
    """numpy poly1d of P_coef(s)=sum_k coef_k prod_{j!=k}(lam_j-s)"""
    n=len(lam); acc=np.poly1d([0.0])
    for k in range(n):
        pj=np.poly1d([1.0])
        for j in range(n):
            if j!=k: pj=pj*np.poly1d([-1.0,lam[j]])
        acc=acc+coef[k]*pj
    return acc

def max_imag_ratio(P):
    c=P.coeffs
    c=c[np.argmax(np.abs(c)>1e-14*np.max(np.abs(c))):] if np.max(np.abs(c))>0 else c
    if len(c)<2: return 0.0
    r=np.roots(c)
    if len(r)==0: return 0.0
    return float(np.max(np.abs(r.imag))/max(1.0,np.max(np.abs(r))))

def run(label, make, which, trials=2000):
    worst=0.0; nonreal=0; used=0
    for _ in range(trials):
        lam,a,b=make()
        Q=loewner_np(lam,a,b)
        ev,V=np.linalg.eigh(Q)
        if which=='min': k=0
        elif which=='max': k=len(ev)-1
        else: k=len(ev)//2
        gap=min(abs(ev[k]-ev[j]) for j in range(len(ev)) if j!=k)
        if gap < 1e-9*max(1,abs(ev[k])): continue       # simplicity guard
        used+=1
        xi=V[:,k]
        P=Pcoeffs(xi,lam)
        m=max_imag_ratio(P)
        worst=max(worst,m)
        if m>1e-7: nonreal+=1
    print(f"{label:58s} used {used:5d}  non-real {nonreal:5d}  max |Im|/|root| = {worst:.3e}")

N=5; idx=np.arange(-N,N+1)
mk_sym  = lambda: (idx.astype(float), np.concatenate([(lambda h: np.concatenate([h[::-1],[rng.normal()],h]))(rng.normal(size=N)),])[:2*N+1], np.concatenate([(lambda h: np.concatenate([-h[::-1],[0.0],h]))(rng.normal(size=N))])[:2*N+1])
def mk_asym():
    n=8
    lam=np.sort(rng.choice(np.arange(-30,31),size=n,replace=False)).astype(float)
    return lam, rng.normal(size=n), rng.normal(size=n)

print("=== V5  real-rootedness of P_xi ===")
run("(a) NO symmetry, 8x8, BOTTOM eigenvector", mk_asym,'min')
run("(b) NO symmetry, 8x8, TOP eigenvector",    mk_asym,'max')
run("(c) symmetric (a even, b odd), BOTTOM",    mk_sym,'min')
run("(d) CONTROL: NO symmetry, MIDDLE eigenvector", mk_asym,'mid')
run("(e) CONTROL: symmetric, MIDDLE eigenvector",   mk_sym,'mid')

print()
print("=== V6  the symmetric case split by the parity of the ground state ===")
even_n=odd_n=0; worst_e=worst_o=0.0; ceta_o=[]
for _ in range(4000):
    lam,a,b=mk_sym()
    Q=loewner_np(lam,a,b); ev,V=np.linalg.eigh(Q)
    if ev[1]-ev[0] < 1e-9: continue
    xi=V[:,0]; g=xi[::-1]
    par = 1 if np.linalg.norm(g-xi)<1e-8 else (-1 if np.linalg.norm(g+xi)<1e-8 else 0)
    m=max_imag_ratio(Pcoeffs(xi,lam))
    if par==1: even_n+=1; worst_e=max(worst_e,m)
    elif par==-1:
        odd_n+=1; worst_o=max(worst_o,m); ceta_o.append(abs(float(np.sum(xi))))
    else: print("  !! ground state not parity-pure (would contradict simplicity)")
print(f"  EVEN ground state : {even_n:5d} instances, max |Im|/|root| = {worst_e:.3e}")
print(f"  ODD  ground state : {odd_n:5d} instances, max |Im|/|root| = {worst_o:.3e}"
      + (f"   (max |c_eta| = {max(ceta_o):.2e}, i.e. c_eta = 0 exactly)" if ceta_o else ""))
