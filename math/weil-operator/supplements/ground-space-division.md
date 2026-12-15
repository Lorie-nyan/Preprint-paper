# 完整底空间的除法分类、正则阶梯与采样

2026-10-25 整理。完整保留 GS-1—GS-3，并附 NZ-1—NZ-3 的完整证明。公共因子不能自动替换 GAP2 指定向量。正测度唯一性消费真实底空间与除法规则，不是一般局部正定分布的性质。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- ground-state-limit-rh.md
- [multiplicity-regularity.tex](../papers/multiplicity-regularity.tex)


## 来源单元：ground-space-division.md，原第 1—210 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

# GAP2：真实谱底空间的除零代数、公共因子与导数链

本稿固定 `Lorie-nyan/RH` 的 `main` 提交 `ec90440859af849f3bae114ef99c3a91bfc1e312`。它是本次记录研究作者的继续推导，不是独立复核稿；不假设 RH 或 NX，除非结论处显式列出。本文不把“存在一个全实零点底向量”与“另一个指定底向量具有 GAP2 极限”混用。

## 1. 对象和结论

固定 $a=\log\lambda>0$，取完整窗口 $I_a=(-a,a)$ 上的真实自伴算子 $A_a$、闭型 $q_a$ 与其最低特征值 $\theta_a$。保留完整阿基米德项、全部有效素数幂项及极点项。记

$$E_a=\ker(A_a-\theta_a),\qquad d_a=\dim_{\mathbb C}E_a<\infty,$$

$$\mathcal E_a=\{\widehat f:f\in E_a\},\qquad
\widehat f(z)=\int_{-a}^a f(x)e^{-izx}\,dx.$$

内积对第二变元线性。以下在固定窗口暂略下标 $a$，写 $d=d_a$。记 $\mathcal P_n$ 为次数至多 $n$ 的复多项式空间，并约定 $\mathcal P_n=\{0\}$ 当 $n<0$。

**定理 GS-1（完整底空间的公共因子；本次记录作者证明）。** 存在一个非零整函数 $G\in\mathcal E$，唯一至非零常数倍，使

$$\boxed{\quad\mathcal E=G\mathcal P_{d-1}.\quad}\tag{GS1}$$

$G$ 的所有零点均为简单实零点。它具有确定宇称；可选取其逆 Fourier 变换 $g_0$ 为实函数。由此

$$E=\operatorname{span}_{\mathbb C}\{g_0,(-i\partial_x)g_0,\ldots,
(-i\partial_x)^{d-1}g_0\},\tag{GS2}$$

式中各导数均指零延拓的弱导数，均确实属于真实算子底空间。特别地，$\widetilde g_0\in H^{d-1}(\mathbb R)$，且其 $d-1$ 阶导数属于完整型域。

该结论比单个向量的非实零点计数更精确，但不提供 $d_a$ 的统一上界，不保证 $G_a$ 为偶函数，也未识别 $a\to\infty$ 时 $G_a$ 的方向。

## 2. 机制一：真实变分给除法，再由有限维代数给分类

### 2.1 两个合法除零规则

先重述前稿 已删除的 GAP2 历史来源 的 P-H、P-I 中需要的部分，并写出证明接口。

**非实除法。** 若 $F=\widehat f\in\mathcal E$，$r\notin\mathbb R$ 且 $F(r)=0$，则

$$\frac{F(z)}{z-r}\in\mathcal E.\tag{GS3}$$

除法保持窗口并不是形式假设：

$$h(x)=i e^{irx}\int_{-a}^x e^{-iry}f(y)\,dy$$

属于 $H^1_0(I_a)$，满足 $(-i\partial_x-r)h=f$，所以 $\widehat h=F/(z-r)$，且 $h$ 在完整型域。作零翻转

$$F_*(z)=\frac{z-\overline r}{z-r}F(z)=F(z)+(r-\overline r)\widehat h(z).$$

在整个复平面上，可去奇点意义下

$$\overline{F_*(\overline z)}F_*(z)=\overline{F(\overline z)}F(z).\tag{GS4}$$

