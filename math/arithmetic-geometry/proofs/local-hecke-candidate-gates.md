# 局部 Hecke 候选的作用、端点与 Jacobi 缺陷

外部文献核验沿用[原提取包的审查范围](../../sources/audits/semilocal-extracts/accepted-content.md)；本次整理未新增外部原文复核，适用更正已写入正文。

固定模型上的完整 H1–H11 证明与 H12 应用边界如下。它们不构造真实算术 Hecke 比较；数学性质与原审查范围分开保存。

**DEP / 去重。** `A-WEILREP-ONLY-POLY-G THM`、`A-WEILREP-NO-PADIC-LIE THM` 的普通 Lie 表示否证只复用，不再转写。`CCM24-P4.5 THM`、`CCM24-T4.6 THM` 的局部 Sonin 与 Hilbertian 背景只作依赖。球核稿 K2（[证明与范围](local-overlap-and-precision.md#k2)） 已证明球 GNS；本稿新增 shell 方向对照及候选检验，不能将两种基混写。Sonin 域稿（[证明与范围](../../spectral-results/realizations/sonin-boundary-and-metric.md)）处理的是半局部 prolate 实现；本稿有限位的一维 Sonin 线不代替该最大域问题。

## HYP：空间、方向与符号

固定素数 $p$，$r=p^{-1/2}$，加性特征 $\psi_p(x)=\exp(2\pi i\{x\}_p)$ 的 conductor 为 $\mathbb Z_p$，Haar 质量 $\operatorname{vol}(\mathbb Z_p)=1$。内积共轭第一变量。正号 Fourier 为 $\mathcal F f(y)=\int f(x)\psi_p(xy)\,dx$。取径向空间 $\mathcal H_{\rm rad}\subset L^2(\mathbb Q_p)$，以及

$$
\epsilon_n=\mathbf1_{\{|x|_p=p^n\}},\quad
\phi_n=\frac{\epsilon_n}{\sqrt{(1-r^2)p^n}},\quad
U\phi_n=\phi_{n+1},\quad Uf(x)=p^{-1/2}f(px).
$$

$\{\phi_n\}_{n\in\mathbb Z}$ 是正交基。为避开球模型和自伴生成元同名，球 dilation 记作 $D^{\rm ball}f(x)=p^{1/2}f(p^{-1}x)$，因此 **$U=(D^{\rm ball})^{-1}$**；球向量 $b_n=p^{n/2}\mathbf1_{p^n\mathbb Z_p}$ 满足 $D^{\rm ball}b_n=b_{n+1}$，却不构成正交 shell 基。

记

$$
\sigma=\epsilon_0-p^{-1}\epsilon_1
=\sqrt{1-r^2}(\phi_0-r\phi_1),\quad
e=\frac{\phi_0-r\phi_1}{\sqrt{1+r^2}},\quad P=|e\rangle\langle e|,
$$

其中 $|u\rangle\langle v|$ 作用为 $x\mapsto u\langle v,x\rangle$。另记 $A=(I-rU)^{-1}$、$Q=(I-rU)^*(I-rU)$。Euler 包的自伴 Mellin 对象记作 $M$；缺陷对角算子记作 $\mathfrak D$，与二者均分开。

<a id="h1"></a>

## H1 — CLAIM：完整 Borel Euler 包与两种真空（THM）

**HYP。** $M=M^*$，$U=e^{i(\log p)M}$；$\Omega\in\mathcal H$。候选 $T$ 不在本段的 HYP 中。选了 $U$ 不等于选定了 $M$ 的唯一对数。

**DEP / SOURCE。** SJW J:74–164、190–241；球 Poisson 身份复用 K1–K2。

**PROOF。** 因 $r<1$，$A=\sum_{k\ge0}r^kU^k$ 范数收敛。谱演算给出，对每个有界 Borel 函数 $h$，

$$
\langle A\Omega,h(M)A\Omega\rangle
=\int h(s)\frac{d\mu_\Omega(s)}{|1-rp^{is}|^2}
=\int h(s)|L_p(1/2-is)|^2\,d\mu_\Omega(s).
$$

这包括指标函数，因而是完整测度身份，不是有限矩拟合。显式最小周期模型取 $I=[0,2\pi/\log p)$、概率测度 $(\log p)/(2\pi)\,ds$，$\phi_n\mapsto p^{ins}$，$M=M_s$、$\Omega=\phi_0\mapsto1$；所有对象在这个模型均有界。它只是一个可选的局部模型。

在 shell 空间中直接展开球指标得

$$
\Omega^K=\mathbf1_{\mathbb Z_p}
=\sqrt{1-r^2}\sum_{m\ge0}r^m\phi_{-m}
=\sqrt{1-r^2}(I-rU^{-1})^{-1}\phi_0.
$$

故其 $U$-谱状态已是规范 Poisson 状态；$\phi_0$ 才是未加权周期真空。又 $A(\phi_0-r\phi_1)=\phi_0$，这个映射不是酉变换。

**CHECK / OPEN。** 对 lifted shift $\widetilde U=\alpha U$、$|\alpha|=1$，须写 $A=(I-r\overline\alpha\widetilde U)^{-1}$。不能再对 $\Omega^K$ 重复施加同一个 Euler 权；也不能把 H1 的 $M$ 换成 $T$，再因 Sonin 对 $T$ 的谱测度是点质量而否定 H4。实际半局部的实轴 scaling 及循环向量比较仍需各自的酉桥。

<a id="h2"></a>

## H2 — CLAIM：Fourier 约束与强 Sonin 域条件（THM）

**HYP。** 径向空间上 $\mathcal F$ 采用上述自对偶规范；$T=T^*$，$e\in\operatorname{Dom}T$。H3 共轭式在自伴域上有意义：$\mathcal F T\mathcal F^{-1}=\varepsilon T+\tau I$，$\varepsilon\in\{1,-1\}$、$\tau\in\mathbb R$。

**DEP / SOURCE。** SJW J:169–188、74–164；局部 Sonin 背景 `CCM24-P4.5 THM`。

**PROOF。** 设 $B_n=\mathbf1_{p^{-n}\mathbb Z_p}$；自对偶 Haar 给 $\mathcal F B_n=p^n B_{-n}$。利用 $\epsilon_n=B_n-B_{n-1}$ 得 $\mathcal F\sigma=\sigma$。径向函数为偶函数，故 $\mathcal F^2=I$。共轭两次推出 $(1+\varepsilon)\tau=0$。

强 Sonin 条件 $P\operatorname{Dom}T\subset\operatorname{Dom}T$ 且 $TP=PT$ 等价于 $Te=te$、$t\in\mathbb R$。正向由一维像得到；反向中，$Px=\langle e,x\rangle e$ 属域，自伴性给 $\langle e,Tx\rangle=\langle Te,x\rangle=t\langle e,x\rangle$，所以 $TPx=PTx$。域分解亦使 $e^\perp$ 约化。再将 H3 作用于 $e$ 得 $(1-\varepsilon)t=\tau$。于是 commuting 分支必有 $\tau=0$；纯 anti-commuting 分支 $\tau=0$ 必有 $t=0$。

**CHECK / OPEN。** $\omega(\widetilde w)=\gamma_\psi\mathcal F$ 的标量相位在共轭中抵消，却仍影响线性 Weyl 特征值和 genuine type。无界候选只给核心上的形式对易，不足以取得上述域结论。

<a id="h3"></a>

## H3 — CLAIM：标量 Laurent 与 shift 交换子的精确否证（THM）

**HYP。** $U$ 是单重双边 shift，可带单位标量相位。第一类 $T=\sum_{k=-R}^R c_kU^k$，Sonin 向量为 $a\phi_j+b\phi_{j+1}$、$ab\ne0$。第二类为有界 $T$ 与 $U$ 对易，或自伴 $T$ 与 $U$ 强对易且 $\phi_0-r\phi_1\in\operatorname{Dom}T$。

**DEP / SOURCE。** SJW J:243–323；普通 Lie no-go 不在本证明内重写。

**PROOF：有限 Laurent。** 若存在正 $k$ 系数，取最大的 $k$；$T(a\phi_j+b\phi_{j+1})$ 在 $j+1+k$ 的系数仅由 $bc_k$ 与非零相位产生，不能落在原两层。故全部正项为零。对最小负 $k$，最左端仅有 $ac_k$，同样矛盾。只余 $T=c_0I$；此论证无需先假定自伴。

**PROOF：完整交换子。** 沿整数轴递归选单位相位可将 weighted shift 酉规约为 $M_z$ 于 $L^2(\mathbb T,dm)$。它的单重交换子为乘子 $M_f$；自伴强交换者对应实可测乘子及其最大域。向量 $\phi_0-r\phi_1$ 对应 $1-r\xi z$、$|\xi|=1$，处处非零。因此 $(f-t)(1-r\xi z)=0$ 几乎处处迫使 $f=t$，即 $T=tI$。

特别地 $Q=(1+r^2)I-r(U+U^*)$ 的 Sonin 像漏到 $-1,2$ 两层。其逆核与作用为

$$
(Q^{-1})_{mn}=\frac{r^{|m-n|}}{1-r^2},\qquad
Q^{-1}(\phi_0-r\phi_1)=\sum_{m\le0}r^{-m}\phi_m.
$$

几何级数直接核验这两式；截去 $|m-n|>R$ 后每行绝对尾为 $2r^{R+1}/((1-r^2)(1-r))$。所以有良好无限带核界也不能补救 Sonin 泄漏。

**CHECK / VALUE。** 被否定的是单重双边 shift 的标量平移不变类，以及所述强交换子；没有否定所有有限带算子、矩阵 type、非平移 shell 算子或 correspondence。形式 $[T,U]=0$ 在某个核心上不能替代强对易。

<a id="h4"></a>

## H4 — CLAIM：矩阵 Laurent 的全部端点与自伴方程（THM）

**HYP。** $\mathcal H=\ell^2(\mathbb Z)\otimes V$，$\dim V<\infty$；$U$ 为标量 shift，$T=\sum_{k=-R}^RU^k\otimes C_k$，$\Sigma=\delta_0\otimes v_0+\delta_1\otimes v_1\ne0$；带外 $C_j=0$。

**DEP / SOURCE。** SJW J:324–407。

**PROOF。** 逐坐标展开给出充要式

$$
C_jv_0+C_{j-1}v_1=t(\delta_{j0}v_0+\delta_{j1}v_1)
\quad(-R\le j\le R+1).
$$

其外端是 $C_Rv_1=0$、$C_{-R}v_0=0$（$R\ge1$）；不能只验中间两式。比较 $T$ 与 $T^*$ 的各 shift 系数，得到自伴的充要式 $C_{-k}=C_k^*$；因而还须 $C_R^*v_0=0$。写作 $\Sigma=(\delta_0-r\delta_1)\otimes v$ 时，$C_kv=0$ 对所有 $k\ne0$、$C_0v=tv$。这可由 H3 的同一端点递推得到，或逐 $j$ 解上式。

它不强迫 $T$ 在全部内部通道为标量。取 $V=\mathbb C^2$，$C_{\pm1}=P_{e_2}$、$C_0=tP_{e_1}+bP_{e_2}$，$t,b\in\mathbb R$；$\Sigma=(\delta_0-r\delta_1)\otimes e_1$ 是特征向量，但第二通道仍有非零三对角作用。

若另已构造 Fourier type 作用，满足

$$
F(U\otimes I)F^{-1}=\chi U^{-1}\otimes I,\qquad
F(I\otimes C)F^{-1}=I\otimes\theta(C),
$$

则 H3 的全部系数式恰为 $\chi^{-j}\theta(C_{-j})=\varepsilon C_j+\tau\delta_{j0}I$，由每项共轭和系数唯一性得到。

**CHECK / OPEN。** 上述例子只是解耦通道反例，不是 genuine B2。矩阵 transport 或实际无限带 Fourier 未给出时，不能先假定 $\theta=\mathrm{id}$ 或常系数结构；最后一组式子须继承它显示的额外 HYP。

<a id="h5"></a>

## H5 — CLAIM：非平移 Jacobi 的 Sonin 接口（THM-COND）

**HYP。** 在 $c_{00}(\mathbb Z)$ 上

$$
T\phi_n=\alpha_n\phi_{n+1}+\beta_n\phi_n+
\overline{\alpha_{n-1}}\phi_{n-1},\qquad\beta_n\in\mathbb R.
$$

无界系数时另假设存在包含此前算子的指定自伴实现；有界系数时无需此额外前件。

**DEP / SOURCE。** SJW J:627–658。

**PROOF。** 比较 $T(\phi_0-r\phi_1)=t(\phi_0-r\phi_1)$ 的 $-1,0,1,2$ 坐标，充要条件为

$$
\overline{\alpha_{-1}}=0,\quad\alpha_1=0,\quad
\beta_0-r\overline{\alpha_0}=t,\quad
\alpha_0-r\beta_1=-rt.
$$

有界系数的带算子有界对称，故在全空间自伴；无界情形在所假设实现中 $e\in c_{00}$，H2 的证明给完整域约化。非空解族由实 $c,t$ 及 $\alpha_0=c$、$\beta_0=t+rc$、$\beta_1=t+c/r$、$\alpha_{-1}=\alpha_1=0$ 给出，其余系数可另选有界值。

**CHECK / OPEN。** 三对角带宽无条件明确；无界情形的自伴实现不能由四个系数式推出。H3 在实际 shell Fourier 下仍是全局矩阵问题，genuine 来源与缺陷也未解决。$P_{\phi_2}$ 是保持 Sonin 的带宽零非平移算子，足以说明不能扩大 H3 的 Laurent no-go。

<a id="h6"></a>

## H6 — CLAIM：genuine 中心门；附加紧开条件下的卷积模型（THM / THM-COND）

**HYP。** $G=\operatorname{Mp}_2(\mathbb Q_p)$，紧子群 $\widetilde K$ 含覆盖核非平凡元 $z$；type $\rho$ 为有限维酉表示，$\rho(z)=-I$。

**DEP / SOURCE。** SJW J:409–445。

**PROOF。** 一个函数若同时普通 $\widetilde K$ 双不变及 genuine 反变，则 $f(zg)=f(g)=-f(g)$，所以恒零。因此完整逆像上的朴素标量双不变不能承载非零 genuine 元。

**卷积分支的附加前件。** 以下离散 Hilbert 模型另要求 $\widetilde K$ 为紧开子群、$\rho$ 为光滑的有限维酉 type，$f$ 为局部常值且紧支撑的矩阵核，满足下述等变式；Haar 测度与伴随采用下述同一规范。这些条件来自 [C10](../../sources/audits/semilocal-extracts/corrections.md#c10)。只有紧性不保证商离散或有限行列和界。

在这些前件下采用左等变紧诱导 $\mathcal X_\rho=\{\xi:\xi(kg)=\rho(k)\xi(g),\ \operatorname{supp}\xi\bmod\widetilde K\text{ 紧}\}$，右平移为群作用。相应矩阵核约定为 $f(k_1gk_2)=\rho(k_1)f(g)\rho(k_2)$，作用

$$
(T_f\xi)(g)=\int_G f(gh^{-1})\xi(h)\,dh.
$$

右端在 $h\mapsto kh$ 时的 $\rho(k)^{-1}\rho(k)$ 抵消，输出保留左等变；右平移换元证明 intertwining。取 $G$ 的双侧 Haar、$\operatorname{vol}(\widetilde K)=1$，紧开性使左陪集空间离散；紧支撑只遇到有限个双陪集，每个双陪集又由有限个左、右陪集组成。有限维 type 的酉性使矩阵范数在这些轨道上不变，因而左陪集 Hilbert 模型中的核具有统一有限行列和界，由 Schur 判据得有界。其核伴随为 $f^*(g)=f(g^{-1})^*$；矩阵伴随与反演使乘法次序反转，仍保留同一等变式。$f=f^*$ 遂给有界自伴元。

**CHECK / OPEN。** 一般表示上的矩阵核作用须经明确的紧诱导函子或 type corner，不能直接把矩阵核当作标量 $\pi(f)$。更改左/右或逆字符约定须同时更改积分作用。无界 number direction 还需 affiliated multiplier、核心及自伴域；有限支撑核的 $*$ 式不证明它们。

<a id="h7"></a>

## H7 — CLAIM：奇素数球 corner 的否证与稳定子入口（THM-COND）

**HYP。** $p$ 为奇素数；固定 split $K=\operatorname{SL}_2(\mathbb Z_p)$ 的 Weil 模型，$\mathbf1_{\mathbb Z_p}$ 为球向量、split Weyl 在本规范作用为 $\mathcal F$。unipotent 作用为 $\psi_p(bx^2/2)$，单位 diagonal 保持径向指标。这些 lift 条件不可省略。

**DEP / SOURCE。** SJW J:447–534；奇素数分裂的外部背景见 [Loke–Savin v1 §1–§2](https://arxiv.org/pdf/0902.1264v1)。本段的算子计算直接显示如下。

**PROOF。** $n(b)$ 对所有 $b\in\mathbb Z_p$ 的不变性迫使 $x^2/2\in\mathbb Z_p$，即支撑在 $\mathbb Z_p$。Weyl 不变性同样迫使 Fourier 支撑在 $\mathbb Z_p$；自对偶性遂使函数对 $\mathbb Z_p$ 平移不变。因此 $\mathcal H^K=\mathbb C\Omega^K$。球 corner 为 $cP_K$。因 $\langle\Omega^K,\sigma\rangle=1-p^{-1}\ne0$ 而二者不共线，$cP_K\sigma\in\mathbb C\sigma$ 迫使 $c=0$；单位化 corner 的 Sonin 条件只留下 $aI$。

在 shell 基中 $\langle\phi_m,P_K\phi_n\rangle=(1-r^2)r^{-m-n}\mathbf1_{m,n\le0}$，每行绝对和至多 $1+r$；它在该基无限带，在含球线的 type 分解中带宽零。这两个说法没有矛盾。

标准 Iwahori 含 $n(1)$。$\sigma$ 的 shell 0 相位是 1，shell 1 在 $x=p^{-1}$ 处相位非 1，故 $\sigma$ 不为 Iwahori 固定向量；标量 Iwahori corner 的非零 Sonin 特征值不可能，零特征值和矩阵 type 未排除。Weyl 将 Iwahori 送至 opposite Iwahori，不能假定单 corner 闭合。

另定义 $J_\sigma=\{k\in K:\omega(s(k))\sigma=\sigma\}$。smoothness 使其开，酉性使其闭于紧 $K$，故开紧。由上述规范及 H2，它含单位 diagonal、Weyl、$n(p^2\mathbb Z_p)$ 及其 Weyl 共轭：在最大 shell 1 上 $p^2bx^2/2\in\mathbb Z_p$。在其完整逆像指定 genuine 字符 $\chi(zs(k))=z$，Sonin 属于该通道；其固定线空间上的 corner 与 Weyl commuting。

**CHECK / OPEN。** 没有证明 $K(p^2)\subset J_\sigma$，不将它径称为该 congruence subgroup。这里仅排除指定 Weil 模型的标量球 corner；稳定子通道的实际双陪集表、自伴元、带宽、Sonin 特征方程及缺陷仍待构造。

<a id="h8"></a>

## H8 — CLAIM：二进位 unipotent 的 Sonin 泄漏（THM）

**HYP。** $p=2$、$b\in\mathbb Z_2$，使用 $\psi_2(bx^2/2)$ 的 Schrödinger lift。改成 splitting section 时只允许整项乘 $\beta(b)\in\{\pm1\}$。

**DEP / SOURCE。** SJW J:536–625。群的外部 type 资料仅按 [Loke–Savin v1](https://arxiv.org/pdf/0902.1264v1) §2–§5、Theorem 6、Corollary 10、Proposition 12 登记；不作为下面相位计算的替代证明。

**PROOF。** 奇数单位的平方模 8 为 1。若 $b\ne0$，写 $b=2^\nu u$、$u$ 奇、$\nu\ge0$；两个 shell 的相位为

| $\nu$ | shell 0 | shell 1 |
|---|---|---|
| 0 | $-1$ | $\zeta_8^u$ |
| 1 | $1$ | $i^u$ |
| 2 | $1$ | $-1$ |
| $\ge3$ | $1$ | $1$ |

在 shell 1 写 $x=v/2$，$x^2/2=v^2/8$；在 shell 0 写 $x=v$，即可逐列取得。在 $b=0$ 时两相位均为 $1$。两系数都非零，故两相位相等当且仅当 $b\in8\mathbb Z_2$（含 $b=0$）。特别地 $n(1)\sigma_2=-\epsilon_0-(\zeta_8/2)\epsilon_1\notin\mathbb C\sigma_2$；整体 splitting 符号不能改掉非共线性。参数限制已按 [C12](../../sources/audits/semilocal-extracts/corrections.md#c12) 写入；不将这张表应用于 $b\notin\mathbb Z_2$。

外部已回读的对象是完整 $K$ 上的非分裂、较小 $K_1(4)$、$K_0=MK_1(4)$ 及固定 genuine 中心字符 $\gamma$ 的 $\mathscr H(\gamma)$。其两个 type 维数为 2、4，pseudospherical 的是二维者；抽象关系为 $(T_w-2)(T_w+1)=0$、$U_1^2=1$。原文证明的是复代数同构，不能据此自动声称本稿 Haar 和生成元下的 $*$ 同构。

**CHECK / OPEN。** 外部 type 的存在不证明 Sonin H5。$\gamma$ 中心字符不等于 Weil index $\gamma_\psi$；若另固定 $\omega(\widetilde w)=\zeta_8\mathcal F_2$，则径向上平方为 $iI$，它不是自伴，虽然共轭式中的相位抵消。Gelbart 书的命题号只记引用差异，不声称已直接回查原书。

<a id="h9"></a>

## H9 — CLAIM：有限秩 pinching 的完整正面原型（THM）

**HYP。** 采用 H1–H2 的 $Q,P$，$t\in\mathbb R$，$a=\langle e,Qe\rangle$、$y=(I-P)Qe$。定义

$$
T^{\rm pin}_{p,t}=Q-|y\rangle\langle e|-|e\rangle\langle y|+(t-a)P.
$$

**DEP / SOURCE。** SJW J:715–814，`p07:thm:pinching`。

**PROOF：域及正性。** $Qe=ae+y$、$y\perp e$ 给出精确块式

$$
T^{\rm pin}_{p,t}=tP+(I-P)Q(I-P).
$$

所以 $T$ 全域有界自伴，$Te=te$ 且 $P$ 约化。酉性和三角不等式给 $\|(I-rU)x\|\ge(1-r)\|x\|$，即 $Q\ge(1-r)^2I$；故 $t\ge0$ 时 $T\ge0$，$t>0$ 时 $T\ge\min\{t,(1-r)^2\}I$。有限支撑向量是 $T$ 的不变核心。

**PROOF：秩及带宽。** 直接计算

$$
a=\frac{1+4r^2+r^4}{1+r^2},\quad
y=\frac1{\sqrt{1+r^2}}
\left(-r\phi_{-1}-\frac{r^2(1-r^2)}{1+r^2}\phi_0
-\frac{r(1-r^2)}{1+r^2}\phi_1+r^2\phi_2\right).
$$

$y\ne0$。修正在正交基 $e,y/\|y\|$ 上的矩阵为 $\bigl(\begin{smallmatrix}t-a&-\|y\|\\-\|y\|&0\end{smallmatrix}\bigr)$，行列式 $-\|y\|^2\ne0$，所以秩恰为 2。修正仅涉及 $-1,0,1,2$，因 $e$ 仅在 0,1，两点间最大距离为 2；全 $T$ 的带宽至多 2，它仍作用于整个双边空间。

**PROOF：Fourier。** 直接换元得 $\mathcal F U\mathcal F^{-1}=U^{-1}$，于是 $Q$ 与 $\mathcal F$ 对易。H2 给 $\mathcal F e=e$，因而 $P$、$y$ 和块压缩均 Fourier 不变，$[T,\mathcal F]=[T,\omega(\widetilde w)]=0$。Sonin 对 $T$ 的谱测度为 $\delta_t$；H1 的独立 $M,\Omega,A,Q$ 未改变，故完整 H4 继续成立。

**CHECK / OPEN。** $p=2$ 时 $a=13/6$；四层支撑只属于修正，不能称整个 $T$ 为四维算子。上述是真正的解析原型证明，未证明其属于 genuine type-Hecke、由 cocycle/根边界唯一导出或满足 H11 的缺陷方程。$t$ 的算术选择仍开放。

<a id="h10"></a>

## H10 — CLAIM：Euler 相似变换与酉基之间的障碍（THM）

**HYP。** $A=(I-rU)^{-1}$，$T_0$ 有界自伴，$T=A^{-1}T_0A$。仅在本段有界情形判定伴随。

**DEP / SOURCE。** SJW J:660–675、874–902；半局部 Hilbertian 背景复用 `CCM24-T4.6 THM`。

**PROOF。** 比较 $A^{-1}T_0A$ 与 $A^*T_0(A^{-1})^*$，左右乘 $A,A^*$，得到 $T=T^*$ 当且仅当 $T_0AA^*=AA^*T_0$。$A$ 是 $U$ 的正常函数，$AA^*=Q^{-1}$；可逆性给这等价于 $[T_0,Q]=0$。因此非酉相似变换并不保自伴，须明确 metric 相容门。无界 $T_0$ 还需搬运域，不能只搬运这个有界代数等式。

又直接用两层系数计算 $\langle U^ne,U^{n+1}e\rangle=-r/(1+r^2)\ne0$，故 $\{U^ne\}$ 不是正交 type 基。半局部 $\eta_S$ 为有界可逆 Hilbertian 同构，也不自动是原内积下酉算子；这与第二阶段度量投影一致。

**CHECK / VALUE。** shell 正交基、带内部多重度的 genuine type 基、由自伴循环对及正首项规范内生的 Gram–Schmidt Jacobi 基是三种资料。有限词长在一个资料中不能直接变成另一个资料中的 Jacobi 带宽。

<a id="h11"></a>

## H11 — CLAIM：完整 Jacobi 缺陷方程及标量必要条件（THM-COND）

**HYP。** 规范基 $g_n$、$n\ge0$，$Jg_n=a_{n-1}g_{n-1}+a_ng_{n+1}$、$Ng_n=ng_n$、$a_{-1}=0$；全部双交换子在一个已指定共同不变稠密核心上定义。候选已经由证明了的酉桥送入此基。采用 q-series 缺陷 $\delta_n=-i d_n=-2n-1/2+a_n^2-a_{n-1}^2$，$\mathfrak D=\operatorname{diag}(d_n)$。

**DEP / SOURCE。** SJW J:817–872、chapter `14_15_global_construction_comparison.tex`:636–686；q 缺陷规范和形式系数复用渐近稿 A4–A5（[证明与范围](../../spectral-results/realizations/jacobi-asymptotic-gates.md#a4)），不重复它们的证明。

**PROOF。** 定义 $E_+(X)=I/4+X+[J,X]/(2i)$。$[J,N]g_n=a_{n-1}g_{n-1}-a_ng_{n+1}$，再次相减得 $[J,[J,N]]g_n=2(a_{n-1}^2-a_n^2)g_n$。于是 $[J,E_+(N)]-2iE_+(N)$ 的 $[J,N]$ 项相消，对角为 $i\delta_n=d_n$，正是 $\mathfrak D$。对 $\widetilde N=N+T/2$，同样抵消 $[J,T]/2$ 项，线性展开给

$$
[J,E_+(\widetilde N)]-2iE_+(\widetilde N)
=\mathfrak D+\frac1{4i}[J,[J,T]]-iT.
$$

因此消除已有缺陷要求 $\mathcal L(T):=J^2T-2JTJ+TJ^2+4T=-4i\mathfrak D$；产生半局部缺陷则要求 $\mathcal L(T)=4i\mathfrak D_S$。在共同核心中，先验证所有非对角矩阵元为零，再验证全部对角，才能得到算子等式；完整基的配对为零才保证核心内向量为零。

若 $T=cI$，则 $\mathcal L(T)=4cI$，故消除式要求 $\delta_n\equiv c$，产生式要求 $\delta_n\equiv-c$。只要同一规范下严格知道两个缺陷值不等，就排除该标量候选；任意有限浮点拟合不验证全指标方程。

**CHECK / OPEN。** CCM24 字面缺陷与这里相差固定 $1/2$，不能混用。本阶段不重放 SJW 的 $p=2,N=5$ 区间证书，不将其原文报告登记为新的 THM-CA；形式 q 族的非恒定一次项也不证明每个固定 $q=1/p$ 的全指标非恒定性。H9 的有限 shell 块尚无规范基桥，不能直接拿其矩阵元拟合 $\delta_n$。

<a id="h12"></a>

## H12 — CLAIM：三基及 correspondence 的未完成接口（PLAN）

**HYP。** 这里只登记候选须补的对象；没有实际新增群胚、Fell bundle 或 Hilbert 模块。来源 SJW J:677–714、874–902。

**PROOF / 类型说明。** 自伴循环对的 canonical unitary 需要两侧自伴、真空谱循环、全部矩相等及矩问题确定，才能从多项式配对等距延拓；它不能指定任意预先选定 type 基的像。所需三基桥是 shell/residue $\leftrightarrow$ genuine type $\leftrightarrow$ 规范 Gram–Schmidt，各步需显式酉性和域相容。

若考虑群胚路线，先需对象与箭头、Haar system、Kubota unitary cocycle 及 Fell line bundle 的卷积和伴随；若考虑 Hilbert $C^*$-correspondence，左右作用须可伴、完成内积须明确、紧方向须为 regular selfadjoint。Fourier 改变 polarization 须用双模同构，不能把它写成乘法 action groupoid 的自同构。

还有一个原文中的检验恒等式：闭子空间 $M$、$P_M$ 及 $C_g=P_M\omega(g)|_M$ 满足

$$
C_gC_h-C_{gh}=-P_M\omega(g)(I-P_M)\omega(h)|_M,
$$

由在中间插入 $P_M=I-(I-P_M)$ 直接得到。约化子空间是缺陷消失的充分条件；一般压缩没有群律。若使用闭线性关系 $L\subset\mathcal H\oplus\mathcal H$，还需 $L=L^*$、无多值部分及稠密域才能恢复所需单值自伴算子。

**CHECK / OPEN。** 此锚点为有必要条件证据的计划接口，不是群胚构造定理。genuine 来源、参数 $t$、三基酉桥和完整缺陷仍开放；H1–H11 只提供已选择的局部检验。

## CHECK / VALUE：本阶段的承载边界
