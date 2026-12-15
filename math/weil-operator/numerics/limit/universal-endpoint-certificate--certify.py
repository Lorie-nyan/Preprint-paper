# -*- coding: utf-8 -*-
"""
MAIN CERTIFICATE.  Everything below is a rigorous upper/lower bound; the only
floating-point facts used are the standard IEEE-754 error models
    |fl(a op b) - a op b| <= u |a op b| ,  u = 2^-53
    |fl(A v) - A v| <= gamma_n (|A| |v|) ,  gamma_n = n u /(1-n u)
    (Higham, Thm 3.5) and Higham Thm 10.7 for Cholesky.
No property of LAPACK's eigensolver is used: computed eigenvectors are only
TRIAL VECTORS, every decisive inequality is re-verified.
"""
import numpy as np, importlib.util, os, sys, time
from scipy.special import psi as _digamma, polygamma as _polyg
spec = importlib.util.spec_from_file_location('mx',os.path.join(os.path.dirname(os.path.abspath(__file__)),'universal-endpoint-certificate--matrix.py')); mx = importlib.util.module_from_spec(spec); spec.loader.exec_module(mx)
U = float(np.finfo(float).eps)/2          # 2^-53

def gam(n): return n*U/(1-n*U)

# ---------------------------------------------------------------- rigorous ops
def rig_matvec(A, rad, v):
    """returns (y, e) with |y_i - (A_true v)_i| <= e_i  componentwise."""
    n = A.shape[1]
    y = A @ v
    absav = np.abs(A) @ np.abs(v)
    e = gam(n)*absav*(1+8*U) + rad*np.sum(np.abs(v)) + 4*U*np.abs(y)
    return y, e

def rig_norm(y, e):
    """upper bound for ||y_true||_2 given |y-y_true|<=e."""
    z = np.abs(y)+e
    s = float(np.sum(z*z))
    s = s*(1+gam(len(z))+8*U)
    return np.sqrt(s)*(1+4*U)

def rig_norm_lo(y, e):
    z = np.maximum(np.abs(y)-e, 0.0)
    s = float(np.sum(z*z))*(1-gam(len(z))-8*U)
    return np.sqrt(max(s,0.0))*(1-4*U)

def rig_dot(a, b, ea=None, eb=None):
    n = len(a); s = float(a@b)
    e = gam(n)*float(np.abs(a)@np.abs(b))*(1+8*U) + 4*U*abs(s)
    if ea is not None: e += float(ea@np.abs(b))
    if eb is not None: e += float(np.abs(a)@eb)
    return s, e

def chol_ok(M):
    """Higham Thm 10.7: if float Cholesky of M runs to completion then
       M + Delta = R^T R with ||Delta||_2 <= n*gamma_{n+1}*max_i M_ii.
       Returns (success, bound)."""
    n = M.shape[0]
    try:
        np.linalg.cholesky(M)
        ok = True
    except np.linalg.LinAlgError:
        ok = False
    bnd = n*gam(n+1)*float(np.max(np.abs(np.diag(M))))
    return ok, bnd

def psd_verified(M, rad):
    """rigorous: True only if M_true >= 0, where |M-M_true| <= rad entrywise.
       ||M-M_true||_2 <= ||.||_F <= n*rad =: shift.
       Higham Thm 10.7: float Cholesky of X completes => X + Delta = R^T R,
       ||Delta||_2 <= n*gamma_{n+1}*max_i X_ii =: bnd.  Apply to X = M-(shift+bnd)I:
       then M - (shift+bnd) I >= -bnd I  =>  M >= shift I  =>  M_true >= 0."""
    n = M.shape[0]
    shift = n*rad
    bnd = n*gam(n+1)*float(np.max(np.abs(np.diag(M))))*2.0
    X = M - (shift+bnd)*np.eye(n)
    try:
        np.linalg.cholesky(X); return True, shift+bnd
    except np.linalg.LinAlgError:
        return False, shift+bnd

