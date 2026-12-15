# O3：可数谱线调制 prolate 链——一阶导数结构、截断二阶平均与亏指数二择一

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 8＋可选 2，均已处置）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 3＋可选 5＋信息 1，均已处置）；见 §11。

本地子命题 O3-COUNTABLE-LINE-AVERAGING。正式基线 audit_twenty_seven。本文件是 O3 的第六个子命题，处理 O3U（[route-c-o3-unified-chain-averaging.md](o3-unified-chain-averaging.md)）§10 的路线 (b′)：把 O3U 定理 B′ 从有限谱线推广到可数谱线。对象与 O3U 相同：一般有限 $\mathcal P$、$\sigma>0$ 的原有限支撑序列算子 $W=-J_\sigma^2+\rho^2N+cI$（$\rho,c$ 保持阿基米德规范）的极小算子 $T_0$ 沿两条 Fourier 子扇区链的亏指数。本文件的定理是**类定理**：对满足显式输入的系数列成立；对实际 $a_m(\mathcal P,\sigma)$ 只给条件式，不改变实际链的条件性。不处理自伴延拓数据、原截断（O4）与 Z1。复用正式 THM：C-ARCH-JACOBI 与经典清单条目 CLASSIC-JacobiDeficiency；复用本地已审成果 O2、O3U（列于 §1.4），不重证；T1–T11、V1–V3、J1–J3、O1、O3 前五个子命题与 O4 首个子命题的已审成果不重证。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

记号约定：「O3U (k)」「O3U 引理 x」指 O3U 的式 (k) 与引理 x；「O2 (k)」「O2 引理 x」指 [route-c-o2-modulated-chain-averaging.md](o2-modulated-chain-averaging.md) 的式与引理；「O3F」指 [route-c-o3-finite-p-truncation-obstruction.md](o3-finite-p-truncation-obstruction.md)；本文件自己的式号不加前缀。O3U 的记号（$m_j=2j+r$、$s_j=2\sqrt\kappa j^{3/2}$、$\varepsilon_j=\frac{\sqrt\kappa}2j^{-1/2}$、$\Phi$、$\mathrm{Nil}$、$\widehat N(\mu,k)$、$\mathcal S^\mu_k$、$\mathcal T^\mu_k(F)$、$\langle\cdot\rangle$、移位 $S$、$\Delta$）沿用不变；矩阵范数为 $\mathbb C^2$ 上的算子范数，$\|X\|\le\sum_{a,b}|X_{ab}|$。

## 0. 结论一览（准确量词）

1. **可数三角符号类（本地新证，初等）。** 定义 3.1 的类 $\mathcal A^\mu_k$：可数频率、系数的符号范数绝对可和的实序列。它对乘积、平移、符号乘积与指标加倍封闭（引理 3.2(a)–(d)），可按频率截断为有限三角类加任意小的尾部（引理 3.2(e)），并在加权范数 $\|f\|^\flat_{\mu,1}=\sum_{\nu\ne0}\|c^\nu\|_{\mu,1}/|e^{i\nu}-1|<\infty$ 下解同调方程（引理 3.3）。

2. **定理 A‴（给定一阶原函数、截断二阶平均的抽象定理，本地新证）。** 在 O3U 定理 A″ 的框架中，第一次平均改用一个**给定的**有界原函数 $Y$，只要求 $\Delta Y=G'-\bar N+O(j^{-1})$；第二次平均只对 $E''$ 的有限频率头部进行，尾部作为任意小的无结构项吸收。(i) $k_\infty>0$：对每个 $\tau>0$，一切解为 $O(n^{-\beta+c_A\mathfrak u+\tau})$；(ii) $k_\infty<0$：对任意大小的无结构项与每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$，存在增长 $\ge c_1e^{c_2\sqrt n}$ 的解，(ii) 不需要行列式下界，也不需要 $E''$ 的任何结构。

3. **一阶导数结构（引理 5.2）。** 对任意实序列 $d$，精确恒等式 $\varrho^{\rm q}_j+\Pi_{j+1}^2=\Delta_j(\Pi^2+F)+\varrho^{\rm rem}_j$（$F_j=h_{j-1}/(\kappa j)$）成立；在 (H1′)、(H2∞)、(H3′)、(H4′) 下，$\Pi^2+F$ 有界且 $|\varrho^{\rm rem}_j|\le K/j$，即剪切后 $(2,1)$ 元中的全部二次项是一个显式有界序列的精确离散导数加 $O(j^{-1})$。于是第一次平均的小除数只来自线性项；线性项的分子带因子 $|e^{i\Omega}-1|$，除数为 $|e^{2i\Omega}-1|=|e^{i\Omega}-1|\cdot2\cos\frac\Omega2$：**一阶小除数只出现在 $\Omega\to\pi$ 处**。

4. **定理 B‴（可数谱线调制链的亏指数二择一，本地新证）。** 设 $a_m=\alpha_m(\sigma)+\sqrt m\sum_{k}C_k\cos(\Omega_km+\varphi_k)+e_m+t_m$，谱线至多可数，$\Omega_k\in[0,\pi]$ 两两不同，$e,t$ 同 O3U (H3′)(H4′)，并且
$$\text{(C)}\qquad \sum_k|C_k|\,w(\Omega_k)<\infty,\qquad w(\Omega):=\frac1{\cos(\Omega/2)}\ (0\le\Omega<\pi),\qquad w(\pi):=1 .$$
则对一切 $\lambda>0$，有效刚度精确地为 $k_\infty=1-C_\pi^2/(2\pi\lambda^2)$（$C_\pi$ 为 $\Omega_k=\pi$ 那条线的 $C_k\cos\varphi_k$，没有这条线时为 $0$），并且：(i) $C_\pi^2<2\pi\lambda^2$ 时两条链上一切解为 $O(j^{-3/4+c_*\eta+\tau})$（任意 $\tau>0$，$c_*$ 同 O3U (18)），$c_*\eta<\frac14$ 时 $\mathrm{def}(T_0)=(2,2)$；(ii) $C_\pi^2>2\pi\lambda^2$ 时对任意有界的无结构余项 $\mathrm{def}(T_0)=(0,0)$；(iii) 临界情形不判定。**所需的分离条件只有 (C)**：不要求谱线之间的任何分离，不要求和频、差频或任何更高阶组合频率远离 $0$ 或 $\pi$，不需要 Diophantine（Baker 型）输入。代价：谱线有无穷多条且 $\eta=0$ 时只得指数 $-\frac34+\tau$（任意 $\tau>0$）；谱线有限时 $E''$ 的表示有限，$\eta=0$ 时与 O3U 一样得 $-\frac34$（注 6.3）。

5. **共振对与 O3U 推论 7.3 的可数版本（推论 6.1、6.2）。** 没有 $\pi$ 线时，满足 (C) 的可数谱线代理链对一切 $\sigma>0$、$\lambda>0$ 两链极限圆；可数多个精确共振对 $\Omega_k+\Omega_l=\pi$ 不产生额外均值，不进入与 $2\pi\lambda^2$ 比较的常数（门槛只依赖 $C_\pi$）。A 路线频率 $\Omega_\gamma=4\arctan\gamma-\pi$ 满足 $\cos\frac{|\Omega_\gamma|}2=\frac{2\gamma}{1+\gamma^2}$，故 (C) 等价于 $\sum_\gamma|C_\gamma|\frac{1+\gamma^2}{2\gamma}<\infty$；$\gamma$ 有界时（初级集加近 1 族），(C) 就是振幅绝对可和。

6. **条件推论 7.1（THM-COND）与 $\{2,3\}$ 的读数。** 以可数谱线输入 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 代替 O3U 的 $(\mathrm S_{\mathcal P,\sigma})$，O3U 推论 8.1 的三条结论逐字成立。$(\mathrm S_{\mathcal P,\sigma})\Rightarrow(\mathrm S^\infty_{\mathcal P,\sigma})$，而由 O3U 引理 8.2 后者严格更弱。$\{2,3\}$：若 A 路线的共振律在「初级集加近 1 族、振幅绝对可和、振幅为常数、余项具有 $\eta$ 分解」的读法下成立，则 $(\mathrm S^\infty_{\{2,3\},1/2})$ 成立且没有 $\pi$ 线（近 1 族的频率趋于 $0$，不趋于 $\pi$），于是对一切 $\lambda>0$ 为 $(2,2)$；各前提的状态（`CONJ`／`NUM`／假设）分列于 §7。

7. **不满足条件的配置（§8；严格部分与 `NUM` 分开）。** 严格：临界情形与 (C) 不成立的配置不在定理内；(C) 中 $\pi$ 附近的部分能否删去，本文件不判定。`NUM`（不承重，前渐近）：无穷族 $\Omega_k=\pi-2^{-k}$、$C_k=A2^{-k/2}$ 满足 $\sum|C_k|<\infty$，没有 $\pi$ 线，但不满足 (C)。所算的是它的 29 线截断，(C) 对截断成立，定理 B‴ 与 O3U 定理 B′ 预言截断的包络最终为 $O(j^{-3/4})$。$j\le10^6$ 只含 $k\le9$ 的穿越（其中落在 $[10^2,10^6]$ 内的约 6 次）；在这一窗口内，相对 $j^{-3/4}$ 的包络在每次穿越 $j_k\approx\kappa/(4(\pi-\Omega_k)^2)$ 处跳变，跳变不衰减，$A=3$ 时 $\sum_{j\le10^6}|u_j|^2$ 达 $10^{69}$ 以上。把衰减加快到 $C_k=A2^{-3k/4}$（$\sum_kC_k^2/(\pi-\Omega_k)<\infty$），放大的增速下降（$A=1$ 时稳定）。读法：定理的常数不受 $\sum|C_k|$ 控制，随近 $\pi$ 的穿越次数增长。对无穷族，注 8.2 的启发式（每次穿越的对数放大约为 $C_k^2/(\pi-\Omega_k)$，未证）预测放大不停止。这只是 (C) 的近 $\pi$ 部分可能不可删去的迹象，不是证据。

**文献定位。** 「本地新证」指本文件给出的完整证明，不主张文献优先权（对外写「据我们所知」）。定理 A‴ 属于离散 Harris–Lutz／Benzaid–Lutz 型平均方法；引理 5.2 是初等代数恒等式；双曲情形沿用 O3U 的锥论证；注 8.2 的参数共振图像只作启发，不承重。本文件不引用、也不依赖未经直读的文献。

**未证断点。** $(\mathrm S^\infty_{\mathcal P,\sigma})$ 本身；临界情形 $C_\pi^2=2\pi\lambda^2$；(C) 不成立（谱线在 $\pi$ 附近累积）时的二择一；谱线有无穷多条且 $\eta=0$ 时去掉 $\tau$（路线 audit_two）；可数谱线类带渐近意义的边界数据，即 O3B 定理 C 的 Levinson 图卡在可数谱线下是否存在（O3B 注 5.2 的标架图卡对一切极限圆链成立，不在断点内）。O3 保持 `partially_proved`；本地子命题 O3-COUNTABLE-LINE-AVERAGING 经独立复核后记为 `reviewed`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

## 1. 目标、对象与范围

### 1.1 对象

对象、参数与链方程逐字沿用 O3U §1.1 与 O3U (1)–(3)：$w_{\mathcal P,\sigma}(t)=|\mathcal L_{\mathcal P}(\sigma+it)|^2$，$J_\sigma$ 为其 Jacobi 矩阵（$b_n=0$、$a_n>0$，O3U 引理 3.1′），$\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-\frac14$、$\kappa=16\pi\lambda^2$，$W=-J_\sigma^2+\rho^2N+cI$，$T_0$ 为 $W|_{c_{00}}$ 的闭包，$T_0=T^0\oplus T^1$，链 $r$ 的方程为 O3U (3)，$Q_j=\rho^2m_j+c+\Phi(a,a)_{m_j}$，$A_j=a_{m_j}a_{m_j+1}$，一阶系统与标度为 O2 (21)(22)。本文件的定理只用一个正数列 $(a_m)$ 及 $b_m=0$，与实际权无关；实际 $a_m(\mathcal P,\sigma)$ 只在 §7 的条件式中出现。

### 1.2 已覆盖与准确承载

- O3U（本地 reviewed）：有限谱线定理 B′、推论 7.3（有限谱线代理链无额外均值）、引理 8.2（无穷谱线与有限谱线形式不相容）、§10 的路线 (b′) 草图。草图有三点观察：(1) $(2,1)$ 元除 $O(j^{-1/2})$ 外是精确导数；(2) 对角元第一次平均的比值为 $1/(2|\cos\frac\Omega2|)$；(3) 第二次平均「需要振幅乘积除以频率差可和一类的分离条件」。本文件把 (1) 加强为精确的引理 5.2：余项为 $O(j^{-1})$，$O(j^{-1/2})$ 的线性部分移入 $E$。本文件还证明 (3) 所预期的二阶分离条件**不需要**（定理 A‴ 的截断第二次平均）。
- O2（本地 reviewed）：§4 的符号类、三角类与演算（定义 4.1–4.2、引理 4.3–4.5），定理 A 第 2、3 步的展开，(21)(22) 一阶系统，引理 6.3 的证明，(31)(32) 预剪切，引理 7.1、推论 7.1′。
- O3F（本地 reviewed）：引理 1.3（由 CLASSIC-BakerLinearForms 得到的 $\mathcal P$-单位间隙）。本文件**不用**它；§2 的 audit_two 行说明它在哪条路线中会出现。
- 正式记录的准确状态见 §1.4。A 路线对 $d_n$ 的频率律、选择规则、振幅与余项形式都不是定理（`CONJ`／`NUM`）；对驱动项 $\mathcal C^{(k)}_{nn}$ 的频率律是 THM（A-FREQ-IS-GUDERMANN）。它们只出现在 §7、§8 的条件式与读数中。

### 1.3 本文件证明什么、不证明什么

证明：引理 3.2、3.3；定理 A‴；引理 5.1–5.3；定理 B‴；推论 6.1、6.2；推论 7.1，作为以 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 为显式输入的条件式。不证明：$(\mathrm S^\infty_{\mathcal P,\sigma})$，或任何关于实际 $a_m(\mathcal P,\sigma)$ 的渐近；临界情形；(C) 不成立时的任何结论（§8 只有 `NUM` 与启发式）；自伴延拓数据；原截断。数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它；其余只用于定位、比较或数值对照。

