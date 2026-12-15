# SB-audit_two：来源、依赖等级与版本记录

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b2-source-dependencies.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


## 固定身份及核对

当轮 main 为 `b6e3a590dad5e062abfa6e0b0e5b7e59bea89ba4`。独立研究分支 `codex/sb-plan` 位于 `470138e02ebdaf02011a99eb0c9f00bb464b6233`，根树 `2b59198e8c12e9875f6ad057cefe5c094a011c64`，与已验证 audit_one 回执一致。audit_one 的 main 基准为 `280d3956369da77afad4e88f0d8de546542b4fb0`；新比较显示其后三个提交仅改根 README/SESSION-START 和 NX，未改 SB 或 BASELINE.json。当时新提交延续实际 SB 分支头，未合并或变基。

交付目录显示 audit_one 为最新先前编号；其回执为 `pushed_verified`，与新读远程头相符，无须恢复失败发布。

## 实际来源使用

| 来源 | 范围 | 身份或核验 |
|---|---|---|
| 根/session 与 Route C | 阅读当前根入口开头；根据变更路径核对；沿用未改 Route C 上下文 | SESSION-START：fddf092a8304d681e217b79b06e4e6e90be3d3c0 |
| SB 计划 | 新读 263–339 行 H1–H3、B2/B3；沿用未改定义 | 385528282ceb58e499bf45513e171a069f090be1 |
| SB 进度 | 最小更新前完整阅读 | 2823d80aed66a3ac50c787a4f906b1f4ed1b7a72 |
| SB README | 完整阅读并保存旧版 | 099e42f455e7924b3eac5718295b94b4514e8d1a，与挂载字节匹配 |
| audit_one 证明 | 前轮全文可用；本次记录展开中段；沿用 T1/T2/C3，不算独立复核 | a1fc632d5733a268f0c858fcf369352ec95be7ad，与挂载字节匹配 |
| audit_one 自检、来源、预算 | 全文阅读 | 所附 36 项校验清单匹配 |
| audit_one 验收表 | 沿用前轮全文及父子边界 | 同一 audit_one 载荷 |
| audit_one 发布回执 | 读取交付副本并核对交付目录及当前 ref | 470138e02ebdaf02011a99eb0c9f00bb464b6233 |
| SB 总提示词 | 沿用完整阅读，新核开头及远程 blob | d57e797fcedfef3c5fcb4d1648744c17761f67aa，与挂载字节匹配 |
| 当轮整组 B2 任务 | 全部用户请求 | 当时范围及发布授权 |
| NIST DLMF §4.19，4.19.2 | 原始来源核对余弦 Maclaurin 约定 | https://dlmf.nist.gov/4.19 |

原计划当时未改。正式 audit_thirty 基准据新变更比较未变，但档案未下载审计。未完成广泛优先权调查、导入专门谱定理或独立复核；相邻 DLMF 搜索片段不作数学前提。

## 证明依赖

T4 的上端点使用 audit_one T1 的精确有限核、算子尾界、紧性和收缩性，以及本稿证明的实 Taylor 余项、阶乘界、共同值域代数、秩/极小极大论证。非成员部分沿用 audit_one T2 的真实局部核证明，仍待独立复核。强类阈值由 T4 和 T2 恢复 audit_one C3，不重计为新结果。

未假设 H1/H2/H3、RH、GRH、Weil 正性、NX、待证 O2、Route C 残差界或无界 Jacobi 交换。新上界是完整解析证明；继承的复核限制仍保留。

