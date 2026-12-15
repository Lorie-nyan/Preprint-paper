# Riemann 核、完整硬截断残差与非唯一性

2026-10-25 整理。完整保留 LM-1—LM-6 及真实重叠的条件边界。硬截断不是原 prolate 候选；小残差没有选定基态。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。


## 来源单元：literature-mechanisms.md，原第 1—366 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

# GAP2：Riemann 核的硬截断、完整算子残差与极限选择

本稿基于 `Lorie-nyan/RH` 的 main 提交 `ec90440859af849f3bae114ef99c3a91bfc1e312`，写于 2026-10-16。它是本次记录数学研究分工的作者稿，完成必要作者自查，没有独立复查。新命题的状态为“本次记录已给出证明，待外部审阅”；GAP2、NX 与 RH 均不登记为已证明。

本稿的直接消费者是 GAP2 主稿的完整算子方向识别步骤，以及“非消失重叠能否代替定量谱隙”的研究步骤。主要结果是：**不经过 prolate 传输定理，Riemann 核的硬截断已给出完整半局部 Weil 算子的双指数小残差**。因此剩下的问题可以精确压缩为这些明确向量对真实基态的重叠，而非候选构造或算子域。

## 1. 原始文献的精确边界

| 文献与本次直接访问版本 | 定位 | 本次消费内容 |
|---|---|---|
| Connes–Consani–Moscovici, *Zeta Spectral Triples*, [arXiv:2511.22755v1](https://arxiv.org/html/2511.22755v1)，2025-11-27；另核对[作者网站排版本](https://alainconnes.org/wp-content/uploads/zeta-spectral-triples-1.pdf) | §3 显式公式与闭型；§7 Lemmas 7.1–7.3；§8 | 完整 Weil 型、Riemann 核与候选极限。§8 仍分别列出 simple-even 与候选逼近真实最低向量两项缺口。 |
| Connes–van Suijlekom, *Quadratic Forms, Real Zeros and Echoes of the Spectral Action*, [arXiv:2511.23257 PDF](https://arxiv.org/pdf/2511.23257) | Theorem 6.1，PDF 第 13 页（页码 12）；§5 有限维结构 | 原定理明确消费简单孤立最低本征值与偶本征函数。其 Fourier 零点结论本身不辨识这些零点为 zeta 零点。 |
| Connes, *The Riemann Hypothesis: Past, Present and a Letter Through Time*, [arXiv:2602.04022v1](https://arxiv.org/html/2602.04022v1) | §§6.4–6.6 | §6.6 再次保留上述两项缺口。页面同时显示 arXiv v1 日期与正文 2026-08-24 日期，故这里只用稳定节号，不推断该页面具有未核实的版本沿革。 |
| Burnol, *Two complete and minimal systems associated with the zeros of the Riemann zeta function*, [原刊页面](https://numdam.org/item/JTNB_2004__16_1_65_0/)，JTNB 16 (2004), 65–94 | 全文标题、摘要与入口；本稿未将其内部技术定理作为证明前提 | 提供 co-Poisson、Sonine 空间与零点取值向量的相关框架。本稿没有把其完备性直接解释成当前完整算子基态唯一性。 |
| Connes–Consani, *Weil positivity and Trace formula, the archimedean place*, [arXiv:2006.13771](https://arxiv.org/abs/2006.13771) | 摘要与原文入口；本稿未调用其内部定理 | archimedean Sonin 压缩及 prolate 修正不能不经证明替代含全部素数幂与极点的方向比较。 |
| Bonami–Demange–Jaming, *Hermite functions and uncertainty principles for the Fourier and the windowed Fourier transforms*, [原刊 PDF](https://ems.press/content/serial-article-files/38036)，Rev. Mat. Iberoamericana 19 (2003), 23–55 | Theorem 1.1，原刊第 24 页 | Beurling 积分条件下的 Gaussian 多项式刻画；用于下文 LM-6 的临界包络选择判据。 |

主文所用 \(\widehat k=\Xi/4\) 归一化正确；下面独立核算该常数。这里的文献阅读没有产生现成的 GAP2 定理。后文各引理从完整型和显式公式直接推导。

## 2. Riemann 核的双侧衰减与精确归一化

设

\[
h(u)=\frac\pi2u^2(2\pi u^2-3)e^{-\pi u^2},\qquad
K(x)=e^{x/2}\sum_{n\ge1}h(ne^x).
\]

与 GAP2 主稿记号的关系为 \(K(x)=k(e^x)\)。Fourier 变换约定为

\[
\widehat f(z)=\int_{\mathbb R}f(x)e^{-izx}\,dx.
\]

**命题 LM-1（核的双指数衰减）。** \(K\) 为实、偶、严格正的光滑函数。任意整数 \(j\ge0\) 与 \(0<\kappa<\pi\)，均存在 \(C_{j,\kappa}<\infty\)，使

\[
|K^{(j)}(x)|\le C_{j,\kappa}\exp(-\kappa e^{2|x|}),\qquad x\in\mathbb R.\tag{LM1}
\]

此外

\[
\widehat K(z)=\frac14\Xi(z),\qquad z\in\mathbb C.\tag{LM2}
\]

**证明。** \(h\) 是 Hermite 模态 \(h_0,h_4\) 的线性组合，采用 \(\int f(u)e^{-2\pi iut}du\) 的 Fourier 约定时满足 \(\mathcal Fh=h\)。又 \(h(0)=0\)，且

\[
h(u)=-\frac\pi2\frac d{du}(u^3e^{-\pi u^2}),\qquad \int_0^\infty h(u)\,du=0.
\]

Poisson 求和及偶性给

\[
\sum_{n\ge1}h(nu)=u^{-1}\sum_{n\ge1}h(n/u),
\]

所以 \(K(x)=K(-x)\)。当 \(x\ge0\) 时，\(ne^x\ge1\) 且 \(h(ne^x)>0\)，于是 \(K(x)>0\)。逐项微分后，每个固定阶导数为有限个 Gaussian 多项式和；例如

\[
0<K(x)\le C e^{9x/2}e^{-\pi e^{2x}},\qquad x\ge0.
\]

对任意固定多项式次数，\(\sum_{n\ge1}n^N e^{-\pi n^2e^{2x}}\le C_N e^{-\pi e^{2x}}\) 于 \(x\ge0\) 成立。多项式增长可吸收到任意 \(\kappa<\pi\) 的指数余量中，偶性遂给 (LM1)。

直接计算 Mellin 变换，先取 \(\Re s>1\)，有

\[
\int_0^\infty h(u)u^{s-1}\,du
=\frac18s(s-1)\pi^{-s/2}\Gamma(s/2).
\]

因绝对收敛可换序，

\[
\int_0^\infty u^{s-1}\sum_{n\ge1}h(nu)\,du
=\frac14\xi(s).
\]

取 \(s=\tfrac12-iz\)，结合 \(\xi(s)=\xi(1-s)\)，得到 (LM2)。两侧整性允许从初始半平面作解析延拓。证毕。

这里比早期仓库采用的 \(u\downarrow0\) Riemann 和估计更强：Poisson 对称性给出另一端同样的双指数尾，而不只是 \(O(u^{1/2})\)。

## 3. 全局 Weil 方程的合法化

记 \(m_\infty(t)=\Re\psi_\Gamma(\tfrac14+\tfrac{it}{2})-\log\pi\)。令 \(\mathcal W\) 表示完整 Weil 分布，其 Fourier 约定与主稿一致。对具有 (LM1) 型衰减的光滑函数 \(\phi\)，可以直接定义

\[
\begin{aligned}
\mathcal W(\phi)
={}&-(\gamma+\log\pi)\phi(0)\\
&+2\int_0^\infty
\frac{e^{-2r}\phi(0)-\frac12e^{-r/2}(\phi(r)+\phi(-r))}
{1-e^{-2r}}\,dr\\
&-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
\bigl(\phi(\log n)+\phi(-\log n)\bigr)\\
&+\int_{\mathbb R}2\cosh(y/2)\phi(y)\,dy.
\end{aligned}\tag{LM3}
\]

近零处第二行的分子为 \(O(r)\)，故无未定义的发散差；其余各项绝对收敛。由 digamma 的积分表示，前两行的分布 Fourier 乘子恰为 \(m_\infty\)。最后两行分别是全部素数幂与两个极点，均保留。

**命题 LM-2（精确全局零方程）。** 对任意 \(x\in\mathbb R\)，

\[
(\mathcal W*K)(x):=\mathcal W_y(K(x-y))=0.\tag{LM4}
\]

**证明。** 固定 \(x\)，取 \(\phi_x(y)=K(x-y)\)。乘性函数 \(u^{-1/2}\phi_x(\log u)\) 及其导数在 \(u\to0,\infty\) 都满足 Weil 显式公式的衰减要求。所有 \(\phi_x^{(j)}(y)e^{\sigma y}\) 均可积，故 \(\widehat\phi_x(t+i\sigma)\) 在 \(|\sigma|\le1/2\) 上按任意固定多项式阶衰减。配合无条件的零点计数 \(N(T)=O(T\log(T+2))\)，显式公式的零点和绝对收敛。

设 \(z_\rho=-i(\rho-\tfrac12)\)，\(\rho\) 取全部非平凡零点并计重数。零点多重集关于正负号对称，故本约定下可以将谱侧写为 \(\sum_\rho\widehat\phi_x(z_\rho)\)。由 (LM2)，

\[
\widehat\phi_x(z)=e^{-izx}\widehat K(-z)
=\tfrac14 e^{-izx}\Xi(z).
\]

每个 \(z_\rho\) 都是 \(\Xi\) 的零点，因而每项均为零，(LM4) 成立。这里使用的是所有复零点的显式公式；没有假设它们位于实轴。证毕。

## 4. 真算子域与双指数小残差

令 \(a=\log\lambda\)、\(I_a=(-a,a)\)，定义

\[
v_a=K|_{I_a}\in L^2(I_a),
\]

其零延拓为 \(\mathbf1_{I_a}K\)。这里 \(v_a\) 是 Riemann 核的硬截断，与 CCM25 的有限参数 prolate 候选 \(q_\lambda\) 是不同向量。

**定理 LM-3（完整硬截断残差）。** 对每个 \(a>0\)，有 \(v_a\in\operatorname{Dom}A_{e^a}\)。任意 \(0<\kappa<\pi\)，存在 \(C_\kappa,a_\kappa<\infty\)，使对所有 \(a\ge a_\kappa\)，

\[
\boxed{
\|A_{e^a}v_a\|_{L^2(I_a)}
\le C_\kappa(1+a)^{3/2}e^a\exp(-\kappa e^{2a}).
}\tag{LM5}
\]

等价地，

\[
\|A_\lambda v_{\log\lambda}\|_2
\le C_\kappa\lambda(1+\log\lambda)^{3/2}e^{-\kappa\lambda^2}.
\]

保留 (LM1) 证明中的显式多项式而不吸收进 \(\kappa\)，还可得到较强版本

\[
\boxed{\quad
\|A_\lambda v_{\log\lambda}\|_2
\le C\lambda^{11/2}(1+\log\lambda)^{3/2}e^{-\pi\lambda^2}
\quad}\tag{LM5'}
\]

于所有充分大实 \(\lambda\) 成立。下述证明中取
\(M_a=C e^{9a/2}e^{-\pi e^{2a}}\) 即可；由
\(\tfrac92-2\pi e^{2a}\le-2\) 保证相同的 (LM7)。

本定理无条件，且不以 prolate 近零簇稿的传输估计为前提。

**证明：算子域。** 零延拓的 \(v_a\) 为紧支撑有界变差函数。分部积分给 \(\widehat v_a(t)=O_a((1+|t|)^{-1})\)。由于 \(|m_\infty(t)|\le C\log(2+|t|)\)，

\[
m_\infty\,\mathscr Fv_a\in L^2(\mathbb R).
\]

因此全直线 archimedean 乘子的作用为 \(L^2\) 函数，其限制到 \(I_a\) 表示闭型中对应的线性泛函。有限区间中有效素数幂项为有限个有界移位压缩，极点项为秩至多二的有界算子。由闭型表示定理，\(v_a\in\operatorname{Dom}A_{e^a}\)。这一步明确支付了硬截断的端点跳跃；并未把一般紧支撑 \(L^2\) 函数自动放入算子域。

**证明：残差精确式。** 设

\[
g(r)=\frac{e^{-r/2}}{1-e^{-2r}},\qquad r>0.
\]

从 (LM3) 和 (LM4)，对几乎处处 \(x\in I_a\) 有

\[
\begin{aligned}
(A_{e^a}v_a)(x)
={}&\int_{|y|>a}g(|x-y|)K(y)\,dy\\
&+\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
\bigl[
\mathbf1_{x+\log n>a}K(x+\log n)
+\mathbf1_{x-\log n<-a}K(x-\log n)
\bigr]\\
&-\int_{|y|>a}2\cosh((x-y)/2)K(y)\,dy.
\end{aligned}\tag{LM6}
\]

这是完整算子的残差，不是删去极点后的残差。半局部算子本身只有 \(n\le e^{2a}\) 的有效移位；上式的无限和来自与精确全局零方程相减后的尾，绝不是向半局部算子人为增加新的素数项。

archimedean 积分式可以先把 \(r=0\) 附近截去，再取极限；区间内部 \(v_a\) 光滑，而端点产生的对数奇性属于 \(L^2(I_a)\)。这样所得局部可积函数与前述 Fourier 乘子实现相同。某些 \(x\) 满足 \(x\pm\log n=\pm a\) 时，端点取值只改变一个可数零测集，故不改变 \(L^2\) 恒等式。没有遗漏端点分布原子。

**证明：三项估计。** 固定 \(\kappa\in(0,\pi)\)。由 (LM1) 并增大 \(a_\kappa\)，可以对 \(y\ge a\ge a_\kappa\) 统一写成

\[
|K(\pm y)|\le M_a e^{-2(y-a)},
\qquad M_a=C_\kappa e^{-\kappa e^{2a}}.\tag{LM7}
\]

这里用到 \(e^{2y}\ge e^{2a}(1+2(y-a))\)，且 \(2\kappa e^{2a}\ge2\)。

第一项：存在绝对常数 \(C\)，使

\[
\int_\delta^\infty g(r)dr
\le C\bigl(1+\log^+(1/\delta)\bigr),\qquad\delta>0.
\]

分别取 \(\delta=a-x\) 与 \(a+x\)，得到其 \(L^2(I_a)\) 范数至多 \(CM_a\sqrt{1+a}\)。这同时控制两侧端点对数奇性。

第二项：用 \(\Lambda(n)\le\log n\) 及

\[
\sum_{n>N}\frac{\log n}{n^{5/2}}
\le C(1+\log N)N^{-3/2},\qquad N\ge1,
\]

可得正向移位尾在 \(x\in I_a\) 上满足

\[
\begin{aligned}
\sum_{n>e^{a-x}}\frac{\Lambda(n)}{\sqrt n}K(x+\log n)
&\le M_a e^{2(a-x)}
\sum_{n>e^{a-x}}\frac{\log n}{n^{5/2}}\\
&\le CM_a(1+a-x)e^{(a-x)/2}\\
&\le CM_a(1+2a)e^a.
\end{aligned}
\]

负向尾由偶性同样控制。因此全部素数幂尾的 \(L^2\) 范数至多 \(CM_a(1+a)^{3/2}e^a\)。这一步仅用平凡 von Mangoldt 上界，不使用素数定理的精细余项，更不使用 RH 型素数估计。

第三项：由 (LM7) 和 \(2\cosh((x-y)/2)\le2e^{(|x|+|y|)/2}\)，

\[
\left|\int_{|y|>a}2\cosh((x-y)/2)K(y)dy\right|
\le CM_a e^{(|x|+a)/2}\le CM_a e^a.
\]

其 \(L^2\) 范数至多 \(CM_a\sqrt{1+a}e^a\)。三项相加即为 (LM5)。证毕。

**推论 LM-4（候选误差与非零尺度）。** \(\|v_a\|_2\to\|K\|_2>0\)，而 \(\widehat v_a\to\Xi/4\) 在每个固定水平闭带 \(|\Im z|\le\sigma<\infty\) 上一致。对每个这样的 \(\sigma\)，误差也是双指数小乘以至多单指数的因子。

证明为 (LM1) 的尾积分估计。这里是硬截断候选的性质，不能直接转移给真实基态。

## 5. 无谱隙的重叠接口

本节记录 (LM5) 的直接消费者；完整谱单调性论证由本次记录主稿统合。

设 \(\psi_a\) 为任意实单位真实基态，\(A_{e^a}\psi_a=\theta_1(a)\psi_a\)。自伴性给精确恒等式

\[
\theta_1(a)\langle\psi_a,v_a\rangle
=\langle\psi_a,A_{e^a}v_a\rangle.\tag{LM8}
\]

因而，若沿一条 \(a_j\to\infty\) 的序列有

\[
\frac{(1+a_j)^{3/2}e^{a_j}e^{-\kappa e^{2a_j}}}
{|\langle\psi_{a_j},v_{a_j}\rangle|}\longrightarrow0,
\tag{LM9}
\]

则 \(\theta_1(a_j)\to0\)。区间零延拓给 \(\theta_1(a)\) 随 \(a\) 单调不增，因此所有有限 \(a\) 都有 \(\theta_1(a)\ge0\)。完整 Weil 判据随即给 RH。此条件没有消费谱底单性、偶性或 Davis–Kahan 谱隙。

特别是，只要重叠沿一条序列有固定正下界，就足够；甚至任意固定指数级 \(e^{-Ca_j}\) 下界也足够。**(LM9) 本身目前没有由真算子极小性推出。** 小残差不能代替该重叠下界。

如果已知某个有限窗口有 \(\theta_1(a_0)<0\)，单调性使所有更大窗口的基态能量都至多该负常数，故 (LM8) 反而强迫

\[
|\langle\psi_a,v_a\rangle|
\le\frac{C_\kappa}{|\theta_1(a_0)|}
(1+a)^{3/2}e^a e^{-\kappa e^{2a}}.
\]

这是一个明确的二分机制：RH 若失败，Riemann 核候选对真实基态必须发生极强的渐近正交；残差定理本身没有排除该情形。

## 6. 三种机制的实际推进与剩余选择问题

### 6.1 变分极小性、扩张窗口与精确零向量

本次记录已完成其中可独立闭合的部分：嵌套窗口、合法全局零方程、真算子域与双指数小残差。由此把目标转为 (LM9) 的重叠下界。试用非负性：虽然 \(K>0\)，真实基态并未被证明逐点非负；完整算子的极点耦合也不满足可直接调用的正保持假设。试用 NX：全参数 NX 可供给简单偶基态与实零点结构，但不自动给该基态与 \(K\) 的定量非正交。试用近零簇：小残差和近零谱点仍不决定其位于谱底。因此本机制到重叠门槛为止闭合，真重叠仍开放。

### 6.2 极限方程唯一性与 theta 选择

**命题 LM-5（零方程的显式非唯一性）。** 对每个 \(b\ge0\)，

\[
K_b(x)=\tfrac12\bigl(K(x-b)+K(x+b)\bigr)
\]

是实、偶、严格正、快速衰减的非零函数，且

\[
\mathcal W*K_b=0,\qquad
\widehat K_b(z)=\tfrac14\cos(bz)\Xi(z),\qquad
\widehat K_b(0)=\Xi(0)/4.
\]

证明来自 (LM4) 的平移不变性。不同 \(b\) 给不同函数；因此全局零方程、偶性、逐点正性和零频归一化一起仍不唯一确定 \(K\)。即使再在 RH 假设下要求全实零点，上述全部函数仍满足该要求，因为 \(\cos(bz)\) 只有实零点。

这并不排除有限窗口极小性选择 \(b=0\)：平移候选的靠近端点一侧有更大的尾，有限窗口细项可能完成选择。它排除的是“先丢掉边界效应，再凭极限零方程唯一性识别 \(\Xi\)”这一具体论证。

一个可精确表述的替代选择原则，是在乘性源空间恢复 \(h\)，再以临界 Gaussian 包络强制最低模态。

**命题 LM-6（临界 Gaussian 包络选择）。** 使用 \(\mathcal Ff(t)=\int f(u)e^{-2\pi iut}du\)。设非零 \(f\in L^2(\mathbb R)\) 满足

\[
\mathcal Ff=f,\qquad f(0)=0,\qquad
|f(u)|\le C(1+|u|)^4e^{-\pi u^2}.
\tag{LM10}
\]

则 \(f=ch\)，其中 \(c\ne0\) 为常数。因此 \(\mathcal E(f)(e^x)=cK(x)\)。

**证明。** 由于 \(\mathcal Ff=f\)，同一 Gaussian 上界也适用于 Fourier 变换。于是

\[
\iint_{\mathbb R^2}
\frac{|f(u)||\mathcal Ff(v)|e^{2\pi|uv|}}
{(1+|u|+|v|)^{10}}\,du\,dv<\infty.
\]

确实，分子上界中的 Gaussian 为 \(e^{-\pi(|u|-|v|)^2}\)，多项式次数最多八，故沿对角方向至多是可积的 \((1+|u|+|v|)^{-2}\)。由 Bonami–Demange–Jaming Theorem 1.1，\(f=P(u)e^{-\pi Au^2}\)，\(A>0\)，且 \(\deg P<(10-1)/2\)，故 \(\deg P\le4\)。原上界强迫 \(A\ge1\)，Fourier 上界强迫 \(A^{-1}\ge1\)，所以 \(A=1\)。Gaussian 多项式空间的 Hermite 基为 \(h_0,\ldots,h_4\)；Fourier 本征值 \(1\) 只留下 \(h_0,h_4\)。\(f(0)=0\) 是该二维空间上非零线性泛函的核条件，故其核一维，恰由 \(h\) 张成。证毕。

该判据有一个完全明确的源恢复入口：若 \(F(x)\) 在 \(x\to+\infty\) 双指数衰减，则对每个 \(u>0\) 可以定义

\[
f_F(u)=\sum_{n\ge1}\mu(n)(nu)^{-1/2}F(\log(nu)).\tag{LM11}
\]

其中 \(\mu\) 为 Möbius 函数。级数绝对收敛；双重级数按约数分组也绝对收敛，利用 \(\sum_{n\mid m}\mu(n)=\mathbf1_{m=1}\)，可得 \(\mathcal E(f_F)(e^x)=F(x)\)。这只证明恢复等式，并不证明 \(f_F\) 的 Fourier 自对偶、零点矩或 (LM10) 包络。

平移族 LM-5 对应源

\[
f_b(u)=\tfrac12\bigl(e^{-b/2}h(e^{-b}u)+e^{b/2}h(e^bu)\bigr).
\]

它仍 Fourier 自对偶、满足两矩约束，但 \(b>0\) 时其最慢 Gaussian 指数是 \(\pi e^{-2b}<\pi\)，所以不满足 (LM10)。这说明锐临界常数正是排除已知平移非唯一性的有效信息，不能把 \(\pi\) 任意降低后继续声称唯一性。

**尚未完成的真对象输入：** 真实基态的极限或其 Möbius 源是否满足 (LM10)，尚不能从有限窗口极小性、NX 或小残差推出。本命题提供可以消费的充分选择判据，没有把它升级为 GAP2 证明。

### 6.3 Toeplitz、Sonine 与 de Branges 结构

CvS 型极小向量结构可以控制零点位置，却不固定零点集。命题 LM-5 给出了相同极限零方程下额外实零点因子 \(\cos(bz)\) 的具体来源；所以从“全实零点”直接跃迁到“这些零点恰为 \(\Xi\) 零点”并无依据。

Burnol 的 Sonine/co-Poisson 框架提供了另一种组织零点评价约束的 Hilbert 空间方法，但要消费其完备性，必须先把当前极限函数放入该定理所指定的空间，并对齐端点参数、允许的极点与范数。当前 \(K_b\) 家族说明，在没有这样的额外空间限制时不存在可直接引用的唯一性。archimedean Sonin 迹的正性也不足以支付全部素数幂与极点耦合。因而本次记录不把这些框架升级为 GAP2 的已证捷径。

## 7. 作者自查与状态

作者逐项核对了以下实际风险：Fourier 常数 \(1/4\)；Poisson 反演两端尾；显式公式在非紧支撑测试上的可用性；零点和绝对收敛；digamma 乘子的符号与 \(\log4\pi\) 常数；硬截断的算子域；archimedean 端点对数奇性；素数幂尾不采用 RH；两个极点项的负尾符号；有限窗口压缩与全局尾和之间的区别；小残差不等于真实最低方向。

| ID | 本次记录状态 | 下游用途 |
|---|---|---|
| LM-1 | 已给出无条件证明；经典核性质的本稿推导 | 双侧尾估计、Mellin 归一化 |
| LM-2 | 已给出无条件证明 | 完整算子残差的精确消去 |
| LM-3 | 已给出无条件证明；本次记录新增 | 独立于 prolate 传输稿的真对象残差输入 |
| LM-4 | 已给出无条件证明 | 非零候选尺度与整平面候选极限 |
| LM-5 | 已给出无条件证明 | 排除无边界信息的极限唯一性论证 |
| LM-6 | 已给出一般函数类定理的证明；消费已核对的 BDJ Theorem 1.1 | 临界 Gaussian 源包络若可在真基态上证明，则唯一选择目标 \(h\) |
| LM9 真基态重叠下界 | OPEN | 若证明则经窗口单调性推出 RH；不消费 simple-even |
| GAP2 | OPEN | 尚未从极小性推出候选对真实基态的方向识别 |

