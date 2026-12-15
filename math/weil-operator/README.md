# 完整半局部 Weil 算子

本专题研究完整半局部 Weil 算子的闭型、自伴实现、谱底重数、宇称、窗口变化和实零点接口。它服务于仓库的 Weil–Sonin 主线：完整对象必须同时保留阿基米德项、全部有效素数幂和两个极点贡献；去极点模型、集中算子或有限截断的结论不能直接替代完整算子结论。

## 推荐阅读顺序

1. 先读 [专题主线说明](main.md)，了解完整型、谱底、GAP1、接触响应和 GAP2 的逻辑关系。
2. 再读 [重数与正则性论文](papers/multiplicity-regularity.tex)，掌握原函数交换子、正则性缺陷和两个宇称谱底的关系。
3. 读 [基态宇称与无交叉](papers/ground-parity-noncrossing.tex) 及其 [PDF](papers/ground-parity-noncrossing.pdf)，了解完整极点项、首次接触和参数分支。
4. 读 [去极点 Weil 型](papers/polefree-weil-form.md)，理解三块分解、Perron–Frobenius 基态和“去极点型不是 Dirichlet 型”的边界。
5. 读 [单重性下的实零点定理](papers/real-zeros-simplicity.md)，区分有限型、无穷型和核极限中的实零点结论。
6. 最后按需要查阅 [补证索引](supplements/README.md)、[来源清单](sources.json) 和 [复核边界](reviews/README.md)。

## 对象与结论边界

| 对象 | 本专题给出的内容 | 不能由它直接推出 |
|---|---|---|
| 完整 Weil 闭型与自伴算子 | 共同型域、端点作用式、谱底投影、重数转移和窗口连续性 | 全参数 GAP1 已完成 |
| 去极点 Weil 型 | 三块分解、正基态和分布实现 | 去极点基态等于完整算子基态 |
| 有限 Ritz 或压缩 | 固定窗口的上界、残差和投影估计 | 完整补空间不存在更低谱 |
| 单重性下的实零点 | 有限矩阵型、无穷型 form-core 和核极限定理 | 真实算术对象自动满足单重性假设 |
| 接触响应与控制模型 | 条件性接触恒等式、分支判据和证书 | 任意有限参数证书覆盖所有窗口 |

固定窗口中，完整底单重等价于两个宇称扇区的最低值不同；底单重且为偶等价于偶扇区最低值严格低于奇扇区最低值。参数连续性和小窗口偶基态锚点把全参数单重性与 GAP1 联系起来，但这仍是待证明的全参数命题。

## 补证、数值与复核

- [补证索引](supplements/README.md)：按完整对象、核与正性、边界/接触、零点侧、有限证书、半局部 Jacobi/Toeplitz 和压缩实现分组。
- [有限 Hankel 证书](supplements/certificates/README.md)：只提供有限模型的有理计算和复核材料，不承担无限维 Weil 谱证明。
- [数值目录](numerics/polefree-realzeros/README.md)：数值脚本只作佐证，不能把抽样或 Ritz 上界写成定理。
- [复核与来源](reviews/README.md)：区分作者自查、独立复核、来源导入和本次整理；状态以各正文的明确前件为准。

补证中的一般定理、条件接口、反例和数值证书应按各自文件的对象范围使用。它们不恢复已经停止的旧研究安排，也不把有限窗口或控制模型外推成真实算术族的全参数结论。

## 与其他专题的关系

- [Weil–Sonin 主论文](../SOURCES.md#wsc)提供完整型和正则基态问题的统一入口。
- [Prolate 与残差](../prolate-residuals/README.md)维护强残差和近零谱簇；其结果不能自动识别完整 Weil 真基态。
- [Arithmetic-Prolate](../arithmetic-prolate/arithmetic-prolate.pdf)维护最小能量商、定义域和半局部接口；与本专题共享若干算子模型，但不共享未经证明的谱识别结论。
