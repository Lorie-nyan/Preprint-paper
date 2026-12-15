# -*- coding: utf-8 -*-
"""route-a/legacy/attempts/finite/block-lower-bound--engine-c.py -- closed-form Fourier matrix entries of QW_lambda (round 8, Engine C; scratch name fx.py).

Basis e_n = L^{-1/2} exp(i w_n x), w_n = 2 pi n / L, on I = [-a, a], L = 2a = 2 log lambda.
Levy density w(t) = e^{|t|/2}/(2|sinh t|) = sum_k exp(-b_k |t|), b_k = 2k + 1/2.

Exact entries (see round-8 note, Theorem 2):
  J_n   = 2 int_0^L w(t) sin(w_n t) dt = Im psi(1/4 + i w_n/2) - 2 sum_k e^{-b_k L} w_n/(b_k^2 + w_n^2)
  Q^arch_nn = Theta_arch(w_n) + (1/(2L)) Re psi'(1/4 + i w_n/2) - (2/L) sum_k e^{-b_k L}(b_k^2 - w_n^2)/(b_k^2 + w_n^2)^2
  Q^arch_nm = (-1)^{m-n} (J_m - J_n)/(2 pi (m-n))                       (n != m)
  Q^prime_nn = -sum_l c_l 2 (L-l)/L cos(w_n l)
  Q^prime_nm = sum_l c_l (-1)^{m-n} (sin(w_m l) - sin(w_n l))/(pi (m-n))
  Pi_nm      = (-1)^{n+m} rho^2 2 (1/4 - w_n w_m)/((1/4+w_n^2)(1/4+w_m^2)),  rho = 2 sinh(L/4)/sqrt(L)
with Theta_arch(w) = Re psi(1/4 + i w/2) - log pi.
Everything here is float64 (scipy digamma for complex argument; polygamma(1) via mpmath for the
diagonal); the rigorous (ball-arithmetic) version is in fx_arb.py.
"""
import numpy as np
from math import log, sqrt, sinh, pi
from scipy.special import digamma
import mpmath as mp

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

C0 = float(-mp.digamma(mp.mpf(1)/4) + mp.log(mp.pi))   # 5.3721834192256656

def _ksums(L, om, K=None):
    """returns (SJ, SD) with SJ = sum_k e^{-b_k L} om/(b_k^2+om^2), SD = sum_k e^{-b_k L}(b_k^2-om^2)/(b_k^2+om^2)^2
       (vectorised over om); K terms, geometric tail negligible in double for K >= 40/L."""
    if K is None: K = int(45/L) + 10
    k = np.arange(K); b = 2*k + 0.5
    E = np.exp(-b*L)
    om = np.atleast_1d(np.asarray(om, dtype=float))
    den = b[None, :]**2 + om[:, None]**2
    SJ = (E[None, :]*om[:, None]/den).sum(1)
    SD = (E[None, :]*(b[None, :]**2 - om[:, None]**2)/den**2).sum(1)
    return SJ, SD

def trigamma_re(om):
    """Re psi'(1/4 + i om/2) via mpmath (vectorised, float64 output)."""
    om = np.atleast_1d(np.asarray(om, dtype=float))
    return np.array([float(mp.re(mp.polygamma(1, mp.mpc(0.25, o/2)))) for o in om])

