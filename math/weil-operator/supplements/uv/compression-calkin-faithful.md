---
rev: 15
route: A
area: uv
records: [A-COMPRESSION-CALKIN-FAITHFUL, A-COMPRESSION-CALKIN-HOMOMORPHISM, UNVER-PMINUS-COMMUTATOR-COMPACT, A-COMPRESSION-CALKIN-SCALAR]
supersedes: []
outcome: ADVANCE
summary: 压缩算子系统 $\mathcal S=P_-\mathcal AP_-$ 的 Calkin 像与 $(\mathcal A,\lVert\cdot\rVert_\infty)$ 等距：$\lVert P_-(a-\alpha)P_-+\mathcal K\rVert=\sup\lvert a-\alpha\rvert$（波包证明），闭包作为 Banach 空间是 $C([\lambda,+\infty])$（`A-COMPRESSION-CALKIN-FAITHFUL`）；换位子 $[a,P_-]$ 是 Hilbert–Schmidt 算子（`route-a/legacy/attempts/uv/pminus-commutator-hs.md`），故 $a\mapsto P_-aP_-+\mathcal K$ 是 $*$-同态（`A-COMPRESSION-CALKIN-HOMOMORPHISM`）。`A-COMPRESSION-CALKIN-SCALAR` 的结论为假：固定基下矩阵元逐个趋零推不出紧。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：压缩算子及 Calkin 本性范数等于符号上确界的波包证明；C([lambda,+infty]) 等距像与本性谱完整表达；乘性／紧换位子／特征标同构的四个等价条件 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 压缩算子系统在 Calkin 代数中的像：与 $(\mathcal A,\|\cdot\|_\infty)$ 等距，闭包是 $C([\lambda,+\infty])$

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 15，其中的状态标注与此不同时以此为准）
>
> - `A-COMPRESSION-CALKIN-FAITHFUL` `THM`
> - `A-COMPRESSION-CALKIN-HOMOMORPHISM` `THM`
> - `UNVER-PMINUS-COMMUTATOR-COMPACT` `CLOSED`，由 `A-PMINUS-COMMUTATOR-HS` 结清
> - `A-COMPRESSION-CALKIN-SCALAR` `WARN`；角色由 `A-COMPRESSION-CALKIN-FAITHFUL` 接替
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §5.2 的「都未写全，不作为已证」一句与要点 B 的 B4（「未证」）：B4 由 `route-a/legacy/attempts/uv/pminus-commutator-hs.md` 证出：两端极限圆使 $W$ 的预解式是 Hilbert–Schmidt 算子（常数变易，不需要 Green 核的显式式），故 $\sum_{\mu>0}\mu^{-2}<\infty$；要点 B 因此写全，`A-PMINUS-COMMUTATOR-HS` `THM` 结清 `UNVER-PMINUS-COMMUTATOR-COMPACT`，`A-COMPRESSION-CALKIN-HOMOMORPHISM` `THM`。
> - CLAIM 中缺口一段的「两条都未写全」、§5.1 末段（「缺口决定的只是 $\ker\pi$ 是否为 $\{0\}$」）与 §6(1) 的「若缺口成立，$\mathcal C$ 恰为 $C([\lambda,+\infty])$」：缺口 `UNVER-PMINUS-COMMUTATOR-COMPACT` 已由 `A-PMINUS-COMMUTATOR-HS` `THM` 结清（`route-a/legacy/attempts/uv/pminus-commutator-hs.md`），这三处条件句的前件因此满足：$\ker\pi=\{0\}$，$\mathcal C=\bar\Theta(C([\lambda,+\infty]))$ 与 $C([\lambda,+\infty])$ 同构（`A-COMPRESSION-CALKIN-HOMOMORPHISM` `THM`）。

**用途**。E2（`CM22-GAP-TRUNC`）的压缩三元组是 $(\mathcal S,\mathcal H^{<0}\otimes\mathbb C^{2},T\otimes i\sigma_2)$，$\mathcal S=P_-\mathcal AP_-$（`A-COMPRESSION-REDUCTION`）。本文件确定 $\mathcal S$ 在 Calkin 代数 $\mathcal B(\mathcal H^{<0})/\mathcal K(\mathcal H^{<0})$ 中的像：它与 $\mathcal A$ 在上确界范数下**等距**；闭包作为 Banach 空间就是 $C([\lambda,+\infty])$；它生成的 C*-代数以 $C([\lambda,+\infty])$ 为商；映射 $a\mapsto P_-aP_-+\mathcal K$ 乘性**当且仅当**换位子 $[a,P_-]$ 都紧（缺口 `UNVER-PMINUS-COMMUTATOR-COMPACT`）。因此 `A-COMPRESSION-CALKIN-SCALAR` 的结论（Calkin 像是 $\mathbb C$）为假；它的推理错在哪里见 §4。

等距部分的证明只用到：$W$ 是极小算子的一个自伴延拓，且 $p>0$ 于 $(\lambda,\infty)$。不用谱的离散性，不用 $0\notin\mathrm{Sp}\,W$，不用任何渐近式。

所用背景：谱定理（函数演算、谱测度）；紧算子把弱收敛到 $0$ 的序列映成范数收敛到 $0$ 的序列；Stone–Weierstrass 定理（复与实两种形式）；极分解；C*-代数的初等事实（特征标、谱的永久性——后者只在 §5 用）。

---

## CLAIM

> **定理 1**（等距，`THM`）。对每个有界连续函数 $b:(\lambda,\infty)\to\mathbb C$，令 $T_b:=P_-bP_-|_{\mathcal H^{<0}}\in\mathcal B(\mathcal H^{<0})$。则
> $$\|T_b+\mathcal K(\mathcal H^{<0})\|_{\rm Calkin}=\|T_b\|=\sup_{(\lambda,\infty)}|b| .$$
> 特别地，对一切 $a\in\mathcal A_{\mathbb C}:=\mathcal A+i\mathcal A$ 与 $\alpha\in\mathbb C$，
> $$\big\|P_-(a-\alpha)P_-+\mathcal K(\mathcal H^{<0})\big\|_{\rm Calkin}=\sup_{[\lambda,\infty)}|a-\alpha|=\max_{[\lambda,+\infty]}|a-\alpha| .$$

> **推论 2**（`THM`）。记 $\Theta(a):=T_a+\mathcal K(\mathcal H^{<0})$。
> **(i)** $\Theta$ 是从 $(\mathcal A_{\mathbb C},\|\cdot\|_\infty)$ 到 Calkin 代数的等距、单位、保 $*$ 的线性映射；限制在 $\mathcal A$ 上是取值于自伴元的实线性等距。
> **(ii)** $\mathcal A$ 在上确界范数下的闭包是 $C([\lambda,+\infty];\mathbb R)$，$\mathcal A_{\mathbb C}$ 的闭包是 $C([\lambda,+\infty])$。$\Theta$ 唯一地延拓为等距 $\bar\Theta(f):=T_f+\mathcal K$（$f\in C([\lambda,+\infty])$），且 $\overline{\Theta(\mathcal A_{\mathbb C})}=\bar\Theta(C([\lambda,+\infty]))$；作为 Banach 空间它等距于 $C([\lambda,+\infty])$。
> **(iii)** $\{T_a:a\in\mathcal A_{\mathbb C}\}\cap\mathcal K(\mathcal H^{<0})=\{0\}$；特别地 $\mathcal S\cap\mathcal K=\{0\}$。
> **(iv)** 对 $a\in\mathcal A_{\mathbb C}$、$\alpha\in\mathbb C$：$P_-aP_--\alpha P_-$ 紧 $\iff a\equiv\alpha$。特别地，对非常数的 $a\in\mathcal A$，$P_-aP_--a(\infty)P_-$ 不紧。
> **(v)** 对实值 $a\in\mathcal A$：$\sigma_{\rm ess}(P_-aP_-)=\sigma(P_-aP_-)=a([\lambda,+\infty])=[\min a,\max a]$（算子取在 $\mathcal H^{<0}$ 上）。

