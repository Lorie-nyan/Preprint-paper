# 平滑 Möbius 和的增长指数与方差障碍

本文从停止活动的 Möbius 边界专题保留两个独立结果：固定正测度高度集上的增长指数，以及真实素数块不能满足指定独立平方预算的反例。这里只保留实际线性权，不保留原 audit_zero–audit_ten 的调度层。完整两块联合预算、CORE/BOX 出口及增长高度的其他推导不列为当前研究计划。

令
\[
 M_y(s)=\frac1{\log y}\sum_{n\le y}\mu(n)n^{-s}\log(y/n),\quad y>1,
\qquad A_J(X)=\int_1^X\int_J|\zeta(1/2+it)M_y(1/2+it)|^2dt\,dy,
\]
其中 $J\subset\mathbb R$ 有界、可测且有正测度。所有高度集和余量先固定。

## 无零半平面给出的线性权界

假设 $1/2\le b<1$ 且 $\zeta(s)\ne0$ 于 $\Re s>b$。每个 $a\in(b,1)$、$0<\epsilon<1$ 满足
\[
 |M_y(1/2+it)|\ll_{b,a,\epsilon}
 y^{a-1/2}(1+|t|)^\epsilon/\log y\quad(y\ge2).
\]
该输入是条件，未由本定理证明。

### A.1 自足的内缩半平面倒数次幂界

先证明从 (A.H) 推出
\[
\frac1{\zeta(\sigma+it)}\ll_{b,a,\epsilon}(1+|t|)^\epsilon
\qquad(\sigma\ge a),\tag{A.6}
\]
其中在 $s=1$ 把倒数按零值延拓。这里 $a>b$ 的正距离在取极限前固定。

设 $d=a-b>0$、$|t|\ge4$，以 $2+it$ 为圆心，选
\[
r_1=\tfrac12,\quad r=2-a,\quad
r_2=2-b-d/2,\quad R=2-b-d/4.
\]
因为 $b<a<1$，有 $r_1<r<r_2<R<3/2$。半径 $R$ 的闭圆盘位于 $\Re s>b$ 且远离极点 $1$。因此可取全纯 $g(s)=\log\zeta(s)$，在圆心与绝对收敛 Euler 对数相同。半径 $r_1$ 的盘全部位于 $\Re s\ge3/2$，故 $|g|\le C$。

在较大圆盘上，Euler 求和给 $\zeta(s)\ll_{b,a}(1+|t|)^C$：例如对 DLMF 25.2.8 取 $N=\lceil|t|\rceil$；该盘的实部有固定正下界，积分余项至多 $|s|N^{-\Re s}/\Re s$，有限和及极点项均为固定多项式大小。于是 $\Re g(s)\le C_{b,a}\log(2+|t|)$。Borel–Carathéodory 定理应用于半径 $R,r_2$，加上圆心 $g$ 有界，得到
\[
\max_{|s-(2+it)|\le r_2}|g(s)|\ll_{b,a}\log(2+|t|).
\]
Hadamard 三圆定理用于 $g$，在半径 $r$ 给
\[
\max_{|s-(2+it)|\le r}|g(s)|
\ll_{b,a}\{\log(2+|t|)\}^{q},
\quad q=\frac{\log(r/r_1)}{\log(r_2/r_1)}<1.
\]
对 $a\le\sigma\le2$，点 $\sigma+it$ 属于该盘，故
$|1/\zeta(\sigma+it)|\le\exp(C\log^q(2+|t|))\ll_\epsilon(1+|t|)^\epsilon$。
$\sigma\ge2$ 用绝对收敛 Euler 乘积；$|t|\le4,a\le\sigma\le2$ 用 $1/\zeta$ 在紧集的全纯性及有界性。由此得 (A.6)。此证明没有从“无零”直接跳到定量倒数界，也没有假定简单零点或最右零点存在。

### A.2 在原线性权上移线，不改变平滑阶数

令 $s=1/2+it$。在 $\Re z=1$，绝对收敛 Dirichlet 级数及二阶 Perron 核给
\[
(\log y)M_y(s)
=\frac1{2\pi i}\int_{1-i\infty}^{1+i\infty}
\frac{y^z}{z^2\zeta(s+z)}\,dz.\tag{A.7}
\]
标量核 $\frac1{2\pi i}\int_{(1)}v^zz^{-2}dz$ 等于 $\log v$（$v>1$），等于零（$0<v\le1$）；例如对 $v\ne1$ 闭合相应半平面取留数，$v=1$ 直接积分为零。故实数 $y$、整数端点以及 $n=y$ 的零权都已覆盖。

