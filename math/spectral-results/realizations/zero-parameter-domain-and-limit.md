# 零参数的确定定义域、扩张无关极限与参数拓扑

> 本文保留独立提取包的完整数学论证。旧稿标题中的 THM/THM-COND 是包内证明类型；2026-10-10 的新上下文子代理复核范围及更正见[准入记录](../../sources/audits/semilocal-extracts/accepted-content.md)与[更正记录](../../sources/audits/semilocal-extracts/corrections.md)。它们不是外部同行评议；本次整理没有认证新数值或补足实际有限位前件。原稿及来源版本见[来源登记](../../sources/audits/semilocal-extracts/source-record.md)。
## CLAIM / HYP：固定载体及表达式

固定有限地方集 $S$，在 $\ell^2(\mathbb N_0)$ 使用规范 Jacobi 链 $J_S$、次数算子 $Ne_n=ne_n$，初始域 $c_{00}$。概率谱测度 $\mu_S$ 为正、非原子且全支撑；有限 Euler 权与无穷位 Gamma 权双侧可比。因此对某个 $a>0$，

$$
\int e^{a|s|}(1+s^4)\,d\mu_S(s)<\infty.
$$

复用矩确定性及正交多项式谱变换 $U_S$。在 $c_{00}$ 上设

$$
W_\lambda=-J_S^2+\rho(4N+1)-\tfrac14,
\qquad \rho=2\pi\lambda^2.
$$

**DEP / SOURCE。** `A-MOMENTS-LATTICE THM` 和 `CCMq24-C4.2 THM` 给出固定载体；`S-HERMITE-DEFICIENCY THM`、`A-PR-ARCHIMEDEAN THM` 仅作经典背景。SJW 附录 F:537–581，H:90–315、316–672、756–833 是本稿原文定位。精确块渐近另见[渐近门](jacobi-asymptotic-gates.md)，不预设一般正参数已分类。

<a id="z1"></a>

## Z1 — CLAIM：$W_0$ 的图核心与唯一实现（THM）

**HYP。** 使用上述测度；$W_0$ 初始作用在多项式谱像上。

**PROOF。** 令 $\nu=(1+s^4)\mu_S$。若 $g\in L^2(\nu)$ 与所有多项式正交，复测度 $d\omega=\overline g\,d\nu$ 有限。由 Cauchy–Schwarz，$\int e^{b|s|}\,d|\omega|<\infty$ 对 $2b<a$ 成立，故
$F(z)=\int e^{zs}\,d\omega(s)$ 在 $|\Re z|<a/2$ 全纯，可逐项求导。各阶导数 $F^{(n)}(0)=0$，解析唯一性给出 $F\equiv0$。在虚轴上得到有限测度的 Fourier 变换为零，唯一性推出 $\omega=0$、$g=0$。因此多项式在 $L^2(\nu)$ 稠密。

乘子 $M_{-s^2-1/4}$ 的图范数为

$$
\|f\|^2+\|(-s^2-\tfrac14)f\|^2
=\int\bigl(1+(s^2+\tfrac14)^2\bigr)|f(s)|^2\,d\mu_S,
$$

它与 $L^2(\nu)$ 范数等价。故多项式是这个自伴乘子的图核心，初始 $W_0$ 本质自伴，闭包及域为

$$
U_SW_0U_S^{-1}=M_{-s^2-1/4},\qquad
U_SD(W_0)=\{f:(s^2+\tfrac14)f\in L^2(\mu_S)\}.
$$

偶、奇投影在图范数中收缩且保持多项式，故两宇称各自也有多项式图核心。

**CHECK。** 普通 $L^2$ 的多项式稠密不足以代替上面的图稠密；证明使用的是含 $s^4$ 的加权测度。Fourier 唯一性是标准有限测度定理，不涉及计算证书。

<a id="z2"></a>

## Z2 — CLAIM：零参数谱和预解（THM）

**HYP。** Z1 的全支撑、非原子测度。

**PROOF。** 乘子 $-s^2-1/4$ 的本质值域为 $(-\infty,-1/4]$，因此

