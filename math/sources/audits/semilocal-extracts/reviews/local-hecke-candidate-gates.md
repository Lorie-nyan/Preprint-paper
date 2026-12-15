---
stage: adversarial-review-and-scope-verdict
reviewer: independent-context-subagent
independence: separate-from-original-drafting-not-external-human-peer-review
formal_record: false
anchors: [H1, H2, H3, H4, H5, H6, H7, H8, H9, H10, H11, H12]
---

# 局部 Hecke 候选门：独立对抗复核

本复核为用户授权的独立新上下文子代理审查，与原提取稿撰写分离，并非外部人类 peer review。实际回读 SJW 附录 J 的 1–902 和 chapter 14_15 的 636–686，不以历史 PASS 或有限自检替代承重证明。[来源登记](../source-record.md)、[逐锚点清单](../baseline/local-comparison-claims.json)和[精确外部输入](../baseline/local-comparison-external-inputs.json)只作身份/版本定位。

SJW 根定位为 `work/paper-reading/semilocal-jacobi-weil/CCM_Semilocal_Jacobi_Weil_Preprint_CN_Source_Prompt00-07_Integrated111/`；附录路径 `SJW / paper/appendices/J_prompt07_local_candidates.tex`，散列 7eade24a06d2da7d5f0faf26fc61738fa2aaaf72cdeff4ad42b799e36c40f8c1；chapter 路径 `SJW / paper/chapters/14_15_global_construction_comparison.tex`，散列 423880e29b7206552298fb81b8bfdd545be1da439e68fc20591ac92d53f10d04。两者与冻结清单一致。

