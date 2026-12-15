---
rev: 17
route: A
area: finite
records: [A-EPS1-INTERVAL-CA, UNVER-EPS1-INTERVAL-UB, A-STAR-ANALYTIC-WINDOW, CCM25-GAP1, UNVER-WEIGHTED-CS]
supersedes: []
outcome: ADVANCE
summary: A1★(ii) 于 $1.814906<\lambda^{2}\le2$ 对一切 $N\ge1$ 的区间一致证书（`A-EPS1-INTERVAL-CA`，结清 `UNVER-EPS1-INTERVAL-UB`）：$N\ge2$ 用 $\sup\epsilon_1^{(2)}<E$，$N=1$ 用 $\epsilon_1^{(1)}<\langle h_1,QW_\lambda h_1\rangle$；$\epsilon_1$ 侧用跳跃块增、逃逸块减的单调性与二进分割点上的点求值，$E$ 侧用下界的单调性；由此 `A-STAR-ANALYTIC-WINDOW` 是证书定理。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：G(u)=u w(u) 于 (0,log2] 的严格递增证明；D_a 与 B_a 的分拆单调包络；λ²∈(1.814906,2] 对 N=1 与 N≥2 分别认证的实际32/4片区间证书。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# $\epsilon_1^{(2)}$ 与 $\epsilon_1^{(1)}$ 在 $1.814906<\lambda^{2}\le2$ 上的区间一致证书：A1★(ii) 对一切 $N\ge1$

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 17，其中的状态标注与此不同时以此为准）
>
> - `A-EPS1-INTERVAL-CA` `THM-CA`
> - `UNVER-EPS1-INTERVAL-UB` `CLOSED`，由 `A-EPS1-INTERVAL-CA` 结清
> - `A-STAR-ANALYTIC-WINDOW` `THM-CA`
> - `CCM25-GAP1` `OPEN`
> - `UNVER-WEIGHTED-CS` `OPEN`

## 0. 头部

### CLAIM

**`A-EPS1-INTERVAL-CA` `THM-CA`.** 对一切 $1.814906<\lambda^{2}\le2$：

- (a) $\epsilon_1^{(2)}(\lambda)<E(\lambda)$，故对一切 $N\ge2$，$\epsilon_1^{(N)}\le\epsilon_1^{(2)}<E\le\epsilon_2^{(\infty)}\le\epsilon_2^{(N)}$；
- (b) $\epsilon_1^{(1)}(\lambda)<\epsilon_2^{(1)}(\lambda)=\langle h_1,QW_\lambda h_1\rangle$。

于是 A1★(ii) 在该区间上对一切 $N\ge1$ 成立。与 `A-ANALYTIC-WINDOW-INTERVAL-CA` `THM-CA`（(ii) 于 $1<\lambda^{2}\le1.814906$）合起来，A1★(ii) 于 $1<\lambda^{2}\le2$ 对一切 $N\ge1$ 为 `THM-CA`；这结清缺口 `UNVER-EPS1-INTERVAL-UB`（该缺口的 (a)(b) 两部分），`A-STAR-ANALYTIC-WINDOW` 由 `THM-COND` 升为 `THM-CA`。

记号同 `route-a/legacy/attempts/finite/n-uniform-window.md` §1：$a=\log\lambda$，$L=2a$，$\epsilon_1^{(N)}$、$\epsilon_2^{(N)}$ 是 $QW_\lambda$ 在 $E_N$ 上偶块、奇块的最小特征值，$E(\lambda)$ 是定理 I 的 $N$-无关下界，$g_n$、$h_n$ 是偶、奇扇区的规范基，$w(\tau)=\frac{e^{\tau/2}}{2\sinh\tau}$，$W(u)=\int_u^\infty w$。

### HYP

- `A-ODD-GROUND-LB` `THM`（定理 I）：对一切 $N\ge1$，$\epsilon_2^{(N)}\ge\epsilon_2^{(\infty)}\ge E(\lambda)$，$E$ 关于 $a$ 严格递减。分割点上 $E$ 的严格下界 $E_{\rm low}$ 用 `A-ANALYTIC-WINDOW-INTERVAL-CA` 的机器（`route-a/legacy/attempts/finite/analytic-window-interval--rigorous.py`，按路径载入，细格 $h=2^{-14}$）。
- `A-EVEN-BLOCK-CLOSED-FORM` `THM`（定理 K 与 `route-a/legacy/attempts/finite/n-uniform-window.md` §1 的分解）：$1<\lambda^{2}\le2$ 时对 $v\in L^{2}(I)$，$\langle v,QW_\lambda v\rangle=D(v)+B(v)+\Theta_{\rm arch}(0)\lVert v\rVert^{2}+\frac12\langle P,v\rangle^{2}-\frac12\langle N,v\rangle^{2}$，$D(v)=\frac12\iint_{I^{2}}(v(x)-v(y))^{2}w(\lvert x-y\rvert)$，$B(v)=\int_Iv^{2}\mathcal V$，$\mathcal V(x)=W(a-x)+W(a+x)$；且 $\epsilon_1^{(N)}\le\epsilon_1^{(2)}$（$N\ge2$，min-max）。
- `A-SECTOR-STRUCTURE` `THM`：扇区矩阵元的闭式；由 `route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py` 在球算术中求值（按路径载入，$128$ 位）。
- 引理 G 与引理 B（§2，初等，本文证明）。
- 球算术：python-flint 0.9.0（arb），$128$ 位；分割点都是二进有理数，判定只用整球比较。

