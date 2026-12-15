# route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py (scratch name fx_arb.py) -- the round-8 arb engine route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py with the chunk-boundary double counting FIXED (round 9, Lemma X / Sec 3.7). Otherwise identical.
# -*- coding: utf-8 -*-
"""fx_arb.py -- RIGOROUS (ball-arithmetic, python-flint/arb) engine for the round-8 certificates.

Everything computed here is an enclosure.  Notation as in the round-8 note:
  L = log lambda^2 = 2a,  w_n = 2 pi n/L,  b_k = 2k+1/2,  e_k = exp(-b_k L),
  atoms (l_j, c_j) with l_j = log n <= L, c_j = Lambda(n)/sqrt(n)   (prime powers n <= lambda^2),
  J_n  = Im psi(1/4 + i w_n/2) - 2 sum_k e_k w_n/(b_k^2+w_n^2),        JJ_n = J_n + 2 sum_j c_j sin(w_n l_j),
  D_n  = Theta_arch(w_n) + (1/(2L)) Re psi'(1/4+i w_n/2) - (2/L) sum_k e_k (b_k^2-w_n^2)/(b_k^2+w_n^2)^2
         - 2 sum_j c_j (L-l_j)/L cos(w_n l_j)                          (diagonal of QW_0 in the e_n basis),
  Theta_arch(w) = Re psi(1/4 + i w/2) - log pi,   d_n = Theta_arch(w_n) - 2 sum_j c_j cos(w_n l_j).
Sector bases: f_n = sqrt(2/L) sin(w_n x) (n>=1, odd);  g_0 = L^{-1/2}, g_n = sqrt(2/L) cos(w_n x) (n>=1, even).
  Q^odd_nm  = (-1)^{n+m} (n JJ_m - m JJ_n)/(pi (m^2-n^2)),   Q^odd_nn  = D_n - JJ_n/(2 pi n)
  Q^even_nm = (-1)^{n+m} (m JJ_m - n JJ_n)/(pi (m^2-n^2)) * (1/sqrt2 if min(n,m)=0),  Q^even_nn = D_n + JJ_n/(2 pi n), Q^even_00 = D_0
  <f_n, N> = -4 sqrt(2/L) (-1)^n w_n sinh(a/2)/(1/4+w_n^2);  <g_n, P> = 2 sqrt(2/L) (-1)^n sinh(a/2)/(1/4+w_n^2), <g_0,P> = 8 sinh(a/2)/sqrt L.
Theorem (sector structure): Q^odd = diag(d_n) - T + W^pr, Q^even = diag(d_n) + T^+ + W^pr with T, T^+ >= 0,
  ||T|| <= t (certified separately, t = 1.575), ||W^pr|| <= 2 sum_j c_j.
"""
from flint import arb, acb, arb_mat, ctx
import numpy as np
from math import log as _log, sqrt as _sqrt

def set_prec(bits=80):
    ctx.prec = bits

def primes_upto(n):
    n = int(n)
    if n < 2: return []
    s = bytearray([1])*(n+1); s[0] = s[1] = 0
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(2, n+1) if s[i]]

def atoms_exact(lam2):
    """[(n, p)] prime powers n = p^k <= lam2 (lam2 a float; membership decided in floating point with a
       guard: n is included iff n <= lam2 -- exact for the grid values used, which are never prime powers
       except lam2 = 2.0 (n = 2 included, l = L: contributes 0) and lam2 = 3.0)."""
    out = []
    for p in primes_upto(int(lam2)+2):
        k = p
        while k < lam2 - 1e-9:      # strict: an atom at l = L contributes exactly zero (S_L = 0) and is dropped
            out.append((k, p)); k *= p
    return out

