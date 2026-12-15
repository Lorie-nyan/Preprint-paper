#!/usr/bin/env python3
"""Independent Young-split Schur verification, using calibrated scalar matrix entries.
The full pole is split before taking the complementary diagonal lower bound.
All sign decisions use whole Arb balls; LDL is independently implemented.
"""
from pathlib import Path as _RepoPath
_REPOSITORY_ROOT = next(p for p in _RepoPath(__file__).resolve().parents
                        if (p / "records/audit_thirty/records.jsonl").is_file())
import sys, importlib.util
sys.dont_write_bytecode=True
if not __debug__:
 raise RuntimeError('Certificate assertions require Python without -O')
from pathlib import Path
from flint import arb, arb_mat, ctx
import os
BASE=Path(os.environ['NCG_RH_CORPUS']) if 'NCG_RH_CORPUS' in os.environ else _REPOSITORY_ROOT
sp=importlib.util.spec_from_file_location('scalar', BASE/'route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py')
engine=importlib.util.module_from_spec(sp);sp.loader.exec_module(engine)
PREC=160
ctx.prec=PREC

def maxupper(xs):
 out=xs[0].upper()
 for x in xs[1:]:
  z=x.upper()
  if z>out:out=z
 return out

def corner(L):
 K0,Kp=8,1000
 b=[arb(2*k)+arb(1)/2 for k in range(Kp+1)]
 e=[(-bk*L).exp() for bk in b]
 p=[1/(arb(k)+arb(1)/2).sqrt() for k in range(Kp+1)]
 bounds=[]
 for k in range(K0+1):
  total=arb(0)
  for j in range(Kp+1):
   if j==k: g=((1-e[k]**2)/(2*b[k])-L*e[k])/(1-e[k])
   else:g=((1-e[k]*e[j])/(b[k]+b[j])-(e[j]-e[k])/(b[k]-b[j]))/((1-e[k])*(1-e[j])).sqrt()
   total+=g*p[j]
  gamma=(1+e[k])/(1-e[k]).sqrt()
  tail=(arb(Kp)+arb(1)/2)**(-arb(1)/2) if k==0 else (arb.pi()/2-((arb(Kp)+arb(1)/2)/k).sqrt().atan())/arb(k).sqrt()
  bound=(total+gamma*tail)/p[k]
  assert bound<2
  bounds.append(bound)
 k=K0+1
 far=(1+e[k])/(1-e[k]).sqrt()*arb.pi()/2*(1+arb(1)/(2*k)).sqrt()
 assert far<2
 print('corner t=2 max_finite',maxupper(bounds),'far',far,flush=True)
 return arb(2)

def ldl(G):
 n=G.nrows(); a=[[G[i,j] for j in range(n)] for i in range(n)]; piv=[]
 for k in range(n):
  d=a[k][k]
  assert d>0,('LDL pivot failed',k,d)
  piv.append(d)
  # symmetric Schur complement elimination, interval operations.
  for i in range(k+1,n):
   z=a[i][k]/d
   for j in range(i,n):
    q=a[j][i]-z*a[j][k]
    a[j][i]=q;a[i][j]=q
 lo=piv[0].lower()
 for d in piv[1:]:
  if d.lower()<lo:lo=d.lower()
 return lo

def lower(num,den,parity,munum,muden,N=128,M=16000):
 x=arb(num)/den
 R=engine.RigEngine(float(x),N,M,prec=PREC,lam2_exact=x,atoms_lc=[])
 t=corner(R.L) if parity=='odd' else arb(0)
 theta=arb(1)/1000 if parity=='odd' else arb(1)/10000000
 mu=arb(munum)/muden
 idx=list(range(1,N+1)) if parity=='odd' else list(range(N+1)); n=len(idx)
 v=[R.vcoef(parity,p) for p in idx]
 v1sq=sum((z*z for z in v),arb(0)); v2sq=R.vnorm2(parity)-v1sq
 assert v2sq>0
 sig=-(1+theta)/2 if parity=='odd' else (1-theta)/2
 kap=t+(1+1/theta)*v2sq/2 if parity=='odd' else (1/theta-1)*v2sq/2
 dmin=R.theta_arch(N+1)-kap-mu; dfar=R.theta_arch(M+1)-kap-mu
 assert dmin>0 and dfar>0
 A=arb_mat(n,n)
 for i,p in enumerate(idx):
  for j in range(i,n):
   z=R.Qsec(parity,p,idx[j])+sig*v[i]*v[j]
   A[i,j]=z;A[j,i]=z
 S=arb_mat(n,n)
 for begin in range(N+1,M+1,2000):
  ms=range(begin,min(begin+2000,M+1)); length=len(ms)
  B=arb_mat(n,length); C=arb_mat(n,length)
  for j,m in enumerate(ms):
   dm=R.theta_arch(m)-kap-mu
   assert dm>0
   for i,p in enumerate(idx):
    q=R.Qsec(parity,p,m)
    B[i,j]=q;C[i,j]=q/dm
  S+=C*B.transpose()
  print('summed',parity,begin+length-1,flush=True)
 far=R.JJ_far_bound()
 star=maxupper([far]+[abs(R.JJ(p)) for p in idx])
 rc=star*sum((arb(p)**2 for p in idx),arb(0)).sqrt()/arb.pi()
 if parity=='odd':
  u=[(-1)**p*R.JJ(p) for p in idx]
  un=sum((z*z for z in u),arb(0)).sqrt()
  sigma=1/(arb.pi()**2*M*dfar)
 else:
  u=[arb((-1)**p) if p else 1/arb(2).sqrt() for p in idx]
  un=far*sum((z*z for z in u),arb(0)).sqrt()
  sigma=far**2/(arb.pi()**2*M*dfar)
 slack=(2*un*rc/(arb.pi()*M*(M-N))+rc*rc/(arb(M)*(M-N)**2))/dfar
 G=arb_mat(n,n)
 for i in range(n):
  for j in range(i,n):
   z=A[i,j]-S[i,j]-sigma*u[i]*u[j]-(mu+slack if i==j else 0)
   G[i,j]=z;G[j,i]=z
 pivot=ldl(G)
 print('CERT lambda2',num,'/',den,parity,'lower',munum,'/',muden,'N',N,'M',M,'theta',theta,'v2sq',v2sq,'dmin',dmin,'far_slack',slack,'LDLmin',pivot,flush=True)
 return True

if __name__=='__main__':
 if len(sys.argv)>1:
  lower(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]))
 else:
  for case in [(21,10,'odd',3,2500),(1051,500,'even',1,1000)]:lower(*case)
