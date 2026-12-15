---
outcome: INDEPENDENT-ADVERSARIAL-REVIEW
formal_record: false
reviewer: independent-subagent-jacobi-domains
draft: jacobi-asymptotic-gates.md
reviewed_anchors: [A1, A2, A3, A4, A5, A6, A7, A8, A9]
---

# Jacobi 渐近门：独立对抗复核

本复核由新上下文中的独立子代理完成，与原稿撰写者分离；它不是外部人类 peer review。审阅对象为 [jacobi-asymptotic-gates.md](../../../../spectral-results/realizations/jacobi-asymptotic-gates.md)。已实际回读每一锚点承重的 D/E/F 源码、CCMq24 的一次/二次系数证明，并分别重查代数、极限量词和实际解构造。既有原证转写、历史自检及来源散列不充当数学正确性的证据。

来源见 [source-record.md](../source-record.md)、[来源清单](../baseline/source-inventory.json)、[外部输入](../baseline/external-inputs.json) 和 [锚点清单](../baseline/extraction-claims.json)。D/E/F 散列重新核对通过；外部缓存 <code>work/stage-extraction/external/ccmq24-pqfile1.tex</code> 的散列与冻结外部输入相同。已按 [corrections.md](../corrections.md) C01–C03 的覆盖范围审读。

裁定为 6 项 <code>accepted-proof / THM</code>、3 项 <code>accepted-conditional / THM-COND</code>。A8 只在声明的非临界实际余项门下成立；A9 的临界段仅接收形式诊断与余项门的反蕴含，不接收临界实际解或分类。没有接收实际 Euler 链满足这些门的断言。

<a id="a1"></a>

## A1

**CLAIM。** 接收首一范数比的统一界及 coboundary 恒等式，**THM**。

**HYP。** 两测度正、所需矩存在，且同一规范下 $c\le d\mu_S/d\mu_\infty\le C$，$c>0$。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/D_prompt01_asymptotic_truth_gate.tex:111–223</code> 的相对 Gram、归一化和变分证明。

**PROOF。** 对每个次数 $n$ 的首一多项式逐个使用测度界。下界取极小值，上界用参考测度的最小者作试探，得到 $ch_n^\infty\le h_n^S\le Ch_n^\infty$。再由同一首一递推的 $a_n^2=h_{n+1}^S/h_n^S$ 得 $(a_n/b_n)^2=\eta_{n+1}/\eta_n$。此处没有对粗行列式上、下界相除。

**CHECK。** 有界 $g_n=\log\eta_n$ 并不使 $g_{n+1}-g_n$ 趋零；取 $g_n=c(-1)^n$ 即能诊断这个错误推论。概率化改变常数，仍须同时转换两测度。

**OPEN-VALUE。** 接收统一比较和精确望远镜约束；不接收逐点比率收敛或任何强展开的存在性。

<a id="a2"></a>

## A2

**CLAIM。** 接收“若极限/展开存在”的斜率、常数及宇称约束，**THM**。

**HYP。** A1，加上各小结明确写出的极限或余项假设；不是仅假设有界范数比。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/D_prompt01_asymptotic_truth_gate.tex:224–330</code>。

**PROOF。** 极限存在时，$\sum_{n<N}\log(a_n/b_n)$ 有界，而其 Cesàro 均值等于极限的对数，故极限只能为 1。常数项展开给出 $(\alpha-3/4)/n$ 的固定符号谐和项，不能由 $O(n^{-2})$ 抵消。令 $\alpha=3/4$ 后，差分是可和的 $2(\beta+1/32)n^{-2}+o(n^{-2})$；其尾和给出原稿的 $g_\infty-g_n$，但不限制 $\beta$。

在同一宇称相邻块的有界望远镜和上核查 $L_0L_1=1$、$\alpha_0+\alpha_1=3/2$。平方根调制的对数为 $A_\varepsilon n^{-1/2}+(B_\varepsilon-A_\varepsilon^2/2)n^{-1}$ 加可和剩项；先消去平方根发散，再消去谐和发散，得到 $A_0+A_1=0$、$B_0+B_1=A_0^2$。相邻索引的偏移仅产生可和的 $O(n^{-3/2})$。

**CHECK。** 特别检查二次对数补偿的 $1/2$ 因子和尾和符号。若去掉 $O(n^{-1-\delta})$ 门，不能保持逐阶消去理由。

