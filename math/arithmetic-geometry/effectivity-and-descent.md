# 有效性、族指标与下降

有效性问题先要指定除子类、度、截面和等变群。一个数值 Euler 指标为正，不自动给不变截面；纤维上有截面，也不自动给全局截面或 projective choice。本稿先保留有限群和族的完整反例，再给固定解析环带的秩一下降及标准 Cartier 除子片段。

经典有限型与松弛 Picard 对象的独立计算见[有效性阈值](proofs/effectivity-thresholds.md)。实二次域的弧覆盖及判别式一致下界见[实二次域有效性](proofs/real-quadratic-effectivity.md)，包括原来遗漏的 Burgess/Siegel 依赖和不可有效常数范围。它们不提供算术对应的正性，也不把一个有限阈值认作零点数据。

数学状态沿用精确原命题；本次整理不新增独立复核。来源见 [sources.json](sources.json)。


## 有限群与族的对象

### HYP：基底、群作用与射影约定

固定有限常群 \(H\)，局部 Noetherian 基底 \(T\)，\(|H|\in\mathcal O_T^\times\)。\(H\) 在 \(T\) 上作用平凡，在 \(C\) 上的作用位于 \(T\) 之上；\(\pi:C\to T\) proper smooth，几何纤维为连通 genus-\(g\) 曲线，\(L\) 为 H-linearized 线丛，纤维次数恒为整数 \(d\)。需高次数的段落另要求 \(d>2g-2\)。这些是具体几何假设，不是“某种 RR 类比”的同义词。

取

\[
\mathbb P_{\rm quot}(E)=\operatorname{Proj}_T\operatorname{Sym}E,
\qquad \mathbb P_{\rm lines}(E)=\mathbb P_{\rm quot}(E^\vee).
\]

前者代表 rank-one quotients，后者代表 locally direct-summand line subbundles。\(\pi_*\mathcal O_{\mathbb P_{\rm quot}(E)}(1)=E\)。评价“在每个几何纤维非零”指限制后不是零截面，允许在该曲线的一些点有零；不要求沿整条曲线处处不消失。

### DEP / SOURCE

