#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
certificate-audit--loglap-slack.py -- rigorous replacement of the slack terms in the certificate
behind A-LOGLAP-ENCLOSURE (route-a/legacy/attempts/limit/universal-endpoint-certificate--certify.py, N=3000).

That certificate declares four quantities that were not bounded digit by digit but absorbed by an
explicit slack (hyp of A-LOGLAP-ENCLOSURE):
  (1) the eigenvalues of the 3x3 Ritz block (numpy eigvalsh);
  (2) ||T - I||_2 for the Gram matrix T of the trial vectors (float norm);
  (3) ||G0||_2, used as a proxy for the float error of the model Schur block G0;
  (4) scipy's psi and psi' inside G0.
This script replaces them:
  (1)+(2) Rayleigh-Ritz upper bounds are read off the INERTIA of the 3x3 pencil Theta - x T,
          with Theta = V^T A V and T = V^T V enclosed in ball arithmetic (python-flint arb, 128 bits;
          the float matrix A enters exactly, the distance to the true matrix through the entrywise
          radius `rad` of the matrix layer).  If Theta - x T has at least k+1 negative pivots
          (LDL^T without pivoting, every pivot sign certified), then mu_{k+1} < x (min-max; T > 0 is
          certified the same way).  No eigensolver and no ||T - I|| enter.
  (3)+(4) psi(N+1+i) and psi'(N+1+i) = zeta(2, N+1+i) are enclosed in arb; the float G0 of the
          certificate is compared with them entrywise (IEEE-754 model for the few float operations
          that form G0 from psi, psi'), giving a rigorous entrywise bound E_G.  The Schur/Cholesky
          test of the certificate is then re-run with an entrywise radius that contains
            rad + (error of c*G0) + (error of the diagonal shift) + (rounding of forming the matrix),
          where c and the shift are compared with their exact values computed in arb from a
          rigorous lower bound of the tail bottom Lambda and an upper bound of ||G_rho||.
All recorded decimals of A-LOGLAP-ENCLOSURE are checked in the outward direction (an upper bound
must be certified at the recorded decimal itself, a lower bound likewise).  If a recorded decimal
is not certified, the script steps outward by 1e-10 until it is, and reports the certified value.
The residual bound of the certificate (cert.run) is reused as it is; delta is recomputed from the
certified bounds and the Rayleigh quotient of v2 enclosed in arb, and the window part (cert.window)
is re-run with the Davis-Kahan eps that this delta gives.

Floating-point model (as in the certificate): IEEE-754 binary64, round to nearest, u = 2^-53;
Higham Thm 10.7 for the verified Cholesky (cert.psd_verified, unchanged).
Usage:  python3 route-a/legacy/attempts/finite/certificate-audit--loglap-slack.py      (about 2 minutes)
Output: certificate-audit--loglap-slack.out.txt (same folder).  Attempt file: certificate-audit.md.
"""
import os, sys, time, math, importlib.util
from fractions import Fraction
import numpy as np
from scipy.special import psi as sp_psi, polygamma as sp_polygamma
from flint import arb, arb_mat, ctx

sys.dont_write_bytecode = True
ctx.prec = 128
HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, '..', 'limit', 'universal-endpoint-certificate--certify.py')
spec = importlib.util.spec_from_file_location('ue_cert', CERT)
cert = importlib.util.module_from_spec(spec); spec.loader.exec_module(cert)
mx = cert.mx
U = cert.U                       # 2^-53
OUTL = []


def P(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUTL.append(s)


def up(x):
    """a float >= every point of the arb ball x"""
    v = float(x.upper()) if hasattr(x, 'upper') else float(x)
    return math.nextafter(v, math.inf)


def lo(x):
    v = float(x.lower())
    return math.nextafter(v, -math.inf)


def dec(s):
    """exact arb for a decimal string"""
    f = Fraction(s)
    return arb(f.numerator) / arb(f.denominator)


def float_ge(s):
    """smallest binary64 >= the decimal s"""
    f = Fraction(s); x = float(f)
    return x if Fraction(x) >= f else math.nextafter(x, math.inf)


def float_le(s):
    f = Fraction(s); x = float(f)
    return x if Fraction(x) <= f else math.nextafter(x, -math.inf)


def fl2arb_mat(M):
    return arb_mat([[float(x) for x in row] for row in M])


def neg_pivots(M3):
    """number of negative pivots of a symmetric 3x3 arb matrix (list of lists), None if a sign is
    not certified.  By Sylvester's law this is the number of negative eigenvalues of every symmetric
    matrix inside the entrywise enclosure."""
    a = [[M3[i][j] for j in range(3)] for i in range(3)]
    neg = 0
    for k in range(3):
        p = a[k][k]
        if p > 0:
            pass
        elif p < 0:
            neg += 1
        else:
            return None
        for i in range(k + 1, 3):
            f = a[i][k] / p
            for j in range(k + 1, 3):
                a[i][j] = a[i][j] - f * a[k][j]
    return neg


# recorded values (A-LOGLAP-ENCLOSURE concl; A-LOGLAP-ODD-UPPER-CA)
REC_UP = ["-0.3440008728", "1.3637058144", "1.9544524617"]
REC_LO = ["-0.3440021706", "1.3637038862", "1.9544502295"]
REC_DELTA = "0.590744"
REC_ODD_UP = "0.8665755676"          # mu_1^- upper bound (loglap-universal-constants--constants.py)
REC_ALT = "0.4971283"


def main(N=3000):
    t0 = time.time()
    P(f"# certificate-audit--loglap-slack (arb prec={ctx.prec}); certificate: route-a/legacy/attempts/limit/"
      f"universal-endpoint-certificate--certify.py, N={N}")
    b, D, e0 = mx.bD_float(N)
    A, rad = mx.build(N, b, D)
    n1 = N + 1
    P(f"matrix layer: e0={e0:.3e}  rad={rad:.3e}  ({time.time()-t0:.1f}s)")
    # ---- trial vectors exactly as in cert.run()
    w, V = np.linalg.eigh(A)
    Vq, _ = np.linalg.qr(V[:, :3])
    for k in range(3):
        if Vq[np.argmax(np.abs(Vq[:, k])), k] < 0:
            Vq[:, k] = -Vq[:, k]
    if Vq[0, 1] < 0:
        Vq[:, 1] = -Vq[:, 1]
    P(f"float Ritz values (not used as bounds): {w[0]:.13f} {w[1]:.13f} {w[2]:.13f}")

    # ================================================================ (1)+(2) Ritz upper bounds
    P("## (1)+(2) Rayleigh-Ritz upper bounds from the inertia of Theta - x T (ball arithmetic)")
    Vm = fl2arb_mat(Vq)                              # exact
    AV = arb_mat(n1, 3)
    for audit_zero in range(0, n1, 200):
        audit_one = min(n1, audit_zero + 200)
        blk = fl2arb_mat(A[audit_zero:audit_one, :]) * Vm
        for i in range(audit_one - audit_zero):
            for j in range(3):
                AV[audit_zero + i, j] = blk[i, j]
    VT = Vm.transpose()
    ThM = VT * AV
    TM = VT * Vm
    l1 = [math.fsum(abs(float(x)) for x in Vq[:, k]) * (1 + 2.0**-50) for k in range(3)]
    Th = [[None] * 3 for _ in range(3)]
    T = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            ii, jj = min(i, j), max(i, j)
            Th[i][j] = ThM[ii, jj] + arb(0, rad * l1[ii] * l1[jj] * (1 + 2.0**-40))
            T[i][j] = TM[ii, jj]
    radTh = max(float(Th[i][j].rad()) for i in range(3) for j in range(3))
    P(f"   ||v_k||_1 = {l1[0]:.4f} {l1[1]:.4f} {l1[2]:.4f};  max radius of Theta entries {radTh:.2e}")
    P(f"   T - I entries: " + " ".join(f"{float((T[i][j] - (1 if i == j else 0)).mid()):.1e}" for i in range(3) for j in range(i, 3)))
    npT = neg_pivots(T)
    P(f"   T positive definite (all pivots certified > 0): {npT == 0}")
    assert npT == 0

    def ritz_upper_ok(xs, k):
        x = dec(xs)
        M3 = [[Th[i][j] - x * T[i][j] for j in range(3)] for i in range(3)]
        m = neg_pivots(M3)
        return (m is not None and m >= k + 1), m

    cert_up = []
    for k in range(3):
        xs = REC_UP[k]
        ok, m = ritz_upper_ok(xs, k)
        steps = 0
        while not ok and steps < 50:
            steps += 1
            xs = str(Fraction(xs) + Fraction(1, 10**10))
            xs = f"{float(Fraction(xs)):.10f}"
            ok, m = ritz_upper_ok(xs, k)
        cert_up.append(xs)
        P(f"   mu_{k+1}^+ <= {REC_UP[k]} (recorded): {'certified' if steps == 0 else 'NOT certified'}"
          + ("" if steps == 0 else f";  certified instead: mu_{k+1}^+ <= {xs}")
          + f"   [negative pivots of Theta - x T: {m}]")

    # ================================================================ (3)+(4) G0 and the Schur test
    P("## (3)+(4) psi, psi' and the model Schur block G0: entrywise error, then the Schur/Cholesky test")
    t1 = time.time()
    M0 = N + 1
    idx = np.arange(N + 1)
    xarg = M0 + idx.astype(float)
    dg = sp_psi(xarg)
    tg = sp_polygamma(1, xarg)
    e_dg = np.empty(N + 1); e_tg = np.empty(N + 1)
    for i in range(N + 1):
        a_ = arb(M0 + i)
        ps = a_.digamma()
        pt = arb(2).zeta(a_)
        e_dg[i] = up(abs(arb(float(dg[i])) - ps))
        e_tg[i] = up(abs(arb(float(tg[i])) - pt))
    P(f"   scipy vs arb: max|psi error| = {e_dg.max():.3e} (relative {np.max(e_dg/np.abs(dg)):.2e}),"
      f"  max|psi' error| = {e_tg.max():.3e} (relative {np.max(e_tg/np.abs(tg)):.2e})  ({time.time()-t1:.1f}s)")
    G0 = cert.G0_matrix(N)
    I = idx[:, None]; J = idx[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        ES = ((e_dg[:, None] + e_dg[None, :]) + np.abs(dg[None, :] - dg[:, None]) * 3 * U) / np.abs(J - I)
    ES = np.where(I != J, ES, 0.0)
    np.fill_diagonal(ES, e_tg)
    EG = 0.25 * ES
    r = math.sqrt(0.5)
    EG[0, :] = r * EG[0, :] + 4 * U * np.abs(G0[0, :])
    EG[:, 0] = r * EG[:, 0] + 4 * U * np.abs(G0[:, 0])
    EG[0, 0] = EG[0, 0] + 8 * U * abs(G0[0, 0])
    EG *= 1.01
    G0norm_float = float(np.linalg.norm(G0, 2))
    P(f"   max entrywise |G0_float - G0_true| <= {EG.max():.3e};  the certificate's slack 4 eps ||G0||_2 = "
      f"{4*np.finfo(float).eps*G0norm_float:.3e} (||G0||_2 ~ {G0norm_float:.4f}, float)")

    # exact constants of the Schur test
    PI = arb.pi()
    cB = 1 / (4 * PI * PI)
    Lam_rig_lo = lo((arb(N + 1) * PI).log() - (1 + arb(2).sqrt()) * cB / N)
    Lam_fl = mx.Lambda_tail(N)
    Lam_use = min(Lam_fl, Lam_rig_lo)
    gr_up = up(2 * cB * cB / (3 * arb(N) ** 3) + 2 * PI * PI * cB * cB / (3 * arb(N)))
    gr_fl = cert.Grho_bound(N)
    P(f"   Lambda: float {Lam_fl:.17g}, rigorous lower {Lam_rig_lo:.17g};  ||G_rho|| bound: float {gr_fl:.6e}, rigorous upper {gr_up:.6e}")
    absA = np.abs(A); absG = np.abs(G0)
    kap = 40.0

    def schur_ok(sig_s, k, t=1.0):
        sigma = float_ge(sig_s)
        # the float matrix, formed exactly as in cert.run().has_at_most_k_below
        d = Lam_fl - sigma
        sp = sigma + (1 + 1.0 / t) * gr_fl / d
        cf = (1 + t) / d
        M = A - cf * G0
        np.fill_diagonal(M, np.diag(M) - sp)
        outer_abs = np.zeros_like(A)
        for j in range(k):
            M += kap * np.outer(Vq[:, j], Vq[:, j])
            outer_abs += kap * np.abs(np.outer(Vq[:, j], Vq[:, j]))
        # ideal constants (exact reals, enclosed): c_id >= c_true, sp_id >= sp_true
        dA = arb(Lam_use) - arb(sigma)
        c_id = (1 + arb(t)) / dA
        sp_id = arb(sigma) + (1 + 1 / arb(t)) * arb(gr_up) / dA
        dc = up(abs(arb(cf) - c_id))
        dsp = up(abs(arb(sp) - sp_id))
        R = rad + dc * (absG + EG) + cf * EG + 12 * U * (absA + cf * absG + outer_abs)
        R[np.diag_indices_from(R)] += dsp + 12 * U * abs(sp)
        rad_in = float(R.max()) * 1.01
        ok, shift = cert.psd_verified(M, rad_in)
        return ok, rad_in, shift

    cert_lo = []
    for k in range(3):
        ss = REC_LO[k]
        ok, rad_in, shift = schur_ok(ss, k)
        steps = 0
        while not ok and steps < 50:
            steps += 1
            ss = f"{float(Fraction(ss) - Fraction(1, 10**10)):.10f}"
            ok, rad_in, shift = schur_ok(ss, k)
        cert_lo.append(ss)
        P(f"   mu_{k+1}^+ >= {REC_LO[k]} (recorded): {'certified' if steps == 0 else 'NOT certified'}"
          + ("" if steps == 0 else f";  certified instead: mu_{k+1}^+ >= {ss}")
          + f"   [entrywise radius {rad_in:.2e}, total shift {shift:.2e}]")

    # ================================================================ delta and the alternation margin
    P("## consequences")
    num = (VT * AV)[1, 1] + arb(0, rad * l1[1] * l1[1] * (1 + 2.0**-40))
    den = TM[1, 1]
    theta = num / den
    th_lo, th_hi = lo(theta), up(theta)
    delta = min(arb(th_lo) - dec(cert_up[0]), dec(cert_lo[2]) - arb(th_hi))
    P(f"   Rayleigh quotient of v2: theta in [{th_lo:.13f}, {th_hi:.13f}]")
    P(f"   delta = min(theta - mu_1^+, mu_3^+ - theta) >= {lo(delta):.9f}   (recorded {REC_DELTA}: "
      f"{'certified' if lo(delta) >= float(REC_DELTA) else 'NOT certified'})")
    alt = dec(cert_lo[1]) - dec(REC_ODD_UP)
    P(f"   alternation margin mu_2^+ - mu_1^- >= {cert_lo[1]} - {REC_ODD_UP} = {lo(alt):.10f}   (recorded {REC_ALT}: "
      f"{'certified' if lo(alt) >= float(REC_ALT) else 'NOT certified'})")
    P(f"   certified enclosures: mu_1^+ in [{cert_lo[0]}, {cert_up[0]}], mu_2^+ in [{cert_lo[1]}, {cert_up[1]}], "
      f"mu_3^+ in [{cert_lo[2]}, {cert_up[2]}]")

    # ================================================================ downstream: the window part with the certified delta
    P("## downstream: residual and window part of the certificate re-run with the certified delta")
    t2 = time.time()
    o = cert.run(N, verbose=False)
    eps_old = o['eps']
    d_rig = lo(delta)
    eps_rig = math.sqrt(2.0) * o['res'] / d_rig / (1 - 1e-12) * (1 + 1e-12)
    P(f"   run(): delta(float) = {o['delta']:.12f}, eps(float) = {eps_old:.9e};  certified delta >= {d_rig:.12f} "
      f"gives eps = {eps_rig:.9e} (relative change {eps_rig/eps_old-1:.2e})  ({time.time()-t2:.1f}s)")
    o2 = dict(o); o2['eps'] = max(eps_rig, eps_old)
    wr = cert.window(o2)
    P(f"   window with eps = {o2['eps']:.9e}: gamma0 certified > 0: {wr['g0_pos']}; c1 certified > 0: {wr['c1_pos']}; "
      f"certified c_n < 0 for 2 <= n <= {wr['sign_ok_upto']}")
    P(f"   margin on [0,12] = {wr['grid_margin_0_12']:.5f};  CERTIFIED Y = {wr['Y']:.5g}  => log(lambda^2) <= {wr['lam2']:.5g};"
      f"  Ysharp = {wr['Ysharp']:.5g}")
    for (s0, s1, mm, mlo, Y0) in wr['Y0tab']:
        P(f"   s0={s0:.2f} s1={s1:.2f}  int={mm:.6f}  certified >= {mlo:.6f}   Y0 = {Y0:.3f}")
    P(f"# total {time.time()-t0:.1f}s")
    open(os.path.join(HERE, 'certificate-audit--loglap-slack.out.txt'), 'w', encoding='utf-8').write("\n".join(OUTL) + "\n")


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3000)
