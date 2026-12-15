"""Reproduce the finite exact algebra diagnostics already used in the Jacobi review.

Only Python's standard library is used. These 23 synthetic finite-Gram checks
and 21 formal coefficient checks are not Euler-chain numerical certificates,
algorithm replays, infinite-index proofs, or formal audit_twenty_seven records.

The default refreshes only this review's baseline/jacobi-review-algebra-checks.json
and prints a compact summary. --output PATH creates a separate new receipt
exclusively. --stdout prints the full JSON without writing a file.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path


def trim(poly):
    while len(poly) > 1 and not poly[-1]:
        poly.pop()
    return poly


def add(left, right):
    return trim([
        (left[i] if i < len(left) else F(0))
        + (right[i] if i < len(right) else F(0))
        for i in range(max(len(left), len(right)))
    ])


def scale(poly, scalar):
    return [scalar * coefficient for coefficient in poly]


def multiply(left, right):
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return trim(result)


def evaluate(poly, x):
    return sum((a * x**i for i, a in enumerate(poly)), F(0))


def serialize_exact(value):
    if isinstance(value, tuple):
        return {"rational": str(value[0]), "sqrt2_coefficient": str(value[1])}
    return str(value)


def record(checks, anchor, identity, indices, left, right):
    if left != right:
        raise AssertionError((anchor, identity, indices, left, right))
    checks.append({
        "anchor": anchor,
        "identity": identity,
        "indices": indices,
        "left": serialize_exact(left),
        "right": serialize_exact(right),
        "passed": True,
    })


def gram_checks(checks):
    points = [F(-2), F(-1), F(0), F(1), F(3)]
    weights = [F(x, 9) for x in [1, 2, 3, 2, 1]]

    def inner(left, right):
        return sum(
            (w * evaluate(left, x) * evaluate(right, x)
             for x, w in zip(points, weights)),
            F(0),
        )

    orthogonal = []
    norms = []
    diagonal = []
    x_poly = [F(0), F(1)]
    for j in range(4):
        poly = [F(0)] * j + [F(1)]
        for k in range(j):
            poly = add(
                poly,
                scale(orthogonal[k], -inner(poly, orthogonal[k]) / norms[k]),
            )
        orthogonal.append(poly)
        norms.append(inner(poly, poly))
        diagonal.append(inner(multiply(x_poly, poly), poly) / norms[j])

    def alpha0(index):
        return F(index + 1, 7)

    def beta0(index):
        return F(index + 2, 5)

    reference = [[F(1)]]
    for ell in range(6):
        poly = add(
            multiply(x_poly, reference[ell]),
            scale(reference[ell], -alpha0(ell)),
        )
        if ell:
            poly = add(poly, scale(reference[ell - 1], -beta0(ell)))
        reference.append(poly)

    sigma = {
        (j, ell): inner(orthogonal[j], reference[ell])
        for j in range(4)
        for ell in range(7)
    }
    for j in range(4):
        record(checks, "M3", "sigma_jj_equals_h_j", {"j": j},
               sigma[j, j], norms[j])
        reconstructed = (
            alpha0(j) + sigma[j, j + 1] / sigma[j, j]
            - (sigma[j - 1, j] / sigma[j - 1, j - 1] if j else F(0))
        )
        record(checks, "M3", "modified_diagonal_equals_direct_inner_product",
               {"j": j}, reconstructed, diagonal[j])
    for j in range(1, 4):
        for ell in range(1, 6):
            reconstructed = (
                sigma[j - 1, ell + 1]
                + (alpha0(ell) - diagonal[j - 1]) * sigma[j - 1, ell]
                + beta0(ell) * sigma[j - 1, ell - 1]
                - (norms[j - 1] / norms[j - 2] * sigma[j - 2, ell]
                   if j >= 2 else F(0))
            )
            record(checks, "M3", "modified_chebyshev_mixed_recurrence",
                   {"j": j, "ell": ell}, reconstructed, sigma[j, ell])


# Q(sqrt(2)) is represented exactly by pairs (a,b) for a+b*sqrt(2).
def quadratic(a, b=0):
    return F(a), F(b)


def q_add(left, right):
    return left[0] + right[0], left[1] + right[1]


def q_subtract(left, right):
    return left[0] - right[0], left[1] - right[1]


def q_multiply(left, right):
    return (
        left[0] * right[0] + 2 * left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def q_scale(value, scalar):
    return value[0] * scalar, value[1] * scalar


def alpha(index):
    return F((-1)**index * comb(2 * index, index), 4**index)


def determinant_coefficients(index):
    even = sum((alpha(k) for k in range(index + 1) if k % 2 == 0), F(0))
    odd = sum((alpha(k) for k in range(index + 1) if k % 2 == 1), F(0))
    return (
        quadratic(0, 2 * (even + odd)),
        quadratic(8 * even * odd, 2 * (even + odd)),
    )


def formal_second_coefficient_checks(checks):
    previous_y = quadratic(0)
    for j in range(21):
        l1, l2 = determinant_coefficients(j - 1)
        c1, c2 = determinant_coefficients(j)
        audit_one, audit_two = determinant_coefficients(j + 1)
        coefficient = q_add(
            q_add(l2, audit_two),
            q_add(
                q_multiply(l1, audit_one),
                q_subtract(
                    q_scale(q_multiply(c1, c1), 3),
                    q_scale(q_add(c2, q_multiply(c1, q_add(l1, audit_one))), 2),
                ),
            ),
        )
        y = q_scale(coefficient, F((j + 1) * (2 * j + 1), 2))
        finite_sum_y = quadratic(
            -sum((alpha(k) for k in range(j)), F(0)) / alpha(j),
            F(1, 2) / alpha(j),
        )
        expected = q_scale(
            q_subtract(
                quadratic(8 * j * j + 22 * j + 6),
                q_scale(finite_sum_y, 16 * j * j + 8 * j + 3),
            ),
            alpha(j)**2,
        )
        record(checks, "A5", "second_coefficient_y_j_difference",
               {"j": j}, q_subtract(y, previous_y), expected)
        previous_y = y


def make_receipt():
    checks = []
    gram_checks(checks)
    formal_second_coefficient_checks(checks)
    if len(checks) != 44:
        raise AssertionError("Expected exactly the 44 previously performed checks")
    return {
        "kind": "independent-review-finite-exact-algebra",
        "formal_record": False,
        "is_certificate": False,
        "program": "checks/jacobi-review-algebra.py",
        "dependencies": "Python standard library only",
        "scope": [
            "M3: 23 low-order identities on an artificial nonsymmetric positive finite Gram measure",
            "A5: 21 formal q^2 coefficient identities in Q(sqrt(2)), j=0,...,20",
            "No actual Euler moments, interval enclosures, algorithm replay, infinite tail, or LC/LP certificate is computed",
            "Finite checks diagnose signs and indices; the review's general proofs remain the mathematical basis",
        ],
        "gram_input": {
            "points": ["-2", "-1", "0", "1", "3"],
            "probability_weights": ["1/9", "2/9", "1/3", "2/9", "1/9"],
            "orthogonal_degrees": [0, 1, 2, 3],
            "reference_alpha_ell": "(ell+1)/7",
            "reference_beta_ell": "(ell+2)/5",
        },
        "groups": [
            {"anchor": "M3", "count": 23, "passed": 23},
            {"anchor": "A5", "count": 21, "passed": 21},
        ],
        "check_count": len(checks),
        "passed_count": sum(item["passed"] for item in checks),
        "all_passed": all(item["passed"] for item in checks),
        "checks": checks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    destinations = parser.add_mutually_exclusive_group()
    destinations.add_argument("--output", type=Path, help="Create a separate new JSON receipt")
    destinations.add_argument("--stdout", action="store_true", help="Print full JSON without writing")
    args = parser.parse_args()
    receipt = make_receipt()
    output = json.dumps(receipt, ensure_ascii=False, indent=2) + "\n"
    if args.stdout:
        print(output, end="")
        return
    if args.output:
        with args.output.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(output)
        destination = args.output
    else:
        destination = Path(__file__).resolve().parent.parent / "baseline" / "jacobi-review-algebra-checks.json"
        destination.write_text(output, encoding="utf-8", newline="\n")
    print(json.dumps({
        "receipt": str(destination),
        "check_count": receipt["check_count"],
        "passed_count": receipt["passed_count"],
        "all_passed": receipt["all_passed"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

