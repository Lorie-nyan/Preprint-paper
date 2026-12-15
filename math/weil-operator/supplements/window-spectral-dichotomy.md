# 扩张窗口的谱底二分与退化强预解极限

2026-10-25 整理。保留无条件 N-A—N-G：固定平移近零族、统一有限下界与 RH 的等价、负分支弱逃逸、强预解趋零。未保留后续 NX 估计计划。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)


## 来源单元：nx-identification.md，原第 7—14 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 1. 对象、来源状态与 NX 的实际输出

写 $a=\log\lambda$、$I_a=(-a,a)$，以 $A_a$ 表示主稿 `G2-OBJECT` 的加性坐标完整算子。内积对第二变元线性，变换约定为

$$\widehat f(z)=\int_{\mathbb R}f(x)e^{-izx}\,dx.$$

记完整型为 $q_a$，谱底 $\theta(a)=\min\operatorname{Sp}A_a$。若 $f$ 支撑于 $I_b\subset I_a$，则 $q_a[f]=q_b[f]$；在较大窗口中新出现、平移长度大于原支撑直径的素数幂，其自相关为零。故这些型在紧支撑光滑函数上定义同一个全线代数型 $q$，并且 $\theta(a)$ 单调不增。此处“全线型”暂不表示存在闭型或全线自伴算子。


## 来源单元：nx-identification.md，原第 17—183 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 2. 真 theta 核的全线卷积零方程

令

$$h(u)=\frac\pi2u^2(2\pi u^2-3)e^{-\pi u^2},\qquad
K(x)=e^{x/2}\sum_{n\ge1}h(ne^x).$$

按 GAP2 主稿已经校准的 Riemann 函数归一化，$K$ 实偶且

$$\widehat K(z)=\Xi(z)/4.\tag{N1}$$

对于 $x\ge0$，每一项均严格为正，所以由偶性 $K(x)>0$。逐项微分及 Gaussian 级数估计给任意固定整数 $r\ge0$ 常数 $C_r,M_r$，使

$$|K^{(r)}(x)|\le C_r e^{M_r|x|}e^{-\pi e^{2|x|}},\qquad |x|\ge1.\tag{N2}$$

这里偶性可以由求和公式获得，也可以由 (N1)、$\Xi(-z)=\Xi(z)$ 与 Fourier 唯一性获得；均不使用 RH。

设 $W$ 为完整 Weil 分布。对足够快衰减的 $f$，其卷积作用具体写成

$$\begin{aligned}
(\mathcal W f)(x)={}&\int_0^\infty\nu(s)\,[2f(x)-f(x+s)-f(x-s)]\,ds-C_\infty f(x)\\
&-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}[f(x+\log n)+f(x-\log n)]\\
&+\int_{\mathbb R}2\cosh\frac{x-y}{2}\,f(y)\,dy,
\end{aligned}\tag{N3}$$

其中 $\nu(s)=e^{s/2}/(2\sinh s)$，$C_\infty=\log\pi-\psi_\Gamma(1/4)$。若 $f\in C_c^\infty(I_a)$，则 $A_af=(\mathcal W f)|_{I_a}$。原子项在固定窗口上自然截为全部有效素数幂，极点项与主稿的秩二算子相同。

**命题 N-A（全线零方程；本次记录作者证明）。** 对每个固定实数 $b$，记 $K_b(x)=K(x-b)$，则 $\mathcal W K_b=0$。

**证明。** 仓库 `explicit-formula-proof.md` 的定理 EF 允许非紧支撑衰减类 (D′)。对任意 $\varphi\in C_c^\infty(\mathbb R)$，取由 $K_b$ 与 $\varphi$ 卷积构成的测试函数；(N2) 保证所有指数加权积分及所需导数积分收敛，因此其 Mellin–Fourier 变换在固定闭带上有任意多项式衰减，满足 (D′)。该变换含因子 $e^{-ibz}\Xi(z)/4$。在每个非平凡零点对应的频率 $z_\rho$ 上此因子为零。显式公式的零点侧绝对收敛且逐项为零，故 $\langle W*K_b,\varphi\rangle=0$。另一方面 (N2) 使 (N3) 在局部一致收敛并给连续函数：阿基米德零点附近由差值抵消 $1/s$ 奇性；远处和素数项由双指数衰减控制。因此分布等式即为逐点等式。证毕。

