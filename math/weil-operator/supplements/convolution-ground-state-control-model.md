# 卷积基态结构的控制模型

2026-10-25 整理。保留 NS-1—NS-4 的完整模型、证明和与真实 Weil 族的逐项区别。它改变了真实素数幂及极点结构，纯虚模型还用了负频率权重；不是实际 zeta 算子或实际 NX 的反例。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [ground-space-division.md](ground-space-division.md)


## 来源单元：nx-structural-model.md，原第 1—294 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

# NX 的结构诊断：全参数单偶、全实基态变换与负谱底逃逸

日期：2026-10-16。仓库参照固定为 `Lorie-nyan/RH@ec90440859af849f3bae114ef99c3a91bfc1e312`。这是同轮作者研究的控制模型，不是对真实 ζ 算子的反例，也不是独立复查。

**结论。** 存在一个保留真实阿基米德对数主型的具体窗口卷积家族，在每个窗口都具有单重偶基态、非零均值和全实单根的基态 Fourier 变换，均值甚至有正的渐近下界，但其谱底按负指数逃往负无穷。因此这些结构性质本身不能推出统一有限谱下界。模型改变了真实算术与极点结构，且其中纯虚频率的系数为负；这一差别不能略去。进一步把离轴频率移离虚轴的单个四元组模型会发生无限多次宇称交叉，不能保留全参数 NX。共同虚部的无限 bandpass 核也不能直接沿处处正核的 Perron–Frobenius 机制完成加强。

## 1. 一个保留真实阿基米德主型的家族

令

\[
\nu(s)=\frac{e^{-|s|/2}}{1-e^{-2|s|}},\qquad
\Psi(t)=\int_{\mathbb R}(1-\cos ts)\nu(s)\,ds\ge0.
\]

这是仓库阿基米德乘子减去常数后的正部分，\(\Psi(t)\asymp\log(2+|t|)\) 于无穷远。对 \(I_a=(-a,a)\)，把函数零延拓到实轴，定义闭型

\[
h_a[f]=\frac1{2\pi}\int_{\mathbb R}\Psi(t)|\widehat f(t)|^2dt
=\frac12\iint_{\mathbb R^2}\nu(x-y)|f(x)-f(y)|^2dxdy.
\]

其自伴算子记作 \(H_a\)。型域是支于 \([-a,a]\) 的对数 Fourier 能量空间。它稠定、闭、非负，具有紧预解：有界型范数给 Fourier 高频尾的一致消失，而物理支撑固定，Kolmogorov–Riesz 判据给紧嵌入。\(H_a\) 的核为零，因为零能量迫使零延拓函数几乎处处为常数。

固定 \(c>0\)、\(\delta>0\)，定义

\[
\boxed{\quad A_a=H_a-cC_{\delta,a},\qquad
(C_{\delta,a}f)(x)=\int_{-a}^a\cosh(\delta(x-y))f(y)dy.\quad} \tag{NS1}
\]

每个窗口的扰动有界、秩二；因此闭型域、紧预解和下半有界性全部保留。记

\[
u_a(x)=\cosh(\delta x),\quad v_a(x)=\sinh(\delta x),\quad
N_a=\|u_a\|_2^2=a+\frac{\sinh(2\delta a)}{2\delta}.
\]

则

\[
C_{\delta,a}=|u_a\rangle\langle u_a|-|v_a\rangle\langle v_a|. \tag{NS2}
\]

添加任意固定标量常数不改变下文的单性、宇称或逃逸结论；取 \(\delta<1/2\) 还可让这些人工频率位于真实临界带的高度范围内。

## 2. 机制一：纯虚 rank-two 模型完全闭合

### 2.1 每个窗口的谱底均单、偶，且均值非零

**定理 NS-1。** 对每个 \(a>0\)，\(A_a\) 的最低特征值 \(\theta(a)\) 单重；其单位基态可以唯一选成非负实偶函数 \(\psi_a\)，且

\[
\int_{-a}^a\psi_a(x)dx>0.
\]

证明：绝对值收缩给 \(h_a[|f|]\le h_a[f]\)。又因为 \(\cosh(\delta(x-y))>0\)，

\[
\langle f,C_{\delta,a}f\rangle
\le\langle |f|,C_{\delta,a}|f|\rangle,
\]

除非 \(f\) 在非零集合上具有共同复相位，否则严格不等。因此每个基态都必须具有共同相位，取相位后非负。若底空间维数至少二，先取两个正交基态并分别调成非负；它们必须有几乎不交的非零支撑。两者之差却是同时具有正负值的基态，严格模收缩使其 Rayleigh 商下降，矛盾。故谱底单重。反射与算子交换，唯一非负单位基态于是为偶。非负且非零立即给均值严格正。证毕。

此处用了 Perron–Frobenius 的实际变分机制；不需要预设逐点严格正，也不借用真实 NX。