### DEP

`UNVER-EPS1-INTERVAL-UB`（本文结清的缺口）；`A-STAR-ANALYTIC-WINDOW`（使用者）；`A-ANALYTIC-WINDOW-INTERVAL-CA`（$(1,1.814906]$ 一段）。

## 1. 为什么需要区间一致性

`route-a/legacy/attempts/finite/n-uniform-window.md` §7.2 的链 $E>\epsilon_1^{(2)}\ge\epsilon_1^{(N)}$（$N\ge2$）与 $N=1$ 的直接比较，都只在网格上核过（$114+200$ 点；$N=1$ 只在 $\lambda^{2}=2$ 一点）。$E$ 侧的单调性是定理，但 $\epsilon_1^{(2)}(\lambda)$ 与 $\epsilon_1^{(1)}(\lambda)$ 在整个区间上的上确界不是。直接把 $\lambda^{2}$ 作为球代入扇区引擎会因依赖效应把包络放大约两个数量级（宽 $10^{-5}$ 的球给出 $\epsilon_1^{(2)}$ 的上界 $0.00363$，真值 $0.00306$），所以本文不用参数球，而用三块各自的单调性（缺口 `UNVER-EPS1-INTERVAL-UB` 的「如何验证」所给的方案），只在分割点上做点求值。

## 2. 两条初等引理

**引理 G.** $G(u):=uw(u)=\dfrac{ue^{u/2}}{2\sinh u}$ 在 $(0,\log2]$ 上严格递增。

*证.* $(\log G)'(u)=\frac1u+\frac12-\coth u=\frac1u-\frac12-\frac2{e^{2u}-1}=2\phi(2u)-\frac12$，其中 $\phi(x)=\frac1x-\frac1{e^{x}-1}$。$\phi'(x)<0\iff x^{2}e^{x}<(e^{x}-1)^{2}\iff x<2\sinh\frac x2$，对 $x>0$ 成立，故 $\phi$ 递减。于是对 $0<u\le\log2$，$2\phi(2u)-\frac12\ge2\phi(2\log2)-\frac12=2\bigl(\frac1{2\log2}-\frac13\bigr)-\frac12=0.27603\ldots>0$。$\square$

**尺度化.** 对偶块中固定的向量 $c=(c_0,\dots,c_N)$（证书取未归一的二进浮点向量并用 Rayleigh 商；下面按 $\lVert c\rVert=1$ 写，一般情形各式按 $\lVert c\rVert^{2}$ 伸缩，除去后不变），$v=\sum c_ng_n=a^{-1/2}U(x/a)$，$U(s)=c_0/\sqrt2+\sum_{n\ge1}c_n\cos(n\pi s)$ 与 $a$ 无关，$\int_{-1}^{1}U^{2}=1$。代换 $x=as$、$y=at$：
$$D(v)=\tfrac12\iint_{[-1,1]^{2}}(U(s)-U(t))^{2}\,\frac{G(a\lvert s-t\rvert)}{\lvert s-t\rvert}\,ds\,dt,\qquad B(v)=\int_{-1}^{1}U(s)^{2}\bigl[W(a(1-s))+W(a(1+s))\bigr]ds .$$
奇块的 $v=a^{-1/2}\sin(\pi x/a)$（即 $h_1$）同样适用。

**引理 B.** 设 $0<a\le a_+\le\frac12\log2$，$\int U^{2}=1$。则 $D_a(U)\le D_{a_+}(U)$，且 $0\le B_a(U)-B_{a_+}(U)\le2G(2a_+)\log(a_+/a)$。

*证.* $\lvert s-t\rvert\le2$ 时 $a\lvert s-t\rvert\le2a_+\le\log2$，由引理 G，$D$ 的被积函数关于 $a$ 不减。$W$ 递减，故 $B$ 关于 $a$ 不增。对 $0<x<y\le\log2$，$W(x)-W(y)=\int_x^{y}w=\int_x^{y}\frac{G(u)}u\,du\le G(y)\log\frac yx$；取 $(x,y)=(a(1\mp s),a_+(1\mp s))$，$y\le2a_+$，两项各不超过 $G(2a_+)\log(a_+/a)$，对 $U^{2}$ 积分即得。$\square$

