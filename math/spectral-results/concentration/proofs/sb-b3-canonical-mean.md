<a id="sb-b3--canonical-logarithmic-mean-sharp-counting-scale-and-the-unresolved-fine-law"></a>
# SB-B3：典范对数均值、精确计数尺度与待定的精细谱律

> **版本说明：** 中文译稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/proofs/sb-b3-canonical-mean.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


**编号：** SB-audit_three，2026-10-15（America/Los_Angeles）。  
**固定 main：** `7b54769257e2497076a8d81043bfbe49b8113bd8`。  
**父研究提交：** `0fc073dfcfa2a74f9e9af66142e501aa8c3b4af6`，分支 `codex/sb-plan`。  
**证明状态：** 新结果经作者自查，`proved_pending_review`；未作独立复核。  
**本次记录系列状态：** B3 `partially_proved`；H2 已证待审；实际精细计数／剖面与通常谱有限部分仍为 OPEN。

<a id="0-outcome-and-exact-scope"></a>
## 0. 结论与准确范围

对原素数 2 算子及每个正实参数，本文证明

\[
S_M(\lambda):=\sum_{j=1}^M\mu_j(\lambda)
=\frac{\lambda^2}{2\ln2}\ln M+O_\Lambda(1),\qquad 0<\lambda\le\Lambda. \tag{1}
\]

下文给出显式常数，且界对每个整数 M≥1 成立。特别地，H2 成立，系数为

\[
\mathfrak c_\lambda=\frac{\lambda^2}{2\ln2}>0. \tag{2}
\]

该系数由谱截断比较获得。audit_two 的弱端点控制将有限奇异值能量的扰动限制在有界量内；其真实有限秩逼近提供下能量比较，仅凭 HS 上界无法做到这一点。因此不能仅形式地用 Euler 层斜率除以 ln2。

对任意正参数紧区间 [lambda0,Lambda]，还有显式正常数 d、D，使

\[
\frac d j\le\mu_j(\lambda)\le\frac D j\quad(j\ge1),\qquad
\frac{d}{2\varepsilon}\le N_\lambda(\varepsilon)\le\frac D\varepsilon
\quad(0<\varepsilon\le d/2). \tag{3}
\]

真实计数尺度因此为 epsilon 的倒数，准确对数平均将在下文证明；尚未得到相对 o(1) 的逐点渐近。本文给出带符号有限矩阵的严格计数夹逼，并指出精细问题所缺的估计。本次记录并未证明或否定真实算子的 H3。

新增记录为 **T5 / SB-B3-CANONICAL-MEAN** 和 **T6 / SB-B3-COUNTING-SCALE**。引理、迹推论与抽象逻辑检验例不另计结果。audit_one T1/T2/C3 与 audit_two T4 保持待审状态并被复用。实际读取范围见[依赖记录](../evidence/sb-b3-source-dependencies.md)。

<a id="1-original-operator-and-inputs-actually-consumed"></a>
## 1. 原算子与实际调用的输入

在 H=L2((0,infinity),du) 上保留

\[
(F_0f)(u)=2\int_0^\infty\cos(2\pi uv)f(v)\,dv,\quad
Df(u)=f(2u),\quad E=(I-D)^{-1},\quad F_2=EF_0E^{-1}.
\]

在 L2(0,lambda) 上，P_lambda=1_(0,lambda]，C_lambda=P_lambda F2 P_lambda，K_lambda=C_lambda* C_lambda=C_lambda²。内积对第一变量共轭线性。K 的本征值 mu_j 为 C 的奇异值 s_j 的平方，按降序计重数排列。audit_one 已给紧性、C 自伴、K 为正及收缩界；不使用 C 正性或反演宇称识别。

T_N=C_lambda^[N] 表示 audit_one 有限 Euler 算子；R_N=R_(N,Lambda,lambda) 表示 audit_two 有限秩多项式算子。这里 R_N 不是 audit_one 的标量 HS 余项，后者记为 r_N(lambda)。固定 Lambda>0，定义

