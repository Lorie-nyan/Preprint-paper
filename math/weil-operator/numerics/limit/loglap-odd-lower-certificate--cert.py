#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
loglap-odd-lower-certificate--cert.py -- arb certificate for a rigorous LOWER bound of mu_1^-(L_1), the bottom of the
odd sector of the universal logarithmic Laplacian (route-a/legacy/attempts/limit/loglap-odd-lower-certificate.md).

Object: in the sine basis v_n(s) = sin(pi n (1-s)), n >= 1, the odd block of L_1 is (`A-LOGLAP-CLOSED-FORM`, Lemma O)
    A_ij = (b_i - b_j)/(i - j) - (b_i + b_j)/(i + j)  (i != j),   A_ii = D(i) - b_i/i,
    b_n = Si(2 pi n)/(2 pi),  D(n) = log(pi n) - Ci(2 pi n).
With b_n = 1/4 - beta_n, 0 < beta_n < c/n, |beta'(t)| < c/t^2, D(n) > log(pi n), c = 1/(4 pi^2)  ((B1)(B2)):
    A = diag(D) - (1/2) H0 + E,   H0 = (1/(i+j)),   E_ij = (beta_j - beta_i)/(i - j) + (beta_i + beta_j)/(i + j).
Method (block split at N; all lemmas are proved in the note):
  (T) tail block:  lambda_min(A_22) >= Lam := log(pi(N+1)) - arctan(sqrt((N+1)/N)) - (1+sqrt2) c/N
      (weighted Schur test with weights j^(-1/2) for (1/2)H0 on indices > N; ||E_22|| <= (1+sqrt2)c/N);
  (S) Schur complement: for mu* < Lam,  mu_1(A) >= min(lambda_1(A_11 - G/(Lam - mu*)), mu*),  G = A_12 A_12^T;
  (G) A_im = -h_i^(m) + rho_im, h_i^(m) = 1/(2(m+i)), |rho_im| <= 4c/(i(m+i)), so for any t > 0
      G <= (1+t) G0' + (1+1/t) g_rho I,  g_rho = 1/(6 pi^2 N) >= sum_m ||rho^(m)||^2,
      (G0')_ij = (H_{N+j} - H_{N+i})/(4(j-i)) (harmonic numbers; exact telescoping), (G0')_ii = 1/(4(N+i+1/2)) >= (G0)_ii;
  (P) S' = A_11 - ((1+t)G0' + (1+1/t) g_rho I)/(Lam - mu*) is an N x N ball matrix; S' - sigma I > 0 is proved by the
      congruence B = V^T S' V, C = V^T V with the exact binary float matrix V of eigenvectors of mid(S') and Gershgorin
      row bounds on B - sigma C (Sylvester's law of inertia); the largest such sigma is found by bisection.
  Then mu_1^-(L_1) >= sigma (sigma < mu*; mu* = 0.8665755676 is the certified upper bound of `A-LOGLAP-ODD-UPPER-CA`,
  used here only as the Schur parameter).
Scalars: arb (python-flint 0.9.0) Si, Ci, log at ctx.prec = 128.
Rerun: python3 route-a/legacy/attempts/limit/loglap-odd-lower-certificate--cert.py   (writes loglap-odd-lower-certificate--cert.out.txt
next to itself; about six seconds).
"""
import math, os, sys, time
sys.dont_write_bytecode = True
import numpy as np
from flint import arb, arb_mat, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)

PREC = 128
ctx.prec = PREC
N = 800
PI = arb.pi()
C = 1/(4*PI**2)
MUSTAR = arb('0.8665755676')

def scalars(N):
    b = [None]; D = [None]
    for n in range(1, N + 1):
        x = 2*PI*n
        b.append(x.si()/(2*PI)); D.append((PI*n).log() - x.ci())
    return b, D

def odd_block(b, D, N):
    A = arb_mat(N, N)
    for i in range(1, N + 1):
        A[i-1, i-1] = D[i] - b[i]/i
        for j in range(i + 1, N + 1):
            v = (b[i] - b[j])/(i - j) - (b[i] + b[j])/(i + j)
            A[i-1, j-1] = v; A[j-1, i-1] = v
    return A

def G0_upper(N):
    H = [arb(0)]
    for k in range(1, 2*N + 1): H.append(H[-1] + arb(1)/k)          # harmonic numbers H_k (balls)
    G = arb_mat(N, N)
    for i in range(1, N + 1):
        G[i-1, i-1] = 1/(4*(arb(N + i) + arb(1)/2))                  # >= (1/4) sum_{k > N+i} 1/k^2
        for j in range(i + 1, N + 1):
            v = (H[N + j] - H[N + i])/(4*(j - i))                   # = sum_{m > N} 1/(4(m+i)(m+j)), exact telescoping
            G[i-1, j-1] = v; G[j-1, i-1] = v
    return G

def to_np(M):
    n = M.nrows()
    return np.array([[float(M[i, j].mid()) for j in range(n)] for i in range(n)])

def from_np(X):
    n = X.shape[0]; M = arb_mat(n, n)
    for i in range(n):
        for j in range(n): M[i, j] = arb(float(X[i, j]))            # exact binary floats
    return M

if __name__ == '__main__':
    P("# loglap-odd-lower-certificate (arb, prec=%d, N=%d)" % (PREC, N))
    t = time.time()
    b, D = scalars(N)
    P("## scalars: b_1 = %s, D(1) = %s, b_N = %s, D(N) = %s   [%.1fs]" % (b[1].str(15), D[1].str(15), b[N].str(15), D[N].str(15), time.time() - t))
    # (B1)(B2) spot checks (the proofs are in the note)
    assert all((arb(1)/4 - b[n]) > 0 and (arb(1)/4 - b[n]) < C/n and D[n] > (PI*n).log() for n in range(1, N + 1))
    t = time.time()
    A = odd_block(b, D, N)
    An = to_np(A); wA, VA = np.linalg.eigh(An)
    P("## odd block A_11: Ritz value lambda_1(A_11) = %.10f (upper bound for mu_1^- by min-max; N=1600 gives 0.8665755675)   [%.1fs]"
      % (wA[0], time.time() - t))
    # (T)
    Lam = (PI*(N + 1)).log() - (arb(N + 1)/N).sqrt().atan() - (1 + arb(2).sqrt())*C/N
    Lam_crude = (PI*(N + 1)).log() - PI/2 - (1 + arb(2).sqrt())*C/N
    P("## (T) tail block: lambda_min(A_22) >= Lam = %s   (with the unweighted bound ||H0|| <= pi it would be %s)"
      % (Lam.str(12), Lam_crude.str(12)))
    assert MUSTAR < Lam
    # (G)
    t = time.time()
    G0 = G0_upper(N)
    grho = 1/(6*PI**2*N)
    v = VA[:, 0]; G0n = to_np(G0)
    vGv = float(v @ G0n @ v)
    tpar = arb(float(np.sqrt(float(grho.mid())/vGv)))                  # any t > 0 is valid; this one is near-optimal
    P("## (G) G0' built [%.1fs]; g_rho = %s; <v,G0 v> = %.6e for the Ritz vector; t = %s" % (time.time() - t, grho.str(8), vGv, tpar.str(8)))
    # (P)
    t = time.time()
    den = Lam - MUSTAR
    Sp = arb_mat(N, N)
    k1 = (1 + tpar)/den; k2 = (1 + 1/tpar)*grho/den
    for i in range(N):
        for j in range(N):
            Sp[i, j] = A[i, j] - k1*G0[i, j] - (k2 if i == j else 0)
    Spn = to_np(Sp); wS, VS = np.linalg.eigh(Spn)
    V = from_np(VS)
    Bm = V.transpose()*Sp*V
    Cm = V.transpose()*V
    P("## (P) S' assembled; float lambda_1(S') = %.10f; congruence products done   [%.1fs]" % (wS[0], time.time() - t))
    t = time.time()
    dB = [Bm[i, i] for i in range(N)]; dC = [Cm[i, i] for i in range(N)]
    rB = []; rC = []
    for i in range(N):
        sb = arb(0); sc = arb(0)
        for j in range(N):
            if j != i: sb += abs(Bm[i, j]); sc += abs(Cm[i, j])
        rB.append(sb); rC.append(sc)
    def passes(sig):
        # B - sig C strictly diagonally dominant with positive diagonal  =>  S' - sig I > 0 (Sylvester)
        return all((dB[i] - sig*dC[i] - rB[i] - sig*rC[i]) > 0 for i in range(N))
    lo = arb(float(wS[0]) - 1e-6); hi = arb(float(wS[0]) + 1e-12)
    assert passes(lo) and not passes(hi)
    for _ in range(40):
        mid = (lo + hi)/2
        if passes(mid): lo = mid
        else: hi = mid
    sigma = lo
    worst_row = max(float((rB[i] + sigma*rC[i]).upper()) for i in range(N))
    P("## (P) Gershgorin: S' - sigma I > 0 for sigma = %s (largest off-diagonal row sum %.2e)   [%.1fs]" % (sigma.str(12), worst_row, time.time() - t))
    assert sigma < MUSTAR
    # outward rounding of the printed bound: a 10-digit decimal whose whole ball lies below sigma
    lb10 = "%.10f" % (math.floor((float(sigma.lower().mid()) - 1e-15)*10**10)/10**10)
    assert arb(lb10) < sigma
    P("## CONCLUSION: mu_1^-(L_1) >= %s (outward-rounded; sigma = %s); with `A-LOGLAP-ODD-UPPER-CA`: mu_1^- in [%s, 0.8665755676]"
      % (lb10, sigma.str(15), lb10))
    P("   (the extrapolated value 0.8664601 of `A-LOGLAP-ODD-CONSTANT-NUM` lies inside; its distance to the lower bound is %.3e)"
      % (0.8664601 - float(lb10)))
    P("# total %.1fs" % (time.time() - T0))
    open(os.path.join(HERE, 'loglap-odd-lower-certificate--cert.out.txt'), 'w').write("\n".join(OUT) + "\n")
    P("done")
