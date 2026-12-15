# -*- coding: utf-8 -*-
"""Engine A (round 7; file route-a/legacy/attempts/finite/recheck--engine-a.py): real-space midpoint Dirichlet engine for the semilocal Weil form,
   QW_lambda = A_lambda - C_lambda + (1/2)|P><P| - (1/2)|N><N|   on L^2([-a,a],dx),  a = log lambda.
   Same representation as route-a/legacy/attempts/finite/S3_fixed.py (closed-form W, i.e. the Wtail
   bug fixed), re-implemented from Theorem 1 of the phase 1-2 file; supports arbitrary atom data
   (Beurling systems) and the atom-free (pure archimedean) control object.
   Grid: M midpoints, spacing h; quadratic form  v^T Q v * h  with v the grid values.
"""
import numpy as np
from math import log, sqrt, sinh, cosh, pi
from scipy.special import digamma

C0 = -float(digamma(0.25)) + log(pi)          # 5.3721834192256656...

def Wclosed(s):
    """W(s) = int_s^inf e^{t/2}/(2 sinh t) dt = artanh(e^{-s/2}) + arctan(e^{-s/2}),  s>0."""
    s = np.asarray(s, float); q = np.exp(-s/2)
    return np.arctanh(np.clip(q, 0.0, 1-1e-16)) + np.arctan(q)

def w(t):
    t = np.abs(np.asarray(t, float)); out = np.zeros_like(t); m = t > 1e-12
    out[m] = np.exp(t[m]/2)/(2*np.sinh(t[m])); out[~m] = np.inf
    return out

def primes_upto(n):
    n = int(n)
    if n < 2: return []
    s = bytearray([1])*(n+1); s[0] = s[1] = 0
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(2, n+1) if s[i]]

def true_atoms(lam2):
    """list of (ell, c) = (log n, Lambda(n)/sqrt n) for prime powers 1<n<=lam2."""
    out = []
    for p in primes_upto(int(lam2)+2):
        k = p
        while k <= lam2 + 1e-12:
            out.append((log(k), log(p)/sqrt(k))); k *= p
    return sorted(out)

