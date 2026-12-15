# Euler–Gamma 对象、原公式号与论文输入

本页保留拆分后证明所需的定义、原编号公式和定位，不另写一份证明。规范证明均在 [euler-gamma.tex](../papers/euler-gamma.tex)。`[EG, §…]` 指原英文论文的既有章节；未加 `[EG]` 的原 §§1—13 指 EG-DINF-5，其对应位置列在下表。原 §15.1/15.2/15.4 的证明现由英文稿 §14 承担。

共同范围：真实未概率归一化的 Euler–Gamma 权、正首项多项式和原有限 Gram 压缩；内积按原稿第一变量线性。固定单素数和紧参数区间的结论不延伸为增长素数集或参数端点一致结论。关于频率投影，零后缀取原半线投影，不能将非零频率弧公式代入零点。

| 原章节 | 规范论文标签 |
|---|---|
| §1 | `sec:gram`, `prop:gramidentity`, `thm:arcsine` |
| §2 | `thm:closed-corner` |
| §3 | `lem:arcsine`, `prop:corner-word-realization` |
| §4 | `prop:corner-word-realization` |
| §5 | `prop:corner-schur` |
| §6 | `lem:hardy-inverse-corner`, `cor:abstract-corner` |
| §7 | `cor:relative`, `cor:single-response` |
| §8 | `cor:loworders`, `sec:numerics` |
| §9 | `cor:abstract-corner`, `prop:single-prime-C1` |
| §10 | `prop:single-prime-C1`, `thm:single-prime-limit` |
| §11 | `lem:single-ratios`, `prop:single-connection`, `sec:single-prime` |
| §12 | `lem:single-local-resolvent`, `prop:single-spectral-limits`, `prop:single-word-limit`, `prop:single-fixed-length` |
| §13 | `prop:single-prime-C1`, `cor:single-relative`, `cor:single-response` |

## 原对象与归一化

以下为原 §1.1 的对象声明。

### 1.1 实际有限次数对象

全文复内积取**第一变量线性**，与 [EG, §§2.1, 7.1] 一致；\(\log\) 表示自然对数。记

\[
\omega=\log2,\qquad q=2^{-\sigma},\qquad
c=\frac{1-q^2}{1+q^2},\quad
\kappa=1-c,\quad
\varsigma=\frac{(1-q^2)^2}{1+q^2}.
\tag{1.1}
\]

对 \(\sigma>0\)，定义未归一化为概率测度的两个权重

\[
w_{0,\sigma}(t)=\pi^{-\sigma}
\left|\Gamma\!\left(\frac{\sigma+it}{2}\right)\right|^2,
\qquad
w_{2,\sigma}(t)=\frac{w_{0,\sigma}(t)}{1-2q\cos(\omega t)+q^2}.
\tag{1.2}
\]

令 \(\phi_j(\cdot;\sigma)\) 是 \(w_{0,\sigma}(t)\,dt\) 的正首项系数正交归一多项式。设

\[
k_\sigma(t)=1-\frac{\varsigma}{1-2q\cos(\omega t)+q^2},
\qquad
K_n(\sigma)=\left(
\int_{\mathbb R}\phi_i(t;\sigma)\phi_j(t;\sigma)
k_\sigma(t)w_{0,\sigma}(t)\,dt
\right)_{i,j=0}^{n},
\tag{1.3}
\]

\[
d_n(\sigma)=\bigl((I-K_n(\sigma))^{-1}\bigr)_{nn}.
\tag{1.4}
\]

若 \(\mathsf G_n\) 为 \(w_{2,\sigma}\) 在基 \((\phi_j)_{j=0}^n\) 中的 Gram 矩阵，则
\(I-K_n=\varsigma\mathsf G_n\)。这里的 \(d_n\) 不是未缩放的 \((\mathsf G_n^{-1})_{nn}\)；准确关系为
\((\mathsf G_n^{-1})_{nn}=\varsigma d_n\)。这一缩放是闭式解释的组成部分。[EG, §7.2]


## 固定单素数的实际对象与主输入

### 10.1 对象与主定理

固定素数 \(p\ge2\) 与非退化紧区间
\(J=[a,b]\)，其中 \(0<a<b<1\)。退化区间或一般紧子集可先包含在这样的区间中。令

