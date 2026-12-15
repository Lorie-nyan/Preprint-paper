#!/usr/bin/env python3
"""Evidence script for the local sub-claim O3-LC-BOUNDARY-DATA (proof file
proofs/route-c-o3-lc-boundary-data.md).  NUMERICAL / SYMBOLIC CROSS-CHECKS ONLY:
no conclusion of the proof file rests on this script.

Groups (labels as in section 9 of the proof file):
 [S] sympy: Laguerre identities derived from the generating function, the
     ladder (x d/dx + sigma) phi_m = a_m phi_{m+1} - a_{m-1} phi_{m-1}, the
     oscillator H_sigma phi_m = 4 pi (2m+sigma) phi_m, the operator identity
     W0_sigma = lam^2 H_sigma - S_sigma^2 - sigma^2, the J-recursion behind
     (16), the j_nu recurrence and Poisson integral, the Cayley/Lagrangian
     algebra of Theorem D2, the determinant identity behind w_*, the Green
     kernel rows, and the expansion of the explicit archimedean chart.
 [H] mpmath quadrature: Weber integral and Hankel-Laguerre identity
     H_sigma phi_m = (-1)^m phi_m.
 [W] windowed-Gram test of the Wronskian constant w_* = 2 sqrt(kappa k_inf)
     on archimedean, multi-line and staggered chains.
 [Z] z-independence of the asymptotic phase.
 [C] explicit archimedean chart Lambda_j = Mtilde_j(0): amplitude product,
     Theta_n - sqrt(kappa n), Pluecker identity on seeded reference solutions.
 [Q] sigma=1/2, lambda=sqrt(2): boundary parameter of CM22's W_sa (via
     O1's boundary vector) and the quantisation condition at the five CM22
     eigenvalues of A-CM22-EIGVEC-IS-POLYSOL (NUM inputs) versus generic mu.
 [B] P=empty, (lambda,sigma) in {(1,.3),(1,2),(1,.5),(.7,.3),(.7,1),(1.5,2),(1.5,3.7)}:
     boundary vectors b_sigma^{(r)}: two-term recursion (16) versus quadrature
     (sigma=1/2 against O1 (11)), boundary values in the explicit chart, the
     canonical-phase parameter versus (2 sigma+1) pi/4 (Conjecture 6.2).
Run:  python3 -I route-c-o3-lcbd-check.py > route-c-o3-lcbd-check.out.txt
(double precision for chains; about 3-5 minutes)."""
import math, sys, time, random
import numpy as np
import sympy as sp
import mpmath as mp

T0 = time.time()
def say(*a):
    print(*a); sys.stdout.flush()

# ---------------------------------------------------------------- [S]
say('=== [S] symbolic identities (sympy) ===')
u, t, x, y, Y, lam_s, sig_s = sp.symbols('u t x y Y lambda sigma', positive=True)
nu = sp.Symbol('nu')
# S1 Laguerre polynomials from the generating function G=(1-t)^(-nu-1) exp(-u t/(1-t))
G = (1 - t)**(-nu - 1) * sp.exp(-u * t / (1 - t))
ser = sp.series(G, t, 0, 8).removeO()
Lgen = [sp.expand(sp.simplify(ser.coeff(t, m))) for m in range(8)]
ok_explicit = all(sp.simplify(Lgen[m] - sum(sp.binomial(m + nu, m - k) * (-u)**k / sp.factorial(k) for k in range(m + 1)).rewrite(sp.gamma)) == 0
                  for m in range(6))
ok_audit_one = all(sp.simplify((m + 1) * Lgen[m + 1] - (2 * m + nu + 1 - u) * Lgen[m] + (m + nu) * Lgen[m - 1]) == 0 for m in range(1, 6))
ok_audit_two = all(sp.simplify(u * sp.diff(Lgen[m], u) - m * Lgen[m] + (m + nu) * Lgen[m - 1]) == 0 for m in range(1, 7))
ok_ODE = all(sp.simplify(u * sp.diff(Lgen[m], u, 2) + (nu + 1 - u) * sp.diff(Lgen[m], u) + m * Lgen[m]) == 0 for m in range(7))
say('S1 generating function -> explicit formula %s, (audit_one) %s, (audit_two) %s, Laguerre ODE %s' % (ok_explicit, ok_audit_one, ok_audit_two, ok_ODE))
# orthogonality from generating functions:  int G(u,s)G(u,t)u^nu e^{-u} du = Gamma(nu+1)(1-st)^(-nu-1)
s_ = sp.Symbol('s')
c_exp = sp.simplify(1 + s_ / (1 - s_) + t / (1 - t) - (1 - s_ * t) / ((1 - s_) * (1 - t)))
say('S1 exponent identity 1+s/(1-s)+t/(1-t)=(1-st)/((1-s)(1-t)): %s' % (c_exp == 0))
# S2/S3 ladder and oscillator for F_m(x)=L_m^{(sigma-1)}(2 pi x^2) e^{-pi x^2}
def Fm(m):
    if m < 0: return sp.Integer(0)
    return sp.assoc_laguerre(m, sig_s - 1, 2 * sp.pi * x**2) * sp.exp(-sp.pi * x**2)
