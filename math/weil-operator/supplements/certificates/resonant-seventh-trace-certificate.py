"""Exact author certificate for PG-12; no numerical spectral assertion."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def pmul(a, b):
    out = [(0, 0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = cadd(out[i + j], cmul(x, y))
    return out


# (x + 2 i)^5 (x - 5 i)^2, coefficients ordered by increasing power.
poly = [(1, 0)]
for _ in range(5):
    poly = pmul(poly, [(0, 2), (1, 0)])
for _ in range(2):
    poly = pmul(poly, [(0, -5), (1, 0)])
assert poly == [(0, -800), (-1680, 0), (0, 1232), (280, 0),
                (0, 70), (35, 0), (0, 0), (1, 0)]

resonances = [seq for seq in product((1, -1, 6, -6), repeat=7)
              if sum(seq) == 0]
assert len(resonances) == 14
assert sum(seq.count(1) == 6 and seq.count(-6) == 1
           for seq in resonances) == 7
assert sum(seq.count(-1) == 6 and seq.count(6) == 1
           for seq in resonances) == 7

delta = Fraction(1, 4)
gamma = Fraction(15)
den = (Fraction(1), Fraction(0))
for _ in range(5):
    den = cmul(den, (2 * delta, 2 * gamma))
for _ in range(2):
    den = cmul(den, (2 * delta, -5 * gamma))
mean_trace_7 = 14 * den[0] / (den[0] ** 2 + den[1] ** 2)
assert mean_trace_7 < 0

payload = {
    "scope": "Positive-weight finite exponential Hankel model, not actual zeta zeros",
    "delta": str(delta),
    "positive_frequencies": [str(gamma), str(6 * gamma)],
    "positive_multiplicities": [1, 1],
    "polynomial_coefficients_increasing_power_re_im": poly,
    "zero_frequency_ordered_words_length_7": len(resonances),
    "mean_trace_7_exact": str(mean_trace_7),
    "mean_trace_7_negative": True,
    "general_sign_proof":
        "Re denominator / Gamma^7 = x*(x^6+35*x^4+280*x^2-1680) < 0 for 0<x<=1."
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(payload, ensure_ascii=False, indent=2))