\[
\omega_p=\log p,\quad q_p=p^{-\sigma},\quad
c_p=\frac{1-q_p^2}{1+q_p^2},\quad \kappa_p=1-c_p,
\quad \varsigma_p=\frac{(1-q_p^2)^2}{1+q_p^2},
\tag{10.1}
\]

\[
w_{p,\sigma}(t)=\frac{w_{0,\sigma}(t)}
{1-2q_p\cos(\omega_pt)+q_p^2},\quad
k_{p,\sigma}(t)=1-\frac{\varsigma_p}
{1-2q_p\cos(\omega_pt)+q_p^2},
\]

\[
K_{n,p}(\sigma)=\left(\int_{\mathbb R}\phi_i\phi_j
k_{p,\sigma}w_{0,\sigma}\,dt\right)_{i,j=0}^{n},
\qquad d_{n,p}(\sigma)=((I-K_{n,p}(\sigma))^{-1})_{nn}.
\tag{10.2}
\]

与 §1 相同，测度没有归一化质量，\(\phi_j\) 是 Gamma 权的正交归一多项式；首项系数取正，复内积第一变量线性。记

\[
q_*=p^{-a},\qquad \theta=\theta_{p,J}
=\frac{2q_*}{1+q_*^2}<1.
\tag{10.3}
\]

Poisson 核的 Fourier 展开直接给出

\[
k_{p,\sigma}(t)=\sum_{m\in\mathbb Z}\beta_{m,p}(\sigma)e^{im\omega_pt},
\quad \beta_{0,p}=\kappa_p,\quad
\beta_{m,p}=-c_pq_p^{|m|}\quad(m\ne0).
\tag{10.4}
\]

这个级数在 \(\sigma\in J\)、\(t\in\mathbb R\) 上绝对一致收敛。与 §4.1 同一标量计算给出
\(\|K_{n,p}\|\le\theta\)，故

\[
\frac1{1+\theta}\le d_{n,p}(\sigma)\le\frac1{1-\theta}
\qquad(n\ge0,\ \sigma\in J).
\tag{10.5}
\]

<a id="eg-dinf-e3-001"></a>

**定理 10.1（EG-DINF-E3-001：实际单素数的闭式 \(C^1\) 极限）。** 对每个固定素数 \(p\ge2\) 和每个 \(J\Subset(0,1)\)，有

\[
\boxed{\lim_{n\to\infty}\|d_{n,p}-D_p\|_{C^1(J)}=0,
\qquad D_p(\sigma)=
\frac{1+p^{-2\sigma}}{(1-p^{-2\sigma})^{1+\nu_p}},
\quad \nu_p=\frac4\pi\arctan\frac1p.}
\tag{10.6}
\]

