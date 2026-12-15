#!/usr/bin/env python3
"""O3 local evidence (NUM / symbolic checks; carries no conclusion of the proof file).

Proof file: ../proofs/route-c-o3-unified-chain-averaging.md
Sections:
  [S] sympy: exact identities (I1), (I2), the b_j identity (20)(21) [Lemma 6.1'(e)], the shear identities O2 (11)(12),
      the pre-shear identity O2 (31), eigen-structure of N_hat / N_inf (4), cond(V_inf) closed forms (7) and (18).
  [I] float check of (I1), (I2) on random sequences, both chains.
  [M] windowed means of Pi, rho + (S Pi)^2 for multi-line / staggered / pi/2 examples vs
      mu_inf = 2 sqrt2 (-1)^r C_pi / sqrt(kappa), k_inf = 1 - 8 C_pi^2 / kappa (Lemma 6.2').
  [A] elliptic chains: rotation-number estimate k_meas on [1e5, 1e6], envelope exponent, sum |u|^2.
  [H] hyperbolic chains (C_pi^2 > 2 pi lambda^2): growth rate of log|u_j| against sqrt(j)
      vs sqrt(|k_inf| kappa); also with a bounded unstructured perturbation of size 1.
  [D] divisor ratios |e^{i Om}-1| / |e^{2 i Om}-1| for the A-route line list (obstacle record, Section 10).
Run: python3 -I route-c-o3-unified-check.py   (about 20 seconds, double precision)
Equation numbers refer to the proof file after the full-review disposition (O3R-10).
"""
import math
import sys
import numpy as np
import sympy as sp

OM = lambda g: 4 * math.atan(g) - math.pi   # Omega_gamma = 4 arctan(gamma) - pi


