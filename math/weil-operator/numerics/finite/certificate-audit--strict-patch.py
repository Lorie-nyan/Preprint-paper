# -*- coding: utf-8 -*-
"""Certificate audit (certificate-audit.md §2): strict (directed-rounding) replacement for RigEngine.count_negative_upper.

The corpus engines (block-lower-bound--engine-c-arb.py, refined-tails--engine-c-arb.py and, by inheritance,
refined-tails--engine-c-arb2.py) decide inertia counts and report Gershgorin component ends as float(arb.lower())
/ float(arb.upper()); python-flint 0.9.0 converts arb -> float by round-to-nearest (UNVER-ARB-ROUNDING).
This module provides
  * to_float_up / to_float_down : smallest double >= x.upper() / largest double <= x.lower()
    (same definitions as route-a/legacy/attempts/zeros/explicit-formula--review.py);
  * count_negative_strict(G)    : the same congruence + Gershgorin algorithm, but every comparison (V invertibility,
    component chaining, sign test) is an exact arb comparison of zero-radius endpoints, and the reported component
    ends are rounded outward;
  * install(module)             : replaces module.RigEngine.count_negative_upper by the strict version (affects
    certify / certify_rank1 / certify2 / eig_intervals / finite_N_certificate / ritz_from_components, which all go
    through it).
Nothing in the corpus is modified: the patch is applied at run time to the loaded engine modules."""
import math, functools
import numpy as np
from flint import arb, arb_mat


def to_float_up(x):
    """smallest double >= the upper end of the arb x."""
    u = x.upper(); f = float(u)
    while not bool(arb(f) >= u):
        f = math.nextafter(f, math.inf)
    return f


def to_float_down(x):
    """largest double <= the lower end of the arb x."""
    l = x.lower(); f = float(l)
    while not bool(arb(f) <= l):
        f = math.nextafter(f, -math.inf)
    return f


def _cmp(a, b):
    # a, b exact (zero-radius) arbs: the comparisons are decisive
    if bool(a < b): return -1
    if bool(a > b): return 1
    return 0


STATS = dict(calls=0)


def make_strict(RigEngine):
    to_numpy_mid = RigEngine.to_numpy_mid

    def count_negative_strict(G):
        STATS['calls'] += 1
        n = G.nrows()
        Gm = to_numpy_mid(G); Gm = 0.5*(Gm + Gm.T)
        w, V = np.linalg.eigh(Gm)
        Va = arb_mat([[arb(V[i, j]) for j in range(n)] for i in range(n)])   # exact floats -> exact arbs
        VtV = Va.transpose()*Va
        for i in range(n):   # ||V^T V - I||_inf < 1  <=>  every row sum certainly < 1
            s = sum((abs(VtV[i, j] - (1 if i == j else 0)) for j in range(n)), arb(0))
            if not bool(s < 1): raise RuntimeError("V not certified invertible (strict)")
        F = Va.transpose()*G*Va
        los = []; his = []
        for i in range(n):
            r = sum((abs(F[i, j]) for j in range(n) if j != i), arb(0))
            los.append((F[i, i] - r).lower()); his.append((F[i, i] + r).upper())   # exact, zero radius
        order = sorted(range(n), key=functools.cmp_to_key(lambda i, j: _cmp(los[i], los[j])))
        comps = []; cur = None
        for i in order:
            if cur is None or bool(los[i] > cur[1]):
                if cur is not None: comps.append(cur)
                cur = [los[i], his[i], 1]
            else:
                if bool(his[i] > cur[1]): cur[1] = his[i]
                cur[2] += 1
        comps.append(cur)
        nneg = sum(c[2] for c in comps if not bool(c[0] >= 0))
        ncert = sum(c[2] for c in comps if bool(c[1] < 0))
        comps_f = [(to_float_down(arb(c[0])), to_float_up(arb(c[1])), c[2]) for c in comps]
        return nneg, ncert, comps_f
    return count_negative_strict


def install(module):
    RE = module.RigEngine
    RE.count_negative_upper = staticmethod(make_strict(RE))
    module._STRICT_PATCH = True
    return module