class Engine:
    def __init__(self, lam2, M=1200, atoms='primes'):
        """atoms: 'primes' | None (archimedean only) | list of (ell, c) with 0<ell<=2a, c>0."""
        self.lam2 = lam2; lam = sqrt(lam2); a = log(lam); self.a = a; self.M = M
        x = (np.arange(M)+0.5)/M*(2*a) - a; h = 2*a/M
        self.x, self.h = x, h
        if atoms == 'primes': cs = true_atoms(lam2)
        elif atoms is None: cs = []
        else: cs = [(float(l), float(c)) for (l, c) in atoms]
        cs = [(l, c) for (l, c) in cs if l <= 2*a + 1e-12]
        self.atoms = cs
        self.Clam = C0 + 2*sum(c for _, c in cs)
        D = x[:, None] - x[None, :]; J = w(D.ravel()).reshape(M, M); np.fill_diagonal(J, 0.0)
        A = -J*h*h
        kw = Wclosed(a-x) + Wclosed(a+x)
        diag = J.sum(axis=1)*h*h + kw*h
        idx = np.arange(M)
        Aprime = np.zeros((M, M))
        for (ell, c) in cs:
            sh = ell/h; i0 = int(np.floor(sh)); fr = sh - i0; S = np.zeros((M, M))
            for off, wt in ((i0, 1-fr), (i0+1, fr)):
                j = idx + off; ok = (j >= 0) & (j < M); S[idx[ok], j[ok]] += wt
            Aprime += -c*(S+S.T)*h
        diagp = 2*sum(c for _, c in cs)*h
        Aarch = (A + np.diag(diag)); Aarch = (Aarch+Aarch.T)/2/h        # archimedean killed Levy form
        Aprime = (Aprime + np.diag(diagp*np.ones(M))); Aprime = (Aprime+Aprime.T)/2/h  # prime (atom) form, >= 0
        self.Aarch, self.Aprime = Aarch, Aprime
        self.QW0 = Aarch + Aprime - self.Clam*np.eye(M)
        self.P = 2*np.cosh(x/2); self.N = 2*np.sinh(x/2)
        self.QW = self.QW0 + 0.5*h*np.outer(self.P, self.P) - 0.5*h*np.outer(self.N, self.N)
        k = M//2; Be = np.zeros((M, k)); Bo = np.zeros((M, k))
        for j in range(k):
            Be[j, j] = Be[M-1-j, j] = 1/sqrt(2); Bo[j, j] = 1/sqrt(2); Bo[M-1-j, j] = -1/sqrt(2)
        self.Be, self.Bo = Be, Bo
        self._cache = {}

    # ---- quadratic forms (v = grid values; L2 norm^2 = h*sum v^2) ----
    def q(self, Q, v):   return self.h*float(v @ Q @ v)
    def nrm2(self, v):   return self.h*float(v @ v)
    def ray(self, Q, v): return self.q(Q, v)/self.nrm2(v)
    def ip(self, u, v):  return self.h*float(u @ v)

    def sector_eigs(self, Q, which):
        B = self.Be if which == 'even' else self.Bo
        vals, vecs = np.linalg.eigh(B.T @ Q @ B)
        vecs = B @ vecs
        return vals, vecs                                   # vecs columns: grid values, h*sum=1 after scaling below

    def spectra(self):
        """returns dict with mu0, alpha2, lam1p (2nd even of QW0), eps1, eps2, ground states (unit L2)."""
        if 'spec' in self._cache: return self._cache['spec']
        e0v, e0V = self.sector_eigs(self.QW0, 'even'); o0v, o0V = self.sector_eigs(self.QW0, 'odd')
        ev, eV = self.sector_eigs(self.QW, 'even');     ov, oV = self.sector_eigs(self.QW, 'odd')
        s = 1/sqrt(self.h)
        d = dict(mu0=e0v[0], lam1p=e0v[1], alpha2=o0v[0], alpha3=o0v[1],
                 eps1=ev[0], eps1b=ev[1], eps2=ov[0],
                 psi0=e0V[:, 0]*s, psi1=e0V[:, 1]*s, chi=o0V[:, 0]*s,
                 phip=eV[:, 0]*s, phim=oV[:, 0]*s,
                 odd0_vals=o0v, odd0_vecs=o0V*s, even0_vals=e0v)
        self._cache['spec'] = d
        return d

    def bs_number(self, E):
        """g(E) = (1/2) <N,(QW0^- - E)^{-1} N>  (odd sector), for E < alpha2."""
        d = self.spectra(); mu = d['odd0_vals']; V = d['odd0_vecs']
        c = self.h*(V.T @ self.N)                       # <N, chi_j>
        return 0.5*float(np.sum(c**2/(mu - E)))

    def moments(self, jmax):
        d = self.spectra(); mu = d['odd0_vals']; V = d['odd0_vecs']
        c = self.h*(V.T @ self.N)
        return [float(np.sum(c**2*mu**j)) for j in range(jmax+1)]

    # ---- the derivative bijection and the (PW) inequality ----
    def J(self, u):
        """(Ju)(x) = int_{-a}^{x} u  on the midpoint grid (trapezoid-in-cells: cumulative sum)."""
        return np.cumsum(u)*self.h - 0.5*self.h*u     # value at cell midpoints

    def D_PW(self, u):
        """D[u] = R^-[u] - R^+[Ju];  (PW) at u  <=>  D[u] > 0."""
        v = self.J(u)
        return self.ray(self.QW, u) - self.ray(self.QW, v), self.ray(self.QW, u), self.ray(self.QW, v)

    def PW_decomposition(self, u):
        """Theorem 20 pieces for v = Ju (even):  Cov_arch/beta, Cov_prime/beta, pole cost, and D[u]."""
        v = self.J(u); h = self.h
        m0 = self.nrm2(v)                       # = ||F||^2/(2pi)
        m2 = self.nrm2(u)                       # = int t^2|F|^2/(2pi)   (u = v')
        beta = m2/m0
        Earch_v = self.q(self.Aarch, v); Earch_u = self.q(self.Aarch, u)
        Epr_v = self.q(self.Aprime, v);  Epr_u = self.q(self.Aprime, u)
        # Cov_nu(Psi, t^2)/beta = E[Psi t^2]/E[t^2] - E[Psi] = E_u/m2 - E_v/m0   (Psi part of the form)
        cov_arch = Earch_u/m2 - Earch_v/m0
        cov_pr = Epr_u/m2 - Epr_v/m0
        Fi2 = self.ip(v, np.exp(self.x/2))      # F(i/2) = int v e^{x/2}
        pole = (Fi2**2/m0)*(2.0 + 0.5/beta)     # (pi|F|^2/||F||^2_L2)(4+1/beta) with ||F||^2=2pi m0 -> = Fi2^2/(2 m0)*(4+1/beta)
        D = cov_arch + cov_pr - pole
        return dict(cov_arch=cov_arch, cov_prime=cov_pr, pole=pole, D_identity=D, beta=beta, Fi2=Fi2)

def sign_changes(v, tol=1e-10):
    s = np.sign(v[np.abs(v) > tol*np.max(np.abs(v))])
    return int(np.sum(np.diff(s) != 0))
