# 实零点函数的均值、曲率与局部零数反例

2026-10-25 整理。保留 CB-3、ZD20—ZD21 和 NGS §8.4 的完整构造。均为合法函数类反例，未声称是实际基态。CB-3 的型能量仅为 O(log n)，未被改写成一致能量界。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [complete-semilocal-weil-form.md](complete-semilocal-weil-form.md)


## 来源单元：conditional-blowdown.md，原第 152—210 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

### 3.1 算子域内的全实零点族：有界签名曲率不控制均值

固定窗口 I_1。对整数 n≥2，令 N=4n+2，sinc u=sin u/u，定义

\[
G_n(t)=\left(1-\frac{t^2}{n}\right)^n
\left[\operatorname{sinc}\left(\frac tN\right)\right]^N.
\tag{3.5}
\]

此函数为指数型 1 的偶实整函数，全部零点在实轴；实轴上 G_n(t)=O_n(|t|^{-2n-2})。设 g_n 为其逆 Fourier 变换，令 f_n=g_n/‖g_n‖₂。

**命题 CB-3（本次记录作者证明；不是基态反例）。** f_n 支撑于 [-1,1]，实偶、单位范数，零延拓属于 H¹(R)，因而属于真正 A_1 的算子域。其 Fourier 变换全实零点，均值 m_n>0，且

\[
\mu_{2,n}:=\frac{\int x^2f_n(x)dx}{\int f_n(x)dx}
=2+\frac{1}{3N}\le3,
\tag{3.6}
\]

而存在常数 C 使

\[
0<m_n\le\exp(-n\log n+Cn),
\qquad
q_1[f_n]\le C\log(n+2).
\tag{3.7}
\]

这里 q_1 是包含全部有效素数幂和极点项的真 Weil 型。

**证明。** Paley–Wiener 定理与 G_n∈L² 给支撑结论；tG_n∈L² 给零延拓 H¹。实偶性、零点性质及均值正性都由 (3.5) 直接得到。由

\[
\log G_n(t)=-t^2-\frac{t^2}{6N}+O_n(t^4)
\]

有 −G_n''(0)=2+1/(3N)，故 (3.6)。

在 t∈[n,n+1] 上，sinc(t/N) 有一个与 n 无关的正下界 c_0，而 |1-t²/n|≥n/2。于是

\[
\|G_n\|_2\ge(n/2)^nc_0^N\ge\exp(n\log n-Cn).
\]

由于 G_n(0)=1，Plancherel 给 m_n=√(2π)/‖G_n‖₂，得到均值界。

为了核对型能量，先取 |t|≤n²，其对数权至多 C log(n+2)。对 |t|≥n²，

\[
|G_n(t)|^2
\le 2^{2n}n^{-2n}N^{2N}|t|^{-4n-4}.
\tag{3.8}
\]

该尾部乘 log(2+|t|) 积分，再除以上述 ‖G_n‖₂² 下界，得到一致有界量（事实上随 n 趋零）。因此归一化 Fourier 密度的 log(2+|t|) 积分为 O(log(n+2))。阿基米德符号绝对值至多 C+C log(2+|t|)；在固定窗口 I_1 上全部原子平移项和极点项为固定有界算子，故真型值满足 (3.7)。证毕。

**这一例子的准确用途。** 它不声称 f_n 是基态，也不否定真基态可能满足额外估计。它说明上述结构在 O(log n) 增长的真 Weil 型能量尺度上，仍容许 exp(−n log n+O(n)) 的均值衰减。本例没有统一于 n 的型能量上界，更没有提供非正能量基态的反例；不能据此声称统一能量加其它假设也不足。若将窗口依赖的粗能量界用于定量观测，还必须额外控制能量尺度与振荡参数 n 的关系。该方向若继续，必须使用本征方程或变分极小性中尚未被粗能量界表达的内容。


## 来源单元：zero-density-growth.md，原第 301—333 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

### 6.2 全实简单零点也不限制局部塞根

下面的显式族说明：不能用“指数型 \(a\)+全实简单零点+正均值”凭空取得 \(\mu_2\le a^2\) 或固定区间的 \(O(a)\) 一致计数上界。

固定任意 \(a>0\)、整数 \(N\)，取任意不同的正数 \(r_1,\ldots,r_N\) 位于指定小区间内。选 \(2N+2\) 个正数 \(\alpha_j\)，满足

\[
\sum_{j=1}^{2N+2}\alpha_j=a,
\]

且各比值 \(\alpha_i/\alpha_j\) 均为无理数，并避免 \(r_k\) 与任一 \(\operatorname{sinc}(\alpha_jt)\) 的零点重合。避开可数个超平面即可做到。定义

\[
G_N(t)=\prod_{k=1}^N\left(1-\frac{t^2}{r_k^2}\right)
\prod_{j=1}^{2N+2}\operatorname{sinc}(\alpha_jt),
\qquad \operatorname{sinc}u=\frac{\sin u}{u}.
\tag{ZD20}
\]

则：

- \(G_N\) 为实偶指数型 \(a\) 整函数，\(G_N(0)=1\)；所有零点均实且简单。
- 实轴上 \(G_N(t)=O_N((1+|t|)^{-2})\)，因此 \(G_N\in L^2\)、\(tG_N\in L^2\)。Paley–Wiener 给逆变换 \(g_N\) 支于 \([-a,a]\)，并且零延拓属于 \(H^1(\mathbb R)\)，因而在真 Weil 算子域内。
- 将 \(g_N\) 按 \(L^2\) 归一化后，其均值仍严格为正，而其 \(\mu_2\) 不变，等于

\[
\mu_{2,N}=2\sum_{k=1}^Nr_k^{-2}
+\frac13\sum_{j=1}^{2N+2}\alpha_j^2.
\tag{ZD21}
\]

因而在固定型 \(a\) 下，局部实零点数和 \(\mu_2\) 都可以任意大。这个族**不是**真实基态反例；它准确排除的是仅凭 PW 型、全实简单零点和非零均值推出所需上界的推理。


## 来源单元：nx-global-selection.md，原第 543—556 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

### 8.4 有限频能量和 LP 性并不单独控制规范均值

真实单位基态的完整型粗界只给

$$\int\log(2+|t|)|F_a(t)|^2dt\le Ce^a$$

这一类频率能量控制。它与“偶、全实零点”合用，还没有提供 $m_a=F_a(0)$ 的正定量下界。该推断本身确实不由这两项性质蕴含：固定一个充分光滑、偶、实零型的 Paley–Wiener 函数 $G$，例如若干具有不同正比例参数的 $\operatorname{sinc}$ 的乘积，使实根无重复且衰减至少 $|t|^{-4}$。令

$$F_\varepsilon(t)=c_\varepsilon(\varepsilon^2-t^2)G(t),\qquad
\|F_\varepsilon\|_{L^2(dt)/(2\pi)}=1.$$

避开 $G$ 根的 $\varepsilon\downarrow0$ 给每个函数偶、全实简单根、固定指数型；其对数频率能量一致有界，$c_\varepsilon$ 趋于正有限常数，但
$F_\varepsilon(0)=c_\varepsilon\varepsilon^2G(0)\to0$，且可任意快速。这不是实际 Weil 基态反例；它准确说明要取得均值界，必须继续使用完整基态方程或真实交换子，不能只引用已支付的能量和 LP 结构。

