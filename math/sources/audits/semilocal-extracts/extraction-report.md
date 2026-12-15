---
route: [A.4, A.5, C]
outcome: EXTRACTION-REPORT
formal_record: false
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
stage: analytical-and-domain-extraction
stage_complete: true
audit_state: awaiting-stage-five
delivery: zip
---

# 解析与定义域提取：阶段交付与范围报告

## CLAIM：第二阶段已完成的实际交付

本阶段完成[添加计划](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)规定的六份证明稿，覆盖 J-MOMENT、J-NORM、J-Q、J-WEYL、J-ZERO、J-SONIN、J-TOPOLOGY、T-ANOMALY、T-KERNEL 九个模块。稿件保留精确 HYP、对象与域、证明步骤、误差/拓扑、既有 ID+STATUS 依赖、原文定位和 OPEN 边界。

提取完成是文件和声明范围的交付状态；不表示已通过第五阶段独立对抗复核，也不表示正式收录、证书重放或开放问题结案。41 个局部锚点包括空间规范、方法正确性、反例、工具和条件分类，不是“41 个新增已接收定理”。没有建立 `accepted-content.md` 或独立审阅占位。

累积 ZIP 保留第一阶段两份阅读总结、三份冻结正文及历史检查，并加入六稿、[更正记录](corrections.md)、本报告和第二阶段清单。文件名全部 ASCII，不含日期、编号或版本后缀。audit_twenty_seven、其他添加区和固定 GH 对照均未写入；不生成 audit_twenty_eight。

## HYP / DEP：本阶段继续采用的冻结边界

