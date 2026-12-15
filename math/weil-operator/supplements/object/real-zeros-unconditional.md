> 2026-10-25 按数学成果整理的派生正文。保留依据：定理1：任意连续实偶卷积核之任一单重非零极端本征值的Fourier实零点结论；Toeplitz/Carathéodory–Fejér阶梯逼近的完整证明。新稿没有该连续核定理，不能用型(5.2)定理替代。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 连续实偶卷积核的极端特征向量实零点定理

设 $h\in C([-L,L])$ 为实值偶核，$K$ 是 $L^2[0,L]$ 上卷积积分算子。若非零极端特征值 $\mu$ 单重，则其本征函数的Fourier变换零点全实。原标签 `CvS25-T3.1-EXTREME`，原登记 `THM`；以下保留完整证明。去极点特化及其重复证明统一见 [PF](../../papers/polefree-weil-form.md) 与 [RZ](../../papers/real-zeros-simplicity.md)。

## 0. 记号与背景

- **Fourier 变换.** 对 $u\in L^2[0,L]$（零延拓），$\widehat u(z)=\int_0^Lu(x)e^{-izx}dx$。它是整函数，并且由 Cauchy–Schwarz，
  $$\lvert\widehat u(z)\rvert\le\lVert u\rVert_2\Big(\int_0^Le^{2x\operatorname{Im}z}dx\Big)^{1/2}.\tag{0.1}$$
  所以 $L^2$ 收敛蕴含 Fourier 变换在 $\mathbb C$ 上内闭一致收敛。$u\ne0$ 时 $\widehat u\not\equiv0$（Plancherel）。
- **Hurwitz.** `CLASSIC-Hurwitz` 的推论：在 $\mathbb C$ 上内闭一致收敛的整函数列，若每项的零点都是实的、极限不恒为零，则极限的零点都是实的。
- **min-max 值.** 对有界自伴算子 $A$，记 $\lambda_k^{\downarrow}(A)=\sup_{\dim V=k}\inf_{v\in V,\,\lVert v\rVert=1}\langle v,Av\rangle$。Weyl 不等式：$\lvert\lambda_k^{\downarrow}(A)-\lambda_k^{\downarrow}(B)\rvert\le\lVert A-B\rVert$。

## 1. 定理 1 的证明

**归约.** 若 $\mu=\min\operatorname{Sp}K$，把 $h$ 换成 $-h$：$K$ 换成 $-K$，本征函数不变，$\mu$ 换成 $\max\operatorname{Sp}(-K)$。以下设 $\mu=\max\operatorname{Sp}K$。核连续，$K$ 是 Hilbert–Schmidt 算子，因而紧；$L^2[0,L]$ 无穷维，故 $0\in\operatorname{Sp}K$，$\mu\ge0$；又 $\mu\ne0$，故 $\mu>0$，且 $\mu$ 在 $\operatorname{Sp}K$ 中孤立。取 $\delta\in(0,\mu/2)$ 使 $\operatorname{Sp}K\cap(\mu-2\delta,\infty)=\{\mu\}$，取单位本征函数 $\xi$。由谱定理，$K$ 在 $\xi^{\perp}$ 上的谱含于 $(-\infty,\mu-2\delta]$，故 $\lambda_1^{\downarrow}(K)=\mu$，$\lambda_2^{\downarrow}(K)\le\mu-2\delta$（任一二维子空间含与 $\xi$ 正交的单位向量）。

**第 1 步（阶梯逼近）.** 对 $n\ge2$ 令 $\alpha=L/n$，$\chi_j$ 为 $[j\alpha,(j+1)\alpha)$ 的示性函数（$0\le j<n$），$h_k:=h(k\alpha)$（$\lvert k\rvert<n$；$h$ 偶，故 $h_{-k}=h_k$），
$$R_n:=\sum_{i,j=0}^{n-1}h_{i-j}\,\lvert\chi_i\rangle\langle\chi_j\rvert .$$
$R_n$ 是以 $H_n(x,y)=h_{i-j}$（$(x,y)\in[i\alpha,(i+1)\alpha)\times[j\alpha,(j+1)\alpha)$）为核的积分算子。此时 $\lvert(x-y)-(i-j)\alpha\rvert<\alpha$，且 $x-y$ 与 $(i-j)\alpha$ 都在 $[-L,L]$ 内，故 $\lvert H_n(x,y)-h(x-y)\rvert\le\omega_h(\alpha)$，$\omega_h$ 为 $h$ 在 $[-L,L]$ 上的连续模。于是
$$\varepsilon_n:=\lVert R_n-K\rVert\le\lVert R_n-K\rVert_{\rm HS}\le L\,\omega_h(\alpha)\to0\qquad(n\to\infty).$$
在 $\mathrm{span}\{\chi_j\}$ 的标准正交基 $e_j=\alpha^{-1/2}\chi_j$ 下，$\langle e_i,R_ne_j\rangle=\alpha h_{i-j}$；$R_n$ 在 $\mathrm{span}\{\chi_j\}^{\perp}$ 上为零。所以 $R_n$ 的非零本征值就是实对称 Toeplitz 矩阵 $\alpha T_n$（$T_n:=(h_{i-j})_{0\le i,j<n}$）的非零本征值，非零本征值的本征向量都在 $\mathrm{span}\{\chi_j\}$ 中。

