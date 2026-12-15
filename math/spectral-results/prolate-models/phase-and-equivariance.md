# 相位比较、乘子与标度不变性

这里的反例针对指定相位、指定域或指定标度作用，不否定 Weil–Sonin 的迹及压缩方法。计数相位、de Branges 结构函数相位和乘子权分别定义；条件 Bohr 论证的相位形状输入仍未证。

## 有限 Euler 相位的定义

令 $\Lambda_{\mathsf V}(s)=\pi^{-s/2}\Gamma(s/2)\prod_{p\in\mathsf V_f}(1-p^{-s})^{-1}$，有限集合 $\mathsf V_f$ 可以为空。实轴连续相位满足
$\varphi_{\mathsf V}(x)=\theta(x)+g_{\mathsf V}(x)$，其中
$g_{\mathsf V}(x)=-\sum_{p,k\ge1}p^{-k/2}\sin(kx\log p)/k$。
这是因为 $-\log(1-z)=\sum_{k\ge1}z^k/k$ 在 $|z|<1$ 收敛，取 $z=p^{-1/2-ix}$ 的虚部即可。有限 $p$ 和指数衰减保证级数及任意阶导数绝对一致收敛；唯一分解保证正频率 $k\log p$ 两两不同。故 $e^{ix\log p}$ 的 Bohr 系数恰为 $-p^{-1/2}/(2i)\ne0$。



## 同一 Hamiltonian 的唯一性与条件 Bohr 反例

### CLAIM

> **引理 1（`S-CANONICAL-SAME-HAMILTONIAN` `THM`）.** 设 $H$ 是 $[0,L)$ 上局部可积、取值于 $2\times2$ 实对称半正定矩阵的函数，$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$，$z\in\mathbb C$。方程 $J\partial_tY=zH(t)Y$ 的两个绝对连续解若在 $t=0$ 取同一值，则在 $[0,L)$ 上相等。于是两个 Hamiltonian 相同（同一参数化）、初值都取 $(1,0)^{\mathsf T}$ 的典范系统给出相同的 $E_t(z)=A(t,z)-iB(t,z)$（对每个 $t$；端点处取极限时也一样），实轴上的相位 $-\arg E_t$ 相同；把 $E$ 乘上单位模常数 $e^{i\gamma}$ 只使相位差一个常数。

> **定理 2（Bohr 系数）.** 设 $\mathsf V_f\ne\emptyset$，$\varphi_{\mathsf V}(x)=\arg\Lambda_{\mathsf V}(\frac12+ix)$；设 $(\alpha,\lambda,c)$、宇称扇区 $s$ 与自伴延拓任取，$\varphi_P$ 满足 (H4″)。则 $\varphi_{\mathsf V}-\varphi_P$ 不是「常数 $+\,o(1)$」（$E\to+\infty$）。

> **定理 3（`S-CANONICAL-NOT-PROLATE` `THM-COND`）.** 假设 (H4″)（`UNVER-PROLATE-PHASE-SHAPE`）。设 $\mathsf V_f\ne\emptyset$。对任何 $(\alpha,\lambda,c)$、宇称扇区与自伴延拓，Hamiltonian 为 $H_P$（$P=\alpha W_\lambda+c$ 的典范系统的 Hamiltonian）、初值为 $(1,0)^{\mathsf T}$ 的典范系统，其相位都是 $\varphi_P$（引理 1），且 $\varphi_{\mathsf V}-\varphi_P$ 不是「常数 $+\,o(1)$」（定理 2）。所以没有这样的典范系统以计数相位 $\varphi_{\mathsf V}+{\rm const}+o(1)$ 为相位。本陈述不涉及半局部 Sonin 空间的结构函数，也不预设任何 de Branges 空间有典范系统的 Hamiltonian。

> **推论 3.2′（频率随能量变化）.** 若 (H4″) 中的 $S_j$ 取 Bohr–Sommerfeld 的谐波，则 $S_j^{\prime}=2\pi j\,\mathcal A_s^{\prime}(E)$；偶扇区、$\alpha=1$ 时 $\mathcal A_{\rm even}^{\prime}(E)=T\cdot E$（$T$ 为 `S-PROLATE-PERIOD` 的往返周期），$S_j^{\prime}=2\pi jET$ 随 $\log E$ 趋于 $\infty$。它在 $E$ 上实解析且不是常数，与任一 $k\log p$ 至多在孤立的能量处相等，不可能在一段能量上相等。

### HYP

