# 多项式增长的自然检测：原残差的确定幂增益




完整证明与作者自查已完成，状态为 `proved_pending_review`、`proof_completion: complete`、`audit_status: author_self_checked`；辅助证明作者参与构造，不属于独立数学复核。[版本记录](../reviews/source-review-provenance.json)与[作者自查](../reviews/source-review-provenance.json)记录贡献、来源及边界。



## 1. 对象、前件与精确结果

沿用普通 $dx$ 偶空间上的完整算子 $A=A_\lambda^+$、原 $0/4$ prolate 候选 $b=q_\lambda/\|q_\lambda\|_2$、原 Rayleigh 中心 $\rho_b$，以及
$$
a=\log\lambda,\qquad c=2\pi\lambda^2,\qquad
r_b=(A-\rho_b)b,\quad R_b=\|r_b\|_2,
\quad \beta_b=\beta_\lambda/\|q_\lambda\|_2\asymp\lambda^5e^{-c}.
$$

除同版本已证的实际源与完整作用估计外，本命题使用 OpenAI 已证明的无条件 **Quasi-RH 定理**：每个非平凡零点满足 $\Re\rho\le7/8$。下文只由它推出明确的素数计数误差；不使用 Weil 正性、RH 或它们的等价命题。该外部定理的固定原文与使用范围见 [Weil–Sonin 来源](../../SOURCES.md#scope)；本稿负责以下计数误差推导。

一次固定

$$
\varepsilon=1/1024,\qquad U=\lambda^\varepsilon,
\quad n_*=\lfloor\lambda^{1/2}\rfloor,
\quad h_\lambda=\sum_{n=2}^{n_*}\frac1n\sim a/2,
\quad x_n=a-\log n,\quad \tau=c^{-2}.
$$

$$
J(u)=J_0(\sqrt{2u}),\quad C_U=-\int\psi_U(u)J(u)\,du\asymp U^{1/4}.
$$
令

$$
e_n(x)=\frac c{\sqrt2}
\{\psi_U(c^2(x-x_n))+\psi_U(c^2(-x-x_n))\},
\qquad
w_\lambda=h_\lambda^{-1/2}\sum_{n=2}^{n_*}n^{-1/2}e_n(x),
\quad \mathcal E_\lambda=\operatorname{span}\{e_n:2\le n\le n_*\}.
$$

**命题。** 对所有充分大的实参数 $\lambda$，这些是真实普通强域中的单位测试，$e_n$ 相互正交，且

$$
\frac{|\langle w_\lambda,r_b\rangle|^2}
 {\beta_b^2\lambda^{-3}a^3C_U^2}
\longrightarrow \frac{(1-\varepsilon/4)^2}{4\pi^2},
\qquad
\frac{\|P_{\mathcal E_\lambda}r_b\|_2^2}
 {\beta_b^2\lambda^{-3}a^3C_U^2}
\longrightarrow \frac{(1-\varepsilon/4)^2}{4\pi^2}.
$$
特别存在只依赖固定输入的 $c_*,C_*>0$，使

$$
R_b\ge c_*\lambda^{7/2+\varepsilon/4}a^{3/2}e^{-c},
\qquad
\frac{M_\lambda}{R_b}\le C_*\lambda^{4/3-\varepsilon/4}a^{-3/2},
\quad M_\lambda=C_{RB}\lambda^{29/6}e^{-c}.
$$

audit_three 的 $U=a^{1/64}$ 只给 $a^{1/256}$ 增益；本命题给确定的 $\lambda^{1/4096}$ 增益。这个变化依赖三项新的机制：真实阈值采用多项式 Bessel Green 控制，除数平均按商重排并保留 $\log\eta$ 主项，以及完整纠正采用普通强范数的测试收缩。仅把 audit_three 的 $U$ 改成 $\lambda^\varepsilon$ 不成立。

## 2. 固定形状与新增的对数矩控制

为使常数依赖可核验，完整列出形状。固定 $\theta,\eta,\zeta$：$0\le\theta,\eta\le1$，$\theta=0$ 于 $u\le1$、$\theta=1$ 于 $u\ge2$；$\eta=1$ 于 $u\le1/2$、$\eta=0$ 于 $u\ge3/4$；$\zeta\ge0$、$\zeta\in C_c^\infty((1/4,1/3))$、$\int\zeta=1$。定义

$$
\chi_U(u)=\theta(u)\eta(u/U),\quad \zeta_U(u)=U^{-1}\zeta(u/U),
\quad \mu_U=\int\chi_UJ,
\quad v_U=\chi_UJ-\mu_U\zeta_U,
\quad \psi_U=-v_U/\|v_U\|_2.
$$

audit_three 已在所有 $U\ge16$ 上证明
$$
\int\psi_U=0,\quad\|\psi_U\|_2=1,\quad
\operatorname{supp}\psi_U\subset[1,3U/4],\quad
|\mu_U|\le CU^{1/4},\quad\|v_U\|_2\asymp U^{1/4},\quad C_U\asymp U^{1/4},
$$

$$
\|\psi_U\|_1\le\sqrt U,
\quad\|\psi_U\|_\infty+\|\psi_U'\|_\infty+\|\psi_U''\|_\infty\le CU^{-1/4},
\quad\int u^k|\psi_U|\le U^{k+1/2}\quad(k=0,1,2).
$$
常数仅依赖三个固定截断和固定阶 Bessel 界，不依赖 $\lambda$。


$$
|\psi_U(u)|\le C U^{-1/4}u^{-1/4}\mathbf1_{[1,3U/4]}(u)
+C U^{-1}\mathbf1_{[U/4,U/3]}(u),
\qquad \int\frac{|\psi_U(u)|}{u}\,du\le CU^{-1/4}.
$$
并且

$$
\int\psi_U(u)J(u)\log u\,du=-C_U\log U+O(C_U).
$$
确实，把 $\log u$ 写成 $\log U+\log(u/U)$。主部的绝对值至多
$$
CU^{-1/4}\int_1^{3U/4}u^{-1/2}|\log(u/U)|du\le CU^{1/4}.
$$

## 3. 允许前件的明确算术后果与新的除数平均

### 3.1 从 Quasi-RH 到所需的计数误差

记 $\Psi(x)=\sum_{d\le x}\Lambda(d)$。使用标准截断显式公式：若 $x\ge2$ 是半整数且 $2\le T\le x$，则

$$
\Psi(x)=x-\sum_{|\Im\rho|\le T}\frac{x^\rho}{\rho}
+O\left(\frac{x\log^2x}{T}\right).
$$
同一标准零点估计给高度 $[k,k+1]$ 中零点数为 $O(\log(2+k))$，所以 $\sum_{|\Im\rho|\le T}|\rho|^{-1}=O(\log^2(2+T))$。这些无条件输入可核对 Angel Kumchev 的作者讲义 *The Distribution of Prime Numbers* (Spring 2005), Corollary 2.20 与 Theorem 2.22，印刷页 33、35，URL：<https://tigerweb.towson.edu/akumchev/distributionofprimesnotes.pdf>。本次记录已实际读取相应定理及其证明，未将 DLMF 的定性 PNT 引用作定量误差来源。

取 $T=x$；由 $\Re\rho\le7/8$，得到 $\Psi(x)=x+O(x^{7/8}\log^2x)$。任意实 $x$ 与相邻半整数之间至多跨过一个整数，$\Lambda(n)\le\log n$，故同一估计扩展到所有实 $x\ge2$。放宽指数后，存在固定 $C$ 使

$$
|\Psi(x)-x|\le Cx^{15/16}\quad(x\ge2).
$$

### 3.2 保留调和次主项的平均

设 $N\ge2$，$A\ge1$，$P\delta\ge4$，$K=PN$，$F\in C_c^1((\delta/2,2A))$ 可为复值。令 $D_N(k)=\sum_{d\mid k,d>N}\Lambda(d)$。则

$$
\begin{aligned}
\frac1K\sum_{k\ge1}D_N(k)F(k/K)
={}&\int_0^\infty F(\eta)(\log P+\log\eta+\gamma_E)d\eta+\mathcal E,\\
|\mathcal E|\le{}&C\left\{
A N^{-1/16}(\|F\|_\infty+\|F'\|_1)
+\frac{\|F\|_1}{P\delta}\right\}.
\end{aligned}
$$

**证明。** 有限双和按商 $m=k/d$ 排列：
$$
\frac1K\sum_{m\le2AP}\int_{(N,\infty)}F(mx/K)d\Psi(x).
$$
$$
\frac CK\sum_{m\le2AP}(K/m)^{15/16}
\left\{(m/P)^{15/16}|F(m/P)|+
\int_{m/P}^{2A}\eta^{15/16}|F'(\eta)|d\eta\right\}.
$$
花括号至多 $(2A)^{15/16}(\|F\|_\infty+\|F'\|_1)$；再用
$\sum_{m\le2AP}m^{-15/16}\le C(AP)^{1/16}$ 得第一项误差。
主积分精确为
$$
\sum_{m\ge1}\frac1m\int_{m/P}^\infty F(\eta)d\eta
=\int_0^\infty F(\eta)H_{\lfloor P\eta\rfloor}d\eta.
$$
支撑上 $P\eta\ge P\delta/2\ge2$，且
$H_{\lfloor y\rfloor}=\log y+\gamma_E+O(1/y)$，得第二项误差。这也证明所有常数对实 $N,P$ 和移动形状的所述范数统一。证毕。


## 4. 完整频率核的对数矩：真实主系数会改变

沿用原层形状与源 Fourier 约定：

$$
P_0(t)=(1-t)^3(1-5t),\quad
\Pi^\flat(\eta)=2\int_0^1P_0(t)e^{-2\pi i\eta t}dt,
\quad B(\eta)=-\frac{i}{\pi\eta}e^{-i\pi/\eta}-\Pi^\flat(\eta),
\quad \Psi_U(\eta)=\int\psi_U(u)e^{-iu\eta/(2\pi)}du.
$$
原文 `npf:kernel-value` 给

$$
\Re\int_0^\infty B(\eta)\Psi_U(\eta)d\eta=C_U.
$$
新的精确对数估计是

$$
\Re\int_0^\infty B(\eta)\Psi_U(\eta)\log\eta\,d\eta
=-\frac12 C_U\log U+O(C_U).
$$

先处理振荡首项。对固定 $u>0$，设
$$
I_0(u)=\Re\int_0^\infty-\frac{i}{\pi\eta}
 e^{-i\{\pi/\eta+u\eta/(2\pi)\}}d\eta,
\quad
I_1(u)=\Re\int_0^\infty-\frac{i\log\eta}{\pi\eta}
 e^{-i\{\pi/\eta+u\eta/(2\pi)\}}d\eta.
$$
两端都是通常的振荡反常积分；在无穷端对线性相位一次分部，在零端先置 $z=1/\eta$ 再分部，给存在性和在 $u$ 的每个正紧区间上的一致收敛。对数振幅尾界增加 $1+|\log\eta|$，仍趋零。

原 Laplace/Fourier 证明蕴含 $I_0(u)=-J(u)$。先核对无对数的层项确实实配对为零：对 $s>0$，
$$
\Re\int_0^\infty e^{-s\eta}\Pi^\flat(\eta)e^{-iu\eta/(2\pi)}d\eta
=2\int_0^1P_0(t)\frac{s}{s^2+(2\pi t+u/(2\pi))^2}dt\longrightarrow0.
$$
收敛在 $u$ 的每个正紧区间上一致，且 $\Pi^\flat\Psi_\psi$ 对任意光滑正紧支 $\psi$ 可积，故层项的实配对为零；这也正是原 `npf:kernel-value` 证明中 Fourier 支撑不交的结论。为排除把零均值测试等式不当提升为点值等式的风险，可完全说明下一步：原 `npf:laplace-identity` 与上述层项消失，证明任意正紧支零均值测试与 $I_0+J$ 配对为零；上述局部一致尾界使 $I_0$ 连续，所以 $I_0+J$ 是常数。置 $\eta=\sqrt{2\pi^2/u}\,t$ 后相位成为 $\sqrt{u/2}(t+t^{-1})$。在 $1/2\le t\le2$，去掉 $|t-1|\le u^{-1/4}$ 后分部，而保留的区间直接估长；在 $t\ge2$ 直接分部，$t\le1/2$ 用 $t\mapsto1/t$，得到 $I_0(u)=O(u^{-1/4})$。Bessel 能量同样给 $J(u)=O(u^{-1/4})$，故该常数为零。

现在作精确变量代换 $\eta\mapsto(2\pi^2/u)/\eta$。它交换两个相位项，保留 $d\eta/\eta$，并把 $\log\eta$ 改成 $\log(2\pi^2/u)-\log\eta$。由于两端反常极限分别存在，没有任何对称截断假设。于是

$$
I_1(u)=\tfrac12\log(2\pi^2/u)I_0(u)
=-\tfrac12\log(2\pi^2/u)J(u).
$$

还须保留层项。对 $v>0$，由
$$
\int_0^\infty e^{-(s+iv)\eta}\log\eta\,d\eta
=\frac{-\gamma_E-\log(s+iv)}{s+iv}\quad(s>0)
$$
令 $s\downarrow0$ 得 Abel 恒等式
$$
\lim_{s\downarrow0}\int_0^\infty e^{-s\eta}\cos(v\eta)\log\eta\,d\eta=-\frac\pi{2v}.
$$
这个 Laplace 等式也可由 $\int e^{-z\eta}\eta^{\alpha-1}d\eta=\Gamma(\alpha)z^{-\alpha}$ 在 $\alpha=1$ 微分得到，其积分在 $s>0$ 时绝对收敛。因为 $v=2\pi t+u/(2\pi)\ge u/(2\pi)>0$，对 $0\le t\le1$ 一致，故

$$
L_P(u):=\Re\operatorname*{Abel}\int_0^\infty
\Pi^\flat(\eta)e^{-iu\eta/(2\pi)}\log\eta\,d\eta
=-\pi\int_0^1\frac{P_0(t)}{2\pi t+u/(2\pi)}dt,
\quad |L_P(u)|\le C/u.
$$


## 5. 真实阈值的多项式误差

这里记录辅助证明作者给出的完整机制，取代 audit_three 的 $e^{2U}$。保持实际模态 $j=0,4$，$G_j=g_j/\beta_j$，真实微分特征值 $\vartheta_j=O(c)$。置
$$
\Gamma_j(v)=G_j(\lambda(1+v/c^2)),\qquad
\Gamma_j(0)=\kappa_j,\quad |\kappa_j|\le1,\quad |\kappa_j-1|\le C/c.
$$
原整个 Fourier 源与微分方程给

$$
[v(2+v/c^2)\Gamma_j']'
+[(1+v/c^2)^2-\vartheta_j/c^2]\Gamma_j=0.
$$
令 $t=\sqrt{2v}$、$H(t)=\Gamma_j(t^2/2)$、$p(t)=1+t^2/(4c^2)$，直接微分得

$$
H''+t^{-1}H'+H=-q_1H'-q_0H,
\quad q_1=\frac{t}{2c^2p},\quad
q_0=\frac{3t^2/(4c^2)+t^4/(4c^4)-\vartheta_j/c^2}{p}.
$$
在 $0\le t\le c$ 上，$|q_1|\le Ct/c^2$、$|q_0|\le C(c^{-1}+t^2/c^2)$。原 Sonin 量
$$
G_j^2+(D/Q_j)(G_j')^2\le1,
\quad D=\xi^2-\lambda^2,\quad Q_j=(2\pi\lambda)^2\xi^2-\vartheta_j
$$
在 $\xi=\lambda(1+t^2/(2c^2))$ 给 $|H|\le1,|H'|\le C$；这里 $D\ge\lambda^2t^2/c^2$、$Q_j\le Cc^2$、$d\xi/dt=\lambda t/c^2$。因而实际方程右端满足

$$
F(t):=-q_1(t)H'(t)-q_0(t)H(t),\qquad
|F(t)|\le C\{c^{-1}+(t+t^2)/c^2\}.
$$
这一步控制实际解，而不是用未知误差递推。

为了自含控制 Green 核，令 $J_0(t)$ 为正则 Bessel 解。其幂级数在 $[0,1]$ 给 $J_0\ge3/4$，故可在 $(0,1]$ 定义
$$
Y(t)=J_0(t)\int_1^t\frac{ds}{sJ_0(s)^2},
\quad J_0Y'-J_0'Y=1/t.
$$
有 $Y(t)=\log t+O(1),Y'(t)=O(1/t)$；由 $t=1$ 的普通初值延拓到全部 $t\ge1$。对 $Z=J_0,Y$，$z=\sqrt t Z$ 满足
$$
z''+(1+1/(4t^2))z=0,
\quad [z'^2+(1+1/(4t^2))z^2]'=-z^2/(2t^3)\le0.
$$
所以 $|J_0|+|Y|+|J_0'|+|Y'|\le Ct^{-1/2}$ 于 $t\ge1$。正则 Green 核
$$
K(t,s)=s\{J_0(s)Y(t)-Y(s)J_0(t)\}
$$
满足 $|K(t,s)|\le C\sqrt{s/t}$ 于 $1\le s\le t$；于 $0<s\le1\le t$，界为 $Cs(1+|\log s|)t^{-1/2}$；于 $0<s\le t\le1$，界为 $Cs(1+|\log s|+|\log t|)$。

实际正则变分公式为
$$
H(t)-\kappa_jJ_0(t)=\int_0^tK(t,s)F(s)ds.
$$

$$
\sup_{0\le v\le U}|\Gamma_j(v)-J_0(\sqrt{2v})|
\le C\left\{\frac{1+\sqrt U}{c}+\frac{1+U^{3/2}}{c^2}\right\}
\quad(1\le U\le c^2/8).
$$

完整纠正正频源始终是
$$
s_\lambda(\xi)=\mathbf1_{\xi>\lambda}
\left\{\sum_{j=0,4}e_jG_j(\xi)-\widehat p_\lambda^\flat(\xi)-\gamma_\lambda\widehat j_\lambda(\xi)\right\},
\quad\sum e_j=1,\quad\sum|e_j|\le2.
$$
令 $v=c^2(e^{u/c^2}-1)$，则 $v\le2u$、$|\sqrt{2v}-\sqrt{2u}|\le Cu^{3/2}/c^2$；$|J_0'|\le1$，并且 $|\widehat p^\flat|\le C\lambda^{-3}$、$|\gamma\widehat j|\le C\lambda^{-3}$ 在实际尾上最终成立。故
$$
\sup_{0<u\le U}|e^{u/(2c^2)}s_\lambda(\lambda e^{u/c^2})-J(u)|
\le C\{(1+\sqrt U)/c+(1+U^{3/2})/c^2+\lambda^{-3}\}.
$$
用 $\|\psi_U\|_1\le\sqrt U$ 得真正需要的阈值测试误差

$$
E_B:=\left|\int\psi_U(u)[e^{u/(2c^2)}s_\lambda(\lambda e^{u/c^2})-J(u)]du\right|
\le C\{U\lambda^{-2}+U^2\lambda^{-4}+\sqrt U\lambda^{-3}\}.
$$

## 6. 实际移动素数源：每项预算和精确首项

自然测试泛函为
$$
\mathfrak M_n(F)=\sqrt{n/\lambda}\int\psi_U(u)F(x_n+\tau u)du,
\qquad \|z\|_w^2=\sum_{n=2}^{n_*}|z_n|^2/n.
$$
原 Poisson 作用给正侧素数测试

$$
\mathcal P_n=t_0\int\psi_U(u)e^{-\tau u/2}
\sum_{k\ge1}D_{N_0e^{\tau u}}(k)s_\lambda(kt_0e^{-\tau u})du,
\quad t_0=n/\lambda,\quad N_0=\lambda^2/n,\quad K_n=\lambda^4/n.
$$
每个素数幂和移动整数端点均保留。


$$
\|F\|_\infty\le C\delta^{-1}\sqrt U,
\quad \|F\|_1\le CA_U\delta^{-1}\sqrt U,
\quad\|F'\|_1\le CA_U\delta^{-3}U^{3/2}.
$$


$$
|\mathcal E|\le C\{\lambda^{-3/32}U^{24}+\lambda^{-2}U^{13}\}.
$$
这里实际指数分别不超过 $43/2$ 和 $25/2$，放宽到 24、13；不是隐含常数随形状任意增长。

其主积分为
$$
(2a+\gamma_E)\Re\int\chi B\Psi_U
+\Re\int\chi B\Psi_U\log\eta.
$$

$$
(2-\varepsilon/2)aC_U+O(C_U).
$$
核两端的绝对误差至多

$$
C\{(a+\log U)U^{3/2}\delta+(a+\log A_U)\sqrt U/A_U\}.
$$
低端使用零均值给 $|\Psi_U|\le CU^{3/2}\eta$，高端使用 $|B|\le C\eta^{-2}$；带 $\log\eta$ 的积分分别增加 $1+|\log\delta|$ 和 $1+\log A_U$。

还必须把实际源送入这条算术平均。audit_three §4 已逐项从实际 WKB 定义证明下列有限 $U$ 估计；这里明确保留前件与节点依赖，不调用其只对 $U=a^{1/64}$ 陈述的结论。

| 真实项 | 对 $\mathcal P_n/a$ 的统一误差上界 | 估计所用的有限参数事实 |
|---|---:|---|
| 真实紧带相位、振幅与平移线性化 | $C\lambda^{-2}U^{27}$ | $\delta\lambda^2\to\infty$；$\Phi_j(\lambda^3\eta)-\omega\lambda^3\eta+\pi/\eta=O(\lambda^{-2}\delta^{-1}+\lambda^{-4}\delta^{-3})$ |
| 移动除数端点 | $C\lambda^{-1}U^{13}$ | $N_0(e^{\tau U}-1)\le CU/(n\lambda^2)<1$；至多两个整数除数，完整尾为 $C\lambda^3/\xi^2$ |
| 真实低频尾及阈值初始条带 | $CU^{3/2}(\delta+\delta^2+\lambda^{-1}+n/\lambda)$ | 原近端导数 $C\lambda^{3/2}(\xi-\lambda)^{-1/2}$、远端 $C\lambda/\xi$、层导数 $C\lambda^{-2}$，零均值先作均值定理 |
| 真实高频尾 | $C\sqrt U A_U^{-1}[1+(1+\log A_U)/a]$ | 完整取消后的源尾 $C\lambda^3/\xi^2$，没有把两端点尾拆开 |
| 原点源纠正的附带项 | $C\lambda^{20}U^2e^{-c}$ | 原 $\gamma_\lambda=O(\lambda^{9/2}e^{-c})$ |

为具体核对低频一行，原三个网格和依次是
$C(\lambda^{-1}+t_0\lambda^{-1/2})$、$C(\delta+t_0\lambda^{-3})$、$C(\delta^2+t_0\delta\lambda^{-3})$；测试只多给 $U\|\psi_U\|_1\le U^{3/2}$。最初条带及移动除数各给 $C\|\psi_U\|_1 a n/\lambda$。因此原 audit_three 中的 $a^{-4}$ 应在此替换为实际的 $n_*/\lambda\le\lambda^{-1/2}$；不能保留旧上界后强行取多项式 $U$。所有需要的位移条件如 $U\lambda^{-3}\ll\lambda^{-2}$ 都由固定 $\varepsilon<1$ 满足。



$$
\sup_{2\le n\le n_*}
\left|\frac{\mathcal P_n}{a}-(2-\varepsilon/2)C_U\right|
\le C\left\{\frac{C_U}{a}
+\frac{\lambda^{-3/32}U^{24}}a
+U^{-5/2}+\lambda^{-1}U^{30}
+U^{3/2}\lambda^{-1/2}+\lambda^{21}U^2e^{-c}\right\}.
$$
右侧除以 $C_U$ 后趋零；例如最紧的算术幂预算为 $-3/32+24/1024=-72/1024<0$。频带替换时的对数权已由 $\log U=\varepsilon a$ 吸收，而不是被错误地当成 $O(1)$。

## 7. 反射、全纠正、双极点与原中心

反射素数测试是
$$
\mathcal R_n=\int\psi_U(u)e^{\tau u/2}
\sum_{k\ge1}D_{ne^{-\tau u}}(k)s_\lambda(k\lambda e^{\tau u}/n)du.
$$

$$
\mathcal R_n=-\Lambda(n)C_U+O\{aE_B+\sqrt U(n/\lambda)a^2+\lambda^{20}U^2e^{-c}\}.
$$
近端至少距离 $\lambda/n\ge\lambda^{1/2}$，故原近端包络 $C\lambda^{-1}(n/r)^{1/4}$ 对新节点范围仍有效；源平移是向外，且 $U\tau\ll1/n$。由 $\sum_{n\le n_*}\Lambda(n)^2/n\le Ca^2$，

$$
\|\mathcal R\|_w
\le C\{aC_U+a^{3/2}E_B+\sqrt U a^2\lambda^{-1/2}
+\lambda^{21}U^2e^{-c}\}
=o(a^{3/2}C_U).
$$

外部阿基米德项和第二个负极点必须先精确合并；原 `npf:arch-pole-kernel` 的正、反射自然测试依次不超过
$$
C\sqrt U\,a n^3/\lambda^6,\qquad C\sqrt U\,a/(\lambda n^2).
$$
第一个负极点的完整实际矩为 $O(\lambda^{-2})$，自然测试不超过 $C\sqrt U\lambda^{-2}$。加权平方求和后这些项均为 $o(a^{3/2}C_U)$。两个极点均保留，未依赖单独的不可积尾。

对于完整目标纠正，避免 audit_three 的粗局部测试损失 $\sqrt U/a$。原残差论文 `corr:uncentered-identity` 及 `corr:layer-action` 已证明同一个强作用纠正

$$
d_\lambda=P_+\{A h_{p_\lambda^\flat}+\gamma_\lambda A h_{j_\lambda}\},
\qquad\|d_\lambda\|_2\le C\lambda^{-3/2}H_\lambda^{3/2},\quad H_\lambda\asymp a.
$$
其完整证明在 `app:correction`，包含全部整数/有理移位重合、原窗口、阿基米德项和两极点；本次记录已直接读取。由于正侧测试区间互不相交、$F$ 为偶函数、$\|\psi_U\|_2=1$，Cauchy–Schwarz 给

$$
\|\mathfrak M(F)\|_w\le\frac c{\sqrt{2\lambda}}\|F\|_2.
$$
因此 $\|\mathfrak M(d_\lambda)\|_w\le Ca^{3/2}=o(a^{3/2}C_U)$。没有从小源范数直接推断其强作用小。

最后保留原 Rayleigh 中心。audit_three §5 已量化原像的连续变差和至多一个反射跳变，从零均值推出
$$
\|\mathfrak M(q_\lambda)\|_w
\le C\sqrt a\{U^{3/2}\lambda^{-1/2}+\sqrt U\,\beta_\lambda\}.
$$
其前件仅为 $nU\tau<1$、$U/(n\lambda^2)<1$、测试位于原窗口内部，新节点满足这些条件。用原强作用已证的 $|\rho_b|/\beta_\lambda\le C\lambda^{-1/6}$，故中心测试界为

$$
\left\|\mathfrak M\left(\frac{\rho_b}{\beta_\lambda}q_\lambda\right)\right\|_w
\le C\sqrt a\{U^{3/2}\lambda^{-2/3}
+\sqrt U\,\beta_\lambda\lambda^{-1/6}\}
=o(a^{3/2}C_U).
$$
没有更换中心，也没有把中心当成未证明的 Gaussian 小量。


完整实际中心恒等式为
$$
T_\lambda:=\frac{Aq_\lambda-\rho_bq_\lambda}{\beta_\lambda}
=P_+\mathcal X\mathcal S_\lambda s_\lambda+d_\lambda
-\frac{\rho_b}{\beta_\lambda}q_\lambda,
\qquad r_b=\beta_bT_\lambda.
$$

$$
\left\|\mathfrak M(T_\lambda)
-(1-\varepsilon/4)aC_U\mathbf1\right\|_w
=o(a^{3/2}C_U).
$$

节点之间的最小距离至少固定倍数 $n_*^{-1}$，而每个测试宽度不超过 $U\tau\ll n_*^{-1}$。又 $x_{n_*}\ge a/2$，正、反射支撑分开并严格位于 $I_a$ 内。故 $e_n$ 是实际普通正交单位向量，光滑紧支保证其属于原强域；$\|w_\lambda\|_2=1$。

普通投影系数的精确换元为

$$
\langle e_n,T_\lambda\rangle
=\frac{\sqrt2}{c}\sqrt{\lambda/n}\,\mathfrak M_n(T_\lambda).
$$
$$
\beta_b^2\frac{2\lambda}{c^2}
(1-\varepsilon/4)^2a^2C_U^2h_\lambda\{1+o(1)\}.
$$

| 作者自查项 | 结果 |
|---|---|
| 与 audit_three 的不同之处 | 除增长尺度外，重排算术平均、保留并计算 $\log\eta$、改真实 Green 控制、改节点范围和完整纠正估计；不是重复计数 |
| 主项符号与常数 | 首核为 $-J$；$\int\psi J=-C_U$；对数核给 $-\frac12C_U\log U$；素数偶化再乘 $1/2$；$h/a\to1/2$ |
| 真实算术对象 | 所有素数幂、移动整数碰撞、反射、目标层、原点修正、双极点及原 Rayleigh 中心均在式中 |
| 极限顺序 | $U,\delta,A_U,n_*$ 同时依赖 $\lambda$；各误差显式验证，不以先固定参数的定理直接替代 |


### 本稿直接读取范围

承重原文入口：audit_three有限参数预算、[唯一残差论文](../papers/strong-residual.tex)。下列TeX引用使用真实label；不另造网页锚点。

- audit_three 唯一 owner `direction/growing-source-tests.md` 全文，尤其全部有限 $U$ 依赖、移动除数碰撞、原中心与普通归一化。
- 唯一残差 TeX 的 `sharp:normalized-input`—`sharp:target-corrections`、`corr:layer-action`—`corr:centered-identity`、`npf:source-bounds`—`npf:projection-coefficient`（包括核、完整反射和所有纠正）、`app:correction` 全证。
- Kumchev 作者讲义 Corollary 2.20、Theorem 2.22 及其证明的具体原文。
