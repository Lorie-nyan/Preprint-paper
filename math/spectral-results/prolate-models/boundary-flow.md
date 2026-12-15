# 极限圆端点的边界谱流

固定 $\lambda>0$，本稿保留两端极限圆、分离自伴实现、紧预解式及边界参数谱流的完整证明。逐本征值解析单调性不提供计数余项的一致控制。Green 核段统一采用 $(\tau-\mu)g=-h$，故 $\tau g=\mu g-h$；这是同段恒等式的记号校正。

## CLAIM

> **定理（`S-LCO-SPECTRAL-FLOW` `THM`）.** 记号见 §0：$\tau=-W$ 作用在 $L^2(\lambda,\infty)$ 上，$[u,v]_p=1$ 是 $\tau w=0$ 的实基本解组，$A_{\beta,\alpha}$ 是由两端的实分离边界条件定出的实现。固定 $\beta\in\mathbb R$。
> 1. 每个 $A_{\beta,\alpha}$ 都是自伴算子，预解式是 Hilbert–Schmidt 算子；谱由单重本征值组成，上下都无界。
> 2. 存在实解析的严格增双射 $\Theta:\mathbb R\to\mathbb R$，使 $\mu\in\mathrm{Sp}\,A_{\beta,\alpha}\iff\Theta(\mu)\equiv\alpha+\frac\pi2\pmod\pi$，并且 $\Theta'(\mu)=\lVert\varphi(\cdot,\mu)\rVert^2/\rho(\mu)^2>0$。这里 $\varphi(\cdot,\mu)$ 是满足 $\lambda^+$ 端条件的实解，$\rho(\mu)$ 是它在 $+\infty$ 端的边界值向量的长度。
> 3. 令 $\mu_k(\alpha)=\Theta^{-1}(\alpha+\frac\pi2+k\pi)$，$k\in\mathbb Z$。则 $\mathrm{Sp}\,A_{\beta,\alpha}=\{\mu_k(\alpha)\}_{k\in\mathbb Z}$，$\cdots<\mu_k(\alpha)<\mu_{k+1}(\alpha)<\cdots$；每个 $\mu_k$ 对 $\alpha$ 实解析、严格增，$\frac{d\mu_k}{d\alpha}=\rho^2/\lVert\varphi\rVert^2$（在 $\mu=\mu_k(\alpha)$ 处取值）；并且 $\mu_k(\alpha+\pi)=\mu_{k+1}(\alpha)$。
> 4. 对每个 $\nu\in\mathbb R$，恰有一个 $\alpha\in\mathbb R/\pi\mathbb Z$ 使 $\nu\in\mathrm{Sp}\,A_{\beta,\alpha}$，即 $\alpha\equiv\Theta(\nu)-\frac\pi2$。
>
> 改用 $U(1)$ 参数 $\theta=2\alpha\in\mathbb R/2\pi\mathbb Z$ 并回到 $W=-\tau$，就是 `UNVER-GAMMA-STAR-FLOW` 的 (a)：$W$ 的本征值 $\nu_k(\theta)=-\mu_k(\theta/2)$ 随 $\theta$ 严格减，$\nu_k(\theta+2\pi)=\nu_{k+1}(\theta)$；一圈中恰有一个 $\theta_c=2\Theta(0)-\pi$ 使 $0$ 是本征值。

**辖域**。定理只关于本征值作为边界参数的函数，不涉及计数函数的渐近与 $\Gamma_*$。

## HYP

- **对象。** $W=-\frac d{dx}(\lambda^2-x^2)\frac d{dx}+(2\pi\lambda x)^2$（CM22 式 (1)），在 $\lvert x\rvert>\lambda$ 的偶函数上与 $L^2(\lambda,\infty)$ 典范同构（`CM22-WPRIME-PLUS`）。
- **背景。**
  - 线性常微分方程（系数局部可积）解的存在、唯一与对参数的解析依赖（Picard 迭代），Gronwall 不等式，常数变易；
  - 分部积分（Green 公式）；
  - $2\times2$ 行列式的 Plücker 恒等式；
  - Hilbert–Schmidt 算子是紧算子；对称算子 $A$ 满足 $\mathrm{Ran}(A\mp i)=\mathcal H$ 时自伴；
  - 预解式紧的自伴算子的谱由孤立本征值组成，且 $\sup\mathrm{Sp}=\sup_{f\in D}\langle Af,f\rangle/\lVert f\rVert^2$（下确界同理）；
  - Riemann–Lebesgue 引理。

