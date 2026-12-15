# -*- coding: utf-8 -*-
"""
ENGINE 2 (closed form, no quadrature): A-SECTOR-STRUCTURE route.
  nu(y) = sum_{k>=0} e^{-b_k y},  b_k = 2k+1/2   (exact expansion of e^{-y/2}/(1-e^{-2y}))
  psi(n)  = J_n/(2 pi) + (1/pi) sum_j c_j sin(w_n l_j)
     J_n  = Im digamma(1/4 + i w_n/2) - 2 sum_k e_k w_n/(b_k^2+w_n^2),  e_k = e^{-b_k L}
  psi'(n)= Theta_arch(w_n) + (1/(2L)) Re trigamma(1/4+i w_n/2)
           - (2/L) sum_k e_k (b_k^2-w_n^2)/(b_k^2+w_n^2)^2
           - 2 sum_j c_j ((L-l_j)/L) cos(w_n l_j)
  Theta_arch(t) = Re digamma(1/4+it/2) - log pi
Everything in mpmath at dps set by caller; spectra in float64 (or mpmath if asked).
"""
import numpy as np, mpmath as mp
from sympy import factorint

def set_dps(d): mp.mp.dps = d
set_dps(30)

def von_mangoldt_atoms(lam2):
    out = []
    for k in range(2, int(mp.floor(mp.mpf(lam2)))+1):
        f = factorint(k)
        if len(f) == 1:
            p = list(f)[0]
            out.append((mp.log(k), mp.log(p)/mp.sqrt(k)))
    return out

def vm_curve_atom(ell):
    """Beurling single atom placed on the von Mangoldt curve l -> (l, l e^{-l/2})"""
    ell = mp.mpf(ell)
    return [(ell, ell*mp.e**(-ell/2))]

def build(N, lam2, atoms=None, KMAX=None):
    lam = mp.sqrt(mp.mpf(lam2)); L = 2*mp.log(lam); a = L/2
    if atoms is None: atoms = von_mangoldt_atoms(lam2)
    atoms = [(l, c) for (l, c) in atoms if 0 < l < L]     # l = L contributes identically zero
    if KMAX is None:
        KMAX = max(60, int(mp.ceil(60/float(L))) + 60)     # e_k = e^{-b_k L} below 1e-40
    bs = [mp.mpf(2*k)+mp.mpf(1)/2 for k in range(KMAX)]
    es = [mp.e**(-b*L) for b in bs]
    logpi = mp.log(mp.pi)
    ps = [None]*(N+1); dps_ = [None]*(N+1)
    for n in range(N+1):
        w = 2*mp.pi*n/L
        z = mp.mpf(1)/4 + 1j*w/2
        dg = mp.digamma(z); tg = mp.polygamma(1, z)
        J = mp.im(dg) - 2*mp.fsum([es[k]*w/(bs[k]**2+w**2) for k in range(KMAX)])
        Sp = mp.fsum([c*mp.sin(w*l) for (l, c) in atoms]) if atoms else mp.mpf(0)
        ps[n] = J/(2*mp.pi) + Sp/mp.pi
        Th = mp.re(dg) - logpi
        corr = mp.re(tg)/(2*L) - (2/L)*mp.fsum(
            [es[k]*(bs[k]**2-w**2)/(bs[k]**2+w**2)**2 for k in range(KMAX)])
        Sc = mp.fsum([c*((L-l)/L)*mp.cos(w*l) for (l, c) in atoms]) if atoms else mp.mpf(0)
        dps_[n] = Th + corr - 2*Sc
    return dict(L=L, a=a, lam=lam, ps=ps, dps=dps_, N=N, atoms=atoms)

def blocks(d):
    N = d['N']; ps = d['ps']; dps_ = d['dps']; L = d['L']; a = d['a']
    def PSI(n): return ps[n] if n >= 0 else -ps[-n]
    def Q(m, n):
        if m == n: return dps_[abs(n)]
        return (PSI(m)-PSI(n))/(m-n)
    ne, no = N+1, N
    Ae = np.zeros((ne, ne)); Ao = np.zeros((no, no))
    s2 = mp.sqrt(2)
    for i in range(ne):
        for j in range(i, ne):
            if i == 0 and j == 0: v = Q(0, 0)
            elif i == 0:          v = s2*Q(0, j)
            else:                 v = Q(i, j) + Q(i, -j)
            Ae[i, j] = Ae[j, i] = float(v)
    for i in range(1, N+1):
        for j in range(i, N+1):
            v = Q(i, j) - Q(i, -j)
            Ao[i-1, j-1] = Ao[j-1, i-1] = float(v)
    s = mp.sinh(a/2); sL = mp.sqrt(L)
    pe = np.zeros(ne); nv = np.zeros(no)
    for m in range(ne):
        w = 2*mp.pi*m/L; dm = mp.mpf(1)/4 + w*w
        pe[m] = float((s2 if m > 0 else 1)*2*s/(sL*dm))
    for m in range(1, N+1):
        w = 2*mp.pi*m/L; dm = mp.mpf(1)/4 + w*w
        nv[m-1] = float(s2*4*s*w/(sL*dm))
    return Ae, Ao, pe, nv, float(L), float(a), float(d['lam'])

def analyze(N, lam2, atoms=None):
    d = build(N, lam2, atoms)
    Ae, Ao, pe, nv, L, a, lam = blocks(d)
    mu_p, Vp = np.linalg.eigh(Ae); mu_m, Vm = np.linalg.eigh(Ao)
    ep = np.linalg.eigvalsh(Ae + 0.5*np.outer(pe, pe))
    em = np.linalg.eigvalsh(Ao - 0.5*np.outer(nv, nv))
    mk_p = (Vp.T @ pe)**2; mk_m = (Vm.T @ nv)**2
    eps1, l2p = ep[0], ep[1]; eps2, l2m = em[0], em[1]
    normP2 = float(pe @ pe); normN2 = float(nv @ nv)
    R = float(np.sum(mk_p[1:]/(mu_p[1:]-eps1)))
    S = float(np.sum(mk_m[1:]/(mu_m[1:]-eps2)))
    gap0 = mu_m[0]-mu_p[0]; up = eps1-mu_p[0]; dn = mu_m[0]-eps2
    return dict(lam2=float(lam2), N=N, a=a, lam=lam,
        mu1p=mu_p[0], mu2p=mu_p[1], mu3p=mu_p[2], mu1m=mu_m[0], mu2m=mu_m[1],
        eps1=eps1, eps2=eps2, lam2p=l2p, lam2m=l2m,
        m1p=mk_p[0], m2p=mk_p[1], m3p=mk_p[2], m1m=mk_m[0], m2m=mk_m[1],
        normP2=normP2, normN2=normN2, R=R, S=S, gap0=gap0, up=up, dn=dn,
        budget=(up+dn)/gap0, crude=(normP2+normN2)/2/gap0,
        eta_p=1-mk_p[0]/normP2, eta_m=1-mk_m[0]/normN2, delta=eps2-eps1,
        mu_p=mu_p, mu_m=mu_m, mk_p=mk_p, mk_m=mk_m)
