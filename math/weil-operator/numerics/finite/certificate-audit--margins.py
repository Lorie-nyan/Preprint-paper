# -*- coding: utf-8 -*-
"""Certificate audit (certificate-audit.md §2, conclusion B (b)): file-level rounding analysis of every certificate inequality stored in the corpus certificate files.
Reads the corpus (default: the corpus holding this file) or a re-run directory; no engine is executed.
Principle (round-to-nearest, normal range): a double f = RN(x) satisfies pred(f) <= x <= succ(f), |x - f| <= 2^-53 |x|.
So an upper end that python-flint reported by float(arb.upper()) is replaced by succ(f), a lower end reported the same way
by pred(f); lower bounds that are the exact double 'mu' fed into arb need no adjustment.  Every inequality is then
re-decided exactly on these adjusted doubles, and its relative margin is reported; for inertia counts the Gershgorin
component structure stored in the file is checked for sign-exactness (a component whose rounded lower end is >= 0 has an
exact lower end >= 0 unless the value underflows) and for the separation of the counted components from the rest."""
import json, math, sys, os
def _corpus_root():
    d = os.path.dirname(os.path.abspath(__file__))
    while not os.path.exists(os.path.join(d, 'records/audit_thirty/records.jsonl')):
        nd = os.path.dirname(d)
        if nd == d:
            raise SystemExit('corpus root (records/audit_thirty/records.jsonl) not found above ' + __file__)
        d = nd
    return d
C = sys.argv[1] if len(sys.argv) > 1 else _corpus_root()
U = 2.0**-52
succ = lambda x: math.nextafter(x, math.inf)
pred = lambda x: math.nextafter(x, -math.inf)
def rows(p): return [json.loads(l) for l in open(os.path.join(C, p)) if l.strip()]
def rel(lo, hi):  # relative margin of hi < lo  (i.e. (lo - hi)/max(|lo|,|hi|))
    return (lo - hi)/max(abs(lo), abs(hi))
out = {}
def report(name, items):
    """items: list of (label, U_adj, L_exact) meaning the certificate needs U_adj < L_exact"""
    ok = all(u < l for (_, u, l) in items)
    worst = min(items, key=lambda t: rel(t[2], t[1]))
    ratios = [l/u for (_, u, l) in items if u > 0]
    out[name] = dict(n=len(items), all_hold=ok, min_rel_margin=rel(worst[2], worst[1]), at=worst[0],
                     min_ratio=(min(ratios) if ratios else None))
    print(f"{name}: {len(items)} inequalities, all hold after outward adjustment: {ok}; "
          f"min relative margin {rel(worst[2], worst[1]):.4g} at {worst[0]} (vs 1 ulp ~ 2.2e-16)"
          + (f"; min ratio {min(ratios):.4g}" if ratios else ""))

def comps_check(comps, k, nneg):
    """True if the stored components certify nneg <= k-1 robustly: sign-exact lower ends, and every component with
       lower end < 0 separated from the next component by more than 2 ulps (or by a sign change)."""
    cs = sorted(comps, key=lambda t: t[0]); cnt = 0
    for i, (l, h, c) in enumerate(cs):
        if l < 0:
            cnt += c
            if i+1 < len(cs):
                l2 = cs[i+1][0]
                if not ((h < 0 <= l2) or (l2 - h > 2*U*max(abs(h), abs(l2)))): return False, 'separation'
            else: return False, 'next component not stored'
        elif 0 < abs(l) < 1e-300: return False, 'underflow'
    return (cnt == nneg and nneg <= k-1), 'ok'

# ---------------- block-lower-bound machine (audit_eight): A-WINDOW-CERTIFIED (1,3], gluing (5.3) ----------------
audit_eight = sorted(rows('route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl'), key=lambda r: r['lam2'])
items = []
for a, b in zip(audit_eight, audit_eight[1:]):
    e1 = succ(a['rig_upper']['eps1'][1]); lo = min(b['rig_lower']['eps2']['mu'], b['rig_lower']['lam2p']['mu'])
    items.append((f"[{a['lam2']},{b['lam2']}]", e1, lo))
report('audit_eight gluing (5.3)', items)
cc = []
for r in audit_eight:
    for key, k in (('eps2', 1), ('lam2p', 2), ('alpha2', 1), ('alpha3', 2), ('lam1p', 2)):
        if key not in r['rig_lower']: continue
        g = r['rig_lower'][key]; okc, why = comps_check(g['comps'], k, g.get('nneg', g.get('nneg_upper')))
        cc.append((r['lam2'], key, okc, why))
