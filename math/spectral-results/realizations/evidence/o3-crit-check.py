#!/usr/bin/env python3
"""Evidence script for O3-CRITICAL-CASE (route-c-o3-critical-case.md).  NUM / symbolic checks only; not a proof.
Run: python3 -I route-c-o3-crit-check.py   (sympy, numpy; deterministic; about 1.5 minutes)
Sections:
 [S]  symbolic identities used in the proof (sympy)
 [E]  leading-order engine: the 1/j coefficients D21, D12 and the trace of the averaged system, against the closed forms
 [Q]  smooth chains: lim Q_j/sqrt(j) = 4 Delta (sigma-, c0-independence)
 [K]  critical chains: types of the two chains (elliptic: sign changes, j^(5/8) envelope, sum u^2; hyperbolic: growth rate)
 [W]  critical elliptic chains: amplitude normalisation and Wronski constant w*_c = 4 sqrt(Delta)
 [audit_three] smooth hyperbolic chain: Q_j < 0 eventually and the monotone solution
 [L]  k_inf > 0: log-coefficient of the averaged phase
 [C]  countable (truncated, 30 lines) hyperbolic half
 [U]  unstructured remainders: hyperbolic robustness; elliptic resonant alternating remainder (heuristic, NUM)
 [Z]  Delta = 0 (heuristic, NUM)
"""
import math, cmath, json, sys, time
import numpy as np
import sympy as sp

T0 = time.time()
def hdr(s):
    print('\n' + '=' * 100 + '\n' + s + '\n' + '=' * 100)

# ---------------------------------------------------------------------------------------------
hdr('[S] symbolic identities')
mu, mui, k, kap, beta, c, j = sp.symbols('mu mu_inf k kappa beta c j', positive=True)
def Nhat(m_, k_):
    return sp.Matrix([[m_, 1], [-(m_**2 + k_), -m_]])
