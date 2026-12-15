# route-a/legacy/attempts/finite/moment-certificates--engine-m.py (scratch name m2_engine.py) -- round 10, 2026-09-18. Engine M: rigorous moments m0, m1, m2 (256-bit balls); Theorems 1-3, 6, Prop 5 of round 10.
# -*- coding: utf-8 -*-
"""m2_engine.py -- Stage 3 (round 10) rigorous moment engine (engine "M", ball arithmetic via python-flint).

   Objects (I = [-a,a], L = 2a = log lam^2, N(x) = 2 sinh(x/2), tilde N = zero extension):
     W(u)    = artanh(e^{-u/2}) + arctan(e^{-u/2})                    (u > 0)   [Thm 35(a)]
     Phi1(u) = -log((Z+1)/2) + log((Z^2+1)/2)/2 + arctan Z - pi/4,  Z = e^{u/2}
     Phi2(u) =  log((Z+1)/2) + log((Z^2+1)/2)/2 - arctan Z + pi/4
     h(x) = (QW0 N)(x) = N(x)[W(a-x)+W(a+x)] + e^{x/2}[Phi1(a+x)-Phi2(a-x)] - e^{-x/2}[Phi1(a-x)-Phi2(a+x)]
            - sum_j c_j [tilde N(x+l_j) + tilde N(x-l_j)] - C0 N(x)                     (Theorem 1 of round 10)
     m0 = ||N||^2 = 4(sinh a - a),  m1 = <N, QW0 N> (dilogarithm closed form, Theorem 3),  m2 = ||QW0 N||^2 = 2 int_0^a h^2.
   m2 is computed as a rigorous 1-D integral: the interval [0,a] is split at the atom breakpoints |a - l_j| (where h is
   only piecewise analytic) and geometrically towards the endpoint x = a (log singularity of h); the last sliver
   [a - 2^{-K}, a] is bounded analytically (Lemma T below).  Every number is an arb ball; nothing is float."""
import sys, json, time
from flint import arb, acb, ctx

def primes_upto(n):
    s = [True]*(n+1); s[0:2] = [False, False]
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = [False]*len(s[i*i::i])
    return [i for i in range(n+1) if s[i]]

def atoms_arb(lam2):
    """(l_j, c_j) = (log n, Lambda(n)/sqrt n) for prime powers 1 < n < lam2 (strict: the boundary atom n = lam2 acts as zero)."""
    out = []
    for p in primes_upto(int(lam2)+2):
        k = p
        while k < lam2*(1 - 1e-12):
            out.append((arb(k).log(), arb(p).log()/arb(k).sqrt(), k)); k *= p
    return sorted(out, key=lambda t: t[2])

