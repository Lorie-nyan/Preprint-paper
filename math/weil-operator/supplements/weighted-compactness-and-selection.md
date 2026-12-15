# 加权紧性、完整零重数与条件方向选择

2026-10-25 整理。保留 P-A—P-G 与 GC-D—GC-F 的全部假设和证明。RH 条件的采样只给函数值，不能省略完整零重数；锐包络与极限源正则性尚未从真实基态得到。GC17 必须先取窗口极限再向原点扩张，不能改成有限窗全域 L2 预算。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)
- [window-spectral-dichotomy.md](window-spectral-dichotomy.md)
- [eigenfunction-regularity-and-mobius-source.md](eigenfunction-regularity-and-mobius-source.md)


## 来源单元：positive-direction-selection.md，原第 1—187 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

# GAP2 的正性后方向选择：紧性、零点评价与锐 Gaussian 提升

**来源与状态。** 固定 `Lorie-nyan/RH@ec90440859af849f3bae114ef99c3a91bfc1e312`。这是 2026-10-16 本次记录继续研究的作者稿，不是对其他作者稿的独立复查。本稿讨论：若先排除所有负谱，真正基态是否随之被确定为 Riemann 核。结论是 **RH ⇒ GAP2 仍未证明**；但得到完整型上的指数加权紧性引理，以及两个可消费的方向唯一性定理，并发现采样极限中的精确重数障碍。

记 $a=\log\lambda$、$I_a=(-a,a)$，$A_a,q_a,\theta(a)$ 以及 $K$ 使用 已删除的 GAP2 历史来源 的约定。特别地 $\widehat K=\Xi/4$，$K$ 为实偶、严格正，且

$$|K(x)|\le C e^{9|x|/2}e^{-\pi e^{2|x|}}.\tag{P0}$$

零延拓在本文始终写入对象。各处的“极限”只针对已明确的参数序列，不默认全参数收敛。

## 1. 第一机制：完整型中的指数加权紧性

正性本身只给 $q_a[\psi_a]=\theta(a)\to0$。前稿 N-G 已证明强预解极限无条件退化为零，因此这里必须增加一个控制质量不逃逸的真实估计。以下引理指出非常具体的可用范数。

**定理 P-A（完整型的加权紧性；本次记录作者证明）。** 固定 $s>1/2$。设 $a_j\to\infty$，$f_j\in\operatorname{Dom}q_{a_j}$，零延拓后满足

$$\|f_j\|_2=1,\qquad q_{a_j}[f_j]\le C_0,
\qquad\int_{\mathbb R}e^{2s|x|}|f_j(x)|^2dx\le M.\tag{P1}$$

则 $(f_j)$ 在 $L^2(\mathbb R)$ 中相对紧。该结论不假设 RH、NX、基态单性或逐点正性。

**证明。** 对 $\ell\ge0$，利用 $|x|+|x+\ell|\ge\ell$，Cauchy–Schwarz 给

$$\left|\int\overline{f_j(x)}f_j(x+\ell)dx\right|
\le M e^{-s\ell}.\tag{P2}$$

所以全部有效素数幂项的绝对值被

$$2M\sum_{n\ge2}\frac{\Lambda(n)}{n^{s+1/2}}<\infty\tag{P3}$$

一致控制；仅用 $\Lambda(n)\le\log n$ 即可，因为 $s+1/2>1$。极点项也有一致界：

$$\int e^{\pm x/2}|f_j(x)|dx
\le M^{1/2}\left(\int e^{|x|-2s|x|}dx\right)^{1/2}.$$

由完整型恒等式，阿基米德积分因而满足统一上界。其符号满足

$$m_\infty(t)\ge c\log(2+|t|)-C,$$

故得到

$$\int\log(2+|t|)|\mathscr Ff_j(t)|^2dt\le C_{s,M,C_0}.\tag{P4}$$

