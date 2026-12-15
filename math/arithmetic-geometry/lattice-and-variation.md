# 格、系数与测试对象的变化

同一个支撑、总次数或粗 Newton 资料可以对应不同的格链、相位或测试对象。本文保存这些信息损失的明确反例，同时区分原子测度的总变差、Schwartz 拓扑和不同完成化。它们说明某些遗忘资料不足以构造所需比较，不是否定所有保留更多资料的实现。

[局部球核](proofs/local-overlap-and-precision.md)给出 Poisson 状态、有限三对角逆、两端修正以及相位反例；[格链与分层下降](proofs/lattice-gallery.md)保存固定端点两步/三步旗标纤维、有限完全正复合和精确 strata 的下降证明；[标度刚性](proofs/scaling-rigidity.md)保存稠密标度下的凸函数及 Radon 测度分类。

所有证明的旧来源和本次提取行段列于 [sources.json](sources.json)；本次整理不提升独立复核状态。


## 固定几何点的格

### HYP：固定几何点与格类型

在一个几何 degree-one Cartier 除子处固定

\[
K^+=B_{dR}^+,\qquad K=B_{dR}=K^+[1/\xi],\qquad
K^+/\xi K^+=C^\sharp.
\]

\(K^+\) 是该点的完备离散赋值环，\(\xi\) 为 uniformizer，\(C^\sharp\) 为 untilt 残域。取基 \(e_1,e_2\) 及起点 \(L_0=(K^+)^2\subset K^2\)。采用**向外扩大格**的相对位置约定：\(\xi^{-a_1}K^+e_1\oplus\xi^{-a_2}K^+e_2\) 相对 L₀ 的位置为 \((a_1,a_2)\)、\(a_1\ge a_2\)。交换扩大/缩小约定会翻号，不影响两格不同的结论。

此处是一个固定几何点的 GL₂ 格计算；没有把所有 perfectoid 家族上的格分类或 descending source 宣告完成。degree 指行列式的相对修改 degree，不指没有指定度量的全局算术 degree。


## GL₂ 两步修改及 tensor 次数

### HR01：两次 degree-one 修改的相对位置反例

**CLAIM。** 原文固定同一第一次修改

\[
L_1=\xi^{-1}K^+e_1\oplus K^+e_2.
\]

第二步取以下任一项：

\[
\begin{aligned}
L_{2,a}&=\xi^{-2}K^+e_1\oplus K^+e_2,\\
L_{2,b}&=\xi^{-1}K^+e_1\oplus\xi^{-1}K^+e_2.
\end{aligned}
\]

每条链 \(L_0\subset L_1\subset L_{2,*}\) 的两个步骤均为位置 \((1,0)\)。复合相对 L₀ 的位置分别是 \((2,0)\)、\((1,1)\)，支撑相同、行列式 degree 都为2。

**证明。** 第一商 \(L_1/L_0\cong C^\sharp\)。以 \(\xi^{-1}e_1,e_2\) 为 L₁ 的基，a 的第二步扩大第一方向，b 的第二步扩大第二方向；两种第二商都为 \(C^\sharp\)，所以各步 degree 均为1。相对 L₀ 的基表达直接给上述两个位置。更具体地，复合商为

\[
L_{2,a}/L_0\cong K^+/\xi^2K^+,
\qquad
L_{2,b}/L_0\cong(K^+/\xi K^+)^2.
\]

后者被 \(\xi\) 杀死，前者不被 \(\xi\) 杀死，因此不是相同格修改类型。两格的 \(\bigwedge^2\) 都是 \(\xi^{-2}K^+(e_1\wedge e_2)\)，故 determinant 和总 degree 不能区分它们；使用同一个 \(\xi\) 使支撑也相同。

原文还指出，固定 L₀ 的一次 \((1,0)\) 扩大相当于选 \(C^\sharp{}^2\) 中的一条线，参数为 \(\mathbb P^1(C^\sharp)\)。GL₂ 对此传递作用且空间不止一个点，没有不依赖额外资料的 GL₂ 不变方向。这一有限观察解释第一步本身也不能由一个未 framed 的除子点自动选出。

**否定范围。** 输入若只保留“同一 degree-one 支撑、两步各 degree-one、复合 determinant degree2”，两条链完全相同；输出格却不同。因此这类遗忘资料不能唯一恢复顺序复合。允许输入保留链、方向、格或旗标的实现不在反例所否定的范围。也没有由此声称所有算术高秩对象不存在。

### HR02：tensor degree 与 dual 的两条限制

**原文计算。** 对同底修改 \(M=(E_0,E_1,\alpha)\)、\(N=(F_0,F_1,\beta)\)，要求各修改前后有相同固定秩 r、s。设 \(\delta(M)=\deg E_1-\deg E_0\)，则原 (112) 使用 determinant 恒等式给

\[
\delta(M\otimes N)=s\delta(M)+r\delta(N).
\]

**证明。** \(\det(E\otimes F)\cong(\det E)^{\otimes s}\otimes(\det F)^{\otimes r}\)；分别对修改前后取 degree 后相减即为该式。普通 tensor 中“degree 相加”的规则对秩一片段成立，不能直接复制到高秩。该标准恒等式只是原反例的规范背景，不单列新 determinant 定理。

**运算类型。** FD03 的 \(\star\) 先扭转第二个 elementary line modification，才是它所陈述的顺序合成；两个高秩 modifications 的 raw tensor 不是两步 lattice chain 的 convolution。Hecke push-pull/fusion 又是别的范畴运算，不能只靠相同记号把它们等同。

