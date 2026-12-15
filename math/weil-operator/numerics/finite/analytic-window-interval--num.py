#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
解析窗口（数值部分）：`A-STAR-ANALYTIC-WINDOW` 的独立高精度复算（route-a/legacy/attempts/finite/n-uniform-window.md §2–§7）。

状态：**数值**（mpmath 高精度，求积误差由分辨率加倍的自洽检验估计，**无严格误差界**）。
严格部分（区间算术）见 route-a/legacy/attempts/finite/analytic-window-interval--rigorous.py。

与语料脚本（--m3.py / --m3-core.py / --m3-arb.py）的独立性（刻意换了公式与算法）：
  (a) 偶块 M^{+,(N)}：不用定理 K 的 Lévy–Dirichlet 实空间积分，而用 **Fourier 侧**
        <g_m, QW_0 g_n> = ∫_R Θ_arch(t) F_m(t) F_n(t) dt,   F_n = 酉 Fourier 变换，
        F_0 = (2π)^{-1/2} L^{-1/2} · 2 sin(at)/t,  F_n = (2π)^{-1/2} (2/L)^{1/2} (-1)^n sin(at)·2t/(t²-ω_n²)，
      再加极点秩一项 ½<P,g_m><P,g_n>（1<λ²≤2 无原子，偶向量上 <N,g>=0）。
      [0,T] 上用 24 点 Gauss–Legendre 分板（几何加密到 0，此后按 1/4 周期），尾部 [T,∞)：
      sin² = (1-cos2at)/2，非振荡部分 mp.quad，振荡部分用分部积分渐近级数（T 取 2aT∈πZ，截到 g^{(7)}）。
      由此同时独立核验了定理 G/命题 B（τ00 的闭式）与定理 K（块的闭式）。
  (b) E(λ)：不用 Θ'·m 的外层 tanh-sinh 嵌套，而用分板 Gauss–Legendre（在 p 的零点 z1=4.4934 处断开），
      板内累积积分给 A,B,C，并用**两种形式**计算
        E1 = Θ(c_ψ/a) - ∫_0^{c_ψ} Θ'(c/a) m(c) dc/a - 2(sinh a - a)          （定理 I 的原式）
        E2 = ∫_0^{c_ψ} Θ(c/a) m'(c) dc - 2(sinh a - a),  m' = (2/π)(u·v)²   （Stieltjes 式；u 为 G 的顶本征向量，
                                                                                    v=(|p|,q)，Hellmann–Feynman）
      两式之差即求积误差的一个估计。
  (c) τ00：定理 G 的二重对数闭式、W 的直接求积、Fourier 引擎的 M_00 三方比对。
参数：mp.dps=40（奇浓缩部分与 E），Fourier 引擎 dps=30；分板宽 0.125（E）与 0.0625（收敛检验）；
      GL 24 点（degree 4）与 48 点（degree 5，收敛检验）。
