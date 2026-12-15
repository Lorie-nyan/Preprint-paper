---
route: [A.4, A.5, C]
outcome: PLAN
formal_record: false
stage: baseline-and-normalization-freeze
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
---

# 原文—既有承载—非重复增量台账

## CLAIM / HYP：判决范围与口径

本台账为[添加计划](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)中的 16 项完成第一阶段定位。基线身份、实际读取和副本核对范围见[来源记录](source-record.md)；规范 N01–N24 见[规范审计](normalization-audit.md)。判重按对象、假设、量词、结论和证明范围进行；同名不自动重复，检索未命中也不自动构成增量。

本区 J-/T- 编号是局部计划锚点。下文“提取”表示选取范围，尚未转写、独立复核或接收新证明。audit_twenty_seven 记录使用 `ID STATUS`；GH 锚点以固定提交 C1–C3 添加区的准入表和更正为准，不冒称正式索引记录。所有未来主题文件名在本阶段仅为归宿规格，没有建立空稿。

## PLAN：完整分配表

| 局部锚点 | 冻结判决 | 唯一证明归宿 | 主要规范 |
|---|---|---|---|
| J-MOMENT | 提取严格外包方法；计算实例设 CA 门 | `jacobi-moment-enclosures.md` | N02、N04、N24 |
| J-NORM | 提取范数约束与受限反例 | `jacobi-asymptotic-gates.md` | N04、N07 |
| J-Q | 提取共同可微展开否证；二次项限迭代量词 | `jacobi-asymptotic-gates.md` | N06、N07 |
| J-WEYL | 条件分类；纯无穷位实际误差限域核对 | `jacobi-asymptotic-gates.md` | N01、N05、N07、N09 |
| J-ZERO | 提取零参数确定实现与扩张无关强极限 | `zero-parameter-domain-and-limit.md` | N05、N09、N10 |
| J-SONIN | 提取条件边界分类与非酉度量工具 | `sonin-boundary-and-metric.md` | N01–N03、N09 |
| J-TOPOLOGY | 提取变参数域前件与半轴投影反例 | `zero-parameter-domain-and-limit.md` | N09、N10 |
| J-LOCAL | 提取已完成受限命题和全矩阵验收 | `local-hecke-candidate-gates.md` | N08、N11 |
| T-ANOMALY | 提取一致有限部与一维上链异常 | `finite-type-trace-anomaly.md` | N12–N17 |
| T-KERNEL | 提取精确有限逆、限定相位和 midpoint 边界 | `local-overlap-and-precision.md` | N18、N19 |
| T-GALLERY | 提取固定 untilt、有限 framed 与分层部分 | `lattice-gallery-and-stratum-descent.md` | N20 |
| T-RELATIVE | 提取前代数限制像与全局非开性边界 | `relative-comparison-boundaries.md` | N17、N21 |
| T-COMPRESSION | 提取声明 bump 模型的完整解析组装 | `smooth-weil-compression.md` | N12–N14、N18、N22、N23 |
| T-BUDGET | 提取解析误差界与验收契约 | `compression-certificates.md` | N22、N24 |
| T-FINITE | 证书门后提取数值行；解析 Gram 可先取 | `compression-certificates.md` | N23、N24 |
| T-DENSITY | 先取条件证明；具体模型负密度设 CA 门 | `signed-inertia-density.md` | N23、N24 |

16 项对应 12 份未来主题稿。不同锚点共享文件时仍保留各自 HYP 和准入门，不能按文件数或局部锚点数计算定理数。

## SOURCE / DEP / VALUE：逐项裁定

### J-MOMENT：从矩公式到严格系数外包

**SOURCE。** SJW:LATTICE:95-210（`eq:derivative-tail`），INTERVAL:1-170（`thm:interval-correctness`、`box:failure-policy`），A/B 配置及相关 D/E 数值审计。

**DEP / 最近邻。** `A-MOMENTS-LATTICE THM`，`attempts/A/semilocal/moments-and-integrality.md` Lemma A、Prop B、Cor B1；`CCMq24-P3.1 THM`、`CCMq24-C4.2 THM`、`CCMq24-P4.1 THM` 已有矩/Hankel 背景。

**决定提取的差异。** 提取显式矩形尾外包、概率归一化分母正下端、共同矩输入到 Hankel/LDL、Stieltjes、modified Chebyshev 等四种重构的验收与失败语义。既有精确公式、确定矩问题和整性不重写。

