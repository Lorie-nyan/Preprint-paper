---
route: [A.4, A.5, C]
outcome: PLAN
formal_record: false
stage: baseline-and-normalization-freeze
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
---

# 内积、测度、算子类型与极限规范

## CLAIM / HYP：后续转写的固定字典

本文件固定 24 项规范。它是提取规格和冲突台账，公式按所列来源定位使用；不在本阶段展开或接收其新证明。SJW/FTA 行号及文件别名见[来源记录](source-record.md)。同一字母出现在不同模型时必须增加模型下标，只有给出实际域、归一化和识别映射后才允许换写。

判决词为“采用原文”“采用附录更正”“类型分开”“未统一，暂缓”。未统一的项在后续证明中保留条件或停止于接口，不自行补造定理。记录状态以[正式记录快照](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)为准。

## SOURCE / DEP：Jacobi 与 Sonin 字典

### N01：内积与 Green 形式——采用附录更正

使用第一变量共轭线性的内积

$$
\langle f,g\rangle=\int\overline f\,g\,d\mu.
$$

对采用正非对角系数 $A_n$ 的递推，固定

$$
[u,v]_N=A_N(u_{N+1}\overline{v_N}-u_N\overline{v_{N+1}}),
\qquad
\langle v,T_{\max}u\rangle-\langle T_{\max}v,u\rangle=[u,v]_\infty.
$$

等价形式为 $\langle T_{\max}u,v\rangle-\langle u,T_{\max}v\rangle=\overline{[u,v]_\infty}=-[v,u]_\infty$。SJW 主稿 Chapter 8 将后一左端直接等同于 $[u,v]_\infty$，不相容；附录 F 已指出。SOURCE：SJW:C:95-126、F:622-685，`p03:eq:correct-green`。后续 J-WEYL/J-SONIN 的边界矩阵必须遵守此共轭位置；原稿不改字节。

### N02：循环测度与概率测度——采用原文，常数显式保留

令 $P_S=S\setminus\{\infty\}$，

$$
r_{P_S}(s)=\prod_{p\in P_S}|1-p^{-1/2+is}|^2,
\quad dm_S=r_{P_S}^{-1}dm_\infty,
\quad d\mu_S=(Z_\infty/Z_S)r_{P_S}^{-1}d\mu_\infty.
$$

$dm$ 是未重归一化循环测度，$d\mu=Z^{-1}dm$ 是概率测度。矩算法使用的概率矩与 CCM 循环模型不能漏掉 $Z$。SOURCE：SJW:C:95-126、I:193-240。DEP：`A-THETA-MULTIPLIER THM`、`CCM24-T4.6 THM`；既有结论按其实际测度使用。

### N03：theta 转移与正交投影——类型分开

未归一化模型中 $T=M_r:L^2(dm_\infty)\to L^2(dm_S)$，$T^*=I_{S\to\infty}$，$T^*T=M_r$。概率模型改为 $T_{\mathrm{prob}}=\sqrt{Z_S/Z_\infty}M_r$，其伴随为 $\sqrt{Z_\infty/Z_S}I$，Gram 仍为 $M_r$。复 Euler 乘子坐标是另一表示，不能与模平方乘子混用。

对有界可逆 $B$ 和原正交投影 $P_M$，冻结 $G_M=P_MB^*BP_M|_M$ 与

$$
P_{BM}=B\iota_MG_M^{-1}\iota_M^*B^*.
$$

$BP_MB^{-1}$ 只先作为相似幂等；它正交需要相应度量约化条件，不能从 Hilbertian 同构直接推出。SOURCE：SJW:G:185-257、I:193-300。涉及 $B$ 的伴随须同时声明两端 Hilbert 空间。

### N04：Jacobi 指标与 Hankel 大小——采用原文

取 $J e_n=a_ne_{n+1}+a_{n-1}e_{n-1}$，$a_{-1}=0$；首一 $P_n$ 范数记 $h_n$，$a_n^2=h_{n+1}/h_n$。若 $\Delta_n$ 为 $n\times n$ Hankel 行列式，$\Delta_0=1$，则 $a_n^2=\Delta_{n+2}\Delta_n/\Delta_{n+1}^2$。CCM 的 $D_n$ 使用 $(n+1)\times(n+1)$ 大小，必须平移指标。

SOURCE：SJW:C:143-169、D:111-223。DEP：`CCMq24-P3.1 THM`、`CCMq24-C4.2 THM`。非归一化正交多项式、首一多项式与正交归一基不互换。

