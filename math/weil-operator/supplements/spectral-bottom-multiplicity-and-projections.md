> 2026-10-25 按数学成果整理的派生正文。保留依据：完整派生正文；graph-core/型对偶残差/whole-cluster Ritz投影等新增部分仍未独立复核。 原始来源及原指纹见 [sources.json](../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 谱底、重数与谱投影：从宇称结构到指定基态的实零点接口

**第二专题修订稿｜派生数学文稿｜2026-10-16**

数学来源固定为 `Lorie-nyan/RH@782b04a36528bdd11dd086fec47de896affa2671`。本稿承接第一专题交付提交 `3e55ae61db67ceca759f2e521cb29327159cd5ea`，不改变该专题正文。GAP2 消费者仅按另行只读核对的 已删除的 GAP2 历史来源 对接；这个较新快照不是旧证明的来源提交。

## 导言

完整半局部 Weil 算子的基态问题包含三个不能互换的对象：最低特征值、整个最低本征空间，以及在该空间中选出的向量。重数转移说明，在固定参数处两个宇称谱底不相等，已经足以保证完整谱底单重；它不提供随参数一致的谱隙。谱投影的逼近能够控制整个本征空间，却未必指定其中哪个向量继承有限截断的实零点性质。这正是本专题需要为 GAP2 说明的接口。

[MR] 已将原函数对易式、重数转移、正则性亏损及谱底等价写成完整论文；[RZ] 已完整证明无宇称假设的实零点定理及退化极限版本。本稿不再复制这两篇论文。第 1—4 节把需要消费的陈述、量词和短推论连接起来，并给出旧 attempts 到规范论文的映射。第 5 节补写型 Galerkin 逼近的**整个谱投影收敛**与归一化选择估计；第 6—7 节把这些输出接到实零点与 GAP2 的指定向量，保留每一个尚未兑现的谱分离或选择前提。

既有正式记录保持其 `THM`、`THM-COND`、`WARN` 等状态。[MR] 本身仍是包外作者稿，其归档不等于全文复核；本次已阅读所用定理及证明，并与正式记录的相应部分核对，但不据此升级全篇。本文标作“本次补证”的结果给出完整证明，尚未经独立审查，也未收入正式索引。标签 `SM-*` 是本专题局部标签，不是新的正式记录或 GAP2 目标 ID。

<a id="SM-COVERAGE"></a>
### 已有稿件的覆盖与复用（`SM-COVERAGE`）

| 旧来源 | 本次记录复用目标 | 保留范围与处理 |
|---|---|---|
| `route-a/legacy/attempts/limit/primitive-commutator.md` §2—5 | [MR] `thm:commutator`、`thm:multiplicity`、`thm:bottom` | 对易式、重数差、精确正则子空间及逐参数谱底等价；长证明引用完整论文，正式状态仍按各自旧 ID |
| 同一 attempt §6 | [MR] `thm:first-contact`、`prop:resolvent-tests` | 整个本征空间的投影检测；不把首次接触的两支排除视为已证 |
| `route-a/legacy/attempts/limit/simplicity-not-gap.md` §2.4 | [MR] 的有限截断部分及本稿 §4 | 有限维定理 M、推论 M1—M3；短代数链保留在本稿，过时的开放状态按正式记录区分 |
| `route-a/legacy/attempts/object/type52-parity-free-real-zeros.md` | [RZ] `RZ-A`、`RZ-C`、`RZ-COSTS` | 已被规范稿覆盖，不另写平行实零点论文 |
| 截断传递与退化极限的既有论证 | [RZ] `RZ-TRUNC-SIMPLE`、`RZ-C-DEGENERATE` | 保留完整假设；补充整个谱投影和指定向量的接口，而不是移除退化版的前提 |
| 去极点基态与分布实现 | [PF] `PF-GROUND`、`PF-REALIZE`、`PF-REALZEROS` | 仅作对象区分；不把去极点基态代替完整基态 |

上表的旧三路线路径用于说明来源；现行位置见本专题 sources.json，引用中的固定提交路径保留其历史含义。未被这些接口实际消费的高阶矩判据、端点渐近展开和参数接触搜索不进入本次记录承重正文。

## 1. 完整对象及原函数接口

<a id="SM-OBJECT"></a>
### 1.1 空间、定义域与谱记号（`SM-OBJECT`）

固定实数 $a>0$，令 $\lambda=e^a$、$L=2a$、$I_a=(-a,a)$、$\mathcal H_a=L^2(I_a,dx)$。内积对第二变元线性。$Z_av$ 为零延拓，
\[
\mathscr FZ_av(t)=(2\pi)^{-1/2}\int_{-a}^{a}v(x)e^{-itx}\,dx,
\qquad \widehat v(z)=\int_{-a}^{a}v(x)e^{-izx}\,dx.
\]
前者用于酉谱表示，后者用于 GAP2 的整函数识别，两者差 $\sqrt{2\pi}$。

首先允许固定的有限非负原子列 $\mathfrak c=\{(\ell_j,c_j):0<\ell_j\le2a,\ c_j\ge0\}$。真正素数族取
\[
\ell_n=\log n,\qquad c_n=\Lambda(n)/\sqrt n,
\qquad 1<n\le\lambda^2,
\]
只略去 $\Lambda(n)=0$ 的项。定义
\[
m_{a,\mathfrak c}(t)=\operatorname{Re}\psi_\Gamma(\tfrac14+\tfrac{it}{2})-\log\pi
-2\sum_jc_j\cos(t\ell_j),
\]
\[
P(x)=2\cosh(x/2),\quad N_\flat(x)=2\sinh(x/2),\qquad
\Pi_a=\tfrac12|P\rangle\langle P|-\tfrac12|N_\flat\rangle\langle N_\flat|.
\]
在型域
\[
\mathcal V_a=\left\{v\in\mathcal H_a:\int_{\mathbb R}\log(e+|t|)|\mathscr FZ_av(t)|^2dt<\infty\right\}
\]
上，完整闭型是
\[
q(v,w)=\int_{\mathbb R}m_{a,\mathfrak c}(t)
\overline{\mathscr FZ_av(t)}\mathscr FZ_aw(t)dt+\langle v,\Pi_aw\rangle.
\tag{1.1}
\]
其自伴实现记为 $A$，算子域一律写 $D(A)$。它下有界、预解紧，三角多项式为型核；这些输入由 [PF] `PF-DECOMP`、`PF-REALIZE` 及 [MR] `sec:operator` 提供。本稿不假设 $A\ge0$，不将 $\mathcal V_a$ 当成 $D(A)$。

当前 GAP2 主文把型域记作 $\mathcal D_a$，把某个候选向量记作 $q_\lambda$；第一专题则曾用 $\mathcal D_a$ 表示算子域。本稿分别用 $\mathcal V_a$、$D(A)$ 和 $q(v,w)$，调用时须按含义转换，不按同名字母替换。

令 $\Gamma v(x)=v(-x)$。反射保持型与算子，故
\[
A=M^+\oplus M^-,\quad E^\pm(\theta)=\ker(M^\pm-\theta),
\quad m^\pm(\theta)=\dim E^\pm(\theta),
\]
\[
e_\pm=\min\operatorname{Sp}M^\pm,\qquad \theta_0=\min(e_+,e_-).
\tag{1.2}
\]
全谱特征值 $\theta_1\le\theta_2\le\cdots$ 按重数排列，$\theta_1=\theta_0$。$\mathsf P_\theta^\pm$ 是到整个 $E^\pm(\theta)$ 的正交投影；它不是某个被选本征向量的秩一投影。

**范围与用途。** 正式原函数记录覆盖真正素数族及其非负有限原子控制类。[MR] 将固定算子的结构结论扩展到有限实权原子列；该扩展的额外范围仍按包外稿件注明，不自动归入旧 `THM`。GAP2 真对象已在非负范围内。本节为 `G2-OBJECT`、`G2-TOOL-REALZEROS` 提供对象对齐，不改变其数学状态。

<a id="SM-PRIMITIVE"></a>
### 1.2 有界原函数替代无界端点运算（`SM-PRIMITIVE`）

定义
\[
(J_af)(x)=\int_{-a}^{x}f(y)dy-\frac12\int_{-a}^{a}f(y)dy.
\tag{1.3}
\]
既有域定理给出 $H^1(I_a)\subset D(A)$、$AJ_a\in\mathcal B(\mathcal H_a)$，并有
\[
(J_af)'=f,\quad J_a^*=-J_a,\quad \Gamma J_a=-J_a\Gamma,
\quad (J_af)(\pm a)=\pm\tfrac12\langle\mathbf1,f\rangle.
\tag{1.4}
\]
特别地 $J_a$ 单射。令 $\nu(u)=e^{u/2}/(2\sinh u)$（$u>0$），对 $0<x<a$ 定义
\[
r_a(x)=4\cosh(a/2)\sinh(x/2)
-\frac12\int_{a-x}^{a+x}\nu(u)du
-\frac12\sum_jc_j\mathbf1_{\{|a-\ell_j|<x\}},
\tag{1.5}
\]
再作奇延拓。$r_a\in L^2(I_a)$ 且不为零；靠近 $a$ 时 $r_a(x)=\frac14\log(a-x)+O_{a,\mathfrak c}(1)$。

**规范输入定理。** 在 $\mathcal B(\mathcal H_a)$ 中
\[
AJ_a+(AJ_a)^*=-|r_a\rangle\langle\mathbf1|-|\mathbf1\rangle\langle r_a|;
\tag{1.6}
\]
等价地，对 $h\in D(A)$，
\[
AJ_ah-J_aAh=-r_a\langle\mathbf1,h\rangle-\mathbf1\langle r_a,h\rangle.
\tag{1.7}
\]
完整证明引用 [MR] `thm:commutator`、`prop:primitive-domain`，正式对应 [PC] §2—3 的 `A-PRIMITIVE-DOMAIN`、`A-PRIMITIVE-COMMUTATOR`（均 `THM`）。证明先在可积差核上作 Fubini 计算，再对阿基米德截断核及原子磨光取合法极限；$AJ_a$ 的有界性负责通过极限。这里不是在未知正则性的本征函数上形式地求导。式 (1.5) 的极点、阿基米德与原子三项必须一起保留。

本接口只需要固定参数的域与有界性，未交付 $a\to\infty$ 时的统一常数。其直接用途是以下重数转移、配对投影和正则子空间识别。

## 2. 同一特征值的重数与整个本征空间

<a id="SM-MULTIPLICITY"></a>
### 2.1 重数转移的准确内容（`SM-MULTIPLICITY`）

对实数 $\theta$ 置
\[
F^+(\theta)=E^+(\theta)\cap\mathbf1^\perp,
\qquad F^-(\theta)=E^-(\theta)\cap r_a^\perp.
\]
由 (1.7) 与宇称，$J_aF^+(\theta)\subset E^-(\theta)$、$J_aF^-(\theta)\subset E^+(\theta)$。两者均为单射；每个 $F^\pm$ 在相应 $E^\pm$ 内余维至多一。因此
\[
|m^+(\theta)-m^-(\theta)|\le1.
\tag{2.1}
\]
这就是 [MR] `thm:multiplicity` 的第一部分；正式记录 `A-MULTIPLICITY-TRANSFER-INF-PRIM`（[PC] §4 定理 3，`THM`）。以上是直接用于后续谱底推论的完整计维数步骤，长解析输入仍为 §1.2。

若偶本征空间在某能级维数至少二，结论是同一能级存在奇本征向量，**不是**该奇向量一定处于奇谱底。该区别在 §4.2 的精确模型中兑现。此定理不含任何基态单重性前提，也不需要先独立解决某个扇区的单性。

<a id="SM-ALTERNATIVE"></a>
### 2.2 两个谱投影的严格二择一（`SM-ALTERNATIVE`）

对 $h\in E^+(\theta^+)$、$k\in E^-(\theta^-)$，将 (1.7) 与 $h$ 配对，得
\[
(\theta^- -\theta^+)\langle h,J_ak\rangle
=\langle h,\mathbf1\rangle\langle r_a,k\rangle.
\tag{2.2}
\]
对固定特征值 $\theta$，令
\[
\delta_+(\theta)=\mathbf1_{\{\mathsf P_\theta^+\mathbf1\ne0\}},
\qquad
\delta_-(\theta)=\mathbf1_{\{\mathsf P_\theta^-r_a\ne0\}}.
\]
式 (2.2) 给 $\delta_+\delta_-=0$，而实际上
\[
\delta_++\delta_-=1.
\tag{2.3}
\]
**排除同时为零。** 否则 (1.7) 使 $J_a$ 保持非零有限维空间 $E(\theta)=E^+\oplus E^-$。其限制单射，故有特征向量 $v\ne0$ 与非零特征值 $\alpha$，满足 $J_av=\alpha v$。于是 $v\in H^1$、$\alpha v'=v$。同时整个 $E(\theta)$ 与 $\mathbf1$ 正交，(1.4) 给 $v(\pm a)=0$，一阶方程唯一性迫使 $v=0$，矛盾。

来源为 `A-PRIMITIVE-PAIRING-ALTERNATIVE`（[PC] §5.1 命题 4，`THM`），并由 [MR] `thm:multiplicity` 归并。输出是整个本征空间是否被某泛函零化；对某个随意选取的 $h$ 有 $\langle\mathbf1,h\rangle=0$，不等于 $\mathsf P_\theta^+\mathbf1=0$。

<a id="SM-REGULAR"></a>
### 2.3 正则子空间及其未包含的渐近信息（`SM-REGULAR`）

令 $D_a=\frac{a}{\pi i}\partial_x$，定义
\[
G^\pm(\theta)=\{v\in E^\pm(\theta):Z_av\in H^1(\mathbb R),\ D_av\in\mathcal V_a\}.
\tag{2.4}
\]
既有精确结论为
\[
G^-(\theta)=J_aF^+(\theta),\qquad G^+(\theta)=J_aF^-(\theta),
\tag{2.5}
\]
\[
\operatorname{codim}_{E^+}G^+=m^+-m^-+\delta_-,\qquad
\operatorname{codim}_{E^-}G^-=m^--m^++\delta_+.
\tag{2.6}
\]
在每个特征值处，两余维非负且和为一。

**证明依赖。** $J_aF^\pm\subset G^\mp$ 由 (1.4)、(1.7) 得到。反向使用 [MR] 的正则本征函数微分引理：$v\in G^\pm$ 时 $v'\in E^\mp$。其证明在内部光滑测试函数上利用对易、用零端点积分分部，再按型核延拓到全部型域；$D_av\in\mathcal V_a$ 是这一步的实质假设。由 $v=J_av'$ 和 (1.7) 得到 $v'\in F^\mp$，故 (2.5)；单射计维数及 (2.3) 给 (2.6)。完整技术证明仍引用 [MR] `thm:multiplicity`；对应正式 `A-BOUNDARY-RANK-ONE-EXACT`、`A-INTERIOR-FORM-CORE`、`A-INTERIOR-COMMUTATION`。

正式 `UNVER-BOUNDARY-RANK-ONE` 已就该**余维陈述**结清。它不意味着已证明逐点端点廓线系数存在，不意味着非正则缺陷只发生在端点，也不意味着去掉一条廓线后余项必然具有指定 Sobolev 正则性。旧的条件性重数证明在兑现这个前提后，也不是原函数证明之外的独立第二证明，因为此前提的现有证明已经使用原函数结构。本稿不把这些额外解读带入残差域验证。

## 3. 谱底、宇称、检测泛函与参数量词

<a id="SM-BOTTOM"></a>
### 3.1 固定参数的谱底等价（`SM-BOTTOM`）

**定理。** 对 §1 的每个固定算子，
\[
\dim\ker(A-\theta_0)=1\quad\Longleftrightarrow\quad e_+\ne e_-.
\tag{3.1}
\]
进一步，
\[
\text{完整谱底单重且为偶}\quad\Longleftrightarrow\quad e_+<e_-.
\tag{3.2}
\]
在 (3.2) 成立处，单位基态可选实，且每个非零基态的积分非零；严格奇优先时，每个非零基态与 $r_a$ 的配对非零。

**证明。** 若两底相等，两扇区各贡献非零向量，完整重数至少二。若 $e_+<e_-$，则 $m^-(e_+)=0$，(2.1) 强制 $m^+(e_+)=1$；反向不等式同理。若偶基态 $h$ 均值为零，$J_ah$ 将是同能量的非零奇本征函数，矛盾；奇侧用 $F^-$ 同理。共轭保持实闭型的一维本征线，故可选实相位。证毕。

这是 `A-STAR-IFF-PARITY-INF`（[PC] §5.2 推论 5，`THM`；[MR] `thm:bottom`）。它直接服务 `G2-TOOL-REALZEROS` 的单性前提：若沿所用参数序列证明真正 $e_+<e_-$，不必再附加独立的扇区内单性任务。

但定性单性不是有效隔离。严格偶优先时
\[
\theta_2-\theta_1=
\min\{\lambda_2(M^+)-e_+,\ e_--e_+\}.
\tag{3.3}
\]
两个量在固定参数处均正；本定理没有给它们的数值下界或随 $\lambda$ 的统一尺度。仅控制跨宇称间隙不等于控制完整第二特征值。式 (3.3) 是直和谱的直接推论，本次明写以防在 `G2-PLAN-EFFECTIVE` 中混用。

<a id="SM-GLOBAL-PARITY"></a>
### 3.2 全参数恢复与序列恢复不是同一件事（`SM-GLOBAL-PARITY`）

对真正素数族，既有连续性与解析锚点给出：$e_\pm(\lambda)$ 在 $(1,\infty)$ 连续；当 $1<\lambda^2\le\rho$、$\rho^3=\rho+1$ 时，$e_+<e_-$。锚点位于无有效素数原子的窗口。[MR] 关于连续性及 `prop:plastic` 的证明与正式 `A-SECTOR-CONTINUOUS`、`A-PLASTIC-WINDOW` 对应；此处复用，不将其证明扩写为全参数谱比较。

因此，对包含一个锚点的连通参数区间 $K$，若已证明 $e_+\ne e_-$ 在 $K$ 的每一点成立，则连续函数 $e_+-e_-$ 在 $K$ 上恒负。配 (3.1)—(3.2)，得到全参数版本的等价
\[
(\forall\lambda>1)\ \text{谱底单重}
\Longleftrightarrow(\forall\lambda>1)\ e_+\ne e_-
\Longleftrightarrow(\forall\lambda>1)\ e_+<e_-.
\tag{3.4}
\]
证明就是连通性与介值定理，不是全参数不交叉的证明。正式等价 `A-INFDIM-PARITY-FREE` 保持 `THM`；以开放全参数 NX 为前件的合成记录 `A-CHAIN-NX-ONLY-INF` 保持 `THM-COND`。

单个参数、一个不含锚点的尾区间，或一条无界离散序列，不允许直接应用该恢复步骤。沿 GAP2 序列可另用严格偶优先，或主文 `G2-COR-SCHUR-PARITY` 的偶候选非零投影，逐参数恢复偶性。直接复域收敛的 Hurwitz 接口只需实零点；经偶整函数正规族的实轴提升则另需偶性。这两种调用不应合并为一项含混的“宇称已知”。

<a id="SM-CONTACT-PROJECTION"></a>
### 3.3 共同能级的检测须作用于整个本征空间（`SM-CONTACT-PROJECTION`）

设 $M$ 是任一扇区算子，$\theta$ 是孤立特征值，$\mathsf P_\theta$ 为整个本征投影。对该扇区 Hilbert 空间中的 $b$，谱定理给
\[
\lim_{t\downarrow0}t\langle b,(M-\theta+t)^{-1}b\rangle
=\|\mathsf P_\theta b\|^2.
\tag{3.5}
\]
$t$ 取足够小以避开其余离散谱；当 $\theta$ 是扇区谱底时，积分项还为非负。若 $\theta$ 不是该扇区特征值，左右相应为零。并且
\[
\mathsf P_\theta b=0
\quad\Longleftrightarrow\quad
(M-\theta)w=b\ \text{在 }D(M)\text{ 中可解}.
\tag{3.6}
\]
**证明。** 将 $b=\mathsf P_\theta b+b_\perp$ 分解，约化预解在 $\theta$ 的邻域内有界，故其对 (3.5) 的贡献乘 $t$ 后消失。(3.6) 的必要性由自伴性；充分性由约化算子在正交补上的有界逆，且该逆值域在 $D(M)$。证毕。

这复用 [MR] `prop:resolvent-tests` 及正式 `A-FIRST-CONTACT` 中的相应投影检测。对共同能级，将 $b$ 分别取 $\mathbf1,r_a$，(2.3) 说明两项检测恰有一项非零。它不决定是哪一项非零，也不给非零项的统一下界。以单个本征向量代替投影时可能因选择正交方向而得到零值，不能据此宣布整个检测量消失。

## 4. 有限维结论、向下传递及不可逆性

<a id="SM-FINITE"></a>
### 4.1 有限维的重数转移不需无穷维正则性（`SM-FINITE`）

固定整数 $N\ge1$，取 $V_n=(-1)^nL^{-1/2}e^{2\pi inx/L}$，$E_N=\operatorname{span}\{V_n:|n|\le N\}$，截断定义为**型限制** $T_N=q|_{E_N}$。若使用 $P_NAP_N$ 的写法，必须先有 $E_N\subset D(A)$；完整 Weil 对象由 §1.2 满足，但一般 form-core 定理没有这项自动结论。

在 $V_n$ 坐标中，完整矩阵具有型 (5.2)：
\[
(T_N)_{ii}=a_i,\quad (T_N)_{ij}=\frac{b_i-b_j}{i-j}\ (i\ne j),
\quad a_{-i}=a_i,\quad b_{-i}=-b_i.
\]
令 $D_N=\operatorname{diag}(n)$、$\eta=(1,\ldots,1)^T$、$\beta=(b_n)_n$，则
\[
[D_N,T_N]=\beta\eta^*-\eta\beta^*.
\tag{4.1}
\]
对偶本征空间取 $\eta^\perp$，对奇本征空间取 $\beta^\perp$，$D_N$ 将各交空间送入同能量的另一宇称空间。$D_N$ 在前者上单射，因为其核是常数模坐标，而该坐标与 $\eta$ 不正交；在奇空间上亦单射。因此有限维也有重数差至多一，进而
\[
T_N\text{ 的谱底单重}\Longleftrightarrow e_{+,N}\ne e_{-,N},
\qquad
T_N\text{ 的谱底单且偶}\Longleftrightarrow e_{+,N}<e_{-,N}.
\tag{4.2}
\]
这段短证明来自 [SN] §2.4 定理 M、推论 M1；正式 `A-MULTIPLICITY-TRANSFER`、`A-STAR-IFF-PARITY-FINITE` 均为 `THM`。完整矩阵的均差结构输入含阿基米德、全部原子及极点三部分，不是只证明去极点矩阵即可。

坐标实性与实空间实性也须区分：实奇坐标组合在这组复指数基中可能是纯虚奇函数，乘一个整体相位才能选为实奇函数。整体非零相位不改变变换零点，但不能据此混写实矩阵的欧氏内积和物理空间的实函数归一化。

<a id="SM-PARTNER"></a>
### 4.2 同能量伙伴不必是另一扇区的最低向量（`SM-PARTNER`）

正式 `A-SIMP-FAILURE-NOT-NX`（[SN] §2.4 CLAIM M6，`THM`）提供如下精确模型。取 $N=2$，
\[
(a_0,a_1,a_2)=(1,0,-3/25),\qquad(b_1,b_2)=(1/2,2/5).
\]
按 (4.1) 前的定义装配矩阵。其偶、奇限制的特征多项式分别为
\[
z^2(z-79/50),\qquad z(z+41/50).
\tag{4.3}
\]
故偶谱底 $0$ 重数二，奇谱含同能量 $0$，但奇谱底是 $-41/50<0$。本次记录以有理符号运算重新核对 (4.3)；这只是对该精确模型的代数核对，不是数值证书或新增正式结果。

因此“某扇区谱底不单重”只强制另一扇区有不高于它的谱底，不强制两个底相等。模型属于型 (5.2) 类，不是本稿给出的真正素数族反例。它约束 `G2-PLAN-EFFECTIVE` 中的能级识别：同能量伙伴的存在不能代替最低位置验证。

<a id="SM-DOWNWARD"></a>
### 4.3 由无穷维严格偏好向有限截断传递（`SM-DOWNWARD`）

固定 $\lambda$，若 $e_+(\lambda)<e_-(\lambda)$，则存在 $N_0(\lambda)$，使全部 $N\ge N_0$ 都有 $e_{+,N}<e_{-,N}$，故有限截断单且偶。

**证明。** 型核与 min–max 给 $e_{+,N}\downarrow e_+$，而 $e_{-,N}\ge e_-$。取 $N_0$ 使 $e_{+,N}<e_-$，再应用 (4.2)。若严格偏好在紧区间 $K\Subset(1,\infty)$ 处处成立，且真、截断扇区谱底关于参数连续，则 Dini 定理给 $e_{+,N}\to e_+$ 在 $K$ 上一致；$\min_K(e_--e_+)>0$，故 $N_0$ 可对 $K$ 一致选取。证毕。

正式来源 `A-CHAIN-FINITE-N-NX-ONLY`（[SN] 推论 M3，`THM-COND`）保留其实际前件：真对象上的严格偏好尚未全参数证明。本稿没有把 $N_0$ 的存在改成有效估计，更没有将紧参数区间的一致性延伸到 $\lambda\to\infty$。一般单重孤立基态的向下传递及向量误差完整证明仍引用 [RZ] `RZ-TRUNC-SIMPLE`（对应 `A-INFDIM-IMPLIES-FINITE`）。

<a id="SM-NO-UPWARD"></a>
### 4.4 为什么逐截断单性不能向上传递（`SM-NO-UPWARD`；本次补证）

为把不可逆性表述为不依赖数值观察的数学事实，给出一个抽象紧预解例子。它只反驳一般泛函分析中的反向推理，不声称具有 Weil 分布或型 (5.2) 结构。

令 $\mathcal H^+=\ell^2(\{0,1,\ldots\})$，$A^+e_0=0$、$A^+e_n=ne_n$（$n\ge1$）。在 $\mathcal H^-=\ell^2(\mathbb N)$ 上取 $Df_n=nf_n$、$b_n=2^{-n}$，并置
\[
s=\sum_{n\ge1}\frac{b_n^2}{n}>0,\qquad A^-=D-s^{-1}|b\rangle\langle b|.
\]
Cauchy–Schwarz 给
\[
|\langle b,u\rangle|^2\le s\sum_{n\ge1}n|u_n|^2,
\]
故 $A^-\ge0$；等号恰在 $u\in\mathbb C D^{-1}b$ 成立，且 $D^{-1}b\in D(D)$。于是 $A=A^+\oplus A^-$ 是非负、预解紧的自伴算子，其谱底 $0$ 重数二，一偶一奇。

对两扇区同时作前 $N$ 个坐标截断，记 $s_N=\sum_{n\le N}b_n^2/n<s$，则每个非零有限奇向量满足
\[
\langle u,A^-u\rangle\ge(1-s_N/s)\sum_{n\le N}n|u_n|^2>0.
\]
因此**每个有限截断的完整谱底都单重且为偶**，极限完整谱底却重数二。坐标并集仍是型核乃至图范数核，因为算子仅是对角算子的有界秩一扰动。

这为 [RZ] `RZ-TRUNC-SIMPLE` 的单向范围提供一个本次补写的精确见证；不把 `CvS25-A4` 所登记的数值观察升级为已证命题。

## 5. 整个谱投影的逼近与归一化选择

<a id="SM-RITZ-PROJECTION"></a>
### 5.1 型核足以得到固定算子的谱投影收敛（`SM-RITZ-PROJECTION`；本次补证）

**定理。** 设 $A$ 下有界自伴、预解紧，闭型为 $q$。$E_N$ 是递增有限维型子空间，其并为型核；$P_N$ 为 Hilbert 正交投影，$A_N$ 为型限制的矩阵。取实数 $\beta$ 使 $A+\beta\ge1$，将
\[
K=(A+\beta)^{-1},\qquad K_N=(A_N+\beta)^{-1}P_N
\tag{5.1}
\]
视为整个 Hilbert 空间上的算子，$K_N$ 在 $E_N^\perp$ 上为零。则
\[
\|K_N-K\|\longrightarrow0.
\tag{5.2}
\]
若 $\theta$ 是 $A$ 的孤立有限重特征值，则对应于 $\theta$ 的**整个**离散谱簇投影 $\mathsf P_{\theta,N}$ 满足
\[
\|\mathsf P_{\theta,N}-\mathsf P_\theta\|\to0,
\qquad \operatorname{rank}\mathsf P_{\theta,N}=\dim\ker(A-\theta)
\quad(N\text{ 充分大}).
\tag{5.3}
\]
$\mathsf P_{\theta,N}$ 包含该簇中所有 Ritz 能级，不预设最低 Ritz 能级单重。

**证明。** 写 $q_\beta=q+\beta\langle\cdot,\cdot\rangle$，型范数记作 $\|\cdot\|_\beta$。对 $u_N=K_Nf$，Galerkin 方程为
\[
q_\beta(v,u_N)=\langle v,f\rangle\qquad(v\in E_N).
\tag{5.4}
\]
取 $v=u_N$ 得 $\|u_N\|_\beta\le\|f\|$。紧预解等价于型域向 Hilbert 空间的紧嵌入，因此 $\{K_Nf:\|f\|\le1,N\ge1\}$ 相对紧。

若 (5.2) 不成立，可取 $N_j\to\infty$ 和单位球中的 $f_j$，使 $\|(K_{N_j}-K)f_j\|$ 有正下界。取子列使 $f_j\rightharpoonup f$，$u_j=K_{N_j}f_j$ 在型域弱收敛、在 Hilbert 空间强收敛到 $u$。对任何固定 $v\in\bigcup_NE_N$，充分大 $j$ 时 (5.4) 成立；取极限并按型核延拓，得到 $q_\beta(v,u)=\langle v,f\rangle$ 对全部型域向量成立，故 $u=Kf$。$K$ 紧又给 $Kf_j\to Kf$，与正下界矛盾。

置 $\mu=(\theta+\beta)^{-1}>0$，在复平面取围住 $\mu$、不围住 $0$ 或 $K$ 其余谱的正向圆周 $\mathcal C$。令 $d=\operatorname{dist}(\mathcal C,\operatorname{Sp}K)>0$，$\varepsilon_N=\|K_N-K\|$。$\varepsilon_N<d$ 时，预解恒等式和自伴算子的预解范数界给出
\[
\|(z-K_N)^{-1}-(z-K)^{-1}\|
\le\frac{\varepsilon_N}{d(d-\varepsilon_N)}\quad(z\in\mathcal C).
\]
沿圆周积分得到
\[
\|\mathsf P_{\theta,N}-\mathsf P_\theta\|
\le\frac{|\mathcal C|}{2\pi}
\frac{\varepsilon_N}{d(d-\varepsilon_N)}.
\tag{5.5}
\]
谱映射把该投影识别为 $A_N$ 中趋向 $\theta$ 的完整簇。两个正交投影范数差小于一时，各自在另一者值域上的限制单射；一方秩有限，故两秩相同。得到 (5.3)。证毕。

本定理没有给出 $\varepsilon_N$ 的有效速率；圆周距离 $d$ 是关于**真实谱**的隔离输入，不能由一个未经认证的有限矩阵间隙替代。对每个固定 $\lambda$ 可应用，但不能据此令 $\lambda,N$ 同时趋于无穷而忽略 $d(\lambda)$ 的变化。其用途是补足 `G2-PLAN-EFFECTIVE`、`G2-COR-CLUSTER-BUDGET` 中“整个空间已逼近”与“单向量已识别”的区别。

<a id="SM-SELECTOR"></a>
### 5.2 归一化投影选择的误差分母（`SM-SELECTOR`；本次补证）

设 $\mathsf P,\mathsf P_N$ 为上一小节的投影，固定 $b$ 并有 $\gamma=\|\mathsf P b\|>0$。定义
\[
s=\mathsf P b/\gamma,\qquad
s_N=\mathsf P_Nb/\|\mathsf P_Nb\|.
\]
若 $\|\mathsf P_N-\mathsf P\|\|b\|<\gamma$，则 $s_N$ 有定义，且
\[
\|s_N-s\|\le\frac{2\|\mathsf P_N-\mathsf P\|\|b\|}{\gamma}.
\tag{5.6}
\]
**证明。** $\|\mathsf P_Nb-\mathsf Pb\|\le\|\mathsf P_N-\mathsf P\|\|b\|$ 保证分母非零；一般向量 $x\ne0,y\ne0$ 满足
$\|x/\|x\|-y/\|y\|\|\le2\|x-y\|/\|y\|$，代入即得。

若底为简单偶线，可取 $b=\mathbf1$；(3.2) 只保证 $\gamma>0$，没有给出随参数一致的下界。若底退化，$s_N$ 是整个 Ritz 簇中的组合，一般不是 $A_N$ 的单一本征向量。因此 (5.6) 本身**不使** [RZ] `RZ-A` 适用于 $s_N$，也不保证 $s$ 的变换全实零点。

当输入向量也变化为 $b_N$ 时，若 $\|b_N-b\|+\|\mathsf P_N-\mathsf P\|\|b\|<\gamma$，则 $\mathsf P_Nb_N\ne0$，同一证明将 (5.6) 的分子替换为
$2(\|b_N-b\|+\|\mathsf P_N-\mathsf P\|\|b\|)$。这将候选误差、投影误差、归一化下界分开，直接服务 `G2-COR-CLUSTER-BUDGET` 与 `G2-OPEN-LEDGER` 的簇内选择项。

## 6. 实零点：哪个结论适用于哪个向量

<a id="SM-RZ-INPUT"></a>
### 6.1 复用的规范实零点定理（`SM-RZ-INPUT`）

[RZ] `RZ-C` 的完整假设不是“任意紧预解算子有单基态”。准确设定为：在 $L^2([0,L])$ 上给定下有界闭型 $Q$，三角多项式是其型核；在三角多项式上，型来自一个实分布 $\mathcal D$ 的偶化卷积配对
\[
Q(f,g)=\widetilde{\mathcal D}(f^**g),\qquad
f^*(x)=\overline{f(-x)},
\tag{6.1}
\]
其中卷积使用零延拓，配对按该设定解释。再要求相应算子最低谱值是**单重孤立特征值**。则其任一非零基态的 Fourier 变换为整函数，且所有零点均为实数；不要求该基态为偶。

完整 Weil 型经平移到 $[0,L]$ 满足这一特殊结构；平移只给变换乘上非零指数因子。正式记录为 `CvS25-T6.1-NOPARITY`，按原记录保持 `THM-COND`。当某个具体 $\lambda$ 的单性已由 (3.1) 或其他已证条件兑现时，该点的应用才获得相应无条件结论，不改变全参数记录状态。

**规范证明链与覆盖。** 实分布结构给型限制矩阵的实均差结构；单重孤立真底加型核给充分大 $N$ 的单重最低 Ritz 向量及相位固定的范数收敛；[RZ] `RZ-A` 给这些有限向量的伴随多项式实根，`RZ-SAMPLING` 把它转换为 Fourier 变换全实零点；固定窗口的变换连续性和 Hurwitz 完成极限。四步均已完整写在 [RZ] `RZ-C` 及其先行引理，本稿不再复制。相应正式输入包括 `CvS25-P4.1`、`CvS25-T5.6-NOPARITY`、`A-INFDIM-IMPLIES-FINITE`。其中实零点条件性记录的前提须由该次应用的实际谱结论供给；`A-INFDIM-IMPLIES-FINITE` 本身仍为 `THM`，其谱假设须在应用时满足。

无宇称的实零点结论，不自动恢复 `CCM25-T5.10` 中特定对数算子的谱／行列式实现。[RZ] `RZ-COSTS` 已说明两者不同。特别地，有限端点泛函
\[
\delta_N=L^{-1/2}\sum_{|n|\le N}V_n,\qquad
\|\delta_N\|=\sqrt{(2N+1)/L}
\tag{6.2}
\]
在 $E_N$ 上是精确端点求值。它不是均值泛函 $\mathbf1$；固定光滑向量的端点收敛不能直接用于随 $N$ 变化的 Ritz 向量。正式 `CCM25-C5.6` 保持自己的固定向量范围。故“均值非零”“有限端点非零”“保留特定行列式模型”不合并成一条未说明的归一化条件。

本节对接 `G2-TOOL-REALZEROS`。去极点型的 `PF-REALZEROS`／`A-PF-REALZEROS` 则仍只属于去极点基态，不能替换此处完整对象。

<a id="SM-RZ-DEGENERATE"></a>
### 6.2 退化极限保留的结论及额外前提（`SM-RZ-DEGENERATE`）

[RZ] `RZ-C-DEGENERATE` 的准确陈述如下。仍在 (6.1) 的特殊型设定中，最低谱值 $\theta$ 孤立、有限重数 $m$，与其余谱的距离为 $\delta>0$。还须存在**无穷指标集** $\mathcal N$，使每个 $N\in\mathcal N$ 的最低截断特征值 $\mu_{1,N}$ 单重。设 $u_N$ 为相应单位向量，$G=\ker(A-\theta)$。则
\[
\operatorname{dist}(u_N,G)^2\le(\mu_{1,N}-\theta)/\delta\to0.
\tag{6.3}
\]
沿 $\mathcal N$ 的强子列极限集 $S$ 非空、紧，包含于 $G$ 的单位球面，且**每个 $u\in S$** 的变换都全实零点。

完整证明已在规范标签下：型谱分解给 (6.3)，有限维 $G$ 的紧性给非零强子列极限，有限 `RZ-A` 与 Hurwitz 给实零点。该标签没有单列正式记录 ID，本稿映射表留空，不人为升为一个新的正式 `THM`。

三项界限必须同时保留。首先，无穷多个单重截断不是由有限重数真底自动得到的。其次，定理给的是 $S$ 中的向量，不是 $G$ 中任意预指定的向量。最后，§5.1 的整个簇投影收敛即使成立，也不证明 §5.2 的投影选择 $s=\mathsf P_Gb/\|\mathsf P_Gb\|$ 属于 $S$。

因此，若 GAP2 选的是一个退化基态 $\psi_\lambda$，实际还需要证明它是这种实零点截断向量的强极限，或用别的已证机制直接证明其变换全实零点。只写“在底空间中选择一个向量”没有完成该输入。

<a id="SM-SELECTION-WARN"></a>
### 6.3 实零点性质不是本征空间的线性性质（`SM-SELECTION-WARN`；本次补证）

为明确上一区别，在 $I_a$ 上比较两个实偶函数 $f_0(x)=1$ 和 $f_1(x)=1+2\cos(\pi x/a)$。直接积分给
\[
\widehat f_0(z)=2\sin(az)/z,
\]
\[
\widehat f_1(z)=-\frac{2\sin(az)(z^2+\pi^2/a^2)}{z(z^2-\pi^2/a^2)}.
\tag{6.4}
\]
式 (6.4) 的表面极点均可去，而 $z=\pm i\pi/a$ 是真正非实零点；$f_0$ 的变换则只有实零点。

这两向量可放在同一个具有紧预解的反射不变自伴算子的底空间中：在 Fourier 基 $e_n=L^{-1/2}e^{i\pi nx/a}$ 上取对角值 $d_0=d_{\pm1}=0$，$d_n=n^2$（$|n|\ge2$）。其底空间为 $\operatorname{span}\{1,\cos(\pi x/a),\sin(\pi x/a)\}$。甚至选一个均值非零的实偶底向量，也不因此有全实零点。

这个例子只说明退化底空间中的向量选择不能由线性代数替代；它不是 Weil 算子，也未声称满足 (6.1) 或退化版所需的单重截断子列前提，因而不是 `RZ-C-DEGENERATE` 的反例。它的用途是防止将整个谱投影逼近误读为每个被选方向都继承实零点性质。

## 7. 对 GAP2 的精确消费接口

<a id="SM-GAP2-CLOSURE"></a>
### 7.1 沿序列闭合不要求预先完成全参数 NX（`SM-GAP2-CLOSURE`）

当前 `G2-TARGET` 选择实单位基态 $\psi_{\lambda_j}$，允许退化但必须说明选择；其最小复域目标为
\[
\lambda_j\to\infty,\quad c_j\in\mathbb R\setminus\{0\},\qquad
c_j\widehat\psi_{\lambda_j}\to\Xi
\quad\text{在 }D=\{|\Im z|<1/2\}\text{ 的每个紧集上一致}.
\tag{7.1}
\]
这里严格采用主文 (G2-C) 的标量约定；候选变换的 $\Xi/4$ 不应被误写成 (7.1) 的极限，所需因子由 $c_j$ 统一承担。

**条件推论（本次衔接）。** 若 (7.1) 已证，且对该同一序列中的同一组选定向量已证明 $\widehat\psi_{\lambda_j}$ 全实零点，则 $\Xi$ 在 $D\setminus\mathbb R$ 无零点。其证明是分别在上、下半子带应用 Hurwitz：各近似函数零点自由，极限非恒零。配当前 `G2-TOOL-REALZEROS` 所用的 Riemann 函数零点所在区域，得到其 RH 接口。

单性沿此序列成立时，由 §6.1 供给实零点，无需全参数 NX。严格偶优先沿此序列成立时，§3.1 还同时给实偶基态。退化时，则需 §6.2 对**所选向量**的适用性或另一个直接实零点证明。§6.2 单独给某个好向量存在，并不证明该向量满足 (7.1)。所有这些都是有明示前提的衔接，不是 GAP2 的证明。

<a id="SM-NORM-BUDGET"></a>
### 7.2 固定窗口向量收敛与增长窗口误差（`SM-NORM-BUDGET`；本次明写）

对 $v\in\mathcal H_a$，Cauchy–Schwarz 给
\[
\sup_{|\Im z|\le\sigma}|\widehat v(z)|\le C(a,\sigma)\|v\|_2,
\quad
C(a,\sigma)=
\begin{cases}
\sqrt{2a},&\sigma=0,\\
\bigl(\sinh(2\sigma a)/\sigma\bigr)^{1/2},&\sigma>0.
\end{cases}
\tag{7.2}
\]
推导只需积分 $\int_{-a}^{a}e^{2x\Im z}dx$；它关于 $|\Im z|$ 增加。固定 $a$ 时，强向量收敛给变换在每个复紧集局部一致收敛，这正是规范实零点证明的步骤。$a\to\infty$ 时 $C(a,\sigma)$ 同时增长，不能无条件沿用固定窗口结论。

例如，若候选 $k_j\in\mathcal H_{a_j}$ 的变换已经趋于 $\Xi$，且向量误差为 $\varepsilon_j=\|c_j\psi_j-k_j\|_2$，则 $C(a_j,\sigma)\varepsilon_j\to0$ 是该闭子带上误差趋零的一个充分条件。它不是每个结构化误差的必要条件，也不排除主文经实轴识别、偶性与实零点正规族工具得到更弱速率的路径。

若误差来自 §5.2 的投影选择，则必须同时记录 $\|\mathsf P_{\theta,N}-\mathsf P_\theta\|$、$\gamma=\|\mathsf P_\theta b\|$、$\|b\|$ 和 (7.2) 的窗口因子。单纯的“投影趋近”没有支付归一化代价；单纯的“残差很小”也没有支付真实隔离分母。这是 `G2-COR-CLUSTER-BUDGET` 与 `G2-OPEN-LEDGER` 可以直接引用的计账界限。

### 7.3 状态差异和调用限制

固定来源中 [PC] 的历史内表仍出现定理 6“拟定、待复核”的文字；同文件生成的更正说明及正式 `A-BOUNDARY-RANK-ONE-EXACT` 已登记其后来复核与 `THM` 状态。本稿按正式记录列出既有数学状态，但不改写历史正文。[MR] 的原件导入清单依然只证明身份与归档范围，不将它变成正式语料的新收录事件。

[RZ] 中退化版的“存在某个好基态”仅在其附加假设下成立。关于“基态唯一才有指称”的说明，应在本次 GAP2 的选择式目标中读作：唯一性是一种充分的规范选择，退化时也可定义向量，但须补证其选择与实零点机制相容；这不是修改 `RZ-C`，而是区分定理假设与实际选定对象。

真正素数族固定参数不交叉给单性，全参数不交叉配锚点才给全局偶性；有限重数本征空间的共同能级投影与某个向量的配对不同；整个 Ritz 簇投影与单个最低 Ritz 本征线也不同。上述差异已经在实际调用处逐一处理，没有将它们隐藏在谱估计名称中。

<a id="SM-HANDOFF"></a>
### 7.4 交接说明（`SM-HANDOFF`）

本次记录完成第二专题的连续修订：重数与正则性长证明复用 [MR]，实零点长证明复用 [RZ]，旧 attempts 仅作正式 ID 与历史状态的固定来源。新增必要补充为 `SM-NO-UPWARD` 的精确截断反例、`SM-RITZ-PROJECTION` 的完整型 Galerkin 谱投影定理、`SM-SELECTOR` 的归一化选择界、`SM-SELECTION-WARN` 的退化向量例子，以及 §7 的序列与窗口范数接口；均保留“本次补证、未独立复核、未入正式索引”的状态。

建议主会话按现有标签接入：`G2-TOOL-REALZEROS` 引 `SM-BOTTOM`、`SM-RZ-INPUT`、`SM-RZ-DEGENERATE`；`G2-PLAN-EFFECTIVE` 与 `G2-COR-CLUSTER-BUDGET` 引 `SM-RITZ-PROJECTION`、`SM-SELECTOR`；`G2-TARGET` 引 `SM-GLOBAL-PARITY`、`SM-GAP2-CLOSURE`；`G2-OPEN-LEDGER` 的簇内选择与渐近验收项引 `SM-NORM-BUDGET`。这些是修改建议，本会话未编辑上述 GAP2 文件。

仍缺少的不是另一个抽象单性任务，而是真实 GAP2 候选的方向对齐、所需序列上的完整谱分离或直接选择机制，以及包含归一化与窗口因子的误差比率。若采用退化路线，还缺所选方向的实零点继承证明。旧去极点窗口、模型算子的单性、一般近零簇存在都不能代填这些输入。

共享 `reorganization/chat-drafts/CLAIM-MAP.tsv` 保留第一专题原有行，本次记录仅追加第二专题的来源、局部核查与新补证行。GAP2 消费者按页首只读快照填写；将来主文重命名目标时应核对该快照，不移动旧数学来源提交。本次记录未处理第三专题的泄漏估计、增长素数集重建或相关全篇复核；这些仍留在后续专题，不加入本次记录首读负担。原 attempts、外部论文、正式索引、冻结包、证书、第一专题正文、GAP2 主文及仓库入口均不在本次记录编辑范围内。

## 固定参考来源

- **[MR]** `route-c/papers/Multiplicity Transfer and Regularity Defects for Semilocal Weil Operators.tex`：原函数、重数、正则亏损、谱底与有限截断的完整论文；读取于固定数学基线。与正式记录重合的范围逐条核对，不升级原件收录状态。
- **[RZ]** `route-a/papers/real-zeros-simplicity.md`：规范实零点稿，按 `RZ-*` 标签引用；同组旧 attempt 不再作为平行证明目标。
- **[PF]** `route-a/papers/polefree-weil-form.md`：完整／去极点分解、域与去极点结果的规范稿。
- **[PC]** `route-a/legacy/attempts/limit/primitive-commutator.md`：原函数结构各正式 ID 的证明来源；审查范围另见同目录 `primitive-commutator--review.md` 及正式记录的复核注释。
- **[SN]** `route-a/legacy/attempts/limit/simplicity-not-gap.md`：§2.4 的有限维定理 M、推论 M1—M3 与精确同能量伙伴模型。
- **正式记录源** `records/audit_thirty/records.jsonl`：按所用 ID 核对状态与后续更正；未以生成视图或整份索引替代阅读证明。
- **原件身份源** `route-c/papers/CURRENT-SOURCES.json`、`route-c/papers/IMPORT-2026-10-13-route-a-multiplicity.json`：当前路径、原件身份、收录与原导入核查范围。
- **G2** 已删除的 GAP2 历史来源：仅作实际消费者及目标量词的只读对接，不作为旧证明的新基线。

[MR]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/Multiplicity%20Transfer%20and%20Regularity%20Defects%20for%20Semilocal%20Weil%20Operators.tex
[RZ]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/papers/real-zeros-simplicity.md
[PF]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/papers/polefree-weil-form.md
[PC]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/attempts/A/limit/primitive-commutator.md
[SN]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/attempts/A/limit/simplicity-not-gap.md
G2：已删除的 GAP2 项目来源（无现行文件链接）
