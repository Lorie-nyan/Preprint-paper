#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nondeg-interval-certificate--cert.py -- arb certificate for `UNVER-NONDEG-INTERVAL`
(route-a/legacy/attempts/finite/nondeg-interval-certificate.md).

Claim certified: for every lambda^2 in (2, 2.015289137] (only the atom l = log 2 is active) there is an M >= 1 with
    rho_M(lambda) <= 1   and   eps1^(1)(lambda) < Theta_1 (1 - rho_M)(lambda),
so by Theorem 3 of route-a/legacy/attempts/finite/endpoint-criterion.md (`A-CORNER-CONCENTRATION-LB`) and eps1^(N) <= eps1^(1)
(E_1 in E_N, min-max) condition (a)  eps1^(N) < Lambda_0^(N)  holds for every N >= 1.
Notation: a = log lambda, L = 2a, delta = L - log 2, omega_n = pi n/a, Theta_n = Theta_arch(omega_n),
Theta_arch(t) = Re psi(1/4 + it/2) - log pi, c_2 = log2/sqrt2,
    A_M = (2/L) sum_{n<=M} Theta_n^{-1} (delta/2 + sin(2 omega_n delta)/(4 omega_n)),
    rho_M = 2 c_2 (sqrt(A_M) + Theta_{M+1}^{-1/2})^2,   B_M = Theta_1 (1 - rho_M).

Method, on a piece lambda^2 in (x, y]:
  * lower side (monotone envelope, fixed M): Theta_arch is increasing in |t| (`A-LEVY-DIRICHLET`), so every Theta_n
    decreases in lambda; (2/L) int_{a-delta}^a cos^2(omega_n x) dx = int_{1-delta/a}^1 cos^2(pi n s) ds increases
    (delta/a = 2 - log2/a increases); hence A_M and Theta_{M+1}^{-1/2} increase, rho_M increases, and if
    rho_M(y) <= 1 then B_M(lambda) >= B_M(y) on (x, y].  B_M(y) is a point evaluation at the dyadic y.
  * upper side: eps1^(1)(lambda) <= R_c(lambda) = c^T A(lambda) c / c^T c for the fixed vector c (bottom eigenvector
    of the midpoint matrix at y, an exact binary float), where A(lambda) is the 2x2 even block of QW_lambda on E_1
    (closed forms of `A-SECTOR-STRUCTURE` with the atom l = log 2, pole term included), evaluated by the rigorous
    engine route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py with lambda^2 given as the arb ball [x, y]; the
    enclosure covers every lambda^2 in [x, y].  (The ball blows the width up by a factor ~56; the pieces absorb it.)
  * adaptive bisection until upper(R_c on [x, y]) < lower(B_M(y)); M maximises B_M(y) over 1 <= M <= 120.
All partition points are exact dyadic rationals; x_B >= 2.003883 and x_E >= 2.015289137 are the smallest dyadics
with denominators 2^30 and 2^40 above them.  Every comparison is an arb comparison of whole balls.
Engine: python-flint 0.9.0 (arb), ctx.prec = 128.
Rerun: python3 route-a/legacy/attempts/finite/nondeg-interval-certificate--cert.py   (writes nondeg-interval-certificate--cert.out.txt
next to itself; a few seconds).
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

ENG = load('rt_engine', 'refined-tails--engine-c-arb.py')             # rigorous sector engine (closed forms)
PREC = 128
ctx.prec = PREC
MMAX = 120

