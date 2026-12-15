# 相邻两模源的目标 Gram 与独立方向

2026-10-25 提取。保留 [算术 prolate 的 zeta 源接口](../../SOURCES.md#apq)实际引用的 H-A／H-B 及 H1–H5 完整证明。来源为 已删除的 GAP2 历史来源 原 416–581 行；固定提交 `a7396fd6e5de7fe451e34c4b843916a690f7f3cd`。原审核状态按该来源范围继承，本次不新增独立数学复核。

该结果给实际 0/4、0/8 零积分源像的全线极限、Ξ 二次多项式、目标 Gram 和第二独立方向。PL 的 0/4/8 双矩线与它不同；SRB 的原两模结论也不替代 G₈ 的闭式。后续 H-C 和首阶方向优化未迁入。

记号入口：候选与 Fourier 规范，其中 U 将乘性 du/u 酉传到 dx，P₊ 为目标反射偶投影。这里 ℰλw(u)=√u Σₙ≥₁w(nu)，仅在 [λ⁻¹,λ] 使用、源在原区间外置零。κ=Uℰh 是全线极限，κ̂=Ξ/4。原 P15 求和范数来自 [PL](../papers/near-zero-clusters.tex) 的 `lem:local-bound`，实际模态逼近来自 `lem:window`、`lem:approx`；不是把有限参数 q 当作基态。

## 相邻低源的全线几何及实际二维方向验收

以下 H-A／H-B 不依赖 H-GAP1。κ 始终指全线函数 U𝓔h，两个源像的尺度在下文固定。

<a id="sec-7-14-1"></a>

### 对象与有效全线收敛

写 κ(x)=Uk(x)，因此本手册 Fourier 规范给 κ̂(t)=Ξ(t)/4。取单位 Hermite 函数

$$
\Phi_j(u)=\frac{2^{1/4}}{\sqrt{2^j j!}}H_j(\sqrt{2\pi}u)e^{-\pi u^2},\qquad j\in\{0,4,8\}.
$$

对实际 prolate 模态选择 PL `lem:approx` 中与 PλΦj 内积为正的符号。改变某一模态的符号只改变下面对应零积分线的整体符号，不改变所研究的平面或相位距离。记 m_j=∫RΦj=Φj(0)，m_jλ=∫_(−λ)^λφ_jλ，并定义

$$
w_{j,\lambda}=m_{0,\lambda}\varphi_{j,\lambda}-m_{j,\lambda}\varphi_{0,\lambda},\quad
W_j=m_0\Phi_j-m_j\Phi_0,\quad j=4,8,
$$

$$
q_{j,\lambda}=P_+U\mathcal E_\lambda w_{j,\lambda},\qquad G_j=U\mathcal E W_j.
$$

q 在目标窗外延零。这里固定未归一源尺度以陈述向量极限；q4 的单位方向就是本手册原候选。Wj 是 Schwartz 偶函数，Fourier 特征值为 +1，且 Wj(0)=∫Wj=0。Poisson 公式于是给 Gj(−x)=Gj(x)；Gj 及其任意阶导数在两端均双指数衰减。

**定理 H-A（实际源平面的全线收敛）。** 令 A=3[(23)^2+(19)^2]/(2π)，Λ_H=√(4096·19³/(2π))。对 j=0,4,8，将 Φj 写成 Pj(u)e^(−πu²)，Pj(u)=∑r p_jr u^r，定义完全显式常数

$$
B_j=\sum_r|p_{jr}|\left(\frac r{\pi e}\right)^{r/2},\qquad 0^0:=1,
$$

$$
d_j(\lambda)=\sqrt2A\lambda^{-3/2}+\frac{2B_j}{\pi\lambda}e^{-\pi\lambda^2/2},\quad
B_{W,j}=|m_0|B_j+|m_j|B_0,
$$

$$
e_j(\lambda)=A\lambda^{-2}(|m_0|+|m_j|+d_0+d_j)+d_0+d_j.
$$

则对每个实 λ≥Λ_H、j=4,8，

<a id="eq-H1"></a>

$$
\|\widetilde q_{j,\lambda}-G_j\|_2\le
\epsilon_j(\lambda):=\sqrt2\lambda e_j(\lambda)+
B_{W,j}(\sqrt\lambda+\sqrt{2/\lambda})e^{-\pi\lambda^2/4}
=O(\lambda^{-1/2}).\tag{H1}
$$

所有常数独立于 λ，不需要 H-GAP1 或 RH。

**证明。** 使用已核 PL 的 `lem:window`、`lem:approx`（N=8，Q=19），有 ||φ_jλ−PλΦj||≤Aλ⁻²。逐项极大化 |u|^r exp(−πu²/2)，得 |Φj(u)|≤Bj exp(−πu²/2)。Cauchy–Schwarz 和 Gaussian 尾积分给

$$
|m_{j,\lambda}-m_j|\le\sqrt{2\lambda}A\lambda^{-2}
 +2B_j\int_\lambda^\infty e^{-\pi u^2/2}du\le d_j(\lambda).
$$

将 w_jλ−PλWj 拆成两个模态误差和两个矩误差，利用 ||PλΦj||≤1，得其范数≤ej。P15 的实际求和映射范数≤√2λ，偶投影收缩，因而这部分目标误差≤√2λej。

还须估计截断 Hermite 源所产生的算术尾及目标窗外尾。若 |W(u)|≤B exp(−πu²/2)，则对正 u，

$$
\sum_{nu>\lambda}|W(nu)|
\le B e^{-\pi\lambda^2/4}\sum_{n\ge1}e^{-\pi n^2u^2/4}
\le B u^{-1}e^{-\pi\lambda^2/4}.
$$

最后一步用单调函数的右 Riemann 和及 ∫₀∞exp(−πt²/4)dt=1。乘 √u 后在 [1/λ,λ] 的 L²(du/u) 范数≤B√λ exp(−πλ²/4)。对 u≥λ，同一论证给 |E W(u)|≤Bu⁻¹ᐟ²exp(−πu²/4)，故右目标尾范数≤Bλ⁻¹ᐟ²exp(−πλ²/4)；偶性使两个尾的合范数多一个 √2。取 B=B_W,j，并用三角不等式，得 H1。所有求和绝收；Poisson 恒等式使用 Schwartz W 及两个零矩，不依赖 ζ 的零点分布。证毕。

<a id="sec-7-14-2"></a>

### 极限方向与真实目标 Gram 的闭式

**定理 H-B（相邻源方向）。** 有精确恒等式

<a id="eq-H2"></a>

$$
G_4=\frac8{\sqrt3}\kappa,\qquad
G_8=\frac8{3\sqrt{35}}\kappa''+\frac{30}{\sqrt{35}}\kappa.\tag{H2}
$$

记 s0=||κ||²>0，并定义绝对收敛的实积分

$$
M_2=\frac{\int_{\mathbb R}t^2\Xi(t)^2dt}{\int_{\mathbb R}\Xi(t)^2dt},\qquad
M_4=\frac{\int_{\mathbb R}t^4\Xi(t)^2dt}{\int_{\mathbb R}\Xi(t)^2dt},\qquad
\sigma^2=M_4-M_2^2>0.
$$

按 q4、q8 顺序对实际目标像做 Gram–Schmidt，得到 e0λ、e1λ。对所有充分大 λ 它们有定义，且在 L²(R) 中（采用上述符号）

<a id="eq-H3"></a>

$$
e_{0,\lambda}\longrightarrow e_{0,\infty}=\kappa/\sqrt{s_0},\qquad
e_{1,\lambda}\longrightarrow e_{1,\infty}
=\frac{\kappa''+M_2\kappa}{\sqrt{s_0}\,\sigma}.\tag{H3}
$$

两个误差均为 O(λ⁻¹ᐟ²)。写 A0=8/√3，B0=8/(3√35)，C0=30/√35（这里下标常数与上一节 Gaussian 包络 B_j 不同），则极限目标 Gram 为

$$
\mathsf G_\infty=s_0
\begin{pmatrix}
A_0^2&A_0(C_0-B_0M_2)\\
A_0(C_0-B_0M_2)&B_0^2M_4-2B_0C_0M_2+C_0^2
\end{pmatrix},
$$

<a id="eq-H4"></a>

$$
\det\mathsf G_\infty=\frac{4096}{945}s_0^2\sigma^2>0.\tag{H4}
$$

**证明。** Hermite 多项式的显式展开给

$$
W_4(u)=\frac{8\pi^2u^4-12\pi u^2}{\sqrt3}e^{-\pi u^2}=\frac8{\sqrt3}h(u),
$$

$$
W_8(u)=\frac{(32/3)\pi^4u^8-(224/3)\pi^3u^6+140\pi^2u^4-70\pi u^2}{\sqrt{35}}e^{-\pi u^2}.
$$

由 ∫₀∞u^(s+2r−1)e^(−πu²)du=Γ((s+2r)/2)/(2π^((s+2r)/2)) 逐项积分，

$$
\mathcal MW_4(s)=\frac{s(s-1)}{\sqrt3}\pi^{-s/2}\Gamma(s/2),
$$

$$
\mathcal MW_8(s)=\frac{s(s-1)[2s(s-1)+23]}{6\sqrt{35}}\pi^{-s/2}\Gamma(s/2).
$$

先在 Re s>1 交换算术和与积分得到 ζ(s)MWj(s)，再由 Gj 的双端快速衰减解析延拓至全平面。取 s=1/2−it，并用 ξ(s)=ξ(1−s)，得

$$
\widehat G_4(t)=\frac2{\sqrt3}\Xi(t),\qquad
\widehat G_8(t)=\frac{45/2-2t^2}{3\sqrt{35}}\Xi(t).
$$

结合 κ̂=Ξ/4 和 (κ″)̂=−t²κ̂，得 H2。κ 及其导数属于 Schwartz，故这些矩都收敛。由 Plancherel，〈κ,κ″〉=−s0 M2，||κ″||²=s0 M4。若 σ²=0，则 (t²−M2)Ξ(t)=0 几乎处处；非零连续函数 Ξ 不可能仅支撑在至多两个点上。因此 σ>0。代入 H2 即得 Gram、行列式和正交向量 H3。

为明确最终非退化所需的证明，置 ε=(ε4²+ε8²)¹ᐟ²，s=√λ_min(G∞)>0。H1 给两个列映射的算子范数差≤ε；只要 ε<s/2，实际目标像的最小奇异值≥s/2。实际源平面投影 $\Pi_{\mathrm{src},\lambda}$ 与极限平面投影 $\Pi_{\mathrm{src},\infty}$ 满足

<a id="eq-H5"></a>

$$
\|\Pi_{\mathrm{src},\lambda}-\Pi_{\mathrm{src},\infty}\|\le\frac{\epsilon}{s-\epsilon}\le\frac{2\epsilon}{s}.\tag{H5}
$$

证明前一不等式：对实际像中的单位向量 y=Vλz，||z||≤1/(s−ε)，所以 dist(y,ranV∞)≤ε/(s−ε)；同维二维正交投影的差范数等于两子空间最大主角的正弦，可由投影的二维奇异值分解直接得到。对 H3 的定量连续性也可不用投影公式：令 x=q4，y=q8，单位化误差≤2ε4/||G4||；再令 rλ=y−〈e0λ,y〉e0λ、r∞=G8−〈e0∞,G8〉e0∞，有

$$
\|r_\lambda-r_\infty\|\le\epsilon_8+
2\|G_8\|\|e_{0,\lambda}-e_{0,\infty}\|.
$$

当右端小于 ||r∞||/2 时再次单位化，得到 e1λ 误差≤2||rλ−r∞||/||r∞||=O(λ⁻¹ᐟ²)。所有阈值均可由 H1 的显式函数及本节固定正积分确定；这里没有声称这些 Ξ 矩具有初等函数值。证毕。
