#!/usr/bin/env python3
"""Evidence script for the local sub-claim O3-FINITE-P-TRUNCATION-OBSTRUCTION (proof file
proofs/route-c-o3-finite-p-truncation-obstruction.md).  NUMERICAL CROSS-CHECKS ONLY: no conclusion of the
proof file rests on this script; the [TH] group (theta_V-image) is the only place where a numerical
observation is reported as such (NUM) and it is not used anywhere as a premise.

Setting (proof file section 1): finite P, sigma=1/2, lambda=1 (rho^2=8 pi, c=2 pi-1/4).  Spectral picture
L^2(R,ds); e_m(s)=p_m(s)L_V(s), L_V(s)=L_inf(1/2-is) prod_{p in P} L_p(1/2-is); p_m real orthonormal for
w=|L_V|^2 (O3U (1) at sigma=1/2).  x-picture: psi_m=U^{-1}e_m, U f(s)=pi^{-1/2} int_0^inf f(v)v^{-1/2-is}dv.
E_P g(x)=sum_{n in N_P} g(nx); theta_V = prod_p theta_p, theta_p g = g - p^{-1} g(./p).

Groups (labels as in section 9 of the proof file):
 [C]  archimedean control (P empty): a_n against sqrt((n+1/2)(n+1)); O1 section 5 (F) sums; derivative functional ~ M^{3/4}.
 [A]  pipelines: P={2} windows reproduce the O3S output; P={2,3} windows and dominant frequencies of
      (a_n-a^inf_n)/sqrt n against the A-JACOBI-RESONANCE {2,3} numerics (Omega_2, Omega_3, Omega_6, Omega_{3/2}).
 [R]  Proposition B_P (reality), P={2,3}.
 [I]  Proposition C_P (exact formal action), P={2,3}.
 [D]  derivative functional (sum_{m<=M}|psi_m'(x0)|^2)^{1/2} for P={2,3}: >= linear (observed ~ M^{5/4}).
 [S]  scan of step functions 1_{[-x0,x0]} for P={2,3}: never square summable (growth ~ M^{5/4}).
 [O]  Theorem A_P(ii): one-class combinations with zero full orbit moment but outside the theta_V-image
      (theta_2 1_I, theta_3 1_I, 1_[2]-2*1_[1], 1_[3]-3*1_[1], 1_[6]-6*1_[1]) grow like M^{5/4};
      theta_V 1_I (in the image) drops to M^{3/4}; two-class combinations (ratio sqrt 2, ratio pi) grow.
 [O3] the same for P={2,3,5} (N=800): 1_I, theta_5 1_I grow; theta_V 1_I drops.
 [TH] NUM only: theta_V(1_I), P={2,3}: |(W b_theta)_m| m^{-1/4} on blocks of both chains.
 [N]  Lemma 3.3: eps_M(1_I) -> 0 for P={2,3}.
 [P]  psi_0 = 2 sqrt(pi) p_0 sum_{n in N_P} exp(-pi n^2 x^2) > 0, P={2,3} (Theorem A_P(iii) input).
 [K]  Lemma 4.3_P in the x-picture (independent Hermite evaluation, no spectral data): P={2,3}, x0=1,
      eps=1/5, N in {18,27,48,72,96}, theta outside the bad set (largest-gap rule): f'(x0) against the main
      term N (Psi^ev)'(y), |f'(x0)|/M against 2^{1/4} 2 theta (1-eps)/((1+theta^2) x0), chain parts 1/2;
      contrast: theta N in N_P (Fourier packet on a P-unit) kills the main term of one chain.
 [M]  partial moments in the x-picture: D(g)/(y (Psi^ev)'(y)) = m_C(N)/x_C for theta_2 1_I, theta_3 1_I,
      theta_V 1_I at N in {27,54,64,81}; two-class combinations at N=81.
 [B]  P-unit gaps (Lemma 1.3_P, Baker): relative gaps between consecutive elements of N_{2,3} up to 2^200.
Run:  python3 -I route-c-o3-fpt-check.py > route-c-o3-fpt-check.out.txt
(numpy only; long double Stieltjes on a uniform grid h=0.05, |s|<=2.6N+80; a few minutes)."""
import math, sys
import numpy as np

def say(*a):
    print(*a); sys.stdout.flush()

FAIL = []
def check(label, cond, msg=''):
    say(('  PASS ' if cond else '  FAIL ') + label + (' ' + msg if msg else ''))
    if not cond:
        FAIL.append(label)