- `S-PHASE-AP` `THM`：$\varphi_{\mathsf V}=\theta+g_{\mathsf V}$，$g_{\mathsf V}(x)=-\sum_{p\in\mathsf V_f}\sum_{k\ge1}\frac{p^{-k/2}}k\sin(kx\log p)$ 绝对一致收敛，Bohr 殆周期，频率 $\{k\log p\}$ 两两不同，$e^{ix\log p}$ 处的 Bohr 系数为 $-\frac{p^{-1/2}}{2i}$。
- `CLASSIC-RiemannSiegelThetaStirling`：$\theta(E)=\frac E2\log\frac E{2\pi}-\frac E2-\frac\pi8+O(E^{-1})$。
- `S-REACHABLE-3RD` `THM`：$\pi\mathcal A_s(E)$ 只含 $E\log E$、$E$、常数与 $o(1)$。`S-PROLATE-PERIOD` `THM`：往返周期 $T$ 的闭式（推论 3.2′）。
- `S-NO-ENTIRE-MODULUS-LAMBDA` `THM`：只用于辖域的说明（计数相位不是半局部 Sonin 空间结构函数的相位），不是定理 3 的前提。
- **(H4″)**（`UNVER-PROLATE-PHASE-SHAPE` `OPEN`）：$P$ 在所取扇区上的典范系统的相位 $\varphi_P=-\arg E_P$ 为 $\pi\mathcal A_s(E)+c_0+R(E)$，$\mathcal A_s(E)$ 是 $P$ 的 Weyl 符号在该扇区上 $\{-E^2/4\le\sigma_P<0\}$ 的精确相空间面积，$R=\sum_jA_j\sin(S_j+\phi_j)$，$\sum_j\lVert A_j\rVert_\infty<\infty$，各 $A_j$ 在 $[E_*,\infty)$ 上有界变差，各 $S_j\in C^1$ 且 $S_j^{\prime}$ 最终单调并趋于 $+\infty$。
- 背景：绝对连续函数的微积分；有界变差函数与连续函数之间的 Riemann–Stieltjes 分部积分；有界函数的 Cesàro 均值。

### DEP

`S-CANONICAL-SAME-HAMILTONIAN`：无输入记录。`S-CANONICAL-NOT-PROLATE`：`S-PHASE-AP`、`S-PROLATE-PERIOD`、`S-AREA-CLOSED`、`S-REACHABLE-3RD`、`S-CANONICAL-SAME-HAMILTONIAN`、`UNVER-PROLATE-PHASE-SHAPE`；辖域说明引 `S-NO-ENTIRE-MODULUS-LAMBDA`。

---

### 1. 引理 1：同一 Hamiltonian 生成同一 de Branges 函数

设 $Y_1,Y_2$ 是 $J\partial_tY=zHY$ 在 $[0,t_1]\subset[0,L)$ 上的绝对连续解，$Y_1(0)=Y_2(0)$。$J^{-1}=-J$，$\lVert J\rVert=1$，故 $D:=Y_1-Y_2$ 满足 $D(t)=-\int_0^tJzH(\tau)D(\tau)\,d\tau$，$\lvert D(t)\rvert\le\int_0^tk(\tau)\lvert D(\tau)\rvert\,d\tau$，$k:=\lvert z\rvert\lVert H\rVert\in L^1([0,t_1])$。令 $u(t):=\int_0^tk\lvert D\rvert$，它绝对连续，几乎处处 $u^{\prime}=k\lvert D\rvert\le ku$，于是 $\bigl(u(t)e^{-\int_0^tk}\bigr)^{\prime}\le0$ 几乎处处；$u(0)=0$、$u\ge0$，故 $u\equiv0$，从而 $D\equiv0$。$t_1$ 任意。

典范系统的 de Branges 函数按 $E_t(z)=A(t,z)-iB(t,z)$ 定义，$(A,B)^{\mathsf T}$ 是初值 $(1,0)^{\mathsf T}$ 的解；由上段，Hamiltonian 与初值相同则 $E_t$ 相同（对每个 $z$），端点处的极限（存在时）也相同。$e^{i\gamma}E$ 的相位是 $-\arg E-\gamma$。$\square$

**它是 (H2) 的哪一半。** 旧缺口的 (H2) 写的是「结构函数在正规化下决定典范系统；Hamiltonian 相等迫使相位只差常数」。后一句就是引理 1。前一句（以及「每个 de Branges 空间都来自某个典范系统」）是 de Branges 的反问题定理，本文不用：定理 3 的陈述直接说「Hamiltonian 为 $H_P$ 的典范系统不以 $\varphi_{\mathsf V}+{\rm const}+o(1)$ 为相位」，不涉及任何 de Branges 空间自己的 Hamiltonian。

### 2. Bohr 均值与 van der Corput 型估计

对有界可测的 $f$ 与 $\omega\in\mathbb R$，记 $M_\omega[f]:=\lim_{T\to\infty}\frac1T\int_0^Tf(E)e^{-i\omega E}dE$（存在时）。显然 $\limsup_T\bigl\lvert\frac1T\int_0^Tfe^{-i\omega E}\bigr\rvert\le\limsup_{E\to\infty}\lvert f(E)\rvert$；常数在 $\omega\ne0$ 处、$o(1)$ 在一切 $\omega$ 处的均值为 $0$。

**引理 2（van der Corput 型）.** 设 $\Phi\in C^1([c,d])$，$\Phi^{\prime}$ 单调，$\lvert\Phi^{\prime}\rvert\ge1$。则 $\bigl\lvert\int_c^de^{i\Phi}\bigr\rvert\le2$。若再设 $A$ 在 $[c,d]$ 上有界变差，则 $\bigl\lvert\int_c^dAe^{i\Phi}\bigr\rvert\le2\bigl(\lVert A\rVert_\infty+\mathrm{Var}_{[c,d]}A\bigr)$。

