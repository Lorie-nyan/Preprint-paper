#!/usr/bin/env python3
"""Evidence script for the local sub-claim O3-CANONICAL-BOUNDARY-PARAMETER (proof file
proofs/route-c-o3-canonical-boundary-parameter.md).  NUMERICAL / SYMBOLIC CROSS-CHECKS ONLY:
no conclusion of the proof file rests on this script.

Groups (labels as in section 9 of the proof file):
 [S] sympy: Laguerre identities L^(s-1)_m = L^(s)_m - L^(s)_{m-1}, d/du L^(s-1)_m = -L^(s)_{m-1} (symbolic s, m<=6);
     the derivative formula of phi_m (Lemma 4.2); the identity sqrt T - sqrt b - (T-b)/(2 sqrt b) = -(T-b)^2/(2 sqrt b (sqrt T+sqrt b)^2);
     J_{1/2}(w) = sqrt(2/(pi w)) sin w and the Poisson integral at alpha=1/2; (2k)! = 4^k k! Gamma(k+1/2)/sqrt(pi);
     the interpolation identity (1) of Lemma 3.1(a); the algebra (12)(13) of Proposition E; the constants of
     Theorems A, B and Corollary C(ii).
 [R] mpmath: Poisson representation of J_alpha against its power series; the Laplace transform
     int e^{-pt} t^{a/2} J_a(2 sqrt(xt)) dt = x^{a/2} p^{-a-1} e^{-x/p} (real and complex p); the Bessel-integral
     representation of L^(a)_n(x) (Lemma 5.4); Wendel's inequality (Lemma 5.1).
 [B] Lemma 4.1 (integration by parts): kappa^sigma_m against -lambda^{2s-1} phi_m'(lambda)/E_m + R_m (quadrature).
 [J] Lemma 5.2(b): Bessel asymptotics, w^{1/2} J_alpha(w) - sqrt(2/pi) cos(w - alpha pi/2 - pi/4), times w.
 [F] Proposition 5.5 (Fejer-type): normalised Laguerre functions at a fixed point, error times n^{1/2}.
 [K] Theorem A: m^{3/4} kappa^sigma_m against (2 pi)^{-3/4} lambda^{s-1/2} cos(sqrt(8 pi lambda^2 m) - (2s+1)pi/4).
 [A] Theorem B and Lemma 3.1: canonical boundary values of the chain vectors kappa^{sigma,(r)} by two routes
     (Wronskians with the z=0 solutions; least-squares fit of the asymptotics), against pi^{-3/4} lambda^{s-1/2}/(2 sqrt 2)
     and the angle (2s+1)pi/4.
 [P] Proposition E: the exact-inversion Pruefer phase of A-PR-ARCHIMEDEAN Prop 3 against -theta^can.
 [O] Corollary D (interface with O4), sigma=2: the original truncation along sqrt(kappa N_k/2) -> (2s-1)pi/4 mod pi
     against generic N (chain-0 Weyl value versus that of T_sa(sigma)).
Run:  python3 -I route-c-o3-cbp-check.py > route-c-o3-cbp-check.out.txt
(sympy, mpmath, double precision numpy; about 70 seconds)."""
import math, sys
from math import lgamma
import numpy as np
import sympy as sp
import mpmath as mp

def say(*a):
    print(*a); sys.stdout.flush()

# ---------------------------------------------------------------- [S]
say('=== [S] exact algebra ===')
s_, u_, x_ = sp.symbols('s u x', positive=True)
def Lag(m, al, u):  # explicit formula of O3B Lemma 7.1(a), generating function (12)
    return sum(sp.gamma(m + al + 1) / (sp.gamma(m - k + 1) * sp.gamma(k + al + 1)) * (-u)**k / sp.factorial(k) for k in range(m + 1))
