# Prolate 符号的面积与相积分

本稿保存显式积分的完整证明。整理时按“偶扇区取完整面积一半”统一其首项系数为 $\sqrt t/(2\pi)$，并显式限制椭圆公式的参数范围；原浮点数不作为承重证据。相积分的渐近不等于真实谱计数渐近；原数值拟合不在这里升级为谱定理。



## 面积与端点对数项

### 0. 记号

$\lambda>0$，$A=2\pi\lambda^2$，并设 $A^2>\frac12$（例如 $\lambda\ge1$）。在 $y>0$ 上令
$$h_\gamma=A^2\cosh^2y-\tfrac12,\qquad c(y)=\tfrac14\coth^2y,\qquad r(y)=\tfrac14\bigl(\coth^2y-y^{-2}\bigr)\in[\tfrac16,\tfrac14),$$
并记
$$h_{\rm full}=h_\gamma+c=A^2\cosh^2y+\tfrac14(\coth^2y-2),\qquad h_{\rm Langer}=h_{\rm full}-\tfrac1{4y^2}=h_\gamma+r,\qquad h_{\rm princ}=A^2\cosh^2y .$$
相积分为
$$N_\bullet(t)=\frac1\pi\int_0^\infty\bigl[\sqrt{t+h_\bullet(y)}-\sqrt{h_\bullet(y)}\bigr]dy .$$
其中 $h_{\rm full}=-Q$ 是 Connes 幻灯片 40 的 Liouville 势（`S-THIRD-TERM-LANGER-NUM` 的 hyp）。

符号 $w(x,\xi)=4\pi^2[(\lambda^2-x^2)\xi^2+\lambda^2x^2]-\frac12$，即 `S-AREA-CLOSED` 的 $-u^2+av+\gamma$（$u=2\pi x\xi$，$v=\pi(x^2+\xi^2)$，$a=4\pi\lambda^2$，$\gamma=-\frac12$）。令 $A_{\rm even}(t)=\frac12\,\mathrm{meas}\{(x,\xi):-t\le w<0\}$，`S-AREA-CLOSED` 给出它的闭式与常数 $\Gamma_{\rm area}=\frac a\pi[E(k^2)-(1-k^2)K(k^2)]$，$k^2=2/a^2$。

### CLAIM

> **命题 1（`S-PHASE-INTEGRAL-LOG` `THM`）.** 设 $A^2>\frac12$，$t\ge\frac12$。则 $A_{\rm even}(t)=N_\gamma(t)+\frac12\Gamma_{\rm area}$；其中 $\Gamma_{\rm area}=\mathrm{meas}\{(x,\xi):\lvert x\rvert<\lambda,\ w<0\}$，即中央区的面积。

> **定理 2（`S-PHASE-INTEGRAL-LOG`）.** 设 $A^2>\frac12$。$t\to\infty$ 时
> $$N_{\rm full}(t)-A_{\rm even}(t)=-\frac{\log t}{4\pi}+c(\lambda)+o(1),\qquad c(\lambda)=-\frac1\pi\Bigl(\frac12+L(\lambda)\Bigr)-\frac12\Gamma_{\rm area}(\lambda),$$
> $$L(\lambda)=\lim_{\delta\to0}\Bigl(\int_\delta^\infty\bigl[\sqrt{h_{\rm full}}-\sqrt{h_\gamma}\bigr]dy+\tfrac12\log\delta\Bigr).$$
> 对数项系数 $-\frac1{4\pi}$ 与 $\lambda$ 无关，整个来自 $c(y)$ 在 $y=0$ 处的 $\frac1{4y^2}$。数值：$c(\sqrt2)=0.392629173$，$c(1)=0.271626735$，$c(2)=0.508106688$；$\frac\pi8-c(\sqrt2)=6.99\times10^{-5}$。

> **推论 3（`S-PHASE-INTEGRAL-LOG`）.** $N_{\rm Langer}(t)-A_{\rm even}(t)\to c_L(\lambda)=-\frac1\pi\int_0^\infty\bigl[\sqrt{h_\gamma+r}-\sqrt{h_\gamma}\bigr]dy-\frac12\Gamma_{\rm area}<0$，没有对数项。数值：$c_L(\sqrt2)=-0.013646042$，$c_L(1)=-0.027329456$，$c_L(2)=-0.006820697$。同理 $N_{\rm princ}(t)-A_{\rm even}(t)\to-\frac1\pi\int_0^\infty[\sqrt{h_\gamma+\frac12}-\sqrt{h_\gamma}]dy-\frac12\Gamma_{\rm area}$，它恰等于 $-\Gamma_{\rm area}$（§8 命题 5 (2)）。

