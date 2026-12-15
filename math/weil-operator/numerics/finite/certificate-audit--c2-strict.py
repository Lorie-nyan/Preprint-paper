# -*- coding: utf-8 -*-
"""Certificate audit (certificate-audit.md §2, conclusion B (c)): strict re-evaluation of recorded certificates at their load-bearing points.
usage (any working directory; the corpus root is found from this file):  python3 route-a/legacy/attempts/finite/certificate-audit--c2-strict.py OUT.jsonl TASK [TASK ...]
TASKS
  audit_eight:LAM2        block-lower-bound (audit_eight) record of route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl (block-lower-bound--engine-c-arb.py)
  audit_nine:LAM2        refined-tails (audit_nine) record of route-a/legacy/attempts/finite/refined-tails--certs.jsonl (refined-tails--engine-c-arb2.py)
  gap:LAM2:N     record of route-a/legacy/attempts/limit/gap-criterion-and-window--certs.jsonl (block-lower-bound engine, unchanged)
  mom:LAM2       record of route-a/legacy/attempts/finite/moment-certificates--certs.jsonl (R_2 < 1, recomputed WITHOUT the 2^-40 inflation)
  ctl8           block-lower-bound (audit_eight) control object (block-lower-bound--checks.py audit_eight-3)
Method: the engines are loaded from the corpus and strict_patch.install() replaces RigEngine.count_negative_upper by
the exact-comparison / outward-rounding version BEFORE anything is computed.  Every recorded lower bound (the float mu
for which the file says 'certified') is re-certified at that very mu; every recorded upper bound is recomputed from the
same trial vectors and converted with to_float_up (smallest double >= the arb upper end); every decisive inequality is
then decided by an exact comparison of doubles (arb of a double is exact)."""
import os, sys, json, time, importlib.util, math
import numpy as np
from math import pi, log, sqrt
from flint import arb, arb_mat, ctx
def _corpus_root():
    """Walk up from this file to the corpus root (the directory holding records/audit_thirty/records.jsonl); attempts/README.md rule 6."""
    d = os.path.dirname(os.path.abspath(__file__))
    while not os.path.exists(os.path.join(d, 'records/audit_thirty/records.jsonl')):
        nd = os.path.dirname(d)
        if nd == d:
            raise SystemExit('corpus root (records/audit_thirty/records.jsonl) not found above ' + __file__)
        d = nd
    return d
ROOT = _corpus_root()
_sp_spec = importlib.util.spec_from_file_location('strict_patch', os.path.join(ROOT, 'route-a/legacy/attempts/finite/certificate-audit--strict-patch.py'))
SP = importlib.util.module_from_spec(_sp_spec); _sp_spec.loader.exec_module(SP)

def _load(name, rel):
    if name in sys.modules: return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel)); m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m; spec.loader.exec_module(m); return m
fx = _load('fx', 'route-a/legacy/attempts/finite/block-lower-bound--engine-c.py')
fxa8 = _load('fx_arb8', 'route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py'); SP.install(fxa8)
fxa9 = _load('fx_arb', 'route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py'); SP.install(fxa9)
RigEngine2 = _load('fx_arb2', 'route-a/legacy/attempts/finite/refined-tails--engine-c-arb2.py').RigEngine2
sector_block = _load('sectorblock', 'route-a/legacy/attempts/finite/refined-tails--sectorblock.py').sector_block
OUT = sys.argv[1]; TASKS = sys.argv[2:]
T0 = time.time()
def say(*a): print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)
def lt(a, b): return bool(arb(a) < arb(b))          # exact comparison of two doubles
def ulps(a, b):                                        # how many doubles from a up to b (b >= a >= 0 expected)
    n = 0; x = a
    while x < b and n < 1000: x = math.nextafter(x, math.inf); n += 1
    return n if x == b else None
def rows(path): return [json.loads(l) for l in open(os.path.join(ROOT, path)) if l.strip()]
def emit(d):
    d['secs'] = round(time.time()-T0, 1)
    with open(OUT, 'a') as f: f.write(json.dumps(d) + "\n")

def upper_cmp(name, strict, recorded):
    rel = (strict - recorded)/abs(recorded) if recorded != 0 else float('nan')
    u = ulps(recorded, strict) if strict >= recorded else None
    say(f"    {name}: recorded {recorded!r}  strict {strict!r}  strict>=recorded: {strict >= recorded}  (ulps {u}, rel {rel:.2e})")
    return dict(recorded=recorded, strict=strict, ge=strict >= recorded, ulps=u)

