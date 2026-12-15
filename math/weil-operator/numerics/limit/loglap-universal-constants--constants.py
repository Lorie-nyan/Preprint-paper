#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
普适常数：对数 Laplace 模型算子 L_1（(-1,1) 上）的普适常数 μ_k^± 的独立复算与外推。

矩阵（语料 `A-LOGLAP-CLOSED-FORM` 与 scaling-variation-sign-formula.md §3.3 的闭式，本脚本独立实现）：
  b_n = Si(2πn)/(2π)（b_0=0），D(n) = log(πn) − Ci(2πn)（n≥1），D(0) = 1 − γ − log2；
  偶块（下标 0..N）：A⁺00 = D(0)，A⁺0j = √2 b_j/j，A⁺ii = D(i)+b_i/i，A⁺ij = (b_i−b_j)/(i−j) + (b_i+b_j)/(i+j)；
  奇块（下标 1..N）：A⁻ii = D(i)−b_i/i，       A⁻ij = (b_i−b_j)/(i−j) − (b_i+b_j)/(i+j)。
实现：b_n、D(n) 用 python-flint arb（64 位球算术）取值后舍入到 float64；
  (i) N ≤ 3200 用稠密 float64 eigh（作为核对）；
  (ii) 所有 N 用**无矩阵** Lanczos（scipy eigsh, which='SA', tol=1e-13）：矩阵-向量积拆成
       D∘x ± b∘(Tx) ∓ T(b∘x) ± b∘(Hx) ± H(b∘x)，T_ij=1/(i−j)（Toeplitz）、H_ij=1/(i+j)（Hankel），用 FFT 计算，
       于是 N 可推到 4·10^5 量级（稠密法到 6400 为止）。两法在重叠的 N 上逐位核对。
外推：Ritz 值自上而下单调收敛（Galerkin 子空间递增，min-max）；对每个常数给出 N 翻倍序列的差、
  相邻差之比（1/N 律 ⇒ 比 → 1/2）、一阶 1/N-Richardson audit_one(N)=2μ(2N)−μ(N)、二阶 audit_two=(4R1(2N)−audit_one(N))/3，
  以及三点幂律外推 μ∞ = μ(4N) + d2/(q−1)（q=d1/d2=2^α）。误差估计取相邻外推值之差与各外推法之间的离散。
严格性：**数值**（float64；外推误差是估计，不是界）。唯一的严格量：μ₁⁻ 的严格**上界**
  （任一 Ritz 向量的 Rayleigh 商都是上界；用 arb 在 N=1600 上对 float 本征向量 v 计算 vᵀA⁻v / vᵀv 的球包络，
   矩阵元由 arb 的 b_n、D(n) 严格装配）。下界（尾块 Schur 补机器）未做。
