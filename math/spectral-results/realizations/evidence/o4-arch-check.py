#!/usr/bin/env python3
"""Evidence script for the local sub-claim O4-ARCH-FINITE-SECTIONS (proof file
proofs/route-c-o4-archimedean-finite-sections.md).  NUMERICAL / SYMBOLIC CROSS-CHECKS ONLY:
no conclusion of the proof file rests on this script.

Groups (labels as in section 9 of the proof file):
 [S] sympy / exact algebra: the 2x2 identities (a.e)b-(b.e)a=(a x b)e_perp and the Pluecker
     identity, the chart formula V_inf Phi y = (p_j/p_inf) R(-Theta)(A,B), the end-condition
     vector l=(A_n-delta, delta s_n/A_n), dm/dtheta=-(p x q)/(p x e)^2, the compression identity
     E J^2 E-(E J E)^2=a_N^2 e_N e_N^T.
 [G] finite-section resolvent kernel (Lemma 3.2) against direct inversion, three end conditions.
 [A] Theorem A: angle of the right-end boundary values versus Theta_{n+1}+alpha_n+pi/2 for the
     Dirichlet (original), the naive (delta=a_N^2) and a generic matched end; e_0-column norms.
 [J] Theorem B: joint canonical parameters of the two chains versus phi_N=sqrt(kappa N/2)+pi/2.
 [W] Weyl circle radius 1/(2 Im z ||P||^2) and the operator-norm oscillation 1/Im z.
 [T] T_sa: canonical parameters of both chains (Conjecture 6.2 of O3B, NUM) and the original
     truncation along N_k=ceil(2 k^2 pi^2/kappa) versus generic N.
 [K] kappa-matched and chart-matched truncations versus T_sa.
 [C] Cesaro means of the e_0 Weyl values versus the circle average; position inside the disk.
 [D] spectral-averaging derivative identity theta'(mu)=||P(mu)||^2/(w_* rho(mu)^2).
 [E] equidistribution of phi_N mod pi.
 [L] limit-point example (staggered chain, C_pi^2>2 pi lambda^2): finite-section Weyl values converge.
Run:  python3 -I route-c-o4-arch-check.py > route-c-o4-arch-check.out.txt
(double precision for chains; about 20 seconds)."""
import math, sys
import numpy as np
import sympy as sp

def say(*a):
    print(*a); sys.stdout.flush()