# -------- model Schur block  G0 = sum_{m>N} h^(m) h^(m)T ,  h^(m)_i = 1/(2(m+i)),
# -------- h^(m)_0 = sqrt2/(4m) ;  A_12 = h + rho , |rho_im| <= 4c/(m^2-i^2) (i>=1),
# -------- |rho_0m| <= sqrt2 c/m^2 .   G <= (1+t) G0 + (1+1/t) ||Grho|| I.
def G0_matrix(N):
    M = N+1
    i = np.arange(N+1)
    dg = _digamma(M + i.astype(float))          # psi(N+1+i)
    tg = _polyg(1, M + i.astype(float))         # psi'(N+1+i)
    I = i[:,None]; J = i[None,:]
    with np.errstate(divide='ignore', invalid='ignore'):
        S = (dg[None,:]-dg[:,None])/(J-I)       # sum_{m>N} 1/((m+i)(m+j))
    S = np.where(I!=J, S, 0.0); np.fill_diagonal(S, tg)
    G0 = 0.25*S
    # row/col 0 corrections: h_0 = sqrt2/(4m) instead of 1/(2m)
    r = np.sqrt(2.0)/2.0                        # h_0^(m) / (1/(2m)) = sqrt2/2
    G0[0,:] *= r; G0[:,0] *= r                  # (0,0) gets r^2 automatically
    return G0

def Grho_bound(N):
    c = mx.C_BETA
    return 2*c*c/(3.0*N**3) + 2*(np.pi**2)*c*c/(3.0*N)