S = sp.Matrix([[1, 0], [-mui, 1]])
ok = sp.simplify(S.inv()*Nhat(mu, k)*S - Nhat(mu - mui, k)) == sp.zeros(2)
print('[S1] S^-1 Nhat(mu,k) S = Nhat(mu-mu_inf,k):', ok)
print('[S1] Nhat(mu,0)^2 = 0 (nilpotent at k=0):', sp.simplify(Nhat(mu, 0)**2) == sp.zeros(2))
# shear algebra
x11, x22 = sp.symbols('x11 x22', real=True)
tj = j**sp.Rational(-1, 4); tj1 = (j + 1)**sp.Rational(-1, 4)
Lam = sp.Matrix([[1 + x11, c*j**sp.Rational(-1, 2)], [-beta/j, 1 + x22]])
Ts = lambda t: sp.diag(1, t)
Lc = sp.simplify(Ts(tj1).inv()*Lam*Ts(tj))
print('[S2] sheared matrix T_{j+1}^-1 Lambda T_j =', Lc)
print('[S2] (1,2) = c j^(-3/4):', sp.simplify(Lc[0, 1] - c*j**sp.Rational(-3, 4)) == 0)
print('[S2] (2,1) * j^(3/4) -> -beta:', sp.limit(Lc[1, 0]*j**sp.Rational(3, 4), j, sp.oo))
Xc = sp.Matrix([[x11, c*j**sp.Rational(-3, 4)], [-beta*j**sp.Rational(-3, 4), x22]])
disc = sp.expand((Xc.trace())**2 - 4*Xc.det())
print('[S2] discriminant of the sheared main part:', disc, '  (leading -4 c beta j^(-3/2))')
print('[S2] det shear factor t_j/t_{j+1} = (1+1/j)^(1/4):', sp.simplify(tj/tj1 - (1 + 1/j)**sp.Rational(1, 4)) == 0)
# identities (b): exact derivative, Psi, cubic, expansion of Q(delta-hat)
am2, am1, a0, ap1 = sp.symbols('a_m2 a_m1 a_0 a_p1', real=True)
Cp, s, c0 = sp.symbols('C_pi s c_0', real=True)
nab = lambda x, y: y - x
Qa = -(am1 - am2)**2 + a0*(ap1 - a0) - am2*(am1 - am2)
phi_j = am1*(am1 - am2); phi_j1 = ap1*(ap1 - a0)          # phi(m) = a_{m-1}(a_{m-1}-a_{m-2});  m -> m+2
print('[S3] Q(a) + (a_{m+1}-a_m)^2 = Delta_j[a_{m-1}(a_{m-1}-a_{m-2})]:', sp.expand(Qa + (ap1 - a0)**2 - (phi_j1 - phi_j)) == 0)
Psi = ap1 - a0 - am1 + am2
print('[S3] Psi = Delta_j(a_{m-1}-a_{m-2}):', sp.expand(Psi - ((ap1 - a0) - (am1 - am2))) == 0)
# delta-hat = a + s*Cpi*(-1)^(m - m_j) + c0  with (-1)^{m_j} = s
dh = {-2: am2 + s*Cp + c0, -1: am1 - s*Cp + c0, 0: a0 + s*Cp + c0, 1: ap1 - s*Cp + c0}
Qd = -(dh[-1] - dh[-2])**2 + dh[0]*(dh[1] - dh[0]) - dh[-2]*(dh[-1] - dh[-2])
D3 = ap1 - 3*a0 + 3*am1 - am2
target = -4*Cp**2 + Qa + s*Cp*D3 + c0*Psi
_e4 = sp.expand(Qd - target)
_e4 = sp.expand(_e4.subs(s**3, s).subs(s**2, 1))
print('[S4] Q(delta-hat) = -4 Cpi^2 + Q(a) + s Cpi Delta^3 a_{m-2} + c0 Psi  (using s^2=1):', _e4 == 0)
nabla = ap1 - a0
print('[S5] pointwise cubic identity (nabla a)^2[(a_m+a_{m+1}) + nabla a - 2 a_{m+1}] = 0:', sp.expand(nabla**2*((a0 + ap1) + nabla - 2*ap1)) == 0)
Om = sp.symbols('Omega', real=True)
w = sp.exp(sp.I*Om); wb = sp.exp(-sp.I*Om)
expr = (w - 1)*(wb - 1)**2/(wb + 1)
print('[S6] Re[(w-1)(conj w-1)^2/(conj w+1)] = 0:', sp.simplify(sp.re(sp.expand_complex(expr))) == 0)
print('[S6] (conj w - 1)/(conj w + 1) =', sp.simplify(sp.expand_complex((wb - 1)/(wb + 1)).rewrite(sp.tan)))
pair = wb*(1 + w)**2 - w*(1 - wb)**2
print('[S6] pair sum conj(w)(1+w)^2 - w(1-conj w)^2 = 4:', sp.simplify(sp.expand(pair)) == 4)
print('[S6] self-pair (i-1)^3/(i+1) = 2:', sp.simplify((sp.I - 1)**3/(sp.I + 1)) == 2)
# k_1 and Delta; log coefficient algebra
ce = sp.sqrt(kap)/2
eh, P_, kinf, D12, D21, k1 = sp.symbols('ehat P k_inf D_12 D_21 k_1', real=True)
k1_formula = -(2*sp.sqrt(2)*Cp/kap)*(s + 4*eh)
D21_formula = -sp.sqrt(2/kap)*Cp*P_
Delta = sp.simplify(ce**2*k1_formula - ce*D21_formula)
print('[S7] Delta = ce^2 k1 - ce D21 =', sp.simplify(Delta), '; equals -(Cpi/sqrt2)(s+4ehat-P):', sp.simplify(Delta + Cp/sp.sqrt(2)*(s + 4*eh - P_)) == 0)
jj = sp.symbols('jj', positive=True)
om2 = (ce*jj**sp.Rational(-1, 2) + D12/jj)*(ce*jj**sp.Rational(-1, 2)*(kinf + k1*jj**sp.Rational(-1, 2)) - D21/jj)
ser = sp.series(sp.sqrt(sp.expand(om2)).subs(jj, 1/sp.Symbol('x', positive=True)**2), sp.Symbol('x', positive=True), 0, 3).removeO()
print('[S7] omega_j expansion (x = j^(-1/2)):', sp.simplify(ser))
Lpred = (ce**2*k1 - ce*D21 + ce*kinf*D12)/(2*ce*sp.sqrt(kinf))
coef_x2 = sp.simplify(sp.expand(ser).coeff(sp.Symbol('x', positive=True), 2))
print('[S7] coefficient of 1/j in omega_j minus L formula:', sp.simplify(coef_x2 - Lpred))
Delta_plus = sp.symbols('Delta', positive=True)
omc = sp.sqrt(Delta_plus)/ce
print('[S8] w*_c = 2 sqrt(kappa) omega_c =', sp.simplify(2*sp.sqrt(kap)*omc), ' (= 4 sqrt(Delta))')