空间尾由 (P1) 至多 $Me^{-2sR}$，频率尾由 (P4) 至多 $C/\log(2+T)$。截断到 $[-R,R]$ 并截断 Fourier 频率到 $[-T,T]$ 的算子为 Hilbert–Schmidt 算子；先选择 $R,T$ 控制两个尾，再用该算子的紧性，即得相对紧性。证毕。

**推论 P-B（基态的指数矩判据）。** 若任一无界参数序列上的单位真基态满足 (P1) 的指数加权界，则 RH 成立。证明：近零候选给基态 Rayleigh 值统一上界，故 P-A 给一个范数为一的强极限；若存在负窗口，前稿 N-F 要求所有单位基态弱趋零，矛盾。

也可不经过紧性，直接从同一估计得到 $q_a[f]\ge-C_s\int e^{2s|x|}|f(x)|^2dx$，使该序列的谱底有统一有限下界，再使用 N-D。P-A 的额外价值是：一旦进入方向选择，它真正保留了非零极限，而不只排除负能量。

这里 $s>1/2$ 不是随意损失：它同时保证极点加权积分有限及完整素数和绝对可求和。定理不声称临界 $s=1/2$ 已被处理。

## 2. 第二机制：RH 下的采样表示与极限零集

本节明确假设 RH。令 $\Gamma\subset\mathbb R$ 为不同非平凡零点的频率集合，$m_\gamma$ 为重数。

**命题 P-C（闭型域上的真实采样恒等式；本次记录作者补写）。** 每个固定窗口及其完整型域向量均有

$$q_a[f]=\sum_{\gamma\in\Gamma}m_\gamma|\widehat f(\gamma)|^2.\tag{P5}$$

**证明。** 对 $C_c^\infty(I_a)$，这是完整显式公式。取型范数收敛的光滑核心近似 $f_n\to f$。由 (P5)，序列 $(\sqrt{m_\gamma}\widehat f_n(\gamma))_\gamma$ 在 $\ell^2$ 中 Cauchy。另一方面固定 $\gamma$ 的评价在窗口 $L^2$ 中连续，范数至多 $\sqrt{2a}$，故每个坐标极限为 $\sqrt{m_\gamma}\widehat f(\gamma)$。取 $\ell^2$ 范数极限即得等式。证毕。

因此对单位真基态，$|\widehat\psi_a(\gamma)|\le\sqrt{\theta(a)/m_\gamma}$。若这些变换局部一致收敛到非零整函数 $F$，便有

$$F(\gamma)=0\qquad(\gamma\in\Gamma).\tag{P6}$$

但 (P6) **只含一次函数值条件**。重数 $m_\gamma$ 在 (P5) 中是权重，不是对导数的约束；不能据此推出 $F^{(r)}(\gamma)=0$ 对 $1\le r<m_\gamma$ 成立。

**命题 P-D（真实谱侧中的重数障碍；本次记录作者证明）。** 假设 RH，且 $\Xi$ 在某对 $\pm\gamma$、$\gamma>0$ 上的重数至少二。则存在非零实偶快速衰减函数 $J$，满足：

$$\widehat J(z)=\frac{\Xi(z)}{4(z^2-\gamma^2)},\qquad
\mathcal W*J=0,\qquad
|J(x)|\le C e^{|x|/2}e^{-\pi e^{2|x|}}\quad(|x|\gg1).\tag{P7}$$

其变换仍全实零点，并在每个不同的 zeta 零点处为零，但不与 $\Xi$ 成比例。

**证明。** 对 $x\in\mathbb R$ 定义

$$J(x)=-\frac1\gamma\int_x^\infty\sin(\gamma(t-x))K(t)dt.$$