# ---------------------------------------------------------------- main
def run(N, KRES=None, mustar=2.5, verbose=True):
    out = {}
    KRES = KRES or 40*N
    b, D, e0 = mx.bD_float(N)
    A, rad = mx.build(N, b, D)
    n1 = N+1
    out['N']=N; out['rad']=rad; out['e0']=e0
    # ---- 1. tail bottom and Schur constant
    Lam = mx.Lambda_tail(N)
    F2  = mx.A12_fro2(N, b, KMUL=20)
    Gam = F2/(Lam-mustar)
    out['Lambda']=Lam; out['A12F2']=F2; out['Gamma']=Gam; out['mustar']=mustar
    # ---- 2. trial vectors
    w, V = np.linalg.eigh(A)
    Vq,_ = np.linalg.qr(V[:,:3])
    for k in range(3):
        if Vq[np.argmax(np.abs(Vq[:,k])),k] < 0: Vq[:,k] = -Vq[:,k]
    if Vq[0,1] < 0: Vq[:,1] = -Vq[:,1]
    v1, v2, v3 = Vq[:,0], Vq[:,1], Vq[:,2]
    out['ritz_raw'] = w[:5].copy()
    # ---- 3. rigorous Ritz UPPER bounds  mu_k(A) <= lambda_k(Theta, T)
    Th = np.zeros((3,3)); Te = np.zeros((3,3)); T = Vq.T@Vq
    AV = np.zeros((n1,3)); AVe = np.zeros((n1,3))
    for k in range(3):
        AV[:,k], AVe[:,k] = rig_matvec(A, rad, Vq[:,k])
    for i in range(3):
        for j in range(3):
            s,e = rig_dot(Vq[:,i], AV[:,j], None, AVe[:,j])
            Th[i,j]=s; Te[i,j]=e
    Th = 0.5*(Th+Th.T); Te = 0.5*(Te+Te.T)
    dT = float(np.linalg.norm(T-np.eye(3),2)) + 3*gam(n1)
    # lambda_k(Theta,T) <= lambda_k(Theta) + ||Theta||*dT/(1-dT)
    lamTh = np.linalg.eigvalsh(Th)
    eTh = 3*float(np.max(Te)) + 3*gam(3)*float(np.max(np.abs(Th)))
    corr = float(np.max(np.abs(lamTh)))*dT/(1-dT)
    upper = lamTh + eTh + corr
    out['mu_upper'] = upper.copy()
    # ---- 4. rigorous LOWER bounds via verified Cholesky + Schur
    G0 = G0_matrix(N); gr = Grho_bound(N); tmix = 1.0
    out['G0norm'] = float(np.linalg.norm(G0,2)); out['Grho'] = gr
    def has_at_most_k_below(sigma, k):
        """rigorous: True => A (infinite) has at most k eigenvalues < sigma.
           Schur:  mu_{k+1}(A) >= sigma  as soon as  A11 - G/(Lam-sigma) - sigma I
           has at most k negative eigenvalues, and G <= (1+t)G0 + (1+1/t)gr I."""
        d = Lam - sigma
        sp = sigma + (1+1.0/tmix)*gr/d
        M = A - ((1+tmix)/d)*G0
        np.fill_diagonal(M, np.diag(M)-sp)
        kap = 40.0
        for j in range(k):
            M += kap*np.outer(Vq[:,j], Vq[:,j])
        ok, _ = psd_verified(M, rad + 4*np.finfo(float).eps*out['G0norm'])
        return ok, sp
    lower = []
    for k,guess in [(0,w[0]),(1,w[1]),(2,w[2])]:
        lo, hi = guess-0.05, guess+1e-12
        ok,_ = has_at_most_k_below(lo, k)
        if not ok:
            lo = guess-1.2
            ok,_ = has_at_most_k_below(lo, k)
            assert ok, 'no verified lower bound'
        for _ in range(26):
            mid = 0.5*(lo+hi)
            ok,_ = has_at_most_k_below(mid, k)
            if ok: lo = mid
            else:  hi = mid
        lower.append(lo)
    lower = np.array(lower)
    out['mu_lower'] = lower.copy()
    # ---- 5. residual of the trial eigenvector v2 for the INFINITE matrix
    th, the = rig_dot(v2, AV[:,1], None, AVe[:,1])          # Rayleigh quotient (||v2||=1+O(u))
    nv2, nve = rig_dot(v2, v2)
    theta_hi = (th+the)/(nv2-nve); theta_lo = (th-the)/(nv2+nve)
    audit_one = AV[:,1] - th*v2
    r1e = AVe[:,1] + abs(the)*np.abs(v2) + (2*U)*np.abs(AV[:,1])
    audit_one = rig_norm(audit_one, r1e)
    # tail rows  n=N+1..KRES   (exact) ;  n>KRES (analytic)
    idx = np.arange(n1, dtype=float)
    acc = 0.0; step = 5000; m0 = N+1
    while m0 <= KRES:
        m1 = min(KRES, m0+step-1)
        ms = np.arange(m0, m1+1)
        bm = np.array([mx.sc_bfast(int(m)) for m in ms])
        M = ms.astype(float)[:,None]; I = idx[None,:]
        blk = 2*(M*bm[:,None] - I*b[:n1][None,:])/(M*M - I*I)
        blk[:,0] = np.sqrt(2.0)*bm/ms
        rr = blk@v2
        acc += float(np.sum(rr*rr))
        m0 = m1+1
    acc *= (1+gam(n1)+1e-12)
    # analytic tail n>KRES :  r_n = kappa/n + eps_n , |eps_n| <= W/n^2
    l1 = float(np.sum(np.abs(v2)))
    kappa = abs(0.5*float(np.sum(v2[1:])) + (np.sqrt(2)/4)*v2[0]) + 1e-12
    W1 = float(np.sum(idx*np.abs(v2)))
    Wc = 0.5*W1 + np.sqrt(2)*mx.C_BETA*abs(v2[0]) + 4*mx.C_BETA*l1
    tail = (kappa/np.sqrt(KRES) + Wc/(np.sqrt(3)*KRES**1.5))**2
    Rfull = np.sqrt(audit_one*audit_one + acc + tail)*(1+1e-12)
    out['theta']=(theta_lo,theta_hi); out['res_block']=audit_one; out['res_tail']=np.sqrt(acc+tail); out['res']=Rfull
    # ---- 6. Davis-Kahan
    delta = min(theta_lo - upper[0], lower[2] - theta_hi)
    sin = Rfull/delta/ (1-1e-12)
    eps = np.sqrt(2)*sin
    out['delta']=delta; out['sin']=sin; out['eps']=eps
    out['v2']=v2; out['b']=b
    return out

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv)>1 else 1000
    t=time.time(); o = run(N); print('time %.1fs'%(time.time()-t))
    np.set_printoptions(precision=10, suppress=False)
    print('N=%d  rad=%.2e  Lambda=%.6f  ||A12||_F^2<=%.5f  Gamma=%.5f'%(o['N'],o['rad'],o['Lambda'],o['A12F2'],o['Gamma']))
    print('ritz(raw)  =', o['ritz_raw'][:3])
    print('mu upper   =', o['mu_upper'])
    print('mu lower   =', o['mu_lower'])
    print('theta in   = [%.12f, %.12f]'%o['theta'])
    print('residual: block=%.3e tail=%.3e total=%.5e'%(o['res_block'],o['res_tail'],o['res']))
    print('delta=%.6f  sin=%.5e  eps=%.5e'%(o['delta'],o['sin'],o['eps']))