class RigEngine:
    def __init__(self, lam2, N, M, prec=80, K=None, lam2_exact=None, atoms_lc=None, prime_mode='cos'):
        """lam2: float; lam2_exact: optional arb enclosure of lambda^2 (default: exact binary value of the float)."""
        set_prec(prec)
        self.lam2 = lam2
        self.L = arb(lam2).log() if lam2_exact is None else lam2_exact.log()
        L = self.L; self.a = L/2; self.N = N; self.M = M
        self.pi = arb.pi(); self.logpi = self.pi.log()
        if atoms_lc is None:
            self.atoms = [(arb(n).log(), arb(p).log()/arb(n).sqrt()) for (n, p) in atoms_exact(lam2)]
        else:                      # Beurling data: list of (l, c) with l < L, c >= 0 (arb or float)
            self.atoms = [(arb(l), arb(c)) for (l, c) in atoms_lc]
        self.sumc = sum((c for (l, c) in self.atoms), arb(0))
        # prime_mode: 'cos'  -> complement diagonal d_m = Theta_arch(w_m) - 2 sum c cos(w_m l), shift 2 sum c (wrap-around norm)
        #             'norm' -> complement diagonal Theta_arch(w_m), shift sum_j c_j * nrm_j, nrm_j = 1 if 2 l_j > L (S_l^2 = 0) else 2
        self.prime_mode = prime_mode
        self.prime_shift = sum((c*(1 if bool((2*l - L).lower() > 0) else 2) for (l, c) in self.atoms), arb(0))
        # k-series: number of terms K with rigorous geometric tail
        if K is None: K = int(_log(1e30)/(2*float(L))) + 5
        self.K = K
        self.b = [arb(2*k)+arb(1)/2 for k in range(K)]
        self.e = [(-bk*L).exp() for bk in self.b]
        # tail of sum_{k>=K} e_k * phi(b_k) with |phi| <= 1/b_k^p: <= e_K/(1-e^{-2L}) * 1/b_K^p   (e_k decreasing geometrically)
        self.etail = self.e[K-1]*(-2*L).exp()/(1-(-2*L).exp())     # >= sum_{k>=K} e_k
        # precompute per-index data for n = 0..M+1
        self._om = {}; self._JJ = {}; self._theta = {}
        self.Ncoef_cache = {}; self.Pcoef_cache = {}

    # ---------- scalar closed forms (rigorous) ----------
    def om(self, n):
        if n not in self._om: self._om[n] = 2*self.pi*n/self.L
        return self._om[n]

    def theta_arch(self, n):
        """Theta_arch(w_n) = Re psi(1/4 + i w_n/2) - log pi."""
        if n not in self._theta:
            z = acb(arb(1)/4, self.om(n)/2)
            self._theta[n] = z.digamma().real - self.logpi
        return self._theta[n]

    def J(self, n):
        """J_n = Im psi(1/4+i w_n/2) - 2 sum_k e_k w_n/(b_k^2+w_n^2), with rigorous tail (w/(b^2+w^2) <= 1/(2b))."""
        if n == 0: return arb(0)
        om = self.om(n); z = acb(arb(1)/4, om/2)
        s = arb(0)
        for k in range(self.K):
            s += self.e[k]*om/(self.b[k]**2 + om**2)
        tail = self.etail/(2*self.b[self.K-1])          # |sum_{k>=K} e_k w/(b_k^2+w^2)| <= etail/(2 b_K)
        s = s + arb(0, 1)*tail                          # add ball [-tail, tail]
        return z.digamma().imag - 2*s

    def JJ(self, n):
        if n not in self._JJ:
            s = self.J(n)
            for (l, c) in self.atoms:
                s += 2*c*(self.om(n)*l).sin()
            self._JJ[n] = s
        return self._JJ[n]

    def D(self, n):
        """diagonal entry of QW_0 in the basis e_n (n>=0)."""
        om = self.om(n); L = self.L; z = acb(arb(1)/4, om/2)
        trig = acb(2).zeta(z).real                       # Re psi'(1/4 + i w/2)
        s = arb(0)
        for k in range(self.K):
            bk2 = self.b[k]**2
            s += self.e[k]*(bk2 - om**2)/(bk2 + om**2)**2
        s = s + arb(0, 1)*self.etail/self.b[self.K-1]**2  # |(b^2-w^2)/(b^2+w^2)^2| <= 1/(b^2+w^2) <= 1/b^2
        val = self.theta_arch(n) + trig/(2*L) - (2/L)*s
        for (l, c) in self.atoms:
            val += -2*c*(L-l)/L*(om*l).cos()
        return val

    def d(self, n):
        """complement diagonal: mode 'cos': Theta_arch(w_n) - 2 sum c_j cos(w_n l_j);  mode 'norm': Theta_arch(w_n)."""
        val = self.theta_arch(n)
        if self.prime_mode == 'cos':
            for (l, c) in self.atoms:
                val += -2*c*(self.om(n)*l).cos()
        return val

    def prime_kappa(self):
        return 2*self.sumc if self.prime_mode == 'cos' else self.prime_shift

    def Qsec(self, parity, n, m):
        """sector matrix entry, n, m >= 1 (odd) or >= 0 (even)."""
        if n == m:
            if n == 0: return self.D(0)
            return self.D(n) + (-1 if parity == 'odd' else 1)*self.JJ(n)/(2*self.pi*n)
        sgn = -1 if (n+m) % 2 else 1
        if parity == 'odd':
            val = sgn*(n*self.JJ(m) - m*self.JJ(n))/(self.pi*(arb(m)**2 - arb(n)**2))
        else:
            val = sgn*(m*self.JJ(m) - n*self.JJ(n))/(self.pi*(arb(m)**2 - arb(n)**2))
            if min(n, m) == 0: val = val/arb(2).sqrt()
        return val

    def vcoef(self, parity, n):
        """<f_n, N> (odd) or <g_n, P> (even)."""
        sh = (self.a/2).sinh(); L = self.L; om = self.om(n); sgn = -1 if n % 2 else 1
        if parity == 'odd':
            return -4*(2/L).sqrt()*sgn*om*sh/(arb(1)/4 + om**2)
        if n == 0: return 8*sh/L.sqrt()
        return 2*(2/L).sqrt()*sgn*sh/(arb(1)/4 + om**2)

    def vnorm2(self, parity):
        a = self.a
        return 4*(a.sinh() - a) if parity == 'odd' else 4*(a.sinh() + a)

    # ---------- blocks ----------
    def A_block(self, parity, target='QW0', theta=None):
        idx = list(range(1, self.N+1)) if parity == 'odd' else list(range(0, self.N+1))
        n = len(idx)
        A = arb_mat(n, n)
        for i, p in enumerate(idx):
            for j, q in enumerate(idx):
                if j < i: A[i, j] = A[j, i]
                else: A[i, j] = self.Qsec(parity, p, q)
        if target == 'M':
            v = [self.vcoef(parity, p) for p in idx]
            sig = (-(1+theta)/2) if parity == 'odd' else ((1-theta)/2)
            for i in range(n):
                for j in range(n):
                    A[i, j] = A[i, j] + sig*v[i]*v[j]
        return A, idx

    def kappa(self, parity, t_norm, target='QW0', theta=None):
        """complement shift: kappa_odd = t + 2 sum c, kappa_even = 2 sum c, plus the rank-one dump if target='M'."""
        kap = (arb(t_norm) + self.prime_kappa()) if parity == 'odd' else self.prime_kappa()
        if target == 'M':
            idx = range(1, self.N+1) if parity == 'odd' else range(0, self.N+1)
            v1n2 = sum((self.vcoef(parity, p)**2 for p in idx), arb(0))
            v2n2 = self.vnorm2(parity) - v1n2                     # ||v_2||^2 exactly
            kap = kap + ((1+1/arb(theta))/2 if parity == 'odd' else (1/arb(theta)-1)/2)*v2n2
        return kap

    def coupling(self, parity):
        """B[n, m] for n in sector index set, m = N+1..M  (arb_mat N_s x (M-N))."""
        idx = list(range(1, self.N+1)) if parity == 'odd' else list(range(0, self.N+1))
        ms = list(range(self.N+1, self.M+1))
        B = arb_mat(len(idx), len(ms))
        pi = self.pi; s2 = arb(2).sqrt()
        JJm = [self.JJ(m) for m in ms]; JJn = [self.JJ(p) for p in idx]
        for j, m in enumerate(ms):
            m2 = arb(m)**2
            for i, p in enumerate(idx):
                sgn = -1 if (p+m) % 2 else 1
                if parity == 'odd':
                    val = sgn*(p*JJm[j] - m*JJn[i])/(pi*(m2 - arb(p)**2))
                else:
                    val = sgn*(m*JJm[j] - p*JJn[i])/(pi*(m2 - arb(p)**2))
                    if p == 0: val = val/s2
                B[i, j] = val
        return B, idx, ms

    # ---------- the certified Schur matrix ----------
    def schur_matrix(self, parity, target, mu, t_norm=1.575, theta=1e-3, JJmax_extra=None):
        """Returns (Gbar, info): Gbar = A_eff - mu - S_M - sigma_bar u u^T - r_bar I, an arb_mat such that
           (number of eigenvalues of the target operator below mu) <= (number of negative eigenvalues of Gbar),
           provided info['valid'] is True (complement diagonal exceeds mu).  mu: arb or float."""
        mu = arb(mu)
        A, idx = self.A_block(parity, target, theta)
        kap = self.kappa(parity, t_norm, target, theta)
        Nn = len(idx)
        dlo_far = self.theta_arch(self.M+1) - (2*self.sumc if self.prime_mode == 'cos' else 0) - kap - mu
        # chunked accumulation of S_M = sum_{N<m<=M} b_m b_m^T/(d_m - kappa - mu); dmin tracks inf of the complement diagonal
        S = arb_mat(Nn, Nn); dmin = dlo_far
        CH = getattr(self, 'chunk', 4000); pi = self.pi; s2 = arb(2).sqrt(); JJn = [self.JJ(p) for p in idx]
        for m0 in range(self.N+1, self.M+1, CH):
            ms = list(range(m0, min(m0+CH, self.M+1))); Mm = len(ms)   # fixed 2026-09-18 (round 9): no double counting at chunk boundaries
            B = arb_mat(Nn, Mm); Bw = arb_mat(Nn, Mm)
            for j, m in enumerate(ms):
                JJm = self.JJ(m); m2 = arb(m)**2; dj = self.d(m) - kap - mu; wj = 1/dj
                if float(dj.lower()) < float(dmin.lower()): dmin = dj
                for i, p in enumerate(idx):
                    sgn = -1 if (p+m) % 2 else 1
                    if parity == 'odd':
                        val = sgn*(p*JJm - m*JJn[i])/(pi*(m2 - arb(p)**2))
                    else:
                        val = sgn*(m*JJm - p*JJn[i])/(pi*(m2 - arb(p)**2))
                        if p == 0: val = val/s2
                    B[i, j] = val; Bw[i, j] = val*wj
            S = S + Bw*B.transpose()
            self._JJ = {k: v for k, v in self._JJ.items() if k <= self.N or k > self.M}
            self._theta = {k: v for k, v in self._theta.items() if k <= self.N or k > self.M}
            self._om = {k: v for k, v in self._om.items() if k <= self.N or k > self.M}
        valid = bool(dmin.lower() > 0)
        # far tail m > M:  b_m = (-1)^m [ -u/(pi m) + r_m ],  u_n = (-1)^n JJ_n (odd) / (-1)^n JJ_m ~ leading with JJ_m (even)
        # rigorous bounds: |JJ_m| <= JJfar for m > M ; |JJ_n| exact for n <= N
        JJfar = self.JJ_far_bound()
        pi = self.pi
        if parity == 'odd':
            u = [(-1 if p % 2 else 1)*self.JJ(p) for p in idx]
            # |rho_{nm}| <= n (m JJfar + n |JJ_n|)/(pi m (m^2-n^2)) <= n (m+n) JJ*/(pi m (m^2-n^2)) = n JJ*/(pi m (m-n))
            JJstar = max([JJfar] + [abs(self.JJ(p)) for p in idx], key=lambda x: float(x.upper()))
            sum_n2 = sum((arb(p)**2 for p in idx), arb(0))
            # ||r_m|| <= JJ* sqrt(sum n^2)/(pi m (m-N));  sum_{m>M} 1/(m^2(m-N)) <= 1/(M (M-N)),  sum 1/(m^2 (m-N)^2) <= 1/(M (M-N)^2)
            unorm = sum((x**2 for x in u), arb(0)).sqrt()
            rnorm_c = JJstar*sum_n2.sqrt()/pi
            rbar = (2*unorm*rnorm_c/pi/(arb(self.M)*(self.M-self.N)) + rnorm_c**2/(arb(self.M)*(arb(self.M-self.N))**2))/dlo_far
            sigbar = 1/(pi**2*self.M*dlo_far)
        else:
            # even: Q^even_nm = (-1)^{n+m}(m JJ_m - n JJ_n)/(pi(m^2-n^2)) = (-1)^{n+m}[ JJ_m/(pi m) + rho_nm ],
            #   rho_nm = (m JJ_m - n JJ_n)/(pi(m^2-n^2)) - JJ_m/(pi m) = n (n JJ_m - m JJ_n) ... (computed below)
            #   m(m JJ_m - n JJ_n) - JJ_m (m^2-n^2) = n^2 JJ_m - m n JJ_n = n (n JJ_m - m JJ_n)
            #   => rho_nm = n (n JJ_m - m JJ_n)/(pi m (m^2-n^2)),  |rho_nm| <= n (n+m) JJ*/(pi m (m^2-n^2)) = n JJ*/(pi m (m-n))
            # leading vector: (-1)^m JJ_m/(pi m) * e, e_n = (-1)^n (n>=1), e_0 = 1/sqrt2 -> use |JJ_m| <= JJfar in sigma_bar
            s2 = arb(2).sqrt()
            u = [((-1 if p % 2 else 1) if p > 0 else 1/s2) for p in idx]
            JJstar = max([JJfar] + [abs(self.JJ(p)) for p in idx], key=lambda x: float(x.upper()))
            sum_n2 = sum((arb(p)**2 for p in idx), arb(0))
            unorm = sum((x**2 for x in u), arb(0)).sqrt()*JJfar
            rnorm_c = JJstar*sum_n2.sqrt()/pi
            rbar = (2*unorm*rnorm_c/pi/(arb(self.M)*(self.M-self.N)) + rnorm_c**2/(arb(self.M)*(arb(self.M-self.N))**2))/dlo_far
            sigbar = JJfar**2/(pi**2*self.M*dlo_far)
        G = arb_mat(Nn, Nn)
        for i in range(Nn):
            for j in range(Nn):
                G[i, j] = A[i, j] - S[i, j] - sigbar*u[i]*u[j] - (mu + rbar if i == j else 0)
        info = dict(valid=valid, dmin=dmin, kappa=kap, rbar=rbar, sigbar=sigbar, JJfar=JJfar, dlo_far=dlo_far, idx=idx)
        return G, info

    def JJ_far_bound(self):
        """|JJ_m| <= pi/2 + 1/(w_m/2)... : |Im psi(1/4+iy) - pi/2| <= 1/y (y>0) ; |2 sum e_k w/(b^2+w^2)| <= 2 (sum e_k)/w ;
           |2 sum c sin| <= 2 sum c.  Evaluated at m = M+1 (w increasing)."""
        om = self.om(self.M+1); y = om/2
        sume = sum(self.e, arb(0)) + self.etail
        return self.pi/2 + 1/y + 2*sume/om + 2*self.sumc

    # ---------- verified inertia ----------
    @staticmethod
    def to_numpy_mid(G):
        n = G.nrows()
        return np.array([[float(G[i, j].mid()) for j in range(n)] for i in range(n)])

    @staticmethod
    def count_negative_upper(G):
        """rigorous upper bound on the number of negative eigenvalues of the symmetric ball matrix G
           (any symmetric matrix contained in G), via congruence with the floating eigenvector matrix and Gershgorin."""
        n = G.nrows()
        Gm = RigEngine.to_numpy_mid(G)
        Gm = 0.5*(Gm + Gm.T)
        w, V = np.linalg.eigh(Gm)
        Va = arb_mat([[arb(V[i, j]) for j in range(n)] for i in range(n)])   # exact floats -> exact arbs
        # V invertible?  ||V^T V - I||_inf < 1 suffices
        VtV = Va.transpose()*Va
        offmax = arb(0)
        for i in range(n):
            for j in range(n):
                dij = VtV[i, j] - (1 if i == j else 0)
                offmax = max(offmax, abs(dij), key=lambda x: float(x.upper()))
        rowsum = arb(0)
        for i in range(n):
            s = sum((abs(VtV[i, j] - (1 if i == j else 0)) for j in range(n)), arb(0))
            rowsum = max(rowsum, s, key=lambda x: float(x.upper()))
        if not (rowsum.upper() < 1): raise RuntimeError("V not certified invertible")
        F = Va.transpose()*G*Va            # congruent to G  => same inertia (Sylvester)
        # Gershgorin intervals of F (symmetric => real spectrum, contained in union of intervals)
        lo = []; hi = []
        for i in range(n):
            r = sum((abs(F[i, j]) for j in range(n) if j != i), arb(0))
            lo.append(float((F[i, i] - r).lower())); hi.append(float((F[i, i] + r).upper()))
        # connected components of the intervals; count discs in components that meet (-inf, 0)
        order = np.argsort(lo); comps = []
        cur_lo, cur_hi, cnt = None, None, 0
        for i in order:
            if cur_lo is None or lo[i] > cur_hi:
                if cur_lo is not None: comps.append((cur_lo, cur_hi, cnt))
                cur_lo, cur_hi, cnt = lo[i], hi[i], 1
            else:
                cur_hi = max(cur_hi, hi[i]); cnt += 1
        comps.append((cur_lo, cur_hi, cnt))
        nneg = sum(c for (l, h, c) in comps if l < 0)
        ncert = sum(c for (l, h, c) in comps if h < 0)     # certainly negative
        return nneg, ncert, comps

    def certify(self, parity, target, k, mu, t_norm=1.575, theta=1e-3):
        """certifies lambda_k(target operator on the sector) >= mu.  Returns (ok, info)."""
        G, info = self.schur_matrix(parity, target, mu, t_norm, theta)
        if not info['valid']:
            info['reason'] = 'complement diagonal not above mu'; return False, info
        nneg, ncert, comps = self.count_negative_upper(G)
        info.update(nneg_upper=nneg, nneg_certain=ncert, comps=comps)
        return (nneg <= k-1), info

    # ---------- Rayleigh upper bound ----------
    def rayleigh(self, parity, target, coeffs):
        """<v, T v>/<v,v> for v = sum coeffs[i] * (sector basis vector idx[i]); coeffs: list of floats/arbs (exact)."""
        A, idx = self.A_block(parity, target, theta=None) if target == 'QW0' else (None, None)
        if target == 'M':
            A0, idx = self.A_block(parity, 'QW0')
            v = [self.vcoef(parity, p) for p in idx]
            sig = arb(-1)/2 if parity == 'odd' else arb(1)/2
            n = len(idx); A = arb_mat(n, n)
            for i in range(n):
                for j in range(n):
                    A[i, j] = A0[i, j] + sig*v[i]*v[j]
        c = [arb(x) for x in coeffs]
        num = arb(0); den = arb(0)
        for i in range(len(c)):
            den += c[i]**2
            for j in range(len(c)):
                num += c[i]*A[i, j]*c[j]
        return num/den

