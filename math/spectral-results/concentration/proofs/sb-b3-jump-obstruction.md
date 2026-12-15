<a id="sb-b3--strict-cutoff-monotonicity-and-an-obstruction-to-unrestricted-dyadic-profiles"></a>
# SB-B3：截断参数的严格单调性与无约束二进轮廓的障碍

> **版本说明：** 中文译稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/proofs/sb-b3-jump-obstruction.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


**编号：** SB-audit_five，2026-10-15（America/Los_Angeles）。  
**固定 main：** `eef2e8b550fe530c1e494fe51a2998bf520510e2`。  
**父研究提交：** `917f8d3d9e42e8fd69323e2ee2f23e76a880f9cb`，`codex/sb-plan`。  
**新记录：** T9（截断严格单调性及共振参数）、T10（跳点判据、定量障碍与参数分离）。  
**等级：** `proved_pending_review`；作者已自查，未独立复核。  
**B3：** `partially_proved`；尚未对每个截断参数确定精确中心分裂。

<a id="0-outcome-and-limits"></a>
## 0. 结论与边界

本次记录利用原算子的附加结构：经正确的对数换元，带符号紧压缩是实自伴 Hankel 算子。平移论证给出截断严格单调性，不要求截断可微、本征值分支解析或谱简单。

主要结论如下。

- 每个指标 j 的真实本征值 mu_j(lambda) 在 (0,infinity) 上连续严格递增，由 0 趋于 1。对每个 j,n≥1，恰有一个截断 lambda_(j,n) 满足 mu_j(lambda)=2^(−n)。
- 二进共振集 R={lambda_(j,n):j,n≥1} 可数。R 外的真实算子在任一级均无精确二进重合；因此无约束周期 1 的 H3 在每个这样的参数处失败。这是已证的余可数、满测度结论，不依赖一般位置单性。
- 对每个固定 lambda，无约束周期 1 的 H3 成立，当且仅当
  \[
  \vartheta_n(\lambda):=2^{-n}\dim\ker(K_\lambda-2^{-n}I)\longrightarrow\alpha_\lambda,
  \qquad \alpha_\lambda=\lambda^2/2. \tag{1}
  \]
  此时整数相位值必为 alpha_lambda。必要性已见 audit_four；本文补充分性及定量双边形式。
- 对已证连续相位剖面的任意延拓，无约束误差满足下界
  \[
  \limsup_{\varepsilon\downarrow0}
  |\varepsilon N_\lambda(\varepsilon)-\Phi_\lambda(\log_2(1/\varepsilon))|
  \ge\tfrac12\limsup_n|\alpha_\lambda-\vartheta_n(\lambda)|. \tag{2}
  \]
  在 R 外，右边为 lambda²/4>0。
- 强 H3 实际成立的参数集 A 具有乘法分离：若 lambda<lambda' 都属于 A，则 lambda'/lambda≥sqrt(2)。这是对 A 的约束，不是对较大共振集 R 的分离断言，也不证明 A 非空。

audit_four 的模糊律、连续相位剖面及有限部分定理，在原假设和审查等级下保持有效。更强的全阈值公式因而不能对全部 lambda 普遍成立；但未证明它在 R 中每个参数处失败，也未求出 R 外的规范化精确中心计数。后者仍取决于附近非重合本征值位于中心的哪一侧。

<a id="1-original-operators-and-dependencies"></a>
## 1. 原算子与依赖

保留复 Hilbert 空间，内积对第一变量共轭线性：
\[
\mathcal H=L^2((0,\infty),du),\quad
(F_0f)(u)=2\int_0^\infty\cos(2\pi uv)f(v)\,dv,
\quad Df(u)=f(2u),
\]
\[
E=(I-D)^{-1},\quad F_2=EF_0E^{-1},\quad
C_\lambda=P_\lambda F_2P_\lambda\big|_{L^2(0,\lambda)},\quad
K_\lambda=C_\lambda^*C_\lambda=C_\lambda^2. \tag{3}
\]
其中 P_lambda=1_(0,lambda]。audit_one T1 证明 F2 为实酉自伴对合，C_lambda 为实自伴紧收缩算子。其有限 Euler 核为
\[
k_N(u,v)=\sum_{k=0}^N\cos(2\pi2^kuv)-\cos(\pi uv), \tag{4}
\]
并按算子范数趋于 C_lambda。(4) 的修正始终保留。audit_one T2 保证 K_lambda 有无穷多个正本征值，各 mu_j(lambda)>0 均有定义。audit_two T4 在 0<lambda≤Lambda 上给 mu_j(lambda)≤D_Lambda/j。

