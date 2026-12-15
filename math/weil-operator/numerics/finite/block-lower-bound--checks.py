# -*- coding: utf-8 -*-
"""A1 历史记录（阶段 1）：块下界机器的全部数值核验，一次跑完（约 8 分钟，2 核）。
   用法：python3 route-a/legacy/attempts/finite/block-lower-bound--checks.py > route-a/legacy/attempts/finite/block-lower-bound.out.txt
   audit_eight-0 引擎 C（闭式）对引擎 B（求积）的逐元对表；audit_eight-1 定理 2 的秩一级数恒等式；audit_eight-2 定理 3 的数值事实与认证的 t(L)；
   audit_eight-3 控制对象（Beurling，A1(ii) 判假）；audit_eight-4 λ²=2.5 的收敛表（严格双侧）；audit_eight-5 网格证书的粘合复核（读 route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl）。
   证书本身由 route-a/legacy/attempts/finite/block-lower-bound--certs.py 产出（见文首用法）。"""
import sys, os, json, time, importlib.util, numpy as np
from math import log, sqrt, sinh, cosh, pi, exp
HERE = os.path.dirname(os.path.abspath(__file__))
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
fx = _load("fx", "route-a/legacy/attempts/finite/block-lower-bound--engine-c.py"); fx_arb = _load("fx_arb", "route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py")
sb = _load("schur_bound", "route-a/legacy/attempts/finite/block-lower-bound--schur.py"); engB = _load("engB", "route-a/legacy/attempts/finite/recheck--engine-b.py")
from flint import arb, arb_mat
def fl(x): return (float(x.lower()), float(x.upper()))
T0 = time.time()

print("=" * 100); print("audit_eight-0  engine C (closed forms, Theorem 1) vs engine B (1-D quadrature): full matrices, N=40")
for lam2 in (2.0, 2.5, 3.0):
    C = fx.Engine(lam2, 40); B = engB.Engine(lam2, 40)
    print(f"  lam2={lam2}: max|Aarch| diff {np.abs(C.Aarch-B.Aarch).max():.2e}  |Aprime| {np.abs(C.Aprime-B.Aprime).max():.2e}  |Pi| {np.abs(C.Pi-B.Pi).max():.2e}  |QW| {np.abs(C.QW-B.QW).max():.2e}")
    sC, sB = C.spectra(), B.spectra()
    print("          spectra diff:", {k: f"{sC[k]-sB[k]:.1e}" for k in ('mu0', 'alpha2', 'eps1', 'eps2')})

print("=" * 100); print("audit_eight-1  Theorem 2: rank-one series identities  Q^{arch,odd} = diag(Theta) - sum beta_k |s_k><s_k| ,  Q^{arch,even} = diag(Theta) + sum beta_k |c_k><c_k|")
for lam2 in (2.0, 2.5):
    N = 12; C = fx.Engine(lam2, N, atoms=None); L = C.L; a = L/2
    K = 4000; k = np.arange(K); b = 2*k+0.5; E = np.exp(-b*L)
    n = np.arange(1, N+1); om = 2*pi*n/L
    # closed-form coefficients: <f_n,s_k> = -2 sqrt(2/L)(-1)^n w_n sinh(b a)/(b^2+w^2);  beta_k sinh^2(b a) = (1-e_k)/2
    So = -(4/L)*np.outer((-1.0)**n*om, (-1.0)**n*om)*np.einsum('k,nk,mk->nm', 1-E, 1/(b[None, :]**2+om[:, None]**2), 1/(b[None, :]**2+om[:, None]**2))
    Wodd = C.odd_block(C.QW0) - np.diag(C.theta_arch(om))
    ne = np.arange(0, N+1); ome = 2*pi*ne/L
    coef = (4/L)*np.outer((-1.0)**ne, (-1.0)**ne)*np.einsum('k,nk,mk->nm', (1-E)*b**2, 1/(b[None, :]**2+ome[:, None]**2), 1/(b[None, :]**2+ome[:, None]**2))
    coef[0, :] /= sqrt(2); coef[:, 0] /= sqrt(2)
    Weven = C.even_block(C.QW0) - np.diag(C.theta_arch(ome))
    print(f"  lam2={lam2}: odd  max|Q^odd - diag - (-T)| = {np.abs(Wodd - So).max():.2e}   even max|Q^even - diag - T+| = {np.abs(Weven - coef).max():.2e}   (K={K} terms; tail ~ 1/K)")
    print(f"           eig(-T on E_N^odd): min {np.linalg.eigvalsh(Wodd)[0]:+.4f} max {np.linalg.eigvalsh(Wodd)[-1]:+.1e} ;  eig(T+ on E_N^even): min {np.linalg.eigvalsh(Weven)[0]:+.1e} max {np.linalg.eigvalsh(Weven)[-1]:.4f}")
