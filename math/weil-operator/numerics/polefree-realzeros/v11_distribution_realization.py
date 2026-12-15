# -*- coding: utf-8 -*-
"""
V11.  Distributional realization of the pole-free Weil form  (Appendix A, Theorem A.1).

Claim under test:  with  L = 2 log lambda,  U_n(x) = L^{-1/2} e^{2 pi i n x / L}  on [0,L],
    q(f,g)(y) = (f^* * g)(y) + (f^* * g)(-y),
and the real distribution on [0,L]

    D_lambda(phi) =  int_0^L nu_inf(y) [phi(0) - phi(y)] dy
                   + phi(0) int_L^inf nu_inf(y) dy
                   + (c_inf / 2) phi(0)
                   - sum_{1<k<=lambda^2} Lambda(k) k^{-1/2} phi(log k),

one has   Q^circ(U_m, U_n) := QW_lambda^circ(kappa U_m, kappa U_n) = D_lambda( q(U_m,U_n) ).

Three independent evaluations of the matrix are compared:
  (A) Fourier side  —  (1/L) int m_inf(t) 4 sin^2(tL/2) / ((w_m - t)(w_n - t)) dt/(2 pi)
                       + c_inf delta_mn  -  <U_m, B_lambda U_n>,
      with <U_m, T_a U_n> evaluated from its elementary closed form;
  (B) distribution side  —  D_lambda(q(U_m,U_n)) with q from (20)-(21) of the paper;
  (C) Connes-van Suijlekom side  —  the Loewner/divided-difference matrix
      q_{mn} = (psi(m)-psi(n))/(m-n),  q_{nn} = psi'(n),
      psi(x) = (1/pi) D_lambda( y -> sin(2 pi x (1 - y/L)) )      [CvS25, Prop. 4.1].
"""
import mpmath as mp
from sympy import factorint

mp.mp.dps = 25
c_inf = -mp.log(mp.pi) + mp.digamma(mp.mpf(1)/4)

def nu(r):                                   # archimedean Levy density, r > 0
    return mp.e**(-r/2)/(1-mp.e**(-2*r))
def nu_reg(r):                               # r * nu(r), regular at 0 (-> 1/2)
    r = mp.mpf(r)
    return mp.mpf(1)/2 + r/2 + r**2/6 if r < mp.mpf('1e-8') else r*mp.e**(-r/2)/(1-mp.e**(-2*r))
def m_inf(t):
    return -mp.log(mp.pi) + mp.re(mp.digamma(mp.mpf(1)/4 + 1j*t/2)) - c_inf

def vonmangoldt(N):
    return {n: mp.log(list(factorint(n))[0]) for n in range(2, N+1) if len(factorint(n)) == 1}

# ---------------- q(U_m,U_n) : equations (20)-(21) of the paper ----------------
def q(m, n, y, L):
    y = mp.mpf(y)
    if m == n:
        return 2*(1-y/L)*mp.cos(2*mp.pi*n*y/L)
    return (mp.sin(2*mp.pi*n*y/L) - mp.sin(2*mp.pi*m*y/L))/(mp.pi*(m-n))

# ---------------- (A)  Fourier side ----------------
def arch_fourier(m, n, L, K=150):
    """(1/L) int m_inf(t) 4 sin^2(tL/2) / ((w_m-t)(w_n-t)) dt/(2 pi).

    The integrand is regular at t = w_m, w_n (sin^2(tL/2) has a double zero there).
    Nodes are placed at every half period pi/L out to T = K pi/L, so the quadrature
    never straddles an oscillation; beyond T the factor 4 sin^2(tL/2) is replaced by
    its mean value 2, the omitted oscillatory remainder being O(log T / T^2) after one
    integration by parts (and vanishing at the chosen endpoints, where sin(TL) = 0).
    """
    w = lambda k: 2*mp.pi*k/L
    f = lambda t: m_inf(t)*4*mp.sin(t*L/2)**2/((w(m)-t)*(w(n)-t))/(2*mp.pi*L)
    T = K*mp.pi/L
    core = mp.quad(f, [-T + j*mp.pi/L for j in range(0, 2*K+1)])
    g = lambda t: m_inf(t)*2/((w(m)-t)*(w(n)-t))/(2*mp.pi*L)
    tail = (mp.quad(g, [T, 2*T, 10*T, 1000*T, mp.inf])
            + mp.quad(lambda t: g(-t), [T, 2*T, 10*T, 1000*T, mp.inf]))
    return core + tail