class Engine:
    """Engine C: closed-form entries, same basis/conventions as Engine B (so matrices are comparable)."""
    def __init__(self, lam2, N=60, atoms='primes'):
        self.lam2 = lam2; lam = sqrt(lam2); L = 2*log(lam); self.L = L; self.a = L/2; self.N = N
        rng = np.arange(-N, N+1); self.rng = rng; M = 2*N+1; self.M = M
        om = 2*pi*rng/L; self.om = om
        if atoms == 'primes': cs = true_atoms(lam2)
        elif atoms is None: cs = []
        else: cs = [(float(l), float(c)) for (l, c) in atoms]
        self.atoms = [(l, c) for (l, c) in cs if l <= L + 1e-12]
        self.Jf = self.J(rng)
        self.Aarch = self.arch_matrix(rng)
        self.Aprime = self.prime_matrix(rng)
        self.Pi = self.pole_matrix(rng)
        self.QW0 = self.Aarch + self.Aprime
        self.QW = self.QW0 + self.Pi
        Be = np.zeros((M, N+1)); Bo = np.zeros((M, N))
        Be[N, 0] = 1.0
        for j in range(1, N+1):
            Be[N+j, j] = Be[N-j, j] = 1/sqrt(2); Bo[N+j, j-1] = 1/sqrt(2); Bo[N-j, j-1] = -1/sqrt(2)
        self.Be, self.Bo = Be, Bo
        self._cache = {}

    # ---- scalar closed forms -------------------------------------------------
    def J(self, n):
        n = np.atleast_1d(np.asarray(n, dtype=float)); om = 2*pi*n/self.L
        z = 0.25 + 0.5j*om
        SJ, _ = _ksums(self.L, om)
        return np.imag(digamma(z)) - 2*SJ

    def Jprime_total(self, n):
        """calligraphic J_n = J_n + 2 sum_l c_l sin(w_n l) = 2 int_0^L sin(w_n t) mu_lambda(dt)."""
        n = np.atleast_1d(np.asarray(n, dtype=float)); om = 2*pi*n/self.L
        s = np.zeros_like(om)
        for (l, c) in self.atoms: s += 2*c*np.sin(om*l)
        return self.J(n) + s

    def theta_arch(self, om):
        om = np.atleast_1d(np.asarray(om, dtype=float))
        return np.real(digamma(0.25 + 0.5j*om)) - log(pi)

    def diag_arch(self, n):
        n = np.atleast_1d(np.asarray(n, dtype=float)); om = 2*pi*n/self.L; L = self.L
        _, SD = _ksums(L, om)
        return self.theta_arch(om) + trigamma_re(om)/(2*L) - (2/L)*SD

    def diag_prime(self, n):
        n = np.atleast_1d(np.asarray(n, dtype=float)); om = 2*pi*n/self.L; L = self.L
        d = np.zeros_like(om)
        for (l, c) in self.atoms: d += -2*c*(L-l)/L*np.cos(om*l)
        return d

    # ---- matrices ------------------------------------------------------------
    def arch_matrix(self, rng):
        rng = np.asarray(rng); Jf = self.J(rng); nn = rng[:, None]; mm = rng[None, :]; diff = mm - nn
        with np.errstate(divide='ignore', invalid='ignore'):
            A = ((-1.0)**diff)*(Jf[None, :] - Jf[:, None])/(2*pi*diff)
        A[diff == 0] = 0.0
        A[np.arange(len(rng)), np.arange(len(rng))] = self.diag_arch(rng)
        return A

    def prime_matrix(self, rng):
        rng = np.asarray(rng); nn = rng[:, None]; mm = rng[None, :]; diff = mm - nn; L = self.L
        om = 2*pi*rng/L
        P = np.zeros((len(rng), len(rng)))
        for (l, c) in self.atoms:
            with np.errstate(divide='ignore', invalid='ignore'):
                off = c*((-1.0)**diff)*(np.sin(om[None, :]*l) - np.sin(om[:, None]*l))/(pi*diff)
            off[diff == 0] = 0.0
            P += off
        P[np.arange(len(rng)), np.arange(len(rng))] = self.diag_prime(rng)
        return P

    def pole_matrix(self, rng):
        rng = np.asarray(rng); L = self.L; om = 2*pi*rng/L
        rho = 2*sinh(L/4)/sqrt(L); den = 0.25 + om**2
        nn = rng[:, None]; mm = rng[None, :]
        return ((-1.0)**(nn+mm))*rho**2*2*(0.25 - om[:, None]*om[None, :])/(den[:, None]*den[None, :])

    def sector_eigs(self, Q, which):
        B = self.Be if which == 'even' else self.Bo
        vals, vecs = np.linalg.eigh(B.T @ Q @ B)
        return vals, B @ vecs

    def spectra(self):
        if 'spec' in self._cache: return self._cache['spec']
        e0v, e0V = self.sector_eigs(self.QW0, 'even'); o0v, o0V = self.sector_eigs(self.QW0, 'odd')
        ev, eV = self.sector_eigs(self.QW, 'even');     ov, oV = self.sector_eigs(self.QW, 'odd')
        d = dict(mu0=e0v[0], lam1p=e0v[1], alpha2=o0v[0], alpha3=o0v[1], eps1=ev[0], lam2p=ev[1], eps2=ov[0], lam2m=ov[1],
                 psi0=e0V[:, 0], chi=o0V[:, 0], phip=eV[:, 0], phim=oV[:, 0], odd0_vals=o0v, odd0_vecs=o0V,
                 even_vals=ev, odd_vals=ov)
        self._cache['spec'] = d
        return d

    # ---- odd / even sector matrices in the real bases f_n = (e_n - e_{-n})/(i sqrt2), g_n = (e_n+e_{-n})/sqrt2, g_0=e_0
    def odd_block(self, Q):   return self.Bo.T @ Q @ self.Bo
    def even_block(self, Q):  return self.Be.T @ Q @ self.Be