**HYP / CHECK。** 固定有限地方集、阶数、格截断和区间输入；每条除法核正下端。`h_20` 区间含零只记未认证。已有 N=5/12 payload 的身份不等于本阶段重放，也不外推大指标。后续计算接收须逐配置核源字节、验证器与输出。

**VALUE。** 补上严格有限 Jacobi 系数外包的可审阅操作链；不提供固定参数无限强渐近。

### J-NORM：首一范数比与 Jacobi coboundary

**SOURCE。** SJW:D:111-330（范数变分与 coboundary），E:414-510（`p02:thm:countermodel`）。

**DEP / 最近邻。** `A-GRAM-IS-INVERSE-MULTIPLIER THM`、`A-TAIL-DET-IDENTITY THM`，`attempts/A/semilocal/single-prime-resonance.md` §§1–4；`A-THETA-MULTIPLIER THM`。这些识别 Gram/乘子和尾行列式，不等于本项的统一首一范数变分约束。

**决定提取的差异。** 提取统一双侧界、比率的有界 coboundary 与望远镜约束，继而记录有极限、无宇称展开及宇称展开分别被强制的系数条件。抽象交替平方根调制/块漂移反例说明这些弱前件不能独自给出固定参数分类。

**HYP / CHECK。** 首一范数按同阶变分最小性比较，不把粗 Hankel 比较相除当统一界。反例属于抽象 Jacobi 族，不声称实际 Euler 链出现同样漂移。

**VALUE。** 精确界定现有 Gram 背景的推理能力，减少未证渐近被当作必然结论的风险。

### J-Q：形式一次项与共同可微邻域的限制

**SOURCE。** SJW:D:331-446（`p01:prop:q-first`），E:541-647（形式二次块项）。

**DEP / 最近邻。** `A-NO-Q-EXPANSION THM` 是多个自然 q 参数在原点不可微；`A-RESONANCE-FIRST-ORDER THM` 是实际固定素数频率的有限指标首阶展开；`C-PRIME2-RESPONSE-DECAY THM` 是实际 sigma 响应趋零。

**决定提取的差异。** 保留单素数形式 q 的精确一次导数及其对共同可微、余项导数受控、无宇称整数幂展开的否证。二次块漂移的 `64/pi`、`-16/pi` 只记录“形式系数在先，大指标极限在后”。

**HYP / CHECK。** 否证需要原文的共同邻域和余项导数控制；固定非零 q 的展开未被此项排除。不得改写路线 C 已有实际响应的状态，也不得把形式 q 换成多个独立自然 `1/p`。

**VALUE。** 给一般半局部渐近设量词门，而不扩大既有 q no-go。

### J-WEYL：块漂移到非临界分类的条件接口

**SOURCE。** SJW:E:91-413、670-737；F:62-534、582-685（实际递推、临界停点及 Green 更正）。

**DEP / 最近邻。** `S-HERMITE-DEFICIENCY THM` 已有纯无穷位亏指数；`A-PR-ARCHIMEDEAN THM` 与 `A-PR-ARCHIMEDEAN-WKB THM-COND` 位于 `attempts/A/semilocal/plancherel-rotach-bands.md`；`UNVER-DISCRETE-WKB-ERROR OPEN` 保留。

**决定提取的差异。** 提取原块递推下显式漂移与加权可和余项如何进入非临界 LC/LP 判据。纯无穷位实际差分解及误差只作为待核的限域证明增量。已知 LC、经典亏指数和一般 WKB 背景不再算新增。

**HYP / CHECK。** 完整列明系数展开、余项权、非临界条件和实际解的误差。`theta=0` 不纳入非临界定理。采用 N01 的正确 Green 形式；不凭渐近首项结清 H5 或一般半局部强渐近。

**VALUE。** 把“若有强渐近”拆成可逐项验收的数学前件；不选择指定自伴实现。

### J-ZERO：零参数图核心及扩张无关强极限

**SOURCE。** SJW:F:537-581（`p03:thm:lambda-zero`），H:90-315；G:686-727。

**DEP / 最近邻。** `S-HERMITE-DEFICIENCY THM` 的正参数经典域；`UNVER-C-PROLATE-REALIZATION OPEN` 所指辅助实现/原截断；`UNVER-SEMILOCAL-DEFICIENCY OPEN` 所指 adelic Heun 候选。后二者与本项对象或极限不同。