**dual 边界。** 线修改的 ordinary dual 给 \(m_D^\vee=m_{-D}\)。若要算术 sharp 对应 \(R(A^\sharp)\cong R(A)^\vee(1)\)，Tate twist 及其 normalization 必须由 source 独立提供。特别是若源单位被 sharp 固定而函子保单位，这个公式会要求靶单位同构于其非平凡 Tate twist；在所选 FF 几何点的 degree 规范下 \(\mathcal O\) 与 \(\mathcal O(1)\) 不同，不能作为自动结论。这里核的是这套额外要求的一致性，非否定任何带不同单位/duality 的方案。

### HR03：高秩 exact realization 的未证接口

原 construction problem6.5 需要一个实际构造的源 \(\mathcal C_{\rm arith}\) 与实现 functor，不能只将 Div¹ 的集合对应改称为它。

| 所缺资料 | 本反例为何使它必要 | 当前判决 |
|---|---|---|
| 源对象、非可逆态射和 exact 序列 | 点/除子资料没有指定线性态射或允许的扩张 | 未构造；M32 暂缓 |
| 指定 \(B_{dR}^+\) 格、framing 与旗标 | HR01 的方向及两种第二步不能由 determinant 选择 | 未从算术源取得 |
| relative position 与顺序 composition | 同支撑/degree 不区分 \((2,0)\) 和 \((1,1)\) | 必须保留，不能降成一个 degree |
| 家族、pullback、v-下降和公共态射 | 几何点格计算不验证全族 functor | 独立 CC family 比较仍未证 |
| exact 靶的 enlargement | FS 来源给群胚/stack；加非可逆箭头和 exact 公理须另核 | FD04 限缩保留 |
| monoidal/convolution 约定 | raw tensor 有秩权重，顺序修改与 fusion 类型不同 | 先指定真正需要的运算 |
| ordinary/Tate dual 及单位规范 | 普通逆除子不自动携带 Tate twist | 未实现 |
| 饱和子对象和稳定性比较 | 一条格链不建立算术子对象到 FF 饱和子丛的比较 | 原 target6.9 仍未证 |

这些是具体应用所需的额外资料，尚未由本稿构造。


## 系数对象与范数约定

### HYP：数据、基底和三种张量

固定非零无扭秩一群 \(L_D\subset\mathbb Q\)，有限处除子系数取 \(n_p\in\mathbb Z\cup\{+\infty\}\)，只有有限多个负系数。阿基米德数据为实线性化 \(V_D=L_D\otimes_{\mathbb Z}\mathbb R\cong\mathbb R\) 上的有限半范数

\[
\nu_D(x)=\lambda_D|x|,\qquad 0\le\lambda_D<\infty.
\]

这里允许零半范数；不允许以 \(0\cdot\infty\) 代替已定义的有限乘积。原文半径 \(R_D=\lambda_D^{-1}\) 只在 \(\lambda_D>0\) 时使用。

| 运算 | 类型 | 本稿使用范围 |
|---|---|---|
| \(L_D\otimes_{\mathbb Z}L_E\) | 整数模张量，乘法像在 \(\mathbb Q\) | 秩一群加法；复用现有记录 |
| \(V_D\otimes_{\mathbb R,\pi}V_E\) | 实向量空间的射影半范数张量；分解变量为实向量 | CB03 的等距计算；可再限制到整数群像 |
| \(\mathcal O(D)\wedge_{\mathcal O}\mathcal O(E)\) | 固定闭单位球 Γ-模层的相对 smash/coequalizer 后层化 | CB04 的反例，使用普通有限型 Arakelov 来源 |
| \(M_D\otimes_A^{\mathbf L}M_E\) | 拟定径向稳定系数范畴中的导出相对张量 | (82) 的待证比较；不是前两行的同义符号 |

CB01、CB03、CB05、CB07 在除子数据上表述，不依赖把原文 (68) 的张量局部化认作 CC26 的 literal 交式。需要全层时须另指定有限开集截面及结构层作用；M16/N05/C01 的警报继续适用。

### DEP / SOURCE：复用项与实际前提

原 PDF 身份见 [source-record.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/source-record.md)；固定外部原件及哈希见 [source-verification.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/source-verification.md) S04–S05、S12、S16；对象字典见 [normalization-audit.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/normalization-audit.md) N05–N06、N11。

