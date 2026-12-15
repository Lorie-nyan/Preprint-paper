#!/usr/bin/env python3
"""Pure Archimedean contact: Fourier Ritz and rigorous infinite Schur bounds.

Uses the calibrated scalar formulas of A-SECTOR-STRUCTURE and the exact
rank-one Schur bound of A-BLOCK-LOWER-BOUND. All comparisons deciding the
certificate use Arb balls; float eigenvectors select exact trial matrices.
The local Schur implementation replaces floating extremum selections with
exact endpoint bounds and checks every complement denominator.
"""
from pathlib import Path as _RepoPath
_REPOSITORY_ROOT = next(p for p in _RepoPath(__file__).resolve().parents
                        if (p / "records/audit_thirty/records.jsonl").is_file())
import sys
sys.dont_write_bytecode = True
import argparse
import importlib.util
from pathlib import Path
import numpy as np
import flint
from flint import arb, arb_mat, ctx


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def upper_max(values):
    endpoints = [v.upper() for v in values]
    result = endpoints[0]
    for endpoint in endpoints[1:]:
        if endpoint > result:
            result = endpoint
    return result


def lower_min(values):
    endpoints = [v.lower() for v in values]
    result = endpoints[0]
    for endpoint in endpoints[1:]:
        if endpoint < result:
            result = endpoint
    return result


def corner_bound(L):
    """A-CORNER-NORM: every explicit row and the remaining rows < 63/40."""
    K0, Kp = 300, 6000
    target = arb(63)/40
    b = [arb(2*k)+arb(1)/2 for k in range(Kp+1)]
    e = [(-bk*L).exp() for bk in b]
    q = [1/(1-ek).sqrt() for ek in e]
    p = [1/(arb(k)+arb(1)/2).sqrt() for k in range(Kp+1)]
    margins = []
    for k in range(K0+1):
        acc = arb(0)
        for j in range(Kp+1):
            if j == k:
                g = ((1-e[k]**2)/(2*b[k])-L*e[k])/(1-e[k])
            else:
                g = ((1-e[k]*e[j])/(b[k]+b[j])-(e[j]-e[k])/(b[k]-b[j]))*q[k]*q[j]
            acc += g*p[j]
        gamma = (1+e[k])/(1-e[k]).sqrt()
        if k == 0:
            tail = gamma/(arb(Kp)+arb(1)/2).sqrt()
        else:
            tail = gamma*(arb.pi()/2-((arb(Kp)+arb(1)/2)/k).sqrt().atan())/arb(k).sqrt()
        row = (acc+tail)/p[k]
        require(row < target, 'corner row '+str(k))
        margins.append(target-row)
    k = K0+1
    far = (1+e[k])/(1-e[k]).sqrt()*arb.pi()/2*(1+arb(1)/(2*k)).sqrt()
    require(far < target, 'all remaining corner rows')
    margins.append(target-far)
    print('corner t=63/40 K0=300 Kp=6000 margin >=', lower_min(margins).str(12), flush=True)
    return target