def section_S():
    print('[S] symbolic identities')
    dm2, dm1, d0, dp1, al_m1, al_0, al_p1, s_jm1, s_j = sp.symbols('d_m2 d_m1 d_0 d_p1 al_m1 al_0 al_p1 s_jm1 s_j')
    # m = m_j ; g_j = d_{m-1}-d_{m-2} ; g_{j+1} = d_{m+1}-d_m
    g_j, g_j1 = dm1 - dm2, dp1 - d0
    Phi_ad = al_0 * (dp1 - d0) - al_m1 * (dm1 - dm2)
    print('  (I1) Phi(alpha,d)_{m_j} = alpha_{m_j} g_{j+1} - alpha_{m_j-1} g_j :',
          sp.simplify(Phi_ad - (al_0 * g_j1 - al_m1 * g_j)) == 0)
    Phi_dd = d0 * (dp1 - d0) - dm1 * (dm1 - dm2)
    h_j, h_jm1 = d0 * (dp1 - d0), dm2 * (dm1 - dm2)
    print('  (I2) Phi(d,d)_{m_j} + g_j^2 = h_j - h_{j-1}         :',
          sp.expand(Phi_dd + g_j ** 2 - (h_j - h_jm1)) == 0)
    # (20)(21): b_j := Phi(alpha,d) - s_j pi_j with Pi_j = -alpha_{m_j-1} g_j / s_{j-1}, Pi_{j+1} = -alpha_{m_j+1} g_{j+1} / s_j
    Pi_j, Pi_j1 = -al_m1 * g_j / s_jm1, -al_p1 * g_j1 / s_j
    pi_j = Pi_j - Pi_j1
    b_j = (al_0 - al_p1) * g_j1 + (s_j / s_jm1 - 1) * al_m1 * g_j
    print('  (20)(21) Phi(alpha,d) - s_j pi_j = b_j                :', sp.simplify(Phi_ad - s_j * pi_j - b_j) == 0)
    # shear identities with general Pi
    P0, P1, rho = sp.symbols('Pi_j Pi_j1 varrho')
    pij = P0 - P1
    I2 = sp.eye(2)
    Nil = lambda a: sp.Matrix([[0, 0], [a, 0]])
    Lj, Lj1inv = I2 + Nil(-P0), None
    Lj1 = I2 + Nil(-P1)
    Ljinv = I2 + Nil(P0)
    print('  O2 (11) L_{j+1}(I+Nil(-pi_j))L_j^{-1} = I             :',
          sp.simplify(Lj1 * (I2 + Nil(-pij)) * Ljinv - I2) == sp.zeros(2, 2))
    G = sp.Matrix([[-pij, 1], [-(1 + rho), 0]])
    Gp = sp.Matrix([[P1, 1], [-(1 + rho + P1 ** 2), -P1]])
    print('  O2 (12) L_{j+1} G_j L_j^{-1} = G_j\'                  :', sp.simplify(Lj1 * G * Ljinv - Gp) == sp.zeros(2, 2))
    # pre-shear identity O2 (31): (I+Nil(H1)) eps G (I-Nil(H0)) - eps G
    H0, H1, eps = sp.symbols('H_j H_j1 epsilon')
    lhs = (I2 + Nil(H1)) * eps * G * (I2 - Nil(H0)) - eps * G
    rhs = eps * sp.Matrix([[-H0, 0], [-H1 * (pij + H0), H1]])
    print('  O2 (31) pre-shear correction                            :', sp.simplify(lhs - rhs) == sp.zeros(2, 2))
    # N_hat eigen-structure
    mu, k = sp.symbols('mu k', real=True)
    N = sp.Matrix([[mu, 1], [-(k + mu ** 2), -mu]])
    x = sp.symbols('x')
    print('  N_hat: trace 0, det k, char poly x^2+k                :',
          sp.simplify(N.trace()) == 0, sp.simplify(N.det() - k) == 0,
          sp.expand(N.charpoly(x).as_expr() - (x ** 2 + k)) == 0)
    kp = sp.symbols('kp', positive=True)
    Nk = N.subs(k, kp)
    for sgn in (1, -1):
        v = sp.Matrix([1, -mu + sgn * sp.I * sp.sqrt(kp)])
        ok = sp.simplify(Nk * v - sgn * sp.I * sp.sqrt(kp) * v) == sp.zeros(2, 1)
        print('  N_hat v = %si sqrt(k) v, v=(1,-mu%si sqrt k)          : %s' % ('+' if sgn > 0 else '-', '+' if sgn > 0 else '-', ok))
    for sgn in (1, -1):   # hyperbolic: k = -kp
        Nh = N.subs(k, -kp)
        v = sp.Matrix([1, -mu + sgn * sp.sqrt(kp)])
        ok = sp.simplify(Nh * v - sgn * sp.sqrt(kp) * v) == sp.zeros(2, 1)
        print('  N_hat(k=-kp) v = %ssqrt(kp) v, v=(1,-mu%ssqrt kp)     : %s' % ('+' if sgn > 0 else '-', '+' if sgn > 0 else '-', ok))
    # cond(V_inf): V = [[1,1],[a, conj a]], a = -mu + i sqrt k ; det(V*V) = 4k ; eigenvalues (1+|a|^2) +- |1+a^2|
    a = -mu + sp.I * sp.sqrt(kp)
    V = sp.Matrix([[1, 1], [a, sp.conjugate(a)]])
    VV = sp.simplify(V.H * V)
    print('  det(V_inf^* V_inf) = 4k                                :', sp.simplify(VV.det() - 4 * kp) == 0)
    # closed form for mu^2 = q, k = 1-q : cond = (1+sqrt q)/sqrt(1-q)
    rng = np.random.default_rng(7)
    worst = 0.0
    for _ in range(200):
        q = rng.uniform(0, 0.98)
        r = rng.integers(0, 2)
        muv = (-1) ** r * math.sqrt(q)
        Vn = np.array([[1, 1], [-muv + 1j * math.sqrt(1 - q), -muv - 1j * math.sqrt(1 - q)]])
        sv = np.linalg.svd(Vn, compute_uv=False)
        worst = max(worst, abs(sv[0] / sv[1] - (1 + math.sqrt(q)) / math.sqrt(1 - q)))
    print('  (18) cond(V_inf) = (1+sqrt q)/sqrt(1-q), mu^2=q, k=1-q : max abs err %.2e over 200 samples' % worst)
    # general formula cond = (1+mu^2+k+sqrt((1+mu^2-k)^2+4 mu^2 k)) / (2 sqrt k)
    worst = 0.0
    for _ in range(200):
        muv, kv = rng.uniform(-3, 3), rng.uniform(0.01, 5)
        Vn = np.array([[1, 1], [-muv + 1j * math.sqrt(kv), -muv - 1j * math.sqrt(kv)]])
        sv = np.linalg.svd(Vn, compute_uv=False)
        f = (1 + muv ** 2 + kv + math.sqrt((1 + muv ** 2 - kv) ** 2 + 4 * muv ** 2 * kv)) / (2 * math.sqrt(kv))
        worst = max(worst, abs(sv[0] / sv[1] - f) / f)
    print('  (7) cond(V_inf) general closed form                     : max rel err %.2e over 200 samples' % worst)
    # staggered mean of g: c^pi_m = C sqrt(m): (-1)^{r-1}(c_{m_j-1}+c_{m_j-2}) vs -2 sqrt2 (-1)^r C sqrt(j)
    jj = sp.symbols('j', positive=True)
    for r in (0, 1):
        expr = (-1) ** (r - 1) * (sp.sqrt(2 * jj + r - 1) + sp.sqrt(2 * jj + r - 2))
        lim = sp.limit(expr / sp.sqrt(jj), jj, sp.oo)
        print('  r=%d: <g>_j / (C_pi sqrt j) -> %s (expected %s)' % (r, sp.nsimplify(lim), -2 * sp.sqrt(2) * (-1) ** r))
    sys.stdout.flush()