### N05：dilation、prolate 尺度与非对角符号——采用原文

固定 $S=-i(x\partial_x+1/2)$，$e^{itS}f(x)=e^{t/2}f(e^t x)$。SJW 的算子表达式为

$$
W_\lambda=-J_S^2+2\pi\lambda^2(4N+1)-\tfrac14.
$$

若另写 $-J^2+\rho^2N+c$，仅在同一 $J,N$、同一域的识别下取 $\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-1/4$。原始步长二分块的非对角项为负；使用正 $A_n$ 的递推时先作块内 $u_n\mapsto(-1)^nu_n$ 的酉规范变换，不能把两个递推符号拼接。

SOURCE：SJW:C:127-190、BLOCK、F:62-186。此 $\lambda$ 不能无换元直接识别路线 C 的增长参数。

### N06：形式 q、实际 q、sigma 与极限顺序——类型分开

| 参数 | 冻结含义 | 不允许的替代 |
|---|---|---|
| SJW 单素数形式 $q$ | 固定素数频率上的扰动变量，取 $q=0$ 的形式系数/导数 | 不写成多个自然 $1/p$ 参数联合光滑，也不写成固定非零 $q$ 的全阶渐近 |
| audit_twenty_seven 首阶共振参数 | 频率 $\log p$，实际 $r=p^{-1/2}$，$\rho=r/(1+r^2)$ | 不用形式 $q$ 的导数替代其有限指标余项 |
| 路线 C 实际响应 | 固定 $p=2$、$\omega=\log2$、$q_C=2^{-\sigma}$、$\sigma\in[1/4,3/4]$ | 不与 FTA 固定 $r=2^{-1/2}$ 或 SJW 的共同 q 邻域混写 |
| SJW 二次块漂移 | 先取形式 $[q^2]$，再取大指标极限 | 不交换为“先固定 q，再令指标趋无穷” |

SOURCE：SJW:D:331-446、E:541-647；DEP：`A-NO-Q-EXPANSION THM`、`A-RESONANCE-FIRST-ORDER THM`、`C-PRIME2-RESPONSE-DECAY THM`、`C-PRIME2-CUBIC-COMPRESSION THM`。多个自然 q 参数不可微与单素数共同可微展开否证是不同量词。

### N07：渐近层级与实际递推解——类型分开

有界首一范数比、逐项 $o(1)$、块首项、带权 $\ell^1$ 余项和实际差分解的误差是不同输入。固定参数结论必须注明常数是否随参数变化。抽象 coboundary 反例只否定该组抽象前件的充分性，不是实际 Euler 链的反例。

非临界分类使用原文完整漂移与可和余项；临界 $\theta=0$ 不继承该分类。纯无穷位实际差分解的增量须单独核准，`UNVER-DISCRETE-WKB-ERROR OPEN` 不由首项结清。SOURCE：SJW:D:656-731、E:149-510、670-737、F:187-621。

### N08：缺陷与补偿项——两套公式分开，未统一项暂缓

CCM23 字面缺陷与 q-series 多出的 `-1/2` 分开命名，不合并其极限或常数项；$-4iD$ 的消去与残存 $4iD_S$ 也按具体规范分别记录。SOURCE：SJW:C:192-213。

SJW:C:304-318 的 $R_\gamma$ 载体类型和 `gamma^{\pm2}`/`|gamma|_p^{\pm2}` 缩放未统一。后续不接收该补偿式为已证恒等式；先保留其风险定位，不推导所有 correspondence 载体的否证。

### N09：定义域与 Sonin 作用——类型分开

前算子域 $c_{00}$、最小闭域、最大域、边界商与所选自伴域逐层声明。$Q\operatorname{Dom}(T_{\max})\subseteq\operatorname{Dom}(T_{\max})$ 与 $Q$ 约化某个自伴实现不同；边界签名平衡给出的是不变 Lagrangian 族，不能选出唯一边界角。

纯 Jacobi–分次 $W_\lambda$ 不能替代 adelic Heun 候选。SOURCE：SJW:G:400-727、I:409-500；DEP：`A-WEAK-SONIN-PHASE THM-COND`、`UNVER-SEMILOCAL-DEFICIENCY OPEN`、`UNVER-C-PROLATE-REALIZATION OPEN`。

### N10：零参数、预解与半轴投影拓扑——类型分开

