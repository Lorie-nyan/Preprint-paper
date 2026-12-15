# 证明归属与实际消费者

整理日期：2026-10-25。数学来源固定于 main `a7396fd6e5de7fe451e34c4b843916a690f7f3cd`，另合入用户 PL 附件摘要。整理、标签核对和编译不构成独立数学复核。

## PL 对同目录 SRB 的引用

SRB 全文保留，PL 不复制第三套共同证明。以下按原 TeX 稳定标签定位，章节编号可以变化。

| PL 使用处 | SRB 的唯一证明 | 保留的适用范围 |
|---|---|---|
| `lem:levy`、`lem:closed`、`lem:domain` | `eq:levy`、`eq:symbol-growth`、`lem:strong-domain`、`eq:log-square-domain`、`eq:strong-multiplier` | 完整型、强算子域与 BV 判据；PL 自己保留型核和紧性增量 |
| `lem:BV-action`、`lem:explicit` | `lem:bv-action`、`eq:second-difference`、`eq:explicit-formula`、`eq:zero-sum` | 完整阿基米德、prime 和双极点作用；原 Fourier 规范 |
| `lem:local-bound`、`lem:image` | `eq:local-sum-bound`、`eq:switches`、`eq:image-derivative` | 左迹、右端及所有内部切换；PL 保留局部子窗界 |
| `lem:poisson`、`lem:cancellation` | `lem:poisson`、`eq:phi-decay`、`lem:global-cancellation`、`app:global-cancellation` | 完整 Poisson 和、绝收及全局消去 |
| `thm:residual` | `eq:corrected-source`、`prop:exact-action` | 取 α=0 的完整双矩源；使用最后偶投影之前的强作用，不缩为原两模候选；保留超过 λ² 的外部素数幂 |
| 修正项和尾传输 | `eq:fixed-image-bv`、`eq:pole-norm`、`prop:exterior`、`prop:coarse`、`lem:tail-space` | PL 的 λ>1 变差范围及 λ≥3 传输常数分别保留 |

## Weil–Sonin 消费的完整源稿

| 保留文件 | 实际消费者 | 证明与范围 |
|---|---|---|
| [auxiliary-source-completion.md](supplements/auxiliary-source-completion.md) | WS-AO-001 | AOBS.000002–3：原 0/4 源双极点矩及同增窗口的完整 Euler 外场。其上游 AOBS.000001 在 [算术 prolate 专题](../arithmetic-prolate/arithmetic-prolate.pdf#page=227) |


## 谱簇补充与其他专题

[prolate-spectral-transfer.md](supplements/prolate-spectral-transfer.md) 保留原第三专题完整补证。`LR-HERMITE-SUM`—`LR-CANDIDATE-STRIP` 支付三模求和像与原候选的差；`LR-MATRIX-BUDGET`、`LR-H2-BRIDGE`、`LR-GROWING-PRIMES` 保留实际完整矩阵、正则化及增长素数的量词。这些均不代替最低方向识别。

NF-L2/GAP2-L2 的唯一完整证明迁到 已删除的 GAP2 历史来源。DOM-E1 的完整窗口严格递减证明由 [完整算子专题](../weil-operator/supplements/window-monotonicity.md)保存；不随旧 KT 手册删除。SRB 与 PL 的外部书目保留原版本，未因此次构建重新核验外部文献全部证明。

## 原 T 证明的独有补充

- [矩核稳定性](supplements/moment-kernel-stability.md)：全秩分层、加权方差和一般／结构化误差。
- [Prolate 相位与秩](supplements/prolate-phase-and-rank.md)：自行证明全阶数、相位和简单性，并保留端点积分比率。
- [Hermite 参考截断](supplements/hermite-reference-truncation.md)：固定局部区间的无限参考算子及 Gram 的指数截断误差。

旧 T 文件逐项吸收范围见 [覆盖表](reviews/t-proof-coverage.md)。覆盖不是逐字相同；保留的三份补充不改变 PL/SRB 的原数学陈述。

## 从残差补充中提取的通用工具

[Bessel–Volterra 源模型](supplements/bessel-volterra-source-model.md) 保留 BES1–39 的完整模型与证明；[外侧截断](supplements/exterior-truncation.md) 保留一般输入的精确 Poisson 范数及全通道截断估计。它们不重新启动残差上界优化。未迁入的局部节点检测、LPC 低频优化和 FIN/BES0 后续平方预算无现行 WS/APQ/PL 消费者；删除依据是研究范围退出，不声称已由总范数论文逐项覆盖。五份补充的具体取舍见 [筛选记录](reviews/residual-supplement-selection.md)。

## 算术 prolate 消费的相邻源几何

[zeta 源接口](../SOURCES.md#apq)引用的 H-A／H-B 完整保存在 [adjacent-source-gram.md](supplements/adjacent-source-gram.md)。它给实际 0/4、0/8 源像的 L² 极限、Ξ 二次多项式、目标 Gram 与第二独立方向；不是 PL 三模双矩线的重复，也不证明真实最低或第一激发方向。
