# route-a/legacy/attempts/finite/refined-tails--engine-c-arb2.py (scratch name fx_arb2.py) -- round 9, 2026-09-18. Refined far tail (Lemma 5'), augmented trial space (Thm 4''), augmented Ritz (Thm 4''(i)).
# -*- coding: utf-8 -*-
"""fx_arb2.py -- round-9 rigorous engine: block lower bound with a REFINED far tail (expansion to order J,
   Euler-Maclaurin base sums with rigorous integration, second-order Abel bounds for the prime oscillations)
   and an optional AUGMENTED trial space E_N + span{xi} (xi with finite support (N, Mxi]).

   Conventions as in fx_arb.RigEngine (prime_mode='norm': complement diagonal d_m = Theta_arch(w_m), shift
   kappa = t + sum_j c_j nu_j (odd) / sum_j c_j nu_j (even)).  All quantities are arb balls.

   Far tail (m > M), odd sector:  b_{m,n} = (-1)^{n+m} (n JJ_m - m JJ_n)/(pi (m^2-n^2))
       = (-1)^m [ (1/pi) sum_{j<=J} ( JJ_m p_j (M/m)^{2j+2}/M^{2j+2} - q_j (M/m)^{2j+1}/M^{2j+1} ) + r_m ],
     p_j = ((-1)^n n^{2j+1})_n, q_j = ((-1)^n n^{2j} JJ_n)_n,  ||r_m|| <= r_J/(m^{2J+2}(m-Nx)),  r_J = JJ* sqrt(sum n^{4J+4})/pi.
   Even sector: t_{nm} = (-1)^{n+m}(m JJ_m - n JJ_n)/(pi(m^2-n^2)) (x 1/sqrt2 if n=0):
       = (-1)^m [ (1/pi) sum_j ( JJ_m pt_j (M/m)^{2j+1}/M^{2j+1} - qt_j (M/m)^{2j+2}/M^{2j+2} ) + r_m ],
     pt_j = ((-1)^n n^{2j} e_n)_n (e_0 = 1/sqrt2), qt_j = ((-1)^n n^{2j+1} JJ_n e_n)_n.
   With Wt = [scaled p's | scaled q's] (N_s x 2(J+1)) and c_m the coefficient vector, b_m b_m^T = (1/pi^2) Wt c_m c_m^T Wt^T + ...,
   and sum_{m>M} c_m c_m^T/lam_m = K (Gram of scalar sums).  Scalar sums:  B_k = sum_{m>M} m^{-k}/lam_m (Euler-Maclaurin,
   convex decreasing h_k, concavity of Theta_arch for t>=13), A1_k = sum JJ_m m^{-k}/lam_m, A2_k = sum JJ_m^2 m^{-k}/lam_m
   with JJ_m = pi/2 + eps_m + s_m, |eps_m - c_eps/m| <= C2/m^2, s_m = sum_j 2 c_j sin(theta_j m): oscillatory sums by the
   second-order Abel identity.
"""
from pathlib import Path as _RepoPath
_REPOSITORY_ROOT = next(p for p in _RepoPath(__file__).resolve().parents
                        if (p / "records/audit_thirty/records.jsonl").is_file())
import os as _os, importlib.util as _ilu, sys as _sys
_HERE = str(_REPOSITORY_ROOT)  # repository root after route layout migration
def _load(name, fn):
    if name in _sys.modules: return _sys.modules[name]
    spec = _ilu.spec_from_file_location(name, _os.path.join(_HERE, fn)); m = _ilu.module_from_spec(spec); _sys.modules[name] = m; spec.loader.exec_module(m); return m

from flint import arb, acb, arb_mat, ctx
import numpy as np
from math import log as _log, sqrt as _sqrt, pi as _pi
fx_arb = _load('fx_arb', 'route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py')
RigEngine = fx_arb.RigEngine

def ball(lo, hi):
    """arb ball containing [lo, hi] (arb or float inputs)."""
    lo = arb(lo); hi = arb(hi)
    m = (lo.lower() + hi.upper())/2; r = (hi.upper() - lo.lower())/2
    return arb(m) + arb(0, 1)*arb(r)

def pm(w):
    """ball [-w, w] for w >= 0 (arb)."""
    return arb(0, 1)*arb(w).upper()

def maxarb(*xs):
    return max(xs, key=lambda x: float(x.upper()))

