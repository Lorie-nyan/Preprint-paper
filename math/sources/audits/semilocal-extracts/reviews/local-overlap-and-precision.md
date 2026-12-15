---
stage: adversarial-review-and-scope-verdict
reviewer: independent-context-subagent
independence: separate-from-original-drafting-not-external-human-peer-review
formal_record: false
anchors: [K1, K2, K3, K4, K5, K6, K7, K8]
---

# 球重叠核与精度：独立对抗复核

本复核由用户授权的独立新上下文子代理完成，与原撰写分离，并非外部人类同行评审。对原稿逐项重算，不把已有自检作为接收理由。[来源登记](../source-record.md)中的 FTA 原文 1895–2898 已实际回读，源码身份与冻结散列一致；逐锚点定位见[提取清单](../baseline/extraction-claims.json)。本次[独立精确有限交叉检查](../baseline/local-review-algebra-checks.json)和[检查程序](../checks/local-review-algebra.py)只补有限运算的符号/端点核对，不构成数值证书或无限定理。

共同源码定位为 `FTA / work/paper-reading/finite-type-trace-anomalies.tex`；实际回读包括 K2 所需的 2016–2032 定义以及 K3/K4 所需的 2111–2338，而非仅机械截取历史清单行段。C05 的球与 shell 方向继续适用。audit_twenty_seven、GitHub 和其他稿件历史字节未修改。

<a id="k1"></a>

## K1

**CLAIM。** 审查[原稿 K1](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k1)的 Poisson 状态、相对泛函符号与 identity 项。裁定 accepted-proof，类型 THM。

**HYP。** 0<r=p⁻¹ᐟ²<1，Laurent 代数中 \(z^*=z^{-1}\)，circle Haar 质量 1。有限位孤立项采用本文明确的 sampling/inversion 方向。

**DEP-SOURCE。** `FTA:1895–2010` 实际回读；局部正负号另核对原文 1944–1956 的 W 与 L，未仅凭 Poisson 正密度猜测完整 Weil 项的符号。

**PROOF。** 两个几何级数相加并减去重计的常数项，得 \(P_r=\sum_{k\in\mathbb Z}r^{|k|}z^k\)。分母最小/最大值为 \((1-r)^2,(1+r)^2\)，故严格正密度和上下界均正确；非零 Laurent polynomial 的平方积分严格正。展开 \(a^*a\)，diagonal 系数是 \(\sum|c_n|^2\)，减 Haar 状态恰删去 diagonal。对 1±z，off-diagonal 分别为 ±2r，所以两个相对号都能出现。L 的负号按指定源定义单独保留。

**CHECK。** \(\omega_0\) 是常数系数提取；取 h=z 即有 \(\omega_0(z)=0\) 而 h(1)=1，足以防止误认。加回 \((\log p)\omega_0\) 是此 Laurent 模型的代数状态完成，不能把它升级成 PV 规范或截断 profile 的来源。

**OPEN-VALUE。** 接收局部忠实状态和孤立相对项的 indefinite 结论。正核不证明完整 Weil 型非负或真实零点扇区保留。

<a id="k2"></a>

## K2

**CLAIM。** 审查[原稿 K2](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k2)对所有整数球层的 Gram、酉 dilation 和 GNS 识别。裁定 accepted-proof，类型 THM。

**HYP。** additive Haar 的 \(\operatorname{vol}\mathbb Z_p=1\)，球向量 \(b_n=p^{n/2}\mathbf1_{p^n\mathbb Z_p}\)，\(D^{\rm ball}f(x)=p^{1/2}f(p^{-1}x)\)。

**DEP-SOURCE。** `FTA:2016–2081` 实际回读；C05 的 \(U=(D^{\rm ball})^{-1}\) 与 H1 的 shell 公式交叉核对。

**PROOF。** m≤n 时嵌套交集为 \(p^n\mathbb Z_p\)，乘振幅后积分为 \(p^{(m-n)/2}=r^{n-m}\)，范数为 1。D 的范数计算换元 x=py，dx=p⁻¹dy，振幅平方 p 正好抵消；其支撑条件为 \(p^{-1}x\in p^n\mathbb Z_p\)，所以层数增加 1。映射 zⁿ↦bₙ 保持全部有限 Laurent Gram，而正密度使 Laurent 多项式稠密；取双方闭张成空间便得满射酉延拓和 shift intertwining。

**CHECK。** 球族相邻内积 r≠0，所以它不是正交 shell 基。其 closed span 是声明靶，不是整个 L²(Q_p) 或半局部商载体。球真空已经含 Poisson 权，二次施加同一 Euler multiplier 会改变状态。

**OPEN-VALUE。** 接收一个明确 cyclic subspace 的单位识别；不接收 genuine type、整个 adelic 空间或 Frobenius 的桥。

<a id="k3"></a>

## K3

**CLAIM。** 审查[原稿 K3](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k3)的 determinant、有限 precision matrix 两端和 whitening。裁定 accepted-proof，类型 THM。

**HYP。** \(K_N=(r^{|i-j|})_{0\le i,j\le N}\) 大小 N+1；N=0 单独处理。

