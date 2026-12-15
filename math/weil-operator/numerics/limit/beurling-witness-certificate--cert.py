#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
beurling-witness-certificate--cert.py -- intermediate-value certificate for the Beurling witness of
`BLOCKED-A-GAP-ON-BEURLING` (route-a/legacy/attempts/limit/beurling-witness-certificate.md).

Setting: lambda^2 = 3 (2a = log 3), one Beurling atom (l, c) with l = (3/4) log 3 (l/2a = 0.75) and c in
[c-, c+] = [11/32, 13/16].  A(c) = the pole-free even block A^{o,+}_lambda (its eigenvalues mu_1 < mu_2 < ...),
M(c) = A(c) + (1/2)|P><P| (the even block of QW_lambda), P = 2 cosh(x/2).  The atom enters affinely:
A(c) = A(0) - c M_l, M_l = S_l + S_l^*, ||M_l|| <= 2 (A-LEVY-DIRICHLET / A-SECTOR-STRUCTURE), so every
eigenvalue of A(c) and of M(c) is 2-Lipschitz in c (Weyl).
Certified (all by whole-ball arb comparisons, prec = 128):
  (A)  on each of 15 sub-segments [c0 - H, c0 + H] (H = 1/64) covering [c-, c+]:
         mu_1(c0)^up + 2H < mu_2(c0)^lo - 2H,   mu_2(c0)^up + 2H < mu_3(c0)^lo - 2H         (mu_2 simple, isolated)
         mu_2(c0)^up + 2H < lambda_2(M(c0))^lo - 2H                                         (the key gap)
         ||(A(c) - theta_u) u|| <= r_u(c0) + 2H < dist(theta_u, {mu_1(c), mu_3(c)})        (<phi_2(c), u> != 0)
       upper bounds: Galerkin (min-max) on E_N, N = 120, eigenvalue counts by congruence + Gershgorin
       (`CLASSIC-Gershgorin`); lower bounds: the block lower bound of `A-BLOCK-LOWER-BOUND` (Schur matrix of
       route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py, M = 4000), counted with the same rigorous Gershgorin count.
  (B)  at c- and c+: with the Galerkin eigenvector v (unit) of mu_2, its full residual r (E_N block, the coupling
       to modes N < m <= M in closed form, and the far-tail bound of `A-BLOCK-LOWER-BOUND` Lemma 5 for m > M) and
       rho = r / dist(theta, {mu_1, mu_3}) >= ||(1 - Pi_2) v||:
         |<P, v>| > ||P|| rho,  |<v, u>| > rho,  and sign(<P,v><v,u>) is + at c- and - at c+.