**决定提取的差异。** 固定任意有限地方集，提取 $(1+s^4)d\mu_S$ 上多项式图稠密、$W_0=-J_S^2-1/4$ 的确定实现，以及扩张同一有限支撑前算子的任意逐项扩张在 $\lambda\to0$ 时的强预解极限；相应负谱/Sonin 强极限保留原实现条件。

**HYP / CHECK。** 固定位集和公共有限支撑前算子，不要求连续选角。该扩张无关结论不选正参数角，也不证明路线 C 原有限截断在固定正参数的收敛。

**VALUE。** 为零参数端点提供确定对象，避免把形式极限当成无限算子实现。

### J-SONIN：边界签名与非酉转移的正交投影

**SOURCE。** SJW:G:185-257、400-683（`p04:thm:projection-lagrangians`），I:193-300、409-500。

**DEP / 最近邻。** `CCM24-T4.6 THM` 的 Hilbertian 同构、`CCM24-P4.5 THM` 的已有核心背景、`A-THETA-MULTIPLIER THM`；`A-WEAK-SONIN-PHASE THM-COND` 保留域前件。

**决定提取的差异。** 在最大域受 Sonin 幂等作用等完整前件下提取边界签名与不变 Lagrangian 族分类、非唯一性和最大域前件的必要性。另提取转移后的实际 Gram、正交投影公式与相似幂等正交条件。

**HYP / CHECK。** 不把最大域作用或所选域约化当已证。未归一化/概率测度和复 Euler 坐标分开；$BP_MB^{-1}$ 不自动正交。SJW:G:774-967 的已有经典域桥背景只引用，不整段再次提取。

**VALUE。** 把扩张选择和度量识别分成可验收的两项工作。

### J-TOPOLOGY：变 lambda 的域门与负半轴投影

**SOURCE。** SJW:H:316-672、756-1037（`p05:thm:projection-topologies`）。

**DEP / 最近邻。** `S-LCO-SPECTRAL-FLOW THM`，`attempts/shared/lco-spectral-flow.md` §§0–5，已有固定正参数边界角谱流及 LC 预解性质；`A-PMINUS-COMMUTATOR-HS THM` 属另一个负谱换位子对象。

**决定提取的差异。** 记录变参数公共域/图平凡化、边界映射和 Krein 前件；提取范数预解与零点间隙仍不足以控制整个负半轴投影范数的谱逃逸反例。零参数强极限归 J-ZERO，固定边界角谱流和 LC 预解 HS 复用。

**HYP / CHECK。** 实际变参数域不得假定共同。抽象逃逸反例只限制拓扑推理，不冒称实际 prolate 家族存在相同逃逸；行列式零点与条件性的穿越/谱流另外验收。

**VALUE。** 给 A.5 及参数族比较标出所需拓扑；不提供压缩换位子界。

### J-LOCAL：局部候选的端点和全矩阵验收

**SOURCE。** SJW:J:74-408、409-626、715-901（`p07:thm:pinching`）。

**DEP / 最近邻。** `A-WEILREP-ONLY-POLY-G THM`、`A-WEILREP-NO-PADIC-LIE THM`，`attempts/A/semilocal/weil-representation-refuted.md`；已有普通 Lie 受限否证复用。GH 已有一般系数/相位保留边界不重复。

**决定提取的差异。** 提取标量 Laurent/有界交换子候选的具体量词、矩阵 type 的全部端点方程、自伴系数关系及已完成 pinching 原型；保留完整缺陷方程作为真实候选验收。

**HYP / CHECK。** H4 为 Borel/dilation 数据；球真空不重复加 Euler 权。genuine、小 type、cover splitting、`p=2` 例外分别核准。pinching 原型不等于完整 genuine B2 或三基酉桥；尚未统一补偿项排除为已证结论。

**VALUE。** 得到可以判否具体候选的有限规格，不扩大为所有 p-adic 算子的不可能性。

### T-ANOMALY：有限型一致有限部与一维 cofiber

**SOURCE。** FTA:840-1442（`thm:uniform-scalar-profile-asymptotic`），1633-1891（`thm:finite-parts-anomaly-line` 和 ordinary cochain cofiber）。

**DEP / 最近邻。** `C98-T4 THM` 的有限 S 标量核公式；`UNVER-C98-VII-TRACE-CLASS OPEN` 的迹类门；GH SC05 已有强 Schwartz cutoff/标量收敛，IT01 已有 formal relative square/cone 运输规格及 C20 限缩。

