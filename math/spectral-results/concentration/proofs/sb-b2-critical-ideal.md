<a id="sb-b2--a-finite-rank-proof-of-the-weak-trace-class-endpoint"></a>
# SB-B2：弱迹类端点的有限秩证明

> **版本说明：** 中文译稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/proofs/sb-b2-critical-ideal.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


**编号：** SB-audit_two，2026-10-15（America/Los_Angeles）。  
**固定 main：** `b6e3a590dad5e062abfa6e0b0e5b7e59bea89ba4`。  
**父研究提交：** `codex/sb-plan` 上的 `470138e02ebdaf02011a99eb0c9f00bb464b6233`。  
**状态：** 完整证明经作者自查，`proved_pending_review`；未作独立复核。  
**范围：** 余下完整 B2 子系列；本研究记录未改原计划。

<a id="0-outcome-novelty-boundary-and-inputs"></a>
## 0. 结论、贡献边界与输入

本文对真实素数 2 浓缩算子证明 H1：

\[
K_\lambda\in\mathcal S_{1,\infty}\setminus\mathcal S_1
\qquad\text{for every real }\lambda>0. \tag{1}
\]

采用计划约定 \(\mathcal S_{1,\infty}=\{K:\sup_j j\mu_j(K)<\infty\}\)，正本征值按降序计重数排列。这是弱奇异值理想，不能改用对数部分和定义。

新记录 **T4 / SB-B2-WEAK-ENDPOINT** 包括有限秩构造、误差与秩预算、弱端点及初等推论。audit_one 的 T1、T2、C3 作为已由作者自查而尚未独立复核的输入复用，不重复计数。本文完整给出初等逼近论证，不引用专门 Hankel、prolate 本征值或算术谱定理，也不作全球优先权声明。

证明利用保留 Euler 通道共有的乘积变量 \(uv\)，使多项式逼近共有一个有限维像空间。这补足仅凭 Euler 截断的 HS 范数所得估计中缺少的秩信息，并不声称 Euler 截断本身有限秩。

来源为原计划 [S1]、audit_one 稿 [S2]、规范 [S3]；余弦级数约定对照 NIST DLMF [S4]，实际使用的余项与秩估计在下文证明。读取及版本核查见 [S5]。

<a id="1-original-operator-and-reusable-audit_one-conclusions"></a>
## 1. 原算子与可复用的 audit_one 结论

在 \(\mathcal H=L^2((0,\infty),du)\) 上取对第一变量共轭线性的内积，保留

\[
(F_0f)(u)=2\int_0^\infty\cos(2\pi uv)f(v)\,dv,
\quad Df(u)=f(2u),\quad E=(I-D)^{-1},\quad F_2=EF_0E^{-1}.
\]

令 \(P_\lambda=1_{(0,\lambda]}\)，在 \(L^2(0,\lambda)\) 上定义

\[
C_\lambda=P_\lambda F_2P_\lambda,
\qquad K_\lambda=C_\lambda^*C_\lambda=C_\lambda^2. \tag{2}
\]

audit_one T1 证明 \(C_\lambda\) 是自伴紧收缩算子，其 Euler 截断 \(C_\lambda^{[N]}\) 的核为

\[
c_\lambda^{[N]}(u,v)=\sum_{k=0}^N\cos(2\pi2^kuv)-\cos(\pi uv), \tag{3}
\]

并有

\[
\|C_\lambda-C_\lambda^{[N]}\|\le\tau_N,
\quad \tau_N=\gamma2^{-(N+1)/2},
\quad\gamma=1+2^{-1/2}. \tag{4}
\]

分布核已与同一范数极限算子识别。audit_one T2 通过真实核的局部 Fourier 见证，对每个正实数 \(\lambda\) 证明 \(C_\lambda\notin\mathcal S_2\)，等价于 \(K_\lambda\notin\mathcal S_1\)。audit_one C3 证明 \(K_\lambda\in\mathcal S_q\) 恰在 \(q>1\) 时成立，并给带对数损失的上界。这里不重证这些结果：下述弱上界只用 (2)–(4)，(1) 的非成员性使用 T2。

不以有限 Weil 区间、反演宇称、增长素数集或无界 Jacobi 实现替换 (2)。

<a id="2-theorem-t4-quantitative-endpoint-and-classification"></a>
## 2. 定理 T4：定量端点与分类

固定任意物理截断上限 \(\Lambda>0\)，定义

\[
h_\Lambda=\max\{0,\lceil\log_4\Lambda\rceil\},\qquad
A_\Lambda=2\pi e\Lambda^2+h_\Lambda+2,
\]
\[
\kappa=1+\sqrt2,\qquad
D_\Lambda=2\kappa^2 A_\Lambda=(6+4\sqrt2)A_\Lambda. \tag{5}
\]

