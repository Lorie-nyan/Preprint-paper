# -*- coding: utf-8 -*-
"""route-a/legacy/attempts/finite/block-lower-bound--certs.py (scratch name certs2.py) -- round-8 FINAL certificate driver (exact rank-one treatment; one-evaluation-plus-confirmation search).
usage: python3 route-a/legacy/attempts/finite/block-lower-bound--certs.py N M "lam2,lam2,..." outfile [NA] [prime_mode]
   (the table in the note: N=80 M=8000 for lam2<=2.3, N=160 M=16000 for 2.4..2.9; the 3.0 point: N=400 M=40000 via the same functions, see -checks.py audit_eight-5)
For each lambda^2: (1) certified t >= ||T||; (2) float estimates (prototype); (3) rigorous lower bounds for
eps2 = min Sp M^-, lam2(M^+), alpha2, alpha3, lam2(QW0^+); (4) rigorous Rayleigh-Ritz upper bounds; (5) Engine A; (6) finite-N certificate."""
import sys, json, time, numpy as np
from math import log, sqrt
from flint import arb, arb_mat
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
fx = _load("fx", "route-a/legacy/attempts/finite/block-lower-bound--engine-c.py"); fx_arb = _load("fx_arb", "route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py")
sb = _load("schur_bound", "route-a/legacy/attempts/finite/block-lower-bound--schur.py"); engA = _load("engA", "route-a/legacy/attempts/finite/recheck--engine-a.py")

N = int(sys.argv[1]); M = int(sys.argv[2]); grid = [float(x) for x in sys.argv[3].split(',')]; outname = sys.argv[4]
NA = int(sys.argv[5]) if len(sys.argv) > 5 else 1600   # Engine A grid
PMODE = sys.argv[6] if len(sys.argv) > 6 else 'norm'

def fl(x): return (float(x.lower()), float(x.upper()))

def bottom(R, parity, target, k, mu0, t_norm, margin=2e-7):
    """certified lower bound for lambda_k: evaluate at mu0, read the k-th Gershgorin component's lower end, confirm."""
    f = (lambda m: R.certify_rank1(parity, k, m, t_norm=t_norm)) if target == 'M' else (lambda m: R.certify(parity, 'QW0', k, m, t_norm=t_norm))
    ok, info = f(mu0)
    if not info['valid']:
        # lower mu0 until valid
        for dl in (1e-3, 1e-2, 0.1, 0.5, 1.0, 2.0):
            ok, info = f(mu0 - dl)
            if info['valid']: mu0 = mu0 - dl; break
        else:
            return None, info
    lows = sorted(c[0] for c in info['comps'])
    mu1 = mu0 + lows[k-1] - margin
    ok2, info2 = f(mu1)
    if ok2: return mu1, info2
    # fallback: step down
    for dl in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2):
        ok3, info3 = f(mu1 - dl)
        if ok3: return mu1 - dl, info3
    return None, info2

def ritz_upper(R, parity, target, vecs, k):
    A0, idx = R.A_block(parity, 'QW0'); n = len(idx)
    if target == 'M':
        v = [R.vcoef(parity, p) for p in idx]; sig = arb(-1)/2 if parity == 'odd' else arb(1)/2
    A = arb_mat(n, n)
    for i in range(n):
        for j in range(n):
            A[i, j] = A0[i, j] + (sig*v[i]*v[j] if target == 'M' else 0)
    V = arb_mat([[arb(float(vecs[i, j])) for j in range(k)] for i in range(n)])
    C = V.transpose()*A*V; Gm = V.transpose()*V
    compsC = fx_arb.eig_intervals(C); compsG = fx_arb.eig_intervals(Gm)
    cmax = max(h for (l, h, c) in compsC); gmin = min(l for (l, h, c) in compsG); gmax = max(h for (l, h, c) in compsG)
    assert gmin > 0
    return arb(cmax)/arb(gmin) if cmax > 0 else arb(cmax)/arb(gmax)

