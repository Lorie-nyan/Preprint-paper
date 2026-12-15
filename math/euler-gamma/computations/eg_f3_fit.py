"""Reproducible finite fits; every output is Num, without a rounding certificate."""
import argparse
import json
import pathlib
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("results")
p.add_argument("output")
args = p.parse_args()
data = json.loads(pathlib.Path(args.results).read_text())
d = np.asarray(data["dn"])
rho = np.asarray(data["rho"])
theta = 2 * np.arcsin(0.6)
psi = np.log(2) / (2 * np.pi)
psip = -np.log(2) / np.pi
D = 3 * 2 ** (4 / np.pi * np.arctan(0.5))

def cplx(z):
    return dict(real=float(z.real), imag=float(z.imag),
                absolute=float(abs(z)), argument=float(np.angle(z)))

rows = []
for low in [400, 800, 1600, 2400]:
    n = np.arange(low, len(rho), dtype=float)
    phase = n * theta + psi * np.log(n)
    cs, sn = np.cos(phase), np.sin(phase)
    cs2, sn2 = np.cos(2 * phase), np.sin(2 * phase)
    t, logn = n ** -0.5, np.log(n)
    Xd = np.column_stack([cs, sn, t, t*cs2, t*sn2, cs/n, sn/n])
    yd = np.sqrt(n) * (d[n.astype(int)] - D)
    bd = np.linalg.lstsq(Xd, yd, rcond=None)[0]
    amplitude = complex(bd[0], -bd[1])
    predicted = 1j * psip * amplitude * (1 - np.exp(1j*theta)) / (2*D)
    Xr = np.column_stack([logn*cs, logn*sn, cs, sn, t,
                          t*logn*cs2, t*logn*sn2, t*cs2, t*sn2,
                          cs/n, sn/n])
    yr = np.sqrt(n) * rho[n.astype(int)]
    br = np.linalg.lstsq(Xr, yr, rcond=None)[0]
    fitted = complex(br[0], -br[1])
    rows.append(dict(window=[low, len(rho)], A=cplx(amplitude),
                     C_from_A=cplx(predicted), C_response_fit=cplx(fitted),
                     d_rms_residual=float(np.sqrt(np.mean((Xd@bd-yd)**2))),
                     rho_rms_residual=float(np.sqrt(np.mean((Xr@br-yr)**2))),
                     d_design_condition=float(np.linalg.cond(Xd)),
                     rho_design_condition=float(np.linalg.cond(Xr)),
                     d_coefficients=bd.tolist(), rho_coefficients=br.tolist()))
means = []
for N in [128, 256, 512, 1024, 2048]:
    if 2*N > len(rho):
        continue
    n = np.arange(N, 2*N, dtype=float)
    z = np.exp(-1j*(n*theta+psi*np.log(n)))
    S = np.mean(np.sqrt(n)*(d[n.astype(int)]-D)*z)
    T = np.mean(np.sqrt(n)/np.log(n)*rho[n.astype(int)]*z)
    means.append(dict(N=N, S=cplx(S), T=cplx(T)))
out = dict(status="Num", source=args.results, theta=float(theta), psi=float(psi),
           D=float(D), d_design=["cos(phi)", "sin(phi)", "n^-1/2",
               "n^-1/2 cos(2phi)", "n^-1/2 sin(2phi)", "n^-1 cos(phi)", "n^-1 sin(phi)"],
           rho_design=["log(n) cos(phi)", "log(n) sin(phi)", "cos(phi)", "sin(phi)",
               "n^-1/2", "n^-1/2 log(n) cos(2phi)", "n^-1/2 log(n) sin(2phi)",
               "n^-1/2 cos(2phi)", "n^-1/2 sin(2phi)", "n^-1 cos(phi)", "n^-1 sin(phi)"],
           fits=rows, dyadic_means=means)
pathlib.Path(args.output).write_text(json.dumps(out, indent=2), encoding="utf-8")
print(json.dumps({k: out[k] for k in ["status", "fits", "dyadic_means"]}, indent=2))