零参数确定实现为 $W_0=-J_S^2-1/4$。对同一固定有限位集、扩张同一有限支撑前算子的任意逐项自伴扩张，$\lambda\to0$ 的结论按强预解使用；负谱/Sonin 投影的强极限按相应原文实现使用，不能据此选正参数边界角或得到范数、秩、迹范数控制。

正参数的共同域/图平凡化、边界三元组正则性另设 HYP。范数预解加零点附近间隙不足以推出整个负半轴投影范数连续，须排除从无穷端逃逸。SOURCE：SJW:F:537-581、H:90-315、414-672、756-1037；固定正参数边界角谱流及 LC 预解 HS 只复用 `S-LCO-SPECTRAL-FLOW THM`。

### N11：局部 H1–H5 与 genuine type——类型分开

H1 验域/自伴，H2 验带宽或核，H3 验声明的 Fourier/Weyl 关系，H4 验完整 Borel/dilation Euler 数据，H5 验 Sonin 域约化。H4 不要求紧方向本身具有 Euler 测度；已有球真空 Poisson 权时不再重复加权。

标量 Laurent、矩阵 type、genuine cover、小 type 和 `p=2` 全紧子群分别验收。pinching 的有限带宽自伴原型不等于 genuine B2；全部矩阵缺陷方程和三基酉桥仍需实际构造。SOURCE：SJW:J:74-626、715-901；既有普通 Lie no-go 仅在 `A-WEILREP-ONLY-POLY-G THM`、`A-WEILREP-NO-PADIC-LIE THM` 的候选类内引用。

## SOURCE / DEP：迹异常、局部核与几何字典

### N12：两种 Fourier 与半密度——采用原文

FTA 的 $S=\{2,\infty\}$、$\Gamma=\{\pm2^n\}$、$G\simeq\mathbb Z_2^\times\times\mathbb R$。紧因子 Haar 总质量 1，$\nu=e^t$，群 Fourier 为

$$
\widehat F(\chi,\xi)=\int F(k,t)\overline{\chi(k)}e^{-it\xi}\,dk\,dt,
$$

逆变换带 $1/(2\pi)$。无穷位加性 Fourier 的 $e^{-2\pi ix\xi}$ 属另一变换；Tate $\psi_2$ 的 conductor 为 $\mathbb Z_2$，平方为反射，商上才得到相应恒等作用。SOURCE：FTA:521-680。紧角色相位和实 Fourier 相位不互相改符号。

### N13：sharp、Mellin 与算术符号——采用原文

$$
h^\sharp(k,t)=e^{-t}\overline{h(k^{-1},-t)},\quad
F=e^{t/2}h,\quad
F^*(k,t)=\overline{F(k^{-1},-t)},
\quad\widehat F(\chi,\xi)=\mathcal Mh(\chi,\tfrac12-i\xi).
$$

半密度是声明卷积代数的 `*` 同构，不是同一个 $L^2(G)$ 范数中的自动酉变换。局部有限位离恒等贡献 $W_p^\circ$ 带正 $\log p$，完整 Weil 型中为 $-W_p^\circ$；不得因 $K_p$ 正定而改变整体有限位负号。SOURCE：FTA:521-779。

### N14：局部 Haar、PV 与两种异常——采用原文

$d_p^\times u=(\log p)/(1-p^{-1})\,dx_p/|u|_p$，壳质量 $\log p$；$d_\infty^\times u=du/(2|u|)$，不同于 $dk\,dt$。PV 的分子为 $h(\iota_v(u)^{-1})$，转到 F 坐标多 $|u|_v^{1/2}$。

改变加性角色带来 $(\log|\alpha|_v)h(1)$；改变 profile 的一阶矩带来 $2m_1(a)h(1)$。这是两个不同机制，不能当同一参数规范。SOURCE：FTA:681-779、6373-6468。

### N15：cutoff 与迹的类型——类型分开

固定 $R_\Lambda=\widehat P_\Lambda P_\Lambda$ 的顺序；它不自动是正投影。$\ell_T(h)$ 是对角标量核积分。$\ell_T=\operatorname{Tr}(R_\Lambda U(h))$ 仅在另有迹类等前件时使用。

FTA 原文在 803–806 行已经作此区分。本阶段不把它标成原文新错误。`C98-T3 THM` 是局部域迹类公式，`C98-T4 THM` 是有限 S 的标量核公式；`UNVER-C98-VII-TRACE-CLASS OPEN` 保留。SOURCE：FTA:780-838。平滑核算子迹也不等于未平滑作用的逐零点普通迹。