def loggamma(z):
    z = np.asarray(z, dtype=complex)
    acc = np.zeros_like(z); w = z.copy()
    for _ in range(12):
        acc += np.log(w); w = w + 1
    B = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330]
    s = (w - 0.5)*np.log(w) - w + 0.5*np.log(2*np.pi)
    wp = w.copy(); w2 = w*w
    for k, b in enumerate(B, start=1):
        s += b/(2*k*(2*k-1)*wp); wp = wp*w2
    return s - acc

lam = 1.0
rho2 = 8*np.pi*lam**2
cc = 2*np.pi*lam**2 - 0.25
h = 0.05

def grid(N):
    L = 2.6*N + 80
    return np.arange(-L, L + h/2, h)

def logL(S, PR):
    out = -(0.5 - 1j*S)/2*np.log(np.pi) + loggamma(0.25 - 0.5j*S)
    for p in PR:
        out = out - np.log(1 - p**-0.5*np.exp(1j*S*np.log(p)))
    return out

def theta_mult(S, PR):
    m = np.ones_like(S, dtype=complex)
    for p in PR:
        m = m*(1 - p**-0.5*np.exp(-1j*S*np.log(p)))
    return m

def stieltjes(S, logLV, N, funcs):
    """orthonormal p_m for w=|L_V|^2 on the grid; returns a_0..a_N and the integrals h*sum F(s) p_m(s)|L_V(s)|."""
    Sd = S.astype(np.longdouble); w = np.exp(logLV.real.astype(np.longdouble)); hl = np.longdouble(h)
    nrm = np.sqrt(hl*np.sum(w*w)); p_prev = np.zeros_like(Sd); p_cur = w/nrm; a_prev = np.longdouble(0)
    av = np.zeros(N+1); out = {k: np.zeros(N+1, dtype=complex) for k in funcs}
    for n in range(N+1):
        pt = p_cur.astype(np.float64)
        for k, F in funcs.items():
            out[k][n] = h*np.dot(F, pt)
        q = Sd*p_cur - a_prev*p_prev; an = np.sqrt(hl*np.sum(q*q)); av[n] = float(an)
        p_prev, p_cur = p_cur, q/an; a_prev = an
    return av, out, float(nrm)

def Wapply(a, c):
    M = len(c) - 3
    m = np.arange(M)
    am1 = np.concatenate([[0.0], a[:M-1]])
    out = (rho2*m + cc - a[:M]**2 - am1**2)*c[:M] - a[:M]*a[1:M+1]*c[2:M+2]
    out[2:] += -a[:M-2]*a[1:M-1]*c[:M-2]
    return out

def step_F(S, x0):   # U(1_[-x0,x0])(s)
    return np.pi**-0.5*np.exp((0.5 - 1j*S)*np.log(x0))/(0.5 - 1j*S)
def dpsi_K(S, x0):   # psi'(x0) = (2 sqrt pi)^{-1} int e(s)(is-1/2) x0^{is-3/2} ds
    return (1j*S - 0.5)*np.exp((1j*S - 1.5)*np.log(x0))/(2*np.sqrt(np.pi))
def psi_K(S, x0):
    return np.exp((1j*S - 0.5)*np.log(x0))/(2*np.sqrt(np.pi))

def smooth_numbers(PR, X):
    out = [1]
    for p in PR:
        new = []
        for v in out:
            w = v
            while w <= X:
                new.append(w); w *= p
        out = new
    return sorted(set(out))

def cum_growth(a, b, Ms, ex):
    Wb = Wapply(a, b); cum = np.sqrt(np.cumsum(np.abs(Wb)**2))
    return [cum[M]/M**ex for M in Ms]