**辖域**。三条都关于显式积分，不涉及算子的真谱。真谱是否跟随 Langer 积分，是 `S-THIRD-TERM-LANGER-NUM` 的 (c)，仍是 `NUM`（§5）。

### HYP

- `S-AREA-CLOSED` `THM`：$A_{\rm even}$ 的闭式（只用于数值比较；命题 1 直接从 $A_{\rm even}$ 的定义出发）。
- `CCM24-ALG-N` `THM`：符号 $w$ 的 $\lambda$ 归一化，与 Liouville 势中的 $A=2\pi\lambda^2$ 是同一个 $\lambda$。
- §5 的数值另用：`S-HERMITE-DEFICIENCY` `THM` 的链系数（引理 4 即此，这里另用阶梯算子验证）；`S-TRUNC-EXACT` `THM` 的截断亏损首项；`S-FINITESECTION-FLOW` `NUM` 的读法（截断长度起延拓相位的作用），只用于解释数据。
- 背景：初等积分、控制收敛、$\int_0^{\pi/2}\frac{\cos^2\varphi\,d\varphi}{\sqrt{1-k^2\sin^2\varphi}}=\frac{E(k^2)-(1-k^2)K(k^2)}{k^2}$（$K$、$E$ 的定义相减即得）。

### DEP

`S-THIRD-TERM-LANGER-NUM`（(a)(b) 由本文取代或校正，(c) 由 §5 复算）、`CM22-T51-LOGTERM`（转录不变）、`S-AREA-CLOSED`；§5 另用 `S-HERMITE-DEFICIENCY`、`S-TRUNC-EXACT`、`S-FINITESECTION-FLOW`。脚本：`shared/legacy/attempts/phase-integral-log--run.py`（(a)(b) 与常数）、`shared/legacy/attempts/phase-integral-log--sturm.py`（(c)），输出分别在 `shared/legacy/attempts/phase-integral-log--run.out.txt` 与 `shared/legacy/attempts/phase-integral-log--sturm.out.txt`。

---

### 1. 命题 1 的证明

$t\ge\frac12$ 时，把区域 $\{-t\le w<0\}$ 按 $x$ 分成三块。

- **$x>\lambda$。** 这里 $\lambda^2-x^2<0$。令 $p=2\pi\xi$，$q(x)=4\pi^2\lambda^2x^2-\frac12$，则 $w=-(x^2-\lambda^2)p^2+q$，而 $q(x)\ge4\pi^2\lambda^4-\frac12=A^2-\frac12>0$。于是 $-t\le w<0$ 等价于 $\sqrt{q/(x^2-\lambda^2)}<\lvert p\rvert\le\sqrt{(q+t)/(x^2-\lambda^2)}$。$d\xi=dp/(2\pi)$，两个符号合起来，这一块的测度是
  $$\frac1\pi\int_\lambda^\infty\frac{\sqrt{q+t}-\sqrt q}{\sqrt{x^2-\lambda^2}}\,dx=\frac1\pi\int_0^\infty\bigl[\sqrt{t+h_\gamma}-\sqrt{h_\gamma}\bigr]dy=N_\gamma(t),$$
  其中代换 $x=\lambda\cosh y$ 给出 $dx/\sqrt{x^2-\lambda^2}=dy$，以及 $q=A^2\cosh^2y-\frac12=h_\gamma$。
