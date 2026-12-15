# -*- coding: utf-8 -*-
"""Verify the POINTWISE form of the eigenvalue equation for L_1 on (-1,1):
   int_{x-1}^{1} [phi(x)-phi(y)]/|x-y| dy
     = (2 mu - rho_1) phi(x) - phi(x) log(1/(1-x)) + int_{-1}^{x-1} phi(y)/(x-y) dy
   for x in (0,1),  rho_1 = -2 gamma.   (derived from L_Delta with c_1=1)"""
import os, numpy as np, importlib.util
from numpy.polynomial.legendre import leggauss
spec = importlib.util.spec_from_file_location('mx',os.path.join(os.path.dirname(os.path.abspath(__file__)),'universal-endpoint-certificate--matrix.py')); mx = importlib.util.module_from_spec(spec); spec.loader.exec_module(mx)
GAMMA=0.5772156649015328606
import os
N=int(os.environ.get("NN","400"))
b,D,e0=mx.bD_float(N); A,rad=mx.build(N,b,D)
w,V=np.linalg.eigh(A)
def mk(k):
    c=V[:,k].copy()
    if c[0]<0: c=-c
    n=np.arange(N+1)
    def phi(s):
        s=np.atleast_1d(np.asarray(s,dtype=float))
        out=np.full(s.shape, c[0]/np.sqrt(2))
        out=out + np.cos(np.pi*np.outer(1.0-s,n[1:]))@c[1:]
        return out
    return phi, w[k]
_X,_W = leggauss(120)
def gl(a,bq,npan=200):
    e=np.linspace(a,bq,npan+1)
    lo=e[:-1][:,None]; hi=e[1:][:,None]
    X=(0.5*(hi-lo)*_X[None,:]+0.5*(hi+lo)).ravel()
    W=(0.5*(hi-lo)*_W[None,:]).ravel()
    return X,W
for k in [0,1,2]:
    phi,mu=mk(k)
    print('k=%d  mu=%.8f'%(k+1,mu))
    for x in [0.15,0.30,0.50,0.70,0.85]:
        px=phi(np.array([x]))[0]
        # LHS: int_{x-1}^{1} (phi(x)-phi(y))/|x-y| dy, split at x, substitute t=|x-y|
        def half(lo,hi,sgn):
            T,WT=gl(0.0,hi-lo,400)
            ys = x + sgn*T
            val=(px-phi(ys))/np.maximum(T,1e-300)
            val[T<1e-12]=0.0
            return float(np.sum(WT*val))
        L1=half(x,1.0,+1.0)      # y in (x,1),  t=y-x in (0,1-x)
        L2=half(x-1.0,x,-1.0)    # y in (x-1,x), t=x-y in (0,1)
        LHS=L1+L2
        # RHS
        Y,WY=gl(-1.0, x-1.0, 200)
        far=float(np.sum(WY*phi(Y)/(x-Y)))
        RHS=(2*mu+2*GAMMA)*px - px*np.log(1.0/(1.0-x)) + far
        print('   x=%.2f  phi=%+.8f   LHS=%+.8f  RHS=%+.8f   diff=%.2e'%(x,px,LHS,RHS,abs(LHS-RHS)))