# ---------------------------------------------------------------- [S]
say('=== [S] exact algebra ===')
a1, a2, b1, b2, c1, c2, d1, d2, th = sp.symbols('a1 a2 b1 b2 c1 c2 d1 d2 theta')
cr = lambda u, v: u[0] * v[1] - u[1] * v[0]
dot = lambda u, v: u[0] * v[0] + u[1] * v[1]
ea = (sp.cos(th), sp.sin(th)); ep = (-sp.sin(th), sp.cos(th))
A_ = (a1, a2); B_ = (b1, b2); C_ = (c1, c2); D_ = (d1, d2)
lhs = [sp.expand(dot(A_, ea) * B_[i] - dot(B_, ea) * A_[i] - cr(A_, B_) * ep[i]) for i in range(2)]
say('[S1] (a.e)b-(b.e)a=(a x b)e_perp:', all(sp.simplify(x) == 0 for x in lhs))
say('[S1] Pluecker (a x b)(c x d)-(a x d)(c x b)=(a x c)(b x d):', sp.expand(cr(A_, B_) * cr(C_, D_) - cr(A_, D_) * cr(C_, B_) - cr(A_, C_) * cr(B_, D_)) == 0)
Th, pj, pinf, AA, BB = sp.symbols('Theta p_j p_inf calA calB', real=True)
Vinf = sp.Matrix([[1, 1], [sp.I, -sp.I]]); Phi = sp.diag(pj * sp.exp(sp.I * Th), pj * sp.exp(-sp.I * Th))
y = sp.Matrix([(AA - sp.I * BB) / (2 * pinf), (AA + sp.I * BB) / (2 * pinf)])
Rm = sp.Matrix([[sp.cos(Th), sp.sin(Th)], [-sp.sin(Th), sp.cos(Th)]])
diff = sp.simplify((Vinf * Phi * y - (pj / pinf) * Rm * sp.Matrix([AA, BB])).applyfunc(lambda t: sp.simplify(t.rewrite(sp.cos))))
say('[S2] V_inf Phi_j y_inf = (p_j/p_inf) R(-Theta_j)(A,B)^T:', diff == sp.zeros(2, 1))
An, dl, sn, un, un1 = sp.symbols('A_n delta s_n u_n u_n1')
yn = An * (un1 - un)
cond_end = sp.expand(An * un1 - dl * un)
cond_l = sp.expand((An - dl) * un1 + dl * sn / An * (yn / sn))
say('[S3] A_n u_{n+1}-delta u_n = (A_n-delta)u_{n+1}+(delta s_n/A_n)(y_n/s_n):', sp.simplify(cond_end - cond_l) == 0)
p1, p2, q1, q2, w = sp.symbols('p1 p2 q1 q2 w')
m = -(q1 * sp.sin(th) - q2 * sp.cos(th)) / (p1 * sp.sin(th) - p2 * sp.cos(th))
dm = sp.diff(m, th); target = -(p1 * q2 - p2 * q1) / (p1 * sp.sin(th) - p2 * sp.cos(th))**2
say('[S4] dm/dtheta = -(p x q)/(p x e)^2 :', sp.simplify(dm - target) == 0)
rng = np.random.default_rng(20261010)
Nn = 9; aa = rng.uniform(0.5, 3.0, Nn + 3)
J = np.diag(aa[:Nn + 2], 1) + np.diag(aa[:Nn + 2], -1); E = np.zeros_like(J); E[:Nn + 1, :Nn + 1] = np.eye(Nn + 1)
dlt = E @ J @ J @ E - (E @ J @ E) @ (E @ J @ E); tgt = np.zeros_like(J); tgt[Nn, Nn] = aa[Nn]**2
say('[S5] E_N J^2 E_N - (E_N J E_N)^2 = a_N^2 e_N e_N^T (N=%d, random a): max err %.1e' % (Nn, np.abs(dlt - tgt).max()))

# ---------------------------------------------------------------- helpers
def alpha(M, s):
    mm = np.arange(M, dtype=float); return np.sqrt((mm + 1) * (mm + s))
def chain_coeffs(a, lam, r, Jn):
    rho2 = 8 * math.pi * lam**2; c = 2 * math.pi * lam**2 - 0.25
    j = np.arange(0, Jn); mm = 2 * j + r
    A = a[mm] * a[mm + 1]
    am1 = np.where(mm >= 1, a[np.maximum(mm - 1, 0)], 0.0)
    B = rho2 * mm + c - a[mm]**2 - am1**2
    return A, B
def csolve(A, B, z, theorem_zero, theorem_one):
    n = len(A); uu = np.zeros(n, dtype=complex); uu[0] = theorem_zero; uu[1] = theorem_one
    Al = A.tolist(); Bl = B.tolist(); x0, x1 = complex(theorem_zero), complex(theorem_one)
    for j in range(1, n - 1):
        x2 = ((z - Bl[j]) * x1 - Al[j - 1] * x0) / Al[j]; uu[j + 1] = x2; x0, x1 = x1, x2
    return uu
