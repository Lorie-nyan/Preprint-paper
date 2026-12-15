---
route: [A.4, A.5, C]
outcome: INDEPENDENT-ADVERSARIAL-REVIEW-WITH-CERTIFICATE-HOLD
formal_record: false
reviewer: user-authorized-independent-subagent
audit_date: 2026-10-10
reviewed_anchors: [B1, B2, B3, B4, B5, B6, B7, B8, B9, F1, F2, F3, F4]
numerical_cases_accepted: 0
---

# 压缩预算与有限证据的独立对抗复核

本稿是用户授权的新审阅上下文子代理的独立回读、推导和范围裁定，不是外部人类 peer review，也不是 audit_twenty_seven 正式索引接收。原证身份已重新核字节：FTA 源共 8461 行，SHA-256 为 `62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff`；原路径、身份与锚点分别由[来源表](../source-record.md)和[冻结清单](../baseline/compression-claims.json)定位。实际回读的承重行段逐项列出。已读[更正 C01–C08](../corrections.md)、[阶段五计划](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)、[外部输入表](../baseline/compression-external-inputs.json)和[证书接入表](../baseline/compression-certificate-intake.json)。

本稿接受 7 项解析证明、4 项条件蕴含，保留 2 项 PLAN。条件蕴含的证明得到独立接受，不表示其数值前件已成立：12 案仍全部缺 payload，两个 bump 的实际球记录为 0/2，无静态重放。原文的环境、散列、十进制端点和“certified”措辞均不能解除此门，SJW 的另一 Jacobi 模型证书也不能替代。历史 108 项检查未被当作独立复核；新增[标准库检查](../checks/compression-review-algebra.py)与[回执](../baseline/compression-review-algebra-checks.json)只核有限精确代数和两个逻辑反例，不计算积分或本征值。

<a id="b1"></a>

## B1 — accepted-proof · THM

**CLAIM。** 接受端点安全换元、归一化缩放和两侧指数矩尾界。

**HYP。** $j>0$，整数 $q\geq0$，$Y\geq0$；$\alpha$ 为实数，$C_\ell=(\ell I_0)^{-1/2}$。

**DEP-SOURCE。** 实际回读 FTA:4712–4750、7411–7466，依赖本次接受的 W2。

**PROOF。** $x=\tanh y$ 给 $(1-x^2)^{-1}=\cosh^2y$、$dx=\operatorname{sech}^2y\,dy$。两尾中将 $e^{-j\cosh^2y}$ 上界取在 $Y$，而 $\int_{|y|>Y}4e^{-2|y|}dy=4e^{-2Y}$，确得 $4e^{-2Y}e^{-je^{2Y}/4}$，常数 4 已含两侧。指数矩额外权最多为 $e^{|\alpha|\ell}$，加上缩放 $C_\ell\ell$ 即得其尾。$t=\ell x$ 同时核出 $L^1$ 范数和偶矩的 $\ell^{2q+1}$。

**CHECK。** $I_0>0$ 的解析事实不等于某个实际球下端已严格正；后者才容许球中的平方根和除法。换元后的函数在 $|\operatorname{Im}y|<1/2$ 无 $\tanh/\operatorname{sech}$ 极点，但每次实际求积还必须验证所用复邻域和函数球。不能跨原 bump 的非解析端点进行全纯求积。

**OPEN-VALUE。** 解析预算成立；具体归一化球、极点矩球和误差宽度仍未取得。

<a id="b2"></a>

## B2 — accepted-proof · THM

**CLAIM。** 接受实轴全局界 $13+2\log(1+|\tau|)$ 与对称全纯表达。

**HYP。** 实 $\tau$；复求积变量在 $|\operatorname{Im}z|<1/2$ 内。