# ================================================================== [C] archimedean control
NA = 1600
S = grid(NA)
say('grid: h=%.2f, N=%d (P empty and P={2},{2,3}), lambda=%.1f' % (h, NA, lam))
lA = logL(S, [])
phA = np.exp(-1j*lA.imag)
fA = {'b1': step_F(S, 1.0)*phA, 'd1': np.conj(phA)*dpsi_K(S, 1.0)}
aA, oA, _ = stieltjes(S, lA, NA, fA)
nn = np.arange(NA+1)
ainf = np.sqrt((nn + 0.5)*(nn + 1))
say('[C] archimedean control')
errA = np.max(np.abs(aA - ainf)/ainf)
check('[C1] a_n = sqrt((n+1/2)(n+1)) for n<=%d' % NA, errA < 1e-12, 'max rel err %.1e' % errA)
WbA = Wapply(aA, oA['b1']); cumA = np.cumsum(np.abs(WbA)**2)
sums = [cumA[M-1] for M in (50, 100, 200, 400)]
say('      sum_{m<M}|(W b^inf)_m|^2, M=50,100,200,400: ' + ', '.join('%.2f' % v for v in sums) + ' (O1 section 5 (F): 594.50 -> 613.53)')
check('[C2] O1 section 5 (F) partial sums reproduced', abs(sums[0] - 594.50) < 0.01 and abs(sums[3] - 613.53) < 0.01)
dA = np.sqrt(np.cumsum(np.abs(oA['d1'])**2))
rA = [dA[M]/M**0.75 for M in (100, 400, 1590)]
say('      archimedean derivative functional /M^{3/4} at M=100,400,1590: ' + ', '.join('%.3f' % v for v in rA))
check('[C3] archimedean derivative functional ~ M^{3/4} (bounded ratio)', max(rA)/min(rA) < 1.1)

# ================================================================== [A] P={2} pipeline continuity
say('[A] pipelines')
l2 = logL(S, [2])
a2, _, _ = stieltjes(S, l2, NA, {})
d2 = np.abs(a2 - ainf)/np.sqrt(nn)
wins2 = [np.max(d2[lo:hi]) for lo, hi in [(100, 300), (300, 1000), (1000, 1600)]]
say('      P={2}: max|a_n-a^inf_n|/sqrt n on [100,300),[300,1000),[1000,1600): ' + ', '.join('%.4f' % v for v in wins2) + ' (O3S output: 0.6779, 0.6669, 0.6600)')
check('[A1] P={2} pipeline reproduces the O3S [A] numbers', all(abs(u - v) < 5e-5 for u, v in zip(wins2, [0.6779, 0.6669, 0.6600])))

# ================================================================== P={2,3} main pass
PR = [2, 3]
lV = logL(S, PR)
phV = np.exp(-1j*lV.imag)
mV = theta_mult(S, PR)
m2 = theta_mult(S, [2]); m3 = theta_mult(S, [3])
XS = [0.25, 0.5, 0.7, 1.0, 1.414, 2.0, 3.0]
F = {}
for x in XS:
    F[('b', x)] = step_F(S, x)*phV
one = step_F(S, 1.0)
combos = {
    'theta_2 1_I = 1_[1]-1/2 1_[2]': m2*one,
    'theta_3 1_I = 1_[1]-1/3 1_[3]': m3*one,
    '1_[2]-2*1_[1]': step_F(S, 2.0) - 2*one,
    '1_[3]-3*1_[1]': step_F(S, 3.0) - 3*one,
    '1_[6]-6*1_[1]': step_F(S, 6.0) - 6*one,
    '1_[1]-1_[sqrt2] (two classes)': one - step_F(S, math.sqrt(2)),
    '1_[1]-1_[pi] (two classes)': one - step_F(S, math.pi),
    'theta_V 1_I (image)': mV*one,
}
for k, v in combos.items():
    F[('o', k)] = v*phV
F[('d', 1.0)] = np.conj(phV)*dpsi_K(S, 1.0)
F[('d', 0.7)] = np.conj(phV)*dpsi_K(S, 0.7)
F[('p', 1.0)] = np.conj(phV)*psi_K(S, 1.0)
F[('p', 0.5)] = np.conj(phV)*psi_K(S, 0.5)
F[('p', 0.3)] = np.conj(phV)*psi_K(S, 0.3)
aV, oV, nrmV = stieltjes(S, lV, NA, F)
say('      P={2,3} pass done')
dV = (aV - ainf)/np.sqrt(nn + 1)
winsV = [np.max(np.abs(dV[lo:hi])) for lo, hi in [(100, 300), (300, 1000), (1000, 1600)]]
say('      P={2,3}: max|a_n-a^inf_n|/sqrt n on [100,300),[300,1000),[1000,1600): ' + ', '.join('%.4f' % v for v in winsV))
seg = dV[200:NA]
Fs = np.abs(np.fft.rfft((seg - seg.mean())*np.hanning(len(seg)), n=1 << 17))
om = 2*np.pi*np.fft.rfftfreq(1 << 17)
loc = [i for i in range(1, len(Fs)-1) if Fs[i] >= Fs[i-1] and Fs[i] >= Fs[i+1]]
top = sorted(loc, key=lambda i: -Fs[i])[:6]
freqs = sorted(om[i] for i in top[:4])
Om = lambda g: 4*math.atan(g) - math.pi
pred = sorted([Om(2), Om(3), Om(6), Om(1.5)])
say('      dominant frequencies (top 6): ' + ', '.join('%.4f(%.2f)' % (om[i], Fs[i]/Fs[top[0]]) for i in top))
say('      Omega_gamma = 4 arctan(gamma) - pi for gamma = 3/2, 2, 3, 6: ' + ', '.join('%.4f' % v for v in pred) + '; for 9/8, 4/3: %.4f, %.4f' % (Om(9/8), Om(4/3)))
check('[A2] four strongest frequencies = Omega_{3/2}, Omega_2, Omega_3, Omega_6 (A-JACOBI-RESONANCE {2,3})', all(abs(u - v) < 2e-3 for u, v in zip(freqs, pred)))