**决定提取的差异。** 提取固定 conductor/紧支撑阶段上的有界集一致余项、精确 $2m_1(a)\mathrm{ev}_1$ 异常方向、闭异常线与 Hausdorff 商、ordinary continuous cyclic cochain 的零次类，以及 `ev_1` 非卷积 augmentation 的具体反例。一般 cutoff 近似与一般 formal cone 清单不重复。

**HYP / CHECK。** 固定 profile 支撑窗和 $L^1$ 控制，强对偶拓扑与代数 $H^0$ 分开；标量核公式不变成普通算子迹。FTA:803-806 已有迹类条件，无新迹类证明。该 cofiber 不等于 Meyer analytic cyclic 或已构造的相对群胚类。

**VALUE。** 为后续比较提供一个定义和异常方向均明确的解析起点。

### T-KERNEL：重叠核、有限逆与受限反例

**SOURCE。** FTA:1895-2491（Poisson/球模型、有限 Jacobi 逆与端点）；2492-2901（相位、复 Tate midpoint）。

**DEP / 最近邻。** `B-SEMILOCAL-THRESHOLD THM` 的有限区间原子移位非紧性；`C-PRIME2-CUBIC-COMPRESSION THM` 的原 Gamma 权乘子三次压缩；GH AF01–AF04 的固定 untilt 环带 Frobenius 下降，CB 已有系数/相位的一般边界。

**决定提取的差异。** 提取算术球基变换、固定 $K_p(i,j)=p^{-|i-j|/2}$、有限段逆的两端与双边压缩秩二差、单点例外、双边 $K_p-I$ 非紧性；相位部分只取显式两模自相关反例，midpoint 只取原具体模型的阻断。

**HYP / CHECK。** N18 的 FTA 重叠 K、路线 C 的 $K_{C,n}$ 和移位截断不同，不能互套。Poisson 正性不等于完整 Weil 正性；复 Tate 和 p-adic 环带不同。标准 GNS 理论及一般 HN 不足背景不另列新增定理。

**VALUE。** 使局部核比较保留精确端点、相位和算术尺度。

### T-GALLERY：保留历史的有限几何与分层跳变

**SOURCE。** FTA:2904-3184、3185-3445、3446-3910（有限 tagged UCP 复合与 `thm:schubert-specialization-obstruction`）。

**DEP / 最近邻。** GH HR01 已有 `(2,0)/(1,1)` 同支撑、同 determinant degree 的两条格链；HR02 的秩权/张量 dual-Tate 条件按 C23 限缩；AF 的固定 untilt 对象复用。

**决定提取的差异。** 增加 projective distance 与实际高度、两/三步固定端点纤维、保留 unreduced history 的 Schur/UCP 复合、非满的特征空间嵌入、精确层下降与 $1-p^{-1}$ 特化跳变。HR01 两链反例和既有 degree 字典仅作 DEP。

**HYP / CHECK。** 固定 untilt、rank 2、有限 framed 数据；树不局部有限，$p\ne\xi$，算术尺度外加。dagger 不是逆；跳变只否定声明的跨层标量范数连续载体，不否定构造性或 correspondence。实际 Hecke pull–push、稳定子下降和跨 untilt 族暂缓。

**VALUE。** 给简单格核保留端点之外的历史与层信息，并限定几何比较失败的范围。

### T-RELATIVE：实际前代数箭头与全局非开性

**SOURCE。** FTA:5387-5680（四种相对对象、限制像与 bornology），5710-5754（idele locus 非开性的基本邻域论证）。

**DEP / 最近邻。** GH IT01 及 C20 已有限缩后的 formal comparison/cone 规格；SC02/SC06 已有正则、强 Schwartz、TV 与非紧性的分型；`CCM07-T4.16 THM` 的全局平滑核迹/模块不等于本区 Picard 比较。

**决定提取的差异。** 只取有限 S 前代数的实际 restriction image 与商 bornology、具体 chain/cochain 方向，以及全局 restricted-product 拓扑下 idele locus 非普通开集。一般需要完成化/切除/迹的检查清单只引用。

**HYP / CHECK。** 前代数有限群支撑与完成化的整个靶代数分开。全局已有 cyclic-module 箭头不是待构造 Picard/半局部比较。普通开对切除不从全局 idele inclusion 推出。

**VALUE。** 给 T-ANOMALY 到几何/全局类的比较留下对象明确的实际停点。

### T-COMPRESSION：完整光滑 Weil 压缩

**SOURCE。** FTA:3911-4673，特别是精确本原基与 master matrix；模型参数、无穷位符号、素数项和极点项均保留。