*证.* $\Phi^{\prime}$ 连续、不为零，故保号，$1/\Phi^{\prime}$ 单调且 $\lvert1/\Phi^{\prime}\rvert\le1$。分部积分：
$$\int_c^de^{i\Phi}=\Bigl[\frac{e^{i\Phi}}{i\Phi^{\prime}}\Bigr]_c^d-\int_c^de^{i\Phi}\,d\Bigl(\frac1{i\Phi^{\prime}}\Bigr),$$
绝对值 $\le\frac1{\lvert\Phi^{\prime}(c)\rvert}+\frac1{\lvert\Phi^{\prime}(d)\rvert}+\Bigl\lvert\frac1{\Phi^{\prime}(c)}-\frac1{\Phi^{\prime}(d)}\Bigr\rvert=2\max\Bigl(\frac1{\lvert\Phi^{\prime}(c)\rvert},\frac1{\lvert\Phi^{\prime}(d)\rvert}\Bigr)\le2$（同号的单调函数，$x+y+\lvert x-y\rvert=2\max(x,y)$）。对第二式，令 $G(E)=\int_c^Ee^{i\Phi}$，由第一式（用于 $[c,E]$）$\lvert G\rvert\le2$；Riemann–Stieltjes 分部积分（$G$ 连续，$A$ 有界变差）给出 $\int_c^dA\,dG=A(d)G(d)-\int_c^dG\,dA$，绝对值 $\le2\lvert A(d)\rvert+2\,\mathrm{Var}_{[c,d]}A$。$\square$

**引理 3（$M_\omega[R]=0$）.** 在 (H4″) 下，对每个 $\omega>0$，$M_\omega[R]=0$。

*证.* 一项：$\sin(S_j+\phi_j)=\frac1{2i}\bigl(e^{i(S_j+\phi_j)}-e^{-i(S_j+\phi_j)}\bigr)$，两个相位 $\Phi_\pm=\pm(S_j+\phi_j)-\omega E$ 的导数 $\pm S_j^{\prime}-\omega$ 在 $E\ge E_j$ 上单调且模 $\ge1$（$S_j^{\prime}$ 最终单调并趋于 $+\infty$；$\omega>0$ 使 $S_j^{\prime}+\omega\ge1$ 也最终成立）。取 $E_j\ge E_*$，由引理 2，
$$\Bigl\lvert\int_0^TA_j\sin(S_j+\phi_j)e^{-i\omega E}dE\Bigr\rvert\le E_j\lVert A_j\rVert_\infty+2\bigl(\lVert A_j\rVert_\infty+\mathrm{Var}_{[E_*,\infty)}A_j\bigr),$$
与 $T$ 无关，除以 $T$ 后趋于 $0$。和：记 $R_J=\sum_{j\le J}$，$\varepsilon_J=\sum_{j>J}\lVert A_j\rVert_\infty\to0$。$\limsup_T\bigl\lvert\frac1T\int_0^TRe^{-i\omega E}\bigr\rvert\le\limsup_T\bigl\lvert\frac1T\int_0^TR_Je^{-i\omega E}\bigr\rvert+\varepsilon_J=\varepsilon_J$，令 $J\to\infty$。$\square$

### 3. 定理 2 的证明

反设 $\varphi_{\mathsf V}-\varphi_P=C_1+o(1)$。由 `S-PHASE-AP`、`CLASSIC-RiemannSiegelThetaStirling` 与 (H4″)，
$$\varphi_{\mathsf V}-\varphi_P=\bigl(\theta-\pi\mathcal A_s\bigr)+g_{\mathsf V}-R-c_0 ,$$
其中 $\theta-\pi\mathcal A_s=b_1E\log E+b_2E+b_3+o(1)$（`S-REACHABLE-3RD` 给出 $\pi\mathcal A_s$ 的这一形式），$g_{\mathsf V}$ 与 $R$ 有界（$\lvert R\rvert\le\sum_j\lVert A_j\rVert_\infty$）。
1. $(b_1,b_2)\ne(0,0)$：左边有界而 $b_1E\log E+b_2E$ 无界，矛盾。
2. $b_1=b_2=0$：$g_{\mathsf V}=R+C_2+o(1)$。取 $p\in\mathsf V_f$，$\omega=\log p$。由 `S-PHASE-AP`，$M_\omega[g_{\mathsf V}]=-\frac{p^{-1/2}}{2i}\ne0$（级数绝对一致收敛，可逐项取均值；频率两两不同，只有 $k=1$、该 $p$ 的一项贡献）。右边：$M_\omega[R]=0$（引理 3），$M_\omega[C_2]=0$（$\omega\ne0$），$M_\omega[o(1)]=0$。矛盾。$\square$

### 4. 定理 3 与推论 3.2′

*定理 3 的证明.* 由引理 1，Hamiltonian 为 $H_P$、初值为 $(1,0)^{\mathsf T}$ 的典范系统生成 $E_P$，相位 $-\arg E_P=\varphi_P$（(H4″) 的记号）。若它以 $\varphi_{\mathsf V}+{\rm const}+o(1)$ 为相位，则 $\varphi_{\mathsf V}-\varphi_P={\rm const}+o(1)$，与定理 2 矛盾。$\square$

