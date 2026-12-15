# -*- coding: utf-8 -*-
"""V1-V4: exact / high-precision verification of the algebraic identities
   behind the parity-free version of CvS25 Thm 5.6."""
import numpy as np, mpmath as mp
from fractions import Fraction as F
rng = np.random.default_rng(20260919)

# ---------- V1: shift equation, EXACT rational arithmetic, no symmetry ----------
def loewner_exact(lam, a, b):
    n = len(lam)
    Q = [[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            Q[i][j] = a[i] if i == j else (b[i]-b[j])/(lam[i]-lam[j])
    return Q

def matmul(A,B):
    n=len(A); return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

bad=0
for trial in range(300):
    n = rng.integers(3,8)
    lam = [F(int(x)) for x in rng.choice(np.arange(-20,21), size=n, replace=False)]
    a   = [F(int(x), int(rng.integers(1,7))) for x in rng.integers(-9,10,size=n)]
    b   = [F(int(x), int(rng.integers(1,7))) for x in rng.integers(-9,10,size=n)]
    Q   = loewner_exact(lam,a,b)
    D   = [[lam[i] if i==j else F(0) for j in range(n)] for i in range(n)]
    L   = matmul(D,Q); R = matmul(Q,D)
    # |beta><eta| - |eta><beta| :  entry (i,j) = b_i - b_j
    for i in range(n):
        for j in range(n):
            if L[i][j]-R[i][j] != b[i]-b[j]: bad+=1
print(f"V1  shift equation  DQ-QD = |b><1|-|1><b|   (exact rationals, 300 random NO-SYMMETRY instances): "
      f"{'OK, 0 mismatches' if bad==0 else f'FAIL {bad}'}")

# ---------- V2-V4: high precision (mpmath, 60 dps), random, no symmetry ----------
mp.mp.dps = 60
def loewner_mp(lam,a,b):
    n=len(lam)
    return mp.matrix([[a[i] if i==j else (b[i]-b[j])/(lam[i]-lam[j]) for j in range(n)] for i in range(n)])

def bottom_eig(Q):
    n=Q.rows
    E,V = mp.eigsy(Q)
    vals=[E[k] for k in range(n)]
    k=min(range(n), key=lambda k: vals[k])
    order=sorted(vals)
    xi=mp.matrix([V[i,k] for i in range(n)])
    return order[0], order[1], xi

def Ppoly(coef, lam):
    """P_coef(s) = sum_k coef_k prod_{j!=k}(lam_j - s), returned as numpy poly coeffs (desc)."""
    n=len(lam); P=np.zeros(n, dtype=complex)   # degree <= n-1
    for k in range(n):
        pj=np.poly1d([1.0])
        for j in range(n):
            if j!=k: pj = pj*np.poly1d([-1.0, float(lam[j])])   # (lam_j - s)
        P[-len(pj.coeffs):] += complex(coef[k])*pj.coeffs
    return np.poly1d(P)

worst_v2=worst_v3=worst_v4=0.0
for trial in range(120):
    n=int(rng.integers(5,10))
    lam=[mp.mpf(float(x)) for x in rng.choice(np.arange(-15,16),size=n,replace=False)]
    a=[mp.mpf(float(x)) for x in rng.normal(size=n)]
    b=[mp.mpf(float(x)) for x in rng.normal(size=n)]
    Q0=loewner_mp(lam,a,b)
    mu1,mu2,xi=bottom_eig(Q0)
    Q=Q0-mu1*mp.eye(n)                      # shift: Q>=0, ker = R xi
    eta=mp.matrix([mp.mpf(1)]*n); beta=mp.matrix(b)
    D=mp.diag(list(lam))
    c_eta=sum(eta[i]*xi[i] for i in range(n)); c_beta=sum(beta[i]*xi[i] for i in range(n))
    # V2 : Q D xi = c_beta*eta - c_eta*beta
    lhs=Q*(D*xi); rhs=c_beta*eta - c_eta*beta
    worst_v2=max(worst_v2, max(abs(lhs[i]-rhs[i]) for i in range(n)))
    # V3 : antisymmetric part of Q D'_w
    # normalised w = u*eta + v*beta with <w,xi> = 1  (required by V4; V3 holds for any w)
    v=mp.mpf(float(rng.normal())); u=(1-v*c_beta)/c_eta
    w=u*eta+v*beta; wx=sum(w[i]*xi[i] for i in range(n))
    Dxi=D*xi
    Dp=D - mp.matrix([[Dxi[i]*w[j] for j in range(n)] for i in range(n)])
    M=Q*Dp; A=(M-M.T)/2
    Ref=(1-wx)/2*(mp.matrix([[eta[i]*beta[j]-beta[i]*eta[j] for j in range(n)] for i in range(n)]))
    worst_v3=max(worst_v3, max(abs(A[i,j]-Ref[i,j]) for i in range(n) for j in range(n)))
    # V4 : det(D'_w - s) = -s [ u P_xi(s) + v P_{b xi}(s) ]   (compare at random s)
    Pxi=Ppoly([float(x) for x in xi], [float(x) for x in lam])
    Pbxi=Ppoly([float(b[i]*xi[i]) for i in range(n)], [float(x) for x in lam])
    for _ in range(4):
        s=float(rng.normal()*7)
        d=mp.det(Dp - s*mp.eye(n))
        pred=-s*(float(u)*Pxi(s)+float(v)*Pbxi(s))
        worst_v4=max(worst_v4, abs(float(d)-pred.real)/max(1.0,abs(float(d))))
print(f"V2  Q D xi = c_beta*eta - c_eta*beta                (120 inst., 60 dps): max abs err {worst_v2}")
print(f"V3  antisym(Q D'_w) = (1-<w,xi>)/2 (|eta><beta|-h.c.) (120 inst.)      : max abs err {worst_v3}")
print(f"V4  det(D'_w - s) = -s[u P_xi + v P_bxi]            (480 evaluations)  : max rel err {worst_v4:.3e}")