def chart(A, B, kappa, j1):
    Jn = len(A); j = np.arange(Jn, dtype=float)
    Q = np.zeros(Jn); Q[1:] = B[1:] + A[1:] + A[:-1]; Q[0] = B[0] + A[0]
    s = 2 * math.sqrt(kappa) * j**1.5; sm1 = np.zeros(Jn); sm1[1:] = s[:-1]; ss = np.where(s > 0, s, 1.0)
    M11 = 1 - Q / A; M12 = sm1 / A; M21 = -Q / ss; M22 = sm1 / ss
    tr = M11 + M22; det = M11 * M22 - M12 * M21; disc = tr**2 - 4 * det
    assert np.all(disc[j1:] < 0)
    with np.errstate(invalid='ignore'):
        lp = tr / 2 + 1j * np.sqrt(-disc) / 2
    lp[:j1] = 1.0
    vp2 = (lp - M11) / np.where(M12 != 0, M12, 1.0)
    Th = np.zeros(Jn); Th[j1 + 1:] = np.cumsum(np.angle(lp[j1:-1]))
    LA = np.zeros(Jn); LA[j1 + 1:] = np.cumsum(np.log(np.abs(lp[j1:-1])))
    return dict(s=s, vp2=vp2, Th=Th, LA=LA, j1=j1)
def cbvals(ch, uu, A, n):
    s = ch['s']; xx = uu[n]; w2 = A[n - 1] * (uu[n] - uu[n - 1]) / s[n - 1]
    V = np.array([[1, 1], [ch['vp2'][n], np.conj(ch['vp2'][n])]])
    zz = np.linalg.solve(V, np.array([xx, w2], dtype=complex))
    Phi_ = np.exp(ch['LA'][n]) * np.exp(1j * ch['Th'][n])
    yp, ym = zz[0] / Phi_, zz[1] / np.conj(Phi_)
    p_inf = (ch['j1'] - 1)**0.75
    return np.array([p_inf * (yp + ym), 1j * p_inf * (yp - ym)])
def rich(ch, uu, A, n0): return 2 * cbvals(ch, uu, A, 4 * n0) - cbvals(ch, uu, A, n0)
cross = lambda u, v: u[0] * v[1] - u[1] * v[0]
e = lambda t: np.array([math.cos(t), math.sin(t)])
mod = lambda x: (x + math.pi / 2) % math.pi - math.pi / 2
def kappa_O1(lam, Mx):
    nmax = 2 * Mx + 2; hh = np.empty(nmax + 1); xi = math.sqrt(2 * math.pi) * lam
    hh[0] = 2**0.25 * math.exp(-math.pi * lam * lam); hh[1] = math.sqrt(2) * xi * hh[0]
    for n in range(1, nmax): hh[n + 1] = math.sqrt(2 / (n + 1)) * xi * hh[n] - math.sqrt(n / (n + 1)) * hh[n - 1]
    I = np.empty(Mx + 1); I[0] = 2**0.25 * math.erf(math.sqrt(math.pi) * lam) / 2
    for mm in range(1, Mx + 1): I[mm] = math.sqrt((2 * mm - 1) / (2 * mm)) * I[mm - 1] - hh[2 * mm - 1] / math.sqrt(2 * math.pi * mm)
    return 2 * I
def wavg(arr, n, L=2000): return arr[n - L:n + L].mean()

# ---------------------------------------------------------------- [G]
say('=== [G] finite-section resolvent kernel (Lemma 3.2) ===')
a = alpha(400, 0.5); A, B = chain_coeffs(a, 1.0, 0, 120)
z = 0.7 + 1.3j; n = 40
P = csolve(A, B, z, 1.0, (z - B[0]) / A[0]); Q = csolve(A, B, z, 0.0, 1.0 / A[0])
for dlt_ in (0.0, 3.7, -12.5):
    T = np.diag(B[:n + 1]).astype(complex) + np.diag(A[:n], 1) + np.diag(A[:n], -1); T[n, n] += dlt_
    Rinv = np.linalg.inv(T - z * np.eye(n + 1))
    # right-end solution psi with (psi_n, psi_{n+1}) = (A_n, delta): psi = alpha P + beta Q
    Mx = np.array([[P[n], Q[n]], [P[n + 1], Q[n + 1]]]); cf = np.linalg.solve(Mx, np.array([A[n], dlt_], dtype=complex))
    psi = cf[0] * P + cf[1] * Q
    Wpsi = A[n] * (P[n] * psi[n + 1] - P[n + 1] * psi[n])
    K = np.array([[P[min(j, k)] * psi[max(j, k)] / Wpsi for k in range(n + 1)] for j in range(n + 1)])
    say('[G] n=%d z=%s delta=%5.1f: max|kernel - inverse| = %.1e  (|inverse| max %.2e)' % (n, z, dlt_, np.abs(K - Rinv).max(), np.abs(Rinv).max()))