ok_ladder = all(sp.simplify(x * sp.diff(Fm(m), x) + sig_s * Fm(m) - (m + 1) * Fm(m + 1) + (m + sig_s - 1) * Fm(m - 1)) == 0 for m in range(0, 6))
Hs = lambda f: -x**(1 - 2 * sig_s) * sp.diff(x**(2 * sig_s - 1) * sp.diff(f, x), x) + 4 * sp.pi**2 * x**2 * f
ok_osc = all(sp.simplify(Hs(Fm(m)) - 4 * sp.pi * (2 * m + sig_s) * Fm(m)) == 0 for m in range(0, 6))
mm = sp.Symbol('m', positive=True)
cm2 = lambda k: sp.factorial(k) / sp.gamma(k + sig_s)   # c_m^2 up to an m-independent factor
r_up = sp.simplify(sp.gammasimp(((mm + 1)**2 * cm2(mm) / cm2(mm + 1)) - (mm + 1) * (mm + sig_s)))
r_dn = sp.simplify(sp.gammasimp(((mm + sig_s - 1)**2 * cm2(mm) / cm2(mm - 1)) - mm * (mm + sig_s - 1)))
say('S2 unnormalised ladder (x d + sigma)F_m=(m+1)F_{m+1}-(m+sigma-1)F_{m-1} (m<=5): %s; normalisation gives a_m^2=(m+1)(m+sigma): %s, a_{m-1}^2=m(m+sigma-1): %s'
    % (ok_ladder, r_up == 0, r_dn == 0))
say('S3 H_sigma F_m = 4 pi (2m+sigma) F_m (m<=5): %s' % ok_osc)
# S4 operator identity  W0 = lam^2 H - S^2 - sigma^2 ,  S = -i(x d + sigma)
f = sp.Function('f')(x)
W0 = -x**(1 - 2 * sig_s) * sp.diff(x**(2 * sig_s - 1) * (lam_s**2 - x**2) * sp.diff(f, x), x) + (2 * sp.pi * lam_s)**2 * x**2 * f
D = lambda g: x * sp.diff(g, x) + sig_s * g
rhs = lam_s**2 * Hs(f) + D(D(f)) - sig_s**2 * f   # -S^2 = (x d+sigma)^2
say('S4 W0_sigma = lam^2 H_sigma - S_sigma^2 - sigma^2 on C^2 functions: %s' % (sp.simplify(sp.expand(W0 - rhs)) == 0))
# S5 J-recursion: Y^nu e^{-Y/2}(m L_m + (m+nu) L_{m-1}) = d/dY[ 2 Y^{nu+1} e^{-Y/2} L_{m-1}^{(nu+1)}(Y) ]
okJ = True
for m in range(1, 7):
    lhs = Y**nu * sp.exp(-Y / 2) * (m * sp.assoc_laguerre(m, nu, Y) + (m + nu) * sp.assoc_laguerre(m - 1, nu, Y))
    rr = sp.diff(2 * Y**(nu + 1) * sp.exp(-Y / 2) * sp.assoc_laguerre(m - 1, nu + 1, Y), Y)
    okJ = okJ and sp.simplify(sp.expand(sp.powsimp(lhs - rr, force=True))) == 0
say('S5 derivative form of the boundary-vector recursion (m<=6): %s' % okJ)
# S6 j_nu recurrence (series coefficients) and Poisson integral (numeric)
n_ = sp.Symbol('n', integer=True, nonnegative=True)
coef = lambda nn, NU: (-1)**nn / (sp.factorial(nn) * sp.gamma(nn + NU + 1) * 2**(2 * nn))
okj = all(sp.simplify(sp.gammasimp((nu + 1) * coef(k, nu + 1) + k * coef(k, nu + 1) - coef(k, nu))) == 0 for k in range(0, 8))
say('S6 j_nu = (nu+1) j_{nu+1} + (t/2) j_{nu+1}\' coefficientwise (k<8): %s' % okj)
mp.mp.dps = 30
def jnu(NU, tt):
    tt = mp.mpf(tt)
    if tt == 0: return 1 / mp.gamma(NU + 1)
    return mp.besselj(NU, tt) / (tt / 2)**NU