# ---------------------------------------------------------------------------------------------
hdr('[E] leading-order engine for the 1/j coefficients of the averaged system (S-frame)')
def engine(lines, Cpi, sr, c0, kap):
    """lines: list of (Omega in (0,pi), C, phi).  Returns T-terms, D21, D12, trace and k_inf data.
    Sequences are trig series in m_j = 2j+r: dict {integer vector n: coeff}, meaning coeff*exp(i sum n_l Omega_l m_j)."""
    L = len(lines); Oms = np.array([l[0] for l in lines], dtype=float); zs = [l[1]/2*cmath.exp(1j*l[2]) for l in lines]
    rr = 0 if sr == 1 else 1
    unit = lambda l, sg: tuple(sg if q == l else 0 for q in range(L))
    def a_shift(sh):
        d = {}
        for l in range(L):
            for sg, zz in ((1, zs[l]), (-1, np.conj(zs[l]))):
                key = unit(l, sg); d[key] = d.get(key, 0) + zz*cmath.exp(1j*sg*Oms[l]*sh)
        return d
    def add(*ds, cf=None):
        out = {}
        for i, d in enumerate(ds):
            f = 1 if cf is None else cf[i]
            for kk, v in d.items(): out[kk] = out.get(kk, 0) + f*v
        return out
    def mul(d1, d2):
        out = {}
        for k1_, v1 in d1.items():
            for k2_, v2 in d2.items():
                kk = tuple(x + y for x, y in zip(k1_, k2_)); out[kk] = out.get(kk, 0) + v1*v2
        return out
    const = lambda cc: {tuple([0]*L): cc}
    scal = lambda cc, d: {kk: cc*v for kk, v in d.items()}
    om = lambda kk: float(np.dot(kk, Oms))
    shift = lambda d: {kk: v*cmath.exp(2j*om(kk)) for kk, v in d.items()}
    def zero(kk):
        f = (2*om(kk)) % (2*math.pi); return min(f, 2*math.pi - f) < 1e-9
    def mean(d):   # zero chain frequency; value of exp(i omega m_j) there is exp(i omega r)
        return sum(v*cmath.exp(1j*om(kk)*rr) for kk, v in d.items() if zero(kk))
    osc = lambda d: {kk: v for kk, v in d.items() if not zero(kk)}
    integ = lambda d: {kk: v/(cmath.exp(2j*om(kk)) - 1) for kk, v in d.items() if not zero(kk)}
    am = {sh: a_shift(sh) for sh in (-2, -1, 0, 1)}
    p = scal(-math.sqrt(2/kap), add(am[1], am[0], cf=[1, -1]))           # Pi^(0)_{j+1} - mu_inf
    pm = scal(-math.sqrt(2/kap), add(am[-1], am[-2], cf=[1, -1]))        # Pi^(0)_j - mu_inf
    chi = scal(math.sqrt(2*kap)/4, add(am[0], am[1], const(2*c0)))
    dm1 = add(am[-1], am[-2], cf=[1, -1])
    Qa = add(scal(-1, mul(dm1, dm1)), mul(am[0], add(am[1], am[0], cf=[1, -1])), scal(-1, mul(am[-2], dm1)))
    lin = add(scal(Cpi*sr, add(am[1], am[0], am[-1], am[-2], cf=[1, -3, 3, -1])), scal(c0, add(am[1], am[0], am[-1], am[-2], cf=[1, -1, -1, 1])))
    rho = add(const(-8*Cpi**2/kap), scal(2/kap, add(Qa, lin)))
    pi0 = add(pm, p, cf=[1, -1])
    T1 = -mean(mul(mul(p, pi0), chi))
    T2 = kap/4*mean(mul(p, rho))
    T3 = mean(mul(mul(p, pm), chi))
    q = scal(-1, osc(add(rho, mul(p, p))))
    T4 = kap/4*(mean(mul(q, integ(p))) - mean(mul(p, integ(q))))
    D21 = T1 + T2 + T3 + T4
    D12 = -mean(chi)
    mu_inf = 2*math.sqrt(2)*sr*Cpi/math.sqrt(kap)
    trace = -(kap/4)*(1 + mean(rho) + mean(mul(p, p))) - 1.5          # tr E' = tr E - eps pi X  ; averaging trace = -<p^2>
    kbar = 1 + mean(rho) + mean(mul(p, p))                              # = 1 - mu_inf^2 by the exact derivative structure
    P = sum(l1[1]*l2[1]*math.cos(l1[2] + l2[2]) for l1 in lines for l2 in lines if abs(l1[0] + l2[0] - math.pi) < 1e-9)
    return dict(T=(T1, T2, T3, T4), D21=D21.real, D21_imag=abs(D21.imag), D12=D12.real, trace=trace.real, kbar=kbar.real, mu_inf=mu_inf, P=P)
