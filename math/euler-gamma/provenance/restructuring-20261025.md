# Euler–Gamma 整理记录（2026-10-25）

本次以远端固定提交 `bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a` 为迁移基线；本地准备快照 `36c8ad6e011be3085c022b8672bc3f59a1ba0a59` 与其文件树一致，后者不是公开来源链接。原文身份、原复核范围和新文件指纹分别保存，迁移不升级数学状态。

## 正文与补充证明

规范论文移至 [papers/euler-gamma.tex](../papers/euler-gamma.tex)，223470 字节及 SHA-256 `b4669f985565850f402a94e250d5ab0661caf9b6efcd313a665ea9a0143f90e3` 均与原文一致。旧主稿 §§1—13 已由该论文承载。其必要对象、归一化、旧公式号及现行论文标签保存在[输入字典](../foundations/notation-and-inputs.md)，不再维持第二份完整证明。

旧主稿 §§14—25 移至 [rates.md](../supplements/rates.md)。§14、§§16—25 与定量 §15.3 原文保留；§§15.1、15.2、15.4 保留实际陈述、对象和被下文消费的公式，重复证明分别指向论文的 `prop:holomorphic-connection`、`lem:common-holomorphic-corner`、`lem:qualitative-derivative-transfer` 和 `thm:finite-order-parameters`。没有把定量速率替换成定性收敛。

旧 §§26—31 移至 [F3 与多素数研究](../research/f3-and-multiple-primes.md)，保留全部数学公式、证明及开放输入；删除已过期的编号暂停和接续调度。F3 完整非抵消和实际多素数极限仍未证明。原附录 A/B 的来源、作者检查和独立复核范围移至[历史来源记录](research-sources-and-reviews.md)，其中版本号、旧哈希和原结论不改写为本次记录新复核。

原附录 C 的四份计算源码提为[可运行文件](../computations/README.md)，逐个匹配原稿声明的 SHA-256。数值观察、已执行范围和缺少严格舍入/无限尾认证的界限仍保留。本次记录只检查 Python 语法和 C++ 编译语法，不重跑原大型数值实验。

## 去重与来源

原 `euler-gamma/` 的 17 个文件逐一登记于 [sources.json](../sources.json)。两份接续提示词、已完成的研究/编辑计划及章摘要/修订报告退出当前树；其中数学正文已进入上述现行文件，原版本由固定提交追溯。旧 `SOURCES.json` 和 `PAPER-REFERENCES.json` 分别原样保存于本目录的 `sources-20261018.json`、`paper-references-20261018.json`。2026-10-18 的四份复核报告及两份构建记录保持原字节。

旧 Route C 的 12 份 J/V 证明按实际对象、假设、参数预算和证明机制逐项对照，见[证明覆盖表](proof-coverage.md)。原 V1 的绝对型域直接推论另保留于输入字典。全仓整理可据此移除这些重复证明，不以目录名或相同主题代替证明覆盖核对。

[旧主稿映射](../source-map.md) 保留全部 80 个原显式稳定锚点；旧原文仍可通过固定来源打开。新旧路径映射与当前指纹见[机器记录](restructuring-20261025.json)。本次记录只在 Euler–Gamma 专题执行拆分，跨专题删除与全仓链接由总迁移统一处理。

## 本次记录检查与构建

已核对论文逐字不变、保留区段逐字不变、F3/多素数数学块不变、稳定锚点、论文标签、JSON 与内部链接。源码提取匹配原声明指纹，三份 Python 文件可解析，C++ 语法检查通过。这些是内容保全与构建检查，不是新的独立数学复核。

[2026-10-25 构建记录](../build/2026-10-25/BUILD.json) 使用未修改论文编译三遍，辅助文件稳定，生成 79 页；无未定义引用、重复标签或 overfull box。有 10 个 underfull vbox、两条 hyperref 元数据警告及可选 `mdputu` 缺失警告；当前环境缺少原 `cm-super-ts1` 字体映射，因此有一个 Type 3 字体。本次记录未进行新的逐页版面复核，不能用该构建替代原 2026-10-18 的独立版面审查或声称 PDF 字节一致。