> **命题 3**（特征标，`THM`）。记 $\mathcal C$ 为 $\Theta(\mathcal A_{\mathbb C})$ 在 Calkin 代数中生成的 C*-代数。
> **(a)** 对每个 $x_0\in(\lambda,\infty)$，存在 $\mathcal H^{<0}$ 中弱收敛到 $0$ 的单位向量列 $(\psi_n)$（波包），使得对每个在 $x_0$ 处连续的有界可测 $b$，$\|(T_b-b(x_0))\psi_n\|\to0$；特别地向量态 $\langle T_a\psi_n,\psi_n\rangle\to a(x_0)$。
> **(b)** 存在满射的单位 $*$-同态 $\pi:\mathcal C\to C([\lambda,+\infty])$，$\pi\circ\bar\Theta=\mathrm{id}$。
> **(c)** 以下四条等价：(c1) $\Theta(ab)=\Theta(a)\Theta(b)$ 对一切 $a,b\in\mathcal A$；(c2) 对一切 $a\in\mathcal A$，$[a,P_-]$ 是 $\mathcal H_+$ 上的紧算子；(c3) $\pi$ 是单射；(c4) $\mathcal C=\bar\Theta(C([\lambda,+\infty]))$。又，(c2) 对一切 $a\in\mathcal A$ 成立当且仅当对一切 $f\in C([\lambda,+\infty])$ 成立。
> **(d)** 对实值 $f\in C([\lambda,+\infty])$：$\bar\Theta(f)\ge0\iff f\ge0$。

> **命题 4**（`THM-COND`，前提 `UNVER-PMINUS-COMMUTATOR-COMPACT`）。若对一切 $a\in\mathcal A$，$[a,P_-]$ 紧，则 $\bar\Theta$ 是等距的单位 $*$-同态，$\mathcal C=\bar\Theta(C([\lambda,+\infty]))$，且 $\pi:\mathcal C\to C([\lambda,+\infty])$ 是 C*-代数同构（逆为 $\bar\Theta$）。对复值 $a\in\mathcal A_{\mathbb C}$：$\sigma_{\rm ess}(P_-aP_-)=a([\lambda,+\infty])$，且 $P_-aP_-$ 本性正规。

> **缺口** `UNVER-PMINUS-COMMUTATOR-COMPACT`（`OPEN`）。对一切 $a\in\mathcal A$，$[a,P_-]=aP_--P_-a$ 是 $\mathcal H_+$ 上的紧算子。已知的证明要点给出的是更强的 Hilbert–Schmidt 性质，见 §5.2；两条都未写全。

## HYP

