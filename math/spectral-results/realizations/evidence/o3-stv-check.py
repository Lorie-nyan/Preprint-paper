#!/usr/bin/env python3
"""Evidence script for the local sub-claim O3-SEMILOCAL-TRUNCATION-OBSTRUCTION (proof file
proofs/route-c-o3-semilocal-truncation-vector.md).  NUMERICAL CROSS-CHECKS ONLY: no conclusion of the
proof file rests on this script; the [TH] group (theta_V-transport) is the only place where a numerical
observation is reported as such (NUM) and it is not used anywhere as a premise.

Setting (proof file section 1): P={2}, sigma=1/2, lambda=1 (rho^2=8 pi, c=2 pi-1/4).  Spectral picture
L^2(R,ds); e_m(s)=p_m(s)L_V(s), L_V(s)=L_inf(1/2-is)L_2(1/2-is), L_inf(z)=pi^{-z/2}Gamma(z/2),
L_2(z)=(1-2^{-z})^{-1}; p_m real orthonormal for w=|L_V|^2 (actual Route C weight, O2 (1)).
x-picture: psi_m=U^{-1}e_m, U f(s)=pi^{-1/2} int_0^inf f(v) v^{-1/2-is} dv on even functions.
Archimedean control: the same with L_2 removed (O1).

Groups (labels as in section 9 of the proof file):
 [C]  control (archimedean): a_n against sqrt((n+1/2)(n+1)); b=V^*1_I against O1 (8),(11); O1 section 5 (F) sums.
 [A]  semilocal pipeline: max|a_n-a^inf_n|/sqrt n on three windows (reproduces A-JACOBI-RESONANCE numerics).
 [R]  Proposition B (reality): i^m b_m real for real even functions (semilocal), psi_m in i^m * real.
 [I]  Proposition C (exact formal action): (Wb)_m = 2 conj[x0^2 psi_m'(x0) + (rho^2 m + c + 1/4) int_0^x0 psi_m].
 [D]  derivative functional on F^(M): (sum_{m<=M}|psi_m'(x0)|^2)^{1/2}: archimedean ~ M^{3/4}, semilocal ~ M^{5/4}.
 [K]  Lemma 4.3 (amplification): coherent-state test functions f_K = E chi_K, K=2,3,4 (x0=1, theta*=3/4,
      eps=1/5): ||f_K||, f_K'(x0) against the main term 2^K Psi'(y), |f_K'(x0)|/M_K, support of the
      coefficients, the decomposition of <1_I, W f_K>, and the chain parts (Pi_r f_K)'(x0).
 [S]  scan of step functions 1_{[-x0,x0]}: archimedean square-summable only at x0=lambda; semilocal never.
 [O]  Theorem A(ii) (orbit moments): growth coefficient of |W g|_M / M^{5/4} proportional to the orbit moment;
      moment zero (theta_V-images) drops to the archimedean scale M^{3/4}.
 [TH] NUM only: theta_V(1_I) = 1_I - 1/2 1_{2I}: |(W b_theta)_m| m^{-1/4} on blocks of both chains.
 [N]  Lemma 3.3: eps_M = (sum_{m<=M}(m/M)^2 |b_m|^2)^{1/2} -> 0.
 [P]  psi_0 = 2 sqrt(pi) p_0 sum_k exp(-pi 4^k x^2) > 0 (Theorem A(iii) input).
Run:  python3 -I route-c-o3-stv-check.py > route-c-o3-stv-check.out.txt
(numpy only; long double Stieltjes on a uniform grid h=0.05, |s|<=2.6N+80, N=1600; about 1 minute)."""
import math, sys, time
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
N = 1600
h = 0.05
L = 2.6*N + 80
S = np.arange(-L, L + h/2, h)
logLinf = -(0.5 - 1j*S)/2*np.log(np.pi) + loggamma(0.25 - 0.5j*S)
one_minus = 1 - 2**-0.5*np.exp(1j*S*np.log(2))
L2f = 1/one_minus                       # L_2(1/2 - is) = (1 - 2^{-1/2+is})^{-1}
mV = 1 - 2**-0.5*np.exp(-1j*S*np.log(2))  # m_V = 1/conj(L_2f)
logLV = logLinf - np.log(one_minus)