\[
a_\lambda=\lambda^2/2,\quad a=\Lambda^2/2,\quad
c_\lambda=a_\lambda/\ln2,\quad c_\Lambda=a/\ln2,
\]
\[
\gamma=1+2^{-1/2},\quad\kappa=1+\sqrt2,\quad
h=\max\{0,\lceil\log_4\Lambda\rceil\},\quad
A=2\pi e\Lambda^2+h+2,\quad D=2\kappa^2 A,
\]
\[
H=a+\frac{39}{2\pi}. \tag{4}
\]

对 0<lambda≤Lambda、N≥0 一致可用的输入为

\[
\|C-T_N\|\le\tau_N:=\gamma2^{-(N+1)/2},\quad
\|T_N\|_{\rm HS}^2=a_\lambda(N+1)+r_N(\lambda),\quad |r_N(\lambda)|\le H,
\tag{5}
\]
\[
\operatorname{rank}R_N\le m_N\le A2^N,\quad
\|T_N-R_N\|_{\rm HS}\le\delta_N:=2^{-N-1},\quad
\|C-R_N\|\le\kappa2^{-(N+1)/2},
\tag{6}
\]
\[
s_j(C)\le\sqrt{D/j},\qquad 0<\mu_j(\lambda)\le1. \tag{7}
\]

它们来自 audit_one T1 与 audit_two T4。audit_one T2 保证正本征值有无穷多个。本文不重证这些结论；(1) 不需要 Euler 有限部分的收敛，也不从它引入谱有限部分的收敛。Euler 深度 N、逼近秩 m_N、谱指标 M、谱阈值 epsilon 和物理参数 lambda 始终区分。

<a id="2-finite-singular-value-energies-the-required-perturbation-lemma"></a>
## 2. 有限奇异值能量的扰动引理

对紧算子 T，令 E_M(T)=sum_(j=1)^M s_j(T)²。若 ||T−C||≤e0，则

\[
|E_M(T)-E_M(C)|\le 4e_0\sqrt{DM}+M e_0^2. \tag{8}
\]

**证明。** 奇异值 min–max 给出 |s_j(T)−s_j(C)|≤||T−C||：在每个余维至多 j−1 的子空间上，两限制算子范数之差不超过 ||T−C||，再双向取下确界。因此

\[
|s_j(T)^2-s_j(C)^2|\le e_0(2s_j(C)+e_0).
\]

积分比较给出 sum_(j=1)^M j^(−1/2)≤2sqrt(M)，包含 M=1。求和并用 (7) 得到 (8)。奇异值同时处理 C 的两种符号；这不是本征值符号比较，也未假设 T−C 为 HS。

还需要两个有限 HS 算子之间的估计

\[
\big|\|R_N\|_{\rm HS}^2-\|T_N\|_{\rm HS}^2\big|\le G,
\qquad G:=\sqrt{a+H}+\tfrac14. \tag{9}
\]

反三角不等式与 (6) 将左边控制为

\[
\delta_N\big(2\sqrt{a(N+1)+H}+\delta_N\big)
\le 2^{-N}\sqrt{(a+H)(N+1)}+\tfrac14\le G.
\]

这里所有 N≥0 均有 sqrt(N+1)≤2^N。较精确的第一表达式趋于零，但一致常数已足够。(9) 从未比较真实 C 的 HS 范数，因为 C 不属于 HS。

<a id="3-theorem-t5-the-canonical-mean-with-bounded-remainder"></a>
## 3. 定理 T5：具有有界余项的典范均值

定义显式常数

\[
B_+=2a+H+4\gamma\sqrt{D/2}+\gamma^2/2,
\]
\[
B_-=a\log_2 A+H+G+4\kappa\sqrt{DA}+\kappa^2 A,
\qquad B=\max\{B_+,B_-\}. \tag{10}
\]

