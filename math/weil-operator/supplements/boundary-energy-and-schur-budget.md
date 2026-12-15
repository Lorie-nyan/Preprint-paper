# 两模完整外尾矩阵与硬截断 Schur 预算反证

2026-10-25 整理。仅保留 LB-A—LB-D 完整证明及 HC-1—HC-2 全文。硬截断 K 的残差范数除以整个补空间最低分离量不能满足原方向预算；未否定实际预解作用、修正候选或 GAP2。未保留其后固定块选择与增长低块的继续研究方案。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)
- [derivative-cluster-exhaustion.md](derivative-cluster-exhaustion.md)


## 来源单元：low-block-selection.md，原第 7—349 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 1. 对象、精确尾恒等式及三条推进机制

记
\[
a=\log\lambda,\quad X=\lambda^2,\quad B=2\pi X,\quad
P_a=\mathbf1_{(-a,a)},\quad
C_a=K(a)>0,
\]
\[
K(x)=e^{x/2}\sum_{n\ge1}
\frac\pi2(ne^x)^2\bigl(2\pi(ne^x)^2-3\bigr)e^{-\pi n^2e^{2x}}.
\tag{LB1}
\]
Fourier 变换使用 $e^{-itx}$，单位化版本记为 $\mathscr F$。直接消费本次记录 literature-mechanisms 的 LM-1、LM-2 及 full-spectrum 的 FS-1、FS-2：$K$ 实偶正、$\widehat K=\Xi/4$、$\mathfrak W K^{(j)}=0$，以及
\[
q_a[P_a f]=\mathfrak w[(1-P_a)f]
\quad
f\in\operatorname{span}\{K^{(j)}:j\in J\},
\tag{LB2}
\]
其中 $J$ 任意固定有限集合。右侧是完整全局外尾型，全部积分和素数幂和绝对收敛，不预设一个全线闭半有界算子。

完整型采用原仓库符号：
\[
\begin{aligned}
\mathfrak w[\ell]
={}&\int_{\mathbb R}\Theta_\infty(t)|\mathscr F\ell(t)|^2dt
-2\Re\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
\int_{\mathbb R}\overline{\ell(x)}\ell(x+\log n)dx\\
&+\iint_{\mathbb R^2}
2\cosh\frac{x-y}{2}\,\overline{\ell(x)}\ell(y)\,dxdy,
\end{aligned}
\tag{LB3}
\]
其中
\[
\Theta_\infty(t)
=\Re\psi_\Gamma(1/4+it/2)-\log\pi
=\log|t|-\log(2\pi)+O(|t|^{-1})
\quad(|t|\ge1).
\tag{LB4}
\]
更粗的全局对数界、Lévy 核
$\nu(s)=e^{-|s|/2}/(1-e^{-2|s|})$ 以及 BV 型域来自固定源 Prolate Leakage and Near-Zero Spectral Clusters of the Semilocal Weil Operator 的完整闭型定义（源标签 def:form）及相邻引理；本稿只需 (LB4) 的标准 digamma 展开。

依次尝试并完成如下三个机制：边界尺度中的完整有符号矩阵；高阶导数修正的进一步降能；RH 多重零点下更锐尾方向的实际能量比较。最后单列尚未证明的全空间输入。

## 2. 能分辨抵消的边界坐标

只在原坐标 $(K,K'')$ 中记录矩阵主项，会得到秩一矩阵，丢掉决定最小特征值的项。因此先在外尾尺度 $B^{-1}$ 中作一个随参数变化、但精确可逆的坐标变换。

置
\[
r_a=\frac{K''(a)}{K(a)},\qquad
g_{0,a}(t)=\frac{K(a+t/B)}{C_a},
\]
\[
g_{1,a}(t)
=\frac{K''(a+t/B)-r_aK(a+t/B)}{4BC_a},
\qquad t\ge0.
\tag{LB5}
\]
对 $f=\alpha K+\gamma K''$，令
\[
z=\binom{A}{D}
=\binom{\alpha+r_a\gamma}{4B\gamma}.
\tag{LB6}
\]
于是外尾具有精确表达
\[
\ell(x)=(1-P_a)f(x)
=C_a\{A g_{0,a}(t)+D g_{1,a}(t)\},
\qquad t=B(|x|-a)\ge0.
\tag{LB7}
\]
这里两个分量都为偶尾；允许 $\alpha,\gamma$ 为复数。