T10 调用 audit_four T7/T8 及附录 (C1)–(C2)：真实比较常数 L_i(Lambda)、二进计数估计与连续相位律。这些结果仍待审，本次记录不重证。audit_three H2 和 audit_four 有限部分不是开放目标；不以任意规范形扰动或未说明的 Hilbert 空间变换替换 (3)。

<a id="2-an-exact-logarithmic-hankel-identity"></a>
## 2. 精确对数 Hankel 恒等式

定义到正对数半轴的酉映射
\[
(V_\lambda f)(x)=\sqrt{\lambda e^{-x}}\,f(\lambda e^{-x}),\qquad x>0.
\tag{5}
\]
令 H_lambda=V_lambda C_lambda V_lambda*。有限 Euler 算子的通常核为 h_(N,lambda)(x+y)，其中
\[
h_{N,\lambda}(z)=\lambda e^{-z/2}
\left[\sum_{k=0}^N\cos(2\pi2^k\lambda^2e^{-z})
-\cos(\pi\lambda^2e^{-z})\right]. \tag{6}
\]
测度因子是 lambda exp(−(x+y)/2)，乘积变量是 lambda² exp(−(x+y))，两者不可混淆。有限核在对数半轴上为 HS，并由 audit_one T1 按算子范数趋于 H_lambda。

令 S_a 为 L2(0,infinity) 上的右平移等距算子：
\[
(S_af)(x)=1_{x>a}f(x-a),\qquad (S_a^*f)(x)=f(x+a),\quad a\ge0.
\]
对每个有限核 (6) 在积分中换元，得 H_(N,lambda) S_a=S_a* H_(N,lambda)。范数极限给出有界算子恒等式
\[
H_\lambda S_a=S_a^*H_\lambda,\qquad a\ge0. \tag{7}
\]
因此即使原坐标中的无穷核没有局部可积代表，所需 Hankel 性质仍合法；未对该分布求导。映射 (5) 不等同于有限 Weil 区间及其反演宇称。

<a id="3-a-no-initial-gap-lemma"></a>
## 3. 无初始支撑缺口引理

**引理。** 设 H 为 L2(0,infinity) 上实自伴紧算子，对每个 a≥0 满足 HS_a=S_a*H。若 Hf=t f，t 为非零实数，且某个 a0>0 使 f 在 (0,a0) 上几乎处处为零，则 f=0。

**证明。** H 与共轭交换；若存在复反例，其非零实部或虚部给出实反例，故可取 f 实。对 b,c∈[0,a0]，初始消失性给出
\[
\langle S_b^*f,S_c^*f\rangle=\langle S_bf,S_cf\rangle. \tag{8}
\]
例如 c≥b 时，左边等于 integral_0^infinity f(u)f(u+c−b)du；换元遗漏的区间位于零区间内，右边为同一实相关量。另一顺序对称。此处确实用了实性，不能将复相关量无说明地等同于其共轭。

由 (7)，H S_bf=t S_b*f。因此对有限复线性组合 g=sum_l z_l S_(b_l)f，(8) 给出
\[
\|Hg\|^2=t^2\|g\|^2. \tag{9}
\]
这些右平移的线性包无穷维。令 d 为非零 f 支撑的本质左端点，则 d 有限且 d≥a0。对不同的 b1<…<bm，在 (d+b1,d+b2) 上只有第一个平移可能非零；按 d 的定义，它在正测度集合上非零，故线性关系中其系数必为零。依次处理其余平移，即得 [0,a0] 中任意多个不同平移线性无关。

t≠0 时，紧算子不能在无穷维子空间上满足 (9)：在闭包中取正交规范序列，H/t 在其上等距，像序列无收敛子列，矛盾。证毕。

该引理只排除初始支撑缺口，不排除所有节点集，也不是单性定理。

<a id="4-theorem-t9-strict-cutoff-monotonicity-and-resonance-parameters"></a>
## 4. 定理 T9：截断严格单调性与共振参数

对紧自伴算子，以 p_j^+ 表示第 j 个正本征值，不足 j 个时记零；以 p_j^- 表示其负算子的相应正本征值。min–max 只在严格正的值处使用。

