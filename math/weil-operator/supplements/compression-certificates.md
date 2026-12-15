---
route: [A.4, A.5, C]
outcome: PROOF-EXTRACTION-WITH-CERTIFICATE-HOLD
formal_record: false
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
stage: full-compression-and-certificate-intake
modules: [T-BUDGET, T-FINITE]
audit_state: historical-stage-note-see-accepted-content
certificate_state: missing-companion-payload
---

> 2026-10-25 整理说明：顶部阶段字段属于历史提取时点。后续准入裁定及更正见 [accepted-content.md](../../sources/audits/semilocal-extracts/accepted-content.md) 与 [corrections.md](../../sources/audits/semilocal-extracts/corrections.md)。2026-10-10 的新上下文代理审查并非本次记录新增复核。B7–B8/F2/F4/D4 等保留原条件；两固定 bump 的严格负方向缺少原证书 payload，不能因此称其负密度已证。

# 完整压缩的解析预算、严格谱验收与十二案例接入

> B1–B6 与 F1 给解析证明；B7–B8、F2/F4 给带实际证据前件的条件证明；B9/F3 是接入规格与原文报告台账。没有实际 companion 字节，本稿不登记任何 THM-CA，也不宣称静态重放成功。独立接收待第五阶段。

**DEP / 去重。** 完整模型只从[压缩稿 W1–W8](smooth-weil-compression.md#w1)进入，记 $L,r,\ell,\psi,B_N,H_N,G_N$ 如该稿。冻结 `A-WINDOW-CERTIFIED THM-CA` 的 $1<\lambda^2\leq4.5$ 是另一对象；其证书及 SJW Jacobi 证书都不能补充本稿 payload。固定 GH IT06 的 primitive 比较规格不含本案例表。来源范围为 FTA:4693–5174、7399–8019；逐项见[锚点清单](../../sources/audits/semilocal-extracts/baseline/compression-claims.json)。

<a id="b1"></a>

## B1 — CLAIM · THM：端点替换、归一化及指数矩尾

**HYP。** $j>0$，$q\geq0$ 为整数，$Y\geq0$，$C_\ell=(\ell I_0)^{-1/2}$。$I_{j,q}=\int_{-1}^1x^{2q}e^{-j/(1-x^2)}dx$。

**DEP / SOURCE。** FTA:4712–4750、7411–7466；W2。

**PROOF。** 以 $x=\tanh y$ 得

$$
I_{j,q}=\int_\mathbb R\tanh(y)^{2q}e^{-j\cosh^2y}\operatorname{sech}^2y\,dy.
$$

对 $|y|\geq Y$，$|\tanh y|^{2q}\leq1$、$\operatorname{sech}^2y\leq4e^{-2|y|}$、$\cosh^2y\geq e^{2|y|}/4$。两尾积分因此不超过

$$
\mathcal E_{j,Y}=4e^{-2Y}\exp(-je^{2Y}/4).
$$

特别 $I_0=I_{2,0}>0$，$\|\psi\|_1=C_\ell\ell I_{1,0}$，$m_{2q}=\int t^{2q}\psi(t)dt=C_\ell\ell^{2q+1}I_{1,q}$。指数矩化为

$$
\mathcal M_\psi(\alpha)=C_\ell\ell\int_\mathbb R e^{\alpha\ell\tanh y}e^{-\cosh^2y}\operatorname{sech}^2y\,dy,
$$

其 $|y|>Y$ 的绝对尾不超过 $4C_\ell\ell e^{|\alpha|\ell}e^{-2Y}\exp(-e^{2Y}/4)$。取 $\alpha=\pm1/2$ 给极点矩。

**CHECK。** $\eta$ 的零延拓在 $\pm1$ 非解析；不可用跨端点全纯求积。变换后的有限区间被积函数在避开 $\tanh/\operatorname{sech}$ 极点的复邻域解析，例如 $|\operatorname{Im}y|<1/2$。球归一化须先证明 $\boldsymbol I_0$ 的下端为正，所有平方根/除法向外包围。

**OPEN / VALUE。** 解析正性 $\mu>0$ 已由 W5 成立；特定窄的数值球尚待真实求积证据。

<a id="b2"></a>

## B2 — CLAIM · THM：统一 multiplier 界及全纯积分表达

**HYP。** 实 $\tau$，$m_\infty$ 如 W4。

**DEP / SOURCE。** FTA:4799–4815、7468–7531；[DLMF 5.9.16](https://dlmf.nist.gov/5.9.E16) 与 [5.15.5](https://dlmf.nist.gov/5.15.E5)。

**PROOF。** 令 $z_\tau=1/4+i\tau/2$，$a=|z_\tau|$。digamma 递推与积分给

$$
\Psi(z_\tau)=\Psi(z_\tau+1)-1/z_\tau,\qquad
\Psi(z_\tau+1)+\gamma=\int_0^\infty\frac{1-e^{-z_\tau u}}{e^u-1}du.
$$

分子绝对值不超过 $\min(2,au)$；在 $u=1/a$ 分段，用 $u/(e^u-1)\leq1$，得积分绝对值至多 $1-2\log(1-e^{-1/a})\leq1+2\log(1+a)$。$a\geq1/4$、$1+a\leq(5/4)(1+|\tau|)$、$\gamma<1$、$\log\pi<2$ 给

$$
|m_\infty(\tau)|\leq13+2\log(1+|\tau|).
$$

定义

$$
\mathfrak m(z)=\tfrac12[\Psi(1/4+iz/2)+\Psi(1/4-iz/2)]-\log\pi.
$$

在 $|\operatorname{Im}z|<1/2$ 两个 digamma 参数实部都为正，故全纯；实轴上两项互为共轭，$\mathfrak m(\tau)=m_\infty(\tau)$。

**CHECK。** 常数 13 是解析上界，不是原文的数值预算。对角全纯求积用 $\mathfrak m$；$\operatorname{Re}\Psi$ 本身不是复变量全纯函数。整块复邻域都须留在该开条带内。

**OPEN / VALUE。** 此界有效至 $\tau=0$，供 Taylor 和频率尾完整记账。

<a id="b3"></a>

## B3 — CLAIM · THM：非零 lag 的有符号包围

**HYP。** W8，$k\geq1$，$Q_{\rm off}\geq0$ 为整数；$\boldsymbol S_{k,Q}$ 是有限正项和的实际向外包围。

**DEP / SOURCE。** FTA:4752–4779；[W8](smooth-weil-compression.md#w8) 承载级数与尾证明，B1 承载每个指数矩的尾。

**PROOF。** 置 $\alpha_j=2j+1/2$ 和 $S_{k,Q}=\sum_{j=0}^Qe^{-\alpha_jkL}\mathcal M_\psi(\alpha_j)\mathcal M_\psi(-\alpha_j)$。W8 证明遗漏项为非负且不超过 $\mathcal R_{k,Q}$，因此

$$
a_k^\infty\in-\boldsymbol S_{k,Q}+[-\mathcal R_{k,Q},0],\qquad
\mathcal R_{k,Q}=\|\psi\|_1^2\frac{e^{-(2Q+5/2)(kL-2\ell)}}{1-e^{-2(kL-2\ell)}}.
$$

实际评估还须包围 $L,\ell,C_\ell$、每项指数及矩；若尾上界有球，采用其向上端点。

**CHECK。** 尾可以单侧扩展，不能把剩余设置为零。$Q_{\rm off}=80$ 意味保留 $j=0,\ldots,80$ 共 81 项。素数块的 $-Lr^k$ 另行组装；本式不承担对角。

**OPEN / VALUE。** 解析 signed remainder 已证明；实际 $\boldsymbol S$ 缺失时未取得数值包围。

<a id="b4"></a>

## B4 — CLAIM · THM：频率尾、导数范数及其计算门

**HYP。** $T\geq1$，整数 $d\geq1$，$D_d=\|\psi^{(d)}\|_1$。

**DEP / SOURCE。** FTA:4829–4841、7533–7591；W2、B2。

**PROOF。** 所有支持端点导数为零，$d$ 次分部积分给 $|\widehat\psi(\tau)|\leq D_d|\tau|^{-d}$。B2、偶性和 $\log(1+\tau)\leq\log2+\log\tau$ 给

$$
\frac1{2\pi}\int_{|\tau|>T}|\widehat\psi(\tau)|^2|m_\infty(\tau)|d\tau
\leq E_{\rm freq}(T,d)
=\frac{D_d^2}{\pi}T^{1-2d}\left[\frac{13+2\log2+2\log T}{2d-1}+\frac2{(2d-1)^2}\right].
$$

这是分别积分 $\tau^{-2d}$ 和 $\tau^{-2d}\log\tau$ 的结果；$d=4$ 为 $T^{-7}$。缩放给 $D_d=C_\ell\ell^{1-d}\int_{-1}^1|\eta^{(d)}(x)|dx$。

**CHECK。** 实际证书必须给 $D_4$ 的严格上界及来源。绝对值在导数零点处可能不解析，不能直接假定 $|\eta^{(4)}|$ 是全纯求积被积函数。可在精确隔离符号的区间分段，或以解析正 majorant 求积后加尾。一个可审查的粗上界路径是令

$$
P_0=1,\qquad P_{d+1}=(1-x^2)^2P_d'+[4dx(1-x^2)-2x]P_d,
\quad \eta^{(d)}=\eta\,P_d/(1-x^2)^{2d}.
$$

若 $A_4$ 为 $P_4$ 系数绝对值之和，$|P_4(x)|\leq A_4$，则导数积分不超过 $A_4\int_{-1}^1e^{-1/(1-x^2)}(1-x^2)^{-8}dx$。此正 majorant 经 B1 换元为 $A_4e^{-\cosh^2y}\cosh^{16}y\operatorname{sech}^2y$ 的积分；用 $v^8e^{-v/2}\leq(16/e)^8$，两尾不超过 $4A_4(16/e)^8e^{-2Y}\exp(-e^{2Y}/8)$。这是补全计算门的解析上界路径，未声称它是缺失包采用的算法或原窄预算。

**OPEN / VALUE。** 没有 $D_4$ 的实际上界就不能核准打印的 $B_{\rm freq}$；有限自检不会代替此求积。

<a id="b5"></a>

## B5 — CLAIM · THM：对角 Taylor、求积和完整剩余

**HYP。** 整数 $Q\geq0$，$T\geq1$，$d\geq1$；$m_{2q}$ 由 B1，$P_Q(\tau)=\sum_{q=0}^Q(-1)^qm_{2q}\tau^{2q}/(2q)!$。

**DEP / SOURCE。** FTA:4781–4798、4817–4844、7593–7650；B1/B2/B4。

**PROOF。** $\psi$ 实偶，$\widehat\psi=\int\psi(t)\cos(t\tau)dt$。cosine 的次数 $2Q+1$ Taylor 多项式恰为上述偶项；积分余项给

$$
\sup_{0\leq\tau\leq T}|\widehat\psi(\tau)-P_Q(\tau)|\leq
\varepsilon_{Q,T}:=\|\psi\|_1\frac{(\ell T)^{2Q+2}}{(2Q+2)!}.
$$

故 $|P_Q|\leq\|\psi\|_1+\varepsilon_{Q,T}$，平方误差不超过 $\varepsilon_{Q,T}(2\|\psi\|_1+\varepsilon_{Q,T})$。积分 B2 的统一上界后得到

$$
E_{\rm Taylor}(Q,T)=\frac T\pi[13+2\log(1+T)]\varepsilon_{Q,T}(2\|\psi\|_1+\varepsilon_{Q,T}),
$$

$$
\left|a_0^\infty-\frac1\pi\int_0^TP_Q(\tau)^2m_\infty(\tau)d\tau\right|
\leq E_{\rm Taylor}(Q,T)+E_{\rm freq}(T,d).
$$

实际记录以全纯 $P_Q(z)^2\mathfrak m(z)$ 在有限频率 panels 求积；求积误差与系数球运算已进入返回球，再对该球对称扩大两项解析剩余。

**CHECK。** $Q=90$ 给指数 $182$ 和 $182!$，不能错写成 180。对角的全过程依次为端点矩、系数球、有限积分、Taylor 剩余、两侧频率尾；任何一项都不能省。虚部球包含零是实性兼容检查，不能单独证明求积包围正确。

**OPEN / VALUE。** 冻结政策 $Y=4,Q_{\rm off}=80,Q=90,T=512,d=4$、panel 宽 $1/4$、192 bit 是原文配置，不是本次记录运行结果。

<a id="b6"></a>

## B6 — CLAIM · THM：直接周期化尾与 lag 尾分账

**HYP。** $d,J\geq1$ 为整数，$c_L=\pi/L$，$D_d$ 如 B4。

**DEP / SOURCE。** FTA:7652–7738；W7/W8、B2/B4。

**PROOF。** 对 $|\theta|\leq\pi$、$j>J$，$(2j-1)c_L\leq| (\theta\pm2\pi j)/L |\leq(2j+1)c_L$。分别代入衰减界和 multiplier 增长界，得周期化遗漏的统一上界

$$
\frac1L\sum_{|j|>J}|\widehat\psi((\theta+2\pi j)/L)|^2|m_\infty((\theta+2\pi j)/L)|
\leq\frac{2D_d^2L^{2d-1}}{\pi^{2d}}\sum_{j=J+1}^\infty
\frac{13+2\log(1+(2j+1)c_L)}{(2j-1)^{2d}}.
$$

令 $t_0=2J+1$、$A_J=13+2\log(1+(2J+3)c_L)$。正函数 $f_d(x)=[13+2\log(1+(2x+1)c_L)]/(2x-1)^{2d}$ 递减：分子对数导数至多 $4/[13(2x+1)]<4d/(2x-1)$。积分判别及 $1+c_L(t+2)\leq(t/t_0)[1+c_L(t_0+2)]$ 给上述正和至多

$$
\frac{A_J}{t_0^{2d}}+\frac{t_0^{1-2d}}2\left[\frac{A_J}{2d-1}+\frac2{(2d-1)^2}\right].
$$

**CHECK。** 此预算截的是频率周期化的 $j$；W8 截的是 Fourier lag $k$，其几何尾控制解析条带。两者不是同一个尾，也不是数值负密度。

**OPEN / VALUE。** 两条符号实现均有独立解析尾；具体符号值或符号零点未被机器认证。

<a id="b7"></a>

## B7 — CLAIM · THM-COND：完整矩阵球到惯性、秩和 radical

**HYP。** 已严格证明 $H_N\in\boldsymbol H_N$，对称条目共享同一有限 dyadic 球；$H_{N,0}$ 是其精确 dyadic 对称中点。每个有序本征值已有严格隔离 $\lambda_j(H_{N,0})\in[\lambda^-_{j,0},\lambda^+_{j,0}]$。这些是实际证明前件，不能以浮点 eigensolver 输出代替。

**DEP / SOURCE。** FTA:4889–4952、7912–7921、7981–7986；W5/W6、B1–B5。外部球算术背景核读 [Johansson, Arb v1，§§3/5](https://arxiv.org/pdf/1611.02831v1)；本节谱推理由 min–max 直接给出。

**PROOF。** $R_NB_N=0$ 在精确域成立，所以组装 $B_N^*[\boldsymbol T_\infty-\boldsymbol L(K-I)]B_N$ 不带数值 nullspace 残差。令

$$
\rho_N=\max_i\sum_j\operatorname{rad}((\boldsymbol H_N)_{ij}),\qquad H_N=H_{N,0}+\Delta_N.
$$

对称性给 $\|\Delta_N\|_2\leq\sqrt{\|\Delta_N\|_1\|\Delta_N\|_\infty}\leq\rho_N$。每个单位向量的两个 Rayleigh 商相差至多 $\rho_N$，min–max 因而给

$$
\lambda_j(H_N)\in[\lambda^-_{j,0}-\rho_N,\lambda^+_{j,0}+\rho_N].
$$

若全部扩大区间严格避开零，则每个本征值的符号固定；正负区间数即惯性，秩为 $N-1$，radical 为零。若向外 $LDL^*$ 消元的每个 pivot 均避零，精确型的同一步消元合法，pivot 符号也给惯性；pivot 球碰零仅表示该消元未认证。

**CHECK。** 原文报告四项 LDL 失隔离 $(L/8,8),(L/8,12),(L/10,8),(L/10,12)$；本次记录没有重放这些轨迹，也不将其判为奇异。矩阵共享参数相关性不妨碍逐条包围的保守行范数界。必须保存全部中点隔离、顺序/覆盖证明和 Weyl 外扩后的严格符号。

**OPEN / VALUE。** 实际中点谱隔离和矩阵球缺失，前件未满足；本条件证明已交付。

<a id="b8"></a>

## B8 — CLAIM · THM-COND：广义谱与独立 gap 下界

**HYP。** B7 的实际矩阵包围；精确 $G_N>0$；经验证的 Cholesky $G_N=L_NL_N^*$、向外三角求解，及严格上界 $U_N\geq\|H_N^{-1}\|_2$，$V_N\geq\|G_N\|_2$。逆范数前件要求 $H_N$ 可逆。

**DEP / SOURCE。** FTA:4954–4969、7944–7974；W5。

**PROOF。** $H_Nu=\lambda G_Nu$ 经 $y=L_N^*u$ 等价于 $\widetilde H_Ny=\lambda y$，其中 $\widetilde H_N=L_N^{-1}H_NL_N^{-*}$。已验证三角求解给其完整矩阵球，再用 B7 的中点隔离/Weyl 推理包围广义谱。另一方面

$$
\widetilde H_N^{-1}=L_N^*H_N^{-1}L_N,\quad
\|\widetilde H_N^{-1}\|_2\leq\|G_N\|_2\|H_N^{-1}\|_2\leq V_NU_N,
\quad \min_j|\lambda_j(H_N,G_N)|\geq(V_NU_N)^{-1}>0.
$$

可逆性也可由实际残差校正得到：若可验证近似逆 $X$ 满足 $\|I-H_NX\|_2\leq q<1$，则 Neumann 级数给 $U_N=\|X\|_2/(1-q)$ 的上界。此处的 $q,\|X\|$ 仍须严格包围。

**CHECK。** $G_N$ 解析正定不意味着机器 Cholesky 球已验证；三角 solve 的舍入必须入账。$(H_N,G_{\rm geo,N})$ 是不同的广义谱，不可拿继承 Gram 的区间证明同坐标几何比例失败。

**OPEN / VALUE。** 该 gap 是逆范数路线的独立下界；没有实际 $U_N,V_N$ 就没有本次记录数值 gap。

<a id="b9"></a>

## B9 — CLAIM · PLAN：证据结构、版本身份和失败语义

**HYP。** 后续取得原 companion 或另行授权生成新证书；本次记录实际情况见[接入登记](../../sources/audits/semilocal-extracts/baseline/compression-certificate-intake.json)。

**DEP / SOURCE。** FTA:7740–7921、7988–8017；[Johansson integration v1，§2](https://arxiv.org/pdf/1802.07942v1) 核读的是全纯邻域检验，不是本论文的求积 payload。

**PROOF / 契约论证。** 必要证据分为 bump 数据、每案矩阵与谱数据、字节/环境身份三组：

| 组 | 必须存在且可核的输入 |
|---|---|
| 每个 bump | $I_0,C_\ell,\mu_\pm,m_{2q},\mathcal M_\psi(\alpha),D_4$；全部 lag；有限求积和 B1/B3/B4/B5/B6 剩余的来源与向外界 |
| 每个案例 | 精确 $R,B,P,G,G_{\rm geo}$ 恒等式；$\boldsymbol H$；完整 LDL 轨迹；精确 dyadic 中点、行半径、严格谱隔离及 Weyl 扩大；两种广义谱；逆范数 gap；比较谓词 |
| 身份 | 完整十二项 grid、政策、源代码/配置/依赖/案例/整体 payload 散列；环境、精度、线程数；每项成功/失败标志 |

实球逻辑结构是 $[m-r,m+r]$，$m,r\in\mathbb Z[1/2]$、$r\geq0$；精确 $\mathbb Q(\sqrt2)$ 元素是有理系数对。有限十进制显示不是该结构的替代。所有数据须有**包围正确性的来源**；只检查存储数字满足几个不等式，不能证明所声称积分落入球。

原文报告的参考环境 CPython 3.12.13、python-flint 0.9.0、FLINT 3.6.0、MPFR 4.2.2、GMP 6.3.0、Linux x86-64/glibc 2.39、单线程；精度阶梯为 192/384/768/1536 bit。本次记录未搭建或运行该环境。原文给出五项主文件和 payload 的期望散列，已逐字登记为“原文声明、未与实际字节匹配”，不登记 ZIP 容器的虚构散列。

**CHECK。** 生成、静态 replay、显示表是三个角色。散列不匹配、坏 schema、非有限球、缺尾、精确恒等式失败、承重谱区间不避零均使对应接受失败；不能删去失败行后称覆盖原 grid。隔离失败是未认证，不是矩阵奇异的证明。

**OPEN / VALUE。** 原始 `semilocal_certificate_package.zip` 及 identified verifier 都未取得；没有创建冒充它的 `certificates/`。本次记录有限代数自检另有明确角色，不作静态证书重放。

<a id="f1"></a>

## F1 — CLAIM · THM：裸测地线本原 Gram、谱及 determinant

**HYP。** 指定系数映射 $c\mapsto\sum_{n=0}^Nc_nk_{\ell_n}$ 的裸测地线能量为 $c^*K_{2,N}c$；$N\geq2$，本原列为 W5 的 $B_N$。

**DEP / SOURCE。** FTA:5057–5142；W7 的无边界系数恒等式；几何字典复用[格链稿 G2](../../arithmetic-geometry/proofs/lattice-gallery.md#g2)。

**PROOF。** $G_{\rm geo,N}=B_N^*K_{2,N}B_N$。在 $|z|=1$，$|1-rz|=|z-r|$、$2(1-r^2)=1$，所以

$$
|b(z)|^2P_r(z)=2|z-r|^2|z-r^{-1}|^2\frac{1-r^2}{|1-rz|^2}
=|z-\sqrt2|^2=3-2\sqrt2\cos\theta.
$$

W7 的相同有限系数计算给 $G_{\rm geo,N}$ 为对角 3、上下邻对角 $-\sqrt2$ 的 $(N-1)$ 阶三对角矩阵。坐标 $k=1,\ldots,N-1$ 的向量 $\sin(kj\pi/N)$ 给互异本征值

$$
\lambda_j=3-2\sqrt2\cos(j\pi/N)>3-2\sqrt2>0,\quad j=1,\ldots,N-1.
$$

令阶数 $m$ 的 determinant 为 $D_m$，则 $D_0=1,D_1=3,D_m=3D_{m-1}-2D_{m-2}$；唯一解为 $2^{m+1}-1$。故

$$
\boxed{\det G_{\rm geo,N}=2^N-1,\qquad \operatorname{In}(G_{\rm geo,N})=(N-1,0,0).}
$$

**CHECK。** 此 Gram 是几何能量，不是继承 coefficient $L^2$ 的五对角 $G_N$。两者都精确、正定，但作用不同。$N=2$ 的 determinant 为 3。

**OPEN / VALUE。** 此结论无需缺失数值包；具体 $H_N$ 与它的比较仍走 F2。

<a id="f2"></a>

## F2 — CLAIM · THM-COND：负惯性排除正合同；同坐标比例另验

**HYP。** 指定某案 $H_N$ 经 B7 严格认证有负方向；或针对同坐标比较，已严格包围 $(H_N,G_{\rm geo,N})$ 的全部广义本征值且其区间共同交为空。

**DEP / SOURCE。** FTA:5144–5173、7975–7978；F1，B7/B8。

**PROOF。** 若 $H_N=\lambda C^*G_{\rm geo,N}C$，$\lambda>0$ 且 $C$ 可逆，右侧正定；与负方向矛盾。等价地 Sylvester 惯性在合同和正缩放下不变。若只是要求 $H_N=\lambda G_{\rm geo,N}$，其全部广义本征值必须同为 $\lambda$；严格区间无共同交排除此可能。

**CHECK。** $N=2$ 本原维数 1，两非零标量型自动成比例；对于两个正标量，比例为正。不据此做比例否证。$N\geq3$ 的区间共同交为空是需要实际证据的谓词。对于两任意正定有限型 $H,G$，取 $C=G^{-1/2}H^{1/2}$ 即 $C^*GC=H$，所以正例的同坐标不比例不排除任意换坐标的正合同。

**OPEN / VALUE。** 缺包时不能宣称原文三个指定负例已满足 HYP，也不能否定所有几何识别或 building 正核。

<a id="f3"></a>

## F3 — CLAIM · PLAN：十二项固定 grid 的逐案接入状态

**HYP。** 原文表为报告对象；以下目标值不作为数学前件。实际接入为 0/12、两个 bump 记录也为 0/2。

**DEP / SOURCE。** FTA:4683–4691、4980–5009；B9；[机器可读接入表](../../sources/audits/semilocal-extracts/baseline/compression-certificate-intake.json)记录原文最小广义谱区间与 gap 字符串，均标为未验证。

| $\ell$ | $N$ | 本原维数 | 原文报告惯性 $(n_+,n_-,n_0)$ | 本次记录证据/结论 |
|---|---:|---:|---|---|
| $L/8$ | 2 | 1 | (1,0,0) | 缺 payload；未认证 |
| $L/8$ | 3 | 2 | (2,0,0) | 缺 payload；未认证 |
| $L/8$ | 4 | 3 | (3,0,0) | 缺 payload；未认证 |
| $L/8$ | 6 | 5 | (5,0,0) | 缺 payload；未认证 |
| $L/8$ | 8 | 7 | (6,1,0) | 缺 payload；负方向未认证 |
| $L/8$ | 12 | 11 | (10,1,0) | 缺 payload；负方向未认证 |
| $L/10$ | 2 | 1 | (1,0,0) | 缺 payload；未认证 |
| $L/10$ | 3 | 2 | (2,0,0) | 缺 payload；未认证 |
| $L/10$ | 4 | 3 | (3,0,0) | 缺 payload；未认证 |
| $L/10$ | 6 | 5 | (5,0,0) | 缺 payload；未认证 |
| $L/10$ | 8 | 7 | (7,0,0) | 缺 payload；未认证 |
| $L/10$ | 12 | 11 | (10,1,0) | 缺 payload；负方向未认证 |

**PROOF / 接入判定。** 在提供输入、原材料目录和本地工作区的有界检索范围内未取得该 companion、core、静态 verifier 或 case balls。原文的期望散列可以标识未来取得的字节，当前不能核匹配；故 B7/B8/F2 的实际数值前件全部保持未满足。SJW 包中不同 Jacobi 模型的有限证书不进入本表。

**CHECK。** 每案保留状态，九项正例和三项负例都未被删去；不因论文写“certified”或一张打印表就改成本次记录 THM-CA。也未以新生成、未标来源的浮点结果填表。

**OPEN / VALUE。** 完整 grid 和每个待核字段已经接入，实际数值解除门待真实字节和验证证据；解析稿不因此暂停。

<a id="f4"></a>

## F4 — CLAIM · THM-COND：静态证据到十二项结论的明确蕴含

**HYP。** 取得 B9 所列原包并匹配期望主文件与 internal manifest；确认 identified verifier 与球运算实现可信且实际检查了每个 bump 的包围来源、完整 analytic budgets、所有精确恒等式、十二案矩阵重组装及严格谱隔离。Weyl 区间全部避零并有 F3 的符号计数；广义 solve、逆范数上界和比较区间亦逐项严格验证。只出现一个“success”字符串不满足这些 HYP。

**DEP / SOURCE。** FTA:7923–8017；B1–B9、F1/F2。

**PROOF。** B1/B3/B4/B5 将精确 lag 包入记录球，W5 消极点且构造精确 Gram，向外运算给 B7 的完整矩阵包围。B7 按所有严格 Weyl 符号得到 rank/radical/inertia；B8 按两种 Gram 得到各自广义谱与继承 gap。F1/F2 以真正负惯性排除正合同，或以几何 Gram 的严格谱共同交为空排除同坐标比例。这逐案证明 F3 的目标，不依赖显示 renderer。

**CHECK。** 原包的两 bump 和十二 case 必须齐备才能称原整表静态接收；单案成功可单独使用其已证结论，但不冒充 12/12。复核源代码、求积包围、谱隔离及可信基础与数学证明相连；hash 只承担身份。重新生成若另行开展，必须另立新 source/config/verifier/payload 身份，不称原 companion 的静态复核。

**OPEN / VALUE。** 本次记录已完成条件接口和逐案缺项记录，实际 payload 未取得。具体严格负方向向[密度稿 D4](signed-inertia-density.md#d4)运输；该运输不能跳过证据门。