**引理 LB-A（尾型及其一致误差）。** 当 $a\to\infty$，
\[
C_a=\pi^2\lambda^{9/2}e^{-\pi\lambda^2}
\left(1-\frac3B+O(e^{-3B/2})\right),
\tag{LB8}
\]
\[
r_a=B^2-11B+\frac{33}{4}+\frac6{B-3}
+O(B^2e^{-3B/2}).
\tag{LB9}
\]
以 $g_0(t)=e^{-t}$、$g_1(t)=te^{-t}$ 记极限函数。对 $j=0,1$，
\[
\|g_{j,a}-g_j\|_{L^1(0,\infty)}
+\|(g_{j,a}-g_j)'\|_{L^1(0,\infty)}
+\|g_{j,a}-g_j\|_2
\le \frac CB.
\tag{LB10}
\]
此外，存在固定 $c,C>0$，对充分大 $a$ 及全部 $t\ge0$，
\[
|g_{0,a}(t)|+|g_{1,a}(t)|+|g_{0,a}'(t)|+|g_{1,a}'(t)|
\le C(1+t)^3e^{-ct}.
\tag{LB11}
\]
后续任意固定阶微分也有同类多项式乘指数包络。

证明。$n=1$ 项恰为
\[
K_1(x)=\pi^2e^{9x/2}\left(1-\frac3{B_x}\right)e^{-B_x/2},
\qquad B_x=2\pi e^{2x}.
\]
$n\ge2$ 的和及任意固定阶导数，相对于首项至多为一个固定次幂的 $B_x$ 乘 $e^{-3B_x/2}$。这由
$\sum_{n\ge2}n^d e^{-(n^2-1)B_x/2}\le C_de^{-3B_x/2}$ 给出。(LB8) 因而成立。直接对两个幂次 $9/2,5/2$ 的 Gaussian 项微分，得到
\[
\frac{K_1''(x)}{K_1(x)}
=B_x^2-11B_x+\frac{33}{4}+\frac6{B_x-3},
\]
并由余项控制得到 (LB9)。

在 $x=a+t/B$，有 $B_x=Be^{2t/B}$。因此
\[
\frac{K_1(a+t/B)}{K_1(a)}
=e^{9t/(2B)}
\frac{1-3e^{-2t/B}/B}{1-3/B}
\exp\left[-\frac B2(e^{2t/B}-1)\right].
\tag{LB12}
\]
$e^{2t/B}-1\ge2t/B$ 给一致指数包络。对 $0\le t\le B^{1/2}$ 作 Taylor 展开，其差及一阶 $t$ 导数被
$CB^{-1}(1+t)^M e^{-ct}$ 控制；在 $t>B^{1/2}$，同一结论的积分形式由指数尾控制。将 (LB9) 的 $x$ 版本相减，主项为
\[
\frac{r(a+t/B)-r(a)}{4B}=t+O\bigl(B^{-1}(t+t^2)\bigr)
\]
于上述展开区间。全区间上则利用
$B(e^{4t/B}-1)\le4t e^{4t/B}$，由 (LB12) 吸收增长；对一阶导数完全同样。$n\ge2$ 余项在这些估计中小于 $O(B^{-1})$。积分即得 (LB10)–(LB11)。证毕。

下面所有矩阵误差均指在 $z=(A,D)$ 中的算子范数；若把误差未经变换直接写在 $(\alpha,\gamma)$ 中，将破坏最小方向上的有效性。

## 3. 阿基米德主矩阵：包括常数阶项

设
\[
H=\begin{pmatrix}1&1/2\\1/2&1/2\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1/2\\-1/2&-1/2\end{pmatrix}.
\tag{LB13}
\]
$H$ 正定，且
\[
z^*Hz=|A+D/2|^2+\frac14|D|^2.
\tag{LB14}
\]

**引理 LB-B（两端阿基米德项）。** 对 (LB7) 的外尾，
\[
\mathfrak w_\infty[\ell]
=\frac{C_a^2}{B}
z^*\left\{(2a)H+J+R_{\infty,a}\right\}z,
\qquad
\|R_{\infty,a}\|\le C\frac{1+a}{B}.
\tag{LB15}
\]