另直接回读 [Loke–Savin arXiv:0902.1264v1](https://arxiv.org/pdf/0902.1264v1) PDF 1–4、6–9 页的 splitting/type 定义、Theorem 6、Corollary 10 与 Proposition 12；没有本地 PDF payload，未声称 PDF 字节散列已验证。CCM24 v2 本地缓存 `work/stage-extraction/external/ccm24-mainc2m24fine.tex:919–1033` 的 Fourier/Sonin 与 Hilbertian 证明亦回读。本次[精确有限交叉检查](../baseline/local-review-algebra-checks.json)支持 pinching 和双交换子运算，不是证书重放。

<a id="h1"></a>

## H1

**CLAIM。** 审查[原稿 H1](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h1)的 complete Borel Euler identity、周期模型和两种真空。裁定 accepted-proof，类型 THM。

**HYP。** M 是已经指定的自伴算子，U=exp(i log p M)，0<r<1。选 U 不唯一确定 M；T 不在此恒等式中。shell U 与球 dilation 的方向依 C05 固定。

**DEP-SOURCE。** `SJW J:74–164、190–241` 实际回读；K1–K2 的正状态与球 Gram 已独立接收。

**PROOF。** A 的 norm-convergent geometric series 等于 bounded functional calculus \((1-rp^{iM})^{-1}\)。h(M) 与 A 对易，故 vector spectral measure 被乘 \(|1-rp^{is}|^{-2}\)；取全部 bounded Borel h，包括 indicator，给完整测度等式。周期区间的 Fourier-series unitary 把 φₙ送成 pⁱⁿˢ，M 取乘 s，确是可选 bounded model。球 \(\mathbf1_{\mathbb Z_p}\) 在每个非正 shell 上的系数为 \(\sqrt{1-r^2}r^m\)，平方和 1，故本来已有 normalized Poisson state。\(A(\phi_0-r\phi_1)=\phi_0\) 则由 inverse identity 精确给出。

**CHECK。** 单素数 periodic M、半局部 real-axis scaling 与候选 T 是三个不同对象。A 非酉；把球真空再施同一权会重复加权。lifted U 的相位补偿 \(\overline\alpha\) 正确，不能省略。

**OPEN-VALUE。** 接收明确模型中的全部 Borel identity。它不构造 genuine type、半局部酉桥或 candidate T 的 Euler 谱。

<a id="h2"></a>

## H2

**CLAIM。** 审查[原稿 H2](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h2)的 Fourier involution、affine 共轭必要条件与 Sonin 域约化。裁定 accepted-proof，类型 THM。

**HYP。** T=T* 且 e∈Dom T；Fourier 共轭关系为完整自伴域关系，非仅某个形式核心的计算。

**DEP-SOURCE。** `SJW J:74–188`、`CCM24 v2:919–933` 实际回读。Sonin 一维线的识别按原有背景引用；这里的域推理独立展开。

**PROOF。** 令 Bₙ=1_{p⁻ⁿZp}，F Bₙ=pⁿB₋ₙ。σ=(1+p⁻¹)B₀−B₋₁−p⁻¹B₁，代入直接得 Fσ=σ。radial functions 为偶函数，故 F²=I。共轭 affine relation 两次得 \((1+\varepsilon)\tau=0\)。若强 Sonin 条件成立，TPe 属 e 线，遂 Te=te；反向由自伴性 \(\langle e,Tx\rangle=\langle Te,x\rangle\) 给 TPx=PTx，且 Px∈Dom T，补空间约化。将共轭式作用于 e 得 \((1-\varepsilon)t=\tau\)。

**CHECK。** spectral value t 实数来自自伴性；e 的有限支撑不是无界 T 自伴实现的证明。Weyl 标量相位在 Ad 中抵消，但在线性特征值中保留。

**OPEN-VALUE。** 接收完整域条件下的一维约化判据。实际无界候选仍须自行交付自伴实现与 Fourier 域相容。

<a id="h3"></a>

## H3

**CLAIM。** 审查[原稿 H3](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h3)的 scalar Laurent、单重 shift 交换子 no-go 和 inverse Euler leakage。裁定 accepted-proof，类型 THM。

**HYP。** 双边 multiplicity-one scalar weighted shift；Sonin 两层系数均非零。无界分支要求与 U 强对易，不能只写 formal commutator。

**DEP-SOURCE。** `SJW J:243–323` 实际回读。

**PROOF。** 有限 Laurent 的最右非零幂在 j+1+k 有唯一 nonzero endpoint，最左同理，故全部非零幂排除。这不用先假定 T 自伴。完整交换子在 spectral multiplicity-one model 中为 M_f；Sonin 多项式 \(1-r\xi z\) 在 circle 无零点，所以 eigen equation 迫 f=t a.e.。Q⁻¹ 的 convolution kernel 乘 Q 后三项相消，核常数 1/(1−r²) 正确；作用于 φ₀−rφ₁ 时右尾相消、左尾为 r⁻ᵐ，精确给泄漏。行尾绝对和是两条 geometric tails。

**CHECK。** 结论限于 scalar translation/strong commutant 类。取 P_{φ₂} 已可保持 Sonin 且不平移不变，不能把此 no-go 扩成所有 finite-band 或 p-adic 算子不可能。

**OPEN-VALUE。** 接收精确候选淘汰。genuine type 和非平移候选仍未因此被排除。

<a id="h4"></a>

## H4

**CLAIM。** 审查[原稿 H4](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h4)的全部 matrix Laurent 方程、selfadjoint coefficients 与 Fourier type 条件。裁定 accepted-proof，类型 THM；最后 Fourier 分支按其显示的额外 HYP 使用。

**HYP。** 有限 V、constant scalar shift 与 matrices C_k。Σ≠0；原稿允许某个 v_i 为零，比来源略宽，但逐层方程依然成立。Fourier 分解式必须另外已经构造。

**DEP-SOURCE。** `SJW J:324–407` 实际回读。

**PROOF。** 第 j 层仅来自 C_jv₀、C_{j−1}v₁；索引 −R,…,R+1 覆盖全部支撑，故给充要式和两外端 kernels。不同 U^k 在 bilateral basis 中线性独立，selfadjointness 等价 C₋ₖ=Cₖ*。Σ=(δ₀−rδ₁)⊗v 的支撑递推逐步降阶，迫 C_kv=0（k≠0），但不迫 C_k 在 v⊥ 消失。所给二通道例正好反驳这种扩大。额外 Fourier factorization 把 k 项变为 χ^k U⁻ᵏ⊗θ(C_k)，令 j=−k 得 χ⁻ʲθ(C₋ⱼ)。

**CHECK。** 检查了所有 endpoint、adjoint order 和 χ 的方向，未发现运算误植。二通道例只是 decoupled analytical counterexample；没有实际 genuine origin 或 Sonin-active coupled B2。

**OPEN-VALUE。** 接收 matrix gate 的 algebraic 充要条件。若 actual shift 具有矩阵 transport，或 Fourier 没有 factorization，不能套用本式。

<a id="h5"></a>

## H5

**CLAIM。** 审查[原稿 H5](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h5)的非平移 Jacobi Sonin 接口。裁定 accepted-conditional，类型 THM-COND；bounded branch 的确切结论可独立按 THM 使用。

**HYP。** 原稿规定 c₀₀(Z) 上的三对角前算子。bounded coefficients branch 自动有全域自伴；unbounded branch 必须给包含此前算子的指定 selfadjoint extension。

**DEP-SOURCE。** `SJW J:627–658` 实际回读；H2 的 eigenline/domain equivalence 已独立接收。

**PROOF。** T(φ₀−rφ₁) 在 −1、0、1、2 的 coefficients 分别为 \(\overline{\alpha_{-1}},\beta_0-r\overline{\alpha_0},\alpha_0-r\beta_1,-r\alpha_1\)。与 t(φ₀−rφ₁) 比较正好得到原四式。bounded coefficients 给 bounded symmetric band operator，故全域自伴。unbounded branch 中 σ∈c₀₀ 仍在所选 extension 域，四式成立后由 H2 推约化。实 c、t 所给 β₀、β₁ 代入后两个中间式精确相消。

**CHECK。** 四式不决定两条无限尾的 deficiency indices，不能用它们证明自伴实现存在或唯一。原稿正确保留该门。P_{φ₂} 反例还确认 H3 的否定范围不能扩大。

**OPEN-VALUE。** 接收接口与完整 selfadjoint HYP 下的 Sonin 域结论；actual Fourier、genuine origin 和 defect 未解决。

<a id="h6"></a>

## H6

**CLAIM。** 审查[原稿 H6](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h6)的中心零检验及紧诱导卷积核 bounded/selfadjoint branch。整体裁定 accepted-conditional，主类型 THM-COND；两分支必须明确分列，不以整体 THM 掩盖漏项。

**HYP。** 中心零检验只需原紧子群含覆盖元 z、ρ(z)=−I。卷积 Hilbert 模型、vol(K̃)=1 与 finite row/column argument 另需 K̃ **紧开**、ρ 为所用 smooth finite-dimensional unitary type，f 是按指定左右等变式的 locally constant compactly supported type kernel。当前稿件只写“紧子群”，没有完成这个 HYP。

**DEP-SOURCE。** `SJW J:409–445` 实际回读，原主源也没有在该显示 HYP 中补出 openness。Loke–Savin v1 §3 的实际 K₀ 是 open compact，其 specific kernel 定义不能静默替换成任何 compact subgroup。

**PROOF：接收的无条件片段。** 若 f 同时普通左双不变和 genuine，\(f(zg)=f(g)=-f(g)\)，所以 f=0。这在原 HYP 下是 THM。

**PROOF：有条件片段。** 当明确补足上述紧开/光滑核门时，G/K̃ 的 discrete Hilbert compact-induction model 才成立。输入 \(\xi(kh)=\rho(k)\xi(h)\)，核有 \(f(gh^{-1}k^{-1})=f(gh^{-1})\rho(k)^{-1}\)，积分中两项抵消；输出保左等变，右平移换元给 intertwining。finite double-coset support 在 compact-open 群下给 finite coset decompositions 和 uniform row/column sums，Schur bound 遂给有界性。unimodular G 的 kernel adjoint 是 \(f(g^{-1})^*\)，其左右 equivariance 亦由 unitary ρ 保持，f=f* 给 bounded selfadjointness。

**CHECK：原无条件 branch 的反例。** 取 K̃=μ₂ 为覆盖核，ρ=sign。它满足“紧子群含 z、genuine finite-dimensional unitary type”，但在非离散 Mp₂(Q_p) 的 Haar 质量为 0，任何 Haar 缩放都不能令 vol(K̃)=1，左陪集空间亦不离散。故原稿从仅紧性到这些结论的论证不可按无条件接收。这里没有断言中心零检验错误，也没有用一个新未验证的实际 Hecke 构造修补它；只是撤回 broad compact HYP 下的 Hilbert-kernel branch。

**OPEN-VALUE。** accepted fragments 为“center-zero：THM”和“compact-open smooth-kernel bounded/selfadjoint：THM-COND”。实际目标 type、任何无界 affiliated number operator、核心和 selfadjoint domain 仍未构造。

<a id="h7"></a>

## H7

**CLAIM。** 审查[原稿 H7](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h7)的 odd spherical corner no-go、Iwahori 非固定性与 Sonin stabilizer。裁定 accepted-conditional，类型 THM-COND。

**HYP。** p odd，specified splitting/lifts 使球向量 K-fixed，Weyl 为 F，单位 diagonal 在此模型中固定 radial indicators。结果限于此 Weil ambient model。

**DEP-SOURCE。** `SJW J:447–534` 实际回读；Loke–Savin v1 PDF 1–3 页只核 odd splitting 的来源范围，不承担直接 corner 运算。没有回查 Gelbart 原书命题号。

**PROOF。** 所有 integral unipotent 不变迫 x²/2 integral，即支撑在 Z_p。Weyl 不变使 Fourier support 同样 integral，故函数对 Z_p translation-invariant，在其 support 上为球常数。固定空间一维，corner T=cP_K。球与 σ 配对 1−p⁻¹≠0 却不共线，所以 c≠0 不可能保持 Sonin。P_K 的 shell entries 由 H1 球展开得，row absolute sum≤1+r。n(1) 在 x=p⁻¹ 的 shell-1 相位非 1，给 Iwahori 非固定性；t≠0 的 corner eigen equation 会把 σ 放入固定空间，矛盾。

smoothness 给 stabilizer Jσ 的 openness，unitary representation 给闭性，作为 K 的闭子群又 compact。指定 diagonal、Weyl 以及 n(p²Z_p) 的 inclusion 在 σ 的两层支撑上直接核对；Weyl conjugate 给 lower unipotent。其 genuine character 含指定 lifts，corner image 与 source 均在 Weyl eigenvalue 1 空间，故 commuting statement 成立。

**CHECK。** 不由这些 generators 自动宣称 K(p²)⊂Jσ。也不把 scalar Iwahori 的 nonzero eigenvalue no-go 扩到 zero eigenvalue、matrix type 或其他 representation。H6 的修正紧开门在此 actual Jσ 已由 smoothness 证明，不再缺失。

**OPEN-VALUE。** 接收上述有限检验及确切 stable channel 入口。actual double cosets/selfadjoint element、带宽、Sonin eigen-equation 和 defect 仍 OPEN。

<a id="h8"></a>

## H8

**CLAIM。** 审查[原稿 H8](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h8)的 dyadic shell 相位、n(1) 泄漏与外部 type 的范围。裁定 accepted-proof，类型 THM；相位表须恢复原文 b∈Z₂ 的量词域。

**HYP。** p=2、literal bx²/2 Schrödinger lift；相位表取 \(0\ne b=2^\nu u\in\mathbb Z_2\)，ν≥0，u odd，另含 b=0。splitting 只给整体 ±1。

**DEP-SOURCE。** `SJW J:536–625` 实际回读。尤其 `SJW J:587–600` 明确 b∈Z₂；提取稿相位表省略该范围，不能把四栏当作任意 Q₂ 参数的完整表。外部 exact v1 的 PDF 3–4、6–9 页回读了 K₁(4)、K₀、指定 γ、relations、复代数同构和 relevant type 维数。

**PROOF。** odd v 的 v²≡1 mod 8；shell 0 用 x=v，shell 1 用 x=v/2。ν=0、1、2、≥3 得原表的各相位；因为 σ 的两层系数都非零，integral b 中仅 ν≥3 或 b=0 保线。n(1) 的两相位为 −1、ζ₈，直接不共线；整体 sign 不会改变这一事实。若 Weyl lift 为 ζ₈F，radial F²=I 给其平方 iI，伴随则 ζ₈⁻¹F，确非 selfadjoint。

**CHECK。** 恢复 b∈Z₂ 是原来源量词的补回，不是新研究。若 ν<0，shell 相位一般随 residue 变化，表中没有对应栏，当前提取不据这张表作更广全参数断言。外部 Theorem 6/Corollary 10 的结论为 complex algebra；不能以其关系自动得本规范 *-isomorphism。两个 relevant K-types 必须保持 E^γ≠0/所用 induced type 的入口，不声称全体 genuine K-types 只有两个。

**OPEN-VALUE。** 接收 dyadic n(1) 泄漏、integral b 表及外部限定 type facts。type 存在不保证 Sonin H5，也不提供 actual B2 或 unbounded domain。

<a id="h9"></a>

## H9

**CLAIM。** 审查[原稿 H9](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h9)的 full bilateral pinching prototype。裁定 accepted-proof，类型 THM；明确不是 genuine B2。

**HYP。** bounded Q=(I−rU)*(I−rU)，rank-one P=e⊗e，t∈R，a=<e,Qe>，y=(I−P)Qe。

**DEP-SOURCE。** `SJW J:715–814` 实际回读；独立 exact rational matrix 检查包含 block identity、y、rank 和 bandwidth，p=2 的 a=13/6 单独核对。

**PROOF。** Q 的 e-block 为 \(\left(\begin{smallmatrix}a&y^*\\y&Q_\perp\end{smallmatrix}\right)\)，原修正恰把 off-diagonal 清零，并把 a 改成 t。因此全域 bounded selfadjoint，Sonin reducing。由 reverse triangle \(\|(I-rU)x\|\ge(1-r)\|x\|\) 得 Q 下界，compression 在 e⊥ 保此下界，遂给 t≥0/t>0 两种结论。逐坐标算 Qe 后扣 ae，得到显示 y；其 φ₋₁ coefficient 非零，故 y≠0。correction 在 e,y/||y|| 基中 determinant −||y||²，rank exactly 2。e 支撑 0,1，y 支撑 −1,…,2，交叉 rank-one products 最大 index separation 2，所以带宽≤2，finite-support vectors 确为 invariant core。

FUF⁻¹=U⁻¹、Fe=e 给 FQ=QF、Fy=y，所有 pinching rank-one terms 保 commuting。T 的 e spectral measure 为 δ_t，而 Euler identity 是独立 M、A、Ω 的数据，不受此 pinching 改变。

**CHECK。** finite four-shell support 只属于 correction，Q 与 T 仍作用整个 Z。本次有限检查确认显示系数与 rank，但 bounded/domain 和下界结论来自前述 infinite analytic argument。

**OPEN-VALUE。** 接收解析原型的全部所列门。arithmetical t、actual genuine Hecke membership、cocycle 唯一来源、canonical basis bridge 和 full defect 均未接收。

<a id="h10"></a>

## H10

**CLAIM。** 审查[原稿 H10](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h10)的 bounded similarity selfadjoint criterion 与基的非正交性。裁定 accepted-proof，类型 THM。

**HYP。** A bounded invertible、T₀ bounded selfadjoint；这里的伴随运算不适用于未搬运域的 unbounded T₀。

**DEP-SOURCE。** `SJW J:660–675、874–902` 实际回读；`CCM24 v2:983–1029` 的 Hilbertian comparison 仅作背景，不作为自动 unitary bridge。

**PROOF。** T*=A*T₀(A⁻¹)*，与 A⁻¹T₀A 比较，左乘 A、右乘 A* 得 \(T_0AA^*=AA^*T_0\)。A 是 U 的正常函数，AA*=Q⁻¹，故等价 [T₀,Q]=0，必要充分而非仅必要。相邻 Uⁿe 的两层 inner product为 −r/(1+r²)，所以不能把它称为 orthogonal type basis。bounded Hilbertian isomorphism 只给 equivalent metric，不给原内积 unitary。

**CHECK。** multiplications order 与 Q 方向均正确。actual spectral cyclic Jacobi basis 的 normalization 需另证；finite word length 在 type basis 中不自动成为 Jacobi bandwidth。

**OPEN-VALUE。** 接收 bounded metric gate；unbounded similarity/domain、shell/type/Jacobi 三步 bridge 继续 OPEN。

<a id="h11"></a>

## H11

**CLAIM。** 审查[原稿 H11](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h11)的 full Jacobi defect equation 与 scalar necessary conditions。裁定 accepted-conditional，类型 THM-COND。

**HYP。** 已有 canonical orthonormal Jacobi basis、指定 common invariant dense core、全部 products/commutators 在其上定义；candidate 已经通过证明为酉且域相容的 bridge。采用 q-series 的 δ=−id convention。

**DEP-SOURCE。** `SJW J:817–872`、`SJW `SJW chapter 14_15:636–686`` 实际回读。形式 q/nonconstant 固定 p 的区别按 C01 和原渐近稿保留；未重放 p=2,N=5 原证书。

**PROOF。** 逐基向量先得 [J,N] 的两个相反 off-diagonal terms；第二次 commutator 的 ±2 带项相消，diagonal 为 \(2(a_{n-1}^2-a_n^2)\)。代入 \(E_+(N)=I/4+N+[J,N]/(2i)\)，一阶 commutator terms 相消，余 \(i(-2n-1/2+a_n^2-a_{n-1}^2)=d_n\)。N 加 T/2 后新增项为 \([J,[J,T]]/(4i)-iT=\mathcal L(T)/(4i)\)。所以 cancel 要 \(\mathcal L=-4i\mathfrak D\)，produce 要 \(4i\mathfrak D_S\)，两个符号不能互换。scalar T=cI 给 4cI，cancel δ≡c、produce δ≡−c。

**CHECK。** 独立 finite rational matrix computation确认 double-commutator 和 J²T−2JTJ+TJ² 的符号；无限 operator equation 仍依赖 HYP 和全部 matrix elements，有限 samples 不够。仅知形式 q 一次项非恒定，不能推出每个固定 q=1/p 的 δ 全序列非恒定。H9 shell matrix 没有 canonical unitary，不能直接拿来拟合。

**OPEN-VALUE。** 接收 exact conditional interface 与严格两个 unequal defect values 排除 scalar candidate 的推理。actual basis/domain bridge 和 actual full defect solution 未接收。

<a id="h12"></a>

## H12

**CLAIM。** 审查[原稿 H12](../../../../arithmetic-geometry/proofs/local-hecke-candidate-gates.md#h12)的三基、groupoid/correspondence 目标与压缩缺陷公式。裁定 retained-plan，类型 PLAN；所列 elementary identity 是正确的必要检验片段。

**HYP。** 没有实际新增 groupoid、Fell bundle、Hilbert C*-module 或 unbounded operator realization。canonical cyclic-pair bridge 需要双方 selfadjoint、cyclic、全部矩相等和 determinate moment problem。

**DEP-SOURCE。** `SJW J:677–714、874–902` 实际回读。

**PROOF。** moment equality 给 polynomial cyclic spans 的 isometry；determinacy 与 spectral cyclicity 才允许把该 dense isometry延拓，并固定 spectral-pair comparison。它不能任意指定预先选定 type basis 的像。直接插入 P=I−(I−P) 得 \(C_gC_h-C_{gh}=-P\omega(g)(I-P)\omega(h)|_M\)，符号正确；reducing M 是其消失的充分条件。closed selfadjoint relation 还需无多值与 dense domain 才给目标 single-valued operator。

**CHECK。** 若要求全部 group elements 的群律，反元素使 C_g 的 inverse 等于 C_g*，故 C_g 酉；于是 ||Pω(g)x||=||ω(g)x|| 对 x∈M 强制泄漏为零，全部 g 与逆元素再给 M 约化。因此该完整群情形亦与来源措辞相容；本提取稿仅使用显示公式和充分条件，没有把个别 g、h 的缺陷消失当作约化。本次记录没有把目标 cocycle、Haar system 或 Fourier polarization bimodule 写出为已完成对象。

**OPEN-VALUE。** 保留明确 PLAN 接口，不能称 B2、actual Hecke convolution 或 quantum representation 已构造。

本稿统计：7 项 accepted-proof，4 项 accepted-conditional，1 项 retained-plan。H6 撤回仅紧 HYP 下的无条件 convolution branch；H8 恢复 b∈Z₂ 相位表范围。genuine B2、三基域相容和 full defect 未升级。