# ---------------------------------------------------------------------------------------------
# Certified bound for ||T||, T = sum_k beta_k |s_k><s_k| on the odd sector (Schur test on the Gram matrix)
# ---------------------------------------------------------------------------------------------
def certify_T_norm(L, K0=300, Kp=6000, prec=80):
    """Returns an arb t with ||T|| <= t.  Gram matrix G_{kk'} = sqrt(beta_k beta_k') <s_k, s_k'>, k,k' >= 0:
         G_{kk'} = [ (1-e_k e_k')/(b_k+b_k') - (e_k' - e_k)/(b_k - b_k') ] / sqrt((1-e_k)(1-e_k'))   (k != k'),
         G_kk    = [ (1-e_k^2)/(2 b_k) - L e_k ] / (1-e_k),    e_k = exp(-b_k L), b_k = 2k+1/2.
       Entries are > 0.  Schur test with weights p_k = (k+1/2)^{-1/2}:  ||G|| <= sup_k R_k, R_k = p_k^{-1} sum_k' G_{kk'} p_k'.
       Rows k <= K0: exact sum over k' <= Kp plus the tail bound  sum_{k'>Kp} G_{kk'} p_k' <= gamma_k * int_{Kp}^inf f_k(u) du,
         f_k(u) = (2(k+u+1/2))^{-1} (u+1/2)^{-1/2},  int_{Kp}^inf f_k = k^{-1/2} (pi/2 - arctan(sqrt((Kp+1/2)/k)))  (k>=1),
         = (Kp+1/2)^{-1/2} for k = 0;  gamma_k = (1+e_k)/sqrt(1-e_k)  (entrywise  G_{kk'} <= gamma_k H_{kk'}, H = 1/(b_k+b_k')).
       Rows k > K0:  R_k <= gamma_k (pi/2) sqrt(1+1/(2k))  <=  gamma_{K0+1} (pi/2) sqrt(1 + 1/(2(K0+1)))  (convexity bound)."""
    set_prec(prec)
    L = arb(L) if not isinstance(L, arb) else L
    pi = arb.pi()
    K = Kp + 1
    b = [arb(2*k) + arb(1)/2 for k in range(K)]
    e = [(-bk*L).exp() for bk in b]
    q = [1/(1-ek).sqrt() for ek in e]
    p = [1/(arb(k) + arb(1)/2).sqrt() for k in range(K)]
    tmax = arb(0)
    for k in range(K0+1):
        bk, ek, qk = b[k], e[k], q[k]
        s = arb(0)
        for kp in range(K):
            if kp == k:
                g = ((1-ek**2)/(2*bk) - L*ek)/(1-ek)
            else:
                g = ((1-ek*e[kp])/(bk+b[kp]) - (e[kp]-ek)/(bk-b[kp]))*qk*q[kp]
            s += g*p[kp]
        gam = (1+ek)/(1-ek).sqrt()
        if k == 0:
            tail = gam/(arb(Kp)+arb(1)/2).sqrt()
        else:
            tail = gam*(pi/2 - ((arb(Kp)+arb(1)/2)/k).sqrt().atan())/arb(k).sqrt()
        Rk = (s + tail)/p[k]
        tmax = max(tmax, Rk, key=lambda x: float(x.upper()))
    k1 = K0+1
    gam1 = (1+e[k1])/(1-e[k1]).sqrt()
    Rfar = gam1*(pi/2)*(1 + 1/arb(2*k1)).sqrt()
    return max(tmax, Rfar, key=lambda x: float(x.upper())), tmax, Rfar