这里 \(\|f\|_{C^1(J)}=\sup_J|f|+\sup_J|f'|\)。本定理的全部统一性均针对固定的 \(p,J\)；不要求随 \(p\to\infty\) 或 \(\sigma\to0,1\) 一致。

证明在 §§11—13.1 中完成。§11 建立扩大参数区间的实际联络界；§12 将实际共轭次数算子的谱投影和有序词接到 §9.1 的模型；§13.1 用 Neumann 级数完成逆角极限。这个证明直接给出所要求的 \(C^1\) 收敛，不追加新的 \(n\) 的收敛幂率。


## 联络所需规范

固定 `J=[a,b]⊂(0,1)`。`h_j` 在速率补充 §16 表示原 Gamma 多项式范数平方 `mathfrak h_j=4π(2π)^{-σ}Γ(j+σ)/j!`，不同于单素数首一范数。原生成函数为 `(1+z²)^{-σ/2} exp(t arctan z)`；`φ_j=P_j/√mathfrak h_j`、`ψ_j=φ_j√w_0`、`U_σe_j=ψ_j`。联络矩阵 `B_σ(j,n)=∫ψ_j ∂_σψ_n dt` 为实反对称；固定奇偶相位变换后为原式 (11.5)。完整定义和证明见论文 `eq:single-connection-entries`（若使用原 p=2 记号见 `eq:Btilde`）、`lem:single-ratios`、`prop:single-connection`，实际 `U_σ` 微分见 `eq:single-U-derivative`。

## 原编号公式索引

以下公式只为原编号引用提供可读定位；适用前提和证明以表中对应完整命题为准，不能脱离该命题单独扩大范围。

<a id="old-equation-1-5"></a>

原式 (1.5)；规范位置：`sec:gram`, `prop:gramidentity`, `thm:arcsine`。

\[
\Pi_b=\mathbf1_{(-\infty,1]}(A_b)\quad(b\ne0),
\qquad \Pi_0=P_{\le0}.
\tag{1.5}
\]

<a id="old-equation-1-6"></a>

原式 (1.6)；规范位置：`sec:gram`, `prop:gramidentity`, `thm:arcsine`。

\[
\beta_0=\kappa,\qquad \beta_m=-cq^{|m|}\quad(m\ne0).
\tag{1.6}
\]

<a id="old-equation-1-7"></a>

原式 (1.7)；规范位置：`sec:gram`, `prop:gramidentity`, `thm:arcsine`。

\[
L_{\boldsymbol m}=
\begin{cases}
\langle\Pi_{\omega s_{\ell-1}}\cdots\Pi_{\omega s_1}e_0,e_0\rangle,
&\sum_{j=1}^{\ell}m_j=0,\\
0,&\sum_{j=1}^{\ell}m_j\ne0.
\end{cases}
\tag{1.7}
\]

<a id="old-equation-1-8"></a>

原式 (1.8)；规范位置：`sec:gram`, `prop:gramidentity`, `thm:arcsine`。

\[
G_\ell(\sigma)=
\sum_{\boldsymbol m\in\mathbb Z^\ell}
\left(\prod_{j=1}^{\ell}\beta_{m_j}(\sigma)\right)L_{\boldsymbol m},
\qquad
d_n\longrightarrow d_\infty=1+\sum_{\ell\ge1}G_\ell
\quad\text{于 }C^1(I).
\tag{1.8}
\]

<a id="old-equation-1-9"></a>

原式 (1.9)；规范位置：`sec:gram`, `prop:gramidentity`, `thm:arcsine`。

\[
|G_\ell|\le\theta^\ell,
\qquad |G_\ell'|\le\ell D_*\theta^{\ell-1}
\quad\text{于 }I.
\tag{1.9}
\]

<a id="old-equation-2-1"></a>

原式 (2.1)；规范位置：`thm:closed-corner`。

\[
\boxed{\displaystyle
d_\infty(\sigma)=\frac1c(1-q^2)^{-\nu}
=\frac{1+q^2}{(1-q^2)^{1+\nu}},
\qquad \nu=\frac2\pi\arccos\frac35.}
\tag{2.1}
\]

<a id="old-equation-2-2"></a>

原式 (2.2)；规范位置：`thm:closed-corner`。

\[
G_\ell=\langle\mathcal K^\ell v,v\rangle,
\qquad
d_\infty=\langle(I-\mathcal K)^{-1}v,v\rangle.
\tag{2.2}
\]

<a id="old-equation-3-1"></a>

原式 (3.1)；规范位置：`lem:arcsine`, `prop:corner-word-realization`。

\[
E_b=\{\xi:\sin\xi\ge\tanh b\}\quad(b>0),
\qquad
E_b=\{\xi:\sin\xi\le-\tanh|b|\}\quad(b<0)
\tag{3.1}
\]

<a id="old-equation-3-2"></a>

原式 (3.2)；规范位置：`lem:arcsine`, `prop:corner-word-realization`。

\[
\alpha(b)=\mu(E_b)=\frac1\pi\arccos(\tanh|b|).
\tag{3.2}
\]

<a id="old-equation-3-3"></a>

原式 (3.3)；规范位置：`lem:arcsine`, `prop:corner-word-realization`。

\[
P_kP_1=P_k,\qquad P_lP_{-1}=P_l,
\qquad P_kP_l=0.
\tag{3.3}
\]

<a id="old-equation-4-1"></a>

原式 (4.1)；规范位置：`prop:corner-word-realization`。

\[
\mathfrak H=\ell^2(\mathbb Z_{\rm freq};\mathfrak h),
\qquad
\mathcal P=\operatorname{diag}(P_k)_{k\in\mathbb Z},
\qquad
\mathcal H=\operatorname{ran}\mathcal P.
\tag{4.1}
\]

<a id="old-equation-4-2"></a>

原式 (4.2)；规范位置：`prop:corner-word-realization`。

\[
(\mathcal C f)_k=\sum_{l\in\mathbb Z}\beta_{k-l}f_l,
\qquad
\mathcal K=\mathcal P\mathcal C\mathcal P\big|_{\mathcal H},
\qquad v=\delta_0\otimes e_0.
\tag{4.2}
\]

<a id="old-equation-5-1"></a>

原式 (5.1)；规范位置：`prop:corner-schur`。

\[
A=\begin{pmatrix}cI&B^*\\ B&D\end{pmatrix}.
\tag{5.1}
\]

<a id="old-equation-5-2"></a>

原式 (5.2)；规范位置：`prop:corner-schur`。

\[
(Bu)_k=cq^{|k|}P_ku\quad(k\ne0),
\qquad D_{kl}=cq^{|k-l|}P_kP_l\quad(k,l\ne0).
\tag{5.2}
\]

<a id="old-equation-5-3"></a>

原式 (5.3)；规范位置：`prop:corner-schur`。

\[
(Fu)_1=qP_1u,\qquad (Fu)_{-1}=qP_{-1}u,
\qquad (Fu)_k=0\quad(|k|\ge2).
\tag{5.3}
\]

<a id="old-equation-5-4"></a>

原式 (5.4)；规范位置：`prop:corner-schur`。

\[
DF=B,\qquad D^{-1}B=F,
\qquad B^*D^{-1}B=cq^2P_0(P_1+P_{-1})P_0.
\tag{5.4}
\]

<a id="old-equation-5-9"></a>

原式 (5.9)；规范位置：`prop:corner-schur`。

\[
\mathcal S=T_-(a_q):=P_0M_{a_q}P_0\big|_{H_-^2},
\qquad a_q(\xi)=c\bigl(1-q^2\mathbf1_E(\xi)\bigr),
\tag{5.9}
\]

<a id="old-equation-6-1"></a>

原式 (6.1)；规范位置：`lem:hardy-inverse-corner`, `cor:abstract-corner`。

\[
\langle T_-(a)^{-1}1,1\rangle
=\exp\left(-\int_{\mathbb T}\log a\,d\mu\right).
\tag{6.1}
\]

<a id="old-equation-6-2"></a>

原式 (6.2)；规范位置：`lem:hardy-inverse-corner`, `cor:abstract-corner`。

\[
\inf_{\substack{f\in H_-^2\\\langle f,1\rangle=1}}
\langle Tf,f\rangle
=\frac1{\langle T^{-1}1,1\rangle}.
\tag{6.2}
\]

<a id="old-equation-6-3"></a>

原式 (6.3)；规范位置：`lem:hardy-inverse-corner`, `cor:abstract-corner`。

\[
h(z)=\exp\left[
\frac12\int_{\mathbb T}\frac{e^{it}+z}{e^{it}-z}g(t)\,d\mu(t)
\right].
\tag{6.3}
\]

<a id="old-equation-6-4"></a>

原式 (6.4)；规范位置：`lem:hardy-inverse-corner`, `cor:abstract-corner`。

\[
h_0:=h(0)=\exp\left(\frac12\int g\,d\mu\right)>0.
\tag{6.4}
\]

<a id="old-equation-6-6"></a>

原式 (6.6)；规范位置：`lem:hardy-inverse-corner`, `cor:abstract-corner`。

\[
\mu(E)=2\alpha(\omega)=\frac2\pi\arccos\frac35=\nu.
\tag{6.6}
\]

<a id="old-equation-8-1"></a>

原式 (8.1)；规范位置：`cor:loworders`, `sec:numerics`。

\[
L_{(1,-1,1,-1)}
=\langle P_{-1}P_0P_{-1}e_0,e_0\rangle
=\frac12(\alpha_1+\alpha_1^2),
\tag{8.1}
\]

<a id="old-equation-8-2"></a>

原式 (8.2)；规范位置：`cor:loworders`, `sec:numerics`。

\[
L_{(1,-1,-1,1)}
=\langle P_{-1}P_0P_1e_0,e_0\rangle
=\frac12\alpha_1^2>0.
\tag{8.2}
\]

<a id="old-equation-10-7"></a>

原式 (10.7)；规范位置：`prop:single-prime-C1`, `thm:single-prime-limit`。

\[
\frac{\gamma_n(\{p\},\sigma)}{\gamma_n(\varnothing,\sigma)}
=(\varsigma_pd_{n,p})^{1/2},\qquad
\frac{h_n^{(p)}}{h_n^{(0)}}=(\varsigma_pd_{n,p})^{-1},\qquad
\frac{a_n(\{p\},\sigma)}{a_n(\varnothing,\sigma)}
=\left(\frac{d_{n,p}}{d_{n+1,p}}\right)^{1/2}.
\tag{10.7}
\]

<a id="old-equation-11-1"></a>

原式 (11.1)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
A_a=\frac1a+\log\frac2a,
\qquad L_a=\frac{2\gamma R_a}{a},
\qquad c_0=\frac{1+2\sqrt2}{4}.
\tag{11.1}
\]

