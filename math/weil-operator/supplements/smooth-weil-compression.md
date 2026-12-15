---
route: [A.4, A.5, C]
outcome: PROOF-EXTRACTION
formal_record: false
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
stage: full-compression-and-certificate-intake
modules: [T-COMPRESSION]
audit_state: historical-stage-note-see-accepted-content
---

> 2026-10-25 整理说明：顶部阶段字段属于历史提取时点。后续准入裁定及更正见 [accepted-content.md](../../sources/audits/semilocal-extracts/accepted-content.md) 与 [corrections.md](../../sources/audits/semilocal-extracts/corrections.md)。2026-10-10 的新上下文代理审查并非本次记录新增复核。B7–B8/F2/F4/D4 等保留原条件；两固定 bump 的严格负方向缺少原证书 payload，不能因此称其负密度已证。

# 光滑两位 Weil 型：完整矩阵、两矩本原域与精确符号

> 本稿的 W1–W9 是冻结输入下的局部证明锚点，不是正式索引记录。取 $S=\{2,\infty\}$ 的固定 $K$-trivial 模型；THM 表示本稿解析证明类型，独立接收仍待第五阶段。有限惯性与谱间隙不在本稿断言。

**DEP / 去重。** [台账 T-COMPRESSION](../../sources/audits/semilocal-extracts/comparison-ledger.md)已区分本对象与 `C-PRIME2-CUBIC-COMPRESSION THM` 的原 Gamma 权、实际 $\sigma$ 和三次乘子压缩。`C-WEIL-RECONSTRUCTION-EFFECTIVE THM`、`C-LEAKAGE-POLYNOMIAL-TRANSFER THM`、`C-SUM-UNIFORM-LOWER-BOUND THM`、`C-NEARZERO-EFFECTIVE THM` 复用其既有范围，不在这里重写。球核的 $K_p$ 和 Poisson 演算引用[核稿 K2/K5](../../arithmetic-geometry/proofs/local-overlap-and-precision.md#k2)；本次增量是光滑等距采样、完整三部分型及精确两矩限制。

**SOURCE。** FTA:3911–4673；原源码身份和逐锚点范围见[来源表](../../sources/audits/semilocal-extracts/source-record.md)及[本阶段锚点](../../sources/audits/semilocal-extracts/baseline/compression-claims.json)。外部局部分布规范核准为 Connes–Consani, *Weil positivity and Trace formula, the archimedean place*, [arXiv:2006.13771v1，附录 B，(147)–(154)](https://arxiv.org/pdf/2006.13771v1)。采用其有限位正分布在 Weil 型中取负、$W_\infty=-W_\mathbb R$ 的规范；本文只组装两位部分及两个极点评值，没有把其余素数项置零。

<a id="w1"></a>

## W1 — CLAIM · THM：半密度字典及 Hilbert 测度

**HYP。** $f,g\in C_c^\infty(\mathbb R_+^\times)$；卷积用 $dy/y$，定义 $f^\sharp(x)=x^{-1}\overline{f(x^{-1})}$ 和 $U_{\rm hd}f(t)=e^{t/2}f(e^t)$。

**DEP / SOURCE。** FTA:3926–3977；半局部字典复用[迹稿 T1](../../arithmetic-geometry/proofs/finite-type-trace-anomaly.md#t1)。

**PROOF。** 写 $x=e^t,y=e^s$，则

$$
U_{\rm hd}(f\star g)(t)=\int_\mathbb R e^{s/2}f(e^s)e^{(t-s)/2}g(e^{t-s})\,ds,
\qquad U_{\rm hd}(f^\sharp)(t)=\overline{U_{\rm hd}f(-t)}.
$$

所以映为普通加法卷积与 $F^*(t)=\overline{F(-t)}$。另有 $\int|U_{\rm hd}f|^2dt=\int_0^\infty|f(x)|^2dx$；稠密性和逆式 $f(x)=x^{-1/2}F(\log x)$ 给 $L^2(dx)\simeq L^2(dt)$ 的酉延拓。

**CHECK。** 源 Hilbert 测度是 $dx$，卷积 Haar 是 $dx/x$，两者不可混用。内积对第二项线性。

**OPEN / VALUE。** 这是本压缩的规范步骤；不建立一般半局部 Sonin 最大域上的酉桥。

<a id="w2"></a>

## W2 — CLAIM · THM：光滑等距族及精确采样

**HYP。** $L=\log2$，$0<\ell<L/4$，

$$
\eta(x)=\begin{cases}e^{-1/(1-x^2)},&|x|<1,\\0,&|x|\geq1,\end{cases}
\quad I_0=\int_{-1}^1\eta(x)^2dx,
\quad \psi_\ell(t)=(\ell I_0)^{-1/2}\eta(t/\ell).
$$

$K=\mathbb Z_2^\times$ 的体积为 1，$\varphi_n(t)=\psi_\ell(t-nL)$，$F_c(k,t)=\sum_{n=0}^Nc_n\varphi_n(t)$；源测试 $h_c=e^{-t/2}F_c$。以下省略下标 $\ell$。

**DEP / SOURCE。** W1；FTA:3979–4077。

**PROOF。** 标准平坦 bump 在端点的全部导数为零；换元给 $\|\psi\|_2=1$。支持 $[-\ell,\ell]$ 的平移不交，所以 $\|F_c\|_{L^2(K\times\mathbb R)}^2=\sum|c_n|^2$。取

$$
\widehat F(\tau)=\int F(t)e^{-it\tau}dt,\qquad
F(t)=\frac1{2\pi}\int\widehat F(\tau)e^{it\tau}d\tau,
\qquad \widehat F_c(\tau)=\widehat\psi(\tau)\sum c_ne^{-inL\tau}.
$$

令 $\beta(u)=\int\psi(x)\overline{\psi(x-u)}dx$、$H_c=F_c*F_c^*$。展开得

$$
H_c(s)=\sum_{m,n}c_m\overline{c_n}\beta(s+(n-m)L).
$$

$\operatorname{supp}\beta\subset[-2\ell,2\ell]$、$\beta(0)=1$；在 $s=kL$ 只有 $m=n+k$ 可贡献。因此 $0\leq k\leq N$ 时

$$
H_c(kL)=\sum_{n=0}^{N-k}c_{n+k}\overline{c_n},\qquad
H_c(-kL)=\overline{H_c(kL)},
$$

而 $k>N$ 的两个采样都为零。

**CHECK。** 采样只需 $2\ell<L$；声明的较强范围还给 $kL-u>L/2$，供 W8 使用。$\ell=L/8,L/10$ 均满足。$\psi$ 是实际光滑函数，不是原子近似。

**OPEN / VALUE。** 获得有限系数空间的实际等距测试映射；未识别为几何测地线 RKHS 或全算子基态。

<a id="w3"></a>

## W3 — CLAIM · THM：有限位的负号与零对角

**HYP。** W2；基本全局加性特征及未重标的主值规范，有限位 prime-power 和从 $k=1$ 起。置 $r=2^{-1/2}$、$K_{2,N}=(r^{|m-n|})_{0\leq m,n\leq N}$。

**DEP / SOURCE。** FTA:4079–4152；外部 CC20 v1 附录 B (148)–(149)；核稿 K2。

**PROOF。** 有限局部分布为 $W_2^\circ(H_c)=L\sum_{k\geq1}r^k[H_c(kL)+H_c(-kL)]$。W2 将和截到 $N$，逐项展开得到

$$
W_2^\circ(H_c)=Lc^*(K_{2,N}-I)c,\qquad
q_{2,N}(c)=-W_2^\circ(H_c)=c^*M_{2,N}c,
\quad M_{2,N}=-L(K_{2,N}-I).
$$

故对角为 0，非对角为 $-L2^{-|m-n|/2}$。

**CHECK。** $-I$ 来自排除 $k=0$。若重标加性特征，须另记单位支撑标量；本规范没有额外隐藏对角。

**OPEN / VALUE。** 一个位的 off-identity 部分不等于全部素数的 Weil 型。

<a id="w4"></a>

## W4 — CLAIM · THM：无穷位完整 Gamma Toeplitz 块

**HYP。** W2；$\gamma_\infty(s)=\pi^{-s/2}\Gamma(s/2)$、$\Psi=\Gamma'/\Gamma$，

$$
m_\infty(\tau)=2\operatorname{Re}\frac{\gamma_\infty'}{\gamma_\infty}(1/2+i\tau)
=\operatorname{Re}\Psi(1/4+i\tau/2)-\log\pi.
$$

**DEP / SOURCE。** FTA:4154–4243；CC20 v1 附录 B (152)–(154)。增长界见[预算 B2](compression-certificates.md#b2)。

**PROOF。** Gamma 分布按本 Fourier 规范为 $(2\pi)^{-1}\int\widehat H_c m_\infty$。代入 W2 的 $|\widehat F_c|^2$ 得

$$
q_{\infty,N}^{\rm gamma}(c)=c^*T_{\infty,N}c,\qquad
(T_{\infty,N})_{mn}=\frac1{2\pi}\int_\mathbb R|\widehat\psi(\tau)|^2m_\infty(\tau)e^{i(m-n)L\tau}d\tau.
$$

$\widehat\psi$ 是 Schwartz，$|m_\infty|\leq13+2\log(1+|\tau|)$，故绝对收敛。两个权均实偶，正弦积分为零，矩阵实对称 Toeplitz；也可写为 $(1/\pi)\int_0^\infty|\widehat\psi|^2m_\infty\cos((m-n)L\tau)d\tau$。

**CHECK。** 全局型采用 $+W_\infty=-W_\mathbb R$；$1/(2\pi)$ 不可省。两项极点评值尚未计入此块。

**OPEN / VALUE。** 对角积分保留完整 Gamma 贡献；不以离原点核公式代替对角。

<a id="w5"></a>

## W5 — CLAIM · THM：两个 Mellin 矩、极点因子及精确本原基

**HYP。** W2，$N\geq2$。定义解析 degree/codegree 为源 Mellin 值 $d(h)=\mathcal Mh(\mathbf1,1)$、$d'(h)=\mathcal Mh(\mathbf1,0)$。

**DEP / SOURCE。** FTA:4245–4403；CC20 v1 的半密度/Mellin (145)–(148)；W1–W2。

**PROOF。** 紧支持使 Fourier 整延拓；字典给 $d(h_c)=\widehat F_c(i/2)$、$d'(h_c)=\widehat F_c(-i/2)$。取

$$
\mu_\pm=\int\psi(t)e^{\pm t/2}dt,\quad
R_{N,0}=\begin{pmatrix}1&\sqrt2&\cdots&2^{N/2}\\1&2^{-1/2}&\cdots&2^{-N/2}\end{pmatrix},
\quad R_N=\operatorname{diag}(\mu_+,\mu_-)R_{N,0},\quad
J_0=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

平移换元给两个评值为 $R_Nc$。正偶 bump 给 $\mu_+=\mu_-=: \mu>0$，所以 $\ker R_N=\ker R_{N,0}$，维数为 $N-1$。卷积平方的极点型为

$$
q_{0,2,N}(c)=2\operatorname{Re}(\widehat F_c(i/2)\overline{\widehat F_c(-i/2)})
=c^*R_N^*J_0R_Nc.
$$

其条目 $\mu^2(2^{(m-n)/2}+2^{(n-m)/2})$ 随 lag 指数增长。

令 $b(z)=\sqrt2-3z+\sqrt2z^2=\sqrt2(z-\sqrt2)(z-2^{-1/2})$，$w_j=\sqrt2e_j-3e_{j+1}+\sqrt2e_{j+2}$，$B_N=(w_0\ \cdots\ w_{N-2})$。$b$ 在两个矩节点都为零，故 $R_NB_N=0$。行 $0,\ldots,N-2$ 的三角子块对角为 $\sqrt2$，列独立；维数比较得

$$
\operatorname{ran}B_N=V_N^0:=\ker R_N.
$$

列重叠给 $G_N=B_N^*B_N$ 的三条上对角 $13,-6\sqrt2,2$，其余为零。列独立保证 $G_N>0$。精确正交投影是

$$
P_N=I-R_{N,0}^*(R_{N,0}R_{N,0}^*)^{-1}R_{N,0},\qquad
R_{N,0}R_{N,0}^*=\begin{pmatrix}2^{N+1}-1&N+1\\N+1&2-2^{-N}\end{pmatrix}.
$$

两行独立使逆存在；直接相乘得到 $P_N^2=P_N=P_N^*$、$R_{N,0}P_N=0$、$P_NB_N=B_N$。

**CHECK。** 极点型是非 tempered 评值的交叉积，不是 $|d|^2+|d'|^2$。矩与投影可在 $\mathbb Q(\sqrt2)$ 精确核查；$\mu>0$ 已有解析证明，不需区间包来证明非零。$\|B_Nu\|^2=u^*G_Nu$，不能使用 $u^*u$ 代替继承范数。

**OPEN / VALUE。** 解析 degree/codegree 与格的 determinant degree 是不同函数。这里没有建立二者的几何识别。

<a id="w6"></a>

## W6 — CLAIM · THM：完整三部分矩阵及本原消极点

**HYP。** W2–W5，$N\geq2$，固定声明的两位型。

**DEP / SOURCE。** FTA:4405–4458。

**PROOF。** 三个已计算二次型逐项相加，得到

$$
A_N:=T_{\infty,N}-L(K_{2,N}-I),\qquad E_N:=R_N^*J_0R_N,
\qquad \boxed{M_N=A_N+E_N}.
$$

由精确恒等式 $R_NB_N=0$，

$$
\boxed{H_N:=B_N^*M_NB_N=B_N^*A_NB_N},\qquad B_N^*E_NB_N=0.
$$

限制之前 $E_N$ 不能删除；限制之后没有小的极点残差。W2 的等距映射将 $V_N^0$ 上的 $M_N$ 型变为 $(H_N,G_N)$ 的广义 Hermitian 问题，其 Rayleigh 商为 $u^*H_Nu/(u^*G_Nu)$。

**CHECK。** “完整”指本声明 $S=\{2,\infty\}$ 模型的有限位、Gamma、极点三部分全部在场。$T_{\infty,N}+E_N$ 只是记账合并，$E_N$ 不是无穷位局部分布。普通 $H_N$ 谱取决于非正交基；惯性不受可逆换基影响。

**OPEN / VALUE。** 未识别为路线 C 的真实基态或全部位的全局型；audit_twenty_seven 未决项不由本等式结清。

<a id="w7"></a>

## W7 — CLAIM · THM：周期化系数、正滤波及无边界项

**HYP。** W2–W6。圈系数 $\widehat g(k)=(2\pi)^{-1}\int_{-\pi}^\pi g(\theta)e^{-ik\theta}d\theta$。

**DEP / SOURCE。** FTA:4460–4548；[DLMF 5.15.1](https://dlmf.nist.gov/5.15.E1) 的级数及逐次微分给 polygamma 界，B2 给零阶增长。

**PROOF。** Poisson 级数给

$$
g_2(\theta)=-L\left(\frac{1-r^2}{1-2r\cos\theta+r^2}-1\right),\qquad
g_{\infty,\psi}(\theta)=\frac1L\sum_{j\in\mathbb Z}\left|\widehat\psi\!\left(\frac{\theta+2\pi j}{L}\right)\right|^2m_\infty\!\left(\frac{\theta+2\pi j}{L}\right).
$$

对每个 $q\geq1$，$\Psi^{(q)}(1/4+i\tau/2)$ 的绝对值由 $q!\sum_{n\geq0}(n+1/4)^{-q-1}$ 控制。故 $|\widehat\psi|^2m_\infty$ 及其每阶导数快速下降；周期化每阶都一致收敛。逐段换元 $\tau=(\theta+2\pi j)/L$，$d\theta=Ld\tau$，得

$$
\widehat g_{\infty,\psi}(k)=\frac1{2\pi}\int_\mathbb R|\widehat\psi(\tau)|^2m_\infty(\tau)e^{-ikL\tau}d\tau.
$$

置 $g_\psi=g_{\infty,\psi}+g_2$，则 $(A_N)_{mn}=\widehat g_\psi(n-m)$。原始周期化的 $1/L$ 恰与换元抵消，不能省去。

令 $q_b(\theta)=|b(e^{i\theta})|^2=(3-2\sqrt2\cos\theta)^2$。用列系数 $b_a$ 直接相乘，所有 $i+a,j+d$ 都在 $0,\ldots,N$ 内，故

$$
(H_N)_{ij}=\sum_{a,d=0}^2b_ab_d\widehat g_\psi(j-i+d-a)
=\widehat{q_bg_\psi}(j-i),\quad 0\leq i,j\leq N-2.
$$

这正是 $\operatorname{Toep}_{N-1}(q_bg_\psi)$，没有遗漏的端点项；同理 $G_N=\operatorname{Toep}_{N-1}(q_b)$。$q_b\geq(3-2\sqrt2)^2>0$，所以过滤前后正、负、零集合完全相同。

**CHECK。** 这里是在较大 $N+1$ 块上应用具有三项完整支持的列，不是对同尺寸截断矩阵随意交换乘法。$E_N$ 的增长系数不属于有界圈符号，绝不可并入 $g_\psi$。

**OPEN / VALUE。** 有限矩阵/符号接口已精确化；本节不宣称符号处处正或负。

<a id="w8"></a>

## W8 — CLAIM · THM：非零 lag 的非振荡式与指数尾

**HYP。** 固定正实偶 bump，$0<\ell<L/4$。$a_k^\infty=\widehat g_{\infty,\psi}(k)$，$\mathcal M_\psi(\alpha)=\int\psi(t)e^{\alpha t}dt$。

**DEP / SOURCE。** FTA:4550–4655；[DLMF 5.9.16](https://dlmf.nist.gov/5.9.E16) 的 digamma 积分；W2/W7。

**PROOF。** $\Psi(z)+\gamma=\int_0^\infty(e^{-t}-e^{-zt})/(1-e^{-t})dt$。在 $z=1/4+i\tau/2$ 取实部，以 $\mathcal F^{-1}\cos(\tau t/2)=\tfrac12(\delta_{t/2}+\delta_{-t/2})$ 换元，得到离原点核

$$
\mathcal F^{-1}m_\infty(s)=-\frac{e^{-|s|/2}}{1-e^{-2|s|}},\qquad s\ne0.
$$

可先对积分截断，再在离原点支持的测试上取极限；仅此处的单位支撑分布不贡献。W2 给 $kL-u>L/2$，故 $k\geq1$ 时

$$
a_k^\infty=-\int_{-2\ell}^{2\ell}\beta(u)\frac{e^{-(kL-u)/2}}{1-e^{-2(kL-u)}}du
=-\sum_{j=0}^\infty e^{-(2j+1/2)kL}\mathcal M_\psi(2j+1/2)\mathcal M_\psi(-2j-1/2).
$$

展开几何级数用 Tonelli，卷积的指数矩给两项乘积。$\beta\geq0$ 且在零点附近为正，故每个 $a_k^\infty<0$。以 $|\mathcal M_\psi(\pm\alpha)|\leq\|\psi\|_1e^{\alpha\ell}$，得到

$$
|a_k^\infty|\leq\|\psi\|_1^2\frac{e^{-(kL-2\ell)/2}}{1-e^{-2(kL-2\ell)}}.
$$

截至 $j=Q$ 后的剩余绝对值不超过

$$
\mathcal R_{k,Q}=\|\psi\|_1^2\frac{e^{-(2Q+5/2)(kL-2\ell)}}{1-e^{-2(kL-2\ell)}}.
$$

再利用 $e^{-(kL-2\ell)/2}=e^\ell r^k$ 和分母单调性，对任意整数 $K_0\geq0$ 有

$$
2\sum_{k>K_0}|\widehat g_\psi(k)|\leq
\frac{2r^{K_0+1}}{1-r}\left[L+\frac{\|\psi\|_1^2e^\ell}{1-e^{-2((K_0+1)L-2\ell)}}\right].
$$

**CHECK。** 下一项指数是 $2Q+5/2$。固定 bump 为实数，乘积没有漏掉复共轭；推广复 bump 时需改写且不能沿用正项 Tonelli。$k=0$ 仍由完整 Fourier 积分给出，不能用离原点核积分。

**OPEN / VALUE。** 此界控制解析尾，不是某个惯性或符号负号的数值证书。

<a id="w9"></a>

## W9 — CLAIM · PLAN：与继承谱、裸几何及正式路线的接口

**HYP。** 只消费 W1–W8 的固定模型，及被冻结最近邻的正式状态。

**DEP / SOURCE。** FTA:4669–4672、4954–4969、5057–5173；冻结台账；[证书稿 F1–F3](compression-certificates.md#f1)。

**PROOF / 接口论证。** W5–W6 确定实际 $L^2$ 谱是 $(H_N,G_N)$；裸测地线的同坐标能量则是 $(H_N,G_{\rm geo,N})$ 的另一比较。两种 Gram 不能交换使用。W7 的普通 Toeplitz 谱分布可以用于惯性，因为可逆合同保留符号计数；不能将其普通本征值直接命名为继承 $L^2$ 本征值。固定 GH IT06 仍只给有限 primitive 比较规格，未替代这里的十二项 payload。

**CHECK。** 三部分恒等式、矩核、列独立、Gram 与有限边界已解析证明；十二项数值验收另见[接入表](../../sources/audits/semilocal-extracts/baseline/compression-certificate-intake.json)。没有将算法计划或原文表格升成 THM-CA。

**OPEN / VALUE。** 本模型的有限/符号成果不关闭 `UNVER-C-PROLATE-REALIZATION OPEN`、`CM22-GAP-TRUNC OPEN`、`A-STAR-SIMPLE-INF OPEN`，也不改变原完整 Weil 正性问题。
