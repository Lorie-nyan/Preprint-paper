# -*- coding: utf-8 -*-
"""Independent numerical check for papers/polefree-weil-form.md.

Written from the formulas of the merged paper, not from the author's scripts in
history/audit_thirty-sources/originals/numerics/.  Every number printed here is quoted somewhere in the
paper; the section tags [1]-[6] are the ones the paper cites.

  [1] constants: c_inf, Theta_arch(1), the positive zero of Theta_arch, K_1 on a grid,
      sup r*nu_inf(r), the norms of P and N_flat
  [2] A(L): closed-form series (7.2) against the Fourier-multiplier integral
  [3] thresholds L*, lambda* (PF-NONDIR) and L_K, lambda_K (PF-KILLING)
  [4] pole matrix (2.3) against two quadratures (pole density 2cosh(y/2); vectors E_+-)
  [5] matrix elements D_lambda(q(U_m,U_n)) at the pairs printed by the author's v11 script
  [6] finite sections N = 12 (table of section 7.4) and the sign change of the N = 14 bottom

Run:  python3 papers/polefree-weil-form--check.py > papers/polefree-weil-form--check.out.txt
Needs numpy, mpmath, sympy.  Deterministic; no random input.
"""
import sys
import platform

import mpmath as mp
import numpy as np
import sympy

mp.mp.dps = 30
QUARTER = mp.mpf(1) / 4
C_INF = mp.digamma(QUARTER) - mp.log(mp.pi)


def s_k(k):
    return 2 * k + mp.mpf(1) / 2


def expsum(x, p):
    """sum_{k>=0} exp(-s_k x) / s_k^p for x > 0 (geometric convergence)."""
    tot, k = mp.mpf(0), 0
    while True:
        term = mp.e ** (-s_k(k) * x) / s_k(k) ** p
        tot += term
        k += 1
        if term < mp.mpf(10) ** (-40):
            return tot


def theta_arch(t):
    return mp.re(mp.digamma(QUARTER + 1j * mp.mpf(t) / 2)) - mp.log(mp.pi)


def nu_inf(r):
    r = abs(r)
    return mp.e ** (-r / 2) / (1 - mp.e ** (-2 * r))


def a_series(L):
    """A(L) = (2/L) sum_k (1 - exp(-s_k L)) / s_k^2, formula (7.2)."""
    zeta_sum = mp.psi(1, QUARTER) / 4          # sum_k 1/s_k^2
    return 2 / L * (zeta_sum - expsum(L, 2))


def a_fourier(L):
    """A(L) = int m_inf(t) |hat V_0(t)|^2 dt/2pi, |hat V_0|^2 = (4/L) sin^2(tL/2)/t^2."""
    m = lambda t: theta_arch(t) - C_INF
    T = mp.mpf(50)
    head = mp.quad(lambda t: m(t) * (1 - mp.cos(t * L)) / t ** 2, mp.linspace(0, T, 201))
    tail1 = mp.quad(lambda t: m(t) / t ** 2, [T, 10 * T, 100 * T, mp.inf])
    tail2 = mp.quadosc(lambda t: m(t) * mp.cos(t * L) / t ** 2, [T, mp.inf], omega=L)
    return 2 / (mp.pi * L) * (head + tail1 - tail2)


def prime_powers(lam):
    """[(n, c_n)] for 1 < n <= lam^2, c_n = Lambda(n)/sqrt(n)."""
    top = int(mp.floor(lam ** 2 + mp.mpf(10) ** (-20)))
    out = []
    for n in range(2, top + 1):
        f = sympy.factorint(n)
        if len(f) == 1:
            out.append((n, mp.log(list(f)[0]) / mp.sqrt(n)))
    return out


def q_mp(m, n, y, L):
    """q(U_m, U_n)(y) on [0, L]: source formulas (20)-(21)."""
    if m == n:
        return 2 * (1 - y / L) * mp.cos(2 * mp.pi * n * y / L)
    return (mp.sin(2 * mp.pi * m * y / L) - mp.sin(2 * mp.pi * n * y / L)) / (mp.pi * (n - m))


def element_mp(lam, m, n):
    """<U_m, S_lambda U_n> = D_lambda(q(U_m, U_n)), formula (8.2), in mpmath."""
    L = 2 * mp.log(lam)
    q0 = q_mp(m, n, 0, L)
    arch = mp.quad(lambda y: nu_inf(y) * (q0 - q_mp(m, n, y, L)), mp.linspace(0, L, 17))
    arch += q0 * expsum(L, 1)
    primes = sum(c * q_mp(m, n, mp.log(k), L) for k, c in prime_powers(lam))
    return arch + C_INF / 2 * q0 - primes


GL_X, GL_W = np.polynomial.legendre.leggauss(240)