- **$x<-\lambda$。** 由对称，测度也是 $N_\gamma(t)$。
- **$\lvert x\rvert<\lambda$。** 这里 $w\ge-\frac12\ge-t$，所以这一块就是 $\{\lvert x\rvert<\lambda,\ w<0\}$，与 $t$ 无关。在其中，$w<0$ 等价于 $\lvert x\rvert<x_0:=\frac1{2\sqrt2\,\pi\lambda}$ 且 $4\pi^2(\lambda^2-x^2)\xi^2<\frac12-4\pi^2\lambda^2x^2$。条件 $A^2>\frac12$ 保证 $x_0<\lambda$。

  这一块的测度是 $\frac1\pi\int_{-x_0}^{x_0}\sqrt{\frac{1/2-4\pi^2\lambda^2x^2}{\lambda^2-x^2}}\,dx$。令 $x=x_0\sin\varphi$，并注意 $\frac{x_0^2}{\lambda^2}=\frac1{8\pi^2\lambda^4}=\frac2{a^2}=k^2$、$\frac{x_0}{\sqrt2\lambda}=\frac1a$，得
  $$\frac{2}{\pi a}\int_0^{\pi/2}\frac{\cos^2\varphi}{\sqrt{1-k^2\sin^2\varphi}}d\varphi=\frac2{\pi a}\cdot\frac{E(k^2)-(1-k^2)K(k^2)}{k^2}=\frac a\pi\bigl[E(k^2)-(1-k^2)K(k^2)\bigr]=\Gamma_{\rm area}.$$

三块相加再取一半，得 $A_{\rm even}=N_\gamma+\frac12\Gamma_{\rm area}$。$\square$

数值上（`shared/legacy/attempts/phase-integral-log--run.out.txt`），`S-AREA-CLOSED` 的闭式减去 $N_\gamma+\frac12\Gamma_{\rm area}$，在 $t=10^3$ 到 $10^{10}$、$\lambda=\sqrt2,1,2$ 上相对误差 $\le10^{-17}$。

### 2. 定理 2 的证明

令 $D_s(y)=\sqrt{s+h_\gamma+c}-\sqrt{s+h_\gamma}$，则 $N_{\rm full}(t)-N_\gamma(t)=\frac1\pi J(t)$，其中 $J(t)=\int_0^\infty(D_t-D_0)\,dy$。$y\to0$ 时 $D_t$ 与 $D_0$ 都像 $\frac1{2y}$，二者之差可积；$y\to\infty$ 时 $D_s\le\frac{c}{2\sqrt{h_\gamma}}$，指数衰减。

**模型积分.** 取 $H_0=h_\gamma(0)=A^2-\frac12$，$B_s=s+H_0$，$M_s(y)=\sqrt{B_s+\frac1{4y^2}}-\sqrt{B_s}$。由
$$\frac{d}{dy}\,\tfrac12\Bigl[\sqrt{4By^2+1}-\operatorname{arcsinh}\tfrac1{2\sqrt By}\Bigr]=\sqrt{B+\tfrac1{4y^2}}$$
与 $\operatorname{arcsinh}z=\log2z+O(z^{-2})$，对固定的 $\delta>0$ 有
$$\int_0^\delta(M_t-M_0)\,dy=\tfrac12\bigl[\sqrt{4B_t\delta^2+1}-\sqrt{4B_0\delta^2+1}\bigr]-\tfrac12\bigl[\operatorname{arcsinh}\tfrac1{2\sqrt{B_t}\delta}-\operatorname{arcsinh}\tfrac1{2\sqrt{B_0}\delta}\bigr]-\tfrac14\log\frac{B_t}{B_0}-(\sqrt{B_t}-\sqrt{B_0})\delta .$$
$t\to\infty$ 时 $\frac12\sqrt{4B_t\delta^2+1}-\sqrt{B_t}\delta\to0$，$\operatorname{arcsinh}\frac1{2\sqrt{B_t}\delta}\to0$，$\log B_t=\log t+o(1)$，所以
$$\int_0^\delta(M_t-M_0)dy=-\tfrac14\log t+\tfrac14\log B_0+\tfrac12\operatorname{arcsinh}\tfrac1{2\sqrt{B_0}\delta}-\tfrac12\sqrt{4B_0\delta^2+1}+\sqrt{B_0}\,\delta+o(1).$$