**带符号分支的严格性。** 若 0<lambda1<lambda2 且 p_j^+(C_lambda1)>0，则
\[
p_j^+(C_{\lambda_2})>p_j^+(C_{\lambda_1}). \tag{10}
\]
p_j^- 同理。

将 L2(0,lambda1) 零延拓嵌入 L2(0,lambda2)，则前者上的 C 是后者的正交压缩，通常变分单调性给出 (10) 的非严格方向。假设在 t>0 处取等号。令 E 为小算子前 j 个本征向量的实线性包，其 Rayleigh 商至少 t。大算子的本征值严格大于 t 的子空间 F 维数至多 j−1，故存在非零实 f∈E∩F 的正交补。大算子在该补空间上的 Rayleigh 商至多 t，两型在嵌入空间上相等迫使取等；谱演算遂给 C_lambda2 f=t f。

但 f 支撑在 (0,lambda1)，经 lambda2 对应的 (5) 变换后，在 (0,ln(lambda2/lambda1)) 消失，与引理矛盾。对 −C 同理，故 (10) 成立，允许重数，无须单本征值假设。

**定理 T9。** 对每个 j≥1：
\[
\lambda\longmapsto\mu_j(\lambda)
\text{ is continuous and strictly increasing on }(0,\infty),
\quad
\lim_{\lambda\downarrow0}\mu_j(\lambda)=0,
\quad
\lim_{\lambda\to\infty}\mu_j(\lambda)=1. \tag{11}
\]

严格性由带符号分支推出：在 lambda1 处选前 j 个非零奇异值，保留其在 C 正／负列中的符号和指标。由 (10)，这 j 个带符号绝对值在 lambda2 处都严格大于 lambda1 处第 j 个绝对值。因此第 j 个奇异值及其平方 mu_j 严格递增；两符号列之间允许交叉。

连续性及零端点如下。固定 Lambda>0，将 C_lambda（0<lambda≤Lambda）视作零延拓后的 P_lambda C_Lambda P_lambda。投影 P_lambda 强连续变化。强收敛的一致有界算子列乘固定紧算子按范数收敛，可由有限秩逼近证明；两侧分别应用，得到范数连续性及 lambda↓0 时趋零。奇异值 min–max 与平方给出 (11) 相应结论。

无穷端点方面，F2 是无穷维空间上的自伴酉算子，正负 1 本征空间至少一个无穷维。在其中选 j 个正交规范向量；P_lambda 截断在其有限维线性包上一致趋于恒等。截断后的 j 维空间上，带符号 Rayleigh 商一致趋于 1。min–max 给至少 j 个奇异值 ≥1−o(1)，收缩上界给出 (11) 末极限。严格性还保证有限 lambda 处 mu_j(lambda)<1。

由连续性、严格性及端点极限，对每个 j,n≥1 恰有一个
\[
\lambda_{j,n}>0\quad\text{such that}\quad
\mu_j(\lambda_{j,n})=2^{-n}. \tag{12}
\]
它们是规范定义的穿越参数，并非已数值求出的常数。置
\[
\mathcal R_n=\{\lambda_{j,n}:j\ge1\},\qquad
\mathcal R=\bigcup_{n\ge1}\mathcal R_n. \tag{13}
\]
这恰是至少含一个正二进本征值的截断参数集，故可数。每个固定 n 层局部有限，因为
\[
\#(\mathcal R_n\cap(0,\Lambda])
\le\lfloor D_\Lambda2^n\rfloor. \tag{14}
\]
若 lambda_(j,n)≤Lambda，单调性给 mu_j(Lambda)≥2^(−n)，audit_two 迫使 j≤D_Lambda2^n。重合只减少不同参数数目。不主张整个并集 R 局部有限或不稠密。

特别地，对 R 外每个 lambda，
\[
\dim\ker(K_\lambda-2^{-n}I)=0\quad\text{for every }n\ge1. \tag{15}
\]
这是下文使用的已证一般位置结论，不是假设。

<a id="5-quantitative-shrinking-windows-and-the-exact-splitting-variables"></a>
## 5. 定量收缩窗口与精确分裂变量

