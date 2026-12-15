"""Explicit Mellin coefficients at sigma=1/2. Outputs are Num."""
import json
import pathlib
import sys
import mpmath as mp

mp.mp.dps = 50
s = mp.mpf(1) / 2
q = mp.power(2, -s)
r = q*q
c = (1-r)/(1+r)
t0 = mp.asin(mp.mpf(3)/5)
theta = 2*t0
psi = -mp.log(1-r)/(2*mp.pi)
D = (1+r)/mp.power(1-r, 2-theta/mp.pi)
kappa0 = mp.mpf(3)/4
Csrc = (D/(4*mp.pi) * mp.power(kappa0, -mp.mpf('.5')-1j*psi/2)
        * mp.gamma((1+1j*psi)/2)
        * mp.exp(psi*(theta-mp.pi/4)+1j*(mp.pi/4-s*t0))
        * mp.power(mp.sin(theta), -1j*psi))
C = (mp.gamma(mp.mpf('.5')+1j*psi)/(4*mp.pi)
     * mp.power(kappa0, -mp.mpf('.5')-1j*psi)
     * mp.exp(1j*(mp.pi/4-s*t0)+psi*(2*theta-3*mp.pi/2))
     * mp.power(mp.sin(theta), -2j*psi))
CE = -4*c*q*D**2*C

def record(z):
    return {k: mp.nstr(v, 30) for k,v in {
        'real':mp.re(z), 'imag':mp.im(z),
        'absolute':abs(z), 'argument':mp.arg(z)}.items()}

out = {'status':'Num', 'decimal_working_precision':mp.mp.dps,
       'sigma':str(s), 'D':mp.nstr(D,30),
       'C_source':record(Csrc), 'C_double_input':record(C),
       'C_energy_negative_phase':record(CE),
       'A_energy_positive_phase':record(2*mp.conj(CE))}
pathlib.Path(sys.argv[1]).write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(out, indent=2))
