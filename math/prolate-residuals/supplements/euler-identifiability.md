# 有限 Euler 位集与混合探针的识别

> 2026-10-25 符号与叙述统一：本稿为基线 08dd6287088bc7adf30445ec095dd699f5232283 的 notation/narrative 派生稿。原审核只绑定其实际所审版本；本次对齐[新论文](../../SOURCES.md#euler)及[迁移说明](../../SOURCES.md#euler)，不新增数学证明或独立复核，不改原证书与审核记录。

新论文对照位置：[thm:regularity-defect](../../SOURCES.md#euler)；[prop:critical-source-reduction](../../SOURCES.md#euler)；[prob:fixed-same-source](../../SOURCES.md#euler)；[subsec:open-growing-Euler](../../SOURCES.md#euler)；[prob:growing-Euler-upper](../../SOURCES.md#euler)。稳定编号与 HTML 锚点全部保留；本次改写不提升证明或复核状态。

本稿保留有限 Euler 位集的算子与系数识别（§1—4），同一预定源上的 Fourier/Sonin 边缘检测及真实位置矩（§5—7），以及增长背景的移动外场和普通质量恢复（§8）。后两层由 [WS-NX-004](#ws-nx-004)、[WS-NX-008](#ws-nx-008)、[WS-NX-012](#ws-nx-012)、[WS-NX-016](#ws-nx-016) 承载；保留稳定 ID 不表示继续把 NX 设为研究目标。

直接 GAP1 应用须把同一实际正则底源的检测下界，与完整临界方程产生的消失或足够小上界配对。固定新增素数通道尚缺 $o(p^{-1})$ 上界；增长背景尚缺同一二阶位置矩的 $o(Y)$ 上界。一般 $L^2$ 源球上的算子范数收敛、跨 $a,\theta$ 一致性和临界消失均不由已有检测结论推出。

本稿从实际投影差的局部紧性和共同盲核出发，保留单素数源见证，再推广到有限位集投影线性无关与组合系数识别。量词允许选择源及窗口；不把系数识别改成任意指定源的分离。共享对象见 [窗口迹](../../SOURCES.md#euler)，有限探针与严格矩阵误差见 [认证专题](../../SOURCES.md#euler)。

数学、实际应用与原审核状态分别见 [progress.json](../../SOURCES.md#euler)；[PROOF-INDEX](../../SOURCES.md#euler) 给唯一位置，[manifest](../../SOURCES.md#euler) 保存原版本与迁移身份。重排与符号消歧不新增已证结果，不扩大原审核范围。

局部字典：$Q_S$ 是真实径向 Sonin 正交投影，$D_S^{\rm E}$ 是非酉 Euler 搬运，$F_P$ 是普通质量上的真正有限位酉 Fourier；均不等于完整算子 $A_a$ 或底谱投影 $\mathsf P_a^0$。$\mathcal F=JFJ^{-1}$ 是物理 Fourier 的径向表示；$A_u$ 是卷积，$U=\widetilde u$ 是零延拓。$\mathcal G_a(\theta)=E_a(\theta)\cap\mathcal R_a$ 是一般正则本征空间，底部才取 $\theta=\varepsilon_a$；$K_p$ 是新增通道 Gram，不是比较算子或尾 Gram。

新论文只在研究方向 [eq:growing-Euler-detection-scale](../../SOURCES.md#euler) 中引用增长背景的检测尺度，没有把本稿 §8 结果用作其两条主定理的前件。本稿保留该结果完整证明与原审核边界。

<a id="b-section-12"></a>

## 1. WS-B-010：实际投影差的局部紧性与混合探针的共同盲核

<a id="ws-b-010"></a>

以下将有限位的搬运算子记作 $D_S^{\rm E}$，避免与一般待观测算子 $D$ 混淆；它就是 [窗口对象](../../SOURCES.md#euler) 的 $D_S$。对有界区间 $J$，记 $M_J$ 为特征函数乘子。称有界算子 $D$ **右局部紧**，若每个有界 $J$ 都使 $DM_J$ 紧。

**定理 WS-B-010。**

1. 对每个固定有限 $S$，真实径向投影满足 $(H_+-Q_S)M_J$ 紧，因而 $(Q_S-Q_\infty)M_J$ 紧，适用于每个有界区间 $J$。空有限位时 $(H_+-Q_\infty)M_J$ 甚至为 HS。这里不声称完整投影差在全线紧，也不声称非空有限位项局部 HS 或常数对增长位集一致。
2. 设 $D$ 是 $L^2(\mathbb R)$ 上与共轭对易的有界自伴算子，且 $D=H_+DH_+$。对于实 $f\in C_c^\infty(\mathbb R)$，令 $k_f=r_f'$，$r_f(t)=\int f(x)f(x+t)dx$，$C_{k_f}$ 为核 $k_f(x-y)$ 的卷积算子。则
$$\big[\ \operatorname{Tr}(D[E_b,C_{k_f}])=0\quad\forall b>0,\ \forall f\in C_c^\infty(\mathbb R;\mathbb R)\ \big]
\iff D=M_m\quad\text{其中 }m\in L^\infty(\mathbb R;\mathbb R),\ m|_{(-\infty,0)}=0.\tag{BW-blind-kernel}$$
所有迹都由 [WS-B-009](../../SOURCES.md#euler) 的有限区间迹类分解合法定义。若 $D$ 还右局部紧，则上述等价左边成立当且仅当 $D=0$。

注意第二条同时测试**所有源支撑大小和所有窗口**。它是算子 $D$ 的识别定理，不是固定 $a$ 下向量 $f$ 的分离定理。

**证明第一条。** 在物理偶函数空间，沿用 [WS-A3-001](../../SOURCES.md#euler) 的 $P_0,Q_0,P,T,G_{\rm proj}$，已有
$$I-P=TG_{\rm proj}^{-1}T^*,\qquad T^*h=(P_0h,Q_0h),\quad G_{\rm proj}^{-1}\text{ 有界}.\tag{BW-local-Gram}$$
先取 $J\subset[0,L]$。其物理像支撑于有限环带 $1\le |x|\le e^L$，记相应乘子 $V_J$。$P_0V_J=0$，而 $Q_0V_J=FP_0FV_J$ 为 HS：$P_0FV_J$ 的 Fourier 核限制在两个有限测度集合，核模有界，偶空间限制不增加 HS 范数。因此 $(I-P)V_J=TG_{\rm proj}^{-1}(0,Q_0V_J)$ 为 HS。搬到径向坐标即得 $(H_+-Q_\infty)M_J$ 为 HS；一般有界 $J$ 先取 $J\cap[0,\infty)$，负半线部分为零。

由 [窗口对象](../../SOURCES.md#euler) 的实际满射搬运，$Q_SH=D_S^{\rm E}Q_\infty H$，且
$$D_S^{\rm E}=\prod_{p\in\mathcal P}(I-p^{-1/2}\tau_{\log p}),\qquad
(D_S^{\rm E})^{-1}=\sum_{\boldsymbol n\in\mathbb N^{\mathcal P}}
\Big(\prod_p p^{-n_p/2}\Big)\tau_{\sum_p n_p\log p}.\tag{BW-local-inverse}$$
该和在全线算子范数中绝对收敛，系数和为 $\prod_p(1-p^{-1/2})^{-1}<\infty$；两个算子都把 $H_+H$ 映到自身并在其上互逆。令 $B_S=H_+-Q_S$，$B_\infty=H_+-Q_\infty$。因 $B_SD_S^{\rm E}Q_\infty=0$，在 $H_+H$ 上有
$$B_SM_J=B_SD_S^{\rm E}B_\infty(D_S^{\rm E})^{-1}M_J.\tag{BW-local-compact-factor}$$
每项 $B_\infty\tau_tM_J=B_\infty M_{J+t}\tau_tM_J$ 都紧（实际上 HS）；(BW-local-inverse) 的算子范数收敛保证其和紧。左乘有界算子保紧，故 $B_SM_J$ 紧。差 $Q_S-Q_\infty=B_\infty-B_S$ 给结论。没有对各项的 HS 范数求和，因而未越界声称其和仍为 HS。

**证明第二条，步骤一：从自相关导数到任意奇核。** 若所有声明的迹为零，对 $b\le0$ 也为零，因为 $DE_b=E_bD=0$，而 $[E_b,C_{k_f}]$ 相对于 $E_b\oplus(I-E_b)$ 纯离对角。对实紧光滑 $f,g$ 极化，得到同样消失用于
$$k_{f,g}(t)=\frac{d}{dt}\int\{f(x)g(x+t)+g(x)f(x+t)\}\,dx.$$
给定任意实奇 $h\in C_c^\infty(\mathbb R)$，取偶紧光滑原函数 $R(t)=-\int_t^\infty h(s)ds$，则 $R'=h$。取实偶紧光滑逼近恒等元 $\eta_\varepsilon$，令 $f=\eta_\varepsilon,g=R/2$，得到 $k_{f,g}=\eta_\varepsilon*h\to h$ 于固定紧支撑上的 $C^\infty$ 拓扑。[WS-B-009](../../SOURCES.md#euler) 的核因子分解对任意奇核同样适用；若核支撑于 $[-d,d]$，则
$$\|[E_b,C_h]\|_1\le2\sigma_d\left(\int_0^d\!\int_0^d
\{|h(s+t)|^2+|h'(s+t)|^2\}\,dsdt\right)^{1/2}.\tag{BW-odd-probe-bound}$$
所以极限可在迹范数中取，得到 $\operatorname{Tr}(D[E_b,C_h])=0$ 对所有实 $b$、所有实奇紧光滑 $h$。

**步骤二：光滑窗口与分布核。** 对 $\phi\in C_c^\infty(\mathbb R;\mathbb R)$，点态有 $\phi(x)=-\int\phi'(b)\mathbf1_{x\le b}\,db$。因 $[E_b,C_h]=\tau_b[E_0,C_h]\tau_b^*$，强连续平移对迹类算子的共轭在迹范数中连续（先近似有限秩即可）。由上式和统一迹范数界可在迹类中积分，得到
$$[M_\phi,C_h]=-\int\phi'(b)[E_b,C_h]db,\qquad
\operatorname{Tr}(D[M_\phi,C_h])=0.\tag{BW-smooth-blind}$$
这个交换子的核为 $K(x,y)=(\phi(x)-\phi(y))h(x-y)$，是紧支撑光滑核。

为完整说明分布操作的合法性，给有界算子 $D$ 定义核分布 $q$：若 $\psi\in C_c^\infty(\mathbb R^2)$，令 $A_{\psi^{\rm tr}}$ 是核为 $\psi(y,x)$ 的算子，置
$$\langle q,\psi\rangle=\operatorname{Tr}(DA_{\psi^{\rm tr}}).\tag{BW-distribution-kernel}$$
光滑紧支撑核为迹类：在包含其支撑的矩形上使用 [WS-B-009](../../SOURCES.md#euler) 的 $L^2\to H^1\to L^2$ 分解，第一因子 HS、第二因子 HS，迹范数由有限个核导数半范数控制。因此定义连续且确为分布，不预设 $D$ 有函数核。对张量 $\psi(x,y)=u(x)v(y)$，其值为 $\int u(x)(Dv)(x)dx$；实结构与自伴性给 $q(x,y)=q(y,x)$，半线支撑给 $\operatorname{supp}q\subset[0,\infty)^2$。这些等式可先对张量验证，再用固定矩形上光滑 Fourier 展开的快速收敛推广到一般测试函数。

交换子核实对称，(BW-smooth-blind) 及 $q$ 的对称性、$h$ 的奇性给
$$0=\langle q,(\phi(x)-\phi(y))h(x-y)\rangle
=2\langle q,\phi(x)h(x-y)\rangle.\tag{BW-row-odd-zero}$$
在坐标 $t=y-x$ 下，记 $L(x,t)=q(x,x+t)$（线性变换的分布拉回，Jacobian 为一）。(BW-row-odd-zero) 对所有 $\phi$ 和奇 $h$ 成立，等价于
$$L(x,t)=L(x,-t).\tag{BW-row-even}$$
张量测试的稠密性再次由紧矩形 Fourier 展开给出。另一方面 $q$ 对称给 $L(x,t)=L(x+t,-t)$。合并两式得到剪切不变性
$$L(x,t)=L(x+t,t),\qquad L(x,t)=L(x+nt,t)\quad(n\in\mathbb Z).\tag{BW-shear}$$
这些是分布拉回等式，不是未经存在性证明的逐点核等式。

由于 $\operatorname{supp}L\subset\{x\ge0,\ x+t\ge0\}$，(BW-shear) 迫使 $\operatorname{supp}L\subset\{t=0\}$：否则取支撑点 $(x,t)$、$t\ne0$，其全部 $(x+nt,t)$ 也须是支撑点，而某个整数 $n$ 使第一坐标负，矛盾。等价地，对远离 $t=0$ 的紧测试函数按 $t>0,t<0$ 分区后迭代剪切，其支撑可移入 $x<0$，配对为零。因此 $q$ 支撑在对角线上。

**步骤三：有界的局部算子是乘法。** 对角支撑意味着每个开区间 $J$ 和 $v\in C_c^\infty(J)$，$Dv$ 支撑于 $\overline J$；测试支撑在 $\overline J$ 外的 $u$ 即可。稠密性、自伴性及端点零测度给 $D$ 与每个区间投影 $M_J$ 对易。区间生成 Borel 集，利用投影的单调强收敛及 $D$ 有界，得到与每个有界可测乘子对易。

对有界区间 $J$，设 $m_J=D\mathbf1_J$（在 $J$ 上）。与简单乘子对易给 $Dv=m_Jv$ 对 $J$ 上有界简单 $v$ 成立。由 $\|Dv\|_2\le\|D\|\|v\|_2$，测试任意可测子集即得 $|m_J|\le\|D\|$ 几乎处处；密度延拓到 $L^2(J)$。嵌套区间的 $m_J$ 彼此一致，故 $D=M_m$，$m$ 实有界且在负半线零。反向若 $D=M_m$，它相对于每个 $E_b$ 为对角，而 $[E_b,C_{k_f}]$ 迹类且纯离对角，乘积的迹为零。

最后，若非零 $m$ 的某个有界区间内存在正测度集 $A$ 使 $|m|\ge\epsilon>0$，可将 $A$ 分为可数互不相交的正测度集 $A_n$。单位向量 $v_n=\mathbf1_{A_n}/|A_n|^{1/2}$ 的像 $M_mv_n$ 支撑不交、范数至少 $\epsilon$，没有收敛子列，违反局部紧性。故右局部紧时只能 $m=0$。□

<a id="b-section-13"></a>

## 2. WS-B-011：每个单素数的真实混合非零源及有限维见证存在性

<a id="ws-b-011"></a>

**定理 WS-B-011。** 对每个素数 $p$，令 $S_p=\{\infty,p\}$。则真实径向投影 $Q_{S_p}\ne Q_\infty$，并存在有限 $a_0>0$、正有理窗口 $b$ 及实 $f\in C_c^\infty(I_{a_0})$、$\|f\|_2=1$，使
$$c_{S_p,b}(f,f')\ne0.\tag{BW-actual-nonzero}$$
因此同一源对每个 $a\ge a_0$ 都给 $\Omega^{\rm win}_{S_p,a}[f]>0$。固定这样一个 $a$、$b$，该非零性在 $H_0^1(I_a;\mathbb R)$ 中的某个开邻域成立；充分细均匀网格的分片线性节点插值 $f_m=I_m f$ 也满足 $c_{S_p,b}(f_m,f_m')\ne0$。进一步，对每个这样的固定 $m$，[WS-B-009](../../SOURCES.md#euler) 的真实有限矩阵迹 $\operatorname{Tr}(\Gamma_{S_p,b,N}\mathbb K_{f_m,N})$ 在充分大 $N$ 时非零。

这是解析存在定理：没有给出具体 $a_0,b,f,m,N$ 的认证数值，没有证明每个预定 $a$ 都存在见证，更没有证明任意非零源都被检出。

**证明。** 先证明径向投影确实不同；不能用另一个非酉度量下的投影差冒充此结论。记 $\mathscr V=Q_\infty H=J_\infty\mathscr S$，$t=\log p>0$、$r=p^{-1/2}>0$。若 $Q_{S_p}=Q_\infty$，实际满射搬运给 $(I-r\tau_t)\mathscr V=\mathscr V$，于是对每个 $v\in\mathscr V$，
$$\tau_tv=r^{-1}\{v-(I-r\tau_t)v\}\in\mathscr V.$$
物理偶 Fourier 对合 $F$ 保持 $\mathscr S$ 且将酉缩放 $\vartheta(e^t)$ 变成 $\vartheta(e^{-t})$；这在 [Sonin 泄漏稿的 Fourier 缩放规范](../../SOURCES.md#euler) 已由实际 Fourier 缩放直接核对。因此径向对合 $\mathcal F=J_\infty FJ_\infty^{-1}$ 保持 $\mathscr V$ 且 $\mathcal F\tau_t\mathcal F=\tau_{-t}$，从而 $\tau_{-t}\mathscr V\subset\mathscr V$。对任意 $v\in\mathscr V$，所有 $\tau_{-nt}v$ 均支撑于 $[0,\infty)$，故 $v$ 必须支撑于每个 $[nt,\infty)$，只能为零。但 WS-A3-001 的任意非空有限环带限制稠密性已保证 $\mathscr S\ne\{0\}$，矛盾。

于是 $D=Q_{S_p}-Q_\infty$ 是非零、实、自伴、半线支撑且右局部紧的实际算子。WS-B-010 第二条的逆否命题给某个实紧光滑 $f$、$b>0$，使 $\operatorname{Tr}(D[E_b,C_{k_f}])\ne0$。WS-B-009 的精确恒等式把它认作 $c_{S_p,b}(f,f')$。取有限 $a_0$ 严格包住源支撑，按非零实常数归一化 $f$，该二次量仍非零。WS-B-003 的窗口连续性允许把 $b$ 选在一个保持非零的开区间中的正有理数。源与其导数及实际标量不随所选外包源窗改变，故所有 $a\ge a_0$ 同样成立。

固定 $a$，WS-B-003 给明确连续性估计（$M_a=2\sqrt2a$）
$$|c_{S_p,b}(u,u')-c_{S_p,b}(v,v')|
\le2M_a\{\|u-v\|_2\|u'\|_2+\|v\|_2\|u'-v'\|_2\}.\tag{BW-nonzero-stability}$$
因此见证的某个 $H^1$ 邻域内同一窗口值仍非零。光滑 $f$ 的均匀网格节点插值在 $H^1$ 中收敛：各单元导数为 $f'$ 的平均，$f'$ 一致连续给导数收敛，函数误差由单元 Poincaré 估计给出。故充分细 $m$ 的 $f_m$ 是实际有限元非零见证。它属于已用的正则类：其导数为有限个阶梯函数，零延拓 Fourier 衰减为 $O((1+|t|)^{-1})$，所以对数加权型范数有限。最后固定 $m$ 后 $B_{f_m}<\infty$，(BW-probe-tail) 的 $4\tau_NB_{f_m}\to0$；取其小于非零标量绝对值的一半，即得充分大 $N$ 的真实矩阵迹非零。□

### 2.1 消费者、量词及仍需支付的输入

WS-B-010 是作用在投影差上的全族识别，WS-B-011 将它消费到每个单素数的真实对象，排除“所有实际混合源都恒等退化”这一可能。所得量词为 $\forall p\ \exists a_0,b,f$，并非 $\forall p,a\ \forall f\ne0\ \exists b$。多素数扩张现已由 [WS-B-014—015](#ws-b-014) 支付，但仍不改变此处源选择的量词。WS-B-002 的实对角恒零依然成立，不与本节混合非零冲突。

有限元及探针见证存在性说明 [WS-B-007](../../SOURCES.md#euler) 至 [WS-B-009](../../SOURCES.md#euler) 的有限矩阵接口并非只逼近一个恒零候选，但没有执行真实 $\Gamma$ 元素认证、有限积分舍入或 WS-B-008 全域间隙认证。尤其一个非零值或一个开邻域中的下界不等于整个实际正则谱类上的下界。完整临界等号到同一混合消失的传递，和该临界类上的独立分离，仍是两个不同的开放输入。本结论不改动完整 Weil 型中的任何素数幂或极点项。

<a id="b-section-16"></a>

## 3. WS-B-014：有限 Euler 位集的精确支撑边界与实际投影线性无关

<a id="ws-b-014"></a>

本节在统一径向 $H=L^2(\mathbb R,dt)$ 上工作，不把非酉搬运当成正交投影的共轭。记 $\mathscr V=\operatorname{Ran}Q_\infty$，物理正半轴余弦 Fourier 对合为 $F$，径向对合为 $\mathcal F=JFJ^{-1}$，其中 $(Jg)(t)=e^{t/2}g(e^t)$。$\mathcal F$ 不是径向普通 Fourier 变换，也不是单纯反射；实际缩放对偶只给
$$\mathcal F\mathscr V=\mathscr V,\qquad \mathcal F\tau_t\mathcal F=\tau_{-t}.\tag{B14.1}$$
对有限素数集 $\mathcal P$（允许空集），令 $S=\{\infty\}\cup\mathcal P$，
$$n_S=\prod_{p\in\mathcal P}p,\quad L_S=\log n_S,\quad
\beta_S=\prod_{p\in\mathcal P}(1+p^{-1/2})^2,\quad
\gamma_S=\min_{p\in\mathcal P}\log p,$$
空集约定 $n_S=\beta_S=1$、$L_S=0$、$\gamma_S=+\infty$。写 $D_S^{\rm E}$ 为 (BW-real-transfer) 的真实 Euler 搬运，$\widehat Q_S=\mathcal FQ_S\mathcal F$。

**定理 WS-B-014。** 对每个上述 $S$，
$$\operatorname{Ran}\widehat Q_S=(D_S^{\rm E})^*\mathscr V
\subset L^2([-L_S,\infty)).\tag{B14.2}$$
每个 $0<\delta<\gamma_S$，令 $J_{S,\delta}=(-L_S,-L_S+\delta)$，$R_J:H\to L^2(J)$ 为限制。则 $R_J|_{\operatorname{Ran}\widehat Q_S}$ 满射，有实结构保持的有界右逆，范数至多
$$M_{S,\delta}=\sqrt{n_S\beta_S/c_{e^\delta}},\tag{B14.3}$$
这里 $c_{e^\delta}>0$ 是 WS-A3-007 的实际外环常数。特别地
$$R_J\widehat Q_SR_J^*\ \ge\ \frac{c_{e^\delta}}{n_S\beta_S}I_{L^2(J)}.\tag{B14.4}$$
因此该子空间的共同左支撑边界恰为 $-\log n_S$，并非更大的数。所有不同有限 $S$ 的投影 $Q_S$ **有限线性无关**：任意有限个互异 $S_1,\ldots,S_k$ 和复数 $z_i$ 满足 $\sum_i z_iQ_{S_i}=0$ 时，全部 $z_i=0$。特别地任何非空多素数位集都有 $Q_S\ne Q_\infty$。

**证明。** 原始搬运的满射性给 $\operatorname{Ran}Q_S=D_S^{\rm E}\mathscr V$。由实系数及 (B14.1)，$\mathcal FD_S^{\rm E}\mathcal F=(D_S^{\rm E})^*$，因此得到 (B14.2) 第一等式，而非声称 $Q_S=D_S^{\rm E}Q_\infty(D_S^{\rm E})^{-1}$。

平方自由整数 $n=n_S$ 的有限乘积展开为
$$(D_S^{\rm E})^*v=\sum_{d\mid n}\frac{\mu(d)}{\sqrt d}\tau_{-\log d}v,
\qquad \mathscr V\subset L^2([0,\infty)).\tag{B14.5}$$
各项支撑于 $[-\log d,\infty)$，故总和支撑于 $[-\log n,\infty)$。若 $\mathcal P$ 非空，每个真因子 $d<n$ 都满足 $\log(n/d)\ge\gamma_S$；在 $x=-\log n+y$、$0<y<\delta<\gamma_S$ 上，$x+\log d<0$，所以只有 $d=n$ 项留下：
$$((D_S^{\rm E})^*v)(-\log n+y)=\frac{\mu(n)}{\sqrt n}v(y)
\quad\text{于 }L^2(0,\delta).\tag{B14.6}$$
空集时相同公式直接成立。

WS-A3-007 经 $J$ 搬运，给限制 $\mathscr V\to L^2(0,\delta)$ 的右逆 $B_\delta$，$\|B_\delta\|\le c_{e^\delta}^{-1/2}$。它是实际限制伴随乘压缩逆，保持实结构。对 $g\in L^2(J)$，令
$$v=B_\delta\bigl(y\mapsto\mu(n)\sqrt n\,g(-\log n+y)\bigr),\qquad h=(D_S^{\rm E})^*v.$$
由 (B14.6) 有 $R_Jh=g$；由 $\|(D_S^{\rm E})^*\|\le\sqrt{\beta_S}$ 得 (B14.3)。这构造线性有界右逆 $B:g\mapsto h$，像在 $\operatorname{Ran}\widehat Q_S$。

令 $A=R_J|_{\operatorname{Ran}\widehat Q_S}$。$AB=I$ 给任意 $g$ 的
$$\|g\|^2=|\langle g,ABg\rangle|\le\|A^*g\|\,\|B\|\,\|g\|.$$
故 $AA^*=R_J\widehat Q_SR_J^*\ge M_{S,\delta}^{-2}I$，即 (B14.4)。每个任意短边界带都有非零限制，排除共同支撑向右缩进。

最后，唯一素因子分解保证互异 $S_i$ 的 $n_{S_i}$ 互异。按 $n_1<\cdots<n_k$ 排序；若 $k\ge2$，取
$$0<\delta<\min\{\gamma_{S_k},\log(n_k/n_{k-1})\}.$$
在 $J=(-\log n_k,-\log n_k+\delta)$ 上，其它 $\widehat Q_{S_i}$ 的像全为零，因而其双侧压缩全为零。将 $\mathcal F(\sum z_iQ_{S_i})\mathcal F=0$ 压缩到 $J$，得到 $z_kR_J\widehat Q_{S_k}R_J^*=0$。由 (B14.4) 得 $z_k=0$，逐个归纳。最后单个投影非零也由 (B14.4) 保证。□

常数依赖 $S,\delta$；未声称对增长位集一致。Fourier 对偶改变局部化，(B14.4) 不与原径向坐标中投影差的右局部紧性矛盾。新消费者是下一节的有限 Euler 组合识别；这里只用了已审 Sonin 几何及实际有限位搬运，没有修改完整 Weil 型。

<a id="b-section-17"></a>

## 4. WS-B-015：有限 Euler 组合的混合探针识别及终止证书搜索

<a id="ws-b-015"></a>

任取整数 $m\ge1$ 及互异有限位集 $S_0,S_1,\ldots,S_m$（均含 $\infty$），置
$$\Delta_i=Q_{S_i}-Q_{S_0},\qquad
v_i(f,b)=c_{S_i,b}(f,f')-c_{S_0,b}(f,f'),\quad 1\le i\le m.\tag{B15.1}$$
空有限位时 $c_{\infty,b}=0$。所有源为实函数，所有窗口 $b>0$；一般 $H_0^1$ 的标量用 WS-B-003 延拓。

**定理 WS-B-015。**

1. 存在有理 $a_0>0$、正有理 $b_1,\ldots,b_m$ 及实单位源 $f_j\in C_c^\infty(I_{a_0})$，使实矩阵
$$W_{ji}=v_i(f_j,b_j),\qquad 1\le j,i\le m,\tag{B15.2}$$
可逆。因此某个 $\sigma>0$ 满足 $\|W\lambda\|_2\ge\sigma\|\lambda\|_2$，$\lambda\in\mathbb R^m$。同一组源和窗口适用于全部 $a\ge a_0$。可逆性在源的某个乘积 $H^1$ 开邻域及窗口的某个开邻域保持；充分细的共同均匀有限元插值、再以有理节点值逼近，也给可逆矩阵（有理有限元源不要求精确单位化）。
2. 输入有限列表 $S_0,\ldots,S_m$ 后，存在必终止的有限运算搜索，输出有理共同源窗、有理有限元源、正有理窗口和一个实际矩阵 (B15.2) 可逆的有理误差证书。搜索使用 WS-B-009、012—013 已证的真实矩阵认证，不假设未知 $\Gamma$ 元素可无误差计算。此结论是算法终止定理；原记录没有执行该搜索或输出数值见证。

这里分离的是算子 $\sum_i\lambda_i\Delta_i$ 的**有限个组合系数**，不是固定 $a$ 下全部非零源，更不是 WS-B-008 中的实际正则谱类。

**证明第一条。** WS-B-014 的线性无关性给 $\Delta_1,\ldots,\Delta_m$ 实线性无关：若 $\sum_i\lambda_i\Delta_i=0$，展开为 $\sum_i\lambda_iQ_{S_i}-(\sum_i\lambda_i)Q_{S_0}=0$，即得所有系数为零。每个 $\Delta_i$ 实、自伴、半线支撑且右局部紧，最后一条由 WS-B-010 对 $Q_S-Q_\infty$ 作差得到。因此对每个非零 $\lambda\in\mathbb R^m$，$D_\lambda=\sum_i\lambda_i\Delta_i$ 满足 WS-B-010 的全部假设且非零。

若所有行向量 $(v_i(f,b))_{i=1}^m$（实紧光滑 $f$、所有 $b>0$）不张成 $\mathbb R^m$，其正交补中有非零 $\lambda$。WS-B-009 的精确探针恒等式给
$$\sum_i\lambda_iv_i(f,b)=\operatorname{Tr}(D_\lambda[E_b,C_{r_f'}])=0
\quad\forall f,b.$$
WS-B-010 的盲核定理及局部紧性迫使 $D_\lambda=0$，矛盾。因此可选 $m$ 个行向量形成基。各源非零，除以各自 $L^2$ 范数仅以正非零数缩放矩阵行；共同有理 $a_0$ 可严格包住全部支撑。

WS-B-003 对任意两位集差给与 (BW-nonzero-stability) 相同的 $2M_{a_0}$ 界；窗口连续性也对两位集差成立。有限行列式连续，故可把每个 $b_j$ 移到足够近的正有理数，且在所述开邻域保持可逆。共同细网格的节点插值在 $H^1$ 收敛于各 $f_j$，在每个固定网格上有理节点值在有限维空间稠密；先固定足够细网格，再足够精细逼近节点值，即得有理有限元源。取 $\sigma=\|W^{-1}\|^{-1}>0$ 给定量不等式。同一源的标量不依赖外包窗 $a$，故全部更大 $a$ 沿用。□

**证明第二条：认证标量与搜索。** 枚举有理 $a>0$、共同均匀网格整数、$m$ 个零端点有理节点向量及 $m$ 个正有理窗口；这是可枚举的有限数据类。第一条保证其中至少一个元组的实际 $W$ 可逆。

先给任一这样的固定元组、任一有理 $\eta>0$ 的终止过程，计算有理矩阵 $M$，使
$$|W_{ji}-M_{ji}|\le\eta,\qquad \|W-M\|\le m\eta.\tag{B15.3}$$
对每个有理有限元源 $p_j$，$\|p_j\|_2^2,\|p_j'\|_2^2$ 为可精确积分的有理数，故 (BW-probe-size) 有可计算有理上界 $B_j^+\ge B_{p_j}$。选有限 $N$ 使 $8\tau_N B_j^+$ 小于预定误差份额；系数8来自 (B15.1) 两个 $c$ 的尾界相加。WS-B-013 对 $S_i,S_0$ 分别认证 $\Gamma_{S,b_j,N}$（空集的差矩阵为零）。选各矩阵误差足够小，使两项 $2\sigma_{2a}\delta B_j^+$ 之和小于另一份额。剩余有限 Hankel/有限元积分由 [WS-B-009 的有限元矩阵误差](../../SOURCES.md#euler) 的分片多项式与余弦公式认证至最后份额，并把最终中心取为有理数。全部求和有限、每项精度可任意指定且子算法终止，故 (B15.3) 的过程终止。没有无穷空间尾、无穷窗口尾或未经认证的实际投影元素。

若有理矩阵 $M$ 非奇异，以有理消元计算 $M^{-1}$ 并置
$$H_M=\sum_{i,j}|(M^{-1})_{ij}|>0.$$
则 $\|M^{-1}\|_2\le H_M$；完全有理的验收不等式为
$$m\eta H_M<1.\tag{B15.4}$$
满足时，对所有实或复 $\lambda$，
$$\|W\lambda\|_2\ge(H_M^{-1}-m\eta)\|\lambda\|_2>0,\tag{B15.5}$$
故确为可逆性及严格下界证书。证书应保存元组、$N$、各投影/积分误差、$M,\eta,H_M$；不以浮点行列式非零代替 (B15.4)。

对枚举元组编号 $q$ 与精度级 $r$ 作对角枚举；每次用 $\eta=2^{-r}$ 执行上述终止子程序，若 $M$ 非奇异且 (B15.4) 成立则结束，否则继续。对存在的可逆元组 $q_*$，当 $r\to\infty$ 时 $M\to W$，逆矩阵连续性给 $M^{-1}\to W^{-1}$，故 $H_M$ 有界且 (B15.4) 最终成立。对角枚举最终访问该有限对，证明搜索必终止，不承诺效率或预定源窗阈值。□

### 4.1 实际用途与精确剩余

WS-B-014 排除了任意不同有限位集投影之间的有限线性抵消；WS-B-015 把这一事实接到已有的真实混合探针和认证矩阵层，提供同时识别任意有限 Euler 差组合的见证。取 $m=1,S_0=\{\infty\}$ 得每个非空多素数位集的实际非零混合源，覆盖所有非空有限位集。有限矩阵满秩只对组合系数空间成立；源可随有限位列表而选，不能把量词交换为每个预定 $a$ 或每个非零源均被检出。

原记录没有执行非空位集 $\Gamma$ 积分实例，也未认证 WS-B-008 的全域间隙。后续可实例化 (B15.4) 检验多位通道的独立性，但该证书仍不是临界向量分离证书。完整临界混合消失传递、同一实际临界类上的独立分离，以及 A/C/A3 的实际剩余接口继续保留；完整 Weil 型的全部素数幂、双极点及本征值 $z$ 均不能因本节的投影识别而删去。


## 5. WS-NX-004：任意有限背景上的对偶半线观测与固定源分离

<a id="ws-nx-004"></a>

本节将 [WS-B-014](#ws-b-014) 的真实 Fourier 左支撑边界用于同一个预定源及其导数。先以有限区间上的精确延迟逆，把首项孤立带的正压缩推广到任意有限宽度；再构造输出半线交叉迹，证明它等于边缘质量的一半，并在普通质量中一致分离全部非零源。该观测与原 $c_{S,b}$ 交换子族不同，不声称完整临界方程迫使新观测消失。

### 5.1 实际对象、常数与命题

沿用 [窗口对象](../../SOURCES.md#euler) 的普通径向空间 $H=L^2(\mathbb R,dx)$、真实正交投影及卷积规范；内积第二变量线性。记 $\mathscr V=\operatorname{Ran}Q_\infty$，$\mathcal F=JFJ^{-1}$ 为物理偶 Fourier 对合的真实径向表示。由 (B14.1)，

$$\mathcal F\mathscr V=\mathscr V,\qquad
\mathcal F\tau_t\mathcal F=\tau_{-t},\qquad
\mathscr V\subset L^2([0,\infty)),\qquad
(\tau_t f)(x)=f(x-t).\tag{WS-NX-004.1}$$

$\mathcal F$ 不是径向普通 Fourier 变换，也不是单纯反射。对任意有限素数集 $\mathcal P$，简记 $Q_{\mathcal P}=Q_{\{\infty\}\cup\mathcal P}$，并置

$$D_{\mathcal P}^{\rm E}=\prod_{q\in\mathcal P}(I-q^{-1/2}\tau_{\log q}),\qquad
\widehat Q_{\mathcal P}=\mathcal FQ_{\mathcal P}\mathcal F,$$
$$n_{\mathcal P}=\prod_{q\in\mathcal P}q,\quad
L_{\mathcal P}=\log n_{\mathcal P},\quad
\beta_{\mathcal P}=\prod_{q\in\mathcal P}(1+q^{-1/2})^2.\tag{WS-NX-004.2}$$

实际满射搬运与真正 Fourier 给
$$\operatorname{Ran}\widehat Q_{\mathcal P}
=(D_{\mathcal P}^{\rm E})^*\mathscr V
\subset L^2([-L_{\mathcal P},\infty)).\tag{WS-NX-004.3}$$

令 $\mathbb N_{\mathcal P}$ 为全部素因子属于 $\mathcal P$ 的正整数集合。对 $\delta>0$，定义有限常数
$$C_{\mathcal P,\delta}
=\sum_{\substack{m\in\mathbb N_{\mathcal P}\\\log m<\delta}}\sqrt m
\le\sum_{1\le m<e^\delta}\sqrt m.\tag{WS-NX-004.4}$$
空集时 $Q_\varnothing=Q_\infty$、$n_\varnothing=\beta_\varnothing=C_{\varnothing,\delta}=1$、$L_\varnothing=0$。记 $c_R>0$ 为 [WS-A3-007](../../SOURCES.md#euler) 的真实外环常数，即 (SC-annulus-constant) 中普通 Sonin 正交压缩的下界。

**定理 WS-NX-004。** 固定任意 $a>0$、任意有限背景素数集 $\mathcal P$、任意 $\delta>2a$。先选一个 $p\notin\mathcal P$ 且 $\log p>\delta$ 的素数，令
$$\mathcal T=\mathcal P\cup\{p\},\qquad
b=-L_{\mathcal T}+\delta/2,\qquad
\widehat\Delta=\widehat Q_{\mathcal T}-\widehat Q_{\mathcal P},\qquad
\gamma=\frac{c_{e^\delta}}
 {n_{\mathcal T}\beta_{\mathcal T}C_{\mathcal P,\delta}^{2}}>0.\tag{WS-NX-004.5}$$
这些参数先于源固定。对 $u\in H_0^1(I_a)$ 作零延拓，仍记 $u$，并定义
$$E_b=M_{\mathbf1_{(-\infty,b]}},\qquad
(A_vf)(x)=\int_{\mathbb R}v(x-y)f(y)\,dy,$$
$$\mathcal O_{\mathcal P,p,a,\delta}[u]
=\operatorname{Re}\operatorname{Tr}
 \big(E_bA_{u'}\widehat\Delta A_u^*E_b\big).\tag{WS-NX-004.6}$$
则该算子为迹类，且
$$\boxed{\mathcal O_{\mathcal P,p,a,\delta}[u]
=\tfrac12\langle g_{u,b},\widehat\Delta g_{u,b}\rangle,
\qquad g_{u,b}(y)=\overline{u(b-y)},}\tag{WS-NX-004.7}$$
$$\boxed{\frac\gamma2\|u\|_2^2
\le\mathcal O_{\mathcal P,p,a,\delta}[u]
\le\frac12\|u\|_2^2.}\tag{WS-NX-004.8}$$
特别地，同一参数选择分离整个 $H_0^1(I_a)$ 的每个非零源，而不仅是允许随观测选择的源。右侧边缘表达唯一延拓为普通 $L^2(I_a)$ 上的有界严格正二次型；一般 $L^2$ 源用边缘式定义，不给它添加不存在的导数。

令 $\check u(x)=u(-x)$、$P_b^{\mathcal F}=\mathcal FE_b\mathcal F$、$\Delta=Q_{\mathcal T}-Q_{\mathcal P}$，则同一观测还满足
$$\boxed{\mathcal O_{\mathcal P,p,a,\delta}[u]
=-\operatorname{Re}\operatorname{Tr}
 \big(P_b^{\mathcal F}A_{(\check u)'}\Delta
 A_{\check u}^*P_b^{\mathcal F}\big).}\tag{WS-NX-004.9}$$
这是真正 Fourier 对偶窗；不假定该窗保持原有限窗型域或正则域。

可以统一取 $\delta=2a+1$，再取大于 $\max(e^{2a+1},\max\mathcal P)$ 的最小素数，空集忽略第二项。还可取 $\mathcal P=\{q:q\text{ 为素数},q\le e^{2a}\}$，即包含原完整算子的全部有效素数。常数只依赖这些事先固定的数据，不依赖未知本征向量、谱中心或宇称；未声称其随 $a$ 或增长位集一致，也未把 $c_{e^\delta}$ 冒充已计算的有理认证值。

### 5.2 任意有限宽度的真实边界压缩

先证明对任意有限 $\mathcal P$、任意 $\delta>0$，令 $J_{\mathcal P,\delta}=(-L_{\mathcal P},-L_{\mathcal P}+\delta)$，限制映射为 $R_J$，有
$$R_J\widehat Q_{\mathcal P}R_J^*
\ge\frac{c_{e^\delta}}
 {n_{\mathcal P}\beta_{\mathcal P}C_{\mathcal P,\delta}^{2}}
 I_{L^2(J)}.\tag{WS-NX-004.10}$$
此式放宽 B014 中 $\delta<\min_{q\in\mathcal P}\log q$ 的限制，并保留全部边界重叠项。

在 $H_\delta=L^2(0,\delta)$ 上定义
$$ (V_sf)(y)=\mathbf1_{y>s}f(y-s),\qquad s\ge0.$$
这些是收缩算子，$V_sV_t=V_{s+t}$，且 $s\ge\delta$ 时 $V_s=0$。置
$$B_{\mathcal P,\delta}
=\prod_{q\in\mathcal P}(I-\sqrt q\,V_{\log q}),\qquad
R_{\mathcal P,\delta}
=\sum_{\substack{m\in\mathbb N_{\mathcal P}\\\log m<\delta}}
\sqrt m\,V_{\log m}.\tag{WS-NX-004.11}$$

对每个 $q$，把有限几何和 $\sum_{k\log q<\delta}q^{k/2}V_{k\log q}$ 乘以 $I-\sqrt qV_{\log q}$，中间项逐项抵消，末项的延迟至少为 $\delta$，所以为零。各延迟交换；再按整数唯一分解展开各逆因子的乘积，恰为 $R_{\mathcal P,\delta}$。因此
$$B_{\mathcal P,\delta}R_{\mathcal P,\delta}
=R_{\mathcal P,\delta}B_{\mathcal P,\delta}=I,
\qquad\|R_{\mathcal P,\delta}\|\le C_{\mathcal P,\delta}.\tag{WS-NX-004.12}$$
这里只在有限区间使用严格零化的延迟，没有在全线使用系数增长的 Neumann 级数。

对 $v\in\mathscr V$，由其负半线支撑为零及真实 Euler 乘积展开，在 $0<y<\delta$ 有
$$((D_{\mathcal P}^{\rm E})^*v)(-L_{\mathcal P}+y)
=\frac{\mu(n_{\mathcal P})}{\sqrt{n_{\mathcal P}}}
 B_{\mathcal P,\delta}(v|_{(0,\delta)})(y).\tag{WS-NX-004.13}$$
具体地，左侧因子 $d\mid n_{\mathcal P}$ 的项是
$\mu(d)d^{-1/2}v(y-\log(n_{\mathcal P}/d))$。右侧令 $e=n_{\mathcal P}/d$，对应系数为
$\mu(n_{\mathcal P})\mu(e)\sqrt e/\sqrt{n_{\mathcal P}}=\mu(d)/\sqrt d$；过左端的项均因半线支撑而为零。这证明全部项的身份，未只保留首项。

WS-A3-007 经实际径向酉搬运，给限制 $\mathscr V\to H_\delta$ 的有界右逆 $\mathcal B_\delta$，$\|\mathcal B_\delta\|\le c_{e^\delta}^{-1/2}$。对任意 $w\in L^2(J)$，令 $w_0(y)=w(-L_{\mathcal P}+y)$，取
$$v=\mathcal B_\delta\big(\mu(n_{\mathcal P})\sqrt{n_{\mathcal P}}
 R_{\mathcal P,\delta}w_0\big),\qquad
h=(D_{\mathcal P}^{\rm E})^*v.\tag{WS-NX-004.14}$$
由 (WS-NX-004.12)—(WS-NX-004.13)，$h|_J=w$，且
$$\|h\|\le\sqrt{\beta_{\mathcal P}}\|v\|
\le\sqrt{n_{\mathcal P}\beta_{\mathcal P}}\,
C_{\mathcal P,\delta}c_{e^\delta}^{-1/2}\|w\|.\tag{WS-NX-004.15}$$
这是实际限制 $A:\operatorname{Ran}\widehat Q_{\mathcal P}\to L^2(J)$ 的有界右逆 $B$。由 $AB=I$，
$\|w\|^2=|\langle A^*w,Bw\rangle|\le\|A^*w\|\|B\|\|w\|$，故 $AA^*\ge\|B\|^{-2}I$。这里 $AA^*=R_J\widehat Q_{\mathcal P}R_J^*$，得到 (WS-NX-004.10)。

该下界使用真实普通正交投影和全部非酉范数。准确地，若 $T=(D_{\mathcal P}^{\rm E})^*|_{\mathscr V}$，则
$$\widehat G=T^*T
=Q_\infty D_{\mathcal P}^{\rm E}(D_{\mathcal P}^{\rm E})^*|_{\mathscr V},\qquad
\widehat Q_{\mathcal P}=T\widehat G^{-1}T^*,\tag{WS-NX-004.16}$$
其中 $\prod_{q\in\mathcal P}(1-q^{-1/2})^2I\le\widehat G\le\beta_{\mathcal P}I$。逆仅作用在 $\mathscr V$ 上；它并非全环境空间上的虚假逆，也不能把该投影换成非酉相似共轭。上面的右逆论证在这一普通正交投影上进行，(WS-NX-004.15) 明确支付 $\sqrt{\beta_{\mathcal P}}$。

现在对定理的 $\mathcal T=\mathcal P\cup\{p\}$ 使用 (WS-NX-004.10)。因为 $\log p>\delta$，满足 $\log m<\delta$ 的 $\mathcal T$-smooth 整数不含因子 $p$，从而 $C_{\mathcal T,\delta}=C_{\mathcal P,\delta}$。并且
$$J_{\mathcal T,\delta}\subset(-\infty,-L_{\mathcal P}),$$
所以背景投影 $\widehat Q_{\mathcal P}$ 在这个带上的压缩为零。对全部支撑在 $J_{\mathcal T,\delta}$ 的 $g$ 得
$$\gamma\|g\|^2\le\langle g,\widehat\Delta g\rangle\le\|g\|^2.\tag{WS-NX-004.17}$$
此外，$\widehat\Delta=P_{\ge-L_{\mathcal T}}\widehat\Delta P_{\ge-L_{\mathcal T}}$，且两个普通正交投影之差满足 $\|\widehat\Delta\|\le1$。

### 5.3 半线迹类及同源边缘恒等式

零延拓将 $H_0^1(I_a)$ 送入全线 $H^1$，其分布导数就是零延拓的 $u'$，无端点 delta。紧支撑的 $u,u'$ 均为 $L^1\cap L^2$，相应卷积为有界算子；不需要 $u'\in H^1$。

对任意支撑在 $[-a,a]$ 的 $v\in L^2$，直接算核得
$$\begin{aligned}
\|E_bA_vP_{\ge-L_{\mathcal T}}\|_{\mathfrak S_2}^2
&=\int_{x\le b}\int_{y\ge-L_{\mathcal T}}|v(x-y)|^2\,dy\,dx\\
&\le(b+L_{\mathcal T}+a)_+\|v\|_2^2
=(\delta/2+a)\|v\|_2^2.
\end{aligned}\tag{WS-NX-004.18}$$
事实上固定 $t=x-y\in[-a,a]$ 后，允许的 $y$ 区间长度为 $(b+L_{\mathcal T}-t)_+$。于是定理中的算子是两个 HS 因子夹有界算子：
$$E_bA_{u'}\widehat\Delta A_u^*E_b
=(E_bA_{u'}P_{\ge-L_{\mathcal T}})\widehat\Delta
 (P_{\ge-L_{\mathcal T}}A_u^*E_b),$$
其迹范数不超过 $(\delta/2+a)\|u'\|_2\|u\|_2$。这里没有循环任何未证明迹类的无穷半线单项。

令 $g_x(y)=\overline{u(x-y)}$，$e_u(x)=\langle g_x,\widehat\Delta g_x\rangle$。全线 $H^1$ 的平移差商给强 $C^1$ 映射 $x\mapsto g_x\in L^2$，导数为 $g_x'(y)=\overline{u'(x-y)}$；导数连续性由 $u'$ 的 $L^2$ 平移连续性得到。因此
$$e_u'(x)=2\operatorname{Re}\langle g_x',\widehat\Delta g_x\rangle.\tag{WS-NX-004.19}$$
对 $x\le-L_{\mathcal T}-a$，行向量支撑于 $(-\infty,-L_{\mathcal T}]$，所以 $e_u(x)=0$。HS 乘积的核迹公式给
$$\operatorname{Tr}(E_bA_{u'}\widehat\Delta A_u^*E_b)
=\int_{-\infty}^b\langle g_x',\widehat\Delta g_x\rangle\,dx.\tag{WS-NX-004.20}$$
可先对中间有限秩截断用 Parseval 验证，再以 HS 范数收敛取极限；积分绝对收敛由 (WS-NX-004.18) 和 Cauchy–Schwarz 保证。它在 $x<-L_{\mathcal T}-a$ 为零。对 (WS-NX-004.19) 积分，便得到 (WS-NX-004.7)。

最后，选定 $b$ 时
$$\operatorname{supp}g_b\subset[b-a,b+a]
=[-L_{\mathcal T}+\delta/2-a,-L_{\mathcal T}+\delta/2+a]
\Subset J_{\mathcal T,\delta},\qquad\|g_b\|_2=\|u\|_2.\tag{WS-NX-004.21}$$
以 (WS-NX-004.17) 用于该行向量，得到 (WS-NX-004.8)。窗口及素数没有依赖源的非零位置、相位或宇称。

### 5.4 真正 Fourier 对偶及普通质量延拓

对紧支撑 $v\in L^1$ 和每个 $f\in L^2$，$t\mapsto v(t)\tau_tf$ 是 $L^2$ 值 Bochner 可积函数，范数积分至多 $\|v\|_1\|f\|_2$；其积分为卷积 $A_vf$。这是逐向量的强积分，不要求平移族在算子范数下 Bochner 可积。以有界酉算子共轭该强积分，并用 (WS-NX-004.1)，得
$$\mathcal FA_v\mathcal F=A_{\check v},\qquad
\check{(u')}=-(\check u)'.\tag{WS-NX-004.22}$$
对整个已证明迹类的算子作酉共轭，得到 (WS-NX-004.9)。负号来自导数与反射的次序；不因 $u$ 为偶函数而删除。

真实 $Q_{\mathcal P}$、$\mathcal F$ 均保持实结构，故 $\widehat\Delta$ 与共轭交换。令线性等距映射 $T_bu(y)=u(b-y)$，则
$$\langle g_b,\widehat\Delta g_b\rangle
=\langle T_bu,\widehat\Delta T_bu\rangle.$$
因此 $H=\frac12T_b^*\widehat\Delta T_b$ 是 $L^2(I_a)$ 上有界自伴算子，并满足
$$\frac\gamma2I\le H\le\frac12I,\qquad
\mathcal O[u]=\langle u,Hu\rangle,\qquad
|\mathcal O[u]-\mathcal O[v]|
\le\tfrac12(\|u\|_2+\|v\|_2)\|u-v\|_2.\tag{WS-NX-004.23}$$
这证明唯一普通质量延拓及其稳定性。没有先从含 $u'$ 的迹定义假定普通质量有界；有界性由已证边缘身份取得。定理得证。□

### 5.5 与既有窗口族、完整算术和直接 GAP1 的接口

单素数空背景是本定理的特例：$\mathcal P=\varnothing$、$\delta=2a+1$ 时，
$$\gamma=\frac{c_{e^{2a+1}}}{p(1+p^{-1/2})^2},\qquad
b=-\log p+a+1/2.$$
一般背景版本则允许事先纳入原窗口所有有效素数。任意有限宽度边界压缩、同源导数的迹类完成及边缘质量身份共同形成一个命题；原 B014 的首项压缩不是另一个新命题。

| 结构 | 原 B 交换子族 | 本节新观测 |
|---|---|---|
| 实际标量 | $\operatorname{Tr}(A_v[Q_S,E_b]A_u^*)$ 的 Euler 差 | 输出截断的 $\operatorname{Re}\operatorname{Tr}(E_bA_{u'}\widehat\Delta A_u^*E_b)$ |
| 密度 | B001 §2.1 的输入列反对称差 $j_S$ | 同源行向量质量的导数 $e_u'/2$ |
| 窗口 | 原输入交换子窗口 | 真正 Fourier 对偶的输出半线窗口 |
| 零性或分离 | 实对角先验恒零；B011/B015 允许选择源 | 同一参数对每个预定非零源有普通质量正下界 |

[WS-B-001 §2.1](../../SOURCES.md#euler) 的窗口密度及两端消失不等于 (WS-NX-004.7)；[WS-B-002](../../SOURCES.md#euler) 的实对角恒零也不作用于这里的导数交叉迹。B006 的实际图预算与 B009 的交换子迹类探针均没有给出本节输出边缘身份。本定理没有证明旧 $c_{S,b}(u,u')$ 的固定源分离，也不将旧 B008 的充分证书标记为已实现。

对完整算子的实际正则底方向，既有 [MT 接口](../../SOURCES.md#euler) 及 [GAP1 与固定参数结构](../../SOURCES.md#euler) 给出准确消费者：排除 $E_a\cap\mathcal R_a$ 的非零元只先给该参数底单重；覆盖全部 $a>7/20$ 后，连同局部偶锚点与全局连续性得到 GAP1。本定理已证明
$$u\in E_a\cap\mathcal R_a,\quad\|u\|_2=1
\quad\Longrightarrow\quad\mathcal O_{\mathcal P,p,a,\delta}[u]\ge\gamma/2>0.\tag{WS-NX-004.24}$$
这是对新观测的固定源分离，实际正则资格沿用 [WS-A3-206](../../SOURCES.md#euler)，不要求 $u'\in H^1$。若另有完整临界身份强制同一观测为零，或给出严格小于该下界的上界，才可形成矛盾。本节没有建立这种身份；原本征关系及 $u,u'$ 同属底空间本身并不使任意 Sonin/Fourier 交叉迹为零。

还有一个必须保留的作用域障碍。新增 $p>e^\delta>e^{2a}$ 的全部正次幂平移，在原有限窗自相关中均因支撑不交而为零。因此 [MP-C8 的完整单通道响应](../../SOURCES.md#euler) 对该通道给严格零响应，其他有效素数及双极点完整保留；然而 (WS-NX-004.8) 的物理耦合观测仍严格为正。有限窗 conductor 对超阈值通道不可见，不能据此删除真正 Fourier 对偶窗可见的边缘质量。将临界比较合同换参考，或使用这个零响应本身，均未支付新观测的临界消失。

本命题不使用 H-GAP1、H-NX、RH、Quasi-RH 或 MP2/QGD；不改变完整 Weil 型、谱中心或算术项，也不由新观测的分离宣布 GAP1 已闭合。


## 6. WS-NX-008：真实半局部 Fourier 的同源位置矩与完整方差缺陷

<a id="ws-nx-008"></a>

本节将完整 Weil 算子的同一个实际正则本征源及其导数送入真正半局部 Fourier，支付强作用域后，得到位置一阶矩及精确二阶矩。纯反射宇称源的对偶正密度以真实本征值为均值；其方差由原窗口位置矩、两个极点矩的正平方和、有限位 conductor 的完整越窗平方组成。该身份给同源的有限窗—对偶窗尾控制，不把一般观测正性或换参考合同改称临界消失。

### 6.1 完整对象与实际同源命题

固定 `a>0`、`I_a=(-a,a)`。全线 Hilbert 空间使用普通 `L²(R,dx)`，`X` 表示乘以 `x`，`U=ũ` 为零延拓。原完整算子是

\[
q_a=q_{\infty,a}-\mathsf W_a+\pi_a,
\qquad
(\Pi_a u)(x)=\int_{-a}^a2\cosh((x-y)/2)u(y)\,dy,
\]

`A_a` 为该完整闭型的既定自伴表示算子；下文 `Π_a` 是第二式给出的有界强算子，`π_a` 是其 Hermitian 型。记

\[
M_\pm(u)=\int_{-a}^ae^{\pm y/2}u(y)\,dy,
\qquad
\pi_a[u]=\langle u,\Pi_a u\rangle.
\tag{WS-NX-008.1}
\]

选择任意固定有限素数集 `P`，包含所有 `q≤e^{2a}`。它可包含更多素数。令

\[
m_P(t)=m_\infty(t)
-2\sum_{q\in P}\sum_{k\ge1}(\log q)q^{-k/2}\cos(kt\log q),
\quad C_P=m_P(D).
\tag{WS-NX-008.2}
\]

每个有限 `P` 的全线级数以算子范数绝对收敛；在原窗口配对中超过 `2a` 的位移才因支撑不交消失。记真正半局部 Fourier 为 `F_P`，其对数 Fourier 表示为

\[
\widehat{F_PV}(t)=S_P(t)\widehat V(-t),\qquad
S_P(t)=\frac{L_P(1/2-it)}{L_P(1/2+it)},
\]

\[
L_P(s)=\pi^{-s/2}\Gamma(s/2)
\prod_{q\in P}(1-q^{-s})^{-1},
\qquad i\overline{S_P}S_P'=m_P.
\tag{WS-NX-008.3}
\]

`F_P` 是普通质量上的酉对合，不是非酉 Sonin 搬运。半局部辅助算子 MP2 的 `du` 质量未进入此定义。

对任意 `v∈L²(I_a)`，定义真正有限位 conductor 的越窗作用 `R_{P,a}v`：在 `|x|>a` 上

\[
\begin{aligned}
(R_{P,a}v)(x)={}&-\int_{-a}^a\nu(|x-y|)v(y)\,dy\\
&-\sum_{q\in P}\sum_{k\ge1}(\log q)q^{-k/2}
 \{V(x+k\log q)+V(x-k\log q)\},
\end{aligned}
\tag{WS-NX-008.4}
\]

在内部置零，其中 `V=ι_a v`、`ν(s)=e^{-s/2}/(1-e^{-2s})`。这保留 `P` 的全部正次幂，不能按内部阈值截断。它是明确的有界映射 `L²(I_a)→L²(R\I_a)`，并记

\[
K_P=2\sqrt2\,\pi
+2\sum_{q\in P}\frac{\log q}{\sqrt q-1},
\qquad\|R_{P,a}v\|_2\le K_P\|v\|_2.
\tag{WS-NX-008.5}
\]

这里采用 `ν(s)≤2/s` 的保守常数；不声称对增长 `P` 一致。

**定理 WS-NX-008（同源 Fourier 位置矩与完整方差缺陷）。** 设

\[
0\ne u\in\ker(A_a-\theta)\cap\mathcal R_a,
\qquad \theta\in\mathbb R,
\qquad h=F_PU.
\]

则 `h∈H¹(R)`，`h′=−F_PU′`，且 `h,h′∈D(X)`。定义

\[
\rho_u(x)=|U'(x)|^2+\tfrac14|U(x)|^2,
\quad \rho_h(x)=|h'(x)|^2+\tfrac14|h(x)|^2,
\quad N_u=\int\rho_u=\int\rho_h>0.
\tag{WS-NX-008.6}
\]

同一个实际源及其导数满足

\[
\boxed{\int_{\mathbb R}x\rho_h(x)\,dx
=\theta N_u-\int_{I_a}x\rho_u(x)\,dx,}
\tag{WS-NX-008.7}
\]

以及更强的二阶身份

\[
\boxed{\begin{aligned}
\int_{\mathbb R}(x-\theta)^2\rho_h(x)\,dx
={}&\int_{I_a}x^2\rho_u(x)\,dx\\
&+\sinh a\bigl(|M_+(u)|^2+|M_-(u)|^2\bigr)\\
&+\|R_{P,a}u'\|_2^2+\tfrac14\|R_{P,a}u\|_2^2.
\end{aligned}}
\tag{WS-NX-008.8}
\]

特别，若 `u` 具有纯反射宇称，则 `ρ_u` 偶，故概率测度 `dμ_h=ρ_h dx/N_u` 的均值恰为真实本征值 `θ`，其方差等于 (WS-NX-008.8) 右边除以 `N_u`。所有项均为实际完整本征源上的量；`θ=ε_a` 的底部消费不需要 H-GAP1。

它还给出独立于未知向量、独立于 `θ` 的量化上界

\[
\frac1{N_u}\int(x-\theta)^2\rho_h(x)\,dx
\le V_{a,P}:=a^2+K_P^2+
\frac{16a^2\sinh^2a}{\pi^2+a^2}.
\tag{WS-NX-008.9}
\]

因而所有 `T>0` 有

\[
\int_{|x-\theta|\ge T}\rho_h(x)\,dx
\le\frac{V_{a,P}}{T^2}N_u.
\tag{WS-NX-008.10}
\]

这不是 `O[u]≤C(q_a[u]−ε‖u‖²)` 型通用强预算；它只作用于实际正则本征对，并控制真实 Fourier 变换后的二阶位置矩。

### 6.2 有限位越窗算子的全部项与界

[WS-A3-211](../../SOURCES.md#euler) 已证明阿基米德全线作用的外部核正是 `−ν(|x−y|)`。对 `s>0`，由 `e^{2s}≥1+2s` 得

\[
s\nu(s)=s e^{-s/2}\left(1+\frac1{e^{2s}-1}\right)
\le(s+\tfrac12)e^{-s/2}.
\]

右侧在 `s=3/2` 取最大值 `2e^{−3/4}<2`，故 `ν(s)≤2/s`。把右侧外区写成 `s=x−a>0`、`t=a−y∈(0,2a)`，核由 `2/(s+t)` 控制。Carleman 加权 Schur 恒等式

\[
\int_0^\infty\frac{t^{-1/2}}{s+t}\,dt=\pi s^{-1/2}
\]

给每侧范数至多 `2π`，两侧输出支撑不交，合并范数至多 `2√2π`。每个双向平移项范数至多其两项系数之和，故

\[
\sum_{q\in P}\sum_{k\ge1}2(\log q)q^{-k/2}
=2\sum_{q\in P}\frac{\log q}{\sqrt q-1}<\infty.
\]

这证明 (WS-NX-008.4)—(WS-NX-008.5) 的有界性与全级数算子范数收敛。最初在光滑紧源上识别为 `(I−M_{1_{I_a}})C_PV`，再用外部有界估计及分布连续性延拓到全部 `L²` 源。没有先对一般 `L²` 源宣称全线 `C_PV∈L²`，只有外部部分获得该延拓。

对 `v∈D(A_a)`，WS-A3-211 给 `m∞(D)V∈L²(R)`；有限位全线平移扰动有界，因此 `C_PV∈L²`。因为 `P` 包含原窗全部有效素数，内部精确等于

\[
\mathbf1_{I_a}C_PV=\widetilde{A_av-\Pi_av},
\qquad (I-\mathbf1_{I_a})C_PV=R_{P,a}v.
\tag{WS-NX-008.11}
\]

两个 pole 全部留在内部 `Π_a`；该等式没有把有限位外部作用冒认为完整所有素数的外部 Weil 场。

### 6.3 从共同测试域到实际源的真正 Fourier 域身份

设 `V∈D(X)∩D(C_P)`。在对数 Fourier 变量中，`Vhat∈H¹(R)`，`m_P Vhat∈L²`。`S_P` 光滑、模为一，且 `S_P′=−i m_PS_P`。因此产品 `S_P(t)Vhat(−t)` 的弱导数为

\[
S_P'(t)\widehat V(-t)-S_P(t)\widehat V'(-t)\in L^2.
\]

产品公式可先在紧区间用 Sobolev 乘法验证，再利用两个显示项的全线 `L²` 资格拼接。由于 `m_P` 为实偶函数，得到

\[
F_PV\in D(X),\qquad XF_PV=F_P(C_PV-XV).
\tag{WS-NX-008.12}
\]

这就是 [MP-C6 的 conductor 身份](../../SOURCES.md#euler)在所需强域上的准确延拓；没有据测试域身份直接假定无界字面和自伴。

对本定理的 `U`，紧支撑给 `U∈D(X)`，实际本征域与 (WS-NX-008.11) 给 `U∈D(C_P)`。既有 [一次导数传递](../../SOURCES.md#euler) 给 `u′∈D(A_a)` 且 `A_au′=θu′`，又 `U′` 是其零延拓，仍紧支撑。因此同样有 `U′∈D(X)∩D(C_P)`。另一方面，在 Fourier 变量中直接乘 `it`，得

\[
\partial_xF_PU=-F_PU'.
\tag{WS-NX-008.13}
\]

于是 `h∈H¹`，`h,h′∈D(X)`。这里没有用 `u′∈H¹`，也没有用任意二阶 Sobolev 提升。故下文的一、二阶位置积分均绝对有定义。

### 6.4 一阶矩与两极点的准确消去

由 (WS-NX-008.12)、酉性及 `C_P` 的内部身份，对 `v=u,u′` 分别有

\[
\theta\|v\|_2^2
=\langle V,XV\rangle
+\langle F_PV,XF_PV\rangle+\pi_a[v].
\tag{WS-NX-008.14}
\]

零端点分部积分给 `M_±(u′)=∓M_±(u)/2`，由原两极点的完整表达，

\[
\pi_a[u']= -\tfrac14\pi_a[u].
\tag{WS-NX-008.15}
\]

将 `v=u′` 的 (WS-NX-008.14) 与 `v=u` 的四分之一相加，并用 (WS-NX-008.13)，得到 (WS-NX-008.7)。这一线性极点消去沿用 [WS-A3-010 的完整导数能量身份](../../SOURCES.md#euler)。下文二阶矩还保留极点平方，不能由线性相消将其删去。

### 6.5 二阶矩及正的完整缺陷

将 (WS-NX-008.12) 减去 `θF_PU`，再用 (WS-NX-008.11) 和本征身份，可得完整强等式

\[
(X-\theta)h
=F_P\{-\widetilde{Xu+\Pi_au}+R_{P,a}u\}.
\tag{WS-NX-008.16}
\]

其中两项在变换前分别支持内部和外部，所以普通质量中严格正交。由酉性，

\[
\|(X-\theta)h\|_2^2
=\|Xu+\Pi_au\|_2^2+\|R_{P,a}u\|_2^2.
\tag{WS-NX-008.17}
\]

对 `u′` 用同一身份；因 `h′=−F_PU′`，平方范数不变，得到

\[
\|(X-\theta)h'\|_2^2
=\|Xu'+\Pi_au'\|_2^2+\|R_{P,a}u'\|_2^2.
\tag{WS-NX-008.18}
\]

剩下须证明内部两项的交叉部分确实全部相消。令 `w=Π_a u`。原双 pole 给光滑函数

\[
w(x)=e^{x/2}M_-(u)+e^{-x/2}M_+(u),
\quad w'=\Pi_a u',\quad w''=\tfrac14w.
\tag{WS-NX-008.19}
\]

只用 `u(±a)=0`，一次分部积分得

\[
\begin{aligned}
\operatorname{Re}\langle Xu',w'\rangle
+\tfrac14\operatorname{Re}\langle Xu,w\rangle
&=-\operatorname{Re}\langle u,w'\rangle.
\end{aligned}
\]

而 `Π_a` 自伴与零端点积分分部给

\[
\langle u,w'\rangle=\langle u,\Pi_au'\rangle
=\langle\Pi_au,u'\rangle
=-\langle w',u\rangle,
\]

因此其实部为零。这对复值源亦成立，并非额外假定源为实或纯宇称。于是

\[
\begin{aligned}
\|Xu'+\Pi_au'\|^2+\tfrac14\|Xu+\Pi_au\|^2
={}&\int_{I_a}x^2\rho_u(x)\,dx\\
&+\|w'\|^2+\tfrac14\|w\|^2.
\end{aligned}
\tag{WS-NX-008.20}
\]

逐点计算 (WS-NX-008.19) 的两个平方，混合指数项相消，得到

\[
|w'(x)|^2+\tfrac14|w(x)|^2
=\tfrac12\{e^x|M_-(u)|^2+e^{-x}|M_+(u)|^2\}.
\]

在 `I_a` 积分后恰为

\[
\|w'\|^2+\tfrac14\|w\|^2
=\sinh a\bigl(|M_-(u)|^2+|M_+(u)|^2\bigr).
\tag{WS-NX-008.21}
\]

将 (WS-NX-008.20)—(WS-NX-008.21) 代入 (WS-NX-008.17)—(WS-NX-008.18) 的加权和，得到 (WS-NX-008.8)。这一步显示原双 pole 并未从几何转移中丢失：它只在线性矩中消去，二阶矩中留下正的实际双矩平方。

### 6.6 统一方差及尾界

第一项不超过 `a²N_u`，外部两项由 (WS-NX-008.5) 不超过 `K_P²N_u`。又 `‖e^{±x/2}‖²=2sinh a`，故

\[
\sinh a(|M_-|^2+|M_+|^2)\le4\sinh^2a\,\|u\|_2^2.
\]

Dirichlet Poincaré 给

\[
N_u\ge\left(\frac{\pi^2}{4a^2}+\frac14\right)\|u\|_2^2,
\]

因此 pole 项不超过 `16a²sinh²a/(π²+a²)·N_u`。三项相加得 (WS-NX-008.9)，在集合 `|x−θ|≥T` 上用 `(x−θ)²≥T²` 得 (WS-NX-008.10)。整个证明完成。

### 6.7 完整所有素数外场与有限位残差的精确差别

`R_{P,a}` 是为真正有限位酉 Fourier 服务的外部 conductor，不是 WS-A3-118 的全部素数外场 `D_U`。两者在 `|x|>a` 上的精确关系是

\[
\begin{aligned}
D_U(x)={}&R_{P,a}u(x)
-\sum_{q\notin P}\sum_{k\ge1}(\log q)q^{-k/2}
 \{U(x+k\log q)+U(x-k\log q)\}\\
&+e^{x/2}M_-(u)+e^{-x/2}M_+(u).
\end{aligned}
\tag{WS-NX-008.22}
\]

每个固定紧外区间上未入 `P` 的和实际上有限；整半线不能删去。右边的两个指数项不是全线 `L²` 向量，不能分别把它们送入 (WS-NX-008.8) 的 Hilbert 范数。定理使用的内部 `Π_a` 则有完整有限窗支撑，故二阶矩身份合法。

这既支付原有限窗完整算子的全部有效 prime/pole，也明确保留通往 N2 全外场的额外缺陷。没有把有限位傅里叶模型直接等同全零点商，也没有用有限位谱的实性排除所有 ζ 零点。

### 6.8 与 WS-NX-004 的同源连接及缺陷

这里固定 [WS-NX-004](#ws-nx-004) 的背景 `P`、新增 `p`、总集 `T=P∪{p}` 和其端点 `b`，并假定 `P` 包含全部有效素数。真实 Euler 搬运 `D_T^E` 在全线普通径向空间上是有界可逆正规算子。令

\[
\Phi_T=D_T^E\big((D_T^E)^*\big)^{-1}.
\tag{WS-NX-008.23}
\]

它是普通酉 Euler 相位，且真正有限位 Fourier 满足

\[
F_T=\Phi_T\mathcal F.
\tag{WS-NX-008.24}
\]

此式直接由 (WS-NX-008.3) 与有限 Euler 乘子验证；不是把 `D_T^E` 当酉。设源 `u` 为实纯宇称，`h=F_TU`。WS-NX-004 的 `g_b(y)=u(b-y)` 经真正 `Fcal` 后为 `±τ_{−b}Fcal U`。又 WS-NX-004 的旧背景压缩在该边界源上精确为零，故已有观测得到同源表示

\[
\boxed{2\mathcal O_{P,p,a,\delta}[u]
=\|Q_T\tau_{-b}\Phi_T^{-1}h\|_2^2.}
\tag{WS-NX-008.25}
\]

证明只用 `Q_T` 是真实普通正交投影、`Fcal` 酉、`Fcal τ_b=τ_{−b}Fcal` 和 (WS-NX-008.24)。所有量作用于同一原 `u`，没有新选测试源。

但是 `Q_T` 只在其原坐标中有正半线支撑，且 Euler 相位不能从半线截断中无代价移出。令 `H_b=M_{[b,∞)}`，因为 `Q_T≤H_0`，由 (WS-NX-008.25) 至多得到

\[
\sqrt{2\mathcal O[u]}
\le\|H_b\Phi_T^{-1}h\|_2
\le\|H_bh\|_2+\|[H_b,\Phi_T^{-1}]h\|_2.
\tag{WS-NX-008.26}
\]

新定理的 (WS-NX-008.10) 控制以 `θ` 为中心的尾；它不控制删除了最后交换缺陷的错误表达。并且 WS-NX-004 的 `b=−L_T+δ/2` 通常在真实谱中心的左侧，`H_bh` 是右侧大部分质量，而非自动很小的右远尾。故即使付完 (WS-NX-008.26) 中的交换缺陷，也不能不检查窗口方向和尺度便套用尾界完成吸收。

超阈值新增素数的内部 conductor 响应仍严格为零，而这里的 `Φ_T`、`F_T`、`R_{T,a}` 以及新观测均保留其作用。不能把零内部响应偷换成 (WS-NX-008.25) 为零。

本定理适用于任意实际本征值，底部应用取同一个真实中心 $\theta=\varepsilon_a$。实际正则空间保持反射与实结构，因此存在非零正则底方向时可选非零实纯宇称方向，应用均值和方差结论；一般复源或混合宇称源则保留 (WS-NX-008.7) 的原窗口一阶矩。定理不使用 H-GAP1、H-NX、RH、Quasi-RH 或 MP2/QGD，也没有证明 WS-NX-004 的临界消失、完整外场为零或 GAP1。


## 7. WS-NX-012：新增 Euler 通道的精确半线输运与归一化 Sonin 边缘响应

<a id="ws-nx-012"></a>

[WS-NX-004](#ws-nx-004) 已使同一个预定源在真正 Fourier 对偶边缘上可检测；[WS-NX-008](#ws-nx-008) 已把实际本征导数对送入真正半局部 Fourier，并支付其位置矩。本节解决两者之间一个尚未支付的参数问题：新增素数趋于无穷时，Euler 酉相位、半线交换子与正的边缘响应分别有多大。结论是一个完整通道定理。相位趋近恒等的尺度为 $p^{-1/2}$，未归一化正观测的尺度为 $p^{-1}$；乘以 $p$ 后，真实投影的观测在算子范数中趋于一个固定、严格正的背景压缩。证明保留非酉搬运的真实 Gram 逆，不把正交投影改成相似共轭。

### 7.1 对象、命题与实际本征源接口

采用 §5—6 的普通径向 Hilbert 空间 $H=L^2(\mathbb R,dx)$、平移 $(\tau_t f)(x)=f(x-t)$、真实物理 Fourier 对合 $\mathcal F$、真实 Sonin 投影 $Q_P$ 和 $\widehat Q_P=\mathcal FQ_P\mathcal F$。$P$ 是任意固定有限素数集，允许为空。取 $a>0$、$\delta>2a$，记
\[
 c=-L_P+\delta/2,\qquad
 (T_cu)(x)=u(c-x),\qquad
 Q=\widehat Q_P,\quad V=\operatorname{Ran}Q,\quad
 B=QT_c:L^2(I_a)\longrightarrow V.
 \tag{WS-NX-012.1}
\]
这里及以下区间函数均先零延拓；$T_c$ 是复线性等距映射。令
\[
 \kappa=\frac{c_{e^\delta}}{n_P\beta_P C_{P,\delta}^2}>0.
 \tag{WS-NX-012.2}
\]
这些常数与符号严格沿用 (WS-NX-004.2)—(WS-NX-004.4)，特别 $c_{e^\delta}$ 是实际普通 Sonin 外环压缩常数。§5.2 的 (WS-NX-004.10) 已证明
\[
 \kappa I\le B^*B\le I.
 \tag{WS-NX-012.3}
\]
空背景时 $n_P=\beta_P=C_{P,\delta}=1$、$L_P=0$、$Q=Q_\infty$、$\kappa=c_{e^\delta}$，同一已证压缩覆盖该情形。

对任意新增素数 $p\notin P$、$t=\log p>\delta$，置
\[
 r=p^{-1/2},\quad T=P\cup\{p\},\quad b_p=c-t,
 \quad A_p=I-r\tau_{-t},
\]
\[
 K_p=(1+r^2)I_V-r\,Q(\tau_t+\tau_{-t})|_V,
 \qquad \eta(r)=\frac{2r-r^2}{(1-r)^2}.
 \tag{WS-NX-012.4}
\]
$K_p$ 只在固定闭子空间 $V$ 上求逆。另记新增单素数酉相位
\[
 \Phi_p=(I-r\tau_t)(I-r\tau_{-t})^{-1},\qquad U_p=\Phi_p^{-1}.
 \tag{WS-NX-012.5}
\]
$H_b=M_{[b,\infty)}$，$L_b=I-H_b$。对 $v\in H$ 定义两个普通 $L^2(0,t)$ 值的边缘算子
\[
 (E^+_{b,t}v)(s)=v(b+s),\qquad
 (A^-_{b,t,r}v)(s)=\sqrt{1-r^2}
       \sum_{j=0}^{\infty}r^jv(b+s-(j+1)t),\quad 0<s<t.
 \tag{WS-NX-012.6}
\]
第二个和按 $L^2(0,t)$ 收敛；不要求点值、连续性或端点迹。

**定理 WS-NX-012（新增 Euler 通道的精确输运和固定背景极限）。** 上述全部固定参数及全部新增素数满足：

1. **半线交换缺陷具有精确普通质量公式。** 对所有 $v\in H$、所有 $b\in\mathbb R$，
\[
 \boxed{\|[H_b,U_p]v\|_2^2
 =r^2\bigl(\|E^+_{b,t}v\|_{L^2(0,t)}^2
              +\|A^-_{b,t,r}v\|_{L^2(0,t)}^2\bigr).}
 \tag{WS-NX-012.7}
\]
因此 $\|[H_b,U_p]\|=r$；同样 $\|[H_b,\Phi_p]\|=r$。这些交换子一般不为零；小量是新增通道的 $r$，并非固定背景全部通道之和自动趋零。

2. **同一真实 Sonin 观测有精确 Gram 表达。** 记 $\mathcal O_p=\mathcal O_{P,p,a,\delta}$ 为 §5 的观测，并在 $L^2(I_a)$ 上采用其已证明的边缘式延拓。则
\[
 \boxed{2p\,\mathcal O_p[u]=\langle Bu,K_p^{-1}Bu\rangle,
          \qquad u\in L^2(I_a).}
 \tag{WS-NX-012.8}
\]
特别，令 $\mathsf H_p=B^*K_p^{-1}B$，则
\[
 \frac1{(1+r)^2}B^*B\le\mathsf H_p
       \le\frac1{(1-r)^2}B^*B,
 \qquad
 \|\mathsf H_p-B^*B\|\le\eta(r).
 \tag{WS-NX-012.9}
\]
这给 $\mathsf H_p\to B^*B\ge\kappa I$ 的算子范数极限，不仅是逐个源的标量极限。全部源同时满足
\[
 \frac{\kappa}{2p(1+r)^2}\|u\|_2^2
 \le\mathcal O_p[u]
 \le\frac1{2p(1-r)^2}\|u\|_2^2.
 \tag{WS-NX-012.10}
\]

3. **归一化投影响应本身稳定恢复同一个源。** 置
\[
 \mathsf R_p=\sqrt p\,\widehat Q_T\tau_{-t}T_c.
\]
则
\[
 \mathsf R_p=-A_pK_p^{-1}B,\qquad
 \|\mathsf R_p+B\|
 \le\frac{3r-r^2}{(1-r)^2},
 \quad
 \frac{\sqrt\kappa}{1+r}\|u\|_2
 \le\|\mathsf R_pu\|_2\le\frac1{1-r}\|u\|_2.
 \tag{WS-NX-012.11}
\]
固定背景恢复算子 $\mathsf L=(B^*B)^{-1}B^*$ 满足
\[
 \mathsf LB=I,
 \qquad
 \|-\mathsf L\mathsf R_p-I\|
 \le\kappa^{-1/2}\frac{3r-r^2}{(1-r)^2}\longrightarrow0.
 \tag{WS-NX-012.12}
\]
这里的逆均作用在明确的闭空间上；无需选取未知源，也不假定有限维。

4. **实际本征导数对的真正 Fourier 输运与同源正量级。** 此项进一步要求 $P$ 包含全部 $q\le e^{2a}$ 的素数，并取
\[
 u\in\ker(A_a-\theta)\cap\mathcal R_a,\qquad
 U=\widetilde u,\quad h_P=F_PU,\quad h_T=F_TU,
 \quad N_u=\|u'\|_2^2+\tfrac14\|u\|_2^2.
 \tag{WS-NX-012.13}
\]
这里 $A_a$ 始终是保留阿基米德、全部有效素数幂和双极点的完整算子。定义
\[
 \|f\|_\rho^2=\|f'\|_2^2+\tfrac14\|f\|_2^2,
 \qquad
 \|f\|_{\rho,X-\theta}^2
 =\|(X-\theta)f'\|_2^2+\tfrac14\|(X-\theta)f\|_2^2.
 \tag{WS-NX-012.14}
\]
则 $h_T=\Phi_ph_P$，且
\[
 \|h_T-h_P\|_\rho\le2r\sqrt{N_u},
\]
\[
 \|h_T-h_P\|_{\rho,X-\theta}
 \le2r\|h_P\|_{\rho,X-\theta}
       +\frac{2tr}{1-r}\sqrt{N_u}
 \le\left(2r\sqrt{V_{a,P}}+\frac{2tr}{1-r}\right)\sqrt{N_u}.
 \tag{WS-NX-012.15}
\]
$V_{a,P}$ 是 (WS-NX-008.9) 的固定背景常数，不依赖新增 $p$、未知向量或 $\theta$。这给新增素数趋于无穷时同一个源的加权位置收敛，速率至多 $O_{a,P}(p^{-1/2}\log p)$。对边缘二次型的同一个导数对，更有
\[
 2p\{\mathcal O_p[u']+\tfrac14\mathcal O_p[u]\}
 \longrightarrow \|Bu'\|_2^2+\tfrac14\|Bu\|_2^2\ge\kappa N_u,
 \tag{WS-NX-012.16}
\]
误差绝对值至多 $\eta(r)N_u$。式中 $\mathcal O_p[u']$ 只用已经获得的 $L^2$ 边缘式定义，不给 $u'$ 添加未证 $H^1$ 资格，也不用含 $u''$ 的迹表达。

所有结论无条件，不使用 H-NX、H-GAP1、RH、Quasi-RH 或 MP2/QGD。背景 $P,a,\delta$ 固定；(WS-NX-012.9)—(WS-NX-012.16) 对新增 $p$ 的一致性不等于对增长背景 $P$ 的一致性。该命题使特定“令超阈值素数趋于无穷以获得观测消失”的尝试可被准确判定：$\mathcal O_p\to0$ 对整个环境源空间都成立，实际有用的消失必须至少控制 $p\mathcal O_p$；后者恰趋于严格正的同源背景量。

### 7.2 单素数半线交换子的完整纤维计算

由 $0<r<1$，$(I-r\tau_t)^{-1}=\sum_{k\ge0}r^k\tau_{kt}$ 在全线算子范数绝对收敛。乘以 $I-r\tau_{-t}$ 并逐项抵消，得到
\[
 U_p=-r\tau_{-t}+(1-r^2)\sum_{k=0}^\infty r^k\tau_{kt}.
 \tag{WS-NX-012.17}
\]
这是真实酉相位的完整级数，不是舍去正次幂的近似。酉性也可从两个交换正规因子的 Fourier 乘子互为共轭而直接验证。

按平移网格分解全线，定义酉映射
\[
 (\mathscr J_{b,t}v)(s)_n=v(b+s+nt),
 \qquad 0<s<t,\quad n\in\mathbb Z.
\]
由不交区间分割，$\|v\|_2^2=\int_0^t\sum_{n\in\mathbb Z}|v(b+s+nt)|^2ds$。在每个纤维上，$H_b$ 对应 $n\ge0$，$L_b$ 对应 $n\le-1$。以 $i,j\ge0$ 分别标记右侧指标 $i$ 和左侧指标 $-j-1$。由 (WS-NX-012.17)，右到左的唯一项来自 $-r\tau_{-t}$，只有 $i=j=0$ 时不为零。因此
\[
 (L_bU_pH_b)_{j,i}=-r\,\mathbf1_{j=0}\mathbf1_{i=0}.
\]
左到右的项要求延迟 $k=i+j+1$，故
\[
 (H_bU_pL_b)_{i,j}=(1-r^2)r^{i+j+1}
                   =r\alpha_i\alpha_j,
 \qquad \alpha_j=\sqrt{1-r^2}\,r^j,
 \quad\sum_{j\ge0}\alpha_j^2=1.
 \tag{WS-NX-012.18}
\]
两个纤维算子都是秩一，但原全线算子并非有限秩。无限和的纤维作用由算子范数收敛级数或 $\ell^2$ Cauchy–Schwarz 得到；特别 (WS-NX-012.6) 定义的 $A^-$ 是收缩算子。

$[H_b,U_p]=H_bU_pL_b-L_bU_pH_b$ 的两个输出落在正交半线。第一项的输出向量是 $r\alpha$ 乘以左侧与 $\alpha$ 的内积，第二项是 $r e_0$ 乘以右侧第零坐标。逐纤维取平方范数并积分，恰得 (WS-NX-012.7)。$E^+$ 只取右半线，$A^-$ 只取左半线，故右侧不超过 $r^2\|v\|_2^2$。任取非零 $v$ 支撑于 $(b,b+t)$，右侧恰为 $r^2\|v\|^2$，所以范数确为 $r$。由 $[H_b,U_p]^*=-[H_b,U_p^*]$，得到 $\Phi_p=U_p^*$ 的相同精确范数。

对固定有限背景 $P=\{q_1,\ldots,q_m\}$，设 $U_{q_j}=\Phi_{q_j}^{-1}$，$v_j=U_{q_{j+1}}\cdots U_{q_m}v$。逐因子交换恒等式与酉性给
\[
 \|[H_b,\Phi_P^{-1}]v\|_2
 \le\sum_{j=1}^m q_j^{-1/2}
 \left(\|E^+_{b,\log q_j}v_j\|_2^2
       +\|A^-_{b,\log q_j,q_j^{-1/2}}v_j\|_2^2\right)^{1/2},
\]
\[
 \|[H_b,\Phi_P^{-1}]\|
 \le\min\left(1,\sum_{q\in P}q^{-1/2}\right).
 \tag{WS-NX-012.19}
\]
一般上界 $1$ 来自相对于 $H_b\oplus L_b$ 的两个离对角块分别是酉算子的压缩，范数均不超过一。这给 (WS-NX-008.26) 中实际相位交换缺陷一个无额外正则性假设的可计算上界；它没有给背景增长时的小量。

### 7.3 真实投影、Gram 逆与归一化极限

实际 Euler 搬运的所有因子交换，且
\[
 \operatorname{Ran}\widehat Q_T
 =(D_T^{\rm E})^*\mathscr V
 =(I-r\tau_{-t})(D_P^{\rm E})^*\mathscr V=A_pV.
 \tag{WS-NX-012.20}
\]
$A_p$ 在全线有界可逆，$\|A_p\|\le1+r$，$\|A_pv\|\ge(1-r)\|v\|$。将 $W_p=A_p|_V:V\to H$ 视为到其闭像的单射，得
\[
 W_p^*=QA_p^*,\qquad W_p^*W_p=K_p,
 \quad (1-r)^2I_V\le K_p\le(1+r)^2I_V,
\]
\[
 \widehat Q_T=W_pK_p^{-1}W_p^*
             =A_pK_p^{-1}QA_p^*.
 \tag{WS-NX-012.21}
\]
最后一个式子以 $K_p^{-1}$ 只作用于 $V$ 为约定。为直接核实它是普通正交投影，右侧自伴，平方由 $W_p^*W_p=K_p$ 化为自身，像等于 $\operatorname{Ran}W_p$；故是该闭像的唯一正交投影。没有把 $A_pQA_p^{-1}$ 当成正交投影。

令 $g=T_cu$、$g_p=\tau_{-t}g=T_{b_p}u$。$g$ 支撑在
\[
 [c-a,c+a]\Subset(-L_P,-L_P+\delta).
\]
因为 $t>\delta$，$g_p$ 支撑于 $(-\infty,-L_P)$。而 $V\subset L^2([-L_P,\infty))$，故 $Qg_p=0$。由 $A_p^*=I-r\tau_t$，严格有
\[
 QA_p^*g_p=Q(\tau_{-t}g-rg)=-rBu.
 \tag{WS-NX-012.22}
\]
由于背景压缩在 $g_p$ 上为零，§5 的边缘恒等式与实结构给
\[
 2\mathcal O_p[u]
 =\langle g_p,(\widehat Q_T-\widehat Q_P)g_p\rangle
 =\langle QA_p^*g_p,K_p^{-1}QA_p^*g_p\rangle
 =r^2\langle Bu,K_p^{-1}Bu\rangle.
 \tag{WS-NX-012.23}
\]
若按原迹式使用 $\overline{u(b_p-\cdot)}$，真实投影与共轭交换，得到完全相同的实二次型。因此公式对复源也成立。原 $H_0^1$ 源先由 §5 证明等式，全部 $L^2$ 源由两侧有界二次型的唯一延拓得到。$r^2=1/p$ 给 (WS-NX-012.8)。

(WS-NX-012.21) 的谱夹逼给 $K_p^{-1}$ 的夹逼，并给
\[
 \|K_p^{-1}-I_V\|
 \le\max\left\{(1-r)^{-2}-1,\ 1-(1+r)^{-2}\right\}
 =\eta(r).
 \tag{WS-NX-012.24}
\]
其中第一个数不小于第二个：二者之差为 $2r^2(3-r^2)/(1-r^2)^2>0$。左、右乘 $B^*,B$，再用 $\|B\|\le1$，得 (WS-NX-012.9)。配合 (WS-NX-012.3)，得到 (WS-NX-012.10)。这一步既给增长新增素数时精确量级，也证明整个源球上的一致极限。

进一步由 (WS-NX-012.21)—(WS-NX-012.22)，
\[
 \sqrt p\,\widehat Q_Tg_p=-A_pK_p^{-1}Bu.
\]
而
\[
 \|(A_pK_p^{-1}-I_V)v\|
 \le\|(A_p-I)K_p^{-1}v\|+\|(K_p^{-1}-I_V)v\|
 \le\left(\frac r{(1-r)^2}+\eta(r)\right)\|v\|.
\]
这里 $I_V$ 在相减时指 $V$ 到 $H$ 的自然嵌入。得到 (WS-NX-012.11) 的向量极限；其双边范数界也由 $\|\mathsf R_pu\|^2=2p\mathcal O_p[u]$ 得到。

最后 $B^*B\ge\kappa I$ 保证其有界逆存在。$\mathsf L=(B^*B)^{-1}B^*$ 满足 $\mathsf LB=I$，且
\[
 \mathsf L\mathsf L^*=(B^*B)^{-1},\qquad\|\mathsf L\|\le\kappa^{-1/2}.
\]
于是 $-\mathsf L\mathsf R_p-I=-\mathsf L(\mathsf R_p+B)$，得到 (WS-NX-012.12)。这一步没有把单射直接误用为有界下界；所需下界明确来自已支付的真实背景压缩。

### 7.4 真正 Fourier 的位置域与新增通道的加权收敛

在普通对数 Fourier 变量 $\xi$ 中，单素数相位的乘子是
\[
 \phi_p(\xi)=\frac{1-r e^{-it\xi}}{1-r e^{it\xi}},\qquad |\phi_p|=1.
 \tag{WS-NX-012.25}
\]
$F_T=\Phi_pF_P$ 由 (WS-NX-008.3) 的完整 Euler 因子比值直接得到；这里只分出新增的一个因子，没有改变有限背景的全部素数幂。对 $z=e^{it\xi}$、$c_0=\cos(t\xi)$，
\[
 |\phi_p(\xi)-1|^2
 =\frac{4r^2(1-c_0^2)}{1+r^2-2rc_0}\le4r^2,
\]
因为分母减去 $1-c_0^2$ 为 $(c_0-r)^2$。在 $c_0=r$ 时取等号，故
\[
 \|\Phi_p-I\|_{H^s\to H^s}=2r
 \quad(s\in\mathbb R),
\]
\[
 \phi_p'(\xi)=2it\,\phi_p(\xi)
          \sum_{k\ge1}r^k\cos(kt\xi),
 \qquad \|\phi_p'\|_\infty=\frac{2tr}{1-r}.
 \tag{WS-NX-012.26}
\]
导数级数绝对一致收敛；上界由几何级数给出，并在 $t\xi\in2\pi\mathbb Z$ 取等号。

因此 $\Phi_p$ 保持 $D(X)$。具体地，对 $v\in D(X)$，$\widehat v\in H^1$，乘子及其导数有界，弱乘积法则给
\[
 X\Phi_pv=\Phi_pXv+i\phi_p'(D)v,
 \qquad
 \|(X-\theta)(\Phi_p-I)v\|_2
 \le2r\|(X-\theta)v\|_2+\frac{2tr}{1-r}\|v\|_2.
 \tag{WS-NX-012.27}
\]
该推导先用一维局部 Sobolev 乘积公式，再用显示的全线 $L^2$ 项支付域资格；不从测试函数上的形式交换直接推断强作用域。

对 (WS-NX-012.13) 的实际源，WS-NX-008 已证明 $h_P\in H^1$，$h_P,h_P'\in D(X)$，$\|h_P\|_\rho^2=N_u$，以及 $\|h_P\|_{\rho,X-\theta}^2\le V_{a,P}N_u$。因为 $\Phi_p$ 与弱导数交换，将 (WS-NX-012.26)—(WS-NX-012.27) 分别用于 $h_P'$ 和 $h_P/2$，然后在两分量 Hilbert 直和中用三角不等式，恰得到 (WS-NX-012.15)。没有用 $u'\in H^1$。由 $r\to0$、$tr\to0$，加权位置收敛成立。

(WS-NX-012.16) 是 (WS-NX-012.8)—(WS-NX-012.9) 对同一参数下的两个 $L^2(I_a)$ 向量 $u'$、$u/2$ 的应用。误差分别不超过 $\eta(r)\|u'\|^2$ 与 $\eta(r)\|u\|^2/4$，相加得到所述统一误差及严格正的同源极限。定理得证。□

### 7.5 对直接 GAP1 的准确意义与剩余条件

新增 $p>e^\delta>e^{2a}$ 的全部正次幂在原窗内部平移项中严格不可见；这一事实已由 WS-NX-004 §5.5 证明。现在 (WS-NX-012.8) 给出其真正 Fourier/Sonin 边缘仍然可见的准确量级，而 (WS-NX-012.15) 又证明同一实际源的真正 Fourier 像确实趋于固定背景像。两件事彼此相容，不能以后一收敛代替前一观测的归一化消失。

具体地，对非零实际正则底，取 $\theta=\varepsilon_a$，所有结论无须 H-GAP1，且
\[
 \lim_{p\to\infty}2p\mathcal O_p[u]
   =\|Bu\|^2\ge\kappa\|u\|^2>0.
 \tag{WS-NX-012.28}
\]
要从这一个通道族得到矛盾，尚需完整临界关系强制 $\mathcal O_p[u]=o(p^{-1})$、或给出归一化量严格小于该固定下界的估计。仅有 $\mathcal O_p[u]\to0$、$F_TU\to F_PU$、$\|[H_b,U_p]\|\to0$，乃至 (WS-NX-012.15) 的加权收敛，均未支付该条件。

对同源 Fourier 传递的具体半线估计，可将 (WS-NX-012.19) 直接代入 (WS-NX-008.26)，从而不再把 Euler 交换子作为未定义量。但 $b_p=c-\log p\to-\infty$，$H_{b_p}h_T$ 是右侧大部分质量，不能把它当作以 $\theta$ 为中心的右远尾。这个方向问题仍在；本节解决新增通道的相位、域、真实 Gram 和量级，不宣称已经得到临界消失或全参数 GAP1。


## 8. WS-NX-016：增长 Euler 背景的移动半线极限与同源普通质量恢复

<a id="ws-nx-016"></a>

WS-NX-008 支付每个有限 Euler 背景的真正 Fourier 位置域与二阶矩；WS-NX-012 支付固定背景上新增一个大素数的通道。本节考虑另一种不能由单素数小扰动直接得到的极限：背景同时包含所有 $p\le Y$，而 $Y\to\infty$。有限位 conductor 的左右外部作用在 $x=\pm(\log Y+y)$、质量尺度 $Y^{1/2}$ 下，趋于同一个源的单侧 Volterra 场。把实际源及其导数的两侧场合并，极限质量恰为原源普通质量的两倍，进而得到真正 Fourier 二阶位置矩的精确增长率。

本节使用 OpenAI 已证的无条件 Quasi-RH 定理，但只通过 [WS-NX-007.16](../../SOURCES.md#euler) 已证明的全参数累积素数误差。新增证明在于增长背景、移动截窗、所有正次幂、实际导数域和同源质量的共同支付。有限位 conductor 与含全部素数及双极点的完整外场始终分别处理。

### 8.1 对象、域、归一化与主要结论

固定 $a>0$、$I_a=(-a,a)$，普通质量为 $L^2(\mathbb R,dx)$，对数 Fourier 采用既定酉规范。算术截断参数记为 $Y$，以免与位置算子 $Xf(x)=xf(x)$ 混淆。令
\[
 Y\ge Y_a:=\max(2,e^{2a}),\qquad L=\log Y,
 \qquad P_Y=\{p:p\text{ 是素数},\ p\le Y\}.
 \tag{WS-NX-016.1}
\]
$F_{P_Y}$ 是 (WS-NX-008.3) 的真正有限位酉 Fourier，$R_{P_Y,a}$ 是 (WS-NX-008.4) 的实际外部 conductor。后者保留 $p\in P_Y$ 的**全部**正次幂 $p^k$，包括 $p^k>Y$；原窗内部置零。它不包含完整外场的无界外侧极点指数。

对 $v\in L^2(I_a)$，记 $V=\widetilde v$、$\check V(x)=V(-x)$，定义两个全线 $L^2(dy)$ 函数
\[
 (\mathscr T_Y^+v)(y)
  =Y^{-1/2}\mathbf1_{L+y>a}\,(R_{P_Y,a}v)(L+y),
\]
\[
 (\mathscr T_Y^-v)(y)
  =Y^{-1/2}\mathbf1_{L+y>a}\,(R_{P_Y,a}v)(-L-y).
 \tag{WS-NX-016.2}
\]
指示函数保留实际的左右外半线；这里不是把原窗边界静止在新的 $y=0$。定义全线 Volterra 算子
\[
 (\mathcal V f)(y)=\int_{-\infty}^0e^{z/2}f(y-z)\,dz
      =e^{y/2}\int_y^\infty e^{-s/2}f(s)\,ds.
 \tag{WS-NX-016.3}
\]
第一式按 $L^2$ 强积分定义，$\|\mathcal V\|_{2\to2}\le2$；对紧支撑输入两式几乎处处一致。其 Fourier 乘子是 $(1/2-i\xi)^{-1}$，故 $\mathcal V:L^2\to H^1$ 有界。置
\[
 \epsilon_Y=Y^{-1/8}\log^2(2Y),\qquad
 d_{Y,s}=\epsilon_Y^s+\frac{1+\log Y}{\sqrt Y},
 \qquad 0<s\le1.
 \tag{WS-NX-016.4}
\]

**定理 WS-NX-016（增长背景的移动外场与普通质量恢复）。** 以下同一增长通道的结论使用 OpenAI 已证的无条件 Quasi-RH 定理，不附加未证零点带假设。

**(i) 移动半线的完整强极限。** 对所有 $v\in L^2(I_a)$，
\[
 \boxed{\mathscr T_Y^+v\longrightarrow-\mathcal V V,
 \qquad \mathscr T_Y^-v\longrightarrow-\mathcal V\check V
 \quad\text{于 }L^2(\mathbb R,dy).}
 \tag{WS-NX-016.5}
\]
若 $V\in H^s(\mathbb R)$、$0<s\le1$，则有真正的源空间算子范数估计
\[
 \|\mathscr T_Y^+v+\mathcal V V\|_2
 +\|\mathscr T_Y^-v+\mathcal V\check V\|_2
 \le C_{a,Q,s}\,d_{Y,s}\|V\|_{H^s}.
 \tag{WS-NX-016.6}
\]
$C_{a,Q,s}$ 只依赖固定 $a,s$ 和 (WS-NX-007.16) 的固定算术误差常数；不依赖 $Y$、源或本征值。一般 $L^2$ 源的 (WS-NX-016.5) 是强极限，不宣称该极限在整个普通 $L^2$ 源球上一致。

**(ii) 同一源的导数对恢复普通质量。** 对每个 $u\in H_0^1(I_a)$、$U=\widetilde u$，
\[
 \boxed{\lim_{Y\to\infty}\frac1Y
 \left(\|R_{P_Y,a}u'\|_2^2+\tfrac14\|R_{P_Y,a}u\|_2^2\right)
 =2\|u\|_2^2.}
 \tag{WS-NX-016.7}
\]
这里 $u'$ 只需要属于 $L^2$；没有先假设 $u\in H^2$。若 $U\in H^{1+s}$、$0<s\le1$，记
\[
 \mathfrak H_s(u)^2=\|U'\|_{H^s}^2+\tfrac14\|U\|_{H^s}^2,
 \qquad E_Y(u)=C_{a,Q,s}d_{Y,s}\mathfrak H_s(u),
 \tag{WS-NX-016.8}
\]
其中常数可扩大一次使其同时控制两个半线和两个源分量。则 (WS-NX-016.7) 左侧与 $2\|u\|_2^2$ 的差的绝对值至多
\[
 2\sqrt2\,\|u\|_2 E_Y(u)+E_Y(u)^2.
 \tag{WS-NX-016.9}
\]

**(iii) 实际本征源的真正 Fourier 位置矩增长。** 对
\[
 u\in\ker(A_a-\theta)\cap\mathcal R_a,
 \qquad h_Y=F_{P_Y}U,
 \quad \rho_{h_Y}=|h_Y'|^2+\tfrac14|h_Y|^2,
 \quad N_u=\|u'\|_2^2+\tfrac14\|u\|_2^2,
 \tag{WS-NX-016.10}
\]
原 $A_a$ 保留阿基米德项、全部有效素数幂与双极点。有
\[
 \boxed{\lim_{Y\to\infty}\frac1Y
 \int_{\mathbb R}(x-\theta)^2\rho_{h_Y}(x)\,dx
       =2\|u\|_2^2.}
 \tag{WS-NX-016.11}
\]
对每个 $0<s<1/2$，(WS-NX-016.8)—(WS-NX-016.9) 可实际应用，并且完整误差满足
\[
 \left|\frac1Y\int(x-\theta)^2\rho_{h_Y}\,dx-2\|u\|_2^2\right|
 \le \frac{\mathfrak A_a(u)}Y
        +2\sqrt2\|u\|_2E_Y(u)+E_Y(u)^2,
\]
\[
 \mathfrak A_a(u)=\int_{I_a}x^2
       (|u'|^2+\tfrac14|u|^2)\,dx
    +\sinh a\bigl(|M_+(u)|^2+|M_-(u)|^2\bigr).
 \tag{WS-NX-016.12}
\]
$M_\pm$ 沿用 (WS-NX-008.1)。它们的固定正平方保留在误差式中，并非从完整算子删除。若 $u\ne0$ 且具有纯反射宇称，则 $\rho_{h_Y}dx/N_u$ 的均值为 $\theta$，因此其方差除以 $Y$ 趋于 $2\|u\|^2/N_u>0$；一般复源或混合宇称源则使用所显示的以 $\theta$ 为中心的二阶矩。

实际本征输入还有临界对数速率，不必先固定 $s<1/2$。当 $Y$ 足够大使 $\epsilon_Y\le1/2$，定义
\[
 \omega_Y=\sqrt{\frac{\epsilon_Y}{\log(e/\epsilon_Y)}}
           +\frac{1+\log Y}{\sqrt Y},
 \qquad E_Y^{\mathrm{crit}}(u)=C_{a,\theta,Q}\omega_Y\sqrt{N_u}.
 \tag{WS-NX-016.13}
\]
在 (WS-NX-016.12) 中可将 $E_Y(u)$ 替换为 $E_Y^{\mathrm{crit}}(u)$。特别 $\omega_Y=O(Y^{-1/16}\sqrt{\log Y})$。这一速率直接消费实际本征频带的临界对数增益，不假设端点迹为零，也不宣称 $u'\in H^{1/2}$。

进一步，在每个固定实际空间
\[
 \mathcal G_a(\theta):=\ker(A_a-\theta)\cap\mathcal R_a
\]
上，(WS-NX-016.11) 是普通质量单位球上的一致二次型极限：
\[
 \sup_{\substack{u\in\mathcal G_a(\theta)\\\|u\|_2=1}}
 \left|\frac1Y\int(x-\theta)^2\rho_{h_Y}(x)\,dx-2\right|
 \longrightarrow0.
 \tag{WS-NX-016.14}
\]
空间为零时按空条件解释。不声称对增长 $a$ 或改变的 $\theta$ 一致。

**(iv) 与完整外场的局部抵消保持一致。** 对 (iii) 的同一实际源，记 $D_U$ 为 (WS-NX-008.22) 的完整全部素数外场。对每个固定 $M>0$，在 $y\in[-M,M]$ 上，未入 $P_Y$ 的右侧全部素数幂贡献经 $Y^{-1/2}$ 缩放，趋于
\[
 (\mathcal WU)(y)=e^{y/2}\int_{-\infty}^y e^{-s/2}U(s)\,ds,
 \qquad
 \mathcal VU+\mathcal WU=e^{y/2}M_-(u).
 \tag{WS-NX-016.15}
\]
该极限在固定窗口普通 $L^2$ 中成立；左侧同理以 $U$ 换为 $\check U$、$M_-$ 换为 $M_+$。双极点的右侧缩放精确为
\[
 Y^{-1/2}\{e^{(L+y)/2}M_-(u)+e^{-(L+y)/2}M_+(u)\}
 =e^{y/2}M_-(u)+Y^{-1}e^{-y/2}M_+(u).
 \tag{WS-NX-016.16}
\]
所以同一源满足局部强极限
\[
 Y^{-1/2}D_U(L+\cdot)\longrightarrow0,
 \qquad
 Y^{-1/2}D_U(-L-\cdot)\longrightarrow0
 \quad\text{于 }L^2(-M,M).
 \tag{WS-NX-016.17}
\]
这里的 $\mathcal WU$、极点和完整场都只在固定 $y$ 窗口内配对；未把增长指数函数放入全线 $L^2$。完整场主尺度抵消与 (WS-NX-016.7) 的有限位正质量同时成立，不能用前者推断后者为零。

本定理不使用 H-NX、H-GAP1 或 RH。实际底部应用取 $\theta=\varepsilon_a$，由 (WS-NX-016.14) 得固定参数下整类非零正则底方向的普通质量检测。尚未证明完整临界关系强迫这些增长背景二阶矩为 $o(Y)$；不把检测定理写成 GAP1 已完成的证明。

### 8.2 从实际累积算术误差到规范移动素数测度

采用 WS-NX-007 §12.5.1 的已证输入
\[
 \Psi(x)=\sum_{n\le x}\Lambda(n),\qquad
 |\Psi(x)-x|\le C_Qx^{7/8}\log^2(2x),\quad x\ge2.
 \tag{WS-NX-016.18}
\]
该结果已保留允许闭带边界与零点重数，本文不重新算为新成果。令 $\vartheta(x)=\sum_{p\le x}\log p$。由于 $x^{-1/8}\log^2(2x)$ 在 $[2,\infty)$ 上有界，(WS-NX-016.18) 先给 $\Psi(x)\le C_Q' x$。于是
\[
 0\le\Psi(x)-\vartheta(x)
 =\sum_{2\le k\le\log_2x}\vartheta(x^{1/k})
 \le C_Q'\sum_{2\le k\le\log_2x}x^{1/k}
 \le C_Q''\sqrt x\log(2x).
\]
因此扩大固定常数后
\[
 |\vartheta(x)-x|\le C_Q''x^{7/8}\log^2(2x),
 \qquad \vartheta(x)\le C_Q''x.
 \tag{WS-NX-016.19}
\]
所有常数对实 $x\ge2$ 一致；整数阈值用右连续计数。

写 $S(x)=\sum_{p\le x}(\log p)/\sqrt p$，$x<2$ 时取零。Stieltjes 部分求和给
\[
 S(x)=x^{-1/2}\vartheta(x)
        +\frac12\int_1^x\vartheta(z)z^{-3/2}\,dz
     =2\sqrt x+O_Q\bigl(x^{3/8}\log^2(2x)\bigr),\quad x\ge1.
 \tag{WS-NX-016.20}
\]
在 $[1,2]$ 上扩大常数即可；积分中主项给 $2\sqrt x-1$，固定常数 $-1$ 已被误差吸收，并未改动任何原子。

现在在 $(-\infty,0]$ 上定义有限正测度
\[
 \mu_Y=\sum_{p\le Y}\frac{\log p}{\sqrt{Yp}}
             \delta_{\log(p/Y)},
 \qquad d\mu(z)=e^{z/2}\mathbf1_{z\le0}\,dz,
\]
\[
 D_Y(z)=\mu_Y(( -\infty,z])-\mu(( -\infty,z])
       =Y^{-1/2}S(Ye^z)-2e^{z/2},\qquad z\le0.
 \tag{WS-NX-016.21}
\]
对 $z\le-\log Y$，第一项为零，故 $|D_Y(z)|=2e^{z/2}$。对 $-\log Y\le z\le0$，(WS-NX-016.20) 给
\[
 |D_Y(z)|\le C_QY^{-1/8}e^{3z/8}\log^2(2Y).
\]
分别积分两段，得到
\[
 |D_Y(0)|+\int_{-\infty}^0|D_Y(z)|\,dz
 \le C_Q\epsilon_Y,
 \qquad
 \|\mu_Y-\mu\|_{\rm TV}\le C_Q.
 \tag{WS-NX-016.22}
\]
全变差上界只用 $\mu_Y(\mathbb R)=S(Y)/\sqrt Y$ 一致有界及 $\mu(\mathbb R)=2$；没有声称离散测度在全变差中趋于连续测度。

记 $m_Y(\xi)=\int e^{-i\xi z}\,d(\mu_Y-\mu)(z)$。对有限左端先作 Stieltjes 分部积分，再由 $D_Y$ 可积及左端趋零取极限，得
\[
 m_Y(\xi)=D_Y(0)+i\xi\int_{-\infty}^0D_Y(z)e^{-i\xi z}\,dz.
\]
因此
\[
 |m_Y(\xi)|\le C_Q\min\{1,\epsilon_Y\langle\xi\rangle\}
 \le C_{Q,s}\epsilon_Y^s\langle\xi\rangle^s,
 \quad0<s\le1.
 \tag{WS-NX-016.23}
\]
最后一步由 $\min(1,t)\le t^s$，不是预设插值资格。Plancherel 给
\[
 \|\mu_Y*f-\mathcal Vf\|_2
 \le C_{Q,s}\epsilon_Y^s\|f\|_{H^s}.
 \tag{WS-NX-016.24}
\]
对每个一般 $f\in L^2$，$m_Y(\xi)\to0$ 逐点且一致有界，故对 $|\widehat f|^2$ 用支配收敛，同样得到强 $L^2$ 极限。这样实际 $u'$ 不需要 $H^1$；其任意次半阶资格足以给明确速率。

### 8.3 全部高次幂、阿基米德项及移动截窗误差

令 $S_Y^+V=\sum_{p\le Y}(\log p)p^{-1/2}\tau_{\log p}V$。精确换元给
\[
 Y^{-1/2}(S_Y^+V)(L+y)=(\mu_Y*V)(y).
 \tag{WS-NX-016.25}
\]
当 $x>a$ 时，原外部 conductor 的所有 $V(x+k\log p)$ 均为零；保留的项是 $V(x-k\log p)$。故右外半线准确为
\[
 (R_{P_Y,a}v)(x)
 =-\int_{-a}^a\nu(x-s)v(s)\,ds
   -(S_Y^+V)(x)
   -\sum_{p\le Y}\sum_{k\ge2}(\log p)p^{-k/2}V(x-k\log p).
 \tag{WS-NX-016.26}
\]
全高次幂和不能删去，但它在普通质量中的算子范数有一致总控制。由 (WS-NX-016.19) 及一次部分求和，
\[
 \sum_{p\le Y}\sum_{k\ge2}(\log p)p^{-k/2}
 =\sum_{p\le Y}\frac{\log p}{p(1-p^{-1/2})}
 \le\frac1{1-2^{-1/2}}\left\{\frac{\vartheta(Y)}Y
             +\int_1^Y\frac{\vartheta(z)}{z^2}\,dz\right\}
 \le C_Q(1+\log Y).
 \tag{WS-NX-016.27}
\]
平移酉性和绝对系数和支付整个 $k\ge2$ 算子；这里包括 $p^k>Y$ 的无限尾。缩放后的误差因此不超过 $C_Q(1+\log Y)Y^{-1/2}\|v\|_2$。

WS-NX-008 §6.2 的 Carleman–Schur 估计已给单个外半线阿基米德作用范数至多 $2\pi$，所以它的缩放误差不超过 $2\pi Y^{-1/2}\|v\|_2$。移动截窗也不能忽略。若 $x\le a$ 且 $V(x-\log p)\ne0$，则 $p\le e^{2a}$，从而
\[
 \|\mathbf1_{x\le a}S_Y^+V\|_2
 \le W_a\|v\|_2,
 \qquad W_a=\sum_{p\le e^{2a}}\frac{\log p}{\sqrt p}<\infty.
 \tag{WS-NX-016.28}
\]
在 $y$ 坐标中被删去的集合正是 $y\le a-L$；由 (WS-NX-016.25)，其缩放代价至多 $W_aY^{-1/2}\|v\|_2$。它并未被误认为 $y\le0$。

合并 (WS-NX-016.24)—(WS-NX-016.28)，得到
\[
 \|\mathscr T_Y^+v+\mathcal VV\|_2
 \le C_{Q,s}\epsilon_Y^s\|V\|_{H^s}
   +\frac{2\pi+W_a+C_Q(1+\log Y)}{\sqrt Y}\|v\|_2.
 \tag{WS-NX-016.29}
\]
对一般 $L^2$ 输入，把第一项换为其已证明的逐源强极限即可。左半线置 $x=-L-y$，由于 $V(x-k\log p)=0$，留下的是
\[
 V(-L-y+k\log p)=\check V(L+y-k\log p).
\]
反射后的阿基米德核与截窗完全相同，于是 (WS-NX-016.29) 对 $\check V$ 成立。这证明 (i)，并给对两个半线都一致的常数。

### 8.4 Volterra 导数对与原普通质量

$u\in H_0^1(I_a)$ 保证 $U\in H^1(\mathbb R)$，且 $U'$ 恰是 $u'$ 的零延拓，没有端点 delta。由 (WS-NX-016.3) 的 Fourier 乘子，
\[
 \widehat{\mathcal VU}(\xi)=(1/2-i\xi)^{-1}\widehat U(\xi),
 \qquad \mathcal VU'=\partial_y\mathcal VU.
\]
因此 Plancherel 精确给
\[
 \boxed{\|\mathcal VU'\|_2^2+\tfrac14\|\mathcal VU\|_2^2
 =\int_{\mathbb R}\frac{\xi^2+1/4}{\xi^2+1/4}|\widehat U(\xi)|^2d\xi
 =\|u\|_2^2.}
 \tag{WS-NX-016.30}
\]
亦可在弱意义写成 $(1/2-\partial_y)\mathcal VU=U$。对反射源，$\check{U'}=-(\check U)'$，负号不影响两个平方，所以同一身份给第二份 $\|u\|^2$。没有先假设两个指数矩非零；即使 $M_+=M_-=0$，该质量身份仍成立。

在 $L^2(\mathbb R)^4$ 中组合
\[
 \mathbf T_Yu=
 (\mathscr T_Y^+u',\ \mathscr T_Y^-u',\
          \tfrac12\mathscr T_Y^+u,\ \tfrac12\mathscr T_Y^-u),
\]
\[
 \mathbf T_\infty u=
 (-\mathcal VU',\ -\mathcal V\check{U'},\
         -\tfrac12\mathcal VU,\ -\tfrac12\mathcal V\check U).
 \tag{WS-NX-016.31}
\]
按实际半线分割和变换 Jacobian 一，
\[
 \|\mathbf T_Yu\|^2
 =\frac1Y\left(\|R_{P_Y,a}u'\|^2+\tfrac14\|R_{P_Y,a}u\|^2\right),
 \qquad \|\mathbf T_\infty u\|^2=2\|u\|^2.
 \tag{WS-NX-016.32}
\]
(i) 对 $u'$、$u$ 的逐源强极限给 $\mathbf T_Yu\to\mathbf T_\infty u$，证明 (WS-NX-016.7)。若 $U\in H^{1+s}$，(WS-NX-016.6) 给 $\|\mathbf T_Yu-\mathbf T_\infty u\|\le E_Y(u)$；使用
\[
 |\|f+e\|^2-\|f\|^2|\le2\|f\|\|e\|+\|e\|^2
\]
并代入 $\|\mathbf T_\infty u\|=\sqrt2\|u\|$，得到 (WS-NX-016.9)。这解释了极限常数是两侧给出的 $2$，而不是密度中 $N_u$ 的倍数。

### 8.5 真正 Fourier 的完整二阶矩与实际整类一致性

对 (WS-NX-016.10) 的实际源，WS-A3-206 给 $u'\in\ker(A_a-\theta)$，WS-A3-213 给所有 $0<s<1/2$ 的 $U,U'\in H^s$，并有
\[
 \mathfrak H_s(u)\le C_{a,\theta,s}\sqrt{N_u}.
 \tag{WS-NX-016.33}
\]
这只消费已经证明的实际本征增益。$s=1/2$ 未作为前件，不使用临界端点迹消失或 $H^2$。

每个 $P_Y$ 均包含原窗所有有效素数；故 WS-NX-008 的强域和完整二阶矩身份可逐个真实应用：
\[
 \int(x-\theta)^2\rho_{h_Y}(x)dx
 =\mathfrak A_a(u)+\|R_{P_Y,a}u'\|^2
                         +\tfrac14\|R_{P_Y,a}u\|^2.
 \tag{WS-NX-016.34}
\]
没有把该式的固定背景常数当成增长背景一致常数。除以 $Y$，由 (ii) 得 (WS-NX-016.11)—(WS-NX-016.12)。两极点只在内部贡献明确的 $\mathfrak A_a(u)$，并未通过不合法的全线 $L^2$ 分拆消失。

还可直接支付临界速率。对每个实际 $v\in E_a(\theta)$、$V=\widetilde v$，WS-NX-009.03 的固定光滑二进分解给
\[
 \|\Delta_jV\|_2^2
 \le C_{a,\theta}\|v\|_2^2\frac{2^{-j}}{1+j},\qquad j\ge1.
 \tag{WS-NX-016.35}
\]
该承重结论的原证明由实际全线本征方程、端点外部阿基米德位移预算和高频对数吸收取得，保留全部有效素数幂及两个极点。本文只消费这一现行已证频带，不重计为新命题。

令 $0<\epsilon=\epsilon_Y\le1/2$，取整数 $J$ 使 $2^J\le\epsilon^{-1}<2^{J+1}$。由光滑频带的有限重叠、Plancherel 及 (WS-NX-016.23)，
\[
 \begin{aligned}
 \|\mu_Y*V-\mathcal VV\|_2^2
 &\le C_{a,\theta,Q}\|v\|_2^2
 \left[\epsilon^2+
    \sum_{j\ge1}\min(1,\epsilon^22^{2j})\frac{2^{-j}}{1+j}\right]\\
 &\le C_{a,\theta,Q}\|v\|_2^2\frac{\epsilon}{\log(e/\epsilon)}.
 \end{aligned}
 \tag{WS-NX-016.36}
\]
具体地，$j\le J$ 的和不超过
$C\epsilon^2 2^J/(1+J)$，$j>J$ 的和不超过
$C2^{-J}/(1+J)$，低频项 $\epsilon^2$ 同样被该上界吸收。
这里用的是平方频带和，未以逐带范数的三角和丢失对数增益。

实际 $u'$ 与 $u$ 都属于同一个 $E_a(\theta)$；对它们及其反射分别消费 (WS-NX-016.36)，再加入 (WS-NX-016.27)—(WS-NX-016.29) 的全部高次幂、阿基米德和截窗误差，便有
$\|\mathbf T_Yu-\mathbf T_\infty u\|\le E_Y^{\mathrm{crit}}(u)$。
因此 (WS-NX-016.12) 可用所声明的临界误差。因为
$\log(e/\epsilon_Y)=1+\tfrac18\log Y-2\log\log(2Y)\asymp\log Y$
对充分大 $Y$ 成立，得到 $\omega_Y=O(Y^{-1/16}\sqrt{\log Y})$。
这仍未在实际 $u'$ 上使用临界 $H^{1/2}$ 成员资格。

为证明整类一致性，完整算子的紧预解保证 $E_a(\theta)=\ker(A_a-\theta)$ 有限维，故其线性子空间 $\mathcal G_a(\theta)$ 亦有限维。若该空间非零，取任意普通质量基底；每个基向量的导数属于 $L^2$，所以线性映射 $u\mapsto u'$ 在该有限维空间有界。因此存在有限常数
\[
 D_{a,\theta}=\sup_{\substack{u\in\mathcal G_a(\theta)\\\|u\|_2=1}}N_u<\infty.
 \tag{WS-NX-016.37}
\]
这不是对一般正则源的导数预算，也不是未证正则提升；只是已有实际有限维子空间上一个线性映射的有界性。常数允许非有效，且不声称随 $a,\theta$ 一致。结合 (WS-NX-016.33)，$\mathfrak H_s$ 在该普通单位球上一致有界。又
\[
 \mathfrak A_a(u)\le a^2N_u+4\sinh^2a\,\|u\|^2
\]
由 Cauchy–Schwarz 给出。于是 (WS-NX-016.12) 的右侧在单位球上一致趋零，证明 (WS-NX-016.14)。若源为纯宇称，均值结论直接继承 WS-NX-008.7；其余情形不更改中心含义。

### 8.6 未入背景的素数与双极点：只在固定移动窗口作完整配对

固定 $M>0$，取 $Y$ 大到 $L>M+a$，于是 $x=L+y>a$ 对所有 $|y|\le M$ 成立。WS-NX-008.22 的完整外场身份逐点或分布意义给
\[
 \begin{aligned}
 Y^{-1/2}D_U(L+y)
 ={}&\mathscr T_Y^+u(y)
 -Y^{-1/2}\sum_{p>Y}\sum_{k\ge1}
       (\log p)p^{-k/2}U(L+y-k\log p)\\
 &+e^{y/2}M_-(u)+Y^{-1}e^{-y/2}M_+(u).
 \end{aligned}
 \tag{WS-NX-016.38}
\]
另一平移方向因支撑为零。若 $p>Y$ 且 $k\ge2$，则
$L+y-k\log p<M-L<-a$，所以这些未入背景的高次幂在本固定窗口严格为零；这不影响 §8.3 对已入背景高次幂无限尾的实际支付。剩余项是
\[
 (\nu_{Y,M}*U)(y),\qquad
 \nu_{Y,M}=\sum_{\substack{p>Y\\\log(p/Y)\le K}}
          \frac{\log p}{\sqrt{Yp}}\delta_{\log(p/Y)},
 \qquad K=M+a+1.
 \tag{WS-NX-016.39}
\]
对 $|y|\le M$，$\log(p/Y)>K$ 的项必为零，因此使用这个固定有限 $z$ 窗口未截掉实际贡献。

由 (WS-NX-016.20)，$\nu_{Y,M}$ 与 $e^{z/2}\mathbf1_{0<z\le K}dz$ 的累计差在 $[0,K]$ 上至多 $C_{Q,K}\epsilon_Y$：准确累计是
\[
 Y^{-1/2}\{S(Ye^z)-S(Y)\}-2(e^{z/2}-1).
\]
重复 §8.2 的有限区间 Stieltjes 分部积分和 Fourier 乘子估计，得到对 $0<s\le1$ 的卷积误差
\[
 \|\nu_{Y,M}*f-
     (e^{z/2}\mathbf1_{0<z\le K}dz)*f\|_2
 \le C_{Q,M,a,s}\epsilon_Y^s\|f\|_{H^s}.
 \tag{WS-NX-016.40}
\]
这里两端累计边界值均被 $C_{Q,K}\epsilon_Y$ 控制；总变差一致有界，而不是趋零。对本紧源和 $|y|\le M$，连续卷积正是 $\mathcal WU(y)$。因此得到 (WS-NX-016.15) 的局部强极限。

把 (WS-NX-016.5)、(WS-NX-016.15)—(WS-NX-016.16) 代入 (WS-NX-016.38)，主项严格为
\[
 -\mathcal VU-\mathcal WU+e^{y/2}M_-(u)=0.
\]
例如取 $s=1$，实际 $U\in H^1$，可得明确局部误差
\[
 \|Y^{-1/2}D_U(L+\cdot)\|_{L^2(-M,M)}
 \le C_{a,Q,M}d_{Y,1}\|U\|_{H^1}
      +Y^{-1}\|e^{-y/2}\|_{L^2(-M,M)}|M_+(u)|.
 \tag{WS-NX-016.41}
\]
左侧反射后 $U$ 换为 $\check U$，两个极点矩互换，得到另一半线。由此完成 (iv)。所有极点指数始终在固定有限 $y$ 区间上；没有把它们分别放入 (WS-NX-016.32) 的全线 Hilbert 范数。定理得证。□

### 8.7 直接 GAP1 用途与未付步骤

这一结论把增长 Euler 背景中的真实普通质量识别为一个完整同源量：对假想非零正则底，$\theta=\varepsilon_a$，由 (WS-NX-016.14)，充分大 $Y$ 时整类方向同时满足
\[
 \int(x-\varepsilon_a)^2\rho_{F_{P_Y}U}(x)dx
 \ge Y\|u\|_2^2.
 \tag{WS-NX-016.42}
\]
充分大的阈值可依赖固定 $a$ 与实际谱空间，不依赖该空间中所选单位源。若另有完整临界关系给同一量 $o(Y)\|u\|^2$，便会与此检测矛盾；本节没有证明该上界。

已解决的障碍是：固定背景矩预算不能未经核算推广到增长背景；新增一条小通道不能替代全部新增素数的累计作用；移动截窗、高次幂、实际 $u'$ 域和两极点贡献均已准确支付。精确剩余是底部专属的临界消失或足够小的上界，不是再次证明环境检测非零。特别，完整外场的 (WS-NX-016.17) 由互补素数区间与极点抵消实现，不能单独迫使有限背景的正质量 (WS-NX-016.7) 消失，也不据此排除所有可能的 Fourier/Sonin 传递机制。