ok1 = all(sp.simplify(sp.gammasimp(Lag(m, s_ - 1, u_) - Lag(m, s_, u_) + (Lag(m - 1, s_, u_) if m >= 1 else 0))) == 0 for m in range(0, 7))
ok2 = all(sp.simplify(sp.gammasimp(sp.diff(Lag(m, s_ - 1, u_), u_) + (Lag(m - 1, s_, u_) if m >= 1 else 0))) == 0 for m in range(0, 7))
say('[S1] L^(s-1)_m = L^(s)_m - L^(s)_{m-1} (m<=6, symbolic s):', ok1, '; d/du L^(s-1)_m = -L^(s)_{m-1}:', ok2)
ok3 = True
for m in range(0, 6):
    phi = Lag(m, s_ - 1, 2 * sp.pi * x_**2) * sp.exp(-sp.pi * x_**2)
    tgt = -2 * sp.pi * x_ * sp.exp(-sp.pi * x_**2) * (Lag(m, s_, 2 * sp.pi * x_**2) + (Lag(m - 1, s_, 2 * sp.pi * x_**2) if m >= 1 else 0))
    ok3 = ok3 and sp.simplify(sp.gammasimp(sp.diff(phi, x_) - tgt)) == 0
say('[S2] d/dx[L^(s-1)_m(2 pi x^2) e^{-pi x^2}] = -2 pi x e^{-pi x^2}(L^(s)_m + L^(s)_{m-1})(2 pi x^2) (m<=5):', ok3)
T_, b_ = sp.symbols('T b', positive=True)
say('[S3] sqrt T - sqrt b - (T-b)/(2 sqrt b) = -(T-b)^2/(2 sqrt b (sqrt T + sqrt b)^2):',
    sp.simplify(sp.sqrt(T_) - sp.sqrt(b_) - (T_ - b_) / (2 * sp.sqrt(b_)) + (T_ - b_)**2 / (2 * sp.sqrt(b_) * (sp.sqrt(T_) + sp.sqrt(b_))**2)) == 0)
w_ = sp.symbols('w', positive=True); ss_ = sp.symbols('sv', real=True)
I12 = sp.integrate(sp.exp(sp.I * w_ * ss_), (ss_, -1, 1))
say('[S4] int_{-1}^1 e^{iws} ds = 2 sin(w)/w:', sp.simplify(I12.rewrite(sp.sin) - 2 * sp.sin(w_) / w_) == 0,
    '; J_{1/2}(w) = sqrt(2/(pi w)) sin w:', sp.simplify(sp.besselj(sp.Rational(1, 2), w_).rewrite(sp.sin) - sp.sqrt(2 / (sp.pi * w_)) * sp.sin(w_)) == 0)
say('[S5] (2k)! = 4^k k! Gamma(k+1/2)/sqrt(pi) for k<=12:', all(sp.factorial(2 * k) == sp.simplify(4**k * sp.factorial(k) * sp.gamma(k + sp.Rational(1, 2)) / sp.sqrt(sp.pi)) for k in range(13)))
theorem_zero, theorem_one, c0, c1, t0, t1, An = sp.symbols('theorem_zero theorem_one c0 c1 t0 t1 A_n')
Wr = lambda a0, a1, b0, b1: An * (a0 * b1 - a1 * b0)
lhs6 = Wr(theorem_zero, theorem_one, t0, t1) * c1 - Wr(theorem_zero, theorem_one, c0, c1) * t1 - theorem_one * Wr(c0, c1, t0, t1)
say('[S6] Lemma 3.1(a): W_n(u,psi^s) psi^c_{n+1} - W_n(u,psi^c) psi^s_{n+1} = u_{n+1} W_n(psi^c,psi^s) (u, psi^c, psi^s arbitrary):', sp.expand(lhs6) == 0)
A1, A0 = sp.symbols('A1 A0', positive=True); Qm, mu_, um, um1 = sp.symbols('Q mu u_M u_M1', real=True); sth = sp.symbols('sinth', positive=True)
Bm = Qm - A1 - A0
cth = (mu_ - Bm) / (2 * sp.sqrt(A1 * A0))
ok7a = sp.simplify(1 - cth - (Qm - mu_ - (sp.sqrt(A1) - sp.sqrt(A0))**2) / (2 * sp.sqrt(A1 * A0))) == 0
yM = A1 * (um1 - um)
ok7b = sp.simplify((um * cth - um1) / sth - (-um * (1 - cth) / sth - yM / (A1 * sth))) == 0
say('[S7] Proposition E: 1 - cos theta_M = (Q_M - mu - (sqrt A_M - sqrt A_{M-1})^2)/(2 sqrt(A_M A_{M-1})) with B_M = Q_M - A_M - A_{M-1}:', ok7a,
    '; (u_M cos theta_M - u_{M+1})/sin theta_M = -u_M (1 - cos theta_M)/sin theta_M - y_M/(A_M sin theta_M):', ok7b)
