# 完整外侧作用的截断与加权 Poisson 范数

2026-10-25 整理。保留一般输入类的精确 Poisson 范数，以及深数据、全部素数幂、Poisson 指标、输出窗和多列 Gram 的完整估计。被引用的 PT6–15 证明由同目录 SRB 的 eff:exterior-components、eff:exterior-fractional、eff:poisson-general 提供。未迁移为旧残差量级优化设置的条件预算和后续参数计划。


## 共同输入与符号

本章的目的，是在完整算子与完整源不变时控制输入、算术和输出截断的误差。源模型本身见 BES／FIN；这里的强输出正 Gram 不等于有符号 Weil 能量。

对 $\lambda\ge\sqrt{50}$，令 $1/2<s\le3/4$、$\varepsilon=s-1/2$，且

$$
X_{a,s}=L^2(( -\infty,-a),e^{-2sy}dy),\qquad
D_s(\ell)=\|\ell\|_{X_{a,s}},\qquad A_\Psi=4\log2.
$$

$\mathcal X=\mathcal X_\infty+\mathcal X_{\rm pr}+\mathcal X_{\mathrm{pole},-}+\mathcal X_{\mathrm{pole},+}$ 是论文 `eq:exterior-definition` 的完整外部作用；$\mathcal S_\lambda r(y)=e^{-y/2}\sum_{m\ge1}r(me^{-y})$，$y<-a$。论文 `eff:exterior-components`、`eff:exterior-fractional` 和 `eff:poisson-general` 已证明

$$
\|\mathcal X\ell\|\le4\varepsilon^{-1/2}\lambda^{1/2-\varepsilon}D_s(\ell),\qquad
D_s(\mathcal S_\lambda r)\le\zeta(s+1/2)W_{s,+}(r),
\quad W_{s,+}(r)^2=\int_\lambda^\infty\xi^{2s}|r(\xi)|^2d\xi.
$$

