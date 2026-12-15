<a id="sb-b1--prime-two-euler-channels-and-a-true-limit-non-trace-class-theorem"></a>
# SB-B1：素数 2 的 Euler 通道与真实极限的非迹类定理

> **版本说明：** 中文译稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/proofs/sb-b1-euler-channels.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


**编号：** SB-audit_one，2026-10-15（America/Los_Angeles）。  
**基线：** `Lorie-nyan/RH@280d3956369da77afad4e88f0d8de546542b4fb0`。  
**历史分支：** `codex/sb-plan`，发布以另行回执为准。  
**编号状态：** B1 `proved_pending_review`；B2 `partially_proved`；未作独立复核。  
**范围：** 完整 B1、所需 B0 约定及两个 B2 起始结果；该研究记录未改原计划。

<a id="0-results-and-provenance"></a>
## 0. 结果与来源

原对象、Euler 展开提案、范数尾项目标与 Hilbert–Schmidt 主项来自既有计划 §§2.1–2.5 和执行请求 [S1–S3]。本文补出完整证明、一致定量余项及极限、真实分布核，以及针对无穷算子本身的论证。

- **T1 / SB-B1：** 完整 Euler 通道定理，覆盖六项 B1 验收。
- **T2 / SB-B2-NONTRACE：** 真实核在任一非空内部开集上无局部可积代表；真实压缩非 Hilbert–Schmidt，其平方非迹类。
- **C3 / SB-B2-STRONG-IDEALS：** 带对数损失的显式本征值界及精确强 Schatten 临界指数；正浓缩算子恰在指数大于 1 时属于该类。

三项均已由作者自查、等待独立复核。本次记录时点的 H1 弱端点、H2、H3 尚未证明。未建立 Weil 谱底比较、NX 或基态变换极限；待审 NX、O2 链不作为前提。

<a id="1-original-objects-and-theorem-t1"></a>
## 1. 原始对象与定理 T1

内积对第一变量共轭线性。在

\[
\mathcal H=L^2((0,\infty),du)
\]

上使用偶半轴 Fourier 变换

\[
(F_0f)(u)=2\int_0^\infty\cos(2\pi uv)f(v)\,dv. \tag{1}
\]

先在稠密测试类定义，再酉延拓到 \(\mathcal H\)。置

\[
Df(u)=f(2u),\qquad D^*f(u)=\tfrac12 f(u/2),\qquad
E=(I-D)^{-1},\qquad F_2=EF_0E^{-1}. \tag{2}
\]

对 \(\lambda>0\)，令 \(P_\lambda\) 为乘以 \(1_{(0,\lambda]}\) 的投影，将 \(P_\lambda\mathcal H\) 识别为 \(L^2(0,\lambda)\)，定义

\[
C_\lambda=P_\lambda F_2P_\lambda\big|_{P_\lambda\mathcal H},
\qquad K_\lambda=C_\lambda^*C_\lambda.
\tag{3}
\]

记

\[
\gamma=\frac{1}{2(1-2^{-1/2})}=1+2^{-1/2},\qquad
b=\frac{3}{2\pi},\qquad
\tau_N=\gamma 2^{-(N+1)/2}.
\tag{4}
\]

**定理 T1。** 对每个 \(\lambda>0\) 和整数 \(N\ge0\)，以下结论成立。

(a) \(F_2\) 为酉自伴对合，且

\[
F_2=\left[\tfrac12\sum_{k\ge0}D^k-D^*\right]F_0
\tag{5}
\]

按算子范数收敛。仅将该级数截断到 \(k=N\)，得到具有光滑核的自伴算子 \(C_\lambda^{[N]}\)：

\[
c_\lambda^{[N]}(u,v)=\sum_{k=0}^N\cos(2\pi2^kuv)-\cos(\pi uv).
\tag{6}
\]

(b) 有限层算子为 Hilbert–Schmidt，且

