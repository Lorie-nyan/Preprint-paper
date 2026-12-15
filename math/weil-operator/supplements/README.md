# Weil 算子补证索引

本目录保存规范论文未完整展开的证明、反例、条件接口和有限证书。每份文件都有自己的对象、定义域、参数范围和状态；索引只负责导航，不能把不同对象的结果拼接成新的全参数定理。

## 完整型、谱底与投影

- [完整半局部 Weil 型](complete-semilocal-weil-form.md)：共同型域、端点作用式、图范数核、Schur 补、完整补空间下界、残差和谱投影接口。
- [谱底重数与投影](spectral-bottom-multiplicity-and-projections.md)：谱簇投影、归一化、有限截断极限和指定方向识别的条件。
- [窗口单调性](window-monotonicity.md)：完整底的窗口变化和严格域比较。
- [窗口谱二分](window-spectral-dichotomy.md)：谱底、宇称分支和条件性二分。
- [光滑压缩与惯性](smooth-weil-compression.md)、[压缩证书](compression-certificates.md)、[符号惯性密度](signed-inertia-density.md)：有限证书和负方向密度的使用边界。

## 核、正性与实零点

- [经典 E 映射与极点缺陷](classical-e-map-and-pole-defect.md)：Poisson、Mellin、完整型和秩二极点缺陷。
- [正基态判据](positive-ground-state-criterion.md)：正性、半群和基态方向的条件比较。
- [实零点反例](real-zero-function-counterexamples.md)：说明全实简单零点、均值、曲率和局部零数不能互相替代。
- [核导数与近零簇穷尽](derivative-cluster-exhaustion.md)：导数族、外尾恒等式和近零谱簇的强穷尽；不自动识别真实基态。
- [Riemann 核硬截断](riemann-kernel-truncation.md)：候选核、完整残差、算子域和极限选择问题。

## 边界、接触与控制模型

- `limit/`：Mellin 边界、原函数秩二交换子、对数 Laplace 模型、接触证书和离线零点响应。
- `finite/`：有限窗口、矩层级、Schur 补、惯性计数和严格区间证书。
- `object/`：半线核、Perron–Frobenius、连续卷积核实零点和其他对象级补证。
- `semilocal/`：半局部 Jacobi、Toeplitz、Riesz 投影和弱 Sonin 形式。
- `uv/`：压缩算子、Calkin 代数、Dirac 正规性、乘法有界性和截断接口。
- `zeros/`：显式公式、零点和、零点计数上界及其证明边界。

这些子目录中的长篇文件按标题和对象自足阅读；若文件引用了另一个补证，应同时核对其前件和状态，不要只依据索引标题判断结论强度。

## 使用纪律

补证可用于解释主论文的定义、证明机制和失败边界，但不能把以下内容混为一谈：去极点模型与完整模型、有限 Ritz 上界与完整谱下界、近零簇与谱底、数值证书与解析定理、作者自查与独立复核。来源和复核记录见 [专题来源](../sources.json) 与 [复核 README](../reviews/README.md)。