置 $c=a-1/2>0$。在 $c\le\Re z\le1$ 内，$1/\zeta(s+z)$ 全纯；其在 $s+z=1$ 处是零而非极点，$z=0$ 始终在移线左侧。由 (A.6)，沿高度 $\pm V$ 的横边积分为 $O_{y,t,b,a,\epsilon}(V^{-2+\epsilon})$，因此趋零。移至 $\Re z=c$ 后，纵线积分绝对收敛，且
\[
\begin{aligned}
|M_y(s)|
&\ll\frac{y^c}{\log y}
\int_{\mathbb R}\frac{(1+|t+v|)^\epsilon}{c^2+v^2}\,dv\\
&\ll_{c,\epsilon}\frac{y^c(1+|t|)^\epsilon}{\log y}.
\end{aligned}
\]
第二步用 $1+|t+v|\le(1+|t|)(1+|v|)$，以及 $\epsilon<1$ 保证尾部 $|v|^{-2+\epsilon}$ 可积。这证明 A.1。移线极限先对每个固定 $y,t$ 进行；所得显式上界随后对所有 $y,t$ 一致，不以随 $T$ 缩小的 $c$ 偷换常数。

## 固定高度增长指数

**定理。** 记 $\Theta=\sup\{\Re\rho:\zeta(\rho)=0,0<\Re\rho<1\}$。则
\[
 \limsup_{X\to\infty}\frac{\log(1+A_J(X))}{\log X}=2\Theta.
\]
对每个固定 $0<p<1$，把 $y$ 积分限制为 $[X^p,X]$ 后增长指数不变。

**上界。** 若 $\Theta<1$，前节取任意 $\Theta<a<1$ 给 $A_J(X)\ll_{J,a}X^{2a}/\log^2(2X)$，再令固定 $a\downarrow\Theta$。若 $\Theta=1$，直接从 $|\mu(n)|\le1$ 得 $|M_y(1/2+it)|\ll\sqrt y/\log y$，故 $A_J(X)\ll_J X^2/\log^2(2X)$。$1<y<2$ 时 $M_y=1$，不影响幂指数。

**下界所需的 Mellin 论证。** 假设 $A_J(X)\ll X^r$，$r>0$。对每个 $\alpha>(r-1)/2$，分部积分给
\[
 \int_J\int_1^\infty |\zeta(1/2+it)M_y(1/2+it)|^2y^{-1-2\alpha}\,dy\,dt<\infty.
\]
取可数 $\alpha_n\downarrow(r-1)/2$，一次选出共同满测度的 $t_*$，并排除 $\zeta(1/2+it_*)=0$ 的离散集合。令 $s_*=1/2+it_*$。Cauchy–Schwarz 给
\[
 F(z)=\int_1^\infty (\log y)M_y(s_*)y^{-z-1}\,dy
\]
在 $\Re z>(r-1)/2$ 局部一致绝对收敛：配对 $M_yy^{-1/2-\alpha_n}$ 与 $(\log y)y^{-1/2-\Re z+\alpha_n}$，后一平方积分有限。在初始绝对收敛半平面交换有限和与积分得
\[
 F(z)=\frac1{z^2\zeta(s_*+z)}.
\]
因此该半平面上的亚纯恒等式 $z^2\zeta(s_*+z)F(z)=1$ 排除其中 $s_*+z$ 的任何零点。它推出 $\Re s>r/2$ 无零；若该域含 $z=0$，左端在 $0$ 处也会为零而矛盾。

若原增长指数 $\lambda<2\Theta$，选 $\max(\lambda,0)<r<2\Theta$，则增长指数定义给 $A_J(X)\ll X^r$。当 $r\ge1$，所得无零域与 $\Theta$ 的上确界定义矛盾；当 $r<1$，它排除了已有的临界线零点，也矛盾。所以指数恰为 $2\Theta$，不要求上确界达到或零点简单。

**长尾。** 令 $\lambda=2\Theta\ge1$。对任意充分小 $\varepsilon>0$，有 $A_J(U)\ll U^{\lambda+\varepsilon}$，并有无界序列 $X_k$ 满足 $A_J(X_k)\ge X_k^{\lambda-\varepsilon}$。取 $p(\lambda+\varepsilon)<\lambda-\varepsilon$，则 $A_J(X_k^p)=o(A_J(X_k))$。非负性给上界；这条序列给同一指数的下界。令 $\varepsilon\downarrow0$ 即得结论。

## 壳方差迫使的零点信息

令
\[
 S(y)=\sum_{n\le y}\frac{\mu(n)}n\log(y/n),\quad E(y)=1-S(y),\quad
 a_X=\frac2X\int_{X/2}^XE(y)\,dy.
\]
若存在固定 $d>0,K\ge0$，使全部充分大整数 $X$ 满足
\[
 \frac2X\int_{X/2}^X|E-a_X|^2dy\ll X^{-d}\log^KX,
\]
则 $\zeta(s)\ne0$ 于 $\Re s>1-d/2$。