**辖域.** 定理 3 是关于两个相位的陈述。它不判定 D1.2 的 de Branges 读法（「半局部 Sonin 空间的典范系统是否 prolate 型」）：计数相位 $\varphi_{\mathsf V}$ 不是该空间结构函数的相位（`S-NO-ENTIRE-MODULUS-LAMBDA`），而那个结构函数没有算。

*推论 3.2′.* Bohr–Sommerfeld 的第 $j$ 个谐波的相位是 $2\pi j\mathcal A_s(E)$ 加常数，故 $S_j^{\prime}=2\pi j\mathcal A_s^{\prime}$。`S-PROLATE-PERIOD` 的 note 记有偶扇区、$\alpha=1$ 时 $\frac d{dE}\mathcal A_{\rm even}=TE$（与 `S-AREA-CLOSED` 的闭式逐位核对）。$T=\frac{K(k)}{\pi\alpha(D+a)}$，$k=\frac{D-a}{D+a}$，$D=\sqrt{a^2-4c}$（这里的 $c$ 是约化能量，沿用 `S-PROLATE-PERIOD` 的写法，与 $P=\alpha W_\lambda+c$ 的常数不同），约化能量 $c$ 与谱变量 $E$ 之间是实解析的关系，$K$ 在 $(0,1)$ 上实解析，故 $S_j^{\prime}$ 在其定义区间上实解析；$T\sim\frac{\log\lvert c\rvert}{8\pi\alpha\sqrt{\lvert c\rvert}}$ 与 $\lvert c\rvert\asymp E^2$ 给出 $S_j^{\prime}\asymp j\log E\to\infty$，所以 $S_j^{\prime}$ 不是常数，水平集 $\{S_j^{\prime}=k\log p\}$ 是离散集。

**范围（推论 3.2′ 只说这些）.** 频率由 $0$ 严格增到 $\infty$、对每个 $k\log p$ 只在唯一的 $E$ 处相等、对一切参数成立——这三点都不成立：$\gamma=c-\frac\alpha2<0$ 时频率的下端不是 $0$；$\lambda$ 小时频率先降后升（例如 $\lambda=0.1$、$\alpha=1$、$\gamma=-\frac12$ 时 $\log2$ 被匹配两次，`S-CANONICAL-NOT-PROLATE` 的 note）。定理 2 不需要这些：引理 3 只用到 $S_j^{\prime}$ 最终单调并趋于 $+\infty$。

### 5. (H4″) 未证

(H4″) 要求 $P$ 的相位在全部能量上具有「精确面积 ＋ 可和的 chirp 和」的形状。需要两件事：WKB 相位的一致渐近（振幅在 $[E_*,\infty)$ 上有界变差、频率最终单调），与计数和面积之差有界——后者与 `UNVER-REACHABLE-WEYL-REMAINDER`（两项 Weyl 律）是同一个问题，负区是沿 $\lvert u\rvert\approx\sqrt{av}$ 的细长舌、原点是双曲不动点，标准的两项 Weyl 律技术不直接适用。本文没有做出其中任何一件，故 (H4″) 原样建为缺口 `UNVER-PROLATE-PHASE-SHAPE`（内容与旧缺口的 (H4″) 一句相同，只把「相位」写明为 $P$ 的典范系统的 $-\arg E_P$）。


## 整函数边界模与相位反例

### CLAIM

> **定理 1（`S-NO-ENTIRE-MODULUS-LAMBDA` `THM`）.**
> (a) 没有整函数 $E$ 满足 $\lvert E(x)\rvert=\lvert\Lambda_{\mathsf V}(\frac12+ix)\rvert$（一切 $x\in\mathbb R$）。
> (b) 设 $a,\gamma\in\mathbb R$。没有在开上半平面无零点、在 $\mathbb R$ 上无零点的整函数 $E$ 满足 $-\arg E(x)=\arg\Lambda_{\mathsf V}(\frac12+ix)+ax+\gamma$（模 $2\pi$，一切 $x\in\mathbb R$）。特别地，没有 Hermite–Biehler 函数具有这样的相位。
> (c) 两条边界恒等式合起来（$a=\gamma=0$）给出 $E(x)=\Lambda_{\mathsf V}(\frac12-ix)$，即亚纯函数 $\Lambda_{\mathsf V}(\frac12-iw)$；它的极点是 $w=-i(\frac12+2n)$（$n\ge0$）与 $w=-\frac i2-\frac{2\pi k}{\log p}$（$k\in\mathbb Z$，$p\in\mathsf V_f$）。

