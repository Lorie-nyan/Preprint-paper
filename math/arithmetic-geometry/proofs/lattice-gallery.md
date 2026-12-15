# 固定 DVR 的格链、有限复合与分层下降

外部文献核验沿用[原提取包的审查范围](../../sources/audits/semilocal-extracts/accepted-content.md)；本次整理未新增外部原文复核，适用更正已写入正文。

本稿从独立提取包选择完整数学正文，保留原来的条件与适用范围。原阶段自查不作为新的独立复核；未取得的普通迹类、完成化或实际比较仍未取得。ZIP 原件及成员指纹见 [sources.json](../sources.json)。

## HYP：固定局部环和算术尺度

固定一个特征零的几何 untilt 点 $x$，$\mathcal O=B^+_{{\rm dR},x}$ 为完备 DVR，$K=\mathcal O[1/\xi]$，$k=\mathcal O/\xi\mathcal O=C_x$；$\xi$ 的选择允许乘单位。秩二格是 $K^2$ 内自由满秩 $\mathcal O$-子模；$v=[\Lambda]$ 为 homothety 类。取 $p$ 与 $r=p^{-1/2}$ 为外加算术尺度。

在该环中 $p$ 是单位，$\xi$ 是局部除子 uniformizer；邻居由 $\mathbb P^1(k)$ 参数化，$k$ 是几何 untilt 残域，并非 $\mathbb F_p$。因此不能称此树为 $(p+1)$-正则、局部有限树。以下内积共轭第一变量，Gram 核取 $K_{ij}=\langle\eta_i,\eta_j\rangle$。

<a id="g1"></a>

## G1 — CLAIM：固定 DVR 树及指定径向正核（THM）

**HYP。** 顶点为上述格类；若 $\xi\Lambda\subsetneq M\subsetneq\Lambda$ 且 $\dim_k M/\xi\Lambda=1$，则连接 $[\Lambda],[M]$。取 $t>0$。

**DEP / SOURCE。** FTA:2904–3093。DVR 格对象作为输入；本段给出所用距离核的直接证明，不以一般 GNS 定理为新增内容。

**PROOF：树及距离。** DVR 初等因子使相对位置可写作 $(a,b)$、$a\ge b$；整体缩放使其成为 $(a-b,0)$。沿第一方向逐步扩大给长度 $a-b$ 的路径，每条边使该差值改变至多 1，故距离恰为 $a-b$。

相对基点 $\Lambda_0$，每个非基顶点有唯一规范格 $\Lambda_0\subset\Lambda$、$\Lambda_0\not\subset\xi\Lambda$，可写成 $\xi^{-n}\mathcal Oe_1\oplus\mathcal Oe_2$、$n\ge1$。唯一向基点的邻居为 $\Lambda_0+\xi\Lambda$，距离 $n-1$。为核唯一性，以 $f_1=\xi^{-n}e_1,f_2=e_2$ 写邻居线：$kf_2$ 给该前驱；其余线 $k(f_1+cf_2)$ 给 $M=\mathcal O(f_1+cf_2)+\xi\mathcal Of_2$，规范化 $\xi^{-1}M$ 的相对距离为 $n+1$。故任一循环上最大距离顶点须有两个前驱，矛盾；图连通且无环。

根 $o$ 固定后，在边 Hilbert 空间中令 $b(v)=\sum_{e\in[o,v]}\delta_e$。两个根路径公共段相消，$\|b(v)-b(w)\|^2=d(v,w)$。在对称 Fock 空间取未归一 exponential vector $\operatorname{Exp}(u)$，$\langle\operatorname{Exp}(u),\operatorname{Exp}(v)\rangle=e^{\langle u,v\rangle}$。单位向量

$$
\eta_v=e^{-t\|b(v)\|^2}\operatorname{Exp}(\sqrt{2t}\,b(v))
$$

满足 $\langle\eta_v,\eta_w\rangle=e^{-t d(v,w)}$，证明每个有限 Gram 正半定且对角为 1。$\sum c_i=0$ 时还直接有 $\sum\overline c_i c_jd(v_i,v_j)=-2\|\sum c_i b(v_i)\|^2\le0$。没有在不局部有限树上引入未给定的边求和概率测度。