## DEP

`CM22-WPRIME-PLUS`（偶扇区就是 $L^2(\lambda,\infty)$）。`CM22-L1.1`（$\lambda$ 为 LCNO、$+\infty$ 为 LCO）只作对照，引理 1、2 直接证出所需的部分。

本文是 `UNVER-GAMMA-STAR-FLOW` 的 (a) 的证明，供 `S-CONST-NOT-QUANTIZED` 使用。

---

## 0. 记号

- **算子与 Wronski 括号.** 在 $(\lambda,\infty)$ 上令 $p(x)=x^2-\lambda^2>0$，$Q(x)=-4\pi^2\lambda^2x^2$，$\tau f=-(pf')'+Qf$。于是 $Wf=(pf')'+4\pi^2\lambda^2x^2f=-\tau f$。对 $f,pf'$ 局部绝对连续的函数，记 $[f,g]_p=p\,(fg'-f'g)=f\cdot(pg')-(pf')\cdot g$。
- **最大定义域.** $D_{\max}=\{f\in L^2:\ f,pf'\ \text{局部绝对连续},\ \tau f\in L^2\}$。
- **基本解组.** 取 $\tau w=0$ 的两个实解 $u,v$，$[u,v]_p=1$。由引理 1、2，$u,v\in L^2(\lambda,\infty)$，所以 $u,v\in D_{\max}$。
- **边界坐标.** 对上述函数令 $a_f=[f,v]_p$，$b_f=[f,u]_p$。
- **实现.** 对 $\beta,\alpha\in\mathbb R$ 令
  $$D_{\beta,\alpha}=\{f\in D_{\max}:\ \cos\beta\,a_f(\lambda^+)+\sin\beta\,b_f(\lambda^+)=0,\ \ \cos\alpha\,a_f(\infty)+\sin\alpha\,b_f(\infty)=0\},\qquad A_{\beta,\alpha}=\tau|_{D_{\beta,\alpha}},$$
  其中端点值的存在见引理 4。

$A_{\beta,\alpha+\pi}=A_{\beta,\alpha}$。缺口所说的族就是 $\beta$ 固定、$\alpha$ 跑遍 $\mathbb R/\pi\mathbb Z$ 的族，取 $\theta=2\alpha$。

一端的分离自伴边界条件都是这个形式（注 4.1）。

## 1. 两端都是极限圆

**引理 1（$x=\lambda^+$）.** $\tau w=\mu w$（$\mu\in\mathbb C$）的每个解都满足 $w=O(1+\lvert\log(x-\lambda)\rvert)$（$x\to\lambda^+$），从而在 $\lambda$ 附近平方可积。

*证明.* 取 $\delta\in(0,1]$，在 $(\lambda,\lambda+\delta]$ 上令 $y=pw'$，则 $w'=y/p$，$y'=(Q-\mu)w$；$\lvert Q-\mu\rvert\le c_0$，$p(x)\ge2\lambda(x-\lambda)$。

对常数 $K>0$ 令 $\Phi=\lvert w\rvert+K\lvert y\rvert$。由
$$\lvert w'\rvert\le\frac1p\cdot\frac{K\lvert y\rvert}K\le\frac{\Phi}{K}\cdot\frac1p,\qquad K\lvert y'\rvert\le Kc_0\,\Phi,$$
从 $x_1=\lambda+\delta$ 向左用 Gronwall 不等式，得
$$\Phi(x)\le\Phi(x_1)\exp\Bigl(\int_x^{x_1}\bigl(\tfrac1K\cdot\tfrac1p+Kc_0\bigr)ds\Bigr)\le C\,(x-\lambda)^{-1/(2\lambda K)}.$$
取 $K>1/\lambda$，指数 $\gamma=1/(2\lambda K)<\frac12$。于是 $\lvert w\rvert\le C(x-\lambda)^{-\gamma}$，从而 $\lvert y(x)\rvert\le\lvert y(x_1)\rvert+c_0\int_x^{x_1}\lvert w\rvert\,ds$ 有界，再由 $\lvert w(x)\rvert\le\lvert w(x_1)\rvert+\int_x^{x_1}\lvert y\rvert/p\,ds$ 得 $w=O(1+\lvert\log(x-\lambda)\rvert)$。$\square$

**引理 2（$x=+\infty$）.** $\tau w=\mu w$ 的每个解都满足 $w=O(x^{-1})$（$x\to\infty$），从而在 $\infty$ 附近平方可积。

*证明.* 令 $w=p^{-1/2}g$。方程 $pw''+2xw'+(4\pi^2\lambda^2x^2+\mu)w=0$ 化为
$$g''+(k^2+r)g=0,\qquad k=2\pi\lambda,\qquad r(x)=\frac{4\pi^2\lambda^4+\mu}{x^2-\lambda^2}+\frac{\lambda^2}{(x^2-\lambda^2)^2}.$$
推导：一阶项系数为 $P=2x/p$，去掉一阶项后的系数是 $\frac{4\pi^2\lambda^2x^2+\mu}p-\frac14P^2-\frac12P'$，而 $\frac14P^2+\frac12P'=\frac{x^2}{p^2}-\frac{x^2+\lambda^2}{p^2}=-\frac{\lambda^2}{p^2}$。

取 $X>\lambda+1$，则 $r\in L^1(X,\infty)$。由常数变易，
$$g(x)=c_1\cos kx+c_2\sin kx-\int_X^x\frac{\sin k(x-s)}k\,r(s)g(s)\,ds,$$
所以 $\lvert g(x)\rvert\le C+k^{-1}\int_X^x\lvert r\rvert\lvert g\rvert\,ds$。由 Gronwall 不等式，$\lvert g\rvert\le C\exp(k^{-1}\lVert r\rVert_{L^1})$ 有界，于是 $w=p^{-1/2}g=O(x^{-1})$。$\square$

两个引理合起来：对每个 $\mu$，$\tau w=\mu w$ 的一切解都在 $L^2(\lambda,\infty)$ 中（在紧子区间上解连续）。这与 `CM22-L1.1` 的分类一致：$\lambda$ 为 LCNO（解有界或只有对数增长），$+\infty$ 为 LCO（$g$ 振荡）。

## 2. 正则化坐标

**引理 3.** 设 $\mu\in\mathbb C$。
1. 若 $\tau f=\mu f$，则 $f=a_fu-b_fv$，$pf'=a_f\,pu'-b_f\,pv'$，并且
$$a_f'=\mu\,(uv\,a_f-v^2\,b_f),\qquad b_f'=\mu\,(u^2\,a_f-uv\,b_f).\tag{2.1}$$
2. 反之，(2.1) 的每个解 $(a,b)$ 都给出 $\tau f=\mu f$ 的解 $f=au-bv$，且 $a_f=a$，$b_f=b$。
3. (2.1) 的系数属于 $L^1(\lambda,\infty)$。所以对每个 $(a_0,b_0)\in\mathbb C^2$，存在唯一的解 $f$ 使 $(a_f,b_f)\to(a_0,b_0)$（$x\to\lambda^+$）；在 $+\infty$ 端给定极限也一样。$(a_f,b_f)$ 在两端都有极限，作为 $\mu$ 的函数是整函数，且对 $x\in(\lambda,\infty)$ 一致。

*证明.*
- **第 1 款.** 由 $[u,v]_p=1$ 与 Plücker 恒等式，逐点有 $f=a_fu-b_fv$ 与 $pf'=a_fpu'-b_fpv'$（这是二维中按基 $(u,pu')$、$(v,pv')$ 展开 $(f,pf')$ 的 Cramer 公式）。又
  $$a_f'=\frac d{dx}\bigl(f\cdot pv'-pf'\cdot v\bigr)=f(pv')'-(pf')'v=fQv-(Q-\mu)fv=\mu fv,$$
  同理 $b_f'=\mu fu$；代入 $f=a_fu-b_fv$ 即得 (2.1)。