**DEP / 最近邻。** `C-WEIL-RECONSTRUCTION-EFFECTIVE THM`、`C-LEAKAGE-POLYNOMIAL-TRANSFER THM`、`C-SUM-UNIFORM-LOWER-BOUND THM`、`C-NEARZERO-EFFECTIVE THM` 已有原域重建/传输。`C-PRIME2-CUBIC-COMPRESSION THM`（`attempts/C/variation/prime2-cubic-compression.md` §§1–3）使用实际 sigma、原 Gamma 权及 Gram 乘子三次幂，不承载本项固定 bump 的完整三部分矩阵。GH IT06 的有限 primitive 比较仍是规格/未执行接口。

**决定提取的差异。** 固定 $L=\log2$、两项 bump 宽度和不交平移，完整组装 $T_\infty-L(K_2-I)+R^*J_0R$；证明两矩本原空间、精确极点消去、非正交基继承 Gram、精确 Toeplitz 周期化与本原滤波。

**HYP / CHECK。** 原始坐标为 $N+1$ 个 bump，本原域维数 $N-1$。必须先证明 $RB=0$ 再删极点；无穷位和有限位不删。普通/广义谱分开；秩二极点不并入有界符号，不能识别为路线 C 的真基态模型。

**VALUE。** 增加一个完整型、精确矩约束和继承范数都能逐项核验的有限模型。

### T-BUDGET：解析预算与严格谱验收契约

**SOURCE。** FTA:4693-4916、附录的实现/重放契约 7740-8019。

**DEP / 最近邻。** audit_twenty_seven `A-WINDOW-CERTIFIED THM-CA` 已有完整无限维窗口证书，但输入、对象与本项不同；路线 C 的有效重建估计也不替代本模型预算。

**决定提取的差异。** 整理声明 bump 的端点替换、非零 lag、对角积分、Taylor 与频率尾界；按普通/广义谱分别保存误差传播、Weyl 外扩和 G 正定验收。

**HYP / CHECK。** 先交付有证明的预算与可审阅契约，再核 payload。区间 LDL 碰零只记未认证；浮点中点和散列身份均不能替代严格隔离。

**VALUE。** 为 T-FINITE 接入提供完整误差账户，而不是重复通用区间算术背景。

### T-FINITE：十二项案例与裸几何比较

**SOURCE。** FTA:4917-5174（`thm:certified-finite-section-inertia`、裸测地线 Gram）、7740-8019（companion 契约）。

**DEP / 最近邻。** GH IT06 的有限 primitive 接口没有完成本表；HR01 也不包含本项解析 Gram 和数值惯性。audit_twenty_seven NX 窗口和 C 近零谱簇不替代本项证书。

**决定提取的差异。** 十二项 $N=2,3,4,6,8,12$ 与 $\ell=L/8,L/10$ 的案例逐项保留验收位置；数值行暂缓。裸测地线本原 Gram 的正定性和 `det=2^N-1` 解析公式可先转写；具体负惯性/同坐标不比例待证书。

**HYP / CHECK。** companion 未取得，原文报告不是本阶段 THM-CA。每个案例独立验收，不能只核三项负例。正合同和同坐标比例分开，$N=2$ 一维例外保留；不否定全部几何识别。

**VALUE。** 建立可以暂停数值而继续解析内容的准入门，避免缺包阻断整项添加。

### T-DENSITY：从严格有限负方向到符号惯性密度

**SOURCE。** FTA:5175-5383（`thm:exact-symbol-inertia`）及相关附录解析尾证明。

**DEP / 最近邻。** audit_twenty_seven 的 `C-NEARZERO-EFFECTIVE THM` 给完整算子的近零谱簇，不给本 bump Toeplitz 符号的正负密度。标准第一 Szegő 定理是外部 DEP，不作为本次首创成果。

**决定提取的差异。** 先取“指数尾解析 + 严格有限负方向”到非零符号、零集测度零、开放负弧和惯性密度的条件链；两矩余维二/极点秩二的 $O(1)$ 惯性控制保留。

**HYP / CHECK。** 具体两项 bump 的负密度继承 T-FINITE 的证书输入。不得写成无计算依赖的纯 THM，不补造密度数值或有效大 N 起点，也不扩大为所有素数的全局 Weil 型反例。

**VALUE。** 精确连接一个有限严格负方向与同一采样模型的渐近谱符号。

## CHECK：复用、暂缓与排除的共同台账

