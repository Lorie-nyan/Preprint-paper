---
route: [A.4, A.5, C]
outcome: STAGE-REPORT
formal_record: false
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
stage: full-compression-and-certificate-intake
audit_state: awaiting-stage-five
certificate_state: missing-companion-payload
---

# 完整压缩与证书接入：第四阶段交付、证据与保留项

## CLAIM：按缺包分支完成第四阶段

按[冻结计划](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)完成 T-COMPRESSION、T-BUDGET、T-FINITE、T-DENSITY 四个模块的可审阅提取。三份主题稿包含完整解析证明、条件证明与逐案接入记录。原 `semilocal_certificate_package.zip`、identified verifier 和实际 dyadic case payload 未取得，**两个 bump 与十二案均没有数值接收**；计划明确允许在此情形交付解析稿及条件接口。本阶段完成不表示缺失数值前件已经成立。

| 实际文件 | 锚点 | 已交付增量 | 保留门 |
|---|---|---|---|
| [smooth-weil-compression.md](../../../weil-operator/supplements/smooth-weil-compression.md) | W1–W9 | 光滑等距测试、精确样本、有限位/完整 Gamma/极点三部分、两矩核、本原基及继承 Gram、$1/L$ 周期化和有限边界逐项核对 | 固定 $S=\{2,\infty\}$ 模型；不识别为全局型/真实基态 |
| [compression-certificates.md](../../../weil-operator/supplements/compression-certificates.md) | B1–B9，F1–F4 | 端点替换、非零 lag、对角 Taylor/频率尾、直接周期化尾；矩阵球/Weyl、两种广义谱、逆范数 gap；裸测地线 Gram、谱和 determinant；十二案条件契约 | 0/12 数值接收；实际 quadrature、midpoint 隔离、Cholesky/solve 及比较谱全部待证据 |
| [signed-inertia-density.md](../../../weil-operator/supplements/signed-inertia-density.md) | D1–D5 | 余维二与极点正负秩各一的惯性预算；实解析非零/零集测度零；三序列符号计数比例极限；严格负方向到开放负弧的条件链 | 两 bump 的严格为正的负惯性密度仍待各一个实际严格负方向；无密度数值或有效起点 |

新增 **27 个局部锚点：18 THM、5 THM-COND、4 PLAN**。这些是稿件类型和明确 HYP 的证明状态，不是正式语料接收数；没有新增 THM-CA。连同前几阶段，共 **12 份主题稿、16 个计划模块、96 个局部锚点**。第五阶段独立对抗复核尚未执行。

## HYP / DEP：基线、原文与非重复内容

