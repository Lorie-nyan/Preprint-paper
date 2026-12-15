# Gamma 竖线估计与阿基米德 Jacobi 系数

保留实际消费者所需的完整假设与推导，稳定标识 C-GAMMA-VERTICAL-BOUND、C-ARCH-JACOBI 不变。所据旧稿与原审核见全仓迁移表；旧发布指令不作为当前规则。紧集步骤只需 digamma 的上界；本次去掉原句对其正下界的不必要断言，Gamma 的正下界仍由无零点性给出。

## CLAIM

> **引理 1（`C-GAMMA-VERTICAL-BOUND` `THM`）.** 设 $K\subset(0,\infty)$ 为紧区间。存在只依赖 $K$ 的常数 $C_K$，使对 $x\in K$、$y\in\mathbb R$：
> 1. $\lvert\operatorname{Re}\psi(x+iy)\rvert\le C_K\log(2+\lvert y\rvert)$；
> 2. $C_K^{-1}\le\lvert\Gamma(x+iy)\rvert\,(1+\lvert y\rvert)^{\frac12-x}e^{\pi\lvert y\rvert/2}\le C_K$。
>
> 于是对有限素数集 $\mathcal P$ 与紧区间 $J\subset(0,\infty)$，$w_\sigma(t)=\lvert\pi^{-(\sigma+it)/2}\Gamma(\frac{\sigma+it}2)\prod_{p\in\mathcal P}(1-p^{-\sigma-it})^{-1}\rvert^2$ 满足：
> - $w_\sigma(t)\asymp_{J,\mathcal P}(1+\lvert t\rvert)^{\sigma-1}e^{-\pi\lvert t\rvert/2}$；
> - $\lvert\partial_\sigma\log w_\sigma(t)\rvert\le C_{J,\mathcal P}\log(2+\lvert t\rvert)$，对 $\sigma\in J$、$t\in\mathbb R$ 一致成立。

## HYP

- `CLASSIC-DigammaSeriesBinet` (a)：级数、$\overline{\psi(z)}=\psi(\bar z)$。
- `CLASSIC-DigammaSeriesBinet` (c)：对 $\lvert\arg z\rvert\le\pi-\delta$、$\lvert z\rvert\ge1$ 一致地有 $\psi(z)=\log z-\frac1{2z}+O(\lvert z\rvert^{-2})$。
- `CLASSIC-MeixnerPollaczek`（§2；清单条目写全陈述）。
- 背景：$\Gamma$ 在右半平面解析且无零点；连续函数在紧集上有界。

## DEP

`C-WEIL-VARIATION`、`C-GRAM-DERIVATIVE`（引理 1 的使用者）、`C-ARCH-JACOBI`（§2）。脚本 `route-c/legacy/attempts/variation/classical-inputs--check.py`，输出 `route-c/legacy/attempts/variation/classical-inputs--check.out.txt`。

---

## 1. 引理 1 的证明

记 $z=x+iy$，$x\in K$。

- **$\lvert y\rvert\le1$ 的部分.** $K\times[-1,1]$ 是紧集，$\Gamma$ 在其上解析且无零点，所以 $\lvert\Gamma\rvert$ 有正的上下界，$\lvert\psi\rvert$ 有有限上界。两条估计在这里成立。
- **(1)，$\lvert y\rvert\ge1$.** 此时 $\lvert z\rvert\ge1$，$\lvert\arg z\rvert<\frac\pi2$。用 (c)（$\delta=\frac\pi2$）：$\operatorname{Re}\psi(z)=\log\lvert z\rvert+O_K(\lvert z\rvert^{-1})$，而 $\log\lvert z\rvert\le\log(\lvert y\rvert+\max K)$。
- **(2)，$y\ge1$.** $\log\lvert\Gamma(x+iy)\rvert=\operatorname{Re}\log\Gamma(x+iy)$，所以
  $$\partial_y\log\lvert\Gamma(x+iy)\rvert=\operatorname{Re}\bigl(i\psi(x+iy)\bigr)=-\operatorname{Im}\psi(x+iy).$$
  由 (c)，$\operatorname{Im}\psi(z)=\arg z-\operatorname{Im}\frac1{2z}+O(\lvert z\rvert^{-2})$。又 $\arg z=\frac\pi2-\arctan\frac xy=\frac\pi2-\frac xy+O_K(y^{-3})$，$-\operatorname{Im}\frac1{2z}=\frac y{2\lvert z\rvert^2}=\frac1{2y}+O_K(y^{-3})$。所以
  $$\partial_y\log\lvert\Gamma(x+iy)\rvert=-\frac\pi2+\frac{x-\frac12}y+O_K(y^{-2}).$$
  从 $1$ 积分到 $y$：
  $$\log\lvert\Gamma(x+iy)\rvert=\log\lvert\Gamma(x+i)\rvert-\frac\pi2(y-1)+\bigl(x-\tfrac12\bigr)\log y+O_K(1),$$
  其中 $O_K(1)$ 是 $O_K(y^{-2})$ 的积分，一致有界。$\log\lvert\Gamma(x+i)\rvert$ 对 $x\in K$ 连续，所以 (2) 在 $y\ge1$ 上成立。
