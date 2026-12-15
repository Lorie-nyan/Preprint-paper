from pathlib import Path as _RepoPath
_REPOSITORY_ROOT = next(p for p in _RepoPath(__file__).resolve().parents
                        if (p / "records/audit_thirty/records.jsonl").is_file())
# route-a/legacy/attempts/finite/refined-tails--sectorblock.py (scratch name theorem_seventy_three_proto2.py, function sector_block only) -- float64 closed-form sector blocks on E_Mb (reference values, xi shapes); not load-bearing.
import os as _os, importlib.util as _ilu, sys as _sys
_HERE = str(_REPOSITORY_ROOT)  # repository root after route layout migration
def _load(name, fn):
    if name in _sys.modules: return _sys.modules[name]
    spec = _ilu.spec_from_file_location(name, _os.path.join(_HERE, fn)); m = _ilu.module_from_spec(spec); _sys.modules[name] = m; spec.loader.exec_module(m); return m
import numpy as np
from math import pi, sqrt, sinh, log
fx = _load('fx', 'route-a/legacy/attempts/finite/block-lower-bound--engine-c.py')

def sector_block(lam2, Mb, parity):
    E = fx.Engine(lam2, 2); L = E.L
    if parity == 'odd':
        n = np.arange(1, Mb+1); om = 2*pi*n/L; JJ = E.Jprime_total(n)
        nn = n[:, None].astype(float); mm = n[None, :].astype(float)
        with np.errstate(divide='ignore', invalid='ignore'):
            Q = ((-1.0)**(nn+mm))*(nn*JJ[None, :] - mm*JJ[:, None])/(pi*(mm**2 - nn**2))
        Q[np.arange(Mb), np.arange(Mb)] = (E.diag_arch(n) + E.diag_prime(n)) - JJ/(2*pi*n)
        v = -4*sqrt(2/L)*((-1.0)**n)*om*sinh(L/4)/(0.25+om**2); sig = -0.5
    else:
        n = np.arange(0, Mb+1); om = 2*pi*n/L; JJ = E.Jprime_total(n)
        nn = n[:, None].astype(float); mm = n[None, :].astype(float)
        with np.errstate(divide='ignore', invalid='ignore'):
            Q = ((-1.0)**(nn+mm))*(mm*JJ[None, :] - nn*JJ[:, None])/(pi*(mm**2 - nn**2))
        Q[0, :] /= sqrt(2); Q[:, 0] /= sqrt(2)
        dg = (E.diag_arch(n) + E.diag_prime(n)); dg[1:] += JJ[1:]/(2*pi*n[1:])
        Q[np.arange(Mb+1), np.arange(Mb+1)] = dg
        v = 2*sqrt(2/L)*((-1.0)**n)*sinh(L/4)/(0.25+om**2); v[0] = 8*sinh(L/4)/sqrt(L); sig = 0.5
    d = E.theta_arch(om)
    nu = [1 if 2*l > L else 2 for (l, c) in E.atoms]
    kap = (1.5721 if parity == 'odd' else 0.0) + sum(c*w for (l, c), w in zip(E.atoms, nu))
    return Q, v, sig, d, kap, n

