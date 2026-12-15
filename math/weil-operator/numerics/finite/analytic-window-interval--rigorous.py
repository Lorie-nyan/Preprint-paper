#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
解析窗口（严格部分）：A1★(ii) 的初等比较 E(λ) > U(L) 在 1 < λ² ≤ λ²_end 上的**区间一致**证明（区间算术）。

状态：**严格**（python-flint 0.9.0 / arb 球算术，ctx.prec=128；所有积分用 acb.integral（Petras 算法，
带严格误差界）；有限和的每一项都是球；判定只用 arb 的确定比较 x>0（整个球为正））。
例外（如实标注）：U'' 在 (0,0.05] 上的正性、L→0 渐近段所用的 Lemma Θ、E 的单调性与引理 D 是手写引理（见 route-a/legacy/attempts/finite/analytic-window-interval.md §1 (A)(D)），
不是机器验证；其余全部机器验证。

需要证明的陈述（定理 I ＋ 定理 H 的比较）：对一切 λ² ∈ (1, λ²_end]，
      E(a) > U(L),   a = log λ, L = 2a,
      E(a) = ∫_0^{c_ψ} Θ(c/a) d m̄(c) − 2(sinh a − a),  m̄ = min(1, m_ψ)（与 a 无关的概率测度）.
证明结构：
  (A) U 在 (0, log2] 上严格凸（U''>0：(0,0.05] 手写界，[0.05, log2] 球算术二分），U' 恰有一个零点 L*，
      严格包在 [L−, L+] 内（U'(L−)<0<U'(L+)）⟹ U 在 (0,L*] 递减、在 [L*, log2] 递增。
  (B) 递增段 [L+, L_end]：E 关于 a 递减（定理 I），U 递增 ⟹ E−U 递减 ⟹ 只需 E_low(L_end) > U_up(L_end)。
      夹缝 [L−, L+]：E(L) ≥ E_low(L+)，U(L) ≤ max(U(L−),U(L+))（凸函数）。
  (C) 递减段 [L_0, L−]：有限分割 L_0<L_1<…<L_k=L−，每段 E(L) ≥ E_low(L_i)、U(L) ≤ U_up(L_{i−1})。
  (D) 渐近段 (0, L_0]：E(a) − log(1/a) ≥ κ_E(a_0)（Lemma Θ ＋ 层饼，与 a 无关的下界），
      U(L) − log(1/a) ≤ κ_U(L_0)（初等），κ_E > κ_U。
  (E) 附带：A1★(i) 的 U(L) < Λ_8(L) 在 (0, log2] 上的严格覆盖（(0,0.01] 渐近界＋[0.01,log2] 球二分），
      因为 §7.1 对 (i) 也只有 4000 点网格，而 U 在递减段上同样不能靠端点。
E 的严格下界（任意 a、任意 c_n；层饼给出的 E_low ≤ E 对任何截断 c_n 成立）：
      E ≥ Θ(c_n/a) − Σ_i ∫_{I_i} F'(c) m(c) dc − 2(sinh a − a),   F(c)=Θ(c/a),
  其中在每个格子区间 I_i=[c_{i−1},c_i] 上：G(c) ≤ G(c_{i−1}) + (c−c_{i−1})·D_i（逐元，D_i = G' 各元在 I_i 上的上确界，
  由球求值给出），λ_max 对 (A,B,C≥0) 逐元单调，且 s ↦ λ_max(G_{i−1}+sD_i) 凸 ⟹ m(c) ≤ 弦 φ_i(0)+(s/h)(φ_i(h)−φ_i(0))；
  若 F 在 I_i 上凹（Θ''<0，Hurwitz ζ 球求值验证），∫_{I_i}(F_i−F) ≤ hΔF_i/2 ⟹ ∫_{I_i}F'm ≤ ΔF_i(φ_i(0)+φ_i(h))/2
  （梯形型，O(h²) 精度），否则 ≤ ΔF_i φ_i(h)。G(c_i) 由 acb.integral 严格累积（p、q 在 t≤1.5 用精确有理系数幂级数，
  q = t³√R(t)，消去了 n2−p² 的灾难性相消；t>1.5 用闭式；p 的零点 z1 用二进有理数严格夹住并单独处理）。