实轴模相等保持阿基米德型积分；相同的相关函数保持所有原子及极点项，也保持 $L^2$ 范数。因此 $f_*$ 的 Rayleigh 商仍是 $\theta_a$，正型 $q_a-\theta_a\|\cdot\|^2$ 的零空间给 $f_*\in E$，再取差得到 $h\in E$。这里没有以非实 zeta 频率处的值代替绝对值平方，亦没有使用 RH。

**实二重零除法。** 若 $F\in\mathcal E$ 在 $r\in\mathbb R$ 有至少二重零，则同样有 $F/(z-r)\in\mathcal E$。设 $H=F/(z-r)$，$J=F/(z-r)^2$；对应的逆变换分别属于 $H^1_0$ 和零延拓的 $H^2$。恒等式

$$\overline{H(\overline z)}H(z)=\overline{F(\overline z)}J(z)$$

给 $q[h]=q[f,j]$、$\|h\|^2=\langle f,j\rangle$。基态弱方程与 $q-\theta\|\cdot\|^2\ge0$ 即给 $h\in E$。注意：一般实单零不能直接套用此规则。

### 2.2 没有共同非实零点

若所有 $F\in\mathcal E$ 都在某个 $r\notin\mathbb R$ 为零，GS3 就允许对任意非零 $F$ 无限重复除以 $z-r$，每次仍在 $\mathcal E$，因而每次又在 $r$ 为零。这迫使原 $F$ 在 $r$ 无限阶消失，矛盾。

因此任取非实 $r_0$，总存在 $f\in\mathcal E$ 满足 $f(r_0)=1$。本小节的 $f$ 是整函数，区别于上一小节的物理空间向量。

### 2.3 一个有限维反向移位的自包含证明

固定这样的 $r_0,f$，定义线性算子及线性泛函

$$TF(z)=\frac{F(z)-F(r_0)f(z)}{z-r_0},\qquad
\ell(F)=F(r_0).\tag{GS5}$$

分子在非实 $r_0$ 消失，所以 GS3 保证 $T:\mathcal E\to\mathcal E$。设 $w=z-r_0$，$e_z$ 是在 $z$ 处的取值泛函。定义式等价于

$$e_z(I-wT)=f(z)\ell.$$

令 $D(z)=\det(I-(z-r_0)T)$。因 $D(r_0)=1$，它不恒为零。在 $D(z)\ne0$ 处，有限维矩阵求逆给

$$F(z)=\frac{f(z)}{D(z)}P_F(z),\qquad
P_F(z)=\ell\!\left(\operatorname{adj}(I-(z-r_0)T)F\right).\tag{GS6}$$

$P_F$ 是次数至多 $d-1$ 的多项式。线性映射 $F\mapsto P_F$ 是单射：若 $P_F=0$，由 GS6 得 $F$ 在一个开集上为零，故 $F=0$。定义域和值域 $\mathcal P_{d-1}$ 都是 $d$ 维，所以它是同构。

令 $G\in\mathcal E$ 对应常数多项式 $1$。则 $G=f/D$ 在 $D\ne0$ 处成立，因 $G$ 本来是整函数，全部表面极点均可去。对每个 $F$，GS6 延拓为全平面恒等式 $F=GP_F$。满射性给 GS1。

若还存在 $\mathcal E=\widetilde G\mathcal P_{d-1}$，则 $\widetilde G=Gp$、$G=\widetilde Gq$，其中 $p,q$ 是多项式；于是 $pq=1$，两者均为常数。这证明唯一性，不需要调用 nearly invariant subspace 的外部分类定理。

### 2.4 公共因子的零点和宇称

$G$ 的非实零点会是 $\mathcal E$ 的共同非实零点，已排除。若 $G$ 在实 $r$ 有二重零，实二重零规则给 $G/(z-r)\in\mathcal E$。GS1 将迫使 $1/(z-r)$ 是多项式，矛盾。因此 $G$ 的实零点均简单。

反射不变性给 $G(-z)=G(z)p(z)$，某个多项式 $p$。再反射一次得 $p(z)p(-z)=1$，所以 $p\equiv+1$ 或 $-1$。于是 $G$ 为偶或奇。物理实结构对应