- **第 2 款.** 令 $f=au-bv$。由 (2.1)，$a'u-b'v=\mu f(vu-uv)=0$，所以 $f'=au'-bv'$。再求导：
  $$(pf')'=a'pu'-b'pv'+aQu-bQv=\mu f\,(v\,pu'-u\,pv')+Qf=-\mu f+Qf,$$
  即 $\tau f=\mu f$。$a_f=a$、$b_f=b$ 直接验证。
- **第 3 款.** 由引理 1、2，$u,v\in L^2$，故 $uv,u^2,v^2\in L^1$。积分方程 $Y(x)=Y_0+\mu\int_\lambda^xB(s)Y(s)\,ds$（$\lVert B\rVert\in L^1$）的 Picard 级数第 $n$ 项不超过 $\lvert Y_0\rvert(\lvert\mu\rvert\lVert B\rVert_{L^1})^n/n!$，在 $\mu$ 的紧集上一致收敛。所以解唯一，有界，对 $\mu$ 是整函数，并且 $x\to\infty$ 的极限存在。从 $+\infty$ 端出发同理。$\square$

由第 1 款，$f$ 在两端的「边界值」$(a_f,b_f)$ 是有限的二维向量。特别地，$(a_f,b_f)$ 在某一端的极限为零的解恒为零（第 3 款的唯一性）。

## 3. 自伴实现

**引理 4（Green 公式与端点值）.** 对 $f,g\in D_{\max}$，极限 $[f,g]_p(\lambda^+)$、$[f,g]_p(\infty)$ 存在，并且
$$\langle\tau f,g\rangle-\langle f,\tau g\rangle=[f,\bar g]_p(\infty)-[f,\bar g]_p(\lambda^+).$$
特别地，$a_f$、$b_f$ 在两端有极限，且在两端都有 $[f,g]_p=b_fa_g-a_fb_g$。

*证明.* 分部积分得 $\int_c^d(\tau f\,\bar g-f\,\overline{\tau g})\,dx=[f,\bar g]_p\big|_c^d$，左边的被积函数可积，所以两端极限存在。取 $g=v$、$g=u$ 即得 $a_f$、$b_f$ 的极限。Plücker 恒等式 $[f,g]_p[u,v]_p=[f,u]_p[g,v]_p-[f,v]_p[g,u]_p$ 逐点成立，取极限即得最后一式。$\square$

**注 4.1.** 在端点 $e$ 处，分离的边界条件若使边界形式消失，即对条件所定的直线 $\ell\subset\mathbb C^2$ 中的一切 $(a,b)$ 有 $b\bar a-a\bar b=0$，则 $b\bar a$ 是实数，$\ell$ 由一个实向量张成。所以分离的自伴边界条件恰是 $\cos\alpha\,a_f(e)+\sin\alpha\,b_f(e)=0$，$\alpha\in\mathbb R/\pi\mathbb Z$。

**命题 5.** $A_{\beta,\alpha}$ 自伴；对 $\mu\notin\mathbb R$，$(A_{\beta,\alpha}-\mu)^{-1}$ 是 Hilbert–Schmidt 算子；本征值都是单重的；谱上下都无界。

*证明.*
- **对称.** $f,g\in D_{\beta,\alpha}$ 时，$\bar g$ 满足同样的实边界条件（$u,v,p$ 是实的）。在每一端，$(a_f,b_f)$ 与 $(a_{\bar g},b_{\bar g})$ 落在同一条直线上，所以 $b_fa_{\bar g}-a_fb_{\bar g}=0$。由引理 4，$\langle\tau f,g\rangle=\langle f,\tau g\rangle$。
- **预解式.** 设 $\mu\notin\mathbb R$。令 $\varphi$、$\psi$ 是 $\tau w=\mu w$ 的解，端点边界值分别为 $(a,b)(\lambda^+)=(\sin\beta,-\cos\beta)$ 与 $(a,b)(\infty)=(\sin\alpha,-\cos\alpha)$（引理 3）。它们都在 $L^2$ 中（引理 1、2），并分别满足 $\lambda^+$ 端与 $\infty$ 端的条件。

  $\mathcal W=[\varphi,\psi]_p$ 是常数。若 $\mathcal W=0$，则 $\varphi\propto\psi$ 属于 $D_{\beta,\alpha}$，是非实本征值 $\mu$ 的本征函数，与对称性矛盾。所以 $\mathcal W\ne0$。

  对 $h\in L^2$ 令
  $$g(x)=c(x)\varphi(x)+d(x)\psi(x),\qquad c(x)=\frac1{\mathcal W}\int_x^\infty\psi h,\quad d(x)=\frac1{\mathcal W}\int_\lambda^x\varphi h .$$
  由 $c'\varphi+d'\psi=0$ 得 $g'=c\varphi'+d\psi'$；再由 $(p\varphi')'=(Q-\mu)\varphi$ 与 $c'p\varphi'+d'p\psi'=\mathcal W^{-1}h\,[\varphi,\psi]_p=h$ 得 $(pg')'=h+(Q-\mu)g$，即 $(\tau-\mu)g=-h$。核 $G(x,y)=\mathcal W^{-1}\varphi(\min)\psi(\max)$ 满足 $\iint\lvert G\rvert^2\le2\lvert\mathcal W\rvert^{-2}\lVert\varphi\rVert^2\lVert\psi\rVert^2$，所以 $h\mapsto g$ 是 Hilbert–Schmidt 算子；$g\in L^2$，$\tau g=\mu g-h\in L^2$，$g\in D_{\max}$。

  边界值：$(a_g,b_g)(x)=c(x)(a_\varphi,b_\varphi)(x)+d(x)(a_\psi,b_\psi)(x)$。$x\to\lambda^+$ 时 $d\to0$，$(a_\psi,b_\psi)$ 有界，所以 $(a_g,b_g)(\lambda^+)=c(\lambda)(\sin\beta,-\cos\beta)$，满足 $\lambda^+$ 端条件；$\infty$ 端同理。

  所以 $g\in D_{\beta,\alpha}$，$(A_{\beta,\alpha}-\mu)(-g)=h$，$A_{\beta,\alpha}-\mu$ 是满射。取 $\mu=\pm i$，由背景判据，$A_{\beta,\alpha}$ 自伴，$(A_{\beta,\alpha}-\mu)^{-1}=(h\mapsto-g)$ 是 Hilbert–Schmidt 算子，从而谱由孤立本征值组成。