lam_ = sp.symbols('lambda', positive=True)
Yv = 2 * sp.pi * lam_**2
const = lam_**(2 * s_) * sp.sqrt(4 * sp.pi * (2 * sp.pi)**(s_ - 1)) * 2 / sp.sqrt(sp.pi) * Yv**(-s_ / 2 - sp.Rational(1, 4)) / 4
ratio = const / ((2 * sp.pi)**sp.Rational(-3, 4) * lam_**(s_ - sp.Rational(1, 2)))
ok8a = sp.simplify(sp.logcombine(sp.expand_log(sp.log(ratio), force=True), force=True)) == 0
ok8b = sp.simplify((2 * sp.pi)**sp.Rational(-3, 4) * 2**sp.Rational(-3, 4) - sp.pi**sp.Rational(-3, 4) / (2 * sp.sqrt(2))) == 0
ok8c = sp.simplify(-sp.exp(2 * sp.I * (2 * sp.Rational(1, 2) + 1) * sp.pi / 4) - 1) == 0
ok8d = sp.simplify(sp.expand(-sp.exp(sp.I * (2 * s_ + 1) * sp.pi / 2) + sp.I * sp.exp(sp.I * s_ * sp.pi))) == 0
say('[S8] Theorem A constant equals (2 pi)^{-3/4} lambda^{s-1/2}:', ok8a, '; (2 pi)^{-3/4} 2^{-3/4} = pi^{-3/4}/(2 sqrt 2):', ok8b,
    '; -e^{2 i theta_{1/2}} = 1:', ok8c, '; -e^{2 i theta_s} = -i e^{i s pi}:', ok8d)

# ---------------------------------------------------------------- [R]
say('=== [R] classical representations (mpmath, 30 digits) ===')
mp.mp.dps = 30
err = 0
for al in (0.3, 1.6, 3.7):
    for wv in (0.5, 3.0, 12.0):
        P = (wv / 2)**al / (mp.sqrt(mp.pi) * mp.gamma(al + 0.5)) * mp.quad(lambda t: mp.cos(wv * t) * (1 - t * t)**(al - 0.5), [-1, 0, 1])
        err = max(err, abs(P - mp.besselj(al, wv)))
say('[audit_one] Poisson representation versus power series, alpha in {0.3,1.6,3.7}, w in {0.5,3,12}: max err %.1e' % err)
err = 0
for al in (0.3, 1.6):
    for xv in (0.7, 2.5):
        for p in (mp.mpf(1), mp.mpc(0.8, 0.3)):
            lhs = mp.quad(lambda t: mp.exp(-p * t) * t**(al / 2) * mp.besselj(al, 2 * mp.sqrt(xv * t)), [0, 5, 20, 60, mp.inf])
            rhs = xv**(al / 2) * p**(-al - 1) * mp.exp(-xv / p)
            err = max(err, abs(lhs - rhs) / abs(rhs))
say('[audit_two] Laplace transform of t^{a/2} J_a(2 sqrt(xt)), a in {0.3,1.6}, x in {0.7,2.5}, p in {1, 0.8+0.3i}: max rel err %.1e' % err)
err = 0
for al in (0.3, 2.0):
    for xv in (0.7, 2 * math.pi):
        for n in (0, 1, 3, 7):
            I = mp.quad(lambda t: mp.exp(-t) * t**(n + al / 2) * mp.besselj(al, 2 * mp.sqrt(xv * t)), [0, 5, 20, 60, mp.inf])
            rep = mp.exp(xv) * xv**(-al / 2) / mp.factorial(n) * I
            err = max(err, abs(rep - mp.laguerre(n, al, xv)) / max(1, abs(mp.laguerre(n, al, xv))))