$$\mathscr C F(z)=\overline{F(-\overline z)}.$$

$\mathscr C\mathcal E=\mathcal E$，公共因子唯一性给 $\mathscr C G=cG$，$|c|=1$；乘以合适相位可使 $\mathscr C G=G$，故逆变换 $g_0$ 为实。若 $g_0$ 偶，$G$ 在实轴为实；若 $g_0$ 奇，$G$ 在实轴为纯虚。这两个 Fourier 实性约定不能混写。

对前稿 P-I 的奇函数情形也可直接确认：一个实、定宇称底向量的非实零点多重集在 $r\mapsto-r$、$r\mapsto\overline r$ 下不变。全部非实根对应的首一多项式因此是偶实多项式。纯虚根以 $iy,-iy$ 成对出现，贡献 $z^2+y^2$，不会破坏这个结论；除去它保持原宇称和物理实性。

由 GS1 立即恢复前稿的计数：任意非零 $F\in\mathcal E$ 的全部非实根只能来自 $p$，总数按重数至多 $d-1$。在任意实点 $r$，$F$ 的重数至多 $d$；能达到 $d$ 只可能是 $G(r)=0$ 且 $p$ 在 $r$ 为 $d-1$ 重零。

## 3. 机制二：导数链、原函数交换子与正则性缺陷

### 3.1 导数链的精确长度

GS1 中 $z^kG\in\mathcal E\subset PW_a\cap L^2(\mathbb R)$ 对 $0\le k\le d-1$ 成立。Plancherel 给 GS2 及其 Sobolev 断言。进一步，仓库重数转移论文的 `lem:regular-derivative` 说明：若 $v\in E$ 的零延拓属于 $H^1(\mathbb R)$，且 $Dv=-i\partial_xv$ 在完整型域 $\mathcal Q_a$，则 $Dv\in E$。其证明使用内部微分交换、核心的分部积分及闭型表示定理，不预设一般基态有端点迹。

定义真正的 $k$ 阶正则子空间

$$\mathcal R_k=\{v\in E:\widetilde v\in H^k(\mathbb R),\ D^kv\in\mathcal Q_a\},\qquad \mathcal R_0=E.\tag{GS7}$$

**推论 GS-2（完整正则性阶梯；本次记录作者证明）。** 对所有整数 $k\ge0$，

$$\widehat{\mathcal R_k}=G\mathcal P_{d-1-k},\qquad
\dim\mathcal R_k=\max(d-k,0).\tag{GS8}$$

证明：右边包含于左边，因为所需各阶导数都是底向量。反过来，$D^kv\in\mathcal Q_a$ 和 $v\in\mathcal Q_a$ 保证中间各阶导数也在型域：完整型域范数与 $\int(1+\log(2+|t|))|\widehat v(t)|^2dt$ 等价，有限原子和极点项是有界扰动；中间权可被零阶与 $k$ 阶权之和控制。逐次使用正则导数引理得到 $D^jv\in E$，$j\le k$。若 $\widehat v=Gp$，则 $z^kp$ 的次数不超过 $d-1$，给 GS8。

所以已有的一阶总缺陷恰为 GS8 的 $\dim E-\dim\mathcal R_1=1$；本结构将其扩展为每阶恰损失一维，直到零维。这里 $\mathcal R_d=0$ 不能改写成“$g_0\notin H^d$”：被排除的是 $H^d$ 与第 $d$ 阶导数在 $\mathcal Q_a$ 两个条件同时成立。

宇称维数也精确可读。若 $d=2k$，则 $m^+=m^-=k$；若 $d=2k+1$，$G$ 所属宇称有 $k+1$ 维，另一宇称有 $k$ 维。这与仓库的 $|m^+-m^-|\le1$ 完全相容。

### 3.2 原函数和两个缺陷泛函

取仓库的有界原函数

$$J_av(x)=\int_{-a}^x v(y)dy-\frac12\int_{-a}^a v(y)dy.$$

其交换子为

$$[A_a,J_a]v=-r_a\langle\mathbf1,v\rangle-\mathbf1\langle r_a,v\rangle.\tag{GS9}$$