参数：粗格 h=2^-8（用于分割点与渐近常数），细格 h=2^-14（端点）；prec=128。
收敛检验：E_low 与 route-a/legacy/attempts/finite/analytic-window-interval--num.py 的高精度 E 之差（应为 O(h²) 的正数）。
用法：python3 route-a/legacy/attempts/finite/analytic-window-interval--rigorous.py
"""
import os, time, sys, math
from fractions import Fraction as Fr
from flint import arb, acb, ctx
ctx.prec = 128
T_START = time.time()
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def s_(x, n=12): return x.str(n, radius=False) if isinstance(x, arb) else str(x)

PI = arb.pi(); K2PI = 2/PI; SQ3 = arb(3).sqrt(); QTR = arb(1)/4; LOGPI = PI.log()
TH0 = acb(QTR).digamma().real - LOGPI
def Theta(t):       # t: arb (point or ball)
    return acb(QTR, t/2).digamma().real - LOGPI
def Theta2(t):      # Theta''(t) = (1/2) Re zeta(3, 1/4 + i t/2)
    return acb(3).zeta(acb(QTR, t/2)).real/2
def dy(num, e):      # exact dyadic arb num/2^e
    return arb(num)/arb(2)**e
def ball(lo, hi):   # arb ball containing [lo, hi]
    return lo.union(hi)

# ============================================================ exact power series for small t
KP = 30
Pc = {2*k - 1: Fr((-1)**(k + 1)*2*k, math.factorial(2*k + 1)) for k in range(1, 2*KP)}      # P=(sin t - t cos t)/t^2
Nc = {2*k: Fr((-1)**(k + 1)*2**(2*k - 1), math.factorial(2*k + 1)) for k in range(1, 2*KP)}  # n2 = 1/2 - sin2t/(4t)
DEG = 2*KP
P2 = {}
for d1, c1 in Pc.items():
    for d2, c2 in Pc.items():
        P2[d1 + d2] = P2.get(d1 + d2, Fr(0)) + c1*c2
Qc = {d: Nc.get(d, Fr(0)) - 3*P2.get(d, Fr(0)) for d in range(2, 4*KP, 2)}
assert Qc[2] == 0 and Qc[4] == 0 and Qc[6] > 0
RMAX = Fr(8, 5)                                   # series used only for |z| <= 1.6
# tail bounds (majorants) for |z| <= RMAX
def fr_arb(q): return arb(q.numerator)/arb(q.denominator)
eP = sum(abs(c)*RMAX**d for d, c in Pc.items() if d > 2*KP - 1)
eR = sum(abs(Nc.get(d, 0))*RMAX**(d - 6) for d in range(DEG + 2, 4*KP, 2)) \
   + 3*sum(sum(abs(Pc[i])*abs(Pc[d - i]) for i in Pc if (d - i) in Pc)*RMAX**(d - 6) for d in range(DEG + 2, 4*KP, 2))
assert eP < Fr(1, 10**60) and eR < Fr(1, 10**40)
eP_a = fr_arb(eP)*2; eR_a = fr_arb(eR)*2          # factor 2 covers the (super-exponentially small) remainder beyond 4KP
Pco = [fr_arb(Pc.get(d, Fr(0))) for d in range(0, 2*KP)]
Rco = [fr_arb(Qc[d]) for d in range(6, DEG + 1, 2)]    # R(t) = sum Rco[j] t^(2j)
def _err(e, z):
    return acb(arb(0, e), arb(0, e)) if isinstance(z, acb) else arb(0, e)
def P_ser(z):
    s = Pco[2*KP - 1] + 0*z                        # Horner in z^2 for the odd polynomial
    for d in range(2*KP - 3, 0, -2):
        s = s*z*z + Pco[d]
    return s*z + _err(eP_a, z)
def R_ser(z):
    s = Rco[-1] + 0*z
    for c in reversed(Rco[:-1]): s = s*z*z + c
    return s + _err(eR_a, z)
# check the series against the closed form at t = 1.2
_t = arb('1.2')
assert abs((P_ser(_t) - (_t.sin() - _t*_t.cos())/_t**2).mid()) < arb('1e-35')

def p_closed(z): return SQ3*(z.sin() - z*z.cos())/(z*z)
def n2_closed(z): return 1/(0*z + 2) - (2*z).sin()/(4*z)
TS = arb('1.5')    # series for t <= 1.5, closed forms above

# ============================================================ integrands for acb.integral
NAN = acb(arb.nan())
def _inR(z): return abs(z).upper() <= arb(RMAX.numerator)/RMAX.denominator
def fA_ser(z, an):
    if not _inR(z): return NAN                    # tail bounds only valid for |z| <= 1.6
    p = SQ3*P_ser(z); return p*p
def fC_ser(z, an):
    if not _inR(z): return NAN
    p = SQ3*P_ser(z); return p*z*z*z*R_ser(z).sqrt(analytic=an)
def fA_cl(z, an): p = p_closed(z); return p*p
def fC_cl_pos(z, an): p = p_closed(z); return p*(n2_closed(z) - p*p).sqrt(analytic=an)
def fC_cl_neg(z, an): p = p_closed(z); return -p*(n2_closed(z) - p*p).sqrt(analytic=an)
def beta(c): return c/PI - (2*c).si()/(2*PI)                 # tr Q_c = A + B

def lam_max(A, B, C):
    return (A + B)/2 + (((A - B)/2)**2 + C*C).sqrt()

# ============================================================ z1 (first positive zero of p) -- dyadic enclosure
import mpmath as _mp
_mp.mp.dps = 50
_z1 = _mp.findroot(lambda t: _mp.sin(t) - t*_mp.cos(t), _mp.mpf('4.4934'))
_N1 = int(_mp.floor(_z1*_mp.mpf(2)**100))
z1_lo = dy(_N1 - 2**30, 100); z1_hi = dy(_N1 + 2**30, 100)      # width 2^-69
g_ = lambda t: t.sin() - t*t.cos()
assert g_(z1_lo) > 0 and g_(z1_hi) < 0, "z1 enclosure failed"
# p decreasing on [4.3, 4.7]:  d/dt[(sin t - t cos t)/t^2] = sin t/t - 2(sin t - t cos t)/t^3 < 0
_b = ball(arb('4.3'), arb('4.7'))
assert (_b.sin()/_b - 2*(_b.sin() - _b*_b.cos())/_b**3) < 0

# ============================================================ the c-grid and the chord data (independent of a)
def build_grid(e_h, c_end):
    """grid 0=c0<...<cn=c_end (dyadic, step 2^-e_h) with z1_lo, z1_hi inserted; returns list of intervals with
       (lo, hi, phi0_up, phih_up) and the cumulative G enclosure."""
    h = dy(1, e_h)
    pts = []; k = 0
    while True:
        x = h*k
        if x >= c_end: break
        if not (x > z1_lo and x < z1_hi): pts.append(x)
        k += 1
    pts = [x for x in pts if not (x.overlaps(ball(z1_lo, z1_hi)))]
    pts += [z1_lo, z1_hi, c_end]
    pts.sort(key=lambda x: float(x.mid()))
    A = arb(0); B = arb(0); C = arb(0)
    iv = []
    nint = 0
    for i in range(1, len(pts)):
        lo, hi = pts[i - 1], pts[i]
        w = hi - lo
        if lo.overlaps(z1_lo) and hi.overlaps(z1_hi) and float(w.mid()) < 1e-20:
            # sliver around z1: crude bounds (sup of each integrand <= 1)
            bl = ball(lo, hi); p = p_closed(bl); q2 = (n2_closed(bl) - p*p)
            Da = K2PI*p.abs_upper()**2; Db = K2PI*max(q2.upper(), arb(0)); Dc = K2PI*p.abs_upper()*Db.sqrt()
            dA = arb(0).union(w*Da); dB = arb(0).union(w*Db); dC = arb(0).union(w*Dc)
        else:
            bl = ball(lo, hi)
            if hi <= TS:
                p = SQ3*P_ser(bl); q2 = bl**6*R_ser(bl)
                fA, fC = fA_ser, fC_ser
            else:
                p = p_closed(bl); q2 = n2_closed(bl) - p*p
                fA = fA_cl; fC = fC_cl_pos if hi <= z1_lo else fC_cl_neg
                # sign of p on this interval (needed for fC): positive before z1, negative after
                if hi <= z1_lo: assert p > 0 or lo >= arb('4.3'), ("p sign", lo)
                else: assert p < 0 or hi <= arb('4.7'), ("p sign", lo)
            Da = K2PI*p.abs_upper()**2
            q2u = max(q2.upper(), arb(0))
            Db = K2PI*q2u; Dc = K2PI*p.abs_upper()*q2u.sqrt()
            dA = K2PI*acb.integral(fA, lo, hi, abs_tol=arb(2)**-118).real
            dC = K2PI*acb.integral(fC, lo, hi, abs_tol=arb(2)**-118, eval_limit=200000).real
            dB = (beta(hi) - beta(lo)) - dA
            nint += 2
            assert dC.rad() < arb('1e-25') and dA.rad() < arb('1e-25'), ("integral too wide", lo, dA, dC)
        Au, Bu, Cu = A.upper(), B.upper(), C.upper()
        phi0 = lam_max(Au, Bu, Cu).upper()
        phih = lam_max(Au + w*Da, Bu + w*Db, Cu + w*Dc).upper()
        iv.append((lo, hi, phi0, phih))
        A += dA; B += dB; C += dC
    return iv, (A, B, C), nint

# ============================================================ concavity of Theta (t-space, independent of a)
def verify_concave(t_lo, t_hi, n0=400):
    """cover [t_lo,t_hi] by geometric balls and verify Theta''<0 on each (bisecting on failure)."""
    r = (t_hi/t_lo)**(arb(1)/n0)
    stack = []; x = t_lo
    for _ in range(n0):
        y = x*r; stack.append((x, y)); x = y
    stack[-1] = (stack[-1][0], t_hi)
    nb = 0
    while stack:
        x, y = stack.pop()
        nb += 1
        if Theta2(ball(x, y)) < 0: continue
        if float((y - x).mid()) < 1e-6: return False, nb
        m = (x + y)/2; stack += [(x, m), (m, y)]
    return True, nb

# ============================================================ E lower bound
def E_low(a, grid, concave_from):
    """rigorous lower bound for E(a) from the chord data; `concave_from` = t_c (Theta concave on [t_c, T_MAX])."""
    iv = grid
    Fprev = Theta(iv[0][0]/a)
    J = arb(0); n_conc = 0
    for (lo, hi, phi0, phih) in iv:
        F = Theta(hi/a)
        dF = (F - Fprev).upper()
        if dF < 0: dF = arb(0)
        if lo/a >= concave_from and hi/a <= T_MAX:
            J += dF*(phi0 + phih)/2; n_conc += 1
        else:
            J += dF*phih
        Fprev = F
    pole = 2*(a.sinh() - a)
    return (Fprev - J - pole), n_conc

def U(L): return (4/L).log() + 1 + L*L/144 + PI/2 - L/(4*(L/2).cosh()) + TH0 + 32*(L/4).sinh()**2/L
def dU(L):
    return (-1/L + L/72 - 1/(4*(L/2).cosh()) + L*(L/2).sinh()/(8*(L/2).cosh()**2)
            + 8*(L/2).sinh()/L - 32*(L/4).sinh()**2/(L*L))
def d2U(L):
    ch, sh = (L/2).cosh(), (L/2).sinh()
    return (1/(L*L) + arb(1)/72 + sh/(8*ch**2) + (sh + L*ch/2)/(8*ch**2) - L*sh**2/(8*ch**3)
            + 4*ch/L - 16*sh/(L*L) + 64*(L/4).sinh()**2/L**3)

T_MAX = arb(200)

if __name__ == '__main__':
    P("# analytic-window-interval rigorous (arb, prec=128)")
    P(f"# Theta_arch(0) = {s_(TH0, 20)}   z1 in [{s_(z1_lo, 25)}, {s_(z1_hi, 25)}]")
    # ---------------------------------------------------------------- (A) convexity of U, bracket of L*
    P("## (A) U strictly convex on (0, log 2]; unique minimiser L*")
    # (0, 0.05]: hand bound (analytic-window-interval.md §1 (A)): U'' >= 1/L^2 - 16.01/L - 4e-6 > 0.   [0.05, log2]: ball bisection
    stack = [(arb('0.05'), arb(2).log())]; nb = 0; ok = True
    while stack:
        x, y = stack.pop(); nb += 1
        if d2U(ball(x, y)) > 0: continue
        if float((y - x).mid()) < 1e-9: ok = False; break
        m = (x + y)/2; stack += [(x, m), (m, y)]
    P(f"   U''>0 on [0.05, log 2]: {ok}  ({nb} balls)")
    # bracket of L* (U' increasing)
    Lm = arb('0.548774617'); Lp = arb('0.548774618')
    P(f"   U'({s_(Lm,12)}) = {s_(dU(Lm), 5)} < 0 : {dU(Lm) < 0};   U'({s_(Lp,12)}) = {s_(dU(Lp), 5)} > 0 : {dU(Lp) > 0}")
    P(f"   => L* in [{s_(Lm,12)}, {s_(Lp,12)}],  lambda*^2 in [{s_(Lm.exp(),12)}, {s_(Lp.exp(),12)}],"
      f"  U(L*) in {U(ball(Lm, Lp)).str(12)}")
    # ---------------------------------------------------------------- concavity of Theta
    t0 = time.time()
    okc, nbc = verify_concave(arb('0.3'), T_MAX)
    T_C = arb('0.3') if okc else None
    P(f"## Theta''<0 on [0.3, {s_(T_MAX,4)}] (Hurwitz zeta balls): {okc}  ({nbc} balls, {time.time()-t0:.1f}s)")
    P(f"   (and Theta''(0.2) = {s_(Theta2(arb('0.2')), 6)} > 0: the inflection is in (0.2, 0.3))")
    # ---------------------------------------------------------------- grids
    c_end = dy(int(4.874420382863 * 2**40), 40)          # any c_n is valid; this is ~c_psi from below
    t0 = time.time()
    gridC, Gend, nI = build_grid(8, c_end)
    P(f"## coarse grid h=2^-8: {len(gridC)} intervals, {nI} rigorous integrals, {time.time()-t0:.1f}s;"
      f"  m(c_n) enclosure {lam_max(*Gend).str(15)}")
    # ---------------------------------------------------------------- (D) asymptotic segment
    P("## (D) asymptotic segment 0 < L <= L0 = 0.05 (a <= a0 = 0.025)")
    L0 = arb('0.05'); a0 = L0/2; KK = 8
    bk = [arb(2*k) + arb(1)/2 for k in range(KK + 1)]
    def g(c):
        tt = c/a0
        return TH0 + 2*sum((tt*tt/(bk[k]*(bk[k]**2 + tt*tt)) for k in range(KK)), arb(0)) + (c/bk[KK]).log()
    S3 = sum((1/bk[k]**3 for k in range(KK)), arb(0))
    delta = gridC[0][1]
    first = 2/(9*PI)*(delta**3/3 + 4*S3*delta**5/(5*a0*a0))
    J = first; gprev = g(delta)
    for (lo, hi, phi0, phih) in gridC[1:]:
        gv = g(hi); dg = (gv - gprev).upper(); J += max(dg, arb(0))*phih; gprev = gv
    kE = gprev - J - 2*(a0.sinh() - a0)
    SL = (L0/4).sinh()/(L0/4)
    kU = arb(2).log() + 1 + PI/2 + TH0 + L0*L0/144 + 2*L0*SL*SL
    P(f"   kappa_E(a0) >= {s_(kE.lower(), 10)}   kappa_U(L0) <= {s_(kU.upper(), 10)}   margin {s_((kE - kU).lower(), 8)}")
    P(f"   => E - U >= kappa_E - kappa_U > 0 on (0, L0]: {(kE - kU) > 0}")
    # ---------------------------------------------------------------- (C) decreasing segment partition
    P("## (C) decreasing segment [L0, L-]: partition with E_low(L_i) > U(L_{i-1})")
    t0 = time.time()
    Ls = [L0]
    ratio = arb('1.12')
    while Ls[-1] < Lm:
        nxt = Ls[-1]*ratio
        if nxt > Lm: nxt = Lm
        Ls.append(nxt)
    chain_ok = True; worst = None; rows = []
    i = 1
    while i < len(Ls):
        El, _ = E_low(Ls[i]/2, gridC, T_C)
        Uu = U(Ls[i - 1]).upper()
        mg = (El - Uu).lower()
        if not mg > 0:
            # refine: insert midpoint
            Ls.insert(i, (Ls[i - 1] + Ls[i])/2); continue
        rows.append((Ls[i - 1], Ls[i], mg))
        if worst is None or mg < worst[2]: worst = (Ls[i - 1], Ls[i], mg)
        i += 1
    P(f"   {len(rows)} pieces, all E_low(L_i) - U_up(L_(i-1)) > 0;  smallest margin {s_(worst[2], 6)} on "
      f"[{s_(worst[0], 6)}, {s_(worst[1], 6)}]  ({time.time()-t0:.1f}s)")
    for (x, y, mg) in rows[::max(1, len(rows)//8)] + [rows[-1]]:
        P(f"     L in [{s_(x,6)}, {s_(y,6)}]  (lambda^2 in [{s_(x.exp(),6)}, {s_(y.exp(),6)}])  margin >= {s_(mg,6)}")
    # gap [L-, L+]
    El_p, _ = E_low(Lp/2, gridC, T_C)
    mg_gap = (El_p - max(U(Lm).upper(), U(Lp).upper())).lower()
    P(f"   gap [L-, L+]: E_low(L+) - max U = {s_(mg_gap, 6)} > 0 : {mg_gap > 0}")
    # ---------------------------------------------------------------- (B) endpoints on the increasing segment
    P("## (B) increasing segment [L+, L_end]: E-U decreasing -> endpoint value suffices")
    for lam2 in ('1.5', '1.8'):
        L = arb(lam2).log(); El, nc = E_low(L/2, gridC, T_C)
        P(f"   coarse grid, lambda^2={lam2}: E_low = {s_(El.lower(), 12)}   E_low-U = {s_((El - U(L)).lower(), 10)}")
    t0 = time.time()
    gridF, GendF, nIF = build_grid(14, c_end)
    P(f"   fine grid h=2^-14: {len(gridF)} intervals, {nIF} rigorous integrals, {time.time()-t0:.1f}s;"
      f"  m(c_n) enclosure {lam_max(*GendF).str(15)}")
    Enum = {'1.5': '0.556014975975', '1.8': '0.1775032038966', '1.8149': '0.1631267652414'}
    for lam2 in ('1.5', '1.8', '1.8149', '1.814905', '1.814906', '1.8149061'):
        t1 = time.time()
        L = arb(lam2).log(); El, nc = E_low(L/2, gridF, T_C)
        mg = (El - U(L)).lower()
        extra = f"   E_num - E_low = {s_(arb(Enum[lam2]) - El.lower(), 3)}" if lam2 in Enum else ""
        P(f"   fine grid, lambda^2={lam2:9s}: E_low = {s_(El.lower(), 13)}   E_low - U >= {s_(mg, 8)}   "
          f"certified: {mg > 0}{extra}   [{time.time()-t1:.1f}s, {nc} concave intervals]")
    # ---------------------------------------------------------------- (E) side check: part (i), U(L) < Lambda_8(L)
    P("## (E) side check, A1*(i): U(L) < Lambda_8(L) on (0, log 2]  (same monotonicity gap as (ii) on U's decreasing segment)")
    def Lam8(L):
        t = 2*PI/L
        return TH0 + 2*sum((t*t/(bk[k]*(bk[k]**2 + t*t)) for k in range(8)), arb(0)) + (1 + t*t/bk[8]**2).log()/2
    Ls = arb('0.01'); ts = 2*PI/Ls; SLs = (Ls/4).sinh()/(Ls/4)
    asym = (TH0 + 2*sum((ts*ts/(bk[k]*(bk[k]**2 + ts*ts)) for k in range(8)), arb(0)) + (2*PI/bk[8]).log()
            - ((arb(4)).log() + 1 + PI/2 + TH0 + Ls*Ls/144 + 2*Ls*SLs*SLs))
    P(f"   (0, 0.01]: Lambda_8 - U >= {s_(asym.lower(), 8)} > 0 : {asym > 0}   [limit L->0 is 1.3532, NOT 2.354 as §7.1 states]")
    stack = [(Ls, arb(2).log())]; nb = 0; okE = True; mn = None
    while stack:
        x, y = stack.pop(); nb += 1
        d = Lam8(ball(x, y)) - U(ball(x, y))
        if d > 0:
            mn = d.lower() if mn is None or d.lower() < mn else mn; continue
        if float((y - x).mid()) < 1e-9: okE = False; break
        m = (x + y)/2; stack += [(x, m), (m, y)]
    P(f"   [0.01, log 2]: Lambda_8 - U > 0 on all {nb} balls: {okE}  (smallest ball lower bound {s_(mn, 6)})")
    P(f"   margin at L=log2: {s_((Lam8(arb(2).log()) - U(arb(2).log())), 10)}")
    P(f"# total {time.time()-T_START:.1f}s")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'analytic-window-interval--rigorous.out.txt'), 'w').write("\n".join(OUT) + "\n")
    P("done")