say('[audit_three] Lemma 5.4 integral representation of L^(a)_n(x), a in {0.3,2}, x in {0.7,2 pi}, n in {0,1,3,7}: max rel err %.1e' % err)
okw = True
for xv in (0.5, 3.0, 40.0, 1e4):
    for sv in (0.0, 0.3, 0.75, 1.0):
        r = mp.gamma(xv + sv) / (xv**sv * mp.gamma(xv)); lo = (xv / (xv + sv))**(1 - sv)
        okw = okw and (lo - mp.mpf('1e-25') <= r <= 1 + mp.mpf('1e-25'))
say('[audit_four] Wendel: (x/(x+s))^{1-s} <= Gamma(x+s)/(x^s Gamma(x)) <= 1 on a grid:', okw)

# ---------------------------------------------------------------- [B]
say('=== [B] Lemma 4.1: kappa_m = (-lambda^{2s-1} phi_m\'(lambda) + 4 pi^2 int_0^lambda x^{2s+1} phi_m)/E_m ===')
mp.mp.dps = 30
for sig, lam in ((0.5, 1.0), (0.3, 1.0), (2.0, 0.7), (1.6, 1.3)):
    sg = mp.mpf(sig); lm = mp.mpf(lam); Y = 2 * mp.pi * lm**2
    cm = lambda m: mp.sqrt(4 * mp.pi * (2 * mp.pi)**(sg - 1) * mp.factorial(m) / mp.gamma(m + sg))
    phi = lambda m, x: cm(m) * mp.laguerre(m, sg - 1, 2 * mp.pi * x**2) * mp.exp(-mp.pi * x**2)
    mx = 0; rows = []
    for m in (0, 1, 2, 5, 10, 20):
        k = mp.quad(lambda x: phi(m, x) * x**(2 * sg - 1), [0, lm])
        dphi = -2 * mp.pi * lm * cm(m) * mp.exp(-Y / 2) * (mp.laguerre(m, sg, Y) + (mp.laguerre(m - 1, sg, Y) if m >= 1 else 0))
        R = 4 * mp.pi**2 * mp.quad(lambda x: x**(2 * sg + 1) * phi(m, x), [0, lm])
        kB = (-lm**(2 * sg - 1) * dphi + R) / (4 * mp.pi * (2 * m + sg))
        mx = max(mx, abs(k - kB)); rows.append('%d:%.6f' % (m, float(k)))
    say('[B] sigma=%.1f lambda=%.1f  kappa_m (m=0,1,2,5,10,20): %s ; max|kappa - IBP formula| = %.1e' % (sig, lam, ' '.join(rows), float(mx)))

# ---------------------------------------------------------------- [J]
say('=== [J] Lemma 5.2(b): Bessel asymptotics ===')
for al in (0.3, 0.5, 1.6, 3.7):
    vals = []
    for wv in (10.0, 100.0, 1000.0, 10000.0):
        d = mp.sqrt(wv) * mp.besselj(al, wv) - mp.sqrt(2 / mp.pi) * mp.cos(wv - al * mp.pi / 2 - mp.pi / 4)
        vals.append('%.3f' % float(abs(d) * wv))
    say('[J] alpha=%.1f  w*|sqrt(w) J_alpha(w) - sqrt(2/pi) cos(w - alpha pi/2 - pi/4)| at w=10,1e2,1e3,1e4: %s' % (al, ' '.join(vals)))

# ---------------------------------------------------------------- helpers (chains)
def ell_seq(sig, Y, M):
    """normalised Laguerre functions ell_n = [n!/Gamma(n+s+1)]^{1/2} Y^{s/2} e^{-Y/2} L^(s)_n(Y), n<=M"""
    ell = np.empty(M + 1)
    ln = lambda n: 0.5 * (lgamma(n + 1) - lgamma(n + sig + 1)) + 0.5 * sig * math.log(Y) - Y / 2
    ell[0] = math.exp(ln(0)); ell[1] = math.exp(ln(1)) * (1.0 + sig - Y)
    for n in range(1, M):
        ell[n + 1] = ((2 * n + sig + 1 - Y) * ell[n] - math.sqrt(n * (n + sig)) * ell[n - 1]) / math.sqrt((n + 1) * (n + sig + 1))
    return ell
