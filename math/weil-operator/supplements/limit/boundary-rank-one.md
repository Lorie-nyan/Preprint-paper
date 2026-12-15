---
rev: 20
route: A
area: limit
records: [A-SIMP-FROM-MINF, A-BOUNDARY-PROFILE-SHIFT-NUM, A-STAR-INPUT-REGULARITY-DENSE-NUM, A-LOGLAP-MELLIN-HALFLINE, A-BOUNDARY-GERM]
supersedes: []
outcome: PARTIAL
summary: 边界奇性至多秩一 $(\star\star)$ 的 Mellin 侧结构：半直线上对数 Laplace 算子是 Mellin 乘子减 $\log x$ `A-LOGLAP-MELLIN-HALFLINE`，本征方程化为 Mellin 变量中的一阶方程，边界奇性只有一条分支，$\kappa$ 是它的系数 `A-BOUNDARY-GERM`；无耦合原子时 $(\star\star)$ 的 Mellin 论证，其 $G_{\rm reg}=\ker\kappa$ 部分未经复核；$(\star\star)$ 对一切 $\lambda$ 与定理 M$_\infty$ 由原函数路线给出（`A-BOUNDARY-RANK-ONE-EXACT`、`A-MULTIPLICITY-TRANSFER-INF-PRIM`）；补登 (SIMP) 的条件式 `A-SIMP-FROM-MINF`
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：半直线对数 Laplace 的 Mellin 乘子与 -log x 项；局部边界 germ 的一阶 Mellin 方程及系数 kappa；无耦合原子区的边界分析、耦合障碍及边界廓线数值 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 边界奇性至多秩一：Mellin 侧的一阶结构，与无耦合区上的 $(\star\star)$

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 20，其中的状态标注与此不同时以此为准）
>
> - `A-SIMP-FROM-MINF` `THM-COND`；前提 `A-PARITY-RECOVERY-INF` `THM-COND`、`A-STAR-SIMPLE-INF` `OPEN`
> - `A-BOUNDARY-PROFILE-SHIFT-NUM` `NUM`
> - `A-STAR-INPUT-REGULARITY-DENSE-NUM` `NUM`
> - `A-LOGLAP-MELLIN-HALFLINE` `THM`
> - `A-BOUNDARY-GERM` `THM`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `UNVER-BOUNDARY-RANK-ONE` `CLOSED`，由 `A-BOUNDARY-RANK-ONE-EXACT` 结清
> - `UNVER-MULTIPLICITY-TRANSFER-INF` `CLOSED`，由 `A-MULTIPLICITY-TRANSFER-INF-PRIM` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §0「缺口收窄的拟定方式」与 §5 推论 C1 之后「把 `UNVER-BOUNDARY-RANK-ONE` 收窄到 $\lambda^{2}>2$」：不执行。$(\star\star)$ 对一切 $\lambda$ 由 `A-BOUNDARY-RANK-ONE-EXACT` 给出，定理 M$_\infty$ 由 `A-MULTIPLICITY-TRANSFER-INF-PRIM` 给出；`UNVER-BOUNDARY-RANK-ONE` 与 `UNVER-MULTIPLICITY-TRANSFER-INF` 都整条结清，不收窄。§6 标题中的「未结清的部分」指 Mellin 路线自身（$G_{\rm reg}=\ker\kappa$ 的推广）在有耦合原子时的障碍，不再关系 $(\star\star)$ 是否成立。
> - §0 结论一览：定理 C、推论 C1 两行的拟定状态：推论 C1 是 `A-MULTIPLICITY-TRANSFER-INF-PRIM` 的特例，不另立记录；定理 C 的余维 $\le1$ 部分是 `A-BOUNDARY-RANK-ONE-EXACT` 的特例；$G^{\pm}_{\rm reg}=\ker\kappa$ 部分依赖引理 4 与 (B1)–(B3) 的核对，未经复核，不入索引。复核报告与处置见 `route-a/legacy/attempts/limit/boundary-rank-one--review.md`。
> - §0 结论一览：引理 1、引理 2–3、定理 B 三行：引理 1 一行的 $\Lambda x_-^{s}=n(s)x^{s}$ 用 Beta 积分与 Euler 反射公式，不在 `sources/audit_thirty/README.md` §C.1，不入记录（它不进定理 B 的证明）。引理 2–3 一行漏写引理 3 关于 $G$ 的假设。定理 B 一行「$V$ 解析到 $\operatorname{Re}s<\beta$」应为「$V$ 在整个带 $\{-1<\operatorname{Re}s<1\}$ 上解析」（$\beta$ 未定义，以 §3 正文为准）。
> - §2.1 引理 1 的证明（「`CLASSIC-DigammaSeriesBinet` (a) 的积分形式」与末句「复的 $s$ 由解析延拓」）及其后的 ⚠️ 行：(a) 只写级数；积分形式由逐项积分与控制收敛得到，推导与 $x>1$ 情形的展开见 `route-a/legacy/attempts/limit/boundary-rank-one--review.md` §3.1。计算对复的 $s$ 逐字成立，不必另作解析延拓。⚠️ 行中 $m=\psi(1+s)+\frac\pi2\cot\pi s$ 与 $m-n$ 的式子用 $\psi$ 的反射公式，不入记录；这些式子不进定理 B 的证明：定理 B 用的是 $m(-1-s)=m(s)$（由定义）、$\Gamma$ 的递推 $\Gamma(-s)=\Gamma(1-s)/(-s)$、由 (a) 得到的 $\Gamma(1\pm s)$ 无零点，以及 (c)。
> - §2.2 引理 3 的假设「$\int_0^\infty\lvert G\rvert x^{-\sigma-1}dx<\infty$（$-1<\sigma<-\frac12$）」：读作对每个 $\sigma\in(-1,-\frac12)$。证明只对实 $\varphi$ 写出；两端对 $\varphi$ 是 $\mathbb C$-线性的，故对复 $\varphi$ 也成立。
> - §3 定理 B (ii) 中 $\varepsilon$ 的条件：改为：对任意 $0<\varepsilon<\min(p-1,\frac12)$。参数选取 $\sigma'\in(\varepsilon+\frac12,1)$，$c\in(-1,-\frac12)$ 且 $c\le\sigma'-1-\varepsilon$，见 `route-a/legacy/attempts/limit/boundary-rank-one--review.md` §3.3。
> - §3 第 5 步「$x\partial_x$ 对应乘以 $-s$」与分片论证：在 $\tilde f(s)=\int fx^{-s-1}dx$ 的约定下 $(xf')^{\sim}=s\tilde f$，正文的 $-s$ 有误（只影响符号，不影响所需的界）。单位分解三段的估计见 `route-a/legacy/attempts/limit/boundary-rank-one--review.md` §3.4。
> - §3 第 6 步：移线引理及其对 $s\tilde u$ 的应用：所述移线引理的两条假设（起始线上是某个加权 $L^{2}$ 函数的 Mellin 变换；各竖线上 $L^{2}$ 范数一致有界）对 $F=s\tilde u$ 没有核对，一般也不能先验成立，这是一处缺口。补法：把移线引理改写成配对形式，对 $\tilde u\cdot s\breve\varphi$ 移线，见 `route-a/legacy/attempts/limit/boundary-rank-one--review.md` §3.2；补写待增量复核，复核之前定理 B 不入索引。二进引理近区中「$x^{2\beta_D-2\varepsilon}\le1$」应为「$\le2^{2\beta_D}$」；所用 $H^{\varepsilon}$ 与 Gagliardo 半范数的等价见同一附件 §3.5。

## 0. 结论一览

| 编号 | 陈述 | 拟定状态 | 位置 |
|---|---|---|---|
| 引理 1 | 幂函数公式：对 $-1<\operatorname{Re}s<0$、$x>0$，$\Lambda x_+^{s}=(m(s)-\log x)x^{s}$，$\Lambda x_-^{s}=n(s)x^{s}$，$m(s)=\tfrac12(\psi(1+s)+\psi(-s))$，$n(s)=\frac{\pi}{2\sin\pi s}$ | `THM` | §2.1 |
| 引理 2、3 | 半直线上 $\Lambda=\mathcal M_m-\log x$：对支撑在 $[0,X]$ 的 $u\in L^{2}$，$\Lambda u\vert_{(0,\infty)}$ 的 Mellin 变换是 $m\tilde u+\tilde u'$ | `THM` | §2.2 |
| 定理 B | 局部边界结构：源项正则时 $\tilde u=\kappa W+V$，$W(s)=e^{\theta's}\bigl(\Gamma(-s)/\Gamma(1+s)\bigr)^{1/2}$，$V$ 解析到 $\operatorname{Re}s<\beta$；$\kappa$ 线性；$\kappa=0\iff u$ 在端点 $H^{1}$ 且取零，此时 $u'$ 的零延拓在端点附近属于 $H^{\varepsilon}$ | `THM` | §3 |
| 定理 C | 无耦合区（每个原子 $\ell_j\ge2a$）上 $(\star\star)$ 成立：$G^{\pm}_{\rm reg}(\theta)=\ker\kappa$，余维 $\le1$ | `THM` | §4 |
| 推论 C1 | 无耦合区上定理 M$_\infty$ 成立（真素数 $1<\lambda^{2}\le2$；$\mathcal B_a$ 中一切 $\ell_j\ge2a$ 的成员，含纯阿基米德族的一切 $\lambda$） | `THM` | §5 |
| `A-SIMP-FROM-MINF` | 假设定理 M$_\infty$ 于 $\lambda$ 且 $\epsilon_1(\lambda)<\epsilon_2(\lambda)$，则 (SIMP) 于 $\lambda$；对一切 $\lambda$ 的形式以 (NX) 为前件 | `THM-COND` | §5 |
| `A-BOUNDARY-PROFILE-SHIFT-NUM` | 读数 P，端点值的廓线平移律：$c_k^{(N)}\approx K_k\,\ell^{-1/2}\bigl(1+\tfrac{\pi^{2}}{32\ell^{2}}\bigr)$，$\ell=\log\frac{(2N+1)\pi}{L}-\theta'_k$ | `NUM` | §7.1 |
| `A-STAR-INPUT-REGULARITY-DENSE-NUM` | 读数 Q，稠密链区控制对象上 $(\star)$ 的判别性检验 | `NUM` | §7.2 |

拟定为 `THM` 的四项（引理 1–3、定理 B、定理 C、推论 C1）在写入索引之前须经独立的对抗复核；复核之前它们不入索引。`A-SIMP-FROM-MINF` 是政策 1 的待补项（`history/audit_thirty-sources/revision/P10-REPORT.md` §8.1），与本文的新证明无关；它与读数 P、Q 的两条 `NUM` 记录已入索引。

**缺口收窄的拟定方式**（复核之后执行）：`UNVER-BOUNDARY-RANK-ONE` 与 `UNVER-MULTIPLICITY-TRANSFER-INF` 按政策 3 部分结清——无耦合区由定理 C、推论 C1 承载，两条缺口的 `name` 与 `concl` 收窄到「至少一个原子 $\ell_j<2a$」的区间（真素数即 $\lambda^{2}>2$）。

## 1. 设定

记号同 `route-a/overview.md` §A.8。$a=\log\lambda$，$I=(-a,a)$，$L=2a$；$\tilde v$ 是 $v\in L^{2}(I)$ 的零延拓；Fourier 变换取酉约定 $\hat v(t)=(2\pi)^{-1/2}\int\tilde v(x)e^{-itx}dx$。

**型定义域.** 由 `A-INTERIOR-FORM-CORE` `THM` (1)，$QW_\lambda$ 的型范数与 $\int\log(e+\lvert t\rvert)\lvert\hat v\rvert^{2}dt$ 等价；由 `A-LOGLAP-IDENTIFICATION` `THM`（Chen–Weth 定理 3.1，已直读），型定义域 $Q$ 就是 $\mathbb H(I)=\{v:\iint_{\lvert x-y\rvert<1}\lvert\tilde v(x)-\tilde v(y)\rvert^{2}\lvert x-y\rvert^{-1}dxdy<\infty\}$。特别地，若 $\tilde v\in H^{\varepsilon}(\mathbb R)$（某个 $\varepsilon>0$），则 $v\in Q$。

**模型算子.** $\Lambda:=\operatorname{Op}(\log\lvert t\rvert)=\tfrac12L_\Delta$。由 Chen–Weth 定理 1.1（$d=1$：$c_1=1$，$\rho_1=-2\gamma$；见 `A-LOGLAP-IDENTIFICATION` 的 `hyp`），对 $\varphi\in C_c^\infty(\mathbb R)$
$$\Lambda\varphi(x)=\tfrac12\int_{\lvert h\rvert<1}\frac{\varphi(x)-\varphi(x+h)}{\lvert h\rvert}dh-\tfrac12\int_{\lvert h\rvert\ge1}\frac{\varphi(x+h)}{\lvert h\rvert}dh-\gamma\varphi(x),\tag{1.1}$$
故 $\Lambda$ 在对角线外的核是 $-\frac1{2\lvert x-y\rvert}$。对任意紧支撑的 $u\in L^{2}(\mathbb R)$，$\Lambda u$ 作为缓增分布由 $\langle\Lambda u,\varphi\rangle:=\int\log\lvert t\rvert\,\hat u\,\overline{\hat\varphi}\,dt$ 定义（$\hat u$ 有界光滑，积分收敛），且 $\langle\Lambda u,\varphi\rangle=\langle u,\Lambda\varphi\rangle$。

**本征方程的局部形式.** 由 `A-LEVY-DIRICHLET` `THM`，$QW_\lambda$ 的符号是 $\sigma_\lambda(t)-C_\lambda$ 加极点项，$\sigma_\lambda=\sigma_{\rm arch}+2\sum_jc_j(1-\cos t\ell_j)$，$\sigma_{\rm arch}(t)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\psi(\tfrac14)$。令 $\rho_\infty:=-\log2-\psi(\tfrac14)$，$\rho_1(t):=\sigma_{\rm arch}(t)-\log\lvert t\rvert-\rho_\infty$。由 `CLASSIC-DigammaSeriesBinet` (c)，$\lvert\rho_1(t)\rvert\le Ct^{-2}$（$\lvert t\rvert\ge1$），而 $\rho_1(t)=-\log\lvert t\rvert+O(1)$（$\lvert t\rvert\le1$）。故 $R_1:=\operatorname{Op}(\rho_1)$ 把紧支撑的 $L^{2}$ 函数送进 $H^{2}(\mathbb R)$（低频处 $\lvert\rho_1\hat u\rvert\le C\lvert\log\lvert t\rvert\rvert\,\lVert\hat u\rVert_\infty$ 平方可积）。

设 $\psi\in\ker(\mathsf M^{\pm}_\lambda-\theta)$。以 $v\in C_c^\infty(I^{\circ})\subset Q$（`A-INTERIOR-FORM-CORE` (2)）检验 $q(\psi,v)=\theta\langle\psi,v\rangle$，并用 $C_\lambda=-\psi(\tfrac14)+\log\pi+2\sum_jc_j$，得 $I^{\circ}$ 上的分布等式
$$(\Lambda-\theta')\tilde\psi=f,\qquad \theta':=\theta+\log2\pi,\qquad f:=-R_1\tilde\psi-\Pi\psi+\sum_jc_j\bigl(\tilde\psi(\cdot+\ell_j)+\tilde\psi(\cdot-\ell_j)\bigr)\big\vert_{I}.\tag{E}$$
原子项中 $\ell_j\ge2a$ 的那些在 $I$ 上恒为零。

**无耦合条件 (CF).** 每个原子都满足 $\ell_j\ge2a$。真素数 $c_n=\Lambda(n)/\sqrt n$ 时 (CF) $\iff\lambda^{2}\le2$；在可容许类 $\mathcal B_a$ 中，没有原子的成员（纯阿基米德族）对一切 $\lambda$ 满足 (CF)。(CF) 下 $f=-R_1\tilde\psi-\Pi\psi\in H^{2}(I)$。

## 2. Mellin 引理

Mellin 变换取 $\tilde u(s):=\int_0^\infty u(x)x^{-s-1}dx$。若 $x^{-\sigma-1/2}u\in L^{2}(0,\infty)$，则 $\tilde u(\sigma+i\cdot)\in L^{2}(\mathbb R)$，$\int_0^\infty\lvert u\rvert^{2}x^{-2\sigma-1}dx=\frac1{2\pi}\int\lvert\tilde u(\sigma+i\tau)\rvert^{2}d\tau$，反演 $u(x)=\frac1{2\pi i}\int_{\operatorname{Re}s=\sigma}\tilde u(s)x^{s}ds$（$v=-\log x$ 换元后就是 Fourier 的 Plancherel 定理）。

### 2.1 引理 1（幂函数公式）

对 $-1<\operatorname{Re}s<0$ 与 $x>0$：
$$\Lambda x_+^{s}(x)=\bigl(m(s)-\log x\bigr)x^{s},\qquad \Lambda x_-^{s}(x)=n(s)\,x^{s},$$
其中 $x_-^{s}:=(-x)_+^{s}$，$m(s)=\tfrac12\bigl(\psi(1+s)+\psi(-s)\bigr)$，$n(s)=\frac{\pi}{2\sin\pi s}$；$\Lambda$ 由 (1.1) 逐点定义（这两个函数在 $x>0$ 附近光滑，在 $0$ 处可积，在无穷远以 $\lvert x\rvert^{\operatorname{Re}s}$ 衰减，(1.1) 的两个积分绝对收敛）。

*证明.* 先取 $x=1$、$s$ 实，$-1<s<0$。(1.1) 的乘 2 之后的括号是
$$I(s)=\int_0^1\frac{1-(1-v)^{s}}{v}dv+\int_0^1\frac{1-(1+y)^{s}}{y}dy-\int_1^\infty\frac{(1+y)^{s}}{y}dy-2\gamma .$$
第一项是 $\psi(1+s)+\gamma$（$\psi(1+s)+\gamma=\int_0^1\frac{1-t^{s}}{1-t}dt$，`CLASSIC-DigammaSeriesBinet` (a) 的积分形式，令 $t=1-v$）。后两项记作 $J(s)$；以 $t=\frac1{1+y}$ 换元，
$$J(s)=\int_{1/2}^1\frac{1-t^{-s}}{t(1-t)}dt-\int_0^{1/2}\frac{t^{-s-1}}{1-t}dt,$$
而 $\psi(-s)+\gamma=\int_0^1\frac{1-t^{-s-1}}{1-t}dt$。两者之差为
$$\int_{1/2}^1\frac{1-t^{-s}}{t}dt+\int_{1/2}^1\frac{t^{-s-1}-t^{-s}}{1-t}dt-\int_0^{1/2}\frac{dt}{1-t}=\int_{1/2}^1\frac{dt}t-\log2=0,$$
因为 $\frac{t^{-s-1}-t^{-s}}{1-t}=t^{-s-1}$。故 $I(s)=\psi(1+s)+\psi(-s)$，$\Lambda x_+^{s}(1)=m(s)$。一般的 $x>0$：在 (1.1) 中令 $h=xk$，得 $\Lambda x_+^{s}(x)=\tfrac12x^{s}\bigl(I(s)+\int_{1\le\lvert k\rvert<1/x}\frac{dk}{\lvert k\rvert}\bigr)$（$x<1$；$x>1$ 时区间与符号同时翻转），即 $x^{s}(m(s)-\log x)$。第二式：$x>0$ 时 $x_-^{s}$ 在 $x$ 处为零，(1.1) 化为 $-\tfrac12\int_{-\infty}^{0}\frac{(-y)^{s}}{x-y}dy=-\tfrac12x^{s}\int_0^\infty\frac{w^{s}}{1+w}dw=\frac{\pi}{2\sin\pi s}x^{s}$。复的 $s$ 由解析延拓（两边在 $-1<\operatorname{Re}s<0$ 上解析）。$\square$

⚠️ $m(-1-s)=m(s)$；$m(s)=\psi(1+s)+\frac\pi2\cot\pi s$；在 $s=0$ 附近 $m(s)=\frac1{2s}-\gamma+O(s)$；$m-n=\psi(1+s)-\frac\pi2\tan\frac{\pi s}2$ 在 $s=0$ 解析。

### 2.2 引理 2、3（半直线上的 Mellin 形式）

**引理 2.** 设 $\varphi\in C_c^\infty((0,\infty))$，$-1<c_0<0$。则对 $x>0$
$$\Lambda\varphi(x)=\frac1{2\pi i}\int_{\operatorname{Re}r=c_0}\bigl(m(r)\tilde\varphi(r)+\tilde\varphi'(r)\bigr)x^{r}dr .$$
*证明.* $\tilde\varphi$ 是整函数，在竖直线上一致地速降。把 $\varphi(y)=\frac1{2\pi i}\int\tilde\varphi(r)y_+^{r}dr$ 代入 (1.1)：近端积分里 $\lvert x^{r}-(x+h)_+^{r}\rvert\le\lvert r\rvert\lvert h\rvert(x/2)^{c_0-1}$（$\lvert h\rvert<x/2$），其余 $h$ 上被 $x^{c_0}+(x+h)_+^{c_0}$ 控制且 $\lvert h\rvert^{-1}\le2/x$；远端 $\int_{\lvert h\rvert\ge1}(x+h)_+^{c_0}\lvert h\rvert^{-1}dh<\infty$；因子 $\lvert r\rvert$ 被 $\tilde\varphi$ 的速降吸收，故 Fubini 适用，$\Lambda\varphi(x)=\frac1{2\pi i}\int\tilde\varphi(r)(m(r)-\log x)x^{r}dr$。最后 $-\log x\cdot x^{r}=-\partial_rx^{r}$，沿竖直线分部积分。$\square$

**引理 3.** 设 $u\in L^{2}(\mathbb R)$，$\operatorname{supp}u\subset[0,X]$，并设分布 $\Lambda u$ 在 $(0,\infty)$ 上是函数 $G$，满足 $\int_0^\infty\lvert G\rvert x^{-\sigma-1}dx<\infty$（$-1<\sigma<-\tfrac12$）。则在带 $S:=\{-1<\operatorname{Re}s<-\tfrac12\}$ 上 $\tilde G=m\tilde u+\tilde u'$。

*证明.* $\tilde u$ 在 $\operatorname{Re}s<-\frac12$ 上解析（Cauchy–Schwarz），在每条竖直线上有界。对实的 $\varphi\in C_c^\infty((0,\infty))$，$\int_0^\infty G\varphi=\langle\Lambda u,\varphi\rangle=\langle u,\Lambda\varphi\rangle=\int_0^\infty u\,\Lambda\varphi$。记 $\breve\varphi(s):=\int_0^\infty x^{s}\varphi(x)dx=\tilde\varphi(-1-s)$。由引理 2 与 $m(-1-s)=m(s)$，$\int_0^\infty x^{s}\Lambda\varphi(x)dx=m(s)\breve\varphi(s)-\breve\varphi'(s)$（$x>0$ 处 $\Lambda\varphi$ 在 $0$ 附近有界、在无穷远为 $O(1/x)$，在 $-1<\operatorname{Re}s<0$ 上绝对收敛）。在 $\operatorname{Re}s=c\in(-1,-\tfrac12)$ 上用 Mellin–Parseval 并对 $s$ 分部积分（$\tilde u$ 有界、$\breve\varphi$ 速降，边界项为零）：
$$\frac1{2\pi i}\int_{c}\tilde G\,\breve\varphi\,ds=\frac1{2\pi i}\int_{c}\tilde u\,(m\breve\varphi-\breve\varphi')ds=\frac1{2\pi i}\int_{c}(m\tilde u+\tilde u')\breve\varphi\,ds .$$
$\{\breve\varphi(c+i\cdot)\}$ 是 $\log$ 变量下的检验函数的 Fourier 变换，稠密；$\tilde G-m\tilde u-\tilde u'$ 在线上连续且至多多项式增长，故恒为零。$\square$

## 3. 定理 B（局部边界结构）

**定理 B.** 设 $\theta'\in\mathbb R$，$0<X\le1$，$u\in L^{2}(\mathbb R)$，$\operatorname{supp}u\subset[0,X]$，$\Lambda u\vert_{(0,\infty)}$ 是函数，$g:=(\Lambda-\theta')u\vert_{(0,\infty)}$。设存在 $g_0\in\mathbb C$、$x_0\in(0,X)$、$\eta\in C_c^\infty([0,\infty))$（$\eta=1$ 于 $[0,x_0]$）、$p\in(1,2]$，使 $g_r:=g-g_0\eta$ 满足

- (B1) $\lvert g_r(x)\rvert\le Cx$ 于 $(0,x_0)$；$g_r\in H^{2}((0,x_0))$；
- (B2) $g_r\in H^{p}_{\rm loc}((0,\infty))$；
- (B3) 对 $x\ge x_1$，$g_r$ 光滑且 $\lvert(x\partial_x)^{k}g_r(x)\rvert\le C_kx^{-1}$（$k\le2$）。

令 $W(s):=e^{\theta's}\Gamma(-s)^{1/2}\Gamma(1+s)^{-1/2}$（$-1<\operatorname{Re}s<0$ 上取在实轴上为正的分支）。则：

**(i)** $\tilde u$ 解析延拓到 $\Omega:=\{-1<\operatorname{Re}s<1\}\setminus[0,1)$，且存在 $\kappa=\kappa(u)\in\mathbb C$ 使 $V:=\tilde u-\kappa W$ 在整个带 $\{-1<\operatorname{Re}s<1\}$ 上解析。$\kappa$ 由 $u$ 线性地决定：$\kappa=\frac{\tilde u(s_*)}{W(s_*)}+\int_{s_*}^{0}\frac{\tilde g}{W}ds$（$s_*\in S$ 任取，积分沿 $\Omega$ 中的路径，在 $0$ 处收敛）。

**(ii)** 若 $\kappa(u)=0$，则 $u\vert_{(0,X)}\in H^{1}$，$u(0^{+})=0$，并且对任意 $\varepsilon\in(0,\min(p-1,\frac12))$ 中满足下文条件的 $\varepsilon$（例如 $p\ge\frac65$ 时取 $\varepsilon=\frac15$），$u'$ 的零延拓属于 $H^{\varepsilon}(\mathbb R)$。

**(iii)** 反之，若 $u\vert_{(0,X)}\in H^{1}$ 且 $u(0^{+})=0$，则 $\kappa(u)=0$。

*证明.*

**第 1 步（方程）.** $G=\theta'u+g$ 在 $0$ 附近属于 $L^{2}$，在无穷远为 $O(1/x)$（$x>X$ 时 $\Lambda u(x)=-\frac12\int u(y)\lvert x-y\rvert^{-1}dy$），故引理 3 适用：在 $S$ 上
$$\tilde u'+(m-\theta')\tilde u=\tilde g .\tag{3.1}$$
$\tilde g=g_0\tilde\eta+\tilde g_r$；分部积分 $\tilde\eta(s)=\frac1s\int\eta'(x)x^{-s}dx$，故 $\tilde\eta=-\frac1s+h_\eta(s)$，$h_\eta$ 为整函数；由 (B1)(B3)，$\tilde g_r$ 在 $-1<\operatorname{Re}s<1$ 上解析。

**第 2 步（齐次解）.** $W'/W=\theta'-\frac12\bigl(\psi(-s)+\psi(1+s)\bigr)=\theta'-m$。由 $\Gamma(-s)=\Gamma(1-s)/(-s)$，$W(s)=(-s)^{-1/2}E(s)$，$E(s):=e^{\theta's}\bigl(\Gamma(1-s)/\Gamma(1+s)\bigr)^{1/2}$ 在 $\lvert\operatorname{Re}s\rvert<1$ 上解析且不为零（$\Gamma(1\pm s)$ 在此无零点无极点，带单连通，取实轴上为正的分支），$(-s)^{\pm1/2}$ 取 $\mathbb C\setminus[0,\infty)$ 上的主支。故 $W$ 在 $\Omega$ 上解析、不为零。

**第 3 步（解的公式与延拓）.** 令 $\Phi:=\tilde g/W=(-s)^{1/2}E^{-1}\bigl(g_0\tilde\eta+\tilde g_r\bigr)$，在 $\Omega$ 上解析；在 $\lvert s\rvert<1$ 上
$$\Phi(s)=(-s)^{-1/2}A_1(s)+(-s)^{1/2}A_2(s),\qquad A_1=g_0E^{-1},\quad A_2=E^{-1}(g_0h_\eta+\tilde g_r),$$
$A_1,A_2$ 在圆盘上解析。$\Omega$ 单连通（带中去掉一条从内点通到边界的线段），$\Psi(s):=\int_{s_*}^{s}\Phi$ 在 $\Omega$ 上良定义。由 (3.1)，$(\tilde u/W)'=\Phi$ 于 $S$，故 $\tilde u=W\,(A+\Psi)$，$A:=\tilde u(s_*)/W(s_*)$；右端在 $\Omega$ 上解析，给出 $\tilde u$ 的延拓，且延拓后的 $\tilde u$ 在 $\Omega$ 上满足 (3.1)。

**第 4 步（$\kappa$）.** 对 $(-s)^{\mp1/2}$ 乘幂级数逐项积分：在 $\{\lvert s\rvert<1\}\setminus[0,1)$ 上 $\Psi(s)=\Psi_0+(-s)^{1/2}B_1(s)+(-s)^{3/2}B_2(s)$，$B_1,B_2$ 在圆盘上解析，$\Psi_0:=\lim_{s\to0}\Psi(s)$。令 $\kappa:=A+\Psi_0$。则 $V=\tilde u-\kappa W=W(\Psi-\Psi_0)=E\,(B_1+(-s)B_2)$ 在圆盘上解析。在 $(0,1)$ 的上下两岸，$(-s)^{\pm1/2}$ 变号，故 $\Phi$、$\Psi-\Psi_0=\int_0^{s}\Phi$、$W$ 都变号，乘积 $V$ 两岸相等；$V$ 在 $\Omega$ 上解析且在割线上连续，故在整个带上解析。线性：$A$ 对 $u$ 线性，$\Psi_0$ 对 $g$ 线性，而 $g=(\Lambda-\theta')u$。

**第 5 步（竖直方向的估计）.** 由 `CLASSIC-DigammaSeriesBinet` (c)（$1+s$ 与 $-s$ 在 $\lvert\tau\rvert\ge2$ 时辐角不超过 $\frac{3\pi}4$），存在 $\tau_0,C_0$，使对 $\lvert\tau\rvert\ge\tau_0$、$-1<\sigma<1$，$\operatorname{Re}(m(\sigma+i\tau)-\theta')\ge\log\lvert\tau\rvert-C_0\ge1$。在水平线段 $[\sigma_1,\sigma_2]+i\tau$ 上解 (3.1)：
$$\tilde u(\sigma_2+i\tau)=\tilde u(\sigma_1+i\tau)e^{-\int_{\sigma_1}^{\sigma_2}(m-\theta')}+\int_{\sigma_1}^{\sigma_2}e^{-\int_{\sigma}^{\sigma_2}(m-\theta')}\tilde g(\sigma+i\tau)d\sigma,$$
故
$$\lvert\tilde u(\sigma_2+i\tau)\rvert\le C\lvert\tau\rvert^{-(\sigma_2-\sigma_1)}\lvert\tilde u(\sigma_1+i\tau)\rvert+C\int_{\sigma_1}^{\sigma_2}\lvert\tau\rvert^{-(\sigma_2-\sigma)}\lvert\tilde g(\sigma+i\tau)\rvert d\sigma .\tag{3.2}$$
由 (B1)–(B3) 与 Mellin–Plancherel（在 $(0,x_0)$、紧区间与 $(x_1,\infty)$ 上分片，$x\partial_x$ 对应乘以 $-s$），对 $c\le\sigma\le\sigma'<1$：$\sup_\sigma\int\lvert\tilde g_r(\sigma+i\tau)\rvert^{2}\langle\tau\rangle^{2p}d\tau<\infty$；$\tilde\eta$ 在 $\lvert\tau\rvert\ge1$ 上速降。

**第 6 步（$\kappa=0$ 时的正则性）.** 此时 $\tilde u=V$ 在带上解析，在 $\lvert\tau\rvert\le\tau_0$、$c\le\sigma\le\sigma'$ 的矩形上有界。取 $c\in(-1,-\frac12)$，$\sigma'\in(\frac12,1)$，$q\in[0,\min(p,\sigma'-c)]$。$\tilde u(c+i\cdot)\in L^{2}$（$u\in L^{2}$，$\operatorname{supp}u\subset[0,1]$）。(3.2) 与 Minkowski 不等式给
$$\sup_{c\le\sigma\le\sigma'}\int\lvert\tilde u(\sigma+i\tau)\rvert^{2}d\tau<\infty,\qquad \int\langle\tau\rangle^{2q}\lvert\tilde u(\sigma'+i\tau)\rvert^{2}d\tau<\infty .$$

*移线引理.* 设 $F$ 在 $\{c<\operatorname{Re}s<\sigma'\}$ 上解析，在闭带上连续，各竖直线上的 $L^{2}$ 范数一致有界，且 $F(c+i\cdot)$ 是 $u\in L^{2}(x^{-2c-1}dx)$ 的 Mellin 变换。则 $u\in L^{2}(x^{-2\sigma-1}dx)$，其 Mellin 变换是 $F(\sigma+i\cdot)$（$c\le\sigma\le\sigma'$）。证：对 $\varphi\in C_c^\infty((0,\infty))$，$\frac1{2\pi i}\int_{\operatorname{Re}s=\sigma}F\breve\varphi\,ds$ 与 $\sigma$ 无关——Cauchy 定理，水平段 $\int_c^{\sigma}\lvert F(t\pm iT)\breve\varphi(t\pm iT)\rvert dt\to0$ 沿一列 $T_n\to\infty$（$\breve\varphi$ 一致速降，$T\mapsto\int_c^{\sigma'}\lvert F(t+iT)\rvert^{2}dt$ 可积，故沿某列有界）；于是线 $\sigma$ 上的 Plancherel 反演与 $u$ 作为分布相等。

应用移线引理于 $\tilde u$ 与 $s\tilde u$（$x u'$ 的 Mellin 变换是 $s\tilde u$，在 $q\ge1$ 的线上平方可积；按分布配对验证）：$\int_0^{1}\lvert u'\rvert^{2}x^{1-2\sigma'}dx<\infty$，而 $1-2\sigma'<0$，故 $u'\in L^{2}(0,X)$；又 $\int\lvert u\rvert^{2}x^{-2\sigma'-1}<\infty$ 与 $u\in H^{1}$ 给 $u(0^{+})=0$。

*$H^{\varepsilon}$.* 令 $w:=u'$（$\operatorname{supp}w\subset[0,X]$），$\beta_D:=\sigma'-\frac12$。由上，$\int\lvert w\rvert^{2}x^{-2\beta_D}<\infty$；$w$ 在线 $\sigma'-1$ 上的 Mellin 变换是 $\sigma'+i\tau$ 处的 $s\tilde u(s)$，故 $\langle\tau\rangle^{\varepsilon}\tilde w\in L^{2}$ 只要 $1+\varepsilon\le\min(p,\sigma'-c)$。若再有 $\varepsilon<\beta_D$，下面的二进引理给 $w$ 的零延拓 $\in H^{\varepsilon}(\mathbb R)$。可取 $c=-0.6$，$\sigma'=0.8$，$\varepsilon=0.2$（要 $p\ge1.2$）。

*二进引理.* 设 $0<\varepsilon<\min(\beta_D,\frac12)$，$w\in L^{2}(x^{-2\beta_D}dx)$，$\operatorname{supp}w\subset[0,1]$，$\langle\tau\rangle^{\varepsilon}\tilde w(\beta_D-\frac12+i\tau)\in L^{2}$。则 $w$ 的零延拓属于 $H^{\varepsilon}(\mathbb R)$。证：令 $W_D(v):=w(e^{-v})e^{(\beta_D-1/2)v}$，则 $\tilde w(\beta_D-\frac12+i\tau)$ 是 $W_D$ 的 Fourier 变换（差常数与反射），故 $W_D\in H^{\varepsilon}(\mathbb R)$。用 Gagliardo 半范数 $\iint\lvert w(x)-w(y)\rvert^{2}\lvert x-y\rvert^{-1-2\varepsilon}$。近区 $y\in[x/2,2x]$：$\lvert x-y\rvert\ge\frac x2\lvert v-v'\rvert$，$w(x)=x^{\beta_D-1/2}W_D(v)$，$\lvert x^{\beta_D-1/2}-y^{\beta_D-1/2}\rvert\le Cx^{\beta_D-1/2}\lvert v-v'\rvert$，$dxdy\le2x^{2}dvdv'$，被积式被 $Cx^{2\beta_D-2\varepsilon}\bigl(\lvert W_D(v)-W_D(v')\rvert^{2}\lvert v-v'\rvert^{-1-2\varepsilon}+\lvert v-v'\rvert^{1-2\varepsilon}\lvert W_D(v')\rvert^{2}\bigr)$ 控制，$x^{2\beta_D-2\varepsilon}\le1$；远区与负半轴：$\lvert w(x)-w(y)\rvert^{2}\le2\lvert w(x)\rvert^{2}+2\lvert w(y)\rvert^{2}$，$\int_{\lvert x-y\rvert\ge x/2}\lvert x-y\rvert^{-1-2\varepsilon}dy\le Cx^{-2\varepsilon}$，而 $\int\lvert w\rvert^{2}x^{-2\varepsilon}\le\int\lvert w\rvert^{2}x^{-2\beta_D}$。$\square$

**第 7 步（(iii)）.** $u\in H^{1}(0,X)$、$u(0^{+})=0$ 给 $\lvert u(x)\rvert\le x^{1/2}\lVert u'\rVert_{L^{2}}$，故 $\int\lvert u\rvert x^{-\sigma-1}<\infty$ 对 $\sigma<\frac12$，$\tilde u$ 在 $\operatorname{Re}s<\frac12$ 上解析；而 $W$ 在 $0$ 处有分支 $(-s)^{-1/2}$，$V$ 解析，故 $\kappa=0$。$\square$

## 4. 定理 C（无耦合区上的 $(\star\star)$）

**引理 4（内部正则性）.** 设 (CF)，$\psi\in\ker(\mathsf M^{\pm}_\lambda-\theta)$。则 $\psi\in H^{2}_{\rm loc}(I^{\circ})$。

*证明.* 对 $\chi\in C_c^\infty(I^{\circ})$，在 $\mathbb R$ 上 $(\Lambda-\theta')(\chi\tilde\psi)=\chi f+[\Lambda,\chi]\tilde\psi$，$[\Lambda,\chi]$ 的核是 $\frac12\operatorname{sgn}(x-y)Q(x,y)$，$Q(x,y)=\frac{\chi(x)-\chi(y)}{x-y}$ 光滑有界；求一次导数只产生 $\chi'(x)\tilde\psi(x)$ 与光滑核项，故 $[\Lambda,\chi]$ 把 $L^{2}$ 送进 $H^{1}$，把在 $\operatorname{supp}\chi'$ 附近属于 $H^{1}$ 的函数送进 $H^{2}$。高频处 $\lvert\log\lvert t\rvert-\theta'\rvert\ge1$（$\lvert t\rvert\ge e^{\theta'+1}$），故 $(\Lambda-\theta')w\in H^{k}$、$w\in L^{2}$ 推出 $w\in H^{k}$。取嵌套的截断，$k=1,2$ 各一次。$f\in H^{2}(I)$（(CF)）。$\square$

**定理 C.** 设 (CF)。对每个 $\theta\in\mathbb R$ 与宇称 $\pm$，
$$G^{\pm}_{\rm reg}(\theta)=\{\psi\in\ker(\mathsf M^{\pm}_\lambda-\theta):\tilde\psi\in H^{1}(\mathbb R),\ D\psi\in Q\}=\ker\kappa,$$
$\kappa$ 是定理 B 在端点 $a$ 处给出的线性泛函；故 $G^{\pm}_{\rm reg}(\theta)$ 在本征空间中的余维 $\le1$，即 $(\star\star)$（`UNVER-BOUNDARY-RANK-ONE` 的陈述）在 (CF) 下成立。

*证明.* 取 $0<X\le\min(1,a)$，$\chi\in C^\infty(\mathbb R)$，$\chi=1$ 于 $[a-X/2,\infty)$，$\chi=0$ 于 $(-\infty,a-X]$。在端点坐标下令 $u(x):=(\chi\tilde\psi)(a-x)$；$\Lambda$ 与反射、平移可交换。核对定理 B 的条件：

- $0<x<X$：$g(x)=\bigl(\chi f+[\Lambda,\chi]\tilde\psi\bigr)(a-x)$。在 $x<X/4$ 上 $\chi(a-x)=1$，$[\Lambda,\chi]\tilde\psi(y)=\frac12\int_{z\le a-X/2}(1-\chi(z))\tilde\psi(z)\lvert y-z\rvert^{-1}dz$ 对 $y>a-X/4$ 光滑；$f\in H^{2}(I)$。故 $g\in H^{2}((0,X/4))$，$g_0:=g(0)$，$\lvert g-g_0\rvert\le Cx$：(B1)。
- $X/8\le x\le X$：内部区域，$\psi\in H^{2}$（引理 4），$[\Lambda,\chi]\tilde\psi\in H^{2}$；$x$ 越过 $X$ 处 $u$ 光滑地变为零（$u\in H^{2}$ 在 $X$ 附近），$\Lambda u$ 在那里属于 $H^{2-\delta}$。故 (B2) 对 $p=\frac32$ 成立。
- $x>X$：$g(x)=-\frac12\int u(y)\lvert x-y\rvert^{-1}dy$，光滑，$\lvert(x\partial_x)^{k}g\rvert\le C_kx^{-1}$：(B3)。

由定理 B (ii)：$\kappa(\psi)=0$ 时 $\psi$ 在 $a$ 附近属于 $H^{1}$、$\psi(a^{-})=0$，且 $\psi'$ 的零延拓在 $a$ 附近属于 $H^{1/5}$。宇称（$\psi(-x)=\pm\psi(x)$）把同样的结论搬到 $-a$。内部 $\psi\in H^{2}$。故 $\tilde\psi\in H^{1}(\mathbb R)$，$\tilde\psi'\in H^{1/5}(\mathbb R)$，于是 $D\psi=\frac{L}{2\pi i}\psi'\in Q$（§1）：$\ker\kappa\subset G^{\pm}_{\rm reg}(\theta)$。反包含由定理 B (iii)。$\square$

**数值旁证（不入证明）**：§7.1 的模型算子上 $\kappa\ne0$（各本征函数的 $K_k\to1$），故在那里余维恰为一。

## 5. 推论

**推论 C1（无耦合区上的定理 M$_\infty$）.** 设 (CF)。则对一切 $\theta$，$m^{-}_\infty(\theta)\ge m^{+}_\infty(\theta)-1$ 且 $m^{+}_\infty(\theta)\ge m^{-}_\infty(\theta)-1$。

*证明.* `A-MULTIPLICITY-TRANSFER-INF-COND` 的命题 M$_\infty$.1 的论证（内部对易 `A-INTERIOR-COMMUTATION` `THM`、型核心 `A-INTERIOR-FORM-CORE` `THM`）只用到 $(\star\star)$；在 (CF) 下 $(\star\star)$ 由定理 C 给出。（该记录的末句合成另用 `A-PARITY-RECOVERY-INF`，本推论不用。）$\square$

真素数：(CF) $\iff1<\lambda^{2}\le2$。在这一区间上 A1★$_\infty$ 早已由 `A-WINDOW-CERTIFIED` `THM-CA` 给出，推论 C1 的新内容是一切特征值（不只谱底）上的重数转移，以及边界奇性的结构；对交付链，它把 `UNVER-BOUNDARY-RANK-ONE` 收窄到 $\lambda^{2}>2$。控制对象：纯阿基米德族对一切 $\lambda$ 满足 (CF)，故定理 M$_\infty$ 在该族上成立——与「定理 M$_\infty$ 算术盲」相容（`Q-CONTROL`，§8）。

**`A-SIMP-FROM-MINF`（政策 1 的待补项）.** 假设定理 M$_\infty$ 在 $\lambda$ 处成立（`UNVER-MULTIPLICITY-TRANSFER-INF`），且 $\epsilon_1(\lambda)<\epsilon_2(\lambda)$。则 $\dim\ker(\mathsf M^{+}_\lambda-\epsilon_1)=1$。证：取 $\theta=\epsilon_1$；$\theta<\epsilon_2$ 给 $m^{-}_\infty(\theta)=0$，定理 M$_\infty$ 给 $m^{+}_\infty(\theta)\le1$，而 $\epsilon_1$ 是特征值（`CCM25-T3.6`）。若定理 M$_\infty$ 对一切 $\lambda>1$ 成立且 (NX)（`A-STAR-SIMPLE-INF`）成立，则经 `A-PARITY-RECOVERY-INF` 处处 $\epsilon_1<\epsilon_2$，故 (SIMP)（`A-SIMP-INF`）对一切 $\lambda>1$ 成立。$\square$（索引中原无这一行推论的蕴含式记录，它只出现在 `UNVER-MULTIPLICITY-TRANSFER-INF` 的 `concl` 里。）

## 6. 有耦合原子时的障碍（未结清的部分）

至少一个原子 $\ell_j<2a$ 时（真素数 $\lambda^{2}>2$），定理 B 本身仍然成立，但它的条件 (B1)(B2) 不再能先验地核对：

1. **源项含本征函数的平移.** (E) 的 $f$ 含 $c_j\tilde\psi(\cdot-\ell_j)$；在端点 $a$ 附近它是 $\psi$ 在内点 $a-\ell_j$ 左侧的值。(B1) 要求它在 $a$ 附近 Lipschitz，即要求 $\psi$ 在 $a-\ell_j$ 附近足够正则。
2. **内点的正则性绕回端点.** 在 $p=a-\ell_j$ 附近，(E) 的源项含 $c_j\tilde\psi(\cdot+\ell_j)$，即 $\psi$ 在端点 $a$ 处的单侧芽：端点的奇性被复制到 $p$。对数阶的拟逆只赢一个对数，平移不赢任何东西，所以端点正则性与内点正则性互为前提；无耦合区上这个循环不存在，因为 $R_1$ 白赢两阶导数。
3. **复制链.** 奇性从 $\pm a$ 出发、沿 $\pm\ell_j$ 平移、留在 $I$ 内所能到达的点集记为 $S_\lambda$。只有一个原子耦合时（真素数 $2<\lambda^{2}\le3$）$S_\lambda=\{\pm a,\pm(a-\log2)\}$ 有限；$\lambda^{2}\ge6$ 时（$\log2+\log3\le2a$）贪心路径给出 $\{a+m\log2-n\log3\}\cap I\subset S_\lambda$，而 $\log2/\log3$ 无理，$S_\lambda$ 在 $I$ 中稠密。启发式读法（未证）：$\kappa\ne0$ 的本征函数在 $S_\lambda$ 的每一点都有对数型奇性，强度随链长按对数次幂衰减；$\kappa=0$ 时这些复制都消失。

**可行的路线（计划，不是结论）.** (a) $S_\lambda$ 有限时：在每个链点上做双侧 Mellin 分析——双侧芽的符号矩阵是 $\begin{pmatrix}m&n\\n&m\end{pmatrix}$，偶组合 $m+n=\psi(1+s)+\frac\pi2\cot\frac{\pi s}2$ 在 $0$ 处留数为 $1$（对应芽的值），奇组合 $m-n$ 在 $0$ 处解析——原子给出常系数耦合，整个系统是 $s=0$ 处的正则奇点一阶方程组；指数类 $\{-\frac12\}$（端点）与 $\{-1,0\}$（内点）模 $\mathbb Z$ 不同，分支型的局部解恰由端点的两个系数张成。(b) $S_\lambda$ 稠密时：在链路径上做 Neumann 求和，每经过一个内点在 Mellin 变量中多乘一个 $s$；链点在 $p$ 附近的聚集速度可由对数线性型下界控制（`CLASSIC-BakerLinearForms`）。两条都只停在设计上。

## 7. 数值

全部在语料外的独立实现上做（不调用语料已有的引擎）：模型算子 $\Lambda$ 在 $E_N$ 上的矩阵元由 Lévy 表示推出（$\Lambda=\mathcal A_{\nu}-\gamma-\log L$，$\nu=\frac{d\tau}{2\lvert\tau\rvert}\mathbf 1_{\lvert\tau\rvert<L}$）：$\Lambda_{nm}=(-1)^{n-m}\frac{\mathrm{Si}(2\pi n)-\mathrm{Si}(2\pi m)}{2\pi(n-m)}$，$\Lambda_{nn}=\mathrm{Cin}(2\pi n)-\gamma-\log L$，$\Lambda_{00}=1-\gamma-\log L$；真算子用 `A-SECTOR-STRUCTURE` 定理 1 的闭式加极点项。两者都与语料核对过：模型偶扇区 $\mu_1^{+},\mu_2^{+},\mu_3^{+}$ 落在 `A-LOGLAP-ENCLOSURE` 的包络附近（$N=6400$：$-0.3440011,1.3637054,1.9544520$），奇扇区 $0.8665$；真算子 $\lambda^{2}=2$ 的 $\epsilon_1=1.32931\times10^{-3}$，$\lambda^{2}=2.5$ 的 $\epsilon_1=1.0258\times10^{-5}$。引理 1 在 30 位精度下与 (1.1) 的直接求积一致（相对误差 $\le10^{-8}$，误差来自无穷远的慢衰减尾部），并与分数 Laplace 公式 $(-\Delta)^{\sigma}x_+^{s}=\frac{\Gamma(1+s)\Gamma(2\sigma-s)\sin\pi(\sigma-s)}{\pi}x^{s-2\sigma}$ 对 $\sigma$ 求导的结果一致。

### 7.1 读数 P：端点值的廓线平移律

定理 B 说边界奇部恰是 $\kappa W$。把 $W$ 代入 Galerkin 端点值 $c^{(N)}=L^{1/2}\xi_N(a)$ 的 Dirichlet 核平均（$\frac2\pi\Gamma(s)\sin\frac{\pi s}2=\exp(-\gamma s+\frac{\pi^{2}}{24}s^{2}+\cdots)$），得预言
$$c_k^{(N)}\approx K_k\,\ell^{-1/2}\Bigl(1+\frac{\pi^{2}}{32\ell^{2}}\Bigr),\qquad \ell=\log\frac{(2N+1)\pi}{L}-\theta'_k,$$
其中模型算子 $\theta'_k=\mu_k$，真算子 $\theta'_k=\theta_k+\log2\pi$。这一步把 Galerkin 端点值当作端点处的 Fourier 部分和，是启发式；数值检验平移量 $\theta'_k$ 是否随特征值移动。

$N=100\cdots6400$（模型）与 $N=100\cdots3200$（真算子），四参数拟合 $c=K\ell(s)^{-1/2}(1+\frac{\pi^{2}}{32\ell^{2}})+d_1/N+d_2/N^{2}$，$\ell(s)=\log\frac{(2N+1)\pi}{L}-s$，自由平移 $s$：

| 算子 | 能级 | 预言 $\theta'$ | 拟合 $s$ | 差 | $K$ |
|---|---|---|---|---|---|
| 模型，$L=2$ | 1 | $-0.3440$ | $-0.3929$ | $-0.049$ | $1.0009$ |
| 模型 | 2 | $1.3637$ | $1.3233$ | $-0.040$ | $1.0004$ |
| 模型 | 3 | $1.9545$ | $1.9225$ | $-0.032$ | $0.9999$ |
| 模型 | 4 | $2.3228$ | $2.2990$ | $-0.024$ | $0.9993$ |
| 真，$\lambda^{2}=2$ | 1 | $1.8392$ | $1.7727$ | $-0.067$ | $0.1071$ |
| 真，$\lambda^{2}=2$ | 2 | $2.4985$ | $2.4599$ | $-0.039$ | $0.8898$ |
| 真，$\lambda^{2}=2$ | 3 | $3.0295$ | $3.0016$ | $-0.028$ | $0.9814$ |
| 真，$\lambda^{2}=2.5$ | 1 | $1.8379$ | $1.7917$ | $-0.046$ | $0.0163$ |
| 真，$\lambda^{2}=2.5$ | 2 | $1.9143$ | $1.9053$ | $-0.009$ | $0.9959$ |
| 真，$\lambda^{2}=2.5$ | 3 | $2.7295$ | $2.7714$ | $+0.042$ | $0.4100$ |
| 真，$\lambda^{2}=3$ | 1 | $1.8379$ | $1.7066$ | $-0.131$ | $0.0012$ |
| 真，$\lambda^{2}=3$ | 2 | $1.8393$ | $1.7854$ | $-0.054$ | $0.1600$ |
| 真，$\lambda^{2}=3$ | 3 | $2.5250$ | $2.5360$ | $+0.011$ | $1.2266$ |
| 真，$\lambda^{2}=7$ | 6 | $1.8409$ | $1.8461$ | $+0.005$ | $0.4139$ |
| 真，$\lambda^{2}=7$ | 5 | $1.8379$ | $1.3057$ | $-0.532$ | $0.0108$ |

读法：预言平移在模型上跨 $2.7$、在真算子上跨 $1.2$，拟合值随之移动，差一般 $\lesssim0.07$；$K$ 很小（端点系数小、代数修正占主导）的行偏差大，$\lambda^{2}=7$ 第五能级不可靠（残差 $5\times10^{-4}$）。平移取 $0$ 时 $c\,\ell^{1/2}$ 在每个 $N$ 倍增上漂移 $10^{-2}$ 量级，而取预言值时漂移按 $N^{-1}$ 收敛。$\lambda^{2}=2.5,3,7$ 有耦合原子：边界廓线的形状与平移不受原子影响，与定理 B 的结构（原子只改 $\kappa$ 与 $V$）相合。

**附带读数**：模型算子上 $K_k\to1$（$k=1..4$，偏差 $\le10^{-3}$），即 $\lim_{\delta\downarrow0}\lvert\varphi_k(a-\delta)\rvert\sqrt{\log(1/\delta)}=(2a)^{-1/2}$ 对每个归一化偶本征函数相同——`BLOCKED-A-KAPPA-SIGN-FORMULA` 定理 4 的结论「$\kappa$ 在模型阶谱盲」，常数 $C=1$。这是数值，不是定理；它不改动该条判否（判否针对把两扇区 $\kappa$ 之差当作 A1(ii) 交付物的路线）。

### 7.2 读数 Q：稠密链区上的 $(\star)$（`Q-CONTROL`）

子族（`RULE-CONTROL-PARAMETRISATION`）：$\mathcal B_a$ 中 $\lambda^{2}=7$、原子位置固定在 $\log2,\log3$、权重 $c_1,c_2$ 都放开的二参数族。这里 $\log2+\log3<2a$，由 §6 关于复制链的论证，端点出发的平移链点集在 $I$ 中稠密——正是定理 C 不覆盖、障碍所在的区。偶扇区二重点用 $(s,g)$ 二维求根（$s=\langle P,\varphi_k\rangle$，$\varphi_k$ 为去极点偶块的第 $k$ 个本征向量；$g$ 为 $\mathsf M^{+}$ 压缩到 $\varphi_k^{\perp}$ 后最近的特征值减 $\mu_k$），参数取 $N_{\rm ref}=400$ 的根并固定；在 $N=140\cdots2000$ 上取近简并二维偶子空间中端点值为零的组合 $\xi$ 与正交伙伴 $\xi^{\perp}$：

| 根 $(c_1,c_2)$ | 能级 | $\theta$ | $\lVert D\xi\rVert$，$N=140\to2000$ | $\lVert D\xi^{\perp}\rVert$ | 伙伴端点值 |
|---|---|---|---|---|---|
| $(1.086320,0.578144)$ | 2、3 | $-0.58588$ | $1.099071\to1.099082$ | $4.0736\to4.1367$ | $0.218\to0.182$ |
| $(1.079317,2.775033)$ | 2、3 | $-2.27127$ | $1.305124\to1.305138$ | $3.8299\to4.3539$ | $0.362\to0.293$ |
| $(0.586895,0.606125)$ | 2、3 | $-0.09667$ | $2.921873\to2.921887$ | $4.2755\to4.2851$ | $0.104\to0.088$ |
| $(0.403883,0.970978)$ | 3、4 | $0.02518$ | $0.750417\to0.750420$ | $3.3383\to3.3926$ | $0.190\to0.158$ |

端点值为零的组合在第六位以内不动，伙伴随端点值增长（增长量与伙伴端点值同号同序）。⟹ $(\star)$（从而 $(\star\star)$ 的有限 $N$ 影子）在有耦合原子、链点稠密的控制对象上有判别力地成立；与 `A-STAR-INPUT-REGULARITY-NUM` `NUM` 的单原子点合起来，$\mathcal B_a$ 上没有 $(\star\star)$ 的数值反例。⚠️ 只是 `NUM`：四个点、一个二参数子族、$N\le2000$、float64；这些二重点不在谱底（$\epsilon_1$ 更低），$(\star\star)$ 本来就对每个特征值陈述。

