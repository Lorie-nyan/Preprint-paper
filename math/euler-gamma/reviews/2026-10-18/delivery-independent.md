# Euler–Gamma 论文修订交付独立核验

**审查者：`/root/eg_delivery_audit`。最终状态：实际 TeX 范围与保留性、暂存来源身份、当前引用及交付记录核验通过；已指出的问题均经实际文件复查关闭，无未关闭阻断项。**

本审查者未撰写或修改修订 TeX、方案、导航或来源文件。本报告只核验实际交付的范围、保留性、文件身份和引用一致性，不代替另行安排的两份独立数学复核，不声称重新证明所有新旧数学结论。

## 1. 绑定的实际文件

| 对象 | 本地路径 | 字节数 | SHA-256 |
|---|---|---:|---|
| 修订 TeX | `output/eg-paper/Euler-Gamma-revised.tex` | 223470 | `b4669f985565850f402a94e250d5ab0661caf9b6efcd313a665ea9a0143f90e3` |
| 原 TeX | `tmp/eg-tex/base/source-euler-gamma.tex` | 146023 | `dc7bc6a2ce5b07c84f03e442bd24676637b52b47fb94b2e2e3a21eb6c2ba9220` |
| 既定撰写方案 | `output/eg-dinf/Euler-Gamma-paper-revision-plan-2026-10-18.md` | 28395 | `1b1d1f9e3c1383f57b654347b4d6971fcb64c2660903d284f41171762ff3e0ee` |

路径相对于 `/workspace/scratch/97ba2eb82002/`。三项均实际读取并重新计算文件指纹。方案是已归档的 EG-TEX-PLAN-1，包含上轮范围审查记录；其旧“下一项研究”措辞记录制定时点，本次记录依方案落实修订。

## 2. 原文实际保留性

**通过。** 按原有 `sec:` 标签定位章节起点，并比较到下一章节之前的完整文本；原 §§2—10 共九节逐节相等，合并的完整区段也相等。对应区段为 85751 字节，SHA-256 `876e742161cc3c6603fc7055bbd1a9d93e59bf9e1590552be6c364eb8e82d967`。因此权、完整 Weil 型、变分恒等式、有效重构、原有限 Gram、双曲结构、振荡估计和原 arcsine 投影证明并未被重排或改写。

其他逐字节相等的区段如下。这里的散列用于固定保留事实，不等于对数学内容新增复核。

| 保留区段 | 字节数 | SHA-256 |
|---|---:|---|
| `thebibliography` 起点至文档结束 | 3971 | `18e6d554dd540c9c93f0dc413b23d693603bf23a13bb2c7dea5cae5879b6df25` |
| 原 §12.1 的实际极限证明及紧随其后的取极限次序说明 | 2459 | `265e274f9a4a60dbac2a1f411d567af4454dce400f68d7eadf04b8ce4f585da2` |
| 原响应定理的有效估计证明，至该证明的 `\qed` | 903 | `9b732eb764711656545e6c7afc7f0344a0d59fcdc2a8279905a6b5b1b7081d08` |
| 数值 `Method` 子节 | 1302 | `679540ac4b410f2f89ce201f531ae14c110dc021dc3b3dd8caac490358a00cf4` |
| 数值 `Low orders` 段 | 594 | `91991a3646aabce73dc4c8f4511f2b343d5e4f790ace9917dd08184593622c18` |
| 数值响应说明、整张统计表及其后慢变因子观察 | 517 | `8e2d01a1a34c38ea70e5f0d762ea85e10e813d3fc598d47b7bf0cfb55302098c` |
| 原逆角数值段中有限窗口平均、最大偏差及约为平方根阶的经验描述 | 369 | `da9cb0ae46d858a5a54a7eb34f6fbd4139e358223884ff33a577afd23fe93afe` |

引言中的 `thm:reconstruction`、`thm:arcsine` 和 `thm:response` 三个原定理陈述亦分别完整相等。原数值算法的双精度、频率截止、Cholesky 角元及参数中心差分身份保留；响应表包括原 RMS `0.480`、`0.698`。此核验没有重跑旧数值算法，也没有把旧表升级成误差认证。

## 3. 必要修改与方案范围