固定 Lambda>0，使用 audit_four 的真实 L_i(Lambda) 及常数
\[
e_0^*=\ln2/\pi+2\beta_0,\quad e_1^*=2\beta_1,\quad
Q_k=\Lambda^2/2+e_0^*(k+1)+e_1^*k(k+1)/2,
\]
其中 beta0、beta1 如 audit_four (15)。任取 0<eta<1/15，记
\[
s_n=2^{-n},\quad w_n=2^{-\eta n},\quad
n_\eta=\max\{1,\lceil2/\eta\rceil\},
\]
\[
\mathfrak e_n=2^{-n}Q_{n+1}
+4^{15/16}\left(\sum_{i=0}^2L_i^{15/16}\right)
2^{-n(1-15\eta)/16}. \tag{16}
\]
则 e_n→0，n≥n_eta 时 w_n≤1/4。在 audit_four (26) 或附录 (C2) 中取 x=1±w_n、sigma=w_n/4，得
\[
|s_nN_\lambda(s_n(1+w_n))-\alpha_\lambda|\le\mathfrak e_n,
\quad
|s_nN_\lambda(s_n(1-w_n))-2\alpha_\lambda|\le\mathfrak e_n.
\tag{17}
\]
两式对 0<lambda≤Lambda 一致。能级上、下方的指标偏移分别为 −1、0，由 Q_(n+1) 控制；每个余量均留在原子同一侧。这是 audit_four 的联合收缩窗推论，不是最优过渡宽度。取 eta=1/30 可得 O_Lambda((n+1)²2^(−n)+2^(−n/32))。

定义规范化真实计数
\[
r_n=s_nN_\lambda(s_n),\qquad
\vartheta_n=s_n\dim\ker(K_\lambda-s_nI),
\]
\[
U_n=s_n\#\{j:s_n<\mu_j\le s_n(1+w_n)\},\quad
V_n=s_n\#\{j:s_n(1-w_n)<\mu_j<s_n\}. \tag{18}
\]
U_n 包含上端点，这是因为 (17) 外计数采用严格不等式。各变量非负，有限计数精确相减给出
\[
|r_n-\alpha_\lambda-U_n|\le\mathfrak e_n,
\qquad
|U_n+\vartheta_n+V_n-\alpha_\lambda|\le2\mathfrak e_n.
\tag{19}
\]
故 limsup vartheta_n≤alpha_lambda。(17)–(19) 将剩余分裂定量化：规范化中心计数为 alpha_lambda 加中心上侧份额，再加消失误差。但 U_n 尚未求值。即使 (15) 给 vartheta_n=0，也仅得 U_n+V_n=alpha_lambda+o(1)。

<a id="6-theorem-t10-the-exact-tie-criterion-and-a-nonvanishing-error-obstruction"></a>
## 6. 定理 T10：精确重合判据与非消失误差障碍

定义与严格计数相容、按周期 1 延拓的候选剖面
\[
\Psi_\lambda(t)=2\alpha_\lambda2^{-t}\ (0<t<1),
\qquad \Psi_\lambda(0)=\alpha_\lambda. \tag{20}
\]
以 H3_(all,1)(lambda) 表示存在周期 1 函数 Phi_lambda 使
\[
\varepsilon N_\lambda(\varepsilon)
-\Phi_\lambda(\log_2(1/\varepsilon))\longrightarrow0
\quad\text{through all }\varepsilon\downarrow0. \tag{21}
\]
这与 audit_four 已证模糊／连续相位定理分开。沿全部阈值取极限意味着 epsilon 的通常一致尾部要求，不只是每个固定相位的极限。

**定理 T10(a)。** 对每个固定实数 lambda>0，
\[
\mathrm{H3}_{\mathrm{all},1}(\lambda)
\quad\Longleftrightarrow\quad
\vartheta_n(\lambda)\longrightarrow\alpha_\lambda. \tag{22}
\]
成立时每个相位均有 Phi_lambda=Psi_lambda。audit_four 的必要条件因此成为等价条件。

**充分性与一致尾部预算。** 令 d_n=|alpha_lambda−vartheta_n|，由 (19) 第二式得 U_n+V_n≤d_n+2e_n。对中心窗 1−w_k≤x≤1+w_k 内阈值 s_k x，严格计数与 (18) 给出：x>1 时，s_k 规范化计数位于外上计数与其加 U_k 之间，距 alpha_lambda 至多 e_k+U_k；x<1 时，位于外下计数减 V_k 与外下计数之间，距 2alpha_lambda 至多 e_k+V_k；x=1 时由 (19)，距 alpha_lambda 至多 e_k+U_k。乘 x≤2 后，相对 (20) 的误差至多 6e_k+2d_k。剖面在中心上、下方精确等于 alpha_lambda x、2alpha_lambda x，未假设跳点连续。