def schur_rankone(self, parity, mu, t_norm=1.575):
    """Target T = Q^sector + sigma |v><v| (sigma = -1/2 odd/N, +1/2 even/P).  With Qt = [[A,B],[B^T, Lambda']],
       Lambda' = diag(d_m - kappa), kappa = t + 2 sum c (odd) / 2 sum c (even), T >= Qt + sigma|v><v| =: Tt.  For mu with
       D = Lambda' - mu + sigma v2 v2^T > 0:  #{eig(Tt) < mu} = n_-(G), G = A + sigma v1v1^T - mu - Btilde D^{-1} Btilde^T,
       Btilde = B + sigma v1 v2^T.  Sherman-Morrison gives (Lambda := Lambda' - mu, q = v2^T Lambda^{-1} v2, w = B Lambda^{-1} v2,
       S = B Lambda^{-1} B^T):
         G = A + sigma v1v1^T - mu - S - sigma (w v1^T + v1 w^T) - sigma^2 q v1v1^T + (sigma/(1+sigma q)) z z^T,  z = w + sigma q v1.
       Returns an arb_mat Gbar <= G (PSD order) with rigorous tails, and info (valid iff D > 0 certified)."""
    mu = arb(mu); pi = self.pi
    A, idx = self.A_block(parity, 'QW0')
    kap = self.kappa(parity, t_norm, 'QW0')
    idx = list(range(1, self.N+1)) if parity == 'odd' else list(range(0, self.N+1))
    Nn = len(idx)
    sigma = arb(-1)/2 if parity == 'odd' else arb(1)/2
    v1 = [self.vcoef(parity, p) for p in idx]
    dlo_far = self.theta_arch(self.M+1) - (2*self.sumc if self.prime_mode == 'cos' else 0) - kap - mu
    # chunked accumulation over m = N+1..M of  S = sum b_m b_m^T/(d_m-kap-mu),  w = sum b_m v_m/(...),  q = sum v_m^2/(...)
    S = arb_mat(Nn, Nn); wM = [arb(0)]*Nn; qM = arb(0); dmin = (self.theta_arch(self.N+1) - kap - mu).lower()
    require(dmin > 0, 'complement diagonal floor')
    require(dlo_far > 0, 'far complement floor')
    CH = getattr(self, 'chunk', 4000)
    pi = self.pi; s2 = arb(2).sqrt(); JJn = [self.JJ(p) for p in idx]
    for m0 in range(self.N+1, self.M+1, CH):
        ms = list(range(m0, min(m0+CH, self.M+1))); Mm = len(ms)   # each explicit complement mode occurs once
        B = arb_mat(Nn, Mm); Bw = arb_mat(Nn, Mm)
        v2 = [self.vcoef(parity, m) for m in ms]
        dvals = [self.d(m) - kap - mu for m in ms]
        for j, m in enumerate(ms):
            JJm = self.JJ(m); m2 = arb(m)**2; wj = 1/dvals[j]
            require(dvals[j] >= dmin, 'each complement denominator above certified floor')
            for i, p in enumerate(idx):
                sgn = -1 if (p+m) % 2 else 1
                if parity == 'odd':
                    val = sgn*(p*JJm - m*JJn[i])/(pi*(m2 - arb(p)**2))
                else:
                    val = sgn*(m*JJm - p*JJn[i])/(pi*(m2 - arb(p)**2))
                    if p == 0: val = val/s2
                B[i, j] = val; Bw[i, j] = val*wj
        S = S + Bw*B.transpose()
        for i in range(Nn):
            wM[i] = wM[i] + sum((Bw[i, j]*v2[j] for j in range(Mm)), arb(0))
        qM = qM + sum((v2[j]**2/dvals[j] for j in range(Mm)), arb(0))
        self._JJ = {k: v for k, v in self._JJ.items() if k <= self.N or k > self.M}  # free memory
        self._theta = {k: v for k, v in self._theta.items() if k <= self.N or k > self.M}
        self._om = {k: v for k, v in self._om.items() if k <= self.N or k > self.M}
    valid = bool(dmin.lower() > 0)
    # ---- far-tail bounds (m > M) ----
    JJfar = self.JJ_far_bound()
    L = self.L; sh = (self.a/2).sinh()
    sum_n2 = sum((arb(p)**2 for p in idx), arb(0))
    JJstar = upper_max([JJfar] + [abs(self.JJ(p)) for p in idx])
    rnorm_c = JJstar*sum_n2.sqrt()/pi                          # ||r_m|| <= rnorm_c/(m (m-N))
    Mq = arb(self.M); MN = arb(self.M - self.N)
    if parity == 'odd':
        u = [(-1 if p % 2 else 1)*self.JJ(p) for p in idx]; unorm = sum((x**2 for x in u), arb(0)).sqrt()
        sigbar = 1/(pi**2*Mq*dlo_far)
        nu = 4*(2/L).sqrt()*sh                                  # |v_m| <= nu/w_m = nu L/(2 pi m)
        # ||b_m|| <= unorm/(pi m) + rnorm_c/(m(m-N));  sum_{m>M} 1/m^2 <= 1/M,  sum 1/(m^2 (m-N)) <= 1/(M(M-N))
        eps_w = (nu*L/(2*pi))*(unorm/(pi*Mq) + rnorm_c/(Mq*MN))/dlo_far
        eps_q = (nu*L/(2*pi))**2/(Mq*dlo_far)
    else:
        s2 = arb(2).sqrt()
        u = [((-1 if p % 2 else 1) if p > 0 else 1/s2) for p in idx]; enorm = sum((x**2 for x in u), arb(0)).sqrt()
        unorm = enorm*JJfar
        sigbar = JJfar**2/(pi**2*Mq*dlo_far)
        nu = 2*(2/L).sqrt()*sh                                  # |v_m| <= nu/w_m^2 = nu L^2/(4 pi^2 m^2)
        # sum_{m>M} 1/m^3 <= 1/(2M^2),  sum 1/(m^3 (m-N)) <= 1/(2 M^2 (M-N)),  sum 1/m^4 <= 1/(3 M^3)
        eps_w = (nu*L**2/(4*pi**2))*(unorm/(pi*2*Mq**2) + rnorm_c/(2*Mq**2*MN))/dlo_far
        eps_q = (nu*L**2/(4*pi**2))**2/(3*Mq**3*dlo_far)
    rbar = (2*unorm*rnorm_c/pi/(Mq*MN) + rnorm_c**2/(Mq*MN**2))/dlo_far
    v1n = sum((x**2 for x in v1), arb(0)).sqrt()
    # D > 0 certification for sigma < 0:  1 + sigma q > 0 with q <= qM + eps_q
    q_hi = qM + eps_q; q_lo = qM
    if parity == 'odd':
        valid = valid and bool((1 + sigma*q_hi).lower() > 0)
    zM = [wM[i] + sigma*qM*v1[i] for i in range(Nn)]
    zMn = sum((x**2 for x in zM), arb(0)).sqrt()
    eps_z = eps_w + abs(sigma)*eps_q*v1n
    # coefficient c = sigma/(1+sigma q): odd: negative, |c| <= (1/2)/(1 - q_hi/2) ; even: positive, in [ (1/2)/(1+q_hi/2), (1/2)/(1+q_lo/2) ]
    if parity == 'odd':
        c_abs_hi = (arb(1)/2)/(1 - q_hi/2)
        c_pos_lo = arb(0); c_neg_hi = c_abs_hi
    else:
        c_pos_lo = (arb(1)/2)/(1 + q_hi/2); c_neg_hi = (arb(1)/2)/(1 + q_lo/2)
    # scalar slack collected on the diagonal:
    slack = rbar + 2*abs(sigma)*eps_w*v1n + sigma**2*eps_q*v1n**2 + c_neg_hi*(2*zMn*eps_z + eps_z**2)
    G = arb_mat(Nn, Nn)
    for i in range(Nn):
        for j in range(Nn):
            val = A[i, j] + sigma*v1[i]*v1[j] - S[i, j] - sigbar*u[i]*u[j] - sigma*(wM[i]*v1[j] + v1[i]*wM[j]) - sigma**2*qM*v1[i]*v1[j]
            if parity == 'odd':
                val = val - c_abs_hi*zM[i]*zM[j]            # c z z^T with c < 0: use |c| upper bound times z_M z_M^T  (z_M z_M^T PSD)
            else:
                val = val + c_pos_lo*zM[i]*zM[j]
            if i == j: val = val - mu - slack
            G[i, j] = val
    info = dict(valid=valid, dmin=dmin, kappa=kap, rbar=rbar, sigbar=sigbar, eps_w=eps_w, eps_q=eps_q, qM=qM, slack=slack, idx=idx)
    return G, info