**OPEN-VALUE。** 条件约束可引用；固定有限 Euler 权的实际展开仍未证。

<a id="a3"></a>

## A3

**CLAIM。** 接收允许平方根调制与线性块漂移的抽象反模型，**THM**。

**HYP。** 反模型按原稿明确定义正 Jacobi 系数，$c$ 固定；不假设它来自 Euler 测度。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/E_prompt02_block_asymptotics.tex:414–510</code>，尤其 475–502 的逐阶展开。

**PROOF。** 从 $g_{j+1}-g_j=2c(-1)^jh_j$ 精确核对 coboundary 和首一范数比。$h_j$ 有界且趋零，故 $a_j\asymp j+1$，Carleman 和发散。正系数、零对角的 Favard 测度及 Carleman 确定性适用。

独立核需要核查的二次项：$b_m^2h_m^2+b_{m-1}^2h_{m-1}^2=2m+O(1)$，在 $e^{\pm2ch}$ 中乘系数 $2c^2$，留下 $4c^2m$。线性项为 $3cs\sqrt m$；三次项的两个主项相消，四次项只贡献常数。非对角乘积的指数是 $cs(h_m-h_{m+1})=cs/(2m^{3/2})+O(m^{-5/2})$，仅留下平方根项，不留下线性漂移。因此按 $n$ 的漂移确为 $\delta=8c^2$，$\theta=\rho-c^2$。

**CHECK。** 原稿明确没有证明反模型测度与 $\mu_\infty$ 双侧可比。它满足有界范数比及 Carleman 这组结构后果，不能被当作 A1 全部测度前件下的反例，更不能被当作实际 Euler 链反例。

**OPEN-VALUE。** 接收对“结构后果足以排除漂移”的否证；实际链的漂移存在性和值不在本项。

<a id="a4"></a>

## A4

**CLAIM。** 接收形式一次系数及有共同可微/全纯余项控制的展开否证，**THM**。

**HYP。** 形式 $q=p^{-1}$ 系列；否证部分额外要求共同 $C^1$ 实现及 $R_n'(0)=o(\sqrt n)$，或足以由 Cauchy 估计得到该导数门的共同复圆盘控制。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/D_prompt01_asymptotic_truth_gate.tex:331–446</code>。外部实际回读 <code>CCMq24-v1:pqfile1.tex:905–924,956–1015,1508–1542</code>：从行列式导数迹、参考多项式在 $\pm i/2$ 的值到 $\mu_{n,1}$，并核对 Jacobi 比率及 $\alpha_n$ 的移位关系。

**PROOF。** 三个行列式的对数一次系数给 $2\sqrt2(\alpha_{n+1}-\alpha_n)$，正形式平方根导数再除以 2。利用 $(n+1)\alpha_{n+1}=-(n+1/2)\alpha_n$ 独立重得原稿精确式。中心二项系数首个 Stirling 修正为 $-1/(8n)$；与 $b_n$ 及 $(4n+3)/(2n+2)$ 相乘后总修正为 $3/(8n)$，符号是 $(-1)^{n+1}$。

对被否证的展开求导、先除以 $n$ 得 $\kappa'(0)=0$，再除以 $\sqrt n$：其余固定参数导数及受控余项趋零，而真实一次系数的两个宇称极限相反且非零，矛盾。

**CHECK。** 独立检查 $q e^{-n^4q^2}$ 的最大值在 $|q|=1/(\sqrt2 n^2)$，乘 $\sqrt n$ 后是 $O(n^{-3/2})$，而原点导数仍是 $\sqrt n$。因此实轴上的一致 $C^0$ 小余项也不能代替导数门。C01 的“非固定频率”更正已保留。

**OPEN-VALUE。** 接收形式系数与受控共同邻域否证；不否证每个固定非零 $q$ 的展开，不改变实际 $\sigma$ 响应结论。

<a id="a5"></a>

## A5

**CLAIM。** 接收先取 $[q^2]$、再取指标极限的三条块结论，**THM**。

**HYP。** A4 的通用形式系列；所有操作均是固定有限阶形式系数操作。没有固定非零 $q$ 渐近前件。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/E_prompt02_block_asymptotics.tex:541–647</code>。外部回读 <code>CCMq24-v1:pqfile1.tex:1435–1448,1472–1478,1543–1731</code> 中的二阶行列式比率、相邻 $a_j^2$ 差、有限交替和及 hypergeometric 重写。