rng = np.random.default_rng(20261010)
lam = 1.0; kap_ = 16*math.pi*lam**2; Cpi_ = math.sqrt(2*math.pi)*lam
cases = {
  'generic 1 line': [(1.0, 0.5, 0.3)],
  'generic 3 lines (random)': [(float(rng.uniform(0.1, 3.0)), float(rng.uniform(-1, 1)), float(rng.uniform(0, 6.28))) for _ in range(3)],
  'pair Om+Om\'=pi': [(1.0, 0.5, 0.3), (math.pi - 1.0, 0.4, -1.1)],
  'Om=pi/2 (self-pair)': [(math.pi/2, 0.5, 0.3)],
  'Om=pi/3 (cubic)': [(math.pi/3, 0.6, 0.2)],
  'Om=2pi/3 (cubic)': [(2*math.pi/3, 0.6, 0.2)],
  'Om2=2Om1 (cubic)': [(0.7, 0.5, 0.3), (1.4, 0.4, -1.1)],
  'Om3=Om1+Om2 (cubic)': [(0.7, 0.5, 0.3), (1.1, 0.4, -1.1), (1.8, 0.3, 0.6)],
  'Om1+Om2+Om3=pi (cubic)': [(0.7, 0.5, 0.3), (1.1, 0.4, -1.1), (math.pi - 1.8, 0.3, 0.6)],
  '{2,3}-type: Om2+Om3=pi, Om4/3=Om3-Om2': [(4*math.atan(2) - math.pi, 0.57, 0.2), (4*math.atan(3) - math.pi, 0.28, 1.0), (4*math.atan(4/3) - math.pi, 0.17, -0.5)],
  'two pairs + pi/2 + generic (random phases)': [(0.9, 0.3, float(rng.uniform(0, 6.28))), (math.pi - 0.9, 0.5, float(rng.uniform(0, 6.28))),
                                                  (1.3, 0.2, float(rng.uniform(0, 6.28))), (math.pi - 1.3, 0.35, float(rng.uniform(0, 6.28))),
                                                  (math.pi/2, 0.25, float(rng.uniform(0, 6.28))), (2.6, 0.4, float(rng.uniform(0, 6.28)))],
}
maxerr = 0.0
for name, lns in cases.items():
    for sr in (1, -1):
        for c0v in (0.0, 0.7):
            for Cpv in (Cpi_, 0.6*Cpi_):     # critical and non-critical pi-line
                r = engine(lns, Cpv, sr, c0v, kap_)
                D21p = -math.sqrt(2/kap_)*Cpv*r['P']; D12p = -math.sqrt(2*kap_)/2*c0v
                trp = -1.5 - kap_/4*(1 - r['mu_inf']**2)
                err = max(abs(r['D21'] - D21p), abs(r['D12'] - D12p), abs(r['trace'] - trp), abs(r['kbar'] - (1 - r['mu_inf']**2)), r['D21_imag'])
                maxerr = max(maxerr, err)
                if c0v == 0.7 and Cpv == Cpi_:
                    print('[E] %-45s s_r=%+d c0=%.1f crit  P=%+.5f  D21=%+.7f (pred %+.7f)  D12=%+.5f (pred %+.5f)  tr=%+.5f (pred %+.5f)  T1..T4=%s'
                          % (name, sr, c0v, r['P'], r['D21'], D21p, r['D12'], D12p, r['trace'], trp, ' '.join('%+.4f' % t.real for t in r['T'])))
print('[E] max |engine - closed form| over all %d cases (D21, D12, trace, kbar, imag parts): %.3e' % (len(cases)*8, maxerr))

# ---------------------------------------------------------------------------------------------
def build_a(M, lam, Cpi, lines=(), ehat=0.0, c0=0.0, sig=0.5, esm=None):
    m = np.arange(M, dtype=float); sg = (-1.0)**np.arange(M)
    alpha = np.sqrt((m + 1)*(m + sig))
    d = Cpi*sg*np.sqrt(m) + ehat*sg + c0*np.sqrt(m)
    for (Om_, C_, ph) in lines:
        d = d + C_*np.sqrt(m)*np.cos(Om_*m + ph)
    if esm is not None:
        d = d + esm
    a = alpha + d
    bad = np.where(a <= 0.3*alpha)[0]; m0 = (int(bad.max()) + 10) if len(bad) else 10
    a[:m0] = alpha[:m0]
    return a
def chain(a, lam, r):
    rho2 = 8*math.pi*lam**2; cc = 2*math.pi*lam**2 - 0.25
    M = len(a); J = (M - 4 - r)//2; jj = np.arange(J); mj = 2*jj + r
    A = a[mj]*a[mj + 1]; am1 = np.where(mj >= 1, a[np.maximum(mj - 1, 0)], 0.0)
    B = rho2*mj + cc - a[mj]**2 - am1**2
    return J, A, B
def solve(A, B, J, theorem_zero=1.0, theorem_one=None):
    """z = 0 solution of A_{j-1}u_{j-1} + B_j u_j + A_j u_{j+1} = 0 (j>=1), row 0: B_0 u_0 + A_0 u_1 = 0 unless theorem_one given.
    Returns u (renormalised) and the cumulative log scale."""
    u = np.zeros(J); u[0] = theorem_zero; u[1] = (-B[0]*theorem_zero/A[0]) if theorem_one is None else theorem_one
    logs = np.zeros(J); Ls = 0.0
    for jx in range(1, J - 1):
        u[jx + 1] = -(A[jx - 1]*u[jx - 1] + B[jx]*u[jx])/A[jx]
        if abs(u[jx + 1]) > 1e100:
            u[jx - 1:jx + 2] /= 1e100; Ls += 100*math.log(10)
        logs[jx + 1] = Ls
    return u, logs
