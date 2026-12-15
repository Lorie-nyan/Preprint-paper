# 算术结构、迹与下降

本专题整理一组可以独立阅读的算术几何、泛函分析和谱论结果。材料来自原有 Weil、Möbius、迹和下降方向，但当前目录按**数学对象与证明接口**组织，不再按旧研究路线或工作批次组织。

专题的中心问题有三类：

1. 正半定型取商后，哪些谱信息仍然保留，什么时候可以把商上的结论提升回原对象；
2. 有限型 Picard、松弛对象、等变指标和 Cartier 除子之间，哪些有效性或下降推论成立，哪些会被反例阻断；
3. 格链、局部球、Hecke 候选和 Möbius 材料如何给出可核对的局部模型，以及这些模型在哪里停止向完整算术对象外推。

本专题不声称完成 Weil 正性、GAP1、Riemann 假设或任一全局算术对应。每篇文件都把 `HYP`、`DEP/SOURCE`、`CLAIM`、`THM-COND`、`PLAN` 和反例边界分开写明；阅读时应以正文中的具体定理和假设为准。

## 推荐阅读路径

### 第一阶段：先确定对象和保真条件

1. [迹、退化商与谱保留](trace-and-quotient.md)先说明正半定商、形式域、精确保迹判据以及删谱反例。它是理解本专题“取商后还能保留什么”的总入口。
2. [有限型截断的标量迹异常与相对上链](proofs/finite-type-trace-anomaly.md)说明普通算子迹、有限部和相对上链之间的差别，避免把形式迹等同于已证的迹类恒等式。
3. [固定重集的离散迹与函数域分歧扇区](proofs/discrete-trace.md)给出固定重集、Gram 矩阵和函数域分歧扇区中的离散计算；它不自动适用于数域的连续范数群。

### 第二阶段：阅读有效性和下降

4. [有效性、族指标与下降](effectivity-and-descent.md)是总览，区分有限群族、松弛 Picard、解析环带、framed 来源和 Cartier 秩一片段。
5. [有限型与松弛 Picard 对象的有效性](proofs/effectivity-thresholds.md)给出有限型计数和松弛对象的饱和 Borel 结论，说明两种“有效性”不能混用。
6. [类数为一的实二次域有效性阈值](proofs/real-quadratic-effectivity.md)提供一个完整的实二次域阈值实例，并标出证明依赖和未覆盖的推广。
7. [格、系数与测试对象的变化](lattice-and-variation.md)处理 GL₂ 格链、完成 tensor、范数和总变差；它是研究局部模型能否下降到全局对象的主要入口。
8. [固定 DVR 的格链、有限复合与分层下降](proofs/lattice-gallery.md)把格链和有限 gallery 写成可检查的定理、条件定理与计划接口。

### 第三阶段：局部模型、Hecke 候选和尺度刚性

9. [局部球重叠核、有限精度与下降边界](proofs/local-overlap-and-precision.md)集中讨论有限 Gram、端点差、非紧性和精度预算。
10. [相容复结构与有限负惯性指数](proofs/indefinite-forms.md)说明有限负惯性、Jordan 链和相容复结构的线性代数边界。
11. [局部限制与相对复形的对象边界](proofs/relative-comparison.md)区分有限地方集、bornology、实际群胚和未完成的相对映射。
12. [局部 Hecke 候选的作用、端点与 Jacobi 缺陷](proofs/local-hecke-candidate-gates.md)记录 Hecke/Jacobi 候选的完整对象、端点方程和 `THM-COND`/`PLAN` 停止点。
13. [稠密标度作用下的凸函数与 Radon 测度](proofs/scaling-rigidity.md)给出尺度不变性和测度分类的独立结果。

### 第四阶段：Möbius 和的增长材料

14. [平滑 Möbius 和的增长指数与方差障碍](proofs/mobius-growth-and-variance.md)给出固定高度增长指数、平滑和的方差读法以及真实素数块的独立平方反例。它用于限制某些外推，不是 RH 证明。

