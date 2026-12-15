# -*- coding: utf-8 -*-
"""route-a/legacy/attempts/finite/block-lower-bound--schur.py (scratch name schur_bound.py) -- Schur/block lower bounds for the sector operators (round 8, floating-point prototype).

Odd sector, basis f_n = sqrt(2/L) sin(w_n x), n>=1;  even sector g_0 = L^{-1/2}, g_n = sqrt(2/L) cos(w_n x), n>=1.
Structure (Theorem 3 of the round-8 note):
   QW0^odd  = diag(d_n) - T + W^pr,   T = sum_k beta_k |s_k><s_k| >= 0, ||T|| <= t=1.575, ||W^pr|| <= 2 sum c_l
   QW0^even = diag(d_n) + T^+ + W^pr, T^+ >= 0
   d_n = Theta_arch(w_n) - 2 sum_l c_l cos(w_n l) = Psi_lambda(w_n) - C_lambda.
Hence on the complement of E_N (|n|>N):  P^perp QW0^odd P^perp >= diag(d_m - kappa_odd), kappa_odd = t + 2 sum c_l,
                                          P^perp QW0^even P^perp >= diag(d_m - kappa_even), kappa_even = 2 sum c_l.
Block bound:  Q >= Qt := [[A, B],[B^T, D0]],  D0 = diag(d_m - kappa),  so lambda_k(Q) >= lambda_k(Qt), and for mu < inf D0:
   #{eigs of Qt < mu} = #{eigs of G(mu) < 0},  G(mu) = A - mu - B (D0 - mu)^{-1} B^T   (Haynsworth inertia additivity).
Rank-one terms (M^+ = QW0^even + (1/2)|P><P|, M^- = QW0^odd - (1/2)|N><N|) are kept exactly (Sherman-Morrison on the complement).
Entries:  Q^odd_{nm} = (-1)^{n+m} (n JJ_m - m JJ_n)/(pi (m^2-n^2)),  JJ_n = J_n + 2 sum_l c_l sin(w_n l)   (n != m)
          Q^even_{nm} = (-1)^{n+m} (m JJ_m - n JJ_n)/(pi (m^2-n^2)) * (sqrt2 if n==0 or m==0 else 1)     (n != m)   [derived below]
          diagonals from fx (Q_nn -/+ JJ_n/(2 pi n)), Q^even_00 = Q_00.
"""
import numpy as np
from math import pi, sqrt, sinh, log
import os, importlib.util
_HERE = os.path.dirname(os.path.abspath(__file__))
# --- 便携路径解析（维护轮修复）。原先两种写法都会在换机器／换目录时坏掉：
#   (a) os.path.join(<本文件所在目录>, "route-a/legacy/attempts/finite/x.py") —— 把 attempts/ 前缀加了两次；
#   (b) ROOT = "/home/claude/..." —— 绝对路径写死。
# 现在：语料根由 __file__ 逐级上溯定位（找到含 records/audit_thirty/records.jsonl 的目录），再按语料相对路径解析；
# 同目录的裸文件名与旧写法都仍然可用。
def _corpus_root():
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(6):
        if os.path.exists(os.path.join(d, "records/audit_thirty/records.jsonl")): return d
        d = os.path.dirname(d)
    return os.path.dirname(os.path.abspath(__file__))
def _resolve(fn):
    here = os.path.dirname(os.path.abspath(__file__)); root = _corpus_root()
    for c in (os.path.join(root, fn), os.path.join(here, os.path.basename(fn)),
              os.path.join(here, fn), fn):
        if os.path.exists(c): return c
    raise FileNotFoundError(fn)
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, _resolve(fn)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
fx = _load("fx", "route-a/legacy/attempts/finite/block-lower-bound--engine-c.py")