- **单重.** 本征函数满足 $\lambda^+$ 端条件。由引理 3 第 3 款，这样的解构成一维空间。
- **无界.** $C_c^\infty(\lambda,\infty)\subset D_{\beta,\alpha}$（边界值为零），并且 $\langle\tau f,f\rangle=\int p\lvert f'\rvert^2+\int Q\lvert f\rvert^2$。
  - 向上：取 $\chi\in C_c^\infty(\lambda+1,\lambda+2)$ 非零，$f_n=\chi\sin nx$。由 Riemann–Lebesgue 引理，$\lVert f_n\rVert^2\to\frac12\lVert\chi\rVert^2$，而 $\int p\lvert f_n'\rvert^2\ge n^2\int p\chi^2\cos^2nx-2n\int p\lvert\chi\chi'\rvert\to\infty$。
  - 向下：取 $\ell=1/\lambda$ 与 $\chi_0\in C_c^\infty(0,\ell)$，$\lVert\chi_0\rVert=1$，$\lVert\chi_0'\rVert^2<2\pi^2\lambda^2$（可取，因为该比值在 $C_c^\infty(0,\ell)$ 上的下确界是 $\pi^2/\ell^2=\pi^2\lambda^2$）。令 $f_X(x)=\chi_0(x-X)$，则
  $$\langle\tau f_X,f_X\rangle\le(X+\ell)^2\cdot2\pi^2\lambda^2-4\pi^2\lambda^2X^2\to-\infty .$$

  由背景中的 Rayleigh 商刻画，谱上下都无界。$\square$

