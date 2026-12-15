# Jacobi 范数比、形式 q 与非临界 Weyl 渐近门

> 本文保留独立提取包的完整数学论证。旧稿标题中的 THM/THM-COND 是包内证明类型；2026-10-10 的新上下文子代理复核范围及更正见[准入记录](../../sources/audits/semilocal-extracts/accepted-content.md)与[更正记录](../../sources/audits/semilocal-extracts/corrections.md)。它们不是外部同行评议；本次整理没有认证新数值或补足实际有限位前件。原稿及来源版本见[来源登记](../../sources/audits/semilocal-extracts/source-record.md)。
## CLAIM / SOURCE：三个不可交换的量词

本稿将固定有限位集的范数比较、先取形式 q 系数的指标极限、固定参数的实际差分解分别证明。J-NORM、J-Q、J-WEYL 共用一份规范，不把形式系数替换为实际固定 q 的渐近。

**SOURCE。** SJW 附录 D:111–446、E:149–247、325–510、541–647、F:62–534 及纯无穷位段。外部精确 q 输入回读 [CCMq24 arXiv:2403.01247v1, §7 的 (7.1)–(7.4)、Theorem 7.3](https://arxiv.org/html/2403.01247v1)，冻结源码的 `qexpandn1bis`、`shiftan`、`hyperg4`；版本身份见[外部输入清单](../../sources/audits/semilocal-extracts/baseline/external-inputs.json)。

**DEP。** `A-GRAM-IS-INVERSE-MULTIPLIER THM`、`A-TAIL-DET-IDENTITY THM`、`CCMq24-P3.1 THM` 等只作已有 Gram/矩背景。`A-NO-Q-EXPANSION THM` 和 `A-RESONANCE-FIRST-ORDER THM` 的自然参数/固定频率对象各自保留。`A-PR-ARCHIMEDEAN THM`、`S-HERMITE-DEFICIENCY THM` 的经典 LC 分类不再次作为新成果。

记无穷位正 Jacobi 系数为 $b_n=\sqrt{(n+1)(n+1/2)}$，半局部系数为 $a_n$，$a_{-1}=0$。本稿的 $b_n$ 不是三项递推的对角系数；偶测度下该对角系数为 0。

<a id="a1"></a>

## A1 — CLAIM：首一范数比是有界 coboundary（THM）

**HYP。** 两个正测度满足 $0<c\le d\mu_S/d\mu_\infty\le C$，首一范数为 $h_n^S,h_n^\infty$，$\eta_n=h_n^S/h_n^\infty$。

**PROOF。** $h_n$ 是所有次数 $n$ 首一多项式平方范数的最小值。用无穷位最小者作为半局部试探多项式，得 $h_n^S\le Ch_n^\infty$；反向使用半局部最小者及测度下界，得 $h_n^S\ge ch_n^\infty$。故

$$
c\le\eta_n\le C,\qquad
\left(\frac{a_n}{b_n}\right)^2=\frac{\eta_{n+1}}{\eta_n},\qquad
2\log(a_n/b_n)=g_{n+1}-g_n,\quad g_n=\log\eta_n.
$$

最后一式由 $a_n^2=h_{n+1}^S/h_n^S$ 得到。不能以 $c^{n+1}\le D_n^S/D_n^\infty\le C^{n+1}$ 的粗行列式界相除来代替统一范数界。

**CHECK。** 概率化只改变允许的 $c,C$；必须对同一规范的两个测度取比。$g_n$ 有界不表示逐点差分趋零。

<a id="a2"></a>

## A2 — CLAIM：存在的斜率、常数项及宇称约束（THM）

**HYP / PROOF。** 在 A1 下有以下逐项条件结论。

若 $a_n/b_n$ 的极限存在，则为 1：其对数和由 $g_{N+1}-g_0$ 控制，除以 $N$ 并取 Cesàro 极限即可。由于 A1 也给出比率双侧正界，若 $a_n/n$ 存在，也只能为 1。

若 $a_n=n+\alpha+\beta/n+o(1/n)$，利用
$b_n=n+3/4-1/(32n)+O(n^{-2})$ 得到
$\log(a_n/b_n)=(\alpha-3/4)/n+O(n^{-2})+o(n^{-2})$。有界望远镜和迫使 $\alpha=3/4$。此时

$$
g_{n+1}-g_n=\frac{2(\beta+1/32)}{n^2}+o(n^{-2}),\qquad
g_\infty-g_n=\frac{2(\beta+1/32)}n+o(n^{-1}).
$$

故 $\eta_n$ 有正极限，但 $\beta$ 没有被这些前提强制取定。

设 $m=2n+\varepsilon$、$A_n=a_ma_{m+1}$，$A_n^\infty=b_mb_{m+1}$，则

$$
\log(A_n/A_n^\infty)=\tfrac12(g_{m+2}-g_m).
$$

按同一宇称求和仍为有界望远镜和。所以存在的偶、奇比率极限 $L_0,L_1$ 满足 $L_0L_1=1$；若 $a_n=n+\alpha_{n\bmod2}+o(1)$，则 $\alpha_0+\alpha_1=3/2$。

若更精确地
$a_n/b_n=1+A_\varepsilon n^{-1/2}+B_\varepsilon n^{-1}+O(n^{-1-\delta})$，$\delta>0$，对相邻两项取对数，$n^{-1/2}$ 的不收敛和先迫使 $A_0+A_1=0$；剩下 $n^{-1}$ 的对数和再迫使

$$
B_0+B_1=A_0^2.
$$

Taylor 剩项为 $O(n^{-3/2})+O(n^{-1-\delta})$，可和，故没有用未控余项抵消谐和发散。

**CHECK / VALUE。** 这些是“若展开存在”的约束，不是展开存在性证明，更不提供固定有限位集的强渐近。

<a id="a3"></a>

## A3 — CLAIM：有界范数比与 Carleman 不排除平方根块漂移（THM）

**HYP。** 作为抽象 Jacobi 对照模型，取 $g_j=-c(-1)^j/\sqrt{j+1}$、$\eta_j=e^{g_j-g_0}$，

$$
h_j=\tfrac12\bigl((j+1)^{-1/2}+(j+2)^{-1/2}\bigr),\qquad
a_j=b_j e^{c(-1)^jh_j},\quad c\in\mathbb R.
$$

**PROOF。** $a_j^2/b_j^2=\eta_{j+1}/\eta_j$，$\eta_j$ 有界且正，$a_j\asymp j+1$，故 $\sum1/a_j=\infty$。Taylor 展开 $h_j=j^{-1/2}(1-3/(4j)+O(j^{-2}))$，得到交替平方根调制；这与 A2 的宇称约束相容。

令 $m=2n+\varepsilon$、$s=(-1)^\varepsilon$，逐项展开指数可得

$$
\begin{aligned}
a_ma_{m+1}&=m^2+\tfrac52m+\tfrac{cs}{2}\sqrt m+\tfrac54+O_c(m^{-1/2}),\\
a_{m-1}^2+a_m^2&=2m^2+(1+4c^2)m+3cs\sqrt m+O_c(1).
\end{aligned}
$$

第一式用 $cs(h_m-h_{m+1})=cs/(2m^{3/2})+O(m^{-5/2})$；第二式用 $e^{\pm2ch}=1\pm2ch+2c^2h^2\pm(4/3)c^3h^3+O(h^4)$。两平方项中线性调制相消到 $\sqrt m$ 阶，平方调制留下 $4c^2m$。所以块对角漂移按 $n$ 为 $\delta=8c^2$，下文临界量变为 $\theta=\rho-c^2$。

**CHECK。** 这是正 Jacobi 链及有界范数 coboundary 的抽象模型，不是实际 Euler 测度的反例，也没有证明其测度与 $\mu_\infty$ 双侧可比。它只排除“仅由有界范数比及 Carleman 推出无漂移”的推理。

<a id="a4"></a>

## A4 — CLAIM：形式 q 的一次系数与共同可微展开的障碍（THM）

**HYP。** 使用 CCMq24 的单素数通用形式系列，$q=p^{-1}$。$D_n$ 是 $(n+1)\times(n+1)$ Hankel 行列式，$\widehat\Delta_n=D_n(q)/D_n(0)$、$\widehat\Delta_{-1}=1$。外部精确输入为

$$
[q]\widehat\Delta_n=2\sqrt2\sum_{k=0}^n\alpha_k,\qquad
\alpha_k=(-4)^{-k}\binom{2k}{k},\qquad
\frac{a_n(q)^2}{b_n^2}
=\frac{\widehat\Delta_{n-1}\widehat\Delta_{n+1}}{\widehat\Delta_n^2}.
$$

**PROOF。** 取一次系数得到 $2\sqrt2(\alpha_{n+1}-\alpha_n)$。形式正平方根在常数 $b_n>0$ 处唯一，且 $(n+1)\alpha_{n+1}=-(n+1/2)\alpha_n$，因此

$$
a_n'(0)=\sqrt2 b_n(\alpha_{n+1}-\alpha_n)
=-\frac{\sqrt2(4n+3)}{2(n+1)}b_n\alpha_n
=(-1)^{n+1}2\sqrt{2/\pi}\sqrt n\left(1+\frac{3}{8n}+O(n^{-2})\right).
$$

最后用中心二项系数 Stirling 展开。若共同 $C^1$ 邻域上有
$a_n(q)=\kappa(q)(n+c(q)+d(q)/n)+R_n(q)$ 且 $R_n'(0)=o(\sqrt n)$，求导再除以 $n$ 先得 $\kappa'(0)=0$；此时主项导数有界，而实际导数有交替 $\sqrt n$ 主项，矛盾。共同复邻域的全纯版本若在固定圆上 $\sup|R_n|=o(\sqrt n)$，Cauchy 公式给出同一导数门，故也不成立。

这个否证不由固定实 $q$ 的余项趋零推出。例子
$R_n(q)=(-1)^{n+1}\sqrt n\,q e^{-n^4q^2}$ 对固定非零实 $q$ 极快趋零，且实轴上 $\sup|R_n|=O(n^{-3/2})$，但 $R_n'(0)=(-1)^{n+1}\sqrt n$。所以交换微分与指标极限必须有共同邻域控制。

**CHECK / OPEN。** $q$ 是把实际 $p$ 的通用矩系列写作 $q=p^{-1}$ 的形式变量；改变 $p$ 同时改变频率 $\log p$，这里不固定该频率。[更正记录](../../sources/audits/semilocal-extracts/corrections.md)纠正第一阶段 N06 的相关措辞。本项不覆盖路线 C 的实际 $\sigma$ 变形。

<a id="a5"></a>

## A5 — CLAIM：先取 q² 系数的块漂移（THM）

**HYP。** 继续 A4 的形式系列。外部 Theorem 7.3 的精确二次差分输入，记 $y_j=[q^2]a_j(q)^2$、$Y_j={}_2F_1(1,j+1/2;j+1;-1)$，为

$$
y_j-y_{j-1}=
\bigl(8j^2+22j+6-(16j^2+8j+3)Y_j\bigr)\alpha_j^2.
$$

**PROOF。** Euler 积分把 $Y_j$ 写成 $\mathbb E(1+T)^{-1}$，$T\sim\operatorname{Beta}(j+1/2,1/2)$。令 $X=1-T$；$\mathbb EX=1/(2(j+1))$、$\mathbb EX^2=3/(4(j+1)(j+2))$，$\mathbb EX^3=O(j^{-3})$。对 $1/(2-X)$ 展开至二次，余项由 $0\le X\le1$ 及三阶矩控制，得到

$$
Y_j=\tfrac12+\frac1{8j}-\frac1{32j^2}+O(j^{-3}),\qquad
\alpha_j^2=\frac1{\pi j}\left(1-\frac1{4j}+O(j^{-2})\right).
$$

代入括号，其一次项为 $16j$，因此 $y_j-y_{j-1}\to16/\pi$。望远镜和及 Cesàro 得 $y_j/j\to16/\pi$。

令 $L_j=[q](../README.md)$、$M_j=[q^2](../README.md)$，则
$L_j\sim-4\sqrt{2/\pi}(-1)^j j^{-1/2}$、$M_j\sim16/(\pi j)$。形式开平方和相乘给出

$$
[q^2]\frac{A_n(q)}{A_n(0)}
=\tfrac12(M_m+M_{m+1})-\tfrac18(L_m-L_{m+1})^2=o(1/m).
$$

两主项分别为 $16/(\pi m)$，精确抵消；而
$[q^2](a_{m-1}^2+a_m^2)/n\to64/\pi$。对 $Q_n(q,z)=(B_n(q)-z)/A_n(q)$ 的形式商展开，一次归一化块项是 $O(n^{-3/2})$，其二次交叉项为 $O(n^{-3})$。$A_n(0)\sim4n^2$，所以

$$
\lim_{n\to\infty}n\,[q^2](Q_n(q,z)-Q_n(0,z))=-16/\pi,
$$

对谱参数紧集一致。证明只使用固定有限阶系数的代数和指标极限。

**CHECK / OPEN。** $64/\pi$、$-16/\pi$ 是 $[q^2]$ 后的极限，不是固定非零 q 的 $\delta$。没有共同 q 邻域余项控制，就不能交换这两个过程。本阶段未运行随稿形式系列程序。

<a id="a6"></a>

## A6 — CLAIM：块余项门及其常数项的规范自由（THM-COND）

**HYP。** 固定宇称 $m=2n+\varepsilon$，经 $(-1)^n$ 酉符号变换后非对角为正；

$$
A_n=a_ma_{m+1},\quad D_n=a_{m-1}^2+a_m^2,\quad
B_n=-D_n+4\rho m+\rho-\tfrac14,
\quad P_n=A_{n-1}/A_n,\quad Q_n(z)=(B_n-z)/A_n.
$$

若

$$
\begin{aligned}
A_n&=4n^2+a_1n+a_{1/2}\sqrt n+a_0+R_A(n),\\
B_n&=-8n^2+b_1n+b_{1/2}\sqrt n+b_0+R_B(n),\\
\sum_n n^{-3/2}(|R_A(n)|+|R_B(n)|)&<\infty,
\end{aligned}
$$

则

$$
\begin{aligned}
P_n&=1-2/n+(1+a_1/4)/n^2+3a_{1/2}/(8n^{5/2})+r_P(n),\\
Q_n(z)&=-2+(a_1/2+b_1/4)/n+(a_{1/2}/2+b_{1/2}/4)/n^{3/2}
+q_2(z)/n^2+r_Q(n,z),\\
q_2(z)&=(b_0-z)/4+a_0/2-a_1^2/8-a_1b_1/16,\\
\sum_n\sqrt n\bigl(|r_P(n)|+\sup_{z\in K}|r_Q(n,z)|\bigr)&<\infty
\end{aligned}
$$

对每个谱参数紧集 $K$ 成立。

**PROOF。** 可和性先给出 $R_A=o(n^{3/2})$，故 $A_n/(4n^2)\to1$，大指标可以反演。对不含 $R$ 的有限多项式部分做 $1/(1+x)$ 展开与 $\sqrt{n-1}$ Taylor 展开，逐项得到显示的系数。余项由有限幂次的 $O_K(n^{-3})$、$(|R_A(n-1)|+|R_A(n)|+|R_B(n)|)/n^2$ 以及乘以趋零因子的同类项控制；乘 $\sqrt n$ 后由 HYP 及移位等价性可和。由有界 $z\in K$ 得一致性。

**CHECK。** 此加权条件允许常数 $R_A,R_B$，所以同时更换 $a_0\mapsto a_0+c$、$R_A\mapsto R_A-c$ 不改变实际链，也不破坏 HYP。$q_2$ 此时是所选分解的系数，不能称为唯一逐点渐近不变量；要如此解释，至少另要求相应余项 $o(1)$。见[更正记录](../../sources/audits/semilocal-extracts/corrections.md)。

<a id="a7"></a>

## A7 — CLAIM：真实块漂移非负及非临界量（THM-COND）

**HYP。** A1 成立；两宇称都有有限极限
$\alpha_\varepsilon=\lim(A_n-A_n^\infty)/n$、$\delta_\varepsilon=\lim(D_n-D_n^\infty)/n$。后续在每个宇称各自使用 $\delta=\delta_\varepsilon$，不预设二者相同。

**PROOF。** 若 $\alpha_\varepsilon\ne0$，$\log(A_n/A_n^\infty)=\alpha_\varepsilon/(4n)+o(1/n)$ 的和有固定符号谐和发散，与 A2 的有界块望远镜矛盾，故 $\alpha_\varepsilon=0$。

令 $X=(a_{m-1}/b_{m-1})^2$、$Y=(a_m/b_m)^2$，$u=b_{m-1}^2$、$v=b_m^2$。另一宇称的零块漂移给出 $XY=1+o(1/n)$。加权 AM–GM 得

$$
D_n-D_n^\infty=uX+vY-u-v
\ge 2\sqrt{uv}(\sqrt{XY}-1)-(\sqrt u-\sqrt v)^2=o(n)-O(1).
$$

除以 $n$ 得 $\delta_\varepsilon\ge0$。对 A6 的更具体前件
$A_n=A_n^\infty+\xi\sqrt n+R_A$、$D_n=D_n^\infty+\delta n+\chi\sqrt n+R_D$，再要求 $R_A,R_D=o(n)$ 及其 $n^{-3/2}$ 加权可和，得到

$$
P_n=1-2/n+\pi_n,\qquad
Q_n(z)=-2+(2+2\theta)/n+\sigma/n^{3/2}+\zeta_n(z),
\quad\theta=\rho-\delta/8,\quad\sigma=\xi/2-\chi/4,
$$

且 $\sum\sqrt n(|\pi_n|+\sup_K|\zeta_n|)<\infty$。这里的 $\sigma$ 是平方根块系数，不是路线 C 的测度变形参数。

**CHECK / OPEN。** 真实有限位链的两个漂移极限、逐点余项和加权门均未由有界范数比证明。形式 q² 的 A5 不能满足或替代这些 HYP。

<a id="a8"></a>

## A8 — CLAIM：非临界实际解与 LC/LP（THM-COND）

**HYP。** A7 最后的递推余项门；$\theta,\sigma$ 为实数，$\theta\ne0$。研究实际递推
$u_{n+1}+Q_n(z)u_n+P_nu_{n-1}=0$。固定参数；谱参数在任意固定紧集 $K$。

**PROOF：模型平衡。** 取 $\varphi_n=e^{\gamma\sqrt n}n^d$。前后比率分别为

$$
\begin{aligned}
\varphi_{n+1}/\varphi_n&=1+\frac\gamma{2\sqrt n}
+\frac{d+\gamma^2/8}{n}
+\frac{-\gamma/8+\gamma d/2+\gamma^3/48}{n^{3/2}}+O(n^{-2}),\\
\varphi_{n-1}/\varphi_n&=1-\frac\gamma{2\sqrt n}
+\frac{-d+\gamma^2/8}{n}
+\frac{-\gamma/8+\gamma d/2-\gamma^3/48}{n^{3/2}}+O(n^{-2}).
\end{aligned}
$$

递推残差的 $n^{-1}$、$n^{-3/2}$ 系数为 $\gamma^2/4+2\theta$、$\gamma d+3\gamma/4+\sigma$。所以

$$
\gamma_\pm^2=-8\theta,\qquad d_\pm=-\tfrac34-\sigma/\gamma_\pm.
$$

这一步只得到模型；以下构造实际解，避免把重根 1 的冻结矩阵误用作普通 Perron 分离根系统。

**PROOF：$\theta>0$。** $\gamma_\pm=\pm i\tau$、$\tau=\sqrt{8\theta}$，$\Re d_\pm=-3/4$。以两个模型组成
$\Phi_n=\begin{pmatrix}\varphi_n^+&\varphi_n^-\\\varphi_{n-1}^+&\varphi_{n-1}^-\end{pmatrix}$。前后比率给出 $\det\Phi_n=\gamma_+n^{-2}(1+O(n^{-1/2}))$，故 $\|\Phi_n\|=O(n^{-3/4})$、$\|\Phi_n^{-1}\|=O(n^{5/4})$。

实际转移矩阵 $T_n=\begin{pmatrix}-Q_n&-P_n\\1&0\end{pmatrix}$ 满足
$\Phi_{n+1}^{-1}T_n\Phi_n=I+C_n$，且
$\|C_n\|\le C_K(n^{-3/2}+\sqrt n(|\pi_n|+\sup_K|\zeta_n|))$。所以 $\sum\|C_n\|<\infty$。令 $H_n$ 为从 $n$ 到无穷的有序积，满足 $H_n=H_{n+1}(I+C_n)$、$H_n\to I$；大指标时各因子可逆，积和逆都收敛。$X_n=\Phi_nH_n^{-1}$ 恰满足 $X_{n+1}=T_nX_n$，两列独立且各自为对应模型的 $1+o_K(1)$ 倍。递推有限反推得到整个尾域的基本解。

**PROOF：$\theta<0$。** 取 $\gamma_\pm=\pm\kappa$、$\kappa=\sqrt{-8\theta}$。不含 $\pi,\zeta$ 的局部转移矩阵的特征值为
$\lambda_n^\pm=1+\gamma_\pm/(2\sqrt n)+(-1-\theta-\sigma/\gamma_\pm)/n+O(n^{-3/2})$，间隙为 $\kappa n^{-1/2}(1+O(n^{-1/2}))$。特征框架取第一行均为 1、第二行为 $1/\lambda_n^\pm$，其逆为 $O(\sqrt n)$；相邻框架的变换为 $I+F/n+O(n^{-3/2})$，$F$ 的对角为 $1/4$。

对角增加的 $1/(4n)$ 给出
$d_n^\pm=1+\gamma_\pm/(2\sqrt n)+(d_\pm+\gamma_\pm^2/8)/n+O(n^{-3/2})$。非对角 $F_{ij}/n$ 用 $H_{ij}=-(F_{ij}/n)/(\lambda_n^i-\lambda_n^j)=O(n^{-1/2})$ 的近恒等变换消去；$H_{n+1}-H_n=O(n^{-3/2})$，剩余矩阵 $R_n$ 满足 $\sum\|R_n\|<\infty$，实际系数误差贡献正是 HYP 的 $\sqrt n$ 加权和。

在该坐标的对角系统上，较小/较大模式的跨指标比率乘积有界于 $C e^{-c(\sqrt n-\sqrt m)}$（$n\ge m$）。变分求和时，衰减方向取前向和、增长方向的校正取后向和；相应 Green 核的模均有统一上界。取起点使 $C\sum_{n\ge n_0}\|R_n\|<1/2$，在有界相对误差序列空间中，此 Volterra 算子是收缩。迭代得到每一模式的一列解；尾和趋零给出相对误差 $o_K(1)$，两种主指数不同保证独立。最后
$\log d_n^\pm=\gamma_\pm/(2\sqrt n)+d_\pm/n+O(n^{-3/2})$，求和并吸收非零常数，得到实际基本解

$$
u_n^\pm(z)=e^{\gamma_\pm\sqrt n}n^{d_\pm}(1+o_K(1)).
$$

**PROOF：Weyl 分类。** $\theta>0$ 时两基本解的模为 $n^{-3/4}(1+o(1))$，均平方可和，所以该半线块在无穷端 LC。$\theta<0$ 时一支指数增长、一支指数衰减，恰有一维平方可和解，所以 LP。对非实谱参数，结合规则左端的一条边界约束，块亏指数分别为 $(1,1)$、$(0,0)$。

**CHECK / OPEN。** 误差和解构造对固定参数及 $K$ 一致，不对 $\theta\to0$ 一致。实际有限位 HYP 仍 OPEN；此条件定理不结清一般半局部亏指数记录，也不改变 adelic Heun 的 `UNVER-SEMILOCAL-DEFICIENCY OPEN`。

<a id="a9"></a>

## A9 — CLAIM：纯无穷位实际解的误差范围与临界停止点（THM / 限定）

**HYP。** $a_n=b_n$、固定 $\lambda>0$，$\rho=2\pi\lambda^2$；取固定 $K\Subset\mathbb C\setminus\mathbb R$。此时 $\delta=\xi=\chi=0$、$\theta=\rho$、$\sigma=0$。精确系数的代数展开给出 A8 中 $\pi_n=O(n^{-2})$、$\zeta_n(z)=O_K(n^{-2})$。

**PROOF。** A8 的振荡构造现在有 $\|C_n\|=O_K(n^{-3/2})$，所以 $\|H_n-I\|\le C_K\sum_{j\ge n}j^{-3/2}=O_K(n^{-1/2})$。两列模型模相同，实际第一分量的相对误差也为这一阶。于是

$$
u_n^\pm(z)=n^{-3/4}e^{\pm i4\sqrt\pi\lambda\sqrt n}
\bigl(1+O_K(n^{-1/2})\bigr).
$$

这是由本稿显示的有序尾积直接得到的实际差分误差，不以仅形式代入为依据，也不以未核对的外部二阶差分定理代替。纯无穷位 LC 已在基线承载，本稿只增加实际解及固定参数误差的证明接口；$\lambda\to0$ 的常数控制、其他固定有限位及完整原截断误差不在此结论中。

临界 $\theta=0$ 不由 A8 推出。若 $\sigma\ne0$，形式四分之一次指数满足 $\gamma^2=-16\sigma$、幂次 $-5/8$，相应间隙需要 $n^{3/4}$ 加权；若 $\sigma=0$，形式 Euler 指数满足 $d(d+1)+p_2+q_2=0$，需要 $n$ 加权。A8 的 $\sqrt n$ 门均不足：在 $n_k=k^8$ 上取误差 $n_k^{-3/4}$，前者要求的和发散而 $\sqrt n$ 和收敛；在 $n_k=k^4$ 上取 $n_k^{-1}$，后者同样如此。它们是余项条件的反例，不是实际链的 LC/LP 反例。

**CHECK / OPEN。** 不对上述临界形式模型宣称实际解或分类。`A-PR-ARCHIMEDEAN-WKB THM-COND`、`UNVER-DISCRETE-WKB-ERROR OPEN` 的完整需求只按原状态引用；本地固定参数证明不自行改标。没有 THM-CA 或算法重放输入。

## VALUE：本稿的可用增量

范数比给出严格但有限的约束；形式 q 给出明确不可交换量词；实际块门给出完整的非临界解构造和条件性 Weyl 分类。以上均未证明固定 Euler 链满足强渐近门，未提供真实基态或全参数 (NX)。阶段类型与限缩集中在[报告](../../sources/audits/semilocal-extracts/extraction-report.md)及[更正记录](../../sources/audits/semilocal-extracts/corrections.md)。

## SOURCE：局部锚点到冻结原文

| 本区锚点 | 原文定位 |
|---|---|
| [A1](#a1) | SJW:D:111–223 |
| [A2](#a2) | SJW:D:224–330 |
| [A3](#a3) | SJW:E:414–510 |
| [A4](#a4) | SJW:D:331–446 |
| [A5](#a5) | SJW:E:541–647 |
| [A6](#a6) | SJW:E:149–247 |
| [A7](#a7) | SJW:E:325–413；SJW:F:62–241 |
| [A8](#a8) | SJW:F:242–534 |
| [A9](#a9) | SJW:F:584–620；SJW:F:242–340 |

SJW 的 D–I 为 `paper/appendices/` 中相应字母的整合附录；CODE 为 `code/ccm_finite_S_intervals.py`。完整路径、行段及散列在[锚点清单](../../sources/audits/semilocal-extracts/baseline/extraction-claims.json)逐项给出；代码只读作算法定位，未执行。