**定理 T5。** 对每个 Lambda>0，同时对所有实数 0<lambda≤Lambda 及整数 M≥1，

\[
\boxed{\quad |S_M(\lambda)-c_\lambda\ln M|\le B.\quad} \tag{11}
\]

因此 H2 成立，M≥2 时有显式误差

\[
\left|\frac{S_M(\lambda)}{\ln M}-c_\lambda\right|\le\frac B{\ln M}. \tag{12}
\]

**上界。** 取 N_+=ceil(log2 M)≥0，则 M 2^(−N_+−1)≤1/2。将 (8) 用于 T_(N_+)，再以总 HS 能量控制部分奇异值能量：

\[
S_M\le E_M(T_{N_+})+4\tau_{N_+}\sqrt{DM}+M\tau_{N_+}^2
\le a_\lambda(N_++1)+H+4\gamma\sqrt{D/2}+\gamma^2/2.
\]

由 N_++1≤log2 M+2，得到 S_M−c_lambda ln M≤B_+，包括 M=1。

**下界。** 若 M≥A，取 N_−=floor(log2(M/A))≥0。于是 rank R_(N_−)≤A2^N_−≤M，E_M(R_(N_−))=||R_(N_−)||HS²，且 M2^(−N_−−1)<A。应用 (8)、(9)、(5)：

\[
S_M\ge \|R_{N_-}\|_{\rm HS}^2-4\kappa\sqrt{DA}-\kappa^2 A
\ge a_\lambda(N_-+1)-H-G-4\kappa\sqrt{DA}-\kappa^2 A.
\]

由 N_−+1>log2 M−log2 A，得 S_M≥c_lambda ln M−B_−。若 1≤M<A，则 S_M≥0，且 c_lambda ln M≤a log2 A≤B_−。这覆盖全部整数范围，证明 (11)；再除以 ln M 得 (12)。

两深度 N_+、N_− 相差仅依赖 Lambda 的有界量。精确系数由秩与范数误差控制给出，不能形式识别 N 与 log2 M。若只用 Ky Fan 2-范数比较，会付出 sqrt(log M) 交叉项；弱界 (7) 给 sum s_j(C)=O(sqrt M)，从而得到这里的 O(1) 精度。

<a id="4-theorem-t6-two-sided-counting-scale-and-threshold-normalization"></a>
## 4. 定理 T6：双边计数尺度与阈值归一化

固定 0<lambda0≤lambda≤Lambda，令 a0=lambda0²/2，取

\[
\ell=\max\left\{1,\left\lceil\frac{2B+1}{a_0}\right\rceil\right\},\quad
L=2^\ell,\quad d=\frac1{L-1}. \tag{13}
\]

常数可能很大或很小，但均为参数端点的有限显式函数，未作优化。这里需要正常数下端点，与 (11) 不同。

**定理 T6(a)。** 对每个整数 j≥1：

\[
\boxed{\quad d/j\le\mu_j(\lambda)\le\min\{1,D/j\}.\quad} \tag{14}
\]

**证明。** 在整数 LM、M 处用 (11)：

\[
S_{LM}-S_M\ge c_\lambda\ln L-2B=a_\lambda\ell-2B\ge1.
\]

本征值单调性给 S_(LM)−S_M≤(L−1)M mu_M；置 M=j。上界直接复用 (7)。未对 O(1) 余项求导，也未主张局部计数密度。

**定理 T6(b)。** 对每个 epsilon>0：

\[
N_\lambda(\varepsilon)\ge\max\{0,\lceil d/\varepsilon\rceil-1\},\qquad
N_\lambda(\varepsilon)\le D/\varepsilon.
\tag{15}
\]