### 2.2 全部 Fourier 零点为实且简单

**引理 NS-2（本模型中的合法除零）。** \(F_a(z)=\widehat\psi_a(z)\) 的所有零点均为简单实零点。

证明：先设 \(F_a(r)=0\)、\(r\notin\mathbb R\)。定义

\[
g(x)=i e^{irx}\int_{-a}^{x}e^{-iry}\psi_a(y)dy.
\]

则 \(g\in H^1_0(I_a)\)，\(\widehat g(z)=F_a(z)/(z-r)\)。因此

\[
F_*(z)=\frac{z-\overline r}{z-r}F_a(z)
\]

仍是同窗口型域函数的 Fourier 变换。在实轴上 \(|F_*|=|F_a|\)，故范数、阿基米德型量以及完整自相关函数都相同。卷积扰动 \(C_{\delta,a}\) 的型量是自相关与 \(\cosh(\delta s)\) 在有限支撑上的配对，也相同。所以 \(F_*\) 对应另一基态。单性要求 \(F_*\) 为 \(F_a\) 的常数倍，与非恒定比值矛盾。

若实点 \(r\) 是至少二重零，令 \(G=F_a/(z-r)\)、\(J=F_a/(z-r)^2\)。两次除法的物理函数属于 \(H^1_0\) 与零延拓 \(H^2\)，因而在型域。实轴恒等式 \(|G|^2=\overline{F_a}J\) 及相应自相关恒等式给

\[
q_a[g]=q_a[\psi_a,j]=\theta(a)\langle\psi_a,j\rangle
=\theta(a)\|g\|^2.
\]

所以 \(g\) 也是基态，与单性矛盾。证毕。

本证明只使用卷积型、自相关不变与底空间变分，完整解释了为何模型具有与 Route A 一样的全实零点结构；并未假设正的零点测度。

### 2.3 谱底、真基态与均值的明确渐近

**定理 NS-3。** 当 \(a\to\infty\) 时，

\[
\boxed{\quad
\theta(a)=-cN_a+O_{\delta}(1)
\sim-\frac{c}{4\delta}e^{2\delta a}.\quad} \tag{NS3}
\]

并且

\[
\left\|\psi_a-\frac{u_a}{\sqrt{N_a}}\right\|_2
=O_{c,\delta}(e^{-\delta a}),\qquad
\int\psi_a\longrightarrow\frac2{\sqrt\delta}. \tag{NS4}
\]

证明：由 \(H_a\ge0\) 及 (NS2)，\(A_a\ge-cN_aI\)。另一方面，\(u_a/\sqrt{N_a}\) 的正主型量对 \(a\ge1\) 一致有界。具体地，零延拓后的上确界与总变差都一致有界，故

\[
\|\tau_s(u_a/\sqrt{N_a})-u_a/\sqrt{N_a}\|_2^2
\le C_\delta\min\{|s|,1\}.
\]

将它与 \(\nu(s)\) 配对，利用 \(\int\min\{|s|,1\}\nu(s)ds<\infty\)，得到常数 \(M_\delta\)。该偶测试方向上的 rank-two 项恰为 \(-cN_a\)，因此

\[
-cN_a\le\theta(a)\le-cN_a+M_\delta.
\]

对真正的偶单位基态，

\[
\theta(a)=h_a[\psi_a]-cN_a
\left|\left\langle u_a/\sqrt{N_a},\psi_a\right\rangle\right|^2.
\]

配合 \(h_a\ge0\) 和上述上界，得到重叠平方至少为 \(1-M_\delta/(cN_a)\)，即向量估计。最后

\[
\int\frac{u_a}{\sqrt{N_a}}
=\frac{2\sinh(\delta a)}{\delta\sqrt{N_a}}
\longrightarrow\frac2{\sqrt\delta},
\]

而均值误差不超过 \(\sqrt{2a}\) 乘向量误差，趋于零。证毕。

因此这里不只是逐参数均值非零：均值有一致正的渐近下界，仍不能排除负谱底逃逸。

本模型还实际出现一个保持单偶与均值非零的零能量首次接触。若 \(\|f\|_2=1\)、支撑于 \([-a,a]\)，则 \(|\widehat f(t)|\le\sqrt{2a}\)。取 \(R=\pi/(4a)\)，Plancherel 给 \(|t|>R\) 上至少一半 Fourier 质量，因而

\[
h_a[f]\ge\frac12\inf_{|t|>\pi/(4a)}\Psi(t)\longrightarrow+\infty
\quad(a\downarrow0).
\]

与此同时 \(c\|C_{\delta,a}\|=cN_a=O(a)\)，所以小窗口谱底严格正。窗口嵌套给 \(\theta(a)\) 单调不增；下文的伸缩论证给连续性，而 (NS3) 给大窗口严格负。因此存在首次 \(a_*\in(0,\infty)\) 满足 \(\theta(a_*)=0\)，且 NS-1、NS-2 的全部结构在该窗口仍成立。一般的零能量接触并不在这些结构条件下迫使均值消失或基态重数增加。

