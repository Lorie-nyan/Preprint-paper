# -*- coding: utf-8 -*-
"""
Layer 1 of the certificate: rigorous enclosures of the two scalar sequences

    b_n = Si(2 pi n)/(2 pi)          (n>=1),   b_0 = 0
    D(n) = log(pi n) - Ci(2 pi n)    (n>=1),   D(0) = 1 - gamma - log 2

Two independent rigorous routes, both implemented in mpmath interval arithmetic:

 (A) n <= NCUT : the ENTIRE power series
        Si(z) = sum_{k>=0} (-1)^k z^{2k+1}/((2k+1)(2k+1)!)
        Ci(z) = gamma + log z + sum_{k>=1} (-1)^k z^{2k}/((2k)(2k)!)
     truncated where the terms are already decreasing; the remainder of an
     alternating series with decreasing terms is bounded by the first omitted
     term (rigorous).  All arithmetic in mpmath.iv at high precision, so the
     catastrophic cancellation (z ~ 50 => terms ~ 1e21) is captured by the
     interval width, not hidden.

 (B) n >= NCUT : the auxiliary functions
        f(x) = int_0^inf e^{-xt}/(1+t^2) dt ,  g(x) = int_0^inf t e^{-xt}/(1+t^2) dt
     with  Si(2 pi n) = pi/2 - f(2 pi n),  Ci(2 pi n) = - g(2 pi n) ,
     and the ENVELOPING asymptotic expansions
        f(x) = sum_{k<K} (-1)^k (2k)!/x^{2k+1} + (-1)^K r_K ,  0 < r_K <= (2K)!/x^{2K+1}
        g(x) = sum_{k<K} (-1)^k (2k+1)!/x^{2k+2} + (-1)^K s_K , 0 < s_K <= (2K+1)!/x^{2K+2}
     (exact, from 1/(1+t^2) = sum_{k<K} (-1)^k t^{2k} + (-1)^K t^{2K}/(1+t^2)).
     Two consecutive truncations bracket the value.
"""
import mpmath as mp
from mpmath import iv

IVDPS = 70
iv.dps = IVDPS
mp.mp.dps = 60

NCUT = 9          # n < NCUT -> series route ; n >= NCUT -> envelope route

def _ivf(x):
    return iv.mpf([x, x])

# gamma as a rigorous interval (widen a verified high-precision decimal)
_GAMMA_STR = ('0.57721566490153286060651209008240243104215933593992'
              '35988057672348848677267776646709369470632917467495')
def gamma_iv():
    g = iv.mpf(_GAMMA_STR)          # exact decimal, read exactly
    e = iv.mpf('1e-95')
    return iv.mpf([ (g-e).a, (g+e).b ])

def log2_iv():
    return iv.log(iv.mpf([2,2]))

def pi_iv():
    return iv.pi

# ---------------------------------------------------------------- route (A)
def _si_series(z):
    """rigorous interval for Si(z), z an iv.mpf with z>0."""
    zz = z*z
    term = z                      # k=0 term  z^{2k+1}/((2k+1)(2k+1)!) with k=0 -> z
    s = term
    k = 0
    prev = abs(term).b
    while True:
        k += 1
        # t_k = z^{2k+1} / ((2k+1) (2k+1)!) ;  t_k / t_{k-1} = z^2 (2k-1) / ((2k+1)^2 (2k))
        term = term * zz * iv.mpf([2*k-1, 2*k-1]) / (iv.mpf([(2*k+1)**2,(2*k+1)**2]) * iv.mpf([2*k,2*k]))
        s = s + (term if k % 2 == 0 else -term)
        cur = abs(term).b
        if cur < prev and cur < mp.mpf('1e-30'):
            break
        prev = cur
        if k > 4000: raise RuntimeError('si series no converge')
    # alternating tail bound: |R| <= |first omitted term| = next term magnitude
    nxt = abs(term).b * float(z.b)**2 / ((2*k+3)**2 * (2*k+2)) * (2*k+1)
    return iv.mpf([ (s - iv.mpf([nxt,nxt])).a, (s + iv.mpf([nxt,nxt])).b ])

