# 真实本征函数正则性与有限窗口 Möbius 源障碍

2026-10-25 整理。保留 GC-A—GC-C 和 C-G 的全部证明。零延拓连续、零边界及每个固定 0<s<1/2 的分数正则性不等于 H1；界不随窗口一致。GC-C 针对每个非零有限窗口 L2 函数的原始逆源，断言其不属于 L2(0,1)。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)
- [multiplicity-regularity.tex](../papers/multiplicity-regularity.tex)


## 来源单元：ground-state-compactness.md，原第 7—15 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 1. 对象及前轮承重接口

令 \(a=\log\lambda\)、\(I_a=(-a,a)\)，记完整算子和型为 \(A_a,q_a\)，谱底为 \(\theta_a\)。所有向量在窗口外零延拓，Fourier 约定为

\[
F(z)=\widehat\psi(z)=\int\psi(x)e^{-izx}dx,
\qquad \|\psi\|_2^2=\frac1{2\pi}\int|F(t)|^2dt.
\]


## 来源单元：ground-state-compactness.md，原第 25—196 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 2. 机制一：真实完整半群给本征函数有界性

### 2.1 阿基米德部分的正 Lévy 表示

写

\[
m_\infty(t)=\Re\psi_\Gamma(1/4+it/2)-\log\pi,
\qquad j(r)=\frac{e^{-|r|/2}}{1-e^{-2|r|}},\quad r\ne0.
\]

digamma 的积分公式给

\[
m_\infty(t)-m_\infty(0)
=\int_{\mathbb R}(1-\cos tr)j(r)dr.
\tag{GC1}
\]

\(j>0\)，近零为 \(1/(2|r|)+O(1)\)，且
\(\int\min(1,r^2)j(r)dr<\infty\)。所以 \(m_\infty-m_\infty(0)\) 是对称 Lévy 指数。全线半群 \(S_t\) 的 Fourier 乘子为 \(e^{-tm_\infty}\)，它保持正性。因为 \(m_\infty(\xi)=\log|\xi|+O(1)\)，当 \(t>1/2\) 时卷积核 \(s_t\) 属于 \(L^2\)，且

\[
\|S_t\|_{L^2\to L^\infty}
\le\|s_t\|_2
=\frac1{\sqrt{2\pi}}\|e^{-tm_\infty}\|_2=:C_t<\infty.
\tag{GC2}
\]

令 \(H_a\) 为阿基米德型在零延拓支撑条件下的 Dirichlet 实现。其 killed 半群满足

\[
|e^{-tH_a}f|\le S_t|\widetilde f|
\quad\text{于 }I_a.
\tag{GC3}
\]

这里只使用正跳跃型的标准 Dirichlet 支配：减去常数 \(m_\infty(0)\) 后是 Markov 型，给定非负源时，Dirichlet resolvent 不超过全线 resolvent。可用正部 \((u_D-u)_+\) 测试两弱方程验证；窗口外 \(u_D=0\le u\)，跳跃能量在正部测试下非负。再由 resolvent 的 Euler 逼近得到 (GC3)。常数平移恢复后两侧同乘 \(e^{-tm_\infty(0)}\)。这里没有对完整 Weil 算子断言正性保持。

### 2.2 全部算术项和极点的绝对卷积支配

写 \(A_a=H_a+V_a\)，其中 \(V_a\) 含全部有效素数幂和极点。在窗口外零延拓后，

\[
|V_af|\le\beta_a*|\widetilde f|,
\]

其中正有限测度可取

\[
\beta_a=
\sum_{2\le n\le e^{2a}}\frac{\Lambda(n)}{\sqrt n}
(\delta_{\log n}+\delta_{-\log n})
+2\cosh(r/2)1_{|r|\le2a}\,dr.
\tag{GC4}
\]

Chebyshev 上界给

\[
B_a:=\beta_a(\mathbb R)
=2\sum_{n\le e^{2a}}\frac{\Lambda(n)}{\sqrt n}+8\sinh a
\le Ce^a,\qquad a\ge1.
\tag{GC5}
\]

**命题 GC-A（完整半群的有界化）。** 对每个 \(t>1/2\)，

\[
\boxed{\quad
\|e^{-tA_a}\|_{L^2(I_a)\to L^\infty(I_a)}
\le C_t e^{tB_a}.
\quad}\tag{GC6}
\]

**证明。** \(V_a\) 是固定窗口上的有界算子，故 Dyson–Duhamel 级数在 \(L^2\) 算子范数下收敛。对第 \(n\) 项取绝对值，逐个使用 (GC3) 与 (GC4)，并以正性去掉中间的窗口投影。全线 \(S_s\) 和 \(\beta_a*\) 都是卷积，故交换且半群时间相加。时间单纯形体积为 \(t^n/n!\)，该项遂被

