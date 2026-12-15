#!/usr/bin/env python3
"""Evidence script for proofs/route-c-o3-countable-line-boundary-data.md (local sub-claim O3-COUNTABLE-LINE-BOUNDARY-DATA).
NUM only: nothing here carries a conclusion of the proof file.
Sections: [S] algebraic identities (conjugate symmetry, Harris-Lutz identity, Gaussian-rational form of e^{i Omega_gamma});
[T1] non-chirped tail sums (Lemma 3.1); [T2] chirped tail sums (Lemma 3.2), including the sharpness of j^(-1/4);
[M] abstract model of Lemma 4.1 (diagonal drift factor and off-diagonal Harris-Lutz step);
[C] countable-line chains: window second moments, the Gram identity with w_* = 2 sqrt(kappa k_inf), cross-z Wronskians, envelope plateau,
    slopes of the window moments; C5 has a summable e_sm, C6-C8 are outside the class (i.i.d. noise; the resonant remainders of Remark 5.3);
[D] Liouville lower bounds for combination frequencies of the A-route {2,3} table.
Run: python3 -I route-c-o3-clbd-check.py  (numpy, sympy, mpmath; double precision except [S3]/[D] which use exact integers)."""
import math, sys, time, itertools
import numpy as np
import sympy as sp
import mpmath as mpm

T0 = time.time()

def OM(g):
    return 4 * math.atan(g) - math.pi

def params(lam):
    rho2 = 8 * math.pi * lam ** 2
    return rho2, 2 * math.pi * lam ** 2 - 0.25, 16 * math.pi * lam ** 2

# ---------------------------------------------------------------- [S]
def section_S():
    print('[S] algebraic identities')
    rng = np.random.default_rng(1)
    J = np.array([[0, 1], [1, 0]])
    err1 = 0.0
    for _ in range(200):
        A = rng.normal(size=(2, 2)); v = rng.normal(size=2) + 1j * rng.normal(size=2)
        V = np.column_stack([v, v.conj()]); B = np.linalg.solve(V, A @ V)
        err1 = max(err1, np.abs(B.conj() - J @ B @ J).max())
    print('  S1 conj(V^-1 A V) = J (V^-1 A V) J for real A, V=[v, conj v]: max error %.1e' % err1)
    err2 = 0.0
    for _ in range(200):
        e = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); r = 0.1 * (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
        ed = np.diag(np.diag(e)); eo = e - ed
        Q0 = 0.2 * (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))); Q0 = Q0 - np.diag(np.diag(Q0)); Q1 = Q0 + eo
        I = np.eye(2)
        lhs = np.linalg.solve(I + Q1, (I + e + r) @ (I + Q0))
        rp = (np.linalg.inv(I + Q1) - I) @ ed + np.linalg.solve(I + Q1, r + (e + r) @ Q0)
        err2 = max(err2, np.abs(lhs - (I + ed + rp)).max())
    print('  S2 (I+Q_{j+1})^-1 (I+e+r)(I+Q_j) = I + e^d + r\'  when Q_{j+1}-Q_j = e^o: max error %.1e' % err2)
    ok3 = True
    for (p, q) in [(2, 1), (3, 1), (6, 1), (3, 2), (4, 3), (9, 8), (32, 27)]:
        g = p / q; lhs = complex(math.cos(OM(g)), math.sin(OM(g))); z = complex(q, p) / complex(q, -p)
        ok3 &= abs(lhs + z * z) < 1e-13
    w = sp.symbols('w'); e11, e12, e21, e22 = sp.symbols('e11 e12 e21 e22')
    V = sp.Matrix([[1, 1], [sp.I, -sp.I]]); E = sp.Matrix([[e11, e12], [e21, e22]])
    x11 = sp.simplify((V.inv() * E * V)[0, 0] - (sp.Rational(1, 2) * (e11 + e22) + sp.I / 2 * (e12 - e21)))
    print('  S3 e^{i Omega_gamma} = -((q+ip)/(q-ip))^2 for gamma=p/q in the measured table: %s; (V_inf^-1 E V_inf)_11 - [(e11+e22)/2 + i(e12-e21)/2] (mu=0,k=1) = %s' % (ok3, x11))
    sys.stdout.flush()

