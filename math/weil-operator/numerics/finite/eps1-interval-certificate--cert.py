#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eps1-interval-certificate--cert.py -- arb certificate for `UNVER-EPS1-INTERVAL-UB`
(route-a/legacy/attempts/finite/eps1-interval-certificate.md).

Claim certified (1.814906 < lambda^2 <= 2, where no atom is active):
  (a) for every N >= 2:  eps1^(N) <= eps1^(2) < E(lambda) <= eps2^(inf) <= eps2^(N);
  (b) for N = 1:         eps1^(1) < eps2^(1) = <h_1, QW_lambda h_1>.
Here eps1^(N) (eps2^(N)) is the bottom of the even (odd) block of QW_lambda on E_N, E is the N-independent
lower bound of Theorem I (`A-ODD-GROUND-LB`, E strictly decreasing in a = log lambda).

Method (a = log lambda, lambda^2 in [x, y] <-> a in [a-, a+]):
  * E side: E(lambda) >= E(y) >= E_low(y) on [x, y]; E_low is the rigorous lower bound of
    route-a/legacy/attempts/finite/analytic-window-interval--rigorous.py (loaded by path; fine grid h = 2^-14).
  * eps1 side: for a fixed unit vector c in the even block, v = sum c_n g_n = a^(-1/2) U(x/a) with U fixed, and
      R_c(a) = D_a(U) + B_a(U) + Theta_arch(0) + (1/2)<P, v>^2,
    D_a(U) = (1/2) iint (U(s)-U(t))^2 G(a|s-t|)/|s-t| ds dt   (G(u) = u w(u) increasing on (0, log 2]: Lemma G),
    B_a(U) = int U(s)^2 [W(a(1-s)) + W(a(1+s))] ds          (W decreasing),
    so for a in [a-, a+] (a+ <= log(2)/2):
      R_c(a) <= R_c(a+) + [B_a - B_{a+}] + [P-term(a) - P-term(a+)]
             <= R_c(a+) + 2 G(2 a+) log(a+/a-) + (sup_{[a-,a+]} P-term - P-term(a+)),
    because W(x) - W(y) = int_x^y G(u)/u du <= G(y) log(y/x).  R_c(a+) is computed with the rigorous sector
    engine route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py (closed forms of `A-SECTOR-STRUCTURE`) at the
    dyadic point y; the P-term over [x, y] is a ball evaluation of elementary functions.
  * eps2^(1) side (odd, U = sin(pi s)): the same two monotonicities give
      eps2^(1)(a) >= R^o(a-) - 2 G(2 a+) log(a+/a-) - (sup_{[a-,a+]} N-term - N-term(a-)),  N-term = (1/2)<N,h_1>^2.