- **(2)，$y\le-1$.** 由 (a) 的 $\overline{\psi(z)}=\psi(\bar z)$，沿 $[1,z]$ 积分得 $\overline{\log\Gamma(z)}=\log\Gamma(\bar z)$，故 $\lvert\Gamma(x-iy)\rvert=\lvert\Gamma(x+iy)\rvert$。
- **$w_\sigma$ 的两条.**
  - 取 $x=\sigma/2$、$y=t/2$、$K=\frac12J$。$\lvert\pi^{-(\sigma+it)/2}\rvert^2=\pi^{-\sigma}$。对 $\sigma\in J$，有限 Euler 因子 $\lvert1-p^{-\sigma-it}\rvert^{-2}$ 夹在 $(1+p^{-\sigma})^{-2}$ 与 $(1-p^{-\sigma})^{-2}$ 之间。这给出 $w_\sigma\asymp(1+\lvert t\rvert)^{\sigma-1}e^{-\pi\lvert t\rvert/2}$。
  - $\partial_\sigma\log w_\sigma=\operatorname{Re}\psi(\frac{\sigma+it}2)-\log\pi+2\sum_{p\in\mathcal P}\operatorname{Re}\frac{-\log p\;p^{-\sigma-it}}{1-p^{-\sigma-it}}$。其中有限和对 $\sigma\in J$ 一致有界，第一项由 (1) 控制。$\square$

**用途.** 引理 1 给出 `route-c/legacy/attempts/variation/weight-variation.md` §1 所写的支配函数：所有多项式矩有限，并且 $\partial_\sigma$ 可以在积分号下进行，被积函数受 $C(1+\lvert t\rvert)^{C}e^{-\pi\lvert t\rvert/2}$ 支配。`C-WEIL-VARIATION` 与 `C-GRAM-DERIVATIVE` 只用这一点。台账行 `Q-C-GAMMA-DECAY` 不再承重。

## 2. Meixner–Pollaczek 与 `C-ARCH-JACOBI`

**入单的陈述（`CLASSIC-MeixnerPollaczek`）.** 设 $\lambda>0$，$P_n^{(\lambda)}(x;\frac\pi2)$ 是由下式定义的多项式：
$$(n+1)P_{n+1}^{(\lambda)}-2xP_n^{(\lambda)}+(n+2\lambda-1)P_{n-1}^{(\lambda)}=0,\qquad P_{-1}^{(\lambda)}=0,\ P_0^{(\lambda)}=1 .$$
则 $P_n^{(\lambda)}$ 的次数为 $n$，首项系数为 $2^n/n!$，并且
$$\frac1{2\pi}\int_{-\infty}^\infty\lvert\Gamma(\lambda+ix)\rvert^2P_m^{(\lambda)}(x;\tfrac\pi2)P_n^{(\lambda)}(x;\tfrac\pi2)\,dx=\frac{\Gamma(n+2\lambda)}{2^{2\lambda}\,n!}\,\delta_{mn}.$$
证明写在清单条目内：Laguerre 函数 $t^\lambda e^{-t/2}L_n^{(2\lambda-1)}(t)$ 的 Mellin 变换是 $2^{\lambda+ix}\Gamma(\lambda+ix)$ 乘一个 $n$ 次多项式，由 Mellin–Plancherel 与 Laguerre 正交关系（Szegő 第 V 章 §5.1）得到正交性与范数，再由首一正交多项式的三项递推认出所写的递推（复核意见 P8R22-03）。一般 $\phi$ 的公式见 Koekoek–Lesky–Swarttouw 的专著 §9.7 与 DLMF §18.19、§18.22，只作查找线索。这里的 $\lambda$ 是 Meixner–Pollaczek 参数，记作 $\lambda_{\rm MP}$，不是截断参数。

**由入单的陈述推出 Jacobi 系数.** 权为 $\frac1{2\pi}\lvert\Gamma(\lambda_{\rm MP}+ix)\rvert^2$，递推即 $xP_n=\frac{n+1}2P_{n+1}+\frac{n+2\lambda_{\rm MP}-1}2P_{n-1}$，对角项为零。

记 $h_n=\Gamma(n+2\lambda_{\rm MP})/(2^{2\lambda_{\rm MP}}n!)$。正交归一多项式 $p_n=P_n/\sqrt{h_n}$ 满足 $xp_n=a_n^{(x)}p_{n+1}+a_{n-1}^{(x)}p_{n-1}$，其中
$$a_n^{(x)}=\frac{n+1}2\sqrt{\frac{h_{n+1}}{h_n}}=\frac{n+1}2\sqrt{\frac{n+2\lambda_{\rm MP}}{n+1}}=\frac12\sqrt{(n+1)(n+2\lambda_{\rm MP})} .$$

对 $\mathcal P=\varnothing$，$w_\sigma(t)=\pi^{-\sigma}\lvert\Gamma(\frac\sigma2+\frac{it}2)\rvert^2$。取 $\lambda_{\rm MP}=\sigma/2$、$t=2x$：
- 权的常数因子不改变正交归一的递推系数；
- 变量放大 $2$ 倍使 $a_n$ 放大 $2$ 倍。

于是 $a_n^{(t)}=\sqrt{(n+1)(n+\sigma)}$，即 `C-ARCH-JACOBI` 的 $a_n^2=(n+1)(n+\sigma)$；再由 $\partial_\sigma\log a_n=\frac1{2(n+\sigma)}$ 得其第二式。这一步只用入单的陈述与初等代数，台账行 `Q-C-MP-SCALING` 不再承重。