| 输入 | 精确来源与使用范围 |
|---|---|
| 原论文 Thm 7.9 / Obs 7.10 / Prop 7.11，pp.46–48 | EI01–EI06 原证；三种反例所否定的对象分别保留 |
| S10：EGA III₂ 6.10.5，印刷 pp.41–42 / PDF40–41；7.7.5，pp.67–69 / PDF66–68 | 有限复形及 base-change 输入；不将 equivariant perfection/Tor amplitude 全归在 7.7.5 一句之下 |
| S11：[Stacks 0A1H](https://stacks.math.columbia.edu/tag/0A1H)，Lemma 36.30.1 | finite presentation，perfect 输入，有限表示且基底平坦、proper support 的复形：perfect pushforward 与 arbitrary derived base change |
| S11：[Stacks 0BS6](https://stacks.math.columbia.edu/tag/0BS6)，Lemma 53.5.2 | proper 曲线的 RR/duality；在本文 smooth connected 纤维上作高次数消失输入 |
| S11：[Stacks 062Y](https://stacks.math.columbia.edu/tag/062Y)，Lemma 31.19.9(3) | flat、locally finite presentation 的族，locally principal 零概形及 fiber Cartier 条件；不由任意 coherent ideal 自动推出 |
| S11：[Stacks 01OA](https://stacks.math.columbia.edu/tag/01OA)，§27.21 | projective-bundle quotient 模性质；lines 需用对偶 |
| S17：[Hatcher, Vector Bundles & K-Theory](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf)，作者版 2.2 | Prop 3.10：印刷 p.86 / PDF90；Prop 3.13(e)：pp.91–92 / PDF95–96；Prop 3.14：pp.92–93 / PDF96–97。只复用实线丛分类、非零截面/Euler 障碍及球面 Euler 类 |
| `B-NO-MEASURABLE-THETA` `THM`，现行更正 | 现有点态有效性/0–1 律边界采用引用；0–1 律不排除零测 theta，不作为全部族有效性不可能的理由 |

来源哈希及此稿准入见 [source-verification.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/source-verification.md)，字典 N12 与本区更正见 [corrections.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/corrections.md)。S17 是原提取稿补核的标准辅助来源；没有重证 Hatcher 的定理，也不把它记作原论文的新发现。


## 指标、截面和下降的区别

### EI01：有限群曲线族的等变 perfect 指标

**陈述 / 原文。** Thm 7.9，pp.46–47，(160)–(162)。在 HYP 下，\(R\pi_*L\) 是 H-equivariant perfect complex，Tor amplitude 为 \([0,1]\)。定义

\[
\operatorname{Ind}_H(L)=[R\pi_*L]\in K_0^H(T)
=K_0(\operatorname{Perf}([T/H])).
\]

Cartan 映射到 coherent G-theory 后有

\[
c_H(\operatorname{Ind}_H(L))=[\pi_*L]-[R^1\pi_*L]
\in G_0^H(T).
\]

perfect complex 的 K-class 与 coherent cohomology 的交替和位于不同群；基底不必 regular，不能未经 Cartan 映射就把它们当相同表达式。一般次数下，两个 cohomology sheaves 不保证各自局部自由。

**原证提取及来源核对。** 在基底的仿射开集上，EGA finite-complex/base-change 给 cohomology 的有限复形模型。本文中 \(\pi\) 平坦且有限表示，\(L\) 局部自由、对 \(T\) 平坦，支撑 proper；S11 的 perfect pushforward 也可直接核其 underlying perfect 性及 derived base change。对几何纤维，线丛 cohomology 只在度 0、1；将这一 fiber amplitude 判据应用于已 perfect 的复形才得 Tor amplitude \([0,1]\)，不是只看普通 \(R^i\pi_*\) 的消失便跳到 Tor 结论。

线性化使这些推送具有函子性的 H-equivariant 结构，即在 \([T/H]\) 上下降。perfect 性与 amplitude 可沿 atlas 拉回核对；这里 \(H\) 是实际有限常群，线性化的 cocycle 已包含在假设中。EGA 本身不替本论文提供 C1 的群作用/复形，只为这个已指定曲线族提供标准输入。

**高次数原证。** 对每个几何纤维，Serre duality 给

\[
H^1(C_t,L_t)\simeq
H^0(C_t,\omega_{C_t}\otimes L_t^{-1})^\vee=0,
\quad \deg(\omega_{C_t}\otimes L_t^{-1})=2g-2-d<0.
\]

应用 base change 得 \(R^1\pi_*L=0\)，\(E=\pi_*L\) 局部自由且 arbitrary base change 兼容。纤维 RR 给其 rank 为 \(d+1-g\)，从而 \(\operatorname{Ind}_H(L)=[E]\)。不额外假设这个 rank 正：例如 genus 零、\(d=-1\) 仍满足高次数不等式却给 rank 零；后续 existence 需另核平凡等型。

**Reynolds 原证。**

\[
e_H=|H|^{-1}\sum_{h\in H}h,\qquad e_H^2=e_H,
\qquad E^H=\operatorname{im}(e_H).
\]

群阶可逆使 invariants 为 exact direct-summand functor。对局部自由 \(E\)，像为局部自由，idempotent 的分解可作任意 base change。对几何点，完整等变指标的平凡表示系数为

\[
\langle\operatorname{Ind}_H(L_t),\mathbf1\rangle
=\dim H^0(C_t,L_t)^H-\dim H^1(C_t,L_t)^H.
\]

其严格为正便推出 invariant \(H^0\) 非零；在高次数下它就是 \(\dim H^0(C_t,L_t)^H\)。这只给该几何点上的存在结论，不同时给全基底 line subbundle、evaluation descent 或 trivialization。

### EI02：正数值指标不选平凡等型

**陈述 / 原文。** Obs 7.10，p.47，(163)。取特征不为二的域，\(H=\mathbb Z/2\mathbb Z\) 在 \(\mathbb P^1\) 上平凡作用，给 \(L=\mathcal O\) 符号线性化。此模型满足 genus 零、\(d=0>-2\)、\(H^1=0\)、数值 Euler 数为一，然而

\[
H^0(\mathbb P^1,L)=\operatorname{sgn},\qquad
H^0(\mathbb P^1,L)^H=0.
\]

**证明。** 底线丛的全局截面是一维常数，所指定 linearization 使非平凡群元乘以 \(-1\)。invariant 条件 \(s=-s\) 在二可逆时迫使 \(s=0\)。curve cohomology 的 ordinary 数值没有改变，但完整 H-character 已改变。EI01 并不对此模型承诺 invariant vector，因为平凡等型系数正的前提失败。

**否定对象。** degree、高次数消失、正数值/正规化 Euler 数不推出 invariant section；不否定 EI01 的完整等变指标判据。此反例只需一点基底，不依赖下一节的 gluing 障碍。

### EI03：投射类、相对 Cartier 除子与基底扭转

**陈述 / 原文。** Prop 7.11，pp.47–48，(164)–(166)。沿用 EI01 高次数假设。给定开覆盖 \((U_i)\) 及 invariant \(s_i\in E^H(U_i)\)，其限制在每个几何纤维都是非零 section。若这些向量的 projective classes 粘合，即给定相容的 \(\mathbb P_{\rm lines}(E^H)\) 截面，则得到 line subbundle \(M\hookrightarrow E^H\)；评价

\[
\pi^*M\longrightarrow\pi^*E^H\longrightarrow L
\]

对应于 \(L\otimes\pi^*M^{-1}\) 的截面，产生 H-invariant relative effective Cartier divisor \(D\)，且

\[
\mathcal O_C(D)\simeq L\otimes\pi^*M^{-1}.
\]

反之，给定这种 \(M\) 和逐纤维非零评价，局部生成元的 projective classes 提供上述粘合资料。本判据没有声称只要“随便选出的零除子碰巧相同”就自动得到所有 projective/base-change 数据。

**证明。** 在 \(U_i\) 平凡化 \(M\)。局部生成元在交叠满足 \(m_i=u_{ij}m_j\)，\(u_{ij}\) 为 unit cocycle，评价的局部方程也相差 \(u_{ij}\)；因此零概形粘合。反方向从 \(s_i=u_{ij}s_j\) 的 projective gluing 得到 \(M\) 与其嵌入。纤维向量非零意味着局部可取一个坐标为 unit，故这是 locally direct-summand 的线子丛，而不只是抽象 coherent rank-one 子层。

局部评价方程定义 locally principal 零概形。在 smooth connected 的几何曲线上，非零截面的局部方程是 non-zero-divisor，故零概形在纤维上为 effective Cartier divisor。此处基底可有非约化结构；不能只凭“在纤维为非零”便略去相对平坦性步骤。对 flat、locally finite presentation 的 \(C/T\)，应用 S11 的 062Y(3)，得到整体 relative effective Cartier、方程为 non-zero-divisor 且 quotient 对 \(T\) 平坦。由于 \(M\subset E^H\)，局部评价 invariant，故零概形 H-invariant。

**actual section 的边界。** 该评价天然是扭转线丛的 section。将**这一指定 projective choice**变为实际 \(L\) section，须另提供 \(M\) 的 trivialization；相对 divisor descent 并未包含它。不能据 \(M\) 非平凡宣称 \(L\) 的所有其他可能截面均不存在。若研究要求 principal correction，局部 section/divisor 数据也还须送到真正对应范畴并满足等变性；M46 未解。

### EI04：正秩族指标仍可能没有全局截面

**反例 / 原文。** p.48 第一例。任取域，\(H\) 平凡，取

\[
T=\mathbb P^1,\quad C=\mathbb P^1\times T,\quad
L=\operatorname{pr}_1^*\mathcal O(d)\otimes
\operatorname{pr}_2^*\mathcal O_T(-1),\quad d\ge0.
\]

**证明。** 纤维为 genus 零、degree \(d\) 的线丛，故

\[
R^1\pi_*L=0,\qquad
E=H^0(\mathbb P^1,\mathcal O(d))\otimes\mathcal O_T(-1),
\quad \operatorname{rk}E=d+1>0.
\]

由于 \(H^0(T,\mathcal O_T(-1))=0\)，\(\Gamma(T,E)=\Gamma(C,L)=0\)。另一方面，固定 \(H^0(\mathbb P^1,\mathcal O(d))\) 中一条非零线给出 \(M\simeq\mathcal O_T(-1)\subset E\)。其 evaluation 在每个纤维为非零 section，于是 \(\mathbb P_{\rm lines}(E)\) 有 section，EI03 给相对 divisor；其线丛为 \(L\otimes\pi^*M^{-1}\simeq\operatorname{pr}_1^*\mathcal O(d)\)，并没有得到 \(L\) 的全局截面。

**否定对象。** 真正局部自由、正秩的 index bundle 与 fiberwise section existence，不推出原 \(L\) 的 global section。此例的 projective gluing 可以成功；不能用它证明 projective gluing 必然失败。

### EI05：高次数消失也不保证 line subbundle

**反例 / 原文。** p.48 第二例，(167)。取

\[
T=\operatorname{Spec}\mathbb R[x,y,z]/(x^2+y^2+z^2-1),\qquad
E=\ker\bigl(\mathcal O_T^3\xrightarrow{(x,y,z)}\mathcal O_T\bigr).
\]

行向量有 section \(1\mapsto(x,y,z)\)，故 \(E\) 为 rank-two vector bundle。在实点上的连续实现是 \(TS^2\)。它没有 algebraic locally direct-summand line subbundle。

**证明与外部输入。** 假设存在这样的 \(M\subset E\)，取实点及通常拓扑得连续 tangent line subbundle。S17 Prop 3.10 与 \(H^1(S^2;\mathbb Z/2)=0\) 说明该实线丛平凡；于是其非零生成元给处处非零 tangent vector field。S17 Prop 3.13(e)/3.14 给 \(e(TS^2)=\pm2u\ne0\)，与这种 section 矛盾。只引用这两个标准输入，不重证其分类/Thom 理论。代数向量丛的实点局部平凡化与 locally split injection 提供连续子丛，不能把非 locally split coherent 子层也算作反例所排除的对象。

现在取 \(H\) 平凡，\(C=\mathbb P_{\rm quot}(E)\)，\(L=\mathcal O_C(1)\)。projective-bundle 模性质给

\[
\pi_*L=E,\qquad R^1\pi_*L=0,
\qquad g=0,\quad d=1>-2.
\]

这是 smooth proper、几何连通的 genus-zero 族，满足 EI01，且有真正 rank-two index bundle；然而 \(\mathbb P_{\rm lines}(E)\) 无 section，故 EI03 所需 \(M\) 及 coherent projective choice 不存在。

**否定对象。** 该例否定“高次数消失及 genuine vector-bundle index 自动给 family projective descent”。它不是 \(\Gamma(T,E)=0\) 的反例，不证明每个代数 global section 都为零，也不否定所有 C1 族。此前 M50 的 topology 来源悬置现已解除到所选反例的精确范围；实际 C1 构造仍未提供。

### EI06：非紧群不能直接套用这个有限基准

**原文边界。** p.48。实际 \(G_S\simeq\mathbb Z_2^\times\times\mathbb R_+^\times\) 非紧。\(K_N\) 一般不是群；\(\mathbb R_+^\times\) 没有非平凡有限子群。概率 Haar 平均可以处理 compact unit 部分，却没有在全 \(G_S\) 上定义 EI01 的有限 Reynolds idempotent。

**核对。** 不变向量 functor 对实际非紧表示未被证明为 exact direct summand。任意 finite quotient/\(t\)-periodization 不是保持 norm character 的替代：实正 module 与其倒数/加权 sharp、degree/codegree 需沿映射下降，周期化会识别不同 module 值。只保留一个有限 unit quotient 也没有提供 norm-flow invariant 部分。

本稿不证明“一切非紧等变理论不存在”；它拒绝在未给适用定理与实际表示类别时直接使用有限平均。构造真正 C1 perfect/Fredholm 族、完整指标、trivial-isotypic 部分、line subbundle/evaluation 与 principal correction 的 descent，仍是 Targets 7.7–7.8 的工作。


## 固定解析环带的对象

### HYP：解析对象、坐标和拓扑

取完备代数闭非阿基米德域 F，char(F)=2、赋值非平凡；\(E=\mathbb Q_2\)，\(Y=Y_{F,E}\)、\(X_2=Y/\varphi^{\mathbb Z}\)。选 pseudo-uniformizer \(\varpi\)；使用 FS II.1.16 的半径

\[
\operatorname{rad}(y)=
\frac{\log|[\varpi](\widetilde y)|}{\log|2(\widetilde y)|}>0,
\qquad \operatorname{rad}\circ\varphi=2\operatorname{rad},
\]

其中 \(\widetilde y\) 是 rank-one generalization。令 \(t=\log\operatorname{rad}\)、\(\ell=\log2\)、\(\tau(t)=t+\ell\)、\(C_2=\mathbb R/\ell\mathbb Z\)、\(q:\mathbb R\to C_2\)。这里 C₂ 是半径轴的拓扑圆，\(\mathcal L_{2,d}\) 是该圆上的下降层，不将它直接称为 X₂ 的结构层或标度景的原热带层。

系数层的值采用 complete Hausdorff nonarchimedean locally convex \(\mathbb Q_2\)-algebra，连续幺元代数态射；模块为连续局部凸 \(\mathbb Q_2\)-模。\(\widehat\otimes\) 表示 completed projective relative tensor，需给平衡关系、Hausdorff completion 和层化。本文只使用局部自由秩一模块上的该运算，不以此证明任意局部凸模块的张量或下降性质。


## 解析层、Frobenius cocycle 与局部 tensor

### AF01：解析推送层及其完备拓扑

**CLAIM / 原文定义。** 对实轴开集 U 定义原 (115)

\[
\mathcal B(U)=\Gamma\bigl((\log\operatorname{rad})^{-1}U,\mathcal O_Y\bigr).
\]

该层取解析函数，而不是常值 period ring B。每个 \(\mathcal B(U)\) 赋所有包含于该逆像开集的 quasi-compact rational affinoid W 上的 restriction seminorms 所给的 projective-limit 拓扑。

**证明。** \(\mathcal O_Y\) 的 sheaf 条件把一个截面识别为各 \(\mathcal O_Y(W)\) 的 compatible family；一致性关系是乘积中由连续限制给出的闭 equalizer。各 affinoid 解析函数环完备 Hausdorff，故此闭 equalizer 已完备 Hausdorff；限制和乘法连续。层粘合本身仍使用解析结构层的 equalizer，**没有对各开集另作 sectionwise completion 再假称仍是层**。

对 rational 紧区间 I，FS 的标准 annulus \(Y_I=\operatorname{Spa}(B_I,B_I^+)\) 只满足 \(Y_I\subset\operatorname{rad}^{-1}(I)\)。原文以这些 annuli 的 exhaustion/cofinal restriction family 读取 global period ring

\[
B=\Gamma(Y,\mathcal O_Y)\cong\varprojlim_I B_I,
\qquad \Gamma(\mathbb R,\mathcal B)=B,
\]

并保留其 Fréchet/projective-limit 拓扑。第二等式是 pushforward 的定义读数，不表示每个小开集的截面都等于 B。

**限域。** 这是固定 F、固定解析 Y 的推送层。没有构造任意 perfectoid base 的这个局部凸形式，也没有给它与热带结构层或标度景 ringed topos 的同构。

### AF02：秩一 cocycle 的下降与全局本征截面

**CLAIM / HYP。** Frobenius pullback 给连续代数同构

\[
\varphi^{n,\sharp}:\tau^{n,-1}\mathcal B\longrightarrow\mathcal B.
\]

在 U 上方向为 \(\mathcal B(U+n\ell)\to\mathcal B(U)\)。先以此 datum 下降 algebra 得 \(\mathcal L_{2,0}\)；\(\tau^{n,*}\mathcal B\) 在下面表示该 scalar-pullback 模来源，不能省去底环变化。对每个 \(d\in\mathbb Z\)，取 free rank-one \(\mathcal B\)-module 的连续半线性 datum

\[
\delta_{d,n}=2^{-nd}\varphi^{n,\sharp},
\qquad \delta_{d,n+m}=\delta_{d,n}\circ\tau^{n,*}\delta_{d,m}.
\]

其下降 \(\mathcal L_{2,d}\) 为 \(\mathcal L_{2,0}\) 上局部自由秩一模，并满足原 (118)

\[
\Gamma(C_2,\mathcal L_{2,d})\cong B^{\varphi=2^d}.
\]

**证明。** \(\varphi(2)=2\) 使标量因子在复合中按 \(2^{-(n+m)d}\) 相乘；Frobenius 迭代给代数 cocycle，因而得到所写模块 cocycle。原文采用 covering map q 的有效 sheaf descent。具体读取为：在 C₂ 上选 evenly covered 小弧及其一个 lift U，其他 lift 为 \(\tau^nU\)；以 \(\delta_{d,n}\) 识别各 sheet，重叠处再以 cocycle 粘合。所给模块在每个这样的小弧与下降 algebra 的自由秩一模同构。拓扑沿连续同构传递，兼容条件由闭 equalizer 表达，所以该指定自由片段保留完备 Hausdorff 局部凸结构。

这一说明展开原文“effective sheaf descent”在**这组对象**上的使用，没有证明任意 locally convex module 的 completed tensor category 全部等效下降。变换写法也不能把半线性 \(\delta_{d,n}\) 当成没有 scalar datum 的普通 B-linear map。

下降的全局截面拉回后是一个 \(b\in\Gamma(\mathbb R,\mathcal B)=B\)，满足 \(2^{-d}\varphi(b)=b\)；生成元 n=1 的等式由 cocycle 给全部 n。故恰为显示本征空间。

**标准截面输入。** 原文再引用 FS II.2.5 及线丛来源，得到

\[
B^{\varphi=2^d}=0\quad(d<0),\qquad
B^{\varphi=1}=\mathbb Q_2,
\qquad B^{\varphi=2^d}=H^0(X_2,\mathcal O_{X_2}(d)),
\]

最后式取本稿固定域 F 的标准 FF realization。令 \(P_2=\bigoplus_{d\ge0}B^{\varphi=2^d}\)，原 (120) 是此 graded ring 的 global-section 读数。负 d 的**全局**截面为0，并不使局部自由 \(\mathcal L_{2,d}\) 成为零层；degree0 全局截面为 Q₂，也不使 \(\mathcal L_{2,0}\) 成为常值 Q₂ 层。

### AF03：completed relative tensor 只在明确片段使用

**CLAIM / HYP。** 对上面所给局部自由秩一模，原 (119) 的层态射为

\[
\mathcal L_{2,d}\widehat\otimes_{\mathcal L_{2,0}}\mathcal L_{2,e}
\longrightarrow\mathcal L_{2,d+e},
\qquad b\otimes c\longmapsto bc.
\]

运算采用 projective tensor，按底环平衡关系取商/分离完备化，再取相应层；本稿借局部自由秩一图表核该特定映射，不使用 pointwise completion 保存任意 sheaf equalizer 的断言。

**证明。** 局部截面满足

\[
\delta_{d+e,n}(bc)=\delta_{d,n}(b)\delta_{e,n}(c),
\]

所以乘法与下降 datum 相容。拉回到一个已选 lift 的图表后，该映射是

\[
\mathcal B\widehat\otimes_{\mathcal B}\mathcal B\cong\mathcal B.
\]

相对平衡关系把 \(b\otimes c\) 化为 \(1\otimes bc\)，逆映射为 \(b\mapsto1\otimes b\)；乘法和逆均连续。因此自由秩一图表中的同构在上述局部凸完成下保留。q 覆盖上的同构判定/有效下降使它回到 C₂ 的同构。这保留原文“pullback 后为单位张量，再由 conservativity”的证明路线，并明确其 local/free 类型。

在 global sections 上仅得到 canonical graded multiplication

\[
B^{\varphi=2^d}\otimes_{\mathbb Q_2}B^{\varphi=2^e}
\longrightarrow B^{\varphi=2^{d+e}}.
\]

**没有**由层 tensor 同构推出该 global map 是同构、没有用 global sections 与 completed tensor 自动交换。原文也没有证明这个加强。

**有界次数。** \(|d|\le N\) 只是一组有限层，\(|d+e|>N\) 的乘法会离开它；保留范围内的部分运算或取完整 grading 才有正确运算类型。它不是固定截断的全 tensor 子范畴。

### AF04：Gauss/perspective 复用与重数读数更正

**原文规范。** 对相应 Teichmüller 展开 \(b=\sum_n2^n[x_n]\)，取 \(v_F=-\log|\cdot|_F\) 并明确 valuation 单位，原 (121) 写

\[
v_r^{\rm paper}(b)=\inf_n\{n+r v_F(x_n)\},\qquad
\lambda_b(r)=-v_r^{\rm paper}(b).
\]

FF 作者版 Def1.4.1 的权写在另一坐标。用自然对数 Gauss 读数

\[
G_b(s)=\log|b|_{e^{-s}}
=-\inf_n\{v_F(x_n)+ns\},\qquad s>0,
\]

已有 N10/scaling-site-curve §6.5(iv) 的 reciprocal/perspective 字典为

\[
G_b(s)=s\lambda_b(1/s).
\]

选择 \(v_F(\varpi)=1\) 才能去掉 FS rad 与此权坐标间的常数；否则保留该常数。\(r\)、\(s=1/r\)、\(t=\log\operatorname{rad}\) 不能同名后省略换算。\(\lambda_b\) 在 r 上局部分片仿射，并不一般在 log r 上分片仿射；其仿射片的整数资料在截距，不能无说明当作该片的整数斜率。

Frobenius 系数作用及 \(\varphi(b)=2^db\) 给原 (122) 的规范读数

\[
\lambda_b(2r)=\lambda_b(r)-d,
\qquad G_b(2s)=2\bigl(G_b(s)+ds\bigr).
\]

这与已有 perspective 背景相容，不据此识别两个结构层或 log-radius/scaling-site 的整性约定。

**重数限缩。** 原 p.37 将 \(\lambda_b(r)\) 的一侧斜率跳变直接称作零点的 summed multiplicities。固定原 FF 坐标的 Newton/zero 公式之后，perspective 会交换斜率与截距并引入半径权；在可取一侧导数的 breakpoint \(r_0=1/s_0\)，字典读数为

\[
\Delta G_b'(s_0)=r_0\,\Delta\lambda_b'(r_0).
\]

因此，不能把 \(\Delta\lambda_b'\) 本身无权重地宣称为整数零点重数。本稿只引用 FF P2.7.3 在其原坐标/valuation 规范下的 Newton 与 divisor 结果；上式是已有字典的规范换算，不另列新零点定理。该限缩登记 C15，保留原 PDF 不改。

Gauss multiplicativity 给 \(\lambda_{bc}=\lambda_b+\lambda_c\)；加法只有 nonarchimedean maximum inequality，可能抵消，因此不是 additive ring map。半径轮廓至多保存 radial divisor 资料，丢掉 angular/untilt 点；不恢复 [higher-rank-lattice-obstruction.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/higher-rank-lattice-obstruction.md) 的方向与格链。

对非零本征截面，degree 与有效除子对称幂读取复用 FF6.2.6、FS II.2.9–2.10/II.3.6；不通过一个未经校准的 \(\lambda\) 斜率跳变替代它们的原证明。

### AF05：次数规范、slope/weight 和开放比较

**M35 复用判决。** 原 (124) **定义**

\[
\deg_{\rm Ar,p}:=-\log|p|_p\,\deg_{FF}
=(\log p)\deg_{FF}.
\]

因此 Prop6.7 的 \(\deg_{\rm Ar,p}=d\log p\) 是该定义和 \(\deg_{FF}\mathcal O(1)=1\)、\(|p|_p=p^{-1}\) 的读数，不是独立算术 realization 的 degree comparison。p=2 的本征轮廓差 d 与一周期 Haar 长度 \(\int_1^2dr/r=\log2\) 也只是相同规范的校准。来源的 p deck 缩放在 Div¹ 商后固定 divisor，不能自动解释为把算术 [p] 送到 \(\mathcal O(1)\)。

**斜率/权重。** 一条 \(\mathcal O(d)\) 的 rank-one HN 资料不构造算术高秩子对象。局部 Newton/HN slope 使用 p-adic valuation/degree，而 Deligne weight 约束 global Frobenius 的复绝对值；本稿没有比较函子使两者等同。原 p.39 的 ordinary/supersingular 椭圆样例仍因精确原件、基域和 Frobenius 规范未补而作为**待核辅助例**，不先发布为已核反例定理。

| 原目标 | 尚缺的实际输入 | 当前判决 |
|---|---|---|
| target6.8 的一般 degree/principal 比较 | 从真正算术源来的 functor，以及全部 principal objects 的乘积公式 | M35 的定义读数不完成它 |
| target6.9 | 源的 admissible/saturated subobjects，映到 FF 饱和子丛并比较稳定性；Newton/HN 到 weight 的桥 | M36 暂缓 |
| target6.10 | 所有位及无穷处的共同底/资料、真实粘合、泛部分去除和耦合 | 现行 adelic/curve 交付物仍 OPEN |
| target6.11 | 真正完整 Weil 型、公共本原域及 radical/rank/signature/正性比较 | 局部 convexity 或个别项的符号不足 |
| 独立 CC source / exact realization | 全族比较、格和非可逆态射下降，见 FD04/HR03 | 未构造 |

这些接口是应用边界；原文建议的有限 S={2,∞} rank-two pilot 未执行。不能把本稿的一条解析环带下降当作跨位研究完成或 RH 证明。


## 标准 framed 来源的定义

### HYP：站点、puncture、商和目标

取 \(E=\mathbb Q_p\)，站点为 \(\operatorname{Perf}_{\mathbb F_p}\) 的 v-拓扑，\(S\) 为 perfectoid 测试空间。标准相对曲线为 \(X_S=Y_S/\varphi^{\mathbb Z}\)，其 untilt 参数商

\[
\operatorname{Div}^1_E=\operatorname{Spd}(E)/\varphi^{\mathbb Z}
\]

在 v-sheaf 范畴计算。这里 Frobenius 作用在 characteristic-p 测试站点/对应 diamond 上；不是说 ordinary \(\operatorname{Spa}\mathbb Q_p\) 有一个非平凡的 p 次幂自同态。

定义

\[
\mathcal M_p^{\rm fr,*}
=\operatorname{BC}(\mathcal O(1))\setminus\{0\},\qquad
\operatorname{BC}(\mathcal O(1))(S)=H^0(X_S,\mathcal O_{X_S}(1)).
\]

puncture 的族条件是**每个几何纤维上非零**。仅有全局截面 f 不等于零不能排除某些纤维上恒零，也不保证相对 Cartier 条件。\(\operatorname{Div}^1_E(S)\) 参数相对 Cartier 除子，不是某条固定 X 的普通闭点集合。

| 资料 | 本稿含义 |
|---|---|
| \(E_\infty\) | 乘法 Lubin–Tate 情形的 \(\widehat{\mathbb Q_p(\mu_{p^\infty})}\)；相应 diamond 识别使用此选择 |
| framed 来源 | \(\mathcal M_p^{\rm fr,*}\cong\operatorname{Spd}(E_\infty)\)；含选择的 Tate/Lubin–Tate framing |
| \(\mathbb Q_p^\times\) 作用 | 截面标量作用；\(\mathbb Z_p^\times\) 改 framing，\(p^{\mathbb Z}\) 对应 Frobenius 轨道 |
| 商 | v-sheaf 商；映射到 Div¹ 对标量作用不变，目标作用平凡。不是再给商一个非平凡 deck 作用 |
| 修改 | 固定 S 的向量丛对与除子外同构；FD03 只用秩一对象及其同构箭头 |
| 源 CC 家族 | 若另定义 \(\mathcal M_{p,CC}^{\rm loc,*}\)，还需真实态射、全测试对象比较和 v-下降；不能直接以标准来源作为其构造证明 |


## Cartier 除子与有符号秩一片段

### FD01：标准 v-来源上的 degree-one Cartier 商

**CLAIM。** 在上述站点与 puncture 条件下，原 Thm6.1 使用

\[
u:\mathcal M_p^{\rm fr,*}\longrightarrow\operatorname{Div}^1_E,
\qquad f\longmapsto V(f),
\qquad
\mathcal M_p^{\rm fr,*}/\mathbb Q_p^\times\cong\operatorname{Div}^1_E.
\]

除子作为 \(\mathcal O(1)\) 截面的零 locus 解释，不能把局部方程与该全局截面直接认作同一个 period 元素。

**证明。** FS II.2.2 把 \(H^0(X_S,\mathcal O(1))\) 识别为 Lubin–Tate universal cover，在非零部分得到 \(\operatorname{Spd}(E_\infty)\)。带 untilt/framing 时，FS II.2.3 给

\[
0\longrightarrow\mathcal O_{X_S}
\longrightarrow\mathcal O_{X_S}(1)
\longrightarrow\mathcal O_{S^\sharp}\longrightarrow0.
\]

该非零截面的零 divisor 正是 untilt 的相对 Cartier 除子；纤维非零性是此处不可省的前提。FS II.2.4 将映射识别为

\[
\operatorname{Spd}(E_\infty)\longrightarrow\operatorname{Spd}(E)
\longrightarrow\operatorname{Spd}(E)/\varphi^{\mathbb Z}.
\]

第一商由 \(\mathcal O_E^\times=\mathbb Z_p^\times\) 忘 framing，第二商由 \(p^{\mathbb Z}\) 对应 Frobenius，合为 \(E^\times\) 商。原文证明到此复用标准 FS Corollary；不是另一个独立商定理的证明。

CCAbs26 的 T3.9/P3.12/C3.14–3.15 在各自具名域假设下给相同点值描述，可作 geometric-point 一致性核对；它们没有验证独立 CC 族 functor 的

\[
\mathcal M_{p,CC}^{\rm loc,*}\stackrel{?}{\cong}\mathcal M_p^{\rm fr,*}
\tag{source-comparison}
\]

在所有 perfectoid 测试对象上成立。原文 (107) 继续 OPEN；不能用“域点相同”替代该族比较与 v-下降。

**边界。** u 对 \(\mathbb Q_p^\times\) 不变。商后的 Div¹ 已忘 framing 与其 deck 因子；把 p 作用再称为在 Div¹ 上增加一个 degree-one divisor 的作用，会把来源缩放与目标除子加法混淆。

### FD02：cyclotomic 局部方程及全 p-进单位的核验限缩

**原文 HYP。** 局部取 \(S=\operatorname{Spa}(R,R^+)\)，char-p perfectoid，\(x\in1+R^{\circ\circ}\)，并要求 \(x-1\) 在每个几何纤维非零；使用兼容 p 次根和完备 Witt 拓扑。定义

\[
\mu_x=[x]-1,\qquad
\xi_x=\sum_{i=0}^{p-1}[x^{i/p}],\qquad
\mu_x=\xi_x\varphi^{-1}(\mu_x).
\]

最后一个乘法恒等式给原 (108) 的商写法；不能在 \(\mu_x=0\) 时把分式继续当普通除法。primitive 元素与 untilt 理想的使用必须在上述标准来源图表中进行。

**原证提取：有限整数单位。** 对正整数 \(a\) 且 \(p\nmid a\)，原文写

\[
c_a=1+[x]+\cdots+[x]^{a-1},\qquad
\mu_{x^a}=c_a\mu_x,\qquad
\xi_{x^a}=\frac{c_a}{\varphi^{-1}(c_a)}\xi_x.
\]

在 \((p,[\varpi])\)-adic/对应完备拓扑下 \(\mu_x\) topologically nilpotent，\(c_a\equiv a\pmod{\mu_x}\)，a 是 p-进单位，因而 \(c_a\) 及其 Frobenius 逆像是单位。乘 p 的计算直接为

\[
\xi_{x^p}=\sum_{i=0}^{p-1}[x^i]=\varphi(\xi_x).
\]

这些原显示式及条件已经核对。它们说明有限整数单位仅改变 primitive 方程的单位因子，乘 p 改变其 Y 上的 Frobenius lift。

**原证未写足的步骤。** 原文接着以“Lubin–Tate \(\mathbb Z_p^\times\) 作用的连续性”一句，把全体 \(a\in\mathbb Z_p^\times\) 的 \(\xi_{x^a}=e_a\xi_x\)、\(e_a\in W(R^+)^\times\) 宣告完成。但没有在此指定 \(c_a\) 的族收敛、单位逆的控制及 W(R⁺) 全局因子的存在；“单位序列的极限仍是单位”不能在任意拓扑中无条件使用。本稿保留这一原证步骤，**将该全局单位因子的族论证列为待核**，没有自行补证后称原文已完成。

标准 FD01 的 \(\mathbb Z_p^\times\) 商仍给相对 Cartier 除子/局部可逆理想的不变性，因而所需的几何商不依赖本稿补出全局 \(e_a\)。这两种断言层级分别记录：标准除子不变性可引用，原 Lem6.2 的完整 Witt 全局公式尚有限缩。

**零点边界。** \(x=1\) 时商式是0/0，只有多项式 \(\sum_i[x^{i/p}]\) 延拓为 p。p 在 \(\mathbb Q_p\)-曲线上可逆，\(V(p)=\varnothing\)，不属于 Div¹；平凡 characteristic-p 点不能作为 degree-one 除子加回 puncture。全局 \(\mathcal O(1)\) 截面与局部 \(\xi_x\) 虽定义同一除子，不是字面相同的环元素。

### FD03：秩一幺半函子与有符号片段

**CLAIM / HYP。** 取相对有效 Cartier 除子幺半 v-sheaf

\[
\operatorname{Div}^+_E=\coprod_{d\ge0}\operatorname{Div}^d_E,
\]

视为只有恒等箭头的群胚。对固定 S、D，取秩一修改

\[
m_D=(\mathcal O_{X_S},\mathcal O_{X_S}(D),
\operatorname{id}_{X_S\setminus D}).
\]

靶是允许在除子支撑外同构的秩一修改群胚；tensor 的结果在 D+E 的支撑外定义。D↦m_D 在此片段强对称幺半。指定顺序操作为先 m_D，再把 m_E 张量 \(\mathcal O(D)\) 后实施的修改，满足 \(m_D\star m_E\cong m_{D+E}\)。其生成的有符号除子片段有 \(m_D^\vee\cong m_{-D}\)、相对次数 \(\delta(m_D)=\deg_{FF}D\)。

**证明。** Cartier 理想可逆，给典范恒等式

\[
\mathcal I_{D+E}\cong\mathcal I_D\otimes\mathcal I_E,
\qquad
\mathcal O(D+E)\cong\mathcal O(D)\otimes\mathcal O(E).
\]

局部 Cartier 方程乘法的结合/交换性给这些同构的 coherence，零除子给单位。将第二个 elementary modification 张量 \(\mathcal O(D)\)，得到 \(\mathcal O(D)\to\mathcal O(D+E)\)；与 \(\mathcal O\to\mathcal O(D)\) 顺序复合即为显示顺序公式。允许有符号除子后局部方程取逆给 dual，除子次数加法给相对次数。FS II.3.6 支持有效次数 d 除子的对称幂描述。

**群完成范围。** 这里是在有效 Cartier 除子生成的有符号片段加入逆。它不等于已经证明“所有线丛/所有秩一修改群胚均由此得到”，也不抹去靶中的线丛自同构。原题名的 maximal 没有另给关于所有算术源范畴的普遍性定理，本稿不将这个形容词写成新定理。

**原文失败边界。** punctured principal units 的直接乘法不封闭：x 与 \(x^{-1}\) 可非平凡而积为1；当 xy 非平凡时，u(xy) 仍为 degree-one，\(m_{u(x)}\otimes m_{u(y)}\) 则为 degree-two。Div¹ 本身不在除子加法下封闭；只有有效部分也不在 dual 下封闭。这些边界阻止把点乘法自动升级成所需函子，不否定上述完整 graded/signed 片段。

### FD04：exact enlargement 与未实现的算术源

原文 (109) 定义对象为

\[
M=(\mathcal E_0,\mathcal E_1,\alpha),\quad
\alpha:\mathcal E_0|_{X_S\setminus D}\cong
\mathcal E_1|_{X_S\setminus D},
\]

并允许 commuting vector-bundle maps，提出逐项 exact、局部自由商的 exact 结构及 biexact tensor。FS VI.1.6–1.7 的来源给 groupoids/v-stacks 与其下降，不直接断言这个增添非可逆箭头的 exact 范畴已构造。FD03 的 Cartier 恒等式不需要先接受这一全部 enlargement。

后续若采用该靶，仍须核 Quillen exact 公理、在所选范围的 pullback/pushout 和 locally free quotient、双变量 tensor、非可逆态射的下降及其与算术源的比较。有限局部自由模的 tensor-flat 背景不等于整条 exact realization 已建立。

高秩源还需 \(B_{dR}^+\) 格、旗标、相对位置、真实 composition 与 Tate 资料；具体反例及 problem6.5 的类型表见 [higher-rank-lattice-obstruction.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-b/papers/c1-c3-arithmetic-positivity/higher-rank-lattice-obstruction.md)。独立 CC family/source comparison 和一般算术对应 exact functor 均未构造，M32 仍暂缓。

## 应用边界

有限群 Reynolds 投影不能替代实际非紧 norm-flow 的不变向量构造。AF01–AF03 的固定曲线局部自由秩一片段不提供任意 perfectoid base 的比较，也不使全局截面函子自动强幺半。FD02 的全体 p 进单位族论证仍待核，FD03 的 signed Cartier 片段不等于所有线丛或所有高秩修改的实现。

这些限制说明引用时必须保留的对象和量词。它们不是当前 GAP1/GAP2 的新调度表。
