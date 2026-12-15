# 核导数、外尾型恒等式与近零谱簇强穷尽

2026-10-25 整理。保留 FS-1—FS-3 及 X1—X3 的完整证明。指数收缩谱窗强趋恒等算子是强拓扑结论，不是算子范数收敛，也不证明真基态属于所选簇或趋于 K。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [riemann-kernel-truncation.md](riemann-kernel-truncation.md)
- [strong-residual.tex](../../prolate-residuals/papers/strong-residual.tex)


## 来源单元：full-spectrum.md，原第 35—164 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 2. 导数族及精确指数尾界

设

\[
h(u)=\frac\pi2u^2(2\pi u^2-3)e^{-\pi u^2},\qquad
K(x)=e^{x/2}\sum_{n\ge1}h(ne^x).
\]

同轮核分析已经证明 \(K\) 实、偶、光滑且严格为正，\(\widehat K(z)=\Xi(z)/4\)，以及 \(\mathfrak W K=0\)。这里的全局 \(\mathfrak W\) 保留完整阿基米德项、全部素数幂和平移不变极点核 \(2\cosh((x-y)/2)\)。

**命题 FS-1（精确 \(\pi\) 指数与导数零方向）。** 对每个整数 \(j\ge0\)，有常数 \(C_j<\infty\)，使

\[
|K^{(j)}(x)|\le C_j e^{(2j+9/2)|x|}e^{-\pi e^{2|x|}},
\qquad \mathfrak W K^{(j)}=0. \tag{FS1}
\]

证明：当 \(x\ge0\) 时，逐项微分把 \(K^{(j)}\) 写成有限个
\(n^d e^{b x}e^{-\pi n^2e^{2x}}\) 的和，其中 \(b\le2j+9/2\)。对于固定 \(d\)，
\(\sum_{n\ge1}n^d e^{-\pi(n^2-1)e^{2x}}\le\sum_{n\ge1}n^d e^{-\pi(n^2-1)}<\infty\)。这证明右半轴的界；\(K\) 偶给出左半轴。由于该界对各阶导数成立，全局算术和在紧 \(x\) 集上一致绝对收敛，其逐阶导数亦然；阿基米德第二差分在 \(s=0\) 处为 \(O(s^2)\)，在无穷远受指数核控制；极点积分有全部指数矩。因此可逐项微分 \(\mathfrak W K=0\)，得到全部等式。证毕。

固定最高阶 \(N\)，令

\[
D_N(\lambda)=C_N^*\lambda^{2N+9/2}e^{-\pi\lambda^2},\qquad
\ell_{j,a}=(1-P_a)K^{(j)},\quad p_{j,a}=P_aK^{(j)}.
\]

增大 \(C_N^*\) 覆盖 \(0\le j\le N+1\)。当 \(\lambda\) 足够大、例如满足 \(2\pi\lambda^2\ge2N+17/2\) 时，对 \(s\ge0\)、\(0\le j\le N\)，由 \(e^{2s}-1\ge2s\) 得

\[
|K^{(j)}(\pm(a+s))|\le D_N(\lambda)e^{-2s},\qquad
|K^{(j+1)}(\pm(a+s))|\le D_N(\lambda)\lambda^2e^{-2s}. \tag{FS2}
\]

允许再增大固定常数，故以下统一写为

\[
\|\ell_{j,a}\|_\infty\le D_N,\quad
\|\ell_{j,a}\|_1\le D_N,\quad
\|\ell_{j,a}\|_2^2\le D_N^2/2,\quad
|D\ell_{j,a}|(\mathbb R)\le C_N\lambda^2D_N. \tag{FS3}
\]

末式包括 \(\pm a\) 处的两个跳跃，不能只计算外区间的经典导数。\(p_{j,a}\) 是紧支撑 BV 函数，故属于 \(\operatorname{Dom}A_a\)；这里直接使用 [残差论文][SR] `lem:strong-domain`、`lem:bv-action` 的完整 BV 域接口；下文对 Gaussian 导数族的全局相消与二次型延伸仍须本稿自身的尾界，不由紧源定理代替。

## 3. 内截断与外尾的二次型恒等式

**命题 FS-2（二次外尾恒等式）。** 对任意固定 \(i,j\ge0\)，

\[
\boxed{\quad
\mathfrak w[p_{i,a},p_{j,a}]
=\mathfrak w[\ell_{i,a},\ell_{j,a}].\quad} \tag{FS4}
\]

两边均为原符号、原极点的完整型；右边的素数幂求和为全部 \(q\ge2\)。