| 输入与 audit_twenty_seven 状态 | 本稿用途与边界 |
|---|---|
| `CC26-P2.7` `THM` | [CC26 v1](https://arxiv.org/pdf/2602.15941v1)，Prop 2.7/2.9：秩一群张量表示除子加法；不再输出同一代数证明为新增成果 |
| `CC26-T3.4` `THM` | 同原件 pp.18–19：\((L_a,|a_\infty||\cdot|)\) 模空间。是度量除子/主同构背景，不是单位球强张量 |
| `B-NO-MEASURABLE-THETA` `THM` | 松弛有限处有效性及指定乘积测度的结果；零测真子集不被排除。有限正半径标量阈值复用既有 effectivity 承载 |
| `B-RR-KAPPA-MISMATCH` `THM` | 只相对于指定 CCM 字典比较 CC 与 vdGS 的典范类；不宣称两篇原文矛盾 |
| `B-TOPOS-MISMATCH` `THM`、`UNVER-NONFINITE-SITE` `OPEN` | 前者限于既定未 framed topos 与 D1–D6 的冲突；不排除 CB06 所需的新 ringed stack/site |
| CCGamma v2 | [1502.05585v2](https://arxiv.org/pdf/1502.05585v2)，P6.3 p.20、P6.4 p.21、audit_six_point_five p.22：普通单位球与无理边界、非幺元 strict-ball 修订 |
| CCRR v2 / vdGS v3 | [CCRR](https://arxiv.org/pdf/2205.01391v2)，P A.5/Thm 5.3；[vdGS](https://arxiv.org/pdf/math/9802121v3) §3：只在原对象范围复用 |
| 本次补核的标准输入 | [Stacks 0656](https://stacks.math.columbia.edu/tag/0656)，Def 15.76.1/Lem 15.76.3；[Stacks 0FNP](https://stacks.math.columbia.edu/tag/0FNP)，Lem 15.128.3：普通环的完美模定义和 D(R) 可对偶判据。是审计辅助来源，不是原论文明确列出的引用 |


## 有理球、完成 tensor 与对偶边界

### CB01：固定球、态射与完成会丢失什么

**CLAIM / HYP。** 原文 p.25 的单位对象标量球为 \(\{-1,0,1\}\)。其通常加法不是内部总运算：\(1+1=2\) 出球。若把它解释成普通加性对象并保留通常 codiagonal，总加法已经改变了原部分运算。

**证明。** 原文逐一比较三种态射。收缩映射保持球，但两个收缩之和一般不再收缩；等距映射保留度量，但等距态射集不成为加法 Hom 群；全体有界群同态的 Hom 可以相加，却把所有正 rescaling 视为同构：

\[
(\mathbb Z,\lambda|\cdot|)\cong(\mathbb Z,\mu|\cdot|),\qquad \lambda,\mu>0,
\]

由恒等映射及其逆分别采用有界常数 \(\mu/\lambda\)、\(\lambda/\mu\)。因此，若度量尺度有用途，不能只记录这个底层加性范畴的同构类。

欲在普通整数模范畴保留自然包含，原文要求同时容纳其余核：

\[
0\longrightarrow\mathbb Z\longrightarrow p^{-1}\mathbb Z
\longrightarrow\mathbb Z/p\mathbb Z\longrightarrow0,
\qquad \mathbb Z[1/p]/\mathbb Z\cong C_{p^\infty}.
\]

秩一无扭对象本身不足以容纳这些序列的余项。这里是对保留这些指定序列的要求，不是对任意可能 exact 结构的全称否定。

最后，先做 \(L\otimes\mathbb R\) 再按有限正半范数分离完成，会只剩一条实线；零半范数的分离完成为零。**该操作不是离散群 \(\mathbb Z\) 本身的度量完成。** 原文所批评的是立刻实线性化并分离完备化的擦除效应，不是“所有群完备化都擦除有限处数据”。

**判决。** 提取以上具体限制。原文 additive shadow 的 strict kernel–cokernel exact 结构没有在本稿被提升成已建立的全局系数范畴。

### CB02：径向候选及 Ind 边界

**原文类型。** 半径偏序 \(\mathcal R=\mathbb R_{\ge0}^{\rm fin}\) 的幺半运算为乘法、单位为1。对数据纤维定义

\[
B_D(r)(n_+)=\{(x_i)\in L_D^n:\ \sum_i\nu_D(x_i)\le r\}.
\]

原文在含无穷位的开集采用此条件，在有限处采用所选 \(L_D(U)\)。球随半径增大而包含，乘法给 \(B_D(r)\wedge B_E(s)\to B_{D+E}(rs)\)。无穷处 \(r=0\) 的球在正半范数时只含零，在零半范数时含全部元组；不是两个退化约定可互换。

**证明。** 秩一群的有限元组共处一个循环子群，所以原文 (77) 的数据纤维是循环子群球的过滤并。对固定有限元组及 \(r=1\)，取充分小的 \(\lambda>0\) 使 \(\lambda\sum_i|x_i|\le1\)，得到 (78)

\[
B_{(L,0)}(1)=\varinjlim_{\lambda\downarrow0}B_{(L,\lambda|\cdot|)}(1)
\]

在 Γ 元组层成立；箭头方向是半范数减小、球增大。此有限元组论证没有证明稳定化、导出张量或 tolerance 上同调交换该 colimit。

原文继而提出 simplicial Γ-层的稳定局部化、径向 functor category 的 Day convolution、谱化及 hypersheafification 后的 \(A,M_D\)，并定义

\[
\mathcal C_{\rm gen}=\operatorname{Loc}^{\otimes}
\{A,M_D:D\text{ generalized}\}\subset\operatorname{Mod}_A(\mathcal V_{\mathcal R}).
\]

**待核接口。** 这是相对于所选径向 realization 的候选定义。原文没有完成其层有限处兼容性、全部模型/单子结构及与原 tolerance 理论的比较；尤其没有证明

\[
M_D\otimes_A^{\mathbf L}M_E\longrightarrow M_{D+E}
\]

为等价。本稿只提取定义规格与数据层的过滤边界；M18 仍暂缓，不用“最小”这个定义性称呼代替实现证明。

### CB03：射影半范数的原计算

**CLAIM / HYP。** 在 \(V_D\otimes_{\mathbb R}V_E\cong\mathbb R\) 上，采用原 (79) 的实向量分解

\[
\nu_\pi(z)=\inf_{z=\sum_i x_i\otimes y_i}
\sum_i\nu_D(x_i)\nu_E(y_i).
\]

乘法坐标下 \(\nu_\pi(z)=\lambda_D\lambda_E|z|\)，包括一因子半范数为零的情形。通过复用的整数群同构，可以把这个半范数限制到 \(L_{D+E}\) 的像。

**证明。** 对每个有限实分解，三角不等式给

\[
\lambda_D\lambda_E|z|
\le\lambda_D\lambda_E\sum_i|x_i||y_i|
=\sum_i\nu_D(x_i)\nu_E(y_i).
\]

取 inf 得一侧。实张量空间里 \(z\otimes1\) 的纯张量表示给反向不等式。若任一 \(\lambda=0\)，每个表示的代价为零，两侧同为零。

底层 \(L_D\otimes_{\mathbb Z}L_E\cong L_{D+E}\) 的原证用有理化后的一维同构、无扭平坦性及 valuation 界的分拆；其同结论已有 CC26-P2.7/Prop 2.9，本稿引用即可。**上面的纯张量反向论证位于实线性化空间，不能把实向量 z、1 无说明地当作两个整数群中的允许因子。** 也没有证明任何固定球满射或 (82) 的导出等价。

**判决。** M20 接收为明确基底的半范数原计算；三种张量的误混登记 C11。

### CB04：无理半径的固定闭球反例

**CLAIM / HYP。** 取普通 Arakelov 除子，有限部分平凡，闭球半径 \(R_D=\sqrt2\)、\(R_E=1/\sqrt2\)。两因子的底层有限处群为 \(\mathbb Z\)；在涉及有限处局部化的邻域中代表元仍为有理数。目标半径为1，因此目标 \(1_+\) 的边界元素1存在。

**证明。** 对原相对 smash 的一个有限代表，两组有限有理元组的绝对值总质量 A、B 是有理数。球条件给 \(A\le\sqrt2\)、\(B\le1/\sqrt2\)；由于端点无理，二者严格。乘积元组的总质量至多 AB，Γ pushforward 的求和由三角不等式继续保持此界。所以像的标量绝对值严格小于1，不能为1。相对 coequalizer 只识别代表，不增加一个无有限代表的新边界元素。层化也不能消除此无穷位的局部障碍。

这里保留原文有限代表论证；完整普通层 multiplication 的版本与 exceptional case 直接复用 [CCGamma v2 P6.4](https://arxiv.org/pdf/1502.05585v2)，PDF p.21。结论所否定的是**无条件固定闭单位球强张量兼容**，即使两因子非退化也失败；不是否定 CB03。

**修订边界。** CCGamma v2 Remark6.5，PDF p.22，以 \(\mathcal O_\varepsilon\) 的严格球建立另一种乘法规则。它非幺元，并丢掉边界截面；不能默默以该理论替换闭球的单位对象。该反例的数学作者归属是 Connes–Consani，添加价值是把其精确限制纳入语料的系数审计。

### CB05：广义标量、指定主平凡化与自同构商

**复用规范。** 完成主对象是

\[
P(q)=(q^{-1}\mathbb Z,|q||\cdot|),\qquad q\in\mathbb Q^\times.
\]

乘 q 给它与单位对象的等距同构；与 D 相加后，群为 \(q^{-1}L_D\)、半范数为 \(y\mapsto\nu_D(qy)\)，故全部半径球一同对应。这是 M22 的完成主同构复用，不新增同一主不变定理。

**CLAIM / HYP。** 原 Prop 5.15 取非零标量 \(s\in L_D\)、\(\nu_D(s)\le1\)，并以带平凡化的数据而不是仅同构类定义

\[
E_s=D+P(s)=\bigl(s^{-1}L_D,\ y\mapsto\nu_D(sy)\bigr).
\]

标量的选择与“有效 E，加上指定的主平凡化 \(E\cong D+P(s)\)”相对应；忘掉指定平凡化才取 \(\operatorname{Aut}_{\rm iso}(D)\) 的作用商。

**证明。** 有效有限部分要求 \(\mathbb Z\subset s^{-1}L_D\)，恰等价于 \(s\in L_D\)。有效无穷部分要求新半范数在1处不超过1，恰为 \(\nu_D(s)\le1\)。乘 s 是所带等距平凡化，反向读取该指定有理标量恢复 s。等距自同构改变平凡化而保留其同构类，因此需要商，不能以 coarse divisor class 代替带资料对象。

非零有限半范数时，等距有理缩放仅有 \(\pm1\)。在原文的零半范数边界例 \((\mathbb Z[1/p],0)\)，自同构为 \(\{\pm p^n:n\in\mathbb Z\}\)，不能把非退化的 \(\pm1\) 商机械沿用到所有边界。

**Γ 范围限制。** 此论证只读取 \(1_+\) 的非零标量。一般 \(n_+\) 元组受总质量约束，而 Γ 态射可取分量、相加或产生零分量；原文没有构造与全部这些态射自然相容的“元组到一个有效除子”映射。保留其接口警告，**不把尚未给出的全 Γ 不存在性证明另标已证定理**。有限正半径标量计算仍按 M23 复用。

### CB06：普遍系数和相对对象的断点

**原文形式式。** 若已给定 ringed stable topos 中的 \(j:\eta\to\mathscr P\) 和系数 M，可定义

\[
R\Gamma_{\rm rel}(\mathscr P,\eta;M)=
\operatorname{fib}\bigl(R\Gamma(\mathscr P,M)\to R\Gamma(\eta,j^*M)\bigr).
\]

它按定义给纤维三角；杯积至多先得到相应 lax 结构，不自动给 Künneth 等价。

**未证接口。** 原文的 \(\mathcal O(D)\) 所在 Spec Z，与 framed Picard pair \((\mathscr P,\eta)\) 不是一个底；同构类集合也不提供 universal family。原文 pp.29–30 要求首先构造带环 Picard stack/site、真正的 \(\eta\) 态射、Spec Z 与该底之间的系数路由、具有指定纤维 \(M_D\) 的普遍径向 Γ/谱模，以及自同构的下降。没有这些对象，形式 fiber 不能读作 C3 的几何构造已完成。

行列式还要求所得相对复形 perfect，并保留所需度量。在有限循环格 \(a\mathbb Z\)、\(\lambda>0\) 的传统对象上，\(-\log(\lambda|a|)\) 是给定 covolume 的读数；非循环稠密群没有同一格 covolume，零半范数不能给有限 determinant datum。原 (92)–(93) 的底层局部化/模 p 描述至多属于整数模；它丢失阿基米德过滤，不是该 Picard 相对对象的 proper/Beck–Chevalley base change。涉及原 (68) 的全层解释继续受 M16 暂缓约束。

**判决。** M25 的价值是把源、靶、系数、公共底和必要下降逐项写清；不补造这些资料。原 C3.7、(82)、tolerance 比较仍未证。

### CB07：广义边界的完美性与对偶限制

**原证提取：普通 Hom。** 对 \(f:\mathbb Z[1/p]\to\mathbb Z\)，设 \(a=f(1)\)。每个 n 有 \(a=p^nf(p^{-n})\)，故 a 被所有 \(p^n\) 整除，a=0；再由 \(p^nf(p^{-n})=0\) 得 f=0。原 (94) 因此成立。

**必须保留的跃步。** 普通 \(\operatorname{Hom}=0\) 不单独推出 \(R\operatorname{Hom}=0\) 或 D(Z) 不可对偶。为核对原文随后“不完美/不可对偶”的结论，本次明确补核两个标准输入：完美模具有有限长度的有限投射分解；D(R) 中可对偶当且仅当完美，出处为上列 Stacks 0656/0FNP。\(\mathbb Z[1/p]\) 的有限生成集只能产生具有有界 p 分母的元素，因此它非有限生成、非完美，从标准判据得 D(Z) 中不可对偶。此补来源是**审计支撑**；原文只写了 Hom 计算及一句结论，不能声称它已写出完整导出论证。也不否定换底到 \(\mathbb Z[1/p]\) 后它作为新底的单位。

**原证提取：实商。** \(\mathbb Z[1/p]\) 在 \(\mathbb R\) 稠密且不闭，商拓扑 \(\mathbb R/\mathbb Z[1/p]\) 非 Hausdorff。其连续圆值角色拉回到实线后在稠密子群上为1，连续性使其恒为1；连续角色对偶平凡。原 CCRR P A.5 的紧性/闭像机制不直接适用该对象。这不是对所有替代拓扑的否定。

**原证提取：零半范数。** 非零实线性泛函 \(\ell\) 在 \((\mathbb R,0)\) 上没有有限极半范数：不存在有限 C 使 \(|\ell(x)|\le C\nu(x)\)。若把对偶也人为赋零半范数，则非零 evaluation 到正半范数单位不能有界。故传统有限度量对偶不可这样延拓。

**K-D 的类型。** 原除子类只允许 \(+\infty\)、有限负支集和有限非负半范数。\(+\infty[p]\) 的形式负项为未准入的 \(-\infty[p]\)；无限正支集翻号产生无限负支集；零半范数无有限倒数。因而全边界上未经重新定义的 K-D 甚至不闭合于原对象类。

**已知对偶复用。** 原文 (95) 的 CCRR Thm5.3 针对有限支集、有限正半径的 ordinary Arakelov 对象，\(K=-2[2]\)，靶为带 \(1/4\) tolerance 的圆值模。该结论不等于 Picard-relative derived duality、行列式公式或全广义边界的 Serre 对偶。CC 与 vdGS 的对象差异按 B-RR-KAPPA-MISMATCH 复用。

### CB08：四个规范读数

| 数据 | 原文校准 | 排除的误读 |
|---|---|---|
| D=0 | \(L=\mathbb Z\)、\(\nu=|\cdot|\)，Γ 球仅0与 \(\pm e_i\) | absolute tolerance 的维数不计算 Picard-relative 上同调 |
| D=[p]，无穷分量平凡 | \(L=p^{-1}\mathbb Z\)、\(\nu=|\cdot|\)，标量球有 \(2p+1\) 元，degree=log p | 不是带半范数 \(p|\cdot|\) 的完成主对象 P(p) |
| P(q) | \((q^{-1}\mathbb Z,|q||\cdot|)\)，球标量为0与 \(\pm q^{-1}\)，等距单位，degree=0 | 只写有限主部分会漏掉无穷因子 |
| \((\mathbb Z,0)\) | Γ 球为全部整数元组；与 \((L,\nu)\) 的数据张量为 \((L,0)\) | metric-absorbing 不是群张量为零；不在传统有限对偶/行列式范围 |

这些是已有对象的规范检查；没有新增有效性、主不变或 RR 定理。

### CHECK：原证核对与仍缺的工作


## 半局部测试代数、cutoff 与总变差

### HYP：共同规范

固定 \(S=\{2,\infty\}\)，采用原论文正作用规范；\(\nu(g)=|g|>0\) 是算术 module。Haar 测度取单位因子的概率测度与 \(dr/r\) 的乘积。sharp 反线性，Hermitian 型第一变量线性。所有测度、函数和算子的源/靶须按下文指定；“trace class”在 CCM 一端指所引 Meyer/CCM bornological 意义，不能直接改为 Hilbert 迹类。

规范审计 N02/N03/N07/N08 与更正 C02/C06/C08 控制本文。原页面 p.41–42 的共轭已视觉核对：抽取文本遗漏横线不构成文献公式的更正。与 audit_twenty_seven 逆作用模型的转换须同时反演作用、Mellin 角色和乘子，不能只移动指数。

### DEP / SOURCE

| 输入 | 复用处与边界 |
|---|---|
| 原论文 pp.40–44，(133)–(153) | SC01–SC06 原证及对象定义；PDF 身份见 [source-record.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/source-record.md) |
| `CCM07-T4.16` `THM`；S02 v1 pp.24–25 | 平滑积分作用的原核型迹及全部谱迹项；不提供 coset/atomic 的全局逐点作用 |
| `CCM07-P7.2` `THM`；S02 v1 pp.30–31 | 分布对应及 degree/codegree 字典；实际 `hyp` 为 `CCM07-P6.2`，不是半局部几何已经存在 |
| `C98-T3` `THM`、`C98-T4` `THM`；S15 | 指定局部/半局部 cutoff 背景；compact support、basic character、主值及 log′Λ 的规范保留。T4 的和式不能越过 `UNVER-C98-VII-TRACE-CLASS` `OPEN` 当算子迹 |
| `B-RELCOH-DEF1` `THM-COND` | 只对 D1–D6 选定的解析模型使用；D3 为 Meyer 核型，D5 为半密度求和、D6 为逆平移。`UNVER-RELCOH-CHOICES` `OPEN` 未解 |
| `CCM07-L4.17` `THM`，附现行 note | 本稿不以它新建几何 principal map 或证明迹型下降；其 lifting/stability 前置仍须另判定 |

来源节和固定哈希见 [source-verification.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/source-verification.md) S02/S15，字典见 [normalization-audit.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/normalization-audit.md) N07–N08。现行 attempt 先读横幅与更正；历史“半局部截断迹已经是定理”的过强读法不用于本稿。

### SC01：群坐标与过滤扩界

**陈述 / 原文。** §7.1.1，pp.40–41，(133)–(136)。有拓扑群识别

\[
G_S=\mathbb Z[1/2]^\times\backslash
(\mathbb Q_2^\times\times\mathbb R^\times)
\simeq\mathbb Z_2^\times\times\mathbb R_+^\times.
\]

第二坐标为 \(\nu(g)\)。对整数 \(N\ge0\) 定义

\[
K_N=\{g:2^{-N}\le\nu(g)\le2^N\},\qquad
K_N^{-1}=K_N,\qquad K_NK_M\subset K_{N+M}.
\]

**证明。** 将 2-adic 坐标唯一写成 \(2^nu\)，\(u\in\mathbb Z_2^\times\)。乘对角元素 \(2^{-n}\) 消去 valuation，再乘对角符号使实坐标为正；留下的实数恰为 \(|a_2|_2|a_\infty|_\infty\)。由于对角 \(\pm2^k\) 的 module 为一，此数不依赖代表元。反向将 \((u,r)\) 送到 \((u,r)\) 的商类，得到连续互逆映射；2-adic valuation 局部常值，故上述规格化也连续。逆与乘积的带界公式由 module 的乘法性直接得到。

**过滤对象。** \(A_N^{\rm at}\) 为支撑在 \(K_N\) 的有限复原子和；\(\mathcal M_N\) 为支撑在 \(K_N\) 的有限复 Radon 测度；\(\mathcal S_N\) 为下节强 Schwartz 空间中支撑在 \(K_N\) 的密度。原子和卷积落入 \(A_{N+M}^{\rm at}\)，测度卷积落入 \(\mathcal M_{N+M}\)，密度卷积亦须扩界到 \(\mathcal S_{N+M}\)。\(N=0\) 是单位带的特殊情形；一般固定带不是乘法闭合群/代数。每一原子/测度阶段无限维；光滑密度阶段在 \(N\ge1\) 时无限维，\(N=0\) 时却为零空间，因为光滑函数不能非零地仅支撑在 \(t=0\)。原文“阶段非有限维”的概述按此边界限缩。

**核对 / 边界。** 若 \(\nu(g)\ne1\)，其所有正整数幂不可能留在固定紧带；有限采样表也不能因此成为对该元素全部幂闭合的群。本文整数 \(N\) 是过滤复杂度，连续 phase-space cutoff \(\lambda\) 是另一参数；二者均不定义算术曲线的整数 genus、Euler 数或交叉格。M39 仍暂缓。

### SC02：原子、测度与强 Schwartz 密度的拓扑

**陈述 / 原文。** pp.41–42，(137)–(142)。写 \(g=(u,e^t)\)。令 \(D_m\) 为在 \(1+2^m\mathbb Z_2\) 下不变的单位群函数空间，\(m\ge1\)。它是有限维的，但

\[
\mathcal S_{\rm str}(\mathbb R)
=\{f:e^{\beta t}f(t)\in\mathcal S(\mathbb R),\ \forall\beta\in\mathbb R\},
\quad
p_{n,a,b}(f)=\sup_t e^{nt}(1+|t|)^a|f^{(b)}(t)|
\]

的 projective-limit Fréchet 空间无限维；\(n\in\mathbb Z\)，\(a,b\ge0\)。半局部测试空间为

\[
\mathcal S(G_S)=\varinjlim_m
\bigl(D_m\widehat\otimes\mathcal S_{\rm str}(\mathbb R)\bigr)
\]

的 strict LF 空间。\(\mathcal S_N\) 取其诱导拓扑。\(\mathcal M_N\) 取全变差范数，\(A_N^{\rm at}\) 取合并相同原子之后的 \(\ell^1\) 范数；这里没有把有限原子空间称为完备空间。

**证明。** 指数乘法将 \(t\) 方向的卷积转成两个加权因子的普通 Schwartz 卷积，单位方向可共同放入某个 \(D_m\)。加权反演为

\[
f^\sharp(u,t)=e^{-t}\overline{f(u^{-1},-t)},
\]

把指数权换为另一指数权，并由 Leibniz 公式保持所有导数半范数，故两种运算保留测试空间。对 0、1 两个 Mellin moment，选足够的两端指数权及可积的多项式权即可控制积分，故 \(\widehat f(0)\)、\(\widehat f(1)\) 连续。固定 \(f\) 落在某个 \(D_m\) 阶段；不能把“局部常值”扩大为无限多任意 unit levels 而不重核 LF 收敛。

**核对 / 边界。** 测度层同时容纳原子与密度。后两者并不互相包含：非零有限原子不是 Haar 密度，非零 Haar 密度不是有限原子。LF、全变差与算子理想拓扑是三种不同资料；其名称相同的“连续”不能跨类型借用。

### SC03：复用字典、反线性与整数格障碍

**复用陈述 / 原文。** Thm 7.2，p.42，(143)–(147)；CCM07 的对应/次数字典。对紧支复测度定义

\[
\int F(h)\,d\mu^\sharp(h)
=\int\nu(g)F(g^{-1})\,d\overline\mu(g),
\quad d(\mu)=\int\nu(g)\,d\mu(g),\quad d'(\mu)=\int d\mu(g).
\]

sharp 为反线性 involution，卷积由群乘法推送；原公式为

\[
\Gamma_g\star\Gamma_h=\Gamma_{gh},\quad
\Gamma_g^\sharp=\nu(g)\Gamma_{g^{-1}},\quad
(\mu\star\eta)^\sharp=\eta^\sharp\star\mu^\sharp,
\]
\[
d(\mu\star\eta)=d(\mu)d(\eta),\quad
d'(\mu\star\eta)=d'(\mu)d'(\eta),\quad
d(\mu^\sharp)=\overline{d'(\mu)},\quad
d'(\mu^\sharp)=\overline{d(\mu)}.
\]

这里只登记复用来源和原证中的 graph 合成、推送、Fubini 及 substitution 路由，不重证这些背景。对 \(d\mu=f\,d^\times g\)，此式给函数 \(f^\sharp(g)=\nu(g)^{-1}\overline{f(g^{-1})}\)，与 SC02 一致。正测度锥保持卷积与 sharp，但它只是本解析测度模型的锥，并非已构造的算术有效对应范畴。

**原增量证据。** p.43：若图基向量取整数系数，非整数的 \(\nu(g)\) 会破坏 sharp 闭合。逆稳定的带中，只要有 \(\nu(g)\ne1\)，\(g\) 或 \(g^{-1}\) 的权即非整数。半密度基

\[
e_g=\nu(g)^{-1/2}\Gamma_g,\qquad e_g^\sharp=e_{g^{-1}}
\]

消去显示的转置权，却使用一般非有理的基变换，不能由此提供 canonical \(\mathbb Q\)/\(\mathbb Z\) 格。它也没有产生整数交叉型。

**核对。** 共轭、权及两个 degree 的交换同时保留。原正则右平移的 Hilbert adjoint 使用未加权反演；不能把这个算子伴随直接写成本节算术 sharp。若要作另一归一化，须另交付其作用字典；本稿没有以换载体解开 C1 的正性。

### SC04：正则作用与 CCM 平滑入口

**陈述 / 原文。** pp.41–42，(139)–(142)。在

\[
\mathcal K_S=L^2(G_S,d^\times g),\qquad
(R_{\rm reg}(\mu)\xi)(x)=\int\xi(xg)\,d\mu(g)
\]

上，有限测度给有界算子，域为全 \(\mathcal K_S\)，且 \(\|R_{\rm reg}(\mu)\|\le\|\mu\|_{\rm TV}\)。原证输入是 Haar 平移的等距性及积分的三角不等式；特别 \(\delta_g\) 给右平移。这不识别 CCM 相对余核。

全局一端写

\[
K^S=\prod_{p\ne2}\mathbb Z_p^\times\subset C_{\mathbb Q},\quad
q_S:C_{\mathbb Q}\twoheadrightarrow C_{\mathbb Q}/K^S\simeq G_S,
\]
\[
q_S^*f(c)=f(q_S(c)),\qquad
\vartheta_{m,S}(f)=\vartheta_m(q_S^*f),\qquad
T_S(f)=\operatorname{Tr}\vartheta_{m,S}(f).
\]

**证明。** compact kernel 的概率 Haar 与 module 坐标不变性，使 pullback 保持 strong Schwartz 及固定有限 unit level 的拓扑。对 pullback 函数应用 `CCM07-T4.16` 的平滑积分作用；全局迹分布的连续性沿此连续映射拉回，得到 \(T_S\) 的连续性。式 (141) 也可读作全局积分作用后作 \(K^S\) 平均；它不是让每个 \(G_S\) coset 在完整全局实现上逐点作用。

**类型核对。** 未断言原子测度在 \(H^1_{\rm CCM}\) 上的积分作用；未断言 \(f\mapsto\vartheta_{m,S}(f)\) 连续进入指定 nuclear ideal；未把原迹换成 Hilbert 商迹。测试函数迹型、cohomological 向量型与 GNS 型的关系仍由 [terminal-faithfulness.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/terminal-faithfulness.md) F07/未证接口控制。

### SC05：强 Schwartz 截断与连续字符收敛

**陈述 / 原文。** Prop 7.4，pp.43–44，(151)–(152)。取 \(\eta\in C^\infty(\mathbb R)\)，在 \(s\le0\) 为一，在 \(s\ge\log2\) 为零，定义

\[
\chi_N(u,e^t)=\eta(t-N\log2)\eta(-t-N\log2).
\]

它在 \(|t|\le N\log2\) 为一，支撑在 \(|t|\le(N+1)\log2\)，各阶导数对 \(N\) 一致有界。对 \(f\in\mathcal S(G_S)\)，

\[
\chi_Nf\in\mathcal S_{N+1},\qquad
\chi_Nf\longrightarrow f\text{ in strong Schwartz},\qquad
T(\chi_Nf)\longrightarrow T(f)
\]

对每个已经建立的连续字符 \(T\) 成立，特别是 SC04 的 \(T_S\)。

**证明。** 固定 \(f\) 所在 \(D_m\) 阶段。对每个指数/多项式/导数半范数，展开 \(\partial^b((1-\chi_N)f)\)；每项只在 \(|t|\ge N\log2\) 出现，cutoff 导数一致有界，\(f\) 的全部指数权 Schwartz 衰减使相应尾半范数趋零。因此在该 Fréchet 阶段收敛，再经包含映射在 strict LF 空间收敛。最后的标量极限只是 \(T\) 的连续性。

**边界。** 阶段是 \(N+1\)，不是 \(N\)。该命题不陈述 nuclear ideal、Hilbert trace norm 或任何 quotient/completion 的连续性；不能代替 F03 的共同有限秩近似、有限阶段两迹相等及强极限识别。原子逼近也不包含在此命题中。

**对角输入。** pp.43–44 指出 \(\delta_1\) 不在 Lefschetz 分布的 strong Schwartz 测试域内。若先用 identity mollifier \(h\)，指定 cutoff 背景有 \(2h(1)\log\lambda\) 的发散项，有限部分还依赖 Haar、加性特征、主值与 cutoff。SC05 不证明这些 choices 独立，更不从 \(\delta_1\) 定义 canonical 整数对角交叉。M39/M53 及相关相对字符目标仍暂缓。

### SC06：原子全变差障碍及另一载体的非紧性

**陈述 / 原文。** Obs 7.5，p.44，(153)。非零 \(f\in L^1(G_S,d^\times g)\) 与任意有限原子测度 \(\mu\) 满足

\[
\|f\,d^\times g-\mu\|_{\rm TV}
=\|f\|_{L^1}+\|\mu\|_{\rm TV}.
\]

**证明。** \(G_S\) 的实数因子使 Haar 无原子。有限原子的支撑为 Haar 零测集，密度测度与原子测度的 variation measures 互相奇异，故差的全变差为两者全变差之和。因此任意有限 graph sums 的全变差距离至少为 \(\|f\|_1>0\)，不能逼近非零密度。

**正则诊断 / 原证。** 非零有限和 \(\mu=\sum_j c_j\delta_{g_j}\)，原子已合并且 \(g_j\) 不同。Fourier 变换将 \(R_{\rm reg}(\mu)\) 化为 \(\widehat{\mathbb Z_2^\times}\times\mathbb R\) 上乘以 \(\widehat\mu\) 的算子：在某个 unit-character 分量上，是非零有限指数和；在某段正测度实区间上其模有正下界。在该无原子的区间分出无限多个互不交的正测度子集，其规范化指标函数为正交列，乘子像的范数一致有下界且互不交。因此像列无收敛子列，算子不紧，也不在此 Hilbert 载体的 trace ideal。

**所否定的准确对象。** 第一项否定 TV 原子逼近；第二项只诊断正则 \(L^2\) 上的算子。CCM 原子作用还未定义，不能从正则非紧性推出它在 \(H^1_{\rm CCM}\) 上非 nuclear。弱测度逼近或其他几何离散化没有被此反例一概排除；若采用另一拓扑，须另证它控制所需迹/型及真正几何实现。


## Möbius 材料的保留范围

[平滑 Möbius 和的增长与方差](proofs/mobius-growth-and-variance.md)保存固定高度增长指数以及真实素数块的独立平方预算反例。原 Möbius 边界项目不再单列活动目录；其 audit_zero–audit_ten 任务与重复组装不构成本专题的后续研究安排。