> **推论 2（半局部 Sonin 空间）.** $\mathcal B^S_\lambda$ 是 $\mathcal B_\lambda$ 配以 $L^2(\mathbb R,dx/\lvert\Lambda_{\mathsf V}(\frac12+ix)\rvert^2)$ 诱导的范数（`CCM24-P4.8`；CCM24 §4.8，式 (ess) 的 $E_S(s)=\prod_{p\in S}L_p(\frac12+is)$ 是这一权，不是结构函数）。若 $E$ 是 $\mathcal B^S_\lambda$ 的结构函数（$\mathcal B^S_\lambda=\mathcal H(E)$ 等距），则在临界线上 $\lvert E\rvert\ne\lvert\Lambda_{\mathsf V}\rvert$（在某些点上），$-\arg E$ 也不等于 $\arg\Lambda_{\mathsf V}+ax+\gamma$。两个范数 $\int\lvert F/E\rvert^2$ 与 $\int\lvert F\rvert^2/\lvert\Lambda_{\mathsf V}\rvert^2$ 在 $\mathcal B_\lambda$ 上相等，并不推出两个权相等：一个 de Branges 空间可以等距地含于许多 $L^2(\mu)$ 中，$\lvert E\rvert^{-2}dx$ 只是其中之一。

**辖域**。定理 1 不说 $\mathcal B^S_\lambda$ 的结构函数的相位在渐近意义下（差 $o(1)$ 或差一个有界函数）与 $\arg\Lambda_{\mathsf V}$ 的关系；那个相位本文没有算，语料也没有。

### HYP

- 背景：$\Gamma$ 没有零点，$1/\Gamma$ 是整函数，$\Gamma$ 的极点在非正整数；$(1-p^{-z})^{-1}$ 没有零点；整函数的恒等定理；$\Lambda_{\mathsf V}(\bar z)=\overline{\Lambda_{\mathsf V}(z)}$（Schwarz 反射：$\Lambda_{\mathsf V}$ 在正实轴上取实值）。
- `CCM24-P4.8` `THM`：$\mathcal B^S_\lambda$ 是 de Branges 空间（推论 2 的对象；定理 1 不用它）。

### DEP

`S-NO-ENTIRE-MODULUS-LAMBDA`：`CCM24-P4.8`、`CCM24-T1-S4`（推论 2 的对象与权）。台账 `sources/audit_thirty/literature-ledger/ccm24.jsonl` 的 `Q-GS1-CCM24-DEBRANGES`（§1 的直读）。

---

### 1. CCM24 §4.8 直读

源文件 `sources/audit_thirty/literature/core/ccm24-arxiv-2310.18423v2.tar.gz` 中的 mainc2m24fine.tex（下文的行号指它）。
- 第 1037–1043 行：$\check{\mathcal M}(f)(z)=\pi^{-z/2}\Gamma(\frac z2)\int f(t)t^{1-z}d^*t$ 把 $\mathcal S_\lambda(\mathbb R,e_\infty)$ 送到整函数的 Hilbert 空间 $\mathcal B_\lambda$，「which belongs to the class of de Branges spaces」。
- 第 1050–1061 行：命题 4.10（propbb），$\upsilon_S$ 是 $\mathcal S_\lambda(X_S,\alpha)$ 与 $\mathcal B_\lambda$ 的同构（`CCM24-P4.8`）。
- 第 1064–1073 行：de Branges 空间的三条公理；「for any finite $S\ni\infty$ the space $\mathcal B^S_\lambda$ obtained by endowing the space $\mathcal B_\lambda$ with the norm induced by its embedding in $L^2(\mathbb R,\frac{ds}{|E_S(s)|^2})$ is a de Branges space」。$E_S(s)=\prod_{p\in S}L_p(\frac12+is)$ 由式 (ess) 定义（第 866 行），是直线上的权函数。
- 第 1074–1098 行：`\iffalse\subsubsection{Structure functions}` … `\fi`。被注释掉的这一段写的是 Burnol 对 $S=\{\infty\}$ 算出的结构函数 $\mathscr E_\lambda$，「$\lvert\mathscr E_\lambda(z^\sharp)\rvert<\lvert\mathscr E_\lambda(z)\rvert$，$\lvert\mathscr E_\lambda(\frac12+is)\rvert=\lvert E_\infty(s)\rvert$」，以及 $\mathcal B_\lambda$ 的 Hardy 空间刻画。它不属于发表文本；而且按定理 1 (a)（$\mathsf V=\{\infty\}$），这里写的模的恒等式对任何整函数都不成立。

所以「由 CCM24 §4.8 的显式构造写出 $E_{\mathsf V}$」无从做起：发表文本只断言 $\mathcal B^S_\lambda$ 是 de Branges 空间。

### 2. 定理 1 的证明

$H(w)=\Lambda_{\mathsf V}(\frac12+iw)$ 是亚纯函数，没有零点（$\Gamma$ 与 $(1-p^{-z})^{-1}$ 都无零点），所以 $1/H$ 是整函数；$H$ 在 $w=\frac i2$ 有极点（$\Gamma(\frac z2)$ 在 $z=0$）。同理 $H^\flat(w):=\Lambda_{\mathsf V}(\frac12-iw)$ 无零点，$1/H^\flat$ 是整函数，$H^\flat$ 在 $w=-\frac i2$ 有极点；$H^\flat(x)=\overline{H(x)}$（$x$ 实）。

