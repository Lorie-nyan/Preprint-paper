---
stage: adversarial-review-and-scope-verdict
reviewer: independent-context-subagent
independence: separate-from-original-drafting-not-external-human-peer-review
formal_record: false
anchors: [T1, T2, T3, T4, T5, T6, T7]
---

# 有限型迹异常：独立对抗复核

本复核由获用户授权、在独立新上下文中执行的子代理完成，与原提取稿撰写分离；它是独立模型对抗复核，并非外部人类同行评审。逐项重新展开承重运算并回读原文，不把历史自检或历史报告视作独立证据。阶段规则取自[添加计划](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)第 5 阶段和内容准入条目；[C04](../corrections.md)保留标量核与普通迹的区别。结论仅裁定本添加区内可引用的范围，不修改 audit_twenty_seven、正式索引或 GitHub。

本稿共同来源为[来源登记](../source-record.md)中的 FTA：`work/paper-reading/finite-type-trace-anomalies.tex`，实际回读 840–1442、1633–1891；源码散列与冻结登记的 62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff 相同。外部承重主源为 Connes 1998 v1 的本地源码：`work/stage-extraction/external/con98.tex`，实际回读 1835–2216，散列为 f89f55df9faa2b8a49ccc2fee6a0dd4cbfb8d5279edae86e70979413b055eff6，与[外部输入登记](../baseline/external-inputs.json)一致。没有由论文中“Trace”这一名称反推迹类性质。

<a id="t1"></a>

## T1

**CLAIM。** 审查[原稿 T1](../../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t1)的固定 conductor/支撑阶段、严格 LF 有界集和强对偶对象。裁定 accepted-proof，类型 THM；全 LF 卷积连续性是明确采用的标准空间输入，逐阶段估计本身没有被扩大成任意归纳极限的联合连续性证明。

**HYP。** K 的 Haar 质量为 1，m≥2，实变量采用 t=log|x|；E 取指定严格 LF 拓扑与 von Neumann bornology。可数共尾链取 m=A=n。改变拓扑、把支撑窗改成快速衰减空间，或允许 conductor 无界测试族，均不继承本裁定。

**DEP-SOURCE。** `FTA:840–983` 的阶段、闭嵌入、seminorm 和分布连续性实际回读；`FTA:984–1022` 的 profile 对象亦核对。[来源登记](../source-record.md)与[逐锚点记录](../baseline/extraction-claims.json)只承担定位和身份，未承担证明正确性。

**PROOF。** 固定阶段是有限份 \(\mathcal D_{[-A,A]}(\mathbb R)\) 的直和。扩大支撑后，“原窗外各导数为零”是连续评价核的交；提高 conductor 后，“对 U_m 不变”是有限差算子核的交，故均为闭嵌入。严格 LF 的正则性给出：有界 B 落在一个阶段，且该阶段每阶 seminorm 有共同界。卷积的每个实导数可全部放在一因子上；另一因子积分只遍历固定紧窗，故 \(p_q(h*k)\le C_{A,B}p_q(h)p_q(k)\)。紧 K 取概率测度，不额外引入 conductor 个数因子。权重和 inversion 在固定窗中保导数与支撑。单点集合 \(\{h\}\) 有界，故强对偶 seminorm 分离不同线性泛函；评价在每个阶段由 \(p_0\) 控制，按 LF final topology 连续。

**CHECK。** 未发现反例。上述论证确实区分“有界双线性”和“全 LF 联合连续”；后者按原稿显示的 Tate–Bruhat 标准输入使用。PV 连续性采用固定规范：有限位只有有限 valuation 壳，实位在紧 logarithmic 窗上具有有限阶；不会被评价方向商掉任意规范变化。

**OPEN-VALUE。** 本锚点提供后续强对偶收敛的准确载体。它不提供普通算子迹、analytic cyclic completion 或整个半局部算子完成化。

<a id="t2"></a>

## T2

**CLAIM。** 审查[原稿 T2](../../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t2)从固定测试函数尾界到固定阶段 seminorm 快速余项的提升。裁定 accepted-proof，类型 THM，限定为固定 S={2,∞} 的标量截断核。