**DEP-SOURCE。** `FTA:2111–2273` 实际回读，尤其 2160–2198 的 descending row operation 和 endpoint product。新标准库检查对 N=0,…,8、r=2/3 用 exact rational elimination/product 交叉核对。

**PROOF。** 从最后一行向前做 \(R_i-rR_{i-1}\)，确保被使用的上一行未变化；新行左侧清零，diagonal 变 1−r²，首行 diagonal 仍为 1，故 determinant 指数 N。有限逆的内部列用三项相消，端点只有两项；N=1 两个 diagonal 都是端点 1，N=0 逆为 [1]。创新向量对全部早先球向量正交，平方范数 1−r²；反代递推得 L。差矩阵满足 \(AK_NA^*=I\)，所以 \(K_N^{-1}=A^*A\)，两种证明的端点一致。

**CHECK。** 精确有限运算全部通过；它们只是对独立通用推导的交叉检查，没有用若干 N 的成功代替全 N 证明。不存在 determinant 指数或 N=1 端点误植。

**OPEN-VALUE。** 接收有限/单边球段的 whitening 与 inverse。创新基不自动给规范 semilocal Jacobi 基。

<a id="k4"></a>

## K4

**CLAIM。** 审查[原稿 K4](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k4)的 bilateral inverse、spectrum 及“先逆后压缩”的端点差。裁定 accepted-proof，类型 THM。

**HYP。** K 是 ℓ²(Z) 上的 ℓ¹ convolution kernel，P_N 固定 literal coordinates 0,…,N。

**DEP-SOURCE。** `FTA:2275–2338、2430–2468` 实际回读；有限 inverse 复用已独立接收的 K3，而非 A-GRAM-IS-INVERSE-MULTIPLIER 的另一对象。

**PROOF。** Fourier 将 K 变为连续、严格正乘子 P_r，essential range 就是其 interval range；反乘子是 \(((1+r^2)-r(z+z^{-1}))/(1-r^2)\)。压缩双边 inverse 的每个 diagonal 都为 bulk coefficient；K3 的有限 inverse 两端减去 r²/(1−r²)。N≥1 有两不重合矩阵单位，秩 2；N=0 两项合并，差为 2r²/(1−r²)，秩 1。p=2 时用 r²=1/2 得 endpoints 2、bulk 3 和 off-diagonal −√2，双边 K 的谱端点亦正确。

**CHECK。** 对 N=0,…,8 的 exact rational products 检查两端差，包含重合端点；全部通过。有限压缩谱受同一上下界控制，但没有误称通常达到 bilateral endpoints。

**OPEN-VALUE。** 接收有限 boundary correction；不允许用压缩与取逆交换，亦不允许据此识别实际 prolate 算子。

<a id="k5"></a>

## K5

**CLAIM。** 审查[原稿 K5](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k5)的 indefinite spectrum、非紧性、截段拓扑和 HS 增长。裁定 accepted-proof，类型 THM。

**HYP。** T=K−I 在 ℓ²(Z) 上，中心段与单边段的嵌入分别固定。

**DEP-SOURCE。** `FTA:2340–2475` 实际回读；独立检查有限几何和在 p=2 的 exact identity。

**PROOF。** P_r−1 的连续符号给 spectrum \([-2r/(1+r),2r/(1-r)]\)，最大绝对值取正端。δₙ弱趋零，但 Tδₙ 的范数平方固定为 \(2\sum_{j\ge1}r^{2j}>0\)，故 T 非紧，所有有限 Schatten 类均排除。中心 P_M 强趋 I，用有界 T 的两项拆分直接得强收敛；范数极限若成立则把 T 变成有限秩的范数极限，矛盾。单边 P_N 强趋 P_+，核条目 (−1,0) 永久为零，排除对双边 T 的弱收敛。

有限 HS 平方按 lag k 的出现次数 N+1−k 计数，得到 \(2\sum_{k=1}^N(N+1-k)r^{2k}\)。将 r²=1/2 的有限几何和显式相减，结果为 \(2N-2+2^{1-N}\)，连 N=0 也为零。

**CHECK。** 对 finite trace=0 与 infinite trace-class 分开；前者不能给后者或 Fredholm determinant。新 exact rational 检查只验证 finite sum，非紧性依赖本段无限弱零序列证明。

**OPEN-VALUE。** 接收指定双边相对核的非紧性与准确收敛拓扑。没有对完整 Sonin/Weil 压缩作 Schatten 外推。

<a id="k6"></a>

## K6

**CLAIM。** 审查[原稿 K6](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k6)的 unitary twist、相位盲数据的 minimax 下界及确切公式。裁定 accepted-proof，类型 THM，须采用本段显示的预测值范围修正；核心 minimax 否证接收。

**HYP。** |α|=1，相位 orientation 与原稿相同。a=A+Beⁱφz，A、B>0；D 将两相反相位认成相同数据，或在完整轨道上恒定。所谓 predictor 输出类型必须声明。

