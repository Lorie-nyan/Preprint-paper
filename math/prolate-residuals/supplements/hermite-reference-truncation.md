# Hermite 参考块与截断误差

2026-10-25 整理。完整保留原 §§1–5 的命题和证明，包括有限／无限参考和、块算子及 Gram 的指数截断误差。这里的参考算子不等同于实际 prolate 块；实际块非退化现已在 PL 的 thm:nondeg 证明。

来源：[`route-c/proofs/route-c-t8-hermite-reference-block.md`](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t8-hermite-reference-block.md#L7)，固定提交 `a7396fd6e5de7fe451e34c4b843916a690f7f3cd`，原行 7–226。原数学自带的独立复核与版本范围见 [来源记录](../reviews/source-review-provenance.json)；本次提取不构成新的数学复核。旧 T 编号只标识来源，不恢复研究记录或推进任务。

## 1. 原对象、参考对象与单一命题

沿用原加法 Fourier 规范与原 B：
\[
\widehat f(\xi)=\int_{\mathbb R}f(x)e^{-2\pi ix\xi}\,dx,\quad
P_\lambda=\mathbf1_{[-\lambda,\lambda]},\quad
(B_\lambda f)(u)=u^{1/2}\sum_{n\ge1}f(nu),\quad
H_\lambda=L^2([\lambda^{-1},\lambda],du/u).
\tag{1}
\]
原 B 在偶、支于 [−λ,λ] 的 L² 输入上按原有限求和定义。原模式按整个集中谱的全阶数编号，对固定整数 m≥1 写
\[
N=4(m+1),\quad J_m=\{0,4,\ldots,N\},\quad
F_{\lambda,m}=\operatorname{span}_{\mathbb C}\{\psi_{j,\lambda}:j\in J_m\}
\cap\{f(0)=\widehat f(0)=0\}.
\tag{2}
\]
该原目标空间未改变。另定义明确命名的参考映射
\[
\Phi_j(x)=\frac{2^{1/4}}{\sqrt{2^j j!}}H_j(\sqrt{2\pi}x)e^{-\pi x^2}
=p_j(x)e^{-\pi x^2},\qquad
V_m z=\sum_{j\in J_m}z_j\Phi_j,
\quad V_m:\mathbb C^{m+2}\longrightarrow L^2_{\rm even}(\mathbb R).
\tag{3}
\]
这里 p_j 是 Hermite 的多项式因子，**不是** T5/T10 的端点修正 pλ。由已入单的 Hermite 正交规范，V_m 等距。PλV_m 的像属于原 B 的输入域，但一般不属于原 Fλ,m；本文不把二者混同。

以下所有常数由固定 m 有限计算得到。为给保守的整块界，在多项式估计中暂用全部次数 0,…,N，记 d=N+1；d 大于实际参考块维数 m+2，这一额外损失明列如下：
\[
\begin{gathered}
d=N+1,\quad R_m=16d^2,\quad I_m=[R_m,R_m+1],\quad
\Lambda_m^{\rm ref}=R_m+1,\quad A_N=2d\,N!\,6^N,\\
\Delta_N=\big[(2N+1)2^{2N}d^N\big]^{-d},\qquad
T_N=dA_N^2(2R_m)^{2N},\qquad
\varepsilon_N=\left(\frac{\Delta_N}{T_N^N}\right)^{1/2},\\
\rho_m=\varepsilon_N e^{-4(R_m+1)^2},\qquad
s_m=\rho_m/2>0,\qquad
U_m=2\sqrt d\,A_N,\qquad
\gamma_m=\frac{5R_m^2}{2(R_m+1)^2}>0.
\end{gathered}
\tag{4}
\]
T_N 是一个标量预算，不是 T10 的传输算子。常数刻意粗，未要求数值实用性或最优性。

令 K_m=L²(I_m,du/u)，对每个实 λ≥Λ_m^ref 定义同一系数空间到固定 K_m 的两个块算子
\[
Y_{\lambda,m}z=(B_\lambda P_\lambda V_mz)|_{I_m},\qquad
Y_{\infty,m}z(u)=\sqrt u\sum_{n\ge1}(V_mz)(nu).
\tag{5}
\]
Y∞ 是将在下文证明良定的辅助局部无限和，**不是**把无限支撑函数送入原有限域 Bλ。Yλ 则始终使用原 Bλ 与同域截断输入。

**本次记录命题。** 对每个固定整数 m≥1、每个实 λ≥Λ_m^ref、全部复系数 z∈C^(m+2)，有
\[
\begin{gathered}
\|Y_{\lambda,m}z\|_{K_m}\ge s_m\|z\|_2,
\qquad \|Y_{\infty,m}z\|_{K_m}\ge s_m\|z\|_2,\\
\|Y_{\lambda,m}\|,\ \|Y_{\infty,m}\|\le U_m,\qquad
\|Y_{\lambda,m}-Y_{\infty,m}\|
\le U_m e^{-\gamma_m\lambda^2},\\
G_{\lambda,m}=Y_{\lambda,m}^*Y_{\lambda,m}\ge s_m^2 I_{m+2},\qquad
G_{\infty,m}=Y_{\infty,m}^*Y_{\infty,m}\ge s_m^2 I_{m+2},\\
\|G_{\lambda,m}-G_{\infty,m}\|
\le 2U_m^2e^{-\gamma_m\lambda^2}
=8dA_N^2e^{-\gamma_m\lambda^2}.
\end{gathered}
\tag{6}
\]
算子范数以原系数 Euclidean 范数及固定输出 K_m 计算。下界对整个复参考块一致，不依赖双矩或特定向量；Gram 常数显式给出，不只声称有限维正定。截断误差是真正的块范数误差，尚不是原 prolate 块到参考块的误差。

## 2. HYP / DEP 与当前障碍

- [T10 一般原传输](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t10-fixed-m-polynomial-transfer.md)及[完整](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/reviews/route-c-t10-transfer-adversarial-review.md)、[增量](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/reviews/route-c-t10-transfer-incremental-review.md)均 PASS；已读以核对当前链。其同一 A、原 B/D、一般传输与显式 T 已闭合，不参与本次记录下界证明，不由传输上界倒推 B 下界。
- [T3 局部统一下界](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t3-local-uniform-lower-bound.md)及[完整](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/reviews/route-c-t3-adversarial-review.md)、[增量](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/reviews/route-c-t3-incremental-review.md)均 PASS。其局部真实放大机制可用；但同号参考函数和最后的一维推广只适用于 m=1。一般复组合可能在各点抵消，本次记录用整个多项式 Gram 定量控制代替同号论证。
- [T2 单位方向](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t2-unit-kernel-direction.md) §4、§7 给真实 0/4/8 模式块 O(λ⁻²) 误差，范围不能自动扩大为全部 J_m。[T2 相对差](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t2-relative-endpoint-gap.md) §3 的谱定位明确只到 n≤9。它们仅用来定位后续缺口，不作一般模式近似前件。
- [T2 全阶数接口](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t2-prolate-phase-rank.md)命题(1)、§§2–7已审，给原模式编号、实偶代表和相位，不等于一般 Hermite 定量近似。[T9](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t9-fixed-m-leakage.md)的全固定 m 漏率已审；其变分试探空间不能自动识别每个实际模式或相同坐标的模式块，本文不消费绝对漏率作这种识别。
- audit_twenty_five C-SUM-FINITE、C-MOMENT-CORRECTION 均 THM，给原 B、F 的定义。UNVER-C-SUM-NONDEGENERACY 正式 OPEN、当前一般范围本地 unresolved；不将目标作前件。
- audit_twenty_five 91-SOURCES.md §C.1 的 CLASSIC-HermiteOscillator 已入单，给所有阶数的标准 Hermite 规范与正交性。显式 Hermite 多项式式、局部多项式 Gram 行列式和全部常数将在正文计算；不引用未核 prolate 渐近或未核有限 Gram 最小值。

本次记录无新增外部文献或 NUM 前件。矩核的近乎平行两行不是本命题的输入：若以后整个实际模式块有足够的近似，就能在整个块上比较并限制到原 F，无需先选稳定矩核基。本文先补这个路线中原先没有的定量参考下界；未付清的一般实际块近似在§7单列。

## 3. 局部多项式 Gram 的可计算下界

以下写 R=R_m。先在全部 0,…,N 上估计，不对原模式重编号。Hermite 有限展开和最高次系数为
\[
H_j(z)=j!\sum_{k=0}^{\lfloor j/2\rfloor}
\frac{(-1)^k(2z)^{j-2k}}{k!(j-2k)!},\qquad
\operatorname{lead}(p_j)=\ell_j
=\frac{2^{1/4}(4\pi)^{j/2}}{\sqrt{j!}}.
\tag{7}
\]
第一式由生成函数 e^(2zt−t²) 的有限阶系数直接得到；只用有限多项式算术。对 x≥1、0≤j≤N，用 √(2π)<3、分母至少1、项数≤d 以及 N! 上界，得到
\[
|p_j(x)|\le2dN!(6x)^N=A_Nx^N.
\tag{8}
\]
定义全部次数的实对称 Gram 矩阵
\[
H^{(N)}_{jk}=\int_R^{R+1}p_j(x)p_k(x)\,dx
\quad(0\le j,k\le N),\qquad
\operatorname{tr}H^{(N)}\le dA_N^2(2R)^{2N}=T_N.
\tag{9}
\]
迹界由 R+1≤2R 和区间长度1得到。为明确最小特征值，不能止于“这些多项式线性独立”。下面直接计算行列式。

在 t=x−R∈[0,1] 上，p_j(t+R) 到单项式基的变换是对角为 ℓ_j 的三角矩阵；平移不改最高次项。单项式 Gram 为 M_{jk}=1/(j+k+1)。用移位 Rodrigues 多项式
\[
L_k(t)=\frac1{k!}\frac{d^k}{dt^k}[t^k(t-1)^k],\qquad
\operatorname{lead}(L_k)=\binom{2k}{k},\qquad
\int_0^1 L_k(t)^2dt=\frac1{2k+1}
\tag{10}
\]
即可计算 det M。具体而言，t^k(t−1)^k 在两端的0至k−1阶导数均为零；k次分部积分使 L_k 与所有低于 k 次的多项式正交。把另一因子取 L_k，其 k 阶导数为 k! binom(2k,k)，便得到平方积分等于 binom(2k,k)∫₀¹t^k(1−t)^kdt=1/(2k+1)。其中 Beta 整数积分 (k!)²/(2k+1)! 可由逐次分部积分直接得到，k=0亦成立。三角基变换因此给
\[
\det M=\prod_{k=0}^N
\frac1{(2k+1)\binom{2k}{k}^{\,2}},\qquad
\det H^{(N)}=\left(\prod_{j=0}^N\ell_j^2\right)\det M
\ge\Delta_N.
\tag{11}
\]
最后的不等式逐因子及总乘积如下：ℓ_j²=√2(4π)^j/j!≥1/j!，∏j!≤d^(Nd)；∏(2k+1)≤(2N+1)^d；binom(2k,k)≤2^(2k)，故其平方的**总乘积**≤2^(4Σk)=2^(2Nd)。这恰给(4)的 Δ_N。没有误将每个 binomial 平方都界为2^(2N)。

H^(N) 正定，因为非零多项式不可能在一个区间几乎处为零。每个特征值不超过迹 T_N，由行列式的正特征值乘积知最小者至少 Δ_N/T_N^N。因此对任意复系数 w∈C^d，
\[
\left\|\sum_{j=0}^Nw_jp_j\right\|_{L^2(R,R+1)}
\ge\varepsilon_N\|w\|_2.
\tag{12}
\]
复系数由实对称正定矩阵的复 Hermitian 二次型同样控制。取稀疏向量 w_j=z_j（j∈J_m）、其余为零，并乘 Gaussian 最小权，得到实际 n=1 项的质量
\[
\|V_mz\|_{L^2(I_m,du)}
\ge e^{-\pi(R+1)^2}\varepsilon_N\|z\|_2
\ge\rho_m\|z\|_2.
\tag{13}
\]
这是与 λ 无关且可计算的整块质量下界。R 很大、ρ 很小并不影响其正性；关键是它们只依赖固定 m，不是随 λ 移动到原端点的衰减质量。

## 4. 全部 n≥2 项的真实相消预算

由(8)和复系数 Cauchy–Schwarz，m+2≤d，x≥1 时
\[
|(V_mz)(x)|\le\sqrt d\,A_Nx^Ne^{-\pi x^2}\|z\|_2.
\tag{14}
\]
当 x≥R=16d²≥2N 时，log x≤x 蕴含 N log x≤Nx≤x²/2；再用 π>3，得到
\[
|(V_mz)(x)|\le\sqrt d\,A_Ne^{-(5/2)x^2}\|z\|_2
\qquad(x\ge R).
\tag{15}
\]
对任何整数 M≥1，有 n²≥M²+(n−M)，且 e^(−5R²/2)≤1/2，于是
\[
\sum_{n=M}^{\infty}e^{-(5/2)n^2R^2}
\le2e^{-(5/2)M^2R^2}.
\tag{16}
\]
因此全部无限和在固定 I_m 上一致绝对收敛。每项附加的 √u 在该区间有界；在输出 K_m 的范数中它与测度 du/u 恰抵消。区间 du 长度为1，(15)–(16)给
\[
\left\|\sqrt u\sum_{n\ge2}(V_mz)(nu)\right\|_{K_m}
\le2\sqrt d\,A_Ne^{-10R^2}\|z\|_2.
\tag{17}
\]
对任意依赖 u 的子集——特别是原 λ 截断后保留的 n≥2 项——同一绝对上界仍成立。这一步不要求各项同号，支付了任意复组合与全部尾项的最坏相消。

现在验证 R=16d² 足够让(17)小于(13)的一半，避免留下待核的“取 R 足够大”。只用 log2<1、log6<2、log32<4、log d≤d 和 N!≤d^N，d≥2 时直接估得
\[
\begin{gathered}
\log A_N\le3d^2,\qquad
\log\Delta_N^{-1}\le3d^3,\qquad
\log T_N\le15d^2,\\
\log\varepsilon_N^{-1}\le9d^3,\qquad
\log\frac{4\sqrt d A_N}{\varepsilon_N}\le12d^3
\le5R^2\le6R^2-8R-4.
\end{gathered}
\tag{18}
\]
逐项核算：log A≤1+d+Nd+2N≤3d²；log Δ⁻¹=d[log(2N+1)+2Nlog2+Nlogd]≤d³+4d²≤3d³。log(2R)=log32+2logd≤4+2d，故 log T≤d+6d²+2d(4+2d)≤15d²。继而 log ε⁻¹=(log Δ⁻¹+NlogT)/2≤9d³，增加 log4+(log d)/2+logA 后≤12d³。R²=256d⁴使12d³≤5R²；R≥64使R²≥8R+4。这里实际 m≥1 给 d≥9，全部较弱 d≥2 条件均满足。

对(18)取指数即得
\[
2\sqrt d A_Ne^{-10R^2}
\le\frac12\varepsilon_Ne^{-4(R+1)^2}
=\rho_m/2=s_m.
\tag{19}
\]
若 λ≥R+1，则 I_m⊂[λ⁻¹,λ] 且 n=1 的整个局部项保留。对 Yλ 和 Y∞ 分别用反三角不等式、(13)、(17)、(19)，得范数至少 (ρ_m−ρ_m/2)‖z‖=s_m‖z‖。有限截断接缝仅影响零测集，全部实 λ 均适用。这证明(6)的两个统一下界；没有仅以 Gram 正定或单射冒充参数一致性。

## 5. 真正的截断算子范数与 Gram 误差

取 M=1 的(16)，对有限截断和无限和均给
\[
\|Y_{\lambda,m}\|,\ \|Y_{\infty,m}\|
\le2\sqrt d A_Ne^{-5R^2/2}\le U_m.
\tag{20}
\]
这是真实的固定区间参考块上界，与 λ 无关，不使用全域 O(λ) 代替。无限和可按一致绝对收敛取极限，且上述可积支配识别同一个 K_m 算子；不存在裸 L² 点采样，因为输入是明确的有限 Hermite 光滑块，有限 λ 又来自原 B 的同域截断。

对 u∈I_m，截掉的项满足 nu>λ，因此 n>λ/(R+1)。记 M_λ=⌊λ/(R+1)⌋+1≥2，用(15)–(16)控制所有可能截掉的项，得到
\[
\begin{aligned}
\|(Y_{\infty,m}-Y_{\lambda,m})z\|_{K_m}
&\le2\sqrt d A_Ne^{-(5/2)M_\lambda^2R^2}\|z\|_2\\
&\le U_m e^{-\gamma_m\lambda^2}\|z\|_2.
\end{aligned}
\tag{21}
\]
即使实际截断指标依赖 u，遗漏集合仍含在上述固定整数尾内，故该界是对整个系数单位球一致的范数界。λ/(R+1) 为整数时等式端点只影响零测集，严格不等式 n>λ/(R+1) 的约定一致。没有把 n,u 的指示集合抹去后作不合法等式换序。

由(20)、(21)，在同一个固定系数和输出空间中，
\[
\begin{aligned}
\|G_{\lambda,m}-G_{\infty,m}\|
&\le(\|Y_{\lambda,m}\|+\|Y_{\infty,m}\|)
\|Y_{\lambda,m}-Y_{\infty,m}\|\\
&\le2U_m^2e^{-\gamma_m\lambda^2}.
\end{aligned}
\tag{22}
\]
两个 Gram 的 s_m² 正下界已经分别由§4证明，故不需以尚未支付的误差扰动来推参考正定。至此(6)所有结论成立，构成同一个参考块子命题。
