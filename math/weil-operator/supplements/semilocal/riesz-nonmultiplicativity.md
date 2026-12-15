---
rev: 10
route: A
area: semilocal
records: [A-DIOPHANTINE-LOWER, A-RIESZ-NONMULT, A-TOEPLITZ-BENIGN, B-SEMILOCAL-THRESHOLD, UNVER-DIOPHANTINE-UPPER]
supersedes: []
outcome: ADVANCE
summary: 权的 Bohr 谱就是格和的权，矩与 Euler 乘积之差来自序不是乘积序：$\Delta_\bullet\not\equiv0\iff r\ge2\iff$ 阿基米德序的正锥不等于乘积锥（`A-RIESZ-NONMULT`）；Diophantine 下界由抽屉原理证出（`A-DIOPHANTINE-LOWER`，上界未证 `UNVER-DIOPHANTINE-UPPER`）；非乘性是良性的：$w_{\mathsf V}$ 的典范分解使 $T_{w_{\mathsf V}}$ 对一切位集可逆，平均运动就是 Chebyshev 函数（`A-TOEPLITZ-BENIGN`）；半局部门槛 $\lambda=\sqrt2$（`B-SEMILOCAL-THRESHOLD`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：Delta_ell 为有序 Hardy 与多圆盘 Hardy 两投影之差的取值；r≥2 非乘性的充要刻画及次指数 Diophantine 下界；良性非乘性、平均运动和奇异符号三类 Toeplitz 障碍的区分 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# `B1.5` · Riesz 投影在 $\Gamma_+$ 上的非乘性：$\Delta_\ell$ 恰是**两个 Hardy 空间之差**，且它**不是** `CC20-GAP-SEMILOCAL` 的那个未证输入

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-DIOPHANTINE-LOWER` `THM`
> - `A-RIESZ-NONMULT` `THM`
> - `A-TOEPLITZ-BENIGN` `THM`
> - `B-SEMILOCAL-THRESHOLD` `THM`
> - `UNVER-DIOPHANTINE-UPPER` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §13 NEXT 第 1 条（「看 `CC20-T6.11` 的余量」）：定理 6.11 的常数不是余量：取 (138) 最小的 $a$（点值 $c=15.397$，界方向 $15.425$，`B-CC20-C-CONSTANT` `NUM`）时引理 6.9 的余量为 $0$，留出余量就要增大 $c$；越过 $\lambda=\sqrt2$ 须直接计算含 $p=2$ 原子的完整二次型，不能由 $c$ 的改进推断。
> - §0 表的 audit_six 行；§0.1 中「AP 分解与平均运动」一条；CLAIM 6 及其下的 (T2) 一行；HYP 的 H5；§6 定理 6 表的 (T2) 行与「只有 (T2)」行；§7.1 定理 8 表的「症状」行：在 $H^2_\succ$ 上「平均运动非零 ⟹ 非 Fredholm」只在 $r\ge2$ 时成立。$\Xi_{\mathsf V}=c\,\chi_{-\mathbf 1}U_+U_-$ 是显式的 Wiener–Hopf 分解，给出 $T_{\Xi_{\mathsf V}}=c\,T_{U_-}T_{\chi_{-\mathbf 1}}T_{U_+}$，其中 $T_{U_\pm}$ 可逆；所以 $T_{\Xi_{\mathsf V}}$ 满射，核由 $\{\mathbf m:0\le\langle\mathbf m\rangle<\vartheta\}$ 标号，对每个 $r\ge1$ 都不可逆。$r=1$ 时 $H^2_\succ\cong H^2(\mathbb T)$，$T_{\Xi_{\{p\}}}$ 是指标 $+1$ 的 Fredholm 算子，核为 $\mathbb C\,u_{p,+}^{-1}$；$r\ge2$ 时核无穷维，非 Fredholm（`A-XI-TOEPLITZ-KERNEL`）。所以 (T2) 的症状应读作「$T_{\Xi_{\mathsf V}}$ 不可逆；$r\ge2$ 时非 Fredholm」，「只有 (T2)」一行的 $\Xi_{\{p\}}$ 是 Fredholm 而不可逆。两种障碍逻辑独立的结论不变。Coburn–Douglas 的定理讲的是半直线上的 Wiener–Hopf 算子，只作归属；H5 中「平均运动 $\ne0$ ⟹ 非 Fredholm（Coburn–Douglas）」不用于本文件的任何结论。

**GOAL** `B1.5`（`04-PROBLEMS.md` B1 拆分表最后一行，状态 `OPEN`，探索性）。

**卡片原话（逐字）**：
> **B1.5** 后置 | $L^{\mathsf V}_\ell$ 的 Diophantine 结构：Riesz 投影 $P_+$ 在稠密频率群 $\Gamma_+$ 上的非乘性 $P_+(fg)\ne P_+(f)P_+(g)$ 恰是 Diophantine 部分；与 B3「有限位 Toeplitz 控制远更复杂」（`CC20-GAP-SEMILOCAL`）是否同一现象 | `OPEN`，探索性 | 把 $\Delta_\ell(\mathsf V)$ 写成 $\prod_p|L_p|^2$ 的正频部分在极点 $s=i(2\ell+\tfrac12)$ 的取值减乘积，看是否就是 Toeplitz 半交换子

**本文做两件事**：(A) 把卡片建议的那个计算做出来并证成定理（它**成立**，而且比卡片说的更干净：缺陷是**两个 Hardy 空间的投影之差**，不必经过半交换子）；(B) **判定**卡片的第二问——与 `CC20-GAP-SEMILOCAL` **不是**同一现象，并给出半局部 Toeplitz 障碍的**三分类**。

**遵守**：`ANTI-DIRECT-RHHARD` · `CvS25-ZETA-WARN` · `RULE-STATUS-PROP`（§9 给非 `THM` 输入清单）· M11（截断 $\ne$ 极限）· M12（先数一数）· M14（秩 $\ge2$：本文正是它的正面研究，**须写清哪一步用 $\sup$、哪一步用 $\mathrm{avg}$**）· M15（**不得**对 $AP$ 乘子用符号演算）。

---

## 0. 待证命题（audit_one–audit_seven）

| 编号 | 命题 | 目标状态 |
|---|---|---|
| **audit_one** 识别 | $L^{\mathsf V}_\ell$ **就是** $w_{\mathsf V}=\prod_p\lvert L_p(\tfrac12-is)\rvert^2$ 的正频部分在 $s=i(2\ell+\tfrac12)$ 的取值（减去常数项）。等价地：Bohr 谱 $\widehat{w_{\mathsf V}}(\log\gamma)=\zeta_{\mathsf V}(1)/\sqrt{a_\gamma b_\gamma}$ | `THM` |
| **audit_two** 缺陷的算子形 | $\Delta_\ell(\mathsf V)=\bigl[P_+(\prod_pP_p)-\prod_pP_+(P_p)\bigr](i(2\ell+\tfrac12))$，且它等于**一个正交投影**作用后取值：$\Delta_\ell=(Q_{\mathsf V}W_{\mathsf V})(z_\ell)$，$Q_{\mathsf V}=P_\succ-P_{\rm prod}$ | `THM` |
| **audit_three** 刻画 | $\Delta_\ell(\mathsf V)=0$ 对某个（等价地对一切）$\ell$ $\iff$ $r=\lvert\mathsf V_f\rvert\le1$ $\iff$ $\Gamma_+\cong\mathbb Z^r$ 上的阿基米德全序**就是**乘积序 | `THM` |
| **audit_four** 定量 | 乘积部分按 $p_{\min}^{-2\ell-1}$ **指数**衰减；$\Delta_\ell\ge e^{-c\sqrt\ell(1+o(1))}$、$c=2\sqrt{2\log p_1\log p_2}$（Dirichlet），**次指数**。故 $\Delta_\ell/L^{\mathsf V}_\ell\to1$，且差是指数小 | `THM`（把 `A-ELL-DECAY` 的启发式下界升为定理） |
| **audit_five** 良性 | 尽管 $P_+$ 不乘，$T_{w_{\mathsf V}}$ 对**每个** $\mathsf V$ 仍可逆：典范 AP 分解 $w_{\mathsf V}=m_{\mathsf V}^{-1}\cdot\overline{m_{\mathsf V}}^{-1}$（反解析 × 解析），$T_{w_{\mathsf V}}^{-1}=T_{\overline{m_{\mathsf V}}}T_{m_{\mathsf V}}$，平均运动为 $0$ | `THM` |
| **audit_six** 分离 | 平均运动 $\kappa(w_{\mathsf V})=0$，而 $\kappa(\Xi_{\mathsf V})=-\vartheta(\mathsf V_f)=-\sum_{p\in\mathsf V_f}\log p$（承 `A-FORBIDDEN-BANDS` 的绕数）。**两个障碍逻辑独立**：一个要 $r\ge2$ 且良性，一个 $r=1$ 就发作且致命 | `THM` |
| **audit_seven** 判定 | 卡片第二问：与 `CC20-GAP-SEMILOCAL` **不是**同一现象。给出三分类 (T1)(T2)(T3)，并指出 B3 面对的是 (T3) | `THM`（分类）＋ `NUM`／`HEUR`（B3 那一侧的定量） |

**反目标（本文不做）**：不证 Weil 正性的任何部分；不碰 $\zeta$ 的零点；不主张 $\Delta_\ell$ 的**上界**（那需要 $\log p_1/\log p_2$ 的无理性测度，登记为 `theorem_sixty_three`）；不修改 `A-MOMENTS-LATTICE`／`A-NO-Q-EXPANSION` 的任何结论（本文是它们的算子层重写）。

## 0.1 可用的方法与工具

1. **有序群上的 Hardy 空间**（Helson–Lowdenslager）。$\Gamma_+\cong\mathbb Z^r$ 离散，其对偶紧群是 $\mathbb T^r$。$\log p_i$ 在 $\mathbb Q$ 上无关（唯一因子分解）⟹ $\mathbf k\mapsto\sum k_i\log p_i$ 给出 $\mathbb Z^r$ 上的**全序**。$P_\succ$ := $L^2(\mathbb T^r)$ 上到 $\overline{\mathrm{span}}\{\chi_{\mathbf k}:\sum k_i\log p_i\ge0\}$ 的**正交投影**——无界性问题不存在，它就是一个正交投影。
2. **Bohr 紧化与几乎周期 Wiener 代数** $APW$：绝对收敛的 Bohr–Fourier 级数；$P_\succ$ 在 $APW$ 上范数 $\le1$（逐项截断）。
3. **Toeplitz 半交换子** $T_{fg}-T_fT_g=P_+M_fP_-M_g$（形式恒等式，任何有序群上都成立），以及乘性规则 $T_fT_g=T_{fg}$ 当 $f$ 反解析**或** $g$ 解析。
4. **AP 分解与平均运动**（Coburn–Douglas；Gohberg–Feldman；Böttcher–Karlovich–Spitkovsky）：$a\in APW$ 有典范分解 $a=a_-a_+$（$a_\pm^{\pm1}\in APW^\pm$）⟹ $T_a$ 可逆；平均运动 $\kappa(a)=\lim_{T\to\infty}\frac{\arg a(T)-\arg a(-T)}{2T}$，$\kappa\ne0$ ⟹ $T_a$ **非 Fredholm**。
5. **Dirichlet 抽屉原理**（audit_four 的下界）。⚠️ **只用抽屉原理，不用 Baker**——Baker 给的是 $\lvert\sum k_i\log p_i\rvert\ge H^{-C}$ 这一侧，对**上界**有用而对下界无用；本文只证下界。
6. **Poisson 核**：$\lvert1-qe^{i\theta}\rvert^{-2}=(1-q^2)^{-1}\sum_{k\in\mathbb Z}q^{\lvert k\rvert}e^{ik\theta}$ ——把 Euler 因子的模平方变成 Bohr 谱。
7. 语料内的现成件：`A-MOMENTS-LATTICE`（格和与 $L^{\mathsf V}_\ell$ 的定义）、`A-THETA-MULTIPLIER`（$\lvert L_{\mathsf V,f}\rvert^{-2}=\lvert m_{\mathsf V}\rvert^2$）、`A-QW-IS-TOEPLITZ`（Weil 二次型的**显式符号含 $\delta_{\pm\log n}$ 原子**，$n\le\lambda^2$）、`B-KI-IS-TOEPLITZ`＋`CC20-audit_five_point_six`（CC20 的区间长度恰是 $\log2$）、`A-FORBIDDEN-BANDS`（绕数 $-1$）。

---

## CLAIM（写于推导之前；终稿判定见 §7–§8）

- **CLAIM 1（audit_one）** 目标 `THM`。$w_{\mathsf V}(s):=\prod_{p\in\mathsf V_f}\lvert L_p(\tfrac12-is)\rvert^2=\lvert m_{\mathsf V}(s)\rvert^{-2}$ 的 Bohr 谱是 $\widehat{w_{\mathsf V}}(\log\gamma)=\zeta_{\mathsf V}(1)(a_\gamma b_\gamma)^{-1/2}$（$\gamma\in\Gamma_+$），故以 $W_{\mathsf V}:=w_{\mathsf V}/\zeta_{\mathsf V}(1)$（Bohr 均值 $1$）记，
  $$1+L^{\mathsf V}_\ell=(P_\succ W_{\mathsf V})\bigl(i(2\ell+\tfrac12)\bigr).$$
- **CLAIM 2（audit_two）** 目标 `THM`。$\Delta_\ell$ 恰是 $P_\succ$ 在诸位之间的**非乘性缺陷**，并且等于**一个正交投影**的取值：$\Delta_\ell=(Q_{\mathsf V}W_{\mathsf V})(z_\ell)$，其中 $Q_{\mathsf V}=P_\succ-P_{\rm prod}$ 投到「Beatty 锥」$\{\mathbf k:\sum k_i\log p_i>0\}\setminus\mathbb Z^r_{\ge0}$，$z_\ell=(p^{-2\ell-1/2})_{p\in\mathsf V_f}\in\mathbb D^r$。⟹ **$\Delta_\ell>0$ 是自动的**（系数与 $z_\ell$ 全正）。
- **CLAIM 3（audit_three）** 目标 `THM`。三等价：$\Delta_\bullet\equiv0$ $\iff$ $r\le1$ $\iff$ 阿基米德序的正锥 $=$ 乘积锥 $\mathbb Z^r_{\ge0}$。等价地：**$P_\succ$ 对独立位的乘性 $\iff$ $H^2_\succ=H^2(\mathbb D^r)$。**
- **CLAIM 4（audit_four）** 目标 `THM`。$\Delta_\ell\ge\exp(-2\sqrt{2\log p_1\log p_2}\sqrt\ell\,(1+o(1)))$；乘积部分 $=\prod_p(1-p^{-2\ell-1})^{-1}-1\le 2p_{\min}^{-2\ell-1}$。⟹ $1-\Delta_\ell/L^{\mathsf V}_\ell\to0$ 快于任何 $e^{-c'\sqrt\ell}$。
- **CLAIM 5（audit_five）** 目标 `THM`。$T_{w_{\mathsf V}}$ 可逆，$T^{-1}_{w_{\mathsf V}}=T_{\overline{m_{\mathsf V}}}T_{m_{\mathsf V}}$。⟹ **非乘性是良性的**：它让「矩不是乘积」，但**不**破坏任何可逆性／Fredholm 性。
- **CLAIM 6（audit_six）** 目标 `THM`。$\kappa(w_{\mathsf V})=0$；$\kappa(\Xi_{\mathsf V})=-\sum_{p\in\mathsf V_f}\log p$。两条障碍的触发阈值不同（$r\ge2$ vs $r\ge1$），后果也不同（良性 vs 非 Fredholm）。
- **CLAIM 7（audit_seven，★ 本文的判定）** 目标 `THM`（分类部分）。半局部 Toeplitz 障碍至少有三类：
  **(T1) 序障碍**（本文的 $\Delta_\ell$；$r\ge2$；良性）· **(T2) 平均运动障碍**（`A-FORBIDDEN-BANDS`；$r\ge1$；非 Fredholm）· **(T3) 奇异符号障碍**（`A-QW-IS-TOEPLITZ` 的 $\delta_{\pm\log n}$ 原子；截断卷积的符号带原子，故扰动**非紧**）。
  **`CC20-GAP-SEMILOCAL` 是 (T3)，不是 (T1)。** ⟹ 卡片第二问**判否**。
- **CLAIM 8（数值）** 目标 `NUM`。复核 `A-MOMENTS-LATTICE` 已登记的份额 $\Delta_\ell/L_\ell$；核验 audit_one 的 Bohr 谱、audit_two 的两种算法一致、audit_four 的下界常数、audit_five 的 $T^{-1}$ 恒等式。

## HYP

- **H1**（`A-MOMENTS-LATTICE` `THM`）$\Gamma_+=\mathbb Q^\times_{\mathsf V,+}\cong\mathbb Z^r$；$L^{\mathsf V}_\ell=\sum_{\gamma\in\Gamma_+,\gamma>1}b_\gamma^{2\ell}a_\gamma^{-2\ell-1}$；Cor B1 的分解 $L^{\mathsf V}_\ell=[\prod_p(1-p^{-2\ell-1})^{-1}-1]+\Delta_\ell(\mathsf V)$，$\Delta_\ell$ 由真分数 $\gamma=a/b$（$b>1$）贡献。
- **H2**（`CCM24-T1-S4` `THM`）$dm_{\mathsf V}=\lvert\prod_vL_v(\tfrac12-is)\rvert^2ds$，$L_p(z)=(1-p^{-z})^{-1}$。
- **H3**（`A-THETA-MULTIPLIER` `THM`）$\lvert L_{\mathsf V,f}(\tfrac12-is)\rvert^{-2}=\lvert m_{\mathsf V}(s)\rvert^2$，$m_{\mathsf V}(s)=\prod_p(1-p^{-1/2-is})$。
- **H4**（唯一因子分解，经典）$\{\log p\}_{p\in\mathsf V_f}$ 在 $\mathbb Q$ 上线性无关；Kronecker–Weyl 等分布。
- **H5**（经典，不重证）Helson–Lowdenslager 的有序群 Hardy 空间；Toeplitz 乘性规则；AP 分解 ⟹ 可逆（Gohberg–Feldman）；平均运动 $\ne0$ ⟹ 非 Fredholm（Coburn–Douglas）。
- **H6**（Dirichlet 抽屉原理，经典）对每个 $Q\in\mathbb N$ 存在 $1\le m\le Q$ 与 $n$ 使 $\lvert m\alpha-n\rvert\le1/Q$。
- **H7**（`A-QW-IS-TOEPLITZ` `THM`）$QW_\lambda$ 的符号 $\kappa(\tau)=2\cosh\tfrac\tau2+\phi(\tau)-\sum_{1<n\le\lambda^2}\frac{\Lambda(n)}{\sqrt n}[\delta_{\tau-\log n}+\delta_{\tau+\log n}]$；`CC20-audit_five_point_six`＋`B-KI-IS-TOEPLITZ`：CC20 做的区间加性长度恰为 $\log2$。

## DEP

| 记录 | 状态 | 用于 |
|---|---|---|
| `A-MOMENTS-LATTICE`、`A-NO-Q-EXPANSION` | `THM` | H1，全文 |
| `CCM24-T1-S4`、`A-THETA-MULTIPLIER` | `THM` | H2、H3 |
| `A-ELL-DECAY` | `NUM` | §4 **被升级的对象**（下界部分），非前提 |
| `A-QW-IS-TOEPLITZ`、`B-KI-IS-TOEPLITZ`、`CC20-audit_five_point_six`、`CC20-P5.5` | `THM` | H7、§7 的 (T3) |
| `CC20-GAP-SEMILOCAL` | `OPEN` | §7 的判定对象（缺口，不是前提） |
| `A-FORBIDDEN-BANDS`、`A-NO-SYMBOL-CALCULUS` | `THM` | §6 的 (T2) |
| `A-INTEGRALITY-ARCHIMEDEAN` | `THM` | §5 的对照（「半局部信息全在标量 $L^{\mathsf V}_\ell$ 里」），非前提 |

**非 `THM` 输入**：audit_one–audit_six 只用 H1–H6（均 `THM` 或经典）。audit_seven 的分类部分只用 H7（`THM`）；audit_seven 中关于 B3 的**定量**读数登记为 `NUM`／`HEUR`。$\Delta_\ell$ 的**上界**未证（`theorem_sixty_three`）。

**§0.5 伪归约自检**：(i) 全文不引用任何关于零点位置的知识——$w_{\mathsf V}$ 只用 Euler 因子的**模**，$\Gamma_+$ 只用唯一因子分解 ✅；(ii) 目标（两个 Hardy 空间投影之差的一个取值）不与任何已知定理等价 ✅。

**脚本与输出**：`route-a/legacy/attempts/semilocal/riesz-nonmultiplicativity--run.py`；输出 `route-a/legacy/attempts/semilocal/riesz-nonmultiplicativity.out.txt`。

---

## 1. 舞台：$\Gamma_+$ 的对偶环面与两个 Hardy 空间

设 $\mathsf V_f=\{p_1,\dots,p_r\}$。由唯一因子分解，$\Gamma_+\cong\mathbb Z^r$（$\mathbf k\mapsto\gamma=\prod p_i^{k_i}$），其对偶紧群是 $\mathbb T^r$，特征 $\chi_{\mathbf k}(\theta)=e^{i\mathbf k\cdot\theta}$。**两个不同的序**：

$$\text{乘积序}\quad \mathbf k\succeq_{\rm prod}0:\iff k_i\ge0\ \forall i;\qquad
\text{阿基米德序}\quad \mathbf k\succeq0:\iff \textstyle\sum_ik_i\log p_i\ge0 .$$

由 H4（$\log p_i$ 在 $\mathbb Q$ 上无关），阿基米德序是**全序**，其正锥 $C_\succ$ **严格包含**乘积锥 $C_{\rm prod}=\mathbb Z^r_{\ge0}$，且 $r\ge2$ 时 $\log\Gamma_+$ 在 $\mathbb R$ 中**稠密**。相应的两个 Hardy 空间
$$H^2_\succ:=\overline{\mathrm{span}}\{\chi_{\mathbf k}:\mathbf k\in C_\succ\}\ \supseteq\ H^2_{\rm prod}=H^2(\mathbb D^r)$$
带正交投影 $P_\succ\ge P_{\rm prod}$（$L^2(\mathbb T^r)$ 上的正交投影，**无任何有界性问题**）。记
$$Q_{\mathsf V}:=P_\succ-P_{\rm prod}\quad(\text{也是正交投影，投到}\ \mathcal C_{\rm B}:=C_\succ\setminus C_{\rm prod},\ \text{「Beatty 锥」}).$$

> ★ **一句话**：$r=1$ 时 $C_\succ=C_{\rm prod}$（$\mathbb Z_{\ge0}$），两个 Hardy 空间重合；$r\ge2$ 时它们**不同**，而 $\mathcal C_{\rm B}$ 正是「分子分母都不平凡、但整体 $>1$」的那些 $\gamma$——即 `A-MOMENTS-LATTICE` Cor B1 里的**真分数**。

**权函数**。由 H2、H3，
$$w_{\mathsf V}(\theta):=\prod_{p\in\mathsf V_f}\bigl|1-p^{-1/2}e^{i\theta_p}\bigr|^{-2}
=\bigl|m_{\mathsf V}\bigr|^{-2},\qquad m_{\mathsf V}=\prod_p\bigl(1-p^{-1/2}e^{-i\theta_p}\bigr),$$
在 $s$-变量下 $\theta_p=s\log p$，它就是 $|L_{\mathsf V,f}(\tfrac12-is)|^2$，即 $dm_{\mathsf V}$ 的有限部分。

---

## 2. audit_one：$L^{\mathsf V}_\ell$ 就是正频部分在 $i(2\ell+\tfrac12)$ 的取值

**定理 1** `THM`
**(i)（Bohr 谱）** $\displaystyle \widehat{w_{\mathsf V}}(\mathbf k)=\zeta_{\mathsf V}(1)\prod_ip_i^{-|k_i|/2}=\frac{\zeta_{\mathsf V}(1)}{\sqrt{a_\gamma b_\gamma}},\qquad \zeta_{\mathsf V}(1)=\prod_p(1-p^{-1})^{-1},$
其中 $\gamma=\prod p_i^{k_i}=a_\gamma/b_\gamma$ 既约。特别地 $w_{\mathsf V}$ 属于 Wiener 代数：$\sum_{\mathbf k}|\widehat{w_{\mathsf V}}(\mathbf k)|=\zeta_{\mathsf V}(1)\prod_p\frac{1+p^{-1/2}}{1-p^{-1/2}}<\infty$。
**(ii)（识别）** 记 $W_{\mathsf V}:=w_{\mathsf V}/\zeta_{\mathsf V}(1)$（Bohr 均值 $1$），$z_\ell:=(p^{-2\ell-1/2})_{p\in\mathsf V_f}\in(0,1)^r$。则
$$\boxed{\ (P_\succ W_{\mathsf V})(z_\ell)=1+L^{\mathsf V}_\ell,\qquad (P_{\rm prod}W_{\mathsf V})(z_\ell)=\prod_{p\in\mathsf V_f}\bigl(1-p^{-2\ell-1}\bigr)^{-1}.\ }$$
这里 $(P f)(z):=\sum_{\mathbf k\in C}\hat f(\mathbf k)z^{\mathbf k}$——即解析延拓到多圆盘（等价地：$s$-变量中延拓到上半平面并取 $s=i(2\ell+\tfrac12)$）。

*证明*
(i) Poisson 核（工具 6）：$|1-qe^{i\theta}|^{-2}=(1-q^2)^{-1}\sum_{k\in\mathbb Z}q^{|k|}e^{ik\theta}$，$q=p^{-1/2}$，$1-q^2=1-p^{-1}$。取积即得；$\prod_ip_i^{-|k_i|/2}=(\prod_{k_i>0}p_i^{k_i}\cdot\prod_{k_i<0}p_i^{-k_i})^{-1/2}=(a_\gamma b_\gamma)^{-1/2}$。绝对收敛由几何级数。
(ii) $z_\ell^{\mathbf k}=\prod_ip_i^{-(2\ell+1/2)k_i}=\gamma^{-(2\ell+1/2)}$。于是
$$(P_\succ W_{\mathsf V})(z_\ell)=\sum_{\gamma\in\Gamma_+,\gamma\ge1}\frac{\gamma^{-(2\ell+1/2)}}{\sqrt{a_\gamma b_\gamma}}
=1+\sum_{\gamma>1}\frac{(b_\gamma/a_\gamma)^{2\ell+1/2}}{(a_\gamma b_\gamma)^{1/2}}
=1+\sum_{\gamma>1}\frac{b_\gamma^{2\ell}}{a_\gamma^{2\ell+1}}=1+L^{\mathsf V}_\ell$$
（H1 的定义）。乘积序那一式：$C_{\rm prod}$ 上 $b_\gamma=1$、$a_\gamma=\gamma=\prod p^{k_i}$，故和式分解为 $\prod_p\sum_{k\ge0}p^{-k(2\ell+1)}$。$\blacksquare$

**数值**（输出 §[A]）：$\widehat{w_{\mathsf V}}(\mathbf k)$ 由环面上的张量求积独立算出，与 $\zeta_{\mathsf V}(1)/\sqrt{ab}$ 差 $\le2\times10^{-15}$（$\mathsf V_f=\{2\},\{2,3\}$，$\mathbf k$ 含混号）。

> ★ **卡片建议的计算，逐字成立**：「把 $\Delta_\ell(\mathsf V)$ 写成 $\prod_p|L_p|^2$ 的正频部分在 $s=i(2\ell+\tfrac12)$ 的取值减乘积」。

---

## 3. audit_two：缺陷是**两个 Hardy 空间的投影之差**

**定理 2** `THM`
$$\boxed{\ \Delta_\ell(\mathsf V)=\Bigl[P_\succ\Bigl(\prod_pP_p\Bigr)-\prod_pP_\succ(P_p)\Bigr](z_\ell)=\bigl(Q_{\mathsf V}W_{\mathsf V}\bigr)(z_\ell)\ }$$
（$P_p$ 为第 $p$ 个 Poisson 核，$W_{\mathsf V}=\prod_pP_p$）。特别地：
**(i)** $\Delta_\ell>0$ 自动成立（$Q_{\mathsf V}W_{\mathsf V}$ 的 Bohr 系数全正，$z_\ell>0$），无须任何估计；
**(ii)** 缺陷可写成 Toeplitz 半交换子：对两个因子 $f,g$，
$$P_\succ(fg)-P_\succ(f)P_\succ(g)=P_\succ(f_+g_-)+P_\succ(f_-g_+),\qquad f_\pm:=P_\pm f,$$
一般 $r$ 由电报式求和给出 $r-1$ 个这样的项；
**(iii)** $\Delta_\ell$ 的每一项 $b^{2\ell}a^{-2\ell-1}$ 就是 $\mathcal C_{\rm B}$ 中一个格点的贡献，$\mathcal C_{\rm B}$ 是 $\mathbb Z^r$ 被无理超平面 $\sum k_i\log p_i=0$ 切出的半空间**减去**第一卦限。

*证明* 由定理 1(ii)，$P_\succ(\prod P_p)(z_\ell)=1+L^{\mathsf V}_\ell$ 而 $\prod_pP_\succ(P_p)(z_\ell)=\prod_p(1-p^{-2\ell-1})^{-1}$（单个位的序就是 $\mathbb Z$ 的自然序，$P_\succ(P_p)=\sum_{k\ge0}q^k\chi_k$），差即 H1 的 $\Delta_\ell$。第二等号：$\prod_pP_\succ(P_p)$ 的 Bohr 谱恰支在 $C_{\rm prod}$ 上且与 $W_{\mathsf V}$ 的系数相同，故 $P_\succ W-\prod P_\succ P_p=(P_\succ-P_{\rm prod})W=Q_{\mathsf V}W$。
(ii)：$P_\succ(f)P_\succ(g)$ 解析，故 $=P_\succ(f_+g_+)$；而 $P_\succ(fg)=P_\succ(f_+g_+)+P_\succ(f_+g_-)+P_\succ(f_-g_+)+P_\succ(f_-g_-)$，末项的频率严格为负，被 $P_\succ$ 杀掉。（这正是 $T_{fg}-T_fT_g=P_+M_fP_-M_g$ 在常函数上的取值。）$\blacksquare$

**数值**（输出 §[B][C]）：两种**互相独立**的枚举——按指数向量 $\mathbf k$ 与按既约光滑对 $(a,b)$——给出的 $\Delta_\ell$ 差 $\le7\times10^{-11}$；乘积部分与闭式 $\prod(1-p^{-2\ell-1})^{-1}-1$ 差 $\le4\times10^{-15}$；份额 $\Delta_\ell/L_\ell$ **逐个复现** `A-MOMENTS-LATTICE` Cor B1 登记的数：

| $\mathsf V_f$ | $\ell=0$ | $1$ | $2$ | $5$ | 登记值 |
|---|---|---|---|---|---|
| $\{2\}$ | $0$ | $0$ | $0$ | $0$ | （$r=1$，无 Diophantine 部分） |
| $\{2,3\}$ | $0.4523$ | $0.7323$ | $0.8770$ | $0.9924$ | $0.45,\,0.73,\,0.88,\,0.99$ ✅ |
| $\{2,3,5\}$ | $0.6795$ | $0.8889$ | $0.9577$ | $0.9982$ | $0.68,\,0.89,\,0.96,\,0.998$ ✅ |

---

## 4. audit_three：非乘性 $\iff$ $r\ge2$ $\iff$ $H^2_\succ\ne H^2(\mathbb D^r)$

**定理 3** `THM` 下列等价：
1. 某个 $\ell\ge0$ 使 $\Delta_\ell(\mathsf V)>0$；
2. 一切 $\ell\ge0$ 使 $\Delta_\ell(\mathsf V)>0$；
3. $r=|\mathsf V_f|\ge2$；
4. $C_\succ\ne C_{\rm prod}$，即阿基米德全序的正锥不是乘积锥；
5. $H^2_\succ\ne H^2(\mathbb D^r)$；
6. $P_\succ$ 在「支在互不相交的素点集上的因子」之间**不乘**：存在 $f,g$ 使 $P_\succ(fg)\ne P_\succ(f)P_\succ(g)$。

*证明* $3\Rightarrow4$：取 $p_1,p_2\in\mathsf V_f$ 与 $j,m\ge1$ 使 $j\log p_1>m\log p_2$（例如 $j=m+1$ 足够大），则 $\mathbf k$ 有混号而 $\gamma>1$。$4\Rightarrow2$：该 $\gamma$ 贡献正项 $b^{2\ell}a^{-2\ell-1}>0$ 于每个 $\ell$。$2\Rightarrow1$ 平凡。$1\Rightarrow3$：$r\le1$ 时 $\gamma>1$ 蕴含 $\gamma=p^k$（$k\ge1$），$b_\gamma=1$，故 $\Delta_\ell=0$。$4\Leftrightarrow5$ 是定义。$4\Rightarrow6$：取 $\gamma_0\in\mathcal C_{\rm B}$，写 $\gamma_0=\gamma_1\gamma_2$ 使 $\gamma_1<1<\gamma_2$ 且二者支在不相交的素点集上，令 $f=\chi_{\gamma_1},g=\chi_{\gamma_2}$：$P_\succ(fg)=\chi_{\gamma_0}\ne0$ 而 $P_\succ(f)P_\succ(g)=0$。$6\Rightarrow4$：若 $C_\succ=C_{\rm prod}$ 则 $P_\succ$ 在独立变量上张量分解，乘性成立。$\blacksquare$

> ★★ **B1.5 问题的答案（正面部分）**：**「测度是 Euler 乘积，矩不是」（`A-MOMENTS-LATTICE`）在算子层就是「$w_{\mathsf V}$ 是乘积，但它的 Hardy 投影不是」**；而后者的**全部**原因是 $\Gamma_+\cong\mathbb Z^r$ 上**阿基米德序不是乘积序**。没有别的原因。

---

## 5. audit_four：定量——乘积部分指数衰减，Diophantine 部分只次指数衰减

**定理 4** `THM` 设 $r\ge2$，$p_1,p_2\in\mathsf V_f$，$p_{\min}=\min\mathsf V_f$。则
$$\text{(i)}\quad 0<\prod_p(1-p^{-2\ell-1})^{-1}-1\le \frac{2r}{p_{\min}^{2\ell+1}}\quad(\ell\ge1);\qquad
\text{(ii)}\quad \Delta_\ell(\mathsf V)\ \ge\ \exp\Bigl(-2\sqrt{2\log p_1\log p_2}\ \sqrt\ell\ \bigl(1+o(1)\bigr)\Bigr).$$
因此
$$\text{(iii)}\qquad \frac{\Delta_\ell(\mathsf V)}{L^{\mathsf V}_\ell}\longrightarrow1,\qquad 1-\frac{\Delta_\ell}{L_\ell}\le \frac{2r\,p_{\min}^{-2\ell-1}}{\Delta_\ell}\ \xrightarrow[\ \ell\to\infty\ ]{}\ 0\ \text{（快于任何 }e^{-c\sqrt\ell}\text{）}.$$

*证明*
(i) $\prod(1+x_p)-1\le e^{\sum x_p}-1\le2\sum x_p$ 当 $\sum x_p\le1$；这里 $x_p=\frac{p^{-2\ell-1}}{1-p^{-2\ell-1}}\le2p^{-2\ell-1}$。
(ii) 只需一项。置 $\alpha=\log p_1/\log p_2$。由 Dirichlet（H6），对每个 $Q$ 存在 $1\le m\le Q$ 与 $n\ge0$ 使 $|m\alpha-n|\le1/Q$，故
$$\bigl|\,m\log p_1-n\log p_2\,\bigr|\le\frac{\log p_2}{Q}.$$
（$\alpha$ 无理 ⟹ 不等号严格，且 $n\ge1$ 当 $Q$ 大。）设 $m\log p_1>n\log p_2$（否则交换 $p_1,p_2$ 的角色，常数同形）。取 $\gamma=p_1^m/p_2^n\in\mathcal C_{\rm B}$，则 $a_\gamma=p_1^m$、$\log\gamma\le\log p_2/Q$，而 $m\le Q$，于是
$$\Delta_\ell\ \ge\ \frac{b^{2\ell}}{a^{2\ell+1}}=\frac{\gamma^{-2\ell}}{a}\ \ge\ p_1^{-Q}\exp\Bigl(-\frac{2\ell\log p_2}{Q}\Bigr)=\exp\Bigl(-Q\log p_1-\frac{2\ell\log p_2}{Q}\Bigr).$$
取 $Q=\lceil\sqrt{2\ell\log p_2/\log p_1}\rceil$ 使指数最优，得 $\ge\exp(-2\sqrt{2\ell\log p_1\log p_2}-\log p_1)$。$\blacksquare$

**⟹ 这把 `A-ELL-DECAY` 的「启发式」下界升为定理。** 该记录原文只写「Heuristic: $L_\ell\ge\max_\gamma a_\gamma^{-1}\gamma^{-2\ell}$ 且 $\gamma=p_1^m/p_2^n$ 有 $\log\gamma\approx c/m$」——**缺的正是「这样的 $(m,n)$ 存在且 $m$ 可取到 $\asymp\sqrt\ell$」，而这恰是 Dirichlet 抽屉原理。**

**数值**（输出 §[D]，$\mathsf V_f=\{2,3\}$，常数 $c=2\sqrt{2\log2\log3}=2.4682$）：

| $\ell$ | $1$ | $5$ | $20$ | $80$ | $160$ |
|---|---|---|---|---|---|
| $\Delta_\ell$ | $5.11\times10^{-1}$ | $6.42\times10^{-2}$ | $1.56\times10^{-3}$ | $1.16\times10^{-6}$ | $2.48\times10^{-8}$ |
| 最佳单项 | $1.48\times10^{-1}$ | $3.42\times10^{-2}$ | $9.99\times10^{-4}$ | $9.34\times10^{-7}$ | $2.46\times10^{-8}$ |
| 下界 $e^{-c\sqrt\ell}$ | $8.47\times10^{-2}$ | $4.01\times10^{-3}$ | $1.61\times10^{-5}$ | $2.58\times10^{-10}$ | $2.76\times10^{-14}$ |
| $\log\Delta_\ell/\sqrt\ell$ | $-0.671$ | $-1.228$ | $-1.446$ | $-1.528$ | $-1.384$ |

三点读数：(a) 下界成立且有余量；(b) 实测 $\log\Delta_\ell/\sqrt\ell\in[-1.53,-1.23]$（$\ell\ge5$），与 `A-ELL-DECAY` 登记的 $[-1.5,-1.2]$ 一致 ✅；(c) $\ell$ 大时 **$\Delta_\ell$ 与最佳单项几乎相等**（$\ell=160$ 时比值 $1.009$）——Diophantine 部分是**一项主导**的，主导项由 $\log3/\log2$ 的连分数最佳逼近给出；$\ell=160$ 处 $\log\Delta_\ell/\sqrt\ell$ 回升正是连分数逼近的跳跃（M14 的正面写照，**不是数值误差**）。
⚠️ **上界未证**：需要 $\log p_1/\log p_2$ 的无理性测度型下界（Baker 只给 $|\,m\log p_1-n\log p_2|\gg H^{-C}$，代进去只得多项式上界）。登记 `theorem_sixty_three`。

---

## 6. audit_five＋audit_six：非乘性是**良性**的；与平均运动障碍**互相独立**

**定理 5（良性）** `THM` 对每个有限 $\mathsf V$：
$$w_{\mathsf V}=m_{\mathsf V}^{-1}\cdot\overline{m_{\mathsf V}}^{-1},\qquad m_{\mathsf V}^{-1}\in APW^-,\ \overline{m_{\mathsf V}}^{-1}\in APW^+,\ \text{二者在各自半代数中可逆},$$
即 $w_{\mathsf V}$ 有**典范 AP 分解**（平均运动 $0$）。因此 $T_{w_{\mathsf V}}$ 在 $H^2_\succ$ 上可逆，且
$$\boxed{\ T_{w_{\mathsf V}}^{-1}=T_{\overline{m_{\mathsf V}}}\,T_{m_{\mathsf V}}\ }$$

*证明* $m_{\mathsf V}=\prod_p(1-p^{-1/2}\chi_{p}^{-1})$ 的频率支在 $\{0,-1\}^r$，故反解析；$m_{\mathsf V}^{-1}=\prod_p\sum_{k\ge0}p^{-k/2}\chi_p^{-k}$ 绝对收敛（$\sum_kp^{-k/2}<\infty$），仍反解析。共轭给解析的一对。由乘性规则（工具 3）：$f$ 反解析 $\Rightarrow T_fT_g=T_{fg}$，故 $T_{m^{-1}}T_{\bar m^{-1}}=T_{w}$；$g$ 解析 $\Rightarrow T_fT_g=T_{fg}$，故 $T_{\bar m^{-1}}T_{\bar m}=T_{\bar m}T_{\bar m^{-1}}=I$，同理 $T_{m^{-1}}T_m=T_mT_{m^{-1}}=I$。两式合起来给逆。$\blacksquare$

**数值**（输出 §[E]）：在阿基米德序的截断锥上（$|k_i|\le K$）直接建矩阵，$\max|T_wT_{\overline m}T_m-I|$ 在内部块上为 $1.2\times10^{-16}$（$\{2\}$）、$3.1\times10^{-16}$（$\{2,3\}$）、$6.7\times10^{-16}$（$\{2,3,5\}$）。**机器精度。**

**定理 6（分离）** `THM`
**(i)** $\kappa(w_{\mathsf V})=0$ 对一切 $\mathsf V$（$w_{\mathsf V}>0$ 实值，辐角恒为 $0$）。
**(ii)** $\displaystyle \kappa(\Xi_{\mathsf V})=-\sum_{p\in\mathsf V_f}\log p=-\vartheta(\mathsf V_f)$，其中 $\Xi_{\mathsf V}=\psi_{\mathsf V}(s+2i)/\psi_{\mathsf V}(s)$ 是 `A-ANTICOMM-DIAGONAL` 的乘子。
**(iii)** 故两条障碍**逻辑独立**：

| | 触发阈值 | 症状 | 例 |
|---|---|---|---|
| **(T1) 序障碍**（本文） | $r\ge2$ | $P_\succ$ 不乘；矩不是 Euler 乘积 | $\Delta_\ell>0$ |
| **(T2) 平均运动障碍** | $r\ge1$ | $T_a$ **非 Fredholm** | $\kappa(\Xi_{\mathsf V})\ne0$ |
| 二者同时缺席 | — | — | $w_{\mathsf V}$ 于 $r=1$ |
| 只有 (T1) | $r\ge2$ | $T_{w_{\mathsf V}}$ **仍可逆**（定理 5） | $w_{\mathsf V}$ 于 $r\ge2$ |
| 只有 (T2) | $r=1$ | 非 Fredholm | $\Xi_{\{p\}}$ |

*证明* (ii)：由 `A-FORBIDDEN-BANDS`(i)，$\Xi_p$ 作为 $\theta_p=s\log p$ 的函数绕数 $-1$，即 $\arg\Xi_p$ 在一个周期 $2\pi/\log p$ 上减少 $2\pi$，故 $\frac{d}{ds}\arg\Xi_p$ 的平均是 $-\log p$；对 $p$ 求和（辐角可加）。(i) 平凡。(iii) 由表中的例子。$\blacksquare$

**数值**（输出 §[F]）：$\kappa(\Xi_{\mathsf V})$ 由 $\arg$ 的展开在 $s\in[-4000,4000]$ 上直接测得 $-0.693470/-1.098744/-1.792214/-3.401547$，对 $-\vartheta$ 的 $-0.693147/-1.098612/-1.791759/-3.401197$，差 $\le4.5\times10^{-4}$（有限 $T$ 的余项）✅。

> ★ **一句话**：$\kappa(\Xi_{\mathsf V})=-\vartheta(\mathsf V_f)$——**平均运动就是 Chebyshev 函数**。$\mathsf V\to$ 全体素点时它按 $\vartheta(x)\sim x$ 发散（PNT），这是 M11 在 Toeplitz 语言里的又一次出现。

---

## 7. audit_seven：与 `CC20-GAP-SEMILOCAL` 是不是同一现象？——**不是**

先把 B3 那一侧的对象写准。

**定理 7（(T3) 的精确形状）** `THM`
由 H7（`A-QW-IS-TOEPLITZ`），$QW_\lambda$ 在加性图像里是 $[-a,a]$（$a=\log\lambda$）上的**截断卷积**，符号
$$\kappa(\tau)=\underbrace{2\cosh\tfrac\tau2+\phi(\tau)}_{\text{阿基米德，光滑}}\;-\;\underbrace{\sum_{1<n\le\lambda^{2}}\frac{\Lambda(n)}{\sqrt n}\bigl[\delta_{\tau-\log n}+\delta_{\tau+\log n}\bigr]}_{\text{有限位，\textbf{原子}}} .$$
于是：
**(i)（原子＝截断平移）** 对应的算子是 $\;-\sum_{1<n\le\lambda^2}\frac{\Lambda(n)}{\sqrt n}\bigl(S_{\log n}+S_{\log n}^{*}\bigr)$，其中 $(S_\tau g)(x)=g(x-\tau)\mathbf 1_{[-a+\tau,a]}(x)$ 是 $L^2([-a,a])$ 上的部分等距：$\|S_\tau\|=1$，$S_\tau^*S_\tau=P_{[-a,a-\tau]}$ 是**无穷秩**投影，故 $S_\tau$ **不紧**。⟹ **只要有一个素数原子落进区间内部，CC20 的「$\mathrm{Id}-$紧」结构就被一个非紧扰动打破。**
**(ii)（CC20 恰好停在门槛上）** CC20 用的区间加性长度恰为 $\log2$（`CC20-audit_five_point_six`＋`B-KI-IS-TOEPLITZ`），即 $a=\tfrac12\log2$、$\lambda=\sqrt2$、$2a=\log2$。此时唯一可能的原子 $n=2$ 坐在 $\tau=\pm2a$，即正方形 $[-a,a]^2$ 的**角点**，零测集 ⟹ 对 $g\in L^2$ 贡献为 $0$。
  ⟹ **在 CC20 的区间上，完整的 Weil 二次型与只含阿基米德项的那个逐字相等**；且 $\lambda=\sqrt2$ 是使之成立的**最大**值。
  ⟹ **`CC20-GAP-SEMILOCAL` 的精确内容是「把 $\lambda$ 推过 $\sqrt2$」**——不是「把某个已有的论证搬到别的位上」，而是「第一次让一个非紧算子进场」。
**(iii)（尺度）** 由 PNT，$\sum_{n\le x}\Lambda(n)n^{-1/2}\sim2\sqrt x$，故奇异部分的总质量 $2\sum_{1<n\le\lambda^2}\frac{\Lambda(n)}{\sqrt n}\sim4\lambda$；而光滑部分的质量 $\int_{|\tau|\le2a}2\cosh\tfrac\tau2\,d\tau=4(\lambda-\lambda^{-1})\sim4\lambda$。**同阶**——这正是显式公式的精细平衡，任何「把素数项当小扰动」的路线先验地不可行。（此条是质量比较，不是算子范数比较，登记为 `HEUR`。）

*证明* (i) $S_\tau$ 的初始空间与终空间都是无穷维；紧算子的 $S^*S$ 不能是无穷秩投影。(ii) 见上文的零测计算。(iii) 分部求和。$\blacksquare$

### 7.1 判定

**定理 8（分类与判定）** `THM`（分类部分）

| | **(T1) 序障碍** | **(T2) 平均运动障碍** | **(T3) 奇异符号障碍** |
|---|---|---|---|
| 出处 | 本文（B1.5） | `A-FORBIDDEN-BANDS` | `A-QW-IS-TOEPLITZ`＋定理 7 |
| 舞台 | Bohr 紧化 $\mathbb T^r$ 上的 $H^2_\succ$（**无穷**区间、AP Toeplitz） | 同上 | $L^2([-a,a])$（**有限**区间、截断卷积） |
| 触发 | $r\ge2$ | $r\ge1$ | $\lambda>\sqrt2$（**一个**素数就够） |
| 症状 | $P_\succ$ 不乘；矩不是 Euler 乘积 | $T_a$ 非 Fredholm；禁带 | 非紧扰动；「$\mathrm{Id}-$紧」失效 |
| 严重性 | **良性**（$T_{w_{\mathsf V}}$ 仍可逆，定理 5） | 致命 | 致命 |
| 共同根源 | 频率群 $\log\Gamma_+$ 进入符号代数 | 同 | 同 |

⟹ **卡片第二问判否：(T1) 与 `CC20-GAP-SEMILOCAL` 不是同一现象。** 三条理由，任一条即足：
1. **触发阈值不同**：(T1) 要 $r\ge2$；(T3) 一个素数（$\lambda>\sqrt2$）就发作。
2. **算子类不同**：(T1) 是无穷区间上的 AP Toeplitz（Bohr 紧化）；(T3) 是有限区间上的截断卷积（Wiener–Hopf）。二者的 Fredholm 理论不同，前者归 AP 分解／平均运动，后者归奇异符号与有限秩／紧性。
3. **严重性不同**：(T1) 良性（定理 5 给出显式逆）；(T3) 致命（破坏 CC20 全部论证赖以成立的紧性）。

⚠️ **可以保留的联系**（不得升格为「同一现象」）：三者的**共同根源**都是「有限位把频率群 $\log\Gamma_+$ 塞进符号」。这是一条有用的**排查顺序**，不是一条等价。

---

## 8. 结论与本文件的净收益

1. **卡片第一问：成立，且比预想的干净。** $\Delta_\ell$ 不必经过半交换子——它就是**两个 Hardy 空间的正交投影之差**作用在 Poisson 核乘积上、在 $z_\ell=(p^{-2\ell-1/2})_p$ 的取值（定理 2）。「测度是乘积、矩不是」的算子层原因**唯一**：$\mathbb Z^r$ 上阿基米德全序的正锥不是乘积锥（定理 3）。
2. **卡片第二问：判否。** (T1)$\ne$(T3)（定理 8）。
3. **副产品一（对 B1）**：`A-ELL-DECAY` 的次指数下界由 Dirichlet 抽屉原理**升为定理**（定理 4）；并查明 $\ell$ 大时 $\Delta_\ell$ 由**单个**最佳连分数逼近项主导。
4. **副产品二（对 B1／B3）**：非乘性是**良性**的——$T_{w_{\mathsf V}}$ 对一切 $\mathsf V$ 可逆，$T^{-1}=T_{\overline{m_{\mathsf V}}}T_{m_{\mathsf V}}$（定理 5）。**任何把 B1 的 Diophantine 条件说成「Toeplitz 不可逆」的读法都是错的。**
5. **副产品三（对 B3，★ 最有用的一条）**：`CC20-GAP-SEMILOCAL` 有了**精确内容与门槛**：$\lambda=\sqrt2$ 是素数原子够不着的最大区间；缺口就是「推过 $\sqrt2$」，而推过去的第一步就要处理一个**非紧**的截断平移 $S_{\log2}+S^*_{\log2}$（定理 7）。这把一个定性的「远为复杂」变成了一个**有门槛、有第一步、可立即动手**的问题。
6. **副产品四**：$\kappa(\Xi_{\mathsf V})=-\vartheta(\mathsf V_f)$——平均运动就是 Chebyshev 函数（定理 6）。

---

## 9. 六项一致性检查与状态传播

| 检查 | 结论 |
|---|---|
| **C-1 退化** | $r=0$（纯阿基米德）：$w=1$、$\Delta\equiv0$、$T_w=I$、无原子 ✅ 三条障碍同时消失 |
| **C-2 数量** | 份额 $\Delta_\ell/L_\ell$ 逐个复现 `A-MOMENTS-LATTICE` 的登记值（§3 表）✅；$\Delta_\ell$ 的衰减率与 `A-ELL-DECAY` 的登记区间一致 ✅ |
| **C-3 非空** | 定理 3 给出六等价，排除了「非乘性是平凡/空洞」的读法；定理 5 排除了「非乘性就是不可逆」的过强读法 ✅ |
| **C-4 非循环** | 全文只用 Euler 因子的**模**与唯一因子分解，不引用零点 ✅ |
| **C-5 位无关** | ⛔ 三条障碍**都**位依赖，且 $\mathsf V\to$ 全体素点时都发散（$\beta_{\mathsf V}$、$\vartheta(\mathsf V_f)$、$\sum\Lambda(n)n^{-1/2}$）。**本文不主张任何位无关性** |
| **C-6 已知不容** | 与 `A-MOMENTS-LATTICE`、`A-NO-Q-EXPANSION`、`A-INTEGRALITY-ARCHIMEDEAN`、`A-QW-IS-TOEPLITZ`、`A-FORBIDDEN-BANDS` 全部相容；本文**不改动**其中任何一条的结论 ✅ |

**`RULE-STATUS-PROP`（非 `THM` 输入清单）**

| 结论 | 状态 | 非 `THM` 输入 |
|---|---|---|
| 定理 1、2、3、5、6、7(i)(ii)、8（分类） | `THM` | 无（只用 H1–H7 与经典事实） |
| 定理 4（下界与 (iii)） | `THM` | 无（Dirichlet 是经典） |
| 定理 7(iii)（质量同阶） | `HEUR` | 质量比较不是算子范数比较 |
| $\Delta_\ell$ 的**上界** | 未证 | `UNVER-DIOPHANTINE-UPPER`（需无理性测度） |
| §3、§5、§6 的数值表 | `NUM` | 截断（M11）；但每一条都有独立的第二算法或闭式对照 |

⚠️ **不得由本文推出**：$\Delta_\ell$ 的上界；`CC20-GAP-SEMILOCAL` 可解或不可解；(T3) 一定致命到无法绕过（只证了「非紧」，没证「无解」）。

## 10. 合规

- `ANTI-DIRECT-RHHARD`：全文判定的是语料自己的一条**结构问题**，不触及零点位置。
- `CvS25-ZETA-WARN`：不出现零点、不做谱–零点对应。
- M11：$\mathsf V\to$ 全体素点的极限一律不取；三条发散量都标明了。
- M12（先数一数）：§3 的份额表、§5 的下界表、§6 的平均运动表都是「先数一数」。
- **M14 的正面使用**：本文第一次把 M14 当作**研究对象**而非失效模式。判别用的是 M14 自己的失效条件——**问所求的是 $\sup$ 还是 $\mathrm{avg}$**：定理 4 的下界只要**一个**好的逼近（$\exists$ 型，Dirichlet 就够）；上界要**对一切** $\gamma$ 同时控制（$\sup$ 型，对应尚未证明的 `UNVER-DIOPHANTINE-UPPER`）。**这正是 M14 判别法的又一次生效。**
- M15：全文不对任何 $AP$ 乘子使用符号演算；用的是**精确的** Bohr 级数与正交投影。
- §0.5 两条自检：均过（见 DEP 末）。

## 11. 本文**不**说什么

1. **不**说 B1.5 结清了 B3 的未证输入——恰恰相反，本文**把两者分开**，并指出 B3 的第一步是别的东西。
2. **不**说 $\Delta_\ell$ 的衰减率已完全确定（只有下界是定理）。
3. **不**说 $T_{w_{\mathsf V}}$ 的可逆性对 Weil 正性有任何直接帮助——$w_{\mathsf V}$ 是**谱权**，不是 Weil 二次型的符号；两者是不同的 Toeplitz 问题（这正是 §7 的要点）。
4. **不**改动 `A-ELL-DECAY` 的 `NUM` 状态本身——新增一条 `THM` 记录承载下界，原记录保留并加指针。
5. **不**主张「三分类」是穷尽的；只主张 (T1)$\ne$(T3)。

---

## 12. 索引与卡片变更

**新增记录（4 条）**

| id | 状态 | 内容 |
|---|---|---|
| `A-RIESZ-NONMULT` | `THM` | 定理 1–3：$1+L^{\mathsf V}_\ell=(P_\succ W_{\mathsf V})(z_\ell)$；$\Delta_\ell=(Q_{\mathsf V}W_{\mathsf V})(z_\ell)$，$Q_{\mathsf V}=P_\succ-P_{\rm prod}$；六等价（非乘性 $\iff r\ge2\iff H^2_\succ\ne H^2(\mathbb D^r)$） |
| `A-DIOPHANTINE-LOWER` | `THM` | 定理 4：$\Delta_\ell\ge e^{-2\sqrt{2\log p_1\log p_2}\sqrt\ell(1+o(1))}$（Dirichlet），乘积部分 $\le2rp_{\min}^{-2\ell-1}$，故 $\Delta_\ell/L_\ell\to1$；升级 `A-ELL-DECAY` 的启发式下界 |
| `A-TOEPLITZ-BENIGN` | `THM` | 定理 5–6：$w_{\mathsf V}=m^{-1}\overline m^{-1}$ 典范 AP 分解，$T_{w_{\mathsf V}}^{-1}=T_{\overline m}T_m$；$\kappa(w_{\mathsf V})=0$ 而 $\kappa(\Xi_{\mathsf V})=-\vartheta(\mathsf V_f)$；两障碍独立 |
| `B-SEMILOCAL-THRESHOLD` | `THM` | 定理 7–8：$\lambda=\sqrt2$ 是素数原子够不着的最大区间（CC20 恰停在门槛上）；推过去的第一步是非紧的 $S_{\log2}+S^*_{\log2}$；(T1)/(T2)/(T3) 三分类，`CC20-GAP-SEMILOCAL` 是 (T3) |

**改 note（3 条）**：`A-ELL-DECAY`（下界已升为 `THM`，并指出 B1.5 的猜想已判定）、`A-MOMENTS-LATTICE`（Cor B1 的算子层解释）、`CC20-GAP-SEMILOCAL`（精确门槛 $\lambda=\sqrt2$）。

**卡片**：B1.5 行改为**已完成**并写结论；B3 卡片加门槛与第一步；优先矩阵 B3 行改写。

**未决**：`UNVER-DIOPHANTINE-UPPER`（$\Delta_\ell$ 的上界，需 $\log p_1/\log p_2$ 的无理性测度）。

---

