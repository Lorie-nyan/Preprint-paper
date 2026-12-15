#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
(ALT) 阈值：`BLOCKED-A-PARITY-ALTERNATION` 的 (ALT) 阈值（真素数族上 mu_2^+ - mu_1^- 变号处）在更大 N 上的复算与外推。

来源与做法
  * 语料实验 E18-F（route-a/legacy/attempts/limit/simplicity-not-gap--e18.py 的 expF 末尾二分）用的是引擎 K
    （route-a/legacy/attempts/limit/infinite-dim-simplicity--engine-k.py：mpmath dps=30 装配 ψ(n)、ψ'(n) 的闭式，
    float64 谱分解），裕量函数为
        g_N(λ²) = λ_2(A_e) - λ_1(A_o)，A_e、A_o 为去极点算子 A°_λ 的偶／奇块（kind='prime'，von Mangoldt 原子）。
  * 本脚本**不改动**引擎 K，从语料根（由本文件位置上溯找到 records/audit_thirty/records.jsonl）加载它，按 E18-F 的同一定义求根。
  * 求根：先在 [2.55, 2.75] 上核对变号，再用 brentq（xtol=1e-10），而不是 40 次二分；对 N=80/120/160
    先复现语料值 2.651631/2.651515/2.651468。然后加算 N=240, 320, 480, 640（时间允许则更大）。
  * 外推：阈值序列 λ*_N 对 1/N 作 Richardson（假设 λ*_N = λ*_∞ + c1/N + c2/N² + …），给出一阶、二阶外推与
    相邻外推值之差作为误差估计；并报告相邻差的比值以检验 1/N 律是否成立。

精度与严格性：**数值**（float64 谱分解＋mpmath 装配，无严格误差界）；阈值的 N-截断误差只能由外推估计。
用法：python3 route-a/legacy/attempts/limit/loglap-universal-constants--alt-threshold.py [N1 N2 ...]      （计算并分析）
      python3 route-a/legacy/attempts/limit/loglap-universal-constants--alt-threshold.py --reanalyze FILE   （只对 FILE 中已算出的阈值重做外推分析）
