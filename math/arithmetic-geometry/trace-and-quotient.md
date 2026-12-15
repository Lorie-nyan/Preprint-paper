# 迹、退化商与谱保留

本文区分三个操作：由正半定型形成 Hilbert 商、将群表示积分成算子、把原谱迹传到商空间。第一个操作不保证后两个操作保留全部信息。下列 F01–F06 保存一般定理的完整假设和证明；其中用于实际算术对象的正型、轨道连续性、迹理想比较或零点向量模块仍须另证。

固定有限重集的离散迹计算另见[重数与分歧扇区](proofs/discrete-trace.md)；不定号型的完整线性代数证明见[有限负惯性指数](proofs/indefinite-forms.md)。这两组独立结果不等于完整 Weil 正性。

整理沿用原稿的数学断言与审查边界，不构成新的独立数学复核。精确来源、原行段和指纹见 [sources.json](sources.json)。


## 对象与归一化

### HYP：共同对象、规范与不同类型

取原论文的正作用约定：

\[
G=C_{\mathbb Q},\qquad \nu(u)=|u|>0,\qquad
G^1=\ker\nu,\qquad \nu(a_t)=e^t.
\]

\(G\) 为第二可数、局部紧的阿贝尔群，\(G^1\) 紧。固定与 CCM 谱迹相同的乘法 Haar 测度 \(d^\times u\)；反演保持此测度。\(a_t\) 是论文 p.9 指定的连续 norm flow。Hermitian 型第一变量线性、第二变量共轭线性。复指数 \(\nu(u)^s\) 使用实数 \(\log\nu(u)\)。

\[
\begin{aligned}
(f\star g)(u)&=\int_G f(v)g(v^{-1}u)\,d^\times v,\\
f^\sharp(u)&=\nu(u)^{-1}\overline{f(u^{-1})},\\
\widehat f(\widetilde\chi,s)&=
 \int_G f(u)\widetilde\chi(u)\nu(u)^s\,d^\times u.
\end{aligned}
\]

正作用下实际谱扇区的 norm flow 为 \(e^{t(\rho I+N_\rho)}\)，归一化作用为 \(U(u)=\nu(u)^{-1/2}\vartheta(u)\)。audit_twenty_seven 极化记录用逆作用，必须同时转换指数、协变乘子、半密度、紧角色和测试函数；完整字典复用规范审计 N02–N03，不把 \(+\rho\) 与 \(u^{-\rho}\) 混写。

| 对象 | 类型与本稿用途 | 不能替代的对象或事实 |
|---|---|---|
| \(E\) | 当需要原迹时，指已指定的完整 bornological CCM 表示及其具名核理想；F01 单独只需代数向量域 | 任意 \(L^2\) 承载、尚未构造的 Picard 内部相对上同调 |
| \(D\subset E\) | 原作用不变的复向量域；实际应用要求其与目标原承载、型和积分作用的比较 | 原拓扑中稠密不等于型完成一致，也不等于生成元 core |
| \(B_0:D\times D\to\mathbb C\) | 有限、Hermitian、正半定的**向量型**；存在性作为前件 | 仅在测试函数上定义的 \(B_{\rm test}\)、有限 cutoff 数值、函数方程 |
| \(N\subset D\) 与 \(H_{B_0}\) | \(N=\operatorname{rad}B_0\)；\(H_{B_0}\) 是 \(D/N\) 的型范数完成 | 关系空间 \(R\)、测试型的根空间或未经定义的 \(E/\operatorname{rad}B_0\) |
| \(\mathcal A_0=\mathbf S(G)\) | CCM 的 full strong-Schwartz 测试代数，卷积与 sharp 稳定；完整角色/谱迹的范围 | 仅一个有限窗口、单个角色的局部 pilot 或任意未指定的测试族 |
| \(\operatorname{Tr}_E\) | 指定原核理想上的迹；其连续性及原表示由现行来源给定或另作假设 | 商后 \(\operatorname{Tr}_{H_{B_0}}\) 或所有端同态的“核迹” |

原论文 (30) 的 \(B_{\rm test}(f,g)=\operatorname{Tr}_E\vartheta(f\star g^\sharp)\) 是测试函数型。其全域正性已是 CCM 的 RH 判据；测试型的 GNS 完成尚无已证映射识别为原上同调向量域的根空间商完成。本稿复用 M01/M03 的背景，不重复 Prop 3.2 的文献证明，也不从测试型偷渡 \(B_0\)。