def Delta_pred(Cpi, r, ehat, P):
    return -(Cpi/math.sqrt(2))*((-1)**r + 4*ehat - P)
def pairsum(lines):
    return sum(l1[1]*l2[1]*math.cos(l1[2] + l2[2]) for l1 in lines for l2 in lines if abs(l1[0] + l2[0] - math.pi) < 1e-9)

hdr('[Q] smooth chains (no oscillating lines): lim Q_j/sqrt(j) vs 4 Delta = -2 sqrt2 Cpi (s_r + 4 ehat)')
for (lamv, sig, eh, c0v, sgn) in [(1.0, 0.5, 0.0, 0.0, 1), (1.0, 0.5, 0.0, 0.7, 1), (1.0, 2.0, 0.0, 0.0, 1), (1.0, 0.3, 0.3, 0.0, 1),
                                 (0.5, 0.5, -0.2, 0.4, -1), (2.0, 1.0, 0.1, 0.0, 1)]:
    Cpv = sgn*math.sqrt(2*math.pi)*lamv
    a = build_a(2*10**6 + 10, lamv, Cpv, ehat=eh, c0=c0v, sig=sig)
    for r in (0, 1):
        J, A, B = chain(a, lamv, r)
        Q = B + A + np.concatenate([[0.0], A[:-1]])
        jj = np.arange(J); sel = (jj > 10**4) & (jj < J - 2)
        X = np.vstack([np.sqrt(jj[sel]), np.ones(sel.sum()), 1/np.sqrt(jj[sel])]).T
        q = np.linalg.lstsq(X, Q[sel], rcond=None)[0][0]
        print('[Q] lam=%.1f sigma=%.1f ehat=%+.2f c0=%.1f sgnC=%+d r=%d :  q=%+.6f   4*Delta_pred=%+.6f' % (lamv, sig, eh, c0v, sgn, r, q, 4*Delta_pred(Cpv, r, eh, 0.0)))

# ---------------------------------------------------------------------------------------------
hdr('[K] critical chains: elliptic/hyperbolic type of each chain (lambda=1, sigma=1/2, z=0, j up to 1e6)')
Kcases = [
  ('pi-line only', [], 0.0, 0.0),
  ('pi-line + Omega=0 line c0=0.7', [], 0.0, 0.7),
  ('generic line Om=1, C=1', [(1.0, 1.0, 0.4)], 0.0, 0.0),
  ('two generic lines', [(1.0, 0.8, 0.4), (2.3, 0.6, -0.7)], 0.0, 0.0),
  ('Om=pi/3 (cubic resonance)', [(math.pi/3, 1.0, 0.3)], 0.0, 0.0),
  ('pair P=+0.5', [(1.0, 0.5, 0.0), (math.pi - 1.0, 0.5, 0.0)], 0.0, 0.0),
  ('pair P=+1.5 -> both LC', [(1.0, math.sqrt(0.75), 0.0), (math.pi - 1.0, math.sqrt(0.75), 0.0)], 0.0, 0.0),
  ('pair P=-1.5 -> both LP', [(1.0, math.sqrt(0.75), math.pi), (math.pi - 1.0, math.sqrt(0.75), 0.0)], 0.0, 0.0),
  ('Om=pi/2 self-pair P=0.81', [(math.pi/2, 0.9, 0.0)], 0.0, 0.0),
  ('ehat=+0.5 -> both LP', [], 0.5, 0.0),
  ('ehat=-0.5 -> both LC', [], -0.5, 0.0),
  ('generic line + ehat=0.3', [(1.3, 1.0, 0.4)], 0.3, 0.0),
]
Kout = []
for name, lns, eh, c0v in Kcases:
    a = build_a(2*10**6 + 10, 1.0, Cpi_, lines=lns, ehat=eh, c0=c0v)
    P = pairsum(lns); row = []
    for r in (0, 1):
        J, A, B = chain(a, 1.0, r)
        u, logs = solve(A, B, J)
        D = Delta_pred(Cpi_, r, eh, P)
        if D > 0:
            sc = int(np.sum(np.diff(np.sign(u[10**4:J - 3])) != 0))
            psc = 4*math.sqrt(D)*((J - 3)**0.25 - 10)/math.pi
            jw = np.arange(J, dtype=float)
            env = [float(np.max(np.abs(u[k1:k2])*jw[k1:k2]**0.625)) for (k1, k2) in ((10**4, 10**5), (10**5, 4*10**5), (4*10**5, J - 3))]
            l2 = [float(np.sum(u[:kk]**2)) for kk in (10**5, J - 3)]
            row.append('r=%d D=%+.4f ELLIPTIC: sign changes [1e4,1e6) %d (pred %.1f); window max of |u_j| j^(5/8): %s; sum u^2 to 1e5/1e6: %.6g / %.6g'
                       % (r, D, sc, psc, '/'.join('%.4g' % e for e in env), l2[0], l2[1]))
        else:
            j1, j2 = 3*10**5, J - 3
            lg = [math.log(abs(u[j1])) + logs[j1], math.log(abs(u[j2])) + logs[j2]]
            slope = (lg[1] - lg[0] + 0.625*math.log(j2/j1))/(j2**0.25 - j1**0.25)
            row.append('r=%d D=%+.4f HYPERBOLIC: d log|u| / d j^(1/4) on [3e5,1e6] (with j^(-5/8) correction) %.4f (pred 4 sqrt|D| = %.4f); sign changes after 1e4: %d'
                       % (r, D, slope, 4*math.sqrt(-D), int(np.sum(np.diff(np.sign(u[10**4:J - 3])) != 0))))
    print('[K] %-32s P=%+.3f ehat=%+.2f c0=%.1f' % (name, P, eh, c0v)); [print('     ' + x) for x in row]
    Kout.append((name, row))

