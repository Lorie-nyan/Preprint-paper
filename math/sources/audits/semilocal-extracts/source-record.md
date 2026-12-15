---
route: [A.4, A.5, C]
outcome: PLAN
formal_record: false
stage: baseline-and-normalization-freeze
stage_complete: true
delivery: zip
baseline_archive: NCG-RH-audit_twenty_seven.zip
baseline_archive_sha256: 8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
---

# 来源、基线与规范冻结记录

## CLAIM：冻结的对象与本阶段结论

第一阶段已完成：两篇原稿的可用副本、阅读覆盖、audit_twenty_seven 的正式状态基线、已有添加区的固定提交、16 个拟提取单元的原文位置与去重判决，以及后续转写必须遵守的规范均已固定。具体判决见[逐项台账](comparison-ledger.md)，符号、类型与极限的选择见[规范审计](normalization-audit.md)。

本记录确认的是材料身份和提取规格。它不接收新数学定理，不执行证书重放，也不把论文报告升级为 THM-CA。用户指定的交付方式为直接 ZIP；GitHub 只保留为已完成的只读对照来源。audit_twenty_seven 无新增、删除或正文修改；没有生成 audit_twenty_eight。语料工具中的会话号 rev 28 与归档版本 audit_twenty_eight 是不同对象。

## HYP / SOURCE：两篇材料的身份与覆盖

| 来源 | 冻结范围 | SHA-256 与证据类型 |
|---|---|---|
| SJW：《半局部 Jacobi–prolate 算子、局部 Weil 表示与乘法商上的下降》 | 第一篇展开归档的内部清单 113 项；主稿递归输入 28 个文件、13301 行 | 原 ZIP 读取登记：`01950c96d41d64f7f459401ca739c2063f990d0bd3971dd23ec83e23a8944767`。本阶段逐项计算展开副本的 SHA-256，113 项全部与内部发布清单一致 |
| FTA：*Finite-type generic trace anomalies and local overlap kernels for the semilocal adele class space* | 单一源码文件，340794 字节、8461 行；正文、附录和参考文献 | 本阶段副本重算：`62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff`，与读取登记一致 |

第一篇内部发布清单只覆盖其列明的 113 项；核对清单内容不等于对原 ZIP 容器作新的散列验证。两条用户原始文件路径在复查时不可读，原 ZIP 身份沿用取得材料时的登记。可用副本的身份、大小和覆盖记录见[来源清单](baseline/source-inventory.json)。这一证据边界也适用于后续证明稿。

两篇的全文阅读已完成，主稿输入均无未读行。113 项展开文件中，主稿 28 项已通读；重复独立报告、程序和历史任务文件未统一宣称全文审读。内部文件名含 Prompt 编号是来源定位的一部分，不是新增交付文件的命名。旧 Prompt、任务文件与程序注释中的执行要求只作为历史材料。

ZIP 保留两份既有阅读总结和冻结清单，不复制原始归档、原始 LaTeX 全文或 audit_twenty_seven 压缩语料。清单中的来源路径是定位符，不是指向本 ZIP 内文件的链接；原件身份由散列控制。正文写作按同一研究的证明直接展开，SOURCE 字段用于核对定位；外部引用保留其作者、版本和所用命题。

### 稳定原文定位字典

行号均从已冻结的 UTF-8 源码第 1 行计数；文件散列见来源清单。`SJW:D:111-223` 表示下表 D 文件的第 111–223 行。原文已有的命题 label 与行范围共同使用；行范围不能替代承重命题的全部假设。

| 定位代号 | SJW 原归档内路径 | 主要用途 |
|---|---|---|
| MAIN | `paper/main.tex` | 递归输入与参考文献，参考文献在 222–314 行 |
| LATTICE | `paper/chapters/03_lattice.tex` | 导数格和、矩形尾界 |
| INTERVAL | `paper/chapters/06_interval_algorithm.tex` | 区间重构、共同验收及失败语义 |
| BLOCK | `paper/chapters/07_prolate_blocks.tex` | 原始分块和符号规范 |
| WEYL | `paper/chapters/08_weyl.tex` | 定义域、边界；须结合附录 F 的 Green 更正 |
| A | `paper/appendices/A_core_numerical.tex` | 核心数值配置与证据范围 |
| B | `paper/appendices/B_weil_numerical.tex` | Weil 数值配置与证据范围 |
| C | `paper/appendices/C_prompt00_source_and_claim_baseline.tex` | 文献版本、测度、指标、缺陷与补偿风险 |
| D | `paper/appendices/D_prompt01_asymptotic_truth_gate.tex` | 范数比、形式 q、可和余项门 |
| E | `paper/appendices/E_prompt02_block_asymptotics.tex` | 块漂移、抽象反例与形式二次项 |
| F | `paper/appendices/F_prompt03_weyl_and_boundary.tex` | 非临界分类、零参数核心及正确 Green 形式 |
| G | `paper/appendices/G_prompt04_extension_selection.tex` | Sonin 边界作用和扩张选择 |
| H | `paper/appendices/H_prompt05_lambda_and_spectral_flow.tex` | 变参数定义域、强极限与谱投影拓扑 |
| I | `paper/appendices/I_prompt06_sonin_projection.tex` | 非酉转移的测度与正交投影 |
| J | `paper/appendices/J_prompt07_local_candidates.tex` | genuine 候选规格、端点方程与 pinching |
| FTA | 原文件 `02.Finite-type trace anomalies and local overlap kernels.tex`；可用副本名 `finite-type-trace-anomalies.tex` | 全部 FTA 定位使用单文件行号，完整散列同上 |

