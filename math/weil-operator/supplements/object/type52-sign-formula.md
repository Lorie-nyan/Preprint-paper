---
rev: 10
route: A
area: object
records: [A-BETA-ZERO-SUM, A-CAUCHY-STRUCTURE, A-CROSSING-CONSTRAINT, A-CROSSING-EXCLUSION-POS, A-EVEN-SIMPLICITY-RANK-ONE, A-INTERTWINING, A-OFFLINE-OSCILLATION-NUM, A-POS, A-POS-CRITERION, A-POS-NUM, A-POS-REDUCTION, A-RITZ-CONVERGENCE, A-RITZ-RATE-CONJ, A-SIGN-FORMULA, A-STAR-STATEMENT]
supersedes: []
outcome: ADVANCE
summary: A1★ 定稿为 CCM25 定理 5.10 逐 $(\lambda,N)$ 的有限 $N$ 假设（`A-STAR-STATEMENT`），并写出型 (5.2) 代数：由 `CCM25-L5.1` 的秩二对易子得 $\epsilon_2^{(N)}-\epsilon_1^{(N)}=-cb_1/d$（`A-SIGN-FORMULA`）；偶扇区基态单、定号、端点非零时无交叉（`A-CROSSING-EXCLUSION-POS`），A1★ ⟸ (POS)（`A-POS-REDUCTION`，缺口 `A-POS`）；(ND) $\Rightarrow$ A1★(i)（`A-POS-CRITERION`、`A-EVEN-SIMPLICITY-RANK-ONE`）；$\beta$ 的零点和（`A-BETA-ZERO-SUM`）；跨层的桥 `A-RITZ-CONVERGENCE`。(POS-c) 不可省：纯阿基米德族在 $\lambda_c^{2}=2.107593$ 经端点值过零交叉。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：有限型(5.2)的S1–S4、Cauchy谱基结构、3×3交叉集余维一和端点为零的精确模型；POS有限N排交叉、β的零点和与独有双引擎网格。新稿连续MT接口不覆盖该套有限说明及实例。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（M0–M1）：型 (5.2) 代数的 L0 定理——符号公式、由正性排除交叉、A1★ 到 (POS) 的归约

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-BETA-ZERO-SUM` `THM`
> - `A-CAUCHY-STRUCTURE` `THM`
> - `A-CROSSING-CONSTRAINT` `THM`
> - `A-CROSSING-EXCLUSION-POS` `THM-COND`；前提 `A-POS` `OPEN`
> - `A-EVEN-SIMPLICITY-RANK-ONE` `THM`
> - `A-INTERTWINING` `THM`
> - `A-OFFLINE-OSCILLATION-NUM` `NUM`
> - `A-POS` `OPEN`
> - `A-POS-CRITERION` `THM-COND`；前提 `A-GAP-ND` `OPEN`、`UNVER-POLEFREE-EVEN-BOTTOM-FINITE-N` `OPEN`
> - `A-POS-NUM` `NUM`
> - `A-POS-REDUCTION` `THM-COND`；前提 `A-CROSSING-EXCLUSION-POS` `THM-COND`、`A-POS` `OPEN`；角色由 `A-ENDPOINT-EQUIVALENCE` 接替
> - `A-RITZ-CONVERGENCE` `THM`
> - `A-RITZ-RATE-CONJ` `CONJ`
> - `A-SIGN-FORMULA` `THM`
> - `A-STAR-STATEMENT` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §0（「不用任何 `THM-COND` 记录」一句）与命题 Z：命题 Z 的「无条件」指不用 RH。$\tau_{ij}$ 的零点和表示经显式公式（`A-EXPLICIT-FORMULA-REP` `THM`；显式公式本身是 `A-EXPLICIT-FORMULA-PROOF` `THM`），所以 `A-BETA-ZERO-SUM` 是 `THM`；推论 (i) 的部分分式结构不用显式公式，数值中的尾部估计 $7.7\times10^{-3}$ 按线上零点与 $N(T)$ 的主项计算，不是严格的界（严格的界另需 `UNVER-ROSSER-NT-BOUND` 的上界）。§0 所说「本文件不用任何 `THM-COND` 记录」在 rev 27 不成立：命题 Z 的零点和一段经 `A-EXPLICIT-FORMULA-REP`，该记录在 rev 27 以未证的显式公式为前提；显式公式在 rev 28 由 `A-EXPLICIT-FORMULA-PROOF` 证明，该记录随之升级。
> - §0 结论中定理 E 的概述（「$\epsilon_1^{(N)}$ 单当且仅当 (ND)」）：说过头：定理 E(2) 只给出 (ND) $\Rightarrow\epsilon_1^{(N)}$ 单；对一般的秩一数据反向不成立。反例：$A=\mathrm{diag}(0,1,10)$，$P=(\sqrt3,0,0)$，$A+\frac12PP^{*}=\mathrm{diag}(\frac32,1,10)$ 的谱底 $1=\mu_1$ 单重，而 (ND) 不成立。(ND) 不成立时基态落在 $\ker(A-\mu_1)\cap P^\perp$ 中（定理 E(4)）。索引记录 `A-EVEN-SIMPLICITY-RANK-ONE` 与 `A-EVEN-SIMPLICITY-FINITE-N` 按此陈述。
> - $b_1$ 的两个含义（§0 与 §1 起的 $b_1$；命题 Z 的 $b_i$；命题 2.6 与表 6.5）：$b_1$ 在本文件中有两义：§1 起 $b_1:=\langle\beta,\xi_o\rangle$，即 `route-a/papers/real-zeros-simplicity.md` 的 $c_\beta$（取 $\xi=\xi_o$），A.2 记录的条件 (BETA) $b_1<0$ 指这一义；命题 Z 的 $b_i$ 公式、命题 2.6 与表 6.5 中则是型 (5.2) 的序列项（$\tau_{ij}=(b_i-b_j)/(i-j)$）。索引记录 `A-SIGN-FORMULA`、`A-CROSSING-CONSTRAINT` 把前者写作 $c_\beta$。

**GOAL** `A1`（`CCM25-GAP1`）· **阶段** 计划 `route-a/legacy/attempts/object/type52-sign-formula-plan.md` 的 M0（簿记）与 M1（L0 定理＋三名复核）· **状态目标** `THM`（解析证明；证书只作脚手架）

> 本文件对象是**定稿陈述 A1★**（有限 $N$ 形式，对 CCM25 定理 5.10 足够）。本文件不用 RH，不用任何 `THM-COND` 记录；所有定理是有限矩阵的精确代数，唯一的解析输入是 `CCM25-L5.1`（$QW_\lambda^N$ 是型 (5.2)）、`A-PLASTIC-WINDOW`（锚点）、`CCM25-P3.3`（Fourier 张成是型核心）与（命题 Z 用）`A-EXPLICIT-FORMULA-REP`。数值只用于核对定理与在控制对象上跑 §0.5 的两问，双引擎（引擎 B float64；arb 200 位＋mpmath 60 位）。

---

## 0. 结论

1. **引理 S（符号公式，`THM`）.** 对型 (5.2) 的实对称 $T$，偶本征对 $(\theta_e,\xi_e)$ 与奇本征对 $(\theta_o,\xi_o)$ 满足
   $$(\theta_o-\theta_e)\,\langle\xi_o,D\xi_e\rangle=-\langle\eta,\xi_e\rangle\,\langle\beta,\xi_o\rangle .$$
   取两扇区的基态：$\epsilon_2^{(N)}-\epsilon_1^{(N)}=-c\,b_1/d$（$c=\langle\eta,\xi_e\rangle=L^{1/2}\xi_e(a)$，$b_1=\langle\beta,\xi_o\rangle$，$d=\langle\xi_o,D\xi_e\rangle$），故 **A1★(ii) $\iff c\,b_1\,d<0$**（$cb_1\ne0$ 时）。宇称间隙——一个双指数小量——的符号等于三个重叠积分之积的符号。双引擎核到相对偏差 $10^{-42}$（$\lambda^2=2.5$）与 $10^{-36}$（$4.5$）。
2. **推论 S2–S4（`THM`）.** 交织公式 $D\xi_e=-c\,(\mathsf M^{-}-\epsilon_1)^{-1}\beta$、$D\xi_o=b_1(\mathsf M^{+}-\epsilon_2)^{-1}\eta$；间隙–边界不等式 $|c|\,\|\beta\|\ge(\epsilon_2-\epsilon_1)\|D\xi_e\|$；交叉约束「偶／奇简并 $\Rightarrow c\,b_1=0$，且 $c=0\Rightarrow D\xi_e$ 为同值奇本征向量、$b_1=0\Rightarrow D\xi_o$ 为同值偶本征向量」；Cauchy 结构 $\langle\xi_o^m,D\xi_e^k\rangle=-c_kb_m/(\theta_o^m-\theta_e^k)$。
3. **定理 X（由正性排除交叉，`THM`）.** 固定 $(\lambda,N)$。若 (a) $\epsilon_1^{(N)}$ 在偶扇区内单，(b) $\xi_e$ 在 $(-a,a)$ 上不变号，(c) $\xi_e(\pm a)\ne0$，则 $\epsilon_1^{(N)}\ne\epsilon_2^{(N)}$。
4. **定理 R（归约，`THM`）.** 锚点 $\lambda_0^2\le\rho$（塑性数窗口）与 Ritz 收敛给出 $N_0(\lambda_0)$；对 $N\ge N_0$，若 (POS)＝(a)(b)(c) 在 $[\lambda_0,\Lambda]$ 上每点成立，则 A1★ 在 $[\lambda_0,\Lambda]$ 上成立。于是
   $$\boxed{\text{A1★}\ \Longleftarrow\ \text{(POS)}:\ \text{偶扇区基态单、在 }(-a,a)\text{ 上定号、端点不为零}}$$
   ——A1 从「两个双指数小量的比较」变成「一个扇区基态的形状」。
5. **(POS-c) 不是多余的，它正是控制对象失败的方式.** 型 (5.2) 的 $3\times3$ 族中交叉集是**余维一**的（$a_0=a_1$），其上交叉偶向量为 $(1,-2,1)$、$c=0$；纯阿基米德族（$N=40$）在 $\lambda^2_c=2.107593$ 处交叉，交叉时 $c\to0$（偶基态端点值过零、节点自边界进入）而 $b_1\approx-0.647$ 不动；素数 $2$ 在 $\lambda^2=2<\lambda^2_c$ 进入并把 $c$ 保持为正（真素数族 $c>0$ 到 $4.5$），Beurling 原子在 $2.2>\lambda^2_c$ 进入、为时已晚。计划文件中「交叉是余维二事件」一句是**过度外推**，本文件更正（§7.3）。
6. **定理 E（`THM`）.** $\mathsf M^{+,(N)}=QW_0^{+,(N)}+\frac12|P\rangle\langle P|$，交错 $\mu_0\le\epsilon_1^{(N)}\le\mu_1$；$\epsilon_1^{(N)}$ 单当且仅当 (ND) $\epsilon_1^{(N)}<\mu_1$（在 $\mu_0$ 单且 $\langle\phi_0,P\rangle\ne0$ 下）；(ND) 的充分条件 $\langle\phi_1,P\rangle\ne0$。**定理 C（`THM`）**：(ND) 下 $\xi_e\propto(2+\langle P,R_\perp P\rangle)\phi_0/\langle\phi_0,P\rangle-R_\perp P$，(POS-b)(POS-c) 化为这个显式函数的符号。数值：$\lambda^2=4.5$ 处 $\mu_1=7.2\times10^{-10}$、$\langle\phi_1,P\rangle=5.2\times10^{-10}$，$\phi_1$ 的分量与 $\phi_0$ 的同量级——偶基态是无节点 $\phi_0$ 与有节点 $\phi_1$ 的可比混合而仍无节点，这就是大 $\lambda$ 下 (POS-b) 的内容。
7. **命题 Z（`THM`，无条件）.** $b_i=\frac2\pi\sum_\rho\sin^2(\gamma_\rho a)\,\omega_i/(\gamma_\rho^2-\omega_i^2)$，$b_1=-\frac{\sqrt L}{\pi}\sum_\rho\sin(\gamma_\rho a)\hat\xi_o(\gamma_\rho)$：对易子向量 $\beta$ 是边界相位 $\sin(\gamma_\rho a)$ 的框架合成；零点侧（$10^5$ 个零点）与素数侧核到无条件尾界内。**每个零点对**的贡献各自是型 (5.2)，所以离线假零点集也是型 (5.2)——引理 S 与交叉约束在那里逐字成立（数值：$\delta=0.4$ 的族在 $a\in[3,3.5]$ 的五次交叉交替走 $b_1=0$ 与 $c=0$ 两支）。
8. **三名复核（严格性／簿记／外推）无状态改变**；外推复核者抓到计划文件的「余维二」外推并更正；簿记复核者的脚本抓到表 6.2 三处末位舍入误写（已改），改后表 6.1／6.2／6.4 对数据文件 0 处不符。**$\epsilon_1$ 的符号未碰。**

---

## CLAIM / HYP / DEP

| # | 主张 | 状态 | 前提（`hyp`） | 溯源（`dep`） |
|---|---|---|---|---|
| C1 | 引理 0（字典）、引理 S、推论 S1–S4、命题 2.6（$3\times3$） | `THM` | `CCM25-L5.1`；实对称、宇称纯的本征向量 | `CCM25-L5.1` |
| C2 | 定理 X | `THM` | (a)(b)(c) 为蕴含式的前件 | C1 |
| C3 | 引理 A（锚点）、引理 C（连续性）、定理 R（归约） | `THM` | `A-PLASTIC-WINDOW`、`CCM25-P3.3`、`CCM25-T3.6`、`A-SECTOR-STRUCTURE`（闭式连续） | C2 |
| C4 | 定理 E、定理 C | `THM` | 秩一扰动的谱论（经典） | `A-LEVY-DIRICHLET` |
| C5 | 命题 Z | `THM` | `A-EXPLICIT-FORMULA-REP` | C1 |
| C6 | 引理 U（Ritz 单调收敛） | `THM` | `CCM25-P3.3`、`CCM25-T3.6`、min-max | — |
| C7 | 猜想 U′（相对 Ritz 率 $O(\log N/N)$） | `CONJ` | — | `A-ZERO-SAMPLING-NUM` |
| C8 | 数值核（表 6.1–6.5）：真素数、控制对象、离线假零点集、零点侧 $\beta$ | `NUM` | 引擎 B；arb＋mpmath | — |
| C9 | (POS) 本身；A1★ 本身 | `OPEN` | — | — |

状态传播：C2–C5 的 `hyp` 只含 `THM` 记录与经典结果；无 `NUM`／`THM-CA`／`CONJ` 输入。

---

## 0.5 三条检验

**第一条（RH-INDEP）.** 本文件定理是有限矩阵的代数恒等式与蕴含式，对任何型 (5.2) 矩阵成立；它们不提 $\zeta$。通过。但按历史记录以来的认识（计划 §1 C2），A1★ 对一切 $\lambda$ 的**目标**须在恒等式层面使用素数分布；本文件把这一要求落到 (POS-b) 上。

**第二条（与已知定理等价？）.** 引理 S 与推论 S3 是 `CCM25-L5.4`（$TD\xi=-\beta$）在非退化情形之外的推广；定理 R 把 A1★ 与 (POS) 联系，但不与任何已知定理等价。通过。

**第三条（控制对象两问）.**
- 素数侧（Beurling，$\lambda^2=2.3$，原子 $(\log2.2,\log2.2/\sqrt{2.2})$）：第一问——引理 S、S2、S3、定理 E 的结论逐字成立（表 6.2）；第二问——A1★(ii) 为假，且 (POS-b) 恰在那里失败（$\xi_e$ 有节点，$\xi_e(a)/\xi_e(0)=-0.086$）。**工具算术盲、输出不能**（`route-a/legacy/attempts/finite/block-lower-bound.md` 的口径）。
- 零点侧（离线四元组，$\gamma_0=14.1347-0.4i$ 加前 $2\times10^4$ 个真零点）：第一问——型 (5.2) 与引理 S 逐字成立（表 6.4）；第二问——A1★(ii) 随 $a$ 振荡失败，交叉时 $cb_1=0$ 的两支交替出现，$\xi_e$ 处处有节点。
- 「不适用」一类：无。

---

## 1. 记号、型 (5.2) 与函数字典

$\lambda>1$，$a=\log\lambda$，$L=2a$，$I=[-a,a]$，$\omega_n=2\pi n/L=\pi n/a$。$V_n(x)=(-1)^nL^{-1/2}e^{i\omega_nx}$（$|n|\le N$）是 $L^2(I)$ 的正交规范族，$E_N=\mathrm{span}\{V_n\}$。宇称 $\gamma V_n=V_{-n}$（即 $x\mapsto-x$）；$DV_n=nV_n$，故在 $E_N$ 上 $D=\frac{L}{2\pi i}\frac{d}{dx}$。$T=(\tau_{ij})$，$\tau_{ij}=\langle V_i,QW_\lambda V_j\rangle$（实对称：宇称对易与实性）。$\mathsf M^{\pm,(N)}$ 是 $T$ 在偶／奇子空间上的块，$\epsilon_1^{(N)},\epsilon_2^{(N)},\lambda_2^{+,(N)}$ 如计划 §0.1。向量与内积一律实欧氏。

**`CCM25-L5.1`（型 (5.2)）.** $\tau_{ij}=\frac{b_i-b_j}{i-j}$（$i\ne j$），$\tau_{ii}=a_i$，$a_{-j}=a_j$，$b_{-j}=-b_j$。记 $\eta=\sum_{|j|\le N}V_j$（系数向量全 $1$；$=L^{1/2}\delta_N$），$\beta=\sum_jb_jV_j$，则
$$[D,T]=|\beta\rangle\langle\eta|-|\eta\rangle\langle\beta| \qquad(\text{一行：}(DT-TD)_{ij}=(i-j)\tau_{ij}=b_i-b_j).$$
$\eta$ 偶、$\beta$ 奇。本文件数值核：阿基米德、素数、极点三部分**各自**为型 (5.2)（引擎 B 差商余项 $\le4\times10^{-16}$；arb 引擎 $\le2\times10^{-43}$，表 6.1）。

**引理 0（字典）.** 对 $\xi\in\mathbb R^{2N+1}$ 记 $f_\xi=\sum_n\xi_nV_n$。
(i) $\xi$ 偶（$\xi_{-n}=\xi_n$）$\iff f_\xi$ 实偶，$f_\xi(x)=L^{-1/2}\bigl[\xi_0+2\sum_{n\ge1}(-1)^n\xi_n\cos\omega_nx\bigr]$，且 $f_\xi(\pm a)=L^{-1/2}\langle\eta,\xi\rangle$。
(ii) $\xi$ 奇 $\iff f_\xi=i\phi_\xi$，$\phi_\xi(x)=2L^{-1/2}\sum_{n\ge1}(-1)^n\xi_n\sin\omega_nx$ 实奇，$\phi_\xi(0)=\phi_\xi(\pm a)=0$。
(iii) $f_{D\xi}=\frac{L}{2\pi i}f_\xi'$；于是 $\xi$ 偶时 $\phi_{D\xi}=-\frac{L}{2\pi}f_\xi'$，$\xi$ 奇时 $f_{D\xi}=\frac{L}{2\pi}\phi_\xi'$（实偶）。
(iv) 偶–偶 $\langle\xi,\zeta\rangle=\int_If_\xi f_\zeta$，奇–奇 $\langle\xi,\zeta\rangle=\int_I\phi_\xi\phi_\zeta$，奇–偶为 $0$。
*证.* $e^{i\omega_na}=(-1)^n$ 与 $V_n$ 的正交规范性。$\square$

于是 $c:=\langle\eta,\xi_e\rangle=L^{1/2}f_{\xi_e}(a)$，$b_1:=\langle\beta,\xi_o\rangle=\int_I\phi_\beta\phi_{\xi_o}$，$d:=\langle\xi_o,D\xi_e\rangle=-\frac{L}{2\pi}\int_I\phi_{\xi_o}f_{\xi_e}'$。以下把 $f_{\xi_e}$ 简写为 $\xi_e(x)$、$\phi_{\xi_o}$ 为 $\phi_o(x)$。

---

## 2. 引理 S 及其推论

**引理 S.** 设 $T$ 型 (5.2) 实对称，$T\xi_e=\theta_e\xi_e$（$\xi_e$ 偶），$T\xi_o=\theta_o\xi_o$（$\xi_o$ 奇）。则
$$(\theta_o-\theta_e)\langle\xi_o,D\xi_e\rangle=-\langle\eta,\xi_e\rangle\langle\beta,\xi_o\rangle .$$
*证.* 对易子作用于 $\xi_e$：$(DT-TD)\xi_e=\theta_eD\xi_e-TD\xi_e=\beta\langle\eta,\xi_e\rangle-\eta\langle\beta,\xi_e\rangle$。$\beta$ 奇、$\xi_e$ 偶，故 $\langle\beta,\xi_e\rangle=0$，得
$$(T-\theta_e)D\xi_e=-\langle\eta,\xi_e\rangle\,\beta. \tag{2.1}$$
与 $\xi_o$ 配对：$\langle\xi_o,(T-\theta_e)D\xi_e\rangle=\langle(T-\theta_e)\xi_o,D\xi_e\rangle=(\theta_o-\theta_e)\langle\xi_o,D\xi_e\rangle$，右边 $=-\langle\eta,\xi_e\rangle\langle\beta,\xi_o\rangle$。$\square$

同法对 $\xi_o$：$(T-\theta_o)D\xi_o=\langle\beta,\xi_o\rangle\,\eta$（用 $\langle\eta,\xi_o\rangle=0$）。$\tag{2.2}$

**推论 S1（A1★(ii) 的符号形式）.** 取 $\theta_e=\epsilon_1^{(N)}$、$\theta_o=\epsilon_2^{(N)}$，$c,b_1,d$ 如 §1。
(a) $c=0\Rightarrow D\xi_e$ 是特征值 $\epsilon_1^{(N)}$ 的奇本征向量 $\Rightarrow\epsilon_2^{(N)}\le\epsilon_1^{(N)}$（A1★(ii) 假）。
(b) $b_1=0\Rightarrow D\xi_o$ 是特征值 $\epsilon_2^{(N)}$ 的偶本征向量 $\Rightarrow\epsilon_1^{(N)}\le\epsilon_2^{(N)}$。
(c) $cb_1\ne0\Rightarrow d\ne0$，$\epsilon_2^{(N)}-\epsilon_1^{(N)}=-cb_1/d$，故 A1★(ii) $\iff cb_1d<0$。右边对 $\xi_e,\xi_o$ 的符号选取不变。
*证.* (a)(b) 由 (2.1)(2.2)（$D$ 在奇向量上单射：奇向量无 $V_0$ 分量）；(c) 若 $d=0$ 则引理 S 给 $cb_1=0$。$\square$

**推论 S2（交织公式）.** 若 $\epsilon_1^{(N)}\notin\mathrm{Sp}\,\mathsf M^{-,(N)}$：$D\xi_e=-c\,(\mathsf M^{-,(N)}-\epsilon_1^{(N)})^{-1}\beta$；若 $\epsilon_2^{(N)}\notin\mathrm{Sp}\,\mathsf M^{+,(N)}$：$D\xi_o=b_1(\mathsf M^{+,(N)}-\epsilon_2^{(N)})^{-1}\eta$。若 A1★(ii) 成立，则 $|c|\,\|\beta\|\ge(\epsilon_2^{(N)}-\epsilon_1^{(N)})\,\|D\xi_e\|$。
*证.* (2.1) 限制到奇扇区（$D\xi_e$、$\beta$ 都奇）；(2.2) 限制到偶扇区。不等式：$\mathsf M^{-,(N)}-\epsilon_1^{(N)}\succeq\epsilon_2^{(N)}-\epsilon_1^{(N)}>0$。$\square$

**推论 S3（交叉约束）.** 若 $\theta_e=\theta_o=\theta$（偶／奇简并），则 $\langle\eta,\xi_e\rangle\langle\beta,\xi_o\rangle=0$；且由 (2.1)(2.2)：$\langle\eta,\xi_e\rangle=0\Rightarrow D\xi_e\in\ker(T-\theta)$（奇），$\langle\beta,\xi_o\rangle=0\Rightarrow D\xi_o\in\ker(T-\theta)$（偶）。

**推论 S4（Cauchy 结构）.** 对正交规范的偶本征基 $\{(\theta_e^k,\xi_e^k)\}$ 与奇本征基 $\{(\theta_o^m,\xi_o^m)\}$，凡 $\theta_o^m\ne\theta_e^k$：$\langle\xi_o^m,D\xi_e^k\rangle=-\dfrac{\langle\eta,\xi_e^k\rangle\langle\beta,\xi_o^m\rangle}{\theta_o^m-\theta_e^k}$。$D$ 在两个宇称本征基之间的矩阵是 Cauchy 型矩阵，节点是两扇区的谱。

**命题 2.6（$3\times3$ 族：交叉是余维一的，且沿 $c=0$ 发生）.** $N=1$ 的型 (5.2) 矩阵是 $T=\begin{pmatrix}a_1&b_1&b_1\\b_1&a_0&b_1\\b_1&b_1&a_1\end{pmatrix}$（指标 $-1,0,1$）。偶块（基 $(1,0,1)/\sqrt2,(0,1,0)$）$=\begin{pmatrix}a_1+b_1&\sqrt2b_1\\\sqrt2b_1&a_0\end{pmatrix}$，奇块 $=a_1-b_1$。记 $u=a_0-a_1$。谱底简并 $\iff\sqrt{(b_1-u)^2+8b_1^2}=u+3b_1\iff ub_1=0$ 且 $u+3b_1\ge0$。在 $a_0=a_1$、$b_1>0$ 上：偶特征值 $a_1+2b_1$、$a_1-b_1$，奇特征值 $a_1-b_1$，谱底简并，交叉偶向量 $(1,-2,1)$，$c=\langle\eta,(1,-2,1)\rangle=0$；其函数 $\xi_e(x)\propto-1-\cos(\pi x/a)\le0$ 在开区间无节点、在 $x=\pm a$ 为零。**故交叉集在三参数族中是余维一的；推论 S3 是它的必要条件而非附加条件；(POS-c) 是定理 X 不可省的前件。**（数值核：表 6.5。）

---

## 3. 由正性排除交叉；锚点；归约

**定义（(POS)）.** 固定 $(\lambda,N)$。(POS-a) $\epsilon_1^{(N)}$ 在偶扇区内单；(POS-b) $\xi_e(x)$ 在 $(-a,a)$ 上不变号；(POS-c) $\xi_e(\pm a)\ne0$（即 $c\ne0$）。

**定理 X.** (POS-a)(POS-b)(POS-c) $\Rightarrow\epsilon_1^{(N)}\ne\epsilon_2^{(N)}$。
*证.* 设 $\epsilon_1^{(N)}=\epsilon_2^{(N)}=\theta$。由 S3，$cb_1=0$；(POS-c) 给 $c\ne0$，故 $b_1=0$，于是 $D\xi_o\in\ker(T-\theta)$ 且偶、非零。由 (POS-a)，$\ker(T-\theta)$ 的偶部分是 $\mathbb R\xi_e$，故 $D\xi_o=\kappa\xi_e$，$\kappa\ne0$。引理 0(iii)：$\frac{L}{2\pi}\phi_o'=\kappa\,\xi_e(x)$。$\phi_o$ 是实奇三角多项式，$\phi_o(0)=\phi_o(a)=0$，且 $\phi_o\not\equiv0$ 于 $(0,a)$（否则 $\phi_o\equiv0$）；由 $\int_0^a\phi_o'=0$ 与 $\phi_o'\not\equiv0$，$\phi_o'$ 在 $(0,a)$ 上取两种符号，故 $\xi_e$ 亦然，与 (POS-b) 矛盾。$\square$

**引理 A（锚点）.** 取 $\lambda_0$ 满足 $1<\lambda_0^2\le\rho=1.3247\ldots$。则存在 $N_0(\lambda_0)$ 使 A1★ 在 $(\lambda_0,N)$ 对一切 $N\ge N_0(\lambda_0)$ 成立。
*证.* `A-PLASTIC-WINDOW`：$QW_{\lambda_0}$ 的基态单且偶，故 $\epsilon_1(\lambda_0)<\min\{\epsilon_2(\lambda_0),\lambda_2(\mathsf M^+;\lambda_0)\}=:\Delta_0$。引理 U（§5）：$\epsilon_1^{(N)}(\lambda_0)\downarrow\epsilon_1(\lambda_0)$，故有 $N_0$ 使 $\epsilon_1^{(N_0)}(\lambda_0)<\Delta_0$。对 $N\ge N_0$：$\epsilon_1^{(N)}\le\epsilon_1^{(N_0)}$（$E_{N_0}\subset E_N$），而 min-max 给 $\epsilon_2^{(N)}\ge\epsilon_2$、$\lambda_2^{+,(N)}\ge\lambda_2(\mathsf M^+)$，故 $\epsilon_1^{(N)}<\min\{\epsilon_2^{(N)},\lambda_2^{+,(N)}\}$。$\square$

**引理 C（连续性）.** 固定 $N$，$T=T(\lambda)$ 的每个元在 $\lambda\in(1,\infty)$ 上连续；故 $\epsilon_1^{(N)},\epsilon_2^{(N)},\lambda_2^{+,(N)}$ 连续。
*证.* `A-SECTOR-STRUCTURE` 定理 1 的闭式：非对角元 $(-1)^{m-n}\frac{\mathcal J_m-\mathcal J_n}{2\pi(m-n)}$，$\mathcal J_n=J_n+2\sum_jc_j\sin(\omega_n\ell_j)$，与对角元都是 $L$ 的连续函数；素数幂 $n$ 在 $\ell=\log n=L$ 处进入时贡献为零（$\sin(\omega_nL)=\sin2\pi n=0$；对角的杀死型平移项带因子 $1-\ell/L$），故进入是连续的；极点项 $\frac12|P\rangle\langle P|-\frac12|N\rangle\langle N|$ 的系数向量连续。特征值是元的连续函数（Weyl）。$\square$

**定理 R（归约）.** 取 $\lambda_0,N_0$ 如引理 A，$N\ge N_0$。若 (POS) 在 $(\lambda,N)$ 对一切 $\lambda\in[\lambda_0,\Lambda]$ 成立，则 A1★ 在 $(\lambda,N)$ 对一切 $\lambda\in[\lambda_0,\Lambda]$ 成立；对 $\lambda\in(1,\lambda_0)$，A1★ 对 $N\ge N_0(\lambda)$ 由引理 A 直接给出。
*证.* $g(\lambda)=\epsilon_2^{(N)}(\lambda)-\epsilon_1^{(N)}(\lambda)$ 连续（引理 C），$g(\lambda_0)>0$（引理 A）。若 $g$ 在 $[\lambda_0,\Lambda]$ 上某处 $\le0$，令 $\lambda_c=\inf\{\lambda\ge\lambda_0:g(\lambda)\le0\}$，则 $g(\lambda_c)=0$，即在 $\lambda_c$ 处偶／奇简并，与定理 X 矛盾。(POS-a) 即 A1★(i)。$\square$

**注 3.1（(POS-c) 的必要性与失败方式）.** 命题 2.6 与表 6.3：纯阿基米德族（$N=40$）的交叉在 $\lambda_c^2=2.107593$，$c\propto$ 间隙 $\to0$、$b_1=-0.6466$ 不动；交叉前 $\xi_e$ 在开区间无节点、端点值过零后节点自边界进入。真素数族的原子 $\log2$ 在 $\lambda^2=2$ 进入（早于 $\lambda_c^2$），$c$ 保持为正直到 $4.5$（表 6.1、6.3）；Beurling 原子在 $\lambda^2=2.2$ 进入时序已反。这不是机制的证明，是 L2 层要证的东西的准确形状。

**注 3.2（有限 $N$ 与连续极限）.** 定理 X、R 是有限 $N$ 的精确陈述；连续极限的对应物需要边界泛函 $\delta_a$ 与 $\beta\leftrightarrow\kappa(\cdot+a)-\kappa(\cdot-a)$ 的分布意义，本文件不做（`UNVER-CONTINUUM-COUNTERPART`）。

---

## 4. 偶扇区内的秩一结构：定理 E 与定理 C

记 $A=QW_0^{+,(N)}$（无极点项的偶块），特征值 $\mu_0\le\mu_1\le\cdots$，正交规范本征向量 $\phi_k$；$P$ 在偶扇区基下的系数向量仍记 $P$；$\mathsf M^{+,(N)}=A+\frac12|P\rangle\langle P|$（本文件数值核：$9\times10^{-16}$）。$F_+(E)=\langle P,(A-E)^{-1}P\rangle=\sum_k\frac{\langle\phi_k,P\rangle^2}{\mu_k-E}$。

**定理 E.** (1) $\mu_0\le\epsilon_1^{(N)}\le\mu_1\le\lambda_2^{+,(N)}\le\mu_2\le\cdots$。
(2) 设 $\mu_0$ 单且 $\langle\phi_0,P\rangle\ne0$。则 $\epsilon_1^{(N)}>\mu_0$，且 $\epsilon_1^{(N)}<\mu_1$（记 (ND)）$\iff\lim_{E\uparrow\mu_1}F_+(E)>-2$；(ND) 成立时 $\epsilon_1^{(N)}$ 是久期方程 $F_+(E)=-2$ 在 $(\mu_0,\mu_1)$ 的唯一根，单，本征向量 $\propto(A-\epsilon_1^{(N)})^{-1}P$，即 A1★(i) 成立。
(3) 若 $\mu_1$ 单且 $\langle\phi_1,P\rangle\ne0$，则 (ND) 成立。
(4) 若 (ND) 不成立，则 $\epsilon_1^{(N)}=\mu_1$ 且 $\ker(\mathsf M^{+,(N)}-\epsilon_1^{(N)})\supseteq\ker(A-\mu_1)\cap P^\perp\ne\{0\}$；若此外 $\phi_0$ 无节点，则该核中的向量都与 $\phi_0$ 正交而变号：(POS-a) 或 (POS-b) 失败。
*证.* 秩一正扰动的交错与久期方程（经典）；(2)：$F_+$ 在 $(\mu_0,\mu_1)$ 上严格增、$E\downarrow\mu_0$ 时 $\to-\infty$；根处的本征向量由 $(A-E)\xi=-\frac12\langle P,\xi\rangle P$ 唯一确定（一维）；$\epsilon_1^{(N)}$ 为重特征值仅当 $\epsilon_1^{(N)}\in\mathrm{Sp}A$（维数计数：$\dim\ker(A+\frac12PP^*-E)=\dim(\ker(A-E)\cap P^\perp)+[\text{久期根}]$），而 $(\mu_0,\mu_1)\cap\mathrm{Sp}A=\varnothing$。(3)：$\langle\phi_1,P\rangle\ne0$ 时 $F_+(E)\to+\infty$（$E\uparrow\mu_1$）。(4)：$\epsilon_1^{(N)}\le\mu_1$ 且无根于 $(\mu_0,\mu_1)$ 时 $\epsilon_1^{(N)}=\mu_1\in\mathrm{Sp}A$，其本征向量落在 $\ker(A-\mu_1)\cap P^\perp$ 或久期根处；后者要 $F_+(\mu_1)=-2$。$\square$

**定理 C（(POS) 的精确准则）.** (ND) 下，记 $R_\perp=\sum_{k\ge1}\frac{|\phi_k\rangle\langle\phi_k|}{\mu_k-\epsilon_1^{(N)}}$（在 $\phi_0^\perp$ 上正定），$S=\langle P,R_\perp P\rangle$。则 $\epsilon_1^{(N)}-\mu_0=\langle\phi_0,P\rangle^2/(2+S)$，且
$$\xi_e\ \propto\ \Phi:=(2+S)\,\frac{\phi_0}{\langle\phi_0,P\rangle}-R_\perp P,$$
(POS-b) $\iff\Phi(x)$ 在 $(-a,a)$ 上不变号，(POS-c) $\iff\Phi(a)\ne0$。
*证.* $(A-\epsilon_1)\xi_e=-\frac12\langle P,\xi_e\rangle P$ 给 $\xi_e\propto(A-\epsilon_1)^{-1}P=\frac{\langle\phi_0,P\rangle}{\mu_0-\epsilon_1}\phi_0+R_\perp P$；久期方程 $\frac{\langle\phi_0,P\rangle^2}{\mu_0-\epsilon_1}+S=-2$ 化简。$\square$

数值核（表 6.1）：$\mathrm{corr}(\Phi,\xi_e)=1.000000$，久期残差 $\le10^{-59}$（arb）。**读法**：$\lambda^2=2.5$ 处 $\mu_0=-1.813$、$\mu_1=0.0532$、$\epsilon_1=1.04\times10^{-5}$——极点项把偶谱底从 $\mu_0$ 抬到几乎 $\mu_1$；$4.5$ 处 $\mu_1=7.2\times10^{-10}$、$\langle\phi_1,P\rangle=5.2\times10^{-10}$，$\phi_1$ 在 $\Phi$ 中的系数 $\frac{\langle\phi_1,P\rangle}{\mu_1-\epsilon_1}\approx0.72$ 与 $\phi_0$ 的系数 $\frac{2+S}{\langle\phi_0,P\rangle}\approx0.8$ 同量级：**偶基态是无节点的 $\phi_0$ 与有节点的 $\phi_1$（及更高模）的可比混合而仍无节点**。这是 L3 层 (POS-b) 的定量形状；(ND) 本身在 $4.5$ 处只有 $\mu_1/\epsilon_1\approx2\times10^5$ 的余量。

---

## 5. 命题 Z（$\beta$ 的零点侧形式）与引理 U

**命题 Z.** 记 $u_i(\gamma)=\frac{2\sin(\gamma a)}{\sqrt L\,(\gamma+\omega_i)}$（$\gamma=\omega_{-i}$ 处可去奇点）。则（无条件，对全部非平凡零点 $\rho=\frac12+i\gamma_\rho$ 计重数求和，绝对收敛）
$$\tau_{ij}=\sum_\rho u_i(\gamma_\rho)u_j(\gamma_\rho),\qquad b_i=\frac2\pi\sum_\rho\frac{\sin^2(\gamma_\rho a)\,\omega_i}{\gamma_\rho^2-\omega_i^2},\qquad \langle\beta,\xi\rangle=-\frac{\sqrt L}{\pi}\sum_\rho\sin(\gamma_\rho a)\,\widehat{f_\xi}(\gamma_\rho)\ \ (\xi\ \text{奇}).$$
特别地，**每个零点对 $\{\gamma,-\gamma\}$（或离线四元组）的贡献各自是型 (5.2)**。
*证.* `A-EXPLICIT-FORMULA-REP` 定理 1 用于 $u=\bar V_i=V_{-i}$、$v=V_j$（$V_n$ 在 $I$ 上光滑）：$\tau_{ij}=\sum_\rho\hat V_{-i}(-\gamma)\hat V_j(\gamma)$，而 $\hat V_n(z)=(-1)^nL^{-1/2}\frac{2\sin((z+\omega_n)a)}{z+\omega_n}=\frac{2\sin(za)}{\sqrt L(z+\omega_n)}$（$\sin((z+\omega_n)a)=(-1)^n\sin za$），$\hat V_{-i}(-\gamma)=u_i(\gamma)$。对每对 $\pm\gamma$，$\frac{1}{(\gamma+\omega_i)(\gamma+\omega_j)}+\frac{1}{(\gamma-\omega_i)(\gamma-\omega_j)}=\frac{h(\omega_i)-h(\omega_j)}{\omega_i-\omega_j}$，$h(\omega)=\frac{2\omega}{\gamma^2-\omega^2}$——差商型；$(i-j)=\frac{L}{2\pi}(\omega_i-\omega_j)$ 给 $b_i$（$h$ 奇于 $\omega$，故 $b$ 奇、无常数模糊）。第三式：奇 $\xi$ 下 $\widehat{f_\xi}(\gamma)=\sum_i\xi_i\hat V_i(\gamma)=-\frac{4\sin(\gamma a)}{\sqrt L}\sum_{i\ge1}\frac{\omega_i\xi_i}{\gamma^2-\omega_i^2}$，代入 $\langle\beta,\xi\rangle=\sum_ib_i\xi_i$。$\square$

数值（表 6.4）：$\lambda^2=2.5$、$N=40$、前 $10^5$ 个零点：$b_1$ 零点侧 $0.081604$ 对素数侧 $0.081700$；全部 $b_i$ 的偏差 $\le3.9\times10^{-3}$，在无条件尾估计 $7.7\times10^{-3}$ 内（尾 $\propto|\omega_i|\log T/T$）。矩阵本身：零点侧对素数侧 $9.6\times10^{-5}$。

**引理 U（Ritz 单调收敛）.** 固定 $\lambda$。$\epsilon_1^{(N)}\downarrow\epsilon_1$，$\epsilon_2^{(N)}\downarrow\epsilon_2$，$\lambda_2^{+,(N)}\downarrow\lambda_2(\mathsf M^+)$（$N\to\infty$）。
*证.* $E_N$ 递增，$\bigcup E_N$ 是型核心（`CCM25-P3.3`），宇称投影保持 $E_N$ 与型核心性；预解式紧（`CCM25-T3.6`）。对每个 $k$ 与每个扇区，min-max 给单调性，核心性给收敛（Reed–Simon IV §XIII.2 的 Rayleigh–Ritz 定理）。$\square$

**猜想 U′（率）.** 相对 Ritz 误差 $(\epsilon_1^{(N)}-\epsilon_1)/\epsilon_1=O(\log N/N)$，机制是偶基态端点值 $\asymp\sqrt{\epsilon_1}$（`A-ZERO-SAMPLING-NUM` (6)）。`CONJ`；不承重。

---

## 6. 数值核（双引擎；不承重）

**表 6.1 真素数，$N=40$**（上行引擎 B float64；下行 arb 200 位／mpmath 60 位，只在 $2.5$、$4.5$；$N=160$ 见 6.1b）

| $\lambda^2$ | 型 (5.2) 余项 | $\epsilon_1^{(N)}$ | $\epsilon_2^{(N)}$ | $\lambda_2^{+,(N)}$ | $c$ | $b_1$ | $d$ | $-cb_1/d$ | 间隙 | (POS) 无节点／递减／$\xi_e(a)/\xi_e(0)$ | $\mu_0$ | $\mu_1$ | $\langle\phi_1,P\rangle$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.0 | $2\times10^{-16}$ | $1.3327\times10^{-3}$ | $7.7437\times10^{-2}$ | $0.66084$ | $+5.6768\times10^{-2}$ | $-0.64314$ | $+0.4797$ | $7.6104\times10^{-2}$ | $7.6104\times10^{-2}$ | 是／是／$+3.88\times10^{-2}$ | $-1.286$ | $0.5824$ | $-0.2254$ |
| 2.5 | $2\times10^{-16}$ | $1.0389\times10^{-5}$ | $1.8271\times10^{-3}$ | $7.6704\times10^{-2}$ | $+9.3111\times10^{-3}$ | $-0.11209$ | $+0.5745$ | $1.8167\times10^{-3}$ | $1.8167\times10^{-3}$ | 是／是／$+5.68\times10^{-3}$ | $-1.813$ | $5.322\times10^{-2}$ | $\mp3.691\times10^{-2}$ |
| 2.5 (arb) | $1.4\times10^{-43}$ | $1.03885190355\times10^{-5}$ | $1.82705252496\times10^{-3}$ | $7.67043733\times10^{-2}$ | $9.31106662\times10^{-3}$ | $-0.112087712$ | $0.574490467$ | $1.81666400592\times10^{-3}$ | 同左（相对偏差 $9\times10^{-43}$） | 是／是／$5.6761\times10^{-3}$ | $-1.81271794$ | $5.32193888\times10^{-2}$ | $\mp3.69061189\times10^{-2}$ |
| 3.0 | $3\times10^{-16}$ | $5.7574\times10^{-8}$ | $1.7077\times10^{-5}$ | $1.4758\times10^{-3}$ | $+8.3881\times10^{-4}$ | $-1.3344\times10^{-2}$ | $+0.6576$ | $1.7020\times10^{-5}$ | $1.7020\times10^{-5}$ | 是／是／$+4.74\times10^{-4}$ | $-2.170$ | $9.564\times10^{-4}$ | $-7.025\times10^{-4}$ |
| 3.5 | $3\times10^{-16}$ | $2.6490\times10^{-10}$ | $1.0388\times10^{-7}$ | $1.9165\times10^{-5}$ | $+7.2289\times10^{-5}$ | $-1.0444\times10^{-3}$ | $+0.7287$ | $1.0361\times10^{-7}$ | $1.0361\times10^{-7}$ | 是／是／$+3.87\times10^{-5}$ | $-2.544$ | $1.229\times10^{-5}$ | $+8.969\times10^{-6}$ |
| 4.0 | $3\times10^{-16}$ | $8.87\times10^{-13}$ | $5.4204\times10^{-10}$ | $1.7006\times10^{-7}$ | $+4.8305\times10^{-6}$ | $-8.8531\times10^{-5}$ | $+0.7903$ | $5.4115\times10^{-10}$ | $5.4115\times10^{-10}$ | 是／是／$+2.47\times10^{-6}$ | $-2.835$ | $1.088\times10^{-7}$ | $-7.867\times10^{-8}$ |
| 4.5 | $4\times10^{-16}$ | $4.2\times10^{-15}$（float 底） | $3.0493\times10^{-12}$ | $1.1280\times10^{-9}$ | $+3.5326\times10^{-7}$ | $-7.2812\times10^{-6}$ | $+0.8443$ | $3.0466\times10^{-12}$ | $3.0451\times10^{-12}$ | 是／是／$+1.75\times10^{-7}$ | $-3.110$ | $7.221\times10^{-10}$ | $+5.174\times10^{-10}$ |
| 4.5 (arb) | $2.1\times10^{-45}$ | $3.62537005\times10^{-15}$ | $3.05030749597\times10^{-12}$ | $1.12800288\times10^{-9}$ | $3.53278042\times10^{-7}$ | $-7.28116221\times10^{-6}$ | $0.844287203$ | $3.04668212591\times10^{-12}$ | 同左（相对偏差 $3\times10^{-36}$） | 是／是／$1.74809\times10^{-7}$ | $-3.10977367$ | $7.22141349\times10^{-10}$ | $5.17380147\times10^{-10}$ |

其他核（引擎 B，六个 $\lambda^2$）：S2 交织残差 $9\times10^{-15}$（$2.0$）→ $1.8\times10^{-4}$（$4.5$，预解式条件数 $10^{12}$ 的 float 极限）；Cauchy 结构 S4（前 $5\times5$ 本征对）残差 $2\times10^{-14}$→$4\times10^{-4}$；间隙–边界不等式在六点全部成立（$|c|\|\beta\|$ 超出 $(\epsilon_2-\epsilon_1)\|D\xi_e\|$ 的因子 $3.4$→$4\times10^5$）；$\mathsf M^{+}=A+\frac12|P\rangle\langle P|$ 至 $9\times10^{-16}$；久期残差 $\le2\times10^{-9}$（B）、$\le6\times10^{-60}$（arb）；$\mathrm{corr}(\Phi,\xi_e)=1.000000$；$\phi_0$（$QW_0^{+,(N)}$ 基态）在六点无节点。$\langle\phi_1,P\rangle$ 的符号随本征向量的符号约定，两引擎在 $2.5$ 处相差一个整体符号（$\mp$）。

**表 6.1b 真素数，$N=160$（arb／mpmath）** —— 见 §6.6（本次记录末尾补入）。

**表 6.2 控制对象（引擎 B，$N=40$；Beurling 另有 arb 行）**

| 情形 | $\epsilon_1^{(N)}$ | $\epsilon_2^{(N)}$ | 间隙 | $c$ | $b_1$ | $d$ | $-cb_1/d$ | $\xi_e$ 无节点 | $\xi_e(a)/\xi_e(0)$ | $\mu_0,\mu_1$；(ND) |
|---|---|---|---|---|---|---|---|---|---|---|
| Beurling $2.3$ | $-1.4065\times10^{-3}$ | $-9.2438\times10^{-2}$ | $-9.1031\times10^{-2}$ | $+0.13877$ | $-0.40360$ | $-0.61527$ | $-9.1031\times10^{-2}$ | **否** | $-8.62\times10^{-2}$ | $-1.5276,\ 0.33161$；成立 |
| Beurling $2.3$ (arb) | $-1.40646408752\times10^{-3}$ | $-9.24376979685\times10^{-2}$ | $-9.1031233881\times10^{-2}$ | $0.138771136$ | $-0.403604598$ | $-0.615268696$ | 同左（$6\times10^{-45}$） | 否 | $-8.62236\times10^{-2}$ | $-1.52757180,\ 0.331609817$ |
| 纯阿基米德 $2.3$ | $-5.9638\times10^{-4}$ | $-0.11675$ | $-0.11615$ | $+0.10533$ | $-0.65360$ | $-0.5927$ | $-0.11615$ | **否** | $-6.56\times10^{-2}$ | — |
| 权 $0.9c_2$ 于 $\log2$，$2.5$ | $+2.1622\times10^{-4}$ | $-1.1801\times10^{-2}$ | $-1.2018\times10^{-2}$ | $+4.159\times10^{-2}$ | $-0.18144$ | $-0.6279$ | $-1.2018\times10^{-2}$ | **否** | $-2.48\times10^{-2}$ | — |
| 权 $1.1c_2$ 于 $\log2$，$2.5$ | $-2.9693\times10^{-3}$ | $+1.3199\times10^{-2}$ | $+1.6168\times10^{-2}$ | $+0.14845$ | $-3.927\times10^{-2}$ | $+0.3606$ | $+1.6168\times10^{-2}$ | 是（不递减） | $+0.102$ | — |

读法：八例中 $b_1<0$ 不变，A1★(ii) 的真假随 $d$ 的符号，$d$ 的符号随 $\xi_e$ 有无节点。Beurling 处 (ND) 成立而 (POS-b) 失败：(POS-b) 比 (ND) 强。

**表 6.3 $\lambda$-扫描（引擎 B，$N=40$）**

- 纯阿基米德族 $\lambda^2\in[1.3,2.3]$：间隙在 $2.105$–$2.110$ 变号；二分给 $\lambda_c^2=2.107593$（$N=20$：$2.113484$；$N=80$：$2.104452$）。交叉处 $c=9\times10^{-10}$（与间隙 $1.1\times10^{-9}$ 同比例趋零），$b_1=-0.6466$，$\xi_e(a)/\xi_e(0)$ 由 $+1.8\times10^{-4}$（$2.1071$）变为 $-1.8\times10^{-4}$（$2.1081$）：**交叉走 $c=0$ 支**。交叉时 $\epsilon_1=\epsilon_2=1.0579\times10^{-3}>0$。
- Beurling 族（原子固定）$\lambda^2\in[2.2,2.6]$：进入时（$2.2$，原子贡献为零）间隙已为 $-5.9\times10^{-2}$，此后单调更负；$\xi_e$ 全程有节点。
- 真素数族 $\lambda^2\in[1.3,4.5]$（步长 $0.1$，E1 预览）：全部有序、$\xi_e$ 全程无节点且在 $(0,a)$ 递减、$c>0$ 单调递减（$0.348\to3.5\times10^{-7}$）、$b_1<0$、$d\in[0.28,0.84]$ 单调递增。

> ⛔ **勘误（历史记录，2026-09-19；原句不改写，按语料惯例只加旁注）**：上一行「**且在 $(0,a)$ 递减**」一句**无来源**——生成该行的 `route-a/legacy/attempts/object/type52-sign-formula--l0.py` 的 `scan()` 只记录 `nodeless`，**从不计算 `decreasing`**（该旗标只在 `run_true` 的六个点 $\lambda^2\ge2.0$ 上算）。按该脚本自身的判据，真素数族的 $\xi_e$ 在 $\lambda^2\in[1.3,1.9)$ **不是非增的**（$\max_{(0,a)}\xi_e'$ 在 $\lambda^2=1.3247$、$N=40$ 处为 $+0.628$；越界在 $x/a\approx0.01$，相对幅度 $2\times10^{-5}$，是 $\xi_e$ 在 $x=0$ 的尖角引起的 Gibbs 型振铃，对一切有限 $N$ 都在，失效区间只随 $N$ 右移）。**该行其余各项（全部有序、无节点、$c>0$ 单调递减、$b_1<0$、$d$ 的范围）历史记录全部复现，无误**；正确且在全段成立的形状陈述是 (END)：$\arg\min_{[0,a]}\xi_e=a$（`A-NODE-ENTERS-AT-BOUNDARY`）。见 `route-a/legacy/attempts/finite/positivity-map.md` §7.4。


**表 6.4 离线假零点集（$V$ 基框架形式，$\gamma_0=t_0-i\delta$，$t_0=14.1347$，前 $2\times10^4$ 个真零点）**

| $a$ | $\delta$ | $N$ | 型 (5.2) 余项 | $\epsilon_1^{(N)}$ | $\epsilon_2^{(N)}$ | 间隙 | $-cb_1/d$ | $c$ | $b_1$ | $\xi_e$ 无节点 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.458 | 0 | 40 | $2\times10^{-15}$ | $1.0444\times10^{-5}$ | $1.8387\times10^{-3}$ | $1.8283\times10^{-3}$ | 同 | $+9.43\times10^{-3}$ | $-0.1113$ | 是 |
| 0.458 | 0.4 | 40 | $2\times10^{-15}$ | $-1.516\times10^{-4}$ | $-4.179\times10^{-4}$ | $-2.663\times10^{-4}$ | 同 | $+1.66\times10^{-3}$ | $-9.52\times10^{-2}$ | 否 |
| 3.0 | 0.4 | 40 | $2\times10^{-14}$ | $-7.6031$ | $-7.6484$ | $-4.529\times10^{-2}$ | 同 | $+2.391$ | $-0.2556$ | 否 |
| 5.0 | 0.4 | 40 | $1\times10^{-13}$ | $-58.088$ | $-58.159$ | $-7.097\times10^{-2}$ | 同 | $+2.890$ | $-0.5527$ | 否 |
| 5.0 | 0.02 | 40 | $3\times10^{-14}$ | $-6.2517\times10^{-2}$ | $-6.5054\times10^{-2}$ | $-2.537\times10^{-3}$ | 同 | $+0.3081$ | $-0.1844$ | 否 |

（第一行是在线真零点的框架矩阵，与素数侧引擎 B 相差 $9.6\times10^{-5}$——$10^4$ 个零点的截断。）$\delta=0.4$、$N=120$、$a\in[3.0,3.5]$（步长 $0.02$）：间隙在 $3.00$–$3.02$、$3.10$–$3.12$、$3.22$–$3.24$、$3.34$–$3.36$、$3.44$–$3.46$ 五次变号（周期 $\pi/(2t_0)=0.111$）。细扫描 $a\in[3.000,3.020]$：交叉在 $3.0015$–$3.0020$，$b_1$ 由 $-0.094$ 过零到 $+0.0125$ 而 $c\approx2.32$ 不动——**$b_1=0$ 支**；$a\approx3.12$、$3.34$ 处 $c$ 降到 $0.038$、$0.023$ 而 $b_1$ 远离零——**$c=0$ 支**；两支交替。

**表 6.5 $3\times3$ 例.** $(a_0,a_1,b_1)=(0,0,0.3)$：偶底 $-0.3$＝奇底 $-0.3$（简并），$c=0$；$(0.1,0,0.3)$：偶底 $-0.2359$、奇底 $-0.3000$，A1(ii) 假，$|c|=0.094$；$(0,0,-0.3)$：偶底 $-0.6$、奇底 $+0.3$，A1(ii) 真，$|c|=\sqrt3$。与命题 2.6 一致。

### 6.6 第二引擎 $N=160$（arb 200 位／mpmath 60 位）

| $\lambda^2$ | 型 (5.2) 余项 | $\epsilon_1^{(N)}$ | $\epsilon_2^{(N)}$ | $\lambda_2^{+,(N)}$ | $c$ | $b_1$ | $d$ | $-cb_1/d$ 对间隙 | (POS) | $\mu_0$ | $\mu_1$ | $\langle\phi_1,P\rangle$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.5 | $4\times10^{-43}$ | $1.02690986564\times10^{-5}$ | $1.72708344122\times10^{-3}$ | $7.6468043\times10^{-2}$ | $7.43756520\times10^{-3}$ | $-0.132612564$ | $0.574502766$ | 相对偏差 $1\times10^{-42}$ | 是／是／$4.534\times10^{-3}$ | $-1.81289347$ | $5.30522553\times10^{-2}$ | $3.67925804\times10^{-2}$ |
| 4.5 | $8\times10^{-45}$ | $2.89895779\times10^{-15}$ | $2.91430482464\times10^{-12}$ | $9.8920004\times10^{-10}$ | $2.81092553\times10^{-7}$ | $-8.74114547\times10^{-6}$ | $0.843946536$ | 相对偏差 $3\times10^{-36}$ | 是／是／$1.39113\times10^{-7}$ | $-3.11006810$ | $6.33341192\times10^{-10}$ | $-4.53618567\times10^{-10}$ |

与第 8–9 轮证书一致：$\lambda^2=2.5$、$N=160$ 的 $\epsilon_1^{(N)}$ 落在 `A-FINITE-N-INSTANCES` 的球 $[1.02690986443,1.02690986684]\times10^{-5}$ 内，$\epsilon_2^{(N)}$ 与其下界 $0.00172708$ 一致；$4.5$ 处 $\epsilon_1^{(N)}=2.9\times10^{-15}$ 在球 $[-3.4\times10^{-14},4.0\times10^{-14}]$ 内，$\lambda_2^{+,(N)}$ 与下界 $9.892\times10^{-10}$ 一致。$b_1$ 随 $N$ 从 $-0.112$（$N=40$）变到 $-0.133$（$160$），$c$ 从 $9.31\times10^{-3}$ 到 $7.44\times10^{-3}$：两者未收敛（它们是有限 $N$ 的量），但符号稳定，间隙 $1.817\to1.717\times10^{-3}$ 按 Ritz 单调下降。

---

## 7. 三名互不可见的复核者

### 7.1 audit_one（严格性）

逐条检查证明。
1. 引理 S 只用 $[D,T]$ 恒等式、$T$ 实对称、$\beta$ 奇 $\eta$ 偶、本征向量宇称纯；对重特征值取宇称纯的本征向量总可以（$\gamma T=T\gamma$）。**通过。**
2. 推论 S1(c) 的 $d\ne0$ 由引理 S 反推，正确；(a)(b) 的「$\le$」而非「$<$」是必要的（$c=0$ 时 $\epsilon_2=\epsilon_1$ 也可能）。**通过。**
3. 定理 X：三处需要核——(i) $D$ 在奇向量上单射（无 $V_0$ 分量）✓；(ii) $\ker(T-\theta)$ 的偶部分一维用的是 (POS-a) 在 $\theta=\epsilon_1^{(N)}$ 处 ✓；(iii) Rolle 一步要 $\phi_o\not\equiv0$ 于 $(0,a)$，奇三角多项式在区间上恒零则恒零 ✓；$\phi_o(a)=0$ 来自引理 0(ii)（$e^{i\omega_na}=(-1)^n$）✓。**通过。**
4. 引理 A：`A-PLASTIC-WINDOW` 的结论是「$QW_\lambda$ 的基态单且正」，由此 $\epsilon_1<\epsilon_2$ 与 $\epsilon_1<\lambda_2(\mathsf M^+)$ 都成立（整个算子的基态单）✓；Ritz 单调性用 $E_{N_0}\subset E_N$ ✓；引理 U 的核心性引用 `CCM25-P3.3` ✓。$N_0$ 非构造——与 A1★ 允许 $N_0(\lambda)$ 一致。**通过，附注：** 引理 U 对偶扇区的收敛要求偶 Fourier 张成是偶扇区的型核心；宇称投影是型有界的（`A-SECTOR-STRUCTURE` `hyp` 已记），故成立。
5. 引理 C：原子进入连续性的两处（$\sin(\omega_nL)=0$、因子 $1-\ell/L$）核对引擎 B 的公式 `diagC = 2*(L-ell)/L*cos(...)`、`offC ∝ sin(2 pi n ell/L) - sin(2 pi m ell/L)` ✓。**通过。**
6. 定理 R：$\inf$ 处 $g=0$ 用连续性与 $g(\lambda_0)>0$ ✓。**通过。**
7. 定理 E(2)：「重特征值仅当 $\epsilon_1\in\mathrm{Sp}A$」的维数计数——对 $E\notin\mathrm{Sp}A$，$\ker(A+\frac12PP^*-E)$ 由 $\xi=-\frac12\langle P,\xi\rangle(A-E)^{-1}P$ 给出，至多一维 ✓。(4) 的「若久期根恰为 $\mu_1$」情形已点名 ✓。**通过。**
8. 定理 C：除以 $\langle\phi_0,P\rangle$ 需其非零，已在 (2) 的假设中 ✓。**通过。**
9. 命题 Z：把定理 1（实 $H^1$ 函数）用于复的 $V_n$ 时按双线性拆成实部虚部即可；绝对收敛由 Lemma 2 的 $|\hat V_n(z)|\le e^{a|\operatorname{Im}z|}V/|z|$ ✓；$\gamma=\omega_{-i}$ 处 $\sin(\gamma a)=0$ 使奇点可去 ✓。**通过。**
10. 引理 U：Rayleigh–Ritz 定理需要 $\bigcup E_N$ 在型范数下稠密于型域——「型核心」正是此义 ✓。**通过。**

**audit_one 结论**：十条 `THM` 全部成立；无状态改变。建议：定理 X 的陈述中把「$\xi_e$ 在 $(-a,a)$ 上不变号」明确为「在开区间不取两种符号」（允许内部零点但不变号），证明未用更强的严格正性——已采纳（§3 定义）。

### 7.2 audit_two（簿记）

1. 表 6.1、6.2、6.4 的每个数与 `route-a/legacy/attempts/object/type52-sign-formula--l0.json`、`route-a/legacy/attempts/object/type52-sign-formula--l0-arb.json` 逐项对照（脚本 `route-a/legacy/attempts/object/type52-sign-formula--review.py`，输出 `route-a/legacy/attempts/object/type52-sign-formula--review.out.txt`）：初稿有三处末位舍入误写（表 6.2 的纯阿基米德 $c$、$0.9c_2$ 的 $b_1$、$1.1c_2$ 的 $c$，均为第五位有效数字），被脚本抓到并改正；改后 123 格 0 处不符。表 6.3 的扫描值直接取自 `route-a/legacy/attempts/object/type52-sign-formula--l0.out.txt`。
2. 十条新 `THM` 记录的 `hyp` 只含 `THM` 记录与经典结果，`dep` 闭包含 `CCM25-L5.1`、`A-PLASTIC-WINDOW`、`CCM25-P3.3`、`CCM25-T3.6`、`A-EXPLICIT-FORMULA-REP`、`A-LEVY-DIRICHLET`、`A-SECTOR-STRUCTURE`（全 `THM`）；`NUM` 记录不在任何 `THM` 的 `hyp` 中。**通过。**
3. 前台文件：A1 卡片 GOAL 改为 A1★，旧 GOAL 划去保留；CRUX、FALSIFY 改写；RH-INDEP 栏加注；`00-CORE` 的 `Q-CONTROL` 加历史记录句；`99-LOG-FROZEN` 条目在 §2 末；U 表新增 `theorem_eighty_two`–`theorem_eighty_six`；`records/audit_thirty/attempts-index.md` 新行；取向文件 §12。反引号引用只用记录 ID，无 P 编号。**通过。**
4. 计划文件已复制入 `attempts/A1/`，其中「交叉是余维二事件」一句按 audit_three 更正为「交叉必伴随边界泛函消失（必要条件）」，并加 $3\times3$ 例的脚注。**通过。**
5. 两引擎规则：表 6.1 的关键数在 $2.5$、$4.5$ 有 float64（引擎 B，求积）与 arb（闭式）两路，相符到 float 精度；其余四个 $\lambda^2$ 只有引擎 B——已在表中标明，且不承重。**通过。**

### 7.3 audit_three（外推）

1. **计划文件的过度外推（抓到并更正）**：计划 §2.2 S3 写「在型 (5.2) 族中偶／奇交叉是余维二事件」。命题 2.6 给出反例：三参数族的交叉集 $\{a_0=a_1\}$ 是余维一的，其上 $c=0$ 自动成立。正确的陈述是「交叉 $\Rightarrow cb_1=0$」（必要条件）。本文件 §2、§3 与计划副本均已改。
2. 表 6.1 的 (POS) 只在 $N=40$（六点）与 $N=160$（两点）核过，是 M2 的 E1 之前的预览，不是「(POS) 对一切 $\lambda$」的证据；(POS-b) 在 $\lambda^2=4.5$ 处是 $\phi_0$ 与 $\phi_1$ 可比混合下的无节点，大 $\lambda$ 下不能由 $\phi_0$ 主导的直觉外推。
3. 注 3.1 的「素数 $2$ 在阿基米德交叉之前进入」是单原子窗口内的观察，解释了 Beurling 反例的时序，但不是 L2 层机制的证明，也不推广到多原子层（那里 $\mu_1$ 已指数小）。
4. 命题 Z 的数值是 $10^5$ 个零点的截断，尾界是 $O(\log T/T)$ 级的粗界；它核对的是恒等式，不是任何关于 A1 的结论。
5. 表 6.4 的离线族只是 C2 测试的数值实现；一阶公式无误差项（`UNVER-OFFLINE-FIRST-ORDER`）。
6. 定理 R 需要 (POS) 在闭区间**每一点**成立，包括端点；「(POS) 在某段失败后恢复而序仍反」不被排除（计划 E1 的逐点问题）。

**audit_three 结论**：无状态改变；一处外推更正；三处范围标注。

### 7.4 合议

无状态改变。$\epsilon_1$ 的符号未碰。计划文件的「余维二」更正是本文件唯一的实质修订。

---

## 8. 评估（M0–M1 验收）

- **M0**：A1★ 登记为 A1 卡片的 GOAL；新记录（§9）；U 表；`Q-CONTROL` 的零点侧控制对象句。**完成。**
- **M1**：引理 S、S1–S4、定理 X、引理 A、引理 C、定理 R、定理 E、定理 C、命题 Z、引理 U 写成带证明的 `THM` 记录；三名复核者；每条定理的**结论**在两个控制对象上核对：Beurling（表 6.2：引理 S、S2、S3、定理 E 逐字成立，A1★(ii) 假，(POS-b) 失败）与离线四元组（表 6.4：型 (5.2)、引理 S 逐字成立，交叉走两支）。**完成。** 未做：定理 X 在连续极限的对应物（`UNVER-CONTINUUM-COUNTERPART`）；(POS) 的系统扫描（M2）。
- 与计划 §1 的三条约束：C1、C2 两问已跑（§0.5）；C3（尺度）——引理 S 正是把待证量写成 $O(1)$ 对象符号的形状，但 $c$、$b_1$ 本身极小（$\asymp\sqrt{\epsilon_1}$），它们的**符号**（而非大小）才是 (POS) 的内容。
- 本文件最有价值的新事实：**(POS-c) 是纯阿基米德族失败的方式**（$c\to0$，节点自边界进入），而素数原子在此之前进入保持 $c>0$。这把 L2 层的任务写成了一句话：证明素数原子使偶基态的端点值不过零。

---