class RigEngine2(RigEngine):
    def __init__(self, lam2, N, M, prec=100, J=4, Mxi=0, xi=None, **kw):
        kw.pop('prime_mode', None)
        super().__init__(lam2, N, M, prec=prec, prime_mode='norm', **kw)
        self.Jord = J; self.Mxi = Mxi; self.xi = xi            # xi: dict m -> arb (support N < m <= Mxi), or None
        self.I = acb(0, 1); self.logpi_acb = acb(self.logpi)
        # frequencies theta_j = 2 pi l_j / L reduced to (-pi, pi]
        self.thetas = []
        for (l, c) in self.atoms:
            th = 2*self.pi*l/self.L
            k = int(round(float(th/(2*self.pi)))); th = th - 2*self.pi*k
            self.thetas.append((th, c))
        self._far_cache = {}

    # ---------- Theta_arch at general omega, and lambda(x) ----------
    def theta_arch_om(self, om):
        z = acb(arb(1)/4, om/2)
        return z.digamma().real - self.logpi

    def lam_x(self, x, kapmu):
        """lambda(x) = Theta_arch(2 pi x/L) - kappa - mu for real x (arb)."""
        return self.theta_arch_om(2*self.pi*arb(x)/self.L) - kapmu

    def _integrand_factory(self, k, kapmu, a):
        """integrand in the scaled variable u = x/a:  u^{-k}/lambda(a u)  (so the integral is O(1) and abs_tol is harmless)."""
        L = self.L; I = self.I; pi = acb.pi(); logpi = self.logpi_acb; kap = acb(kapmu); aa = acb(arb(a))
        def f(u, analytic):
            x = aa*u
            z = acb(0.25) + I*pi*x/L; zb = acb(0.25) - I*pi*x/L
            theta = (z.digamma() + zb.digamma())/2 - logpi
            return 1/(u**k*(theta - kap))
        return f

    def h_integral(self, k, a, kapmu, decades=16):
        """rigorous enclosure of int_a^infty x^{-k}/lambda(x) dx, a >= M+1/2 (lambda increasing, > 0 there):
           = a^{1-k} [ int_1^U u^{-k}/lambda(a u) du + int_U^inf ],  int_U^inf <= U^{1-k}/((k-1) lambda(a U)),  U = 10^decades."""
        f = self._integrand_factory(k, kapmu, a)
        U = arb(10)**decades
        val = acb.integral(f, acb(1), acb(U), rel_tol=arb(2)**-70, abs_tol=arb(2)**-90)
        fin = val.real
        assert float(abs(val.imag).upper()) < 1e-15   # integrand is real on the path; imaginary part is ball noise
        tail_hi = U**(1-k)/((k-1)*self.lam_x(arb(a)*U, kapmu))
        return arb(a)**(1-k)*(fin + ball(0, tail_hi))

    def theta_derivs(self, om):
        """Theta_arch(om), Theta'(om), Theta''(om) with Theta(t) = Re psi(1/4 + it/2) - log pi:
           Theta' = -(1/2) Im psi'(z), Theta'' = -(1/4) Re psi''(z), psi' = zeta(2,z), psi'' = -2 zeta(3,z)."""
        z = acb(arb(1)/4, om/2)
        th0 = z.digamma().real - self.logpi
        th1 = -acb(2).zeta(z).imag/2
        th2 = (2*acb(3).zeta(z)).real/4
        return th0, th1, th2

    def h_derivs(self, k, x, kapmu):
        """h = x^{-k}/lambda(x), h', h'' at real x (arb), lambda(x) = Theta(2 pi x/L) - kappa - mu."""
        x = arb(x); c = 2*self.pi/self.L
        th0, th1, th2 = self.theta_derivs(c*x)
        lam = th0 - kapmu; lam1 = c*th1; lam2 = c*c*th2
        f0 = x**(-k); f1 = -k*x**(-k-1); f2 = k*(k+1)*x**(-k-2)
        g0 = 1/lam; g1 = -lam1/lam**2; g2 = -lam2/lam**2 + 2*lam1**2/lam**3
        return f0*g0, f1*g0 + f0*g1, f2*g0 + 2*f1*g1 + f0*g2

    def base_sums(self, kapmu, kmax):
        """B_k = sum_{m>M} m^{-k}/lambda_m, k=2..kmax, by Euler-Maclaurin of order 3 on [M+1, inf):
             B_k = int_{M+1}^inf h + h(M+1)/2 - h'(M+1)/12 + R,  |R| <= |h''(M+1)|/(72 sqrt3)
           (R = int B~_3(u) h'''(u)/3! du, max|B_3| = 1/(12 sqrt3), h''' <= 0 on [M+1, inf); h''' <= 0 follows from
           lambda > 0, lambda' > 0, lambda'' <= 0, lambda''' >= 0, i.e. from the lemmas Theta'' < 0 (t >= 7) and Theta''' > 0 (t >= 11))."""
        M = self.M; out = {}
        assert float((2*self.pi*(M+1)/self.L).lower()) >= 11, "derivative lemmas need omega >= 11"
        lamM1 = self.lam_x(M+1, kapmu); assert float(lamM1.lower()) > 0, "lambda(M+1) not certified positive"
        c3 = 1/(72*arb(3).sqrt())
        for k in range(2, kmax+1):
            h0, h1, h2 = self.h_derivs(k, M+1, kapmu)
            out[k] = self.h_integral(k, M+1, kapmu) + h0/2 - h1/12 + pm(c3*abs(h2))
        return out

    def osc_sums(self, kapmu, kmax, phis):
        """for each phi in phis (arb, not == 0 mod 2pi) and k=2..kmax: enclosures of C = sum_{m>M} cos(phi m) h_k(m),
           S = sum sin(phi m) h_k(m), by the third-order Abel identity (rho = e^{i phi}, E_m = e^{i phi m}):
             sum_{m>M} E_m h_m = -E_{M+1} h_{M+1}/(rho-1) - E_{M+2} D1/(rho-1)^2 - E_{M+3} D2/(rho-1)^3 + R,  |R| <= D2/|rho-1|^3,
           D1 = h_{M+1}-h_{M+2}, D2 = h_{M+1}-2h_{M+2}+h_{M+3};  valid since h_k decreasing, convex, with h_k''' <= 0 on [M+1, inf)
           (Lemma: Theta_arch''' >= 2/t^3 - 20.4/t^4 > 0 for t >= 11), so that Delta^r h >= 0 for r = 1,2,3 and
           sum_{m>M} Delta^3 h_m = D2.  Returns dict (i,k) -> (C, S)."""
        M = self.M; out = {}
        assert float((2*self.pi*(M+1)/self.L).lower()) >= 11, "third-derivative lemma needs omega >= 11"
        lam1 = self.lam_x(M+1, kapmu); lam2 = self.lam_x(M+2, kapmu); lam3 = self.lam_x(M+3, kapmu)
        for i, phi in enumerate(phis):
            e = acb(arb(0), phi).exp()      # e^{i phi}
            den = e - 1; aden = abs(den)
            if float(aden.lower()) < 0.02:          # near-resonant frequency: trivial bound only
                import sys
                print(f"[osc_sums] WARNING near-resonant frequency phi={phi}: trivial bound used", file=sys.stderr)
                for k in range(2, kmax+1):
                    out[(i, k)] = None
                continue
            E1 = acb(arb(0), phi*(M+1)).exp(); E2 = acb(arb(0), phi*(M+2)).exp(); E3 = acb(arb(0), phi*(M+3)).exp()
            for k in range(2, kmax+1):
                h1 = arb(M+1)**(-k)/lam1; h2 = arb(M+2)**(-k)/lam2; h3 = arb(M+3)**(-k)/lam3
                D1 = h1 - h2; D2 = h1 - 2*h2 + h3
                main = -E1*h1/den - E2*D1/den**2 - E3*D2/den**3
                R = D2/aden**3
                out[(i, k)] = (main.real + pm(R), main.imag + pm(R))
        return out

    def eps_constants(self):
        """JJ_m = pi/2 + eps_m + s_m for m > M with eps_m = J_m - pi/2 (archimedean), s_m = sum_j 2c_j sin(theta_j m).
           Rigorous (Lemma 5'(c) of the round-9 note): eps_m = c_eps/m + rho_m, |rho_m| <= C2/m^2 for all m >= M+1, where
             c_eps = (L/(4 pi)) (1 - 4 sum_k e_k).
           Proof ingredients.  (i) Im psi(x+iy) = sum_{n>=0} y/((n+x)^2+y^2) =: sum_n F(n)  (x = 1/4, y = w_m/2 = pi m/L).
             Euler-Maclaurin (order 2, B_2 = 1/6, |B_2({u})| <= 1/6):
               sum_{n>=0} F(n) = int_0^inf F + F(0)/2 - F'(0)/12 + audit_two,  |audit_two| <= (1/12) int_0^inf |F''| <= (1/12) 2|F'(theorem_zero)| = sqrt3/(16 y^2)
             (F'' changes sign once, at theorem_zero+x = y/sqrt3; |F'(theorem_zero)| = 9/(8 sqrt3 y^2)).  With int_0^inf F = pi/2 - arctan(x/y),
             F(0)/2 = y/(2(x^2+y^2)), -F'(0)/12 = xy/(6(x^2+y^2)^2):
               Im psi(1/4+iy) - pi/2 - 1/(4y)  in  [ -1/(32 y^3) - sqrt3/(16 y^2),  (1/192 + 1/24)/y^3 + sqrt3/(16 y^2) ],
             i.e. |.| <= sqrt3/(16 y^2) + (3/64)/y^3.
           (ii) 2 sum_k e_k w/(b_k^2+w^2) = (2 sum_k e_k)/w - 2 sum_k e_k b_k^2/(w (b_k^2+w^2)),  0 <= second term <= 2 (sum_k e_k b_k^2)/w^3.
           With y = pi m/L, w = 2 pi m/L:  1/(4y) - 2 (sum e_k)/w = c_eps/m,  and the rest is bounded by C2/m^2 with
             C2 = (sqrt3/16)(L/pi)^2 + [(3/64)(L/pi)^3 + 2 (sum e_k b_k^2)(L/(2 pi))^3]/(M+1)."""
        L = self.L; pi = self.pi
        sume = sum(self.e, arb(0)) + self.etail
        # exact tail of sum_{k>=K} e_k b_k^2 :  b_k = b_K + 2i, e_k = e_K r^i, r = e^{-2L}
        r = (-2*L).exp(); eK = self.e[self.K-1]*r; bK = self.b[self.K-1] + 2
        tail_eb2 = eK*(bK**2/(1-r) + 4*bK*r/(1-r)**2 + 4*r*(1+r)/(1-r)**3)
        sumeb2 = sum((self.e[k]*self.b[k]**2 for k in range(self.K)), arb(0)) + tail_eb2
        c_eps = (L/(4*pi))*(1 - 4*sume)
        m1 = arb(self.M+1)
        C2 = (arb(3).sqrt()/16)*(L/pi)**2 + ((arb(3)/64)*(L/pi)**3 + 2*sumeb2*(L/(2*pi))**3)/m1
        return c_eps, C2

    def moment_sums(self, kapmu, kmax):
        """A0_k = B_k, A1_k = sum JJ_m h_k, A2_k = sum JJ_m^2 h_k  for m > M, k = 2..kmax (arb balls)."""
        key = (str(kapmu), kmax)
        if key in self._far_cache: return self._far_cache[key]
        pi = self.pi
        B = self.base_sums(kapmu, kmax+2)
        c_eps, C2 = self.eps_constants()
        sbar = 2*self.sumc
        # frequencies: theta_j, 2 theta_j, theta_j - theta_j', theta_j + theta_j'
        phis = []; tags = []
        for j, (th, c) in enumerate(self.thetas):
            phis.append(th); tags.append(('t', j))
            phis.append(2*th); tags.append(('2t', j))
        for j in range(len(self.thetas)):
            for jp in range(j+1, len(self.thetas)):
                phis.append(self.thetas[j][0] - self.thetas[jp][0]); tags.append(('-', j, jp))
                phis.append(self.thetas[j][0] + self.thetas[jp][0]); tags.append(('+', j, jp))
        osc = self.osc_sums(kapmu, kmax+1, phis)
        def S_of(tag, k):   # sum sin(phi m) h_k
            i = tags.index(tag); v = osc[(i, k)]
            return v[1] if v is not None else pm(B[k])
        def C_of(tag, k):
            i = tags.index(tag); v = osc[(i, k)]
            return v[0] if v is not None else pm(B[k])
        def s_sum_of(k):    # sum_m s_m h_k(m) = sum_j 2 c_j S(theta_j, k)
            return sum((2*c*S_of(('t', j), k) for j, (th, c) in enumerate(self.thetas)), arb(0))
        A0 = {}; A1 = {}; A2 = {}
        M1 = arb(self.M+1)
        epsbar = abs(c_eps)/M1 + C2/M1**2          # |eps_m| <= epsbar for m > M
        for k in range(2, kmax+1):
            A0[k] = B[k]
            eps_sum = c_eps*B[k+1] + pm(C2*B[k+2].upper())            # sum eps_m h_k  (eps_m = c_eps/m + rho_m, |rho_m| <= C2/m^2)
            s_sum = s_sum_of(k)
            A1[k] = (pi/2)*B[k] + eps_sum + s_sum
            # A2 = (pi/2)^2 B + pi eps_sum + pi s_sum + sum eps^2 h + 2 sum eps s h + sum s^2 h,
            #   2 sum eps_m s_m h_k = 2 c_eps sum s_m h_{k+1} + 2 sum rho_m s_m h_k,  |2 sum rho s h_k| <= 2 C2 sbar B_{k+2};
            #   |sum eps^2 h_k| <= epsbar^2 B_k
            s2_const = sum((2*c**2 for (th, c) in self.thetas), arb(0))*B[k]
            s2_osc = sum((-2*c**2*C_of(('2t', j), k) for j, (th, c) in enumerate(self.thetas)), arb(0))
            for j in range(len(self.thetas)):
                for jp in range(j+1, len(self.thetas)):
                    cj, cjp = self.thetas[j][1], self.thetas[jp][1]
                    s2_osc += 4*cj*cjp*(C_of(('-', j, jp), k) - C_of(('+', j, jp), k))
            eps_s = 2*c_eps*s_sum_of(k+1) + pm(2*C2*sbar*B[k+2].upper())
            width2 = epsbar**2*B[k].upper()
            A2[k] = (pi/2)**2*B[k] + pi*eps_sum + pi*s_sum + eps_s + s2_const + s2_osc + pm(width2)
        self._far_cache[key] = (A0, A1, A2, B)
        return A0, A1, A2, B

    # ---------- vectors of the expansion ----------
    def expansion_vectors(self, parity, idx, JJn):
        """returns lists P[j], Q[j] (arb lists over idx) -- odd: p_j = (-1)^n n^{2j+1}, q_j = (-1)^n n^{2j} JJ_n;
           even: pt_j = (-1)^n n^{2j} e_n, qt_j = (-1)^n n^{2j+1} JJ_n e_n (e_0 = 1/sqrt2)."""
        J = self.Jord; s2 = arb(2).sqrt(); P = []; Q = []
        for j in range(J+1):
            pj = []; qj = []
            for i, n in enumerate(idx):
                sg = -1 if n % 2 else 1
                if parity == 'odd':
                    pj.append(sg*arb(n)**(2*j+1)); qj.append(sg*arb(n)**(2*j)*JJn[i])
                else:
                    en = (1/s2) if n == 0 else arb(1)
                    pj.append(sg*(arb(n)**(2*j) if (n > 0 or j == 0) else arb(0))*en)
                    qj.append(sg*arb(n)**(2*j+1)*JJn[i]*en)
            P.append(pj); Q.append(qj)
        return P, Q

    def far_tail(self, parity, kapmu, P, Q, Nx, vscale=None):
        """Returns (Wt, Kmid, wK, Er, kv) with:
             sum_{m>M} b_m b_m^T/lam_m  <=  (1/pi^2) Wt (Kmid + wK I) Wt^T + Er I   (PSD order),
           Wt = [P_j/M^{a_j} | Q_j/M^{b_j}] (scaled), Kmid the midpoint Gram of scalar sums, wK its Frobenius width,
           Er the norm bound of the expansion remainder.  If vscale is given (rank-one target), also kv = enclosure of the
           (2J+2)-vector  sum_{m>M} c_m v_m/lam_m  (v_m = (-1)^m nu_m, nu_m = -vscale gamma_m/m (odd) or vscale gamma_m/m^2 (even))."""
        J = self.Jord; M = self.M; Marb = arb(M); pi = self.pi
        kmax = 4*J + 4
        A0, A1, A2, B = self.moment_sums(kapmu, kmax)
        nvec = len(P[0]); D = 2*(J+1)
        # scaled W
        Wt = arb_mat(nvec, D)
        for j in range(J+1):
            if parity == 'odd': ap, aq = 2*j+2, 2*j+1
            else:               ap, aq = 2*j+1, 2*j+2
            for i in range(nvec):
                Wt[i, j] = P[j][i]/Marb**ap; Wt[i, J+1+j] = Q[j][i]/Marb**aq
        # K entries: c_m = (JJ_m (M/m)^{ap_j})_j ++ (-(M/m)^{aq_j})_j
        def pw(j, which):
            if parity == 'odd': return (2*j+2) if which == 'p' else (2*j+1)
            return (2*j+1) if which == 'p' else (2*j+2)
        # K = Kmid + Delta, |Delta_ij| <= rho_ij  =>  K <= Kmid + diag(sum_j rho_ij)   (x^T Delta x <= sum rho_ij (x_i^2+x_j^2)/2)
        Kmid = arb_mat(D, D); rho = [[arb(0)]*D for _ in range(D)]
        def put(r, c, val):
            Kmid[r, c] = arb(val.mid()); Kmid[c, r] = arb(val.mid())
            rho[r][c] = arb(val.rad()); rho[c][r] = arb(val.rad())
        for j in range(J+1):
            for jp in range(j, J+1):
                kpp = pw(j, 'p') + pw(jp, 'p'); put(j, jp, A2[kpp]*Marb**kpp)
                kqq = pw(j, 'q') + pw(jp, 'q'); put(J+1+j, J+1+jp, A0[kqq]*Marb**kqq)
            for jp in range(J+1):
                kpq = pw(j, 'p') + pw(jp, 'q'); put(j, J+1+jp, -A1[kpq]*Marb**kpq)
        # weighted diagonal majorant: rho_ij |x_i||x_j| <= (rho_ij/2)(s_j/s_i x_i^2 + s_i/s_j x_j^2) for any s_i > 0,
        # so Delta <= diag(sum_j rho_ij s_j/s_i); s_i = ||Wt[:, i]|| balances the columns of Wt (near-optimal for Wt Delta Wt^T)
        sw = []
        for i in range(D):
            si = sum((Wt[r, i]**2 for r in range(nvec)), arb(0)).sqrt()
            if not (si.lower() > 0): si = arb(2)**-200
            sw.append(si)
        Drho = arb_mat(D, D)
        for i in range(D): Drho[i, i] = sum((rho[i][j]*sw[j]/sw[i] for j in range(D)), arb(0))
        wK = sum((rho[i][j]*sw[i]*sw[j] for i in range(D) for j in range(D)), arb(0))     # reported: bound for ||Wt Delta Wt^T||
        # remainder: ||beta_m|| <= betahat/m,  ||r_m|| <= rJ/(m^{2J+2}(m-Nx))
        JJfar = self.JJ_far_bound()
        normP = [sum((x**2 for x in P[j]), arb(0)).sqrt() for j in range(J+1)]
        normQ = [sum((x**2 for x in Q[j]), arb(0)).sqrt() for j in range(J+1)]
        if parity == 'odd':
            betahat = sum((JJfar*normP[j]/Marb**(2*j+1) + normQ[j]/Marb**(2*j) for j in range(J+1)), arb(0))/pi
        else:
            betahat = sum((JJfar*normP[j]/Marb**(2*j) + normQ[j]/Marb**(2*j+1) for j in range(J+1)), arb(0))/pi
        # r_J: uses JJ* = max(JJfar, max|JJ_n|) and the (2J+2)-th power moment of the index set (plus xi part, passed via Nx/moment)
        rJ = self._rJ
        lamlo = self.lam_x(M+1, kapmu)
        fac = 1/(1 - arb(Nx)/Marb)               # 1/(m-Nx) <= fac/m for m > M
        # cross terms: sum_{m>M} 2 (betahat/m) rJ fac/m^{2J+3} / lam_m <= 2 betahat rJ fac M^{-(2J+3)}/((2J+3) lam_{M+1});
        # squares:     sum_{m>M} rJ^2 fac^2/m^{4J+6}/lam_m       <= rJ^2 fac^2 M^{-(4J+5)}/((4J+5) lam_{M+1})
        Er = (2*betahat*rJ*fac/((2*J+3)*Marb**(2*J+3)) + rJ**2*fac**2/((4*J+5)*Marb**(4*J+5)))/lamlo
        kv = None; Erw = None
        if vscale is not None:
            # gamma_m in [glo, 1]; odd: nu_m = -vscale*gamma_m/m ; even: nu_m = vscale*gamma_m/m^2
            om1 = self.om(M+1); glo = 1/(1 + 1/(4*om1**2))
            kv = []
            for j in range(J+1):
                kp = pw(j, 'p'); kq = pw(j, 'q')
                if parity == 'odd':
                    # entries: JJ_m (M/m)^kp * (-vscale gamma/m)  -> -vscale M^kp [A1_{kp+1} +- (1-glo) JJfar B_{kp+1}]
                    kv.append(-vscale*Marb**kp*(A1[kp+1] + pm((1-glo)*JJfar*B[kp+1].upper())))
                else:
                    kv.append(vscale*Marb**kp*(A1[kp+2] + pm((1-glo)*JJfar*B[kp+2].upper())))
            for j in range(J+1):
                kq = pw(j, 'q')
                if parity == 'odd':
                    kv.append(vscale*Marb**kq*ball(glo*B[kq+1].lower(), B[kq+1].upper()))      # -(M/m)^kq * (-vscale gamma/m)
                else:
                    kv.append(-vscale*Marb**kq*ball(glo*B[kq+2].lower(), B[kq+2].upper()))
            # remainder part of the far tail of w_v:  || sum_{m>M} r_m nu_m/lam_m || <= rJ fac vscale sum m^{-(2J+3+s)}/lam_{M+1},
            # s = 1 (odd, |nu_m| <= vscale/m) or s = 2 (even, |nu_m| <= vscale/m^2)
            s = 1 if parity == 'odd' else 2
            Erw = rJ*fac*vscale/((2*J+2+s)*Marb**(2*J+2+s))/lamlo
        return Wt, Kmid + Drho, wK, Er, kv, Erw

    # ---------- the certified Schur matrix (refined tail, optional xi, exact rank-one) ----------
    def schur2(self, parity, target, mu, t_norm):
        mu = arb(mu); pi = self.pi; M = self.M; N = self.N; J = self.Jord
        idx = list(range(1, N+1)) if parity == 'odd' else list(range(0, N+1))
        Nn = len(idx)
        kap = self.kappa(parity, t_norm, 'QW0'); kapmu = kap + mu
        JJn = [self.JJ(p) for p in idx]
        A, _ = self.A_block(parity, 'QW0')
        sigma = (arb(-1)/2 if parity == 'odd' else arb(1)/2) if target == 'M' else None
        v1 = [self.vcoef(parity, p) for p in idx] if target == 'M' else None
        # ---- xi augmentation (finite support N < m <= Mxi) ----
        use_xi = self.xi is not None
        xs = sorted(self.xi.keys()) if use_xi else []
        # exact-range accumulation over N < m <= M: S (Nn+1)^2, w_v, q_v, eta_m for the xi row, plus xi-related finite sums
        Ns = Nn + (1 if use_xi else 0)
        S = arb_mat(Ns, Ns); wv = [arb(0)]*Ns; qv = arb(0); dmin = None
        wxi = [arb(0)]*Ns; qxi = arb(0); xiv = arb(0); xiLv = arb(0)     # w = C Lam^{-1} xi, q_xi, <xi,v>, <xi,Lam^{-1} v2>
        Axi = [arb(0)]*Ns                                                  # A' column for xi: <e_n, T xi>, <xi, T xi>
        CH = getattr(self, 'chunk', 4000); s2 = arb(2).sqrt()
        # eta_m = sum_{m' in supp xi} xi_{m'} t_{m' m}  needs t between complement indices: closed form
        def t_entry(a, b):   # sector entry for a != b (both >= 1 here since complement indices > N >= 0)
            sg = -1 if (a+b) % 2 else 1
            if parity == 'odd': return sg*(a*self.JJ(b) - b*self.JJ(a))/(pi*(arb(b)**2 - arb(a)**2))
            return sg*(b*self.JJ(b) - a*self.JJ(a))/(pi*(arb(b)**2 - arb(a)**2))
        for m0 in range(N+1, M+1, CH):
            ms = list(range(m0, min(m0+CH, M+1))); Mm = len(ms)      # chunks [m0, m0+CH) -- no double counting at chunk boundaries
            C = arb_mat(Ns, Mm); Cw = arb_mat(Ns, Mm)
            v2 = [self.vcoef(parity, m) for m in ms] if target == 'M' else None
            lams = [self.lam_x(m, kapmu) for m in ms]
            for j, m in enumerate(ms):
                if dmin is None or float(lams[j].lower()) < float(dmin.lower()): dmin = lams[j]
                wj = 1/lams[j]; JJm = self.JJ(m); m2 = arb(m)**2
                for i, p in enumerate(idx):
                    sg = -1 if (p+m) % 2 else 1
                    if parity == 'odd': val = sg*(p*JJm - m*JJn[i])/(pi*(m2 - arb(p)**2))
                    else:
                        val = sg*(m*JJm - p*JJn[i])/(pi*(m2 - arb(p)**2))
                        if p == 0: val = val/s2
                    C[i, j] = val; Cw[i, j] = val*wj
                if use_xi:
                    eta = arb(0)
                    for mp in xs:
                        eta += self.xi[mp]*(self.Qsec(parity, mp, m) if mp == m else t_entry(mp, m))
                    C[Nn, j] = eta; Cw[Nn, j] = eta*wj
                    if m in self.xi:
                        xim = self.xi[m]
                        for i in range(Ns): wxi[i] = wxi[i] + Cw[i, j]*xim
                        qxi = qxi + xim**2*wj
                        for i in range(Ns): Axi[i] = Axi[i] + C[i, j]*xim
                        if target == 'M':
                            xiv = xiv + xim*v2[j]; xiLv = xiLv + xim*v2[j]*wj
            S = S + Cw*C.transpose()
            if target == 'M':
                for i in range(Ns): wv[i] = wv[i] + sum((Cw[i, j]*v2[j] for j in range(Mm)), arb(0))
                qv = qv + sum((v2[j]**2*lams[j]**-1 for j in range(Mm)), arb(0))
            self._JJ = {k: v for k, v in self._JJ.items() if k <= max(N, self.Mxi) or k > M}
            self._om = {k: v for k, v in self._om.items() if k <= max(N, self.Mxi) or k > M}
            self._theta = {k: v for k, v in self._theta.items() if k <= max(N, self.Mxi) or k > M}
        dlo_far = self.lam_x(M+1, kapmu)
        valid = bool(dmin.lower() > 0) and bool(dlo_far.lower() > 0)
        # ---- far tail (m > M) ----
        P, Q = self.expansion_vectors(parity, idx, JJn)
        Nx = N
        if use_xi:
            # xi row: P_j = sum xi_m (-1)^m m^{2j+1} (odd) etc.; remainder moment (sum |xi_m| m^{2J+2})^2 added
            for j in range(J+1):
                Pj = arb(0); Qj = arb(0)
                for m in xs:
                    sg = -1 if m % 2 else 1
                    if parity == 'odd': Pj += self.xi[m]*sg*arb(m)**(2*j+1); Qj += self.xi[m]*sg*arb(m)**(2*j)*self.JJ(m)
                    else: Pj += self.xi[m]*sg*arb(m)**(2*j); Qj += self.xi[m]*sg*arb(m)**(2*j+1)*self.JJ(m)
                P[j].append(Pj); Q[j].append(Qj)
            Nx = self.Mxi
        JJstar = maxarb(self.JJ_far_bound(), *([abs(x) for x in JJn] + [abs(self.JJ(m)) for m in xs]))
        mom = sum((arb(p)**(4*J+4) for p in idx), arb(0))
        if use_xi: mom += sum((abs(self.xi[m])*arb(m)**(2*J+2) for m in xs), arb(0))**2
        self._rJ = JJstar*mom.sqrt()/pi
        if target == 'M':
            sh = (self.a/2).sinh()
            vscale = 4*(2/self.L).sqrt()*sh*self.L/(2*pi) if parity == 'odd' else 2*(2/self.L).sqrt()*sh*self.L**2/(4*pi**2)
        else: vscale = None
        Wt, Kmid, wK, Er, kv, Erw = self.far_tail(parity, kapmu, P, Q, Nx, vscale)
        Sfar_main = Wt*Kmid*Wt.transpose()/pi**2          # Kmid here already includes the diagonal radius majorant D_rho
        # ---- assemble (basis f_1..f_N [, xi]; xi not normalised: Gram = diag(1,..,1,g_xi)) ----
        gxi = sum((self.xi[m]**2 for m in xs), arb(0)) if use_xi else None
        G = arb_mat(Ns, Ns)
        # A' block
        for i in range(Nn):
            for j in range(Nn): G[i, j] = A[i, j]
        if use_xi:
            for i in range(Nn): G[i, Nn] = Axi[i]; G[Nn, i] = Axi[i]
            G[Nn, Nn] = Axi[Nn]
        # A' in the orthonormalised basis (xi/||xi||), for Ritz upper bounds
        Aprime = arb_mat(Ns, Ns)
        sg = gxi.sqrt() if use_xi else None
        for i in range(Ns):
            for j in range(Ns):
                val = G[i, j]
                if use_xi:
                    if i == Nn: val = val/sg
                    if j == Nn: val = val/sg
                Aprime[i, j] = val
        # S' upper bound: S_M + Sfar_main + Er I ; with xi: S_R = S' - w w^T/q_xi
        for i in range(Ns):
            for j in range(Ns):
                G[i, j] = G[i, j] - S[i, j] - Sfar_main[i, j] - (Er if i == j else 0)
            G[i, i] = G[i, i] - mu*(gxi if (use_xi and i == Nn) else 1)
        if use_xi:
            for i in range(Ns):
                for j in range(Ns): G[i, j] = G[i, j] + wxi[i]*wxi[j]/qxi
        slack = arb(0)
        if target == 'M':
            v1e = list(v1) + ([xiv] if use_xi else [])
            # w_v = wv_M + (1/pi) Wt kv  (kv balls) ; deviation handled with the PSD trick below
            kv_mid = [arb(x.mid()) for x in kv]; kv_w2 = sum((arb(x.rad())**2 for x in kv), arb(0)); kv_w = kv_w2.sqrt()
            Wk = [sum((Wt[i, j]*kv_mid[j] for j in range(2*(J+1))), arb(0))/pi for i in range(Ns)]
            w_mid = [wv[i] + Wk[i] for i in range(Ns)]
            # far tail of q_v: odd: vscale^2 sum gamma^2/(m^2 lam) in [glo^2 B2lo, B2hi]; even: vscale^2 sum gamma^2/(m^4 lam)
            A0, A1, A2, B = self.moment_sums(kapmu, 4*J+4)
            om1 = self.om(M+1); glo = 1/(1 + 1/(4*om1**2))
            kq = 2 if parity == 'odd' else 4
            q_far = vscale**2*ball(glo**2*B[kq].lower(), B[kq].upper())
            q_tot = qv + q_far
            if use_xi:
                w_mid = [w_mid[i] - wxi[i]*xiLv/qxi for i in range(Ns)]
                q_tot = q_tot - xiLv**2/qxi
            q_hi = arb(q_tot.upper()); q_lo = arb(q_tot.lower())
            if parity == 'odd': valid = valid and bool((1 + sigma*q_hi).lower() > 0)
            # G += sigma v1 v1^T - sigma (w v1^T + v1 w^T) - sigma^2 q v1 v1^T + (sigma/(1+sigma q)) z z^T ; z = w + sigma q v1
            v1n2 = sum((x**2 for x in v1e), arb(0)); v1n = v1n2.sqrt()
            zM = [w_mid[i] + sigma*arb(q_tot.mid())*v1e[i] for i in range(Ns)]
            zMn = sum((x**2 for x in zM), arb(0)).sqrt()
            # deviations: dw = (1/pi) Wt dk with ||dk|| <= kv_w  -> dw dw^T <= (kv_w/pi)^2 Wt Wt^T ; dq = q - q_mid, |dq| <= q_rad
            q_rad = arb(q_tot.rad())
            # ||dw|| <= (1/pi) sum_j ||Wt[:, j]|| rad(kv_j) + Erw   (column-wise; the wide components of kv sit in tiny columns of Wt)
            colnorm = [sum((Wt[i, j]**2 for i in range(Ns)), arb(0)).sqrt() for j in range(2*(J+1))]
            eps_w = sum((colnorm[j]*arb(kv[j].rad()) for j in range(2*(J+1))), arb(0))/pi + Erw
            eps_z = eps_w + abs(sigma)*q_rad*v1n
            if parity == 'odd':
                c_hi = (arb(1)/2)/(1 - q_hi/2); c_pos_lo = arb(0); c_neg_hi = c_hi
            else:
                c_pos_lo = (arb(1)/2)/(1 + q_hi/2); c_neg_hi = (arb(1)/2)/(1 + q_lo/2)
            slack = 2*abs(sigma)*eps_w*v1n + sigma**2*q_rad*v1n2 + c_neg_hi*(2*zMn*eps_z + eps_z**2)
            for i in range(Ns):
                for j in range(Ns):
                    val = G[i, j] + sigma*v1e[i]*v1e[j] - sigma*(w_mid[i]*v1e[j] + v1e[i]*w_mid[j]) - sigma**2*arb(q_tot.mid())*v1e[i]*v1e[j]
                    if parity == 'odd': val = val - c_hi*zM[i]*zM[j]
                    else: val = val + c_pos_lo*zM[i]*zM[j]
                    if i == j: val = val - slack
                    G[i, j] = val
            v1o = list(v1) + ([xiv/sg] if use_xi else [])      # <., v> in the orthonormalised basis
            for i in range(Ns):
                for j in range(Ns): Aprime[i, j] = Aprime[i, j] + sigma*v1o[i]*v1o[j]
        info = dict(valid=valid, dmin=dmin, kappa=kap, Er=Er, Erw=Erw, wK=wK, slack=slack, Ns=Ns, Aprime=Aprime, gxi=gxi,
                    S_exact=S, Sfar=Sfar_main, A=A, wv=wv, qv=qv, Wt=Wt, Kmid=Kmid, kv=kv,
                    w_mid=(w_mid if target == 'M' else None), q_tot=(q_tot if target == 'M' else None))
        return G, info

    @staticmethod
    def ritz_from_components(comps, k):
        """comps: Gershgorin components (lo, hi, count) of a symmetric ball matrix; returns an upper bound for its k-th
           smallest eigenvalue (components are disjoint; the first c_1 eigenvalues lie in component 1, etc.)."""
        comps = sorted(comps, key=lambda t: t[0]); tot = 0
        for (l, h, c) in comps:
            tot += c
            if tot >= k: return h
        return None

    def certify2(self, parity, target, k, mu, t_norm):
        G, info = self.schur2(parity, target, mu, t_norm)
        if not info['valid']:
            info['reason'] = 'complement not certified positive'; return False, info
        nneg, ncert, comps = self.count_negative_upper(G)
        info.update(nneg_upper=nneg, nneg_certain=ncert, comps=comps)
        # Ritz upper bound (Rayleigh-Ritz on E_N (+ span xi)): lambda_k(target) <= lambda_k(A' orthonormalised)
        compsA = fx_arb.eig_intervals(info['Aprime'])
        info['ritz_upper'] = self.ritz_from_components(compsA, k)
        return (nneg <= k-1), info

    # ---------- Rayleigh-Ritz upper bound on E_N (+ span xi), no Schur complement ----------
    def ritz_aug(self, parity, target, k):
        """lambda_k(target) <= lambda_k(A'), A' = matrix of the target operator on E_N (+ span xi), orthonormal basis.
           Returns (upper, comps, Aprime)."""
        pi = self.pi
        idx = list(range(1, self.N+1)) if parity == 'odd' else list(range(0, self.N+1))
        Nn = len(idx); use_xi = self.xi is not None
        xs = sorted(self.xi.keys()) if use_xi else []
        Ns = Nn + (1 if use_xi else 0)
        A, _ = self.A_block(parity, 'QW0')
        Ap = arb_mat(Ns, Ns)
        for i in range(Nn):
            for j in range(Nn): Ap[i, j] = A[i, j]
        if use_xi:
            gxi = sum((self.xi[m]**2 for m in xs), arb(0)); sg = gxi.sqrt()
            for i, p in enumerate(idx):
                s = sum((self.Qsec(parity, p, m)*self.xi[m] for m in xs), arb(0))
                Ap[i, Nn] = s/sg; Ap[Nn, i] = s/sg
            s = arb(0)
            for a_, m in enumerate(xs):
                xm = self.xi[m]
                s += self.Qsec(parity, m, m)*xm*xm
                for mp in xs[a_+1:]:
                    s += 2*self.Qsec(parity, m, mp)*xm*self.xi[mp]
            Ap[Nn, Nn] = s/gxi
        if target == 'M':
            sigma = arb(-1)/2 if parity == 'odd' else arb(1)/2
            v1 = [self.vcoef(parity, p) for p in idx]
            if use_xi: v1.append(sum((self.xi[m]*self.vcoef(parity, m) for m in xs), arb(0))/sg)
            for i in range(Ns):
                for j in range(Ns): Ap[i, j] = Ap[i, j] + sigma*v1[i]*v1[j]
        comps = fx_arb.eig_intervals(Ap)
        return self.ritz_from_components(comps, k), comps, Ap