若 epsilon∈[s_n,s_(n−1)] 且位于相邻中心窗之外，置 x=epsilon/s_n，则 1+w_n≤x≤2(1−w_(n−1))。audit_four (C2) 取 sigma=w_n/4，不越过二进原子，相对 alpha_lambda x 的误差至多 2e_n。因此 n≥n_eta+1 时：
\[
\sup_{s_n\le\varepsilon\le s_{n-1}}
|\varepsilon N_\lambda(\varepsilon)-\Psi_\lambda(\log_2(1/\varepsilon))|
\le6\max\{\mathfrak e_{n-1},\mathfrak e_n\}
+2\max\{d_{n-1},d_n\}. \tag{23}
\]
充分性得证。e_n 在截断上限范围内一致，而 d_n 收敛仍是逐点假设，除非另证其一致性。

**必要性及定量障碍。** audit_four 在每个固定 t∈(0,1) 处迫使 (21) 的剖面等于 2alpha_lambda2^(−t)。在每个正中心 s_n 处，选 h_n>0 趋零，使 [s_n(1−h_n),s_n(1+h_n)] 中除可能的 s_n 外无谱值。无论中心是否为本征值，紧性都允许这样选择。两个严格计数精确为 N(s_n) 与 N(s_n)+dim ker(K−s_n I)。

对被迫连续相位值的任意周期 1 延拓 Phi，两阈值处误差为
\[
(1+h_n)(r_n-\alpha_\lambda),\qquad
(1-h_n)(r_n+\vartheta_n-2\alpha_\lambda). \tag{24}
\]
两个极限表达式之差为 alpha_lambda−vartheta_n。audit_two 弱界使 r_n、vartheta_n 有界，因此以 o(1) 代价去掉因子 1±h_n。由 max(|a|,|b|)≥|a−b|/2 得 (2)。故 (21) 必须要求 vartheta_n→alpha_lambda，(19) 随即给 U_n+V_n→0、r_n→alpha_lambda。在 s_n 精确取值迫使 Phi(0)=alpha_lambda，完成必要性与等价证明。证毕。

**定理 T10(b)：已证的一般位置反证。** 对 R 外每个 lambda，由 (15)、(2) 得
\[
\limsup_{\varepsilon\downarrow0}
|\varepsilon N_\lambda(\varepsilon)-\Phi_\lambda(\log_2(1/\varepsilon))|
\ge\alpha_\lambda/2=\lambda^2/4 \tag{25}
\]
适用于既有连续相位剖面的任意周期 1 延拓，因此 (21) 失败。参数范围为 (0,infinity) 中的余可数集，故 Lebesgue 满测度。若未另证某个指定数值参数不属于 R，则不对该参数作非共振断言。

这否定对全部截断、全部阈值普遍成立的周期 1 H3；并不否定已证相位剖面或模糊律。没有精确重合也不单独确定 r_n 或其极限。

<a id="7-how-sparse-could-the-remaining-strong-h3-parameters-be"></a>
## 7. 余下强 H3 参数能有多密集

令 A={lambda>0:H3_(all,1)(lambda) 成立}。(22) 精确刻画 A，但未判定其成员或是否为空。

**定理 T10(c)。** 若 lambda1<lambda2 均属于 A，则
\[
\lambda_2/\lambda_1\ge\sqrt2. \tag{26}
\]
从而
\[
\#(A\cap[\lambda_0,\Lambda])
\le1+\left\lfloor\frac{\ln(\Lambda/\lambda_0)}{\ln\sqrt2}\right\rfloor.
\tag{27}
\]
特别地，乘法宽度严格小于 sqrt(2) 的区间至多包含一个此类参数。不能将这一分离结论用于只要求至少一次二进共振的较大集合 R。

**证明。** 记 alpha_i=lambda_i²/2。若参数属于 A，由 (22)、(19) 得
\[
s_nN_{\lambda_i}(s_n)\to\alpha_i,\qquad
s_n\dim\ker(K_{\lambda_i}-s_n I)\to\alpha_i.
\]
精确本征值 s_n 占据从 N_(lambda_i)(s_n)+1 到 N_(lambda_i)(s_n)+dim ker(K_(lambda_i)−s_n I) 的连续指标块；指标乘 s_n 后，两端趋于 alpha_i、2alpha_i。