证明：\(K^{(i)}\)、\(K^{(j)}\) 及其截断、外尾均为 BV、具有所有所需指数矩。阿基米德项由 \(\log\)-加权 Fourier 积分收敛；算术绝对收敛可由下文的尾相关界及紧支撑—外尾相关界证明；极点项由指数矩收敛。因此可以双线性展开，并把 \(\mathfrak w[K^{(i)},v]\) 写为 \(\langle\mathfrak W K^{(i)},v\rangle=0\)，这里 \(v\) 可取另一核导数或其截断。于是

\[
\mathfrak w[p_i,p_j]+\mathfrak w[\ell_i,p_j]=0,
\qquad
\mathfrak w[p_i,p_j]+\mathfrak w[p_i,\ell_j]=0.
\]

再对 \(0=\mathfrak w[K^{(i)},K^{(j)}]\) 展开，得到 (FS4)。这只是合法的积分恒等式，未使用全局正性或任何全局闭型。证毕。

**命题 FS-3（完整外尾能量界）。** 对固定 \(N\)，存在 \(C_N'<\infty\) 与阈值，使全部复系数 \(z=(z_0,\ldots,z_N)\) 满足

\[
\left|\mathfrak w\left[\sum_{j=0}^N z_j\ell_{j,a}\right]\right|
\le C_N'\|z\|_{\ell^2}^2\lambda^{4N+10}(1+a)e^{-2\pi\lambda^2}. \tag{FS5}
\]

证明只需讨论具有 (FS2)–(FS3) 的一个尾函数 \(\ell\)；有限线性组合用 \(\sum|z_j|\le\sqrt{N+1}\|z\|\) 吸收固定常数。

阿基米德二次型为

\[
b_\infty\|\ell\|_2^2+
\int_0^\infty\nu(s)\|\ell(\cdot+s)-\ell\|_2^2\,ds.
\]

BV 平移界及 (FS3) 给

\[
\|\ell(\cdot+s)-\ell\|_2^2
\le\min\{2D_N^2,\ C_ND_N^2\lambda^2s\}.
\]

在 \((0,\lambda^{-2})\)、\((\lambda^{-2},1)\)、\((1,\infty)\) 分别积分，利用 \(\nu(s)\le1/s\) 和 \(\nu(s)\le2e^{-s/2}\)，得到阿基米德项绝对值 \(\le C_ND_N^2(1+a)\)。

对算术项，令
\(C_\ell(s)=\int|\ell(x)\ell(x+s)|\,dx\)。同侧两尾与跨越两尾分别给出精确的包络

\[
C_\ell(s)\le D_N^2\left\{\tfrac12e^{-2s}
 +(s-2a)_+e^{-2(s-2a)}\right\},\qquad s\ge0. \tag{FS6}
\]

例如跨尾时 \(x\in[a-s,-a]\)，两指数包络的乘积恒为 \(D_N^2e^{-2(s-2a)}\)，区间长度为 \(s-2a\)。因此

\[
2\sum_{q\ge2}c_q C_\ell(\log q)
\le C D_N^2\{1+\lambda(1+a)\}. \tag{FS7}
\]

此处只用 \(\Lambda(q)\le\log q\)：第一项由 \(\sum_{n\ge2}(\log n)n^{-5/2}<\infty\) 控制；第二项令 \(X=e^{2a}=\lambda^2\)，估计

\[
X^2\sum_{n>X}(\log n)\log(n/X)n^{-5/2}
\le C X^{1/2}(1+\log X).
\]

按 \((2^kX,2^{k+1}X]\) 分段即可证明，余下级数为常数倍
\(\sum_{k\ge0}2^{-3k/2}(k+1)(\log X+k+1)\)。在 \(q=X\) 的阈值，跨尾项长度为零；无需丢弃阈值原子。

极点矩满足

\[
\int e^{\pm x/2}|\ell(x)|dx
\le D_N\left(\frac23\lambda^{1/2}+\frac25\lambda^{-1/2}\right),
\]

从而两极点合项的绝对值 \(\le CD_N^2\lambda\)。合并三部分，得到 \(CD_N^2\lambda(1+a)\)，即 (FS5)。证毕。

这里指数 \(e^{-2\pi\lambda^2}\) 来自**二次外尾**。它不是把线性残差界平方后未经消元写成能量，也不表示已经证明该能量为正。


## 来源单元：exponential-cluster-exhaustion.md，原第 1—114 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

# 指数收缩近零谱簇的强穷尽：导数全性与基态识别的分离

本次记录作者推导，2026-10-16。仓库来源固定为 `Lorie-nyan/RH@ec90440859af849f3bae114ef99c3a91bfc1e312`。本稿仅作必要作者自查，未作独立复查。下述结果无条件，不使用 RH、NX 或基态单性。

## 1. 输入与消费者

完整半局部 Weil 算子仍记为 $A_\lambda$，窗口为 $I_a=(-a,a)$、$a=\log\lambda$。$P_a$ 为 $L^2(\mathbb R)$ 到该窗口的正交投影，$Z_a$ 为零延拓。Riemann 核 $K$ 满足 $\widehat K=\Xi/4$。

本次记录 已删除的 GAP2 历史来源 的 LM-1–LM-3 与 已删除的 GAP2 历史来源 的导数族证明给：每个固定非负整数 $j$，$K^{(j)}$ 是光滑的全局 Weil 零向量；其硬截断

$$u_{\lambda,j}=K^{(j)}|_{I_a}\in\operatorname{Dom}A_\lambda$$

满足

$$\|Z_au_{\lambda,j}-K^{(j)}\|_2\to0,\qquad
\|A_\lambda u_{\lambda,j}\|_2
\le C_j\lambda^{2j+11/2}(1+\log\lambda)^{3/2}e^{-\pi\lambda^2}. \tag{1.1}$$

所有常数仅对固定 $j$ 使用。目标是把“每个固定维数有近零子空间”推进为对完整 Hilbert 空间的强拓扑结论，同时精确说明这仍不挑选真实基态。

## 2. Riemann 核全部导数在普通 $L^2$ 中全

**命题 X1（作者证明）。**

$$\overline{\operatorname{span}\{K^{(j)}:j\ge0\}}^{L^2(\mathbb R)}=L^2(\mathbb R). \tag{2.1}$$

偶阶导数在偶子空间中全；奇阶导数在奇子空间中全。

**证明。** 首先核对 Fourier 衰减所需的解析性。对 $z=x+iy$、$|y|<\pi/4$，级数

$$K(z)=e^{z/2}\sum_{n\ge1}h(ne^z)$$

局部正规收敛，因为 $\Re(e^{2z})=e^{2x}\cos(2y)>0$。Poisson 公式在实轴给 $K(-x)=K(x)$，恒等定理将其延拓到该条带。固定 $0<s<\pi/4$ 后，右端由 Gaussian 级数控制，左端由反射控制，所以 $K(x\pm is)$ 随 $|x|\to\infty$ 双指数下降，并在各中间水平线有一致可积包络。矩形围道平移因此给

$$|\widehat K(t)|\le C_s e^{-s|t|},\qquad t\in\mathbb R. \tag{2.2}$$

这里没有用到 RH，也不需要关于 $\zeta$ 在临界线上的额外估计。

若 $g\in L^2(\mathbb R)$ 与所有 $K^{(j)}$ 正交，则由 Plancherel，

$$\int_{\mathbb R}\overline{\mathscr Fg(t)}(it)^j\mathscr FK(t)\,dt=0\quad(j\ge0). \tag{2.3}$$

由 (2.2) 与 Cauchy–Schwarz，对任意 $0<r<s$，函数

$$H(t)=\overline{\mathscr Fg(t)}\mathscr FK(t)$$

满足 $\int e^{r|t|}|H(t)|dt<\infty$。于是 $\Phi(z)=\int H(t)e^{izt}dt$ 在 $|\Im z|<r$ 全纯，可逐阶求导，(2.3) 给 $\Phi^{(j)}(0)=0$。恒等定理与 Fourier 唯一性给 $H=0$ 几乎处处。$\widehat K=\Xi/4$ 是非零整函数，其实轴零集离散，故 $\mathscr Fg=0$ 几乎处处，即 $g=0$。

最后，若偶函数与所有偶阶导数正交，它也因宇称与所有奇阶导数正交，遂由完整全性为零；奇空间同理。证毕。

本命题只关于普通 $L^2(dx)$。不能把它误搬到以 $K$ 构造的加权能量空间；加权空间可能保留非平凡零点评价泛函。

## 3. 一个明确的指数收缩谱窗已经强穷尽整个空间

对充分大 $\lambda$ 定义

$$\delta_\lambda=\exp\bigl(-\pi\lambda^2+(\log\lambda)^2\bigr),$$

以及扩展为 $L^2(\mathbb R)$ 上正交投影的

$$\mathsf Q_\lambda
=Z_a\mathbf1_{[-\delta_\lambda,\delta_\lambda]}(A_\lambda)P_a. \tag{3.1}$$

**定理 X2（作者证明）。**

$$\mathsf Q_\lambda\xrightarrow[\lambda\to\infty]{\rm strong}I. \tag{3.2}$$

因此 $\operatorname{rank}\mathsf Q_\lambda\to\infty$。奇、偶限制的秩分别趋于无穷，且相应投影分别强趋各自的恒等投影。

**证明。** 谱定理给，对每个固定 $j$，

$$\|(I-\mathsf Q_\lambda)K^{(j)}\|_2
\le\|K^{(j)}-Z_au_{\lambda,j}\|_2
+\delta_\lambda^{-1}\|A_\lambda u_{\lambda,j}\|_2. \tag{3.3}$$

由 (1.1)，第二项至多

$$C_j\lambda^{2j+11/2}(1+\log\lambda)^{3/2}
e^{-(\log\lambda)^2}\to0.$$

第一项也趋零。命题 X1 给出稠密的有限线性组合类，而 $\|I-\mathsf Q_\lambda\|\le1$，故 (3.2) 成立。

任取 $N$ 个正交单位向量 $e_1,\ldots,e_N$。由强收敛，充分大参数时它们的投影 Gram 矩阵任意接近 $I_N$，从而 $\operatorname{rank}\mathsf Q_\lambda\ge N$。对每个 $N$ 都成立，秩遂趋于无穷。完整算子与反射交换，偶／奇全性给分扇区结论。证毕。

也可把 $\delta_\lambda$ 换成任一满足

$$\frac{\delta_\lambda e^{\pi\lambda^2}}{\lambda^M}\to\infty
\quad\text{对每个固定 }M>0$$

的正数列；例如固定 $0<\kappa<\pi$ 时 $e^{-\kappa\lambda^2}$。上述结论没有让导数阶数随 $\lambda$ 增长：先对每个固定向量证明收敛，再用一致范数界和稠密性延拓。由强收敛得到秩发散，也没有提供发散速率。

## 4. 为什么这仍没有识别谱底

**推论 X3。** 若 $\psi_\lambda$ 为某个本征向量族，$\|\psi_\lambda\|=1$，且其本征值满足 $|\theta_\lambda|>\delta_\lambda$，则该族在零延拓后弱趋零。

证明：$\mathsf Q_\lambda\psi_\lambda=0$，所以对任意固定 $f\in L^2$，

$$|\langle f,\psi_\lambda\rangle|
=|\langle(I-\mathsf Q_\lambda)f,\psi_\lambda\rangle|
\le\|(I-\mathsf Q_\lambda)f\|\to0.$$

因此，即使指数收缩近零簇已经强穷尽整个空间，它仍可在每个参数处漏掉极低、随参数逃逸的本征方向。已删除的 GAP2 历史来源 的无条件二分恰说明：若 RH 失败，完整谱底趋于负无穷，其全部单位基态都属于这种逃逸情形。不存在“近零簇包含几乎全部固定向量，所以必含基态”的推理。

若 RH 成立，导数尾能量估计使基态能量也落在这个收缩窗中；但窗口内的秩趋于无穷，仍不能从 (3.2) 选定 $K$ 这一个方向。主稿的有限有效矩阵必须同时支付其余候选空间的作用及可能增长的维数。单个模型谱隙没有代替此项真实选择问题。

## 5. 必要作者自查

- 使用的是 $K$ 的加性变量复条带；并未把乘性源 Fourier 变换与本稿变换混用。
- 全性证明先由指数衰减给 $H\in L^1$ 的指数矩，再用解析恒等定理；没有仅从所有多项式矩为零就无条件断言 $H=0$。
- $\Xi$ 的实轴零集测度零是非零整函数的性质，不依赖 RH 或零点单性。
- 每个硬截断均在真算子域，(3.3) 是谱定理估计，不要求其属于 $\operatorname{Dom}A^2$。
- 窗口投影的扩展显式含 $P_a$ 和 $Z_a$；(3.2) 在共同的 $L^2(\mathbb R)$ 上有明确意义。
- 极限为强算子拓扑，不能改写成算子范数收敛；每个有限秩投影与恒等算子的范数距离仍为 $1$。
- 指数窗强穷尽是新得到的无条件簇结论，不能登记为 GAP2 或 RH 的证明。

[SR]: ../../prolate-residuals/papers/strong-residual.tex
