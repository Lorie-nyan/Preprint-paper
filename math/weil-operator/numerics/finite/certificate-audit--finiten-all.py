# -*- coding: utf-8 -*-
"""Certificate audit (certificate-audit.md §1): full re-run of the 35 finite-N certificates behind A-FINITE-N-INSTANCES (the 'finiteN' blocks of
route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl (24 points, block-lower-bound engine, 80 bits) and
route-a/legacy/attempts/finite/refined-tails--certs.jsonl (11 points, corrected engine, 100 bits)), first with the corpus engine
as is (nearest rounding: must reproduce the stored doubles), then with strict_patch installed (exact comparisons,
outward rounding: the verdict must not change).  usage:  python3 route-a/legacy/attempts/finite/certificate-audit--finiten-all.py OUT.jsonl"""
import os, sys, json, time, importlib.util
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
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel)); m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m; spec.loader.exec_module(m); return m
fxa8 = _load('fx_arb8', 'route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py')
fxa9 = _load('fx_arb', 'route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py')
audit_eight = [json.loads(l) for l in open(os.path.join(ROOT, 'route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl'))]
audit_nine = [json.loads(l) for l in open(os.path.join(ROOT, 'route-a/legacy/attempts/finite/refined-tails--certs.jsonl'))]
OUT = sys.argv[1]; T0 = time.time()
def key4(fc): return dict(even_simple=bool(fc['even_simple']), eps1_interval=[float(x) for x in fc['eps1_interval']],
                          next_even_lo=float(fc['next_even_lo']), odd_lo=float(fc['odd_lo']))
jobs = [('audit_eight', r['lam2'], r['N'], r['finiteN']) for r in audit_eight] + [('audit_nine', r['lam2'], r['N'], r['finiteN']) for r in audit_nine]
for mode in ('nearest', 'strict'):
    if mode == 'strict': SP.install(fxa8); SP.install(fxa9)
    for (src, lam2, N, rec) in jobs:
        t = time.time()
        fc = fxa8.finite_N_certificate(lam2, N) if src == 'audit_eight' else fxa9.finite_N_certificate(lam2, N, prec=100)
        new = key4(fc)
        old = dict(even_simple=rec['even_simple'], eps1_interval=list(rec['eps1_interval']), next_even_lo=rec['next_even_lo'], odd_lo=rec['odd_lo'])
        same = (repr(new) == repr(old))
        # strict verdict re-decided by exact comparison of the (outward-rounded) doubles
        d = dict(mode=mode, src=src, lam2=lam2, N=N, new=new, recorded=old, identical=same, secs=round(time.time()-t, 1))
        with open(OUT, 'a') as f: f.write(json.dumps(d) + "\n")
        print(f"[{time.time()-T0:6.0f}s] {mode} {src} lam2={lam2} N={N}: even_simple={new['even_simple']} identical_to_file={same}", flush=True)