**通过。** 原 §11 的实际 diff 只有两条末尾备注：`rem:toeplitz` 补充完整 Schur 求值与严格总和值比较，`rem:computability` 补充闭式直接求值，并保留原词估计对实际有效收敛模的作用。原有固定词证明、其导数和全频率尾没有在这一节被改动。

第 12 节依方案在原实际 Neumann 极限求和之后加入单算子实现、完整非零频率消元、Hardy 逆角求值及一般单频模型。旧首项比证明仅显式化极限；旧响应估计证明保留，证明后的未知对数导数句改成闭式；乘子对角精确恒等式保留并代入显式渐近常数。这些均在既定方案锁定的原研究计划第 6 节表格第 2 行范围内。

新增第 13 节承载实际固定单素数在紧参数区间的定性极限及消费者，第 14 节承载实际有限逆角的共同全纯邻域和固定有限阶参数收敛。引言 `thm:single-prime-limit`、第 13 节开头、第 14 节终结定理及末尾范围说明一致使用固定 \(p,J,k\) 量词，保留原始权的总质量。响应第 \(k\) 阶明确消费角元第 \(k+1\) 阶收敛。这是该表第 3 行的实际对象结论，没有把闭式自身的解析性直接代替实际有限矩阵的参数收敛。

全文的范围陈述没有把任意固定单素数的定性结果写成任意 \(p,J,k\) 的有效模；原 \(p=2,I=[1/4,3/4]\) 的有效性单列。没有把多个素数共同出现或增长集合重构写成已解决，也未将新的 F1／F2／F3 速率定理、相位或条件归约迁入论文。

## 4. 前后状态与旧数值身份

**通过。** 摘要、引言研究方向、主结果、`rem:intro-numerics`、相关工作、Strategy、What is not claimed、Organization 和最终开放问题，与正文已迁入范围一致。主标题及作者身份保留，副标题按方案改成单素数闭式主题。

末节保留原经验平均数与 Toeplitz 比较列，只增加注明为闭式四舍五入值的理论列：`12.032925942180`、`4.516787280872`、`2.708892868524`。原“首项比似乎收敛”改为已经证明的显式极限；实际有限平均值并未被理论值替换。

结尾明确闭式和固定单素数有限阶定性结果已获得；仍列尖锐次数／响应速率、一般单素数有效推广、至少两个素数同时出现及随 \(\lambda\) 增大的控制。此处没有把新增速率包中已知的部分提前写入正文，也没有把原开放问题第 (3) 项整体宣布解决。原数值的慢变因子叙述仍是实验观察。

## 5. TeX 标签与引用检查

实际全文共有 263 个 `\label`，全部唯一；没有删除原稿的任何标签。对 `\ref`、`\eqref` 及同类标签引用进行集合检查，未发现未定义目标；实际 `\cite` 键也都有现有 `\bibitem`。相关主标签 `thm:closed-corner`、`prop:corner-word-realization`、`prop:corner-schur`、`lem:hardy-inverse-corner`、`thm:single-prime-limit`、`lem:common-holomorphic-corner`、`thm:finite-order-parameters` 均存在。

这项静态检查不代替 TeX 编译或 PDF 排版检查；本审查未据标签通过声称页面无溢出，也未重新执行数学证明审查。

## 6. 暂存来源与交付记录

**通过。** 本节实际检查 `tmp/eg-tex/stage/` 中的交付文件，结合 `tmp/eg-tex/base/` 的原导航和来源记录，以及 `tmp/eg-tex/base-tree.json` 的完整基线树。基线为提交 `2f59b28bf1852404efdeaefce22ed8daeb2fc69c`；所给递归树有 6683 个条目且未截断。本审查使用这份固定基线进行内容和相对路径核验，没有自行查询远端分支或执行 Git 写入。

### 6.1 当前 TeX 与历史来源分开记录

暂存的既有仓库路径为 `route-c/papers/Orthogonal Polynomials of the Semilocal Euler-Gamma Measure-Effective Reconstruction of the Weil Form and an Arcsine Limit Theorem at the Prime Two.tex`。其内容与第 1 节修订 TeX 逐字节相等，Git blob 为 `111388abc61af6b847a722ffc11b601949b5c438`。仓库路径沿用原规范文件名；论文内部副标题已经修订，不能将两种身份混为一谈。