# ---------------------------------------------------------------------------------------------
hdr('[W] critical elliptic chains: Wronski constant w*_c = 4 sqrt(Delta) and amplitude j^(5/8)')
for name, lns, eh, r in [('pi-line only, r=1', [], 0.0, 1), ('pair P=+1.5, r=0', [(1.0, math.sqrt(0.75), 0.0), (math.pi - 1.0, math.sqrt(0.75), 0.0)], 0.0, 0)]:
    a = build_a(8*10**6 + 10, 1.0, Cpi_, lines=lns, ehat=eh)
    J, A, B = chain(a, 1.0, r)
    u, lu = solve(A, B, J); v, lv = solve(A, B, J, theorem_zero=0.0, theorem_one=1.0/A[0])
    assert lu[-1] == 0 and lv[-1] == 0
    Wr = A[:-1]*(u[:-1]*v[1:] - u[1:]*v[:-1])
    D = Delta_pred(Cpi_, r, eh, pairsum(lns))
    jj = np.arange(J); sel = slice(10**6, J - 3)
    wgt = jj[sel]**1.25
    cpr = float(np.sum(u[sel]*v[sel]*wgt)/np.sum(u[sel]**2*wgt))
    v = v - cpr*u                                   # same Wronskian with u
    g = (u[sel]**2 + v[sel]**2)*wgt
    gmax, gmin = float(np.max(g)), float(np.min(g))
    wmeas = abs(Wr[5])/math.sqrt(gmax*gmin)
    print('[W] %-20s Delta=%.4f  Wronskian (const): %.10f..%.10f  max/min of j^(5/4)(u^2+v^2) on [1e6,4e6]: %.5g / %.5g  w*_meas=%.4f  4 sqrt(Delta)=%.4f'
          % (name, D, float(Wr[2:J - 3].min()), float(Wr[2:J - 3].max()), gmax, gmin, wmeas, 4*math.sqrt(D)))

# ---------------------------------------------------------------------------------------------
hdr('[audit_three] smooth hyperbolic chain: Q_j < 0 eventually and monotone solution (O2 Prop 7.2(c) argument)')
a = build_a(2*10**6 + 10, 1.0, Cpi_)
J, A, B = chain(a, 1.0, 0)
Q = B + A + np.concatenate([[0.0], A[:-1]])
neg = np.where(Q[1:] >= 0)[0]
j1 = int(neg.max()) + 2 if len(neg) else 1
print('[audit_three] r=0 (Delta<0): last j with Q_j >= 0 is %d; Q_j/sqrt(j) at 1e6: %.4f' % (j1 - 1, Q[10**6]/math.sqrt(10**6)))
u = np.zeros(J); u[j1 - 1] = u[j1] = 1.0
mono = True
for jx in range(j1, J - 1):
    u[jx + 1] = -(A[jx - 1]*u[jx - 1] + B[jx]*u[jx])/A[jx]
    if u[jx + 1] < u[jx]: mono = False
    if u[jx + 1] > 1e100: u[:jx + 2] /= 1e100
print('[audit_three] solution with u_{j1-1}=u_{j1}=1 nondecreasing on [j1, 1e6]:', mono)

# ---------------------------------------------------------------------------------------------
hdr('[L] k_inf > 0: log coefficient L of the averaged phase (zeros of the z=0 solution fitted on [2e4,1e6])')
def chain_zeros(lamv, Cpv, lns, eh, c0v, r):
    a = build_a(2*10**6 + 10, lamv, Cpv, lines=lns, ehat=eh, c0=c0v)
    J, A, B = chain(a, lamv, r)
    u, _ = solve(A, B, J)
    sgn_ = np.sign(u[:J - 1]); idx = np.where(sgn_[:-1]*sgn_[1:] < 0)[0]
    return idx + u[idx]/(u[idx] - u[idx + 1])