def _ci_series(z):
    """rigorous interval for Ci(z) = gamma + log z + sum_{k>=1} (-1)^k z^{2k}/(2k (2k)!)."""
    zz = z*z
    term = zz/iv.mpf([4,4])       # k=1: z^2/(2*2!) = z^2/4
    s = -term
    k = 1
    prev = abs(term).b
    while True:
        k += 1
        # s_k = z^{2k}/(2k (2k)!) ; s_k/s_{k-1} = z^2 (2k-2)/(2k (2k)(2k-1))
        term = term * zz * iv.mpf([2*k-2,2*k-2]) / (iv.mpf([2*k,2*k])*iv.mpf([2*k,2*k])*iv.mpf([2*k-1,2*k-1]))
        s = s + (term if k % 2 == 0 else -term)
        cur = abs(term).b
        if cur < prev and cur < mp.mpf('1e-30'):
            break
        prev = cur
        if k > 4000: raise RuntimeError('ci series no converge')
    nxt = abs(term).b * float(z.b)**2 * (2*k) / ((2*k+2)**2 * (2*k+1))
    tot = gamma_iv() + iv.log(z) + s
    return iv.mpf([ (tot - iv.mpf([nxt,nxt])).a, (tot + iv.mpf([nxt,nxt])).b ])

# ---------------------------------------------------------------- route (B)
def _fg_envelope(x, which):
    """rigorous interval for f(x) (which='f') or g(x) (which='g') via the
    enveloping asymptotic series.  x an iv.mpf, x large."""
    xa = float(x.a)                           # a lower bound for x
    # choose the SMALLEST K whose enveloping remainder bound is below TOL,
    # capped by the optimal truncation index (~x/2) where the terms turn.
    TOL = 1e-24
    Kmax = max(1, int(xa/2.0) - 1)
    K = 1
    while K < Kmax:
        num = mp.factorial(2*K) if which=='f' else mp.factorial(2*K+1)
        p_   = 2*K+1 if which=='f' else 2*K+2
        if num/mp.mpf(xa)**p_ < TOL: break
        K += 1
    def partial(K):
        s = iv.mpf([0,0]); t = None
        for k in range(K):
            if which == 'f':
                num = mp.factorial(2*k); p = 2*k+1
            else:
                num = mp.factorial(2*k+1); p = 2*k+2
            t = iv.mpf([num,num]) / x**p
            s = s + (t if k % 2 == 0 else -t)
        # remainder magnitude bound
        if which == 'f':
            num = mp.factorial(2*K); p = 2*K+1
        else:
            num = mp.factorial(2*K+1); p = 2*K+2
        rb = iv.mpf([num,num]) / x**p
        return s, rb
    s, rb = partial(K)
    # value = s + (-1)^K * r , 0 < r <= rb
    if K % 2 == 0:
        return iv.mpf([ s.a, (s+rb).b ])
    else:
        return iv.mpf([ (s-rb).a, s.b ])

# ---------------------------------------------------------------- public API
_cache = {}
def bD_iv(n):
    """returns (b_n, D_n) as mpmath.iv intervals, rigorously."""
    n = int(n)
    if n in _cache: return _cache[n]
    if n == 0:
        b = iv.mpf([0,0])
        D = iv.mpf([1,1]) - gamma_iv() - log2_iv()
    else:
        z = 2*pi_iv()*iv.mpf([n,n])
        if n < NCUT:
            Si = _si_series(z); Ci = _ci_series(z)
        else:
            f = _fg_envelope(z,'f'); g = _fg_envelope(z,'g')
            Si = pi_iv()/iv.mpf([2,2]) - f
            Ci = -g
        b = Si/(2*pi_iv())
        D = iv.log(pi_iv()*iv.mpf([n,n])) - Ci
    _cache[n] = (b,D)
    return b,D

def width(t):
    return float(t.b - t.a)

def mid(t):
    return mp.mpf(t.a)/2 + mp.mpf(t.b)/2

if __name__ == '__main__':
    mp.mp.dps = 50
    TOL = mp.mpf('1e-40')
    print('--- cross-check against mpmath si/ci (dps=50, tol 1e-40) ---')
    allok = True
    for n in [1,2,3,5,8,9,10,20,50,200,1000,5000,20000]:
        b,D = bD_iv(n)
        bt = mp.si(2*mp.pi*n)/(2*mp.pi)
        Dt = mp.log(mp.pi*n)-mp.ci(2*mp.pi*n)
        eb = abs(mid(b)-bt); eD = abs(mid(D)-Dt)
        ok = (eb < max(TOL,mp.mpf(width(b)))) and (eD < max(TOL,mp.mpf(width(D)))) and (b.a<=b.b) and (D.a<=D.b)
        allok &= ok
        print(f'n={n:6d} route={"ser" if n<NCUT else "env"}  '
              f'w(b)={width(b):.2e} w(D)={width(D):.2e}  '
              f'|db|={mp.nstr(eb,3)} |dD|={mp.nstr(eD,3)}  {"OK" if ok else "FAIL"}')
    b,D = bD_iv(0)
    ref = 1-mp.euler-mp.log(2)
    print('n=0    w(D)=%.2e  |dD|=%s' % (width(D), mp.nstr(abs(mid(D)-ref),3)))
    print('ALL OK' if allok else 'SOME FAIL')