# ---------------------------------------------------------------- [T1]
def section_T1():
    print('[T1] Lemma 3.1: T_j(nu) = sum_{i>=j} e^{i nu i}/i versus m_j(nu) := min{1/(j d), 1+log+(1/(j d))}, d=|e^{i nu}-1|')
    rmax, rmin, arg_max, arg_min = 0.0, 1e9, None, None
    for nu in [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.1, 0.5, 1.0, 2.0, 3.0, math.pi]:
        z = mpm.e ** (1j * nu); full = -mpm.log(1 - z)
        head = mpm.mpf(0); jprev = 1
        for j in [1, 3, 10, 30, 100, 300, 1000, 3000, 10 ** 4, 3 * 10 ** 4]:
            head += mpm.fsum([z ** i / i for i in range(jprev, j)]); jprev = j
            T = abs(full - head); d = abs(z - 1); x = 1 / (j * d)
            m = min(x, 1 + max(0, math.log(x)))
            r = float(T / m)
            if r > rmax: rmax, arg_max = r, (nu, j)
            if r < rmin: rmin, arg_min = r, (nu, j)
    print('  ratio |T_j|/m_j: max %.3f at (nu,j)=%s, min %.3f at %s (Lemma 3.1 gives ratio <= 5; here ||c||_{-1,1} = 1)' % (rmax, arg_max, rmin, arg_min))
    sys.stdout.flush()

# ---------------------------------------------------------------- [T2]
def section_T2():
    print('[T2] Lemma 3.2: chirped partial tails S(j,N) = sum_{j<=i<N} c_i e^{i(nu i - 2 Theta_i)}, theta_i = th_inf i^(-1/2) + 0.3/i, c_i = 1/i, N <= 1e7')
    Nmax = 10 ** 7
    i = np.arange(1, Nmax + 1, dtype=np.float64)
    for th_inf in (0.5, 2.0):
        theta = th_inf / np.sqrt(i) + 0.3 / i
        Theta = np.concatenate([[0.0], np.cumsum(theta)[:-1]])
        c = 1.0 / i
        js = [10, 100, 1000, 10 ** 4, 10 ** 5]
        sup = {j: (0.0, None) for j in js}
        nus = sorted(set([2 * (th_inf / math.sqrt(t) + 0.3 / t) for t in np.unique(np.geomspace(5, 5 * 10 ** 6, 110).astype(int))] + list(np.geomspace(1e-5, 3.0, 30)) + list(-np.geomspace(1e-5, 3.0, 12))))
        for nu in nus:
            S = np.concatenate([[0.0], np.cumsum(c * np.exp(1j * (nu * i - 2 * Theta)))])
            for j in js:
                tail = np.abs(S[j:] - S[j - 1]).max()
                v = tail * j ** 0.25
                if v > sup[j][0]:
                    sup[j] = (v, nu)
        print('  th_inf=%.1f: sup_{nu,N} j^(1/4)|S(j,N)| = ' % th_inf + ', '.join('j=%d: %.3f (nu=%.2e)' % (j, sup[j][0], sup[j][1]) for j in js))
        js2 = [100, 1000, 10 ** 4, 10 ** 5]
        out = []
        for j in js2:
            nu = 2 * (th_inf / math.sqrt(4 * j) + 0.3 / (4 * j))
            S = np.concatenate([[0.0], np.cumsum(c * np.exp(1j * (nu * i - 2 * Theta)))])
            out.append('j=%d: %.3f' % (j, np.abs(S[16 * j] - S[j - 1]) * j ** 0.25))
        print('    sharpness: nu = 2 theta_{4j} (stationary point at 4j), j^(1/4)|S(j,16j+1)| (sum over j<=i<=16j) = ' + ', '.join(out))
        sys.stdout.flush()

