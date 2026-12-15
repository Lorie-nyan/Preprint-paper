#!/usr/bin/env python3
"""Independent pure Archimedean g-representation Rayleigh upper bounds.
Only polynomial algebra/Arb are used; no Fourier engine imports.
"""
import sys
sys.dont_write_bytecode=True
if not __debug__:
 raise RuntimeError('Certificate assertions require Python without -O')
import math
import sympy as sp
import numpy as np
from flint import arb, arb_mat, ctx
ctx.prec=320
h,t=sp.symbols('h t')

def ar(q):
 q=sp.Rational(q); return arb(int(q.p))/int(q.q)

def kernel_poly(p,q):
 z=sp.Integer(0)
 if p and q:
  z+=sp.integrate(p*q*t**(p-1)*(t-h)**(q-1),(t,h-1,1))
  z+=sp.integrate(p*q*t**(q-1)*(t-h)**(p-1),(t,h-1,1))
 if p:z+=p*((-1)**q*(h-1)**(p-1)-(1-h)**(p-1))
 if q:z+=q*((-1)**p*(h-1)**(q-1)-(1-h)**(q-1))
 return sp.Poly(sp.expand(z),h)

def build(xnum,xden,parity,J=6):
 x=arb(xnum)/xden; L=x.log(); a=L/2; K=80
 b=[arb(2*k)+arb(1)/2 for k in range(K+1)]
 e=[(-L*bk).exp() for bk in b]
 degrees=list(range(0 if parity=='even' else 1,2*J,2))
 pmax=degrees[-1]
 moments=[]
 for r in range(2*pmax):
  fac=math.factorial(r)
  m=sum((arb(fac)/b[k]**(r+3)*(1-e[k]*sum(((b[k]*L)**j/math.factorial(j) for j in range(r+1)),arb(0))) for k in range(K)),arb(0))
  tail=arb(fac)/(2**(r+3))*arb(r+3).zeta(arb(K)+arb(1)/4)
  delta=(r+1)*e[K]*(b[K]*L)**r/fac
  assert b[K]*L >= r
  assert delta>=0 and delta<1
  m+=tail*(1-arb(0.5,0.5)*delta)
  moments.append(m/a**(r+1))
 g0=arb(2).zeta(arb(1)/4)/4
 gL=sum((e[k]/b[k]**2 for k in range(K)),arb(0))+arb(0.5,0.5)*e[K]/((1-(-2*L).exp())*b[K]**2)
 C0=-arb(1/4).digamma()+arb.pi().log()
 # Pole pairing: 2a integral_{-1}^1 cosh(at/2)t^p or sinh(at/2)t^p dt.
 pole={}
 for p in degrees:
  js=list(range(p%2,100,2))
  z=sum((4*a*(a/2)**j/(math.factorial(j)*(p+j+1)) for j in js),arb(0))
  j=js[-1]+2
  first=4*a*(a/2)**j/(math.factorial(j)*(p+j+1))
  ratio=(a/2)**2/((j+1)*(j+2))
  assert 0 <= ratio < 1
  z+=arb(0.5,0.5)*first/(1-ratio)
  pole[p]=z
 H=arb_mat(J,J); Gram=arb_mat(J,J)
 for i,p in enumerate(degrees):
  for j,q in enumerate(degrees):
   pol=kernel_poly(p,q)
   value=sum((ar(c)*moments[int(power[0])] for power,c in pol.terms()),arb(0))
   value+=2*g0-2*((-1)**p)*gL
   norm=2*a/(p+q+1)
   value-=C0*norm
   value+=(1 if parity=='even' else -1)*pole[p]*pole[q]/2
   H[i,j]=value; Gram[i,j]=norm
 # Legendre basis has exactly diagonal Gram, avoiding monomial conditioning.
 T=arb_mat(J,J)
 for j,n in enumerate(degrees):
  poly=sp.Poly(sp.legendre(n,t),t)
  for i,p in enumerate(degrees): T[i,j]=ar(poly.coeff_monomial(t**p))
 A=T.transpose()*H*T
 D=[2*a/(2*p+1) for p in degrees]
 An=np.array([[float((A[i,j]/(D[i]*D[j]).sqrt()).mid()) for j in range(J)] for i in range(J)])
 eig,vec=np.linalg.eigh((An+An.T)/2)
 u=[arb(float(vec[i,0]))/D[i].sqrt() for i in range(J)]
 v=T*arb_mat([[z] for z in u])
 num=sum((v[i,0]*H[i,j]*v[j,0] for i in range(J) for j in range(J)),arb(0))
 den=sum((v[i,0]*Gram[i,j]*v[j,0] for i in range(J) for j in range(J)),arb(0))
 assert den > 0
 rq=num/den
 print('lambda2',xnum,'/',xden,'parity',parity,'degree',pmax,'RQ',rq,'den',den,flush=True)
 return rq
if __name__=='__main__':
 J=int(sys.argv[1]) if len(sys.argv)>1 else 6
 for xnum,xden in [(21,10),(1051,500)]:
  for parity in ['even','odd']:
   rq=build(xnum,xden,parity,J)
   if (xnum,xden,parity)==(21,10,'even'):assert rq<arb(529)/500000
   if (xnum,xden,parity)==(1051,500,'odd'):assert rq<arb(111)/200000
 print('CERT: even(21/10)<529/500000; odd(1051/500)<111/200000',flush=True)
