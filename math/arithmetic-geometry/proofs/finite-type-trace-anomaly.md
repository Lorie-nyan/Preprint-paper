# 有限型截断的标量迹异常与相对上链

外部文献核验沿用[原提取包的审查范围](../../sources/audits/semilocal-extracts/accepted-content.md)；本次整理未新增外部原文复核，适用更正已写入正文。

本稿从独立提取包选择完整数学正文，保留原来的条件与适用范围。原阶段自查不作为新的独立复核；未取得的普通迹类、完成化或实际比较仍未取得。ZIP 原件及成员指纹见 [sources.json](../sources.json)。

**DEP。** `C98-T4 THM` 的有限 $S$ 标量对角核公式是基础输入；本阶段回读 [Connes, arXiv:math/9811068v1, §VII Theorem 4、(25)–(33)、Lemma 2、(37)–(48)](https://arxiv.org/abs/math/9811068v1)。基础分布与 PV 规范保持该版本，不升级为全局原始算子的普通迹公式。`C98-T3 THM` 是局部迹类输入；`UNVER-C98-VII-TRACE-CLASS OPEN` 仍保留。`CCM07-T4.16 THM` 的光滑核化与 `CCM07-P6.2 THM` 的全局 Weil 判据不等于本稿的有限型截断。

<a id="t1"></a>

## T1 — CLAIM：固定阶段及实际使用的有界集规范（THM / 空间规范）

**HYP。** 取 $G=K\times\mathbb R$、$K=\mathbb Z_2^\times$，$K$ Haar 质量 1，实坐标为 $t=\log|x|$。$U_m=1+2^m\mathbb Z_2$，$m\ge2$，

$$
E_{m,A}=C(K/U_m)\otimes\mathcal D_{[-A,A]}(\mathbb R),\qquad
p_{m,A,q}(h)=\max_{u\in K/U_m}\max_{j\le q}\sup_t|\partial_t^jh(u,t)|.
$$

$E=\varinjlim E_{m,A}$ 采用通常严格 LF 测试函数拓扑和其有界集 bornology；有界集包含在一个固定阶段且该阶段各阶 seminorm 有界。这里采用通常严格 LF 的正则性，不以“逐阶段连续”自行推出任意其他 inductive limit 的正则性。

**PROOF / CHECK。** 支撑与 conductor 的嵌入为闭嵌入：支撑外消失由逐点/导数评价的连续性给出，conductor 不变性由有限差算子给出；可取 $m,A$ 同时增加的可数共尾链，得到严格 LF。固定阶段上的卷积落在 $E_{\max(m,n),A+B}$；对实变量逐阶求导并用紧支撑积分，有 $p_q(h*k)\le C_{A,B}p_q(h)p_q(k)$。sharp 和半密度权在同一紧窗上连续。普通 Tate–Bruhat 测试卷积代数的全 LF 连续结构在本稿作为空间输入使用；只凭这一条逐阶段估计不作全 LF 联合连续性的新证明。

下文强对偶 $E'_b$ 的 seminorm 为 $p_B(\ell)=\sup_{h\in B}|\ell(h)|$，$B$ 遍历上述 LF 有界集。$\mathrm{ev}_1(h)=h(1,0)$ 连续；$\tau_S$ 使用固定的有限位和实位 PV 规范。bornology、对偶和卷积若换为其他完成化，须重新验收，不能直接搬用本稿。

<a id="t2"></a>

## T2 — CLAIM：固定阶段的快速余项与有界集一致性（THM）

**HYP。** $\ell_T$ 是 Connes §VII 的标量截断对角核分布，$T\ge0$、$\Lambda=e^T$，$\log'\Lambda=T$ 的 Haar 规范与 T1 一致。基础公式为

$$
\ell_T(h)=2T\,\mathrm{ev}_1(h)+\tau_S(h)+\epsilon_T(h).
$$

对任意固定 $m,A$、$N>0$，存在 $q,C,T_0$ 使

$$
|\epsilon_T(h)|\le Ce^{-NT}p_{m,A,q}(h)\quad(T\ge T_0),
$$

且紧 $T$ 窗上的 $\ell_T$ 局部等度连续。因此余项在固定 LF 有界集上一致趋零。

**PROOF：固定 lift。** 对 $h\in E_{m,A}$，在基本横截面 $\mathbb Z_2^\times\times\mathbb R_{>0}$ 上取 $f_h(x_2,x_\infty)=h(x_2,\log x_\infty)$，其余地方延为 0。支撑在 $x_\infty\in[e^{-A},e^A]$，有限位局部常值层级固定。令 $\xi_h(x)=f_h(x^{-1})|x^{-1}|_S$，异常坐标上延为 0。这是从固定阶段到固定 Bruhat–Schwartz 阶段的连续线性映射；有限个实导数、支撑上下界和有限 conductor 控制全部所需 seminorm。

**PROOF：基础余项的承重步骤。** §VII (25)–(30) 给出
$g_{\gamma,h}(u)=f_h(\gamma(u+1)^{-1})|u+1|_S^{-1}$ 及核积分；(31)、(32) 分别给出 $\mathrm{ev}_1$ 和 $\tau_S$。令 $\varepsilon_\Lambda(u)=(\log|u|_S-2\log\Lambda)^+$，余项的单项由 (37) 写成

$$
\delta_\gamma(\Lambda)
=\mathcal F^{-1}(\varepsilon_\Lambda\widehat\xi_h)(\gamma^{-1}),
\qquad \gamma\in\{\pm2^k:k\in\mathbb Z\}.
$$

选择 $0<\alpha<1/2$ 和支撑于 $|z|_v\le1$ 的平滑截断 $\psi_v$，使用 (39) 的局部分数阶差算子

$$
(C_{\alpha,v}*\eta)(x)
=\int_{k_v}\psi_v(|z|_v)
\frac{\eta(x+z)-\eta(x)}{|z|_v^{1+\alpha}}\,dz.
$$

(41) 控制带 $\sup_v|x_v|_v^\alpha$ 权的 Fourier 评价。为保留常数依赖，(42)–(48) 不是只记作“每个 $h$ 一个小 o”：将 $C(\varepsilon_\Lambda\eta)$ 分解为 $\varepsilon_\Lambda C\eta+[C,\varepsilon_\Lambda]\eta$，利用 $|a^+-b^+|\le|a-b|$，换元后的对数差积分被 $C_\alpha|x_v|_v^{-\alpha}$ 控制。此权在零附近可积；交换子只落在扩大 1 的尾支撑。有限位的 conductor/支撑固定，实位用 Schwartz 的任意阶衰减，两个 $L^1$ 尾均满足

$$
\sum_v\|C_{\alpha,v}*(\varepsilon_\Lambda\eta)\|_1
\le C_N\Lambda^{-N}\nu_N(\eta),
$$

其中 $\nu_N$ 是有限个固定阶段 Schwartz seminorm 的和。若 (41) 的低频部分另需 $\|\varepsilon_\Lambda\eta\|_1$，同一尾估计也控制它；不以高频权漏掉低频评价。

Lemma 2 的字度量满足 $\sup_v|\gamma_v|_v\ge e^{c d(\gamma,1)}$。因此上述 Fourier 评价得到几何可和的 $C_N\Lambda^{-N}\nu_N(\widehat\xi_h)e^{-c\alpha d(\gamma,1)}$ 上界。求和，再把连续 lift 的 seminorm 拉回 $p_{m,A,q}$，得到所述速率。若希望 $e^{-NT}$ 任意阶，直接在基础 $\Lambda$ 尾界选相应阶。紧 $T$ 窗用同一局部可积权和固定 lift 估计，常数有限，得到局部等度连续。

**CHECK。** 这里核对的是标量核积分及其 seminorm 余项；没有从对角积分定义反推 $R_T\Pi(h)$ 是普通迹类。固定 $m,A$ 及有界集的 seminorm 控制是承重前件，不能放宽为任意 conductor 或支撑无界的测试族。

<a id="t3"></a>

## T3 — CLAIM：共同窗 profiles 的有限部与异常线（THM）

**HYP。** $a\ge0$、$a\in C_c^\infty([-A_0,A_0])$、$\int a=1$；$m_1(a)=\int s a(s)ds$，
$\ell_T^a(h)=\int a(s)\ell_{T+s}(h)ds$。

**PROOF。** 代入 T2 的精确分解，积分即得

$$
\ell_T^a-2T\,\mathrm{ev}_1
=\tau_S+2m_1(a)\,\mathrm{ev}_1+\int a(s)\epsilon_{T+s}\,ds.
$$

对有界 $B\subset E_{m,A}$，T2 给出末项的 $p_B$ 至多 $C_Be^{NA_0}e^{-NT}$。这个估计对共同窗内全部 profiles 一致，只用非负单位 $L^1$ 质量，不需要 profile 导数的共同界。因而在 $E'_b$ 中

$$
\operatorname{FP}_a=\tau_S+2m_1(a)\,\mathrm{ev}_1.
$$

中心化的 $m_1=0$ profiles 给出 $\tau_S$；平移 profile 改变第一矩，也就改变所述方向。$h(1,0)=0$ 时所有有限部一致。

**CHECK。** 固定窗内实际第一矩是实数、且对平滑非负 profile 在 $(-A_0,A_0)$ 内；实际 profile 有限部不是整个复仿射线。代数上的异常 torsor 是 $\tau_S+\mathbb C\,\mathrm{ev}_1$，两者不要混称。

<a id="t4"></a>

## T4 — CLAIM：强对偶 Hausdorff 商中的规范类（THM）

**HYP。** T1–T3 的强对偶拓扑。

**PROOF。** $E'_b$ 为 Hausdorff 局部凸空间；非零有限维子空间 $\mathbb C\,\mathrm{ev}_1$ 闭。也可取 $h_0$ 满足 $h_0(1,0)=1$，连续评价 $\ell\mapsto\ell(h_0)$ 给出该直线的连续坐标，验证闭性。商

$$
\overline E'=E'_b/\mathbb C\,\mathrm{ev}_1
$$

因而是 Hausdorff。T3 的强收敛及连续商映射给出与 profile 无关的类 $[\tau_S]$。这是拓扑分布商；不由下文的代数 H0 同构自动取得其拓扑。

**CHECK / VALUE。** 只消去指定的一维 identity 异常，不消去任意 PV 规范变化，也不构造全局 adelic 运输。

<a id="t5"></a>

## T5 — CLAIM：普通连续循环上链的零次余锥类（THM）

**HYP。** $E$ 采用 T1 的连续卷积代数结构；使用非负度数的普通连续循环上链 $CC^n_{\mathrm{cont}}(E)$，其 $n+1$ 线性上链满足循环符号 $(-1)^n$，微分为通常 Hochschild $b$。这里不是周期/整个/analytic cyclic 完成化。

**PROOF。** 在零次，连续上链是 $E'$，$b\ell(h,k)=\ell(h*k)-\ell(k*h)=0$，因为 $G$ 可交换。所以所有这些分布都是零次 cocycle，且没有负次 coboundary，$HC^0_{\mathrm{cont}}(E)=E'$。

取复数复形 $\mathbb C[0]$ 及上链映射 $i:\mathbb C[0]\to CC^\bullet_{\mathrm{cont}}(E)$，$i(1)=\mathrm{ev}_1$。定义 cofiber

$$
\mathcal Q^n=CC^n_{\mathrm{cont}}(E)\oplus\mathbb C[0]^{n+1},\qquad
d_{\mathcal Q}(\varphi,c)=(b\varphi+i(c),-d_{\mathbb C}c).
$$

因此 $\mathcal Q^{-1}=\mathbb C$、$\mathcal Q^0=E'$，负一次到零次的像正是 $\mathbb C\,\mathrm{ev}_1$；零次出微分为零。逐项计算得到

$$
H^0(\mathcal Q)=E'/\mathbb C\,\mathrm{ev}_1,\qquad
\operatorname{FP}_a-\tau_S=d_{\mathcal Q}(0,2m_1(a)).
$$

所以所有 profiles 给出同一零次类。这个等式是复形的代数计算；若在零次赋强商拓扑，Hausdorff 性来自 T4 而非一般 cohomology 的自动分离性。

**CHECK。** 左端 $\mathbb C[0]$ 只是复数复形，不是声称由代数映射 $E\to\mathbb C$ 拉回的循环复形。余锥的符号及移位已显示，不省略负一次异常方向。

<a id="t6"></a>

## T6 — CLAIM：恒等点评价不是卷积 augmentation（THM）

**HYP。** 取非零测试函数 $f$，支撑避开恒等元；令 $g(x)=\overline{f(x^{-1})}$。

**PROOF。** $\mathrm{ev}_1(f)=\mathrm{ev}_1(g)=0$，而

$$
\mathrm{ev}_1(f*g)=\int_G f(x)g(x^{-1})dx=\int_G|f(x)|^2dx>0.
$$

因此 $\mathrm{ev}_1$ 不是卷积 character。T5 的上链映射是直接给定的 cocycle 映射，不能解释成不存在的 augmentation 或开闭几何限制。

**CHECK / OPEN。** 没有构造 Meyer analytic cyclic 的相对类、准阿贝尔 derived cofiber、群胚/Picard 或全局 idele 比较。这些仍是计划后续的比较边界。

<a id="t7"></a>

## T7 — CLAIM：普通算子迹平均的额外条件与原始迹范数障碍（THM-COND）

**HYP。** 有序 $R_t=\widehat P_tP_t$ 是有界算子；其弱平均 $R_T^a=\int a(s)R_{T+s}ds$ 存在。若要写普通算子迹，另对每个所用 $h$ 要求 $t\mapsto R_t\Pi(h)$ 在 $\mathfrak S_1$ 中强可测且局部迹范数可积；基础标量还须确与该普通迹一致。

**PROOF。** 在这些前件下，$\int a(s)R_{T+s}\Pi(h)ds$ 为 $\mathfrak S_1$ 的 Bochner 积分。连续线性迹可与此积分交换；弱算子平均识别其有界算子像，故平均普通迹等于 T3 的标量平均。没有可测与可积门时，弱有界算子积分不能自动变为迹类积分；$\widehat P P$ 也未因 profile 非负而自动正或自伴。

若上述普通迹存在，取 $h(1,0)=1$，由 T2 得 $|\operatorname{Tr}(R_T\Pi(h))|=2T+O(1)$。$\|R_T\Pi(h)\|_1\ge|\operatorname{Tr}(R_T\Pi(h))|$，所以原始家族不能有有限的迹范数极限。减去标量 $2T\,\mathrm{ev}_1(h)$ 并未指定一个可减的算子 counterterm。

**CHECK / OPEN。** 本阶段未证明这个普通迹 HYP；`UNVER-C98-VII-TRACE-CLASS OPEN` 不因 T2–T6 的标量计算结案。

## VALUE：非重复增量及逻辑停止点

已合并 C1–C3 的 SC05 一般 cutoff 收敛背景只引用。本稿的增量是固定有限型 seminorm 余项、共同窗 profile 的精确异常方向、闭的强对偶商与明确的普通连续循环上链 cofiber。它不提供实际零点扇区的忠实迹，也不把局部正核变为全局 Weil 正性或 RH。