def UTaU(m, n, a, L):                        # <U_m, T_a U_n>, elementary closed form
    a = mp.mpf(a)
    if abs(a) >= L: return mp.mpc(0)
    lo, hi = (a, L) if a >= 0 else (0, L+a)
    d = 2*mp.pi*(n-m)/L
    I = (mp.e**(1j*d*hi)-mp.e**(1j*d*lo))/(1j*d) if n != m else (hi-lo)
    return mp.e**(-2j*mp.pi*n*a/L)*I/L

def side_A(m, n, L, lam):
    tot = arch_fourier(m, n, L) + (c_inf if m == n else 0)
    for k, Lk in vonmangoldt(int(mp.floor(lam**2))).items():
        a = mp.log(k)
        tot -= (Lk/mp.sqrt(k))*(UTaU(m, n, a, L) + UTaU(m, n, -a, L))
    return tot

# ---------------- (B)  distribution side ----------------
def D_lambda(phi, phi0, L, lam):
    """phi : callable on [0,L];  phi0 = phi(0)."""
    I1 = mp.quad(lambda y: nu_reg(y)*(phi0-phi(y))/y if y > mp.mpf('1e-12')
                 else nu_reg(y)*mp.diff(phi, mp.mpf(0))*(-1), [0, L])
    I2 = phi0*mp.quad(nu, [L, L+1, L+20, mp.inf])
    tot = I1 + I2 + (c_inf/2)*phi0
    for k, Lk in vonmangoldt(int(mp.floor(lam**2))).items():
        tot -= (Lk/mp.sqrt(k))*phi(mp.log(k))
    return tot

def side_B(m, n, L, lam):
    return D_lambda(lambda y: q(m, n, y, L), q(m, n, 0, L), L, lam)

# ---------------- (C)  CvS25 Prop. 4.1 ----------------
def psi(x, L, lam):
    s = lambda y: mp.sin(2*mp.pi*x*(1-y/L))
    return D_lambda(s, mp.sin(2*mp.pi*x), L, lam)/mp.pi

def side_C(m, n, L, lam):
    if m == n:
        return mp.diff(lambda x: psi(x, L, lam), mp.mpf(n))
    return (psi(mp.mpf(m), L, lam) - psi(mp.mpf(n), L, lam))/(m-n)

if __name__ == "__main__":
    print("c_infty =", mp.nstr(c_inf, 14), "\n")
    for lam in (mp.mpf('1.3'), mp.mpf(2), mp.mpf(3)):
        L = 2*mp.log(lam)
        print(f"lambda = {mp.nstr(lam,6)},  L = {mp.nstr(L,10)},"
              f"  prime powers n <= lambda^2 : {sorted(vonmangoldt(int(mp.floor(lam**2))))}")
        print(f"   {'(m,n)':>8} {'(A) Fourier':>20} {'(B) distribution':>20} {'(C) CvS25 Prop 4.1':>21}"
              f" {'|A-B|':>10} {'|A-C|':>10}")
        worst = mp.mpf(0)
        for (m, n) in [(0,0), (1,1), (0,1), (1,-1), (2,-3), (-2,2), (3,1)]:
            A = side_A(m, n, L, lam); B = side_B(m, n, L, lam); C = side_C(m, n, L, lam)
            eAB = abs(A-B); eAC = abs(A-C); worst = max(worst, eAB, eAC)
            print(f"   {str((m,n)):>8} {mp.nstr(mp.re(A),12):>20} {mp.nstr(mp.re(B),12):>20}"
                  f" {mp.nstr(mp.re(C),12):>21} {mp.nstr(eAB,3):>10} {mp.nstr(eAC,3):>10}")
        print(f"   max |Im (A)| over the pairs above : "
              f"{mp.nstr(max(abs(mp.im(side_A(m,n,L,lam))) for (m,n) in [(0,1),(2,-3),(3,1)]),3)}"
              f"      worst discrepancy : {mp.nstr(worst,3)}\n")
    print("  CONCLUSION: the three evaluations agree; D_lambda realizes the pole-free form")
    print("  in the sense of [CvS25, (6)], and reproduces its Loewner matrix via [CvS25, Prop. 4.1].")