# ---------------------------------------------------------------------------------------------
# finite-N certificate: even-simplicity of Q_N = QW_lambda|_{E_N}  (CCM25 Def. 5.3 / Thm 5.10 hypothesis)
# ---------------------------------------------------------------------------------------------
def eig_intervals(G):
    """rigorous real intervals containing the eigenvalues of the symmetric ball matrix G (one per Gershgorin component):
       returns list of (lo, hi, count)."""
    nneg, ncert, comps = RigEngine.count_negative_upper(G)
    return comps

def finite_N_certificate(lam2, N, prec=80):
    """Q_N in the basis e_n, |n|<=N, decomposed into the even block (M^+ on E_N) and the odd block (M^- on E_N).
       Returns dict with rigorous intervals for the two lowest even eigenvalues and the lowest odd eigenvalue,
       and the verdict even_simple (True only if certified)."""
    R = RigEngine(lam2, N, N+1, prec=prec)
    out = {}
    for parity in ('even', 'odd'):
        A0, idx = R.A_block(parity, 'QW0')
        v = [R.vcoef(parity, p) for p in idx]
        sig = arb(-1)/2 if parity == 'odd' else arb(1)/2
        n = len(idx); A = arb_mat(n, n)
        for i in range(n):
            for j in range(n):
                A[i, j] = A0[i, j] + sig*v[i]*v[j]
        comps = eig_intervals(A)
        out[parity] = comps
    ev = out['even']; od = out['odd']
    # lowest even component must be a singleton, and its upper end below the lower ends of all other components
    e1 = ev[0]; e_rest_lo = min([c[0] for c in ev[1:]] + [c[0] for c in od])
    even_simple = (e1[2] == 1) and (e1[1] < e_rest_lo)
    out['even_simple'] = even_simple
    out['eps1_interval'] = (e1[0], e1[1]); out['next_even_lo'] = ev[1][0] if len(ev) > 1 else None; out['odd_lo'] = od[0][0]
    return out

