# Euler–Gamma：F1/F2 次数速率

保留原 §§14—25 的定量结果与证明；已收入英文稿的定性输入改为精确论文引用。

来源：固定 EG-DINF-5 原主稿，提交 `bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a`。原章节号、公式号与稳定标签保留；本次拆分不升级数学或复核状态。原 §§1—13 及已入论文的 §15 输入见[对象与引用字典](../foundations/notation-and-inputs.md)，全文去向见[来源映射](../source-map.md)。

## 14. 素数 2 的有限次数速率与中心响应定理

本节给出接续研究包 F1 的结论。沿用实际有限矩阵的归一化
\(I-K_{n,p}=\varsigma_p\mathsf G_{n,p}\)，其中 \(\mathsf G_{n,p}\) 是未缩放的 Gram 矩阵。设
\[
D_2(\sigma)=\frac{1+2^{-2\sigma}}{(1-2^{-2\sigma})^{1+\nu}},
\qquad \nu=\frac4\pi\arctan(1/2).
\]

<a id="eg-dinf-f1-001"></a>

**定理 14.1（EG-DINF-F1-001；实际响应速率）。** 对每个 \(\varepsilon>0\)，存在有限常数 \(C_\varepsilon\) 与 \(N_\varepsilon\in\mathbb N\)，使
\[
\left|\rho_{n,2}\!\left(\tfrac12\right)\right|
\le C_\varepsilon(n+1)^{-1/2+\varepsilon}
\qquad(n\ge N_\varepsilon).
\tag{14.1}
\]
更具体地，对每个固定紧区间 \(J\Subset(1/4,1)\)，存在 \(C_J<\infty,N_J\)，使全部 \(n\ge N_J\) 满足
\[
\sup_{\sigma\in J}|d_{n,2}(\sigma)-D_2(\sigma)|
\le C_J(n+1)^{-1/2}\log^4(n+2),
\tag{14.2}
\]
\[
\sup_{\sigma\in J}\left\{
|d'_{n,2}(\sigma)-D'_2(\sigma)|+|\rho_{n,2}(\sigma)|\right\}
\le C_J(n+1)^{-1/2}\log^6(n+2).
\tag{14.3}
\]

式 (14.1) 是 [EG, §13.3(1)] 的中心参数响应候选，量词包括全部 \(\varepsilon>0\)。式 (14.2)—(14.3) 是本文证明所获得的较强统一结论；常数依赖固定的 \(J\)，没有端点或素数的一致性主张。

**证明安排。** §15 建立实际角元及其对数在固定复邻域中的共同有界全纯延拓，给出只损失对数因子的实区间导数传递。§16 建立全部 Euler 频率的近角带振荡界。§17 将既有 Schur 解写成明确的四端点 Hardy 函数，控制模型向量和全部残差的 Fourier 尾。§18 从实际自伴算子证明定量锐投影界。§19 用长窗口 Christoffel–Darboux 核比较及实际三频率试探向量证明 (14.2)，完整处理一阶能量项。§20 将其传到 (14.3)，并由 \(\log^6(n+2)=O_\varepsilon((n+1)^\varepsilon)\) 得到 (14.1)。正式结尾见定理 20.1。

推论 15.5 还将任意固定单素数的定性参数结论升级为每个固定阶数的 \(C^k(J)\) 收敛。该定性推广与 (14.2)—(14.3) 的定量参数范围分别陈述。

## 15. 实际角元的统一复解析与参数导数传递

以下只在 \(p=2,\sigma_*=\tfrac12\) 的一个固定邻域工作。已有输入为本文 (11.5)—(11.6)、引理 11.1、§11.2 的离散 Hilbert 与加权 Schur 检验，以及实际基底恒等式 (11.16)。内积第一变量线性。

### 15.1 实际联络的算子范数全纯延拓

令
\[
\mathcal U=\{z:|z-\tfrac12|<\tfrac18\},\qquad a=\tfrac14,\qquad
\gamma=\tfrac{1-a}{2}=\tfrac38<\tfrac12.
\]
在每个固定奇偶块及本文 (11.5) 的固定实相位共轭后，定义
\[
\widetilde B(z)_{rs}=\frac{\rho_{rs}(z)}{4(s-r)}\quad(r\ne s),
\quad \widetilde B(z)_{rr}=0,
\]
\[
\rho_{rs}(z)=
\exp\left\{\frac12\sum_{\ell=j+1}^{k}
[\log\ell-\operatorname{Log}(\ell+z-1)]\right\},
\quad
j=2\min(r,s)+\varepsilon_0,\quad
k=2\max(r,s)+\varepsilon_0.
\tag{15.1}
\]
这里 \(\varepsilon_0\in\{0,1\}\)，Log 是右半平面的解析分支。因
\(\Re(\ell+z-1)>0\)，此定义对全部指标同时确定，并在实轴上等于正平方根的精确 Gamma 比。

<a id="eg-dinf-f1-101"></a>

**命题 15.1（EG-DINF-F1-101）。** (15.1) 定义一个在 \(\mathcal U\) 中按算子范数全纯的有界算子族 \(B(z)\)，且存在有限常数 \(M_B\)，使
\[
\sup_{z\in\mathcal U}\|B(z)\|\le M_B.
\tag{15.2}
\]
这里 \(B(z)\) 指合并两个奇偶块并撤销 (11.5) 中固定相位共轭后的原基底算子；它在实参数上就是实际 Gamma 基底的联络。

**证明位置。** 见[规范论文](../papers/euler-gamma.tex) `prop:holomorphic-connection`（§14.1）；其 `eq:holomorphic-ratio`、`eq:complex-ratio-global`、`eq:complex-ratio-near` 对应原式 (15.1)、(15.3)、(15.4)。这里保留原固定圆盘、分支和原命题；不再复写已入论文的证明。

### 15.2 实际频率群、有限逆角和对数的同一复邻域

<a id="eg-dinf-f1-102"></a>

**命题 15.2（EG-DINF-F1-102）。** 存在与 \(n\) 无关的 \(r>0,M<\infty\)，使每个实际
\(\ell_n(\sigma)=\log d_{n,2}(\sigma)\) 在
\(\{z:|z-\sigma_*|<r\}\) 有全纯延拓 \(\ell_n(z)\)，并满足
\[
\sup_{n\ge0,\ |z-\sigma_*|<r}|\ell_n(z)|\le M.
\tag{15.5}
\]
延拓的有限角元在该圆盘的实部严格为正；此处并不把复参数对象误称为自伴或正定。

**证明位置。** 见[规范论文](../papers/euler-gamma.tex) `lem:common-holomorphic-corner`（§14.2），取固定 `p=2`、实中心 `1/2`。原式 (15.6)—(15.14) 的实际输运、全频率群、有限压缩及共同对数分支在该引理的证明中完整给出；后文只调用上面的固定于次数的 `r,M` 和真实角元身份。

### 15.3 固定复邻域中的实小量到导数小量

<a id="eg-dinf-f1-103"></a>

**引理 15.3（EG-DINF-F1-103）。**（Chebyshev 截断的对数平方损失。） 设 \(f\) 在
\(|z-\sigma_*|<r\) 全纯且 \(|f|\le M_0\)。令 \(h=r/2\)，
\[
x=\sup_{|\sigma-\sigma_*|\le h}|f(\sigma)|\le M_0.
\]
存在只依赖于 \(h\) 的常数 \(C_h\)，使 \(x>0\) 时
\[
|f'(\sigma_*)|
\le C_h x\,[1+\log(M_0/x)]^2.
\tag{15.15}
\]
若 \(x=0\)，则导数为零。

**证明。** 写 \(F(t)=f(\sigma_*+ht)\)。椭圆参数 \(2\) 的 Bernstein 椭圆包含在原圆盘中，因为其半长轴为
\(5h/4=5r/8<r\)。Chebyshev 展开
\[
F(t)=a_0+\sum_{k\ge1}a_k T_k(t)
\]
的实区间积分公式给 \(|a_k|\le2x\)（\(k\ge1\)）。将
\(F((w+w^{-1})/2)\) 在 \(|w|=2\) 上作 Laurent 系数积分，由其
\(w\leftrightarrow w^{-1}\) 对称性和 \(|F|\le M_0\)，又得
\(|a_k|\le2M_0\,2^{-k}\)。这些公式亦从余弦 Fourier 展开直接得到，无须 \(f\) 在实轴上取实值。