# ---------------------------------------------------------------- main archimedean data (lambda=1, sigma=1/2)
lam = 1.0; sig = 0.5; kappa = 16 * math.pi * lam**2; wst = 2 * math.sqrt(kappa)
Jn = 1_200_000; M = 2 * Jn + 8; a = alpha(M, sig); n0 = 250_000
kap = kappa_O1(lam, 2 * Jn + 4)
chains = {}
for r in (0, 1):
    A, B = chain_coeffs(a, lam, r, Jn); ch = chart(A, B, kappa, 10)
    Tinf = 2 * (ch['Th'][10**6] - math.sqrt(kappa * 1e6)) - (ch['Th'][250000] - math.sqrt(kappa * 250000))
    chains[r] = dict(A=A, B=B, ch=ch, Tinf=Tinf)
say('=== chart constants (lambda=1, sigma=1/2): Theta_inf r=0: %.6f, r=1: %.6f ===' % (chains[0]['Tinf'], chains[1]['Tinf']))
sol = {}
for z in (1j, 2 + 1j):
    for r in (0, 1):
        C = chains[r]; A, B, ch = C['A'], C['B'], C['ch']
        P = csolve(A, B, z, 1.0, (z - B[0]) / A[0]); Q = csolve(A, B, z, 0.0, 1.0 / A[0])
        p = rich(ch, P, A, n0); q = rich(ch, Q, A, n0)
        PP = float(np.sum(np.abs(P[:1_000_000])**2))
        sol[(z, r)] = dict(P=P, Q=Q, p=p, q=q, PP=PP)
def theta_hat(S, g):
    tau = (g * S['p'][1] + S['q'][1]) / (g * S['p'][0] + S['q'][0])
    return math.atan(tau.real) % math.pi
def end_weyl(S, A, n, dl_):
    P, Q = S['P'], S['Q']
    return -(A[n] * Q[n + 1] - dl_ * Q[n]) / (A[n] * P[n + 1] - dl_ * P[n])

# ---------------------------------------------------------------- [A]
say('=== [A] Theorem A: right-end parameter versus Theta_{n+1}+alpha_n+pi/2 (lambda=1) ===')
for z in (1j, 2 + 1j):
    for r in (0, 1):
        C = chains[r]; A, ch = C['A'], C['ch']; S = sol[(z, r)]
        say('[A] z=%s r=%d  w_* (p x q) = %s' % (z, r, np.round(wst * cross(S['p'], S['q']), 6)))
        for name in ('Dirichlet(original)', 'naive delta=a_N^2', 'matched gamma=1.3'):
            worst = []
            for k in range(2, 7):
                ns = [int(cc * 10**k) for cc in (1, 1.5, 2.2, 3.3, 5, 7.5)] if k < 6 else [10**6 - 20]
                dmax = 0.0
                for n in ns:
                    if name.startswith('Dirichlet'): dl_ = 0.0
                    elif name.startswith('naive'): dl_ = a[2 * n + r]**2
                    else: dl_ = A[n] * (1 - 1.3 * ch['s'][n] / A[n])
                    l = np.array([A[n] - dl_, dl_ * ch['s'][n] / A[n]]); al = math.atan2(l[1], l[0])
                    pred = (ch['Th'][n + 1] + al + math.pi / 2) % math.pi
                    g = end_weyl(S, A, n, dl_)
                    dmax = max(dmax, abs(mod(theta_hat(S, g) - pred)) * n**0.5)
                worst.append(dmax)
            say('[A]    %-22s max_n n^{1/2}|angle error| per decade 1e2..1e6: %s' % (name, ' '.join('%.3f' % x for x in worst)))
        P, Q = S['P'], S['Q']; out = []
        for n in (10**3, 10**4, 10**5):
            g = -Q[n + 1] / P[n + 1]; th_ = ch['Th'][n + 1] + math.pi / 2
            m_th = -cross(S['q'], e(th_)) / cross(S['p'], e(th_))
            chi_n = g * P[:n + 1] + Q[:n + 1]; chi_t = m_th * P + Q
            inner = np.linalg.norm(chi_n - chi_t[:n + 1]); tail = np.linalg.norm(chi_t[n + 1:1_100_000])
            out.append('n=%d inner %.2e tail %.2e (tail*n^.25=%.3f)' % (n, inner, tail, tail * n**0.25))
        say('[A]    e_0 column ||(R_n-(T_theta(n)-z)^{-1})e_0||:', '; '.join(out))