**(a)** 设 $E$ 整，$\lvert E(x)\rvert=\lvert H(x)\rvert$。$G:=E\cdot(1/H)$ 是整函数，实轴上 $\lvert G\rvert=1$。令 $G^*(w)=\overline{G(\bar w)}$（整函数）；实轴上 $GG^*=\lvert G\rvert^2=1$，由恒等定理 $GG^*\equiv1$，所以 $G$ 没有零点。于是 $E=GH$ 在 $H$ 的极点 $w=\frac i2$ 处有极点，与 $E$ 整矛盾。

**(b)** 设 $E$ 整，在开上半平面与实轴上都没有零点，$-\arg E(x)=\arg H(x)+ax+\gamma$（模 $2\pi$）。由 $H^\flat(x)=\lvert H(x)\rvert e^{-i\arg H(x)}$，
$$K(w):=E(w)\,e^{i(aw+\gamma)}\cdot\frac1{H^\flat(w)}$$
是整函数，且在实轴上 $K(x)=\lvert E(x)\rvert/\lvert H(x)\rvert>0$。$K$ 在实轴上取实值，故 $K^*=K$（恒等定理），零点关于实轴对称。$1/H^\flat$ 在 $w=-\frac i2$ 为零，$E(-\frac i2)$ 有限，所以 $K(-\frac i2)=0$，从而 $K(\frac i2)=0$。而 $H^\flat(\frac i2)=\Lambda_{\mathsf V}(1)$ 有限且不为零，故 $E(\frac i2)=K(\frac i2)e^{-i(a\frac i2+\gamma)}H^\flat(\frac i2)=0$：$E$ 在开上半平面有零点，矛盾。Hermite–Biehler 函数在开上半平面无零点（$\lvert E(w)\rvert>\lvert E(\bar w)\rvert\ge0$）；在实轴上有零点时相位无定义，(b) 的前提不成立。

**(c)** 两式合起来，$E(x)=\lvert H(x)\rvert e^{-i\arg H(x)}=\overline{H(x)}=H^\flat(x)$，由恒等定理 $E=H^\flat$，即 $\Lambda_{\mathsf V}(\frac12-iw)$；极点由 $\frac12-iw\in\{0,-2,-4,\dots\}$ 与 $\frac12-iw\in\frac{2\pi i}{\log p}\mathbb Z$ 给出。$\square$

### 3. 推导错在哪里

`shared/legacy/attempts/canonical-system-checks.md` §2 的「更正 D1.1′ 命题 1」写：$\mathcal B_\lambda$ 的元素是 $F=\Lambda_{\mathsf V}\cdot\mathcal Mf$，Mellin–Plancherel 给 $\lVert f\rVert^2=\frac1{2\pi}\int\lvert F/\Lambda_{\mathsf V}\rvert^2$，「对照 de Branges 的 $\lVert F\rVert^2=\int\lvert F/E\rvert^2$ 得 $\lvert E_{\mathsf V}(x)\rvert=\lvert\Lambda_{\mathsf V}(\frac12+ix)\rvert$」。这一步由两个范数在子空间 $\mathcal B_\lambda$ 上相等推出两个权相等，不成立：例如 Paley–Wiener 空间 $PW_a$（$E=e^{-iaw}$，权 $1$）也等距地含于 $L^2((1+\cos bx)dx)$（$b>2a$）中。同处又写「实际的结构函数是具有该实轴边值的整函数（其存在依赖 $\mathcal Mf$ 在 $L_\infty$ 的极点处取零）」：模与相位两条边值已经决定了函数（定理 1 (c)），它是亚纯的；$\mathcal Mf$ 在 $L_\infty$ 的极点处取零使 $\mathcal B_\lambda$ 的元素 $F$ 是整函数，与结构函数无关。

## 绝对连续谱中的指标能量驱逐

设概率测度 $\mu=w(t)dt$ 具有完备的正交归一多项式基 $P_k$，$N P_k=kP_k$，$G$ 为乘以 $t$ 的自伴算子。以下只使用基完备性和绝对连续性。

> **引理 A.1（驱逐引理）** `THM`。设 $\mu$ 是 $\mathbb R$ 上确定的、**绝对连续**的偶概率测度（密度 $w$），$\{P_k\}$ 其正交归一多项式，$N$ 其指标算子。则对一切 $\psi\in L^2(\mu)$ 与一切 $K\in\mathbb N$，
> $$\big\langle N\big\rangle_{e^{i\sigma\mathsf G}\psi}\ \ge\ K\Big(\|\psi\|^2-\sum_{k=0}^{K}\big|c_k(\sigma)\big|^2\Big),\qquad c_k(\sigma):=\int_{\mathbb R}P_k(t)\,\psi(t)\,e^{i\sigma t}\,d\mu(t),$$
> 且 $c_k(\sigma)\to0$（$|\sigma|\to\infty$，逐个 $k$）。**故 $\psi\ne0\Rightarrow\big\langle N\big\rangle_{e^{i\sigma\mathsf G}\psi}\to+\infty$。**
>
> *证明.* 由确定性，$\{P_k\}$ 是 $L^2(\mu)$ 的正交归一**基**（H8），故 $\sum_k|c_k(\sigma)|^2=\|\psi\|^2$ 与 $\langle N\rangle=\sum_kk|c_k|^2$。于是
> $\langle N\rangle\ge K\sum_{k>K}|c_k|^2=K\big(\|\psi\|^2-\sum_{k\le K}|c_k|^2\big)$。
> 其次 $P_k\psi w=(P_k\sqrt w)\cdot(\psi\sqrt w)$，两因子都在 $L^2(\mathbb R,dt)$（分别因 $\int P_k^2\,d\mu=1$ 与 $\int|\psi|^2d\mu<\infty$），故 $P_k\psi w\in L^1(\mathbb R,dt)$，Riemann–Lebesgue 给 $c_k(\sigma)=\widehat{P_k\psi w}(-\sigma)\to0$。$K$ 固定时右端 $\to K\|\psi\|^2$，故 $\liminf_{|\sigma|\to\infty}\langle N\rangle\ge K\|\psi\|^2$；$K$ 任意。$\square$

