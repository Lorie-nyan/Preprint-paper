---
rev: 10
route: A
area: uv
records: [A-HALFPOWER-COMMUTATOR, A-MULT-BOUNDED, A-MULT-NOT-SYMMETRIC, BLOCKED-A-MULT-SYMMETRIC, CM22-PROLATE-AMPLITUDE-LAW, UNVER-LIT-UNIFORM-ASYMPTOTICS, UNVER-LIT-WEYL-CONSTANT]
supersedes: []
outcome: PARTIAL
summary: 乘法算子在 CM22 的内积下有界（`A-MULT-BOUNDED`，软证明，不用渐近），半幂换位子的界（`A-HALFPOWER-COMMUTATOR`）；但有界不是缺的那一条：乘法在该内积下不对称（`A-MULT-NOT-SYMMETRIC`），以「乘法有界」为所缺公理的读法判否（`BLOCKED-A-MULT-SYMMETRIC`）；prolate 振幅律 `CM22-PROLATE-AMPLITUDE-LAW` 的文献输入改由按内容命名的缺口承接。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：T1 有界、T2 有界且紧的内点椭圆估计／插值软证明；实乘法不对称与使负谱 Dirac 斜自伴的内积唯一性；搬运代数后半幂换位子的精确 Wronskian 矩阵元；prolate 振幅与椭圆积分闭式、态密度及两项 Weyl 计数 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# `E2` · 命题 E 两项的有界性：软证明成立，且不需要任何渐近

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-HALFPOWER-COMMUTATOR` `THM`
> - `A-MULT-BOUNDED` `THM`
> - `A-MULT-NOT-SYMMETRIC` `THM`
> - `BLOCKED-A-MULT-SYMMETRIC` `WARN`
> - `CM22-PROLATE-AMPLITUDE-LAW` `THM-COND`；前提 `UNVER-PROLATE-UNIFORM-ASYMPTOTICS` `OPEN`
> - `UNVER-LIT-UNIFORM-ASYMPTOTICS` `RETIRED` → `UNVER-PROLATE-UNIFORM-ASYMPTOTICS`
> - `UNVER-LIT-WEYL-CONSTANT` `RETIRED` → `UNVER-PROLATE-WEYL-CONSTANT`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `CM22-DIRAC-NOT-SKEW` `WARN`；角色由 `CM22-DIRAC-NORMAL` 接替
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §8 表中 $\lVert[\lvert W\rvert^{1/2},a]\rVert_2$ 一行：「同一脚本跑到 $N=28$ 得 $3.1996$，末尾增量 $0.008$」不可复现：按表中的本征函数集，$N=28$ 处为 $2.9966$、增量 $0.0034$；把最低本征值 $\mu_1$ 也计入时，$N=27$ 处为 $3.1997$，$N=28$ 处为 $3.2019$，增量 $0.0022$。这是两个不同的截断序列（`route-a/legacy/attempts/uv/multiplication-boundedness--commutator-scan.py`）；两者的增量都从 $N\ge5$ 起单调下降，与有界性相容（`A-HALFPOWER-COMMUTATOR`）。
> - §11「没有核对任何一手文献」一条，及 H4、DEP 所引的登记项：所引的是 CM22 命题 4.3 证明末的内积句。它已按出版版 PDF 第 6 页的 500 dpi 页面图像逐字核对（`CM22-P4.3` 的 `src`；`sources/audit_thirty/literature-ledger/cm22.jsonl#Q-A03`；读的是页面图像，不是纸本）。§11 设想的后备读法——内积若不是 CM22 的，就在 $L^2$ 内积下读——不存在：$\widetilde\xi_\mu\notin L^2(dx)$，在 $L^2(dx)\oplus L^2(dx)$ 中 $\not D_w$ 对 $\nu\ne0$ 没有本征向量，这一读法对 CM22 不可能（`CM22-DARBOUX-NOT-L2`；`CM22-DIRAC-NOT-SKEW` `WARN` 已撤回）。定理 B、B′ 的结论——实函数的乘法不对称、使 $\not D_w$ 斜自伴的内积唯一——在 CM22 的内积下成立（`A-MULT-NOT-SYMMETRIC`）。
> - §5 定理 B 证明末所引的 $\mathrm{Im}\,w_z$ 公式，及 C3、§5「后果」中与 `CM22-DIRAC-NOT-SKEW` 的「逐字同构」：$\mathrm{Im}\,w_z=\mathrm{Im}(z)[u_1,u_2]/(p^{1/2}|u|^{2})$ 是由 $w_z=\nabla u/u$、$u=u_1+zu_2$ 直接算出的逐点恒等式（`route-a/legacy/attempts/uv/eigenvector-collision-refuted.md` 注 B.3），与 Hilbert 空间无关；`CM22-DIRAC-NOT-SKEW` 撤回的是它关于 CM22 算子的推论，不是这条公式。所说的「逐字同构」是与 $L^2(dx)\oplus L^2(dx)$ 中的形式伴随作类比：那里 $\not D_w$ 形式斜对称当且仅当 $z\in\mathbb R$，那不是 CM22 的空间。
> - C4、§6 标题与观察 C.0、§13 NEXT 中的「E2 的第一步」：E2 需要的是压缩版 $P_-[\,|W|^{1/2},a]P_-$ 有界（`A-COMPRESSION-REDUCTION` 定理 A）；$[\,|W|^{1/2},a]$ 有界只是它的充分条件，E2 并不要求它（`A-HALFPOWER-COMMUTATOR` 的观察 C.0）。§13 NEXT 所说的 C-3 已执行，压缩不平凡（`A-C3-PASSES`）。
> - §5 定理 B 的通式（$\langle a\,\xi'_\mu,\xi'_\nu\rangle_\sim-\langle\xi'_\mu,a\,\xi'_\nu\rangle_\sim$ 的显示式）：通式的符号写反了。按证明中的展开（内积对第一个变元线性，见 $\langle m\xi'_\mu,\xi_\nu\rangle-\overline{\langle m\xi'_\nu,\xi_\mu\rangle}$ 一式），两处 $\int a'[\xi_\mu,\xi_\nu]$ 相消后剩下 $\mathrm{sgn}(\mu)\cdot\big(-\int m\,2i\,\mathrm{Im}(w)\,\xi_\mu\xi_\nu\big)$，代入 $\mathrm{Im}\,w_z$ 得 $\langle a\xi'_\mu,\xi'_\nu\rangle_\sim-\langle\xi'_\mu,a\xi'_\nu\rangle_\sim=-2i\,\mathrm{sgn}(\mu)\mathrm{Im}(z)[u_1,u_2]\int_\lambda^\infty a'\xi_\mu\xi_\nu|u|^{-2}dx$。紧随其后的特例（$\mathrm{Im}\langle ae_\mu,e_\mu\rangle_\sim$ 的公式）与 C3 中的同一式符号正确，与改正后的通式一致；「$a'\ge0$ 时严格非零」「对称 $\iff z\in\mathbb R$」不受影响。另：通式只对同号的 $\mu,\nu$ 成立；证明中「异号时两边各自为零或同理」不对，异号时左端是实数，一般不为零，右端是纯虚数。`A-MULT-NOT-SYMMETRIC` 只对 $\mu,\nu<0$ 陈述。
> - §5 定理 B′（陈述、证明与其后「不存在…的内积」一句）：证明用到陈述中没有列出的一个前提：诸 $\pm i|\mu|^{1/2}$（$\mu<0$）两两相异，即 `A-NO-COLLISION-NO-JORDAN` (i)（由 $\mathrm{Sp}\,W'^{sa}_+$ 单）；没有它，斜自伴只给出不同本征值的本征空间正交。陈述中「$\widetilde{\mathcal H}_+$ 上的内积被唯一确定」应读作冒号后的精确形式：定死的只是 $\mathrm{span}\{\xi'_\mu\}_{\mu<0}$ 上的内积。由定理 B′ 与定理 B 推出「不存在使 $\not D_w$ 斜自伴且 $\mathcal A$ 对称作用的内积」时，还要求 $\mathcal K^-$ 约化 $\not D_w$（与 $\mu\ge0$ 的块正交）；否则 $\langle a\xi'_\mu,\xi'_\nu\rangle_\sim$ 含 $\mathcal K^-$ 与其余块之间的交叉项，不被定理 B′ 定死。CM22 的内积满足这两条（`CM22-DIRAC-NORMAL`），定理 B 在它之下成立。
> - §6 观察 C.0（「$\iff$」及其括注）、§5 三选一表 (iii) 行与 C4 中的「$[\not D,\pi(a)]$ 有界 $\iff$ $[\,|W|^{1/2},a]$ 有界」：这一「$\iff$」只证了一个方向。在酉模型中 $[\not D_w,\pi(a)]$ 的两个非对角块分别是 $[\mathrm{sgn}(W)|W|^{1/2},a]$（右上）与 $[\,|W|^{1/2},a]$（左下），它有界当且仅当两块都有界：「$\Rightarrow$」成立，「$\Leftarrow$」还需 $[\mathrm{sgn}(W)|W|^{1/2},a]$ 有界，未证。括注的理由（$\mathrm{sgn}(W)$ 在 $\mathcal K^-$ 上是 $-1$）只对压缩到 $\mathcal K^-$ 的算子成立，因为 $a$ 不保持 $\mathcal K^-$。E2 需要的是压缩版：$\|[\not D^-,\pi_-(a)]\|=\|P_-[\,|W|^{1/2},a]P_-\|$（`A-COMPRESSION-REDUCTION`），$[\,|W|^{1/2},a]$ 有界是它的充分条件，是否必要未证（`A-HALFPOWER-COMMUTATOR`）。
> - C4「元的界……并指出它是临界的（推论 C.2）」与 §6 推论 C.2（「$\asymp$」与「恰好在临界线上」）：推论 C.1 只给矩阵元的上界 $O((\log|\nu|\log|\mu|)^{-1/2})$，没有下界，所以推论 C.2 证得的是近对角部分 $\lesssim\log|\nu|\cdot(\log|\nu|)^{-1}=O(1)$，不是 $\asymp$。「临界」是对 Schur 检验的启发式读法：它说明近对角部分不会导致无界、有界与否取决于离对角线的衰减，不说明 Schur 检验在此恰好失效。推论 C.1、C.2 经振幅律（定理 D3–D5），状态是 `A-HALFPOWER-COMMUTATOR-COR` `THM-COND`。
> - §7 推论 D1.1 中「与 `CM22-T51-LOGTERM` 定位的同一处奇性」：`CM22-T51-LOGTERM` 只转录 CM22 定理 5.1 第三项的系数 $-\frac1{2\pi}$；把 $\log E$ 项定位于 $y\to0$ 的 Bessel 型奇点、判为 naive-WKB 赝迹的是 `S-THIRD-TERM-LANGER-NUM`，只有数值支持（`NUM`）。现行写法见 `CM22-PROLATE-AMPLITUDE-LAW` 的推论 D1.1。
> - §7 定理 D5「$\dfrac{dN}{d\tau}=\dfrac{\tau\,J(\mu)}{\pi}\big(1+o(1)\big)$，即 $N(\tau)=\dfrac1\pi\displaystyle\int_0^\tau tJ(-t^2)\,dt+O(1)$」：「即」的方向应反过来：证明（相位积分 $\int\Omega\,dy$ 每增加 $\pi$ 出现一个本征值，$\partial_\tau\int\Omega\,dy=\tau J$）给出的是 $N(\tau)=\frac1\pi\int_0^\tau tJ(-t^2)\,dt+O(1)$，由它推出密度 $\frac{dN}{d\tau}=\frac{\tau J(\mu)}\pi(1+o(1))$（在单位区间上计数的意义下）；由密度推不出 $O(1)$。推论 C.2 只用密度，不受影响。记录见 `CM22-PROLATE-AMPLITUDE-LAW`。