**PROOF。** 由 Beta 积分重得 $Y_j=\mathbb E(2-X)^{-1}$。余项为 $X^3/(8(2-X))$，在 $0\le X\le1$ 上受 $X^3/8$ 控制，故三阶矩确实给 $O(j^{-3})$。前两矩给 $Y_j=1/2+1/(8j)-1/(32j^2)+O(j^{-3})$。括号的线性主项为 $16j$，再乘 $\alpha_j^2\sim1/(\pi j)$，得差分极限 $16/\pi$。

独立检查平方根乘积：$[q^2](../README.md))=(M_m+M_{m+1})/2-(L_m-L_{m+1})^2/8$。两项同为 $16/(\pi m)$，所以抵消到 $o(1/m)$；对角二次和给 $64/\pi$。形式商的两个一次归一化项均为 $O(n^{-3/2})$，交叉项为 $O(n^{-3})$，因此归一化对角项留下 $-16/\pi$。$z$ 只乘有界的仿射项，紧集一致性成立。

**CHECK。** 用 $\mathbb Q(\sqrt2)$ 精确分数，从各宇称 leading rank-one 行列式的 $q,q^2$ 系数重新算出 $y_j-y_{j-1}$，在 $j=0,\ldots,20$ 的 21 个等式上与有限和表示的 $Y_j$ 完全相等。人工形式代数诊断不认证实际 Jacobi 数值。没有交换系数提取、无穷级数求和及指标极限。

重跑入口和有限回执分别见 [精确代数检查](../checks/jacobi-review-algebra.py) 与 [Jacobi 代数回执](../baseline/jacobi-review-algebra-checks.json)；其中 A5 为 21 项，另 23 项是 M3 的人工 Gram 检查。

**OPEN-VALUE。** 可引用迭代系数极限；不能把 $64/\pi$ 或 $-16/\pi$ 当作实际固定 $q$ 的漂移。

<a id="a6"></a>

## A6

**CLAIM。** 接收给定加权分解到 $P,Q$ 的余项传播，**THM-COND**。

**HYP。** 正非对角规范，以及原稿列出的 $A,B$ 分解和 $\sum n^{-3/2}(|R_A|+|R_B|)<\infty$。系数指该分解的正规形，不自动是逐点 Poincaré 不变量。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/E_prompt02_block_asymptotics.tex:149–247</code>，并按 C02 审读。

**PROOF。** 可和性给 $R_A=o(n^{3/2})$，故 $A_n/(4n^2)\to1$，可在尾部反演。独立由 $A_{n-1}-A_n$ 与倒数展开检查 $P$ 的 $n^{-2}$ 系数 $1+a_1/4$ 及 $n^{-5/2}$ 系数 $3a_{1/2}/8$。$Q$ 的常数层由分子常数、分母常数及两个线性系数交叉项组成，恰是所列 $q_2(z)$。

保留实际残差后，传播项受 $(|R_A(n-1)|+|R_A(n)|+|R_B(n)|)/n^2$ 以及较小因子的同类项控制。移位不改变 $n^{-3/2}$ 可和性；二次反演误差可用 $R_A/n^2=o(1)$ 乘同一可和主界吸收。因此乘 $\sqrt n$ 后可和，不需另假设实际余项的差分可和。

**CHECK。** 将任意常数从 $R_A$ 移入 $a_0$ 会改变显示 $q_2$，同时保留实际 $A$ 与全部 HYP。原稿已指出规范自由；若要逐点常数系数，须另有相应 $o(1)$ 余项。这不是本次暗加的 HYP。

**OPEN-VALUE。** 接收条件传播及规范自由；不能在临界 Euler 指数中无条件使用分解依赖的 $q_2$。

<a id="a7"></a>

## A7

**CLAIM。** 接收真实线性块漂移的非负性及非临界参数公式，**THM-COND**。

**HYP。** A1 且两个宇称的 $\alpha_\varepsilon,\delta_\varepsilon$ 有限极限存在。接入 A8 还需最后明确列出的块分解、逐点 $o(n)$ 及加权门。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/E_prompt02_block_asymptotics.tex:325–413</code> 和 <code>SJW:paper/appendices/F_prompt03_weyl_and_boundary.tex:62–241</code>。

