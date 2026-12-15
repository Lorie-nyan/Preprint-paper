# 双矩核的归一化与扰动稳定性

2026-10-25 整理。完整保留原 §§1–6 的命题和证明，包括所有秩分层、方差尺度、复数扰动和非实际族的代数例子。PL 已给出实际族的恰秩二和单位方向，但没有收入本工具的全套扰动估计。

来源：[`route-c/proofs/route-c-t2-normalized-moment-kernel.md`](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t2-normalized-moment-kernel.md#L7)，固定提交 `a7396fd6e5de7fe451e34c4b843916a690f7f3cd`，原行 7–276。原数学自带的独立复核与版本范围见 [来源记录](../reviews/source-review-provenance.json)；本次提取不构成新的数学复核。旧 T 编号只标识来源，不恢复研究记录或推进任务。

## 1. 原对象、输入和本次记录实际目标

固定任意实数 $\lambda>1$，只取原全阶数 $J=\{0,4,8\}$ 的正交归一偶模式，区间外零延拓。定义等距映射
$$
\Psi_\lambda:\mathbb C^3\longrightarrow L^2(\mathbb R)^{\rm even},
\qquad \Psi_\lambda x=\sum_{j\in J}x_j\psi_{j,\lambda}.
$$
采用 $\widehat f(y)=\int f(x)e^{-2\pi ixy}dx$。沿用原数据
$$
b_j=\psi_{j,\lambda}(0),\quad
P_\lambda\mathcal FP_\lambda\psi_{j,\lambda}
=\kappa_j\psi_{j,\lambda},\quad
M=\begin{pmatrix}b_0&b_4&b_8\\
\kappa_0b_0&\kappa_4b_4&\kappa_8b_8\end{pmatrix}.
\tag{1}
$$
由原矩条件，$\mathcal F_{\lambda,1}=\Psi_\lambda\ker M$。全部矩阵范数均为欧氏算子范数，$^*$ 为共轭转置。下文 $\Pi$ 表示 $\mathbb C^3$ 上的核正交投影，**不是 T1 中的 Weil 极点算子**。所有量可依赖 $\lambda$；省略下标不表示已证明参数一致渐近。

| 输入 | 已核状态／位置 | 本文实际消费 |
|---|---|---|
| C-MOMENT-CORRECTION | [PL](../papers/near-zero-clusters.tex)，`lem:moment-space`、`eq:SF` | 原双矩等价于 $\ker M$，原空间至少一维；不预设恰一维 |
| T1 §5 的模式资格 | [PL](../papers/near-zero-clusters.tex)，`P1`、`P2`、`eq:finite-Fourier`、`lem:moment-space` | 原模式有解析代表，$\kappa_j\ne0$，因此点值和矩阵确实良定义；不消费 Weil 域结论 |
| C-LEAKAGE-IDENTITY | [PL](../papers/near-zero-clusters.tex)，`eq:KD`、`eq:finite-Fourier`、`eq:leak-diag` | $|\kappa_j|^2=\chi_j$；有限 Fourier 算子是酉变换的压缩，故 $|\kappa_j|\le1$ |
| T4 的绝对漏界 | [PL](../papers/near-zero-clusters.tex)，`prop:hermite-leakage`，取全阶数 n=8，原常数恰为 9841√2；原审核范围另见来源记录 | 仅在 §6 核对绝对漏界不足以确定相对尺度；不充当谱差下界 |
| C-SUM-FINITE | [PL](../papers/near-zero-clusters.tex)，`lem:local-bound`；共同基础证明为 [SRB](../papers/strong-residual.tex) 的 `eq:local-sum-bound` | 原 §7 的后续比较没有收入本补充；这里只列有界性背景，不作为所保留 §§1–6 的前件 |
| 基础有限维 Hilbert 空间代数 | 本文逐步证明 | 正交分解、奇异值、Cauchy–Schwarz、秩一投影角度；不调用未核 prolate 渐近 |

以下段落说明原稿的历史依赖边界；现行 PL 的更完整模式性质不作为本工具新增前件。audit_twenty_five 的 04-ROUTE-C.md 第 235 行中，严格排序、全阶数 Fourier 相位与偶模式原点非消失只被列为经典事实，且明确“不为任何 THM 承重”；91-SOURCES.md §C 的 prolate 文献名单没有给出这三条的已核输入。本次记录不使用它们。因而不假设所有 $b_j\ne0$、$\kappa_j>0$、两矩恰秩二或原核总是一条直线。下面给出全部秩分层，在确为秩二的分层上才讨论唯一单位方向。

## 2. CLAIM：方差尺度、归一化修正与扰动定理

若 $\beta=\|b\|_2>0$，定义
$$
w_j=\frac{|b_j|^2}{\beta^2},\qquad
\mu=\sum_jw_j\kappa_j,\qquad
s^2=\sum_jw_j|\kappa_j-\mu|^2
=\sum_{i<j}w_iw_j|\kappa_i-\kappa_j|^2.
\tag{2}
$$
其中 $i<j$ 按 $0,4,8$ 排列，$s$ 取非负平方根。$s$ 是**加权谱差尺度**，不是 $1-\chi_j$ 的另一个记号。

**定理（本次记录一个归一化子命题）。** 对每个实数 $\lambda>1$ 的原矩阵 (1)，以下结论成立。

**(a) 全部秩分层。** $\beta=0$ 时 $M=0$、$\Pi=I$。$\beta>0,s=0$ 时 $\operatorname{rank}M=1$，令 $a=b/\beta$ 为行向量，则 $\Pi=I-a^*a$。$\beta>0,s>0$ 时 $\operatorname{rank}M=2$；令
$$
W=\frac1\beta
\begin{pmatrix}1&0\\-\mu/s&1/s\end{pmatrix},
\qquad Q=WM=
\begin{pmatrix}a\\z\end{pmatrix},
\quad z_j=\frac{(\kappa_j-\mu)b_j}{\beta s}.
\tag{3}
$$
则 $QQ^*=I_2$，且
$$
\Pi=I-Q^*Q.
\tag{4}
$$
原来可能极差的两行条件数被显式归一化，$Q$ 的两个非零奇异值均为 1。所需的 $1/s$ 被明确保留在误差度量中，不因行变换而消失。

**(b) 原矩残差到精确单位向量的最优度量。** 在秩二分层，对任意 $x\in\mathbb C^3$，
$$
\operatorname{dist}(x,\ker M)^2
=\frac{|\sum_jb_jx_j|^2}{\beta^2}
+\frac{|\sum_j(\kappa_j-\mu)b_jx_j|^2}{\beta^2s^2}
=\|WMx\|^2.
\tag{5}
$$
特别地，若 $\|x\|=1$ 且右端的平方根为 $\rho<1$，则
$$
y=\frac{\Pi x}{\|\Pi x\|}\in\ker M,\quad \|y\|=1,\quad
\|x-y\|^2=2(1-\sqrt{1-\rho^2})\le2\rho^2.
\tag{6}
$$
因此同一原模式空间内 $\Psi_\lambda y$ 是满足两个**精确**矩条件的单位向量，修正误差至多 $\sqrt2\,\rho$。秩一分层中删去 (5) 的第二项即可，秩零时无需修正。

**(c) 实际条件数与无 $b_j$ 除法的单位表示。** 秩二时原矩阵的两个非零奇异值满足
$$
\frac{\beta s}{\sqrt2}\le\sigma_{\min}(M)\le\beta s,
\qquad
\frac1s\le\operatorname{cond}_2(M)\le\frac2s.
\tag{7}
$$
定义列向量
$$
v=\begin{pmatrix}
b_4b_8(\kappa_4-\kappa_8)\\
b_8b_0(\kappa_8-\kappa_0)\\
b_0b_4(\kappa_0-\kappa_4)
\end{pmatrix}.
\quad
Mv=0,\qquad \|v\|=\beta^2s,\qquad
u=\frac{v}{\beta^2s}.
\tag{8}
$$
$u$ 是精确单位核向量，$\Pi=uu^*$。本式容许某个 $b_j=0$。若三个 $b_j$ 均非零，它与原 C.4 式 (13) 的归一化向量仅差整体相位。

**(d) 定量后验投影与单位方向稳定性。** 对秩二的实际 $M$，令 $\widetilde M=M+E$ 是任意复 $2\times3$ 矩阵。若
$$
\varepsilon_*=\|WE\|<1,
\tag{9}
$$
则 $\widetilde M$ 也恰秩二，且其核投影 $\widetilde\Pi$ 满足
$$
\|\widetilde\Pi-\Pi\|\le\varepsilon_*.
\tag{10}
$$
对任意单位 $\widetilde u\in\ker\widetilde M$，存在单位 $u_0\in\ker M$，使
$$
\|\widetilde u-u_0\|\le\sqrt2\,\varepsilon_*.
\tag{11}
$$
这给出单位方向的定量控制，不仅是未归一化系数的上界。

一种直接可用的结构化误差版本如下。若
$$
\widetilde b_j=(1+r_j)b_j,\quad |r_j|\le\epsilon_b,\qquad
\widetilde\kappa_j=\kappa_j+\zeta+e_j,\quad |e_j|\le\delta,
\tag{12}
$$
其中 $\zeta\in\mathbb C$ 为任意公共平移，$\widetilde M$ 由这两组数据按 (1) 构造，则设
$$
\Gamma=
\sqrt{\epsilon_b^2+
\left(\epsilon_b+(1+\epsilon_b)\frac{\delta}{s}\right)^2}.
\tag{13}
$$
只要 $\Gamma<1$，结论 (10)–(11) 中的 $\varepsilon_*$ 可换成 $\Gamma$。此时无需分别除以任一 $b_j$。原零点恰为零时，(12) 要求相应近似也保留零；不符合这项结构的误差须使用一般版本 (9)。

因此点值的**分量相对误差**以 $O(\epsilon_b)$ 进入；本征值的非公共绝对误差须按 $\delta/s$ 衡量。公共平移完全不影响核。

**(e) 误差尺度不可普遍省去。** 对每个秩二的实际 $M$，存在另一个秩二矩阵 $M^\sharp$，第一行与 $M$ 相同，满足
$$
\|M^\sharp-M\|=\sqrt2\,\beta s,
\qquad \|\Pi_{\ker M^\sharp}-\Pi\|=1.
\tag{14}
$$
该断言只说明任意矩阵数据误差下的精度障碍；$M^\sharp$ 不被声称来自任何真实 prolate 参数，不是原 T2 命题的反例。

## 3. 秩分层、方差恒等式与单位化

先证明 (2)。因 $\sum w_j=1$，
$$
\sum_jw_j|\kappa_j-\mu|^2
=\sum_jw_j|\kappa_j|^2-|\mu|^2
=\frac12\sum_{i,j}w_iw_j|\kappa_i-\kappa_j|^2.
\tag{15}
$$
对称合并 $i,j$ 即为 (2)。这个推导允许复本征值，故不隐含相位定理。

$\beta=0$ 时所有 $b_j=0$，两行都为零。若 $\beta>0$ 而 $s=0$，每个非零权重处 $\kappa_j=\mu$，故第二行恰为第一行的 $\mu$ 倍，秩为一。这里允许零权重，未把 $b_j=0$ 的情形遗漏。

若 $s>0$，(2) 和 $\sum w_j(\kappa_j-\mu)=0$ 给 $\|a\|=\|z\|=1$、$az^*=0$。故 $QQ^*=I_2$，$Q$ 行满秩，$W$ 可逆，$\ker Q=\ker M$。$Q^*Q$ 是到这两条行向量的共轭转置所张空间的正交投影，(4) 随之成立。

对任意 $x$，$x-\Pi x=Q^*Qx$，且 $Q^*$ 是从 $\mathbb C^2$ 到 $\mathbb C^3$ 的等距映射。因此 $\|x-\Pi x\|=\|Qx\|$，这正是到核的距离；代入 (3) 得到 (5)。

若 $\|x\|=1,\rho<1$，正交分解给 $\|\Pi x\|=\sqrt{1-\rho^2}>0$。归一化后 $\langle x,y\rangle=\sqrt{1-\rho^2}$ 为实非负数，所以 $\|x-y\|^2=2-2\sqrt{1-\rho^2}\le2\rho^2$，得到 (6)。由于 $\Psi_\lambda$ 等距，同一误差精确传到原函数的 $L^2$ 范数。这一步已包含归一化损失。

对于 (7)，分解为
$$
M=\beta\begin{pmatrix}1&0\\\mu&s\end{pmatrix}Q,
\quad
\frac{MM^*}{\beta^2}
=\begin{pmatrix}1&\overline\mu\\
\mu&|\mu|^2+s^2\end{pmatrix}.
\tag{16}
$$
右侧行列式为 $s^2$，迹为 $1+\sum_jw_j|\kappa_j|^2\le2$。最大本征值至少为 1，故 $\beta\le\sigma_{\max}(M)\le\sqrt2\beta$，并且 $\sigma_{\min}(M)\sigma_{\max}(M)=\beta^2s$。因此得到 (7)，没有用任何谱差下界。

(8) 的两行分别由差分相消和成对乘积相消得到。其范数平方为
$$
\|v\|^2=\sum_{i<j}|b_i|^2|b_j|^2|\kappa_i-\kappa_j|^2
=\beta^4s^2.
\tag{17}
$$
当 $s>0$ 时 $v\ne0$，又核是一维，所以 $u$ 张成精确核。如果三个 $b_j$ 非零，则 $v$ 等于原差分系数向量乘以 $b_0b_4b_8$；单位化后只保留这一非零复数的相位。本证明没有仅凭 $v\to0$ 推断其单位方向的极限。

**相位与行坐标不变性。** 若模式更换为 $\psi'_j=d_j\psi_j$，$|d_j|=1$，记 $D=\operatorname{diag}(d_j)$，则 $\Psi'=\Psi D$、$M'=MD$、$\Pi'=D^*\Pi D$，故原函数空间投影 $\Psi\Pi\Psi^*$ 不变。若将全部 $\kappa_j$ 换为 $\alpha\kappa_j+\zeta$，$\alpha\ne0$，新矩阵是左乘可逆矩阵后的 $M$，核同样不变。这些等式解释了何谓坐标无关控制；它们不等于任意非公共误差都无害。

## 4. 定量扰动界：把小差值计入误差预算

设 (9) 成立，记 $F=WE$。有 $W\widetilde M=Q+F$。对任意 $h\in\mathbb C^2$，
$$
\|(Q+F)^*h\|
\ge\|Q^*h\|-\|F^*h\|
\ge(1-\varepsilon_*)\|h\|.
\tag{18}
$$
所以 $\widetilde M$ 行满秩，两个核都是一维。任取单位 $\widetilde u\in\ker\widetilde M$，则
$$
Q\widetilde u=-F\widetilde u,\qquad
\|(I-\Pi)\widetilde u\|=\|Q\widetilde u\|
\le\varepsilon_*.
\tag{19}
$$
两条一维子空间的投影距离等于右侧的夹角正弦。为不省略这一步，取单位 $u$ 张成 $\ker M$ 并调相位使 $\langle u,\widetilde u\rangle=c\in[0,1]$。若 $c<1$，写 $\widetilde u=cu+\sqrt{1-c^2}\,h$，其中 $h\perp u$、$\|h\|=1$。在 $\operatorname{span}\{u,h\}$ 上两个投影之差的矩阵为
$$
\begin{pmatrix}
c^2-1&c\sqrt{1-c^2}\\
c\sqrt{1-c^2}&1-c^2
\end{pmatrix},
$$
其本征值为 $\pm\sqrt{1-c^2}$；正交补上为零。$c=1$ 时结论直接成立。于是 $\|\widetilde\Pi-\Pi\|=\sqrt{1-c^2}=\|(I-\Pi)\widetilde u\|$，由 (19) 得到 (10)。同样 $\|\widetilde u-u\|^2=2(1-c)\le2(1-c^2)$，得到 (11)。

现验证 (13) 的常数。把近似矩阵的第二行减去 $\zeta$ 倍第一行，记所得矩阵为 $\widetilde M^{\,0}$；该可逆行变换保持其核。令 $E^0=\widetilde M^{\,0}-M$，则
$$
E^0_{0,j}=r_jb_j,\qquad
E^0_{1,j}-\mu E^0_{0,j}
=(\kappa_j-\mu)r_jb_j+e_j(1+r_j)b_j.
\tag{20}
$$
由 (2) 与三角不等式，$WE^0$ 第一行范数至多 $\epsilon_b$，第二行范数至多
$$
\frac{\epsilon_b\beta s+(1+\epsilon_b)\delta\beta}{\beta s}
=\epsilon_b+(1+\epsilon_b)\frac\delta s.
$$
矩阵算子范数不超过两行范数平方和的平方根，故 $\|WE^0\|\le\Gamma$。应用已证一般版本即得结构化误差结论。

这里没有出现 $\epsilon_b/s$：分量相对点值误差也乘上真实的 $\kappa_j-\mu$，其加权范数正好是 $\beta s$。若先对第二行误差作粗估而丢掉这项中心化结构，会制造不必要的放大。与此相反，$\delta/s$ 是真实的谱差相对精度要求，不能用 T4 的绝对误差量替换。

## 5. 尺度锐性与实际可用的归一化证据

取 (3) 中的正交单位行 $a,z$，再取单位行 $k$ 与二者正交。在秩二情形，原核由列 $k^*$ 张成。定义
$$
M^\sharp=\beta
\begin{pmatrix}a\\ \mu a+s k\end{pmatrix}.
\tag{21}
$$
其核由 $z^*$ 张成，故两核正交，投影距离为 1。两矩阵只有第二行相差 $\beta s(k-z)$，范数为 $\sqrt2\,\beta s$，得到 (14)。结合 (7)，扰动至多为 $2\sigma_{\min}(M)$ 就可以发生这种变化。因此不可能给所有两行误差一个完全不含小奇异值尺度的统一稳定界。

这不是原 prolate 曲线内的扰动构造；本次记录没有证明实际参数变化会使核剧烈旋转。它精确否定的是“只要原矩阵的绝对误差很小，单位核方向就自动很准”的一般数据推论。

本次记录得到的可用成果可按两种方式消费：

- 对一个候选单位组合，直接以原数据计算 (5) 的两个**已缩放**残差；$\rho<1$ 时 (6) 给真正精确的单位组合及误差。
- 对已经有严格误差界的模式数据，用 (9)，或在分量相对误差适用时用 (13)，给出核方向的误差界。实际认证须有 $\beta,s$ 所需的严格界，且 $\delta/s$ 足够小；本次记录不声称已给出这些数据对大参数的统一认证。

这两项都是有常数的定量结论，而非仅写 $\Pi=I-Q^*Q$。同时，尚缺的参数输入被显式留在误差预算里，没有用一个含未知小分母的形式等式宣称 T2 已完成。

## 6. T4 的绝对漏率为何不提供所缺的相对输入

T4 已证：对所有实数 $\lambda\ge2$，令 $d_\lambda=9841\sqrt2\,e^{-\pi\lambda^2}<1/2$、$q_\lambda=4d_\lambda/(1-d_\lambda)$，则原三模式满足 $0\le1-|\kappa_j|^2\le q_\lambda$。这没有给出 (2) 的 $s$ 下界，也没有确定三个差值的比率。尤其不能从模平方接近 1 单独推出三者具有相同 Fourier 相位。

甚至**额外假设**三个标量均正、严格递减、点值均非零，单凭这些绝对上界仍推不出唯一单位方向或可用的相对精度。以下精确代数例子说明输入不足；它们不是原 prolate 模式，也不反证原问题。

令 $t=d_\lambda/100\in(0,1/200)$、$b=(1,1,1)$，考虑
$$
\begin{aligned}
\kappa^{A}&=(1-t,\ 1-2t,\ 1-3t),\\
\kappa^{B}&=(1-t,\ 1-2t,\ 1-4t),\\
\kappa^{C}&=(1-t,\ 1-t-t^2,\ 1-t-2t^2).
\end{aligned}
\tag{22}
$$
三组均正、严格递减并趋于 $(1,1,1)$。每组最大缺陷不超过 $8t=0.08d_\lambda<q_\lambda$：A/B 由 $1-(1-at)^2\le2at$、$a\le4$；C 由 $t+2t^2<2t$ 得到更小的上界。故它们满足 T4 所用的同一绝对集中界。

A、B 的单位核方向分别恒为
$$
u_A=\frac{(1,-2,1)^T}{\sqrt6},\qquad
u_B=\frac{(2,-3,1)^T}{\sqrt{14}},
\quad \|\Pi_A-\Pi_B\|=\frac1{\sqrt{28}}>0.
\tag{23}
$$
最后一式由 $\langle u_A,u_B\rangle=9/\sqrt{84}$ 与 §4 投影公式得到。两组 $\kappa$ 的绝对差仅为 $t$，趋零并具有任意幂次衰减，单位方向的差却不趋零。并且
$$
s_A=\sqrt{\frac23}\,t,\qquad
s_C=\sqrt{\frac23}\,t^2.
\tag{24}
$$
因此即使 A 与 C 的单位方向相同，满足同一绝对上界的数据仍可具有相差一个指数尺度的归一化精度需求。本次记录只用这些例子界定“哪些数据不能推出结论”，没有据此宣称实际 $s_\lambda$ 按任一例子衰减。