直接求导给 $J''+\gamma^2J=-K$。因为 $K$ 偶且 $\widehat K(\gamma)=0$，全线的正弦与余弦矩均为零，所以向 $-\infty$ 的表达同样可改写成对应左尾积分；由唯一性或 Fourier 变换，$J$ 为实偶。利用 $|\sin(\gamma v)|\le\gamma v$，以及 $K(x+v)$ 在大正 $x$ 时被 $Ce^{9x/2}e^{-\pi e^{2x}}e^{-c e^{2x}v}$ 控制，积分中的 $v$ 产生 $e^{-4x}$ 因子，得到 (P7) 的尾界。Fourier 变换给所示商；原来零点重数至少二保证商仍在全部 zeta 频率处消失。将其代入非紧支撑显式公式，得到卷积零方程。证毕。

本命题不是假定 zeta 确有多重零点，也不是 GAP2 的反例。它精确说明：若一条论证只使用采样消失、全实零点、偶性以及不劣于 (P0) 的物理尾，则还没有处理 zeta 重数。有限窗口极小性的更细信息可能区分这些函数，但必须明确写出来。

## 3. 锐物理包络与完整零因子的唯一选择

上一节的重数问题说明，需要把所用除法条件完整写出。下面的唯一性定理避免 Möbius 源，只在变换侧工作。

**定理 P-E（锐尾与完整零因子的选择；本次记录作者证明）。** 假设 RH。设非零 $G\in L^1\cap L^2$ 为实偶函数，其变换 $F$ 为全实零点整函数，并有

$$|G(x)|\le C e^{9|x|/2}e^{-\pi e^{2|x|}}.\tag{P8}$$

假定 $F$ 在每个 zeta 频率处的零点重数不少于 $\Xi$ 的对应重数。则 $G=cK$，其中 $c\ne0$ 为实常数。

**证明。** 由 (P8)，$F$ 为整函数，且 $\log\max_{|z|\le R}|F(z)|=O(R\log(2+R))$，故阶至多一。对 $y\ge2$，把 Laplace 积分的正、负半线一起估计，得到

$$|F(iy)|\le C\int_0^\infty e^{(y+9/2)x}e^{-\pi e^{2x}}dx
\le\frac C2\pi^{-(y/2+9/4)}\Gamma(y/2+9/4).\tag{P9}$$

令 $t=y/2+1/4$，则 $\Gamma(t+2)=t(t+1)\Gamma(t)$。另一方面函数方程给

$$\Xi(iy)=\xi(1/2+y)
=\frac12(y^2-1/4)\pi^{-t}\Gamma(t)\zeta(1/2+y)>0.$$

所以 $|F(iy)/\Xi(iy)|\le C'$ 对全部 $y\ge2$ 成立。

偶、阶至多一、全实零点的 Hadamard 乘积中没有非平凡线性或二次指数因子。完整重数包含条件允许精确约掉 $\Xi$ 的零因子，因此

$$\frac{F(z)}{\Xi(z)}=c z^{2r}\prod_{\sigma\in Z_{\rm extra}^+}
\left(1-\frac{z^2}{\sigma^2}\right).\tag{P10}$$

逆平方零点和绝对收敛。沿 $z=iy$，每个额外因子的绝对值为 $1+y^2/\sigma^2\ge1$。只要 $r>0$ 或有任何额外零点，右端绝对值必无界，违反 (P9)。故商为非零常数。Fourier 唯一性给结论。证毕。

若 $\Xi$ 的所有零点单重，则 P-C 的值条件足以供给 P-E 的重数前提；但 zeta 零点单重性不属于本次记录可用假设。若使用 NX 的实零点接口，则它可以供给 P-E 的全实零点前提，却同样不填补重数输入。

**常数的尖锐性。** 将 (P8) 的 $\pi$ 换成任意更小常数，不能保持此唯一性：前稿的对称平移 $[K(x-b)+K(x+b)]/2$ 满足更弱包络，其变换多出 $\cos(bz)$。提高多项式前因子指数 $9/2$ 会放松虚轴商的增长上界，因而须重新计算允许的剩余零因子数；只有增量达到相应阶数后，才可能容纳额外微分／多项式因子，不能把任意正增量都说成已有额外解。证明真正使用的是虚轴商有界，而不是泛称“双指数衰减”。