# prime part: -c (S_l + S_l^*) has norm <= c when 2l > L: check numerically on E_N via engine C (odd block prime part)
lam2 = 2.5; C = fx.Engine(lam2, 60); Pr_odd = C.odd_block(C.Aprime); Pr_even = C.even_block(C.Aprime); c2 = log(2)/sqrt(2)
print(f"  prime operator on E_60 (lam2=2.5, c_2={c2:.4f}, 2 log2 > L): ||odd block|| = {np.abs(np.linalg.eigvalsh(Pr_odd)).max():.4f}, ||even block|| = {np.abs(np.linalg.eigvalsh(Pr_even)).max():.4f}  (Theorem 2: <= c_2)")

print("=" * 100); print("audit_eight-2  Theorem 3: Gram-matrix truncations, Schur row sums (float) and the certified t(L)")
def gram(L, K):
    k = np.arange(K); b = 2*k+0.5; E = np.exp(-b*L)
    bp = b[:, None]+b[None, :]; bm = b[:, None]-b[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        off = (E[None, :]-E[:, None])/bm
    off[bm == 0] = 0.0
    G = (1-np.exp(-bp*L))/bp - off
    G[np.arange(K), np.arange(K)] = (1-E**2)/(2*b) - L*E
    return G/np.sqrt((1-E)[:, None]*(1-E)[None, :])
for lam2 in (2.0, 2.5):
    L = log(lam2)
    tops = [np.linalg.eigvalsh(gram(L, K))[-1] for K in (100, 400, 1600)]
    print(f"  lam2={lam2}: top eigenvalue of the K x K Gram truncation, K=100,400,1600: {tops[0]:.4f}, {tops[1]:.4f}, {tops[2]:.4f}   (slowly increasing toward pi/2 = {pi/2:.4f})")
    Kp = 200000; kp = np.arange(Kp); p = (kp+0.5)**-0.5
    rows = []
    for k in (0, 1, 5, 20, 100, 1000, 10000):
        b = 2*k+0.5; bp = 2*kp+0.5; E = exp(-b*L); Ep = np.exp(-bp*L)
        with np.errstate(divide='ignore', invalid='ignore'): off = (Ep - E)/(b - bp)
        off = np.where(bp == b, L*E, off)
        r = ((1-np.exp(-(b+bp)*L))/(b+bp) - off)/np.sqrt((1-E)*(1-Ep))
        rows.append((k, float(np.dot(r, p))/((k+0.5)**-0.5)))
    print("          Schur row sums R_k (weight (k+1/2)^-1/2, columns to 2e5): " + ", ".join(f"k={k}: {R:.4f}" for k, R in rows))
for lam2 in (1.3, 2.0, 2.5, 2.9, 3.0):
    t, tmax, tfar = fx_arb.certify_T_norm(log(lam2), K0=300, Kp=6000)
    print(f"  certified: lam2={lam2}: ||T|| <= {float(t.upper()):.6f}  (exact rows k<=300 max {float(tmax.upper()):.5f}; analytic bound for k>300: {float(tfar.upper()):.6f})")
sys.stdout.flush()

print("=" * 100); print("audit_eight-3  control object (RULE-CONTROL-COMPLETENESS): Beurling system lam2=2.3, atom (log 2.2, log2.2/sqrt2.2); the machine must certify A1(ii) FALSE")
lam2 = 2.3; N = 60; M = 8000
atoms_f = [(log(2.2), log(2.2)/sqrt(2.2))]; atoms_lc = [(arb(2.2).log(), arb(2.2).log()/arb(2.2).sqrt())]
tb, _, _ = fx_arb.certify_T_norm(log(lam2), K0=300, Kp=6000); t_norm = float(tb.upper())
C = fx.Engine(lam2, N, atoms=atoms_f); sC = C.spectra()
print(f"  engine C Ritz: eps1={sC['eps1']:.6f} eps2={sC['eps2']:.6f} alpha2={sC['alpha2']:.6f} lam2(M+)={sC['lam2p']:.6f}")
R = fx_arb.RigEngine(lam2, N, M, atoms_lc=atoms_lc, prime_mode='norm')
odV = C.sector_eigs(C.QW, 'odd')[1]; evV = C.sector_eigs(C.QW, 'even')[1]
up_e2 = R.rayleigh('odd', 'M', list(C.Bo.T @ odV[:, 0]))
lo_e1 = None
for mu in (sC['eps1'] - 2e-4, sC['eps1'] - 5e-4, sC['eps1'] - 1e-3):
    ok, info = R.certify_rank1('even', 1, mu, t_norm=t_norm)
    if ok: lo_e1 = mu; break
print(f"  rigorous: eps2 <= {float(up_e2.upper()):.6f}  and  eps1 >= {lo_e1:.6f}  ==> eps2 < eps1 certified: {float(up_e2.upper()) < lo_e1}  (A1(ii) FALSE on the control object)")
fc = fx_arb.RigEngine(lam2, N, N+1, atoms_lc=atoms_lc)
out = {}
for parity in ('even', 'odd'):
    A0, idx = fc.A_block(parity, 'QW0'); v = [fc.vcoef(parity, p) for p in idx]; sig = arb(-1)/2 if parity == 'odd' else arb(1)/2
    n = len(idx); A = arb_mat(n, n)
    for i in range(n):
        for j in range(n): A[i, j] = A0[i, j] + sig*v[i]*v[j]
    out[parity] = fx_arb.eig_intervals(A)
print(f"  finite-N (N=60): lowest even interval {out['even'][0][:2]}, lowest odd interval {out['odd'][0][:2]} -> Q_N even-simple: {out['even'][0][1] < out['odd'][0][0]}")
sys.stdout.flush()

print("=" * 100); print("audit_eight-4  lam2=2.5: rigorous two-sided enclosures vs N (prime_mode='norm', exact rank-one)")
def bottom(R, parity, target, k, mu0, t_norm, margin=2e-7):
    f = (lambda m: R.certify_rank1(parity, k, m, t_norm=t_norm)) if target == 'M' else (lambda m: R.certify(parity, 'QW0', k, m, t_norm=t_norm))
    ok, info = f(mu0)
    if not info['valid']: return None
    lows = sorted(c[0] for c in info['comps']); mu1 = mu0 + lows[k-1] - margin
    ok2, info2 = f(mu1)
    if ok2: return mu1
    for dl in (1e-6, 1e-5, 1e-4, 1e-3):
        ok3, info3 = f(mu1 - dl)
        if ok3: return mu1 - dl
    return None
def ritz_upper(R, parity, target, vecs, k):
    A0, idx = R.A_block(parity, 'QW0'); n = len(idx)
    if target == 'M':
        v = [R.vcoef(parity, p) for p in idx]; sig = arb(-1)/2 if parity == 'odd' else arb(1)/2
    A = arb_mat(n, n)
    for i in range(n):
        for j in range(n):
            A[i, j] = A0[i, j] + (sig*v[i]*v[j] if target == 'M' else 0)
    V = arb_mat([[arb(float(vecs[i, j])) for j in range(k)] for i in range(n)])
    Cm = V.transpose()*A*V; Gm = V.transpose()*V
    compsC = fx_arb.eig_intervals(Cm); compsG = fx_arb.eig_intervals(Gm)
    cmax = max(h for (l, h, c) in compsC); gmin = min(l for (l, h, c) in compsG); gmax = max(h for (l, h, c) in compsG)
    return arb(cmax)/arb(gmin) if cmax > 0 else arb(cmax)/arb(gmax)
lam2 = 2.5; t_norm = float(fx_arb.certify_T_norm(log(lam2), K0=300, Kp=6000)[0].upper())
big = fx.Engine(lam2, 1500); sbg = big.spectra()
print("  engine C Ritz N=1500 (upper):", {k: f"{float(sbg[k]):.7g}" for k in ('eps2', 'alpha2', 'lam2p', 'eps1')})
for N, M in ((40, 6000), (80, 8000), (120, 12000), (160, 16000)):
    t0 = time.time(); R = fx_arb.RigEngine(lam2, N, M, prime_mode='norm'); C = fx.Engine(lam2, N)
    e2 = bottom(R, 'odd', 'M', 1, 0.00165, t_norm); a2 = bottom(R, 'odd', 'QW0', 1, 0.0200, t_norm); l2p = bottom(R, 'even', 'M', 2, 0.0763, t_norm)
    odV = C.sector_eigs(C.QW, 'odd')[1]; od0V = C.sector_eigs(C.QW0, 'odd')[1]; evV = C.sector_eigs(C.QW, 'even')[1]
    ue2 = fl(R.rayleigh('odd', 'M', list(C.Bo.T @ odV[:, 0])))[1]; ua2 = fl(R.rayleigh('odd', 'QW0', list(C.Bo.T @ od0V[:, 0])))[1]
    ul2p = fl(ritz_upper(R, 'even', 'M', C.Be.T @ evV[:, :2], 2))[1]; ue1 = fl(R.rayleigh('even', 'M', list(C.Be.T @ evV[:, 0])))[1]
    print(f"  N={N:3d} M={M:5d}: eps2 in [{e2:.7f}, {ue2:.7f}]  alpha2 in [{a2:.7f}, {ua2:.7f}]  lam2(M+) in [{l2p:.7f}, {ul2p:.7f}]  eps1 <= {ue1:.4e}  [{time.time()-t0:.0f}s]"); sys.stdout.flush()
print("  (N=240, M=24000 -- 132 s -- gave eps2 in [0.0016721, 0.0017149], alpha2 in [0.0200800, 0.0201010], lam2(M+) in [0.0764221, 0.0764534], eps1 <= 1.0264e-05; table 6.1)")

print("=" * 100); print("audit_eight-5  gluing check of the grid certificates (route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl)")
fn = os.path.join(_corpus_root(), "route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl")  # [路径修补] 旧写法拼成 route-a/legacy/attempts/finite/attempts/...，audit_eight-5 段因此被静默跳过
if os.path.exists(fn):
    recs = sorted((json.loads(l) for l in open(fn)), key=lambda r: r['lam2'])
    ok_all = True; last = None
    for a, b in zip(recs[:-1], recs[1:]):
        e1 = a['rig_upper']['eps1'][1]; e2 = b['rig_lower']['eps2']['mu']; l2 = b['rig_lower']['lam2p']['mu']
        ok = (e2 is not None and l2 is not None and e1 < e2 and e1 < l2); ok_all &= ok
        if ok: last = b['lam2']
        print(f"  [{a['lam2']}, {b['lam2']}]: eps1_bar({a['lam2']}) = {e1:.4e} < min(eps2_low, lam2M+_low)({b['lam2']}) = {min(e2, l2):.4e} : {ok}")
    print(f"  chain OK up to lam2 = {last}; all intervals OK: {ok_all}; finite-N even-simple at all points: {all(r['finiteN']['even_simple'] for r in recs)}")
else:
    print("  (certs file not found)")
print(f"total time {time.time()-T0:.0f}s")