`CURRENT-SOURCES.json` 的其他两个论文对象与基线完全相等；Euler–Gamma 对象明确标记原字节不再保留，分别保存当前 223470 字节／`b4669f…`／`111388…` 和原稿 146023 字节／`dc7bc6…`／`e693a1…` 的身份。顶层其他原字段保留。历史 `route-c/papers/sources.json` 未列入本次记录暂存改动。

`euler-gamma/SOURCES.json` 的基线原字段在 JSON 语义层面全部保留，只附加归档范围说明及 `paper_revision`。旧稿、历史取得时点和旧复核记录仍指向原归档对象；新英文论文指向 EG-TEX-1 及当前引用表。没有把旧研究 Markdown 的复核身份追写成对新英文证明的复核。

`PAPER-REFERENCES.json` 绑定当前 TeX、固定基线、稳定标签、实际三份独立报告和实际构建记录；提交前的身份使用 `current_working_tree`，未捏造尚未产生的新提交 SHA。当前状态区分了已迁入的闭式与固定单素数有限阶定性结果、保留的原 (p=2,I) 有效性，以及仍开放的新速率和多个素数问题。

### 6.2 六份原归档 Markdown

六份文件均与 `output/eg-dinf/` 对应原文件逐字节相同，计算所得 Git blob 也与固定基线树逐一相同。这些是为核验放入 stage 的继承文件，不是本次记录新增修改。包括两个提示词，均未改写原有排期或旧指令；当前导航明确其历史身份和本次记录论文修订状态。

| `euler-gamma/` 下的文件 | 字节数 | SHA-256 |
|---|---:|---|
| `Euler-Gamma-d-infinity-main.md` | 362868 | `c2f499e4fa57b1571c9051f8c54135a00d72f27d476199b121ce05341d051f3e` |
| `Euler-Gamma-d-infinity-research-plan-2026-10-17.md` | 67921 | `d94cee4891d0a949229c01767ac902370c0f1cd3b0c796e578939cde8a8bc323` |
| `Euler-Gamma-d-infinity-next-research-prompt-2026-10-17.md` | 64008 | `02df871484dd8318cb1ad8d18eef23eb5edae949ccabfe5439c2ab0fc67a390c` |
| `Euler-Gamma-multiple-primes-next-research-prompt-2026-10-18.md` | 31887 | `3f77142d4f2c6249c42ed70d08c9652d1c345589a7bde8d90ad27108a4a15356` |
| `Euler-Gamma-paper-chapter-summary-2026-10-17.md` | 43084 | `b368de8c861ee90853b978ab872f908a34076867ead9eb96840934aa6d3faefe` |
| `Euler-Gamma-paper-revision-plan-2026-10-18.md` | 28395 | `1b1d1f9e3c1383f57b654347b4d6971fcb64c2660903d284f41171762ff3e0ee` |

### 6.3 当前章节映射与内部链接

实际逐一将 `PAPER-REFERENCES.json` 的 19 个陈述／证明引用项与编译所得 `Euler-Gamma-revised.aux` 的标签、编号、页码比较，全部匹配。特别是闭式陈述 `thm:closed-corner` 为引言定理 1.4（第 7 页），实际证明在第 12 节；固定单素数陈述 `thm:single-prime-limit` 为引言定理 1.9（第 9 页），实际证明在第 13—14 节。正文的第 12、13、14、15 节分别起于第 48、56、70、75 页，与修订报告的章节表一致。

检查了六份当前导航（根 README、READING、共享论文 README、Route C README、Route C 论文 README、Euler–Gamma README）、本次记录修订报告和 CHANGELOG 中合计 **155 个 Markdown 相对文件链接**。以 stage 加完整基线树为合成目标，未发现缺失目标；没有将代码或公式中的方括号误当成链接。三处原导航保留的片段链接仅核验了目标文件存在并确认链接未改，本审查没有重新读取这些非本次记录研究文档的全文以复核其历史锚点。新来源 JSON 中的仓库路径和当前报告／构建／引用记录入口也均有实际目标。

### 6.4 GAP2 的当前论文入口

