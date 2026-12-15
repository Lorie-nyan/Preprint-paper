# 正 Riemann 核的超解与不变号真实底态判据

2026-10-25 整理。完整保留 PG-A—PG-D。每个充分大窗口的正核超解不能直接变成全型下界；沿无界窗口序列存在不变号真实底向量才可配对推出 RH。未证明该前提，也未由 NX 推出物理不变号。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)
- [window-spectral-dichotomy.md](window-spectral-dichotomy.md)


## 来源单元：positive-ground-state-criterion.md，原第 1—121 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

# 正 Riemann 核的真实超解与不变号基态判据

本稿为 GAP2 第二轮主作者推导，2026-10-17（UTC）。固定仓库来源仍为 `Lorie-nyan/RH@ec90440859af849f3bae114ef99c3a91bfc1e312`。它继续消费第一轮 `literature-mechanisms.md` 的完整残差公式及 `nx-identification.md` 的谱底二分；不是独立复查稿。下文没有证明 NX 强迫物理基态不变号，亦未宣布 GAP2 已证。

## 1. 对象及新消费者

令 $a=\log\lambda$，$I_a=(-a,a)$，$A_a$ 为完整 Weil 算子，$\theta_a$ 为其真实谱底。设

$$K(x)=e^{x/2}\sum_{n\ge1}\frac\pi2(ne^x)^2\bigl(2\pi(ne^x)^2-3\bigr)e^{-\pi(ne^x)^2},$$

并按 Poisson 恒等式作偶延拓。第一轮已证明 $K>0$、$\widehat K=\Xi/4$、$\mathcal W*K=0$，以及 $u_a=K|_{I_a}\in\operatorname{Dom}A_a$。定义

$$B_a=2\pi e^{2a},\qquad C_a=K(a),\qquad
T_a=\int_a^\infty \cosh(y/2)K(y)\,dy.$$

本稿的实际增量是一个点态下界：

$$A_au_a\ge-\kappa_a u_a,\qquad
\kappa_a=\frac{4T_a\cosh(a/2)}{C_a}
\sim\frac{e^{-a}}{2\pi}.\tag{PG1}$$

它不依赖 RH，也不把 $A_a$ 当作保序算子。其消费者是：**沿无界窗口序列存在物理空间中不变号的真基态，就足以推出 RH。** 这是一个不需要统一均值、空间紧性或 Fourier 实零点的条件。其前提尚未从 NX 推出。

## 2. 端点比值和尾积分

**引理 PG-A。** 存在 $a_0$，使对每个 $a\ge a_0$ 及 $|x|\le a$，

$$\frac{K(x)}{\cosh(x/2)}\ge
\frac{K(a)}{\cosh(a/2)}.\tag{PG2}$$

此外

$$T_a=\frac{C_a\cosh(a/2)}{B_a}\bigl(1+O(B_a^{-1})\bigr).\tag{PG3}$$

证明。在右尾，首个 Gaussian 项给

$$K(x)=\pi^2e^{9x/2}\left(1-\frac{3}{B_x}\right)e^{-B_x/2}
\bigl(1+O(e^{-3B_x/2}\operatorname{poly}(B_x))\bigr),\qquad B_x=2\pi e^{2x}.$$

该式及其一次导数均合法，故

$$\frac{d}{dx}\log\frac{K(x)}{\cosh(x/2)}
=-B_x+O(1)<0$$

对充分大的 $x$ 成立。选定这样的 $R$；$K/\cosh$ 在 $[-R,R]$ 有严格正最小值，而其右尾趋于零。增大 $a_0$ 后，$[R,a]$ 上的单调性和中央紧集的最小值合起来给 PG2，左侧由偶性处理。

对 PG3，可令 $y=a+t/B_a$。固定 $t$ 时

$$\frac{K(a+t/B_a)}{C_a}=e^{-t}\bigl(1+O(B_a^{-1}(1+t)^2)\bigr),$$

且尾部由 $Ce^{-ct}$ 与同类多项式包络控制；$\cosh((a+t/B_a)/2)/\cosh(a/2)=1+O((1+t)e^{t/(2B_a)}/B_a)$。积分得到 PG3。也可对明确 Gaussian 首项作一次 Laplace 端点展开，余项仍由上述包络控制。证毕。

注意 PG2 只断言充分大窗口上的最小值位置；证明没有使用未证的全实轴严格单调或 log-concavity。

## 3. 全部算术项保留后的点态超解

**定理 PG-B。** 对全部 $a\ge a_0$，PG1 在 $I_a$ 内几乎处处成立。

证明。第一轮完整外尾公式为