# ================= part II : Phi_2, the certified window, the horizon =========
def window(o):
    v = o['v2']; N = o['N']; eps = o['eps']
    nv = float(np.sqrt(v@v)); c = v/nv                   # unit trial vector
    n  = np.arange(N+1)
    g0 = c[0]/np.sqrt(2.0)
    l1 = float(np.abs(c).sum())
    res = dict(gamma0=g0, c=c, l1=l1)
    # Ftilde(w) = g0 + sum_{n>=1} c_n w/(w+pi^2 n^2)
    pn2 = (np.pi*n[1:])**2
    def Ft(y):
        w = float(y)*float(y)
        return g0 + float(np.sum(c[1:]*w/(w+pn2)))
    def Ft_lower_from(w0):
        """rigorous lower bound for Ftilde(w) valid for ALL w >= w0."""
        pos = c[1:] > 0
        s = g0 + float(np.sum(c[1:][pos]*w0/(w0+pn2[pos]))) + float(np.sum(c[1:][~pos]))
        return s - 1e-12
    def Gam(y):
        """rigorous upper bound for  y*||w_y||_2 / (2 sinh y),  ||w_y||^2 = 1+sinh(2y)/(2y).
           For y>=1 use  sinh(2y)/(2y) <= e^{2y}/(4y) and 2 sinh y >= e^y (1-e^{-2y}):
              Gam(y) <= y*sqrt(e^{-2y} + 1/(4y)) / (1-e^{-2y})."""
        y = float(y)
        if y < 1e-9: return np.sqrt(2.0)/2*(1+1e-12)
        if y < 1.0:
            return y*np.sqrt(1.0+np.sinh(2*y)/(2*y))/(2*np.sinh(y))*(1+1e-12)
        e2 = np.exp(-2*y) if y < 350 else 0.0
        return y*np.sqrt(e2 + 1.0/(4*y))/(1.0-e2)*(1+1e-12)
    res['Ft'] = Ft; res['Gam'] = Gam
    # --- (a) fine grid on [0, 12] with a Lipschitz bound
    # Ftilde is Lipschitz with constant ||c||_1/pi  (|d/dy (c_n y^2/(y^2+pi^2n^2))|
    # <= |c_n| min(1/(2y), 2y/pi^2) <= |c_n|/pi).   Gam is NONDECREASING, so on each
    # cell [y_j, y_{j+1}] we may use Gam(y_{j+1}) and only Lipschitz-correct Ftilde.
    LF = l1/np.pi
    h = 1e-3
    ys = np.arange(0.0, 12.0+h, h)
    W = (ys*ys)[:,None]
    Fv = g0 + (W/(W+pn2[None,:]))@c[1:]
    Gv = np.array([Gam(y) for y in ys])
    # extra slack 0.13*h*eps covers |Gamma'| <= 0.13 on [0,12] (Gamma is in fact
    # increasing there:  Gamma^2 = y^2/(4 sinh^2 y) + y coth(y)/4 ).
    cell = np.minimum(Fv[:-1], Fv[1:]) - Gv[1:]*eps - LF*h/2 - 0.13*h*eps
    m_small = float(np.min(cell)) - 1e-12
    res['grid_margin_0_12'] = m_small
    res['LipF'] = LF
    # --- (b) for y >= 12 use the monotone bound with w0 = y0^2
    Y = 12.0
    while True:
        Ylo = Y; Yhi = Y*1.6
        lb = Ft_lower_from(Ylo*Ylo)
        if lb > Gam(Yhi)*eps: Y = Yhi
        else:
            lo, hi = Ylo, Yhi
            for _ in range(200):
                mid = 0.5*(lo+hi)
                if Ft_lower_from(Ylo*Ylo) > Gam(mid)*eps: lo = mid
                else: hi = mid
            Y = lo; break
        if Y > 1e12: break
    res['Y'] = Y
    res['lam2'] = 4*Y            # log(lambda^2) = 4y
    # EXACT horizon of the test (5.1) for an L^2 ball of radius eps:  the optimal
    # admissible perturbation is -eps w_y/||w_y||, which attains |F-Ftilde| = Gam eps.
    lo, hi = Y, max(4*Y, 10.0)
    while Ft(hi) > Gam(hi)*eps and hi < 1e14: lo, hi = hi, hi*2
    for _ in range(200):
        mid = 0.5*(lo+hi)
        if Ft(mid) > Gam(mid)*eps: lo = mid
        else: hi = mid
    res['Ysharp'] = lo
    res['Finf'] = g0 + float(np.sum(c[1:]))          # = Ftilde(infinity)
    res['kappa'] = 0.5*float(np.sum(c[1:])) + (np.sqrt(2)/4)*c[0]
    # --- certified signs of the coefficients
    nmax = 1
    for n_ in range(2, N+1):
        if c[n_] + eps < 0: nmax = n_
        else: break
    res['sign_ok_upto'] = nmax
    res['c1_pos'] = bool(c[1]-eps > 0); res['g0_pos'] = bool(g0 - eps/np.sqrt(2) > 0)
    # --- certified endpoint integrals and Y0
    tab = []
    for (s0,s1) in [(0.45,0.70),(0.50,0.75),(0.60,0.80),(0.70,0.85),(0.80,0.90),(0.90,0.95),(0.95,0.98)]:
        mm = g0*(1-s1) + float(np.sum(c[1:]*np.sin(np.pi*n[1:]*(1-s1))/(np.pi*n[1:])))
        mlo = mm - np.sqrt(1-s1)*eps - 1e-12
        Y0 = np.log(np.sqrt(2*s0)/mlo)/(s1-s0) if mlo>0 else np.inf
        tab.append((s0,s1,mm,mlo,Y0))
    res['Y0tab'] = tab
    return res