实际比较 `deleted-project-historical-source` 的完整解析对象：从新对象中移除 `sources.paper-euler-gamma.current_revision` 后，与基线对象完全相等。原论文条目的 `commit` 仍为 `782b04a36528bdd11dd086fec47de896affa2671`，全部原 `source_refs`、依赖陈述与 GAP2 数学／审查状态保持。附加对象只记录 EG-TEX-1 的当前仓库路径、SHA-256、Git blob 及 `euler-gamma/PAPER-REFERENCES.json` 入口，且明确不据此升级旧 GAP2 的复核范围。

曾发现临时基线提取多附加一个末尾 LF；主代理已修正该临时输入，本审查实际复查为 58522 字节、SHA-256 `ec920a32d2b69d91b58fe215a3ee7d1194bd3dffd169fdf047b0cf6a7e40ebc9`、Git blob `57088e033b4286661488d511c123a084e181953a`，与固定基线树完全相符。实际 stage 文件未因此改变；这不是论文或归档载荷的内容问题。

### 6.5 实际复核和构建记录

三份暂存复核报告与 `tmp/eg-tex/reviews/` 的对应实际报告逐字节相等，文件身份与 `PAPER-REFERENCES.json` 登记一致。本审查阅读其审查者、实际覆盖范围、最终文件绑定和更正／结论记录，确认没有把初版指纹或局部审查当成未发生的最终全稿审查。

| `euler-gamma/reviews/2026-10-18/` 下的报告 | 字节数 | SHA-256 |
|---|---:|---|
| `closed-independent.md` | 9576 | `df475f61bc29adcc750c91b85cf949b759147bbdd3aa7ea27e66db35d6ccde6e` |
| `parameters-independent.md` | 14569 | `6fbedab03f29eaed18bf5e9fe317c33c509023728e090699ca39157c87a55c52` |
| `layout-independent.md` | 8606 | `60bbf857f88d85d12a88af0f99bff6be86a4a1d06b45c1ec078cd5a7edb817f4` |

闭式报告覆盖新第 12 节及其实际调用接口；参数报告覆盖新第 13—14 节及必要接口；版式报告明确区分全稿联系表检查和逐页原尺寸抽查。三份最终记录均绑定本报告第 1 节的实际最终 TeX。本审查没有代替前三名审查者重新执行这些数学或视觉审查。

本地 PDF 与实际编译目录中的 PDF 逐字节相等：751799 字节，SHA-256 `894501027f444e75589eea9749bfffedd02ad703b169b85bf98c9c74e4f0fad2`。它与 BUILD 记录和版式报告的 PDF 身份一致。实际读取最终编译日志，确认输出 79 页；无 overfull box、无未定义引用／重复标签／要求重跑标记，存在 10 个 underfull vbox 和 2 个 hyperref PDF-string 元数据警告，与构建记录一致。没有据此声称零警告，也没有重新编译或逐页检查 PDF。

`euler-gamma/build/2026-10-18/DEPENDENCIES.json` 与实际工具链依赖记录逐字节相等，保留其原基线编译环境／155 项依赖记录的上下文。本审查没有重新下载来源归档或逐一重新散列运行环境中的 155 个依赖文件。

### 6.6 校验清单与实际暂存指纹

最终读取时，`euler-gamma/SHA256SUMS` 已列出的 **15 项载荷全部匹配实际文件**。`route-c/papers/SHA256SUMS` 的当前 Euler–Gamma 项与实际 TeX 匹配；另两篇论文的校验项与基线逐项相同。本审查没有重新取得并散列这两篇不在本次记录 stage 中的论文全文。

下表绑定完成本次审查时的实际暂存导航、来源和交付记录。路径相对于 stage 根；本报告后续加入归档及校验清单的注册动作不属于循环自指的散列要求。