def stieltjes(logL, onestep):
    Sd = S.astype(np.longdouble); w = np.exp(logL.real.astype(np.longdouble)); hl = np.longdouble(h)
    nrm = np.sqrt(hl*np.sum(w*w)); p_prev = np.zeros_like(Sd); p_cur = w/nrm; a_prev = np.longdouble(0)
    av = np.zeros(N+1)
    for n in range(N+1):
        onestep(n, p_cur.astype(np.float64))
        q = Sd*p_cur - a_prev*p_prev; an = np.sqrt(hl*np.sum(q*q)); av[n] = float(an)
        p_prev, p_cur = p_cur, q/an; a_prev = an
    return av

def Wapply(a, c):
    M = len(c) - 3
    m = np.arange(M)
    am1 = np.concatenate([[0.0], a[:M-1]])
    out = (rho2*m + cc - a[:M]**2 - am1**2)*c[:M] - a[:M]*a[1:M+1]*c[2:M+2]
    out[2:] += -a[:M-2]*a[1:M-1]*c[:M-2]
    return out

def step_F(x0):   # U(1_[-x0,x0])(s)
    return np.pi**-0.5*np.exp((0.5 - 1j*S)*np.log(x0))/(0.5 - 1j*S)
def dpsi_K(x0):   # psi'(x0) = (2 sqrt pi)^{-1} int e(s)(is-1/2) x0^{is-3/2} ds
    return (1j*S - 0.5)*np.exp((1j*S - 1.5)*np.log(x0))/(2*np.sqrt(np.pi))
def psi_K(x0):
    return np.exp((1j*S - 0.5)*np.log(x0))/(2*np.sqrt(np.pi))

XS = [0.25, 0.5, 0.7, 0.9, 1.0, 1.1, 1.414, 2.0, 3.0]
T0 = time.time()
say('grid: h=%.2f, |s|<=%.0f, %d nodes, N=%d, lambda=%.1f' % (h, L, len(S), N, lam))

# ------------------------------------------------------------------ archimedean pass (+ coherent states)
x0K, th, eps = 1.0, 0.75, 0.2
Ks = [2, 3, 4]
par = {}
for K in Ks:
    y = 2**K*x0K
    a_ = math.sqrt(math.pi)*y; b_ = math.sqrt(math.pi)*th*y
    mu = a_*a_ + b_*b_
    par[K] = dict(y=y, a=a_, b=b_, mu=mu, M=math.ceil(mu/(2*(1-eps))), alpha=complex(a_, b_))
phA = np.exp(-1j*logLinf.imag)          # conj(L_inf)/|L_inf|
A_funcs = {('b', x): step_F(x)*phA for x in XS}
A_funcs[('d', 1.0)] = np.conj(phA)*dpsi_K(1.0)
A_funcs[('d', 0.7)] = np.conj(phA)*dpsi_K(0.7)
A_out = {k: np.zeros(N+1, dtype=complex) for k in A_funcs}
Uchi = {K: np.zeros_like(S, dtype=complex) for K in Ks}
def logc(n, al):
    return -abs(al)**2/2 + n*np.log(al) - 0.5*math.lgamma(n+1)
def stepA(n, pt):
    for k, F in A_funcs.items():
        A_out[k][n] = h*np.dot(F, pt)
    for K in Ks:
        if n <= par[K]['M']:
            Uchi[K] += np.exp(logc(2*n, par[K]['alpha']))*(-1j)**n*pt
aA = stieltjes(logLinf, stepA)
for K in Ks:
    Uchi[K] *= np.exp(1j*logLinf.imag)
say('archimedean pass done')

# ------------------------------------------------------------------ semilocal pass
phV = np.exp(-1j*logLV.imag)
S_funcs = {('b', x): step_F(x)*phV for x in XS}
S_funcs[('bth', 1.0)] = mV*step_F(1.0)*phV          # theta_V(1_I)
S_funcs[('d', 1.0)] = np.conj(phV)*dpsi_K(1.0)
S_funcs[('d', 0.7)] = np.conj(phV)*dpsi_K(0.7)
S_funcs[('p', 1.0)] = np.conj(phV)*psi_K(1.0)
UEchi = {K: L2f*Uchi[K] for K in Ks}
for K in Ks:
    S_funcs[('f', K)] = UEchi[K]*phV