> **定理 A** `THM`。设 $\mu$ 如引理 A.1，$\mathcal M\subset L^2(\mu)$ 是**闭**子空间，满足
> **(H1)** $\mathcal M$ 在 $\{e^{i\sigma\mathsf G}\}_{\sigma\in\mathbb R}$ 下不变；
> **(H2)** $\mathcal M\subset\mathrm{Dom}(N^{1/2})$，且存在 $\alpha>0$、$C<\infty$ 使
> $$\alpha\,\big\|N^{1/2}\phi\big\|^2\ \le\ \|\mathsf G\phi\|^2+C\|\phi\|^2\qquad\text{对一切 }\phi\in\mathcal M\cap\mathrm{Dom}(\mathsf G).$$
> 则 $\mathcal M=\{0\}$。
>
> *证明.* 设 $\mathcal M\ne\{0\}$。**步骤 (1)**（§3，逐字）：取 $M<\infty$ 使 $V:=P_{[-M,M]}(\mathsf G)\mathcal M\ne\{0\}$；$V\subset\mathcal M$、$V$ 在流下不变、$\|\mathsf G\phi\|\le M\|\phi\|$ 于 $V$。取 $\psi\in V$，$\|\psi\|=1$。**步骤 (2)**（§3，逐字）：对一切 $\sigma$，$e^{i\sigma\mathsf G}\psi\in V\subset\mathcal M\cap\mathrm{Dom}(\mathsf G)$，而 $\|\mathsf G\,e^{i\sigma\mathsf G}\psi\|=\|\mathsf G\psi\|\le M$，故 (H2) 给
> $$\alpha\,f_\psi(\sigma)\le M^2+C\qquad\text{对一切 }\sigma\in\mathbb R .$$
> **步骤 (3′)**：引理 A.1 给 $f_\psi(\sigma)\to+\infty$。矛盾。$\square$

> **推论 A.2（`theorem_twenty_three` 的算子侧）** `THM`。对每个有限 $\mathsf V$ 与每个 $\lambda>0$，prolate 型的负锥 $\mathcal C_{\lambda,\mathsf V}$ **不含**非零的闭标度不变子空间。特别地，对 $W_{\lambda,\mathsf V}$ 的**任何**自伴实现 $W^{\rm sa}$，
## Sonin 支撑与标度作用

若 $\mathcal M\subset\mathcal S(\lambda,\lambda)$ 在全部 $U_af(x)=a^{1/2}f(ax)$ 下不变，则任意 $f\in\mathcal M$ 满足 $f(y)=0$ 于 $|y|\le a\lambda$，对每个 $a>0$ 成立。取可数 $a\to\infty$，得到 $f=0$ 几乎处处。这里只用了 Sonin 定义的实空间支撑条件。

若有限半局部 Sonin 空间由有界可逆映射 $\theta_{\mathsf V}$ 从阿基米德 Sonin 空间输运，且两侧谱表示把 $\theta_{\mathsf V}$ 变为同一个变量的乘子、把标度流变为 $e^{i\sigma t}$，则乘子交换说明 $\theta_{\mathsf V}$ 交错两侧标度作用。不变子空间拉回后为零，所以靶空间也没有非零标度不变子空间。这里是两个 Hilbert 空间之间的交错映射，不把它当成同一个算子的函数演算。

这一结论不判定 Sonin 压缩的正性、完整 Weil 型或 GAP1；压缩空间不要求自己承载完整标度群的限制表示。


## 经典周期的明确计算

### 3. 定理 2：prolate 符号的经典周期函数

