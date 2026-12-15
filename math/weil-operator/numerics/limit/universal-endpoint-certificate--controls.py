# -*- coding: utf-8 -*-
"""Control / must-fail tests for the endpoint certificate."""
import os, numpy as np, importlib.util, sys, mpmath as mp
_H = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('mx', os.path.join(_H,'universal-endpoint-certificate--matrix.py'))
mx = importlib.util.module_from_spec(spec); spec.loader.exec_module(mx)

def load(N):
    b,D,e0 = mx.bD_float(N); A,rad = mx.build(N,b,D)
    w,V = np.linalg.eigh(A)
    return w,V,np.arange(N+1)

print('='*78)
print('C1  the same test applied to the first five EVEN eigenfunctions of L_1')
print('    Ftilde_k(y) is computed from the TRUNCATED eigenvector; its y->infinity')
print('    limit is the truncated cosine series AT THE ENDPOINT, i.e. a Gibbs value.')
print('    The true F_k(y) tends to phi_k(1) = 0, so Ftilde_k(infinity) is an artefact')
print('    that decays like (log N)^{-1/2}.  Reported for three N to make that visible.')
ys = [0,1,3,8,20,80,1e3]
rows = {}
for N in [375,750,1500]:
    w,V,n = load(N); pn2 = (np.pi*n[1:])**2
    for k in range(5):
        c = V[:,k]/np.sqrt(V[:,k]@V[:,k])
        if c[0] < 0: c = -c
        g0 = c[0]/np.sqrt(2.0)
        F = lambda y: g0 + float(np.sum(c[1:]*(y*y)/((y*y)+pn2)))
        yy = np.concatenate([np.linspace(1e-6,60,20001), np.geomspace(60,1e9,3000)])
        vv = np.array([F(y) for y in yy])
        rows.setdefault(k,[]).append((N, w[k], g0, [F(y) for y in ys], g0+float(np.sum(c[1:])),
                                      int(np.sum(np.diff(np.sign(vv))!=0))))
print('%3s %3s %9s %9s | '%('k','N','mu_k','gamma_0')+' '.join('%8.3g'%y for y in ys)+' %10s %5s'%('Ft(inf)','#chg'))
for k in range(5):
    for (N,mu,g0,vals,finf,nch) in rows[k]:
        print('%3d %4d %9.5f %9.5f | '%(k+1,N,mu,g0)+' '.join('%8.3g'%v for v in vals)+' %10.5f %5d'%(finf,nch))
print('    Ftilde_k(inf) * sqrt(log N) is near-constant -> Ftilde_k(inf) ~ C (log N)^{-1/2} -> 0.')

print()
print('='*78)
print('C2  MUST FAIL: the ODD sector.  <P_a, phi^-> = 0 identically (P_a is even).')
N = 1500; b,D,_ = mx.bD_float(N)
Ao = np.zeros((N,N))
for i in range(1,N+1):
    for j in range(i,N+1):
        v = (D[i]-b[i]/i) if i==j else (b[i]-b[j])/(i-j)-(b[i]+b[j])/(i+j)
        Ao[i-1,j-1]=Ao[j-1,i-1]=v
wo = np.linalg.eigvalsh(Ao)
print('   odd spectrum mu_1^-..mu_3^- =', np.array2string(wo[:3],precision=6))
print('   <w_y, u_n^odd> = 0 for every n and every y  =>  the test (5.1) cannot start.')

print()
print('='*78)
print('C3  HORIZON.  Two admissible perturbations of size eps in L^2:')
print('    (a) OPTIMAL:  delta = -eps w_y/||w_y||  attains |F-Ftilde| = Gam(y) eps exactly,')
print('        so the exact horizon of the test is Ysharp = sup{y : Ftilde > Gam eps}.')
print('    (b) ENDPOINT BUMP chi_eta = 1_{(1-eta,1)U(-1,-1+eta)}/sqrt(2 eta):')
print('        F_chi(y) = [1 - sinh(y(1-eta))/sinh y]/sqrt(2 eta)  (exact); with eta=1/y')
print('        it gives 0.44698 sqrt(y) < Gam(y) ~ 0.5 sqrt(y): a weaker but explicit family.')
PAIRS = [(375, 1.9428e-2), (750, 1.2858e-2), (1500, 8.5738e-3), (3000, 5.7528e-3)]
def Gam(y):
    y=float(y)
    if y<1e-9: return np.sqrt(2.0)/2
    if y<1.0:  return y*np.sqrt(1.0+np.sinh(2*y)/(2*y))/(2*np.sinh(y))
    e2=np.exp(-2*y) if y<350 else 0.0
    return y*np.sqrt(e2+1.0/(4*y))/(1.0-e2)
def Fchi(y, eta):
    y=mp.mpf(y); eta=mp.mpf(eta)
    return float((1-mp.sinh(y*(1-eta))/mp.sinh(y))/mp.sqrt(2*eta))
print('  (each row uses ITS OWN N for the trial vector and the matching eps)')
print('%6s %11s %14s %14s %10s'%('N','eps','y: optimal','y: chi_eta','ratio'))
for NN, eps in PAIRS:
    w,V,n = load(NN); pn2 = (np.pi*n[1:])**2
    c = V[:,1]/np.sqrt(V[:,1]@V[:,1])
    if c[0] < 0: c = -c
    g0 = c[0]/np.sqrt(2.0)
    Ft = lambda y: g0 + float(np.sum(c[1:]*(y*y)/((y*y)+pn2)))
    ya = yb = None
    for y in np.geomspace(10,1e12,6000):
        if ya is None and Ft(y) <= Gam(y)*eps: ya = y
        if yb is None and Ft(y) - eps*Fchi(y,1.0/y) < 0: yb = y
        if ya and yb: break
    print('%6d %11.4e %14.5g %14.5g %10.3f'%(NN, eps, ya, yb, yb/ya))
print('    => the certificate must be compared against (a): (b) overstates the horizon by ~25%.')
