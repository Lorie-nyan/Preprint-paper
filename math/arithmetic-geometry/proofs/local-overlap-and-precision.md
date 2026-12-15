# 局部球重叠核、有限精度与下降边界

外部文献核验沿用[原提取包的审查范围](../../sources/audits/semilocal-extracts/accepted-content.md)；本次整理未新增外部原文复核，适用更正已写入正文。

本稿从独立提取包选择完整数学正文，保留原来的条件与适用范围。原阶段自查不作为新的独立复核；未取得的普通迹类、完成化或实际比较仍未取得。ZIP 原件及成员指纹见 [sources.json](../sources.json)。

固定素数 $p$，$r=p^{-1/2}$，Haar 测度满足 $\operatorname{vol}(\mathbb Z_p)=1$；本稿内积共轭第一变量。

**DEP / 判重。** 不另登记“正定核产生 GNS”的标准一般结果。`A-GRAM-IS-INVERSE-MULTIPLIER THM` 已有另一个逆乘子对象；`C-PRIME2-CUBIC-COMPRESSION THM` 的 $K_{C,n}$ 含实际 Gamma 权及 $q_C=2^{-\sigma}$，不等于这里的球重叠 $K_p$。`B-SEMILOCAL-THRESHOLD THM` 的有限窗移位原子非紧性也不是这里的双边平移核。下文没有证书或 THM-CA 输入。

<a id="k1"></a>

## K1 — CLAIM：Poisson 状态与 local relative 的正负号（THM）

**HYP。** 在 Laurent $*$ 代数 $\mathbb C[z,z^{-1}]$ 上 $z^*=z^{-1}$，$\omega_r(z^k)=r^{|k|}$；$\omega_0(h)$ 是 $h$ 的常数系数。

**PROOF。** 两个几何级数给出绝对收敛 Fourier 级数

$$
P_r(e^{i\theta})=\frac{1-r^2}{1-2r\cos\theta+r^2}
=\sum_{k\in\mathbb Z}r^{|k|}e^{ik\theta}.
$$

其密度严格为正、质量为 1，所以 $\omega_r(h)=\int_\mathbb T hP_r\,dm$ 为忠实状态；密度界为 $(1-r)/(1+r)\le P_r\le(1+r)/(1-r)$。若 $a=\sum c_nz^n$、$h=a^*a$，

$$
h_k=\sum_m\overline c_m c_{m+k},\qquad
(\omega_r-\omega_0)(a^*a)
=\sum_{m\ne n}\overline c_m c_n r^{|m-n|}.
$$

取 $a=1+z$、$1-z$，相对值分别为 $2r$、$-2r$，故相对泛函不是正或负泛函。

在本文局部采样方向 $F_n=F(\iota_p(p^n)^{-1})$ 上，$W_p^\circ=(\log p)(\omega_r-\omega_0)$ 为正号的 off-identity 系数，完整 Weil 形式的孤立有限位项是 $L_p^\circ=-W_p^\circ$。代数上加回 $(\log p)\omega_0$ 得 $(\log p)\omega_r$，但这不是 PV 规范选择，也不是迹异常（[证明与范围](finite-type-trace-anomaly.md)）的 profile counterterm。

**CHECK。** $\omega_0$ 是 Haar 常数系数，不是 $h(z=1)$。Laurent 采样的 $F_0$ 对应 identity 样本，仍不能把两种线性泛函在不同代数中的定义混同。局部补成状态不推出完整 Weil 型非负。

<a id="k2"></a>

## K2 — CLAIM：双边球模型与精确 GNS 识别（THM）

**HYP。** 对每个 $n\in\mathbb Z$，取 $\varphi_n=p^{n/2}\mathbf1_{p^n\mathbb Z_p}$；$D_pf(x)=p^{1/2}f(p^{-1}x)$。

**PROOF。** $\|\varphi_n\|=1$；若 $m\le n$，两个球的交集为 $p^n\mathbb Z_p$，所以

$$
\langle\varphi_m,\varphi_n\rangle
=p^{(m+n)/2}p^{-n}=r^{n-m}=r^{|m-n|}.
$$

换元 $x=py$ 给 $dx=p^{-1}dy$，证明 $D_p$ 酉；支撑变换和幅度同时给出 $D_p\varphi_n=\varphi_{n+1}$。GNS 映射 $[z^n]\mapsto\varphi_n$ 保持全部 Gram 配对，因而延拓为 $L^2(\mathbb T,P_rdm)$ 与闭球张成空间的酉同构，且 intertwine $M_z$ 与 $D_p$。

