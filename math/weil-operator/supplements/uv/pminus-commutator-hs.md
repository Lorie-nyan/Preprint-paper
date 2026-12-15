---
rev: 17
route: A
area: uv
records: [A-PMINUS-COMMUTATOR-HS, UNVER-PMINUS-COMMUTATOR-COMPACT, A-COMPRESSION-CALKIN-HOMOMORPHISM, A-COMPRESSION-CALKIN-FAITHFUL, UNVER-LIPSCHITZ-COMPARISON]
supersedes: []
outcome: ADVANCE
summary: $[a,P_-]$ 是 Hilbert–Schmidt 算子（`A-PMINUS-COMMUTATOR-HS`）：两端极限圆（`CM22-L1.1`）使 $\tau w=zw$ 的解都平方可积，常数变易把 $W'^{sa}_+$ 的预解式写成秩不超过 $2$ 的算子加 $L^{2}$ 核的积分算子，故预解式是 Hilbert–Schmidt 算子；结清 `UNVER-PMINUS-COMMUTATOR-COMPACT`，`A-COMPRESSION-CALKIN-HOMOMORPHISM` 由此成立。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：极限圆 Sturm–Liouville 自伴算子的预解 Hilbert–Schmidt 性；[a,P_-] 的 Hilbert–Schmidt 估计、谱求和与明确常数依赖；结清 Calkin 乘性条件所需的独立紧性输入 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# $[a,P_-]$ 是 Hilbert–Schmidt 算子：$W'^{sa}_+$ 的预解式是 Hilbert–Schmidt 算子（两端极限圆）

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 17，其中的状态标注与此不同时以此为准）
>
> - `A-PMINUS-COMMUTATOR-HS` `THM`
> - `UNVER-PMINUS-COMMUTATOR-COMPACT` `CLOSED`，由 `A-PMINUS-COMMUTATOR-HS` 结清
> - `A-COMPRESSION-CALKIN-HOMOMORPHISM` `THM`
> - `A-COMPRESSION-CALKIN-FAITHFUL` `THM`
> - `UNVER-LIPSCHITZ-COMPARISON` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §6 末项「秩 $2$ 算子」：应为秩不超过 2 的算子（引理 2：$R-\mathsf K$ 的值域含于 $\mathrm{span}\{w_1,w_2\}$）；秩恰为 2 既未证也不需要。