## 商完成、保迹判据及反例

### F01：正半定向量型的商完成与积分伴随

**CLAIM / HYP。** 设 \(D\) 带 \(G\) 的线性表示 \(\vartheta\)，\(B_0\) 为有限正半定 Hermitian 型，且对所有 \(u\in G\)、\(x,y\in D\) 有原文 (20)：

\[
B_0(\vartheta(u)x,y)=\nu(u)B_0(x,\vartheta(u^{-1})y).
\]

再假设原文 (21)：对每个 \(x\in D\)，\(u\mapsto\nu(u)^{-1/2}\vartheta(u)x\) 在半范数 \(\|x\|_{B_0}=B_0(x,x)^{1/2}\) 下连续。令

\[
N=\{x:B_0(x,x)=0\},\quad
q:D\longrightarrow H_{B_0}:=\overline{D/N}^{\|\cdot\|_{B_0}}.
\]

则 \(N=\operatorname{rad}B_0\) 且不变，\(D/N\) 为前 Hilbert 空间。公式 \(U(u)q x=\nu(u)^{-1/2}q\vartheta(u)x\) 唯一延拓为强连续幺正表示，并有 \(U(u)^*=U(u^{-1})\)。

对可测 \(f\) 满足

\[
\|f\|_{1,1/2}:=\int_G |f(u)|\nu(u)^{1/2}\,d^\times u<\infty,
\]

逐向量 Bochner 积分

\[
\Pi_{B_0}(f)\xi=
\int_G f(u)\nu(u)^{1/2}U(u)\xi\,d^\times u
\]

给出处处定义的有界算子，\(\|\Pi_{B_0}(f)\|\le\|f\|_{1,1/2}\)。带此范数、卷积与 sharp 的空间为 Banach 星代数，且

\[
\begin{aligned}
\|f^\sharp\|_{1,1/2}&=\|f\|_{1,1/2},\\
\Pi_{B_0}(f)^*&=\Pi_{B_0}(f^\sharp),\\
\Pi_{B_0}(f\star g)&=\Pi_{B_0}(f)\Pi_{B_0}(g),\\
\Pi_{B_0}(f\star f^\sharp)&=
\Pi_{B_0}(f)\Pi_{B_0}(f)^*\ge0.
\end{aligned}
\]

**证明。** 正性应用于 \(x+zy\) 并在复标量 z 上取极小；\(B_0(y,y)=0\) 时用极限，得到原文 (44)：

\[
|B_0(x,y)|^2\le B_0(x,x)B_0(y,y).
\]

所以零自配对等价于对所有 y 配对为零，N 正是根空间，商型正定。在协变式中取 \(y=\vartheta(u)x\)，得到

\[
B_0(\vartheta(u)x,\vartheta(u)x)=\nu(u)B_0(x,x).
\]

故 N 不变，归一化作用在商上等距；逆作用给逆算子，因而完成上幺正。协变式也给伴随关系。对完成中的 \(\xi\) 及逼近它的 \(q x\)，原证使用

\[
\|U(u)\xi-\xi\|
\le2\|\xi-qx\|+\|U(u)qx-qx\|
\]

从稠密商域的轨道连续性推出完成上的强连续性。第二可数性使每个连续轨道具有可分值域；结合可测 f，逐向量被积函数强可测，范数由可积函数 \(|f|\nu^{1/2}\|\xi\|\) 支配，Bochner 积分及算子范数界成立。这里没有要求 \(u\mapsto U(u)\) 在算子范数下连续或可积。

完成上记 \(\vartheta_H(u)=\nu(u)^{1/2}U(u)\)。在矩阵系数上取伴随，用 \(\vartheta_H(u)^*=\nu(u)\vartheta_H(u^{-1})\) 及 Haar 反演不变性，原证 pp.13–14 给

\[
\begin{aligned}
\Pi_{B_0}(f)^*
&=\int_G\overline{f(u)}\nu(u)\vartheta_H(u^{-1})\,d^\times u\\
&=\int_G\nu(v)^{-1}\overline{f(v^{-1})}\vartheta_H(v)\,d^\times v
=\Pi_{B_0}(f^\sharp).
\end{aligned}
\]