证明。先取右尾 $u(x)=C_a\mathbf1_{x>a}g(B(x-a))$，其中
$g=A g_{0,a}+D g_{1,a}$。缩放给
\[
\mathfrak w_\infty[u]
=\frac{C_a^2}{B}
\int_{\mathbb R}\Theta_\infty(B\xi)|\mathscr Fg(\xi)|^2d\xi.
\tag{LB16}
\]
把 $g$ 在 $t<0$ 零延拓。(LB10)–(LB11) 及 BV Fourier 界给
\[
|\mathscr Fg(\xi)|\le C|z|\min(1,|\xi|^{-1}),
\]
并且将 $g_{j,a}$ 换成 $g_j$ 的 Fourier 误差满足相同界乘 $B^{-1}$；零点处的跳跃差恰为零，也可直接计入 BV 总变差。

对 $|\xi|\ge B^{-1}$，由 (LB4) 符号误差至多 $C/(B|\xi|)$；在 $|\xi|<B^{-1}$，变量替换 $u=B\xi$ 后，$\Theta_\infty(u)-\log|u|+\log(2\pi)$ 在 $(-1,1)$ 可积。因此符号替换的积分误差为 $O((1+\log B)/B)|z|^2$。函数替换的误差也是这个尺度。两尾各自的主项合为
\[
\frac{C_a^2}{B}\left[
2\log\frac B{2\pi}\int_0^\infty|Ae^{-t}+Dte^{-t}|^2dt
+2\int_{\mathbb R}\log|\xi|\,
|\mathscr F(Ae^{-t}+Dte^{-t})(\xi)|^2d\xi\right].
\tag{LB17}
\]
第一项矩阵为 $(2a)H$。使用
\[
\mathscr F(e^{-t}\mathbf1_{t>0})(\xi)
=\frac1{\sqrt{2\pi}(1+i\xi)},\qquad
\mathscr F(te^{-t}\mathbf1_{t>0})(\xi)
=\frac1{\sqrt{2\pi}(1+i\xi)^2},
\]
以及
\[
\int_{\mathbb R}\frac{\log|\xi|}{1+\xi^2}d\xi=0,
\qquad
\int_{\mathbb R}\frac{\log|\xi|}{(1+\xi^2)^2}d\xi=-\frac\pi2,
\]
第二项恰为 $J$。这两个积分可由 $\xi\mapsto1/\xi$ 及
$\int_0^\infty \xi^{s-1}(1+\xi^2)^{-2}d\xi
=\frac12\Gamma(s/2)\Gamma(2-s/2)$ 的 $s=1$ 导数计算。

还须处理两尾的交叉阿基米德项。其支撑相距至少 $2a$；Lévy 核满足
$\nu(x-y)\le C/\lambda$。由 (LB11)，该项绝对值至多
$CC_a^2|z|^2/(B^2\lambda)$，被 (LB15) 的误差吸收。这里没有把两尾 Fourier 交叉项未经估计直接删除。证毕。

## 4. 素数跨尾：保留离散位置后仍一致低阶

定义
\[
U_n=B\log(n/X),\qquad
M(U)=e^{-U}
\begin{pmatrix}U&U^2/2\\U^2/2&U^3/6\end{pmatrix},
\qquad U\ge0,
\tag{LB18}
\]
\[
\mathcal P_a=\sum_{n>X}\frac{\Lambda(n)}{\sqrt n}\,M(U_n).
\tag{LB19}
\]
这是全部素数幂求和；没有把 $\Lambda(n)$ 替换为平均值，也没有假定 $X$ 到最近整数或素数幂的距离。若 $X$ 恰为整数素数幂，$M(0)=0$ 给阈值原子正确的零贡献。

**引理 LB-C（完整素数项）。** 对 (LB7)，
\[
\mathfrak w_{\rm pr}[\ell]
=-\frac{2C_a^2}{B}z^*\mathcal P_a z
+\frac{C_a^2}{B}z^*R_{{\rm pr},a}z,
\tag{LB20}
\]
\[
\|\mathcal P_a\|\le C\frac{1+a}{\lambda},
\qquad
\|R_{{\rm pr},a}\|
\le C\left(\frac{1+a}{B\lambda}+e^{-cB}\right).
\tag{LB21}
\]