for name, lamv, Cpv, lns, eh, c0v in [
    ('Omega=0 line only (O3LB check)', 1.0, 0.0, [], 0.0, 0.5),
    ('smooth: pi-line 1.5, ehat .2, c0 .3', 1.0, 1.5, [], 0.2, 0.3),
    ('pi-line 1.5 + pair P=.5', 1.0, 1.5, [(1.0, 0.5, 0.0), (math.pi - 1.0, 0.5, 0.0)], 0.0, 0.0),
    ('pi-line 1.5 + generic line', 1.0, 1.5, [(1.3, 0.8, 0.4)], 0.0, 0.0),
    ('pair only, no pi-line', 1.0, 0.0, [(1.0, 0.5, 0.0), (math.pi - 1.0, 0.5, 0.0)], 0.0, 0.0),
    ('pi-line -1.2, pair, ehat -.1, c0 .2, lam .8', 0.8, -1.2, [(0.9, 0.4, 0.3), (math.pi - 0.9, 0.6, -0.2)], -0.1, 0.2)]:
    P = pairsum(lns)
    for r in (0, 1):
        kapv = 16*math.pi*lamv**2; kinf = 1 - 8*Cpv**2/kapv
        zs_ = chain_zeros(lamv, Cpv, lns, eh, c0v, r); zs_ = zs_[zs_ > 2*10**4]
        kk = np.arange(len(zs_)); ce_ = math.sqrt(kapv)/2
        y = kk*math.pi - 2*ce_*math.sqrt(kinf)*np.sqrt(zs_)
        Xf = np.vstack([np.log(zs_), np.ones_like(zs_), 1/np.sqrt(zs_)]).T
        Lm = np.linalg.lstsq(Xf, y, rcond=None)[0][0]
        Lp = -((Cpv/math.sqrt(2))*((-1)**r + 4*eh - P) + (math.sqrt(2)*kapv/4)*kinf*c0v)/math.sqrt(kapv*kinf)
        print('[L] %-45s r=%d k_inf=%.4f P=%.3f  L_meas=%+.5f  L_pred=%+.5f  (zeros used %d)' % (name, r, kinf, P, Lm, Lp, len(zs_)))

# ---------------------------------------------------------------------------------------------
hdr('[C] countable class, hyperbolic half: 30 lines (C_k ~ k^-2, random frequencies, one exact pair), critical pi-line')
rngc = np.random.default_rng(7)
lns = [(float(rngc.uniform(0.05, 3.0)), 0.6/(kk + 1)**2, float(rngc.uniform(0, 6.28))) for kk in range(28)]
lns += [(1.2, 0.3, 0.0), (math.pi - 1.2, 0.25, 0.4)]
P = pairsum(lns)
a = build_a(2*10**6 + 10, 1.0, Cpi_, lines=lns)
for r in (0, 1):
    J, A, B = chain(a, 1.0, r)
    u, logs = solve(A, B, J)
    D = Delta_pred(Cpi_, r, 0.0, P)
    if D < 0:
        j1, j2 = 3*10**5, J - 3
        lg = [math.log(abs(u[j1])) + logs[j1], math.log(abs(u[j2])) + logs[j2]]
        slope = (lg[1] - lg[0] + 0.625*math.log(j2/j1))/(j2**0.25 - j1**0.25)
        print('[C] r=%d P=%.5f Delta=%+.4f: growth slope %.4f (pred %.4f)' % (r, P, D, slope, 4*math.sqrt(-D)))
    else:
        sc = int(np.sum(np.diff(np.sign(u[10**4:J - 3])) != 0))
        print('[C] r=%d P=%.5f Delta=%+.4f (elliptic; outside the proved countable statement): sign changes %d (pred %.1f), sum u^2 to 1e5/1e6: %.6g / %.6g'
              % (r, P, D, sc, 4*math.sqrt(D)*((J - 3)**0.25 - 10)/math.pi, float(np.sum(u[:10**5]**2)), float(np.sum(u[:J - 3]**2))))

# ---------------------------------------------------------------------------------------------
hdr('[U] unstructured remainders')
M = 2*10**6 + 10
rngu = np.random.default_rng(11)
for eta in (0.05, 0.3):
    esm = eta*rngu.uniform(-1, 1, M)
    a = build_a(M, 1.0, Cpi_, esm=esm)
    J, A, B = chain(a, 1.0, 0)
    u, logs = solve(A, B, J)
    j1, j2 = 3*10**5, J - 3
    lg = [math.log(abs(u[j1])) + logs[j1], math.log(abs(u[j2])) + logs[j2]]
    print('[theorem_one] hyperbolic chain r=0 (Delta=-1.7725) with iid uniform e^sm, eta=%.2f: growth slope %.4f (unperturbed 5.3253 asymptotically)'
          % (eta, (lg[1] - lg[0] + 0.625*math.log(j2/j1))/(j2**0.25 - j1**0.25)))