这是逐向量积分的弱算子等式。权 \(\nu^{1/2}\) 乘法性、Haar 左不变性及支配 Fubini 同时给卷积范数估计和表示的乘法性；反演换元给 sharp 等范数。取 \(g=f^\sharp\) 即得最后的正算子公式。Banach 完备性采用该加权 \(L^1\) 的完备性，与原证的范数估计配套。

**边界。** 本论证没有构造 \(B_0\)，也没有证明 \(H_{B_0}\ne0\)、原谱保留、迹类或两迹相等。\(B_0=0\) 时完成就是零空间。原拓扑中型的联合连续性加原作用强连续性只是验证轨道条件的一条充分路径；有限 cutoff 正性不提供共同有限且与 cutoff 无关的型极限。若 \(D\ne E\)，型完成与预期 \(E\) 极化的 form-core 比较仍须单独证明。

### F02：闭生成元与形式域

**CLAIM / 原证范围。** 令 \(U_t=U(a_t)\)。F01 给强连续幺正群，Stone 背景给唯一闭斜自伴 K，\(U_t=e^{tK}\)。若 \(D_0\subset H_{B_0}\) 是稠密、不变的可微向量域，\(\Theta_0\) 是**该完成上** \(\vartheta_H(a_t)\) 的形式导数，则原文 (47) 为

\[
\Theta_0-\tfrac12 I\subset K,\qquad
\Theta_0^*\supset I-\Theta_0.
\]

**证明。** 在 \(D_0\) 上对 \(U_t=e^{-t/2}\vartheta_H(a_t)\) 求导，得到 \(Kx=(\Theta_0-\tfrac12 I)x\)。K 斜自伴，故其限制斜对称；取伴随给第二个包含关系。导数必须在 Hilbert 范数下存在，原 E 拓扑中的形式导数没有未经比较就变成此导数。

原 PDF p.14 的等式带**闭包横线**：

\[
\overline{\Theta_0-\tfrac12 I}=K.
\]

这需要 \(D_0\) 对 K 的图范数为 core；不是声称原限制算子的定义域已经等于 \(\operatorname{Dom}K\)。分页文本抽取会漏掉该横线，本稿以渲染页为准。

**暂缓。** 原文另提解析向量和 smoothing/core-generating 测试族两条充分路径，但没有给精确工具出处及全部域条件。按 S14 的来源边界，只保留其为待核方案，不采用它们证明实际 core，也不增加新 core 引理。直接由群作用取得 U 与 K 不需要先证明 \(D_0\) 为 core；若要识别所指定微分算子的闭包，则必须完成这项额外比较。

### F03：共同有限秩近似的保迹充分判据

**CLAIM / HYP。** 固定 \(f\in\mathcal A_0\)。设原算子 \(\vartheta_E(f)\) 属指定原核理想 \(\mathfrak I(E)\)，该理想上的 \(\operatorname{Tr}_E\) 连续。设有连续有限秩 \(F_{f,n}:E\to E\)，同时保持 D 与 N，并满足原 Prop 3.4 的全部条件：

1. \(F_{f,n}\to\vartheta_E(f)\) **在指定原理想拓扑中**收敛。
2. 下降算子延拓为完成上有界有限秩 \(\overline F_{f,n}\)，满足原 (48)
   \[
   \overline F_{f,n}q x=q F_{f,n}x\quad(x\in D),
   \]
   且在 Hilbert 迹范数 \(\|\cdot\|_1\) 下为 Cauchy；同时**强收敛到 F01 的既定积分算子** \(\Pi_{B_0}(f)\)。
3. 每个有限阶段均满足原 (49)
   \[
   \operatorname{Tr}_E F_{f,n}
   =\operatorname{Tr}_{H_{B_0}}\overline F_{f,n}.
   \]

则 \(\Pi_{B_0}(f)\in\mathcal L^1(H_{B_0})\)，并且

\[
\operatorname{Tr}_E\vartheta_E(f)
=\operatorname{Tr}_{H_{B_0}}\Pi_{B_0}(f).
\]

