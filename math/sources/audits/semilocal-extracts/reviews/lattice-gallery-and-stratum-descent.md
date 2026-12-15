---
stage: adversarial-review-and-scope-verdict
reviewer: independent-context-subagent
independence: separate-from-original-drafting-not-external-human-peer-review
formal_record: false
anchors: [G1, G2, G3, G4, G5, G6, G7, G8, G9, G10]
---

# 格链历史与精确分层下降：独立对抗复核

本稿是用户授权的独立新上下文子代理复核，与原提取稿撰写分离，并非外部人类 peer review。逐锚点回读承重原文并重算距离、旗标、Gram、Schur 和 cone 之外的几何门；历史自检不作为独立证据。来源身份见[来源登记](../source-record.md)、[提取清单](../baseline/local-comparison-claims.json)及[外部版本门](../baseline/local-comparison-external-inputs.json)。

共同源码为 `FTA / work/paper-reading/finite-type-trace-anomalies.tex`，已回读 2904–3907、7057–7166、7168–7314、7320–7387；SHA256 为 62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff，与冻结记录一致。另实际读 [Fargues–Scholze arXiv:2102.13459v4](https://arxiv.org/pdf/2102.13459v4) PDF 193–194、196–199 页的 local Hecke/Grassmannian 定义、精确位置层及 bounded locus 陈述和相关证明段落；网页版本没有本地 PDF 字节缓存，未声称验证 PDF payload 散列。该外部阅读提供对象和分层输入，不给 G9 的具体测试图表。

本次[54 项独立有限代数交叉检查](../baseline/local-review-algebra-checks.json)中只用 F₅ incidence 验算 G3 的组合式，用精确有理矩阵验算 G9 的 gap；F₅ 不是实际 untilt 残域。这些检查不是 CA 证书。以下维持 C06：单纤维位置跃迁不能自行升级为全栈连续性否证。

<a id="g1"></a>

## G1

**CLAIM。** 审查[原稿 G1](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g1)的 DVR 格树、距离及指定指数正核。裁定 accepted-proof，类型 THM。

**HYP。** 固定特征零 untilt 的完备 DVR \(\mathcal O=B^+_{\mathrm{dR},x}\)、uniformizer \(\xi\)、分式域和秩二格类；残域 \(k=C_x\) 无限。\(p\) 为单位，算术尺度 \(r=p^{-1/2}\) 由外部选定。边以一维 residue 线定义，不假设局部有限或 \(p+1\) 个邻居。

**DEP-SOURCE。** `FTA:2904–3093`；环的几何类型另与 FS v4 VI.2 开头核对。没有借助全顶点 Hilbert 完成或 Hecke Haar 权。

**PROOF。** 独立检查树的唯一前驱：相对基点规范格写为 \(\xi^{-n}\mathcal Oe_1\oplus\mathcal Oe_2\)，\(n\ge1\)。在 \(f_1=\xi^{-n}e_1,f_2=e_2\) 坐标，\(kf_2\) 的逆像是 \(\xi\mathcal Of_1+\mathcal Of_2=\Lambda_0+\xi\Lambda\)，距基点 \(n-1\)。其余线 \(k(f_1+cf_2)\) 的逆像 \(M=\mathcal O(f_1+cf_2)+\xi\mathcal Of_2\)，规范格 \(\xi^{-1}M\) 含 \(\Lambda_0\)，且初等因子差为 \(n+1\)。因此每个非根顶点恰有一个前驱；连通图有循环会在循环最大深度顶点产生两个前驱，矛盾。相对初等因子差 \(a-b\) 给距离。

根路径边指示向量 \(b(v)\) 具有有限支撑，即使边集无限仍属于 \(\ell^2(E)\)。公共路径相消给 \(\|b(v)-b(w)\|^2=d(v,w)\)。Fock 向量
\[
\eta_v=e^{-t\|b(v)\|^2}\operatorname{Exp}(\sqrt{2t}\,b(v))
\]
单位化正确，内积为 \(e^{-td(v,w)}\)。有限零和系数展开距离平方给 \(\sum\bar c_ic_jd_{ij}=-2\|\sum c_ib(v_i)\|^2\le0\)。正性与负型都由具体计算得到。

**CHECK。** 规范格唯一、邻居线无遗漏、最大深度反证和 Fock 指数的 2 因子均通过。没有把不局部有限树替换成有限 residue 模型。

**OPEN-VALUE。** 接收每个有限配置的 \(r^d\) 正核。任意 \(t>0\) 都可正，树不能单独选出 \(p\)；结论不及 \(K_p-I\)、完整 Weil 正性、全树完成族或实际 Hecke 实现。

<a id="g2"></a>

## G2

**CLAIM。** 审查[原稿 G2](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g2)的选定 apartment/球子空间同构与 determinant 高度。裁定 accepted-proof，类型 THM。

**HYP。** 固定 actual 基格和基底；\(L_n=\xi^{-n}\mathcal Oe_1\oplus\mathcal Oe_2\)。球模型只取闭球张成空间；实际格与 projective 格类分开。

**DEP-SOURCE。** `FTA:3094–3184、3185–3253`；复用已独立复核的 [K2](local-overlap-and-precision.md#k2)。球与 shell 相反 shift 按 C05。

**PROOF。** \(d([L_m],[L_n])=|m-n|\)，故测地线核向量和球向量有完全相同的有限 Gram。映射先在有限线性组合上保内积，自动保留所有零范数组合，再以稠密性延拓为两端指定闭子空间的酉同构。\(g_\ell=\mathrm{diag}(\xi^{-1},1)\) 送 \(n\to n+1\)，对应球 dilation，并在 shell 约定中对应 \(U^{-1}\)。

\(\Lambda=g\Lambda_*\) 的另一表示相差 \(\mathrm{GL}_2(\mathcal O)\)，determinant valuation 为零，故 \(\delta=-v_\xi(\det g)\) 良定义。位置 \((a,b)\) 使 \(\Delta=a+b,d=a-b\)，解得 \(a=(\Delta+d)/2,b=(\Delta-d)/2\)。中心乘 \(\xi^{-c}\) 使 \(\delta\) 增 \(2c\)，却不改 projective 顶点和距离。相对同一基格的 \((1,0)\)、\((2,1)\) 是不同 actual 格、同一 projective 格类，degree 为 1、3。

**CHECK。** 映射的 onto 范围是闭测地线子空间；没有偷偷用整个树或全部 \(L^2(\mathbb Q_p)\)。\(\Delta\equiv d\pmod2\) 只是必要奇偶资料，不能恢复丢失的中心整数。

**OPEN-VALUE。** 接收两个指定子空间的酉同构和高度计算。它没有识别实际几何格修改为 p-adic 球，不给 Frobenius 轨道、未 framed 下降或跨 untilt 比较。

<a id="g3"></a>

## G3

**CLAIM。** 审查[原稿 G3](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g3)的固定端点两步/三步完整旗标纤维及四类折返模式。裁定 accepted-proof，类型 THM。

**HYP。** actual positive minuscule 修改、端点 framed，计算中间格集合。固定第一步的组合分类与固定两端点的完整纤维是不同问题。残域为实际 \(k\)，没有有限邻居数。

**DEP-SOURCE。** `FTA:3254–3329、7057–7166`，附录 proposition 的证明已回读。HR01 只作已有端点反例的依赖，未冒称本次新增。

**PROOF。** 商长 2 的类型只有 \((2,0),(1,1)\)。\(\mathcal O/\xi^2\) 的长一子模唯一；\(k^2\) 的长一子模是 \(\mathbb P^1(k)\)。三步正修改 degree 恒为 3；树上四类 CC、CB、BB、BC 的端点距离为 3、1、1、1，结合 \(a+b=3\) 得类型 \((3,0)\) 或 \((2,1)\)。C/B 相对刚走过的边定义，BC 中新方向 \(w\ne v_1\)，所以类别没有混淆。

端点 \((3,0)\) 的 \(\mathcal O/\xi^3\) 有唯一完整旗标。端点 \((2,1)\) 的总商
\[
M=(\mathcal O/\xi^2)x\oplus(\mathcal O/\xi)y
\]
的长一子模是 socle 中 \(N_1=k(c\xi x+dy)\)；长二子模 \(N_2\) 为非零函数 \(M/\xi M\to k\)、坐标 \([a:b]\) 的核。函数在 \(N_1\) 上取 \(db\)，故 incidence 恰为 \(db=0\)。两个闭分支 \(d=0\) 和 \(b=0\) 各为一条 \(\mathbb P^1(k)\)，交点唯一。长二子模必含 \(\xi M\)，因为商长一被 \(\xi\) 杀死，因而参数化没有漏掉子模。

**CHECK。** 独立有限域 F₅ 检查枚举全部 \(6^2\) 参数对得 11 个 incidence 点，即 \(2(5+1)-1\)，交点 1；这是代数式交叉验证，不把实际残域换成 F₅。四种模式不是四个纤维点。

**OPEN-VALUE。** 接收 fixed-endpoint 点集/旗标计算。它不含稳定子商、推送或真实 Hecke 纤维上的积分，也没有 \(p+1\) 次计数或 Haar 权。

<a id="g4"></a>

## G4

**CLAIM。** 审查[原稿 G4](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g4)的 unreduced gallery dagger 和端点系数乘法边界。裁定 accepted-proof，类型 THM。

**HYP。** actual 格为对象，有限有向 minuscule 边词为箭头，连接作复合，空词作单位；不除以逆边消去关系。\(0<r<1,\alpha\in\mathbb T\)。

**DEP-SOURCE。** `FTA:3330–3445`；G1 的树距离，G2 的 actual degree。

**PROOF。** 字连接严格结合，反词再翻方向给反复合的 involution；两次 dagger 回原词。非空 \(\gamma^\dagger\gamma\) 长度为 \(2\ell\)，所以确非单位。degree 的中间高度逐项消去，连接可加、dagger 翻号。positive 两步的中心折返 degree 为 2，literal 正负折返 degree 为 0，projective 路径相同也不能混同。

因 \(r^x\) 对实 \(x\) 单射，端点径向系数的乘法等价于 \(d(v_0,v_2)=d(v_0,v_1)+d(v_1,v_2)\)。树的唯一测地线给此等号当且仅当中点位于测地线。单边折返的左右值为 1 与 \(r^2\)。phase 由 actual 高度相减总能望远镜相乘，但不能抵消径向模长差；positive 中心折返的值为 \(\alpha^2\) 与 \(r^2\alpha^2\)。

**CHECK。** 距离和 actual degree 的不同作用已逐式分开。反向伴随资料没有写成群胚逆。

**OPEN-VALUE。** 接收所声明边词范畴及这个标量端点模型的乘法障碍。否证不及保留历史的其他 correspondence，也不证明实际 Hecke 卷积不可构造。

<a id="g5"></a>

## G5

**CLAIM。** 审查[原稿 G5](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g5)的有限 pointed tensor、Stinespring 实现与带历史 UCP 复合。裁定 accepted-proof，类型 THM。

**HYP。** 有限标记集，单位标记向量，保标记的等距态射；两标记 Gram \(C(a)\) 要求 \(|a|\le1\)。历史标签是对象的明确组成部分。

**DEP-SOURCE。** `FTA:3446–3590`；G4 的长度和 degree 加法。没有导入任何 stack 系数的完成化 tensor。

**PROOF。** 先核内积共轭第一变量的方向：\(\langle\eta_i\otimes\zeta_i,\eta_j\otimes\zeta_j\rangle=K_{ij}L_{ij}\)，故 tensor 给 Hadamard 乘积。\(Ve_i=e_i\otimes\eta_i\) 是等距，对矩阵的 \(ij\) 元压缩值为 \(X_{ij}\langle\eta_i,\eta_j\rangle\)，正好是所定义 Schur map，没有转置错误。任意放大仍为等距压缩，故完全正且 unital。连续两次逐项乘法等于 tensor 对象的 map。

\(C(a)\) 的特征值为 \(1\pm|a|\)，可构造最小 Gram 空间。每条边用 \(a_e=r\alpha^{\Delta(e)}\)，tensor 的两标记内积是 \(\prod_ea_e=r^\ell\alpha^\Delta\)。结合器在纯 tensor 上只是括号重排，pentagon/triangle 每条路线给相同纯 tensor，因此在整个 tensor 空间相同。空词的 \(\mathbb C\) 及同一个单位标记给正确 unit。

**CHECK。** 证明了所有矩阵放大的正性，非仅矩阵本身正。CC、CB、BB、BC 的 positive 三步历史边界系数同为 \(r^3\alpha^3\)，与不同端点距离共存，说明标签信息不能由边界 map 推回。

**OPEN-VALUE。** 接收有限 pointed Hilbert 对象的 monoidal coherence 与 UCP map 复合。它是明确的抽象 prototype；不是实际 Hecke stack 上的 Hilbert \(C^*\)-双模、卷积系数或忠实边界实现。

<a id="g6"></a>

## G6

**CLAIM。** 审查[原稿 G6](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g6)的最小 Gram 嵌入非满、dagger 的 HS 伴随及 UCP 左逆 no-go。裁定 accepted-proof，类型 THM。

**HYP。** G5 的最小两标记空间和 Schur maps，\(|a|,|b|<1\) 用于维数断言；gallery 取 \(r<1\)，UCP 左逆若存在须定义在同一个 \(M_2\)。

**DEP-SOURCE。** `FTA:3514–3525、3592–3639、7168–7314`，附录的非满/Schwarz 推理实际回读。

**PROOF。** \(\eta_i^{ab}\mapsto\eta_i^a\otimes\eta_i^b\) 两端有限 Gram 都是 \(C(ab)\)，因此保零关系、延拓等距。严格 \(|a|,|b|<1\) 时两边最小维数为 2 与 \(2\cdot2=4\)，不是满射；\(a=0\) 或 \(b=0\) 也不造成例外。三重路线在标记张成空间一致，给所需 coherence，但没有因此覆盖整个三因子 tensor。

HS 内积下矩阵单位正交，每个 Schur 乘数取复共轭，故 \(\Phi_a^\sharp=\Phi_{\bar a}\)。dagger 翻 phase、保长度给 \(\Phi_{\gamma^\dagger}\Phi_\gamma=\Phi_{r^{2\ell}}\)。树距离 \(d\le\ell\)，且等号恰为无折返测地线，故路径 map 等于 \(\Phi_{r^{\ell-d}}\Phi_{\mathrm{end}}\)。若 \(\Psi\Phi_{r^2}=\mathrm{id}\) 且 \(\Psi\) UCP，Schwarz 加 unital 给 \(\|\Psi(X)\|\le\|X\|\)。在 \(E_{01}\) 上要求 \(1=\|\Psi(r^2E_{01})\|\le r^2<1\)，矛盾。

**CHECK。** 最小空间维数、伴随方向和 contractivity 证明均完整；反演 no-go 只针对明确 UCP 左逆要求。

**OPEN-VALUE。** 接收有限特征空间的非满嵌入与所声明 Schur 模型的信息损失。此结果不能否定其他系数、分层策略、非恒等 specialization map 或新的 correspondence。

<a id="g7"></a>

## G7

**CLAIM。** 审查[原稿 G7](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g7)的精确位置层上有限 labelled Gram/Schur 下降。裁定 accepted-conditional，类型 THM-COND；不撤去 effective framed 几何输入。

**HYP。** 已有有限标记、实际 effective framed \(\mathrm{GL}_2\) 配置和指定 cover；所有相对位置固定且一致，pullback 保位置。采用固定集合的常值 \(v\)-层以及同一个有限 Gram 商的 identity transition。没有一般 Hilbert bundle 的有效下降前提。

**DEP-SOURCE。** `FTA:3641–3766`；G1/G5。FS v4 VI.1.6–1.9、VI.2.1–2.4 回读支持对象/分层的类型，不代替这组 effective 配置存在。

**PROOF。** actual 高度给 \(\Delta_{ij}=\delta_j-\delta_i\)。以 \(D=\mathrm{diag}(\alpha^{\delta_i})\)，核为 \(D^*KD\)，相位方向正确，故正半定及对角 1。精确位置层上 \(d,\Delta\) 都常数，矩阵为常值，算子范数和 Schur point norm 连续。双交的两个 pullback 有相同全部指数，矩阵逐项相等；三交 cocycle 为相等的传递性。常值集合层 equalizer 可下降这些明确相等的 sections。有限 Gram 商 \(\mathbb C^I/\ker K\) 的内积良定义，双交采用同一个商及 identity，因而标记和 cocycle 亦明确。

**CHECK。** Gram 商即使退化仍可定义；固定位置避免 rank 在本层变化。此证明没有从“每个纤维不变”推出任意 Hilbert sheaf 下降；chartwise norm 连续来自常值矩阵，\(v\)-层词汇本身不证明跨层范数连续。

**OPEN-VALUE。** 接收给定 effective framed 输入上的有限数据下降。unframed 稳定子商、一般 Hilbert sheaf、全顶点 RKHS、跨 untilt 完成仍为未提供接口；HYP 随每次引用保留。

<a id="g8"></a>

## G8

**CLAIM。** 审查[原稿 G8](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g8)的中心 lift phase 与 coverwise Čech 障碍。裁定 accepted-conditional，类型 THM-COND。

**HYP。** 在指定 cover 已有 rigidified \(\mathrm{GL}_2\) lifts，差由各 label 的整数 \(c_i\) 表示；overlap 整数已满足 Čech cocycle，模共同中心整数。系数群是指定离散 \(\mathbb T^I/\mathbb T_{\rm diag}\)，gauge 也按此限定。

**DEP-SOURCE。** `FTA:3768–3808`，G2 的秩二 determinant degree。未借此构造 line bundle 或全栈 obstruction 分类。

**PROOF。** 中心 \(\mathcal I_D^{-c_i}\) 在 rank 2 determinant 上给 \(2c_i\)，故 \(K'_{ij}=\alpha^{2(c_j-c_i)}K_{ij}\)。它等价于对角酉共轭，不通常逐项相等。字符 \(n\mapsto\alpha^{2n}\) 保整数相加，推送 overlap cocycle 为所写 phase class。若是 coboundary，局部 diagonal gauge 抵消 overlap phase，矩阵可逐项粘合；反之若允许的 gauge 能粘合，则该 cocycle 必为 coboundary。每个 \(r^{d_{ij}}\ne0\)，保全部矩阵系数的 diagonal stabilizer 正是公共 phase，所以商掉 \(\mathbb T_{\rm diag}\) 的做法恰合此检测。

**CHECK。** \(\alpha^2=1\) 杀掉所有中心整数，是普遍充分条件。特定配置可能只有有限整数差或平凡 cocycle，故不能把此条件改成每个配置必需。没有漏掉 determinant 的 rank 2 因子。

**OPEN-VALUE。** 接收给定 cover/lift cocycle 下、指定 gauge 内的相位障碍。只凭裸 PGL 配置不能得到这些 inputs；非零 class 的阻断范围也只限该 scalar/gauge 模型，不分类全部 stacky 障碍。

<a id="g9"></a>

## G9

**CLAIM。** 审查[原稿 G9](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g9)的位置跃迁、精确 Gram gap 与跨层连续性否证。裁定 accepted-conditional，主类型 THM-COND；其中单纤维 invariant-factor 和 gap 是接收的 THM 片段。

**HYP。** 单纤维计算只要固定 DVR。跨层 no-go 另要求实际 locally spatial chart、局部 \(\xi\)、参数及 lift、到 degree-two framed Grassmannian 的实际态射，且非零参数点按该 chart 拓扑逼近零点。这些 inputs 在当前交付中未建成。

**DEP-SOURCE。** `FTA:3810–3873、7320–7387`；[C06](../corrections.md#c06)限域。FS v4 的 bounded/exact Schubert loci 不自行给出本矩阵 chart 的存在及连续态射；本复核没有为填缺口开展新构造。

**PROOF。** 对
\[
g=\begin{pmatrix}\xi^{-1}&\widetilde T\xi^{-2}\\0&\xi^{-1}\end{pmatrix}
\]
独立读 minors：determinant valuation 为 \(-2\)。非零 residue 使 \(\widetilde T\) 为单位，最小 entry valuation 为 \(-2\)，初等因子扩大指数为 \((2,0)\)。零 residue 则 \(\widetilde T=\xi u\)，\(g=\xi^{-1}\begin{pmatrix}1&u\\0&1\end{pmatrix}\)，integral factor 可逆，位置为 \((1,1)\)。projective distance 为 2 和 0，所以两标记 Gram 的 off-diagonal 为 \(p^{-1}\) 和 1。

差矩阵为 \((1-p^{-1})\begin{pmatrix}0&1\\1&0\end{pmatrix}\)，平方为 \((1-p^{-1})^2I\)，算子范数恰 \(1-p^{-1}>0\)。两 Gram 的谱是 \(1\pm p^{-1}\) 和 \(2,0\)，rank 2→1。Schur map 差在 norm-one \(E_{01}\) 上给同样固定 gap。若上述实际 chart 存在且非零点逼近零点，常数 gap 即与 norm/point-norm 连续矛盾；增加标签后的两标记子块仍保留障碍。

**CHECK。** 独立 Fraction 矩阵检查核验差平方、rank 和正 gap。参数不是在同一个固定 DVR 内随便画的连续路径；单点代数不证明 untilt family 的 lift、morphism 或 topology。因此原文较强的 whole-stack 结论不能当作无条件接收。

**OPEN-VALUE。** 接收完整纤维代数与“若有实际 chart，则该 scalar Gram/Schur 模型不连续”的条件推理。实际 chart 门未解决；no-go 不及 Schubert-constructible 系数、可变 specialization map、其他 correspondence 或固定精确位置的下降。

<a id="g10"></a>

## G10

**CLAIM。** 审查[原稿 G10](../../../../arithmetic-geometry/proofs/lattice-gallery.md#g10)的 finite tensor 到实际 Hecke pull–push 停点。裁定 retained-plan，类型 PLAN。

**HYP。** 只登记当前已交付和缺失对象，不把 \(m_!(q_1^*\mathcal E\,\widehat\boxtimes\,q_2^*\mathcal F)\) 的书写视作定义。

**DEP-SOURCE。** `FTA:3875–3907`；G3 的 fixed-endpoint 旗标、G5/G6 的 individual 历史 tensor，已有 IT01/C20 作为正式边界依赖使用。

**PROOF。** 独立类型核对：G3 的 \(\mathbb P^1(k)\) 和两分支 incidence 是集合/旗标对象；G5 的 tensor 只在一条已选择边词上作用。前者没有聚合到 coefficient object 的 functor，后者没有 fiberwise measure、pushforward 或 proper-support 规则。若使用上述 pull–push，必须已经定义实际系数类别、完成相对 tensor、\(m_!\)、base change 以及 unframed 稳定子 descent；正核或 finite associator 不能给这些箭头的定义。

**CHECK。** 未将抽象 prototype 名称“correspondence”升级为实际 Hecke；未把个别历史复合的结合性作为所有旗标纤维上卷积存在的证明。G6 的非忠实边界和 G9 的 radical 跳变仍需相应实际处理。

**OPEN-VALUE。** 保留对象明确的 PLAN；实际 Hecke、未 framed 完成、一般 determinant twist、全树族、终端忠实性均未取得。当前复核不新做这些接口。

本稿接收 6 项 THM、3 项 THM-COND，保留 1 项 PLAN。几何条件没有因独立复核而消失；audit_twenty_seven/GitHub 与历史稿字节未修改。