# ---------------------------------------------------------------- [J]
say('=== [J] Theorem B: joint canonical parameters, z=i ===')
for N in (10**3, 10**4 + 1, 10**5, 10**5 + 1, 10**6, 10**6 + 1, 2 * 10**6 - 40):
    vals = []
    for r in (0, 1):
        C = chains[r]; S = sol[(1j, r)]; n = (N - r) // 2
        g = -S['Q'][n + 1] / S['P'][n + 1]
        vals.append((theta_hat(S, g) - C['Tinf']) % math.pi)
    phiN = (math.sqrt(kappa * N / 2) + math.pi / 2) % math.pi
    say('[J] N=%8d  can0=%.5f can1=%.5f phi_N=%.5f   N^.5*(can0-can1)=%+.3f  N^.5*(can0-phi_N)=%+.3f' % (N, vals[0], vals[1], phiN, mod(vals[0] - vals[1]) * N**0.5, mod(vals[0] - phiN) * N**0.5))

# ---------------------------------------------------------------- [W]
say('=== [W] Weyl circle radius and operator-norm oscillation ===')
tg = np.linspace(0, math.pi, 4001)[:-1]
for z in (1j, 2 + 1j):
    for r in (0, 1):
        S = sol[(z, r)]
        mth = np.array([-cross(S['q'], e(t)) / cross(S['p'], e(t)) for t in tg])
        diam = np.abs(mth[:, None] - mth[None, ::40]).max()
        say('[W] z=%s r=%d  diam(circle)/2 = %.5e   1/(2 Im z ||P||^2) = %.5e   diam*||P||^2 = %.5f  (1/Im z = %.5f)' % (z, r, diam / 2, 1 / (2 * z.imag * S['PP']), diam * S['PP'], 1 / z.imag))

# ---------------------------------------------------------------- [T]
say('=== [T] T_sa (lambda=1): boundary parameters and the selected subsequence ===')
tsa = {}
for r in (0, 1):
    C = chains[r]; A, B, ch = C['A'], C['B'], C['ch']
    P0 = csolve(A, B, 0.0, 1.0, (0 - B[0]) / A[0]).real; Q0 = csolve(A, B, 0.0, 0.0, 1.0 / A[0]).real
    p0 = rich(ch, P0.astype(complex), A, n0).real; q0 = rich(ch, Q0.astype(complex), A, n0).real
    kr = kap[2 * np.arange(Jn) + r]
    W1 = A[:-1] * (kr[:-1] * P0[1:] - kr[1:] * P0[:-1]); W2 = A[:-1] * (kr[:-1] * Q0[1:] - kr[1:] * Q0[:-1])
    L1 = 2 * wavg(W1, 4 * n0) - wavg(W1, n0); L2 = 2 * wavg(W2, 4 * n0) - wavg(W2, n0)
    k = np.linalg.solve(np.array([[p0[1], -p0[0]], [q0[1], -q0[0]]]), np.array([L1, L2]) / wst)
    th_sa = math.atan2(k[1], k[0]) % math.pi
    tsa[r] = dict(th=th_sa, kr=kr)
    say('[T] r=%d  w_*(p0 x q0)=%.7f  theta_sa(chart)=%.6f  theta_sa^can=%.6f  (pi/2=%.6f)' % (r, wst * cross(p0, q0), th_sa, (th_sa - C['Tinf']) % math.pi, math.pi / 2))
