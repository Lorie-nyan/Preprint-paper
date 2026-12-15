---
route: [A.4, A.5, C]
outcome: CORRECTION-AND-SCOPE-AUDIT
formal_record: false
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
stage: analytical-domain-and-local-comparison-extraction
audit_state: awaiting-stage-five
---

# 更正与证明范围记录

本文件记录第二、三阶段的规范更正和承重步骤限域。C01–C04 的正文保留原字节；C05–C07 为第三阶段增补。第一阶段三份冻结正文及其检查回执保持原字节；本文件对冲突措辞作明确覆盖，不改 audit_twenty_seven，不修改原论文。以下不是正式索引的升降标，也不是第五阶段的独立接收判决。

## C01 — N06 的形式 q 说明：更正第一阶段措辞

**原位置。** [规范审计](normalization-audit.md) N06 将 SJW 形式 q 说成“固定素数频率上的扰动变量”。这个限定错误。

**证据。** SJW 附录 D:331–446 的 q-series 段明确 $q=p^{-1}$；外部 CCMq24 v1 的通用 Hankel 系列也以 $q=1/p$ 取值。自然测度中素数的频率为 $\log p$，并不随此形式记号固定。基线 `A-RESONANCE-FIRST-ORDER THM` 的固定频率参数是另一个对象；`A-NO-Q-EXPANSION THM` 的多个自然参数不可微性又是另一结论。

**采用的更正。** SJW 的 q 是通用矩/Hankel q-series 的形式变量，实际单素数值为 $p^{-1}$。本次只提取形式一次/二次系数及带共同可微/全纯余项门的否证，不据此解释为固定频率响应或固定非零 q 的指标渐近。

**承载。** [渐近稿 A4–A5](../../../spectral-results/realizations/jacobi-asymptotic-gates.md)。第一阶段 N06 中错误的一句由本记录覆盖；其他规范仍按冻结项及具体稿件 HYP 使用。

## C02 — 弱加权块展开的常数系数：保留规范自由

**原位置。** SJW 附录 E:149–247 的块系数及余项门。

**证据。** $\sum n^{-3/2}|R_n|<\infty$ 允许常数余项。因此 $a_0+c$ 与 $R_A-c$ 给出同一实际 $A_n$；$b_0$ 同理。原文在该段也区分所选加权分解与逐点系数。

**采用的限域。** [渐近稿 A6](../../../spectral-results/realizations/jacobi-asymptotic-gates.md)的 $q_2$ 公式针对给定分解。要把 $a_0,b_0,q_2$ 视作唯一逐点渐近系数，须补足相应 $o(1)$ 余项条件。本项没有改变原文的带加权余项等式；只防止扩大其解释。

**后果。** 不能将任意分解中的 $q_2$ 当作临界 Euler 指数的无条件输入。$\theta=0$ 的实际解与分类仍暂缓。

## C03 — 纯无穷位实际差分误差：承载与外部输入分开

**原位置。** SJW 附录 F:584–620 给 $o_K(1)$ 实际解；固定 z 的 $O_z(n^{-1/2})$ 另引 Naboko–Solomyak, Proposition 3.2(b)。

**外部核对范围。** 本阶段尝试取得 arXiv:math/0504190 原文，页面未成功返回对应证明，故不把该命题标为已回读核准，也不让它承担交付结论。

**本稿的显示步骤。** [渐近稿 A8–A9](../../../spectral-results/realizations/jacobi-asymptotic-gates.md)沿原有振荡框架构造，保留 $\|C_n\|=O_K(n^{-3/2})$，并显式求和得有序尾积误差 $O_K(n^{-1/2})$。这是从原残差界展开的一个局部证明步骤，须随六稿参加第五阶段复核；并非声称已核准未取得的外部版本。

**限制。** 固定 $\lambda>0$、固定非实谱参数紧集的纯无穷位实际解不包含 $\lambda\downarrow0$ 一致常数，不处理真实有限 Euler 链，也不结清 `UNVER-DISCRETE-WKB-ERROR OPEN` 的完整需求。

## C04 — 迹有限部及普通迹：保持标量与算子积分的层级

**核对结果。** Connes 1998 v1, §VII 的标量截断公式、Lemma 2 的任意阶尾及 (37)–(48) 的 seminorm 路径已回读。[迹异常稿 T2](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md)只使用其标量核及固定阶段拉回。

**限制。** 普通迹平均需额外验证 $\mathfrak S_1$ 强可测、局部迹范数可积和标量/普通迹一致；这三项在 T7 列作 HYP。本阶段没有把基础文献公式的标题“Trace”当作相关普通算子迹类门已结清。