证明。对位移 $s=\log n>0$，同侧相关含 $g(t)$ 与 $g(t+Bs)$。因为 $s\ge\log2$，由 (LB11) 其和的绝对值被
$CC_a^2B^{-1}|z|^2e^{-cB}$ 控制，素数权重之和同时收敛；多项式因子可吸收入略减小的 $c$。

跨左右尾只在 $s>2a$ 出现。令 $U=B(s-2a)$，精确相关为
\[
\frac{C_a^2}{B}
\int_0^U
\overline{A g_{0,a}(t)+D g_{1,a}(t)}
\{A g_{0,a}(U-t)+D g_{1,a}(U-t)\}\,dt.
\tag{LB22}
\]
其中卷积矩阵为实对称矩阵。用 (LB10) 的证明中逐点带指数包络的误差替换两函数，得到
\[
\int_0^U
\binom{g_{0,a}(t)}{g_{1,a}(t)}
\begin{pmatrix}g_{0,a}(U-t)&g_{1,a}(U-t)\end{pmatrix}dt
=M(U)+O\!\left(B^{-1}(1+U)^M e^{-cU}\right).
\tag{LB23}
\]
极限矩阵直接积分：
$\int_0^U1dt=U$、$\int_0^Utdt=U^2/2$、
$\int_0^Ut(U-t)dt=U^3/6$。

