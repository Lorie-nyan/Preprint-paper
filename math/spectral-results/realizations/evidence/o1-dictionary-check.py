#!/usr/bin/env python3
# O1 archimedean dictionary: independent numerical checks (evidence only, not load-bearing).
# Checks: (A) Hermite functions and CCM24 formula; (B) matrix of W_lambda in the even Hermite basis
# equals the C-route formal matrix -J^2+rho^2 N+c after the phase i^m; (C) action of x d/dx+1/2;
# (D) CCM24 polynomials P_m = i^m p_m, orthonormality of p_m for dm, C-ARCH-JACOBI a_m;
# (E) Fourier eigenvalues of h_n; (F) boundary vector b=V^*1_I: recurrence vs quadrature,
# identity W_rho b = V^*((2 pi lambda)^2 x^2 1_I), and the phase contrast; (G) chain coefficients
# against CCM24 (explicitjac1)/(explicitjac2).
# Run: python3 route-c-o1-dictionary-check.py > route-c-o1-dictionary-check.out.txt
import mpmath as mp
mp.mp.dps = 40
pi = mp.pi
I = mp.mpc(0, 1)

def polymul(p, q):
    r = [mp.mpf(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r

def polyadd(p, q):
    n = max(len(p), len(q))
    r = [mp.mpf(0)] * n
    for i, a in enumerate(p):
        r[i] += a
    for i, b in enumerate(q):
        r[i] += b
    return r

def polyscale(p, s):
    return [s * a for a in p]

def polyder(p):
    return [i * p[i] for i in range(1, len(p))] if len(p) > 1 else [mp.mpf(0)]

def polyval(p, x):
    return sum(a * x**i for i, a in enumerate(p))

# Hermite functions h_n(x) = P_n(x) e^{-pi x^2}; from the oscillator functions phi_n(xi)=c_n H_n(xi)e^{-xi^2/2},
# xi = sqrt(2 pi) x, h_n(x) = (2 pi)^{1/4} phi_n(sqrt(2 pi) x).
# Recurrence (standard): phi_{n+1} = sqrt(2/(n+1)) xi phi_n - sqrt(n/(n+1)) phi_{n-1}, phi_0 = pi^{-1/4} e^{-xi^2/2}.
# In the variable x this gives P_{n+1}(x) = sqrt(2/(n+1)) sqrt(2 pi) x P_n(x) - sqrt(n/(n+1)) P_{n-1}(x), P_0 = 2^{1/4}.
NMAX = 100
P = [[mp.mpf(2) ** mp.mpf('0.25')]]
P.append([mp.mpf(0), mp.sqrt(2) * mp.sqrt(2 * pi) * P[0][0]])
for n in range(1, NMAX):
    t1 = polyscale(polymul([mp.mpf(0), mp.sqrt(2 * pi)], P[n]), mp.sqrt(mp.mpf(2) / (n + 1)))
    t2 = polyscale(P[n - 1], -mp.sqrt(mp.mpf(n) / (n + 1)))
    P.append(polyadd(t1, t2))

def gauss_moment(k):
    # int_R x^k e^{-2 pi x^2} dx
    if k % 2:
        return mp.mpf(0)
    return mp.gamma(mp.mpf(k + 1) / 2) / (2 * pi) ** (mp.mpf(k + 1) / 2)

def inner_e(p, q):
    # int_R p(x) q(x) e^{-2 pi x^2} dx for polynomials p,q (the Gaussian factors of two h's combine)
    r = polymul(p, q)
    return sum(a * gauss_moment(k) for k, a in enumerate(r))

def h(n, x):
    return polyval(P[n], x) * mp.e ** (-pi * x * x)

def hval(n, x):
    # stable value recurrence: h_{k+1}(x) = sqrt(2/(k+1)) sqrt(2 pi) x h_k(x) - sqrt(k/(k+1)) h_{k-1}(x)
    h0 = mp.mpf(2) ** mp.mpf('0.25') * mp.e ** (-pi * x * x)
    if n == 0:
        return h0
    h1 = mp.sqrt(2) * mp.sqrt(2 * pi) * x * h0
    for k in range(1, n):
        h0, h1 = h1, mp.sqrt(mp.mpf(2) / (k + 1)) * mp.sqrt(2 * pi) * x * h1 - mp.sqrt(mp.mpf(k) / (k + 1)) * h0
    return h1

print("=== (A) Hermite functions: normalization and CCM24 (hermfunctions) formula ===")
errA = mp.mpf(0)
for n in range(0, 9):
    errA = max(errA, abs(inner_e(P[n], P[n]) - 1))
for n in range(0, 8):
    for m in range(n + 1, 9):
        errA = max(errA, abs(inner_e(P[n], P[m])))
print("max |<h_n,h_m>-delta|, n,m<=8:", mp.nstr(errA, 5))
# CCM24 eq. (hermfunctions): h_{2n}(x) = sum_k (-1)^{n-k} 2^{-n+3k+1/4} sqrt((2n)!)/((2k)!(n-k)!) pi^k x^{2k} e^{-pi x^2}
errA2 = mp.mpf(0)
for n in range(0, 5):
    for x in [mp.mpf('0.3'), mp.mpf('1.1'), mp.mpf('-0.7')]:
        s = sum((-1) ** (n - k) * mp.mpf(2) ** (-n + 3 * k + mp.mpf('0.25')) * mp.sqrt(mp.factorial(2 * n))
                / (mp.factorial(2 * k) * mp.factorial(n - k)) * pi ** k * x ** (2 * k) for k in range(n + 1))
        errA2 = max(errA2, abs(s * mp.e ** (-pi * x * x) - h(2 * n, x)))
print("max |CCM24 (hermfunctions) - h_{2n}|, n<=4:", mp.nstr(errA2, 5))
errA3 = max(abs(hval(n, x) - h(n, x)) for n in range(0, 20) for x in [mp.mpf("0.3"), mp.mpf("1.4")])
print("max |hval(n,x) - h(n,x)| (value recurrence vs polynomial), n<20:", mp.nstr(errA3, 5))

def a(m):
    return mp.sqrt((m + 1) * (m + mp.mpf('0.5'))) if m >= 0 else mp.mpf(0)

def W_poly(p, lam):
    # W_lambda (p e^{-pi x^2}) = R e^{-pi x^2}; returns R
    dp = polyadd(polyder(p), polymul([mp.mpf(0), -2 * pi], p))          # (p e)' = (p' - 2 pi x p) e
    Q = polymul([lam * lam, mp.mpf(0), mp.mpf(-1)], dp)                   # (lam^2 - x^2)(p e)'
    dQ = polyadd(polyder(Q), polymul([mp.mpf(0), -2 * pi], Q))           # (Q e)' = (Q' - 2 pi x Q) e
    R = polyadd(polyscale(dQ, -1), polymul([mp.mpf(0), mp.mpf(0), (2 * pi * lam) ** 2], p))
    return R

print("\n=== (B) matrix of W_lambda in the even Hermite basis h_{2m} vs the C-route formal matrix ===")
MM = 12
for lam in [mp.mpf(1), mp.sqrt(2), mp.mpf('2.5')]:
    rho2 = 8 * pi * lam * lam
    c = 2 * pi * lam * lam - mp.mpf('0.25')
    err_plain = mp.mpf(0)
    err_phased = mp.mpf(0)
    for m in range(MM + 1):
        R = W_poly(P[2 * m], lam)
        for mp_ in range(MM + 1):
            val = inner_e(P[2 * mp_], R)                      # <h_{2m'}, W h_{2m}>
            # formal matrix entries (C-route, real p_m basis):
            if mp_ == m:
                formal = -(a(m - 1) ** 2 + a(m) ** 2) + rho2 * m + c
            elif mp_ == m + 2:
                formal = -a(m) * a(m + 1)
            elif mp_ == m - 2:
                formal = -a(m - 2) * a(m - 1)
            else:
                formal = mp.mpf(0)
            # phased: <V e_{m'}, W V e_m> = conj(i^{m'}) i^m val
            phased = (I ** (-mp_)) * (I ** m) * val
            err_phased = max(err_phased, abs(phased - formal))
            # plain basis: off-diagonal sign flips relative to the formal matrix
            plain_expected = formal if mp_ == m else -formal
            err_plain = max(err_plain, abs(val - plain_expected))
    print("lambda=%s: max|V* W V - (-J^2+rho^2 N+c)| (m,m'<=%d) = %s ; max|<h,Wh> - (same with +a a off-diag)| = %s"
          % (mp.nstr(lam, 6), MM, mp.nstr(err_phased, 5), mp.nstr(err_plain, 5)))
    # check the explicit diagonal formula
    errd = max(abs((-(a(m - 1) ** 2 + a(m) ** 2) + rho2 * m + c) - (-2 * m * m + (8 * pi * lam * lam - 1) * m + 2 * pi * lam * lam - mp.mpf(3) / 4)) for m in range(MM + 1))
    print("   diagonal closed form -2m^2+(8 pi lam^2-1)m+2 pi lam^2-3/4: max err =", mp.nstr(errd, 5))

print("\n=== (C) (x d/dx + 1/2) h_{2m} = a_{m-1} h_{2m-2} - a_m h_{2m+2} ===")
errC = mp.mpf(0)
for m in range(0, 10):
    p = P[2 * m]
    # (x d/dx)(p e) = x (p' - 2 pi x p) e
    xdp = polymul([mp.mpf(0), mp.mpf(1)], polyadd(polyder(p), polymul([mp.mpf(0), -2 * pi], p)))
    Hp = polyadd(xdp, polyscale(p, mp.mpf('0.5')))
    for k in range(0, 12):
        coef = inner_e(P[2 * k], Hp)
        expect = a(m - 1) if k == m - 1 else (-a(m) if k == m + 1 else mp.mpf(0))
        errC = max(errC, abs(coef - expect))
print("max error:", mp.nstr(errC, 5), " (CCM24 (basiceq): <(H+1/2)h_{2n},h_{2n+2}> = -(1/2)sqrt((2n+1)(2n+2)) = -a_n)")

print("\n=== (D) CCM24 polynomials P_m (basicpols) vs i^m p_m; orthonormality for dm; C-ARCH-JACOBI a_m ===")
def P_ccm24(m, x):
    s = mp.mpc(0)
    for k in range(m + 1):
        prod = mp.mpc(1)
        for j in range(k):
            prod *= (j - I * x / 2 + mp.mpf('0.25'))
        s += (-1) ** k * mp.mpf(2) ** (3 * k - m) * prod / (mp.factorial(2 * k) * mp.factorial(m - k))
    return mp.sqrt(mp.factorial(2 * m)) * s

def p_real(m, x):
    # real orthonormal polynomials of dm (probability measure, p_0 = 1) via a_m p_{m+1} = x p_m - a_{m-1} p_{m-1}
    pm1, p0 = mp.mpf(0), mp.mpf(1)
    for j in range(m):
        p1 = (x * p0 - a(j - 1) * pm1) / a(j)
        pm1, p0 = p0, p1
    return p0

errD = mp.mpf(0)
for m in range(0, 9):
    for x in [mp.mpf('0.3'), mp.mpf('1.7'), mp.mpf('-2.2')]:
        errD = max(errD, abs(P_ccm24(m, x) - I ** m * p_real(m, x)))
print("max |P_m^{CCM24}(x) - i^m p_m(x)|, m<=8:", mp.nstr(errD, 5))
lead = [P_ccm24(m, mp.mpf(10 ** 6)) / mp.mpf(10 ** 6) ** m for m in range(0, 5)]
print("leading coefficients of P_m (m=0..4) ~", [mp.nstr(l, 8) for l in lead],
      " expected i^m 2^m/sqrt((2m)!):", [mp.nstr(I ** m * mp.mpf(2) ** m / mp.sqrt(mp.factorial(2 * m)), 8) for m in range(5)])
# orthonormality of p_m for dm(s) = (2 pi)^{-3/2} |Gamma(1/4 + i s/2)|^2 ds  (quadrature)
def dm(s):
    return (2 * pi) ** (-mp.mpf(1.5)) * abs(mp.gamma(mp.mpf('0.25') + I * s / 2)) ** 2
errD2 = mp.mpf(0)
for m in range(0, 4):
    for k in range(m, 4):
        val = mp.quad(lambda s: p_real(m, s) * p_real(k, s) * dm(s), [-mp.inf, -10, 0, 10, mp.inf])
        errD2 = max(errD2, abs(val - (1 if m == k else 0)))
print("max |<p_m,p_k>_dm - delta|, m,k<=3 (quadrature):", mp.nstr(errD2, 5))
# C-route weight w(t) = pi^{-1/2}|Gamma(1/4 + i t/2)|^2 : total mass vs dm normalization constant
mass = mp.quad(lambda t: pi ** (-mp.mpf('0.5')) * abs(mp.gamma(mp.mpf('0.25') + I * t / 2)) ** 2, [-mp.inf, -10, 0, 10, mp.inf])
print("int w(t) dt =", mp.nstr(mass, 12), " expected 2^{3/2} pi =", mp.nstr(2 ** mp.mpf(1.5) * pi, 12))
# second implementation of a_m: Stieltjes recurrence by quadrature (monic), m<=4
mon = [[mp.mpf(1)]]
norms = []
def wq(t):
    return pi ** (-mp.mpf('0.5')) * abs(mp.gamma(mp.mpf('0.25') + I * t / 2)) ** 2
def ip(pp, qq):
    return mp.quad(lambda t: polyval(pp, t) * polyval(qq, t) * wq(t), [-mp.inf, -12, 0, 12, mp.inf])
norms.append(ip(mon[0], mon[0]))
errD3 = mp.mpf(0)
for m in range(0, 4):
    xp = polymul([mp.mpf(0), mp.mpf(1)], mon[m])
    beta = norms[m] / norms[m - 1] if m >= 1 else mp.mpf(0)
    nxt = polyadd(xp, polyscale(mon[m - 1], -beta)) if m >= 1 else xp
    mon.append(nxt)
    norms.append(ip(nxt, nxt))
    am = mp.sqrt(norms[m + 1] / norms[m])
    errD3 = max(errD3, abs(am - a(m)))
print("max |a_m(Stieltjes quadrature) - sqrt((m+1)(m+1/2))|, m<=3:", mp.nstr(errD3, 5))

print("\n=== (E) Fourier eigenvalues F h_n = (-i)^n h_n (quadrature) ===")
errE = mp.mpf(0)
for n in range(0, 5):
    for y in [mp.mpf('0.4'), mp.mpf('1.3')]:
        val = mp.quad(lambda x: h(n, x) * mp.e ** (-2 * pi * I * x * y), [-mp.inf, -6, 0, 6, mp.inf])
        errE = max(errE, abs(val - (-I) ** n * h(n, y)))
print("max error, n<=4:", mp.nstr(errE, 5))

print("\n=== (F) boundary vector b = V^* 1_I : recurrence vs quadrature; W_rho b = V^*((2 pi lam)^2 x^2 1_I); phase contrast ===")
for lam in [mp.mpf(1), mp.sqrt(2)]:
    rho2 = 8 * pi * lam * lam
    c = 2 * pi * lam * lam - mp.mpf('0.25')
    # c_{2m} = int_{-lam}^{lam} h_{2m} = 2 I_{2m}; recurrence I_{2m} = sqrt((2m-1)/(2m)) I_{2m-2} - h_{2m-1}(lam)/sqrt(2 pi m), I_0 = 2^{1/4} erf(sqrt(pi) lam)/2
    MB = 402  # b_m for m<=402 so that the formal action is available for m<=400
    Iv = [mp.mpf(2) ** mp.mpf('0.25') * mp.erf(mp.sqrt(pi) * lam) / 2]
    for m in range(1, MB + 1):
        Iv.append(mp.sqrt(mp.mpf(2 * m - 1) / (2 * m)) * Iv[m - 1] - hval(2 * m - 1, lam) / mp.sqrt(2 * pi * m))
    errF1 = mp.mpf(0)
    for m in range(0, 8):
        q = 2 * mp.quad(lambda x: h(2 * m, x), [0, lam])
        errF1 = max(errF1, abs(q - 2 * Iv[m]))
    cc = [2 * Iv[m] for m in range(MB + 1)]
    b = [(-I) ** m * cc[m] for m in range(MB + 1)]
    bplain = cc[:]
    def formal_action(v, m):
        s = mp.mpc(0)
        if m - 2 >= 0:
            s += -a(m - 2) * a(m - 1) * v[m - 2]
        s += (-(a(m - 1) ** 2 + a(m) ** 2) + rho2 * m + c) * v[m]
        if m + 2 < len(v):
            s += -a(m) * a(m + 1) * v[m + 2]
        return s
    errF2 = mp.mpf(0)
    for m in range(0, 10):
        lhs = formal_action(b, m)
        rhs = (-I) ** m * (2 * pi * lam) ** 2 * 2 * mp.quad(lambda x: x * x * h(2 * m, x), [0, lam])
        errF2 = max(errF2, abs(lhs - rhs))
    tail_b = [abs(formal_action(b, m)) for m in range(0, 400)]        # m = 0..399
    tail_plain = [abs(formal_action(bplain, m)) for m in range(0, 400)]
    ps_b = [mp.nstr(sum(t * t for t in tail_b[:M]), 8) for M in [50, 100, 200, 400]]
    ps_plain = [mp.nstr(sum(t * t for t in tail_plain[:M]), 8) for M in [50, 100, 200, 400]]
    env = [mp.nstr(tail_b[m] * mp.mpf(m) ** mp.mpf('0.75'), 4) for m in [50, 100, 200, 300, 399]]
    print("lambda=%s: max|c_{2m}(quadrature) - c_{2m}(recurrence)| (m<=7) = %s" % (mp.nstr(lam, 6), mp.nstr(errF1, 5)))
    print("   max|(W_rho b)_m - (-i)^m (2 pi lam)^2 int_{-lam}^{lam} x^2 h_{2m}| (m<=9) = %s" % mp.nstr(errF2, 5))
    print("   |(W_rho b)_m| at m=10,20,30,40,50:", [mp.nstr(tail_b[m], 4) for m in [10, 20, 30, 40, 50]])
    print("   |(W_rho b')_m| (b' without the phase i^m) at m=10,20,30,40,50:", [mp.nstr(tail_plain[m], 4) for m in [10, 20, 30, 40, 50]])
    print("   |b_m| at m=10,20,30,40,50:", [mp.nstr(abs(b[m]), 4) for m in [10, 20, 30, 40, 50]])
    print("   partial sums sum_{m=0}^{M-1}|(W_rho b)_m|^2 for M=50,100,200,400 (phased b; b_m computed for m<=402):", ps_b)
    print("   partial sums sum_{m=0}^{M-1}|(W_rho b')_m|^2 for M=50,100,200,400 (unphased b'):", ps_plain)
    print("   envelope |(W_rho b)_m| m^{3/4} at m=50,100,200,300,399:", env)
    # identity check for beta-hat condition (18) with xi = sin(2 pi lam x)/(pi x): x sin(2 pi lam x) xi' - (2 pi lam x cos(2 pi lam x) - sin(2 pi lam x)) xi
    def xi(x):
        return mp.sin(2 * pi * lam * x) / (pi * x)
    errF3 = mp.mpf(0)
    for x in [mp.mpf(5), mp.mpf(50), mp.mpf(500)]:
        val = x * mp.sin(2 * pi * lam * x) * mp.diff(xi, x) - (2 * pi * lam * x * mp.cos(2 * pi * lam * x) - mp.sin(2 * pi * lam * x)) * xi(x)
        errF3 = max(errF3, abs(val))
    print("   CM22 (18) expression for beta-hat_+ at x=5,50,500: max |value| =", mp.nstr(errF3, 5), "(identically zero)")

print("\n=== (G) chain coefficients vs CCM24 (explicitjac1),(explicitjac2) (Hermite-basis sign convention) ===")
errG = mp.mpf(0)
for lam in [mp.mpf(1), mp.sqrt(2)]:
    rho2 = 8 * pi * lam * lam
    c = 2 * pi * lam * lam - mp.mpf('0.25')
    for j in range(0, 8):
        # chain r=0 (m=2j): diagonal and |off-diagonal| of the formal matrix
        m = 2 * j
        D0 = -(a(m - 1) ** 2 + a(m) ** 2) + rho2 * m + c
        E0 = a(m) * a(m + 1)
        D0c = -8 * j * j - 2 * j - mp.mpf(3) / 4 + 2 * pi * lam * lam * (8 * j + 1)
        E0c = mp.sqrt((4 * j + 1) * (4 * j + 2) * (4 * j + 3) * (4 * j + 4)) / 4
        m = 2 * j + 1
        D1 = -(a(m - 1) ** 2 + a(m) ** 2) + rho2 * m + c
        E1 = a(m) * a(m + 1)
        D1c = -8 * j * j - 10 * j - mp.mpf(15) / 4 + 2 * pi * lam * lam * (8 * j + 5)
        E1c = mp.sqrt((4 * j + 3) * (4 * j + 4) * (4 * j + 5) * (4 * j + 6)) / 4
        errG = max(errG, abs(D0 - D0c), abs(E0 - E0c), abs(D1 - D1c), abs(E1 - E1c))
print("max error (j<=7, lambda=1,sqrt2):", mp.nstr(errG, 5))
print("\nAll checks are numerical evidence at 40 digits; they are not part of the proof.")