收敛检验：c_ψ、E 在两档分辨率下之差；E1-E2；Fourier 引擎 T 加倍之差；τ00 三方之差。
用法：python3 route-a/legacy/attempts/finite/analytic-window-interval--num.py
"""
import os, time, sys
import mpmath as mp
from mpmath.calculus.quadrature import GaussLegendre

mp.mp.dps = 40
pi = mp.pi
QTR = mp.mpf(1)/4
LOGPI = mp.log(pi)
TH0 = mp.digamma(QTR) - LOGPI
SQ3 = mp.sqrt(3)
T0_START = time.time()
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def f(x, n=12): return mp.nstr(x, n)

def Th(t):  return mp.re(mp.digamma(mp.mpc(QTR, t/2))) - LOGPI
def dTh(t): return -mp.im(mp.polygamma(1, mp.mpc(QTR, t/2)))/2

_GL = {}
def gl(a, b, deg=4):
    if (deg, mp.mp.prec) not in _GL:
        _GL[(deg, mp.mp.prec)] = GaussLegendre(mp.mp).calc_nodes(deg, mp.mp.prec)
    h = (b - a)/2; m = (a + b)/2
    return [(m + h*x, h*w) for x, w in _GL[(deg, mp.mp.prec)]]

# ============================================================ odd concentration operator (Lemma I.1)
def pq(t):
    s, c = mp.sin(t), mp.cos(t)
    p = SQ3*(s - t*c)/t**2
    n2 = mp.mpf(1)/2 - mp.sin(2*t)/(4*t)
    q2 = n2 - p*p
    return p, (mp.sqrt(q2) if q2 > 0 else mp.mpf(0))
def dG(t):
    p, q = pq(t); k = 2/pi
    return (k*p*p, k*q*q, k*abs(p)*q)
def lam_max(A, B, C):
    return (A + B)/2 + mp.sqrt(((A - B)/2)**2 + C**2)
def top_vec(A, B, C, m):
    x, y = m - B, C
    if abs(x) < mp.mpf(10)**(-30) and abs(y) < mp.mpf(10)**(-30): x, y = C, m - A
    n = mp.sqrt(x*x + y*y); return x/n, y/n

Z1 = mp.findroot(lambda t: mp.sin(t) - t*mp.cos(t), mp.mpf('4.4934'))   # first positive zero of p

class OddConc:
    """cumulative A,B,C on panels; breakpoints at multiples of `width` and at z1."""
    def __init__(self, width, deg, cmax=mp.mpf(5)):
        self.deg = deg
        bps = [mp.mpf(k)*width for k in range(int(cmax/width) + 2)]
        bps = sorted(set([b for b in bps if abs(b - Z1) > width/100] + [Z1]))
        self.bps = bps
        self.G = [(mp.mpf(0),)*3]
        for j in range(len(bps) - 1):
            A, B, C = self.G[-1]
            for x, w in gl(bps[j], bps[j+1], deg):
                da, db, dc = dG(x); A += w*da; B += w*db; C += w*dc
            self.G.append((A, B, C))
    def G_at(self, c):
        j = max(i for i in range(len(self.bps)) if self.bps[i] <= c)
        A, B, C = self.G[j]
        if c > self.bps[j]:
            for x, w in gl(self.bps[j], c, self.deg):
                da, db, dc = dG(x); A += w*da; B += w*db; C += w*dc
        return A, B, C
    def m(self, c): return lam_max(*self.G_at(c))
    def cpsi(self):
        j = min(i for i in range(len(self.bps)) if lam_max(*self.G[i]) > 1)
        lo, hi = self.bps[j-1], self.bps[j]
        return mp.findroot(lambda c: self.m(c) - 1, (lo, hi), solver='anderson', tol=mp.mpf(10)**(-34))
    def nodes(self, cend):
        """outer GL nodes on [0,cend] (panels = breakpoints, z1 included) with m, m' at each node"""
        bps = [b for b in self.bps if b < cend] + [cend]
        out = []
        for j in range(len(bps) - 1):
            A0, B0, C0 = self.G[j]
            for x, w in gl(bps[j], bps[j+1], self.deg):
                A, B, C = A0, B0, C0
                for y, wy in gl(bps[j], x, self.deg):
                    da, db, dc = dG(y); A += wy*da; B += wy*db; C += wy*dc
                m = lam_max(A, B, C); theorem_one, theorem_two = top_vec(A, B, C, m)
                p, q = pq(x); mprime = (2/pi)*(theorem_one*abs(p) + theorem_two*q)**2
                out.append((x, w, m, mprime))
        return out

def E_pair(nodes, cps, a):
    """E1 (Theta' * m form, Thm I as written) and E2 (Stieltjes form Theta * m')."""
    a = mp.mpf(a)
    pole = 2*(mp.sinh(a) - a)
    J = mp.fsum(w*dTh(x/a)*m for x, w, m, mpr in nodes)/a
    E1 = Th(cps/a) - J - pole
    E2 = mp.fsum(w*Th(x/a)*mpr for x, w, m, mpr in nodes) - pole
    return E1, E2

# ============================================================ tau00, U, Lambda_8 (Thm G, Thm H, Lemma Theta)
def Ti2(z): return mp.im(mp.polylog(2, mp.mpc(0, z)) - mp.polylog(2, mp.mpc(0, -z)))/2
def intW_closed(L):
    q = mp.e**(-L/2)
    return 2*(pi**2/8 + mp.catalan - (mp.polylog(2, q) - mp.polylog(2, -q))/2 - Ti2(q))