特别地，0<epsilon≤d/2 时得到 (3)。计数采用严格不等式 mu_j>epsilon，因此整数取整及减 1 不可省：所有正整数 j<d/epsilon 均被计入；d/epsilon≥2 时，ceil(d/epsilon)−1≥d/(2epsilon)。epsilon≥1 时由收缩性计数为零。这只确定真实双边尺度，不确定逐点系数。

定义阈值能量及显式一致常数

\[
T_\lambda(\varepsilon)=\sum_{\mu_j(\lambda)>\varepsilon}\mu_j(\lambda),\qquad
Q=B+c_\Lambda\max\{\ln D,(\ell+1)\ln2\}. \tag{16}
\]

**定理 T6(c)。** 对全部 0<epsilon≤1：

\[
\boxed{\quad |T_\lambda(\varepsilon)-c_\lambda\ln(1/\varepsilon)|\le Q.\quad} \tag{17}
\]

epsilon≤d/2 时置 n=N_lambda(epsilon)，则 d/(2epsilon)≤n≤D/epsilon、n≥1，且 T_lambda(epsilon)=S_n 精确成立，包括重数及恰等于阈值的本征值。用 (11) 并取对数：ln n−ln(1/epsilon) 位于 ln(d/2) 与 ln D 之间；再用 ln(2/d)≤(ell+1)ln2 得 (17)。当 d/2<epsilon≤1 且 n≥1 时，上界同理，下界由正性给出 −c_Lambda ln(2/d)；n=0 时 T=0，同一下界仍适用。全过程无隐藏的最终阈值。

对 Y>0，精确的层蛋糕恒等式为

\[
\int_0^Y e^{-x}N_\lambda(e^{-x})\,dx
=\int_{e^{-Y}}^1N_\lambda(t)\,dt
=T_\lambda(e^{-Y})-e^{-Y}N_\lambda(e^{-Y}). \tag{18}
\]

它是非负积分 (mu_j−e^(−Y))_+ 之和，故 Tonelli 定理适用。因此

\[
\left|\int_0^Y e^{-x}N_\lambda(e^{-x})\,dx-c_\lambda Y\right|\le Q+D,
\tag{19}
\]

epsilon N_lambda(epsilon) 的对数 Cesàro 平均恰为 c_lambda，除以 Y 后误差至多 (Q+D)/Y。若逐点极限存在，必等于 c_lambda；若日后证明 H3 剖面有界、可测，并在 log2(1/epsilon) 中具有周期 P，其周期平均也必为 c_lambda。(19) 本身不推出存在性或周期性。

另有 Abel 型结论。对 s>0，置 Z_lambda(s)=Tr(K_lambda^(1+s))，由 audit_two 强理想成员性知其有限。Tonelli 给出

\[
Z_\lambda(s)=s\int_0^1t^{s-1}T_\lambda(t)\,dt,
\quad |Z_\lambda(s)-c_\lambda/s|\le Q,
\quad |sZ_\lambda(s)-c_\lambda|\le Qs. \tag{20}
\]

其中 integral_0^1 t^(s−1)ln(1/t)dt=1/s²。这证明单侧迹幂极限，不给亚纯延拓、Riemann zeta 的结论或重整化半局部迹有限部分。

按弱理想上规范化 Dixmier 迹的通常广义极限定义，T5 给出其在 K_lambda 上的值 c_lambda，因为定义所用的规范化本征值和已普通收敛；这里只需广义极限与普通极限一致，约定见 [S4]。未将其等同于 Connes 半局部迹公式或 audit_one 的 Euler 有限部分。

<a id="5-an-exact-finite-matrix-bracket-for-the-remaining-actual-counting-problem"></a>
## 5. 真实计数问题的精确有限矩阵夹逼

本节使用 audit_two 的实际多项式完成阈值比较，不宣称精细谱律。固定 N、Lambda，取 audit_two 的 m=m_N，以 0≤r,s≤m−1 编号。定义

