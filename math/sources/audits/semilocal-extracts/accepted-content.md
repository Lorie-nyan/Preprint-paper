---
route: [A.4, A.5, C]
outcome: REVIEWED-CONTENT-ADJUDICATION
formal_record: false
stage: adversarial-review-and-scope-adjudication
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
---

# 半局部 Jacobi–Weil 与有限型迹异常：逐锚点准入清单

## CLAIM / HYP：本清单的使用范围

十二份主题原稿的 96 个锚点均已由三名用户授权的新上下文独立子代理完成对抗复核。此处接收的是独立提取包中具名 HYP 下的陈述；不是 audit_twenty_seven 正式索引登记、外部人类同行评审或 RH 结案。标准背景和既有公式只作证明链输入，不另算新定理。

下表中“原稿 HYP/PROOF”同时定位该锚点的假设、原证和检查。阅读时须连同本行范围、独立复核及更正；原稿的 `awaiting-stage-five` 与历史 JSON 类型保持原字节作为阶段快照，不是当前裁定。范围冲突按本清单和追加更正使用，不直接复制旧稿中被撤回的强断言。

## DEP / SOURCE：可追溯的证据

原文位置和身份在[来源记录](source-record.md)及三份历史逐锚点登记内保存；[本次记录逐锚点登记](baseline/reviewed-claims.json)新增原稿/复核 SHA-256、HYP/PROOF 行段、实际回读记录、裁定和更正链接。[独立审阅登记](baseline/review-register.json)说明分工与独立性，[基线与范围复核](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)确认冻结最近邻和条件传播。外部输入只按所列精确版本与实际证明范围使用。

## PROOF / CHECK：逐锚点裁定

按主裁定计数：纯证明接收 65 段、条件推理接收 23 段、计划规格 8 段。这些数字只数段落/锚点，不能当作独立定理数；实际缺证接口保留在条件/PLAN范围内。H6 的中心零检验为纯证明，而紧诱导卷积分支补紧开及光滑核门后才条件接收，故整锚点按条件项统计。有限 CA 接收为 **0**；没有把 PLAN 锚点记为已执行的构造。

### jacobi-moment-enclosures.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-m1"></a>M1 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-moment-enclosures.md#m1) | [复核](reviews/jacobi-moment-enclosures.md#m1)；[无追加更正](corrections.md) | 有限阶导数的统一矩形格尾、正项质量尾与分母下界；不认证程序舍入或无限链渐近。 |
| <a id="accepted-m2"></a>M2 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-moment-enclosures.md#m2) | [复核](reviews/jacobi-moment-enclosures.md#m2)；[无追加更正](corrections.md) | 同一原始正测度及有效外向舍入前件下的归一化矩、缩放、modified moments 包含性。 |
| <a id="accepted-m3"></a>M3 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-moment-enclosures.md#m3) | [复核](reviews/jacobi-moment-enclosures.md#m3)；[无追加更正](corrections.md) | 正定有限 Gram 下四种重构共享精确 Jacobi 目标；不认证代码实现、稳定性或无限测度数值。 |
| <a id="accepted-m4"></a>M4 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-moment-enclosures.md#m4) | [复核](reviews/jacobi-moment-enclosures.md#m4)；[无追加更正](corrections.md) | 有效区间运算及严格正量前件下的有限指标联合验收、交集与失败解释。 |

