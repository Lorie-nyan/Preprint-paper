import os, sys, numpy as np, mpmath as mp, importlib.util as iu
H=os.path.dirname(os.path.abspath(__file__))
def load(fn,nm):
    sp=iu.spec_from_file_location(nm,os.path.join(H,fn)); m=iu.module_from_spec(sp); sys.modules[nm]=m; sp.loader.exec_module(m); return m
EK=load('infinite-dim-simplicity--engine-k.py','engineK')
def evalphi(c,L,a,s):
    out=np.full_like(s,c[0]/np.sqrt(L))
    for n in range(1,len(c)): out+=c[n]*((-1)**n)*np.sqrt(2/L)*np.cos(np.pi*n*s/a)
    return out
print('C4  are (c) gamma_0>0 and the ENDPOINT SIGN arithmetic-blind?   (engine K, N=240/480)')
print('%-16s %5s %2s %3s %10s %11s %11s %11s %9s'%('object','lam^2','k','N','mu_k^+','gamma_0','phi_k(a)','<P,phi_k>','m_k'))
for nm,at in [('pure archimedean',[]),('true primes',None),('Beurling log2.2',EK.vm_curve_atom(mp.log(mp.mpf('2.2'))))]:
    for lam2 in [3.0,4.0]:
        for k in range(4):
            row=[]
            for N in [240,480]:
                d=EK.build(N,lam2,at); Ae,Ao,pe,nv,L,a,lam=EK.blocks(d)
                mu,V=np.linalg.eigh(Ae); c=V[:,k].copy()
                if c[0]<0: c=-c
                g0=c[0]/np.sqrt(L); pa=float(evalphi(c,L,a,np.array([a]))[0]); Pp=float(pe@c)
                row.append((mu[k],g0,pa,Pp))
            for i,N in enumerate([240,480]):
                flag='' if (row[i][1]>0 and row[i][2]>0) else '   <== hypotheses FAIL'
                print('%-16s %5.1f %2d %3d %10.5f %11.2e %11.2e %11.2e %9.1e%s'%(
                    nm if i==0 and k==0 else '', lam2 if i==0 and k==0 else 0.0, k+1, N,
                    row[i][0],row[i][1],row[i][2],row[i][3],row[i][3]**2,flag))
    print()