if __name__ == '__main__' and len(sys.argv)>2 and sys.argv[2]=='full':
    r = window(o)
    print('--- window ---')
    print('gamma0 = %.9f  (certified >0 : %s) ; c1 = %.6f (>0 : %s)'%(r['gamma0'], r['g0_pos'], r['c'][1], r['c1_pos']))
    print('||c||_1 = %.4f ; certified c_n<0 for 2<=n<=%d'%(r['l1'], r['sign_ok_upto']))
    print('margin on [0,12] = %.5f  (must be >0)'%r['grid_margin_0_12'])
    print('CERTIFIED  Y = %.5g   =>  log(lambda^2) <= %.5g'%(r['Y'], r['lam2']))
    print('EXACT horizon of the test  Ysharp = %.5g   (loss in eff. eps: %.2f%%)'%(r['Ysharp'], 100*(np.sqrt(r['Ysharp']/r['Y'])-1)))
    print('Ftilde(inf) = %.6f ;  kappa = %.6f ;  2*kappa - Ftilde(inf) = %.2e ;  8 delta^2 N = %.5g'
          %(r['Finf'], r['kappa'], 2*r['kappa']-r['Finf'], 8*o['delta']**2*o['N']))
    print('--- endpoint reduction Y0 ---')
    for (s0,s1,mm,mlo,Y0) in r['Y0tab']:
        print('  s0=%.2f s1=%.2f  int=%.6f  certified >= %.6f   Y0 = %.3f'%(s0,s1,mm,mlo,Y0))