| 内容组 | 冻结判决 | 已有承载/停止原因 | 受影响锚点 |
|---|---|---|---|
| 格和、Carleman、Hankel 与标准 GNS | 复用 | audit_twenty_seven 矩记录及标准背景；新方法不等于重写全部基础理论 | J-MOMENT、J-NORM、T-KERNEL |
| Gram/乘子、两循环向量、实际首阶共振和路线 C sigma 响应 | 复用 | 正式 THM 已有；形式 q 与实际 sigma 量词另列 N06 | J-NORM、J-Q、T-COMPRESSION |
| 纯无穷位经典 LC/亏指数、经典域桥 | 复用 | `S-HERMITE-DEFICIENCY THM`、`A-PR-ARCHIMEDEAN THM`；SJW:G:774-967 非全新段 | J-WEYL、J-SONIN |
| 固定角谱流、LC 预解 HS、Calkin 结构 | 复用 | `S-LCO-SPECTRAL-FLOW THM`、A.5 已有 THM；`CM22-GAP-TRUNC OPEN` 不变 | J-TOPOLOGY |
| C 的重建、三次压缩、泄漏传输、和域下界、近零簇 | 复用 | 六项正式 THM 各有自己的实际对象；不再写待补证明 | J-Q、T-COMPRESSION、T-DENSITY |
| GH 正型商、删谱、终点忠实性 | 复用 | F01–F07；正型商可删零点，不能自动导出 RH | 全部比较接口 |
| GH 系数、SC 演算、HR01、AF 及 formal cone 规格 | 复用 | 已有 CB/SC/HR/AF/IT；更正 C20–C23 限缩必须同时使用 | J-LOCAL、T-ANOMALY、T-KERNEL、T-GALLERY、T-RELATIVE |
| 固定参数一般半局部强渐近、临界 theta、实际域作用 | 暂缓实际结案 | 原文缺承重前件；可交付条件分类，不能升级 OPEN | J-WEYL、J-SONIN |
| genuine B2、三基酉桥、实际 Hecke/群胚/Picard/全局完成化 | 暂缓实际构造 | 本阶段只冻结已有有限结果与停点 | J-LOCAL、T-GALLERY、T-RELATIVE |
| 版本外 Sonin/负谱和外部完成化输入 | 暂缓承重接收 | 直接核准精确版本与命题后再依赖；见来源记录版本门 | J-SONIN、J-TOPOLOGY、T-RELATIVE |
| SJW 未统一补偿项 | 排除为已证结论 | N08 的载体类型与缩放未统一，不开启新补偿研究 | J-LOCAL |
| FTA companion 数值行与具体负密度 | 暂缓数值接收 | 缺 payload；解析预算与条件链可继续 | T-FINITE、T-DENSITY |
| 全文搬运、局部正核即整体正性、有限谱即真基态 | 排除 | 重复或超出原结论；不提供 RH 证明 | 全部单元 |

固定 GH 最近邻来自同一提交的 `accepted-content.md`、`comparison-ledger.md`、相邻正文及 `corrections.md`；每份 blob 身份见[远端清单](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)。其锚点与更正是范围证据，本台账不复制一套已合并证明。

## CHECK：第一阶段验收与后续变更规则

16 项均有 SOURCE、DEP、差异、HYP/CHECK、VALUE 和唯一文件归宿；24 项规范均有定位和处理方式。冻结新增最近邻 `C-PRIME2-CUBIC-COMPRESSION THM` 后，T-KERNEL/T-COMPRESSION 仍有上述对象差异，12 份归宿分配保持不变；已存在的经典域桥、迹类型区分和 HR01 不算新增成果。

每个后续提取单元先回读本行完整原段和所用更正，再写证明。若对照版本变化，出现同对象同条件同结论的新增承载，该行改为复用并记录理由；不因固定基线而继续制作已重复证明。外部输入或证书取得后只解除对应门，不自动升级其他行。

## OPEN / VALUE：保持的数学状态

`A-STAR-SIMPLE-INF OPEN` 全参数 NX、audit_twenty_seven `A-WINDOW-CERTIFIED THM-CA` 的 `1<lambda^2<=4.5` 范围、`CM22-GAP-TRUNC OPEN`、`UNVER-C-PROLATE-REALIZATION OPEN` 与 `UNVER-C98-VII-TRACE-CLASS OPEN` 均保持原状。台账完成的是非重复范围与准入规格冻结，证明转写和对抗复核属于后续阶段。
