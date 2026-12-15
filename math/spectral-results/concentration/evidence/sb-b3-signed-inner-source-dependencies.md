# T14 来源与依赖

固定 main 为 434f3e868dd84d15331d039f3f2e16a2eb70d82b，开场与收尾一致。相对旧固定提交 03f06276326ba2ba8dbd99195a6a3366565e2fd0 的两个提交未修改 route-c/sb/、AGENTS.md 或 WRITE-RULES.md。继承的十九个来源指纹保留原固定提交含义，本次记录以路径增量比较确认其内容仍适用于最新 main。

未发布 T12/T13 是实际接续输入；证明、自查及原证据文件原样保留。B0/T11 另行交付，不在本累计 B3 补丁内，也未被覆盖。专属分支 codex/sb-b3-o2-signed-inner-20261017 已创建并核对指向固定 main；没有研究内容提交、推送、PR 或合并。

| 输入 | 本次记录实际用途 |
|---|---|
| T4 | 有限 Euler 多项式、Gram 坐标与单通道 Taylor 控制 |
| T7 §§3—5 | 真实通道 HS 缺陷、秩、非正交 Gram 列及谱匹配 |
| T7/T8 附录 A.1、C | 六个平方算子的共同弱界、模型累计重数及 min–max 计数 |
| T10 | U_n 与中心总计数的原外窗预算 |
| T12 §§2—5 | 真实 Schur 块、有限近似、明确 delta 与严格惯性比较 |
| T13 §§2—3、5—7 | 构造参数类共同精度、保中心滤波及其剩余窄窗障碍 |

本次记录没有重新证明这些输入；新增的有限谱序删除、联合秩/HS 尾及内窗结论见 [T14](../proofs/sb-b3-signed-inner.md)。外部三篇原文仅用于说明机制与适用边界，正文新结论直接证明。具体版本、定理位置、固定来源哈希及分支头见 [来源 JSON](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/sb/evidence/sb-b3-signed-inner-sources.json)。作者自查见 [自查稿](../reviews/sb-b3-signed-inner-author-check.md)，不是独立复核。