$$\begin{aligned}
(A_au_a)(x)={}&\int_{|y|>a}\nu(|x-y|)K(y)\,dy\\
&+\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
\left[1_{|x+\log n|>a}K(x+\log n)
+1_{|x-\log n|>a}K(x-\log n)\right]\\
&-\int_{|y|>a}2\cosh((x-y)/2)K(y)\,dy,
\end{aligned}\tag{PG4}$$

其中 $\nu(s)=e^{-s/2}/(1-e^{-2s})>0$。前两行均非负，包含全部有效或外尾素数幂，没有假设素数分布。$K$ 偶，故最后一行的积分恰为

$$4T_a\cosh(x/2).$$

于是 $A_au_a\ge-4T_a\cosh(x/2)$。PG2 给

$$4T_a\cosh(x/2)\le
\frac{4T_a\cosh(a/2)}{C_a}K(x)=\kappa_a u_a(x),$$

证明点态不等式。PG3 又给

$$\kappa_a=\frac{4\cosh^2(a/2)}{2\pi e^{2a}}
\bigl(1+O(e^{-2a})\bigr)
=\frac{e^{-a}}{2\pi}\bigl(1+O(e^{-a})\bigr).\tag{PG5}$$

全部配对均是 $L^2$ 配对：硬截断属于实际算子域，PG4 的边界对数奇性属于 $L^2$，其非负余项也属于 $L^2$。证毕。

这不是对每个向量的型下界。完整 $A_a$ 的非对角核含有正极点部分，不具有此处可直接调用的保序性，因此不能由一个正超解推出 $A_a\ge-\kappa_a$。

## 4. 真基态的符号消费者

**定理 PG-C。** 若 $a\ge a_0$ 且 $A_a$ 有一个非零、实且不变号的真基态，则

$$\theta_a\ge-\kappa_a.\tag{PG6}$$

证明。改符号后取 $\psi_a\ge0$。因为 $u_a>0$，$\langle\psi_a,u_a\rangle>0$。自伴性和 PG1 给

$$\theta_a\langle\psi_a,u_a\rangle
=\langle\psi_a,A_au_a\rangle
\ge-\kappa_a\langle\psi_a,u_a\rangle.$$

约去严格正因子即得。无需假定该基态唯一、偶或具有端点迹。证毕。

**推论 PG-D。** 以下任一条件足以推出 RH：

1. 沿某个 $a_j\to\infty$，完整底空间含有非零不变号实向量。
2. 沿某个无界窗口序列，存在 $t_j>0$，使 $e^{-t_jA_{a_j}}$ 保正。

第一条由 PG6 和谱底单调性推出全窗 $\theta_a\ge0$，再用 Weil 判据。亦可直接消费第一轮统一有限下界的二分。第二条中热算子是紧自伴算子，其最大本征值为 $e^{-t_j\theta_{a_j}}$；保正的紧算子在谱半径处有非负本征向量，故得到第一条。这里不需要额外断言热算子严格保正。

逆否给出真实结构限制：**若 RH 失败，则所有充分大窗口中的每个非零实真基态必然变号**，并且没有任何保正热时刻。证明只要固定一个负窗口 $a_*$，使 $\theta_{a_*}=-c<0$，再取 $a$ 大到 $\kappa_a<c$；若存在不变号底向量，PG6 与 $\theta_a\le-c$ 矛盾。

## 5. 尚未闭合的三条机制

1. **NX 与物理符号。** NX 提供 simple-even、非零均值和 Fourier 实零点；它没有在已有证明中提供 $\psi_a\ge0$。物理不变号若可由真实极点扰动和原函数结构取得，PG-D 会直接闭合 NX⇒RH，但仍须进一步识别指定 $K$ 方向。
2. **正超解与完整型正性。** PG1 是真对象上的点态估计，却不是 Barta 型无条件谱下界。要升级，必须支付完整算子的保序／符号控制，不能忽略正极点核的非局部交叉项。
3. **近似不变号。** 令 $w_a=(A_a+\kappa_a)u_a\ge0$。任意实真基态满足精确式
   $$\langle\psi_a,w_a\rangle=(\theta_a+\kappa_a)\langle\psi_a,u_a\rangle.$$
   当右侧重叠为正时，可将负部对 $w_a$ 的配对作为需控制的实际误差；只有普通 $L^2$ 负部小而没有相应重叠尺度，仍不能约去并获得所需下界。

本稿把“物理不变号”转化为无均值／紧性假设的有效 RH 输入，并明确展示正超解为何还没有给无条件谱下界。它不将这三个未证步骤当作已完成，也未证明 RH 自动推出 GAP2。

必要作者自查：完整残差中极点外尾负号与两个端点都保留；端点比值只需最终单调；$\kappa_a$ 的常数为 $1/(2\pi)$；只在正重叠时约去；没有用一般 simple-even 替代物理不变号；热算子结论只消费谱半径处的非负向量。