**PROOF。** 若 $\alpha_\varepsilon\ne0$，块对数最终具有固定符号的谐和主项，其部分和发散，违反块望远镜界。两个宇称都得 $\alpha=0$ 后，相邻反宇称乘积才给 $XY=1+o(1/n)$；不能只用当前宇称。

独立用加权 AM–GM 重得下界 $2\sqrt{uv}(\sqrt{XY}-1)-(\sqrt u-\sqrt v)^2$。第一项为 $o(n)$，第二项为 $O(1)$；漂移极限存在时推出 $\delta_\varepsilon\ge0$。代入 $a_1=5+4\varepsilon$、$b_1=8\rho-2-8\varepsilon-\delta$，得到 $Q$ 的 $1/n$ 系数 $2+2\rho-\delta/4=2+2\theta$，$\theta=\rho-\delta/8$。平方根层给 $\sigma=\xi/2-\chi/4$。

**CHECK。** 没有预设两个 $\delta_\varepsilon$ 相同。A5 的形式极限不满足真实极限 HYP；A1 的比较也不能提供它们。

**OPEN-VALUE。** 接收完整前件下的漂移限制与递推门；固定有限位链是否满足前件继续开放。

<a id="a8"></a>

## A8

**CLAIM。** 接收非临界实际基本解及 LC/LP，**THM-COND**。审阅已到实际构造、尾误差及恢复原坐标，超出只核模型代入的层级。

**HYP。** 声明的正 Jacobi 半线块，$P_n=1-2/n+\pi_n$、$Q_n=-2+(2+2\theta)/n+\sigma/n^{3/2}+\zeta_n(z)$，实 $\theta,\sigma$、$\theta\ne0$，以及每个所用谱参数紧集上的 $\sqrt n$ 加权绝对可和余项。参数固定。Weyl 分类使用非实谱参数和规则左端。

**DEP-SOURCE。** 完整回读 <code>SJW:paper/appendices/F_prompt03_weyl_and_boundary.tex:242–455</code>，并与 62–241 的归一化及 HYP 对照；457–534 的临界诊断另核。实际有限位门来自 A7，尚未验证。

**PROOF：模型。** 重算两侧比率至 $n^{-3/2}$。乘 $P_n=1-2/n+\cdots$ 时，后比率的 $-\gamma/(2\sqrt n)$ 与 $-2/n$ 产生 $+\gamma/n^{3/2}$；这个交叉项是得到 $\gamma d+3\gamma/4+\sigma$ 的关键。于是 $\gamma_\pm^2=-8\theta$、$d_\pm=-3/4-\sigma/\gamma_\pm$，残差降为 $O(n^{-2})$ 加实际余项。

**PROOF：振荡。** $\theta>0$ 时两模型列模同为 $n^{-3/4}$。独立核 $\det\Phi_n=\gamma_+n^{-2}(1+O(n^{-1/2}))$，故逆框架的损失是 $n^{5/4}$；残差乘模型列再乘该逆，恰给 $n^{-3/2}+\sqrt n(|\pi_n|+\sup_K|\zeta_n|)$。因此共轭误差在 $\ell^1$。

尾积顺序已核：$H_n=H_{n+1}(I+C_n)$，令 $X_n=\Phi_nH_n^{-1}$，即有 $T_nX_n=X_{n+1}$。取尾部总误差小于 $1/2$ 后，因子和尾积均可逆，且 $\|H_n-I\|\le \exp(\sum_{j\ge n}\|C_j\|)-1$。两模型第一分量模相同，矩阵 $o(1)$ 混合仍给每列第一分量的相对 $o(1)$；没有把矩阵绝对误差误当相对误差。

**PROOF：双曲。** $\theta<0$ 时直接核局部根

$$
\lambda_n^\pm=1+\frac{\gamma_\pm}{2\sqrt n}
+\frac{-1-\theta-\sigma/\gamma_\pm}{n}+O(n^{-3/2}).
$$

用第一行均为 1、第二行 $1/\lambda_n^\pm$ 的框架，独立计算

$$
S_{n+1}^{-1}S_n
=I+\frac1{4n}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}+O(n^{-3/2}).
$$

