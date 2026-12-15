#!/usr/bin/env python3
"""Evidence script for proofs/route-c-o3-countable-line-averaging.md (local sub-claim O3-COUNTABLE-LINE-AVERAGING).
NUM only: nothing here carries a conclusion of the proof file.
Sections: [S] symbolic identities; [U] uniformity of the first averaging in the number of lines;
[D] A-route line table; [A] elliptic countable proxy chains; [H] hyperbolic chains;
[X] pre-asymptotic runs: 29-line truncations (each satisfies (C), so Theorem B''' applies) of near-pi lacunary families
whose infinite versions satisfy sum|C_k| < inf but violate (C) for p <= 1 (labels revised after review O3CR-01/O3CR-08; numbers unchanged).
Run: python3 -I route-c-o3-cla-check.py  (numpy, sympy; double precision; a few minutes)."""
import math, sys, time
import numpy as np
import sympy as sp

def OM(g):
    return 4 * math.atan(g) - math.pi

def params(lam):
    rho2 = 8 * math.pi * lam ** 2
    return rho2, 2 * math.pi * lam ** 2 - 0.25, 2 * rho2

def section_S():
    print('[S] symbolic identities (sympy)')
    g, h, hm, w, P1, kap, j = sp.symbols('g h hm w P1 kappa j', positive=True)
    Pi = -w * g
    rho_q = (-g ** 2 + h - hm) / (kap * j)
    F = hm / (kap * j)
    F1 = h / (kap * (j + 1))
    om = 1 / (kap * j * w ** 2) - 1
    rho_rem = -om * Pi ** 2 + h / (kap * j * (j + 1))
    lhs = rho_q + P1 ** 2
    rhs = (P1 ** 2 - Pi ** 2) + (F1 - F) + rho_rem
    print('  (5.2) rho^q_j + Pi_{j+1}^2 = Delta(Pi^2 + F)_j + rho^rem_j (exact):', sp.simplify(lhs - rhs) == 0)
    gam = sp.symbols('gamma', positive=True)
    Om = 4 * sp.atan(gam) - sp.pi
    e1 = sp.simplify(sp.expand_trig(sp.cos(Om / 2)) - 2 * gam / (1 + gam ** 2))
    print('  cos(Omega_gamma/2) = 2 gamma/(1+gamma^2) (gamma>0; |Omega| for gamma<1 by symmetry):', e1 == 0,
          ' numeric max err over 200 gammas = %.1e' % max(abs(math.cos(abs(OM(x)) / 2) - 2 * x / (1 + x * x)) for x in np.exp(np.linspace(-4, 4, 200))))
    O = sp.symbols('Omega', positive=True)
    ratio = sp.simplify((2 * sp.sin(O / 2)) / (2 * sp.sin(O)) - 1 / (2 * sp.cos(O / 2)))
    print('  |e^{iO}-1|/|e^{2iO}-1| = 1/(2 cos(O/2)) on (0,pi):', ratio == 0)
    mu, k = sp.symbols('mu k', real=True)
    N = sp.Matrix([[mu, 1], [-(k + mu ** 2), -mu]])
    print('  Nhat^2 = -k I:', sp.simplify(N * N + k * sp.eye(2)) == sp.zeros(2))
    kk = sp.symbols('kk', positive=True)       # k = -kk < 0
    Nn = N.subs(k, -kk)
    ok = all(sp.simplify(Nn * sp.Matrix([1, -mu + s * sp.sqrt(kk)]) - s * sp.sqrt(kk) * sp.Matrix([1, -mu + s * sp.sqrt(kk)])) == sp.zeros(2, 1) for s in (1, -1))
    print('  k<0: eigenvectors (1, -mu +- sqrt|k|) for eigenvalues +- sqrt|k|:', ok)
    a, b, x11, x12, x21 = sp.symbols('a b x11 x12 x21')
    X = sp.Matrix([[x11, x12], [x21, 0]])
    Nil = lambda t: sp.Matrix([[0, 0], [t, 0]])
    D = (sp.eye(2) + Nil(a)) * X * (sp.eye(2) - Nil(b)) - X
    print('  pre-shear correction (O2 (31)) depends only on row 1 and X22=0:', sp.simplify(D - sp.Matrix([[-b * x12, 0], [a * x11 - a * b * x12, a * x12]])) == sp.zeros(2))
    Pj, Pj1, e, gq = sp.symbols('Pj Pj1 e gq')
    G = sp.Matrix([[-(Pj - Pj1), 1], [-(1 + gq), 0]])
    L1 = sp.eye(2) + Nil(-Pj1); Li = sp.eye(2) + Nil(Pj)
    Gp = sp.Matrix([[Pj1, 1], [-(1 + gq + Pj1 ** 2), -Pj1]])
    print('  shear: L_{j+1}(I+Nil(-pi_j))L_j^{-1} = I and L_{j+1} G L_j^{-1} = G\':', sp.simplify(L1 * (sp.eye(2) + Nil(-(Pj - Pj1))) * Li - sp.eye(2)) == sp.zeros(2), sp.simplify(L1 * G * Li - Gp) == sp.zeros(2))
    sys.stdout.flush()