bad = [x for x in cc if not x[2]]
print(f"audit_eight lower-bound inertia counts: {len(cc)} certificates, component structure robust: {len(cc)-len(bad)}; not decidable from stored comps: {bad}")
out['audit_eight counts'] = dict(n=len(cc), robust=len(cc)-len(bad), undecided=bad)
items = []
for r in audit_eight:
    f = r['finiteN']; e = f['eps1_interval']
    items.append((f"{r['lam2']} N={r['N']}", succ(e[1]), pred(min(f['next_even_lo'], f['odd_lo']))))
report('audit_eight finite-N separation', items)

# ---------------- refined-tails machine (audit_nine): A-WINDOW-CERTIFIED [3,4.5], gluing with both upper bounds ----------------
audit_nine = {r['lam2']: r for r in rows('route-a/legacy/attempts/finite/refined-tails--certs.jsonl')}
gp = {r['lam2']: r for r in rows('route-a/legacy/attempts/finite/refined-tails--grep.jsonl')}
grid9 = [3.0, 3.2, 3.4, 3.6, 3.8, 4.0, 4.2, 4.4, 4.5]
for which in ('Fourier aug', 'poly J=30'):
    items = []
    for a, b in zip(grid9, grid9[1:]):
        up = audit_nine[a]['rig_upper']['eps1']['aug'] if which == 'Fourier aug' else gp[a]['J']['30']['upper']
        lo = min(audit_nine[b]['rig_lower']['eps2']['mu'], audit_nine[b]['rig_lower']['lam2p']['mu'])
        items.append((f"[{a},{b}]", succ(up), lo))
    report(f'audit_nine gluing (5.3), {which}', items)
cc = []
for lam2, r in audit_nine.items():
    for key, k in (('eps2', 1), ('lam2p', 2), ('alpha2', 1)):
        g = r['rig_lower'][key]; okc, why = comps_check(g['comps'], k, g['nneg_upper'])
        cc.append((lam2, key, okc, why))
    # upper bounds from components: the component that reaches count k must be separated from the next one
    for key, k in (('eps1', 1), ('eps2', 1), ('lam2p', 2), ('alpha2', 1)):
        cs = sorted(r['rig_upper'][key]['comps_aug']); tot = 0
        for i, (l, h, c) in enumerate(cs):
            tot += c
            if tot >= k:
                l2 = cs[i+1][0] if i+1 < len(cs) else None
                okc = l2 is not None and ((h < 0 <= l2) or (l2 - h > 2*U*max(abs(h), abs(l2))))
                cc.append((lam2, key + ' upper', okc, 'ok' if okc else 'separation')); break
bad = [x for x in cc if not x[2]]
print(f"audit_nine counts/upper components: {len(cc)} checks, robust: {len(cc)-len(bad)}; undecided: {bad}")
out['audit_nine counts'] = dict(n=len(cc), robust=len(cc)-len(bad), undecided=bad)
items = []
for lam2, r in audit_nine.items():
    f = r['finiteN']; e = f['eps1_interval']
    items.append((f"{lam2}", succ(e[1]), pred(min(f['next_even_lo'], f['odd_lo']))))
report('audit_nine finite-N separation', items)

# ---------------- gap window (G1) and ND pointwise ----------------
g = [r for r in rows('route-a/legacy/attempts/limit/gap-criterion-and-window--certs.jsonl')]
pick = {}
for r in g:
    if r['lam2'] <= 2.2 or r['lam2'] in (2.4, 2.6, 2.8, 3.0, 3.2) and r['N'] == 160 or (r['lam2'] == 3.4 and r['N'] == 320):
        if r['lam2'] == 2.4 and r['N'] != 160: continue
        pick[r['lam2']] = r
grid = sorted(pick)
print(f"gap grid ({len(grid)} points): {grid}")
report('GAP gluing (G1)', [(f"[{a},{b}]", succ(pick[a]['eps1_up']), pick[b]['mu2_lo']) for a, b in zip(grid, grid[1:])])
report('GAP pointwise', [(f"{a}", succ(pick[a]['eps1_up']), pick[a]['mu2_lo']) for a in grid])
report('ND pointwise (17 points)', [(f"{a}", succ(pick[a]['mu2_up']), pick[a]['l2M_lo']) for a in grid if a <= 3.2])

# ---------------- moment hierarchy audit_two ----------------
mm = rows('route-a/legacy/attempts/finite/moment-certificates--certs.jsonl')
items = []
for r in mm:
    # audit_two_upper is float(arb.upper()) of the ball computed with eps1 inflated by 2^-40; the verdict itself is bool(audit_two < 1) in arb
    items.append((f"{r['lam2']}", succ(r['audit_two_upper']), 1.0))
report('audit_two < 1 (moment, 7 points)', items)
infl = min(2.0**-40 - 2.0**-53 for _ in [0])
print(f"  (inflation 2^-40 = {2.0**-40:.3e} of eps1_upper exceeds the arf->float rounding 2^-53 by a factor {2.0**-40/2.0**-53:.0f})")
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'certificate-audit--margins.json'), 'w'), indent=1, default=str)