errP = 0
for NU in (0.3, 1.5):
    for tt in (0.7, 3.1, 11.0):
        P = mp.quad(lambda s: (1 - s * s)**(NU - 0.5) * mp.cos(tt * s), [-1, 1]) / (mp.sqrt(mp.pi) * mp.gamma(NU + 0.5))
        errP = max(errP, abs(P - jnu(NU, tt)))
errR = 0
for NU in (-0.7, -0.5):
    for tt in (0.9, 4.2):
        dj = mp.diff(lambda q: jnu(NU + 1, q), tt)
        errR = max(errR, abs(jnu(NU, tt) - (NU + 1) * jnu(NU + 1, tt) - tt / 2 * dj))
say('S6 Poisson integral for nu in {0.3,1.5}: max err %.1e; recurrence at nu in {-0.7,-0.5}: max err %.1e' % (errP, errR))
# S7 Cayley / Lagrangian algebra and the determinant identity behind w_*
rng = np.random.default_rng(20261009)
err_cay = 0; err_iso = 0
for _ in range(200):
    a = rng.normal(size=2) + 1j * rng.normal(size=2); b = rng.normal(size=2) + 1j * rng.normal(size=2)
    a2 = rng.normal(size=2) + 1j * rng.normal(size=2); b2 = rng.normal(size=2) + 1j * rng.normal(size=2)
    w = 2.7
    om = w * (np.vdot(a2, b) - np.vdot(b2, a))            # w(<b,a'> - <a,b'>), <x,y>=sum x conj(y)
    p, q = b + 1j * a, b - 1j * a; p2, q2 = b2 + 1j * a2, b2 - 1j * a2
    err_cay = max(err_cay, abs((np.vdot(p2, p) - np.vdot(q2, q)) - (-2j * om / w)))
    # random U in U(2): L_U={x: q=Up} is isotropic
    Z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); Uq, _ = np.linalg.qr(Z)
    pp = rng.normal(size=2) + 1j * rng.normal(size=2); pp2 = rng.normal(size=2) + 1j * rng.normal(size=2)
    qq, qq2 = Uq @ pp, Uq @ pp2
    aa, bb = (pp - qq) / 2j, (pp + qq) / 2; aa2, bb2 = (pp2 - qq2) / 2j, (pp2 + qq2) / 2
    err_iso = max(err_iso, abs(np.vdot(aa2, bb) - np.vdot(bb2, aa)))
th = sp.Symbol('theta', real=True)
cay = sp.simplify(((sp.sin(th) - sp.I * sp.cos(th)) + sp.exp(2 * sp.I * th) * (sp.sin(th) + sp.I * sp.cos(th))).rewrite(sp.exp))
cay_num = max(abs((math.sin(q) - 1j * math.cos(q)) / (math.sin(q) + 1j * math.cos(q)) + np.exp(2j * q)) for q in rng.uniform(0, math.pi, 50))
A1, B1, A2, B2, pinf = sp.symbols('A1 B1 A2 B2 p', real=True)
yp = lambda A, B: (A - sp.I * B) / (2 * pinf); ym = lambda A, B: (A + sp.I * B) / (2 * pinf)
detY = sp.simplify(yp(A1, B1) * ym(A2, B2) - ym(A1, B1) * yp(A2, B2) - sp.I * (A1 * B2 - B1 * A2) / (2 * pinf**2))
kap, kin = sp.symbols('kappa k', positive=True)
wst = sp.simplify(2 * sp.sqrt(kap) * pinf**2 * (-2 * sp.I * sp.sqrt(kin)) * sp.I * (A1 * B2 - B1 * A2) / (2 * pinf**2) - 2 * sp.sqrt(kap * kin) * (A1 * B2 - B1 * A2))
say('S7 <p,p\'>-<q,q\'> = -2i omega/w (200 random): max err %.1e; isotropy of L_U (200 random U): max err %.1e; (cos,sin)->q/p=-e^{2i theta}: sympy %s, 50 random theta max err %.1e; det[y^u|y^v]=i(AB\'-BA\')/(2p^2): %s; limit constant = 2 sqrt(kappa k): %s'
    % (err_cay, err_iso, cay == 0, cay_num, detY == 0, wst == 0))