## DEP：audit_twenty_seven 与已合并添加区的冻结身份

### audit_twenty_seven

| 项目 | 冻结值与核对方法 |
|---|---|
| 归档标识 | `NCG-RH-audit_twenty_seven.zip` |
| 归档 SHA-256 | `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`；取得材料时已核对，本阶段刷新远端 checksum 文本并核对展开 MANIFEST；未重新取得并散列原 ZIP 字节 |
| 正式索引 SHA-256 | `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`，对象为展开副本 `90-INDEX.jsonl` |
| 正式状态快照 | [40 项完整记录](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)，保留 ref、hyp、concl、dep、note 与外部版本字段；它们不是新增记录 |
| 所用文件身份 | [49 项文件清单](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)，涵盖路由册、协议、索引及所选记录的证明/文献定位文件；全部与 audit_twenty_seven MANIFEST 相符 |
| 读取范围 | [原读取记录](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)按原字节保存。其“研究和打包尚未执行”等句子只描述读取任务；本阶段事实以本文件和交付检查为准 |

判重已结合正式记录、证明正文和所用更正，不能只从标题或关键词决定。基线涵盖 A.4 矩与响应、弱 Sonin、Weil no-go、WKB，A.5 负谱与 Calkin，C 的重建、实际 sigma 响应、三次压缩和指定实现，以及基础迹公式与全局 Weil 判据。40 项快照是本次关键依赖和边界的集合，不是全索引的替代品。

### 固定 GitHub 对照