# ---------------------------------------------------------------- [M]
def section_M():
    print('[M] abstract model z_{j+1} = (D_j + E_j) z_j of Lemma 4.1: D_j = (1-3/(4j)) diag(e^{i th_j}, e^{-i th_j}), th_j = 0.8 j^(-1/2);')
    print('    E_j = [[X_j, Y_j],[conj Y_j, conj X_j]], X_j = (1/j) sum_n x_n e^{i nu_n j}, Y_j = (1/j) sum_n y_n e^{i nu_n j} (so J conj(E) J = E: the second row carries e^{-i nu_n j}),')
    print('    nu_n = 2^(-n) (n<=24) and 0.7, |x_n|,|y_n| ~ n^(-2); prediction: Gamma_j^-1 Phi_j^-1 z_j converges, Phi_j^-1 z_j drifts in phase by arg gamma_j')
    N = 4 * 10 ** 6; j0 = 50
    rng = np.random.default_rng(5)
    nus = np.array([2.0 ** (-n) for n in range(1, 25)] + [0.7])
    xs_ = (rng.normal(size=len(nus)) + 1j * rng.normal(size=len(nus))) * 0.6 / np.arange(1, len(nus) + 1) ** 2
    ys_ = (rng.normal(size=len(nus)) + 1j * rng.normal(size=len(nus))) * 0.6 / np.arange(1, len(nus) + 1) ** 2
    jj = np.arange(j0, N, dtype=np.float64)
    X = np.zeros(len(jj), dtype=complex); Y = np.zeros(len(jj), dtype=complex)
    for nu, x, y in zip(nus, xs_, ys_):
        e = np.exp(1j * nu * jj)
        X += x * e; Y += y * e
    X /= jj; Y /= jj
    th = 0.8 / np.sqrt(jj); mod = 1 - 0.75 / jj
    lam = mod * np.exp(1j * th)
    Xl, Yl, lal = X.tolist(), Y.tolist(), lam.tolist()
    marks = {10 ** 4, 10 ** 5, 10 ** 6, 2 * 10 ** 6, N - 1}
    z1, z2 = 1.0 + 0j, 0.3 - 0.2j
    Theta = 0.0; logp = 0.0; gam = 1.0 + 0j
    out = []
    for k in range(len(jj)):
        x, y, l = Xl[k], Yl[k], lal[k]
        z1, z2 = (l + x) * z1 + y * z2, y.conjugate() * z1 + (l.conjugate() + x.conjugate()) * z2
        gam *= (1 + x / l)
        Theta += th[k]; logp += math.log(mod[k])
        jn = j0 + k + 1
        if jn in marks:
            p = math.exp(logp)
            a1 = z1 * complex(math.cos(Theta), -math.sin(Theta)) / p
            out.append((jn, a1 / gam, a1, math.atan2(gam.imag, gam.real), abs(gam)))
    for (jn, a, b, drift, mg) in out:
        print('    j=%8d  (Gamma^-1 Phi^-1 z)_1 = %+.6f%+.6fi   (Phi^-1 z)_1 = %+.6f%+.6fi   arg gamma_j = %+.5f  |gamma_j| = %.5f' %
              (jn, a.real, a.imag, b.real, b.imag, drift, mg))
    sys.stdout.flush()

# ---------------------------------------------------------------- [C]
def lines_seq(M, spec, olines=()):
    m = np.arange(M + 3, dtype=np.float64)
    d = np.zeros_like(m); sq = np.sqrt(m)
    for (C, Om, ph) in spec:
        d += C * sq * np.cos(Om * m + ph)
    for (C, Om, ph) in olines:
        d += C * np.cos(Om * m + ph)
    return d

def make_a(M, sig, spec, ol=(), esm=None):
    m = np.arange(M + 3, dtype=np.float64)
    al = np.sqrt((m + 1) * (m + sig))
    a = al + lines_seq(M, spec, ol)
    if esm is not None:
        a = a + esm(m)
    tot = sum(abs(C) for C, _, _ in spec) + sum(abs(C) for C, _, _ in ol)
    m0 = int(4 * (tot + 0.5) ** 2) + 8
    a[:m0] = al[:m0]
    assert np.all(a > 0)
    return a

def run_chain(a, lam, r, z=0.0, init=(1.0, 0.0)):
    rho2, c, kappa = params(lam)
    J = (len(a) - 3 - r) // 2 - 2
    j = np.arange(1, J + 1); m = 2 * j + r
    Da = a[1:] - a[:-1]
    Q = (a[m] * Da[m] - a[m - 1] * Da[m - 2] + rho2 * m + c - z).tolist()
    A = (a[m] * a[m + 1]).tolist()
    n = len(Q); xs = np.empty(n); ys = np.empty(n)
    x, y = init
    for k in range(n):
        xs[k] = x
        y = y - Q[k] * x; x = x + y / A[k]
        ys[k] = y
    return j, xs, ys, np.array(A), kappa