若 $\int v=0$，则 $J_av$ 两端为零，其 Fourier 变换为 $\widehat v(z)/(iz)$。若均值不为零，零延拓有边界跳跃，不能仍写成这个商。

**偶公共因子。** 若 $G$ 偶，则 $G(0)\ne0$，因为偶函数在零点只能有偶数重根，而 $G$ 的根均简单。对 $\widehat v=Gp$，均值为零等价于 $p(0)=0$。由 GS1，此时除以 $z$ 仍在底空间，且

$$J_a\{v\in E:\langle\mathbf1,v\rangle=0\}
\ \widehat{=}\ G\mathcal P_{d-2}.$$

平均值泛函正是读出多项式常数项。仓库投影严格择一给 $\delta_+=1,\delta_-=0$。

**奇公共因子。** 若 $G$ 奇，则 $G$ 在 $0$ 有恰一重零，整个底空间均值为零。对 $\widehat v=Gp$，$J_av$ 在底空间当且仅当 $p(0)=0$；因为 $Gp/z=Gq$ 要求 $p/z$ 是多项式。此时

$$\{v\in E:J_av\in E\}\ \widehat{=}\ zG\mathcal P_{d-2},\qquad
J_a\{v\in E:J_av\in E\}\ \widehat{=}\ G\mathcal P_{d-2}.$$

GS9 的第一缺陷泛函恒为零，第二泛函 $\langle r_a,v\rangle$ 因而是多项式常数项的非零倍，且 $\delta_+=0,\delta_-=1$。这严格允许一个全底均值为零的窗口；没有导出它不存在。

因此 rank-two 交换子在公共因子坐标中成为一个单缺陷的有限多项式链，完全解释一阶 codim-one 结论。它仍没有给链长上界：上述维数、宇称与两个缺陷择一关系对每个正整数 $d$ 都是代数上相容的。要排除长链，必须加入完整算子的新估计，不能把 rank two 误读为 $d\le2$。

## 4. GAP2 的选择问题及有限重数接口

### 4.1 公共因子不能自动替代指定的基态

对每个窗口，GS1 提供一个至常数唯一的规范方向 $G_a$，而一般底向量变换写成

$$F_a=G_a p_a,\qquad \deg p_a<d_a.\tag{GS10}$$

若某个归一化 $c_aF_a$ 已收敛到 $\Xi$，这不自动说明重新选择的 $G_a$ 收敛到 $\Xi$：$p_a$ 可以保留实零点因子，除去它会改变极限；归一化常数和有限窗口的 $L^2$ 范数也会改变。原有 P-I 的存在选择不能越过此问题。

若 G2-C 采用的 $c_aF_a$ 在 $0$ 收敛到 $\Xi(0)\ne0$，则沿该序列充分大时 $G_a$ 必为偶，且 $p_a(0)\ne0$。理由很直接：奇 $G_a$ 会使该窗口的所有底向量都在 $0$ 消失。这是 G2-C 对序列的必要限制，不是所有参数无条件偶性的证明。

因此“先规范为公共因子，再证明该规范方向的 G2-C”是一条清楚的新接口；但它仍要求该方向的真实紧性或归一化估计，当前 GS1 本身没有提供。

### 4.2 与指定 G2-C 相容的零点计数推论

**推论 GS-3（有界底重数与局部一致极限）。** 设 $a_j\to\infty$，$0\ne F_j\in\mathcal E_{a_j}$，$c_j\ne0$，且 $c_jF_j\to H\not\equiv0$ 在一个区域 $\Omega$ 内局部一致，其中 $\Omega$ 关于实轴对称。若 $d_{a_j}\le D$，则 $H$ 在 $\Omega\setminus\mathbb R$ 的零点总数，按重数计，至多 $D-1$。

证明：若有至少 $D$ 个非实根，取有限个互不相交、远离实轴且闭包位于 $\Omega$ 的小圆盘，使这些盘内总根数至少 $D$，且盘周无 $H$ 的零。局部一致收敛和 Rouché 定理迫使充分大 $j$ 的 $F_j$ 在这些盘内也有至少 $D$ 个非实根，与 GS1 矛盾。此论证不需要根的简单性。