**第 2 步（最大本征值单重，本征向量收敛）.** 设 $\varepsilon_n<\delta/2$。由 Weyl 不等式，$\lambda_1^{\downarrow}(R_n)\ge\mu-\varepsilon_n>\mu-\delta/2>0$，$\lambda_2^{\downarrow}(R_n)\le\mu-2\delta+\varepsilon_n<\mu-\tfrac32\delta$。$R_n$ 自伴、有限秩，$\lambda_1^{\downarrow}(R_n)>0$ 就是它的最大本征值 $\mu_n:=\max\operatorname{Sp}R_n$，而 $\lambda_2^{\downarrow}(R_n)<\mu_n$ 说明 $\mu_n$ 单重。由第 1 步，$\mu_n$ 是 $\alpha T_n$ 的最大本征值，单重。

取 $R_n$ 关于 $\mu_n$ 的单位本征向量 $\xi_n$，相位使 $a:=\langle\xi,\xi_n\rangle\ge0$；写 $\xi_n=a\xi+\xi^{\perp}$，$\xi^{\perp}\perp\xi$，$a^2+\lVert\xi^{\perp}\rVert^2=1$。由 $K\xi=\mu\xi$，交叉项为零，
$$\langle\xi_n,K\xi_n\rangle=a^2\mu+\langle\xi^{\perp},K\xi^{\perp}\rangle\le a^2\mu+(\mu-2\delta)\lVert\xi^{\perp}\rVert^2=\mu-2\delta\lVert\xi^{\perp}\rVert^2 .$$
另一方面 $\langle\xi_n,K\xi_n\rangle\ge\langle\xi_n,R_n\xi_n\rangle-\varepsilon_n=\mu_n-\varepsilon_n\ge\mu-2\varepsilon_n$。故 $\lVert\xi^{\perp}\rVert^2\le\varepsilon_n/\delta$，从而
$$\lVert\xi-\xi_n\rVert^2=(1-a)^2+\lVert\xi^{\perp}\rVert^2=2(1-a)\le2(1-a^2)=2\lVert\xi^{\perp}\rVert^2\le2\varepsilon_n/\delta\to0 .\tag{1.1}$$

**第 3 步（Toeplitz 核）.** $\xi_n=\mu_n^{-1}R_n\xi_n\in\mathrm{span}\{\chi_j\}$，写 $\xi_n=\sum_jc_je_j$，$c=(c_0,\dots,c_{n-1})\ne0$，则 $\alpha T_nc=\mu_nc$。矩阵 $S_n:=\mu_nI-\alpha T_n$ 是实对称 Toeplitz 矩阵；它半正定，因为 $\mu_n$ 是 $\alpha T_n$ 的最大本征值；它的核一维，因为 $\mu_n$ 单重，核由 $c$ 张成。所以 $S_n$ 是 $n\times n$、秩 $n-1$ 的半正定 Toeplitz 矩阵，由 `CvS25-C1.1`（取其中的 $n$ 为 $n-1$），
$$p_n(w):=\sum_{j=0}^{n-1}c_jw^j\ \text{的零点全在单位圆上}.$$

**第 4 步（$\widehat{\xi_n}$ 的零点）.**
$$\widehat{\xi_n}(z)=\alpha^{-1/2}\sum_jc_j\int_{j\alpha}^{(j+1)\alpha}e^{-izx}dx=\alpha^{-1/2}\,\frac{1-e^{-iz\alpha}}{iz}\,p_n(e^{-iz\alpha}),$$
第一个因子在 $z=0$ 处取极限值 $\alpha\ne0$。它的零点是 $z=2\pi k/\alpha$（$k\in\mathbb Z\setminus\{0\}$），都是实数。$p_n(e^{-iz\alpha})=0$ 推出 $\lvert e^{-iz\alpha}\rvert=e^{\alpha\operatorname{Im}z}=1$，即 $\operatorname{Im}z=0$。所以 $\widehat{\xi_n}$ 的零点全实；$\xi_n\ne0$，故 $\widehat{\xi_n}\not\equiv0$。

**第 5 步（取极限）.** 由 (1.1) 与 (0.1)，$\widehat{\xi_n}\to\widehat\xi$ 在 $\mathbb C$ 上内闭一致收敛；$\xi\ne0$，故 $\widehat\xi\not\equiv0$。由 Hurwitz，$\widehat\xi$ 的零点全实。$\square$

**注.**
1. `CvS25-T3.1` 是定理 1 的特例：$K\ne0$ 时模最大的特征值非零，且是 $\max\operatorname{Sp}K$ 或 $\min\operatorname{Sp}K$。原证明中「模最大」只用来挑出这个特征值。
2. 不用定理 A（`RZ-A`）：Toeplitz 矩阵一般不是型 (5.2)。
3. 与 `route-a/papers/real-zeros-simplicity.md` 的 `RZ-C-KERNEL` 概要的对应：概要用 Riesz 投影得到 $\mu_n$ 单重与 $\xi_n\to\xi$，这里改用 Weyl 不等式与 (1.1)，只用背景事实；概要没有写出的「$\mu_n$ 是 $\alpha T_n$ 的最大本征值」在第 2 步写出。