# S8 Green kernel rows on a random finite chain
def green_rows_check():
    rngl = np.random.default_rng(7); n = 24
    Aj = rng.uniform(0.5, 2.0, n + 2); Bj = rng.normal(size=n + 2); z = 0.3 + 0.7j
    def sol(theorem_zero, theorem_one):
        uu = np.zeros(n + 2, dtype=complex); uu[0], uu[1] = theorem_zero, theorem_one
        for j in range(1, n + 1): uu[j + 1] = ((z - Bj[j]) * uu[j] - Aj[j - 1] * uu[j - 1]) / Aj[j]
        return uu
    ph = sol(1.0, (z - Bj[0]) / Aj[0]); ps = sol(0.4 - 0.2j, 1.3 + 0.5j)
    Wc = Aj[0] * (ph[0] * ps[1] - ph[1] * ps[0])
    fvec = np.zeros(n + 2, dtype=complex); fvec[:12] = rngl.normal(size=12) + 1j * rngl.normal(size=12)
    g = np.zeros(n + 2, dtype=complex)
    for j in range(n + 1):
        g[j] = (ps[j] * np.sum(ph[:j + 1] * fvec[:j + 1]) + ph[j] * np.sum(ps[j + 1:n + 2] * fvec[j + 1:n + 2])) / Wc
    res = [abs((Bj[0] - z) * g[0] + Aj[0] * g[1] - fvec[0]) / (abs((Bj[0] - z) * g[0]) + abs(Aj[0] * g[1]) + 1)]
    for j in range(1, n - 1):
        res.append(abs(Aj[j - 1] * g[j - 1] + (Bj[j] - z) * g[j] + Aj[j] * g[j + 1] - fvec[j]) / (abs(Aj[j - 1] * g[j - 1]) + abs((Bj[j] - z) * g[j]) + abs(Aj[j] * g[j + 1]) + 1))
    return max(res)
say('S8 Green kernel G(j,k)=P_min psi_max / W solves (J-z)g=f on rows 0..n-2 of a random chain: max relative residual %.1e' % green_rows_check())
# S9 explicit archimedean chart: 4 det - tr^2 = kappa/j + O(j^-2), arg = eps_j + O(j^-3/2)
h = sp.Symbol('h', positive=True)   # h = 1/j
okS9 = True
for r in (0, 1):
    jj = 1 / h; m = 2 * jj + r
    al = lambda mm_: sp.sqrt((mm_ + 1) * (mm_ + sig_s))
    rho2 = kap / 2; cc = sp.Symbol('c')
    A = al(m) * al(m + 1); Am1 = al(m - 2) * al(m - 1)
    Bv = rho2 * m + cc - al(m)**2 - al(m - 1)**2
    Q = Bv + A + Am1
    s_j = 2 * sp.sqrt(kap) * jj**sp.Rational(3, 2); s_jm1 = 2 * sp.sqrt(kap) * (jj - 1)**sp.Rational(3, 2)
    tr = 1 - Q / A + s_jm1 / s_j; det = (1 - h)**sp.Rational(3, 2)
    e = sp.series(4 * det - tr**2, h, 0, 2).removeO()
    okS9 = okS9 and sp.simplify(e - kap * h) == 0
say('S9 explicit chart, arbitrary sigma, r=0,1: 4 det - tr^2 = kappa/j + O(j^-2): %s' % okS9)
say('[S] done')

# ---------------------------------------------------------------- [H]
say('=== [H] Weber integral and Hankel-Laguerre identity (mpmath quadrature) ===')
mp.mp.dps = 25
def hank(fun, sig, yy):
    return 2 * mp.pi**sig * mp.quad(lambda xx: fun(xx) * jnu(sig - 1, 2 * mp.pi * xx * yy) * xx**(2 * sig - 1), [0, 1, 2, 4, mp.inf])
def phi_mp(m, sig, xx):
    c = mp.sqrt(4 * mp.pi * (2 * mp.pi)**(sig - 1) * mp.factorial(m) / mp.gamma(m + sig))
    return c * mp.laguerre(m, sig - 1, 2 * mp.pi * xx * xx) * mp.exp(-mp.pi * xx * xx)
errW = 0
for sig in (0.3, 2.0):
    for sv in (0.6, 1.7):
        for yy in (0.25, 0.9):
            errW = max(errW, abs(hank(lambda xx: mp.exp(-mp.pi * sv * xx * xx), sig, yy) - sv**(-sig) * mp.exp(-mp.pi * yy * yy / sv)))
errH = 0; errO = 0
for sig in (0.3, 2.0):
    for m in range(0, 5):
        for yy in (0.3, 0.8, 1.7):
            errH = max(errH, abs(hank(lambda xx: phi_mp(m, sig, xx), sig, yy) - (-1)**m * phi_mp(m, sig, yy)))
    for m in range(4):
        for k in range(4):
            v = mp.quad(lambda xx: phi_mp(m, sig, xx) * phi_mp(k, sig, xx) * xx**(2 * sig - 1), [0, 1, 3, mp.inf])
            errO = max(errO, abs(v - (1 if m == k else 0)))