S_out = {k: np.zeros(N+1, dtype=complex) for k in S_funcs}
def stepS(n, pt):
    for k, F in S_funcs.items():
        S_out[k][n] = h*np.dot(F, pt)
aS = stieltjes(logLV, stepS)
say('semilocal pass done')
m_all = np.arange(N+1)

# ------------------------------------------------------------------ [C]
say('=== [C] archimedean control ===')
ainf = np.sqrt((m_all + 0.5)*(m_all + 1.0))
err = np.max(np.abs(aA - ainf)/ainf)
check('[C1] max_n<=1600 |a_n - sqrt((n+1/2)(n+1))|/a_n < 1e-13', err < 1e-13, '(%.2e)' % err)
# O1 (11): I_m = int_0^lam h_{2m}; h_n(lam) by the normalized recurrence; b_m = (-i)^m 2 I_m
hv = np.zeros(2*N+3); hv[0] = 2**0.25*math.exp(-math.pi*lam**2)
hv[1] = 2*math.sqrt(math.pi)*lam*hv[0]
for n in range(1, 2*N+2):
    hv[n+1] = (2*math.sqrt(math.pi)*lam*hv[n] - math.sqrt(n)*hv[n-1])/math.sqrt(n+1)
I = np.zeros(N+1)
I[0] = 2**0.25*math.erf(math.sqrt(math.pi)*lam)/2
for m in range(1, N+1):
    I[m] = math.sqrt((2*m-1)/(2*m))*I[m-1] - math.sqrt(2/(2*m))*hv[2*m-1]/math.sqrt(2*math.pi)
bO1 = (-1j)**m_all*2*I
bA = A_out[('b', 1.0)]
e1 = np.max(np.abs(bA - bO1))/np.max(np.abs(bO1))
check('[C2] spectral b_m against O1 (8),(11): max rel. deviation < 1e-10', e1 < 1e-10, '(%.2e)' % e1)
WbA = Wapply(aA, bA)
cum = np.cumsum(np.abs(WbA)**2)
say('  [C3] O1 section 5 (F): sum_{m<M}|(Wb)_m|^2 at M=50,100,200,400:', ['%.2f' % cum[M-1] for M in (50, 100, 200, 400)],
    ' (O1 records 594.50 -> 613.53); at M=1590: %.2f' % cum[1589])
check('[C3] partial sums match O1 to 0.05', abs(cum[49] - 594.50) < 0.05 and abs(cum[399] - 613.53) < 0.05)

# ------------------------------------------------------------------ [A]
say('=== [A] semilocal pipeline (A-JACOBI-RESONANCE numerics) ===')
d = aS - ainf
vals = [np.max(np.abs(d[lo:hi])/np.sqrt(np.arange(lo, hi))) for lo, hi in [(100, 300), (300, 1000), (1000, 1600)]]
say('  max|a_n - a^inf_n|/sqrt n on [100,300),[300,1000),[1000,1600): %.4f %.4f %.4f  (record: 0.678 0.667 0.660)' % tuple(vals))
check('[A1] reproduces 0.678/0.667/0.660 to 1e-3', all(abs(v - t) < 1e-3 for v, t in zip(vals, (0.678, 0.667, 0.660))))

# ------------------------------------------------------------------ [R]
say('=== [R] Proposition B (reality) ===')
for key in [('b', 0.5), ('b', 1.0), ('b', 2.0), ('bth', 1.0)]:
    v = S_out[key]*(1j)**m_all
    r = np.max(np.abs(v.imag))/np.max(np.abs(v))
    check('[R] i^m b_m real, %s' % (key,), r < 1e-13, '(max|Im|/max = %.1e)' % r)
for key in [('d', 1.0), ('p', 1.0)]:
    v = S_out[key]*(-1j)**m_all
    r = np.max(np.abs(v.imag))/np.max(np.abs(v))
    check('[R] (-i)^m psi_m(x0), (-i)^m psi_m\'(x0) real, %s' % (key,), r < 1e-11, '(max|Im|/max = %.1e)' % r)