<a id="old-equation-11-2"></a>

原式 (11.2)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
\boxed{
M_J=\frac\pi4+c_0L_a+\frac{C_a}{\epsilon},
\qquad
N_J=\frac{c_0R_a}{a}
+\frac{C_a}{2}\left(\frac{A_a}{\epsilon}+\frac1{\epsilon^2}\right).
}
\tag{11.2}
\]

<a id="old-equation-11-3"></a>

原式 (11.3)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
B_\sigma(j,n)=\int_{\mathbb R}\psi_j(t;\sigma)
\partial_\sigma\psi_n(t;\sigma)\,dt.
\tag{11.3}
\]

<a id="old-equation-11-4"></a>

原式 (11.4)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
B_\sigma(n-2k,n)=\frac{(-1)^k}{4k}
\left(\frac{\mathfrak h_{n-2k}(\sigma)}{\mathfrak h_n(\sigma)}\right)^{1/2},
\quad 1\le k\le\lfloor n/2\rfloor,
\tag{11.4}
\]

<a id="old-equation-11-5"></a>

原式 (11.5)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
\widetilde B_\sigma(r,s)=\frac{\rho_{rs}(\sigma)}{4(s-r)}\quad(r\ne s),
\qquad \widetilde B_\sigma(r,r)=0,
\tag{11.5}
\]