\[
\frac{t^n}{n!}\,s_t*\beta_a^{*n}*|\widetilde f|
\]

支配。对有限部分和成立的支配可通过 \(L^2\) 收敛子列传至极限；右侧正级数的卷积测度总质量为 \(e^{tB_a}\)。Young 不等式与 (GC2) 得 (GC6)。这避免了把单个短时间半群误当作已经 \(L^2\to L^\infty\) 有界；平滑时间是在每项合并后使用的。证毕。

若 \(A_a\psi=E\psi\)、\(\|\psi\|_2=1\)，则

\[
\|\psi\|_\infty
\le C_t\exp(tE+tB_a).
\tag{GC7}
\]

特别地，单位真基态有 \(\theta_a\le\theta_1\) 对 \(a\ge1\)，取固定 \(t=1\) 得无条件估计

\[
\boxed{\quad\|\psi_a\|_\infty\le C\exp(Ce^a),\qquad a\ge1.\quad}
\tag{GC8}
\]

### 2.3 合法的零边界正则性

令 \(L_\Delta\) 为一维 logarithmic Laplacian，Fourier 符号为 \(2\log|\xi|\)。在固定窗口上，\(H_a-\tfrac12L_\Delta\) 是 \(L^\infty\) 有界扰动。直接理由是两者的近零非对角核相差
\(j(r)-1/(2|r|)=O(1)\)，远离零只需在 \(|r|\le2a\) 上积分，并加有限对角常数；相应范数为 \(O(1+\log(2+a))\)。全部素数移位和极点也作用于 \(L^\infty\)。因此 (GC7) 使真实本征方程成为合法的

\[
L_\Delta\psi=f_{a,E},\qquad
f_{a,E}\in L^\infty(I_a),\qquad \psi=0\text{ 于 }I_a^c.
\tag{GC9}
\]

**命题 GC-B（真实本征函数连续且零边界）。** 每个完整有限窗口本征函数有连续代表，其零延拓属于 \(C(\mathbb R)\)。当 \(d(x)=a-|x|\downarrow0\) 时，

\[
|\psi(x)|\le\frac{C_{a,E,\psi}}{\sqrt{|\log d(x)|}}.
\tag{GC10}
\]

