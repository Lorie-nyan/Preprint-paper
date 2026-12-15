# 强加权除零算子及其 Jordan 结构

2026-10-25 整理。仅保留 CS-1、CS-5—CS-6、零 Jordan 链的正度量障碍，并完整附上 WS-2 双侧尾除法证明。这里 Z 是 Xi 的不同零点集合，m=sqrt(K/(8 cosh(x/2)))，F_g 是 mg 的 Fourier 变换；Q0 是 g 属于 L2 且 mg 具有对数 Fourier 能量的域，N0 是全部 K 的导数除以 m 在 L2 中的闭包。非零谱为 Xi 零点倒数，几何重数为一，代数重数保留原零点重数；算子未被证明自伴。未迁入依赖整个临界型构造的 CS-2—CS-4、CS-7 或商空间度量方案。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)
- [derivative-cluster-exhaustion.md](derivative-cluster-exhaustion.md)


## 来源单元：critical-sign-closure.md，原第 91—104 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

### 2.1 紧支撑泛函不能同时消去全部核导数

**定理 CS-1。** 设 \(S\) 为实线上的紧支撑分布。若

\[
S(K^{(j)})=0\qquad(j=0,1,2,\ldots),
\]

则 \(S=0\)。

证明：\(H(t)=S_x(K(x+t))\) 在 \(|\Im t|<\pi/4\) 解析；紧支撑使所有逐阶分布配对合法。\(H^{(j)}(0)=0\) 对所有 \(j\) 成立，所以 \(H\) 在该连通条带恒零。沿实轴作 Fourier 变换，得到 \(\widehat S(-\xi)\widehat K(\xi)=0\)。\(\widehat K=\Xi/4\) 在零点附近的某个实开区间非零，而 \(\widehat S\) 是整函数。因此 \(\widehat S\) 在实开区间为零，进而恒零，故 \(S=0\)。证毕。

特别地，若紧支撑分布泛函 \(\ell\) 满足 \(\ell(\eta_j)=0\) 对所有 \(j\) 成立，则令 \(S(\phi)=\ell(\phi/K)\)，仍为紧支撑分布，遂得 \(\ell=0\)。有限点值、有限阶局部导数、紧支撑积分核都包含在此类中。


## 来源单元：weighted-sign-selection.md，原第 68—124 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 3. 除去一个零点：真实型域中的 cardinal 函数

下面的构造不需要上述完全性。设 \(z_0\in Z\)，重数 \(d\ge1\)，并写

\[
A_{z_0}=\frac{\Xi^{(d)}(z_0)}{d!}\ne0,\qquad
C_{z_0}(z)=\frac{\Xi(z)}{A_{z_0}(z-z_0)^d}. \tag{WS6}
\]

这是整函数，\(C_{z_0}(z_0)=1\)，在所有其它不同零点处为零。

**命题 WS-2（cardinal 函数的快速物理尾）。** 存在光滑函数 \(f_{z_0}\)，使
\(\widehat f_{z_0}=C_{z_0}\)，且

\[
g_{z_0}=f_{z_0}/m\in\mathcal Q_0.
\]

对充分大的 \(|x|\)，有

\[
|f_{z_0}(x)|\le C_{z_0}^{\ast}
e^{(9/2-2d)|x|}e^{-\pi e^{2|x|}}, \tag{WS7}
\]

并有同类的逐阶导数界。

证明：先对 \(\widehat K(z)/(z-z_0)\) 作一次除法。定义

\[
u_1(x)=-i e^{iz_0x}\int_x^\infty e^{-iz_0y}K(y)dy.
\]

则 \((-i\partial_x-z_0)u_1=K\)。因为 \(\widehat K(z_0)=0\)，当 \(x<0\) 时同一函数可写成
\(i e^{iz_0x}\int_{-\infty}^x e^{-iz_0y}K(y)dy\)，所以两端都用向外尾积分估计，而不会产生未消去的指数增长项。

重复除法 \(d\) 次。其合法性来自原零点的重数：第 \(r<d\) 次除法后的 Fourier 变换仍在 \(z_0\) 消失。等价的右尾公式为

\[
u_d(x)=\frac{(-i)^d}{(d-1)!}e^{iz_0x}
\int_x^\infty(y-x)^{d-1}e^{-iz_0y}K(y)dy. \tag{WS8}
\]

原点前 \(d\) 个消失矩给出相应左尾公式。对 \(x\) 大，利用

\[
|K(x+s)|\le C e^{9x/2}e^{-\pi e^{2x}}
\exp[-(2\pi e^{2x}-9/2)s],\qquad s\ge0,
\]

及 \(|e^{-iz_0s}|\le e^{|\Im z_0|s}\)，积分得到
\(u_d=O(e^{(9/2-2d)x}e^{-\pi e^{2x}})\)；左端同理。常系数微分方程反复给出导数界。取 \(f_{z_0}=4u_d/A_{z_0}\) 即得所需变换。

由 \(K\) 的单项正下界，(WS7) 保证 \(f_{z_0}/m\in L^2\)；而 \(f_{z_0}\) 光滑双指数衰减，故其对数 Fourier 型能量有限。因此 \(g_{z_0}\in\mathcal Q_0\)。证毕。

这一点不能只靠“\(C_{z_0}\) 是整函数”推断；零矩造成的双侧尾消去是型域证明的核心。


## 来源单元：critical-sign-closure.md，原第 224—319 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 5. 机制三：显式 Hilbert–Schmidt 除零算子

### 5.1 真正强加权空间内的构造

令 \(\kappa=\int K=\Xi(0)/4>0\)、\(k_0=K/\kappa\)。对 \(g\in L^2(dx)\)，\(f=mg\)，定义