<a id="old-equation-11-6"></a>

原式 (11.6)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
\rho_{rs}^2=
\frac{\Gamma(j+\sigma)\,k!}{\Gamma(k+\sigma)\,j!}
=\prod_{l=j+1}^{k}\frac{l}{l+\sigma-1}.
\tag{11.6}
\]

<a id="old-equation-11-7"></a>

原式 (11.7)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
\partial_\sigma\rho_{rs}=-\frac12\rho_{rs}H_{rs},
\qquad
\partial_\sigma\widetilde B_\sigma(r,s)
=-\frac{\rho_{rs}H_{rs}}{8(s-r)}.
\tag{11.7}
\]

<a id="old-equation-11-10"></a>

原式 (11.10)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
\log\rho_{rs}
=\frac12\sum_{l=j+1}^{k}\log\left(1+\frac{1-\sigma}{l+\sigma-1}\right)
\le\gamma H_{rs}.
\tag{11.10}
\]

<a id="old-equation-11-16"></a>

原式 (11.16)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
U'_\sigma=U_\sigma B_\sigma,
\qquad (U_\sigma^*)'=-B_\sigma U_\sigma^*.
\tag{11.16}
\]

<a id="old-equation-11-22"></a>

原式 (11.22)；规范位置：`lem:single-ratios`, `prop:single-connection`, `sec:single-prime`。

