# 原 T 证明的逐项去向

2026-10-25。对照固定 main `a7396fd6e5de7fe451e34c4b843916a690f7f3cd` 的 `route-c/proofs/route-c-t*.md`，以及现行 [PL](../papers/near-zero-clusters.tex)、[SRB](../papers/strong-residual.tex)。这是迁移覆盖核对，不是重新独立复核。下表的吸收表示所列数学内容已有规范证明，不表示逐字相同；原审查状态仍绑定原版本。

| 原文件短名 | 内容与当前去向 |
|---|---|
| `t1-domain` | PL `lem:image`；SRB `lem:strong-domain`、`eq:image-derivative` 保留强域、全部接缝与完整作用。 |
| `t2-normalized-moment-kernel` | **独有工具完整提取**：[矩核稳定性](../supplements/moment-kernel-stability.md)，原 §§1–6。一般秩分层、方差及误差不能由 PL 的实际方向结论恢复。 |
| `t2-prolate-phase-rank` | **独有证明完整提取**：[相位与秩](../supplements/prolate-phase-and-rank.md)，原 §§1–8。PL 的 P1–P3 引经典文献，并未收入原稿的整条自行证明；端点积分比率同时保全。 |
| `t2-relative-endpoint-gap` | PL `lem:slepian`、`prop:relative-gap` 保留实际相对谱差、端点积分和适用阈值。 |
| `t2-unit-kernel-direction` | PL `prop:direction`、`lem:approx`、`thm:m1` 保留单位核方向和实际模式近似。 |
| `t3-local-uniform-lower-bound` | PL `prop:m1-nondeg` 给同一三模式像的局部比较；原 `1/729` 与现行 `1/6` 不混作同一常数。 |
| `t4-three-mode-leakage` | PL `prop:hermite-leakage`、`prop:leakage-bounds(a)` 保留一般阶数的初等 Hermite 变分漏率，覆盖三模用途。 |
| `t5-endpoint-leakage-decomposition` | PL `thm:residual` 使用 SRB `prop:exact-action`，保留双矩源、最终偶投影之前的作用、四外项与端点回加。 |
| `t6-endpoint-correction-leakage` | PL `prop:endpoint`、`prop:C-bound` 和 SRB 的 BV 作用保留端点/修正预算；现行修正阶数为 λ^(7/2)，原 λ^(11/2) 粗界不另作规范入口。 |
| `t6-grouped-weighted-tail` | PL `prop:weighted-tail`、`lem:tail-in-X` 保留成组消去、全部复组合及真实 Poisson 数据，不分别求和两个裸尾。 |
| `t6-exterior-operator-transfer` | PL `lem:exterior`；SRB `prop:exterior`、`eq:arch-exterior-bound`、`eq:pole-exterior-bound` 保留全输入域、全部素数幂与两极点。原较粗素数尾系数不另存；SRB 给完整统一界。 |
| `t7-m1-quantitative-nearzero` | PL `thm:m1`、`lem:counting` 保留近零谱的三模推论。原 λ^7 半径与现行 λ^5 传输的常数链不同，不声称两者逐式相同。 |
| `t8-hermite-reference-block` | **独有结果完整提取**：[Hermite 参考截断](../supplements/hermite-reference-truncation.md)，原 §§1–5。PL `lem:reference` 使用局部下界；有限→无限参考算子及 Gram 指数误差保留于补充。 |
| `t8-fixed-m-mode-approximation` | PL `lem:window`、`lem:approx` 与 `thm:nondeg` 保留全固定 m 的实际模式块、原求和放大和参数阈值。 |
| `t9-fixed-m-leakage` | PL `prop:hermite-leakage`、`prop:leakage-bounds` 保留一般固定模态漏率；初等包络与 BJK 输入分开。 |
| `t10-fixed-m-endpoint-trace` | PL `prop:endpoint` 保留 `E_m=√(2080(m+2))`、同一阈值与整个复模式块。 |
| `t10-fixed-m-grouped-weighted-tail` | PL `prop:weighted-tail` 保留 `W_m=44+20E_m` 及统一复组合。 |
| `t10-fixed-m-domain-residual` | PL `lem:image`、`thm:residual` 和 SRB 的一般双矩源强作用保留完整参数域 λ>1。 |
| `t10-fixed-m-polynomial-transfer` | PL `thm:transfer` 与 `rem:T` 保存实际尾、端点泛函、完整四外核构造的传输算子；现行阶数 λ^5，不以未知 `AB D⁻¹` 为证明前件。 |
| `t11-fixed-m-quantitative-nearzero` | PL `thm:main`、`lem:counting` 保留固定 m 的近零谱计数。区间含至少 m 个谱值，不保证正负两侧分别非空，不识别最低方向。 |

三份独有补充的原报告与精确 SHA 见 [来源记录](source-review-provenance.json)。其余旧 T 数学稿、同轮证据副本和推进审查不作为第二套活动正文保留；原固定 Git 历史仍能重现当时版本。第三中文稿另完整保存在 [谱簇与重建补充](../supplements/prolate-spectral-transfer.md)，其中 `LR-MATRIX-BUDGET`、`LR-H2-BRIDGE`、`LR-GROWING-PRIMES` 没有因 T 文件合并而删掉。