**误差项.** 分三块估计。
- 在 $(0,\delta)$ 上，$h_\gamma-H_0=A^2\sinh^2y\in[0,A^2\sinh^2\delta]$，$c-\frac1{4y^2}=r\in[\frac16,\frac14)$。由 $\lvert\sqrt{X+e}-\sqrt X\rvert\le\frac{\lvert e\rvert}{2\sqrt X}$（$X\ge t$），$\lvert D_t-M_t\rvert\le\frac{C_\delta}{\sqrt t}$ 一致成立，故 $\int_0^\delta(D_t-M_t)\to0$。
- $\lvert D_0-M_0\rvert$ 在 $(0,\delta)$ 上有界，所以 $\int_0^\delta(D_0-M_0)=O(\delta)$。
- 在 $[\delta,\infty)$ 上，$D_t\le\frac{c}{2\sqrt{t+h_\gamma}}\le\frac{c}{2\sqrt{h_\gamma}}$ 可积，且逐点趋于 $0$；由控制收敛，$\int_\delta^\infty D_t\to0$。

合起来，$J(t)=-\frac14\log t+K(\delta)+o(1)$，其中
$$K(\delta)=\tfrac14\log B_0+\tfrac12\operatorname{arcsinh}\tfrac1{2\sqrt{B_0}\delta}-\tfrac12\sqrt{4B_0\delta^2+1}+\sqrt{B_0}\delta-\int_0^\delta(D_0-M_0)-\int_\delta^\infty D_0 .$$
$K$ 与 $\delta$ 无关，因为 $J$ 与 $\delta$ 无关。令 $\delta\to0$，用 $\frac12\operatorname{arcsinh}\frac1{2\sqrt{B_0}\delta}=-\frac14\log B_0-\frac12\log\delta+O(\delta^2)$，得 $K=-\frac12-L$。所以 $N_{\rm full}-N_\gamma=-\frac{\log t}{4\pi}-\frac1\pi(\frac12+L)+o(1)$。

$L$ 存在：$D_0-\frac1{2y}$ 在 $0$ 附近有界，在 $\infty$ 处 $D_0$ 可积。再由命题 1 即得定理 2。$\square$

### 3. 推论 3 的证明

$h_{\rm Langer}-h_\gamma=r$ 有界，于是 $D^L_s:=\sqrt{s+h_\gamma+r}-\sqrt{s+h_\gamma}\le\frac r{2\sqrt{s+h_\gamma}}$。所以 $\int_0^\infty D^L_t\to0$（控制函数 $\frac r{2\sqrt{h_\gamma}}$），从而 $N_{\rm Langer}-N_\gamma\to-\frac1\pi\int_0^\infty D^L_0$，再用命题 1。$h_{\rm princ}$ 的情形相同，把 $r$ 换成 $\frac12$。$\square$

收敛速度：$\int D^L_t\approx\frac1{2\sqrt t}\int_0^{\log(\sqrt t/A)}r\,dy$，即 $O(t^{-1/2}\log t)$。该余项描述相积分的收敛，不作为真谱余项。


## 半经典计数与面积的精确差

### 8. CM22 的半经典计数 $2\sigma$（拆分计划代号 VA1）

CM22 命题 3.2 把偶扇区的半经典计数写成 $2\sigma(E,\lambda)$。$\sigma(E,\lambda)$ 是区域
$$\Omega_\lambda(E)=\{(q,p):q\ge\lambda,\ p\ge\lambda,\ (p^2-\lambda^2)(q^2-\lambda^2)\le(E/(2\pi))^2+\lambda^4\}$$
的面积，CM22 (22)(23) 与引理 3.1 给出闭式 $\sigma=\lambda^2I(a\lambda^{-4})$，其中 $a=(E/(2\pi))^2+\lambda^4$，$I(a)=aK(1-a)-E(1-a)+1$（`CM22-P3.2`）。

经典符号 $-4\pi^2H_\lambda+4\pi^2\lambda^4=4\pi^2[(\lambda^2-q^2)p^2+\lambda^2q^2]$ 就是 §0 的 $w+\frac12$。所以 $\Omega_\lambda(E)$ 是 Sonin 象限中 $w+\frac12\ge-E^2$ 的部分。它包含 $w+\frac12\ge0$ 的一块，那里不对应负本征值。