**用途**。补全 `route-a/legacy/attempts/uv/compression-calkin-faithful.md` §5.2 要点 B 的第四步（B4），由此证明 $[a,P_-]$ 是 Hilbert–Schmidt 算子，结清 `UNVER-PMINUS-COMMUTATOR-COMPACT`；`A-COMPRESSION-CALKIN-HOMOMORPHISM` 随之成为无条件的定理。设定与记号同该文件 §0：$\lambda>0$，$p(x)=x^{2}-\lambda^{2}$，$q(x)=K^{2}x^{2}$，$K=2\pi\lambda$，$\mathcal H_+=L^{2}((\lambda,\infty),dx)$，$\tau w:=(pw')'+qw$，$W=W'^{sa}_+$，$P_-=E_{(-\infty,0)}(W)$，$\mathcal A$ 为实值、$a'$ 在 $(\lambda,\infty)$ 内紧支的 $C^{\infty}$ 函数。

引理 1、引理 2 与 §3 不用边界条件 (17)(18) 的具体形式，也不用谱的单重性：只用 $W$ 是 $\tau$ 的一个自伴实现（$\mathrm{Dom}(W)\subseteq D_{\max}$，$W$ 按 $\tau$ 作用）与两端都是极限圆型，所以 CLAIM (i) 对 $\tau$ 的任一自伴实现都成立。§4（CLAIM (ii)）另用 `A-MULT-BOUNDED` 引理 1（$a\,\mathrm{Dom}(W)\subseteq\mathrm{Dom}(W)$），它依赖两个边界条件分离、$a$ 在两端邻域上为常数，所以 (ii) 只对 $W=W'^{sa}_+$ 断言；对耦合两端的自伴实现，$a(\lambda)\ne a(\infty)$ 时 $a\,\mathrm{Dom}(W)\not\subseteq\mathrm{Dom}(W)$，本文件不证 (ii)。

## CLAIM

> **`A-PMINUS-COMMUTATOR-HS` `THM`.**
> (i) 对每个非实的 $z$，$(W-z)^{-1}$ 是 Hilbert–Schmidt 算子。于是 $W$ 的谱离散（本征值的重数有限、无有限聚点），$\sum_{\mu\in\mathrm{Sp}\,W}(1+\mu^{2})^{-1}=\lVert(W-i)^{-1}\rVert_{\mathcal L^{2}}^{2}<\infty$（按重数计）。
> (ii) 对一切 $a\in\mathcal A$，$[a,P_-]$ 是 Hilbert–Schmidt 算子（特别地是紧算子），且
> $$\lVert[a,P_-]\rVert_{\mathcal L^{2}}^{2}\ \le\ 2\,N_+(\mu_*)\,\lVert a\rVert_\infty^{2}+2C_a^{2}\sum_{\mu\in\mathrm{Sp}\,W,\ \mu\ge\mu_*}\mu^{-2}\ <\ \infty,$$
> 其中 $N_+(t)=\#\{\mu\in\mathrm{Sp}\,W:0\le\mu\le t\}$（按重数计），$\mu_*$、$C_a$ 是 `route-a/legacy/attempts/uv/compression-calkin-faithful.md` §5.2 B3 的常数。

## HYP

- `CM22-WPRIME-PLUS` `THM`：$W$ 是 $\tau$ 在 $(\lambda,\infty)$ 上带边界条件 (17)(18) 的自伴实现，$\mathrm{Dom}(W)\subseteq D_{\max}$，$W$ 按 $\tau$ 作用。
- `CM22-L1.1` `THM`：四个奇点都是极限圆型；$\lambda$ 是 LCNO 端、$+\infty$ 是 LCO 端（定理 1.6(iv) 的证明）。本文件只用：对某个 $z_0\in\mathbb C$，方程 $\tau w=z_0w$ 的每个解在 $\lambda$ 的右邻域与 $+\infty$ 的邻域上都平方可积；由引理 1 这对每个 $z$ 都成立。
- `A-MULT-BOUNDED` `THM` 引理 1（要点 B2 所用）：$a\,\mathrm{Dom}(W)\subseteq\mathrm{Dom}(W)$，$[W,a]\xi=(pa')'\xi+2pa'\xi'$。
- `route-a/legacy/attempts/uv/compression-calkin-faithful.md` §5.2 的 B1–B3（在那里写全，`A-COMPRESSION-CALKIN-FAITHFUL` 所在文件）。
- 背景：$p>0$ 的紧子区间上线性常微分方程的解的存在唯一与常数变易公式；Cauchy–Schwarz 不等式；核属于 $L^{2}$ 的积分算子是 Hilbert–Schmidt 算子，有限秩算子是 Hilbert–Schmidt 算子；紧自伴（正规）算子的谱定理与 Hilbert–Schmidt 范数在正交基上的计算。

## DEP

`A-PMINUS-COMMUTATOR-HS`：`CM22-WPRIME-PLUS`、`CM22-L1.1`、`A-COMPRESSION-CALKIN-FAITHFUL`、`A-MULT-BOUNDED`；结清 `UNVER-PMINUS-COMMUTATOR-COMPACT`；使用者 `A-COMPRESSION-CALKIN-HOMOMORPHISM`。

## 1. 平方可积性与 $z$ 无关（引理 1）

**引理 1.** 设 $b$ 是 $(\lambda,\infty)$ 的一个端点，$J$ 是 $b$ 的一个单侧邻域（$J=(\lambda,c)$ 或 $(c,\infty)$）。若对某个 $z_0$，$\tau w=z_0w$ 的每个解都属于 $L^{2}(J)$，则对每个 $z\in\mathbb C$，$\tau w=zw$ 的每个解都属于 $L^{2}(J)$。

*证.* 取 $\tau u=z_0u$ 的两个解 $u_1,u_2$，Wronski 式 $\mathcal W_0:=p(u_1u_2'-u_1'u_2)$（常数）不为零。设 $\tau w=zw$。把 $(z-z_0)w$ 看作 $z_0$-方程的非齐次项，由常数变易，对固定的 $x_1\in J$ 与 $x\in J$，
$$w(x)=c_1u_1(x)+c_2u_2(x)+\frac{z-z_0}{\mathcal W_0}\int_{x_1}^{x}\bigl(u_1(t)u_2(x)-u_1(x)u_2(t)\bigr)w(t)\,dt .$$
取 $J'\subseteq J$ 为以 $b$ 为端点、以 $x_1$ 为另一端点的子区间，$M:=\max_j\lVert u_j\rVert_{L^{2}(J')}$。对 $J'$ 中介于 $x_1$ 与 $x$ 之间的 $s$，由 Cauchy–Schwarz，积分项的绝对值 $\le\frac{\lvert z-z_0\rvert}{\lvert\mathcal W_0\rvert}\bigl(\lvert u_1(s)\rvert+\lvert u_2(s)\rvert\bigr)M\lVert w\rVert_{L^{2}(I_x)}$，$I_x$ 为 $x_1$ 与 $x$ 之间的区间。在 $I_x$ 上取 $L^{2}$ 范数：
$$\lVert w\rVert_{L^{2}(I_x)}\le(\lvert c_1\rvert+\lvert c_2\rvert)M+\frac{2\lvert z-z_0\rvert M^{2}}{\lvert\mathcal W_0\rvert}\lVert w\rVert_{L^{2}(I_x)} .$$
$u_j\in L^{2}(J)$，所以把 $x_1$ 取得离 $b$ 足够近时 $M$ 任意小，可使 $\frac{2\lvert z-z_0\rvert M^{2}}{\lvert\mathcal W_0\rvert}\le\frac12$（$c_1,c_2$ 随 $x_1$ 而定，但对每个 $x_1$ 是有限数）。$w$ 在紧区间 $\bar I_x$ 上连续，$\lVert w\rVert_{L^{2}(I_x)}<\infty$，移项得 $\lVert w\rVert_{L^{2}(I_x)}\le2(\lvert c_1\rvert+\lvert c_2\rvert)M$，与 $x$ 无关；令 $x\to b$，$w\in L^{2}(J')$。$J\setminus J'$ 是 $p>0$ 的有界区间，$w$ 在其闭包上连续，故 $w\in L^{2}(J)$。$\square$

**推论.** 由 `CM22-L1.1` 与引理 1：对每个 $z\in\mathbb C$，$\tau w=zw$ 的每个解都属于 $L^{2}((\lambda,\infty))$（在 $\lambda$ 与 $+\infty$ 的邻域上由引理 1，在中间的紧区间上由连续性）。

## 2. 预解式是 Hilbert–Schmidt 算子（引理 2）

**引理 2.** 对非实的 $z$，$R:=(W-z)^{-1}$ 是 Hilbert–Schmidt 算子。

*证.* $W$ 自伴，$R$ 是有界算子，$\lVert R\rVert\le\lvert\mathrm{Im}\,z\rvert^{-1}$。取 $\tau w=zw$ 的两个解 $w_1,w_2$，Wronski 式 $\mathcal W:=p(w_1w_2'-w_1'w_2)\ne0$（常数，同引理 1）；由推论，$w_1,w_2\in\mathcal H_+$。固定 $x_0\in(\lambda,\infty)$，令
$$k(x,t):=\frac{w_1(t)w_2(x)-w_1(x)w_2(t)}{\mathcal W},\qquad K(x,t):=k(x,t)\bigl(\mathbf 1_{x_0<t<x}-\mathbf 1_{x<t<x_0}\bigr).$$
$\lvert K(x,t)\rvert\le\lvert\mathcal W\rvert^{-1}\bigl(\lvert w_1(t)w_2(x)\rvert+\lvert w_1(x)w_2(t)\rvert\bigr)$，故 $\iint\lvert K\rvert^{2}\le4\lvert\mathcal W\rvert^{-2}\lVert w_1\rVert^{2}\lVert w_2\rVert^{2}<\infty$：积分算子 $(\mathsf Kf)(x)=\int K(x,t)f(t)\,dt$ 是 Hilbert–Schmidt 算子。

设 $f\in\mathcal H_+$，$g:=Rf\in\mathrm{Dom}(W)\subseteq D_{\max}$，$(pg')'+(q-z)g=f$ 几乎处处成立。$p>0$ 于 $(\lambda,\infty)$，这是每个紧子区间上系数局部可积的线性方程；由常数变易，存在常数 $\alpha(f),\beta(f)$ 使
$$g=\alpha(f)\,w_1+\beta(f)\,w_2+\mathsf Kf\qquad\text{于}\ (\lambda,\infty).$$
于是 $R-\mathsf K$ 是有界算子（两个有界算子之差），值域含于 $\mathrm{span}\{w_1,w_2\}\subset\mathcal H_+$，故秩不超过 $2$（$\alpha(f),\beta(f)$ 就是 $(R-\mathsf K)f$ 在 $w_1,w_2$ 上的坐标）。$R=(R-\mathsf K)+\mathsf K$ 是秩不超过 $2$ 的算子加 Hilbert–Schmidt 算子，是 Hilbert–Schmidt 算子。$\square$

## 3. 谱离散与 $\sum(1+\mu^{2})^{-1}$

由引理 2，$R=(W-i)^{-1}$ 紧，且是正规算子（$R^{*}=(W+i)^{-1}$ 与 $R$ 可交换）。由紧正规算子的谱定理，$\mathcal H_+$ 有由 $R$ 的本征向量组成的正交基，非零本征值的重数有限、只以 $0$ 为聚点；$R\xi=\kappa\xi$（$\kappa\ne0$）等价于 $W\xi=\mu\xi$，$\mu=i+\kappa^{-1}$（$\ker R=\{0\}$）。所以 $W$ 的谱离散，本征向量 $\{\xi_\mu\}$ 组成正交基，且
$$\lVert(W-i)^{-1}\rVert_{\mathcal L^{2}}^{2}=\sum_{\mu}\lvert\mu-i\rvert^{-2}=\sum_{\mu}(1+\mu^{2})^{-1}<\infty .$$
特别地：$d:=\min\{\lvert\nu\rvert:\nu\in\mathrm{Sp}\,W,\ \nu<0\}>0$（要点 B2 所用），$N_+(t)<\infty$ 对每个 $t$，且
$$\sum_{\mu\ge\mu_*}\mu^{-2}\le2\sum_{\mu\ge\mu_*}(1+\mu^{2})^{-1}<\infty\qquad(\mu_*\ge1).$$
这就是 `route-a/legacy/attempts/uv/compression-calkin-faithful.md` §5.2 的 B4 在 §4 中所用的形式（那里 $\mu_*=1+\max_{[s_1',s_2']}q\ge1$）；又 $N_+(\mu_*)<\infty$，$(0,\mu_*)$ 中的项只有有限个，故 B4 的原陈述 $\sum_{\mu>0}\mu^{-2}<\infty$ 也成立。

## 4. 定理：$[a,P_-]\in\mathcal L^{2}$

设 $a\in\mathcal A$，$\operatorname{supp}a'\subseteq[s_1,s_2]\subset(\lambda,\infty)$。
- B1（`route-a/legacy/attempts/uv/compression-calkin-faithful.md` §5.2）：$[a,P_-]=X-X^{*}$，$X=(1-P_-)aP_-$，$X^{*}X^{*}=0$，故 $\lVert[a,P_-]\rVert_{\mathcal L^{2}}^{2}=2\sum_{\mu\ge0}\lVert P_-a\xi_\mu\rVert^{2}$（在 §3 的正交基上计算；此处用到本征向量组成正交基）。
- $0\le\mu<\mu_*$ 的项：共 $N_+(\mu_*)$ 项，每项 $\le\lVert a\rVert_\infty^{2}$。
- $\mu\ge\mu_*$ 的项：由 B2（$\lVert P_-a\xi_\mu\rVert\le(\mu+d)^{-1}\lVert[W,a]\xi_\mu\rVert$）与 B3（$\lVert[W,a]\xi_\mu\rVert\le C_a$），每项 $\le C_a^{2}\mu^{-2}$。
- 由 §3，两部分之和有限。

得 CLAIM (ii)。Hilbert–Schmidt 算子是紧算子，所以 `UNVER-PMINUS-COMMUTATOR-COMPACT` 的陈述成立。$\square$

## 6. `L-NOREG` 判定

- 所用的外部结论只有两条文献记录：`CM22-WPRIME-PLUS`、`CM22-L1.1`（均 `THM`，台账 `sources/audit_thirty/literature-ledger/cm22.md`）。
- 极限圆性与 $z$ 无关（Weyl 的极限点／极限圆交替中的这一半）在引理 1 中证出，不入单。
- 其余都是背景：线性常微分方程解的存在唯一与常数变易、Cauchy–Schwarz 不等式、$L^{2}$ 核与 Hilbert–Schmidt 算子的对应、有限秩算子是 Hilbert–Schmidt 算子、紧正规算子的谱定理与 Hilbert–Schmidt 范数在正交基上的计算。
- Green 核的显式式 $u(\min)v(\max)/\mathrm{Wr}$ 在证明中不需要：引理 2 用任意一组基本解与常数变易，把预解式写成秩 $2$ 算子加 $L^{2}$ 核的积分算子，避开边界条件的具体形式。