say('H Weber: H_sigma[e^{-pi s x^2}] = s^{-sigma} e^{-pi y^2/s} (sigma in {0.3,2}): max err %.1e' % errW)
say('H Hankel-Laguerre: H_sigma phi_m = (-1)^m phi_m (sigma in {0.3,2}, m<=4, 3 points): max err %.1e; orthonormality of phi_m (m,k<=3): max err %.1e' % (errH, errO))
say('[H] done')

# ---------------------------------------------------------------- chain machinery
def alpha(M, s):
    m = np.arange(M, dtype=float); return np.sqrt((m + 1) * (m + s))
def lines(M, spec):
    m = np.arange(M, dtype=float); d = np.zeros_like(m)
    for C, Om, phs in spec: d += C * np.sqrt(m) * np.cos(Om * m + phs)
    return d
def chain_coeffs(a, lam, r, J):
    rho2 = 8 * math.pi * lam**2; c = 2 * math.pi * lam**2 - 0.25
    j = np.arange(0, J); m = 2 * j + r
    A = a[m] * a[m + 1]
    am1 = np.where(m >= 1, a[np.maximum(m - 1, 0)], 0.0)
    B = rho2 * m + c - a[m]**2 - am1**2
    return A, B
def solve(A, B, z, theorem_zero, theorem_one, start=0):
    n = len(A); uu = np.zeros(n); uu[start] = theorem_zero; uu[start + 1] = theorem_one
    Al = A.tolist(); Bl = B.tolist(); x0, x1 = float(theorem_zero), float(theorem_one)
    for j in range(start + 1, n - 1):
        x2 = ((z - Bl[j]) * x1 - Al[j - 1] * x0) / Al[j]; uu[j + 1] = x2; x0, x1 = x1, x2
    return uu
def polysol(A, B, z): return solve(A, B, z, 1.0, (z - B[0]) / A[0])
def Wr(A, u_, v_): return A[:-1] * (u_[:-1] * v_[1:] - u_[1:] * v_[:-1])
def chart(A, B, kappa, j1):
    J = len(A); j = np.arange(J, dtype=float)
    Q = np.zeros(J); Q[1:] = B[1:] + A[1:] + A[:-1]; Q[0] = B[0] + A[0]
    s = 2 * math.sqrt(kappa) * j**1.5; sm1 = np.zeros(J); sm1[1:] = s[:-1]; ss = np.where(s > 0, s, 1.0)
    M11 = 1 - Q / A; M12 = sm1 / A; M21 = -Q / ss; M22 = sm1 / ss
    tr = M11 + M22; det = M11 * M22 - M12 * M21; disc = tr**2 - 4 * det
    assert np.all(disc[j1:] < 0)
    with np.errstate(invalid='ignore'):
        lp = tr / 2 + 1j * np.sqrt(-disc) / 2
    lp[:j1] = 1.0
    vp2 = (lp - M11) / np.where(M12 != 0, M12, 1.0)
    Th = np.zeros(J); Th[j1 + 1:] = np.cumsum(np.angle(lp[j1:-1]))
    LA = np.zeros(J); LA[j1 + 1:] = np.cumsum(np.log(np.abs(lp[j1:-1])))
    return dict(s=s, vp2=vp2, Th=Th, LA=LA, j1=j1, det=det)
def ychart(ch, uu, A, n):
    s = ch['s']; xx = uu[n]; w2 = A[n - 1] * (uu[n] - uu[n - 1]) / s[n - 1]
    V = np.array([[1, 1], [ch['vp2'][n], np.conj(ch['vp2'][n])]])
    zz = np.linalg.solve(V, np.array([xx, w2], dtype=complex))
    Phi = np.exp(ch['LA'][n]) * np.exp(1j * ch['Th'][n])
    return np.array([zz[0] / Phi, zz[1] / np.conj(Phi)])
def bvals(ch, uu, A, n):
    p_inf = (ch['j1'] - 1)**0.75
    yv = ychart(ch, uu, A, n)
    return np.array([p_inf * (yv[0] + yv[1]), 1j * p_inf * (yv[0] - yv[1])]).real
def rich_b(ch, uu, A, n0): return 2 * bvals(ch, uu, A, 4 * n0) - bvals(ch, uu, A, n0)
def avg(arr, n, L=2000): return arr[n - L:n + L].mean()
def rich_w(arr, n0): return 2 * avg(arr, 4 * n0) - avg(arr, n0)
def seeded_ref(A, B, ch, js, yvec):
    N = len(A); p_inf = (ch['j1'] - 1)**0.75
    Phi = np.exp(ch['LA'][js]) * np.exp(1j * ch['Th'][js])
    V = np.array([[1, 1], [ch['vp2'][js], np.conj(ch['vp2'][js])]])
    Wv = (V @ np.array([Phi * yvec[0], np.conj(Phi) * yvec[1]])).real / p_inf
    u_js = Wv[0]; u_jsm1 = u_js - Wv[1] * ch['s'][js - 1] / A[js - 1]
    return solve(A, B, 0.0, u_jsm1, u_js, start=js - 1)
