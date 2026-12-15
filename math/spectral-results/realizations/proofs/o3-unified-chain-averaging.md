# O3：一般有限 P、σ>0 的多谱线调制 prolate 链——统一二阶平均与亏指数二择一

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 14，均已处置，见 §11）；最终独立增量复核 PASS。

本地子命题 O3-UNIFIED-CHAIN-AVERAGING。正式基线 audit_twenty_seven。本文件只处理原 UNVER-C-PROLATE-REALIZATION 子问题 (i) 中的 O3 部分：一般有限 $\mathcal P$、$\sigma>0$ 的原有限支撑序列算子 $W=-J_\sigma^2+\rho^2N+cI$（$\rho$、$c$ 保持阿基米德规范）的极小算子沿两条 Fourier 子扇区链的亏指数。本次记录在 O3 的候选方向中选择 (b)（多主频调制的二阶平均），并核对 Γ 约化与 σ 参照；候选 (a) 经核对已被 O2 定理 B 覆盖（§3）；候选 (c)（自伴延拓的边界数据）本次记录不处理，留作 O3 的后续子命题（§10）。不处理原截断 $E_NWE_N$（O4），不执行 Z1。复用正式 THM：C-ARCH-JACOBI、A-CHAIN-IS-CCM24-27、S-HERMITE-DEFICIENCY、CM22-L1.1 与经典清单条目 CLASSIC-JacobiDeficiency；复用本地已审成果 O1、O2（引理 3.1，§4 的定义与引理，定理 A 的证明步骤，§6.2 的 (21)(22)，引理 6.3 的证明，O2 (31)(32)，引理 7.1，推论 7.1′，命题 7.2(b) 的证明），不重证它们；T1–T11、V1–V3、J1–J3 已审成果不重证。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

记号约定：「O2 (k)」指 O2 证明文件 [route-c-o2-modulated-chain-averaging.md](o2-modulated-chain-averaging.md) 的式 (k)，「O2 引理 x」「O2 定理 A」等同理；本文件自己的式号不加前缀。

## 0. 结论一览（准确量词）

1. **Γ 约化与 σ 参照（核对，已被覆盖）。** 引理 3.1′：对一切有限 $\mathcal P$ 与 $\sigma>0$，权 $w_{\mathcal P,\sigma}$ 是正的偶函数、各阶矩有限，故 $b_n=0$、$a_n>0$，O2 引理 3.1 逐字适用：$T_0=T^0\oplus T^1$，每条链的亏指数为 $(0,0)$ 或 $(1,1)$，$T_0$ 的亏指数为两者之和。引理 3.2：阿基米德参照 $\alpha_m(\sigma)=\sqrt{(m+1)(m+\sigma)}$（C-ARCH-JACOBI）满足 $\alpha_m(\sigma)\in m+\frac{1+\sigma}2+\mathcal S^{-1}_\infty$、$\mathcal Q(\alpha(\sigma))\in1+\mathcal S^{-1}_\infty$；链势主阶 $Q_j=\kappa j+O(1)$、$A_j=4j^2(1+\mathcal S^{-1}_\infty)$、标度系统的行列式 $(1-\frac1j)^{3/2}$ 与尾指数 $-\frac34$ 都与 $\sigma$ 无关；并且 $\alpha(\sigma)-\alpha(\frac12)\in\mathcal S^0_\infty$。因此候选方向 (a)（把 O2 定理 A、B 推广到参照 $\alpha(\sigma)$，含阿基米德链本身）已被 O2 定理 B 覆盖：该差是 O2 (H3) 允许的零频结构项。推论 7.1（阿基米德 σ 链对一切 $\sigma>0$、$\lambda>0$ 两链极限圆）只作为直接推论记录，不作为新成果。

2. **精确恒等式（本地新证，初等）。** 对任意实序列 $f,d$ 与 $m_j=2j+r$，记 $g_j:=d_{m_j-1}-d_{m_j-2}$、$h_j:=d_{m_j}g_{j+1}$，则 (I1) $\Phi(f,d)_{m_j}=f_{m_j}g_{j+1}-f_{m_j-1}g_j$，(I2) $\Phi(d,d)_{m_j}+g_j^2=h_j-h_{j-1}$（引理 4.1）。于是链势里 $O(j^{3/2})$ 的部分是加权离散导数 $s_j(\Pi_j-\Pi_{j+1})$ 加 $O(\sqrt j)$ 的修正 $\mathfrak b_j$（(20)(21)），$O(j)$ 的二次部分除 $-g_j^2$ 外是精确的离散导数。

3. **定理 A″（带均值剪切、任意有限频率集的抽象二阶平均，本地新证）。** O2 定理 A 中的单余弦剪切换为任意 $\Pi\in\mathcal T^0_1$（有限频率集，不要求任何非共振条件，允许非零均值），有效刚度为 $k_j=1+\langle\varrho\rangle_j+\langle(S\Pi)^2\rangle_j-\langle S\Pi\rangle_j^2$。(i) $k_\infty>0$ 时，一切解满足 $|W_n|\le K_\tau n^{-\beta+c_A\mathfrak u+\tau}$（$\mathfrak u$ 为无结构 $O(\mathfrak u/j)$ 项的常数）；(ii) $k_\infty<0$ 且行列式另有下界 (A6⁻) 时，对任意大小的无结构 $O(\mathfrak u/j)$ 项与每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$，存在解满足 $|W_n|\ge c_1e^{c_2\sqrt n}$。

4. **定理 B′（多谱线调制链的亏指数二择一，本地新证）。** 设 $\sigma>0$，$a_m>0$，大 $m$ 时
$a_m=\alpha_m(\sigma)+\sqrt m\sum_{l=1}^LC_l\cos(\Omega_lm+\varphi_l)+e_m+t_m$，其中 $\Omega_l\in[0,\pi]$ 两两不同而**不受任何其他限制**（允许链变量中的一切共振：$\Omega_l+\Omega_{l'}=\pi$、$\Omega_l=\frac\pi2$、$\Omega_l\in\{0,\pi\}$），$e$ 为有限频率三角符号列加上确界不超过 $\eta$ 的无结构实序列，$t$ 有界且 $\sum m^{-1/2}|t_m|<\infty$。记 $C_\pi$ 为 $(-1)^m\sqrt m$ 的系数（$\Omega_l=\pi$ 那条线的 $C_l\cos\varphi_l$，没有这条线时为 $0$）。则对一切 $\lambda>0$，有效刚度**精确地**为
$$k_\infty=1-\frac{8C_\pi^2}{\kappa}=1-\frac{C_\pi^2}{2\pi\lambda^2},$$
且：(i) 若 $C_\pi^2<2\pi\lambda^2$，两条链上链方程 (3) 的一切解为 $O(j^{-3/4+c_*\eta+\tau})$（任意 $\tau>0$），$c_*=4(1+\varkappa_V)\mathfrak c^3$ 由 (18) 给出；$c_*\eta<\frac14$（特别地 $\eta=0$）时两链极限圆，$\mathrm{def}(T_0)=(2,2)$。(ii) 若 $C_\pi^2>2\pi\lambda^2$，则对任意有界的无结构实序列（$\eta$ 不必小），两链极限点，$\mathrm{def}(T_0)=(0,0)$，$T_0$ 本质自伴。(iii) 临界情形 $C_\pi^2=2\pi\lambda^2$ 本文件不判定。机制：(I2) 给出的一阶均值移位 $-\langle g^2\rangle_j/(\kappa j)$ 与精确剪切产生的 Kapitza 项 $\langle(S\Pi)^2\rangle_j=\langle g^2\rangle_j/(\kappa j)+O(j^{-1})$ 对一切频率配置**恒等抵消**；只剩交错线产生的均值剪切 $\mu_\infty=2\sqrt2(-1)^rC_\pi/\sqrt\kappa$，$k_\infty=1-\mu_\infty^2$。

5. **推论 7.2、7.3（本地新证）。** O2 定理 B（单线、$4\Omega\notin2\pi\mathbb Z$）与 O2 命题 7.2(c)(d)（交错调制）是定理 B′ 的特例。定理 B′ 不需要非共振假设：O2 定理 B 的结论 $k_\infty=1$ 在 $\Omega\in\{0,\frac\pi2\}$ 仍成立（$\Omega=\frac\pi2$ 时 O2 注 7.3 只核对了首项），只在 $\Omega=\pi$ 处改为 $k_\infty=1-8C_\pi^2/\kappa$，与 O2 命题 7.2 一致；O2 §0 第 4 条所说「非共振条件不可整体删去」指的正是结论 $k_\infty=1$ 在 $\Omega=\pi$ 处失效，二者不矛盾。频率关系 $\Omega_2+\Omega_3=\pi$、$\Omega_5+\Omega_{3/2}=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$、$2\Omega_2=\Omega_7$（A-RESONANCE-FREQ-ARITH、A-FREQ-IS-GUDERMANN）不产生额外均值：只要没有 $\pi$ 线，任意有限多条谱线的代理链对一切 $\sigma>0$、$\lambda>0$ 两链极限圆。

6. **推论 8.1（实际 $(\mathcal P,\sigma)$ 的条件式，THM-COND）。** 若实际 $a_m(\mathcal P,\sigma)$ 满足有限谱线输入 $(\mathrm S_{\mathcal P,\sigma})$（§8），则 $C_\pi^2<2\pi\lambda^2$ 时 $\mathrm{def}(T_0)=(2,2)$；若满足其弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ 且 $C_\pi^2>2\pi\lambda^2$，则 $\mathrm{def}(T_0)=(0,0)$；没有 $\pi$ 线时对一切 $\lambda>0$ 为 $(2,2)$。A 路线频率律（`CONJ`，只在 $\sigma=\frac12$ 登记）的频率 $\Omega_\gamma=4\arctan\gamma-\pi$ 满足 $|\Omega_\gamma|<\pi$，不落在 $\pi$。

7. **限制（严格部分与 `NUM` 读数分开）。** 引理 8.2（严格）：若 $a_m-\alpha_m$ 与一个由无穷多条非零、振幅绝对可和、频率在 $(0,\pi)$ 内两两不同的谱线组成的 $\sqrt m$ 分量之差在尾部有界，则 $(\mathrm S_{\mathcal P,\sigma})$ 与其弱形式都不成立。A 路线的选择规则（A-CLOSURE-DEFECT，`NUM`；A-JACOBI-RESONANCE 的 ⛔ 更正）对 $|\mathcal P|\ge2$ 登记了趋于 $1$ 的近 1 族 $p^a/q^b$，振幅随高度递减。若其中无穷多条振幅非零、振幅绝对可和，并且 $a_m-\alpha_m$ 与全部谱线之和的差在尾部有界（后一条即 A-JACOBI-RESONANCE（`CONJ`）的「$+O(1)$」形式，本身未证），则由引理 8.2，推论 8.1 对 $|\mathcal P|\ge2$ 的前提不成立，需要无穷谱线版本的定理 B′（§10，未证）；在这些前提确立之前，只能说 $(\mathrm S_{\mathcal P,\sigma})$ 对 $|\mathcal P|\ge2$ 可能不成立。$\sigma\ne\frac12$ 时语料没有频率律，$(\mathrm S_{\mathcal P,\sigma})$ 没有证据。

**文献定位。** 「本地新证」指本文件给出的完整证明，不主张文献优先权（对外写「据我们所知」，与 04-ROUTE-C 及 A-JACOBI-RESONANCE 的优先权核查口径一致）。定理 A″ 属于离散 Harris–Lutz／Benzaid–Lutz 型平均方法，双曲情形用的是标准的锥（二分）论证；(I1)(I2) 是初等代数恒等式。本文件不引用、也不依赖未经直读的文献。

**未证断点。** $(\mathrm S_{\mathcal P,\sigma})$ 本身（$\mathcal P=\{2\}$、$\sigma=\frac12$ 时其单线情形即 O2 的 (S)）；$|\mathcal P|\ge2$ 时可能需要的无穷谱线版本；临界情形 $C_\pi^2=2\pi\lambda^2$；O3 的自伴延拓边界数据（候选 (c)）。O3 由 `not_started` 记为 `partially_proved`，本地子命题 O3-UNIFIED-CHAIN-AVERAGING 经独立复核后记为 `reviewed`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

## 1. 目标、对象与范围

### 1.1 原对象

按 04-ROUTE-C.md §C.1–§C.2，对有限素数集 $\mathcal P$ 与 $\sigma>0$，
$$
\mathcal L_{\mathcal P}(s)=\pi^{-s/2}\Gamma(s/2)\prod_{p\in\mathcal P}(1-p^{-s})^{-1},\qquad
w(t):=w_{\mathcal P,\sigma}(t)=|\mathcal L_{\mathcal P}(\sigma+it)|^2 .
\tag{1}
$$
$p_n(t;\sigma)$ 为 $w(t)\,dt$ 的实正交归一多项式（首项系数为正），$J_\sigma$ 为乘法算子 $t$ 在基 $\{p_n\}$ 下的 Jacobi 矩阵：$J_{n,n+1}=J_{n+1,n}=a_n:=a_n(\mathcal P,\sigma)$，对角元 $b_n$；$Ne_n=ne_n$。阿基米德参照 $a_n(\varnothing,\sigma)=\alpha_n(\sigma):=\sqrt{(n+1)(n+\sigma)}$（C-ARCH-JACOBI）；下文固定 $\sigma$ 时简写 $\alpha_n$。参数保持阿基米德规范（§C.2：「本册的辅助变形保持 $\rho,c$ 不随 $\sigma$ 改变」）：
$$
\rho^2:=8\pi\lambda^2,\qquad c:=2\pi\lambda^2-\tfrac14,\qquad \kappa:=2\rho^2=16\pi\lambda^2,\qquad \lambda>0 .
\tag{2}
$$
$W:=-J_\sigma^2+\rho^2N+cI$ 作用在 $c_{00}$ 上；$b_n=0$ 时（引理 3.1′）其非零矩阵元为 O2 (3)。$T_0$ 为 $W|_{c_{00}}$ 的闭包（原有限支撑序列上的极小算子）。主计划对 O3 的要求是：一般有限 $\mathcal P$、全部 $\sigma>0$ 的亏指数及清楚指定的自伴延拓数据，完整参数范围；只证紧参数区域或小扰动范围时单列部分成果。本文件只处理亏指数，对实际 $(\mathcal P,\sigma)$ 只得条件式。

### 1.2 已覆盖与准确承载

- O1（本地 reviewed）：$\mathcal P=\varnothing$、$\sigma=\frac12$ 时序列模型与 CM22 指定 $W_{sa}$ 的偶扇区字典，$(1,1)+(1,1)=(2,2)$；$W_{sa}$ 偶部为 $\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b,\Gamma b\}$，边界条件为链上的 Wronskian 极限条件。本文件只在推论 7.1 的相容性说明与 §10 的候选 (c) 中引用。
- O2（本地 reviewed）：$\mathcal P=\{2\}$、$\sigma=\frac12$。引理 3.1（只用 $b_n=0$、$a_n>0$）；§4 的符号类、三角类与差分演算（定义 4.1–4.2、注 4.2′、引理 4.3–4.5）；定理 A（单余弦剪切 $\Pi_j=\varpi\sin(\theta j+\psi-\theta/2)$，要求 $\theta\notin\pi\mathbb Z$）；定理 B（单线、$4\Omega\notin2\pi\mathbb Z$，$k_\infty=1$，$c_*=8(1+|C|/(\lambda\sqrt{2\pi}))^3$）；引理 6.3 与 O2 (31)(32)；引理 7.1 与推论 7.1′；命题 7.2（交错调制，$C^2\gtrless2\pi\lambda^2$）；注 7.3（$\Omega=\frac\pi2$ 只核对首项，推广留作 O3 候选 (b)）；推论 8.1（单频代理链）、8.2（以 (S) 为输入的条件式）、8.3（只用定性渐近信息的 O-C 比较被阻断）。本文件推广定理 A、B 与命题 7.2，复用上述引理与证明步骤（含 §6.2 的 (21)(22) 与引理 4.5），不重证。
- C-ARCH-JACOBI（THM）：$\mathcal P=\varnothing$、一切 $\sigma>0$，$a_n^2=(n+1)(n+\sigma)$。
- A-CHAIN-IS-CCM24-27（THM）：链公式、每链至多 1、Kato 稳定性论证不可用（Jordan 盒临界情形）、$\Gamma=F_{\mathsf V}$。该记录在 $\sigma=\frac12$ 的半局部图景中写成；本文件的引理 3.1′ 另有自含证明，不依赖它。
- S-HERMITE-DEFICIENCY、CM22-L1.1（THM）：$\mathcal P=\varnothing$、$\sigma=\frac12$ 时四条 mod-4 Hermite 链各为 $(1,1)$。不覆盖 $\sigma\ne\frac12$。
- A-JACOBI-RESONANCE（CONJ）：name 字段（该记录的 note 称之为 concl）为 $a^{\mathsf V}_n-a^\infty_n=\sqrt n\sum_{\gamma\in\Gamma_+,\gamma>1}C_\gamma\cos(\Omega_\gamma n+\varphi_\gamma)+O(1)$，$\Omega_\gamma=4\arctan\gamma-\pi$（concl 字段本身是频率律的驻相推导与数值）；只在 $\sigma=\frac12$（$a^\infty_n=\alpha_n(\frac12)$）登记。⛔ 更正（2026-09-13，引 A-TWO-CYCLIC-VECTORS）：concl 的求和范围太宽，$\sqrt n$ 分量由 $\mathrm{sf}(\Gamma_+)$（$(3^r-1)/2$ 个频率）承载，$r\ge2$ 时另加近 1 族 $p^a/q^b\to1$；频率律不受影响。note (c)：$C_2$ 的两种拟合设计值（只含 $n^{1/2}$ 列 $0.6518/0.6509$，每频三幂 $0.669$），哪一种估计振幅未定（UNVER-C2-CONSTANT-SPLIT，OPEN）。note (d)：concl 中的 $O(1)$ 含二次谐波 $B_p\cos(2\Omega_pn+\psi_p)$，$B_2=0.188$、$B_3=0.035$，其余 $O(n^{-1/2})$（O2 已登记其字面形式与 J2 不相容的勘误线索，留 Z1）。note 末段的优先权核查：对外写「据我们所知」。
- A-CLOSURE-DEFECT（NUM）：选择规则——单素数在 $\Gamma_+$ 频率中只在 $\gamma=p$ 共振；更正：另有 $2\Omega_p$ 处的 $O(1)$ 二次谐波（不是 $\Gamma_+$ 频率，$2\Omega_2=\Omega_7$）；$\{2,3\}$ 的振幅：$2$ (0.570)、$3$ (0.280)、$6$ (0.267)、$3/2$ (0.265)、$4/3$ (0.170)、$9/8$ (0.045)、$32/27$ (0.016)，其余 $<0.002$；读法：初级集 $\{p,q,pq,q/p\}$ 加 $\log q/\log p$ 的渐近分数与中间分数给出的丢番图序列，振幅随高度递减。
- A-FREQ-IS-GUDERMANN（THM）只关于驱动项 $\mathcal C^{(k)}_{nn}$：$\Omega_\gamma=2\,\mathrm{gd}(\log\gamma)$，$\Omega_{1/\gamma}=-\Omega_\gamma$，$\Omega_\gamma\uparrow\pi$，$\Omega_2+\Omega_3=\pi$，$2\Omega_2=\Omega_7$。A-RESONANCE-FREQ-ARITH（THM）：$\Omega_2+\Omega_3=\pi$、$\Omega_5+\Omega_{3/2}=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$ 是 Gauss 整数分解。本文件只把这些作为频率关系的例子；$|\Omega_\gamma|<\pi$ 由 $\arctan$ 的值域直接得到。
- A-DEFICIENCY-NUM、A-SEMILOCAL-HAS-BANDS（NUM）：真链在 $n\le10^3$ 的极限圆迹象（含 $\{2,3\}$）；禁带的直接测量。A-DEFICIENCY-NUM 的 concl 写明「NOT A PROOF: a proof needs the second-order (averaged) effect of the oscillatory perturbation on the Jordan-box discrete WKB asymptotics」。
- BLOCKED-A-FLOQUET-BLOCK（WARN）、A-FLOQUET-NO-BLOCK（NUM）：Floquet 块转移的可用块长是丢番图的，真链上不存在（$\{2,3\}$ 要 $q=43743$）。
- UNVER-RESONANCE-LAST-STEP（OPEN）：单素数共振律余下一步 (a)(b)(c)，只给 concl 的「$+O(1)$」形式。

