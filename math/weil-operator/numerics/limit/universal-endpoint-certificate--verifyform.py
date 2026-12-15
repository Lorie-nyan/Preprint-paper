# -*- coding: utf-8 -*-
"""INDEPENDENT verification via the Chen-Weth REAL-SPACE Dirichlet form."""
import numpy as np, os, mpmath as mp
from numpy.polynomial.legendre import leggauss
GAMMA = 0.5772156649015328606

def gl(a,b,n):
    x,w = leggauss(n); return 0.5*(b-a)*x+0.5*(a+b), 0.5*(b-a)*w

NT, NX = 700, 700
_t,_wt   = gl(0.0,1.0,NT)          # near part, t in (0,1)
_tf,_wtf = gl(1.0,2.0,NT)          # far part,  t in (1,2)
_z,_wz   = gl(-1.0,1.0,NX)         # reference nodes on (-1,1)
# x in (-1, 1-t):  x = -1 + (2-t)/2 *(z+1),  dx = (2-t)/2 dz
def grids(T):
    a = (2.0-T)[:,None]/2.0
    X = -1.0 + a*(_z[None,:]+1.0)
    W = a*_wz[None,:]
    return X, W
_Xn,_Wn = grids(_t)
_Xf,_Wf = grids(_tf)
_Xe,_We = gl(-1.0,1.0,6000)

def form(u,v):
    du = u(_Xn)-u(_Xn+_t[:,None]); dv = v(_Xn)-v(_Xn+_t[:,None])
    A  = float(np.sum(_wt*(np.sum(_Wn*du*dv,axis=1)/_t)))
    A2 = float(np.sum(_We*u(_Xe)*v(_Xe)*np.log(1.0/(1.0-np.abs(_Xe)))))
    ff = u(_Xf+_tf[:,None])*v(_Xf)+u(_Xf)*v(_Xf+_tf[:,None])
    B  = float(np.sum(_wtf*(np.sum(_Wf*ff,axis=1)/_tf)))
    C  = -2*GAMMA*float(np.sum(_We*u(_Xe)*v(_Xe)))
    return 0.5*(A+A2-B+C)

def b(n): return 0.0 if n==0 else float(mp.si(2*mp.pi*n)/(2*mp.pi))
def D(n): return float(1-mp.euler-mp.log(2)) if n==0 else float(mp.log(mp.pi*n)-mp.ci(2*mp.pi*n))
def Atil(i,j):
    if i==0 and j==0: return D(0)
    if i==0: return np.sqrt(2)*b(j)/j
    if j==0: return np.sqrt(2)*b(i)/i
    if i==j: return D(i)+b(i)/i
    return (b(i)-b(j))/(i-j)+(b(i)+b(j))/(i+j)
def basis(n):
    if n==0: return lambda s: np.full_like(s, 1/np.sqrt(2))
    return lambda s: np.cos(np.pi*n*s)

print('   (i,j)    closed form (sign-corrected)   real-space quadrature    diff')
for (i,j) in [(0,0),(1,1),(2,2),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(1,4),(3,5),(4,4),(6,6),(5,8)]:
    sgn = (-1.0)**(i+j)
    tgt = sgn*Atil(i,j)
    num = form(basis(i), basis(j))
    print(f'   ({i},{j})   {tgt: .10f}      {num: .10f}     {abs(tgt-num):.2e}')