**证明。** 对数型域与该区间的 logarithmic-Laplacian 能量空间一致；(GC7) 及 (GC9) 分别支付有界弱解和有界右端假设。直接应用 Hernández-Santamaría–López Ríos–Saldaña, *Optimal boundary regularity and a Hopf-type lemma for Dirichlet problems involving the logarithmic Laplacian*, [arXiv:2401.18033v2](https://arxiv.org/pdf/2401.18033)，2024-07-03，Theorem 1.1，PDF 第2页。区间满足所需外球条件。证毕。

该原始论文同时说明这种边界尺度很弱；本稿没有由 (GC10) 断言 \(H^1\)，也没有对有符号基态套用该文需要非负性的 Hopf 下界。常数 \(C_{a,E,\psi}\) 不受本稿随 \(a\) 一致控制。

**对锐尾／Agmon 路线的实际判断。** (GC8)–(GC10) 是真本征方程的增量，足以定义点值和端点连续代表，却没有给以原点为中心的质量紧性。半群支配使用的绝对算术预算为 \(e^a\)，其有界化常数为 \(\exp(Ce^a)\)；它没有产生 \(\exp(-\pi e^{2|x|})\) 的空间衰减。上一轮的有符号 IMS 恒等式仍不能得到统一正外区势垒，因完整型的平移近零族确实排除了这种势垒。因此本段尚未支付锐物理包络。

## 3. 机制二：有限窗口 Möbius 逆源不可能在原点属于 L²

对任意非零 \(\psi\in L^2(-a,a)\)，定义

\[
h_\psi(u)=\sum_{n\ge1}\mu(n)(nu)^{-1/2}\psi(\log(nu)),\qquad u>0.
\tag{GC11}
\]

每个 \(u>0\) 只有有限项；\(h_\psi=0\) 于 \(u>e^a\)，且它在任何 \([\eta,e^a]\)、\(\eta>0\) 上属于 \(L^2\)。对上一节的真实本征函数，连续零边界还给 \(h_\psi\in C((0,\infty))\)：经过端点的求和项连续地趋零。

对 \(\Re s>1\)，绝对积分和换序合法，给

\[
\mathcal Mh_\psi(s):=\int_0^\infty h_\psi(u)u^{s-1}du
=\frac{F(i(s-1/2))}{\zeta(s)}.
\tag{GC12}
\]

这里符号已经核对：\(F(i(s-1/2))=\int\psi(x)e^{(s-1/2)x}dx\)。换序的绝对上界为
\(\sum n^{-\Re s}\int_{e^{-a}}^{e^a}|\psi(\log v)|v^{\Re s-3/2}dv<\infty\)。

**定理 GC-C（有限窗口逆源的无条件 L² 障碍）。** 对每个非零 \(\psi\in L^2(-a,a)\)，

\[
\boxed{\qquad h_\psi\notin L^2(0,1).\qquad}\tag{GC13}
\]

**证明。** 假设属于 \(L^2(0,1)\)。Mellin 积分便在 \(\Re s>1/2\) 解析，且对固定实数 \(t\)、\(\varepsilon\downarrow0\)，

\[
|\mathcal Mh_\psi(1/2+\varepsilon+it)|
\le\frac{\|h_\psi\|_{L^2(0,1)}}{\sqrt{2\varepsilon}}+O_{a,t}(1).
\tag{GC14}
\]

由解析延拓，(GC12) 在右半平面成立。因此每个 \(\Re\rho>1/2\) 的 zeta 零点都必须被分子以至少相同重数消去。若 \(\rho=1/2+i\gamma\) 在边界上，而分子未完全消掉其重数，则右侧沿 \(s=\rho+\varepsilon\) 具有至少一阶极点，增长至少为 \(c\varepsilon^{-1}\)，与 (GC14) 矛盾。因此 \(\Re\rho\ge1/2\) 的全部零点及重数都被分子消去。

Riemann–von Mangoldt 公式给高度至 \(T\) 的非平凡零点数为 \(\asymp T\log T\)；函数方程关于 \(\Re s=1/2\) 的对称说明其中至少一半位于闭右半条。于是非零有限指数型整函数 \(F\) 在 \(|z|\le T+1\) 中必须有 \(\gg T\log T\) 个零点，按重数计。但紧支撑 \(L^2\) 给

\[
|F(z)|\le\sqrt{2a}\|\psi\|_2 e^{a|\Im z|},
\]

以任一 \(F(z_0)\ne0\) 为中心应用 Jensen 公式，只可能有 \(O_{a,\psi}(T)\) 个零点，矛盾。证毕。

本结论不假设 RH、NX、偶性或真基态。它不否定上一轮对**非紧支撑极限** \(K\) 的正则源：\(K\) 的变换阶为一而最大型增长为 \(T\log T\)，并非固定有限指数型，恰可以包含全部 zeta 零点。

**可排除的错误路线。** 不能要求每个有限窗口原始 \(h_{\psi_a}\) 都有全域 Schwartz 延拓、Gaussian 上界或有限 \(L^2(0,1)\) 范数。任何正确的源正则提升都必须先取窗口极限、只在远离零的紧集上控制，或明确引入改变原始源的正则化。GC-C 不是“目前未估计”，而是该有限窗口全域要求本身不成立。


## 来源单元：growing-block-capture.md，原第 287—359 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 10. 替代闭合尝试：从真实本征方程取得幂次正则性

仅有对数型能量时，Fourier 尾可以任意缓慢地趋零；因此它不能直接支付 Jackson 逼近。这里使用本征方程，而不是只使用型域。

记 $m(t)=\Theta_\infty(t)$，$J=\langle D\rangle$。由 digamma 渐近，
$m(t)-\log\langle t\rangle$ 为有界函数。对每个 $|s|<1/2$，有与 $a\ge1$ 无关的界
\[
\|P_a\|_{H^s\to H^s}\le C_s,\qquad
\|[m(D),P_a]\|_{H^s\to H^s}\le C_s. \tag{C18}
\]
为说明第二个界并非伪微分边界正则性的隐含假设，给出证明。半直线乘子的第一界在 $0<s<1/2$ 由分数 Hardy 不等式
\[
\int_0^\infty |f(x)|^2x^{-2s}dx\le C_s\|f\|_{\dot H^s}^2
\]
及 Gagliardo 双积分直接得到；负阶由对偶。该 Hardy 不等式可按二进区间 $I_k=(2^k,2^{k+1})$ 证明：局部振荡由区间双积分控制，区间均值的差由相邻区间双积分控制；向 $+\infty$ 望远镜求和后出现比率 $2^{-(1-2s)/2}<1$ 的卷积核，故加权 $\ell^2$ 算子有界。先对紧支撑光滑函数证明，再取闭包。两个半直线乘子之差给 $P_a$，常数不依赖平移。

对固定 $s$，算子族 $F(z)=J^zP_aJ^{-z}$ 在
$|\Re z|<1/2-|s|$ 的任意较窄闭条带上作为 $H^s$ 有界算子族一致有界。确实，虚幂在每个 $H^s$ 上酉，而实部范数正是 $P_a$ 在 $H^{s+\Re z}$ 上的范数。在 Fourier 紧支撑测试向量之间先取弱解析族，再用 Cauchy 估计，得到
$F'(0)=[\log J,P_a]$ 在 $H^s$ 上有界。最后加入有界 Fourier 乘子 $m(D)-\log J$ 的交换子，即得 (C18)。这同时解释为何本证明只消费 $s<1/2$，没有跨越硬截断的临界指数。

写完整算子为
\[
A_a=P_am(D)P_a-S_a+\Pi_a,
\quad S_a=\sum_{2\le n\le e^{2a}}\frac{\Lambda(n)}{\sqrt n}
P_a(\tau_{\log n}+\tau_{-\log n})P_a .
\]
平移在 $H^s$ 上酉，故
$\|S_a\|_{H^s\to H^s}\le C_s(1+a)e^a$。
极点向量 $P_ae^{\pm x/2}$ 的 $H^s$ 范数至多 $C_se^{a/2}$，因而
$\|\Pi_a\|_{H^s\to H^s}\le C_se^a$。
这些估计保留真实素数幂与两个极点，只在最后使用绝对上界。

**定理 C-G（真基态的全局分数正则性）。** 任意固定 $0<s<1/2$，完整单位基态零延拓后满足
\[
\psi_a\in H^s(\mathbb R),\qquad
\|\psi_a\|_{H^s}\le \exp\{C_s(1+a)e^a\},\quad a\ge1. \tag{C19}
\]
此结论无条件，不需要 NX、偶性或简单性。更一般的特征向量，可在右侧指数加入 $C_s|\theta|$。

证明。最粗的型界及 $K$ 试探向量先给
$|\theta_1(a)|\le C(1+a)e^a$。对零延拓本征向量 $g$，压缩本征方程和 (C18) 给分布恒等式
\[
m(D)g=W_ag,
\quad W_a=\theta_1(a)I+S_a-\Pi_a
+(1-P_a)[m(D),P_a],
\quad\|W_a\|_{H^s\to H^s}\le C_s(1+a)e^a. \tag{C20}
\]
从型域出发，上式先在分布意义成立；右边在 $L^2$，从而同时证明 $m(D)g\in L^2$，没有先假定 $g$ 已有 Sobolev 正则性。

令 $Q_T=\mathbf1_{|D|>T}$，取
$T=\exp\{C_s(1+a)e^a\}$，使 $|t|>T$ 上 $m(t)$ 超过 $2\|W_a\|_{H^s\to H^s}$ 及 $2\|W_a\|_{2\to2}$。高频方程为
\[
Q_Tg=(Q_Tm(D)^{-1})W_aQ_Tg
+(Q_Tm(D)^{-1})W_a(1-Q_T)g. \tag{C21}
\]
第一项算子在 $L^2$ 与 $H^s$ 上均为范数至多 $1/2$ 的收缩；第二项属于 $H^s$，范数至多 $T^s/2$。其 Neumann 解在 $H^s$ 中存在，又由 $L^2$ 唯一性等于真实 $Q_Tg$。于是 $\|g\|_{H^s}\le2T^s$，调整常数即得 (C19)。证毕。

这确实将对数正则性提升为所有严格小于 $1/2$ 的幂次正则性，但支付的常数很大。选 $0<t<s<1/2$，先截 Fourier 频率至 $T$，则
\[
\|P_a(g-Q_{\le T}g)\|_{H^t}
\le C_tT^{-(s-t)}\|g\|_{H^s}. \tag{C22}
\]
再在 $[-a,a]$ 上将带限函数的指数核按 $x$ 作 Taylor 截断。因为
$\|\widehat g\mathbf1_{[-T,T]}\|_1\le C\sqrt T$，当次数
$D\ge C aT+C\log((a+T+2)/\varepsilon)$ 时，函数及一阶导数的余项均小于 $\varepsilon/(1+a)^2$；零延拓的 $H^t$ 范数因此也小于 $C_t\varepsilon$。结合 (C19)–(C22)，得到一个完全构造性的普通物理多项式逼近：
\[
\inf_{\deg p\le D}\|g-P_ap\|_{H^t}\le\varepsilon,
\quad
D\le C_{s,t}\exp\{C_{s,t}(1+a)e^a\}\varepsilon^{-C_{s,t}} . \tag{C23}
\]

因此本征方程确实给出了实际 Jackson 型代价，而非“型域可能很慢”的泛泛障碍。但它是普通物理多项式，尚不能代替 $K$ 导数多项式；其已支付次数也远高于 $B/\log B$。下面补上真正导数族的构造性逼近。