def W(u): return mp.atanh(mp.e**(-u/2)) + mp.atan(mp.e**(-u/2))
def intW_quad(L): return mp.quad(W, [0, L/8, L/2, L])
def pole00(L): return 32*mp.sinh(L/4)**2/L
def tau00(L): return 2*intW_closed(L)/L + TH0 + pole00(L)
def U(L): return mp.log(4/L) + 1 + L**2/144 + pi/2 - L/(4*mp.cosh(L/2)) + TH0 + pole00(L)
def dU(L):
    return (-1/L + L/72 - 1/(4*mp.cosh(L/2)) + L*mp.sinh(L/2)/(8*mp.cosh(L/2)**2)
            + 8*mp.sinh(L/2)/L - 32*mp.sinh(L/4)**2/L**2)
def LamK(t, K=8):
    s = mp.fsum(t**2/((2*k + QTR*2)*((2*k + QTR*2)**2 + t**2)) for k in range(K))
    return TH0 + 2*s + mp.log(1 + t**2/(2*K + QTR*2)**2)/2

# ============================================================ even block, Fourier side
def even_block_fourier(lam2, N, Khalf=None):
    with mp.workdps(30):
        L = mp.log(mp.mpf(lam2)); a = L/2
        om = [pi*n/a for n in range(N+1)]
        cn = [1/mp.sqrt(L)] + [mp.sqrt(2/L)]*N
        half = pi/(2*a)                                  # quarter period of sin^2(at)... (period pi/a)
        if Khalf is None:
            Khalf = 2*int(mp.ceil(max(300/half, 4*(N+2))/2))
        T = Khalf*half                                   # 2aT = Khalf*pi  -> sin(2aT)=0, cos(2aT)=(-1)^Khalf
        # panels: geometric near 0 up to `half`, then quarter-period panels
        bps = [mp.mpf(0)]; b = mp.mpf('0.25')
        while b < half: bps.append(b); b *= 2
        bps += [k*half/2 for k in range(2, 2*Khalf + 1)]
        def rr(n, t): return 2/t if n == 0 else 2*t/(t*t - om[n]**2)
        pairs = [(m, n) for m in range(N+1) for n in range(m, N+1)]
        I = {pq_: mp.mpf(0) for pq_ in pairs}
        for j in range(len(bps) - 1):
            for t, w in gl(bps[j], bps[j+1], 4):
                s2 = mp.sin(a*t)**2; th = Th(t)
                r = [rr(n, t) for n in range(N+1)]
                for (m, n) in pairs: I[(m, n)] += w*th*s2*r[m]*r[n]
        om2 = 2*a; sgn = (-1)**Khalf
        for (m, n) in pairs:
            g = lambda t, m=m, n=n: Th(t)*rr(m, t)*rr(n, t)
            nonosc = mp.quad(lambda t: g(t)/2, [T, 2*T, mp.inf])
            # int_T^inf g cos(om2 t) dt = -sum_k (-1)^k g^{(2k+1)}(T) cos(om2 T)/om2^{2k+2}
            osc = -mp.fsum((-1)**k*mp.diff(g, T, 2*k + 1)*sgn/om2**(2*k + 2) for k in range(4))
            I[(m, n)] += nonosc - osc/2
        M = mp.matrix(N+1, N+1)
        sh = mp.sinh(L/4)
        Pv = [8*sh/mp.sqrt(L)] + [2*mp.sqrt(2/L)*(-1)**n*sh/(QTR + om[n]**2) for n in range(1, N+1)]
        for (m, n) in pairs:
            v = cn[m]*cn[n]*(-1)**(m + n)*I[(m, n)]/pi + Pv[m]*Pv[n]/2
            M[m, n] = M[n, m] = v
        return M
def eps1(lam2, N, **kw):
    M = even_block_fourier(lam2, N, **kw)
    if N == 0: return M[0, 0]
    with mp.workdps(30):
        return min(mp.eigsy(M, eigvals_only=True))