def section_C():
    print('[C] countable-line chains, eta=0 or summable e_sm (two real solutions u: x_1=1,y_0=0 and v: x_1=0,y_0=1 at z=0; v5 at z=5); C6, C7, C8 are controls OUTSIDE the class (H3+ fails):')
    print('    M_ab(J) = mean_{J<=j<2J} j^(3/2) a_j b_j; Gram ratio G(J) := 4(M_uu M_vv - M_uv^2) w_*^2 / W(u,v)^2 (Theorem C(b)(c) predicts -> 1);')
    print('    env(J) = max_{window} j^(3/4)|u_j| / sqrt(2 M_uu(J)) (-> 1); cross-z Wronskian W_n(u, v5) at n = 1e4,1e5,1e6;')
    print('    slopes s_ab := d log M_ab / d log J and p_ab := d log M_ab / d log log(1.5J), least squares over the four windows (boundary values predict both -> 0); rho(J) := M_uv/sqrt(M_uu M_vv)')
    print('    heuristic of Remark 5.3 for C7/C8: resonant e_sm shifts the two power laws by +-eta_m/2, so s_uu, s_vv -> 0.2 (C7) and p_uu, p_vv -> 1 (C8), rho -> +-1, while G stays 1')
    M = 2 * 10 ** 6 + 10
    rng = np.random.default_rng(2027)
    p23 = [(0.570, OM(2), 0.3), (0.280, OM(3), 1.7), (0.267, OM(6), -0.9), (0.265, OM(1.5), 2.4),
           (0.170, OM(4 / 3), 0.5), (0.045, OM(9 / 8), 1.2), (0.016, OM(32 / 27), -0.4)]
    near1 = [(0.016 * 0.35 ** (k + 1), 2 * math.atan(math.sinh(v)), rng.uniform(0, 6.283)) for k, v in enumerate([5.212e-02, 1.355e-02, 1.146e-02, 2.088e-03, 1.022e-03, 4.365e-05, 1.819e-05, 7.265e-06])]
    near0slow = [(0.6 / (k + 1) ** 2, math.exp(-(k + 1) ** 1.5), 1.5707) for k in range(12)]
    pairs = []
    for k in range(25):
        th = 0.6 / (k + 1)
        pairs += [(0.8 * 0.6 ** k, math.pi / 2 - th, rng.uniform(0, 6.283)), (0.8 * 0.6 ** k, math.pi / 2 - th + 1e-3 * 0.5 ** k, rng.uniform(0, 6.283))]
    nearpi = [(0.25 / (k + 1) ** 3, math.pi - 0.6 / (k + 1), rng.uniform(0, 6.283)) for k in range(40)]
    cases = [('C1 P23 7 lines + 8 near-1 lines', 0.5, 0.2, p23 + near1, (), 0.0),
             ('C2 12 near-0 lines, C_k=0.6/k^2, Omega_k=exp(-k^1.5)', 0.5, 0.3, near0slow, (), 0.0),
             ('C3 25 close pairs (gap 1e-3 2^-k) + 40 near-pi', 1.5, 0.3, pairs + nearpi, ((0.2, 0.9, 0.1),), 0.0),
             ('C4 pi-line C=0.3 + near-pi(40) + near-0(12)', 0.5, 0.3, [(0.3, math.pi, 0.0)] + nearpi + near0slow, (), 0.0),
             ('C5 as C1 + e_sm = 0.8 U(-1,1) m^(-1/2)  [(H3+)]', 0.5, 0.2, p23 + near1, (), 'dec'),
             ('C6 outside: as C1 + e_sm = 0.8 U(-1,1) i.i.d. [eta=0.8]', 0.5, 0.2, p23 + near1, (), 'flat'),
             ('C7 outside: no lines + e_sm = 0.2(-1)^m cos(sqrt(2 kappa m)) [resonant, eta=0.2]', 0.5, 0.3, [], (), 'res'),
             ('C8 outside: no lines + e_sm = (-1)^m cos(sqrt(2 kappa m))/log m [resonant, e_sm -> 0]', 0.5, 0.3, [], (), 'reslog')]
    rng2 = np.random.default_rng(99)
    noise = rng2.uniform(-1, 1, size=M + 3)
    for name, sig, lam, spec, ol, kind in cases:
        esm = None
        if kind == 'dec':
            esm = lambda m: 0.8 * noise[:len(m)] / np.sqrt(np.maximum(m, 1.0))
        elif kind == 'flat':
            esm = lambda m: 0.8 * noise[:len(m)]
        elif kind == 'res':
            kap = params(lam)[2]
            esm = lambda m: 0.2 * np.where(np.arange(len(m)) % 2 == 0, 1.0, -1.0) * np.cos(np.sqrt(2 * kap * m))
        elif kind == 'reslog':
            kap = params(lam)[2]
            esm = lambda m: np.where(np.arange(len(m)) % 2 == 0, 1.0, -1.0) * np.cos(np.sqrt(2 * kap * m)) / np.log(np.maximum(m, 3.0))
        a = make_a(M, sig, spec, ol, esm)
        Cpi = sum(C * math.cos(ph) for (C, Om, ph) in spec if abs(Om - math.pi) < 1e-14)
        for r in (0, 1):
            j, u, yu, A, kappa = run_chain(a, lam, r, 0.0, (1.0, 0.0))
            _, v, yv, _, _ = run_chain(a, lam, r, 0.0, (0.0, 1.0))
            _, v5, yv5, _, _ = run_chain(a, lam, r, 5.0, (0.0, 1.0))
            kinf = 1 - 8 * Cpi ** 2 / kappa
            wst = 2 * math.sqrt(kappa * kinf)
            Wr = u * yv - yu * v
            Wc = float(Wr[1000]); Wvar = float(np.abs(Wr[1000:] / Wc - 1).max())
            Wx = u * yv5 - yu * v5
            rows = []
            for Jw in (10 ** 4, 5 * 10 ** 4, 2 * 10 ** 5, 4.9 * 10 ** 5):
                i1 = np.searchsorted(j, Jw); i2 = np.searchsorted(j, int(2 * Jw))
                jj = j[i1:i2].astype(np.float64) ** 1.5
                Muu = float(np.mean(jj * u[i1:i2] ** 2)); Mvv = float(np.mean(jj * v[i1:i2] ** 2)); Muv = float(np.mean(jj * u[i1:i2] * v[i1:i2]))
                G = 4 * (Muu * Mvv - Muv ** 2) * wst ** 2 / Wc ** 2
                env = float(np.max(np.abs(u[i1:i2]) * j[i1:i2] ** 0.75)) / math.sqrt(2 * Muu)
                rows.append((Jw, Muu, Muv, Mvv, G, env))
            print('  %-52s sig=%.1f lam=%.1f r=%d k_inf=%.4f w_*=%.4f  W(u,v) const to %.1e' % (name, sig, lam, r, kinf, wst, Wvar))
            for (Jw, Muu, Muv, Mvv, G, env) in rows:
                print('      J=%7d  M_uu=%.6e M_uv=%+.6e M_vv=%.6e  G(J)=%.5f  env=%.4f' % (Jw, Muu, Muv, Mvv, G, env))
            lJ = np.log([row[0] for row in rows]); llJ = np.log(np.log(1.5 * np.array([row[0] for row in rows])))
            s_uu = float(np.polyfit(lJ, np.log([row[1] for row in rows]), 1)[0]); s_vv = float(np.polyfit(lJ, np.log([row[3] for row in rows]), 1)[0])
            p_uu = float(np.polyfit(llJ, np.log([row[1] for row in rows]), 1)[0]); p_vv = float(np.polyfit(llJ, np.log([row[3] for row in rows]), 1)[0])
            print('      slopes vs log J: s_uu=%+.4f s_vv=%+.4f; vs log log(1.5J): p_uu=%+.3f p_vv=%+.3f; rho(J) = %s' % (s_uu, s_vv, p_uu, p_vv, ', '.join('%+.4f' % (row[2] / math.sqrt(row[1] * row[3])) for row in rows)))
            a1, a2 = rows[-2], rows[-1]
            print('      relative change of (M_uu, M_vv) between the last two windows: %.2e, %.2e; of M_uv/sqrt(M_uu M_vv): %.2e' % (abs(a2[1] / a1[1] - 1), abs(a2[3] / a1[3] - 1), abs(a2[2] / math.sqrt(a2[1] * a2[3]) - a1[2] / math.sqrt(a1[1] * a1[3]))))
            print('      cross-z: W_n(u(0), v(5)) = %s' % ', '.join('n=%d: %+.6e' % (n, Wx[np.searchsorted(j, n)]) for n in (10 ** 4, 10 ** 5, 10 ** 6 - 10)))
            sys.stdout.flush()