## 4. 相位函数

固定 $\beta$。对实的 $\mu$，令 $\varphi(\cdot,\mu)$ 是 $\tau w=\mu w$ 的实解，满足 $(a_\varphi,b_\varphi)(\lambda^+)=(\sin\beta,-\cos\beta)$（与 $\mu$ 无关）。令
$$a_\varphi(\infty,\mu)+i\,b_\varphi(\infty,\mu)=\rho(\mu)e^{i\Theta(\mu)},\qquad\rho>0 .$$
$\rho\ne0$，因为边界值在 $\infty$ 端为零的解恒为零。$a_\varphi(\infty,\cdot)$、$b_\varphi(\infty,\cdot)$ 是实值整函数（引理 3），所以可取 $\Theta$ 为实解析的连续支。

**命题 6（特征条件）.** $\mu\in\mathrm{Sp}\,A_{\beta,\alpha}\iff\cos\alpha\,a_\varphi(\infty,\mu)+\sin\alpha\,b_\varphi(\infty,\mu)=0\iff\Theta(\mu)\equiv\alpha+\frac\pi2\pmod\pi$。

*证明.* $D_{\beta,\alpha}$ 中的本征函数满足 $\lambda^+$ 端条件，所以与 $\varphi(\cdot,\mu)$ 成比例。反之，$\varphi\in D_{\max}$ 恒成立（引理 1、2）。所以 $\mu$ 是本征值，当且仅当 $\varphi$ 满足 $\infty$ 端条件，即 $\rho\cos(\Theta-\alpha)=0$。$\square$