**GOAL** `E2`（`CM22-GAP-TRUNC`）。执行 `route-a/legacy/attempts/uv/eigenvector-collision-refuted.md` §9 NEXT 第 1 条：
**证明或否证命题 E（`A-MULT-TRANSPORT` `THM`）两项的有界性**，取 $a\in C^\infty(\lambda,\infty)$、$a'$ 紧支于 $(\lambda,\infty)$ 内部。

**遵守**：`ANTI-DIRECT-RHHARD`（不触碰正性、$\mu_\lambda\to0$、$k_\lambda\approx\xi_\lambda$）；`RULE-STATUS-PROP`（§10 给非 `THM` 输入清单）；
`SPEC-TWO`（§7 推论 D6 出现的 $\lambda^2=2$ 只作**归一化的解释**，不作论证输入）；`CvS25-ZETA-WARN`（本文不引用任何关于零点位置的知识）。

---

## CLAIM（终稿；§0 的初稿保留在下方方框里，因为它漏掉了本文最重要的一条）

- **C1（主结论，正面）** `THM`：$T_1:=|W|^{-1/2}a|W|^{1/2}$ 与 $T_2:=|W|^{-1/2}(p^{1/2}a')(\nabla-w)|W|^{-1/2}$ 在 $\mathcal H_+=L^2((\lambda,\infty),dx)$ 上**有界**（$T_2$ 且**紧**）。
  故 $M_a$ 在 $\widetilde{\mathcal H}_+$ 上有唯一的有界延拓，换位子亦有界。
  **「E2 第一步」按其字面提法的答案是：有界。E2 不因此判否。**
- **C2（方法论，且是对语料的一处更正）**：C1 的证明**不使用任何渐近**。它只用 (i) $a$ 在**两个端点附近都是常数**（故保持边界条件）与 (ii) 内点椭圆估计 ＋ 复插值。
  $\infty$ 处的 LCO 端点根本不进入论证。⟹ 跨方向审计 §8 把「Plancherel–Rotach 渐近」列为 E2 第一步的先决条件，**对 E2 不成立**（对 B1.4(ii) 仍成立）；
  「一件事，两张卡片」应改为「一件事，一张卡片」。见 §12.1。
- **C3（⛔ 判否，本文最重要的一条，而初稿没有预见它）** `THM`：**有界性不是缺的那一条。**
  在 CM22 自己的内积下，实函数的**乘法在 $\widetilde{\mathcal H}_+$ 上不对称**，差额显式：
  $$\mathrm{Im}\,\langle a\,e_\mu,e_\mu\rangle_\sim=-\frac{\mathrm{sgn}(\mu)\,\mathrm{Im}(z)\,[u_1,u_2]}{|\mu|}\int_\lambda^\infty\frac{a'\,\xi_\mu^2}{|u|^2}\,dx\ \ne 0\quad(a'\ge0,\ a'\not\equiv0),$$
  且**对称 $\iff z\in\mathbb R$**——正是 CM22 引理 4.2 排除的情形。又（定理 B′）使 $\not D_w$ 斜自伴的内积**唯一**，故这不可由换内积绕开。
  ⟹ **CM22 §6A 的字面读法（「$2\not D$ 连同光滑函数的乘法作用」）不给出谱三元组，判否。**
  ★ 这与 `CM22-DIRAC-NOT-SKEW` 的二分**逐字同构**（那里「斜自伴 $\iff z\in\mathbb R$」），是 `C98-JORDAN-THREE-FATES`(c)「CM22 的代价由代数付」的精确形式：
  **同一个 $\mathrm{Im}(z)$ 挡路两次，一次在算子侧（换内积解决了），一次在代数侧（换内积解决不了）。**
- **C4（E2 第一步的正确形式，第五次改写）**：唯一存活的读法是把 $\mathcal A$ 经 $\Phi$ **搬运**（$\pi(a)=a\oplus\Phi^{-1}a\Phi$）；
  此时 $[\not D,\pi(a)]$ 有界 $\iff$ $[\,|W|^{1/2},a]$ 有界——**比 C1 强一整阶，未证**。
  本文给出恒等式（定理 C）$\big[|W|^{1/2},a\big]_{\nu\mu}=\dfrac{1}{\tau_\nu+\tau_\mu}\displaystyle\int_\lambda^\infty a'\,[\xi_\mu,\xi_\nu]\,dx$（$\mu,\nu<0$）、
  元的界 $O\big((\log|\nu|\log|\mu|)^{-1/2}\big)$，并指出它是**临界的**（推论 C.2）。数值上范数稳定于 $\approx3.2$（`NUM`）。
- **C5（副产品，独立于 C1–C4）** `THM`：注 E.2 中标为「未证」的 WKB 启发式 $C_\mu^2\sim|\mu|^{1/2}/\log|\mu|$ **为真，且有闭式与常数**：
  $$\alpha_\mu^2=\frac{2}{K\,J(\mu)}(1+o(1)),\qquad J(\mu)=\frac{\mathbf K(k)}{\sqrt{|\mu|+c^2}},\ k=\sqrt{\frac{|\mu|}{|\mu|+c^2}}\ \ (\text{精确}),$$
  即 $\alpha_\mu^2=\dfrac{4|\mu|^{1/2}}{K\log|\mu|}(1+o(1))$。推论：**紧集上 $|\xi_\mu|\asymp(\log|\mu|)^{-1/2}$，随 $|\mu|$ 衰减**；
  态密度 $\dfrac{dN}{d\tau}=\dfrac{\tau J(\mu)}{\pi}(1+o(1))$。**两者由同一个 $J$ 控制、互为倒数**，故 Schur 和的近对角部分与 $J$ 无关——这是 C4 的「临界」二字的内容。
- **C6（副产品）** `THM`：由 C5 独立复现 `CM22-T5.1` 的前两项，并给出一般 $\lambda$ 的形式
  $N(E)=\frac E{2\pi}\big(\log\frac E{2\pi}-1+\log\frac2{\lambda^2}\big)+O(1)$；$\lambda^2=2$ 时括号恰为 Riemann 的前两项。
  ⚠️ 遵 `SPEC-TWO`：这只**解释** $\lambda=\sqrt2$ 这一归一化的来源，不作论证输入。

> **初稿的 CLAIM（推导前写下，原样保留）**：*C1 主结论预期为正（有界）；C2 方法论更正；C3 注 E.2 的启发式可证并有闭式；C4 复现 CM22-T5.1。*
> ⛔ **它漏掉了终稿的 C3（不对称 ⟹ 字面读法判否），而那一条才是本文件的主要产出。**
> ★ **病根可一句话说清**：初稿把「E2 第一步」当成了**它被写下的那个形式**（有界性），而没有回头问**那个形式是否穷尽了该步要办的事**。
> 谱三元组的公理表上有四条，语料的 NEXT 只点名了其中一条（有界），另一条（$*$-表示）从未被任何一份记录写下。
> **这与 `theorem_sixteen`／`theorem_one` 是同一族缺陷的第三种形态**：不是把旁注当承重前提（`theorem_sixteen`），也不是把内部障碍当先决条件（§12.1），而是**把一条必要条件当成了全部条件**。

## HYP

- **H1** `CM22-WPRIME-PLUS` `THM`：$W'^{sa}_+$ 是 $W\xi=(p\xi')'+q\xi$（$p=x^2-\lambda^2$、$q=(2\pi\lambda)^2x^2$）
  在 $(\lambda,\infty)$ 上带边界条件 (17)(18) 的自伴延拓，$\mathcal H_+=L^2((\lambda,\infty),dx)$。以下简记 $W$。
- **H2** `CM22-L1.1` `THM`：$\lambda$ 处 LCNO、$\infty$ 处 LCO；`CM22-T1.6` `THM`：谱离散、单。
- **H3** `A-MULT-TRANSPORT` `THM`（命题 E）：$\Phi M_a\Phi^{-1}=\mathrm{sgn}(W)T_1\mathrm{sgn}(W)+\mathrm{sgn}(W)T_2$，
  在 $\mathrm{span}\{\xi_\mu:\mu\ne0\}$ 上；$\Phi=\mathrm{sgn}(W)|W|^{-1/2}(\nabla+w)$，$\Phi^{-1}=(\nabla-w)|W|^{-1/2}$。
- **H4** `CM22-P4.3` `THM`（含 2026-09-12 补入的内积句，`theorem_thirty_eight`）：$w=w_z$，$z\notin\mathbb R$，$u$ 无零点，
  故 $w=\nabla u/u$ 在 $(\lambda,\infty)$ 的每个紧子区间上光滑有界。
- **H5**（本文使用的标准工具，不登记为新假设）：正自伴算子的定义域标度的复插值
  $[\mathcal H^0,\mathcal H^1]_{1/2}=\mathcal H^{1/2}$；Olver 型一致渐近（仅用于 §6 的 C3／C4，不用于 C1）。

## DEP

`CM22-WPRIME-PLUS`、`CM22-L1.1`、`CM22-T1.6`、`CM22-P4.3`、`CM22-T5.1`、`CM22-COMMUTE`、
`A-MULT-TRANSPORT`、`CM22-DIRAC-NORMAL`、`A-NEGATIVE-SUBSPACE-REDUCES`、`A-SUMMABILITY-ONEPLUS`、
`CM22-NUM-ZERO-NOT-EIGENVALUE`（**只在讨论 $\ker W$ 时提及，不承重**——见 §2.3）、
`CM22-GAP-TRUNC`；登记项 `theorem_thirty_eight`。

---

## 0. 记号

$\lambda>0$；$p(x)=x^2-\lambda^2$，$q(x)=K^2x^2$，$K:=2\pi\lambda$，$c:=K\lambda=2\pi\lambda^2$。
$\mathcal H:=\mathcal H_+=L^2((\lambda,\infty),dx)$，$W:=W'^{sa}_+$，$W\xi=(p\xi')'+q\xi$，
边界条件 (17)（$\lambda$ 处，取正则解）与 (18)（$\infty$ 处，$[\xi,\theta]_\infty=0$，$\theta=\sin(Kx)/x$）。
Lagrange 括号 $[f,g]:=p(fg'-gf')$。谱 $\{\mu_n\}$ 离散、单（H2），本征函数 $\{\xi_\mu\}$ 是 $\mathcal H$ 的标准正交基。