## 4. 第三机制：Möbius 正则提升自动恢复双矩与 Fourier 对称

这里得到一个比 已删除的 GAP2 历史来源 的 LM-6 更直接的物理空间选择定理。它不预设 RH，不另行预设 $G$ 偶，也不把 Fourier 自对偶与双矩分列成三个未知输入。

对具有 (P8) 型双侧包络的函数 $G$，定义正半线上的 Möbius 逆源

$$f_G(u)=\sum_{n\ge1}\mu(n)(nu)^{-1/2}G(\log(nu)),\qquad u>0.\tag{P11}$$

固定 $u>0$ 时绝对收敛。按除数分组，$\mathcal E(f_G)(e^x)=G(x)$；交换求和由 $G$ 在 $+\infty$ 的双指数衰减保证。

**定理 P-F（正则 Möbius 提升的锐选择；本次记录作者证明）。** 设非零 $G$ 满足 (P8)，允许复值且不预设偶性。若 (P11) 在正半线的函数可延拓为一个偶 Schwartz 函数 $f\in\mathcal S(\mathbb R)$，则 $G=cK$，$c\ne0$。因此 $G$ 的偶性、源的两个零矩及 Fourier 自对偶全部由结论恢复。

**证明。** 使用源空间 Fourier 约定 $\mathcal Ff(v)=\int f(u)e^{-2\pi iuv}du$。Poisson 公式适用于偶 Schwartz 函数，给

$$\mathcal E(f)(u)
=\frac12\widehat f(0)u^{-1/2}-\frac12 f(0)u^{1/2}+O_N(u^N),
\qquad u\downarrow0,$$

其中 $N$ 任意。左端等于 $G(\log u)$，由左侧锐尾比每个正幂都衰减快。因此

$$f(0)=0,\qquad\widehat f(0)=\int f=0.\tag{P12}$$

在这两个矩消失后，Poisson 对偶式成为

$$\mathcal E(\widehat f)(u)=\mathcal E(f)(1/u)=G(-\log u).\tag{P13}$$

对 (P11)，若 $u\ge1$，则

$$|f(u)|\le C u^4\sum_{n\ge1}n^4e^{-\pi n^2u^2}
\le C' u^4e^{-\pi u^2}.\tag{P14}$$

将同一 Möbius 反演用于 (P13)，因 $\widehat f$ 也是 Schwartz 函数且全部双重和绝对收敛，得到相同的 Fourier 上界

$$|\widehat f(u)|\le C'u^4e^{-\pi u^2}\qquad(u\ge1).$$

偶性及原点附近的有界性将两界扩为全线的 $C(1+|u|)^4e^{-\pi u^2}$。从而

$$\iint\frac{|f(u)||\widehat f(v)|e^{2\pi|uv|}}
{(1+|u|+|v|)^{10}}\,du\,dv<\infty.$$

Bonami–Demange–Jaming Theorem 1.1（原刊第24页；本次记录直接阅读）给 $f=P(u)e^{-\pi Au^2}$，$A>0$，$\deg P\le4$。两侧 Gaussian 界迫使 $A=1$。因 $f$ 偶，Hermite 展开只含 $h_0,h_2,h_4$，而 $\widehat h_{2j}=(-1)^jh_{2j}$。在原点写 (P12) 的两个等式并相减，$h_2$ 的系数为零；剩余 $h_0,h_4$ 的系数满足一个非零线性约束，故构成一维空间，由本稿的 $h$ 张成。最后 $\mathcal E(h)=K$。证毕。