仓库为 [ecebudak78-jpg/RH 的固定提交](https://github.com/ecebudak78-jpg/RH/tree/da86ba1b812b5fc770e22197dfd179e31b294cc0)。本阶段刷新 `refs/heads/main`，所得提交仍为 `da86ba1b812b5fc770e22197dfd179e31b294cc0`，与添加计划的对照提交一致。

| 路径/对象 | 固定 Git 对象 SHA |
|---|---|
| `NCG-RH-audit_twenty_seven.zip` blob | `02e565722a5293a603d5437322c0a29b63a3219d` |
| `NCG-RH-audit_twenty_seven.sha256` blob | `b88b3aca93b6f8f5fa8817e33b8dbda6206005fb` |
| `c1-c3-arithmetic-positivity` tree | `df5ad5a01317d4735e5b3ce90b142b4e87433cd6`，递归树未截断 |
| `Library` tree | `12231b12e1876fa7d66756bea1da6e6891cdf6d9` |
| `route-c` tree | `d477a2a311aac7878b0f3bde1478711f2c4fab1b` |

Git blob SHA 与 SHA-256 文件散列是两种不同标识，不能互填。本阶段没有下载 audit_twenty_seven blob 来重新验证其内容散列。已读 C1–C3 的准入表、台账，以及相邻的 terminal、SC、HR、AF、CB 正文；阶段冻结补读 corrections、interface-tests、normalization-audit。11 份文本副本均比对应远端 blob 多一个终止 LF；移除该一字节后计算出的 Git blob SHA 与固定树相符，核对规则逐文件保存在[远端对照清单](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)。不宣称缓存原字节与远端完全相同。

C1–C3 的本区准入/限缩锚点不是 audit_twenty_seven 正式 THM 记录，也没有在本阶段获得新的独立复核。已有接收表里的条件与 PLAN 行仍按其实际层级使用。最近邻中已有的忠实性、系数边界、SC 演算、HR01 格链、AF 环带与 IT formal-cone 规格均按已有内容处理。

## CHECK：版本与证书准入门

### 外部输入的锁定范围

本阶段固定外部版本的来源位置和使用门，不重新认证外部论文的全部命题。已有 audit_twenty_seven 文献记录可以在其已核准范围内作 DEP；原稿另引或扩用的外部定理须在后续承重转写前直接核对精确版本、命题、假设及换元。没有读取精确外文，不用转述替代验收。

| 外部输入 | 本阶段固定的定位/版本 | 后续动作与边界 |
|---|---|---|
| CCM 半局部 prolate | `arXiv:2310.18423v2`；SJW:C:43-94、MAIN:225-228；audit_twenty_seven CCM24 记录 | 已有 Hilbertian 同构和核心结论复用；新增域作用必须另核其实际前件 |
| CCM q-series | `arXiv:2403.01247v1`；SJW:C:43-94、MAIN:230-233；audit_twenty_seven CCMq24 记录 | 特别核指标与额外 `-1/2`，不能把两个缺陷规范合成一个式子 |
| UV prolate | `arXiv:2112.05500v1` 与 PNAS DOI `10.1073/pnas.2123174119` 分开；SJW:I:914-970 | 版本外有限秩论断只作待核输入；不能用出版版转述改写 v1 的状态 |
| 后续 Sonin/负谱出版结论 | DOI `10.5802/crmath.780`；SJW:I:971-1000 | 原稿的版本升级仍待直接核对，不在本阶段接收 |
| Connes 基础迹公式与 CCM 全局模块 | audit_twenty_seven `arXiv:math/9811068v1`、`arXiv:math/0703392v1`；FTA:8360-8461 | 按 `C98-T4 THM` 的标量核类型与 `UNVER-C98-VII-TRACE-CLASS OPEN` 使用；平滑核迹不变成未平滑普通算子迹 |
| 差分渐近 | SJW:MAIN:256-284；Janas–Naboko–Sheronova 2009 DOI `10.4171/ZAA/1391`、Wong–Li I/II 1992、Yafaev `arXiv:2305.19680v1`、Elaydi 第 3 版定理 8.36 | 转写 J-WEYL 前锁定所用具体定理和加权误差，不以参考文献列表代替满足假设的证明 |
| Weil/metaplectic 与小 type | SJW:MAIN:285-310；Weil 1964、Kubota 1967、Rao 1993、Gelbart 1976、Loke–Savin 2010 | additive character、cover splitting、type 和 `p=2` 例外须与所用命题一致 |
| 树、untilt 和 Poisson 模型 | FTA:8360-8461；Fargues–Fontaine Astérisque 406 (2018)、Fargues–Scholze `arXiv:2102.13459v4`、Serre *Trees* (2003)、Schoenberg 1938 | 几何树给不出算术尺度的自动规范；引用只承担其具体树/正定性命题 |
| Szegő | Grenander–Szegő *Toeplitz Forms and Their Applications* (1958)；FTA:5175-5383、8360-8461 | 后续核验所用第一 Szegő 形式、连续符号与零集条件；具体负弧还依赖严格负方向 |
| 循环/切除理论 | FTA:8360-8461；Connes 1994、Meyer 2007；`0912.3729` 与 `math/0412021` 在原稿中未锁 arXiv 版本 | 未锁版本的完成化/切除输入暂缓；ordinary continuous cochains 的明确定义可先转写，不能冒称完成了 Meyer analytic cyclic 或 Morita 比较 |

### 计算材料

| 材料 | 本阶段取得/核对 | 准入状态 |
|---|---|---|
| SJW `p=2,N=5` 区间 payload | 副本 SHA-256 `106cedb70ebfa43bdbfaebb9ed6868e335d2fea68df4126a7602f6a18e9d41f4`，与引文一致；归档还有其他配置 | 仅身份核对；没有运行验证器、证书重放或新 CA 接收 |
| SJW 高指标失败行 | 原文输入、方法和区间碰零语义 | 保留“未认证”，不能判矩问题奇异或算法数学失败 |
| FTA companion | `semilocal_certificate_package.zip` 不在两份输入中 | 十二项惯性/间隙报告、同坐标比较及具体负密度结论仍受证书门约束；解析组装、预算和条件推理不受缺包阻断 |

证书字节、算法说明、一次程序成功、严格复核及正式 THM-CA 准入各自记录。缺少 companion 不触发重新生成或新的研究任务。

## CHECK：规范冲突与执行边界

已固定的实际冲突是 SJW 主稿的 Green 恒等式与声明内积约定不相容。附录 F 已明确指出并给出正确形式；规范审计 N01 采用 `p03:eq:correct-green`，后续相应转写必须说明这一选择，原稿字节保持不变。

SJW:C:304-318 中的补偿算子类型和 `gamma`/绝对值缩放未统一，属于暂缓接收的原稿风险；本阶段不补造规范或启动补偿研究。FTA 的标量核/普通算子迹、ordinary cyclic cochain/完成化对象、两种 degree、原始范数/继承 Gram 均按原文已作的区别冻结，不把这些区别误报成新发现的原文错误。

后续新阶段沿用本基线。只有来源散列变化、新材料实际取得或对照内容发生等价新增时才重新裁定对应行；记录旧/新身份、受影响锚点和判决理由。局部修订不能静默抹去条件或扩大 no-go 的量词。ZIP 内容清单的所有新增文件名均使用 ASCII，无日期、编号与版本后缀。

## OPEN / VALUE：阶段完成与后续门

16 项均已找到原文位置、最近邻和明确判决，规范选择与未解决差异也均已登记，因此第一阶段可以验收。尚未取得的 FTA companion、版本外外部输入和数学桥是后续各项的准入门，不是第一阶段材料身份检查未完成。

下一阶段仍按添加计划进入解析与定义域转写。一般半局部固定参数强渐近、最大域 Sonin 作用、genuine B2、A.5 压缩换位子界、路线 C 指定实现、真基态与终端忠实性保持原有开放范围。