\[
\boxed{\quad
(Bg)(x)=\frac{i}{m(x)}\int_{-\infty}^{x}
\left[f(y)-\left(\int f\right)k_0(y)\right]dy.\quad} \tag{CS5}
\]

括号积分为零，因此也可用右尾积分表示。

**定理 CS-5。** \(B\) 是 Hilbert–Schmidt 算子，且 \(B:L^2\to\mathcal Q_0\) 有界。它满足

\[
F_{Bg}(z)=\frac{F_g(z)-F_g(0)\Xi(z)/\Xi(0)}{z}. \tag{CS6}
\]

证明：在 \(x\ge0\) 用右尾，在 \(x<0\) 用左尾。未减去 \(k_0\) 的加权 Volterra 部分的 Hilbert–Schmidt 范数平方准确为

\[
2\int_0^\infty\frac{\int_x^\infty m(y)^2dy}{m(x)^2}dx<\infty. \tag{CS7}
\]

因为

\[
m(x)^2\sim\frac{\pi^2}{4}e^{4x}e^{-\pi e^{2x}},\qquad
\frac{\int_x^\infty m(y)^2dy}{m(x)^2}=O(e^{-2x}).
\]

靠近原点无奇点。减去源项为有界 rank-one 算子，其输出向量由 \(K\) 的更快尾界保证平方可积。因此 \(B\) 为 HS。

写 \(h=mBg\)，则 \(-ih'=f-(\int f)k_0\in L^2\)，且 \(h\in L^2\)；所以 \(\|h\|_{H^1}\le C\|g\|_2\)。对数 Fourier 主型受 \(H^1\) 范数控制，给出到 \(\mathcal Q_0\) 的有界性。微分方程的 Fourier 变换即 (CS6)。证毕。

此外 \(\operatorname{Ran}B\) 含全部 \(C_c^\infty\) 向量：给定 \(h/m\in C_c^\infty\)，取输入 \((-ih')/m\)，其物理均值为零，(CS5) 返回 \(h/m\)。故 \(B\) 的像含真实型核。

### 5.2 全部非零谱和零 Jordan 阶梯

**定理 CS-6。**

\[
\ker B^n=\operatorname{span}\{K^{(j)}/m:0\le j<n\}. \tag{CS8}
\]

且 \(B\) 的非零谱恰为 \(1/z\)，\(z\) 遍历 \(\Xi\) 的零点。若 \(z\) 重数为 \(d\)，则对应特征值几何重数为一、代数重数为 \(d\)。

证明：(CS6) 在 \(F=\Xi p\) 上就是多项式的反向除法 \(p\mapsto(p-p(0))/z\)，归纳得到 (CS8)。反之每次 \(BF=0\) 都迫使 \(F\) 为 \(\Xi\) 的常数倍，逐层回代给出精确等号。

若 \(Bg=\lambda g\)、\(\lambda\ne0\)，则

\[
(1-\lambda z)F_g(z)=F_g(0)\Xi(z)/\Xi(0).
\]

\(F_g(0)=0\) 会迫使 \(g=0\)，故 \(\Xi(1/\lambda)=0\)。反过来，\(\Xi(z)/(z-z_0)\) 的左右尾 ODE 保证它属于本空间并给出特征向量。广义链由 \(\Xi(z)/(z-z_0)^k\)、\(1\le k\le d\) 张成；(CS6) 直接给上三角单 Jordan 块。不能再延长，因为第 \(d+1\) 次除法产生不可去极点。紧算子的每个非零谱点均为有限重特征值，所以这已穷尽非零谱及其代数重数。证毕。

于是还得到严格的 Fredholm 行列式恒等式

\[
\det{}_2(I-zB)=\frac{\Xi(z)}{\Xi(0)}. \tag{CS9}
\]

理由是 HS 正则行列式按全部非零特征值的 genus-one 乘积定义，CS-6 给其因子；\(\Xi\) 的 Hadamard 乘积与偶性消去线性指数因子。这里不需要非零根向量完备，更没有把 \(B\) 宣称为自伴。

预解也能准确写出。令 \(H(z)=\Xi(z)/\Xi(0)\)，若 \(H(w)\ne0\)，则 \((I-wB)^{-1}\) 在 Fourier 表示中为

\[
F(z)=\frac{zG(z)-wG(w)H(z)/H(w)}{z-w}. \tag{CS9a}
\]

\(z=w\) 的奇点可去。紧 Fredholm 理论与已确定的核保证这是实际有界逆；\(w\) 接近一个 \(d\) 重零时，\(H(w)^{-1}\) 给出恰好 \(d\) 阶预解极点。这进一步核对了上述 Jordan 重数，也表明要从真实 theta 公式取得参数一致逆界，需要支付 \(H(w)\) 的实际下界，而不能仅以 \(B\) 紧为由宣称正度量已经稳定。

## 6. 正度量尝试：三个不能省掉的退化层次

### 6.1 全空间上的严格正度量不可能存在

由 (CS8)，

\[
B(K/m)=0,\qquad B(K'/m)=iK/m.
\]

若某个严格正定内积使 \(B\) 对称，则

\[
\langle K/m,B(K'/m)\rangle_M
=\langle B(K/m),K'/m\rangle_M=0,
\]

左边却是 \(i\|K/m\|_M^2\ne0\)。因此未投影 \(B\) 的全空间严格正对称度量不存在，即使 RH 成立也一样。有限阶 jet 减项只截掉有限层，仍有任意长的零 Jordan 链。

故有限窗“基态型加均值平方”的正度量若取到全线极限，不能期待保持全空间一致正定；至少必须退化掉整个 \(\mathcal N_0\)。普通 \(L^2\) 中全部核导数稠密，因而在那个空间中任何有界正度量若消去全部导数就只能为零；强加权空间与普通空间的区别在这里成为实质问题。