- **(H1)** `CM22-WPRIME-PLUS`：$W=W'^{sa}_+$ 是 $\mathcal H_+=L^{2}((\lambda,\infty),dx)$ 上 $W\xi=(p\xi')'+q\xi$ 的自伴实现，定义域是极大定义域中满足边界条件 (17)(18) 的元素（§0）。推出：$C_c^{\infty}((\lambda,\infty))\subset\mathrm{Dom}(W)$，且 $W$ 在其上按微分式作用。
- **(H2)** 定义：$P_-=E_{(-\infty,0)}(W)$，$\mathcal H^{<0}=P_-\mathcal H_+$；$\mathcal A$、$\mathcal A_{\mathbb C}$、$\mathcal S$ 如 §0。
- **(H3)** 背景：见「用途」末段。
- 只对 §5.2 的证明要点（不承重）：`CM22-T1.6`（谱离散且单，本征向量构成标准正交基）、`A-MULT-BOUNDED` 引理 1（$a\,\mathrm{Dom}(W)\subseteq\mathrm{Dom}(W)$，$W(a\xi)=aW\xi+(pa')'\xi+2pa'\xi'$）。

## DEP

| 记录 | 状态 | 用途 | 承重 |
| --- | --- | --- | --- |
| `CM22-WPRIME-PLUS` | `THM` | (H1)：$W$ 的定义与定义域 | 定理 1–命题 3 |
| `A-NEGATIVE-SUBSPACE-REDUCES` | `THM` | $P_\pm$ 的纯谱定义（出处） | 否：定义本身即可 |
| `A-COMPRESSION-REDUCTION` | `THM` | 为什么研究 $\mathcal S$：E2 的压缩三元组 | 否 |
| `A-COMPRESSION-CESARO-STATES` | `THM-COND` | §4.3 的对照（本征向量态） | 否 |
| `CM22-T1.6`、`A-MULT-BOUNDED` | `THM` | §5.2 的证明要点 | 否 |
| `UNVER-PMINUS-COMMUTATOR-COMPACT` | `OPEN` | 命题 4 的前提 | 只对命题 4 |

定理 1、推论 2、命题 3 的依赖链上没有非 `THM` 输入。

---

## 0. 设定与记号（与语料逐项核对）

- $\lambda>0$，$K=2\pi\lambda$，$p(x)=x^{2}-\lambda^{2}$，$q(x)=K^{2}x^{2}$，$\mathcal H_+=L^{2}((\lambda,\infty),dx)$。
- **算子**。$W=W'^{sa}_+$，$W\xi=(p\xi')'+q\xi$，
$$\mathrm{Dom}(W)=\{\xi\in D_{\max}:\ \text{(17) 与 (18) 成立}\},\qquad D_{\max}=\{\xi\in\mathcal H_+:\ \xi,\ p\xi'\in AC_{\rm loc}((\lambda,\infty)),\ (p\xi')'+q\xi\in\mathcal H_+\},$$
$$\text{(17)}\ \ \lim_{x\to\lambda^{+}}p(x)\xi'(x)=0;\qquad \text{(18)}\ \ \lim_{x\to+\infty}x^{2}\big(\theta\xi'-\theta'\xi\big)(x)=0,\quad \theta(x)=\frac{\sin(Kx)}{x}.$$
  核对：CM22 的 $W_\lambda=-\partial_x(\lambda^{2}-x^{2})\partial_x+(2\pi\lambda)^{2}x^{2}$ 在 $(\lambda,\infty)$ 上就是上式；$W'^{+}_{\rm sa}$（语料记作 $W'^{sa}_+$）是 $W$ 在 $(\lambda,\infty)$ 上带 (17)(18) 的自伴实现（`CM22-WPRIME-PLUS`，其 `src` 指向原文定义 (17)–(19) 与定理 1.6(iv) 的证明）。原文 (18) 写作 $\lim\big(x\sin(Kx)\xi'-(Kx\cos(Kx)-\sin(Kx))\xi\big)=0$，展开 $x^{2}(\theta\xi'-\theta'\xi)$ 即得此式（台账 `sources/audit_thirty/literature-ledger/cm22.jsonl#CM22-WPRIME-PLUS` 的用法核对也记了这一点）。$\lambda$ 是 LCNO 端、$+\infty$ 是 LCO 端（定理 1.6(iv) 的证明）；§1–§3 不用这一点。
- **(H1) 的推论**。$\varphi\in C_c^{\infty}((\lambda,\infty))$ 属于 $D_{\max}$，且在两端的某个邻域内恒为 $0$，故 (17)(18) 中的极限都是 $0$：$\varphi\in\mathrm{Dom}(W)$，$W\varphi=(p\varphi')'+q\varphi$。即 $W$ 是极小算子（微分式在 $C_c^{\infty}((\lambda,\infty))$ 上的闭包）的一个自伴延拓。
- **谱投影**。$P_-:=E_{(-\infty,0)}(W)$，$\mathcal H^{<0}:=P_-\mathcal H_+$，$1-P_-=E_{[0,\infty)}(W)$。这就是 `A-NEGATIVE-SUBSPACE-REDUCES` 的纯谱定义；该记录把补空间写成 $E_{(0,\infty)}$，默认了 $0\notin\mathrm{Sp}\,W$（$\lambda=\sqrt2$ 处是 `CM22-NUM-ZERO-NOT-EIGENVALUE`，`NUM`）。本文件只用 $1-P_-=E_{[0,\infty)}(W)$，不需要这一点。
- **代数**。$\mathcal A=\{a\in C^{\infty}([\lambda,\infty))\ \text{实值}:\ a'\ \text{在}\ (\lambda,\infty)\ \text{内紧支}\}$（`A-COMPRESSION-REDUCTION`、`A-MULT-BOUNDED` 的 `hyp`）。等价地，$a$ 在 $\lambda$ 的某个右邻域上、在某个 $(R,\infty)$ 上各为常数；后一个常数记为 $a(\infty)$。由 $(ab)'=a'b+ab'$，$\mathcal A$ 是含 $1$ 的实代数。$\mathcal A_{\mathbb C}:=\mathcal A+i\mathcal A$。$\mathcal S:=P_-\mathcal AP_-$，看作 $\mathcal H^{<0}$ 上的算子（作为 $\mathcal H_+$ 上的算子它是 $T_a\oplus0$，紧性与在 $\mathcal H^{<0}$ 上相同）。对有界可测 $b$，$T_b:=P_-bP_-|_{\mathcal H^{<0}}$；于是 $T_{a-\alpha}=P_-aP_--\alpha P_-$（在 $\mathcal H^{<0}$ 上），$T_b^{*}=T_{\bar b}$，$\|T_b\|\le\|b\|_{L^{\infty}}$。
- **紧化**。$[\lambda,+\infty]$ 是 $[\lambda,\infty)$ 在右端添一点所得的紧空间（同胚于闭区间）。每个 $a\in\mathcal A_{\mathbb C}$ 连续延拓到 $[\lambda,+\infty]$，$a(+\infty):=a(\infty)$。因 $a$ 在两端的邻域上是常数，
$$\sup_{[\lambda,\infty)}|a-\alpha|=\sup_{(\lambda,\infty)}|a-\alpha|=\max_{[\lambda,+\infty]}|a-\alpha|,$$
  且最大值在 $(\lambda,\infty)$ 内取到。对一般的 $f\in C([\lambda,+\infty])$，$\sup_{(\lambda,\infty)}|f|=\max_{[\lambda,+\infty]}|f|$（$(\lambda,\infty)$ 在 $[\lambda,+\infty]$ 中稠密）。
- **Calkin 代数**。$\mathcal K:=\mathcal K(\mathcal H^{<0})$，$\mathcal Q:=\mathcal B(\mathcal H^{<0})/\mathcal K$，商映射 $\kappa(T):=T+\mathcal K$，$\|\kappa(T)\|=\inf_{C\in\mathcal K}\|T+C\|$。$\Theta(a)=\kappa(T_a)$。本质谱定义为 $\sigma_{\rm ess}(T):=\{z\in\mathbb C:\kappa(T)-z\ \text{在}\ \mathcal Q\ \text{中不可逆}\}$（按 Atkinson 定理即使 $T-z$ 非 Fredholm 的 $z$；对自伴 $T$ 它等于谱去掉有限重孤立本征值。这两条标准刻画本文不用）。

## 1. 波包

**引理 1.1**（`THM`）。固定 $x_0\in(\lambda,\infty)$ 与实值 $\chi\in C_c^{\infty}((-1,1))$，$\int\chi^{2}=1$。令 $\delta_n:=n^{-1/2}$，只取 $n\ge n_0$，其中 $n_0$ 使 $\delta_{n_0}\le\min\{1,\tfrac12(x_0-\lambda)\}$。令
$$\varphi_n(x):=\delta_n^{-1/2}\,\chi\Big(\frac{x-x_0}{\delta_n}\Big)e^{inx},\qquad E_n:=p(x_0)\,n^{2}.$$
记 $I_n:=(x_0-\delta_n,x_0+\delta_n)$，$J:=[\tfrac12(x_0+\lambda),\,x_0+1]$，$M_0:=\max_Jp$，$M_1:=\max_J|p'|$，$M_2:=\max_Jq$。则
- **(a)** $\varphi_n\in C_c^{\infty}((\lambda,\infty))\subset\mathrm{Dom}(W)$，$\operatorname{supp}\varphi_n\subset I_n\subset J$，$\|\varphi_n\|=1$；
- **(b)** $\varphi_n\rightharpoonup0$；
- **(c)** $\|(W+E_n)\varphi_n\|\le C_*\,n^{3/2}$，$C_*:=2M_1+M_0\big(2\|\chi'\|+\|\chi''\|\big)+M_1\|\chi'\|+M_2$；
- **(d)** 若 $b$ 在 $(\lambda,\infty)$ 上有界可测、在 $x_0$ 处连续，则 $\|(b-b(x_0))\varphi_n\|\le\omega_b(\delta_n):=\sup_{|x-x_0|<\delta_n}|b(x)-b(x_0)|\to0$。

*证.* (a) $\operatorname{supp}\chi$ 是 $(-1,1)$ 的紧子集，故 $\operatorname{supp}\varphi_n\subset I_n$；由 $\delta_n\le\min\{1,\frac12(x_0-\lambda)\}$ 得 $I_n\subset J\subset(\lambda,\infty)$。换元 $x=x_0+\delta_ns$ 得 $\|\varphi_n\|^{2}=\int\chi(s)^{2}ds=1$。定义域归属见 §0。

(b) 对 $f\in\mathcal H_+$，$|\langle\varphi_n,f\rangle|\le\|\varphi_n\|\,\|f\mathbf 1_{I_n}\|=\|f\mathbf 1_{I_n}\|$；$|f|^{2}\mathbf 1_{I_n}$ 在 $x\ne x_0$ 处逐点趋于 $0$ 且被 $|f|^{2}$ 控制，由控制收敛定理趋于 $0$。

(c) 记 $s=(x-x_0)/\delta_n$，$\delta=\delta_n$。
$$\varphi_n'=\delta^{-1/2}e^{inx}\big(in\chi(s)+\delta^{-1}\chi'(s)\big),\qquad \varphi_n''=\delta^{-1/2}e^{inx}\big(-n^{2}\chi(s)+2in\delta^{-1}\chi'(s)+\delta^{-2}\chi''(s)\big).$$
由 $W\varphi=p\varphi''+p'\varphi'+q\varphi$，
$$(W+E_n)\varphi_n=\delta^{-1/2}e^{inx}\Big[(p(x_0)-p(x))n^{2}\chi+2in\delta^{-1}p\chi'+\delta^{-2}p\chi''+inp'\chi+\delta^{-1}p'\chi'+q\chi\Big],$$
其中 $\chi,\chi',\chi''$ 取在 $s$ 处。对 $J$ 上连续的 $g$ 与 $h\in L^{2}(\mathbb R)$，$\|\delta^{-1/2}g(x)h((x-x_0)/\delta)\|\le\max_{\bar I_n}|g|\cdot\|h\|$（同一换元）。逐项：

| 项 | 界 | $\delta=n^{-1/2}$ 时 |
| --- | --- | --- |
| $(p(x_0)-p(x))n^{2}\chi$ | $n^{2}\cdot M_1\delta$（在 $I_n$ 上 $|p(x)-p(x_0)|\le M_1|x-x_0|<M_1\delta$） | $M_1n^{3/2}$ |
| $2in\delta^{-1}p\chi'$ | $2n\delta^{-1}M_0\|\chi'\|$ | $2M_0\|\chi'\|\,n^{3/2}$ |
| $\delta^{-2}p\chi''$ | $\delta^{-2}M_0\|\chi''\|$ | $M_0\|\chi''\|\,n$ |
| $inp'\chi$ | $nM_1$ | $M_1n$ |
| $\delta^{-1}p'\chi'$ | $\delta^{-1}M_1\|\chi'\|$ | $M_1\|\chi'\|\,n^{1/2}$ |
| $q\chi$ | $M_2$ | $M_2$ |

对 $n\ge1$，$1\le n^{1/2}\le n\le n^{3/2}$，相加即得 (c)。

(d) $\|(b-b(x_0))\varphi_n\|^{2}=\int_{I_n}|b-b(x_0)|^{2}|\varphi_n|^{2}\le\omega_b(\delta_n)^{2}$。$\square$

**附注 1.1**。$\delta_n=n^{-1/2}$ 使第一、二项同阶。任何满足 $\delta_n\to0$、$n\delta_n\to\infty$ 的选法都给出 $\|(W+E_n)\varphi_n\|=o(n^{2})=o(E_n)$，下文只用到这一点：$\delta_n\to0$ 负责定位，$n\delta_n\to\infty$ 负责把波包推进负谱。

**引理 1.2**（谱投影不等式，`THM`）。对 $E>0$ 与 $\varphi\in\mathrm{Dom}(W)$：$\|(1-P_-)\varphi\|\le E^{-1}\|(W+E)\varphi\|$。

*证.* 对一切实数 $t$，$\mathbf 1_{[0,\infty)}(t)\le(t+E)^{2}/E^{2}$：$t\ge0$ 时右边 $\ge1$，$t<0$ 时左边为 $0$。记 $\mu_\varphi$ 为 $\varphi$ 关于 $W$ 的谱测度，则
$$\|(1-P_-)\varphi\|^{2}=\int\mathbf 1_{[0,\infty)}\,d\mu_\varphi\le E^{-2}\int(t+E)^{2}\,d\mu_\varphi=E^{-2}\|(W+E)\varphi\|^{2}.\qquad\square$$
不需要 $0\notin\mathrm{Sp}\,W$，也不依赖 (17)(18) 的具体形式。

**引理 1.3**（`THM`）。沿用引理 1.1 的记号，令 $\epsilon_n:=C_*/(p(x_0)\sqrt n)$，只取 $n\ge n_1$，$n_1\ge n_0$ 使 $\epsilon_{n_1}\le\frac12$。则 $\|(1-P_-)\varphi_n\|\le\epsilon_n$，$P_-\varphi_n\ne0$，且
$$\psi_n:=\frac{P_-\varphi_n}{\|P_-\varphi_n\|}\in\mathcal H^{<0}$$
满足：
- **(a)** $\|\psi_n\|=1$，$\|\psi_n-\varphi_n\|\le2\epsilon_n$；
- **(b)** $\psi_n\rightharpoonup0$（在 $\mathcal H_+$ 中，从而在 $\mathcal H^{<0}$ 中）；
- **(c)** 对每个有界可测、在 $x_0$ 处连续的 $b$：$\|(T_b-b(x_0))\psi_n\|\le\omega_b(\delta_n)+4\|b\|_\infty\epsilon_n\to0$。

*证.* 引理 1.2 取 $E=E_n=p(x_0)n^{2}>0$，再用引理 1.1(c)，得 $\|(1-P_-)\varphi_n\|\le\epsilon_n$。(a) $\|P_-\varphi_n\|\ge1-\epsilon_n>0$，$\|\psi_n-P_-\varphi_n\|=1-\|P_-\varphi_n\|\le\epsilon_n$，再加 $\|P_-\varphi_n-\varphi_n\|\le\epsilon_n$。(b) 由引理 1.1(b) 与 (a)。(c) 因 $P_-\psi_n=\psi_n$，$(T_b-b(x_0))\psi_n=P_-(b-b(x_0))\psi_n$，其范数不超过 $\|(b-b(x_0))\varphi_n\|+\|b-b(x_0)\|_\infty\|\psi_n-\varphi_n\|\le\omega_b(\delta_n)+2\|b\|_\infty\cdot2\epsilon_n$。$\square$

所以 $(\psi_n)$ 是一族 $T_b$ 的**公共**近似本征向量列，近似本征值是 $b(x_0)$。

**附注 1.2**（谱位置）。由 Chebyshev 不等式，$\varphi_n$ 的谱测度在 $I'_n:=[-E_n-R,-E_n+R]$ 之外的质量不超过 $\|(W+E_n)\varphi_n\|^{2}/R^{2}\le C_*^{2}n^{3}/R^{2}$。取 $R=n^{7/4}$：$\|(1-E_{I'_n}(W))\psi_n\|\le\|(1-E_{I'_n}(W))\varphi_n\|/\|P_-\varphi_n\|\le2C_*n^{-1/4}$（$E_{I'_n}(W)$ 与 $P_-$ 交换），而窗口宽度 $2n^{7/4}$ 远小于 $E_n=p(x_0)n^{2}$。按 `CM22-T1.6`（谱离散），$\psi_n$ 几乎全部由本征值落在该窗口内的本征向量叠加而成。

## 2. 定理 1 的证明

*上界.* $\|\kappa(T_b)\|\le\|T_b\|\le\|b\|_{L^{\infty}}=\sup_{(\lambda,\infty)}|b|$（$b$ 连续，本性上确界等于上确界）。

*下界.* 固定 $x_0\in(\lambda,\infty)$，取引理 1.3 的 $(\psi_n)$。对任意 $C\in\mathcal K$，
$$\|T_b+C\|\ \ge\ |\langle(T_b+C)\psi_n,\psi_n\rangle|\ \ge\ |b(x_0)|-\|(T_b-b(x_0))\psi_n\|-\|C\psi_n\| .$$
右端第二项由引理 1.3(c) 趋于 $0$；第三项趋于 $0$，因为 $C$ 紧而 $\psi_n\rightharpoonup0$。故 $\|T_b+C\|\ge|b(x_0)|$；对 $C$ 取下确界得 $\|\kappa(T_b)\|\ge|b(x_0)|$，再对 $x_0$ 取上确界得 $\|\kappa(T_b)\|\ge\sup_{(\lambda,\infty)}|b|$。于是 $\sup|b|\le\|\kappa(T_b)\|\le\|T_b\|\le\sup|b|$。

第二个等式：取 $b=(a-\alpha)|_{(\lambda,\infty)}$，它有界连续，$T_b=P_-aP_--\alpha P_-$（在 $\mathcal H^{<0}$ 上），再用 §0 的紧化说明。$\square$

**附注 2.1**（用到了什么）。边界条件 (17)(18) 的具体形式、谱的离散性、$0\notin\mathrm{Sp}\,W$、端点的 Weyl 类型都没有用到。用到的只是：$W$ 自伴；$C_c^{\infty}((\lambda,\infty))\subset\mathrm{Dom}(W)$ 且 $W$ 在其上按微分式作用；在内部 $p>0$。后一条的意思是主符号 $-p(x)\eta^{2}<0$：局部化的高频向量几乎全部落在负谱子空间里。

## 3. 推论 2 与命题 3 的证明

**推论 2.** (i) 线性显然；$T_1=1_{\mathcal H^{<0}}$，故单位；$T_a^{*}=T_{\bar a}$，故保 $*$；定理 1（取 $\alpha=0$）给 $\|\Theta(a)\|=\max_{[\lambda,+\infty]}|a|=\|a\|_\infty$，从而单射。$a$ 实值时 $T_a$ 自伴。

(ii) $\mathcal A_{\mathbb C}$ 是 $C([\lambda,+\infty])$ 的含单位、对共轭封闭的子代数。它分离点：设 $s<t$ 属于 $[\lambda,+\infty]$，取非空有界开区间 $U$，$\bar U\subset(s,t)\cap(\lambda,\infty)$，再取 $\rho\in C_c^{\infty}(U)$，$\rho\ge0$，$\int\rho=1$，令 $a(x):=\int_\lambda^{x}\rho$；则 $a\in\mathcal A$，$a(s)=0$，$a(t)=1$（$t=+\infty$ 时 $a(+\infty)=1$）。由 Stone–Weierstrass 定理，$\mathcal A_{\mathbb C}$ 在 $C([\lambda,+\infty])$ 中稠密；实形式给出 $\mathcal A$ 在 $C([\lambda,+\infty];\mathbb R)$ 中稠密。对 $f\in C([\lambda,+\infty])$，$f|_{(\lambda,\infty)}$ 有界连续，定理 1 给 $\|\kappa(T_f)\|=\sup_{(\lambda,\infty)}|f|=\max_{[\lambda,+\infty]}|f|$。故 $\bar\Theta(f):=\kappa(T_f)$ 是延拓 $\Theta$ 的线性等距；由稠密性，$\Theta$ 的连续延拓唯一。$\bar\Theta(C([\lambda,+\infty]))$ 是完备空间的等距像，故闭，且含稠密子集 $\Theta(\mathcal A_{\mathbb C})$，所以等于 $\overline{\Theta(\mathcal A_{\mathbb C})}$。

(iii) 若 $T_a\in\mathcal K$，则 $\|a\|_\infty=\|\kappa(T_a)\|=0$，$a=0$。

(iv) $P_-aP_--\alpha P_-=T_{a-\alpha}$ 紧 $\iff\|\kappa(T_{a-\alpha})\|=0\iff\sup|a-\alpha|=0$。

(v) 设 $a$ 实值，$T:=T_a$ 自伴。*⊇*：对 $x_0\in(\lambda,\infty)$、$z=a(x_0)$，若 $\kappa(T)-z$ 在 $\mathcal Q$ 中可逆，则有 $S\in\mathcal B(\mathcal H^{<0})$、$C\in\mathcal K$ 使 $S(T-z)=1+C$，于是
$$1=\|\psi_n\|\le\|S\|\,\|(T-z)\psi_n\|+\|C\psi_n\|\to0$$
（引理 1.3(c) 与 $\psi_n\rightharpoonup0$），矛盾。故 $a((\lambda,\infty))\subseteq\sigma_{\rm ess}(T)$；因 $a$ 在两端邻域上是常数，$a((\lambda,\infty))=a([\lambda,+\infty])$。*⊆*：若 $T-z$ 在 $\mathcal B(\mathcal H^{<0})$ 中可逆，则 $\kappa(T)-z$ 在 $\mathcal Q$ 中可逆，故 $\sigma_{\rm ess}(T)\subseteq\sigma(T)$。对 $\psi\in\mathcal H^{<0}$，$\langle T\psi,\psi\rangle=\langle a\psi,\psi\rangle=\int a|\psi|^{2}\in[\min a,\max a]\,\|\psi\|^{2}$；自伴算子的谱含于其数值域的闭包，故 $\sigma(T)\subseteq[\min a,\max a]$。连通紧集在连续函数下的像是区间：$[\min a,\max a]=a([\lambda,+\infty])$。合起来，四个集合相等。$\square$

**命题 3.** (a) 就是引理 1.3（$\psi_n$ 依赖于 $x_0$ 与 $\chi$）。

(b) 固定 $x_0\in(\lambda,\infty)$ 与引理 1.3 的 $(\psi_n)$。令
$$\mathcal M_{x_0}:=\big\{T\in\mathcal B(\mathcal H^{<0}):\ \exists\,c\in\mathbb C,\ \|(T-c)\psi_n\|\to0\ \text{且}\ \|(T^{*}-\bar c)\psi_n\|\to0\big\}.$$
这样的 $c$ 唯一（$|c-c'|\le\|(T-c)\psi_n\|+\|(T-c')\psi_n\|\to0$），记为 $c_{x_0}(T)$。$\mathcal M_{x_0}$ 对和、数乘、伴随封闭；对乘积封闭：$\|(ST-cd)\psi_n\|\le\|S\|\,\|(T-d)\psi_n\|+|d|\,\|(S-c)\psi_n\|$，伴随同理；按范数闭：若 $T_k\to T$，则 $|c_{x_0}(T_k)-c_{x_0}(T_l)|\le\|T_k-T_l\|$，极限 $c$ 满足定义。它含 $1$、含 $\mathcal K$（紧算子把 $\psi_n\rightharpoonup0$ 映成范数趋于 $0$ 的列，$c=0$）、含一切 $T_b$（$b$ 有界可测且在 $x_0$ 处连续；$T_b^{*}=T_{\bar b}$，引理 1.3(c)，$c=b(x_0)$）。$c_{x_0}$ 是 $\mathcal M_{x_0}$ 上的单位 $*$-同态，在 $\mathcal K$ 上为 $0$。又对 $C\in\mathcal K$，
$$|c_{x_0}(T)|=\lim_n|\langle(T+C)\psi_n,\psi_n\rangle|\le\|T+C\|,$$
故 $\hat c_{x_0}(\kappa(T)):=c_{x_0}(T)$ 是 $*$-代数 $\kappa(\mathcal M_{x_0})$ 上定义合理（$c_{x_0}$ 在 $\mathcal K$ 上为 $0$）、范数 $\le1$ 的特征标。记 $\mathcal P$ 为 $\Theta(\mathcal A_{\mathbb C})$ 生成的 $*$-代数（有限乘积的线性组合），$\mathcal P\subseteq\kappa(\mathcal M_{x_0})$；$\hat c_{x_0}$ 从 $\mathcal P$ 连续延拓到 $\mathcal C=\overline{\mathcal P}$，仍是范数 $\le1$ 的特征标，且 $\hat c_{x_0}(\Theta(a))=a(x_0)$。它由这些值唯一确定，与 $\chi$ 和 $(\psi_n)$ 的选取无关。

令 $\pi(t)(x_0):=\hat c_{x_0}(t)$（$t\in\mathcal C$，$x_0\in(\lambda,\infty)$）。$\pi$ 是到有界函数代数的压缩 $*$-同态，且 $\pi(\Theta(a_1)\cdots\Theta(a_k))=a_1\cdots a_k|_{(\lambda,\infty)}$。因 $\mathcal A_{\mathbb C}$ 是代数，$\pi(\mathcal P)$ 含于 $\mathcal A_{\mathbb C}$ 的限制；由压缩性，$\pi(\mathcal C)$ 含于其上确界范数闭包，即 $C([\lambda,+\infty])$ 的限制（限制映射 $C([\lambda,+\infty])\to\ell^{\infty}((\lambda,\infty))$ 是等距 $*$-同态）。把 $\pi$ 看作到 $C([\lambda,+\infty])$ 的映射。$\bar\Theta(C([\lambda,+\infty]))=\overline{\Theta(\mathcal A_{\mathbb C})}\subseteq\mathcal C$；$\pi\circ\bar\Theta$ 与恒等映射都连续，且在稠密的 $\mathcal A_{\mathbb C}$ 上相等，故 $\pi\circ\bar\Theta=\mathrm{id}$，$\pi$ 满射。

(c) 恒等式：对 $a,b\in\mathcal A_{\mathbb C}$，在 $\mathcal H^{<0}$ 上
$$T_{ab}-T_aT_b=P_-a(1-P_-)bP_-=P_-a(1-P_-)[b,P_-]P_- ,\qquad(\ast)$$
因为 $(1-P_-)[b,P_-]=(1-P_-)bP_--(1-P_-)P_-b=(1-P_-)bP_-$。
(c2)⟹(c1)：由 $(\ast)$。
(c1)⟹(c2)：设 $a\in\mathcal A$，$X:=(1-P_-)aP_-$。$a^{2}\in\mathcal A$，由 (c1) 与 $(\ast)$，$X^{*}X=P_-a(1-P_-)aP_-$ 紧；于是 $|X|=(X^{*}X)^{1/2}$ 紧，由极分解 $X=V|X|$ 紧。$[a,P_-]=aP_--P_-a=(1-P_-)aP_--P_-a(1-P_-)=X-X^{*}$ 紧。
(c1)⟹(c4)：由双线性，$\Theta$ 在 $\mathcal A_{\mathbb C}$ 上乘性；$\bar\Theta$ 在这个稠密子代数上乘性，由连续性在 $C([\lambda,+\infty])$ 上乘性；它保 $*$、像闭，故像是含 $\Theta(\mathcal A_{\mathbb C})$ 的 C*-子代数，含 $\mathcal C$；反向包含见 (b)。
(c4)⟹(c3)：$\pi\circ\bar\Theta=\mathrm{id}$，$\bar\Theta$ 映满 $\mathcal C$，故 $\pi$ 单。
(c3)⟹(c1)：$\pi(\Theta(ab))=ab=\pi(\Theta(a))\pi(\Theta(b))=\pi(\Theta(a)\Theta(b))$。
(c) 的末句：$\mathcal D:=\{f\in C([\lambda,+\infty]):[f,P_-]\in\mathcal K(\mathcal H_+)\}$ 是闭的 $*$-子代数：$[fg,P_-]=f[g,P_-]+[f,P_-]g$，$[\bar f,P_-]=-[f,P_-]^{*}$，$\|[f,P_-]\|\le2\|f\|_\infty$，而紧算子构成闭理想。若 $\mathcal D\supseteq\mathcal A$，则 $\mathcal D\supseteq\mathcal A_{\mathbb C}$，由稠密性 $\mathcal D=C([\lambda,+\infty])$。

(d) ⟸：$f\ge0$ 时 $T_f\ge0$，其像 $\ge0$。⟹：$\pi$ 是 $*$-同态，保正性，$f=\pi(\bar\Theta(f))\ge0$。$\square$

## 4. `A-COMPRESSION-CALKIN-SCALAR` 的推理错在哪里

**4.1 推理的形状。** 该记录（以及 `route-a/legacy/attempts/uv/compression-triple.md` §4 的 C-3.c 与 §8）的论证是：由 `A-COMPRESSION-CESARO-STATES` 的推论 B.2，本征基 $\{\xi_\mu\}_{\mu<0}$ 下 $P_-(a-a(\infty))P_-$ 的对角元趋于 $0$，非对角元「同样趋零」；故该算子属于「矩阵元逐个趋零的算子」，Calkin 像为 $0$，从而 $\mathcal S$ 的 Calkin 像是 $\mathbb C$。最后一步不成立；而由推论 2(iv)，结论对每个非常数的 $a\in\mathcal A$ 都是假的。

**4.2 固定基下矩阵元趋零推不出紧。** 对任何有界算子 $B$ 与标准正交基 $(e_k)$，$\sum_j|\langle e_j,Be_k\rangle|^{2}=\|Be_k\|^{2}<\infty$，所以每一列（与每一行）的元素自动趋于 $0$。即使要求矩阵元在两个指标一起趋于无穷时趋于 $0$，也推不出紧。标准反例：把 $\ell^{2}$ 的标准基按长度 $1,2,3,\dots$ 分成相继的块，$\ell^{2}=\bigoplus_{m\ge1}\mathbb C^{m}$，令 $u_m:=m^{-1/2}(1,\dots,1)\in\mathbb C^{m}$，$B:=\bigoplus_mu_mu_m^{*}$。$B$ 在第 $m$ 块内的矩阵元都是 $1/m$，块外为 $0$；指标趋于无穷时所在块的编号趋于无穷，故矩阵元（含对角元）趋于 $0$。但 $B$ 是无穷秩正交投影：$u_m$ 两两正交、$Bu_m=u_m$、$u_m\rightharpoonup0$ 而 $\|Bu_m\|=1$，所以 $B$ 不紧，它的 Calkin 范数是 $1$。起作用的是 $u_m$：它是 $m$ 个基向量的相干叠加——正是波包 $\psi_n$ 相对于本征基 $\{\xi_\mu\}$ 所起的作用（附注 1.2）。

正确的方向只有一个：$B$ 紧 $\Rightarrow$ 对**每个**弱收敛到 $0$ 的序列 $(u_n)$，$\|Bu_n\|\to0$。要否定紧性，一个这样的序列就够（定理 1 用的是 $\psi_n$）；要证明紧性，只查一组固定的基不够。

**4.3 与推论 B.2 不矛盾。** `A-COMPRESSION-CESARO-STATES` 的推论 B.2（`THM-COND`，前提经 `CM22-PROLATE-AMPLITUDE-LAW` 归到 `UNVER-PROLATE-UNIFORM-ASYMPTOTICS`）讲的是**本征向量态** $\omega_\mu(a)=\langle\xi_\mu,a\xi_\mu\rangle$：在其前提下，$\omega_\mu(a)\to a(\infty)$，速率 $1/\log$。命题 3(a) 讲的是**波包态** $\langle T_a\psi_n,\psi_n\rangle\to a(x_0)$。两族都是 $\mathcal H^{<0}$ 中的弱零单位向量列；在 $\bar\Theta(C([\lambda,+\infty]))$ 上，前者（在推论 B.2 的前提下）的极限态是 $+\infty$ 处的赋值，后者的极限态是 $x_0$ 处的赋值——同一个态空间里的不同的点，互不排斥。因此「压缩只以 $1/\log$ 的速度保留半线上的信息」混淆了本征向量态与算子系统本身：前者（在该缺口的前提下）向 $+\infty$ 漂移，后者在 Calkin 层面**等距地**保留 $a$。本征向量态的收敛及其 $1/\log$ 速率不属于本文件任何 `THM` 结论。

**4.4 数值上的同一现象。** §7 的截断模型里，每个谱窗口上 $b$ 的压缩块的范数都等于 $\sup|b|$，而同一窗口的对角元只落在一个平均值附近——对角元看不到 Calkin 范数。

## 5. $*$-同态部分

### 5.1 命题 4 的证明（条件式）

设缺口 `UNVER-PMINUS-COMMUTATOR-COMPACT` 成立，即命题 3 的 (c2)。由命题 3(c)，(c1)(c3)(c4) 都成立：$\bar\Theta$ 乘性（在稠密子代数上乘性，再由连续性），保 $*$、单位、等距，是单位 $*$-同态；$\mathcal C=\bar\Theta(C([\lambda,+\infty]))$；$\pi$ 是单射且满射的 $*$-同态，即 C*-同构，逆为 $\bar\Theta$。对 $a\in\mathcal A_{\mathbb C}$：由谱的永久性（C*-子代数中的谱与在整个代数中的谱相同）与 $*$-同构保谱，
$$\sigma_{\rm ess}(T_a)=\sigma_{\mathcal Q}(\Theta(a))=\sigma_{\mathcal C}(\Theta(a))=\sigma_{C([\lambda,+\infty])}(a)=a([\lambda,+\infty]);$$
又 $\Theta(a)\Theta(a)^{*}=\Theta(a\bar a)=\Theta(\bar aa)=\Theta(a)^{*}\Theta(a)$，即 $[T_a,T_a^{*}]$ 紧。$\square$

不用缺口时已有的（命题 3(b)）：$\mathcal C$ 以 $C([\lambda,+\infty])$ 为商，$[\lambda,+\infty]$ 的每一点都给出 $\mathcal C$ 的一个特征标。缺口决定的只是 $\ker\pi$ 是否为 $\{0\}$，即 $\mathcal C$ 在 $C([\lambda,+\infty])$ 之外是否还有非交换的部分。

### 5.2 缺口 `UNVER-PMINUS-COMMUTATOR-COMPACT`

**陈述**。对一切 $a\in\mathcal A$，$[a,P_-]=aP_--P_-a$ 是 $\mathcal H_+$ 上的紧算子。由命题 3(c)，它等价于 $\Theta$ 在 $\mathcal A$ 上乘性，也等价于对一切 $f\in C([\lambda,+\infty])$，$[f,P_-]$ 紧。

以下两条证明要点都给出更强的结论 $[a,P_-]\in\mathcal L^{2}$（Hilbert–Schmidt），**都未写全，不作为已证**。记 $W$ 的本征对为 $(\mu,\xi_\mu)$，$\mu\in\mathrm{Sp}\,W$（谱离散且单，`CM22-T1.6`），$N_+(t):=\#\{\mu\in\mathrm{Sp}\,W:0\le\mu\le t\}$。

**要点 A**（出自 `history/audit_thirty-sources/revision/verification-report.md` §2.2 的审计员草证）。非负谱本征函数 $\xi_\mu$（$\mu\ge0$）在 $q<\mu$ 的区域内按隧穿估计超指数小；$\mu$ 足够大时这一区域覆盖 $a-a(\infty)$ 的支集；两端都是极限圆给出 $N_+(t)=O(t^{2})$；逐项求和得 Hilbert–Schmidt。注意：$a(\lambda)\ne a(\infty)$ 时 $\operatorname{supp}(a-a(\infty))$ 含 $\lambda$ 的右邻域，那里的小性依赖 (17) 选出有界解；下面的要点 B 只在 $\operatorname{supp}a'$ 上估计，不需要这一步。

**要点 B**（一条更短的路线；B1–B3 在此写全，B4 未证）。设 $a\in\mathcal A$，$\operatorname{supp}a'\subseteq[s_1,s_2]\subset(\lambda,\infty)$。
- **B1**。令 $X:=(1-P_-)aP_-$。如命题 3(c) 的证明，$[a,P_-]=X-X^{*}$；$X^{*}X^{*}=P_-a(1-P_-)P_-a(1-P_-)=0$，故 $\|[a,P_-]\|_{\mathcal L^{2}}^{2}=2\|X^{*}\|_{\mathcal L^{2}}^{2}=2\sum_{\mu\ge0}\|P_-a\xi_\mu\|^{2}$（Hilbert–Schmidt 范数在本征基上计算）。
- **B2**。由 `A-MULT-BOUNDED` 引理 1，$a\xi_\mu\in\mathrm{Dom}(W)$ 且 $[W,a]\xi_\mu=(pa')'\xi_\mu+2pa'\xi_\mu'$，支于 $[s_1,s_2]$。对 $\nu<0\le\mu$，自伴性给 $(\nu-\mu)\langle\xi_\nu,a\xi_\mu\rangle=\langle\xi_\nu,[W,a]\xi_\mu\rangle$。记 $d:=\min\{|\nu|:\nu\in\mathrm{Sp}\,W,\ \nu<0\}>0$，则 $\|P_-a\xi_\mu\|\le(\mu+d)^{-1}\|[W,a]\xi_\mu\|$。
- **B3**（局部能量估计）。取 $\lambda<s_1'<s_1$、$s_2<s_2'$ 与 $\eta\in C_c^{\infty}((s_1',s_2'))$，$0\le\eta\le1$，$\eta=1$ 于 $[s_1,s_2]$；令 $\mu_*:=1+\max_{[s_1',s_2']}q$，$\Lambda:=\max(p\eta'^{2})$。设 $W\xi=\mu\xi$，$\|\xi\|=1$，$\mu\ge\mu_*$。$\xi\in D_{\max}$，而 $p>0$ 于 $[s_1',s_2']$，故 $\xi$、$\xi'$ 在其上绝对连续，且 $(p\xi')'=(\mu-q)\xi$ 几乎处处成立；乘以 $\eta^{2}\bar\xi$ 分部积分（$\eta$ 在两端为 $0$），取实部：
$$\int p\eta^{2}|\xi'|^{2}+\int(\mu-q)\eta^{2}|\xi|^{2}=-2\,\mathrm{Re}\int p\eta\eta'\xi'\bar\xi\le\frac12\int p\eta^{2}|\xi'|^{2}+2\Lambda .$$
  左边第二项非负（$\mu-q\ge1$ 于 $\operatorname{supp}\eta$），故 $\int_{s_1}^{s_2}|\xi'|^{2}\le4\Lambda/\min_{[s_1,s_2]}p$，$\int_{s_1}^{s_2}|\xi|^{2}\le2\Lambda$，从而 $\|[W,a]\xi_\mu\|\le C_a$，$C_a$ 与 $\mu\ge\mu_*$ 无关。
- **B4**（未证）。$\sum_{\mu\in\mathrm{Sp}\,W,\ \mu>0}\mu^{-2}<\infty$。它可由「$W$ 的预解式是 Hilbert–Schmidt 算子」推出（$\|(W-i)^{-1}\|_{\mathcal L^{2}}^{2}=\sum_\mu(1+\mu^{2})^{-1}$）；后者是两端极限圆、边界条件分离时的经典事实：Green 核 $G(x,y)=u(\min\{x,y\})\,v(\max\{x,y\})/\mathrm{Wr}(u,v)$（$\mathrm{Wr}(u,v):=p(uv'-u'v)$ 是常数），$u$、$v$ 是方程 $(pw')'+qw=iw$ 的非零解，分别满足 (17) 与 (18)；两端都是极限圆意味着这个方程的每个解都属于 $\mathcal H_+$，故 $u,v\in\mathcal H_+$，故 $G\in L^{2}((\lambda,\infty)^{2})$。这一步须在语料内写出（或另建缺口）。

B1–B4 合起来：$\|[a,P_-]\|_{\mathcal L^{2}}^{2}\le2\,N_+(\mu_*)\,\|a\|_\infty^{2}+2C_a^{2}\sum_{\mu\ge\mu_*}\mu^{-2}<\infty$。

## 6. 后果（数学）

**(1) E2 交付什么。** 压缩算子系统在「无穷远处」不退化为一点：无条件地，$\Theta$ 是等距，$\overline{\Theta(\mathcal A_{\mathbb C})}$ 作为 Banach 空间等距于 $C([\lambda,+\infty])$（推论 2(ii)），$\bar\Theta$ 在自伴元上保序且反射序（命题 3(d)）；$[\lambda,+\infty]$ 的每一点都是 $\mathcal C$ 的特征标（命题 3(b)）。若缺口成立，$\mathcal C$ 恰为 $C([\lambda,+\infty])$。所以，若 E2 另得到压缩换位子 $P_-[\,|W|^{1/2},a]P_-$ 的有界性（`A-COMPRESSION-REDUCTION` 定理 A 把 E2 的代数半边归约到的那条），所得三元组携带的拓扑正是 $[\lambda,+\infty]$，而不是一个点。度量（Connes 距离）是另一回事，见 (2)。

**(2) `UNVER-LIPSCHITZ-COMPARISON`。** 该缺口的 `note` 给出的「默认判否」理由是「$P_-$ 杀高频，而 $\mathrm{Lip}$ 是高频量」，反例方向是「过渡中心放在所有已算态都没有质量的地方」。两条都不成立：由引理 1.3，$\mathcal H^{<0}$ 在每个 $x_0$ 处都含任意高频率、定位于 $x_0$ 的向量；「已算态在那里没有质量」是有限截断的性质，不是 $\mathcal H^{<0}$ 的性质。与主符号论证（Liouville 图像中 $[T,\tilde a]$ 的主符号模 $\ge|\tilde a'|$）合起来，波包启发 $L(a)\ge\mathrm{Lip}_y(\tilde a)$。**默认预期应改为「成立」**；本文件不证它，状态仍为 `OPEN`。

**(3) 表 M1 中的 3.88。** `route-a/legacy/attempts/uv/compression-triple.md` 表 M1 的末列 $\mathrm{Lip}/L$ 由 $0.72$ 升到 $3.88$，来自只用 $19$ 个态的截断：窄过渡上的 $L$ 被截断压低。出处与数字：`history/audit_thirty-sources/revision/verification-report.md` §2.4 记审计员用 $352$ 个态、在可分辨的宽度上得比值 $0.72$–$0.99$。复算：`route-a/legacy/attempts/uv/compression-triple--m1-recheck.py`（`NUM`，§7 的截断模型，$X=10$ 与 $X=40$）：计入 $\tau\le316$ 的全部负谱态，在这些态能分辨的宽度 $w\ge0.25$ 上 $\mathrm{Lip}/L=0.71$–$0.99$；只用前 $19$ 个态时同一族在 $w=0.10$ 处升到 $3.5$–$3.7$。

**(4) 本征向量态的描述仍然有效，但只描述本征向量态。** `A-COMPRESSION-CESARO-STATES` 的定理 B 与推论 B.2 是关于 $\omega_\mu$ 的陈述，本文件不改动它们的内容与状态；它们不描述 $\mathcal S$ 的 Calkin 像（§4.3）。

## 7. 数值示意（`NUM`，非承重）

脚本 `route-a/legacy/attempts/uv/compression-calkin-faithful--wavepacket.py`，输出 `route-a/legacy/attempts/uv/compression-calkin-faithful--wavepacket.out.txt`。复跑：`python3 route-a/legacy/attempts/uv/compression-calkin-faithful--wavepacket.py`（约 $10$ 秒，numpy 与 scipy）。

**模型**。截断模型：$W$ 放在有界区间 $(\lambda,X)$ 上，$\lambda=\sqrt2$，$X=10$；变量 $x=\lambda\cosh y$，$y$ 上取均匀的单元中心网格（$N=4000$、$8000$），按二次型 $\int p|\xi'|^{2}dx=\int\lambda\sinh y\,|\xi_y|^{2}dy$ 做有限体积离散；$x=\lambda$ 处面通量系数为 $0$，自动取有界解（对应 (17)）；$x=X$ 处取 Dirichlet 条件（不是 (18)）。检验函数 $a$ 与 `route-a/legacy/attempts/uv/compression-triple.md` 表 C1 相同（$x\le2$ 取 $0$，$x\ge4$ 取 $1$，中间 $C^{\infty}$ 过渡），$b=a-a(\infty)=a-1$，$\sup|b|=1$。负本征值按离 $0$ 由近到远每 $40$ 个一窗（取 $-2\times10^{5}<\mu<0$，共 $8$ 窗）。

**结果**（$N=4000$。$N=8000$ 上块范数、块中本征值个数、对角元平均与此一致到表中位数；两套网格的本征值相对差 $\le0.6\%$；末列在两套网格上都在 $10^{-10}$ 到 $1.2\times10^{-7}$ 之间）：

| 窗 | $\mu$ 的范围 | $\|\Pi b\Pi\|$ | 块中 $<-\frac12$ 的本征值个数 | 对角元平均 | 波包在 $x>2$ 上的质量 |
| --- | --- | --- | --- | --- | --- |
| 1 | $[-5.04\times10^{3},\,-43.5]$ | $1.000000$ | $25$ | $-0.616$ | $1.2\times10^{-9}$ |
| 2 | $[-1.49\times10^{4},\,-5.23\times10^{3}]$ | $1.000000$ | $22$ | $-0.548$ | $9.1\times10^{-9}$ |
| 4 | $[-4.81\times10^{4},\,-2.97\times10^{4}]$ | $1.000000$ | $21$ | $-0.528$ | $7.6\times10^{-8}$ |
| 8 | $[-1.68\times10^{5},\,-1.32\times10^{5}]$ | $1.000000$ | $21$ | $-0.522$ | $7.9\times10^{-9}$ |

- 每个窗口的块范数等于 $\sup|b|=1$（到舍入误差：块的最低本征值与 $-1$ 相差 $\le1.2\times10^{-15}$），不随窗口下移而衰减；块中 $<-\frac12$ 的本征值个数稳定在 $21$，约为 $40$ 乘以 $\{b<-\frac12\}=\{x<3\}$ 所占的 $y$-长度比例 $\mathrm{arccosh}(3/\lambda)/Y=0.524$。
- 同一窗口的对角元（本征向量态）的平均从 $-0.616$ 变到 $-0.522$，趋于均匀 $y$-测度下的平均 $\bar b_Y=\frac1Y\int_0^{Y}b(\lambda\cosh y)\,dy=-0.520$（$Y=\mathrm{arccosh}(X/\lambda)$）：对角元看不到 $\sup|b|=1$。
- 收敛：前三个本征值在 $N=4000,8000,16000$ 上的相邻差之比为 $4.0005$（二阶格式）；两套网格的块范数之差 $\le9\times10^{-16}$，对角元平均之差 $\le2\times10^{-5}$。

**读法与限度**。截断模型的非负谱只有有限个本征值，$1-P_-$ 在那里是有限秩的，所以「$P_-bP_-$ 不紧」在截断模型里本身是平凡的；这里示意的是机制：谱窗口内许多本征向量的相干叠加定位成波包，看到的是 $b$ 的逐点值，对角元只看到平均值。截断模型的对角元趋于 $\bar b_Y$ 而不是 $0$，**不复现**真算子本征向量态的 $1/\log$ 衰减（推论 B.2 的对象）。这组数不进入任何 `THM` 结论。

## 9. 关于 RH

本文件不产生任何关于 RH 的结论。E2 与零点之间没有通路（`A-JORDAN-DECOUPLED`）；这里的一切只关于 $W'^{sa}_+$ 的谱投影与乘法算子，不引用零点、$\zeta$ 的解析性质或 Weil 正性。