若 alpha2<2alpha1，取 alpha2<z<2alpha1。因 alpha1<alpha2，z 严格位于两个极限重合块内部。充分大 n 时，j_n=floor(z2^n) 属于两个实际指标块，故 mu_(j_n)(lambda1)=mu_(j_n)(lambda2)=2^(−n)，与 T9 严格单调性矛盾。于是 alpha2≥2alpha1，得到 (26)。对有限多个参数排序并连乘比值得 (27)；紧区间内无穷聚集也违反 (26)，故计数有限。证毕。

该定理不依赖未证单性或解析一般位置，排除了在任意非空开区间的每个截断上成立强 H3 的可能；但未定位可能的孤立参数，也未在其中任何一个处证明 (1)。

<a id="8-exact-center-energy-interface-and-the-residual-problem"></a>
## 8. 精确中心能量接口与余下问题

audit_four 已证明，包括二进中心在内：
\[
J_\lambda(s_n)-c_\lambda n\ln2=b_\lambda-\alpha_\lambda+o(1),
\quad J_\lambda(\varepsilon)=\operatorname{Tr}(K_\lambda-\varepsilon)_+.
\]
用原恒等式 T_lambda(epsilon)=J_lambda(epsilon)+epsilon N_lambda(epsilon) 及 (19)，得
\[
T_\lambda(s_n)-c_\lambda n\ln2=b_\lambda+U_n+o(1). \tag{28}
\]
在正参数紧区间上，有效误差为 e_n 加 audit_four 附录 (D3)–(D4) 在 epsilon=s_n 处的误差。这是联系未定上侧份额的推论，不是重证或靠加强假设升级原有限部分定理。

实际未定量是 (18) 中 U_n(lambda)，V_n、vartheta_n 则补全分裂恒等式。R 外每个 n 的 vartheta_n 精确为零，但 U_n+V_n→alpha_lambda 不决定质量在哪一侧。R 内，个别重合及 (1) 的渐近饱和均未分类。lambda 的严格单调性不提供导数下界，也不蕴含固定截断处本征值简单。

audit_four 迹类比较控制 (17)，却不控制 U_n−V_n 的符号或更细谱距离。本次记录未构造具有已证带符号极限的有效谱簇 Schur 算子，也未假设原粗核族关于 lambda 解析。要对每个截断求出精确中心／内窗过渡，仍需实际带符号机制或更强的原对象论证。

**状态：** T9/T10 在所列量词内为完整作者自查证明。B3 保持 `partially_proved`：共振可数集外的无约束周期 1 H3 已被否定，可能成立参数相互分离，但成员性及真实中心分裂未定。audit_one–audit_four 的等级和既有有限部分结论保留。不主张 B0 完成、B4–B7 结果、O2/NX/RH 进展或独立复核。

<a id="sources-and-reuse-boundary"></a>
## 来源与复用边界

- **[S1]** 原 `SB-Research-plan.md`，原 blob `385528282ceb58e499bf45513e171a069f090be1`。该轮任务指定强跳点问题；历史版本由稿首固定提交追溯，原研究记录未重写提案。
- **[S2]** [audit_one T1/T2](sb-b1-euler-channels.md)：实、紧、带符号的精确压缩，范数收敛有限核及无穷非零谱；[audit_two T4](sb-b2-critical-ideal.md)：一致弱界。均待审。T9 无缺口与严格截断论证由本文给出，不归于这些来源。
- **[S3]** [audit_four T7/T8](sb-b3-dyadic-fine-law.md)及[附录](sb-b3-dyadic-appendix.md)，特别是 (26)、附录 (C2) 与严格阈值约定。T10 消费其真实谱律及常数，不升级复核等级。
- **[S4]** [来源依赖](../evidence/sb-b3-jump-source-dependencies.md)、[误差预算](../evidence/sb-b3-jump-error-budget.md)、[验收矩阵](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/sb/evidence/sb-b3-jump-acceptance-matrix.md)、[作者自查](../reviews/sb-b3-jump-author-check.md)。外部检索仅作背景；不以专门 Hankel 重数、解析扰动或逆谱定理为前提，也不作全球优先权声明。