消费者是下一节的域内残差。这个等式不是全线自伴算子的核声明；特别不能由此预设一个唯一的全线基态。

## 3. 所有固定平移均产生域内近零向量

固定一个光滑截断方案 $\chi_a$，满足 $0\le\chi_a\le1$，$\chi_a=1$ 于 $|x|\le a-1$，$\chi_a=0$ 于 $|x|\ge a-1/4$，且一阶导数一致有界。只需考虑 $a\ge2$。令

$$u_{a,b}=\chi_aK_b\in C_c^\infty(I_a),\qquad H_{a,b}=(1-\chi_a)K_b.$$

**命题 N-B（平移近零族；本次记录作者证明）。** 对每个固定 $b$，存在 $c_b>0$、$C_b,M_b<\infty$，使所有充分大 $a$ 有

$$\|u_{a,b}-K_b\|_2+\|A_au_{a,b}\|_2
\le C_b e^{M_ba-c_be^{2a}}.\tag{N4}$$

常数可以在任意固定紧平移集 $|b|\le B$ 上一致；本命题不声称对随 $a$ 无界增长的平移一致。

**证明。** 设

$$S(H)=\sup_{y\in\mathbb R}e^{2|y|}(|H(y)|+|H'(y)|).$$

由 (N2)、截断导数界及 $H_{a,b}$ 的支撑，存在上述常数使

$$S(H_{a,b})\le C_be^{M_ba-c_be^{2a}}.\tag{N5}$$

例如可先用 $|y-b|\ge a-1-B$ 取得指数常数小于 $\pi e^{-2(1+B)}$，再吸收多项式与指数前因子。下面的粗界已经足够，无须追求最优 $c_b$。

在 (N3) 的阿基米德积分中，$0<s<1$ 时差值绝对值至多 $2s\|H'\|_\infty$，而 $s\ge1$ 时至多 $4\|H\|_\infty$。因 $\int_0^1s\nu(s)ds+\int_1^\infty\nu(s)ds<\infty$，该项加常数项被 $CS(H)$ 控制。极点项被

$$Ce^{|x|/2}\int e^{|y|/2}|H(y)|dy\le Ce^{a/2}S(H)$$

控制。对素数幂和，$|x\pm\log n|\ge\log n-|x|$ 给

$$\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}|H(x\pm\log n)|
\le e^{2a}S(H)\sum_{n\ge2}\frac{\log n}{n^{5/2}}.$$

因此 $\sup_{x\in I_a}|\mathcal WH(x)|\le Ce^{2a}S(H)$。由 N-A，

$$A_au_{a,b}=-(\mathcal WH_{a,b})|_{I_a},$$

其 $L^2$ 范数至多 $C\sqrt{2a}e^{2a}S(H_{a,b})$；把前因子吸收到 (N5) 即得残差界。向量尾界直接由 (N2) 积分。证毕。

**推论 N-C（平移全性）。** 有限线性组合 $\sum_{j=1}^Nc_jK_{b_j}$ 在 $L^2(\mathbb R)$ 中稠密，且每一固定有限组合都有共同窗口中的 $C_c^\infty$ 截断近零向量。

**证明。** 若 $g\in L^2$ 与所有 $K_b$ 正交，则 $\widehat g\,\overline{\widehat K}\in L^1$ 的逆 Fourier 变换恒为零，故该乘积几乎处处为零。$\widehat K=\Xi/4$ 非恒零且整，其实轴零集离散，因此 $\widehat K\ne0$ 几乎处处，得到 $g=0$。对有限组合使用 N-B 的三角不等式即可。证毕。