### jacobi-asymptotic-gates.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-a1"></a>A1 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a1) | [复核](reviews/jacobi-asymptotic-gates.md#a1)；[无追加更正](corrections.md) | 双侧可比测度的首一范数比与 coboundary；不推出点态比率极限。 |
| <a id="accepted-a2"></a>A2 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a2) | [复核](reviews/jacobi-asymptotic-gates.md#a2)；[无追加更正](corrections.md) | 额外极限或受控展开存在时的斜率、常数和宇称约束；不证明实际展开存在。 |
| <a id="accepted-a3"></a>A3 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a3) | [复核](reviews/jacobi-asymptotic-gates.md#a3)；[无追加更正](corrections.md) | 抽象正 Jacobi 反模型满足结构后果且允许平方根调制和线性漂移；未证明测度双侧可比。 |
| <a id="accepted-a4"></a>A4 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a4) | [复核](reviews/jacobi-asymptotic-gates.md#a4)；[C01](corrections.md#c01) | 形式一次系数及共同可微余项导数门或复圆盘控制下的展开否证。 |
| <a id="accepted-a5"></a>A5 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a5) | [复核](reviews/jacobi-asymptotic-gates.md#a5)；[C01](corrections.md#c01) | 先取形式 q² 系数再取指标极限的三条块结论；不代表固定非零 q 的实际漂移。 |
| <a id="accepted-a6"></a>A6 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a6) | [复核](reviews/jacobi-asymptotic-gates.md#a6)；[C02](corrections.md#c02) | 声明的块分解及加权余项可和前件下 P,Q 正规形传播；系数依赖分解规范。 |
| <a id="accepted-a7"></a>A7 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a7) | [复核](reviews/jacobi-asymptotic-gates.md#a7)；[无追加更正](corrections.md) | 真实有限极限存在下漂移非负与非临界参数公式；接入 A8 另需逐点及加权块门。 |
| <a id="accepted-a8"></a>A8 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a8) | [复核](reviews/jacobi-asymptotic-gates.md#a8)；[C03](corrections.md#c03) | 非临界 θ≠0、谱紧集上的 sqrt(n) 加权实际余项可和前件下实际基本解与 LC/LP。 |
| <a id="accepted-a9"></a>A9 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/jacobi-asymptotic-gates.md#a9) | [复核](reviews/jacobi-asymptotic-gates.md#a9)；[C02](corrections.md#c02), [C03](corrections.md#c03) | 纯无穷位、固定 λ>0 的非实谱紧集实际 O(n^-1/2) 相对误差；临界仅形式诊断与余项门反蕴含。 |

### zero-parameter-domain-and-limit.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-z1"></a>Z1 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z1) | [复核](reviews/zero-parameter-domain-and-limit.md#z1)；[无追加更正](corrections.md) | 指数尾谱测度下零参数多项式图核心、本质自伴性和确定乘法域。 |
| <a id="accepted-z2"></a>Z2 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z2) | [复核](reviews/zero-parameter-domain-and-limit.md#z2)；[无追加更正](corrections.md) | 零参数乘法实现的全连续负谱、逆范数 4 与非紧预解。 |
| <a id="accepted-z3"></a>Z3 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z3) | [复核](reviews/zero-parameter-domain-and-limit.md#z3)；[无追加更正](corrections.md) | λ↓0 时任意逐项合法扩张的强预解极限及负谱投影强趋 I。 |
| <a id="accepted-z4"></a>Z4 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z4) | [复核](reviews/zero-parameter-domain-and-limit.md#z4)；[C11](corrections.md#c11) | 范数预解与一致零隙不足的抽象反例；经典物理 even/Hermite–Jacobi 载体正谱非零及负投影距 I 恒 1。 |
| <a id="accepted-z5"></a>Z5 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z5) | [复核](reviews/zero-parameter-domain-and-limit.md#z5)；[无追加更正](corrections.md) | 经典正参数 distinguished 族在恒等物理识别下的完整域不同；不否定合适图平凡化。 |
| <a id="accepted-z6"></a>Z6 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z6) | [复核](reviews/zero-parameter-domain-and-limit.md#z6)；[无追加更正](corrections.md) | 固定正参数区间图平凡化与边界映射正则前件下的参考及所选扩张预解正则性。 |
| <a id="accepted-z7"></a>Z7 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md#z7) | [复核](reviews/zero-parameter-domain-and-limit.md#z7)；[无追加更正](corrections.md) | 共同有限负带、避零的有界变换或共同隔离有限簇三种独立范数连续充分门。 |

### sonin-boundary-and-metric.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-s1"></a>S1 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/sonin-boundary-and-metric.md#s1) | [复核](reviews/sonin-boundary-and-metric.md#s1)；[无追加更正](corrections.md) | 正实 Euler 坐标与相应两端内积下的伴随和 Gram；不推出域保持或所有位集一致界。 |
| <a id="accepted-s2"></a>S2 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/sonin-boundary-and-metric.md#s2) | [复核](reviews/sonin-boundary-and-metric.md#s2)；[无追加更正](corrections.md) | 有界可逆转移像闭空间的正交投影和相似投影正交判据。 |
| <a id="accepted-s3"></a>S3 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/sonin-boundary-and-metric.md#s3) | [复核](reviews/sonin-boundary-and-metric.md#s3)；[无追加更正](corrections.md) | 所选自伴域约化等价与另外最大域前件下的边界商动作；实际有限位最大域门保留。 |
| <a id="accepted-s4"></a>S4 | 条件接收 / 条件推理 | [HYP · PROOF](../../../spectral-results/realizations/sonin-boundary-and-metric.md#s4) | [复核](reviews/sonin-boundary-and-metric.md#s4)；[无追加更正](corrections.md) | S3 最大域门及有限普通边界三元组下的边界幂等、Riccati 与所有不变域分类。 |
| <a id="accepted-s5"></a>S5 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/sonin-boundary-and-metric.md#s5) | [复核](reviews/sonin-boundary-and-metric.md#s5)；[无追加更正](corrections.md) | 抽象 Fourier 不变 Sonin 型闭空间不足以保持无界算子域的明确反例。 |
| <a id="accepted-s6"></a>S6 | 接收 / 纯证明 | [HYP · PROOF](../../../spectral-results/realizations/sonin-boundary-and-metric.md#s6) | [复核](reviews/sonin-boundary-and-metric.md#s6)；[无追加更正](corrections.md) | 固定有限 S 零端点 Sonin 投影强趋 I，并与任意允许扩张负谱投影强靠近；不选择扩张或给范数极限。 |

### finite-type-trace-anomaly.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-t1"></a>T1 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t1) | [复核](reviews/finite-type-trace-anomaly.md#t1)；[无追加更正](corrections.md) | 固定 conductor/紧支撑阶段、严格 LF 有界集和强对偶；全 LF 卷积连续性按显示标准空间输入使用，不从阶段估计扩大。 |
| <a id="accepted-t2"></a>T2 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t2) | [复核](reviews/finite-type-trace-anomaly.md#t2)；[C04](corrections.md#c04) | S={2,∞} 固定 Haar/PV 规范下标量对角核；每一固定阶段和其有界集任意阶快速余项，不是普通算子迹。 |
| <a id="accepted-t3"></a>T3 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t3) | [复核](reviews/finite-type-trace-anomaly.md#t3)；[C04](corrections.md#c04) | 非负质量1、共同紧窗 profile 平均的标量有限部及强对偶极限；异常为第一矩乘评价。 |
| <a id="accepted-t4"></a>T4 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t4) | [复核](reviews/finite-type-trace-anomaly.md#t4)；[无追加更正](corrections.md) | 固定强对偶和PV规范中 E'_b/C ev_1 的Hausdorff商及profile无关类。 |
| <a id="accepted-t5"></a>T5 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t5) | [复核](reviews/finite-type-trace-anomaly.md#t5)；[无追加更正](corrections.md) | 非周期非负度数 ordinary continuous cyclic cochains 的 cofiber 零次类；向量空间H0与强商拓扑分开。 |
| <a id="accepted-t6"></a>T6 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t6) | [复核](reviews/finite-type-trace-anomaly.md#t6)；[无追加更正](corrections.md) | 卷积代数中 evaluation at identity 不是 augmentation 的具体反例，仅阻断该识别。 |
| <a id="accepted-t7"></a>T7 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t7) | [复核](reviews/finite-type-trace-anomaly.md#t7)；[C04](corrections.md#c04) | 显示迹类强可测、局部迹范数可积、标量=普通迹全部HYP后的profile迹交换及原始家族迹范数发散。 |

### local-overlap-and-precision.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-k1"></a>K1 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k1) | [复核](reviews/local-overlap-and-precision.md#k1)；[无追加更正](corrections.md) | 单素数 Laurent/Poisson 忠实状态和孤立相对项 indefinite；不扩大为完整Weil正性。 |
| <a id="accepted-k2"></a>K2 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k2) | [复核](reviews/local-overlap-and-precision.md#k2)；[无追加更正](corrections.md) | 所有整数层球Gram及指定闭球张成空间的GNS酉识别；球D与shellU反方向。 |
| <a id="accepted-k3"></a>K3 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k3) | [复核](reviews/local-overlap-and-precision.md#k3)；[无追加更正](corrections.md) | 有限段K_N determinant、两端precision及whitening；N=0单独处理。 |
| <a id="accepted-k4"></a>K4 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k4) | [复核](reviews/local-overlap-and-precision.md#k4)；[无追加更正](corrections.md) | 双边卷积inverse/spectrum与literal有限压缩的两端差；先逆与先压缩不可交换。 |
| <a id="accepted-k5"></a>K5 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k5) | [复核](reviews/local-overlap-and-precision.md#k5)；[无追加更正](corrections.md) | 指定双边K-I的indefinite spectrum、非紧性、截段收敛拓扑和有限HS增长。 |
| <a id="accepted-k6"></a>K6 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k6) | [复核](reviews/local-overlap-and-precision.md#k6)；[C09](corrections.md#c09) | 相位盲数据的minimax下界/最优值；确切公式需C实数或用一般复数公式覆盖，仅否定轨道恒定的声明数据。 |
| <a id="accepted-k7"></a>K7 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k7) | [复核](reviews/local-overlap-and-precision.md#k7)；[无追加更正](corrections.md) | 指定complex quotient的involution/二阶类与选定cut/disk填充的Poisson transfer，非内在Hecke。 |
| <a id="accepted-k8"></a>K8 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k8) | [复核](reviews/local-overlap-and-precision.md#k8)；[无追加更正](corrections.md) | standard finite annulus解和指定scalar Tate descent/group-action模型的具体失败，非所有correspondence no-go。 |

### local-hecke-candidate-gates.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-h1"></a>H1 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h1) | [复核](reviews/local-hecke-candidate-gates.md#h1)；[C05](corrections.md#c05) | 指定自伴M/U模型的全部bounded Borel Euler identity、周期模型与两种真空，不决定候选T。 |
| <a id="accepted-h2"></a>H2 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h2) | [复核](reviews/local-hecke-candidate-gates.md#h2)；[C05](corrections.md#c05) | 显示完整自伴域共轭HYP下Fourier/Sonin eigenline及reducing判据。 |
| <a id="accepted-h3"></a>H3 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h3) | [复核](reviews/local-hecke-candidate-gates.md#h3)；[C05](corrections.md#c05) | multiplicity-one scalar Laurent/强交换子候选no-go及inverse Euler泄漏；不排除非平移候选。 |
| <a id="accepted-h4"></a>H4 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h4) | [复核](reviews/local-hecke-candidate-gates.md#h4)；[C05](corrections.md#c05) | constant scalar shift与有限matrix coefficients下的Laurent充要接口；Fourier分支携带factorization HYP。 |
| <a id="accepted-h5"></a>H5 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h5) | [复核](reviews/local-hecke-candidate-gates.md#h5)；[C05](corrections.md#c05) | 显示三对角前算子Sonin四式；bounded分支全域自伴，unbounded分支须指定包含该前算子的自伴extension。 |
| <a id="accepted-h6"></a>H6 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h6) | [复核](reviews/local-hecke-candidate-gates.md#h6)；[C10](corrections.md#c10) | 中心零检验THM；紧诱导Hilbert核bounded/selfadjoint分支仅在紧开子群、smooth finite-dimensional unitary type及locally constant compactly supported type kernel条件下THM-COND。 |
| <a id="accepted-h7"></a>H7 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h7) | [复核](reviews/local-hecke-candidate-gates.md#h7)；[无追加更正](corrections.md) | p odd指定splitting/Weil模型的spherical corner非零候选no-go、Iwahori非固定性与已证明compact-open的Sonin stabilizer入口。 |
| <a id="accepted-h8"></a>H8 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h8) | [复核](reviews/local-hecke-candidate-gates.md#h8)；[C12](corrections.md#c12) | literal dyadic lift的integral b∈Z2相位表与n(1)泄漏；外部type facts按relevant gamma入口及complex-algebra层级。 |
| <a id="accepted-h9"></a>H9 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h9) | [复核](reviews/local-hecke-candidate-gates.md#h9)；[C05](corrections.md#c05) | 全双边bounded rank-two pinching解析prototype；Sonin/Fourier/bandwidth通过，不是genuine B2。 |
| <a id="accepted-h10"></a>H10 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h10) | [复核](reviews/local-hecke-candidate-gates.md#h10)；[无追加更正](corrections.md) | bounded invertible similarity保持selfadjoint的充要metric gate与非正交type family，非unbounded域搬运。 |
| <a id="accepted-h11"></a>H11 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h11) | [复核](reviews/local-hecke-candidate-gates.md#h11)；[无追加更正](corrections.md) | canonical Jacobi正交基、common invariant core、unitary域相容bridge全部已给后的完整defect equation及scalar必要条件。 |
| <a id="accepted-h12"></a>H12 | 保留规格 / 计划规格 | [HYP · PROOF](../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h12) | [复核](reviews/local-hecke-candidate-gates.md#h12)；[无追加更正](corrections.md) | 三基/domain/groupoid/correspondence接口PLAN；压缩缺陷公式及完整群律时reducing的初等检验片段接收。 |

### lattice-gallery-and-stratum-descent.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-g1"></a>G1 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g1) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g1)；[无追加更正](corrections.md) | 固定几何untilt DVR的秩二格树及每个有限配置的e^{-td}/r^d正核；尺度p外加，树非p+1局部有限。 |
| <a id="accepted-g2"></a>G2 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g2) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g2)；[C05](corrections.md#c05) | 选定测地线与闭球子空间酉同构和actual determinant高度；projectivization丢中心degree。 |
| <a id="accepted-g3"></a>G3 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g3) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g3)；[无追加更正](corrections.md) | fixed framed endpoints的两/三步中间格点集及完整旗标incidence；四类模式不是四条链。 |
| <a id="accepted-g4"></a>G4 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g4) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g4)；[无追加更正](corrections.md) | unreduced actual边词dagger/degree及scalar端点核只沿测地线相乘的范围。 |
| <a id="accepted-g5"></a>G5 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g5) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g5)；[无追加更正](corrections.md) | 有限pointed Hilbert对象tensor及带历史UCP复合/coherence；是抽象prototype，不是actual Hecke。 |
| <a id="accepted-g6"></a>G6 | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g6) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g6)；[无追加更正](corrections.md) | 最小Gram嵌入非满、HS伴随与该Schur模型无UCP左逆；不排除新系数/correspondence。 |
| <a id="accepted-g7"></a>G7 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g7) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g7)；[无追加更正](corrections.md) | 已给effective framed配置、固定全部相对位置、常值系数和identity有限Gram商的下降。 |
| <a id="accepted-g8"></a>G8 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g8) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g8)；[无追加更正](corrections.md) | 指定cover/rigidified lifts/integer cocycle及允许diagonal gauge内的phase Čech障碍。 |
| <a id="accepted-g9"></a>G9 | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g9) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g9)；[C06](corrections.md#c06) | 单纤维位置/Gram gap/rank THM；实际locally spatial chart、lift、Grassmannian态射及逼近拓扑HYP后的scalar norm连续性no-go THM-COND。 |
| <a id="accepted-g10"></a>G10 | 保留规格 / 计划规格 | [HYP · PROOF](../../../arithmetic-geometry/proofs/lattice-gallery.md#g10) | [复核](reviews/lattice-gallery-and-stratum-descent.md#g10)；[C06](corrections.md#c06) | 实际Hecke系数类别、completed relative tensor、pushforward/积分、base change和unframed下降仍未给的PLAN。 |

### relative-comparison-boundaries.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-audit_one"></a>audit_one | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/relative-comparison.md#audit_one) | [复核](reviews/relative-comparison-boundaries.md#audit_one)；[无追加更正](corrections.md) | 有限S的开稠密非零locus、实际变换群胚和fully faithful inclusion。 |
| <a id="accepted-audit_two"></a>audit_two | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/relative-comparison.md#audit_two) | [复核](reviews/relative-comparison-boundaries.md#audit_two)；[C07](corrections.md#c07) | restriction image商bornology及finite-support crossed product有界箭头；按此靶定义实际为bornological同构，未构造独立open algebra。 |
| <a id="accepted-audit_three"></a>audit_three | 条件接收 / 条件推理 | [HYP · PROOF](../../../arithmetic-geometry/proofs/relative-comparison.md#audit_three) | [复核](reviews/relative-comparison-boundaries.md#audit_three)；[C07](corrections.md#c07) | 已给complete convex bornological两端及bounded extension后的ordinary cyclic chain/cochain方向、cone符号和shift。 |
| <a id="accepted-audit_four"></a>audit_four | 接收 / 纯证明 | [HYP · PROOF](../../../arithmetic-geometry/proofs/relative-comparison.md#audit_four) | [复核](reviews/relative-comparison-boundaries.md#audit_four)；[C07](corrections.md#c07) | idele locus在adele restricted-product拓扑非开的具体反例，仅阻断普通开对推理。 |
| <a id="accepted-audit_five"></a>audit_five | 保留规格 / 计划规格 | [HYP · PROOF](../../../arithmetic-geometry/proofs/relative-comparison.md#audit_five) | [复核](reviews/relative-comparison-boundaries.md#audit_five)；[无追加更正](corrections.md) | ordinary cochain cofiber、候选completed semilocal cone、global operator-valued cokernel、Picard pair四对象保持类型的PLAN。 |
| <a id="accepted-audit_six"></a>audit_six | 保留规格 / 计划规格 | [HYP · PROOF](../../../arithmetic-geometry/proofs/relative-comparison.md#audit_six) | [复核](reviews/relative-comparison-boundaries.md#audit_six)；[无追加更正](corrections.md) | 异常类比较仍缺actual cochain map/zigzag/class lift及目标completion；当前最长箭头为image前代数同构。 |

### smooth-weil-compression.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-w1"></a>W1 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w1) | [复核](reviews/smooth-weil-compression.md#w1)；[无追加更正](corrections.md) | 径向半密度字典及 L2(dx) 酉延拓；不处理一般 Sonin 最大域。 |
| <a id="accepted-w2"></a>W2 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w2) | [复核](reviews/smooth-weil-compression.md#w2)；[无追加更正](corrections.md) | 标准正实偶光滑平移族、实际等距性和精确 prime-power 采样。 |
| <a id="accepted-w3"></a>W3 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w3) | [复核](reviews/smooth-weil-compression.md#w3)；[无追加更正](corrections.md) | 基本加性特征、未重标规范下的单个有限位负号及零对角。 |
| <a id="accepted-w4"></a>W4 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w4) | [复核](reviews/smooth-weil-compression.md#w4)；[无追加更正](corrections.md) | 完整 Gamma multiplier 和 Fourier 积分；不含极点评值。 |
| <a id="accepted-w5"></a>W5 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w5) | [复核](reviews/smooth-weil-compression.md#w5)；[无追加更正](corrections.md) | 两个解析 Mellin 矩、精确本原基/投影和继承 Gram；不作几何 degree 识别。 |
| <a id="accepted-w6"></a>W6 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w6) | [复核](reviews/smooth-weil-compression.md#w6)；[无追加更正](corrections.md) | 声明的两位模型三部分完整相加与精确本原消极点。 |
| <a id="accepted-w7"></a>W7 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w7) | [复核](reviews/smooth-weil-compression.md#w7)；[无追加更正](corrections.md) | 固定实偶符号的周期化及完整三项列滤波；无块外边界项。 |
| <a id="accepted-w8"></a>W8 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w8) | [复核](reviews/smooth-weil-compression.md#w8)；[C08](corrections.md#c08) | 非零 lag 的核、严格负系数和确定性指数尾；对角另用完整积分。 |
| <a id="accepted-w9"></a>W9 | 保留规格 / 计划规格 | [HYP · PROOF](../../../weil-operator/supplements/smooth-weil-compression.md#w9) | [复核](reviews/smooth-weil-compression.md#w9)；[无追加更正](corrections.md) | 继承谱与裸几何谱的接口；保留正式未决状态及缺证门。 |

### compression-certificates.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-b1"></a>B1 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b1) | [复核](reviews/compression-certificates.md#b1)；[无追加更正](corrections.md) | 端点安全换元、缩放和实指数矩尾；不接收具体 bump 数值球。 |
| <a id="accepted-b2"></a>B2 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b2) | [复核](reviews/compression-certificates.md#b2)；[无追加更正](corrections.md) | 实轴全局 multiplier 界及开条带全纯对称表达。 |
| <a id="accepted-b3"></a>B3 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b3) | [复核](reviews/compression-certificates.md#b3)；[无追加更正](corrections.md) | 实际有限和球前提下的 signed remainder 解析规则；无案例数值接收。 |
| <a id="accepted-b4"></a>B4 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b4) | [复核](reviews/compression-certificates.md#b4)；[无追加更正](corrections.md) | 真实导数范数控制的频率尾与合法粗 majorant 路径；实际 D4 上界缺失。 |
| <a id="accepted-b5"></a>B5 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b5) | [复核](reviews/compression-certificates.md#b5)；[无追加更正](corrections.md) | 对角 Taylor/求积/频率尾分账；原配置不作为实际执行证据。 |
| <a id="accepted-b6"></a>B6 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b6) | [复核](reviews/compression-certificates.md#b6)；[无追加更正](corrections.md) | 直接周期化频率尾及显式正项和上界；不同于 Fourier lag 尾。 |
| <a id="accepted-b7"></a>B7 | 条件接收 / 条件推理 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b7) | [复核](reviews/compression-certificates.md#b7)；[无追加更正](corrections.md) | 真实矩阵球、完整有序谱隔离和严格 Weyl 外扩到惯性/秩/radical 的条件蕴含。 |
| <a id="accepted-b8"></a>B8 | 条件接收 / 条件推理 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b8) | [复核](reviews/compression-certificates.md#b8)；[无追加更正](corrections.md) | verified Cholesky/solve/逆范数前提下的广义谱和独立 gap 下界。 |
| <a id="accepted-b9"></a>B9 | 保留规格 / 计划规格 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#b9) | [复核](reviews/compression-certificates.md#b9)；[无追加更正](corrections.md) | 原包身份、数学包围来源、schema 与失败语义的接入契约。 |
| <a id="accepted-f1"></a>F1 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#f1) | [复核](reviews/compression-certificates.md#f1)；[无追加更正](corrections.md) | 指定裸测地线系数映射的本原几何 Gram、精确谱与 determinant。 |
| <a id="accepted-f2"></a>F2 | 条件接收 / 条件推理 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#f2) | [复核](reviews/compression-certificates.md#f2)；[无追加更正](corrections.md) | 真负方向排除正合同；几何广义谱共同交空排除同坐标比例。 |
| <a id="accepted-f3"></a>F3 | 保留规格 / 计划规格 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#f3) | [复核](reviews/compression-certificates.md#f3)；[无追加更正](corrections.md) | 全部十二案及两 bump 缺项台账；原文目标值仅报告。 |
| <a id="accepted-f4"></a>F4 | 条件接收 / 条件推理 | [HYP · PROOF](../../../weil-operator/supplements/compression-certificates.md#f4) | [复核](reviews/compression-certificates.md#f4)；[无追加更正](corrections.md) | 原包及可信实际验证职责到完整十二案结论的条件接口。 |

### signed-inertia-density.md

| 锚点 | 主裁定 / 类型 | 原稿 HYP/PROOF | 独立复核 / 更正 | 允许引用的范围 |
|---|---|---|---|---|
| <a id="accepted-d1"></a>D1 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/signed-inertia-density.md#d1) | [复核](reviews/signed-inertia-density.md#d1)；[无追加更正](corrections.md) | 两矩余维二、极点一正一负秩二的惯性计数预算；不假定极点范数有界。 |
| <a id="accepted-d2"></a>D2 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/signed-inertia-density.md#d2) | [复核](reviews/signed-inertia-density.md#d2)；[C08](corrections.md#c08), [C12](corrections.md#c12) | 正实偶 bump 的解析非零性和有限零集；非零性不依赖有限负块。 |
| <a id="accepted-d3"></a>D3 | 接收 / 纯证明 | [HYP · PROOF](../../../weil-operator/supplements/signed-inertia-density.md#d3) | [复核](reviews/signed-inertia-density.md#d3)；[C08](corrections.md#c08) | 实 Wiener 符号及零集测度零到三序列惯性比例；rho_minus 仅知非负。 |
| <a id="accepted-d4"></a>D4 | 条件接收 / 条件推理 | [HYP · PROOF](../../../weil-operator/supplements/signed-inertia-density.md#d4) | [复核](reviews/signed-inertia-density.md#d4)；[C08](corrections.md#c08) | 同一模型的一个确证本原有限负方向到真实负弧、rho_minus>0 和正线性密度。 |
| <a id="accepted-d5"></a>D5 | 保留规格 / 计划规格 | [HYP · PROOF](../../../weil-operator/supplements/signed-inertia-density.md#d5) | [复核](reviews/signed-inertia-density.md#d5)；[C08](corrections.md#c08) | C08 两条最小依赖链及完整有限表/单个负方向证据门的接口。 |

## OPEN / VALUE：尚未取得的实际输入

条件接收只接收所写条件推理，未证明现实模型满足全部条件。最大域约化、一般有限位强渐近、临界差分分类、指定无限实现、genuine B2、实际 Hecke pull–push、具体 whole-stack 测试 chart、独立完成化靶及其理想/迹映射继续保留门。PLAN 是可引用规格，未执行的接口没有因加入本包而完成。

FTA companion 的十二案与两份 bump 记录均缺实际 payload；F3 保留缺项表，B7–B9/F4 是验收契约，不能引用原文报告数值作为已认证结论。F2 的有限负惯性否证及 D4 的严格正负密度只在取得同模型严格证据后成立。D2/D3 的解析非零与符号比例极限独立接收，但不附密度数值或有效大指标起点。

本区不结清全参数 NX、压缩换位子、普通迹类、路线 C 指定实现、真实基态、终端忠实性或 RH；也不修改 audit_twenty_seven、其他添加区、GitHub 或生成 audit_twenty_eight。可用增量的价值是把解析工具、明确的有限模型、候选否证和实际证据门分列为可审阅的引用入口。