### 2.4 失去的是紧性与实零缺口

令 \(\mathcal F_a=F_a/F_a(0)\)。由 (NS4)，对固定紧致实区间，\(\mathcal F_a\) 与以下明确函数的差为 \(O(\sqrt a e^{-\delta a})\)：

\[
\frac{\delta\{\delta\cos(az)+z\coth(\delta a)\sin(az)\}}
{\delta^2+z^2}. \tag{NS5}
\]

表面奇点 \(z=\pm i\delta\) 可去。特别地，在有界 \(s\) 区间上

\[
\mathcal F_a(s/a)\longrightarrow\cos s.
\]

因此存在正实零点趋于零，其第一正零点满足 \(a\rho_1(a)\to\pi/2\)；后者可由 \(\cos s\) 的首零点两侧符号和小区间上的正下界直接取得。其归一化曲率为

\[
-\mathcal F_a''(0)
=a^2-\frac{2a}{\delta}\coth(\delta a)+\frac2{\delta^2}+o(1)
\sim a^2. \tag{NS6}
\]

这里二阶矩误差以 \(C a^{5/2}e^{-\delta a}\) 控制。于是均值非消失没有提供固定实零缺口，也没有提供曲率一致上界。物理质量集中在不断外移的两个边缘层，正是该模型的紧性缺失。

## 3. 机制二：单个真正带通四元组会发生宇称交叉

固定 \(\gamma>0\)，改为

\[
C_{\delta,\gamma,a}(x,y)
=\cosh(\delta(x-y))\cos(\gamma(x-y)),
\qquad A_a^{(\sigma)}=H_a+\sigma cC_{\delta,\gamma,a},
\quad\sigma\in\{-1,+1\}. \tag{NS7}
\]

所有人工频率均满足 \(|\Re z|=\gamma>0\)。\(\sigma=+1\) 对应正的四元组频率权重；\(\sigma=-1\) 是前述负号的调制版本。这个机制的结果是准确的失败诊断：**两种符号都不能保持全参数单偶基态。**

令

\[
\begin{aligned}
S&=\frac{\sinh(2\delta a)}{2\delta},&
L&=\frac{\sin(2\gamma a)}{2\gamma},\\
J&=\frac12\int_{-a}^a\cosh(2\delta x)\cos(2\gamma x)dx,&
R&=\frac12\int_{-a}^a\sinh(2\delta x)\sin(2\gamma x)dx.
\end{aligned}
\]

偶块是
\(|\cosh\delta x\cos\gamma x\rangle\langle\cdot|-|\sinh\delta x\sin\gamma x\rangle\langle\cdot|\)，
奇块则是
\(|\cosh\delta x\sin\gamma x\rangle\langle\cdot|-|\sinh\delta x\cos\gamma x\rangle\langle\cdot|\)。各自两个非零特征值准确为

\[
\lambda_{\pm}^{\rm e}
=\frac{a+J\pm\sqrt{(S+L)^2-R^2}}2,
\qquad
\lambda_{\pm}^{\rm o}
=\frac{a-J\pm\sqrt{(S-L)^2-R^2}}2. \tag{NS8}
\]

它们满足 \(\lambda_+>0>\lambda_-\)。这里

\[
\begin{aligned}
J&=\frac{\delta\sinh(2\delta a)\cos(2\gamma a)
+\gamma\cosh(2\delta a)\sin(2\gamma a)}{2(\delta^2+\gamma^2)},\\
R&=\frac{\delta\cosh(2\delta a)\sin(2\gamma a)
-\gamma\sinh(2\delta a)\cos(2\gamma a)}{2(\delta^2+\gamma^2)}.
\end{aligned}
\]

因为 \(\limsup|R|/S\le\delta/\sqrt{\delta^2+\gamma^2}<1\)、\(L=O(1)\)，两根式之差为 \(O(1)\)。故

\[
\lambda_\pm^{\rm e}-\lambda_\pm^{\rm o}=J+O(1),\qquad
J=\frac{e^{2\delta a}}{4(\delta^2+\gamma^2)}
\{\delta\cos(2\gamma a)+\gamma\sin(2\gamma a)\}
+O(e^{-2\delta a}). \tag{NS9}
\]

阿基米德主型不会抹掉这个指数尺度的振荡。理由如下：上述各 rank-two 像空间内，每个单位向量的 \(h_a\) 能量对大 \(a\) 一致有界。将 \(x=a-u\) 代入右边缘层，缩放后的 Gram 趋于

\[
\int_0^\infty e^{-2\delta u}
|A\cos(\gamma a-\gamma u)+B\sin(\gamma a-\gamma u)|^2du
\]