**CHECK / VALUE。** 取 $t=(\log p)/2$ 给 $K_p(v,w)=r^{d(v,w)}$。任意 $t>0$ 都给正核，树本身不能选出算术 $p$。证明的是正核 $K_p$，不是相对核 $K_p-I$ 或完整 Weil 型的正性。

<a id="g2"></a>

## G2 — CLAIM：测地线球模型与 determinant 高度（THM）

**HYP。** $L_n=\xi^{-n}\mathcal Oe_1\oplus\mathcal Oe_2$、$n\in\mathbb Z$；起点 actual 格 $\Lambda_*$ 固定。若 $\Lambda=g\Lambda_*$，记 $\delta(\Lambda)=-v_\xi(\det g)$。

**DEP / SOURCE。** FTA:3094–3184、3185–3253；球 GNS 的证明只复用 K2。

**PROOF。** $d([L_m],[L_n])=|m-n|$，其 Gram 为 $r^{|m-n|}$。因此 $k_{[L_n]}\mapsto b_n$ 按 K2 延拓为闭测地线张成空间与闭球张成空间的酉同构。$g_\ell=\operatorname{diag}(\xi^{-1},1)$ 将 $n$ 送至 $n+1$，与球 $D^{\rm ball}$ 相 intertwine；在 shell 稿 H1（[证明与范围](local-hecke-candidate-gates.md#h1)）中对应的几何方向是 $U^{-1}$。

$g$ 的另一个选择相差 $\operatorname{GL}_2(\mathcal O)$，其 determinant 是单位，故 $\delta$ 良定义。相对位置 $(a,b)$ 给

$$
d=a-b,\qquad\Delta=\delta(\Lambda')-\delta(\Lambda)=a+b,\qquad
a=(\Delta+d)/2,\quad b=(\Delta-d)/2.
$$

整体乘 $\xi^{-c}$ 使 $(a,b)$ 变为 $(a+c,b+c)$，degree 加 $2c$ 而 projective distance 不变。因此 projectivization 忘掉中心方向 $\mathbb Z(1,1)$；保留 distance 不保留实际高度。比如 $(1,0)$ 与 $(2,1)$ 给同一 projective 顶点而 degree 为 1、3。$\Delta\equiv d\pmod2$ 是留下的奇偶约束，不能代替 $\Delta$。

**CHECK / OPEN。** 上述单位同构只涉及选定测地线子空间。它不是全树和整个 $L^2(\mathbb Q_p)$ 的同构，不识别格修改为实际 p-adic 球，也没有从 apartment 的一次 shift 构造 Frobenius 轨道或跨 untilt 下降。

<a id="g3"></a>

## G3 — CLAIM：固定端点的两步和三步旗标纤维（THM）

**HYP。** actual positive minuscule 修改为 $\Lambda\subset\Lambda'\subset\xi^{-1}\Lambda$、商长 1。固定两个 framed 端点，计算中间 actual 格的集合，不取未 framed 稳定子商。

**DEP / SOURCE。** FTA:3254–3329、7057–7166，`prop:appendix-three-step-gallery-audit`。HR01 的两个 degree-two 端点不同的反例只作 DEP；这里新增的是**固定端点的完整旗标纤维**。

**PROOF：两步。** 总商长 2 只有 $(2,0)$、$(1,1)$。前者商 $\mathcal O/\xi^2$ 有唯一长度一子模，纤维为一点；后者商 $k^2$，中间格是其一维子空间的逆像，纤维为 $\mathbb P^1(k)$。特别在同一个中心端点 $\xi^{-1}\Lambda_0$ 下，不同 residue 线给不同历史，即使端点、支撑和 degree 全相同。

**PROOF：三步组合模式。** 固定第一边后，下一 projective 边可继续 C 或折返 B；第三边同样相对前一边记号。树上四类为

| 模式 | projective 路径 | distance | 端点类型 | degree |
|---|---|---|---|---|
| CC | $v_0,v_1,v_2,v_3$ | 3 | $(3,0)$ | 3 |
| CB | $v_0,v_1,v_2,v_1$ | 1 | $(2,1)$ | 3 |
| BB | $v_0,v_1,v_0,v_1$ | 1 | $(2,1)$ | 3 |
| BC | $v_0,v_1,v_0,w$，$w\ne v_1$ | 1 | $(2,1)$ | 3 |

没有两个连续折返以外的新模式；degree 为各 actual positive 步的长之和 3，再与 distance 联立即得类型。四行是组合类别，不是只有四条 individual 格链；残域方向仍可变化。

**PROOF：三步固定端点。** $(3,0)$ 的总商 $\mathcal O/\xi^3$ 的长一、长二子模唯一，纤维为一点。$(2,1)$ 时写

$$
M=(\mathcal O/\xi^2)x\oplus(\mathcal O/\xi)y,\quad
M[\xi]=k\xi x\oplus ky,\quad\xi M=k\xi x.
$$

长一子模为 $N_1=k(c\xi x+dy)$、$[c:d]\in\mathbb P^1(k)$。长二子模为商到 $k$ 的非零线性函数 $[a:b]$ 的核，函数作用在 $M/\xi M$ 的 $x,y$ 上。因此 $N_1\subset N_2$ 当且仅当 $db=0$，完整纤维为

$$
\{([c:d],[a:b]):db=0\}=\{d=0\}\cup\{b=0\}
\simeq\mathbb P^1(k)\cup_{\mathrm{pt}}\mathbb P^1(k).
$$

两分支各固定一个旗标参数，交点为 $([1:0],[1:0])$。这里只给该明确 incidence 的点集/旗标计算，不宣称完成 relative Hecke stack 的纤维推送。

**CHECK / VALUE。** 固定第一步后分类与固定两个端点后纤维是两个不同条件；不得把四行表当作纤维恰有四点。几何残域无限，没有 $p+1$ 个邻居计数或自动 Hecke Haar 权。

<a id="g4"></a>

## G4 — CLAIM：unreduced gallery 的 dagger、degree 与端点乘法边界（THM）

**HYP。** 对象为 actual 格，箭头为带正/负方向的有限 minuscule 边词，复合为连接、单位为空词，**不施加逆边消去**。dagger 反向并翻转每条边方向。

**DEP / SOURCE。** FTA:3330–3445。

**PROOF。** 边词连接严格结合；反向次序使 $(\gamma_2\circ\gamma_1)^\dagger=\gamma_1^\dagger\circ\gamma_2^\dagger$，两次反向恢复原词。长度 $\ell$ 在连接下相加，$\Delta(\gamma)=\sum(\delta_{j+1}-\delta_j)=\delta_{\rm end}-\delta_{\rm start}$，degree 相加且 dagger 翻号。但非空 $\gamma^\dagger\gamma$ 仍是非空词，不是单位。

同时平移所有格使各高度加同一数，故相对 degree 不变。positive 两步至中心端点的 projective 折返仍有 $\Delta=2$；literal 正负折返的 $\Delta=0$。两者 projective 图相同，actual 历史不同。

树上 $r^{d(v_0,v_2)}=r^{d(v_0,v_1)}r^{d(v_1,v_2)}$ 当且仅当 $v_1$ 在端点测地线上，因为 $0<r<1$ 且树的三角等号具有此条件。对非空单边折返，右侧为 $r^2=p^{-1}$、左侧为 1。

若加 determinant phase $\alpha\in\mathbb T$，端点系数为 $r^{d}\alpha^\Delta$；phase 在任意连接下可乘，但径向部分只沿无折返测地线可乘。positive 中心折返的两边积为 $r^2\alpha^2$，端点值为 $\alpha^2$。

**CHECK / VALUE。** dagger 是伴随结构的资料，不是群胚逆。端点核的不乘法性仅否定将该标量核直接当作任意历史的乘法字符；保留历史的 correspondence 不受此否证。

<a id="g5"></a>

## G5 — CLAIM：带历史标记的有限完全正复合（THM）

**HYP。** 有限标记集 $I$；pointed 对象 $E=(H;(\eta_i)_{i\in I})$ 的每个 $\eta_i$ 是单位向量。态射为保留标记向量的等距映射。$E\boxtimes F$ 的标记为 $\eta_i\otimes\zeta_i$。

**DEP / SOURCE。** FTA:3446–3590。

**PROOF。** tensor 配对给 $K_{E\boxtimes F}=K_E\odot K_F$。映射 $V_Ee_i=e_i\otimes\eta_i$ 是等距，故

$$
\Phi_E(X)=K_E\odot X=V_E^*(X\otimes I_H)V_E.
$$

每个矩阵放大仍是正算子的等距压缩，且对角为 1，故为 UCP。逐项乘法同时给 $\Phi_F\Phi_E=\Phi_{E\boxtimes F}$。

对 $|a|\le1$ 取最小两标记空间 $H(a)$，Gram 为 $C(a)=\bigl(\begin{smallmatrix}1&a\\\overline a&1\end{smallmatrix}\bigr)$；本征值 $1\pm|a|$ 非负。gallery 的数据是

$$
\mathcal E_\alpha(\gamma)
=\left(\gamma;\bigboxtimes_{e\in\gamma}H(r\alpha^{\Delta(e)})\right),\quad
a_\alpha(\gamma)=r^{\ell(\gamma)}\alpha^{\Delta(\gamma)}.
$$

标签 $\gamma$ 是对象的一部分。长度和 degree 相加及 tensor associator $((u\otimes v)\otimes w)\mapsto u\otimes(v\otimes w)$ 给连接复合；每条 pentagon/triangle 路径在纯 tensor 上相同，故 coherence 完整。空词对象为 $\mathbb C$ 与两个标记 1，给单位。

边界 Schur map 为 $\Phi_{a_\alpha(\gamma)}$，故 $\Phi_b\Phi_a=\Phi_{ab}$。所有 positive 三步模式的历史系数均为 $r^3\alpha^3$，与 G3 的端点 distance 3/1 的区分同时存在。

**CHECK / OPEN。** 此处是有限带标记 Hilbert 对象的 tensor，不是已构造 Hecke stack 上的 Hilbert $C^*$-双模。不同历史可有相同边界 map；结合性不等于边界实现忠实，也不等于 Hecke convolution。

<a id="g6"></a>

## G6 — CLAIM：特征空间非满、反向伴随与不可逆损失（THM）

**HYP。** G5 的两标记最小空间及 norm-one 矩阵单位 $E_{01}\in M_2$。

**DEP / SOURCE。** FTA:3514–3525、3592–3639、7168–7314。

**PROOF。** $C(a)\odot C(b)=C(ab)$，所以

$$
J_{a,b}:H(ab)\longrightarrow H(a)\otimes H(b),\quad
\eta_i^{ab}\longmapsto\eta_i^a\otimes\eta_i^b
$$

保全部 Gram，延拓为等距；两种三重嵌入在标记张成空间都送至 $\eta_i^a\otimes\eta_i^b\otimes\eta_i^c$，故 coherent。若 $|a|,|b|<1$，源维数为 2，靶为 4，非满射；不能称它为两侧 tensor 的酉同构。

在 Hilbert–Schmidt 内积下 $\Phi_a^\sharp=\Phi_{\overline a}$，由 $E_{01},E_{10}$ 系数取共轭验证。dagger 的长度不变、degree 翻号，故

$$
\Phi_{\gamma^\dagger}=\Phi_\gamma^\sharp,\qquad
\Phi_{\gamma^\dagger}\Phi_\gamma=\Phi_{r^{2\ell(\gamma)}}.
$$

非空历史的第二式不是 identity。对端点系数 $a^{\rm end}=r^d\alpha^\Delta$，$\ell\ge d$ 且

$$
\Phi^{\rm path}_\gamma=\Phi_{r^{\ell-d}}\Phi_{a^{\rm end}}.
$$

附加衰减为 identity 当且仅当 projective 历史就是 reduced geodesic。若有 UCP map $\Psi$ 使 $\Psi\Phi_{r^2}=\mathrm{id}$，UCP 的 Schwarz 不等式给 $\|\Psi(X)\|\le\|X\|$；但应用于 $E_{01}$ 会要求 $1\le r^2$，矛盾。

**CHECK / VALUE。** “保留历史”可获得正确复合，不能用 UCP 逆恢复已被端点压缩抹去的信息。此否证限于要求该 UCP 左逆的模型，不否定其他系数、分层或新 correspondence。

<a id="g7"></a>

## G7 — CLAIM：精确相对位置上的有限 labelled 下降（THM-COND）

**HYP。** 有限标记 $I$ 固定；在特征零 untilt 除子 locus 已有 framed $\operatorname{GL}_2$ 配置的一个 effective 下降资料，且全部几何相对位置固定为一致的 $(a_{ij},b_{ij})$。pullback 保留这些位置。系数采用固定集合的常值 $v$-层；Hilbert 对象限于下面固定有限 Gram 商，identity transition。不假定任意 Hilbert bundle 的有效下降。

**DEP / SOURCE。** FTA:3641–3766。几何对象的类型按 [FS v4 VI.1.6–VI.1.9、VI.2.1–VI.2.4](https://arxiv.org/pdf/2102.13459v4) 核对；引用只支持 local Hecke、Grassmannian 及位置分层输入。G1、G5 给所需有限正性和 UCP。

**PROOF。** 设 $d_{ij}=a_{ij}-b_{ij}$、$\Delta_{ij}=a_{ij}+b_{ij}=\delta_j-\delta_i$。取 $D_\alpha=\operatorname{diag}(\alpha^{\delta_i})$，

$$
K^\alpha_{ij}=r^{d_{ij}}\alpha^{\Delta_{ij}},\qquad
K^\alpha=D_\alpha^*KD_\alpha.
$$

G1 给 $K\ge0$，酉对角共轭给 $K^\alpha\ge0$ 且 diagonal 1，G5 给对应 UCP map。在精确层，所有指数固定，矩阵与 map 都恒定，所以算子范数、point norm 均连续。

若 $U\to S$ 是已指定的 $v$-cover，双交上两 pullback 的位置相同，故矩阵逐项相等；三交的 cocycle 是相等的传递性。常值系数层的 sheaf equalizer 遂给有效下降。$H_{K^\alpha}=\mathbb C^I/\ker K^\alpha$ 取内积 $\overline c^{,t}K^\alpha d$；同一个 Gram 商和标记向量 $[e_i]$ 在双交用 identity 识别，其 cocycle 严格成立。

**CHECK / OPEN。** 这里有具体相等的下降资料，不只一句“纤维不变”。但前件含已经有效的 framed 配置及精确位置；本段没有构造 unframed 的下降资料。常值集合 $v$-层与另赋的复矩阵范数拓扑分开；chartwise 连续来自恒定矩阵，不能靠“常值层”一词证明跨层 norm 连续。全顶点 RKHS、一般 Hilbert sheaf 及跨 untilt 完成均未给出。

<a id="g8"></a>

## G8 — CLAIM：中心 lift 的 phase gauge 与 coverwise 障碍（THM-COND）

**HYP。** 裸 $\operatorname{PGL}_2$ 配置在一个明确 cover 上有 rigidified $\operatorname{GL}_2$ lifts；refinement 后两组 lift 的差为 $\widetilde\Lambda_i'=\mathcal I_D^{-c_i}\otimes\widetilde\Lambda_i$，$c_i\in\mathbb Z$，overlap 的这些整数组成已给定的 Čech cocycle（模公共中心整数）。

**DEP / SOURCE。** FTA:3768–3808；G2 的秩二中心 degree。

**PROOF。** 两条 determinant 因子使 $\delta_i'=\delta_i+2c_i$，于是

$$
(K^\alpha_{ij})'=\alpha^{2(c_j-c_i)}K^\alpha_{ij}.
$$

这只是对角酉共轭，通常不是数值相等。双交、三交的整数相加经字符 $n\mapsto\alpha^{2n}$ 保持 cocycle，给此 cover 的 phase class

$$
\check o_{\alpha,U}\in
\check H^1(U/S,\underline{\mathbb T}_{\rm disc}^{,I}/
\underline{\mathbb T}_{\rm disc,diag}).
$$

若它是 coboundary，可在各 chart 选 phase 修正使数值矩阵重合；否则只能保留 lifts 或另造 line-valued 系数。$\alpha^2=1$ 使任意中心整数都给 phase 1，因此是普遍充分的 lift-independence 条件。

**CHECK / OPEN。** 指定 cover、整数 lift cocycle 和允许的 gauge 是前件。本段不声称分类全部 stacky 障碍，也不自动造 determinant line、unframed Hecke 系数或其推送。对特定配置，普遍充分条件不必是必要条件。

<a id="g9"></a>

## G9 — CLAIM：Schubert 核跳变与连续性否证的测试图表门（THM-COND）

**HYP。** 代数计算在每个上述 DVR 几何纤维成立。若要得跨层 norm 连续模型的否证，另需一个实际 locally spatial 测试图表及其到 degree-two framed Grassmannian 的态射：图表上有参数 $\overline T$、lift $\widetilde T$ 和局部 $\xi$，下面矩阵定义格族，并且 $\overline T\ne0$ 的点以该图表拓扑逼近 $\overline T=0$ 的点。这一**图表存在、lift 可选与连续态射**前件在本次提取中保留，未由单点格计算代替。

**DEP / SOURCE。** FTA:3810–3873、7320–7387，`thm:schubert-specialization-obstruction`。FS v4 的 position/Schubert 对象输入已回读，但本阶段没有回读到该具体参数图表的构造证明；故 whole-stack 否证采用显示前件的条件层级，见更正 C06（[证明与范围](../../sources/audits/semilocal-extracts/corrections.md#c06)）。

**PROOF：无条件的纤维代数。** 取

$$
g_{\widetilde T}=
\begin{pmatrix}\xi^{-1}&\widetilde T\xi^{-2}\\0&\xi^{-1}\end{pmatrix}.
$$

determinant valuation 恒为 $-2$。若 $\overline T\ne0$，$\widetilde T$ 为单位，最小一次 minor 的 valuation 为 $-2$，初等因子位置为 $(2,0)$，distance 为 2。若 $\overline T=0$，则 $\widetilde T\in\xi\mathcal O$，矩阵为 $\xi^{-1}$ 乘 integral invertible，位置为 $(1,1)$、distance 0。对两个标记，Gram 分别是

$$
K_* =\begin{pmatrix}1&p^{-1}\\p^{-1}&1\end{pmatrix},\qquad
K_0=\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
\|K_0-K_*\|=1-p^{-1}.
$$

本征值直接给 norm 差，并给 rank 从 2 变 1。Schur map 差作用在 $E_{01}$ 的 norm 同为 $1-p^{-1}$，所以两 map 的 point norm 无法跨该图表连续。

**PROOF：条件的跨层结论。** 若 HYP 的实际图表存在，非零参数逼近零点，但上述差始终为同一正数，违反任何满足这些逐纤维值的 scalar Gram 范数连续性；对应 UCP 家族亦违反 point-norm 连续性。增加重复标签将两标记子块嵌入任意 $|I|\ge2$，同样否证该模型。

**CHECK / OPEN。** 原文 stronger whole-stack 表述不能只由矩阵 two-case 数据得到；本稿没有为结束提取而补做图表研究。已完成的是 invariant-factor、精确 gap、rank 跳变和条件否证的全部推理。它不否定 Schubert-constructible 系数、不恒等 specialization map 或其他 correspondence，也不与固定位置的 pullback 相容性矛盾。

<a id="g10"></a>

## G10 — CLAIM：有限 tensor 与实际 Hecke pull–push 的停点（PLAN）

**HYP。** 仅登记尚未提供的系数和操作；FTA:3875–3907 为来源。一般 completion、trace、transport 清单复用 GH IT01/C20，不复制成新定理。

**PROOF / 类型说明。** G3 的有限旗标纤维是点集资料；G5 给 individual 历史的 tensor 和 UCP map。两者都没有在 $\mathbb P^1(k)$ 或更长旗标纤维上聚合。若以 two-step stack 的投影 $q_1,q_2$、端点复合 $m$ 做几何卷积，需要实际定义

$$
m_!\bigl(q_1^*\mathcal E\,\widehat{\boxtimes}\,q_2^*\mathcal F\bigr).
$$

这里的系数 $C^*$-sheaf/operator system、completed relative tensor、推送/积分和 base change 都是额外资料。正核并不定义其中的 $m_!$；固定 label 的 identity cocycle 不给未 framed 稳定子商。G6 的边界非忠实和 G9 的 Gram radical 跳变还要求显式处理历史及 specialization。
