---
rev: 10
route: A
area: limit
records: [A-AUTOCORR-CLOSED-FORM, A-ENDPOINT-CONSTANT-DECAY-NUM, A-FF-ARCH-TERM-LOCATED, A-LOGLAP-ODD-CONSTANT-NUM, A-LOGLAP-VARIATION-TRIVIAL, A-PRIME-KINK-ENDPOINT, A-SCALING-NORMALISATION, A-SCALING-VARIATION, BLOCKED-A-ENDPOINT-CONSTANT-LIMIT, BLOCKED-A-HADAMARD-CURES-ADDITIVE, BLOCKED-A-KAPPA-SIGN-FORMULA, UNVER-EIGENFN-BV, UNVER-L1-NORMALISATION, UNVER-LIT-HADAMARD-NONLOCAL, UNVER-LIT-KAPPA-EXIST, UNVER-LIT-LW-SCALING, UNVER-LIT-POHOZAEV-LOG, UNVER-TYPEB-SCALED-FAMILY]
supersedes: []
outcome: [ADVANCE, REFUTED]
summary: $\lambda$-流的精确变分恒等式：$a\,\mathrm d\epsilon/\mathrm da$ 是跳跃测度与本征函数自相关的配对，不是边界项（`A-SCALING-VARIATION`，单重前提 `UNVER-SECTOR-SIMPLE-GALERKIN`；极限版的正则性缺口 `UNVER-TYPEB-SCALED-FAMILY`、`UNVER-EIGENFN-BV`）；归一化项精确相消（`A-SCALING-NORMALISATION`）；素数幂处的折角由端点值给出（`A-PRIME-KINK-ENDPOINT`）；自相关闭式 `A-AUTOCORR-CLOSED-FORM`、文献佐证 `A-LOGLAP-VARIATION-TRIVIAL`。判否：$\kappa$-路线（`BLOCKED-A-KAPPA-SIGN-FORMULA`）、端点常数的非零极限（`BLOCKED-A-ENDPOINT-CONSTANT-LIMIT`，数值 `A-ENDPOINT-CONSTANT-DECAY-NUM`）、取导数绕开相消（`BLOCKED-A-HADAMARD-CURES-ADDITIVE`）；$\nu_\infty$ 的承重处定位于函数域上唯一消失的一项（`A-FF-ARCH-TERM-LOCATED`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：单本征分支尺度变分的对易／自相关跳测度恒等式；素数幂阈值处导数折角与端点常数的精确身份；对数 Laplace 模型阶的 kappa 谱盲结论及量词；Galerkin 端点系数 (log N)^-1/2 衰减与谱差三项相消数据 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# $\lambda$-流的精确变分恒等式：跳跃测度配对，而不是边界项

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-AUTOCORR-CLOSED-FORM` `THM`
> - `A-ENDPOINT-CONSTANT-DECAY-NUM` `NUM`
> - `A-FF-ARCH-TERM-LOCATED` `NUM`
> - `A-LOGLAP-ODD-CONSTANT-NUM` `NUM`
> - `A-LOGLAP-VARIATION-TRIVIAL` `THM`
> - `A-PRIME-KINK-ENDPOINT` `THM-COND`；前提 `UNVER-SECTOR-SIMPLE-GALERKIN` `OPEN`
> - `A-SCALING-NORMALISATION` `THM`
> - `A-SCALING-VARIATION` `THM-COND`；前提 `UNVER-SECTOR-SIMPLE-GALERKIN` `OPEN`
> - `BLOCKED-A-ENDPOINT-CONSTANT-LIMIT` `WARN`
> - `BLOCKED-A-HADAMARD-CURES-ADDITIVE` `WARN`
> - `BLOCKED-A-KAPPA-SIGN-FORMULA` `WARN`
> - `UNVER-EIGENFN-BV` `OPEN`
> - `UNVER-L1-NORMALISATION` `CLOSED`，由 `CCM25-C5.6` 结清
> - `UNVER-LIT-HADAMARD-NONLOCAL` `RETIRED` → `UNVER-LOGLAP-HADAMARD`
> - `UNVER-LIT-KAPPA-EXIST` `RETIRED` → `UNVER-LOGHOPF-COEFFICIENT`
> - `UNVER-LIT-LW-SCALING` `RETIRED` → `A-LOGLAP-VARIATION-TRIVIAL`
> - `UNVER-LIT-POHOZAEV-LOG` `RETIRED` → `UNVER-LOGLAP-HADAMARD`
> - `UNVER-TYPEB-SCALED-FAMILY` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §3.1 的独立佐证与 §9.1 的 `UNVER-LIT-LW-SCALING` 行：Laptev–Weth 引理 2.5 针对 $\mathcal H=\frac12L_\Delta$（符号 $\log\lvert\xi\rvert$），与本语料的 $\mathcal L$ 同一归一化，无需换算；其陈述与证明不含维数限制（摘要写 $d\ge2$，注记 2 讨论 $d=1$）。另见 HSLRS 附录引理 A.1（$N\ge1$）。独立佐证成立，不承重。核验记录：`sources/audit_thirty/literature-ledger/loglap.md`。
> - §3.3 与 CLAIM 8：序列 $0.867348\to0.866911\to0.866689\to0.866576$ 是 $N=200,400,800,1600$ 的值（正文标为 $N=400,800,1600,3200$；CLAIM 8 的「$N\le3200$」同此，应为 $N\le1600$）。$0.86912$ 被严格上界 $\mu_1^{-}\le0.8665756$ 排除（`A-LOGLAP-ODD-UPPER-CA`），「两值并列」不成立；`A-LOGLAP-SCALING` 记录值中的三个偶扇区数也落在 `A-LOGLAP-ENCLOSURE` 的严格包络之外。外推到 $N=409600$ 的值见 `route-a/legacy/attempts/limit/loglap-universal-constants.md`。
> - §4.2：「Pollastro–Soave 明写该 $\liminf$ 可能为 $+\infty$」在 PS 原文中找不到；PS 给的是 $\liminf>0$ 型的下界（引理 3.4、3.11），并允许有界乘法位势。HSLRS 的双边界只对小球扭转函数（定理 1.2，带小球条件，原文并写明该 $\liminf$ 有限）；对本征函数，文献连双边界都没有。结论的方向不变：$\kappa$ 的极限存在性在文献中没有支持（`UNVER-LOGHOPF-COEFFICIENT`）。核验记录：`sources/audit_thirty/literature-ledger/loglap.md`。
> - HYP 的 (H13)：「在极限算子上 (H13) 对 $\mu_1^{\pm}$ 由 PF 免费」只对 $\mu_1^{+}$ 成立：Perron–Frobenius 不给奇扇区谱底 $\mu_1^{-}$ 的单重性（`route-a/papers/polefree-weil-form.md` 的 `PF-NO-ODD`；DEP 表的对应一行已写对）。在极限算子上把 CLAIM 1 用于 $\mu_1^{-}$ 时，须以 $\mu_1^{-}$ 在所论 $a$ 处单重为前提。
> - 正文（含表格与列表）中为下列记录所标的状态：这些记录的现行状态与正文所标不同，以此为准：`A-ARITHMETIC-DEPENDENT` `THM-CA`（正文写作 `NUM`）。

**GOAL** `A1`（`CCM25-GAP1`）· **层** §A.3（极限层）· **类型** 尝试 · **OUTCOME** `ADVANCE` ＋ `REFUTED`（主路 I 的待证形状；M10″ 的目标陈述）
**承接** `route-a/legacy/attempts/limit/infdim-unconditional-plan.md` §6.1（主路 I）与 §7（M9″）· `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` 定理 1／2 · `route-a/legacy/attempts/limit/universal-endpoint-certificate.md` §1.1
**目标陈述** (NX)：$\epsilon_1(\lambda)\ne\epsilon_2(\lambda)$ 对一切 $\lambda>1$（`A-STAR-SIMPLE-INF` `OPEN`）
**必失检验** 两族全跑：Beurling／纯阿基米德（测 (NX)）、函数域（`A-FF-FALSIFICATION`）

> ⚠️ **本文件的两条主结论方向相反。** 正面：主路 I 所缺的那条公式**存在、初等、且已被数值核到 $10^{-13}$**——但它**不是边界项**。负面：正因为它不是边界项，主路 I 的**待证形状** $\mathrm d\epsilon/\mathrm da=-C\kappa^{2}$ 连同它的交付物 $\int(\kappa_e^{2}-\kappa_o^{2})$ **一起作废**；同一机制**顺带判否 M10″ 的目标陈述**。
>
> **独立性声明** 全部数字由本文件新写的两个脚本产生（§8）；引擎 K（`route-a/legacy/attempts/limit/infinite-dim-simplicity--engine-k.py`）**未作改动**，只作矩阵装配。模型算子 $\mathcal L_1$ 的偶块用 `A-LOGLAP-CLOSED-FORM` 的闭式**独立重建**并与语料值对表（§3.3）。

---

## 0. 五句话

> **(1) 缺的公式在这里，但它长得不一样。** 对**任何** Fourier 乘子型在 $I_a=(-a,a)$ 上的限制，谱底对区间半径的导数是一个**精确**的恒等式
> $$\boxed{\ \frac{\mathrm d\epsilon}{\mathrm da}=-\frac1a\int_{\mathbb R}t\,\Theta'(t)\,\lvert\widehat u(t)\rvert^{2}\,\mathrm dt=\frac1a\int_{\mathbb R}\tau\,\gamma_u'(\tau)\,\mu(\mathrm d\tau)\ }$$
> $\gamma_u(\tau)=\int u(x)u(x-\tau)\mathrm dx$ 是本征函数零延拓后的**自相关**，$\mu$ 是符号的 Lévy 跳跃测度（`A-LEVY-DIRICHLET` `THM`）。这是 `UNVER-LOGLAP-HADAMARD` 要的东西，但右端是**跳跃测度与自相关的配对**，不是边界项。数值核验：$10^{-9}$–$10^{-13}$ 相对，真素数／纯阿基米德／Beurling 三族、两扇区、去极点与带极点各一遍（§2.4）。

> **(2) M9″(a) 的伸缩自洽检验通过了，但它是空的。** 对数 Laplace 算子的符号 $\log\lvert t\rvert$ 满足 $t\,\Theta'(t)\equiv1$，于是上式给
> $$\frac{\mathrm d\lambda_k}{\mathrm da}=\frac1a\int_0^{2a}\gamma_{\varphi_k}'(\tau)\,\mathrm d\tau=-\frac{\lVert\varphi_k\rVert^{2}}{a}=-\frac1a\qquad\textbf{对每个 }k,$$
> 即 `A-LOGLAP-SCALING` 从变分恒等式被重新导出。⚠️ 但请看清它是怎么得到的：**右端只用到归一化，完全没有用到本征函数的任何信息**。⟹ 检验通过，而通过得毫无内容。

> **(3) ⛔ 判否：主路 I 的 $\kappa$-形状（作为**路线**，辖域见 §4.4）。** 由 (2) 加上平移不变性得**定理 4**：若对数 Laplace 算子有边界型 Hadamard 公式且常数 $C$ 对算子、对 $k$、对区间普适，则必然 $C\kappa_{k,\beta}^{2}=\frac1{\beta-\alpha}$ **与 $k$ 无关**，于是 $\kappa_e^{2}-\kappa_o^{2}\equiv0$——**$\kappa$ 在模型阶是谱盲的**。四条事实**同时**成立使该路线不能交付 A1(ii)：模型阶零信息（定理 4）· $\kappa$ 的**存在性文献未证**（只有 $\liminf$ 与双边界，`UNVER-LIT-KAPPA-EXIST`）· $\kappa$ 在 $E_N$ 中**原则上测不出**（奇扇区恒 $0$，偶扇区 $\delta$-外推以 $1/\log(1/\delta)$ 收敛）· 精确公式表明**信息在内点** $\gamma_u'(\log n)$ 上。⛔ 本文**没有**证明「不存在任何边界形式的公式」。

> **(4) ⭐ 正面替换：算术坐在 $\gamma'$ 在素数处的值上。** 把 (1) 写开，
> $$a\,\frac{\mathrm d\epsilon}{\mathrm da}=\underbrace{\int_0^{2a}w_\infty(\tau)\,\gamma_u'(\tau)\,\mathrm d\tau}_{\text{阿基米德}}+\underbrace{2\!\!\sum_{1<n\le\lambda^{2}}\!\!\frac{\Lambda(n)}{\sqrt n}\log n\;\gamma_u'(\log n)}_{\text{算术}}+\underbrace{\pm\langle P,u\rangle\langle\mathcal SP,u\rangle}_{\text{秩二极点}},$$
> $w_\infty(\tau)=\frac{\tau e^{\tau/2}}{\sinh\tau}$（$w_\infty(0^{+})=1$），$\mathcal S=\frac12+x\partial_x$。**模型算子恰是 $w_\infty\equiv1$ 的情形**，故 $w_\infty-1$ 度量的正是「真算子离普适对数 Laplace 算子有多远」。⭐ 由 $\gamma_u(0)=1$、$\gamma_u(2a)=0$，**两扇区之间 $-1$ 精确相消**：
> $$a\,\frac{\mathrm d(\epsilon_2-\epsilon_1)}{\mathrm da}=-\int_0^{2a}w_\infty'(\tau)\Delta(\tau)\,\mathrm d\tau+2\!\!\sum_{n\le\lambda^{2}}\!\!\frac{\Lambda(n)}{\sqrt n}\log n\,\Delta'(\log n)+\bigl[\text{pole}_o-\text{pole}_e\bigr],$$
> $\Delta=\gamma_{\xi_o}-\gamma_{\xi_e}$，$\Delta(0)=\Delta(2a)=0$。这与 `A-PW-LEVY-IDENTITY` 是**同一个测度、不同的核**——极限层第二次把算术定位到 $\mu_\lambda$ 的原子上。

> **(5) ⛔ 顺带判否 M10″ 的目标陈述，并给出机制。** 素数幂处 $\lambda$-流的**折角**有闭式：$[\![a\,\mathrm d\epsilon_1/\mathrm da]\!]_{a_n}=-\frac{2\Lambda(n)\log n}{\sqrt n\,L}\bigl(c^{(N)}\bigr)^{2}$，$c^{(N)}=\langle\delta_N,\xi_N\rangle$ 正是 §A.0.2 的端点常数。⟹ **M9″(a) 与 M10″ 确实是同一个量**（计划的猜测成立）。但实测 $c^{(N)}\to0$：$c^{(N)}\sqrt{\log N}$ 在 $N\le1280$ 上几何收敛到非零常数（Aitken 比 $0.535$／$0.541$），而 $c^{(N)}$ 本身的外推持续下滑。⟹ **$c_\eta^{(N)}\to c\ne0$ 为假**，正确的陈述是速率 $c^{(N)}\asymp(\log N)^{-1/2}$——这正是对数 Laplace 边界廓线 $\lvert\log\delta\rvert^{-1/2}$ 的直接后果。**同一个机制同时杀掉 $\kappa$-形状与 M10″。**

---

## CLAIM

> **CLAIM 1（伸缩变分恒等式，`THM`，§2.1–§2.2）** 设 $\Theta$ 为实偶符号，$\mathcal A=M_\Theta$，$a\mapsto\mathsf M_a$ 为 $\mathcal A$ 在 $I_a$ 上的限制（必要时加秩二极点项），$\epsilon(a)$ 为一个单重特征值、$u_a$ 为其单位本征函数。则在 $\Theta$ 不随 $a$ 变的区间上
> $$\frac{\mathrm d\epsilon}{\mathrm da}=\frac1a\bigl\langle u_a,\ i[S,\mathsf M]\,u_a\bigr\rangle=-\frac1a\int_{\mathbb R}t\,\Theta'(t)\lvert\widehat{u_a}(t)\rvert^{2}\mathrm dt,\qquad S=-i\Bigl(x\partial_x+\tfrac12\Bigr).$$
> 在 $E_N$ 上（Galerkin／Ritz 特征值）这是**无条件**的初等等式。

> **CLAIM 2（自相关闭式，`THM`，§2.2）** 对支在 $I_a$ 的实 $u$，$\gamma_u(\tau)=\int_{\mathbb R}\lvert\widehat u(t)\rvert^{2}\cos(t\tau)\mathrm dt$，且在 $\gamma_u$ 可微处 $\gamma_u'(\tau)=-\lim_{T\to\infty}\int_{-T}^{T}t\sin(t\tau)\lvert\widehat u\rvert^{2}\mathrm dt$。于是 CLAIM 1 的右端等于 $\frac1a\int\tau\gamma_u'\,\mathrm d\mu$。对 $u\in E_N$，$\gamma_u,\gamma_u'$ 有显式闭式（§2.2 式 (2.5)(2.6)）。

> **CLAIM 3（模型算子；M9″(a) 的硬约束，`THM`，§3）** $\mathcal L_a$ 的 Lévy 测度是 $\frac{\mathrm d\tau}{2\lvert\tau\rvert}$，故 $t\Theta'\equiv1$ 且 $\frac{\mathrm d\lambda_k}{\mathrm da}=-\frac1a$ **对一切 $k$**，与 `A-LOGLAP-SCALING` 一致（独立佐证：Laptev–Weth, Anal. Math. Phys. 11 (2021) Art. 133, Lemma 2.5，`UNVER-LIT-LW-SCALING`）。**硬约束通过，但右端与本征函数无关。**

> **CLAIM 4（$\kappa$ 在模型阶谱盲，`THM`，§4.1；路线判否的辖域见 §4.4）** 若 $\kappa_{k,\beta}$ 存在且有常数 $C>0$（**对算子、对 $k$、对区间都普适**）使 $\frac{\partial\lambda_k}{\partial\beta}=-C\kappa_{k,\beta}^{2}$，则由平移不变性与 CLAIM 3 必有 $C\kappa_{k,\beta}^{2}=\frac1{\beta-\alpha}$，**与 $k$ 无关**；特别地 $\kappa_e\equiv\kappa_o$，$\int(\kappa_e^{2}-\kappa_o^{2})\equiv0$。⟹ 主路 I 的待证形状在模型阶**携带零信息**，全部内容被推给不小的扰动 $B_\lambda+\Pi$。

> **CLAIM 5（素数幂折角 $=$ 端点常数，`THM`，§5.1）** 设 $n$ 为素数幂、$a_n=\frac12\log n$，$u$ 在 $\pm a$ 连续。则
> $$\Bigl[\!\Bigl[\,a\,\frac{\mathrm d\epsilon}{\mathrm da}\Bigr]\!\Bigr]_{a_n}=2\frac{\Lambda(n)}{\sqrt n}\log n\cdot\gamma_u'(2a_n^{-})=\mp\,2\frac{\Lambda(n)}{\sqrt n}\log n\;u(a_n)^{2}$$
> （$-$ 偶扇区、$+$ 奇扇区）。在 $E_N$ 上偶扇区给 $-\frac{2\Lambda(n)\log n}{\sqrt n\,L}(c^{(N)})^{2}$，奇扇区给 $0$（`A-ENDPOINT-DICTIONARY`(i)）。⟹ **折角非零 $\iff$ 端点常数非零。**

> **CLAIM 6（⛔ 端点常数衰减，`NUM`，§5.2）** $c^{(N)}=\langle\delta_N,\xi_N\rangle\to0$，速率 $(\log N)^{-1/2}$：$\lambda^{2}=2.5$ 时 $c^{(N)}\sqrt{\log N}\to1.6275\times10^{-2}$（Aitken 比 $0.535$），$\lambda^{2}=3.0$ 时 $\to1.2220\times10^{-3}$（比 $0.541$），$N\le1280$。⟹ **M10″ 的目标陈述「$c_\eta^{(N)}\to c\ne0$」为假**；正确的交付是速率。

> **CLAIM 7（扇区差的分解仍带相消，`NUM`＋结构论证，§6）** 在 $\lambda^{2}=3.5$：$a\,\mathrm d(\epsilon_2-\epsilon_1)/\mathrm da=-4.247\times10^{-6}$，而分解式三项为 $+0.14249$（阿基米德）、$+1.30258$（原子）、$-1.44508$（极点差）。⟹ **Hadamard 路线没有治好加性障碍**，它只是把 `A-ADDITIVE-OBSTRUCTION` 抬高了一阶导数。

> **CLAIM 8（模型算子奇扇区常数，`NUM`，§3.3）** $\mathcal L_1$ 于 $(-1,1)$：$\mu_1^{-}=0.86646$（$1/N$-Richardson，$N\le3200$），$\mu_2^{-}=1.70605$。⚠️ 与 `A-LOGLAP-SCALING` 记录的 $\mu_1^{-}=0.86912$ 差 $2.7\times10^{-3}$；偶扇区四位全合（$-0.34400$／$1.36371$／$1.95445$）。奇块的闭式 $\mathsf A^{-}_{ij}=\frac{b_i-b_j}{i-j}-\frac{b_i+b_j}{i+j}$、$\mathsf A^{-}_{ii}=D(i)-\frac{b_i}i$ 本文首次写出。

---

## HYP

1. **(H1)–(H8)** 同 `route-a/legacy/attempts/limit/infdim-unconditional-plan.md`（记号、三块分解、紧预解、PF、控制对象类 $\mathcal B_a$）。特别地 $a=\log\lambda$、$I_a=[-a,a]$、$L=2a$、$P=2\cosh\frac x2$、$N_{\rm vec}=2\sinh\frac x2$、$\mathsf M^{+}=A^{\circ,+}_\lambda+\frac12\lvert P\rangle\langle P\rvert$、$\mathsf M^{-}=A^{\circ,-}_\lambda-\frac12\lvert N_{\rm vec}\rangle\langle N_{\rm vec}\rvert$。
2. **(H11) Fourier 约定** $\widehat u(t)=(2\pi)^{-1/2}\int u(x)e^{-itx}\mathrm dx$（与 `A-LEVY-DIRICHLET` 同）。于是 Plancherel 为等距，且 $\int\lvert\widehat u\rvert^{2}e^{it\tau}\mathrm dt=\gamma_u(\tau)$。
3. **(H12) 分片辖域** 全部导数陈述限于**不含素数幂的开区间** $\lambda^{2}\in(n_0,n_1)$（$n_0,n_1$ 相邻素数幂），那里 $\mu_\lambda$ 与 $C_\lambda$ 不随 $\lambda$ 变（`A-SECTOR-MONOTONE` 引理 15）。跨素数幂的形态见 §5.1。
4. **(H13) 单重性** CLAIM 1 要求 $\epsilon(a)$ 在所论 $a$ 处于其扇区内单重。在 $E_N$ 上这可逐点核验；在极限算子上它对 $\mu_1^{\pm}$ 由 PF 免费（`A-PF-WEAK-VARIANT`），对 $\epsilon_{1,2}$ 则是**所论目标本身的一部分**，故极限版的 CLAIM 1 只在「单重处」陈述，不预设全局单重。
5. **(H14) 极限版的解析性** 极限算子上的 Feynman–Hellmann 需要 $a\mapsto\tilde{\mathsf M}(a)$（拉回到 $L^{2}(I_1)$ 后）是 Kato 意义下的 type (B) 全纯族。本文**不证**它，登记为 `UNVER-TYPEB-SCALED-FAMILY`（与 `A-SCALED-ANALYTIC-FAMILY` `CONJ` 同一件事的型版本）。⟹ **CLAIM 1 在 $E_N$ 上为 `THM`，在极限算子上为 `THM-COND`（前提 (H14)）。**
6. **(H15) 极限版的自相关正则性** CLAIM 2 的极限版需要 $\gamma_{\xi_\lambda}$ 在 $(0,2a]$ 上 $C^{1}$；CLAIM 5 另需 (H15′)（$\gamma_{u_a}'$ 对 $(a,\tau)$ **联合**连续）。它由 $\xi_\lambda\in L^{\infty}(I_a)\cap BV(I_a)$（零延拓后无跳跃）推出，而后者是对数 Laplace 边界正则性的推论——**文献只给了廓线的双边界，未给 $BV$**，登记为 `UNVER-EIGENFN-BV`。
7. **(H16) 数值辖域** 矩阵元由引擎 K（mpmath dps $=30$）装配，谱分解在 float64。$\epsilon_1$ 于 $\lambda^{2}\gtrsim3.7$ 落入噪声底（$\lambda^{2}=4.2$ 处 $\epsilon_1\approx8\times10^{-12}$，其导数的相对核验只到 $8.6\times10^{-2}$）；本文对 $\mathrm d\epsilon_1/\mathrm da$ 的**定量**引用限于 $\lambda^{2}\le3.3$。
8. **(H17) 有限差分** $a$ 方向一律五点中心差分，$h=10^{-4}$。$h$ 不可取大：$\psi_n$ 的素数部分含 $\sin(\pi n\ell/a)$，其五阶 $a$-导数带因子 $(\pi n\ell/a)^{5}$，$h=2\times10^{-3}$ 时截断误差已达 $10^{-3}$ 相对（§8 的 E17-A3 表）。

---

## DEP

**`THM`（可直接作为证明步骤）**

| 记录／出处 | 用处 |
|---|---|
| `A-LEVY-DIRICHLET` `THM` | $\mu_\lambda$ 的显式形式与 $\Theta_\lambda$ 的 Lévy 表示——CLAIM 1 第二个等号的全部内容 |
| `A-SECTOR-MONOTONE` `THM`（引理 15） | (H12)：$\lambda$-流是纯区域变分；本文给出它的精确变分公式 |
| `A-LOGLAP-IDENTIFICATION`、`A-LOGLAP-SCALING` `THM` | CLAIM 3 的对照物 |
| `A-LOGLAP-CLOSED-FORM` `THM`（$b_n$、$D(n)$ 闭式） | §3.3 的模型算子矩阵（偶块）；奇块由同一对标量导出 |
| `A-ENDPOINT-DICTIONARY` `THM` | CLAIM 5：(i) 奇 $\Rightarrow f_\xi(\pm a)=0$；(iii) $\langle\eta,\xi\rangle=L^{1/2}f_\xi(a)$ |
| `A-SIGN-FORMULA` `THM` | 有限维乘积公式——本文要搬运的那个对象；CLAIM 5 是它在极限层的**折角**形式 |
| `A-PW-LEVY-IDENTITY` `THM` | 结构对照：同一测度 $\mu_\lambda$、不同的核 |
| `route-a/papers/polefree-weil-form.md` 的 `PF-GROUND`（只给 $\mu_1^{+}$ 的单重性；$\mu_1^{-}$ 见 `PF-NO-ODD`） | (H13) 对 $\mu_1^{\pm}$ 的单重性 |

**非 `THM`（必须单列）**

| 记录 | 状态 | 说明 |
|---|---|---|
| **(NX)** ＝ `A-STAR-SIMPLE-INF` | `OPEN` | 本文件的目标，未解决 |
| `UNVER-LOGLAP-HADAMARD` | `OPEN`→**本文件结清（以不同形状）** | §2；边界项形式另判否，见 §4 |
| `UNVER-TYPEB-SCALED-FAMILY`（新） | `OPEN` | (H14)；CLAIM 1 极限版的承重前提 |
| `UNVER-EIGENFN-BV`（新） | `OPEN` | (H15) |
| `UNVER-LIT-KAPPA-EXIST`（新） | `OPEN` | $\kappa$ 的极限存在性在文献中未证 |
| `UNVER-LIT-LW-SCALING`（新） | `OPEN` | Laptev–Weth Lemma 2.5 的归一化换算 |
| `UNVER-LIT-POHOZAEV-LOG`（新） | `OPEN` | 对数 Laplace 算子的 Pohozaev／Rellich 恒等式：六篇主文献逐篇否定性核查，均无 |
| `A-SCALED-ANALYTIC-FAMILY` | `CONJ` | (H14) 的算子版本 |
| `A-HADAMARD-SHAPE-NUM` | `NUM`→**本文件辖域更正** | 它的「$\mathrm d\epsilon/\mathrm da=-C\kappa^{2}$ 形状」读法由 §4 判否；「$\lambda$-流是纯区域变分」这一半保留并升格为 CLAIM 1 |
| `A-ADDITIVE-OBSTRUCTION` | `THM` | §6 的形状判据 |
| `A-COMPLETENESS-OBSTRUCTION`（含 Cor 33.2）、`A-ARITHMETIC-DEPENDENT` | `NUM` | 必失检验的校准 |
| `A-FF-FALSIFICATION` | `WARN` | 必失检验 FF |
| M10″ 的目标（§A.0.2「额外的偶性假设」第 2 条） | `OPEN`→**本文件判否其陈述** | CLAIM 6 |

---

## 1. 要解决的问题，与本文件的定位

主路 I（`route-a/legacy/attempts/limit/infdim-unconditional-plan.md` §6.1）的诊断是对的：

$$\epsilon_1=\mu_1^{+}+\frac{m_1^{+}}{2+R}\quad\text{是两个 }O(1)\text{ 量的相消},\qquad\epsilon_1\ \text{却是双指数小的}.$$

它的处方是：既然 `A-SECTOR-MONOTONE` 引理 15 说 $\lambda$-流是**纯区域变分**，就用非局部算子的 Hadamard／Pohozaev 模板，把 $\mathrm d\epsilon/\mathrm da$ 写成**边界项** $-C\kappa^{2}$，再把 A1(ii) 写成 $\int(\kappa_e^{2}-\kappa_o^{2})$ 的符号。

本文件按 §7 的指示**先跑 E17**。结论分三段：

1. 区域变分的**精确公式存在**（§2）；本文由伸缩协变与 Lévy 表示推导该公式，未使用非局部 Hadamard 理论。
2. 该公式在模型算子上**退化为归一化**（§3）。这使 §7 许诺的「必要条件检验」的伸缩自洽检验**通过而无内容**，并进而判否 $\kappa$-形状（§4）。
3. 公式的**算术内容**在 $\gamma'$ 于原子处的值上（§5、§6），这是可用的；但扇区差仍然是 $O(1)$ 相消（§6），故主路 I 作为**加性障碍的解药**失败。按 §8 的止损条款，**回退主路 II**；本文给出回退时应带走的东西（§9.3）。

---

## 2. 定理 1：伸缩变分恒等式

### 2.1 陈述与证明

在 $L^{2}(I_1)$ 上用酉伸缩 $U_a$ 把整族拉回到固定区间：$(U_af)(x)=a^{-1/2}f(x/a)$，$\tilde{\mathsf M}(a):=U_a^{*}\mathsf M_aU_a$。对 Fourier 乘子部分，$U_a^{*}M_\Theta U_a$ 的符号是 $\sigma\mapsto\Theta(\sigma/a)$（一行：$\widehat{U_af}(t)=a^{1/2}\widehat f(at)$）。**这就是「纯区域变分」的可算形式**：$a$ 只出现在符号的伸缩里，试验空间固定。

> **定理 1（伸缩变分恒等式）** 设 (H12)，且 $\epsilon(a)$ 是 $\mathsf M_a$ 的一个单重特征值、$u_a$ 为其实单位本征函数。则
> $$\frac{\mathrm d\epsilon}{\mathrm da}=\Bigl\langle v,\ \partial_a\tilde{\mathsf M}(a)\,v\Bigr\rangle=-\frac1a\int_{\mathbb R}t\,\Theta_\lambda'(t)\,\lvert\widehat{u_a}(t)\rvert^{2}\,\mathrm dt\ +\ \frac1a\,\Xi_{\rm pole}(u_a),\tag{2.1}$$
> $$\Xi_{\rm pole}(u)=\begin{cases}+\langle P,u\rangle\langle\mathcal SP,u\rangle,&\text{偶扇区}\\[2pt]-\langle N_{\rm vec},u\rangle\langle\mathcal SN_{\rm vec},u\rangle,&\text{奇扇区}\end{cases}\qquad \mathcal S=\tfrac12+x\partial_x .$$
> 等价地 $\frac{\mathrm d\epsilon}{\mathrm da}=\frac1a\langle u_a,i[S,\mathsf M]u_a\rangle$，$S=-i(x\partial_x+\frac12)$ 是自伴标度生成元（**virial／Pohozaev 形式**）。
> **状态**：在 $E_N$ 上 `THM`（无条件，初等）；在极限算子上 `THM-COND`，前提 (H14)。

*证明.* **(a) 乘子部分。** $\langle v,\tilde{\mathsf M}(a)v\rangle=\int\Theta_\lambda(\sigma/a)\lvert\widehat v(\sigma)\rvert^{2}\mathrm d\sigma$，故
$$\partial_a\langle v,\tilde{\mathsf M}v\rangle=-\frac1{a}\int\frac\sigma a\,\Theta_\lambda'\Bigl(\frac\sigma a\Bigr)\lvert\widehat v(\sigma)\rvert^{2}\mathrm d\sigma\overset{t=\sigma/a}{=}-\frac1a\int t\,\Theta_\lambda'(t)\,\lvert\widehat{u_a}(t)\rvert^{2}\mathrm dt,$$
用到 $\widehat v(\sigma)=a^{-1/2}\widehat{u_a}(\sigma/a)$。

**(b) 极点部分。** $U_a^{*}\lvert P\rangle\langle P\rvert U_a=\lvert\tilde P_a\rangle\langle\tilde P_a\rvert$，$\tilde P_a(y)=a^{1/2}P(ay)$，故
$$\partial_a\tilde P_a(y)=\tfrac12a^{-1/2}P(ay)+a^{1/2}y\,P'(ay)=\tfrac1a\,\widetilde{(\mathcal SP)}_a(y),$$
于是 $\partial_a\bigl[\tfrac12\langle\tilde P_a,v\rangle^{2}\bigr]=\tfrac1a\langle P,u_a\rangle\langle\mathcal SP,u_a\rangle$。奇扇区同理，带负号。

**(c) Feynman–Hellmann。** 在 $E_N$ 上 $\tilde{\mathsf M}(a)$ 是一族实对称矩阵，单重特征值实解析，$\frac{\mathrm d\epsilon}{\mathrm da}=\langle v,\partial_a\tilde{\mathsf M}v\rangle$（$\langle v,v\rangle\equiv1\Rightarrow\langle v,\partial_av\rangle=0$）。极限算子上同一结论要 (H14)。

**(d) virial 形式。** $S$ 在 Fourier 侧是 $i(t\partial_t+\frac12)$，故 $i[S,M_\Theta]$ 的符号是 $-t\Theta'(t)$；$i[S,\frac12\lvert P\rangle\langle P\rvert]$ 的二次型是 $\langle P,u\rangle\langle\mathcal SP,u\rangle$。$\square$

📌 **两条自洽检验。** (i) 分数 Laplace 算子 $\Theta=\lvert t\rvert^{2s}$：$t\Theta'=2s\Theta$，(2.1) 给 $\frac{\mathrm d\lambda}{\mathrm da}=-\frac{2s\lambda}a$，与 $\lambda_k(a)=a^{-2s}\lambda_k(1)$ 一致。(ii) 对数 Laplace 算子：见 §3。

### 2.2 自相关形式与 $E_N$ 上的闭式

> **引理 2** 设 $u$ 实、支在 $I_a$，$\gamma_u(\tau):=\int u(x)u(x-\tau)\mathrm dx$。则 $\gamma_u$ 偶、支在 $[-2a,2a]$、$\gamma_u(0)=\lVert u\rVert^{2}$、$\gamma_u(\pm2a)=0$，且 $\gamma_u(\tau)=\int\lvert\widehat u(t)\rvert^{2}\cos(t\tau)\mathrm dt$。在 $\gamma_u$ 可微处
> $$\lim_{T\to\infty}\int_{-T}^{T}t\sin(t\tau)\lvert\widehat u(t)\rvert^{2}\mathrm dt=-\gamma_u'(\tau).\tag{2.2}$$

*证明.* 前半由 Plancherel；(2.2) 是对 $\gamma_u(\tau)=\int\lvert\widehat u\rvert^{2}\cos(t\tau)$ 求导（对称截断下可交换）。$\square$

把 `A-LEVY-DIRICHLET` 的 $\Theta_\lambda(t)+C_\lambda=\int(1-\cos t\tau)\mu_\lambda(\mathrm d\tau)$ 求导得 $t\Theta_\lambda'(t)=\int t\tau\sin(t\tau)\mu_\lambda(\mathrm d\tau)$，代入 (2.1) 并用 Fubini ＋ (2.2)：

> **定理 1′（Lévy 配对形式）** 在定理 1 的假设下，
> $$\boxed{\ a\,\frac{\mathrm d\epsilon}{\mathrm da}=\int_{\mathbb R}\tau\,\gamma_u'(\tau)\,\mu_\lambda(\mathrm d\tau)+\Xi_{\rm pole}(u)=\int_0^{2a}\!\!w_\infty(\tau)\gamma_u'(\tau)\mathrm d\tau+2\!\!\!\sum_{1<n\le\lambda^{2}}\!\!\!\frac{\Lambda(n)}{\sqrt n}\log n\;\gamma_u'(\log n)+\Xi_{\rm pole}(u)\ }\tag{2.3}$$
> $$w_\infty(\tau):=2\tau\,\nu_\infty(\tau)=\frac{\tau e^{\tau/2}}{\sinh\tau},\qquad w_\infty(0^{+})=1,\quad w_\infty(\tau)=1+\tfrac\tau2-\tfrac{\tau^{2}}{24}+O(\tau^{3}).$$
> $w_\infty$ 在 $\tau=1.796756$ 取极大 $1.504768$，在 $\tau=4.307262$ 回到 $1$，此后单调降到 $0$（$w_\infty\sim2\tau e^{-\tau/2}$）。

⚠️ **Fubini 的辖域（更正）。** 初稿写「阿基米德项绝对收敛、原子项只条件收敛」，**这个区分是假的**。绝对收敛的只是对 $t$ 的那一重（$t\Theta_{\rm arch}'$ 有界、$\to1$）；Fubini 要的是**双重**积分，而
$$\int_0^\infty\bigl\lvert t\tau\sin(t\tau)\bigr\rvert\,\nu_\infty(\tau)\,\mathrm d\tau\ \asymp\ 2.737\,\lvert t\rvert\qquad(\text{实测 }t=20,80,320:\ 54.74,218.96,875.85),$$
故 $\iint\lvert\cdot\rvert\asymp\int\lvert t\rvert\lvert\widehat u\rvert^{2}=\infty$——**两项同样只是条件收敛**。**正确的论证**：先把 $t$ 截断到 $[-T,T]$，那里由 $\lvert\tau\sin(t\tau)\rvert\le\min\{\lvert\tau\rvert,T\tau^{2}\}$ 与 $\int(\lvert\tau\rvert\wedge\tau^{2})\mu_\lambda(\mathrm d\tau)<\infty$ 得双重积分绝对收敛，Fubini 合法；再令 $T\to\infty$，内层按 (2.2) 收敛到 $-\gamma_u'(\tau)$，外层用控制收敛。在 $E_N$ 上全程良定；极限算子上需 (H15)。

**$E_N$ 上的闭式。** 设 $u=\sum_{\lvert n\rvert\le N}\eta_nV_n$，$V_n=(-1)^nL^{-1/2}e^{i\omega_nx}$，$\omega_n=2\pi n/L$，$\eta_{-n}=\overline{\eta_n}$。置

$$c_n:=\lvert\eta_n\rvert^{2},\qquad g_m:=\sum_{n\ne m}\frac{2\operatorname{Re}(\eta_n\overline{\eta_m})}{n-m}\quad(g_{-m}=-g_m).\tag{2.4}$$

则**逐项可算**：

$$\gamma_u(\tau)=\frac{L-\tau}L\sum_{n}c_n\cos(\omega_n\tau)+\frac1{2\pi}\sum_ng_n\sin(\omega_n\tau),\tag{2.5}$$
$$\gamma_u'(\tau)=\frac1L\Bigl[-\sum_nc_n\cos(\omega_n\tau)-(L-\tau)\sum_nc_n\omega_n\sin(\omega_n\tau)+\sum_nn\,g_n\cos(\omega_n\tau)\Bigr]\qquad(0\le\tau\le L).\tag{2.6}$$

*证明.* 直接代入 $\int_{-a+\tau}^{a}e^{i\omega_kx}\mathrm dx=\frac{(-1)^{k}(1-e^{i\omega_k\tau})}{i\omega_k}$（$k\ne0$）、$=L-\tau$（$k=0$），$(-1)^{n-m}$ 被 $V_n$ 的符号吸收。$\square$
（(2.5)(2.6) 与 $4000$ 点 Gauss–Legendre 的实空间自相关逐位吻合，见 §8。）

### 2.3 相消是结构性的：归一化恒等式

由 $\gamma_u(0)=1$、$\gamma_u(2a)=0$：

$$\int_0^{2a}\gamma_u'(\tau)\,\mathrm d\tau=-1\qquad\textbf{对每个支在 }I_a\textbf{ 的单位向量}.\tag{2.7}$$

于是 (2.3) 可写成

$$a\,\frac{\mathrm d\epsilon}{\mathrm da}=-1+\int_0^{2a}\bigl(w_\infty(\tau)-1\bigr)\gamma_u'(\tau)\mathrm d\tau+2\!\!\sum_{n\le\lambda^{2}}\!\!\frac{\Lambda(n)}{\sqrt n}\log n\,\gamma_u'(\log n)+\Xi_{\rm pole}(u),\tag{2.8}$$

**两扇区相减时 $-1$ 精确消去**，且由 $\Delta(0)=\Delta(2a)=0$ 可分部积分：

$$\boxed{\ a\,\frac{\mathrm d(\epsilon_2-\epsilon_1)}{\mathrm da}=-\int_0^{2a}\!\!w_\infty'(\tau)\,\Delta(\tau)\,\mathrm d\tau+2\!\!\sum_{n\le\lambda^{2}}\!\!\frac{\Lambda(n)}{\sqrt n}\log n\;\Delta'(\log n)+\bigl[\Xi_{\rm pole}(\xi_o)-\Xi_{\rm pole}(\xi_e)\bigr]\ }\tag{2.9}$$

$\Delta:=\gamma_{\xi_o}-\gamma_{\xi_e}$。**这是本文件想要的那种形状**：前两项完全不含 $O(1)$ 的归一化残留。⚠️ 第三项不然——见 §6。

### 2.4 数值核验（E17-A）

表在 `route-a/legacy/attempts/limit/scaling-variation-sign-formula.out.txt`（E17-A）。核验的是
$$\frac{\mathrm d\epsilon}{\mathrm da}\Big|_{\text{五点差分的特征值}}\quad\text{vs}\quad\text{(2.3) 的右端}.$$

| 族 | $\lambda^{2}$ | 相对差（去极点 · 偶／奇） | 相对差（带极点 · 偶／奇） |
|---|---|---|---|
| 真素数 | $1.50$ | $6.40\times10^{-13}$ ／ $6.79\times10^{-13}$ | $2.00\times10^{-12}$ ／ $8.77\times10^{-13}$ |
| 真素数 | $2.30$ | $4.01\times10^{-10}$ ／ $6.22\times10^{-8}$ | $1.47\times10^{-9}$ ／ $6.41\times10^{-8}$ |
| 真素数 | $2.90$ | $3.00\times10^{-10}$ ／ $1.18\times10^{-9}$ | $1.12\times10^{-7}$ ／ $4.40\times10^{-9}$ |
| 真素数 | $3.30$ | $4.18\times10^{-9}$ ／ $7.97\times10^{-8}$ | $5.02\times10^{-5}$ ／ $1.81\times10^{-7}$ |
| 纯阿基米德 | $2.30$ | $4.29\times10^{-13}$ ／ $5.52\times10^{-13}$ | $2.48\times10^{-12}$ ／ $6.01\times10^{-13}$ |
| Beurling $\ell=\log2.37$ | $2.30$ | $4.29\times10^{-13}$ ／ $5.52\times10^{-13}$ | $2.48\times10^{-12}$ ／ $6.01\times10^{-13}$ |

（$N=100,140$ 两档同结论；$\lambda^{2}=3.30$ 偶扇区的 $5.0\times10^{-5}$ 是 $\mathrm d\epsilon_1/\mathrm da\approx-1.44\times10^{-7}$ 的噪声底，见 (H16)。⚠️ Beurling $\ell=\log2.37$ 在 $\lambda^{2}=2.30<2.37$ 时原子尚未进入窗口，故与纯阿基米德**逐位相同**——这不是巧合，是 `A-SECTOR-MONOTONE` 引理 15。）

⚠️ **残差是差分格式，不是恒等式。** E17-A3 固定 $\lambda^{2}=2.30$、$N=100$，把 $h$ 从 $8\times10^{-3}$ 降到 $10^{-4}$：差分值单调趋向 (2.3) 的**无 $h$** 值，相对差从 $3.56\times10^{-3}$ 降到 $1.91\times10^{-8}$，斜率与 $h^{4}$ 一致。这同时解释了 (H17)。

---

## 3. 定理 1 在模型算子上：硬约束通过，而且是空的

### 3.1 $w_\infty\equiv1$

> **定理 2** $\log\lvert t\rvert$ 的 Lévy 测度是 $\frac{\mathrm d\tau}{2\lvert\tau\rvert}$（即 $w\equiv1$），故 $t\,\frac{\mathrm d}{\mathrm dt}\log\lvert t\rvert=1$，而 (2.3) 给
> $$a\,\frac{\mathrm d\lambda_k}{\mathrm da}=\int_0^{2a}\gamma_{\varphi_k}'(\tau)\,\mathrm d\tau\overset{(2.7)}{=}-\lVert\varphi_k\rVert^{2}=-1\qquad\textbf{对一切 }k .$$

这正是 `A-LOGLAP-SCALING`（$\lambda_k(a)=\lambda_k(1)-\log a$）与 M9″(a) 点名的硬约束 $C\kappa_k^{2}=1/a$。**检验通过。**

📌 独立佐证：Laptev–Weth, Anal. Math. Phys. **11** (2021) Art. 133, **Lemma 2.5** 给 $\lambda_k(R\Omega)=\lambda_k(\Omega)-\log R$ 对一切 $k$（该文用 $\tfrac12L_\Delta$，归一化换算未逐字核，`UNVER-LIT-LW-SCALING`）。

### 3.2 为什么这次「通过」不是好消息

看 (2.7)：右端 $-\lVert\varphi_k\rVert^{2}$ **只用了归一化**。⟹ 对模型算子，$\mathrm d\lambda_k/\mathrm da$ 对本征函数的形状**完全不敏感**。于是任何把它写成「某个泛函 $F[\varphi_k]$」的公式，都只能是一个**在单位球面上取常值**的泛函。$\kappa^{2}$ 若是这样的泛函，它就不携带谱信息；若不是，边界公式就不成立。这正是 §4 的二择一。

⟹ **§7 说 (a) 的伸缩自洽检验「必要条件检验」。该检验判否了自身所针对的那条路线。**

### 3.3 模型算子两个宇称块（含奇块闭式）`NUM`

沿用 `A-LOGLAP-CLOSED-FORM` 的两条标量 $b_n=\frac{\mathrm{Si}(2\pi n)}{2\pi}$、$D(n)=\log(\pi n)-\mathrm{Ci}(2\pi n)$（$b_0=0$，$D(0)=1-\gamma_{\rm E}-\log2$）。在端点中心基下

$$\mathsf A^{+}_{ij}=\frac{b_i-b_j}{i-j}+\frac{b_i+b_j}{i+j},\quad \mathsf A^{+}_{ii}=D(i)+\frac{b_i}i;\qquad
\boxed{\ \mathsf A^{-}_{ij}=\frac{b_i-b_j}{i-j}-\frac{b_i+b_j}{i+j},\quad \mathsf A^{-}_{ii}=D(i)-\frac{b_i}i\ }$$

（奇块由 $Q(i,j)-Q(i,-j)$ 与 $\tau_{-n}=-\tau_n$ 得出，本文首次写出。）实测（$N=400,800,1600,3200$，$1/N$-Richardson）：

| | $\mu_1^{+}$ | $\mu_2^{+}$ | $\mu_3^{+}$ | $\mu_1^{-}$ | $\mu_2^{-}$ |
|---|---|---|---|---|---|
| 本文（外推） | $-0.34400$ | $1.36371$ | $1.95445$ | $\mathbf{0.86646}$ | $1.70605$ |
| `A-LOGLAP-SCALING` 记录 | $-0.34395$ | $1.36381$ | $1.95460$ | $\mathbf{0.86912}$ | — |

⚠️ **偶扇区三位全合，奇扇区差 $2.7\times10^{-3}$。** 奇块的 Ritz 收敛是 $O(1/N)$ 且单调下降（$0.867348\to0.866911\to0.866689\to0.866576$，增量比 $\approx0.51$），故 $0.86912$ 很可能是**未外推的小 $N$ 值**。登记为 `A-LOGLAP-ODD-CONSTANT-NUM` 并在 `A-LOGLAP-SCALING` 的 `note` 里点名；⛔ **不改动原记录的结论**，两值并列，复算命令见 §8。

---

## 4. ⛔ 判否：主路 I 的 $\kappa$-形状

### 4.1 二择一（定理 4）

> **定理 4（模型算子上 $\kappa$ 是谱盲的）** `THM`　设 $\kappa_{k,\beta}:=\lim_{\delta\downarrow0}\varphi_k(\beta-\delta)\sqrt{\lvert\log\delta\rvert}$ 对 $\mathcal L_{(\alpha,\beta)}$ 的每个单重特征值**存在**，且存在常数 $C>0$，**不依赖 $k$、也不依赖区间**，使
> $$\frac{\partial\lambda_k}{\partial\beta}=-C\,\kappa_{k,\beta}^{2}\qquad\text{对每个有界区间 }(\alpha,\beta)\text{ 与每个 }k .$$
> 则 $C\,\kappa_{k,\beta}^{2}=\dfrac1{\beta-\alpha}$，**与 $k$ 无关**。特别地在对称区间上 $\kappa_e=\kappa_o$，故 $\kappa_e^{2}-\kappa_o^{2}\equiv0$。

*证明.* $\mathcal L$ 平移不变，故 $\lambda_k(\alpha,\beta)=\Lambda_k(\ell)$，$\ell=\beta-\alpha$；链式法则给 $\frac{\partial\lambda_k}{\partial\beta}=\Lambda_k'(\ell)$（而 $\frac{\partial\lambda_k}{\partial\alpha}=-\Lambda_k'(\ell)$）。由定理 2（等价地 `A-LOGLAP-SCALING`）$\Lambda_k(\ell)=\Lambda_k(\ell_0)-\log(\ell/\ell_0)$，故 $\Lambda_k'(\ell)=-\frac1\ell$。$\square$

📌 **与 §3.1 的自洽**：对称区间上两端同时动，$\frac{\mathrm d\lambda_k}{\mathrm da}=\frac{\partial\lambda_k}{\partial\beta}-\frac{\partial\lambda_k}{\partial\alpha}=-\frac2\ell=-\frac1a$ ✓；M9″(a) 写的 $C\kappa_k^{2}=\frac1a$ 是**两端合计**的写法。⛔ 初稿此处把 $\frac{\partial\lambda_k}{\partial\beta}$ 写成 $\frac12\frac{\mathrm d\lambda_k}{\mathrm d\ell}$，多了一个 $\frac12$，已更正（定性结论不变）。

> **推论 4.1（$\kappa$-差在模型阶恒为零）** 在定理 4 的前提下，主路 I 的交付式
> $$\epsilon_2(\lambda)-\epsilon_1(\lambda)=C\int_{a_0}^{a}\bigl(\kappa_e(s)^{2}-\kappa_o(s)^{2}\bigr)\mathrm ds+(\epsilon_2-\epsilon_1)(a_0)$$
> 在模型算子上**恒等于锚点值**。⚠️ 这本身**不是矛盾**：模型算子的 $\mu_1^{-}-\mu_1^{+}$ 本来就是常数（两个本征值同时平移 $-\log a$），所以「塌成锚点」与模型算子完全自洽。⛔ **初稿说它与 `A-ARITHMETIC-DEPENDENT` 矛盾，是范畴混用**（后者说的是**真算子**），已更正。**真正的内容是**：$\kappa_e^{2}-\kappa_o^{2}$ 在模型阶**携带零信息**，于是 A1(ii) 的全部内容都要由 $B_\lambda+\Pi$ 对 $\kappa$ 的修正承担——而 $\lVert B_\lambda\rVert\sim4\lambda$ **不是小量**（`A-LOGLAP-IDENTIFICATION`）。⟹ **$\kappa$-形状把一个双指数小量写成两个几乎相等的端点系数之差，正是它本来要治的那个病。**

> **推论 4.2（真算子上 $\mathrm d\epsilon/\mathrm da$ 看得见内点）** 由 (2.3)，真算子的 $a\,\mathrm d\epsilon/\mathrm da$ 含项 $2\sum_nc_n\log n\,\gamma_u'(\log n)$——$\gamma_u'$ 在**内点** $\log n<2a$ 的值；实测它占 $a\,\mathrm d\epsilon/\mathrm da$ 的 $30\%$–$60\%$（§2.4 的 `prime` 列：$\lambda^{2}=3.30$ 偶扇区去极点 $-2.1020$（阿基米德）$-2.8258$（原子））。⚠️ **这是论证，不是证明**：它在**同一条本征函数轨道**上比较两个泛函，$u$ 不自由，故原则上某个边界泛函仍可能在该轨道上数值重合。诚实的陈述见 §4.4。

### 4.4 ⚠️ 判否的精确辖域（不得过度宣称）

定理 4 只对**模型算子** $\mathcal L$ 成立，且多一条承重假设：**$C$ 对算子普适**。若允许 $C$ 依赖**算子**（文献里分数 Laplace 的 Hadamard 常数本来就是 $C(s)=2\Gamma(1+s)^{2}$），定理 4 对真算子 $A_\lambda$ **零信息**；若只允许它依赖 $\lambda$ 或区间，则救不活（证明在固定 $\ell$ 处即完成）；若允许它依赖 $k$，前提直接为假、二择一退化为同义反复。此外，若 $\kappa_{k,\beta}$ **不存在**（§4.2），定理 4 是空真。

⟹ **本文判否的是主路 I 这条「路线」，不是「$\mathrm d\epsilon/\mathrm da=-C\kappa^{2}$ 作为恒等式必假」。** 精确地说，下列四条**同时**成立，使该路线不可能交付 A1(ii)：

1. **模型阶零信息**（定理 4 ＋ 推论 4.1，`THM`）：在 $\mathcal L$ 上 $\kappa$ 与 $k$ 无关，$\kappa_e^{2}-\kappa_o^{2}\equiv0$，全部内容被推给一个**不小**的扰动。
2. **对象未知存在**（§4.2，文献）：$\kappa$ 的极限在文献中只有 $\liminf$ 与双边界。
3. **对象不可测**（§4.3，`THM`＋`NUM`）：$\kappa_o^{(N)}\equiv0$（`A-ENDPOINT-DICTIONARY`(i)），$\kappa_e$ 的 $\delta$-外推以 $1/\log(1/\delta)$ 收敛。
4. **信息在别处**（定理 1′，`THM`）：精确公式的算术内容在 $\gamma_u'(\log n)$ 上，是**内点**量。

⛔ **不在辖域内**：本文**没有**证明「不存在任何以边界数据表出 $\mathrm d\epsilon/\mathrm da$ 的公式」。

### 4.2 第二条独立理由：$\kappa$ 的存在性未证

本文件文献检索（§7.3）核到：Hernández-Santamaría–López Ríos–Saldaña, arXiv:2401.18033v2（DCDS, DOI 10.3934/dcds.2024084）给的是**双边界与 $\liminf$**：$\lvert u\rvert\le C\ell^{1/2}(\mathrm{dist})$，球上扭转函数 $c^{-1}\ell^{1/2}\le\tau\le c\,\ell^{1/2}$，以及 $\liminf_{t\to0^{+}}\tau/\ell^{1/2}(t)>0$。**没有任何「极限存在」的陈述。** Pollastro–Soave（arXiv:2407.11718）的 Hopf 型引理同样只给 $\liminf$，且明写该 $\liminf$ 可能为 $+\infty$。⟹ 主路 I 的承重对象 $\kappa$ **在文献里还不是一个已知存在的数**（`UNVER-LIT-KAPPA-EXIST` `OPEN`）。

### 4.3 第三条独立理由：$\kappa$ 在 $E_N$ 中原则上测不出（E17-C）

E17 原定的第一个动作是「$\kappa_e,\kappa_o$ 对 $(\delta,N)$ 双重外推」。它**不可执行**，而且不是精度问题：

- **奇扇区恒为零。** `A-ENDPOINT-DICTIONARY`(i) `THM`：$E_N$ 中每个奇函数在 $\pm a$ 取零。故 $\kappa_o^{(N)}=0$ 对**一切** $N$，实测廓线是 $O(\delta)$ 而非 $O(\lvert\log\delta\rvert^{-1/2})$（$\delta=10^{-1},10^{-2},\dots,10^{-5}$ 处 $0.3456,0.0494,0.0062,0.00064,0.00007$，$N=3200$）。
- **偶扇区固定 $N$ 下发散。** 有限余弦和在端点取非零值，故 $\varphi^{(N)}(a-\delta)\sqrt{\lvert\log\delta\rvert}\to\infty$（$\delta\downarrow0$，$N$ 固定）。实测在 $\delta\in[10^{-2},10^{-5}]$ 上不收敛而游走（$N=3200$：$0.7323,0.7232,0.7052,0.7774$）。
- **纵使换基底也不行。** 廓线的修正是 $\kappa\lvert\log\delta\rvert^{-1/2}(1+O(1/\lvert\log\delta\rvert))$，故 $\delta\to0$ 的**收敛速率是 $1/\log(1/\delta)$**：$\delta=10^{-6}$ 时系统误差已有 $7\%$，要三位有效数字需 $\delta\lesssim e^{-1000}$。

⟹ **E17 的止损条款（「若 $C$ 两扇区不同则主路 I 作废」）技术上没有触发——因为那个测量做不出来。真正触发的是定理 4。** 登记 `BLOCKED-A-KAPPA-SIGN-FORMULA`。

---

## 5. ⭐ 素数幂处的折角 $=$ 端点常数（M9″ 与 M10″ 是同一个量）

### 5.1 定理 5

$\gamma_u$ 在支集右端的行为由 $u$ 的两个端点值决定：$\gamma_u(2a-\eta)=\eta\,u(a)u(-a)+o(\eta)$，故

$$\gamma_u'(2a^{-})=-u(a)\,u(-a)=\begin{cases}-u(a)^{2},&u\text{ 偶}\\ +u(a)^{2},&u\text{ 奇}.\end{cases}\tag{5.1}$$

📌 **先排除别的不连续来源。** 在 $\lambda^{2}=n$ 处符号 $\Theta_\lambda$ 确实跳了一项 $-2c_n\cos(t\log n)$（常数 $C_\lambda$ 同时跳 $2c_n$，已被 $\Theta_\lambda$ 吸收）。但该项对应的算子是 $-c_n(T_{\log n}+T_{-\log n})\vert_{I_{a_n}}$，而 $\log n=2a_n$ 时平移把 $I_{a_n}$ 整个移出自身，**它恒等于零算子**——这正是 `A-SECTOR-MONOTONE` 引理 15 的内容。⟹ **算子族在 $a_n$ 处连续**，$\epsilon$ 连续；归一化、$\Xi_{\rm pole}$ 与积分上限 $2a$ 也都连续。**唯一的不连续在导数，且只来自原子项。**

> **定理 5（折角公式）** `THM`（在 $E_N$ 上；极限版另需 (H15′)：$\gamma_{u_a}'(\tau)$ 在 $(a,\tau)\to(a_n^{+},2a_n^{-})$ 处**联合**连续——比 (H15) 的 $\gamma\in C^{1}$ 强；$E_N$ 上由 (2.6) 的有限三角和立得）　设 $n$ 为素数幂、$a_n=\frac12\log n$。则 (2.3) 的原子项在 $a<a_n$ 处为零（$\log n>2a$，$\gamma_u\equiv0$），在 $a>a_n$ 处为 $2c_n\log n\,\gamma_u'(\log n)$，故
> $$\Bigl[\!\Bigl[\,a\,\frac{\mathrm d\epsilon}{\mathrm da}\,\Bigr]\!\Bigr]_{a_n}=2\frac{\Lambda(n)}{\sqrt n}\log n\cdot\gamma_u'(2a_n^{-})\overset{(5.1)}{=}\mp\,2\frac{\Lambda(n)}{\sqrt n}\log n\;u(a_n)^{2}.$$
> 用 `A-ENDPOINT-DICTIONARY`(iii) 的 $c=L^{1/2}\xi_e(a)$：
> $$\boxed{\ \Bigl[\!\Bigl[\,a\,\frac{\mathrm d\epsilon_1}{\mathrm da}\,\Bigr]\!\Bigr]_{a_n}=-\,\frac{2\Lambda(n)\log n}{\sqrt n\;L}\,c^{2},\qquad \Bigl[\!\Bigl[\,a\,\frac{\mathrm d\epsilon_2}{\mathrm da}\,\Bigr]\!\Bigr]_{a_n}=+\,2\frac{\Lambda(n)}{\sqrt n}\log n\;\xi_o(a_n)^{2}\ }$$
> 于是 $\bigl[\!\bigl[a\frac{\mathrm d}{\mathrm da}(\epsilon_2-\epsilon_1)\bigr]\!\bigr]_{a_n}=2\frac{\Lambda(n)}{\sqrt n}\log n\bigl(\xi_o(a_n)^{2}+\xi_e(a_n)^{2}\bigr)\ \ge0$。

📌 **这是有限维符号公式在极限层的对应物，而且它是乘性的**：一个**正的算术权** $\Lambda(n)n^{-1/2}\log n$ 乘一个**平方**。⟹ 计划 §7 的连边「M9″(a) 与 M10″ 很可能是同一个技术问题」**成立**，且有精确形式：**折角非零 $\iff$ 端点常数非零。**

⚠️ **辖域修订（计划 §6.1 风险 (c)）。** 计划把「$\mathrm d\epsilon/\mathrm da$ 在素数幂处有跳跃」当作既成事实。定理 5 说：跳跃的大小**恰是端点值的平方**，而极限算子的本征函数在端点取零（廓线 $\lvert\log\delta\rvert^{-1/2}$）。⟹ **极限算子上 $\mathrm d\epsilon/\mathrm da$ 跨素数幂是连续的（但不光滑）**；有限 $N$ 观察到的跳跃是 Galerkin 端点值的产物，随 $N$ 以 $1/\log N$ 消失。积分公式**不必分片写**（但导数仍只分片实解析）。

### 5.2 ⛔ 端点常数的实测：$c^{(N)}\to0$（E17-H）

$c^{(N)}=\langle\delta_N,\xi_N\rangle$，$\delta_N=\sum_{\lvert n\rvert\le N}U_n$（§A.0.2 的定义，$\lVert\delta_N\rVert=\sqrt{2N+1}$）。实测（引擎 K，$N\le1280$）：

| $N$ | $20$ | $40$ | $80$ | $160$ | $320$ | $640$ | $1280$ |
|---|---|---|---|---|---|---|---|
| $c^{(N)}$（$\lambda^{2}=2.5$） | $0.011000$ | $0.009311$ | $0.008199$ | $0.007438$ | $0.006884$ | $0.006457$ | $0.006112$ |
| $c^{(N)}\sqrt{\log N}$ | $0.019039$ | $0.017883$ | $0.017162$ | $0.016755$ | $0.016533$ | $0.016413$ | $0.016349$ |
| $c^{(N)}$（$\lambda^{2}=3.0$） | $1.0483\!\times\!10^{-3}$ | $8.388\!\times\!10^{-4}$ | $6.879\!\times\!10^{-4}$ | $5.950\!\times\!10^{-4}$ | $5.354\!\times\!10^{-4}$ | $4.943\!\times\!10^{-4}$ | $4.639\!\times\!10^{-4}$ |
| $c^{(N)}\sqrt{\log N}$ | $1.8144\!\times\!10^{-3}$ | $1.6111\!\times\!10^{-3}$ | $1.4401\!\times\!10^{-3}$ | $1.3404\!\times\!10^{-3}$ | $1.2860\!\times\!10^{-3}$ | $1.2566\!\times\!10^{-3}$ | $1.2407\!\times\!10^{-3}$ |

**两种假设的判别**：对 $c^{(N)}$ 本身作 Aitken 外推得 $c_\infty=4.67\times10^{-3}$（比 $0.808$）与 $3.76\times10^{-4}$（比 $0.742$）——**比值不稳定、外推值随窗口持续下滑**；对 $c^{(N)}\sqrt{\log N}$ 作同样的外推得 $1.62752\times10^{-2}$（比 $\mathbf{0.535}$）与 $1.22201\times10^{-3}$（比 $\mathbf{0.541}$）——**两个 $\lambda$ 上比值一致且接近 $2^{-0.9}$，即修正是 $O(N^{-0.9})$**。

⟹ **$c^{(N)}\asymp(\log N)^{-1/2}\to0$。** 这与对数 Laplace 边界廓线严格一致：$c^{(N)}=L^{1/2}S_N\xi_\lambda(a)$ 是 Fourier 部分和在端点的值，而 $\xi_\lambda$ 的周期化在该点连续、取值 $0$、连续模为 $\asymp\lvert\log\delta\rvert^{-1/2}$，故 $S_N\xi_\lambda(a)\asymp(\log N)^{-1/2}$。

> ⛔ **判否** M10″ 的目标陈述「$c_\eta^{(N)}\to c\ne0$」（§A.0.2「额外的偶性假设」第 2 条）。登记 `A-ENDPOINT-CONSTANT-DECAY-NUM` `NUM` ＋ `BLOCKED-A-ENDPOINT-CONSTANT-LIMIT` `WARN`。
> **封死了哪一类**：一切把 `CCM25` 的正规化 $\langle\delta_N,\xi\rangle=1$ 当作**有极限**来取的论证。$\delta_N$ 随 $N$ 变且范数发散，$\xi_\lambda$ 在端点取零——**两件事都必须进正规化**，正确的交付是 $c^{(N)}\sqrt{\log N}$ 的极限（它才可能非零，且按定理 4 的二择一它就是 $\kappa_e$ 的一个常数倍）。
> ⚠️ **辖域**：本条不触动 `A-ENDPOINT-EQUIVALENCE`、`A-ENDPOINT-NONVANISHING`、`A-ENDPOINT-ALGEBRAIC`——它们都是**固定 $N$** 的陈述，实测 $c^{(N)}>0$ 处处，与它们相容。被判否的只有**极限**那一句。
> ⚠️ 与 `CCM25` 原文的正规化是否逐字一致，未逐行核：登记 `UNVER-L1-NORMALISATION` `OPEN`。

---

## 6. 扇区差：分解，以及它仍然带着的相消（E17-D）

(2.9) 的三项实测（$N=140$，真素数）：

| $\lambda^{2}$ | $\epsilon_2-\epsilon_1$ | $a\,\mathrm d(\epsilon_2-\epsilon_1)/\mathrm da$ | 阿基米德 $-\int w_\infty'\Delta$ | 原子 | 极点差 | 三项之和 |
|---|---|---|---|---|---|---|
| $1.50$ | $5.3214\times10^{-1}$ | $-6.70725\times10^{-1}$ | $+8.8689\times10^{-2}$ | $0$ | $-7.59414\times10^{-1}$ | $-6.70725\times10^{-1}$ |
| $2.20$ | $1.7656\times10^{-2}$ | $-2.14005\times10^{-1}$ | $+1.28685\times10^{-1}$ | $+8.87094\times10^{-1}$ | $-1.22978$ | $-2.14005\times10^{-1}$ |
| $2.50$ | $1.7219\times10^{-3}$ | $-3.50159\times10^{-2}$ | $+1.33957\times10^{-1}$ | $+1.14222$ | $-1.31119$ | $-3.50159\times10^{-2}$ |
| $2.90$ | $3.4870\times10^{-5}$ | $-8.20831\times10^{-4}$ | $+1.38118\times10^{-1}$ | $+1.23749$ | $-1.37643$ | $-8.20831\times10^{-4}$ |
| $3.50$ | $9.6519\times10^{-8}$ | $-4.24691\times10^{-6}$ | $+1.42490\times10^{-1}$ | $+1.30258$ | $-1.44508$ | $-4.24691\times10^{-6}$ |

（$\lambda^{2}$ 一律避开素数幂，见 (H12)；末列与第三列在全部五行**逐位**相符。）

**读法（三条）**：

1. **阿基米德项正、稳、小**：$0.08869\to0.14249$，随 $\lambda$ 单调上升；$\max\lvert\Delta\rvert\approx0.74$ 几乎不随 $\lambda$ 变（$0.7419,0.7442,0.7423,0.7402$）。它是 (2.9) 中**唯一**在函数域上消失的一项（那里 $\mu$ 无连续部分，$w_\infty'\equiv0$）——`A-FF-FALSIFICATION` 要求的 $\nu_\infty$ 承重处，就是它。
2. **原子项正、且随 $\lambda$ 增长**：$0\to1.30258$。算术的全部内容在 $\Delta'(\log n)$ 的值上。
3. ⛔ **极点差把前两项吃干净**：$\lambda^{2}=3.5$ 时 $(0.142490+1.302580)-1.445075=-4.25\times10^{-6}$，**十位相消**。

> **结论（CLAIM 7）** `NUM`＋结构论证：把 $\lambda$-流写成精确区域变分**没有**治好加性障碍——它把 `A-ADDITIVE-OBSTRUCTION` 从 $\epsilon_1=\mu_1^{+}+\frac{m_1^{+}}{2+R}$ 抬到了 $a\,\mathrm d\epsilon/\mathrm da=(\text{Lévy 配对})+(\text{极点})$。**病灶是同一个**：秩二极点项在两个扇区不对称，而它的 $O(1)$ 大小由 $\lVert P\rVert^{2},\lVert N_{\rm vec}\rVert^{2}$ 决定，与目标量的双指数小无关。
> 登记 `BLOCKED-A-HADAMARD-CURES-ADDITIVE` `WARN`。**封死了哪一类**：一切「把 $\epsilon_2-\epsilon_1$ 换成它的 $a$-导数就能绕开相消」的提案。导数侧的相消**不比原量轻**，因为 (2.7) 只消掉了归一化那一份，极点那一份原样保留。

---

## 7. 必失检验

### 7.1 两族控制对象上的交叉点（E17-I）

$N=140$，$\lambda^{2}\in[1.6,4.4]$ 网格 $57$ 点 ＋ 二分：

| 族 | 交叉点 $\lambda_c^{2}$（$\epsilon_1=\epsilon_2$） | A1(ii) 为假的区间（网格） |
|---|---|---|
| 纯阿基米德 | $2.1030496$ | $[2.150,4.400]$（全程） |
| Beurling $\ell=\log2.2$ | $2.1030496$，$3.0475592$，$3.5500923$ | 同上 |
| Beurling $\ell=\log2.37$ | $2.1030496$，$3.2805384$，$3.9448477$ | 同上 |
| Beurling $\ell=\log2.6$ | $2.1030496$，$3.6514499$ | $[2.150,3.650]$ |
| 真素数 | **无**（$\epsilon_2-\epsilon_1>0$ 全程） | 空 |

（语料 `A-SIMPLICITY-CODIM`／M7′ 表记 $2.1024760$，$N=200$；本文 $N=140$，差 $5.7\times10^{-4}$，与奇侧 $O(1/N)$ 的 Ritz 速率相符。三个 Beurling 单原子族在 $\lambda^{2}<e^{\ell}$ 之前与纯阿基米德**逐字相同**，故第一个交叉点同址；原子进入后 $\epsilon_2-\epsilon_1$ 被推回正值又落下，于是**每族各多出一到两个交叉点**——这就是计划 §7 说的「三个 Beurling 交叉点」，本文件首次定位。⚠️ 早先只做二分的写法会漏掉它们：$\epsilon_2-\epsilon_1$ 在 $[1.6,4.4]$ 两端同号。）

### 7.2 定理 1／定理 1′ 在交叉点处**照样成立**——这正是它们必须失败的方式

在 $\lambda_c^{2}=2.102476$（纯阿基米德，A1(ii) 在此为假）处，(2.3) 的两端相对差 $9.3\times10^{-8}$（偶）与 $2.9\times10^{-13}$（奇）。在三个 Beurling 族的 $\lambda^{2}=2.30$ 处同样成立（$10^{-8}$–$10^{-13}$）。

> ⚠️ **这不是检验失败，而是检验的正确结果。** 定理 1／1′ 是**恒等式**，对任何 Lévy 测度成立，因此它**算术盲**。按 `A-COMPLETENESS-OBSTRUCTION` Cor 33.2，这恰恰说明：本文的公式**本身**不可能证出 A1(ii)；能承载算术的只能是它右端那些**被计算的量**——$\Delta'(\log n)$ 与 $\gamma_u'(\log n)$。⟹ 与完备性障碍相容 ✓，且指出了唯一允许的下一步形状。

### 7.3 函数域（检验 FF）

在 $C/\mathbb F_q$ 上，Lévy 测度**没有连续部分**，原子落在格 $\log q\cdot\mathbb Z$ 上。于是 (2.9) 的第一项 $-\int_0^{2a}w_\infty'\Delta\,\mathrm d\tau$ **整项消失**（$w_\infty'\equiv0$），只剩原子项与极点差。

⟹ **任何只用 (2.9) 的原子项的论证，在函数域上逐字成立，因而在 $n>n_*$ 处证出假命题**（`A-FF-A1-VERDICT` `THM`）。**$\nu_\infty>0$ 处处必须经由 $-\int w_\infty'\Delta$ 承重**——而 §6 的表给出它的实测大小（$0.0887\to0.1425$，$\lambda^{2}=1.5\to3.5$），**这是本语料第一次把那条结构性必要条件落到一个显式的、可算的量上**。⟹ 检验 FF 通过 ✓。

### 7.4 文献检索结果（`UNVER-LIT-*`）

本文件按计划 §6.1 风险 (a) 先做了检索。核心结论：**对数 Laplace 算子的 Pohozaev／Rellich–Nečas／virial／Hadamard 恒等式在文献中确实不存在**（逐篇否定性核查：Chen–Weth arXiv:1710.03416；Hernández-Santamaría 等 arXiv:2401.18033；arXiv:2605.13513；arXiv:2608.07315；arXiv:2506.20121；arXiv:2312.15689）。最近的先例是 Djitte–Fall–Weth,《A fractional Hadamard formula and applications》, Calc. Var. PDE 60 (2021)（arXiv:2002.07719），该文**不讨论 $s\to0$，也不提对数 Laplace 算子**；另有 Benguria–Pereira–Sáez,《The Hadamard formula for nonlocal eigenvalue problems》, Math. Ann. 389 (2024) 1225–1253，其覆盖的算子类**未能确认**。登记见 §9.1。

---

## 8. 数值方法、脚本与辖域

| 文件 | 内容 |
|---|---|
| `route-a/legacy/attempts/limit/scaling-variation-sign-formula--e17.py` | E17-A（恒等式核验，三族两扇区）· A2（素数幂邻域）· A3（$h$-收敛）· B（模型算子两块与普适常数）· C（$\kappa$ 的 $(\delta,N)$ 测量及其不可执行性）· D（扇区差分解）· E（必失检验） |
| `route-a/legacy/attempts/limit/scaling-variation-sign-formula--endpoint.py` | E17-G（端缘引理 $\gamma_u'(2a-\eta)\to-u(a)u(-a)$）· H（$c^{(N)}$ 的两种律）· I（全部交叉点的网格扫描） |
| `route-a/legacy/attempts/limit/scaling-variation-sign-formula.out.txt` | 前者的全部输出 |
| `route-a/legacy/attempts/limit/scaling-variation-sign-formula--endpoint.out.txt` | 后者的全部输出 |

**依赖** `route-a/legacy/attempts/limit/infinite-dim-simplicity--engine-k.py`（**未改动**）、`numpy`、`scipy`、`mpmath`、`sympy`。脚本跨文件 `import` 用 `records/audit_thirty/attempts-index.md` 规则 6 的 `_resolve()`。
**复现** `python3 route-a/legacy/attempts/limit/scaling-variation-sign-formula--e17.py all` 与 `… --endpoint.py all`。
**模型算子常数的复算** `python3 route-a/legacy/attempts/limit/scaling-variation-sign-formula--e17.py B`。

**三条辖域**：

1. (H16)：$\mathrm d\epsilon_1/\mathrm da$ 的定量引用限于 $\lambda^{2}\le3.3$。
2. (H17)：五点差分 $h=10^{-4}$；$h$ 取大时素数项的五阶导数因子 $(\pi n\ell/a)^{5}$ 会污染结果（A3 表）。
3. $\lambda^{2}$ 一律取在**素数幂之外**；$\lambda^{2}\in\{2,3,4\}$ 处 $\log n=2a$ 恰在窗口边界，差分模板会跨越原子的进入点。

---

## 10. 一页纸

- **要的公式有了**：$a\,\mathrm d\epsilon/\mathrm da=\int\tau\gamma_u'\,\mathrm d\mu_\lambda+\Xi_{\rm pole}$，初等、精确、核到 $10^{-13}$。它填的是 `UNVER-LOGLAP-HADAMARD`，文献里确实没有。
- **但它不是边界项**，而模型算子上它退化为归一化。由此得定理 4：边界型 Hadamard 公式（常数普适）若成立，则 $\kappa$ 与 $k$ 无关，故在模型阶**谱盲**。这一条加上「$\kappa$ 的存在性文献未证」「$\kappa$ 在 $E_N$ 中测不出」「信息在内点 $\gamma_u'(\log n)$」⟹ **主路 I 作为路线作废**（⛔ 不是「边界公式必假」，辖域见 §4.4）。
- **算术在 $\gamma_u'(\log n)$**：与 `A-PW-LEVY-IDENTITY` 同测度、不同核。$\nu_\infty$ 的承重处被定位到 $-\int w_\infty'\Delta$（实测 $0.0887\to0.1425$），这是 `A-FF-FALSIFICATION` 那条结构性必要条件第一次落到一个可算的量上。
- **折角 $=$ 端点常数**：$\bigl[\!\bigl[a\,\mathrm d\epsilon_1/\mathrm da\bigr]\!\bigr]=-2\Lambda(n)n^{-1/2}\log n\,c^{2}/L$。M9″(a) 与 M10″ 是同一个量——而那个量**趋于零**（$c^{(N)}\asymp(\log N)^{-1/2}$）。⟹ M10″ 的目标陈述一并判否。
- **加性障碍没被治好**：导数侧仍是十位相消，病灶还是秩二极点项的扇区不对称。
- **依赖链上的非 `THM` 输入**（按 `RULE-STATUS-PROP`）：本文件对 (NX) **没有任何推进**；定理 1／1′ 在 $E_N$ 上是 `THM`，在极限算子上要 (H14)(H15)（`UNVER-TYPEB-SCALED-FAMILY`、`UNVER-EIGENFN-BV`，皆 `OPEN`）。CLAIM 6／7 是 `NUM`。**这不是 RH 的证明，也不是 A1 的进展；它是一条路的封闭与一件工具的交付。**
