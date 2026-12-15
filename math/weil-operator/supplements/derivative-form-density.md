# 固定窗口导数型稠密性与固定系数 Schur 塌缩

2026-10-25 整理。保留 GD-H、C-A—C-B 的完整证明。这里 L_{N,a} 是 P_a K 的第 0 至 2N+1 阶导数截断的线性包；P_a 是窗口乘法投影。所有型稠密结论固定窗口先取导数阶数极限。C-B 在严格正定型或明确正移位型内使用固定形式系数 c0=1，不是单位 Rayleigh 极小向量的方向结论。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)


## 来源单元：growing-derivative-block.md，原第 413—444 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 10. 固定窗口的完整型范数稠密性

**定理 GD-H。** 对每个固定 $a>0$，
\[
\overline{\bigcup_N\mathcal L_{N,a}}^{\,\|\cdot\|_{\mathrm{form},a}}
=\operatorname{Dom}q_a. \tag{GD38}
\]
偶、奇导数分别在对应宇称型域中稠密。因此
\[
\inf_{0\ne f\in\mathcal L_{N,a}}q_a[f]/\|f\|_2^2
\downarrow\theta(a)
\quad(N\to\infty,\ a\text{ 固定}). \tag{GD39}
\]

证明。固定窗口型范数与
$\int(1+\log(2+|t|))|\mathscr F\widetilde f(t)|^2dt$
等价：素数和极点仅为该固定窗口的有界扰动。若型连续泛函 $\ell$ 在所有截断导数上为零，定义
$\langle T,g\rangle=\ell(P_ag)$。BV Fourier 界给
\[
|\widehat{P_ag}(t)|\le
\min\left\{2a\|g\|_\infty,\,
\frac{2\|g\|_\infty+2a\|g'\|_\infty}{|t|}\right\},
\]
范数只取 $[-a,a]$。故 $|\langle T,g\rangle|\le C_{a,\ell}\|g\|_{C^1([-a,a])}$，$T$ 是支撑于 $[-a,a]$ 的有限阶分布。

$K$ 在 $|\Im x|<\pi/4$ 解析，由 Gaussian 级数局部一致收敛可验。于是 $F(b)=\langle T,K(\cdot-b)\rangle$ 在窄条带解析，所有原点导数因 $\ell(P_aK^{(j)})=0$ 而消失，所以 $F\equiv0$。实线上的分布 Fourier 变换给
$\widehat T(t)\Xi(t)=0$。$\widehat T$ 为整函数，$\Xi$ 在零附近非零，故 $\widehat T$ 在一实区间消失，整性迫使 $T=0$。于是 $\ell$ 在全部 $C_c^\infty(-a,a)$ 上为零；后者为型核心，故 $\ell=0$，证明稠密性。

偶扇区的泛函先与偶投影复合，所得分布偶，奇导数配对自动为零；奇扇区同理。型范数逼近任意 Rayleigh 试探向量给 (GD39)。证毕。

这真正允许在每个固定窗口由足够高的导数压缩恢复谱底；它没有给“足够高”对 $a$ 的一致上界。


## 来源单元：growing-block-capture.md，原第 25—76 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 2. 删去任意有限个低阶导数后，型稠密性仍成立

记 $P_a=\mathbf1_{(-a,a)}$。GD-H 已证明全部 $P_aK^{(j)}$ 在固定窗口的完整型范数中稠密。现在加强为：

**定理 C-A（导数尾族的型完备性）。** 任意固定 $a>0$、整数 $r\ge0$，
\[
\overline{\operatorname{span}\{P_aK^{(j)}:j\ge r\}}^{\,\|\cdot\|_{\rm form,a}}
=\operatorname{Dom}q_a. \tag{C1}
\]
偶、奇扇区分别有
\[
\overline{\operatorname{span}\{P_aK^{(2j)}:j\ge r\}}
=\operatorname{Dom}q_a\cap L^2_{\rm even},
\]
以及对应奇阶结论。

证明。设型连续泛函消灭所示导数尾族。与 GD-H 一样，它在 $P_ag$ 上的作用给支撑于 $[-a,a]$ 的有限阶分布 $T$，因为
$\|P_ag\|_{\rm form,a}\le C_a\|g\|_{C^1([-a,a])}$。
函数
$F(b)=\langle T,K(\cdot-b)\rangle$
在 $|\Im b|<\pi/4$ 的窄条带解析，且 $F^{(j)}(0)=0$ 对全部 $j\ge r$。因此 $F$ 是多项式。然而紧支撑有限阶分布与 $K$ 的卷积在实线上为 Schwartz 函数，故该多项式只能为零。Fourier 变换给 $\widehat T\Xi=0$；$\widehat T$ 整性与 $\Xi$ 在零附近非零迫使 $T=0$。由光滑型核心得到所需稠密性。偶、奇扇区先对泛函作宇称投影，遗漏的另一半导数条件自动成立。证毕。

这个加强直接影响固定系数的 Schur 方法：在整个型闭包上，导数展开的任何有限个形式系数都不是连续泛函。

## 3. 固定 c0=1 的全阶 Schur 向量真实趋零

固定一个完整型严格正定的窗口，写 $A_a\ge\theta(a)I>0$。这在充分小窗口无条件成立；若消费 RH 下的有限窗口严格正性，则适用于每个固定窗口。若不假设正性，也可对任意固定窗口先取足够大正移位 $T=A_a+MI>0$，下述 Hilbert 空间结论同样成立，但其能量是移位型。

令
\[
u_N=P_a\left(K+\sum_{j=1}^Nc_{N,j}K^{(2j)}\right)
\]
极小化原完整 $q_a$，规范为形式系数 $c_0=1$。记极小值为 $\mathfrak e_N(a)$。

**定理 C-B（固定窗口的 Schur 塌缩）。**
\[
u_N\longrightarrow0\quad\text{于型范数及 }L^2(-a,a),
\qquad \mathfrak e_N(a)\downarrow0,
\quad(N\to\infty,\ a\text{ 固定}). \tag{C2}
\]
令 $\eta_N=u_N-u_{N+1}$，则对任意固定 $N$，
\[
\sum_{j=N}^\infty\eta_j=u_N
\quad\text{于型范数和 }L^2,\qquad
\sum_{j=N}^\infty q_a[\eta_j]=q_a[u_N]. \tag{C3}
\]
不同 $\eta_j$ 在 $q_a$ 内积中正交。

证明。置 $W_N=\operatorname{span}\{P_aK'',\ldots,P_aK^{(2N)}\}$。
$u_N$ 是 $P_aK$ 对 $W_N^{\perp_q}$ 的正交投影。C-A 给
$\overline{\cup_NW_N}^{\|\cdot\|_{\rm form,a}}$ 为整个偶型域，故这些投影强趋零。这证明 (C2)。嵌套投影的差两两正交，Pythagoras 恒等式与望远镜求和给 (C3)。严格正性将型收敛传给 $L^2$。证毕。