def section_I():
    print('[I] float check of (I1), (I2)')
    rng = np.random.default_rng(1)
    d = rng.normal(size=2000)
    al = rng.normal(size=2000)
    for r in (0, 1):
        mm = np.arange(2 + r, 1990, 2)
        Phi_ad = al[mm] * (d[mm + 1] - d[mm]) - al[mm - 1] * (d[mm - 1] - d[mm - 2])
        g, g1 = d[mm - 1] - d[mm - 2], d[mm + 1] - d[mm]
        e1 = np.max(np.abs(Phi_ad - (al[mm] * g1 - al[mm - 1] * g)))
        Phi_dd = d[mm] * (d[mm + 1] - d[mm]) - d[mm - 1] * (d[mm - 1] - d[mm - 2])
        h = lambda k: d[k] * (d[k + 1] - d[k])
        e2 = np.max(np.abs(Phi_dd + g ** 2 - (h(mm) - h(mm - 2))))
        print('  r=%d: max|(I1) error| = %.2e, max|(I2) error| = %.2e' % (r, e1, e2))
    sys.stdout.flush()


def alpha(M, sigma):
    m = np.arange(M + 3, dtype=np.float64)
    return np.sqrt((m + 1.0) * (m + sigma))


def lines(M, spec):
    m = np.arange(M + 3, dtype=np.float64)
    d = np.zeros_like(m)
    for (C, Om, phi) in spec:
        d += C * np.sqrt(m) * np.cos(Om * m + phi)
    return d


def params(lam):
    rho2 = 8 * math.pi * lam ** 2
    return rho2, 2 * math.pi * lam ** 2 - 0.25, 2 * rho2


def C_pi_of(spec):
    return sum(C * math.cos(phi) for (C, Om, phi) in spec if abs(Om - math.pi) < 1e-12)