**CHECK。** 靶是闭球张成空间；不是整个 $L^2(\mathbb Q_p)$ 或整个半局部商空间。球真空已经带 Poisson 权，不能再把同一 Euler 权重复施加一次。

<a id="k3"></a>

## K3 — CLAIM：有限 Gram 的 determinant、三对角逆与 whitening（THM）

**HYP。** $K_N=(r^{|i-j|})_{i,j=0}^N$，大小为 $N+1$。

**PROOF：determinant。** 从最后一行开始，以原上一行作 $R_i\leftarrow R_i-rR_{i-1}$，不改变 determinant；第 $i$ 行在 $j<i$ 为 0、对角为 $1-r^2$。所以

$$
\det K_N=(1-r^2)^N.
$$

对 $N\ge1$，直接相乘检验

$$
K_N^{-1}=\frac1{1-r^2}
\begin{pmatrix}
1&-r&&&\\
-r&1+r^2&-r&&\\
&\ddots&\ddots&\ddots&\\
&&-r&1+r^2&-r\\
&&&-r&1
\end{pmatrix}.
$$

内部列的三项在离对角处相消，对角余 $1-r^2$；端点列只有两项，端点对角也余 $1-r^2$。$N=1$ 没有内部行，两端对角都为 1；$N=0$ 必须单列 $K_0^{-1}=[1]$。

**PROOF：whitening。** 令 $s=\sqrt{1-r^2}$，$\psi_0=\varphi_0$、$\psi_n=(\varphi_n-r\varphi_{n-1})/s$（$n\ge1$）。K2 的 Gram 逐项相消，给出这些向量正交且归一，并有

$$
\varphi_n=r^n\psi_0+s\sum_{j=1}^nr^{n-j}\psi_j.
$$

所以 Cholesky 矩阵 $L_{n0}=r^n$、$L_{nj}=sr^{n-j}$（$1\le j\le n$），$K_N=LL^*$。反向差矩阵 $A$ 的 $A_{00}=1$、$A_{nn}=1/s$、$A_{n,n-1}=-r/s$，满足 $AKA^*=I$，因此 $K_N^{-1}=A^*A$，又得到上面三对角与两端系数。

**CHECK。** whitening 是有限或单边截段的创新基；不把它当作全半局部载体的基变换。determinant 指数为 $N$，不是矩阵大小 $N+1$。

<a id="k4"></a>

## K4 — CLAIM：双边逆先压缩与有限段先取逆的端点差（THM）

**HYP。** $K$ 为 $\ell^2(\mathbb Z)$ 上核 $r^{|i-j|}$ 的卷积；$S\delta_n=\delta_{n+1}$。$P_N$ 为 $0,\ldots,N$ 的压缩。

**PROOF。** 卷积核属于 $\ell^1$，Fourier 变换把 $K$ 识别为严格正乘子 $P_r$，所以

$$
K^{-1}=\frac{(1+r^2)I-r(S+S^*)}{1-r^2},\qquad
\sigma(K)=\left[\frac{1-r}{1+r},\frac{1+r}{1-r}\right].
$$

对 $N\ge1$，K3 与双边逆压缩相比，只有两个端点不同：

$$
P_NK^{-1}P_N-K_N^{-1}
=\frac{r^2}{1-r^2}(E_{00}+E_{NN}).
$$

其秩为 2。$N=0$ 时两端重合，差为 $2r^2/(1-r^2)E_{00}$，秩为 1，不能继续称秩二。谱区间由连续符号的值域得到；有限压缩的本征值受同样界控制，但一般不达到双边谱端点。

在 $p=2$，$r=1/\sqrt2$：有限逆端点为 2，内部为 3，次对角为 $-\sqrt2$；双边逆为 $3I-\sqrt2(S+S^*)$，$K$ 的符号为 $1/(3-2\sqrt2\cos\theta)$，双边谱为 $[3-2\sqrt2,3+2\sqrt2]$。这些都是精确代数式，未使用浮点验收。

**CHECK / VALUE。** “精度矩阵的内部三对角”与“两端边界修正”各有对象，压缩和求逆不能互换。

<a id="k5"></a>

## K5 — CLAIM：双边相对核非紧及截段极限的拓扑（THM）

**HYP。** $T=K-I$ 为上面的双边算子。

**PROOF。** 符号为