**不变状态。** `UNVER-C98-VII-TRACE-CLASS OPEN` 保持不变。强对偶商的收敛与普通连续循环上链的代数 H0 分列；没有升级为完成化的全局相对几何类。

## CHECK / VALUE

本记录采用“指出原位置 → 给证据 → 写更正或限域 → 链接实际证明 → 保留接口状态”的规则。C01 是实际第一阶段措辞错误；C02–C04 是精确范围核查，不冒称原定理被推翻。第二阶段状态及后续门见[阶段报告](extraction-report.md)。

<a id="c05"></a>

## C05 — shell 与球 dilation：补足方向和基类型对照

**原位置。** SJW J:93–123、219–241 的半径 shell 基，以及 FTA:球模型对应第二阶段 K2。

**证据与采用规范。** shell 向量 $\phi_n$ 是半径 $p^n$ 的球壳规范指标，其 shift 为 $Uf(x)=p^{-1/2}f(px)$；球向量 $b_n=p^{n/2}\mathbf1_{p^n\mathbb Z_p}$ 的 $D^{\rm ball}f(x)=p^{1/2}f(p^{-1}x)$ 沿相反方向移动。二者满足 $U=(D^{\rm ball})^{-1}$，但 shell 为正交双边基，球族不是正交基。第三阶段 H1、G2 显示此对照，第二阶段 K2 公式无需更改。自伴 Mellin 对象另记 M，不与 dilation 的 D 同名。

**范围。** 这是两份稿件接口的规范补充，不是原定理被否定。一个 shift 或测地线子空间的同构，不给 genuine type/Gram–Schmidt 三基桥。

<a id="c06"></a>

## C06 — Schubert 全空间连续性否证：保留实际测试图表门

**原位置。** FTA:3813–3865 的 `thm:schubert-specialization-obstruction`，及 7320–7387 的显式矩阵引理。

**已核部分。** 原文矩阵的 determinant、两个 invariant-factor 情形、Gram rank 和 $1-p^{-1}$ norm gap 均可直接核对。参数原文明确是 relative section，不是固定 DVR 内一条标量连续路径。