> **命题 5（`S-TWO-SIGMA-AREA-LIMIT` `THM`）.** 设 $A=2\pi\lambda^2$，$A^2>\frac12$，$t>0$；(3) 另设 $t\ge\frac12$（命题 1 的范围）；$N_{\rm princ}$ 如 §0（$h_{\rm princ}=A^2\cosh^2y$）。
> 1. $2\sigma(\sqrt t,\lambda)=N_{\rm princ}(t)+2\lambda^2$。
> 2. $\frac1\pi\int_0^\infty\bigl[A\cosh y-\sqrt{A^2\cosh^2y-\tfrac12}\bigr]dy=\frac12\Gamma_{\rm area}$。
> 3. $t\ge\frac12$ 时 $2\sigma(\sqrt t,\lambda)-A_{\rm even}(t)=2\lambda^2-\Gamma_{\rm area}+R(t)$，其中
>    $$R(t)=\frac1\pi\int_0^\infty\bigl[\sqrt{t+A^2\cosh^2y}-\sqrt{t+A^2\cosh^2y-\tfrac12}\bigr]dy>0$$
>    随 $t$ 递减趋于 $0$。
>
> 特别地，$2\sigma(\sqrt t,\lambda)-A_{\rm even}(t)\to2\lambda^2-\Gamma_{\rm area}(\lambda)$，$N_{\rm princ}(t)-A_{\rm even}(t)\to-\Gamma_{\rm area}(\lambda)$。

*证明.*
- **(1).** 在象限 $q\ge\lambda$、$p\ge\lambda$ 中，条件 $(p^2-\lambda^2)(q^2-\lambda^2)\le T+\lambda^4$（$T=t/(4\pi^2)$）等价于 $\lambda\le p\le\sqrt{(\lambda^2q^2+T)/(q^2-\lambda^2)}$，这个区间总是非空的。所以
  $$\sigma=\int_\lambda^\infty\Bigl[\sqrt{\tfrac{\lambda^2q^2+T}{q^2-\lambda^2}}-\lambda\Bigr]dq .$$
  代换 $q=\lambda\cosh y$ 后，$\sqrt{(\lambda^2q^2+T)/(q^2-\lambda^2)}\,dq=\frac1{2\pi}\sqrt{t+A^2\cosh^2y}\,dy$，$\lambda\,dq=\frac A{2\pi}\sinh y\,dy$。于是
  $$2\sigma=\frac1\pi\int_0^\infty\bigl[\sqrt{t+A^2\cosh^2y}-A\sinh y\bigr]dy=N_{\rm princ}(t)+\frac A\pi\int_0^\infty(\cosh y-\sinh y)\,dy=N_{\rm princ}(t)+\frac A\pi,$$
  而 $A/\pi=2\lambda^2$。
- **(2).** 对 $0\le\varepsilon\le\frac12$ 令 $J(\varepsilon)=\int_0^\infty[A\cosh y-\sqrt{A^2\cosh^2y-\varepsilon}]\,dy$，则 $J(0)=0$。令 $s=\cosh y$，再令 $s=1/u$，得
  $$J'(\varepsilon)=\int_1^\infty\frac{ds}{2\sqrt{A^2s^2-\varepsilon}\sqrt{s^2-1}}=\frac1{2A}\int_0^1\frac{du}{\sqrt{(1-u^2)(1-\varepsilon A^{-2}u^2)}}=\frac1{2A}K(\varepsilon A^{-2}).$$
  这里对 $\varepsilon$ 求导与积分交换，因为被积函数关于 $\varepsilon\in[0,\frac12]$ 一致可积。
  令 $F(m)=E(m)-(1-m)K(m)=m\int_0^{\pi/2}\frac{\cos^2\theta\,d\theta}{\sqrt{1-m\sin^2\theta}}$（由 $K$、$E$ 的定义相减）。在积分号下求导并分部积分，得 $F'(m)=\frac12K(m)$。分部积分用的是
  $$\frac d{d\theta}\bigl[\sin\theta\cos\theta\,(1-m\sin^2\theta)^{-1/2}\bigr]=\frac{\cos^2\theta-\sin^2\theta}{(1-m\sin^2\theta)^{1/2}}+\frac{m\sin^2\theta\cos^2\theta}{(1-m\sin^2\theta)^{3/2}}$$
  在 $[0,\frac\pi2]$ 上的积分为零。于是 $J(\frac12)=\frac A2\int_0^{k^2}K(m)\,dm=A\,F(k^2)$，$k^2=\frac1{2A^2}=\frac2{a^2}$（$a=4\pi\lambda^2=2A$）。所以 $\frac1\pi J(\frac12)=\frac a{2\pi}[E(k^2)-(1-k^2)K(k^2)]=\frac12\Gamma_{\rm area}$。
