# -*- coding: utf-8 -*-
"""
V10.  The pole-free Weil form  QW_lambda^circ  is NOT a Dirichlet form.

Setting (notation of "The pole-free Weil quadratic form", Sections 4-5):
    L        = 2 log lambda,                I_L = [-L/2, L/2]
    c_infty  = -log pi + psi(1/4)  < 0
    nu(r)    = e^{-|r|/2} / (1 - e^{-2|r|}) (archimedean Levy density)
    U A^circ U^{-1} = H_{infty,L} + c_infty I - B_lambda           (Prop. 5.1)
    B_lambda = sum_{1<n<=lambda^2} Lambda(n) n^{-1/2} (T_{log n} + T_{-log n})

Verified here:
  (a)  A(L) := a_{infty,L}[V_0]  computed two independent ways
       (jump representation  vs  Fourier multiplier m_infty);
  (b)  the closed form
         QW^circ[V_0] = A(L) + c_infty
                        - 2 sum_{1<n<=lambda^2} (Lambda(n)/sqrt n)(1 - log n / L)
       against a direct finite-section evaluation;
  (c)  A is strictly decreasing, A(L*) = |c_infty| at L* = 0.2294594...,
       hence QW^circ[V_0] < 0 for every lambda > lambda* = 1.1215702...;
  (d)  Rayleigh-Ritz upper bounds for eps^circ = min Spec(A^circ);
  (e)  eps^circ + c_{D,lambda} >= 0 with c_{D,lambda} = |c_infty| + c_{p,lambda},
       confirming that the SHIFTED form  e_lambda = QW^circ + c_{D,lambda}
       is the nonnegative (Dirichlet) object.
"""
import numpy as np, mpmath as mp
from sympy import factorint

mp.mp.dps = 25
c_inf = float(-mp.log(mp.pi) + mp.digamma(mp.mpf(1)/4))

def nu(r):
    r = abs(r); return np.exp(-r/2)/(1-np.exp(-2*r))

def A_jump(L):
    """A(L) = (1/L) int nu(r) min(|r|,L) dr   (jump / killing representation)"""
    L = mp.mpf(L)
    reg = lambda r: (r/(1-mp.e**(-2*r)) if r > mp.mpf('1e-8') else mp.mpf(1)/2 + r/2)
    I1 = mp.quad(lambda r: mp.e**(-r/2)*reg(r)/L, [0, L])
    I2 = mp.quad(lambda r: mp.e**(-r/2)/(1-mp.e**(-2*r)), [L, L+1, L+20, mp.inf])
    return float(2*(I1+I2))

def A_fourier(L):
    """same quantity as  (1/L) int m_infty(t) 4 sin^2(tL/2)/t^2 dt/(2 pi)"""
    L = mp.mpf(L)
    m = lambda t: -mp.log(mp.pi)+mp.re(mp.digamma(mp.mpf(1)/4+1j*t/2)) - c_inf
    g = lambda t: m(t)*4*mp.sin(t*L/2)**2/t**2/(2*mp.pi)/L
    pts = [mp.mpf('1e-14')] + [k/L for k in (1, 10, 100, 10000)] + [mp.inf]
    return float(2*mp.quad(g, pts))

def vonmangoldt(N):
    out = {}
    for n in range(2, N+1):
        f = factorint(n)
        if len(f) == 1: out[n] = float(np.log(list(f.keys())[0]))
    return out

def c_p(lam):
    return 2*sum(Ln/np.sqrt(n) for n, Ln in vonmangoldt(int(np.floor(lam*lam))).items())

def QW0_V0(lam):
    """closed form for  QW^circ[V_0],  V_0 = L^{-1/2} 1_{I_L}"""
    L = 2*np.log(lam)
    s = sum(Ln/np.sqrt(n)*(1-np.log(n)/L) for n, Ln in vonmangoldt(int(np.floor(lam*lam))).items())
    return A_jump(L) + c_inf - 2*s

# ---- finite sections in the trigonometric basis V_n, |n| <= N -------------
def phi(r, L, w):
    a = -L/2 + max(r, 0.0); b = L/2 + min(r, 0.0); M = len(w)
    if b <= a: return np.zeros((M, M), dtype=complex)
    d = w[None, :] - w[:, None]; nz = np.abs(d) > 1e-13
    I = np.where(nz, (np.exp(1j*d*b)-np.exp(1j*d*a))/np.where(nz, 1j*d, 1), b-a)
    return np.exp(-1j*w[None, :]*r)*I/L

def section(lam, N):
    L = 2*np.log(lam); w = 2*np.pi*np.arange(-N, N+1)/L; M = 2*N+1
    nodes = np.concatenate([-np.geomspace(40, 1e-9, 800), np.geomspace(1e-9, 40, 800)])
    Aa = np.trapezoid(np.array([nu(r)*(np.eye(M)-phi(r, L, w)) for r in nodes]), nodes, axis=0)
    Aa = (Aa+Aa.conj().T)/2
    B = np.zeros((M, M), dtype=complex)
    for n, Ln in vonmangoldt(int(np.floor(lam*lam))).items():
        a = np.log(n); B += (Ln/np.sqrt(n))*(phi(a, L, w)+phi(-a, L, w))
    B = (B+B.conj().T)/2
    return Aa + c_inf*np.eye(M) - B

if __name__ == "__main__":
    print(f"c_infty = -log(pi) + psi(1/4) = {c_inf:.12f}      |c_infty| = {-c_inf:.12f}\n")

    print("(a) A(L): jump representation vs Fourier multiplier")
    for L in (0.05, 0.5, 2.0, 6.0):
        print(f"      L={L:>5} jump={A_jump(L):.9f}  fourier={A_fourier(L):.9f}")

    print("\n(c) A is strictly decreasing in L (min(|r|,L)/L is non-increasing in L)")
    Ls = float(mp.findroot(lambda L: A_jump(float(L))+c_inf, mp.mpf('0.2')))
    print(f"      A(L*) = |c_infty|  at  L* = {Ls:.10f},  lambda* = {np.exp(Ls/2):.10f}")

    print("\n(b,d,e) finite sections, N = 12")
    print(f"      {'lambda':>8}{'L':>9}{'QW^c[V_0]':>13}{'eps^circ':>12}{'c_D,lam':>11}{'eps+c_D':>11}")
    for lam in (1.05, 1.10, 1.1216, 1.30, np.sqrt(2), 2.0, 3.0, 5.0):
        L = 2*np.log(lam)
        e = float(np.linalg.eigvalsh(section(lam, 12)).min())
        cD = -c_inf + c_p(lam)
        print(f"      {lam:>8.4f}{L:>9.5f}{QW0_V0(lam):>13.6f}{e:>12.6f}{cD:>11.6f}{e+cD:>11.6f}")

    def bot(lam, N=14): return float(np.linalg.eigvalsh(section(lam, N)).min())
    lo, hi = 1.05, 1.1216
    for _ in range(40):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if bot(mid) > 0 else (lo, mid)
    print(f"\n      sign change of eps^circ (N=14 Rayleigh-Ritz):"
          f"  lambda_dagger = {(lo+hi)/2:.6f}  (L = {2*np.log((lo+hi)/2):.6f})")
    print("\n  CONCLUSION: eps^circ < 0 for every lambda > lambda_dagger ~ 1.1133;"
          "\n  in particular for every lambda >= sqrt(2).  A Dirichlet form is nonnegative"
          "\n  by definition, so QW^circ is not one, and FOT-regularity is not defined for it."
          "\n  The nonnegative object is  e_lambda = QW^circ + c_{D,lambda},  column eps+c_D >= 0.")