**证明。** 取 $N_k=\lfloor(3/2)^k\rfloor$。相邻壳重叠长度 $\gg N_k$；Cauchy–Schwarz 给
$|a_{N_{k+1}}-a_{N_k}|\ll N_k^{-d/2}\log^{K/2}N_k$。几何尾可求和，得到常数 $c$ 及
$a_{N_k}=c+O(N_k^{-d/2}\log^{K/2}N_k)$。任意中间整数壳与相邻壳的重叠同样给
\[
 \int_{X/2}^X|E-c|^2dy\ll X^{1-d}\log^KX.
\]
故 $\int_1^\infty|E-c|dy/y<\infty$。直接交换绝对收敛级数与积分（$\Re z>0$）得到
\[
 \int_1^\infty E(y)y^{-z-1}dy
 =\frac1z-\frac1{z^2\zeta(1+z)}.
\]
乘以实 $z>0$ 并令 $z\downarrow0$，右端趋零；左端常数部分趋 $c$，余项由可积性趋零，故 $c=0$。壳上 Cauchy–Schwarz 再给
$\int_R^{2R}|E|y^{-\sigma-1}dy\ll R^{-d/2-\sigma}\log^{K/2}R$。
所以 Mellin 积分在 $\Re z>-d/2$ 全纯，$z-z^2\int E y^{-z-1}dy$ 延拓 $1/\zeta(1+z)$，排除所述半平面零点。

## 真实素数块的独立平方反例

固定整数 $j\ge2$，令 $X=\lfloor T^{j^2}\rfloor$、$\ell_X=1+\log X$、$U=X^2/(16T^j\ell_X)$，
\[
 r_y=S(y)/\log y,\quad I_T(x)=2\sqrt x(e^{1/(2T)}-1),
\quad\mathcal P_y(x)=\frac1{\log y}\sum_{x<n\le e^{1/T}x}\frac{\Lambda(n)}{\sqrt n}-r_yI_T(x),
\]
\[
 P_j(T)=\int_{X/2}^X\int_U^{2U}|\mathcal P_y(x)|^2\frac{dx}{x}dy.
\]
对每个 $0<\varepsilon<j^2$ 和固定 $B\ge0$，
\[
 P_j(T)\ne O_{j,\varepsilon,B}(T^{2j^2-j-2-\varepsilon}\log^B(2T)).
\]
因此 $j\ge3$ 时，$\limsup P_j/(XT^{j-1}\log^B(2T))=+\infty$。

**证明。** 记 $F_T=\sum_{x<n\le e^{1/T}x}\Lambda(n)n^{-1/2}-I_T$，$d\nu_X=\mathbf1_{[X/2,X]}dy/\log^2y$，$m_X$ 为 $E$ 关于 $\nu_X$ 的均值、$n_X=\nu_X([X/2,X])$。因为 $\mathcal P_y=(F_T+E(y)I_T)/\log y$，直接展开正交恒等式给
\[
 P_j=n_X\|F_T+m_XI_T\|^2+\|I_T\|^2\int|E-m_X|^2d\nu_X.
\]
范数取 $L^2([U,2U],dx/x)$，且 $\|I_T\|^2=4(e^{1/(2T)}-1)^2U\asymp U/T^2$。未加权均值最小化平方误差，故
\[
 \frac2X\int_{X/2}^X|E-a_X|^2dy\ll\frac{T^2\log^2X}{XU}P_j(T).
\]
若假定定理所否定的上界，对每个整数 $N$ 取 $T=N^{1/j^2}$，于是 $X=N$。代入得到前节的壳方差界，$d=1+\varepsilon/j^2>1$、$K=B+3$。它将排除 $\Re s>1/2-\varepsilon/(2j^2)$ 的零点，与 Hardy 的临界线零点存在定理矛盾。对于 $j\ge3$，目标 $XT^{j-1}$ 对应 $d=2-(2j+1)/j^2>1$，同样矛盾。原有限和与积分在有界参数区间局部有界，故没有最终一致上界等价于所述无穷上极限。

这只否定该实际 $\mathcal P$ 的指定独立平方预算。若另一真实块 $\mathcal H$ 与它的和满足 $\|\mathcal P+\mathcal H\|^2\ll XT^{j-1}$，则沿上述大值子列，逆三角式给 $\|\mathcal H\|^2/P_j\to1$，精确展开给归一化交叉内积趋于 $-1$。后一句是给定联合预算后的 Hilbert 空间推论，不能省去其联合预算输入。

## 来源及审查范围

本稿重组原 MB-COV-606 的倒数界与 Perron 证明、MB-COV-607 的增长指数、MB-RED-110 的一次满测度 Mellin 选择，以及 MB-COV-708 的张量方差与跨尺度恢复。未声称完整原项目已经完成；本次未重跑数值或新增独立复核。标准外部输入为 Euler 乘积/亚纯延拓、临界线零点存在、Borel–Carathéodory 和 Hadamard 三圆定理，所用前件已在证明中列出。