**DEP-SOURCE。** `FTA:2492–2693` 实际回读。关键来源区别是 `FTA:2589–2597` 原定理明确 \(G:Z\to\mathbb R\)，`FTA:2626` 的 \(2rAB+|C|\) 正因这个实值范围成立；提取稿在重述中漏写了它。

**PROOF。** 正密度 moments 与 \(D_\alpha^*KD_\alpha\) 的 entries 给 twists 正性及有限谱不变。直接展开 two-mode square 得 \(Q=2r\operatorname{Re}(\alpha\overline c_0c_1)\)。把相反相位的真实值写成 ±a₀，a₀=2rAB；共用预测值 C 无论实或复都满足 \(2a_0\le|a_0-C|+|-a_0-C|\)，所以 maximum error≥a₀。C=0 达到整个轨道的 error a₀，故 minimax 最优值仍为 a₀。

**CHECK：需要更正的精确运算。** 原稿的
\[
\sup_\varphi|a_0\cos\varphi-C|=a_0+|C|
\]
仅对 C∈R 成立。若 C=ia₀，左侧为 √2a₀，右侧为 2a₀，给出明确反例。允许复预测值时，凸函数在区间 [−a₀,a₀] 上的最大值取端点，正确式为
\[
\sup_\varphi|a_0\cos\varphi-C|
=\sqrt{(a_0+|\operatorname{Re}C|)^2+(\operatorname{Im}C)^2}.
\]
因此有两种等价裁定方式：恢复原来源的 real predictor HYP，保留原显示公式；或允许复 predictor，采用上述一般公式。两种方式都保留已证下界和 minimax 最优值，未扩展被否定的数据类型。

**OPEN-VALUE。** 系数模、zero radius、指定 scalar Gauss profile 的确丢失相对相位；degree/HN 仅在声明其轨道恒定时才受该 no-go。保留全部复 autocorrelations 足以恢复这些局部数值，但没有构造任何实际几何比较。

<a id="k7"></a>

## K7

**CLAIM。** 审查[原稿 K7](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k7)的 complex quotient involution、二阶类与选定 cut 的 Poisson transfer。裁定 accepted-proof，类型 THM。

**HYP。** q_T=p⁻¹，L=log p，复商 C×/q_T^Z，选定 q_T≤|z|≤1 的 cut 和一侧 disk 填充。

**DEP-SOURCE。** `FTA:2695–2789` 实际回读。复商的直接定义足以证明下述事实，不将外部几何命名或路线 C 的变形参数当作新增输入。

**PROOF。** \(\jmath(q_T^nz)=q_T^{-n}\jmath(z)\) 保 deck relation；平方为 1。在 logarithmic coordinates 为 (t,θ)↦(L−t,θ)，fixed equation \(2t=0\bmod L\) 给两圆。r=q_T¹ᐟ² 的 class 平方为单位而非单位，exact order 2。circle Fourier multipliers \(s^{|n|}\) 给保常数、正性、自伴 L² contraction、semigroup 及时间 L/2 transfer。

**CHECK。** midpoint circle 与二阶 class 是商上内在对象；外边界/填充并非内在，原稿已正确限缩。T_r 是 dissipative transfer，不因此具有二阶群作用。

**OPEN-VALUE。** 接收该 complex model 的精确 half-cylinder attenuation；不接收 p-adic Frobenius 或内在 Hecke 来源。

<a id="k8"></a>

## K8

**CLAIM。** 审查[原稿 K8](../../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k8)的 finite-annulus multiplier 和指定 scalar Tate descent no-go。裁定 accepted-proof，类型 THM。

**HYP。** 两侧 smooth boundary data，指定 cut 与 K7 的 disk Poisson extension；group action 若声称代表 [r]，必须满足其二阶关系。

**DEP-SOURCE。** `FTA:2791–2898` 实际回读，特别逐 Fourier-mode Dirichlet 解与 seam equality。

**PROOF。** 零模解为 affine function，非零模解 \(u_n''-|n|^2u_n=0\)，两端系数由 sinh interpolation 固定。t=L/2 时得到两侧各 \(1/(2\cosh(|n|L/2))\)，constant 各 1/2；条件化外侧只把所有系数乘 2，仍不等于 disk 的 exp(−|n|L/2)。disk seam 的两值为 f、T_qf，下降条件 \(q^{|n|}f_n=f_n\) 杀死全部非零模。T_r²=T_q≠I 排除所声称二阶作用。同一商点 r、qr 的第一 Fourier coefficient 不同，直接给 lift-dependence。

**CHECK。** compact torus 上 smooth scalar harmonic function 的分部积分给常数；normalized Green kernel 有 compensating mean term 与 logarithmic diagonal singularity。原稿仅排除 P_r 被识别为这些指定标量对象，没有把“取 midpoint”扩大成所有 automorphy/line-valued/correspondence 模型都不可能。

**OPEN-VALUE。** 接收所声明 scalar descent、standard annulus harmonic measure 和 group-action 三种具体失败。其他几何系数或比较仍未构造。

本稿统计：8 项 accepted-proof；K6 的一个显示等式需要恢复原文实值范围，或按一般复数公式覆盖。无 THM-CA，无真实 prolate/genuine 来源升级。