OM = lambda g: 4 * math.atan(g) - math.pi

# ---------------------------------------------------------------- [W] and [Z]
say('=== [W] Wronskian constant w_* = 2 sqrt(kappa k_inf) (windowed Gram) and [Z] z-independence of the phase ===')
cases = [('archimedean sigma=1/2, lam=1', 0.5, 1.0, []),
         ('archimedean sigma=2, lam=0.7', 2.0, 0.7, []),
         ('{2,3}-type four lines, sigma=1/2, lam=0.6', 0.5, 0.6, [(0.570, OM(2), 0.3), (0.280, OM(3), 1.7), (0.267, OM(6), -0.9), (0.265, OM(1.5), 2.4)]),
         ('staggered C_pi=1 + Omega_2 (C=2), sigma=1/2, lam=1', 0.5, 1.0, [(1.0, math.pi, 0.0), (2.0, OM(2), 0.3)])]
NW = 10**6 + 10
for name, sig, lam, spec in cases:
    M = 2 * NW + 8
    a = alpha(M, sig) + lines(M, spec); m0 = int(4 * (sum(abs(C) for C, _, _ in spec) + 0.5)**2) + 8
    a[:m0] = alpha(M, sig)[:m0]
    kappa = 16 * math.pi * lam**2
    Cpi = sum(C * math.cos(phs) for C, Om, phs in spec if abs(Om - math.pi) < 1e-12)
    kinf = 1 - 8 * Cpi**2 / kappa; wstar = 2 * math.sqrt(kappa * kinf)
    for r in (0, 1):
        A, B = chain_coeffs(a, lam, r, NW)
        theorem_one = solve(A, B, 0.0, 1.0, 0.3); v1 = solve(A, B, 0.0, 0.2, -0.7)
        Wuv = Wr(A, theorem_one, v1)
        jj = np.arange(len(theorem_one), dtype=float); out = []
        for Jw in (10**4, 10**5, 9 * 10**5):
            L = min(Jw // 3, 40000); wv = np.hanning(2 * L + 1); wv /= wv.sum(); sl = slice(Jw - L, Jw + L + 1)
            sc = jj[sl]**1.5
            Gm = 2 * np.array([[np.dot(wv, sc * theorem_one[sl] * theorem_one[sl]), np.dot(wv, sc * theorem_one[sl] * v1[sl])], [np.dot(wv, sc * theorem_one[sl] * v1[sl]), np.dot(wv, sc * v1[sl] * v1[sl])]])
            out.append(abs(Wuv[Jw]) / math.sqrt(np.linalg.det(Gm)))
        say('[W] %-48s r=%d  W(u,v) spread %.1e;  |W|/sqrt(det G) at 1e4,1e5,9e5: %s ; predicted w_*=%.6f (k_inf=%.4f)'
            % (name, r, np.ptp(Wuv[1:]) / abs(Wuv[1]), ', '.join('%.5f' % q for q in out), wstar, kinf))
        p = solve(A, B, 0.0, 1.0, 0.3); b1 = solve(A, B, 7.5, 1.0, 0.0); b2 = solve(A, B, 7.5, 0.0, 1.0)
        Nn = len(A) - 2; tt_ = -Wr(A, p, b1)[Nn - 1] / Wr(A, p, b2)[Nn - 1]; v = b1 + tt_ * b2
        sl = slice(8 * 10**5, 9 * 10**5); cfit = np.dot(p[sl], v[sl]) / np.dot(v[sl], v[sl])
        dev = [np.max(np.abs(p[Jw:Jw + 2000] - cfit * v[Jw:Jw + 2000])) / np.max(np.abs(p[Jw:Jw + 2000])) for Jw in (10**4, 10**5, 5 * 10**5)]
        say('[Z] %-48s r=%d  |p(0)-c v(7.5)|/|p(0)| at 1e4,1e5,5e5: %s' % (name, r, ', '.join('%.2e' % q for q in dev)))
say('[W][Z] done')

# ---------------------------------------------------------------- [C] and [Q]
say('=== [C] explicit archimedean chart and [Q] CM22 W_sa (sigma=1/2, lambda=sqrt 2) ===')
def kappa_O1(lam, Mx):
    nmax = 2 * Mx + 2; hh = np.empty(nmax + 1); xi = math.sqrt(2 * math.pi) * lam
    hh[0] = 2**0.25 * math.exp(-math.pi * lam * lam); hh[1] = math.sqrt(2) * xi * hh[0]
    for n in range(1, nmax): hh[n + 1] = math.sqrt(2 / (n + 1)) * xi * hh[n] - math.sqrt(n / (n + 1)) * hh[n - 1]
    I = np.empty(Mx + 1); I[0] = 2**0.25 * math.erf(math.sqrt(math.pi) * lam) / 2
    for m in range(1, Mx + 1): I[m] = math.sqrt((2 * m - 1) / (2 * m)) * I[m - 1] - hh[2 * m - 1] / math.sqrt(2 * math.pi * m)
    return 2 * I
lam = math.sqrt(2); sig = 0.5; kappa = 16 * math.pi * lam**2; wstar = 2 * math.sqrt(kappa)
NQ = 2 * 10**6 + 5; MQ = 2 * NQ + 8; a = alpha(MQ, sig); kap1 = kappa_O1(lam, MQ)
eig = {0: [-39.383383, -152.570089, -278.402747], 1: [-94.281165, -214.007552]}
n0 = NQ // 4 - 3; js = 10**4
for r in (0, 1):
    A, B = chain_coeffs(a, lam, r, NQ); ch = chart(A, B, kappa, 10)
    amp = [math.exp(ch['LA'][n]) * n**0.75 for n in (10**2, 10**4, 10**6)]
    TH = [ch['Th'][n] - math.sqrt(kappa * n) for n in (10**3, 10**4, 10**5, 10**6)]
    Thinf = 2 * (ch['Th'][4 * n0] - math.sqrt(kappa * 4 * n0)) - (ch['Th'][n0] - math.sqrt(kappa * n0))
    say('[C] r=%d  p_n n^{3/4} at 1e2,1e4,1e6: %s (limit (j_*-1)^{3/4}=%.6f);  Theta_n - sqrt(kappa n) at 1e3..1e6: %s; Richardson Theta_inf=%.6f'
        % (r, ', '.join('%.6f' % q for q in amp), 9**0.75, ', '.join('%.5f' % q for q in TH), Thinf))
    s1 = seeded_ref(A, B, ch, js, np.array([0.5, 0.5])); s2 = seeded_ref(A, B, ch, js, np.array([-0.5j, 0.5j]))
    B1 = rich_b(ch, s1, A, n0); B2 = rich_b(ch, s2, A, n0); W12 = Wr(A, s1, s2)
    say('[C] r=%d  seeded refs: boundary values %s, %s; W(s1,s2)=%.8f (spread %.1e) vs w_* det = %.8f'
        % (r, np.round(B1, 6), np.round(B2, 6), W12[js + 5], np.ptp(W12[js:]), wstar * (B1[0] * B2[1] - B1[1] * B2[0])))
    kr = kap1[2 * np.arange(NQ) + r]
    L1 = rich_w(Wr(A, kr, s1), n0); L2 = rich_w(Wr(A, kr, s2), n0)
    Mx = wstar * np.array([[B1[1], -B1[0]], [B2[1], -B2[0]]]); Ak, Bk = np.linalg.solve(Mx, np.array([L1, L2]))
    th_sa = math.atan2(Bk, Ak) % math.pi
    say('[Q] r=%d  boundary values of O1 kappa^(r) (explicit chart): (%.6f, %.6f), |.|=%.6f (pi^{-3/4}/2=%.6f); theta_sa=%.6f; canonical-phase parameter theta_sa - Theta_inf mod pi = %.6f (pi/2=%.6f)'
        % (r, Ak, Bk, math.hypot(Ak, Bk), math.pi**-0.75 / 2, th_sa, (th_sa - Thinf) % math.pi, math.pi / 2))
    for mu in eig[r] + [-60.0, -200.0, -500.0]:
        p = polysol(A, B, mu); BP = rich_b(ch, p, A, n0); thp = math.atan2(BP[1], BP[0]) % math.pi
        Wpk = Wr(A, p, kr); scale = wstar * math.hypot(*BP) * math.hypot(Ak, Bk)
        dth = ((thp - th_sa + math.pi / 2) % math.pi) - math.pi / 2
        say('[Q]   mu=%12.6f  theta(P(mu))=%.6f  diff to theta_sa (mod pi) %+.2e;  W_n(P,kappa)/scale at n0,4n0: %+.2e, %+.2e, Richardson %+.2e'
            % (mu, thp, dth, avg(Wpk, n0) / scale, avg(Wpk, 4 * n0) / scale, rich_w(Wpk, n0) / scale))
say('[C][Q] done')

# ---------------------------------------------------------------- [B]
say('=== [B] boundary vectors b_sigma^{(r)} for P=empty, general sigma and lambda ===')
def kappa_sigma(lam, sig, Mx):
    Yv = 2 * math.pi * lam * lam
    ell = np.empty(Mx + 1); ell[0] = Yv**(sig / 2) * math.exp(-Yv / 2) / math.sqrt(math.gamma(sig + 1))
    ell[1] = (sig + 1 - Yv) * ell[0] / math.sqrt(1 + sig)
    for n in range(1, Mx): ell[n + 1] = ((2 * n + sig + 1 - Yv) * ell[n] - math.sqrt(n * (n + sig)) * ell[n - 1]) / math.sqrt((n + 1) * (n + 1 + sig))
    J0 = float(2**sig * mp.gammainc(sig, 0, Yv / 2))
    d = np.empty(Mx + 1); d[0] = J0 / math.sqrt(math.gamma(sig))
    for m in range(1, Mx + 1): d[m] = -math.sqrt((m + sig - 1) / m) * d[m - 1] + 2 / math.sqrt(m) * Yv**(sig / 2) * ell[m - 1]
    return math.sqrt((2 * math.pi)**(1 - sig) / (4 * math.pi)) * d
mp.mp.dps = 30
NB = 2 * 10**6 + 5; MB = 2 * NB + 8; n0 = NB // 4 - 3
for lam, sig in ((1.0, 0.3), (1.0, 2.0), (1.0, 0.5), (0.7, 0.3), (0.7, 1.0), (1.5, 2.0), (1.5, 3.7)):
    kappa = 16 * math.pi * lam**2; wstar = 2 * math.sqrt(kappa)
    ks = kappa_sigma(lam, sig, MB)
    errq = max(abs(ks[m] - float(mp.quad(lambda xx: phi_mp(m, sig, xx) * xx**(2 * sig - 1), [0, lam]))) for m in (0, 1, 2, 7, 30))
    extra = ''
    if sig == 0.5:
        kO1 = kappa_O1(lam, 2100); mm_ = np.arange(0, 2001)
        extra = '; sigma=1/2 vs O1 (11): max|frak k_m - (-1)^m kappa_m/sqrt2| (m<=2000) = %.1e' % np.max(np.abs(ks[mm_] - (-1.0)**mm_ * kO1[mm_] / math.sqrt(2)))
    say('[B] lambda=%.1f sigma=%.1f  recursion vs quadrature (m in {0,1,2,7,30}): max err %.1e%s' % (lam, sig, errq, extra))
    a = alpha(MB, sig)
    for r in (0, 1):
        A, B = chain_coeffs(a, lam, r, NB); ch = chart(A, B, kappa, 10)
        s1 = seeded_ref(A, B, ch, js, np.array([0.5, 0.5])); s2 = seeded_ref(A, B, ch, js, np.array([-0.5j, 0.5j]))
        B1 = rich_b(ch, s1, A, n0); B2 = rich_b(ch, s2, A, n0)
        kr = ks[2 * np.arange(NB) + r]
        L1 = rich_w(Wr(A, kr, s1), n0); L2 = rich_w(Wr(A, kr, s2), n0)
        Mx = wstar * np.array([[B1[1], -B1[0]], [B2[1], -B2[0]]]); Ak, Bk = np.linalg.solve(Mx, np.array([L1, L2]))
        Thinf = 2 * (ch['Th'][4 * n0] - math.sqrt(kappa * 4 * n0)) - (ch['Th'][n0] - math.sqrt(kappa * n0))
        th = math.atan2(Bk, Ak) % math.pi; thcan = (th - Thinf) % math.pi; conj = ((2 * sig + 1) * math.pi / 4) % math.pi
        dcan = ((thcan - conj + math.pi / 2) % math.pi) - math.pi / 2
        say('[B]   r=%d  Pluecker on refs: W=%.7f vs w_* det=%.7f;  boundary values of frak k^{sigma,(r)} (explicit chart): (%.6f, %.6f); |.|=%.6f vs pi^{-3/4} lam^{sigma-1/2}/(2 sqrt2)=%.6f; theta=%.6f; Theta_inf=%.5f; canonical-phase parameter=%.6f vs (2sigma+1)pi/4 mod pi=%.6f (diff %+.1e)'
            % (r, Wr(A, s1, s2)[js + 5], wstar * (B1[0] * B2[1] - B1[1] * B2[0]), Ak, Bk, math.hypot(Ak, Bk), math.pi**-0.75 * lam**(sig - 0.5) / (2 * math.sqrt(2)), th, Thinf, thcan, conj, dcan))
say('[B] done')
say('all groups done (timings are not printed so that the output is reproducible byte for byte)')
