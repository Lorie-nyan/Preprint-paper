# -*- coding: utf-8 -*-
"""Engine B (round 7): double-precision port of the reference implementation's GROUP-A Levy builder
   (numerics/ccm-numerics.py, build_mp) -- Fourier E_N basis e_n = L^{-1/2} exp(2 pi i n x/L) on
   [-L/2, L/2], L = 2 log lambda, matrix elements by 1-D quadrature (scipy) instead of mpmath.
   Differences from the reference: (i) no conjugation by (-1)^n (we stay in the e_n basis, which
   is real-symmetric anyway); (ii) arbitrary atom data (Beurling systems) allowed; (iii) exposes the
   derivative bijection J and the (PW) functional.  Independent of Engine A in representation
   (Fourier/Galerkin vs real-space midpoint) and in discretisation parameter (N vs M).
"""
import numpy as np
from math import log, sqrt, sinh, cosh, pi, exp
from scipy.integrate import quad
from scipy.special import digamma

def primes_upto(n):
    n = int(n)
    if n < 2: return []
    s = bytearray([1])*(n+1); s[0] = s[1] = 0
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(2, n+1) if s[i]]

def true_atoms(lam2):
    out = []
    for p in primes_upto(int(lam2)+2):
        k = p
        while k <= lam2 + 1e-12:
            out.append((log(k), log(p)/sqrt(k))); k *= p
    return sorted(out)

def _dnu(s):                      # e^{-s/4}/(1-e^{-s})  (= w(s/2))
    return np.exp(-s/4)/(-np.expm1(-s))

def _quad_osc(f, twoL, n):
    if n <= 1:
        return quad(f, 0, twoL, limit=400)[0]
    k = int(n); pts = [twoL*i/k for i in range(k+1)]; tot = 0.0
    for i in range(k):
        tot += quad(f, pts[i], pts[i+1], limit=200)[0]
    return tot

