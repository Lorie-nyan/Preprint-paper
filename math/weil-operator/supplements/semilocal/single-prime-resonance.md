---
rev: 10
route: A
area: semilocal
records: [A-FREQ-IS-GUDERMANN, A-GRAM-IS-INVERSE-MULTIPLIER, A-RESONANCE-FIRST-ORDER, A-RESONANCE-SPECTRUM, A-TAIL-DET-IDENTITY, UNVER-C2-CONSTANT-SPLIT, UNVER-LIT-RESONANCE-SEARCH, UNVER-RESONANCE-LAST-STEP]
supersedes: []
outcome: ADVANCE
summary: 单素数共振律：驱动 $d_n$ 的矩阵元的频率律证成，$d_n$ 本身的共振律差一步。半局部 Gram 矩阵就是 $T_p(\mathsf G)^{-1}$ 在阿基米德基上的矩阵，其元是 $SU(1,1)$ 的 Bargmann 矩阵元（`A-GRAM-IS-INVERSE-MULTIPLIER`）；Jacobi 余子式恒等式把选择规则化为行列式恒等式（`A-TAIL-DET-IDENTITY`、`A-RESONANCE-SPECTRUM`）；$\Omega_\gamma=2\operatorname{gd}(\log\gamma)$（`A-FREQ-IS-GUDERMANN`）；一阶项的闭式（`A-RESONANCE-FIRST-ORDER`）。余下的一步是 `UNVER-RESONANCE-LAST-STEP`；共振常数的两种拟合未定（`UNVER-C2-CONSTANT-SPLIT`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：Gram 与正／反向 Cholesky 的精确字典；SU(1,1) Bargmann 矩阵元的 Jacobi 多项式闭式；Darboux 给出的 Omega_p 频率律与一阶振幅；二阶频率相消、有限截段行列式正确指标及 C2 数据纠错 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# `B1` · 单素数共振律：把 `A-JACOBI-RESONANCE` 的 $\mathsf V_f=\{p\}$ 情形证成定理

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-FREQ-IS-GUDERMANN` `THM`
> - `A-GRAM-IS-INVERSE-MULTIPLIER` `THM`
> - `A-RESONANCE-FIRST-ORDER` `THM`
> - `A-RESONANCE-SPECTRUM` `NUM`
> - `A-TAIL-DET-IDENTITY` `THM`
> - `UNVER-C2-CONSTANT-SPLIT` `OPEN`
> - `UNVER-LIT-RESONANCE-SEARCH` `RETIRED` → `A-JACOBI-RESONANCE`、`S-SONIN-SEMILOCAL`
> - `UNVER-RESONANCE-LAST-STEP` `OPEN`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `UNVER-LIT-ARCHIVE-OMISSIONS` `RETIRED` → `CCM24-audit_four_point_two`、`CCM24-L5.1`、`CCM24-P4.6`、`CCM24-P4.7`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §7.4、CLAIM 5 下的更正段与 §10.13：「分歧不在拟合设计」不成立。α 那组计算的实际设计是每个频率三列（$1$、$n^{-1/2}$、$n^{1/2}$），在窗口 $[200,600)$ 上两份数据都给 $0.66897$（其余窗口在 $0.670$–$0.676$ 之间）；本节称为「α 自己的设计」的那一种（只有 $n^{1/2}$ 列）在本文件的数据上、窗口 $[100,300)$ 与 $[300,1000)$ 给 $0.65175/0.65091$。两个 $C_2$ 值出自同一份数据上的两种拟合设计，数据本身没有问题（本文件的 $a_n$ 的两重外部验证成立），节末把 $0.670$ 归为 α 那组数据的问题也随之不成立。哪一种设计估计的是振幅，登记为 `UNVER-C2-CONSTANT-SPLIT`（`route-a/legacy/attempts/semilocal/single-prime-resonance--c2-design.py`）。
> - 附件 `route-a/legacy/attempts/semilocal/single-prime-resonance--single-prime.out.txt` §N 的末行（「=> 包络……与之同量级」）：这一行是写进输出文件的判读，不是被计算的量（§12 3″ 的纪律）。α 那组计算的 $0.669/0.671/0.670$ 不是包络：§7.4 已判定包络的解释对不上（包络跨窗口下降，那三个值稳定）；它们是每频三幂设计的 $n^{1/2}$ 系数，与本文的 $0.6518/0.6509$ 是同一数据上两种拟合设计之差（`UNVER-C2-CONSTANT-SPLIT` `OPEN`；`route-a/legacy/attempts/semilocal/single-prime-resonance--c2-design.py`）。

**GOAL** `B1`（B1.3 卡片「剩下的正面问题」一栏字面指定的工作）。

**任务**：证 $d_n:=a^{\{p\}}_n-a^\infty_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+O(1)$，$\Omega_p=4\arctan p-\pi$；并解释 $C_{p^m}=0$（$m\ge2$）。
**路线**（B1.3 §7 指定，与 `A-THETA-MULTIPLIER` Cor A.1 一致）：$SU(1,1)$ 离散序列中双曲元的 Bargmann 矩阵元 → 半局部 Gram 矩阵 → Cholesky。

**遵守**：`ANTI-DIRECT-RHHARD`（本文与零点位置无关）；`CvS25-ZETA-WARN`；`RULE-STATUS-PROP`（§9 给非 `THM` 输入清单）；`SPEC-TWO`（$\lambda=\sqrt2$ 只作簿记，本文不用）；`A-TAIL-FLOOR` 的禁令（不做任何截断型统计量作为判据——本文的截断是**行列式恒等式的有限截段**，其误差在 §4.3 单独定标）。

**§0 说明（诚实记账）**：本文的 CLAIM 在写下之前做过一次可行性探针（§0.1），探针只做了两件事：验证 Bargmann 矩阵元的闭式（对表求积，$5\times10^{-43}$），以及测 $\mathcal C^{(1)}_{nn}$ 的振荡频率（$1.286859$ 对 $\Omega_2=1.287002$）。CLAIM 5 的数字（$m=1$ 项只占实测振幅的 $55\%$／$68\%$）也来自探针。除此之外未做任何推导。

---

## CLAIM（写于推导之前；终稿判定见 §8）

- **CLAIM 1（Gram 恒等式）** 目标状态 `THM`。设 $\mathsf V=\{\infty,p\}$，$e_n$ 为 $dm_\infty$ 的正交归一多项式（在偶 metaplectic 表示中 $e_n=i^nh_{2n}$，$h$ 为 Hermite 函数），$\mathsf G$ 为伸缩生成元。则
  $$G_{ij}:=\langle e_i,e_j\rangle_{\{p\}}=\big\langle e_i,\;T_p(\mathsf G)^{-1}e_j\big\rangle_\infty,\qquad T_p(\mathsf G)=(1+p^{-1})-p^{-1/2}(D_p+D_p^{-1}),$$
  且 $\langle e_i,D_p^ke_j\rangle$ 是 $SU(1,1)$ 离散序列 $D^+_{1/4}$（$=$ 偶 metaplectic 扇区）中双曲元 $\mathrm{diag}(p^{k/2},p^{-k/2})$ 的 Bargmann 矩阵元，有**初等闭式**（$\tanh(k\log p)$ 处的 Jacobi 多项式，$\beta=-\tfrac12$）。Gram 矩阵按 $i+j$ 的宇称分块对角。
- **CLAIM 2（Cholesky 恒等式）** 目标状态 `THM`。设 $G=LL^{\mathsf T}$ 为**前向** Cholesky（$L$ 下三角、对角为正），$T_p(\mathsf G)=RR^{\mathsf T}$ 为**反向** Cholesky（$R$ 上三角）。则 $R_{nn}=1/L_{nn}=\kappa^{\{p\}}_n/\kappa^\infty_n$，且
  $$\frac{a^{\{p\}}_n}{a^\infty_n}=\frac{L_{n+1,n+1}}{L_{nn}}=\frac{R_{nn}}{R_{n+1,n+1}},\qquad 2\log\frac{a^{\{p\}}_n}{a^\infty_n}=\Delta^2_n\log\det\big(T_p(\mathsf G)_{[n,\infty)}\big).$$
  > ⛔ **同日更正（§14 缺陷 8）**：右端两处写错。(a) 指标差一：正确的是 $\big[\Delta^2_m\log\det T_{[m,N)}\big]_{m=n+1}$（在 $m=n$ 处取 $\Delta^2$ 得到的是 $a_{n-1}$）。(b) $\log\det T_{[n,\infty)}$ **不存在**（$\det$ 发散）；只有有限截段 $[m,N)$ 的 $\Delta^2$ 有 $N\to\infty$ 极限。定理 4 的表述是对的，CLAIM 2 的这一行不对。
- **CLAIM 3（选择规则的机制）** 目标状态 `THM`。上式右端**只含 $T_{\mathsf V}(\mathsf G)=|m_{\mathsf V}(\mathsf G)|^2$**，其 $\mathsf G$-Fourier 支撑是 $\mathrm{sf}(\Gamma_+)$（单素数：$\{p^{-1},1,p\}$）。这把 `A-THETA-MULTIPLIER` Cor A.1 从一条**关于权的**观察变成一条**关于产生 $d_n$ 的那个对象的**陈述，从而给出 $C_{p^m}=0$（$m\ge2$）的结构性理由。
  ⚠️ **本条最危险**：$\log\det$ 的 $\mathrm{Tr}\log$ 展开里 $m\ge2$ 项含 $\mathrm{Tr}[Q S^2Q]$，而 $S^2\supset D_p^{\pm2}$。若该项不抵消，$\Omega_{p^2}$ 会以 $O(\rho^2\sqrt n)$ 重新出现，与实测 $C_4<10^{-4}$ 矛盾。**§7 必须正面判定这一条，不得回避。**
- **CLAIM 4（频率律，第一条严格证明）** 目标状态 `THM`。$\mathcal C^{(1)}_{nn}:=\langle e_n,\cos(\log p\,\mathsf G)e_n\rangle$ 满足
  $$\mathcal C^{(1)}_{nn}=\frac{K_p}{\sqrt n}\cos(\Omega_pn+\psi_p)+O(n^{-3/2}),\qquad \Omega_p=4\arctan p-\pi,$$
  由 Jacobi 多项式的 Darboux 渐近给出——**不经过任何 Plancherel–Rotach 输入，也不经过对权的一阶扰动**。这正是 `A-JACOBI-RESONANCE` 的 `hyp` 里被标 HEURISTIC 的那一条的替代品。
- **CLAIM 5（振幅律与 `HEUR` 的真正修法）** 目标状态 `THM`（形状）＋`NUM`（常数）。~~$\|2\rho_pS\|<1$~~ **应为 $\|\rho_pS\|\le2\rho_p<1$**（$\rho_p=\sqrt p/(p+1)$；$\|S\|=2$，故 $\|2\rho_pS\|=4\rho_p>1$——**同日更正，§14 缺陷 7**），故 $\mathrm{Tr}\log$ 展开**逐项绝对收敛**：一阶扰动论的失效模式不是「$2p^{-1/2}$ 不小」，而是**展开对象选错了**——正确的展开参数是 $2\rho_p\le2\sqrt2/3=0.943<1$，且逐项可控。$m=1$ 项给
  $$C_p^{(1)}=2\rho_pK_p\sin\tfrac{\Omega_p}2=\frac{2\sqrt p\,(p-1)}{p^2+1}K_p,$$
  探针值 $C^{(1)}_2=0.369$、$C^{(1)}_3=0.339$，而语料记录的 $C_2=0.670$、$C_3=0.502$：**$r\ge2$ 项对 $\sqrt n$ 系数有贡献，$C_p$ 不是一行公式。** §6 判定 $C_p$ 是否仍是收敛级数的闭式。
  > ⚠️ **同日更正（§14 缺陷 18 ＋ §7.4 ＋ §10.13）**：语料里 $C_2$ 有两个值——B1.3 记 $0.650$，α 一轮记 $0.670$。本文测得 $0.6518/0.6509$，**与 B1.3 一致**；且分歧不在拟合设计（用 α 一轮自己的设计跑本文的 $a_n$ 仍得 $0.6509$），而在其 $a_n$ 数据（`UNVER-C2-CONSTANT-SPLIT`）。⛔ 初稿曾把 $0.670$ 解释为**包络**——**该解释也已判否**（包络跨窗口下降，而 α 的三个值稳定）。本文此后一律用 $C_2=0.6509$、$C_3=0.4980$。又：本文 §6 起用 $r$ 记 $\operatorname{Tr}\log$ 的阶（CLAIM 3、5 里写作 $m$），$m$ 另作截断指标。
- **CLAIM 6（副产品）** `A-PR-ARCHIMEDEAN` 的 `UNVER-DISCRETE-WKB-ERROR`（离散 WKB 误差界未证）**不在本文的关键路径上**：本文的频率律不用离散 WKB。

**反目标（本文不做）**：不重证 `A-RESONANCE-FREQ-ARITH`（$\Omega_\gamma$ 的算术是经典的，见该记录的优先权核查）；不碰 $|\mathsf V_f|\ge2$ 的「最佳有理逼近列」族；不碰 B1.4(ii)（`A-SEMILOCAL-HAS-BANDS`、`A-FLOQUET-NO-BLOCK` 已两次判否其入口）；不做任何截断型统计量判据。

## HYP

- **H1** `CCM24-T1-S4`（`THM`）：$dm_{\mathsf V}=\big|\prod_{v\in\mathsf V}L_v(\tfrac12-is)\big|^2ds$，$L_\infty(z)=\pi^{-z/2}\Gamma(z/2)$，$L_p(z)=(1-p^{-z})^{-1}$；$\mathsf G\leftrightarrow$ 乘以 $s$。
- **H2** `CCM24-P4.6`(ii)／`CCM24-P4.7`（`THM`，转录见 `route-a/legacy/attempts/semilocal/sonin-weak-form.md` H2）：$m_{\mathsf V}(s)=\prod_{p\in\mathsf V_f}(1-p^{-1/2-is})$。
- **H3** `CCM24-P2.4`(12)(13)／`CCM24-ALG-N`／`CCM24-T5.2`（`THM`）：$a^\infty_n=\sqrt{(n+\tfrac12)(n+1)}$，$N$ 是正交多项式基的全指标（$P_n\mapsto n=h_{2n}$ 的半指标）。
- **H4**（经典，不重证）正交多项式与 Hankel 行列式的标准字典：$\kappa_n^2=D_n/D_{n+1}$，$a_n=\kappa_n/\kappa_{n+1}$，$2\log a_n=\Delta^2(\log D)(n+1)$。
- **H5**（经典，不重证）Gauss 型积分与 Hermite 函数的母函数 $\sum_nH_n(x)t^n/n!=e^{2xt-t^2}$；Jacobi 多项式的 Darboux 渐近（$\cos\theta\in(-1,1)$ 的振荡区）。
- **H6**（经典，不重证）正定有界可逆算子的有限截段收敛：$T\ge cI>0$ ⟹ $(T^{(N)})^{-1}\to T^{-1}$ 强收敛，故 $\det$ 的前主子式极限存在。
- **H7**（数值）`route-a/legacy/attempts/semilocal/no-pearson-closure--b1.3-a-n-p2-dps2300.txt`：$a^{\{2\}}_n$ 到 $80$ 位，$n\le218$（`A-CLOSURE-DEFECT` 的 `hyp`，由精确矩＋Chebyshev 算法得到，$1800$／$2300$ 位一致）。本文只把它当**独立对照组**。

## DEP

| 记录 | 状态 | 用于 |
|---|---|---|
| `CCM24-T1-S4`、`CCM24-P2.4`、`CCM24-ALG-N`、`CCM24-T5.2`、`CCM24-P4.6`、`CCM24-P4.7` | `THM` | H1–H3，§1 |
| `A-THETA-MULTIPLIER` | `THM` | CLAIM 3 的出发点（Cor A.1） |
| `A-MOMENTS-LATTICE` | `THM` | §1.3 的 Fourier 展开与归一化核对 |
| `A-JACOBI-RESONANCE` | `CONJ` | **被判定对象**（`note`，非前提） |
| `A-CLOSURE-DEFECT`、`A-RESONANCE-FREQ-ARITH` | `NUM`／`THM` | 选择规则与 $\Omega_\gamma$ 的算术（对照，非前提） |
| `A-PR-ARCHIMEDEAN`、`A-SEMILOCAL-HAS-BANDS` | `THM`／`THM`＋`NUM` | §2.4 说明本文为何绕开它们 |
| `A-CHAIN-IS-CCM24-27` | `THM` | 归一化对表 |

**非 `THM` 输入**：§1–§3 的定理只用 H1–H6（全 `THM` 或经典）。§4 的数值验收用 H7（`NUM`），只作对照。`A-JACOBI-RESONANCE`（`CONJ`）与 `A-CLOSURE-DEFECT`（`NUM`）是**被判定对象**，按 `00-CORE` §0.2 的 theorem_thirty_two 陷阱只入 `note`，不入 `hyp`。

**§0.5 伪归约自检**：(i) 独立性——本文不引用任何关于 $\zeta$ 零点位置的知识，结论对任意素数 $p$ 成立，与 RH 无逻辑联系（用户已先行指出这一点）。(ii) 与已知定理的等价——需检本文的 Gram 恒等式是否只是 Christoffel／Geronimus 变换的重述：**不是**，因为乘子 $T_p$ 是 $\mathsf G$ 的**三角**函数而非多项式（见 §1.4 与 `A-NO-PEARSON`）；但 §7 必须做优先权核查（Meixner–Pollaczek、$SU(1,1)$ 矩阵元、Freud 权的振荡扰动都是有文献的领域）。

**脚本与输出**（全部在本目录）：`route-a/legacy/attempts/semilocal/single-prime-resonance--sp-engine.py`（求积引擎与 $\cos(\tau\mathsf G)$ 的矩阵）、`route-a/legacy/attempts/semilocal/single-prime-resonance--sp-bargmann.py`（Bargmann 闭式）、`route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run.py`（验收 A–H）、`route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run2.py`（验收 I）；输出 `route-a/legacy/attempts/semilocal/single-prime-resonance--single-prime.out.txt`。对照组 `route-a/legacy/attempts/semilocal/no-pearson-closure--b1.3-a-n-p2-dps2300.txt`（$80$ 位，$n\le218$）。

---

## 1. 记号：一个算子、两个循环向量

$\mathsf V=\{\infty,p\}$，$q:=p^{-1/2}$，$\tau_p:=\log p$。谱侧变量 $s$，
$$dm_\infty:=Z_\infty^{-1}\big|L_\infty(\tfrac12-is)\big|^2ds=\frac{\big|\Gamma(\tfrac14-\tfrac{is}2)\big|^2\,ds}{2\sqrt2\,\pi^{3/2}},\qquad dm_{\{p\}}:=\frac{dm_\infty}{T_p},$$
（$dm_\infty$ **归一化为总质量 $1$**——$a_n$ 与本文的一切比值都与归一化无关，但定理 1 的等号需要它；**同日更正，§14 缺陷 11**。）
$$T_p(s):=\big|1-q\,e^{is\tau_p}\big|^2=(1+q^2)-2q\cos(s\tau_p)\in\big[(1-q)^2,(1+q)^2\big].$$
按 H2，$T_p=|m_{\{p\}}|^2$。**两个测度互相可比**（上下界都是正常数），这是本文一切的技术前提。

$P^\infty_n$、$P^{\{p\}}_n$：两个测度的正交归一多项式，首项系数 $\kappa^\infty_n,\kappa^{\{p\}}_n>0$；$a^\infty_n,a^{\{p\}}_n$ 为其 Jacobi 系数；$d_n:=a^{\{p\}}_n-a^\infty_n$。$\Gamma_+=p^{\mathbb Z}$。

**引理 1.1（阿基米德链就是 metaplectic 伸缩链）** `THM`
设 $\mathcal H^{\rm ev}=\overline{\rm span}\{h_{2n}\}\subset L^2(\mathbb R)$（$h_m$ 为 Hermite 函数），$U_af(x):=a^{1/2}f(ax)$，$\mathsf G:=-i(x\partial_x+\tfrac12)$，故 $U_{e^\tau}=e^{i\tau\mathsf G}$，且 $D_p:=U_p=e^{i\tau_p\mathsf G}$。则
1. $\mathsf G=-\tfrac i2(a^2-a^{\dagger2})$，故 $\langle h_{2n+2},\mathsf Gh_{2n}\rangle=\tfrac i2\sqrt{(2n+1)(2n+2)}=i\,a^\infty_n$，$a^\infty_n=\sqrt{(n+\tfrac12)(n+1)}$；
2. 取规范 $e_n:=i^nh_{2n}$，则 $\mathsf G$ 在 $\{e_n\}$ 上是零对角、次对角 $a^\infty_n>0$ 的实 Jacobi 矩阵；
3. $\mathsf G$ 对循环向量 $e_0=h_0$ 的谱测度（归一化后）**就是** $dm_\infty$，且 $e_n=P^\infty_n(\mathsf G)e_0$。

**证明** 1. 以 $a=\tfrac1{\sqrt2}(x+\partial)$、$a^\dagger=\tfrac1{\sqrt2}(x-\partial)$ 有 $a^2-a^{\dagger2}=2x\partial+1$，即 $x\partial+\tfrac12=\tfrac12(a^2-a^{\dagger2})$；$a^{\dagger2}h_m=\sqrt{(m+1)(m+2)}\,h_{m+2}$。$\tfrac12\sqrt{(2n+1)(2n+2)}=\sqrt{(n+\tfrac12)(n+1)}$。
2. $\overline{i^{n+1}}i^n=-i$，与 1 的 $+i$ 相消。
3. 一方面 $\langle h_0,U_{e^\tau}h_0\rangle=\pi^{-1/2}e^{\tau/2}\int e^{-(1+e^{2\tau})x^2/2}dx=\operatorname{sech}^{1/2}\tau$（Gauss 积分）。另一方面由 Beta 积分 $\int_{\mathbb R}\Gamma(a+ix)\Gamma(a-ix)e^{ixy}dx=2\pi\Gamma(2a)e^{ay}(1+e^y)^{-2a}$（$a=\tfrac14$，$y=2\tau$；此积分正是 `A-MOMENTS-LATTICE` 的 `hyp` 里那一条）得 $\int e^{i\tau s}dm_\infty(s)\big/\!\int dm_\infty=\operatorname{sech}^{1/2}\tau$。Fourier 变换相同的两个有限测度相同。再由 2，$\{P^\infty_n(\mathsf G)e_0\}$ 与 $\{e_n\}$ 满足同一条三项递推与同一初值。$\square$

⇒ **本文的 $a^\infty_n$ 与 `CCM24-T5.2`／`A-CHAIN-IS-CCM24-27` 逐项一致**；$N$（全指标）在 $e_n$ 上是 $n$，即 `CCM24-ALG-N` 的归一化。

**注 1.2（这就是 `A-TWO-CYCLIC-VECTORS` 的另一半）** 取 $\xi_{\{p\}}:=(1-qD_p)^{-1}h_0=\sum_{m\ge0}q^mU_{p^m}h_0$（按 H2 的记法 $m_{\{p\}}(s)=1-p^{-1/2-is}$ 给的是 $1-qD_p^{-1}$；两者模方都等于 $T_p$，本文只用模方——**同日更正，§14 缺陷 12**），在 $x$-表象里是
$$\xi_{\{p\}}(x)=\pi^{-1/4}\sum_{m\ge0}e^{-p^{2m}x^2/2},$$
即 CCM24 式 (45)(46) 的 $w_{\mathsf V}\eta_{\mathsf V}$ 在 Gauss 向量上的值（$\Gamma_+\cap\mathbb Z_{\ge1}$ 上的部分 $\vartheta$-和）。$J^{\{p\}}$ 与 $J^\infty$ 是**同一个** $\mathsf G$ 对 $\xi_{\{p\}}$ 与 $m_{\{p\}}(\mathsf G)\xi_{\{p\}}$ 的 Jacobi 矩阵。

## 2. 定理 1（Gram 恒等式）`THM`

$$\boxed{\;G_{ij}:=\int P^\infty_iP^\infty_j\,dm_{\{p\}}=\big\langle e_i,\,T_p(\mathsf G)^{-1}e_j\big\rangle=\frac1{1-p^{-1}}\sum_{k\in\mathbb Z}p^{-|k|/2}\big\langle e_i,D_p^ke_j\big\rangle\;}$$
且 $G_{ij}=0$ 当 $i+j$ 为奇数（宇称分块）。

**证明** 第一个等号：$dm_{\{p\}}=T_p^{-1}dm_\infty$ 与 $\mathsf G$ 的函数演算（引理 1.1.3）。第二个：对 $|z|=1$、$0<q<1$，
$$\frac1{|1-qz|^2}=\frac1{1-q^2}\sum_{k\in\mathbb Z}q^{|k|}z^k$$
（两条几何级数相加），代 $q=p^{-1/2}$、$z=e^{is\tau_p}$，再逐项用函数演算（级数在 $\|\cdot\|_\infty$ 中绝对收敛）。宇称：两个测度都是 $s$ 的偶测度，故 $P_n(-s)=(-1)^nP_n(s)$，而 $\sum_k$ 配对 $k,-k$ 后被积函数是 $P_iP_j\cos(ks\tau_p)$。$\square$

这正是 B1.3 §7 与用户任务书写下的那个公式；本文把它作为出发点而非猜测。

## 3. 定理 2（Bargmann 矩阵元的闭式）`THM`

**(i)** 对 $a=e^\tau>0$，置 $c:=-\tanh\tau$、$\sigma:=\operatorname{sech}\tau$（故 $c^2+\sigma^2=1$）。则
$$\big\langle h_{2i},U_ah_{2j}\big\rangle=\frac{\sqrt{(2i)!\,(2j)!\,\sigma}}{2^{\,i+j}}\sum_{k=0}^{\min(i,j)}\frac{(-1)^{j-k}\,c^{\,i+j-2k}\,(2\sigma)^{2k}}{(i-k)!\,(j-k)!\,(2k)!}.$$
**(ii)** $\langle e_i,D_p^k e_j\rangle=(-1)^{(j-i)/2}\langle h_{2i},U_{p^k}h_{2j}\rangle$ 当 $i\equiv j\ (2)$，否则为纯虚数且在定理 1 的 $k\leftrightarrow-k$ 配对下相消。
**(iii)（对角情形，Jacobi 形式）**
$$\boxed{\;\mathcal C^{(k)}_{nn}:=\big\langle e_n,\cos(k\tau_p\mathsf G)e_n\big\rangle=\big\langle h_{2n},U_{p^k}h_{2n}\big\rangle=\frac{P^{(0,-1/2)}_n\!\big(1-2\tanh^2(k\tau_p)\big)}{\sqrt{\cosh(k\tau_p)}}.\;}$$

**证明** (i) 由 $\sum_mH_m(x)t^m/m!=e^{2xt-t^2}$ 与 Gauss 积分，
$$\sqrt a\!\!\sum_{m,n\ge0}\frac{u^mv^n}{m!n!}\!\int\! H_m(x)e^{-x^2/2}H_n(ax)e^{-a^2x^2/2}dx=\sqrt a\sqrt{\tfrac{2\pi}{1+a^2}}\exp\Big(\tfrac{(1-a^2)u^2+4auv-(1-a^2)v^2}{1+a^2}\Big),$$
而 $\tfrac{1-a^2}{1+a^2}=c$、$\tfrac{2a}{1+a^2}=\sigma$、$\sqrt a\sqrt{2\pi/(1+a^2)}=\sqrt{\pi\sigma}$。提取 $[u^{2i}v^{2j}]$ 并除以 $h$ 的归一化常数 $\sqrt{2^{2i}(2i)!\sqrt\pi}\cdot\sqrt{2^{2j}(2j)!\sqrt\pi}$ 即得。
(ii) $e_n=i^nh_{2n}$；纯虚数一句见定理 1 的宇称论证。
(iii) 先把 (i) 的 $i=j=n$ 情形写成超几何。令 $t:=\tanh\tau$（故 $c=-t$、$\sigma^2=1-t^2$），用 $(2k)!=4^kk!(\tfrac12)_k$ 与 $\tfrac{(n!)^2}{((n-k)!)^2}=[(-n)_k]^2$：
$$\langle h_{2n},U_ah_{2n}\rangle=\frac{(-1)^n\binom{2n}{n}\sqrt\sigma\,t^{2n}}{4^n}\ {}_2F_1\Big(-n,-n;\tfrac12;-\frac{\sigma^2}{t^2}\Big).$$
对它用 Pfaff 变换 ${}_2F_1(A,B;C;z)=(1-z)^{-A}{}_2F_1(A,C-B;C;\tfrac z{z-1})$（$A=B=-n$、$C=\tfrac12$、$z=-\sigma^2/t^2$，故 $1-z=t^{-2}$、$\tfrac z{z-1}=\sigma^2$）：
$$\langle h_{2n},U_ah_{2n}\rangle=\sqrt\sigma\cdot(-1)^n\frac{(\tfrac12)_n}{n!}\ {}_2F_1\Big(-n,n+\tfrac12;\tfrac12;\sigma^2\Big)=\sqrt\sigma\,(-1)^nP^{(-1/2,0)}_n(1-2\sigma^2),$$
末一步是 Jacobi 多项式的定义 $P^{(\alpha,\beta)}_n(x)=\tfrac{(\alpha+1)_n}{n!}{}_2F_1(-n,n+\alpha+\beta+1;\alpha+1;\tfrac{1-x}2)$ 取 $\alpha=-\tfrac12,\beta=0$。最后用对称性 $P^{(\alpha,\beta)}_n(-x)=(-1)^nP^{(\beta,\alpha)}_n(x)$ 与 $1-2\sigma^2=-(1-2t^2)$，并注意 $\sqrt\sigma=(\cosh\tau)^{-1/2}$。$\square$

**验收**：对 $p=2,3$、$k\le3$、$n\le20$，(i) 的显式和与独立求积一致到 $2.95\times10^{-60}$，与 (iii) 的 Jacobi 形式一致到 $2.46\times10^{-57}$（输出 §A）；定理 1 的级数与复合 Gauss–Legendre 求积在 $19\times19$ 块上一致到 $4.44\times10^{-15}$，奇宇称元素 $\le9.24\times10^{-16}$（输出 §B）。独立复核（§14）另用 Gauss–Hermite 与自适应求积在 $n\le100$ 上核对 (iii) 到 $7\times10^{-31}$。

## 4. 定理 3—4：Cholesky 与 Jacobi 余子式——**为什么出现的是 $T_p$ 而不是 $T_p^{-1}$**

记 $G^{(N)}:=(G_{ij})_{0\le i,j<N}$，$G=LL^{\mathsf T}$ 为前向 Cholesky（$L$ 下三角、对角为正）。

**定理 3** `THM` $\ \kappa^{\{p\}}_n/\kappa^\infty_n=1/L_{nn}$，且
$$\boxed{\ \frac{a^{\{p\}}_n}{a^\infty_n}=\frac{L_{n+1,n+1}}{L_{nn}}.\ }$$
**证明** 由 $\{s^i\}\to\{P^\infty_i\}$ 的换基（Jacobi 行列式 $\prod_{i<N}\kappa^\infty_i$，而 $\prod_{i<N}(\kappa^\infty_i)^2=1/D^\infty_N$）得 $\det G^{(N)}=D^{\{p\}}_N/D^\infty_N$（$D_N$ 为 $N\times N$ Hankel 行列式；两侧的测度都不必归一化，比值与归一化无关）。再用 H4 的 $\kappa_n^2=D_n/D_{n+1}$ 与 $\det G^{(n+1)}/\det G^{(n)}=L_{nn}^2$，得 $(\kappa^{\{p\}}_n/\kappa^\infty_n)^2=\det G^{(n)}/\det G^{(n+1)}=L_{nn}^{-2}$；最后 $a_n=\kappa_n/\kappa_{n+1}$。$\square$

**定理 4（Jacobi 余子式恒等式）** `THM` 设 $T:=T_p(\mathsf G)$（有界、$T\ge(1-q)^2I$），$Q_n$ 为到 $\overline{\rm span}\{e_k:k\ge n\}$ 的正交投影，$T=RR^{\mathsf T}$ 为**反向** Cholesky（$R$ 上三角、对角为正）。则
$$R_{nn}=\frac1{L_{nn}}=\frac{\kappa^{\{p\}}_n}{\kappa^\infty_n}=\operatorname{dist}_T\big(e_n,\ \operatorname{ran}Q_{n+1}\big),\qquad R_{nn}^{-2}=\big[(Q_nTQ_n)^{-1}\big]_{nn},$$
$$\boxed{\ 2\log\frac{a^{\{p\}}_n}{a^\infty_n}=2\log\frac{R_{nn}}{R_{n+1,n+1}}=\lim_{N\to\infty}\Big[\Delta^2_m\log\det T_{[m,N)}\Big]_{m=n+1}\ }$$
（$T_{[m,N)}$ 指行列指标都在 $[m,N)$ 的截段，$\Delta^2f(m)=f(m+1)-2f(m)+f(m-1)$）。
**证明** 按 $P_n\oplus Q_n$ 分块 $T=\begin{psmallmatrix}A&B\\B^*&C\end{psmallmatrix}$，块逆公式给 $(T^{-1})_{P_nP_n}=(A-BC^{-1}B^*)^{-1}=\mathcal S_n^{-1}$，故 $\det G^{(n)}=1/\det\mathcal S_n$。Schur 补的**商性质**（先补掉 $Q_{n+1}$ 再补掉单指标 $n$，等于一次补掉 $Q_n$）给 $\det\mathcal S_{n+1}/\det\mathcal S_n=(\mathcal S_{n+1})_{nn}$，而 $(\mathcal S_{n+1})_{nn}=\min_{w\in\operatorname{ran}Q_{n+1}}\langle e_n+w,T(e_n+w)\rangle=\operatorname{dist}_T(e_n,\operatorname{ran}Q_{n+1})^2$。与定理 3 比较即得前三个等号。$R$ 上三角 ⟹ $T_{[n,\infty)}=R_{[n,\infty)}R_{[n,\infty)}^{\mathsf T}$（$R$ 是**无穷**矩阵 $T$ 的反向 Cholesky 因子），故 $[(Q_nTQ_n)^{-1}]_{nn}=R_{nn}^{-2}$。最后一个等号里的 $\det T_{[m,N)}$ 必须用**截段自己的**反向 Cholesky $R^{(N)}$（$T_{[0,N)}=R^{(N)}(R^{(N)})^{\mathsf T}$）：$\log\det T_{[m,N)}=2\sum_{m\le k<N}\log R^{(N)}_{kk}$，$\Delta^2$ 消去与 $N$ 有关的部分，再由 H6 得 $R^{(N)}_{kk}\to R_{kk}$。$\square$
> ⛔ **同日更正（§14 缺陷 6）**：上一版把无穷矩阵的 $R$ 直接用在截段上，写成 $T_{[m,N)}=R_{[m,N)}R^{\mathsf T}_{[m,N)}$——**错**（$(RR^{\mathsf T})_{ij}$ 还要走 $k\ge N$）。结论不变，但两个对象在数值上相差很远：用 $R^{(N)}$ 复原 $a_n$，$N=600/1200/2400/4800$ 时对 $80$ 位对照组的最大相对误差是 $10.2\%/5.6\%/3.9\%/2.8\%$（§10.3）。

**注 4.1（本文的关键一步，一句话）** 定义 $a_n$ 的是 $T^{-1}$ 的**前主子式**（Gram 矩阵），而 Jacobi 余子式恒等式把它换成 $T$ 的**尾截段**。$T^{-1}=|L_{\{p\},f}|^2$ 的 $\mathsf G$-Fourier 支撑是**整个** $\Gamma_+=p^{\mathbb Z}$；$T=|m_{\{p\}}|^2$ 的支撑是 $\{p^{-1},1,p\}$，即 $\Gamma_+$ 的无平方因子部分。**这就是 `A-THETA-MULTIPLIER` Cor A.1 的选择规则在链上的来源，而机制是一条行列式恒等式，不是渐近分析。** 对一般 $\mathsf V_f$，$T_{\mathsf V}=\prod_{p\in\mathsf V_f}T_p$ 的支撑恰是 $\operatorname{sf}(\Gamma_+)$（$(3^r-1)/2$ 个正频率），与 B1.3 的实测主集一致。
⚠️ 注 4.1 **不是**「$\Omega_{p^k}$（$k\ge2$）不出现」的证明——见 §7，那里 $r\ge2$ 项会重新生成 $D_p^{\pm k}$。

**验收**（输出 §C）：定理 3 的 $a^{\{p\}}_n=a^\infty_nL_{n+1,n+1}/L_{nn}$ 与 $80$ 位对照组在 $n\le218$ 上相对误差 $\le4.3\times10^{-15}$。

## 5. 定理 5（频率律）`THM`——第一条不经 Plancherel–Rotach、不经扰动论的证明

**定理 5** 固定 $p$ 与 $k\ge1$。则
$$\boxed{\ \mathcal C^{(k)}_{nn}=\frac{1}{\sqrt{\pi n\,\sinh(k\log p)}}\;\cos\Big(\big(n+\tfrac14\big)\Omega_{p^k}-\frac\pi4\Big)+O_k(n^{-3/2}),\qquad \Omega_\gamma=4\arctan\gamma-\pi.\ }$$
记 $K_\gamma:=(\pi\sinh\log\gamma)^{-1/2}=\sqrt{2\gamma/(\pi(\gamma^2-1))}$。

**证明** 定理 2(iii) 把 $\mathcal C^{(k)}_{nn}$ 写成 $(\cosh k\tau_p)^{-1/2}P^{(0,-1/2)}_n(\cos\theta)$，其中
$$\cos\theta=1-2\tanh^2(k\tau_p)\ \Longleftrightarrow\ \sin\tfrac\theta2=\tanh(k\tau_p)\ \Longleftrightarrow\ \theta=2\arcsin\tanh(k\tau_p)=2\operatorname{gd}(k\tau_p),$$
$\operatorname{gd}$ 为 Gudermann 函数。由 $\operatorname{gd}(x)=2\arctan(e^x)-\tfrac\pi2$ 得 $\theta=4\arctan(p^k)-\pi=\Omega_{p^k}\in(0,\pi)$。对固定的 $\theta\in(0,\pi)$ 用 Szegő《Orthogonal Polynomials》定理 8.21.8（Darboux）：
$$P^{(\alpha,\beta)}_n(\cos\theta)=\frac{\cos\big((n+\tfrac{\alpha+\beta+1}2)\theta-(\alpha+\tfrac12)\tfrac\pi2\big)}{\sqrt{\pi n}\,(\sin\tfrac\theta2)^{\alpha+\frac12}(\cos\tfrac\theta2)^{\beta+\frac12}}+O(n^{-3/2}),$$
取 $\alpha=0$、$\beta=-\tfrac12$（于是 $(\cos\tfrac\theta2)^{\beta+1/2}=1$），并用 $(\cosh k\tau)^{-1/2}(\tanh k\tau)^{-1/2}=(\sinh k\tau)^{-1/2}$。$\square$

**推论 5.1（共振频率是 $\log\gamma$ 的 Gudermann 函数）** `THM`
$$\boxed{\ \Omega_\gamma=2\operatorname{gd}(\log\gamma)\ }$$
——即：$\Omega_\gamma$ 是把双曲转角 $\log\gamma$ 送到椭圆转角的那个标准映射。立刻得到（都不必再算）：$\Omega_{1/\gamma}=-\Omega_\gamma$；$\Omega_\gamma\uparrow\pi$（$\gamma\to\infty$）；$\Omega_1=0$；以及 `A-JACOBI-RESONANCE` 的旁证 $\Omega_2+\Omega_3=\pi$ 等价于 $\operatorname{gd}(\log2)+\operatorname{gd}(\log3)=\tfrac\pi2$，即 $\arctan2+\arctan3=\tfrac{3\pi}4$。

**推论 5.2（谐波仍是 $\Omega$ 型，但落在 $\Gamma_+$ 之外）** `THM` 置 $u_\gamma:=\dfrac{1+i\gamma}{1-i\gamma}=\dfrac{(1+i\gamma)^2}{1+\gamma^2}$，于是 `A-RESONANCE-FREQ-ARITH`(a) 就是 $e^{i\Omega_\gamma}=-u_\gamma^2$。把 $\Omega$ 延拓到一切 $\gamma\in\mathbb Q$（$\Omega_{-\gamma}=-\Omega_\gamma$），则
$$j\,\Omega_\gamma\equiv\Omega_{\gamma_j}\!\!\pmod{2\pi},\qquad \gamma_j:=\tan\Big(j\arctan\gamma-\tfrac{(j-1)\pi}4\Big)\in\mathbb Q,$$
$j=2$ 给 $\gamma_2=\dfrac{\gamma^2+2\gamma-1}{1+2\gamma-\gamma^2}$：$\gamma=2$ 得 $\gamma_2=7$，且 $e^{2i\Omega_2}=\big(\tfrac{7+24i}{25}\big)^2=\tfrac{-527+336i}{625}=-u_7^2$ 是精确等式；$\gamma=3,5,7$ 得 $\gamma_2=-7,-\tfrac{17}7,-\tfrac{31}{17}$（输出 §H 核对到 $10^{-30}$）。
> ⚠️ **同日更正（§14 缺陷 14）**：上一版把 $\gamma_j$ 定义成 $\exp\operatorname{gd}^{-1}(j\operatorname{gd}\log\gamma)$——它**只在 $j\operatorname{gd}(\log\gamma)<\tfrac\pi2$ 时有意义**，对素数 $p$ 仅 $(p,j)=(2,2)$ 满足；$p\ge3$ 时 $\gamma_2<0$，$\log\gamma_2$ 不是实数。上面的 $\tan$ 写法没有这个限制。**$\gamma_2\notin\Gamma_+=p^{\mathbb Z}$**，故 $2\Omega_p$ 是**谐波**，不是新的 $\gamma$-共振；这一条在读 §7 的数据时是必需的，否则会把 $2\Omega_p$ 误判成「选择规则被违反」。

**验收**（输出 §D）：三种写法 $2\operatorname{gd}(\log p)$、$4\arctan p-\pi$、$\arccos(1-2\tanh^2\log p)$ 对 $p\le11$ 逐位相同；余项在 $n=500,2000,8000$ 上为 $8.1\times10^{-6},4.3\times10^{-7},5.7\times10^{-8}$（$p=2$）。输出 §H 逐项核对推论 5.2。
> ⚠️ **同日更正（§14 缺陷 17）**：这三个数**不足以**证实「按 $n^{-3/2}$ 下降」（相邻比是 $18.6$ 与 $7.6$，而 $n^{-3/2}$ 要求两次都是 $8$；前缀是振荡的）。$O(n^{-3/2})$ 本身由 Szegő 8.21.8 保证；独立复核（§14）测到 $n=32000$、$p=2,3,7$、$k\le3$：$n^{3/2}\cdot|\text{误差}|$ 始终落在 $[0.011,0.090]$——**有界**，这才是正确的证据形式。

## 6. 定理 6（一阶项的精确渐近）`THM`——以及 `HEUR` 的**真正**失效模式

记 $\rho_p:=\dfrac{q}{1+q^2}=\dfrac{\sqrt p}{p+1}$，$S:=D_p+D_p^{-1}=2\cos(\tau_p\mathsf G)$。则 $T=(1+q^2)(I-\rho_pS)$，$\|S\|=2$，
$$\|\rho_pS\|\le2\rho_p=\frac{2\sqrt p}{p+1}<1\quad(\text{AM–GM，}p\ne1\text{ 时严格}),$$
故 $\log\det T_{[m,N)}=(N-m)\log(1+q^2)-\sum_{r\ge1}\frac{\rho_p^r}{r}\operatorname{Tr}\big[(Q S Q)^r_{[m,N)}\big]$ **绝对收敛**，且 $\Delta^2_m$ 消去线性项：
$$2\log\frac{a^{\{p\}}_n}{a^\infty_n}=\lim_{N\to\infty}\Big(-\sum_{r\ge1}\frac{\rho_p^{\,r}}{r}\Big[\Delta^2_m\operatorname{Tr}\big[(QSQ)^r_{[m,N)}\big]\Big]_{m=n+1}\Big).\tag{6.1}$$
> ⚠️ **同日更正（§14 缺陷 5）**：对**固定的** $N$，级数绝对收敛（$|\operatorname{Tr}[(QSQ)^r]|\le(N-m)2^r$，而 $2\rho_p<1$），(6.1) 成立。但把 $\lim_N$ 换到 $\sum_r$ 里面（逐项取极限再求和）**没有根据**：上面的界随 $N$ 退化。要逐项用 (6.1)，需要 $\big|\Delta^2_m\operatorname{Tr}[(QSQ)^r_{[m,N)}]\big|$ 关于 $N$ 一致有界且关于 $r$ 可和。本文的定理 6 只用 $r=1$ 项（它的 $N\to\infty$ 极限显然存在且与 $N$ 无关），不受影响；§7 的逐阶讨论则**是在固定 $N$ 下做的**。换序问题并入 `UNVER-RESONANCE-LAST-STEP`。

**定理 6** `THM` (6.1) 的 $r=1$ 项等于 $2\rho_p\big(\mathcal C^{(1)}_{n+1,n+1}-\mathcal C^{(1)}_{nn}\big)$，其对 $d_n$ 的贡献是
$$d^{(1)}_n=C^{(1)}_p\sqrt n\,\cos\big(\Omega_pn+\varphi^{(1)}_p\big)+O(n^{-1/2}),\qquad \varphi^{(1)}_p=\tfrac34\Omega_p+\tfrac\pi4,$$
$$\boxed{\ C^{(1)}_p=2\rho_pK_p\sin\tfrac{\Omega_p}2=\frac{2p}{p^2+1}\sqrt{\frac{2(p-1)}{\pi(p+1)}}\ }$$
（用到 $\sin\tfrac{\Omega_p}2=\sin\operatorname{gd}\tau_p=\tanh\tau_p=\tfrac{p^2-1}{p^2+1}$）。
**证明** $\operatorname{Tr}[Q_mSQ_m]=\sum_{m\le k<N}S_{kk}$，$\Delta^2$ 于 $m=n+1$ 给 $S_{nn}-S_{n+1,n+1}=2(\mathcal C^{(1)}_{nn}-\mathcal C^{(1)}_{n+1,n+1})$。代定理 5 并用和差化积，$\mathcal C^{(1)}_{n+1,n+1}-\mathcal C^{(1)}_{nn}=-2K_p\sin\tfrac{\Omega_p}2\,n^{-1/2}\sin\big((n+\tfrac34)\Omega_p-\tfrac\pi4\big)+O(n^{-3/2})$。再由 $2\log(1+d_n/a^\infty_n)=2d_n/a^\infty_n+O(d_n^2/n^2)$ 与 $a^\infty_n/\sqrt n=\sqrt n(1+\tfrac3{4n}+O(n^{-2}))$。$\square$

**这就是 `A-JACOBI-RESONANCE` 的 `hyp` 第二条（标 HEURISTIC 的那条）应当被换掉的方式。** 该条写的是「对权做乘性扰动后 $\log a_n$ 的一阶扰动——启发式，扰动 $|L_{\mathsf V,f}|^2-1$ 的大小是 $2p^{-1/2}$，不小」。**这个诊断本身是错的**：
1. 展开的**对象**选错了。一阶扰动论展开的是 $T^{-1}=|L_{\mathsf V,f}|^2$（Fourier 支撑为全部 $\Gamma_+$）；由定理 4，正确的展开对象是 $T$（支撑 $\operatorname{sf}(\Gamma_+)$）。B1.3 实测的选择规则与「支撑太宽」的矛盾（`A-TWO-CYCLIC-VECTORS` 已指出的那条不相容）到此有了机制性的解释。
2. 展开**参数**也选错了。不是 $2p^{-1/2}$（$p=2$ 时 $1.414>1$，发散），而是 $2\rho_p=2\sqrt p/(p+1)$：$p=2,3,5,7,11,13$ 分别为 $0.943,0.866,0.745,0.661,0.553,0.515$，**恒小于 $1$**。级数收敛，逐项可计算；只是 $p=2$ 收敛慢。
3. 定量后果：$C^{(1)}_p$ 不是全部答案。实测（输出 §E）
   $$C_2/C^{(1)}_2=1.766,\quad C_3/C^{(1)}_3=1.471,\quad C_5/C^{(1)}_5=1.268,\quad C_7/C^{(1)}_7=1.188,$$
   与 $2\rho_p\downarrow0$ 的趋势一致（$p\to\infty$ 时比值 $\to1$）。**$C_p$ 是一条收敛级数的和，本文不给它的闭式**（试过的几族初等闭式都不符，见 §10）。
   验收（输出 §I）：直接算出的 $r=1$ 项，其拟合振幅／相位与定理 6 的闭式之比为 $1.00058$、相位差 $\le4\times10^{-4}$（四个素数上完全相同的比值，说明差异来自拟合窗口的 $O(n^{-1})$ 项而非公式）。

## 7. 选择规则：能证的与不能证的

### 7.1 实测的共振谱（输出 §J；**同日重算，取代原 §F 的判读**）
等长窗口 $L=150$、最小二乘、并在同一设计里插入三条**伪频率** $0.93,1.97,2.71$（配 $n^{1/2}$）以标定拟合噪声底：

| 谱线 | 配的 $n$-幂次 | $p=2$，五个窗口（起点 $250,400,550,700,850$） | $p=3$，同 | 判读 |
|---|---|---|---|---|
| $\Omega_p$ | $n^{1/2}$ | $0.65163,0.65141,0.65129,0.65120,0.65116$ | $0.49832,\dots,0.49799$ | **存在**，幂次正确 |
| $2\Omega_p$ | $n^{0}$ | $0.1874,0.1870,0.1890,0.1902,0.1876$ | $0.0365,0.0370,0.0352,0.0335,0.0336$ | **存在**，幂次正确 |
| $\Omega_{p^2}$ | $n^{1/2}$ | $2.6,1.8,1.1,1.3,0.7\ (\times10^{-4})$ | $5.1,2.1,2.7,1.3,1.7\ (\times10^{-4})$ | **与伪频率同量级** |
| $\Omega_{p^3}$ | $n^{1/2}$ | $2.2,0.6,0.7,0.4,0.7\ (\times10^{-4})$ | $0.4,0.7,0.1,0.4,0.1\ (\times10^{-4})$ | **与伪频率同量级** |
| 伪频率 $0.93/1.97/2.71$ | $n^{1/2}$ | $0.2$–$2.4\ (\times10^{-4})$ | $0.3$–$6.9\ (\times10^{-4})$ | 噪声底 |

⟹ **可说的只有**：$\Omega_{p^k}$（$k=2,3$）的拟合系数**落在同一设计的伪频率噪声底之内**，与「振幅为 $0$」相容。
⟹ **不可说的**：任何关于它们「按某幂次下降」的话。
$3\Omega_p$（配 $n^{-1/2}$）在 $p=2$ 上是 $0.086\to0.055$（随窗口下降），在 $p=3$ 上是 $0.026\to0.025$（平坦）——**两个素数给出不同的幂次，故本文不对 $j\ge3$ 作任何主张**。
残差（去掉 $j=1,2$ 后，等长窗口）：$p=2$ 为 $0.1205,0.1004,0.0869,0.0793,0.0713$，双对数斜率 $-0.497$；$p=3,5,7$ 分别为 $-0.495,-0.491,-0.487$（输出 §K）。⟹ **余项是 $O(n^{-1/2})$，比 CLAIM 要求的 $O(1)$ 更强。**

**结论**：单素数的共振谱，在 $n\le10^3$ 与本文的拟合精度内，是
$$d_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+B_p\cos(2\Omega_pn+\psi_p)+O(n^{-1/2}),$$
$\Omega_{p^k}$（$k\ge2$）不出现，$B_2=0.188$、$B_3=0.035$。
> ⛔ **同日更正（强制清扫查出；§10.12）：$2\Omega_p$ 这条谱线不是本文发现的。** `route-a/legacy/attempts/semilocal/no-pearson-closure.md` §4 的表里已经写着「$\{2\}$ … 仅 $2\Omega_2$ 处有 $O(1)$ 谐波（振幅 $0.006$）」——**连阶数 $O(1)$ 都已记下**，而 $0.006\approx0.188/\sqrt{10^3}$ 正是同一条线换了归一化。本文在这一条上新增的只有三样：(a) 在五个等长窗口上把幂次**测稳**为 $n^0$；(b) 由推论 5.2 指出它是 $\Omega_{\gamma_2}$、$\gamma_2=7\notin\Gamma_+$，故与选择规则不矛盾；(c) 由 §7.2 给出它在 $r=2$ 阶的来源。**该谱线始终没有进入索引记录 `A-CLOSURE-DEFECT`**——这是 `UNVER-LIT-ARCHIVE-OMISSIONS`（「档案／尝试文件里被一句话带过的东西在索引里不存在」）的**第三次**生效，本文件我因此差点把它当成新结果。

### 7.2 $r=2$ 的精确拆分：$\Omega_{p^2}$ **出现然后相消** `THM`（恒等式）＋`NUM`（相消）
在 $[m,N)$ 上记 $Q=Q_{[m,N)}$、$P=I-Q$。由 $S^2=D_p^2+D_p^{-2}+2$ 得 $(S^2)_{kk}=2+2\mathcal C^{(2)}_{kk}$，故（恒等式，$m=n+1$）
$$\Delta^2\operatorname{Tr}\big[(QSQ)^2\big]=\underbrace{\big[(S^2)_{nn}-(S^2)_{n+1,n+1}\big]}_{\text{自由项}}-\underbrace{\Delta^2\operatorname{Tr}\big[QSPSQ\big]}_{\text{切割项}},\qquad \operatorname{Tr}[QSPSQ]=\!\!\!\sum_{i\in[m,N),\ j\notin[m,N)}\!\!\!S_{ij}^2 .$$
**自由项按定理 5 恰好以频率 $\Omega_{p^2}$ 振荡**，振幅 $4K_{p^2}\sin\tfrac{\Omega_{p^2}}2\cdot n^{-1/2}=4K_{p^2}\tanh(2\log p)\cdot n^{-1/2}$。最小二乘（含同样三条伪频率；输出 §L）：

| | $p=2$（$N=4000$，带边 $np^2=2800$） | $p=3$（$N=5000$，带边 $3600$） |
|---|---|---|
| 自由项 @ $\Omega_{p^2}$ | $1.454608$（闭式 $1.454209$） | $1.044906$（闭式 $1.044365$） |
| 切割项 @ $\Omega_{p^2}$ | $1.454579$ | $1.045424$ |
| **合计 @ $\Omega_{p^2}$** | $\mathbf{3.5\times10^{-5}}$ | $\mathbf{6.2\times10^{-4}}$ |
| 同设计伪频率底 | $1.2\times10^{-5}$–$1.3\times10^{-4}$ | $8\times10^{-6}$–$8.5\times10^{-4}$ |
| 合计 @ $2\Omega_p$ | $0.0221$ | $0.0164$ |
| 恒等式核对 | $3.4\times10^{-13}$ | $1.7\times10^{-13}$ |

⟹ **相消到同一设计的噪声底之下**（相对相消率 $2.4\times10^{-5}$（$p=2$）／$5.9\times10^{-4}$（$p=3$）），幸存的是 $2\Omega_p$。
**幸存项的幂次**：等长窗口拟合给双对数斜率 $-1.012$（$p=2$）、$-1.014$（$p=3$），即 $\Delta^2\operatorname{Tr}[(QSQ)^2]$ 的 $2\Omega_p$ 分量是 $\asymp n^{-1}$（$p=2$：系数 $\approx0.48$）。乘 $-\tfrac{\rho_p^2}2\cdot\tfrac{a^\infty_n}2$ 后对 $d_n$ 的贡献是**常数** $\approx\tfrac{\rho_p^2}{4}\cdot0.48$：$p=2$ 得 $0.027$（实测 $B_2=0.188$ 的 $14\%$），$p=3$ 得 $0.022$（实测 $B_3=0.035$ 的 $63\%$）——与 $\Omega_p$ 线上 $r=1$ 占 $57\%$／$68\%$ 的收敛速度图像一致。
**这一条同时保证 $r=2$ 不产生任何 $\sqrt n$ 项**：它给出的是 $O(1)$。

**半行质量的诊断**（输出 §M，$p=2$）：$\Sigma(n):=\sum_{j\ge n}S_{nj}^2$，把 $\Sigma\sqrt n$ 做同样的最小二乘，$\Omega_{p^2}$ 系数 $4.8\times10^{-3}$（伪频率底 $4.7$–$6.3\times10^{-3}$），$2\Omega_p$ 系数 $0.0224$。⟹ $(S^2)_{nn}=2+2\mathcal C^{(2)}_{nn}$ 的 $\Omega_{p^2}$ 振荡**整个落在 $j<n$ 的那一半**里，半行质量里没有它。

### 7.3 判定
- **可以说的**（`THM`）：定义 $a_n$ 的行列式比值经 Jacobi 余子式恒等式后，**输入只有 $T_{\mathsf V}$**，其 $\mathsf G$-Fourier 支撑是 $\operatorname{sf}(\Gamma_+)$；(6.1) 的 $r=1$ 项严格地只含频率 $\Omega_p$，其振幅与相位有闭式（定理 6）；(6.1) 的 $r=2$ 项只给 $O(1)$（§7.2），不给 $\sqrt n$。
- **不可以说的**：不能由「$T$ 的支撑是无平方因子的」直接推出 $\Omega_{p^k}$（$k\ge2$）不出现。$r\ge2$ 项里 $(QSQ)^r$ 展开出的 $QS^rQ$ 含 $D_p^{\pm k}$（$k\le r$），其 $\Delta^2$ 按定理 5 以**满振幅** $\asymp n^{-1/2}$ 在 $\Omega_{p^k}$ 上振荡（$p=2$、$r=2$：$1.4546$）。$\Omega_{p^k}$ 不出现，是因为它与切割项**逐阶相消**——本文只在 $r=2$、$p=2,3$ 上验证。也**不能**断言「$r=1$ 是唯一能给 $\sqrt n$ 的阶」：$r=2$ 已验证不给（§7.2），$r\ge3$ 未验证。
- **机制性的解释（`HEUR`，本文不试图证明）**：$R_{nn}=\operatorname{dist}_T(e_n,\operatorname{ran}Q_{n+1})$ 是一个**边缘量**——纯 Toeplitz 情形由 Szegő 定理给出与 $n$ 无关的常数 $\exp\big(\tfrac1{4\pi}\int\log|1-qz|^2d\theta\big)=1$，故 $d_n\equiv0$（本文 §7.2 的记号下这是精确的：$R$ 是显式双对角的）。$d_n$ 的一切振荡都是边缘对「符号 $T$ 在指标 $n$ 附近的矩阵元」的响应；这些矩阵元只含 $D_p^{\pm1}$，相位以 $\Omega_p$ 前进，故只能产出 $\Omega_p$ 的谐波。体项（$QS^rQ$ 中的 $D_p^{\pm k}$）是**非边缘**的，在 $\Delta^2$ 下必须相消。
  ⟹ **登记为新的未验证论断 `theorem_fifty_eight`**：(a) (6.1) 的 $N\to\infty$ 与 $\sum_r$ 可换序（§6 的更正）；(b) $\Delta^2\operatorname{Tr}[(QSQ)^r]$ 的 $\Omega_{p^k}$（$2\le k\le r$）分量对每个 $r$ 相消；(c) 其 $\Omega_p$ 分量的振幅 $A_r$ 满足 $\sum_r\rho_p^rA_r/r<\infty$，且 $r\ge2$ 项不给 $\sqrt n$。三条齐备，$d_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+O(1)$ 就是定理。

### 7.4 $C_2$ 的三个记录值不一致，而分歧在**数据**不在拟合设计
语料里有两个互不相同的 $C_2$：**B1.3 记 $0.650$**，**α 一轮（`A-JACOBI-RESONANCE` 的 note）记 $0.669/0.671/0.670$**。本文测得 $0.6518$（$[100,300)$）与 $0.6509$（$[300,1000)$）——**与 B1.3 一致，与 α 一轮不一致**。
**分歧不是拟合设计造成的。** 用 α 一轮自己的设计（列 $\{1,n^{-1/2}\}\cup\{\sqrt n\cos\Omega_\gamma n,\sqrt n\sin\Omega_\gamma n\}_{\gamma=2,4,8,16}$，即全部频率都配 $n^{1/2}$）跑本文的 $a_n$，两个窗口给 $0.65175$／$0.65091$；去掉 $2\Omega_p$ 列、只留 $\gamma=2$，给 $0.65175$／$0.65091$——**三种设计到小数第四位相同**。
**本文的 $a_n$ 有两重外部验证**：与 $80$ 位对照组在 $n\le218$ 上差 $4.3\times10^{-15}$；并被一个从零另写代码的独立复算在 $n\le1005$ 上复现（§14(B)）。同一批设计下本文的噪声底也低得多（$C_4,C_8,C_{16}$ 为 $10^{-4}$–$10^{-3}$，α 一轮 S1 记的是 $0.0029$–$0.077$，比它自己 S3 宣称的噪声底高一到两个数量级）。
⟹ **判定：$C_2=0.6509(2)$、$C_3=0.4980(1)$、$C_5=0.3178$、$C_7=0.2298$；α 一轮的 $0.670$ 与其 $C_8=0.077$ 应视为其半局部 $a_n$ 数据（`stieltjes()`，$N=2100$，longdouble）的问题，登记 `theorem_sixty`。**
⚠️ **本文不主张「$0.670$ 是包络」**。包络 $\max_n|d_n|/\sqrt n$ 确实是 $0.6779$／$0.6669$（$p=2$）、$0.5084$／$0.5032$（$p=3$），**与 B1.4 §4.2 记的 $0.678,0.667,0.660$ 逐位吻合**（输出 §N），数值上离 $0.670$ 很近；但 α 一轮的三个值跨窗口是**稳定**的（$0.669/0.671/0.670$）而包络是**下降**的（$0.678\to0.667\to0.660$），所以「那是包络」这个解释**对不上**。本文只判定它不可复现，不判定它是什么。（第三个窗口 $[1000,2000)$ 本文未测：$a_n$ 只算到 $n=999$。）

## 8. 判定（逐条对 §CLAIM）

| CLAIM | 判定 | 状态 |
|---|---|---|
| 1 Gram 恒等式 | **成立**（定理 1），并给出 Bargmann 元的闭式（定理 2） | `THM` |
| 2 Cholesky 恒等式 | **成立**（定理 3、定理 4），并补出 $R_{nn}=\operatorname{dist}_T(e_n,\operatorname{ran}Q_{n+1})$ 这一几何读法。⚠️ CLAIM 2 的行列式一行本身写错了两处（指标差一；$\log\det T_{[n,\infty)}$ 不存在），已就地更正 | `THM`（定理 4 的表述） |
| 3 选择规则的机制 | **部分成立，按写法过强，已下调**。可证的是「行列式比值的输入只有 $T_{\mathsf V}$，支撑 $\operatorname{sf}(\Gamma_+)$」（注 4.1）；**不可证**「故 $\Omega_{p^k}$ 不出现」——$r\ge2$ 项以满振幅重新生成它，靠与切割项相消（只在 $r=2$、$p=2,3$ 上验证：相消到相对 $2.4\times10^{-5}$／$5.9\times10^{-4}$，均在同设计的伪频率底附近；一般 $r$ 未证，`UNVER-RESONANCE-LAST-STEP`） | 恒等式 `THM`；不出现性 `NUM` |
| 4 频率律 | **成立**（定理 5），且比目标更强：给出常数 $K_\gamma$、相位 $-\tfrac\pi4$、余项 $O(n^{-3/2})$，并对一切 $k$ 同时成立；副产品 $\Omega_\gamma=2\operatorname{gd}(\log\gamma)$ | `THM` |
| 5 振幅律与 `HEUR` 的修法 | **部分成立**。展开参数判定成立（$\|\rho_pS\|\le2\rho_p<1$；CLAIM 里的 $\|2\rho_pS\|<1$ 是笔误，已更正）且 $r=1$ 项有闭式（定理 6，验收比值 $1.00058$，其 $5.8\times10^{-4}$ 偏差已定位为拟合窗口的 $O(n^{-1})$ 效应而非公式误差）；但 $C_p\ne C^{(1)}_p$（$p=2$ 差 $1.766$ 倍），$C_p$ **未得闭式**。(6.1) 的换序未证（并入 `UNVER-RESONANCE-LAST-STEP`） | 展开与 $r=1$ 项 `THM`；$C_p,\varphi_p$ `NUM` |
| 6 `UNVER-DISCRETE-WKB-ERROR` 不在关键路径 | **成立**：定理 5 只用 Szegő 8.21.8，与离散 WKB 无关 | `THM` |

**总判定：目标未完全达成。** $d_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+O(1)$ **仍不是定理**；卡住的是 `UNVER-RESONANCE-LAST-STEP` 的三条（换序、$\Omega_{p^k}$ 的逐阶相消、$\Omega_p$ 振幅的可和性与 $r\ge3$ 不给 $\sqrt n$）。但本文件把这条 `CONJ` 从「靠一条自认启发式的一阶扰动论支撑」改成「靠一条绝对收敛的显式级数，其首项是定理」——**失效模式已判定，且原记录给出的失效模式是错的**（§6）。$C_{p^m}=0$（$m\ge2$）**没有被证明**，但有了机制（注 4.1 ＋ §7.2 的相消），且共振谱被测准到比原记录更细的程度（§7.1：$2\Omega_p$ 是真实存在的 $O(1)$ 谱线）。

**对 `A-JACOBI-RESONANCE` 的处置**：维持 `CONJ`（结论未变），但其 `hyp` 第二条（HEURISTIC）**作废并替换**；`note` 增记 $\Omega_\gamma=2\operatorname{gd}(\log\gamma)$、共振谱 $\{j\Omega_p\}$、以及 $C_2$ 的取值争议（`UNVER-C2-CONSTANT-SPLIT`）。
**对 `A-CLOSURE-DEFECT` 的处置**：(a) 选择规则的表述需加一句——「只共振于 $\gamma=p$」应读作「$\Gamma_+$ 频率里只有 $\gamma=p$」；$2\Omega_p$ 这条**非 $\Gamma_+$** 的谐波是存在的，**而这一条 B1.3 §4 的表里本来就写着**（「仅 $2\Omega_2$ 处有 $O(1)$ 谐波（振幅 $0.006$）」），只是从未进入索引记录——`theorem_fifty_four` 第三次生效，应补进 `concl`。(b) $C_2$ 的取值按 §7.4 定为 $0.6509(2)$（与 B1.3 的 $0.650$ 一致），α 一轮的 $0.670$ 不可复现，登记 `theorem_sixty`。

## 9. 与语料其他记录的关系

- **不与 `A-SEMILOCAL-HAS-BANDS`（α3 判否）冲突，也不复活它**。那条说的是：阿基米德链的带边离散 WKB **不是**半局部链的零阶近似（半局部链有禁带）。本文根本不把半局部链写成阿基米德链的修正——本文算的是同一个算子 $\mathsf G$ 对两个循环向量的 Jacobi 系数之比，经行列式恒等式化为 $T_p$ 的尾截段。阿基米德链的 WKB 从未出现。
- **`A-PR-ARCHIMEDEAN` 与 `UNVER-DISCRETE-WKB-ERROR` 不在关键路径上**（CLAIM 6）。定理 5 的输入是 Szegő 8.21.8 的 Darboux 渐近（经典、有误差界），不是离散 WKB。
- **`A-THETA-MULTIPLIER` Cor A.1 得到了机制**：注 4.1 说明为什么承载 $d_n$ 的是 $|m_{\mathsf V}|^2$ 而不是 $|L_{\mathsf V,f}|^2$——Jacobi 余子式恒等式。该记录原来只能说「支撑恰好对上」。
- **与 `A-NO-PEARSON` 一致**：定理 1 的乘子 $T_p$ 是 $\mathsf G$ 的**三角**函数而非多项式，故这不是 Christoffel／Geronimus 变换；`A-NO-PEARSON` 说的正是变量 $s$ 中不存在 Pearson 方程。
- **与 `A-MOMENTS-LATTICE` 共用同一条 Beta 积分**（引理 1.1.3），两处的 $\Gamma$-归一化因此自动一致。
- **B1.4(ii) 不受影响**：本文没有给出半局部链系数到 $n\sim10^5$ 的手段（定理 3 的 Gram 路线仍需 $O(n^2)$ 个求积，与旧法同量级），故 `A-FLOQUET-NO-BLOCK` 之后的「需要新工具」不变。

## 10. 我自己的错误与放弃的尝试（同日记录）

1. **CLAIM 3 写过头**。写 CLAIM 时我相信「$T$ 的 Fourier 支撑有限 ⟹ $\Omega_{p^k}$ 不出现」是一条推论。它不是：$r\ge2$ 的 $\operatorname{Tr}[(QSQ)^r]$ 展开出 $QS^rQ$，其中的 $D_p^{\pm k}$ 按定理 5 以**满振幅**在 $\Omega_{p^k}$ 上振荡（$p=2$、$r=2$ 时振幅 $1.454$，是幸存项 $0.0218$ 的 $67$ 倍）。CLAIM 3 的头部已就地标出这一风险，§7.3 判定。
2. **求积引擎的下溢**。第一版把权整体折进 $\tilde p_0=\sqrt{w_\infty}$：$w_\infty\sim e^{-\pi|s|/2}$ 在 $|s|\gtrsim949$ 处下溢为 $0$，而 $\tilde p_n$ 在 $|s|\le2n$ 内是 $O(1)$——于是 $n\gtrsim475$ 以后 $[949,2n]$ 这一整段贡献为零，正交性从 $6\times10^{-14}$ 崩到 $0.42$，Cholesky 在第 $550$ 个主子式处失败。**这个错误是自曝的**（$G$ 的谱应落在 $[(1+q)^{-2},(1-q)^{-2}]$，实测最小本征值 $-2\times10^{-15}$），修法是按节点携带 $2$ 的整数次幂标度（`np.frexp`／`np.ldexp`）。记为教训：**把权折进初值的「稳定加权递推」在支撑随 $n$ 增长的 Freud 型权上会失效，且失效点远在 $n_{\max}$ 之内。**
3. **反向 Cholesky 的有限截段收敛很慢**。直接把 $T$ 截到 $[0,N)$ 再做反向 Cholesky，$a_n$ 的误差按 $N^{-1/2}$ 下降（$N=600,1200,2400$ 时 $n\le218$ 上是 $10.2\%,5.5\%,3.9\%$）——与链解尾 $|u_n|\asymp n^{-3/4}$ 一致。**放弃这条路**，改用前向 Cholesky（前主子式与 $N$ 无关，误差 $4\times10^{-15}$）。定理 4 的 $N\to\infty$ 因此只在**理论**里用，数值上一次都没用。
4. **$C_p$ 的闭式：找不到**。试过 $(1-\rho^2)^{-k}$、$(1-2\rho^2)^{-1}$、$|1-\rho e^{i\chi}|^{-2}$、$\big(\tfrac{p+1}{p-1}\big)^{k}$、$\tfrac{p}{p-1}$ 等族，四个素数上都对不上（最好的错 $2\%$ 以上）。$C_2/K_2=0.9991$ 看起来像 $1$，但 $C_3/K_3=1.0193$，是巧合。**不主张任何闭式。**
5. **两条已撤回的中间想法**：(a) 曾以为 $\Sigma(n)=\sum_{j\ge n}S_{nj}^2$ 会保留 $(S^2)_{nn}$ 的 $\Omega_{p^2}$ 振荡的「一半」——实测它保留的是 $0$（$4.8\times10^{-3}$，伪频率底 $4.7$–$6.3\times10^{-3}$），而 $2\Omega_p$ 是 $0.0224$（输出 §M）；(b) 曾以为 $r$ 阶项因为 $D_p^{\pm1}$ 可交换、字长 $r$ 的字等于 $D_p^{j}$，所以 $r$ 阶只出 $\Omega_{p^j}$——这漏掉了中间的投影 $Q$，正确的是「体项出 $\Omega_{p^j}$、边缘项出 $j\Omega_p$，前者相消」。

12. ⛔ **我差点把一条语料已有的观察当成新结果。** §7.1 的初稿写「$2\Omega_p$ 是真实存在的次级谱线……上一轮把它读进噪声底」。**上一轮没有把它读进噪声底**——`route-a/legacy/attempts/semilocal/no-pearson-closure.md` §4 的表里白纸黑字写着「仅 $2\Omega_2$ 处有 $O(1)$ 谐波（振幅 $0.006$）」，连阶数都对。我是在执行 `00-CORE` §0.5 的**强制清扫**（判否一句话后对全库 grep 关键词）时才撞见的——**这条规则这次直接抓住了一处虚假的新颖性主张**。★ 教训：`UNVER-LIT-ARCHIVE-OMISSIONS` 的形状第三次出现（东西在 `attempts/` 里，不在 `records/audit_thirty/records.jsonl` 里），而我把「索引里没有」当成了「语料里没有」。⟹ 凡要说「新」，必须同时 grep `attempts/`。

13. ⛔ **「$0.670$ 是包络」这个解释也是错的**（初稿 §7.4）。包络确实是 $0.667$–$0.678$，数值上很近；但 α 一轮的三个值跨窗口**稳定**而包络**下降**，解释对不上。改判为：分歧在数据不在拟合设计（三种设计给出相同的 $0.6509$），登记 `theorem_sixty`。★ 本文件第二次「数字对上了就以为机制对上了」——与 §10.6 的旁瓣底同型。

**以下六条由 §14 的对抗性复核查出，全部已就地更正**（更正处带 ⛔／⚠️ 标记）：

6. **把 DFT 的旁瓣底当成了测量值**（原 §7.2／§13）。原文用「乘 $\sqrt n$ 后做 DFT」读出「$\Omega_{p^2}$ 残余 $2.7\times10^{-4}$」「幸存 $2\Omega_p$ 振幅 $0.0218$」。两个数都是**窗口假象**：(a) $2.7\times10^{-4}$ 恰好等于 $2\Omega_p$ 那条线（振幅 $0.0218$）在 $L=400$ 的矩形窗下泄漏到 $f=\Omega_4$ 的量 $\tfrac{0.0218}{L|\sin(\Delta f/2)|}$；换成最小二乘后残余是 $3.5\times10^{-5}$（**相消其实比原文说的好 $8$ 倍**）。(b) $0.0218$ 是把一个 $\asymp n^{-1}$ 的量先乘 $\sqrt n$ 再在 $[300,700)$ 上平均的结果——**幂次读错了**。正确的幂次是 $n^{-1}$（双对数斜率 $-1.012$），因而 $r=2$ 对 $d_n$ 的贡献是 $O(1)$ 而非 $O(\sqrt n)$。**按原文的读法，$r=2$ 会给出一条 $\sqrt n$ 的 $2\Omega_p$ 线，与 §7.1 自相矛盾**；更正后矛盾消失。
7. **「$\Omega_{p^2}$ 的拟合值按 $n^{-2}$ 下降」是我直接写进数值输出文件的一句断言**（`route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run.py` §F 里的硬编码 f-string），**背后没有任何被计算的量**，而且是**假的**（实测双对数斜率 $\approx-1$）。这违反了本语料关于数值输出的基本纪律。已删除，改为「与同设计的伪频率同量级」，并把伪频率列进输出（§J）。
8. **「三窗口残差平坦 ⟹ 余项 $O(1)$」用的是不等长窗口**（$200/300/350$），平坦是窗长假象。改用等长窗口后残差按 $n^{-1/2}$ 衰减（四个素数的斜率 $-0.497,-0.495,-0.491,-0.487$）。结论 $O(1)$ **更强地**成立，但原证据无效。
9. **$r=2$ 的相消只在 $p=2$ 上算过**（脚本里 `p=2` 是硬编码的），而 §8／§13 写得像是一般结论。已补 $p=3$（$N=5000$）。
10. **$\|2\rho_pS\|<1$、CLAIM 2 的指标差一、$\log\det T_{[n,\infty)}$ 的发散、定理 4 证明里把无穷 $R$ 用在截段上、定理 1 漏掉归一化常数、注 1.2 的符号、推论 5.2 的 $\gamma_j$ 定义在 $p\ge3$ 时空洞、§7.2 的切割项漏掉 $j\ge N$**——八处，逐条就地更正。
11. **$j\ge3$ 的幂次是我按 $n^{1-j/2}$ 猜的，不是测的**。实测 $3\Omega_p$ 在 $p=2$ 与 $p=3$ 上给出不同的幂次，故 §7.1 的谱只主张 $j=1,2$，§12.3 的指令相应改写。

## 11. 优先权核查（`91-SOURCES` §E.1 的规矩）

**不新的部分（必须这样说）**：
- **定理 2 是经典的。** $SU(1,1)$ 全纯离散序列 $D^+_k$ 中双曲元的矩阵元是 $\tanh$ 处的 Jacobi 多项式，这是 Bargmann（1947）的公式，见 Vilenkin–Klimyk 的特殊函数与群表示论；本文的 $k=\tfrac14$ 情形在量子光学里就是压缩算子在数态基上的矩阵元 $\langle m|S(r)|n\rangle$（例如 Man'ko 一系的工作，`arXiv:quant-ph/9612008`），也是经典的。本文只是把它**按本语料的归一化写出来并逐项核对**。
- **定理 5 的分析输入是经典的**：Szegő《Orthogonal Polynomials》定理 8.21.8。
- **定理 4 的行列式工具是经典的**：Jacobi 余子式恒等式、Schur 补的商性质、正定算子的有限截段收敛。
- **$\Omega_\gamma=4\arctan\gamma-\pi$ 的算术**：`A-RESONANCE-FREQ-ARITH` 的优先权核查已判定「核心不新」（Gauss／Størmer 的 arctan 算术）。推论 5.2 的 $\gamma_j$ 落在同一框架内，**不主张新**。
- **$\Omega_\gamma=2\operatorname{gd}(\log\gamma)$ 本身是一行恒等式**（$\operatorname{gd}x=2\arctan e^x-\tfrac\pi2$）。它的内容**只在于识别**：这个 $\operatorname{gd}$ 是定理 2(iii) 里 Jacobi 多项式的辐角。

**本文自认为是新的部分（仅限「本语料内未记录」这一弱意义）**：把 $d_n$ 的问题化为 $T_{\mathsf V}(\mathsf G)$ 的**尾截段行列式**（定理 4 ＋ 注 4.1），并由此把选择规则的来源定位到一条行列式恒等式；以及定理 6 的闭式 $C^{(1)}_p$。
⛔ **不新的（一度以为新，已更正，§10.12）**：$2\Omega_p$ 谐波的**存在**与它是 $O(1)$ 阶——B1.3 §4 已记。本文只新增它的幂次定标、$\Omega_{\gamma_2}$ 的归属与 $r=2$ 阶的来源。
⚠️ **「本语料内未记录」这个判据本身在本文件失效过一次**：我只查了 `records/audit_thirty/records.jsonl`，而那条观察住在 `attempts/`。**判定「语料里没有」必须同时 grep `attempts/`。**

**未完成的核查（诚实记账）**：最接近的文献方向是「权乘以振荡因子后的正交多项式递推系数」。检索到的最近一篇 `arXiv:2607.19797`（*Recurrence Coefficients of the Orthogonal Polynomials for Oscillatory Jacobi-type Weight Functions*）研究的是 $[-1,1]$ 上的 $x^c(1-x^2)^{\lambda-1/2}e^{i\zeta x}$：支撑固定、频率固定、权复值，且其结论是递推系数满足的差分方程而非 $n$ 中的振荡律——**与本文现象不同**（本文的支撑随 $n$ 按 $2n$ 增长，故权中的固定频率 $\log p$ 在标度变量里是快振荡）。但我**没有**做过系统的文献检索，也没有查 Deift–Zhou 型工作里是否已有「Freud 型权乘以正的殆周期因子 ⟹ 递推系数 $\sqrt n$ 振荡」的结果。⟹ **本文的「新」只应按语料内部的意义计。登记为 `theorem_fifty_nine`。**

## 12. 不要做的事（给下一个会话）

1. **不要用反向 Cholesky 的有限截段做数值**（§10.3，误差 $N^{-1/2}$）。要 $a_n$ 就用定理 3 的前向 Cholesky ＋ `route-a/legacy/attempts/semilocal/single-prime-resonance--sp-engine.py` 的求积。
2. **不要把权整体折进 $\tilde p_0$**（§10.2 的下溢）。
3. **不要再把 $2\Omega_p$ 当噪声**（§7.1）：给它配 $n^0$。$j\ge3$ 的幂次**未测定**——若要用 $n^{1-j/2}$ 这个（由 $\tfrac{a^\infty_n}{2}\cdot\tfrac1{r!}(\cdot)^r$ 猜出的）幂次律，必须先在两个以上素数上测稳。
3′. **不要用「乘 $n^{\alpha}$ 后做 DFT」读振幅**（§10.6）。矩形窗的旁瓣底是 $\tfrac{A}{L|\sin(\Delta f/2)|}$，会把一条强线伪装成另一条弱线；一律用最小二乘，并在同一设计里插入伪频率标定噪声底。
3″. **不要把结论写进数值输出文件**（§10.7）。输出里只许有被计算的量。
4. **不要试图用 `A-PR-ARCHIMEDEAN` 的离散 WKB 去证定理 5**（`UNVER-DISCRETE-WKB-ERROR` 没证、也不需要）。
5. **不要在 $|\mathsf V_f|\ge2$ 上重复 §7 的拟合**而不先处理 $\Omega_\gamma$ 之间的 $\pi$-有理关系（`A-JACOBI-RESONANCE` 的 2026-09-14 警告）与谐波 $j\Omega_\gamma$——两族会互相污染。
6. **不要把本文当作 B1.4(ii) 的进展**（§9 末）。

## 13. 独立验证清单（可复跑）

| 断言 | 验收 | 结果 |
|---|---|---|
| 定理 2(i) 的闭式 | 与 $s$-侧独立求积对表（mpmath, dps=60） | $\le2.95\times10^{-60}$ |
| 定理 2(iii) 的 Jacobi 形式 | 与 (i) 对表，$k\le3$、$n\le20$ | $\le2.46\times10^{-57}$ |
| 定理 1 的 Bargmann 级数 | 与复合 Gauss–Legendre 求积对表（$19\times19$） | $4.44\times10^{-15}$；奇宇称 $\le9.24\times10^{-16}$ |
| 定理 3 | 与 $80$ 位对照组 $a^{\{2\}}_n$（$n\le218$）对表 | 相对 $\le4.33\times10^{-15}$ |
| $a_n$ 在 $218<n\le999$ 上的精度 | 求积参数细化（$h$、阶数、截断范围各改一项） | 相对变化 $\le1.7\times10^{-15}$（输出 §O） |
| 定理 5 | $n^{3/2}\cdot\vert$误差$\vert$ 是否有界（$n\le8000$，输出 §D；独立复核到 $n=32000$） | 有界，$\in[0.011,0.090]$ |
| 定理 6 | 直接算出的 $r=1$ 项 vs 闭式的振幅与相位 | 比值 $1.00058$（四素数相同，已定位为 $O(n^{-1})$ 窗口效应），相位差 $\le4\times10^{-4}$ |
| §7.1 共振谱 | 等长窗口最小二乘＋三条伪频率；五窗口 | $\Omega_p,2\Omega_p$ 稳定；$\Omega_{p^2},\Omega_{p^3}$ 在伪频率底内 |
| §7.1 余项 | 去掉 $j=1,2$ 后残差的等长窗口双对数斜率 | $-0.497/-0.495/-0.491/-0.487$（$p=2,3,5,7$）⟹ $O(n^{-1/2})$ |
| §7.2 的恒等式 | 自由项 $-$ 切割项 $=\Delta^2\operatorname{Tr}[(QSQ)^2]$ | $3.4\times10^{-13}$（$p=2$）、$1.7\times10^{-13}$（$p=3$） |
| §7.2 的相消 | 最小二乘，$\Omega_{p^2}$：自由／切割／合计 | $p=2$：$1.4546/1.4546/3.5\times10^{-5}$；$p=3$：$1.0449/1.0454/6.2\times10^{-4}$ |
| 自由项振幅的闭式 | $4K_{p^2}\tanh(2\log p)$ vs 实测 | $1.454209$ vs $1.454608$；$1.044365$ vs $1.044906$ |
| §7.2 幸存项的幂次 | 等长窗口双对数斜率 | $-1.012$（$p=2$）、$-1.014$（$p=3$）⟹ 对 $d_n$ 是 $O(1)$ |
| §7.4 包络 vs 振幅 | $\max\vert d_n\vert/\sqrt n$ vs 最小二乘振幅 | $0.6779/0.6669$ vs $0.6518/0.6509$——与 B1.4 §4.2 的 $0.678/0.667/0.660$ 吻合 |

**一次性可复现**：`python3 route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run.py && python3 route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run2.py && python3 route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run3.py`（约 $20$ 分钟；首跑会建 `sp-cache-a{p}.npy`）。⚠️ `route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run.py` 的 §F 判读与 §G 读数**已被 `route-a/legacy/attempts/semilocal/single-prime-resonance--sp-run3.py` 的 §J–§N 取代**（§10.6–10.8），保留只为溯源。

## 14. 复核记录（同日）

**(A) 对抗性复核**（独立代理，指令为「找错，不要夸」）。查出 $19$ 条，其中**实质性 $6$ 条**（本文 §10.6–§10.11 逐条记录并已更正）：DFT 旁瓣底被当作测量值（两处，一处导致 §7.1 与 §7.2 自相矛盾）；硬编码进数值输出的假断言；不等长窗口造成的「平坦」假象；相消只在一个素数上算过；八处公式／指标／归一化的笔误。另 $13$ 条为量化或措辞层面（数值四舍五入方向、记号 $m$ 与 $r$ 混用、$j\ge3$ 幂次未测、$n^{-3/2}$ 的证据形式、CLAIM 5 引用的是包络值等），也已处理。复核同时**独立确认无误**的有：引理 1.1 的全部三条（含 $\mathsf G$ 的符号、$a^2-a^{\dagger2}=2x\partial+1$、Beta 积分在 $a=\tfrac14$ 的取值与 Gauss 侧对到 $20$ 位）；定理 2 的母函数与系数提取（sympy 符号差为 $0$）、Pfaff 步、Jacobi 对称步（$n\le25$）；定理 3 的行列式链**无指标差一**；定理 4 的块逆／Schur 商性质／变分刻画（随机 $9\times9$ 正定矩阵上到 $10^{-12}$）；Szegő 8.21.8 的引用形式（在五组 $(\alpha,\beta)$ 上验到 $n=12800$）；定理 6 的三角与代数（$p\le13$ 到 $12$ 位）；§7.2 的算子恒等式；$N=4000$ 对 $p=2$、$n\le700$ **足够**（$N=6000$ 比较差 $3.4\times10^{-13}$；但 $N=2000$ **不够**）；全部脚本的实现与规范化。

**(B) 独立重算**（第二个代理，禁止复用本文脚本，从零另写）。五条全部 **VERIFIED**：
1. $a^\infty_n=\sqrt{(n+\tfrac12)(n+1)}$ —— 由 $\int e^{i\xi s}dm_\infty\propto(2\cosh\xi)^{-1/2}$ 生成**有理**矩，`Fraction` 算术下 Chebyshev 算法给出 $a_k^2=(k+\tfrac12)(k+1)$ **精确相等**（$k\le38$），对角项恒为 $0$。
2. $a^{\{2\}}_n$ —— 用与本文无关的方法（$\nu_{2j}$ 的闭式 ＋ 修正 Chebyshev／Wheeler 递推）复算，与 $80$ 位对照组在**全部** $n\le218$ 上相对偏差 $\le4.6\times10^{-80}$；第三种方法（梯形 Gram ＋ 前向 Cholesky，float64）与两者在 $n<250$ 上一致到 $3.6\times10^{-15}$。
3. 定理 2(iii) 的闭式 —— Gauss–Hermite 与自适应求积，$\tau=\log2,\log3$，$n\le25$ 到 $3.3\times10^{-49}$，$n=60,100$ 到 $7.4\times10^{-31}$。
4. 定理 5 —— $n\le5000$，$p=2,3,5$：振幅比 $K_p$ 为 $0.9999720$（三个素数相同），相位差 $\le1.9\times10^{-5}$ rad，$n^{3/2}|r_n|$ 在 $n\in[50,5000]$ 上有界平坦。
5. §7.1 的主经验断言 —— 自算 $a^{\{2\}}_n$ 到 $n=1005$（dps $850$ 与 $1000$ 两档一致，dps $700$ 在 $n\approx921$ 崩溃），$[650,1000)$ 上 $\Omega_2$ 振幅 $0.651145$、$2\Omega_2$ 振幅 $0.187533$、$\Omega_4$ 振幅 $4.23\times10^{-5}$（对照频率给 $1.0\times10^{-5}$–$1.3\times10^{-4}$）；加入 $2\Omega_2$ 一对使残差 rms 由 $0.22114$ 降到 $0.17691$，且在 $n^0,n^{\pm1/2},n^1$ 四种幂次里 $n^0$ 最优。

**(C) 复核带来的一条负面经验（值得单独记）**：第二个代理独立地走了一遍「截断 $T$ 再做反向 Cholesky」这条捷径，得到的 $a_n$ 错约 $10\%$ 且收敛极慢——与本文 §10.3 的记录独立吻合。$\cos(\log p\cdot J)$ **不是**有效带状的：它的带半宽随指标按 $\asymp2a_n\log p$ 增长（虽然第 $0$ 行按 $\tanh^j(\log p)$ 衰减）。**任何人再走这条路都会得到看着合理但错误的 $a_n$。**