# [R] reality
say('[R] Proposition B_P (reality), P={2,3}')
mm = np.arange(NA+1)
rmax = 0.0
for k in [('b', 0.5), ('b', 1.0), ('b', 2.0), ('o', 'theta_V 1_I (image)')]:
    z = oV[k]*(1j)**mm
    rmax = max(rmax, np.max(np.abs(z.imag))/np.max(np.abs(z)))
pmax = 0.0
for k in [('p', 1.0), ('d', 1.0)]:
    z = oV[k]*(-1j)**mm                   # psi_m(x0), psi_m'(x0) (functionals int e_m(s) K(s) ds)
    pmax = max(pmax, np.max(np.abs(z.imag))/np.max(np.abs(z)))
say('      max |Im(i^m b_m)|/max|b| = %.1e; max |Im((-i)^m psi_m(1))|, |Im((-i)^m psi_m\'(1))| (rel) = %.1e' % (rmax, pmax))
check('[audit_one] i^m <g,psi_m> real for real step functions; (-i)^m psi_m real', rmax < 1e-13 and pmax < 1e-10)

# [I] Proposition C_P
say('[I] Proposition C_P (exact formal action), P={2,3}')
Ierr = 0.0
for x0 in (1.0, 0.7):
    b = oV[('b', x0)]
    dpm = oV[('d', x0)]                   # psi_m'(x0)
    intm = np.conj(b)/2                   # int_0^{x0} psi_m = conj(b_m)/2
    lhs = Wapply(aV, b)
    M = len(lhs)
    rhs = 2*np.conj(x0**2*dpm[:M] + (rho2*np.arange(M) + cc + 0.25)*intm[:M])
    Ierr = max(Ierr, np.max(np.abs(lhs - rhs))/np.max(np.abs(lhs)))
say('      max |(Wb)_m - 2 conj[x0^2 psi_m\'(x0) + (rho^2 m+c+1/4) int_0^{x0} psi_m]| / max|Wb| = %.1e (x0=1, 0.7)' % Ierr)
check('[I1] Proposition C_P holds numerically', Ierr < 1e-10)

# [D] derivative functional
say('[D] derivative functional, P={2,3}')
for x0 in (1.0, 0.7):
    dd = np.sqrt(np.cumsum(np.abs(oV[('d', x0)])**2))
    r = [dd[M]/M**1.25 for M in (100, 400, 800, 1590)]
    say('      x0=%.1f: (sum_{m<=M}|psi_m\'(x0)|^2)^{1/2}/M^{5/4} at M=100,400,800,1590: ' % x0 + ', '.join('%.3f' % v for v in r))
    check('[D] x0=%.1f: at least linear growth (ratio/M^{5/4} stays >= 0.5 of its value at M=400)' % x0, min(r[1:]) > 0.5*r[1])

# [S] scan
say('[S] scan of step functions, P={2,3} (cumulative |W b|_M / M^{5/4}, M=400,800,1590)')
Ms = [400, 800, 1590]
for x in XS:
    g = cum_growth(aV, oV[('b', x)], Ms, 1.25)
    say('      x0=%5.3f: %s   (/x0: %s)' % (x, ' '.join('%.3f' % v for v in g), ' '.join('%.3f' % (v/x) for v in g)))
    check('[S] x0=%.3f not square summable (ratio does not decay)' % x, g[-1] > 0.5*g[0])