# ---------------------------------------------------------------------------------------------
# exact rank-one treatment (Sherman-Morrison on the complement) for the targets M^+ / M^-
# ---------------------------------------------------------------------------------------------
def _schur_matrix_rank1(self, parity, mu, t_norm=1.575):
    """Target T = Q^sector + sigma |v><v| (sigma = -1/2 odd/N, +1/2 even/P).  With Qt = [[A,B],[B^T, Lambda']],
       Lambda' = diag(d_m - kappa), kappa = t + 2 sum c (odd) / 2 sum c (even), T >= Qt + sigma|v><v| =: Tt.  For mu with
       D = Lambda' - mu + sigma v2 v2^T > 0:  #{eig(Tt) < mu} = n_-(G), G = A + sigma v1v1^T - mu - Btilde D^{-1} Btilde^T,
       Btilde = B + sigma v1 v2^T.  Sherman-Morrison gives (Lambda := Lambda' - mu, q = v2^T Lambda^{-1} v2, w = B Lambda^{-1} v2,
       S = B Lambda^{-1} B^T):
         G = A + sigma v1v1^T - mu - S - sigma (w v1^T + v1 w^T) - sigma^2 q v1v1^T + (sigma/(1+sigma q)) z z^T,  z = w + sigma q v1.
       Returns an arb_mat Gbar <= G (PSD order) with rigorous tails, and info (valid iff D > 0 certified)."""
    mu = arb(mu); pi = self.pi
    A, idx = self.A_block(parity, 'QW0')
    kap = self.kappa(parity, t_norm, 'QW0')
    idx = list(range(1, self.N+1)) if parity == 'odd' else list(range(0, self.N+1))
    Nn = len(idx)
    sigma = arb(-1)/2 if parity == 'odd' else arb(1)/2
    v1 = [self.vcoef(parity, p) for p in idx]
    dlo_far = self.theta_arch(self.M+1) - (2*self.sumc if self.prime_mode == 'cos' else 0) - kap - mu
    # chunked accumulation over m = N+1..M of  S = sum b_m b_m^T/(d_m-kap-mu),  w = sum b_m v_m/(...),  q = sum v_m^2/(...)
    S = arb_mat(Nn, Nn); wM = [arb(0)]*Nn; qM = arb(0); dmin = dlo_far
    CH = getattr(self, 'chunk', 4000)
    pi = self.pi; s2 = arb(2).sqrt(); JJn = [self.JJ(p) for p in idx]
    for m0 in range(self.N+1, self.M+1, CH):
        ms = list(range(m0, min(m0+CH, self.M+1))); Mm = len(ms)   # fixed 2026-09-18 (round 9): no double counting at chunk boundaries
        B = arb_mat(Nn, Mm); Bw = arb_mat(Nn, Mm)
        v2 = [self.vcoef(parity, m) for m in ms]
        dvals = [self.d(m) - kap - mu for m in ms]
        for j, m in enumerate(ms):
            JJm = self.JJ(m); m2 = arb(m)**2; wj = 1/dvals[j]
            if float(dvals[j].lower()) < float(dmin.lower()): dmin = dvals[j]
            for i, p in enumerate(idx):
                sgn = -1 if (p+m) % 2 else 1
                if parity == 'odd':
                    val = sgn*(p*JJm - m*JJn[i])/(pi*(m2 - arb(p)**2))
                else:
                    val = sgn*(m*JJm - p*JJn[i])/(pi*(m2 - arb(p)**2))
                    if p == 0: val = val/s2
                B[i, j] = val; Bw[i, j] = val*wj
        S = S + Bw*B.transpose()
        for i in range(Nn):
            wM[i] = wM[i] + sum((Bw[i, j]*v2[j] for j in range(Mm)), arb(0))
        qM = qM + sum((v2[j]**2/dvals[j] for j in range(Mm)), arb(0))
        self._JJ = {k: v for k, v in self._JJ.items() if k <= self.N or k > self.M}  # free memory
        self._theta = {k: v for k, v in self._theta.items() if k <= self.N or k > self.M}
        self._om = {k: v for k, v in self._om.items() if k <= self.N or k > self.M}
    valid = bool(dmin.lower() > 0)
    # ---- far-tail bounds (m > M) ----
    JJfar = self.JJ_far_bound()
    L = self.L; sh = (self.a/2).sinh()
    sum_n2 = sum((arb(p)**2 for p in idx), arb(0))
    JJstar = max([JJfar] + [abs(self.JJ(p)) for p in idx], key=lambda x: float(x.upper()))
    rnorm_c = JJstar*sum_n2.sqrt()/pi                          # ||r_m|| <= rnorm_c/(m (m-N))
    Mq = arb(self.M); MN = arb(self.M - self.N)
    if parity == 'odd':
        u = [(-1 if p % 2 else 1)*self.JJ(p) for p in idx]; unorm = sum((x**2 for x in u), arb(0)).sqrt()
        sigbar = 1/(pi**2*Mq*dlo_far)
        nu = 4*(2/L).sqrt()*sh                                  # |v_m| <= nu/w_m = nu L/(2 pi m)
        # ||b_m|| <= unorm/(pi m) + rnorm_c/(m(m-N));  sum_{m>M} 1/m^2 <= 1/M,  sum 1/(m^2 (m-N)) <= 1/(M(M-N))
        eps_w = (nu*L/(2*pi))*(unorm/(pi*Mq) + rnorm_c/(Mq*MN))/dlo_far
        eps_q = (nu*L/(2*pi))**2/(Mq*dlo_far)
    else:
        s2 = arb(2).sqrt()
        u = [((-1 if p % 2 else 1) if p > 0 else 1/s2) for p in idx]; enorm = sum((x**2 for x in u), arb(0)).sqrt()
        unorm = enorm*JJfar
        sigbar = JJfar**2/(pi**2*Mq*dlo_far)
        nu = 2*(2/L).sqrt()*sh                                  # |v_m| <= nu/w_m^2 = nu L^2/(4 pi^2 m^2)
        # sum_{m>M} 1/m^3 <= 1/(2M^2),  sum 1/(m^3 (m-N)) <= 1/(2 M^2 (M-N)),  sum 1/m^4 <= 1/(3 M^3)
        eps_w = (nu*L**2/(4*pi**2))*(unorm/(pi*2*Mq**2) + rnorm_c/(2*Mq**2*MN))/dlo_far
        eps_q = (nu*L**2/(4*pi**2))**2/(3*Mq**3*dlo_far)
    rbar = (2*unorm*rnorm_c/pi/(Mq*MN) + rnorm_c**2/(Mq*MN**2))/dlo_far
    v1n = sum((x**2 for x in v1), arb(0)).sqrt()
    # D > 0 certification for sigma < 0:  1 + sigma q > 0 with q <= qM + eps_q
    q_hi = qM + eps_q; q_lo = qM
    if parity == 'odd':
        valid = valid and bool((1 + sigma*q_hi).lower() > 0)
    zM = [wM[i] + sigma*qM*v1[i] for i in range(Nn)]
    zMn = sum((x**2 for x in zM), arb(0)).sqrt()
    eps_z = eps_w + abs(sigma)*eps_q*v1n
    # coefficient c = sigma/(1+sigma q): odd: negative, |c| <= (1/2)/(1 - q_hi/2) ; even: positive, in [ (1/2)/(1+q_hi/2), (1/2)/(1+q_lo/2) ]
    if parity == 'odd':
        c_abs_hi = (arb(1)/2)/(1 - q_hi/2)
        c_pos_lo = arb(0); c_neg_hi = c_abs_hi
    else:
        c_pos_lo = (arb(1)/2)/(1 + q_hi/2); c_neg_hi = (arb(1)/2)/(1 + q_lo/2)
    # scalar slack collected on the diagonal:
    slack = rbar + 2*abs(sigma)*eps_w*v1n + sigma**2*eps_q*v1n**2 + c_neg_hi*(2*zMn*eps_z + eps_z**2)
    G = arb_mat(Nn, Nn)
    for i in range(Nn):
        for j in range(Nn):
            val = A[i, j] + sigma*v1[i]*v1[j] - S[i, j] - sigbar*u[i]*u[j] - sigma*(wM[i]*v1[j] + v1[i]*wM[j]) - sigma**2*qM*v1[i]*v1[j]
            if parity == 'odd':
                val = val - c_abs_hi*zM[i]*zM[j]            # c z z^T with c < 0: use |c| upper bound times z_M z_M^T  (z_M z_M^T PSD)
            else:
                val = val + c_pos_lo*zM[i]*zM[j]
            if i == j: val = val - mu - slack
            G[i, j] = val
    info = dict(valid=valid, dmin=dmin, kappa=kap, rbar=rbar, sigbar=sigbar, eps_w=eps_w, eps_q=eps_q, qM=qM, slack=slack, idx=idx)
    return G, info

def _certify_rank1(self, parity, k, mu, t_norm=1.575):
    G, info = self._schur_matrix_rank1(parity, mu, t_norm)
    if not info['valid']:
        info['reason'] = 'complement not certified positive'; return False, info
    nneg, ncert, comps = self.count_negative_upper(G)
    info.update(nneg_upper=nneg, nneg_certain=ncert, comps=comps)
    return (nneg <= k-1), info

RigEngine._schur_matrix_rank1 = _schur_matrix_rank1
RigEngine.certify_rank1 = _certify_rank1