$$
\sigma(W_0)=\sigma_{\mathrm{ess}}(W_0)=(-\infty,-\tfrac14],\quad
\sigma_p(W_0)=\varnothing,\quad \|W_0^{-1}\|=4,
\quad E_-(W_0)=I.
$$

一个水平集至多有两个点，不能支持非零 $L^2$ 特征向量。每个谱值的邻域对应正测度非原子集合，可选无限多个正交向量，故谱全属本质谱。任一非实预解在某个有限区间上的乘子绝对值有正下界，该区间的非原子 $L^2$ 无限维；对其正交序列的像不趋于零，预解不紧。

**CHECK。** 连续负谱和负谱投影 $I$ 不给任何正参数真实基态识别。

<a id="z3"></a>

## Z3 — CLAIM：任意逐项扩张的零参数强预解极限（THM）

**HYP。** $\lambda_j\downarrow0$；每个 $A_j$ 是同一固定 Hilbert 空间上初始 $W_{\lambda_j}|_{c_{00}}$ 的自伴扩张。边界参数可以任意随 $j$ 变化，不要求可测或连续。扩张的存在是这个序列的前提。

**PROOF。** 对 $u\in c_{00}$，$A_ju=W_0u+\lambda_j^2Vu$，其中 $Ve_n=2\pi(4n+1)e_n$，$Vu$ 为固定有限向量。对 $y=(W_0-i)u$，

$$
(A_j-i)^{-1}y-u=(A_j-i)^{-1}(W_0-A_j)u\longrightarrow0,
$$

因为 $\|(A_j-i)^{-1}\|\le1$。Z1 的核心性说明 $(W_0-i)c_{00}$ 在 Hilbert 空间稠密；一致预解界把收敛延伸至所有 $y$。故 $A_j\to W_0$ 强预解。预解恒等式给出所有非实点的强收敛。

强预解还推出 $E_-(A_j)\to I$ 强算子：对固定向量，$C_0$ 泛函演算给出其谱测度的紧支撑连续测试函数收敛。极限测度总质量等于向量范数平方；用一个足够大的紧区间和等于 1 的连续截断，得到谱质量的紧性，再在 0 附近用连续函数夹逼半轴指标。Z2 给出 $E_{W_0}(\{0\})=0$，夹逼误差趋零。先得投影的弱收敛；投影的恒等式及极限 $I$ 给出范数逐向量收敛。

**CHECK / OPEN。** 这里不要求所有 $A_j$ 有共同完整域，只有共同初始核心。结论因此不能选择正参数边界角；也不含预解范数、投影范数、秩或迹范数控制。Sonin 投影强趋于 $I$ 的角度界与嵌套/稠密证明另在[Sonin 稿 S6](sonin-boundary-and-metric.md)完成，不能仅由两个 cutoff 强趋于 0 推出。

<a id="z4"></a>

## Z4 — CLAIM：预解范数加零点间隙不控制整个负半轴（THM）

**HYP。** 在 $\ell^2(\mathbb N)$ 上，$Ae_k=-ke_k$，$A_ne_n=+ne_n$，$A_ne_k=-ke_k$（$k\ne n$），公共域为 $\sum k^2|u_k|^2<\infty$。

**PROOF。** 都是自伴对角算子，且

$$
\|(A_n-i)^{-1}-(A-i)^{-1}\|=\frac{2n}{n^2+1}\to0.
$$

所有谱一致避开 $(-1/2,1/2)$，但
$E_-(A_n)=I-|e_n\rangle\langle e_n|$、$E_-(A)=I$，因此投影差范数恒为 1。谱从无穷端转移可避开零附近的局部谱隙；例子同时具有投影强收敛。