- **(3).** 由命题 1，$A_{\rm even}=N_\gamma+\frac12\Gamma_{\rm area}$。$N_{\rm princ}(t)-N_\gamma(t)=\frac1\pi\int_0^\infty[\sqrt{t+h_{\rm princ}}-\sqrt{t+h_\gamma}]dy-\frac1\pi\int_0^\infty[\sqrt{h_{\rm princ}}-\sqrt{h_\gamma}]dy$，前一项是 $R(t)$，后一项由 (2) 等于 $\frac12\Gamma_{\rm area}$。再用 (1)。
- **$R$ 的性质.** $R(t)$ 的被积函数是 $\frac12/(\sqrt{t+h_{\rm princ}}+\sqrt{t+h_\gamma})$，为正，随 $t$ 递减，并受 $\frac1{4\sqrt{h_\gamma}}$ 控制；由控制收敛，$R(t)\to0$。$\square$

**数值**（`shared/legacy/attempts/phase-integral-log--sigma.out.txt`）。按 CM22 的闭式 $\lambda^2I(a\lambda^{-4})$ 计算 $2\sigma$：
- (1) 的两边相差不超过 $4\times10^{-14}$（$t\le10^{10}$，30 位）；
- (2) 的两边相差不超过 $4\times10^{-20}$；
- (3) 中 $2\sigma-A_{\rm even}-(2\lambda^2-\Gamma_{\rm area})$ 与单独求积的 $R(t)$ 逐位相同，$t=10^{10}$ 时约为 $8\times10^{-6}$。
- $2\lambda^2-\Gamma_{\rm area}$ 在 $\lambda=1/\sqrt2,1,\sqrt2,2$ 处为 $0.919909,1.960148,3.980098,7.990052$，与 `CCM24-ALG-N` 的 note 所记的 $A_{\rm even}-2\sigma$ 的极限（$-0.9199,-1.9601,-3.9801,-7.9901$）一致。

**后果.** `CM22-P3.2` 的 note 所写「$2\sigma-A_{\rm even}\to2\lambda^2-\Gamma_{\rm area}(\lambda)$」由本命题严格证明，`CCM24-ALG-N` 的 note 补指针。「趋于 $-2\lambda^2$」的旧说法已判否（`history/audit_thirty-sources/revision/verification-report.md` §5.3），这里也不作目标。

## 精确椭圆面积及有限截断

本节令 $u=2\pi x\xi$、$v=\pi(x^2+\xi^2)$、$a=4\pi\lambda^2$、$\gamma=-1/2$、$F=u^2-av$。假设 $a^2>4|\gamma|$、$t>1/2$。$K(m),E(m)$ 在本节用参数 $m$ 而非模数；面积取偶扇区的一半。

记 $F:=u^2-av$。在极坐标 $x=\rho\cos\vartheta,\ \xi=\rho\sin\vartheta$ 下 $v=\pi\rho^2$、$u=v\sin\phi$（$\phi=2\vartheta$），且 $dx\,d\xi=\frac{dv\,d\vartheta}{2\pi}$，故对任意可测集
$$\mathrm{Leb}=\frac1{4\pi}\int_0^{4\pi}\mu_v(|\sin\phi|)\,d\phi,$$
$\mu_v(s)$ 是给定 $s$ 时 $v$-方向的一维测度。偶扇区取一半。

**引理 1.1**  $G(T):=\mathrm{Leb}\{0<F\le T\}=\frac a{2\pi}I(\beta)$，$\beta=4T/a^2$，
$$I(\beta)=\int_0^\pi\frac{\sqrt{1+\beta\sin^2\phi}-1}{\sin^2\phi}\,d\phi .$$
*证*：$F>0\iff v>a/s^2$；$F\le T\iff v\le\frac{a+\sqrt{a^2+4s^2T}}{2s^2}$。相减得 $\mu_v=\frac{\sqrt{a^2+4s^2T}-a}{2s^2}$，代入并用 $\int_0^{4\pi}=4\int_0^\pi$。∎