等价地，\(h_\Lambda\) 是满足 \(4^{h_\Lambda}\ge\Lambda\) 的最小非负整数。(5) 中 \(e\) 是自然对数的底；这些常数未作最优化。

**定理 T4。** 对全部实参数 \(0<\lambda\le\Lambda\) 同时成立：

(a) 每个整数 \(N\ge0\) 都有显式自伴有限秩算子 \(R_{N,\Lambda,\lambda}\)，使

\[
\operatorname{rank}R_{N,\Lambda,\lambda}\le m_N\le A_\Lambda2^N,
\qquad
m_N=\lceil2\pi e\Lambda^2 2^N\rceil+2^N+h_\Lambda, \tag{6}
\]
\[
\|C_\lambda^{[N]}-R_{N,\Lambda,\lambda}\|_{\mathrm{HS}}
\le\delta_N:=2^{-(N+1)}, \tag{7}
\]
\[
\|C_\lambda-R_{N,\Lambda,\lambda}\|
\le\eta_N:=\gamma2^{-(N+1)/2}+2^{-(N+1)}
\le\kappa2^{-(N+1)/2}. \tag{8}
\]

(b) 对每个整数 \(j\ge1\)，\(K_\lambda\) 的真实本征值满足

\[
\boxed{\quad \mu_j(\lambda)\le\min\{1,D_\Lambda/j\}.\quad} \tag{9}
\]

特别地，\(\sup_jj\mu_j(\lambda)\le D_\Lambda\)、\(\sup_j\sqrt j\,s_j(C_\lambda)\le\sqrt{D_\Lambda}\)，在所列参数范围内一致。

(c) 将 (9) 与 audit_one T2 合并，得到

\[
K_\lambda\in\mathcal S_{1,\infty}\setminus\mathcal S_1,
\quad C_\lambda\in\mathcal S_{2,\infty}\setminus\mathcal S_2,
\]
\[
K_\lambda\in\mathcal S_q\Longleftrightarrow q>1,
\qquad q_*(\lambda)=1, \tag{10}
\]

对全部 \(\lambda>0\) 成立。同样，\(C_\lambda\in\mathcal S_p\) 恰在 \(p>2\) 时成立。(10) 的强理想结论复现 audit_one C3，不新增计数。

<a id="3-a-real-taylor-remainder-with-controlled-degree"></a>
## 3. 带次数控制的实 Taylor 余项

对整数 \(m\ge1\)，记

\[
p_m(z)=\sum_{r=0}^{m-1}\frac{(-1)^rz^{2r}}{(2r)!}.
\]

Taylor 定理展开到 \(2m-1\) 次，其末尾奇次系数为零，故对实数 \(z\)：

\[
|\cos z-p_m(z)|\le\frac{|z|^{2m}}{(2m)!}.
\]

对每个整数 \(n\ge1\)，由 \(\log x\) 的单调性，

\[
\log(n!)\ge\int_1^n\log x\,dx=n\log n-n+1\ge n\log n-n,
\]

故 \(n!\ge(n/e)^n\)。于是对 \(|z|\le Z\) 和 \(m\ge eZ\)：

\[
|\cos z-p_m(z)|
\le\left(\frac{eZ}{2m}\right)^{2m}\le4^{-m}. \tag{11}
\]

这是实变量余项界，不假设对复变量也成立，也不要求去掉 Euler 截断后无穷多项式展开收敛。

<a id="4-construction-and-actual-rank-accounting"></a>
## 4. 构造与实际秩计算

采用 (6)，在原方形上定义有限多项式核

\[
r_{N,\Lambda}(u,v)=\sum_{k=0}^N p_{m_N}(2\pi2^kuv)-p_{m_N}(\pi uv). \tag{12}
\]

令 \(R_{N,\Lambda,\lambda}\) 为在 \(0<v<\lambda\) 上以 (12) 为核的积分算子。展开有限和得

\[
r_{N,\Lambda}(u,v)=\sum_{r=0}^{m_N-1}a_{r,N}u^{2r}v^{2r},
\]
\[
a_{r,N}=\frac{(-1)^r(2\pi)^{2r}}{(2r)!}
\left(\sum_{k=0}^N2^{2kr}-2^{-2r}\right). \tag{13}
\]

其像包含于 \(\operatorname{span}\{1,u^2,\ldots,u^{2m_N-2}\}\)，该空间维数为 \(m_N\)；每个系数泛函 \(f\mapsto\int_0^\lambda v^{2r}f(v)\,dv\) 在原 Hilbert 空间上有界。这证明第一秩界，没有对 (3) 作有限秩断言。各层共用同一单项式像空间，秩不额外乘 \(N+2\)。