此处不需要 RH，也不需要预先知道 $\Xi$ 的实零点数量。实际消费者是全线统一下界的判定与下一节的弱逃逸。

## 4. 完整谱底的零／负无穷二分

**定理 N-D（统一半有界性已迫使正性；本次记录作者证明）。** 下列两项等价：

1. 存在有限常数 $C\ge0$，对所有 $a>0$ 有 $\theta(a)\ge-C$；
2. 对所有 $a>0$ 有 $A_a\ge0$。

因而配仓库已证 Weil 显式公式与 Weil 正性判据，二者均等价于 RH。

**证明。** 只证 1⇒2。任取 $f\in C_c^\infty(\mathbb R)$。由 N-C 可依次选择有限组合 $g_n$，使 $\|g_n-f\|_2\to0$；再以 N-B 对每个固定 $g_n$ 选足够大的窗口 $a_n$，获得 $v_n\in C_c^\infty(I_{a_n})$，使

$$\|v_n-f\|_2\to0,\qquad\|A_{a_n}v_n\|_2\to0,$$

并让 $I_{a_n}$ 包含 $f$ 的支撑。于是 $q[v_n]=\langle v_n,A_{a_n}v_n\rangle\to0$，$q[f,v_n]=\langle f,A_{a_n}v_n\rangle\to0$。统一下界给

$$q[f]=q[f-v_n]+2\operatorname{Re}q[f,v_n]-q[v_n]
\ge-C\|f-v_n\|_2^2+o(1),$$

从而 $q[f]\ge0$。每个固定窗口的紧支撑光滑函数为型核，因此正性延拓到完整闭型，得到 $A_a\ge0$。证毕。

**推论 N-E（谱底二分）。** 完整谱底满足精确二分

$$\mathrm{RH}\Longrightarrow\theta(a)\downarrow0,\qquad
\neg\mathrm{RH}\Longrightarrow\theta(a)\downarrow-\infty.\tag{N6}$$

**证明。** N-B 的 $b=0$ 向量范数趋于 $\|K\|_2>0$，Rayleigh 商趋于零，故 $\limsup\theta(a)\le0$。若 RH 成立，正性给 $\theta(a)\ge0$，因单调性故下降到零。若 RH 不成立，Weil 判据给某固定窗口有负方向。如果单调谱底极限有限，则尾部有统一下界，而较小窗口由单调性自动具有同一下界，N-D 将迫使 RH，矛盾。证毕。

该推论没有给出负无穷的速率，没有证明 NX 排除后一支；它把“找一个随窗口一致的有限下界”明确识别为一个充分且必要的全局算术任务。任意逐参数下界不够。

**定理 N-F（负窗口迫使单位基态弱逃逸；本次记录作者证明）。** 若存在 $a_0$ 使 $\theta(a_0)<0$，则任意选取的单位基态 $\psi_a$ 在零延拓后满足

$$\psi_a\rightharpoonup0\quad\text{于 }L^2(\mathbb R),\qquad a\to\infty.\tag{N7}$$

无需单性或固定宇称；对退化谱底中的任意单位选择均成立。

**证明。** 写 $\eta=-\theta(a_0)>0$。对 $a\ge a_0$，有 $|\theta(a)|\ge\eta$。对每个固定 $b$，

$$|\langle\psi_a,K_b\rangle|
\le\|K_b-u_{a,b}\|_2+\frac{\|A_au_{a,b}\|_2}{|\theta(a)|}\longrightarrow0.$$

这里用到完整算子的自伴性与真基态方程。由 N-C 的稠密性和 $\|\psi_a\|_2=1$，结论延拓到任意固定 $L^2$ 测试向量。证毕。

因此，若能证明真基态沿一条无界参数序列存在非零 $L^2$ 弱极限，就已经排除所有负窗口并推出 RH；这比识别为 $K/\|K\|$ 弱得多。但“有非零弱极限”仍须由真族估计获得，不能从单位范数推出。