| 记录或成果 | 状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md；Akhiezer 第 1、4 章；Schmüdgen 第 6 章 | 亏指数为 $(0,0)$ 或 $(1,1)$；$(1,1)$ 当且仅当 $\sum\lvert P_k(i)\rvert^2<\infty$ | 是（经 O3U 引理 3.1′、O2 引理 7.1 与推论 7.1′） |
| von Neumann 延拓理论 | 背景 | — | 亏指数相等时存在自伴延拓 | 是（只经 O2 引理 7.1） |
| 04-ROUTE-C.md §C.1–§C.2 | 正文 | 第 18–26、113–125 行 | 对象与参数规范 | 是（经 O3U §1.1） |
| C-ARCH-JACOBI | THM | [Gamma／Jacobi 输入](../inputs/classical-inputs.md) §2（`C-ARCH-JACOBI`） | 参照 $\alpha_m(\sigma)=\sqrt{(m+1)(m+\sigma)}$ | 是（经 O3U 引理 3.2） |
| O3U 引理 3.1′、3.2、4.1（(I1)(I2)），(4)（$\widehat N$），定理 A″ 证明第 1、4–6 步（含 (12)）与 (ii) 证明中的 $V^-_\infty$，引理 5.1（锥，含 (13)），(7)，(16)，§6.1 的标准形化归，(18)，(19)–(21)，引理 6.1′(a)–(c)(e)，引理 6.3′ 的证明 (i)–(v) 与 (24)，§6.4 的 (25)(26) | 本地 reviewed | proofs/route-c-o3-unified-chain-averaging.md | 分链、参照、精确恒等式、$\widehat N$、剪切与对角化、锥、记号 $C_\pi,\bar C,\mathfrak c$、标准形、链势分解、界、预剪切 | 是 |
| O3U 定理 B′、推论 7.3、引理 8.2、$(\mathrm S_{\mathcal P,\sigma})$ 与推论 8.1、§10 (b′) 草图 | 本地 reviewed | 同上 | 被推广或比较的结论；条件式的模板 | 否（引理 8.2 只在 §7 用于说明 $(\mathrm S^\infty)$ 严格更弱） |
| O2 §4（定义 4.1–4.2、引理 4.3–4.5），定理 A 第 2、3 步，(11)(12)，(21)(22)，引理 6.3 的证明，(31)(32)，引理 7.1，推论 7.1′ | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 演算、展开、剪切、一阶系统、矩阵元、预剪切、极限点判据 | 是 |
| O3F 引理 1.3 | 本地 reviewed | proofs/route-c-o3-finite-p-truncation-obstruction.md | — | 否（不用；§2 audit_two 行与 §7 说明） |
| CLASSIC-BakerLinearForms | 经典清单 | 91-SOURCES.md（Baker, *Transcendental Number Theory* 第 2–3 章） | — | 否（不用；§2 audit_two 行说明其常数依赖所取的代数数组） |
| CLASSIC-KroneckerWeyl | 经典清单 | 91-SOURCES.md（Hardy–Wright 第 XXIII 章；Kuipers–Niederreiter 第 1 章） | — | 否（不用：本文件的平均是逐频率的代数同调方程，不需要等分布） |
| A-JACOBI-RESONANCE（含 note (c)(d) 与 ⛔ 更正） | CONJ | route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 4.2；numerics -1b | 共振律形式、求和范围更正、二次谐波 | 否（§7 条件式前提的来源） |
| A-CLOSURE-DEFECT | NUM | route-a/legacy/attempts/semilocal/no-pearson-closure.md Sec 3–5；numerics -B1.3-numerics.py、-B1.3-precurs.py、-B1.3-precurs2.py | 选择规则、$\{2,3\}$ 振幅表、近 1 族 | 否（§7、§9 [D]） |
| A-RESONANCE-SPECTRUM | NUM | route-a/legacy/attempts/semilocal/single-prime-resonance.md Sec 7.1, 7.2, 7.4 | 单素数谱：主线、$O(1)$ 二次谐波、$O(n^{-1/2})$ 余项 | 否（§7 余项形式的读数） |
| A-RESONANCE-FREQ-ARITH | THM | route-a/legacy/attempts/semilocal/no-pearson-closure.md Prop B, Cor 2.1 | concl (a)：$e^{i\Omega_\gamma}=-(1+i\gamma)^4/(1+\gamma^2)^2\in\mathbb Q(i)$，$\Omega_2+\Omega_3=\pi$ 等频率关系是 Gauss 整数分解；concl (b)：候选频率集 $\{\Omega_\gamma:\gamma\in\Gamma_+\}$ 在模 $\pi$ 下有无穷 $\mathbb Q$-秩（该记录 note：这是关于频率集的陈述，不是关于观测支撑的陈述） | 否（例子；§2 audit_two 行；§7） |
| A-FREQ-IS-GUDERMANN | THM | route-a/legacy/attempts/semilocal/single-prime-resonance.md Thm 5、Cor 5.1–5.2 | $\Omega_\gamma=2\,\mathrm{gd}(\log\gamma)$；只关于驱动项 $\mathcal C^{(k)}_{nn}$，不是关于 $d_n$ | 否（§7 前提的状态） |
| UNVER-RESONANCE-LAST-STEP | OPEN | route-a/legacy/attempts/semilocal/single-prime-resonance.md §6、§7.2、§7.3 | 单素数共振律余下的一步 | 否（§7 前提的状态） |
| A-MOMENTS-LATTICE | THM | route-a/legacy/attempts/semilocal/moments-and-integrality.md Lemma A, Prop B, Cor B1 | 秩 $\ge2$ 时矩的 Diophantine 部分（近 1 族的背景） | 否 |
| CCM24-T1-S4 | THM | CCM24 Thm 1（证明见 Prop 4.1(i)(iii)、Prop 4.2） | 半局部谱测度 $\lvert\prod_vL_v(\frac12-is)\rvert^2ds$（权的来源） | 否（背景） |
| A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-SEMILOCAL-HAS-BANDS | NUM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Prop 4.3；route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 8、Thm 9、Cor 9.1–9.2、Prop 10 | 真链与单频代理链的极限圆迹象；禁带 | 否（§9 的比较） |
| A-FLOQUET-NO-BLOCK、BLOCKED-A-FLOQUET-BLOCK | NUM、WARN | route-a/legacy/attempts/semilocal/floquet-block-refuted.md（A-FLOQUET-NO-BLOCK 为 §7、数值 N5、N6） | Floquet 路线的阻断 | 否（§2 audit_four） |
| S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27 | THM | shared/legacy/attempts/extension-flow.md Sec 3；route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | $\sigma=\frac12$ 阿基米德链极限圆；链公式、Kato 论证不可用 | 否（相容性） |
| C-PRIME2-RESPONSE-DECAY、C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT | THM | [Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `thm:response`（§12 完整证明）；[Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `prop:gramidentity`、`eq:gramidentity`；[Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `thm:arcsine`（§12 完整证明） | 仅 $\mathcal P=\{2\}$ 的定性信息 | 否（不用；O3U 注 8.3 已说明它们不足以决定亏指数） |
| UNVER-C-PROLATE-REALIZATION | OPEN | route-c/legacy/attempts/variation/weight-variation.md §7；04-ROUTE-C.md §C.2 | 原目标；O3 为子问题 (i) 的一般参数部分 | 目标，不是输入 |

## 2. 路线比较

记号见 §4–§5：剪切后的一阶系统 $I+\varepsilon_jG'_j+\cdots$，$G'$ 的对角元为 $\pm\Pi_{j+1}$（线性于谱线），$(2,1)$ 元含二次项；第二次平均的对象 $E''$ 含二至四次的谱线乘积。

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 未证断点／结论 |
|---|---|---|---|---|---|
| audit_one：精确导数结构加截断第二次平均（**选择**） | 引理 5.2 把一阶二次项写成显式有界序列的精确导数；线性项逐频率解同调方程，所需加权范数就是 (C)；第二次平均只对 $E''$ 的有限头部，尾部吸收入无结构项 | (C)、O3U (H3′)(H4′)；O3U、O2 的已审步骤 | 同 O3U：链闭包，$T_0^*=T_{\max}$（O3U 引理 3.1′，即 O2 引理 3.1） | 谱线有无穷多条且 $\eta=0$ 时指数为 $-\frac34+\tau$；椭圆侧的 $c_*\eta$ 同 O3U；对频率配置与 $\lambda$ 无损失 | 定理 A‴、B‴；临界情形与 (C) 不成立的配置除外 |
| audit_two：全频率二阶平均（KAM 型） | 对 $E''$ 的全部可数频率解第二个同调方程 | 二阶及三、四阶组合频率 $2(\pm\Omega_{k_1}\pm\cdots)$ 的加权可和性 $\sum_\omega\lVert e^\omega\rVert/\lvert e^{i\omega}-1\rvert<\infty$。对近 1 族内的差频与和频，O3F 引理 1.3 给多项式型下界：$\gamma,\gamma'$ 有界时 $\lvert\Omega_\gamma-\Omega_{\gamma'}\rvert\asymp\lvert\log(\gamma/\gamma')\rvert>\lVert e(\gamma/\gamma')\rVert^{-C_{\mathcal P}}$（和频同理，换为 $\gamma\gamma'$）。一般组合是 $\log e^{i\Omega_\gamma}$ 的线性型（$e^{i\Omega_\gamma}\in\mathbb Q(i)$，A-RESONANCE-FREQ-ARITH），接近 $\pi$ 的和频关系是加法关系，不由引理 1.3 控制；CLASSIC-BakerLinearForms 的常数依赖所取的代数数组，对无穷多个 $\gamma$ 不一致，需要带高度依赖的有效形式（不在 91-SOURCES） | 同上 | 多一项算术输入，并要求振幅衰减快于除数下界 | 收益：$\eta=0$ 时去掉 $\tau$，并可望给出可数谱线类的 Levinson 型渐近（带渐近意义的边界数据所需）；本次记录不做。§9 [D] 显示近 1 族的二阶除数确实趋于 $0$；[U] 显示有限谱线方法所需的二阶加权范数 $\Sigma_2$ 随谱线数增长，而 audit_one 的各量一致有界 |
| audit_three：Prüfer／相位–振幅平均 | 角度方程中先消去剪切的 $O(1)$ 强迫项，再对快相位平均 | 同 audit_one | 同上 | 同 audit_one | 与 audit_one 等价（同 O3U audit_three），不选 |
| audit_four：Floquet／块转移 | 在近周期上取块转移 | 可用块长 | — | — | 被 BLOCKED-A-FLOQUET-BLOCK（WARN）与 A-FLOQUET-NO-BLOCK（NUM）阻断；audit_one 对可数频率集也不需要同时逼近 |
| audit_five：有限谱线截断加扰动比较 | 把 $k>K$ 的谱线当作对有限谱线链的扰动 | O3U 定理 B′ | 同上 | — | 被阻断：尾部谱线 $\delta^{>K}=O(\delta_K\sqrt m)$ 在传递矩阵中产生 $O(1)$ 的 $\mathrm{Nil}(\pi^{>K})$，不可和，也不是 $O(j^{-1})$ 的无结构项。只有在全部谱线的精确剪切与第一次平均之后，二阶项才能截断——这正是 audit_one 的做法 |
| audit_six：近 $\pi$ 谱线的绝热／参数共振穿越分析 | 对 $\pi-\Omega_k\lesssim j^{-1/2}$ 的「慢」谱线不作平均，当作缓变的均值剪切，用绝热不变量与 Landau–Zener 型穿越估计 | 离散系统穿越参数共振的一致估计（需新证：须在文件内自证，或单列为未入单输入） | 同上 | 近 $\pi$ 族的条件改为 $\sum_kC_k^2/(\pi-\Omega_k)<\infty$ 型，其余不变；常数依赖穿越估计 | 目标：把 (C) 的近 $\pi$ 部分换成上述条件，或在其反面构造没有 $\pi$ 线的极限点例；本次记录未做，§8 只有前渐近 `NUM` 与启发式 |
| audit_seven：能量（Lyapunov）泛函 | 用 $\Lambda$ 的近似守恒二次型控制增长 | 同 audit_one | 同上 | 同 audit_one | 内容与 audit_one 的变换等价，不选 |

选择 audit_one 的依据：第一次平均处的全部二次项都有显式原函数（引理 5.2），故一阶只有线性项的小除数，其可和性就是 (C)；第二次平均处的各项已是 $O(j^{-1})$，可数多个频率中只需平均有限多个，其余的总贡献可任意小，只造成任意小的指数损失。audit_one 不需要 audit_two 的任何算术输入，并覆盖 audit_two 不能覆盖的配置（二阶除数累积于 $0$ 或内点）。

**机制不同的路线。** audit_one（截断吸收）、audit_two（全频率小除数加算术输入）、audit_six（绝热穿越）三条机制不同；在现有输入下可执行的只有 audit_one。audit_two 缺清单外的算术输入（带高度依赖的有效 Baker 型界，须自证或登记）；audit_six 针对 (C) 之外的配置，缺新的穿越估计。audit_three、audit_seven 与 audit_one 等价，audit_four、audit_five 被阻断。适用路线不足三条的原因即在于此，不凑数。

**Q 检验。** 对照组（Q-CONTROL）：§9 的阳性对照有阿基米德链、O3U 的有限谱线 $\{2,3\}$ 型链与多组满足 (C) 的可数谱线链；共振对照为 $\pi$ 线（$k_\infty<1$）；阴性（极限点）对照为 $C_\pi^2>2\pi\lambda^2$ 的双曲链；前渐近对照为 [X] 组：近 $\pi$ lacunary 族的 29 线截断（截断满足 (C)；$p\le1$ 时无穷族不满足 (C)，$p=\frac32$ 为组内对照），用来观察穿越造成的放大；结构对照 [U]：引理 5.2、5.3 与第 2 步余项对谱线数一致有界，同时列出 $\Sigma_2$ 的增长。独立性（Q-INDEP）：定理 A‴、B‴ 的证明不使用实际 $a_m(\mathcal P,\sigma)$ 的任何性质，也不使用 A 路线的数值记录。循环性（Q-CIRCULAR）：输入 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 只涉及 $a_m$ 的渐近，不含任何亏指数或自伴实现的信息。等变性（Q-EQUIVARIANT）：$\Gamma$ 约化同 O3U §3；两条链 $r=0,1$ 以同一论证处理；$\mu_\infty$ 依赖 $(-1)^r$，$k_\infty$ 与 $r$ 无关，两链类型相同。

## 3. 可数三角符号类

序列定义在某个 $j\ge j_0$ 上（$j_0\ge k+2$ 可随时增大）。

**定义 3.1（可数三角类）.** 对复序列 $c$、$\mu\in\mathbb R$、$k\in\mathbb N_0$，令 $\|c\|_{\mu,k}:=\sup_{j\ge j_0}\max_{0\le i\le k}j^{i-\mu}|\Delta^ic_j|$，故 $\mathcal S^\mu_k=\{c:\|c\|_{\mu,k}<\infty\}$（O2 定义 4.1）。$\mathcal A^\mu_k$ 为带有**表示** $f_j=\sum_{\nu\in F}c^\nu_je^{i\nu j}$ 的实序列，其中 $F\subset\mathbb T$ 至多可数，$F=-F$，$c^{-\nu}=\overline{c^\nu}$（$\nu\in\{0,\pi\}$ 时 $c^\nu$ 为实），并且
$$\|f\|_{\mu,k}:=\sum_{\nu\in F}\|c^\nu\|_{\mu,k}<\infty .$$
与 O2 一样，每个元素总连同一个固定的表示使用；和、积、平移与符号乘积取自然诱导的表示（同频系数相加）。**均值** $\langle f\rangle:=c^0$（$0\notin F$ 时为 $0$），振荡部 $f^{\rm osc}:=f-\langle f\rangle$；**加权范数**
$$\|f\|^\flat_{\mu,k}:=\sum_{\nu\in F\setminus\{0\}}\frac{\|c^\nu\|_{\mu,k}}{|e^{i\nu}-1|}\in[0,\infty].\tag{1}$$
$F$ 有限时 $\mathcal A^\mu_k$ 的元素就是 O2 的 $\mathcal T^\mu_k(F)$ 的元素。矩阵逐元素理解，矩阵序列的 $\|\cdot\|_{\mu,k}$ 取各元素之和。以下所有均值都对文中显式构造的表示取，不依赖表示的唯一性。

**引理 3.2（演算）.** 设 $f\in\mathcal A^\mu_k$（表示 $(c^\nu)_{\nu\in F}$），$g\in\mathcal A^\eta_k$（表示 $(d^{\nu'})_{\nu'\in G}$）。常数 $K$ 只依赖 $k,\mu,\eta$（在 (d) 中还依赖 $s$）。

(a) 表示的级数对每个 $j$ 绝对收敛，$|f_j|\le\|f\|_{\mu,0}\,j^\mu$。

(b) $fg\in\mathcal A^{\mu+\eta}_k$，其表示为 $e^\omega:=\sum_{\nu+\nu'=\omega}c^\nu d^{\nu'}$（$\omega\in F+G$），$\|fg\|_{\mu+\eta,k}\le K\|f\|_{\mu,k}\|g\|_{\eta,k}$，$\langle fg\rangle=\sum_{\nu+\nu'=0}c^\nu d^{\nu'}$。实符号 $\sigma\in\mathcal S^\eta_k$ 与 $f$ 的乘积以 $(\sigma c^\nu)$ 为表示，$\|\sigma f\|_{\mu+\eta,k}\le K\|\sigma\|_{\eta,k}\|f\|_{\mu,k}$，$\|\sigma f\|^\flat_{\mu+\eta,k}\le K\|\sigma\|_{\eta,k}\|f\|^\flat_{\mu,k}$。

(c) $Sf$（表示 $c^\nu_{j+1}e^{i\nu}$）与 $S^{-1}f$（$j\ge j_0+1$，表示 $c^\nu_{j-1}e^{-i\nu}$）属于 $\mathcal A^\mu_k$，$\|S^{\pm1}f\|_{\mu,k}\le K\|f\|_{\mu,k}$，$\|S^{\pm1}f\|^\flat_{\mu,k}\le K\|f\|^\flat_{\mu,k}$，$\langle S^{\pm1}f\rangle_j=\langle f\rangle_{j\pm1}$。

(d)（指标加倍）设 $f\in\mathcal A^\mu_k$ 以 $m$ 为变量，$s\in\mathbb Z$ 固定。则 $j\mapsto f_{2j+s}$ 属于 $\mathcal A^\mu_k$（变量 $j$），表示为频率 $2\nu$、系数 $c^\nu_{2j+s}e^{i\nu s}$（同为 $2\nu$ 的频率合并），范数不超过 $K\|f\|_{\mu,k}$，加权范数不超过 $K\sum_{\nu\in F,\,2\nu\ne0}\|c^\nu\|_{\mu,k}/|e^{2i\nu}-1|$。特别地，变量 $m$ 中频率 $0$ 与 $\pi$ 的分量都落到变量 $j$ 的均值。

(e)（截断）对每个 $\delta>0$，存在有限集 $F'\subset F\cup\{0\}$，$F'=-F'$，$0\in F'$，使 $f^{F'}_j:=\sum_{\nu\in F'}c^\nu_je^{i\nu j}$（$0\notin F$ 时令 $c^0:=0$）为实序列，$f^{F'}\in\mathcal T^\mu_k(F')$，$\langle f^{F'}\rangle=\langle f\rangle$，并且 $f-f^{F'}$ 为实序列，$\sup_jj^{-\mu}|f_j-f^{F'}_j|\le\delta$。

*证明.* (a) $|c^\nu_j|\le\|c^\nu\|_{\mu,0}j^\mu$。(b) 差分的 Leibniz 公式 $\Delta^i(cd)_j=\sum_{l=0}^i\binom il(\Delta^lc)_j(\Delta^{i-l}d)_{j+l}$ 与 $(j+l)^t\le2^{|t|}j^t$（$0\le l\le k<j$）给出 $\|cd\|_{\mu+\eta,k}\le K\|c\|_{\mu,k}\|d\|_{\eta,k}$；对 $(\nu,\nu')$ 求和得 $\sum_\omega\|e^\omega\|_{\mu+\eta,k}\le K\|f\|_{\mu,k}\|g\|_{\eta,k}$。二重级数绝对收敛，故可按 $\omega=\nu+\nu'$ 重排，$f_jg_j=\sum_\omega e^\omega_je^{i\omega j}$；$e^{-\omega}=\overline{e^\omega}$ 由 $c,d$ 的对称性。符号乘积是 $G=\{0\}$ 的特例，加权范数逐频率乘以同一个符号，除数不变。(c) $(j\pm1)^t\le2^{|t|}j^t$；频率与除数不变。(d) 由 O2 引理 4.5 的证明，$\Delta_j^i=(S_m+I)^i\Delta_m^i$，故 $|\Delta^i_jc^\nu_{2j+s}|\le2^i\max_{0\le l\le i}|(\Delta^i_mc^\nu)_{2j+s+l}|\le K\|c^\nu\|_{\mu,k}j^{\mu-i}$；合并同频系数用三角不等式；变量 $j$ 中频率 $2\nu$ 的除数为 $|e^{2i\nu}-1|$。(e) 由 $\sum_\nu\|c^\nu\|_{\mu,0}<\infty$，取有限的对称集使其余各项之和不超过 $\delta$；对称性保证两部分都是实的。$\square$

**引理 3.3（加权同调方程）.** 设 $f\in\mathcal A^\mu_1$，$\|f\|^\flat_{\mu,1}<\infty$。令
$$\Big(\textstyle\int f^{\rm osc}\Big)_j:=\sum_{\nu\in F\setminus\{0\}}\frac{c^\nu_j}{e^{i\nu}-1}\,e^{i\nu j}.\tag{2}$$
则级数绝对收敛；$\int f^{\rm osc}$ 是 $\mathcal A^\mu_1$ 中的实序列（以 (2) 的各项为表示），$\|\int f^{\rm osc}\|_{\mu,1}\le\|f\|^\flat_{\mu,1}$，均值为 $0$；并且 $\Delta(\int f^{\rm osc})_j=f^{\rm osc}_j+r_j$，其中 $r_j=\sum_{\nu\ne0}\frac{\Delta c^\nu_j}{e^{i\nu}-1}e^{i\nu(j+1)}$，$|r_j|\le\|f\|^\flat_{\mu,1}\,j^{\mu-1}$。

*证明.* 逐项同 O2 引理 4.4：$\Delta(c_je^{i\nu j})=c_je^{i\nu j}(e^{i\nu}-1)+\Delta c_j\,e^{i\nu(j+1)}$，$|\Delta c^\nu_j|\le\|c^\nu\|_{\mu,1}j^{\mu-1}$；$-\nu$ 处的系数为 $\overline{c^\nu/(e^{i\nu}-1)}$，故实；绝对收敛允许逐项差分。$\square$

## 4. 定理 A‴：给定一阶原函数与截断的二阶平均

**定理 A‴.** 设 $W_{j+1}=M_jW_j$（$j\ge j_0$，$W_j\in\mathbb C^2$），
$$M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+U_j+R_j,\qquad \varepsilon_j=c_\varepsilon j^{-1/2},\tag{3}$$
并设：

(D1) $\Pi$ 为有界实序列，$\pi_j=\Pi_j-\Pi_{j+1}$；$\Pi^*:=\limsup_j|\Pi_j|$，$L_j:=I+\mathrm{Nil}(-\Pi_j)$。

(D2) $G_j=\begin{pmatrix}-\pi_j&1\\-(1+\varrho_j)&0\end{pmatrix}$，$\varrho$ 为有界实序列；令 $G'_j:=\begin{pmatrix}\Pi_{j+1}&1\\-(1+\varrho_j+\Pi_{j+1}^2)&-\Pi_{j+1}\end{pmatrix}$。存在实常数 $\mu_\infty$ 与 $k_\infty\ne0$、实序列 $\mu,k$（$\mu-\mu_\infty$，$k-k_\infty\in\mathcal S^{-1/2}_1$）以及有界实矩阵序列 $Y$，使 $\bar N_j:=\widehat N(\mu_j,k_j)$（O3U (4)）满足
$$\|\Delta Y_j-(G'_j-\bar N_j)\|\le K/j .\tag{4}$$

(D3) $E_j$ 为实矩阵，$\|E_j\|\le K/j$。

(D3⁺)（只用于 (i)）$E''_j:=L_{j+1}E_jL_j^{-1}+\varepsilon_j^2\bigl(G'_jY_j-Y_{j+1}\bar N_j\bigr)$ 的各元素属于 $\mathcal A^{-1}_1$。

(A4)–(A6) 同 O3U 定理 A″：$\|U_j\|\le\mathfrak u/j$（$U$ 无结构，可为复）；$\sum_j\|R_j\|<\infty$；$\prod_{k=j'}^{n-1}|\det M_k|\le K_0(n/j')^{-2\beta}$（$j_0\le j'<n$）。

$k_\infty>0$ 时以 $\mu_\infty,k_\infty$ 按 O3U (7) 定义 $\varkappa_V$，并令 $c_A:=(1+\varkappa_V)(1+\Pi^*)^2$。则：

(i) 若 $k_\infty>0$，则对每个 $\tau>0$ 存在 $K_\tau$，使 (3) 的每个解满足 $|W_n|\le K_\tau|W_{j_0}|\,n^{-\beta+c_A\mathfrak u+\tau}$（$n>j_0$）。

(ii) 若 $k_\infty<0$，则对每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$，存在 $j_4\ge j_0$、(3) 在 $j\ge j_4$ 上的解 $W$ 与 $c_1>0$，使 $|W_n|\ge c_1e^{c_2\sqrt n}$（$n\ge j_4$）。(ii) 只用 (D1)–(D3)、(A4)、(A5)：对 $\mathfrak u$ 的大小没有要求，不需要 (D3⁺)、(A6) 或任何行列式下界。

**注 4.1（与定理 A″ 的关系）.** 在 O3U 定理 A″ 的假设下取 $Y:=\int(G'-\langle G'\rangle)$、$\bar N:=\langle G'\rangle$（有限频率集，O2 引理 4.4），(D2)(D3)(D3⁺) 成立，且 $E''$ 有有限表示；此时下面第 3 步中可取 $F'$ 为全部频率，没有尾部，得到 $\mathfrak u=0$ 时不含 $\tau$ 的界，即 O3U (8)。定理 A‴ 的新内容有两点：第一次平均只要求**某个**有界原函数满足 (4)，可以利用精确导数结构，而不必逐频率求解；第二次平均只要求 $E''$ 的表示绝对可和，不要求任何小除数下界。代价是 $\mathfrak u=0$ 时一般只得 $n^{-\beta+\tau}$。(ii) 比 O3U 定理 A″(ii) 少用 (A6⁻)，因为这里不把 $\langle E''\rangle$ 放进主部。

*证明 (i).* 

第 1 步（剪切）。O3U 定理 A″ 证明的第 1 步逐字成立，它只用 (D1) 与 O2 (11)(12)（§9 [S] 复核了这两个恒等式）：$W^{(1)}_j:=L_jW_j$ 满足 $W^{(1)}_{j+1}=M^{(1)}_jW^{(1)}_j$，$M^{(1)}_j=I+\varepsilon_jG'_j+E'_j+U'_j+R'_j$。其中 $E'_j:=L_{j+1}E_jL_j^{-1}$ 实且 $\|E'_j\|\le K/j$；对每个 $\tau>0$，大 $j$ 时 $\|U'_j\|\le(1+\Pi^*+\tau)^2\mathfrak u/j$；$\sum\|R'_j\|<\infty$。

第 2 步（以给定的 $Y$ 作第一次平均）。取 $j_1$ 使 $j\ge j_1$ 时 $\varepsilon_j\|Y_j\|\le\frac12$，令 $T^{(1)}_j:=I+\varepsilon_jY_j$，$\mathfrak r_j:=\Delta Y_j-(G'_j-\bar N_j)$，$X_j:=M^{(1)}_j-I$。精确地
$$M^{(2)}_j:=(T^{(1)}_{j+1})^{-1}M^{(1)}_jT^{(1)}_j=I+(T^{(1)}_{j+1})^{-1}B_j,\qquad B_j:=X_jT^{(1)}_j-(T^{(1)}_{j+1}-T^{(1)}_j).$$
由 $T^{(1)}_{j+1}-T^{(1)}_j=\varepsilon_j(G'_j-\bar N_j)+\varepsilon_j\mathfrak r_j+(\Delta\varepsilon_j)Y_{j+1}$ 与 $X_jT^{(1)}_j=X_j+\varepsilon_jX_jY_j$，
$$B_j=\varepsilon_j\bar N_j+E'_j+U'_j+\varepsilon_j^2G'_jY_j+\rho_j,\qquad \rho_j:=R'_j+\varepsilon_j(E'_j+U'_j+R'_j)Y_j-\varepsilon_j\mathfrak r_j-(\Delta\varepsilon_j)Y_{j+1},$$
$\|\rho_j\|\le(1+\sup\|Y\|)\|R'_j\|+Kj^{-3/2}$，可和（用 (4)、$\|E'_j\|,\|U'_j\|=O(j^{-1})$ 与 $|\Delta\varepsilon_j|=O(j^{-3/2})$）。又 $(T^{(1)}_{j+1})^{-1}=I-\varepsilon_{j+1}Y_{j+1}+\varepsilon_{j+1}^2Y_{j+1}^2(T^{(1)}_{j+1})^{-1}$，$\|B_j\|\le Kj^{-1/2}+K\|R'_j\|$，$\varepsilon_{j+1}\varepsilon_j-\varepsilon_j^2=O(j^{-2})$。展开 $(T^{(1)}_{j+1})^{-1}B_j$：主项为 $B_j-\varepsilon_{j+1}\varepsilon_jY_{j+1}\bar N_j$；其余各项 $\varepsilon_{j+1}Y_{j+1}(E'_j+U'_j+\varepsilon_j^2G'_jY_j+\rho_j)$ 与 $\varepsilon_{j+1}^2Y_{j+1}^2(T^{(1)}_{j+1})^{-1}B_j$ 的范数不超过 $Kj^{-3/2}+K\|R'_j\|+K\|\rho_j\|$，可和。于是
$$M^{(2)}_j=I+\varepsilon_j\bar N_j+E''_j+U'_j+R''_j,\qquad \sum_j\|R''_j\|<\infty,\tag{5}$$
$E''$ 即 (D3⁺) 中的序列，实，$\|E''_j\|\le K/j$（$Y$、$G'$、$\bar N$、$L^{\pm1}$ 有界）。这一步与 O2 定理 A 第 2 步相同，只是 O2 用 O2 引理 4.4 的 $Y$ 来满足 (4)。

第 3 步（截断的第二次平均）。给定 $\delta>0$。由 (D3⁺) 与引理 3.2(e)（逐元素），$E''=E''_{\rm h}+E''_{\rm t}$，$E''_{\rm h}$ 的元素属于 $\mathcal T^{-1}_1(F')$（$F'$ 有限、对称、含 $0$），$\langle E''_{\rm h}\rangle=\langle E''\rangle$，$E''_{\rm t}$ 实且 $\|E''_{{\rm t},j}\|\le\delta/j$。令 $Z:=\int(E''_{\rm h}-\langle E''\rangle)$（O2 引理 4.4，有限频率集 $F'$，$d_{F'}>0$ 自动成立）：$Z$ 实、元素属于 $\mathcal T^{-1}_1(F')$，$\Delta Z_j=E''_{{\rm h},j}-\langle E''\rangle_j+\mathfrak s_j$，$\|\mathfrak s_j\|=O(j^{-2})$；大 $j$ 时 $T^{(2)}_j:=I+Z_j$ 可逆。与 O2 定理 A 第 3 步同样展开：交叉项 $O(\varepsilon_j/j)$、$O(j^{-2})$、$O(\|Z_j\|\|U'_j\|)$、$O(\|Z_j\|\|E''_{{\rm t},j}\|)$ 都可和，得
$$M^{(3)}_j:=(T^{(2)}_{j+1})^{-1}M^{(2)}_jT^{(2)}_j=\Lambda_j+U''_j+R'''_j,\qquad \Lambda_j:=I+\varepsilon_j\bar N_j+\langle E''\rangle_j,\qquad U''_j:=U'_j+E''_{{\rm t},j},\tag{6}$$
$\sum\|R'''_j\|<\infty$，大 $j$ 时 $\|U''_j\|\le u''/j$，$u'':=(1+\Pi^*+\tau)^2\mathfrak u+\delta$。（$E''_{\rm h}$ 被 $\Delta Z$ 抵消到它的均值，$E''_{\rm t}$ 原样留下。）常数 $K$ 与 $j$ 的阈值依赖 $\delta$（经 $F'$），这对下面的论证无妨。

第 4–6 步。O3U 定理 A″ 证明的第 4–6 步逐字成立，只把 $\widehat N_j$ 换为 $\bar N_j$、$U'$ 换为 $U''$、$(1+\Pi^*+\tau)^2\mathfrak u$ 换为 $u''$。具体地：$D_j:=\varepsilon_j(\bar N_j-N_\infty)+\langle E''\rangle_j$ 为实矩阵，元素属于 $\mathcal S^{-1}_1$（$\langle E''\rangle$ 是 $\mathcal T^{-1}_1(F')$ 元素的零频系数）；O3U (12)、特征值与特征向量的推导，以及 $V_j=V_\infty+\mathcal S^{-1/2}_1$，都不变；$\|U^\sharp_j\|\le(1+\tau)\varkappa_Vu''/j$；第 5 步的 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$ 有界、逆有界、$\det\mathcal K_j\to1$，$\det\Lambda_k\le|\det M^{(3)}_k|\bigl(1+(2+\tau)\|U''_k+R'''_k\|\bigr)$，$\prod_{k<n}|\lambda^\pm_k|\le K_2n^{-\beta+(1+\tau)u''}$；第 6 步得 $|W_n|\le K|W_{j_0}|n^{-\beta+(1+\tau)^2(1+\varkappa_V)u''}$。给定 $\tau'>0$，取 $\tau,\delta$ 足够小，使 $(1+\tau)^2(1+\varkappa_V)u''\le c_A\mathfrak u+\tau'$，即得 (i)。$\square$

*证明 (ii).* 第 1、2 步同上，只用 (D1)–(D3)、(A4)、(A5)：$W^{(2)}_j:=(T^{(1)}_j)^{-1}L_jW_j$ 满足 $W^{(2)}_{j+1}=(\Lambda_j+P'_j)W^{(2)}_j$，$\Lambda_j:=I+\varepsilon_j\bar N_j$，$P'_j:=E''_j+U'_j+R''_j$，$\|P'_j\|\le\upsilon'/j+\|R''_j\|$。由 O3U (4)，$\bar N_j^2=-k_jI$；$k_j\to k_\infty<0$，故大 $j$ 时 $\bar N_j$ 的特征值为 $\pm\sqrt{|k_j|}$，特征向量为 $(1,-\mu_j\pm\sqrt{|k_j|})^{\mathsf T}$（§9 [S]）。令 $V_j:=\begin{pmatrix}1&1\\-\mu_j+\sqrt{|k_j|}&-\mu_j-\sqrt{|k_j|}\end{pmatrix}=V^-_\infty+\mathcal S^{-1/2}_1$（$V^-_\infty$ 同 O3U 定理 A″(ii) 的证明），$\det V_j=-2\sqrt{|k_j|}$，$\sum\|V_{j+1}-V_j\|<\infty$。$\Lambda_jV_j=V_j\,\mathrm{diag}(\lambda^+_j,\lambda^-_j)$，$\lambda^\pm_j=1\pm\omega_j$，$\omega_j:=\varepsilon_j\sqrt{|k_j|}$。$z_j:=V_j^{-1}W^{(2)}_j$ 满足 O3U (13)，其中 $P_j:=V_{j+1}^{-1}P'_jV_j+V_{j+1}^{-1}(V_j-V_{j+1})\mathrm{diag}(\lambda^\pm_j)$，$\|P_j\|\le\zeta_j:=\upsilon/j+\varsigma_j$，$\sum\varsigma_j<\infty$。大 $j$ 时 $\lambda^\pm_j\in[\frac12,2]$，$\omega_j\ge c_0j^{-1/2}$（$c_0:=\frac12c_\varepsilon\sqrt{|k_\infty|}$），$\zeta_j\le\frac1{100}$。O3U 引理 5.1 给出 $j_4$ 与解 $z$，使 $|\xi_{j_4}|=1$，$|\xi_{j+1}|\ge(1+\omega_j-3\zeta_j)|\xi_j|$。由 $\log(1+x)\ge x-x^2$（$|x|\le\frac12$），
$$\log|\xi_n|\ge\sum_{j=j_4}^{n-1}\omega_j-3\sum_{j=j_4}^{n-1}\zeta_j-\sum_{j=j_4}^{n-1}(\omega_j+3\zeta_j)^2\ge\sum_{j=j_4}^{n-1}\omega_j-K\log n-K .$$
而 $\omega_j-c_\varepsilon\sqrt{|k_\infty|}\,j^{-1/2}=O(j^{-1})$，$\sum_{j_4}^{n-1}j^{-1/2}\ge2(\sqrt n-\sqrt{j_4})$，故 $|\xi_n|\ge K^{-1}n^{-K}e^{2c_\varepsilon\sqrt{|k_\infty|}\sqrt n}$。对每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$，得 $|\xi_n|\ge c'_1e^{c_2\sqrt n}$。最后 $W_n=L_n^{-1}T^{(1)}_nV_nz_n$，$\|(L_n^{-1}T^{(1)}_nV_n)^{-1}\|$ 有界，$|W_n|\ge c_3|z_n|\ge c_3|\xi_n|$。$\square$

## 5. 定理 B‴：可数谱线调制 prolate 链

### 5.1 假设与陈述

对正数列 $(a_m)_{m\ge0}$ 与 $\sigma>0$ 设：

(H1′) $a_m>0$（$m\ge0$）。

(H2∞) 存在至多可数的指标集 $\mathcal K$、两两不同的 $\Omega_k\in[0,\pi]$、实数 $C_k,\varphi_k$（$k\in\mathcal K$）与 $m_0\ge2$，使
$$\text{(C)}\qquad \mathfrak C_w:=\sum_{k\in\mathcal K}|C_k|\,w(\Omega_k)<\infty,\qquad w(\Omega):=\frac1{\cos(\Omega/2)}\ (0\le\Omega<\pi),\qquad w(\pi):=1,\tag{7}$$
并且 $m\ge m_0$ 时
$$a_m=\alpha_m+\delta_m+e_m+t_m,\qquad \alpha_m=\alpha_m(\sigma),\qquad \delta_m:=\sqrt m\sum_{k\in\mathcal K}C_k\cos(\Omega_km+\varphi_k).\tag{8}$$

(H3′)、(H4′) 同 O3U：$e=e^{\rm str}+e^{\rm sm}$，$e^{\rm str}\in\mathcal T^0_3(F_e)$（变量 $m$，有限频率集 $F_e$），$\sup_m|e^{\rm sm}_m|\le\eta$；$t$ 为有界实序列，$\sum_mm^{-1/2}|t_m|<\infty$。

因 $w\ge1$，(C) 蕴含 $\sum_k|C_k|<\infty$，(8) 中的级数对每个 $m$ 绝对收敛。$\mathcal K$ 有限时 (C) 自动成立，(H2∞) 就是 O3U (H2′)。任意绝对可和的可数和 $\sqrt m\sum C\cos(\Omega m+\varphi)$（$\Omega$ 为任意实数）都可按 O3U §6.1 化为标准形；(C) 对标准形的频率检验，合并同频谱线不增加 $\sum|C|w$。记号 $C_\pi$、$\bar C:=\limsup|\delta_m|/\sqrt m\le\sum_k|C_k|$、$\mathfrak c:=1+\bar C/(\lambda\sqrt{2\pi})$ 同 O3U (16)。$C_\pi$ 与所取的 (H2∞) 分解无关：(C) 下 $\delta_m/\sqrt m=\sum_kC_k\cos(\Omega_km+\varphi_k)$ 是绝对收敛的殆周期序列，而 $(e_m+t_m)/\sqrt m\to0$，故 $C_\pi=\lim_{M\to\infty}\frac1M\sum_{m=M}^{2M-1}(-1)^m(a_m-\alpha_m)/\sqrt m$（逐项求极限由 $\sum|C_k|<\infty$ 的控制收敛保证），即 $C_\pi$ 是 $a$ 本身的 Bohr 系数，$k_\infty$ 只依赖 $a$。频率在 $0$ 处累积时，O2 注 4.2′「均值与表示无关」的论证不直接适用；本文件不需要它：均值总对显式表示取，而 $\mu_\infty$、$k_\infty$ 只依赖 $C_\pi$。

**定理 B‴.** 设 (H1′)、(H2∞)、(H3′)、(H4′)。固定 $\lambda>0$，按 O3U (2) 取 $\rho^2,c,\kappa$，$W=-J^2+\rho^2N+cI$（$J$ 由 $a_m$、$b_m=0$ 给出），令 $k_\infty:=1-\frac{8C_\pi^2}\kappa=1-\frac{C_\pi^2}{2\pi\lambda^2}$。

(i) 若 $C_\pi^2<2\pi\lambda^2$，以 O3U (18) 定义 $\varkappa_V$ 与 $c_*=4(1+\varkappa_V)\mathfrak c^3$。则对 $r\in\{0,1\}$、$z\in\mathbb C$ 与每个 $\tau>0$，链方程 O3U (3) 的每个解满足 $|u_j|\le K_\tau j^{-3/4+c_*\eta+\tau}$。若 $c_*\eta<\frac14$（特别地 $\eta=0$），两条链都是极限圆：$\mathrm{def}(T^0)=\mathrm{def}(T^1)=(1,1)$，$\mathrm{def}(T_0)=(2,2)$。$\mathcal K$ 有限且 $\eta=0$ 时可取 $\tau=0$，即 $|u_j|\le Kj^{-3/4}$（注 6.3）。

(ii) 若 $C_\pi^2>2\pi\lambda^2$，则对 $r\in\{0,1\}$ 与每个 $z\in\mathbb C$，链方程有不属于 $\ell^2$ 的解；两条链都是极限点，$\mathrm{def}(T_0)=(0,0)$，$T_0$ 本质自伴。(ii) 对 $\eta$ 不作小性要求。

(iii) 临界情形 $C_\pi^2=2\pi\lambda^2$ 与 (C) 不成立的配置不在本定理内（§8）。

### 5.2 结构部分

令 $d:=\delta+e^{\rm str}$（变量 $m$），$g,h,\mathfrak w,\Pi,\pi$ 按 O3U (19)，$\mathfrak b,\varrho$ 按 O3U (20)(21)。另记
$$\varrho^{\rm q}_j:=\frac{-g_j^2+h_j-h_{j-1}}{\kappa j},\qquad \varrho^{\rm lin}_j:=\varrho_j-\varrho^{\rm q}_j=\frac{\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j}+\Phi(d,\alpha)_{m_j}+\mathfrak b_j}{\kappa j},\qquad X^{\rm lin}_j:=\frac{d_{m_j+1}}{\alpha_{m_j+1}}+\frac{d_{m_j}}{\alpha_{m_j}},\qquad F_j:=\frac{h_{j-1}}{\kappa j}.\tag{9}$$
**主部与余部.** 由 $\sqrt{m-1}\,e^{i\Omega}-\sqrt{m-2}=(e^{i\Omega}-1)\sqrt{m-1}+(\sqrt{m-1}-\sqrt{m-2})$，$g=g^{\rm a}+g^{\rm r}$，其中
$$g^{\rm a}_j:=\mathrm{Re}\sum_kC_ke^{i\varphi_k}(e^{i\Omega_k}-1)e^{i\Omega_k(m_j-2)}\sqrt{m_j-1}+\bigl(e^{\rm str}_{m_j-1}-e^{\rm str}_{m_j-2}\bigr),\qquad g^{\rm r}_j:=\mathrm{Re}\sum_kC_ke^{i\varphi_k}e^{i\Omega_k(m_j-2)}\bigl(\sqrt{m_j-1}-\sqrt{m_j-2}\bigr);\tag{10}$$
令 $\Pi^{\rm a}:=-\mathfrak wg^{\rm a}$，$\Pi^{\rm r}:=-\mathfrak wg^{\rm r}$。

**引理 5.1.** 在 (H1′)、(H2∞)、(H3′)、(H4′) 下，对大 $j$（链变量，固定 $r$）：

(a) $d\in\mathcal A^{1/2}_3$（变量 $m$），$\|\delta\|_{1/2,3}\le K\sum_k|C_k|$；在链变量中 $g\in\mathcal A^{1/2}_3$，$h\in\mathcal A^1_3$，$\Pi,\pi,F\in\mathcal A^0_3$，$\varrho^{\rm q},\varrho\in\mathcal A^0_2$，$\varrho^{\rm lin}\in\mathcal A^{-1/2}_2$，$X^{\rm lin}\in\mathcal A^{-1/2}_3$，都是实序列（指标 $2$ 与 O3U 引理 6.1′(e) 的 $\varrho\in\mathcal T^0_2$ 一致；下文只用指标 $\ge1$）。

(b) $\Pi^{\rm a}\in\mathcal A^0_3$，$\|S\Pi^{\rm a}\|^\flat_{0,1}\le K(\mathfrak C_w+1)<\infty$；$|\Pi^{\rm r}_j|\le Kj^{-1}\sum_k|C_k|$。

(c) $\mu_j:=\langle S\Pi^{\rm a}\rangle_j\in\mu_\infty+\mathcal S^{-1/2}_2$，$\mu_\infty:=2\sqrt2(-1)^rC_\pi/\sqrt\kappa$。

(d) $\Pi^*=\limsup|\Pi_j|\le\bar C/(\lambda\sqrt{2\pi})$；$|\pi_j|\le|\Pi_j|+|\Pi_{j+1}|$。

(e)（精确）$Q^{\rm str}_j:=\rho^2m_j+c+\Phi(\alpha+d,\alpha+d)_{m_j}=s_j\pi_j+\kappa j(1+\varrho_j)$，即 O3U (21)。

*证明.* (a) 单条线 $\sqrt m\cos(\Omega_km+\varphi_k)$ 在变量 $m$ 中属于 $\mathcal A^{1/2}_\infty$：$\Omega_k\in(0,\pi)$ 时系数为 $\frac{C_k}2e^{\pm i\varphi_k}\sqrt m$（频率 $\pm\Omega_k$），$\Omega_k\in\{0,\pi\}$ 时为 $C_k\cos\varphi_k\sqrt m$；$\|\cdot\|_{1/2,3}\le K|C_k|$，对 $k$ 求和由 (C)。$e^{\rm str}\in\mathcal T^0_3\subset\mathcal A^{1/2}_3$（$j\ge1$ 时 $\|c\|_{1/2,3}\le\|c\|_{0,3}$）。链变量：$g$、$h$ 由 $d_{m_j+s}$（$s\in\{-2,-1,0,1\}$）的和与积构成（引理 3.2(b)(d)）；$\mathfrak w\in\kappa^{-1/2}j^{-1/2}(1+\mathcal S^{-1}_\infty)$、$1/(\kappa j)$、$1/\alpha_{m_j+s}$、$\Delta\alpha_{m_j+s}$、$\alpha_{m_j}-\alpha_{m_j+1}$、$s_j/s_{j-1}-1$ 都是光滑符号（O3U 引理 3.2(a)），由引理 3.2(b)(c) 得各类属。$\Phi(d,\alpha)_{m_j}=d_{m_j}\Delta\alpha_{m_j}-d_{m_j-1}\Delta\alpha_{m_j-2}$，$\mathfrak b$ 见 O3U (20)。$\varrho=\varrho^{\rm q}+\varrho^{\rm lin}$ 是把 O3U (21) 的分子按 $d$ 的次数分组。

(b) 主部：$\Omega_k\in(0,\pi)$ 的线在链变量中只有频率 $\pm2\Omega_k\not\equiv0$，$\Pi^{\rm a}$ 在 $+2\Omega_k$ 处的系数为 $-\frac12\mathfrak w_j\sqrt{m_j-1}\,C_ke^{i\varphi_k}e^{i\Omega_k(r-2)}(e^{i\Omega_k}-1)$，其 $\|\cdot\|_{0,3}$ 不超过 $K|C_k|\,|e^{i\Omega_k}-1|$。而
$$|e^{2i\Omega}-1|=|e^{i\Omega}-1|\,|e^{i\Omega}+1|=|e^{i\Omega}-1|\cdot2\cos\tfrac\Omega2\qquad(0\le\Omega\le\pi),$$
故这两项对加权范数的贡献不超过 $K|C_k|w(\Omega_k)$。$\Omega_k=0$ 的线主部为零；$\Omega_k=\pi$ 的线只有链频率 $0$，不进入加权范数；$e^{\rm str}$ 的有限多个频率 $2\nu$ 中 $2\nu\ne0$ 者的除数有正下界。同频合并用三角不等式：例如精确共振对 $\Omega_k+\Omega_l=\pi$ 给出 $2\Omega_k\equiv-2\Omega_l$，二者的除数相同。平移 $S$ 由引理 3.2(c)。余部：$0\le\sqrt{m-1}-\sqrt{m-2}\le\frac1{2\sqrt{m-2}}$，故 $|g^{\rm r}_j|\le\frac{\sum_k|C_k|}{2\sqrt{m_j-2}}$，又 $\mathfrak w_j\le Kj^{-1/2}$。

(c) 链变量的零频只来自 $\Omega_k=\pi$ 的线与 $e^{\rm str}$ 在 $\nu\in\{0,\pi\}$ 处的分量（引理 3.2(d)）。$\pi$ 线：$\mathrm{Re}[C_ke^{i\varphi_k}(e^{i\pi}-1)e^{i\pi(m_j-2)}]=-2(-1)^rC_\pi$，故它对 $\Pi^{\rm a}_j$ 的贡献为 $2(-1)^rC_\pi\mathfrak w_j\sqrt{m_j-1}$，而 $\mathfrak w_j\sqrt{m_j-1}=\frac{\alpha_{m_j-1}\sqrt{m_j-1}}{2\sqrt\kappa(j-1)^{3/2}}\in\sqrt{2/\kappa}\,(1+\mathcal S^{-1}_\infty)$。$e^{\rm str}$ 的零频贡献是 $-\mathfrak w_j$ 乘以 $c^0_{m_j-1}-c^0_{m_j-2}\in\mathcal S^{-1}_2$ 或 $-(-1)^r(c^\pi_{m_j-1}+c^\pi_{m_j-2})\in\mathcal S^0_3$，属于 $\mathcal S^{-1/2}_2$（同 O3U 引理 6.1′(b)）。最后 $\mu_j=\langle\Pi^{\rm a}\rangle_{j+1}$。

(d) 同 O3U 引理 6.1′(c)：对每个 $\tau>0$，大 $m$ 时 $|\delta_m|\le(\bar C+\tau)\sqrt m$。

(e) O3U 引理 6.1′(e) 的证明只用 (I1)(I2) 与 $\Phi$ 的双线性，对任意实序列 $d$ 成立。$\square$

### 5.3 一阶导数结构

**引理 5.2（精确恒等式）.** 对任意实序列 $d$ 与 $r\in\{0,1\}$，令 $\omega_j:=\frac1{\kappa j\mathfrak w_j^2}-1$，$\varrho^{\rm rem}_j:=-\omega_j\Pi_j^2+\frac{h_j}{\kappa j(j+1)}$。则
$$\varrho^{\rm q}_j+\Pi_{j+1}^2=\bigl(\Pi_{j+1}^2-\Pi_j^2\bigr)+\bigl(F_{j+1}-F_j\bigr)+\varrho^{\rm rem}_j .\tag{11}$$
在 (H1′)、(H2∞)、(H3′)、(H4′) 下，$\omega\in\mathcal S^{-1}_\infty$，$|\varrho^{\rm rem}_j|\le K/j$。

*证明.* $F_{j+1}-F_j=\frac{h_j}{\kappa(j+1)}-\frac{h_{j-1}}{\kappa j}=\frac{h_j-h_{j-1}}{\kappa j}-\frac{h_j}{\kappa j(j+1)}$；又 $\Pi_j=-\mathfrak w_jg_j$，故 $(1+\omega_j)\Pi_j^2=\Pi_j^2/(\kappa j\mathfrak w_j^2)=g_j^2/(\kappa j)$。代入，(11) 的右端为 $\Pi_{j+1}^2-\frac{g_j^2}{\kappa j}+\frac{h_j-h_{j-1}}{\kappa j}$，即左端。界：$\omega_j=\frac{4(j-1)^3}{j\,\alpha_{m_j-1}^2}-1$，它是 $1/j$ 的解析函数在 $j$ 处的值（O3U 引理 3.2(a)），且在 $1/j=0$ 处为零；$\Pi$ 有界；$|h_j|\le|d_{m_j}||g_{j+1}|\le Kj$。$\square$

**注 5.2′（含义）.** 第一次平均要求 $G'$ 的振荡部有有界原函数。$G'$ 的对角元 $\pm\Pi_{j+1}$ 线性于谱线；$(2,1)$ 元 $-(1+\varrho^{\rm q}_j+\Pi_{j+1}^2)$ 除 $-1$ 外全是二次项（$\varrho^{\rm lin}$ 已移入 $E$，见引理 5.3）。二次项的组合频率 $2(\pm\Omega_k\pm\Omega_l)$ 可以在 $0$ 附近累积；精确共振对 $\Omega_k+\Omega_l=\pi$ 还产生依赖相位的零频分量。由 (11)，这些项全部经由显式有界序列 $\Pi^2+F$ 的精确导数进入，没有任何除数。这正是 O3U 引理 6.2′ 中 Kapitza 抵消的精确形式：精确导数的均值是 $O(j^{-1})$。

### 5.4 矩阵元：$E$ 的显式形式

**引理 5.3.** 在 (H1′)、(H2∞)、(H3′)、(H4′) 下，对大 $j$，O2 (22) 的标度矩阵满足
$$\widetilde M_j=I+\mathrm{Nil}(-\pi_j-\Delta H_j)+\varepsilon_jG^{\rm q}_j+E_j+\mathcal U_j+R_j,\qquad G^{\rm q}_j:=\begin{pmatrix}-\pi_j&1\\-(1+\varrho^{\rm q}_j)&0\end{pmatrix},\tag{12}$$
$$E_j:=\begin{pmatrix}\varepsilon_j\pi_jX^{\rm lin}_j-\dfrac{\kappa j(1+\varrho_j)}{\alpha_{m_j}\alpha_{m_j+1}}&-\varepsilon_jX^{\rm lin}_j\\[1ex]-\varepsilon_j\varrho^{\rm lin}_j&-\dfrac3{2j}\end{pmatrix}.\tag{13}$$
$E$ 为实矩阵，元素属于 $\mathcal A^{-1}_2$，$\|E_j\|\le K/j$；$\sum\|R_j\|<\infty$；$H_j$、$\mathcal U_j$ 与界 (24) 同 O3U 引理 6.3′。

*证明.* 沿用 O3U 引理 6.3′ 的证明 (i)–(v)，只把其中概括为「$\mathcal T^{-1}_1$」的项写成显式。记 $A^{\rm str}_j=\alpha_{m_j}\alpha_{m_j+1}(1+X_j)$，$X_j=X^{\rm lin}_j+X^{\rm q}_j$，$X^{\rm q}_j:=\frac{d_{m_j}d_{m_j+1}}{\alpha_{m_j}\alpha_{m_j+1}}$；则 $|X_j|\le Kj^{-1/2}$，$|X^{\rm q}_j|\le Kj^{-1}$，$\frac{s_j}{\alpha_{m_j}\alpha_{m_j+1}},\frac{s_{j-1}}{\alpha_{m_j}\alpha_{m_j+1}}\in\varepsilon_j(1+\mathcal S^{-1}_\infty)$（$\kappa j/s_j=\varepsilon_j$，$\alpha_{m_j}\alpha_{m_j+1}=4j^2(1+\mathcal S^{-1}_\infty)$，O3U 引理 3.2(c)），$(1+X)^{-1}=1-X+X^2(1+X)^{-1}$。

(i) $(1,2)$ 元：由 O3U 证明 (i)，$\frac{s_{j-1}}{A_j}-\frac{s_{j-1}}{A^{\rm str}_j}$ 可和；$\frac{s_{j-1}}{A^{\rm str}_j}=\varepsilon_j(1+\mathcal S^{-1}_\infty)(1-X^{\rm lin}_j+O(j^{-1}))=\varepsilon_j-\varepsilon_jX^{\rm lin}_j+O(j^{-3/2})$。

(ii) $(2,1)$ 元：O3U 证明 (ii) 给出 $(\widetilde M_j)_{21}=-\pi_j-\Delta H_j-\varepsilon_j(1+\varrho_j)-\mathcal Q^{\rm sm,2}_{m_j}/s_j+\ell^1$；按 (9) 写 $\varrho=\varrho^{\rm q}+\varrho^{\rm lin}$。

(iii) $(1,1)$ 元：$\frac{s_j\pi_j}{A^{\rm str}_j}=\varepsilon_j(1+\mathcal S^{-1}_\infty)\pi_j(1-X^{\rm lin}_j+O(j^{-1}))=\varepsilon_j\pi_j-\varepsilon_j\pi_jX^{\rm lin}_j+O(j^{-3/2})$（$\pi$ 有界）；$\frac{\kappa j(1+\varrho_j)}{A^{\rm str}_j}=\frac{\kappa j(1+\varrho_j)}{\alpha_{m_j}\alpha_{m_j+1}}+O(j^{-3/2})$（$\varrho$ 有界）；其余同 O3U 证明 (iii)。于是 $(\widetilde M_j)_{11}=1-\varepsilon_j\pi_j+(E_j)_{11}-\mathcal Q^{\rm sm}_{m_j}/A_j+\ell^1$。

(iv) $(2,2)$ 元：$s_{j-1}/s_j=(1-\frac1j)^{3/2}=1-\frac3{2j}+O(j^{-2})$。

(v) 界 (24)：同 O3U 证明 (v)，它只用 $|\delta_m|\le(\bar C+\tau)\sqrt m$ 与 $|\Delta\delta_k|\le2(\bar C+\tau)\sqrt{k+1}$。

$E$ 的元素由引理 5.1(a) 与引理 3.2(b) 属于 $\mathcal A^{-1}_2$（$\varepsilon_j$、$\frac{\kappa j}{\alpha_{m_j}\alpha_{m_j+1}}$、$\frac1j$ 为光滑符号）。$\square$

§9 [U] 在可数谱线代理链上数值复核了 (12)(13)：$j^{3/2}\|R_j\|$ 对 $j\le10^6$ 与谱线数 $41\sim641$ 一致有界。

### 5.5 定理 B‴ 的证明

**预剪切.** 令 $\widehat W_j:=(I+\mathrm{Nil}(H_j))W_j$（第一分量仍为 $u_j$），$\widehat M_j:=(I+\mathrm{Nil}(H_{j+1}))\widetilde M_j(I-\mathrm{Nil}(H_j))$。O2 (31) 的计算只用到 $\varepsilon_jG$ 的第一行与 $(2,2)$ 元为零（§9 [S]），而 $G^{\rm q}$ 与 $G$ 的第一行相同。$E_j$、$\mathcal U_j$、$R_j$ 的相应修正分别为 $O(|H_j|/j)$、$O(|H_j|\eta/j)$、$O(\|R_j\|)$，都可和。故 O3U (25)(26) 在把 $G$ 换为 $G^{\rm q}$ 后成立：$\widehat M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG^{\rm q}_j+E_j+U_j+\widehat R_j$，大 $j$ 时 $\|U_j\|\le(1+\tau')c_B\eta/j$，$c_B=4\mathfrak c$，$\sum\|\widehat R_j\|<\infty$，$\det\widehat M_j=(1-\frac1j)^{3/2}$。

**验证定理 A‴ 的假设**（$\varrho$ 的角色由 $\varrho^{\rm q}$ 担任，$c_\varepsilon=\frac{\sqrt\kappa}2$）。

- (D1)：引理 5.1(a)(d)。
- (D2)：$\varrho^{\rm q}$ 实且有界。令 $\mu_j$、$\mu_\infty$ 如引理 5.1(c)，$k_j:=1-\mu_j^2$，$k_\infty:=1-\mu_\infty^2=1-8C_\pi^2/\kappa$，则 $\mu-\mu_\infty,\ k-k_\infty\in\mathcal S^{-1/2}_2$，并且
$$\bar N_j:=\widehat N(\mu_j,k_j)=\begin{pmatrix}\mu_j&1\\-1&-\mu_j\end{pmatrix}.$$
由引理 5.1(b) 与引理 3.3，$\mathcal P:=\int(S\Pi^{\rm a})^{\rm osc}$ 是 $\mathcal A^0_1$ 中有界的实序列，$\Delta\mathcal P=(S\Pi^{\rm a})^{\rm osc}+r^{\mathcal P}$，$|r^{\mathcal P}_j|\le K/j$。令
$$Y_j:=\begin{pmatrix}\mathcal P_j&0\\-(\Pi_j^2+F_j)&-\mathcal P_j\end{pmatrix}.\tag{14}$$
由 $G'_{11}-\bar N_{11}=(S\Pi^{\rm a})_j-\mu_j+\Pi^{\rm r}_{j+1}$、$G'_{21}-\bar N_{21}=-(\varrho^{\rm q}_j+\Pi^2_{j+1})$ 与 (11)，
$$\Delta Y_j-(G'_j-\bar N_j)=\begin{pmatrix}r^{\mathcal P}_j-\Pi^{\rm r}_{j+1}&0\\ \varrho^{\rm rem}_j&-r^{\mathcal P}_j+\Pi^{\rm r}_{j+1}\end{pmatrix}.\tag{15}$$
由引理 5.1(b) 与引理 5.2，其范数不超过 $K/j$，即 (4)。
- (D3)：引理 5.3。
- (D3⁺)：$L$、$E$、$G'$、$Y$、$\bar N$ 的元素都属于某个 $\mathcal A^{\mu}_1$：$\Pi,\varrho^{\rm q},\mathcal P,F\in\mathcal A^0_1$，$\mu_j$ 为符号，$E$ 的元素属于 $\mathcal A^{-1}_1$；又 $\varepsilon_j^2=\frac\kappa{4j}$。由引理 3.2(b)(c)，$E''$ 的元素属于 $\mathcal A^{-1}_1$。
- (A4)：$\mathfrak u=(1+\tau')c_B\eta$。(A5)：$\widehat R$。(A6)：$\beta=\frac34$。

*(i).* $k_\infty=1-q_\pi>0$，$q_\pi:=C_\pi^2/(2\pi\lambda^2)$，$\mu_\infty^2=q_\pi$。同 O3U §6.4 (i)：$\varkappa_V$ 为 O3U (18)，$c_A\le(1+\varkappa_V)\mathfrak c^2$（引理 5.1(d)），$c_A\mathfrak u\le(1+\tau')c_*\eta$。定理 A‴(i) 给出 $|\widehat W_n|\le K_\tau n^{-3/4+(1+\tau')c_*\eta+\tau}$；$\tau,\tau'$ 任意，$|u_n|\le|\widehat W_n|$，得估计。$z$ 只进入可和项 $R$，故结论对一切 $z\in\mathbb C$ 成立（常数可依赖 $z$）。若 $c_*\eta<\frac14$，取 $\tau$ 使 $-\frac32+2c_*\eta+2\tau<-1$，则 $P^{(r)}_j(i)$ 平方可和，由 O3U 引理 3.1′(c)（即 O2 引理 3.1(iv)，对一切正数列 $a_m$、$b_m=0$ 成立），两链为 $(1,1)$。$\mathcal K$ 有限时 $E''$ 的表示有限，定理 A‴ 第 3 步可取 $F'$ 为全部频率（注 4.1）；$\eta=0$ 时 $\mathfrak u=0$、没有尾部，$u''=0$，第 4–6 步给出不含 $\tau$ 的指数 $-\frac34$。

*(ii).* 定理 A‴(ii) 给出 $\widehat M$ 系统在 $j\ge j_4$ 上的解，$|\widehat W_n|\ge c_1e^{c_2\sqrt n}$。其余同 O3U §6.4 (ii)：$W_j:=(I-\mathrm{Nil}(H_j))\widehat W_j$ 给出 O2 (21) 在 $j\ge j_4$ 上的解；因 $A_j>0$，可向 $j<j_4$ 唯一延拓为链方程的解 $u$。若 $u\in\ell^2$，则 $|\widehat W_j|\le K'j^{1/2}$，矛盾。故 $u\notin\ell^2$；由 O2 推论 7.1′，$\mathrm{def}(T^r)=(0,0)$。这里 $\eta$ 只需有限。$\square$

## 6. 推论（无条件）

**推论 6.1（可数谱线代理链；O3U 推论 7.3 的可数版本）.** 设 $\sigma>0$，$\mathcal K$ 至多可数，$\Omega_k\in[0,\pi)$ 两两不同，(C) 成立，$\varphi_k$ 任意，$e^{\rm str}\in\mathcal T^0_3$；$m\ge m_0$ 时令 $a_m:=\alpha_m(\sigma)+\delta_m+e^{\rm str}_m$，$m<m_0$ 时令 $a_m:=\alpha_m(\sigma)$，$m_0$ 取得使 $a_m>0$。则对一切 $\lambda>0$：$k_\infty=1$，两条链的一切解为 $O(j^{-3/4+\tau})$（任意 $\tau>0$），两链极限圆，$\mathrm{def}(T_0)=(2,2)$。特别地：(a) 可数多个精确共振对 $\Omega_k+\Omega_l=\pi$ 不产生额外均值，也不进入与 $2\pi\lambda^2$ 比较的常数；在链变量中它们给出 $2\Omega_k\equiv-2\Omega_l$，二次项含依赖相位的零频分量。(b) 和频、差频及更高阶组合频率可以任意接近 $0$ 或 $\pi$（包括在 $0$ 或某个内点累积），不受任何限制。

*证明.* $\Omega_k\ne\pi$，故 $C_\pi=0$。$|\delta_m|\le(\sum_k|C_k|)\sqrt m$，$e^{\rm str}$ 有界，$\alpha_m\ge m$，故 $m_0$ 充分大时 $a_m>0$；(H1′)、(H2∞)、(H3′)、(H4′) 以 $e^{\rm sm}=t=0$、$\eta=0$ 成立；用定理 B‴(i)。(a)(b)：定理 B‴ 的假设不含任何组合频率条件，$k_\infty$ 只依赖 $C_\pi$。$\square$

**推论 6.2（A 路线型线表的权）.** 对 $\gamma>0$、$\gamma\ne1$，$\Omega_\gamma=4\arctan\gamma-\pi$ 的标准形 $|\Omega_\gamma|\in(0,\pi)$ 满足
$$\cos\frac{|\Omega_\gamma|}2=\frac{2\gamma}{1+\gamma^2},\qquad w(|\Omega_\gamma|)=\frac{1+\gamma^2}{2\gamma}=\frac12\Bigl(\gamma+\frac1\gamma\Bigr).$$
对线表 $\{(\gamma,C_\gamma,\varphi_\gamma)\}_{\gamma\in\mathcal G}$（$\mathcal G\subset(1,\infty)$ 至多可数；$\Omega_\gamma$ 关于 $\gamma$ 严格递增，故频率两两不同），(C) 等价于 $\sum_{\gamma\in\mathcal G}|C_\gamma|\,\gamma<\infty$；若 $\mathcal G$ 有界，(C) 等价于 $\sum_\gamma|C_\gamma|<\infty$。所有 $|\Omega_\gamma|<\pi$，没有 $\pi$ 线。故满足 (C) 的 A 路线型可数线表构成的代理链（加任意 $e^{\rm str}\in\mathcal T^0_3$），对一切 $\sigma,\lambda>0$ 两链极限圆。

*证明.* $\gamma>1$ 时 $\frac{\Omega_\gamma}2=2\arctan\gamma-\frac\pi2$，$\cos\frac{\Omega_\gamma}2=\sin(2\arctan\gamma)=\frac{2\gamma}{1+\gamma^2}$；$\gamma<1$ 时 $|\Omega_\gamma|=\Omega_{1/\gamma}$，而该表达式在 $\gamma\mapsto1/\gamma$ 下不变。$\gamma>1$ 时 $\frac\gamma2\le\frac{1+\gamma^2}{2\gamma}\le\gamma$。最后一句由推论 6.1。$\square$

注：$\frac{2\gamma}{1+\gamma^2}=x_\gamma$ 正是 A-JACOBI-RESONANCE 驻相推导中的共振点（该记录 concl 字段）；第一次平均的权即 $1/x_\gamma$。这只是观察，不承重。

**注 6.3（与 O3U 定理 B′ 比较）.** $\mathcal K$ 有限时，定理 B‴ 的 (i)(ii) 与 O3U 定理 B′ 给出相同的界：此时 $E''$ 的表示有限，定理 A‴ 第 3 步可取 $F'$ 为全部频率（注 4.1），$\eta=0$ 时不含 $\tau$。B‴ 的证明不经过 O3U 引理 6.2′ 的均值计算，Kapitza 抵消由引理 5.2 的精确导数结构取代。两者相容：对 (11) 两端取均值，$\langle\varrho^{\rm q}\rangle_j+\langle(S\Pi)^2\rangle_j=\langle\Pi^2+F\rangle_{j+1}-\langle\Pi^2+F\rangle_j+\langle\varrho^{\rm rem}\rangle_j=O(j^{-1})$（均值是 $\mathcal S^0_1$ 符号），再加上 $\langle\varrho^{\rm lin}\rangle\in\mathcal S^{-1/2}_2$（$j^{-1/2}$ 阶只来自 $\pi$ 线；常数项 $(\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j})/(\kappa j)$、$e^{\rm str}$ 与 $\Omega=0$ 的线只贡献 $O(j^{-1})$ 或更小），即 O3U (22) 的 $\langle\varrho\rangle+\langle(S\Pi)^2\rangle\in\mathcal S^{-1/2}_2$。

## 7. 实际 $(\mathcal P,\sigma)$ 的条件式

**输入 $(\mathrm S^\infty_{\mathcal P,\sigma})$（可数谱线共振律；本地命名，未证）.** 实际 $a_m:=a_m(\mathcal P,\sigma)$ 满足：存在满足 (C) 的标准形可数线表 $(C_k,\Omega_k,\varphi_k)_{k\in\mathcal K}$，使对每个 $\eta>0$，存在 $m_0(\eta)$ 与实序列分解
$$a_m-\alpha_m(\sigma)-\delta_m=e^{\rm str}_m+e^{\rm sm}_m+t_m\qquad(m\ge m_0(\eta)),$$
$e^{\rm str}\in\mathcal T^0_3$（有限频率集），$\sup|e^{\rm sm}|\le\eta$，$t$ 有界且 $\sum m^{-1/2}|t_m|<\infty$；分解可随 $\eta$ 变，线表不随 $\eta$ 变。**弱形式 $(\mathrm S^{\infty,\rm w}_{\mathcal P,\sigma})$**：同样的分解只对某个有限 $\eta$ 存在。

**推论 7.1（THM-COND）.** 设 $\mathcal P$ 有限、$\sigma>0$、$\lambda>0$。
(a) 在 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 下，若 $C_\pi^2<2\pi\lambda^2$，则 $\mathrm{def}(T_0)=(2,2)$，每条 Fourier 子扇区链为 $(1,1)$，链方程的一切解为 $O(j^{-3/4+\tau'})$（任意 $\tau'>0$）。
(b) 在 $(\mathrm S^{\infty,\rm w}_{\mathcal P,\sigma})$ 下，若 $C_\pi^2>2\pi\lambda^2$，则 $\mathrm{def}(T_0)=(0,0)$。
(c) 特别地，若 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 中没有 $\pi$ 线，则对一切 $\lambda>0$，$\mathrm{def}(T_0)=(2,2)$。

*证明.* O3U 引理 3.1′ 适用。(a) $c_*$ 只依赖 $C_\pi$、$\bar C\le\sum_k|C_k|$ 与 $\lambda$，不依赖 $\eta$；取 $\eta>0$ 使 $c_*\eta<\min(\frac14,\frac{\tau'}2)$，用定理 B‴(i)，其中 $\tau=\tau'/2$。(b) 用定理 B‴(ii)。(c) 由 (a)，$C_\pi=0$。$\square$

**与 O3U 的关系.** 有限线表满足 (C)，故 $(\mathrm S_{\mathcal P,\sigma})\Rightarrow(\mathrm S^\infty_{\mathcal P,\sigma})$，推论 7.1 包含 O3U 推论 8.1。反之，设 $a_m-\alpha_m-f_m$ 在尾部有界，其中 $f$ 为无穷多条振幅非零、绝对可和、频率在 $(0,\pi)$ 内两两不同的谱线之和；由 O3U 引理 8.2，$(\mathrm S_{\mathcal P,\sigma})$ 与其弱形式都不成立。而只要 $f$ 的线表满足 (C)，且有界余项具有上述 $\eta$ 分解，$(\mathrm S^\infty_{\mathcal P,\sigma})$ 就成立。故 $(\mathrm S^\infty)$ 严格更弱。O3U §8 指出的「$|\mathcal P|\ge2$ 时可能需要无穷谱线版本」这一缺口，由本节在条件式层面闭合。

**$\{2,3\}$（$\sigma=\frac12$）的读数（不承重）.** 把 A 路线的记录读成 $(\mathrm S^\infty_{\{2,3\},1/2})$，需要以下前提，状态分列：
- 频率律 $\Omega_\gamma=4\arctan\gamma-\pi$：对 $d_n$ 整体为 `CONJ`（A-JACOBI-RESONANCE），对驱动项为 THM（A-FREQ-IS-GUDERMANN）。
- 支撑为初级集 $\{2,3,6,\frac32\}$ 加近 1 族（$\log_23$ 的渐近分数与中间分数给出的 $\frac43,\frac98,\frac{32}{27},\ldots$）：`NUM`（A-CLOSURE-DEFECT 在 $\gamma=a/b$、$\max(a,b)\le400$、$n<2000$ 内的拟合；A-JACOBI-RESONANCE 的 ⛔ 更正）。
- 振幅绝对可和：只有 `NUM` 读数「随高度递减」（$0.265,0.170,0.045,0.016$，其余 $<0.002$），没有尾部估计；作为条件列出。
- 振幅为常数（不缓变），余项具有 $\eta$ 分解：在单素数情形，A-RESONANCE-SPECTRUM（`NUM`）在 $n\le10^3$ 内测得 $d_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+B_p\cos(2\Omega_pn+\psi_p)+O(n^{-1/2})$，$j\ge3$ 的谐波未分辨。二次谐波是一条 $O(1)$ 谱线，可放入 $e^{\rm str}$；余项 $O(n^{-1/2})$ 在 $n\ge m_0(\eta)$ 上不超过 $\eta$，可放入 $e^{\rm sm}$。单素数主线的余下一步即 UNVER-RESONANCE-LAST-STEP（OPEN）。$|\mathcal P|\ge2$ 的余项结构没有测量；若其中有可数多条振幅绝对可和的 $O(1)$ 谱线，有限多条放入 $e^{\rm str}$、其余放入 $e^{\rm sm}$ 即可。
- 没有 $\pi$ 线，也不在 $\pi$ 附近累积：由 $|\Omega_\gamma|<\pi$ 与 $\gamma$ 有界（推论 6.2），(C) 化为振幅绝对可和。

上述前提齐备时，推论 7.1(c) 给出 $\{2,3\}$、$\sigma=\frac12$ 的 $\mathrm{def}(T_0)=(2,2)$ 对一切 $\lambda>0$ 成立。这是条件式，不改变实际链的条件性。精确共振 $\Omega_2+\Omega_3=\pi$（A-RESONANCE-FREQ-ARITH）由推论 6.1(a) 无害。近 1 族的二阶组合除数趋于 $0$（§9 [D]），但本定理不需要它们的任何下界：O3F 引理 1.3 的 Baker 型间隙（控制 $|\log\gamma|$，即近 1 族频率离 $0$ 多近）在本定理中不出现；近 $\pi$ 的和频关系是加法关系，不由引理 1.3 控制，本定理同样不需要。A-RESONANCE-FREQ-ARITH concl (b) 的「候选频率集在模 $\pi$ 下有无穷 $\mathbb Q$-秩」也不影响 $\{2,3\}$ 落在条件的哪一侧：定理 B‴ 与 (C) 不含任何算术或线性独立性假设；这一秩只与 audit_two（需要组合频率的下界）和 Floquet 型方法（需要同时逼近）有关。此外，(b) 所涉的候选频率 $\Omega_{p^m}$（$m\ge2$）按选择规则（A-CLOSURE-DEFECT，`NUM`）振幅为零，该记录的 note 也写明 (b) 是关于频率集、不是关于观测支撑的陈述。$\sigma\ne\frac12$ 时语料没有频率律（同 O3U §8）。

## 8. 未覆盖的配置

1. **临界情形 $C_\pi^2=2\pi\lambda^2$.** $k_\infty=0$，$N_\infty$ 幂零，定理 A‴ 不适用；判定需要 $\Lambda_j$ 中 $O(j^{-1})$ 的项（$\varepsilon_j(\bar N_j-N_\infty)$ 与 $\langle E''\rangle_j$）的显式值，后者含谱线乘积的均值。
2. **(C) 不成立：谱线在 $\pi$ 附近累积.** 因 $\cos\frac\Omega2=\sin\frac{\pi-\Omega}2$，(C) 的近 $\pi$ 部分就是 $\sum_k|C_k|/(\pi-\Omega_k)<\infty$。(C) 不成立时证明在第一次平均处失效：$\mathcal P$ 可以无界。

   **观察 8.1（`NUM`，不承重，前渐近；§9 [X]）.** 无穷族 $\Omega_k=\pi-2^{-k}$（$k\ge1$）、$C_k=A2^{-pk}$ 在 $p\le1$ 时不满足 (C)。所算的是它的截断 $k=1,\ldots,29$：(C) 对截断成立（$p\le1$ 各组的 $\mathfrak C_w$ 在 $1.7\times10^2$ 到 $4.8\times10^5$ 之间），定理 B‴ 与 O3U 定理 B′ 预言截断的包络最终为 $O(j^{-3/4})$、两链极限圆。$j\le10^6$ 只含 $k\le9$ 的穿越（注 8.2），故观察只作为无穷族在这一窗口内的代理。参数：随机相位，$C_\pi=0$，$\lambda=0.3$，$\sigma=\frac12$，$r=0$，$z=0$，两个随机种子。下面「相对包络」指 $\log(\max|u|\,j^{3/4})$。
   - $p=\frac12$（无穷族满足 $\sum|C_k|<\infty$、不满足 (C)，$C_k^2/(\pi-\Omega_k)\equiv A^2$）：$A=0.2$ 时相对包络在 $0.1\sim1.6$ 之间起伏。$A=0.5$ 时从 $1.7$ 升到 $4.8$（第二个种子从 $0.4$ 升到 $3.6$），$\sum_{j\le n}|u_j|^2$ 在 $n=10^3,10^4,10^5,10^6$ 处为 $5.5,25.8,45.7,72.7$（第二个种子 $1.8,2.8,7.4,11.8$）。$A=1$ 时相对包络升到 $13.0$／$10.9$，部分和达 $2\times10^8$／$3\times10^7$。$A=3$ 时相对包络升到 $89.9$／$84.2$，部分和达 $3.5\times10^{74}$／$3.5\times10^{69}$。
   - $p=\frac34$（无穷族不满足 (C)，但 $\sum C_k^2/(\pi-\Omega_k)<\infty$）：$A=1$ 时相对包络稳定在 $3.5$ 与 $-0.4$ 附近，部分和收敛（$13.6$／$1.614$）；$A=3$ 时相对包络在最后一段 $3\times10^5\to10^6$ 仍分别增长 $0.35$ 与 $0.43$（$12.3\to12.6$，$10.2\to10.7$），比 $p=\frac12$ 的增长小得多。
   - $p=1$（无穷族不满足 (C)，处在边界上；$\sum C_k^2/(\pi-\Omega_k)<\infty$）：$A=3$ 时相对包络趋于 $5.3$／$5.2$；$\sum_{j\le10^6}|u_j|^2=368$／$444$，逐十倍的增量为 $122,137,78$ 与 $169,175,52$。
   - 对照 $p=\frac32$（无穷族满足 (C)）：相对包络稳定（$0.6$／$1.3$），部分和收敛。

   复核人的独立计算（[复核报告](../reviews/o3-cla-adversarial-review.md) §4.5，`NUM`）另有两类对照。一是单条满足 (C) 的近 $\pi$ 线（$\epsilon=0.003$，$C=0.25$，$\lambda=0.3$）：相对包络在预言的穿越 $j_*=\kappa/(4\epsilon^2)$ 处跃升约 $33$，$\sum_{j\le10^6}u_j^2$ 达 $10^{26}$，此后包络回到 $j^{-3/4}$ 律，而按定理这条链是极限圆。二是同一族只取 $k\le7$：最后一次穿越（$1.85\times10^4$）之后，相对包络平稳。复核人的数值还显示，跳变集中在 $j_k$ 附近，量级与 $2C_k^2/\epsilon_k$ 同阶。

   读法：在 $j\le10^6$ 的窗口内，所算截断的放大发生在各次穿越处；定理的常数不受 $\sum|C_k|$ 控制，随近 $\pi$ 的穿越次数增长。有限窗口内的巨大部分和不表示「非 $\ell^2$」，上述单线对照即是一例。对无穷族，放大是否无限持续，数值不能判定；注 8.2 的启发式预测 $C_k^2/\epsilon_k$ 不可和时放大不停止。

   **注 8.2（启发式，未证，不承重）.** 单条线 $\Omega=\pi-\epsilon$ 在链变量中的剪切是缓慢转动的均值剪切 $\Pi_j\approx\mu_0\cos(2\epsilon j+\psi)$，$\mu_0=2\sqrt2C/\sqrt\kappa$。在 WKB 时间 $s=\sum\varepsilon_j\approx\sqrt{\kappa j}$ 下，平均后的系统近似为 $\dot x=\Pi x+y$、$\dot y=-x-\Pi y$，即 $\ddot x+(1-\Pi^2-\dot\Pi)x=0$，其中 $\Pi=\mu_0\cos(2\epsilon s^2/\kappa+\psi)$。这是一个调频的参数驱动，瞬时频率 $4\epsilon s/\kappa$ 在 $s_*=\kappa/(2\epsilon)$ 处穿过主参数共振 $2$，即 $j_*=\kappa/(4\epsilon^2)$。穿越附近 $-\dot\Pi\approx2\mu_0\sin\phi$，Mathieu 不稳定区的半宽与增长率都 $\asymp\mu_0$，调频率为 $4\epsilon/\kappa$，停留时间 $\asymp\mu_0\kappa/\epsilon$，故对数放大（符号与大小依赖相位）$\asymp\mu_0^2\kappa/\epsilon\asymp C^2/\epsilon$。对 lacunary 族，各次穿越彼此分开（$j_k\approx\kappa4^k/4$），总效应像一串 $SL_2$ 型「踢」的乘积：踢不衰减（$C_k^2/\epsilon_k\equiv A^2$）时范数以正速率增长；$\sum C_k^2/\epsilon_k<\infty$ 时总效应有界。(C) 成立时，这一效应被定理吸收：头部谱线的效应进入常数（阈值与可和余项），尾部谱线的效应进入 $E''_{\rm t}$ 的任意小指数损失；指数 $-\frac34$ 不变（$\eta=0$ 时至多差 $\tau$）。

   推测（不登记）：在 $\sum|C_k|<\infty$ 下，近 $\pi$ 部分的自然条件可能是 $\sum_kC_k^2/(\pi-\Omega_k)<\infty$；其反面可能存在没有 $\pi$ 线的极限点链。若后者成立，则「亏指数只由 $C_\pi$ 决定」对一般可数谱线是错的，(C) 型的近 $\pi$ 条件不可删去。严格处理属于路线 audit_six。
3. **振幅不绝对可和.** $\delta_m$ 不一定是 $O(\sqrt m)$，不在框架内。
4. **缓变振幅与连续谱.** $C_k$ 依赖 $m$，且不能写成 $e^{\rm str}$ 或 $\eta$ 分解；或连续谱 $\sqrt m\int\cos(\Omega m)\,d\nu(\Omega)$（$\nu$ 非原子）。不在框架内。
5. **椭圆侧无结构余项不小**（$c_*\eta\ge\frac14$）：同 O3U，不判定。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-cla-check.py`，输出 `route-c/evidence/route-c-o3-cla-check.out.txt`（numpy、sympy，双精度，约 4 分钟）。按复核意见 O3CR-01、O3CR-08，复核后只改了 [X]、[D] 两节的打印标签与文档串，数值不变；复核时的版本原样存为 `route-c/evidence/route-c-o3-cla-check.frozen.py` 与 `route-c/evidence/route-c-o3-cla-check.frozen.out.txt`。链方程用 O2 §6.2 的 $(x,y)$ 一阶形式推进到 $j\approx10^6$，$z=0$，初值 $x_1=1$、$y_0=0$；$k_{\rm meas}$ 的定义与 O3U §9 相同；小 $m$ 处取 $a_m=\alpha_m(\sigma)$ 以保正性。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [S] | 恒等式 (11)；$\cos\frac{\lvert\Omega_\gamma\rvert}2=\frac{2\gamma}{1+\gamma^2}$；$\lvert e^{i\Omega}-1\rvert/\lvert e^{2i\Omega}-1\rvert=1/(2\cos\frac\Omega2)$；$\widehat N^2=-kI$ 与 $k<0$ 时的特征向量；O2 (31) 的预剪切修正只依赖第一行且要求 $(2,2)$ 元为零；剪切恒等式 O2 (11)(12) | — | sympy 全部为真；$\cos$ 公式在 200 个 $\gamma$ 上的浮点误差 $\le2.8\times10^{-16}$ | 代数核对 |
| [U] | 三组可数谱线（$K=10,40,160$；$41,161,641$ 条线：在 $0$ 累积、精确共振对、在 $\frac\pi3$ 累积、在 $\pi$ 累积且满足 (C)、一条 $\pi$ 线、两条 $O(1)$ 线），$\lambda=\sigma=\frac12$，$j=10^3\sim10^6$ 各取 2000 个连续 $j$ | (11) 精确；$j^{3/2}\lVert R\rVert$、$j\lVert\Delta Y-(G'-\bar N)\rVert$、$\sup\lVert Y\rVert$、$j\lVert E''\rVert$、$j^{3/2}\lVert R''\rVert$ 有界；$\mu\to\mu_\infty$ | (11) 误差 $\le5.6\times10^{-16}$；上述五量分别 $\le11.5$、$\le4.9$、$\le2.2$、$\le10.9$、$\le20.6$，对 $K$ 与 $j$ 无增长趋势；$\mu$ 在 $j=10^5$ 起与 $\mu_\infty=\pm0.22047$ 五位一致。同时二阶最小除数为 $3.7\times10^{-4},6.2\times10^{-7},1.0\times10^{-12}$，有限谱线方法所需的 $\Sigma_2=1.85,2.64,6.44$ 随 $K$ 增长；(C) 的和为 $5.13,5.34,5.37$ | 引理 5.2、5.3 与定理 A‴ 第 2 步对谱线数一致 |
| [D] | A 路线 $\{2,3\}$ 线表：$\Omega_\gamma$、$\pi-\Omega_\gamma$、权 $w$、$C_\gamma w$；近 1 族（$\lvert a\log2-b\log3\rvert$ 的逐次极小，即最佳逼近；不含 A-CLOSURE-DEFECT 读法中的中间分数 $\frac53$，即 $\gamma=\frac{32}{27}$；前 7 个频率即七条线，此后依次接上近 1 族；近 1 族的头两项 $\frac43,\frac98$ 与七条线重复，故前 10、13、17 个频率中各含两个重复）；前 $n$ 个频率的最小二阶除数 | $w=\frac{1+\gamma^2}{2\gamma}$ | 七条线 $\sum C=1.613$、$\sum Cw=2.528$，最大权 $3.08$（$\gamma=6$）；近 1 族 $\Omega\to0$（到 $1.5\times10^{-5}$），权 $\to1$；最小二阶除数 $0.186$（前 7、10 个）、$8.4\times10^{-3}$（13 个）、$4.4\times10^{-5}$（17 个） | 推论 6.2 与 §7：(C) 等价于振幅可和；audit_two 所需的二阶除数下界确实退化 |
| [A] 椭圆 | 阿基米德对照；$\{2,3\}$ 七线加近 1 族尾（共 15 条，$\lambda=0.2,1$）；30 对精确共振对（振幅至 $1$，$\lambda=0.2$，门槛 $\sqrt{2\pi}\lambda=0.50$）；在 $0$、$\pi$ 累积加共振对加 $O(1)$ 线（$\sigma=1.5$）；$\pi$ 线 $C=0.3$ 加两族；$\pi$ 线 $C=0.6$、$\varphi=1$ 加共振对（$\sigma=2$） | $k=1$；$0.8408$；$0.8142$ | $k_{\rm meas}=0.9999\sim1.0025$；$0.8389\sim0.8428$；$0.8153$；包络指数 $-0.751\sim-0.755$（$[10^5,9\times10^5]$）；$\sum\lvert u\rvert^2$ 在 $10^4,10^5,10^6$ 处收敛 | 定理 B‴(i) 与推论 6.1、6.2 |
| [H] 双曲 | $\pi$ 线 $C=1$ 加在 $0$ 累积族与 30 对共振对（$\lambda=0.3$）；$\pi$ 线 $C=1.2$、$\varphi=0.5$ 加在 $\pi$、$0$ 累积族（$\sigma=2$）；第一组加随机 $\lvert e^{\rm sm}\rvert\le1$ | $\log\lvert u_j\rvert\approx A\sqrt j$，$A=\sqrt{\lvert k_\infty\rvert\kappa}=1.8644$、$2.0852$ | 拟合 $A=1.8644$、$2.0852\sim2.0853$（四至五位一致），$[10^5,10^6]$ 上无变号，$\log\lvert u(10^6)\rvert\approx1.8\times10^3\sim2.1\times10^3$ | 定理 B‴(ii)，含大的无结构项 |
| [X] 前渐近 | 观察 8.1 的族 $\Omega_k=\pi-2^{-k}$，$C_k=A2^{-pk}$（截断到 $k\le29$），$p=\frac12,\frac34,1,\frac32$ | 定理适用于所算截断（包络最终 $O(j^{-3/4})$）；无穷族在 $p\le1$ 时不满足 (C) | 见观察 8.1 | 穿越造成的前渐近放大；无穷族的行为数值不能判定（`NUM`） |

与语料数值的关系：A-DEFICIENCY-NUM 在真链 $n\le10^3$ 上测得的极限圆迹象（含 $\{2,3\}$），与推论 7.1(c) 的条件结论方向一致，但不是它的证据；A-DEFICIENCY-NOT-PREASYMPTOTIC 的单频代理链是推论 6.1 的特例；A-FLOQUET-NO-BLOCK 记载的「双频代理链 Floquet 可观测量发散」是该方法自己的可观测量（O3U 推论 7.3 后的说明），与 [A] 不矛盾。

## 10. 障碍记录（替代路线库 §8 模板）

- **原目标及精确量词.** 一般有限 $\mathcal P$、全部 $\sigma>0$、给定 $\lambda>0$：$W=-J_\sigma^2+\rho^2N+cI$（$\rho,c$ 阿基米德规范）在 $c_{00}$ 上的闭包 $T_0$ 的亏指数，以及清楚指定的自伴延拓数据（主计划 O3）。本子命题只处理亏指数在可数谱线调制类上的二择一。
- **断点位置与目前最强的严格结论.** 无条件：定理 A‴、B‴（满足 (C) 的可数谱线调制链类的亏指数二择一，临界情形除外，对一切 $\sigma>0$ 与一切组合频率配置），推论 6.1、6.2。条件：$(\mathrm S^\infty_{\mathcal P,\sigma})$ ⟹ $C_\pi^2<2\pi\lambda^2$ 时 $(2,2)$；$(\mathrm S^{\infty,\rm w}_{\mathcal P,\sigma})$ ⟹ $C_\pi^2>2\pi\lambda^2$ 时 $(0,0)$。断点：$(\mathrm S^\infty_{\mathcal P,\sigma})$；临界情形；(C) 不成立的配置；谱线有无穷多条且 $\eta=0$ 时的 $\tau$；可数谱线类带渐近意义的边界数据（Levinson 图卡）。
- **障碍类型及证据强度.** 条件式。$(\mathrm S^\infty_{\mathcal P,\sigma})$ 的证据只有 $\sigma=\frac12$ 的 `NUM` 与 A 路线的 `CONJ`／`OPEN` 结构。(C) 的近 $\pi$ 部分是否必要：只有启发式（注 8.2）与前渐近 `NUM`（观察 8.1，所算截断满足 (C)）。
- **路线 audit_one（选择）.** 关键引理：引理 3.2、3.3、5.1–5.3，定理 A‴；输入 (C)、(H3′)(H4′)；损失：谱线有无穷多条且 $\eta=0$ 时指数 $-\frac34+\tau$；不换对象；已检验到：二择一与条件式完成；下一步：在 audit_one 的框架内处理临界情形（需要 $\langle E''\rangle$ 的显式值），或为可数谱线类给出带渐近意义的边界数据（需 audit_two 型的可和性或新的论证）。
- **路线 audit_two（全频率二阶平均）.** 与 audit_one 的机制差异：不截断，对 $E''$ 的全部可数频率解第二个同调方程。关键引理：$E''$ 的二至四阶组合频率的加权可和性。输入：近 1 族内差频与和频的 Baker 型下界（O3F 引理 1.3 可给），一般组合的有效线性型下界（需要带高度依赖的 Baker 型界，不在 91-SOURCES），以及快于除数下界的振幅衰减（`NUM` 都没有）。损失：多项算术输入。收益：$\eta=0$ 时去掉 $\tau$，并可望给出可数谱线类的 Levinson 型渐近（带渐近意义的边界数据所需）。不换对象。已检验到：§9 [D]、[U] 的除数与 $\Sigma_2$ 数值。下一步：写出 $E''$ 组合频率的准确集合与所需下界，判定 CLASSIC-BakerLinearForms 能否承担（不能时须自证或登记带高度依赖的形式）。
- **路线 audit_six（近 $\pi$ 的绝热穿越）.** 与 audit_one 的机制差异：对慢的近 $\pi$ 谱线不作平均，以绝热不变量与穿越估计代替。关键引理：离散系统穿越参数共振的一致估计（须在文件内自证，或单列为未入单输入）；输入：无新算术输入；损失：近 $\pi$ 族的条件改为 $\sum C_k^2/(\pi-\Omega_k)<\infty$ 型，其余不变，常数依赖穿越估计；不换对象；已检验到：注 8.2 的启发式与观察 8.1 的前渐近数值（复核人的独立数值印证了穿越尺度）；下一步：先对单条近 $\pi$ 线证明穿越估计的一致形式，再处理 lacunary 族，或在其反面构造没有 $\pi$ 线的极限点例。
- **路线 audit_four、audit_five（排除）.** audit_four 被 Floquet 记录阻断；audit_five 的尾部谱线在传递矩阵中是 $O(1)$，不能当作扰动。
- **本次记录选择继续的路线与依据.** audit_one：它只用 (C) 一项新输入，对一切组合频率配置给出严格二择一，并闭合 O3U §8 在条件式层面的无穷谱线缺口；audit_two 需要清单外的算术输入，audit_six 需要新的穿越估计。
- **本次记录实际完成的证明及其文件位置.** 本文件 §3–§7。
- **尚未解决的最小断点.** (1) $(\mathrm S^\infty_{\mathcal P,\sigma})$（$\sigma=\frac12$、$\mathcal P=\{p\}$ 时即单线情形，UNVER-RESONANCE-LAST-STEP）；(2) 临界情形；(3) (C) 不成立的配置（audit_six）；(4) 可数谱线类带渐近意义的边界数据：O3B 注 5.2 的标架图卡对一切极限圆链成立（含本文件的类），断点只在 Levinson 图卡（O3B 定理 C）；可数谱线时 $E''$ 的尾部 $O(\delta/j)$ 不可和，需 audit_two 或新的论证；(5) $\sigma\ne\frac12$ 的共振律。
- **登记事项（Z1）.** THM-COND 的输入 $(\mathrm S^\infty_{\mathcal P,\sigma})$、$(\mathrm S^{\infty,\rm w}_{\mathcal P,\sigma})$ 是本地命名，拟在 Z1 登记为 UNVER，并在推论 7.1 的 hyp 中点名（进度台账 z1_followups 同步记录）；观察 8.1 拟登记为 `NUM`，登记文本写作「29 线截断（满足 (C)）在 $j\le10^6$ 内的前渐近放大，跳变位于 $j_k\approx\kappa/(4\epsilon_k^2)$；无穷族不满足 (C)」，不写「非 $\ell^2$」。
- **原目标是否结清.** 否。O3 记为 `partially_proved`；原 prolate 目标仍为 `partially_resolved`；正式 audit_twenty_seven 为 `OPEN`。
- **建议下一项研究任务及可直接发送的提示词.** 见[处置文件](../reviews/o3-cla-review-disposition.md) §5。

## 11. 独立复核及处置

完整独立对抗复核（第 1 位代理，专属只读工作区）：PASS；BLOCKER 0／MAJOR 0／MINOR 8（O3CR-01–O3CR-08）＋可选 2（O3CR-09、O3CR-10），均已处置；原报告 `route-c/reviews/route-c-o3-cla-adversarial-review.md`（sha256 3b9f4bf308421b3863ecd3a8c7c7ac1cd20b858a35622c4d333699a5feaa24a2，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-cla-review-disposition.md`。复核人逐步手推了承重数学链，未发现错误，确认「第二次平均不需要任何小除数下界」成立且没有循环依赖。处置不改任何已有结论与证明；新增的承重数学内容只有两处补述：一是定理 B‴(i) 补上「谱线有限且 $\eta=0$ 时可取 $\tau=0$」，这是注 4.1 的直接推论，其证明在 §5.5 写出；二是 §5.1 补述 $C_\pi$ 是 $a$ 本身的 Bohr 系数。路线表 audit_two 行另补一句不承重的说明（近 1 族内的和频与差频一样由 O3F 引理 1.3 控制）。其余改动是观察 8.1 及其读法（所算截断满足 (C)，现象读作穿越造成的前渐近放大）、§0 的量词、路线表的「域条件」列与 §10 模板项、输入表、提示词逐项回答（模 $\pi$ 的无穷 $\mathbb Q$-秩）、前提转述、注 6.3 的括注与证据标签。证据脚本只改打印标签，复核时的版本另存。

最终独立增量复核（第 2 位代理，专属只读快照）：PASS；BLOCKER 0／MAJOR 0／MINOR 3（O3CI-01–O3CI-03）＋可选 5（O3CI-04–O3CI-08）＋信息 1（O3CI-09），均已文字处置；原报告 `route-c/reviews/route-c-o3-cla-incremental-review.md`（sha256 f5b765ed6e7ede3af46a0e98c9288c2092c53a8a8e9c554d6757d3b6e4fca471，按字节保存）；逐条处置见处置文件 §4。复核人独立重推了处置新增的三处数学内容（定理 B‴(i) 的 $\tau=0$、$C_\pi$ 的 Bohr 系数表示、audit_two 行的和频括注），确认成立；也确认证据脚本只改了标签，复跑除计时外逐字节一致。正文据此只改两处：§1.4 O3U 行中 (12)(13) 的位置括注（O3CI-05），以及 Q-CONTROL 中 [X] 组的 $p\le1$ 限定（O3CI-06）。其余各条只涉及处置文件、台账与 README。复核人判断无需再做增量复核。