class Engine:
    def __init__(self, lam2, N=60, atoms='primes'):
        self.lam2 = lam2; lam = sqrt(lam2); L = 2*log(lam); self.L = L; self.a = L/2; self.N = N
        M = 2*N+1; self.M = M; rng = np.arange(-N, N+1); self.rng = rng
        om = 2*pi*rng/L; self.om = om
        th0 = -log(pi)/2 + float(digamma(0.25))/2          # theta'(0)
        twoL = 2*L
        T2 = quad(_dnu, twoL, np.inf)[0]
        Jt = {}; Dt = {}
        for n in range(N+1):
            Jt[n] = _quad_osc(lambda s, n=n: np.sin(pi*n*s/L)*_dnu(s), twoL, n)
            Dt[n] = _quad_osc(lambda s, n=n: (1-(L-s/2)/L*np.cos(pi*n*s/L))*_dnu(s), twoL, n)
        Jf = np.array([(Jt[n] if n >= 0 else -Jt[-n]) for n in rng])
        Df = np.array([Dt[abs(n)] for n in rng])
        rho = 2*sinh(L/4)/sqrt(L)
        den = 0.25 + om**2
        if atoms == 'primes': cs = true_atoms(lam2)
        elif atoms is None: cs = []
        else: cs = [(float(l), float(c)) for (l, c) in atoms]
        cs = [(l, c) for (l, c) in cs if l <= L + 1e-12]
        self.atoms = cs
        nn = rng[:, None]; mm = rng[None, :]; diff = mm - nn
        with np.errstate(divide='ignore', invalid='ignore'):
            A = -((-1.0)**diff)/(2*pi*diff)*(Jf[:, None]-Jf[None, :])
        A[diff == 0] = 0.0
        A[np.arange(M), np.arange(M)] = 2*th0 + T2 + Df
        Pi = ((-1.0)**(nn+mm))*rho**2*2*(0.25 - om[:, None]*om[None, :])/(den[:, None]*den[None, :])
        Pr = np.zeros((M, M))
        for (ell, c) in cs:
            diagC = 2*(L-ell)/L*np.cos(2*pi*rng*ell/L)
            with np.errstate(divide='ignore', invalid='ignore'):
                offC = ((-1.0)**diff)/(pi*diff)*(np.sin(2*pi*nn*ell/L)-np.sin(2*pi*mm*ell/L))
            C = np.where(diff == 0, diagC[:, None]*np.ones((1, M)), offC)
            Pr += -c*C
        self.Aarch = 0.5*(A+A.T); self.Aprime = 0.5*(Pr+Pr.T); self.Pi = 0.5*(Pi+Pi.T)
        self.QW0 = self.Aarch + self.Aprime
        self.QW = self.QW0 + self.Pi
        # parity: e_n -> e_{-n};  even/odd real combinations
        # even basis: (e_n + e_{-n})/sqrt2 (n>0), e_0 ;  odd: (e_n - e_{-n})/sqrt2 (n>0)
        Be = np.zeros((M, N+1)); Bo = np.zeros((M, N))
        Be[N, 0] = 1.0
        for j in range(1, N+1):
            Be[N+j, j] = Be[N-j, j] = 1/sqrt(2); Bo[N+j, j-1] = 1/sqrt(2); Bo[N-j, j-1] = -1/sqrt(2)
        self.Be, self.Bo = Be, Bo
        self._cache = {}

    def sector_eigs(self, Q, which):
        B = self.Be if which == 'even' else self.Bo
        vals, vecs = np.linalg.eigh(B.T @ Q @ B)
        return vals, B @ vecs

    def spectra(self):
        if 'spec' in self._cache: return self._cache['spec']
        e0v, e0V = self.sector_eigs(self.QW0, 'even'); o0v, o0V = self.sector_eigs(self.QW0, 'odd')
        ev, eV = self.sector_eigs(self.QW, 'even');     ov, oV = self.sector_eigs(self.QW, 'odd')
        d = dict(mu0=e0v[0], lam1p=e0v[1], alpha2=o0v[0], eps1=ev[0], eps2=ov[0],
                 psi0=e0V[:, 0], chi=o0V[:, 0], phip=eV[:, 0], phim=oV[:, 0],
                 odd0_vals=o0v, odd0_vecs=o0V)
        self._cache['spec'] = d
        return d

    # N(x)=2 sinh(x/2) and P(x)=2 cosh(x/2) coefficient vectors (real, in e_n basis up to a phase)
    def _pq(self):
        L, om, rng = self.L, self.om, self.rng
        rho = 2*sinh(L/4)/sqrt(L); den = 0.25 + om**2
        p = ((-1.0)**rng)*rho*(0.5 + 1j*om)/den      # <e_n, p>
        q = ((-1.0)**rng)*rho*(0.5 - 1j*om)/den      # <e_n, q>
        return p, q

    def bs_number(self, E):
        d = self.spectra(); mu = d['odd0_vals']; V = d['odd0_vecs']
        p, q = self._pq(); Ncoef = p - q                 # <e_n, N>, purely imaginary
        c = np.abs(V.T @ Ncoef)                          # |<chi_j, N>|
        return 0.5*float(np.sum(c**2/(mu - E)))

    def J_coef(self, c):
        """c: real odd-sector coefficient vector (c_{-n} = -c_n, c_0 = 0) of  u = (1/i) sum c_n e_n  (real, odd).
           returns real coefficient vector d of  Ju = (1/i) sum d_n e_n."""
        L, rng = self.L, self.rng
        d = np.zeros_like(c)
        nz = rng != 0
        d[nz] = c[nz]*L/(2*pi*rng[nz])
        d[~nz] = -np.sum(c[nz]*L*((-1.0)**rng[nz])/(2*pi*rng[nz]))
        return d

    def D_PW(self, c):
        """D[u] = R^-[u] - R^+[Ju] for u with real odd coefficient vector c."""
        d = self.J_coef(c)
        Ru = float(c @ self.QW @ c)/float(c @ c)
        Rv = float(d @ self.QW @ d)/float(d @ d)
        return Ru - Rv, Ru, Rv

    def PW_decomposition(self, c):
        d = self.J_coef(c)
        m0 = float(d @ d); m2 = float(c @ c); beta = m2/m0
        Ea_u = float(c @ self.Aarch @ c); Ea_v = float(d @ self.Aarch @ d)
        Ep_u = float(c @ self.Aprime @ c); Ep_v = float(d @ self.Aprime @ d)
        cov_arch = Ea_u/m2 - Ea_v/m0; cov_pr = Ep_u/m2 - Ep_v/m0
        p, q = self._pq()
        Fi2 = float(np.abs(np.sum(d*p)))                  # |F(i/2)| = |<v, p>|
        pole = (Fi2**2/m0)*(2.0 + 0.5/beta)
        return dict(cov_arch=cov_arch, cov_prime=cov_pr, pole=pole, D_identity=cov_arch+cov_pr-pole, beta=beta)

    def grid_values(self, c, x, odd=True):
        """real function values of u = (1/i) sum c_n e_n (odd) or v = sum d_n e_n (even) on grid x."""
        L, rng = self.L, self.rng
        E = np.exp(2j*pi*np.outer(x, rng)/L)/sqrt(L)
        f = E @ c
        return np.real(f/1j) if odd else np.real(f)