**HYP。** \(\ell_T\) 是固定 Haar/PV 规范下的标量对角核分布，\(\Lambda=e^T\)，\(\log'\Lambda=T\)。m、A 固定；每个 N 可以重新选 q、C、T₀。几何求和只在 \(\Gamma=\{\pm2^k\}\) 上进行。不能把“任意阶快降”解释成对任意 conductor/支撑同时一致。

**DEP-SOURCE。** `FTA:1167–1343` 与 `Connes98 v1:1990–2049、2086–2216` 实际回读。主源 (25)–(33) 给核和有限部，(37) 给 inverse Fourier 评价，(39)–(48) 给分数阶尾；原稿补保低频 L¹ 项，避免直接无条件照抄主源 (41) 的高频控制式。

**PROOF。** 横截面 \(x_2\in\mathbb Z_2^\times,x_\infty>0\) 的 lift 支撑与零坐标分离；实支撑在 \([e^{-A},e^A]\)，局部常值层级固定，inversion 与半密度权因此给固定 Schwartz 阶段的连续线性映射。其 Fourier 像的有限位支撑和模仍固定。对 \(\eta=\widehat\xi_h\)，尾条件 \(|x|_S>\Lambda^2\) 加上有限位支撑上界 M，强制 \(|x_\infty|>\Lambda^2/M\)。分数阶算子分解为 \(\epsilon_\Lambda C\eta+[C,\epsilon_\Lambda]\eta\)。交换子用绝对对数差的积分控制；\(0<\alpha<1/2\) 保证各处可积。有限位的 \(|x_2|^{-\alpha}\) 在固定紧集内可积；扩大 1 的尾仍强制实坐标趋无穷。实 Schwartz 任意阶衰减控制两项的 L¹ 积分及低频 L¹ 项，所得常数只由有限多个阶段 seminorm 决定。

对 \(\gamma=\pm2^k\)，inverse Fourier 的评价点为 \(\gamma^{-1}\)，其两个局部绝对值最大值至少 \(2^{|k|}\)。分数阶 Fourier 评价和低频项遂给 \(C_N\Lambda^{-N}\nu_N(\widehat\xi_h)2^{-\alpha|k|}\)；该级数绝对可和。连续 lift 的 seminorm 可被单一 \(p_{m,A,q}\) 支配，得目标估计。紧 T 窗的尾权没有随 T 出现不可积奇性，同一阶段估计给局部等度连续。

**CHECK。** 独立检查了 inverse Fourier 评价的 gamma 方向、S-unit 乘积绝对值为 1、求和衰减和 pullback 的支撑分离。主源绝对对数差所需常数取绝对积分，避免把带符号积分误用成正上界。该修正是显示不等式的展开，未引入新算子假设。

**OPEN-VALUE。** 接收固定阶段与 LF 有界集一致的快速标量余项。UNVER-C98-VII-TRACE-CLASS 保持 OPEN；普通迹类和其随参数的迹范数规律未由本段取得。

<a id="t3"></a>

## T3

**CLAIM。** 审查[原稿 T3](../../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t3)的共同窗 profile 平均、第一矩异常和强对偶极限。裁定 accepted-proof，类型 THM。

**HYP。** a≥0、质量 1、共同支撑 \([-A_0,A_0]\)。T 足够大以保证 T+s≥0 并落在 T2 的尾估计范围。测试集 B 是 T1 的 LF 有界集，不要求全部 profiles 在光滑拓扑中有界。

**DEP-SOURCE。** `FTA:1023–1139、1345–1406、1633–1690` 实际回读；依赖的是本次复核接收的 T1–T2，而非普通迹积分门。

**PROOF。** 将 \(\ell_{T+s}=2(T+s)\mathrm{ev}_1+\tau_S+\epsilon_{T+s}\) 积分。质量 1 保留 \(\tau_S\)，第一矩产生 \(2m_1(a)\mathrm{ev}_1\)。对固定 B，余项的强对偶 seminorm ≤\(C_Be^{NA_0}e^{-NT}\int a=C_Be^{NA_0}e^{-NT}\)。此界只用 L¹ 质量，不用 profile 导数。因此固定 a 时强收敛成立，且共同窗 profiles 的余项一致趋零。移动 a 的中心加 c 使第一矩加 c，但需要容许扩大支撑窗。

**CHECK。** 正质量平滑 profile 的第一矩严格位于 \((-A_0,A_0)\)，不是闭区间端点，更不是任意复数。原稿已经把实际有限部集合与代数复 affine torsor 分开；接收该区分。对 identity 处消失的 h，有限部确实与 profile 无关。未放宽到各自平滑物理/Fourier 边界，那里可能有更高 jet 异常。

**OPEN-VALUE。** 接收一维异常与中心 profile 的指定代表。T7 所列普通迹条件仍须单独携带。

<a id="t4"></a>

## T4

**CLAIM。** 审查[原稿 T4](../../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t4)的强对偶 Hausdorff 商及 profile 无关类。裁定 accepted-proof，类型 THM。

**HYP。** 固定 T1 的强对偶拓扑与固定 PV 规范，\(\mathrm{ev}_1\ne0\)。

**DEP-SOURCE。** `FTA:1692–1736` 实际回读；T1 与 T3 已独立验收。

**PROOF。** 选 \(h_0\in E\) 且 \(h_0(1,0)=1\)。映射 \(\ell\mapsto\ell(h_0)\mathrm{ev}_1\) 是强对偶上的连续 idempotent，因为 \(\{h_0\}\) 有界。其像为 \(\mathbb C\mathrm{ev}_1\)，也是 I 减此投影的核，故闭。E′_b 本身 Hausdorff，所以商 Hausdorff。T3 的差恰在该直线中，连续商映射把全部有限部送至 \([\tau_S]\)。

**CHECK。** 这给出闭性的明确证明，避免单独用一个线性坐标就误称任意子集闭。未发现缺项。规范性仅相对于已经固定的 PV/Haar 选择。

**OPEN-VALUE。** 该拓扑结论独立于下一锚点的代数同调计算；不识别完成化相对 cyclic 类或全局迹。

<a id="t5"></a>

## T5

**CLAIM。** 审查[原稿 T5](../../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t5)的普通连续 cyclic cochain complex、映射锥低度数和异常边界。裁定 accepted-proof，类型 THM。

**HYP。** E 采用 T1 的连续卷积乘法，使用非周期、非负度数的循环对称上链与 Hochschild b。左端 \(\mathbb C[0]\) 只是向量空间复形；不把它写成某个代数的整个 cyclic complex。

**DEP-SOURCE。** `FTA:1741–1859` 实际回读；只依赖交换性、连续性和 T3 的有限部等式。

**PROOF。** 零次微分为 \(b\ell(h,k)=\ell(h*k-k*h)=0\)，非负 complex 没有负次 coboundary，因此 HC⁰=E′。Cone(i) 的负一次恰为 \(\mathbb C\)，零次恰为 E′，前一箭头为 \(c\mapsto c\mathrm{ev}_1\)。故 H⁰ 的分母确为指定异常直线，分子为全部 E′。把 \(c=2m_1(a)\) 代入负一次 differential，正号产生 \(\operatorname{FP}_a-\tau_S\)。没有漏掉 Cone 的负一次位置，也没有把 cofiber 错当作 kernel。

**CHECK。** 一般上链 b 的平方为零需要结合性，循环子空间的稳定来自 cyclic identity；原稿所用输入足够。H⁰ 等式作为向量空间成立；强商的分离拓扑仍由 T4 单独提供。

**OPEN-VALUE。** 接收普通连续上链余锥中的 profile 无关零次类；analytic、entire、periodic 完成化、准阿贝尔 derived cone 和群胚来源均未接收。

<a id="t6"></a>

## T6

**CLAIM。** 审查[原稿 T6](../../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t6)的非 augmentation 反例。裁定 accepted-proof，类型 THM。

**HYP。** f 为非零、支撑避开恒等元的测试函数；\(g(x)=\overline{f(x^{-1})}\) 仍在 E。群 Haar 按 T1 固定。

**DEP-SOURCE。** `FTA:1861–1889` 实际回读；不使用外部比较定理。

**PROOF。** f 与 g 在 identity 都为零，而 \((f*g)(1)=\int f(x)\overline{f(x)}dx>0\)。故评价不能满足 multiplicativity。反例可在 K 的恒等紧开块与实坐标离 0 的小 bump 上具体取得，并与任一固定有限 conductor 相容。

**CHECK。** 共轭与 inversion 方向正确；若误用加权 involution替代 g，必须另核权重，但当前反例无需该替代。它直接阻断“ev₁ 是卷积 character，所以 T5 是代数 restriction cone”的推论。

**OPEN-VALUE。** 这是一个明确的类型否证；没有证明不存在其他实际相对比较箭头。

<a id="t7"></a>

## T7

**CLAIM。** 审查[原稿 T7](../../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t7)的普通迹平均与原始迹范数发散。裁定 accepted-conditional，类型 THM-COND。

**HYP。** 对每个使用的 h，\(t\mapsto R_t\Pi(h)\) 在 \(\mathfrak S_1\) 中强可测、局部迹范数可积，且标量 \(\ell_t(h)\) 等于其普通迹。弱算子 profile 平均存在；Π(h) 取所用单位表示的有界积分算子。这些 HYP 在本次记录没有被补证。

**DEP-SOURCE。** `FTA:985–1139、1408–1441、1721–1736` 与 `Connes98 v1:1885–1909` 实际回读。C04 的三项普通迹门完全保留。主源核计算不能自行验证可测与可积门。

**PROOF。** a 为固定紧支撑光滑函数，故加权的迹类家族 Bochner 可积。嵌入 \(\mathfrak S_1\hookrightarrow\mathcal B(H)\) 与每个 matrix coefficient 连续，积分的弱算子像等于 \(R_T^a\Pi(h)\)。迹为迹类上的连续线性泛函，因此可与此 Bochner 积分交换。选择 h(1)=1 时，T2 给 \(|\operatorname{Tr}(R_T\Pi(h))|=2T+O_h(1)\)，而迹范数至少该绝对值；所以沿所有普通迹已成立的趋无穷尺度，原始家族不可能在有限迹范数内收敛。

**CHECK。** profile 非负仅给弱平均的算子范数控制，不能把有序 \(\widehat P_tP_t\) 自动变成正或自伴。标量减项 \(2T\mathrm{ev}_1(h)\) 也未指定一个迹类 operator counterterm。若普通迹只在零散尺度存在，结论按那些尺度使用；不预设全参数迹类。

**OPEN-VALUE。** 接收完整 HYP 下的积分交换和发散推理。UNVER-C98-VII-TRACE-CLASS 及任何实际普通迹实现仍 OPEN，不传播成 RH 或终端忠实性结论。

本稿统计：6 项 accepted-proof，1 项 accepted-conditional；无新增 THM-CA，无普通迹 HYP 的本次记录实现证明。
