# 数学

按可单独陈述的问题组织。下表说明各稿的研究范围，数学结论及前提仍以相应版本正文为据。

| 问题 | 阅读入口 | 使用边界 |
|---|---|---|
| 紧算子的谱尾如何计数，微分算子怎样选取边界条件 | [半局部集中](spectral-results/concentration/main.md)、[闭实现](spectral-results/realizations/main.md)、[Prolate 模型](spectral-results/prolate-models/README.md) | 分清集中算子、微分模型与完整带符号算子 |
| 正半定商能保留哪些迹，格与有效性怎样下降 | [迹与商](arithmetic-geometry/trace-and-quotient.md)、[有效性](arithmetic-geometry/effectivity-and-descent.md)、[格的变化](arithmetic-geometry/lattice-and-variation.md) | 具体实二次域的阈值稿保留类数为一的假设 |
| 缩放、算术求和与双重截断怎样衔接 | [缩放谱几何](scaling/Scaling_geometry_Sonin_prolate.pdf) | 分清乘法圆、整函数商与 Sonin 压缩 |
| 正交多项式怎样重建 Weil 型 | [Euler–Gamma 论文](euler-gamma/papers/euler-gamma.pdf)、[速率补充](euler-gamma/supplements/rates.md) | 固定窗的重建与固定单素数的逆 Gram 极限分别陈述 |
| 源的泄漏怎样控制近零谱 | [合稿](prolate-residuals/papers/leakage-and-clusters.pdf)、[近零簇分稿](prolate-residuals/papers/near-zero-clusters.pdf)、[强残差分稿](prolate-residuals/papers/strong-residual.pdf) | 合稿与分稿的半径估计不同。近零谱簇本身不识别真实基态 |
| 去极点、重数与正则性之间有什么关系 | [去极点英文稿](weil-operator/papers/polefree-weil-form.pdf)、[中文扩展](weil-operator/papers/polefree-weil-form.md)、[重数转移](weil-operator/papers/multiplicity-regularity.tex)、[宇称](weil-operator/papers/ground-parity-noncrossing.pdf) | 去极点结论不能自动移植到保留双极点的完整型 |
| 固定算术像下如何使源能量最小 | [Arithmetic Prolate 合订稿](arithmetic-prolate/arithmetic-prolate.pdf)、[TeX](arithmetic-prolate/arithmetic-prolate.tex)、[原始证书包](arithmetic-prolate/arithmetic-prolate-certificates.zip) | 23 章与 4 个附录。证书范围按包内 cases.tsv 与 recovery.tsv 核对 |

## 证明与补充

[有限 Euler 位集的识别](prolate-residuals/supplements/euler-identifiability.md)允许按量词选择源与窗口，不能把这样的识别换成对所有预定源的分离。[相邻两模的 Gram 比较](prolate-residuals/supplements/adjacent-source-gram.md)保留了两种源像的极限和第二独立方向。

可单独检索[有限 Hankel 反例](weil-operator/supplements/finite-hankel-sign-counterexamples.md)、[实零点函数反例](weil-operator/supplements/real-zero-function-counterexamples.md)与[格链反例](arithmetic-geometry/proofs/lattice-gallery.md)。有限模型的反例应当连同其作用对象阅读。

使用补证前请读[出处与限制](SOURCES.md)。涉及数值的目录保留生成程序、输出和作者当时的复核记录。需要复用时，分别核对输入与结论，尤其注意固定参数、充分大参数、全参数之间的区别。

数学物理另见[杨–米尔斯专题](../physics/README.md)。