def finite_cmp(fc, rec_fn):
    d = dict(even_simple=bool(fc['even_simple']), eps1_interval=list(fc['eps1_interval']), next_even_lo=fc['next_even_lo'], odd_lo=fc['odd_lo'])
    rf = dict(even_simple=rec_fn['even_simple'], eps1_interval=list(rec_fn['eps1_interval']), next_even_lo=rec_fn['next_even_lo'], odd_lo=rec_fn['odd_lo'])
    say(f"    finite-N strict: {d}\n              recorded: {rf}")
    return dict(strict=d, recorded=rf)

for task in TASKS:
    kind, *par = task.split(':')
    if kind == 'audit_eight':
        lam2 = float(par[0]); rec = next(r for r in rows('route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl') if r['lam2'] == lam2)
        N, M, tn_file = rec['N'], rec['M'], rec['t_norm']
        tb, _, _ = fxa8.certify_T_norm(log(lam2), K0=300, Kp=6000); tn = SP.to_float_up(tb)   # outward-rounded corner norm
        say(f"audit_eight lam2={lam2} N={N} M={M} t_file={tn_file!r} t_strict={tn!r} (file value rounded up already: {tn == tn_file})")
        R = fxa8.RigEngine(lam2, N, M, prec=80, prime_mode=rec.get('prime_mode', 'norm'))
        out = dict(task=task, t_file=tn_file, t_strict=tn, lower={}, upper={})
        for key, (parity, target, k) in dict(eps2=('odd', 'M', 1), lam2p=('even', 'M', 2), alpha2=('odd', 'QW0', 1),
                                             alpha3=('odd', 'QW0', 2), lam1p=('even', 'QW0', 2)).items():
            if key not in rec['rig_lower']: continue
            mu = rec['rig_lower'][key]['mu']
            ok, info = R.certify_rank1(parity, k, mu, t_norm=tn) if target == 'M' else R.certify(parity, 'QW0', k, mu, t_norm=tn)
            out['lower'][key] = dict(mu=mu, ok_strict=bool(ok), nneg_strict=info.get('nneg_upper'), nneg_file=rec['rig_lower'][key]['nneg'])
            say(f"    {key} >= {mu!r}: strict ok={ok} nneg={info.get('nneg_upper')} (file {rec['rig_lower'][key]['nneg']})")
        C = fx.Engine(lam2, N); evV = C.sector_eigs(C.QW, 'even')[1]; odV = C.sector_eigs(C.QW, 'odd')[1]
        out['upper']['eps1'] = upper_cmp('eps1', SP.to_float_up(R.rayleigh('even', 'M', list(C.Be.T @ evV[:, 0]))), rec['rig_upper']['eps1'][1])
        out['upper']['eps2'] = upper_cmp('eps2', SP.to_float_up(R.rayleigh('odd', 'M', list(C.Bo.T @ odV[:, 0]))), rec['rig_upper']['eps2'][1])
        out['finiteN'] = finite_cmp(fxa8.finite_N_certificate(lam2, N), rec['finiteN'])
        emit(out)
    elif kind == 'audit_nine':
        lam2 = float(par[0]); rec = next(r for r in rows('route-a/legacy/attempts/finite/refined-tails--certs.jsonl') if r['lam2'] == lam2)
        N, M, J, MXI, MB, tn = rec['N'], rec['M'], rec['J'], rec['MXI'], rec['MB'], rec['t_norm']; say(f"audit_nine lam2={lam2} N={N} M={M}")
        out = dict(task=task, lower={}, upper={})
        for key, (parity, target, k) in dict(eps2=('odd', 'M', 1), lam2p=('even', 'M', 2), alpha2=('odd', 'QW0', 1)).items():
            mu = rec['rig_lower'][key]['mu']
            ok, info = RigEngine2(lam2, N, M, prec=100, J=J).certify2(parity, target, k, mu, tn)
            out['lower'][key] = dict(mu=mu, ok_strict=bool(ok), nneg_strict=info.get('nneg_upper'), nneg_file=rec['rig_lower'][key]['nneg_upper'])
            say(f"    {key} >= {mu!r}: strict ok={ok} nneg={info.get('nneg_upper')} (file {rec['rig_lower'][key]['nneg_upper']})")
        # xi shapes exactly as refined-tails--certs.py
        E = fx.Engine(lam2, 2); shapes = {}
        for parity in ('odd', 'even'):
            Q, v, sig, d, kap, n = sector_block(lam2, MB, parity); JJ = E.Jprime_total(n)
            for target in ('QW0', 'M'):
                T = Q + (sig*np.outer(v, v) if target == 'M' else 0.0); w, V = np.linalg.eigh(T); diag = np.diag(T)
                for k in (1, 2):
                    lam0 = w[k-1]; xi = {}
                    for i, m in enumerate(n):
                        if N < m <= MXI:
                            xi[int(m)] = ((-1.0)**m)/(pi*m*(diag[i] - lam0)) if parity == 'odd' else ((-1.0)**m)*JJ[i]/(pi*m*(diag[i] - lam0))
                    nrm = np.sqrt(sum(x*x for x in xi.values())); shapes[(parity, target, k)] = {m: arb(float(x/nrm)) for m, x in xi.items()}
        for key, (parity, target, k) in dict(eps1=('even', 'M', 1), eps2=('odd', 'M', 1), lam2p=('even', 'M', 2), alpha2=('odd', 'QW0', 1)).items():
            up, comps, _ = RigEngine2(lam2, N, M, prec=100, J=J, Mxi=MXI, xi=shapes[(parity, target, k)]).ritz_aug(parity, target, k)
            out['upper'][key] = upper_cmp(key + ' (aug)', up, rec['rig_upper'][key]['aug'])
        rf = rec['finiteN']
        fc = fxa9.finite_N_certificate(lam2, N, prec=100)
        out['finiteN'] = finite_cmp(fc, dict(even_simple=rf['even_simple'], eps1_interval=rf['eps1_interval'], next_even_lo=rf['next_even_lo'], odd_lo=rf['odd_lo']))
        emit(out)
    elif kind == 'gap':
        lam2 = float(par[0]); N = int(par[1])
        rec = next(r for r in rows('route-a/legacy/attempts/limit/gap-criterion-and-window--certs.jsonl') if r['lam2'] == lam2 and r['N'] == N)
        M, tn_file = rec['M'], rec['t_norm']
        tb, _, _ = fxa8.certify_T_norm(log(lam2), K0=300, Kp=6000, prec=rec['prec']); tn = SP.to_float_up(tb)
        say(f"gap lam2={lam2} N={N} M={M} t_file={tn_file!r} t_strict={tn!r} (file value rounded up already: {tn == tn_file})")
        R = fxa8.RigEngine(lam2, N, M, prec=rec['prec'], prime_mode='norm')
        ok1, i1 = R.certify('even', 'QW0', 2, rec['mu2_lo'], t_norm=tn)
        ok2, i2 = R.certify_rank1('even', 2, rec['l2M_lo'], t_norm=tn)
        C = fx.Engine(lam2, N); ev0 = C.sector_eigs(C.QW0, 'even'); evM = C.sector_eigs(C.QW, 'even')
        e1 = SP.to_float_up(R.rayleigh('even', 'M', list(C.Be.T @ evM[1][:, 0])))
        # mu2_up: 2-dim Rayleigh-Ritz exactly as in gap-criterion-and-window--certs.py, with strict components
        A0, idx = R.A_block('even', 'QW0'); n = len(idx); vecs = C.Be.T @ ev0[1][:, :2]
        V = arb_mat([[arb(float(vecs[i, j])) for j in range(2)] for i in range(n)])
        Cm = V.transpose()*A0*V; Gm = V.transpose()*V
        cC = fxa8.eig_intervals(Cm); cG = fxa8.eig_intervals(Gm)
        cmax = max(h for (l, h, c) in cC); gmin = min(l for (l, h, c) in cG); gmax = max(h for (l, h, c) in cG)
        assert gmin > 0
        mu2_up = SP.to_float_up(arb(cmax)/arb(gmin) if cmax > 0 else arb(cmax)/arb(gmax))
        out = dict(task=task, t_file=tn_file, t_strict=tn, mu2_lo=dict(mu=rec['mu2_lo'], ok_strict=bool(ok1), nneg=i1.get('nneg_upper')),
                   l2M_lo=dict(mu=rec['l2M_lo'], ok_strict=bool(ok2), nneg=i2.get('nneg_upper')))
        say(f"    mu2 >= {rec['mu2_lo']!r}: strict ok={ok1};  lam2(M+) >= {rec['l2M_lo']!r}: strict ok={ok2}")
        out['eps1_up'] = upper_cmp('eps1_up', e1, rec['eps1_up']); out['mu2_up'] = upper_cmp('mu2_up', mu2_up, rec['mu2_up'])
        out['ND_pointwise_strict'] = lt(mu2_up, rec['l2M_lo']); out['GAP_pointwise_strict'] = lt(e1, rec['mu2_lo'])
        say(f"    pointwise (exact comparison of strict doubles): GAP {out['GAP_pointwise_strict']}  ND {out['ND_pointwise_strict']} (factor {rec['l2M_lo']/mu2_up:.6f})")
        emit(out)
    elif kind == 'mom':
        lam2 = float(par[0]); rec = next(r for r in rows('route-a/legacy/attempts/finite/moment-certificates--certs.jsonl') if r['lam2'] == lam2)
        N, M, J, MXI, MB, tn = rec['N'], rec['M'], rec['J'], rec['MXI'], rec['MB'], rec['t_norm']; say(f"mom lam2={lam2}")
        mu = rec['alpha2_lower']['mu']
        ok, info = RigEngine2(lam2, N, M, prec=100, J=J).certify2('odd', 'QW0', 1, mu, tn)
        say(f"    alpha2 >= {mu!r}: strict ok={ok} nneg={info.get('nneg_upper')}")
        Q, v, sig, d, kap, n = sector_block(lam2, MB, 'even'); JJ = fx.Engine(lam2, 2).Jprime_total(n)
        T = Q + sig*np.outer(v, v); w, V = np.linalg.eigh(T); diag = np.diag(T); xi = {}
        for i, m in enumerate(n):
            if N < m <= MXI: xi[int(m)] = ((-1.0)**m)*JJ[i]/(pi*m*(diag[i] - w[0]))
        nrm = np.sqrt(sum(x*x for x in xi.values())); xi = {m: arb(float(x/nrm)) for m, x in xi.items()}
        up, comps, _ = RigEngine2(lam2, N, M, prec=100, J=J, Mxi=MXI, xi=xi).ritz_aug('even', 'M', 1)
        ucmp = upper_cmp('eps1 (aug)', up, rec['eps1_upper']['aug'])
        MomentEngine = _load('m2_engine', 'route-a/legacy/attempts/finite/moment-certificates--engine-m.py').MomentEngine
        ME = MomentEngine(lam2, 256); m0 = ME.m0; m1 = ME.m1_closed(); m2 = ME.m2()
        ctx.prec = 256
        al = arb(mu); ep = arb(up)                        # strict upper, NO 2^-40 inflation
        c = al - ep; t1 = m1 - al*m0; t2 = m2 - 2*al*m1 + al*al*m0
        s1 = t2/t1; w1 = t1*t1/t2; w0 = m0 - w1; audit_two = (w0/c + w1/(s1 + c))/2
        okR = bool(c > 0) and bool(t1 > 0) and bool(t2 > 0) and bool(audit_two < 1)
        say(f"    audit_two (strict eps1, no inflation) = {audit_two.str(15, radius=True)}  < 1 certified: {okR};  recorded audit_two_upper {rec['audit_two_upper']!r}")
        ctx.prec = 100
        emit(dict(task=task, alpha2=dict(mu=mu, ok_strict=bool(ok)), eps1=ucmp, audit_two_upper_strict=SP.to_float_up(audit_two), audit_two_certified=okR, audit_two_upper_file=rec['audit_two_upper']))
    elif kind == 'ctl8':
        lam2 = 2.3; N = 60; M = 8000; say("ctl8: block-lower-bound control object (audit_eight-3)")
        atoms_f = [(log(2.2), log(2.2)/sqrt(2.2))]; atoms_lc = [(arb(2.2).log(), arb(2.2).log()/arb(2.2).sqrt())]
        tb, _, _ = fxa8.certify_T_norm(log(lam2), K0=300, Kp=6000); t_norm = SP.to_float_up(tb)
        C = fx.Engine(lam2, N, atoms=atoms_f); sC = C.spectra()
        R = fxa8.RigEngine(lam2, N, M, atoms_lc=atoms_lc, prime_mode='norm')
        odV = C.sector_eigs(C.QW, 'odd')[1]
        up_e2 = SP.to_float_up(R.rayleigh('odd', 'M', list(C.Bo.T @ odV[:, 0])))
        lo_e1 = None
        for mu in (sC['eps1'] - 2e-4, sC['eps1'] - 5e-4, sC['eps1'] - 1e-3):
            ok, info = R.certify_rank1('even', 1, mu, t_norm=t_norm)
            if ok: lo_e1 = float(mu); break
        v = (lo_e1 is not None) and lt(up_e2, lo_e1)
        say(f"    strict: eps2 <= {up_e2!r} ; eps1 >= {lo_e1!r} ; A1(ii) FALSE certified (exact comparison): {v}")
        emit(dict(task=task, eps2_upper_strict=up_e2, eps1_lower=lo_e1, a1_false_certified=v, t_norm=t_norm))
say("all done")