\[
a_{r,N}=\frac{(-1)^r(2\pi)^{2r}}{(2r)!}
\left(\sum_{k=0}^N2^{2kr}-2^{-2r}\right),\quad
G_{rs}=\frac{\lambda^{2r+2s+1}}{2r+2s+1},
\]
\[
B_{N,\Lambda,\lambda}=G^{1/2}\operatorname{diag}(a_{r,N})G^{1/2},\quad
\nu_N(t)=\#\{b\in\operatorname{spec} B_{N,\Lambda,\lambda}:|b|>t\}.
\tag{21}
\]

G 是 L2(0,lambda) 中线性无关单项式 1,u²,…,u^(2m−2) 的 Gram 矩阵，故正定。若 V 将系数向量映为相应多项式，则 V*V=G，R_N=V diag(a)V*。因此 V G^(−1/2) 是等距映射，将 R_N 在多项式像空间上的限制共轭为 B；正交补上 R_N 为零。所以 nu_N 正是 R_N 在正阈值 t 的奇异值计数。负修正项及 C 的两种符号均保留。精确矩阵不保证数值条件良好。

给定 0<theta<1、epsilon>0，取

\[
N=\max\{0,\lceil2\log_2(\kappa/(\theta\sqrt\varepsilon))\rceil-1\}.
\tag{22}
\]

则 ||C−R_N||≤theta sqrt(epsilon)，奇异值 Lipschitz 界给出

\[
\boxed{\quad
\nu_N((1+\theta)\sqrt\varepsilon)
\le N_\lambda(\varepsilon)
\le\nu_N((1-\theta)\sqrt\varepsilon).
\quad} \tag{23}
\]

所需秩至多 A max{1,kappa²/(theta²epsilon)}。nu 与 N 的严格计数约定使夹逼在本征值恰等于阈值时也有效。增大 N 可任意提高相对阈值精度，但未控制该阈值窗口中的本征值数量。

在二进阈值 epsilon=2^(−n−t)、n≥0、0≤t≤1 处，取 N=n+r，其中 r 为固定整数且 theta_r=kappa 2^(−r/2)<1。(6) 给 ||C−R_(n+r)||/sqrt(epsilon)≤theta_r，故 (23) 适用。一条充分路线是先证明这些显式矩阵的规范化计数收敛，再令 r 趋于无穷并控制上下阈值计数差。本次记录尚未证明所需跨尺度收敛或阈值窗质量消失。关于 t 的一致收敛只是一种充分表述；原子、间断点与相位端点须另行精确处理。

<a id="6-why-bounded-logarithmic-energy-does-not-settle-the-fine-law"></a>
## 6. 有界对数能量为何不足以确定精细谱律

在相邻指标或相邻乘法窗口处直接相减 (11)，仍留下 O(B) 误差。相邻指标的目标系数为 1/M，不能通过对有界误差求导得到；固定乘法比下主能量也是有界量，O(1) 误差未必消失。取很大的固定比例能证明 (14)，但不能给出局部渐近。(23) 中 theta 虽可趋零，现有估计仍未证明相应窗口的规范化本征值数趋零。这是本次记录方法的精确边界，不是否定真实精细谱律。

下面是另一对角算子的解析例，只说明粗谱结论不能推出什么。它不与 SB 算子等价，也未复现全部 Euler 数据。令 c=1/2、b=1/10，

\[
q(z)=c\{1+b\sin z+b\sin(\sqrt2 z)\},\qquad
v_j=q(\ln j)/j. \tag{24}
\]

对 x≥1，f(x)=q(ln x)/x 严格递减，因为 x²f'(x)=q'(ln x)−q(ln x)<0，所用条件是 b(sqrt2+sqrt3)<1。又有 0.4/x≤f(x)≤0.6/x，故 v_j 为弱理想中正紧收缩算子的本征值。对 omega=1、sqrt2，sin(omega ln x)/x 的导数在 [1,infinity) 绝对可积。逐单位区间比较求和与积分，得到和减积分误差收敛。于是存在 C0，使