**引理 1.2（闭式）**  $I(\beta)=2\sqrt{1+\beta}\,\bigl[K(m)-E(m)\bigr]$，$m=\beta/(1+\beta)$。
*证*：分部积分，$u=\sqrt{1+\beta\sin^2\phi}-1$，$dv=\csc^2\phi\,d\phi$，边界项在 $0$ 与 $\tfrac\pi2$ 处均为零，得
$$\tfrac12 I(\beta)=\beta\int_0^{\pi/2}\frac{\cos^2\phi\,d\phi}{\sqrt{1+\beta\sin^2\phi}}\overset{\phi\to\frac\pi2-\psi}{=}\frac\beta{\sqrt{1+\beta}}\int_0^{\pi/2}\frac{\sin^2\psi\,d\psi}{\sqrt{1-m\sin^2\psi}}=\frac\beta{\sqrt{1+\beta}}\cdot\frac{K(m)-E(m)}m,$$
而 $m=\beta/(1+\beta)$ 给出 $\tfrac12 I=\sqrt{1+\beta}(K-E)$。∎

**引理 1.3** $B:=\mathrm{Leb}\{\gamma<F\le0\}=\frac{2a}\pi\bigl[E(k^2)-(1-k^2)K(k^2)\bigr]$，$k^2=4|\gamma|/a^2$。
*证*：同一分部积分在 $\beta=-k^2$ 处给 $\int_0^{\pi/2}\frac{1-\sqrt{1-k^2\sin^2\phi}}{\sin^2\phi}d\phi=E-(1-k^2)K$，再乘 $\frac{2a}\pi$。（本节已假设 $a^2>4|\gamma|$，故根号恒实。）∎

**定理 1**  $\{-t<w<0\}$ 就是 $\{\gamma<F\le t+\gamma\}$，故偶扇区面积
$$\boxed{\ \mathcal A(t)=\tfrac12\bigl[G(t+\gamma)+B\bigr]=\frac a{2\pi}\sqrt{1+\beta}\,[K(m)-E(m)]+\Gamma_{\text{area}},\quad \Gamma_{\text{area}}=\tfrac B2 .\ }$$
$m\to1$ 时 $K=\log\frac4{k'}+O(k'^2\log k')$、$E=1+O(k'^2\log k')$、$k'=(1+\beta)^{-1/2}$，故
$$\mathcal A(t)=\frac{\sqrt t}{2\pi}\Bigl[\log\frac{64t}{a^2}-2\Bigr]+\Gamma_{\text{area}}+O(t^{-1/2}\log t),$$
**不存在独立的 $t^0\log t$ 项**，且**渐近常数恰是 $\Gamma_{\text{area}}$**（$I$ 的展开无附加常数，即 D1.5 定理 3 的 $C_0=0$）。


---

## 2. 精确截断律（定理 2）

此处截断面积首项取固定 $t$、$v_{\max}\to\infty$。Hermite 截断保留 $n\le n_{\max}$，即 $v\le v_{\max}$（$v\leftrightarrow N_H+\tfrac12$；两条偶链共 $2M$ 个态 $\iff v_{\max}=4M$）。亏损集合只在 $s\to0$ 的细舌上：

**定理 2**  $\displaystyle D(t;v_{\max})=\frac1\pi\int_0^{s_1}\frac{\max\{0,\ u_+(s)-\max(v_+(s),v_{\max})\}}{\sqrt{1-s^2}}\,ds$，其中 $u_\pm,v_\pm$ 是 $-s^2v^2+av+\gamma=-t$ resp. $=0$ 的根，$s_1$ 由 $u_+(s_1)=v_{\max}$ 定。首项：在 $s\le s_2:=\sqrt{a/v_{\max}}$ 上被积函数 $=\frac{2t}{\sqrt{a^2+4s^2(\gamma+t)}+\sqrt{a^2+4s^2\gamma}}\to\frac ta$，故
$$D=\frac1\pi\cdot\frac ta\cdot\sqrt{\frac a{v_{\max}}}\,(1+o(1))=\frac t{\pi\sqrt{a\,v_{\max}}}(1+o(1)),\qquad \beta_{\text{trunc}}=\frac1{2\pi\sqrt a}=\frac1{4\pi^{3/2}\lambda}.$$