# ---------------------------------------------------------------- [D]
def gauss_pow4(q, p):
    # (q + i p)^4 as an exact Gaussian integer (re, im)
    audit_two, i2 = q * q - p * p, 2 * q * p
    return (audit_two * audit_two - i2 * i2, 2 * audit_two * i2)

def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def section_D():
    print('[D] Liouville bound for combination frequencies nu = 2 sum s_i Omega_{gamma_i} (r<=4 lines with signs) of the A-route {2,3} table')
    print('    (7 measured lines + near-1 best approximations 2^a/3^b with a<=84): e^{i nu} = A/conj(A), A in Z[i], |e^{i nu}-1| = 2|Im A|/|A| >= 2/|A|')
    table = [(2, 1), (3, 1), (6, 1), (3, 2), (4, 3), (9, 8), (32, 27)]
    for (a, b) in [(8, 5), (19, 12), (65, 41), (84, 53)]:
        p, q = (2 ** a, 3 ** b) if 2 ** a > 3 ** b else (3 ** b, 2 ** a)
        table.append((p, q))
    P4 = {}
    for k, (p, q) in enumerate(table):
        P4[(k, 1)] = gauss_pow4(q, p); P4[(k, -1)] = gauss_pow4(q, -p)
    L = len(table)
    worst = (mpm.mpf(10), None); nzero = 0; npure = 0; nnopair = 0; ncomb = 0; minim = None; zeros = []
    for rr in range(1, 5):
        for combo in itertools.combinations_with_replacement(range(L), rr):
            for signs in itertools.product((1, -1), repeat=rr):
                A = (1, 0)
                for k, s_ in zip(combo, signs):
                    A = gmul(A, P4[(k, s_)])
                ncomb += 1
                if A[1] == 0:
                    nzero += 1
                    trivial = any((k, 1) in set(zip(combo, signs)) and (k, -1) in set(zip(combo, signs)) for k in combo)
                    net = {}
                    for k, s_ in zip(combo, signs):
                        net[k] = net.get(k, 0) + s_
                    npure += 1 if all(v == 0 for v in net.values()) else 0
                    nnopair += 0 if trivial else 1
                    if not trivial and len(zeros) < 6:
                        zeros.append(' '.join(('+' if s_ > 0 else '-') + '%d/%d' % table[k] for k, s_ in zip(combo, signs)))
                    continue
                dist = 2 * mpm.mpf(abs(A[1])) / mpm.sqrt(mpm.mpf(A[0]) ** 2 + mpm.mpf(A[1]) ** 2)
                minim = abs(A[1]) if minim is None else min(minim, abs(A[1]))
                if dist < worst[0]:
                    worst = (dist, [('%d/%d' % table[k], s_) for k, s_ in zip(combo, signs)])
    print('    combinations: %d; exact zero frequencies (Im A = 0): %d = %d purely cancelling (net multiplicity of every gamma is 0) + %d from genuine relations (%d of them without any cancelling pair +gamma, -gamma), e.g. %s' % (ncomb, nzero, npure, nzero - npure, nnopair, zeros))
    print('    min |Im A| over the nonzero ones: %d (the Liouville argument only needs |Im A| >= 1)' % minim)
    print('    smallest nonzero |e^{i nu}-1| = %s at %s' % (mpm.nstr(worst[0], 4), worst[1]))
    sys.stdout.flush()

def main():
    section_S(); section_T1(); section_T2(); section_M(); section_C(); section_D()
    print('[done] %.0f s' % (time.time() - T0))

if __name__ == '__main__':
    main()
