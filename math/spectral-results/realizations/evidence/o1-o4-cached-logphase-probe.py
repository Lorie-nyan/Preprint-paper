"""Planning-only NUM probe of audit_thirty cached a_n, not a new Stieltjes computation.

Run: python cached-logphase-probe.py /absolute/path/to/verified/audit_thirty/NCG-RH
No write to the corpus. Prints all fits and provenance as JSON.
The same nuisance columns are used for c=0, c=log(2)/(2*pi), and fitted c.
No numerical output is a certified asymptotic or an independent review.
"""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar

root = Path(sys.argv[1])
path = root / 'attempts/A/semilocal/single-prime-resonance--sp-cache-a2.npy'
a = np.load(path, allow_pickle=False)
omega = 2 * np.arcsin(3/5)
candidate = np.log(2)/(2*np.pi)

def fit(lo, hi, c):
    n = np.arange(lo, hi, dtype=float)
    y = (a[lo:hi]-np.sqrt((n+0.5)*(n+1)))/np.sqrt(n)
    phase = omega*n+c*np.log(n)
    design = np.array([np.cos(phase), np.sin(phase), n**(-0.5),
                       n**(-0.5)*np.cos(2*phase), n**(-0.5)*np.sin(2*phase),
                       n**(-1)*np.cos(phase), n**(-1)*np.sin(phase)]).T
    coeff, _, rank, singular = np.linalg.lstsq(design,y,rcond=None)
    residual = design@coeff-y
    return {'c':float(c), 'amplitude':float(np.hypot(coeff[0],coeff[1])),
            'phase_constant':float(np.arctan2(-coeff[1],coeff[0])),
            'rms_normalized':float(np.sqrt(np.mean(residual**2))),
            'max_normalized':float(np.max(np.abs(residual))),
            'rank':int(rank), 'condition_number':float(singular[0]/singular[-1]),
            'coefficients':coeff.tolist()}

windows=[]
for lo, hi in [(100,400),(200,600),(300,1000),(500,1000)]:
    assert hi <= len(a)
    # One compact, declared search interval. This is a diagnostic, not global fitting proof.
    opt=minimize_scalar(lambda c:fit(lo,hi,c)['rms_normalized']**2,
                        bounds=(-0.1,0.3),method='bounded',options={'xatol':1e-11})
    windows.append({'window_inclusive_exclusive':[lo,hi],
                    'constant_phase':fit(lo,hi,0),
                    'predicted_logphase':fit(lo,hi,candidate),
                    'fitted_logphase':fit(lo,hi,opt.x), 'optimizer_success':bool(opt.success)})

print(json.dumps({'status':'NUM_planning_diagnostic_only',
    'source':str(path.relative_to(root)), 'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
    'cache_length':len(a), 'cache_dtype':str(a.dtype),
    'data_recomputed':False,'independent_review':False,
    'normalization':'(a_n-sqrt((n+1/2)(n+1)))/sqrt(n)',
    'nuisance_design':['n^-1/2','n^-1/2 cos(2 phase)','n^-1/2 sin(2 phase)',
                       'n^-1 cos(phase)','n^-1 sin(phase)'],
    'fit_interval_c':[-0.1,0.3], 'candidate_c':float(candidate),
    'candidate_amplitude':float(12/(5*np.sqrt(3*np.pi))*np.sqrt(np.log(2))),
    'numpy_version':np.__version__, 'windows':windows,
    'limitations':['uses archived float64 coefficients, not a fresh high precision computation',
                   'does not reproduce attachment n=8000 or its fit design',
                   'finite-window fits cannot refute a bare asymptotic O(1)',
                   'fitted c has an extra nonlinear parameter; RMS alone does not prove model truth',
                   'design and window dependence remain; no formal record is closed']},indent=2))
