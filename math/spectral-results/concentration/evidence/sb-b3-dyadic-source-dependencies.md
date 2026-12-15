# SB-audit_four：来源、依赖与版本记录

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b3-dyadic-source-dependencies.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


## 当时固定状态

main 为 `2e6908c433bd8be9438fc332ddd519b25496f39b`；`codex/sb-plan` 为 `8d1bc0c8d236eef54d0ef05997e029dddc2011ed`，与直接读取的 audit_three 回执一致，父根树为 `f6d27148675d78f26f7a986450ccf28820bc7f8e`。从 audit_three main `7b54769257e2497076a8d81043bfbe49b8113bd8` 的比较确认此前 audit_one/audit_two 经 PR #30 合并，未包含 audit_three 新证明；main 和研究父提交分别记录，未自动合并/变基。

当时交付目录含 audit_zero、PROMPTS-v1、audit_one–audit_three，无后续 SB 编号；无需失败发布恢复。

## 阅读与字节检查

全文阅读 audit_three 证明、验收、自检、来源和预算；新读研究父提交上的 SB 账本与 README、main 上的 H1/H2/H3 定义；沿用先前已读 B3 标准、定义和范围。所需 audit_one/audit_two 证明及总规则在会话中全文可用，按实际接口重访，不算独立复核。

三个挂载 ZIP 在正式语料外解包，所附交付/最终清单共 36+23+26=85 项匹配。

| 来源 | 身份及核验 |
|---|---|
| audit_three 进度 | 505e3b733134696b622bbf9651b0635d9d47d726；新远程读取，字节匹配 |
| audit_three README | 5f4f655ad177d37587fa0e0c2b4d9b9581b915f2；新远程读取，字节匹配 |
| audit_three 证明 | f24ca8f442f7cb868daad8bfb1e7a264011034e6；新远程开头/blob，完整本地阅读 |
| audit_two 证明 | 791fb38a9cfe7da4991e126a3550b009fa00ab4f；固定身份，校验匹配 |
| audit_one 证明 | a1fc632d5733a268f0c858fcf369352ec95be7ad；固定身份，校验匹配 |
| 总提示词 | d57e797fcedfef3c5fcb4d1648744c17761f67aa；固定身份，字节匹配 |
| 原计划 | 385528282ceb58e499bf45513e171a069f090be1；新远程选段/blob，未声称全文哈希核验 |

旧导航/进度冻结为 audit_four 前证据。比较变更路径后沿用根/Route C 入口和正式基准；audit_thirty 未下载审计。当时未重写原计划、先前证明、O2、NX/NX⇒RH、正式索引或档案。

## 新证明的实际依赖

T7 使用 audit_one 精确分布核及 Fourier 约定、audit_two 弱界与初等 Taylor 估计、新环带恒等式、直接证明的实际频带迹/缺陷估计、有限秩谱取整和非正交合成。Schatten 乘积/和的极小极大不等式及正算子相对迹引理在附录证明。

T8 使用 T7 的真实二进标准形和定量迹类比较。audit_three H2 作为独立归一化校验沿用，其计数下界用于一致截断能量误差。周期轮廓和两种普通有限部不存在是本次记录新结论；没有把 audit_three 的独立对角例当作 K 的模型。

audit_one–audit_three 依赖均保留 `proved_pending_review`。未假设 RH、GRH、Weil 正性、NX、待证 O2、无界交换子、精确二进重数或不受阈值限制的 H3。精确阈值条件仍明确开放。

## 当轮外部来源范围

定向原始来源检索涉及时频迹缺陷及 Schatten 约定。Dirr–vom Ende《Von Neumann Type of Trace Inequalities for Schatten-Class Operators》，arXiv:1906.00758v1 HTML §2.1 用于 Banach/理想类约定；实际不等式在本稿证明。Landau–Widom 及后续时频工作搜索仅作定位，未导入专门计数定理。arXiv:2607.02996v1、1502.04404v1 的 HTML 读取失败，不作数学输入。未读 PDF、做全球新颖性调查或独立复核。

