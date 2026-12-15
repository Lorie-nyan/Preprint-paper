---
rev: 10
route: A
area: semilocal
records: [A-ADELIC-HEUN-CANDIDATE, A-CANDIDATE-NONLOCAL, A-CANDIDATE-SPECTRUM, A-HEUN-FORM-ARCH, UNVER-LIT-CCM24-T1IV]
supersedes: []
outcome: ADVANCE
summary: 第二个半局部 prolate 候选：$\varpi(k)=\pi(X+Y)$ 且 $\mathsf G^2=2\pi^2\{X,Y\}+\tfrac34$，故 $W_\lambda$ 是 $(X,Y)=(M_{x^2},FXF^{-1})$ 的代数 Heun 算子，系数由「与 $P_\lambda$ 交换」的边界判据唯一逼出（`A-HEUN-FORM-ARCH`；这一段对文献不新，Grünbaum–Vinet–Zhedanov）；adele 版把 $X$ 换成 $\lvert x\rvert^{2}_{\mathsf V}$ 得半局部候选（`A-ADELIC-HEUN-CANDIDATE`），下降与谱分析见 `A-CANDIDATE-SPECTRUM`；候选非局部（`A-CANDIDATE-NONLOCAL`），由强形式判否。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：由乘积公式下降的 X_V、Y_V 及有限位散射相位；代数 Heun 系数的边界消没唯一性；不确定性算子紧预解与显式 Euler 乘积双侧谱界；强 Sonin 非局部障碍与弱形式的准确辖域 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# `B2` · 第二候选的构造：$W_\lambda$ 是 $(X,Y)$ 的代数 Heun 算子，而 $(X,Y)$ 因乘积公式而半局部化

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-ADELIC-HEUN-CANDIDATE` `THM`
> - `A-CANDIDATE-NONLOCAL` `THM`
> - `A-CANDIDATE-SPECTRUM` `THM`
> - `A-HEUN-FORM-ARCH` `THM`
> - `UNVER-LIT-CCM24-T1IV` `CLOSED`，由 `CCM24-T1-S4` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - H4 与 §8.4 的定理 3 一行：H4 已按 CCM24 arXiv v2 核过：(iv) 不含额外的相位或归一化因子；(iii) 应读作 $V_{\mathsf V}(\xi_{\mathsf V})=1$（典范形），$U_{\mathsf V}(\xi_{\mathsf V})=\Lambda_{\mathsf V}$ 至多差一个正常数（命题 4.2(i) 的证明），这个常数在 $\Theta_{\mathsf V}$、$\rho_{\mathsf V}$、$\psi_{\mathsf V}$ 中相消。§8.4 对定理 3 写的「未找到先例」与 CCM24 注记 4.2(ii) 相抵触：该注记已把 $\lvert x\rvert_S^{2}$ 的乘法与其 Fourier 共轭之和作为半局部 Hermite 算子的另一猜测提出，$\lvert\cdot\rvert_S$ 的 $\Gamma$-不变性见其式 (40) 后的说明。起点对象不是新的；本文件的新内容是 Heun 形式、舞台形式与谱分析（`A-ADELIC-HEUN-CANDIDATE` 的 note）。核验记录：`sources/audit_thirty/literature-ledger/ccm24.md`。
> - §10 合规声明的首项：「依赖链上非 `THM` 输入为空」与 H4 的「本文承重的正是 (iv)」及 §12 的登记互相矛盾：本文件依据的 CCM24 定理 1(iv) 转录在文中未经一手核对，而定理 4 及以后各条都以它为前提（`A-ADELIC-HEUN-CANDIDATE`、`A-CANDIDATE-SPECTRUM`、`A-CANDIDATE-NONLOCAL`，以及 `route-a/legacy/attempts/semilocal/forbidden-bands-refuted.md` 的 `A-ANTICOMM-DIAGONAL`、`A-FORBIDDEN-BANDS`、`A-NO-SYMBOL-CALCULUS`）。该转录的直读核验记在 `UNVER-LIT-CCM24-T1IV`（`CLOSED`，结清者 `CCM24-T1-S4`），这六条记录的 hyp 都点名 `CCM24-T1-S4`。
> - 头部「遵守」行、CLAIM 1、CLAIM 8、H8、DEP 表与 §0.5 自检中的节号：§1.4 应为 §2.2（绕开 `A-WEILREP-ONLY-POLY-G` 的方式）；§2.3 应为 §1.2（边界判据，定理 2）；§9.3 应为 §8.4（优先权核查）。§2.2 引用框中的 §5.3(1) 指 `route-a/legacy/attempts/semilocal/weil-representation-refuted.md` §5.3 的 (1)。
> - 定理 7(ii)(iii)：这两项是数值，单列为 `A-CANDIDATE-SPECTRUM-NUM` `NUM`；`A-CANDIDATE-SPECTRUM` 只含定理 6 与定理 7(i)。(iii) 中 $\{2,3,5\}$ 的 $\approx0.52$ 不是外推值：输出 [G] 段没有 $\{2,3,5\}$，它是 [B] 段 $n_{\max}=110$ 的 Rayleigh–Ritz 上界 $0.5258$。
> - CLAIM 8 与 DEP 表中关于 `A-ANSATZ-LOCALITY-GENERAL` 命题 C「预言」的说法、§7.3 判定后的框注（首句「印证 `A-ANSATZ-LOCALITY-GENERAL` 命题 C 的预言」与 $\gamma_k$ 衰减率一行），以及 §12 索引改动表中 `A-ANSATZ-LOCALITY-GENERAL` 一行：(1) 本候选不属命题 C 的形状 $-\mathsf G^2+\lambda^2X$：$\mathcal W_{\lambda,\mathsf V}=V_{\mathsf V}(\mathsf G)+4\pi^2\lambda^2T_{\mathsf V}$（`A-ANTICOMM-DIAGONAL` (iii)），有限位改的是 $-\mathsf G^2$ 那一项，而且 $\mathsf G$-侧项本身非局部，命题 C 不适用；定理 10 是 Heun 形式下的类比，由推论 2.2 独立证得，不是命题 C 预言的实例；CLAIM 8 与 DEP 表所说的「预言」同样不成立。这一形状已知的实例只有 CCM24 自己的 $W_{\lambda,\mathsf V}$。(2) 由 $c_{-1}=-q$、$c_m=(1-q^2)q^m$ 直接求和，$\gamma_{-j}=C_pq^{j}$，$\gamma_j=C_p(q/p^2)^j=C_pp^{-5j/2}$（$j\ge1$），$C_p=-p(p-1)+\frac{(1-p^{-1})^2}{1-p^{-3}}$（$p=2$ 时 $-1.714286$）：$q^{\lvert k\rvert}$ 是 $k<0$ 一侧的衰减率，$k>0$ 一侧按 $p^{-5k/2}$ 衰减；两侧共用因子 $C_p$，其主部 $-p(p-1)$ 来自含 $c_{-1}$ 的项。与 §7.2 的数值表逐位相符。

**GOAL** `B2`（卡片 `04-PROBLEMS.md` §B2）。

**任务**：交付 `CCM24-GAP-WEILREP`（已由 `theorem_forty_six` 锐化）所缺的那一件东西——**$\lambda^2X$ 这一项的来源**——并构造一个内蕴定义的半局部 prolate 候选 $\mathcal W_{\lambda,\mathsf V}$；发展并研究它的性质（自伴性、谱、位依赖、与 Sonin 约束的关系）。

**用户指定的重点**：先确保构造的对象满足要求并研究其性质；与 Weil 正性是否相连**不是**本文件的验收标准。

**遵守**：`ANTI-DIRECT-RHHARD`（本文不触及零点位置）· `CvS25-ZETA-WARN` · `RULE-STATUS-PROP`（§10 给非 `THM` 输入清单）· `SPEC-TWO`（$\sqrt2$ 只作簿记）· `ANTI-REPROVE-PW` · M11（截断 $\ne$ 极限）· M13／M14（先查，见 §1.4、§8.3）。

---

## 0. 待证命题（本文件要造的对象与要证的性质）

**待造对象**：一个算子 $\mathcal W_{\lambda,\mathsf V}$，作用在半局部舞台 $L^2(X_{\mathsf V})^{K_{\mathsf V}}\cong L^2(\mathbb R_+^\times,d^*u)$ 上，满足

| 编号 | 要求 | 来源 |
|---|---|---|
| **audit_one** 内蕴 | 定义只用 $\mathbb A_{\mathsf V}$ 上已有的结构（模 $|\cdot|_{\mathsf V}$、加性特征、Fourier 变换），不用任何关于 $\zeta$ 零点的知识 | B2 的 GOAL；`00-CORE` §0.6 |
| **audit_two** 下降 | $\Gamma$-不变且 $K_{\mathsf V}$-不变，故落到舞台上 | `A-WEILREP-ONLY-POLY-G` 的两道手续 |
| **audit_three** 非平凡 | 不属于 $W^*(\mathsf G)$（否则由该记录定理 3 无用） | C-3 |
| **audit_four** 退化 | $\mathsf V=\{\infty\}$ 时**逐字**等于 `CCM24-ALG` 的 $W_\lambda$ | C-1 |
| **audit_five** 谱 | 自伴、预解紧、谱离散并给出 Weyl 阶 | `CCM25-T3.6` 的类比；`S-HERMITE-DEFICIENCY` 的教训（先定延拓再谈谱） |
| **audit_six** 位依赖 | 谱真的依赖 $\mathsf V$（否则是 `CCM24-T4.6` 的平凡搬运） | C-5 的反面：这里要求**不**位无关 |
| **audit_seven** 验收 | 与半局部 Sonin 约束（B1.4）的关系必须被**判定**，而不是被假设 | `A-NO-COMMUTATION`；`A-ANSATZ-LOCALITY-GENERAL` |

**核心待证命题**（写在推导之前）：

> **$W_\lambda$ 的代数形状不是「$-\mathsf G^2$ 加一个数算子」，而是「两个互为 Fourier 共轭的乘法算子 $X,Y$ 的代数 Heun 算子」。而 $X,Y$ 的 adele 版本因乘积公式 $\prod_v|q|_v=1$ 而 $\Gamma$-不变。故第二候选是被 $\mathsf V=\{\infty\}$ 的情形唯一逼出来的。**

---

## CLAIM（写于推导之前；终稿判定见 §9）

- **CLAIM 1（阿基米德的 Heun 形式）** 目标 `THM`。置 $X:=M_{x^2}$（乘以 $x^2$）、$Y:=F_{e_{\mathbb R}}XF_{e_{\mathbb R}}^{-1}=-\tfrac1{4\pi^2}\partial_x^2$，则在 $L^2(\mathbb R)^{\mathrm{ev}}$ 上
  $$\varpi(k)=\pi(X+Y),\qquad \mathsf G^2=2\pi^2(XY+YX)+\tfrac34,$$
  从而 `CCM24-ALG` 逐字等于
  $$W_\lambda=-2\pi^2(XY+YX)+4\pi^2\lambda^2(X+Y)-1 .$$
  即 $W_\lambda$ **就是** $(X,Y)$ 的代数 Heun 算子（Grünbaum–Vinet–Zhedanov），其五个系数由「与 $P_\lambda$ 交换」唯一定出（§2.3 的边界消没条件 $\alpha_1a+\alpha_2a+\alpha_4=0$，$a=\lambda^2$）。
- **CLAIM 2（下降；$\lambda^2X$ 的来源）** 目标 `THM`。$X_{\mathsf V}:=M_{|x|_{\mathsf V}^2}$ 与 $Y_{\mathsf V}:=F_{\mathsf V}X_{\mathsf V}F_{\mathsf V}^{-1}$ 都是 $\Gamma$-不变、$K_{\mathsf V}$-不变的，故**落到舞台上**。机制是**乘积公式**：$\mathrm{Ad}(m(q))$ 把阿基米德的 $e_+$ 放大 $q^2$，而有限位供出 $\prod_p|q|_p^2=q^{-2}$，恰好抵消。
  ⟹ `A-WEILREP-ONLY-POLY-G` 的定理 2／推论 2.2 **够不到它们**：它们不是 $U(\mathfrak{sl}_2(\mathbb R))$ 的像，也不是单个 $\omega(g)$，而是附属（affiliated）于 $\omega(N(\mathbb A_{\mathsf V}))''$ 与 $\omega(\bar N(\mathbb A_{\mathsf V}))''$ 的无界正算子。**「$\lambda^2X$ 没有来源」这一判词只对 $U(\mathfrak{sl}_2(\mathbb R))$ 成立。**
- **CLAIM 3（第二候选）** 目标 `THM`（定义＋良定性）。
  $$\boxed{\ \mathcal W_{\lambda,\mathsf V}:=-2\pi^2\bigl(X_{\mathsf V}Y_{\mathsf V}+Y_{\mathsf V}X_{\mathsf V}\bigr)+4\pi^2\lambda^2\bigl(X_{\mathsf V}+Y_{\mathsf V}\bigr)-1\ }$$
  满足 audit_one、audit_two、audit_four。
- **CLAIM 4（舞台上的显式形式：有限位只贡献一个幺模相位）** 目标 `THM`。在舞台上
  $$X_{\mathsf V}=X_\infty=M_{u^2},\qquad Y_{\mathsf V}=\Psi_{\mathsf V}\,Y_\infty\,\Psi_{\mathsf V}^{*},\qquad \Psi_{\mathsf V}=\psi_{\mathsf V}(\mathsf G),\quad \psi_{\mathsf V}(s)=\prod_{p\in\mathsf V_f}\frac{1-p^{-1/2-is}}{1-p^{-1/2+is}} .$$
  $\psi_{\mathsf V}$ 是**局部函数方程因子的有限部分**，也是 `CCM24-P4.6`(ii) 的乘子 $m_{\mathsf V}$ 的**相位的平方**。⟹ `A-THETA-MULTIPLIER` 的「一个乘子，三种用法」加上第四种：**模 $\to$ 内积（`CCM24-T4.6`）· 辐角 $\to$ 计数（D1.1）· 辐角 $\to$ 共振（B1.3）· 辐角 $\to$ 本候选的散射相位**。
- **CLAIM 5（二次型 $=$ adele 不确定性泛函）** 目标 `THM`。
  $$\bigl\langle\phi,(X_{\mathsf V}+Y_{\mathsf V})\phi\bigr\rangle=\bigl\||x|_{\mathsf V}\,\phi\bigr\|^2+\bigl\||x|_{\mathsf V}\,\widehat\phi\bigr\|^2 .$$
  故 $\mathcal W_{\lambda,\mathsf V}$ 的「$\lambda^2$ 项」就是**时频集中泛函**——这与 D2（`CCM25-TWOWORLDS`）指的是同一个对象，而与 Sonin 空间（要求 $\phi,\widehat\phi$ 在 $|x|<\lambda$ 上为零）是同一泛函的两端。
- **CLAIM 6（紧预解式与谱比较）** 目标 `THM`。$T_{\mathsf V}:=X_{\mathsf V}+Y_{\mathsf V}$ 的 Friedrichs 延拓有**紧预解式**，且其特征值 $\nu_n$ 满足显式双边界
  $$\min(c_-^2,1)\,(2n+\tfrac12)\ \le\ \nu_n(T_{\mathsf V})\ \le\ \max(c_+^2,1)\,(2n+\tfrac12),\qquad c_\pm=\text{(§5 的显式 Euler 积)} .$$
  ⟹ audit_five，且 Weyl 阶与阿基米德相同。
- **CLAIM 7（非平凡性与位依赖）** 目标 `THM`＋`NUM`。$T_{\mathsf V}\notin W^*(\mathsf G)$；且 $T_{\mathsf V}$ **不是**任何循环对的数算子的仿射函数（$T_{\mathsf V}\xi_{\mathsf V}\ne c\,\xi_{\mathsf V}$ 当 $\mathsf V_f\ne\emptyset$），故它**不是** `CCM24` 的 $N_{\mathsf V}$。谱的 $\mathsf V$-依赖由数值给出。⟹ audit_three、audit_six。
- **CLAIM 8（Sonin 验收的判定）** 目标 `THM`。给出与 $P^{\mathsf V}_\lambda$ 交换的**充要判据**（边界支撑判据，§2.3 的半局部版本），并据此**判定** $\mathcal W_{\lambda,\mathsf V}$ 是否通过 B1.4(i)。⚠️ **本条的预期是判否**（`A-ANSATZ-LOCALITY-GENERAL` 命题 C 在前提 R 下预言了它）；**若判否，须写清判否的是哪一条要求，而不是对象本身**。⟹ audit_seven。

**反目标（本文不做）**：不证任何关于零点位置的事；不重证 `CCM24-T5.2`；不碰 B1.4(ii) 的弱形式数值（`A-SEMILOCAL-HAS-BANDS`、`A-FLOQUET-NO-BLOCK` 已两次判否其入口）；不做任何截断型统计量作为判据（`A-TAIL-FLOOR`）；不主张 $\mathcal W_{\lambda,\mathsf V}$ 与 Weil 正性有任何关系。

---

## HYP（全部假设，逐条编号）

- **H1**（定义，档案 (P1)(P5)(P6)）$\mathcal H_\infty=L^2(\mathbb R)^{\mathrm{ev}}$，$\mathsf G=-i(x\partial_x+\tfrac12)$，$\xi_\infty=h_0=2^{1/4}e^{-\pi x^2}$；$w_\infty(f)(u)=u^{1/2}f(u)$，$F_\mu(f)(s)=\int_0^\infty f(u)u^{-is}d^*u$，$U=\pi^{-1/2}F_\mu w_\infty$，$M(f)=U(h_0)^{-1}f$，$V=MU$；$F_{e_{\mathbb R}}(f)(y)=\int f(x)e^{-2\pi ixy}dx$。
- **H2**（定义，档案 (P7)(P11)）$dm=(2\pi)^{-3/2}|\Gamma(\tfrac14+\tfrac{is}2)|^2ds$；$L_p(z)=(1-p^{-z})^{-1}$，$L_\infty(z)=\pi^{-z/2}\Gamma(z/2)$；$dm_{\mathsf V}=|\Lambda_{\mathsf V}|^2ds$，$\Lambda_{\mathsf V}(s):=\prod_{v\in\mathsf V}L_v(\tfrac12-is)$；$M_{\mathsf V}(f)=\Lambda_{\mathsf V}^{-1}f$。
- **H3**（定义，档案 (P10)(P14)）$\mathbb A_{\mathsf V}=\prod_{v\in\mathsf V}\mathbb Q_v$，$\Gamma=\mathrm{GL}_1(\mathbb Q_{\mathsf V})$，$X_{\mathsf V}=\mathbb A_{\mathsf V}/\Gamma$，$C_{\mathsf V}\cong\mathbb R_+^\times\times K_{\mathsf V}$，$w_{\mathsf V}\colon L^2(X_{\mathsf V})\to L^2(C_{\mathsf V})$ 酉，$U_{\mathsf V}=F_\mu w_{\mathsf V}$，$V_{\mathsf V}=M_{\mathsf V}U_{\mathsf V}$；$\varpi(h)=x\partial_x+\tfrac12$，$\varpi(e_+)=i\pi x^2$，$\varpi(e_-)=\tfrac i{4\pi}\partial_x^2$，$k=i(e_--e_+)$。
- **H4**（`CCM24-T1-S4`／档案定理 1，`THM`）(iii) $U_{\mathsf V}(\xi_{\mathsf V})(s)=\Lambda_{\mathsf V}(s)$，故 $V_{\mathsf V}(\xi_{\mathsf V})=1$；**(iv) 在 $V_{\mathsf V}$ 下分次 $F_{\mathsf V}$ 变成 $s\mapsto-s$**。⚠️ 本文承重的正是 (iv)。
- **H5**（`CCM24-ALG`／`CCM24-P5.1`／`CCM24-ALG-N`，`THM`）$W_\lambda=-\mathsf G^2+2\pi\lambda^2(4\mathsf N+1)-\tfrac14=\varpi(h^2+4\pi\lambda^2k-\tfrac14)$；$\varpi(k)$ 谱 $\{n+\tfrac12\}$，在偶扇区上 $\varpi(k)=2\mathsf N+\tfrac12$（$N_H=2\mathsf N$）。
- **H6** ⛔ **未使用（终稿删除）**。原拟引 CCM24 命题 4.3（$\iota_{\mathsf V}\colon L^2(\mathbb R,dm)\to L^2(\mathbb R,dm_{\mathsf V})$ 有界且有有界逆）。**定理 6 直接证出形式等价并给出显式常数，严格强于它**；且该命题不在 `records/audit_thirty/records.jsonl` 中（`history/corpus-audit_thirty/toolchain/90-validate.py` 报悬挂而查出，已删）。
- **H7**（经典，不重证）Mellin–Plancherel；$\Gamma(z+1)=z\Gamma(z)$；正定二次型的 Friedrichs 延拓与 min–max；Kolmogorov–Riesz 紧性判据。
- **H8**（经典，不重证；**本文新引入语料的工具**）Grünbaum–Vinet–Zhedanov 的**代数 Heun 算子**：对双谱对 $(X,Y)$，$\alpha_1XY+\alpha_2YX+\alpha_3X+\alpha_4Y+\alpha_5$ 与时频限制投影交换。⚠️ 本文**不引用其一般定理作为前提**，而是把所需的那一步（§2.3 的边界消没条件）独立证出；H8 只用作**归属与命名**。

## DEP

| 记录 | 状态 | 用于 |
|---|---|---|
| `CCM24-ALG`、`CCM24-ALG-N`、`CCM24-P5.1`、`CCM24-T1-S4`、`CCM24-P4.6`、`CCM24-P4.7`、`CCM24-T4.6` | `THM` | H4–H5，§1–§4 |
| `A-WEILREP-NO-PADIC-LIE`、`A-WEILREP-ONLY-POLY-G` | `THM` | §1.4（本文**绕开**它们的确切方式），非前提 |
| `CCM24-GAP-WEILREP` | `OPEN` | **被交付对象**，只入 `note` |
| `A-NO-COMMUTATION` | `THM-COND`（前提 `UNVER-PEETRE-LOCALITY`） | §8 的对照，非前提 |
| `A-ANSATZ-LOCALITY-GENERAL` | `THM-COND`（前提 `UNVER-PEETRE-LOCALITY`） | §8 的**预言**，非前提 |
| `A-THETA-MULTIPLIER` | `THM` | §4 的乘子归属 |
| `CM22-COMMUTE`、`CM22-T1.6` | `THM` | §2.3 的阿基米德对照 |
| `S-HERMITE-DEFICIENCY` | `THM` | §5 的纪律（先定延拓再谈谱） |
| `CC20-L1.3` | `THM` | §4 的 $F^w=I\circ u^g$ 读法 |

**非 `THM` 输入**：§1–§7 的定理只用 H1–H8（全为定义、`THM` 或经典）。§6 的位依赖是 `NUM`。**§8 的判定是 `THM`，不依赖 `UNVER-PEETRE-LOCALITY`**——本文独立证出边界判据，故不继承 `A-ANSATZ-LOCALITY-GENERAL` 的条件性。

**§0.5 伪归约自检**：(i) **独立性**——构造链 $|\cdot|_{\mathsf V}\to F_{\mathsf V}\to X_{\mathsf V},Y_{\mathsf V}\to\mathcal W_{\lambda,\mathsf V}$ 没有一步引用 $\zeta$ 的零点；结论对任意有限位集成立。**通过**。(ii) **与已知定理的等价**——本文的目标（构造一个算子并算其谱）不与任何已知定理等价；须做的优先权核查见 §9.3。**通过**。

**脚本与输出**：`route-a/legacy/attempts/semilocal/adelic-heun-candidate--engine.py`（符号与数值引擎）、`route-a/legacy/attempts/semilocal/adelic-heun-candidate--run.py`（验收 A–H）；输出 `route-a/legacy/attempts/semilocal/adelic-heun-candidate.out.txt`。

---

## 1. 阿基米德端：$W_\lambda$ 是 $(X,Y)$ 的代数 Heun 算子

### 1.1 两个乘法算子

在 $\mathcal H_\infty=L^2(\mathbb R)^{\mathrm{ev}}$ 上置
$$X:=M_{x^2}\ (\text{乘以 }x^2),\qquad Y:=F_{e_{\mathbb R}}\,X\,F_{e_{\mathbb R}}^{-1}=-\frac1{4\pi^2}\partial_x^2 .$$
（$\widehat{x^2f}=-\frac1{4\pi^2}\partial^2\widehat f$，故第二个等号是定义的展开。）两者都是**正的自伴乘法算子**——一个在位置侧，一个在频率侧；$F_{e_{\mathbb R}}$ 交换二者。

以 $\omega=2\pi$、$a=\sqrt{\omega/2}\,(x+\omega^{-1}\partial)$、$a^\dagger=\sqrt{\omega/2}\,(x-\omega^{-1}\partial)$（故 $[a,a^\dagger]=1$，$H=-\partial^2+(2\pi x)^2=\omega(2N_H+1)$，$N_H=a^\dagger a$），记
$$\mathsf S:=a^2+a^{\dagger2},\qquad \mathsf A:=a^2-a^{\dagger2},\qquad \mathsf K:=2N_H+1 .$$
则
$$X=\frac{\mathsf S+\mathsf K}{4\pi},\qquad Y=\frac{\mathsf K-\mathsf S}{4\pi},\qquad \mathsf G=-\frac i2\mathsf A. \tag{1.1}$$

**定理 1** `THM`（三条恒等式，全部初等且精确）
$$\textbf{(i)}\quad \pi\,(X+Y)=\varpi(k)=N_H+\tfrac12\ \ \bigl(=2\mathsf N+\tfrac12\ \text{在偶扇区}\bigr);$$
$$\textbf{(ii)}\quad \mathsf G^2=2\pi^2\bigl(XY+YX\bigr)+\tfrac34;$$
$$\textbf{(iii)}\quad \boxed{\,W_\lambda=-2\pi^2\bigl(XY+YX\bigr)+4\pi^2\lambda^2\bigl(X+Y\bigr)-1\,.}$$

**证明** (i) 由 (1.1)，$X+Y=\mathsf K/(2\pi)=(2N_H+1)/(2\pi)$，故 $\pi(X+Y)=N_H+\tfrac12$；而 $\varpi(k)=\pi x^2-\tfrac1{4\pi}\partial^2=\tfrac1{4\pi}H=N_H+\tfrac12$（H3、H5）。

(ii) 由 (1.1)，$XY+YX=\frac1{16\pi^2}\bigl[(\mathsf S+\mathsf K)(\mathsf K-\mathsf S)+(\mathsf K-\mathsf S)(\mathsf S+\mathsf K)\bigr]=\frac{\mathsf K^2-\mathsf S^2}{8\pi^2}$（交叉项 $\mathsf S\mathsf K-\mathsf K\mathsf S$ 与 $\mathsf K\mathsf S-\mathsf S\mathsf K$ 相消）。又
$$\mathsf S^2-\mathsf A^2=2\bigl(a^2a^{\dagger2}+a^{\dagger2}a^2\bigr)=2\bigl[(N_H+1)(N_H+2)+N_H(N_H-1)\bigr]=4N_H^2+4N_H+4,$$
而 $\mathsf K^2=4N_H^2+4N_H+1$，故 $-\mathsf A^2=\mathsf K^2-\mathsf S^2+3$。于是
$$\mathsf G^2=-\tfrac14\mathsf A^2=\tfrac14\bigl(\mathsf K^2-\mathsf S^2\bigr)+\tfrac34=2\pi^2(XY+YX)+\tfrac34 .$$

(iii) 由 H5，$W_\lambda=-\mathsf G^2+4\pi\lambda^2\varpi(k)-\tfrac14$；代入 (i)(ii) 即得。$\blacksquare$

**数值验收**（输出 §[A][E]）：在 $dm_\infty$ 的正交多项式基上，$X+Y$ 的非对角元 $\le6.8\times10^{-15}$、对角元精确等于 $\frac{4n+1}{2\pi}$；$\mathsf G^2-2\pi^2\{X,Y\}$ 精确等于 $\tfrac34\cdot\mathbb 1$；(iii) 对 $\lambda=1,\sqrt2,2$ 在内部块上误差 $\le1.0\times10^{-11}$（量级 $10^3$）。

> ★ **读法**：`CCM24-ALG` 通常被读成「$-\mathsf G^2$ 加一个**数算子**」。定理 1 说它也可以——而且更对称地——被读成「**两个互为 Fourier 共轭的乘法算子的双线性组合**」。前一种读法把 $\lambda^2N$ 摆在中心，于是半局部化的问题变成「$N$ 从哪来」（`CCM24-GAP-WEILREP`，`theorem_forty_six` 判否了它的表示论来源）；后一种读法把 $X,Y$ 摆在中心，而**它们有显然的 adele 版本**。

### 1.2 为什么系数是这一组：与截断交换的充要条件

**定理 2（边界判据）** `THM`
设 $X\ge0$ 自伴，$P_a:=\mathbf 1_{[0,a]}(X)$；$Y$ 自伴；
$$\mathcal W:=\alpha_1XY+\alpha_2YX+\alpha_3X+\alpha_4Y+\alpha_5 .$$
置 $C:=[Y,P_a]$。则 $P_aCP_a=P_a^\perp CP_a^\perp=0$，且
$$P_a\,[\mathcal W,P_a]\,P_a^\perp=\alpha_1\,X\,c+\alpha_2\,c\,X+\alpha_4\,c,\qquad c:=P_aCP_a^\perp .$$
特别地，若 $\alpha_1=\alpha_2=-2\pi^2$、$\alpha_4=4\pi^2a$，则
$$P_a[\mathcal W,P_a]P_a^\perp=-2\pi^2\Bigl[(X-a)c+c(X-a)\Bigr]. \tag{1.2}$$

**证明** $[X,P_a]=0$，故 $[\mathcal W,P_a]=\alpha_1X[Y,P_a]+\alpha_2[Y,P_a]X+\alpha_4[Y,P_a]$。又 $P_aCP_a=P_a(YP_a-P_aY)P_a=0$，同理 $P_a^\perp CP_a^\perp=0$。压缩到 $P_a\cdot P_a^\perp$ 块并用 $[X,P_a]=0$ 即得。$\blacksquare$

**推论 2.1（系数被唯一逼出）** 在 $\mathcal W$ 中取 $a=\lambda^2$（即 $P_{\lambda^2}=P_\lambda$ 是 $\{|x|\le\lambda\}$ 的示性函数）。式 (1.2) 表明：**只有当 $\alpha_4/(-\alpha_1)=\alpha_4/(-\alpha_2)=a$ 时，$(X-a)$ 才能从两侧同时把 $c$ 夹住**；这正是定理 1(iii) 的系数比 $4\pi^2\lambda^2:2\pi^2=2a:1$。⟹ **$W_\lambda$ 的形状不是凑出来的，它是「与 $P_\lambda$ 交换」这一条件在 Heun 形状内的唯一解**（相差 $X+Y$ 的整体常数与 $\alpha_5$）。

**推论 2.2（局部性判据，无条件）** 设 $\mathcal W_a$ 如上且 $\alpha_1=\alpha_2$、$\alpha_4=-2\alpha_1a$。若 $[\mathcal W_a,P_a]=0$ **对一切 $a>0$** 成立，则 $Y$ **是局部的**：对任意支集不交的 $f,g$ 有 $\langle g,Yf\rangle=0$。
**证明** 取 $f$ 支在 $\{X<a\}$、$g$ 支在 $\{X>a\}$。则 $P_af=f$，$P_ag=0$，故
$\langle g,[Y,P_a]f\rangle=\langle g,Yf\rangle-\langle g,P_aYf\rangle=\langle g,Yf\rangle$，
而 $\langle g,[\mathcal W_a,P_a]f\rangle=0$ 与 (1.2) 给出 $\langle (X-a)g,c f\rangle+\langle g,c(X-a)f\rangle=0$；令 $f,g$ 的支集在 $X=a$ 两侧各留一条缝（即 $X-a$ 在两侧都远离 $0$），两项都不能相消，故 $c$ 在这些 $f,g$ 上为零，即 $\langle g,Yf\rangle=0$。任意两个不交支集都能被某个 $\{X=a\}$ 分开。$\blacksquare$

> ★ **这条推论是本文用来判定 Sonin 验收的工具，而且它不依赖 `UNVER-PEETRE-LOCALITY`**（不用 Peetre 定理，只用支集）。它比 `A-ANSATZ-LOCALITY-GENERAL` 的命题 C 弱（只给「局部」，不给「二阶微分算子」），但**无条件**，而且对本文的判定已经够用。

### 1.3 阿基米德端为什么通过

$Y=-\frac1{4\pi^2}\partial_x^2$ 是**微分算子**，故 $[Y,P_\lambda]$ 是支在 $|x|=\lambda$ 上的分布（$\delta_{\pm\lambda}$ 与 $\delta'_{\pm\lambda}$），(1.2) 的 $(X-\lambda^2)$ 在该支集上为零，两项都消没。⟹ $[W_\lambda,P_\lambda]=0$，同理（把 $X,Y$ 对调、用 $F_{e_{\mathbb R}}$ 的对称性）$[W_\lambda,\widehat P_\lambda]=0$。**这就是 `CM22-COMMUTE`（机制 M3）的来源，本文由定理 2 重新导出，且看清了它是「$Y$ 局部」这一条。**

---

## 2. 下降：乘积公式做了 $\mathrm{Ad}$-不变性做不到的事

### 2.1 定理 3

在 $L^2(\mathbb A_{\mathsf V})$ 上置
$$X_{\mathsf V}:=M_{|x|_{\mathsf V}^2},\qquad Y_{\mathsf V}:=F_{\mathsf V}\,X_{\mathsf V}\,F_{\mathsf V}^{-1},$$
$F_{\mathsf V}=\bigotimes_{v\in\mathsf V}F_{e_v}$ 为半局部 Fourier 变换。

**定理 3（下降）** `THM`
$X_{\mathsf V}$ 与 $Y_{\mathsf V}$ 都与 $\Gamma$-作用 $x\mapsto qx$（$q\in\Gamma$）及 $K_{\mathsf V}$-作用交换，故都下降到 $L^2(X_{\mathsf V})$ 并保持 $K_{\mathsf V}$-不变部分，即**落到舞台上**。

**证明** 对 $q\in\Gamma$，乘积公式给 $|q|_{\mathsf V}=\prod_{v\in\mathsf V}|q|_v=1$，故 $|qx|^2_{\mathsf V}=|q|^2_{\mathsf V}|x|^2_{\mathsf V}=|x|^2_{\mathsf V}$：$X_{\mathsf V}$ 是 $\Gamma$-不变函数的乘法算子。又 $\widehat{f(q\cdot)}(\xi)=|q|_{\mathsf V}^{-1}\widehat f(q^{-1}\xi)=\widehat f(q^{-1}\xi)$，故 $F_{\mathsf V}$ 与 $\Gamma$-作用交换，于是 $Y_{\mathsf V}$ 亦 $\Gamma$-不变。$K_{\mathsf V}\subset\prod\mathbb Z_p^\times\times\{\pm1\}$ 保持 $|x|_v$ 与 $e_v$，故同样交换。$\blacksquare$

**定义（第二候选）**
$$\boxed{\ \mathcal W_{\lambda,\mathsf V}:=-2\pi^2\bigl(X_{\mathsf V}Y_{\mathsf V}+Y_{\mathsf V}X_{\mathsf V}\bigr)+4\pi^2\lambda^2\bigl(X_{\mathsf V}+Y_{\mathsf V}\bigr)-1\ }$$
（在下节给出的 Friedrichs 意义下）。由定理 1(iii)，$\mathsf V=\{\infty\}$ 时 $\mathcal W_{\lambda,\{\infty\}}=W_\lambda$ **逐字相等**——**audit_four（C-1 退化）成立，且是等式而非类比。**

### 2.2 为什么这绕开了 `A-WEILREP-ONLY-POLY-G`

该记录的定理 2 证明：$U(\mathfrak{sl}_2(\mathbb R))$ 中能落到舞台的恰是 $\mathbb C[h,C]$，而 $\varpi(C)$ 是标量，故像是 $\mathbb C[\mathsf G]$；推论 2.2 证明单个群元素 $\omega(g)$ 亦不多给。**本文的 $X_{\mathsf V},Y_{\mathsf V}$ 既不是前者也不是后者。**

- **在阿基米德位**，$X=\varpi(e_+)/(i\pi)$ 确实属于 $U(\mathfrak{sl}_2(\mathbb R))$，且 $\mathrm{Ad}(m(q))e_+=q^2e_+$ ——**不**不变；这正是该记录的障碍。
- **在有限位**，$M_{|x|_p^2}$ 不来自任何李代数（有限位无实李代数，`A-WEILREP-NO-PADIC-LIE`），但它**附属于幂幺根的像**：$\omega_p(n_+(b))f(x)=e_p(bx^2)f(x)$，故 $\{\omega_p(n_+(b))\}_{b\in\mathbb Q_p}$ 生成的 von Neumann 代数是**全部** $x^2$ 的可测函数的乘法算子，$M_{|x|_p^2}$ 附属于它。同理 $Y_{\mathsf V}$ 附属于 $\omega(\bar N(\mathbb A_{\mathsf V}))''$。
- **抵消**：$D_q:=\omega(m(q))$ 满足 $D_qM_{|x|_v^2}D_q^{-1}=|q|_v^2M_{|x|_v^2}$ 于每个位，故
 $$D_q\,X_{\mathsf V}\,D_q^{-1}=\Bigl(\prod_{v\in\mathsf V}|q|_v^2\Bigr)X_{\mathsf V}=X_{\mathsf V}.$$
 **阿基米德侧的放大 $q^2$ 由有限位的 $\prod_p|q|_p^2=q^{-2}$ 精确抵消。**

> ★★ **这是对 M13 的一处重要限定。** M13 的判词是「半局部化所需的商，恰好杀掉恒等式所用的生成元」。定理 3 说：**这句话对 $U(\mathfrak{sl}_2(\mathbb R))$ 的元素成立，对其 von Neumann 包络中的 adele 元素不成立**——因为后者在每个位上各有一份 $|q|_v$，而乘积公式让它们相乘为 $1$。
> **⟹ `CCM24-GAP-WEILREP` 所缺的「$\lambda^2X$ 的来源」现在有了一个：$X_{\mathsf V}+Y_{\mathsf V}$。** 代价见 §6：它不是数算子。
> ⛔ **不得由此推出 `A-WEILREP-ONLY-POLY-G` 有误。** 该定理的陈述与证明都正确；本文只是指出它的**范围**是 $U(\mathfrak{sl}_2(\mathbb R))$ 与 $\{\omega(g)\}$，而 §5.3(1) 早已把「对测度积分 $\omega(\varphi)$」列为未排除的第一条路——**本文交付的正是那一条的一个无界（附属）版本。**

---

## 3. 舞台上的显式形式：有限位只贡献一个幺模散射相位

### 3.1 记号

舞台 $\mathcal H_{\mathsf V}:=L^2(X_{\mathsf V})^{K_{\mathsf V}}$；由 (P10)，$w_{\mathsf V}$ 把它等同于 $L^2(\mathbb R_+^\times,d^*u)$（$u=$ 模），而 $U_{\mathsf V}=F_\mu w_{\mathsf V}$ 把它等同于 $L^2(\mathbb R,ds)$（Mellin 侧），$\mathsf G\leftrightarrow$ 乘以 $s$。记 $\Lambda_{\mathsf V}(s)=\prod_{v\in\mathsf V}L_v(\tfrac12-is)$。

**定理 4（舞台形式）** `THM`
在 $\mathcal H_{\mathsf V}\cong L^2(\mathbb R_+^\times,d^*u)$ 上：
$$\textbf{(i)}\quad X_{\mathsf V}=M_{u^2}\quad\text{——与 }\mathsf V\ \textbf{无关}；$$
$$\textbf{(ii)}\quad F_{\mathsf V}=\Theta_{\mathsf V}(\mathsf G)\circ R,\qquad \Theta_{\mathsf V}(s)=\frac{\Lambda_{\mathsf V}(s)}{\Lambda_{\mathsf V}(-s)},\qquad (R\phi)(u)=\phi(u^{-1})\ \text{(模图像中的反演)};$$
$$\textbf{(iii)}\quad F_{\mathsf V}=\Psi_{\mathsf V}\,F_\infty,\qquad \Psi_{\mathsf V}:=\psi_{\mathsf V}(\mathsf G),\qquad \boxed{\ \psi_{\mathsf V}(s)=\prod_{p\in\mathsf V_f}\frac{1-p^{-1/2-is}}{1-p^{-1/2+is}}\ }$$
（$|\psi_{\mathsf V}|=1$ 于实轴，故 $\Psi_{\mathsf V}$ **酉**，且与 $\mathsf G$ 交换）；
$$\textbf{(iv)}\quad \boxed{\ Y_{\mathsf V}=\Psi_{\mathsf V}\,Y_\infty\,\Psi_{\mathsf V}^{*},\qquad T_{\mathsf V}:=X_{\mathsf V}+Y_{\mathsf V}=X_\infty+\Psi_{\mathsf V}Y_\infty\Psi_{\mathsf V}^{*}.\ }$$

**证明** (i) $w_{\mathsf V}$ 把 $|x|_{\mathsf V}$ 的乘法算子送到模变量 $u$ 的乘法算子；$\mathsf V=\{\infty\}$ 时 $w_\infty f(u)=u^{1/2}f(u)$ 同样把 $x^2$ 送到 $u^2$。故两者在舞台上是**同一个算子**。
(ii) 由 H4(iv)，在 $V_{\mathsf V}=M_{\mathsf V}U_{\mathsf V}$ 下 $F_{\mathsf V}$ 变成 $s\mapsto-s$；而 $M_{\mathsf V}$ 是乘以 $\Lambda_{\mathsf V}^{-1}$，故在 $U_{\mathsf V}$-模型中 $F_{\mathsf V}=M_{\mathsf V}^{-1}R_sM_{\mathsf V}$，其符号为 $\Lambda_{\mathsf V}(s)/\Lambda_{\mathsf V}(-s)$，反射在先。$\mathsf V=\{\infty\}$ 即 `CC20-L1.3` 的 $F^w=I\circ u^g$。
(iii) $\Theta_{\mathsf V}/\Theta_\infty=\prod_p L_p(\tfrac12-is)/L_p(\tfrac12+is)=\prod_p\frac{1-p^{-1/2-is}}{1-p^{-1/2+is}}=\psi_{\mathsf V}(s)$。实轴上分子分母互为共轭，故模为 $1$。
(iv) $F_{\mathsf V}^2=1$（H4(iv) 下 $R^2=1$），故 $F_{\mathsf V}^{-1}=F_{\mathsf V}=\Psi F_\infty$，$F_{\mathsf V}^{-1}=F_\infty^{-1}\Psi^{-1}=F_\infty\Psi^{*}$；于是
$Y_{\mathsf V}=\Psi F_\infty X F_\infty\Psi^{*}=\Psi Y_\infty\Psi^{*}$。（相容性：$F_\infty\psi(\mathsf G)F_\infty^{-1}=\psi(-\mathsf G)=\psi(\mathsf G)^{-1}$，故 $F_{\mathsf V}^2=\Psi F_\infty\Psi F_\infty=\Psi\Psi^{-1}=1$ ✓。）$\blacksquare$

> ★ **一句话**：**半局部性在舞台上全部凝聚成一个幺模 Fourier 乘子 $\psi_{\mathsf V}$，即局部函数方程因子的有限部分。** 位置侧的 $X$ 完全不知道有限位；有限位只改**频率侧的相位**。
> ★ **与 `A-THETA-MULTIPLIER` 的关系**：由 `CCM24-P4.6`(ii)，$\theta_{\mathsf V}$ 在舞台上就是乘以 $m_{\mathsf V}(s)=\prod_p(1-p^{-1/2-is})$。而
> $$\psi_{\mathsf V}(s)=\frac{m_{\mathsf V}(s)}{\overline{m_{\mathsf V}(s)}}=e^{2i\arg m_{\mathsf V}(s)} .$$
> 即 **$\Psi_{\mathsf V}$ 是 $\theta_{\mathsf V}$ 的相位的平方**。`A-THETA-MULTIPLIER` 记下「同一个乘子的三种用法」（模 $\to$ 内积 `CCM24-T4.6`；辐角 $\to$ 计数 D1.1；辐角 $\to$ 共振 B1.3）；**本文是第四种：辐角 $\to$ 第二候选的散射相位。**

### 3.2 典范模型中的差分形式

在 $V_{\mathsf V}$-模型 $L^2(\mathbb R,dm_{\mathsf V})$ 中，$X_{\mathsf V}$ 与 $Y_{\mathsf V}$ 是**虚方向位移 $\pm2i$ 的二阶差分算子**：
$$(X_{\mathsf V}g)(s)=\rho_{\mathsf V}(s)\,g(s+2i),\qquad (Y_{\mathsf V}g)(s)=\rho_{\mathsf V}(-s)\,g(s-2i),$$
$$\rho_{\mathsf V}(s)=\frac{\Lambda_{\mathsf V}(s+2i)}{\Lambda_{\mathsf V}(s)}=\prod_{v\in\mathsf V}\frac{L_v(\tfrac52-is)}{L_v(\tfrac12-is)}
=\frac{1-2is}{4\pi}\prod_{p\in\mathsf V_f}\frac{1-p^{-1/2+is}}{1-p^{-5/2+is}} . \tag{3.1}$$
（阿基米德因子用 $\frac{L_\infty(z+2)}{L_\infty(z)}=\pi^{-1}\frac z2$ 于 $z=\tfrac12-is$。）
在 $V_\infty$-模型中同样有
$$(X_{\mathsf V}g)(s)=\frac{1-2is}{4\pi}g(s+2i),\qquad (Y_{\mathsf V}g)(s)=\frac{1+2is}{4\pi}\,\psi_{\mathsf V}(s)\,\psi_{\mathsf V}(2i-s)\,g(s-2i). \tag{3.2}$$
⚠️ **(3.2) 是本文数值工作的定义式**：它在 $dm_\infty$ 的正交多项式基上给出**直接的**矩阵元（不是两个截断矩阵的乘积），故截断是诚实的 Rayleigh–Ritz，特征值随 $n_{\max}$ **单调下降**。

**阿基米德验收**：$\mathsf V_f=\emptyset$ 时 $X+Y$ 在该基上是**对角**的，对角元 $\frac{4n+1}{2\pi}$（数值：非对角 $\le6.8\times10^{-15}$，对角精确）。这与定理 1(i) 一致，并说明：**阿基米德端 $X+Y$ 保持多项式次数分次，这正是它等于数算子的仿射函数的原因。**

---

## 4. 二次型：$\lambda^2$ 这一项就是 adele 的不确定性泛函

**定理 5** `THM` 对 $\phi$ 在自然的形式定义域内，
$$\bigl\langle\phi,\,(X_{\mathsf V}+Y_{\mathsf V})\,\phi\bigr\rangle=\bigl\|\,|x|_{\mathsf V}\,\phi\,\bigr\|^2+\bigl\|\,|x|_{\mathsf V}\,\widehat\phi\,\bigr\|^2 . \tag{4.1}$$
**证明** 第一项是 $X_{\mathsf V}$ 的定义；第二项 $\langle\phi,F_{\mathsf V}X_{\mathsf V}F_{\mathsf V}^{-1}\phi\rangle=\langle F_{\mathsf V}^{-1}\phi,X_{\mathsf V}F_{\mathsf V}^{-1}\phi\rangle=\||x|_{\mathsf V}\widehat\phi\|^2$。$\blacksquare$

**三条后果**

1. **$X_{\mathsf V}+Y_{\mathsf V}\ge0$**，形式可闭，Friedrichs 延拓存在 ⟹ $\mathcal W_{\lambda,\mathsf V}$ 的 $\lambda^2$-项有确定的自伴实现。（`S-HERMITE-DEFICIENCY` 的纪律：**先定延拓再谈谱**；这里延拓由正二次型唯一给出。）
2. **与 Sonin 空间的关系是同一泛函的两端**：Sonin 空间 $\mathcal S_\lambda(X_{\mathsf V},\alpha)$ 要求 $\phi$ 与 $\widehat\phi$ 在 $|x|_{\mathsf V}<\lambda$ 上**为零**；(4.1) 罚的是 $\phi$ 与 $\widehat\phi$ 在 $|x|_{\mathsf V}$ **大**处的质量。**Sonin 条件把质量赶向外，$T_{\mathsf V}$ 把质量拉向内**——这解释了为何 $W_\lambda=-\mathsf G^2+4\pi^2\lambda^2(X+Y)-1$ 的**负**谱才是 Sonin 空间（`CM22-C2.2`）。
3. **与 D2 的接口**：(4.1) 的右端**就是**时频集中泛函在 adele 上的写法（`CCM25-TWOWORLDS` 所指的「信息论一侧」）。⚠️ 这是**落点指认，不是蕴含**：本文不主张它与 Weil 正性有任何关系。

---

## 5. 谱：紧预解式与显式双边界

**定理 6（谱比较）** `THM`
设 $c_\pm$ 由
$$c_-:=\prod_{p\in\mathsf V_f}\sqrt p\,\frac{1-p^{-1/2}}{1+p^{-3/2}},\qquad c_+:=\prod_{p\in\mathsf V_f}\sqrt p\,\frac{1+p^{-1/2}}{1-p^{-3/2}}$$
给出（$\mathsf V_f=\emptyset$ 时 $c_\pm=1$）。则 $T_{\mathsf V}=X_{\mathsf V}+Y_{\mathsf V}$ 的 Friedrichs 延拓有**紧预解式**，谱离散、非负、$\to+\infty$，且按 min–max
$$\min(c_-^2,1)\cdot\frac{4n+1}{2\pi}\ \le\ \nu_n(T_{\mathsf V})\ \le\ \max(c_+^2,1)\cdot\frac{4n+1}{2\pi},\qquad n=0,1,2,\dots \tag{5.1}$$

**证明** 记 $q_{\mathsf V}(\phi)=\langle\phi,T_{\mathsf V}\phi\rangle$。由定理 4(iv)，取 $\phi=\Psi_{\mathsf V}\chi$（$\Psi_{\mathsf V}$ 酉）：
$$q_{\mathsf V}(\Psi\chi)=\|u\,\Psi\chi\|^2+\|u\,F_\infty^{*}\chi\|^2 .$$
在 Mellin 图像中乘以 $u$ 是复位移：$(u\phi)^\wedge(s)=\widehat\phi(s+i)$，故
$$(u\Psi\chi)^\wedge(s)=\psi_{\mathsf V}(s+i)\,\widehat\chi(s+i)=\psi_{\mathsf V}(s+i)\,(u\chi)^\wedge(s),$$
即 $u\Psi_{\mathsf V}=\psi_{\mathsf V}(\mathsf G+i)\,u$。用 $1-p^{1/2-is}=-p^{1/2-is}(1-p^{-1/2+is})$，
$$\bigl|\psi_{\mathsf V}(s+i)\bigr|=\prod_{p\in\mathsf V_f}\frac{\bigl|1-p^{1/2-is}\bigr|}{\bigl|1-p^{-3/2+is}\bigr|}
=\prod_{p\in\mathsf V_f}\sqrt p\,\frac{\bigl|1-p^{-1/2+is}\bigr|}{\bigl|1-p^{-3/2+is}\bigr|}\in[c_-,c_+]\quad(s\in\mathbb R).$$
故 $c_-\|u\chi\|\le\|u\Psi\chi\|\le c_+\|u\chi\|$，于是
$$\min(c_-^2,1)\,q_\infty(\chi)\ \le\ q_{\mathsf V}(\Psi\chi)\ \le\ \max(c_+^2,1)\,q_\infty(\chi). \tag{5.2}$$
两侧形式定义域因此重合（$\mathrm{Dom}(q_{\mathsf V})=\Psi_{\mathsf V}\mathrm{Dom}(q_\infty)$），而 $q_\infty$ 是（偶扇区上的）调和振子形式，其算子 $T_\infty=\frac{2N_H+1}{2\pi}$ 有紧预解式、谱 $\{\frac{4n+1}{2\pi}\}$。$\Psi_{\mathsf V}$ 酉，min–max 对 (5.2) 逐个特征值应用即得 (5.1)，紧预解式随之。$\blacksquare$

**数值**（输出 §[B]，Rayleigh–Ritz，$n_{\max}\le140$，特征值随 $n_{\max}$ **单调下降**）：

| $\mathsf V_f$ | $\nu_0$ | $\nu_1$ | $\nu_2$ | $\nu_3$ | $\nu_4$ | (5.1) 的 $\nu_0$ 窗口 |
|---|---|---|---|---|---|---|
| $\emptyset$ | $0.159155$ | $0.795775$ | $1.432394$ | $2.069014$ | $2.705634$ | — |
| $\{2\}$ | $0.16234$ | $1.0043$ | $2.1528$ | $3.1728$ | $3.7928$ | $[0.0149,\,2.2198]$ |
| $\{3\}$ | $0.22714$ | $1.3694$ | $2.6480$ | $3.4942$ | $4.5748$ | $[0.0600,\,1.8216]$ |
| $\{5\}$ | $0.32681$ | $1.8364$ | $3.2463$ | $4.5545$ | $6.2406$ | $[0.1592,\,2.0102]$ |
| $\{2,3\}$ | $0.23867$ | $1.7439$ | $4.0618$ | $5.4567$ | $6.5489$ | $[0.0056,\,25.41]$ |
| $\{2,3,5\}$ | $0.5258$ | $4.1421$ | $9.5217$ | $12.288$ | $15.093$ | — |

（$\nu_0$ 取 $n_{\max}=180$；$\nu_1$–$\nu_4$ 取 $n_{\max}=110$。）全部落在 (5.1) 的窗口内 ✅。
$1/n_{\max}$ 外推（$n_{\max}=40\ldots180$，线性／二次）给
$\nu_0(\{2\})=0.1619/0.1617$、$\nu_0(\{3\})=0.2267/0.2265$、$\nu_0(\{5\})=0.3265/0.3255$、$\nu_0(\{2,3\})=0.2368/0.2345$（输出 §[G]）。

### 5.1 数值纪律（本文件踩过两次坑，记下来）

⛔ **本文件的第一版数值全错，两次，而两次都是被「正算子出现负特征值」当场抓到的。**
1. **周期 FFT 网格**：在 $t=\log u$ 上用 FFT 实现乘子 $\Theta_{\mathsf V}$，而 $e^{\pm2t}$ 在窗口两端相差 $e^{4L}$；周期环绕把两端连起来，谱全错（$L$ 越大越错）。
2. **对数网格 ＋ 零填充**：$\Psi_{\mathsf V}$ 用精确的整数格点平移实现（因为它是伸缩的组合），但**边界外的零填充破坏了酉性**，于是靠近左端的模「白拿」了 $Y$-能量，出现虚假的近零模；shift–invert 随之返回负特征值。补上左端的渐近延拓（$f\propto e^{t/2}$）**没有**修好它。
> ★ **最终解法**：改到典范模型，把 (3.2) 的差分算子**直接**对 $dm_\infty$ 的正交多项式求积。这样截断是诚实的 Rayleigh–Ritz（子空间是精确形式定义域的子集），特征值是**上界**且随 $n_{\max}$ 单调下降，Gram 矩阵可独立核验。
> ★ **可复用的一句**：**正性是最便宜的自检。** 凡把算子写成 $A^*A+B^*B$ 形状的构造，数值一旦给出负值，问题必在实现而不在数学。

**⚠️ 浮点守卫**：`polys` 用 float64 的三项递推，$n_{\max}\gtrsim200$ 后失去正交性（Gram 误差由 $n_{\max}=180$ 的 $1.2\times10^{-14}$ 跳到 $220$ 的 $5\times10^{-6}$、$260$ 的 $0.29$，且 $\nu_0$ 当场掉到 $0.050$——**一个看起来「收敛得更好」的假值**）。**本文一律只用 $n_{\max}\le180$**，脚本内有 `assert`。

### 5.2 对抗式交叉核验（输出 §[H]）

1. **两种表示互相核对**：(3.2) 的差分形式给出的 $Y_{\mathsf V}$，与由**独立求积**得到的 $\Psi_{\mathsf V}$ 矩阵算出的 $\Psi Y_\infty\Psi^*$，在 $8\times8$ 内部块上相对差 $2.6\times10^{-3}$（$n_{\max}=60$）→ $7.7\times10^{-4}$（$n_{\max}=160$）。**不一致的那一侧是乘积形式**（$\Psi$ 的矩阵元衰减很慢，截断误差大）；这同时验证了 §3.2 中 $\psi_{\mathsf V}(s)\psi_{\mathsf V}(2i-s)$ 这一步解析延拓。
2. **变分锚点**：在阿基米德基态 $P_0=1$ 上的 Rayleigh 商给 $0.1797/0.2727/0.4625/0.4082$（$\{2\},\{3\},\{5\},\{2,3\}$），**全部大于**表中的 $\nu_0$ ✅。

---

## 6. 非平凡性与位依赖：它不是数算子，也不在 $\mathbb C[\mathsf G]$ 里

**定理 7** `THM`＋`NUM`

**(i)（C-3，`THM`）** $T_{\mathsf V}\notin W^*(\mathsf G)$。
*证明*：$X_{\mathsf V}=M_{u^2}$ 与 $\mathsf G=-iu\partial_u$ 不交换（$[\mathsf G,M_{u^2}]=-2iM_{u^2}\ne0$），而 $Y_{\mathsf V}=\Psi Y_\infty\Psi^*$ 与 $\mathsf G$ 的换位子由 $\Psi$ 与 $\mathsf G$ 交换化约为 $\Psi[\mathsf G,Y_\infty]\Psi^*$，$[\mathsf G,Y_\infty]=+2iY_\infty$。故
$$[\mathsf G,T_{\mathsf V}]=-2i\,X_{\mathsf V}+2i\,Y_{\mathsf V}=2i\,(Y_{\mathsf V}-X_{\mathsf V})\ne0 . \tag{6.1}$$
$\blacksquare$（数值见输出 §[D]。）
> ★ (6.1) 本身是一条好用的结构式：**$\mathsf G$ 在 $(X,Y)$ 上的作用就是权 $\mp2$ 的分次**，对一切 $\mathsf V$ 相同。

**(ii)（不是数算子，`NUM`）** $\mathcal W_{\lambda,\mathsf V}$ **不**具形状 $-\mathsf G^2+\lambda^2\mathsf N$（$\mathsf N$ 为任何循环对的数算子的仿射函数）。
*依据*：若 $T_{\mathsf V}=\alpha\mathsf N+\beta$，其谱必是**等差数列**。阿基米德端确实如此（公差 $2/\pi=0.636620$，相对离散度 $10^{-14}$）；半局部端不是：

| $\mathsf V_f$ | 相邻谱隙 | 相对离散度 |
|---|---|---|
| $\emptyset$ | $0.6366,0.6366,0.6366,0.6366,0.6366$ | $9.9\times10^{-15}$ |
| $\{2\}$ | $0.8416,1.1484,1.0200,0.6200,0.5713$ | $0.687$ |
| $\{3\}$ | $1.1418,1.2786,0.8462,1.0806,1.5225$ | $0.576$ |
| $\{5\}$ | $1.5088,1.4099,1.3082,1.6861,1.2123$ | $0.332$ |
| $\{2,3\}$ | $1.5026,2.3179,1.3949,1.0922,1.6429$ | $0.771$ |

⚠️ **状态 `NUM`**：谱隙由截断上界算出，未证不收敛到等差；但离散度 $0.3$–$0.8$ 远超截断漂移（$\le3\%$）。
> ⟹ **$\mathcal W_{\lambda,\mathsf V}$ 与 CCM24 的 $W_{\lambda,\mathsf V}=-\mathsf G^2+\lambda^2N_{\mathsf V}$ 是两个不同的对象。** 这与 `CCM24` 注 4.2 一致（$|\cdot|^2_{\mathsf V}\eta_{\mathsf V}(f)\ne\eta_{\mathsf V}(|\cdot|^2f)$，「半局部端引入了真正新的算子结构」）——**本文交付的就是那个「新结构」**。

**(iii)（audit_six 位依赖，`NUM`）** $\nu_0$ 随 $\mathsf V$ 严格变化（外推值 $0.15916\to0.1617\to0.2265\to0.3255\to0.2345\to\approx0.52$，依次为 $\emptyset,\{2\},\{3\},\{5\},\{2,3\},\{2,3,5\}$），故 $T_{\mathsf V}$ **不是** $T_\infty$ 的酉搬运。⟹ 与 `CCM24-T4.6` 的「空间不变、内积变」不同：**这里算子本身变。**

---

## 7. Sonin 验收（audit_seven）：判据、判定，以及非局部性的确切形状

### 7.1 候选与分次交换

**命题 8** `THM` $F_{\mathsf V}\,\mathcal W_{\lambda,\mathsf V}\,F_{\mathsf V}^{-1}=\mathcal W_{\lambda,\mathsf V}$。
*证明*：$F_{\mathsf V}X_{\mathsf V}F_{\mathsf V}^{-1}=Y_{\mathsf V}$（定义）与 $F_{\mathsf V}Y_{\mathsf V}F_{\mathsf V}^{-1}=F_{\mathsf V}^2X_{\mathsf V}F_{\mathsf V}^{-2}=X_{\mathsf V}$（$F_{\mathsf V}^2=1$ 于 $K_{\mathsf V}$-不变部分）；而 $\mathcal W$ 在 $X\leftrightarrow Y$ 下对称。$\blacksquare$
⟹ **$[\mathcal W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]=0\iff[\mathcal W_{\lambda,\mathsf V},\widehat P^{\mathsf V}_\lambda]=0$**（两者由 $F_{\mathsf V}$-共轭互换）。**两条截断条件是同一条。**

### 7.2 非局部性的确切形状

记 $D_\gamma$ 为舞台上按 $\gamma\in\Gamma_+$ 的伸缩（$\Gamma_+=\langle\mathsf V_f\rangle\cap\mathbb R_{>1}$ 生成的群）。

**定理 9（$\Gamma$-展开）** `THM` 设 $\mathsf V_f=\{p\}$，$q=p^{-1/2}$。则
$$\Psi_{\mathsf V}=\sum_{m\ge-1}c_mD_p^m,\qquad c_{-1}=-q,\quad c_m=(1-q^2)q^m\ (m\ge0),$$
级数在算子范数中绝对收敛；且由 $D_a\,Y_\infty\,D_a^{-1}=a^{-2}Y_\infty$，
$$\boxed{\ Y_{\mathsf V}=\sum_{k\in\mathbb Z}\gamma_k\,Y_\infty\,D_p^{\,k},\qquad \gamma_k=\sum_{m}c_m\,c_{m-k}\,p^{-2m}\ } \tag{7.1}$$
**故 $Y_{\mathsf V}$ 的 Schwartz 核支在 $\{(u,u'):u=p^ku'\}$ 之并上——恰是 $\Gamma$ 在对角线上的轨道。** 一般 $\mathsf V_f$ 同式，$p^{\mathbb Z}$ 换成 $\Gamma$。

**证明** $\psi_p(s)=\frac{1-qz^{-1}}{1-qz}$（$z=p^{is}$）展开为 $-qz^{-1}+(1-q^2)\sum_{m\ge0}q^mz^m$，而 $z=D_p$ 于函数演算；系数绝对可和、$\|D_p^m\|=1$，故范数收敛。$D_p^mY_\infty D_p^{-m'}=(D_p^mY_\infty D_p^{-m})D_p^{m-m'}=p^{-2m}Y_\infty D_p^{m-m'}$，代入 $Y_{\mathsf V}=\Psi Y_\infty\Psi^*=\sum_{m,m'}c_mc_{m'}D_p^mY_\infty D_p^{-m'}$ 并置 $k=m-m'$。$\blacksquare$

**数值**（输出 §[F]，$\gamma_k$ 的闭式求和到 $m\le400$）

| $p$ | $\gamma_{-2}$ | $\gamma_{-1}$ | $\gamma_0$ | $\gamma_{+1}$ | $\gamma_{+2}$ | $\gamma_{+3}$ |
|---|---|---|---|---|---|---|
| $2$ | $-0.857143$ | $-1.212183$ | $2.285714$ | $-0.303046$ | $-0.053571$ | $-0.009470$ |
| $3$ | $-1.846154$ | $-3.197632$ | $3.461538$ | $-0.355292$ | $-0.022792$ | $-0.001462$ |
| $5$ | $-3.870968$ | $-8.655747$ | $5.645161$ | $-0.346230$ | $-0.006194$ | $-0.000111$ |

⟹ **$\gamma_k\ne0$ 对 $k\ne0$**，故 $Y_{\mathsf V}$ **不是局部算子**。（闭式：$\gamma_0=p+\dfrac{(1-p^{-1})^2}{1-p^{-3}}$，与表中 $p=2$ 的 $2+\tfrac{0.25}{0.875}=2.285714$ 逐位相符。）

### 7.3 判定

**定理 10（Sonin 强形式判否）** `THM`
对 $\mathsf V_f\ne\emptyset$，**不存在** $\lambda_0>0$ 使 $[\mathcal W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]=0$ 对一切 $\lambda>\lambda_0$ 成立。
**证明** 若成立，由推论 2.2（无条件，只用支集）$Y_{\mathsf V}$ 必局部；但由定理 9，$Y_{\mathsf V}$ 含非零的 $\gamma_kY_\infty D_p^k$（$k\ne0$），其核支在 $u=p^ku'$ 上，取 $f,g$ 分别支在不交的小区间 $I$ 与 $p^{k}I$ 内即得 $\langle g,Y_{\mathsf V}f\rangle\ne0$（其余 $k'\ne k$ 项在该对支集上为零，$k'=0$ 项亦然）。矛盾。$\blacksquare$

> ⛔ **audit_seven 判定为「不通过强形式」。** 这**印证**了 `A-ANSATZ-LOCALITY-GENERAL` 命题 C 的预言，但**本文的证明不依赖 `UNVER-PEETRE-LOCALITY`**（不用 Peetre 定理），故它是一条**无条件**的判否，且比命题 C 更弱也更干净（只要「局部」，不要「二阶微分算子」）。
> ★ **同时它给出一条新的、正面的结构信息**：**非局部性不是弥散的，它精确地坐在 $\Gamma$-轨道上，振幅是显式的 $\gamma_k$**（式 (7.1)）。这把 M13 的定性判词升级为定量式子：
> - $k=0$ 项 $\gamma_0Y_\infty$ 是「局部的那一半」，$\gamma_0=p+\frac{(1-p^{-1})^2}{1-p^{-3}}\sim p$；
> - $k\ne0$ 项是「有限位付的账」，其振幅按 $|k|$ 指数衰减（$\gamma_{k}\asymp q^{|k|}$，$k>0$；$k<0$ 侧由 $c_{-1}$ 主导）。
> **⟹ 「半局部化必然破坏 M3」现在有了一个可计算的度量：$\sum_{k\ne0}|\gamma_k|/|\gamma_0|$。**

### 7.4 弱形式（B1.4(ii)）未判

本文**不**判定 $\mathcal W_{\lambda,\mathsf V}$ 的负谱部分是否与 $\mathcal S_\lambda(X_{\mathsf V},\alpha)$ 差有限维。理由：判据（`A-WEAK-SONIN-PHASE` 的共同边界相位）的两个入口已被两次判否（`A-SEMILOCAL-HAS-BANDS`、`A-FLOQUET-NO-BLOCK`），而本文不引入新的判据。**这是 NEXT 的第一项。**
⚠️ 注意：那两次判否针对的是 **CCM24 的候选** $-\mathsf G^2+\lambda^2N_{\mathsf V}$ 的链（$a^{\mathsf V}_n$ 的 $\sqrt n$-共振）；本文的候选**不是**那条链（定理 7(ii)），故 `A-SEMILOCAL-HAS-BANDS` 的禁带论证**不能照搬**，须另算。**不得假定它适用，也不得假定它不适用。**

---

## 8. 六项一致性检验、伪归约检验与优先权核查

### 8.1 `07-UPGRADE` §2 步骤 4 的六项

| 检验 | 本对象 | 结论 |
|---|---|---|
| **C-1 退化** | $\mathsf V=\{\infty\}$ 时 $\mathcal W_{\lambda,\{\infty\}}=W_\lambda$ **逐字相等**（定理 1(iii)，数值 $10^{-11}$） | ✅ **通过**，且是等式 |
| **C-2 数量** | 谱离散、$\nu_n\asymp n$，Weyl 阶与阿基米德同（定理 6 的双边界） | ✅ 通过（**但这不是零点计数**——见下方 ⚠️） |
| **C-3 非空** | $T_{\mathsf V}\notin W^*(\mathsf G)$（定理 7(i)）；谱非等差，故不是数算子的仿射函数（定理 7(ii)）；谱随 $\mathsf V$ 变（定理 7(iii)） | ✅ **通过**，三条独立 |
| **C-4 非循环** | 构造只用 $|\cdot|_{\mathsf V}$ 与 $F_{\mathsf V}$；全文不引用任何关于零点的知识 | ✅ 通过 |
| **C-5 位无关** | ⚠️ **本对象刻意不位无关**。C-5 是对**候选 $H^1$（绝对对象）**的要求（`CCM24-T4.6` 是样板）；本对象是**算子**，它必须看见 Euler 因子才有内容 | ✅ 不适用（已声明） |
| **C-6 已知不容** | 与 `CONFLICT-GENUS` 无关（不涉亏格）；与 `A-NO-COMMUTATION` 不冲突（那是另一个算子）；与 `A-WEILREP-ONLY-POLY-G` 不冲突（范围之外，§2.2） | ✅ 通过 |

> ⚠️ **C-2 的一句限界**：本文**没有**把 $\mathcal W_{\lambda,\mathsf V}$ 的谱与 $\zeta$ 的零点作任何比较，也不主张两者有关。C-2 在此只检验「算子有谱且阶数正确」。

### 8.2 `00-CORE` §0.6 的两条

- **(i) 独立性**：构造链 $|\cdot|_{\mathsf V}\to F_{\mathsf V}\to(X_{\mathsf V},Y_{\mathsf V})\to\mathcal W_{\lambda,\mathsf V}$ 逐步只用 adele 的自带结构；对**任意**有限位集成立，与 $\zeta$ 无逻辑联系。**通过。**
- **(ii) 与已知定理等价**：本文的目标（造一个算子、算其谱、判其局部性）不与任何已知定理等价。**通过。**

### 8.3 M13／M14 的事前排查（`05-MECHANISMS` 要求的顺序）

- **M13（先查，一个素数就发作）**：本文的对象**触发了 M13 的判据但通过了**——理由在 §2.2：M13 的论证是 $\mathrm{Ad}$(环面) 不变性，只约束 $U(\mathfrak{sl}_2(\mathbb R))$；adele 版的 $X_{\mathsf V}$ 靠乘积公式取回不变性。**这是 M13 的第一个已知例外，应写入该条的「失效条件」栏。**
- **M14（两个素数才发作）**：本文**不**要求对一族 $\Gamma_+$-指标的量同时逼近；定理 6 的界是**乘积形式**的 $\sup/\inf$，逐素数独立，$r\ge2$ 只是把常数相乘。故 **M14 不适用**。⚠️ 但 $\mathsf V_f=\{2,3\}$ 的界已宽到 $[0.0353,159.6]$——**常数随 $r$ 迅速劣化，这是 M14 的近亲**，若日后要一致于 $\mathsf V$ 的陈述，须在此处重查。

### 8.4 优先权核查（`99-LOG-FROZEN` 的纪律）

| 成分 | 是否新 | 依据 |
|---|---|---|
| 定理 1（$W_\lambda$ 的 Heun 形状） | **对本语料是新的；对文献不是。** 代数 Heun 算子与「band–time limiting 的交换算子」是 Grünbaum–Vinet–Zhedanov（Comm. Math. Phys. **364** (2018)；arXiv:1711.07862）的框架，prolate 是其原型实例 | 全库 `Heun` 只出现两次（皆为「prolate 是 Heun 方程的合流」），`bispectral` 只出现在档案参考文献 `[CGYZ]` 中；`91-SOURCES` §C 的 prolate 一行**未收** Grünbaum／CGYZ——**这是一处应补的文献缺陷** |
| 定理 2（边界判据） | 不新（Perline／GVZ 的初等核心），但此处自足证明，且**推论 2.2 的「局部性」形式无条件**，不经 Peetre | 同上 |
| 「adele 调和振子」这一对象 | **部分已有**：Dragovich 等的 adelic quantum mechanics 中有 $\bigotimes_v$ 形式的 adele 调和振子（hep-th/0402193、hep-th/0404160、quant-ph/0005027），但**在 $L^2(\mathbb A)$ 上、无 $\Gamma$-商、无 $K$-不变约化、与 prolate／Sonin 无关** | 网络核查 2026-09-17 |
| 定理 3（乘积公式给出 $\Gamma$-不变性，从而下降到 $X_{\mathsf V}$） | **未找到先例** | — |
| 定理 4（舞台形式 $Y_{\mathsf V}=\Psi_{\mathsf V}Y_\infty\Psi^*_{\mathsf V}$，$\psi_{\mathsf V}=$ 有限函数方程相位） | **未找到先例** | — |
| 定理 6、9、10 | **未找到先例** | — |

⛔ **本节是核查结果，不是主张。** 本语料不做文献版本校核（`00-CORE` §5）；上表的「未找到先例」只表示 2026-09-17 的检索未命中，**不得当作新颖性证明**。

---

## 9. CLAIM 的终稿判定

| CLAIM | 判定 | 状态 |
|---|---|---|
| **1** 阿基米德 Heun 形式 | ✅ **成立**（定理 1），并**补一句**：系数由定理 2 唯一逼出 | `THM` |
| **2** 下降；$\lambda^2X$ 的来源 | ✅ **成立**（定理 3 ＋ §2.2） | `THM` |
| **3** 第二候选 $\mathcal W_{\lambda,\mathsf V}$ | ✅ **成立**（定义 ＋ audit_one、audit_two、audit_four） | `THM` |
| **4** 舞台形式与幺模相位 | ✅ **成立**（定理 4），并查明 $\psi_{\mathsf V}=(\text{$\theta_{\mathsf V}$ 的相位})^2$ | `THM` |
| **5** 二次型 $=$ adele 不确定性泛函 | ✅ **成立**（定理 5） | `THM` |
| **6** 紧预解式与双边界 | ✅ **成立**（定理 6），常数显式 | `THM` |
| **7** 非平凡性与位依赖 | ✅ (i) `THM`；(ii)(iii) `NUM`（谱非等差、$\nu_0$ 随 $\mathsf V$ 变） | `THM`＋`NUM` |
| **8** Sonin 验收判定 | ✅ **已判定：强形式判否**（定理 10），且判否**无条件**（不用 `UNVER-PEETRE-LOCALITY`）；附带产出非局部性的显式 $\Gamma$-展开 (7.1) | `THM` |

**⛔ 本文写在头部而终稿判否的自我论断：无。** 但有两处**头部未预见**的发现，须记明：
1. **命题 8**（候选与分次 $F_{\mathsf V}$ 交换，故两条截断条件是同一条）——头部没写，是推导中出现的。
2. **式 (7.1) 的 $\Gamma$-展开**——头部只打算「判定」，实际得到的是**非局部性的定量结构**。这比判定本身更有价值。

---

## 10. 合规声明（`00-CORE` §0.2）

**本文不作任何关于 RH 的论断。** 逐条清单：

- §1–§5、§7 的全部定理（定理 1–6、命题 8、定理 9、10）：**依赖链上非 `THM` 输入为空**。所用的只有档案 (P1)(P5)(P6)(P7)(P10)(P11)(P14) 的**定义**、`CCM24-T1-S4` 定理 1(iii)(iv)（`THM`）、`CCM24-ALG`／`CCM24-ALG-N`／`CCM24-P5.1`（`THM`），以及经典事实（Mellin–Plancherel、Friedrichs 延拓、min–max）。
- 定理 7(ii)(iii)：**`NUM`**（截断上界的谱隙与 $\nu_0$）。**不得由它推出「$\mathcal W_{\lambda,\mathsf V}$ 的极限谱非等差」**——那是 M11 的禁区。
- §7.4：**未判**。
- **本文不使用** `UNVER-PEETRE-LOCALITY`、`theorem_forty_six`、`A-LOCAL-N-IS-MP`（`CONJ`）、`A-ANSATZ-LOCALITY-GENERAL`（`THM-COND`）作为前提；它们只在 `note` 中作对照。

**状态：本文的主结论（`A-ADELIC-HEUN-CANDIDATE`）是 `THM`。它不是关于 RH 的陈述，也不蕴含任何关于 RH 的陈述。**

---

## 11. 本文**不**做、且不得由本文推出

- ⛔ **不主张 $\mathcal W_{\lambda,\mathsf V}$ 与 Weil 正性、与 $\zeta$ 的零点有任何关系。** 本文没有计算过任何零点，也没有比较过任何计数函数。
- ⛔ **不主张 B2 已完成。** B2 的 GOAL 是「内蕴的表示论定义」；本文交付的是一个**内蕴的、adele 的**定义，其表示论内容是「附属于 $\omega(N(\mathbb A_{\mathsf V}))''$ 与 $\omega(\bar N(\mathbb A_{\mathsf V}))''$」——**这比 `CCM24-P5.1` 的「包络代数元」弱**（后者是 $U(\mathfrak{sl}_2)$ 的元素，前者只是 von Neumann 代数的附属算子）。**弱在哪里必须记清**：本文没有给出 $\mathcal W_{\lambda,\mathsf V}$ 在任何李代数中的表达式，因为由 `A-WEILREP-ONLY-POLY-G` 那是不可能的。
- ⛔ **不推翻 `A-WEILREP-ONLY-POLY-G` 或 M13。** 只指出其范围，并给 M13 补一条失效条件。
- ⛔ **不主张 $\mathcal W_{\lambda,\mathsf V}$ 是「那个」第二候选。** CCM24 宣告的是经 Weil 表示的构造；本文证明字面构造不可能（`theorem_forty_six`，已有），并给出一个**不同的**内蕴构造。二者是否相关未知。
- ⛔ **不得把定理 7(ii)(iii) 的 `NUM` 读成极限陈述**（M11）。
- ⛔ **不碰** `UNVER-PEETRE-LOCALITY`、`UNVER-LIMIT-CIRCLE-EXTENSION`、`theorem_forty_six`；不碰 B1.4(ii) 的弱形式数值。

---

## 12. 索引与卡片改动

| 动作 | 记录 |
|---|---|
| **新建** | `A-HEUN-FORM-ARCH` `THM`（定理 1＋2＋推论 2.1/2.2） |
| **新建** | `A-ADELIC-HEUN-CANDIDATE` `THM`（定理 3＋定义＋定理 4＋5＋命题 8） |
| **新建** | `A-CANDIDATE-SPECTRUM` `THM`＋`NUM`（定理 6＋7） |
| **新建** | `A-CANDIDATE-NONLOCAL` `THM`（定理 9＋10） |
| **改 `note`（锐化，不改状态）** | `CCM24-GAP-WEILREP`：缺口「$\lambda^2X$ 的来源」现有一个候选来源（adele 的 $X_{\mathsf V}+Y_{\mathsf V}$），但它不是数算子，且通不过 Sonin 强形式 |
| **改 `note`** | `CCM24-ALG`：补第二种读法（$(X,Y)$ 的代数 Heun 算子）与系数的唯一性 |
| **改 `note`** | `CCM24-P5.1`：补一句——「单位点现象」是对**李代数**读法说的；$(X,Y)$ 读法在 adele 上存活 |
| **改 `note`** | `A-THETA-MULTIPLIER`：第四种用法（$\psi_{\mathsf V}=(\arg m_{\mathsf V})$ 的平方相位 $=$ 第二候选的散射相位） |
| **改 `note`** | `A-ANSATZ-LOCALITY-GENERAL`：其命题 C 的预言被一个**无条件**证明独立印证（定理 10）；且本文给出非局部性的显式 $\Gamma$-展开 |
| **`05-MECHANISMS` M13** | **新增「失效条件」栏**：$\mathrm{Ad}$-论证只约束 $U(\mathfrak{sl}_2(\mathbb R))$；adele 化的乘法算子靠乘积公式取回 $\Gamma$-不变性 |
| **`91-SOURCES` §C** | prolate 一行补入 Grünbaum；新增 Grünbaum–Vinet–Zhedanov 与 Casper–Grünbaum–Yakimov–Zurrián（档案 `[CGYZ]` 已有，语料层遗漏） |
| **卡片 `04-PROBLEMS` B2** | 重写：GOAL 保留；**「未被排除的四条」中的第 (1) 条已交付一个无界（附属）版本**；新增 STATUS、KNOWN、CRUX 的更新与 NEXT |
| **登记簿** | 新增 `theorem_sixty_one`（本文的 H4(iv)：`CCM24` 定理 1(iv) 的转录「在 $V_{\mathsf V}$ 下 $F_{\mathsf V}$ 变成 $s\mapsto-s$」承重于定理 4，须回原文核一手） |

---