def section(lam, N):
    """Matrix of QW_0 on E_N in the basis U_n (equivalently V_n), double precision,
    Gauss-Legendre on [0, L] for the archimedean integral of (8.2)."""
    lam = mp.mpf(lam)
    L = float(2 * mp.log(lam))
    idx = np.arange(-N, N + 1)
    y = 0.5 * L * (GL_X + 1.0)
    w = 0.5 * L * GL_W
    nu = np.exp(-y / 2) / (-np.expm1(-2 * y))
    al = 2 * np.pi * idx / L
    S = np.sin(np.outer(y, al))                       # (nodes, M)
    diff = (idx[None, :] - idx[:, None]).astype(float)  # n - m
    off = np.where(diff != 0, 1.0, 0.0)
    with np.errstate(divide="ignore", invalid="ignore"):
        Q = (S[:, :, None] - S[:, None, :]) / (np.pi * np.where(diff != 0, diff, 1.0))[None]
    Q *= off[None]
    diag = 2 * (1 - y / L)[:, None] * np.cos(np.outer(y, al))
    Q[:, np.arange(len(idx)), np.arange(len(idx))] = diag
    q0 = 2 * np.eye(len(idx))
    arch = np.einsum("i,i,ijk->jk", w, nu, q0[None] - Q) + q0 * float(expsum(mp.mpf(L), 1))
    M = arch + float(C_INF) / 2 * q0
    for n_, c in prime_powers(lam):
        yy = float(mp.log(n_))
        Sp = np.sin(al * yy)
        with np.errstate(divide="ignore", invalid="ignore"):
            Qp = (Sp[:, None] - Sp[None, :]) / (np.pi * np.where(diff != 0, diff, 1.0))
        Qp *= off
        Qp[np.arange(len(idx)), np.arange(len(idx))] = 2 * (1 - yy / L) * np.cos(al * yy)
        M -= float(c) * Qp
    return (M + M.T) / 2