# [O] combinations
say('[O] step combinations, P={2,3}: cumulative |W g|_M / M^{5/4} and / M^{3/4}, M=400,800,1590')
for k in combos:
    g5 = cum_growth(aV, oV[('o', k)], Ms, 1.25); g3 = cum_growth(aV, oV[('o', k)], Ms, 0.75)
    say('      %-34s /M^{5/4}: %s   /M^{3/4}: %s' % (k, ' '.join('%.3f' % v for v in g5), ' '.join('%.3f' % v for v in g3)))
    if k.startswith('theta_V'):
        check('[O] %s drops to the archimedean scale (/M^{5/4} decays, /M^{3/4} bounded)' % k, g5[-1] < 0.6*g5[0] and max(g3)/min(g3) < 1.3)
    else:
        check('[O] %s grows like M^{5/4}' % k, g5[-1] > 0.5*g5[0])

# [TH] theta_V image blocks
say('[TH] NUM: theta_V(1_I), P={2,3}: |(W b_theta)_m| m^{-1/4} on blocks (rms / max), chains r=0,1')
Wth = Wapply(aV, oV[('o', 'theta_V 1_I (image)')])
for r in (0, 1):
    parts = []
    for lo, hi in [(100, 300), (300, 800), (800, 1590)]:
        idx = np.arange(lo + ((r - lo) % 2), hi, 2)
        v = np.abs(Wth[idx])*idx**-0.25
        parts.append('%.2f/%.2f' % (np.sqrt(np.mean(v**2)), np.max(v)))
    say('      r=%d: %s' % (r, '  '.join(parts)))

# [N] eps_M
say('[N] Lemma 3.3: eps_M(1_I), P={2,3}')
b1 = oV[('b', 1.0)]
epsM = [math.sqrt(np.sum((np.arange(M+1)/M)**2*np.abs(b1[:M+1])**2)) for M in (50, 100, 200, 400, 800, 1600)]
say('      eps_M at M=50,100,200,400,800,1600: ' + ', '.join('%.4f' % v for v in epsM))
check('[N] eps_M decreasing to 0', all(epsM[i+1] < epsM[i] for i in range(len(epsM)-1)))

# [P] psi_0
say('[P] psi_0 explicit formula, P={2,3}')
p0 = 1/nrmV
pmaxerr = 0.0
for x0 in (1.0, 0.5, 0.3):
    num = oV[('p', x0)][0]
    form = 2*math.sqrt(math.pi)*p0*sum(math.exp(-math.pi*n*n*x0*x0) for n in smooth_numbers(PR, 200))
    pmaxerr = max(pmaxerr, abs(num - form)/abs(form))
    say('      x=%.1f: inverse Mellin %.10f, formula %.10f' % (x0, num.real, form))
check('[P] psi_0 = 2 sqrt(pi) p_0 sum_{n in N_P} exp(-pi n^2 x^2)', pmaxerr < 1e-9)

# ================================================================== [O3] P={2,3,5}
N3 = 800
S3 = grid(N3)
l3 = logL(S3, [2, 3, 5])
ph3 = np.exp(-1j*l3.imag)
one3 = step_F(S3, 1.0)
F3 = {'1_I': one3*ph3, 'theta_5 1_I': theta_mult(S3, [5])*one3*ph3, 'theta_V 1_I': theta_mult(S3, [2, 3, 5])*one3*ph3}
a3, o3, _ = stieltjes(S3, l3, N3, F3)
say('[O3] P={2,3,5}, N=800: cumulative |W g|_M / M^{5/4} and / M^{3/4}, M=200,400,790')
for k in F3:
    g5 = cum_growth(a3, o3[k], [200, 400, 790], 1.25); g3 = cum_growth(a3, o3[k], [200, 400, 790], 0.75)
    say('      %-12s /M^{5/4}: %s   /M^{3/4}: %s' % (k, ' '.join('%.3f' % v for v in g5), ' '.join('%.3f' % v for v in g3)))
    if k == 'theta_V 1_I':
        check('[O3] theta_V 1_I drops (/M^{5/4} decays)', g5[-1] < 0.7*g5[0])
    else:
        check('[O3] %s grows like M^{5/4}' % k, g5[-1] > 0.5*g5[0])