> **定理 2** `THM`（初等 ＋ 经典椭圆积分；数值已核对到 $6\times10^{-13}$）。设 $a>0$、$\alpha>0$，考虑 $w=\alpha(-u^2+a\sqrt{u^2+t^2})+\gamma$ 在光锥上的 Hamilton 流，记 $c:=\frac{W-\gamma}{\alpha}$ 为约化能量，设 $c<0$。则
>
> **(i) 允许区域是两支无界分支** $|u|\ge u_+$，其中（$D:=\sqrt{a^2-4c}>a$）
> $$u_+=\frac{D+a}2,\qquad \beta_+=\frac{D-a}2,\qquad u_+\beta_+=-c,\quad u_+^2+\beta_+^2=a^2-2c,$$
> 且沿流 $\;|\dot u|=4\pi\alpha\sqrt{(u^2-u_+^2)(u^2-\beta_+^2)}$。
>
> **(ii) 流在有限时间到达无穷**：
> $$T_{1/2}(c)=\int_{u_+}^{\infty}\frac{du}{4\pi\alpha\sqrt{(u^2-u_+^2)(u^2-\beta_+^2)}}=\frac{K(k)}{4\pi\alpha\,u_+},\qquad k=\frac{\beta_+}{u_+}=\frac{D-a}{D+a}\in(0,1).$$
>
> **(iii) 往返周期**（配任一自伴延拓，即无穷远处的反射条件）
> $$\boxed{\,T(c)=2T_{1/2}=\frac{K(k)}{2\pi\alpha\,u_+}=\frac{K(k)}{\pi\alpha\,(D+a)}\,}$$
> 在 $c\in(-\infty,0)$ 上**严格递减**，且
> $$\lim_{c\to0^-}T=\frac1{4\alpha a},\qquad \lim_{c\to-\infty}T=0,\qquad T(c)\sim\frac{\log|c|}{8\pi\alpha\sqrt{|c|}} .$$
> 特别地 $\displaystyle\sup_{c<0}T=\frac1{4\alpha a}=\frac1{16\pi\alpha\lambda^2}$，**与能量无关的周期不存在**。

**证明.**

**(i)** 流方程：$\dot u=\{u,w\}=\alpha a\{u,v\}=-4\pi\alpha a\,t$。由 $w=W$ 得 $a v=u^2+c$，即 $a\sqrt{u^2+t^2}=u^2+c$（须 $u^2+c\ge0$），平方得
$$a^2t^2=(u^2+c)^2-a^2u^2 .$$
右端 $=u^4+(2c-a^2)u^2+c^2=(u^2-u_+^2)(u^2-\beta_+^2)$，因为 $u_+^2+\beta_+^2=\frac{(D+a)^2+(D-a)^2}4=\frac{a^2+D^2}2=a^2-2c$ 且 $u_+\beta_+=\frac{D^2-a^2}4=-c$。于是 $|\dot u|=4\pi\alpha a\cdot\frac1a\sqrt{\cdots}$ 即所述。$t^2\ge0$ 且 $u^2+c\ge0$ 给出 $|u|\ge u_+$。

**(ii)** 被积函数在 $u\to u_+^+$ 是 $(u-u_+)^{-1/2}$ 型、在 $u\to\infty$ 是 $u^{-2}$ 型，故积分收敛——**流在有限时间到达无穷，经典系统不完备**。经典公式
$$\int_b^\infty\frac{du}{\sqrt{(u^2-b^2)(u^2-d^2)}}=\frac1bK\Bigl(\frac db\Bigr)\qquad(b>d\ge0)$$
给出闭式。

**(iii)** $c\to0^-$：$D\to a$，$k\to0$，$K\to\frac\pi2$，$u_+\to a$，故 $T\to\frac{\pi/2}{2\pi\alpha a}=\frac1{4\alpha a}$。
$c\to-\infty$：$D\sim2\sqrt{|c|}$，$u_+\sim\sqrt{|c|}$，$1-k^2=\frac{4aD}{(D+a)^2}$，由 $K(k)\sim\log\frac4{\sqrt{1-k^2}}$ 得 $K\sim\log\frac{2(D+a)}{\sqrt{aD}}\sim\frac14\log|c|+O(1)$，故 $T\sim\frac{\log|c|}{8\pi\alpha\sqrt{|c|}}\to0$。单调性：$K$ 随 $|c|$ 仅对数增长而 $u_+$ 按 $\sqrt{|c|}$ 增长。∎

**数值核对**：
- 闭式 vs 数值求积（代换 $u=u_+/\sin\psi$ 去掉端点奇性与无穷上限）：$a=4\pi$ 与 $8\pi$、$c=-1,-10^2,-10^4,-10^6$ 共八组，**相对差 $\le6.3\times10^{-13}$**。
- $\lim_{c\to0^-}T=\frac1{4a}$：四个 $\lambda$ 处差 $\le8\times10^{-11}$。
- 严格单调递减：四个 $\lambda$ 各七个 $c$ 值全部满足。
- 渐近式：$c=-10^4,-10^6,-10^8,-10^{10}$ 处 $T\big/\bigl(\tfrac{\log|c|}{8\pi\sqrt{|c|}}\bigr)=0.749,\,0.834,\,0.876,\,0.901$（缓慢趋 $1$，次阶为 $O(1/\log|c|)$）。

> ★ **定理 2(ii) 的结构意义**：**经典流在有限时间跑到无穷**——这正是 `S-HERMITE-DEFICIENCY`（亏指数 $(4,4)$，`CCM24-ALG` 只给出对称算子）的**经典对应**。语料此前把「需要边界条件」当成一个技术麻烦；它其实是这个符号的经典动力学的直接后果。**而且正是这个反射条件才制造出周期轨道**——prolate 算子的周期轨道**不是自带的，是边界条件造出来的**，因而它们的周期由符号唯一决定，没有可调余地。

---