Dell = Delta_pred(Cpi_, 1, 0.0, 0.0); ce1 = math.sqrt(kap_)/2; omc = math.sqrt(Dell)/ce1
mm = np.arange(M, dtype=float)
for Aamp in (0.05, 0.2):
    Theta = 4*math.sqrt(Dell)*(np.maximum(mm, 1)/2)**0.25
    esm = Aamp*(-1.0)**np.arange(M)*np.maximum(mm, 1)**(-0.25)*np.cos(2*Theta + 0.3)
    a = build_a(M, 1.0, Cpi_, esm=esm)
    J, A, B = chain(a, 1.0, 1)
    u, logs = solve(A, B, J)
    jj = np.arange(J)
    v, lv = solve(A, B, J, theorem_zero=0.0, theorem_one=1.0/A[0])
    # envelope of (u^2+v^2) j^(5/4) via window maxima of the energy of the pair
    if logs[-1] == 0 and lv[-1] == 0:
        e = (u**2 + v**2)*np.maximum(jj, 1)**1.25
        w1, w2 = np.max(e[10**4:10**5]), np.max(e[4*10**5:J - 3])
        expo = 0.5*math.log(w2/w1)/math.log((J - 3)/(10**5))
        print('[theorem_two] elliptic chain r=1 (Delta=%.4f) with resonant alternating e^sm = A(-1)^m m^(-1/4) cos(2 Theta + 0.3), A=%.2f: '
              'envelope drift exponent of j^(5/8)|(u,v)| ~ %.3f (heuristic prediction A/(2^(5/4) omega_c) = %.3f); sum u^2 to 1e5/1e6: %.6g / %.6g'
              % (Dell, Aamp, expo, Aamp/(2**1.25*omc), float(np.sum(u[:10**5]**2)), float(np.sum(u[:J - 3]**2))))

# ---------------------------------------------------------------------------------------------
hdr('[Z] Delta = 0 (heuristic): ehat = -1/4 makes Delta^(0) = 0, Delta^(1) = 2 Cpi/sqrt2; Euler-regime prediction rho = -1/2 +- i sqrt(q0-1)/2')
a = build_a(2*10**6 + 10, 1.0, Cpi_, ehat=-0.25)
for r in (0, 1):
    J, A, B = chain(a, 1.0, r)
    Q = B + A + np.concatenate([[0.0], A[:-1]])
    jj = np.arange(J); sel = (jj > 10**4) & (jj < J - 2)
    X = np.vstack([np.sqrt(jj[sel]), np.ones(sel.sum()), 1/np.sqrt(jj[sel])]).T
    co = np.linalg.lstsq(X, Q[sel], rcond=None)[0]
    u, lu = solve(A, B, J); v, lv = solve(A, B, J, theorem_zero=0.0, theorem_one=1.0/A[0])
    jf = np.maximum(jj, 1).astype(float)
    if r == 0:
        e = (u**2 + v**2)*jf
        dec = [(10**3, 10**4), (10**4, 10**5), (10**5, J - 3)]
        print('[Z] r=0: fitted Q_j = %.5f sqrt(j) + %.4f + ...  (q0 = %.4f);  max of (u^2+v^2) j on decades [1e3,1e4],[1e4,1e5],[1e5,1e6]: %s'
              % (co[0], co[1], co[1], ' / '.join('%.5g' % float(np.max(e[k1:k2])) for k1, k2 in dec)))
        print('[Z] r=0: sum of u^2 over the same decades: %s   (constant per decade = logarithmic divergence, not l^2)'
              % ' / '.join('%.5g' % float(np.sum(u[k1:k2]**2)) for k1, k2 in dec))
        sc = int(np.sum(np.diff(np.sign(u[10**3:J - 3])) != 0))
        print('[Z] r=0: sign changes of u on [1e3,1e6]: %d;  Euler prediction sqrt(q0-1)/(2 pi) * ln(1e3) = %.2f' % (sc, math.sqrt(co[1] - 1)/(2*math.pi)*math.log((J - 3)/10**3)))
    else:
        sc = int(np.sum(np.diff(np.sign(u[10**4:J - 3])) != 0))
        print('[Z] r=1: fitted Q_j = %.5f sqrt(j) + %.4f (4 Delta^(1) = %.5f): elliptic, sign changes [1e4,1e6) %d (pred %.1f), sum u^2 to 1e5/1e6: %.6g / %.6g'
              % (co[0], co[1], 4*Delta_pred(Cpi_, 1, -0.25, 0.0), sc, 4*math.sqrt(Delta_pred(Cpi_, 1, -0.25, 0.0))*((J - 3)**0.25 - 10)/math.pi, float(np.sum(u[:10**5]**2)), float(np.sum(u[:J - 3]**2))))
print('\nTotal time %.1f s' % (time.time() - T0))