### N16：严格 LF、profile 与异常商——采用原文

$E_{m,A}=C(K/U_m)\otimes\mathcal D_A$；有界集落在固定 conductor 和固定紧对数支撑阶段。profile 支撑固定在共同窗 $A_0$、$L^1$ 范数受控且质量为 1，不能默加导数有界或允许支撑随截断无限扩张。

有限部为 $\mathrm{FP}_a=\tau_S+2m_1(a)\mathrm{ev}_1$。异常线的闭性和 $E'_b/\mathbb C\mathrm{ev}_1$ 的 Hausdorff 强对偶商单独使用；固定窗的真实 profiles 不填满整个复 torsor。SOURCE：FTA:840-1442、1633-1738。

### N17：ordinary cyclic cochain 与 cone 方向——采用原文

采用原稿 $CC_{\mathrm{cont}}^\bullet(E)$ 的 ordinary 非周期上链，原复形在 $n\ge0$；映射为 $\mathbb C[0]\to CC_{\mathrm{cont}}^\bullet(E)$、$1\mapsto\mathrm{ev}_1$。这里 $\mathbb C[0]$ 不代表标量代数的整个循环复形，$\mathrm{ev}_1$ 不是卷积 augmentation。

$$
Q^n=CC_{\mathrm{cont}}^n(E)\oplus\mathbb C[0]^{n+1},
\qquad d_Q(\phi,c)=(b\phi+\iota(c),-dc).
$$

低次数是 $Q^{-1}=\mathbb C\xrightarrow{+c\mathrm{ev}_1}Q^0=E'$；$H^0$ 的向量空间同构与强对偶商拓扑分别说明。“an” 命名不构成 Meyer analytic cyclic 的识别。SOURCE：FTA:1739-1891、6446-6457。

### N18：两个局部 K 与有限逆——类型分开

FTA 固定重叠核 $K_p(i,j)=r^{|i-j|}$、$r=p^{-1/2}$。$K_p$ 正定，而 $K_p-I$ 可有正负方向，且在双边 $\ell^2(\mathbb Z)$ 上非紧。有限段的逆与双边逆的压缩存在秩二端点差，单点 $N=0$ 单列。

路线 C `C-PRIME2-CUBIC-COMPRESSION THM` 的 $K_{C,n}$ 来自原 Gamma 权 Gram/乘子模型，参数为 $2^{-\sigma}$；它的三次压缩不是 FTA 的 $K_{2,N}$ 或完整 bump Weil 型。`B-SEMILOCAL-THRESHOLD THM` 的原子移位截断也不同。SOURCE：FTA:1895-2491；audit_twenty_seven `attempts/C/variation/prime2-cubic-compression.md` §§1–3。不得仅因字母 K 相同而判重复或移用结论。

### N19：相位与两种 Tate midpoint——类型分开

复相位 $\alpha$ 对应 $D_\alpha^*K_pD_\alpha$，粗半径/模长/degree 不保留完整两模自相关。Poisson 半径是算术输入的 $p^{-1/2}$；复 Tate 商的固定点/环域中点不自动产生所需 $p$ 作用或二阶群作用。

SOURCE：FTA:2492-2901；已有 C1–C3 AF 的 p-adic annular Frobenius 下降另属固定 untilt 上的对象。两者不能借用名称互相完成。

### N20：untilt、距离、degree 与 gallery——类型分开

固定 untilt 的 $B_{\mathrm{dR}}^+$ rank-2 格树以 $\xi$ 为一致化参数，$p$ 为单位；树的分支不局部有限。算术核尺度 $(\log p)/2$ 由原算术模型输入。

对相对型 $(a,b)$，projective distance 为 $a-b$，determinant degree 为 $a+b$。单调格修改的高度和 unreduced gallery 长度记录实际修改及历史；反向保长度、反 degree，是 dagger，不是逆。两链 HR01 反例复用已有稿；新增固定端点纤维与 tagged UCP 复合只在声明 framed/有限范围内。特征空间等距嵌入不自动满射，Schubert 特化跳变 $1-p^{-1}$ 只否定指定跨层标量范数连续模型。SOURCE：FTA:2904-3910、7251-7256。

### N21：前代数限制像与全局开性——类型分开