对角 $1/(4n)$ 正好将根的幂次修正为 $d_\pm$。非对角 $O(1/n)$ 以谱隙 $O(n^{-1/2})$ 消去，近恒等变换为 $O(n^{-1/2})$。二次误差中恒等主项相消，留下 $O(n^{-3/2})$；实际误差只放大 $O(\sqrt n)$，无需实际系数差分。因此约化 $R_n$ 绝对可和。

独立展开原稿略写的相对 Volterra 构造。令 $p_j(n+1)=d_n^jp_j(n)$，将某模式的解写为 $w_n=p_j(n)y_n$。自己的通道用

$$
(y_n)_j=1-\sum_{k=n}^{\infty}\bigl(R_k y_k/d_k^j\bigr)_j.
$$

另一通道比率若小于 1，用起点为 0 的前向 Green 和；若大于 1，用无穷端为 0 的后向逆比率 Green 和。累计比率受 $C e^{-c(\sqrt n-\sqrt m)}$ 控制，两个 Green 核均有统一上界。尾部 $\ell^1$ 范数足够小时，该映射在有界相对误差序列上收缩。自己的尾和趋零；前向通道由固定起点核衰减和可和尾趋零，后向通道由尾和趋零。故 $y_n=e_j+o_K(1)$，每个模式都有实际解，包含指数衰减支的相对误差控制。恢复近恒等框架后第一分量仍为 $p_j(n)(1+o_K(1))$。

最后 $\log d_n^j=\gamma_j/(2\sqrt n)+d_j/n+O(n^{-3/2})$，求和给 $p_j(n)=c_j e^{\gamma_j\sqrt n}n^{d_j}(1+o(1))$，非零常数可吸收。两指数不同保证独立。一致性来自每步的 $\sup_K$ 可和尾，不依赖未取得的外部差分定理。

**CHECK。** 振荡两支平方模为 $n^{-3/2}(1+o(1))$，均在 $\ell^2$；双曲一支增长、一支衰减，恰一维尾部 $\ell^2$。结合正 Jacobi 的 Weyl 二择一和规则左端，分别为 LC 亏指数 $(1,1)$、LP 亏指数 $(0,0)$。没有把两个自由尾解当作两个满足左端条件的亏向量。常数及起点不能对 $\theta\to0$ 保持本次一致性。

**OPEN-VALUE。** 条件定理的实际构造可接收；真实有限位 HYP、临界参数、其他算子及完整指定实现不在此接收范围。

<a id="a9"></a>

## A9

**CLAIM。** 接收纯无穷位、固定正参数实际解的紧集一致 $O_K(n^{-1/2})$ 相对误差，**THM（限定）**。临界段保持诊断范围。

**HYP。** $a_n=b_n$、固定 $\lambda>0$，固定 $K\Subset\mathbb C\setminus\mathbb R$。没有 $\lambda\downarrow0$ 一致性。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/F_prompt03_weyl_and_boundary.tex:584–620,242–322,457–534</code>，以及 A8 的实际构造。Naboko–Solomyak 的未核输入不承担裁定。

**PROOF。** 精确阿基米德块给 $\delta=\xi=\chi=0$、$\theta=\rho$、$\sigma=0$ 及 $\pi_n,\zeta_n=O_K(n^{-2})$。于是 A8 的共轭误差是 $O_K(n^{-3/2})$。独立用积分比较 $\sum_{j\ge n}j^{-3/2}\le C n^{-1/2}$，结合尾积估计，得到 $H_n^{-1}-I=O_K(n^{-1/2})$。两个第一分量模相同，故每支解具有所列相对阶，而不是只有整个框架的绝对界。频率 $\sqrt{8\rho}=4\sqrt\pi\lambda$ 与原稿一致。

**CHECK。** 重算临界形式平衡：$\sigma\ne0$ 给 $\Gamma^2=-16\sigma$、幂次 $-5/8$；$\sigma=0$ 时 Euler 层给 $d(d+1)+p_2+q_2=0$。稀疏误差在 $n_k=k^8$ 或 $k^4$ 上分别使较强权和发散而 $\sqrt n$ 权和收敛。它们只否定“现有余项门蕴含所列更强门”，不证明这些权重是所有可能方法的必要条件，也不是实际 Euler 链的分类反例。

**OPEN-VALUE。** 接收固定参数实际差分误差的局部增量。临界实际解、有限位渐近、$\lambda\to0$ 常数和原截断完整误差仍暂缓；不结清基线完整 WKB 门。
