# 半局部限制与相对复形的对象边界

外部文献核验沿用[原提取包的审查范围](../../sources/audits/semilocal-extracts/accepted-content.md)；本次整理未新增外部原文复核，适用更正已写入正文。

本稿从独立提取包选择完整数学正文，保留原来的条件与适用范围。原阶段自查不作为新的独立复核；未取得的普通迹类、完成化或实际比较仍未取得。ZIP 原件及成员指纹见 [sources.json](../sources.json)。

**DEP / 去重。** 固定 GH 提交 `da86ba1b812b5fc770e22197dfd179e31b294cc0` 的 IT01/C20 已有限缩后的 formal cone/transport 规格，SC02/SC06 已分开 strong Schwartz、TV、regular Hilbert 载体及其非紧性；仅引用，不重复一般清单或反例。`CCM07-T4.16 THM` 是已有全局 cyclic-module/平滑作用依赖，不能解释为本稿 Picard 比较已经构造。迹异常稿 T4–T6（[证明与范围](finite-type-trace-anomaly.md#t4)）已给强商、普通连续 cyclic cofiber 及 $\mathrm{ev}_1$ 非 augmentation 反例，本稿只复用。

## HYP：有限地方集与 bornology

有限 $S$ 含 $\infty$，

$$
\mathbb A_S=\prod_{v\in S}\mathbb Q_v,\quad
\Gamma_S=\mathbb Z[S_f^{-1}]^\times,\quad
\mathbb A_S^\times=\prod_{v\in S}\mathbb Q_v^\times.
$$

$\Gamma_S$ 取离散群，按标量乘法作用；$S=\{2,\infty\}$ 时为 $\mathbb Q_2\times\mathbb R$ 和 $\{\pm2^n:n\in\mathbb Z\}$。$\mathcal S(\mathbb A_S)$ 取 pointwise 乘法的 Bruhat–Schwartz 空间与通常 Schwartz bornology，有限位为局部常值紧支撑，实位为快速衰减光滑函数。每个固定 $\gamma$ 的 pullback 是有界代数自同构。

直接和采用有限支撑 bornology：有界集支撑在一个共同有限群子集，各系数分别有界。所有“有界”按指定 bornology 使用，不从 TV 或普通算子范数借用。

<a id="audit_one"></a>

## audit_one — CLAIM：有限 S 的开不变 locus 与实际群胚（THM）

**HYP。** 上述有限乘积、离散群及 action。

**DEP / SOURCE。** FTA:5418–5439、5519–5524、5737–5746。

**PROOF。** 每个 local field 的非零集合为开集；有限乘积 $\mathbb A_S^\times$ 开且在非零标量作用下不变。变换群胚取箭头 $(x,\gamma)$，

$$
s(x,\gamma)=x,\quad t(x,\gamma)=\gamma x,\quad
(\gamma x,\delta)\circ(x,\gamma)=(x,\delta\gamma),
$$

单位 $(x,1)$、逆 $(\gamma x,\gamma^{-1})$；乘法结合来自群的结合性。以非零 locus 为对象的 subgroupoid 含原群胚在这些对象间的全部箭头，所以 inclusion fully faithful。orbit space 为 $U_S=\Gamma_S\backslash\mathbb A_S^\times$。

**CHECK / OPEN。** orbit space 这一集合/拓扑对象不自动带某个特定 Schwartz bornological algebra，也不自动与 finite-type 卷积代数 $E$ Morita 等价。$\Gamma_S$ 非紧，不能从固定紧群平均直接取得完成化 fiber trace。

<a id="audit_two"></a>

## audit_two — CLAIM：限制像与有限支撑 crossed product 的有界态射（THM）

**HYP。** 定义

$$
\mathcal R_S=\{f|_{\mathbb A_S^\times}:f\in\mathcal S(\mathbb A_S)\}
$$

并取 restriction 的商 bornology；有界集具有共同有界系数 lift（或包含于其像）。不先将它等同于全部 open locus 的独立 Schwartz 空间。设

$$
\mathcal A_{X,S}^{\rm pre}=\mathcal S(\mathbb A_S)\rtimes_{\rm alg}\Gamma_S,
\qquad\mathcal A_{U,S}^{\rm pre}=\mathcal R_S\rtimes_{\rm alg}\Gamma_S.
$$

**DEP / SOURCE。** FTA:5525–5580，`prop:bounded-prealgebra-restriction`。

**PROOF：代数。** 每个系数 $f_\gamma$ 属指定空间，元素为有限和 $\sum f_\gamma U_\gamma$；令 $(\gamma\cdot g)(x)=g(\gamma^{-1}x)$，

$$
(f_\gamma U_\gamma)(g_\delta U_\delta)
=f_\gamma(\gamma\cdot g_\delta)U_{\gamma\delta}.
$$

action 保乘法且 restriction 与 action 对易，故逐系数限制

$$
\rho_S^{\rm pre}\!:\sum f_\gamma U_\gamma
\longmapsto\sum(f_\gamma|_{\mathbb A_S^\times})U_\gamma
$$

保乘法。结合性可逐三项比较：两种顺序的系数同为 $f_\gamma(\gamma\cdot g_\delta)((\gamma\delta)\cdot h_\eta)$。商像仍是 pointwise 代数且 action 不变。

**PROOF：有界。** 系数 restriction 有界是商 bornology 的定义。一个有界集只有共同有限支撑 $F$，所以其像仍只支撑 $F$，各像系数有界；这证明 crossed product 映射有界。两个共同有限支撑 $F_1,F_2$ 的乘积支撑在 $F_1F_2$，只有有限多个固定有界 pullback 和 pointwise 乘法，故乘法亦为有界双线性运算。

**CHECK：刻意采用 image 的代价。** $\mathbb A_S^\times$ 在 $\mathbb A_S$ 中稠密，连续函数在稠密集合的限制若为零则为零。因此系数 restriction 单射；按所定义 image 和商 bornology，它又满射且有界逆，前代数箭头实际上是此刻意 image 靶的 bornological 同构。这是直接定义核对，**没有构造独立的 open-locus 靶**；不能从这个 image 箭头单独取得非平凡边界理想或预设的相对类。

例如 $\mathbf1_{\mathbb Z_p}|_{\mathbb Q_p^\times}$ 不在零点附近消失，其 support 在 $\mathbb Q_p^\times$ 中不紧（含全部 $p^n$）；实位 $e^{-x^2}|_{\mathbb R^\times}$ 同样不避开零点。这些仍是限制像元素，故 image 定义并非“在 open locus 紧支撑”的同义词。

**OPEN / VALUE。** 独立 weighted open-locus algebra、ambient 的兼容完成及 $\rho_S^{\rm pre}$ 的真实延拓仍需选择与证明。有界前代数映射不是该延拓的证据。

<a id="audit_three"></a>

## audit_three — CLAIM：给定完成化映射后的 chain/cochain 方向（THM-COND）

**HYP。** 已给 complete convex bornological algebras $A_X,A_U$、前代数到它们的稠密有界代数映射，以及延拓 $\rho_S^{\rm pre}$ 的有界态射 $j^*:A_X\to A_U$。两端采用同一个普通连续 cyclic chain/cochain 约定；若非幺，unitization/reduced 约定同时固定，tensor 采用指定完成 tensor。此 HYP 不是本阶段完成的构造。

**DEP / SOURCE。** FTA:5582–5622，`con:candidate-completed-semilocal-cyclic-cone`。只证明所显示普通 cone 的方向/微分，不调用 excision、Meyer analytic cyclic 或 derived invariance。

**PROOF：函子方向。** 每个 $n$，chain map 是 $(j^*)^{\widehat\otimes(n+1)}$；有界代数态射保乘法，故与 Hochschild 微分及 cyclic permutation 对易。上链是有界多线性函数，pullback 在每一槽合成 $j^*$，所以方向反转：

$$
f_\bullet:CC^{\rm cont}_\bullet(A_X)\longrightarrow CC^{\rm cont}_\bullet(A_U),
\qquad
f^\bullet=(j^*)^*:CC_{\rm cont}^\bullet(A_U)\longrightarrow CC_{\rm cont}^\bullet(A_X).
$$

**PROOF：普通 cone。** 写 $C_X,C_U$ 为 chain 复形，采用 $\operatorname{Cone}(f)_n=C_{U,n}\oplus C_{X,n-1}$、微分 $(b,a)\mapsto(d_Ub+fa,-d_Xa)$。其 $[-1]$ 重排为相对 chain

$$
C_{{\rm rel},n}=C_{X,n}\oplus C_{U,n+1},\quad
d(a,b)=(d_Xa,-d_Ub-fa).
$$

平方为零来自 $d_Uf=fd_X$。对 cochain 使用

$$
C_{\rm rel}^n=CC_{\rm cont}^n(A_X)\oplus CC_{\rm cont}^{n+1}(A_U),\quad
d(x,y)=(d_Xx+f^\bullet y,-d_Uy),
$$

即 $\operatorname{Cone}(f^\bullet)$；平方为零同理。于是文中 $\operatorname{Cone}(CC_\bullet(j^*))[-1]$ 和反向 cochain cone 的箭头及移位都已明确。

**CHECK / OPEN。** 普通 cone 的写出无需切除；将它解释成 completion-independent、derived relative cyclic invariant 是另一命题。本阶段没有给 $A_X,A_U,j^*$ 的实际目标实现，亦没有宣称 cochain cone 等于 chain cone 的不加条件拓扑对偶。前件及范畴随引用保留。

<a id="audit_four"></a>

## audit_four — CLAIM：全局 idele locus 不是 adele 空间的普通开集（THM）

**HYP。** $\mathbb A_{\mathbb Q}$ 采用以 $\mathbb Z_p$ 为紧开参考的 adele restricted-product 拓扑；$\mathbb A_{\mathbb Q}^\times$ 指 idele 集合（非零 local 分量且几乎处处为单位）。

**DEP / SOURCE。** FTA:5710–5754。这里只用 restricted product 定义，不从全局 cyclic 结果推导拓扑。

**PROOF。** 任一 idele $a$ 的 basic adelic 邻域仅在有限个有限位给额外限制，其余分量允许整个 $\mathbb Z_p$。选一个未限制的素数 $q$，将邻域内一个 adele 的 $q$ 分量改为 0，其余不变；它仍属于该邻域和 adele restricted product，却不是 idele。因此每个 idele 的任一 basic adelic 邻域都不包含于 idele locus，该 locus 不为开集。

乘法 $\mathbb Q^\times$ 保 idele 集合，故仍有 fully faithful 的 set-theoretic/topological transformation subgroupoid inclusion

$$
\mathbb A_{\mathbb Q}^\times\rtimes\mathbb Q^\times
\longrightarrow\mathbb A_{\mathbb Q}\rtimes\mathbb Q^\times.
$$

它的存在不改变以上非开性；usual idele 群拓扑也不能静默替代 adele 子空间的开性假设。

**CHECK / VALUE。** 这只阻断“该 inclusion 是普通开对，所以直接适用开对切除”的推理；不否定其他相对理论或既有全局 cyclic-module 构造。有限 $S$ 的 audit_one 开性成立，不能用它在取全位时仍成立的假设绕过此反例。

<a id="audit_five"></a>

## audit_five — CLAIM：四种实际对象的类型保持（PLAN）

**HYP。** 下表只记录原文对象及实际建立程度，不预设它们之间的同构。来源 FTA:5387–5514、5643–5679。

| 对象 | 类型及实际资料 | 依赖/停点 |
|---|---|---|
| $Q_{\rm an}^\bullet=\operatorname{Cone}(\mathbb C[0]\xrightarrow{1\mapsto\mathrm{ev}_1}CC_{\rm cont}^\bullet(E))$ | 普通连续 cyclic cochain cofiber；$[\tau_S]$ 的零次类 | 已在迹异常稿 T4–T6 证明；强对偶拓扑另给 |
| $C_{\rm rel}^\bullet(X_S,U_S)$ | 给定 completed restriction 后的反向 cochain cone | 只有 audit_two 前代数箭头为实际完成；audit_three 的完成化前件未提供 |
| $\mathfrak C_{\rm CCM}=\operatorname{Coker}_{\rm sep}(\rho^\natural)$ | 全局 cyclic-module 的分离余核，靶含 fiberwise trace-class operators | 全局来源及正式 `CCM07-T4.16 THM` 依其自身 HYP 使用 |
| $(\operatorname{Pic}(\widetilde{\operatorname{Spec}\mathbb Z}),\widetilde\eta)$ | 原文拟比较的几何 pair；已知 divisor/isomorphism-class 资料 | 本阶段未给 ringed stack、equivariant groupoid 或卷积代数 pair |

**PROOF / 类型说明。** 第一对象的左端是一个复形，映射 $1\mapsto\mathrm{ev}_1$ 为 cochain map；T6 的具体反例说明 $\mathrm{ev}_1$ 不是卷积 augmentation。因此不能将此 cofiber 写成一个代数 restriction 的 cone。第二对象的 pullback 方向由 audit_three 固定；第三对象的 operator-valued cyclic-module 靶也不是前两者的标量上链靶；第四对象的同构类资料未定义相应卷积 algebra map。相同的“relative”字样不能消除这些类型差别。

**CHECK / OPEN。** 这里没有证明四者不可能同构；结论是交付资料没有给比较箭头，不能声称它们已被识别。全局已有 $\rho^\natural$ 不是 Picard 实现，更没有自动提供有限 $S$ 的独立 completed open algebra。

<a id="audit_six"></a>

## audit_six — CLAIM：相对异常类的比较仍缺实际映射（PLAN）

**HYP。** 仅登记 FTA:5624–5679 的具体停点；一般 formal comparison 规格以固定 GH IT01/C20 为 DEP，bornology 的分型以 SC02/SC06 为 DEP，不另提一套通用证明。

**PROOF / 类型说明。** 本阶段实际完成的最长箭头为

$$
\mathcal A_{X,S}^{\rm pre}\xrightarrow{\rho_S^{\rm pre}}\mathcal A_{U,S}^{\rm pre}.
$$

从它到 $[\tau_S]\in H^0(Q_{\rm an})$ 之间没有实际 cochain map、比较中间复形或 class lift。即使假设了 audit_three 的完成化两端，仍需给定方向清楚的映射/zigzag 及同一个类的两侧像；若目标是等同两种理论，还需在具名 derived bornological 范畴证明 quasi-isomorphism。$H^0(Q_{\rm an})=E'/\mathbb C\mathrm{ev}_1$ 的向量空间等式不提供这些资料。

**CHECK / OPEN。** strictness、相关完成和 restriction kernel 的 H-/quasi-unitality、completed tensor、excision、Morita bimodule/fiber trace、global localization 和 Picard 箭头均未由 audit_two 取得。本稿没有调用未核假设的 Meyer/Voigt 定理作为承重输入，也没有运行有限 pilot 或构造新比较。