在仓库 G2-C 的局部一致收敛条带覆盖全部 zeta 非平凡频率的情形，取 $H=\Xi$ 得其全部非实频率总数至多 $D-1$。如果沿所用序列 $d_{a_j}\le4$，则得到 RH：非实零频率必须形成至少四个不同点

$$\gamma,\ -\gamma,\ \overline\gamma,\ -\overline\gamma.$$

这里不能省略对纯虚频率的排除。若频率纯虚，对应 $s\in(0,1)$ 的实 zeta 零；但

$$\zeta(s)=\frac{\eta(s)}{1-2^{1-s}}<0\quad(0<s<1),$$

其中交错级数 $\eta(s)>0$，故不存在此类零。于是一个非实频率就贡献至少四个，和 $D-1\le3$ 矛盾。

这个推论把“沿序列 simple-even”削弱为“沿序列重数至多四”，但 $d_a\le4$ 目前没有从 GS1 或既有重数转移定理得到。它是独立的除零接口；若本次记录其他机制证明 G2-C 单独已蕴含 RH，则无需为了同一结论额外支付这个维数条件。

## 5. 机制三：参数分支为何尚未给重数统一界

一种自然设想是：把谱底作为实解析参数族，令非简单参数离散，从而在任意远处选到简单底。当前资料给真实家族的连续性与小参数锚点，尚未给足以这样调用的解析族定理。

这不是单纯漏引一个通用定理。把窗口伸缩到固定区间后，素数原子包含距离 $\ell/a$ 的平移，型域的高频控制仅为对数权。对固定平移项作参数微分，会产生高频因子 $t$，其大小不能被 $1+\log(2+|t|)$ 控制。具体地，取固定内部光滑振幅 $\chi$ 和 $u_N(x)=\chi(x)e^{iNx}$；其型域范数平方量级为 $\log N$，而一个非零重叠的移动平移相关项的参数导数可达 $N$ 的量级。因此不能从原子系数的形式解析性断言整个闭型在共同型域范数中可微，更不能直接断言 Kato 的 type-(B) 解析性。阈值 $\ell=2a$ 又另外引入有效原子的变化。

即使另行证明适当的解析性，“重根只能离散”仍需要排除在一个区间内持续存在的退化分支；实与反射对称本身不会排除后者。GS1 把持续退化翻译成持续存在的有限导数链，却没有使它矛盾。

因此本机制目前给出的是准确的技术门槛：必须先建立实际算子族可用的参数正则性，再证明没有持续退化分支。现有的连续性和原函数 rank-two 关系都不能替代这两步。本文不据此声称“几乎所有参数谱底简单”，也不把局部简单延拓为全参数简单。

## 6. 本稿支付的结论与剩余输入

本稿无条件支付：整个有限窗口底空间的公共因子分类；公共因子全实、单根、定宇称；完整的常系数导数链；每阶正则子空间的精确维数；以及与既有两个缺陷泛函的坐标对应。它给出规范基态方向，避免退化时任意选择的歧义。

尚未支付：规范方向随窗口增长的紧性、与 $K$ 的识别、G2-C 指定方向与规范方向的可交换性、统一 $d_a$ 上界，以及所有参数公共因子偶性。最可直接消费的新接口是对规范方向 $G_a$ 证明已在前稿提出的加权紧性／Möbius 源正则性，或找到排除长导数链的真实端点／高频估计。

## 7. 来源与必要作者自查

仓库来源：已删除的 GAP2 历史来源 的 G2-C；`route-a/overview.md`；`route-c/papers/Multiplicity Transfer and Regularity Defects for Semilocal Weil Operators.tex` 的完整闭型、型核心、`lem:regular-derivative`、`thm:multiplicity` 与参数连续性；`route-a/papers/real-zeros-simplicity.md` 的既有实零点背景。直接新输入为本次记录 已删除的 GAP2 历史来源 的 P-H、P-I。GS1 的有限维分类在本文自证，不借用未经核读的外部 nearly-invariant 文献结论。