z = 1j
for r in (0, 1):
    C = chains[r]; S = sol[(z, r)]; Rad = 1 / (2 * z.imag * S['PP'])
    msa = -cross(S['q'], e(tsa[r]['th'])) / cross(S['p'], e(tsa[r]['th']))
    sel = []
    for kk in range(30, 420, 37):
        N = math.ceil(2 * kk**2 * math.pi**2 / kappa)
        if N > 2 * Jn - 10: break
        n = (N - r) // 2; g = -S['Q'][n + 1] / S['P'][n + 1]
        sel.append((N, abs(g - msa) / Rad))
    gen = [abs(-S['Q'][n + 1] / S['P'][n + 1] - msa) / Rad for n in range(20000, 1000000, 613)]
    say('[T] r=%d z=i  |<e_0,R_N e_0> - m_sa| / radius: selected N_k: %s ; generic N: median %.3f max %.3f' % (r, ' '.join('%d:%.4f' % x for x in sel[:8]), np.median(gen), np.max(gen)))

# ---------------------------------------------------------------- [K]
say('=== [K] kappa-matched and chart-matched truncations versus T_sa (z=i) ===')
for r in (0, 1):
    C = chains[r]; A, ch = C['A'], C['ch']; S = sol[(1j, r)]; kr = tsa[r]['kr']; th_sa = tsa[r]['th']
    Rad = 1 / (2 * S['PP']); P, Q = S['P'], S['Q']
    msa = -cross(S['q'], e(th_sa)) / cross(S['p'], e(th_sa))
    rk = []; rc = []
    for n in (10**3, 10**4, 10**5, 10**6 - 10):
        mk = -(Q[n + 1] * kr[n] - Q[n] * kr[n + 1]) / (P[n + 1] * kr[n] - P[n] * kr[n + 1])
        al = th_sa - ch['Th'][n + 1] - math.pi / 2; l = e(al)
        WP = np.array([P[n + 1], A[n] * (P[n + 1] - P[n]) / ch['s'][n]]); WQ = np.array([Q[n + 1], A[n] * (Q[n + 1] - Q[n]) / ch['s'][n]])
        mc = -(l @ WQ) / (l @ WP)
        rk.append('%.2e' % (abs(mk - msa) / Rad)); rc.append('%.2e' % (abs(mc - msa) / Rad))
    say('[K] r=%d  kappa-matched |m-m_sa|/radius at n=1e3,1e4,1e5,1e6: %s ; chart-matched: %s' % (r, ' '.join(rk), ' '.join(rc)))

# ---------------------------------------------------------------- [C]
say('=== [C] Cesaro means of the chain-0 e_0 Weyl values (z=i) ===')
S = sol[(1j, 0)]; Rad = 1 / (2 * S['PP'])
mth = np.array([-cross(S['q'], e(t)) / cross(S['p'], e(t)) for t in np.linspace(0, math.pi, 20001)[:-1]])
circ = mth.mean()
cen_true = None
ns = np.arange(1000, 1_000_000); gall = -S['Q'][ns + 1] / S['P'][ns + 1]
for Mn in (10**4, 10**5, 10**6 - 1000):
    say('[C] mean over n in [1e3,%d): |Cesaro - circle average|/radius = %.3e' % (Mn, abs(gall[:Mn - 1000].mean() - circ) / Rad))