基线仍为 `NCG-RH-audit_twenty_seven.zip` 的登记 SHA-256 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`，正式索引 SHA-256 `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`。固定 GH 对照为提交 `da86ba1b812b5fc770e22197dfd179e31b294cc0`；未执行网络写入。

源码取自第一阶段已冻结副本：SJW 发布清单 113 项、主稿 28 文件/13301 行；FTA 8461 行，其 SHA-256 为 `62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff`。展开副本再次逐项核对；原始附件路径不可读，因此不声称本阶段重新核验原 ZIP 容器。来源定位与完整阅读覆盖见[来源清单](baseline/source-inventory.json)。

判重范围没有换成别的 checkout；第一阶段[逐项台账](comparison-ledger.md)及[40 项正式记录](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)继续作为最近邻基线。新增源码读取仅为核对第二阶段承重段及精确外部输入，旧 Prompt、程序注释、论文中的执行任务不作为本次指令。

## PROOF：六稿承载与非重复增量

| 交付稿 | 模块 / 局部锚点 | 本阶段完成的证明 | 复用背景与保留门 |
|---|---|---|---|
| [矩外包](../../../spectral-results/realizations/jacobi-moment-enclosures.md) | J-MOMENT / M1–M4 | 显式各阶导数尾、正归一化分母、缩放及 modified moments；四法的共同首一目标；有效外包交集及碰零失败语义 | 格和/Hankel 背景复用；实现需有效外向舍入，未重放任何有限证书 |
| [渐近门](../../../spectral-results/realizations/jacobi-asymptotic-gates.md) | J-NORM、J-Q、J-WEYL / A1–A9 | 范数统一界和 coboundary；存在的斜率/宇称约束；抽象调制模型；形式一次/二次 q；带完整余项门的非临界实际解及固定纯无穷位误差 | 经典 LC 只复用；真实有限位强渐近和临界分类仍未证；形式系数不能替代固定 q 极限 |
| [零参数域与极限](../../../spectral-results/realizations/zero-parameter-domain-and-limit.md) | J-ZERO、J-TOPOLOGY / Z1–Z7 | $(1+s^4)\mu$ 图核心、确定零实现及连续负谱；任意逐项扩张强极限；半轴范数反例、实际变域例和条件边界预解路径 | 固定角谱流与经典实现背景复用；实际公共图平凡化未取得；原截断收敛未处理 |
| [Sonin 边界与度量](../../../spectral-results/realizations/sonin-boundary-and-metric.md) | J-SONIN / S1–S6 | 两种测度的伴随规范、像空间正交投影；最大域诱导边界作用；符号平衡与不变扩张族；抽象域反例及 Sonin 零端点强极限 | Hilbertian 稳定性复用；实际一般有限位最大域作用仍是条件；单个投影不选唯一扩张 |
| [有限型迹异常](../../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md) | T-ANOMALY / T1–T7 | 固定阶段快速 seminorm 尾；共同窗 profile 有限部、一维强商和普通连续循环余锥；非 augmentation 反例 | SC05 一般 cutoff 背景复用；标准 LF/卷积空间输入明确列出；普通迹类平均另有 HYP |
| [局部核与精度](../../../arithmetic-geometry/proofs/local-overlap-and-precision.md) | T-KERNEL / K1–K8 | 球 GNS 精确识别；有限 inverse/whitening、两端及 N=0；双边相对核非紧；单位相位、两模误差、Tate midpoint 与标量下降反例 | 一般 GNS 背景复用；不是 C 的 Gamma 压缩或 B 的原子模型；不进入 gallery/genuine 构造 |

所有局部锚点的精确路径、行段、源码散列、类型和外部输入在[机器锚点清单](baseline/extraction-claims.json)。每稿末尾提供人可读的原文对应表，稿内用稳定的 ASCII 锚点定位。

## SOURCE：外部输入的实际核对范围

| 输入 | 本阶段核对 | 只允许承担的步骤 |
|---|---|---|
| CCMq24, arXiv:2403.01247v1 | 主源码与冻结 core tar 成员逐字节相同；回读 q 系列的一次及二次公式、`shiftan`、`hyperg4` | A4–A5 的精确形式系数；不承担固定频率或实际固定 q 渐近 |
| CCM24, arXiv:2310.18423v2 | 主源码与冻结 core tar 成员相同；回读 duality、Theorem 4.6 的 `isosonin` 及内积说明 | S1 的规范上下文和 S6 的固定有界同构；不承担最大域动作或酉性 |
| Connes 1998, arXiv:math/9811068v1 | gzip 解压正文与冻结 core 相同；回读 §VII Theorem 4、(25)–(33)、Lemma 2、(37)–(49) | T2 的标量核、几何和与分数阶 seminorm 尾；普通算子迹门仍保留 |
| Connes–Moscovici prolate, arXiv:2112.05500v1 | 直接回读主 PDF 的 beta、边界域、Lemma 2.5、Theorem 2.6(iv) | Z4–Z5 的实际变域和正参数两侧谱输入；不由此推断路径正则性 |
| Naboko–Solomyak, arXiv:math/0504190 | 对应 PDF 证明未成功取得，明确不列为已核准 | 不承担本次结论；A9 显示原振荡构造的有序尾积估计，范围另列 C03 |

版本、散列、成员与行段见[外部输入清单](baseline/external-inputs.json)。通常严格 LF 的有界集正则性与 Tate–Bruhat 连续卷积结构作为明确标准空间输入；没有以一个逐阶段估计冒充任意完成化的全 LF 联合连续性证明。

## CHECK：更正、自检与来源层级

[更正记录](corrections.md)有四项：C01 更正第一阶段 N06 将形式 q 误说成固定频率变量的措辞；C02 保留弱加权展开常数系数的规范自由；C03 分开实际尾积证明与未核准的外部 Birkhoff–Adams 引用；C04 保持标量有限部与普通迹类积分的门。

第二阶段完成的检查由[检查回执](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)记录：

1. SJW 113 项展开字节、FTA 字节及逐锚点原文行段再次核对；外部三个 core payload 与版本档案匹配。第一阶段冻结正文、两份总结及旧回执保留原字节。
2. 六稿九模块全部存在；41 个局部锚点各有 HYP、PROOF、CHECK 及机器来源对应。正式 ID+STATUS 与冻结索引比较，没有升级或更改记录。
3. UTF-8、数学围栏、ASCII 安全文件名、本地链接和锚点检查；不生成未来主题稿、证书或审阅空文件。
4. 对有限逆/端点/创新 Gram、块商的有限有理参数 Taylor 系数、模型递推残差、抽象调制链及二次形式系数抵消作有限精确代数小检查。这些样本不自动证明通式；一般证明仍在稿内。它们不是附件验证器重放、CA 证书或独立对抗复核。
5. audit_twenty_seven 完整 MANIFEST 无新增、删除或修改；状态/生成块匹配，路线视图仅 LF/CRLF 规范化差。展开会话登记 rev=28 是既存会话状态，MANIFEST rev=27；本阶段未生成语料 audit_twenty_eight。
6. ZIP 全成员 CRC、唯一根目录、无危险路径、载荷 SHA-256、与交付目录逐字节一致及解包后的链接通过；回执为[第二阶段包检查](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)。包本身散列在相邻 `.sha256`，避免自引用。

这些检查不声称每份证明已被独立接受。第一阶段 `freeze-verification.json` 和 `package-verification.json` 是历史回执，其“15 文件”范围不描述第二阶段 ZIP；第二阶段实际文件以[包内清单](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)为准。

## OPEN：完成提取后仍保留的门

| 门 | 准确停止点 | 关联的已有状态 |
|---|---|---|
| 有限系数 CA | M1–M4 证明外包逻辑，没有程序重放；FTA companion 包仍缺 | 不新增 THM-CA；audit_twenty_seven 的认证窗口仍按其冻结范围 $1<\lambda^2\le4.5$ |
| 真实固定有限位强渐近 | A7–A8 的块漂移、逐点和加权余项仍需实际链证明；临界门不足 | `A-STAR-SIMPLE-INF OPEN`；完整 `UNVER-DISCRETE-WKB-ERROR OPEN` 不结案 |
| 一般正参数实现 | Z6 的图平凡化/边界映射及 S3–S4 的最大域动作未核准；零端点不选扩张 | `A-WEAK-SONIN-PHASE THM-COND`、`UNVER-C-PROLATE-REALIZATION OPEN` |
| A.5 目标换位子 | 本阶段没有证明压缩半次幂换位子的有界性 | `CM22-GAP-TRUNC OPEN`；已有 Calkin/HS 结果复用 |
| 普通算子迹 | T7 的迹类强可测、局部迹范数可积和标量/普通迹一致仍作前件 | `UNVER-C98-VII-TRACE-CLASS OPEN` |
| 全局比较及谱忠实性 | 普通连续零次 cofiber 和局部核不构造全局完成化比较，也不保留每个零点扇区 | 不推出全局 Weil 正性、真基态或 RH |
| 独立审阅接收 | 六稿均是待第五阶段复核的完整证明稿，非正式收录记录 | 不建立已接收清单，不改变 audit_twenty_seven 索引 |

## VALUE：下一阶段的实际输入

第三阶段可使用已经写出的局部核、正确 Sonin 度量与边界门，继续 J-LOCAL、T-GALLERY、T-RELATIVE；这些工作本次记录未启动。完整压缩、证书与惯性密度仍按第四阶段次序；独立对抗复核和接收裁定仍按第五阶段执行。此 ZIP 可以直接阅读和审阅，无需修改 audit_twenty_seven 或访问 GitHub 写入。
