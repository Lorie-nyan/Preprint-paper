---
stage: adversarial-review-and-scope-verdict
reviewer: independent-context-subagent
independence: separate-from-original-drafting-not-external-human-peer-review
formal_record: false
anchors: [audit_one, audit_two, audit_three, audit_four, audit_five, audit_six]
---

# 相对比较箭头与拓扑边界：独立对抗复核

本稿是用户授权的独立新上下文子代理审查，与原提取稿撰写分离，并非外部人类 peer review。审查对象是已有有限 \(S\) 前代数、所写 cone 和具体全局非开性；未开始新比较、pilot、完成化研究或证书工作。来源定位见[来源登记](../source-record.md)、[逐锚点清单](../baseline/local-comparison-claims.json)和[外部依赖门](../baseline/local-comparison-external-inputs.json)。

已实际回读 `FTA / work/paper-reading/finite-type-trace-anomalies.tex:5387–5680、5710–5754`，散列 62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff 与冻结记录一致。既有 GH 条目只在提取稿所标范围作 DEP；本复核没有据此声称重新证明全局 CCM 定理。T4–T6 的依赖来自本次记录[迹异常独立复核](finite-type-trace-anomaly.md#t4)。保持 [C07](../corrections.md#c07)：限制像的商 bornology 是可实际定义的对象，其存在不能替代独立 open-locus completion。

<a id="audit_one"></a>

## audit_one

**CLAIM。** 审查[原稿 audit_one](../../../../arithmetic-geometry/proofs/relative-comparison.md#audit_one)的有限 \(S\) 开不变 locus、变换群胚和 fully faithful inclusion。裁定 accepted-proof，类型 THM。

**HYP。** \(S\) 有限且含实位；\(\mathbb A_S\) 为有限 local field 乘积，\(\Gamma_S=\mathbb Z[S_f^{-1}]^\times\) 离散、按标量 action。不先将 orbit space 配成 bornological algebra。

**DEP-SOURCE。** `FTA:5418–5439、5519–5524、5737–5746`；有限乘积/群 action 的实际定义。

**PROOF。** 各 local field 的 \(\mathbb Q_v^\times\) 是开且稠密的非零集合，有限乘积仍开且稠密。非零标量不会将非零坐标变零，locus 不变。独立复核箭头约定：\((x,\gamma)\) 源 \(x\)、靶 \(\gamma x\)，合成为 \((\gamma x,\delta)\circ(x,\gamma)=(x,\delta\gamma)\)。第三箭头的两种合成同由群结合律给 \(\eta\delta\gamma\)；逆为 \((\gamma x,\gamma^{-1})\)，其两种复合给相应单位。subgroupoid 在非零对象间包含原群胚所有 arrows，所以 fully faithful。orbit 集合确为 \(\Gamma_S\backslash\mathbb A_S^\times\)。

**CHECK。** 此 fully faithful 是群胚 inclusion 的结论，没有越界成 orbit quotient 与另一代数的 Morita 等价。离散 \(\Gamma_S\) 通常无限非紧，不能用质量 1 的紧群平均替它。

**OPEN-VALUE。** 接收有限 \(S\) 的实际开群胚资料。Schwartz 靶、completion、trace-class fiber trace、与 finite-type 卷积 \(E\) 的比较均未由 orbit 对象提供。

<a id="audit_two"></a>

## audit_two

**CLAIM。** 审查[原稿 audit_two](../../../../arithmetic-geometry/proofs/relative-comparison.md#audit_two)的限制像、商 bornology 和有限支撑 crossed product 箭头。裁定 accepted-proof，类型 THM；特别接收刻意 image 靶使此箭头为 bornological 同构的限界。

**HYP。** \(\mathcal S(\mathbb A_S)\) 是 pointwise Bruhat–Schwartz 代数，固定 \(\gamma\) pullback 有界；\(\mathcal R_S\) 精确定义为 restrictions 的像，取 restriction 商 bornology。代数 crossed product 采用共同有限群支撑的 bornology。没有把靶改成 open locus 上全部独立 Schwartz 函数。

**DEP-SOURCE。** `FTA:5525–5580`，该 proposition 的代数及有界证明已回读；[C07](../corrections.md#c07)保持。audit_one 的稠密性给下述单射检查。

**PROOF。** 以 \((\gamma\cdot g)(x)=g(\gamma^{-1}x)\)，两种三项复合均给
\[
f_\gamma(\gamma\cdot g_\delta)((\gamma\delta)\cdot h_\eta)U_{\gamma\delta\eta}.
\]
restriction 与 action、pointwise 乘法对易，故逐项限制是代数态射。一个 bounded set 的共同群支撑为有限 \(F\)，restriction 后支撑仍在 \(F\)，商 bornology 保各系数有界；两有界集合的乘积只在 \(F_1F_2\)，每个系数为有限多次固定有界 pullback 和乘法之和，因而乘法有界。

稠密非零 locus 上连续函数若 restriction 零则函数零，故系数 restriction 单射。按 image 定义它又满射，按商 bornology bounded subsets 有 bounded lifts；当 map 单射时 lifts 唯一，逆也有界。对共同有限支撑逐系数同样成立，所以这个明确靶的前代数 restriction 实际为 bornological 同构。该增强结论没有改变靶的定义，也没有得到独立 open algebra。

**CHECK。** \(\mathbf1_{\mathbb Z_p}|_{\mathbb Q_p^\times}\) 的 support 含全部 \(p^n\)，其 only possible ambient limit 是缺失的 0，故在 \(\mathbb Q_p^\times\) 中不紧；实位 Gaussian restriction 也不避零。这些是 image 元素，显示它不是 open locus 紧支 Schwartz 的同义词。无非零 restriction kernel，不能凭此制造边界理想或非平凡相对类。

**OPEN-VALUE。** 接收实际有界前代数箭头及其 image 同构性质。独立 weighted open-locus algebra、两端兼容完成、真实延拓及异常类比较均未提供；完成化不得从前代数 map 自动继承。

<a id="audit_three"></a>

## audit_three

**CLAIM。** 审查[原稿 audit_three](../../../../arithmetic-geometry/proofs/relative-comparison.md#audit_three)在已给 completed restriction 后的 chain/cochain 方向和 cone 符号。裁定 accepted-conditional，类型 THM-COND。

**HYP。** 两端 complete convex bornological algebras、前代数稠密有界映射及实际有界延拓 \(j^*:A_X\to A_U\) 全部已给；两端 ordinary continuous cyclic 约定、完成 tensor、unitization/reduced 规则相同。这些对象和 extension 未由 audit_two 完成。

**DEP-SOURCE。** `FTA:5582–5622`；该段只是 candidate 的条件方向，不用 Meyer analytic cyclic、excision 或 derived invariance 的未核定理补洞。

**PROOF。** chain 的每个 tensor 槽由 \(j^*\) 送同方向；有界保乘法态射使 Hochschild 和 cyclic 运算逐项对易。cochain 的 multilinear functional 在每槽 precompose \(j^*\)，方向因此反转：
\[
f:C_X\to C_U,\qquad f^\bullet:C_U^\bullet\to C_X^\bullet.
\]
独立检查 chain cone：\(\mathrm{Cone}(f)_n=C_{U,n}\oplus C_{X,n-1}\)，微分 \((b,a)\mapsto(d_Ub+fa,-d_Xa)\)；二次微分的交叉项 \(d_Ufa-fd_Xa\) 为零。shift \([-1]\) 将微分翻号，重排给
\[
C_{\mathrm{rel},n}=C_{X,n}\oplus C_{U,n+1},\quad
d(a,b)=(d_Xa,-d_Ub-fa).
\]
二次作用的第二项是 \(d_Ufa-fd_Xa=0\)。cochain cone 为
\[
C_{\mathrm{rel}}^n=C_X^n\oplus C_U^{n+1},\quad
d(x,y)=(d_Xx+f^\bullet y,-d_Uy),
\]
其交叉项 \(d_Xf^\bullet y-f^\bullet d_Uy=0\)。方向、degree 和 shift 的负号均匹配。

**CHECK。** 写 ordinary cone 本身不需 excision。chain cone 的不加条件拓扑对偶未必就是所写 cochain cone；这里未使用这样的识别。completion-independent 或 derived relative invariant 是额外命题，不在符号核验中。

**OPEN-VALUE。** 接收显示全部前件后的 ordinary chain/cochain 构造。\(A_X,A_U,j^*\) 实际目标仍是开放接口；不将本条件复形当成已经完成的 relative comparison。

<a id="audit_four"></a>

## audit_four

**CLAIM。** 审查[原稿 audit_four](../../../../arithmetic-geometry/proofs/relative-comparison.md#audit_four)的全局 idele locus 非开性和对应推理边界。裁定 accepted-proof，类型 THM。

**HYP。** adele 空间取以 \(\mathbb Z_p\) 为参考的 restricted-product 拓扑；idele 集合满足全部 local 分量非零且几乎处处为单位。usual idele 群拓扑不静默替代 adele 子空间拓扑。

**DEP-SOURCE。** `FTA:5710–5754`；restricted-product 定义。无需全局 cyclic 定理支持此初等拓扑结论。

**PROOF。** 对任一 idele \(a\) 和含它的 basic adelic 邻域，只有有限个 finite places 有额外约束，其余允许整 \(\mathbb Z_p\)。选未受额外约束的 \(q\)，保持 \(a\) 其余坐标，仅把 \(q\) 坐标改为 0；仍是 adele，仍在原邻域，非 idele。于是任何 idele 的任何 basic 邻域都不包含于 idele locus，证明非开。选择 \(q\) 是合法的，因为有限例外之外无限多个 primes，而 adelic point 修改一处不破 restricted-product 条件。

非零有理数 action 保 idele 集合，故 transformation subgroupoid inclusion 在箭头集合上仍 fully faithful；usual idele 拓扑到 adele 的 inclusion 连续。此箭头存在与 locus 非开相容。

**CHECK。** 反例针对“普通开对”这一具体假设；不是全局相对理论不可能的证明。有限 \(S\) 的 product 开性不能沿“全位”未经拓扑核对而外推。

**OPEN-VALUE。** 接收非开性和因此不能直接使用普通开对切除的限制。既有 global cyclic-module 构造或另选相对理论没有被此初等反例否定。

<a id="audit_five"></a>

## audit_five

**CLAIM。** 审查[原稿 audit_five](../../../../arithmetic-geometry/proofs/relative-comparison.md#audit_five)四种“relative”对象的实际类型和已建程度。裁定 retained-plan，类型 PLAN；本项是准确的比较边界登记，不是四者不可能同构定理。

**HYP。** 只用原稿已经交付的对象；CCM 全局条目依其原 HYP 使用，不凭名字推断新的 Picard 实现。T4–T6 已独立审的是 ordinary continuous cochain 对象。

**DEP-SOURCE。** `FTA:5387–5514、5643–5679`；本次记录 [T4–T6](finite-type-trace-anomaly.md#t4)、audit_two/audit_three。源中 global cyclic-module 和既有正式状态被登记作依赖，未在本复核新做 primary global proof 审查。

**PROOF。** 独立 type check 分列：第一是 \(\mathrm{Cone}(\mathbb C[0]\to CC^\bullet_{\mathrm{cont}}(E))\)，左端为复形，\(\mathrm{ev}_1\) 虽是零次 cochain 却不是卷积 augmentation，不能重写成 algebra restriction。第二是完成化 \(j^*\) 诱导的反向 cochain cone，方向正确但前件未给。第三是 operator-valued global cyclic-module 的 separated cokernel；其靶既不是第一的 scalar cochains，也不是第二的 independently completed semilocal open algebra。第四只具 divisor/Picard isomorphism-class pair 资料，未给 ringed stack、equivariant groupoid 或相应 convolution algebra map。因此这些已交付数据没有共同可直接粘合的箭头。

**CHECK。** 检测的是当前对象、箭头和类别缺项。相同 relative 字样不足以识别它们，但也不能由类型尚不同证明未来比较不存在。全局已有 \(\rho^\natural\) 不等于本稿缺失的 Picard map。

**OPEN-VALUE。** 保留四对象分型的 PLAN。需要实际 comparisons 才能谈类的对应；本项不扩大全局、几何或 terminal faithfulness 状态。

<a id="audit_six"></a>

## audit_six

**CLAIM。** 审查[原稿 audit_six](../../../../arithmetic-geometry/proofs/relative-comparison.md#audit_six)异常类比较的最长实际箭头和尚缺 map。裁定 retained-plan，类型 PLAN。

**HYP。** 本阶段只拥有 audit_two 的前代数 image 箭头。引用 IT01/C20、SC02/SC06 保持已有范围；不假设新的完成、strictness、excision 或 Morita equivalence。

**DEP-SOURCE。** `FTA:5624–5679`；audit_two/audit_three、[T4/T5 的 \(H^0\) 与强商](finite-type-trace-anomaly.md#t4)。

**PROOF。** 实际最长箭头为 \(\mathcal A_{X,S}^{\mathrm{pre}}\to\mathcal A_{U,S}^{\mathrm{pre}}\)，按本靶定义它甚至是 bornological 同构。它并没有端点是 \(Q_{\mathrm{an}}\) 的 cochain arrow、comparison zigzag 或 class lift。即使另外给 audit_three 的两个 completed algebras，仍需实际 map 使两侧相同类的像可比较；若声称理论识别，必须在具名类别证明 quasi-isomorphism，不能从零次向量空间 \(E'/\mathbb C\mathrm{ev}_1\) 的等式得到全部 derived comparison。

**CHECK。** 稠密限制箭头的存在没有检查其独立 completion 的 kernel、H-/quasi-unitality、严格性、完成 tensor 或切除前件。Meyer/Voigt 结果在本稿未被当作承重“已核输入”，所以本复核也不借它暗补比较。没有运行 finite pilot。

**OPEN-VALUE。** 保留精确缺 map 的 PLAN。未来至少要交付 actual target/completion、map 或 zigzag、class images，以及所声称等价的具体证明；当前 finite-type 异常类不因这个计划成为几何异常或实际 Hecke 类。

本稿接收 3 项 THM 和 1 项 THM-COND，保留 2 项 PLAN。无新增全局比较、excision、Picard 实现或 formal status 更新。
