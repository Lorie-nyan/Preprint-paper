#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
certificate-audit--e0-rerun.py -- the certificate behind A-LOGLAP-ENCLOSURE (and, through the same
run, A-LOGLAP-EIGENVECTOR-CA, A-ND-UNIVERSAL-WINDOW, A-S1-MODEL-CERTIFIED and the threshold table of
A-ND-ENDPOINT-REDUCTION) re-run with the matrix-layer radius derived from the TRUE input error.

The defect.  `build(N, b, D)` of route-a/legacy/attempts/limit/universal-endpoint-certificate--matrix.py forms the
entrywise radius of the float matrix as  rad = 12 e0 + 8 eps max|A|,  where e0 bounds the error of the
input scalars b_n, D(n).  When the caller passes b and D (as certify.py and the slack script do), the
function does not know e0 and writes e0 = 1e-16, while bD_float returns e0 = 8.881e-16 at N = 3000.
The radius used was therefore 1.746e-14 instead of about 2.69e-14.

The re-run.  This script loads certificate-audit--loglap-slack.py unchanged (it loads certify.py and
matrix.py unchanged), replaces two functions of the matrix module in memory only --
bD_float, to remember the e0 it returns, and build, to form rad from that e0 by the formula of
build itself -- sets the recorded bounds to the values now in the index (the outward-rounded ones of
A-LOGLAP-ENCLOSURE), and runs the slack script's main(3000): the Ritz upper bounds from the inertia
of Theta - x T, the Schur/Cholesky lower bounds, delta, the residual and window part of certify.py
(gamma0 > 0, c_1 > 0, c_n < 0 for 2 <= n <= 16, the margin on [0, 12], Y, the Y0 table).
No file of the two certificates is modified; the slack script's own output file is written to a
temporary directory and discarded, and the transcript goes to certificate-audit--e0-rerun.out.txt.

Usage:  python3 route-a/legacy/attempts/finite/certificate-audit--e0-rerun.py      (about 2 minutes)
Needs:  numpy, scipy, mpmath, python-flint (as the slack script).  Attempt file: certificate-audit.md.
"""
import importlib.util
import os
import sys
import tempfile
import time

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SLACK = os.path.join(HERE, "certificate-audit--loglap-slack.py")
OUT = os.path.join(HERE, "certificate-audit--e0-rerun.out.txt")

# the bounds recorded in the index (A-LOGLAP-ENCLOSURE concl), checked in the outward direction
REC_UP = ["-0.3440008727", "1.3637058145", "1.9544524617"]
REC_LO = ["-0.3440021706", "1.3637038862", "1.9544502293"]


def main(N=3000):
    t0 = time.time()
    spec = importlib.util.spec_from_file_location("audit_slack", SLACK)
    slack = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(slack)
    mx = slack.mx                                   # the matrix module shared with certify.py
    assert slack.cert.mx is mx
    orig_bD, orig_build = mx.bD_float, mx.build
    state = {}

    def bD_float(n):
        b, D, e0 = orig_bD(n)
        state["e0"] = e0
        return b, D, e0

    def build(n, b=None, D=None):
        if b is None:
            return orig_build(n)
        A, rad_as_written = orig_build(n, b, D)     # the radius with e0 = 1e-16
        e0 = state["e0"]                              # the true input error of this b, D
        rad = 12 * e0 + 8 * np.finfo(float).eps * np.max(np.abs(A))
        state.setdefault("pairs", []).append((rad_as_written, float(rad)))
        return A, float(rad)

    mx.bD_float, mx.build = bD_float, build
    slack.REC_UP, slack.REC_LO = REC_UP, REC_LO
    lines = []
    with tempfile.TemporaryDirectory() as tmp:
        slack.HERE = tmp                              # the slack script writes its own .out.txt there
        slack.main(N)
    lines.append("# certificate-audit--e0-rerun: certificate-audit--loglap-slack.py re-run with the "
                 "matrix-layer radius from the true input error e0 (review P5R2-02)")
    lines.append(f"# N={N};  radius as build() wrote it (e0 = 1e-16) vs from the true e0 = {state['e0']:.4e}:")
    for a, b in state.get("pairs", []):
        lines.append(f"#   rad {a:.4e} -> {b:.4e}")
    lines.append(f"# recorded bounds checked: upper {', '.join(REC_UP)};  lower {', '.join(REC_LO)}")
    lines.append("# ---- transcript of the slack script's main() with the corrected radius ----")
    lines += slack.OUTL
    lines.append(f"# e0-rerun total {time.time() - t0:.1f}s")
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[:5]))
    print(f"-> {OUT}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3000)