def kappa_seq(sig, lam, M):
    """kappa^sigma_m, m<=M, by the two-term recurrence (16) of O3B Remark 7.4 (numerics only)"""
    Y = 2 * math.pi * lam**2; cp = math.sqrt((2 * math.pi)**(1 - sig) / (4 * math.pi))
    ell = ell_seq(sig, Y, M)
    k = np.empty(M + 1)
    k[0] = cp * 2**sig * float(mp.gammainc(sig, 0, Y / 2)) / math.sqrt(math.gamma(sig))
    for m in range(1, M + 1):
        k[m] = -math.sqrt((m + sig - 1) / m) * k[m - 1] + 2 * cp / math.sqrt(m) * Y**(sig / 2) * ell[m - 1]
    return k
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
def wavg(arr, n, L=2000): return arr[n - L:n + L].mean()
def rot(t, v): return np.array([math.cos(t) * v[0] - math.sin(t) * v[1], math.sin(t) * v[0] + math.cos(t) * v[1]])
def setup(sig, lam, Jn=1_200_000):
    kappa = 16 * math.pi * lam**2; a = alpha(2 * Jn + 8, sig); out = {}
    for r in (0, 1):
        A, B = chain_coeffs(a, lam, r, Jn); ch = chart(A, B, kappa, 10)
        Tinf = 2 * (ch['Th'][10**6] - math.sqrt(kappa * 1e6)) - (ch['Th'][250000] - math.sqrt(kappa * 250000))
        out[r] = dict(A=A, B=B, ch=ch, Tinf=Tinf)
    return kappa, out

# ---------------------------------------------------------------- [F]
say('=== [F] Proposition 5.5: L^(s)_n(Y) = pi^{-1/2} e^{Y/2} Y^{-s/2-1/4} n^{s/2-1/4} [cos(2 sqrt(nY) - s pi/2 - pi/4) + o(1)] ===')
for sig, lam in ((0.5, 1.0), (0.3, 1.0), (2.0, 0.7), (3.7, 1.5)):
    Y = 2 * math.pi * lam**2; M = 2_000_000; ell = ell_seq(sig, Y, M)
    vals = []
    for n in (10**3, 10**4, 10**5, 10**6, 2 * 10**6 - 3):
        # ell_n = [n!/Gamma(n+s+1)]^{1/2} Y^{s/2} e^{-Y/2} L_n; prediction pi^{-1/2} Y^{-1/4} n^{-1/4} (Gamma-ratio factor) cos(...)
        g = math.exp(0.5 * (lgamma(n + 1) - lgamma(n + sig + 1)) + (sig / 2 - 0.25) * math.log(n))  # [n!/Gamma(n+s+1)]^{1/2} n^{s/2-1/4}
        d = math.sqrt(math.pi) * Y**0.25 * ell[n] / g - math.cos(2 * math.sqrt(n * Y) - sig * math.pi / 2 - math.pi / 4)
        vals.append('%.3f' % (abs(d) * math.sqrt(n)))
    nn = np.arange(10**5, 2 * 10**5)
    gg = np.exp(0.5 * (np.array([lgamma(v + 1) for v in nn]) - np.array([lgamma(v + sig + 1) for v in nn])) + (sig / 2 - 0.25) * np.log(nn))
    dd = np.sqrt(math.pi) * Y**0.25 * ell[nn] / gg - np.cos(2 * np.sqrt(nn * Y) - sig * math.pi / 2 - math.pi / 4)
    say('[F] sigma=%.1f Y=2 pi lambda^2 (lambda=%.1f): n^{1/2}|error| at n=1e3,1e4,1e5,1e6,2e6: %s ; window [1e5,2e5) max %.3f' % (sig, lam, ' '.join(vals), float(np.max(np.abs(dd) * np.sqrt(nn)))))