**为什么正则提升不是形式步骤。** (P11) 在每个 $u>0$ 的存在，不能推出 $u\downarrow0$ 的有界性，更不能推出 Schwartz 延拓。Mellin 关系含有除以 $\zeta(s)$，若极限变换只在重零点处消失一次，便可能留下极点。P-D 的 $J$ 满足同样锐物理包络，但若相应重零点存在，它的 Möbius 逆源不可能具有 P-F 的 Schwartz 延拓，否则唯一性会迫使 $J\parallel K$。这将提升步骤中必须控制的算术信息明确定位在原点正则性。

## 5. 可实际消费的序列闭合定理

下面将紧性与选择组合成一个完整接口，不声称其前提已经对真实族证明。

**定理 P-G（锐包络与正则提升足以得到 GAP2；本次记录条件定理）。** 设 $a_j\to\infty$，$\psi_j$ 是完整 $A_{a_j}$ 的实单位基态，零延拓后满足同一个常数 $C$ 的 (P8)。假定每个 $L^2$ 聚点 $G$ 的 Möbius 逆源 (P11) 都可延拓为偶 Schwartz 函数。则可选择各 $\psi_j$ 的符号，使

$$\psi_j\to K/\|K\|_2\quad\text{于 }L^2(\mathbb R),$$

并且对任意固定 $\sigma<\infty$，

$$\sup_{|\Im z|\le\sigma}
\left|4\|K\|_2\widehat\psi_j(z)-\Xi(z)\right|\to0.\tag{P15}$$

因而满足 GAP2 的最小复域目标。这个定理不另需 NX、单性或实零点前提；其两个真实输入尚未完成。

**证明。** (P8) 给予 P-A 的任意指数加权界；候选 Rayleigh 上界给予统一型上界，故单位基态相对紧，所有聚点范数为一并继承 (P8)。由 P-F，每个聚点只能为 $\pm K/\|K\|_2$。因此充分大 $j$ 的 $|\langle\psi_j,K\rangle|$ 有正下界，可以选其为正；选符号后聚点唯一，故整序列强收敛。

对任意固定 $\sigma$，(P8) 给统一可积的 $e^{\sigma|x|}$ 加权尾。在有界区间用强 $L^2$ 收敛，在外部用该尾，得到

$$\int e^{\sigma|x|}|\psi_j(x)-K(x)/\|K\|_2|dx\to0.$$

Fourier 积分直接给 (P15)。证毕。

P-G 只给定性收敛，未给主稿 `G2-V` 的 $o(a_j^{-1/2})$ 速率；但它已直接给更强的变换闭带收敛，所以无需再补这个充分而非必要的向量速率。

也可以将 P-G 的正则提升条件换为：真实基态变换的各非零极限全实零点，并含 $\Xi$ 的完整零因子。此时使用 P-E 代替 P-F；必须仍明确支付重数条件。


## 来源单元：ground-state-compactness.md，原第 197—259 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 4. 原点 L² 正则足以恢复完整零点重数

有限窗口障碍同时指出了一个比 Schwartz 更弱的极限输入。

**引理 GC-D（Mellin 边界去极点）。** 设 \(G\) 满足

\[
|G(x)|\le C e^{9|x|/2}e^{-\pi e^{2|x|}},
\tag{GC15}
\]

并以绝对收敛的 (GC11) 定义其 Möbius 逆源 \(h_G\)。若 \(h_G\in L^2(0,1)\)，则 \(\widehat G(i(\rho-1/2))\) 对每个 \(\Re\rho\ge1/2\) 的非平凡 zeta 零点按完整重数消失。

**证明。** (GC15) 使源在 \(u\ge1\) 上满足 \(|h_G(u)|\le Cu^4e^{-\pi u^2}\)，且 (GC12) 在 \(\Re s>1\) 的换序绝对收敛。随后重复 (GC14) 的解析性与边界增长论证。与 GC-C 不同，这里的 \(\widehat G\) 不是固定有限指数型，故没有零点计数矛盾。证毕。