在 \(t=0\)，\(|T_k'(0)|=|k\sin(k\pi/2)|\le k\)。两种系数界分段使用，故对每个整数 \(N\ge1\)，
\[
|F'(0)|
\le xN(N+1)+2M_0\sum_{k>N}k2^{-k}
=xN(N+1)+2M_0(N+2)2^{-N}.
\tag{15.16}
\]
取 \(N=\max\{1,\lceil\log_2(M_0/x)\rceil\}\)，则右侧受
\(C x[1+\log(M_0/x)]^2\) 控制。最后除以 \(h\)。\(x=0\) 时用全纯函数的恒等定理。证毕。

<a id="eg-dinf-f1-104"></a>

**定理 15.4（EG-DINF-F1-104）。**（实际相邻函数值的充分判据。） 取命题 15.2 提供的固定 \(r,M\) 及 \(h=r/2\)，令
\[
I_*=[\sigma_*-h,\sigma_*+h],\qquad
x_n=\sup_{\sigma\in I_*}
|\log d_{n,2}(\sigma)-\log d_{n+1,2}(\sigma)|.
\tag{15.17}
\]
则 \(x_n\to0\)，并有不依赖于 \(n\) 的常数 \(C\)，使
\[
\left|\rho_{n,2}(\tfrac12)\right|
\le Cx_n[1+\log(2M/x_n)]^2
\quad(x_n>0),
\tag{15.18}
\]
若 \(x_n=0\) 则该响应为零。特别地，若对每个 \(\delta>0\)，存在有限常数 \(A_\delta,N_\delta\)，使
\[
x_n\le A_\delta(n+1)^{-1/2+\delta}
\quad(n\ge N_\delta),
\tag{15.19}
\]
则 F1 成立。更强而常见的充分条件为某个固定 \(b\ge0\) 下
\(x_n=O((n+1)^{-1/2}\log^b(n+2))\)。

**证明。** 已证 \(C^1\) 收敛和统一正下界说明 \(x_n\to0\)。将引理 15.3 用于
\(f_n(z)=\ell_n(z)-\ell_{n+1}(z)\)，其全纯共同上界为 \(2M\)。由实际精确恒等式 (13.8)，
\(f_n'(\sigma_*)=2\rho_{n,2}(\sigma_*)\)，得到 (15.18)。
若给定 \(0<\varepsilon<1/2\)，在 (15.19) 中选
\(\delta=\varepsilon/2\)。也可直接在 (15.16) 中以
\(N\asymp\log(n+2)\) 截断，把低阶系数用 (15.19) 控制，尾部取小于
\((n+1)^{-1/2+\varepsilon/2}\)，得到
\[
|\rho_{n,2}(\sigma_*)|
\le C_\varepsilon(n+1)^{-1/2+\varepsilon/2}\log^2(n+2)
\le C'_\varepsilon(n+1)^{-1/2+\varepsilon}.
\]
所有区间和复半径先于 \(n\) 固定。对于 \(\varepsilon\ge1/2\)，已知有界性足够。证毕。

**范围说明。** (15.19) 是一条充分路径，§19 将为它提供实际次数输入；它不是 F1 的必要条件。F1 仍可由中心点实际相邻对数导数差的直接估计完成。共同闭式极限已在相邻差中消去，本文没有把 \(d_n-D\) 和 \(d'_n-D'\) 的个别速率追加为必需目标；更没有把复域中的同阶误差率作为前提。引理 15.3 使用的是固定复域的共同有界性和实区间的小量。

### 15.4 任意固定单素数的有限阶参数收敛

<a id="eg-dinf-f1-105"></a>

**推论 15.5（EG-DINF-F1-105）。**（固定素数的任意有限阶参数收敛。） 对每个固定素数 \(p\)、每个紧区间 \(J\Subset(0,1)\) 及每个固定整数 \(k\ge0\)，
\[
d_{n,p}\longrightarrow D_p
\quad\text{于 }C^k(J).
\tag{15.20}
\]
这里每个 \(k\) 固定；不声称关于 \(k,p\) 或靠近参数端点的一致速率。相邻响应 \(\rho_{n,p}\to0\) 因而也在每个 \(C^k(J)\) 中成立。

**证明位置。** 见[规范论文](../papers/euler-gamma.tex) `thm:finite-order-parameters`（§14.3）及 `lem:qualitative-derivative-transfer`。每个固定实中心先选独立于次数的复圆盘，再取覆盖固定紧区间的有限子覆盖；相邻响应的 `C^k` 结论使用角元的 `C^{k+1}` 收敛。常数可依赖固定 `p,J,k`，不补加次数速率或端点一致性。

## 16. 实际双曲矩阵的统一振荡与全部 Euler 频率

### 16.1 实际 Fourier 矩阵与目标接口

本节沿 [EG] 简记 \(h_j=\mathfrak h_j(\sigma)\)，即 §11.1 中 Meixner–Pollaczek 多项式 \(P_j\) 的范数平方；它不同于首一范数 \(h_j^{(p)}\)。\(h_n/h_j\) 采用这一固定规范。

沿用 [EG] 的未归一化 \(w_{0,\sigma}\)、正交归一基 \(\phi_j\)，记

\[
F_{jn}(u;\sigma)=\int_{\mathbb R}\phi_j(t;\sigma)\phi_n(t;\sigma)
 e^{iut}w_{0,\sigma}(t)\,dt,
\qquad D_\sigma(u)=(F_{jn}(u;\sigma))_{j,n\ge0}.
\tag{16.1}
\]

这是实际算子，不是极限模型。取 \(\omega=\log2\)、\(q=2^{-\sigma}\)，

\[
K_\sigma=\kappa I-c\sum_{m\ne0}q^{|m|}D_\sigma(m\omega),
\quad c=\frac{1-q^2}{1+q^2},\quad\kappa=1-c.
\tag{16.2}
\]

F1 的实际相邻恒等式为

\[
2\rho_{n,2}(\sigma)=\frac{d_n'(\sigma)}{d_n(\sigma)}-
\frac{d_{n+1}'(\sigma)}{d_{n+1}(\sigma)}.
\tag{16.3}
\]

以下 §16.2 给出全部双曲频率统一的近角带矩阵元界，§16.3 用它控制实际 Euler 谐波耦合。§§16.4—16.5 进一步给出中心参数对角元及其参数导数的直接 \(n^{-1/2}\) 型界。§17 则给出已求解模型的具体三频率逆向量及临界平方可和尾。实际逆角点的投影与变分比较在 §§18—19 另行证明。

### 16.2 对全部 \(u\ge\log2\) 统一的近对角振荡界

<a id="eg-dinf-f1-201"></a>

**命题 16.1（EG-DINF-F1-201）。**

设 \(J=[a,b]\Subset(0,1)\)。存在仅依赖 \(J\) 的有限常数 \(C_J\)，使对全部 \(n\ge2\)、\(n/2\le j\le n\)、\(\sigma\in J\)、\(u\ge\log2\)，

\[
|F_{jn}(u;\sigma)|\le C_J
\begin{cases}
n^{-1/2}e^{-u/2},& ne^{-u}\ge1,\\
e^{-\sigma u},& ne^{-u}<1.
\end{cases}
\tag{16.4}
\]

交换两个指标、把 \(u\) 换成 \(-u\)，仍有相同绝对值界。因此它覆盖最大指标与最小指标之比至多二的整条带。第二行事实上对全部 \(u\ge\log2\) 成立。

若进一步 \(a>1/4\)，置

\[
\alpha_J=\max\{1/2-a,0\}<a.
\]

则有方便于 Euler 求和的单一估计

\[
|F_{jn}(u;\sigma)|\le C_Jn^{-1/2}e^{\alpha_Ju}
\qquad(u\ge\log2).
\tag{16.5}
\]

**证明。** [EG, Proposition 8.3] 给出

\[
F_{jn}=i^{n-j}\sqrt{h_n/h_j}\frac1{2\pi}
\int_0^{2\pi}(\cosh u)^{-\sigma}(1+A e^{iv})^{-\sigma}
\left(\frac{e^{iv}+A}{1+A e^{iv}}\right)^ne^{-ijv}\,dv,
\quad A=\tanh u.
\tag{16.6}
\]

因 \(0<\sigma<1\)，\(h_{k+1}/h_k=(k+\sigma)/(k+1)<1\)，所以 \(\sqrt{h_n/h_j}\le1\)。

令

\[
\tau=e^{-u}\in(0,1/2],\qquad R=j/n\in[1/2,1],
\qquad\lambda=n\tau.
\]

在 \(v\in(0,\pi)\) 中用 \(x=\cot(v/2)=\tau y\)。由于

\[
e^{iv}=\frac{x+i}{x-i},\quad A=\frac{1-\tau^2}{1+\tau^2},\quad
\frac{e^{iv}+A}{1+A e^{iv}}=\frac{x+i\tau^2}{x-i\tau^2},
\]

相位除去常数 \((-1)^j\) 后等于 \(\lambda f_{\tau,R}(y)\)，其中

\[
f_{\tau,R}(y)=\frac2\tau\left\{\arctan(\tau/y)+R\arctan(\tau y)\right\},
\quad
f'_{\tau,R}(y)=2\left\{-\frac1{y^2+\tau^2}+
\frac R{1+\tau^2y^2}\right\}.
\tag{16.7}
\]

幅度与测度的乘积为

\[
\frac{\tau}{\pi}b_{\tau,\sigma}(y)\,dy,
\qquad b_{\tau,\sigma}(y)=\frac{H_{\tau,\sigma}(y)}{1+\tau^2y^2},
\quad
H_{\tau,\sigma}(y)=\left(\frac{\tau y-i}{y-i\tau}\right)^\sigma.
\tag{16.8}
\]

这里取由原积分连续给定的分支；在 \(y>0\) 上分子分母的辐角之差位于 \((-\pi/2,0)\)，所以也可用主值对数。\(v\in(\pi,2\pi)\) 给出共轭积分。于是

\[
|F_{jn}|\le \frac{2\tau}{\pi}
\left|\int_0^\infty b_{\tau,\sigma}(y)e^{i\lambda f_{\tau,R}(y)}\,dy\right|.
\tag{16.9}
\]

下面证明当 \(\lambda\ge1\) 时括号内的积分至多 \(C_J\lambda^{-1/2}\)，常数与 \(\tau,R\) 无关。

**中心驻点。** 正半轴上只有一个驻点 \(s\)，且

\[
s^2=\frac{1-R\tau^2}{R-\tau^2}\in[1,7/2],
\qquad
f''(s)=\frac{4s(1-\tau^2/R)}{(s^2+\tau^2)^2}\ge\frac{32}{225}>0.
\tag{16.10}
\]

在固定紧区间 \([1/4,4]\) 上，\(f\) 连同需要的导数、\(b\) 连同一阶导数对 \(\tau\in[0,1/2]\)、\(R\in[1/2,1]\)、\(\sigma\in J\) 一致有界；\(f\) 在 \(\tau=0\) 按 \(2(y^{-1}+Ry)\) 光滑延拓。由 (16.10) 与一致三阶导数界，存在固定 \(\delta>0\)，使 \([s-\delta,s+\delta]\subset[1/4,4]\) 且其上 \(f''\) 有统一正下界。该区间上的二阶导数振荡估计给出 \(C_J\lambda^{-1/2}\)。这项估计也可直接证明：按 \(|f'|\le\lambda^{-1/2}\) 切分，坏集长度至多 \(C\lambda^{-1/2}\)；其余最多两个区间上 \(f'\) 单调，分部积分给出同阶界，幅度由 \(\|b\|_\infty+\int|b'|\) 控制。

中心紧区间余下两段满足统一的 \(|f'|>0\) 下界。这也可从

\[
f'(y)=\frac{2(R-\tau^2)(y^2-s^2)}{(y^2+\tau^2)(1+\tau^2y^2)}
\]

直接读出。因此一次分部积分给出 \(C_J/\lambda\)。

**两个非紧尾。** 不能仅用 \(\|b\|_\infty\) 处理 \(y=0\) 或 \(y=\infty\)。所需消去恰好由以下精确商给出：

\[
\frac b{f'}=H B,\qquad
B(y)=\frac{y^2+\tau^2}
{2\{(R-\tau^2)y^2-(1-R\tau^2)\}},
\]

\[
B'(y)=-\frac{y(1-\tau^4)}
{\{(R-\tau^2)y^2-(1-R\tau^2)\}^2},
\tag{16.11}
\]

\[
|H|=(1+\tau^2y^2)^{\sigma/2}(y^2+\tau^2)^{-\sigma/2},
\]

\[
|H'|=\sigma(1-\tau^2)
(1+\tau^2y^2)^{(\sigma-1)/2}(y^2+\tau^2)^{-(\sigma+1)/2}.
\tag{16.12}
\]

对 \(y\ge4\)，\(|B|\le C\)、\(|B'|\le Cy^{-3}\)、\(|H|\le1\)，而 \(0<\sigma<1\) 给出

\[
|H'(y)|\le\sigma y^{-\sigma-1},\qquad
\int_4^\infty|H'(y)|\,dy\le1.
\]

故 \(b/f'\) 在这个尾上的总变差和两个端点值统一有界。无穷远端点确实存在：\(H(y)\to\tau^\sigma\)、\(B(y)\to[2(R-\tau^2)]^{-1}\)；不把该端点误作零。

对 \(0<y\le1/4\)，由 (16.11)—(16.12)，

\[
|B|\le C(y^2+\tau^2),\quad |B'|\le Cy,
\]

\[
|(HB)'|\le C_J\left\{(y^2+\tau^2)^{(1-\sigma)/2}
+y(y^2+\tau^2)^{-\sigma/2}\right\}.
\tag{16.13}
\]

右侧在 \((0,1/4]\) 上的积分一致有界。端点

\[
H(0)B(0)=-\frac{\tau^{2-\sigma}}{2(1-R\tau^2)}
\]

也一致有界。因而两个尾均可在有限截段上分部积分后取极限，得到 \(C_J/\lambda\)。原积分对每个 \(\tau>0\) 在两个尾都绝对存在，因此这个取极限没有额外正则化假设。

综合三段，括号内积分至多 \(C_J\lambda^{-1/2}\)。代入 (16.9)，得到

\[
|F_{jn}|\le C_J\tau\lambda^{-1/2}=C_Jn^{-1/2}e^{-u/2}
\quad(n\tau\ge1).
\]

**高频幅度界。** 直接使用 (16.6)，因为 \(A\ge3/5\)，

\[
|1+A e^{iv}|^2=(1-A)^2+4A\cos^2(v/2)
\ge\frac{12}{5}\cos^2(v/2).
\]

而 \(b<1\) 保证 \(\int_0^{2\pi}|\cos(v/2)|^{-b}\,dv<\infty\)。又 \((\cosh u)^{-\sigma}\le2^b e^{-\sigma u}\)，得到 (16.4) 第二行。

若 \(u>\log n\)，则

\[
e^{-\sigma u}\le n^{-1/2}e^{(1/2-\sigma)u}
\le n^{-1/2}e^{\alpha_Ju};
\]

低频第一行也被 (16.5) 控制。\(F_{jn}=F_{nj}\)、\(F_{jn}(-u)=\overline{F_{jn}(u)}\) 来自实际积分定义，因此完成对称扩展。证毕。

<a id="eg-dinf-f1-202"></a>

**推论 16.2（EG-DINF-F1-202）。**（全部谐波在角带上的绝对求和。）

设 \(J=[a,b]\Subset(1/4,1)\)，\(L\ge0\) 为固定整数，\(n\ge2\)。存在 \(C_{J,L}\)，使

\[
\sup_{\sigma\in J}\sum_{m\ne0}(1+|m|)^Lq^{|m|}
 |F_{jn}(m\omega;\sigma)|\le C_{J,L}n^{-1/2}
\quad(n/2\le j\le n).
\tag{16.14}
\]

**证明。** (16.5) 把左侧控制为

\[
C_Jn^{-1/2}\sum_{m\ne0}(1+|m|)^L
e^{-(a-\alpha_J)|m|\omega},
\]

其公比严格小于一，且 \(a-\alpha_J>0\)。频率不需先截到 \(O(\log n)\)；该和覆盖全部实际 Euler 频率。证毕。

这同样控制 \(|\beta_m'|\) 代替 \(q^{|m|}\) 的和，因为 \(|\beta_m'|\le C_J(1+|m|)q^{|m|}\)。这里还没有对 \(F_{jn}\) 本身微分；不能从这一句推出全带 \(\partial_\sigma F_{jn}\) 的同阶界。

### 16.3 对实际有限带向量的非共振耦合界

<a id="eg-dinf-f1-203"></a>

**命题 16.3（EG-DINF-F1-203）。**

设 \(J\Subset(1/4,1)\)，\(L\ge0\) 为固定整数，\(N\ge3\)、\(0\le R\le N/3\)，且 \(x,y\in\ell^2(\mathbb N_0)\) 支持于 \([N-R,N+R]\)。由 (16.14) 与逐项三角不等式，

\[
\sup_{\sigma\in J}\sum_{m\ne0}(1+|m|)^Lq^{|m|}
|\langle D_\sigma(m\omega)x,y\rangle|
\le C_{J,L}N^{-1/2}\|x\|_1\|y\|_1.
\tag{16.15}
\]

指标比至多二，所以这一步完全落在命题 16.1 的实际范围。

特别地，

\[
|\langle(K_\sigma-\kappa I)x,y\rangle|
\le C_JN^{-1/2}\|x\|_1\|y\|_1.
\tag{16.16}
\]

如果两个局部向量的系数为 \(O(\log(k+2)/(k+1))\)，其长为 \(R\) 的截断满足 \(\ell^1\) 范数 \(O(\log^2(R+2))\)，于是 (16.15) 的误差为

\[
O_J\!\left(N^{-1/2}\log^4(R+2)\right).
\tag{16.17}
\]

**实际消费者。** 这些是三频率模型向实际有限角提升时的不同频率重叠、以及带内 Euler 卷积项的定量输入。它们控制非共振标量耦合。投影差的平方误差、真实变分证书及其归一化由 §§18—19 证明；不能把 (16.15) 直接当作实际逆角点渐近。

### 16.4 精确 Jacobi 表示与中心参数对角界

<a id="eg-dinf-f1-204"></a>

**命题 16.4（EG-DINF-F1-204）。**

对 \(0\le j\le n\)、\(\sigma>0\)、\(u\in\mathbb R\)，设 \(A=\tanh u\)。有精确恒等式

\[
F_{jn}(u;\sigma)=i^{n-j}\sqrt{h_n/h_j}\,
(\operatorname{sech}u)^\sigma A^{n-j}
P_j^{(n-j,\sigma-1)}(1-2A^2).
\tag{16.18}
\]

在 \(u=0\) 按多项式的连续取值解释；这时它等于 \(\delta_{jn}\)。特别地，

\[
F_{nn}(u;\sigma)=(\operatorname{sech}u)^\sigma
P_n^{(0,\sigma-1)}(1-2\tanh^2u),
\tag{16.19}
\]

\[
F_{nn}(u;1/2)=\sqrt{\operatorname{sech}u}\,
P_{2n}(\operatorname{sech}u).
\tag{16.20}
\]

**证明。** [EG, (8.5)] 中的系数展开为

\[
[z^j]\frac{(z+A)^n}{(1+Az)^{n+\sigma}}
=A^{n-j}\sum_{k=0}^j(-1)^k\binom n{j-k}
\frac{(n+\sigma)_k}{k!}A^{2k}.
\]

有限和正是 Jacobi 多项式的终止超几何展开：

\[
P_j^{(n-j,\sigma-1)}(1-2x)
=\binom nj\,{}_2F_1(-j,n+\sigma;n-j+1;x).
\]

比较有限系数即得 (16.18)，不需要在无穷级数间换序。对角式随之成立。(16.20) 使用标准二次变换

\[
P_n^{(0,-1/2)}(2x^2-1)=P_{2n}(x),
\]

它是 DLMF 18.7.13 在参数 \(\alpha=0\) 时的精确式；各多项式在 \(1\) 处均为一。证毕。

<a id="eg-dinf-f1-205"></a>

**推论 16.5（EG-DINF-F1-205）。**

对所有 \(n\ge0\) 和 \(u\ne0\)，

\[
|F_{nn}(u;1/2)|
\le\frac{1}{\sqrt{\pi(n+1/4)\sinh|u|}}.
\tag{16.21}
\]

**证明。** DLMF 18.14.3 的准确适用参数为
\(-1/2\le\alpha,\beta\le1/2\)、\(-1\le x\le1\)。取 \(\alpha=0\)、\(\beta=-1/2\)、\(x=1-2A^2\)，该式给出

\[
|A|^{1/2}\left|P_n^{(0,-1/2)}(1-2A^2)\right|
\le\frac1{\sqrt{\pi(n+1/4)}}.
\tag{16.22}
\]

乘以 \(\sqrt{\operatorname{sech}u}\) 即得 (16.21)。这是整个 \(u\) 区间的界，含 \(|u|\gg\log n\) 的端点区域。证毕。

### 16.5 中心参数对角导数与第一 Neumann 项

<a id="eg-dinf-f1-206"></a>

**引理 16.6（EG-DINF-F1-206）。**（精确 Jacobi 参数导数展开。）

设 \(\beta>-1\)、\(J_n(x)=P_n^{(0,\beta)}(x)\)，\(n\ge1\)。则

\[
\partial_\beta J_n=A_n(\beta)J_n+
\sum_{j=0}^{n-1}a_{nj}(\beta)J_j,
\tag{16.23}
\]

其中

\[
A_n(\beta)=\psi(2n+\beta+1)-\psi(n+\beta+1)
=\sum_{k=n+1}^{2n}\frac1{k+\beta},
\tag{16.24}
\]

\[
a_{nj}(\beta)=(-1)^{n-j}
\frac{n!\,\Gamma(j+\beta+1)}{j!\,\Gamma(n+\beta+1)}
\frac{2j+\beta+1}{(n-j)(n+j+\beta+1)}.
\tag{16.25}
\]

**证明。** 本证明只消费 Jacobi 的有限系数定义、微分方程与正交归一化，不引用参数渐近定理。置

\[
\mathcal L_\beta=-(1-x^2)\partial_x^2-
\{\beta-(\beta+2)x\}\partial_x,
\quad\lambda_n=n(n+\beta+1).
\]

Jacobi 方程为 \(\mathcal L_\beta J_n=\lambda_nJ_n\)。参数微分给出

\[
(\mathcal L_\beta-\lambda_n)\partial_\beta J_n
=nJ_n+(1-x)J_n'
=nP_{n-1}^{(0,\beta+1)}.
\tag{16.26}
\]

最后一个等式也可直接比较有限展开的系数：

\[
(1-x)(P_n^{(0,\beta)})'
=n\{P_{n-1}^{(0,\beta+1)}-P_n^{(0,\beta)}\}.
\tag{16.27}
\]

为精确展开右侧，Jacobi 的端点值、平方范数与最高次系数分别为

\[
J_j(-1)=(-1)^j\frac{\Gamma(j+\beta+1)}{\Gamma(\beta+1)j!},
\quad
\int_{-1}^1J_j(x)^2(1+x)^\beta dx=
\frac{2^{\beta+1}}{2j+\beta+1},
\]

\[
[x^j]J_j=2^{-j}\frac{\Gamma(2j+\beta+1)}{j!\,\Gamma(j+\beta+1)}.
\tag{16.28}
\]

设 \(\mathscr K_{n-1}(x,-1)\) 为由次数 \(0,\ldots,n-1\) 的 \(J_j\) 与上述范数构成的再生核。对于 \(\deg p\le n-2\)，

\[
\int_{-1}^1\mathscr K_{n-1}(x,-1)p(x)(1+x)^{\beta+1}dx
=((1+x)p(x))\big|_{x=-1}=0.
\]

故它与 \(P_{n-1}^{(0,\beta+1)}\) 成比例。由最高次系数核定比例，得到

\[
P_{n-1}^{(0,\beta+1)}=
\sum_{j=0}^{n-1}(-1)^{n-1-j}
\frac{(n-1)!(2j+\beta+1)\Gamma(j+\beta+1)}
{\Gamma(n+\beta+1)j!}\,J_j.
\tag{16.29}
\]

因为 \(\lambda_j-\lambda_n=-(n-j)(n+j+\beta+1)\)，把 (16.29) 代入 (16.26) 即得全部 \(j<n\) 的系数 (16.25)。\(J_n\) 的系数等于其最高次系数的对数参数导数，由 (16.28) 得 (16.24)。证毕。

<a id="eg-dinf-f1-207"></a>

**命题 16.7（EG-DINF-F1-207）。**（直接参数导数界。）

存在绝对常数 \(C\)，使对所有 \(n\ge0\)、\(|u|\ge\log2\)，

\[
\left|\partial_\sigma F_{nn}(u;\sigma)\big|_{\sigma=1/2}\right|
\le C\frac{\log(n+2)+|u|}{\sqrt{(n+1)\sinh|u|}}.
\tag{16.30}
\]

**证明。** 先令 \(\beta=-1/2\)。由有限 Gamma 乘积及 \(-\log(1-t)\le t+t^2\)（\(0\le t\le1/2\)），

\[
\frac{n!\,\Gamma(j+1/2)}{j!\,\Gamma(n+1/2)}
=\prod_{k=j+1}^n\frac{k}{k-1/2}
\le C\sqrt{\frac{n+1}{j+1}}.
\tag{16.31}
\]

这里常数可取绝对常数：对数和的 \(1/(2k)\) 部分由调和积分控制，\(1/(4k^2)\) 部分的和有绝对上界。还可见 \(0<A_n(-1/2)\le1\)。

把 (16.22) 用于每个 \(j\)，再使用 (16.25)、(16.31)，得到

\[
|a_{nj}(-1/2)J_j(1-2A^2)|
\le C|A|^{-1/2}
\frac{\sqrt{n+1}}{(n-j)(n+j+1/2)}
\le\frac{C|A|^{-1/2}}{\sqrt{n+1}(n-j)}.
\tag{16.32}
\]

对 \(j<n\) 求和是调和和，因此

\[
\left|\partial_\beta P_n^{(0,\beta)}(1-2A^2)
\big|_{\beta=-1/2}\right|
\le C\frac{\log(n+2)}{\sqrt{n+1}\sqrt{|A|}}.
\tag{16.33}
\]

对 (16.19) 微分。前因子产生
\(-\log(\cosh u)F_{nn}(u;1/2)\)，其余一项由 (16.33) 控制。使用 \(\log\cosh u\le|u|\) 及 \(\operatorname{sech}u/|\tanh u|=1/\sinh|u|\) 得 (16.30)。\(n=0\) 时 \(P_0=1\)，直接微分前因子即可，亦落在同一界内。证毕。

<a id="eg-dinf-f1-208"></a>

**推论 16.8（EG-DINF-F1-208）。**（完整第一 Neumann 项的值与导数。）

在实际 \(p=2\)、\(\sigma=1/2\)，

\[
|K_{nn}(1/2)-\kappa(1/2)|\le C(n+1)^{-1/2},
\tag{16.34}
\]

\[
|K_{nn}'(1/2)-\kappa'(1/2)|\le
C(n+1)^{-1/2}\log(n+2).
\tag{16.35}
\]

**证明。** 当 \(u=m\omega\)、\(m\ge1\) 时，\(q^m=e^{-u/2}\)，且 \((\sinh u)^{-1/2}\le Ce^{-u/2}\)。于是 (16.21) 的值项在乘上 Euler 系数后由

\[
C(n+1)^{-1/2}e^{-u}
\]

控制，(16.30) 的参数导数项由

\[
C(n+1)^{-1/2}(\log(n+2)+u)e^{-u}
\]

控制。此外 \(|\beta_m'(1/2)|\le C(1+m)e^{-u/2}\)，所以系数求导也可绝对求和。§11 已给出实际算子级参数微分及一致几何尾，保证对原 (16.2) 的这一微分合法；这里的新估计进一步给出次数速率。对 \(m\ne0\) 全部求和即得结论。证毕。

因此第一 Neumann 项对相邻导数差的贡献满足

\[
|K_{nn}'(1/2)-K_{n+1,n+1}'(1/2)|
\le C(n+1)^{-1/2}\log(n+2).
\tag{16.36}
\]

这里公共的 \(\kappa'\) 恰好抵消。**这不是完整的 \(\rho_n\) 估计**：\(d_n\) 还含所有高阶逆算子项，且 (16.3) 含对数导数的分母。完整 F1 由 §§19—20 的实际逆角比较及参数导数传递得到。

## 17. 显式 Hardy 极值向量与三频率尾

本节使用 §§5—6 已证的完整 Schur 消元与闭式，建立具体极值函数及其 Fourier 尾。

设

\[
t_0=\arcsin(3/5),\quad \theta_0=2t_0,
\quad E=\{|\sin\xi|\ge3/5\},\quad
\nu=1-\frac{2t_0}{\pi},
\]

\[
r=2^{-2\sigma},\quad L(\sigma)=\log(1-r),\quad
\psi_*(\sigma)=-\frac{L(\sigma)}{2\pi}>0,
\quad a_\sigma(\xi)=c(1-r\mathbf1_E(\xi)).
\tag{17.1}
\]

### 17.1 归一化极值函数的显式式

<a id="eg-dinf-f1-301"></a>

**命题 17.1（EG-DINF-F1-301）。**

令 \(h_\sigma\) 为正 Hardy 空间中外函数，满足
\(|h_\sigma|^2=a_\sigma\)、\(h_\sigma(0)>0\)，并令
\(g_\sigma=h_\sigma(0)/h_\sigma\)。则

\[
\boxed{
g_\sigma(z)=\exp\left[
i\psi_*(\sigma)
\left\{\log(1-e^{-i\theta_0}z^2)-
\log(1-e^{i\theta_0}z^2)\right\}\right],\quad |z|<1.
}
\tag{17.2}
\]

两个对数取在 \(z=0\) 为零的解析分支。负 Hardy 极值函数为

\[
g_{-,\sigma}(e^{i\xi})=\overline{g_\sigma(e^{i\xi})}.
\tag{17.3}
\]

其零次 Fourier 系数是 \(1\)，并且

\[
T_-(a_\sigma)g_{-,\sigma}=\gamma_\sigma\,1,
\qquad \gamma_\sigma=h_\sigma(0)^2
=c(1-r)^\nu=d_\infty(\sigma)^{-1}.
\tag{17.4}
\]

**证明。** \(\mathbf1_E\) 的奇数 Fourier 系数为零，并且对 \(k\ne0\)，

\[
\widehat{\mathbf1_E}(2k)=-\frac{\sin(k\theta_0)}{\pi k},
\qquad \widehat{\mathbf1_E}(0)=\nu.
\]

因为 \(\log a_\sigma=\log c+L\mathbf1_E\)，外函数公式给出

\[
\log g_\sigma(z)=\frac L\pi
\sum_{k\ge1}\frac{\sin(k\theta_0)}kz^{2k}.
\]

用 \(\sum_{k\ge1}w^k/k=-\log(1-w)\) 就是 (17.2)。此展开系数全为实数，故 (17.3) 也等于 \(g_\sigma(e^{-i\xi})\)。外函数方向在这里已经固定，不把正、负 Hardy 投影混同。

在负 Hardy 实现中取 \(h_-=\overline{h_\sigma}\)。则
\(a_\sigma g_-=h_\sigma(0)\overline{h_-}\) 只有非负 Fourier 频率；其 \(P_{\le0}\) 投影只留下常数 \(h_\sigma(0)^2\)，得到 (17.4)。证毕。

### 17.2 参数导数、系数与尾

<a id="eg-dinf-f1-302"></a>

**命题 17.2（EG-DINF-F1-302）。**

设 \(J\Subset(0,1)\)，\(s\ge0\) 为固定整数。令

\[
\Sigma=\{\xi:\ |\sin\xi|=3/5\},\quad
\delta(\xi)=\operatorname{dist}(\xi,\Sigma)
\]

（圆周距离）。则在 \(\xi\notin\Sigma\)，

\[
|\partial_\sigma^s g_{-,\sigma}(e^{i\xi})|
\le C_{J,s}(1+|\log\delta(\xi)|)^s,
\]

\[
|\partial_\xi\partial_\sigma^s g_{-,\sigma}(e^{i\xi})|
\le C_{J,s}\frac{(1+|\log\delta(\xi)|)^s}{\delta(\xi)}.
\tag{17.5}
\]

若 \(v_\sigma\) 是下列任一边界函数，

\[
g_{-,\sigma},\qquad
\mathbf1_{E_\omega}g_{-,\sigma},\qquad
\mathbf1_{E_{-\omega}}g_{-,\sigma},
\]

则对全部 \(k\in\mathbb Z\)，

\[
|\widehat{\partial_\sigma^s v_\sigma}(k)|
\le C_{J,s}\frac{\log^{s+1}(|k|+2)}{|k|+1},
\tag{17.6}
\]

\[
\left(\sum_{|k|>R}
|\widehat{\partial_\sigma^s v_\sigma}(k)|^2\right)^{1/2}
\le C_{J,s}\frac{\log^{s+1}(R+2)}{\sqrt{R+1}}.
\tag{17.7}
\]

它们及其任意固定阶参数导数均属于每个 \(H^t(\mathbb T)\)、\(t<1/2\)，且范数在 \(J\) 上有界。对于有限截断还得到

\[
\sum_{|k|\le R}|\widehat{\partial_\sigma^s v_\sigma}(k)|
\le C_{J,s}\log^{s+2}(R+2).
\tag{17.8}
\]

**证明。** (17.2) 只有四个圆周奇点，全部是纯虚指数幂。\(g\) 的边界模也由外函数直接给出：

\[
|g_\sigma|^2=\frac{(1-r)^\nu}{1-r\mathbf1_E}.
\tag{17.9}
\]

因此它在 \(J\) 上一致有正上、下界。每做一次 \(\sigma\) 导数，只会乘上 (17.2) 中对数差的多项式；\(\psi_*\) 的每个固定阶导数在 \(J\) 上有界。对数差至多 \(C+|\log\delta|\)，其角导数至多 \(C/\delta\)，于是得到 (17.5)。各函数乘上两个弧的指示函数后，在每个开弧仍满足相同界；新增边界全部属于同一个有限集 \(\Sigma\)。

为证明 Fourier 界，取 \(\varepsilon=(|k|+2)^{-1}\)。先删去 \(\Sigma\) 的 \(\varepsilon\) 邻域。删去部分的积分至多

\[
C_{J,s}\varepsilon\log^s(1/\varepsilon+2).
\]

剩下有限个闭弧，在各弧上分部积分。端点项至多
\(C_{J,s}|k|^{-1}\log^s(1/\varepsilon+2)\)，而导数积分由

\[
\frac{C_{J,s}}{|k|}\int_\varepsilon^1
\frac{(1+|\log x|)^s}{x}\,dx
\le\frac{C_{J,s}}{|k|}\log^{s+1}(1/\varepsilon+2)
\]

控制。\(k=0\) 直接用可积界。这就是 (17.6)。平方求和及调和积分分别给出 (17.7)—(17.8)。\(H^t\) 断言随 \(\sum k^{2t-2}\log^{2s+2}k<\infty\)（\(t<1/2\)）立即成立。此证明不要求奇点处存在边界极限，也不把圆周指示函数当作任意 \(H^{1/2}\) 的有界乘子。证毕。

### 17.3 完整模型逆向量的三个外层频率

<a id="eg-dinf-f1-303"></a>

**推论 17.3（EG-DINF-F1-303）。**

沿用本文的频率扩展空间和 \(\mathcal A=I-\mathcal K\)。令

\[
x_0=g_{-,\sigma},\qquad
x_{1}=-q\Pi_\omega g_{-,\sigma},\qquad
x_{-1}=-q\Pi_{-\omega}g_{-,\sigma},\qquad
x_k=0\ (|k|\ge2).
\tag{17.10}
\]

那么

\[
\mathcal A x=\gamma_\sigma v,
\qquad \mathcal A^{-1}v=d_\infty(\sigma)x,
\qquad \langle x,v\rangle=1.
\tag{17.11}
\]

**证明。** 本文的完整块方程 \(DF=B\) 给出非零频率解 \(-Fg_-\)；中央方程等于 (17.4)。高频块 \(|k|\ge2\) 在这个完整方程中精确成立，(17.10) 不是截去那些方程后的近似解。证毕。

在三个非零块上应用 (17.6)—(17.8)，得到模型逆向量的同阶 \(\ell^2\) 尾与 \(\ell^1\) 截断界。需要明确：中央块只有非正坐标，但两旁的弧乘子块一般含正、负两种内层坐标。内层坐标截断不与 \(\Pi_{\pm\omega}\) 交换；对这些块截断后通常不再属于其投影的值域。提升或恢复投影时必须保留这个差。

### 17.4 全部外层残差的固定端点函数

<a id="eg-dinf-f1-304"></a>

**推论 17.4（EG-DINF-F1-304）。**

在本小节记

\[
g=g_{-,\sigma},\quad h_+=\Pi_\omega g,\quad h_-=\Pi_{-\omega}g,
\]

\[
r_+=g-h_+-q^2h_-,\qquad r_-=g-h_--q^2h_+,
\qquad r_0=a_\sigma g-\gamma_\sigma.
\tag{17.12}
\]

这里 \(h_\pm\) 是两个弧乘子块，与前面为证明外函数方向临时使用的外函数记号不同。\(g,h_\pm,r_\pm,r_0\) 及其每个固定阶参数导数全部满足 (17.6)—(17.8)，常数只依赖固定 \(J\) 与导数阶数。其原因是各函数只在同一个四点集 \(\Sigma\) 上分段，分段系数及其参数导数在 \(J\) 上有界；常数项也无碍这些界。

对 (17.10) 的 \(x\)，未压缩频率卷积的完整各块精确为

\[
((I-\mathcal C)x)_k=
\begin{cases}
cq^k r_+,& k\ge1,\\
a_\sigma g,& k=0,\\
cq^{|k|}r_-,& k\le-1.
\end{cases}
\tag{17.13}
\]

并有

\[
P_k r_+=0\quad(k\ge1),\qquad
P_k r_-=0\quad(k\le-1),\qquad P_{\le0}r_0=0.
\tag{17.14}
\]

**证明。** \(I-\mathcal C\) 的频率卷积核是 \(cq^{|k-l|}\)。将只有 \(0,\pm1\) 三块的 \(x\) 代入：当 \(k\ge1\)，三个系数依次为 \(cq^k\)、\(-cq^k\)、\(-cq^{k+2}\)，因此得到第一行；\(k\le-1\) 对称，\(k=0\) 即 \(c\{1-q^2(\mathbf1_{E_\omega}+\mathbf1_{E_{-\omega}})\}g=a_\sigma g\)。投影消去来自已审的同号嵌套、异号弧不交，以及 (17.4)。证毕。

所以全部外层高频的残差都乘同一个固定 \(r_+\) 或 \(r_-\)。这一表达没有引入随外层频率移动的端点，也没有引入其 Fourier 系数常数的增长；频率求和只需支付明确的 \(q^{|k|}\) 几何因子。

### 17.5 模型有限 Toeplitz 角元的平方误差

<a id="eg-dinf-f1-305"></a>

**推论 17.5（EG-DINF-F1-305）。**

如果 \(\widehat d_R\) 表示把 **已经消元的模型 Toeplitz 算子** \(T_-(a_\sigma)\) 限制到次数 \(0,-1,\ldots,-R\) 后的逆角元，则

\[
0\le \widehat d_R^{-1}-d_\infty^{-1}
\le C_J\frac{\log^2(R+2)}{R+1}.
\tag{17.15}
\]

**证明。** 用 \(g_-\) 的 Fourier 截断作为零次系数一的试探向量。由 (17.4)，它与 \(g_-\) 的差在能量内积中与 \(g_-\) 正交，因为差的常数项为零。故试探能量与最小能量的差恰为 \(\int a_\sigma|\mathrm{tail}\,g_-|^2\)，由 (17.7) 得界。有限维极小值不小于完整 Hardy 极小值。证毕。

\(\widehat d_R\) 是这里新定义的模型有限截面，**不是实际 \(d_n\)**。式 (17.15) 展示平方误差为什么有用，却没有建立两种有限截面的比较。

## 18. 实际锐投影的定量强比较

已证输入：本文 §12 的实际正自伴 \(T_{n,\sigma}(b)\)、其精确三对角矩阵及
\[
\mathcal P_{n,\sigma}(b)=
\iota_n^*D_\sigma(b)^*P^{(n)}D_\sigma(b)\iota_n
=\mathbf1_{[0,1]}(T_{n,\sigma}(b)),\qquad
\Pi_b=\mathbf1_{(-\infty,1]}(A_b).
\]
其中 \(A_b=C_bI-S_bX,\ C_b=\cosh2b,\ S_b=\sinh2b\)；
\(b\ne0\)，\(\sigma\in J\Subset(0,1)\)。内层次数算子记为
\(\mathcal N e_k=k e_k\)（双向、不同于原半线次数算子），
\(\iota_ne_k=e_{n+k}\) 对 \(k\ge-n\)，其余为零。
\(T_n\) 在缺失 \(k<-n\) 子空间上补 \(2I\)，其余为实际共轭次数算子。

### 18.1 全域的一阶图范数误差

<a id="eg-dinf-f1-401"></a>

**引理 18.1（EG-DINF-F1-401）。** 存在 \(C_{b,J}<\infty\)，使全部 \(n\ge1\) 及
\(f\in\operatorname{Dom}\mathcal N\) 满足
\[
f\in\operatorname{Dom}T_{n,\sigma}(b),\qquad
\|(T_{n,\sigma}(b)-A_b)f\|
\le \frac{C_{b,J}}n(\|f\|+\|\mathcal N f\|).
\tag{18.1}
\]
常数可取为 \(C_J e^{2|b|}\) 的形式。

**证明。** 在 \(k\ge-n\) 块中令 \(j=n+k\ge0\)。精确对角元与 \(C_b\) 的差为
\[
\frac1n\{C_b k+\tfrac{\sigma}{2}(C_b-1)\}.
\]
上下带元由 \(\sqrt{(j+1)(j+\sigma)}/n\) 或相邻式给出。
对 \(0<\sigma<1\)，
\[
j\le\sqrt{(j+1)(j+\sigma)}\le j+1,
\]
故其相对常数带元的差受 \((|k|+1)/n\) 控制；平移一位只改变共同常数。在缺失块及边界被删除的连接上，差的系数为至多 \(C e^{2|b|}\) 的常数，而
\((|k|+1)/n\ge1\)。三个对角带逐个估计，得到有限支撑向量上的 (18.1)。
若 \(f\in\operatorname{Dom}\mathcal N\)，坐标截断 \(f_L\) 在
\(\|f\|+\|\mathcal N f\|\) 图范数下收敛。因此 \(T_nf_L\) 为 Cauchy 序列，利用已证实际自伴实现的闭性得到
\(f\in\operatorname{Dom}T_n\) 及同一公式。证毕。

### 18.2 半群形式的谱分离恒等式

<a id="eg-dinf-f1-402"></a>

**命题 18.2（EG-DINF-F1-402）。**

以下使用 \(Q=\mathbf1_{(-\infty,1]}(T_n)\)，与上式
\(\mathcal P_n\) 相同，因为 \(T_n\ge0\)。若
\(u=\chi_+(A_b)e_s\)，其中平滑 \(\chi_+\) 支持于
\((1+\delta,\infty)\)，则
\[
Q u
=-\int_0^\infty
e^{t(T_n|_{\operatorname{ran}Q}-1)}
Q(T_n-A_b)e^{-t(A_b-1)}u\,dt.
\tag{18.2}
\]
同理，若 \(u=\chi_-(A_b)e_s\)，\(\chi_-\) 支持于
\((-\infty,1-\delta)\)，则
\[
(I-Q)u
=\int_0^\infty
e^{-t(T_n|_{\operatorname{ran}(I-Q)}-1)}
(I-Q)(T_n-A_b)e^{t(A_b-1)}u\,dt.
\tag{18.3}
\]
这里积分均按向量范数收敛。

**证明。** \(A_b\) 在 Fourier 侧是光滑实函数的乘法算子，所用
\(\chi_\pm\) 光滑，因此被作用向量属于 \(\operatorname{Dom}\mathcal N\)，从而由 引理 18.1 属于 \(\operatorname{Dom}T_n\)。在 (18.2) 中微分
\[
e^{t(T_n|_{\operatorname{ran}Q}-1)}
Qe^{-t(A_b-1)}u.
\]
利用 \(Q\) 与 \(T_n\) 强交换，导数是积分中的被积向量。左半群是压缩半群，右侧因谱间隙至少 \(\delta\) 指数衰减，所以从 \(0\) 到 \(\infty\) 积分得到负号。引理 18.1 及下一节明确的积分界同时保证范数可积；也可先在有限区间积分再取极限。
(18.3) 的微分号相反，同理得到。谱投影子空间上的半群取各自自伴限制，不把 \(T_n\) 本身当作有界算子。证毕。

### 18.3 \(n^{-1/4}\) 的移动角列界

<a id="eg-dinf-f1-403"></a>

**定理 18.3（EG-DINF-F1-403）。** 对固定 \(b\ne0\) 和固定 \(J\Subset(0,1)\)，存在
\(0<\delta_0\le1,C<\infty\)，使任意 \(n\ge1,s\in\mathbb Z\)、
\(0<\delta\le\delta_0\) 满足
\[
\sup_{\sigma\in J}
\|(\mathcal P_{n,\sigma}(b)-\Pi_b)e_s\|
\le C\left[
\delta^{1/2}+\frac{|s|+1}{n}\delta^{-1/2}
+\frac1n\delta^{-3/2}\right].
\tag{18.4}
\]
因此对全部充分大的 \(n\)，
\[
\sup_{\sigma\in J,\ |s|\le\sqrt n}
\|(\mathcal P_{n,\sigma}(b)-\Pi_b)e_s\|
\le C n^{-1/4}.
\tag{18.5}
\]
常数及起始次数可依赖 \(b,J\)，不依赖 \(s,n\)。

**证明。** Fourier 符号
\[
a_b(\xi)=C_b-S_b\sin\xi
\]
在阈值 \(1\) 的两原像处导数非零，绝对值为 \(2\sinh|b|\)。
故可选 \(\delta_0>0\)，使
\[
\mu\{|a_b-1|\le2\delta\}\le C\delta,
\tag{18.6}
\]
且谱测度在固定阈值邻域内有有界密度。这里 \(|e^{is\xi}|=1\)，所以 (18.6) 与 \(s\) 无关。

取固定平滑截断的缩放
\[
0\le\chi_+\le1,\quad \chi_+=0\text{ 于 }\lambda\le1+\delta,\quad
\chi_+=1\text{ 于 }\lambda\ge1+2\delta,\quad
|\chi_+'|\le C/\delta;
\]
\(\chi_-\) 对称定义于阈值下侧。
\(\chi_0=1-\chi_+-\chi_-\) 支持于 \(|\lambda-1|\le2\delta\)。
于是
\[
\|(\mathcal P_n-\Pi_b)\chi_0(A_b)e_s\|
\le2\|\chi_0(A_b)e_s\|\le C\sqrt\delta.
\tag{18.7}
\]

考察高侧
\(v_t=e^{-t(A_b-1)}\chi_+(A_b)e_s\)。
阈值附近密度有界，远离阈值的部分有固定指数衰减；直接积分给
\[
\|v_t\|\le C(1+t)^{-1/2}e^{-\delta t/2}.
\tag{18.8}
\]
更明确地，把相位域分成
\(\delta\le a_b-1\le c_b\) 与 \(a_b-1\ge c_b\)：
第一部分的平方范数受
\(C\int_\delta^{c_b}e^{-2t x}\,dx\) 控制，
第二部分受 \(e^{-2tc_b}\) 控制；缩小固定
\(\delta_0<c_b/2\) 即得 (18.8)，包括 \(0\le t\le1\)。

在 Fourier 侧 \(\mathcal N=-i\partial_\xi\)，对相位
\(e^{is\xi}\)、截断及指数依次微分，得到
\[
\|\mathcal N v_t\|
\le |s|\|v_t\|
+C\delta^{-1/2}e^{-\delta t}
+C t(1+t)^{-1/2}e^{-\delta t/2}.
\tag{18.9}
\]
其中第二项用了 \(\chi_+'\) 的支撑具有 \(O(\delta)\) 测度及
\(\sup|a_b'|<\infty\)。第三项是指数微分。
因此
\[
\int_0^\infty(\|v_t\|+\|\mathcal N v_t\|)\,dt
\le C[(|s|+1)\delta^{-1/2}+\delta^{-3/2}].
\tag{18.10}
\]
在 命题 18.2 中使用半群压缩性、引理 18.1 和 (18.10)，得到
\[
\|\mathcal P_n\chi_+(A_b)e_s\|
\le \frac Cn[(|s|+1)\delta^{-1/2}+\delta^{-3/2}].
\]
低侧的 (18.3) 和 \(1-a_b\) 给完全相同的预算。
将三部分相加得到 (18.4)。取
\(\delta=n^{-1/2}\le\delta_0\) 及 \(|s|\le\sqrt n\)，即得 (18.5)。证毕。

<a id="eg-dinf-f1-404"></a>

**推论 18.4（EG-DINF-F1-404）。**（模型边界向量的实际强误差。） 若一族内层向量
\(v_\sigma\) 的 Fourier 系数对 \(\sigma\in J\) 满足
\[
|\langle v_\sigma,e_s\rangle|
\le C_v\frac{\log^k(2+|s|)}{1+|s|}
\quad(s\in\mathbb Z)
\tag{18.11}
\]
（\(k\ge0\) 固定），则
\[
\sup_{\sigma\in J}
\|(\mathcal P_{n,\sigma}(b)-\Pi_b)v_\sigma\|
\le C n^{-1/4}\log^{k+1}(n+2).
\tag{18.12}
\]
证明是截断 \(|s|\le L=\lfloor\sqrt n\rfloor\)。有限头部由 定理 18.3
与其 \(\ell^1\) 范数 \(O(\log^{k+1}(L+2))\) 控制；
尾部的 \(\ell^2\) 范数为
\(O(L^{-1/2}\log^k(L+2))\)，而两投影之差范数不超过 \(2\)。
这些给出 (18.12)。

### 18.4 与高频阈值固定分离的向量

<a id="eg-dinf-f1-405"></a>

**引理 18.5（EG-DINF-F1-405）。** 固定 \(\omega>0\) 及 \(t_1=\tanh\omega<t_2=\tanh2\omega\)。
设 \(v\in\ell^2(\mathbb Z)\) 的 Fourier 函数支持于
\(\{\sin\xi\le t_1\}\)，且其系数满足 (18.11)。则
\[
\sup_{\sigma\in J,\ b\ge2\omega}
\|\mathcal P_{n,\sigma}(b)v\|
\le C n^{-1/2}\log^k(n+2).
\tag{18.13}
\]
负侧的对称命题将 \(b\le-2\omega\) 和支持
\(\{\sin\xi\ge-t_1\}\) 一并替换。常数允许依赖
\(\omega,J,C_v,k\)，但不依赖 \(b,n\)。

**证明。** 取光滑函数 \(\zeta(\xi)\)，使其在
\(\sin\xi\le t_1\) 上为 \(1\)，在
\(\sin\xi\ge(t_1+t_2)/2\) 上为 \(0\)。
记 \(v_L=\sum_{|s|\le L}v_s e_s\)、\(w_L=\zeta v_L\)，则
\[
\|w_L-v\|\le C L^{-1/2}\log^k(L+2),\qquad
\|w_L\|+\|\mathcal N w_L\|
\le C L^{1/2}\log^k(L+2).
\tag{18.14}
\]
第二式由 \(\sum_{|s|\le L}s^2|v_s|^2
\le C L\log^{2k}(L+2)\) 及乘法的 Leibniz 法则得到。

对全部 \(b\ge2\omega\)，在 \(w_L\) 的相位支撑上有
\[
a_b-1=\sinh(2b)(\tanh b-\sin\xi)\ge c_\omega e^{2b}.
\tag{18.15}
\]
同时
\(\|a_b'\|_\infty\le C e^{2b}\)，引理 18.1 的常数也不超过
\(C_J e^{2b}\)。在 命题 18.2 的高侧公式中用
\(u=w_L\)（本来已由固定间隙支持，不需额外阈值截断）。
设 \(g_b=c_\omega e^{2b}\)。直接微分得到
\[
\|e^{-t(A_b-1)}w_L\|
\le e^{-g_b t}\|w_L\|,
\]
\[
\|\mathcal N e^{-t(A_b-1)}w_L\|
\le e^{-g_b t}\|\mathcal N w_L\|
+Cte^{2b}e^{-g_b t}\|w_L\|.
\]
积分后再乘 引理 18.1 的 \(Ce^{2b}/n\)，全部 \(b\) 依赖消去，给出
\[
\|\mathcal P_n(b)w_L\|
\le C n^{-1}(\|w_L\|+\|\mathcal N w_L\|).
\tag{18.16}
\]
这里 命题 18.2 对光滑 \(w_L\) 的相同微分证明适用，其谱支撑由 (18.15)
保证。用投影范数不超过一控制 (18.14) 的逼近误差，并取 \(L=n\)，即得 (18.13)。负侧对称。证毕。

**消费者与边界。** 定理 18.3 可在长为 \(\sqrt n\) 的移动窗口上选择实际投影对角分支；推论 18.4 给模型三频率边界向量和残差的强误差；引理 18.5 支付完整 Euler 残差中 \(|k|\ge2\) 的统一几何频率和。单独的 推论 18.4 不把一阶能量交叉项自动平方，也不单独完成 F1。

## 19. 实际弱投影核、三频率试探向量与有限逆角速率

固定 \(J\Subset(1/4,1)\)、\(\omega=\log2\)。本节证明
\[
\sup_{\sigma\in J}|d_{n,2}(\sigma)-D_2(\sigma)|
\le C_J n^{-1/2}\log^4(n+2)\qquad(n\ge N_J).
\tag{19.1}
\]
所用次数输入已经建立：定理 18.3 的移动角列界、引理 18.5 对全部 \(|b|\ge2\omega\) 的统一谱分离界，以及推论 16.2、命题 16.3 的全部 Euler 频率振荡预算。以下完整展开实际核、残差与能量比较。

### 19.1 实际算子与两个精确变分公式

以下均采用第一变量线性内积。令
\[
\mathfrak h=\ell^2(\mathbb Z),\qquad
\mathscr H=\ell^2(\mathbb N_0),\qquad Ne_j=je_j,
\]
\[
P_n=\mathbf1_{\{0,\ldots,n\}}(N),\quad Q_n=I-P_n,\quad
\iota_ne_k=
\begin{cases}e_{n+k},&k\ge-n,\\0,&k<-n.\end{cases}
\]
于是 \(\iota_n\iota_n^*=I_{\mathscr H}\)，而
\(\iota_n^*\iota_n=\mathbf1_{\{k\ge-n\}}\)。实际 Fourier 矩阵
\(D_\sigma(u)\) 是酉群，满足 \(D_\sigma(u)D_\sigma(v)=D_\sigma(u+v)\)；
其矩阵由 [EG, §8] 定义。记
\[
c=\frac{1-q^2}{1+q^2},\qquad
\varsigma=c(1-q^2)=\frac{(1-q^2)^2}{1+q^2}.
\]
实际正乘子算子及其有限 Gram 压缩为
\[
\mathsf A_\sigma=c\sum_{m\in\mathbb Z}q^{|m|}D_\sigma(m\omega),
\qquad
\mathsf L_{n,\sigma}=P_n\mathsf A_\sigma P_n|_{\operatorname{ran}P_n},
\qquad
d_n=\langle\mathsf L_{n,\sigma}^{-1}e_n,e_n\rangle .
\tag{19.2}
\]
级数按算子范数绝对收敛。这里 \(\mathsf L_{n,\sigma}=I-K_{n,2}=\varsigma\mathsf G_{n,2}\)，与 §§1、10 的实际缩放一致，\(\mathsf G_{n,2}\) 仍专指未缩放的 Gram 矩阵。对固定 \(J\)，存在 \(0<a_J<b_J<\infty\)，使
\[
a_J I\le\mathsf A_\sigma,\mathsf L_{n,\sigma}\le b_J I.
\tag{19.3}
\]
这是标量符号
\(\varsigma/(1-2q\cos\tau+q^2)\) 的上下界；它与本文的
\(1\pm2q/(1+q^2)\) 界一致。

整个实际半线空间上的逆确实只有三种频率：
\[
\mathsf R_\sigma:=\mathsf A_\sigma^{-1}
=\varsigma^{-1}\{(1+q^2)I-qD_\sigma(\omega)-qD_\sigma(-\omega)\}.
\tag{19.4}
\]
这来自绝对收敛的几何级数相乘以及酉群关系。

<a id="eg-dinf-f1-501"></a>

**命题 19.1（EG-DINF-F1-501）。**（有限角的两种精确变分形式。） 对
\(x\in\operatorname{ran}P_n\)，令
\[
\mathcal J_n(x)=2\operatorname{Re}\langle x,e_n\rangle
-\langle\mathsf L_{n,\sigma}x,x\rangle .
\]
则
\[
d_n-\mathcal J_n(x)
=\langle\mathsf L_{n,\sigma}^{-1}
 (e_n-\mathsf L_{n,\sigma}x),e_n-\mathsf L_{n,\sigma}x\rangle .
\tag{19.5}
\]
同时
\[
d_n=\min_{\substack{z\in\mathscr H\\P_nz=e_n}}
 \langle\mathsf R_\sigma z,z\rangle .
\tag{19.6}
\]

**证明。** 对 \(x_*=\mathsf L_n^{-1}e_n\) 完成平方得到 (19.5)。
对 (19.6)，按 \(P_n,Q_n\) 分块 \(\mathsf R\)。它及
\(\mathsf R_{QQ}\) 均有严格正下界。对固定 \(z_P=e_n\)，唯一极小向量的
\(Q\) 块是 \(-\mathsf R_{QQ}^{-1}\mathsf R_{QP}e_n\)，极小值为
\[
\langle(\mathsf R_{PP}-\mathsf R_{PQ}\mathsf R_{QQ}^{-1}
 \mathsf R_{QP})e_n,e_n\rangle .
\]
直接相乘分块高斯分解，或解
\(\mathsf R(x_P,x_Q)=(y_P,0)\)，得到括号内算子恰是
\((P_n\mathsf R^{-1}P_n)^{-1}=\mathsf L_n^{-1}\)。证毕。

(19.5) 中残差的平方只控制 \(d_n-\mathcal J_n(x)\)。要与模型角
\(d_\infty\) 比较，仍必须另证 \(\mathcal J_n(x)-d_\infty\)；
下面的 §19.6 将逐项处理这个量。

### 19.2 模型向量及统一 Fourier 尾

Fourier 约定是 \(e_k\mapsto e^{ik\xi}\)，归一化圆周测度为
\(d\mu=d\xi/(2\pi)\)。令
\[
\Pi_\pm=M_{\mathbf1_{E_\pm}},\quad
E_\pm=\{\pm\sin\xi\ge3/5\},\qquad P_0=P_{\le0}.
\]
定义
\[
a_q=c(1-q^2\mathbf1_{E_+\cup E_-}),\qquad
G=(P_0M_{a_q}P_0|_{\operatorname{ran}P_0})^{-1}e_0,
\tag{19.7}
\]
\[
h_\pm=\Pi_\pm G,\qquad
r_+=G-h_+-q^2h_-,\quad r_-=G-h_--q^2h_+,\qquad
v_0=a_qG .
\tag{19.8}
\]
本节的 \(G=D_2g_{-,\sigma}\) 是逆算子列，零次系数为 \(D_2\)。本节局部记号 \(h_\pm,r_\pm\) 是 §17.4 对应归一化向量乘以 \(D_2\)，\(v_0=a_qG\) 也采用这一缩放；以下各式始终使用本节定义。

本文 §§5—6 的已审 Schur 解给出
\[
G_0=D_\infty=d_{\infty,2}(\sigma)
=\frac{1+q^2}{(1-q^2)^{1+\nu}},
\qquad \nu=\frac2\pi\arccos(3/5).
\tag{19.9}
\]
定义本身还给出
\[
P_0G=G,\quad P_0v_0=e_0,\quad
\Pi_\pm h_\pm=h_\pm,\quad \Pi_\pm r_\pm=0,
\tag{19.10}
\]
\[
\langle h_\pm,r_\pm\rangle=0,\qquad
\langle G,v_0\rangle=D_\infty .
\tag{19.11}
\]
最后一个等式使用 \(G\in\operatorname{ran}P_0\) 和 \(P_0v_0=e_0\)。
\(r_+\) 的相位支撑包含在 \(\{\sin\xi\le3/5\}\)，\(r_-\) 对称。

为说明所有常数所需的正则性，定义一个简单函数族：每个函数的
\(L^\infty\) 范数一致有界，除固定四个弧端点外分段 \(C^1\)，且
\[
|f'(\xi)|\le C/\operatorname{dist}(\xi,\Sigma),\qquad
\Sigma=\partial E_+\cup\partial E_-.
\tag{19.12}
\]
允许在 \(\Sigma\) 上没有点态极限；所有支撑陈述均按几乎处处解释。

<a id="eg-dinf-f1-502"></a>

**引理 19.2（EG-DINF-F1-502）。** \(G,h_\pm,r_\pm,v_0,v_0-e_0\) 以及常数函数 \(e_0\)
均属于这个族，常数可对 \(\sigma\in J\) 统一。它们的 Fourier 系数满足
\[
|f_k|\le C_J\frac{\log(2+|k|)}{1+|k|}.
\tag{19.13}
\]
特别地，对 \(L\ge1\)，
\[
\|f-\mathbf1_{\{|k|\le L\}}f\|_2
 \le C_J L^{-1/2}\log(L+2),\quad
\|\mathbf1_{\{|k|\le L\}}f\|_1\le C_J\log^2(L+2),
\tag{19.14}
\]
\[
\|\mathcal N\mathbf1_{\{|k|\le L\}}f\|_2
 \le C_J L^{1/2}\log(L+2),\qquad \mathcal Ne_k=ke_k .
\tag{19.15}
\]

**证明。** 命题 17.1 给出 \(G=D_2g_{-,\sigma}\)，而 \(D_2\) 及其固定阶参数导数在 \(J\) 上有界。命题 17.2 和推论 17.4 已经证明同一四端点上的边界正则性、系数界及两种截断尾；乘以 \(D_2\) 并作这里的有限线性组合，得到 (19.12)—(19.14)。最后
\[
\sum_{|k|\le L}k^2|f_k|^2
\le C_J\sum_{|k|\le L}\log^2(2+|k|)
\le C_J L\log^2(L+2)
\]
给出 (19.15)。这只消费 §17 的已证估计，不另设外函数或 Fourier 尾证明。证毕。

### 19.3 实际锐投影的弱核比较

对固定 \(b\ne0\)，定义
\[
\mathcal P_{n,\sigma}(b)
=\iota_n^*D_\sigma(-b)P_nD_\sigma(b)\iota_n.
\tag{19.16}
\]
由于 \(\iota_n\iota_n^*=I\)，这是 \(\mathfrak h\) 上的正交投影；
其在 \(k<-n\) 上为零。正 \(b\) 的极限投影是
\[
\Pi_b=M_{\mathbf1_{\{\sin\xi\ge\tanh b\}}}.
\]
负 \(b\) 同时反射弧。令 \(b>0\)，并记
\[
t=\tanh b,\quad \theta=\arccos t\in(0,\pi/2),\quad
\alpha=\theta/\pi<1/2.
\]
其矩阵为
\[
\Pi_b(r,s)=
\begin{cases}
i^{-(r-s)}\dfrac{\sin((r-s)\theta)}{\pi(r-s)},&r\ne s,\\[6pt]
\alpha,&r=s.
\end{cases}
\tag{19.17}
\]

#### 19.3.1 一个可核查的驻相公式

令 \(\mathfrak b_j=((\sigma)_j/j!)^{1/2}\)。[EG, (8.8)] 的生成函数
实际对每个 \(j,l\ge0\) 成立，取圆周系数给出
\[
D_\sigma(b)_{jl}
=i^{l-j}\frac{\mathfrak b_l}{\mathfrak b_j}\frac1{2\pi}
 \int_0^{2\pi}A_\sigma(v)e^{i(lH(v)-jv)}\,dv,
\tag{19.18}
\]
\[
A_\sigma(v)=(\cosh b)^{-\sigma}(1+te^{iv})^{-\sigma},
\quad H(v)=v-2\arg(1+te^{iv}).
\]
由于 \(t<1\)，幅度及所需导数在圆周上光滑且对 \(\sigma\in J\) 一致有界。

对 \(x=j/l\) 位于 \(1\) 的一个固定充分小邻域，恰有两个非退化驻点
\(V(x)\in(0,\pi)\)、\(2\pi-V(x)\)，其中
\[
H'(v)=\frac{1-t^2}{1+2t\cos v+t^2},\qquad
\cos V(x)=\frac{(1-t^2)/x-(1+t^2)}{2t}.
\tag{19.19}
\]
置
\[
\phi(x)=H(V(x))-xV(x),\qquad
\eta_\sigma(x)=-\sigma\arg(1+te^{iV(x)}).
\]
则一致地有
\[
D_\sigma(b)_{jl}
=i^{l-j}\left[
M_{l,j}\cos\gamma_{l,j}+O_{b,J}(l^{-3/2})\right],
\tag{19.20}
\]
\[
M_{l,j}=
\frac{2(\mathfrak b_l/\mathfrak b_j)|A_\sigma(V(j/l))|}
{\sqrt{2\pi lH''(V(j/l))}},
\qquad
\gamma_{l,j}=l\phi(j/l)+\eta_\sigma(j/l)+\pi/4.
\tag{19.21}
\]

这里可以自足验证余项：以随 \(x\) 光滑移动、导数一致有界的截断分离
两个驻点与非驻相部分。记局部相位为 \(\Phi_x(v)=H(v)-xv\)。后者分部积分两次为 \(O(l^{-2})\)。
每个驻点用
\(y=\operatorname{sgn}(v-V)\sqrt{2|\Phi_x(v)-\Phi_x(V)|}\)
的 Morse 坐标，把相位化为 \(\pm y^2/2\)；由一致非退化及原函数的
光滑性，变换后的紧支撑幅度 \(B\) 有统一 \(C^4\) 范数。
采用 \(\widehat B(\zeta)=\int B(y)e^{-i\zeta y}\,dy\)，有
\[
\int e^{il y^2/2}B(y)\,dy
=e^{i\pi/4}\sqrt{\frac{2\pi}{l}}\,
 \frac1{2\pi}\int\widehat B(\zeta)e^{-i\zeta^2/(2l)}\,d\zeta.
\]
此恒等式先插入 \(e^{-\varepsilon y^2}\)，使用 Gaussian 积分及 Fourier
反演，再由 \(\widehat B\in L^1\) 支配取极限。于是主项为
\(e^{i\pi/4}\sqrt{2\pi/l}B(0)\)，余项至多
\[
C l^{-3/2}\int \zeta^2|\widehat B(\zeta)|\,d\zeta
\le C l^{-3/2}\|B\|_{C^4}.
\]
负 Hessian 情形取共轭。两驻点的相位相差取共轭及整数
\(2\pi(l-j)\)，幅度也互为共轭，故相加正是 (19.20) 的余弦。
\(\mathfrak b_l/\mathfrak b_j\) 在所用紧指标比范围有统一上下界：
这可直接对
\(\mathfrak b_{k+1}/\mathfrak b_k=\sqrt{(k+\sigma)/(k+1)}\)
的对数求和得到。因此它不改变余项阶。

在 \(x=1\) 处有精确值
\[
V(1)=\pi-\theta,\quad H(V(1))=\theta,\quad
H''(V(1))=\frac{2t}{\sqrt{1-t^2}},\quad |A_\sigma(V(1))|=1.
\tag{19.22}
\]
而 \(\phi'(x)=-V(x)\)。

#### 19.3.2 实际 Christoffel–Darboux 恒等式与长窗口非对角界

记实际物理投影
\[
R_n(b)=D_\sigma(-b)P_nD_\sigma(b),\qquad
\mathfrak a_n=\sqrt{(n+1)(n+\sigma)}.
\]
对物理指标 \(j\ne k\)，有精确恒等式
\[
(j-k)R_n(b)_{jk}
=\frac{\sinh(2b)\mathfrak a_n}{2i}
\left\{
 \overline{D_\sigma(b)_{n+1,j}}D_\sigma(b)_{n,k}
+\overline{D_\sigma(b)_{n,j}}D_\sigma(b)_{n+1,k}
\right\}.
\tag{19.23}
\]
花括号内为加号。

**证明。** [EG, Proposition 8.5] 给出
\[
D_\sigma(b)ND_\sigma(-b)
=\cosh(2b)N+\tfrac\sigma2(\cosh(2b)-1)+\sinh(2b)Y_\sigma,
\]
其中 \(Y_\sigma=(A_+-A_-)/(2i)\)。
在有限支撑核上取交换子，并使用
\[
[Y_\sigma,P_n]=\frac{\mathfrak a_n}{2i}
 (|n+1\rangle\langle n|+|n\rangle\langle n+1|),
\]
得到 (19.23)。涉及 \(D_\sigma(\pm b)e_j\) 的次数算子运算有定义，
因为 [EG, Proposition 8.4] 保证其指数衰减。证毕。

存在固定 \(\delta_b>0\)，使全部充分大的 \(n\)，以及
\(|r|,|s|\le\delta_b n,\ r\ne s\)，有
\[
|\mathcal P_{n,\sigma}(b)_{rs}-\Pi_b(r,s)|
\le C_{b,J}\frac{1+|r|+|s|}{n}.
\tag{19.24}
\]
**推导。** 取 (19.20) 的 \(l=n,n+1\)，\(j=n+r\) 或 \(n+s\)。
固定 \(j\) 改变 \(l\) 时，(19.21) 以及精确相邻比给出
\[
M_{n+1,n+r}-M_{n,n+r}=O(n^{-3/2}),
\]
\[
\gamma_{n+1,n+r}-\gamma_{n,n+r}
=\theta+O((|r|+1)/n).
\tag{19.25}
\]
后一式也可从
\(\partial_l[l\phi(j/l)]=H(V(j/l))\)
直接积分一单位区间得到，\(\eta_\sigma\) 的贡献为 \(O(1/n)\)。
对同一 \(l=n\)，
\[
\gamma_{n,n+r}-\gamma_{n,n+s}
=-(\pi-\theta)(r-s)
 +O\!\left(\frac{(1+|r|+|s|)|r-s|}{n}\right).
\tag{19.26}
\]
此外
\[
\frac{\sinh(2b)\mathfrak a_n}{2}
 M_{n,n+r}M_{n,n+s}\sin\theta
=\frac1\pi+O((1+|r|+|s|)/n).
\tag{19.27}
\]
验证常数只需在 \(r=s=0\) 用 (19.22)，其余用函数在固定紧邻域的
Lipschitz 界；\(\mathfrak b_n/\mathfrak b_{n+r}=1+O(|r|/n)\)
由上述相邻比的对数求和得到。

利用实际矩阵对称性 \(D_{jk}=D_{kj}\)，把 (19.20) 代入 (19.23)。
两项的 \(i\) 因子与余弦差合并为
\[
i^{r-s}M_{n,n+r}M_{n,n+s}\sin\theta\,
 \sin(\gamma_{n,n+r}-\gamma_{n,n+s})
\]
乘以 \(\sinh(2b)\mathfrak a_n/2\)，再除以 \(r-s\)。
因为整数 \(d=r-s\) 满足
\(i^d\sin(-(\pi-\theta)d)=i^{-d}\sin(\theta d)\)，
这恰给出 (19.17) 的主项。
(19.25) 的误差在除以 \(|r-s|\) 后至多
\(C(1+|r|+|s|)/(n|r-s|)\)；
驻相余项至多 \(C/(n|r-s|)\)。
(19.26) 的相位误差乘 \(|\sin x-\sin y|\le|x-y|\)
给出 \(C(1+|r|+|s|)/n\)。
(19.27) 的幅度误差更小。合并即为 (19.24)。

#### 19.3.3 对角分支、投影尾和弱形式

令 \(L=\lfloor\sqrt n\rfloor\)。对全部 \(|s|\le L\)，
\[
|\mathcal P_{n,\sigma}(b)_{ss}-\alpha|
 \le C_{b,J} n^{-1/2}\log(n+2).
\tag{19.28}
\]
**证明。** 先控制实际投影列的尾。
(19.23) 及固定紧指标比的 \(O(n^{-1/2})\) 驻相界给出
\[
|R_n(b)_{n+r,n+s}|\le C/|r-s|
\]
当 \(|r|\le\delta_b n,\ r\ne s\) 时成立。
在 \(|r|>\delta_b n\)、物理指标 \(n+r\ge0\) 上，若 \(n\) 足够大，
\(|r-s|\ge\delta_b n/2\)。由 (19.23) 及固定近角系数
\(|D_{n,n+s}|+|D_{n+1,n+s}|\le Cn^{-1/2}\)，
\[
\sum_{\substack{|r|>\delta_b n\\r\ge-n}}
|R_n(b)_{n+r,n+s}|^2
\le \frac Cn\sum_{j\ge0}
 (|D_{n,j}|^2+|D_{n+1,j}|^2)\le C/n.
\tag{19.29}
\]
最后一步使用实际酉性。缺失 \(r<-n\) 上实际列为零。
于是
\[
\sum_{|r-s|>L}|\mathcal P_n(b)_{rs}|^2\le C/L.
\tag{19.30}
\]
由 (19.17)，模型列具有相同尾界。

设 \(t_s=\mathcal P_n(b)_{ss}\)。正交投影恒等式给出
\[
t_s-t_s^2=\sum_{r\ne s}|\mathcal P_n(b)_{rs}|^2,\qquad
\alpha-\alpha^2=\sum_{r\ne s}|\Pi_b(r,s)|^2.
\]
在 \(0<|r-s|\le L\) 上，(19.24) 的误差为 \(CL/n\)，
而两个核本身均为 \(C/|r-s|\)。
差平方和因此受
\(C(L/n)\sum_{d=1}^L d^{-1}\) 控制。
加 (19.30) 的两个尾，得到
\[
|t_s-t_s^2-\alpha+\alpha^2|
 \le C n^{-1/2}\log(n+2).
\]
定理 18.3 的式 (18.5) 给出对 \(|s|\le L\) 一致的
\(|t_s-\alpha|\le C n^{-1/4}\)。因为 \(\alpha<1/2\)，充分大的 \(n\)
上 \(|1-t_s-\alpha|\ge(1-2\alpha)/2>0\)。
将上式因子化为 \((t_s-\alpha)(1-t_s-\alpha)\)，得到 (19.28)。
有限多个小 \(n\) 并入常数。证毕。

<a id="eg-dinf-f1-503"></a>

**命题 19.3（EG-DINF-F1-503）。**（实际弱投影比较。） 固定 \(b=\omega\) 或 \(-\omega\)。
若 \(f_\sigma,g_\sigma\) 满足 (19.13)，其系数界在 \(J\) 上统一，则
\[
\sup_{\sigma\in J}
|\langle\mathcal P_{n,\sigma}(b)f_\sigma,g_\sigma\rangle
 -\langle\Pi_bf_\sigma,g_\sigma\rangle|
\le C_J n^{-1/2}\log^4(n+2).
\tag{19.31}
\]

**证明。** 先取 \(b>0\)。令 \(E_n=\mathcal P_n(b)-\Pi_b\)，
\(f=f_L+f^L\)、\(g=g_L+g^L\)，在 \(|k|\le L=\lfloor\sqrt n\rfloor\)
截断。有限头部的非对角项由 (19.24) 控制为
\[
C(L/n)\|f_L\|_1\|g_L\|_1
 \le C n^{-1/2}\log^4(n+2).
\]
对角项单独用 (19.28) 与 Cauchy–Schwarz，至多
\(C n^{-1/2}\log(n+2)\|f\|_2\|g\|_2\)；这里不再对对角项使用
两个 \(\ell^1\) 范数。
定理 18.3 的式 (18.5) 给出
\(\|E_nf_L\|\le Cn^{-1/4}\|f_L\|_1
\le Cn^{-1/4}\log^2(n+2)\)，\(g_L\) 同理。
所以两个头尾交叉项由 (19.14) 及 \(E_n=E_n^*\) 控制为
\(Cn^{-1/2}\log^3(n+2)\)。
尾尾项用 \(\|E_n\|\le2\)，得到
\(Cn^{-1/2}\log^2(n+2)\)。四项相加证明 (19.31)。

负 \(b\) 时，实际 \(D(-b)=\overline{D(b)}\)，故实际投影核取共轭；
模型弧也取 \(\xi\mapsto-\xi\) 的反射，其核同样取共轭。
对上述实变量界取共轭，常数与结论保持不变。证毕。

(19.31) 控制一阶弱交叉项，特别适用于
\(h_\pm\in\operatorname{ran}\Pi_\pm\)、
\(r_\pm\in\ker\Pi_\pm\)。它的内容强于仅对这些向量给出
\(n^{-1/4}\) 的范数误差。

### 19.4 非零频率耦合与高频谱分离

以下统一写
\[
\Delta_n=n^{-1/2}\log^4(n+2).
\tag{19.32}
\]

<a id="eg-dinf-f1-504"></a>

**命题 19.4（EG-DINF-F1-504）。**（模型向量的全部实际谐波耦合。）
对任意两个满足 (19.13) 的模型向量 \(f,g\)，
\[
\sup_{\sigma\in J}\sum_{m\ne0}q^{|m|}
|\langle D_\sigma(m\omega)\iota_nf,\iota_ng\rangle|
\le C_J\Delta_n.
\tag{19.33}
\]
每个固定 \(m\ne0\) 的同型界亦成立；将 \(m\) 换成 \(k-j\)，
固定 \(j\in\{-1,0,1\}\)，并以 \(q^{|k|}\) 求和于 \(k\ne j\)，仍有同界。

**证明。** 在 \(|s|\le R=\lfloor n/3\rfloor\) 截断 \(f,g\)。
它们的实际提升支持在 \([n-R,n+R]\)，指标比至多二。
推论 16.2 与有限双和给出头头部分
\[
C_Jn^{-1/2}\|f_R\|_1\|g_R\|_1
 \le C_J\Delta_n .
\]
使用实际酉性、\(\|\iota_n\|\le1\)、(19.14) 与
\(\sum_mq^{|m|}\le C_J\)，所有含尾部的项之和至多
\(C_Jn^{-1/2}\log(n+2)\)。
这里截断是 \(n/3\)，没有将最大最小指标比为三的更宽窗口冒充
输入 推论 16.2 的范围。最后，固定频率由非负总和中取一项得到，
其 \(q^{-|m|}\) 是固定 \(J,m\) 常数；移位权重满足
\(q^{|k|}\le q^{-|j|}q^{|k-j|}\)，得到最后的陈述。证毕。

<a id="eg-dinf-f1-505"></a>

**命题 19.5（EG-DINF-F1-505）。**（完整高频残差的统一泄漏。）
对全部整数 \(k\ge2\)，
\[
\|P_nD_\sigma(k\omega)\iota_nr_+\|
 \le C_Jn^{-1/2}\log(n+2),
\tag{19.34}
\]
而 \(k\le-2,r_-\) 满足同型界。常数与 \(k\) 无关。

**证明。** 由 (19.10)，\(r_+\) 支持于
\(\{\sin\xi\le\tanh\omega\}\)，并由 引理 19.2 满足 (19.13)。
因此 引理 18.5 可直接应用。因为
\[
\|P_nD_\sigma(b)\iota_nf\|^2
=\langle\mathcal P_n(b)f,f\rangle
=\|\mathcal P_n(b)f\|^2,
\]
实际物理范数等于该投影范数。负侧同理。证毕。

这个使用特别依赖高频残差始终是同一个 \(r_+\) 或 \(r_-\)，而不具有
随 \(k\) 移动的奇点；根本的谱间隙是
\(\tanh(2\omega)-\tanh\omega>0\)。

### 19.5 两个相反临界频率在 \(Q_n\) 上的重叠

<a id="eg-dinf-f1-506"></a>

**命题 19.6（EG-DINF-F1-506）。** 对任意两个满足 (19.13) 的模型向量 \(f,g\)，
\[
\sup_{\sigma\in J}
|\langle D_\sigma(\omega)\iota_nf,
 Q_nD_\sigma(-\omega)\iota_ng\rangle|
\le C_J\Delta_n.
\tag{19.35}
\]
\(f,g\) 无需有额外的相位支撑。

**证明。** 首先在 \(|k|\le R=\lfloor n/3\rfloor\) 截断 \(f,g\)；
由投影、酉算子及 \(\iota_n\) 的收缩性，改变配对造成
\(O_J(n^{-1/2}\log(n+2))\) 的误差。
下面用 \(f_R,g_R\) 而省略下标。置
\[
u=D_\sigma(\omega)\iota_nf,\quad
v=D_\sigma(-\omega)\iota_ng,\quad
C=\cosh(2\omega)>1,
\]
\[
H_\pm=D_\sigma(\pm\omega)ND_\sigma(\mp\omega).
\]
有限支撑输入经实际 \(D_\sigma(\pm\omega)\) 后由 [EG, Proposition 8.4] 指数衰减，故 \(u,v\in\operatorname{Dom}N\)。另由定义，\(u\in\operatorname{Dom}H_+\)、\(v\in\operatorname{Dom}H_-\)，而
\[
\|(H_+-n)u\|=\|\mathcal Nf\|
 \le C_J\sqrt n\log(n+2),\qquad
\|(H_--n)v\|\le C_J\sqrt n\log(n+2).
\tag{19.36}
\]
在 \(\operatorname{Dom}N\) 上，
\[
H_++H_-=2CN+\sigma(C-1)I.
\tag{19.37}
\]
这是 [EG, Proposition 8.5] 的两个符号相加。
若要从有限支撑推广到 \(\operatorname{Dom}N\)，三对角系数至多线性增长，
故其表达式受 \(C_J(\|w\|+\|Nw\|)\) 控制；坐标截断及
\(H_\pm\) 的闭性就给出包含关系
\(\operatorname{Dom}N\subset\operatorname{Dom}H_\pm\)
及 (19.37)。

定义对角算子
\[
F_n=\frac{Q_n}{2CN+\sigma(C-1)-2n}.
\tag{19.38}
\]
它在 \(j\le n\) 上为零，在 \(j>n\) 上的分母有统一正下界
\(2(C-1)j\)。因此 \(\|F_n\|\le C_J/n\)，且
\(F_n\mathscr H\subset\operatorname{Dom}N\)。
使用第一变量线性内积以及 (19.37) 得到精确恒等式
\[
\begin{aligned}
\langle u,Q_nv\rangle
={}&\langle(H_+-n)u,F_nv\rangle
+\langle u,F_n(H_--n)v\rangle\\
&+\langle u,[H_-,F_n]v\rangle .
\end{aligned}
\tag{19.39}
\]
例如先写
\(Q_n=(H_++H_--2n)F_n\)，第一项用 \(H_+\) 自伴性移动，
第二项用
\((H_--n)F_n=F_n(H_--n)+[H_-,F_n]\)。
所有次数算子作用均因上述域陈述而有定义。

(19.36) 和 \(\|F_n\|\le C/n\) 把前两项控制为
\(C_Jn^{-1/2}\log(n+2)\)。
交换子只来自 \(H_-\) 的两个相邻带。若
\(F_n(j)=(2Cj+\sigma(C-1)-2n)^{-1}\)、\(j\ge n+1\)，
\[
|F_n(j+1)-F_n(j)|
=\frac{2C}{(2Cj+\sigma(C-1)-2n)
 (2C(j+1)+\sigma(C-1)-2n)}.
\]
乘 \(H_-\) 的 \(O(j+1)\) 带系数后，在 \(j\ge n+1\) 上至多
\(C_J/(j+1)\le C_J/n\)。故这些带形成范数 \(O(1/n)\) 的有界算子。
在 \(j<n\) 上交换子为零。唯一跳跃是 \((n,n+1)\) 这一对指标，
其带系数有界，故贡献至多
\[
C_J\bigl(|u_n||v_{n+1}|+|u_{n+1}||v_n|\bigr).
\tag{19.40}
\]
对所用有限带输入，固定频率 \(\pm\omega\) 的 命题 16.1 或
(19.20) 给出每个近角矩阵元 \(O_J(n^{-1/2})\)。
于是
\[
|u_n|+|u_{n+1}|+|v_n|+|v_{n+1}|
 \le C_J n^{-1/2}\log^2(n+2)
\tag{19.41}
\]
（充分大的 \(n\) 时所有输入指标与 \(n,n+1\) 之比都位于二以内）。
(19.40) 因而是 \(O_J(n^{-1}\log^4(n+2))\)。
加前两项、交换子内部项和截断误差，得到 (19.35)。证毕。

取共轭并交换 \(f,g\)，还得到
\(\langle Q_nD_\sigma(-\omega)\iota_nf,
D_\sigma(\omega)\iota_ng\rangle\) 的同型界。

### 19.6 真实试探向量与完整一阶能量比较

以下省略固定 \(\sigma,n\) 的下标，写 \(D_j=D_\sigma(j\omega)\)。
定义整个物理空间上的三频率向量
\[
x^{\rm base}=\iota_nG-qD_1\iota_nh_+-qD_{-1}\iota_nh_-,
\qquad z^{\rm base}=\mathsf A_\sigma x^{\rm base}.
\tag{19.42}
\]
由 (19.2) 的绝对几何级数及酉群关系，有实际恒等式
\[
z^{\rm base}=\iota_nv_0
+c\sum_{k\ge1}q^kD_k\iota_nr_+
+c\sum_{k\le-1}q^{|k|}D_k\iota_nr_- .
\tag{19.43}
\]
例如 \(k\ge1\) 的系数是
\(cq^k[G-h_+-q^2h_-]=cq^kr_+\)，中央系数是 \(v_0\)。
该式在物理 \(\mathscr H\) 的范数中绝对收敛；这一步没有调用实际投影的
嵌套或正负频率正交性。

置
\[
y=Q_nx^{\rm base},\qquad
\ell=P_nz^{\rm base}-e_n,\qquad
x=P_nx^{\rm base}=x^{\rm base}-y .
\tag{19.44}
\]
我们分别证明残差足够小和一阶能量足够接近。

#### 19.6.1 两个约束误差及实际残差

由于 \(G\in\operatorname{ran}P_0\)，有 \(Q_n\iota_nG=0\)。
若 \(h=h_\pm\)，\(\Pi_\pm h=h\)，则由 (19.31)
\[
\begin{aligned}
\|Q_nD_{\pm1}\iota_nh\|^2
&=\|\iota_nh\|^2-\langle\mathcal P_n(\pm\omega)h,h\rangle\\
&\le \|h\|^2-\langle\Pi_\pm h,h\rangle+C_J\Delta_n
\le C_J\Delta_n.
\end{aligned}
\tag{19.45}
\]
故 \(\|y\|\le C_J\sqrt{\Delta_n}\)。

同时 \(P_n\iota_nv_0=e_n\) 精确成立，因为 \(P_0v_0=e_0\)。
对于 \(r=r_\pm\)，\(\Pi_\pm r=0\)，(19.31) 给出
\[
\|P_nD_{\pm1}\iota_nr\|^2
=\langle\mathcal P_n(\pm\omega)r,r\rangle
\le C_J\Delta_n.
\tag{19.46}
\]
在 (19.43) 的其余 \(|k|\ge2\) 项上使用 (19.34)，其常数与频率无关；
\(\sum q^{|k|}\le C_J\)。
因而
\[
\|\ell\|\le C_J\sqrt{\Delta_n},\qquad
\|e_n-\mathsf L_nx\|
=\|-\ell+P_n\mathsf A_\sigma y\|
\le C_J\sqrt{\Delta_n}.
\tag{19.47}
\]
(19.3) 与 (19.5) 遂给出
\[
0\le d_n-\mathcal J_n(x)\le C_J\Delta_n .
\tag{19.48}
\]

#### 19.6.2 角线性项和完整未投影能量

我们有
\[
\langle x^{\rm base},e_n\rangle=D_\infty+O_J(\Delta_n),
\tag{19.49}
\]
因为中央项是 \(G_0=D_\infty\)，另外两项由 (19.33) 的固定非零频率
版本控制，其中 \(e_0\) 亦满足 (19.13)。

并且
\[
\langle x^{\rm base},z^{\rm base}\rangle
=D_\infty+O_J(\Delta_n).
\tag{19.50}
\]
为验证这一点，将 (19.42)—(19.43) 按实际频率展开。
只在相同频率配对时没有 \(D_{k-j}\) 的非零振荡。
这些三项的模型值恰是
\[
\langle G,v_0\rangle-cq^2\langle h_+,r_+\rangle
-cq^2\langle h_-,r_-\rangle=D_\infty
\]
（由 (19.11)）。实际 \(\iota_n\) 配对与模型配对的差是丢失
\(k<-n\) 的两个尾部的内积，其绝对值为
\(O_J(n^{-1}\log^2(n+2))\)。
其余全部频率配对由 (19.33) 控制；固定
\(j\in\{-1,0,1\}\) 的移位权重至多多一个固定因子 \(q^{-1}\)。
这证明 (19.50)，同时证明所用无穷标量和绝对可控。

#### 19.6.3 关键一阶项 \(\langle y,z^{\rm base}\rangle\)

下面证明
\[
|\langle y,z^{\rm base}\rangle|\le C_J\Delta_n .
\tag{19.51}
\]
\(y\) 只有两个项
\(-qQ_nD_j\iota_nh_j\)，\(j=1,-1\)；
约定 \(h_1=h_+\)、\(h_{-1}=h_-\)。
对 (19.43) 分成以下四类。

**中央频率 \(k=0\)。** 把 \(Q_n\) 移到 \(\iota_nv_0\) 一侧。
由于 \(P_0v_0=e_0\)，精确地
\[
Q_n\iota_nv_0=\iota_n(v_0-e_0).
\]
该向量是固定模型向量。故这类项成为非零频率 \(D_j\) 的普通配对，
由 (19.33) 控制为 \(O_J(\Delta_n)\)。

**同一临界频率 \(k=j\)。** 置 \(r_j=r_+\) 或 \(r_-\)，有
\[
\begin{aligned}
\langle Q_nD_j\iota_nh_j,D_j\iota_nr_j\rangle
={}&\langle\iota_nh_j,\iota_nr_j\rangle\\
&-\langle\mathcal P_n(j\omega)h_j,r_j\rangle .
\end{aligned}
\tag{19.52}
\]
模型中的两个对应内积都为零，因为
\(\Pi_jh_j=h_j,\Pi_jr_j=0\)。
第一项只有 \(O_J(n^{-1}\log^2(n+2))\) 的丢失尾配对；
第二项由弱比较 (19.31) 为 \(O_J(\Delta_n)\)。
这里使用弱交叉形式；单纯的强投影范数误差不能给出所需平方量级。

**相反临界频率 \(k=-j\)。** 使用 (19.35) 及其共轭对称版本，
直接得到 \(O_J(\Delta_n)\)。两侧向量分别为固定 \(h_j,r_{-j}\)，
满足它的系数假设。

**其余频率 \(|k|\ge2\)。** 写 \(Q_n=I-P_n\)。
未投影配对为非零频率 \(D_{k-j}\) 的普通配对，全部带权和由 (19.33)
控制为 \(O_J(\Delta_n)\)。
投影配对的绝对值至多
\[
\|\iota_nh_j\|\,\|P_nD_k\iota_nr_{\operatorname{sgn}k}\|
\le C_Jn^{-1/2}\log(n+2)
\]
（命题 19.5）；对 \(cq^{|k|}\) 求和后仍同阶。
这四类覆盖 (19.43) 的全部项，故 (19.51) 成立。

#### 19.6.4 结论

由 \(x=x^{\rm base}-y\)、\(z^{\rm base}=\mathsf A_\sigma x^{\rm base}\)，
有精确能量展开
\[
\begin{aligned}
\mathcal J_n(x)
={}&2\operatorname{Re}\langle x^{\rm base},e_n\rangle
-\langle x^{\rm base},z^{\rm base}\rangle\\
&+2\operatorname{Re}\langle y,z^{\rm base}\rangle
-\langle\mathsf A_\sigma y,y\rangle .
\end{aligned}
\tag{19.53}
\]
最后一项由 (19.3)、(19.45) 为 \(O_J(\Delta_n)\)。
代入 (19.49)—(19.51)，得到
\(\mathcal J_n(x)=D_\infty+O_J(\Delta_n)\)。
再与 (19.48) 合并，证明 (19.1)。

<a id="eg-dinf-f1-507"></a>

**定理 19.7（EG-DINF-F1-507）。** 以上已经证明实际有限 Gram 逆角在每个固定 \(J\Subset(1/4,1)\) 上满足 (19.1)。
因为实际角与模型角均有统一严格正下界，它亦给出
\[
\sup_{\sigma\in J}
|\log d_n(\sigma)-\log D_\infty(\sigma)|\le C_J\Delta_n,
\]
\[
\sup_{\sigma\in J}
|\log d_n(\sigma)-\log d_{n+1}(\sigma)|\le C_J\Delta_n.
\tag{19.54}
\]
后一个量是 F1 参数导数传递所需的实际函数值输入。不能在缺少
共同复邻域有界全纯性与相应导数传递命题时，直接对这个实轴大
\(O\) 式求导。

## 20. 参数响应速率及原测度的显式后果

### 20.1 本节消费的唯一次数输入

对每个固定紧区间 \(J\Subset(1/4,1)\)，定理 19.7 已证明
\[
\sup_{\sigma\in J}|d_{n,2}(\sigma)-D_2(\sigma)|
\le C_J(n+1)^{-1/2}\log^4(n+2)
\quad(n\ge N_J).
\tag{20.1}
\]
\(C_J<\infty,N_J\) 可依赖 \(J\)。这里是实际有限 Gram 角，未用任何频率扩维有限角替代它。其完整的弱投影、全频率与变分证明在 §19。

### 20.2 统一一阶参数速率及 F1

<a id="eg-dinf-f1-601"></a>

**定理 20.1（EG-DINF-F1-601）。** 对每个固定
\(J\Subset(1/4,1)\)，存在 \(C_J<\infty,N_J\)，使全部 \(n\ge N_J\) 满足
\[
\sup_{\sigma\in J}|d'_{n,2}(\sigma)-D'_2(\sigma)|
\le C_J(n+1)^{-1/2}\log^6(n+2),
\tag{20.2}
\]
\[
\sup_{\sigma\in J}|\rho_{n,2}(\sigma)|
\le C_J(n+1)^{-1/2}\log^6(n+2).
\tag{20.3}
\]
特别地，实际 \(p=2,\sigma=1/2\) 满足完整 F1：
\[
\forall\varepsilon>0\ \exists C_\varepsilon<\infty\
\exists N_\varepsilon\ \forall n\ge N_\varepsilon:\quad
|\rho_{n,2}(1/2)|\le C_\varepsilon(n+1)^{-1/2+\varepsilon}.
\tag{20.4}
\]

**证明。** 固定稍大的 \(J^+\Subset(1/4,1)\)，使 \(J\subset\operatorname{int}J^+\)。
实际角元的局部统一全纯延拓已在命题 15.2、推论 15.5 中无条件证明；闭式
\[
D_2(z)=\frac{1+2^{-2z}}{(1-2^{-2z})^{1+\nu}}
\]
在 \(\Re z>0\) 取由正实参数连续确定的解析分支。因此，对每个
\(\sigma_0\in J\)，存在与 \(n\) 无关的圆盘，使
\(f_n(z)=d_{n,2}(z)-D_2(z)\) 全纯且有共同上界 \(M_{\sigma_0}\)。
缩小圆盘，使其所用实直径位于 \(J^+\)。

在对应的标准化实区间 \([-1,1]\) 上，(20.1) 给
\[
x_n:=\|f_n\|_\infty\le C_{J^+}(n+1)^{-1/2}\log^4(n+2).
\]
Chebyshev 系数同时受 \(2x_n\) 与 \(2M_{\sigma_0}2^{-k}\) 控制。
在整个 \(|t|\le1/2\) 上，
\[
|T_k'(t)|
=\left|\frac{k\sin(k\arccos t)}{\sqrt{1-t^2}}\right|
\le \frac2{\sqrt3}k.
\]
所以式 (15.16) 的同一截断预算在此较小实区间上一致成立。
取 \(N=\lceil\log_2(n+2)\rceil\)，有限头部至多
\(C x_n(N+1)^2\)，导数尾至多
\(C M_{\sigma_0}(N+2)2^{-N}\)。
后者是 \(O(n^{-1}\log(n+2))\)，被前者的
\(O(n^{-1/2}\log^6(n+2))\) 控制。缩放回原实区间后只增加固定常数。
由这些最终较小实开区间选取 \(J\) 的有限覆盖，就得到 (20.2)。

实际 \(d_n\) 在 \(J^+\) 上有与 \(n\) 无关的正下界，\(D_2\) 也有正下界；
\(D_2'\) 在紧区间有界。故
\[
\frac{d_n'}{d_n}-\frac{D_2'}{D_2}
=\frac{d_n'-D_2'}{d_n}
+D_2'\frac{D_2-d_n}{d_nD_2}
\]
受 (20.1)—(20.2) 的同一 \(n^{-1/2}\log^6 n\) 界控制。
在精确有限次数恒等式 (13.8) 中取相邻差，公共 \(D_2'/D_2\) 消去，
得到 (20.3)；将 \(n+1\) 换成 \(n+2\) 的因子只改变共同常数。

取包含 \(1/2\) 的一个固定 \(J\)，由
\(\log^6(n+2)\le C_\varepsilon(n+1)^\varepsilon\)
得到 (20.4)。这个初等界可由
\(e^{-\varepsilon t}(t+C)^6\) 在 \(t\ge0\) 上有有限最大值直接得到。
所有常数及起始次数均先于 \(n\) 固定，没有要求复域中的同阶误差。
证毕。

### 20.3 同一速率的必要消费者

记 \(r=2^{-2\sigma},\eta=1-\nu\)。对每个固定
\(J\Subset(1/4,1)\)，定义
\[
L_\gamma(\sigma)=(1-r)^{\eta/2},\qquad
L_h(\sigma)=(1-r)^{-\eta}.
\]
由已经证明的精确有限次数身份 (10.7)，有
\[
\frac{\gamma_n(\{2\},\sigma)}{\gamma_n(\varnothing,\sigma)}
=\sqrt{\varsigma d_n},\quad
\frac{h_n^{(2)}}{h_n^{(0)}}=\frac1{\varsigma d_n},\quad
\frac{a_n(\{2\},\sigma)}{a_n(\varnothing,\sigma)}
=\sqrt{\frac{d_n}{d_{n+1}}}.
\tag{20.5}
\]

<a id="eg-dinf-f1-602"></a>

**推论 20.2（EG-DINF-F1-602）。** (20.1)—(20.2) 给出
\[
\left\|
\frac{\gamma_n(\{2\},\cdot)}{\gamma_n(\varnothing,\cdot)}
-L_\gamma
\right\|_{C^0(J)}
+\left\|\frac{h_n^{(2)}}{h_n^{(0)}}-L_h\right\|_{C^0(J)}
+\left\|\frac{a_n(\{2\},\cdot)}{a_n(\varnothing,\cdot)}-1\right\|_{C^0(J)}
=O_J(n^{-1/2}\log^4(n+2)),
\tag{20.6}
\]
这三个差的 \(C^1(J)\) 范数则为
\(O_J(n^{-1/2}\log^6(n+2))\)。对实际乘子对角元，
\[
V_{nn,2}(\sigma)=
\psi(n+\sigma)-\log(2\pi)
-\frac{2(\log2)\eta\,r}{1-r}
+O_J(n^{-1/2}\log^6(n+2)),
\tag{20.7}
\]
其中余项仅断言函数值的统一界，并有
\[
V_{n+1,n+1,2}(\sigma)-V_{nn,2}(\sigma)
=\frac1{n+\sigma}
+O_J(n^{-1/2}\log^6(n+2)).
\tag{20.8}
\]
在 \(\sigma=1/2\) 处，(20.8) 正是 F1 的原始下游验收式；
(20.7) 的显式常数位移为 \(-2(\log2)\eta\)。

**证明。** \(d_n,D_2,\varsigma\) 在 \(J\) 上有统一正下界及上界，
\(\varsigma\) 及其导数有界。对 (20.5) 的平方根、倒数及商用普通链式法则：
函数差由 (20.1) 控制，一次导数差由 (20.1)—(20.2) 控制；
\(\varsigma D_2=(1-r)^\eta\) 给两个显式极限。相邻 \(d_n/d_{n+1}\)
的共同极限为一，得到第三个误差。
(20.7) 直接来自精确式 (13.9) 与已估计的
\(d_n'/d_n-D_2'/D_2\)，(20.8) 则来自有限次数精确式 (13.10) 和 (20.3)。
没有对不可求和的相邻误差沿 \(n\) 求和，也没有从单独增量估计倒推出
(20.7)。证毕。

## 21. 中心参数单对数响应的研究目标与证明入口

闭式 D1—D5、实际单素数定性推广 E1—E3 以及原中心响应候选 F1 已由前文建立。本部分继续处理同一实际 \(p=2,\sigma=1/2\) 响应的对数损失。准确目标为
\[
\exists C\in(0,\infty)\ \exists N\in\mathbb N\ \forall n\ge N:\qquad
|\rho_{n,2}(1/2)|\le C(n+1)^{-1/2}\log(n+2).
\tag{21.1}
\]
这个目标沿用稳定标签 EG-DINF-F2-001，其完整证明定位于定理 25.1。§22 建立单对数的解析传递；§23 证明固定模型向量在全部实际 Euler 频率下的无对数标量配对；§24 以双侧谱比较与完整物理变分得到固定实邻域的无对数角元误差；§25 连接真实相邻恒等式并给出下游后果。旧 §21 的开放问题定位由此转为已证目标的导航，不另保留第二套证明。

§§14—20 的原 F1 证明保持其原始内容和有效范围。新证明没有把模型有限 Toeplitz 角替代实际有限 Gram 角，没有把单独残差平方当作完整能量差，也没有对实轴大 \(O\) 式直接求导。单对数是否必要属于另一个断言，准确问题在 §26。

## 22. 实际参数导数的单对数传递

本节消费 §15.2 已建立的实际共同复邻域，把实小量到中心导数小量的对数损失从两次减至一次。旧引理 15.3 继续成立；此处给出更强的传递估计及实际消费者。

### 22.1 多项式在区间内部的一阶估计

<a id="eg-dinf-f2-101"></a>

**引理 22.1（EG-DINF-F2-101）。** 存在绝对常数 \(B=1+2e\)，使每个整数 \(N\ge1\) 和每个次数不超过 \(N\) 的复系数多项式 \(P\) 都满足
\[
|P'(0)|\le BN\|P\|_{L^\infty([-1,1])}.
\tag{22.1}
\]
本引理的消费者是下一节 Chebyshev 截断的整体估计；不需要最优 Bernstein 常数。

**证明。** 记 \(S=\|P\|_{[-1,1]}\)，并令
\[
Q(z)=z^N P\!\left(\frac{z+z^{-1}}2\right).
\]
把 \(P\) 按幂展开可见 \(Q\) 是次数不超过 \(2N\) 的多项式，且在 \(|z|=1\) 上
\[
|Q(e^{i\theta})|=|P(\cos\theta)|\le S.
\]
最大模原理给 \(|Q|\le S\) 于闭单位圆盘。多项式
\(\widetilde Q(w)=w^{2N}Q(w^{-1})\) 在单位圆上亦受 \(S\) 控制，所以对 \(|z|\ge1\)
\[
|Q(z)|\le S|z|^{2N}.
\]
固定 \(|z_0|=1\)，在以 \(z_0\) 为中心、半径 \(1/(2N)\) 的圆上，有
\[
|Q(z)|\le S\left(1+\frac1{2N}\right)^{2N}\le eS.
\]
Cauchy 导数公式给 \(|Q'(z_0)|\le2eNS\)。由
\[
P(\cos\theta)=e^{-iN\theta}Q(e^{i\theta})
\]
微分得到
\[
\left|\frac{d}{d\theta}P(\cos\theta)\right|
\le NS+2eNS.
\]
取 \(\theta=\pi/2\)，即得 (22.1)。同一计算还给出
\[
|P'(t)|\le \frac{BN}{\sqrt{1-t^2}}S\qquad(-1<t<1),
\tag{22.2}
\]
因而在 \(|t|\le1/2\) 上常数至多增加 \(2/\sqrt3\)。若 \(S=0\)，多项式恒零，结论同样成立。证毕。

**来源边界。** 上述证明完全写出，仅使用最大模原理与 Cauchy 公式。其结论是经典 Bernstein 内点估计的一个非最优常数版本；检索到的原始作者文献为 H. Queffélec 与 R. Zarouf, “On Bernstein's inequality for polynomials”, arXiv:1903.10801v1 (2019)。本节不将该文最优常数或未读取的扩展作为输入。

### 22.2 固定复邻域中的单对数传递

<a id="eg-dinf-f2-102"></a>

**定理 22.2（EG-DINF-F2-102）。** 固定 \(r>0\)、实数 \(\sigma_*\) 及 \(M_0>0\)。设 \(f\) 在圆盘 \(|z-\sigma_*|<r\) 中全纯，且 \(|f(z)|\le M_0\)。令 \(h=r/2\) 及
\[
x=\sup_{|\sigma-\sigma_*|\le h}|f(\sigma)|.
\]
则存在只依赖于 \(h\) 的常数 \(C_h<\infty\)，使 \(0<x\le M_0\) 时
\[
|f'(\sigma_*)|
\le C_h x\,[1+\log(M_0/x)].
\tag{22.3}
\]
若 \(x=0\)，则 \(f'(\sigma_*)=0\)。这是真实函数类的无条件定理，消费者是实际相邻对数差；没有引入尚未证明的算术假设。

**证明。** 设 \(F(t)=f(\sigma_*+ht)\)。参数 \(2\) 的 Bernstein 椭圆闭包位于 \(|t|<2\)，因为其半长轴为 \(5/4<2\)。在该椭圆内的 Chebyshev 展开为
\[
F(t)=a_0+\sum_{k\ge1}a_kT_k(t).
\]
令 \(H(w)=F((w+w^{-1})/2)\)。它在包含闭环带 \(1/2\le|w|\le2\) 的开邻域中全纯，并满足 \(H(w)=H(w^{-1})\)。在 \(|w|=2\) 上使用 Laurent 系数公式，得
\[
|a_k|\le2M_0\,2^{-k}\qquad(k\ge1).
\tag{22.4}
\]
因此对 \(P_N(t)=a_0+\sum_{1\le k\le N}a_kT_k(t)\) 有
\[
\|P_N\|_{[-1,1]}
\le x+2M_0\sum_{k>N}2^{-k}
=x+2M_0\,2^{-N}.
\tag{22.5}
\]
在 \(t=0\)，\(|T_k'(0)|\le k\)，故
\[
|F'(0)-P_N'(0)|
\le2M_0\sum_{k>N}k2^{-k}
=2M_0(N+2)2^{-N}.
\tag{22.6}
\]
对整体 \(P_N\) 使用 (22.1)，而不是分别估计其低阶系数，得到对每个 \(N\ge1\)
\[
|F'(0)|
\le BN\bigl(x+2M_0\,2^{-N}\bigr)
+2M_0(N+2)2^{-N}.
\tag{22.7}
\]
取 \(N=\max\{1,\lceil\log_2(M_0/x)\rceil\}\)，则 \(M_0 2^{-N}\le x\)，且
\(N+2\le C[1+\log(M_0/x)]\)。将 (22.7) 除以 \(h\)，得到 (22.3)。若 \(x=0\)，由恒等定理 \(f\) 在圆盘内恒零。证毕。

对主稿引理 15.3 的准确改进是把传递代价从两次对数减至一次；旧引理本身仍然成立，旧证明无需撤销。改进由低阶多项式的整体范数产生，不改变实际复解析输入。

### 22.3 实际相邻响应的消费者

<a id="eg-dinf-f2-103"></a>

**推论 22.3（EG-DINF-F2-103）。** 令 \(\sigma_*=1/2\)，并取主稿命题 15.2 已建立的实际共同圆盘半径 \(r\)、对数界 \(M\)。固定 \(h=r/2\) 和
\[
I_*=[1/2-h,1/2+h],\qquad
x_n=\sup_{\sigma\in I_*}
|\log d_{n,2}(\sigma)-\log d_{n+1,2}(\sigma)|.
\tag{22.8}
\]
存在与 \(n\) 无关的 \(C<\infty\)，使 \(x_n>0\) 时
\[
|\rho_{n,2}(1/2)|
\le C x_n[1+\log(2M/x_n)].
\tag{22.9}
\]
若 \(x_n=0\)，响应为零。进一步，对任意固定实数 \(b\ge0\)，若存在 \(A,N_0<\infty\) 使
\[
x_n\le A(n+1)^{-1/2}\log^b(n+2)\qquad(n\ge N_0),
\tag{22.10}
\]
则
\[
|\rho_{n,2}(1/2)|
\le C_{A,b,r,M}(n+1)^{-1/2}\log^{b+1}(n+2)
\tag{22.11}
\]
对充分大的全部整数 \(n\) 成立。常数还可依赖固定的起始次数；不依赖 \(n\)。

**证明。** 用定理 22.2 处理实际全纯函数
\[
f_n(z)=\operatorname{Log}d_{n,2}(z)-\operatorname{Log}d_{n+1,2}(z).
\]
命题 15.2 保证这些对数在同一圆盘内取真实实对数的同一支路，且 \(|f_n|\le2M\)。原实际有限次数恒等式为
\[
f_n'(1/2)=2\rho_{n,2}(1/2).
\tag{22.12}
\]
因此 (22.9) 成立。

为避免用未知实际 \(x_n\) 的下界，在 (22.7) 中直接取
\[
N=\max\{1,\lceil\log_2(n+1)\rceil\}.
\]
由 (22.10)，其低阶项受 \(C(n+1)^{-1/2}\log^{b+1}(n+2)\) 控制，指数尾至多为 \(C(n+1)^{-1}\log(n+2)\)，可被同一上界吸收。这给出 (22.11)，包括 \(x_n=0\) 的情形。证毕。

**已齐备的无条件后果。** 主稿定理 19.7 已证明
\[
d_{n,2}-D_2=O_J((n+1)^{-1/2}\log^4(n+2))
\]
对每个固定 \(J\Subset(1/4,1)\) 成立。实际 \(d_{n,2}\) 和 \(D_2\) 在 \(J\) 上具有统一正下界，所以相邻对数差满足 (22.10) 的 \(b=4\) 情形。因此当前已经齐备的输入给出
\[
\rho_{n,2}(1/2)=O((n+1)^{-1/2}\log^5(n+2)).
\tag{22.13}
\]
在每个固定 \(J\Subset(1/4,1)\) 上，先取较大紧区间 \(J_1\Subset(1/4,1)\)，再用主稿 §15.4 的逐点实际复延拓及有限覆盖，同样得到
\[
d'_{n,2}-D'_2,\ \rho_{n,2}
=O_J((n+1)^{-1/2}\log^5(n+2)).
\tag{22.14}
\]
这里 \(d_{n,2}-D_2\) 的全纯共同有界性来自命题 15.2 的角元界及显式 \(D_2\) 在充分小圆盘上的全纯分支。为使有限覆盖真正给出邻域上的一致导数界，在每个标准化实区间的 \(|t|\le1/2\) 上用 (22.2)，并用 \(|T_k'(t)|\le(2/\sqrt3)k\) 处理指数尾。(22.7) 因此在这个较小实区间上一致成立，取上述 \(N\asymp\log(n+1)\) 即得所需的逐邻域速率。有限个这样的实开邻域覆盖 \(J\)；半径和界对覆盖中的每个圆盘先于 \(n\) 固定。最后实际正下界及
\[
\frac{d_n'}{d_n}-\frac{D_2'}{D_2}
=\frac{d_n'-D_2'}{d_n}
+D_2'\frac{D_2-d_n}{d_nD_2}
\]
给出对数导数的同阶界，在其相邻差中使用 (22.12) 的一般实参数形式即得 \(\rho\) 的 (22.14)。

**F2 的最弱剩余充分输入。** 若本次记录实际有限矩阵比较能证明 (22.10) 的 \(b=0\) 情形，即固定 \(I_*\) 上
\[
\sup_{\sigma\in I_*}
|\log d_{n,2}(\sigma)-\log d_{n+1,2}(\sigma)|
=O((n+1)^{-1/2}),
\tag{22.15}
\]
则 (22.11) 已直接给出完整 F2。更强但可选的充分输入为
\[
\sup_{\sigma\in I_*}|d_{n,2}(\sigma)-D_2(\sigma)|
=O((n+1)^{-1/2}).
\tag{22.16}
\]
单对数传递本身只给上述充分判据；§24 将对固定邻域支付 (22.16)，§25 再完成 F2。式 (22.13) 的五次对数不是 F2 的结论。
## 23. 四端点的振荡系数与全部实际 Euler 频率配对

本节先固定模型向量的支路和缩放，再将纯虚幂的离散抵消送入原实际矩阵元积分。其唯一承重输出是定理 23.8，供 §24 的完整物理变分比较使用。

### 23.1 对象、缩放与四端点支路

固定 \(J=[a,b]\Subset(0,1)\)，后面的实际全频求和另要求 \(a>1/4\)。可直接取本次记录所需 \(J_0=[3/8,5/8]\)。记

\[
t_0=\arcsin(3/5),\quad \theta_0=2t_0,
\quad \xi_1=t_0,\quad\xi_2=\pi-t_0,
\quad\xi_3=\pi+t_0,\quad\xi_4=2\pi-t_0,
\quad \Sigma=\{\xi_1,\xi_2,\xi_3,\xi_4\},
\]

\[
q=2^{-\sigma},\quad r=q^2,\quad c=\frac{1-r}{1+r},
\quad\psi(\sigma)=-\frac{\log(1-r)}{2\pi}>0,
\quad D=D_2(\sigma)=\frac{1+r}{(1-r)^{1+\nu}},
\quad\nu=1-\theta_0/\pi.
\tag{23.1}
\]

本文的 \(\psi\) 是纯虚幂参数，不是 digamma。它在 \(J\) 上满足
\(0<\psi(b)\le\psi(\sigma)\le\psi(a)<\infty\)；每个固定阶参数导数均有界。

归一化负 Hardy 函数为

\[
g(\xi)=\exp\!\left[i\psi
\{\Log(1-e^{-i\theta_0}e^{-2i\xi})-
\Log(1-e^{i\theta_0}e^{-2i\xi})\}\right],
\tag{23.2}
\]

其中边界分支来自圆盘内在原点为零的解析对数。它等于主稿的 \(g_{-,\sigma}\)，而 **实际模型逆列** 是 \(G=Dg\)，并非 \(g\)。沿用主稿 §19 的统一缩放：

\[
h_\pm=\mathbf1_{E_\pm}G,\quad
r_+=G-h_+-r h_-,\quad r_-=G-h_--r h_+,
\quad v_0=c(1-r\mathbf1_{E_+\cup E_-})G.
\tag{23.3}
\]

这里 \(E_+=(\xi_1,\xi_2)\)、\(E_-=(\xi_3,\xi_4)\)，端点取值不影响任何结论。

除允许加上的光滑函数外，这些函数均为 \(f(\xi)=m_f(\xi;\sigma)g(\xi)\)，分段乘数为：

| \(f\) | \(E^c\) 上 \(m_f\) | \(E_+\) 上 \(m_f\) | \(E_-\) 上 \(m_f\) |
|---|---:|---:|---:|
| \(g\) | \(1\) | \(1\) | \(1\) |
| \(G\) | \(D\) | \(D\) | \(D\) |
| \(h_+\) | \(0\) | \(D\) | \(0\) |
| \(h_-\) | \(0\) | \(0\) | \(D\) |
| \(r_+\) | \(D\) | \(0\) | \(D(1-r)\) |
| \(r_-\) | \(D\) | \(D(1-r)\) | \(0\) |
| \(v_0\) | \(Dc\) | \(Dc(1-r)\) | \(Dc(1-r)\) |

\(v_0-e_0\) 只再减去常数。常数函数 \(e_0\)、固定次数 \(e_k\) 及其有限线性组合可以一并加入；它们不产生端点主项。所有这些分段系数及其每个固定阶参数导数在 \(J\) 上有界，包含 \(D'\) 等缩放导数。

<a id="eg-dinf-f2-201"></a>

**引理 23.1（EG-DINF-F2-201；逐端点的精确支路）。**

设

\[
\epsilon_1=\epsilon_3=-1,\qquad
\epsilon_2=\epsilon_4=1,\qquad
\lambda_j=\epsilon_j\psi.
\]

在每个 \(\xi_j\) 的固定小邻域，令 \(t=\xi-\xi_j\)。有

\[
g(\xi_j+t)=|t|^{i\lambda_j}
e^{-(\pi\lambda_j/2)\operatorname{sgn}t}M_j(t),
\tag{23.4}
\]

其中 \(M_j\) 关于 \(t\) 光滑（事实上实解析），关于 \(\sigma\) 为 \(C^\infty\)，这些混合导数在固定小邻域及 \(J\) 上一致有界。其前两个 Taylor 系数为

\[
M_j(0)=e^{\psi(\theta_0-\pi/2)}
(\sin\theta_0)^{-i\lambda_j},\qquad
M_j'(0)=i\psi\cot\theta_0\,M_j(0).
\tag{23.5}
\]

若记 \(m_{j,+}\)、\(m_{j,-}\) 为上表在端点右侧和左侧的值，则对 \(u>0\)，

\[
f(\xi_j+u)=u^{i\lambda_j}(a_{j,+,0}+a_{j,+,1}u+O_J(u^2)),
\]

\[
f(\xi_j-u)=u^{i\lambda_j}(a_{j,-,0}+a_{j,-,1}u+O_J(u^2)),
\tag{23.6}
\]

其中

\[
a_{j,+,0}=m_{j,+}e^{-\pi\lambda_j/2}M_j(0),\quad
a_{j,-,0}=m_{j,-}e^{\pi\lambda_j/2}M_j(0),
\]

\[
a_{j,+,1}=m_{j,+}e^{-\pi\lambda_j/2}M_j'(0),\quad
a_{j,-,1}=-m_{j,-}e^{\pi\lambda_j/2}M_j'(0).
\tag{23.7}
\]

**证明。** 在 \(\xi_1,\xi_3\) 消失的是 (23.2) 的分母因子，在 \(\xi_2,\xi_4\) 消失的是分子因子，所以指数依次为 \(-i\psi,+i\psi,-i\psi,+i\psi\)。另一因子在该端点附近为 \(1-e^{2i\epsilon_j\theta_0}e^{-2it}\)，且不为零。对充分小的非零实 \(t\)，所用边界支路满足

\[
\Log(1-e^{-2it})
=\log(2|t|)+i\frac\pi2\operatorname{sgn}t-it
+\log\frac{\sin t}{t}.
\]

因此

\[
M_j(t)=2^{i\lambda_j}e^{\lambda_jt}
\left(\frac{\sin t}{t}\right)^{i\lambda_j}
\exp\{-i\lambda_j\Log(1-e^{2i\epsilon_j\theta_0}e^{-2it})\}.
\tag{23.8}
\]

因为 \(0<\theta_0<\pi\)，

\[
\Log(1-e^{2i\epsilon_j\theta_0})
=\log(2\sin\theta_0)+i\epsilon_j(\theta_0-\pi/2).
\]

这给出 (23.5) 的常数项；对 (23.8) 微分，利用
\((1+e^{2ix})/(1-e^{2ix})=i\cot x\)，得到
\(M_j'(0)/M_j(0)=\lambda_j i\epsilon_j\cot\theta_0=i\psi\cot\theta_0\)。
左侧展开中的一次项取 \(t=-u\)，所以有 (23.7) 的负号。证毕。

作为支路核对，进入 \(E_\pm\) 的端点指数是 \(-\psi\)，其右、左模平方分别为
\(e^{2\psi\theta_0}\)、\(e^{2\psi(\theta_0-\pi)}\)，正好等于主稿的
\((1-r)^{\nu-1}\)、\((1-r)^\nu\)。

### 23.2 两级系数展开与锐尾

Fourier 系数约定为
\(f_k=(2\pi)^{-1}\int_0^{2\pi}f(\xi)e^{-ik\xi}\,d\xi\)。

<a id="eg-dinf-f2-202"></a>

**引理 23.2（EG-DINF-F2-202；截断纯虚幂的 Mellin 公式）。**

设 \(d\ge0\) 为整数，\(\lambda\) 位于固定实紧集，\(\chi\in C_c^\infty([0,\infty))\) 在零点附近等于一。对 \(\eta=\pm1\)、\(K\ge1\)，

\[
\int_0^\infty\chi(t)t^{d+i\lambda}e^{-i\eta Kt}\,dt
=\Gamma(d+1+i\lambda)
e^{-i\eta\pi(d+1+i\lambda)/2}K^{-d-1-i\lambda}
+O_M(K^{-M}),
\tag{23.9}
\]

其中任意固定 \(M\) 均可采用；每个固定阶 \(\lambda\) 导数的余项也为 \(O_M(K^{-M})\)，常数在该紧集上一致。

**证明。** 对 \(\varepsilon>0\)，Gamma–Laplace 公式给出

\[
\int_0^\infty t^{d+i\lambda}e^{-(\varepsilon+i\eta K)t}dt
=\Gamma(d+1+i\lambda)(\varepsilon+i\eta K)^{-d-1-i\lambda}.
\]

该式的准确条件是实部 \(d+1>0\)、\(\varepsilon>0\)，采用主值幂；这也可从正实 Laplace 参数下的换元与右半平面的解析唯一性得到。它对应 NIST DLMF 5.9.1 的 \(\mu=1\) 特例。

对补项 \((1-\chi)t^{d+i\lambda}\) 分部积分 \(M_1>d+1\) 次。零点处函数恒为零，无端点项；无穷处由 \(\varepsilon>0\) 消去端点。其 \(M_1\) 阶导数在 \((0,\infty)\) 可积，\(\lambda\) 微分只增加固定次对数，仍然可积。于是补项至多 \(C_{M_1}K^{-M_1}\)，对 \(\varepsilon\downarrow0\) 一致；积分后的式子允许用支配收敛取极限。令 \(M_1\) 足够大即得任意给定 \(M\) 的结论。这里使用的是 Abel 正则化后的完整 Mellin 积分，没有把不收敛的未正则化无穷积分直接当作普通积分。证毕。

<a id="eg-dinf-f2-203"></a>

**命题 23.3（EG-DINF-F2-203；四端点两级展开）。**

对于 §23.1 的任一函数，令 \(K=|k|\ge1\)、\(\eta=\operatorname{sgn}k\)。则

\[
f_k=\sum_{j=1}^4e^{-ik\xi_j}
\left\{C_{j,0}^{\eta}K^{-1-i\lambda_j}
+C_{j,1}^{\eta}K^{-2-i\lambda_j}\right\}+\mathcal R_k,
\tag{23.10}
\]

\[
C_{j,d}^{\eta}=\frac{\Gamma(d+1+i\lambda_j)}{2\pi}
\left\{
a_{j,+,d}e^{-i\eta\pi(d+1+i\lambda_j)/2}
+a_{j,-,d}e^{i\eta\pi(d+1+i\lambda_j)/2}
\right\}\quad(d=0,1),
\tag{23.11}
\]

而对每个固定整数 \(s\ge0\)，

\[
\sup_{\sigma\in J}|\partial_\sigma^s\mathcal R_k|
\le C_{J,s}K^{-3}\log^s(K+2).
\tag{23.12}
\]

因此

\[
\boxed{
|\partial_\sigma^s f_k|
\le C_{J,s}\frac{\log^s(|k|+2)}{1+|k|}.}
\tag{23.13}
\]

**证明。** 用固定光滑分割把四个端点及其补集分开。每一侧用引理 23.1 展开光滑幅度到二阶；前两项直接使用 (23.9)，注意左侧局部坐标是 \(\xi_j-t\)，故 Fourier 相位为 \(e^{+ikt}\)。二阶项至多 \(C K^{-3}\log^s(K+2)\)。减去二阶 Taylor 多项式后的局部余项形如 \(t^{3+i\lambda_j}B(t;\sigma)\)，其中 \(B\) 光滑紧支撑；分部积分三次后，其导数在零点附近至多固定次 \(|\log t|\)，可积，且前三个需要的边界项均消失。故它及其 \(s\) 阶参数导数为 \(O(K^{-3})\)。端点之外的光滑部分同样分部积分。所有截断与导数的常数在固定 \(J\) 上统一。

参数微分在原 Fourier 积分中也合法：\(\partial_\sigma^s f\) 在每个端点附近至多 \(C_{J,s}(1+|\log|t||)^s\)，这个支配函数属于 \(L^1\cap L^2\)。故各阶参数导数可在 \(L^1\)、\(L^2\) 及每个 Fourier 系数中一致取得；这里没有先求一个不可微的渐近主项再形式微分。

\(C_{j,d}^{\eta}\) 的固定阶参数导数有界；对 \(K^{-i\lambda_j}\) 微分每次至多增加一个 \(\log K\)，于是得到 (23.13)。\(k=0\) 用直接可积边界界。证毕。

对于未切弧的 \(g,G\)，(23.11) 在 \(k>0\) 时两侧主项逐端点相消，这与负 Hardy 支撑一致。例如 \(d=0\) 的两项分别为 \(-iM_j(0)\)、\(+iM_j(0)\) 乘公共分段系数；这也是 Fourier 方向的独立代数核对。

<a id="eg-dinf-f2-204"></a>

**推论 23.4（EG-DINF-F2-204；无额外对数的平方尾和次数矩）。**

令 \(S_Rf=\sum_{|k|\le R}f_ke^{ik\xi}\)。则

\[
\|\partial_\sigma^s(f-S_Rf)\|_2
\le C_{J,s}(R+1)^{-1/2}\log^s(R+2),
\tag{23.14}
\]

\[
\|\mathcal N\partial_\sigma^sS_Rf\|_2
\le C_{J,s}(R+1)^{1/2}\log^s(R+2).
\tag{23.15}
\]

特别地 \(s=0\) 时两式没有对数因子。这些界由 (23.13) 平方求和得到；其中平方尾直接用于定理 23.8 的实际输入截断；次数矩给出同一向量族的图范数预算。§24 的投影比较采用另行写出的角截断。

### 23.3 对称、单侧和 Gamma 加权截断

<a id="eg-dinf-f2-205"></a>

**引理 23.5（EG-DINF-F2-205；离散纯虚幂的两个部分和）。**

设 \(0<\lambda_*\le|\lambda|\le\Lambda\)，\(\delta\in[-\pi,\pi]\)、\(N\ge1\)。则

\[
\left|\sum_{k=1}^Nk^{-1-i\lambda}e^{ik\delta}\right|\le C,
\tag{23.16}
\]

\[
\left|\sum_{k=1}^Nk^{-i\lambda}e^{ik\delta}\right|
\le C\min\{N,|\delta|^{-1}\},
\tag{23.17}
\]

在 \(\delta=0\) 处把第二式解释为 \(CN\)。常数只依赖 \(\lambda_*,\Lambda\)。若各项再乘 \(\log^s k\)，其中固定整数 \(s\ge0\)，则两个右侧分别至多再乘 \(C_s\log^s(N+2)\)。

**证明。** 先证明第一式。\(\delta=0\) 时，把和与

\[
\int_1^{N+1}t^{-1-i\lambda}dt
=\frac{1-(N+1)^{-i\lambda}}{i\lambda}
\]

比较。每个单位区间用一阶导数估计积分与左端点值之差，其总误差至多
\((1+\Lambda)\int_1^\infty t^{-2}dt\)，而积分本身至多 \(2/\lambda_*\)。

若 \(0<|\delta|<1\)，取 \(M=\min\{N,\lfloor|\delta|^{-1}\rfloor\}\)。在 \(k\le M\) 上，

\[
\sum_{k=1}^M k^{-1}|e^{ik\delta}-1|\le |\delta|M\le1.
\]

所以头部由 \(\delta=0\) 的界控制。若还有尾部，对几何相位作 Abel 求和；其区间部分和至多 \(C/|\delta|\)，而

\[
|k^{-1-i\lambda}|=k^{-1},\qquad
\sum_{k\ge M}|(k+1)^{-1-i\lambda}-k^{-1-i\lambda}|
\le C/M.
\]

尾部至多 \(C/(M|\delta|)\le C\)。\(1\le|\delta|\le\pi\) 时直接使用几何相位和 \(\sum|\Delta k^{-1-i\lambda}|<\infty\)，同样有统一界。这证明 (23.16)。

第二式不能用 \(\sum|\Delta k^{-i\lambda}|\) 的绝对和，否则会平白产生 \(\log N\)。令 \(b_k=k^{-i\lambda}\)、\(T_N=\sum_{k=1}^Nb_ke^{ik\delta}\)。精确有限差分恒等式给出

\[
(e^{i\delta}-1)T_N
=b_Ne^{i(N+1)\delta}-b_1e^{i\delta}
-\sum_{k=1}^{N-1}(b_{k+1}-b_k)e^{i(k+1)\delta}.
\tag{23.18}
\]

由积分或 Taylor 公式，一致地

\[
b_{k+1}-b_k=-i\lambda k^{-1-i\lambda}+O_\Lambda(k^{-2}).
\]

因此最后的扭和由已经证明的 (23.16) 及绝对可和的余项控制，右侧统一有界。使用 \(|e^{i\delta}-1|\ge2|\delta|/\pi\) 得 \(C/|\delta|\)；再与平凡 \(|T_N|\le N\) 合并，得到 (23.17)。

最后，以单调权重 \(\log^s k\) 再作有限 Abel 求和。上面各部分和的界对所有 \(M\le N\) 成立，而权重的总变差至多 \(\log^s(N+2)\)。这证明带对数权重的两个版本。证毕。

<a id="eg-dinf-f2-206"></a>

**命题 23.6（EG-DINF-F2-206；一致有界的单侧与对称截断）。**

对 §23.1 的任一函数，定义

\[
S_N^+f=\sum_{k=0}^Nf_ke^{ik\xi},\quad
S_N^-f=\sum_{k=-N}^0f_ke^{ik\xi},\quad
S_Nf=\sum_{|k|\le N}f_ke^{ik\xi}.
\]

对这三种截断及每个固定 \(s\ge0\)，

\[
\boxed{
\sup_{\sigma\in J}\|\partial_\sigma^sS_N^\bullet f\|_\infty
\le C_{J,s}\log^s(N+2).}
\tag{23.19}
\]

它们还满足可用于实际振荡积分的角导数界：

\[
|\partial_\xi\partial_\sigma^sS_N^\bullet f(\xi)|
\le C_{J,s}\log^s(N+2)
\left[1+\sum_{j=1}^4\min\{N,\operatorname{dist}(\xi,\xi_j)^{-1}\}\right].
\tag{23.20}
\]

其中距离为圆周距离，零距离处按 \(N\) 解释。特别地，函数值截断为 \(O_J(1)\)，一阶参数导数为 \(O_J(\log(N+2))\)，即使在四个奇点本身也有该界。

**证明。** 将 (23.10) 的正、负频率部分分别代入。首项使用 (23.16)，第二项绝对可和，余项及其参数导数也绝对可和，所以得到 (23.19)。参数微分只引入有界系数及 \(\log^s k\)。

做角导数后，首项变成 (23.17) 的部分和；第二项变成 (23.16)，余项则因

\[
\sum_{k\ne0}|k|\,|\partial_\sigma^s\mathcal R_k|<\infty
\]

而一致有界。这就是展开中保留 \(K^{-2-i\lambda}\) 一项并证明 \(O(K^{-3})\) 余项的实际用途。每个端点的指数都满足 \(|\lambda_j|\ge\psi(b)>0\)，所以前一引理适用。证毕。

有限单侧区间和 \(\sum_{M\le k\le N}f_ke^{ik\xi}\) 是两个部分和之差，也满足相应界。上述结论是这个特定纯虚幂族的性质，不声称一般分段有界函数的锐 Fourier 截断都一致有界。

<a id="eg-dinf-f2-207"></a>

**引理 23.7（EG-DINF-F2-207；实际 Gamma 权重不破坏截断预算）。**

令 \(\mathfrak b_j=((\sigma)_j/j!)^{1/2}\)，\(n\ge3\)、\(1\le R\le n/3\)，\(\varepsilon=\pm1\)。定义

\[
F_{n,R}^{\varepsilon}[f](\xi)
=\sum_{|k|\le R}f_k
\left(\frac{\mathfrak b_{n+k}}{\mathfrak b_n}\right)^\varepsilon e^{ik\xi}.
\tag{23.21}
\]

则 (23.19)—(23.20) 对 \(F_{n,R}^{\varepsilon}\) 仍然成立，以 \(R\) 代替 \(N\)，常数与 \(n,R\) 无关。

**证明。** 由精确相邻比

\[
\frac{\mathfrak b_{j+1}}{\mathfrak b_j}
=\sqrt{\frac{j+\sigma}{j+1}},
\]

以及 \(n+k\in[2n/3,4n/3]\)，权重
\(w_k=(\mathfrak b_{n+k}/\mathfrak b_n)^\varepsilon\)
有统一正上、下界。更精确地，对每个固定阶 \(s\ge0\)，

\[
\sup_{|k|\le R}|\partial_\sigma^s w_k|\le C_{J,s},\qquad
\sum_{k=-R}^{R-1}|\partial_\sigma^s w_{k+1}-\partial_\sigma^s w_k|
\le C_{J,s}.
\tag{23.22}
\]

可以直接核定这些常数：\(\log w_k\) 是上述相邻比的有限对数和，大小为 \(O_J(|k|/n)\)；其每阶参数导数是 \((j+\sigma)^{-s}\) 的有限和，大小至多 \(C_{J,s}|k|n^{-s}\)（\(s\ge1\)）。每增加一个 \(k\)，这些量的变化分别为 \(O_J(1/n)\)、\(O_{J,s}(n^{-s})\)。指数与有限次 Leibniz 公式遂给出 (23.22)。

把正、负频率分开，对权重作 Abel 求和。未加权部分和由命题 23.6 控制；权重的端点与总变差由 (23.22) 控制。角导数时使用 (23.20) 对全部子部分和的同一上界，参数导数时再用 Leibniz。证毕。

### 23.4 无对数的实际全频标量耦合

本节使用的 \(D_\sigma(u)\) 始终是原论文的实际酉群，\(\iota_n e_k=e_{n+k}\)（\(k\ge-n\)），\(k<-n\) 时为零。结果针对主稿 §19.2 中的实际缩放模型向量，没有用一个未定义的极限群替换 \(D_\sigma\)。

<a id="eg-dinf-f2-208"></a>

**定理 23.8（EG-DINF-F2-208）。**

设 \(J=[a,b]\Subset(1/4,1)\)，\(f_\sigma,g_\sigma\) 是 §23.1 中任意两个函数，包括 \(G,h_\pm,r_\pm,v_0,v_0-e_0,e_0\) 和任意固定次数的 \(e_k\)。对每个固定整数 \(L\ge0\)，存在 \(C_{J,L}\) 使

\[
\boxed{
\sup_{\sigma\in J}\sum_{m\ne0}(1+|m|)^Lq^{|m|}
\left|\left\langle D_\sigma(m\omega)\iota_nf_\sigma,
\iota_ng_\sigma\right\rangle\right|
\le C_{J,L}(n+1)^{-1/2}.}
\tag{23.23}
\]

这里的和包含全部非零整数频率，\(\omega=\log2\)。同样，固定 \(j\in\{-1,0,1\}\)，以 \(q^{|k|}\) 加权并将频率换成 \((k-j)\omega\)、\(k\ne j\)，仍有同阶界。每个固定非零频率的配对也为 \(O_{J,m}(n^{-1/2})\)。

本节的 \(C_{J,L}\) 及证明中的 \(C_J\) 还允许依赖所选的固定向量族。若另加入固定次数的 \(e_k\) 或固定有限线性组合，常数可依赖这些次数、系数及其在 \(J\) 上所需的固定阶参数导数上界；不主张对所有 \(k\) 或所有系数共同一致。实际主链只消费上面指定的八个函数，它们构成固定有限族，所以该依赖可以统一吸收到 \(C_{J,L}\) 中。

**证明分为四步。**

#### 第一步：真实 \(n\) 依赖截断及其尾

取 \(R=\lfloor n/3\rfloor\)，\(f_R=S_Rf\)、\(g_R=S_Rg\)。由 (23.14) 的 \(s=0\) 版本，

\[
\|f-f_R\|_2+\|g-g_R\|_2\le C_Jn^{-1/2}.
\tag{23.24}
\]

\(D_\sigma(u)\) 酉、\(\|\iota_n\|\le1\)，且模型向量的 \(L^2\) 范数在 \(J\) 上有界，故对每个实 \(u\)，改变任一输入造成的配对误差至多 \(C_Jn^{-1/2}\)。对这些误差乘 \((1+|m|)^Lq^{|m|}\) 求和仍为 \(O_{J,L}(n^{-1/2})\)，因为该权重总和在 \(J\) 上有界。以下只需控制有限带输入，其物理指标在 \([n-R,n+R]\subset[2n/3,4n/3]\)。

#### 第二步：把实际矩阵元双和合成一个振荡积分

记 \(u>0\)、\(t=\tanh u\)，并令

\[
H_u(v)=v-2\arg(1+te^{iv}),\qquad
A_{u,\sigma}(v)=(\cosh u)^{-\sigma}(1+te^{iv})^{-\sigma}.
\]

原论文 (8.8) 取圆周系数后，对全部非负实际指标有

\[
D_\sigma(u)_{jl}=i^{l-j}\frac{\mathfrak b_l}{\mathfrak b_j}
\frac1{2\pi}\int_0^{2\pi}
A_{u,\sigma}(v)e^{i(lH_u(v)-jv)}\,dv.
\tag{23.25}
\]

这是精确生成函数公式，无 \(j\le l\) 的限制。把 \(j=n+s,l=n+r\) 代入有限双和，得到

\[
\begin{aligned}
\langle D_\sigma(u)\iota_nf_R,\iota_ng_R\rangle
=\frac1{2\pi}\int_0^{2\pi}
&A_{u,\sigma}(v)e^{in(H_u(v)-v)}\\
&\times F_{n,R}^{+}[f](H_u(v)+\pi/2)
\overline{F_{n,R}^{-}[g](../README.md)}\,dv.
\end{aligned}
\tag{23.26}
\]

这一步保留了所有 Fourier 系数的相位。它没有对 \(f_R,g_R\) 的系数先取绝对值，也没有支付两个 \(\ell^1\) 范数。实际 Gamma 归一化正好由引理 23.7 的两个相反权重处理。

#### 第三步：半角缩放，临界端点与驻点的配合

令 \(\tau=e^{-u}\le1/2\)、\(\lambda=n\tau\)。在 \(v\in(0,\pi)\) 上用
\(\cot(v/2)=\tau y\)。除去模为一的常数相位，(23.26) 的这个半圆积分成为

\[
\frac\tau\pi\int_0^\infty b_{\tau,\sigma}(y)
U_n(\alpha_\tau(y))\overline{V_n(\beta_\tau(y))}
e^{i\lambda\Phi_\tau(y)}\,dy,
\tag{23.27}
\]

其中 \(U_n=F_{n,R}^+[f]\)、\(V_n=F_{n,R}^-[g]\)，

\[
\alpha_\tau(y)=\pi/2+2\arctan(\tau/y),\quad
\beta_\tau(y)=3\pi/2-2\arctan(\tau y),
\]

\[
\Phi_\tau(y)=\frac2\tau\{\arctan(\tau/y)+\arctan(\tau y)\},
\quad
\Phi_\tau'(y)=
\frac{2(1-\tau^2)(y^2-1)}{(y^2+\tau^2)(1+\tau^2y^2)},
\]

\[
b_{\tau,\sigma}(y)=\frac{B_{\tau,\sigma}(y)}{1+\tau^2y^2},
\qquad
B_{\tau,\sigma}(y)=\left(\frac{\tau y-i}{y-i\tau}\right)^\sigma.
\tag{23.28}
\]

只有一个正驻点 \(y=1\)，且
\(\Phi_\tau''(1)=4(1-\tau^2)/(1+\tau^2)^2\) 有统一正下界。选择一个固定小区间 \(I=[1-\delta_0,1+\delta_0]\subset(3/4,5/4)\)，使 \(\Phi_\tau''\) 在 \(I\) 上对所有 \(0\le\tau\le1/2\) 一致为正。

振幅中四个可能奇点的 **精确拉回位置** 为

\[
\alpha_\tau^{-1}(\Sigma)=\{\tau/2,2\tau\},\qquad
\beta_\tau^{-1}(\Sigma)=\{1/(2\tau),2/\tau\}.
\tag{23.29}
\]

这是 \(\tan((\pi/2-t_0)/2)=1/2\) 的直接结果。

现在只取实际频率 \(u=m\omega\)、\(m\ge1\)。若 \(m=1\)，则 \(\tau=1/2\)，其中两个拉回点恰为 \(y=1\)；其余两个为 \(1/4,4\)。在 \(I\) 内，\(\alpha_\tau,\beta_\tau\) 到相应端点的距离与 \(|y-1|\) 可比。引理 23.7 因此给出总振幅 \(W_n=bU_n\overline{V_n}\) 的界

\[
|W_n(y)|\le C_J,\qquad
|W_n'(y)|\le C_J\{1+|y-1|^{-1}\}\quad(y\ne1).
\tag{23.30}
\]

如果 \(\lambda\ge1\)，删去 \(|y-1|\le\lambda^{-1/2}\)；当该宽度超过 \(I\) 的大小时直接用振幅界即可。删去部分为 \(O_J(\lambda^{-1/2})\)。其余两段满足
\(|\Phi'|\ge c|y-1|\)、\(|\Phi''|\le C\)。一次分部积分的端点及导数项至多

\[
\frac{C_J}\lambda\left\{
\lambda^{1/2}+\int_{\lambda^{-1/2}}^{\delta_0}x^{-2}dx
\right\}\le C_J\lambda^{-1/2}.
\]

这里 \(|W_n'|/|\Phi'|\) 为 \(O(|y-1|^{-2})\)，所以不产生多余对数。

若 \(m\ge2\)，则 \(\tau\le1/4\)。四个拉回点分别位于 \((0,1/2]\) 和 \([2,\infty)\)，与 \(I\) 统一分离。由紧集连续性（包括 \(\tau=0\) 的角变量极限），\(\alpha_\tau(I)\)、\(\beta_\tau(I)\) 到 \(\Sigma\) 有统一正距离。于是 \(W_n\) 在 \(I\) 上有统一 \(C^1\) 范数，常规二阶导数振荡估计给出 \(C_J\lambda^{-1/2}\)，常数不随 \(m,n\) 增长。

**非驻相部分必须一起支付。** 在 \(I\) 之外，令

\[
J_{\tau,\sigma}(y)=\frac{b_{\tau,\sigma}(y)}{\Phi_\tau'(y)}
=B_{\tau,\sigma}(y)
\frac{y^2+\tau^2}{2(1-\tau^2)(y^2-1)}.
\tag{23.31}
\]

这个商在 \((0,1-\delta_0]\)、\([1+\delta_0,\infty)\) 的端点值、上确界和总变差，对 \(\sigma\in J,0<\tau\le1/2\) 一致有界。可逐段验证：在 \(y\le1/4\)，有

\[
|J'|\le C_J\{(y^2+\tau^2)^{(1-\sigma)/2}
+y(y^2+\tau^2)^{-\sigma/2}\},
\]

其积分有统一上界；在 \(y\ge4\)，\(|B_{\tau,\sigma}|\le1\)、
\(|B'_{\tau,\sigma}|\le\sigma y^{-1-\sigma}\)，而有理因子的导数为 \(O(y^{-3})\)。余下两段为统一紧集。无穷端点一般不为零，但有界且存在，仍需保留。

对 (23.27) 在这两个区间分部积分。使用 \(J\) 的上述界和 \(U_n,V_n\) 的一致有界性，另外的导数积分至多

\[
C_J\int_0^\infty\left\{
|U_n'(\alpha_\tau(y))|\,|\alpha_\tau'(y)|
+|V_n'(\beta_\tau(y))|\,|\beta_\tau'(y)|\right\}dy
\le C_J\log(R+2).
\tag{23.32}
\]

最后一步分别用单调角变元；其像都是长度 \(\pi\) 的固定区间，(23.20) 的角导数在整个圆周上的积分至多 \(C_J\log(R+2)\)。因此非驻相部分为 \(C_J\log(R+2)/\lambda\)。这项较小的误差保留到求和后，不能误作 \(\log R\) 乘驻相主项。

另一个半圆把两个角变量反射为 \(\pi-\alpha_\tau(y)\)、\(\pi-\beta_\tau(y)\)。集合 \(\Sigma\) 在此反射下不变，故同一证明适用；不要求 \(f,g\) 的 Fourier 系数为实数。

综合并乘外面的 \(\tau\)，对 \(m\ge1\)、\(ne^{-m\omega}\ge1\)，得到实际有限头部的统一估计

\[
|\langle D_\sigma(m\omega)\iota_nf_R,\iota_ng_R\rangle|
\le C_J\left\{n^{-1/2}e^{-m\omega/2}
+\frac{\log(n+2)}n\right\}.
\tag{23.33}
\]

若 \(ne^{-u}<1\)，直接使用 (23.26) 中两个加权截断的 \(L^\infty\) 界。由于 \(\sigma\le b<1\)，原幅度满足

\[
\int_0^{2\pi}|A_{u,\sigma}(v)|dv\le C_Je^{-\sigma u},
\]

这来自 \(|1+te^{iv}|^2\ge(12/5)\cos^2(v/2)\) 以及 \(|\cos(v/2)|^{-b}\) 可积。因此

\[
|\langle D_\sigma(u)\iota_nf_R,\iota_ng_R\rangle|
\le C_Je^{-\sigma u}\qquad(u\ge\log2).
\tag{23.34}
\]

#### 第四步：全部频率求和

低频 \(m\omega\le\log n\) 上，将 (23.33) 乘 \((1+m)^Lq^m\) 求和，两个部分分别至多

\[
C_{J,L}n^{-1/2},\qquad
C_{J,L}\frac{\log(n+2)}n\le C_{J,L}n^{-1/2}.
\]

在剩下所有 \(m\omega>\log n\) 上，(23.34) 与 \(q^m=e^{-\sigma m\omega}\) 给出尾和

\[
C_{J,L}\sum_{m\omega>\log n}(1+m)^Le^{-2\sigma m\omega}
\le C_{J,L}n^{-2a}\log^L(n+2)
\le C_{J,L}n^{-1/2},
\tag{23.35}
\]

因为 \(a>1/4\)。负频率由酉群及交换两个输入后的共轭关系处理。最后加上第一步已经对全部频率付清的输入尾，得到 (23.23)。

固定频率结论从非负加权总和取一项得到。移位权重由
\(q^{|k|}\le q^{-|j|}q^{|k-j|}\) 控制，\(j\) 固定时常数在 \(J\) 上有界。有限多个小 \(n\) 可并入常数。证毕。
## 24. 双侧谱比较与实际有限逆角的无对数误差

固定 \(J_0=[3/8,5/8]\)、\(\omega=\log2\)。本节证明原实际有限逆角的无对数函数值比较
\[
\sup_{\sigma\in J_0}|d_{n,2}(\sigma)-D_2(\sigma)|
\le Cn^{-1/2}\qquad(n\ge N_0).
\tag{24.1}
\]
所需新增全频输入已经由定理 23.8 在 \(J_0\) 上、取 \(L=0\) 建立：
\[
\sum_{m\ne0}q^{|m|}
|\langle D_\sigma(m\omega)\iota_nF,\iota_nG\rangle|
\le Cn^{-1/2}.
\tag{24.2}
\]
这里 \(F,G\) 按任意顺序取自后面定义的固定八向量族。负频率、真实输入尾及固定外层移位也已包含在该定理中。其余输入为 §18 的实际自伴实现与全域图范数比较，以及 §19.2 已建立的模型幅度和分段导数控制；不需要全套实际配对的参数导数。

### 24.1 三种机制的实际检查

#### 24.1.1 尖锐 Fourier 系数与旧 CD 逐项绝对估计

即使新的端点分析已给 \(|F_k|\le C/(1+|k|)\)，在长度
\(L=\lfloor\sqrt n\rfloor\) 的窗口中，旧 CD 弱误差
\(C(1+|r|+|s|)/n\) 若逐项取绝对值，仍只给
\[
\frac Ln\left(\sum_{|k|\le L}|F_k|\right)
\left(\sum_{|k|\le L}|G_k|\right)
=O(n^{-1/2}\log^2(n+2)).
\]
这是现有充分预算没有闭合的精确位置，并不证明真实配对必有两个对数。
要沿 CD 继续，需要保留具体相位和纯虚幂系数的抵消；不能直接把该式改标为无对数。

#### 24.1.2 直接实际相邻行列式

对实际有限正矩阵 \(A_n=I-K_n\)，置
\(L_n(\sigma)=\log\det A_n(\sigma)\)，\(L_{-1}=0\)。
余子式公式给出
\[
\log d_n=L_{n-1}-L_n,\qquad
2\rho_n=(L_{n-1}-2L_n+L_{n+1})'.
\tag{24.3}
\]
因此也可直接估计
\[
\operatorname{tr}(A_{n-1}^{-1}A'_{n-1})
-2\operatorname{tr}(A_n^{-1}A'_n)
+\operatorname{tr}(A_{n+1}^{-1}A'_{n+1}).
\]
这个公式保留相邻抵消，但既有的统一算子范数界对三个迹单独只给
\(O(n)\)，没有支付二阶次数差的细致相关性。本节没有把它当作已完成的速率证明。

#### 24.1.3 实际投影的双侧半群弱比较

下面采用第三种机制。对实际投影 \(P\) 与模型符号 \(A\)，使用
\([A,P]=[A-T,P]\) 的双线性形式，把图范数误差放到两侧已平滑的模型向量上。
两侧谱半群各有 \(t^{-1/2}\) 的范数衰减，因此标量配对比单侧泄漏省出一个
\(\sqrt\delta\)。这一机制直接闭合临界同号一阶项；不需要先改进所有 CD 核元。

### 24.2 对象、模型族和已有图范数输入

令 \(\mathfrak h=\ell^2(\mathbb Z)\)，Fourier 约定为
\(e_k\mapsto e^{ik\xi}\)、\(d\mu=d\xi/(2\pi)\)，
\(\mathcal Ne_k=ke_k\)。物理空间为 \(\mathscr H=\ell^2(\mathbb N_0)\)，
\(Ne_j=je_j\)、\(P_n=\mathbf1_{\{0,\ldots,n\}}(N)\)、\(Q_n=I-P_n\)，且
\[
\iota_ne_k=
\begin{cases}e_{n+k},&k\ge-n,\\0,&k<-n.\end{cases}
\]
因此 \(\iota_n\iota_n^*=I\)，\(\|\iota_n\|\le1\)。

取
\[
q=2^{-\sigma},\quad c=\frac{1-q^2}{1+q^2},\quad
E_\pm=\{\pm\sin\xi\ge3/5\},\quad
\Pi_\pm=M_{\mathbf1_{E_\pm}},\quad
a_q=c(1-q^2\mathbf1_{E_+\cup E_-}).
\]
记 \(\mathcal S=P_{\le0}M_{a_q}P_{\le0}\) 在负 Hardy 空间上的压缩，
\[
G=\mathcal S^{-1}e_0,\qquad H_\pm=\Pi_\pm G,\qquad
R_\pm=G-H_\pm-q^2H_\mp,\qquad V_0=a_qG.
\tag{24.4}
\]
这些是主稿 §19 的逆列规范：
\[
G_0=D_2(\sigma),\quad P_{\le0}G=G,\quad P_{\le0}V_0=e_0,
\quad \Pi_\pm H_\pm=H_\pm,\quad\Pi_\pm R_\pm=0,
\]
\[
\langle H_\pm,R_\pm\rangle=0,\qquad
\langle G,V_0\rangle=D_2.
\tag{24.5}
\]
它们等于主稿 §17 常数项为一的归一化向量乘以 \(D_2\)。
所有后文模型族均指
\(\{G,H_\pm,R_\pm,V_0,V_0-e_0,e_0\}\)。

已证外函数表达式给出统一于 \(J_0\) 的
\[
\|F\|_\infty\le C,\qquad
|F'(\xi)|\le \frac C{\operatorname{dist}(\xi,\Sigma)}
\quad(\xi\notin\Sigma),\qquad
\Sigma=\partial E_+\cup\partial E_- .
\tag{24.6}
\]
各函数在四个端点外分段 \(C^1\)，端点值无需存在。
这个有界幅度类足以证明以下全部投影命题。

固定 \(b=\omega\) 或 \(-\omega\)，令
\[
A=A_b=M_{a_b},\qquad a_b(\xi)=\cosh(2b)-\sinh(2b)\sin\xi,
\qquad \Pi=\mathbf1_{(-\infty,1]}(A).
\]
实际非负自伴算子 \(T=T_{n,\sigma}(b)\) 是中心平移后的
\(D_\sigma(-b)(N/n)D_\sigma(b)\)，并在缺失 \(k<-n\) 子空间补 \(2I\)。
因此
\[
P=\mathbf1_{[0,1]}(T)
=\iota_n^*D_\sigma(-b)P_nD_\sigma(b)\iota_n .
\tag{24.7}
\]
EG-DINF-3 的全域图范数比较为
\[
\operatorname{Dom}\mathcal N\subset\operatorname{Dom}T,\qquad
\|(T-A)u\|\le\frac{C_b}{n}(\|u\|+\|\mathcal Nu\|).
\tag{24.8}
\]
常数统一于 \(J_0\)；对一般实 \(b\) 可取 \(Ce^{2|b|}/n\)。
该命题包含缺失半线及边界连接的误差。

### 24.3 两种角截断及明确的半群预算

在临界集合 \(\Sigma_b=\{\xi:a_b(\xi)=1\}\) 上，\(a_b'\ne0\)，且
\(\Sigma_b\) 恰是 \(\Sigma\) 中的两个端点。
其余两个端点组成 \(\Sigma_{\rm far}\)；它们与阈值有固定正间隙。
可固定小邻域和常数 \(g>0,\delta_0,\eta_0>0\)，使：

1. 在临界邻域内，\(|a_b-1|\) 与到对应端点的角距离可比，谱密度有统一上界；
2. 在两个非临界端点的固定邻域内，\(|a_b-1|\ge g\)；
3. 临界邻域与非临界端点邻域互不相交。

取 \(0<\eta\le\eta_0\)，令 \(\zeta_\eta\) 是实平滑函数：
在到 \(\Sigma_{\rm far}\) 的距离不超过 \(\eta\) 处为零，
距离至少 \(2\eta\) 处为一，\(0\le\zeta_\eta\le1\)，
\(|\zeta_\eta'|\le C/\eta\)。
对满足 (24.6) 的函数 \(u\)，
\[
\|u-\zeta_\eta u\|\le C\sqrt\eta.
\tag{24.9}
\]

取 \(0<\delta\le\delta_0\)，以固定平滑函数缩放定义
\[
\chi_-(x)=1\ (x\le1-2\delta),\quad
\chi_-(x)=0\ (x\ge1-\delta),\quad |\chi_-'|\le C/\delta,
\]
\[
\chi_+(x)=1\ (x\ge1+2\delta),\quad
\chi_+(x)=0\ (x\le1+\delta),\quad |\chi_+'|\le C/\delta.
\]

设 \(h=\Pi h\)、\(r=(I-\Pi)r\)，且两者满足 (24.6)。
定义
\[
h_{\rm f}=\chi_-(A)\zeta_\eta h,\qquad
r_{\rm f}=\chi_+(A)\zeta_\eta r,
\]
\[
h_{\rm m}=(1-\chi_-(A))\zeta_\eta h,\qquad
r_{\rm m}=(1-\chi_+(A))\zeta_\eta r .
\tag{24.10}
\]
中带函数支持于 \(|a_b-1|\le2\delta\)，故
\[
\|h_{\rm m}\|+\|r_{\rm m}\|\le C\sqrt\delta.
\tag{24.11}
\]
远带函数属于 \(\operatorname{Dom}\mathcal N\)：所有可能的导数奇点都由相应角截断去掉。

令
\[
h_t=e^{t(A-1)}h_{\rm f},\qquad
r_t=e^{-t(A-1)}r_{\rm f}\quad(t\ge0).
\]
有统一估计
\[
\|h_t\|+\|r_t\|\le C(1+t)^{-1/2}e^{-c\delta t},
\tag{24.12}
\]
\[
\|\mathcal Nh_t\|+\|\mathcal Nr_t\|
\le C\left[
\delta^{-1/2}e^{-c\delta t}
+t(1+t)^{-1/2}e^{-c\delta t}
+\eta^{-1/2}e^{-gt}
\right].
\tag{24.13}
\]

**证明。** 在临界邻域用 \(x=|a_b-1|\)。其密度有界，且
\(x\ge\delta\)，所以函数平方范数被
\(C\int_\delta^{c_0}e^{-2tx}\,dx\) 控制。
固定远区有指数衰减，合并并缩小常数 \(c>0\) 得到 (24.12)，包括 \(t\le1\)。

在临界邻域，(24.6) 给 \(|h'|+|r'|\le C/x\)，故未截断幅度的导数平方范数至多
\[
C\int_\delta^{c_0}x^{-2}e^{-2tx}\,dx
\le C\delta^{-1}e^{-2\delta t}.
\]
谱截断 \(\chi_\pm'\) 支持的角测度为 \(O(\delta)\)、大小为
\(O(1/\delta)\)，给同一 \(\delta^{-1/2}e^{-c\delta t}\) 范数预算。
指数微分给 \(Ct\|h_t\|+Ct\|r_t\|\)。
非临界端点区域的导数平方积分截到距离 \(\eta\) 后为 \(O(\eta^{-1})\)，
乘其固定谱间隙的 \(e^{-gt}\) 得最后一项；\(\zeta_\eta'\) 也满足相同预算。
其余紧区域的导数有界，已被显示项吸收。证毕。

积分后得到两种不同预算：
\[
\int_0^\infty
(\|h_t\|+\|\mathcal Nh_t\|+\|r_t\|+\|\mathcal Nr_t\|)\,dt
\le C(\delta^{-3/2}+\eta^{-1/2}),
\tag{24.14}
\]
以及
\[
\int_0^\infty
\left[
(\|h_t\|+\|\mathcal Nh_t\|)\|r_t\|
+\|h_t\|(\|r_t\|+\|\mathcal Nr_t\|)
\right]dt
\le C(\delta^{-1}+\eta^{-1/2}).
\tag{24.15}
\]
例如第一种临界导数项在 (24.15) 中给
\(\delta^{-1/2}\int_0^\infty(1+t)^{-1/2}e^{-c\delta t}dt
\le C/\delta\)；指数导数给
\(\int_0^\infty t(1+t)^{-1}e^{-c\delta t}dt\le C/\delta\)；
非临界端点项因为 \(e^{-gt}\) 给 \(C\eta^{-1/2}\)。
两个零阶范数的乘积积分至多 \(C(1+|\log\delta|)\le C/\delta\)。
这里没有把对数藏进目标常数；它在这个预算中比 \(1/\delta\) 严格小。

### 24.4 无对数的临界强泄漏

<a id="eg-dinf-f2-301"></a>

**命题 24.1（EG-DINF-F2-301）。** 对 \(h,r\) 如上，
\[
\|(I-P)h\|+\|Pr\|
\le C\left[
\sqrt\delta+\sqrt\eta+
n^{-1}\delta^{-3/2}+n^{-1}\eta^{-1/2}
\right].
\tag{24.16}
\]
因此取 \(\delta=n^{-1/2},\eta=n^{-1}\) 后，
\[
\|(I-P)h\|+\|Pr\|\le Cn^{-1/4}.
\tag{24.17}
\]

**证明。** 对高模型谱远带 \(r_{\rm f}\)，EG-DINF-3 的有间隙半群恒等式为
\[
Pr_{\rm f}
=-\int_0^\infty
e^{t(T|_{\operatorname{ran}P}-1)}
P(T-A)e^{-t(A-1)}r_{\rm f}\,dt.
\]
左半群为压缩半群，(24.8) 与 (24.14) 给
\(\|Pr_{\rm f}\|\le Cn^{-1}(\delta^{-3/2}+\eta^{-1/2})\)。
低模型谱远带同理由
\[
(I-P)h_{\rm f}
=\int_0^\infty
e^{-t(T|_{\operatorname{ran}(I-P)}-1)}
(I-P)(T-A)e^{t(A-1)}h_{\rm f}\,dt
\]
得到相同界。
其余中带用 (24.11)，非临界角截断误差用 (24.9)，即得 (24.16)。
半群恒等式先在有限时间微分；远带属于 \(\operatorname{Dom}\mathcal N\subset\operatorname{Dom}T\)，
谱半群取各自自伴限制，(24.14) 保证积分范数可积并允许取无穷时间极限。
对所有充分大的 \(n\) 可采用所选 \(\delta,\eta\)，有限小 \(n\) 并入常数。证毕。

实际消费者是 \(h=H_\pm\)、\(r=R_\pm\)，\(b=\pm\omega\)。
若把模型强误差写为 \((P-\Pi)h,(P-\Pi)r\)，(24.17) 同样成立。
原 \(n^{-1/4}\log^2 n\) 的 Fourier 逐项三角估计不再用于本命题。

### 24.5 无对数的临界同号弱交叉项

<a id="eg-dinf-f2-302"></a>

**命题 24.2（EG-DINF-F2-302）。** 对满足 (24.6) 且 \(h=\Pi h,r=(I-\Pi)r\) 的模型向量，
\[
|\langle Ph,r\rangle|\le Cn^{-1/2}
\tag{24.18}
\]
在 \(\sigma\in J_0\) 上一致成立。

**证明。** 先考虑 (24.10) 的两个远带。置 \(E=A-T\)，定义
\(F(t)=\langle Ph_t,r_t\rangle\)。因为 \(A\) 有界，
\[
F'(t)=\langle[P,A]h_t,r_t\rangle .
\]
有 \(F(t)\to0\)，故
\[
\langle Ph_{\rm f},r_{\rm f}\rangle
=\int_0^\infty
\left[
\langle Ph_t,E r_t\rangle-\langle E h_t,Pr_t\rangle
\right]dt.
\tag{24.19}
\]
这里 \([A,P]=[A-T,P]\) 只按明确的双线性形式使用：
\(h_t,r_t\in\operatorname{Dom}T\)，实际 \(P\) 是 \(T\) 在有界谱区间的投影，
所以 \(Ph_t,Pr_t\in\operatorname{Dom}T\)。
\(E=A-T\) 在该域上自伴；因此可以把 \(E\) 从 \(Ph_t\) 移到 \(r_t\)，
而不需要证明 \(Ph_t\) 的 \(\mathcal N\) 图范数界。
这说明 (24.19) 没有在无界算子上使用未定义的交换子。
(24.8)、投影收缩性和 (24.15) 给出
\[
|\langle Ph_{\rm f},r_{\rm f}\rangle|
\le Cn^{-1}(\delta^{-1}+\eta^{-1/2}).
\tag{24.20}
\]

将 \(\zeta_\eta h=h_{\rm f}+h_{\rm m}\)、
\(\zeta_\eta r=r_{\rm f}+r_{\rm m}\) 展开。
中带与中带项至多 \(C\delta\)。
对中带与高远带，
\[
|\langle Ph_{\rm m},r_{\rm f}\rangle|
=|\langle h_{\rm m},Pr_{\rm f}\rangle|
\le C\sqrt\delta\,n^{-1}(\delta^{-3/2}+\eta^{-1/2}).
\]
对低远带与中带，模型谱正交给
\(\langle h_{\rm f},r_{\rm m}\rangle=0\)，因此
\[
|\langle Ph_{\rm f},r_{\rm m}\rangle|
=|\langle(P-I)h_{\rm f},r_{\rm m}\rangle|
\le C\sqrt\delta\,n^{-1}(\delta^{-3/2}+\eta^{-1/2}).
\]
最后，(24.9) 和投影收缩性把去掉 \(\zeta_\eta\) 的误差控制为 \(C\sqrt\eta\)。
总计
\[
|\langle Ph,r\rangle|
\le C\left[
\sqrt\eta+\delta+
n^{-1}\delta^{-1}+n^{-1}\eta^{-1/2}
+n^{-1}\sqrt\delta\,\eta^{-1/2}
\right].
\tag{24.21}
\]
取 \(\delta=n^{-1/2},\eta=n^{-1}\)，每项都为 \(O(n^{-1/2})\) 或更小，
即得 (24.18)。证毕。

这个命题恰好支付实际 \(H_\pm/R_\pm\) 的临界同号配对。
同侧自配对直接由 (24.17) 的泄漏平方给出，不必另证任意向量类上的完整弱核定理。

### 24.6 全部非临界频率的无对数谱泄漏

<a id="eg-dinf-f2-303"></a>

**命题 24.3（EG-DINF-F2-303）。** 对所有整数 \(k\ge2\)，
\[
\|P_nD_\sigma(k\omega)\iota_nR_+\|\le Cn^{-1/2},
\tag{24.22}
\]
负侧 \(k\le-2,R_-\) 同样成立；常数与 \(k\) 无关。

**证明。** 在四个端点集合 \(\Sigma\) 周围同时作乘法角截断
\(\chi_\eta\)，令 \(R_\eta=\chi_\eta R_+\)。
由 (24.6) 与截断支撑测度，
\[
\|R_+-R_\eta\|\le C\sqrt\eta,\qquad
\|R_\eta\|+\|\mathcal NR_\eta\|\le C\eta^{-1/2}.
\tag{24.23}
\]
乘法截断保持相位支撑
\(\operatorname{supp}R_\eta\subset\{\sin\xi\le\tanh\omega\}\)。
对全部 \(b\ge2\omega\)，
\[
a_b(\xi)-1=\sinh(2b)(\tanh b-\sin\xi)\ge c_\omega e^{2b}
\quad\text{于此支撑}.
\]
而 \(\|a_b'\|_\infty\le Ce^{2b}\)，(24.8) 的常数至多 \(Ce^{2b}\)。
高模型谱对低实际谱的半群公式因此给
\[
\|\mathcal P_n(b)R_\eta\|
\le \frac{Ce^{2b}}n
\left[
\frac{\|R_\eta\|+\|\mathcal NR_\eta\|}{c_\omega e^{2b}}
+\frac{Ce^{2b}\|R_\eta\|}{(c_\omega e^{2b})^2}
\right]
\le \frac Cn(\|R_\eta\|+\|\mathcal NR_\eta\|).
\]
每个 \(b\) 因子均显式消去。加逼近误差并取 \(\eta=1/n\) 得
\(\|\mathcal P_n(b)R_+\|\le Cn^{-1/2}\)。
由 \(\iota_n\iota_n^*=I\)，有精确范数等式
\(\|P_nD(b)\iota_nR_+\|=\|\mathcal P_n(b)R_+\|\)。
这证明正侧，负侧按相位反射同理。证毕。

### 24.7 相反临界频率的无对数 \(Q_n\) 重叠

<a id="eg-dinf-f2-304"></a>

**命题 24.4（EG-DINF-F2-304）。** 对任意两个满足 (24.6) 的模型向量 \(F,G\)，
\[
|\langle D_\sigma(\omega)\iota_nF,
 Q_nD_\sigma(-\omega)\iota_nG\rangle|\le Cn^{-1/2}
\tag{24.24}
\]
在 \(J_0\) 上一致成立。此命题不消费 (24.2)。

**证明。** 对全部 \(\Sigma\) 作 \(\eta=1/n\) 的乘法角截断，令
\(F_\eta=\chi_\eta F,G_\eta=\chi_\eta G\)。
由 (24.23)，改变目标配对造成 \(O(n^{-1/2})\) 的误差，
而
\[
\|F_\eta\|+\|G_\eta\|\le C,\qquad
\|\mathcal NF_\eta\|+\|\mathcal NG_\eta\|\le C\sqrt n.
\tag{24.25}
\]
下文省略截断下标。令
\[
u=D_\sigma(\omega)\iota_nF,\qquad
v=D_\sigma(-\omega)\iota_nG,\qquad
C_0=\cosh(2\omega)>1,
\]
\[
\mathscr L_\pm=D_\sigma(\pm\omega)ND_\sigma(\mp\omega).
\]
有限支撑上的精确共轭式及线性系数的图范数界，通过闭性推广到
\(\operatorname{Dom}N\)，给
\[
\operatorname{Dom}N\subset\operatorname{Dom}\mathscr L_\pm,\qquad
\mathscr L_++\mathscr L_-=2C_0N+\sigma(C_0-1).
\]
这两个域包含还意味着 \(D_\sigma(\pm\omega)\) 把
\(\operatorname{Dom}N\) 送入自身，故以下所有作用有定义。
由 (24.25)，
\[
\|(\mathscr L_+-n)u\|+\|(\mathscr L_--n)v\|\le C\sqrt n.
\tag{24.26}
\]

定义
\[
\mathcal F_n=\frac{Q_n}{2C_0N+\sigma(C_0-1)-2n}.
\]
它将整个物理空间送入 \(\operatorname{Dom}N\)，且
\(\|\mathcal F_n\|\le C/n\)。
EG-DINF-3 的同一精确恒等式为
\[
\begin{aligned}
\langle u,Q_nv\rangle
={}&\langle(\mathscr L_+-n)u,\mathcal F_nv\rangle
+\langle u,\mathcal F_n(\mathscr L_--n)v\rangle\\
&+\langle u,[\mathscr L_-,\mathcal F_n]v\rangle .
\end{aligned}
\tag{24.27}
\]
前两项由 (24.26) 为 \(O(n^{-1/2})\)。
交换子在 \(j\ge n+1\) 的内部带有 \(O(1/n)\) 范数；
在 \(j<n\) 上为零；唯一跳跃是 \(n,n+1\) 的一对有界带元。
这是相邻倒数差
\[
\left|
\frac1{2C_0(j+1)+\sigma(C_0-1)-2n}
-\frac1{2C_0j+\sigma(C_0-1)-2n}
\right|
\le \frac{C}{(j+1)^2}
\]
乘 \(O(j+1)\) 的三对角系数所得。
因此余项只须估计
\(C(|u_n||v_{n+1}|+|u_{n+1}||v_n|)\)。

角截断函数 \(F_\eta,G_\eta\) 的总变差为 \(O(\log(n+2))\)：
积分 (24.6) 的 \(1/\operatorname{dist}\) 奇点至距离 \(1/n\)，
每个截断函数导数的 \(L^1\) 贡献另为 \(O(1)\)。
分部积分给出其非零 Fourier 系数的
\(C\log(n+2)/|j|\) 界。
截断到 \(|j|\le R=\lfloor n/3\rfloor\) 后，头部 \(\ell^1\) 范数为
\(O(\log^2(n+2))\)，而 (24.25) 给尾部 \(\ell^2\) 范数
\[
\|\mathbf1_{\{|j|>R\}}F_\eta\|
+\|\mathbf1_{\{|j|>R\}}G_\eta\|\le Cn^{-1/2}.
\]
在这个头部，输入物理指标与输出 \(n,n+1\) 的比值不超过二；
已证固定频率实际矩阵元界给每项 \(Cn^{-1/2}\)。
尾部用实际酉性。于是
\[
|u_n|+|u_{n+1}|+|v_n|+|v_{n+1}|
\le Cn^{-1/2}\log^2(n+2).
\tag{24.28}
\]
跳跃贡献因而为 \(Cn^{-1}\log^4(n+2)\le C'n^{-1/2}\)。
最后的不等式成立是因为
\(\sup_{n\ge1}n^{-1/2}\log^4(n+2)<\infty\)，并未把对数损失塞入同一个 \(n^{-1/2}\) 主预算而不支付幂余量。
加角截断的 \(O(n^{-1/2})\) 误差，证明 (24.24)。证毕。

### 24.8 实际物理试探向量与无对数函数值比较

本节消费已经由定理 23.8 支付的 (24.2)，将实际源项、约束误差和完整一阶能量全部连接。
令
\[
\mathsf A_\sigma=c\sum_{k\in\mathbb Z}q^{|k|}D_\sigma(k\omega),
\qquad \mathsf A_{n,\sigma}=P_n\mathsf A_\sigma P_n|_{\operatorname{ran}P_n}.
\]
它们有统一严格正下界与上界，且
\(d_n=\langle\mathsf A_{n,\sigma}^{-1}e_n,e_n\rangle\)。

#### 24.8.1 全频实际展开与残差

定义
\[
x^{\rm base}=\iota_nG-qD_\sigma(\omega)\iota_nH_+
-qD_\sigma(-\omega)\iota_nH_-,
\quad z^{\rm base}=\mathsf A_\sigma x^{\rm base}.
\]
几何级数按算子范数绝对收敛，给出实际等式
\[
z^{\rm base}=\iota_nV_0+
c\sum_{k\ge1}q^kD_\sigma(k\omega)\iota_nR_+
+c\sum_{k\le-1}q^{|k|}D_\sigma(k\omega)\iota_nR_-.
\tag{24.29}
\]
令
\[
y=Q_nx^{\rm base},\qquad
\ell=P_nz^{\rm base}-e_n,\qquad x=P_nx^{\rm base}.
\]
由 \(P_{\le0}G=G,P_{\le0}V_0=e_0\)，中央项没有约束误差。

对 \(H=H_\pm\)，(24.17) 给
\[
\begin{aligned}
\|Q_nD_\sigma(\pm\omega)\iota_nH\|^2
&=\|\iota_nH\|^2-\langle\mathcal P_n(\pm\omega)H,H\rangle\\
&\le\|(I-\mathcal P_n(\pm\omega))H\|^2
\le Cn^{-1/2}.
\end{aligned}
\tag{24.30}
\]
对 \(R=R_\pm\)，实际投影范数等式及 (24.17) 给
\[
\|P_nD_\sigma(\pm\omega)\iota_nR\|\le Cn^{-1/4}.
\]
所有 \(|k|\ge2\) 项由 (24.22) 给 \(Cn^{-1/2}\)，与频率无关。
因此
\[
\|y\|+\|\ell\|\le Cn^{-1/4},\qquad
\|e_n-\mathsf A_nx\|
=\|-\ell+P_n\mathsf A_\sigma y\|\le Cn^{-1/4}.
\tag{24.31}
\]

令
\(\mathcal J_n(x)=2\operatorname{Re}\langle x,e_n\rangle-
\langle\mathsf A_nx,x\rangle\)。
完成平方的实际恒等式给
\[
0\le d_n-\mathcal J_n(x)
=\langle\mathsf A_n^{-1}(e_n-\mathsf A_nx),
e_n-\mathsf A_nx\rangle\le Cn^{-1/2}.
\tag{24.32}
\]

#### 24.8.2 两个普通非共振量

(24.2) 的固定非零频率情形与 \(e_0\) 给
\[
\langle x^{\rm base},e_n\rangle=D_2+O(n^{-1/2}).
\tag{24.33}
\]
展开 \(\langle x^{\rm base},z^{\rm base}\rangle\)。
三个同频配对的模型值为
\[
\langle G,V_0\rangle-cq^2\langle H_+,R_+\rangle
-cq^2\langle H_-,R_-\rangle=D_2.
\]
旧已证的 Fourier 系数 \(O(\log(2+|j|)/(1+|j|))\) 足以将丢失
\(j<-n\) 的同频尾部配对控制为
\(O(n^{-1}\log^2(n+2))=O(n^{-1/2})\)；
不需要把新的无对数系数渐近追加为这里的前件。
其余项都是 \(D_\sigma((k-j)\omega)\)、\(k\ne j\) 的实际标量配对，
\(j\in\{0,\pm1\}\) 固定，权重
\(q^{|k|}\le q^{-|j|}q^{|k-j|}\)。
由 (24.2) 绝对求和，得到
\[
\langle x^{\rm base},z^{\rm base}\rangle=D_2+O(n^{-1/2}).
\tag{24.34}
\]

#### 24.8.3 一阶项的四种配对

下面证明
\[
|\langle y,z^{\rm base}\rangle|\le Cn^{-1/2}.
\tag{24.35}
\]
\(y\) 是两个 \(-qQ_nD_{\pm\omega}\iota_nH_\pm\) 之和。
对 (24.29) 分四类。

1. **中央项。** 将 \(Q_n\) 移到另一边，用
   \(Q_n\iota_nV_0=\iota_n(V_0-e_0)\)。
   这成为固定非零频率的普通配对，由 (24.2) 得 \(O(n^{-1/2})\)。

2. **同号临界项。** 精确地
   \[
   \langle Q_nD_{\pm\omega}\iota_nH_\pm,
   D_{\pm\omega}\iota_nR_\pm\rangle
   =\langle\iota_nH_\pm,\iota_nR_\pm\rangle
   -\langle\mathcal P_n(\pm\omega)H_\pm,R_\pm\rangle .
   \]
   第一项的完整模型值为零，丢失尾部为
   \(O(n^{-1}\log^2(n+2))=O(n^{-1/2})\)；
   第二项正是 (24.18) 的消费者。这一项没有使用未经证明的平方提升。

3. **异号临界项。** 直接消费 (24.24) 与其共轭版本，
   得 \(O(n^{-1/2})\)。

4. **所有 \(|k|\ge2\) 项。** 写 \(Q_n=I-P_n\)。
   普通配对由移位加权版 (24.2) 控制；投影配对由 (24.22) 控制为
   \(Cn^{-1/2}\)，再对 \(cq^{|k|}\) 求和。
   所有频率常数均已统一，故总和仍为 \(O(n^{-1/2})\)。

这四类覆盖完整的实际几何展开，证明 (24.35)。

#### 24.8.4 实际无对数函数值结论

因为 \(x=x^{\rm base}-y\)，有精确能量展开
\[
\begin{aligned}
\mathcal J_n(x)
={}&2\operatorname{Re}\langle x^{\rm base},e_n\rangle
-\langle x^{\rm base},z^{\rm base}\rangle\\
&+2\operatorname{Re}\langle y,z^{\rm base}\rangle
-\langle\mathsf A_\sigma y,y\rangle .
\end{aligned}
\]
末项由 (24.31) 为 \(O(n^{-1/2})\)。
代入 (24.33)—(24.35)，得到
\(\mathcal J_n(x)=D_2+O(n^{-1/2})\)；
再用 (24.32)，即得 (24.1)。

<a id="eg-dinf-f2-305"></a>

**定理 24.5（EG-DINF-F2-305）。** 对本节固定的实际 \(p=2\) 和 \(J_0=[3/8,5/8]\)，存在 \(C<\infty,N_0\)，使全部 \(n\ge N_0\) 满足
\[
\sup_{\sigma\in J_0}|d_{n,2}(\sigma)-D_2(\sigma)|\le Cn^{-1/2}.
\]
式 (24.2) 在原实际对象上的成员资格已由定理 23.8 证明；因此这里没有遗留开放的数学前件。临界投影、全部高频间隙及异号重叠由本节前四个命题独立支付。

由于实际角有统一正下界，(24.1) 还推出
\[
\sup_{\sigma\in J_0}
|\log d_n(\sigma)-\log d_{n+1}(\sigma)|\le Cn^{-1/2}.
\]
§15.2 的实际共同复邻域与 §22 的单对数传递随即给
\[
|\rho_{n,2}(1/2)|\le Cn^{-1/2}\log(n+2),
\]
完整量词、中心角元导数及下游消费者在 §25 接续证明。
## 25. 完整中心响应定理及原测度的直接后果

### 25.1 唯一实际次数输入

固定 \(J_0=[3/8,5/8]\)。定理 23.8 的实际全频标量界对
\[
\mathcal F=\{G,H_+,H_-,R_+,R_-,V_0,V_0-e_0,e_0\}
\]
中任意顺序的两个向量成立，其中 \(G\) 的常数项为 \(D_2\)，不是一；§23 的 \(h_\pm,r_\pm,v_0\) 与 §24 的 \(H_\pm,R_\pm,V_0\) 完全相同。该定理取 \(L=0\)，正好支付§24 的全频输入，并包含负频率和全部频率的加权尾。三种外层移位 \(j=0,\pm1\) 由
\[
q^{|k|}\le q^{-|j|}q^{|k-j|}
\]
支付，固定 \(J_0\) 上 \(q^{-1}\) 有界。故定理 24.5 已在这一实际对象上证明：
\[
\sup_{\sigma\in J_0}|d_{n,2}(\sigma)-D_2(\sigma)|
\le C(n+1)^{-1/2}\qquad(n\ge N_0).
\tag{25.1}
\]
由真实 \(d_{n,2}\) 的统一正下界及闭式 \(D_2>0\)，还得到
\[
\sup_{\sigma\in J_0}
|\log d_{n,2}(\sigma)-\log d_{n+1,2}(\sigma)|
\le C(n+1)^{-1/2}.
\tag{25.2}
\]
这是实际有限逆角的比较；模型有限 Toeplitz 角或残差平方单独均未被用来替代 (25.1)。

### 25.2 中心参数的完整单对数定理

<a id="eg-dinf-f2-001"></a>

**定理 25.1（EG-DINF-F2-001）。** 对原实际 \(p=2\) 对象，存在常数 \(C\in(0,\infty)\) 和整数 \(N\)，使全部整数 \(n\ge N\) 满足
\[
|d_{n,2}'(1/2)-D_2'(1/2)|
+|\rho_{n,2}(1/2)|
\le C(n+1)^{-1/2}\log(n+2).
\tag{25.3}
\]
特别地，式 (21.1) 所要求的
\[
\exists C>0\ \exists N\ \forall n\ge N:\quad
|\rho_{n,2}(1/2)|
\le C(n+1)^{-1/2}\log(n+2)
\tag{25.4}
\]
成立。常数仅依赖固定的素数、固定模型向量族和上述固定实、复邻域，不依赖 \(n\)，不存在可任意损失的 \(\varepsilon\) 参数。本结论不声称单对数最优，也没有把更大实区间或其他素数的同阶速率列作其前件。

**证明。** 命题 15.2 给出固定于 \(n\) 的圆盘
\(|z-1/2|<r\)，其中所有实际 \(d_{n,2}(z)\) 及其共同分支
\(\ell_n(z)=\operatorname{Log}d_{n,2}(z)\) 全纯且一致有界；原构造可取 \(r\le1/16\)。因此
\[
I_*=[1/2-r/2,1/2+r/2]\subset J_0.
\]
闭式
\[
D_2(z)=\frac{1+2^{-2z}}{(1-2^{-2z})^{1+\nu}},
\qquad \nu=\frac4\pi\arctan(1/2),
\]
在 \(\Re z>0\) 取与实值相符的全纯分支，在充分小的上述圆盘内也一致有界。

分别对
\[
F_n(z)=d_{n,2}(z)-D_2(z),\qquad
f_n(z)=\ell_n(z)-\ell_{n+1}(z)
\]
使用单对数解析传递。它们在 \(I_*\) 上的函数值小量分别由 (25.1)、(25.2) 控制为 \(C(n+1)^{-1/2}\)，复圆盘上的共同界独立于 \(n\)。在该传递证明的截断公式中直接取
\[
N_n=\max\{1,\lceil\log_2(n+1)\rceil\},
\]
低阶多项式的导数至多为
\(C N_n(n+1)^{-1/2}\)，高阶解析尾至多为
\(C(N_n+2)2^{-N_n}\)。后者是 \(O(n^{-1}\log(n+2))\)，可被前者吸收。这给
\[
|F_n'(1/2)|+|f_n'(1/2)|
\le C(n+1)^{-1/2}\log(n+2).
\]
原有限次数精确恒等式为
\[
2\rho_{n,2}(1/2)
=\partial_\sigma
\bigl[\log d_{n,2}(\sigma)-\log d_{n+1,2}(\sigma)\bigr]_{\sigma=1/2}.
\]
代入即得结论，因子二保留无误。式 (24.1) 的 \(n^{-1/2}\) 与陈述的 \((n+1)^{-1/2}\) 在 \(n\ge1\) 上只差固定倍数，有限起始次数统一并入 \(N\)。证毕。

这里对实际实轴误差求导的根据是共同复解析与截断证明，不是直接微分一个实轴大 \(O\) 式。F1 的原有结论保持成立，F2 增强的是同一实际中心响应的对数预算。

### 25.3 原测度的直接消费者

<a id="eg-dinf-f2-401"></a>

**推论 25.2（EG-DINF-F2-401）。** 沿用主稿 §20 的首项系数、首一范数、递推系数及乘子对角规范。令
\[
r_\sigma=2^{-2\sigma},\qquad
\eta=1-\nu,\qquad
L_\gamma(\sigma)=(1-r_\sigma)^{\eta/2},\qquad
L_h(\sigma)=(1-r_\sigma)^{-\eta}.
\]
在固定 \(J_0\) 上，
\[
\left\|\frac{\gamma_n(\{2\},\cdot)}
{\gamma_n(\varnothing,\cdot)}-L_\gamma\right\|_{C^0(J_0)}
+\left\|\frac{h_n^{(2)}}{h_n^{(0)}}-L_h\right\|_{C^0(J_0)}
+\left\|\frac{a_n(\{2\},\cdot)}
{a_n(\varnothing,\cdot)}-1\right\|_{C^0(J_0)}
=O((n+1)^{-1/2}).
\tag{25.5}
\]
这三个差在 \(\sigma=1/2\) 处的一次参数导数为
\(O((n+1)^{-1/2}\log(n+2))\)。

以 \(\psi_\Gamma=\Gamma'/\Gamma\) 表示 digamma，避免与 §23 的纯虚幂参数混淆，则
\[
V_{nn,2}(1/2)
=\psi_\Gamma(n+1/2)-\log(2\pi)
-2(\log2)\eta
+O((n+1)^{-1/2}\log(n+2)),
\tag{25.6}
\]
\[
V_{n+1,n+1,2}(1/2)-V_{nn,2}(1/2)
=\frac1{n+1/2}
+O((n+1)^{-1/2}\log(n+2)).
\tag{25.7}
\]
最后一式是完整 F2 的原乘子消费者，并非相对于 \(1/n\) 的小误差渐近等价。

**证明。** 精确恒等式仍为
\[
\frac{\gamma_n(\{2\},\sigma)}{\gamma_n(\varnothing,\sigma)}
=\sqrt{\varsigma d_n},\qquad
\frac{h_n^{(2)}}{h_n^{(0)}}=\frac1{\varsigma d_n},\qquad
\frac{a_n(\{2\},\sigma)}{a_n(\varnothing,\sigma)}
=\sqrt{\frac{d_n}{d_{n+1}}}.
\]
实际角、闭式和 \(\varsigma\) 在 \(J_0\) 上有严格正下界，故由 (25.1)、普通链式法则及
\(\varsigma D_2=(1-r_\sigma)^\eta\) 得 (25.5)。在中心对这些精确式用链式法则，使用 (25.3) 的角元导数误差以及 \(n+1\) 的同一结论，即得所述一次导数预算。

乘子对角元的精确式为
\[
V_{nn,2}(\sigma)
=\psi_\Gamma(n+\sigma)-\log(2\pi)
-\partial_\sigma\log(\varsigma d_n).
\]
中心处的对数导数误差由
\[
\frac{d_n'}{d_n}-\frac{D_2'}{D_2}
=\frac{d_n'-D_2'}{d_n}
+D_2'\frac{D_2-d_n}{d_nD_2}
\]
控制，而
\[
\partial_\sigma\log(\varsigma D_2)
=\frac{2(\log2)\eta\,r_\sigma}{1-r_\sigma}.
\]
取 \(r_{1/2}=1/2\)，得到 (25.6)。最后使用原精确式
\[
V_{n+1,n+1,2}(\sigma)-V_{nn,2}(\sigma)
=\frac1{n+\sigma}+2\rho_{n,2}(\sigma)
\]
和 F2，得到 (25.7)。没有把不可求和的相邻误差沿 \(n\) 累加。证毕。
