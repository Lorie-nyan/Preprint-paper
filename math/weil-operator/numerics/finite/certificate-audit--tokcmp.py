# -*- coding: utf-8 -*-
"""Token comparator of the certificate audit (certificate-audit.md §1).
  text mode : python3 tokcmp.py text REC OURS [--rec-from RE] [--rec-to RE] [--ours-from RE] [--ours-to RE] [--drop RE ...]
              numeric tokens (as printed) of the two sections are compared position by position after dropping
              lines that match any --drop regex (timing lines).  Leading '[  12.3s]' stamps are always removed.
  json mode : python3 tokcmp.py json REC.jsonl OURS.jsonl --key lam2[,N] [--skip time,timing,secs]
              records are matched on the key fields; every leaf value is compared by repr (floats exactly as stored)."""
import re, sys, json

NUM = re.compile(r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?')
STAMP = re.compile(r'^\[\s*[\d.]+s\]\s*')

def section(text, a, b):
    lines = text.splitlines()
    if a:
        i = next((k for k, l in enumerate(lines) if re.search(a, l)), None)
        if i is None: raise SystemExit(f"from-regex {a!r} not found")
        lines = lines[i:]
    if b:
        j = next((k for k, l in enumerate(lines) if k > 0 and re.search(b, l)), None)
        if j is not None: lines = lines[:j]
    return lines

def tokens(lines, drops):
    out = []
    for l in lines:
        l = STAMP.sub('', l)
        if any(re.search(d, l) for d in drops): continue
        out += NUM.findall(l)
    return out

def opt(name, default=None, multi=False):
    vals = [sys.argv[i+1] for i, x in enumerate(sys.argv) if x == name and i+1 < len(sys.argv)]
    return vals if multi else (vals[0] if vals else default)

def flatten(x, p=''):
    if isinstance(x, dict):
        for k, v in x.items(): yield from flatten(v, f"{p}.{k}" if p else str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from flatten(v, f"{p}[{i}]")
    else:
        yield p, x

mode = sys.argv[1]
if mode == 'text':
    rec = section(open(sys.argv[2], encoding='utf-8').read(), opt('--rec-from'), opt('--rec-to'))
    ours = section(open(sys.argv[3], encoding='utf-8').read(), opt('--ours-from'), opt('--ours-to'))
    drops = opt('--drop', multi=True)
    tr, to = tokens(rec, drops), tokens(ours, drops)
    same = sum(1 for a, b in zip(tr, to) if a == b)
    print(f"numeric tokens: recorded {len(tr)}, rerun {len(to)}; identical as printed (positionwise): {same}/{max(len(tr), len(to))}")
    for k, (a, b) in enumerate(zip(tr, to)):
        if a != b: print(f"  token {k}: recorded {a}  rerun {b}")
    if len(tr) != len(to): print("  LENGTH MISMATCH")
elif mode == 'json':
    keys = opt('--key', 'lam2').split(','); skip = set((opt('--skip', 'time,timing,secs')).split(','))
    R = [json.loads(l) for l in open(sys.argv[2]) if l.strip()]
    O = [json.loads(l) for l in open(sys.argv[3]) if l.strip()]
    tot = same = 0; diffs = []
    for o in O:
        k = tuple(o.get(x) for x in keys)
        r = next((x for x in R if tuple(x.get(y) for y in keys) == k), None)
        if r is None: print(f"  no recorded record for {k}"); continue
        fr = {p: v for p, v in flatten(r) if p.split('.')[0].split('[')[0] not in skip}
        fo = {p: v for p, v in flatten(o) if p.split('.')[0].split('[')[0] not in skip}
        for p in sorted(set(fr) | set(fo)):
            tot += 1
            if repr(fr.get(p, '<missing>')) == repr(fo.get(p, '<missing>')): same += 1
            else: diffs.append((k, p, fr.get(p, '<missing>'), fo.get(p, '<missing>')))
        print(f"  record {k}: compared")
    print(f"leaf values: {tot}, identical: {same}")
    for d in diffs[:60]: print("  DIFF", d)
    if len(diffs) > 60: print(f"  ... {len(diffs)-60} more")