**推论 GC-E（锐包络加 L² 源的方向选择）。** 设非零实偶 \(G\) 满足 (GC15)，且 \(\widehat G\) 只有实零点。若 \(h_G\in L^2(0,1)\)，则 RH 成立且 \(G=cK\)。

证明：若有线外零点，取其 \(\Re\rho>1/2\) 的对称成员；GC-D 强迫 \(\widehat G\) 有非实零点，矛盾。所以 RH 成立，GC-D 遂支付所有 zeta 零点的完整重数。上一轮 P-E 的 Gamma／Hadamard 锐选择定理给 \(G=cK\)。证毕。

此推论将“源可延拓为偶 Schwartz 函数”削弱为原点 \(L^2\) 条件，但使用了实偶、全实零点前提。它没有从对数型域或低能量推出该源条件。

## 5. 机制三：NX 下可合法交换的紧性顺序及曲率检测

### 5.1 一个精确的迭代极限闭合接口

假设 NX，取 \(a_j\to\infty\) 的实偶单位真基态 \(\psi_j\)。定义原始有限窗口源 \(h_j=h_{\psi_j}\)。考虑以下两个明确输入：

\[
|\psi_j(x)|\le C e^{9|x|/2}e^{-\pi e^{2|x|}}
\quad\text{对全部 }j,x,
\tag{GC16}
\]

以及

\[
\sup_{0<\eta<1}\ \limsup_{j\to\infty}
\int_\eta^1|h_j(u)|^2du<\infty.
\tag{GC17}
\]

(GC17) 中的顺序不可改成 \(\limsup_j\int_0^1\)：后者由 GC-C 对每个 \(j\) 就是无穷。它也不能改成先对 \(\eta\) 取上确界再取 \(j\) 极限。

**定理 GC-F（NX 下锐包络与迭代源 L² 界推出 GAP2）。** 若 (GC16)–(GC17) 成立，则可选符号，使

\[
\psi_j\longrightarrow K/\|K\|_2\quad\text{于 }L^2(\mathbb R),
\]

且对每个固定 \(\sigma<\infty\)，

\[
\sup_{|\Im z|\le\sigma}
|4\|K\|_2\widehat\psi_j(z)-\Xi(z)|\longrightarrow0.
\tag{GC18}
\]

**证明。** (GC16) 给任意 \(s>1/2\) 的统一指数加权界；真基态的 Rayleigh 上界有界，因此 P-A 给强 \(L^2\) 预紧性。任一聚点 \(G\) 范数为一，实偶并继承 (GC15)。同一包络把强收敛提升为任意固定闭带的 Fourier 一致收敛；NX 的全实零点性由 Hurwitz 传至非零极限。

对固定 \(\eta>0\)，有 \(h_j\to h_G\) 于 \(L^2([\eta,1])\)。证明先把 Möbius 和截到 \(n\le N\)：每个有限项通过换元 \(x=\log(nu)\) 受强 \(L^2\) 收敛控制。余项因 \(u\ge\eta\) 和统一锐尾而在 \(j\) 上一致双指数趋零，故可令 \(N\to\infty\)。(GC17) 遂给 \(\int_\eta^1|h_G|^2\le C\)，单调收敛再给 \(h_G\in L^2(0,1)\)。GC-E 识别 \(G=cK\)，单位范数使 \(c=\pm\|K\|_2^{-1}\)。最后选 \(\langle\psi_j,K\rangle>0\) 固定符号，所有聚点唯一。由统一带权 \(L^1\) 收敛得到 (GC18)。证毕。

这比上一轮 P-G 的 Schwartz 聚点源条件更弱，并把“先取极限后恢复原点”写成实际序列条件。**目前 GC16 和 GC17 均未由 NX 或真实极小性证明。** GC8 的 \(L^\infty\) 上界不代替 GC16；GC13 表明 GC17 不能用错误的全域有限窗口估计来证明。