# ------------------------------------------------------------------ [I]
say('=== [I] Proposition C (exact formal action) ===')
for tag, a, OUT in [('arch', aA, A_out), ('semi', aS, S_out)]:
    for x0 in (1.0, 0.7):
        b = OUT[('b', x0)]; dp = OUT[('d', x0)]
        Wb = Wapply(a, b); M = len(Wb)
        pred = 2*np.conj(x0**2*dp[:M] + (rho2*m_all[:M] + cc + 0.25)*np.conj(b[:M])/2)
        r = np.max(np.abs(Wb - pred))/np.max(np.abs(Wb))
        check('[I] %s x0=%.1f: max|Wb - pred|/max|Wb| < 1e-10' % (tag, x0), r < 1e-10, '(%.1e)' % r)

# ------------------------------------------------------------------ [D]
say('=== [D] derivative functional on F^(M) ===')
for tag, OUT, expo in [('arch', A_out, 0.75), ('semi', S_out, 1.25)]:
    for x0 in (1.0, 0.7):
        cd = np.cumsum(np.abs(OUT[('d', x0)])**2)
        row = ['M=%d: %.4g (/M^%.2f=%.3f)' % (M, math.sqrt(cd[M]), expo, math.sqrt(cd[M])/M**expo) for M in (100, 200, 400, 800, 1200, 1590)]
        say('  %s x0=%.1f ' % (tag, x0) + '; '.join(row))
cdA = np.cumsum(np.abs(A_out[('d', 1.0)])**2); cdS = np.cumsum(np.abs(S_out[('d', 1.0)])**2)
check('[D] semilocal/archimedean ratio grows (x0=1): ratio at M=1590 > 4 x ratio at M=100',
      math.sqrt(cdS[1590]/cdA[1590]) > 4*math.sqrt(cdS[100]/cdA[100]) or math.sqrt(cdS[1590]/cdA[1590]) > 9,
      '(%.2f -> %.2f)' % (math.sqrt(cdS[100]/cdA[100]), math.sqrt(cdS[1590]/cdA[1590])))

# ------------------------------------------------------------------ [K]
say('=== [K] Lemma 4.3: coherent-state test functions (x0=1, theta*=3/4, eps=1/5) ===')
bS1 = S_out[('b', 1.0)]; WbS = Wapply(aS, bS1)
dpS = S_out[('d', 1.0)]
Enorm = 1/(1 - 2**-0.5)
for K in Ks:
    P = par[K]; M = P['M']; y = P['y']
    UE = UEchi[K]
    nf = math.sqrt(h*np.sum(np.abs(UE)**2)); nchi = math.sqrt(h*np.sum(np.abs(Uchi[K])**2))
    fp = h*np.sum(UE*dpsi_K(x0K)); fv = h*np.sum(UE*psi_K(x0K))
    xa = P['a']/math.sqrt(math.pi); kap = 2*math.sqrt(math.pi)*P['b']
    Psi = lambda x: 2**0.25*np.exp(-math.pi*(x - xa)**2 + 1j*kap*x - 1j*P['a']*P['b'])
    dPsi = lambda x: (-2*math.pi*(x - xa) + 1j*kap)*Psi(x)
    main = 2**K*0.5*(dPsi(y) - dPsi(-y))
    lowmain = 2**K*2**-0.75*kap*(1 - (4*math.pi*y + kap)/kap*math.exp(-4*math.pi*y*y))
    fm = S_out[('f', K)]
    tail = math.sqrt(np.sum(np.abs(fm[M+1:])**2)/np.sum(np.abs(fm)**2))
    direct = np.sum(np.conj(fm[:M+1])*WbS[:M+1])
    mm = np.arange(M+1)
    Nterm = rho2*np.sum(mm*np.conj(fm[:M+1])*bS1[:M+1])
    cterm = cc*np.sum(np.conj(fm[:M+1])*bS1[:M+1])
    D2 = direct - Nterm - cterm
    d0 = np.sum(fm[:M+1][0::2]*dpS[:M+1][0::2]); d1 = np.sum(fm[:M+1][1::2]*dpS[:M+1][1::2])
    epsM = math.sqrt(np.sum((mm/M)**2*np.abs(bS1[:M+1])**2))
    say('  K=%d y=%g mu=%.2f M=%d: ||chi||=%.4f ||f||=%.4f (bound %.4f); f\'(x0)=%.3f%+.3fi; main term %.3f%+.3fi; |f\'-main|/|main|=%.1e; |f\'|/M=%.3f'
        % (K, y, P['mu'], M, nchi, nf, Enorm, fp.real, fp.imag, main.real, main.imag, abs(fp - main)/abs(main), abs(fp)/M))
    say('       coefficients beyond M (relative l2): %.1e ; |f(x0)|=%.3f ; <1_I,Wf>: |total|=%.2f, |D^2 part|=%.2f vs 2|x0^2 f\'|=%.2f, |N part|=%.2f, |c part|=%.2f; rho^2 M eps_M ||f||=%.1f'
        % (tail, abs(fv), abs(direct), abs(D2), 2*x0K**2*abs(fp), abs(Nterm), abs(cterm), rho2*M*epsM*nf))
    say('       chain parts: (Pi_0 f)\'(x0)/f\'(x0) = %.4f%+.4fi, (Pi_1 f)\'(x0)/f\'(x0) = %.4f%+.4fi' % ((d0/fp).real, (d0/fp).imag, (d1/fp).real, (d1/fp).imag))
    check('[K] K=%d: ||f|| <= ||E|| ||chi||, coefficients vanish beyond M (rel. < 1e-12), |main| >= the explicit lower bound' % K,
          nf <= Enorm*nchi + 1e-12 and tail < 1e-12 and abs(main) >= lowmain*(1 - 1e-12))
    if K >= 3:
        check('[K] K=%d (asymptotic regime): |f\'-main|/|main| < 0.01, |f\'|/M > 0.85, |chain parts - 1/2| < 0.01' % K,
              abs(fp - main)/abs(main) < 0.01 and abs(fp)/M > 0.85 and abs(d0/fp - 0.5) < 0.01 and abs(d1/fp - 0.5) < 0.01)
    else:
        say('       (K=2 is pre-asymptotic: y=4, the neighbouring dilates and the Fourier-image packet at 3 are within O(1); reported, not tested)')