def positive_congruence(G):
    n = G.nrows()
    mid = np.array([[float(G[i,j].mid()) for j in range(n)] for i in range(n)])
    _, vectors = np.linalg.eigh((mid+mid.T)/2)
    V = arb_mat([[arb(float(x)) for x in row] for row in vectors])
    gram = V.transpose()*V
    rows = [sum((abs(gram[i,j]-(1 if i==j else 0)) for j in range(n)), arb(0)) for i in range(n)]
    require(all(x < 1 for x in rows), 'congruence invertibility')
    F = V.transpose()*G*V
    margins = [F[i,i]-sum((abs(F[i,j]) for j in range(n) if j!=i),arb(0)) for i in range(n)]
    require(all(x > 0 for x in margins), 'positive congruent Gershgorin intervals')
    return lower_min(margins)


def ritz_upper(engine, parity, threshold):
    A, _ = engine.A_block(parity, 'M', theta=0)
    n = A.nrows()
    mid = np.array([[float(A[i,j].mid()) for j in range(n)] for i in range(n)])
    _, vectors = np.linalg.eigh((mid+mid.T)/2)
    v = arb_mat([[arb(float(x))] for x in vectors[:,0]])
    den = (v.transpose()*v)[0,0]
    require(den > 0, 'trial norm')
    rayleigh = (v.transpose()*A*v)[0,0]/den
    require(rayleigh < threshold, 'Ritz upper bound')
    print(parity, 'Ritz <', threshold.str(12), 'Rayleigh', rayleigh.str(12), flush=True)