# ---------------------------------------------------------------- [K]
say('=== [K] Theorem A: kappa^sigma_m = (2 pi)^{-3/4} lambda^{s-1/2} m^{-3/4} [cos(sqrt(8 pi lambda^2 m) - (2s+1) pi/4) + o(1)] ===')
for sig, lam in ((0.5, 1.0), (0.3, 1.0), (2.0, 0.7), (1.6, 1.3), (3.7, 1.5), (1.0, 0.6)):
    M = 2_000_000; k = kappa_seq(sig, lam, M); amp = (2 * math.pi)**-0.75 * lam**(sig - 0.5)
    vals = []
    for m in (10**3, 10**4, 10**5, 10**6, 2 * 10**6 - 7):
        pred = math.cos(math.sqrt(8 * math.pi * lam**2 * m) - (2 * sig + 1) * math.pi / 4)
        vals.append('%.1e' % abs(k[m] * m**0.75 / amp - pred))
    mm = np.arange(10**5, 2 * 10**5)
    dd = k[mm] * mm**0.75 / amp - np.cos(np.sqrt(8 * math.pi * lam**2 * mm) - (2 * sig + 1) * math.pi / 4)
    say('[K] sigma=%.1f lambda=%.1f  |m^{3/4} kappa_m/amp - cos(...)| at m=1e3,1e4,1e5,1e6,2e6: %s ; window [1e5,2e5): max %.1e, max*m^{1/2} %.2f' % (
        sig, lam, ' '.join(vals), float(np.max(np.abs(dd))), float(np.max(np.abs(dd)) * math.sqrt(1.5e5))))

# ---------------------------------------------------------------- [A]
say('=== [A] Theorem B / Lemma 3.1: canonical boundary values of kappa^{sigma,(r)} by two routes ===')
for sig, lam in ((0.5, 1.0), (0.3, 1.0), (2.0, 0.7), (1.6, 1.3)):
    kappa, chs = setup(sig, lam); wst = 2 * math.sqrt(kappa); Jn = len(chs[0]['A'])
    ks = kappa_seq(sig, lam, 2 * Jn + 4)
    rho_star = math.pi**-0.75 * lam**(sig - 0.5) / (2 * math.sqrt(2)); th_star = ((2 * sig + 1) * math.pi / 4) % math.pi
    for r in (0, 1):
        A, B, ch, Tinf = chs[r]['A'], chs[r]['B'], chs[r]['ch'], chs[r]['Tinf']
        P0 = csolve(A, B, 0.0, 1.0, -B[0] / A[0]).real; Q0 = csolve(A, B, 0.0, 0.0, 1.0 / A[0]).real
        n0 = 250_000
        p0 = rich(ch, P0.astype(complex), A, n0).real; q0 = rich(ch, Q0.astype(complex), A, n0).real
        kr = ks[2 * np.arange(Jn) + r]
        W1 = A[:-1] * (kr[:-1] * P0[1:] - kr[1:] * P0[:-1]); W2 = A[:-1] * (kr[:-1] * Q0[1:] - kr[1:] * Q0[:-1])
        L1 = 2 * wavg(W1, 4 * n0) - wavg(W1, n0); L2 = 2 * wavg(W2, 4 * n0) - wavg(W2, n0)
        kch = np.linalg.solve(np.array([[p0[1], -p0[0]], [q0[1], -q0[0]]]), np.array([L1, L2]) / wst)
        kw = rot(-Tinf, kch)
        def fit(j0, L=20000):
            jj = np.arange(j0, j0 + L); y = kr[jj] * jj**0.75
            X = np.vstack([np.cos(np.sqrt(kappa * jj)), np.sin(np.sqrt(kappa * jj))]).T
            return np.linalg.lstsq(X, y, rcond=None)[0]
        kf = 2 * fit(980_000) - fit(250_000)
        thw = math.atan2(kw[1], kw[0]) % math.pi; thf = math.atan2(kf[1], kf[0]) % math.pi
        say('[A] sigma=%.1f lambda=%.1f r=%d  Wronskian route |.|=%.7f angle=%.7f ; fit route |.|=%.7f angle=%.7f ; predicted |.|=%.7f angle=(2s+1)pi/4=%.7f' % (
            sig, lam, r, np.hypot(*kw), thw, np.hypot(*kf), thf, rho_star, th_star))

