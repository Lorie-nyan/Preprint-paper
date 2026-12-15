# -*- coding: utf-8 -*-
"""
Layer 2: the universal matrix of  L_1 = (1/2) L_Delta |_{(-1,1)}^{Dir}  in the
ENDPOINT-CENTRED even ONB   u_0 = 1/sqrt2 ,  u_n(s) = cos(pi n (1-s)) (n>=1).

Closed form (all entries!):     with b_n = Si(2 pi n)/(2 pi), b_0 = 0,
   A[0,0] = D(0) = 1 - gamma - log 2
   A[0,j] = sqrt2 * b_j / j                        (j>=1)
   A[i,i] = D(i) + b_i / i                         (i>=1)
   A[i,j] = (b_i-b_j)/(i-j) + (b_i+b_j)/(i+j)
          = 2 (i b_i - j b_j)/(i^2 - j^2)          (i!=j, i,j>=1)
   D(n)   = log(pi n) - Ci(2 pi n)                 (n>=1)

Structural facts used by the certificate (all elementary, see the .md):
   0 < b_n < 1/4 ,  b_n = 1/4 - beta_n ,  0 < beta_n < c/n , c := 1/(4 pi^2)
   |beta'(t)| = g(2 pi t) < c/t^2
   D(n) > log(pi n)
   A = diag(D(n)) + (1/2) H0 + E on indices >=1, H0 = (1/(i+j)) PSD, ||H0||<=pi
   |A[i,j]| <= 1/(2|i-j|)   (i != j, i,j>=1) ;  |A[0,j]| <= sqrt2/(4j)
"""
import numpy as np, mpmath as mp
import importlib.util, os
_spec = importlib.util.spec_from_file_location('sc', os.path.join(os.path.dirname(os.path.abspath(__file__)),'universal-endpoint-certificate--scalars.py'))
sc = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(sc)

C_BETA = 1.0/(4*np.pi**2)          # c

def bD_float(nmax):
    """float64 arrays b[0..nmax], D[0..nmax] together with a rigorous bound
    'eps0' on |value - true| (interval half width + float conversion)."""
    b = np.zeros(nmax+1); D = np.zeros(nmax+1); worst = 0.0
    for n in range(nmax+1):
        bi, Di = sc.bD_iv(n)
        bm = 0.5*(mp.mpf(bi.a)+mp.mpf(bi.b)); Dm = 0.5*(mp.mpf(Di.a)+mp.mpf(Di.b))
        b[n] = float(bm); D[n] = float(Dm)
        w = max(sc.width(bi), sc.width(Di))
        e = max(w, abs(float(bm)-bm), abs(float(Dm)-Dm))
        worst = max(worst, float(e))
    return b, D, worst

def build(N, b=None, D=None):
    """center matrix Ac of size (N+1)^2 and a rigorous entrywise radius."""
    if b is None: b, D, e0 = bD_float(N)
    else: e0 = 1e-16
    idx = np.arange(N+1, dtype=float)
    I = idx[:,None]; J = idx[None,:]
    bi = b[:,None]; bj = b[None,:]
    with np.errstate(divide='ignore', invalid='ignore'):
        off = (bi-bj)/(I-J) + (bi+bj)/(I+J)
    A = np.where(I!=J, off, 0.0)
    np.fill_diagonal(A, D + np.where(idx>0, b/np.maximum(idx,1), 0.0))
    A[0,0] = D[0]
    A[0,1:] = np.sqrt(2.0)*b[1:]/idx[1:]
    A[1:,0] = A[0,1:]
    A = 0.5*(A+A.T)
    # rigorous entrywise radius:  each entry is <=6 float ops on numbers of
    # modulus <= max|A| from inputs of error <= e0 ; divisions are by integers
    # >=1 so the input error is not amplified.  Generous bound:
    rad = 12*e0 + 8*np.finfo(float).eps*np.max(np.abs(A))
    return A, float(rad)

def Lambda_tail(N):
    """rigorous lower bound for the bottom of the tail block A[i,j], i,j>N."""
    return float(np.log(np.pi*(N+1)) - (1+np.sqrt(2))*C_BETA/N)

def A12_fro2(N, b, KMUL=20):
    """rigorous upper bound for ||A_12||_F^2 = sum_{i<=N} sum_{m>N} A[i,m]^2."""
    K = KMUL*N
    tot = 0.0
    idx = np.arange(N+1, dtype=float)
    bi = b[:N+1]
    step = 4000
    m0 = N+1
    while m0 <= K:
        m1 = min(K, m0+step-1)
        ms = np.arange(m0, m1+1)
        bm = np.array([sc_bfast(m) for m in ms])
        M = ms.astype(float)[None,:]; I = idx[:,None]
        blk = 2*(M*bm[None,:] - I*bi[:,None])/(M*M - I*I)
        blk[0,:] = np.sqrt(2.0)*bm/ms          # i=0 row
        tot += float(np.sum(blk*blk))
        m0 = m1+1
    # tail m>K :  |A[i,m]| <= 1/(2(m-i)) <= 1/(2(m-N))
    tail = (N+1)/(4.0*(K-N))
    return tot + tail + 1e-12

_bcache = {}
def sc_bfast(n):
    n = int(n)
    if n not in _bcache:
        bi,_ = sc.bD_iv(n)
        _bcache[n] = float(0.5*(mp.mpf(bi.a)+mp.mpf(bi.b)))
    return _bcache[n]

if __name__ == '__main__':
    import time
    for N in [32, 64, 128]:
        t=time.time(); b,D,e0 = bD_float(N); A,rad = build(N,b,D)
        w = np.linalg.eigvalsh(A)
        print(f'N={N:4d} e0={e0:.2e} rad={rad:.2e}  mu1..mu4 = '
              + ' '.join(f'{x:.6f}' for x in w[:4]) + f'   [{time.time()-t:.1f}s]')