## 5. 全线闭型与极限唯一性机制的精确限制

**定理 N-G（全线退化极限与 RH 下的不可闭性；本次记录作者证明）。** 无条件有

$$ (A_a-i)^{-1}P_a\longrightarrow iI\quad\text{强收敛},\tag{N7a}$$

且对每个固定 $\eta>0$，扩展谱投影 $\mathbf1_{\{|A_a|\ge\eta\}}P_a\to0$ 强收敛。把 $A_a$ 在 $L^2(I_a)^\perp$ 上补为零算子后，(N7a) 正是强预解收敛到零算子。

若另外假设 RH，则定义在 $C_c^\infty(\mathbb R)\subset L^2(\mathbb R)$ 上的正型 $q$ 不可闭。与此同时，将窗口实参数预解扩展为

$$R_a=(A_a+1)^{-1}P_a,$$

其中 $P_a$ 为限制并零延拓的投影，则 $R_a\to I$ 强收敛。

**证明。** 先证无条件部分。自伴性给 $\|(A_a-i)^{-1}\|\le1$。对 N-B 的近零向量，恒等式

$$ (A_a-i)^{-1}u_{a,b}-iu_{a,b}=-i(A_a-i)^{-1}A_au_{a,b}$$

和 $u_{a,b}\to K_b$ 给 (N7a) 在每个 $K_b$ 上成立，继而由稠密性和一致范数界在全空间成立。对于固定 $\eta$，谱定理给

$$\|\mathbf1_{\{|A_a|\ge\eta\}}u_{a,b}\|_2\le\eta^{-1}\|A_au_{a,b}\|_2\to0,$$

同样延拓到稠密闭包。该强预解收敛不控制谱底：N-E 的负无穷分支与它完全相容。

以下假设 RH。先取 $f\in C_c^\infty$ 使 $q[f]>0$。这样的函数确实存在：在任一固定窗口内调制非零光滑函数到高频，阿基米德符号的 $\log|t|$ 增长使型值趋于正无穷，固定窗口的原子与极点项为有界扰动。按 N-D 的对角构造取 $v_n\to f$，$q[v_n]\to0$ 及 $q[f,v_n]\to0$，令 $w_n=f-v_n$。则 $w_n\to0$ 于 $L^2$，而

$$q[w_n]\longrightarrow q[f]>0.$$

全线正型的 Cauchy–Schwarz 不等式给

$$q[w_n-w_m]=q[v_n-v_m]
\le(\sqrt{q[v_n]}+\sqrt{q[v_m]})^2\longrightarrow0.$$

这违反可闭性的判据，故不可闭。

再由正性 $\|R_a\|\le1$。对固定平移 $K_b$，N-B 给

$$\|R_aK_b-K_b\|_2
\le2\|K_b-u_{a,b}\|_2+\|A_au_{a,b}\|_2\to0,$$

其中 $R_au_{a,b}-u_{a,b}=-R_aA_au_{a,b}$。用 N-C 的稠密性和一致有界性得 $R_a\to I$ 强收敛。证毕。

这个结论不否定每个有限窗口闭型的正确性。它说明把所有窗口简单汇合成一个全线闭型，再凭一个唯一零特征向量来选择 $K$，会丢失本题真正的选择信息。强预解的极限无条件只看到零算子；GAP2 所需的方向信息位于这个退化极限中更细的边界／簇内选择尺度。

另外，对每个 $b$，$K_b$ 均满足同一卷积零方程。偶组合 $(K_b+K_{-b})/2$ 的变换为 $\Xi(z)\cos(bz)/4$。若 RH 成立，则它也全实零点、实偶且非零，且在 $b\ne0$ 时一般不与 $K$ 成比例。这是针对真 Weil 分布的极限方程非唯一性，不是替换算子的抽象矩阵反例。不能仅凭“偶、全实零点、解全线零方程”选出 $\Xi$。

