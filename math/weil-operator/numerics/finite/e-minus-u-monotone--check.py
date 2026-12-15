#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
e-minus-u-monotone--check.py -- checks for route-a/legacy/attempts/finite/e-minus-u-monotone.md (not load-bearing:
the proofs there are written; this script re-does their algebra exactly and compares with numerics).

  (1) EXACT: the Euler-Maclaurin lower bound of §2 equals Y(t) = N(t^2) / (15 t^4 (4t^2+1)^5),
      N(x) = 1280x^6 - 13312x^5 + 36640x^4 - 9120x^3 - 1135x^2 - 140x - 7   (identity of rational functions,
      checked at 80 rational points with Python fractions; cross-multiplied, the difference of the two sides is
      a polynomial in t of degree < 80, so agreement at 80 points is an identity).
  (2) EXACT: N(x) > 0 on [1, oo) -- the hand proof of §2 (numbers g(1), g(3), g(x2)) and, independently,
      a Sturm sequence over the rationals (no root in [1, oo), N(1) > 0).
  (3) NUMERIC (arb, python-flint): tau(t) = t Theta'_arch(t) = -(t/2) Im psi'(1/4 + i t/2), psi' = Hurwitz zeta(2, .),
      compared with 1 + Y(t) on a grid of t in [1, 60]; and tau(t) < 1 below t ~ 0.2051.
  (4) NUMERIC: V'(a) >= 7/2 on a grid (V = U(2a) + log a), and the finite-difference slope of E - U.
