---
route: [A.4, A.5, C]
outcome: INDEPENDENT-ADVERSARIAL-REVIEW
formal_record: false
reviewer: user-authorized-independent-subagent
audit_date: 2026-10-10
reviewed_anchors: [W1, W2, W3, W4, W5, W6, W7, W8, W9]
---

# 光滑两位压缩的独立对抗复核

本稿由用户明确授权的新审阅上下文子代理完成，实际回读原证并独立推导承重步骤；这不是外部人类 peer review。审阅判决针对本添加区的局部证明，不是 audit_twenty_seven 正式索引接收。历史 108 项代数自检未被用作本次独立审阅的依据。新增的标准库精确复算及其角色分别见[独立检查程序](../checks/compression-review-algebra.py)与[回执](../baseline/compression-review-algebra-checks.json)：它们不计算任何实际积分或本征值，也不接收任何 FTA 数值案例。

原证为工作区 `work/paper-reading/finite-type-trace-anomalies.tex`，共 8461 行；本次重新读入字节并核 SHA-256 为 `62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff`，与[锚点清单](../baseline/compression-claims.json)一致。逐项行段列在下文及判决 JSON。已读[更正 C01–C08](../corrections.md)、[第五阶段计划](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)及[数值接入台账](../baseline/compression-certificate-intake.json)。后者仍为 12/12 缺 payload、0/2 bump 记录、无实际静态重放；本稿不以 SJW 的另一模型证书补此门。

总裁定为 8 项 `accepted-proof`、1 项 `retained-plan`。各项均限定于声明的 $S=\{2,\infty\}$ 固定正实偶 bump 模型。无穷位、有限位和极点三部分全部核查，原始继承范数与几何能量分别保留。

<a id="w1"></a>

## W1 — accepted-proof · THM