**DEP-SOURCE。** 实际回读 FTA:4799–4815、7468–7531；独立核读 [DLMF 5.9.16](https://dlmf.nist.gov/5.9.E16) 和 [5.15.5](https://dlmf.nist.gov/5.15.E5)。

**PROOF。** 对 $z_\tau=1/4+i\tau/2$，正实部使 $|1-e^{-z_\tau u}|\leq\min(2,|z_\tau|u)$。分在 $u=1/a$，第一段积分至多 1，第二段是 $-2\log(1-e^{-1/a})$；$1-e^{-x}\geq x/(1+x)$ 给 $1+2\log(1+a)$。递推的 $1/z_\tau$ 至多 4，另有 $\gamma<1$、$\log\pi<2$，因此实际得到 $8+2\log(5/4)+2\log(1+|\tau|)$ 的更小界，放宽至 13 正确。对称表达的两个参数实部为 $1/4\mp\operatorname{Im}z/2>0$，故全纯；实轴两项共轭。

**CHECK。** 常数 13 足够且未依赖 Stirling 在 $\tau=0$ 的错误外推。不能把实部运算当成复变量全纯函数；完整 panel 邻域须留在开条带内，光检查实轴中心点不够。

**OPEN-VALUE。** 无解析缺口。该界是确定性的理论预算，不是实际求积球或窄数值预算。

<a id="b3"></a>

## B3 — accepted-proof · THM

**CLAIM。** 接受非零 lag 的单侧 signed remainder 规则。

**HYP。** 同一正实偶 bump，$k\geq1$、整数 $Q\geq0$；实际有限和球 $\boldsymbol S_{k,Q}$ 已正确包围有限正项和。

**DEP-SOURCE。** 实际回读 FTA:4752–4779；W8 负责精确级数，B1 负责每个指数矩的尾。

**PROOF。** 精确关系是 $a_k^\infty=-S_{k,Q}-R$，$0\leq R\leq\mathcal R_{k,Q}$；所以 $-\boldsymbol S_{k,Q}+[-\mathcal R_{k,Q},0]$ 包围真实系数。独立检查漏项首指数为 $2(Q+1)+1/2=2Q+5/2$，后续是公比 $e^{-2(kL-2\ell)}$ 的级数。

**CHECK。** $Q=80$ 有 81 项；素数块 $-Lr^k$ 不包含于本 lag 球。$L,\ell,C_\ell$ 和指数计算都需向外处理；共享参数相关性可以导致包围变宽，却不能成为舍弃尾的理由。

**OPEN-VALUE。** 公式及单侧扩张正确；未取得实际 $\boldsymbol S$，所以没有任何案例的数值包围被本次接收。

<a id="b4"></a>

## B4 — accepted-proof · THM

**CLAIM。** 接受 Fourier 频率尾、$D_d$ 缩放与导数范数的粗解析 majorant 路径。

**HYP。** $T\geq1$、整数 $d\geq1$；$D_d=\|\psi^{(d)}\|_1$ 是真实范数。数值使用另需其实际上界。

**DEP-SOURCE。** 实际回读 FTA:4829–4841、7533–7591。原文给频率尾与缩放；原稿 B4 后半的多项式 majorant 是展开计算门的附加步骤，本次独立核其代数与尾，不冒称缺失包已采用此算法。

**PROOF。** 支撑端点所有导数为零，$d$ 次分部积分无边界项，故 $|\widehat\psi(\tau)|\leq D_d|\tau|^{-d}$。两侧频率给 $1/\pi$；积分 $\tau^{-2d}$ 和 $\tau^{-2d}\log\tau$ 分别产生分母 $2d-1$ 与 $(2d-1)^2$，核准原预算。独立微分 $\eta P_d/(1-x^2)^{2d}$ 得递推 $P_{d+1}=(1-x^2)^2P_d'+[4dx(1-x^2)-2x]P_d$。本次精确复算得

$$
P_4=-12+24x^2+232x^4-528x^6+180x^8+120x^{10},\qquad A_4=1096.
$$

对 $v=\cosh^2y$，$v^8e^{-v/2}\leq(16/e)^8$；再以 $\operatorname{sech}^2y\leq4e^{-2|y|}$ 和 $v\geq e^{2|y|}/4$，确得两尾 $4A_4(16/e)^8e^{-2Y}e^{-e^{2Y}/8}$。所有常数与 $\ell^{1-d}$ 缩放均正确。

**CHECK。** $|\eta^{(4)}|$ 在导数零点处不能直接假定全纯。所列分段隔离或解析正 majorant 是合法路径，尚不是一次真实执行；该粗路径也没有证明原打印的窄 $B_{\rm freq}$。

**OPEN-VALUE。** 解析证明可接收，实际 $D_4$ 上界仍缺，原频率预算数值未认证。

<a id="b5"></a>

## B5 — accepted-proof · THM

**CLAIM。** 接受对角 Taylor 降维及完整剩余预算。

**HYP。** 同一实偶 bump，$Q\geq0$ 整数、$T\geq1$、$d\geq1$；有限积分必须另有真实向外球。

**DEP-SOURCE。** 实际回读 FTA:4781–4798、4817–4844、7593–7650；依赖 B1/B2/B4。

**PROOF。** 取 cosine 的次数 $2Q+1$ Taylor 多项式，其奇项系数为零，因此余项首阶是 $2Q+2$。实轴导数绝对值不超过 1，积分后得到 $\varepsilon=\|\psi\|_1(\ell T)^{2Q+2}/(2Q+2)!$。由 $|\widehat\psi|\leq\|\psi\|_1$ 和 $|P_Q|\leq\|\psi\|_1+\varepsilon$，平方误差至多 $\varepsilon(2\|\psi\|_1+\varepsilon)$；在 $[0,T]$ 乘 B2 上界并积分，因偶性出现 $T/\pi$。剩余 $|\tau|>T$ 必须加 B4 的双边尾。

**CHECK。** $Q=90$ 对应 $182$ 和 $182!$，不是 $180$。系数球误差、有限求积误差、Taylor 尾和频率尾各有角色，不能仅凭虚部含零宣布实积分正确。全纯求积使用 $P_Q(z)^2\mathfrak m(z)$，其球包围仍须验证。

**OPEN-VALUE。** 解析公式无缺口；原文的 $Y=4,Q_{\rm off}=80,Q=90,T=512,d=4$、panel 宽 $1/4$ 和 192 bit 仍仅为配置报告。

<a id="b6"></a>

## B6 — accepted-proof · THM

**CLAIM。** 接受直接周期化尾及显式积分 majorant，并与 Fourier lag 尾分账。

**HYP。** 整数 $d,J\geq1$，$c_L=\pi/L$，$D_d$ 为 B4 的真实范数。

**DEP-SOURCE。** 实际回读 FTA:7652–7738；依赖 W7/W8、B2/B4。

**PROOF。** 对 $|\theta|\leq\pi$，两个频率均在 $[(2j-1)c_L,(2j+1)c_L]$ 的绝对值区间：下界用于 $|\tau|^{-2d}$，上界用于对数。两符号之和和 $1/L$ 精确给因子 $2D_d^2L^{2d-1}/\pi^{2d}$。分子的对数导数至多 $4/[13(2x+1)]$，小于分母的 $4d/(2x-1)$，故正项函数递减。以 $t=2x-1$ 从 $t_0=2J+1$ 积分，$1+c_L(t+2)\leq(t/t_0)[1+c_L(t_0+2)]$ 给 $A_J+2\log(t/t_0)$；积分中的 $dx=dt/2$ 核出原式 $1/2$ 及两项分母。

**CHECK。** $J$ 截周期化频率索引，$K_0$ 截 Fourier lag；不能把一个尾的数值拿去替另一个。增长因子与衰减因子分别取不同区间端点是合法的正 majorant，不是同点近似。

**OPEN-VALUE。** 解析尾成立；无实际符号点值、负弧端点或负密度数值认证。

<a id="b7"></a>

## B7 — accepted-conditional · THM-COND

**CLAIM。** 接受真实矩阵球及完整有序谱隔离到惯性、秩和 radical 的条件蕴含。

**HYP。** 已证明 $H_N\in\boldsymbol H_N$；对称条目共享球，实际中点严格为 dyadic 对称矩阵；每个有序本征值的隔离区间有覆盖/计数依据。

**DEP-SOURCE。** 实际回读 FTA:4889–4952、7912–7921、7981–7986。独立核读 [Johansson Arb v1 §3.1、§5](https://arxiv.org/pdf/1611.02831v1) 的 dyadic 表示和向上半径传播，仅作为算术背景；本次未核任何 FTA verifier 实现。

**PROOF。** 对称误差逐项受记录半径控制，故 $\|\Delta\|_1=\|\Delta\|_\infty\leq\rho_N$，推出 $\|\Delta\|_2\leq\rho_N$。每个单位向量的 Rayleigh 商变化至多 $\rho_N$，min–max 给每个有序本征值同样的外扩。若全部外扩区间避零，符号逐一固定，$N-1$ 个非零本征值证明 full rank 和零 radical。严格 interval LDL 的每一步若避零，则对应精确消元合法，pivot 符号亦可给惯性。

**CHECK。** 隔离列表必须含全部本征值及重数，浮点求解器的输出列表不足。四个 LDL 失隔离案例只是该顺序未认证，并不证明奇异；中点/Weyl 路径需独立实际证据。条目参数的相关性不破坏保守范数上界。

**OPEN-VALUE。** 条件证明成立，实际矩阵球和有序隔离全部缺失。不得把本判决登记为任一案例的 THM-CA。

<a id="b8"></a>

## B8 — accepted-conditional · THM-COND

**CLAIM。** 接受 verified Cholesky 到广义谱以及逆范数到 gap 的条件蕴含。

**HYP。** B7 的真实包围；实际验证的因子/三角求解；$H_N$ 可逆，严格 $U_N\geq\|H_N^{-1}\|_2$、$V_N\geq\|G_N\|_2$。

**DEP-SOURCE。** 实际回读 FTA:4954–4969、7944–7974；W5 的 $G_N>0$ 已独立核准。

**PROOF。** $G=LL^*$，令 $y=L^*u$，则广义方程等价于 $L^{-1}HL^{-*}y=\lambda y$。其逆为 $L^*H^{-1}L$；$\|L\|_2^2=\|G\|_2$，故 $\|\widetilde H^{-1}\|_2\leq V_NU_N$，取 Hermitian 逆的谱范数倒数得到所述 gap。若 $\|I-HX\|_2\leq q<1$，$HX$ 可逆且 $H^{-1}=X(HX)^{-1}$，Neumann 界确为 $\|X\|_2/(1-q)$。

**CHECK。** 解析正定不代表实际机器 Cholesky 已认证。球里的三角求解、逆范数和 $q<1$ 都需真实证明；不得仅凭一个近似逆宣称可逆。$(H,G_{\rm geo})$ 是另一广义问题，不能拿继承谱区间做几何比例测试。

**OPEN-VALUE。** 条件蕴含接受，数值 gap 未接收。

<a id="b9"></a>

## B9 — retained-plan · PLAN

**CLAIM。** 保留身份、证据结构和失败语义为接入规格。

**HYP。** 未来实际取得原包，或另获授权生成有新身份的证书；当前台账仅为缺项登记。

**DEP-SOURCE。** 实际回读 FTA:7740–7921、7988–8017。独立核读 [Johansson integration v1 §2](https://arxiv.org/pdf/1802.07942v1) 的复邻域解析检验：它说明求积回调的责任，不证明缺失 FTA 回调遵守了该责任。

**PROOF。** 有限 dyadic 数和精确 $\mathbb Q(\sqrt2)$ 对提供可检查的逻辑输入；hash 标识输入字节，不能证明其积分包围来源。只有 bump 的归一化、矩、$D_4$、全部 lag 和 analytic budgets，再加逐案精确矩阵、隔离、两 Gram 谱及比较谓词，才能组成后续证明链。原文五项主文件散列和 payload 散列、参考环境及 grid 已回读，均只是作者声明，未匹配实际 companion 字节。

**CHECK。** `requirements.lock` 文件散列与 python-flint 依赖的 lock-recorded 散列是不同字段，不得合并。静态 replay、重新生成和 renderer 分工必须保持。仅存储一些合法数字、通过 schema 或出现 success 字符串不足以证明包围正确；失败行不得删除。无 ZIP 容器期望散列也不妨碍未来内部身份核对，但当前不能虚构一个。

**OPEN-VALUE。** 契约范围准确，保留 PLAN。没有原包/core/identified verifier 字节，未建立原证软件实现的正确性。

<a id="f1"></a>

## F1 — accepted-proof · THM

**CLAIM。** 接受裸测地线本原 Gram、精确谱、determinant 与正定性。

**HYP。** 保持指定系数映射，裸能量为 $c^*K_{2,N}c$；$N\geq2$。

**DEP-SOURCE。** 实际回读 FTA:5057–5142；本次重新以精确有理系数对直接相乘 $B_N^*K_{2,N}B_N$，对六个 $N$ 核准三对角及 determinant，另有全 $N$ 解析证明。

**PROOF。** 圈上 $|z-r|=|1-rz|$，而 $2(1-r^2)=1$，取消 Poisson 分母后得到 $|z-r^{-1}|^2=3-2\sqrt2\cos\theta$。完整三项列使这条符号计算没有边界项，所以几何 Gram 的对角为 3、邻对角为 $-\sqrt2$。直接代入 sine 向量核出 $3-2\sqrt2\cos(j\pi/N)$；$j=1,\ldots,N-1$ 给完整独立谱，全部严格正。三对角展开给 $D_m=3D_{m-1}-2D_{m-2}$，初值 $1,3$ 决定 $D_m=2^{m+1}-1$。

**CHECK。** $N=2$ 得 $[3]$ 和 determinant 3；继承 Gram 却是 $[13]$。二者都正定并不使它们代表同一范数。

**OPEN-VALUE。** 无缺包前件，本项解析可接收；与实际 $H_N$ 的谱比较仍须 F2。

<a id="f2"></a>

## F2 — accepted-conditional · THM-COND

**CLAIM。** 接受真实负方向排除正合同，以及严格谱区间共同交空排除同坐标比例。

**HYP。** 所用具体 $H_N$ 有严格证明的负方向；或同坐标分支有完整 $(H_N,G_{\rm geo,N})$ 广义谱包围且共同交严格为空。

**DEP-SOURCE。** 实际回读 FTA:5144–5173、7975–7978；依赖 F1、B7/B8。

**PROOF。** $\lambda C^*G_{\rm geo}C$ 在 $\lambda>0,C$ 可逆时正定，所以不可能等于一个有负方向的 $H_N$。同坐标等式 $H_N=\lambda G_{\rm geo}$ 则使所有广义本征值等于同一数，严格区间无公共点足以否证它。反方向不能扩大：任意正定 $H,G$，取 $C=G^{-1/2}H^{1/2}$ 就有 $C^*GC=H$。

**CHECK。** 本次独立反例 $G=I_2,H=\operatorname{diag}(1,4)$ 同坐标不成比例，却由 $C=\operatorname{diag}(1,2)$ 正合同。$N=2$ 本原维数为 1，两个非零标量自动成比例，正标量比例为正；该维数不能用来做比例否证。换用继承 Gram 的谱区间也不足以验同坐标几何谓词。

**OPEN-VALUE。** 条件蕴含正确，原文三个负例和各 $N\geq3$ 比例谓词均未在本次记录满足前件。没有否定所有几何识别或 building 正核。

<a id="f3"></a>

## F3 — retained-plan · PLAN

**CLAIM。** 保留完整十二案 grid 和每案缺项状态；原文目标值是报告台账。

**HYP。** 原文数值表不是本次记录数学输入证书。

**DEP-SOURCE。** 实际回读 FTA:4683–4691、4980–5009；独立逐项读入[证书接入 JSON](../baseline/compression-certificate-intake.json)的 12 个案例及两 bump 状态。

**PROOF。** grid 正是 $\ell=L/8,L/10$ 与 $N=2,3,4,6,8,12$ 的笛卡尔积，共十二案。逐行核对本原维数 $N-1$ 和原文惯性：三个作者报告负例为 $(L/8,8),(L/8,12),(L/10,12)$，其余九例报告正定。当前每案 matrix/midpoint/Weyl/generalized/gap/geometric/static 标志均为 false，接收类型均为 null；两个 bump 均 missing-record，故没有解除任何案例门。

**CHECK。** 缺材料不是“重放拒绝”，也不是原定理被证伪。本次记录缺项判定只覆盖台账声明的有界检索范围，不声称材料在世界上不存在。保留全部十二行避免选择性呈现；历史 SJW Jacobi 证书没有对象匹配，不能进入此表。

**OPEN-VALUE。** 保留 PLAN 与 0/12 接收；打印的最小广义谱区间和 gap 字符串未被独立数值认证。

<a id="f4"></a>

## F4 — accepted-conditional · THM-COND

**CLAIM。** 接受完整可信证据到十二案结论的条件蕴含。

**HYP。** 包及主文件身份匹配；identified verifier 的实际职责和向外球实现可信；每个 bump 的包围来源、全部 budgets、精确恒等式、矩阵重组装、完整严格隔离、广义 solve、逆范数和所需比较谓词均已验证。全部 Weyl 区间避零且计数与目标表一致；同坐标分支还须实际共同交空。

**DEP-SOURCE。** 实际回读 FTA:7923–8017；基础公式分别由本次 W1–W8、B1–B8、F1/F2 审阅。Arb 和 integration 原文只提供背景规范，未替代 FTA 原包。

**PROOF。** bump 来源与 B1/B3/B4/B5 把真实 lag 包入球；W5 精确消极点并确定两个 Gram；向外矩阵运算形成 B7 的实际包围。完整有序谱隔离经 Weyl 外扩给所有符号，得到 full rank、零 radical 和惯性。两个 Gram 的 validated solve 分别给其广义谱，逆范数给继承 gap；F2 只消费真实负方向或确证的几何共同交空谓词。因而逐案结论确由这些实际 HYP 推出，与显示 renderer 无关。

**CHECK。** 原整表接收需要 2/2 bump、12/12 case。一个确证负例可以单独供 D4 使用，但不能伪称整表接收。只 hash 匹配、只 success 标志或只读取漂亮表格都不满足这里的 HYP。重新生成另有 source/config/verifier/payload 身份，不能冒称原 companion 静态复核。

**OPEN-VALUE。** 条件证明接受，实际前件未满足；无新增 THM-CA，真实负方向运输到 D4 的证据门保留。