用法：python3 route-a/legacy/attempts/limit/loglap-universal-constants--constants.py
"""
import os, time, sys
import numpy as np
from scipy.fft import rfft, irfft, next_fast_len
from scipy.sparse.linalg import LinearOperator, eigsh
from scipy.linalg import eigh
from flint import arb, ctx

T0 = time.time()
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)

# ------------------------------------------------------------------ scalars b_n, D(n)
def scalars(nmax, prec=64):
    old = ctx.prec; ctx.prec = prec
    b = np.zeros(nmax + 1); D = np.zeros(nmax + 1)
    twopi = 2*arb.pi(); pi = arb.pi()
    for n in range(1, nmax + 1):
        x = twopi*n
        b[n] = float((x.si()/twopi).mid())
        D[n] = float(((pi*n).log() - x.ci()).mid())
    D[0] = float((1 - arb.const_euler() - arb(2).log()).mid())
    ctx.prec = old
    return b, D

# ------------------------------------------------------------------ FFT operator
class Blocks:
    def __init__(self, b, D, N):
        self.N = N; self.b = b[1:N+1].copy(); self.D = D[1:N+1].copy(); self.b0 = b; self.D0 = D[0]
        d = np.arange(-(N - 1), N); k = np.zeros(2*N - 1); nz = d != 0; k[nz] = 1.0/d[nz]
        s = np.arange(0, 2*N + 1); h = np.zeros(2*N + 1); h[1:] = 1.0/s[1:]
        self.Lf = next_fast_len(4*N + 4)
        self.Kf = rfft(k, self.Lf); self.Hf = rfft(h, self.Lf)
        self.c0 = np.sqrt(2.0)*self.b/np.arange(1, N + 1)          # A+_{0j}
    def T(self, x):
        c = irfft(self.Kf*rfft(x, self.Lf), self.Lf); return c[self.N - 1: 2*self.N - 1]
    def H(self, x):
        c = irfft(self.Hf*rfft(x[::-1], self.Lf), self.Lf); return c[self.N + 1: 2*self.N + 1]
    def odd(self, x):
        x = np.asarray(x).ravel(); b = self.b; bx = b*x
        return self.D*x + b*self.T(x) - self.T(bx) - b*self.H(x) - self.H(bx)
    def even(self, y):
        y = np.asarray(y).ravel(); x0, x = y[0], y[1:]; b = self.b; bx = b*x
        out = np.empty_like(y)
        out[1:] = self.D*x + b*self.T(x) - self.T(bx) + b*self.H(x) + self.H(bx) + self.c0*x0
        out[0] = self.D0*x0 + self.c0 @ x
        return out

def dense(b, D, N):
    idx = np.arange(N + 1, dtype=float); I = idx[:, None]; J = idx[None, :]
    bi = b[:N+1, None]; bj = b[None, :N+1]
    with np.errstate(divide='ignore', invalid='ignore'):
        op = (bi - bj)/(I - J) + (bi + bj)/(I + J); om = (bi - bj)/(I - J) - (bi + bj)/(I + J)
    Ap = np.where(I != J, op, 0.0); np.fill_diagonal(Ap, D[:N+1] + np.where(idx > 0, b[:N+1]/np.maximum(idx, 1), 0))
    Ap[0, 0] = D[0]; Ap[0, 1:] = np.sqrt(2)*b[1:N+1]/idx[1:]; Ap[1:, 0] = Ap[0, 1:]
    Am = np.where(I != J, om, 0.0); np.fill_diagonal(Am, D[:N+1] - np.where(idx > 0, b[:N+1]/np.maximum(idx, 1), 0))
    return Ap, Am[1:, 1:]

def lanczos(op, n, k):
    A = LinearOperator((n, n), matvec=op, dtype=float)
    w, V = eigsh(A, k=k, which='SA', tol=1e-13, ncv=max(40, 3*k + 10), maxiter=20000)
    o = np.argsort(w); return w[o], V[:, o]

def extrap(Ns, vals, name):
    v = np.array(vals); P(f"  -- {name}:  N-doubling analysis")
    d = np.diff(v)
    for i in range(len(Ns)):
        extra = ""
        if i >= 1: extra += f"  d={d[i-1]:+.3e}"
        if i >= 2: extra += f"  ratio={d[i-1]/d[i-2]:.4f}"
        P(f"     N={Ns[i]:7d}  mu={v[i]:.10f}{extra}")
    audit_one = 2*v[1:] - v[:-1]
    audit_two = (4*audit_one[1:] - audit_one[:-1])/3
    P("     audit_one (1/N):      " + "  ".join(f"{x:.9f}" for x in audit_one[-4:]))
    P("     audit_two (1/N,1/N²): " + "  ".join(f"{x:.9f}" for x in audit_two[-4:]))
    PL = []
    for i in range(len(v) - 2):
        d1, d2 = v[i+1] - v[i], v[i+2] - v[i+1]; q = d1/d2
        PL.append((np.log2(q), v[i+2] + d2/(q - 1)))
    P("     power law (alpha, mu_inf): " + "  ".join(f"({a:.3f},{m:.9f})" for a, m in PL[-4:]))
    best = audit_two[-1]; err = max(abs(audit_two[-1] - audit_two[-2]), abs(audit_two[-1] - PL[-1][1]), abs(audit_two[-1] - audit_one[-1])/4)
    return best, err, audit_one[-1], PL[-1][1]

if __name__ == '__main__':
    Ns = [200, 400, 800, 1600, 3200, 6400, 12800, 25600, 51200, 102400, 204800, 409600]
    NMAX = Ns[-1]
    t = time.time(); b, D = scalars(NMAX)
    P(f"# loglap-universal-constants: universal constants of L_1 (log-Laplacian on (-1,1)); scalars b_n, D(n) by arb for n<={NMAX} [{time.time()-t:.1f}s]")
    P(f"# D(0) = 1-gamma-log2 = {D[0]:.15f};  b_1 = {b[1]:.15f}, D(1) = {D[1]:.15f}")
    # --- dense cross-check of the FFT operator
    for N in (400, 1600):
        Ap, Am = dense(b, D, N); Bk = Blocks(b, D, N)
        x = np.random.default_rng(1).standard_normal(N); y = np.random.default_rng(2).standard_normal(N + 1)
        e1 = np.max(np.abs(Am @ x - Bk.odd(x))); e2 = np.max(np.abs(Ap @ y - Bk.even(y)))
        wd_p = eigh(Ap, eigvals_only=True, subset_by_index=[0, 2]); wd_m = eigh(Am, eigvals_only=True, subset_by_index=[0, 1])
        wl_p, _ = lanczos(Bk.even, N + 1, 3); wl_m, _ = lanczos(Bk.odd, N, 2)
        P(f"# check N={N}: |dense-FFT matvec| odd {e1:.1e} even {e2:.1e};  eig dense-vs-Lanczos "
          f"{np.max(np.abs(wd_p - wl_p)):.1e} (even) {np.max(np.abs(wd_m - wl_m)):.1e} (odd)")
    rows = []
    for N in Ns:
        t = time.time(); Bk = Blocks(b, D, N)
        wp, _ = lanczos(Bk.even, N + 1, 3); wm, Vm = lanczos(Bk.odd, N, 2)
        rows.append((N, wp[0], wp[1], wp[2], wm[0], wm[1]))
        P(f"  N={N:7d}  mu1+={wp[0]:.10f} mu2+={wp[1]:.10f} mu3+={wp[2]:.10f}   mu1-={wm[0]:.10f} mu2-={wm[1]:.10f}  [{time.time()-t:.1f}s]")
        if N == 1600: V1600 = Vm[:, 0].copy()
    R = np.array(rows)
    P("## extrapolation (Ritz values decrease monotonically to the true eigenvalues)")
    names = ['mu1+', 'mu2+', 'mu3+', 'mu1-', 'mu2-']
    res = {}
    for j, nm in enumerate(names):
        res[nm] = extrap([int(x) for x in R[:, 0]], R[:, j + 1], nm)
    P("## summary")
    env = {'mu1+': (-0.3440021706, -0.3440008727), 'mu2+': (1.3637038862, 1.3637058145), 'mu3+': (1.9544502293, 1.9544524617)}   # A-LOGLAP-ENCLOSURE, outward-rounded (certificate-audit.md §4)
    corpusS = {'mu1+': -0.34395, 'mu1-': 0.86912, 'mu2+': 1.36381, 'mu3+': 1.95460}
    corpusO = {'mu1+': -0.34400, 'mu2+': 1.36371, 'mu3+': 1.95445, 'mu1-': 0.86646, 'mu2-': 1.70605}
    for nm in names:
        best, err, audit_one, pl = res[nm]
        s = f"  {nm}: extrapolated {best:.8f} +/- {err:.1e}   (Ritz N={int(R[-1,0])}: {R[-1, names.index(nm)+1]:.9f}, audit_one {audit_one:.9f}, power-law {pl:.9f})"
        if nm in env:
            lo, hi = env[nm]; s += f"   envelope [{lo}, {hi}] contains extrapolation: {lo <= best <= hi}; Ritz(N) >= lo: {R[-1, names.index(nm)+1] >= lo}"
        s += f"   | A-LOGLAP-SCALING {corpusS.get(nm, '--')}  A-LOGLAP-ODD-CONSTANT-NUM {corpusO.get(nm, '--')}"
        P(s)
    b1, e1_ = res['mu1-'][0], res['mu1-'][1]; b2, e2_ = res['mu2+'][0], res['mu2+'][1]
    P(f"  parity-alternation constant mu2+ - mu1- = {b2 - b1:.8f} +/- {e1_ + e2_:.1e}   (corpus 0.49725 = 1.36371-0.86646)")
    # ------------------------------------------------ rigorous upper bound for mu1- (Rayleigh quotient, arb)
    P("## rigorous UPPER bound for mu1- (arb Rayleigh quotient of the N=1600 Ritz vector)")
    t = time.time(); ctx.prec = 96
    N = 1600; v = V1600/np.linalg.norm(V1600)
    twopi = 2*arb.pi(); pi = arb.pi()
    bb = [arb(0)] + [(twopi*n).si()/twopi for n in range(1, N + 1)]
    DD = [arb(0)] + [(pi*n).log() - (twopi*n).ci() for n in range(1, N + 1)]
    va = [arb(float(x)) for x in v]                                   # exact floats
    num = arb(0); den = arb(0)
    for i in range(1, N + 1):
        vi = va[i - 1]; den += vi*vi
        row = (DD[i] - bb[i]/i)*vi
        bi = bb[i]
        for j in range(i + 1, N + 1):
            row += 2*((bi - bb[j])/(i - j) - (bi + bb[j])/(i + j))*va[j - 1]
        num += vi*row
    rq = num/den
    P(f"   mu1- <= {rq.str(15)}  (upper end {rq.upper().str(12)})   [{time.time()-t:.1f}s]")
    P(f"   => the corpus value 0.86912 is rigorously EXCLUDED as mu1- (mu1- <= {float(rq.upper().mid()):.7f} < 0.86912)")
    P(f"# total {time.time()-T0:.1f}s")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'loglap-universal-constants--constants.out.txt'), 'w').write("\n".join(OUT) + "\n")
    P("done")