说明全部离散和如何一致控制。当 $X<n\le2X$，
\[
\frac{\Lambda(n)}{\sqrt n}\le C\frac{1+\log X}{\sqrt X},
\qquad
U_n\ge\pi(n-X).
\]
相邻整数的 $U_n$ 间距至少 $\pi$，故任何固定多项式乘 $e^{-cU_n}$ 的和一致有界，常数不依赖 $X$ 的小数部分。当 $n>2X$，$e^{-cU_n}=(n/X)^{-cB}$；整数求和或二进分段给
$C(1+\log X)\sqrt X\,e^{-c'B}$，可吸收进同一上界。因此
\[
\sum_{n>X}\frac{\Lambda(n)}{\sqrt n}
(1+U_n)^M e^{-cU_n}
\le C_M\frac{1+a}{\lambda}.
\tag{LB24}
\]
对 (LB22) 使用完整型的系数 $-2$ 即得 (LB20)–(LB21)。证毕。

$M(U)$ 本身并不半正定：$U>0$ 时其行列式为
$-e^{-2U}U^4/12$。因此这里没有将算术项改写成固定符号；真正可用的是它相对于 $aH$ 的一致小范数。它也明确显示 $n-X=O(1)$ 的素数幂位置如何进入次阶项：$U_n=2\pi(n-X)+O((n-X)^2/X)$。在本稿的尺度上，离散敏感性真实存在，却不足以破坏主项正性。

## 5. 两极点与完整低块的最终矩阵

令 $v=(1,1)^T$。由于 $\ell$ 为偶函数，两极点的合项恰为
\[
\mathfrak w_\Pi[\ell]
=2\left|\int_{\mathbb R}e^{x/2}\ell(x)dx\right|^2
\ge0.
\]
两侧尾矩的缩放给
\[
\int e^{x/2}\ell(x)dx
=\frac{C_a}{B}
\int_0^\infty
\left(\lambda^{1/2}e^{t/(2B)}
+\lambda^{-1/2}e^{-t/(2B)}\right)
\{Ag_{0,a}(t)+Dg_{1,a}(t)\}dt.
\]
由 $\int g_0=\int g_1=1$ 及 (LB10)，于是
\[
\mathfrak w_\Pi[\ell]
=\frac{C_a^2}{B}
z^*\left\{\frac2B(\lambda+2+\lambda^{-1})vv^T
+R_{\Pi,a}\right\}z,
\quad
\|R_{\Pi,a}\|\le C\frac{\lambda}{B^2}.
\tag{LB25}
\]
虽然偶块中极点项非负，仍保留其大小和矩阵；这不能推广为完整算子极点项在奇扇区也非负。

**定理 LB-D（真实完整两模有符号矩阵）。** 无条件地，对全部复数 $\alpha,\gamma$，令 $z$ 如 (LB6)，则
\[
\boxed{
q_a[P_a(\alpha K+\gamma K'')]
=\frac{C_a^2}{B}
z^*\left\{
(2a)H+J-2\mathcal P_a
+\frac2B(\lambda+2+\lambda^{-1})vv^T+R_a
\right\}z,
}
\tag{LB26}
\]
\[
\|R_a\|\le C\frac{1+a}{B}.
\tag{LB27}
\]
特别地，该完整型在 $\operatorname{span}\{P_aK,P_aK''\}$ 上对所有充分大的 $a$ 严格正定，且
\[
q_a[P_a(\alpha K+\gamma K'')]
=\frac{C_a^2\log B}{B}
z^*\{H+O(a^{-1})\}z
\tag{LB28}
\]
为相对正定意义中的一致渐近。

证明是 (LB2)、(LB15)、(LB20)、(LB25) 之和。$H>0$，$\|\mathcal P_a\|=O(a/\lambda)$，极点矩阵为 $O(\lambda/B)=O(\lambda^{-1})$，而常数矩阵 $J$ 有界，故得到正性与 (LB28)。不使用 RH、NX、素数定理或任何谱底假设。证毕。

在原坐标中，仅为展示主矩阵，将 (LB28) 的 $H$ 展开为
\[
\frac{C_a^2\log B}{B}
\begin{pmatrix}
1&r_a+2B\\
r_a+2B&r_a^2+4Br_a+8B^2
\end{pmatrix}.
\tag{LB29}
\]
这个矩阵的行列式为 $4B^2$，并非把所有条目只保留最高幂之后得到的零。误差仍应通过 (LB26) 或 (LB28) 在 $z$ 坐标中解释。


## 来源单元：hard-cut-schur-budget.md，原第 1—88 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

# 硬截断 K 的残差下界：一个不能兑现的粗 Schur 预算

日期 2026-10-16；固定仓库 `Lorie-nyan/RH@ec90440859af849f3bae114ef99c3a91bfc1e312`。本稿为本次记录主作者推导与必要自查，不是独立复查。它只研究明确的硬截断候选，不将结论外推到所有 prolate 候选、所有修正向量或结构化预解方法。

记 $a=\log\lambda$、$B=2\pi e^{2a}$、$C_a=K(a)$，$u_a=1_{(-a,a)}K$，$v_a=u_a/\|u_a\|_2$，$\rho_a=q_a[v_a]$，$r_a=(A_a-\rho_a)v_a$。此处 $r_a$ 是残差，区别于其他附稿的原函数缺陷向量。

本次记录 已删除的 GAP2 历史来源 已证明硬截断在真实算子域内及完整外尾残差恒等式；已删除的 GAP2 历史来源 已证明真实两模有符号型值。本稿给出相反方向的残差估计，并把它代入实际补空间预算。

## 1. 一个真实边界层中的残差下界

**命题 HC-1。** 存在固定 $c>0$，对全部充分大的 $a$，

$$\|A_au_a\|_2\ge c\frac{C_a}{\sqrt B},\qquad
\|r_a\|_2\ge c\frac{C_a}{\sqrt B}.\tag{HC1}$$

证明：全局 $\mathcal W*K=0$ 将内部残差精确写成

$$\begin{aligned}
(A_au_a)(x)={}&\int_{|y|>a}\nu(|x-y|)K(y)\,dy\\
&+\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
\bigl[1_{|x+\log n|>a}K(x+\log n)
+1_{|x-\log n|>a}K(x-\log n)\bigr]\\
&-\int_{|y|>a}2\cosh((x-y)/2)K(y)\,dy,
\end{aligned}\tag{HC2}$$

其中 $\nu(s)=e^{-s/2}/(1-e^{-2s})$。全部和、积分对这里选定的内部点绝对有意义。$K>0$，所以阿基米德外尾与全部素数幂外尾均非负；只有最后的极点外尾需要作减法估计。

令 $x=a-u/B$，$1\le u\le2$，并在第一项仅取 $y=a+t/B$、$0\le t\le1$。由 $\nu(s)\sim1/(2s)$ 和固定有界边界尺度上的 $K(a+t/B)/C_a\to e^{-t}$，有

$$\int_a^{a+1/B}\nu(y-x)K(y)\,dy\ge c_1 C_a.$$

另一方面，从 $K$ 的显式 Gaussian 首项及其绝对正尾界，对充分大 $a$、$s\ge0$ 有

$$K(a+s)\le C C_a e^{-Bs/2}.$$

对所选 $x$，两个极点尾因此满足

$$\int_{|y|>a}2\cosh((x-y)/2)K(y)\,dy
\le C C_a\frac{e^a+1}{B}=o(C_a).$$

这里没有删除另一端外尾；它恰好贡献 $e^a$ 因子，而 $B\asymp e^{2a}$ 足以吸收。代回 HC2 得 $A_au_a(x)\ge c_2C_a$，在长度 $1/B$ 的区间上积分即得第一式。

真实型值的有符号渐近给

$$\rho_a\sim\frac{C_a^2\log B}{B\|K\|_2^2},\qquad
\|u_a\|_2\to\|K\|_2>0.$$

因此 $|\rho_a|=o(C_a/\sqrt B)$，对 $(A_a-\rho_a)v_a$ 使用三角不等式得到 HC1 的第二式。证毕。

## 2. 真实补空间下界至多有多大

令 $Q_a=I-|v_a\rangle\langle v_a|$，$\beta_a=\inf\operatorname{Sp}(Q_aA_aQ_a)$，补算子按真实闭型实现。取

$$w_a=P_aK''-\langle v_a,P_aK''\rangle v_a.$$

其范数平方趋于

$$d_K=\|K''\|_2^2-\frac{|\langle K,K''\rangle|^2}{\|K\|_2^2}>0.$$

两模尾矩阵给出 $q_a[w_a]\le C C_a^2 B^3\log B$：它的原坐标系数有界，边界坐标大小至多 $O(B^2)$，主尺度为 $C_a^2\log B/B$。因此 Rayleigh 原理严格给

$$\beta_a\le C C_a^2 B^3\log B.\tag{HC3}$$

这是补谱底的上界，既不证明其非负，也不假设它高于 $\rho_a$。

**推论 HC-2。** 若沿任何无界序列恰有 $\beta_a>\rho_a$，那么

$$\boxed{\quad
\frac{\|r_a\|_2}{\beta_a-\rho_a}
\ge\frac{c}{C_aB^{7/2}\log B}\longrightarrow\infty.
\quad}\tag{HC4}$$

证明：充分大窗口中 $\rho_a>0$，故 $0<\beta_a-\rho_a\le\beta_a$，再联用 HC1–HC3。因为 $C_a\sim\pi^2e^{9a/2}e^{-\pi e^{2a}}$，HC4 的右端确实发散。证毕。

因此，**对硬截断 K 这一特定候选，使用残差范数除以整个补空间最低分离量的粗预算，不能兑现原 G2-SRATE**。若实际 $\beta_a\le\rho_a$，该验收的分离前提已失败；若 $\beta_a>\rho_a$，所需比值反而发散。

## 3. 结论没有否定什么

HC4 不证明真基态不接近 $K$。真实方向公式涉及

$$Q_a\psi_a=-\langle v_a,\psi_a\rangle\,
(Q_aA_aQ_a-\theta_a)^{-1}r_a.$$

仅把预解算子范数替换成 $(\beta_a-\theta_a)^{-1}$ 可能丢失残差的方向信息。完整边界层消元、修正候选或增长低块仍可能给小的实际预解作用量。本文也没有对原文 prolate 候选的残差证明同一类下界。

这与两模计算相容：极小的 $O(B^{-2})$ 物理修正已经显著改变边界型值，而粗范数预算完全看不出这种方向性。正确的消费者是选择估计方法：硬截断给干净的近零族和全局结构，却不能单靠该一维粗比值关闭 GAP2。

必要作者自查：HC2 保留全部素数幂及负极点外尾；下界仅在远离端点一个 $B^{-1}$ 量级的小区间上使用；硬截断的算子域资格已单独证明；HC3 使用真正正交化后的物理 Gram；HC4 只在分母为正时相除；未把充分预算失败误判为方向识别失败。