class MomentEngine:
    def __init__(self, lam2, prec=256, atoms=None):
        self.prec = prec; ctx.prec = prec
        self.lam2 = lam2
        self.L = arb(lam2).log(); self.a = self.L/2
        self.atoms = atoms_arb(lam2) if atoms is None else [(arb(l), arb(c), None) for l, c in atoms]
        self.C0 = -(arb(1)/4).digamma() + arb.pi().log()
        self.Clam = self.C0 + 2*sum((c for _, c, _ in self.atoms), arb(0))
        self.m0 = 4*(self.a.sinh() - self.a)
        self.Na = 2*(self.a/2).sinh()
    # ---- elementary pieces (acb, analytic-flag aware) ----
    @staticmethod
    def _log(z, an): return z.log(analytic=an)
    def W(self, u, an=False):
        q = (-u/2).exp()
        artanh = (self._log(1+q, an) - self._log(1-q, an))/2
        atan = (self._log(1+acb(0, 1)*q, an) - self._log(1-acb(0, 1)*q, an))/(2*acb(0, 1))
        return artanh + atan
    def Phi(self, u, which, an=False):
        Z = (u/2).exp(); I = acb(0, 1)
        l1 = self._log((Z+1)/2, an); l2 = self._log((Z*Z+1)/2, an)/2
        at = (self._log(1+I*Z, an) - self._log(1-I*Z, an))/(2*I)
        if which == 1: return -l1 + l2 + at - acb.pi()/4
        return l1 + l2 - at + acb.pi()/4
    def N(self, x): return 2*(x/2).sinh()
    def h(self, x, inside_plus, inside_minus, an=False):
        """(QW0 N)(x) on a piece where tilde N(x + l_j) is 'inside' iff inside_plus[j] (and likewise minus)."""
        a = acb(self.a)
        val = self.N(x)*(self.W(a-x, an) + self.W(a+x, an)) \
            + (x/2).exp()*(self.Phi(a+x, 1, an) - self.Phi(a-x, 2, an)) \
            - (-x/2).exp()*(self.Phi(a-x, 1, an) - self.Phi(a+x, 2, an)) \
            - acb(self.C0)*self.N(x)
        for j, (l, c, _) in enumerate(self.atoms):
            if inside_plus[j]: val -= acb(c)*self.N(x + acb(l))
            if inside_minus[j]: val -= acb(c)*self.N(x - acb(l))
        return val
    def h_real(self, x):
        """h at a real ball x in (0,a) not at a breakpoint (flags from the midpoint)."""
        xm = x.mid() if hasattr(x, 'mid') else arb(x)
        ip = [bool(xm + l < self.a) for l, _, _ in self.atoms]; im = [bool(xm - l > -self.a) for l, _, _ in self.atoms]
        return self.h(acb(x), ip, im, False).real
    # ---- breakpoints on [0,a] ----
    def breakpoints(self):
        pts = [arb(0)]
        for l, _, _ in self.atoms:
            b = abs(self.a - l)
            if bool(b > 0) and bool(b < self.a): pts.append(b)
        pts.append(self.a)
        pts = sorted(pts, key=lambda t: float(t.mid()))
        return pts
    # ---- rigorous integrals ----
    def _integrate(self, f, p, q, rel_tol=None, abs_tol=None):
        ctx.prec = self.prec
        return acb.integral(f, p, q, rel_tol=rel_tol or arb(2)**(-(self.prec-40)), abs_tol=abs_tol or arb(2)**(-(self.prec-20)),
                            depth_limit=4000, eval_limit=4_000_000)
    def m2(self, K=110, verbose=False):
        """m2 = ||QW0 N||^2 = 2 int_0^a h^2 as an arb ball.  Geometric splitting towards x = a plus Lemma T tail."""
        ctx.prec = self.prec
        a = self.a; pts = self.breakpoints(); total = arb(0); t0 = time.time()
        pieces = []
        for i in range(len(pts)-1):
            p, q = pts[i], pts[i+1]
            if i < len(pts)-2:
                pieces.append((p, q))
            else:
                # last piece [p, a): geometric towards a: [p, a - d], then [a - d/2^k, a - d/2^{k+1}], k = 0..K-1
                d = (a - p)/2
                pieces.append((p, a - d))
                for k in range(K):
                    pieces.append((a - d/arb(2)**k, a - d/arb(2)**(k+1)))
                last = a - d/arb(2)**K
        for (p, q) in pieces:
            xm = (p+q)/2
            ip = [bool(xm + l < a) for l, _, _ in self.atoms]; im = [bool(xm - l > -a) for l, _, _ in self.atoms]
            f = lambda x, an, ip=ip, im=im: self.h(x, ip, im, an)**2
            val = self._integrate(f, p, q)
            assert bool(abs(val.imag) < arb(2)**(-(self.prec-60))), "non-real integral"
            total += val.real
        tail = self.tail_bound(last)
        if verbose: print(f"  m2: {len(pieces)} pieces, tail sliver width {float((a-last).mid()):.3e}, tail bound {float(tail.upper()):.3e} [{time.time()-t0:.1f}s]")
        return 2*(total + self._halfball(tail))
    @staticmethod
    def _halfball(t):
        """[0, t] as an arb ball."""
        u = t.upper(); return arb(u/2, u/2)
    def tail_bound(self, last):
        """Lemma T: for x in [last, a), |h(x)| <= B0 + (N(a)/2) log(1/(a-x)); hence int_last^a h^2 <= explicit bound."""
        a, Na = self.a, self.Na; delta = a - last
        csum = sum((c for _, c, _ in self.atoms), arb(0))
        B0 = Na*(arb(8).log()/2 + arb.pi()/4 + self.W(acb(a)).real + 4*csum + self.Clam) + 8*a*(a/2).exp()
        beta = Na/2; S = -delta.log()
        # int_S^inf (B0 + beta s)^2 e^{-s} ds = e^{-S}[(B0+beta S)^2 + 2 beta (B0 + beta S) + 2 beta^2]
        return (-S).exp()*((B0 + beta*S)**2 + 2*beta*(B0 + beta*S) + 2*beta**2)
    # ---- m1: dilogarithm closed form (Theorem 3) and the integral <N, h> (consistency) ----
    def m1_closed(self):
        ctx.prec = self.prec
        a, m0 = self.a, self.m0
        def F(Z):
            Z = acb(Z)
            return (-m0*(Z+1).log() + m0*Z.atan() + 2*a.cosh()*(Z*Z+1).log() + 2*(1-Z).polylog(2)
                    - 2*Z.log()*(1+Z).log() - 2*(-Z).polylog(2)).real
        I_arch = F(a.exp()) - F(arb(1))
        W2a = self.W(acb(2*a)).real
        E = 2*I_arch + 2*m0*W2a
        for l, c, _ in self.atoms:
            GN = 4*(a - l/2).sinh() - 2*(2*a - l)*(l/2).cosh()
            E += 2*c*(m0 - GN)
        return E - self.Clam*m0
    def m1_integral(self):
        """<N, h> = 2 int_0^a N h (log-singular at a, integrable; geometric splitting + crude tail)."""
        ctx.prec = self.prec
        a = self.a; pts = self.breakpoints(); total = arb(0); K = 100
        pieces = []
        for i in range(len(pts)-1):
            p, q = pts[i], pts[i+1]
            if i < len(pts)-2: pieces.append((p, q))
            else:
                d = (a-p)/2; pieces.append((p, a-d))
                for k in range(K): pieces.append((a - d/arb(2)**k, a - d/arb(2)**(k+1)))
                last = a - d/arb(2)**K
        for (p, q) in pieces:
            xm = (p+q)/2
            ip = [bool(xm + l < a) for l, _, _ in self.atoms]; im = [bool(xm - l > -a) for l, _, _ in self.atoms]
            f = lambda x, an, ip=ip, im=im: self.N(x)*self.h(x, ip, im, an)
            total += self._integrate(f, p, q).real
        delta = a - last; S = -delta.log(); Na = self.Na
        B0 = Na*(arb(8).log()/2 + arb.pi()/4 + self.W(acb(a)).real + 4*sum((c for _, c, _ in self.atoms), arb(0)) + self.Clam) + 8*a*(a/2).exp()
        tail = Na*(-S).exp()*(B0 + Na/2*S + Na/2)   # int_S^inf (B0 + beta s) e^{-s} ds = e^{-S}(B0 + beta S + beta), times |N| <= Na
        return 2*(total + arb(tail.upper()/2, tail.upper()/2))

    # ---- Stage 3 / P3.3: polynomial structure of m2 in the atom weights (Theorem 6) ----
    def h_arch(self, x, an=False):
        """atom-free part A0 N = (A_arch tilde N) - C0 N (the archimedean operator applied to N)."""
        return self.h(x, [False]*len(self.atoms), [False]*len(self.atoms), an)
    def _int_pieces(self, f, p, q, K=110, tail=None, singular_end=True):
        """rigorous int_p^q f, f analytic on (p,q); with singular_end (q = a, log singularity), geometric splitting + tail bound [0,tail]."""
        ctx.prec = self.prec; a = self.a
        if not singular_end:
            return self._integrate(f, p, q).real
        d = (a - p)/2; total = self._integrate(f, p, a - d).real
        for k in range(K):
            total += self._integrate(f, a - d/arb(2)**k, a - d/arb(2)**(k+1)).real
        last = a - d/arb(2)**K
        return total + self._halfball(tail(last))
    def m2_decomposition(self):
        """m2 = Q0 - 2 sum_n c_n Q1_n + sum_{n,n'} c_n c_n' Q2_{nn'},   Q0 = ||A0 N||^2,  Q1_n = <A0 N, S_n N>,  Q2_{nn'} = <S_n N, S_n' N>,
           S_n v = tilde v(.+l_n) + tilde v(.-l_n) restricted to I.  All three are prime-weight-free ('archimedean') integrals."""
        ctx.prec = self.prec; a = self.a; Na = self.Na
        two = arb(2)
        # Q0 = 2 int_0^a h_arch^2  (h_arch odd; log singularity at a, Lemma T with zero atoms)
        B0 = Na*(arb(8).log()/2 + arb.pi()/4 + self.W(acb(a)).real + self.C0) + 8*a*(a/2).exp()
        beta = Na/2
        def tail_sq(last):
            S = -(a - last).log(); return (-S).exp()*((B0 + beta*S)**2 + 2*beta*(B0 + beta*S) + 2*beta**2)
        def tail_lin(last):
            S = -(a - last).log(); return Na*(-S).exp()*(B0 + beta*S + beta)
        Q0 = 2*self._int_pieces(lambda x, an: self.h_arch(x, an)**2, arb(0), a, tail=tail_sq)
        # Q1_n = <h_arch, S_n N> = 2 int_{l-a}^{a} h_arch(x) N(x-l) dx   (oddness; support of tilde N(.-l) on I is [l-a, a])
        Q1 = []
        for l, c, _ in self.atoms:
            p = l - a
            f = lambda x, an, l=l: self.h_arch(x, an)*self.N(x - acb(l))
            if bool(p < 0):   # l < a: [l-a, a] = [l-a, 0] U [0, a]; on [l-a,0] no singularity
                val = self._integrate(f, p, arb(0)).real + self._int_pieces(f, arb(0), a, tail=tail_lin)
            else:
                val = self._int_pieces(f, p, a, tail=tail_lin)
            Q1.append(2*val)
        # Q2_{nn'} = int_I (tilde N(x+l) + tilde N(x-l))(tilde N(x+l') + tilde N(x-l')) dx  (elementary; piecewise analytic)
        n = len(self.atoms); Q2 = [[arb(0)]*n for _ in range(n)]
        for i, (li, _, _) in enumerate(self.atoms):
            for j, (lj, _, _) in enumerate(self.atoms):
                af = float(a.mid())
                cand = [-a, a] + [t for t in (a-li, li-a, a-lj, lj-a) if -af < float(t.mid()) < af]
                cand = sorted(cand, key=lambda t: float(t.mid()))
                bps = [cand[0]]                       # exact (ball) breakpoints; drop duplicates (same midpoint)
                for t in cand[1:]:
                    if float(t.mid()) != float(bps[-1].mid()): bps.append(t)
                val = arb(0)
                for k in range(len(bps)-1):
                    p, q = bps[k], bps[k+1]; xm = (p+q)/2
                    fp_i = bool(xm + li < a) and bool(xm + li > -a); fm_i = bool(xm - li > -a) and bool(xm - li < a)
                    fp_j = bool(xm + lj < a) and bool(xm + lj > -a); fm_j = bool(xm - lj > -a) and bool(xm - lj < a)
                    def g(x, an, li=li, lj=lj, fp_i=fp_i, fm_i=fm_i, fp_j=fp_j, fm_j=fm_j):
                        u = (self.N(x + acb(li)) if fp_i else 0) + (self.N(x - acb(li)) if fm_i else 0)
                        v = (self.N(x + acb(lj)) if fp_j else 0) + (self.N(x - acb(lj)) if fm_j else 0)
                        return acb(u)*acb(v)
                    val += self._integrate(g, p, q).real
                Q2[i][j] = val
        m2 = Q0
        for i, (_, ci, _) in enumerate(self.atoms):
            m2 -= 2*ci*Q1[i]
            for j, (_, cj, _) in enumerate(self.atoms): m2 += ci*cj*Q2[i][j]
        return Q0, Q1, Q2, m2
    def endpoint_constant(self):
        """Proposition 5: h(x) - (N(a)/2) log(1/(a-x)) -> h0 as x -> a-, with
           h0 = N(a)[log 2 + pi/4 + W(2a) - C0] + e^{a/2} Phi1(2a) + e^{-a/2} Phi2(2a) - sum_j c_j N(a - l_j)."""
        ctx.prec = self.prec; a = self.a; Na = self.Na
        h0 = Na*(arb(2).log() + arb.pi()/4 + self.W(acb(2*a)).real - self.C0) + (a/2).exp()*self.Phi(acb(2*a), 1).real + (-a/2).exp()*self.Phi(acb(2*a), 2).real
        for l, c, _ in self.atoms: h0 -= c*self.N(arb(a - l))
        return h0
    def m1_decomposition(self):
        """m1 = E_arch(N) - C0 m0 - 2 sum_n c_n G_N(l_n)  (linear in the weights; Theorem 3)."""
        ctx.prec = self.prec; a, m0 = self.a, self.m0
        def F(Z):
            Z = acb(Z)
            return (-m0*(Z+1).log() + m0*Z.atan() + 2*a.cosh()*(Z*Z+1).log() + 2*(1-Z).polylog(2)
                    - 2*Z.log()*(1+Z).log() - 2*(-Z).polylog(2)).real
        Earch = 2*(F(a.exp()) - F(arb(1))) + 2*m0*self.W(acb(2*a)).real
        GN = [4*(a - l/2).sinh() - 2*(2*a - l)*(l/2).cosh() for l, _, _ in self.atoms]
        return Earch, GN, Earch - self.C0*m0 - 2*sum((c*g for (_, c, _), g in zip(self.atoms, GN)), arb(0))

def fmt(b, d=25): return b.str(d, radius=True)

if __name__ == '__main__':
    lam2 = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
    prec = int(sys.argv[2]) if len(sys.argv) > 2 else 256
    t0 = time.time()
    E = MomentEngine(lam2, prec)
    print(f"lam2={lam2} prec={prec} atoms={[(float(l), float(c), n) for l, c, n in E.atoms]}")
    print("m0 =", fmt(E.m0)); m1c = E.m1_closed(); print("m1 (closed, dilog) =", fmt(m1c), f"[{time.time()-t0:.1f}s]")
    m1i = E.m1_integral(); print("m1 (<N,h> integral) =", fmt(m1i), f"[{time.time()-t0:.1f}s]")
    print("  m1 difference ball:", fmt(m1c - m1i, 5))
    m2 = E.m2(verbose=True); print("m2 =", fmt(m2), f"[{time.time()-t0:.1f}s]")
    print(json.dumps(dict(lam2=lam2, prec=prec, m0=[str(E.m0.lower()), str(E.m0.upper())], m1=[str(m1c.lower()), str(m1c.upper())],
                          m2=[str(m2.lower()), str(m2.upper())], m1_integral=[str(m1i.lower()), str(m1i.upper())])))
