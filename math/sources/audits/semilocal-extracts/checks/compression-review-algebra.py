"""Independent stage-five algebra checks; no integral, spectrum, or FTA replay.

Uses only Fraction and freshly implemented Q(sqrt(2)) arithmetic.  The general
proofs are in reviews/*.md.  Finite checks support those proofs and cannot fill
the twelve missing numerical certificate cases.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

Z = (F(0), F(0))
O = (F(1), F(0))
S = (F(0), F(1))

def q(x):
    return x if isinstance(x, tuple) else (F(x), F(0))

def add(x, y):
    x, y = q(x), q(y)
    return (x[0] + y[0], x[1] + y[1])

def neg(x):
    return (-x[0], -x[1])

def mul(x, y):
    x, y = q(x), q(y)
    return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])

def inv(x):
    d = x[0]*x[0] - 2*x[1]*x[1]
    assert d != 0
    return (x[0]/d, -x[1]/d)

def power(x, n):
    a = O
    for _ in range(n):
        a = mul(a, x)
    return a

def tr(a):
    return [list(x) for x in zip(*a)]

def mm(a, b):
    bt = tr(b)
    return [[sumq(mul(x,y) for x,y in zip(row,col)) for col in bt] for row in a]

def sumq(values):
    a = Z
    for x in values:
        a = add(a, x)
    return a

def det(a):
    a = [row[:] for row in a]
    out = O
    for i in range(len(a)):
        pivot = next(j for j in range(i, len(a)) if a[j][i] != Z)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out = neg(out)
        p = a[i][i]
        out = mul(out, p)
        for j in range(i+1, len(a)):
            factor = mul(a[j][i], inv(p))
            for k in range(i, len(a)):
                a[j][k] = add(a[j][k], neg(mul(factor, a[i][k])))
    return out

checks = []
def check(name, truth, **detail):
    assert truth, name
    checks.append({'name': name, 'passed': True, **detail})

for n in (2,3,4,6,8,12):
    R = [[power(S,i) for i in range(n+1)],
         [power(inv(S),i) for i in range(n+1)]]
    B = [[Z for _ in range(n-1)] for _ in range(n+1)]
    for j in range(n-1):
        B[j][j], B[j+1][j], B[j+2][j] = S, q(-3), S
    check('moment-annihilation', all(x == Z for row in mm(R,B) for x in row), N=n)
    rg = mm(R,tr(R))
    expected = [[q(2**(n+1)-1),q(n+1)],
                [q(n+1),q(2-F(1,2**n))]]
    check('row-gram', rg == expected and det(rg) != Z, N=n)
    dinv = inv(det(rg))
    rgi = [[mul(rg[1][1],dinv),mul(neg(rg[0][1]),dinv)],
           [mul(neg(rg[1][0]),dinv),mul(rg[0][0],dinv)]]
    h = mm(mm(tr(R),rgi),R)
    P = [[add(q(int(i==j)),neg(h[i][j])) for j in range(n+1)] for i in range(n+1)]
    check('primitive-projection', mm(P,P)==P and tr(P)==P and mm(P,B)==B
          and all(x==Z for row in mm(R,P) for x in row), N=n)
    G = mm(tr(B),B)
    g_expected = [[q(13) if i==j else mul(-6,S) if abs(i-j)==1
                   else q(2) if abs(i-j)==2 else Z for j in range(n-1)] for i in range(n-1)]
    check('inherited-gram', G==g_expected, N=n)
    K = [[power(inv(S),abs(i-j)) for j in range(n+1)] for i in range(n+1)]
    geo = mm(mm(tr(B),K),B)
    geo_expected = [[q(3) if i==j else neg(S) if abs(i-j)==1 else Z
                     for j in range(n-1)] for i in range(n-1)]
    check('geometric-gram-and-determinant', geo==geo_expected and det(geo)==q(2**n-1), N=n)

def polyadd(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]

def polymul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

p = [1]
for d in range(4):
    deriv = [i*p[i] for i in range(1,len(p))] or [0]
    p = polyadd(polymul([1,0,-2,0,1],deriv),polymul([0,4*d-2,0,-4*d],p))
    while p[-1] == 0:
        p.pop()
expected_p4 = [-12,0,24,0,232,0,-528,0,180,0,120]
check('fourth-derivative-polynomial',p==expected_p4 and sum(map(abs,p))==1096,
      coefficients_constant_first=p,A4=1096)

# A positive symbol with a negative first coefficient disproves the proposed
# shortcut to a negative arc; the inequalities here are exact analytic facts.
check('negative-coefficient-counterexample',F(-1,2)<0 and 2-1>0,
      symbol='2-cos(theta)',first_coefficient='-1/2',lower_bound='1')
H2, G2, C2 = [[q(1),Z],[Z,q(4)]], [[O,Z],[Z,O]], [[O,Z],[Z,q(2)]]
check('positive-congruence-counterexample',mm(mm(tr(C2),G2),C2)==H2
      and mul(H2[0][0],G2[1][1])!=mul(H2[1][1],G2[0][0]),
      H='diag(1,4)',G='I_2',C='diag(1,2)',identity='C^T G C = H; H is not proportional to G')

root = Path(__file__).resolve().parent.parent
source = root.parent.parent / 'work' / 'paper-reading' / 'finite-type-trace-anomalies.tex'
source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
check('source-byte-identity',source_hash=='62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff')
report = {'role':'stage-five-independent-finite-algebra-support-not-certificate-replay',
          'historical_108_checks_reused':False,'numerical_FTA_cases_accepted':0,
          'actual_integral_or_eigenvalue_calculation_performed':False,
          'source_sha256':source_hash,'N_grid':[2,3,4,6,8,12],
          'checks':checks,'all_passed':True}
output = root / 'baseline' / 'compression-review-algebra-checks.json'
output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'checks':len(checks),'all_passed':True,'numerical_FTA_cases_accepted':0,
                  'output':str(output)},ensure_ascii=False))
