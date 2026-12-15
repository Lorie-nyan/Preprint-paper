---
rev: 29
route: A
area: limit
records: [A-OFFLINE-ONLINE-BOUND, A-OFFLINE-LEADING-ORDER, UNVER-OFFLINE-FIRST-ORDER, A-NX-IMPLIES-RH, A-OFFLINE-OSCILLATION-NUM, A-NO-CROSSING, A-SECTOR-CONTINUOUS, A-HALFLINE-ZERO-SIDE]
supersedes: []
outcome: ADVANCE
summary: 离线零点有限时宇称间隙的主阶：线上部分在离线指数张成上一致有界（`A-OFFLINE-ONLINE-BOUND`）；满足 (Z1)–(Z4) 的零点集上 $D=-e^{2\Theta a}h(\theta(a))+O(a+e^{2\Theta'a})$，上下界都有（`A-OFFLINE-LEADING-ORDER`）；`UNVER-OFFLINE-FIRST-ORDER` 按政策 3 部分结清；逆向归约 `A-NX-IMPLIES-RH` 的有限情形化归为顶层 Hankel 宇称引理，接触一步只用 `A-NO-CROSSING`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：线上 Rayleigh 商在端点／双端离线指数张成上的显式统一界 S1B；有限离线族双侧最高层渐近 ASY 及 O(a+exp(2Theta_prime a)) 精化；单个四元组的闭式与显式余项、直接夹逼推论；这些主阶定理的独立与增量复核记录 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 离线零点有限时宇称间隙的主阶：接触、变分夹逼、线上部分的一致界与主阶渐近

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 29，其中的状态标注与此不同时以此为准）
>
> - `A-OFFLINE-ONLINE-BOUND` `THM`
> - `A-OFFLINE-LEADING-ORDER` `THM`
> - `UNVER-OFFLINE-FIRST-ORDER` `OPEN`
> - `A-NX-IMPLIES-RH` `CONJ`
> - `A-OFFLINE-OSCILLATION-NUM` `NUM`
> - `A-NO-CROSSING` `THM`
> - `A-SECTOR-CONTINUOUS` `THM`
> - `A-HALFLINE-ZERO-SIDE` `THM`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `UNVER-ROSSER-NT-BOUND` `CLOSED`，由 `A-ZERO-COUNT-UPPER` 结清

## 头部

### CLAIM

- `A-OFFLINE-ONLINE-BOUND`：引理 B0（$\zeta$ 的零点满足局部计数）、引理 B1–B3、定理 S1B（端点族 $a\ge a_0^{\rm end}$、双端族 $a\ge a_0$ 上线上 Rayleigh 商的显式一致界）、推论 S1B.1（$\zeta$）。
- `A-OFFLINE-LEADING-ORDER`：定理 VS (d)（有限离线型的谱）、引理 C1–C4、定理 ASY（主阶，双侧，余项 $O(e^{\Theta a}+e^{2\Theta'a}+1)$）、命题 ASY′（余项 $O(a+e^{2\Theta'a})$）、推论 ASY.3（单个四元组的闭式与一阶式）、推论 ASY.5（直接夹逼，含推论 S1B.4），都对满足 (Z1)–(Z4) 的抽象零点集陈述。
- 接触引理 Σ0 与定理 VS (a)–(c)、(e) 的内容由既有记录承载（`A-NO-CROSSING`、`A-HALFLINE-ZERO-SIDE`、`A-HALFLINE-TOEPLITZ-HANKEL`）；本文给出逐步证明并核对其输入（§I）。
- `UNVER-OFFLINE-FIRST-ORDER` 按政策 3 部分结清；`A-NX-IMPLIES-RH` 的 S1b、S1d 与 S1c 的有限情形改引上面的记录（§III.6）。

### HYP

- `A-SECTOR-CONTINUOUS`、`A-PLASTIC-WINDOW`、`A-INFDIM-DECOMPOSITION`、`CCM25-T3.6`（§I 的接触引理）；
- `A-HALFLINE-TOEPLITZ-HANKEL` (iv)、`A-HALFLINE-ZERO-SIDE` (b)(c)（定理 VS 与 $\zeta$ 的读法）；
- `CLASSIC-ZetaInfiniteZeros`、`CLASSIC-XiEntireFunctional`（引理 B0；$\zeta$ 的读法中的 (Z1)(Z2)）；
- 背景见各部分的依赖一节。

### DEP

`A-NO-CROSSING`（接触引理 Σ0 的内容）；`A-NX-IMPLIES-RH`（逆向归约：S1a 的模型，S1b–S1e 的骨架）；`A-OFFLINE-OSCILLATION-NUM`（控制对象）；`UNVER-OFFLINE-FIRST-ORDER`（部分结清的缺口）；`A-NX-WINDOW`（不使用，理由见 §I.1.4）。全部输入是 `THM` 记录或已入单的 `CLASSIC` 条目（§I.4、§II.7、§III.10）。

---

## 0 总约定

- 本文分三部分：§I 接触引理与变分夹逼；§II 线上部分的一致界；§III 离线零点有限时的主阶渐近；§IV 是复核。各部分的小节写作 §I.1、§II.0 等。
- **(NX)**：对一切 $\lambda>1$，$\epsilon_1(\lambda)\ne\epsilon_2(\lambda)$（`A-STAR-SIMPLE-INF` `OPEN`）。
- **定理 A**（目标）：若 $\zeta$ 的离线零点非空且有限，则 (NX) 不成立。由推论 ASY.2，它化归为顶层 Hankel 宇称引理（HPL）：存在 $a_1$ 使 $h(\theta(a_1))>0$（§III.2）。顶层（实部最大的那一层离线零点）至多含一个四点轨道时 HPL 成立，定理 A 在这一情形已证（§III.6）；顶层含两个以上四点轨道时未证。
- 离线零点无穷的情形（含实部上确界取不到的情形）不在本文范围内。

---

# I 接触引理与变分夹逼

## I.0 约定

- **参数**
  - $\lambda>1$，$a=\log\lambda$，$I_\lambda=[-a,a]$。
  - $\epsilon_1(\lambda)=\min\operatorname{Sp}\mathsf M^+_\lambda$，$\epsilon_2(\lambda)=\min\operatorname{Sp}\mathsf M^-_\lambda$：$QW_\lambda$ 的表示算子 $A_\lambda$ 在偶、奇子空间上的两块（`A-INFDIM-DECOMPOSITION`）。
  - $\Delta(\lambda):=\epsilon_2(\lambda)-\epsilon_1(\lambda)$。
  - 半线记号（`A-HALFLINE-TOEPLITZ-HANKEL`）：$\epsilon_+(a)=\epsilon_1(e^a)$，$\epsilon_-(a)=\epsilon_2(e^a)$，$D(a):=\epsilon_-(a)-\epsilon_+(a)=\Delta(e^a)$。
- **塑性数**：记作 $\varrho=1.3247179572\ldots$，是 $z^3=z+1$ 的唯一实根（记录 `A-PLASTIC-WINDOW` 写作 $\rho$；本文的 $\rho$ 留给零点）。$\sqrt\varrho=1.1509639252\ldots$。
- **(NX)**：对一切 $\lambda>1$，$\epsilon_1(\lambda)\ne\epsilon_2(\lambda)$（`A-STAR-SIMPLE-INF` `OPEN`）。
- **零点侧**（定理 VS 用；记号同 `A-HALFLINE-ZERO-SIDE`）
  - $\rho=\tfrac12+i\gamma_\rho$ 跑遍非平凡零点。离线零点即 $\gamma_\rho\notin\mathbb R$ 者。
  - 对实值的 $w\in BV[0,a]$：$\mathsf Q^\pm(w)=\mathsf T(w)\pm\mathsf X(w)=\mathsf Q^\pm_{\rm on}(w)+\mathsf Q^\pm_{\rm off}(w)$。
  - $\hat w(z)=\int_0^aw(x)e^{izx}dx$。

---

## I.1 输入记录的逐条核对（陈述与定标）

核对的对象是 audit_twenty_eight 的语料：读记录全文与所引 attempt 的证明，并沿 `hyp`、`dep` 求闭包（§I.4）。

### I.1.1 `A-SECTOR-CONTINUOUS` `THM`（`route-a/legacy/attempts/finite/sector-monotonicity.md` 定理 17）

- **所用陈述**：$\epsilon_1,\epsilon_2$ 在 $(1,\infty)$ 上连续。
- **证明核对**：
  - **(a) 左连续。** 由单调性（定理 16 = `A-SECTOR-MONOTONE`）得 $\lim_{\lambda\uparrow\lambda_0}\epsilon\ge\epsilon(\lambda_0)$。反向：取支撑紧含于 $I_{\lambda_0}$ 内部的光滑试验函数，再用一致性（引理 15）。
    - 这一步要用的是「$C_c^\infty(I^\circ)$ 是型核心」。attempt 把它记在 (H5) `CCM25-P3.3` 名下，但该记录只说 $E=\operatorname{span}\{V_n\}$ 是核心。
    - 语料中证明这一事实的是 `A-INTERIOR-FORM-CORE` `THM`。`A-HALFLINE-TOEPLITZ-HANKEL` 的 attempt 引理 H0′ 第 4 步（伸缩 ＋ 磨光）另给了稠密性一步的证明；其第 2、3 步仍用 `A-INTERIOR-FORM-CORE` 的 (1)(2)。
    - 结论不受影响，属**出处不准**（非阻断）。
  - **(b) 右连续。** 取 $\lambda_k\downarrow\lambda_0$ 与归一化的扇区极小元 $v_k$。
    - 由定理 1（`A-LEVY-DIRICHLET`）的分解，$\mathcal E_{\rm arch}(v_k)$ 一致有界。
    - 型定义域紧嵌入 $L^2(I_{\lambda_1})$，故沿子列 $v_k\to v$。这由 `CCM25-T3.6` 的预解紧得到：由谱定理，$(A+c)^{-1}$ 紧 $\Rightarrow(A+c)^{-1/2}$ 紧（本征值趋于零）$\Rightarrow$ 型范数有界集 $=(A+c)^{-1/2}$（$L^2$ 有界集）在 $L^2$ 中相对紧。`WRITE-RULES.md` §11 的背景清单只列了反方向，这里写出这两行。
    - 三部分的下半连续性：阿基米德部分是闭的非负型；极点项秩二；素数项的边界原子满足 $G_v(2a_0)=0$。
    - 本文另核对了两处隐含步骤：
      - $v_k$ 零延拓到 $I_{\lambda_1}$ 后落在 $QW_{\lambda_1}$ 的型定义域中，且 $\mathcal E_{\rm arch}$ 不变。杀死型跳跃型对零延拓不变；按 `A-HALFLINE-TOEPLITZ-HANKEL` (i)，型定义域就是 $\mathcal Q_a$，零延拓不改变 $\hat v$。
      - $\lambda_k$ 充分接近 $\lambda_0$ 时，$(\lambda_0^2,\lambda_k^2]$ 中没有整数。所以「新进入的素数」只可能是 $n=\lambda_0^2$ 这一个边界原子，它在 $QW_{\lambda_0}$ 中按 `CC21-P2.1` 的约定 $n\le\lambda^2$ 已计入，且对支撑在 $I_{\lambda_0}$ 中的 $v$ 贡献为零。
  - 证明正确。
- **定标**：`THM` 正确（无条件陈述；政策 1 (i)）。
  - `hyp` 只写「Compact resolvent, so the bottoms are attained」，没有点名 ID。按政策 1「已证条件以 ID 点名」，宜一次点名证明所用的全部记录：`A-SECTOR-MONOTONE`（定理 16 与引理 15，(a)(b) 都用）、`A-LEVY-DIRICHLET`（定理 1，(b) 的一致界）、`CCM25-T3.6`（取代无 ID 的「Compact resolvent」）、`A-INTERIOR-FORM-CORE`（左连续所需的核心）。
  - 四者都是 `THM`，不成环（复核者核过），不改变定标（非阻断）。本文件把它们写进了该记录的 `hyp`（§I.5）。

### I.1.2 `A-PLASTIC-WINDOW` `THM`（`route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 10、11，推论 11.1）

- **所用陈述**：对 $1<\lambda^2\le\varrho$，$QW_\lambda$ 的谱底是**单重**本征值，本征向量几乎处处严格为正，因而为偶。
- **证明核对**：
  1. **无素数**：$\lambda^2\le\varrho<2$，区间 $(1,\lambda^2]$ 中没有整数，所以 $QW_\lambda=\mathcal E_w-C_\lambda+\Pi$，其中 $\mathcal E_w$ 是阿基米德密度 $w(\tau)=e^{\lvert\tau\rvert/2}/(2\lvert\sinh\tau\rvert)$ 的杀死型跳跃型（`A-LEVY-DIRICHLET` 定理 1）。
  2. **极点项的跳跃形式**：$\Pi$ 的核是 $2\cosh\frac{x-y}2$（`A-BLIND-HYPERPLANE`）。令 $k(\tau)=2\cosh\frac\tau2\mathbf 1_{\lvert\tau\rvert<2a}$，则对 $x\in I$ 有 $\int_{\mathbb R}k(x-y)dy=8\sinh a$。
     - 杀死型跳跃型 $\mathcal E_k(v)=\frac12\iint_{\mathbb R^2}(\tilde v(x)-\tilde v(y))^2k(x-y)$ 满足 $\mathcal E_k(v)=8\sinh a\lVert v\rVert^2-\langle v,\Pi v\rangle$。
     - 于是 $QW_\lambda(v)=\mathcal E_{w-k}(v)+(8\sinh a-C_\lambda)\lVert v\rVert^2$，与记录 `hyp` 第一条一致。
  3. **跳跃密度为正**：$w'=w-k$，即 $0<\lvert\tau\rvert<2a$ 上 $w'=-\kappa$，$\lvert\tau\rvert\ge2a$ 上 $w'=w$（照记录 `hyp` 分段写），其中 $\kappa(\tau)=2\cosh\frac\tau2-\frac{e^{\lvert\tau\rvert/2}}{2\lvert\sinh\tau\rvert}$。
     - 本文独立核对了门槛。令 $z=e^{\lvert\tau\rvert}$，则 $\kappa=0\iff(z+1)^2(z-1)=z^2\iff z^3-z-1=0$。
     - 又 $\frac{d}{d\tau}\log\frac{e^{\tau/2}}{\sinh\tau}=\frac12-\coth\tau<0$（$\tau>0$），而 $\cosh\frac\tau2$ 递增，所以 $\kappa$ 在 $(0,\infty)$ 上严格递增。$\tau\to0^+$ 时 $\kappa\to-\infty$，且 $\kappa(\log\varrho)=0$。
     - 故 $2a\le\log\varrho$ 时，$w'>0$ 于 $0<\lvert\tau\rvert<2a$（含端点情形 $\lambda^2=\varrho$：开区间上严格）。
     - $\lvert\tau\rvert\ge2a$ 时 $w'=w>0$。
     - 可积性条件（$\int\min(1,\tau^2)w'<\infty$；在 $\varepsilon<\lvert\tau\rvert<2a$ 上有界；在 $\lvert\tau\rvert>\varepsilon$ 上可积）由 $w\sim\frac1{2\lvert\tau\rvert}$（$\tau\to0$）与 $w\sim e^{-\lvert\tau\rvert/2}$（$\lvert\tau\rvert\to\infty$）给出。
  4. **Perron–Frobenius**：`A-PF-FARIS-IN-CORPUS` (iv) 适用于 $\mathcal E_{w'}$ 减常数。谱底是本征值由 `CCM25-T3.6` 给出。结论：谱底单重，本征向量 $>0$ a.e. 且为偶。
     - PF 定理在实 $L^2$ 上陈述。$QW_\lambda$ 与复共轭交换（`A-HALFLINE-TOEPLITZ-HANKEL` (iv) 的证明：$\bar E=E$），所以复本征空间是实本征空间的复化，复重数等于实重数。
     - 一处衔接要说明：PF 定理所用的闭型（$\mathcal E_{w'}$ 在其自然定义域上）与 $QW_\lambda$ 的闭包是同一个型。二者相差有界型，自然定义域都是 $\{v:\int\log(2+\lvert t\rvert)\lvert\hat v\rvert^2<\infty\}$，与 `A-HALFLINE-TOEPLITZ-HANKEL` (i) 的 $Q=\mathcal Q_a$ 一致。
  - attempt 正文的推论 11.1 写的是「有界位势」，更正登记已改为「下有界位势」。记录用的是把杀灭并入跳跃型、位势取常数 $8\sinh a$ 的版本，不受影响。
- **定标**：`THM` 正确（无条件陈述；`hyp` 点名的 `A-LEVY-DIRICHLET`、`A-BLIND-HYPERPLANE`、`A-PF-FARIS-IN-CORPUS`、`CCM25-T3.6` 都是 `THM`）。
  - 记录的 note 警告「窗口内无素数、纯阿基米德」。这对锚点用法无妨：Σ0 只用到窗口内 $\Delta>0$ 这一结论。

### I.1.3 `A-INFDIM-DECOMPOSITION` `THM`（`route-a/legacy/attempts/limit/infdim-star-reduction.md` 定理 1）

- **所用陈述**：
  - $\theta_\lambda:=\min\operatorname{Sp}A_\lambda=\min\{\epsilon_1,\epsilon_2\}$ 是孤立、有限重的本征值；
  - $\dim\ker(A_\lambda-\theta_\lambda)=\dim\ker(\mathsf M^+-\theta_\lambda)+\dim\ker(\mathsf M^--\theta_\lambda)$。
- **证明核对**：
  - 反射 $R$ 与 $A_\lambda$ 交换：型对 $R$ 不变，因为 $\mathcal W(g^\vee)=\mathcal W(g)$（`A-HALFLINE-TOEPLITZ-HANKEL` (ii)），或直接由符号表示。所以 $A_\lambda=\mathsf M^+\oplus\mathsf M^-$。
  - 两块都预解紧（`CCM25-T3.6`），谱底都是本征值。
  - 直和的谱是两块谱的并，本征空间是两块本征空间的直和。初等，正确。
- **定标**：`THM` 正确。

### I.1.4 对照记录（不作为输入）

- **`A-NO-CROSSING` `THM`（定理 18）**：$\lambda_c:=\sup\{\Lambda:\Delta>0\text{ 于 }(1,\Lambda)\}\ge\sqrt\varrho$，且 $\lambda_c<\infty\Rightarrow\Delta(\lambda_c)=0$。这正是 Σ0 的内容（注 Σ0.3）。
  - 记录的 `concl` 正确。
  - attempt 定理 18 (iii) 多写了一句「本征空间由一个偶向量与一个奇向量张成」，陈述与证明末句也称「二重简并」。这要求两个扇区的谱底在 $\lambda_c$ 处都单重，不能由该证明得到：偶的一半是 (SIMP)（`A-SIMP-INF` `OPEN`，语料中只指**偶**扇区单重）在 $\lambda_c$ 处的实例，奇的一半语料中没有记录；`A-MULTIPLICITY-TRANSFER-INF-PRIM` 只给 $\lvert m^+-m^-\rvert\le1$，由一半推不出另一半。
  - 能证的是：$\dim\ker(A_{\lambda_c}-\theta)\ge2$，且本征空间含一个非零偶向量与一个非零奇向量（`A-INFDIM-DECOMPOSITION`）。这是**措辞过头**（非阻断，不进 `concl`），本文件登记了更正（§I.5）。
- **`A-PARITY-RECOVERY-INF` `THM-COND`**：(NX) $\Rightarrow\epsilon_1<\epsilon_2$ 对一切 $\lambda$。它是推论 Σ0.1 的逆否；因前件 (NX) 未证，定标 `THM-COND` 正确。
- **`A-INFDIM-PARITY-FREE` `THM`**：等价式，⇒ 方向用同一论证。定标 `THM` 正确（政策 1 (ii)）。
- **`A-NX-WINDOW` `THM-CA`**：未使用。
  - 接触点的存在（推论 Σ0.1）只需一个锚点 $\lambda_0$ 上的 $\Delta(\lambda_0)>0$；定理 Σ0 的二分、$\lambda_*>\sqrt\varrho$ 与 $\lambda_c\ge\sqrt\varrho$ 要用整段窗口 $(1,\sqrt\varrho]$。`A-PLASTIC-WINDOW` 给出整段窗口，足够。
  - 若在一条拟标 `THM` 的记录（例如定理 A）的 `hyp` 中点名 `A-NX-WINDOW`，按 `E-PROP` 该记录只能标 `THM-CA`。`THM-COND` 记录点名 `THM-CA` 则是合法的（下限是 `CONJ`）。
  - **注意**：audit_twenty_eight 的 `A-NX-IMPLIES-RH` 在 `concl` 与 `dep` 中写的是「小 $\lambda$ 处的 $\epsilon_1<\epsilon_2$ 由 `A-NX-WINDOW` 给出」。本文件把 S1d 改引 `A-NO-CROSSING`（§I.5），理由有三：
    - 目标是条件定理「RH $\Leftarrow$ (NX)」：它的 `hyp` 中未证的前提只有 `A-STAR-SIMPLE-INF`，其余都是 `THM` 记录；
    - 「已证」只取语料内的 `THM`，尽量不用 `THM-CA`；
    - S1d 的逻辑前提应在 `hyp` 中以 ID 点名（`records/audit_thirty/SCHEMA.md` §1.3）。

### I.1.5 核对结论

| 记录 | 状态 | 陈述 | 定标 | 发现 |
|---|---|---|---|---|
| `A-SECTOR-CONTINUOUS` | `THM` | 正确 | 正确 | 非阻断：核心的出处应为 `A-INTERIOR-FORM-CORE`；`hyp` 宜点名 `A-SECTOR-MONOTONE`、`A-LEVY-DIRICHLET`、`CCM25-T3.6`、`A-INTERIOR-FORM-CORE` |
| `A-PLASTIC-WINDOW` | `THM` | 正确（门槛 $z^3=z+1$ 独立复核） | 正确 | 无 |
| `A-INFDIM-DECOMPOSITION` | `THM` | 正确 | 正确 | 无 |
| `A-NO-CROSSING`（对照） | `THM` | `concl` 正确 | 正确 | 非阻断：attempt 定理 18 的「二重简并」「由一偶一奇向量张成」过头，须两扇区谱底在 $\lambda_c$ 处都单重 |
| `A-NX-IMPLIES-RH`（下游） | `CONJ` | — | — | S1d 改引 `A-NO-CROSSING`，不引 `A-NX-WINDOW`（目标定理只容许 (NX) 一个未证前提、只用 `THM`、以 ID 点名；§I.5） |

---

## I.2 锚点引理与定理 Σ0

**引理 Σ0.0（锚点）** `THM`。对一切 $\lambda\in(1,\sqrt\varrho]$，$\Delta(\lambda)>0$。

*证.*
1. 由 `A-PLASTIC-WINDOW`，$\theta_\lambda=\min\operatorname{Sp}A_\lambda$ 是单重本征值，且有一个偶的本征向量 $\varphi$。
2. 由 `A-INFDIM-DECOMPOSITION`，$1=d_++d_-$，其中 $d_\pm:=\dim\ker(\mathsf M^\pm-\theta_\lambda)$。
3. $\varphi$ 为偶，故 $d_+\ge1$，从而 $d_+=1$、$d_-=0$。
4. 于是 $\theta_\lambda\in\operatorname{Sp}\mathsf M^+$，得 $\epsilon_1\le\theta_\lambda=\min\{\epsilon_1,\epsilon_2\}\le\epsilon_1$，即 $\epsilon_1=\theta_\lambda$。
5. $\epsilon_2$ 是 $\mathsf M^-$ 的本征值（`CCM25-T3.6`）。若 $\epsilon_2=\theta_\lambda$，则 $d_-\ge1$，矛盾。又 $\epsilon_2\ge\theta_\lambda$，故 $\epsilon_2>\theta_\lambda=\epsilon_1$。$\square$

**定理 Σ0（接触引理）** `THM`。设 $\lambda_1>1$。则下面两者恰有一个成立：
- **(A)** $\Delta>0$ 于 $(1,\lambda_1]$；
- **(B)** 存在 $\lambda_*\in(\sqrt\varrho,\lambda_1]$ 使 $\Delta(\lambda_*)=0$。

(B) 成立时，可取 $\lambda_*$ 为 $\Delta$ 在 $(1,\lambda_1]$ 中的**最小**零点，此时 $\Delta>0$ 于 $(1,\lambda_*)$。在每个零点 $\lambda_*$ 处：
- $\theta_{\lambda_*}=\epsilon_1(\lambda_*)=\epsilon_2(\lambda_*)$；
- $\dim\ker(A_{\lambda_*}-\theta_{\lambda_*})\ge2$，且本征空间含一个非零偶函数与一个非零奇函数，即 $QW_{\lambda_*}$ 的基态偶／奇简并。

*证.*
1. **互斥**：(B) 给出 $\Delta$ 在 $(1,\lambda_1]$ 中的一个零点，与 (A) 矛盾。
2. **穷尽**：设 (A) 不成立。令 $Z_-:=\{\lambda\in(1,\lambda_1]:\Delta(\lambda)\le0\}\ne\varnothing$。
   - 由 `A-SECTOR-CONTINUOUS`，$\Delta$ 在 $(1,\infty)$ 上连续，所以 $Z_-$ 在 $(1,\lambda_1]$ 中相对闭。
   - 由引理 Σ0.0，$Z_-\subset(\sqrt\varrho,\lambda_1]$。
   - 令 $\lambda_*:=\inf Z_-\ge\sqrt\varrho>1$。$Z_-$ 相对闭且远离 $1$，故 $\lambda_*\in Z_-$，即 $\Delta(\lambda_*)\le0$；从而 $\lambda_*>\sqrt\varrho$（因 $\Delta(\sqrt\varrho)>0$）。
   - 由下确界的定义，$\Delta>0$ 于 $(1,\lambda_*)$；由连续性，$\Delta(\lambda_*)=\lim_{\lambda\uparrow\lambda_*}\Delta(\lambda)\ge0$。
   - 故 $\Delta(\lambda_*)=0$，(B) 成立，且 $\lambda_*$ 是最小零点。
3. **简并**：在零点处 $\epsilon_1=\epsilon_2=\min\{\epsilon_1,\epsilon_2\}=\theta_{\lambda_*}$。两块的谱底都是本征值（`CCM25-T3.6`），所以 $d_\pm\ge1$。由 `A-INFDIM-DECOMPOSITION`，$\dim\ker=d_++d_-\ge2$。$\square$

> **只证到「$\ge2$」**：「$=2$」须两扇区谱底在 $\lambda_*$ 处都单重。偶的一半是 (SIMP)（`A-SIMP-INF` `OPEN`）在 $\lambda_*$ 处的实例，奇的一半语料中没有记录。本文不用。

**推论 Σ0.1（读法）** 若存在 $\lambda_1>1$ 使 $\epsilon_2(\lambda_1)<\epsilon_1(\lambda_1)$，则：
- $\lambda_1>\sqrt\varrho$；
- 存在 $\lambda_*\in(\sqrt\varrho,\lambda_1)$ 使 $\epsilon_1(\lambda_*)=\epsilon_2(\lambda_*)$，故 (NX) 在 $\lambda_*$ 处不成立。

若只知 $\epsilon_2(\lambda_1)\le\epsilon_1(\lambda_1)$，结论同样成立，但 $\lambda_*\in(\sqrt\varrho,\lambda_1]$。

*证.* $\Delta(\lambda_1)<0$，故 (A) 不成立，由定理 Σ0 得 (B)。又 $\Delta(\lambda_1)\ne0$，故 $\lambda_*\ne\lambda_1$。由引理 Σ0.0，$\lambda_1>\sqrt\varrho$。$\square$

**推论 Σ0.2（半线坐标）** 若存在 $a_1>0$ 使 $D(a_1)<0$，则存在 $a_*\in(\tfrac12\log\varrho,a_1)$ 使 $D(a_*)=0$。这是定理 A 所用的形式：主阶渐近（§III）与顶层 Hankel 宇称引理给出某个大的 $a$ 使 $D(a)<0$，本推论把它转成接触点。

**注 Σ0.3（与语料的对应）**
- 在共同输入下，定理 Σ0 与 `A-NO-CROSSING` 等价：$\lambda_*>\sqrt\varrho$ 要用 $\Delta(\sqrt\varrho)>0$，简并形态要用 `A-INFDIM-DECOMPOSITION` 与 `CCM25-T3.6`，这些不在该记录的 `concl` 中。由 $\lambda_c$ 的定义（及 $\Delta$ 的连续性），「(A) 对 $\lambda_1$ 成立」等价于 $\lambda_1<\lambda_c$。所以 (B) 就是「$\lambda_c\le\lambda_1$，且 $\Delta(\lambda_c)=0$」：$\lambda_c<\infty$ 时 $\lambda_c$ 就是 $\Delta$ 的最小零点。
- 推论 Σ0.1 的逆否，就是 `A-PARITY-RECOVERY-INF` 的结论：(NX) $\Rightarrow\Delta>0$ 于 $(1,\infty)$。
- 本文的证明不经这两条记录，只用 §I.1 核对过的三条输入；给出它，是为了把依赖链写全。

**注 Σ0.4（为什么不需要证书窗口）**
- 接触点的存在只要求一个 $\Delta>0$ 的锚点；定理 Σ0 的二分与 $\lambda_*>\sqrt\varrho$ 用整段窗口 $(1,\sqrt\varrho]$，`A-PLASTIC-WINDOW` 已经给出。
- `A-NX-WINDOW` 把窗口延长到 $\lambda^2\le4.5$，只改善 $\lambda_c$ 的下界（$\lambda_c>\sqrt{4.5}$），对 Σ0 的逻辑没有贡献，反而会把 `THM-CA` 带进依赖链。

---

## I.3 定理 VS（变分夹逼）

记号：对 $a>0$ 与实值的 $0\ne w\in BV[0,a]$，令 $\mathcal R^\pm_a(w):=\mathsf Q^\pm(w)/\lVert w\rVert^2$，并令
$$\mu^\pm_{\rm off}(a):=\inf_{0\ne w\in BV[0,a]}\frac{\mathsf Q^\pm_{\rm off}(w)}{\lVert w\rVert^2}\in[-\infty,\infty).$$

**定理 VS** `THM`。设 $a>0$。

**(a) 精确刻画**
$$\epsilon_\pm(a)=\inf_{0\ne w\in BV[0,a]}\frac{\mathsf Q^\pm_{\rm on}(w)+\mathsf Q^\pm_{\rm off}(w)}{\lVert w\rVert^2},\qquad \mathsf Q^\pm_{\rm on}\ge0 .$$

**(b) 两侧界**　对每个实值的 $0\ne w\in BV[0,a]$，
$$\mu^\pm_{\rm off}(a)\ \le\ \epsilon_\pm(a)\ \le\ \frac{\mathsf Q^\pm_{\rm off}(w)}{\lVert w\rVert^2}+\frac{\mathsf Q^\pm_{\rm on}(w)}{\lVert w\rVert^2}.$$

**(c) 宇称差的夹逼**　对任意实值的 $0\ne w_\pm\in BV[0,a]$，
$$\mu^-_{\rm off}(a)-\mathcal R^+_a(w_+)\ \le\ D(a)\ \le\ \mathcal R^-_a(w_-)-\mu^+_{\rm off}(a),$$
（$\mu=-\infty$ 时相应一侧是平凡的）。特别地，**$D(a)<0$ 的充分条件**是：存在 $w_-$ 使
$$\frac{\mathsf Q^-_{\rm off}(w_-)+\mathsf Q^-_{\rm on}(w_-)}{\lVert w_-\rVert^2}<\mu^+_{\rm off}(a).$$

**(d) 离线部分有限**（一般命题）　设 $\Gamma\subset\mathbb C\setminus\mathbb R$ 是有限集，$m_\gamma\ge1$（$\gamma\in\Gamma$）；不要求 $\lvert\operatorname{Im}\gamma\rvert\le\frac12$。对实的 $w\in L^2(0,a)$ 令
$$\mathsf Q^\pm_{\Gamma}(w):=\sum_{\gamma\in\Gamma}m_\gamma\operatorname{Re}[\hat w(-\gamma)\hat w(\gamma)\pm\hat w(\gamma)^2].$$
则对每个 $a>0$：
- $\mathsf Q^\pm_\Gamma$ 是实 $L^2(0,a)$ 上的有界二次型，记其自伴算子为 $K^\pm_a$。
- $K^\pm_a$ 的秩有限，值域含于
  $$V_a:=\operatorname{span}_{\mathbb R}\{\operatorname{Re}e^{i\gamma x},\operatorname{Im}e^{i\gamma x}:\gamma\in\Gamma\cup(-\Gamma)\}\subset L^2(0,a),$$
  $\dim V_a\le2\cdot\#(\Gamma\cup(-\Gamma))\le4\cdot\#\Gamma$。
  - $\hat w(-\gamma)$ 对应的实泛函是 $\operatorname{Re}e^{-i\gamma x}$、$\operatorname{Im}e^{-i\gamma x}$，所以 $-\Gamma$ 必须计入。
  - 若 $\Gamma=-\Gamma$，$V_a$ 只需对 $\Gamma$ 取张成。对 $\zeta$（$\Gamma$ 为离线的 $\gamma_\rho$），这由零点集在 $s\mapsto1-s$ 下的对称（`CLASSIC-ZetaInfiniteZeros`）给出。
- **对 $\zeta$ 的读法**：若 $\zeta$ 的离线零点只有有限个（计重数），取 $\Gamma$ 为离线的 $\gamma_\rho$、$m_\gamma=m_\rho$，则 $\mathsf Q^\pm_\Gamma$ 在 $BV[0,a]$ 上就是 $\mathsf Q^\pm_{\rm off}$（`A-HALFLINE-ZERO-SIDE` (b)），下列结论对 $\mu^\pm_{\rm off}(a)$ 与 $\epsilon_\pm(a)$ 成立。
- $$\inf_{0\ne w\in BV[0,a]}\frac{\mathsf Q^\pm_\Gamma(w)}{\lVert w\rVert^2}=\min\operatorname{Sp}K^\pm_a=\min\{0,\ \lambda_{\min}(K^\pm_a|_{V_a})\}\in(-\infty,0];$$
  对 $\zeta$ 即 $\mu^\pm_{\rm off}(a)=\min\operatorname{Sp}K^\pm_a$，于是 $\epsilon_\pm(a)\ge\min\operatorname{Sp}K^\pm_a$。
- 显式界：$\lvert\hat w(z)\rvert^2\le\lVert w\rVert^2\int_0^ae^{-2x\operatorname{Im}z}dx$。对 $\gamma=\gamma_0-i\delta\in\Gamma$，$\lvert\hat w(\pm\gamma)\rvert\le\lVert w\rVert\,e^{\lvert\delta\rvert a}/\sqrt{2\lvert\delta\rvert}$，故
  $$\lVert K^\pm_a\rVert\le\sum_{\gamma\in\Gamma}\frac{m_\gamma\,e^{2\lvert\delta_\gamma\rvert a}}{\lvert\delta_\gamma\rvert}.$$
- 上述下确界关于 $a$ 不增（$BV[0,a]\subset BV[0,a']$，零延拓不改变 $\mathsf Q_\Gamma$）。

**(e) 没有离线零点**（读法，不单独定标）　若一切非平凡零点都在临界线上，则对一切 $a>0$，$\epsilon_\pm(a)\ge0$，从而由 `A-INFDIM-DECOMPOSITION`，$QW_\lambda\ge0$。这是 Weil 判据平凡方向在半局部型上的形式：`A-EXPLICIT-FORMULA-REP` 的 `hyp` 已写出线上项 $\lvert\hat v(\gamma)\rvert^2\ge0$，`CCM24-PN` 的 ⇒ 方向（其 note：「没有未证前提」）是同一件事。本条只是它们的读法，不另建记录。

*证.*
- **(a)**：由 `A-HALFLINE-TOEPLITZ-HANKEL` (iv)，$\epsilon_\pm(a)=\inf_{BV}\mathsf Q^\pm/\lVert w\rVert^2$；由 `A-HALFLINE-ZERO-SIDE` (b)，在 $BV$ 上 $\mathsf Q^\pm=\mathsf Q^\pm_{\rm on}+\mathsf Q^\pm_{\rm off}$，且 $\mathsf Q^\pm_{\rm on}\ge0$。
- **(b)**：左边是 `A-HALFLINE-ZERO-SIDE` (c)（或由 (a) 与 $\mathsf Q_{\rm on}\ge0$）；右边是 `A-HALFLINE-TOEPLITZ-HANKEL` (iv) 的最后一句，再用 (a) 的分解。
- **(c)**：$D=\epsilon_--\epsilon_+$；对 $\epsilon_-$ 取 (b) 的下界或上界，对 $\epsilon_+$ 取另一侧。
- **(d)**：
  1. 对 $w\in L^2(0,a)$，$\hat w$ 是整函数，Cauchy–Schwarz 给出上列界。所以有限和是 $L^2$ 连续的实二次型。
  2. 写 $\hat w(\zeta)=\langle c_\zeta,w\rangle+i\langle s_\zeta,w\rangle$，$c_\zeta=\operatorname{Re}e^{i\zeta x}$，$s_\zeta=\operatorname{Im}e^{i\zeta x}$。$\mathsf Q^\pm_\Gamma$ 中出现的是 $\hat w(\gamma)$ 与 $\hat w(-\gamma)$（$\gamma\in\Gamma$），所以 $\mathsf Q^\pm_\Gamma(w)=q(\langle f_1,w\rangle,\dots,\langle f_r,w\rangle)$，其中 $q$ 是 $\mathbb R^r$ 上的实二次型，$f_j$ 跑遍 $c_\zeta,s_\zeta$（$\zeta\in\Gamma\cup(-\Gamma)$）。
     - 由 $\overline{e^{i\zeta x}}=e^{-i\bar\zeta x}$，$\zeta$ 与 $-\bar\zeta$ 给出同一对函数，所以维数界可以更小；这里不需要。
  3. 于是 $K^\pm_a=\sum_{jk}q_{jk}\lvert f_j\rangle\langle f_k\rvert$，值域含于 $V_a$，且在 $V_a^\perp$ 上为零。
  4. $L^2(0,a)$ 无穷维而 $V_a$ 有限维，故 $\ker K^\pm_a\supset V_a^\perp\ne0$，$\operatorname{Sp}K^\pm_a=\{0\}\cup\operatorname{Sp}(K^\pm_a|_{V_a})$。所以 $\inf_{\lVert w\rVert=1}\langle w,K^\pm_aw\rangle=\min\operatorname{Sp}K^\pm_a$。
  5. $BV[0,a]$ 在 $L^2(0,a)$ 中稠密（含阶梯函数），而 $w\mapsto\mathsf Q^\pm_\Gamma(w)/\lVert w\rVert^2$ 在 $L^2\setminus\{0\}$ 上连续，所以下确界在 $BV$ 上与在 $L^2$ 上相同。
  6. 对 $\zeta$ 与 $w\in BV$，有限和与 `A-HALFLINE-ZERO-SIDE` (b) 中离线项的子和是同一个式子。
  7. 单调性：$\mathsf Q_\Gamma(w)$ 只依赖 $w$（看作支撑在 $[0,a]$ 中的函数），与 $a$ 无关；这与 `A-HALFLINE-TOEPLITZ-HANKEL` (iii) 对 $\mathsf T,\mathsf X$ 的一致性相同。
  - 复核者的玩具核对（$a=3$，$\gamma_0=14.134725$，$\delta=0.3$）：四点轨道时值域在 $V_a$ 外的残差 $\le6.5\times10^{-16}$，$\min\operatorname{Sp}K=\min\{0,\lambda_{\min}(K|_{V_a})\}$；只放一个 $\gamma$ 而 $V_a$ 不计 $-\gamma$ 时，残差 $0.707$，两者不等。这正是 $-\Gamma$ 必须计入的原因。
- **(e)**：离线项的和为空，$\mathsf Q^\pm_{\rm off}=0$，由 (b) 得 $\epsilon_\pm\ge0$；再由 `A-INFDIM-DECOMPOSITION`，$\min\operatorname{Sp}A_\lambda=\min\{\epsilon_1,\epsilon_2\}\ge0$。$\square$

**注 VS.1（定理 VS 的用处）**
- (b) 与 (c) 是主阶渐近（§III）与定理 A 的起点。
- §III 在离线零点有限时证明：
  $$\mu^+_{\rm off}(a)=e^{2\Theta a}\lambda_{\min}(\mathcal H_{\theta(a)})+O(e^{\Theta a}+e^{2\Theta'a}+1);$$
  并且 (b) 右端在截断的底本征向量上取到同一主阶（用定理 S1B 控制 $\mathsf Q_{\rm on}$，§II.2）。
- 于是 (c) 的两端在主阶上相合，给出 $D(a)$ 的精确主阶。
- (c) 的充分条件是定理 A 实际要验证的不等式：顶层 Hankel 宇称引理给出主阶 $-e^{2\Theta a}h(\theta(a))<0$，余项由 §III 控制。

---

## I.4 依赖链上的非 `THM` 输入

**结论：没有。**

**做法**：
- 沿 `hyp` 中以反引号点名的 ID 求传递闭包；
- 另沿 `hyp` ∪ `dep` 求闭包，并列出从「只经 `THM` 记录可达的区域」进入非 `THM` 记录的全部边，逐条判定。
- 复核者用独立脚本得到同样的计数。

| 结论 | 沿 `hyp` 的闭包 | 沿 `hyp`∪`dep` | 入单的经典结果（`CLASSIC-*`） | 以引用完成的文献 `THM`（`L-NOREG`） |
|---|---|---|---|---|
| 引理 Σ0.0、定理 Σ0 | 8 条，全 `THM`：`A-SECTOR-CONTINUOUS`、`A-PLASTIC-WINDOW`、`A-INFDIM-DECOMPOSITION`、`CCM25-T3.6`、`A-BLIND-HYPERPLANE`、`A-PF-FARIS-IN-CORPUS`、`A-LEVY-DIRICHLET`、`CC21-P2.1` | 15 条，全 `THM`（多出的 `A-SECTOR-MONOTONE`、`A-QW-IS-TOEPLITZ`、`CCM25-P3.3`、`CCM25-C3.7`、`CC21-L2.5`、`CC21-L2.6`、`CC21-L2.7` 只经 `dep` 到达） | `CLASSIC-DigammaSeriesBinet`（经 `A-LEVY-DIRICHLET`） | `CC21-P2.1`、`CC21-L2.5`、`CC21-L2.6`、`CC21-L2.7`、`CCM25-P3.3`、`CCM25-T3.6`、`CCM25-C3.7` |
| 推论 Σ0.1、Σ0.2 | 读法，无独立状态（单独成条是带未证前件的蕴含式，按政策 1 为 `THM-COND`） | — | — | — |
| 定理 VS | 8 条，全 `THM`：`A-HALFLINE-ZERO-SIDE`、`A-HALFLINE-TOEPLITZ-HANKEL`、`A-EXPLICIT-FORMULA-PROOF`、`A-LEVY-DIRICHLET`、`A-INTERIOR-FORM-CORE`、`CCM25-P3.3`、`CCM25-T3.6`、`CC21-P2.1` | 143 条（audit_twenty_eight 的索引），其中非 `THM` 56 条。进入非 `THM` 的边恰有三条，全是 `dep` 边，都不是逻辑输入：(1) `A-HALFLINE-ZERO-SIDE`→`A-NX-IMPLIES-RH` `CONJ`，只是「与 S1a 写出的秩二型一致」这句注释的出处（本文件删去了这条边，§I.5）；(2) `A-HANKEL-POLE-VS-TRIVIAL`→`CCM25-GAP1` `OPEN`，只出现在该记录的 `dep` 中，是主题引用；(3) `A-ZERO-COUNT-UPPER`→`UNVER-ROSSER-NT-BOUND` `CLOSED`，是它结清的缺口 | `CLASSIC-XiEntireFunctional`、`CLASSIC-ZetaEulerLogDerivative`、`CLASSIC-HadamardOrderOne`、`CLASSIC-ZetaInfiniteZeros`、`CLASSIC-DigammaSeriesBinet` | 同上，另有 `CCM25-P3.3`、`CCM25-T3.6` |

**附带观察**：Σ0 的 `hyp` 闭包不含 §I.1.1 认定为逻辑输入的 `A-SECTOR-MONOTONE`、`A-INTERIOR-FORM-CORE`（audit_twenty_eight 中它们只在 `A-SECTOR-CONTINUOUS` 的 `dep` 里或根本不在），这正是本文件补写该记录 `hyp` 的原因（§I.5）。

**背景**（`WRITE-RULES.md` §11 的界线内）：
- 介值定理与连续函数零点集相对闭；
- 预解紧蕴含型定义域紧嵌入（§I.1.1 (b) 写出了两行推导）；
- 直和算子的谱；
- 有限秩自伴算子的谱；
- $BV$ 在 $L^2$ 中稠密；Cauchy–Schwarz。

---

## I.5 本文件对索引与更正登记的改动（接触一步）

- **Σ0 不另建记录**（`P-ONEHOME`）：内容已在 `A-NO-CROSSING` `THM`。
- **`A-NO-CROSSING`**：`hyp` 补 `A-INFDIM-DECOMPOSITION`（锚点一步就是引理 Σ0.0，要用这条记录；它是 `THM`，不成环）。`note` 补接触一步的读法（记录用语料记号 $\rho$ 记塑性数）：若某 $\lambda_1$ 有 $\epsilon_2(\lambda_1)\le\epsilon_1(\lambda_1)$，则 $\sqrt\rho<\lambda_c\le\lambda_1$，且 $\epsilon_1(\lambda_c)=\epsilon_2(\lambda_c)$，(NX) 在 $\lambda_c$ 处不成立；这一步只用 `THM` 输入，不用 `A-NX-WINDOW`。
- **`A-SECTOR-CONTINUOUS`**：`hyp` 一次点名证明所用的四条记录 `CCM25-T3.6`、`A-SECTOR-MONOTONE`、`A-LEVY-DIRICHLET`、`A-INTERIOR-FORM-CORE`，取代无 ID 的「Compact resolvent」；定标不变。
- **`A-NX-IMPLIES-RH`**：S1d 在 `hyp` 中点名 `A-NO-CROSSING`，`concl` 中「由 `A-NX-WINDOW` 给出」一句改写，`dep` 去掉 `A-NX-WINDOW`（§I.1.4）；其余改动见 §III.6。
- **`A-HALFLINE-ZERO-SIDE`**：`dep` 去掉 `A-NX-IMPLIES-RH`。这条边只是「与 S1a 写出的秩二型一致」这句注释的出处；`A-NX-IMPLIES-RH` 的 `dep` 加上本文件的两条新记录之后，它会使 `dep` 图成环（`history/corpus-audit_thirty/toolchain/04-xref.py` 的不变量 [R]）。注释本身仍在该记录的 `concl` 中。
- **更正登记**（`records/audit_thirty/corrections.jsonl`，正文不改）：`route-a/legacy/attempts/finite/sector-monotonicity.md` 定理 18 (iii) 的「二重简并」「本征空间由一个偶向量与一个奇向量张成」改读为「维数 $\ge2$，含一个非零偶向量与一个非零奇向量」（§I.1.4）；同文件 (H5)：$C_c^\infty(I^\circ)$ 是型核心的出处是 `A-INTERIOR-FORM-CORE`（§I.1.1）。
- 定理 VS 的 (a)–(c) 由 `A-HALFLINE-ZERO-SIDE` (b)(c) 与 `A-HALFLINE-TOEPLITZ-HANKEL` (iv) 承载；(d) 作 `A-OFFLINE-LEADING-ORDER` 的 (a) 款，它只在那条记录内部使用（主阶的下界与直接夹逼）；(e) 是 `A-EXPLICIT-FORMULA-REP`、`CCM24-PN`（$\Rightarrow$ 方向）的读法，不建记录。

---

# II 线上部分在离线指数张成上的一致界

**陈述的范围**（与 `A-NX-IMPLIES-RH` 的 S1b 相比）：
- 在向量方向更强：对端点族与起点族的整个张成一致成立，不限系数；这个张成就是离线指数的张成 $V_a$，也就包含 S1a 的模型谱底向量。
- 在 $a$ 方向带门槛：端点族 $a\ge a_0^{\rm end}$，双端族 $a\ge a_0$；$a\to0$ 时比值按 $\log(1/a)$ 无界（§II.4），所以「关于 $a$ 一致」只能读作带门槛的形式。
- 常数以 $A$、$S(\delta_j,\pm\gamma_j)$、$\mu_\infty$ 显式表达（$\zeta$ 的 $A$ 在引理 B0 中只给出存在性）。
- 定理 S1B 对满足局部计数 (Z3) 的任意零点多重集陈述（政策 1 (iii) 的一般命题），推论 S1B.1 是 $\zeta$ 的无条件特例。

## II.0 约定

- **零点多重集**　$Z$ 是复数的可数多重集，重数 $m_\gamma\in\mathbb Z_{\ge1}$。本文只用它的实部分 $Z_{\mathbb R}:=Z\cap\mathbb R$（「线上零点」），并假设：
  - **(Z3) 局部计数**：存在 $A$，使对一切 $T\in\mathbb R$，
    $$n(T):=\sum_{\gamma\in Z_{\mathbb R},\ T<\gamma\le T+1}m_\gamma\ \le\ A\log(\lvert T\rvert+3).$$
  - 对 $\zeta$：$Z=\{\gamma_\rho\}$（$\rho=\frac12+i\gamma_\rho$，按重数），$Z_{\mathbb R}$ 是临界线上的零点。引理 B0 证明 (Z3) 成立。
- **线上型**　对实值的 $w\in BV[0,a]$，$\hat w(z)=\int_0^aw(x)e^{izx}dx$，
  $$\mathsf Q^+_{\rm on}(w):=\sum_{\gamma\in Z_{\mathbb R}}m_\gamma\,2(\operatorname{Re}\hat w(\gamma))^2,\qquad \mathsf Q^-_{\rm on}(w):=\sum_{\gamma\in Z_{\mathbb R}}m_\gamma\,2(\operatorname{Im}\hat w(\gamma))^2 .$$
  - 收敛：由 $\lvert\hat w(\gamma)\rvert\le V(w)/\lvert\gamma\rvert$（$V(w)$ 是零延拓的全变差，记号同 `A-HALFLINE-TOEPLITZ-HANKEL`）与 (Z3)。
  - 对 $\zeta$，这正是 `A-HALFLINE-ZERO-SIDE` (b) 的线上部分 $(\mathsf T_{\rm on}\pm\mathsf X_{\rm on})(w)$。
- **指数**　$\kappa_1,\dots,\kappa_J\in\mathbb C$ 互不相同，$\delta_j:=\operatorname{Re}\kappa_j>0$，$\gamma_j:=\operatorname{Im}\kappa_j\ge0$；$\delta_{\min}:=\min_j\delta_j$。
- **系数空间**　$P:=\{c\in\mathbb C^J:\ \gamma_j=0\Rightarrow c_j\in\mathbb R\}$，是实向量空间，范数 $\lvert c\rvert^2=\sum_j\lvert c_j\rvert^2$。对 $c\in P$，$t\ge0$，令 $u_c(t):=\operatorname{Re}\sum_jc_je^{-\kappa_jt}$。
- **两族模型向量**（$x\in[0,a]$）
  - 端点族：$w^{\rm end}_{c,a}(x):=u_c(a-x)$，即 $\{e^{(\delta_j\pm i\gamma_j)(x-a)}\mathbf 1_{[0,a]}\}$ 的实部与虚部的实张成；
  - 起点族：$w^{\rm st}_{c',a}(x):=u_{c'}(x)$；
  - 双端族：$W_a:=\{w^{\rm end}_{c,a}+w^{\rm st}_{c',a}:\ c,c'\in P\}$。
- **与离线指数的对应**　对离线零点 $z=\gamma_0-i\delta$（$\gamma_0\ge0$，$\delta>0$），取 $\kappa=\delta+i\gamma_0$。则：
  - $e^{izx}=e^{\kappa a}e^{-\kappa(a-x)}$，$e^{-i\bar zx}=\overline{e^{izx}}$；
  - $e^{-izx}=e^{-\kappa x}$，$e^{i\bar zx}=\overline{e^{-\kappa x}}$。
  
  所以一个四点轨道 $\{z,-z,\bar z,-\bar z\}$ 的四个指数，其实部与虚部的实张成恰是 $\kappa$ 的端点族与起点族之和。实离线零点 $\pm i\beta$ 给 $e^{\beta x}$（端点族，$\kappa=\beta$）与 $e^{-\beta x}$（起点族）。因此，若 $\{\kappa_j\}$ 取遍离线零点（$\operatorname{Im}z<0$、$\operatorname{Re}z\ge0$ 的代表），$W_a$ 就是定理 VS (d)（§I.3）的 $V_a$（那里 $V_a$ 取 $\Gamma\cup(-\Gamma)$ 的张成）。这一点不需要零点集的对称 (Z2)：$\overline{e^{i\zeta x}}=e^{-i\bar\zeta x}$，所以 $\Gamma\cup(-\Gamma)$ 的张成已经是整条轨道的张成。
- **常数**
  - $G_\infty(c):=\int_0^\infty u_c(t)^2dt$，$\mu_\infty:=\min_{c\in P,\lvert c\rvert=1}G_\infty(c)$；
  - $S(\delta,c):=\sum_{\gamma\in Z_{\mathbb R}}\dfrac{m_\gamma}{\delta^2+(\gamma-c)^2}$（$\delta>0$，$c\in\mathbb R$）；
  - $L_1:=\sum_{n\ge1}\log(n+1)/n^2=-\zeta'(2)+\sum_{n\ge1}\log(1+\frac1n)/n^2=1.800755\ldots$。

---

## II.1 引理

**引理 B0（$\zeta$ 满足 (Z3)）** `THM`。存在 $A$，使对一切 $T\in\mathbb R$，$\zeta$ 的、纵坐标在 $(T,T+1]$ 中的非平凡零点个数（计重数；不论是否在线上）$\le A\log(\lvert T\rvert+3)$。特别地，$Z_{\mathbb R}$ 满足 (Z3)。

*证.*
1. **$T$ 大**：由 `CLASSIC-ZetaInfiniteZeros`（Riemann–von Mangoldt），存在 $T_1\ge2$ 与 $C_R$，使 $T\ge T_1$ 时 $N(T)=f(T)+R(T)$，$\lvert R(T)\rvert\le C_R\log T$，其中 $f(T)=\frac T{2\pi}\log\frac T{2\pi}-\frac T{2\pi}$。于是对 $T\ge T_1$：
   $$n(T)=N(T+1)-N(T)=\int_T^{T+1}f'+R(T+1)-R(T)\le\tfrac1{2\pi}\log^+\tfrac{T+1}{2\pi}+2C_R\log(T+1),$$
   因为 $f'(t)=\frac1{2\pi}\log\frac t{2\pi}$。
   所以 $n(T)\le(\frac1{2\pi}+2C_R)\log(T+3)$。
2. **$0\le T<T_1$**：$n(T)\le N(T_1+1)\le\frac{N(T_1+1)}{\log3}\log(T+3)$。
3. **$-2<T<0$**：$(T,T+1]\subset(-2,1]$。纵坐标在 $(-2,1]$ 中的非平凡零点落在紧集 $\{0\le\sigma\le1,\lvert t\rvert\le2\}$ 中（闭带：`CLASSIC-ZetaInfiniteZeros`），且是非零整函数 $\xi$ 的零点、重数相同（`CLASSIC-XiEntireFunctional` (i)(iii)），所以只有有限个，记其个数（计重数）为 $K$。于是 $n(T)\le K\le\frac K{\log3}\log(\lvert T\rvert+3)$。
4. **$T\le-2$**：由 `CLASSIC-XiEntireFunctional` 的推论，零点多重集在 $\rho\mapsto\bar\rho$ 下保持重数。所以纵坐标在 $(T,T+1]$ 中的个数等于纵坐标在 $[-T-1,-T)$ 中的个数。后者 $\le n(-T-2)+n(-T-1)$，其中 $-T-2\ge0$、$-T-1\ge1$，由第 1、2 步各 $\le A'\log(\lvert T\rvert+3)$，$A':=\max\{\frac1{2\pi}+2C_R,\frac{N(T_1+1)}{\log3}\}$。
5. 取 $A:=2\max\{\frac1{2\pi}+2C_R,\ \frac{N(T_1+1)}{\log3},\ \frac K{\log3}\}$，四段都满足。$\square$

**引理 B1（模型向量的变换界）** 设 $a>0$，$c,c'\in P$，$w=w^{\rm end}_{c,a}+w^{\rm st}_{c',a}$。则对一切实的 $\gamma$，
$$\lvert\hat w(\gamma)\rvert\le\sum_j(\lvert c_j\rvert+\lvert c'_j\rvert)\,b_j(\gamma),\qquad b_j(\gamma):=\frac1{\lvert\delta_j+i(\gamma+\gamma_j)\rvert}+\frac1{\lvert\delta_j+i(\gamma-\gamma_j)\rvert},$$
从而
$$\lvert\hat w(\gamma)\rvert^2\le4(\lvert c\rvert^2+\lvert c'\rvert^2)\sum_j\Bigl[\frac1{\delta_j^2+(\gamma+\gamma_j)^2}+\frac1{\delta_j^2+(\gamma-\gamma_j)^2}\Bigr].$$
界与 $a$ 无关。

*证.*
1. **端点族**：$u_c=\frac12\sum_j(c_je^{-\kappa_jt}+\bar c_je^{-\bar\kappa_jt})$，且 $\hat w^{\rm end}(\gamma)=e^{i\gamma a}\int_0^au_c(t)e^{-i\gamma t}dt$。又
   $$\int_0^ae^{-\kappa t}e^{-i\gamma t}dt=\frac{1-e^{-(\kappa+i\gamma)a}}{\kappa+i\gamma},\qquad\lvert1-e^{-(\kappa+i\gamma)a}\rvert\le1+e^{-\delta a}\le2 .$$
   再用 $\lvert\kappa_j+i\gamma\rvert=\lvert\delta_j+i(\gamma+\gamma_j)\rvert$、$\lvert\bar\kappa_j+i\gamma\rvert=\lvert\delta_j+i(\gamma-\gamma_j)\rvert$。
2. **起点族**：同理，$\int_0^ae^{-\kappa x}e^{i\gamma x}dx=\frac{1-e^{-(\kappa-i\gamma)a}}{\kappa-i\gamma}$，分母的模给出同一对 $\lvert\delta_j+i(\gamma\mp\gamma_j)\rvert$。
3. **平方界**：$\sum_j(\lvert c_j\rvert+\lvert c'_j\rvert)b_j\le\bigl(\sum_j(\lvert c_j\rvert+\lvert c'_j\rvert)^2\bigr)^{1/2}\bigl(\sum_jb_j^2\bigr)^{1/2}$；再用 $(x+y)^2\le2(x^2+y^2)$ 两次。$\square$

**引理 B2（局部和）** 设 $Z_{\mathbb R}$ 满足 (Z3)。则对 $\delta>0$、$c\in\mathbb R$，
$$S(\delta,c)\le2A\Bigl[\Bigl(\frac1{\delta^2}+\frac{\pi^2}6\Bigr)\log(\lvert c\rvert+4)+L_1\Bigr].$$

*证.* 把 $\mathbb R$ 分成 $(c+k,c+k+1]$，$k\in\mathbb Z$。第 $k$ 段的质量 $\le A\log(\lvert c+k\rvert+3)\le A\log(\lvert c\rvert+\lvert k\rvert+3)$。对段内的 $\gamma$：
- $k\ge0$ 时 $\lvert\gamma-c\rvert\ge k$；
- $k=-1$ 时 $\lvert\gamma-c\rvert\ge0$；
- $k\le-2$ 时 $\lvert\gamma-c\rvert\ge\lvert k\rvert-1=:n\ge1$。

于是
$$S\le A\Bigl[\frac{\log(\lvert c\rvert+3)+\log(\lvert c\rvert+4)}{\delta^2}+\sum_{n\ge1}\frac{\log(\lvert c\rvert+n+3)+\log(\lvert c\rvert+n+4)}{n^2}\Bigr],$$
再用 $\log(\lvert c\rvert+n+4)\le\log(\lvert c\rvert+4)+\log(n+1)$。$\square$

**引理 B3（Gram 下界）**
- (i) $G_\infty$ 是 $P$ 上的正定二次型，所以 $\mu_\infty>0$。
- (ii) 对一切 $a>0$ 与 $c,c'\in P$：
  $$\lVert w^{\rm end}_{c,a}\rVert^2\ge\lvert c\rvert^2\Bigl(\mu_\infty-\frac{Je^{-2\delta_{\min}a}}{2\delta_{\min}}\Bigr),$$
  $$\lVert w^{\rm end}_{c,a}+w^{\rm st}_{c',a}\rVert^2\ge(\lvert c\rvert^2+\lvert c'\rvert^2)\Bigl(\mu_\infty-\frac{Je^{-2\delta_{\min}a}}{2\delta_{\min}}-Ja\,e^{-\delta_{\min}a}\Bigr).$$
- (iii) 令
  $$a_0^{\rm end}:=\max\Bigl\{0,\ \frac1{2\delta_{\min}}\log\frac J{\delta_{\min}\mu_\infty}\Bigr\},\qquad a_0:=\inf\Bigl\{a'\ge a_0^{\rm end}:\ \frac{Je^{-2\delta_{\min}a}}{2\delta_{\min}}+Ja\,e^{-\delta_{\min}a}\le\frac{\mu_\infty}2\ \text{对一切}\ a\ge a'\Bigr\}<\infty .$$
  则 $a\ge a_0^{\rm end}$ 时 $\lVert w^{\rm end}_{c,a}\rVert^2\ge\frac12\mu_\infty\lvert c\rvert^2$；$a\ge a_0$ 时 $\lVert w^{\rm end}_{c,a}+w^{\rm st}_{c',a}\rVert^2\ge\frac12\mu_\infty(\lvert c\rvert^2+\lvert c'\rvert^2)$。

*证.*
- **(i)**：$u_c\equiv0$ 于 $[0,\infty)$ 推出 $c=0$。
  - 指数 $\{\kappa_j\}\cup\{\bar\kappa_j:\gamma_j>0\}$ 两两不同：$\bar\kappa_j=\kappa_k$ 迫使 $\gamma_j=-\gamma_k$，两者都 $\ge0$，所以都为 $0$，于是 $j=k$。
  - 不同指数的指数函数线性无关。实的 $\kappa_j$ 对应的系数 $c_j$ 为实，两项合成 $c_je^{-\kappa_jt}$。
  - $P$ 有限维，单位球紧，故最小值 $\mu_\infty>0$。
- **(ii)**：
  - $\lVert w^{\rm end}_{c,a}\rVert^2=\int_0^au_c^2=G_\infty(c)-\int_a^\infty u_c^2$。
  - 尾项：$\lvert u_c(t)\rvert\le(\sum_j\lvert c_j\rvert)e^{-\delta_{\min}t}\le\sqrt J\lvert c\rvert e^{-\delta_{\min}t}$，故 $\int_a^\infty u_c^2\le J\lvert c\rvert^2e^{-2\delta_{\min}a}/(2\delta_{\min})$。起点族同理。
  - 交叉项：对 $x\in[0,a]$，$\delta_j(a-x)+\delta_kx\ge\delta_{\min}a$，所以
    $$\lvert\langle w^{\rm end},w^{\rm st}\rangle\rvert\le\sum_{j,k}\lvert c_j\rvert\lvert c'_k\rvert\int_0^ae^{-\delta_j(a-x)-\delta_kx}dx\le J\lvert c\rvert\lvert c'\rvert\,a\,e^{-\delta_{\min}a}\le\tfrac J2a\,e^{-\delta_{\min}a}(\lvert c\rvert^2+\lvert c'\rvert^2).$$
- **(iii)**：$a\mapsto a\,e^{-\delta_{\min}a}$ 在 $a\ge1/\delta_{\min}$ 上递减并趋于零，所以下确界有限。$\square$

---

## II.2 定理 S1B

**定理 S1B（线上部分一致有界）** `THM`。设 $Z_{\mathbb R}$ 满足 (Z3)，$\kappa_1,\dots,\kappa_J$、$\mu_\infty$、$a_0^{\rm end}\le a_0$ 如 §II.0 与引理 B3。令
$$C_{\rm on}:=\frac8{\mu_\infty}\sum_{j=1}^J\bigl[S(\delta_j,\gamma_j)+S(\delta_j,-\gamma_j)\bigr]\ \le\ \frac{32A}{\mu_\infty}\sum_{j=1}^J\Bigl[\Bigl(\frac1{\delta_j^2}+\frac{\pi^2}6\Bigr)\log(\gamma_j+4)+L_1\Bigr].$$
则：
- **(a) 端点族**　对一切 $a\ge a_0^{\rm end}$ 与 $0\ne c\in P$，$\mathsf Q^\pm_{\rm on}(w^{\rm end}_{c,a})\le C_{\rm on}\lVert w^{\rm end}_{c,a}\rVert^2$；
- **(b) 双端族**　对一切 $a\ge a_0$ 与 $0\ne w\in W_a$，$\mathsf Q^\pm_{\rm on}(w)\le2C_{\rm on}\lVert w\rVert^2$。

两个常数都与 $a$、$c$、$c'$ 无关。

*证.* 由 (Z3) 与引理 B2，$S(\delta_j,\pm\gamma_j)<\infty$。对 $w=w^{\rm end}_{c,a}+w^{\rm st}_{c',a}$：
1. **分子**：$\mathsf Q^\pm_{\rm on}(w)\le2\sum_{Z_{\mathbb R}}m_\gamma\lvert\hat w(\gamma)\rvert^2$，因为 $(\operatorname{Re}\hat w)^2,(\operatorname{Im}\hat w)^2\le\lvert\hat w\rvert^2$。由引理 B1，
   $$\mathsf Q^\pm_{\rm on}(w)\le8(\lvert c\rvert^2+\lvert c'\rvert^2)\sum_j\bigl[S(\delta_j,-\gamma_j)+S(\delta_j,\gamma_j)\bigr].$$
   只用端点族（$c'=0$）时，引理 B1 中的因子 $4$ 可改为 $2$（Cauchy–Schwarz 只作用于 $\lvert c_j\rvert$），右端相应为 $4\lvert c\rvert^2\sum_j[\cdots]$。
2. **分母**：由引理 B3 (iii)，(a) 中 $a\ge a_0^{\rm end}$ 时 $\lVert w\rVert^2\ge\frac12\mu_\infty\lvert c\rvert^2$；(b) 中 $a\ge a_0$ 时 $\lVert w\rVert^2\ge\frac12\mu_\infty(\lvert c\rvert^2+\lvert c'\rvert^2)$。
3. **相除**：(a) 得 $C_{\rm on}$，(b) 得 $2C_{\rm on}$。

$C_{\rm on}$ 的上界由引理 B2 得到，其中 $\lvert\pm\gamma_j\rvert=\gamma_j$。$\square$

**推论 S1B.1（$\zeta$）** `THM`。
- 设 $\kappa_1,\dots,\kappa_J$ 如 §II.0，$\mathsf Q^\pm_{\rm on}$ 是 `A-HALFLINE-ZERO-SIDE` (b) 中 $\zeta$ 的线上部分。则定理 S1B 的 (a)(b) 成立，$A$ 取引理 B0 的常数。
- 这对 $\zeta$ 的离线零点集没有任何假设：$\kappa_j$ 可以任取。
> 读法（不单列）：若 $\zeta$ 的离线零点只有有限个，取 $\{\kappa_j\}$ 为它们的 $\delta+i\gamma_0$（$\operatorname{Im}z<0$、$\operatorname{Re}z\ge0$ 的代表 $z=\gamma_0-i\delta$），则 (b) 说的是：在离线指数的张成 $V_a$ 上，线上 Rayleigh 商关于 $a\ge a_0$ 一致有界。

**推论 S1B.2（伪零点集）**
- 定理 S1B 只用到 (Z3)。所以对任何「实部分满足 (Z3)」的多重集都成立，例如：
  - 语料的控制对象 `A-OFFLINE-OSCILLATION-NUM`：前 $2\times10^4$ 个真零点（有限集，(Z3) 平凡成立）加一个离线四元组；
  - 真零点加有限个离线四元组的伪零点集（§III.9 的数值所用）；
  - `UNVER-ZERO-SIDE-CONTROL` 所说的零点侧伪集类中满足 (Z3) 的成员。
- 这说明 S1B 不带算术。它是零点侧的一般事实，对 `Q-CONTROL` 无判别力；它的作用只是让主阶定理（§III）的上界成立。

**推论 S1B.4（离线部分有限时的直接夹逼）** `THM`。
- 设 $Z$ 满足 §III.0.1 的 (Z1)–(Z4)。证明只用到 (Z3) 与「$Z_{\rm off}$ 有限非空」。
- 取 $\{\kappa_j\}$ 为全部离线零点的 $\delta+i\gamma_0$（代表 $z=\gamma_0-i\delta$，$\operatorname{Im}z<0$、$\operatorname{Re}z\ge0$），$C_{\rm on}$、$a_0$ 如定理 S1B。
- 记 $\mu^\pm_{\rm off}(a)=\min\operatorname{Sp}K^\pm_a$（定理 VS (d)，$\Gamma=Z_{\rm off}$）。
- 则对一切 $a\ge a_0$：若 $\mu^\pm_{\rm off}(a)<0$，
  $$\mu^\pm_{\rm off}(a)\ \le\ \epsilon^Z_\pm(a)\ \le\ \mu^\pm_{\rm off}(a)+2C_{\rm on}.$$
- 特别地，两者都为负时 $\lvert D^Z(a)-(\mu^-_{\rm off}(a)-\mu^+_{\rm off}(a))\rvert\le2C_{\rm on}$：宇称间隙由有限维的离线问题决定，误差有界。

*证.*
1. 下界是定理 VS (b)(d)。
2. 取 $K^\pm_a$ 对本征值 $\mu^\pm_{\rm off}(a)<0$ 的单位本征向量 $w_*$。它属于 $K^\pm_a$ 的值域，故属于 $V_a$（定理 VS (d)）。由 §II.0 的对应，$V_a=W_a$。
3. $w_*$ 是指数函数的有限组合，属于 $BV[0,a]$。由定理 VS (b) 与定理 S1B (b)，
   $$\epsilon^Z_\pm(a)\le\mathsf Q^\pm_{\rm off}(w_*)+\mathsf Q^\pm_{\rm on}(w_*)\le\mu^\pm_{\rm off}(a)+2C_{\rm on}.\qquad\square$$

> 条件 $\mu^\pm_{\rm off}(a)<0$ 对一切 $a>0$ 成立：$-$ 扇区只要 $Z_{\rm off}\ne\varnothing$，$+$ 扇区只要 $Z_{\rm off}$ 含四点轨道。
> - 理由：由 §III.0.1 的 (0.1)，$+$ 扇区的离线型是 $\sum_{O_4}2m_z[(\operatorname{Re}F_z)^2-(\operatorname{Im}F_z)^2]+\sum_{O_2}m_\beta G_\beta^2$，其中 $F_z=\hat w(z)+\hat w(-z)=2\int w\cos(zx)$，$G_\beta=A_\beta+B_\beta=2\int w\cosh(\beta x)$。这些泛函对应指数互异的指数多项式，线性无关，所以可取 $w$ 使 $\operatorname{Im}F_{z_1}\ne0$，而其余的 $\operatorname{Re}F_z$ 与 $G_\beta$ 全为零，于是离线型为负。$-$ 扇区的离线型是 $\sum_{O_4}8m_z[(\operatorname{Re}T_z)^2-(\operatorname{Im}T_z)^2]-\sum_{O_2}4m_\beta H_\beta^2$，$T_z=\int w\sin(zx)$，$H_\beta=\int w\sinh(\beta x)$，同理。
> - 唯一的例外是 $Z_{\rm off}$ 只含实对时的 $+$ 扇区：那里离线型半正定，$\mu^+_{\rm off}\equiv0$。
> - 本推论把 `UNVER-OFFLINE-FIRST-ORDER` 的线上部分写成最直接的形式（§II.3）。对 $\zeta$ 的读法（不单列）：离线零点非空且有限时适用。

**注 S1B.3（常数的实际大小）**
- 证明给出 $C_{\rm on}\le\frac{32A}{\mu_\infty}\sum_j[(\delta_j^{-2}+\frac{\pi^2}6)\log(\gamma_j+4)+L_1]$。
  - 只有 $J=1$、$\gamma_0\gg\delta$ 时 $\mu_\infty\approx\frac1{4\delta}$，它才化为 $O(A\log\gamma_0/\delta)$。
  - $\gamma_0\ll\delta$ 时 $\mu_\infty\approx\gamma_0^2/(8\delta^3)$；$J\ge2$ 且 $\kappa_j$ 相近时 $\mu_\infty$ 也趋于 $0$。这两种情形下 $C_{\rm on}$ 很大，而实际的 sup 并不大，界在那里很松。
- 下面两点只是读数，不承重。
- **平均密度读法**：若 $\delta$ 远大于零点间距 $2\pi/\log(\gamma_0/(2\pi))$，按平均密度 $\frac1{2\pi}\log\frac\gamma{2\pi}$ 有 $S(\delta,\gamma_0)\approx\frac{\log(\gamma_0/(2\pi))}{2\delta}$，配 $\mu_\infty\approx\frac1{4\delta}$，典型大小约为 $32\log\frac{\gamma_0}{2\pi}$。表中 $\delta\le0.4$ 都不满足这一条件（例如 $\gamma_0=100$ 时间距约 $2.3$），所以那里的 $C_{\rm on}$（$2$–$39$）与这个读数不可比；实际比值由 $\pm\gamma_j$ 附近 $\delta_j$ 邻域内的线上零点决定，落在那里的零点贡献 $1/\delta$ 量级的项。
- 数值（§II.6）与此一致：
  - $\gamma_0=14.1347$ 恰是第一个零点的高度，$\delta=0.02$ 时比值约为 $113$，量级是 $1/\delta$；
  - $\gamma_0=100$、$1000$ 不靠近零点，比值只有 $0.1$–$9$。
- `A-NX-IMPLIES-RH` 的 S1b 预期 $O(\log\gamma_0+\delta^{-1})$，与此相符。本文证明的界较粗，但在门槛之上（端点族 $a\ge a_0^{\rm end}$，双端族 $a\ge a_0$）关于 $a$ 一致，这是后续唯一需要的性质。

---

## II.3 与 S1b、`UNVER-OFFLINE-FIRST-ORDER` 的关系

- **S1b**（audit_twenty_eight 的 `A-NX-IMPLIES-RH` 的 `hyp`）：「线上部分在模型谱底向量上的 Rayleigh 商关于 $a$ 一致有界，预期 $O(\log\gamma_0+\delta^{-1})$；这就是 `UNVER-OFFLINE-FIRST-ORDER` 的线上部分」。
  - S1a 的模型谱底向量是秩二型 $16(\lvert f_1\rangle\langle f_1\rvert-\lvert f_2\rangle\langle f_2\rvert)$ 的本征向量。它们属于 $\operatorname{span}\{\cos\gamma_0x\cosh\delta x,\sin\gamma_0x\sinh\delta x\}$（偶扇区；奇扇区同理），即属于 $V_a=W_a$（$J=1$，$\kappa=\delta+i\gamma_0$）。
  - 推论 S1B.1 (b) 给出：比值 $\le2C_{\rm on}$，对一切 $a\ge a_0$。所以 **S1b 以 $a\ge a_0$ 的形式成立**：在向量方向比原陈述强（整个 $V_a$、允许多个离线零点），在 $a$ 方向带门槛。$a\to0$ 时比值按 $\log(1/a)$ 无界（§II.4），所以按字面读「关于 $a$ 一致」（$a>0$）是假的。S1d 与 §III 只用大 $a$，够用。本文件把 `A-NX-IMPLIES-RH` 中 S1b 的文字改成了 $a\ge a_0$ 的形式（§III.6）。
- **`UNVER-OFFLINE-FIRST-ORDER` `OPEN`**（属 §B.3；下面引的是 audit_twenty_eight 的原文）：「离线四元组的一阶公式无误差项：$\epsilon_{1,2}\approx-4S(a)\pm4s_2(a)$ 只在数值上核（峰值处比值 $0.94$–$1.15$）｜如何验证：高斯波包上界＋秩二型极值的显式余项；不登记为关于 $\zeta$ 的定理」。
  - 这里的对象是控制对象（真零点加一个四元组）的扇区谱底 $\epsilon^Z_\pm(a)$。一阶式的误差有两部分：
    - (i) 线上部分对试验向量的贡献，即 S1b；
    - (ii) 离线部分：秩二型极值的显式余项、交叉项 $\mathsf T_{\rm off}$ 与截断。
  - **本部分单独只结清 (i)**。结清 (i) 的是定理 S1B 用于有限的 $Z_{\mathbb R}$（推论 S1B.2：控制对象的线上部分是前 $2\times10^4$ 个零点），不是推论 S1B.1（关于 $\zeta$）。最直接的形式是推论 S1B.4：$\mu^\pm_{\rm off}(a)\le\epsilon^Z_\pm(a)\le\mu^\pm_{\rm off}(a)+2C_{\rm on}$（$a\ge a_0$，$\mu^\pm_{\rm off}(a)<0$；后一条件见推论 S1B.4 后的注）。
  - 入库布局：`A-OFFLINE-ONLINE-BOUND` 收引理 B0–B3、定理 S1B、推论 S1B.1；推论 S1B.4 只以推论 ASY.5 (i)（§III.4）的身份进 `A-OFFLINE-LEADING-ORDER`，两条记录的 `hyp` 不成环。(i) 的部分结清由定理 S1B (b) 承载（S1a 的向量属于 $W_a$），不需要定理 VS (d)。
  - (ii) 由 §III 的定理 ASY 与推论 ASY.3 给出（$a\ge a_*$）：
    - $\epsilon^Z_{1,2}=-4S\pm4s_2+E+O(e^{\delta a})$，$0\le E\le\frac{\delta e^{2\delta a}}{2(\delta^2+2\gamma_0^2)}$；
    - $D^Z=-8s_2+O(e^{\delta a})$；
    - 命题 ASY′ 把余项改进为 $O(a)$（推论 ASY.3 (iv)）。
  - 小注：缺口原文的「峰值处比值 $0.94$–$1.15$」按 `A-OFFLINE-OSCILLATION-NUM` 指的是间隙对 $-8s_2$ 之比，不是各扇区的比值。
  - 两部分合起来，一阶式以带余项的渐近形式成立。缺口原文中「峰值处比值 $0.94$–$1.15$」是有限区间 $a\le6$ 上的定量读数，不是渐近定理所能给出的，所以按政策 3 部分结清（§III.6）。

---

## II.4 证明中各常数的来源（一致性）

| 量 | 来源 | 依赖 |
|---|---|---|
| $\lvert\hat w(\gamma)\rvert$ 的界 | 引理 B1：闭式积分，$\lvert1-e^{-(\kappa\pm i\gamma)a}\rvert\le2$ | 只依赖 $\kappa_j$；与 $a$ 无关 |
| $S(\delta_j,\pm\gamma_j)$ | 引理 B2 与 (Z3) | $A$、$\delta_j$、$\gamma_j$ |
| $\mu_\infty$ | 引理 B3 (i)：$[0,\infty)$ 上的 Gram | 只依赖 $\kappa_j$ |
| $a_0^{\rm end}$ | 引理 B3 (iii)：端点族的截断尾项 | $J$、$\delta_{\min}$、$\mu_\infty$ |
| $a_0$ | 引理 B3 (iii)：截断尾项与两族的交叉项 | $J$、$\delta_{\min}$、$\mu_\infty$ |

端点族在 $a<a_0^{\rm end}$、双端族在 $a<a_0$ 时定理不断言什么，而且比值在 $a\to0$ 时确实无界。
- 复核者算得（$\kappa=0.4+14.134725i$）：端点族上 $\sup\mathsf Q^+_{\rm on}/\lVert w\rVert^2$ 在 $a=0.1,0.03,0.01,0.003,0.001$ 依次为 $1.97,3.18,4.28,5.48,6.58$，约按 $\log(1/a)$ 增长。S1a 偶扇区模型谱底向量上的比值从 $2.04$ 升到 $6.67$。
- 素数侧的解释：$w\approx1$ 时阿基米德项含 $\approx a\log(1/a)$，而 $\lVert w\rVert^2\approx a$。
- 所以门槛是必要的。S1d 与 §III 只用大 $a$。

---

## II.5 后续使用

- §III 的上界：试验函数是 $\mathcal H_\theta$ 的顶、底本征向量截断到 $[0,a]$。它们属于端点族（$\kappa_q=\Theta+i\gamma_q$，$q\in S$），定理 S1B (a) 给出 $\mathsf Q^\pm_{\rm on}\le C_{\rm on}\lVert w\rVert^2$，对 $\theta$ 一致。
- 定理 A：经 §III 间接使用。

---

## II.6 数值（`NUM`，不承重）

脚本 `route-a/legacy/attempts/limit/offline-leading-order--online.py`，输出 `route-a/legacy/attempts/limit/offline-leading-order--online.out.txt`。在语料根目录复跑：
```
python3 -B route-a/legacy/attempts/limit/offline-leading-order--online.py route-a/legacy/attempts/zeros/explicit-formula--zeros.out.txt > route-a/legacy/attempts/limit/offline-leading-order--online.out.txt
```
零点表：语料的 $10^5$ 个零点（最高 $74920.827$，纵坐标 12 位小数），表外尾项按 Riemann–von Mangoldt 密度乘安全因子 $2$ 估计。float64。

1. **闭式对求积**：$\hat w$ 的闭式与 `scipy.integrate.quad` 相差 $\le1.1\times10^{-14}$（三种指数组合）。
2. **第二实现（素数侧）**：素数侧 $\mathsf T\pm\mathsf X$ 按 Weil 泛函的定义计算（极点项、素数项、$\Theta$ 的 Simpson 积分加解析尾项，与 `A-HALFLINE-TOEPLITZ-HANKEL` 的数值核对同一算法），零点侧 $\mathsf Q^\pm_{\rm on}$ 按本文闭式与零点表计算。表内零点都在线上，所以两者应相等。
   - 取 $\lambda^2=3,10,30$，三种指数组合，随机系数。
   - 最大差 $1.1\times10^{-6}$，出现在 $\lambda^2=3$，与 `A-HALFLINE-ZERO-SIDE` 记录的 Landau 共振同源：$2a=\log3$，模型向量在 $x=a$ 处有跳跃。其余 $\le9.6\times10^{-8}$。
3. **S1B 比值**：$s_\pm(a):=\sup$ 在端点族整个张成上取的 $\mathsf Q^\pm_{\rm on}/\lVert w\rVert^2$，由广义本征值精确算出（只用表内零点）。表外尾项没有加进 $s_\pm$：脚本另行打印一个迹估计（按 Riemann–von Mangoldt 密度乘因子 $2$，非严格），$\le9.5\times10^{-3}$；复核者加上密度尾项后，比值变化 $\le1.3\times10^{-4}$。

   | 配置 | $a=1$ | $4$ | $16$ | $64$ | 证明的 $C_{\rm on}$ |
   |---|---|---|---|---|---|
   | $\kappa=0.4+14.1347i$ | $2.01$／$2.14$ | $6.71$／$6.66$ | $10.04$／$9.99$ | $10.09$／$10.03$ | $166$ |
   | $\kappa=0.1+14.1347i$ | $2.02$／$2.13$ | $7.93$／$7.90$ | $26.6$／$26.6$ | $39.9$／$39.9$ | $645$ |
   | $\kappa=0.02+14.1347i$ | $2.02$／$2.12$ | $8.02$／$8.00$ | $31.7$／$31.7$ | $113.0$／$113.0$ | $3205$ |
   | $J=2$：$0.3+21.022i$，$0.15+30.425i$ | $2.33$／$2.36$ | $7.83$／$7.91$ | $22.3$／$22.3$ | $26.7$／$26.7$ | $1095$ |
   | $\kappa=0.3$（实） | $0.070$／$0.112$ | $0.020$／$0.037$ | $0.022$／$0.033$ | $0.022$／$0.034$ | $0.444$ |

   （每格为 $s_+$／$s_-$。）
   - $\delta=0.02$ 一行在 $a=64$ 仍在增长：端点族的门槛 $a_0^{\rm end}=34.7$（同一配置的双端门槛 $a_0=163.6$），截断尾项 $e^{-2\delta a}$ 衰减慢。证明对端点族只断言 $a\ge a_0^{\rm end}$ 时的界。
   - 引理 B2 的 $A$-形式界在表上取经验常数 $A_{\rm emp}=0.4223$，给出 $549$、$1613$、$7850$、$3432$、$158$。
   - 复核者用独立代码（Gram 两种算法、`scipy.linalg.eigh`）逐位复现了 $a=1,8,32,64$ 的端点族与双端族的 sup，以及 $\mu_\infty$、$C_{\rm on}$；素数侧对零点侧在 $\lambda^2=10,30$ 上的最大差为 $1.6\times10^{-9}$、$3.6\times10^{-9}$（$x$ 空间的 Gauss 积分表示，与本文脚本无共用部分）。
4. **双端族**（$V_a$）：$\sup$ 在 $a=64$ 为 $20.0$、$78.1$、$53.3$、$0.065$（前四个配置中的三个与实指数一例），约为端点族的两倍，都低于 $2C_{\rm on}$。
5. **大小**（$J=1$，$a=64$）：
   - $\gamma_0\in\{100,1000\}$：比值在 $0.11$–$9.2$ 之间；
   - $\gamma_0=10^4$：$13.5$–$29.3$；
   - $\gamma_0=14.13$（与第一个零点重合）：$10$–$113$，量级随 $1/\delta$ 增长。
   - 这与注 S1B.3 的读数一致：比值的大小由 $\pm\gamma_0$ 附近 $\delta$ 邻域内的线上零点决定，平均部分约为 $\log\gamma_0$ 量级。

---

## II.7 依赖链上的非 `THM` 输入

**结论：没有。**

| 结论 | 输入 |
|---|---|
| 引理 B0 | `CLASSIC-ZetaInfiniteZeros`（Riemann–von Mangoldt；零点在闭带中）；`CLASSIC-XiEntireFunctional`（推论：含重数的共轭对称；(i)：$\xi$ 是非零整函数；(iii)：$\xi$ 与 $\zeta$ 的零点含重数相同） |
| 引理 B1–B3、定理 S1B | 无语料输入（初等：闭式积分、Cauchy–Schwarz、不同指数的指数函数线性无关、有限维单位球紧） |
| 推论 S1B.1 | `A-HALFLINE-ZERO-SIDE` `THM` (b)（线上部分的形式）；引理 B0 |
| 推论 S1B.4 | 定理 VS (b)(d)；§III.0.1 的设定；定理 S1B (b)。对 $\zeta$ 的读法另用 `A-HALFLINE-ZERO-SIDE` (b)、`A-HALFLINE-TOEPLITZ-HANKEL` (iv)、`CLASSIC-ZetaInfiniteZeros`、`CLASSIC-XiEntireFunctional` 与引理 B0 |

**背景**（`WRITE-RULES.md` §11 的界线内）：指数函数线性无关、紧集上连续函数取到最小值、整函数零点孤立。

---

# III 离线零点有限时宇称间隙的主阶

**陈述的范围**：引理 C1–C4、定理 ASY、命题 ASY′、推论 ASY.3、ASY.5 对满足 (Z1)–(Z4) 的任意零点多重集陈述（条件界定对象类，政策 1 (iii) 的一般命题）。$\zeta$ 在「离线零点非空且有限」情形下的读法是推论 ASY.1，不单列。

**结论一览**
- 定理 ASY：$\epsilon^Z_+=e^{2\Theta a}\lambda_{\min}(\mathcal H_{\theta(a)})+O(e^{\Theta a}+e^{2\Theta'a}+1)$，$\epsilon^Z_-=-e^{2\Theta a}\lambda_{\max}(\mathcal H_{\theta(a)})+O(\cdots)$，上下界都有，关于 $\theta$ 一致；于是 $D^Z(a)=-e^{2\Theta a}h(\theta(a))+O(e^{\Theta a}+e^{2\Theta'a}+1)$。
- 命题 ASY′：余项可以改进为 $O(a+e^{2\Theta'a})$。数值上 $\epsilon^Z_\pm$ 与 $[0,\infty)$ 模型主项之差确实按 $a$ 线性增长：$K=1$ 时这个线性项恰是 $-4S$ 闭式里的 $2a$。
- 推论 ASY.5（直接夹逼）：$a\ge a_0$ 且 $\mu^\pm_{\rm off}(a)<0$ 时 $\epsilon^Z_\pm=\mu^\pm_{\rm off}(a)+[0,2C_{\rm on}]$，$\mu^\pm_{\rm off}(a)$ 是 $[0,a]$ 上的有限秩极值；宇称间隙与一阶式的数值余项是 $O(1)$，定理只证到 $O(a)$。
- 推论 ASY.3：$K=1$ 的闭式，以及一阶式 $\epsilon_{1,2}\approx-4S\pm4s_2$ 的余项（§III.6）。

## III.0 设定

### III.0.1 抽象零点集

$Z$ 是复数的可数多重集（重数 $m_\gamma\ge1$），满足：
- **(Z1)** $\lvert\operatorname{Im}\gamma\rvert\le\frac12$；
- **(Z2)** 重数在 $\gamma\mapsto-\gamma$ 与 $\gamma\mapsto\bar\gamma$ 下不变；
- **(Z3)** 实部分 $Z_{\mathbb R}=Z\cap\mathbb R$ 满足 §II.0 的局部计数 (Z3)，常数为 $A$；
- **(Z4)** $Z_{\rm off}:=Z\setminus\mathbb R$ 非空且有限。

**零点侧型与扇区谱底**：对实值的 $w\in BV[0,a]$，$\hat w(z)=\int_0^aw(x)e^{izx}dx$，
$$\mathsf Q^\pm_Z(w):=\sum_{\gamma\in Z}m_\gamma\operatorname{Re}\bigl[\hat w(-\gamma)\hat w(\gamma)\pm\hat w(\gamma)^2\bigr],\qquad \epsilon^Z_\pm(a):=\inf_{0\ne w\in BV[0,a]}\frac{\mathsf Q^\pm_Z(w)}{\lVert w\rVert^2},\qquad D^Z:=\epsilon^Z_--\epsilon^Z_+ .$$
- **收敛**：$\lvert\hat w(-\gamma)\hat w(\gamma)\rvert$ 与 $\lvert\hat w(\gamma)^2\rvert$ 都 $\le e^{a}V(w)^2/\lvert\gamma\rvert^2$（$\lvert\gamma\rvert\ge1$，由 (Z1) 与 $BV$ 界 $\lvert\hat w(z)\rvert\le e^{a\lvert\operatorname{Im}z\rvert}V(w)/\lvert z\rvert$）；$\sum m_\gamma/\lvert\gamma\rvert^2<\infty$ 由 (Z3) 与 (Z4)。
- **分解**：$\mathsf Q^\pm_Z=\mathsf Q^\pm_{\rm on}+\mathsf Q^\pm_{\rm off}$，$\mathsf Q^\pm_{\rm on}\ge0$。这只用 `A-HALFLINE-ZERO-SIDE` (b) 证明中的代数（$\hat w(-\gamma)=\overline{\hat w(\gamma)}$ 对实 $\gamma$）。
- **轨道形式**：由 (Z2)，与 `A-HALFLINE-ZERO-SIDE` (d) 的证明逐字相同，
  $$\mathsf Q^\pm_{\rm off}(w)=\sum_{z\in O_4}\pm2m_z\operatorname{Re}\bigl[(\hat w(z)\pm\hat w(-z))^2\bigr]+\sum_{\beta\in O_2}\pm m_\beta(A_\beta\pm B_\beta)^2 .\tag{0.1}$$
  - $O_4$：四点轨道的代表 $z=\gamma_0-i\delta$（$\gamma_0>0$，$\delta>0$）；
  - $O_2$：实离线对 $\{-i\beta,i\beta\}$（$\beta>0$），$A_\beta=\hat w(-i\beta)=\int w\,e^{\beta x}$，$B_\beta=\hat w(i\beta)=\int w\,e^{-\beta x}$。
  - 记 $\delta_z=\delta$，$\delta_\beta=\beta$；由 (Z1)，它们 $\le\frac12$。
- **夹逼**：定理 VS (b)–(d)（§I.3）对 $Z$ 成立，证明不变：
  $$\epsilon^Z_\pm(a)\ge\mu^\pm_{\rm off}(a)=\min\operatorname{Sp}K^\pm_a ;$$
  对每个 $w$，$\epsilon^Z_\pm(a)\le\mathsf Q^\pm_Z(w)/\lVert w\rVert^2$；且 $\epsilon^Z_\pm$ 关于 $a$ 不增（区域嵌套，$\mathsf Q_Z(w)$ 与 $a$ 无关）。

**对 $\zeta$**：取 $Z=\{\gamma_\rho\}$。
- (Z1) 由 `CLASSIC-ZetaInfiniteZeros`（闭带）；(Z2) 由 `CLASSIC-XiEntireFunctional` 的推论；(Z3) 由引理 B0（§II.1）；
- (Z4) 是「$\zeta$ 的离线零点非空且有限」这一情形假设；
- 此时 $\mathsf Q^\pm_Z=\mathsf T\pm\mathsf X$（`A-HALFLINE-ZERO-SIDE` (b)），$\epsilon^Z_\pm=\epsilon_\pm$（`A-HALFLINE-TOEPLITZ-HANKEL` (iv)）。

### III.0.2 层次与主项型

- **层次**
  - $\Theta:=\max\{\lvert\operatorname{Im}\gamma\rvert:\gamma\in Z_{\rm off}\}\in(0,\frac12]$；
  - $\Theta':=\max\{\lvert\operatorname{Im}\gamma\rvert:\gamma\in Z_{\rm off},\lvert\operatorname{Im}\gamma\rvert<\Theta\}$，没有次层时 $\Theta':=0$。
  - 顶层轨道 $S=S_4\cup S_2$：$S_4=\{z\in O_4:\delta_z=\Theta\}$，$S_2=\{\beta\in O_2:\beta=\Theta\}$（至多一个元素）。其余轨道称为次层，$\delta\le\Theta'$。
- **主项型**
  - 对 $q\in S$：$z_q=\gamma_q-i\Theta$（$q\in S_2$ 时 $\gamma_q=0$），$\kappa_q:=\Theta+i\gamma_q$，$J_S:=\lvert S\rvert$。
  - 对实的 $u\in L^2(0,\infty)$：$F_q(u):=\int_0^\infty u(t)e^{-\kappa_qt}dt$。
  - $$\mathcal H_\theta(u):=\sum_{q\in S_4}2m_q\operatorname{Re}\bigl[e^{i\theta_q}F_q(u)^2\bigr]+\sum_{q\in S_2}m_qF_q(u)^2,\qquad\theta\in\mathbb T^{S_4},\quad\theta(a):=(2\gamma_qa)_{q\in S_4}.$$
  - $\lambda_{\min}(\mathcal H_\theta):=\min\operatorname{Sp}\mathcal H_\theta$，$\lambda_{\max}(\mathcal H_\theta):=\max\operatorname{Sp}\mathcal H_\theta$，$h(\theta):=\lambda_{\max}+\lambda_{\min}$。
  - 实顶层零点以权 $m/2$、相位 $0$ 并入，即 $m_qF_q^2=\frac{m_q}2\cdot2\operatorname{Re}[e^{i0}F_q^2]$。
- **主项空间**
  - $V:=\operatorname{span}_{\mathbb R}\{\operatorname{Re}e^{-\kappa_qt},\operatorname{Im}e^{-\kappa_qt}:q\in S\}\subset L^2(0,\infty)$，$q\in S_2$ 时只取实部；$\dim V=2\lvert S_4\rvert+\lvert S_2\rvert$。
  - $\mu_V$：引理 B3（§II.1）的 $\mu_\infty$，取 $\{\kappa_j\}=\{\kappa_q\}_{q\in S}$。
- **端点坐标**：对 $w$ 定义在 $[0,a]$ 上，$u(t):=w(a-t)$，$\tilde u$ 为其在 $[0,\infty)$ 上的零延拓；$\lVert\tilde u\rVert=\lVert w\rVert$。

---

## III.1 引理

**引理 C1（主项型的结构）** `THM`。
- (i) $\lvert F_q(u)\rvert\le\lVert u\rVert/\sqrt{2\Theta}$。$\mathcal H_\theta$ 是 $L^2(0,\infty)$ 上的有界实二次型，$\lVert\mathcal H_\theta\rVert\le h_\infty:=\sum_{S_4}m_q/\Theta+\sum_{S_2}m_q/(2\Theta)$。$\mathcal H_\theta(u)$ 只依赖 $u$ 在 $V$ 上的正交投影，所以其算子值域含于 $V$、核含 $V^\perp$。
- (ii) $\operatorname{Sp}\mathcal H_\theta=\{0\}\cup\operatorname{Sp}(\mathcal H_\theta|_V)$，故 $\lambda_{\min}\le0\le\lambda_{\max}$。非零本征值的本征向量属于 $V$。
- (iii) 若 $S_4\ne\varnothing$：存在与 $\theta$ 无关的 $c_H>0$，使对一切 $\theta$，$\lambda_{\min}(\mathcal H_\theta)\le-c_H$ 且 $\lambda_{\max}(\mathcal H_\theta)\ge c_H$。
- (iv) 若 $S_4=\varnothing$（顶层只有实零点 $\beta=\Theta$）：$\lambda_{\min}=0$，$\lambda_{\max}=m_\beta/(2\Theta)$。
- (v) $V$ 的单位向量写成 $v=\operatorname{Re}\sum_qc_qe^{-\kappa_qt}$ 时，$\lvert c\rvert^2\le1/\mu_V$，且 $\lvert v(t)\rvert\le\sqrt{J_S/\mu_V}\,e^{-\Theta t}$。
- (vi) $\lambda_{\min}(\mathcal H_\theta)$、$\lambda_{\max}(\mathcal H_\theta)$、$h(\theta)$ 是 $\theta$ 的连续函数。

*证.*
- **(i)**：Cauchy–Schwarz，$\lVert e^{-\kappa_qt}\rVert^2=1/(2\Theta)$。$F_q(u)=\langle u,\operatorname{Re}e^{-\kappa_qt}\rangle+i\langle u,\operatorname{Im}e^{-\kappa_qt}\rangle$。
- **(ii)**：$V$ 有限维而 $L^2(0,\infty)$ 无穷维，$V^\perp\ne0$ 含于核。
- **(iii)**：
  1. 映射 $\Phi:V\to\mathbb C^{S_4}\times\mathbb R^{S_2}$，$u\mapsto(F_q(u))_q$ 是实线性双射。单射：$\Phi(u)=0$ 意味着 $u\perp V$，而 $u\in V$。维数相等，故为双射。
  2. 在 $\Phi$ 下，$\mathcal H_\theta|_V$ 对应 $\mathbb C^{S_4}\times\mathbb R^{S_2}$ 上的二次型 $\sum_{S_4}2m_q\operatorname{Re}(e^{i\theta_q}\zeta_q^2)+\sum_{S_2}m_q\zeta_q^2$。每个 $2m\operatorname{Re}(e^{i\theta}\zeta^2)$ 在坐标 $\zeta=e^{-i\theta/2}(x+iy)$ 下是 $2m(x^2-y^2)$，非退化、符号差 $(1,1)$。
  3. 由惯性定律，$\mathcal H_\theta|_V$（相对 $L^2$ 内积）对每个 $\theta$ 都有负本征值与正本征值。
  4. 本征值连续依赖于矩阵元，矩阵元是 $\theta$ 的三角多项式；$\mathbb T^{S_4}$ 紧，故 $\max_\theta\lambda_{\min}<0<\min_\theta\lambda_{\max}$。
- **(iv)**：$\mathcal H=m_\beta F_\beta^2$，$F_\beta(u)=\langle u,e^{-\Theta t}\rangle$，是秩一半正定型，非零本征值为 $m_\beta\lVert e^{-\Theta t}\rVert^2$。
- **(v)**：$\mu_V$ 的定义；$\lvert v(t)\rvert\le\sum\lvert c_q\rvert e^{-\Theta t}\le\sqrt{J_S}\lvert c\rvert e^{-\Theta t}$。
- **(vi)**：有限维对称矩阵束的极端广义本征值连续依赖于矩阵元，再与 $0$ 取 $\min$/$\max$。$\square$

**引理 C2（离线型的顶层分解，粗余项）** `THM`。对 $a>0$ 与实的 $w\in L^2(0,a)$（$\mathsf Q^\pm_{\rm off}$ 在 $L^2(0,a)$ 上按定理 VS (d) 的有限和理解），
$$\mathsf Q^\pm_{\rm off}(w)=\pm e^{2\Theta a}\mathcal H_{\theta(a)}(\tilde u)+R^\pm_a(w),\qquad\lvert R^\pm_a(w)\rvert\le\bigl(C_1e^{\Theta a}+C_2e^{2\Theta'a}+C_3\bigr)\lVert w\rVert^2,$$
其中
$$C_1=\sum_{S_4}\frac{2m_q}\Theta+\sum_{S_2}\frac{m_q}\Theta,\qquad C_2=\sum_{O_4\setminus S_4}\frac{2m_z}{\delta_z}+\sum_{O_2\setminus S_2}\frac{m_\beta}\beta,\qquad C_3=\sum_{S_4}\frac{m_q}\Theta+\sum_{S_2}\frac{m_q}{2\Theta}+C_2 .$$

*证.*
1. **基本界**：$\lvert\hat w(\zeta)\rvert^2\le\lVert w\rVert^2\int_0^ae^{-2x\operatorname{Im}\zeta}dx$。对 $\operatorname{Im}\zeta=-\delta<0$，这 $\le\lVert w\rVert^2e^{2\delta a}/(2\delta)$；对 $\operatorname{Im}\zeta=\delta>0$，这 $\le\lVert w\rVert^2/(2\delta)$。
2. **主项恒等式**：对 $q\in S$，$\hat w(z_q)=\int_0^aw(x)e^{iz_qx}dx=e^{iz_qa}\int_0^au(t)e^{-iz_qt}dt$。而 $e^{iz_qa}=e^{i\gamma_qa}e^{\Theta a}$，$e^{-iz_qt}=e^{-\kappa_qt}$，故
   $$\hat w(z_q)=e^{i\gamma_qa}e^{\Theta a}F_q(\tilde u).\tag{1.1}$$
3. **顶层四点轨道**：
   $$\pm2m\operatorname{Re}[(\hat w(z)\pm\hat w(-z))^2]=\pm2m\operatorname{Re}[\hat w(z)^2]+4m\operatorname{Re}[\hat w(z)\hat w(-z)]\pm2m\operatorname{Re}[\hat w(-z)^2]$$
   （交叉项在两个扇区里都是 $+4m\operatorname{Re}[\hat w(z)\hat w(-z)]=\mathsf T_z$）。
   - 由 (1.1)，第一项等于 $\pm e^{2\Theta a}\cdot2m\operatorname{Re}[e^{2i\gamma_qa}F_q(\tilde u)^2]$，恰为 $\pm e^{2\Theta a}\mathcal H_{\theta(a)}$ 的第 $q$ 项。
   - 由第 1 步，第二项 $\le\frac{2m}\Theta e^{\Theta a}\lVert w\rVert^2$，第三项 $\le\frac m\Theta\lVert w\rVert^2$。
4. **顶层实对**（$\beta=\Theta$）：$\pm m(A\pm B)^2=\pm mA^2+2mAB\pm mB^2$。
   - $A=\hat w(z_q)=e^{\Theta a}F_q(\tilde u)$（$\gamma_q=0$），所以 $\pm mA^2=\pm e^{2\Theta a}m_qF_q(\tilde u)^2$。
   - $\lvert2mAB\rvert\le\frac m\Theta e^{\Theta a}\lVert w\rVert^2$，$mB^2\le\frac m{2\Theta}\lVert w\rVert^2$。
5. **次层**：
   - 四点轨道：$\lvert\pm2m\operatorname{Re}[(\cdot)^2]\rvert\le4m(\lvert\hat w(z)\rvert^2+\lvert\hat w(-z)\rvert^2)\le\frac{2m}\delta(e^{2\delta a}+1)\lVert w\rVert^2$；
   - 实对：$\le2m(A^2+B^2)\le\frac m\beta(e^{2\beta a}+1)\lVert w\rVert^2$；
   - 再用 $\delta,\beta\le\Theta'$。
6. 按 (0.1) 求和。$\square$

**引理 C3（截断）** `THM`。设 $v\in V$，$\lVert v\rVert=1$，$a>0$，$v_a:=v\mathbf 1_{[0,a]}$。令
$$\tau:=\frac{J_S}{2\Theta\mu_V},\qquad\eta:=\Bigl(\sum_{q\in S}2m_q\Bigr)\sqrt{\frac{J_S}{\mu_V}}\,\frac1{\Theta\sqrt{2\Theta}} .$$
则：
- (i) $1-\tau e^{-2\Theta a}\le\lVert v_a\rVert^2\le1$；
- (ii) $\lvert F_q(v_a)-F_q(v)\rvert\le\sqrt{J_S/\mu_V}\,e^{-2\Theta a}/(2\Theta)$；
- (iii) $\lvert\mathcal H_\theta(v_a)-\mathcal H_\theta(v)\rvert\le\eta e^{-2\Theta a}$，对一切 $\theta$。

*证.*
- **(i)、(ii)**：由引理 C1 (v)，$\int_a^\infty v^2\le\frac{J_S}{\mu_V}\frac{e^{-2\Theta a}}{2\Theta}$，且 $\lvert\int_a^\infty ve^{-\kappa_qt}\rvert\le\sqrt{J_S/\mu_V}\int_a^\infty e^{-2\Theta t}dt$。
- **(iii)**：$\lvert F^2-F'^2\rvert=\lvert F-F'\rvert\lvert F+F'\rvert\le\lvert F-F'\rvert\cdot2/\sqrt{2\Theta}$，再乘权 $2m_q$（实对的权 $m_q\le2m_q$）求和。$\square$

**引理 C4（顶层端点族上的精细界；只用于命题 ASY′）** `THM`。
- 设 $X_a:=\{w^{\rm end}_{c,a}\}$ 是顶层指数 $\{\kappa_q\}_{q\in S}$ 的端点族（§II.0），$x=w^{\rm end}_{c,a}\in X_a$，$\Sigma_c:=\sum_q\lvert c_q\rvert$。
- (i) 若 $\operatorname{Im}\zeta=+\Theta$（即 $\zeta=-z_q$，$q\in S_4$；或 $\zeta=i\Theta$，$S_2\ne\varnothing$），则 $\lvert\hat x(\zeta)\rvert\le a\,e^{-\Theta a}\Sigma_c$。
- (ii) 对次层的 $z'$（$\operatorname{Im}z'=-\delta'$，$0<\delta'\le\Theta'$）：
  $$\lvert\hat x(z')\rvert\le\frac{e^{\delta'a}\Sigma_c}{\Theta+\delta'},\qquad\lvert\hat x(-z')\rvert\le\frac{e^{-\delta'a}\Sigma_c}{\Theta-\delta'} .$$
- (iii) $a\ge a_0^{\rm end}$（引理 B3 (iii)，取顶层指数的端点门槛）时，$\Sigma_c\le\sqrt{2J_S/\mu_V}\,\lVert x\rVert$。

*证.*
1. $x(\xi)=\frac12\sum_q\bigl[c_qe^{-\kappa_qa}e^{\kappa_q\xi}+\bar c_qe^{-\bar\kappa_qa}e^{\bar\kappa_q\xi}\bigr]$，$\lvert e^{\kappa_q\xi}\rvert=\lvert e^{\bar\kappa_q\xi}\rvert=e^{\Theta\xi}$。
2. **(i)**：$e^{i\zeta\xi}$ 的模为 $e^{-\Theta\xi}$，所以被积函数 $e^{\kappa_q\xi}e^{i\zeta\xi}$ 与 $e^{\bar\kappa_q\xi}e^{i\zeta\xi}$ 的模都是 $1$，积分的模 $\le a$。
3. **(ii)**：$\lvert e^{iz'\xi}\rvert=e^{\delta'\xi}$，$\lvert e^{-iz'\xi}\rvert=e^{-\delta'\xi}$，所以
   - $\int_0^ae^{(\Theta+\delta')\xi}d\xi\le\frac{e^{(\Theta+\delta')a}}{\Theta+\delta'}$；
   - $\int_0^ae^{(\Theta-\delta')\xi}d\xi\le\frac{e^{(\Theta-\delta')a}}{\Theta-\delta'}$。
   - 再乘 $e^{-\Theta a}$。
4. **(iii)**：引理 B3 (ii)(iii)，$\lVert x\rVert^2\ge\frac12\mu_V\lvert c\rvert^2$，再用 $\Sigma_c\le\sqrt{J_S}\lvert c\rvert$。$\square$

---

## III.2 定理 ASY

**定理 ASY（主阶渐近，双侧）** `THM`。设 $Z$ 满足 (Z1)–(Z4)。则存在 $a_*$ 与 $C$，只依赖于 $Z_{\rm off}$（含重数；由它决定 $\Theta$、$\Theta'$）与 (Z3) 的常数 $A$，使对一切 $a\ge a_*$：
$$\bigl\lvert\epsilon^Z_+(a)-e^{2\Theta a}\lambda_{\min}(\mathcal H_{\theta(a)})\bigr\rvert\le C\bigl(e^{\Theta a}+e^{2\Theta'a}+1\bigr),$$
$$\bigl\lvert\epsilon^Z_-(a)+e^{2\Theta a}\lambda_{\max}(\mathcal H_{\theta(a)})\bigr\rvert\le C\bigl(e^{\Theta a}+e^{2\Theta'a}+1\bigr),$$
从而
$$\bigl\lvert D^Z(a)+e^{2\Theta a}h(\theta(a))\bigr\rvert\le2C\bigl(e^{\Theta a}+e^{2\Theta'a}+1\bigr).$$
常数与 $\theta$ 无关：对每个 $a\ge a_*$，界在 $\theta=\theta(a)$ 处成立，而所用的常数对一切 $\theta\in\mathbb T^{S_4}$ 都一样。

*证.* 令 $R(a):=C_1e^{\Theta a}+C_2e^{2\Theta'a}+C_3$（引理 C2）。

**(L) 下界**（对一切 $a>0$）。
1. 由定理 VS (b)，$\epsilon^Z_\pm(a)\ge\inf_w\mathsf Q^\pm_{\rm off}(w)/\lVert w\rVert^2$。
2. 由引理 C2，对实的 $w\in BV[0,a]$：
   - $\mathsf Q^+_{\rm off}(w)\ge e^{2\Theta a}\mathcal H_{\theta(a)}(\tilde u)-R(a)\lVert w\rVert^2$；
   - $\mathsf Q^-_{\rm off}(w)\ge-e^{2\Theta a}\mathcal H_{\theta(a)}(\tilde u)-R(a)\lVert w\rVert^2$。
3. $\tilde u\in L^2(0,\infty)$，$\lVert\tilde u\rVert=\lVert w\rVert$，所以 $\lambda_{\min}\lVert w\rVert^2\le\mathcal H_\theta(\tilde u)\le\lambda_{\max}\lVert w\rVert^2$。
   - 这一步就是 Cauchy 交错（压缩原理）：$L^2(0,a)$ 经零延拓是 $L^2(0,\infty)$ 的子空间，二次型在子空间上的下确界不低于在全空间上的下确界，上确界不高于全空间上的上确界。
4. 合起来：$\epsilon^Z_+(a)\ge e^{2\Theta a}\lambda_{\min}-R(a)$，$\epsilon^Z_-(a)\ge-e^{2\Theta a}\lambda_{\max}-R(a)$。

**(U) 上界**（$a\ge a_*:=\max\{a_0^{\rm end},a_\tau,1\}$，$a_0^{\rm end}$ 取顶层指数的引理 B3 端点门槛，$a_\tau:=\frac1{2\Theta}\log^+(2\tau)$）。

先看 $\epsilon^Z_+$，$\theta=\theta(a)$。
- **情形 $\lambda_{\min}(\mathcal H_\theta)<0$**：
  1. 取单位本征向量 $v$，$\mathcal H_\theta v=\lambda_{\min}v$；由引理 C1 (ii)，$v\in V$。
  2. 令 $w_a(x):=v(a-x)$（$x\in[0,a]$）。它是顶层指数的端点族模型向量（光滑，属于 $BV[0,a]$），$\tilde u=v_a$，$\lVert w_a\rVert^2=\lVert v_a\rVert^2\in[1-\tau e^{-2\Theta a},1]\subset[\frac12,1]$。
  3. 由定理 S1B (a)（$a\ge a_0^{\rm end}$），$\mathsf Q^+_{\rm on}(w_a)\le C_{\rm on}\lVert w_a\rVert^2$，其中 $C_{\rm on}$ 取顶层指数与 (Z3) 的常数。
  4. 由引理 C2 与 C3 (iii)，$\mathsf Q^+_{\rm off}(w_a)\le e^{2\Theta a}\mathcal H_\theta(v_a)+R(a)\lVert w_a\rVert^2\le e^{2\Theta a}\lambda_{\min}+\eta+R(a)\lVert w_a\rVert^2$。
  5. 除以 $\lVert w_a\rVert^2\in[\frac12,1]$：$e^{2\Theta a}\lambda_{\min}\le0$，除以不超过 $1$ 的正数只会更小；$\eta/\lVert w_a\rVert^2\le2\eta$。于是
     $$\epsilon^Z_+(a)\le\frac{\mathsf Q^+_Z(w_a)}{\lVert w_a\rVert^2}\le e^{2\Theta a}\lambda_{\min}+2\eta+C_{\rm on}+R(a).$$
- **情形 $\lambda_{\min}(\mathcal H_\theta)=0$**：取任一固定的实值 $0\ne w_0\in BV[0,1]$。由单调性，$a\ge1$ 时 $\epsilon^Z_+(a)\le K_0:=\mathsf Q^+_Z(w_0)/\lVert w_0\rVert^2$，与 $a$ 无关。故 $\epsilon^Z_+(a)\le e^{2\Theta a}\lambda_{\min}+\lvert K_0\rvert$。$\lvert K_0\rvert$ 可由 $A$ 与 $Z_{\rm off}$ 控制：线上部分用 $BV$ 界与 (Z3)，离线部分是有限和。

$\epsilon^Z_-$ 同理，用顶本征向量（$\lambda_{\max}>0$，由引理 C1 (iii)(iv)）：
$$\epsilon^Z_-(a)\le-e^{2\Theta a}\lambda_{\max}+2\eta+C_{\rm on}+R(a).$$
$-e^{2\Theta a}\lambda_{\max}<0$，除法的方向同上。

**(D)** 取 $C:=\max\{C_1,\ C_2,\ C_3+C_{\rm on}+2\eta+\lvert K_0\rvert\}$，两式相减即得。

**常数只依赖 $Z_{\rm off}$ 与 $A$**：
- $C_{\rm on}$ 取定理 S1B 的 $A$-形式上界；
- 取定 $w_0=\mathbf 1_{[0,1]}$：对实 $\gamma$ 有 $\lvert\hat w_0(\gamma)\rvert\le\min(1,2/\lvert\gamma\rvert)$，由 (Z3)，$\mathsf Q^\pm_{\rm on}(w_0)\le2\sum_{Z_{\mathbb R}}m_\gamma\min(1,4/\gamma^2)$ 有只依赖 $A$ 的界；离线部分是有限和，$\lvert\hat w_0\rvert\le e^{1/2}$。所以 $\lvert K_0\rvert$ 只依赖 $A$ 与 $Z_{\rm off}$；
- 其余常数（$C_1,C_2,C_3,\eta,\tau,a_0^{\rm end}$）只依赖 $Z_{\rm off}$。$\square$

**推论 ASY.1（$\zeta$ 的读法；不单列：单列须标 `THM-COND`，而前件在 RH 之下为假）** 在「$\zeta$ 的离线零点非空且有限」的情形下，定理 ASY 对 $\epsilon_\pm(a)=\epsilon_{1,2}(e^a)$ 与 $D(a)$ 成立，其中 $Z=\{\gamma_\rho\}$（§III.0.1 末段）。$\Theta$ 是离线零点实部偏离 $\frac12$ 的最大值，$\Theta'$ 是次大值，$\mathcal H_\theta$ 由实部取到 $\frac12+\Theta$ 的那些零点构成。

**推论 ASY.2（与定理 A 的衔接；逻辑陈述，顶层 Hankel 宇称引理是前件）**
- 在推论 ASY.1 的情形下，设存在 $a_n\to\infty$ 与 $h_0>0$，使 $h(\theta(a_n))\ge h_0$。则 $n$ 大时 $D(a_n)\le-h_0e^{2\Theta a_n}+2C(e^{\Theta a_n}+e^{2\Theta'a_n}+1)<0$。由推论 Σ0.2（§I.2），存在接触点，(NX) 不成立。
- 由引理 C1 (vi)，$h$ 连续；直线流 $a\mapsto\theta(a)$ 在环面上回返（Dirichlet 同时逼近）。所以只要有一个 $a_1\in\mathbb R$ 使 $h(\theta(a_1))>0$，就有这样的序列。
- 「存在 $a_1$ 使 $h(\theta(a_1))>0$」称为**顶层 Hankel 宇称引理**（HPL）。于是**有限情形的逆向归约恰好化归为 HPL**。
- HPL 只需对四点轨道陈述。顶层另有实对（$S_2\ne\varnothing$）时：$\mathcal H_\theta$ 等于只含四点轨道的型加上半正定秩一项 $m_\beta F_\beta^2$，由 Weyl 不等式 $\lambda_{\max}$、$\lambda_{\min}$ 都不降，所以 $h$ 不小于只含四点轨道时的 $h$；$S_4=\varnothing$ 时 $h=m_\beta/(2\Theta)>0$。所以四点轨道版本的 HPL 就够了。
- $h$ 只依赖顶层。顶层恰有一个四点轨道 $q$ 时（次层任意），$\mathcal H_\theta$ 与推论 ASY.3 (a) 的型相同（$\delta\to\Theta$，$\gamma_0\to\gamma_q$，$m\to m_q$），$h(\theta)=m_q\frac{\Theta\cos\theta+\gamma_q\sin\theta}{\Theta^2+\gamma_q^2}$ 是 $\theta$ 的非零三角函数，$\theta(a)=2\gamma_qa$ 取遍一切相位；顶层只有实离线零点时 $h=m_\beta/(2\Theta)>0$（引理 C1 (iv)）。这两种情形 HPL 成立（顶层另有实对时用上一条的 Weyl 论证）。所以 HPL 只在顶层有两个以上四点轨道时未证。

**注 ASY.2a（余项的来源）**
- 引理 C2 的 $C_1e^{\Theta a}$ 正是顶层交叉项 $\mathsf T_{\rm off}$。
- $O(e^{2\Theta'a})$ 来自次层。
- 上界的 $O(1)$ 来自线上部分（S1B）、截断（引理 C3）与 $\hat w(-z)^2$ 项。

---

## III.3 命题 ASY′（余项的改进）

数值（§III.9）显示，$\lvert\epsilon^Z_\pm\mp(\text{主项})\rvert$ 实际只按 $a$ 线性增长（$K=1$ 时这个线性项恰是 $-4S$ 闭式里的 $2a$，即有限区间 $[0,a]$ 与 $[0,\infty)$ 模型之差；宇称间隙中它抵消）。原因有两点：
- 在顶层端点族上，交叉项 $\hat w(z)\hat w(-z)$ 只有 $O(a)$。这里 $\hat w(-z)$ 的被积函数模为 $1$（引理 C4 (i)）。
- 一般向量上的交叉项虽可达 $e^{\Theta a}$（§III.9 读数 6：算子范数确实 $\asymp e^{\Theta a}$），但它把顶层方向与浅方向耦合，对极端本征值的影响是二阶的：$(e^{\Theta a})^2/e^{2\Theta a}=O(1)$。

**命题 ASY′** `THM`。设 $Z$ 满足 (Z1)–(Z4)。则存在 $a_{**}$ 与 $C'$，使对一切 $a\ge a_{**}$：
$$\bigl\lvert\epsilon^Z_+(a)-e^{2\Theta a}\lambda_{\min}(\mathcal H_{\theta(a)})\bigr\rvert\le C'\bigl(a+e^{2\Theta'a}\bigr),\qquad \bigl\lvert\epsilon^Z_-(a)+e^{2\Theta a}\lambda_{\max}(\mathcal H_{\theta(a)})\bigr\rvert\le C'\bigl(a+e^{2\Theta'a}\bigr),$$
从而 $\lvert D^Z(a)+e^{2\Theta a}h(\theta(a))\rvert\le2C'(a+e^{2\Theta'a})$。$a_{**}$ 只依赖 $Z_{\rm off}$，$C'$ 只依赖 $Z_{\rm off}$ 与 (Z3) 的常数 $A$（$A$ 经 $C_{\rm on}$ 与 $K_0$ 进入上界）。

*证.*

**(U′) 上界。** 沿用定理 ASY 的 (U)，但对 $w_a\in X_a$ 不用引理 C2 估计 $R$，而直接按 (0.1) 逐项估计。由引理 C4（$a\ge a_0^{\rm end}$，$\lVert w_a\rVert^2\ge\frac12$）：
- 顶层交叉项：$\lvert4m\operatorname{Re}[\hat w_a(z)\hat w_a(-z)]\rvert\le4m\frac{e^{\Theta a}}{\sqrt{2\Theta}}\cdot a\,e^{-\Theta a}\sqrt{\frac{2J_S}{\mu_V}}\lVert w_a\rVert^2=O(a)\lVert w_a\rVert^2$。实对的 $2mAB$ 同理。
- 顶层 $\hat w_a(-z)^2$ 项与 $mB^2$：$O(a^2e^{-2\Theta a})\lVert w_a\rVert^2$。
- 次层：$\le2m(\lvert\hat w_a(z')\rvert+\lvert\hat w_a(-z')\rvert)^2=O(e^{2\Theta'a}+1)\lVert w_a\rVert^2$。

故 $\epsilon^Z_+\le e^{2\Theta a}\lambda_{\min}+O(a+e^{2\Theta'a}+1)$；$\lambda_{\min}=0$ 时仍有 $\le\lvert K_0\rvert$。$\epsilon^Z_-$ 同理。

**(L′) 下界：分块论证。** 由定理 VS (d)，下确界可在整个 $L^2(0,a)$ 上取。按正交分解 $L^2(0,a)=X_a\oplus X_a^\perp$ 写 $w=x+y$；$\dim X_a=\dim V$。先看 $+$ 扇区。

- **情形 $S_4\ne\varnothing$**
  1. **$X_a$ 块**：对 $x\in X_a$，$\tilde u_x=v_a$ 型（$V$ 中向量截断），所以 $\mathcal H_\theta(\tilde u_x)\ge\lambda_{\min}\lVert x\rVert^2$。与 (U′) 同样逐项估计余项，得
     $$\mathsf Q^+_{\rm off}(x)\ge\alpha\lVert x\rVert^2,\qquad\alpha:=e^{2\Theta a}\lambda_{\min}-C_U(a+e^{2\Theta'a}+1).$$
  2. **$X_a^\perp$ 块**：$X_a\ni\operatorname{Re}e^{iz_q\xi},\operatorname{Im}e^{iz_q\xi}$（$q\in S_4$）与 $e^{\Theta\xi}$（$S_2$）。所以对 $y\perp X_a$，$\hat y(z_q)=0$（$q\in S_4$），$\hat y(-i\Theta)=0$（$S_2$）。由 (0.1)，
     $$\mathsf Q^+_{\rm off}(y)=\sum_{S_4}2m\operatorname{Re}[\hat y(-z)^2]+\sum_{S_2}m\,\hat y(i\Theta)^2+(\text{次层})\ge-c_2\lVert y\rVert^2,\qquad c_2:=\sum_{S_4}\frac{m_q}\Theta+C_2(e^{2\Theta'a}+1).$$
  3. **交叉块**：$\mathsf Q^+_{\rm off}$ 的双线性形式在 $(x,y)$ 上的顶层项是 $2m\operatorname{Re}[(\hat x(z)+\hat x(-z))\hat y(-z)]$（实对类似），次层项 $\le2m(\lvert\hat x(z')\rvert+\lvert\hat x(-z')\rvert)(\lvert\hat y(z')\rvert+\lvert\hat y(-z')\rvert)$。由第 1 步的基本界与引理 C4，
     $$\lvert\mathsf Q^+_{\rm off}(x,y)\rvert\le b\lVert x\rVert\lVert y\rVert,\qquad b:=b_1e^{\Theta a}+b_2e^{2\Theta'a}+b_3 .$$
  4. **二乘二约化**：
     $$\mathsf Q^+_{\rm off}(w)\ge\alpha\lVert x\rVert^2-2b\lVert x\rVert\lVert y\rVert-c_2\lVert y\rVert^2\ge\mu_2\lVert w\rVert^2,$$
     $\mu_2$ 是 $\begin{pmatrix}\alpha&-b\\-b&-c_2\end{pmatrix}$ 的小本征值。当 $\alpha+c_2<0$ 时，用 $\sqrt{p^2+b^2}\le\lvert p\rvert+b^2/(2\lvert p\rvert)$（$p=\frac{\alpha+c_2}2$）得 $\mu_2\ge\alpha-b^2/\lvert\alpha+c_2\rvert$。
  5. **大 $a$**：由引理 C1 (iii)，$\alpha+c_2\le-c_He^{2\Theta a}+O(a+e^{2\Theta'a}+1)\le-\frac12c_He^{2\Theta a}$。于是
     $$\frac{b^2}{\lvert\alpha+c_2\rvert}\le\frac{6}{c_H}\bigl(b_1^2+b_2^2e^{(4\Theta'-2\Theta)a}+b_3^2e^{-2\Theta a}\bigr)=O(1+e^{2\Theta'a}),$$
     因为 $4\Theta'-2\Theta\le2\Theta'$。
  6. 故 $\epsilon^Z_+\ge e^{2\Theta a}\lambda_{\min}-O(a+e^{2\Theta'a}+1)$。
- **情形 $S_4=\varnothing$**：顶层只有实对，其 $+$ 扇区贡献 $m(A+B)^2\ge0$。于是 $\mathsf Q^+_{\rm off}\ge(\text{次层})\ge-C_2(e^{2\Theta'a}+1)\lVert w\rVert^2$，而 $\lambda_{\min}=0$。
- **$-$ 扇区**：用 $-\mathcal H_\theta$ 与 $\lambda_{\max}$。由引理 C1 (iii)(iv)，$\lambda_{\max}\ge\min\{c_H,m_\beta/(2\Theta)\}>0$ 在两种情形下都成立，分块论证不变。$X_a^\perp$ 块为 $-\sum2m\operatorname{Re}[\hat y(-z)^2]-\sum m\hat y(i\Theta)^2+(\text{次层})$，仍 $\ge-c_2'\lVert y\rVert^2$。

最后取 $a_{**}\ge\max\{a_*,1\}$，使第 5 步的条件成立，并用 $a\ge1$ 把常数并入 $a$。$\square$

**注 ASY′.1**
- 命题 ASY′ 对定理 A 不是必需的：推论 ASY.2 用定理 ASY 就够了。
- 它的用处在两处：
  - $K=1$ 时把一阶式的余项从 $O(e^{\delta a})$ 降到 $O(a)$（推论 ASY.3）。宇称间隙的数值余项是 $O(1)$（§III.9），定理还没有证到这一步；
  - 离线零点无穷的情形若走尺度局部的有限化，需要关于配置一致的余项。$O(a)$ 比 $O(e^{\Theta a})$ 好得多，但常数仍依赖 $c_H$（顶层 Takagi 值的下界）与 $\mu_V$。

---

## III.4 推论 ASY.3（$K=1$：闭式与一阶式的显式余项）

设 $Z_{\rm off}$ 恰为一个四点轨道 $\{\pm z_0,\pm\bar z_0\}$，$z_0=\gamma_0-i\delta$（$\gamma_0>0$，$0<\delta\le\frac12$），重数 $m$。于是 $\Theta=\delta$，没有次层（$\Theta'=0$），$\theta=2\gamma_0a$。

**(a) 闭式**
$$\lambda_{\min/\max}(\mathcal H_\theta)=\frac h2\mp\sqrt{\frac{h^2}4+\frac{m^2\gamma_0^2}{4\delta^2(\delta^2+\gamma_0^2)}},\qquad h(\theta)=m\frac{\delta\cos\theta+\gamma_0\sin\theta}{\delta^2+\gamma_0^2}.$$
（秩二型的两个非零本征值之和等于迹。）

*证.*
1. 记 $g=e^{-\kappa t}$，$\kappa=\delta+i\gamma_0$；$g_1=\operatorname{Re}g$，$g_2=\operatorname{Im}g$；$F=\langle\cdot,g_1\rangle+i\langle\cdot,g_2\rangle$。
2. $\mathcal H_\theta=\sum_{jk}C_{jk}\lvert g_j\rangle\langle g_k\rvert$，$C=2m\begin{pmatrix}\cos\theta&-\sin\theta\\-\sin\theta&-\cos\theta\end{pmatrix}$。非零本征值是 $C\,\mathrm{Gr}$ 的本征值，其中 $\mathrm{Gr}$ 是 Gram 矩阵。
3. 记 $A_g=\lVert g\rVert^2=\frac1{2\delta}$，$B_g=\int g^2=\frac1{2\kappa}$，则 $\mathrm{Gr}=\frac12\begin{pmatrix}A_g+\operatorname{Re}B_g&\operatorname{Im}B_g\\\operatorname{Im}B_g&A_g-\operatorname{Re}B_g\end{pmatrix}$。
4. $\operatorname{tr}(C\,\mathrm{Gr})=2m\operatorname{Re}(e^{i\theta}B_g)=h$；$\det(C\,\mathrm{Gr})=-m^2(A_g^2-\lvert B_g\rvert^2)=-\frac{m^2\gamma_0^2}{4\delta^2(\delta^2+\gamma_0^2)}$。$\square$

**(b) 一阶式**（$m=1$；记号同 `A-NX-IMPLIES-RH`：$S(a)=\int_0^a\sinh^2(\delta x)dx$，$s_2(a)=\int_0^a\cos(2\gamma_0x)\sinh^2(\delta x)dx$）。令
$$E(a):=e^{2\delta a}\Bigl(\frac1{2\delta}-\sqrt{\frac{h^2}4+\frac{\gamma_0^2}{4\delta^2(\delta^2+\gamma_0^2)}}\Bigr).$$
则：
- (i) $0\le E(a)\le\dfrac{\delta e^{2\delta a}}{2(\delta^2+2\gamma_0^2)}$；
- (ii) $\lvert4s_2(a)-\frac12e^{2\delta a}h(\theta(a))\rvert\le\frac5{2\gamma_0}$；
- (iii) 由定理 ASY，$a\ge a_*$ 时
  $$\epsilon^Z_{1,2}(a)=-4S(a)\pm4s_2(a)+E(a)+O(e^{\delta a}),\qquad D^Z(a)=-8s_2(a)+O(e^{\delta a})；$$
- (iv) 由命题 ASY′，余项 $O(e^{\delta a})$ 可改为 $O(a)$。

*证.*
- **(i)**：
  - 由 Cauchy–Schwarz，$h^2\le1/(\delta^2+\gamma_0^2)$。故 $\frac{h^2}4+\frac{\gamma_0^2}{4\delta^2(\delta^2+\gamma_0^2)}=\frac1{4\delta^2}(1-\varepsilon')$，其中 $\varepsilon':=\delta^2(\frac1{\delta^2+\gamma_0^2}-h^2)\in[0,\frac{\delta^2}{\delta^2+\gamma_0^2}]$。
  - $\frac1{2\delta}(1-\sqrt{1-\varepsilon'})=\frac1{2\delta}\frac{\varepsilon'}{1+\sqrt{1-\varepsilon'}}\in[0,\frac1{2\delta}\frac{\varepsilon'}{2-\varepsilon'}]$，最后一式关于 $\varepsilon'$ 递增，在 $\varepsilon'=\frac{\delta^2}{\delta^2+\gamma_0^2}$ 处等于 $\frac\delta{2(\delta^2+2\gamma_0^2)}$。
- **(ii)**：
  - 由 $\sinh^2=\frac12(\cosh2\delta x-1)$，
    $$4s_2=\operatorname{Re}\Bigl[\frac{e^{(2\delta+2i\gamma_0)a}-1}{2(\delta+i\gamma_0)}+\frac{e^{(-2\delta+2i\gamma_0)a}-1}{2(-\delta+i\gamma_0)}\Bigr]-\frac{\sin2\gamma_0a}{\gamma_0}.$$
  - 含 $e^{2\delta a}$ 的一项是 $\operatorname{Re}\frac{e^{2\delta a}e^{i\theta}}{2(\delta+i\gamma_0)}=\frac12e^{2\delta a}h$。
  - 其余三项的模分别 $\le\frac1{2\gamma_0}$、$\frac1{\gamma_0}$、$\frac1{\gamma_0}$。
- **(iii)**：
  1. 由 (a)，$e^{2\delta a}\lambda_{\min}=\frac12e^{2\delta a}h-\frac{e^{2\delta a}}{2\delta}+E$，$-e^{2\delta a}\lambda_{\max}=-\frac12e^{2\delta a}h-\frac{e^{2\delta a}}{2\delta}+E$。
  2. 又 $-4S(a)=-\frac{\sinh2\delta a}\delta+2a=-\frac{e^{2\delta a}}{2\delta}+\frac{e^{-2\delta a}}{2\delta}+2a$。
  3. 代入定理 ASY（$\Theta'=0$），用 (ii)，并把 $2a+\frac1{2\delta}+\frac5{2\gamma_0}$ 并入 $O(e^{\delta a})$。
  4. 相减时 $E$ 精确抵消。
- **(iv)**：同上，用命题 ASY′。$\square$

**注 ASY.4（$E$ 的意义）**
- 单个扇区的谱底比一阶式 $-4S\pm4s_2$ 略高一个二阶量 $E$，$0\le E\le\frac{\delta e^{2\delta a}}{4\gamma_0^2}(1+O(\delta^2/\gamma_0^2))$。
- 这个上界渐近锐：比值的最大值为 $1-O(\delta^2/\gamma_0^2)$（数值 $0.9998$–$1.0000$）。
- 所以**各扇区**一阶式的相对误差约为 $\delta^2/(2\gamma_0^2)$，不趋于零。
- 宇称间隙里 $E$ 精确抵消，所以**间隙**一阶式 $D^Z\approx-8s_2$ 的误差只来自余项：定理给 $O(a)$（命题 ASY′），数值是 $O(1)$（§III.9）。沿峰值 $\lvert8s_2\rvert\asymp e^{2\delta a}/\gamma_0$，所以间隙一阶式的相对误差趋于零。这与 `A-OFFLINE-OSCILLATION-NUM` 的观察（间隙的符号预测在峰值处很准）一致。

**注 ASY.6（$K=1$ 的有限秩极值有闭式）**
- $K=1$ 时，每个扇区的离线型在 $[0,a]$ 上是秩二型 $8m(\lvert f_1\rangle\langle f_1\rvert-\lvert f_2\rangle\langle f_2\rvert)$（`A-NX-IMPLIES-RH` 的 S1a 除以 $2$）。它的负本征值，即 $\mu^\pm_{\rm off}(a)$，有 S1a 写出的闭式，$\lVert f_i\rVert^2$、$\langle f_1,f_2\rangle$ 都是初等积分。
- 复核者的数值：$\lvert\mu^\pm_{\rm off}-(-4S\pm4s_2+E)\rvert\le2.3\times10^{-4}$（$\delta=0.4,0.1,0.02$，$a\in[0.6,20]$）。
- 把这一差写成显式界，再配推论 ASY.5，就得到**非渐近**的一阶式：下界对一切 $a>0$ 成立，上界对 $a\ge a_0$ 成立且常数可算。这是整体结清 `UNVER-OFFLINE-FIRST-ORDER` 的合适依据（§III.6），本文没有做。

**推论 ASY.5（直接夹逼）** `THM`。设 $Z$ 满足 (Z1)–(Z4)（(i) 只用到 (Z3) 与「$Z_{\rm off}$ 有限非空」），$C_{\rm on}$、$a_0$ 取定理 S1B（§II.2）对全部离线指数的常数与双端门槛。
- (i) 对一切 $a\ge a_0$，若 $\mu^\pm_{\rm off}(a)<0$，则 $\mu^\pm_{\rm off}(a)\le\epsilon^Z_\pm(a)\le\mu^\pm_{\rm off}(a)+2C_{\rm on}$（推论 S1B.4，§II.2）。
- (ii) 对 $a\ge a_{**}$：
  $$\bigl\lvert\mu^+_{\rm off}(a)-e^{2\Theta a}\lambda_{\min}(\mathcal H_{\theta(a)})\bigr\rvert\le C''(a+e^{2\Theta'a}),\qquad\bigl\lvert\mu^-_{\rm off}(a)+e^{2\Theta a}\lambda_{\max}(\mathcal H_{\theta(a)})\bigr\rvert\le C''(a+e^{2\Theta'a}).$$
- (ii) 的常数 $C''$ 只依赖 $Z_{\rm off}$，不含 $A$、$C_{\rm on}$、$K_0$：(L′) 只估计 $\mathsf Q_{\rm off}$，(U′) 去掉 $C_{\rm on}$ 与 $K_0$ 后仍成立。
- (i) 的条件 $\mu^\pm_{\rm off}(a)<0$ 对一切 $a>0$ 成立：$-$ 扇区只要 $Z_{\rm off}\ne\varnothing$，$+$ 扇区只要 $Z_{\rm off}$ 含四点轨道；$Z_{\rm off}$ 只含实对时 $\mu^+_{\rm off}\equiv0$（理由见推论 S1B.4 后的注，§II.2）。
- 所以线上部分被整体剥离：$\epsilon^Z_\pm$ 与有限秩极值 $\mu^\pm_{\rm off}(a)$ 相差不超过 $2C_{\rm on}$，而 $\mu^\pm_{\rm off}(a)$ 与 $[0,\infty)$ 模型的比较只是一个有限维问题。

*证.*
- (i) 即推论 S1B.4。
- (ii) 下界：命题 ASY′ 的 (L′) 证明的正是 $\inf\mathsf Q^\pm_{\rm off}/\lVert w\rVert^2=\mu^\pm_{\rm off}(a)$ 的下界（没有用到 $\mathsf Q_{\rm on}$）。上界：(U′) 中对截断本征向量 $w_a$ 的逐项估计给出 $\mathsf Q^\pm_{\rm off}(w_a)/\lVert w_a\rVert^2\le\pm e^{2\Theta a}\lambda+O(a+e^{2\Theta'a}+1)$（去掉线上部分），而 $\mu^\pm_{\rm off}(a)$ 不超过它；$\lambda_{\min}=0$ 时取 $\mu^+_{\rm off}\le0$。$\square$
- 数值（§III.9）：以 $K^\pm_a$ 的底本征向量 $w_K$ 作试验函数，$\mathsf Q_{\rm on}(w_K)/\lVert w_K\rVert^2\in[0.003,0.18]$（五个配置、全部 $a$）；由此得到的 $D^Z$ 夹逼比截断本征向量窄一到两个数量级。

---

## III.5 余项的来源与一致性

| 余项 | 量级 | 来源 | 一致性 |
|---|---|---|---|
| 顶层交叉项 $\mathsf T_{\rm off}=\sum4m\operatorname{Re}[\hat w(z)\hat w(-z)]$ | 一般 $w$：$\le C_1e^{\Theta a}\lVert w\rVert^2$（引理 C2；§III.9 显示算子范数确实 $\asymp e^{\Theta a}$）；端点族上 $O(a)$（引理 C4）；对极端本征值的影响 $O(a)$（命题 ASY′） | 顶层大泛函 $\hat w(z)$（端点层）与小泛函 $\hat w(-z)$（起点层）的乘积 | 常数只依赖 $m_q$、$\Theta$、$J_S$、$\mu_V$ |
| 顶层 $\hat w(-z)^2$、$B^2$ | $O(1)$ | 起点层泛函 | 同上 |
| 次层轨道 | $O(e^{2\Theta'a})$ | 次层的大泛函 | 依赖次层的 $m$、$\delta$；命题 ASY′ 中另有 $\Theta-\Theta'$ 与 $\Theta+\delta'$ |
| 线上部分（只在上界） | $O(1)$：$\le C_{\rm on}$ | 定理 S1B (a) | $C_{\rm on}$ 依赖 $A$、$\kappa_q$、$\mu_V$；对端点族全体一致，所以对 $\theta$ 一致 |
| 截断（只在上界） | $O(1)$：$2\eta$；归一化 $\lVert w_a\rVert^2\in[1-\tau e^{-2\Theta a},1]$ | 引理 C3 | 对 $V$ 的单位向量一致 |
| 半正定情形（$\lambda_{\min}=0$） | $O(1)$：$\lvert K_0\rvert$ | 固定试验函数与单调性 | 与 $a$、$\theta$ 无关 |
| 二乘二约化（命题 ASY′） | $O(1+e^{(4\Theta'-2\Theta)a})$ | 交叉块的平方除以顶层谱隙 $c_He^{2\Theta a}$ | 依赖 $c_H=\min_\theta\min\{-\lambda_{\min},\lambda_{\max}\}$ |

- **关于 $\theta$ 的一致性**：所有常数在 $\mathbb T^{S_4}$ 上一致。$c_H$ 的一致性来自紧性与非退化性（引理 C1 (iii)），其余常数本来就与 $\theta$ 无关。所以界对 $\theta=\theta(a)$ 成立，与 $\gamma_q$ 之间有无整关系无关。
- **关于 $a$ 的一致性**：$a\ge a_*$（命题 ASY′ 为 $a_{**}$）。门槛由引理 B3 的 Gram 下界、引理 C3 的截断与第 5 步的谱隙条件决定，都是显式的。

---

## III.6 与 `UNVER-OFFLINE-FIRST-ORDER`、`A-NX-IMPLIES-RH` 的关系

**缺口原文**（audit_twenty_eight）：「离线四元组的一阶公式无误差项：$\epsilon_{1,2}\approx-4S(a)\pm4s_2(a)$ 只在数值上核（峰值处比值 $0.94$–$1.15$）｜如何验证：高斯波包上界＋秩二型极值的显式余项；不登记为关于 $\zeta$ 的定理」。它的 note 写明它只作路线筛选器、不承重。

**对象**：控制对象 `A-OFFLINE-OSCILLATION-NUM` `NUM`，即前 $2\times10^4$ 个真零点加一个四元组。它满足 (Z1)–(Z4)（线上部分有限，(Z3) 平凡），所以定理 ASY、命题 ASY′、推论 ASY.3、ASY.5 与定理 S1B 都适用于它，不涉及 $\zeta$ 本身，与缺口「不登记为关于 $\zeta$ 的定理」的要求一致。定理说的是零点集的变分谱底 $\epsilon^Z_\pm(a)$；控制对象记录里的 $\epsilon$ 是 $N=120$ 框架矩阵的 Galerkin 值，是 $\epsilon^Z_\pm$ 的上界，随 $N\to\infty$ 收敛到它。

**缺口要的两样东西都已给出**：
- 秩二型极值的显式余项：推论 ASY.3 (a)(b)。$K=1$ 时 $\mathcal H_\theta$ 的两个本征值有闭式；与一阶式的差是显式的 $E$（$0\le E\le\frac{\delta e^{2\delta a}}{2(\delta^2+2\gamma_0^2)}$，宇称间隙中抵消）加上 $4s_2$ 的有界差（$\le\frac5{2\gamma_0}$）。
- 上界：缺口建议高斯波包，这里用截断的底／顶本征向量配定理 S1B 的线上界，或用 $K^\pm_a$ 的底本征向量配推论 ASY.5。

**结论**：$\epsilon^Z_{1,2}=-4S\pm4s_2+E+O(a)$，$D^Z=-8s_2+O(a)$，对一切 $a\ge a_{**}$。这是渐近陈述：
- 常数 $C$、$C'$、$C_U$、$b_i$ 与门槛 $a_{**}$ 在证明中有构造，本文没有算出数值。
- 门槛不小：$\kappa=\delta+14.134725i$ 时，端点门槛 $a_0^{\rm end}$ 对 $\delta=0.4,0.1,0.02$ 分别是 $1.77$、$6.97$、$34.7$；推论 ASY.5 所用的双端门槛 $a_0$ 是 $8.28$、$32.8$、$163.6$。
- 缺口的数值证据都在 $a\in[0.6,6]$：$\delta=0.1$ 与 $0.02$ 时整个窗口在定理的范围之外。例如 $\delta=0.02$ 时 $a\le6$ 上 $\max\lvert8s_2\rvert=0.0040$（$\approx4\sinh^2(0.12)/\gamma_0$），远小于余项的任何已证界。

**处理：按政策 3 部分结清**（`records/audit_thirty/SCHEMA.md` §1.3）。
- 已证的部分另由两条记录承载：`A-OFFLINE-LEADING-ORDER` `THM`（定理 VS (d)、引理 C1–C4、定理 ASY、命题 ASY′、推论 ASY.3、ASY.5）与 `A-OFFLINE-ONLINE-BOUND` `THM`（引理 B0–B3、定理 S1B、推论 S1B.1）。推论 S1B.4 只以推论 ASY.5 (i) 的身份进前一条，两条记录的 `hyp` 不成环。
- 原缺口保持 `OPEN`，`name` 与 `concl` 在同一次写入中收窄为「控制对象在有限窗口上一阶式的定量准确度」，并点名这两条记录。它只作路线筛选器、不承重，收窄后的余项不在任何定理的依赖链上。
- 整体结清的路线：先给出显式、非渐近的余项（注 ASY.6：$K=1$ 有限秩极值的闭式配推论 ASY.5），并算出常数与门槛。
- 同一次写入改写 `A-OFFLINE-OSCILLATION-NUM` 的 `hyp` 中点名本缺口的一条：一阶式的渐近形式已证，有限窗口上的定量准确度仍是本缺口。

**`A-NX-IMPLIES-RH` `CONJ` 的改写**（状态不变）：
- S1b：以 $a\ge a_0$ 的形式已证，`hyp` 点名 `A-OFFLINE-ONLINE-BOUND`（$a\to0$ 时比值按 $\log(1/a)$ 无界，§II.4）。
- S1c：离线零点非空且有限时，主阶由 `A-OFFLINE-LEADING-ORDER` 给出，S1c 化归为顶层 Hankel 宇称引理（推论 ASY.2）。audit_twenty_eight 的表述「取到上确界者中最低的一个主导」只是启发式：精确的主阶 $-e^{2\Theta a}h(\theta(a))$ 依赖整个顶层，$h$ 不是单个零点的量。顶层恰有一个四点轨道、或只有实离线零点时 HPL 成立，只在顶层有两个以上四点轨道时未证。
- S1d：改引 `A-NO-CROSSING`（§I）。
- S1e：离线零点无穷的情形（含实部上确界取不到的情形），开放。
- 于是 HPL 证出而 S1e 未做时，可证的是「(NX) $\Rightarrow$ $\zeta$ 的离线零点为空或无穷」。
- **已证的特例**（$\zeta$ 的读法，情形假设，不单列）：若 $\zeta$ 的离线零点非空且有限，且实部最大的那一层至多含一个四点轨道，则 (NX) 不成立。理由：由推论 ASY.1 与上一段，此时 $h(\theta)$ 在某个相位 $\theta_*$ 处为正（只有实离线零点时 $h$ 是正常数）；取 $a_n\to\infty$ 使 $\theta(a_n)\equiv\theta_*$（至多一个相位，不用同时逼近），由定理 ASY，$n$ 大时 $D(a_n)<0$，再由推论 Σ0.2（`A-NO-CROSSING`）得接触点。所以 (NX) 蕴含：$\zeta$ 的离线零点为空、无穷，或有限而顶层含两个以上四点轨道。
- 一阶式在该记录的 note 中写成已证的渐近形式（推论 ASY.3），`UNVER-OFFLINE-FIRST-ORDER` 不再出现在它的 `hyp` 中。

---

## III.7 障碍与改道

1. **粗余项不锐**。引理 C2 的交叉项界 $C_1e^{\Theta a}$ 作为算子界是锐的（§III.9 读数 6：与证明的界之比在 $0.14$–$0.40$），但对极端本征值的实际影响只有 $O(a)$。
   - 只用 Cauchy 交错加截断本征向量，只能得到 $O(e^{\Theta a})$，即定理 ASY 的形式。
   - 改进需要分块（Schur 补）论证，见命题 ASY′；它用到顶层谱隙 $c_H$ 的一致下界。
   - 复核者指出的更直接的改道：上界改用 $K^\pm_a$ 的底本征向量配 S1B (b)（推论 ASY.5），线上部分被整体剥离，余下只是有限秩极值与 $[0,\infty)$ 模型的比较。
2. **半正定的顶层**。只有实离线零点在顶层时，$\lambda_{\min}(\mathcal H_\theta)=0$，底本征向量不在 $V$ 中，截断论证不适用。
   - 改用固定试验函数与单调性（定理 ASY），以及「$+$ 扇区中实对的贡献是完全平方」（命题 ASY′）。
   - 对 $\zeta$ 这一情形是空的（$\zeta$ 在 $(0,1)$ 上没有零点是经典事实，未入单），但定理不依赖它。
3. **一致性对 $\theta$ 的要求**。上界的试验向量随 $\theta(a)$ 变。所以 S1B 必须对整个端点族一致，不能只对某几个向量。§II 的定理 S1B 就是按这个要求陈述的。
4. **零点侧的盲性**。定理 ASY、S1B 对满足 (Z1)–(Z4) 的一切伪零点集成立，不带算术。因此有限情形逆向归约的全部算术内容（如果有的话）都在 HPL 里：
   - HPL 对一切有限配置成立，则零点侧有限情形成立；
   - 若某个配置使 $h<0$ 于整个轨道闭包，则零点侧方法对该伪集失效。
   
   没有新的阻断。

---

## III.8 后续使用

- **定理 A**：推论 ASY.1 ＋ 顶层 Hankel 宇称引理 ＋ 回返（推论 ASY.2）＋ 接触（`A-NO-CROSSING`，推论 Σ0.2）。
- **顶层 Hankel 宇称引理**：设 $S_2=\varnothing$（顶层另有实对时，由推论 ASY.2 只需四点轨道的版本）。引理 C1 (iii) 的谱隙 $c_H$ 与复结构 $J:=\Phi^{-1}\circ(i\,\cdot)\circ\Phi$ 是同一结构：$\Phi$ 下 $\mathcal H_\theta$ 变为 $\sum_{S_4}2m_q\operatorname{Re}(e^{i\theta_q}\zeta_q^2)$，$J$ 对应 $\zeta\mapsto i\zeta$，把它变号，且与 $\theta$ 无关。HPL 只在顶层有两个以上四点轨道时未证（推论 ASY.2）。
- **离线零点无穷的情形**：命题 ASY′ 的 $O(a)$ 余项与分块论证可作尺度局部有限化的模板；那里需要关于配置一致的常数（$c_H$、$\mu_V$ 依赖于配置）。

---

## III.9 数值（`NUM`，不承重）

脚本 `route-a/legacy/attempts/limit/offline-leading-order--asymptotics.py`，输出 `route-a/legacy/attempts/limit/offline-leading-order--asymptotics.out.txt`。在语料根目录复跑：
```
python3 -B route-a/legacy/attempts/limit/offline-leading-order--asymptotics.py route-a/legacy/attempts/zeros/explicit-formula--zeros.out.txt > route-a/legacy/attempts/limit/offline-leading-order--asymptotics.out.txt
```

**设置**
- 伪零点集 = 语料的 $10^5$ 个真零点（全在线上）＋ 离线轨道。float64。所有积分都是指数和的闭式。
- 对每个 $a$ 计算下列量（$\theta_q=2\gamma_qa$）：
  - $M_+=e^{2\Theta a}\lambda_{\min}(\mathcal H_\theta)$，$M_-=-e^{2\Theta a}\lambda_{\max}(\mathcal H_\theta)$：$[0,\infty)$ 上的 Gram 法，精确；
  - $L_\pm=\min\operatorname{Sp}K^\pm_a$：$V_a$ 上的 Gram 法。由定理 VS (d)，这是 $\epsilon^Z_\pm$ 的**严格下界**；
  - $U_\pm$：截断本征向量上的 Rayleigh 商，是 $\epsilon^Z_\pm$ 的**上界**；线上部分只用零点表（伪零点集就是表中的零点，不加表外尾项）；
  - $U^K_\pm=L_\pm+\mathsf Q^\pm_{\rm on}(w_K)/\lVert w_K\rVert^2$：以 $K^\pm_a$ 的底本征向量 $w_K$ 作试验函数的上界（推论 ASY.5 (i)）；
  - $R_\pm$：Ritz 值（$V_a$ ∪ 余弦／正弦 $60$ 阶），独立的第二实现，也是上界；
  - 宇称间隙的两种夹逼：$D_{\rm low}=L_--U_+\le D^Z\le D_{\rm up}=U_--L_+$，以及 $L_--U^K_+\le D^Z\le U^K_--L_+$（定理 VS (c)）。

**配置与结果**

| 配置 | $\Theta$，$\Theta'$ | $a$ 的范围 | $\max_\pm\lvert L-M\rvert,\lvert U-M\rvert$ 除以 $a+1$ | $(L-M)/e^{\Theta a}$ | Ritz $\ge L$ | 截断本征向量夹逼定出 $D^Z$ 的符号（与 $-e^{2\Theta a}h$ 同号） | $w_K$ 夹逼定出符号；$\mathsf Q_{\rm on}(w_K)/\lVert w_K\rVert^2$ |
|---|---|---|---|---|---|---|---|
| F1：$14.134725-0.4i$（语料控制对象，$\delta=0.4$） | $0.4$，$0$ | $2$–$20.3$ | $1.53\to1.97$ | $1.91\to0.012$ | $6/6$ | $9/14$（$a\ge10$ 全部） | $10/14$；$[0.004,0.164]$ |
| F2：$14.134725-0.1i$ | $0.1$，$0$ | $2$–$40.2$ | $2.0$–$2.5$ | $6.0\to1.45$ | $3/3$ | $4/10$（$a\ge32$ 全部） | $8/10$；$[0.003,0.153]$ |
| F3：顶层 $21.022-0.3i$，次层 $30.425-0.15i$ | $0.3$，$0.15$ | $2$–$24.2$ | $1.6$–$2.3$ | $2.46\to0.029$ | $3/3$ | $6/9$ | $9/9$；$[0.022,0.170]$ |
| F4：顶层 $21.022-0.3i$（$m=1$）、$25.011-0.3i$（$m=2$），次层 $40.919-0.2i$ | $0.3$，$0.2$ | $2$–$20.15$ | $3.2$–$4.4$ | $4.96\to0.17$–$0.21$ | $3/3$ | $7/9$ | $9/9$；$[0.017,0.178]$ |
| F5：顶层实对 $\beta=0.3$，次层 $14.134725-0.1i$ | $0.3$，$0.1$ | $2$–$20$ | 偏差由 $e^{2\Theta'a}$ 主导：未除的偏差 $4.8\to233$（$e^{4}/0.2=273$），除以 $a+1$ 后 $1.6\to11.1$ | — | $3/3$ | $6/6$（$h=m/(2\Theta)>0$，$D<0$ 处处） | $6/6$；$[0.003,0.059]$ |

**读数**
1. **两侧主阶**：$L_\pm$ 与 $U_\pm$ 都落在主项的 $O(a+e^{2\Theta'a})$ 之内；单层配置 F1、F2 为 $O(a+1)$，F5 的偏差由 $e^{2\Theta'a}$ 主导。对定理 ASY 的形式而言，$(L-M)/e^{\Theta a}\to0$。$K=1$ 时 $L-M$ 的线性部分就是 $-4S$ 闭式里的 $2a$（复核者实算 $L-M=12.01,20.00,32.01,40.01$ 于 $a=6,10,16,20$）。F4 中次层 $2\Theta'=0.4>\Theta$，偏差里出现 $e^{2\Theta'a}$ 项，但常数很小（引理 C4 的 $1/(\Theta+\delta')^2$ 型因子）。
2. **第二实现与夹逼宽度**：Ritz 值都在严格下界之上，$R-L$ 至多约 $0.1$（$a\le10$）；$U-L$ 约 $1.0$–$1.35$（F1），$U^K-L=\mathsf Q_{\rm on}(w_K)/\lVert w_K\rVert^2\le0.18$（全部配置）。所以真值 $\epsilon^Z_\pm$ 被夹在宽度 $O(1)$ 的区间里，不是 $O(a)$。
3. **符号的证书**：在 $D^Z$ 的振幅超过夹逼宽度处，例如 F1 的 $a=20.1$：$D^Z\in[-2.55057,-2.55055]\times10^5<0$。这些 $D^Z$ 的符号被严格定出（模零点表与浮点），并与 $-e^{2\Theta a}h(\theta(a))$ 一致。这是推论 ASY.2 的机制在伪集上的实例；它不是关于 $\zeta$ 的陈述。
4. **$K=1$**：
   - 闭式本征值与数值相差 $\le4.4\times10^{-15}$；
   - $E(a)$ 在每组参数的 $241$ 个点上都落在 $[0,\frac{\delta e^{2\delta a}}{2(\delta^2+2\gamma_0^2)}]$ 中，比值的最大值为 $0.9998$、$1.0000$、$1.0000$，界是锐的；
   - $\lvert4s_2-\frac12e^{2\delta a}h\rvert\le0.40\cdot\frac5{2\gamma_0}$；$s_2$ 的闭式与求积相差 $\le5\times10^{-14}$；
   - 宇称间隙的余项数值上是 $O(1)$，不随 $a$ 增长：截断本征向量夹逼给 $D^Z+8s_2\in[-1.35,1.35]$（F1，$a=2$–$20.3$）；$w_K$ 夹逼给 $D^Z+8s_2\in[-0.10,0.16]$（F1）与 $[-0.03,0.15]$（F2，$a=2$–$40.2$）。定理只证到 $O(a)$（命题 ASY′）。
5. **F5**：顶层只有实对时 $\lambda_{\min}=0$，$\epsilon^Z_+$ 的主项为零，实际值由次层四元组决定（$\approx-e^{2\Theta'a}/(2\Theta')$）；$D^Z<0$ 处处被定出。
6. **引理 C2 的余项**：$\sup_{V_a}\lvert R^\pm_a(w)\rvert/\lVert w\rVert^2$ 与证明的界之比在 $0.14$–$0.40$。F1 中 $\sup/e^{\Theta a}\to1.26$，所以 $e^{\Theta a}$ 作为算子界是真实的；命题 ASY′ 说明它对本征值的影响是二阶的。
7. **独立复现**：复核者用独立代码（三种算法求 $\lambda$；秩二型手推；Gauss–Legendre 与手推原函数两种 Gram；QAWO 抽查 $\hat w$）逐位复现了 F1 在 $a=6,10,16$ 上的 $M_\pm$、$L_\pm$、$U_\pm$ 与 $D$ 的夹逼，并用 mpmath 40 位核对了 $L$。

---

## III.10 依赖链上的非 `THM` 输入

**结论：没有。**

| 结论 | 输入 |
|---|---|
| 引理 C1–C4、定理 ASY、命题 ASY′、推论 ASY.3（抽象 $Z$） | 定理 VS（§I.3；对 $Z$ 的同一证明：$\mathsf Q_{\rm on}\ge0$ 的代数、有限秩型的谱、$BV$ 稠密）；定理 S1B、引理 B3（§II）；初等工具 |
| 推论 ASY.5 | 推论 S1B.4（即定理 VS (b)(d) 与定理 S1B (b)）；命题 ASY′ 的证明 |
| 推论 ASY.1（$\zeta$ 的读法） | 以上，加 `A-HALFLINE-ZERO-SIDE` (b)(d)、`A-HALFLINE-TOEPLITZ-HANKEL` (iv)、`CLASSIC-ZetaInfiniteZeros`、`CLASSIC-XiEntireFunctional`、引理 B0 |
| 推论 ASY.2 | 推论 ASY.1、`A-NO-CROSSING`（经推论 Σ0.2）；HPL 作为**前件**（未证），所以推论 ASY.2 是逻辑陈述，不是定理 |

**背景**（`WRITE-RULES.md` §11 的界线内）：
- 惯性定律；对称矩阵本征值的连续性与紧性；
- 二乘二对称矩阵的本征值；
- Dirichlet 同时逼近（只在推论 ASY.2 的回返中；推论 ASY.2 升为定理时须在语料内补证或按 `L-NOREG` 入单；顶层只有一个四点轨道或没有四点轨道时不需要它）。

---

# IV 复核

三个部分各由一名独立子代理（只读，在语料副本上）对抗复核一次；处置中改动数学内容的六处，另由一名独立子代理做增量复核；入库稿（记录、本文件、读者层改写与更正登记）再由一名独立子代理复核。复核者的计算与本文脚本不共享代码。各次复核都无阻断；所提问题（含一处不成立的断言、一处循环的证明步骤、一处缺输入与一处数值错误）全部采纳并已处置。

## IV.1 第 I 部分：接触与变分夹逼

确认成立：引理 Σ0.0、定理 Σ0、推论 Σ0.1、Σ0.2、定理 VS (a)–(e)；Σ0 的依赖链不含 `A-NX-WINDOW`。复核者独立核对了所涉记录的原文与所引 attempt 的证明（四份）、两种闭包、塑性数门槛（mpmath 50 位：$\varrho=1.3247179572447460259\ldots$，判别式 $-23$，$\kappa'>0$）与定理 VS (d) 的玩具模型。提出的问题与处置：
1. 改引 `A-NO-CROSSING` 的理由不是 `E-PROP`（`THM-COND` 点名 `THM-CA` 合法），而是目标条件定理只容许 (NX) 一个未证前提、只用 `THM`、以 ID 点名：§I.1.4 照改。
2. 「维数 $=2$」须两个扇区的谱底都单重，(SIMP) 只管偶的一半：§I.1.4、§I.2 与更正登记照此写。
3. 定理 VS (d) 的值域必须计入 $-\Gamma$（单个 $\gamma$ 而不计 $-\gamma$ 时残差 $0.707$）：(d) 写成对任意有限离线集的一般命题，$V_a$ 取 $\Gamma\cup(-\Gamma)$ 的张成。
4. 依赖表按实算重写（§I.4）；`A-SECTOR-CONTINUOUS` 的 `hyp` 一次点名证明所用的四条记录。
5. 其余：预解紧推出型定义域紧嵌入的两行推导；$w'$ 分段写；Perron–Frobenius 在实 $L^2$ 上陈述，复重数等于实重数；单个锚点与整段窗口的区别；`A-NO-CROSSING` 的 `note` 用语料记号并补 `hyp`。

## IV.2 第 II 部分：线上部分

确认成立：引理 B0–B3、定理 S1B、推论 S1B.1 逐步正确，$C_{\rm on}$ 与 $2C_{\rm on}$ 的每个因子都对。复核者用独立代码（Gram 两种算法、`scipy.linalg.eigh`）逐位复现了本文的比值、$\mu_\infty$ 与 $C_{\rm on}$，并以另一种素数侧算法（$x$ 空间的 Gauss 积分表示）在 $\lambda^2=10,30$ 上核对素数侧对零点侧，最大差 $3.6\times10^{-9}$。提出的问题与处置：
1. $a\to0$ 时线上 Rayleigh 商约按 $\log(1/a)$ 无界（复核者的数值，§II.4）：S1b 只以带门槛的形式成立，§II.3 照改。
2. $C_{\rm on}$ 的量级须带 $1/\mu_\infty$ 与 $\sum_j$：注 S1B.3 写出完整形式与 $\mu_\infty\to0$ 的两种情形。
3. 引理 B0 的原证明在 $T=-1$ 处循环：改为四段证明，并补引闭带与 $\xi$、$\zeta$ 的零点含重数相同。
4. 端点族与双端族的门槛分开（$a_0^{\rm end}\le a_0$）。
5. 直接夹逼：推论 S1B.4。
6. 其余：$L_1$ 的真值与脚本尾项；平均密度读法的适用条件；实张成的说法；数值一节尾项的措辞。

## IV.3 第 III 部分：主阶

确认成立：§III.0、引理 C1–C4、定理 ASY、命题 ASY′（含分块论证）、推论 ASY.3 逐项正确。复核者用独立代码（三种算法求 $\lambda$、手推秩二型、两种 Gram、QAWO 抽查 $\hat w$、mpmath 40 位）逐位复现了 F1 在 $a=6,10,16$ 上的 $M_\pm$、$L_\pm$、$U_\pm$ 与 $D$ 的夹逼，以及 $K=1$ 的各项。提出的问题与处置：
1. $\delta=0.02$ 时 $a\le6$ 上 $\max\lvert8s_2\rvert$ 是 $0.0040$：§III.6 照改。
2. `UNVER-OFFLINE-FIRST-ORDER` 不宜整体结清：证据窗口在定理范围之外，常数未算出，控制对象的 $\epsilon$ 是 Galerkin 值。改为按政策 3 部分结清（§III.6）。
3. 余项的 $O(a)$ 与 $O(1)$ 要分开陈述：$\epsilon^Z_\pm$ 与主项之差的线性部分是有限区间的效应，宇称间隙的数值余项是 $O(1)$。
4. 定理 ASY 的常数依赖：取定 $w_0=\mathbf 1_{[0,1]}$，$C_{\rm on}$ 取 $A$-形式上界，常数只依赖 $Z_{\rm off}$ 与 $A$。
5. 直接夹逼（推论 ASY.5）；$K=1$ 的有限秩极值有闭式（注 ASY.6，整体结清的路线）；顶层含实对时的 Weyl 论证；伪零点集不加表外尾项；§III.0.1 的收敛与引理 C2 在 $L^2$ 上的读法。
6. 定标：推论 ASY.1 不单列，记录只陈述抽象零点集，$\zeta$ 的读法进 `note`。

## IV.4 增量复核

范围：处置中改动数学内容的六处——定理 VS (d)、引理 B0、定理 S1B (a) 的门槛、推论 S1B.4、定理 ASY 的常数依赖、推论 ASY.5。结论：六处都成立，没有引入新错误，定 `THM`。
- 手核：
  - 定理 VS (d)：值域含于 $V_a$，$K$ 在 $V_a^\perp$ 上为零，两种下确界相同，$\lVert K\rVert$ 的界成立；$\Gamma=-\Gamma$ 只需集合层面的 $s\mapsto1-s$ 对称，`CLASSIC-ZetaInfiniteZeros` 载有这一条。
  - 引理 B0：四段覆盖 $\mathbb R$，常数对四段都成立，所引事实都在两条 `CLASSIC` 的陈述内。
  - 门槛：$a_0$ 的下确界可以取到；引理 C4 (iii)、定理 ASY 的 (U)、命题 ASY′ 的 (U′) 用顶层的 $a_0^{\rm end}$，推论 ASY.5 (i) 用全部离线指数的 $a_0$，都正确。
  - 推论 S1B.4：负本征值的本征向量属于 $K$ 的值域，从而属于 $V_a=W_a$；$\mu_{\rm off}<0$ 排除了 $\ker K\supset V_a^\perp$ 中的向量。
  - $K_0$ 的 $A$-界：对实 $\gamma$，$\lvert\hat w_0(\gamma)\rvert\le\min(1,2/\lvert\gamma\rvert)$，离线部分 $\le2e\sum m$。
  - 推论 ASY.5 (ii)：(L′) 只估计 $\mathsf Q_{\rm off}$，(U′) 去掉 $C_{\rm on}$ 与 $K_0$ 后仍成立；$\lambda_{\min}=0$ 恰是 $S_4=\varnothing$ 的情形。
- 数值（复核者的独立脚本，float64）：
  - 定理 VS (d)：$\Gamma$ 取五种（四点轨道、单个 $\gamma$、两个非对称点、实对、$\{z,-\bar z\}$），值域落在 $\Gamma\cup(-\Gamma)$ 的张成之外的残差 $\le4.7\times10^{-14}$（只取 $\Gamma$ 的张成时 $0.997$），$\min\operatorname{Sp}K$ 与 $\min\{0,\lambda_{\min}(K|_{V_a})\}$ 一致到 $10^{-9}$。
  - $K^\pm_a$ 的底本征向量在 $W_a$ 之外的残差 $\le4.4\times10^{-15}$。
  - 控制对象（$10^5$ 个零点加 $z=14.134725-0.4i$）：$\mu_\infty=0.607320$，$C_{\rm on}=166.437$，$a_0^{\rm end}=1.7687$，$a_0=8.2771$；$a=2$–$20.1$ 的 18 例全部满足 $\mu_{\rm off}\le R\le U^K$（$R$ 是独立的 Ritz 上界）；$a\ge a_0$ 时 $\sup_{V_a}\mathsf Q_{\rm on}/\lVert w\rVert^2\le19.9$，远小于 $2C_{\rm on}=332.9$。
  - 门槛：$\delta=0.4,0.1,0.02$ 时 $a_0^{\rm end}=1.769,6.967,34.693$，$a_0=8.277,32.801,163.603$。
  - 两层配置（F3 型）：$\lvert\mu_{\rm off}\mp e^{2\Theta a}\lambda\rvert/(a+e^{2\Theta'a})\le1.19$（$a=2$–$24.1$）。
- 提出的问题与处置：
  1. 原定的入库布局使两条新记录的 `hyp` 成环（`E-HYP-CYCLE`），推论 S1B.4 登记两处：推论 S1B.4 只以推论 ASY.5 (i) 的身份进 `A-OFFLINE-LEADING-ORDER`，`A-OFFLINE-ONLINE-BOUND` 只收引理 B0–B3、定理 S1B、推论 S1B.1。
  2. 端点门槛与双端门槛没有处处分开；两处转述漏了条件 $a\ge a_0$ 与 $\mu^\pm_{\rm off}(a)<0$；对首次复核已核内容的一处说法不准（首次复核在单个 $\gamma$ 上的核对说明旧陈述不成立，不说明新陈述成立）：照改。
  3. $\mu^\pm_{\rm off}(a)<0$ 对一切 $a>0$ 成立：$-$ 扇区只要 $Z_{\rm off}\ne\varnothing$，$+$ 扇区只要 $Z_{\rm off}$ 含四点轨道；只含实对时 $\mu^+_{\rm off}\equiv0$。复核者给出论证与数值（$a=0.05,0.2,1$），本文复核了论证（含 $-$ 扇区的写法）：写进推论 S1B.4 后的注与记录。
  4. 写明常数依赖：命题 ASY′ 的 $a_{**}$ 只依赖 $Z_{\rm off}$、$C'$ 依赖 $Z_{\rm off}$ 与 $A$，推论 ASY.5 (ii) 的常数只依赖 $Z_{\rm off}$。多余的假设写明：推论 S1B.4 只用 (Z3) 与「$Z_{\rm off}$ 有限非空」，$V_a=W_a$ 不需要 (Z2)，定理 VS (d) 不需要 $\lvert\operatorname{Im}\gamma\rvert\le\frac12$（从陈述中删去）。
  5. $\zeta$ 的读法进 `note`；§II.7 的依赖表补齐；首次复核的定标意见补进处置。

## IV.5 入库稿的复核

入库前，又由一名只读子代理在模拟写入后的语料副本上复核了两条新记录、六条记录的改动、本文件与附件、计划件、读者层改写与更正登记，并对照写入前的语料。结论：无阻断；定标（两条新记录 `THM`，`A-NX-IMPLIES-RH` 保持 `CONJ`）、政策 3 的收窄与 `dep` 的删改都合规，数学内容忠实于处置后的原稿与增量复核。
- 复核者的独立核对：`session_close.py --check` 复跑全部通过；两条新记录沿 `hyp` 的闭包全是 `THM` 或已入单的 `CLASSIC`；保留 `A-HALFLINE-ZERO-SIDE`→`A-NX-IMPLIES-RH` 这条 `dep` 边会成环；重跑生成器，本文件与原稿逐节对照，除登记的替换外没有改动，内部指针都能解析；两个附件复跑逐字节一致；`A-OFFLINE-ONLINE-BOUND` (e) 的推广、两个扇区的离线型写法、常数依赖与 S1c 的回返论证逐项手核；mpmath 60 位核对了 $\mu_{\rm off}$ 的符号（含 $a=0.01$）、非对称 $\Gamma$ 的 $\dim V_a$ 与 $\lVert K\rVert$ 的界、单个四元组闭式在重数 $2$、$3$ 时的误差（$\le4\times10^{-60}$）与各门槛。
- 提出的问题与处置（全部采纳）：
  1. 一处小节指针错（`A-NO-CROSSING` 的 `note` 应指 §I.2）。
  2. 单个四元组的一阶式与 $D=-8s_2+O(a)$ 只对单重四元组成立（重数 $m$ 时 $Dpprox-8ms_2$）：`A-NX-IMPLIES-RH` 与路线册的转述补上 $m=1$。
  3. 「严格下界与两种上界都在主项的 $O(a+1)$ 之内」对两层配置不对：改为 $O(a+e^{2\Theta'a})$，单层配置为 $O(a+1)$（§III.9）。
  4. `A-OFFLINE-ONLINE-BOUND` 的 `note`：$\delta=0.02$ 一行越过端点门槛后仍在增长；直接夹逼的转述补上 $a\ge a_0$ 与 $\mu^\pm_{\rm off}(a)<0$。
  5. `A-OFFLINE-OSCILLATION-NUM` 的框架值是变分谱底的 $N=120$ Galerkin 上界，不是变分谱底本身：照此改写。
  6. 路线册不能把 S1c 说成已证；「离线零点有限」改为「非空且有限」。
  7. 推论 ASY.5 (ii) 的常数改记 $C''$，与命题 ASY′ 的 $C'$ 分开（§III.4）。
  8. 本部分首段对各次复核的转述照实改写；复核的先后只用「首次复核」「增量复核」区分。
  9. 建议中采纳的：$h$ 只依赖顶层，顶层恰有一个四点轨道时 HPL 就成立（推论 ASY.2），由此 §III.6 写出已证的特例；复结构 $J$ 只在 $S_2=\varnothing$ 时有定义（§III.8）；Dirichlet 同时逼近在推论 ASY.2 升为定理时须补证或入单（§III.10）；更正登记补全「二重简并」的出处；记号与指代的几处修正；`A-NO-CROSSING` 与 `UNVER-OFFLINE-FIRST-ORDER` 的 `note` 中遗留的流程字样随这次改写清理。