"""
import os, sys, time, importlib.util
import numpy as np
from scipy.optimize import brentq

def _corpus_root():
    """Walk up from this file to the corpus root (the directory holding records/audit_thirty/records.jsonl); attempts/README.md rule 6."""
    d = os.path.dirname(os.path.abspath(__file__))
    while not os.path.exists(os.path.join(d, 'records/audit_thirty/records.jsonl')):
        nd = os.path.dirname(d)
        if nd == d:
            raise SystemExit('corpus root (records/audit_thirty/records.jsonl) not found above ' + __file__)
        d = nd
    return d
PROBE = _corpus_root()
def _load(rel, name):
    p = os.path.join(PROBE, rel)
    spec = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(spec); sys.modules[name] = m
    spec.loader.exec_module(m); return m

K = _load('route-a/legacy/attempts/limit/infinite-dim-simplicity--engine-k.py', 'engineK')

def alt_margin(N, lam2):
    d = K.build(N, float(lam2), atoms=K.von_mangoldt_atoms(lam2))
    Ae, Ao, pe, nv, L, a, lam = K.blocks(d)
    return float(np.linalg.eigvalsh(Ae)[1] - np.linalg.eigvalsh(Ao)[0])

def threshold(N, lo=2.55, hi=2.75):
    glo, ghi = alt_margin(N, lo), alt_margin(N, hi)
    if not (glo > 0 > ghi):
        return None, (glo, ghi)
    r = brentq(lambda x: alt_margin(N, x), lo, hi, xtol=1e-10, rtol=1e-14)
    return r, (glo, ghi)

if __name__ == '__main__':
    corpus = {80: 2.651631, 120: 2.651515, 160: 2.651468}
    print("# loglap-universal-constants--alt-threshold: (ALT) threshold on true primes, engine K (corpus), brentq xtol=1e-10", flush=True)
    res = {}
    if '--reanalyze' in sys.argv:
        # re-use the thresholds of a previous full run (file given after the flag); only the analysis is redone
        src = sys.argv[sys.argv.index('--reanalyze') + 1]
        print(f"# (analysis re-run on the thresholds computed by the full run stored in {src})")
        for line in open(src):
            if line.startswith('N=') and 'lam2_ALT' in line:
                print(line.rstrip())
                N = int(line.split()[0][2:] if line.split()[0] != 'N=' else line.split()[1])
                res[N] = float(line.split('lam2_ALT =')[1].split()[0])
        Ns = sorted(res)
    else:
        Ns = [int(x) for x in sys.argv[1:]] or [80, 120, 160, 240, 320, 480, 640]
    for N in (Ns if '--reanalyze' not in sys.argv else []):
        t0 = time.time()
        r, (glo, ghi) = threshold(N)
        dt = time.time() - t0
        c = corpus.get(N)
        cs = f"   corpus {c:.6f}  diff {r - c:+.2e}" if (c and r) else ""
        print(f"N={N:5d}  lam2_ALT = {r:.9f}   g(2.55)={glo:+.5f} g(2.75)={ghi:+.5f}   [{dt:.1f}s]{cs}", flush=True)
        res[N] = r
    Ns_ok = [N for N in Ns if res.get(N)]
    print("\n# successive differences and ratios (1/N law => ratio of differences ~ ratio of 1/N-differences)")
    for i in range(1, len(Ns_ok)):
        N0, N1 = Ns_ok[i-1], Ns_ok[i]
        print(f"  {N0}->{N1}: d = {res[N1]-res[N0]:+.3e}   d/(1/N1-1/N0) = {(res[N1]-res[N0])/(1/N1-1/N0):+.5f}")
    print("\n# Richardson in h=1/N")
    # first order: pairwise elimination of c1/N
    for i in range(1, len(Ns_ok)):
        N0, N1 = Ns_ok[i-1], Ns_ok[i]
        audit_one = (N1*res[N1] - N0*res[N0])/(N1 - N0)
        print(f"  audit_one({N0},{N1}) = {audit_one:.7f}")
    # least-squares fits with 1/N and 1/N^2 on the last k points
    h = np.array([1.0/N for N in Ns_ok]); y = np.array([res[N] for N in Ns_ok])
    for deg in (1, 2):
        for k in (3, 4, len(Ns_ok)):
            if k > len(Ns_ok) or k < deg+1: continue
            A = np.vander(h[-k:], deg+1, increasing=True)
            coef, *_ = np.linalg.lstsq(A, y[-k:], rcond=None)
            print(f"  poly deg {deg} in 1/N on last {k} points: lam2_inf = {coef[0]:.7f}  (c1={coef[1]:+.4f})")
    # effective exponent: lam_N = lam_inf + c N^{-alpha}; from three points with a common ratio r (N, rN, r^2 N)
    print("\n# power law lam_N = lam_inf + c N^(-alpha): exact 3-point solves on triples (N, rN, r^2N)")
    NsS = set(Ns_ok)
    for N0 in Ns_ok:
        for r in (1.5, 2.0):
            N1, N2 = int(round(N0*r)), int(round(N0*r*r))
            if N1 in NsS and N2 in NsS:
                d1, d2 = res[N1]-res[N0], res[N2]-res[N1]
                q = d1/d2                     # = r^alpha
                alpha = np.log(q)/np.log(r)
                lam_inf = res[N2] + d2/(q - 1.0)   # geometric tail of the remaining differences (d2<0)
                print(f"  ({N0},{N1},{N2}): alpha = {alpha:.3f}   lam2_inf = {lam_inf:.7f}")
    # least-squares 3-parameter fit on the last 5 points
    try:
        from scipy.optimize import curve_fit
        k = min(5, len(Ns_ok))
        xs = np.array(Ns_ok[-k:], float); ys = np.array([res[N] for N in Ns_ok[-k:]])
        f = lambda N, li, c, al: li + c*N**(-al)
        p, cov = curve_fit(f, xs, ys, p0=(ys[-1], 0.1, 1.2), maxfev=20000)
        print(f"  LSQ fit on last {k} points: lam2_inf = {p[0]:.7f}  c = {p[1]:.4f}  alpha = {p[2]:.3f}"
              f"   (1-sigma from fit: {np.sqrt(np.diag(cov))[0]:.1e})")
    except Exception as e:
        print("  LSQ fit failed:", e)
    print("done")