All partition points are exact dyadic rationals; every comparison is an arb comparison of whole balls.
Engine: python-flint 0.9.0 (arb), ctx.prec = 128.
Rerun: python3 route-a/legacy/attempts/finite/eps1-interval-certificate--cert.py   (writes eps1-interval-certificate--cert.out.txt
next to itself; about one minute).
"""
import importlib.util, os, sys, time
sys.dont_write_bytecode = True
import numpy as np
from flint import arb, acb, arb_mat, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

T0 = time.time()
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)

AW = load('awi_rigorous', 'analytic-window-interval--rigorous.py')     # E_low machinery (sets ctx.prec = 128)
ENG = load('rt_engine', 'refined-tails--engine-c-arb.py')             # rigorous sector engine
PREC = 128
ctx.prec = PREC

def dy(k, e): return arb(k)/arb(2)**e                                  # exact dyadic k/2^e
def G(u): return u*(u/2).exp()/(2*u.sinh())                           # G(u) = u w(u)

# ------------------------------------------------------------------ Lemma G, checked numerically as well
# (log G)'(u) = 2 phi(2u) - 1/2, phi(x) = 1/x - 1/(e^x - 1) decreasing; phi(2 log 2) = 1/(2 log 2) - 1/3 > 1/4.
L2 = arb(2).log()
phi_end = 1/(2*L2) - arb(1)/3
P("# eps1-interval-certificate (arb, prec=%d)" % PREC)
P("## Lemma G: phi(2 log 2) = %s > 1/4 : %s   (G increasing on (0, log 2]; G(log 2) = %s)"
  % (phi_end.str(12), phi_end > arb(1)/4, G(L2).str(12)))
assert phi_end > arb(1)/4

# ------------------------------------------------------------------ engines
def engine(lam2_ball, N):
    ctx.prec = PREC
    return ENG.RigEngine(float(lam2_ball.mid()), N, N + 1, prec=PREC, lam2_exact=lam2_ball)

def block(e, parity):
    A, idx = e.A_block(parity, target='M', theta=0)                  # QW_lambda restricted to the sector of E_N
    return A, idx

def mid_eigvec(A):
    n = A.nrows()
    Am = np.array([[float(A[i, j].mid()) for j in range(n)] for i in range(n)])
    w, V = np.linalg.eigh(Am)
    return [arb(float(x)) for x in V[:, 0]]                          # exact binary floats

def rayleigh(A, c):
    n = len(c)
    num = sum((c[i]*A[i, j]*c[j] for i in range(n) for j in range(n)), arb(0))
    den = sum((ci*ci for ci in c), arb(0))
    return num/den

def pole_term(e, parity, idx, c):
    v = sum((c[i]*e.vcoef(parity, p) for i, p in enumerate(idx)), arb(0))
    den = sum((ci*ci for ci in c), arb(0))
    return v*v/(2*den)

def eps1_sup(x, y, N):
    """rigorous upper bound for sup_{lambda^2 in [x, y]} eps1^(N)(lambda); x < y dyadic, y <= 2."""
    ey = engine(y, N); A, idx = block(ey, 'even'); c = mid_eigvec(A)
    R = rayleigh(A, c)
    ap, am = y.log()/2, x.log()/2
    bvar = 2*G(2*ap)*(ap/am).log()
    eb = engine(x.union(y), N)
    pvar = pole_term(eb, 'even', idx, c).upper() - pole_term(ey, 'even', idx, c).lower()
    if pvar < 0: pvar = arb(0)
    return (R.upper() + bvar.upper() + pvar), R

def eps2_1_inf(x, y):
    """rigorous lower bound for inf_{lambda^2 in [x, y]} eps2^(1)(lambda) = <h_1, QW h_1>."""
    ex = engine(x, 1); A, idx = block(ex, 'odd')                     # 1x1: Q^odd_11 - (1/2)<f_1,N>^2
    R = A[0, 0]
    ap, am = y.log()/2, x.log()/2
    bvar = 2*G(2*ap)*(ap/am).log()
    eb = engine(x.union(y), 1)
    nx = ex.vcoef('odd', 1); nb = eb.vcoef('odd', 1)
    nvar = (nb*nb/2).upper() - (nx*nx/2).lower()
    if nvar < 0: nvar = arb(0)
    return (R.lower() - bvar.upper() - nvar), R

if __name__ == '__main__':
    # ------------------------------------------------------------------ sanity: the engine reproduces Table 7.2
    for lam2, ref in (('2', '0.00306023851'),):
        e = engine(arb(lam2), 2); A, idx = block(e, 'even'); c = mid_eigvec(A)
        P("## sanity: eps1^(2)(lambda^2=%s) <= %s   (n-uniform-window.md §7.2 engine 2: %s)" % (lam2, rayleigh(A, c).str(12), ref))
    # ------------------------------------------------------------------ E_low data
    t = time.time()
    okc, nbc = AW.verify_concave(arb('0.3'), AW.T_MAX)
    assert okc
    T_C = arb('0.3')
    c_end = dy(int(4.874420382863 * 2**40), 40)
    gridF, _, nIF = AW.build_grid(14, c_end)
    ctx.prec = PREC
    P("## E_low machinery: Theta''<0 on [0.3, 200] (%d balls); fine grid h=2^-14, %d intervals, %d integrals, %.1fs"
      % (nbc, len(gridF), nIF, time.time() - t))
    def E_low(y):
        El, _ = AW.E_low(y.log()/2, gridF, T_C); ctx.prec = PREC; return El
    # ------------------------------------------------------------------ (a): N >= 2
    EXP = 20
    x0 = dy(int(1.814906*2**EXP), EXP)                                  # dyadic <= 1.814906
    assert x0 <= arb('1.814906')
    two = arb(2)
    stepE = dy(1, 7)
    Epts = [x0]
    k = 1
    while True:
        nx = dy(int(float(x0.mid())*2**7) + k, 7)
        if nx >= two: Epts.append(two); break
        Epts.append(nx); k += 1
    P("## (a) N >= 2 on [%s, 2]: %d E-pieces (step 2^-7, first piece starts at the dyadic %s <= 1.814906)"
      % (x0.str(10), len(Epts) - 1, x0.str(12)))
    worst_a = None; nfine_a = 0; rows = []
    t = time.time()
    for j in range(1, len(Epts)):
        xl, xr = Epts[j - 1], Epts[j]
        El = E_low(xr)
        stack = [(xl, xr)]; piece_worst = None
        while stack:
            x, y = stack.pop()
            ub, R = eps1_sup(x, y, 2)
            mg = (El.lower() - ub)
            if mg > 0:
                nfine_a += 1
                if piece_worst is None or mg < piece_worst[0]: piece_worst = (mg, x, y, ub)
                continue
            assert float((y - x).mid()) > 2.0**-30, ("no convergence", x, y)
            m = (x + y)/2; stack += [(x, m), (m, y)]
        rows.append((xl, xr, El, piece_worst))
        if worst_a is None or piece_worst[0] < worst_a[0]: worst_a = piece_worst + (xr, El)
    for (xl, xr, El, pw) in rows:
        P("   lambda^2 in [%s, %s]: E_low(right end) = %s   sup eps1^(2) <= %s   margin >= %s"
          % (xl.str(8), xr.str(8), El.lower().str(8), pw[3].str(8), pw[0].str(6)))
    P("   (a) certified: %d fine subintervals; smallest margin %s (piece ending at lambda^2 = %s)   [%.1fs]"
      % (nfine_a, worst_a[0].str(6), worst_a[4].str(8), time.time() - t))
    # ------------------------------------------------------------------ (b): N = 1
    t = time.time()
    stack = [(x0, two)]; nfine_b = 0; worst_b = None
    while stack:
        x, y = stack.pop()
        ub, audit_one = eps1_sup(x, y, 1)
        lb, audit_two = eps2_1_inf(x, y)
        mg = lb - ub
        if mg > 0:
            nfine_b += 1
            if worst_b is None or mg < worst_b[0]: worst_b = (mg, x, y, ub, lb)
            continue
        assert float((y - x).mid()) > 2.0**-30, ("no convergence (b)", x, y)
        m = (x + y)/2; stack += [(x, m), (m, y)]
    P("## (b) N = 1 on [%s, 2]: eps1^(1) < eps2^(1) = <h_1,QW h_1> certified on %d subintervals;"
      % (x0.str(10), nfine_b))
    P("   smallest margin %s on [%s, %s] (sup eps1^(1) <= %s, inf eps2^(1) >= %s)   [%.1fs]"
      % (worst_b[0].str(6), worst_b[1].str(8), worst_b[2].str(8), worst_b[3].str(8), worst_b[4].str(8), time.time() - t))
    e = engine(two, 1); A1, _ = block(e, 'even'); Ao, _ = block(e, 'odd')
    P("   at lambda^2 = 2: eps1^(1) <= %s,  eps2^(1) = %s   (n-uniform-window.md §7.2: 0.0075429 and 0.152352)"
      % (rayleigh(A1, mid_eigvec(A1)).str(10), Ao[0, 0].str(10)))
    P("## CONCLUSION: on 1.814906 < lambda^2 <= 2, A1*(ii) holds for every N >= 1 (with `A-ANALYTIC-WINDOW-INTERVAL-CA` on "
      "1 < lambda^2 <= 1.814906: for every N >= 1 on (1, 2])")
    P("# total %.1fs" % (time.time() - T0))
    open(os.path.join(HERE, 'eps1-interval-certificate--cert.out.txt'), 'w').write("\n".join(OUT) + "\n")
    P("done")