$\nabla:=p^{1/4}\partial_xp^{1/4}$，$A:=\nabla-w$，$B:=\nabla+w$，$BA=W$。

**检验函数类** $\mathcal A:=\{a\in C^\infty([\lambda,\infty))\ \text{实值}:\ a'\ \text{紧支于}\ (\lambda,\infty)\}$。
等价刻画：$a\in\mathcal A$ $\iff$ 存在 $\lambda<\alpha_0<\beta_0<\infty$ 与常数 $c_1,c_2$ 使
$$a\equiv c_1\ \text{于}\ (\lambda,\alpha_0],\qquad a\equiv c_2\ \text{于}\ [\beta_0,\infty).$$
$\mathcal A$ 是 $*$-代数，其一致闭包是 $[\lambda,\infty]$（两点紧化）上的连续函数代数。这正是 `A-MULT-TRANSPORT` 的 `hyp` 所取的类。

**定义域标度**：设 $\mathcal H_{\ne0}:=(\ker W)^\perp$，$P_{\ne0}$ 为其正交投影，$\epsilon:=\min\{|\mu|:\mu\in\mathrm{Sp}\,W,\ \mu\ne0\}>0$（谱离散）。
在 $\mathcal H_{\ne0}$ 上 $|W|\ge\epsilon$，记 $\mathcal H^s:=\mathrm{Dom}(|W|^{s})\subseteq\mathcal H_{\ne0}$（$s\ge0$），赋范 $\||W|^s\cdot\|$。

## 1. 要判定的究竟是什么

由 H3（命题 E），去掉酉因子 $\mathrm{sgn}(W)$ 后，$\Phi M_a\Phi^{-1}$ 的两项是
$$\boxed{\,T_1:=|W|^{-1/2}\,a\,|W|^{1/2},\qquad T_2:=|W|^{-1/2}\,m\,A\,|W|^{-1/2}\,},\qquad m:=p^{1/2}a'\in C_c^\infty((\lambda,\infty)).$$
在标准正交基 $\{\xi_\mu\}$ 中
$$(T_1)_{\nu\mu}=\Big(\tfrac{|\mu|}{|\nu|}\Big)^{1/2}\langle\xi_\nu,a\xi_\mu\rangle,\qquad
(T_2)_{\nu\mu}=|\nu|^{-1/2}|\mu|^{-1/2}\langle\xi_\nu,\,m\,\xi'_\mu\rangle,\quad \xi'_\mu=A\xi_\mu .$$

> 注 E.2 说「$\infty$ 处的 LCO 端点承载本征函数的 $L^2$ 质量……朴素的半经典阶数计数不能直接用」，
> 跨方向审计 §8 据此把「Plancherel–Rotach 渐近」列为先决条件。
> 但对 $a\in\mathcal A$，**$a$ 在 $\infty$ 的一整个邻域上是常数**，而常数与一切算子交换。
> 本文 §2–§4 的证明因此从不看 $\infty$ 处的渐近；$a$ 的全部内容住在一个紧集里。
> §6 会把注 E.2 那条启发式**证出来**（它是真的），但 §3、§4 **不用它**。

## 2. 三条预备

### 2.1 引理 1（$\mathcal A$ 保持自伴定义域）`THM`

> **引理 1.** 对 $a\in\mathcal A$：$a\,\mathrm{Dom}(W)\subseteq\mathrm{Dom}(W)$，且存在 $C_a<\infty$ 使
> $$\|W(a\xi)\|\le C_a(\|W\xi\|+\|\xi\|),\qquad \xi\in\mathrm{Dom}(W).$$

*证明.* 三步。

**(i) 边界条件被保持。** $\mathrm{Dom}(W)=\{\xi\in\mathcal H:\ \xi,p\xi'\in AC_{loc},\ W\xi\in\mathcal H,\ [\xi,\theta_\lambda]_\lambda=0,\ [\xi,\theta]_\infty=0\}$
（LCNO＋LCO，亏指数 $(2,2)$，两个分离边界条件，H2）。由 $\mathcal A$ 的刻画，$a\xi=c_1\xi$ 于 $(\lambda,\alpha_0]$、$a\xi=c_2\xi$ 于 $[\beta_0,\infty)$；
两个边界条件都是关于 $(\xi,p\xi')$ 端点极限的**齐次线性**条件，故 $[a\xi,\theta_\lambda]_\lambda=c_1[\xi,\theta_\lambda]_\lambda=0$，
$[a\xi,\theta]_\infty=c_2[\xi,\theta]_\infty=0$。$\square$(i)

**(ii) 内点椭圆估计。** 设 $\chi\in C_c^\infty((\lambda,\infty))$，$0\le\chi\le1$。则对 $\xi\in\mathrm{Dom}(W_{\max})$
$$\|\chi\xi'\|^2\ \le\ \tfrac{2}{p_{\min}}\big(\|W\xi\|\,\|\xi\|+C_\chi\|\xi\|^2\big),\qquad p_{\min}:=\min_{\mathrm{supp}\chi}p>0 .$$
*证.* 分部（边界项因紧支而消失），并用 $(p\xi')'=W\xi-q\xi$：
$$\int\chi^2p|\xi'|^2=-\int\chi^2\overline\xi\,(W\xi-q\xi)-\int(\chi^2)'p\,\overline\xi\,\xi' .$$
第一项 $\le\|W\xi\|\|\xi\|+\big(\sup_{\mathrm{supp}\chi}q\big)\|\xi\|^2$。第二项：取 $\chi$ 使 $|(\chi^2)'|\le2\|\chi'\|_\infty\chi$，由 Cauchy 不等式
$\le\tfrac12\int\chi^2p|\xi'|^2+2\|\chi'\|_\infty^2\big(\sup_{\mathrm{supp}\chi}p\big)\|\xi\|^2$，吸收即得。$\square$(ii)

**(iii) 合并。** $[W,a]=\partial_x\,pa'+pa'\,\partial_x$，故
$$W(a\xi)=a\,W\xi+(pa')'\,\xi+2\,pa'\,\xi' .$$
取 $\chi\equiv1$ 于 $\mathrm{supp}\,a'$，由 (ii)，$\|pa'\xi'\|\le\|pa'\|_\infty\|\chi\xi'\|\lesssim(\|W\xi\|\|\xi\|)^{1/2}+\|\xi\|\le\tfrac12(\|W\xi\|+\|\xi\|)+\|\xi\|$。
于是 $W(a\xi)\in\mathcal H$ 且满足所述界；与 (i) 合并得 $a\xi\in\mathrm{Dom}(W)$。$\blacksquare$

> ★ **这一步就是全部要害，而它之所以成立，靠的恰是 $a\in\mathcal A$ 在两端为常数。**
> 若 $a'$ 不紧支（例如 $a$ 在 $\infty$ 处不趋于常数），(i) 与 (ii) 都会失败，
> 注 E.2 的担心就会真正生效。**所需核对的是检验函数类。**

### 2.2 引理 2（$\mathcal H^{1/2}$ 的内点估计）`THM`

> **引理 2.** 设 $\chi\in C_c^\infty((\lambda,\infty))$。则存在 $C$ 使
> $$\|\chi\zeta'\|\ \le\ C\big(\||W|^{1/2}\zeta\|+\|\zeta\|\big),\qquad \zeta\in\mathcal H^{1/2}.$$

*证明.* 先设 $\zeta\in\mathrm{Dom}(W)$（它是 $\mathcal H^{1/2}$ 的核）。重复引理 1(ii) 的分部，但把第一项写成配对：
$$\Big|\int\chi^2\overline\zeta\,W\zeta\Big|=\big|\langle\,|W|^{1/2}(\chi^2\zeta),\ \mathrm{sgn}(W)|W|^{1/2}\zeta\,\rangle\big|
\le\||W|^{1/2}(\chi^2\zeta)\|\cdot\||W|^{1/2}\zeta\| .$$
$\chi^2\in\mathcal A$（紧支于内部，故在两端恒为 $0$，是常数），于是由**定理 1**（下节，其证明只用引理 1，不用本引理，无循环）
$\||W|^{1/2}(\chi^2\zeta)\|\le C'(\||W|^{1/2}\zeta\|+\|\zeta\|)$。其余各项同引理 1(ii)。稠密性延拓。$\blacksquare$

### 2.3 $\ker W$ 的处理（不引入 `NUM` 输入）

$|W|^{-1/2}$ 在 $\mathcal H_{\ne0}$ 上有界（范数 $\epsilon^{-1/2}$）且**紧**（谱离散、$|\mu_n|\to\infty$）。
命题 E 本来就只在 $\mathrm{span}\{\xi_\mu:\mu\ne0\}$ 上陈述，故以下一律在 $\mathcal H_{\ne0}$ 上工作，$T_i$ 理解为带 $P_{\ne0}$ 的压缩。
由谱的单性（H2），$\dim\ker W\le1$，故这与「在整个 $\mathcal H$ 上」相差至多秩 $2$ 的算子，**不影响任何有界性／紧性结论**。

> ⚠️ 因此本文**不使用** `CM22-NUM-ZERO-NOT-EIGENVALUE`（`NUM`）。语料此前把「$0\notin\mathrm{Sp}$」写成 $\Phi$ 良定的前提；
> 就有界性问题而言它不必要——秩 $\le2$ 的差额吞掉了它。（它对 `CM22-DIRAC-NORMAL` 的「整体正规」仍然必要，那是另一回事。）

## 3. 定理 A：$T_1$ 有界 `THM`

> **定理 A.** 对每个 $a\in\mathcal A$，$T_1=|W|^{-1/2}a|W|^{1/2}$ 在 $\mathcal H$ 上有界，且
> $$\|T_1\|\ \le\ C\big(\|a\|_\infty+\|(pa')'\|_\infty+\|pa'\|_\infty\big)$$
> （$C$ 只依赖 $\lambda$、$\epsilon_0$ 与 $\mathrm{supp}\,a'$）。

**约化。** 令 $P_0$ 为 $\ker W$ 上的投影（$\dim\le1$），$\Lambda:=|W|+P_0\ge\epsilon_0:=\min(\epsilon,1)>0$。
$\Lambda^{1/2}-|W|^{1/2}=P_0$，$\Lambda^{-1/2}-|W|^{-1/2}P_{\ne0}=P_0$，且由引理 1，$a\xi_0\in\mathrm{Dom}(W)\subseteq\mathcal H^{1/2}$，
故 $T_1-\Lambda^{-1/2}a\Lambda^{1/2}$ 是秩 $\le2$ 的**有界**算子。以下把 $|W|$ 换成 $\Lambda$，即不妨设 $|W|\ge\epsilon_0>0$。

*证明.* 取 $T_1':=|W|^{1/2}a|W|^{-1/2}$。因 $a$ 实值，$T_1=(T_1')^*$（作为无界算子的共轭，在核 $\mathrm{span}\{\xi_\mu\}$ 上），
故只需证 $T_1'$ 有界。而
$$\|T_1'\|<\infty\iff \||W|^{1/2}(a\zeta)\|\le C\||W|^{1/2}\zeta\|\ \ (\forall\zeta\in\mathcal H^{1/2})
\iff a\ \text{是}\ \mathcal H^{1/2}\ \text{上的有界乘子}.$$
（第一个等价：令 $\zeta=|W|^{-1/2}f$。）

**两个端点。**
- $a$ 在 $\mathcal H^0=\mathcal H$ 上有界：$\|a\zeta\|\le\|a\|_\infty\|\zeta\|$。
- $a$ 在 $\mathcal H^1=\mathrm{Dom}(|W|)$ 上有界：由**引理 1**，
  $\||W|(a\xi)\|=\|W(a\xi)\|\le C_a(\|W\xi\|+\|\xi\|)\le C_a(1+\epsilon_0^{-1})\||W|\xi\|$。

**插值。** $|W|\ge\epsilon_0>0$ 自伴，故定义域标度满足 $[\mathcal H^0,\mathcal H^1]_{1/2}=\mathcal H^{1/2}$（谱定理＋Calderón）。
一个在两端点都有界的线性算子在插值空间上有界，范数不超过两端范数的几何平均。故 $a$ 是 $\mathcal H^{1/2}$ 上的有界乘子。$\blacksquare$

> ★ **这个证明里没有一处用到 $x\to\infty$ 的渐近，也没有一处用到谱的位置。** 它只用了：
> (1) $a$ 在两端为常数（引理 1(i)），(2) 内点椭圆估计（引理 1(ii)），(3) 插值。

## 4. 定理 A′：$T_2$ 有界且紧；换位子 (b) 有界 `THM`

> **定理 A′.** $T_2=|W|^{-1/2}\,m\,A\,|W|^{-1/2}$（$m=p^{1/2}a'$）在 $\mathcal H$ 上**有界，且紧**。

*证明.* 由 $A=\nabla-w$ 与 $\nabla=p^{1/4}\partial_xp^{1/4}$，
$$A\zeta=p^{1/2}\zeta'+\tfrac{p'}{4p^{1/2}}\zeta-w\zeta .$$
在 $\mathrm{supp}\,m$（$(\lambda,\infty)$ 的紧子集）上 $p^{1/2}$、$\tfrac{p'}{4p^{1/2}}$ 与 $w=w_z$ 都光滑有界（后者由 H4：$z\notin\mathbb R$ 时 $u$ 无零点）。
取 $\chi\in C_c^\infty$，$\chi\equiv1$ 于 $\mathrm{supp}\,m$，由**引理 2**
$$\|mA\zeta\|\le C\big(\|\chi\zeta'\|+\|\zeta\|\big)\le C'\big(\||W|^{1/2}\zeta\|+\|\zeta\|\big).$$
代 $\zeta=|W|^{-1/2}f$：$\||W|^{1/2}\zeta\|=\|f\|$，$\|\zeta\|\le\epsilon_0^{-1/2}\|f\|$，故 $\|mA|W|^{-1/2}\|\le C''<\infty$。
再乘左边的 $|W|^{-1/2}$：它有界**且紧**（谱离散、$|\mu_n|\to\infty$），故 $T_2$ 紧。$\blacksquare$

> **推论 A′.1（换位子，即 E2 代数半边 (b)）** `THM`。$[\not D_w,M_a]$ 的两个非对角块
> $$m:\mathcal H_+\to\widetilde{\mathcal H}_+,\qquad m:\widetilde{\mathcal H}_+\to\mathcal H_+$$
> 都有界。
>
> *证.* 经 $\Phi$ 化为 $\mathcal H\to\mathcal H$ 的算子。第二个是 $m\Phi^{-1}=mA|W|^{-1/2}$，由定理 A′ 的中间一步有界。
> 第一个是 $\Phi m=\mathrm{sgn}(W)|W|^{-1/2}Bm$，而 $Bm=mB+p^{1/2}m'$，故
> $\Phi m=\mathrm{sgn}(W)\big[|W|^{-1/2}mB+|W|^{-1/2}p^{1/2}m'\big]$：第二项有界（乘法算子前乘有界算子）；
> 第一项的共轭是 $B^\dagger m|W|^{-1/2}=(-\nabla+\bar w)m\,|W|^{-1/2}$，而 $(-\nabla+\bar w)m=-m\nabla-p^{1/2}m'+\bar wm$
> 是系数支在 $\mathrm{supp}\,m$ 内的一阶算子，重复定理 A′ 的估计即得有界。$\square$

> **推论 A′.2** `THM`。$M_a$（$a\in\mathcal A$）在 $\widetilde{\mathcal H}_+$ 上有唯一的有界延拓，$\|M_a\|\le\|T_1\|+\|T_2\|$，
> 且 $a\mapsto M_a$ 是 $\mathcal A$ 的**代数**同态（逐点乘法），$M_1=1$。
> 局部紧性公理自动满足：$(\not D^-)^{-1}$ 紧（谱 $\{\pm i|\mu|^{1/2}\}$ 离散趋于无穷）。

> ⟹ **「E2 第一步」按其字面提法（`attempts/E2/2026-09-12-...` §9 NEXT 第 1 条）的答案是：有界。不是无界，E2 不因此判否。**

## 5. ⛔ 定理 B：有界性不是缺的那一条——$M_a$ 不对称，且内积唯一，故 CM22 §6A 的字面读法判否 `THM`

定理 A、A′ 把「有界」这一条办完之后，谱三元组公理表上还剩一条**语料从未写下**的：
$\mathcal A$ 必须经一个 **$*$-表示**作用，即 $M_a^*=M_{\bar a}=M_a$（$a$ 实值）。而 $\widetilde{\mathcal H}_+$ 的内积**不是** $L^2$（`A-MULT-TRANSPORT` 注 E.1、
本文 H4），故实函数的乘法**先验没有理由对称**。它确实不对称，而且不对称的量可以一行算出。

**记号.** $e_\mu:=|\mu|^{-1/2}\xi'_\mu$（CM22 的标准正交基），$\langle\cdot,\cdot\rangle_\sim$ 为 $\widetilde{\mathcal H}_+$ 的内积，
$u=u_1+zu_2$ 为 Darboux 用的无零点解，$[u_1,u_2]=p(u_1u_2'-u_2u_1')$ 为非零常数。

> **定理 B（不对称，显式）** `THM`（无非 `THM` 输入）。对每个 $a\in\mathcal A$ 与 $\mu,\nu\in\mathrm{Sp}\,W\setminus\{0\}$，
> $$\langle a\,\xi'_\mu,\ \xi'_\nu\rangle_\sim-\langle \xi'_\mu,\ a\,\xi'_\nu\rangle_\sim
> \;=\;2i\,\mathrm{sgn}(\mu)\,\mathrm{Im}(z)\,[u_1,u_2]\int_\lambda^\infty\frac{a'(x)\,\xi_\mu(x)\xi_\nu(x)}{|u(x)|^2}\,dx .$$
> 特别地（$\mu=\nu$，$\xi_\mu$ 实、$L^2$-归一）
> $$\mathrm{Im}\,\langle a\,e_\mu,e_\mu\rangle_\sim=-\frac{\mathrm{sgn}(\mu)\,\mathrm{Im}(z)\,[u_1,u_2]}{|\mu|}\int_\lambda^\infty\frac{a'\,\xi_\mu^2}{|u|^2}\,dx .$$
> 故：**若 $a'\ge0$ 且 $a'\not\equiv0$，则 $\mathrm{Im}\langle ae_\mu,e_\mu\rangle_\sim\ne0$ 对每个 $\mu$ 成立**——$M_a$ 不对称，
> 而且它的反自伴部分是**非零的紧算子**（对角元 $O(1/|\mu|)$）。且
> $$M_a\ \text{对称}\ (\forall a\in\mathcal A)\iff \mathrm{Im}(z)=0\iff z\in\mathbb R .$$

*证明.* 由 $\Phi$ 的酉性，$\langle\phi,\psi\rangle_\sim=\langle\Phi\phi,\Phi\psi\rangle_{L^2}$，$\Phi=\mathrm{sgn}(W)|W|^{-1/2}B$，$\Phi\xi'_\mu=|\mu|^{1/2}\xi_\mu$。
由 $B(a\xi'_\mu)=aB\xi'_\mu+[\nabla,a]\xi'_\mu=a\mu\xi_\mu+m\xi'_\mu$ 与 $\mathrm{sgn}(W)|W|^{-1/2}$ 自伴，
$$\langle a\xi'_\mu,\xi'_\nu\rangle_\sim=\mathrm{sgn}(\nu)\big[\mu\langle a\xi_\mu,\xi_\nu\rangle+\langle m\xi'_\mu,\xi_\nu\rangle\big].$$
取 $\xi_\mu,\xi_\nu$ 实（Sturm–Liouville），则 $\langle a\xi_\mu,\xi_\nu\rangle\in\mathbb R$。设 $\mathrm{sgn}(\mu)=\mathrm{sgn}(\nu)=:s$（异号时两边各自为零或同理），于是
$$\text{左端差}=s\Big[(\mu-\nu)\langle a\xi_\mu,\xi_\nu\rangle+\langle m\xi'_\mu,\xi_\nu\rangle-\overline{\langle m\xi'_\nu,\xi_\mu\rangle}\Big].$$
**第一项。** $[a,W]=-L$，$L:=[W,a]=\partial_x(pa')+(pa')\partial_x$，而 $\langle\xi_\nu,[a,W]\xi_\mu\rangle=(\mu-\nu)\langle\xi_\nu,a\xi_\mu\rangle$，故
$(\mu-\nu)\langle a\xi_\mu,\xi_\nu\rangle=-\langle\xi_\nu,L\xi_\mu\rangle=\int a'\,[\xi_\mu,\xi_\nu]\,dx$
（分部一次：$\langle\xi_\nu,L\xi_\mu\rangle=\int pa'(\xi_\nu\xi_\mu'-\xi_\nu'\xi_\mu)=-\int a'[\xi_\mu,\xi_\nu]$）。
**第二项。** $\xi'_\mu=\nabla\xi_\mu-w\xi_\mu$，$\nabla\xi_\mu$ 实，故
$$\langle m\xi'_\mu,\xi_\nu\rangle-\overline{\langle m\xi'_\nu,\xi_\mu\rangle}
=\int m\big[\xi_\nu\nabla\xi_\mu-\xi_\mu\nabla\xi_\nu\big]-\int m(w-\bar w)\xi_\mu\xi_\nu .$$
$\nabla$ 的 $\tfrac{p'}{4p^{1/2}}$ 项在方括号里相消，余 $p^{1/2}(\xi_\nu\xi'_\mu-\xi_\mu\xi'_\nu)=-p^{-1/2}[\xi_\mu,\xi_\nu]$，而 $m=p^{1/2}a'$，
故方括号的积分 $=-\int a'[\xi_\mu,\xi_\nu]$，**与第一项精确相消**。剩下
$-\int m\,2i\,\mathrm{Im}(w)\,\xi_\mu\xi_\nu$，代入 $\mathrm{Im}\,w_z=\dfrac{\mathrm{Im}(z)[u_1,u_2]}{p^{1/2}|u|^2}$（`CM22-DIRAC-NOT-SKEW` 定理 2 的 2026-09-12 更正形式）得结论。$\blacksquare$

> **定理 B′（内积唯一 ⟹ 这不是可以换内积绕开的）** `THM`。设 $\mathcal H_+\oplus\widetilde{\mathcal H}_+$ 带正交 $\mathbb Z/2$ 分次（$\not D$ 反对角），
> $\mathcal H_+=L^2$ 的内积给定。若要求 $\not D_w$ 在 $\mathcal K^-$ 上**斜自伴**，则 $\widetilde{\mathcal H}_+$ 上的内积被**唯一确定**：
> $\{\xi'_\mu\}_{\mu<0}$ 必两两正交且 $\|\xi'_\mu\|^2_\sim=|\mu|$。
>
> *证.* $i\not D$ 自伴 ⟹ 相异本征值的本征空间正交；由 `A-NO-COLLISION-NO-JORDAN`(i) 诸 $\pm i|\mu|^{1/2}$ 两两相异，
> 故诸块 $\mathrm{span}\{\xi_\mu\oplus0,0\oplus\xi'_\mu\}$ 两两正交，于是 $\{\xi'_\mu\}$ 两两正交。
> 块内：取 $v=\xi_\mu\oplus t\xi'_\mu$，则 $\not Dv=t\mu\xi_\mu\oplus\xi'_\mu$，斜自伴给 $\mathrm{Re}\langle\not Dv,v\rangle=0$，
> 即 $\mathrm{Re}\big(t\mu\|\xi_\mu\|^2+\bar t\,\|\xi'_\mu\|_\sim^2\big)=0$ 对一切 $t\in\mathbb C$；取 $t=1$ 得 $\|\xi'_\mu\|_\sim^2=-\mu=|\mu|$。$\square$
>
> ⟹ **不存在**使 $\not D_w$ 斜自伴**且** $\mathcal A$ 对称作用的内积。两条要求指的是同一个空间上的同一个内积，
> 第一条把它定死，第二条在那里为假（定理 B）。

> ⛔ **后果（E2 的字面读法判否）。** CM22 §6A 的读法——「$2\not D$ 连同 $[\lambda,\infty)$ 上光滑函数的**乘法**作用定义一个谱三元组」——
> **不成立**，而且**不是因为有界性**（有界性成立，定理 A、A′），是因为**乘法不是 $*$-表示**。
> 三种修补各失一条公理：
>
> | 读法 | 代数同态 | $*$-表示 | $[\not D,\cdot]$ 有界 |
> |---|---|---|---|
> | (i) 字面乘法 $a\oplus M_a$ | ✅ | ⛔ **定理 B** | ✅ 推论 A′.1 |
> | (ii) 对称化 $a\oplus\tfrac12(M_a+M_a^*)$ | ⛔（不保乘性） | ✅ | ✅ |
> | (iii) 搬运 $a\oplus\Phi^{-1}a\Phi$ | ✅ | ✅ | **⟺ $[\,|W|^{1/2},a]$ 有界（未证）** |
>
> ★ **这正是 `C98-JORDAN-THREE-FATES`(c) 那句「CM22 的代价由代数付，不由算子付」的精确形式。**
> 而且与 `CM22-DIRAC-NOT-SKEW` 的二分**逐字同构**：那里「斜自伴 $\iff z\in\mathbb R$」，这里「乘法对称 $\iff z\in\mathbb R$」；
> 两处的 $z\in\mathbb R$ 都被 CM22 引理 4.2 排除。**同一个 $\mathrm{Im}(z)$ 两次挡路，一次在算子侧（已由换内积解决），一次在代数侧（换内积解决不了，定理 B′）。**

## 6. 定理 C：E2 第一步的正确形式（第五次改写）——$[\,|W|^{1/2},a]$ 有界？

由 §5 的三选一，唯一可能通向谱三元组的是读法 (iii)：让 $\mathcal A$ 经 $\Phi$ **搬运**地作用，
$\pi(a):=a\oplus\Phi^{-1}a\Phi$。它自动是 $*$-表示与代数同态。此时由 `CM22-DIRAC-NORMAL` 推论 C.1 的酉模型
$\not D_w\cong\begin{pmatrix}0&\mathrm{sgn}(W)|W|^{1/2}\\|W|^{1/2}&0\end{pmatrix}$，

> **观察 C.0.** $[\not D_w,\pi(a)]$ 有界 $\iff$ $\big[\,|W|^{1/2},a\,\big]$ 有界（两个非对角块分别是 $[\mathrm{sgn}(W)|W|^{1/2},a]$ 与 $[|W|^{1/2},a]$，
> 而 $\mathrm{sgn}(W)$ 在 $\mu<0$ 的约化块 $\mathcal K^-$ 上是 $-1$）。

这**不是**定理 A 的内容：定理 A 给的是 $|W|^{-1/2}[a,|W|^{1/2}]$ 有界（差一整阶）。

> **定理 C（恒等式）** `THM`（无非 `THM` 输入）。记 $L:=[W,a]=\partial_x(pa')+(pa')\partial_x$。则对一切 $\mu,\nu\in\mathrm{Sp}\,W$ 且 $\mu,\nu<0$（$\tau_\bullet=|\bullet|^{1/2}$）
> $$\big[\,|W|^{1/2},a\,\big]_{\nu\mu}=(\tau_\nu-\tau_\mu)\,\langle\xi_\nu,a\xi_\mu\rangle
> =-\frac{\langle\xi_\nu,L\xi_\mu\rangle}{\tau_\nu+\tau_\mu}
> =\frac{1}{\tau_\nu+\tau_\mu}\int_\lambda^\infty a'(x)\,[\xi_\mu,\xi_\nu](x)\,dx,$$
> 且 $[\xi_\mu,\xi_\nu](x)=(\nu-\mu)\int_\lambda^x\xi_\mu\xi_\nu\,dt$（两端边界项为零，$x\to\infty$ 处即正交性）。
> 对角线两边都是 $0$。
>
> *证.* $\langle\xi_\nu,[a,W]\xi_\mu\rangle=(\mu-\nu)\langle\xi_\nu,a\xi_\mu\rangle$ 与 $\mu-\nu=(\tau_\nu-\tau_\mu)(\tau_\nu+\tau_\mu)$；
> 末一式由分部：$\langle\xi_\nu,L\xi_\mu\rangle=\int pa'(\xi_\nu\xi'_\mu-\xi'_\nu\xi_\mu)=-\int a'[\xi_\mu,\xi_\nu]$。$\square$
>
> **数值核对**（§8 N4）：三种写法在 $13\times13$ 截断上相对偏差 $6.2\times10^{-4}$。

> **推论 C.1（元的大小，用 §7 的渐近）** `THM`（输入：定理 D3／D4）。存在 $C=C(a)$ 使
> $$\big|\big[\,|W|^{1/2},a\,\big]_{\nu\mu}\big|\ \le\ \frac{C}{\sqrt{\log|\nu|\,\log|\mu|}}\qquad(\mu,\nu\to-\infty).$$
> *证.* 由定理 C 的中间式，$|\langle\xi_\nu,L\xi_\mu\rangle|\le\|a'\|_{L^1}\sup_{\mathrm{supp}\,a'}\big|p(\xi_\mu\xi'_\nu-\xi_\nu\xi'_\mu)\big|$；
> 在紧集上由推论 D4，$|\xi_\mu|\lesssim(\log|\mu|)^{-1/2}$，而 LG 给 $|\xi'_\mu|\lesssim\tau_\mu(\log|\mu|)^{-1/2}$，故上式 $\lesssim\frac{\tau_\nu+\tau_\mu}{\sqrt{\log|\nu|\log|\mu|}}$。$\square$

> ★ **推论 C.2（为什么这件事恰好在临界线上）.** 由定理 D5，$\tau$ 轴上本征值的局部密度是 $\dfrac{dN}{d\tau}=\dfrac{\tau J(\mu)}{\pi}\asymp\dfrac{\log|\mu|}{2\pi}$。
> 于是 Schur 和的近对角部分是
> $$\#\{\mu:|\tau_\mu-\tau_\nu|\le1\}\times\sup|{\rm entry}|\ \asymp\ \log|\nu|\ \times\ \frac{1}{\log|\nu|}\ =\ O(1),$$
> **两个 $\log$ 精确抵消**。二者都来自 $\infty$ 处的 LCO 端点，且都由同一个 $J(\mu)$ 控制：
> 振幅 $\propto J^{-1}$、密度 $\propto J$（定理 D3／D5），故乘积与 $J$ 无关（$\alpha_\mu^2\cdot\frac{dN}{d\tau}=\frac{2\tau}{\pi K}(1+o(1))$）。
> ⟹ **$[\,|W|^{1/2},a]$ 的有界性是临界的**：它成立与否完全取决于离对角线的衰减速度，而不取决于对角附近的大小。
> 这解释了为什么朴素的半经典阶数计数在这里既「看上去应该有界」（注 E.2）又不能被直接使用。

**所缺的一步（本文不做，明确点名）**：$\langle\xi_\nu,L\xi_\mu\rangle$ 在 $|\tau_\nu-\tau_\mu|\to\infty$（尤其 $\tau_\mu\gg\tau_\nu$）时的衰减。
非驻相给出 $(1+|\Omega_\nu-\Omega_\mu|)^{-N}$ 型衰减，但**其误差项是 LG 展开的误差，$O(\tau_{\min}^{-N})$，在固定 $\nu$、$\tau_\mu\to\infty$ 时不随 $\mu$ 衰减**，
故 $\sum_\mu$ 的远区不收敛。绕开它的自然候选：把定理 C 的 Green 恒等式与「$a\xi_\nu$ 属 $\mathrm{Dom}(W^k)$」（引理 1 迭代）配合，
换成一个**双参数一致**的陈述。**数值（§8 N4）显示 $\|[\,|W|^{1/2},a]\|$ 在 $N\le28$ 的截断上稳定于 $\approx3.20$，故预期为有界；这是 `NUM`，不是证明。**

## 7. 定理 D：一致渐近——注 E.2 的启发式获证，且有闭式

本节独立于 §3–§5，只被 §6 使用。

> **命题 D1（Liouville 形式，精确）** `THM`。$Vf(y):=\lambda^{1/2}f(\lambda\cosh y)(\sinh y)^{1/2}$ 是 $L^2((\lambda,\infty),dx)\to L^2((0,\infty),dy)$ 的酉算子，且
> $$VWV^{-1}=\partial_y^2+Q(y),\qquad Q(y)=c^2\cosh^2y+\tfrac14\coth^2y-\tfrac12 .$$
> *证.* $\partial_xp\partial_x=\partial_y^2+\coth y\,\partial_y$；以 $m=\lambda^{1/2}(\sinh y)^{1/2}$ 共轭消去一阶项，零阶项为
> $\tfrac{2m'^2}{m^2}-\tfrac{m''}{m}-\tfrac12\coth^2y=\tfrac12\mathrm{csch}^2y-\tfrac14\coth^2y=\tfrac14\coth^2y-\tfrac12$。$\square$
> （与 `01-BOOK-OP` §4.3、`shared/legacy/attempts/extension-flow.md` 引理 4.1 的 $Q$ 逐字一致。）
>
> **推论 D1.1.** 取 $\mu=-\tau^2<0$。则 $\psi''+[\,Q(y)+\tau^2\,]\psi=0$ 的系数**处处为正**：**没有转向点**。
> $y\to0$ 处 $Q\sim\tfrac1{4y^2}$（Bessel 指标 $\nu=0$，与 `CM22-T51-LOGTERM` 定位的同一处奇性），
> 正则解 $\sim\sqrt y$，另一解 $\sim\sqrt y\log y$（LCNO）；$y\to\infty$ 处 $\Omega:=\sqrt{Q+\tau^2}\sim\tfrac c2e^y$，两解皆 $L^2$（LCO）。

> **定理 D2（$J$ 的闭式，精确）** `THM`。对 $\mu=-\tau^2<0$
> $$J(\mu):=\int_0^\infty\frac{dy}{\sqrt{c^2\cosh^2y+\tau^2}}=\frac{\mathbf K(k)}{\sqrt{\tau^2+c^2}},\qquad k=\frac{\tau}{\sqrt{\tau^2+c^2}},$$
> $\mathbf K$ 为第一类完全椭圆积分（模 $k$ 约定）。
> *证.* $s=\sinh y$ 给 $J=\tfrac1c\int_0^\infty\frac{ds}{\sqrt{(1+s^2)(s^2+b^2)}}$，$b=\sqrt{\tau^2+c^2}/c$；
> 用 $\int_0^\infty\frac{ds}{\sqrt{(s^2+a^2)(s^2+b^2)}}=\tfrac1b\mathbf K(\sqrt{1-a^2/b^2})$（$b>a>0$）。$\square$
> **渐近**：$k'=c/\sqrt{\tau^2+c^2}$，$\mathbf K(k)=\log\tfrac4{k'}+O(k'^2\log\tfrac1{k'})$，故
> $$J(\mu)=\frac1\tau\Big(\log\frac{4\tau}{c}+O(\tau^{-2}\log\tau)\Big).$$
> **数值**（§8 N0）：$\tau\in[0.5,2000]$，闭式与数值求积相对偏差 $\le5\times10^{-14}$。

> **定理 D3（振幅律）** `THM`（用 H5 的标准一致渐近：内区 Bessel 比较、外区 Liouville–Green、$y=\delta$ 处匹配）。
> 设 $\psi$ 是 $y\to0$ 处的正则解，归一化为 $\psi(y)/\sqrt y\to1$；设 $x\xi\to\alpha\sin Kx+\beta\cos Kx$（引理 B.0）。则
> $$\|\psi\|_{L^2(0,\infty)}^2=\frac{A^2}{2}\,J(\mu)\,\big(1+o(1)\big),\qquad A^2:=K(\alpha^2+\beta^2)=\frac2\pi\big(1+o(1)\big).$$
> *证明骨架.* **内区** $y\in(0,\delta]$：$\psi''+[\tfrac1{4y^2}+k_*^2+\rho(y)]\psi=0$，$k_*^2=\tau^2+c^2$，$\rho\in C^\infty[0,\delta]$（$\rho(0)=-\tfrac13$）；
> 以 $\{\sqrt yJ_0(k_*y),\sqrt yY_0(k_*y)\}$（Wronskian $\tfrac2\pi$）作变易参数，核 $|G(y,t)|\lesssim k_*^{-1}$，Volterra 迭代给
> $\psi=\sqrt yJ_0(k_*y)(1+O(k_*^{-1}))$ 于 $(0,\delta]$。**外区** $y\ge\delta$：系数 $\Omega^2+\sigma$，$\sigma=\tfrac14\coth^2y-\tfrac12$ 有界光滑，
> Olver 的误差控制函数 $\mathcal V=\int_\delta^\infty\big|\Omega^{-1/2}(\Omega^{-1/2})''+\sigma\Omega^{-1}\big|dy=O(\tau^{-1}\log\tau)$
> （$y\lesssim\log(2\tau/c)$ 处 $\Omega\asymp\tau$ 贡献 $O(\tau^{-1}\log\tau)$；其后 $\int\Omega^{-1}<\infty$），故 $\psi=A\Omega^{-1/2}\cos(\int_\delta^y\Omega+\varphi)(1+O(\mathcal V))$。
> 于是 $\int_\delta^\infty|\psi|^2=\tfrac{A^2}2\int_\delta^\infty\Omega^{-1}$；内区用 $\int_0^\delta yJ_0(k_*y)^2dy=\tfrac{\delta}{\pi k_*}(1+o(1))$
> 与匹配关系 $C^2\tfrac2{\pi k_*}=A^2\Omega(\delta)^{-1}$（$\Omega(\delta)=k_*(1+O(\delta^2))$）得 $\int_0^\delta|\psi|^2=\tfrac{A^2}2\int_0^\delta\Omega^{-1}$，两区合并即得。
> $A^2$ 的值：$C=1$ 与匹配给 $A^2=\tfrac{2C^2}\pi=\tfrac2\pi$。$\square$
>
> ⚠️ **$A^2=\tfrac2\pi$ 不是精确的**，本文明确记下：数值（§8 N1，$\lambda=\tfrac12,1,\sqrt2,2$）显示偏差约 $0.26\,k_*^{-5}$，
> 在 $c$ 小（$\lambda=\tfrac12$，$c=\tfrac\pi2$）且 $|\mu|$ 小时可达 $11\%$。**但下面的推论不用 $A^2$ 的值**（它约掉了）。

> **推论 D3.1（注 E.2 的启发式，现已获证并带常数）** `THM`（输入：定理 D2、D3）。
> 对 $L^2$-归一的本征函数 $\xi_\mu$（$\beta_\mu=0$，`E2` 定理 B 的 (18)$\iff\beta=0$），
> $$\boxed{\ \alpha_\mu^2=\frac{2}{K\,J(\mu)}\big(1+o(1)\big)=\frac{2\tau}{K\log(4\tau/c)}\big(1+o(1)\big)=\frac{4\,|\mu|^{1/2}}{K\,\log|\mu|}\big(1+o(1)\big).\ }$$
> *证.* $\alpha_\mu^2=\dfrac{(\alpha^2+\beta^2)_{\rm reg}}{\|\xi_{\rm reg}\|^2}=\dfrac{A^2/K}{(A^2/2)J}=\dfrac{2}{KJ}$——**$A^2$ 精确约掉**，故本推论只依赖定理 D3 的**比例**部分。$\square$
> **数值**（§8 N3）：$\alpha_\mu^2KJ/2=0.99893,\dots,0.99986$（$n=1..13$，单调趋 $1$）。
> ⟹ **注 E.2 中标为「未证」的 $C_\mu^2\sim|\mu|^{1/2}/\log|\mu|$ 为真，常数为 $4/K=2/(\pi\lambda)$。**

> **推论 D4（紧集上本征函数随 $|\mu|$ 衰减）** `THM`。对紧 $[x_1,x_2]\subset(\lambda,\infty)$，LG 包络给
> $$|\xi_\mu(x)|\le\frac{\alpha_\mu\sqrt K}{\big(p(x)\,(K^2x^2-\mu)\big)^{1/4}}(1+o(1)),\qquad\text{故}\qquad
> \sup_{[x_1,x_2]}|\xi_\mu|\ \asymp\ \Big(\frac{2}{p^{1/2}\log|\mu|}\Big)^{1/2}\asymp\frac{1}{\sqrt{\log|\mu|}} .$$
> ★ **归一化的本征函数在任何紧集上随 $|\mu|\to\infty$ 缓慢地趋于零**——质量跑到 $\infty$ 去了。**这才是 LCO 端点在本问题里的真实效应，而它是有利的。**
> **数值**（§8 N3、N4）：包络比 $1.0001$；$\sup_{[2,4]}|\xi_n|\sqrt{\log|\mu_n|}$ 在 $1.59$–$1.94$ 间振荡（振荡来自在有限窗口上取 $\sup$）。

> **定理 D5（态密度）** `THM`（同上标准工具）。$\dfrac{dN}{d\tau}=\dfrac{\tau\,J(\mu)}{\pi}\big(1+o(1)\big)$，即
> $N(\tau)=\dfrac1\pi\displaystyle\int_0^\tau tJ(-t^2)\,dt+O(1)$。
> *证.* 相位积分对 $\tau$ 求导：$\partial_\tau\int\Omega\,dy=\int\frac{\tau}{\Omega}dy=\tau J$；每增加 $\pi$ 相位出现一个本征值。$\square$
> **数值**（§8 N2）：$n-\frac1\pi\int_0^{\tau_n}tJ\,dt=0.2402,0.2411,\dots,0.2449$（$n=1..13$，单调、缓慢上升）。
> ⚠️ 这个 $O(1)$ 常数 $\approx0.244$ 与登记项 `V13`（$\widetilde C=-\tfrac14$）**不是同一个量**（那里的参照是截断 Weyl 面积），
> 本文**不**主张二者相同，只记下数值接近，留待需要时核。

> **推论 D6（独立复现 `CM22-T5.1` 的前两项，并推广到一般 $\lambda$）** `THM`。由 $J\approx\tau^{-1}\log\frac{4\tau}c$，
> $$N(\tau)=\frac\tau\pi\Big(\log\frac{4\tau}{c}-1\Big)+O(1);\qquad\text{令}\ E=2\tau,\ c=2\pi\lambda^2:\quad
> N(E)=\frac E{2\pi}\Big(\log\frac E{2\pi}-1+\log\frac2{\lambda^2}\Big)+O(1).$$
> $\lambda^2=2$ 时括号恰为 $\log\frac E{2\pi}-1$——**逐字是 `CM22-T5.1` 的前两项**（$\lambda=\sqrt2$ 是该定理的 `hyp`）。
> ⚠️ 遵 `SPEC-TWO`：本推论只**解释**了 $\lambda^2=2$ 这个归一化选择的来源（线性项系数 $\log\frac2{\lambda^2}-1$ 在 $\lambda^2=2$ 处等于 $-1$），
> **不得**作为任何论证的输入，也不得与 $\mathbb Z[1/\sqrt2]$、「在 $2$ 处分歧」并列。

## 8. 数值（`route-a/legacy/attempts/uv/multiplication-boundedness--run.py`，输出 `route-a/legacy/attempts/uv/multiplication-boundedness.out.txt`）

$\lambda=\sqrt2$（故 $K=2\pi\sqrt2=8.8858$，$c=4\pi=12.5664$）。全部计算在 Liouville 变量 $y$ 中做（$V$ 酉，故 $\|\psi\|_{L^2(dy)}=\|\xi\|_{L^2(dx)}$ 直接积出），
DOP853，rtol $10^{-10}$–$10^{-11}$；$\infty$ 处用带解析尾项的边界形式（`CM22-NUM-ZERO-NOT-EIGENVALUE` 的同一机器）：**先在 $X=150$ 括根、再在 $X=600$ 精化**。

| 项 | 内容 | 结果 |
|---|---|---|
| **N0** | 定理 D2 的闭式 vs 数值求积，$\tau\in\{0.5,2,10,60,320,2000\}$ | 相对偏差 $\le5\times10^{-14}$ |
| **N1** | 定理 D3 的振幅律**在正则解上**（不需要本征值），$\mu=-25\ldots-102400$（四个数量级） | $A^2J/2/\|u\|^2=0.99831,0.99896,0.99963,0.99990,0.99988,1.00038,0.99824$ |
| | $A^2=K(\alpha^2+\beta^2)$ 对 $2/\pi=0.6366198$（$\psi\sim\sqrt y$ 归一） | $0.636624,\,0.636625,\,0.636626,\,0.636617,\,0.636561,\,0.636866,\,0.635489$ |
| **N2** | 本征值；与语料 2026-09-12 的 $x$-空间射击对表 | $-94.2809,-152.5697,-214.0068,-278.4015$ 对 $-94.281,-152.570,-214.008,-278.403$ |
| | 定理 D5：$n-\frac1\pi\int_0^{\tau_n}tJ\,dt$（$n$ 已按第一个本征值 $-39.39$ 落在括根网格外补偏移 $1$） | $0.2402,0.2411,0.2418,0.2424,0.2429,0.2433,0.2436,0.2439,0.2441,0.2443,0.2445,0.2447,0.2449$ |
| **N3** | 推论 D3.1：$\alpha_n^2KJ(\mu_n)/2$，$n=1..13$ | $0.99893\nearrow0.99986$（单调趋 $1$） |
| | 推论 D4：LG 包络比 $\max|\xi_n|(pR)^{1/4}/\sqrt{K(\alpha^2+\beta^2)}$ 于 $x\in[2,4]$ | $1.00012\ldots1.00004$ |
| | $\sup_{[2,4]}|\xi_n|\cdot\sqrt{\log|\mu_n|}$ | $1.59$–$1.94$（振荡，因在有限窗口取 $\sup$；不增不减） |
| **N4** | 定理 C 的三种写法在 $13\times13$ 上一致 | 相对偏差 $6.2\times10^{-4}$ |
| | $\|T_1\|_2$ 随截断 $N=3..13$（$a$ 取 $a'=$ $[2,4]$ 上归一化的 bump，$\|a\|_\infty=1$） | $0.854,0.947,0.983,0.995,0.9987,0.9998,1.0000,1.0000,1.0000,1.0001,1.0001$ |
| | Schur 上界（行／列和的较大者） | $0.97\nearrow1.57$，增量递减 |
| | $\|[\,|W|^{1/2},a]\|_2$ 随截断 | $1.14,1.39,1.66,1.87,2.06,2.22,2.35,2.47,2.56,2.64,2.71$；**同一脚本早先一轮跑到 $N=28$ 得 $3.1996$，末尾增量 $0.008$** |

**读数.**
- **N1、N3 支持定理 D3／推论 D3.1**（振幅律与注 E.2 的启发式），四个数量级内偏差 $\le2\times10^{-3}$。
- **N4 的第二行支持定理 A**：$\|T_1\|_2\to1.0001=\|a\|_\infty$。这比定理 A 所断言的更精确（定理 A 只给有界），
  提示 $T_1-a$ 或许是紧的——**本文不主张**，见 §11。
- **N4 的末行是 `NUM`，且它支持的是尚未证明的那一步**（$[\,|W|^{1/2},a]$ 有界）：截断范数的增量单调递减，外推到 $\approx3.2$。
  ⚠️ 对数发散在有限截断上与收敛难以区分，**这条证据的强度低于 N1／N3**。

## 9. 六项一致性检验

| 检验 | 结果 |
|---|---|
| **C-1 退化** | 不适用（算子论；无函数域对应物——`CCM24-HEUR-SONIN-H1` 的 C-1 从来不可跑，见 `07-UPGRADE` §） |
| **C-2 数量** | **通过，且是本文最强的一项**：推论 D6 独立复现 `CM22-T5.1` 的前两项（$\lambda=\sqrt2$ 时逐字），密度公式与 13 个本征值对表，偏移常数稳定在 $0.244$ |
| **C-3 非空** | **通过**：定理 A、A′、B、C 对每个容许 $z$ 与每个非常数 $a\in\mathcal A$ 都非空洞；定理 B 给出显式非零量。E2 自己的 C-3（压缩到 $\mathcal K^-$ 后算子系统非退化）**仍未跑** |
| **C-4 非循环** | **通过**：全部证明只用 $W$ 的自伴性、内点椭圆估计、插值、Sturm–Liouville 与 Liouville–Green；**不引用零点集，也不引用 $\zeta$ 的任何解析性质** |
| **C-5 位无关** | 不适用（单个阿基米德位） |
| **C-6 已知不容** | **有一处，且是本文的主结论**：与 CM22 §6A 的字面读法冲突（定理 B）。与 `CM22-DIRAC-NORMAL`、`A-MULT-TRANSPORT` **不冲突**——后者只断言「有界性未证」，本文证之。`CvS25-A4` 遵守（不由截断推极限：§8 的截断范数明标 `NUM`）。`SPEC-TWO` 遵守（推论 D6 只作解释） |

## 10. 结论与状态

| # | 结论 | 状态 | 依赖链上的非 `THM` 输入 |
|---|---|---|---|
| 1 | 引理 1（$\mathcal A$ 保 $\mathrm{Dom}(W)$）、引理 1(ii)（内点椭圆估计） | `THM` | 无 |
| 2 | **定理 A**：$T_1=|W|^{-1/2}a|W|^{1/2}$ 有界 | `THM` | 无 |
| 3 | 引理 2（$\mathcal H^{1/2}$ 内点估计）、**定理 A′**：$T_2$ 有界且紧；推论 A′.1（换位子 (b) 有界）、A′.2（$M_a$ 有唯一有界延拓） | `THM` | 无 |
| 4 | ⛔ **定理 B**：$M_a$ 在 $\widetilde{\mathcal H}_+$ 上**不对称**，defect 显式，$a'\ge0$ 时严格非零；对称 $\iff z\in\mathbb R$ | `THM` | 无（`CM22-DIRAC-NOT-SKEW` 定理 2 的 $\mathrm{Im}\,w_z$ 公式为 `THM`） |
| 5 | ⛔ **定理 B′**：使 $\not D_w$ 斜自伴的内积**唯一**，故 4 不可由换内积绕开 ⟹ **CM22 §6A 的字面读法判否** | `THM` | 无 |
| 6 | 观察 C.0＋**定理 C**（恒等式）＋推论 C.1（元的大小）＋推论 C.2（Schur 临界性） | `THM` | C.1／C.2 经定理 D3／D4／D5（见下） |
| 7 | 命题 D1（Liouville 形式）、**定理 D2**（$J$ 的闭式） | `THM` | 无（初等，数值到 $5\times10^{-14}$） |
| 8 | **定理 D3**（振幅律）、推论 D3.1（注 E.2 的启发式）、推论 D4、**定理 D5**（密度）、推论 D6 | `THM` | **H5**：标准一致渐近定理（内区 Bessel 比较、外区 Olver LG）。本文给出误差控制函数的量级（$O(\tau^{-1}\log\tau)$）但**未最优化**，亦未逐项写出 Volterra 迭代的常数 |
| 9 | $[\,|W|^{1/2},a]$ 有界（读法 (iii) 所需） | **`NUM`** | §8 N4 末行；**未证**——所缺的一步在 §6 末明确点名 |
| 10 | 偏移常数 $\approx0.244$ 与 `V13` 的 $-\tfrac14$ 的关系 | **未判定** | 本文不主张二者相同 |

### 关于 RH 的声明（`RULE-STATUS-PROP` 合规）

**本文不产生任何关于 RH 的结论，也不缩短任何一条通往 RH 的链。**
E2 的目标（`CM22-GAP-TRUNC`）是把 $2\not D$ 做成谱三元组；即使完全成功，语料中**没有任何一条**把该三元组的逐个本征值认同为逐个零点
（只有 `CM22-T5.1` `THM` 的**计数函数前两项**与 `CM22-NUM-100` `NUM`；且 `CM22-NUM-LOWLYING` `NUM` 显示低位**不**逐个吻合）。
本文新增陈述中，第 6 条经 H5，第 9 条是 `NUM`，其余无非 `THM` 输入。**上述清单非空，故本文不是 RH 的证明，也不是任何条件性证明的一环。**

## 11. 本文未做、且不得由本文推出的事

- **没有证明 $[\,|W|^{1/2},a]$ 有界**。§6 末点名了所缺的一步；§8 N4 的截断范数是 `NUM`，且对数发散在有限截断上不可区分。
- **没有主张 $T_1-a$ 紧**。$T_1$ 有界给出 $|W|^{-1/2}[a,|W|^{1/2}]$ 有界，但由此推不出 $[a,|W|^{1/2}]$ 有界，故推不出紧性。§8 N4 的 $\|T_1\|_2\to\|a\|_\infty$ 只是 `NUM`。
- **没有跑 E2 的 C-3**（压缩到 $\mathcal K^-$ 后算子系统的非退化性）。定理 B 之后，这一项要在读法 (iii) 下重提。
- **没有触碰**正性、$\mu_\lambda\to0$、$k_\lambda\approx\xi_\lambda$（`ANTI-DIRECT-RHHARD`），没有做任何「谱 $=$ 零点」的认同。
- **没有断言 $A^2=2/\pi$ 精确**（§7 已标明数值反例的量级）。**没有断言**偏移常数 $=\tfrac14$，也没有断言它与 `V13` 同一。
- **没有核对任何一手文献**；`CM22-P4.3` 的内积句按 `theorem_thirty_eight` 的现有强度引用（两源工具摘录，未人工翻阅）。
  ⚠️ **定理 B、B′ 承重于那一句**：若 `theorem_thirty_eight` 最终被推翻（内积不是 CM22 的那个），定理 B 的结论会变，但**方向相反且更糟**——
  在 $L^2$ 内积下乘法对称而 $\not D_w$ 不斜自伴（`CM22-DIRAC-NOT-SKEW` 的数学部分），二分依然存在。**定理 B′ 不依赖 `theorem_thirty_eight`**（它只用斜自伴性这一要求）。
- **没有把 $\mathcal A$ 扩大**。若 $a'$ 不紧支（例如 $a$ 在 $\infty$ 处不趋于常数），引理 1 的 (i)(ii) 都失效，定理 A 的证明不适用——**注 E.2 的担心届时才真正生效**。这不是本文的结论，而是本文适用范围的边界。

## 12. 本文查出的语料缺陷

1. ⛔ **`shared/legacy/attempts/dependency-audit.md` §8 的「公共先决条件」判断对 E2 不成立。**
   该节写「这是语料里唯一一处『一条先决条件同时解锁两个方向』：Plancherel–Rotach 型渐近（阿基米德版本解锁 E2 第一步，半局部版本解锁 B1.4(ii)）……
   **若要选一件事做，这一件的回报是两张卡片**」，并据此排在 NEXT 第 1 位。
   **定理 A、A′ 表明 E2 第一步根本不需要它**（甚至不需要 §7 的渐近，更不需要 Hermite 基）。
   「一件事，两张卡片」应改为「一件事，一张卡片（B1.4(ii)）」。
   ★ **教训与 `theorem_sixteen`、`theorem_one` 同型**：那里是把旁注误记成承重前提，这里是把**一条路线的内部障碍**误记成**目标的先决条件**。
   §8 的推理链是「E2 第一步 → 在 Hermite 基里写矩阵元 → 需要 $u_n(\mu)$ 的一致渐近」；第一个箭头是**一个选择**，不是必然。
2. ⛔ **`shared/legacy-core.md`:74 停摆。** `A-ANSATZ-LOCALITY-GENERAL` 行仍把 **`theorem_forty_six`（前提 S）** 列为未证前提，并仍把「B2 的强形式读法先验判否」计为它承重的一步。
   `theorem_forty_six` 已判否（`A-WEILREP-ONLY-POLY-G` `THM`），索引记录的 `hyp` 中前提 S **已删**，`concl` 明写该判否 **WITHDRAWN**。正确措辞：**只余 `UNVER-PEETRE-LOCALITY`**。
3. ⛔ **`06-REGISTER.md` §1.0 末行与 §1 首条相邻而互相矛盾。** §1.0 仍写 $\mathrm{SL}_2(\mathbb A_{\mathsf V})$ Weil 表示路线「⚠️ 不是死路——是『未完成』……无人走完 $\ne$ 走过不通」，
   而 §1 的第一条就是 2026-09-12 走完并判否它的条目。§1.0 的文本由 `06-gen-register.py` 从 `history/corpus-audit_thirty/frozen/99-LOG-FROZEN.md` 的标记区**逐字复制**，属手工维护块，生成器不会发现它过期。
4. ⛔ **`shared/legacy-core.md`:264（§3.2）** `CCM24-GAP-WEILREP` 行仍只写「已宣告未兑现」并标 B2 为阻塞对象，无 B2 已判死的旁注。与 3 是同一处失真的两个落点。
5. ⛔ **`shared/legacy-core.md`:71** 写 `A-INTEGRALITY-ARCHIMEDEAN` 的「剩余文献输入 `CCMq24-L5.5`(iii) 登记 `theorem_forty_five`，风险低」。`theorem_forty_five` 已结案，且结案方式是该输入**消失**
   （语料自证，`A-SIGMA-INTEGRALITY` `THM`）。现在**没有**文献输入。