# distance of the circle average from the circle: circle centre by least squares
X = np.c_[2 * mth.real, 2 * mth.imag, np.ones(len(mth))]; sol_ = np.linalg.lstsq(X, mth.real**2 + mth.imag**2, rcond=None)[0]
cen = sol_[0] + 1j * sol_[1]; rad_fit = math.sqrt(sol_[2] + abs(cen)**2)
say('[C] fitted circle radius %.5e (formula %.5e); |circle average - centre|/radius = %.4f (<1: strictly inside)' % (rad_fit, Rad, abs(circ - cen) / rad_fit))

# ---------------------------------------------------------------- [D]
say('=== [D] theta\'(mu) = ||P(mu)||^2/(w_* rho(mu)^2) (chain 0, lambda=1) ===')
A, B, ch = chains[0]['A'], chains[0]['B'], chains[0]['ch']
Ash = A[:400_000]; Bsh = B[:400_000]; chs = chart(Ash, Bsh, kappa, 10)
for mu in (-20.0, 0.0, 5.5, 20.0):
    h = 1e-4; ang = []
    for mm in (mu - h, mu + h):
        Pm = csolve(Ash, Bsh, mm, 1.0, (mm - Bsh[0]) / Ash[0]); pm = rich(chs, Pm, Ash, 80_000).real
        ang.append(math.atan2(pm[1], pm[0]))
    Pm = csolve(Ash, Bsh, mu, 1.0, (mu - Bsh[0]) / Ash[0]); pm = rich(chs, Pm, Ash, 80_000).real
    nrm = float(np.sum(np.abs(Pm[:390_000])**2))
    dth = ((ang[1] - ang[0] + math.pi) % (2 * math.pi) - math.pi) / (2 * h)
    say('[D] mu=%6.1f  theta\'=%.6e  ||P||^2_{<3.9e5}/(w_* rho^2)=%.6e  ratio=%.4f' % (mu, dth, nrm / (wst * (pm @ pm)), dth / (nrm / (wst * (pm @ pm)))))

# ---------------------------------------------------------------- [E]
say('=== [E] equidistribution of phi_N = sqrt(kappa N/2) + pi/2 mod pi ===')
for Mn in (10**4, 10**5, 10**6):
    Ns = np.arange(1, Mn + 1); ph = (np.sqrt(kappa * Ns / 2) + math.pi / 2) % math.pi
    hist = np.histogram(ph, bins=8, range=(0, math.pi))[0] / Mn
    say('[E] M=%7d  max_bin |freq - 1/8| = %.2e   x M^{1/2} = %.3f' % (Mn, np.abs(hist - 1 / 8).max(), np.abs(hist - 1 / 8).max() * Mn**0.5))

# ---------------------------------------------------------------- [L]
say('=== [L] limit-point example: a_m = alpha_m(1/2) + (-1)^m sqrt(m), lambda=0.3 (C_pi^2=1 > 2 pi lambda^2) ===')
lamL = 0.3; JL = 70_000; ML = 2 * JL + 8
mm = np.arange(ML, dtype=float); aL = np.sqrt((mm + 1) * (mm + 0.5)) + (-1.0)**mm * np.sqrt(mm)
for r in (0, 1):
    A, B = chain_coeffs(aL, lamL, r, JL)
    P = csolve(A, B, 1j, 1.0, (1j - B[0]) / A[0]); Q = csolve(A, B, 1j, 0.0, 1.0 / A[0])
    gs = {n: -Q[n + 1] / P[n + 1] for n in (500, 1000, 2000, 4000, 8000, 16000, 32000)}
    say('[L] r=%d  |g_n - g_{2n}|: %s' % (r, ' '.join('%d:%.2e' % (n, abs(gs[n] - gs[2 * n])) for n in (500, 1000, 2000, 4000, 8000, 16000))))
say('[S][G][A][J][W][T][K][C][D][E][L] done')