\[
K'_{p,\sigma}
=U_\sigma^*M_{k'_{p,\sigma}}U_\sigma+[K_{p,\sigma},B_\sigma],
\tag{11.22}
\]

<a id="old-equation-12-1"></a>

原式 (12.1)；规范位置：`lem:single-local-resolvent`, `prop:single-spectral-limits`, `prop:single-word-limit`, `prop:single-fixed-length`。

\[
W_{n,\boldsymbol m,p}(\sigma)=
\bigl(D_\sigma(u_1)P_{\le n}D_\sigma(u_2)\cdots
P_{\le n}D_\sigma(u_\ell)\bigr)_{nn}.
\tag{12.1}
\]

<a id="old-equation-12-2"></a>

原式 (12.2)；规范位置：`lem:single-local-resolvent`, `prop:single-spectral-limits`, `prop:single-word-limit`, `prop:single-fixed-length`。

\[
A_b=\cosh(2b)I-\sinh(2b)X,
\qquad
\Pi_b=\mathbf1_{(-\infty,1]}(A_b)\ (b\ne0),
\qquad \Pi_0=P_{\le0}.
\tag{12.2}
\]

<a id="old-equation-12-3"></a>

原式 (12.3)；规范位置：`lem:single-local-resolvent`, `prop:single-spectral-limits`, `prop:single-word-limit`, `prop:single-fixed-length`。

\[
L_{\boldsymbol m,p}=
\begin{cases}
\langle\Pi_{b_{\ell-1}}\cdots\Pi_{b_1}e_0,e_0\rangle,&t=0,\\
0,&t\ne0.
\end{cases}
\tag{12.3}
\]

<a id="old-equation-12-4"></a>

原式 (12.4)；规范位置：`lem:single-local-resolvent`, `prop:single-spectral-limits`, `prop:single-word-limit`, `prop:single-fixed-length`。

\[
\boxed{\lim_{n\to\infty}
\|W_{n,\boldsymbol m,p}-L_{\boldsymbol m,p}\|_{C^1(J)}=0.}
\tag{12.4}
\]

<a id="old-equation-12-5"></a>

原式 (12.5)；规范位置：`lem:single-local-resolvent`, `prop:single-spectral-limits`, `prop:single-word-limit`, `prop:single-fixed-length`。

\[
Q_{n,\sigma}(b)=D_\sigma(b)^*\frac NnD_\sigma(b),
\qquad
\operatorname{Dom}Q_{n,\sigma}(b)
=D_\sigma(b)^*\operatorname{Dom}N.
\tag{12.5}
\]

<a id="old-equation-13-3"></a>

原式 (13.3)；规范位置：`prop:single-prime-C1`, `cor:single-relative`, `cor:single-response`。

\[
T_1(L)=D_{p,J}\left(
\frac{(L+1)\theta^L}{1-\theta}
+\frac{\theta^{L+1}}{(1-\theta)^2}\right).
\tag{13.3}
\]

<a id="old-equation-13-4"></a>

原式 (13.4)；规范位置：`prop:single-prime-C1`, `cor:single-relative`, `cor:single-response`。

\[
\varsigma_pD_p=(1-p^{-2\sigma})^{\eta_p}<1,
\tag{13.4}
\]

<a id="old-equation-13-8"></a>

原式 (13.8)；规范位置：`prop:single-prime-C1`, `cor:single-relative`, `cor:single-response`。

\[
\rho_{n,p}=\frac12\left(
\frac{d'_{n,p}}{d_{n,p}}-\frac{d'_{n+1,p}}{d_{n+1,p}}\right).
\tag{13.8}
\]

<a id="old-equation-13-9"></a>

原式 (13.9)；规范位置：`prop:single-prime-C1`, `cor:single-relative`, `cor:single-response`。

\[
V_{nn,p}=\psi(n+\sigma)-\log(2\pi)
-\partial_\sigma\log(\varsigma_pd_{n,p}).
\tag{13.9}
\]

<a id="old-equation-13-10"></a>

原式 (13.10)；规范位置：`prop:single-prime-C1`, `cor:single-relative`, `cor:single-response`。

\[
\frac{D_p'}{D_p}=-2(\log p)p^{-2\sigma}
\left(\frac1{1+p^{-2\sigma}}+\frac{1+\nu_p}{1-p^{-2\sigma}}\right),
\qquad
V_{n+1,n+1,p}-V_{nn,p}=\frac1{n+\sigma}+2\rho_{n,p}.
\tag{13.10}
\]

## 两个常用接口

原引理 11.1 的 Gamma 比界由 `lem:single-ratios` 承担，原 §11.2 的有界联络与真实基底微分由 `prop:single-connection` 承担，原 §11.3 的全部 Euler 频率尾在论文 §13 的 Multipliers and Euler tails 中保留。原 §12 的实际自伴实现、移动角及固定输入强极限分别见 `lem:single-local-resolvent` 与 `prop:single-spectral-limits`。它们不自动提供随次数移动或增长的输入。

原 V1 的绝对型域等式是论文 `prop:graph` 同一界 `|V|≤ell+C`、`ell≤|V|+C` 的直接推论：积分这两个不等式即得 `Dom|M_V|^{1/2}=Dom M_ell^{1/2}`；图范数界由该命题 (c) 与投影收缩性得到。这不将完整物理 Weil 算子认作频率乘法算子。