with open(outname, 'a') as fout:
    for lam2 in grid:
        t0 = time.time(); rec = dict(lam2=lam2, N=N, M=M, prime_mode=PMODE)
        tb, trows, tfar = fx_arb.certify_T_norm(log(lam2), K0=300, Kp=6000)
        t_norm = float(tb.upper()); rec['t_norm'] = t_norm; rec['t_rows_max'] = float(trows.upper()); rec['t_far'] = float(tfar.upper())
        C = fx.Engine(lam2, N); sC = C.spectra()
        so = sb.SectorBound(lam2, 'odd', N, M=M, t_norm=t_norm, target='QW0', prime_mode=PMODE); est_a2 = so.lower_bound(1); est_a3 = so.lower_bound(2)
        sm = sb.SectorBound(lam2, 'odd', N, M=M, t_norm=t_norm, target='M', prime_mode=PMODE); est_e2 = sm.lower_bound(1)
        sp = sb.SectorBound(lam2, 'even', N, M=M, t_norm=t_norm, target='M', prime_mode=PMODE); est_l2p = sp.lower_bound(2)
        se = sb.SectorBound(lam2, 'even', N, M=M, t_norm=t_norm, target='QW0', prime_mode=PMODE); est_l1p = se.lower_bound(2)
        rec['float_est'] = dict(alpha2=est_a2, alpha3=est_a3, eps2=est_e2, lam2p=est_l2p, lam1p=est_l1p)
        rec['ritz_C'] = {k: float(sC[k]) for k in ('mu0', 'lam1p', 'alpha2', 'alpha3', 'eps1', 'lam2p', 'eps2', 'lam2m')}
        R = fx_arb.RigEngine(lam2, N, M, prec=80, prime_mode=PMODE)
        rig = {}
        for (key, parity, target, k, est) in (('eps2', 'odd', 'M', 1, est_e2), ('lam2p', 'even', 'M', 2, est_l2p), ('alpha2', 'odd', 'QW0', 1, est_a2),
                                              ('alpha3', 'odd', 'QW0', 2, est_a3), ('lam1p', 'even', 'QW0', 2, est_l1p)):
            mu, info = bottom(R, parity, target, k, est, t_norm)
            rig[key] = dict(mu=mu, valid=info['valid'], dmin=float(info['dmin'].lower()), kappa=float(info['kappa'].upper()),
                            rbar=float(info['rbar'].upper()), sigbar=float(info['sigbar'].upper()), slack=(float(info['slack'].upper()) if 'slack' in info else None),
                            nneg=info.get('nneg_upper'), comps=[(l, h, c) for (l, h, c) in info.get('comps', [])[:3]])
        rec['rig_lower'] = rig
        Be, Bo = C.Be, C.Bo
        evV = C.sector_eigs(C.QW, 'even')[1]; odV = C.sector_eigs(C.QW, 'odd')[1]; od0V = C.sector_eigs(C.QW0, 'odd')[1]; ev0V = C.sector_eigs(C.QW0, 'even')[1]
        up = {}
        up['eps1'] = fl(R.rayleigh('even', 'M', list(Be.T @ evV[:, 0])))
        up['eps2'] = fl(R.rayleigh('odd', 'M', list(Bo.T @ odV[:, 0])))
        up['alpha2'] = fl(R.rayleigh('odd', 'QW0', list(Bo.T @ od0V[:, 0])))
        up['lam2p'] = fl(ritz_upper(R, 'even', 'M', Be.T @ evV[:, :2], 2))
        up['alpha3'] = fl(ritz_upper(R, 'odd', 'QW0', Bo.T @ od0V[:, :2], 2))
        up['lam1p'] = fl(ritz_upper(R, 'even', 'QW0', Be.T @ ev0V[:, :2], 2))
        rec['rig_upper'] = up
        EA = engA.Engine(lam2, NA); sA = EA.spectra()
        rec['engineA'] = {k: float(sA[k]) for k in ('mu0', 'lam1p', 'alpha2', 'alpha3', 'eps1', 'eps1b', 'eps2')}
        fc = fx_arb.finite_N_certificate(lam2, N)
        rec['finiteN'] = dict(even_simple=bool(fc['even_simple']), eps1_interval=fc['eps1_interval'], next_even_lo=fc['next_even_lo'], odd_lo=fc['odd_lo'])
        rec['time'] = time.time()-t0
        fout.write(json.dumps(rec) + '\n'); fout.flush()
        print(f"lam2={lam2} N={N}: t={t_norm:.5f} | eps2 in [{rig['eps2']['mu']}, {up['eps2'][1]:.7g}] (A {sA['eps2']:.7g}) | lam2(M+) in [{rig['lam2p']['mu']}, {up['lam2p'][1]:.6g}] (A {sA['eps1b']:.6g}) | "
              f"alpha2 in [{rig['alpha2']['mu']}, {up['alpha2'][1]:.7g}] (A {sA['alpha2']:.7g}) | alpha3 >= {rig['alpha3']['mu']} (up {up['alpha3'][1]:.5g}) | lam1p >= {rig['lam1p']['mu']} (up {up['lam1p'][1]:.5g}) | "
              f"eps1 <= {up['eps1'][1]:.6g} (A {sA['eps1']:.4g}) | Q_N even-simple: {fc['even_simple']} eps1N in {fc['eps1_interval']} | {rec['time']:.0f}s"); sys.stdout.flush()