**采用限域。** [格链稿 G9](../../../arithmetic-geometry/proofs/lattice-gallery.md#g9)完整证明纤维代数，并将 whole-stack 连续性否证写作 THM-COND：须有实际 locally spatial 测试图表、lift、Grassmannian 态射，以及非零参数点逼近零点的拓扑关系。FS v4 的局部 Hecke/Grassmannian 和 Schubert 类型已回读，但本阶段未取得该**具体图表**的构造证明；不能将标准分层名称当作此门已经核准。

**后果。** 无条件的 norm/rank 计算可使用；跨层 scalar norm-continuous 模型的否证须携带所列前件。没有断言图表不存在，也没有本次记录补做几何研究。该门留给第五阶段承重复核或另行授权的原证补全，不影响 G1–G6 和 audit_one–audit_four 的提取。

<a id="c07"></a>

## C07 — restriction image：前代数有界性不构造非平凡边界

**原位置。** FTA:5525–5579 的 $\mathcal R_S$ 与 quotient bornology。

**定义核对。** 有限 S 的非零 locus 稠密，连续 Bruhat–Schwartz 函数限制到其上为单射；把靶**定义为限制像**并赋商 bornology 后，得到的是与原系数空间的 bornological 同构。逐系数 crossed product 同样成立，见[相对稿 audit_two](../../../arithmetic-geometry/proofs/relative-comparison.md#audit_two)。

**采用限域。** 本项保留原文“有界前代数映射”结论，同时明确其设计性：它没有给独立 weighted open algebra、非平凡 restriction kernel 或目标 completion 的延拓。不能据此宣称获得了几何边界或 $[\tau_S]$ 的 groupoid 来源。

**后果。** audit_three 的 completed pair 与相对 cone 继续保留实际对象/延拓 HYP；普通 cochain cofiber、global cyclic-module 和 Picard pair 的类型仍分开。本项是直接定义审计，不是新的比较构造。

第三阶段总范围及检查见[局部与比较报告](local-comparison-report.md)。

<a id="c08"></a>

## C08 — 符号非零性：减轻证书依赖，严格负密度保留证据门

**阶段与原位置。** 本条是第四阶段的依赖整理；此前 C01–C07 保留原字节。FTA:5285–5290 用一个已认证负有限块证明 $g_\psi$ 非零；第一阶段计划/台账相应把非零性和严格负密度一起放进证书条件链。

**直接证据。** 同一原文 FTA:4563–4576 已证明每个非零 archimedean lag 严格为负；FTA:4473–4479 的有限位一阶系数为 $-Lr<0$。因此对固定正实偶 bump，$\widehat g_\psi(1)=a_1^\infty-Lr<0$，已经解析地保证符号非零。

**采用的分层。** [密度稿 D2](../../../weil-operator/supplements/signed-inertia-density.md#d2)以这个立即推论证明非零实解析符号和有限零集；[D3](../../../weil-operator/supplements/signed-inertia-density.md#d3)的三序列符号计数比例极限因此不依赖缺失数值包。比例中的 $\rho_-$ 此时只知非负。$\rho_->0$、实际开放负弧和负计数的严格正线性密度仍走[D4](../../../weil-operator/supplements/signed-inertia-density.md#d4)的严格有限负方向前件；两项 bump 的具体承重证据尚未取得。负 Fourier 系数绝不自动推出函数取负值。

**后果与边界。** 原文条件证明有效；本条不是推翻它，而是把一个多余的非零性前件去掉。冻结台账和规范正文没有回写，实际使用本条覆盖其较保守的依赖表述。没有认证任何新数值行、生成密度小数或大 N 有效起点，也没有扩大到全素数/全局 Weil 型。此局部推论与三稿一并等待第五阶段独立复核。


## 第五阶段：独立复核后的更正与引用锚点

以上 C01–C08 全部保持原字节；其末尾“待第五阶段”的措辞为历史快照。三名用户授权的新上下文子代理已完成对抗复核，当前逐项范围见 [accepted-content.md](accepted-content.md)。以下记录仅覆盖本独立提取包的使用口径，不修改原论文、audit_twenty_seven 或正式索引。

为使累计包的更正链接有稳定锚点，以下引用入口对应上文同名的历史记录，并不新增七条更正：

<a id="c01"></a>

**C01 引用入口。** 形式 q 是通用 q-series 的变量，实际单素数值为 p^-1，不能读为固定素数频率响应。原完整记录保留在上文 C01。

<a id="c02"></a>

**C02 引用入口。** 弱加权余项允许常数重新分配；常数项唯一性另需逐点余项门。原完整记录保留在上文 C02。

<a id="c03"></a>

**C03 引用入口。** 未取得的 Naboko–Solomyak 版本不承重；实际差分误差使用稿内显示步骤及独立复核。原完整记录保留在上文 C03。

<a id="c04"></a>

**C04 引用入口。** 标量有限部与普通迹积分的迹类、可测、可积门分开。原完整记录保留在上文 C04。

<a id="c05"></a>

**C05 引用入口。** shell、球 dilation 和 Mellin 坐标按各自规范使用，不能互換方向或基。原完整记录保留在上文 C05。

<a id="c06"></a>

**C06 引用入口。** 精确两标签 Gram 跳变可证明；whole-stack 否证仍需要具名实际测试 chart、lift 及特化前件。原完整记录保留在上文 C06。

<a id="c07"></a>

**C07 引用入口。** 稠密 locus 限制像配商 bornology 得到前代数同构，未构造独立完成化靶或非零边界。原完整记录保留在上文 C07。

<a id="c09"></a>

## C09 — K6 的精确相位极值：实预测值与复预测值分列

**原位置与问题。** [球核稿 K6](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k6)在未声明 C 为实数时写出全相位轨道精确式。其最小最大误差下界正确，但所写精确式不能用于任意复预测器。

**反例和正确式。** 令 $a=2rAB>0$、$C=u+iv$。取 $C=ia$，原右端 $a+|C|=2a$，实际最大距离为 $\sqrt2a$。一般应为

$$
\sup_\varphi|a\cos\varphi-C|
=\max\{|a-C|,|-a-C|\}
=\sqrt{(a+|\Re C|)^2+(\Im C)^2}.
$$

范数到固定点在实线段上的函数为凸函数，最大值在两端；端点平方距离给出后一等式。仅在 $C\in\mathbb R$ 时退化成 $a+|C|$。对所有复 C 的最小最大误差仍恰为 a，C=0 取得；两端三角不等式已经给出相同下界。

**裁定。** 按正确复值公式接收 K6 的相位信息否证和原下界；若沿用原精确式，须显式限 C 为实值预测器。不扩大为所有 HN、divisor 或系数载体相位盲。独立回读、反例和推导见 [K6 复核](reviews/local-overlap-and-precision.md#k6)。

<a id="c10"></a>

## C10 — H6 的离散紧诱导分支：补紧开与光滑核门

**原位置与问题。** [Hecke 稿 H6](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h6)仅声明紧子群，却在卷积分支取其 Haar 体积为 1、使用离散左陪集 Hilbert 模型，并以有限行列和证明有界性。这些步骤不能从紧性推出。

**检查。** 在非离散 Mp2(Qp) 中取子群为覆盖核 μ2，type 为 sign，即满足原中心假设；但该有限紧子群的 ambient Haar 质量为 0，不能归一化为 1，陪集商也不离散。这反驳的是原离散模型证明所使用的前件，不声称任意连续诱导模型的积分都不可能。

**采用的分列。** 普通双不变和 genuine 中心反变同时成立则核恒零，这一中心检验保留为 THM，只需原中心假设。左紧诱导离散模型、卷积有界和 Hermitian 核自伴的分支，仅在子群紧开、type 为光滑有限维酉表示、核局部常值紧支撑且等变/Haar/伴随规范相容时条件接收为 THM-COND。紧开使陪集离散，紧支撑核落在有限双陪集，每个双陪集再分为有限陪集；矩阵行列和于是有统一有限界。

**后果。** 原仅紧子群的无条件卷积分支不予接收。无界 number direction 的核心、affiliation、自伴域和 genuine B2 仍不由这个有界核分支给出。独立复核及两个不同证明类型见 [H6 复核](reviews/local-hecke-candidate-gates.md#h6)和准入清单 H6 行。

<a id="c11"></a>

## C11 — Z4 的正谱引用：补明 even 载体的实际检查

**原位置与来源限度。** [零参数稿 Z4](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z4)从 Connes–Moscovici v1 的全 L2 双侧谱断言转入固定 Hermite–Jacobi 载体。该文 Theorem 2.6(iv) 的全空间陈述本身不能单独替代 even 子空间的正谱检查。

**同源域内的检查。** 在经典物理 even 载体取非零实偶平滑 cutoff χ，支撑严格位于 (-a,a)，令 $u_m(x)=\chi(x)\cos(mx)$。它属于该自伴实现中的最小测试域。由于支撑上 $a^2-x^2$ 有正下界，二次型中的导数项满足

$$
\int (a^2-x^2)|u_m'(x)|^2dx
=\frac{m^2}{2}\int(a^2-x^2)\chi(x)^2dx+o(m^2).
$$

范数平方趋于 $\|\chi\|^2/2>0$，势项在此支撑上有界，所以 even 载体 Rayleigh 值向正无穷发散。原有酉/正比例和常数位移识别保持“正谱非零”，因此其负谱投影到 I 的范数差为 1。这里仅核正谱非零和已声明的拓扑后果，不重复全经典谱分类。

**裁定。** Z4 的抽象反例及实际零端拓扑结论均保留 THM；实际分支引用时连同 [Z4 独立复核](reviews/zero-parameter-domain-and-limit.md#z4)的 even 域检查，不仅引用全 L2 定理一句。未声称实际族具有范数预解零端极限，也不将其搬至一般有限位链。

<a id="c12"></a>

## C12 — H8 参数范围与 D2 常数名：来源恢复及记号消歧

**H8。** [二进位相位表](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h8)实际使用 $b\in\mathbb Z_2$；非零 b 的分解 $b=2^\nu u$ 因而有 $\nu\ge0$。原文 SJW J:588 明列这一范围，提取稿 HYP 漏写。相位表及其中“两相位相等当且仅当 $b\in8\mathbb Z_2$”按此整参数范围接收，b=0 单列；$n(1)$ 的实际泄漏与 splitting 整项符号无关的结论不变。未据该表判定非整参数的完整相位函数，见 [H8 复核](reviews/local-hecke-candidate-gates.md#h8)。

**D2。** [密度稿 D2](../../../weil-operator/supplements/signed-inertia-density.md#d2)指数 Fourier 上界的常数与 B1 的固定 bump 归一化常数同写 C_ell。实际引用将前者写为 $C_{\mathrm{exp},\ell}$，后者仍为 $C_\ell=(\ell I_0)^{-1/2}$；二者不是同一个数。此消歧不改变任何估计或证明类型，见 [D2 复核](reviews/signed-inertia-density.md#d2)。

## CHECK / OPEN / VALUE：此轮更正的传播

新增 C09–C12 对应明确的公式、前件或引用覆盖问题；它们不重写历史稿件。当前引用须以逐锚点准入表及适用更正为准。C08 已在独立压缩审阅中核准：解析符号非零/零集/比例极限不依赖数值包，严格正负密度仍保留同模型严格负方向门。数值 CA 仍为零，正式语料状态和原文不变。