# ================================================================== [K] [M] x-picture
def herm_sum_vec(coef, xs, nmax):
    xs = np.asarray(xs, dtype=float)
    hm1 = np.zeros_like(xs); h0 = np.ones_like(xs)
    logs = math.log(2**0.25) - math.pi*xs*xs
    Ssum = np.zeros(xs.shape, dtype=complex); Sd = np.zeros(xs.shape, dtype=complex)
    tp = 2*math.sqrt(math.pi)*xs
    for n in range(nmax + 1):
        sc = np.exp(np.maximum(logs, -745.0))*(logs > -745.0)
        val = h0*sc
        dval = (math.sqrt(4*math.pi*n)*hm1*sc if n > 0 else 0.0) - 2*math.pi*xs*val
        cn = coef[n]
        if cn != 0:
            Ssum += cn*val; Sd += cn*dval
        hn1 = (tp*h0 - math.sqrt(n)*hm1)/math.sqrt(n + 1)
        hm1, h0 = h0, hn1
        m = np.maximum(np.abs(h0), np.abs(hm1))
        big = m > 1e150
        if big.any():
            hm1 = np.where(big, hm1/m, hm1); h0 = np.where(big, h0/m, h0)
            logs = np.where(big, logs + np.log(np.where(big, m, 1.0)), logs)
    return Ssum, Sd

def coherent_even(alpha, nmax):
    c = np.zeros(nmax + 1, dtype=complex)
    la = math.log(abs(alpha)); ph = alpha/abs(alpha)
    for n in range(0, nmax + 1, 2):
        c[n] = math.exp(-abs(alpha)**2/2 + n*la - 0.5*math.lgamma(n+1))*ph**n
    return c

def Psi_d(alpha, x):
    a, b = alpha.real, alpha.imag
    Psi = 2**0.25*np.exp(-math.pi*(x - a/math.sqrt(math.pi))**2 + 2j*math.sqrt(math.pi)*b*x - 1j*a*b)
    return (-2*math.pi*(x - a/math.sqrt(math.pi)) + 2j*math.sqrt(math.pi)*b)*Psi

def gap_theta(y, jumps):
    pts = sorted(set([0.6*y, 0.9*y] + [n*x for x in jumps for n in smooth_numbers(PR, int(y/x) + 2) if 0.6*y < n*x < 0.9*y]))
    g, t = max((pts[i+1] - pts[i], 0.5*(pts[i] + pts[i+1])) for i in range(len(pts) - 1))
    return t/y, g/2

def test_function(N, x0=1.0, eps=0.2, theta=None, jumps=(1.0,)):
    y = N*x0
    if theta is None:
        theta, half = gap_theta(y, jumps)
    alpha = complex(math.sqrt(math.pi)*y, math.sqrt(math.pi)*theta*y)
    M = math.ceil(abs(alpha)**2/(2*(1 - eps))); nmax = 2*M
    c = coherent_even(alpha, nmax)
    cF = c*np.array([(-1j)**n for n in range(nmax + 1)])
    return dict(y=y, theta=theta, alpha=alpha, M=M, nmax=nmax, c=c, cF=cF, eps=eps, x0=x0)

def fprime(T, xi, which='c'):
    ns = smooth_numbers(PR, int(5*T['y']/xi) + 2)
    _, d = herm_sum_vec(T[which], [n*xi for n in ns], T['nmax'])
    return np.sum(np.array(ns)*d)

say('[K] Lemma 4.3_P in the x-picture, P={2,3}, x0=1, eps=1/5')
for N in [18, 27, 48, 72, 96]:
    T = test_function(N)
    fp = fprime(T, 1.0); fFp = fprime(T, 1.0, 'cF')
    main = N*0.5*(Psi_d(T['alpha'], T['y']) - Psi_d(T['alpha'], -T['y']))
    pred = 2**0.25*2*T['theta']*(1 - T['eps'])/((1 + T['theta']**2)*T['x0'])
    ns = smooth_numbers(PR, 5*N)
    gd = min(abs(n - N) for n in ns if n != N); gF = min(abs(n - T['theta']*N) for n in ns)
    ch0 = abs(0.5*(fp + fFp))/abs(0.5*fp); ch1 = abs(0.5*(fp - fFp))/abs(0.5*fp)
    say('      N=%3d theta=%.4f M=%6d gap(direct)=%2d gap(Fourier)=%.2f  |f\'/main-1|=%.1e  |f\'|/M=%.4f (pred %.4f)  chain parts/(f\'/2): %.4f %.4f'
        % (N, T['theta'], T['M'], gd, gF, abs(fp/main - 1), abs(fp)/T['M'], pred, ch0, ch1))
    if N >= 27:
        check('[K] N=%d: f\'(x0)=N(Psi^ev)\'(y)+o(1), ratio to prediction, chain parts 1/2' % N,
              abs(fp/main - 1) < 1e-8 and abs(abs(fp)/T['M']/pred - 1) < 2e-3 and abs(ch0 - 1) < 1e-6 and abs(ch1 - 1) < 1e-6)