## 文件索引与边界

| 文件 | 主要对象 | 阅读时要注意 |
|---|---|---|
| `trace-and-quotient.md` | 正半定商、保迹、删谱与条件 RH 终点 | 商正性不等于原迹非负；必须有保迹比较。 |
| `effectivity-and-descent.md` | 指标、截面、有限型/松弛 Picard、解析层与 Cartier 片段 | 正指标不自动给平凡等型、全局截面或 line subbundle。 |
| `lattice-and-variation.md` | GL₂ 格、完成 tensor、局部球、cutoff 和总变差 | 局部模型与全局算术对象之间的相对映射仍需单独证明。 |
| `proofs/discrete-trace.md` | 离散迹、Gram 矩阵和函数域扇区 | 只在文件列出的固定重集和分歧假设下使用。 |
| `proofs/effectivity-thresholds.md` | 有限型与松弛对象的有效性 | 饱和 Borel 集的零一律不等于算术有效性。 |
| `proofs/finite-type-trace-anomaly.md` | 有限截断、异常线和相对上链 | 形式上的普通迹需要额外迹类和域条件。 |
| `proofs/indefinite-forms.md` | 相容复结构、限制辛群、Shale 判据 | 无限维版本需要说明拓扑和实现空间。 |
| `proofs/lattice-gallery.md` | DVR 格链、gallery 和分层下降 | `THM-COND` 与 `PLAN` 不是已完成的全局定理。 |
| `proofs/local-hecke-candidate-gates.md` | Borel/Euler 包、Sonin、Jacobi 和 pinching | 候选作用的必要条件不构成完整 Hecke 对应。 |
| `proofs/local-overlap-and-precision.md` | 局部球重叠、有限 Gram 和精度 | 有限段逆与双边逆的次序会产生不同端点项。 |
| `proofs/mobius-growth-and-variance.md` | Möbius 增长和素数块方差 | 反例用于阻止过强外推，不改变主线开放性。 |
| `proofs/real-quadratic-effectivity.md` | 实二次域类数一阈值 | 结论依赖文件中明确的类数和理想计数假设。 |
| `proofs/relative-comparison.md` | 相对限制、有限地方和实际群胚 | 计划接口仍需实际完成化映射和对象类型。 |
| `proofs/scaling-rigidity.md` | 稠密尺度作用与 Radon 测度 | 结论是独立的尺度刚性结果，不是 Weil 正性。 |

## 证据、来源和状态

- [sources.json](sources.json) 是本专题的来源和派生文本索引，记录固定原文段、来源指纹和当前文件的对应关系。
- 每篇证明文件中的 `HYP`、`DEP/SOURCE`、`CLAIM`、`VALUE`、`CHECK` 和 `PLAN` 是局部状态标签；它们不能被本 README 合并成更强的全局结论。
- `archive`、`legacy` 或来源快照只用于追溯。当前阅读应优先使用上表列出的规范文件，再按正文中的文件名和定理名回查来源。
- 形式整理、链接修复和文件搬迁不构成新的独立数学复核；外部文献的结论仍受各文件列出的版本和引用范围限制。

## 与仓库其他项目的关系

本专题为 `framework`、`weil-operator`、`arithmetic-prolate` 和 `prolate-residuals` 提供对象边界和反例。它不替代这些项目的自伴实现、prolate 谱计数或完整 Weil 型证明。跨项目引用应使用具体文件、章节和定理名，并保留源对象的定义域、内积、拓扑和参数范围。

从本目录继续阅读时，建议先读 `trace-and-quotient.md` 和 `effectivity-and-descent.md`，再根据问题选择 `lattice-and-variation.md`、局部 proof 文件或 Möbius 材料；不要把不同对象的“正性”“迹”“下降”或“有效性”直接拼接成一个未声明的定理。