\[
\|C_\lambda-C_\lambda^{[N]}\|\le\tau_N.
\tag{7}
\]

故 \(C_\lambda\) 紧且自伴，\(\|C_\lambda\|\le1\)；\(K_\lambda=C_\lambda^2\) 是正紧收缩算子。不主张 \(C_\lambda\) 为正。

(c) 核 (6) 在 \(\mathcal D'((0,\lambda)^2)\) 中趋于真实算子的分布核，对固定紧支撑的有界测试函数族一致。对 \(r\ge1\) 和 \(\phi\in C_c^\infty((0,\lambda)^2)\)，尾项至多为

\[
\frac{2^{-r(N+1)}}{(2\pi)^r(1-2^{-r})}
\iint v^{-r}|\partial_u^r\phi(u,v)|\,du\,dv.
\tag{8}
\]

(d) 定义

\[
I_\lambda(t)=
\begin{cases}
\operatorname{Si}(2\pi t\lambda^2)/(2\pi t),&t\ne0,\\
\lambda^2,&t=0.
\end{cases}
\tag{9}
\]

则

\[
\|C_\lambda^{[N]}\|_{\mathrm{HS}}^2
=\frac{\lambda^2}{2}(N+1)+R_N(\lambda),
\tag{10}
\]

其中精确带符号余项为

\[
\begin{aligned}
R_N(\lambda)={}&\frac12\sum_{k=0}^N I_\lambda(2^{k+1})\\
&+\sum_{0\le k<l\le N}
 \{I_\lambda(2^l-2^k)+I_\lambda(2^l+2^k)\}\\
&+\frac{\lambda^2}{2}+\frac12 I_\lambda(1)\\
&-\sum_{k=0}^N
 \{I_\lambda(2^k-\tfrac12)+I_\lambda(2^k+\tfrac12)\}.
\end{aligned}
\tag{11}
\]

对每个 \(0<\lambda_0\le\lambda\le\lambda_1<\infty\)，

\[
|R_N(\lambda)|\le C(\lambda_1):=
\frac{\lambda_1^2}{2}+13b
=\frac{\lambda_1^2}{2}+\frac{39}{2\pi}.
\tag{12}
\]

(11) 在正参数紧区间上一致趋于连续极限 \(R_\infty(\lambda)\)，且

\[
|R_\infty(\lambda)-R_N(\lambda)|
\le b\left(3N+\frac{37}{4}\right)2^{-N}.
\tag{13}
\]

后一界与 \(\lambda>0\) 无关。这是 Euler 层截断有限部分，不能替代谱对数平均或重整化半局部迹。

<a id="2-b0-checks-required-by-b1"></a>
## 2. B1 所需的 B0 核查

等距映射 \(f\mapsto 2^{-1/2}f(|x|)\) 从 \(\mathcal H\) 映到 \(L^2(\mathbb R,dx)\) 的偶子空间，并将通常 Fourier 变换共轭为 (1)。由 Plancherel 与 Fourier 反演，得 \(F_0^*=F_0\)、\(F_0^2=I\)。换元给出

\[
\|D\|=2^{-1/2},\qquad DD^*=D^*D=\tfrac12 I,
\qquad F_0D=D^*F_0.
\tag{14}
\]

最后一式先在稠密类上计算 \(F_0(Df)(u)=\tfrac12(F_0f)(u/2)\)，再有界延拓。故 \(D\) 正规，\(A:=I-D\) 与 \(A^*\) 交换且均有有界逆，\(E=A^{-1}\) 的 Neumann 级数按范数收敛。

置 \(B=A^{-1}A^*\)，其伴随为 \((A^*)^{-1}A\)；交换性给出 \(B^*B=BB^*=I\)。又有

\[
F_2=BF_0,\qquad F_0BF_0=B^*.
\]

因此 \(F_2^*=F_0B^*=BF_0=F_2\)、\(F_2^2=BB^*=I\)。酉性来自实际伸缩关系，不能仅由非酉 \(E\) 的相似变换推断。利用 \(k\ge1\) 时的 \(D^kD^*=\tfrac12D^{k-1}\)，得到

\[
A^{-1}A^*=\sum_{k\ge0}D^k-
\left(D^*+\tfrac12\sum_{k\ge0}D^k\right)
=\tfrac12\sum_{k\ge0}D^k-D^*.
\]

全部级数按范数收敛，故 (5) 成立。\(\tfrac12D^kF_0\) 的核为 \(\cos(2\pi2^kuv)\)，\(D^*F_0\) 的核为 \(\cos(\pi uv)\)，证明 (6)。

测度变换为：\(f(u)\mapsto u^{1/2}f(u)\) 从 \(L^2(du)\) 酉映到 \(L^2(du/u)\)；\(f(u)\mapsto e^{x/2}f(e^x)\) 酉映到 \(L^2(\mathbb R,dx)\)。截断 \(u\le\lambda\) 对应半线 \(x\le\log\lambda\)，并非 Weil 区间 \([-\log\lambda,\log\lambda]\)。Fourier 对合符号不等于该区间的反演宇称。

B0 核查仅限上述前置条件；完整 Mellin/conductor、极点、求和与双度量应用接口尚未完成。未使用无界 Jacobi 实现或硬截断交换性。

<a id="3-norm-approximation-tolerance-selection-and-compactness"></a>
## 3. 范数逼近、容差与紧性

外层投影范数为 1，且 \(\|F_0\|=1\)，故

\[
\|C_\lambda-C_\lambda^{[N]}\|
\le\tfrac12\sum_{k=N+1}^\infty2^{-k/2}
=\tau_N.
\]

估计对全部物理参数 \(\lambda>0\) 成立，无须离散化。给定 \(\eta>0\)，可取

\[
N(\eta)=\max\left\{0,
\left\lceil2\log_2(\gamma/\eta)\right\rceil-1\right\}.
\tag{15}
\]

因为 \(N(\eta)+1\ge2\log_2(\gamma/\eta)\)，包括最大值取 0 的情形。

有限核在有限方形上有界，故平方可积，对应 Hilbert–Schmidt 紧算子；范数极限保持紧性。压缩自伴酉算子 \(F_2\)，得到 \(C_\lambda\) 的自伴性和范数界，其平方为正紧收缩算子。也可用 (6) 的对称性及范数收敛核对自伴性。

相应浓缩误差为

\[
\|K_\lambda-(C_\lambda^{[N]})^2\|
\le\tau_N(2+\tau_N),
\tag{16}
\]

因为 \(\|C_\lambda^{[N]}\|\le1+\tau_N\)，平方差展开不要求交换性。此界不用于推断迹性质；有限 Euler 层并不必然给出有限秩。

<a id="4-a-legitimate-distribution-kernel-of-the-true-operator"></a>
## 4. 真实算子的分布核

置 \(\Omega_\lambda=(0,\lambda)^2\)。对内部紧支撑光滑测试函数，关于 \(u\) 分部积分 \(r\) 次：

\[
\left|\iint\phi(u,v)e^{\pm2\pi i2^kuv}\,du\,dv\right|
\le(2\pi2^k)^{-r}
\iint v^{-r}|\partial_u^r\phi(u,v)|\,du\,dv.
\tag{17}
\]

边界项消失；\(\phi\) 支撑上的 \(v\) 有正下界。因此分布级数

\[
k_\lambda(u,v)=\sum_{k\ge0}\cos(2\pi2^kuv)-\cos(\pi uv)
\quad\text{in }\mathcal D'(\Omega_\lambda)
\tag{18}
\]

存在，并有几何尾界 (8)。同一界对固定紧支撑的有界测试族一致，明确了收敛拓扑。

对 \(f,g\in C_c^\infty(0,\lambda)\) 取测试函数 \(\overline{g(u)}f(v)\)。有限核配对为 \(\langle g,C_\lambda^{[N]}f\rangle\)，由 (7) 趋于 \(\langle g,C_\lambda f\rangle\)，由 (17) 又趋于与 (18) 的配对。因此 (18) 表示同一有界算子。

为证明内部核唯一性，将紧矩形内的光滑测试函数用外围截断作光滑延拓，以其快速收敛的二维 Fourier 级数在全部导数下逼近，再乘分别的截断函数，得到乘积测试函数有限和的稠密性。因此在全部乘积测试函数上相等的分布处处相等。对 \(L^2\) 算子无须规定被排除边界之外的分布；未假设 (18) 逐点收敛。

<a id="5-the-scalar-integral-and-the-exact-squared-hs-norm"></a>
## 5. 标量积分与精确 HS 范数平方

对实数 \(t\ne0\)，先关于 \(u\) 积分，再在 \(v\) 中换元：

\[
\iint_{(0,\lambda)^2}\cos(2\pi tuv)\,du\,dv
=\int_0^\lambda\frac{\sin(2\pi t\lambda v)}{2\pi tv}\,dv
=I_\lambda(t).
\tag{19}
\]

\(t=0\) 时被积函数为 1，积分为 \(\lambda^2\)；控制收敛给出连续性。正弦积分约定为 \(\operatorname{Si}(x)=\int_0^x(\sin z)/z\,dz\)，与 [S5] 一致。只需初等一致界

\[
|I_\lambda(t)|\le\min\{\lambda^2,b/|t|\}\quad(t\ne0).
\tag{20}
\]

事实上 \(|\operatorname{Si}(x)|\le3\)：\(0\le x\le1\) 时不超过 1；\(x\ge1\) 时在 1 处分段并对余项分部积分，端点项与 \(\int_1^x z^{-2}dz\) 将余项控制在 2 内。负 \(x\) 由奇性处理，故无需渐近公式便得到 (20)。

对实频率 \(a,c\)，积化和差给出

\[
\iint\cos(2\pi auv)\cos(2\pi cuv)\,du\,dv
=\tfrac12\{I_\lambda(a-c)+I_\lambda(a+c)\}.
\tag{21}
\]

将 (21) 用于 (6)：Euler 对角项贡献 \(\lambda^2(N+1)/2+\tfrac12\sum_{k=0}^N I_\lambda(2^{k+1})\)；异层交叉项的因子 2 抵消 (21) 的二分之一；修正项平方为 \(\lambda^2/2+I_\lambda(1)/2\)；修正交叉项带负号，频率为 \(2^k\pm1/2\)。合起来正是 (10)–(11)，和频与差频均保留。

在 \(N=0\) 处得到

\[
\|C_\lambda^{[0]}\|_{\mathrm{HS}}^2
=\lambda^2+\tfrac12 I_\lambda(2)+\tfrac12 I_\lambda(1)
-I_\lambda(\tfrac12)-I_\lambda(\tfrac32),
\tag{22}
\]

也可直接平方 \(\cos(2\pi uv)-\cos(\pi uv)\) 核对。

<a id="6-uniform-remainder-and-euler-finite-part"></a>
## 6. 一致余项与 Euler 有限部分

对 \(k<l\)，

\[
2^l-2^k\ge2^{l-1},\quad 2^l+2^k\ge2^l;
\qquad
2^k-\tfrac12\ge2^{k-1},\quad 2^k+\tfrac12\ge2^k.
\tag{23}
\]

后两式包含 \(k=0\)。由 (20)：

| (11) 的贡献 | 一致绝对值界 |
|---|---:|
| Euler 振荡对角项 | \(\frac b2\sum_{k\ge0}2^{-k-1}=b/2\) |
| 全部异层项 | \(3b\sum_{l\ge1}l2^{-l}=6b\) |
| 修正项平方 | \(\lambda_1^2/2+b/2\) |
| 全部修正交叉项 | \(3b\sum_{k\ge0}2^{-k}=6b\) |

求和得到 (12)。参数虽限于 \((0,\infty)\) 的紧子集，但这里无下端点损失。同一绝对值控制证明 (11) 的三个级数一致收敛；各项关于 \(\lambda\) 连续，所以 \(R_\infty\) 在 \((0,\infty)\) 上连续。截断到 \(N\) 后，各尾项至多为

\[
b2^{-N-2},\qquad
3b(N+2)2^{-N},\qquad
3b2^{-N},
\]

其中使用 \(\sum_{l=N+1}^\infty l2^{-l}=(N+2)2^{-N}\)。求和得到 (13)，完成 T1 的极限核及定量误差证明。

**归一化核对。** 一般单素数 \(p\) 的相同计算给出核 \(2[(1-p^{-1})\sum_{k=0}^N\cos(2\pi p^kuv)-p^{-1}\cos(2\pi uv/p)]\)，对角斜率为 \(2(1-p^{-1})^2\lambda^2\)；代入 \(p=2\) 恰得 (6)、(10)。这不是多素数定理。空素数集的压缩核为 \(2\cos(2\pi uv)\)，HS 范数平方为 \(2\lambda^2+2I_\lambda(2)\)，其浓缩算子为迹类。下述非迹类论证需要无穷多个非零伸缩通道。

<a id="7-theorem-t2-non-hilbertschmidt-behavior-of-the-true-limit"></a>
## 7. 定理 T2：真实极限非 Hilbert–Schmidt

**定理 T2。** 对每个 \(\lambda>0\)，分布 (18) 在 \(\Omega_\lambda\) 的任一非空开子集上无局部可积代表。特别地，

\[
C_\lambda\notin\mathcal S_2,
\qquad K_\lambda\notin\mathcal S_1.
\tag{24}
\]

这是直接针对真实无穷算子的结论，不能从 (10) 推断。

<a id="71-a-quantitative-localized-fourier-witness"></a>
### 7.1 定量局部 Fourier 见证

取实非负 \(\phi\in C_c^\infty(\Omega_\lambda)\)，使 \(M_\phi=\iint\phi>0\)；其支撑可在任意指定非空内部开集中。定义

\[
J_\phi(t)=\iint\phi(u,v)e^{2\pi ituv}\,du\,dv,
\qquad B_\phi=\frac1{2\pi}\iint v^{-1}|\partial_u\phi(u,v)|\,du\,dv.
\]

分部积分给出 \(t\ne0\) 时的 \(|J_\phi(t)|\le B_\phi/|t|\)，并有 \(J_\phi(0)=M_\phi\)。对整数 \(m\ge0\)，置

\[
\beta_m=\langle k_\lambda,\phi(u,v)e^{-2\pi i2^muv}\rangle.
\]

由分布收敛，对每个固定 \(m\)：

\[
\begin{aligned}
\beta_m={}&\tfrac12\sum_{k\ge0}
\{J_\phi(2^k-2^m)+J_\phi(-2^k-2^m)\}\\
&-\tfrac12\{J_\phi(\tfrac12-2^m)+J_\phi(-\tfrac12-2^m)\}.
\end{aligned}
\tag{25}
\]

第一部分的 \(k=m\) 项为 \(M_\phi/2\)。其余项有绝对可和界：

\[
\begin{aligned}
\sum_{k<m}|2^k-2^m|^{-1}&\le2m2^{-m},\\
\sum_{k>m}|2^k-2^m|^{-1}&\le2\,2^{-m},\\
\sum_{k\ge0}(2^k+2^m)^{-1}&\le(m+2)2^{-m},\\
(2^m-\tfrac12)^{-1}+(2^m+\tfrac12)^{-1}&\le3\,2^{-m}.
\end{aligned}
\]

故

\[
\left|\beta_m-\frac{M_\phi}{2}\right|
\le\frac{B_\phi}{2}(3m+7)2^{-m},
\qquad \beta_m\longrightarrow M_\phi/2>0.
\tag{26}
\]

调制虽随 \(m\) 改变，但 (25) 是对每个测试函数的分布恒等式，再作显式频率估计；没有从算子范数一致性推断 HS 性质。

<a id="72-why-local-integrability-contradicts-the-witness"></a>
### 7.2 局部可积性产生矛盾

若 \(k_\lambda\) 在包含 \(\operatorname{supp}\phi\) 的开集上有 \(L^1_{\rm loc}\) 代表，则 \(a(u,v)=\phi(u,v)k_\lambda(u,v)\) 零延拓后可积。换元 \(w=uv\) 得

\[
h(w)=\int_0^\infty a(u,w/u)\,\frac{du}{u},
\qquad \|h\|_{L^1(dw)}\le\|a\|_{L^1(du\,dv)}<\infty.
\]

Fubini 可用，支撑上的 \(u\) 远离 0。因此

\[
\beta_m=\int h(w)e^{-2\pi i2^m w}\,dw\longrightarrow0.
\]

Riemann–Lebesgue 结论可由下述初等步骤取得：在 \(L^1\) 中以紧支撑光滑函数逼近 \(h\)，对后者分部积分，再以 \(L^1\) 误差控制变换误差。这与 (26) 矛盾，适用于任意内部开集。

若 \(C_\lambda\) 为 Hilbert–Schmidt，则有表示同一分布的 \(L^2(\Omega_\lambda)\) 核：对正交规范基 \(e_j\)，核 \(\sum_{j=1}^J(C_\lambda e_j)(u)\overline{e_j(v)}\) 在条件 \(\sum_j\|C_\lambda e_j\|^2<\infty\) 下于 \(L^2\) 收敛，并表示算子。§4 的核唯一性将该局部可积核与 (18) 识别，矛盾，故 \(C_\lambda\notin\mathcal S_2\)。\(C_\lambda^*C_\lambda\) 的本征值是 \(C_\lambda\) 的奇异值平方，因而 \(K_\lambda\) 为迹类等价于 \(C_\lambda\) 为 Hilbert–Schmidt，证明 (24)。

在固定参数区间 \([\lambda_0,\lambda_1]\) 上，可选同一见证支撑于 \((\lambda_0/4,\lambda_0/2)^2\)，使 (26) 中常数与 \(\lambda\) 无关。这是一致局部障碍，不是本征值的一致下界律。

<a id="8-corollary-c3-critical-strong-schatten-exponent-and-a-log-loss-bound"></a>
## 8. 推论 C3：强 Schatten 临界指数与对数损失界

令 \(\mu_j(\lambda)\) 为 \(K_\lambda\) 的非零本征值，按降序计重数排列；T2 保证其无穷多个。对每个整数 \(j\ge1\)：

\[
\mu_j(\lambda)\le
\min\left\{1,
\frac{\lambda^2(\log_2j+3)+39/\pi+\gamma^2}{j}\right\}.
\tag{27}
\]

用 \(\lambda_1\) 替换 \(\lambda\) 后对 \(\lambda\le\lambda_1\) 一致。特别地，对 \(q>0\)：

\[
K_\lambda\in\mathcal S_q\ \Longleftrightarrow\ q>1,
\qquad q_*(\lambda)=1.
\tag{28}
\]

**证明。** 奇异值 min–max 给出 \(s_j(C_\lambda)\le\tau_N+s_j(C_\lambda^{[N]})\)。又有 \(s_j(C_\lambda^{[N]})\le\|C_\lambda^{[N]}\|_{\rm HS}/\sqrt j\)，因为前 \(j\) 个奇异值平方和不超过总 HS 范数平方；这只使用紧性，没有假设有限秩。取 \(N=\lceil\log_2j\rceil\)，由 \((x+y)^2\le2x^2+2y^2\)、(7) 以及使用逐点界 \(\lambda^2/2+13b\) 的 (12)：

\[
\begin{aligned}
\mu_j(\lambda)=s_j(C_\lambda)^2
&\le2\tau_N^2+\frac{2}{j}\|C_\lambda^{[N]}\|_{\rm HS}^2\\
&\le\frac{\gamma^2+\lambda^2(N+2)+26b}{j}\\
&\le\frac{\gamma^2+\lambda^2(\log_2j+3)+39/\pi}{j}.
\end{aligned}
\]

收缩性给出与 1 取最小值。对 \(q>1\)，上界的 \(q\) 次幂可和；例如 \((1+\log j)^q=o(j^{(q-1)/2})\)，故最终由常数倍 \(j^{-(q+1)/2}\) 控制。T2 给出 \(\sum_j\mu_j=\infty\)。由 \(0<\mu_j\le1\)，当 \(0<q\le1\) 时有 \(\mu_j^q\ge\mu_j\)，得到 (28)。

强理想阈值已确定，Lorentz 端点尚未确定。(27) 留有对数损失，既不证明 \(\sup_j j\mu_j<\infty\)，也不证明该上确界无穷。消除损失或证明其必要性是余下 B2 任务。未主张 \(j^{-1}\) 渐近、计数常数或对数平均系数。

<a id="9-acceptance-limitations-and-next-dependency"></a>
## 9. 验收与后续依赖

T1 覆盖 B1.1–B1.6；T2 给出真实 B2 起始引理；C3 确定 \(q_*\) 并给显式上界。B0 仅完成 §2 前置核查。余下 H1 问题为

\[
K_\lambda\stackrel{?}{\in}\mathcal S_{1,\infty},
\qquad \mathcal S_{1,\infty}=\{K:\sup_j j\mu_j(K)<\infty\}.
\tag{29}
\]

H1 的非迹类一半已证待审。临界端点或有严格依据的替代结论确定前，B2 仍部分完成。本次记录未研究 H2、H3；(13) 的 Euler 层有限部分不能替代 H2 的谱截断结论。

未涉及靠近 1 的本征值、低通道方向、反演宇称、完整带符号 Weil 型或增长素数集。未来接入 Weil 问题仍须完整阿基米德项、全部有效素数幂及两个极点；不重证路线 A 的既有重数／宇称结果，也不人为添加单性要求。

<a id="10-source-and-proof-input-key"></a>
## 10. 来源与证明输入

- **[S1]** `route-c/sb/SB-Research-plan.md`，Git blob `385528282ceb58e499bf45513e171a069f090be1`，尤其 §§2.1–2.5、2.6、3、4.1、5–8；固定对象与目标，不把假说当定理。
- **[S2]** `records/local-materials.md` 版本 1.0；完整子系列、保存、复核与发布规则。
- **[S3]** 历史用户 B1 执行请求，六项验收及真实 B2 起始研究；该提示词已导出本地，原路径 `prompts/v1/SB-NEXT-ROUND-B1.md` 仅标识原来源。数学对象与结论以本稿正文为准。
- **[S4]** `route-c/proofs/route-c-o3-finite-p-truncation-obstruction.md` §1.1，Git blob `804751e19339e6b9320668e051908341c37ce4a2`；只用于规范和来源识别。所需有界恒等式在 §2 直接证明，不以障碍定理为前提。
- **[S5]** NIST DLMF §6.2(ii)，式 6.2.9 的正弦积分定义；界 (20) 在本文证明。

背景为 Plancherel/Fourier 反演、分部积分、几何级数、紧算子奇异值 min–max 与 HS 核判据。后者及 Fourier 衰减论证已在正文回顾。未使用专门 Hankel 渐近定理、猜想性算术输入、数值拟合、RH 或未证 Weil 正性。来源依赖记录说明实际读取范围，不作全球新颖性或优先权声明。
