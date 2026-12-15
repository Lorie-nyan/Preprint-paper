# Prolate 泄漏、强残差与近零谱簇

本项目研究 prolate（时频集中）函数经过算术求和后，对完整半局部 Weil 算子产生的两类可验证现象：一是候选向量的强残差，二是完整算子在零附近的谱簇。它们提供试探向量、泄漏估计和有限维比较工具，但不等同于完整 Weil 算子的真实基态，也不单独推出 GAP1、GAP2 或 Riemann 假设。

## 先读什么

1. [强残差论文](papers/strong-residual.tex)：固定的偶 prolate 0/4 算术候选、完整算子作用和无对数强残差上界。
2. [近零谱簇论文](papers/near-zero-clusters.tex)：任意预先指定的簇大小，以及由 prolate 泄漏控制的对称近零区间。
3. [证明归属与实际消费者](dependencies.md)：说明 SRB、PL、补充证明和 Weil–Sonin/Arithmetic-Prolate 的实际依赖。
4. [谱簇与重建补充](supplements/prolate-spectral-transfer.md)：三模求和像、偶投影、完整矩阵重建和增长素数预算。
5. [版本比对](reviews/pl-version-comparison.md)：记录 PL 不同来源的陈述、标签和证明归属如何合并。

PDF 版本与 TeX 正文位于 `papers/`；补充文件位于 `supplements/`；来源、构建和复核记录位于项目根目录的 JSON 与 `reviews/` 文件中。

## 两个核心结果

| 结果 | 主要结论 | 适用边界 |
|---|---|---|
| SRB 强残差 | 对固定的偶 0/4 prolate 算术候选，保留阿基米德项、全部有效素数幂和两个极点项，得到显式的完整作用残差上界；另有自然尺度测试说明固定有限测试族只捕获残差能量的可忽略部分。 | 这是指定候选的作用残差，不是最低特征值或真实基态的识别。 |
| PL 近零谱簇 | 对每个预先指定的维数 `m`，在充分大的参数下构造至少 `m` 维试探子空间，使完整 Weil 算子的作用范数在对称区间内足够小；区间半径由 prolate 泄漏控制。 | 不需要零点假设，也不保证正、负两侧分别有本征值，不给出基态方向。 |

PL 的试探空间由满足 `f(0)=0`、`\hat f(0)=0` 的 prolate 组合构成，再经过算术求和映射进入对数窗口。核心误差不是源函数的带外泄漏本身，而是完整算术作用、乘法平移、Gamma 乘子和极点修正共同产生的目标空间残差。

## 证明和补充文件

- `supplements/auxiliary-source-completion.md`：辅助源与完整 Euler 外场。
- `supplements/bessel-volterra-source-model.md`：Bessel–Volterra 源模型及其完整证明。
- `supplements/exterior-truncation.md`：外侧截断、Poisson 范数和全通道截断界。
- `supplements/moment-kernel-stability.md`：矩核稳定性、误差预算和结构化比较。
- `supplements/prolate-phase-and-rank.md`：prolate 相位、秩和简单性。
- `supplements/hermite-reference-truncation.md`：Hermite 参考算子和 Gram 截断误差。
- `supplements/adjacent-source-gram.md`：Arithmetic-Prolate 相邻源的 Gram 与 `Ξ` 接口。
- `supplements/prolate-spectral-transfer.md`：三模谱簇传递和有限矩阵重建。

这些文件按具体定理、标签和文件名相互引用。`dependencies.md` 是归属总表；遇到不同文件重复陈述时，以它列出的唯一证明和适用范围为准。

## 与其他项目的关系

- [Weil–Sonin 主论文](../SOURCES.md#wsc)消费完整源、计数误差和外部场输入，但仍需独立证明真实谱底识别。
- [Arithmetic-Prolate](../arithmetic-prolate/arithmetic-prolate.pdf)消费相邻源、有限 Euler 运输和 Gram 比较；本项目不替代其商空间或定义域证明。
- [谱论成果](../spectral-results/README.md)研究集中算子谱尾、闭实现和边界；prolate 泄漏计数不能直接改写成完整 Weil 最低谱。
- [完整 Weil 算子](../weil-operator/README.md)负责谱底、宇称和实零点接口；本项目的残差或近零簇只是输入，不是结论。

## 阅读时必须区分

1. 源函数的带外泄漏、算术像的强残差、有限矩阵的 Ritz 上界和完整自伴算子的真实谱是不同对象。
2. 近零谱簇只说明有较小的谱值存在，不说明哪个向量是最低向量，也不说明谱底单重。
3. 固定参数、固定试探族和固定窗口的估计不能外推为全参数估计。
4. 编译、哈希或版本比对只确认文件一致性，不提高数学结论的证明等级。