def build(M, sigma, lines, olines):
    m = np.arange(M + 3, dtype=np.float64)
    al = np.sqrt((m + 1.0) * (m + sigma))
    d = np.zeros_like(m)
    sq = np.sqrt(m)
    for (C, Om, ph) in lines:
        d += C * sq * np.cos(Om * m + ph)
    for (C, Om, ph) in olines:
        d += C * np.cos(Om * m + ph)
    return al, d

def structure(lam, sigma, lines, olines, r, jlist, W=2000):
    """All quantities of section 5 on a window of W consecutive j at each j in jlist."""
    rho2, c, kappa = params(lam)
    jmax = max(jlist) + W + 5
    M = 2 * jmax + 10
    al, d = build(M, sigma, lines, olines)
    a = al + d
    j = np.arange(2, jmax + 3, dtype=np.float64)
    mj = (2 * j + r).astype(np.int64)
    s = lambda x: 2 * math.sqrt(kappa) * x ** 1.5
    eps = math.sqrt(kappa) / 2 / np.sqrt(j)
    A = a[mj] * a[mj + 1]
    Q = rho2 * mj + c + a[mj] * (a[mj + 1] - a[mj]) - a[mj - 1] * (a[mj - 1] - a[mj - 2])
    g = d[mj - 1] - d[mj - 2]
    gp = d[mj + 1] - d[mj]
    h = d[mj] * gp
    hm = d[mj - 2] * g
    w = al[mj - 1] / s(j - 1)
    Pi = -w * g
    Pi1 = np.append(Pi[1:], np.nan)
    pi_ = Pi - Pi1
    rho = (Q - s(j) * pi_ - kappa * j) / (kappa * j)
    Phi_aa = al[mj] * (al[mj + 1] - al[mj]) - al[mj - 1] * (al[mj - 1] - al[mj - 2])
    Phi_da = d[mj] * (al[mj + 1] - al[mj]) - d[mj - 1] * (al[mj - 1] - al[mj - 2])
    bfrak = (al[mj] - al[mj + 1]) * gp + (s(j) / s(j - 1) - 1) * al[mj - 1] * g
    rho_lin = (kappa / 2 * r + c + Phi_aa + Phi_da + bfrak) / (kappa * j)
    rho_q = (-g ** 2 + h - hm) / (kappa * j)
    F = hm / (kappa * j)
    F1 = np.append(F[1:], np.nan)
    om = 1.0 / (kappa * j * w ** 2) - 1
    rho_rem = -om * Pi ** 2 + h / (kappa * j * (j + 1))
    ident = rho_q + Pi1 ** 2 - ((Pi1 ** 2 - Pi ** 2) + (F1 - F) + rho_rem)
    split = rho - (rho_lin + rho_q)
    Mt = np.zeros((len(j), 2, 2))
    Mt[:, 0, 0] = 1 - Q / A; Mt[:, 0, 1] = s(j - 1) / A; Mt[:, 1, 0] = -Q / s(j); Mt[:, 1, 1] = s(j - 1) / s(j)
    Xlin = d[mj + 1] / al[mj + 1] + d[mj] / al[mj]
    E = np.zeros_like(Mt)
    E[:, 0, 0] = eps * pi_ * Xlin - kappa * j * (1 + rho) / (al[mj] * al[mj + 1])
    E[:, 0, 1] = -eps * Xlin
    E[:, 1, 0] = -eps * rho_lin
    E[:, 1, 1] = -1.5 / j
    Gq = np.zeros_like(Mt)
    Gq[:, 0, 0] = -pi_; Gq[:, 0, 1] = 1; Gq[:, 1, 0] = -(1 + rho_q)
    Nil = np.zeros_like(Mt); Nil[:, 1, 0] = -pi_
    I = np.eye(2)[None]
    R = Mt - (I + Nil + eps[:, None, None] * Gq + E)
    w1 = np.append(w[1:], np.nan)
    phi = lambda kind, x: np.sqrt(x) if kind == 's' else np.ones_like(x)
    mu = np.zeros_like(j); P = np.zeros_like(j)
    for (C, Om, ph, kind) in [(C, Om, ph, 's') for (C, Om, ph) in lines] + [(C, Om, ph, 'o') for (C, Om, ph) in olines]:
        if abs(Om) < 1e-14:
            continue
        if abs(Om - math.pi) < 1e-14:
            mu += 2 * w1 * phi(kind, mj + 1.0) * (-1) ** r * C * math.cos(ph)
            continue
        P += np.real(-w1 * phi(kind, mj + 1.0) * C * np.exp(1j * ph) * np.exp(1j * Om * mj) * (np.exp(1j * Om) - 1) / (np.exp(2j * Om) - 1))
    Y = np.zeros_like(Mt)
    Y[:, 0, 0] = P; Y[:, 1, 1] = -P; Y[:, 1, 0] = -(Pi ** 2 + F)
    Nbar = np.zeros_like(Mt)
    Nbar[:, 0, 0] = mu; Nbar[:, 0, 1] = 1; Nbar[:, 1, 0] = -1; Nbar[:, 1, 1] = -mu
    Gp = np.zeros_like(Mt)
    Gp[:, 0, 0] = Pi1; Gp[:, 0, 1] = 1; Gp[:, 1, 0] = -(1 + rho_q + Pi1 ** 2); Gp[:, 1, 1] = -Pi1
    L = np.zeros_like(Mt); L[:, 0, 0] = 1; L[:, 1, 1] = 1; L[:, 1, 0] = -Pi
    Linv = L.copy(); Linv[:, 1, 0] = Pi
    nrm = lambda X: np.abs(X).sum(axis=(1, 2))
    out = {}
    for jc in jlist:
        i0 = int(jc - 2); sl = slice(i0, i0 + W); sl1 = slice(i0 + 1, i0 + W + 1)
        M1 = np.einsum('nab,nbc,ncd->nad', L[sl1], Mt[sl], Linv[sl])
        E1 = np.einsum('nab,nbc,ncd->nad', L[sl1], E[sl], Linv[sl])
        rr = (Y[sl1] - Y[sl]) - (Gp[sl] - Nbar[sl])
        T = I + eps[sl, None, None] * Y[sl]
        T1 = I + eps[sl1, None, None] * Y[sl1]
        M2 = np.einsum('nab,nbc,ncd->nad', np.linalg.inv(T1), M1, T)
        E2 = E1 + (eps[sl] ** 2)[:, None, None] * (np.einsum('nab,nbc->nac', Gp[sl], Y[sl]) - np.einsum('nab,nbc->nac', Y[sl1], Nbar[sl]))
        audit_two = M2 - (I + eps[sl, None, None] * Nbar[sl] + E2)
        out[jc] = dict(ident=np.max(np.abs(ident[sl])), split=np.max(np.abs(split[sl])), R=np.max(nrm(R[sl])),
                       rr=np.max(nrm(rr)), Y=np.max(nrm(Y[sl])), E2=np.max(nrm(E2)), audit_two=np.max(nrm(audit_two)),
                       mu=float(np.mean(mu[sl])))
    return out, kappa