$$
t_r(\theta)=\frac{2r(\cos\theta-r)}{1-2r\cos\theta+r^2},\qquad
\sigma(T)=\left[-\frac{2r}{1+r},\frac{2r}{1-r}\right],\quad
\|T\|=\frac{2r}{1-r}.
$$

该符号取正、负值，与 K1 一致。标准基 $\delta_n$ 弱趋于 0，但
$\|T\delta_n\|^2=\sum_{k\ne0}r^{2|k|}=2r^2/(1-r^2)>0$。紧算子必须把弱零有界序列送到范数零序列，故 $T$ 非紧，不属于任何有限 $\mathfrak S_q$。

中心截段 $P_M=\mathbf1_{[-M,M]}$ 强趋于 $I$，对任何有界 $T$，$P_MTP_M\to T$ 强算子；有限秩项若范数趋于 $T$ 则 $T$ 紧，与上面矛盾。单边 $P_N=\mathbf1_{[0,N]}$ 强趋于 $P_+$，所以其零延拓只强趋于 $P_+TP_+$；例如 $(-1,0)$ 的核项被永久删去，不会弱趋于双边 $T$。

有限相对矩阵的 Hilbert–Schmidt 范数为

$$
\|K_N-I\|_2^2
=2\sum_{k=1}^N(N+1-k)r^{2k}
=\frac{2Nr^2}{1-r^2}+O_r(1).
$$

在 $p=2$ 精确为 $2N-2+2^{1-N}$。对角为零给出有限 trace 为 0，但不是无限 trace-class 或 Fredholm determinant 的许可证。此时 $\sigma(K-I)=[2-2\sqrt2,2+2\sqrt2]$。

**CHECK。** 非紧性属于双边平移相对核；没有据它推断完整 Sonin 压缩或整个 Weil 形式的 Schatten 状态。

<a id="k6"></a>

## K6 — CLAIM：单位相位保持 Gram 谱却改变局部相对值（THM）

**HYP。** $|\alpha|=1$，$\omega_{r,\alpha}(z^k)=r^{|k|}\alpha^k$，相位方向固定。

**PROOF。** 状态密度为 $(1-r^2)/|\zeta-r\alpha|^2$，其 Fourier 展开和 K1 同样给出指定 moments。Gram 为
$K_\alpha(m,n)=r^{|m-n|}\alpha^{n-m}$。$D_\alpha\delta_n=\alpha^n\delta_n$ 给出 $K_\alpha=D_\alpha^*KD_\alpha$，每个有限压缩的谱相同。

但是在 $a=c_0+c_1z$ 上

$$
Q_{r,\alpha}(a)=(\omega_{r,\alpha}-\omega_0)(a^*a)
=2r\Re(\alpha\overline c_0c_1).
$$

对 $a_\varphi=A+Be^{i\varphi}z$，$A,B>0$，若某数据 $D$ 把 $\varphi=0,\pi$ 认成同一点，任何只经 $D$ 因子化的预测器都给同一 $C$。真实未扭值为 $\pm2rAB$，三角不等式给出最大误差至少 $2rAB$。若整条相位轨道数据相同，置 $a=2rAB>0$，则对任意 $C\in\mathbb C$，

$$
\sup_\varphi|a\cos\varphi-C|
=\max\{|a-C|,|-a-C|\}
=\sqrt{(a+|\Re C|)^2+(\Im C)^2}.
$$