## 3. 证书的结构

记 $R_c(a)=\langle v,QW_\lambda v\rangle=D_a(U)+B_a(U)+\Theta_{\rm arch}(0)+\frac12\langle P,v\rangle^{2}$（偶 $v$ 与 $N$ 正交）。对 $\lambda^{2}\in[x,y]$，$a\in[a_-,a_+]$（$a_\pm$ 对应 $y$、$x$），由引理 B：
$$\epsilon_1^{(N)}(\lambda)\le R_c(a)\le R_c(a_+)+2G(2a_+)\log\frac{a_+}{a_-}+\Bigl(\sup_{[a_-,a_+]}\tfrac12\langle P,v\rangle^{2}-\tfrac12\langle P,v\rangle^{2}\big|_{a_+}\Bigr).$$
$R_c(a_+)$ 由扇区引擎在二进点 $y$ 处严格求值（$c$ 取该点偶块中点矩阵的最低特征向量，精确的二进浮点数）；极点项是初等函数，在 $[x,y]$ 上作球求值。同理，奇块的 $\epsilon_2^{(1)}(\lambda)=\langle h_1,QW_\lambda h_1\rangle$ 满足
$$\epsilon_2^{(1)}(\lambda)\ge\epsilon_2^{(1)}(a_-)-2G(2a_+)\log\frac{a_+}{a_-}-\Bigl(\sup_{[a_-,a_+]}\tfrac12\langle N,h_1\rangle^{2}-\tfrac12\langle N,h_1\rangle^{2}\big|_{a_-}\Bigr).$$
$E$ 侧：$\lambda^{2}\in[x,y]$ 时 $E(\lambda)\ge E(y)\ge E_{\rm low}(y)$。

**(a)**：$[x_0,2]$ 分成 $24$ 段，首段 $[x_0,\frac{233}{128}]$，其余步长 $2^{-7}$（$x_0=\lfloor1.814906\cdot2^{20}\rfloor/2^{20}\le1.814906$），每段在右端求一次 $E_{\rm low}$；段内对 $\epsilon_1^{(2)}$ 自适应二分，直到上式的上界整球小于 $E_{\rm low}$。**(b)**：$[x_0,2]$ 上对 $\epsilon_1^{(1)}$（$2\times2$ 偶块）与 $\epsilon_2^{(1)}$ 同样二分。

## 4. 结果（`route-a/legacy/attempts/finite/eps1-interval-certificate--cert.out.txt`）

- 引理 G 的常数：$\phi(2\log2)=0.388014187\ldots>\frac14$，$G(\log2)=0.653505429\ldots$。
- 校核：$\epsilon_1^{(2)}(\lambda^{2}=2)\le0.00306023850890$（`route-a/legacy/attempts/finite/n-uniform-window.md` §7.2 的引擎 2：$0.00306023851$）；$\lambda^{2}=2$ 处 $\epsilon_1^{(1)}\le0.007542913932$、$\epsilon_2^{(1)}=0.1523522896$（§7.2：$0.0075429$、$0.152352$）。
- (a)：$24$ 段、$32$ 个子区间全部通过。各段的裕量 $E_{\rm low}(\text{右端})-\sup\epsilon_1^{(2)}$ 自左向右由 $0.1358$ 降到 $\lambda^{2}\in[1.984375,1.9921875]$ 的 $0.00171$ 与最后一段 $[1.9921875,2]$ 的 $0.00105$；最小值 $6.13\times10^{-4}$ 在 $[1.9765625,1.984375]$（该段只用了一个子区间，裕量取决于二分停在何处，不是本质的）。最后一段：$E_{\rm low}(2)=0.0059396939$，$\sup\epsilon_1^{(2)}\le0.0048888900$。
- (b)：$4$ 个子区间全部通过，最小裕量 $0.0503$（$[1.95373,2]$ 上 $\sup\epsilon_1^{(1)}\le0.09080$、$\inf\epsilon_2^{(1)}\ge0.14107$）。
- 运行约 $50$ 秒（其中细格的建立约 $18$ 秒）。

## 5. 辖域与不做的事

- 结论只在 $1<\lambda^{2}\le2$ 上：$\lambda^{2}>2$ 时素数原子 $n=2$（$\ell=\log2<L$）活跃，§1 的分解与定理 I 的前提都不成立。$2.003883156$ 仍只是一元比较 $E>\epsilon_1^{(2)}$ 的闭合阈值，不是窗口（`A-L2-UNREACHABLE`）。
- 本文不涉及 (i)：A1★(i) 于 $1<\lambda^{2}\le2$ 对一切 $N\ge1$ 已由 `A-ANALYTIC-WINDOW-INTERVAL-CA` 给出。
- 本文没有用到 `UNVER-WEIGHTED-CS`：裕量足够，子区间数已很小。