核实且对称，故算子有界自伴，但不必为正。(3) 的负修正项完整保留在 (12)–(13) 中；不以反演宇称替代有限 Fourier 符号。在 \(N=0\) 时，\(r=0\) 的系数消失，只可能降低秩。

由 \(\lceil x\rceil\le x+1\) 和 \(2^N\ge1\)，

\[
m_N\le(2\pi e\Lambda^2+1)2^N+h_\Lambda+1
\le A_\Lambda2^N,
\]

得到 (6)。

<a id="5-finite-kernel-and-infinite-tail-errors"></a>
## 5. 有限核误差与无穷尾项

(3) 中所有余弦变量均为实数，满足

\[
|z|\le Z_N:=2\pi\Lambda^2 2^N.
\]

这包括修正项 \(\pi uv\)，也包括 \(N=0\)。定义 (6) 给出 \(m_N\ge eZ_N\)，将 (11) 用于 \(N+2\) 个加项：

\[
|c_\lambda^{[N]}(u,v)-r_{N,\Lambda}(u,v)|\le(N+2)4^{-m_N}.
\]

方形面积为 \(\lambda^2\)，故 HS 界中的面积平方根是 \(\lambda\)，不是 \(\lambda^2\)。于是

\[
\|C_\lambda^{[N]}-R_{N,\Lambda,\lambda}\|_{\mathrm{HS}}
\le\lambda(N+2)4^{-m_N}
\le(N+2)4^{-2^N}. \tag{14}
\]

末步用 \(m_N\ge2^N+h_\Lambda\)、\(\lambda4^{-h_\Lambda}\le1\)。对整数 \(N\ge0\)，归纳得 \(N+1\le2^N\)、\(N+2\le2^{N+1}\)，因而

\[
(N+2)4^{-2^N}
\le2^{N+1-2^{N+1}}
\le2^{-(N+1)},
\]

这证明所有 \(N\)（包括零）下的 (7)。算子范数不超过 HS 范数，将 (7) 与真实范数尾界 (4) 合并，得 (8) 第一不等式。又有

\[
2^{-(N+1)}\le2^{-1/2}2^{-(N+1)/2},
\qquad\gamma+2^{-1/2}=1+\sqrt2=\kappa,
\]

得到第二不等式。全过程未积分或取无穷分布核的范数，也未引入空间网格、无界对易子或硬截断的域交换。有限多项式只逼近有限光滑核，无穷 Euler 尾项由 (4) 单独支付。

<a id="6-the-rank-to-singular-value-step-and-all-indices"></a>
## 6. 从秩到奇异值：覆盖全部指标

对 Hilbert 空间上的紧算子 \(T\)，初等有限秩不等式为

\[
\operatorname{rank}R\le r\quad\Longrightarrow\quad
s_{r+1}(T)\le\|T-R\| \tag{15}
\]

因为 \(\ker R\) 的余维至多为 \(r\)，且该子空间上 \(Tx=(T-R)x\)。对奇异值或正紧算子 \(T^*T\) 应用 min–max 即得 (15)。奇异值控制自伴算子 \(C_\lambda\) 的两种符号。

若 \(j\ge2A_\Lambda\)，取整数

\[
N=\left\lfloor\log_2\frac{j}{2A_\Lambda}\right\rfloor\ge0.
\]

由 \(A_\Lambda>2\) 得 \(m_N\le A_\Lambda2^N\le j/2\le j-1\)。用 (15)、(8) 及 \(K_\lambda=C_\lambda^*C_\lambda\)，

\[
\mu_j(\lambda)=s_j(C_\lambda)^2
\le\kappa^2 2^{-(N+1)}
\le\frac{2A_\Lambda\kappa^2}{j}
=\frac{D_\Lambda}{j}. \tag{16}
\]

取整实际上给出中间的严格不等式，但非严格界已足够。若 \(1\le j<2A_\Lambda\)，收缩界 \(\mu_j\le1\) 已足够，因为 \(D_\Lambda/j>\kappa^2>1\)；它覆盖 \(j=1\) 及首个可用逼近秩以下的所有指标。因此 (9) 对全部指标成立，没有隐藏的渐近范围或整数参数限制。

结合 audit_one T2，得到 (1) 与 (10) 的强弱区别。对 \(q>1\)，(9) 的 \(q\) 次幂可和；对 \(0<q\le1\)，由 \(0<\mu_j\le1\) 得 \(\mu_j^q\ge\mu_j\)，T2 排除成员性。\(C_\lambda\) 的结论由奇异值平方得到，完成 T4 及余下 B2 验收。

