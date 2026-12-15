"""Independent finite algebra checks only; no numerical certificate acceptance."""
from fractions import Fraction as F
from pathlib import Path
import json


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(c, a):
    return [[c * x for x in ar] for ar in a]


def mul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def sub(a, b):
    return add(a, scale(-1, b))


def comm(a, b):
    return sub(mul(a, b), mul(b, a))


def rank_det(a):
    b = [ar[:] for ar in a]
    row, det = 0, F(1)
    for col in range(len(b[0])):
        pivot = next((i for i in range(row, len(b)) if b[i][col]), None)
        if pivot is None:
            continue
        if pivot != row:
            b[row], b[pivot] = b[pivot], b[row]
            det = -det
        v = b[row][col]
        det *= v
        b[row] = [x / v for x in b[row]]
        for i in range(row + 1, len(b)):
            c = b[i][col]
            b[i] = [x - c * y for x, y in zip(b[i], b[row])]
        row += 1
        if row == len(b):
            break
    return row, det if row == len(b) else F(0)


checks = []


def check(name, condition, scope):
    assert condition, name
    checks.append({"name": name, "passed": True, "scope": scope})


r = F(2, 3)
q = r * r
for n in range(9):
    size = n + 1
    k = [[r ** abs(i - j) for j in range(size)] for i in range(size)]
    precision = [[F(0) for j in range(size)] for i in range(size)]
    if n == 0:
        precision[0][0] = F(1)
    else:
        for i in range(size):
            precision[i][i] = (F(1) if i in (0, n) else 1 + q) / (1 - q)
            if i < n:
                precision[i][i + 1] = precision[i + 1][i] = -r / (1 - q)
    check(f"K3 inverse N={n}", mul(k, precision) == eye(size), "exact rational finite product")
    check(f"K3 determinant N={n}", rank_det(k)[1] == (1 - q) ** n, "exact rational elimination")
    bulk = [[F(0) for j in range(size)] for i in range(size)]
    for i in range(size):
        bulk[i][i] = (1 + q) / (1 - q)
        if i < n:
            bulk[i][i + 1] = bulk[i + 1][i] = -r / (1 - q)
    expected = [[F(0) for j in range(size)] for i in range(size)]
    expected[0][0] += q / (1 - q)
    expected[n][n] += q / (1 - q)
    check(f"K4 endpoint difference N={n}", sub(bulk, precision) == expected,
          "N=0 overlapping endpoints included")
    hs = 2 * sum((F(n + 1 - j) / 2 ** j for j in range(1, n + 1)), F(0))
    check(f"K5 p=2 HS square N={n}", hs == 2 * n - 2 + F(2, 2 ** n),
          "exact finite geometric sum only")

indices = list(range(-4, 5))
size = len(indices)
v = [F(int(j == 0)) - r * int(j == 1) for j in indices]
p = [[vi * vj / (1 + q) for vj in v] for vi in v]
quad = [[(1 + q) * int(i == j) - r * int(abs(i - j) == 1)
         for j in indices] for i in indices]
a = (1 + 4 * q + q * q) / (1 + q)
y = [sum((quad[i][j] * v[j] for j in range(size)), F(0)) - a * v[i]
     for i in range(size)]
explicit_y = {-1: -r, 0: -q * (1 - q) / (1 + q),
              1: -r * (1 - q) / (1 + q), 2: q}
check("H9 explicit y numerator", y == [explicit_y.get(j, F(0)) for j in indices],
      "unnormalized vector; normalization is sqrt(1+r^2)")
check("H9 orthogonality", sum((x * z for x, z in zip(v, y)), F(0)) == 0,
      "exact inner product of unnormalized vectors")
for t in map(F, (-1, 0, 5)):
    correction = [[(-y[i] * v[j] - v[i] * y[j] + (t - a) * v[i] * v[j]) / (1 + q)
                   for j in range(size)] for i in range(size)]
    pin = add(quad, correction)
    block = add(scale(t, p), mul(mul(sub(eye(size), p), quad), sub(eye(size), p)))
    check(f"H9 block t={t}", pin == block, "padded finite block algebra")
    check(f"H9 rank correction t={t}", rank_det(correction)[0] == 2,
          "finite correction rank; infinite-domain proof remains analytic")
    check(f"H9 band t={t}", all(not pin[i][j] for i in range(size)
          for j in range(size) if abs(i - j) > 2), "exact support check")
check("H9 p=2 a=13/6", (1 + 4 * F(1, 2) + F(1, 4)) / (1 + F(1, 2)) == F(13, 6),
      "substitution of r^2=1/2")

size = 7
an = [F(j + 2, j + 3) for j in range(size - 1)] + [F(0)]
jac = [[an[min(i, j)] if abs(i - j) == 1 else F(0)
        for j in range(size)] for i in range(size)]
num = [[F(i) if i == j else F(0) for j in range(size)] for i in range(size)]
double = comm(jac, comm(jac, num))
expected = [[2 * ((an[i - 1] ** 2 if i else F(0)) - an[i] ** 2)
             if i == j else F(0) for j in range(size)] for i in range(size)]
check("H11 double commutator", double == expected,
      "finite exact sign check, terminal a_n explicitly zero")
test_t = [[F((i + 1) * (j + 1), i + j + 2) for j in range(size)] for i in range(size)]
lhs = comm(jac, comm(jac, test_t))
rhs = add(sub(mul(mul(jac, jac), test_t), scale(2, mul(mul(jac, test_t), jac))),
          mul(mul(test_t, jac), jac))
check("H11 expansion J2T-2JTJ+TJ2", lhs == rhs, "arbitrary symmetric rational matrix cross-check")

field_q = 5
projective = [(1, c) for c in range(field_q)] + [(0, 1)]
flags = [(c, d, aa, b) for c, d in projective for aa, b in projective
         if (d * b) % field_q == 0]
check("G3 incidence two components", len(flags) == 2 * (field_q + 1) - 1,
      "finite-field incidence cross-check only, actual residue field remains geometric")
check("G3 unique intersection", len([x for x in flags if x[1] == 0 and x[3] == 0]) == 1,
      "projective coordinates enumerated over F5")
g_generic = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
g_special = [[F(1), F(1)], [F(1), F(1)]]
gap_matrix = sub(g_special, g_generic)
check("G9 exact jump square", mul(gap_matrix, gap_matrix) == scale(F(1, 4), eye(2)),
      "actual matrix gap has eigenvalues +/-1/2; test-chart existence not checked")
check("G9 actual ranks", rank_det(g_generic)[0] == 2 and rank_det(g_special)[0] == 1,
      "exact two-label matrix elimination")

result = {
    "kind": "independent-finite-exact-algebra-cross-checks",
    "reviewer": "independent-context-subagent",
    "standard_library_only": True,
    "checks_count": len(checks),
    "all_passed": all(c["passed"] for c in checks),
    "is_numerical_certificate_replay": False,
    "infinite_claims_require_analytic_review": True,
    "checks": checks,
}
out = Path(__file__).resolve().parent.parent / "baseline" / "local-review-algebra-checks.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"checks_count": len(checks), "all_passed": result["all_passed"],
                  "certificate_replay": False}, ensure_ascii=False))
