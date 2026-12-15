"""Finite actual Euler--Gamma Gram experiment. All numerical outputs are Num."""
import argparse,json,pathlib
import numpy as np
import scipy.linalg as la

p=argparse.ArgumentParser();p.add_argument('N',type=int);p.add_argument('prefix');args=p.parse_args()
N=args.N;dn=np.zeros(N+1);logdn_p=np.zeros(N+1);diagnostics=[]
for parity in range(2):
    inds=np.arange(parity,N+1,2);sz=len(inds);key='o' if parity else 'e'
    A=np.fromfile(args.prefix+'-A'+key+'.bin').reshape(sz,sz)
    B=np.fromfile(args.prefix+'-B'+key+'.bin').reshape(sz,sz)
    L=la.cholesky(A,lower=True)
    tmp=la.solve_triangular(L,B,lower=True)
    X=la.solve_triangular(L,tmp.T,lower=True).T
    dn[inds]=np.diag(L)**(-2)
    logdn_p[inds]=-np.diag(X)
    diagnostics.append({'parity':parity,'cholesky_residual_max':float(np.max(np.abs(L@L.T-A))), 'derivative_transform_asymmetry_max':float(np.max(np.abs(X-X.T)))})
rho=.5*(logdn_p[:-1]-logdn_p[1:]);n=np.arange(N)
Bn=np.sqrt(n+1)/np.log(n+2)*np.abs(rho)
data={'status':'Num','N':N,'diagnostics':diagnostics,'dn':dn.tolist(),'logdn_derivative':logdn_p.tolist(),'rho':rho.tolist(),'Bn':Bn.tolist(),'windows':[]}
for low,hi in [(10,50),(100,200),(200,400),(400,800),(800,1600),(1200,1500),(1600,3200),(3200,6400),(6400,12800)]:
    hi=min(hi,N)
    if low>=hi:continue
    ix=np.arange(low,hi)
    data['windows'].append({'range':[low,hi],'max_abs_rho':float(np.max(np.abs(rho[ix]))),'max_sqrt_n_rho':float(np.max(np.sqrt(ix)*np.abs(rho[ix]))),'rms_sqrt_n_rho':float(np.sqrt(np.mean(ix*rho[ix]**2))),'max_Bn':float(np.max(Bn[ix])),'rms_Bn':float(np.sqrt(np.mean(Bn[ix]**2))),'mean_dn':float(np.mean(dn[ix]))})
out=pathlib.Path(args.prefix+'-results.json');out.write_text(json.dumps(data,ensure_ascii=False,indent=2))
print(json.dumps({'N':N,'output':str(out),'diagnostics':diagnostics,'windows':data['windows']},ensure_ascii=False,indent=2))