的固定正定矩阵的旋转；\(\gamma>0\) 使其最小特征值严格正。左边缘由宇称决定。于是归一化向量的上确界、总变差一致有界，前述平移差估计适用。结合 \(H_a\ge0\)，两个扇区真实谱底满足

\[
\begin{array}{ll}
\sigma=-1:&\theta_{\rm e}-\theta_{\rm o}=-cJ+O_{c,\delta,\gamma}(1),\\
\sigma=+1:&\theta_{\rm e}-\theta_{\rm o}=+cJ+O_{c,\delta,\gamma}(1).
\end{array} \tag{NS10}
\]

\(J\) 沿交替窗口序列具有正、负指数大值。因此偶、奇偏好无限交替。两条扇区谱底连续：伸缩到 \((-1,1)\) 后，\(\Psi(t/a)-\Psi(t/b)\) 的上确界随 \(a/b\to1\) 趋零，而有限秩核连续。前一个事实可从 \(\sup_t|t\Psi'(t)|<\infty\) 得到；利用 \(\nu(s)=\sum_{k\ge0}e^{-(2k+1/2)|s|}\) 可逐项验证该界。因此在交替序列之间有无穷多个窗口满足 \(\theta_{\rm e}=\theta_{\rm o}\)，完整基态至少二重。

这条结果只处理固定的单四元组与给定阿基米德背景，不能推断真 ζ 的无限四元组贡献同样必然造成交叉；不同高度、虚部和完整算术的共同反馈尚未估计。

## 4. 机制三：无限 bandpass 核与直接正核路线的界限

考虑共同 \(\delta>0\) 的无限调制

\[
J_\delta(s)=\cosh(\delta s)k(s),
\]

其中 \(k\) 是非零实连续 tempered 函数，且其分布 Fourier 支撑避开 \((-\gamma_0,\gamma_0)\)，\(\gamma_0>0\)。有限变差频率测度在带外的 Fourier 变换是此类的具体例子，包括绝对收敛的无限余弦级数。

**命题 NS-4。** 这样的 \(J_\delta\) 不可能处处非负。

证明：若 \(J_\delta\ge0\)，则 \(k\ge0\)。取非零 \(\widehat h\in C_c^\infty(-\gamma_0/4,\gamma_0/4)\)，则 \(h\) 为 Schwartz 整函数，\(\widehat{|h|^2}\) 支于 \((-\gamma_0/2,\gamma_0/2)\)。频率支撑分离给

\[
\int_{\mathbb R}k(s)|h(s)|^2ds=0.
\]

但 \(k\) 连续、非负且非零，在一个开区间上严格正；非零整函数 \(h\) 不可能在该开区间恒为零，故左边严格正，矛盾。证毕。

所以“保留频率真空，同时让新增的增长卷积核处处正，从而逐窗口应用 NS-1”这一直接机制无法成功。此结论不排除变号核仍具有单偶基态，也不排除不同虚部的无限叠加或更精细的扇区比较。本文没有构造满足频率真空与全参数 NX 的更强反例。

## 5. 与真实 Weil 族的逐项边界

| 性质 | 纯虚模型 | 真实 Weil 族对应边界 |
|---|---|---|
| 真实阿基米德对数主型、固定窗口闭型与紧预解 | 保留，减去常数不影响结论 | 可共享这些型域和除零工具 |
| 窗口嵌套与固定卷积结构 | 保留 | 模型并非任意逐窗口重选矩阵 |
| 全参数 simple-even、均值非零 | 完整证明，且均值趋正数 | 真实 NX 仍是未证输入 |
| 基态变换全实单根 | 完整证明 | 源于卷积、自相关与单性；不是算术识别 |
| 全部真实素数幂及真实极点项 | 未保留 | 不能把模型算子称作完整 Weil 算子 |
| 频率真空 \(|\Re z|\ge\gamma_0\) | 不满足，人工频率为 \(\pm i\delta\) | ζ 没有实的非平凡零点，故不能有这种零点位置 |
| 零点项的正重数权重 | 不满足：\(-c\cosh\delta s\) 的频率系数为负 | 真零点权重为正；\(+c\cosh\delta s\) 反而产生奇负方向 |
| 真 Riemann 核 \(K\) 的无限调和族和超指数近零簇 | 未证明、未植入 | 不能把模型当作拥有所有 GAP2 输入的反例 |

因此本稿证明的是：**NX 所提供的定性谱底结构，加上这里保留的卷积、对数主型和全实零点工具，本身不供应统一谱下界。** 它没有反驳“真实 NX 加上完整真实算术足以推出 GAP2”，更没有反驳真实 NX⇒RH。纯虚位置和负频率权重是两个分别需要标出的偏离，不能把排除 \(\gamma=0\) 说成唯一差别。