class SectorBound:
    def __init__(self, lam2, parity, N, M=20000, t_norm=1.575, kappa=None, target='QW0', prime_mode='cos'):
        self.E = fx.Engine(lam2, N)          # provides closed forms; N modes both sides
        E = self.E; L = E.L; self.L = L; self.a = L/2; self.N = N; self.M = M; self.parity = parity; self.target = target
        self.sumc = sum(c for (l, c) in E.atoms)
        self.prime_mode = prime_mode
        pshift = 2*self.sumc if prime_mode == 'cos' else sum(c*(1 if 2*l > L else 2) for (l, c) in E.atoms)
        if kappa is None:
            kappa = (t_norm + pshift) if parity == 'odd' else pshift
        self.kappa = kappa
        # ---- A block (exact, from fx) ----
        if parity == 'odd':
            A = E.odd_block(E.QW0); idx = np.arange(1, N+1)
        else:
            A = E.even_block(E.QW0); idx = np.arange(0, N+1)
        self.idx = idx
        # rank-one vector coefficients in the sector basis
        om = 2*pi*idx/L; sh = sinh(self.a/2)
        if parity == 'odd':
            v = -4*sqrt(2/L)*((-1.0)**idx)*om*sh/(0.25+om**2)            # <f_n, N>
            sigma = -0.5
        else:
            v = 2*sqrt(2/L)*((-1.0)**idx)*sh/(0.25+om**2); v[0] = 8*sh/sqrt(L)   # <g_n, P>
            sigma = +0.5
        self.v1 = v; self.sigma = sigma
        if target == 'M':
            A = A + sigma*np.outer(v, v)
        self.A = A
        # ---- complement data m = N+1..M ----
        m = np.arange(N+1, M+1); self.m = m; omm = 2*pi*m/L
        JJ = E.Jprime_total(m); JJn = E.Jprime_total(idx)
        # coupling B[n, m]
        nn = idx[:, None].astype(float); mm = m[None, :].astype(float)
        sign = (-1.0)**(nn+mm)
        if parity == 'odd':
            B = sign*(nn*JJ[None, :] - mm*JJn[:, None])/(pi*(mm**2-nn**2))
        else:
            B = sign*(mm*JJ[None, :] - nn*JJn[:, None])/(pi*(mm**2-nn**2))
            B[0, :] /= sqrt(2)
        self.B = B
        d = (E.theta_arch(omm) - sum(2*c*np.cos(omm*l) for (l, c) in E.atoms)) if (E.atoms and prime_mode == 'cos') else E.theta_arch(omm)
        self.d = d - kappa
        if parity == 'odd':
            v2 = -4*sqrt(2/L)*((-1.0)**m)*omm*sh/(0.25+omm**2)
        else:
            v2 = 2*sqrt(2/L)*((-1.0)**m)*sh/(0.25+omm**2)
        self.v2 = v2
        # far tail (m > M): leading rank-one part  u u^T * sum_{m>M} 1/(pi^2 m^2 (d_m - mu)),  u_n = (-1)^n JJ_n (odd) [even: same leading form]
        if parity == 'odd':
            self.u = ((-1.0)**idx)*JJn
        else:
            self.u = ((-1.0)**idx)*(pi/2); self.u[0] /= sqrt(2)
        self.dM = self.d[-1]

    def G(self, mu):
        w = 1.0/(self.d - mu)
        S = (self.B*w[None, :]) @ self.B.T
        # far tail (leading term; crude, for the prototype only)
        tail_sigma = 1.0/(pi**2*self.M*(self.dM - mu))
        S = S + tail_sigma*np.outer(self.u, self.u)
        G = self.A - mu*np.eye(len(self.idx)) - S
        if self.target == 'M':
            # Sherman-Morrison on complement D = Lambda + sigma v2 v2^T
            Bw = (self.B*w[None, :]) @ self.v2          # B Lambda^{-1} v2
            q = float(np.sum(w*self.v2**2))
            G = G + self.sigma*np.outer(Bw, Bw)/(1 + self.sigma*q)
            # cross terms of the rank-one with the tail are ignored in the prototype (v2 ~ 1/m)
        return G

    def count_below(self, mu):
        return int(np.sum(np.linalg.eigvalsh(self.G(mu)) < 0))

    def lower_bound(self, k=1, lo=-2.0, hi=None, tol=1e-12):
        """largest mu with #{eigs of G(mu)<0} < k  ==> lambda_k(target) >= mu."""
        if hi is None: hi = min(self.d.min(), 20.0) - 1e-9
        assert self.count_below(lo) < k, "lo too high"
        for _ in range(60):
            mid = 0.5*(lo+hi)
            if self.count_below(mid) < k: lo = mid
            else: hi = mid
            if hi - lo < tol: break
        return lo

if __name__ == '__main__':
    import sys, time
    lam2 = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
    # "truth" from Engine C Ritz values at large N (upper bounds)
    big = fx.Engine(lam2, 1500); sb = big.spectra()
    print(f"lam2={lam2}: Ritz(N=1500): alpha2={sb['alpha2']:.9f} alpha3={sb['alpha3']:.6f} eps2={sb['eps2']:.9f} lam2(M-)={sb['lam2m']:.6f} eps1={sb['eps1']:.4e} lam2(M+)={sb['lam2p']:.9f} mu0={sb['mu0']:.6f} lam1p={sb['lam1p']:.6f}")
    for N in (20, 40, 80, 160):
        t0 = time.time()
        so = SectorBound(lam2, 'odd', N, M=40000, target='QW0'); a2 = so.lower_bound(1); a3 = so.lower_bound(2)
        sm = SectorBound(lam2, 'odd', N, M=40000, target='M');   e2 = sm.lower_bound(1)
        se = SectorBound(lam2, 'even', N, M=40000, target='QW0'); m0 = se.lower_bound(1); l1p = se.lower_bound(2)
        sp = SectorBound(lam2, 'even', N, M=40000, target='M');  l2p = sp.lower_bound(2)
        print(f"  N={N:4d} (kappa_odd={so.kappa:.3f}, d_min={so.d.min():.3f}): alpha2>={a2:.9f} [gap {sb['alpha2']-a2:.2e}]  alpha3>={a3:.6f}  eps2>={e2:.9f} [gap {sb['eps2']-e2:.2e}]  "
              f"mu0>={m0:.6f} [gap {sb['mu0']-m0:.1e}]  lam1p>={l1p:.6f}  lam2(M+)>={l2p:.9f} [gap {sb['lam2p']-l2p:.2e}]   ({time.time()-t0:.1f}s)")
        sys.stdout.flush()