- GS3 只在非实零点使用单次除法；实点单次除法只在已证明的二重零条件或已建立 GS1 的多项式链中使用。
- 反向移位的固定点取非实 $r_0$；共同非实零不存在先于该构造证明，未循环使用公共因子结论。
- $F\mapsto P_F$ 的满射性由两边均为 $d$ 维和单射性取得；由常数多项式的逆像才证明 $f/D$ 整，而非预设分母无根。
- 完整型等式用整相关函数及真实变分；未忽略素数高次幂或极点项，也未将 RH 隐含进零翻转。
- 导数链中每个导数的型域资格由该导数本身属于 $E$ 保证；反方向使用仓库已给的正则导数引理，未对一般底向量假设 $H^1$。
- 奇公共因子情形确实使所有底向量均值为零；本文保留此情形，不把规范选择误称为全参数 simple-even。
- 有界重数推论以指定 G2-C 向量本身计数，因而没有混用另一条全实向量选择；重数上界仍是未证明的额外条件。

全部新增定理为本次记录作者推导，已经完成上述必要作者自查，未经独立复查。

## 来源单元：nx-zero-gap.md，原第 5—15 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 1. 规范、输入和实际增量

令 $I_a=(-a,a)$，$A_a$ 是完整 Weil 算子，$\theta_a=\min\operatorname{Sp}A_a$，$E_a=\ker(A_a-\theta_a)$，$\mathcal Q_a$ 为闭型域。内积对第二变元线性，Fourier 变换为 $\widehat f(t)=\int f(x)e^{-itx}dx$，所以 $\|f\|^2=(2\pi)^{-1}\int|\widehat f|^2$。定义非负型

$$b_a(f,g)=q_a(f,g)-\theta_a\langle f,g\rangle.$$

本稿消费本次记录已分别证明的结果：

- 已删除的 GAP2 历史来源 GS-1：$\widehat E_a=G_a\mathcal P_{d_a-1}$，$G_a$ 至常数唯一，零点全实且简单。
- 已删除的 GAP2 历史来源 GNS1：存在正 tempered 测度 $\mu_a$，对整个 $\mathcal Q_a$ 有 $b_a(f,g)=\int\overline{\widehat f}\widehat g\,d\mu_a$；其支撑包含于 $G_a$ 的实零点集。
- 同稿 GNS-C/GNS-D：若 RH 不成立，共同实零点在每个固定实区间局部稠密；任何沿无界窗口序列保持的固定实零缺口都足以推出 RH。

## 来源单元：nx-zero-gap.md，原第 20—91 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 2. 机制一：唯一测度和完整 cardinal 系

### 2.1 正测度的唯一性与每个根的严格正权

固定窗口，略下标。令 $Z=\{r\in\mathbb R:G(r)=0\}$。对每个 $r\in Z$，设 $h_r$ 为

$$\widehat h_r(z)=\frac{G(z)}{z-r}.$$

由于 $G(r)=0$，原函数公式给 $h_r\in H^1_0(I_a)\subset\mathcal Q_a$。若 $h_r\in E$，则 GS-1 会要求 $1/(z-r)$ 是多项式，矛盾。因此 $b[h_r]>0$。

**定理 NZ-1（唯一离散正延拓；无条件，本次记录作者证明）。** 正测度 $\mu_a$ 唯一，且