def section_M():
    print('[M] windowed means (Hann window, length 2L+1) vs mu_inf, k_inf; d = sum of sqrt(m)-lines (+ O(1) lines)')
    M = 2 * 10 ** 6 + 20
    cases = [
        ('P23-like 4 lines', 0.5, 0.2, [(0.570, OM(2), 0.3), (0.280, OM(3), 1.7), (0.267, OM(6), -0.9), (0.265, OM(1.5), 2.4)], []),
        ('cross-resonant Om2,Om3 C=2,2', 0.5, 0.2, [(2.0, OM(2), 0.3), (2.0, OM(3), 1.1)], []),
        ('Om=pi/2 C=1.5 phi=pi/4', 0.5, 0.3, [(1.5, math.pi / 2, math.pi / 4)], []),
        ('Om=pi/2 C=1.5 phi=0', 0.5, 0.3, [(1.5, math.pi / 2, 0.0)], []),
        ('staggered C=1,phi=0 + Om2 C=2', 0.5, 1.0, [(1.0, math.pi, 0.0), (2.0, OM(2), 0.3)], []),
        ('staggered C=1.4,phi=pi/3 + Om3 C=1', 1.5, 0.5, [(1.4, math.pi, math.pi / 3), (1.0, OM(3), 0.7)], []),
        ('Om=0 C=0.5 + Om2 C=2 + O(1) lines', 0.5, 0.3, [(0.5, 0.0, 0.0), (2.0, OM(2), 0.3)], [(0.188, 2 * OM(2), 0.4), (1.0, 0.0, 0.0)]),
    ]
    for name, sig, lam, spec, o1 in cases:
        rho2, c, kappa = params(lam)
        m = np.arange(M + 3, dtype=np.float64)
        d = lines(M, spec)
        for (B, Om, phi) in o1:
            d += B * np.cos(Om * m + phi)
        al = alpha(M, sig)
        a = al + d
        Cpi = C_pi_of(spec)
        k_pred = 1 - 8 * Cpi ** 2 / kappa
        for r in (0, 1):
            J = (M - r) // 2 - 4
            j = np.arange(2, J + 1, dtype=np.float64)
            mj = (2 * j + r).astype(np.int64)
            s = 2 * math.sqrt(kappa) * j ** 1.5
            s_m1 = 2 * math.sqrt(kappa) * (j - 1) ** 1.5
            g = d[mj - 1] - d[mj - 2]
            Pi = -al[mj - 1] * g / s_m1                     # Pi_j, j = 2..J
            Da = a[1:] - a[:-1]
            Q = rho2 * mj + c + a[mj] * Da[mj] - a[mj - 1] * Da[mj - 2]
            pi_ = Pi[:-1] - Pi[1:]                          # pi_j for j = 2..J-1
            varrho = (Q[:-1] - s[:-1] * pi_ - kappa * j[:-1]) / (kappa * j[:-1])
            SPi = Pi[1:]                                    # (S Pi)_j
            mu_pred = 2 * math.sqrt(2) * (-1) ** r * Cpi / math.sqrt(kappa)
            out = []
            for Jc in (10 ** 4, 10 ** 5, 9 * 10 ** 5):
                L = min(20000, Jc // 3)
                i0 = Jc - 2
                w = np.hanning(2 * L + 1)
                w /= w.sum()
                sl = slice(i0 - L, i0 + L + 1)
                mu_w = float(np.dot(w, SPi[sl]))
                mix = float(np.dot(w, varrho[sl] + SPi[sl] ** 2))
                k_w = 1 + mix - mu_w ** 2
                out.append('J=%.0e: mu=%.4f(pred %.4f) <rho+(SPi)^2>=%+.2e k=%.4f' % (Jc, mu_w, mu_pred, mix, k_w))
            print('  %-36s sig=%.2f lam=%.1f r=%d k_pred=%.4f' % (name, sig, lam, r, k_pred))
            for o in out:
                print('      ' + o)
        sys.stdout.flush()


def run_chain(a, lam, r, z=0.0, hyper=False):
    rho2, c, kappa = params(lam)
    J = (len(a) - 3 - r) // 2 - 2
    j = np.arange(1, J + 1)
    m = 2 * j + r
    Da = a[1:] - a[:-1]
    Q = (a[m] * Da[m] - a[m - 1] * Da[m - 2] + rho2 * m + c - z).tolist()
    A = (a[m] * a[m + 1]).tolist()
    n = len(Q)
    xs = np.empty(n)
    logscale = np.zeros(n)
    x, y, ls = 1.0, 0.0, 0.0
    for k in range(n):
        xs[k] = x
        logscale[k] = ls
        y = y - Q[k] * x
        x = x + y / A[k]
        if abs(x) > 1e150:
            x *= 1e-150
            y *= 1e-150
            ls += 150 * math.log(10.0)
    return j, xs, logscale, kappa


def section_A():
    print('[A] elliptic chains (z=0, x_1=1, y_0=0, j up to ~1e6): k_meas from sign changes on [1e5,1e6]; envelope exponent; partial sums of |u|^2 at j=1e4,1e5,1e6')
    M = 2 * 10 ** 6 + 10
    p23 = [(0.570, OM(2), 0.3), (0.280, OM(3), 1.7), (0.267, OM(6), -0.9), (0.265, OM(1.5), 2.4),
           (0.170, OM(4 / 3), 0.5), (0.045, OM(9 / 8), 1.2), (0.016, OM(32 / 27), -0.4)]
    cases = [
        ('P23-like 7 lines', 0.5, 0.2, p23, 0.0),
        ('P23-like 7 lines', 0.5, 1.0, p23, 0.0),
        ('cross-resonant Om2,Om3 C=2,2', 0.5, 0.2, [(2.0, OM(2), 0.3), (2.0, OM(3), 1.1)], 0.0),
        ('Om=pi/2 C=1.5 phi=pi/4', 0.5, 0.3, [(1.5, math.pi / 2, math.pi / 4)], 0.0),
        ('Om=pi/2 C=1.5 phi=0', 0.5, 0.3, [(1.5, math.pi / 2, 0.0)], 0.0),
        ('Om=0 C=0.5 + Om2 C=2', 0.5, 0.3, [(0.5, 0.0, 0.0), (2.0, OM(2), 0.3)], 0.0),
        ('archimedean sigma=0.25', 0.25, 0.3, [], 0.0),
        ('archimedean sigma=2', 2.0, 0.3, [], 0.0),
        ('sigma=2 + Om2 C=2 + Om3 C=1', 2.0, 0.3, [(2.0, OM(2), 0.3), (1.0, OM(3), 1.1)], 0.0),
        ('staggered C_pi=0.5 + Om2 C=2', 0.5, 1.0, [(0.5, math.pi, 0.0), (2.0, OM(2), 0.3)], 0.0),
        ('staggered C_pi=1.4 + Om2 C=2', 0.5, 1.0, [(1.4, math.pi, 0.0), (2.0, OM(2), 0.3)], 0.0),
        ('staggered C=1.4 phi=pi/3 + Om3 C=1', 1.5, 0.5, [(1.4, math.pi, math.pi / 3), (1.0, OM(3), 0.7)], 0.0),
        ('eta: P23 4 lines + random |e_sm|<=0.05', 0.5, 0.5, p23[:4], 0.05),
    ]
    rng = np.random.default_rng(11)
    for name, sig, lam, spec, eta in cases:
        al = alpha(M, sig)
        a = al + lines(M, spec)
        if eta > 0:
            a = a + rng.uniform(-eta, eta, size=a.shape)
        m0 = int(4 * (sum(abs(C) for C, _, _ in spec) + 0.5) ** 2) + 8
        a[:m0] = al[:m0]
        assert np.all(a > 0), name
        Cpi = C_pi_of(spec)
        for r in (0, 1):
            j, xs, ls, kappa = run_chain(a, lam, r)
            k_pred = 1 - 8 * Cpi ** 2 / kappa
            lo, hi = 10 ** 5, 10 ** 6 - 10
            i1, i2 = np.searchsorted(j, lo), np.searchsorted(j, hi)
            sc = int(np.sum(np.sign(xs[i1:i2 - 1]) != np.sign(xs[i1 + 1:i2])))
            k_meas = (sc / (math.sqrt(kappa) * (math.sqrt(hi) - math.sqrt(lo)) / math.pi)) ** 2
            per = lambda jj: int(2 * math.pi / ((math.sqrt(kappa * max(k_meas, 1e-3)) / 2) / math.sqrt(jj))) + 1

            def env(jj):
                i = np.searchsorted(j, jj)
                p = per(jj)
                return np.max(np.abs(xs[max(0, i - p):i + p]))
            ee = math.log(env(9 * 10 ** 5) / env(10 ** 5)) / math.log(9.0)
            assert np.all(ls == 0.0)
            su = [float(np.sum(xs[:np.searchsorted(j, t)] ** 2)) for t in (10 ** 4, 10 ** 5, 10 ** 6 - 10)]
            print('  %-40s sig=%.2f lam=%.1f r=%d k_pred=%.4f k_meas=%.4f env_exp=%.3f sum|u|^2=%.4g,%.4g,%.4g' %
                  (name, sig, lam, r, k_pred, k_meas, ee, su[0], su[1], su[2]))
            sys.stdout.flush()


def section_H():
    print('[H] hyperbolic chains (C_pi^2 > 2 pi lam^2): fit log|u_j| = A sqrt(j) + B log j + C0 on [1e5,1e6]; predicted A = sqrt(|k_inf| kappa)')
    M = 2 * 10 ** 6 + 10
    cases = [
        ('staggered C_pi=1.0 + Om2 C=2 + Om3 C=1', 0.5, 0.3, [(1.0, math.pi, 0.0), (2.0, OM(2), 0.3), (1.0, OM(3), 1.1)], 0.0),
        ('staggered C_pi=0.9 + Om=pi/2 C=1', 0.5, 0.3, [(0.9, math.pi, 0.0), (1.0, math.pi / 2, 0.4)], 0.0),
        ('staggered C=2,phi=pi/4 (C_pi=1.414) sigma=2', 2.0, 0.4, [(2.0, math.pi, math.pi / 4)], 0.0),
        ('as first + random |e_sm|<=1', 0.5, 0.3, [(1.0, math.pi, 0.0), (2.0, OM(2), 0.3), (1.0, OM(3), 1.1)], 1.0),
    ]
    rng = np.random.default_rng(5)
    for name, sig, lam, spec, eta in cases:
        al = alpha(M, sig)
        a = al + lines(M, spec)
        if eta > 0:
            a = a + rng.uniform(-eta, eta, size=a.shape)
        m0 = int(4 * (sum(abs(C) for C, _, _ in spec) + eta + 0.5) ** 2) + 8
        a[:m0] = al[:m0]
        assert np.all(a > 0), name
        Cpi = C_pi_of(spec)
        for r in (0, 1):
            j, xs, ls, kappa = run_chain(a, lam, r)
            k_pred = 1 - 8 * Cpi ** 2 / kappa
            i1, i2 = np.searchsorted(j, 10 ** 5), np.searchsorted(j, 10 ** 6 - 10)
            jj = j[i1:i2].astype(np.float64)
            lu = np.log(np.abs(xs[i1:i2])) + ls[i1:i2]
            sc = int(np.sum(np.sign(xs[i1:i2 - 1]) != np.sign(xs[i1 + 1:i2])))
            X = np.column_stack([np.sqrt(jj), np.log(jj), np.ones_like(jj)])
            coef, *_ = np.linalg.lstsq(X, lu, rcond=None)
            print('  %-44s sig=%.2f lam=%.1f r=%d k_pred=%+.4f A_pred=%.4f A_fit=%.4f B_fit=%+.3f log|u| at 1e6=%.1f sign changes on [1e5,1e6]=%d' %
                  (name, sig, lam, r, k_pred, math.sqrt(abs(k_pred) * kappa), coef[0], coef[1], lu[-1], sc))
            sys.stdout.flush()


def section_D():
    print('[D] A-route line list (A-CLOSURE-DEFECT, NUM amplitudes for {2,3}): Omega_gamma, 2 Omega mod 2pi, ratio |e^{iOm}-1|/|e^{2iOm}-1| = 1/(2|cos(Om/2)|)')
    for g in (2, 3, 6, 1.5, 4 / 3, 9 / 8, 32 / 27, 2 ** 19 / 3 ** 12):
        Om = OM(g)
        print('  gamma=%-10.6g Omega=%+.5f  |Omega|<pi:%s  2Omega mod 2pi=%.5f  ratio=%.4f' %
              (g, Om, abs(Om) < math.pi, (2 * Om) % (2 * math.pi), 1 / (2 * abs(math.cos(Om / 2)))))
    print('  Omega_2+Omega_3-pi = %.2e' % (OM(2) + OM(3) - math.pi))


if __name__ == '__main__':
    np.set_printoptions(precision=6)
    section_S()
    section_I()
    section_D()
    section_M()
    section_A()
    section_H()
    print('[done]')