下文旧 [PT6](../papers/strong-residual.tex#L2730)–[PT13](../papers/strong-residual.tex#L2747) 指这篇论文中同一平方 Cauchy／Tonelli 证明及其结论。共同证明在论文中只有一份。取 $s=3/4$ 时系数为 $8\lambda^{1/4}$。辅助记号 $P=\lambda^2$ 仅是算术窗长标量，不是投影；所有目标投影都带下标。

为保留 PT29 的较细常数，论文 `eff:exterior-components` 同时给

$$
K_{s,\lambda}=A_\Psi\sqrt{\frac{2s}{2s-1}}
+\frac1{\sqrt{2s-1}}
+\frac{2\pi+(2s+1)^{-1/2}}\lambda,
\qquad\|\mathcal X\ell\|\le\lambda^{1-s}K_{s,\lambda}D_s(\ell).
$$

令 $g_\lambda$ 为实偶端点修正，在闭源区间 $C^2$，满足 $g_\lambda(0)=0$、$g_\lambda(\pm\lambda)=1$、$\int g_\lambda=0$；仍取原 $j_\lambda$。设 $v=f-\alpha j_\lambda-\beta g_\lambda$，$W_s(v)=\||\xi|^s\mathbf1_{|\xi|>\lambda}\widehat v\|_2$。论文的通用强域、全局消去及线性回加直接给出

$$
A_\lambda q_f=P_+\{\mathcal X\ell_v+\alpha A_\lambda h_j+\beta A_\lambda h_g\}.
\tag{PT17}
$$

<a id="eq-PT17"></a>

将论文的分数传输和 Poisson 上界用于同一偶源，其旧估计为

$$
\|\mathcal X\ell_v\|\le\frac5{\sqrt2}\varepsilon^{-3/2}
\lambda^{1/2-\varepsilon}W_s(v).
\tag{PT18}
$$

<a id="eq-PT18"></a>

同一原中心及论文 `prop:normalization` 因而给出以下推论；公共证明只引用上述论文：

$$
\begin{aligned}
\|T_\lambda\|&\le\frac5{\sqrt2}\varepsilon^{-3/2}
\lambda^{1/2-\varepsilon}\frac{W_s(v)}{|\beta|}
+\frac{|\alpha|}{|\beta|}\|A_\lambda h_j\|+\|A_\lambda h_g\|,\\
R_b&\le4\left\{\frac5{\sqrt2}\varepsilon^{-3/2}
\lambda^{1/2-\varepsilon}W_s(v)
+|\alpha|\|A_\lambda h_j\|+|\beta|\|A_\lambda h_g\|\right\}.
\end{aligned}
\tag{PT19}
$$

<a id="eq-PT19"></a>

后一行适用于 $\lambda\ge\sqrt{50}$；前一行使用 $\beta\ne0$，由论文端点渐近保证在全部充分大实参数上成立。后续以 $X$ 为 $\mathcal X$ 的排版简写，不改变算子。

**一般输入类中的精确范数。** 令
$F(u)=\lambda^{s+1/2}e^{(s+1/2)u}r(\lambda e^u)$，u>0。
[PT14](../papers/strong-residual.tex#L2813) 的输入输出等距变换将映射化为

$$
S_s F(u)=\sum_{m\ge1}m^{-(s+1/2)}F(u+\log m),
\qquad\|S_s\|=\zeta(s+1/2).
\tag{PT16}
$$

<a id="eq-PT16"></a>

上界是平移收缩加求和。下界取 F_R=R⁻¹ᐟ²1_(0,R)，先固定有限 m≤M。在 0<u<R−log M 上，每项均为常数 R⁻¹ᐟ²，故范数下界趋于 ∑_(m≤M)m⁻⁽s⁺¹ᐟ²⁾ 当 R→∞。再令 M→∞，得到等号。这里的示例仅说明一般加权 L² 算子常数，不能冒充实际 prolate Fourier 尾的形状。

因此若想再降低 [PT15](../papers/strong-residual.tex#L2813) 的 ε⁻¹，必须使用实际 r 的额外结构；仅在同一一般输入类中更换范数不等式不足以做到。



所以完整范数平方受固定常数乘 λ(log λ)⁴ 控制。再用已审 β∼B*λ⁵exp(−2πλ²) 和原分母极限 Q∞>0，得到 R 的 λ^(11/2)(log λ)² 上界。PT21 是与其他作者证明的明确接口，并非在本单元中另行假定它们已获证明。与逐移位求和的 ε⁻¹ 估计相比，[PT7](../papers/strong-residual.tex#L2730) 的实际交叉项处理减少一个 sqrt(log λ) 因子。

#### 深外数据、素数截断与移动窗口的一致输出尾

所有下列界仍针对完整真实算子的实际输出。它们不仅断言每个固定参数上的收敛，还保留 λ、ε 与截断位置。

##### 深外数据

对 L≥0，令 ℓ_L=1_(y<−a−L)ℓ。PT6 的第一尾现在从 n>e^(t+L) 开始，因此多出 e⁻⁽²s⁻¹⁾ᴸ。与 PT7 相同的换元给

$$
\|X_{\rm pr}\ell_L\|_2
\le A_\Psi\sqrt{\frac{2s}{2s-1}}
\lambda^{1-s}e^{-\varepsilon L}D_s(\ell_L).
$$

阿基米德项中的 $e^{-su}$ 给 e⁻sL；两个极点的因子分别是 e⁻εL 与 e⁻⁽¹⁺ε⁾ᴸ。故完整作用满足

$$
\boxed{\|X\ell_L\|_2
\le4\varepsilon^{-1/2}\lambda^{1/2-\varepsilon}
 e^{-\varepsilon L}D_s(\ell_L).}
\tag{PT23}
$$

<a id="eq-PT23"></a>

##### 素数指数截断

若 N≥P，n>N 的任一有效外侧平移只读取 $u=\log n-t$>log(N/P) 的深数据。以正权绝对值和支配，并用上述同一平方证明，得到

$$
\boxed{\|X_{{\rm pr},>N}\ell\|_2
\le A_\Psi\sqrt{\frac{2s}{2s-1}}
\lambda^{1-s}(P/N)^\varepsilon D_s(\ell).}
\tag{PT24}
$$

<a id="eq-PT24"></a>

这是全部剩余素数幂的输出尾，不删除边界原子或 n>P 的外侧贡献。

##### Poisson 算术叠加的截断

若 ℓ_r^(M) 仅保留 PT14 中的 m≤M，M≥1 为整数，则

$$
\boxed{D_s(\ell_r-\ell_r^{(M)})
\le\frac{M^{-\varepsilon}}\varepsilon
\left(\int_{M\lambda}^\infty\xi^{2s}|r(\xi)|^2\,d\xi\right)^{1/2}.}
\tag{PT25}
$$

<a id="eq-PT25"></a>

证明是 PT15 的逐项换元，同时保留每项的频率下端 mλ，并用 ∑_(m>M)m⁻⁽¹⁺ε⁾≤M⁻ε/ε。该频率尾可以继续代入配套实际源的远频率估计。

##### 远离移动右端点的完整外侧输出

令 0≤B≤2a，J_B=(−a,a−B)。在 PT7 的积分中把 t 上端 2a 改为 2a−B，Chebyshev 区间和便受 $A_\Psi P e^{-B}e^u$ 控制。于是

$$
\begin{aligned}
\|1_{J_B}X\ell\|_2
\le\Bigg[&\lambda^{1-s}e^{-B/2}
\left(A_\Psi\sqrt{\frac{2s}{2s-1}}
+\frac1{\sqrt{2s-1}}\right)\\
&+\lambda^{-s}\left(2\pi+\frac1{\sqrt{2s+1}}\right)\Bigg]D_s(\ell).
\end{aligned}
\tag{PT26}
$$

<a id="eq-PT26"></a>

两个极点在此仍分别估计：eˣᐟ² 输出的范数取得 e⁻ᴮᐟ²；另一个极点及左接触阿基米德项用原界。对于偶化后的中心窗 E_B=(−a+B,a−B)，0≤B≤a，P₊ 与其指示函数交换，且 E_B⊂J_B，因此 PT26 也控制 ||1_(E_B)P₊Xℓ||。

这定位的是完整外侧传输的上界随移动端点的分布，不能单独推出原残差的实际主质量分布。用于原 Tλ 的局部界时，应另加同一区域的原回加项和 |ρ|·||1_(E_B)q_f||/|β|；局部限制后不能再直接使用全局中心化的范数收缩。

##### 直接控制完整 T 范数平方的可计算截断误差

令 ℓ=ℓ_v，先截 Poisson 指数到 M，再保留 −a−L<y<−a，记为 ℓ^(M,L)。令 X^(N) 保留完整阿基米德及双极点，只将素数部分截到 n≤N，N≥P。PT18、PT23—PT25 给

$$
\begin{aligned}
\|P_+X\ell-P_+X^{(N)}\ell^{(M,L)}\|_2
\le 4\varepsilon^{-1/2}\lambda^{1/2-\varepsilon}W_{s,+}(v)
\left\{\frac{M^{-\varepsilon}}\varepsilon
+\big[e^{-\varepsilon L}+(P/N)^\varepsilon\big]
\zeta(1+\varepsilon)\right\}.
\end{aligned}
\tag{PT27}
$$

<a id="eq-PT27"></a>

此处用 Ws,+ 的完整范数放宽 PT25 的远频率尾；需要时可恢复更锐的尾。构造 T 的截断输出时，原 αAh_j、βAh_g、ρq_f 均保留，只近似该外侧项。因此 PT27 除以 |β| 就是实际 ||T−T_approx|| 的上界，记为 E_T。随后

$$
\boxed{\big|\|T\|_2^2-\|T_{\rm approx}\|_2^2\big|
\le(2\|T_{\rm approx}\|_2+E_T)E_T.}
\tag{PT28}
$$

<a id="eq-PT28"></a>

该误差控制包含近似输出内部的一切交叉项；没有把强输出平方误当作完整有符号 Weil 能量。

#### 多列交叉项、适用边界与下一可检验改进

PT7 和 [PT12](../papers/strong-residual.tex#L2730) 是线性算子范数界。因此对任意有限组实际外数据 ℓ₁,…,ℓ_d 和任意复系数 z，直接作用于 ∑z_jℓ_j，可得

$$
\big[\langle X\ell_i,X\ell_j\rangle\big]_{i,j}
\preceq\lambda^{2-2s}K_{s,\lambda}^2
\big[\langle\ell_i,\ell_j\rangle_{X_{a,s}}\big]_{i,j}.
\tag{PT29}
$$

<a id="eq-PT29"></a>

所有非对角列交叉项均包含其中。左侧是完整强输出的正 Gram；它不是 ⟨q,Aq⟩ 的有符号 Weil 型，不提供核心正性或谱隙。应用到原单一候选后，再按 PT19 或 PT28 控制同一个 T 与 R。