这是因为 $|x-C|$ 在实线段 $[-a,a]$ 上为凸函数，最大值在端点取得。仅当 $C$ 为实数时可写成 $a+|C|$。对所有复预测值取下确界，最小最大误差仍恰为 $a=2rAB$，在 $C=0$ 处达到。此处已吸收 [C09](../../sources/audits/semilocal-extracts/corrections.md#c09)。

系数模、$a^*a$ 的系数模、标量 Gauss profile $\max\{\log A,\log B+t\}$ 及零点半径 $A/B$ 在轨道上都不变。任何 degree 或粗 HN polygon 若也在该轨道上不变，就受到同一障碍；这里未假设所有 HN 对象都相位盲。加一个只依赖常数项 $A^2+B^2$ 的固定 identity 修正无效。

相反，保留 $\gamma(a)=\overline c_0c_1$ 就有 $Q_{r,\alpha}=2r\Re(\alpha\gamma)$；所有单位扭都需要完整复 $\gamma$，未扭值只需要其实部。多模下保留全部复自相关 $h_k=\sum\overline c_m c_{m+k}$ 即可重建指定相对值。

**CHECK。** 该 no-go 只否定已声明的数据因子化；不排除复系数、完整 divisor、framed lattice、extension 或 semilocal coupling。反转局部 inversion 约定会共轭 $\alpha$，正性与信息丢失结论不变。

<a id="k7"></a>

## K7 — CLAIM：Tate midpoint 的内在几何与选定 cut 的传输（THM）

**HYP。** $q_T=p^{-1}$、$r=\sqrt{q_T}$、$L=\log p$，复商 $E_p=\mathbb C^\times/q_T^{\mathbb Z}$；选 cut 环域 $q_T\le|z|\le1$，端点径向识别。$q_T$ 是该复商的 deck 参数，不作为路线 C 的 $\sigma$ 变形。

**PROOF。** $\jmath(z)=q_T/\overline z$ 满足 $\jmath(q_T^nz)=q_T^{-n}\jmath(z)$、$\jmath^2=1$，所以降为商上的反全纯 involution。写 $z=e^{-t+i\theta}$，作用为 $(t,\theta)\mapsto(L-t,\theta)$；模 $t\sim t+L$ 的两个固定圆为 $t=0,L/2$。midpoint 圆 $|z|=r$ 逐点固定，$[r]^2=[q_T]=[1]$ 且 $r\ne q_T^n$，故 $[r]$ 恰为二阶类。

定义圆上的 Poisson 传输 $T_sf=P_s*f$，$0\le s<1$，$T_1=I$。Fourier 级数给出 $T_se^{in\theta}=s^{|n|}e^{in\theta}$，所以它是保常数、保函数非负、自伴的 $L^2$ 收缩，并且
$T_sT_t=T_{st}$、$T_{e^{-u}}=e^{-u|D_\theta|}$。$T_r$ 是选定外边界 disk 填充到 midpoint 的时间 $L/2$ 传输，$T_r^2=T_{q_T}$。

**CHECK。** midpoint 圆及二阶类内在；“外边界”、disk 填充及其 $T_r$ 依赖 cut 和一侧填充。不是 p-adic Frobenius 环带下降。

<a id="k8"></a>

## K8 — CLAIM：有限环域 multiplier 及标量 Tate 下降失败（THM）

**HYP。** 环域两边的平滑数据为 $f=\sum f_ne^{in\theta}$、$g=\sum g_ne^{in\theta}$。

**PROOF：两边 Dirichlet 问题。** 在 conformal 柱坐标，零模仿射，非零模满足 $u_n''-|n|^2u_n=0$，所以

$$
u_n(t)=\frac{\sinh(|n|(L-t))}{\sinh(|n|L)}f_n
+\frac{\sinh(|n|t)}{\sinh(|n|L)}g_n\quad(n\ne0).
$$

midpoint 为 $(f_0+g_0)/2$ 与 $(f_n+g_n)/(2\cosh(|n|L/2))$。仅外边界的 harmonic measure 质量为 $1/2$；条件化为质量 1 后非零 multiplier 为 $1/\cosh(|n|L/2)$，仍不同于 $r^{|n|}=e^{-|n|L/2}$。故 K7 的 disk 传输不是标准有限环域两边 harmonic measure。

**PROOF：下降及群作用。** disk Poisson 延拓限制到 cut 环域，两 seam 值分别为 $f$、$T_{q_T}f$。标量下降要求 $T_{q_T}f=f$，即 $(q_T^{|n|}-1)f_n=0$，只能是常数。二阶类 $[r]$ 的群作用必须平方为恒等，而 $T_r^2=T_{q_T}$ 在每个非零模上不为恒等，故不能代表此类的平移或作用。$r$ 与 $q_Tr$ 是同一商点，但 $P_r$ 与 $P_{q_Tr}$ 的第一 Fourier 系数不同，$[z]\mapsto P_{|z|}$ 也依赖 lift。

紧复 torus 上全局光滑 harmonic 标量函数由积分分部得 $\int|\nabla u|^2=0$，只能常数；归一化 Green 核则有对角对数奇性和补偿平均质量的 Laplace 方程。$P_r$ 光滑、正、质量 1，且已经不满足上述 seam 下降，所以不是这个标量全局 harmonic 或 Green 核。

**CHECK / OPEN。** 只否定所述标量 disk-Poisson 下降和群作用。line-valued 核、automorphy factor、correspondence 或更完整的几何载体不在 no-go 量词内，也未在本阶段构造。