**证明。** Hilbert 迹范数完备性给 \(T\in\mathcal L^1(H_{B_0})\)，使 \(\overline F_{f,n}\to T\) 于迹范数。因 \(\|A\|\le\|A\|_1\)，也在算子范数及强拓扑中收敛；与条件2中的强极限唯一性比较，得 \(T=\Pi_{B_0}(f)\)。再用 \(|\operatorname{Tr}A|\le\|A\|_1\)、原迹连续性及条件3，得到

\[
\begin{aligned}
\operatorname{Tr}_E\vartheta_E(f)
&=\lim_n\operatorname{Tr}_E F_{f,n}\\
&=\lim_n\operatorname{Tr}_{H_{B_0}}\overline F_{f,n}\\
&=\operatorname{Tr}_{H_{B_0}}\Pi_{B_0}(f).
\end{aligned}
\]

**边界与复核。** 保持 D/N 和 intertwining 不自动给条件3；其可能删去的迹正是 F05 的反例。原理想收敛与 Hilbert 迹范数收敛是两项条件；标量迹收敛、强算子收敛、两端各自迹类都不替代它们。若只对一个 f 验证本判据，结论只对该 f；完整终端迹目标要求相应的整个测试范围。

原文的另一方案仅为工作清单：当 \(D=E\) 时，须有严格不变正合列 \(0\to N\to E\to E/N\to0\)、原核理想下降稳定、迹可加、根空间表示零迹及从 \(E/N\) 到 Hilbert 完成的保迹比较。Meyer T2.5 的原范畴迹可加性不补出最后这项跨完成接口；本稿不把该清单当作另一条已实施证明。

### F04：离线扇区的删除与线上商的半单性

**CLAIM / HYP。** 假设 F01。若 \(x\in D\) 是**实际向量**，满足 \(\vartheta(a_t)x=e^{\rho t}x\)，则

\[
\operatorname{Re}\rho\ne\tfrac12\quad\Longrightarrow\quad x\in N.
\]

更一般，若实际有限维不变扇区 \(W\subset D\) 的 norm-flow 生成元为 \(\rho I+N_\rho\)，\(N_\rho\) 幂零，则离线时 \(q(W)=0\)；线上存活像 \(q(W)\) 的作用半单。若 \(q|_W\) 单射，则 \(N_\rho=0\)。这里只对给定扇区及其像陈述，不预设所有谱参数都有这样的 W。

**证明。** 精确范数缩放和实际本征作用给原 (52)：

\[
e^{2t\operatorname{Re}\rho}B_0(x,x)=e^t B_0(x,x)\quad(t\in\mathbb R).
\]

离线时只能有 \(B_0(x,x)=0\)，Cauchy–Schwarz 再给 \(x\in\operatorname{rad}B_0\)。

对广义扇区，\(q(W)\) 是完成中有限维不变子空间，商的核由 N 的不变性保持。其归一化生成元的唯一广义特征值是 \(\rho-\tfrac12\)，幂零部分是 \(N_\rho\) 的诱导。该有限维幺正作用的生成元斜 Hermitian，可对角化且特征值纯虚：离线非零像不可能；线上诱导幂零部分为零。若 q 单射，原 \(N_\rho\) 自身为零。这是原证的有限维论证，不要求证明整体 K 的点谱分解。

**边界。** \(q(W)\ne0\) 只保留参数；\(W\cap N=0\) 才完整保留该模块。商后半单不推出原表示半单，更不推出零点单重。即使完整模块保留且半单，仍可有维数大于1的标量扇区；只有另证重数/Jordan 对应后才能讨论零点的单重性。相关正式 `OPEN` 保持原状态。

### F05：二维不忠实极化反例

**CLAIM / HYP。** 原 Obs 3.6 取 \(\rho\in\mathbb C\)、\(\gamma\in\mathbb R\)，\(\operatorname{Re}\rho\ne\tfrac12\)。令 \(D=E=\mathbb C e_{\rm off}\oplus\mathbb C e_{\rm crit}\)，通常有限维拓扑，

\[
\vartheta(u)=
\begin{pmatrix}\nu(u)^\rho&0\\0&\nu(u)^{1/2+i\gamma}\end{pmatrix},
\qquad
B_0(x,y)=x_2\overline{y_2}.
\]