对经典 distinguished $W_{\lambda,\mathrm{sa}}$，固定 Hermite–Jacobi 酉识别后 Z3 给出 $E_-\to I$ 强算子。[Connes–Moscovici, arXiv:2112.05500v1, Theorem 2.6(iv)](https://arxiv.org/pdf/2112.05500v1) 的全空间结论须补上 even 载体检查：取支撑严格位于 $(-a,a)$ 的非零实偶平滑 $\chi$，令 $u_m=\chi\cos(mx)$。这些向量属于最小测试域；导数型值为 $\frac{m^2}{2}\int(a^2-x^2)\chi^2dx+o(m^2)$，范数平方趋于 $\|\chi\|^2/2$，有界势项不改变其趋于正无穷。因此 even 正谱子空间非零（更正 C11），$\|E_-(W_{\lambda,\mathrm{sa}})-I\|=1$。只提取这个零端点拓扑结论，不重复既有谱流或经典谱分类。

**CHECK。** 抽象例子的范数预解收敛并不声称实际 distinguished 族也范数预解趋于 $W_0$。

<a id="z5"></a>

## Z5 — CLAIM：正参数 distinguished 族没有自动的公共域（THM）

**HYP。** 在经典物理坐标中
$\mathcal W_b=-\partial_x((b^2-x^2)\partial_x)+(2\pi bx)^2$；$D_{\max,b}$ 按分布作用属于 $L^2$ 定义。$a,b>0$、$a\ne b$，$\beta_a=\mathbf1_{[-a,a]}$。

**DEP / SOURCE。** CM v1, §2 的 $\beta_+$ 定义、Lemma 2.5 和 distinguished $L_\beta$ 域；该版本本阶段回读确认 $\beta_a\in D(\mathcal W_{a,\mathrm{sa}})$。SJW H 的变参数域段使用这一具体输入。

**PROOF。** 分布导数为 $\partial\beta_a=\delta_{-a}-\delta_a$。用 $f\delta'_c=f(c)\delta'_c-f'(c)\delta_c$ 或先乘 $f$ 再求导，有

$$
\mathcal W_b\beta_a
=-(b^2-a^2)(\delta'_{-a}-\delta'_a)+(2\pi bx)^2\beta_a.
$$

当 $b\ne a$，非零 $\delta'$ 项不能是 $L^2$，所以 $\beta_a\notin D_{\max,b}$。$b=a$ 时该项消失，且外部域定义确实纳入 $\beta_a$。于是这些实际域彼此不同。“表达式关于 $\lambda$ 光滑”不能代替变参数域的平凡化。

**CHECK。** 这个分布计算不否定经适当参数依赖同构所得的图平凡化；它否定直接使用同一物理完整域的自动论证。

<a id="z6"></a>

## Z6 — CLAIM：图平凡化下的边界预解连续性（THM-COND）

**HYP。** 参数在正参数开区间内，亏指数固定为 $(r,r)$。有固定 Banach 图空间 $\mathcal D$、图同构 $G_t:\mathcal D\to D(T_{\max,t})$，使

$$
G_t,\quad T_{\max,t}G_t,\quad \Gamma_{0,t}G_t,\quad\Gamma_{1,t}G_t
$$

均为范数连续（或 $C^k$、实解析）的有界算子族。$(\Gamma_0,\Gamma_1)$ 为满射普通边界三元组，内积共轭第一变量，Green 式为

$$
\langle T u,v\rangle-\langle u,Tv\rangle
=\langle\Gamma_1u,\Gamma_0v\rangle-\langle\Gamma_0u,\Gamma_1v\rangle.
$$

参考实现 $A_{D,t}=T_{\max,t}|_{\ker\Gamma_{0,t}}$，在 $t_0$ 的某非实 $z$ 处取预解。边界参数 $B_t=B_t^*$ 或 $U_t\in U(r)$ 具有相同路径正则性。

**PROOF。** 作用于固定空间的块算子

$$
\mathcal A_{t,z}d=((T_{\max,t}-z)G_td,\Gamma_{0,t}G_td)
:\mathcal D\to\mathcal H\oplus\mathbb C^r
$$

在 $t_0$ 可逆：先以参考预解解决第一分量，再以亏空间中 $\Gamma_0$ 的同构解决第二分量；唯一性由参考预解性得到。有界逆定理和 Neumann 级数在邻域保持可逆及同样正则性。其两列给出
$R_D(t,z)$、$\gamma_t(z)$；再作用 $\Gamma_1$ 得到 $M_t(z)=\Gamma_1\gamma_t(z)$。Green 式令 $u=R_D(t,z)f$、$v=\gamma_t(\bar z)h$，给出 $\Gamma_1R_D(t,z)=\gamma_t(\bar z)^*$。

写 $u=u_D+\gamma_t(z)x$，在 $\Gamma_1=B_t\Gamma_0$ 域上解边界方程，得到

$$
R_B(t,z)=R_D(t,z)+\gamma_t(z)(B_t-M_t(z))^{-1}\gamma_t(\bar z)^*.
$$

全局 Cayley 规范采用 $(U_t-I)\Gamma_0+i(U_t+I)\Gamma_1=0$。令 $C_t=U_t-I$、$D_t=i(U_t+I)$，相同计算给出

$$
R_U(t,z)=R_D(t,z)-\gamma_t(z)(C_t+D_tM_t(z))^{-1}D_t\gamma_t(\bar z)^*.
$$

非实 $z$ 上自伴性保证所需有限维矩阵可逆；局部图 $U+I$ 可逆时 $B=i(U+I)^{-1}(U-I)$。所有乘子在固定空间上正则，故所选预解在范数中具有同样正则性。实能量上必须另证参考预解与边界分母可逆；不能沿用非实点的结论。

**CHECK / OPEN。** 复全纯参数结论需要整个块系统的可逆全纯延拓，不能把含共轭的 $\gamma(\bar z)^*$ 直接当作复参数全纯函数。实际有限位族的 $G_t$、边界映射及参数域条件未核准。$\lambda=0$ 的边界维数可能改变，不属于固定 $r$ 的这条结论。

<a id="z7"></a>

## Z7 — CLAIM：足以得到负谱投影范数连续的附加门（THM-COND）

**HYP / PROOF。** 下列是三个独立的充分条件。

1. 范数预解连续，并且邻域中所有负谱都在同一 $[-C,-\delta]$。取 $f\in C_c(\mathbb R)$ 在该带为 1，在非负半轴为 0，则 $E_-(A_t)=f(A_t)$；$C_0$ 范数泛函演算给出连续性。
2. 有界变换 $F_t=A_t(1+A_t^2)^{-1/2}$ 范数连续，且零附近有一致谱隙。$\sigma(F_t)$ 也一致避零，在共同谱闭集上以连续函数表示 sign；$E_-=(I-\operatorname{sign}F_t)/2$，得到范数连续。
3. 同一有限闭曲线 $\mathcal C$ 把一簇谱与其余谱分开，曲线上预解范数连续，则
$P_{\mathcal C}(t)=-(2\pi i)^{-1}\int_{\mathcal C}(A_t-z)^{-1}dz$ 范数连续；曲线上预解实解析时投影实解析。

**CHECK。** 第一条的整个负谱有界下端是额外前件。有限曲线只控制该谱簇；穿越零点时负谱分支可跳跃，而包住穿越簇的总投影仍连续。

## OPEN / VALUE：提取完成与实际实现的距离

Z1–Z3 给出一般固定有限地方集的零参数确定域及扩张无关强极限。Z4–Z7 把半轴拓扑、变参数完整域和边界正则性明确分开。它们不完成 `UNVER-C-PROLATE-REALIZATION OPEN` 的原截断收敛，也不完成 `CM22-GAP-TRUNC OPEN`。`S-LCO-SPECTRAL-FLOW THM`、A.5 的 Calkin 及 Hilbert–Schmidt 记录只作已有依赖；本稿没有数值或 THM-CA 输入。

本稿的类型、外部输入和待复核项见[阶段报告](../../sources/audits/semilocal-extracts/extraction-report.md)。

## SOURCE：局部锚点到冻结原文

| 本区锚点 | 原文定位 |
|---|---|
| [Z1](#z1) | SJW:F:537–581；SJW:H:90–206 |
| [Z2](#z2) | SJW:H:90–206 |
| [Z3](#z3) | SJW:H:207–315 |
| [Z4](#z4) | SJW:H:756–833；SJW:H:316–436 |
| [Z5](#z5) | SJW:H:316–436 |
| [Z6](#z6) | SJW:H:437–672 |
| [Z7](#z7) | SJW:H:756–806 |

SJW 的 D–I 为 `paper/appendices/` 中相应字母的整合附录；CODE 为 `code/ccm_finite_S_intervals.py`。完整路径、行段及散列在[锚点清单](../../sources/audits/semilocal-extracts/baseline/extraction-claims.json)逐项给出；代码只读作算法定位，未执行。