# ---------------------------------------------------------------- [P]
say('=== [P] Proposition E: exact-inversion Pruefer phase Psi_M versus -theta^can (sigma=1/2, chain 0) ===')
for lam, mus in ((1.0, (-60.0, -10.0, 0.0, 5.0)), (math.sqrt(2), (-39.383383, -152.570089, -278.402747, -500.0, -1000.0))):
    kappa, chs = setup(0.5, lam); A, B, ch, Tinf = chs[0]['A'], chs[0]['B'], chs[0]['ch'], chs[0]['Tinf']
    for mu in mus:
        P = csolve(A, B, mu, 1.0, (mu - B[0]) / A[0]).real
        pc = rich(ch, P.astype(complex), A, 250_000).real
        thc2 = math.atan2(pc[1], pc[0]) - Tinf; thc = thc2 % math.pi  # thc2: direction of the canonical boundary vector mod 2 pi
        vals = []
        for Mq in (10**3, 10**4, 10**5, 10**6):
            cth = (mu - B[Mq]) / (2 * math.sqrt(A[Mq] * A[Mq - 1])); sth = math.sqrt(1 - cth * cth)
            Psi = math.atan2((P[Mq] * cth - P[Mq + 1]) / sth, P[Mq])
            dlt = ((Psi - math.sqrt(kappa * Mq) + thc2) + math.pi) % (2 * math.pi) - math.pi
            vals.append('%.4f' % (dlt * math.sqrt(Mq)))
        say('[P] lambda=%.4f mu=%11.6f  theta^can=%.6f  -theta^can mod pi=%.6f  M^{1/2}[(Psi_M - sqrt(kappa M)) - (-theta^can)] (mod 2 pi, full direction) at M=1e3..1e6: %s' % (
            lam, mu, thc, (-thc) % math.pi, ' '.join(vals)))

# ---------------------------------------------------------------- [O]
say('=== [O] Corollary D (O4 interface), sigma=2, lambda=0.7: original truncation versus T_sa(sigma), z=i, chain 0 ===')
sig, lam = 2.0, 0.7
kappa, chs = setup(sig, lam); A, B, ch, Tinf = chs[0]['A'], chs[0]['B'], chs[0]['ch'], chs[0]['Tinf']
z = 1j
P = csolve(A, B, z, 1.0, (z - B[0]) / A[0]); Q = csolve(A, B, z, 0.0, 1.0 / A[0])
p = rich(ch, P, A, 250_000); q = rich(ch, Q, A, 250_000)
th_sa_chart = (2 * sig + 1) * math.pi / 4 + Tinf
e_ = np.array([math.cos(th_sa_chart), math.sin(th_sa_chart)])
m_sa = -cross(q, e_) / cross(p, e_)
PP = np.sum(np.abs(P[:1_000_000])**2); rad = 1 / (2 * z.imag * PP)
target = ((2 * sig - 1) * math.pi / 4) % math.pi
sel, gen = [], []
for N in range(20_000, 2_000_000, 37):
    n = N // 2
    g = -Q[n + 1] / P[n + 1]
    dist = abs(g - m_sa) / rad
    gen.append(dist)
    if abs(((math.sqrt(kappa * N / 2) - target) + math.pi / 2) % math.pi - math.pi / 2) < 0.005: sel.append((N, dist))
say('[O] sqrt(kappa N_k/2) -> (2s-1)pi/4 = %.6f mod pi: |<e_0,R_N e_0> - m_sa|/radius on selected N: %s ; generic N: median %.3f max %.3f' % (
    target, ' '.join('%d:%.4f' % (N, d) for N, d in sel[:8]), float(np.median(gen)), float(np.max(gen))))
say('[S][R][B][J][F][K][A][P][O] done')
