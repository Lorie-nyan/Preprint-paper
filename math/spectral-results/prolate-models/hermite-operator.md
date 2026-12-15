# Prolate 微分表达式、Hermite 图核与四条 Fourier 链

本稿承接原 `shared/legacy/attempts/prolate-restriction.md` §2 的精确恒等式、`extension-flow.md` §3.1 的链系数，以及 [O1 §4.4(c)–(e)](../realizations/proofs/o1-archimedean-sequence-dictionary.md#44-定理-b-的证明) 已给出的图闭包与亏指数演绎。原 `extension-flow.md` §3.2 的有限数值表不承担亏指数结论。这里将外部前件与本地证明分开固定，保留全部指标与偶指标的区别。

<a id="operator-identity"></a>

## 1. 精确表达式与指标规范

令 $\lambda>0$，$\mathcal Ff(\xi)=\int_{\mathbb R}f(x)e^{-2\pi ix\xi}\,dx$，在 Schwartz 空间上定义

$$
S=-i\left(x\partial_x+\frac12\right),\qquad
W_\lambda=-\partial_x(\lambda^2-x^2)\partial_x+(2\pi\lambda)^2x^2.
$$

令 $h_n$ 为实归一化 Hermite 函数，$N_Hh_n=nh_n$；其振子规范是

$$
(-\partial_x^2+4\pi^2x^2)h_n=4\pi\left(n+\frac12\right)h_n,
\qquad \mathcal Fh_n=(-i)^nh_n.
$$

**命题（原 `CCM24-ALG-N`）。** 在 $\mathcal S(\mathbb R)$ 上，且作为微分表达式，有

$$
W_\lambda=-S^2+4\pi\lambda^2\left(N_H+\frac12\right)-\frac14.
\tag{1}
$$

**证明。** $(x\partial_x)^2=x^2\partial_x^2+x\partial_x$，故

$$
-S^2-\frac14=x^2\partial_x^2+2x\partial_x
=\partial_xx^2\partial_x.
$$

将 $W_\lambda$ 展开为
$\lambda^2(-\partial_x^2+4\pi^2x^2)+\partial_xx^2\partial_x$，代入振子恒等式即得 (1)。这里的 $N_H$ 是完整 Hermite 指标。在偶基 $h_{2m}$ 上，若定义 $Nh_{2m}=mh_{2m}$，则 $N_H=2N$，相应项才写成 $2\pi\lambda^2(4N+1)$。这不改变 $\lambda$。证毕。

等式 (1) 在公共核上成立，不凭这个等式指定任何自伴延拓。

<a id="fourier-chains"></a>

## 2. 四条链与系数

由 Hermite 升降公式，

$$
\left(x\partial_x+\frac12\right)h_n
=\frac12\sqrt{n(n-1)}h_{n-2}
-\frac12\sqrt{(n+1)(n+2)}h_{n+2}.
\tag{2}
$$

再作用一次，并在 (1) 中代入，得到

$$
W_\lambda h_n=e_{n-4}h_{n-4}+d_nh_n+e_nh_{n+4},
$$

其中负指标项省略，且

$$
d_n=-\frac{n^2+n+1}{2}+4\pi\lambda^2\left(n+\frac12\right)-\frac14,
\qquad e_n=\frac14\sqrt{(n+1)(n+2)(n+3)(n+4)}>0.
\tag{3}
$$

因此 $\mathcal H_r=\overline{\operatorname{span}}\{h_{r+4k}:k\ge0\}$，$r=0,1,2,3$，是四个不混合的链空间；它们恰为 $\mathcal F$ 本征值 $(-i)^r$ 的空间。链上的 Jacobi 系数是 $d_{r+4k}$、$e_{r+4k}$。偶空间为 $\mathcal H_0\oplus\mathcal H_2$，奇空间为 $\mathcal H_1\oplus\mathcal H_3$。

公式也可由 $\mathcal F S\mathcal F^{-1}=-S$、$\mathcal F N_H\mathcal F^{-1}=N_H$ 检查 Fourier 对易。$|d_{r+4k}|/e_{r+4k}\to2$ 只是系数渐近；该比值本身不证明极限圆分类。

<a id="hermite-core"></a>

## 3. Hermite 张成与微分极小算子的图闭包

定义 $D_H=\operatorname{span}\{h_n:n\ge0\}$，$A=\overline{W_\lambda|_{D_H}}$；令 $W_{\min}=\overline{W_\lambda|_{\mathcal S(\mathbb R)}}$，采用 CM22 的 Schwartz 极小实现规范。

**命题。** $A=W_{\min}$。同一结论在偶空间、奇空间及每个 Fourier 链空间内成立。

**证明。** 包含 $A\subset W_{\min}$ 来自 $D_H\subset\mathcal S$。反向，取 $f\in\mathcal S$，写 $f=\sum_nc_nh_n$。振子 $H=-\partial_x^2+4\pi^2x^2$ 在 $\mathcal S$ 上对称且保持 $\mathcal S$，故对任意整数 $j\ge0$，

$$
|c_n|=\left|\frac{\langle H^jf,h_n\rangle}{[4\pi(n+1/2)]^j}\right|
\le \frac{\|H^jf\|}{[4\pi(n+1/2)]^j}.
$$

所以 $c_n$ 速降。$W_\lambda$ 在 $\mathcal S$ 上对称，且 (3) 是有限带矩阵，故 $W_\lambda f$ 的第 $n$ 个 Hermite 系数就是 (3) 对 $c$ 的形式矩阵作用。设 $c^{(M)}=\mathbf1_{n\le M}c$，$f_M=\sum_{n\le M}c_nh_n$，则 $f_M\to f$。由 $|d_n|+e_n+e_{n-4}\le C_\lambda(n+1)^2$，

$$
\|W_\lambda(f-f_M)\|^2
\le C_\lambda'\sum_{n\ge M-4}(n+1)^4
\sum_{\substack{|m-n|\le4\\m\ge0}}|c_m|^2
\longrightarrow0.
$$

因而 $f_M\to f$ 于图范数，$A$ 包含 $W_\lambda|_{\mathcal S}$ 的图闭包，得到相等。宇称与 Fourier 扇区投影是 $I,\mathcal F,\mathcal F^2,\mathcal F^3$ 的有限线性组合，保持 $\mathcal S$ 并与 $W_\lambda$ 交换；对图逼近应用相应投影便得各扇区的同一结论。证毕。

这是极小实现的图核结论；$D_H$ 不是下节任何具有非零缺陷的自伴延拓的图核。

<a id="hermite-deficiency"></a>

## 4. 每链亏指数与延拓参数

**外部前件。** Connes–Moscovici, *The UV prolate spectrum matches the zeros of zeta*, [PNAS 119 (2022), e2123174119](https://doi.org/10.1073/pnas.2123174119)，Lemma 1.1：上节规范下的 $W_{\min}$ 对 $\lambda>0$ 有亏指数 $(4,4)$。本文引用该微分算子的总亏指数；没有用有限截断或多项式数值估计替代它。

**命题（原 `S-HERMITE-DEFICIENCY` 的演绎结论）。** 每条 $n\bmod4$ 链的极小闭实现有亏指数 $(1,1)$；偶、奇空间分别为 $(2,2)$，全空间为 $(4,4)$。因此 Hermite 张成上的对称算子不是本质自伴的。

**证明。** 先说明单个半直线 Jacobi 链的亏维数至多 $1$。对 $z\notin\mathbb R$，伴随缺陷向量 $u$ 满足

$$
e_ku_{k+1}+(d_k-z)u_k+e_{k-1}u_{k-1}=0,
\qquad e_{-1}u_{-1}=0.
$$

左端方程由 $u_0$ 唯一确定 $u_1$，以后由 $e_k>0$ 递推唯一确定全部 $u_k$。平方可和的解空间因此至多一维；实系数的复共轭把 $z=i$ 与 $z=-i$ 的空间互换，所以两亏维数相等，各为 $0$ 或 $1$。第 3 节与有限直和闭包性质给 $W_{\min}=\bigoplus_{r=0}^3 A_r$，亏维数在有限直和下相加。CM22 给总数 $4$，四个不超过 $1$ 的非负整数只能全为 $1$。再按宇称相加即得其余结论。证毕。

每链的自伴延拓由一个单位相位参数指定。若要求全空间延拓与 $\mathcal F$ 交换，von Neumann 参数必须在两个缺陷空间之间 intertwine $\mathcal F$。四个 Fourier 特征值互异，且各链的两个缺陷空间各一维，因此该参数逐链为单位标量，得到 $U(1)^4$。不要求 Fourier 对易时，完整参数空间是 $U(4)$。CM22 Theorem 1.6 再以与 $P_\lambda,\widehat P_\lambda$ 交换的条件选取其指定 $W_{sa}$；其偶扇区序列域及边界向量完整保留在 [O1](../realizations/proofs/o1-archimedean-sequence-dictionary.md)。

本节不推出任何未指定实现的“谱”，也不推出延拓族的 Cesàro 计数常数存在或连续；后者仍须相应的一致渐近输入。