**CLAIM。** 接受[W1](../../../../weil-operator/supplements/smooth-weil-compression.md#w1)的卷积、对合与 $L^2(dx)$ 酉字典。

**HYP。** $f,g\in C_c^\infty(\mathbb R_+^\times)$；源对合含 $x^{-1}$，卷积测度为 $dy/y$，Hilbert 测度为 $dx$。

**DEP-SOURCE。** 实际回读 FTA:3926–3977。独立核读 [CC20 v1 附录 A (145)–(146)](https://arxiv.org/pdf/2006.13771v1)，其 $x^{1/2}$ 共轭和 Mellin/Fourier 符号与本稿相容。

**PROOF。** 令 $x=e^t,y=e^s$，直接把 $e^{t/2}$ 分解成 $e^{s/2}e^{(t-s)/2}$，卷积成为 $\int F(s)G(t-s)ds$。对合则为 $e^{t/2}e^{-t}\overline{f(e^{-t})}=\overline{F(-t)}$。范数换元给 $\int e^t|f(e^t)|^2dt=\int|f(x)|^2dx$；逆式 $f(x)=x^{-1/2}F(\log x)$ 保持测试空间，并使等距像稠密，故确有酉延拓。

**CHECK。** 若误用 $dx/x$ 作为源 Hilbert 测度，右侧会多出权 $x$；因此这里的测度区分是实质条件。酉字典本身不处理 Sonin 最大域。

**OPEN-VALUE。** 无新证明缺口。只接收径向半密度字典；一般半局部最大域桥保持接口状态。

<a id="w2"></a>

## W2 — accepted-proof · THM

**CLAIM。** 接受实际光滑平移族的等距性、Fourier 相位及精确采样。

**HYP。** $0<\ell<L/4$，$L=\log2$；标准正实偶 bump 按 $\|\psi\|_2=1$ 归一化，$\int_Kdk=1$。

**DEP-SOURCE。** 实际回读 FTA:3979–4077，依赖已接收 W1。

**PROOF。** 平坦延拓所有端点导数为零，归一化由 $t=\ell x$ 得到。不同平移支持相距 $L>2\ell$，所以交叉 $L^2$ 项全零。独立展开 $F_c*F_c^*$ 得 $\sum_{m,n}c_m\overline{c_n}\beta(s+(n-m)L)$；在 $s=kL$，非零条件为 $|k+n-m|L\leq2\ell<L$，强制 $m=n+k$，余项全部消失。Fourier 平移因子确为 $e^{-inL\tau}$。

**CHECK。** 采样仅需 $2\ell<L$；后续非零 lag 核的安全距离需要更强 $L-2\ell>L/2$。$k>N$ 时不存在所需索引，两个采样都为零。这里没有用原子近似。

**OPEN-VALUE。** 无新缺口。不把此有限测试族识别为全算子基态或几何 RKHS。

<a id="w3"></a>

## W3 — accepted-proof · THM

**CLAIM。** 接受 $M_{2,N}=-L(K_{2,N}-I)$ 以及零对角。

**HYP。** 保持基本全局加性特征、未重标主值和从 $k=1$ 开始的 prime-power 和。

**DEP-SOURCE。** 实际回读 FTA:4079–4152；独立核读 [CC20 v1 附录 B (148)–(149)](https://arxiv.org/pdf/2006.13771v1)，其中零点侧是两个极点评值减局部分布和，有限位和始于 1。

**PROOF。** 将 W2 采样代入 $L\sum_{k\geq1}r^k(H_c(kL)+H_c(-kL))$，每个 $m\ne n$ 恰出现一次，得到 $Lc^*(K-I)c$。全局型有限位取其负号，遂得所述矩阵；没有 $k=0$ 项，故对角恰为零。

**CHECK。** 同一核 $K$ 的正定性不推出 $-(K-I)$ 正定；必须保留减 $I$ 和前面的负号。若重标加性特征，新增的单位支撑标量需要另列，不能暗藏于本矩阵。

**OPEN-VALUE。** 无新缺口。本结论仅为声明的一个位部分，不能解释成全部素数的 Weil 型。

<a id="w4"></a>

## W4 — accepted-proof · THM

**CLAIM。** 接受完整 Gamma Toeplitz 块及 $1/(2\pi)$ 因子。

**HYP。** $\gamma_\infty(s)=\pi^{-s/2}\Gamma(s/2)$，使用 W2 的 Fourier 规范与实偶 bump。

**DEP-SOURCE。** 实际回读 FTA:4154–4243；独立核读 [CC20 v1 附录 B (151)–(154)](https://arxiv.org/pdf/2006.13771v1)，其 $W_\infty=-W_\mathbb R$ 与 multiplier 一致。增长界另由本次 B2 复核支持。

**PROOF。** 独立微分给 $2\operatorname{Re}(\gamma'/\gamma)(1/2+i\tau)=\operatorname{Re}\Psi(1/4+i\tau/2)-\log\pi$。展开 $|\sum_n c_ne^{-inL\tau}|^2$ 时，$\overline{c_m}c_n$ 的相位是 $e^{i(m-n)L\tau}$，正是矩阵条目。Schwartz 权乘对数增长绝对可积；实偶性使正弦项积分为零，将两侧积分化为 $1/\pi$ 的余弦积分。

**CHECK。** Gamma 分布在本型中取正，不能沿用有限位的符号转换。对角必须使用此完整积分；离原点核在 $k=0$ 的奇性不提供对角替代。极点评值尚在另一项。

**OPEN-VALUE。** 无新缺口；未接收任何打印的对角数值。

<a id="w5"></a>

## W5 — accepted-proof · THM

**CLAIM。** 接受两个 Mellin 矩、极点交叉型、精确本原基、投影和继承 Gram。

**HYP。** $N\geq2$，正实偶 bump 保证 $\mu_+=\mu_->0$；源 degree/codegree 是解析 Mellin 值。

**DEP-SOURCE。** 实际回读 FTA:4245–4403；Mellin 规范独立对照 [CC20 v1 (145)–(148)](https://arxiv.org/pdf/2006.13771v1)。本次新增精确复算对 $N=2,3,4,6,8,12$ 从有理系数对重新组装 $R_{N,0},B_N,P_N,G_N$，未调用历史检查程序。

**PROOF。** $\widehat F(i/2)$ 的权是 $e^{t/2}$，$\widehat F(-i/2)$ 的权是 $e^{-t/2}$，平移产生 $2^{\pm n/2}$。对合在复评值满足 $\widehat{F^*}(z)=\overline{\widehat F(\overline z)}$，故平方卷积的两极点给交叉积 $2\operatorname{Re}(d\overline{d'})$，不是两个模方。$b(z)=\sqrt2(z-\sqrt2)(z-2^{-1/2})$ 在两个节点消失，且 $B_N$ 三角子块对角非零，维数比较证明其像就是两矩核。列内积给 $13,-6\sqrt2,2$。逐项几何和给行 Gram $2^{N+1}-1,N+1,2-2^{-N}$；满行秩随即证明投影式。

**CHECK。** 精确域中的对象是 $R_{N,0},B_N,P_N,G_N$；含 $\mu$ 的 $R_N$ 通过非零标量因子保持同一核，不能把 $\mu$ 冒称 $\mathbb Q(\sqrt2)$ 数。$u^*G_Nu=\|B_Nu\|^2$，以 $\|u\|^2$ 代替会改变本征值和 gap。最小情形 $N=2$ 只有一列，$G_2=[13]$。

**OPEN-VALUE。** 无新缺口。解析 degree/codegree 与 determinant degree 仍为不同函数；没有几何识别。

<a id="w6"></a>

## W6 — accepted-proof · THM

**CLAIM。** 接受 $M_N=T_{\infty,N}-L(K-I)+R_N^*J_0R_N$ 及精确本原消极点。

**HYP。** W2–W5 的同一模型、同一系数映射；$N\geq2$。

**DEP-SOURCE。** 实际回读 FTA:4405–4458，依赖本次接受的 W3–W5。

**PROOF。** 把已独立核出的三个二次型相加，得到未限制的完整矩阵。再用 $R_NB_N=0$，两边夹乘得到 $B_N^*R_N^*J_0R_NB_N=0$，没有极点近似误差。由 W2 等距性和 W5 继承 Gram，实际有限 $L^2$ Rayleigh 商为 $u^*H_Nu/u^*G_Nu$。

**CHECK。** 未限制前删除极点是错误操作。极点项虽为记账的一部分，却不是无穷位局部分布；其条目随 lag 指数增长，不能混入下面的有界符号。普通 $H_N$ 本征值也不能改名为继承谱。

**OPEN-VALUE。** 无新缺口。“完整”只指该两位模型的三部分；其余位和全算子实现保持未决。

<a id="w7"></a>

## W7 — accepted-proof · THM

**CLAIM。** 接受周期化系数、正滤波及无有限边界残项。

**HYP。** 实偶 bump、圈系数 $\widehat g(k)=(2\pi)^{-1}\int g(\theta)e^{-ik\theta}d\theta$，三项列完整支撑于较大的 $N+1$ 块。

**DEP-SOURCE。** 实际回读 FTA:4460–4548；独立核读 [DLMF 5.15.1](https://dlmf.nist.gov/5.15.E1) 的 trigamma 级数，由局部正常收敛逐次微分获得所用 polygamma 界。

**PROOF。** 对 $q\geq1$，$|n+1/4+i\tau/2|\geq n+1/4$，所以第 $q$ 导数的绝对级数受 $q!\sum(n+1/4)^{-q-1}$ 控制；配合 B2 零阶界，$|\widehat\psi|^2m_\infty$ 的所有导数快速下降，允许逐阶周期化。展开圈系数并令 $\tau=(\theta+2\pi j)/L$，$d\theta=Ld\tau$ 抵消 $1/L$；$e^{-ik\theta}=e^{-ikL\tau}$ 因整数 $k,j$ 成立。故 $A_{mn}=\widehat g(n-m)$。逐项乘列时，所有索引 $i+a,j+d$ 均在 $0,\ldots,N$ 内，得到 $\sum b_ab_d\widehat g(j-i+d-a)=\widehat{q_bg}(j-i)$，不存在块外项。

**CHECK。** $q_b=(3-2\sqrt2\cos\theta)^2\geq(3-2\sqrt2)^2>0$，从而两符号的正、负、零集合精确相同。这个证明不是同尺寸有限 Toeplitz 乘积可随意交换的断言；三项完整列与较大块尺寸是关键。

**OPEN-VALUE。** 无新缺口。极点不进入圈符号；本项不给符号的点值正负。

<a id="w8"></a>

## W8 — accepted-proof · THM

**CLAIM。** 接受非零 lag 的严格负性、指数矩级数和三个尾界。

**HYP。** 正实偶 bump；$k\geq1$，$Q,K_0\geq0$ 为整数，$0<\ell<L/4$。

**DEP-SOURCE。** 实际回读 FTA:4550–4666；独立核读 [DLMF 5.9.16](https://dlmf.nist.gov/5.9.E16)，其积分在正实部下适用。

**PROOF。** 独立审计逆 Fourier 的常数：$\cos(\tau t/2)$ 给两个各带 $1/2$ 的点质量，而 $\delta(s-t/2)$ 换元再给因子 2，故离原点核恰为 $-e^{-|s|/2}/(1-e^{-2|s|})$，无额外 2 或 $2\pi$。可先截断 digamma 积分，再对支撑离原点的光滑测试取极限；这里的测试支撑距离至少 $L-2\ell>L/2$。卷积在 $-kL$ 的值由实偶性移到 $kL$。展开正几何级数，Tonelli 和 $\int\beta(u)e^{\alpha u}du=\mathcal M_\psi(\alpha)\mathcal M_\psi(-\alpha)$ 给级数；$\beta\geq0$ 且附近严格正，故每个非零 lag 严格负。用指数矩界后，漏项首指数确为 $\alpha_{Q+1}=2Q+5/2$。再以分母随 $k$ 增大和 $r=e^{-L/2}$ 求和，得到原稿的双边 Fourier lag 尾。

**CHECK。** 固定实 bump 使乘积无须共轭；复 bump 不能直接沿用正项 Tonelli。零 lag 不满足离原点支撑条件，仍必须回到 W4 完整积分。$K_0=0$ 也有效，因为分母中的 $L-2\ell>0$。

**OPEN-VALUE。** 无新缺口。本项解析地证明符号非零，足以支持 C08/D2；负 Fourier 系数仍不能证明函数有负点，也不能替代 D4 的真实有限负方向。

<a id="w9"></a>

## W9 — retained-plan · PLAN

**CLAIM。** 保留[W9](../../../../weil-operator/supplements/smooth-weil-compression.md#w9)为接口规格，不提升为新的算子实现定理。

**HYP。** 仅消费已证明的有限模型与冻结最近邻；具体谱表仍须对应的 FTA payload。

**DEP-SOURCE。** 实际回读 FTA:4669–4672、4954–4969、5057–5173；冻结邻接状态按[台账](../comparison-ledger.md)使用，未改 audit_twenty_seven 或 GitHub。

**PROOF。** $G_N=B_N^*B_N$ 描述来自等距平移族的实际范数，$G_{\rm geo,N}=B_N^*K_{2,N}B_N$ 描述另一系数映射的能量；二者不相等，故不能交换广义谱结果。可逆合同保留惯性而不保留普通本征值，故 W7 的 Toeplitz 计数接口可用，继承谱值则须经 Gram 还原。

**CHECK。** $N=2$ 时 $G_2=13$、$G_{\rm geo,2}=3$ 已显出两种范数的差别。正例同坐标比例失败不排除任意正合同；负例亦须先取得真正负方向。固定 GH IT06 和 SJW 证书均不是此十二案的字节证据。

**OPEN-VALUE。** 保持 `UNVER-C-PROLATE-REALIZATION OPEN`、`CM22-GAP-TRUNC OPEN`、`A-STAR-SIMPLE-INF OPEN` 等接口；无完整 Weil/RH 结论。接口范围准确，故保留 PLAN。