<a id="7-explicit-consequences-and-a-bounded-b3-interface"></a>
## 7. 显式推论与 B3 的有界接口

以下为 T4 的推论，不另计独立结果。

**容差与秩。** 给定算子范数容差 \(\eta>0\)，取

\[
N_\eta=\max\left\{0,\left\lceil2\log_2(\kappa/\eta)\right\rceil-1\right\}.
\]

则 (8) 至多为 \(\eta\)，包括最大值取零的情形，且

\[
\operatorname{rank}R_{N_\eta,\Lambda,\lambda}
\le A_\Lambda\max\{1,(\kappa/\eta)^2\}. \tag{17}
\]

需要时，\(R_{N,\Lambda,\lambda}^2\) 给出 \(K_\lambda\) 的正有限秩逼近，且

\[
\|K_\lambda-R_{N,\Lambda,\lambda}^2\|
\le\eta_N(2+\eta_N). \tag{18}
\]

展开 \(C^2-R^2=C(C-R)+(C-R)R\) 即可：不要求交换性，且 \(\|R\|\le1+\eta_N\)。

**计数与部分和。** 对每个 \(\varepsilon>0\) 和整数 \(M\ge1\)：

\[
N_\lambda(\varepsilon)=\#\{j:\mu_j(\lambda)>\varepsilon\}
\le D_\Lambda/\varepsilon,
\quad
\sum_{j=1}^M\mu_j(\lambda)\le D_\Lambda(1+\log M). \tag{19}
\]

\(\varepsilon\ge1\) 时计数为零；否则由最后一个计入的本征值及 (9) 得第一界。第二界来自调和和的积分估计。又对 \(q>1\)：

\[
\sum_j\mu_j(\lambda)^q
\le D_\Lambda^q\left(1+\frac1{q-1}\right). \tag{20}
\]

这给出方便的一致强理想界，未优化常数。

**边界。** 仅凭 (19) 不能确定正的对数平均极限、计数渐近与系数、计数下界、对数周期剖面或所有更细 Lorentz 理想成员性。audit_one 的非迹类结论不同于正的对数下平均；未识别 Euler 有限部分与谱有限部分。

B3 可同时使用 (6)–(8) 的有限秩比较，特别是两有限核之间的 HS 界 (7)，以及 audit_one 的 Euler 能量渐近，比较有限奇异值平方和并支付全部秩和尾项误差。本文不预先断言 H2/H3；B3 是下一完整子系列。

<a id="8-controls-scope-and-status"></a>
## 8. 控制对象、范围与状态

空素数集对应单个光滑核 \(2\cos(2\pi uv)\)，其浓缩平方按 audit_one 为迹类。有限秩上逼近与此相容，不要求该控制对象失效；算术非迹类的一半具体依赖无穷二进通道。

所有估计位于原有限物理方形，并保留精确修正。未涉及增长素数集、完整 Weil 正性、NX、谱底排序或真基态变换，也未额外要求单性。Fourier 符号、反演宇称、半线截断与有限 Weil 区间保持区别。

**本次记录结束时：** B2/H1 为 `proved_pending_review`，依赖明确列出的待审 audit_one 结果；B0 未完成；B1 保持原状态；B3–B7 未由本次记录启动；H2/H3 未证。G1 仅完成临界理想部分，谱计数与平均留给 B3。正式语料、独立复核等级及外部路线 C/NX/RH 状态未变。audit_one 对数损失界仍是正确的较弱历史界，原研究记录未修改它。

<a id="references-and-proof-dependencies"></a>
## 参考资料与证明依赖

- **[S1]** `route-c/sb/SB-Research-plan.md` §2.6、§3；Git blob `385528282ceb58e499bf45513e171a069f090be1`，当时已核与固定 main 一致。
- **[S2]** [SB-audit_one 稿](sb-b1-euler-channels.md) T1、T2、C3；源提交 `470138e02ebdaf02011a99eb0c9f00bb464b6233`，blob `a1fc632d5733a268f0c858fcf369352ec95be7ad`；均待独立复核。T4 上界用 T1，排除强端点用 T2。
- **[S3]** 该轮完整 B2 任务只界定研究范围，不承担数学证明；历史版本由稿首固定提交追溯。
- **[S4]** NIST DLMF §4.19，式 4.19.2，余弦 Maclaurin 约定，`https://dlmf.nist.gov/4.19`；仅作外部核对，实际估计见 §§3–6。
- **[S5]** [来源依赖](../evidence/sb-b2-source-dependencies.md)、[误差预算](../evidence/sb-b2-error-budget.md)、[验收矩阵](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/sb/evidence/sb-b2-acceptance-matrix.md)、[作者自查](../reviews/sb-b2-author-check.md)。