则型正半定、Hermitian、满足相同协变和轨道连续性，\(N=\mathbb C e_{\rm off}\)。完成为 \(\mathbb C\)，q 取第二坐标，归一化商作用为连续幺正字符 \(\nu(u)^{i\gamma}\)。

**证明。** 正半定性由 \(B_0(x,x)=|x_2|^2\) 立即给出；零自配对与所有配对为零均等价于 \(x_2=0\)。第一坐标任意不改变此型。协变式的两边分别为

\[
\begin{aligned}
B_0(\vartheta(u)x,y)&=
\nu(u)^{1/2+i\gamma}x_2\overline{y_2},\\
\nu(u)B_0(x,\vartheta(u^{-1})y)&=
\nu(u)\overline{\nu(u)^{-1/2-i\gamma}}x_2\overline{y_2}
=\nu(u)^{1/2+i\gamma}x_2\overline{y_2}.
\end{aligned}
\]

所以权和共轭确实一致；半范数轨道连续由第二坐标连续字符给出。商上去半密度后的模长为1，原离线坐标则完全落入根空间。

对 \(f\in\mathcal A_0\)（或光滑紧支测试函数），其两项 Mellin 积分存在。两端积分算子**逐一**为

\[
\vartheta_E(f)=
\begin{pmatrix}\widehat f(\rho)&0\\0&\widehat f(1/2+i\gamma)\end{pmatrix},
\qquad
\Pi_{B_0}(f)=\widehat f(1/2+i\gamma)\,I_{\mathbb C}.
\]

二者均有限秩，故属于各自有限维迹理想；逐项取迹给原 (55)：

\[
\begin{aligned}
\operatorname{Tr}_E\vartheta_E(f)
&=\widehat f(\rho)+\widehat f(1/2+i\gamma),\\
\operatorname{Tr}_{H_{B_0}}\Pi_{B_0}(f)
&=\widehat f(1/2+i\gamma).
\end{aligned}
\]

差正是被删除扇区的 \(\widehat f(\rho)\)，不是完整测试代数上的零分布。原文“所有积分算子有限秩”是在积分已定义的测试范围内说的；不能扩大为任意加权 \(L^1\) 函数在离线原表示上均可积。

**准确否定对象。** 该模型否定“正半定＋协变＋商后强连续幺正＋两端理想成员资格自动推出精确保迹或谱忠实”。它不构造 zeta 的离线零点，不否定实际 \(B_0\) 的可能存在，也不否定满足 F03 全部额外条件的判据。取零型得到零完成是原文指出的极端边界，不能用商后幺正的空洞成立来证明信息保留。

### F06：两条分开的条件 RH 终点

**共同 HYP。** 采用原 CCM 的完整承载与无条件谱迹，而非预先筛选的临界线部分；假设已在同一原表示的不变向量域 D 上构造 F01 的正型、协变和半范数轨道连续性。以下前件均未在目标模型实现。

两条形式蕴含本身不额外要求 D=E：迹路线以完整原迹的等式为前件，谱路线以全部实际扇区位于 D 且有非零像为前件。若实际型从上层关系商构造，须先验证 F07 的下降；若进一步要求完成就是 Prop 3.1 所指定的整个 E 的极化，则还要 D=E 或相应 form-core 比较。这些强目标的比较任务与两条蕴含的逻辑前件分别记录，不把它们当作 Thm 3.7 新增的必要条件。

#### F06-T：精确保迹路线

**附加 HYP。** 对 CCM 全角色 Weil 判据中的每个 \(f\in\mathcal A_0\)，\(\Pi_{B_0}(f\star f^\sharp)\) 为 Hilbert 迹类，且原论文 (24) 的精确迹等式在 full \(\mathcal A_0\) 上成立：

\[
\operatorname{Tr}_{H_{B_0}}\Pi_{B_0}(h)
=\operatorname{Tr}_E\vartheta_E(h)
=\sum_\chi\sum_{L(\widetilde\chi,\rho)=0}
m_{\chi,\rho}\widehat h(\widetilde\chi,\rho).
\]

保留原文的完整等式目标；并不把 F03 的序列已存在或每个 \(\Pi(f)\) 迹类默认为已证。执行原论文 (23) 的积分 intertwining 是同一原表示到所选商的实际比较要求，单列在 F07。

