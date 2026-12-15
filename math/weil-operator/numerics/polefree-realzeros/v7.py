import numpy as np
rng=np.random.default_rng(2718)
def loewner_np(lam,a,b):
    n=len(lam); Q=np.empty((n,n))
    for i in range(n):
        for j in range(n): Q[i,j]= a[i] if i==j else (b[i]-b[j])/(lam[i]-lam[j])
    return Q
def Pc(coef,lam):
    n=len(lam); acc=np.zeros(n)
    for k in range(n):
        pj=np.array([1.0])
        for j in range(n):
            if j!=k: pj=np.polymul(pj,[-1.0,lam[j]])
        acc[n-len(pj):]+=coef[k]*pj
    return acc
def mir(c):
    c=np.asarray(c,dtype=float)
    nz=np.nonzero(np.abs(c)>1e-13*max(1e-300,np.max(np.abs(c))))[0]
    if len(nz)==0: return 0.0
    c=c[nz[0]:]
    if len(c)<2: return 0.0
    r=np.roots(c)
    return float(np.max(np.abs(r.imag))/max(1.0,np.max(np.abs(r))))
def mk():
    n=8; lam=np.sort(rng.choice(np.arange(-30,31),size=n,replace=False)).astype(float)
    return lam,rng.normal(size=n),rng.normal(size=n)
N=5; idx=np.arange(-N,N+1).astype(float)
def mks():
    h=rng.normal(size=N); a=np.concatenate([h[::-1],[rng.normal()],h])
    g=rng.normal(size=N); b=np.concatenate([-g[::-1],[0.0],g])
    return idx,a,b

for tag,gen in (("no symmetry",mk),("symmetric",mks)):
    c3=0; deg=0; wp=0.0; used=0
    for _ in range(1500):
        lam,a,b=gen()
        Q=loewner_np(lam,a,b); ev,V=np.linalg.eigh(Q)
        if ev[1]-ev[0]<1e-9: continue
        used+=1; xi=V[:,0]
        ce=float(xi.sum()); cb=float(b@xi)
        if abs(ce)<1e-10 and abs(cb)<1e-10: c3+=1
        if abs(ce)<1e-10: deg+=1
        Pa=Pc(xi,lam); Pb=Pc(b*xi,lam)
        for th in np.linspace(0,np.pi,25,endpoint=False):
            wp=max(wp,mir(np.cos(th)*Pa+np.sin(th)*Pb))
    print(f"[{tag:11s}] used {used:5d} | Case3 (c_eta=c_beta=0): {c3} | c_eta=0 (deg drop): {deg} "
          f"| pencil max |Im|/|root| over 25 angles: {wp:.3e}")