def dy(k, e): return arb(k)/arb(2)**e                                  # exact dyadic k/2^e
def ceil_dyadic(num, den, e):
    """smallest k/2^e >= num/den (exact integer arithmetic)."""
    k = -((-num*2**e)//den); return k, e

LOG2 = arb(2).log(); C2 = LOG2/arb(2).sqrt(); PI = arb.pi(); LOGPI = PI.log()
def Th(t): return acb(arb(1)/4, t/2).digamma().real - LOGPI            # Theta_arch(t)

def B_all(y):
    """[(M, B_M(y), rho_M(y))] for M = 1..MMAX at the point y (arb)."""
    ctx.prec = PREC
    L = y.log(); a = L/2; d = L - LOG2
    T = [Th(PI*n/a) for n in range(1, MMAX + 2)]                       # T[n-1] = Theta_n
    assert T[0] > 0, "Theta_1 must be positive"
    out = []; cs = arb(0)
    for M in range(1, MMAX + 1):
        w = PI*M/a
        cs += (d/2 + (2*w*d).sin()/(4*w))/T[M - 1]
        A = (2/L)*cs
        rho = 2*C2*(A.sqrt() + 1/T[M].sqrt())**2
        out.append((M, T[0]*(1 - rho), rho))
    return out, T[0], d

def B_best(y):
    rows, th1, d = B_all(y)
    ok = [r for r in rows if r[2] < 1]                                 # whole-ball rho_M < 1 (so rho_M <= 1)
    M, B, rho = max(ok, key=lambda r: float(r[1].lower()))
    return M, B, rho, th1, d

def engine(lam2_ball):
    ctx.prec = PREC
    return ENG.RigEngine(float(lam2_ball.mid()), 1, 2, prec=PREC, lam2_exact=lam2_ball)

def block(e):
    A, idx = e.A_block('even', target='M', theta=0)                  # QW_lambda on the even part of E_1 (g_0, g_1)
    assert idx == [0, 1] and len(e.atoms) == 1                         # the single atom l = log 2, c = log2/sqrt2
    assert (e.atoms[0][0] - LOG2).contains(0) and (e.atoms[0][1] - C2).contains(0)
    return A

def bottom_vec(A):
    Am = np.array([[float(A[i, j].mid()) for j in range(2)] for i in range(2)])
    w, V = np.linalg.eigh(Am)
    return [arb(float(x)) for x in V[:, 0]]                          # exact binary floats

def rayleigh(A, c):
    num = sum((c[i]*A[i, j]*c[j] for i in range(2) for j in range(2)), arb(0))
    return num/(c[0]*c[0] + c[1]*c[1])

def eig_min_closed(A):
    """enclosure of the smaller eigenvalue of the symmetric 2x2 ball matrix A (closed form)."""
    s = (A[0, 0] + A[1, 1])/2; dd = (A[0, 0] - A[1, 1])/2
    return s - (dd**2 + A[0, 1]**2).sqrt()

def eps1_sup(x, y):
    """rigorous upper bound for sup_{lambda^2 in [x, y]} eps1^(1)(lambda)."""
    c = bottom_vec(block(engine(y)))
    R = rayleigh(block(engine(x.union(y))), c)
    return R.upper(), R

def certify(xl, xr, label):
    """adaptive bisection of (xl, xr]; returns list of (x, y, M, Blow, eps1_up, margin)."""
    stack = [(xl, xr)]; done = []
    while stack:
        x, y = stack.pop()
        M, B, rho, th1, d = B_best(y)
        ub, R = eps1_sup(x, y)
        mg = B.lower() - ub
        if mg > 0:
            done.append((x, y, M, B, ub, mg, rho)); continue
        assert float((y - x).mid()) > 2.0**-60, ("no convergence", label, x, y)
        m = (x + y)/2; stack += [(x, m), (m, y)]
    done.sort(key=lambda r: float(r[0].mid()))
    for i in range(1, len(done)):                                       # the pieces tile (xl, xr]
        assert done[i][0] == done[i - 1][1]
    assert done[0][0] == xl and done[-1][1] == xr
    return done

if __name__ == '__main__':
    P("# nondeg-interval-certificate (arb, prec=%d, M <= %d)" % (PREC, MMAX))
    two = arb(2)
    kB, eB = ceil_dyadic(2003883, 10**6, 30); xB = dy(kB, eB)
    kE, eE = ceil_dyadic(2015289137, 10**9, 40); xE = dy(kE, eE)
    assert xB >= arb('2.003883') and xE >= arb('2.015289137')
    P("## partition points: x_A = 2,  x_B = %d/2^%d = %s (>= 2.003883),  x_E = %d/2^%d = %s (>= 2.015289137)"
      % (kB, eB, xB.str(20), kE, eE, xE.str(20)))
    # ---------------------------------------------------------------- sanity: the numbers of endpoint-criterion.md Sec 7.2
    P("## sanity (endpoint-criterion.md §7.2 / endpoint-criterion--m5-arb.out.txt):")
    P("   lambda^2       M*   rho_M*          bound Theta_1(1-rho)      eps1^(1) (Rayleigh, closed-form enclosure)")
    for s in ['2.001', '2.003883', '2.01', '2.015', '2.015289137']:
        y = arb(s); M, B, rho, th1, d = B_best(y)
        A = block(engine(y)); R = rayleigh(A, bottom_vec(A)); em = eig_min_closed(A)
        P("   %-13s  %-3d  %-14s  %-24s  %s  %s" % (s, M, rho.str(10), B.str(15), R.str(15), em.str(15)))
    P("   (§7.2: bound +0.2163101, +0.1439673, +0.0587375, +0.0092635, 0.00672808851484; "
      "eps1^(1) 0.0074858, 0.0073243, 0.0069963, 0.0067424, 0.006728087920365563)")
    # ---------------------------------------------------------------- the monotone-envelope ingredients, spot check
    ys = [dy(int(float(v)*2**30), 30) for v in ('2.0005', '2.003', '2.008', '2.0125', '2.0152')]
    P("## monotonicity spot check of the envelope ingredients at fixed M = 15 (not used by the proof; the proof is §2 of the note):")
    prev = None
    for y in ys:
        rows, th1, d = B_all(y); M, B, rho = rows[14]
        P("   lambda^2 = %-14s Theta_1 = %-18s rho_15 = %-16s B_15 = %s" % (y.str(10), th1.str(12), rho.str(12), B.str(12)))
        if prev is not None: assert th1 < prev[0] and rho > prev[1]
        prev = (th1, rho)
    # ---------------------------------------------------------------- segment (a): the F2 sliver (2, x_B]
    t = time.time()
    SA = certify(two, xB, 'a')
    P("## segment (a)  (2, x_B]:  %d pieces   [%.2fs]" % (len(SA), time.time() - t))
    for (x, y, M, B, ub, mg, rho) in SA:
        P("   (%s, %s]  M=%-3d rho_M(y)=%s  B_M(y) >= %s   sup eps1^(1) <= %s   margin >= %s   ratio >= %s"
          % (x.str(12), y.str(12), M, rho.upper().str(6), B.lower().str(10), ub.str(10), mg.str(6), (B.lower()/ub).str(4)))
    # ---------------------------------------------------------------- segment (b): (x_B, x_E], geometric refinement at x_E
    t = time.time()
    SB = certify(xB, xE, 'b')
    P("## segment (b)  (x_B, x_E]:  %d pieces   [%.2fs]" % (len(SB), time.time() - t))
    # summary by distance of the right end to x_E
    P("   pieces grouped by the distance r = x_E - y of their right end y to x_E:")
    bins = {}
    for row in SB:
        r = float((xE - row[1]).mid())
        k = 'r = 0' if r == 0 else ('10^%d <= r < 10^%d' % (int(np.floor(np.log10(r))), int(np.floor(np.log10(r))) + 1))
        bins.setdefault(k, []).append(row)
    def keyf(k):
        return -1e9 if k == 'r = 0' else int(k.split('^')[1].split(' ')[0])
    for k in sorted(bins, key=keyf):
        rows = bins[k]
        wmin = min(float((r[1] - r[0]).mid()) for r in rows); wmax = max(float((r[1] - r[0]).mid()) for r in rows)
        mgmin = min(rows, key=lambda r: float(r[5].mid()))
        P("   %-22s %4d pieces, widths %.3e .. %.3e, smallest margin %s (M = %d)"
          % (k, len(rows), wmin, wmax, mgmin[5].str(5), mgmin[2]))
    P("   the ten pieces nearest to x_E:")
    for (x, y, M, B, ub, mg, rho) in SB[-10:]:
        P("   (%s, %s]  width %.3e  M=%d  rho=%s  B_M(y) >= %s  sup eps1^(1) <= %s  margin >= %s"
          % (x.str(15), y.str(15), float((y - x).mid()), M, rho.upper().str(6), B.lower().str(15), ub.str(15), mg.str(5)))
    worst = min(SB, key=lambda r: float(r[5].mid()))
    P("   smallest margin on segment (b): %s on (%s, %s]" % (worst[5].str(6), worst[0].str(15), worst[1].str(15)))
    # ---------------------------------------------------------------- the threshold point itself
    M, B, rho, th1, d = B_best(xE)
    A = block(engine(xE)); R = rayleigh(A, bottom_vec(A)); em = eig_min_closed(A)
    P("## at x_E: M* = %d, rho = %s, B_M*(x_E) = %s, eps1^(1)(x_E) in %s (Rayleigh upper %s); B - eps1^(1) >= %s"
      % (M, rho.str(12), B.str(20), em.str(20), R.str(20), (B.lower() - em.upper()).str(6)))
    P("   enclosure radii: B %s, eps1^(1) %s  (required accuracy 1e-12)" % (B.rad().str(3), em.rad().str(3)))
    P("## CONCLUSION: on 2 < lambda^2 <= x_E (>= 2.015289137), for every N >= 1: eps1^(N) <= eps1^(1) < Theta_1(1-rho_M) "
      "<= Lambda_0^(N) with rho_M <= 1; condition (a) holds.  %d + %d pieces." % (len(SA), len(SB)))
    P("# total %.1fs" % (time.time() - T0))
    open(os.path.join(HERE, 'nondeg-interval-certificate--cert.out.txt'), 'w').write("\n".join(OUT) + "\n")
    P("done")