**命题 7（相位的导数）.** $\Theta'(\mu)=\lVert\varphi(\cdot,\mu)\rVert^2/\rho(\mu)^2>0$。

*证明.* 记 $\dot\varphi=\partial_\mu\varphi$。由引理 3 第 3 款，$(a_\varphi,b_\varphi)$ 对 $\mu$ 解析，且对 $x$ 一致，所以 $\partial_\mu$ 与端点极限可交换：$a_{\dot\varphi}=\partial_\mu a_\varphi$（$v$ 与 $\mu$ 无关），$b_{\dot\varphi}=\partial_\mu b_\varphi$。又 $\lambda^+$ 端的边界值与 $\mu$ 无关，所以 $(a_{\dot\varphi},b_{\dot\varphi})(\lambda^+)=0$。

对 $-(p\varphi')'+Q\varphi=\mu\varphi$ 求 $\mu$ 导数，得 $-(p\dot\varphi')'+Q\dot\varphi=\mu\dot\varphi+\varphi$，于是
$$\frac d{dx}[\varphi,\dot\varphi]_p=\varphi(p\dot\varphi')'-(p\varphi')'\dot\varphi=\varphi\bigl((Q-\mu)\dot\varphi-\varphi\bigr)-(Q-\mu)\varphi\dot\varphi=-\varphi^2 .$$
由引理 4 的 Plücker 形式，$[\varphi,\dot\varphi]_p=b_\varphi a_{\dot\varphi}-a_\varphi b_{\dot\varphi}$。在 $\lambda^+$ 端它趋于 $0$。积分得
$$\bigl(b_\varphi a_{\dot\varphi}-a_\varphi b_{\dot\varphi}\bigr)(\infty)=-\int_\lambda^\infty\varphi^2\,dx=-\lVert\varphi\rVert^2 .$$
而 $\Theta'=(a_\varphi\partial_\mu b_\varphi-b_\varphi\partial_\mu a_\varphi)/(a_\varphi^2+b_\varphi^2)$（在 $\infty$ 端取值），即 $\lVert\varphi\rVert^2/\rho^2$。$\square$

**命题 8.** $\Theta:\mathbb R\to\mathbb R$ 是实解析的严格增双射。

*证明.* 严格增由命题 7 得出。若 $\Theta$ 有上界 $K$，取定 $\alpha$。由命题 6，大于 $\mu_1$ 的本征值 $\mu$ 满足 $\Theta(\mu)\in(\Theta(\mu_1),K)\cap(\alpha+\frac\pi2+\pi\mathbb Z)$，后者是有限集；而 $\Theta$ 严格增，每个值至多取一次。所以大于 $\mu_1$ 的本征值只有有限个，与命题 5 的「上无界」矛盾。下界同理。$\square$

## 5. 定理的证明与计数的核对

**定理的证明.** 定理第 1 款就是命题 5；第 2 款是命题 6、7、8。

第 3 款：由命题 6、8，$\mathrm{Sp}\,A_{\beta,\alpha}=\{\Theta^{-1}(\alpha+\frac\pi2+k\pi)\}_{k\in\mathbb Z}$，按 $k$ 严格递增。$\mu_k=\Theta^{-1}(\alpha+\frac\pi2+k\pi)$ 是实解析、严格增函数的反函数在平移变量处的取值，所以 $\mu_k$ 对 $\alpha$ 实解析、严格增，$\frac{d\mu_k}{d\alpha}=1/\Theta'(\mu_k)=\rho^2/\lVert\varphi\rVert^2$。$\mu_k(\alpha+\pi)=\Theta^{-1}(\alpha+\frac\pi2+(k+1)\pi)=\mu_{k+1}(\alpha)$。

第 4 款：$\nu\in\mathrm{Sp}\,A_{\beta,\alpha}\iff\alpha\equiv\Theta(\nu)-\frac\pi2\pmod\pi$。$\square$

$\frac{d\mu_k}{d\alpha}=\rho^2/\lVert\varphi\rVert^2$ 是缺口「如何结清」一栏所要的 Hellmann–Feynman 型公式。它也可以写成本征函数在边界上的数据除以本征函数的范数平方：把 $\varphi$ 按 $\lVert\varphi\rVert=1$ 归一，就是 $\frac{d\mu_k}{d\alpha}=\rho^2$。

**计数的核对.** 记 $A_\theta=A_{\beta,\theta/2}$（作为 $W$ 的实现，本征值取负号），$N_\theta(t)=\#\{\nu\in\mathrm{Sp}\,A_\theta:-t\le\nu<0\}$。由定理，$W$ 的本征值随 $\theta$ 严格减。对固定的 $t>0$，在 $(\theta_c,\theta_c+2\pi)$ 上：
- $N_\theta(t)$ 只在某个本征值经过 $-t$ 时变化。由第 4 款，这样的 $\theta$ 恰有一个，记 $\theta_t$；越过 $\theta_t$ 后该本征值离开 $[-t,0)$，$N_\theta(t)$ 减 $1$。
- 在 $\theta_c$ 处，一个本征值由正变负，对一切 $t>0$ 同时进入 $[-t,0)$，$N_\theta(t)$ 加 $1$。
- 转一整圈，两者相抵，与 $A_{\theta+2\pi}=A_\theta$ 一致。

这正是 `S-CONST-NOT-QUANTIZED` 的 concl 所用的计数行为：「对每个 $t$，$N_{A_\theta}(t)$ 只在本征值穿过 $-t$ 时变化，且方向一致；在 $\theta_c$ 处 $N_{A_\theta}(t)$ 对一切大的 $t$ 同时跳 $1$」。

## 6. 缺口的 (b) 为什么不随之结清

(b) 要求两件事：
- $\Gamma_*(A_\theta)$ 存在。$\Gamma_*$ 是 $N_{A_\theta}(t)-A_\infty(t)$ 的 Cesàro 极限，它的存在是带余项控制的两项 Weyl 律，与 `UNVER-REACHABLE-WEYL-REMAINDER` 同类。
- $\Gamma_*(A_\theta)$ 在 $(\theta_c,\theta_c+2\pi)$ 上连续。由上节，$\Gamma_*(A_{\theta'})-\Gamma_*(A_\theta)$（$\theta<\theta'$）是 $-1$ 乘以集合 $\{t:\theta<\theta_t\le\theta'\}$ 的 Cesàro 密度（存在时）。连续性要求这一密度随 $\theta'\to\theta$ 趋于 $0$，即本征值随 $\theta$ 移动的量在 Cesàro 意义下一致可控。本文的 $\frac{d\mu_k}{d\alpha}=\rho^2/\lVert\varphi\rVert^2$ 给出逐个本征值的速度，没有给出对 $k$ 一致的控制。

所以 `UNVER-GAMMA-STAR-FLOW` 改为只承载 (b)，仍是 `OPEN`；`S-CONST-NOT-QUANTIZED` 仍是 `THM-COND`，前提换成本定理与缺口的 (b)。
