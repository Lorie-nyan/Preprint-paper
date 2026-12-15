# -*- coding: utf-8 -*-
"""V9: the sampling formula  hat-xi(z) = 2 L^{1/2} e^{-izL/2} sin(zL/2) sum_j xi_j/(zL-2 pi j)
    for xi = sum_j xi_j U_j , U_j = L^{-1/2} e^{2 pi i j x / L} on [0,L], zero-extended."""
import numpy as np, mpmath as mp
mp.mp.dps=40
rng=np.random.default_rng(11)
for L in (mp.mpf(1), mp.mpf('2.7'), mp.mpf('0.61')):
    N=4; J=list(range(-N,N+1))
    xi=[mp.mpf(float(t)) for t in rng.normal(size=len(J))]
    def direct(z):
        f=lambda x: sum(xi[k]*L**mp.mpf(-0.5)*mp.e**(2j*mp.pi*J[k]*x/L) for k in range(len(J)))*mp.e**(-1j*z*x)
        return mp.quad(f,[0,L])
    def closed(z):
        return 2*mp.sqrt(L)*mp.e**(-1j*z*L/2)*mp.sin(z*L/2)*sum(xi[k]/(z*L-2*mp.pi*J[k]) for k in range(len(J)))
    err=mp.mpf(0)
    for _ in range(6):
        z=mp.mpc(float(rng.normal()*4), float(rng.normal()*2))
        d=direct(z); c=closed(z)
        err=max(err, abs(d-c)/max(mp.mpf(1),abs(d)))
    print(f"  L={mp.nstr(L,4):6s}  max rel err over 6 complex z : {mp.nstr(err,4)}")