| 文件 | 字节数 | SHA-256 |
|---|---:|---|
| `README.md` | 3946 | `6e88b75a2448ef42fdfc03bb53068ab8ba8b0795c9a24461d4747665fb0512b4` |
| `READING.md` | 2615 | `0389c08db24276c2e0e7f5dfdc98319a70644439f2b198c90f9be5687ade81be` |
| `papers/README.md` | 11339 | `a1d9b1b49e8063b63c3d5439931dbbe0fdffb3fb6765cae7438388623707d85f` |
| `route-c/README.md` | 2258 | `5e19c4fabef3a47d352c2f86b1fd523184fa589bb34eeb255b1a0eeb36163ab2` |
| `route-c/papers/README.md` | 3079 | `ca5d9659874d5f5456884521c53b5592cec807106270f3f90b71f2b5d838c299` |
| `euler-gamma/README.md` | 5748 | `35ebed4f7657a389e82837160e0ccf877acd9fcfcb53fc3d3d4d3aeb6bc43233` |
| `route-c/papers/CURRENT-SOURCES.json` | 3966 | `d43fd0a8a147b26d4dd56835fb5a68258b6657bdc1ff7285c2c3950d4f5806df` |
| `euler-gamma/SOURCES.json` | 6416 | `a153829b92d855912c159b81ef7e2a4a369fcbfe6b20f0ab083bf70367221f82` |
| `euler-gamma/PAPER-REFERENCES.json` | 10622 | `f8710ee912a50538599967dbad84a23a2e32f85367de46661911511a54a3179a` |
| `deleted-project-historical-source` | 59376 | `cd0d59ae8604a07cc385cf0f4e6f9340c93fe27cad2d4403f3257844efd0e534` |
| `route-c/papers/CHANGELOG.md` | 3793 | `ee475655ee6186f43e92ba5faf28ac0ce4314299c111ee71d2f536d559653fb9` |
| `euler-gamma/Euler-Gamma-paper-revision-report-2026-10-18.md` | 13467 | `ef007e92d1178c59dc22c8e8282186a25a1e5d5dbf7b017b728ca93bc84c6a74` |
| `euler-gamma/build/2026-10-18/BUILD.json` | 2919 | `a64cd2488f47e7f45b4b6261f40cf271f4519f898942a18c0ce6ffa106f98134` |
| `euler-gamma/build/2026-10-18/DEPENDENCIES.json` | 53132 | `a4ab885225d93d39174ac043fce2b1b4ddac2e3db51a3a5dda09acb3de3bc3b3` |

## 7. 发现的问题及实际关闭情况

| 问题 | 实际更正及复查 | 最终是否阻断 |
|---|---|---|
| C1 来源陈述曾把实际角元写成 “unnormalized inverse Gram corner” | 已改为 “Actual normalized inverse Gram corner for the unnormalized Euler–Gamma weight”，明确角元归一化与原权不重标度各自所指；TeX 未变 | 否，已关闭 |
| 文件名身份曾使用易混淆的 `original_filename_retained` | 已分别改为 `repository_filename_retained` 与 `canonical_repository_path_retained`，保留历史原名／规范名的区别 | 否，已关闭 |
| 共享导航曾将引言定理标签直接归入正文证明章节 | 已区分引言定理 1.4／1.9 与正文第 12／13—14 节证明位置，实际辅助文件编号和页码全部匹配 | 否，已关闭 |
| 临时 GAP2 基线提取附加末尾 LF，导致本地输入 blob 与固定树不一致 | 已去除仅由提取产生的一个 LF；重新计算的字节数、SHA-256、Git blob 均与固定树吻合，实际 stage 未改 | 否，已关闭 |

三处实际导航／元数据更正均没有改动最终 TeX、PDF 或三份独立审查报告。没有发现需扩展数学范围、改写原两个提示词或升级旧 GAP2 审查状态的理由。

## 8. 最终结论及边界

在本报告所绑定的实际文件与审查范围内，原文保留性、授权迁入范围、旧新数学状态、当前与历史来源区别、实际复核和构建记录、稳定引用及相对文件目标均通过；无未关闭阻断项。原速率包及多个素数开放问题未被误写成已解决。

本审查者只撰写本报告，未修改任何 TeX、论文方案、导航、来源清单、编译记录或其他审查者报告。本报告可作为本次交付的独立范围与来源核验记录，但不替代两份新增英文证明的独立数学复核，不扩展为对所有旧文献、原算法或整个 GAP2 的重新审查，也不声称 GitHub 提交、PR 创建或合并已经发生。报告本身加入 reviews 目录及校验清单后的自指注册，不要求重新固定自身散列。