# ------------------------------------------------------------------ [S]
say('=== [S] scan of step functions 1_[-x0,x0] (lambda=1) ===')
for tag, a, OUT, expo in [('arch', aA, A_out, 0.75), ('semi', aS, S_out, 1.25)]:
    row = []
    for x0 in XS:
        Wb = Wapply(a, OUT[('b', x0)]); c2 = np.cumsum(np.abs(Wb)**2)
        row.append('%.3g:%.3g' % (x0, math.sqrt(c2[1590])/1590**expo))
    say('  %s |Wb|_1590/1590^%.2f by x0: ' % (tag, expo) + ' '.join(row))
WbA1 = Wapply(aA, A_out[('b', 1.0)]); c2 = np.cumsum(np.abs(WbA1)**2)
check('[S1] archimedean x0=lambda: partial sums converge (|Wb|_400 vs |Wb|_1590 within 1%)', abs(math.sqrt(c2[1590]/c2[400]) - 1) < 0.01)
minsemi = min(math.sqrt(np.cumsum(np.abs(Wapply(aS, S_out[('b', x0)]))**2)[1590])/1590**1.25 for x0 in XS)
check('[S2] semilocal: |Wb|_1590/1590^{5/4} > 0.2 for every scanned x0', minsemi > 0.2, '(min %.3f)' % minsemi)
ratios = [math.sqrt(np.cumsum(np.abs(Wapply(aS, S_out[('b', x0)]))**2)[1590])/1590**1.25/x0 for x0 in XS]
say('  semilocal growth coefficient divided by the orbit moment x0: ' + ' '.join('%.3g' % r for r in ratios) + '  (Theorem A(ii): proportional to x0)')

# ------------------------------------------------------------------ [O]
say('=== [O] Theorem A(ii): orbit moments (classes of 1 and 2 coincide: 2 = 2^1 * 1) ===')
b1, b2 = S_out[('b', 1.0)], S_out[('b', 2.0)]
coef = {}
for name, cvec, mom in [('1_I', b1, 1.0), ('1_I-1/4 1_2I', b1 - 0.25*b2, 0.5), ('1_2I', b2, 2.0), ('1_I-1/2 1_2I', b1 - 0.5*b2, 0.0)]:
    Wc = Wapply(aS, cvec); c2 = np.cumsum(np.abs(Wc)**2)
    coef[name] = (math.sqrt(c2[1590])/1590**1.25, math.sqrt(c2[1590])/1590**0.75)
    say('  %-14s orbit moment %.2f: |Wg|_M/M^{5/4} at M=100,400,1590: %s ; /M^{3/4} at 1590: %.3f' % (
        name, mom, ' '.join('%.4f' % (math.sqrt(c2[M])/M**1.25) for M in (100, 400, 1590)), coef[name][1]))