### 1.3 本文件证明什么、不证明什么

证明：引理 3.1′、3.2（核对）；引理 4.1（(I1)(I2)）；定理 A″ 与引理 5.1（锥）；引理 6.1′、6.2′、6.3′；定理 B′；推论 7.1–7.3；推论 8.1 作为以 $(\mathrm S_{\mathcal P,\sigma})$ 为显式输入的条件式；引理 8.2。不证明：$(\mathrm S_{\mathcal P,\sigma})$；任何关于实际 $a_m(\mathcal P,\sigma)$ 的新渐近；临界情形；无穷谱线；自伴延拓的选择与边界数据；原截断行为。数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它；其余只用于定位、比较或数值对照。

| 记录或成果 | 状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md；Akhiezer 第 1、4 章；Schmüdgen 第 6 章 | 亏指数为 $(0,0)$ 或 $(1,1)$；$(1,1)$ 当且仅当 $\sum\lvert P_k(i)\rvert ^2<\infty$ | 是（引理 3.1′、定理 B′，经 O2 引理 3.1、7.1） |
| von Neumann 延拓理论 | 背景 | — | 亏指数相等时存在自伴延拓 | 是（只经 O2 引理 7.1） |
| 04-ROUTE-C.md §C.1–§C.2 | 正文 | 第 18–26、113–125 行 | 权 (1)、参数 (2) 及「$\rho,c$ 不随 $\sigma$ 改变」 | 是（对象定义） |
| C-ARCH-JACOBI | THM | [Gamma／Jacobi 输入](../inputs/classical-inputs.md) §2（`C-ARCH-JACOBI`） | 一切 $\sigma>0$ 的 $\alpha_n(\sigma)$ | 是（引理 3.2、定理 B′ 的参照、推论 7.1） |
| O2 引理 3.1、§4（含引理 4.5）、定理 A 证明、§6.2 的 (21)(22)、引理 6.3 证明、(31)(32)、引理 7.1、推论 7.1′、命题 7.2(b) 的证明 | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 分链、演算与指标加倍、平均步骤、一阶系统与标度、矩阵元展开、极限点判据、交错例 $\hat e$ 的类属 | 是（命题 7.2(b) 的证明只承重推论 7.2(b)） |
| O2 定理 B、命题 7.2(c)(d)、注 7.3、推论 8.1、8.2、8.3 | 本地 reviewed | 同上 | 被推广或包含的结论；O-C 阻断 | 否（推论 7.2、7.3 与 §8 的比较；推论 8.3 只在 §2（audit_five 行与路线说明）、§8 注 8.3 与 §10 的路线排除中引用） |
| O1 | 本地 reviewed | proofs/route-c-o1-archimedean-sequence-dictionary.md | $\sigma=\frac12$、$\mathcal P=\varnothing$ 的字典与边界条件 | 否 |
| A-CHAIN-IS-CCM24-27 | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | 链公式、Kato 不可用 | 否 |
| S-HERMITE-DEFICIENCY、CM22-L1.1 | THM | shared/legacy/attempts/extension-flow.md Sec 3；CM22 Lemma 1.1 | $\sigma=\frac12$ 阿基米德链极限圆 | 否（推论 7.1 的相容性） |
| A-JACOBI-RESONANCE（含 note (c)(d) 与 ⛔ 更正） | CONJ | route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 4.2；numerics -1b；note 出自 route-a/legacy/attempts/semilocal/single-prime-resonance.md §7 | 共振律形式（name 字段）、求和范围更正、二次谐波 | 否（只界定 $(\mathrm S_{\mathcal P,\sigma})$ 的地位） |
| A-TWO-CYCLIC-VECTORS | THM | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 7、Cor 7.1 | A-JACOBI-RESONANCE ⛔ 更正所引的出处 | 否 |
| A-CLOSURE-DEFECT | NUM | route-a/legacy/attempts/semilocal/no-pearson-closure.md Sec 3–5；numerics -B1.3-numerics.py、-B1.3-precurs.py、-B1.3-precurs2.py | 选择规则与 $\{2,3\}$ 振幅表 | 否（§8、§9 的线表） |
| A-FREQ-IS-GUDERMANN、A-RESONANCE-FREQ-ARITH | THM | route-a/legacy/attempts/semilocal/single-prime-resonance.md Thm 5、Cor 5.1–5.2，route-a/legacy/attempts/semilocal/single-prime-resonance--single-prime.out.txt (D)(H)；route-a/legacy/attempts/semilocal/no-pearson-closure.md Prop B、Cor 2.1 | 频率关系的例子 | 否 |
| A-DEFICIENCY-NUM、A-SEMILOCAL-HAS-BANDS | NUM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Prop 4.3，numerics -numerics.py (C)、-1b (C′)；route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 8、Thm 9、Cor 9.1–9.2 | 数值迹象 | 否 |
| A-DEFICIENCY-NOT-PREASYMPTOTIC | NUM | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 10；numerics -richardson-envelope [E] | 单频代理链到 $m=10^6$ 的极限圆迹象 | 否（推论 7.3 后的比较） |
| BLOCKED-A-FLOQUET-BLOCK、A-FLOQUET-NO-BLOCK、A-FLOQUET-BLOCK-LENGTH | WARN、NUM、NUM | route-a/legacy/attempts/semilocal/floquet-block-refuted.md；A-FLOQUET-NO-BLOCK 为 §7、数值 N5、N6；A-FLOQUET-BLOCK-LENGTH 为观察 A、引理 B、§4 表、命题 C、数值 N1–N3 | Floquet 路线的阻断；可观测量 $D(M)$ 的定义 | 否（§2 audit_four、推论 7.3 后的说明） |
| C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT、C-PRIME2-RESPONSE-DECAY | THM | [Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `prop:gramidentity`、`eq:gramidentity`；[Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `thm:arcsine`（§12 完整证明）；[Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `thm:response`（§12 完整证明） | 仅 $\mathcal P=\{2\}$、$\sigma\in[\frac14,\frac34]$ 的定性信息 | 否（§8 的注） |
| UNVER-RESONANCE-LAST-STEP、UNVER-C2-CONSTANT-SPLIT | OPEN | route-a/legacy/attempts/semilocal/single-prime-resonance.md §6、§7 | 共振律的剩余一步、$C_2$ 设计分歧 | 否 |
| UNVER-C-PROLATE-REALIZATION | OPEN | route-c/legacy/attempts/variation/weight-variation.md §7；04-ROUTE-C.md §C.2 | 原目标；O3 为子问题 (i) 的一般参数部分 | 目标，不是输入 |

## 2. 路线比较

记号见 §5–§6：链的标度一阶系统 $\widetilde M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+\cdots$，$\varepsilon_j\asymp j^{-1/2}$，$\pi_j$ 为 $O(1)$ 的快振荡项，来自 $a_m-\alpha_m$ 中 $\sqrt m$ 量级的调制。

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 未证断点／结论 |
|---|---|---|---|---|---|
| audit_one：逐谱线显式计算（O2 方法的直接推广） | 对每条线写出 O2 (23) 型首项、对每对线写出 $\Phi(\delta_l,\delta_{l'})$ 的均值与 $\langle\Pi^2\rangle$ 的交叉项，逐种共振（链变量频率 $2(\Omega_l\pm\Omega_{l'})$ 或 $4\Omega_l$ 落在 $2\pi\mathbb Z$，即 $\Omega_l\pm\Omega_{l'}\in\pi\mathbb Z$ 或 $2\Omega_l\in\pi\mathbb Z$）计算依赖相位的额外均值 | 同 audit_two | 链闭包；$T_0^*=T_{\max}$ | 共振情形逐一处理；O2 只核对了 $\Omega=\frac\pi2$ 的首项（注 7.3） | 原则可行，但情形随谱线数组合增长，且看不出抵消的原因；不选，只作交叉核对（推论 7.2(c) 与 O2 注 7.3 一致） |
| audit_two：精确恒等式加定理 A″（**选择**） | (I1)(I2) 把链势写成离散导数与 $-g^2$；精确剪切 $\Pi=-\mathfrak w g$；带均值剪切的二阶平均；椭圆情形行列式记账，双曲情形锥论证 | $(\mathrm H1')$–$(\mathrm H4')$；CLASSIC-JacobiDeficiency；C-ARCH-JACOBI；O2 引理 7.1 | 同上（引理 3.1′） | 无结构余项的指数损失 $c_*\eta$（只在椭圆侧）；对频率与 $\lambda$ 无损失 | 定理 A″、B′ 严格成立，临界情形除外；对实际链只得条件式，断点 $(\mathrm S_{\mathcal P,\sigma})$ |
| audit_three：Prüfer／相位–振幅变换下的平均 | 令 $u_j$ 用振幅与角度表示，得到关于角度的非线性一阶方程，对快相位平均 | 同 audit_two | 同上 | 同 audit_two（与 audit_two 等价） | 关键引理：先消去角度方程中由 $\mathrm{Nil}(-\pi_j)$ 产生的 $O(1)$ 强迫项——这正是精确剪切 $L_j$ 完成的事；此后的平均与 audit_two 相同。与 audit_two 等价而更繁，不选 |
| audit_four：Floquet／块转移 | 在调制的近周期上取块转移矩阵 | 可用块长 | — | — | BLOCKED-A-FLOQUET-BLOCK（WARN）与 A-FLOQUET-NO-BLOCK（NUM）：可用块长是全部频率的同时丢番图逼近，真链上不存在。audit_two 对有限频率集只需引理 4.4 的 $d_F>0$，不需同时逼近，故不触及该阻断；但无穷谱线时的小除数问题是它的对应物（§10） |
| audit_five：O-C 比较（Kato 相对有界或传递矩阵 $\ell^1$ 比较） | 与 $\mathcal P=\varnothing$ 链比较 | A-CHAIN-IS-CCM24-27 | — | — | 不可用：Kato 论证已被该记录否定（此处扰动为 $O(n^{3/2})$）；传递矩阵之差 $\mathrm{Nil}(-\pi_j)+O(j^{-1/2})$ 不可和；只用定性渐近信息的比较被 O2 推论 8.3 严格阻断 |
| audit_six：O-D Weyl 圆／边界三元组 | 用 Weyl 圆半径或边界数据控制缺陷解 | 同 audit_two，另需解的渐近相位 | 同上 | 需在 audit_two 之上另证 Levinson 型渐近；只在无结构余项可和（如 $\eta=0$）时直接可用 | Weyl 圆半径与 $\sum\lvert P_k(z)\rvert ^2$ 判据等价，化归 audit_two 的尾界；边界三元组需要在 audit_two 之上再证 Levinson 型渐近，属候选 (c)，本次记录不做（§10） |
| audit_seven：只把参照换成 $\alpha(\sigma)$（候选 (a)） | O2 定理 A、B 在 $\alpha(\sigma)$ 下重做 | C-ARCH-JACOBI | — | — | **已被覆盖**：$\alpha(\sigma)-\alpha(\frac12)\in\mathcal S^0_\infty$ 是 O2 (H3) 的零频结构项，O2 定理 B 逐字适用（引理 3.2(e)）；不作为本次记录子命题 |
| audit_eight：双曲侧用 O2 命题 7.2(c) 的单调解 | $Q_j<0$ 时 $x_j$、$y_j$ 单调递增 | — | — | — | 只在纯交错调制下可用：一旦另有 $\Omega\ne\pi$ 的线，$Q_j$ 含 $O(j^{3/2})$ 的变号振荡，单调性失效。改用平均后的锥论证（引理 5.1） |

选择 audit_two 的依据：(I1)(I2) 是精确恒等式，把 O2 中逐线计算的首项 $P^{\rm lead}$ 与一阶均值移位统一成离散导数结构，使 Kapitza 抵消对一切频率配置同时成立，无需列举共振情形。定理 A″(i) 改动 O2 定理 A 的第 0、1、4 步（第 0 步的原函数改为给定的 $\Pi$；第 1 步的 $\langle\Pi\rangle=0$、$\langle\Pi^2\rangle=\varpi^2/2$ 换成一般表示的均值 $\mu_j$、$\langle(S\Pi)^2\rangle_j$；第 4 步的特征向量、$V_\infty$ 与条件数 (7) 随 $\mu_\infty$ 改变），第 2 步把 $N_{k_j}$ 换为 $\widehat N_j$，第 3 步逐字沿用，第 5、6 步只换常数；定理 A″(ii) 与引理 5.1 是新增的双曲论证。

**机制不同的适用路线不足三条的原因。** audit_one、audit_three 与 audit_two 同属二阶平均（Kapitza）机制，只是计算的组织方式不同；audit_four、audit_five 被已核记录或 O2 推论 8.3 阻断；audit_six 的亏指数部分化归 audit_two 的尾界，边界部分属候选 (c)；audit_seven 已被覆盖；audit_eight 只适用于纯交错情形。对本子命题真正适用的是平均机制（audit_two）加上双曲侧的锥论证，二者在本文件中都已完成。

**Q 检验。** 对照组（Q-CONTROL）：§9 以阿基米德 σ 链为阳性对照，以交错线的有效刚度 $1-8C_\pi^2/\kappa<1$ 为共振对照，以 $C_\pi^2>2\pi\lambda^2$ 的双曲链为阴性（极限点）对照，均值核对 [M] 对照定理的每个均值。独立性（Q-INDEP）：定理 A″、B′ 的证明不使用实际 $a_m(\mathcal P,\sigma)$ 的任何性质，也不使用 A 路线的数值记录。循环性（Q-CIRCULAR）：输入 $(\mathrm S_{\mathcal P,\sigma})$ 只涉及 $a_m$ 的渐近，不含任何亏指数或自伴实现的信息。等变性（Q-EQUIVARIANT）：$\Gamma$ 约化在 §3 核对；两条链 $r=0,1$ 以同一论证处理；$\mu_\infty$ 依赖 $(-1)^r$，$k_\infty$ 与 $r$ 无关，两链类型相同。

## 3. Γ 约化与 σ 参照（一般 $\mathcal P$、$\sigma$ 的核对）

**引理 3.1′。** 对一切有限 $\mathcal P$ 与 $\sigma>0$：(a) $w_{\mathcal P,\sigma}$ 在 $\mathbb R$ 上连续、处处为正、为偶函数，且 $\int|t|^kw(t)\,dt<\infty$（一切 $k\ge0$）；(b) 正交归一多项式 $p_n$ 对一切 $n$ 存在，$a_n>0$，$b_n=0$；(c) O2 引理 3.1 的 (i)–(iv) 对 $W=-J_\sigma^2+\rho^2N+cI$ 逐字成立：$T_0^*=T_{\max}$，$T_0=T^0\oplus T^1$，$T^r$ 酉等价于 O2 (4) 给出的 Jacobi 矩阵 $\mathfrak J^{(r)}$ 的闭包，每条链的亏指数为 $(0,0)$ 或 $(1,1)$，$\mathrm{def}(T_0)=\mathrm{def}(T^0)+\mathrm{def}(T^1)$。

*证明。* (a) 对实 $s$，$\pi^{-s/2}$、$\Gamma(s/2)$、$1-p^{-s}$ 都是实的，由 Schwarz 反射原理 $\overline{\mathcal L_{\mathcal P}(\sigma+it)}=\mathcal L_{\mathcal P}(\sigma-it)$，故 $w(-t)=w(t)$。$\Gamma$ 无零点，$|1-p^{-\sigma-it}|\ge1-p^{-\sigma}>0$，故 $w>0$；又 $|1-p^{-\sigma-it}|^{-2}\le(1-p^{-\sigma})^{-2}$，而对固定 $\sigma>0$，Stirling 公式给 $|\Gamma(\frac{\sigma+it}2)|^2\sim2\pi|t/2|^{\sigma-1}e^{-\pi|t|/2}$（$|t|\to\infty$），各阶矩有限。(b) 测度有无穷支撑且各阶矩有限，Gram–Schmidt 对一切 $n$ 可行，$a_n>0$；偶权使 $p_n(-t)=(-1)^np_n(t)$，故 $b_n=\int tp_n^2w\,dt=0$。(c) O2 引理 3.1 的证明只用了 $b_n=0$ 与 $a_n>0$。$\square$

这与 A-CHAIN-IS-CCM24-27 的链公式一致（该记录在 $\sigma=\frac12$ 写成）。链方程、$Q_j$ 与 $\mathcal Q(a)$ 的定义沿用 O2 (5)(6)：
$$
A_{j-1}u_{j-1}+B_ju_j+A_ju_{j+1}=zu_j\ (j\ge1),\qquad Q_j=\rho^2m_j+c+\mathcal Q(a)_{m_j},\qquad \mathcal Q(a)=\Phi(a,a),
\tag{3}
$$
其中 $A_j=a_{m_j}a_{m_j+1}$，$m_j=2j+r$，$\Phi(f,g)_m:=f_m\Delta g_m-f_{m-1}\Delta g_{m-2}$（O2 §6.3）。下文「链方程 (3)」指 (3) 的第一式（即 O2 (5)）；本文件的 (5) 另指定理 A″ 的一阶系统。

**引理 3.2（σ 参照）。** 固定 $\sigma>0$，$\alpha_m=\alpha_m(\sigma)$。则：
(a) $\alpha\in m+\frac{1+\sigma}2+\mathcal S^{-1}_\infty$，$\Delta\alpha\in1+\mathcal S^{-2}_\infty$，$\alpha_m\le m+\frac{1+\sigma}2$；
(b) $\Phi(\alpha,\alpha)\in1+\mathcal S^{-1}_\infty$；
(c) 对阿基米德链 $a=\alpha$：$Q_j=\kappa j+\frac\kappa2r+c+1+\mathcal S^{-1}_\infty$，$A_j=\alpha_{m_j}\alpha_{m_j+1}=4j^2(1+\mathcal S^{-1}_\infty)$，$s_{j-1}/A_j=\varepsilon_j(1+\mathcal S^{-1}_\infty)$；
(d) O2 (22) 的标度系统行列式 $\det\widetilde M_j=(1-\frac1j)^{3/2}$ 对任意正数列 $a_m$ 成立（与 $\sigma$、$\mathcal P$ 无关），故 O2 定理 A 的 (A6) 与本文件的 (A6⁻) 都以 $\beta=\frac34$ 成立；
(e) $\alpha_m(\sigma)-\alpha_m(\frac12)=\frac{(\sigma-\frac12)(m+1)}{\alpha_m(\sigma)+\alpha_m(\frac12)}\in\mathcal S^0_\infty$。

*证明。* (a) $\alpha_m=m\sqrt{1+\frac{1+\sigma}m+\frac\sigma{m^2}}$，对 $1/m$ 解析，引理 4.3(b)（O2）；$\Delta\alpha_m=\alpha_{m+1}-\alpha_m$ 的展开中 $1/m$ 项相消；上界为算术–几何平均。(b) $\Phi(\alpha,\alpha)_m=\alpha_m\Delta\alpha_m-\alpha_{m-1}\Delta\alpha_{m-2}=(\alpha_m-\alpha_{m-1})+\alpha_m(\Delta\alpha_m-1)-\alpha_{m-1}(\Delta\alpha_{m-2}-1)\in1+\mathcal S^{-2}_\infty+\mathcal S^{-1}_\infty$。(c) 由 (b) 与 $\rho^2m_j+c=\kappa j+\frac\kappa2r+c$；$\alpha_{m_j}\alpha_{m_j+1}$ 是 $j$ 的光滑符号，首项 $4j^2$。(d) O2 (21) 的矩阵行列式为 $1$，标度变换给 $s_{j-1}/s_j$。(e) 平方差。$\square$

由 (e)，O2 定理 B 的假设 (H2)(H3) 在把 $\alpha(\frac12)$ 换成 $\alpha(\sigma)$ 后仍被满足（差进入 $e^{\rm str}$ 的零频分量）；因此候选方向 (a) 已被 O2 定理 B 覆盖（O2 未写出这一推论，见推论 7.1）。

## 4. 精确恒等式

**引理 4.1。** 设 $f,d$ 为实序列，$r\in\{0,1\}$，$m_j=2j+r$，$g_j:=d_{m_j-1}-d_{m_j-2}$，$h_j:=d_{m_j}g_{j+1}$（故 $g_{j+1}=d_{m_j+1}-d_{m_j}=\Delta d_{m_j}$，$h_{j-1}=d_{m_j-2}g_j$）。则对一切使各项有定义的 $j$：
$$
\Phi(f,d)_{m_j}=f_{m_j}g_{j+1}-f_{m_j-1}g_j ,
\tag{I1}
$$
$$
\Phi(d,d)_{m_j}+g_j^2=h_j-h_{j-1} .
\tag{I2}
$$

*证明。* (I1)：$\Delta d_{m_j}=g_{j+1}$，$\Delta d_{m_j-2}=g_j$。(I2)：$\Phi(d,d)_{m_j}=d_{m_j}g_{j+1}-d_{m_j-1}g_j=h_j-d_{m_j-1}g_j$，而 $h_j-h_{j-1}=h_j-d_{m_j-2}g_j$；两式相减得 $\Phi(d,d)_{m_j}-(h_j-h_{j-1})=-(d_{m_j-1}-d_{m_j-2})g_j=-g_j^2$。$\square$

**注 4.2（含义）。** 设 $d=O(\sqrt m)$ 为调制。(I1) 中 $f=\alpha$ 时右端是 $\alpha_{m_j-1}g_j$ 的离散导数加 $O(\sqrt j)$ 的修正（见 (21)），其量级 $O(j^{3/2})$ 正是 O2 (23) 的 $P^{\rm lead}$ 与 A-CLOSURE-DEFECT (1) 的闭合缺陷所在的量级；(I2) 中 $O(j)$ 的二次部分除 $-g_j^2$ 外是离散导数，其均值只到 $O(1)$。O2 引理 6.1(c) 的一阶均值移位 $-2C^2\sin^2\frac\Omega2\,m$ 在链变量中正是 $-\langle g^2\rangle_j$ 的首项（$g_j\approx-2C\sqrt{2j}\sin\frac\Omega2\sin(\cdots)$）。下面的定理 B′ 证明它与精确剪切产生的 Kapitza 项恒等抵消。

## 5. 定理 A″：带均值剪切的抽象二阶平均

记号同 O2 §4–§5：$\mathrm{Nil}(a)$、$N_k$、$\varepsilon_j=c_\varepsilon j^{-1/2}$、$\mathcal S^\mu_k$、$\mathcal T^\mu_k$（带固定表示）、均值 $\langle\cdot\rangle$、$\int$（O2 (7)）、移位 $(Sf)_j=f_{j+1}$。另记
$$
\widehat N(\mu,k):=\begin{pmatrix}\mu&1\\-(k+\mu^2)&-\mu\end{pmatrix},\qquad \mathrm{tr}\,\widehat N=0,\quad \det\widehat N=k,\quad \widehat N(\mu,k)^2=-kI .
\tag{4}
$$
$(S\Pi)^2$ 指序列 $j\mapsto\Pi_{j+1}^2$，其表示取 $S\Pi$ 的表示的平方（引理 4.3(d)），故 $\langle(S\Pi)^2\rangle_j=\langle\Pi^2\rangle_{j+1}$。特征值 $\lambda^\pm_j$ 沿用 O2 的记号，与参数 $\lambda$ 无关；O2 (A4) 中的常数 $u$ 在本文件记为 $\mathfrak u$，以免与链解 $u_j$ 混淆。

**定理 A″。** 设 $W_{j+1}=M_jW_j$（$j\ge j_0$，$W_j\in\mathbb C^2$），
$$
M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+U_j+R_j ,
\tag{5}
$$
并设：

(A1″) $\Pi$ 为实序列，$\Pi\in\mathcal T^0_1$（有限频率集），且 $\pi_j=\Pi_j-\Pi_{j+1}$（$j\ge j_0$）精确成立。

(A2″) $G_j=\begin{pmatrix}-\pi_j&1\\-(1+\varrho_j)&0\end{pmatrix}$，$\varrho\in\mathcal T^0_1$ 实。令
$$
\mu_j:=\langle S\Pi\rangle_j,\qquad k_j:=1+\langle\varrho\rangle_j+\langle(S\Pi)^2\rangle_j-\mu_j^2 .
\tag{6}
$$
存在常数 $\mu_\infty\in\mathbb R$、$k_\infty\in\mathbb R\setminus\{0\}$，使 $\mu-\mu_\infty\in\mathcal S^{-1/2}_1$，$k-k_\infty\in\mathcal S^{-1/2}_1$。

(A3)–(A6) 同 O2 定理 A：$E_j$ 实、元素属于 $\mathcal T^{-1}_1$；$\|U_j\|\le\mathfrak u/j$（无结构，可为复）；$\sum\|R_j\|<\infty$；$\prod_{k=j'}^{n-1}|\det M_k|\le K_0(n/j')^{-2\beta}$（$j_0\le j'<n$）。

(A6⁻)（只用于 (ii)）$\prod_{k=j'}^{n-1}|\det M_k|\ge K_0^{-1}(n/j')^{-2\beta}$（$j_0\le j'<n$）。

令 $\Pi^*:=\limsup_j|\Pi_j|$。$k_\infty>0$ 时令 $V_\infty:=\begin{pmatrix}1&1\\-\mu_\infty+i\sqrt{k_\infty}&-\mu_\infty-i\sqrt{k_\infty}\end{pmatrix}$，其条件数
$$
\varkappa_V:=\|V_\infty\|\|V_\infty^{-1}\|=\frac{1+\mu_\infty^2+k_\infty+\sqrt{(1+\mu_\infty^2-k_\infty)^2+4\mu_\infty^2k_\infty}}{2\sqrt{k_\infty}} ,
\tag{7}
$$
$c_A:=(1+\varkappa_V)(1+\Pi^*)^2$。则：

(i) 若 $k_\infty>0$，对每个 $\tau>0$ 存在 $K_\tau$，使 (5) 的每个解满足
$$
|W_n|\le K_\tau|W_{j_0}|\,n^{-\beta+c_A\mathfrak u+\tau}\qquad(n>j_0);
\tag{8}
$$
$\mathfrak u=0$ 时可取 $\tau=0$。

(ii) 若 $k_\infty<0$ 且 (A6⁻) 成立，则对每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$，存在 $j_4\ge j_0$、(5) 在 $j\ge j_4$ 上的解 $W$ 与 $c_1>0$，使
$$
|W_n|\ge c_1e^{c_2\sqrt n}\qquad(n\ge j_4).
\tag{9}
$$
(ii) 对 $\mathfrak u$ 的大小没有要求。

*(7) 的推导。* 记 $a:=-\mu_\infty+i\sqrt{k_\infty}$，$V_\infty^*V_\infty=\begin{pmatrix}1+|a|^2&1+\bar a^2\\1+a^2&1+|a|^2\end{pmatrix}$，特征值 $1+|a|^2\pm|1+a^2|$，乘积 $|\det V_\infty|^2=4k_\infty$；$|a|^2=\mu_\infty^2+k_\infty$，$|1+a^2|^2=(1+\mu_\infty^2-k_\infty)^2+4\mu_\infty^2k_\infty$。条件数为最大与最小奇异值之比，即 $(1+|a|^2+|1+a^2|)/(2\sqrt{k_\infty})$。$\mu_\infty=0$ 时 $\varkappa_V=\max(\sqrt{k_\infty},1/\sqrt{k_\infty})$，与 O2 第 4 步一致。

*证明 (i)。* 沿用 O2 定理 A 证明的第 1–6 步，改动如下，其余逐字成立。

第 0 步删去：$\Pi$ 由 (A1″) 给定，$\pi_j=\Pi_j-\Pi_{j+1}$ 正是 O2 (10) 在第 1 步中被使用的唯一形式。

第 1 步：$L_j:=I+\mathrm{Nil}(-\Pi_j)$，O2 (11)(12) 逐字成立（推导只用 $\pi_j=\Pi_j-\Pi_{j+1}$ 与幂零性）。对每个 $\tau>0$，大 $j$ 时 $\|L_j^{\pm1}\|\le1+|\Pi_j|\le1+\Pi^*+\tau$。$L$ 的元素属于 $\mathcal T^0_1$，故 $E'_j=L_{j+1}E_jL_j^{-1}$ 实且元素属于 $\mathcal T^{-1}_1$，$G'_j=\begin{pmatrix}\Pi_{j+1}&1\\-(1+\varrho_j+\Pi_{j+1}^2)&-\Pi_{j+1}\end{pmatrix}$ 的元素属于 $\mathcal T^0_1$。按 (6)，
$$
\langle G'\rangle_j=\begin{pmatrix}\langle S\Pi\rangle_j&1\\-(1+\langle\varrho\rangle_j+\langle(S\Pi)^2\rangle_j)&-\langle S\Pi\rangle_j\end{pmatrix}=\widehat N(\mu_j,k_j)=:\widehat N_j ,
\tag{10}
$$
它代替 O2 (13)。

第 2 步：O2 (14) 的推导只用到 $\Delta Y=G'-\langle G'\rangle+\mathfrak r$（$\|\mathfrak r_j\|=O(j^{-1})$，引理 4.4 以有限频率集给出）与 $\langle G'\rangle$ 有界，逐字成立，$N_{k_j}$ 换为 $\widehat N_j$：
$$
M^{(2)}_j=I+\varepsilon_j\widehat N_j+E''_j+U'_j+R''_j,\qquad E''_j:=E'_j+\varepsilon_j^2\bigl(G'_jY_j-Y_{j+1}\widehat N_j\bigr),
\tag{11}
$$
$E''$ 实，元素属于 $\mathcal T^{-1}_1$，$\sum\|R''_j\|<\infty$。

第 3 步逐字成立：$M^{(3)}_j=\Lambda_j+U'_j+R'''_j$，$\Lambda_j:=I+\varepsilon_j\widehat N_j+\langle E''\rangle_j$。

第 4 步：写 $\Lambda_j=I+\varepsilon_jN_\infty+D_j$，$N_\infty:=\widehat N(\mu_\infty,k_\infty)$，$D_j:=\varepsilon_j(\widehat N_j-N_\infty)+\langle E''\rangle_j$。由 (A2″)，$\widehat N_j-N_\infty$ 的元素 $\mu_j-\mu_\infty$ 与 $-(k_j-k_\infty)-(\mu_j^2-\mu_\infty^2)$ 属于 $\mathcal S^{-1/2}_1$，故 $D$ 为实矩阵、元素属于 $\mathcal S^{-1}_1$，$D/\varepsilon\in\mathcal S^{-1/2}_1$。记 $X:=\varepsilon N_\infty+D=(x_{ab})$。因 $\mathrm{tr}N_\infty=0$、$\det N_\infty=k_\infty$，
$$
(\mathrm{tr}X)^2-4\det X=(\mathrm{tr}D)^2-4\bigl(\varepsilon_j^2k_\infty+\varepsilon_j\,\mathrm{tr}(\mathrm{adj}(N_\infty)D)+\det D\bigr)=-4k_\infty\varepsilon_j^2\bigl(1+O(j^{-1/2})\bigr).
\tag{12}
$$
$k_\infty>0$ 时，大 $j$ 时 $X$ 的特征值为 $\vartheta^\pm_j=\frac{\mathrm{tr}D_j}2\pm i\omega_j$，$\omega_j^2/\varepsilon_j^2=k_\infty+\mathrm{tr}(\mathrm{adj}(N_\infty)D)/\varepsilon+(\det D-\frac14(\mathrm{tr}D)^2)/\varepsilon^2\in k_\infty+\mathcal S^{-1/2}_1$，故 $\omega_j/\varepsilon_j\in\sqrt{k_\infty}+\mathcal S^{-1/2}_1$（O2 引理 4.3(c)）。取 $v^\pm_j:=(1,(\vartheta^\pm_j-x_{11})/x_{12})^{\mathsf T}$（$x_{12}=\varepsilon_j+d_{12}\ne0$），
$$
\frac{\vartheta^\pm_j-x_{11}}{x_{12}}=\frac{-\mu_\infty+\frac{d_{22}-d_{11}}{2\varepsilon_j}\pm i\frac{\omega_j}{\varepsilon_j}}{1+\frac{d_{12}}{\varepsilon_j}}\in-\mu_\infty\pm i\sqrt{k_\infty}+\mathcal S^{-1/2}_1 ,
$$
故 $V_j:=[v^+_j,v^-_j]=V_\infty+\mathcal S^{-1/2}_1$，$\det V_\infty=-2i\sqrt{k_\infty}\ne0$，$\sum_j\|V_{j+1}-V_j\|<\infty$。$\Lambda_j$ 实、特征值 $\lambda^\pm_j=1+\vartheta^\pm_j$ 为非实共轭对，O2 (16) 成立。O2 (17) 成立，且对每个 $\tau>0$，大 $j$ 时 $\|U^\sharp_j\|\le(1+\tau)\varkappa_V(1+\Pi^*+\tau)^2\mathfrak u/j$。

第 5、6 步逐字成立，只把 $1+|\varpi|$ 换为 $1+\Pi^*+\tau$、把 $\max(\sqrt{k_\infty},1/\sqrt{k_\infty})$ 换为 $\varkappa_V$：得指数 $-\beta+(1+\tau)^2(1+\varkappa_V)(1+\Pi^*+\tau)^2\mathfrak u$；$\tau$ 任意，得 (8)。$\mathfrak u=0$ 时这些因子不出现，与 O2 相同，指数为 $-\beta$。$\square$

**引理 5.1（锥）。** 设对 $j\ge j_3$ 给定实数 $\lambda^\pm_j\in[\frac12,2]$、$\omega_j>0$，满足 $\lambda^+_j-\lambda^-_j=2\omega_j$、$\omega_j\ge c_0j^{-1/2}$（$c_0>0$），以及 $2\times2$ 复矩阵 $P_j$，$\|P_j\|\le\zeta_j:=\upsilon/j+\varsigma_j\le\frac1{100}$，其中 $\upsilon\ge0$、$\varsigma_j\ge0$、$\sum_j\varsigma_j<\infty$。则存在 $j_4\ge j_3$，使
$$
z_{j+1}=\bigl(\mathrm{diag}(\lambda^+_j,\lambda^-_j)+P_j\bigr)z_j,\qquad z_{j_4}=(1,0)^{\mathsf T}
\tag{13}
$$
的解 $z_j=(\xi_j,\chi_j)^{\mathsf T}$ 对一切 $j\ge j_4$ 满足 $\xi_j\ne0$、$|\chi_j|\le2|\xi_j|$ 与 $|\xi_{j+1}|\ge(\lambda^+_j-3\zeta_j)|\xi_j|$。

*证明。* 设某个 $j\ge j_3$ 有 $\xi_j\ne0$、$\mathfrak k_j:=|\chi_j|/|\xi_j|\le2$。因 $|(P_jz_j)_a|\le\zeta_j(|\xi_j|+|\chi_j|)\le3\zeta_j|\xi_j|$，
$$
|\xi_{j+1}|\ge(\lambda^+_j-3\zeta_j)|\xi_j|>0,\qquad |\chi_{j+1}|\le\lambda^-_j|\chi_j|+3\zeta_j|\xi_j| ,
$$
故 $\mathfrak k_{j+1}\le(\lambda^-_j\mathfrak k_j+3\zeta_j)/(\lambda^+_j-3\zeta_j)$。由 $\lambda^+_j\le2$，$\lambda^-_j/\lambda^+_j=1-2\omega_j/\lambda^+_j\le1-\omega_j$；由 $\lambda^+_j\ge\frac12$、$\zeta_j\le\frac1{100}$，$3\zeta_j/\lambda^+_j\le6\zeta_j\le\frac12$，$1/(1-3\zeta_j/\lambda^+_j)\le1+12\zeta_j$。于是（用 $\mathfrak k_j\le2$）
$$
\mathfrak k_{j+1}\le\bigl((1-\omega_j)\mathfrak k_j+6\zeta_j\bigr)(1+12\zeta_j)\le(1-\omega_j)\mathfrak k_j+31\zeta_j .
\tag{14}
$$
注意 $0<1-\omega_j\le1$（$\omega_j\le\frac34$）。若 $\mathfrak k_i\le2$ 对 $j_4\le i\le j$ 成立且 $\mathfrak k_{j_4}=0$，把 (14) 从 $i=j_4$ 迭代到 $j$ 得
$$
\mathfrak k_{j+1}\le31\sum_{i=j_4}^{j}\zeta_i\prod_{l=i+1}^{j}(1-\omega_l)\le31\Bigl(\sum_{i\ge j_4}\varsigma_i+\upsilon\,\mathfrak S_j\Bigr),\qquad \mathfrak S_j:=\sum_{i=j_3}^{j}\frac1i\exp\Bigl(-c_0\sum_{l=i+1}^{j}l^{-1/2}\Bigr).
$$
下证 $\mathfrak S_j\to0$（$j\to\infty$）。由 $\sum_{l=i+1}^jl^{-1/2}\ge2(\sqrt{j+1}-\sqrt{i+1})$：$i\le j/4$ 的部分不超过 $(1+\log j)\exp(-c_0(\sqrt{j+1}-2))$（因 $\sqrt{j/4+1}\le\frac12\sqrt{j+1}+1$）；$i>j/4$ 的部分中 $1/i<4/j$，而 $i$ 每减少 $1$，$\sqrt{j+1}-\sqrt{i+1}$ 至少增加 $1/(2\sqrt{j+1})$，故 $\sum_{i\le j}\exp(-2c_0(\sqrt{j+1}-\sqrt{i+1}))\le(1-e^{-c_0/\sqrt{j+1}})^{-1}\le1+\sqrt{j+1}/c_0$，该部分不超过 $\frac4j(1+\sqrt{j+1}/c_0)$。两部分都趋于 $0$。取 $j_4\ge j_3$ 使 $31(\sum_{i\ge j_4}\varsigma_i+\upsilon\sup_{j\ge j_4}\mathfrak S_j)\le2$，归纳即得 $\mathfrak k_j\le2$ 与 $\xi_j\ne0$ 对一切 $j\ge j_4$ 成立，下界随之成立。$\square$

*证明 (ii)。* 第 1–3 步不用 $k_\infty$ 的符号，照 (i) 得 $W=\mathcal K W^{(3)}$，$\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$（有界、逆有界、$\det\mathcal K_j\to1$），$W^{(3)}_{j+1}=(\Lambda_j+P'_j)W^{(3)}_j$，$P'_j:=U'_j+R'''_j$，$\|P'_j\|\le(1+\Pi^*+\tau)^2\mathfrak u/j+\|R'''_j\|$，$\Lambda_j=I+\varepsilon_jN_\infty+D_j$ 实。$k_\infty<0$ 时由 (12)，大 $j$ 时 $\Lambda_j$ 有两个实特征值 $\lambda^\pm_j=1+\frac{\mathrm{tr}D_j}2\pm\omega_j$，$\omega_j/\varepsilon_j\in\sqrt{|k_\infty|}+\mathcal S^{-1/2}_1$；同 (i) 的计算，特征向量矩阵 $V_j=V^-_\infty+\mathcal S^{-1/2}_1$，$V^-_\infty:=\begin{pmatrix}1&1\\-\mu_\infty+\sqrt{|k_\infty|}&-\mu_\infty-\sqrt{|k_\infty|}\end{pmatrix}$，$\det V^-_\infty=-2\sqrt{|k_\infty|}\ne0$（(4) 中 $\widehat N(\mu,k)$ 在 $k<0$ 时的特征向量为 $(1,-\mu\pm\sqrt{|k|})^{\mathsf T}$）。$z_j:=V_j^{-1}W^{(3)}_j$ 满足 (13)，$P_j:=V_{j+1}^{-1}P'_jV_j+V_{j+1}^{-1}(V_j-V_{j+1})\mathrm{diag}(\lambda^\pm_j)$，$\|P_j\|\le\upsilon/j+\varsigma_j$，$\upsilon:=2\|V^-_\infty\|\|(V^-_\infty)^{-1}\|(2+\Pi^*)^2\mathfrak u$，$\sum\varsigma_j<\infty$。取 $j_3$ 使引理 5.1 的条件成立（$c_0:=\frac12c_\varepsilon\sqrt{|k_\infty|}$），得 $j_4$ 与解 $z$，$|\xi_{j_4}|=1$，
$$
|\xi_n|\ge\prod_{j=j_4}^{n-1}(\lambda^+_j-3\zeta_j)\ge e^{-12\sum_{j=j_4}^{n-1}\zeta_j}\prod_{j=j_4}^{n-1}\lambda^+_j
$$
（$\log(1-x)\ge-2x$，$x=3\zeta_j/\lambda^+_j\le6\zeta_j\le\frac12$）。$\sum_{j_4}^{n-1}\zeta_j\le\upsilon(1+\log n)+\sum\varsigma$。又 $\lambda^+_j=(\det\Lambda_j)^{1/2}(\lambda^+_j/\lambda^-_j)^{1/2}$，$\log(\lambda^+_j/\lambda^-_j)=\log(1+2\omega_j/\lambda^-_j)\ge2(1-\tau)\omega_j$（大 $j$）。行列式：$\det(\Lambda+P')=\det\Lambda+\mathrm{tr}(\mathrm{adj}(\Lambda)P')+\det P'$，$\|\mathrm{adj}\Lambda\|=\|\Lambda\|\to1$，故大 $j$ 时 $|\det M^{(3)}_j|\le\det\Lambda_j+(2+\tau)\|P'_j\|$，即 $\det\Lambda_j\ge|\det M^{(3)}_j|\bigl(1-(2+2\tau)\|P'_j\|\bigr)$；而 $\det M^{(3)}_j=\det M_j\det\mathcal K_j/\det\mathcal K_{j+1}$，由 (A6⁻)，$\prod_{j_4}^{n-1}|\det M^{(3)}_j|\ge K_1^{-1}n^{-2\beta}$。合并得
$$
|\xi_n|\ge K_2^{-1}\,n^{-\beta-\mathfrak g_*}\exp\Bigl((1-\tau)\sum_{j=j_4}^{n-1}\omega_j\Bigr),\qquad \mathfrak g_*:=(2+2\tau)(1+\Pi^*+\tau)^2\mathfrak u+12\upsilon ,
$$
且 $\sum_{j_4}^{n-1}\omega_j\ge(1-\tau)\sqrt{|k_\infty|}\,c_\varepsilon\cdot2(\sqrt n-\sqrt{j_4})$。对给定 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$ 取 $\tau$ 足够小，多项式因子被吸收。最后 $W_n=\mathcal K_nV_nz_n$，$\|(\mathcal K_nV_n)^{-1}\|$ 有界，$|W_n|\ge c_3|z_n|\ge c_3|\xi_n|$，得 (9)。$\square$

**注 5.2。** 与 O2 定理 A 相比，定理 A″ 不要求任何非共振条件：所有共振都只通过表示的均值进入 $\mu_j$ 与 $k_j$。均值依赖于所取的表示，但由 O2 注 4.2′，同一实序列两个表示的均值相差 $O(j^{\mu-1/2})$，故 $\mu_\infty$、$k_\infty$ 与表示无关。$k_\infty$ 是 $\langle G'\rangle$ 的行列式而非其 $(2,1)$ 元：均值剪切 $\mu$ 使刚度减少 $\mu^2$。

## 6. 定理 B′：多谱线调制 prolate 链

### 6.1 假设与陈述

对正数列 $(a_m)_{m\ge0}$ 与 $\sigma>0$ 设：

(H1′) $a_m>0$（$m\ge0$）。

(H2′) 存在整数 $L\ge0$、两两不同的 $\Omega_1,\dots,\Omega_L\in[0,\pi]$、实数 $C_l,\varphi_l$ 与 $m_0\ge2$，使 $m\ge m_0$ 时
$$
a_m=\alpha_m+\delta_m+e_m+t_m,\qquad \alpha_m=\alpha_m(\sigma),\qquad \delta_m:=\sqrt m\sum_{l=1}^LC_l\cos(\Omega_lm+\varphi_l).
\tag{15}
$$

(H3′) $e=e^{\rm str}+e^{\rm sm}$：$e^{\rm str}\in\mathcal T^0_3(F_e)$（变量 $m$，有限频率集 $F_e$）；$e^{\rm sm}$ 为实序列，$\sup_m|e^{\rm sm}_m|\le\eta$。

(H4′) $t$ 为实有界序列，$\sum_mm^{-1/2}|t_m|<\infty$。

任意有限和 $\sqrt m\sum C\cos(\Omega m+\varphi)$（$\Omega$ 任意实数）都可化为 (15) 的标准形：$\Omega$ 取模 $2\pi$，$\Omega\in(\pi,2\pi)$ 时用 $\cos(\Omega m+\varphi)=\cos((2\pi-\Omega)m-\varphi)$，同频合并。记
$$
C_\pi:=\begin{cases}C_l\cos\varphi_l,&\text{若某个 }\Omega_l=\pi,\\0,&\text{否则},\end{cases}\qquad
\bar C:=\limsup_{m\to\infty}\frac{|\delta_m|}{\sqrt m}\le\sum_l|C_l|,\qquad
\mathfrak c:=1+\frac{\bar C}{\lambda\sqrt{2\pi}} .
\tag{16}
$$
$C_\pi$ 即 $\delta_m$ 中 $(-1)^m\sqrt m$ 的系数。

**定理 B′。** 设 (H1′)–(H4′)。固定 $\lambda>0$，按 (2) 取 $\rho^2,c,\kappa$（与 $\sigma$ 无关），$W=-J^2+\rho^2N+cI$（$J$ 由 $a_m$、$b_m=0$ 给出），令
$$
k_\infty:=1-\frac{8C_\pi^2}{\kappa}=1-\frac{C_\pi^2}{2\pi\lambda^2}.
\tag{17}
$$
(i) 若 $C_\pi^2<2\pi\lambda^2$，令 $q_\pi:=C_\pi^2/(2\pi\lambda^2)\in[0,1)$，
$$
\varkappa_V:=\sqrt{\frac{1+\sqrt{q_\pi}}{1-\sqrt{q_\pi}}},\qquad c_*:=4(1+\varkappa_V)\,\mathfrak c^3 .
\tag{18}
$$
则对 $r\in\{0,1\}$、$z\in\mathbb C$ 与每个 $\tau>0$，链方程 (3) 的每个解满足 $|u_j|\le K_\tau j^{-3/4+c_*\eta+\tau}$；$\eta=0$ 时 $|u_j|\le Kj^{-3/4}$。若 $c_*\eta<\frac14$（特别地 $\eta=0$），两条链都是极限圆：$\mathrm{def}(T^0)=\mathrm{def}(T^1)=(1,1)$，$\mathrm{def}(T_0)=(2,2)$。

(ii) 若 $C_\pi^2>2\pi\lambda^2$，则对 $r\in\{0,1\}$ 与每个 $z\in\mathbb C$，链方程 (3) 有不属于 $\ell^2$ 的解；两条链都是极限点，$\mathrm{def}(T^0)=\mathrm{def}(T^1)=(0,0)$，$T_0$ 本质自伴。(ii) 对 $\eta$ 不作小性要求。

(iii) 临界情形 $C_\pi^2=2\pi\lambda^2$ 不在本定理内。

$C_\pi=0$ 时 $\varkappa_V=1$、$c_*=8\mathfrak c^3$；$L=1$、$\bar C=|C|$ 时与 O2 (20) 相同。

**注 6.1（参数范围，不承重）。** 定理 B′ 的亏指数结论对一切 $\rho>0$、$c\in\mathbb R$ 成立：取 $\lambda:=\rho/\sqrt{8\pi}$（门槛为 $C_\pi^2\gtrless\rho^2/4$）；$c$ 在链中只进入 $\varrho$ 分子的常数项，证明从未用到 $c=2\pi\lambda^2-\frac14$，而且 $cI$ 是有界实平移，本来就不改变亏指数。采用阿基米德规范 (2) 只是为了与 04-ROUTE-C §C.2 对齐。

### 6.2 结构部分的分解与均值

令 $d:=\delta+e^{\rm str}$（结构部分，变量 $m$）。其表示：频率集 $F:=\{\pm\Omega_l\}\cup F_e$（同频合并），$\Omega_l\in(0,\pi)$ 时 $\pm\Omega_l$ 处 $\delta$ 的系数为 $\frac{C_l}2e^{\pm i\varphi_l}\sqrt m$，$\Omega_l\in\{0,\pi\}$ 时为 $C_l\cos\varphi_l\sqrt m$；故 $d\in\mathcal T^{1/2}_3(F)$，频率 $\nu$ 处的系数为 $c^\nu_m=\widehat C_\nu\sqrt m+\hat e^\nu_m$，$\widehat C_\nu$ 为常数（$\widehat C_\pi=C_\pi$），$\hat e^\nu\in\mathcal S^0_3$。在链变量中定义
$$
g_j:=d_{m_j-1}-d_{m_j-2},\quad h_j:=d_{m_j}g_{j+1},\quad \mathfrak w_j:=\frac{\alpha_{m_j-1}}{s_{j-1}},\quad \Pi_j:=-\mathfrak w_jg_j,\quad \pi_j:=\Pi_j-\Pi_{j+1},
\tag{19}
$$
其中 $s_j=2\sqrt\kappa\,j^{3/2}$、$\varepsilon_j=\frac{\sqrt\kappa}2j^{-1/2}$ 同 O2 §6.2。

**引理 6.1′。** 在 (H1′)–(H4′) 下，对大 $j$：

(a) $g\in\mathcal T^{1/2}_3$，$h\in\mathcal T^1_3$，$\Pi\in\mathcal T^0_3$（链变量，实）；$\mathfrak w_j\in\kappa^{-1/2}j^{-1/2}(1+\mathcal S^{-1}_\infty)$。

(b) $\langle g\rangle_j=-2\sqrt2(-1)^rC_\pi\,j^{1/2}+\mathcal S^0_2$。

(c) $\Pi^*=\limsup_j|\Pi_j|\le2\sqrt2\bar C/\sqrt\kappa=\bar C/(\lambda\sqrt{2\pi})$。

(d) $\Phi(\alpha,\alpha)_{m_j}\in1+\mathcal S^{-1}_\infty$；$\Phi(d,\alpha)_{m_j}\in\mathcal T^{1/2}_3$；
$$
\mathfrak b_j:=(\alpha_{m_j}-\alpha_{m_j+1})g_{j+1}+\Bigl(\frac{s_j}{s_{j-1}}-1\Bigr)\alpha_{m_j-1}g_j\in\mathcal T^{1/2}_3 .
\tag{20}
$$

(e)（精确）$\Phi(\alpha,d)_{m_j}=s_j\pi_j+\mathfrak b_j$，并且 $Q^{\rm str}_j:=\rho^2m_j+c+\Phi(\alpha+d,\alpha+d)_{m_j}$ 满足
$$
Q^{\rm str}_j=s_j\pi_j+\kappa j(1+\varrho_j),\qquad
\varrho_j:=\frac{\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j}+\Phi(d,\alpha)_{m_j}+\mathfrak b_j-g_j^2+h_j-h_{j-1}}{\kappa j}\in\mathcal T^0_2\ (\text{实}).
\tag{21}
$$

*证明。* (a) 由 O2 引理 4.5（对固定平移 $m_j+s$ 同样成立）：$m$ 变量中频率 $\nu$、系数 $c^\nu$ 的分量在链变量中为频率 $2\nu$、系数 $c^\nu_{2j+r+s}e^{i\nu(r+s)}$。$g$ 的各系数是两个这样的系数之差，属于 $\mathcal S^{1/2}_3$；$h$ 为乘积（O2 引理 4.3(d)）。$\alpha_{m_j-1}=2j(1+\mathcal S^{-1}_\infty)$（引理 3.2(a)），$s_{j-1}=2\sqrt\kappa j^{3/2}(1-\frac1j)^{3/2}$。

(b) 链变量的零频只来自 $m$ 变量的 $\nu\in\{0,\pi\}$。$\nu=0$：$c^0_{m_j-1}-c^0_{m_j-2}\in\mathcal S^{-1/2}_2$。$\nu=\pi$：$(-1)^{m_j-1}c^\pi_{m_j-1}-(-1)^{m_j-2}c^\pi_{m_j-2}=-(-1)^r(c^\pi_{m_j-1}+c^\pi_{m_j-2})=-(-1)^r\bigl[C_\pi(\sqrt{2j+r-1}+\sqrt{2j+r-2})+\hat e^\pi_{m_j-1}+\hat e^\pi_{m_j-2}\bigr]$，而 $\sqrt{2j+r-1}+\sqrt{2j+r-2}\in2\sqrt2\,j^{1/2}+\mathcal S^{-1/2}_\infty$。

(c) 对每个 $\tau>0$，大 $m$ 时 $|\delta_m|\le(\bar C+\tau)\sqrt m$，$e^{\rm str}$ 有界，故 $|g_j|\le2(\bar C+\tau)\sqrt{2j+1}+K$；乘以 $\mathfrak w_j\le(1+\tau)\kappa^{-1/2}j^{-1/2}$ 后令 $j\to\infty$、$\tau\to0$。$\sqrt\kappa=4\lambda\sqrt\pi$。

(d) 第一式即引理 3.2(b)。$\Phi(d,\alpha)_m=d_m\Delta\alpha_m-d_{m-1}\Delta\alpha_{m-2}$，$\Delta\alpha\in\mathcal S^0_\infty$。$\alpha_{m_j}-\alpha_{m_j+1}\in-1+\mathcal S^{-2}_\infty$，$s_j/s_{j-1}-1\in\mathcal S^{-1}_\infty$，$\alpha_{m_j-1}\in\mathcal S^1_\infty$。

(e) 由 (I1)（$f=\alpha$）$\Phi(\alpha,d)_{m_j}=\alpha_{m_j}g_{j+1}-\alpha_{m_j-1}g_j$；而 $s_j\Pi_j=-\frac{s_j}{s_{j-1}}\alpha_{m_j-1}g_j$、$s_j\Pi_{j+1}=-\alpha_{m_j+1}g_{j+1}$，故 $\Phi(\alpha,d)_{m_j}-s_j\pi_j=\mathfrak b_j$。由 (I2)，$\Phi(d,d)_{m_j}=-g_j^2+h_j-h_{j-1}$。代入 $\Phi(\alpha+d,\alpha+d)=\Phi(\alpha,\alpha)+\Phi(\alpha,d)+\Phi(d,\alpha)+\Phi(d,d)$ 与 $\rho^2m_j+c=\kappa j+\frac\kappa2r+c$ 即得 (21)。$\varrho$ 的分子各项属于 $\mathcal T^1_2$（$h-S^{-1}h$ 的系数 $c^\nu_j-c^\nu_{j-1}e^{-i\nu}$ 属于 $\mathcal S^1_2$），除以 $\kappa j$ 得 $\mathcal T^0_2$。$\square$

**引理 6.2′（均值；Kapitza 抵消的一般形式）。** 在引理 6.1′ 的表示下，
$$
\mu_j:=\langle S\Pi\rangle_j=\mu_\infty+\mathcal S^{-1/2}_2,\quad \mu_\infty:=\frac{2\sqrt2(-1)^rC_\pi}{\sqrt\kappa};\qquad
\langle\varrho\rangle_j+\langle(S\Pi)^2\rangle_j\in\mathcal S^{-1/2}_2;\qquad
k_j=1-\frac{8C_\pi^2}\kappa+\mathcal S^{-1/2}_2 .
\tag{22}
$$

*证明。* $\mathfrak w$ 是符号，故 $\langle\Pi\rangle_j=-\mathfrak w_j\langle g\rangle_j$ 与 $\langle\Pi^2\rangle_j=\mathfrak w_j^2\langle g^2\rangle_j$。由引理 6.1′(a)(b)，$\langle\Pi\rangle_j=2\sqrt2(-1)^rC_\pi\kappa^{-1/2}(1+\mathcal S^{-1}_\infty)+\mathcal S^{-1/2}_2=\mu_\infty+\mathcal S^{-1/2}_2$，$\mu_j=\langle\Pi\rangle_{j+1}$。又 $\langle g^2\rangle\in\mathcal S^1_3$，$\mathfrak w_j^2=(\kappa j)^{-1}(1+\mathcal S^{-1}_\infty)$，故 $\langle\Pi^2\rangle_j=\langle g^2\rangle_j/(\kappa j)+\mathcal S^{-1}_3$，$\langle(S\Pi)^2\rangle_j=\langle\Pi^2\rangle_{j+1}=\langle g^2\rangle_j/(\kappa j)+\mathcal S^{-1}_2$。另一方面由 (21)，
$$
\langle\varrho\rangle_j=-\frac{\langle g^2\rangle_j}{\kappa j}+\frac{\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j}+\langle\Phi(d,\alpha)_{m_\cdot}\rangle_j+\langle\mathfrak b\rangle_j+\langle h\rangle_j-\langle h\rangle_{j-1}}{\kappa j},
$$
其中分子第二部分各项依次属于 $\mathcal S^0_\infty$、$\mathcal S^0_\infty$、$\mathcal S^{1/2}_3$、$\mathcal S^{1/2}_3$、$\mathcal S^0_2$（$\langle h\rangle\in\mathcal S^1_3$ 的差分），除以 $\kappa j$ 后属于 $\mathcal S^{-1/2}_2$。两式相加，$\langle g^2\rangle_j/(\kappa j)$ 精确相消。最后 $k_j=1+(\langle\varrho\rangle_j+\langle(S\Pi)^2\rangle_j)-\mu_j^2$，$\mu_\infty^2=8C_\pi^2/\kappa$。$\square$

**注 6.2″。** 抵消不依赖任何频率条件：$\langle g^2\rangle$ 中所有依赖相位的零频分量（例如 $\Omega_l+\Omega_{l'}=\pi$ 时 $g^{\Omega_l}g^{\Omega_{l'}}$ 的交叉项，或 $\Omega_l=\frac\pi2$ 时链变量频率 $\pi$ 分量的平方）同时出现在 $-\langle g^2\rangle/(\kappa j)$ 与 $\langle(S\Pi)^2\rangle$ 中，只差 $O(j^{-1})$。唯一不被抵消的是均值剪切 $\mu$ 的平方，而链变量中 $\Pi$ 的零频只能来自 $m$ 变量的 $\nu\in\{0,\pi\}$，其中 $\nu=0$ 的贡献是 $O(j^{-1})$（引理 6.1′(b) 的 $\mathcal S^{-1/2}_2$ 项乘以 $\mathfrak w$）。

### 6.3 矩阵元的展开

**引理 6.3′。** 在 (H1′)–(H4′) 下，对大 $j$，O2 (22) 的标度矩阵满足
$$
\widetilde M_j=I+\mathrm{Nil}(-\pi_j-\Delta H_j)+\varepsilon_jG_j+E_j+\mathcal U_j+R_j ,
\tag{23}
$$
其中 $\pi_j$、$\varrho_j$ 由 (19)(21)，$G_j=\begin{pmatrix}-\pi_j&1\\-(1+\varrho_j)&0\end{pmatrix}$；$E_j$ 为实矩阵，元素属于 $\mathcal T^{-1}_1$；$\sum\|R_j\|<\infty$；$H_j:=\alpha_{m_j-1}g^{\rm sm}_j/s_{j-1}$，$g^{\rm sm}_j:=e^{\rm sm}_{m_j-1}-e^{\rm sm}_{m_j-2}$；$\mathcal U_j=\begin{pmatrix}-\mathcal Q^{\rm sm}_{m_j}/A_j&0\\-\mathcal Q^{\rm sm,2}_{m_j}/s_j&0\end{pmatrix}$，$\mathcal Q^{\rm sm}$ 为 $\mathcal Q(a)$ 中至少含一个 $e^{\rm sm}$ 而不含 $t$ 的各项之和，$\mathcal Q^{\rm sm,2}:=\mathcal Q^{\rm sm}-\Phi(\alpha,e^{\rm sm})$。并且对每个 $\tau>0$，大 $j$ 时
$$
|H_j|\le(1+\tau)\frac{4\eta}\kappa\varepsilon_j,\qquad
\frac{|\mathcal Q^{\rm sm}_{m_j}|}{A_j}\le(1+\tau)\frac{2\eta}j,\qquad
\frac{|\mathcal Q^{\rm sm,2}_{m_j}|}{s_j}\le(1+\tau)\frac{4\sqrt2(\bar C+\tau)}{\sqrt\kappa}\frac\eta j .
\tag{24}
$$

*证明。* 逐项沿用 O2 引理 6.3 的证明 (i)–(v)，改动如下。记 $\bar a:=\alpha+d$，$A^{\rm str}_j:=\bar a_{m_j}\bar a_{m_j+1}=\alpha_{m_j}\alpha_{m_j+1}(1+X_j)$，$X_j:=\frac{d_{m_j+1}}{\alpha_{m_j+1}}+\frac{d_{m_j}}{\alpha_{m_j}}+\frac{d_{m_j}d_{m_j+1}}{\alpha_{m_j}\alpha_{m_j+1}}\in\mathcal T^{-1/2}_3$；$\alpha_{m_j}\alpha_{m_j+1}=4j^2(1+\mathcal S^{-1}_\infty)$ 对一切 $\sigma>0$ 成立（引理 3.2(c)）。$A_j-A^{\rm str}_j$ 由含 $e^{\rm sm}+t$ 的项组成，$|A_j-A^{\rm str}_j|\le Kj(\eta+|t_{m_j}|+|t_{m_j+1}|)+K$。

(i) $(1,2)$ 元：O2 的推导逐字成立（$\delta+e^{\rm str}$ 换为 $d$），$(\widetilde M_j)_{12}=\varepsilon_j+\mathcal T^{-1}_1+\ell^1$。

(ii) $(2,1)$ 元：由 (21)，$Q^{\rm str}_j=s_j\pi_j+\kappa j(1+\varrho_j)$ 精确成立，且 $\kappa j/s_j=\varepsilon_j$，故
$-\widetilde Q_j/s_j=-\pi_j-\varepsilon_j(1+\varrho_j)-\mathcal Q^{\rm sm}_{m_j}/s_j-\mathcal Q^t_{m_j}/s_j+z/s_j$，
不再有 O2 中 $\hat\pi-\pi$ 的修正。$\mathcal Q^t$（至少含一个 $t$ 的各项）可和的论证同 O2 (ii)，$\delta$ 换为 $d$：$|\Phi(d,t)_m|,|\Phi(t,d)_m|\le K\sqrt m\sum_{|k-m|\le2}|t_k|$，$|\Phi(\alpha,t)_m|\le(m+K)\sum_{|k-m|\le2}|t_k|$，其余 $\le K\sum_{|k-m|\le2}|t_k|$；除以 $s_j$ 后对 $j$ 求和被 $K\sum_mm^{-1/2}|t_m|$ 控制。$e^{\rm sm}$ 项：由 (I1)（$f=\alpha$，$d$ 换为 $e^{\rm sm}$）$\Phi(\alpha,e^{\rm sm})_{m_j}=\alpha_{m_j}g^{\rm sm}_{j+1}-\alpha_{m_j-1}g^{\rm sm}_j$，O2 中 $\Phi(\alpha,e^{\rm sm})_{m_j}/s_j-\Delta H_j=O(\eta j^{-3/2})$ 的计算逐字成立。于是 $(\widetilde M_j)_{21}=-\pi_j-\Delta H_j-\varepsilon_j(1+\varrho_j)-\mathcal Q^{\rm sm,2}_{m_j}/s_j+\ell^1$。

(iii) $(1,1)$ 元：$|Q^{\rm str}_j|\le Kj^{3/2}$，$|Q^{\rm str}_j/A_j-Q^{\rm str}_j/A^{\rm str}_j|\le Kj^{-3/2}(\eta+|t_{m_j}|+|t_{m_j+1}|)+Kj^{-5/2}$，可和（$t$ 有界）。$s_j\pi_j/A^{\rm str}_j=\pi_j\frac{s_j}{s_{j-1}}\frac{s_{j-1}}{A^{\rm str}_j}=\pi_j(1+\mathcal S^{-1}_\infty)(\varepsilon_j+\mathcal T^{-1}_1+O(j^{-2}))=\varepsilon_j\pi_j+\mathcal T^{-1}_1+\ell^1$（$\pi\in\mathcal T^0_2$ 有界）；$\kappa j(1+\varrho_j)/A^{\rm str}_j\in\mathcal T^{-1}_1+\ell^1$；$\mathcal Q^t/A$、$z/A$ 可和。于是 $(\widetilde M_j)_{11}=1-\varepsilon_j\pi_j+\mathcal T^{-1}_1-\mathcal Q^{\rm sm}_{m_j}/A_j+\ell^1$。

(iv) $(2,2)$ 元同 O2：$s_{j-1}/s_j\in1+\mathcal S^{-1}_\infty$。

合并 (i)–(iv) 得 (23)，其中 $E$ 的 $(2,1)$ 元为零。

(v) 界 (24)：同 O2 (v)，只把 $\alpha_k\le k+\frac34$ 换为 $\alpha_k\le k+\frac{1+\sigma}2$（引理 3.2(a)），把 $|C|$ 换为 $\bar C+\tau$：大 $m$ 时 $|\delta_m|\le(\bar C+\tau)\sqrt m$、$|\Delta\delta_k|\le|\delta_{k+1}|+|\delta_k|\le2(\bar C+\tau)\sqrt{k+1}$，故 $|\Phi(\delta,e^{\rm sm})_m|\le4(\bar C+\tau)\eta\sqrt m$、$|\Phi(e^{\rm sm},\delta)_m|\le4(\bar C+\tau)\eta\sqrt{m+1}$；$|\Phi(e^{\rm sm},\alpha)|$、$|\Phi(e^{\rm str},e^{\rm sm})|$、$|\Phi(e^{\rm sm},e^{\rm str})|$、$|\Phi(e^{\rm sm},e^{\rm sm})|\le K\eta$；$|\Phi(\alpha,e^{\rm sm})_m|\le2\eta(\alpha_m+\alpha_{m-1})\le2\eta(2m+1+\sigma)$。代入 $A_j=4j^2(1+O(j^{-1/2}))$、$m_j=2j+r$、$s_j=2\sqrt\kappa j^{3/2}$ 即得。$\square$

### 6.4 定理 B′ 的证明

令 $\widehat W_j:=(I+\mathrm{Nil}(H_j))W_j$（第一分量仍为 $u_j$），$\widehat M_j:=(I+\mathrm{Nil}(H_{j+1}))\widetilde M_j(I-\mathrm{Nil}(H_j))$，$\det\widehat M_j=\det\widetilde M_j=(1-\frac1j)^{3/2}$。O2 (31)(32) 的计算只用到 $G_j$ 的形状与 (24)，逐字成立：
$$
\widehat M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+U_j+\widehat R_j,\qquad U_j:=\mathcal U_j+\varepsilon_j\begin{pmatrix}-H_j&0\\-H_{j+1}\pi_j&H_{j+1}\end{pmatrix},
\tag{25}
$$
$\sum\|\widehat R_j\|<\infty$。由 (24)，$\varepsilon_j|H_j|,\varepsilon_j|H_{j+1}|\le(1+\tau)\eta/j$；由引理 6.1′(c)，大 $j$ 时 $|\pi_j|\le|\Pi_j|+|\Pi_{j+1}|\le\frac{2\bar C}{\lambda\sqrt{2\pi}}+2\tau=\frac{4\sqrt2\bar C}{\sqrt\kappa}+2\tau$。于是（算子范数不超过元素绝对值之和）
$$
\|U_j\|\le(1+\tau)\frac\eta j\Bigl(2+\frac{4\sqrt2(\bar C+\tau)}{\sqrt\kappa}+1+|\pi_j|+1\Bigr)\le(1+\tau')\frac{c_B\eta}j,\qquad c_B:=4\mathfrak c ,
\tag{26}
$$
$\tau'\to0$（$\tau\to0$）。现在验证定理 A″ 的假设：(A1″) 由引理 6.1′(a) 与 (19)；(A2″) 由 (21) 与引理 6.2′，$\mu_\infty=2\sqrt2(-1)^rC_\pi/\sqrt\kappa$，$k_\infty=1-8C_\pi^2/\kappa$，在 (i)(ii) 中 $k_\infty\ne0$；(A3) 由引理 6.3′；(A4) 以 $\mathfrak u=(1+\tau')c_B\eta$；(A5) 由 (25)；(A6) 与 (A6⁻) 由 $\det\widehat M_j=(1-\frac1j)^{3/2}$，$\beta=\frac34$（$\prod_{k=j'}^{n-1}=((j'-1)/(n-1))^{3/2}$）。

*(i)。* $k_\infty=1-q_\pi>0$，$\mu_\infty^2=q_\pi$。由 (7)，$1+\mu_\infty^2+k_\infty=2$，$(1+\mu_\infty^2-k_\infty)^2+4\mu_\infty^2k_\infty=4q_\pi$，故 $\varkappa_V=(1+\sqrt{q_\pi})/\sqrt{1-q_\pi}$，即 (18)。由引理 6.1′(c)，$c_A\le(1+\varkappa_V)\mathfrak c^2$，故 $c_A\mathfrak u\le(1+\tau')(1+\varkappa_V)\mathfrak c^2\cdot4\mathfrak c\,\eta=(1+\tau')c_*\eta$。定理 A″(i) 给 $|\widehat W_n|\le K_\tau n^{-3/4+(1+\tau')c_*\eta+\tau}$；$\tau,\tau'$ 任意，$|u_n|\le|\widehat W_n|$，得估计。$\eta=0$ 时 $\mathfrak u=0$，指数为 $-\frac34$。$z$ 只进入可和项 $R$，故对一切 $z\in\mathbb C$ 成立（常数可依赖 $z$）。若 $c_*\eta<\frac14$，取 $\tau$ 使 $-\frac32+2c_*\eta+2\tau<-1$，则正交多项式 $P^{(r)}_j(i)$（链方程 (3) 在 $z=i$ 的解）平方可和，由引理 3.1′(c)（即 CLASSIC-JacobiDeficiency）两链为 $(1,1)$。

*(ii)。* 定理 A″(ii) 给出 $\widehat M$ 系统在 $j\ge j_4$ 上的解 $\widehat W$，$|\widehat W_n|\ge c_1e^{c_2\sqrt n}$。令 $W_j:=(I-\mathrm{Nil}(H_j))\widehat W_j$，它是 O2 (22) 的解，其分量 $(u_j,y_{j-1}/s_{j-1})$ 给出 O2 (21) 在 $j\ge j_4$ 上的解；因 $A_j>0$，链方程 (3) 可向 $j<j_4$ 唯一延拓，得到 (3) 在 $j\ge1$ 各行上的解 $u$。若 $u\in\ell^2$，则 $|y_{j-1}|/s_{j-1}=A_{j-1}|u_j-u_{j-1}|/s_{j-1}\le Kj^{1/2}\|u\|_{\ell^2}$（$A_{j-1}\le Kj^2$），于是 $|\widehat W_j|\le(1+|H_j|)|W_j|\le K'j^{1/2}$，与 $|\widehat W_j|\ge c_1e^{c_2\sqrt j}$ 矛盾。故 $u\notin\ell^2$；由 O2 推论 7.1′，$\mathrm{def}(T^r)=(0,0)$。两链都如此，$\mathrm{def}(T_0)=(0,0)$，$T_0$ 本质自伴。这里 $\eta$ 只需有限：定理 A″(ii) 对 $\mathfrak u$ 无要求。$\square$

## 7. 推论（无条件）

**推论 7.1（阿基米德 σ 链）。** 对一切 $\sigma>0$ 与 $\lambda>0$，$\mathcal P=\varnothing$ 时 $W=-J_\sigma^2+\rho^2N+cI$ 的两条链都是极限圆，链方程 (3) 的一切解为 $O(j^{-3/4})$，$\mathrm{def}(T_0)=(2,2)$。

*证明。* $a=\alpha(\sigma)$ 满足 (H1′)–(H4′)，$L=0$、$e=t=0$、$\eta=0$、$C_\pi=0$；用定理 B′(i)。$\square$

这一推论也可由 O2 定理 B（$C=0$，$e^{\rm str}=\alpha(\sigma)-\alpha(\frac12)\in\mathcal S^0_\infty$，引理 3.2(e)）直接得到，故不算新成果；O2 未写出它。$\sigma=\frac12$ 时与 S-HERMITE-DEFICIENCY、CM22-L1.1 经 O1 字典一致（偶扇区的两条 Fourier 子扇区链各 $(1,1)$）。S-HERMITE-DEFICIENCY 不覆盖 $\sigma\ne\frac12$；本推论补上这一范围的序列模型亏指数，但不涉及 $\sigma\ne\frac12$ 时序列模型与任何微分实现的对应。

**推论 7.2（O2 结果的统一与推广）。**
(a) O2 定理 B 是定理 B′ 在 $\sigma=\frac12$、$L=1$、$\Omega_1\in(0,\pi)\setminus\{\frac\pi2\}$（$4\Omega\notin2\pi\mathbb Z$ 的标准形）时的特例；其常数 $c_*=8\mathfrak c^3$ 不超过 O2 (20)（因 $\bar C\le|C|$）。定理 B′ 不需要非共振假设：$L=1$ 时 O2 定理 B 的结论 $k_\infty=1$ 在 $\Omega_1\in\{0,\frac\pi2\}$ 仍成立，只在 $\Omega_1=\pi$ 处改为 $k_\infty=1-8C_1^2\cos^2\varphi_1/\kappa$（与 O2 命题 7.2 一致；O2 §0 第 4 条「非共振条件不可整体删去」指的是结论 $k_\infty=1$ 不能推广到 $\Omega=\pi$）。
(b) O2 命题 7.2 的序列 $a_m=\alpha_m\exp(C(-1)^mm^{-1/2})$ 满足 (H1′)–(H4′)：$\sigma=\frac12$、$L=1$、$\Omega_1=\pi$、$C_1=C$、$\varphi_1=0$，$e^{\rm str}=\hat e\in\mathcal T^0_\infty(\{0,\pi\})$（O2 命题 7.2(b) 的证明），$t=0$、$\eta=0$。故 $C_\pi=C$，定理 B′ 重现命题 7.2(c)(d)：$C^2<2\pi\lambda^2$ 两链极限圆、解为 $O(j^{-3/4})$；$C^2>2\pi\lambda^2$ 两链极限点。新增的是：加上任意有限多条其他谱线与结构化余项后结论不变，且极限点侧对任意有界的无结构余项成立。
(c) O2 注 7.3 的 $\Omega=\frac\pi2$ 情形：对一切 $C,\varphi$、$\lambda>0$，$k_\infty=1$，两链极限圆。这把注 7.3 的首项核对升为定理。

**推论 7.3（共振不产生额外均值；多谱线代理链）。** 设 $\sigma>0$，$L\ge1$，$\Omega_1,\dots,\Omega_L\in[0,\pi)$ 两两不同，$C_l,\varphi_l$ 任意，$e^{\rm str}\in\mathcal T^0_3$，$a_m:=\alpha_m(\sigma)+\sqrt m\sum_lC_l\cos(\Omega_lm+\varphi_l)+e^{\rm str}_m$（$m\ge m_0$），$m<m_0$ 时 $a_m:=\alpha_m(\sigma)$，$m_0$ 取得使 $a_m>0$。则对一切 $\lambda>0$，$k_\infty=1$，两条链的一切解为 $O(j^{-3/4})$，两链极限圆。特别地，频率关系 $\Omega_2+\Omega_3=\pi$、$\Omega_5+\Omega_{3/2}=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$、$2\Omega_2=\Omega_7$ 不产生额外均值；以 A-CLOSURE-DEFECT 的 $\{2,3\}$ 线表（七条线，取任意相位）构造的有限谱线代理链对一切 $\lambda>0$ 极限圆。

*证明。* $\Omega_l\ne\pi$，故 $C_\pi=0$。$|\delta_m|\le(\sum_l|C_l|)\sqrt m$，$e^{\rm str}$ 有界，$\alpha_m\ge m$，故 $m_0$ 充分大时 $a_m>0$，(H1′)–(H4′) 以 $e^{\rm sm}=t=0$、$\eta=0$ 成立；用定理 B′(i)。A 路线频率 $|\Omega_\gamma|<\pi$，化为标准形后落在 $[0,\pi)$。$\square$

这把 O2 推论 8.1（单频代理链，即 A-DEFICIENCY-NOT-PREASYMPTOTIC 所用的代理链）推广到任意有限谱线代理链；对 A-DEFICIENCY-NUM 在真链 $n\le10^3$ 上所测的极限圆迹象（含 $\{2,3\}$），本推论给出多谱线代理链层面的对应定理，对真链不作结论（§8）。A-FLOQUET-NO-BLOCK（`NUM`）记载 $(\Omega_2,\Omega_6)$ 双频代理链在 Floquet 块下「全部发散」；那里发散的是该方法自己的可观测量 $D(M)=\Phi_C(M)-\Phi_0(M)$（块旋转角累加之差，定义见 A-FLOQUET-BLOCK-LENGTH），不是解的大小，与本推论不矛盾；§9 [A] 中含 $\Omega_2$、$\Omega_6$ 的七线代理链实测 $k_{\rm meas}\approx1$、$\sum|u|^2$ 收敛。

## 8. 实际 $(\mathcal P,\sigma)$ 的条件式

**输入 $(\mathrm S_{\mathcal P,\sigma})$（有限谱线共振律；本地命名，未证）。** 实际 $a_m:=a_m(\mathcal P,\sigma)$ 满足：存在整数 $L\ge0$ 与标准形参数 $(C_l,\Omega_l,\varphi_l)_{l\le L}$，使对每个 $\eta>0$ 存在 $m_0(\eta)$ 与实序列分解
$$
a_m-\alpha_m(\sigma)-\sqrt m\sum_{l=1}^LC_l\cos(\Omega_lm+\varphi_l)=e^{\rm str}_m+e^{\rm sm}_m+t_m\qquad(m\ge m_0(\eta)),
$$
$e^{\rm str}\in\mathcal T^0_3$（有限频率集），$\sup|e^{\rm sm}|\le\eta$，$t$ 有界且 $\sum m^{-1/2}|t_m|<\infty$；分解可随 $\eta$ 变。**弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$**：同样的分解只对某个有限 $\eta$ 存在。

**推论 8.1（THM-COND）。** 设 $\mathcal P$ 有限、$\sigma>0$、$\lambda>0$。
(a) 在 $(\mathrm S_{\mathcal P,\sigma})$ 下，若 $C_\pi^2<2\pi\lambda^2$，则 $\mathrm{def}(T_0)=(2,2)$，每条 Fourier 子扇区链为 $(1,1)$，链方程 (3) 的一切解为 $O(j^{-3/4+\tau'})$（任意 $\tau'>0$）。
(b) 在 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ 下，若 $C_\pi^2>2\pi\lambda^2$，则 $\mathrm{def}(T_0)=(0,0)$。
(c) 特别地，若 $(\mathrm S_{\mathcal P,\sigma})$ 中没有 $\pi$ 线，则对一切 $\lambda>0$，$\mathrm{def}(T_0)=(2,2)$。

*证明。* 引理 3.1′ 适用。(a) 取 $\eta>0$ 使 $c_*\eta<\min(\frac14,\frac{\tau'}2)$（$c_*$ 由 (18)，只依赖 $C_\pi$、$\bar C$、$\lambda$），用定理 B′(i)。(b) 用定理 B′(ii)。(c) 由 (a)，$C_\pi=0$。$\square$

**引理 8.2（无穷谱线与有限谱线形式不相容）。** 设 $f_m=\sqrt m\sum_{k\ge1}c_k\cos(\nu_km+\psi_k)$，$\nu_k\in(0,\pi)$ 两两不同，$\sum_k|c_k|<\infty$，且有无穷多个 $c_k\ne0$。则不存在 $m_0$、有限谱线和 $\delta$（标准形）、$e^{\rm str}\in\mathcal T^0_3$ 与有界实序列 $e^{\rm sm}$、$t$，使 $f=\delta+e^{\rm str}+e^{\rm sm}+t$ 在 $m\ge m_0$ 上成立。

*证明。* 设存在。取 $k$ 使 $c_k\ne0$ 且 $\nu_k$ 不是 $\delta$ 的频率（$\delta$ 只有有限个频率）。考虑窗口平均 $\mathcal A_M(x):=\frac1M\sum_{m=M}^{2M-1}m^{-1/2}x_me^{-i\nu_km}$。右端 $e^{\rm str}+e^{\rm sm}+t$ 有界，故其 $\mathcal A_M\to0$；$m^{-1/2}\delta_m$ 是频率不等于 $\nu_k$ 的有限三角和，且其频率 $\Omega\in[0,\pi]$ 满足 $\Omega+\nu_k\in(0,2\pi)$，故 $\mathcal A_M(\delta)\to0$。左端 $m^{-1/2}f_m$ 的级数一致收敛（$\sum|c|<\infty$），可逐项求极限：$\nu\in(0,\pi)$ 且 $\nu\ne\nu_k$ 时 $\frac1M\sum\cos(\nu m+\psi)e^{-i\nu_km}\to0$，而 $\nu=\nu_k$ 时 $\to\frac12e^{i\psi_k}$（$2\nu_k\notin2\pi\mathbb Z$），故 $\mathcal A_M(f)\to\frac12c_ke^{i\psi_k}\ne0$，矛盾。$\square$

有界项可并入 $e^{\rm sm}$，故若 $a_m-\alpha_m(\sigma)-f_m$ 在尾部有界（$f$ 如引理 8.2），则 $(\mathrm S_{\mathcal P,\sigma})$ 与 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ 都不成立。

**与已有记录的关系。**
- $\sigma=\frac12$、$\mathcal P=\{2\}$：O2 的 (S) 是 $(\mathrm S_{\{2\},1/2})$ 在 $L=1$、$4\Omega\notin2\pi\mathbb Z$ 时的情形；推论 8.1 包含 O2 推论 8.2，并允许多条线与任意频率。
- $\sigma=\frac12$、$\mathcal P=\{p\}$：A-CLOSURE-DEFECT 的选择规则（`NUM`）与其更正给出的形状是主线 $\Omega_p$ 加 $2\Omega_p$ 处的 $O(1)$ 二次谐波；若该形状（连同 O2 §10 (S2) 那类常数项与小尾）升为定理，则 $(\mathrm S_{\{p\},1/2})$ 以 $L=1$ 成立，$\Omega_p\in(0,\pi)$，由推论 8.1(c) 得对一切 $\lambda>0$ 为 $(2,2)$。主线部分即 UNVER-RESONANCE-LAST-STEP 对 $p$ 的版本。
- $\sigma=\frac12$、$|\mathcal P|=r\ge2$：A-JACOBI-RESONANCE 的 ⛔ 更正与 A-CLOSURE-DEFECT 登记 $\sqrt n$ 分量由 $\mathrm{sf}(\Gamma_+)$ 加近 1 族 $p^a/q^b\to1$ 承载（`NUM`）；近 1 族来自 $\log q/\log p$ 的渐近分数与中间分数，是无穷序列，所测振幅随高度递减（$\{2,3\}$ 中 $9/8$ 为 $0.045$、$32/27$ 为 $0.016$，其余 $<0.002$）。若其中无穷多条振幅非零、振幅绝对可和，并且 $a_m-\alpha_m$ 与全部谱线之和的差在尾部有界（即 A-JACOBI-RESONANCE（`CONJ`）的「$+O(1)$」形式，未证），则由引理 8.2，$(\mathrm S_{\mathcal P,1/2})$ 与 $(\mathrm S^{\rm w}_{\mathcal P,1/2})$ 都不成立，推论 8.1 不适用；需要无穷谱线版本的定理 B′（§10）。若近 1 族只有有限多条非零，则推论 8.1(c) 适用（$|\Omega_\gamma|<\pi$）。语料没有判定是哪一种。
- $\sigma\ne\frac12$：语料中的共振律与选择规则都只在 $\sigma=\frac12$ 登记（$a^{\mathsf V}_n-a^\infty_n$ 以 $a^\infty_n=\alpha_n(\frac12)$ 为参照）。$(\mathrm S_{\mathcal P,\sigma})$ 在 $\sigma\ne\frac12$ 没有证据。

**注 8.3（不承重）。** C-PRIME2 三条记录（THM，仅 $\mathcal P=\{2\}$，$\sigma\in[\frac14,\frac34]$）给出的是比值公式、逆 Gram 末对角极限与响应趋零等定性信息。O2 推论 8.3 的论证在以 $\alpha(\sigma)$ 代 $\alpha(\frac12)$ 后照样成立，三类例子的亏指数现由本文件判定：交错例 $a_m=\alpha_m(\sigma)\exp(C(-1)^mm^{-1/2})$ 满足 (H1′)–(H4′)（$C_\pi=C$，$e^{\rm str}\in\mathcal T^0_\infty(\{0,\pi\})$，$t=0$），$C^2>2\pi\lambda^2$ 时由定理 B′(ii) 两链极限点；$a=\alpha(\sigma)$ 由推论 7.1 两链极限圆；指数余弦例 $a_m=\alpha_m(\sigma)\exp(Cm^{-1/2}\cos(\Omega m+\varphi))$（$\Omega\in(0,\pi)$）由定理 B′(i) 以 $\eta=0$ 两链极限圆。故这类定性信息不足以决定亏指数。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-unified-check.py`，输出 `route-c/evidence/route-c-o3-unified-check.out.txt`（双精度，约 20 秒）。链方程用 O2 §6.2 的 $(x,y)$ 一阶形式推进到 $j\approx10^6$，$z=0$，初值 $x_1=1$、$y_0=0$；$k_{\rm meas}$ 由 $[10^5,10^6]$ 上 $u_j$ 的变号数与 $k=1$ 时的预言转角 $\sqrt\kappa(\sqrt{j_2}-\sqrt{j_1})/\pi$ 之比的平方得到；小 $m$ 处取 $a_m=\alpha_m(\sigma)$ 以保正性。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [S] | (I1)(I2)、(20)(21) 的 $\mathfrak b_j$ 恒等式（引理 6.1′(e)）、O2 (11)(12) 在一般 $\Pi$ 下、O2 (31) 的预剪切恒等式、$\widehat N$ 的迹、行列式、特征多项式与特征向量（$k>0$ 与 $k<0$）、$\det(V_\infty^*V_\infty)=4k$、(7) 与 (18) 的条件数公式、$\langle g\rangle_j/(C_\pi\sqrt j)\to\mp2\sqrt2$ | — | sympy 全部为真；条件数公式对 200 组随机参数的误差 $\le4.4\times10^{-15}$ | 代数恒等式核对 |
| [I] | (I1)(I2) 在随机序列上 | 0 | 误差 $\le3.6\times10^{-15}$ | 浮点核对 |
| [M] | Hann 窗口均值 $\mu$、$\langle\varrho+(S\Pi)^2\rangle$、$k$；七组：$\{2,3\}$ 型四线、$\Omega_2,\Omega_3$ 强交叉共振（$C=2,2$）、$\Omega=\frac\pi2$ 两种相位、交错线加 $\Omega_2$、交错线 $\varphi=\frac\pi3$ 加 $\Omega_3$（$\sigma=1.5$）、$\Omega=0$ 线加 $O(1)$ 谱线 | $\mu_\infty=\pm0.3989,\pm0.5585$ 或 $0$；$k_\infty=1,0.8408,0.6881$ | $\mu$ 四位一致；$k$ 在 $J=9\times10^5$ 处 $1.0000$、$0.8408\sim0.8409$、$0.6879\sim0.6882$；无交错线时 $\langle\varrho+(S\Pi)^2\rangle$ 按 $J^{-1}$ 衰减（$2.3\times10^{-4}\to2.5\times10^{-6}$），有交错线时按 $J^{-1/2}$ | 引理 6.2′ 的抵消与 $\mu_\infty$ 公式 |
| [A] 椭圆 | $\{2,3\}$ 型七线（$\lambda=0.2,1$）、强交叉共振、$\Omega=\frac\pi2$、$\Omega=0$、阿基米德 $\sigma=0.25,2$、$\sigma=2$ 加两线、交错线 $C_\pi=0.5,1.4$ 加 $\Omega_2$、$\sigma=1.5$ 交错 $\varphi=\frac\pi3$、随机 $\lvert e^{\rm sm}\rvert \le0.05$ | $k=1$；$0.9602$、$0.6881$ | $k_{\rm meas}=0.996\sim1.003$；$0.9601$、$0.6881$；包络指数 $-0.751\sim-0.756$；$\sum\lvert u\rvert ^2$ 在 $10^4,10^5,10^6$ 处收敛 | 定理 B′(i) 与推论 7.1–7.3；随机无结构项无可见影响（定理的 $c_*\eta$ 是最坏情形） |
| [H] 双曲 | $C_\pi=1$ 加 $\Omega_2,\Omega_3$（$\lambda=0.3$）、$C_\pi=0.9$ 加 $\Omega=\frac\pi2$、$\sigma=2$ 交错 $\varphi=\frac\pi4$、第一组加随机 $\lvert e^{\rm sm}\rvert \le1$ | $\log\lvert u_j\rvert \approx A\sqrt j$，$A=\sqrt{\lvert k_\infty\rvert \kappa}=1.8644$、$1.3986$、$2.8209$ | 拟合 $A=1.8644$、$1.3986$、$2.8209$（四位一致），$[10^5,10^6]$ 上无变号，$\log\lvert u\rvert \approx1.4\times10^3\sim2.8\times10^3$ | 定理 B′(ii)，含大的无结构项 |
| [D] | A 路线 $\{2,3\}$ 线表的 $\Omega_\gamma$、$2\Omega_\gamma$ 与比值 $\lvert e^{i\Omega}-1\rvert /\lvert e^{2i\Omega}-1\rvert =1/(2\lvert\cos\frac\Omega2\rvert)$ | — | 全部 $\lvert\Omega_\gamma\rvert <\pi$；比值 $0.50\sim1.54$，近 1 族约 $0.50$ | §10 无穷谱线草图中第一次平均没有小除数的依据 |

## 10. 障碍记录（替代路线库 §8 模板）

- **原目标及精确量词。** 一般有限 $\mathcal P$、全部 $\sigma>0$、给定 $\lambda>0$：$W=-J_\sigma^2+\rho^2N+cI$（$\rho,c$ 阿基米德规范）在 $c_{00}$ 上的闭包 $T_0$ 的亏指数，以及清楚指定的自伴延拓数据（主计划 O3：完整参数范围、边界型、延拓数据）。
- **断点位置与目前最强的严格结论。** 无条件：引理 3.1′、3.2；定理 A″、B′（有限谱线调制链类的亏指数二择一，临界情形除外，对一切 $\sigma>0$、一切频率配置）；推论 7.1–7.3；引理 8.2。条件：$(\mathrm S_{\mathcal P,\sigma})$ ⟹ $C_\pi^2<2\pi\lambda^2$ 时 $(2,2)$；$(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ ⟹ $C_\pi^2>2\pi\lambda^2$ 时 $(0,0)$。断点：$(\mathrm S_{\mathcal P,\sigma})$；$|\mathcal P|\ge2$ 时可能需要无穷谱线；临界情形；延拓数据。
- **障碍类型及证据强度。** 条件式。$(\mathrm S_{\mathcal P,\sigma})$ 的证据只有 $\sigma=\frac12$ 的数值与 A 路线的 `CONJ`／`OPEN` 结构；$|\mathcal P|\ge2$ 时 `NUM` 读数（近 1 族）提示有限谱线形式可能不成立。
- **路线 audit_two（选择）。** 关键引理：引理 4.1、定理 A″、引理 5.1、6.1′–6.3′；输入 $(\mathrm H1')$–$(\mathrm H4')$；损失：椭圆侧无结构余项的指数损失 $c_*\eta$；不换对象；已完成到二择一与条件式。下一步见以下三条。
- **路线 (b′)：无穷谱线版本（未证，草图）。** 机制差异：把有限频率集换成振幅绝对可和的可数频率集。观察：(1) 由 (21) 与 $\Pi_j^2=\mathfrak w_j^2g_j^2$，剪切后 $G'$ 的 $(2,1)$ 元为 $-(1+\varrho_j+\Pi_{j+1}^2)$，其中 $\varrho_j+\Pi_{j+1}^2=(\Pi_{j+1}^2-\Pi_j^2)+\frac{h_j-h_{j-1}}{\kappa j}+O(j^{-1/2})$ 除 $O(j^{-1/2})$ 外是精确离散导数，原函数显式，没有小除数；(2) 对角元 $\pm\Pi_{j+1}$ 的同调方程中，单条线的分子带因子 $|e^{i\Omega}-1|$、除数为 $|e^{2i\Omega}-1|$，比值 $1/(2|\cos\frac\Omega2|)$ 只在 $\Omega\to\pi$ 时发散（§9 [D]：A 路线线表的比值 $0.50\sim1.54$，近 1 族约 $0.50$）；(3) 第二次平均中乘积的频率 $2(\Omega\pm\Omega')$ 在近 1 族内可彼此接近，需要「振幅乘积除以频率差」可和一类的分离条件。输入：振幅绝对可和与上述分离条件——目前最多只有 `NUM`。损失：需要两项新输入，常数依赖分离常数。是否换对象：否。已检验到哪步：只有上述三点观察与 §9 [D] 的比值表，未写出任何估计。下一步：在分离条件下证明第二次平均的同调方程可解、余项可和，再验证 (A2″) 在可数频率集下的类比。
- **路线 (c)：自伴延拓的边界数据（未做）。** 在极限圆区域（$\eta=0$ 或 $\sum\|U_j\|<\infty$）把定理 A″(i) 加强为 Levinson 型渐近 $u_j=j^{-3/4}(A\cos\Theta_j+B\sin\Theta_j)+o(j^{-3/4})$，定义边界值 $(A(u),B(u))$ 并把 Wronskian 边界型 $\lim_jA_j(\bar u_jv_{j+1}-\bar u_{j+1}v_j)$ 写成 $\bar A(u)B(v)-\bar B(u)A(v)$ 的常数倍；由此以 $U(2)$（与 $\Gamma$ 交换者为 $U(1)^2$）参数化 $T_0$ 的自伴延拓，并在 $\mathcal P=\varnothing$、$\sigma=\frac12$ 处与 O1 的 $W_{sa}$ 边界条件（$b=V^*\mathbf 1_I$）对照，给出一般 $(\mathcal P,\sigma)$ 的明确选择。输入：定理 A″(i) 在 $\mathfrak u=0$ 时的对角化系统（O2 (17) 中 $U^\sharp=0$）、Jacobi 矩阵极限圆情形的标准边界型理论（背景）、O1 的边界向量。损失：只覆盖无结构余项可和（如 $\eta=0$）的有限谱线类，实际链仍以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件。是否换对象：否（同一 $T_0$，只给出延拓的参数化与选择）。双向无界时不得无依据调用 Friedrichs 延拓。
- **路线 audit_four、audit_five（排除）。** audit_four：可用块长是同时丢番图逼近，真链上不存在（BLOCKED-A-FLOQUET-BLOCK、A-FLOQUET-NO-BLOCK）；audit_two 对有限频率集不触及它。audit_five：Kato 论证已被否定，定性比较被 O2 推论 8.3 阻断。
- **本次记录选择继续的路线与依据。** audit_two：它对一切频率配置给出统一的严格二择一，并把 O2 的三个结论（定理 B、命题 7.2、注 7.3）收进一个定理；audit_one 情形爆炸，audit_three 等价而更繁，audit_four、audit_five 被阻断。
- **本次记录实际完成的证明及其文件位置。** 本文件 §3–§8。
- **尚未解决的最小断点。** (1) $(\mathrm S_{\mathcal P,\sigma})$：对 $\sigma=\frac12$、$\mathcal P=\{p\}$ 即 O2 的 (S1)(S2)（UNVER-RESONANCE-LAST-STEP 与第二阶共振律）；(2) $|\mathcal P|\ge2$：近 1 族是否只有有限多条非零，否则需要路线 (b′)；(3) $\sigma\ne\frac12$ 的共振律；(4) 临界情形 $C_\pi^2=2\pi\lambda^2$；(5) 延拓数据（路线 (c)）。
- **登记事项（Z1）。** THM-COND 的输入 $(\mathrm S_{\mathcal P,\sigma})$、$(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ 是本地命名，拟在 Z1 登记为 UNVER，并在推论 8.1 的 hyp 中点名（进度台账 z1_followups 同步记录）。
- **原目标是否结清。** 否。O3 记为 `partially_proved`；原 prolate 目标仍为 `partially_resolved`；正式 audit_twenty_seven `OPEN`。
- **建议下一项研究任务及可直接发送的提示词。** 继续 O3 的第二个子命题，优先候选 (c)（O4 需要指定的自伴实现），备选 (b′)；历史任务原文已导出本地；数学问题及当时处置见处置文件 §5。

## 11. 独立复核及处置

完整独立对抗复核（第 1 位代理，专属只读工作区）：PASS；BLOCKER 0／MAJOR 0／MINOR 14（O3R-01–O3R-14，其中 O3R-13、O3R-14 为可选增强），均已处置；原报告 `route-c/reviews/route-c-o3-unified-adversarial-review.md`（sha256 9acda4127e1bcdc3dd8e402ca962f3d05b83798715f94bf731596e0a57304548，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-unified-review-disposition.md`。处置不改数学内容：推论 7.2(a) 的措辞按 O3R-01 改写，其余定理、引理、推论的陈述与证明只做记号改名；新增不承重的注 6.1、注 8.3、§2 的路线说明一段，以及 §10 的模板项与 Z1 登记事项；其余改动是表述、量词、承载与证据标签。

最终独立增量复核（第 2 位代理，专属只读快照）：PASS; BLOCKER 0 / MAJOR 0 / MINOR 7 (O3I-01..O3I-07, of which O3I-06/07 optional) + 3 info, all disposed textually after the review: root README quantifier c_*eta<1/4 and the eta/e/t hypotheses in the next prompt, ledger scope sync for Theorem A'' notation and quantifiers, change-summary wording (Cor 7.2(a) wording, added remarks, steps 2/3), O2 Cor 8.3 citation sites in the input table, frozen evidence script and output archived with hashes and the six relabelled lines listed, gamma_* renamed frak g_*, ref-column completion, minimal diff count added to validation; the reviewer judged no further incremental review necessary; no further mathematical change；原报告 `route-c/reviews/route-c-o3-unified-incremental-review.md`（sha256 c8075358d19c2047168e3268c9b6a43b42b19271e66fdb8914b8c21322427ccf，按字节保存）。