前代数限制的靶是实际 image 并配商 bornology；有限 $\Gamma$ 支撑条件不偷换成完成化后整个 open 代数。若所需完成化箭头实际成立，原稿拟议的相对链方向为 $\operatorname{Cone}(CC_\bullet(\mathcal A_X)\to CC_\bullet(\mathcal A_U))[-1]$，对偶上链方向为 $\operatorname{Cone}(CC^\bullet(\mathcal A_U)\to CC^\bullet(\mathcal A_X))$。这是带完成化前件的候选规格，未在本阶段构造；也不因符号相似与 N17 的异常 cofiber 合并。

全局 restricted-product adele 拓扑下 idele locus 非普通开集，半局部有限积的开性不能移过去。已有全局 cyclic module 箭头不等于本稿缺失的 Picard/半局部完成化比较。SOURCE：FTA:5516-5680、5710-5754；完成化、切除、H-unital、Morita/fiber-trace 仍是分开的门。

## SOURCE / DEP：完整压缩与准入字典

### N22：bump 空间、两矩与 Gram——采用原文

固定 $L=\log2$、$\ell=L/8,L/10<L/4$；$\psi$ 为原稿实偶、$L^2$ 范数 1 的 bump，不交平移产生原始正交坐标。完整矩阵为

$$
M_N=T_{\infty,N}-L(K_{2,N}-I)+R_N^*J_0R_N.
$$

两项 Mellin 值的 degree/codegree 是解析矩条件，和 N20 的 determinant degree 无关。$B_N$ 的列 $\sqrt2e_j-3e_{j+1}+\sqrt2e_{j+2}$ 恰生成本原域，维数 $N-1$；只有精确 $R_NB_N=0$ 后才消去极点项。$H_N=B_N^*M_NB_N$ 与 $G_N=B_N^*B_N$ 分开，广义谱满足 $H_Nx=\lambda G_Nx$，不能以 H 的普通谱代替。SOURCE：FTA:3911-4673。

### N23：Toeplitz 符号、边界与几何比较——采用原文并限定范围

无穷位符号周期化保留 $1/L$，有限位符号为 $-L(P_r-1)$，本原因子为 $(3-2\sqrt2\cos\theta)^2$。Toeplitz 本原矩阵无额外边界项须从原有限系数精确推出；完整矩阵的秩二极点项不并入有界圈符号。

裸测地线本原 Gram 的正定/行列式公式与完整 Weil 型不同。正合同保持惯性；同坐标不成比例不是所有正合同识别的否证，$N=2$ 的一维本原域不提供比例否证。SOURCE：FTA:4439-4673、5057-5174。具体负惯性仍受证书门限制。

### N24：误差预算、有限 CA 与密度传播——类型分开

端点替换、非零 lag、对角积分、Taylor 和频率尾分别计账。区间 LDL 碰零只记未认证；dyadic 中点和 Weyl 外扩必须保留严格误差范数，广义谱另验 G 正定和求解误差。十二项声明网格为 $N=2,3,4,6,8,12$ 与两项 $\ell$；companion 缺失时没有一项自动取得本阶段 CA 接收。

“指数尾解析符号 + 一个严格有限负方向”到负弧及第一 Szegő 惯性密度可转写为条件证明。具体两项 bump 的负密度继承该负方向的证书依赖；余维二与秩二只给 $O(1)$ 惯性差，不能补造密度数值或显式大 N 起点。SOURCE：FTA:4693-5383、7740-8019。

## CHECK：执行时的核对规则

1. 每项未来陈述注明所用 N 编号、实际对象、域、测度、参数范围与拓扑；不能只写“沿用标准规范”。
2. 已有 `ID STATUS` 与本区局部锚点分开。`THM-COND` 的完整 HYP、`THM-CA` 的证书依赖和 `OPEN` 的量词逐项保留。
3. 原文符号错误采用明确来源的更正并定位；尚未统一的类型保留暂缓，不静默修补。
4. 来源身份变化只重审受影响项；范数/强/迹范数、有限/无限、标量核/普通迹及 chain/cochain 不因交付格式而互换。

## OPEN / VALUE：冻结后的使用范围

24 项为后续十二份主题稿提供同一字典。N01 的选择已有原文附录依据；N08 的补偿项、N09 的实际域作用、N11 的 genuine B2、N17/N21 的完成化比较及 N24 的具体 CA 输入仍受各自准入门控制。规范冻结不改变 audit_twenty_seven 的数学状态，也不提供 RH 或真基态识别。