audit_one = coef['1_I-1/4 1_2I'][0]/coef['1_I'][0]; audit_two = coef['1_2I'][0]/coef['1_I'][0]
check('[O1] coefficients proportional to the moment: ratios %.3f (expect 0.5), %.3f (expect 2)' % (audit_one, audit_two), abs(audit_one - 0.5) < 0.03 and abs(audit_two - 2) < 0.1)
check('[O2] moment zero: |Wg|_1590/1590^{5/4} < 0.15 x that of 1_I', coef['1_I-1/2 1_2I'][0] < 0.15*coef['1_I'][0])

# ------------------------------------------------------------------ [TH]
say('=== [TH] NUM only: theta_V(1_I) ===')
bth = S_out[('bth', 1.0)]
check('[TH0] theta_V(1_I) coefficients equal b(1_I) - 1/2 b(1_2I) (two quadratures)', np.max(np.abs(bth - (b1 - 0.5*b2)))/np.max(np.abs(bth)) < 1e-10)
Wth = Wapply(aS, bth); mm = np.arange(len(Wth))
for r in (0, 1):
    row = []
    for lo, hi in [(100, 300), (300, 800), (800, 1590)]:
        sel = mm[(mm >= lo) & (mm < hi) & (mm % 2 == r)]
        row.append('[%d,%d): max %.3f rms %.3f' % (lo, hi, np.max(np.abs(Wth[sel])*sel**-0.25), math.sqrt(np.mean((np.abs(Wth[sel])*sel**-0.25)**2))))
    say('  chain %d: |(W b_theta)_m| m^{-1/4}: ' % r + '; '.join(row))
c2 = np.cumsum(np.abs(Wth)**2)
say('  |W b_theta|_M / M^{3/4} at M=100,400,800,1590: ' + ' '.join('%.3f' % (math.sqrt(c2[M])/M**0.75) for M in (100, 400, 800, 1590)))

# ------------------------------------------------------------------ [N]
say('=== [N] Lemma 3.3: eps_M ===')
row = []
prev = None; mono = True
for M in (50, 100, 200, 400, 800, 1600):
    mmM = np.arange(M+1)
    e = math.sqrt(np.sum((mmM/M)**2*np.abs(bS1[:M+1])**2))
    row.append('M=%d: %.4f' % (M, e))
    if prev is not None and e > prev: mono = False
    prev = e
say('  semilocal 1_I: ' + '; '.join(row))
check('[N] eps_M decreasing on the sample', mono)

# ------------------------------------------------------------------ [P]
say('=== [P] psi_0 ===')
p0 = 1/math.sqrt(h*np.sum(np.exp(2*logLV.real)))
for x in (0.3, 1.0, 2.0):
    direct = (h*np.sum(np.exp(1j*logLV.imag)*np.exp(logLV.real)*p0*np.exp((1j*S - 0.5)*np.log(x)))/(2*math.sqrt(math.pi))).real
    formula = 2*math.sqrt(math.pi)*p0*sum(math.exp(-math.pi*4**k*x*x) for k in range(60))
    check('[P] psi_0(%.1f): inverse Mellin %.10f vs 2 sqrt(pi) p_0 sum_k e^{-pi 4^k x^2} %.10f' % (x, direct, formula), abs(direct - formula) < 1e-9 and formula > 0)
check('[P] psi_0(1) from the Stieltjes pass equals the formula', abs(S_out[('p', 1.0)][0].real - 2*math.sqrt(math.pi)*p0*sum(math.exp(-math.pi*4**k) for k in range(60))) < 1e-9)

say('=== summary: %s ===' % ('ALL CHECKS PASS' if not FAIL else 'FAILURES: ' + ', '.join(FAIL)))