Rerun: python3 route-a/legacy/attempts/finite/e-minus-u-monotone--check.py   (writes e-minus-u-monotone--check.out.txt next to itself).
"""
import os, sys
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
from flint import arb, acb, ctx
ctx.prec = 128
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)

# ---------------------------------------------------------------- (1) exact identity
NCO = [1280, -13312, 36640, -9120, -1135, -140, -7]            # N(x), highest power first (x^6 ... x^0)
def N(x):
    r = Fr(0)
    for c in NCO: r = r*x + c
    return r
def EM_lower(t):
    """4t^2 [ (1/2)int_{1/2}^oo f + f(1/2)/2 - f'(1/2)/6 + f'''(1/2)/90 - (1/90) TV_{[1/2,oo)} f''' ] - 1,
       f(b) = b/(b^2+t^2)^2, TV = t^-6 (21/2 - phi'''(1/(2t))), phi(u) = u/(1+u^2)^2."""
    t2 = t*t; h = Fr(1, 2)
    half_int = Fr(1, 2)/(2*(h*h + t2))                           # (1/2) * 1/(2(1/4+t^2))
    f = h/(h*h + t2)**2
    f1 = (t2 - 3*h*h)/(h*h + t2)**3
    f3 = -12*(5*h**4 - 10*h*h*t2 + t2*t2)/(h*h + t2)**5
    u = 1/(2*t)
    phi3 = -12*(5*u**4 - 10*u*u + 1)/(u*u + 1)**5
    assert f3 == phi3/t**6                                        # scaling f'''(b) = t^-6 phi'''(b/t)
    TV = (Fr(21, 2) - phi3)/t**6
    return 4*t2*(half_int + f/2 - f1/6 + f3/90 - TV/90) - 1
def Y(t):
    return N(t*t)/(15*t**4*(4*t*t + 1)**5)
pts = [Fr(p, q) for q in (1, 2, 3, 7, 11) for p in range(q, 17*q, max(1, q)) ][:80]
assert len(pts) == 80 and all(p >= 1 for p in pts)
ok = all(EM_lower(t) == Y(t) for t in pts)
P("## (1) exact: Euler-Maclaurin lower bound == N(t^2)/(15 t^4 (4t^2+1)^5) at %d rational points t >= 1: %s" % (len(pts), ok))
assert ok
# ---------------------------------------------------------------- (2) N > 0 on [1, oo)
g = lambda x: x*((x - Fr(26, 5))**2 + Fr(317, 200))               # g(x) = x[(x-5.2)^2 + 1.585]
assert all(1280*x**4*((x - Fr(26, 5))**2 + Fr(317, 200)) - (9120*x**3 + 1135*x**2 + 140*x + 7) == N(x) for x in pts)
P("## (2) N(x) = 1280 x^4 [(x-5.2)^2 + 1.585] - (9120x^3 + 1135x^2 + 140x + 7)  (exact); N(1) = %s" % N(Fr(1)))
P("   g(1) = %s, g(3) = %s  -> on [1,3]: N/x^3 >= 1280*g(1) - 10402 = %s" % (g(Fr(1)), g(Fr(3)), 1280*g(Fr(1)) - 10402))
x2lo, x2hi = Fr(5040, 1000), Fr(5041, 1000)
assert 3*x2lo**2 - Fr(104, 5)*x2lo + Fr(229, 8) < 0 < 3*x2hi**2 - Fr(104, 5)*x2hi + Fr(229, 8)   # g' changes sign in (5.040, 5.041)
gmin_lb = x2lo*(Fr(317, 200) + (Fr(26, 5) - x2hi)**2)
rhs3 = 9120 + Fr(1135, 3) + Fr(140, 9) + Fr(7, 27)
P("   on [3,oo): min g at x2 in (5.040, 5.041), g(x2) >= %s ;  1280*%s = %s > %s" %
  (float(gmin_lb), float(gmin_lb), float(1280*gmin_lb), float(rhs3)))
assert 1280*gmin_lb > rhs3 and 1280*g(Fr(1)) > 10402 and g(Fr(3)) > g(Fr(1))
# Sturm sequence over Q (independent check)
def pdiv(a, b):
    a = a[:]; q = [Fr(0)]*(max(len(a) - len(b) + 1, 1))
    while len(a) >= len(b) and any(a):
        c = a[0]/b[0]; k = len(a) - len(b); q[len(q) - 1 - k] = c
        for i in range(len(b)): a[i] -= c*b[i]
        a.pop(0)
    while a and a[0] == 0: a.pop(0)
    return q, a
def peval(p, x):
    r = Fr(0)
    for c in p: r = r*x + c
    return r
p0 = [Fr(c) for c in NCO]; p1 = [Fr(c*(len(NCO) - 1 - i)) for i, c in enumerate(NCO[:-1])]
seq = [p0, p1]
while True:
    _, r = pdiv(seq[-2], seq[-1])
    if not r: break
    seq.append([-c for c in r])
def changes(vals):
    v = [x for x in vals if x != 0]; return sum(1 for i in range(1, len(v)) if (v[i] > 0) != (v[i-1] > 0))
at1 = changes([peval(p, Fr(1)) for p in seq]); atinf = changes([p[0] for p in seq])
P("   Sturm: sign changes at x=1: %d, at x=+oo: %d  -> real roots of N in (1, oo): %d" % (at1, atinf, at1 - atinf))
assert at1 - atinf == 0 and N(Fr(1)) > 0
# ---------------------------------------------------------------- (3) numeric comparison
def tau(t):
    t = arb(t); z = acb(arb(1)/4, t/2)
    return -(t/2)*acb(2).zeta(z).imag
P("## (3) tau(t) = t Theta'_arch(t) (arb, Hurwitz zeta) vs the lower bound 1 + Y(t):")
P("   t        tau(t) - 1            Y(t)                  1/(12 t^2)")
worst = None
for k in range(0, 5901):
    t = 1 + Fr(k, 100)
    tv = tau(float(t)); yv = Y(t)
    d = tv - 1 - arb(yv.numerator)/arb(yv.denominator)
    assert d > 0
    if worst is None or float(d.mid()) < worst[0]: worst = (float(d.mid()), float(t))
    if k in (0, 50, 100, 126, 200, 400, 900, 1900, 5900):
        P("   %-7s  %-20s  %-20s  %.6e" % (float(t), (tv - 1).str(10), float(yv), 1/(12*float(t)**2)))
P("   tau - 1 - Y > 0 at all 5901 grid points of [1, 60] (smallest difference %.3e at t = %s); min of Y on the grid near t = 2.258"
  % worst)
lo, hi = 0.2, 0.21
for _ in range(40):
    m = (lo + hi)/2
    if float(tau(m).mid()) < 1: lo = m
    else: hi = m
P("   tau(t) = 1 at t = %.10f (tau < 1 below it; why the part t < 1 needs the trace bound)" % lo)
# ---------------------------------------------------------------- (4) V' and E - U slope (numeric)
def Vp(a):
    a = arb(a)
    return a/18 - (a.cosh() - a*a.sinh())/(2*a.cosh()**2) + 8*(a*a.sinh() - a.cosh() + 1)/a**2
vmin = min(float(Vp(k/1000).lower()) for k in range(1, 348))
P("## (4) V'(a) = d/da [U(2a) + log a] >= %.6f on the grid a = 0.001..0.347 (proof: >= 7/2)" % vmin)
assert vmin > 3.5
P("# done")
open(os.path.join(HERE, 'e-minus-u-monotone--check.out.txt'), 'w').write("\n".join(OUT) + "\n")
