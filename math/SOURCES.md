# 版本与出处说明

原有 Markdown 的一部分链接指向未随专题收入的旧工程。下列说明区分可直接定位的论文段落与尚需旧材料的地方。保留的数学陈述、原编号和历史审查意见各依其原有条件。

<a id="apq"></a>
## 合订稿与旧接口

[Arithmetic Prolate 合订稿](arithmetic-prolate/arithmetic-prolate.pdf)、[源文件](arithmetic-prolate/arithmetic-prolate.tex)与[证书包](arithmetic-prolate/arithmetic-prolate-certificates.zip)按原件保存。目录从 PDF 第 4 页起。原书用 bd380a94 指认历史快照。正文中旧网址的可用性取决于原仓库。

证书包为第 13 轮版本。包内 manifest.json 登记 186 个文件及 17 个逻辑别名，cases.tsv 划分 63 个案例。recovery.tsv 另列用于完整重放的外部输入。文件一致性本身无法保证数学推导与旧计算的正确性。

- 增长 Euler 输运的 AOBS.000001 对应命题 16.4 与式 (16.6)，见 PDF 第 227–228 页，印刷页 201–202。PDF 第 387 页的来源对应表列出 AOBS 第 5–129 行。这一定位只对应所列结果。
- 原 zeta-source 接口已是历史指引。H-A、H-B 与 H1–H5 请读[相邻两模源](prolate-residuals/supplements/adjacent-source-gram.md)。旧接口的其他内容仍须按原版本核对。
- 原 weil-and-response 接口没有逐项核定的替代文本。引用方应保留这一限制。

<a id="wsc"></a>
## 旧主线与合订稿的引用

旧 Weil–Sonin 主线不独立成组。算子定义、谱底分解和重数转移分别见[完整型补证](weil-operator/supplements/complete-semilocal-weil-form.md)和[重数与正则性](weil-operator/papers/multiplicity-regularity.tex)。它们只覆盖各自论题。合订稿 PDF 第 414 页著录 B01 v3 和 v2 证书。B01 v3 的参考 PDF 保存在算术 Prolate 原证书包的 b01/version-reference/ 下，完整的外部证书发行包未随附。

<a id="euler"></a>
## 有限 Euler 识别稿

[有限位集识别](prolate-residuals/supplements/euler-identifiability.md)原属 Route A 的来源树。其 WS-NX-008 第 6.2–6.3 节被[双极点矩与外场](prolate-residuals/supplements/auxiliary-source-completion.md)使用。原比较稿、旧核查目录、对象字典及部分上游证明仍在旧资料中。特别是 WS-A3-001、007、010、206、211 等旧编号，须回到对应的 Sonin 泄漏与本征函数正则性补证核对。这里没有重建整条推导。

<a id="scope"></a>
## 外部输入

[增长源测试](prolate-residuals/supplements/power-growing-source-tests.md)及[物理源消元](prolate-residuals/supplements/physical-source-elimination.md)的部分估计引用了旧稿所称的 Quasi-RH 输入。原 large-data/manifest.json 不在所见工作树。本文集把依赖该输入的部分列为待核，其他分项按原假设阅读。关于来源摘录与更正，可查[校勘记录](sources/audits/semilocal-extracts/README.md)。

<a id="origin"></a>
## 历史路径与署名

旧 MIGRATION.json 描述旧仓库的目录迁移。此处不附整库元数据。旧 GitHub URL、论文印刷页码和证书中的历史状态按原版本保留。个别导航路径改指本说明或对应论文，数值脚本未执行。核查记录中一份 JSON 的三处 Windows 目录根路径已经隐去。