基线仍为 audit_twenty_seven；登记的 archive SHA-256 为 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`。本次记录重核展开发布清单、冻结 index 与相关文件，没有重新取得原 archive 容器。MANIFEST rev27 与原已存在的 SESSION rev28 保持原字节；此项不是本次生成的 audit_twenty_eight。固定 GH 对照仍为 `da86ba1b812b5fc770e22197dfd179e31b294cc0` 的 11 个已读文件缓存。

| 最近邻 | 本阶段处理 | 实际差异 |
|---|---|---|
| `C-PRIME2-CUBIC-COMPRESSION THM` | 原 Gamma 权/$\sigma$/实际乘子三次压缩复用 | 本稿固定光滑等距 bump 的三部分二次型及两矩本原限制 |
| C 的有效重建、泄漏传输、和域下界与近零谱簇 THM | 不重写已证结果 | 当前模型的矩阵/符号、完整解析预算和惯性密度不是原完整算子的结论 |
| 第二阶段球核与 Poisson/精度稿、第三阶段测地线字典 | 作为 DEP 链接 | 新增本原三对角裸 Gram 的精确谱和 $\det=2^N-1$，不复制一般 GNS 或球核证明 |
| GH IT06 与 `A-WINDOW-CERTIFIED THM-CA` | 保留对象与准入范围 | 有限接口规格及另一 NX 证书不能替代本模型十二案数据 |

外部 primary 回读包括 CC20 v1 附录 A/B 的 Mellin 和符号规范；DLMF 的 digamma 积分、级数与递推；Gray 作者托管版本的 Theorem 4.2/Corollary 4.1；Johansson 的 Arb v1 与 integration v1 的球/全纯求积要求。版本、实际定位和使用范围见[外部登记](baseline/compression-external-inputs.json)。本次记录使用 web 返回的原文，没有缓存或重散列这些 PDF/HTML 容器。Grenander–Szegő 原书和 Rump 综述未冒称已直接回读，足够的 Szegő 版本已直接核准，谱外扩由正文 min–max 证明。

## PROOF：完整性与证书依赖整理

**三部分与继承范数。** 先组装 $M_N=T_{\infty,N}-L(K_{2,N}-I)+R_N^*J_0R_N$，再精确证明 $R_NB_N=0$；仅本原限制消去极点。$G_N$ 对角/两条上对角为 $13,-6\sqrt2,2$；普通 $H_N$ 谱和继承 $L^2$ 广义谱分列。周期化保留 $1/L$，$H_N$ 的正本原滤波逐个有限系数核对，没有隐藏端点修正。极点增长项不放进有界符号。

**预算链。** 从 $x=\tanh y$ 的端点安全积分与双尾进入 normalization、even/exponential moments；非零 lag 用有符号级数剩余；对角用全纯对称 digamma 与 Taylor 多项式有限积分，再加 Taylor 和两侧频率尾。$D_4$ 不能把含绝对值的非解析函数直接当全纯 integrand；B4 明示分段或正解析 majorant 的合法路径，并给该 majorant 的尾证明，未假称这是原缺失包的具体算法。频率周期化尾与 Fourier lag 尾分账。

**谱与几何。** LDL pivot 碰零只记未认证；承重路线须有精确 dyadic 中点、完整矩阵误差范数和严格有序谱隔离，再 Weyl 外扩。广义谱另需验证 Cholesky/三角 solve；逆范数下界单独核。裸测地线 Gram 的正定、三对角谱及 determinant 纯解析成立；具体负惯性排除正合同、正例同坐标不比例均等实际证据。$N=2$ 一维不提供比例否证。

**新增更正 C08。** 原文用确证负块证明符号非零；已有 $\widehat g_\psi(1)=a_1^\infty-Lr<0$ 已足够，所以实解析非零、有限零集和符号计数比例极限成为解析结论。严格正的负惯性密度仍需要实际负方向。该立即推论在[corrections.md](corrections.md#c08)明示，未回写冻结台账或原论文，也不把负 Fourier 系数当作函数负值。

## CHECK：实际核验与历史保存

1. 三稿全部 27 个显式锚点均有 HYP、DEP/SOURCE、完整证明/接口论证、CHECK 和 OPEN/VALUE；原文行范围和 FTA 散列核对。SJW expanded release 的 113 项源字节亦保持匹配。
2. 40 个正式 frozen records 与 index 完整相等，49 个相关语料文件 SHA-256 匹配；展开 MANIFEST 无新增、删除或修改。状态页、生成块与 LF/CRLF 规范化后的路线视图一致。没有正式升降标。
3. 固定 GH 的 11 份缓存匹配登记散列与 Git blob；只使用已经登记的一项终止 LF 差异，不以漂移的 main 替换基线。
4. **108 项精确有限代数自检通过**：六个 N 的矩核/rank/投影、继承 Gram/正 leading minors、极点 rank/消去、裸 Gram/determinant；部分 N 的全部实偶有限 lag 基检查；Laurent 滤波与 Poisson cancellation；导数 majorant 多项式/Taylor 和尾指数；另有明确标记为 fixture 的 LDL 失败和 Weyl padding 小例。自检只用有理数及 $\mathbb Q(\sqrt2)$，没有求积、实际案例中点谱隔离或 CA 重放。可重跑的[检查文件](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)与[结果](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)随包交付。
5. 按登记的有界目录范围检索伴随包；期望五项主文件和整体 payload 散列均从原文登记为**未匹配实际字节**。完整 12 行原文报告数据以字符串保存，逐行缺项/accepted=false；没有虚构 `certificates/`，没有重新生成数值包。见[接入记录](baseline/compression-certificate-intake.json)。
6. 保留第三阶段 35 成员 ZIP 的原身份和字节备份。此前 31 个非进度文件保持原字节；README/计划/包清单只更新进度，corrections 仅在原文末尾追加 C08，C01–C07 全文保留。第一至第三阶段的所有历史检查回执未重写。
7. UTF-8、围栏、JSON、ASCII 文件名、全部本地链接/显式锚点、ZIP CRC、安全成员路径、逐成员散列/字节及解包链接均检查。新阶段实际检查见[compression-verification.json](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)，累计 **46 成员**包的回执见[compression-package-verification.json](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)。

包内 [package-manifest.json](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)覆盖除自身外的全部 45 成员；ZIP 自身 SHA-256 另置包外同名 `.sha256`，避免自引用。

## OPEN / VALUE：可引用内容及下一阶段边界

第四阶段三稿、四模块均有实际交付。解析内容、证据契约与缺项记录可审阅；原文十二案的 rank/radical/inertia、窄谱区间、gap、同坐标比例排除，以及依赖负方向的具体严格为正的负惯性密度尚未取得本次记录数值接收。缺包只保留这些前件，不阻断完整压缩、预算和纯解析符号结论。

`UNVER-C-PROLATE-REALIZATION OPEN`、`CM22-GAP-TRUNC OPEN`、`UNVER-C98-VII-TRACE-CLASS OPEN`、`A-STAR-SIMPLE-INF OPEN` 均不变。第五阶段独立对抗复核、actual Hecke/完成化相对比较及真实基态等工作没有在本阶段自动开展。audit_twenty_seven、正式索引和其他添加区均未修改，没有新 audit_twenty_eight，没有 GitHub 写入。