Conclusion (attempt §3): f(c) = <P, Pi_2(c) u> is continuous and changes sign, so f(c*) = 0 for some c* in
(c-, c+); since <phi_2(c*), u> != 0, m_2^+(c*) = <P, phi_2(c*)>^2 = 0; then mu_2(c*) is an eigenvalue of M(c*) below
lambda_2(M(c*)), hence eps_1(c*) = mu_2(c*): (GAP) fails exactly, while eps_1 is simple in the even sector ((SIMP)).
Rerun: python3 route-a/legacy/attempts/limit/beurling-witness-certificate--cert.py  (writes beurling-witness-certificate--cert.out.txt
next to itself; about two minutes).
"""
import sys
sys.dont_write_bytecode = True
import importlib.util, os, time
import numpy as np
from flint import arb, arb_mat, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
ENG = load('rt_engine', os.path.join(HERE, '..', 'finite', 'refined-tails--engine-c-arb.py'))

PREC = 128
ctx.prec = PREC
T0 = time.time(); OUT = []
def P_(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def s_(x, n=8): return x.str(n, radius=False) if isinstance(x, arb) else str(x)

LAM2 = 3.0                                  # lambda^2 = 3 exactly (an integer: the float is exact)
L = arb(3).log(); ELL = 3*L/4               # l = (3/4) log 3, l/2a = 0.75
N, M = 120, 4000
C_LO, C_HI = arb(11)/32, arb(13)/16
H = arb(1)/64
NSEG = 15                                   # (13/16 - 11/32) / (2H) = 15
C_U = arb(37)/64                            # the fixed vector u is the Galerkin mu_2-eigenvector at c = 37/64

def engine(c): return ENG.RigEngine(LAM2, N, M, prec=PREC, atoms_lc=[(ELL, c)])

# ---------------------------------------------------------------- rigorous inertia count (no float rounding in decisions)
def xmax(pts):
    """maximum of exact arb points (arb comparisons of exact points are exact)."""
    m = pts[0]
    for y in pts[1:]:
        m = y if y > m else m
    return m

def xmin(pts):
    m = pts[0]
    for y in pts[1:]:
        m = y if y < m else m
    return m

def count_neg(G):
    """(n_upper, n_certain) with n_certain <= #negative eigenvalues of every symmetric matrix in the ball G <= n_upper.
    Congruence with the (exact) floating eigenvector matrix V of mid(G) (Sylvester), then Gershgorin components of
    F = V^T G V (`CLASSIC-Gershgorin`: a component made of k discs, disjoint from the others, holds exactly k eigenvalues)."""
    n = G.nrows()
    Gm = np.array([[float(G[i, j].mid()) for j in range(n)] for i in range(n)]); Gm = 0.5*(Gm + Gm.T)
    w, V = np.linalg.eigh(Gm)
    Va = arb_mat([[arb(float(V[i, j])) for j in range(n)] for i in range(n)])
    E = Va.transpose()*Va
    rows = [sum((abs(E[i, j] - (1 if i == j else 0)) for j in range(n)), arb(0)) for i in range(n)]
    assert all(r < 1 for r in rows), "V not certified invertible"     # every row sum, whole-ball comparisons
    F = Va.transpose()*G*Va
    iv = []
    for i in range(n):
        r = sum((abs(F[i, j]) for j in range(n) if j != i), arb(0))
        iv.append(((F[i, i] - r).lower(), (F[i, i] + r).upper()))
    iv.sort(key=lambda t: float(t[0].mid()))                 # approximate order, used only to form groups
    comps = []
    for lo, hi in iv:
        if comps and not (lo > comps[-1][1]):          # not certainly disjoint -> merge
            clo, chi, k = comps[-1]
            comps[-1] = (clo if clo < lo else lo, hi if hi > chi else chi, k + 1)   # exact hull (lo, hi are exact points)
        else:
            comps.append((lo, hi, 1))
    # the hulls must be strictly increasing and pairwise disjoint: checked with exact comparisons
    for j in range(1, len(comps)):
        assert comps[j][0] > comps[j - 1][1]
    n_up = sum(k for (lo, hi, k) in comps if not (lo >= 0))
    n_cert = sum(k for (lo, hi, k) in comps if hi < 0)
    return n_up, n_cert

def shifted(A, tau):
    n = A.nrows(); B = arb_mat(n, n)
    for i in range(n):
        for j in range(n): B[i, j] = A[i, j] - (tau if i == j else 0)
    return B

def upper_k(A, k, guess):
    """rigorous tau with lambda_k(A) < tau (A a symmetric ball matrix): n_certain(A - tau) >= k."""
    for eps in (1e-9, 1e-7, 1e-5, 1e-3):
        tau = arb(float(guess) + eps)
        if count_neg(shifted(A, tau))[1] >= k: return tau
    raise RuntimeError("upper bound failed")

def lower_k(e, target, k, guess, theta=None):
    """rigorous beta with lambda_k(target operator on the even sector) >= beta, by the block lower bound."""
    for dlt in (0.005, 0.01, 0.02, 0.04, 0.08):
        beta = arb(float(guess) - dlt)
        if target == 'M':
            G, info = e.schur_matrix('even', 'M', beta, theta=theta)
        else:
            G, info = e.schur_matrix('even', 'QW0', beta)
        if not info['valid']: continue
        if count_neg(G)[0] <= k - 1: return beta
    raise RuntimeError("lower bound failed")

# ---------------------------------------------------------------- residual of a unit vector v in E_N (full operator A(c))
def residual(e, A, v, theta):
    """||(A(c) - theta) v|| for v in E_N (arb list, ||v|| = 1 up to the ball), including the coupling to all modes m > N."""
    n = len(v)
    s = arb(0)
    for i in range(n):
        t = sum((A[i, j]*v[j] for j in range(n)), arb(0)) - theta*v[i]
        s += t*t
    pi = e.pi; s2 = arb(2).sqrt()
    JJn = [e.JJ(p) for p in range(n)]
    for m in range(N + 1, M + 1):
        JJm = e.JJ(m); m2 = arb(m)**2; acc = arb(0)
        for p in range(n):
            sgn = -1 if (p + m) % 2 else 1
            val = sgn*(m*JJm - p*JJn[p])/(pi*(m2 - arb(p)**2))
            if p == 0: val = val/s2
            acc += val*v[p]
        s += acc*acc
    # far tail m > M:  (B^T v)_m = (-1)^m [ JJ_m/(pi m) sum_p (-1)^p w_p v_p + sum_{p>=1} (-1)^p v_p rho_pm ],
    #   |rho_pm| <= p JJ*/(pi m (m-p)),  |JJ_m| <= JJfar (m > M)
    JJfar = e.JJ_far_bound()
    JJstar = xmax([x.upper() for x in [JJfar] + [abs(y) for y in JJn]])   # exact point >= every |JJ_p| and JJfar
    ev = sum(((-1 if p % 2 else 1)*(1/s2 if p == 0 else 1)*v[p] for p in range(n)), arb(0))
    a = JJfar*abs(ev)/pi
    b = JJstar*sum((p*abs(v[p]) for p in range(n)), arb(0))/pi
    Mm, MN = arb(M), arb(M - N)
    tail = a*a/Mm + 2*a*b/(Mm*MN) + b*b/(Mm*MN*MN)
    return (s + tail).sqrt(), tail.sqrt()

def unit(vf):
    va = [arb(float(x)) for x in vf]
    nrm = sum((x*x for x in va), arb(0)).sqrt()
    return [x/nrm for x in va]

def rq(A, v):
    n = len(v)
    return sum((v[i]*A[i, j]*v[j] for i in range(n) for j in range(n)), arb(0))

def mid_eig(A):
    n = A.nrows()
    Am = np.array([[float(A[i, j].mid()) for j in range(n)] for i in range(n)])
    return np.linalg.eigh(0.5*(Am + Am.T))

def enclosures(c):
    """(engine, A_NN, mu1_up, mu2_up, mu2_lo, mu3_lo, lam2M_lo)."""
    e = engine(c)
    A, idx = e.A_block('even', 'QW0')
    w, V = mid_eig(A)
    mu1_up = upper_k(A, 1, w[0]); mu2_up = upper_k(A, 2, w[1])
    mu2_lo = lower_k(e, 'QW0', 2, w[1]); mu3_lo = lower_k(e, 'QW0', 3, w[2])
    AM, _ = e.A_block('even', 'M', theta=0)
    wm, _ = mid_eig(AM)
    lam2M_lo = lower_k(e, 'M', 2, wm[1], theta=1e-3)
    return e, A, V, mu1_up, mu2_up, mu2_lo, mu3_lo, lam2M_lo

if __name__ == '__main__':
    P_("# beurling-witness-certificate (arb, prec=%d): lambda^2 = 3, one atom at l = (3/4) log 3, c in [11/32, 13/16]" % PREC)
    P_("# N = %d (Galerkin / block size), M = %d (explicit complement modes), sub-segment half-width H = 1/64" % (N, M))
    # ------------------------------------------------ the fixed vector u
    eu = engine(C_U); Au, _ = eu.A_block('even', 'QW0'); wu, Vu = mid_eig(Au)
    uf = Vu[:, 1]
    u = unit(uf)
    P_("## u = Galerkin mu_2-eigenvector at c = 37/64 (mid eigenvalue %.8f)" % wu[1])
    # ------------------------------------------------ (A) sub-segments
    worst = dict(a1=None, a2=None, key=None, u=None)
    def upd(k, v):
        if worst[k] is None or v < worst[k]: worst[k] = v
    t = time.time()
    for j in range(NSEG):
        c0 = C_LO + (2*j + 1)*H
        e, A, V, m1u, m2u, m2l, m3l, l2l = enclosures(c0)
        th = rq(A, u)                                             # theta_u(c0) = <u, A(c0) u>
        ru, rut = residual(e, A, u, th)
        a1 = (m2l - 2*H) - (m1u + 2*H); a2 = (m3l - 2*H) - (m2u + 2*H); key = (l2l - 2*H) - (m2u + 2*H)
        du = xmin([(th - (m1u + 2*H)).lower(), ((m3l - 2*H) - th).lower()])   # exact lower bound of the smaller distance
        uok = du - (ru + 2*H)
        ok = (a1 > 0) and (a2 > 0) and (key > 0) and (uok > 0) and (th - (m1u + 2*H) > 0) and ((m3l - 2*H) - th > 0)
        assert ok, ("sub-segment failed", j, a1, a2, key, uok)
        upd('a1', a1); upd('a2', a2); upd('key', key); upd('u', uok)
        P_("   c in [%s, %s]: mu1<=%s  mu2 in [%s, %s]  mu3>=%s  lambda2(M)>=%s  | theta_u=%s r_u<=%s  margins %s %s %s %s"
           % (s_(c0 - H, 6), s_(c0 + H, 6), s_(m1u.upper(), 7), s_(m2l.lower(), 7), s_(m2u.upper(), 7), s_(m3l.lower(), 7),
              s_(l2l.lower(), 7), s_(th, 7), s_(ru.upper(), 4), s_(a1.lower(), 3), s_(a2.lower(), 3), s_(key.lower(), 3), s_(uok.lower(), 3)))
    P_("## (A) all %d sub-segments certified [%.1fs]; smallest margins: mu2-mu1 %s, mu3-mu2 %s, lambda2(M)-mu2 %s, u-overlap %s"
       % (NSEG, time.time() - t, s_(worst['a1'].lower(), 4), s_(worst['a2'].lower(), 4), s_(worst['key'].lower(), 4), s_(worst['u'].lower(), 4)))
    # ------------------------------------------------ (B) endpoint signs
    a_ = L/2; Pn = (4*(a_.sinh() + a_)).sqrt()        # ||P||^2 = 4(sinh a + a), a = log(lambda) = L/2
    signs = []
    t = time.time()
    for c in (C_LO, C_HI):
        e, A, V, m1u, m2u, m2l, m3l, l2l = enclosures(c)
        v = unit(V[:, 1])
        th = rq(A, v)
        r, rt = residual(e, A, v, th)
        dlt = xmin([(th - m1u).lower(), (m3l - th).lower()])   # exact lower bound of the smaller distance
        assert dlt > 0
        rho = r/dlt
        Pv = sum((e.vcoef('even', p)*v[p] for p in range(N + 1)), arb(0))
        vu = sum((v[p]*u[p] for p in range(N + 1)), arb(0))
        ok1 = abs(Pv) > Pn*rho; ok2 = abs(vu) > rho
        assert ok1 and ok2, ("endpoint test failed", s_(c), Pv, Pn*rho, vu, rho)
        sg = (1 if Pv > 0 else -1)*(1 if vu > 0 else -1)
        signs.append(sg)
        P_("   c = %s: theta = %s, residual <= %s (far tail %s), gap >= %s, rho <= %s;  <P,v> = %s (||P|| rho = %s),  <v,u> = %s  => sign %+d"
           % (s_(c, 6), s_(th, 8), s_(r.upper(), 4), s_(rt.upper(), 3), s_(dlt.lower(), 4), s_(rho.upper(), 4),
              s_(Pv, 6), s_((Pn*rho).upper(), 4), s_(vu, 6), sg))
    assert signs[0] == -signs[1]
    P_("## (B) f(c) = <P, Pi_2(c) u> has sign %+d at c = 11/32 and %+d at c = 13/16 [%.1fs]" % (signs[0], signs[1], time.time() - t))
    P_("## CONCLUSION: there is c* in (11/32, 13/16) with m_2^+(c*) = 0 and eps_1(c*) = mu_2^+(c*) (GAP fails exactly), "
       "eps_1(c*) simple in the even sector (SIMP holds); lambda^2 = 3, one atom at l = (3/4) log 3.")
    P_("# total %.1fs" % (time.time() - T0))
    open(os.path.join(HERE, 'beurling-witness-certificate--cert.out.txt'), 'w').write("\n".join(OUT) + "\n")
    P_("done")