\[
\sum_{j=1}^M v_j
=c\ln M+C_0-cb\cos(\ln M)-\frac{cb}{\sqrt2}\cos(\sqrt2\ln M)+o(1). \tag{25}
\]

可见有界对数余项及双边 1/j 界可以与通常有限部分、j v_j 的不收敛共存。非恒定有限三角和在正无穷不能有极限，其均值与均方排除该可能；在 ln M 采样不改变结论，因为网格趋零且函数一致 Lipschitz。

其计数甚至不存在关于 ln(1/epsilon) 的任意正周期渐近剖面。将 q 延拓到全实轴，令 y=z−ln q(z)，这是严格递增双射，逆为 z(y)。当 epsilon=e^(−y) 很小时，连续逆阈值为 x=e^(z(y))；严格离散计数与 x 相差至多 1，故

\[
e^{-y}N_v(e^{-y})=q(z(y))+O(e^{-y}). \tag{26}
\]

若 H(y)=q(z(y)) 等于某个 P>0 的周期函数加 o(1)，则 H(y+P)−H(y)→0。由 z(y)=y+ln H(y) 及 H 远离零，得到 z(y+P)−z(y)=P+o(1)。q 的有界导数进而给出 q(z+P)−q(z)→0。这个有限三角和均方趋零，要求 P 与 sqrt2 P 同属 2pi Z；P>0 时不可能。因此粗结论连渐近周期性也不保证。这不否定原 K_lambda 的 H3；(21) 保留了此例没有的算术信息。

<a id="7-remaining-b3-scope-and-status"></a>
## 7. 本次记录留下的 B3 范围与状态

**已证待审：** T5 的 H2、精确系数与有界谱指标余项；T6 的全指标双边本征值界、双边阈值计数尺度、阈值能量规范化、对数 Cesàro 律、Abel 迹幂估计；精确有限矩阵及夹逼 (21)–(23) 可供续作。

**本次记录时点仍 OPEN：** 真实 epsilon N_lambda(epsilon) 是否收敛（若收敛必为 c_lambda）、是否存在具有已证周期与误差的 H3 或其他精细谱律、逐点相对 o(1) 计数余项，以及减去对数主项后的通常指标／阈值有限部分。本次记录未证明它们失败，也未预设周期剖面存在。B3 保持 `partially_proved`，仅 H2 升为 `proved_pending_review`；下一项研究应处理余下完整 B3，不重复证明 H2。

B0 接口仍未完成，B4–B7 未执行。结果未识别 Weil 谱底或真基态。空素数迹类控制的典范对数均值为零；这里的正系数来自真实的无穷素数 2 Euler 能量。未主张增长素数集、额外单性任务、O2 闭合、NX、GAP1/GAP2、RH、正式版本或独立复核。

<a id="sources"></a>
## 来源

- **[S1]** `route-c/sb/SB-Research-plan.md` §§2.6–3，blob `385528282ceb58e499bf45513e171a069f090be1`；当时与固定 main 一致。它规定问题与验收，不提供 H2 证明。
- **[S2]** [audit_one](sb-b1-euler-channels.md) T1/T2/C3 与 [audit_two](sb-b2-critical-ideal.md) T4，父提交 `0fc073dfcfa2a74f9e9af66142e501aa8c3b4af6`；精确输入为 (5)–(7)，均待独立复核。
- **[S3]** 该轮任务只界定研究范围，不承担数学证明；历史版本由稿首固定提交追溯。
- **[S4]** G. Aubrun、F. Sukochev、D. Zanin，*Catalysis in the trace class and weak trace class ideals*，arXiv:1506.05974v1 §3，特别是定理 8 的广义极限约定；当时核读 `https://arxiv.org/html/1506.05974v1`。只提供可选迹推论的术语，不提供 T5/T6 或算术计数定理；实际估计均已在本文证明。
