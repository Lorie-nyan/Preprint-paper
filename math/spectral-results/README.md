# 独立谱论成果

`spectral-results/` 保存与主线 Weil 论文相邻、但对象和结论独立的谱论结果。目录分成三条阅读线：集中算子零端谱尾、微分/边界闭实现，以及 prolate 模型的相积分和谱流。它们提供定义域、谱投影、计数和参数极限方面的工具，不组成 GAP1 或 GAP2 的完整前置证明。

## 导航总表

| 阅读线 | 入口 | 研究对象 | 当前边界 |
|---|---|---|---|
| 集中算子 | [concentration/README.md](concentration/README.md) | Euler 通道压缩、临界 Schatten 类、对数均值、二进谱簇和跳跃边界 | 不识别完整带符号 Weil 算子的谱底；中心份额极限和振荡仍开放。 |
| 闭实现与边界 | [realizations/main.md](realizations/main.md) | Jacobi/阿基米德链、最大/最小域、边界三元组、参数极限和投影拓扑 | 一般有限地方集的实际最大域作用和正参数边界角仍需额外前件。 |
| Prolate 模型 | [prolate-models/README.md](prolate-models/README.md) | Hermite 域、相积分、边界谱流和等变性 | 代理模型或形式谱流不能自动替代实际半局部 Weil 实现。 |

## 推荐阅读顺序

1. 先读本页，确认对象、测度、算子和结论边界。
2. 需要谱尾和计数时读 `concentration/main.md`，再按其中的证明索引进入 `proofs/`、`evidence/` 和 `reviews/`。
3. 需要定义域、边界条件或参数极限时读 `realizations/main.md`，再读 `realizations/proofs/` 中的 O1–O4 证明。
4. 需要 Hermite/prolate 模型时读 `prolate-models/README.md`，再按文件顺序阅读四份专题正文。
5. 将结果接入 Weil–Sonin 或 Prolate 项目前，核对对应文件的 HYP、量词、内积和复核状态。

## 统一使用规则

- 先固定 Hilbert 空间、测度、截断和算子定义域，再讨论谱。
- 区分算子表达式、闭型、最小/最大域、自伴实现和谱投影。
- 区分强预解收敛、范数预解收敛、投影强收敛和投影范数收敛。
- 代理族、有限截断和模型反例只支持其明确写出的范围。
- 证明、作者自查、独立复核和文件迁移状态分别记录，不互相升级。