for N, num in [(27, 24), (48, 36)]:
    T = test_function(N, theta=num/N)
    fp = fprime(T, 1.0); fFp = fprime(T, 1.0, 'cF')
    ch0 = abs(0.5*(fp + fFp))/abs(0.5*fp); ch1 = abs(0.5*(fp - fFp))/abs(0.5*fp)
    say('      contrast N=%d, theta=%d/%d (theta N in N_P): chain parts/(f\'/2): %.4f %.4f' % (N, num, N, ch0, ch1))
    check('[K] contrast N=%d: Fourier packet on a P-unit removes the main term of chain 0' % N, ch0 < 1e-6 and abs(ch1 - 2) < 1e-6)

say('[M] partial moments, P={2,3}: D(g)/(y (Psi^ev)\'(y)), D(g)=sum_i a_i x_i^2 f\'(x_i), y=N x_C (x_C=1)')
mcases = {
    'theta_2 1_I': ([(1.0, 1.0), (-0.5, 2.0)], lambda N: 1 - (N % 2 == 0)),
    'theta_3 1_I': ([(1.0, 1.0), (-1/3, 3.0)], lambda N: 1 - (N % 3 == 0)),
    'theta_V 1_I': ([(1.0, 1.0), (-0.5, 2.0), (-1/3, 3.0), (1/6, 6.0)], lambda N: (1 - (N % 2 == 0))*(1 - (N % 3 == 0))),
}
for name, (steps, mpred) in mcases.items():
    row = []
    for N in [27, 54, 64, 81]:
        T = test_function(N, jumps=[x for _, x in steps])
        D = sum(a*x*x*fprime(T, x) for a, x in steps)
        main = T['y']*0.5*(Psi_d(T['alpha'], T['y']) - Psi_d(T['alpha'], -T['y']))
        row.append((N, D/main, mpred(N)))
    say('      %-12s ' % name + '  '.join('N=%d: %.4f%+.4fi (pred %d)' % (N, v.real, v.imag, p) for N, v, p in row))
    check('[M] %s: ratio = partial moment m_C(N)' % name, all(abs(v - p) < 1e-6 for _, v, p in row))
for name, steps in [('1_[1]-1_[sqrt2]', [(1.0, 1.0), (-1.0, math.sqrt(2))]), ('1_[1]-1_[pi]', [(1.0, 1.0), (-1.0, math.pi)])]:
    T = test_function(81, jumps=[x for _, x in steps])
    D = sum(a*x*x*fprime(T, x) for a, x in steps)
    main = T['y']*0.5*(Psi_d(T['alpha'], T['y']) - Psi_d(T['alpha'], -T['y']))
    say('      %-16s N=81: %.6f%+.6fi (pred 1: only the class of 1 hits)' % (name, (D/main).real, (D/main).imag))
    check('[M] %s at N=81: only class C contributes' % name, abs(D/main - 1) < 1e-6)

# ================================================================== [B] P-unit gaps
say('[B] gaps between consecutive elements of N_{2,3} (Lemma 1.3_P)')
LIM = 2**200
els = smooth_numbers(PR, LIM)
rows = []
for k in range(1, len(els) - 1):
    N = els[k]
    if N < 2**10:
        continue
    g = min(els[k+1] - N, N - els[k-1])
    rel = g/N
    rows.append((N.bit_length(), rel, rel*math.log2(4*N)))
for lo, hi in ((10, 50), (50, 100), (100, 150), (150, 201)):
    sel = [r for r in rows if lo <= r[0] < hi]
    say('      bit length of N in [%d,%d): %d elements; min relative gap %.3e; min (relative gap)*log2(4N) %.3f'
        % (lo, hi, len(sel), min(r[1] for r in sel), min(r[2] for r in sel)))
check('[B] relative gaps stay above 1/(4 log2(4N))^2 on the range', min(r[1]*(4*math.log2(2**r[0]))**2 for r in rows) > 1)

say('')
say('SUMMARY: ' + ('ALL CHECKS PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL)))