**证明。** 取 \(h=f\star f^\sharp\)，用精确保迹及 F01 的积分伴随得到

\[
Q_W(f)
=\operatorname{Tr}_E\vartheta_E(f\star f^\sharp)
=\operatorname{Tr}_{H_{B_0}}
\bigl(\Pi_{B_0}(f)\Pi_{B_0}(f)^*\bigr)\ge0.
\]

最后是正迹类算子的非负迹。引用 `CCM07-P6.2` `THM` 的 P6.2/C6.3，即得该完整表示所承载的全部 Grössencharacter L 函数 RH，包含 trivial-character 的 zeta RH。采用的是全角色文献判据；不能把本稿改成只验一个有限族测试函数后给相同结论。

**尚未实现的蕴含输入。** 同一原表示不变 D 上的实际正向量型、精确协变与轨道连续性；所需商后迹类；full 测试范围精确保迹。若实施 Prop 3.1 的完整忠实极化目标，另核原 (23) 的积分 intertwining，以及所采用的关系下降/型域比较。原核型谱迹本身已给，但其余项不能由它推出。此路线不以实际逐零点向量模块为必需前件，不能强行附加另一条路线的模块要求，也不能据此结清点谱缺口。

#### F06-S：实际参数保留路线

**附加 HYP。** 对每个原谱迹参数 \((\chi,\rho)\)，有指定的**实际非零**有限维可微 norm-flow 扇区 \(W_{\chi,\rho}\subset D\)，norm flow 为 \(\exp(t(\rho I+N_{\chi,\rho}))\)，对应紧角色为 \(\chi\)，并满足原 (25)：

\[
q(W_{\chi,\rho})\ne0.
\]

这是额外前件；对偶本征泛函、原迹中出现参数、或临界线上的自选模型都不提供它。原 Prop 3.1 的最强目标另要求完整根模块的代数长度为 \(m_{\chi,\rho}\)；仅推出临界线时不需要先要求此强重数/Jordan 识别。

**证明。** 若某个 \(\rho\) 离线，F04 将整个 \(W_{\chi,\rho}\) 送为零，与参数保留矛盾。因此每个非平凡零点满足 \(\operatorname{Re}\rho=1/2\)，得到所覆盖全部 L 函数的 RH。若另假设原 (26) 的强条件

\[
W_{\chi,\rho}\cap N=0,
\]

则 F04 还给该实际完整保留模块的半单性；不据此宣布零点单重。

**尚未实现的蕴含输入。** 同一原表示不变 D 上的实际正向量型、精确协变与轨道连续性；D 中每个零点的实际有限维可微模块；每个模块商后非零。`UNVER-CCM07-POINT-SPECTRUM` `OPEN` 表明现有谱迹未给向量实现，本路线还要求显示的广义扇区及其保留。若型从上层构造或要求整个 E 的预期极化，再核相应关系下降/型域比较；只有最强目标才增加长度/Jordan 识别和整模块单射。此路线不需要先证明跨完成精确保迹，不能把迹路线条件并入其最弱充分前件。

**两路线的强度。** 原 Prop 3.1 把迹忠实与模块忠实合取，是最强终端目标；Thm 3.7 分成两个各自充分的前件包。full 精确保迹是字符/迹分布层面的陈述，不自行保留 Jordan 结构；每扇区非零像保留参数，整扇区单射保留完整模块。本文没有加入两种忠实性互相推出的命题。

## 有限型迹的另一种对象

有限型截断的标量有限部在不同平均 profile 下相差恒等点评价方向。该分布意义结论与普通算子迹范数收敛分别成立：原始截断的迹可线性发散，减去标量异常也不自动指定算子 counterterm。完整证明见[有限型迹异常](proofs/finite-type-trace-anomaly.md) T1–T7。

[相对比较](proofs/relative-comparison.md)进一步区分有限位的开集限制、所定义的限制像代数、给定完成化后的 chain/cochain cone，以及全局 cyclic-module 分离余核。全局 idele 集合不是 adele 空间的普通开集；这一反例只否定直接套用普通开对切除的论证。

F06 的两个条件终点继续保留各自的开放输入。正半定商上的半单性、原表示的半单性与零点单重性是三个不同断言；这里没有证明八份旧提取稿已完成正性，也没有把它们组合成新的 RH 证明。