def section_U():
    print('[U] first averaging with the explicit Y of section 5 (window of 2000 consecutive j): uniform in the number of lines K')
    print('    columns: exact identity (5.2) and rho = rho^lin + rho^q (rounding); j^1.5|R| (Lemma 5.3 remainder); j|Delta Y-(G\'-Nbar)| ((D2));')
    print('    sup|Y|; j|E\'\'|; j^1.5|R\'\'| (step 2 remainder); mean shear mu vs mu_inf; Sigma_2 = sum_{k,l} |A_k||A_l|/|e^{2i(Om_k+-Om_l)}-1| (what a frequency-wise')
    print('    antiderivative of the quadratic part would need, |A_k| = sqrt(2/kappa)|C_k| sin(Om_k/2)); min second-order divisor')
    lam, sigma = 0.5, 0.5
    jl = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
    for K in (10, 40, 160):
        rng = np.random.default_rng(K)
        lines = [(0.3 * 0.75 ** k, 0.8 * 0.7 ** k, rng.uniform(0, 6.3)) for k in range(K)]                      # accumulating at 0
        lines += [(0.25 * 2.0 ** -k, math.pi / 2 - 0.5 / (k + 2), rng.uniform(0, 6.3)) for k in range(K // 2)]     # exact pi-resonant pairs
        lines += [(0.25 * 2.0 ** -k, math.pi / 2 + 0.5 / (k + 2), rng.uniform(0, 6.3)) for k in range(K // 2)]
        lines += [(0.5 / (k + 1) ** 2, math.pi / 3 + 0.5 / (k + 1) ** 3, rng.uniform(0, 6.3)) for k in range(K)]  # accumulating at pi/3: second-order divisors -> 0
        lines += [(0.2 / (k + 1) ** 3, math.pi - 0.5 / (k + 1), rng.uniform(0, 6.3)) for k in range(K)]           # accumulating at pi, (C) holds
        lines += [(0.3, math.pi, 0.4)]
        olines = [(0.2, 0.9, 0.1), (0.1, 0.0, 0.0)]
        rho2, c, kappa = params(lam)
        Cw = sum(abs(C) / math.cos(Om / 2) for (C, Om, ph) in lines if Om < math.pi - 1e-14) + sum(abs(C) for (C, Om, ph) in lines if Om >= math.pi - 1e-14)
        Oms = np.array([Om for (C, Om, ph) in lines]); Amp = np.array([math.sqrt(2 / kappa) * abs(C) * math.sin(Om / 2) for (C, Om, ph) in lines])
        S2 = 0.0; dmin = 1e9
        for sgn in (1, -1):
            dv = np.abs(np.exp(2j * (Oms[:, None] + sgn * Oms[None, :])) - 1)
            mask = dv > 1e-12
            S2 += float(np.sum((Amp[:, None] * Amp[None, :])[mask] / dv[mask]))
            dmin = min(dmin, float(np.min(dv[mask])))
        print('  K=%d: %d lines, (C) sum C_k w(Om_k) = %.4f, Sigma_2 = %.3e, min second-order divisor = %.2e' % (K, len(lines), Cw, S2, dmin))
        for r in (0, 1):
            out, kappa = structure(lam, sigma, lines, olines, r, jl)
            mu_inf = 2 * math.sqrt(2) * (-1) ** r * 0.3 * math.cos(0.4) / math.sqrt(kappa)
            for jc in jl:
                o = out[jc]
                print('    r=%d j=%.0e ident=%.1e split=%.1e j^1.5|R|=%.2f j|r_Y|=%.2f |Y|=%.2f j|E\'\'|=%.2f j^1.5|R\'\'|=%.2f mu=%+.5f (mu_inf %+.5f)' %
                      (r, jc, o['ident'], o['split'], o['R'] * jc ** 1.5, o['rr'] * jc, o['Y'], o['E2'] * jc, o['audit_two'] * jc ** 1.5, o['mu'], mu_inf))
            sys.stdout.flush()

def best_approx_log23(nmax):
    Lg = math.log(3) / math.log(2)
    out, best = [], 1e9
    for b in range(1, 40000):
        a = round(b * Lg)
        v = abs(a * math.log(2) - b * math.log(3))
        if v < best - 1e-15:
            best = v; out.append((a, b, v))
        if len(out) >= nmax:
            break
    return out

def section_D():
    print('[D] A-route line table for {2,3} (amplitudes: A-CLOSURE-DEFECT, NUM); weight w = 1/cos(Om/2) = (1+g^2)/(2g)')
    tab = [(2, 0.570), (3, 0.280), (6, 0.267), (1.5, 0.265), (4 / 3, 0.170), (9 / 8, 0.045), (32 / 27, 0.016)]
    tot = 0.0; totw = 0.0
    for g, C in tab:
        Om = abs(OM(g)); wgt = 1 / math.cos(Om / 2)
        tot += C; totw += C * wgt
        print('  gamma=%-9.6g Omega=%.5f  pi-Omega=%.5f  w=%.4f  (1+g^2)/(2g)=%.4f  C=%.3f  C*w=%.4f' % (g, Om, math.pi - Om, wgt, (1 + g * g) / (2 * g), C, C * wgt))
    print('  measured 7 lines: sum C = %.3f, sum C w = %.3f; no pi-line (|Omega_gamma|<pi); Omega_2+Omega_3-pi = %.1e (exact pair, harmless)' % (tot, totw, OM(2) + OM(3) - math.pi))
    fam = best_approx_log23(10)
    print('  near-1 family (record minima of |a log2 - b log3|, i.e. best approximations; the first two are 4/3, 9/8 of the measured table, the intermediate fraction 5/3 (32/27) is not among them): Omega = 2 gd(|log gamma|) -> 0, weight -> 1:')
    for (a, b, v) in fam:
        Om = 2 * math.atan(math.sinh(v))
        print('    a=%-6d b=%-6d |log gamma|=%.3e Omega=%.3e w=%.6f' % (a, b, v, Om, 1 / math.cos(Om / 2)))
    Oms = [abs(OM(g)) for g, _ in tab] + [2 * math.atan(math.sinh(v)) for (a, b, v) in fam]
    for n in (7, 10, 13, 17):
        dmin = min(abs(np.exp(2j * (Oms[p] + s * Oms[q])) - 1) for p in range(n) for q in range(n) for s in (1, -1) if abs(np.exp(2j * (Oms[p] + s * Oms[q])) - 1) > 1e-12)
        lab = 'the 7 measured lines' if n == 7 else '7 measured lines + first %d of the near-1 list; 4/3, 9/8 repeated' % (n - 7)
        print('  first %2d frequencies (%s): min nonzero second-order divisor |e^{2i(Om+-Om\')}-1| = %.3e' % (n, lab, dmin))
    sys.stdout.flush()

def lines_seq(M, spec, olines=()):
    m = np.arange(M + 3, dtype=np.float64)
    d = np.zeros_like(m); sq = np.sqrt(m)
    for (C, Om, ph) in spec:
        d += C * sq * np.cos(Om * m + ph)
    for (C, Om, ph) in olines:
        d += C * np.cos(Om * m + ph)
    return d

def run_chain(a, lam, r, z=0.0):
    rho2, c, kappa = params(lam)
    J = (len(a) - 3 - r) // 2 - 2
    j = np.arange(1, J + 1); m = 2 * j + r
    Da = a[1:] - a[:-1]
    Q = (a[m] * Da[m] - a[m - 1] * Da[m - 2] + rho2 * m + c - z).tolist()
    A = (a[m] * a[m + 1]).tolist()
    n = len(Q); xs = np.empty(n); logscale = np.zeros(n)
    x, y, ls = 1.0, 0.0, 0.0
    for k in range(n):
        xs[k] = x; logscale[k] = ls
        y = y - Q[k] * x; x = x + y / A[k]
        if abs(x) > 1e150:
            x *= 1e-150; y *= 1e-150; ls += 150 * math.log(10.0)
    return j, xs, logscale, kappa

def make_a(M, sig, spec, ol=(), eta=0.0, rng=None):
    m = np.arange(M + 3, dtype=np.float64)
    al = np.sqrt((m + 1) * (m + sig))
    a = al + lines_seq(M, spec, ol)
    if eta > 0:
        a = a + rng.uniform(-eta, eta, size=a.shape)
    tot = sum(abs(C) for C, _, _ in spec) + sum(abs(C) for C, _, _ in ol) + eta
    m0 = int(4 * (tot + 0.5) ** 2) + 8
    a[:m0] = al[:m0]
    assert np.all(a > 0)
    return a

def families(rng):
    pairs = []
    for k in range(30):
        th = 0.6 / (k + 1)
        pairs += [(1.0 * 0.6 ** k, math.pi / 2 - th, rng.uniform(0, 6.283)), (1.0 * 0.6 ** k, math.pi / 2 + th, rng.uniform(0, 6.283))]
    nearpi = [(0.25 / (k + 1) ** 3, math.pi - 0.6 / (k + 1), rng.uniform(0, 6.283)) for k in range(40)]
    near0 = [(0.5 * 0.7 ** k, 1.0 * 0.6 ** k, rng.uniform(0, 6.283)) for k in range(40)]
    return pairs, nearpi, near0

def section_A():
    print('[A] elliptic countable proxy chains (z=0, x_1=1, y_0=0, j<=1e6): k_meas from sign changes on [1e5,1e6]; envelope exponents on [1e4,9e4] and [1e5,9e5]; sum|u|^2 at 1e4,1e5,1e6')
    M = 2 * 10 ** 6 + 10
    rng = np.random.default_rng(2026)
    p23 = [(0.570, OM(2), 0.3), (0.280, OM(3), 1.7), (0.267, OM(6), -0.9), (0.265, OM(1.5), 2.4),
           (0.170, OM(4 / 3), 0.5), (0.045, OM(9 / 8), 1.2), (0.016, OM(32 / 27), -0.4)]
    ext, amp = [], 0.016
    for (a, b, v) in best_approx_log23(10):
        if (a, b) in {(2, 1), (3, 2)} or v > 0.2:
            continue
        amp *= 0.35
        ext.append((amp, 2 * math.atan(math.sinh(v)), rng.uniform(0, 6.283)))
    pairs, nearpi, near0 = families(rng)
    cases = [
        ('A0 archimedean control', 0.5, 0.3, [], ()),
        ('A1 P23 7 lines + near-1 tail (%d lines)' % len(ext), 0.5, 0.2, p23 + ext, ()),
        ('A1 same', 0.5, 1.0, p23 + ext, ()),
        ('A2 30 exact pi-resonant pairs, C up to 1', 0.5, 0.2, pairs, ()),
        ('A3 near-0(40)+near-pi(40,(C))+pairs+O(1) line', 1.5, 0.3, near0 + nearpi + pairs, ((0.2, 0.9, 0.1),)),
        ('A4 pi-line C=0.3 + near-pi(40) + near-0(40)', 0.5, 0.3, [(0.3, math.pi, 0.0)] + nearpi + near0, ()),
        ('A5 pi-line C=0.6 phi=1 + pairs', 2.0, 0.3, [(0.6, math.pi, 1.0)] + pairs, ()),
    ]
    for name, sig, lam, spec, ol in cases:
        a = make_a(M, sig, spec, ol)
        Cpi = sum(C * math.cos(ph) for (C, Om, ph) in spec if abs(Om - math.pi) < 1e-14)
        Cw = sum(abs(C) / math.cos(Om / 2) for (C, Om, ph) in spec if Om < math.pi - 1e-14) + sum(abs(C) for (C, Om, ph) in spec if Om >= math.pi - 1e-14)
        for r in (0, 1):
            j, xs, ls, kappa = run_chain(a, lam, r)
            k_pred = 1 - 8 * Cpi ** 2 / kappa
            lo, hi = 10 ** 5, 10 ** 6 - 10
            i1, i2 = np.searchsorted(j, lo), np.searchsorted(j, hi)
            sc = int(np.sum(np.sign(xs[i1:i2 - 1]) != np.sign(xs[i1 + 1:i2])))
            k_meas = (sc / (math.sqrt(kappa) * (math.sqrt(hi) - math.sqrt(lo)) / math.pi)) ** 2
            per = lambda jj: int(2 * math.pi / ((math.sqrt(kappa * max(k_meas, 1e-3)) / 2) / math.sqrt(jj))) + 1
            def env(jj):
                i = np.searchsorted(j, jj); p = per(jj)
                return np.max(np.abs(xs[max(0, i - p):i + p]))
            ee1 = math.log(env(9 * 10 ** 4) / env(10 ** 4)) / math.log(9.0)
            ee2 = math.log(env(9 * 10 ** 5) / env(10 ** 5)) / math.log(9.0)
            assert np.all(ls == 0.0), name
            su = [float(np.sum(xs[:np.searchsorted(j, t)] ** 2)) for t in (10 ** 4, 10 ** 5, 10 ** 6 - 10)]
            print('  %-47s sig=%.2f lam=%.1f r=%d (C)=%.3f k_pred=%.4f k_meas=%.4f env_exp=%.3f/%.3f sum|u|^2=%.5g,%.5g,%.5g' %
                  (name, sig, lam, r, Cw, k_pred, k_meas, ee1, ee2, su[0], su[1], su[2]))
            sys.stdout.flush()

def section_H():
    print('[H] hyperbolic countable chains (C_pi^2 > 2 pi lam^2): fit log|u_j| = A sqrt(j) + B log j + C0 on [1e5,1e6]; A_pred = sqrt(|k_inf| kappa)')
    M = 2 * 10 ** 6 + 10
    rng = np.random.default_rng(7)
    pairs, nearpi, near0 = families(rng)
    cases = [('H1 pi C=1.0 + near-0(40) + pairs(30)', 0.5, 0.3, [(1.0, math.pi, 0.0)] + near0 + pairs, 0.0),
             ('H2 pi C=1.2 phi=0.5 + near-pi(40) + near-0(40)', 2.0, 0.3, [(1.2, math.pi, 0.5)] + nearpi + near0, 0.0),
             ('H3 as H1 + random |e_sm|<=1', 0.5, 0.3, [(1.0, math.pi, 0.0)] + near0 + pairs, 1.0)]
    for name, sig, lam, spec, eta in cases:
        a = make_a(M, sig, spec, (), eta, rng)
        Cpi = sum(C * math.cos(ph) for (C, Om, ph) in spec if abs(Om - math.pi) < 1e-14)
        for r in (0, 1):
            j, xs, ls, kappa = run_chain(a, lam, r)
            k_pred = 1 - 8 * Cpi ** 2 / kappa
            i1, i2 = np.searchsorted(j, 10 ** 5), np.searchsorted(j, 10 ** 6 - 10)
            jj = j[i1:i2].astype(np.float64)
            lu = np.log(np.abs(xs[i1:i2])) + ls[i1:i2]
            sc = int(np.sum(np.sign(xs[i1:i2 - 1]) != np.sign(xs[i1 + 1:i2])))
            X = np.column_stack([np.sqrt(jj), np.log(jj), np.ones_like(jj)])
            coef, *_ = np.linalg.lstsq(X, lu, rcond=None)
            print('  %-48s sig=%.1f lam=%.1f r=%d k_pred=%+.4f A_pred=%.4f A_fit=%.4f B_fit=%+.3f log|u(1e6)|=%.1f sign changes=%d' %
                  (name, sig, lam, r, k_pred, math.sqrt(abs(k_pred) * kappa), coef[0], coef[1], lu[-1], sc))
            sys.stdout.flush()

def section_X():
    print('[X] PRE-ASYMPTOTIC: 29-line truncations (k=1..29) of Om_k = pi - 2^-k, C_k = A 2^(-p k); every truncation satisfies (C), so Theorem B\'\'\' applies and its envelope is eventually O(j^-3/4); random phases, C_pi = 0, lam = 0.3, sigma = 1/2.')
    print('    For the INFINITE family: sum|C_k| < inf for p>0; (C) holds iff p>1; sum_k C_k^2/(pi-Om_k) < inf iff p>1/2; the printed (C) is that of the computed truncation. Printed: log(max|u| j^(3/4)) over one WKB period at')
    print('    j = 1e2,3e2,...,1e6 (bounded <=> envelope O(j^-3/4)) and partial sums of |u|^2 at 1e3,1e4,1e5,1e6. Heuristic passage scale j_k ~ kappa/(4 eps_k^2).')
    M = 2 * 10 ** 6 + 10
    lam, sig = 0.3, 0.5
    for seed in (1, 2):
        rng = np.random.default_rng(seed)
        phases = rng.uniform(0, 2 * math.pi, size=40)
        for (A, p) in [(0.2, 0.5), (0.5, 0.5), (1.0, 0.5), (3.0, 0.5), (1.0, 0.75), (3.0, 0.75), (3.0, 1.0), (3.0, 1.5)]:
            spec = [(A * 2.0 ** (-p * k), math.pi - 2.0 ** -k, phases[k]) for k in range(1, 30)]
            a = make_a(M, sig, spec)
            C1 = sum(abs(C) for C, _, _ in spec)
            Cw = sum(abs(C) / math.cos(Om / 2) for (C, Om, ph) in spec)
            C2e = sum(C ** 2 / (math.pi - Om) for (C, Om, ph) in spec)
            j, xs, ls, kappa = run_chain(a, lam, 0)
            lu = np.log(np.abs(xs) + 1e-300) + ls
            res = []
            for J in (10 ** 2, 3 * 10 ** 2, 10 ** 3, 3 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6 - 10):
                i = np.searchsorted(j, J)
                pp = int(2 * math.pi * math.sqrt(J) / (math.sqrt(kappa) / 2)) + 1
                res.append(np.max(lu[max(0, i - pp):i + pp]) + 0.75 * math.log(J))
            su = [float(np.sum(np.exp(2 * lu[:np.searchsorted(j, t)]))) for t in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6 - 10)]
            print('  seed=%d A=%.1f p=%.2f r=0 sumC=%.2f (C)=%.3g sumC^2/eps=%.3g | %s | sum|u|^2: %s' %
                  (seed, A, p, C1, Cw, C2e, ' '.join('%.2f' % x for x in res), ' '.join('%.4g' % x for x in su)))
            sys.stdout.flush()

if __name__ == '__main__':
    t0 = time.time()
    section_S()
    section_D()
    section_U()
    section_A()
    section_H()
    section_X()
    print('[done] %.0f s' % (time.time() - t0))