def main():
    print("# papers/polefree-weil-form--check.py")
    print(f"# python {platform.python_version()}, numpy {np.__version__}, mpmath {mp.__version__}, "
          f"sympy {sympy.__version__}")
    print("# rerun: python3 papers/polefree-weil-form--check.py")
    print()

    print("[1] constants")
    print(f"    c_inf = psi(1/4) - log(pi)          = {mp.nstr(C_INF, 16)}")
    print(f"    -log(8 pi) - gamma - pi/2           = {mp.nstr(-mp.log(8 * mp.pi) - mp.euler - mp.pi / 2, 16)}")
    print(f"    Theta_arch(1)                       = {mp.nstr(theta_arch(1), 12)}")
    print(f"    positive zero of Theta_arch         = {mp.nstr(mp.findroot(theta_arch, 6.3), 16)}")
    grid = [1 + mp.mpf(i) / 100 for i in range(0, 19901)]
    g = [abs(theta_arch(t) - mp.log(t)) for t in grid]
    i_max = max(range(len(g)), key=lambda j: g[j])
    print(f"    K_1 grid max |Theta-log t| on [1,200], step 0.01 = {mp.nstr(g[i_max], 12)} at t = {mp.nstr(grid[i_max], 6)}")
    print(f"    |Theta-log t| at t=200 = {mp.nstr(g[-1], 10)};  log(2 pi) = {mp.nstr(mp.log(2 * mp.pi), 10)}")
    rs = [mp.mpf(i) / 200 for i in range(1, 4001)]
    r_max = max(rs, key=lambda r: r * nu_inf(r))
    print(f"    sup of r*nu_inf(r) on the grid (0,20], step 0.005 = {mp.nstr(r_max * nu_inf(r_max), 8)} at r = {mp.nstr(r_max, 5)}")
    for lam in (mp.mpf("1.3"), mp.mpf(2), mp.mpf(5)):
        a = mp.log(lam)
        nP = mp.quad(lambda x: (2 * mp.cosh(x / 2)) ** 2, [-a, a])
        nN = mp.quad(lambda x: (2 * mp.sinh(x / 2)) ** 2, [-a, a])
        print(f"    lambda={mp.nstr(lam, 3)}: |P|^2 quad-closed = {mp.nstr(nP - 4 * (a + mp.sinh(a)), 3)}, "
              f"|N|^2 quad-closed = {mp.nstr(nN - 4 * (mp.sinh(a) - a), 3)}")
    print()

    print("[2] A(L): series (7.2) vs Fourier multiplier")
    for L in ("0.05", "0.5", "2", "6"):
        L = mp.mpf(L)
        s_, f_ = a_series(L), a_fourier(L)
        print(f"    L = {mp.nstr(L, 3):>5}   series = {mp.nstr(s_, 14)}   fourier = {mp.nstr(f_, 14)}   diff = {mp.nstr(s_ - f_, 3)}")
    print()

    print("[3] thresholds")
    Ls = mp.findroot(lambda L: a_series(L) + C_INF, (mp.mpf("0.2"), mp.mpf("0.3")), solver="anderson")
    print(f"    A(L*) = -c_inf :  L* = {mp.nstr(Ls, 12)},  lambda* = exp(L*/2) = {mp.nstr(mp.e ** (Ls / 2), 12)},"
          f"  A'(L*) = {mp.nstr(mp.diff(a_series, Ls), 6)}")
    K = lambda L: 2 * expsum(L / 2, 1)
    LK = mp.findroot(lambda L: K(L) + C_INF, (mp.mpf("0.1"), mp.mpf("0.3")), solver="anderson")
    print(f"    K(L_K) = -c_inf : L_K = {mp.nstr(LK, 12)},  lambda_K = exp(L_K/2) = {mp.nstr(mp.e ** (LK / 2), 12)}")
    print()

    print("[4] pole matrix (2.3): closed form vs pole density 2cosh(y/2) vs vectors E_+-")
    worst = mp.mpf(0)
    for lam in (mp.mpf("1.3"), mp.mpf(2), mp.mpf(5)):
        a = mp.log(lam)
        L = 2 * a
        V = lambda n, x: (-1) ** n * L ** (-0.5) * mp.e ** (2j * mp.pi * n * x / L)
        for (n, m) in [(0, 0), (1, 0), (2, -1), (3, 3), (-2, 5)]:
            closed = 32 * L * mp.sinh(L / 4) ** 2 * (L ** 2 - 16 * mp.pi ** 2 * m * n) / (
                (L ** 2 + 16 * mp.pi ** 2 * m ** 2) * (L ** 2 + 16 * mp.pi ** 2 * n ** 2))
            dens = mp.quad(lambda y: q_mp(n, m, y, L) * 2 * mp.cosh(y / 2), mp.linspace(0, L, 9))
            ep = lambda k: mp.quad(lambda x: mp.e ** (x / 2) * V(k, x), [-a, a])     # <E_+, V_k>
            em = lambda k: mp.quad(lambda x: mp.e ** (-x / 2) * V(k, x), [-a, a])    # <E_-, V_k>
            vec = mp.conj(ep(n)) * em(m) + mp.conj(em(n)) * ep(m)
            worst = max(worst, abs(closed - dens), abs(closed - vec))
    print(f"    15 entries, max |closed - density|, |closed - vectors| = {mp.nstr(worst, 3)}")
    print()

    print("[5] D_lambda(q(U_m,U_n)) at the pairs of the author's v11 table (mpmath, 30 digits)")
    pairs = [(0, 0), (1, 1), (0, 1), (1, -1), (2, -3), (-2, 2), (3, 1)]
    dev = 0.0
    for lam in ("1.3", "2", "3"):
        lam = mp.mpf(lam)
        Mnp = section(lam, 3)
        vals = []
        for (m, n) in pairs:
            v = element_mp(lam, m, n)
            vals.append(f"{mp.nstr(v, 12)}")
            dev = max(dev, abs(float(v) - Mnp[m + 3, n + 3]))
        print(f"    lambda = {mp.nstr(lam, 3)}: " + ", ".join(f"{p}={x}" for p, x in zip(pairs, vals)))
    print(f"    max |mpmath - double-precision Gauss-Legendre| over these entries = {dev:.2e}")
    print()

    print("[6] finite sections of QW_0 on E_N (Rayleigh-Ritz upper bounds for eps)")
    print("      lambda        L   QW_0[V_0]         eps(N=12)     C_lambda   eps+C_lambda")
    for lam in (mp.mpf("1.05"), mp.mpf("1.1"), mp.mpf("1.1216"), mp.mpf("1.3"), mp.sqrt(2),
                mp.mpf(2), mp.mpf(3), mp.mpf(5)):
        L = 2 * mp.log(lam)
        pp = prime_powers(lam)
        v0 = a_series(L) + C_INF - 2 * sum(c * (1 - mp.log(n) / L) for n, c in pp)
        e = np.linalg.eigvalsh(section(lam, 12))[0]
        C = -C_INF + 2 * sum(c for _, c in pp)
        print(f"    {float(lam):8.4f} {float(L):8.5f} {float(v0):+11.6f}   {e:+13.9f} {float(C):12.6f} {e + float(C):14.6f}")
    for N in (12, 14, 16):
        lo, hi = mp.mpf("1.05"), mp.mpf("1.1216")
        for _ in range(45):
            mid = (lo + hi) / 2
            if np.linalg.eigvalsh(section(mid, N))[0] > 0:
                lo = mid
            else:
                hi = mid
        lam_d = (lo + hi) / 2
        print(f"    sign change of the N={N} bottom: lambda = {mp.nstr(lam_d, 9)}  (L = {mp.nstr(2 * mp.log(lam_d), 9)})")
    for N in (12, 14, 16):
        e = np.linalg.eigvalsh(section(mp.mpf("1.1132"), N))[0]
        print(f"    bottom of the N={N} section at lambda = 1.1132: {e:+.3e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
