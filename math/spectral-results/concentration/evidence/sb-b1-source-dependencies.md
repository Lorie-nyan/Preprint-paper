# SB-audit_one：来源、依赖与版本记录

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b1-source-dependencies.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


## 当时的仓库及交付状态

固定 main 为 `280d3956369da77afad4e88f0d8de546542b4fb0`，树为 `3e11ca3bdc02d46fbf2e76f0a89ca2e03734a0ca`，提交时间为 2026-10-16 00:42:03 UTC（洛杉矶日期为 10 月 15 日）。该提交合并 NX J1–J5 发布，不是 SB 定理。audit_zero/提示词的旧 main 为 `e980d53821499b8ebe0cc2761b5d13bed7b8f5fb`。相关 SB 计划、进度、README、Route C 导航/交接及基准 blob 与此前读取版本相同；根目录 NX 指引的变化不作为当时 SB 执行规则。

写入前分支列表中没有 `codex/sb-plan` 或其他具名 SB 研究分支；交付目录仅有 audit_zero 和 PROMPTS-v1。选定新分支为 `codex/sb-plan`，实际创建及载荷提交另记于保存交付包后的回执。

## 读取范围与来源身份

| 来源 | 实际用途/读取范围 | Git blob 或验证 |
|---|---|---|
| README.md | 全部根导航；仅取新的 NX 上下文 | 54ca692ca2486f4df31f72e8260e98b13be92d92 |
| SESSION-START.md | 全部当前与历史入口；核对作用范围 | 76d40a8f6d7e76fd2a9431b93ab8d6b2f27a8daa |
| BASELINE.json | 全部 JSON；仅取基准身份 | 95f6bfee5587ab7c38b03ded4a6de926b4738f19 |
| route-c/README.md | 全部导航；O2 及开放边界上下文 | 6e590816239815a873aad6792d433d33b915fecb |
| route-c/HANDOFF.md | 全部交接；未导入 O2 证明 | 12a684fe57671e5667c4263de73ef636cf4aa999 |
| route-c/sb/README.md | 更新前完整阅读 | 72a20020f6bf9b7df394404d4cd4ea7c98ee3492 |
| route-c/sb/progress.json | 完整账本；另存为基准证据 | 9bcfc7661c537c979cc0dec6d34f867b7e722231 |
| route-c/sb/SB-Research-plan.md | 沿用此前核心定义、假设、验收与续接；重新读 85–128 行核对对象 | 385528282ceb58e499bf45513e171a069f090be1 |
| route-c/proofs/route-c-o3-finite-p-truncation-obstruction.md | 开头选段、§1.1 字典及返回的 90–137 行；未通读障碍证明 | 804751e19339e6b9320668e051908341c37ce4a2 |
| 本地总规则与发布映射 | 两份均全文阅读 | 原提示词 ZIP 解包并核对所附 SHA-256 |
| 当轮 B1 任务 | 上下文中上传的 148 行任务全文 | 本地保留来源字节，未假定另有来源定理 |
| audit_zero 报告/清单/状态 | 沿用此前报告；重读完整清单和状态；来源清单前 80 行用于定位 | 历史编号不作为数学前提 |

连接器报告的 blob 身份不自动等于独立重算。两份冻结的 SB 导航/账本文本已缓存并重算 Git blob。原计划当时未编辑。终端直连尝试因 DNS 失败，连接器读取成功；未完成终端克隆或二进制语料审计。

## 数学依赖

T1 使用计划中的定义/目标公式、Fourier Plancherel 与反演、有界伸缩代数、分部积分及几何级数。T2 使用 T1 确认的分布核、局部 Fourier 分离、L1 变量代换及 Riemann–Lebesgue 引理（回顾其逼近证明）。C3 使用 T1/T2、奇异值极小极大原理和初等 HS 奇异值界。未以待证 NX、O2 或 Route C 转移定理为前提。

当轮外部原始来源检查限于 [NIST DLMF §6.2(ii)，6.2.9](https://dlmf.nist.gov/6.2) 的正弦积分约定，以及 Connes–Consani–Moscovici《Zeta zeros and prolate wave operators》的 [arXiv:2310.18423v2 HTML/元数据](https://arxiv.org/html/2310.18423v2) 背景。未导入专门谱定理、阅读 PDF 或完成广泛优先权调查。新结果来自本次记录证明，不归属于上述外部文献。

## 历史写入范围

正式 audit_thirty 档案 SHA-256 为 `5dcbf2698663555fc60929a18976e4671e896b22e98c6fb8c9a6f62161b9e352`；该轮未重新获取或审计。拟改已有文件仅为 SB README 和进度；原计划、O2 日程、nx、rh-nx、正式索引、修订与档案在当轮载荷范围外。