def lower_bound(engine, parity, beta, t):
    G, info = schur_rankone(engine, parity, beta, t_norm=t)
    require(info['valid'], 'positive rank-one complement')
    margin = positive_congruence(G)
    print(parity, 'bottom >=', beta.str(12), 'G-margin >=', margin.str(12),
          'complement >=', info['dmin'].str(12), 'slack', info['slack'].str(12), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--corpus', type=Path, default=None)
    parser.add_argument('--precision', type=int, default=128)
    parser.add_argument('--case', choices=['all','left','right'], default='all')
    parser.add_argument('--n', type=int, default=320)
    parser.add_argument('--m', type=int, default=16000)
    args = parser.parse_args()
    require(args.precision >= 128 and args.m > args.n > 0, 'certificate parameters')
    corpus = args.corpus if args.corpus is not None else _REPOSITORY_ROOT
    module_path = corpus/'route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py'
    spec = importlib.util.spec_from_file_location('arch_scalar_engine',module_path)
    engine_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine_module)
    ctx.prec = args.precision
    print('python-flint',flint.__version__,'numpy',np.__version__,'bits',ctx.prec,'N',args.n,'M',args.m, flush=True)
    for case, num, den in [('left',21,10),('right',1051,500)]:
        if args.case not in ('all',case):
            continue
        x = arb(num)/den
        engine = engine_module.RigEngine(float(x.mid()),args.n,args.m,prec=args.precision,lam2_exact=x,atoms_lc=[])
        engine.chunk = 1000
        require(engine.atoms == [] and engine.sumc == 0, 'empty atom family')
        print(case,'lambda^2 =',str(num)+'/'+str(den), flush=True)
        t = corner_bound(engine.L)
        if case == 'left':
            ritz_upper(engine,'even',arb(53)/50000)
            lower_bound(engine,'odd',arb(3)/2000,t)
        else:
            ritz_upper(engine,'odd',arb(259)/250000)
            lower_bound(engine,'even',arb(13)/12500,t)
            lower_bound(engine,'odd',arb(1)/5000,t)
    W = arb_mat([[4,0,4],[0,4,0],[4,0,4]])
    E = arb_mat([[0,0,0],[0,1,0],[0,0,0]])
    B = W-4*E
    Z = arb_mat(3,3)
    require(E*E == E and B*B == 8*B and B*E == Z and E*B == Z, 'function-field spectral decomposition')
    print('control: E^2=E, B^2=8B, BE=EB=0, W=B+4E; (exp(-t W))[0,2]=(exp(-8t)-1)/2 < 0 for t>0',flush=True)
    print('PASS: all requested endpoint inequalities certified',flush=True)


if __name__ == '__main__':
    main()