$$\boxed{\quad \mu_a=\sum_{r\in Z_a}w_{a,r}\delta_r,\qquad
w_{a,r}=\frac{b_a[h_{a,r}]}{|G_a'(r)|^2}>0.\quad}\tag{NZ1}$$

特别地，$\operatorname{supp}\mu_a=Z_a$，不只是包含关系。测度是偶测度，故 $w_{a,-r}=w_{a,r}$。

证明：任一正延拓测度支于离散集 $Z_a$。在该集合上，$\widehat h_{a,r}$ 只在 $r$ 处非零，取值为 $G_a'(r)$，所以采样恒等式确定其原子质量为 NZ1。全部质量均严格正，各原子的值唯一，故整个测度唯一。完整型反射不变，反射后的测度也是一个正延拓；唯一性迫使它偶对称。证毕。

这不是从一般区间正定分布推出唯一延拓：唯一性额外消费了当前**真实谱底**所给的非零公共整函数及合法除零规则。

### 2.2 完整正交采样基

**定理 NZ-2（商型空间的完全离散表示；无条件）。** 映射

$$\mathcal T_a:\mathcal Q_a/E_a\longrightarrow\ell^2(Z_a,w_a),
\qquad [f]\longmapsto(\widehat f(r))_{r\in Z_a}$$

是满的 Hilbert 空间等距同构，其中商空间使用 $b_a$ 范数。不同根对应的 $h_{a,r}$ 在此商空间正交，且它们的线性包稠密。

证明：GNS1 给等距性，零空间恰是 $E_a$。由于 $A_a$ 有紧预解，底空间正交补与谱底之间有严格正间隙。因而在 $E_a^\perp$ 上，$b_a$ 范数与闭型范数等价；商空间完备，所以等距像闭。每个 $h_{a,r}/G_a'(r)$ 映到单点序列 $\mathbf1_{\{r\}}$。有限支持序列在 $\ell^2(Z_a,w_a)$ 中稠密，故闭像就是全空间。证毕。

若 $P_a$ 是 $L^2$ 中的底空间投影，则任意 $f\in\mathcal Q_a$ 有

$$f-P_af=
\sum_{r\in Z_a}\frac{\widehat f(r)}{G_a'(r)}
\bigl(h_{a,r}-P_ah_{a,r}\bigr),\tag{NZ2}$$

在 $b_a$ 范数及 $L^2$ 中收敛，并且

$$b_a[f]=\sum_{r\in Z_a}w_{a,r}|\widehat f(r)|^2.$$

注意需要减去 $P_ah_{a,r}$：未经投影的 cardinal 级数只在商空间中有上述规范，不能直接宣称其物理空间级数收敛到 $f$。

### 2.3 跨窗相容的准确内容

设 $0<a<b$，$\Delta_{a,b}=\theta_a-\theta_b\ge0$。对 $f,g\in\mathcal Q_a$，零延拓到 $I_b$ 后完整型相容，所以

$$\int\overline{\widehat f}\widehat g\,d\mu_b
=\int\overline{\widehat f}\widehat g\,d\mu_a
+\Delta_{a,b}\langle f,g\rangle.\tag{NZ3}$$

特别地，对任意 $\psi_a\in E_a$，

$$\boxed{\quad
\sum_{r\in Z_b}w_{b,r}|\widehat\psi_a(r)|^2
=\Delta_{a,b}\|\psi_a\|^2.\quad}\tag{NZ4}$$

这是真实窗口的精确采样比较，不需要 NX。

**命题 NZ-3（严格域单调；无条件）。** 对所有 $a<b$，$\theta_b<\theta_a$。

若相等，把一个非零 $a$ 窗口底向量在 $b$ 窗口内作任意足够小的平移。卷积型及范数均不变，所以每个平移仍为 $b$ 窗口底向量。任意有限个不同平移线性无关：Fourier 变换后除去非零 $\widehat\psi_a$，得到不同频率指数函数的线性关系，只能各系数为零。因此 $E_b$ 无限维，违背紧预解。证毕。结合本次记录二分定理，RH 时每个有限窗口都有 $\theta_a>0$，并严格下降至零。

NZ3 并没有说 $\mu_b-\mu_a$ 是正测度。它只在同一小窗口的 Fourier 乘积测试类中成立；等价地，

$$\mu_b-\mu_a-\frac{\Delta_{a,b}}{2\pi}\,dt$$

的逆 Fourier 变换在差区间 $(-2a,2a)$ 上为零。因为 $\mu_a,\mu_b$ 都是纯原子测度，且 $\Delta_{a,b}>0$，上述符号测度的绝对连续部分严格为负，不能把它当作正测度再推支撑嵌套。事实上若 $Z_b\subset Z_a$，NZ4 左侧为零而右侧严格正，立即矛盾。较大窗口必须出现不属于旧共同零集的采样节点。

因此目前获得的是完整采样比较而非根的交错定理。NZ4 中节点可以同时移动、权重可以变化；没有单个节点的符号不等式，不能从它推出第一根单调，更不能推出统一第一根下界。