# ============================================================ bracketing root finder (Illinois)
def root(fun, lo, hi, tol=mp.mpf('1e-12')):
    a_, b_ = mp.mpf(lo), mp.mpf(hi); fa, fb = fun(a_), fun(b_)
    assert fa*fb < 0, ("no bracket", lo, hi, fa, fb)
    side = 0; c = a_
    for _ in range(200):
        c = (a_*fb - b_*fa)/(fb - fa); fc = fun(c)
        if fc == 0: return c
        if fc*fb > 0:
            b_, fb = c, fc
            if side == -1: fa /= 2
            side = -1
        else:
            a_, fa = c, fc
            if side == +1: fb /= 2
            side = +1
        if abs(b_ - a_) < tol: break
    return c

if __name__ == '__main__':
    P("# analytic-window-interval numerical (independent engines)  mp.dps=40 (odd sector), 30 (Fourier even block)")
    P(f"# Theta_arch(0) = {f(TH0, 20)}    z1 (first zero of p) = {f(Z1, 20)}")
    # ---------------- 1. c_psi
    t0 = time.time()
    OC = OddConc(mp.mpf('0.125'), 4)
    cps = OC.cpsi()
    OC2 = OddConc(mp.mpf('0.0625'), 5)
    cps2 = OC2.cpsi()
    P("## 1. c_psi (m_psi first reaches 1)")
    P(f"   panels 0.125 / GL24 : c_psi = {f(cps, 22)}")
    P(f"   panels 0.0625/ GL48 : c_psi = {f(cps2, 22)}     diff = {f(cps - cps2, 3)}")
    P(f"   corpus: 4.8744190 (engine 1, §5.1);  engine 2 printed 4.87441852")
    P(f"   beta(c*)=1 (trace bound): c* = {f(mp.findroot(lambda c: c/pi - mp.si(2*c)/(2*pi) - 1, 3.9), 15)}")
    for c in (1, 2, 3, 4):
        P(f"   m_psi({c}) = {f(OC.m(mp.mpf(c)), 16)}")
    P(f"   [{time.time()-t0:.1f}s]")
    # ---------------- 2. U(L) monotonicity
    P("## 2. U(L) on (0, log 2]: stationary point")
    Lst = mp.findroot(dU, mp.mpf('0.53'))
    P(f"   U'(L)=0 at L* = {f(Lst, 18)}   lambda*^2 = e^L* = {f(mp.e**Lst, 18)}   U(L*) = {f(U(Lst), 18)}")
    P(f"   U'(L*-0.05) = {f(dU(Lst - mp.mpf('0.05')), 6)}   U'(L*+0.05) = {f(dU(Lst + mp.mpf('0.05')), 6)}   "
      f"U''(L*) = {f(mp.diff(dU, Lst), 8)}")
    grid = [mp.log(mp.mpf(1) + mp.mpf(k)/1000) for k in range(1, 1001)]
    sg = [dU(L) for L in grid]
    changes = [i for i in range(1, len(sg)) if sg[i-1]*sg[i] < 0]
    P(f"   sign changes of U' on the 1000-point grid lambda^2 in (1,2]: {len(changes)} "
      f"(at lambda^2 ~ {[f(mp.e**grid[i], 6) for i in changes]})")
    P(f"   => U strictly decreasing on (1, {f(mp.e**Lst, 10)}], strictly increasing on [{f(mp.e**Lst, 10)}, 2]  (rigorous proof: route-a/legacy/attempts/finite/analytic-window-interval--rigorous.py)")
    # ---------------- 3. table
    P("## 3. table (Sec 7.2): E [two forms, two resolutions], tau00 [3 ways], eps1^(1), eps1^(2) [Fourier engine], U")
    nodesA = OC.nodes(cps); nodesB = OC2.nodes(cps2)
    P(f"   E nodes: {len(nodesA)} (coarse) / {len(nodesB)} (fine)")
    lam2s = ['1.3247', '1.5', '1.7', '1.8', '1.8149', '1.9', '1.95', '1.99', '2.0']
    rows = {}
    for s in lam2s:
        t1 = time.time()
        l2 = mp.mpf(s); L = mp.log(l2); a = L/2
        E1, E2 = E_pair(nodesA, cps, a); E1f, E2f = E_pair(nodesB, cps2, a)
        tc = tau00(L); tq = 2*intW_quad(L)/L + TH0 + pole00(L)
        e0 = eps1(l2, 0); e1 = eps1(l2, 1); e2 = eps1(l2, 2)
        u = U(L); lam8 = LamK(2*pi/L); thi = Th(2*pi/L)
        rows[s] = dict(E=E1f, tau=tc, e1=e1, e2=e2, U=u)
        P(f"   lam2={s:7s} E={f(E1f,13)}  [E1-E2={f(E1-E2,2)}, coarse-fine={f(E1-E1f,2)}, fine E1-E2={f(E1f-E2f,2)}]")
        P(f"              tau00: closed={f(tc,13)}  quad={f(tq,13)}  Fourier M00={f(e0,13)}  (max diff {f(max(abs(tc-tq),abs(tc-e0)),2)})")
        P(f"              eps1^(1)={f(e1,13)}  eps1^(2)={f(e2,13)}  U={f(u,13)}  Lambda_8={f(lam8,10)}  Theta(2pi/L)={f(thi,10)}")
        P(f"              margins: E-U={f(E1f-u,10)}  E-tau00={f(E1f-tc,10)}  E-eps1^(2)={f(E1f-e2,10)}   [{time.time()-t1:.1f}s]")
    # Fourier-engine truncation check at lambda^2=2
    e2b = eps1(mp.mpf(2), 2, Khalf=2*int(mp.ceil(600/(pi/mp.log(2)))/2+2))
    P(f"   Fourier engine T-doubling check at lambda^2=2: eps1^(2) diff = {f(rows['2.0']['e2'] - e2b, 3)}")
    # ---------------- 4. thresholds
    P("## 4. thresholds (roots in lambda^2 of the one-variable inequalities)")
    Efun = lambda l2: E_pair(nodesB, cps2, mp.log(l2)/2)[0]
    thr = {}
    t1 = time.time()
    thr['E=U'] = root(lambda l2: Efun(l2) - U(mp.log(l2)), '1.80', '1.83')
    thr['E=tau00'] = root(lambda l2: Efun(l2) - tau00(mp.log(l2)), '1.80', '1.84')
    thr['U=Lambda8'] = root(lambda l2: LamK(2*pi/mp.log(l2)) - U(mp.log(l2)), '2.1', '2.3')
    thr['tau00=Theta'] = root(lambda l2: Th(2*pi/mp.log(l2)) - tau00(mp.log(l2)), '2.1', '2.3')
    thr['Theta=U'] = root(lambda l2: Th(2*pi/mp.log(l2)) - U(mp.log(l2)), '2.1', '2.3')
    P(f"   [{time.time()-t1:.1f}s for the closed-form thresholds]")
    thr['E=eps1(1)'] = root(lambda l2: Efun(l2) - eps1(l2, 1), '1.99', '2.01', tol=mp.mpf('1e-10'))
    thr['E=eps1(2)'] = root(lambda l2: Efun(l2) - eps1(l2, 2), '2.0', '2.01', tol=mp.mpf('1e-10'))
    corpus = {'E=U': '1.814905117', 'E=tau00': '1.820075889', 'E=eps1(1)': '1.997811529',
              'E=eps1(2)': '2.003882517', 'U=Lambda8': '2.180451179', 'tau00=Theta': '2.208723551',
              'Theta=U': '(m3.py: 2.1946649)'}
    for k, v in thr.items():
        P(f"   {k:12s}: lambda^2 = {f(v, 12)}    corpus {corpus[k]}")
    # ---------------- 5. margins
    P("## 5. margins")
    for s in ('1.5', '1.8', '1.8149'):
        P(f"   E-U at lambda^2={s}: {f(rows[s]['E'] - rows[s]['U'], 10)}")
    P(f"   E-eps1^(2) at lambda^2=2: {f(rows['2.0']['E'] - rows['2.0']['e2'], 10)}   (corpus +0.002879022, engine-2 +0.002879492)")
    for s in ('1.814905', '1.8149061'):
        l2 = mp.mpf(s); P(f"   E-U at lambda^2={s}: {f(Efun(l2) - U(mp.log(l2)), 6)}")
    P(f"# total {time.time()-T0_START:.1f}s")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'analytic-window-interval--num.out.txt'), 'w').write("\n".join(OUT) + "\n")
    P("done")
