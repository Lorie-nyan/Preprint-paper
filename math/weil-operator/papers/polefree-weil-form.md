# 去极点 Weil 二次型：三块分解、Perron–Frobenius 基态、分布实现与非 Dirichlet 性

> **本文件的地位**　这是去极点二次型这一组结果在本语料中的**合并稿**，也是它们**唯一的引用目标**。引用一律写「`route-a/papers/polefree-weil-form.md` ＋ 标签」（例如 `PF-GROUND`），不引节号，不引原件。现存配套原件位于 `history/audit_thirty-sources/originals/`；本次移除的两份 PDF 只从固定提交追溯，见[MIGRATION](../../SOURCES.md#origin)（旧入库与删除记录已归档）。原件与删除记录只作溯源。
>
> **来源与署名**　数学内容的主要来源是作者 Chen Guo 的手稿及配套文档：英文论文 *The pole-free Weil quadratic form: a simple even ground state*（原件 `history/audit_thirty-sources/originals/polefree-weil-ground-state.md`，作者 `.tex` 稿的机械转换），以及关于 `RH-1` 附录 A 同型结论的否定性报告（原件 `history/audit_thirty-sources/originals/appendix-a-dirichlet-obstruction-report.md`）。该文的附录 A（分布实现，本文 §8 的来源）不出自作者本人，是源包编者新增的（原件文件头的「编者增补」）。否定性报告未署作者，其文件头只说「按委托要求」它的内容不写入该文；本文据此推断它也出自编者。本语料自己的对应结果来自 `route-a/legacy/attempts/object/levy-dirichlet-form.md`（定理 1、定理 4）与 `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md`（定理 1、定理 2）。逐条出处、编号、假设差异与记号差异见附录 B；旧编号到标签的对照见附录 A。文献键一律用语料的键（`sources/audit_thirty/README.md`）：源包的 [CC21] 是语料的 `CC20`，源包的 [CC23] 是语料的 `CC21`。语料不设键的文献，本文的写法如下。经典文献写作者名，唯一的简写是沿用源包的 FOT11，指 Fukushima–Oshima–Takeda 的 *Dirichlet Forms and Symmetric Markov Processes* 第 2 版（2011）。`RH-1` 是源包对作者一份预印本的称呼，本文沿用这个名字。仓库曾收录一份 102 页的 `archive/papers/RH-1.pdf`，2026-10-25 按用户决定删除当前副本；该版本没有源包所称的附录 A 编号，旧转述与该版本的编号同一性尚未核实（见 `sources/audit_thirty/README.md` 的 `Guo26` 一条及[MIGRATION](../../SOURCES.md#origin)（旧入库与删除记录已归档））。
>
> **状态**　索引里有对应记录的陈述，状态以索引为准（§0.2 的末列）。没有对应记录的标签是本文的引理级陈述，证明在本文中写全；纯数值的结论标 `NUM`。
>
> **更正与澄清**　(1) 原件推论 A.7 调用的 `CvS25` 定理 6.1 以「本质自伴」为前提，而分布实现只给出 form core；本文改用 form 版的实零点定理 `RZ-C`（`PF-REALZEROS`）。(2) 语料有文件称 Perron–Frobenius 同时给出 $\mu_1^{+}$ 与 $\mu_1^{-}$ 的单重性；它只给出前者，对奇扇区的重数不作任何断言（`PF-NO-ODD`，审计 CV-6）。(3) 否定性报告 §5 第 1 步把阿基米德型写成 $\pi\int_0^\infty\cdots$，系数 $\pi$ 应为 $1$（`PF-REGULAR` 的证明，式 (7.6)）。另有数值上的一处：报告 §4 的截面谱底一列带有约 $10^{-3}$ 的求积误差，变号点 $\lambda^{\dagger}$ 因此偏大约 $10^{-4}$，改正值见 §7.4 与 §11。

---

## 0 读法

### 0.1 范围

本文只处理**去极点型** $QW_0$，即从半局部 Weil 二次型 $QW_\lambda$ 中**删去**秩二极点项 $\Pi$ 所得的型，不加任何标量移位。它关于全 Weil 型 $QW_\lambda$ **不作任何断言**，也不蕴含关于 RH 的任何结论：

- 全型 $QW_\lambda=QW_0+\Pi$ 的谱底偶单性就是 `CCM25-GAP1` `OPEN`。`PF-GROUND` 不是它的证明：$\Pi$ 是一个不定的秩二扰动（`PF-POLE`），加回它会改变基态问题本身，而不只是把基态的 Fourier 变换乘上一个非零因子。
- `PF-REALZEROS` 是关于去极点族的陈述。去极点族基态的 Fourier 变换不收敛到 $\Xi$（`PF-NONCONV`，`NUM`）；`CvS25-ZETA-WARN` `WARN` 的告诫对本文逐字适用。
- 删去极点项**不是**把 $QW_\lambda$ 限制到两个极点泛函的公共零化子上；两个算子问题不同。

### 0.2 标签表

标签是稳定名，只在本表定义一次。末列给出索引里对应的记录（有的话），状态以索引为准。

| 标签 | 陈述 | 节 | 索引记录 |
|---|---|---|---|
| `PF-LK` | 阿基米德符号的 Lévy–Khintchine 表示；跳跃密度完全单调 | §2.1 | `A-LEVY-DIRICHLET` `THM`（阿基米德部分） |
| `PF-POLE` | 极点项是秩恰为二的有界自伴算子，一正一负，$V_n$ 坐标下的闭式 | §2.2 | `CCM25-L4.1` `THM`、`A-BLIND-HYPERPLANE` `THM` |
| `PF-PRIME` | 素数幂算子有界、自伴、保序正，范数界 $c_{p,\lambda}$ | §2.3 | — |
| `PF-DECOMP` | 三块分解 $QW_\lambda=\mathfrak a_\infty+c_\infty-\mathsf B_\lambda+\Pi=\mathcal E_\lambda-C_\lambda+\Pi$ | §2.4 | `A-LEVY-DIRICHLET` `THM` |
| `PF-REALIZE` | $QW_0$、$QW_\lambda$ 闭、下有界，型定义域相同，$E_\infty$ 为 form core，紧预解 | §3 | — |
| `PF-KILLED` | 被杀灭的阿基米德型 $\mathfrak a_\infty$ 是对称 Dirichlet 型，有跳跃表示 | §4 | — |
| `PF-SHIFTED` | 移位后的型 $\mathcal E_\lambda=QW_0+C_\lambda$ 是对称 Dirichlet 型 | §4 | — |
| `PF-IRRED` | $\mathfrak a_\infty$ 与 $\mathcal E_\lambda$ 不可约 | §4 | — |
| `PF-IMPROVE` | 两个 Dirichlet 半群正性改进；$e^{-tA^\circ_\lambda}$ 正性改进 | §4 | — |
| `PF-DYSON` | 素数扰动下的比较不等式 $e^{-tA^\circ_\lambda}f\ge e^{-tA_{\infty,\lambda}}f$ | §5 | — |
| `PF-REFLECT` | 反射 $J$ 与 $A^\circ_\lambda$、$A_\lambda$ 对易 | §6 | — |
| `PF-GROUND` | **主定理**：对一切 $\lambda>1$，$A^\circ_\lambda$ 的谱底是单重孤立特征值，基态实、a.e. 严格正、偶 | §6 | `A-PF-WEAK-VARIANT` `THM` |
| `PF-SECTOR` | 推论：$\mu_1^{+}=\min\operatorname{Sp}A^\circ_\lambda<\mu_1^{-}$；$\langle P,\xi^\circ_\lambda\rangle>0$ | §6 | — |
| `PF-NO-ODD` | 注：本文对奇扇区的重数不作断言 | §6 | — |
| `PF-NONDIR` | 否定性定理：$\lambda>\lambda^{*}$ 时 $QW_0$ 不是非负型，故不是 Dirichlet 型 | §7 | — |
| `PF-BOUNDS` | 谱底的两侧界 $-C_\lambda\le\epsilon^\circ_\lambda\le A(L)+c_\infty$；$\epsilon^\circ_\lambda$ 关于 $\lambda$ 单调不增 | §7 | — |
| `PF-KILLING` | 注：Beurling–Deny killing 测度给出的第二重障碍（结构性解释） | §7 | — |
| `PF-REGULAR` | $\mathcal E_\lambda$ 是正则 Dirichlet 型，核为 $E_\infty+\mathcal A_{\mathbb C}$ | §7 | — |
| `PF-CORE-INHERIT` | $QW_0$ 与 $\mathcal E_\lambda$ 型定义域、型核相同；三角多项式单独不一致稠 | §7 | — |
| `PF-DIST` | 分布实现：实分布 $\mathcal D_\lambda$ 使 $QW_0$ 成为 `CvS25` 式 (6) 的型 | §8 | — |
| `PF-DIST-TRANSPORT` | 引理：$QW_0$ 在非中心化模型中的三项表示 | §8 | — |
| `PF-DIST-KERNEL` | 引理：核 $q(f,g)$ 的平移表示与 Fourier 表示 | §8 | — |
| `PF-DIST-ORDER` | 引理：$\mathcal D_\lambda$ 是阶不超过一的实分布 | §8 | — |
| `PF-DIST-EXPLICIT` | 注：$\mathcal D_\lambda$ 是窗口化、不含极点项的 Weil 分布 | §8 | — |
| `PF-DIST-SHIFT` | 注：分布实现对标量移位不敏感 | §8 | — |
| `PF-REALZEROS` | 推论：去极点基态的 Fourier 变换是整函数，零点全实 | §8 | `A-PF-REALZEROS` `THM` |
| `PF-LOGLAP` | $A^\circ_\lambda=\mathcal L_a+R^\infty_\lambda-\mathsf B_\lambda$，型定义域相同，两扰动的范数界 | §9 | `A-LOGLAP-IDENTIFICATION` `THM` |
| `PF-LOGLAP-SCALING` | $\mathcal L_a=U_a(\mathcal L_1-\log a)U_a^{*}$ | §9 | `A-LOGLAP-SCALING` `THM`（只对应其中的恒等式） |
| `PF-NONCONV` | 去极点族基态的 Fourier 变换不收敛到 $\Xi$（源文的数值结论） | §10 | — |
| `PF-SCOPE` | 注：本文结果的辖域 | §10 | — |

### 0.3 记号

本文服从 `route-a/overview.md` §A.8 的记号契约；契约没有规定的符号在下表中定义。末两列是原件与语料其它文件里的写法，读原件时按此换算。

| 本文 | 含义 | 语料其它处 | 原件（去极点论文、否定性报告、记号约定） |
|---|---|---|---|
| $\lambda>1$，$a=\log\lambda$，$L=2a$ | 窗口参数 | 同（§A.8） | $L=2\log\lambda$，$\ell=\log\lambda$ |
| $I=[-a,a]$，$\mathcal H=L^{2}(I,dx)$ | 中心化加性模型 | 同（§A.8）；对数 Laplace 文件写 $I_a=(-a,a)$ | $I_L=[-L/2,L/2]$ |
| $\widehat v(t)=\int\tilde v(x)e^{-itx}dx$ | 非酉 Fourier 变换，Plancherel 测度 $\frac{dt}{2\pi}$ | §A.1.2 与尝试文件用酉约定 $F=(2\pi)^{-1/2}\widehat v$ | 源文的 $\mathcal Fh$ |
| $V_n=(-1)^{n}L^{-1/2}e^{2\pi inx/L}$ | 标准正交基 | 同（§A.1.3） | 源文 $V_n=\kappa_\lambda U_n$（乘性模型中的同一组向量） |
| $E_N$，$E_\infty=\bigcup_NE_N$ | 截断空间，三角多项式 | $E_N$ 同（§A.8） | 源文与记号约定写 $\mathcal E_{\lambda,N}$、$\mathcal E_\lambda$ |
| $\mathcal E_\lambda$ | 带素数原子的 Lévy 型（Dirichlet 型） | 同（§A.1.1） | 否定性报告写 $\mathfrak e_\lambda$；`RH-1` 写 $\mathcal E_\lambda$ |
| $\mathfrak a_\infty$，$H_\infty$ | 被杀灭的阿基米德 Dirichlet 型及其算子 | — | $\mathfrak a_{\infty,L}$，$H_{\infty,L}$ |
| $\nu_\infty$，$\nu_\lambda$ | 阿基米德跳跃密度；带原子的 Lévy 测度 | §A.1.1 把 $\nu_\lambda$ 写作 $\mu_\lambda(d\tau)$，把密度写作 $w(\tau)$ | $\nu_\infty$；否定性报告 $\nu_\lambda$ |
| $\Theta_{\rm arch}=2\theta'$ | 阿基米德符号 | 同（§A.1.2） | $2\theta'(t)$ |
| $c_\infty=\psi(\frac14)-\log\pi<0$ | $\Theta_{\rm arch}(0)$ | §A.1.1 不单独命名 | 同号；⚠️ `RH-1` 与完备化 $\zeta$ 一文取**相反**符号 $\log\pi-\psi(\frac14)>0$ |
| $c_n=\Lambda(n)/\sqrt n$，$c_{p,\lambda}=2\sum_{1<n\le\lambda^{2}}c_n$ | 素数权与其总和 | $c_n$ 同 | 同 |
| $C_\lambda=-c_\infty+c_{p,\lambda}$ | 移位常数 | 同（§A.1.1） | 否定性报告 $c_{D,\lambda}$ |
| $\mathsf T_s$，$\mathsf B_\lambda$ | 压缩平移；保序正的素数幂算子 | — | 源文 $\mathsf T_a$，$\mathsf B_\lambda$（中心化模型），$B_\lambda=\mathcal U_\lambda^{-1}\mathsf B_\lambda\mathcal U_\lambda$ |
| $E_\pm$，$P$，$N_\flat$，$\Pi$ | 极点向量与秩二极点算子 | 同（§A.1.1），只是 §A.1.1 把 $N_\flat$ 写作 $N$ | 源文把极点算子记作 $P_\lambda$（与本文的向量 $P$ 同名），系数向量记作 $a,b$ |
| $QW_0$，$A^\circ_\lambda$ | 去极点型及其算子 | $QW_0$ 同（§A.8）；A.3 层的记录写 $A^\circ_\lambda$ | 源文 $QW^\circ_\lambda$，$A^\circ_\lambda$ |
| $A^{\circ,\pm}_\lambda$，$\mu_1^{\pm}$ | 去极点算子的宇称块及其谱底 | A.3 层的记录同；⚠️ §A.8 的 $\mu_1,\mu_2$ 指**全** Weil 算子的全谱，本文不用不带上标的 $\mu_k$ | — |
| $\epsilon^\circ_\lambda$，$\xi^\circ_\lambda$ | $A^\circ_\lambda$ 的谱底与正规化正基态 | `A-PF-WEAK-VARIANT` 写 $\mu_0$、$\psi_0$ | 同 |
| $\mathcal L_a$，$R^\infty_\lambda$ | 区间上的对数 Laplace 算子；阿基米德余项 | 对数 Laplace 文件的 $B_\lambda$ 等于本文的 $R^\infty_\lambda-\mathsf B_\lambda$ | — |

> ⚠️ **$B_\lambda$ 一名三义**（审计 CV-14c）：源文 $A^\circ_\lambda=A_{\infty,\lambda}-B_\lambda$，其 $B_\lambda$ 只含素数幂，保序正；`A-LOGLAP-IDENTIFICATION` 写 $A^\circ_\lambda=\mathcal L_a+B_\lambda$，其 $B_\lambda$ 含阿基米德余项，素数以负号进入；完备化 $\zeta$ 一文与 `RH-1` 的 $B_\lambda$ 指极点（边界）项。本文不使用不加修饰的 $B_\lambda$。
>
> ⚠️ **$\mathcal E_\lambda$ 一名两义**（审计 CV-25）：源文与记号约定用它记三角多项式空间，本文与 §A.1.1 用它记 Dirichlet 型。

### 0.4 文献输入

| 输入 | 用于 | 来源与状态 |
|---|---|---|
| $QW_\lambda$ 的显式表达 (1.1) | 全文 | `CC21-P2.1` `THM`（＝`CCM25` 式 (3.19)–(3.20)）。`CC21` 的输入已按 v1 直读核验（`UNVER-LIT-CC21-ARCHIVE` `CLOSED`） |
| $E_\infty$ 是 $QW_\lambda$ 的 form core | `PF-REALIZE` | `CCM25-P3.3` `THM`（`CCM25` 命题 3.3、3.4）；完整写出的证明另见 `CC21` 引理 2.2 |
| $A_\lambda$ 预解紧 | `PF-REALIZE` 的另一证法 | `CCM25-T3.6` `THM` |
| Beurling–Deny 判据；Perron–Frobenius–Faris 定理（Reed–Simon IV 定理 XIII.44；Faris 1972）；Simon 1973 的遍历半群定理；有界扰动的 Dyson–Phillips 展开（Kato 第 IX 章 §2）；Kato 第 VI 章的第一表示定理 | §4–§6 | 经典。本语料用到的那一类型的 Perron–Frobenius 结论已在语料内证明（`A-PF-FARIS-IN-CORPUS` `THM`；`UNVER-LIT-PERRON-FROBENIUS` `CLOSED`）。⚠️ 源文把「Markov 型 ⟺ 半群次 Markov」引作 FOT11 定理 1.3.1，语料把 Beurling–Deny 判据引作定理 1.4.1；FOT11 原件不在所持文献中，这些编号未能核对，只作查找线索（`sources/audit_thirty/literature-ledger/loglap.jsonl#FOT11-NUMBERING`） |
| Chen–Weth 在 $d=1$ 的型恒等式 | 只用于把 §9 的 $\mathcal L_a$ 与文献中的对数 Laplace 算子等同 | `UNVER-LIT-CHENWETH-FORM` `CLOSED`（Chen–Weth 已直读核验）。本文直接用 Fourier 型定义 $\mathcal L_a$，§9 的结论不依赖它 |
| form 版实零点定理 | `PF-REALZEROS` | `route-a/papers/real-zeros-simplicity.md` 的 `RZ-C` |

---

## 1 设定

### 1.1 模型与传输

固定 $\lambda>1$，$a=\log\lambda$，$L=2a$，$I=[-a,a]$，$\mathcal H=L^{2}(I,dx)$；内积对第一变元共轭线性。$v\in\mathcal H$ 的零延拓记作 $\tilde v$。

- **乘性模型** $\mathcal H_\lambda:=L^{2}([\lambda^{-1},\lambda],d^{*}u)$，$d^{*}u=du/u$。酉算子 $(\mathcal U_\lambda f)(x):=f(e^{x})$ 把它映到 $\mathcal H$；反演 $u\mapsto u^{-1}$ 对应反射 $(Jv)(x):=v(-x)$。
- **非中心化模型** $L^{2}([0,L],dy)$。酉算子 $(\sigma h)(x):=h(x+a)$ 把它映到 $\mathcal H$；与乘性模型经 $(\kappa_\lambda h)(u):=h(\log(\lambda u))$ 相连，$\mathcal U_\lambda=\sigma\kappa_\lambda^{-1}$。
- **Fourier 变换** $\widehat v(t):=\int_{\mathbb R}\tilde v(x)e^{-itx}\,dx$，Plancherel 为 $\lVert v\rVert^{2}=\int_{\mathbb R}\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}$。若 $v=\mathcal U_\lambda f$，则 $\widehat v(t)=\int f(u)u^{-it}\,d^{*}u$，即乘性 Fourier 变换。对 $h\in L^{2}([0,L])$，$\widehat{\sigma h}(t)=e^{ita}\widehat{\tilde h}(t)$。
- **基与截断** $V_n(x):=(-1)^{n}L^{-1/2}e^{2\pi inx/L}$（$n\in\mathbb Z$）是 $\mathcal H$ 的标准正交基；$E_N:=\operatorname{span}\{V_n:\lvert n\rvert\le N\}$，$E_\infty:=\bigcup_NE_N$。在非中心化模型中 $V_n=\sigma U_n$，$U_n(y):=L^{-1/2}e^{2\pi iny/L}$；$V_n(\pm a)=L^{-1/2}$ 对一切 $n$ 成立。$JV_n=V_{-n}$。
- **宇称** $\mathcal H^{\pm}:=\{v\in\mathcal H:Jv=\pm v\}$。

### 1.2 三块与二次型

记 $\psi=\Gamma'/\Gamma$，$\theta$ 为 Riemann–Siegel 相位，
$$\Theta_{\rm arch}(t):=2\theta'(t)=\operatorname{Re}\psi\!\left(\tfrac14+\tfrac{it}{2}\right)-\log\pi,\qquad c_\infty:=\Theta_{\rm arch}(0)=\psi(\tfrac14)-\log\pi=-\log8\pi-\gamma-\tfrac\pi2=-5.3721834192\ldots$$
（$\gamma$ 为 Euler 常数）。$c_n:=\Lambda(n)/\sqrt n$，$c_{p,\lambda}:=2\sum_{1<n\le\lambda^{2}}c_n$，$C_\lambda:=-c_\infty+c_{p,\lambda}$。

- **压缩平移** 对 $\lvert s\rvert\le L$，$(\mathsf T_sv)(x):=\mathbf 1_I(x)\,\tilde v(x-s)$。**素数幂算子** $\mathsf B_\lambda:=\sum_{1<n\le\lambda^{2}}c_n\bigl(\mathsf T_{\log n}+\mathsf T_{-\log n}\bigr)$，有限和。
- **极点向量** $E_\pm(x):=e^{\pm x/2}$，$P:=E_++E_-=2\cosh\frac x2$（偶），$N_\flat:=E_+-E_-=2\sinh\frac x2$（奇）。**极点算子**
$$\Pi:=\lvert E_+\rangle\langle E_-\rvert+\lvert E_-\rangle\langle E_+\rvert=\tfrac12\lvert P\rangle\langle P\rvert-\tfrac12\lvert N_\flat\rangle\langle N_\flat\rvert .\tag{1.1}$$

**定义（半局部 Weil 二次型与去极点型）.** 对 $v\in\mathcal H$ 置
$$QW_\lambda[v]:=\int_{\mathbb R}\Theta_{\rm arch}(t)\,\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}+\langle v,\Pi v\rangle-\langle v,\mathsf B_\lambda v\rangle\ \in(-\infty,+\infty],\qquad QW_0:=QW_\lambda-\langle\cdot,\Pi\,\cdot\rangle .\tag{1.2}$$

(1.2) 是 `CC21-P2.1` 的公式（即 `CCM25` 式 (3.19)–(3.20)）传输到 $\mathcal H$ 之后的样子：阿基米德项是乘子 $2\theta'(t)$；极点项 $\widehat F(\frac i2)+\widehat F(-\frac i2)$（$F=f^{*}*f$ 为乘性卷积）等于 $\langle v,\Pi v\rangle$（`PF-POLE` (1)）；素数项 $-\sum_n\Lambda(n)\langle f,T(n)f\rangle$ 等于 $-\langle v,\mathsf B_\lambda v\rangle$（`PF-PRIME` (3)）。第一项可以取 $+\infty$；因 $\Theta_{\rm arch}\ge c_\infty$（`PF-LK`），它不小于 $c_\infty\lVert v\rVert^{2}$；后两项是有界型。相应的自伴算子记作 $A_\lambda$（对 $QW_\lambda$）与 $A^\circ_\lambda$（对 $QW_0$），其存在性见 `PF-REALIZE`。宇称块 $A^{\circ,\pm}_\lambda:=A^\circ_\lambda\vert_{\mathcal H^{\pm}}$，$\mu_1^{\pm}:=\min\operatorname{Sp}A^{\circ,\pm}_\lambda$，$\epsilon^\circ_\lambda:=\min\operatorname{Sp}A^\circ_\lambda$。

---

## 2 三块分解

### 2.1 阿基米德符号

**命题 `PF-LK`（Lévy–Khintchine 表示）.** 令
$$\nu_\infty(r):=\frac{e^{-\lvert r\rvert/2}}{1-e^{-2\lvert r\rvert}}=\frac{e^{\lvert r\rvert/2}}{2\lvert\sinh r\rvert}=\sum_{k\ge0}e^{-s_k\lvert r\rvert},\qquad s_k:=2k+\tfrac12\qquad(r\ne0).\tag{2.1}$$
则对一切 $t\in\mathbb R$，下列积分绝对收敛，且
$$\Theta_{\rm arch}(t)=c_\infty+m_\infty(t),\qquad m_\infty(t):=\int_{\mathbb R}(1-\cos tr)\,\nu_\infty(r)\,dr=\sum_{k\ge0}\frac{2t^{2}}{s_k(s_k^{2}+t^{2})}.\tag{2.2}$$
此外：

1. $\nu_\infty$ 偶、处处严格正，在 $(0,\infty)$ 上完全单调；$\nu_\infty(r)\sim\frac1{2\lvert r\rvert}$（$r\to0$），$\nu_\infty(r)=O(e^{-\lvert r\rvert/2})$（$\lvert r\rvert\to\infty$），$\int_{\mathbb R}(1\wedge r^{2})\,\nu_\infty(r)\,dr<\infty$。
2. $m_\infty$ 连续、偶、非负，$m_\infty(0)=0$，关于 $\lvert t\rvert$ 严格递增，且 $m_\infty(t)=\log\lvert t\rvert+O(1)$（$\lvert t\rvert\to\infty$）。
3. $\Theta_{\rm arch}(t)=\log\frac{\lvert t\rvert}{2\pi}+O(\lvert t\rvert^{-1})$；$\Theta_{\rm arch}<0$ 于 $\lvert t\rvert\le1$；$\Theta_{\rm arch}$ 的正零点是 $t=6.289835988836903\ldots$（数值）。

*证明.* 由 $\theta(t)=-\frac t2\log\pi+\operatorname{Im}\log\Gamma(\frac14+\frac{it}2)$ 与 $\frac{d}{dt}\log\Gamma(\frac14+\frac{it}2)=\frac i2\psi(\frac14+\frac{it}2)$ 得 $2\theta'(t)=-\log\pi+\operatorname{Re}\psi(\frac14+\frac{it}2)$。对 $\alpha>0$、$\beta\in\mathbb R$，digamma 函数的级数给出
$$\operatorname{Re}\psi(\alpha+i\beta)-\psi(\alpha)=\sum_{n\ge0}\Bigl(\frac1{n+\alpha}-\frac{n+\alpha}{(n+\alpha)^{2}+\beta^{2}}\Bigr)=\sum_{n\ge0}\int_0^\infty e^{-(n+\alpha)y}\bigl(1-\cos\beta y\bigr)\,dy .$$
各项非负，Tonelli 定理与 $\sum_{n\ge0}e^{-ny}=(1-e^{-y})^{-1}$ 给出 $\int_0^\infty\frac{e^{-\alpha y}(1-\cos\beta y)}{1-e^{-y}}\,dy$。取 $\alpha=\frac14$、$\beta=\frac t2$ 并代换 $y=2x$，得 $2\int_0^\infty\frac{e^{-x/2}(1-\cos tx)}{1-e^{-2x}}\,dx$；由被积函数的偶性，这就是 (2.2) 的积分形式。级数形式来自 (2.1) 与 $\int_{\mathbb R}(1-\cos tr)e^{-s\lvert r\rvert}\,dr=\frac{2t^{2}}{s(s^{2}+t^{2})}$，其每一项关于 $\lvert t\rvert$ 严格递增。第 1 条的渐近由 $e^{-r/2}=1+O(r)$、$1-e^{-2r}=2r+O(r^{2})$ 与 $\nu_\infty(r)\le(1-e^{-2})^{-1}e^{-r/2}$（$r\ge1$）得到；完全单调性来自 (2.1) 是指数函数的正组合。$m_\infty$ 的连续性由控制收敛：对 $\lvert t\rvert\le T$ 有 $1-\cos tr\le C_T(1\wedge r^{2})$。第 3 条：$\psi(z)=\log z+O(\lvert z\rvert^{-1})$（$\operatorname{Re}z\ge\frac14$，$\lvert z\rvert\to\infty$），取 $z=\frac14+\frac{it}2$ 得 $\operatorname{Re}\psi(z)=\log\frac{\lvert t\rvert}2+O(\lvert t\rvert^{-1})$，由此也得第 2 条的渐近；$\Theta_{\rm arch}$ 关于 $\lvert t\rvert$ 递增且 $\Theta_{\rm arch}(1)=-2.0251\ldots<0$。$\square$

> §A.1.2 把 (2.2) 写成 $\Theta_{\rm arch}(t)=\psi(\tfrac14)-\log\pi+2\sum_{k\ge0}\frac{t^{2}}{b_k(b_k^{2}+t^{2})}$，$b_k=s_k$。`route-a/legacy/attempts/object/levy-dirichlet-form.md` 推论 1.1 由完全单调性把阿基米德部分读成从属于 Brown 运动的对称 Lévy 过程。

### 2.2 极点项

**命题 `PF-POLE`（秩二极点项）.**

1. 对 $f,g\in\mathcal H_\lambda$，令 $F:=f^{*}*g$（乘性卷积，$f^{*}(u)=\overline{f(u^{-1})}$），$v=\mathcal U_\lambda f$，$w=\mathcal U_\lambda g$，则 $\widehat F(\tfrac i2)+\widehat F(-\tfrac i2)=\langle v,\Pi w\rangle$。
2. $\Pi$ 是有界自伴算子，秩恰为二，值域为 $\operatorname{span}\{P,N_\flat\}$；$P\perp N_\flat$，$\Pi P=\frac12\lVert P\rVert^{2}P$，$\Pi N_\flat=-\frac12\lVert N_\flat\rVert^{2}N_\flat$，其中 $\lVert P\rVert^{2}=4(a+\sinh a)$，$\lVert N_\flat\rVert^{2}=4(\sinh a-a)$。故 $\lVert\Pi\rVert=2(a+\sinh a)$；$\Pi$ 在偶扇区是正的秩一项，在奇扇区是负的秩一项。
3. 在基 $V_n$ 下
$$\langle V_n,\Pi V_m\rangle=\frac{32L\sinh^{2}(L/4)\,(L^{2}-16\pi^{2}mn)}{(L^{2}+16\pi^{2}m^{2})(L^{2}+16\pi^{2}n^{2})}.\tag{2.3}$$

*证明.* (1) 乘性 Fourier 变换把乘性卷积变成乘积，且 $\widehat{f^{*}}(z)=\overline{\widehat f(\bar z)}$，故 $\widehat F(z)=\overline{\widehat f(\bar z)}\,\widehat g(z)$。在加性变量里 $\widehat g(\pm\frac i2)=\int\tilde w(x)e^{\pm x/2}dx=\langle E_\pm,w\rangle$，而 $\overline{\widehat f(\mp\frac i2)}=\langle v,E_\mp\rangle$。于是 $\widehat F(\frac i2)+\widehat F(-\frac i2)=\langle v,E_-\rangle\langle E_+,w\rangle+\langle v,E_+\rangle\langle E_-,w\rangle=\langle v,\Pi w\rangle$。
(2) $E_\pm\in\mathcal H$ 线性无关，(1.1) 的两种写法展开后相同。$P$ 偶、$N_\flat$ 奇，故正交；两个范数由 $4\cosh^{2}\frac x2=2(1+\cosh x)$ 与 $4\sinh^{2}\frac x2=2(\cosh x-1)$ 在 $I$ 上积分得到。
(3) 记 $\omega_m:=2\pi m/L$。因 $e^{\pm i\omega_ma}=(-1)^{m}$，直接积分得
$$\langle E_+,V_m\rangle=L^{-1/2}\,\frac{4\sinh(a/2)}{1+2i\omega_m},\qquad \langle E_-,V_m\rangle=L^{-1/2}\,\frac{4\sinh(a/2)}{1-2i\omega_m}.$$
代入 $\langle V_n,\Pi V_m\rangle=\overline{\langle E_+,V_n\rangle}\langle E_-,V_m\rangle+\overline{\langle E_-,V_n\rangle}\langle E_+,V_m\rangle$，通分，并用 $a/2=L/4$，即得 (2.3)。$\square$

> 源文命题 3.1 以系数向量 $a,b$ 写出同一分解（源文式 (16)–(17)），并以卷积计算独立重得 `CCM25` 引理 4.1 的矩阵（`CCM25-L4.1` `THM`）。$\Pi$ 的双曲性与两条迷向方向 $E_\pm$ 记录在 `A-BLIND-HYPERPLANE` `THM`；「每个宇称上秩一」是 `CC21-L2.7` `THM`。

### 2.3 素数幂项

**命题 `PF-PRIME`（素数幂算子）.**

1. 对 $\lvert s\rvert\le L$，$\mathsf T_s$ 是保正的压缩，$\mathsf T_s^{*}=\mathsf T_{-s}$，$J\mathsf T_sJ=\mathsf T_{-s}$；$\mathsf T_{\pm L}=0$。
2. $\mathsf B_\lambda$ 有界、自伴、保序正，$J\mathsf B_\lambda=\mathsf B_\lambda J$，$\lVert\mathsf B_\lambda\rVert\le c_{p,\lambda}$。这里「保序正」指 $v\ge0\Rightarrow\mathsf B_\lambda v\ge0$ a.e.；它**不**断言 $\langle v,\mathsf B_\lambda v\rangle\ge0$ 对变号的 $v$ 成立。
3. 设 $T(n)$ 为 `CCM25` 式 (3.20) 中的有界自伴算子，$\langle f,T(n)g\rangle=n^{-1/2}\bigl((f^{*}*g)(n)+(f^{*}*g)(n^{-1})\bigr)$。则 $\mathcal U_\lambda T(n)\mathcal U_\lambda^{-1}=n^{-1/2}(\mathsf T_{\log n}+\mathsf T_{-\log n})$，从而 $\sum_{1<n\le\lambda^{2}}\Lambda(n)\,\mathcal U_\lambda T(n)\mathcal U_\lambda^{-1}=\mathsf B_\lambda$。
4. 对 $v\in\mathcal H$，$\langle v,(\mathsf T_s+\mathsf T_{-s})v\rangle=\int_{\mathbb R}2\cos(ts)\,\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}$；故 $\langle v,\mathsf B_\lambda v\rangle=\int_{\mathbb R}\Bigl(2\sum_nc_n\cos(t\log n)\Bigr)\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}$。

*证明.* (1) 平移在 $L^{2}(\mathbb R)$ 上是酉的，限制到 $I$ 是压缩；保正显然。$\langle v,\mathsf T_sw\rangle=\int_I\overline{v(x)}\,\tilde w(x-s)\,dx=\int_I\overline{\tilde v(y+s)}\,w(y)\,dy=\langle\mathsf T_{-s}v,w\rangle$。$(J\mathsf T_sJv)(x)=(\mathsf T_sJv)(-x)=\widetilde{Jv}(-x-s)=\tilde v(x+s)=(\mathsf T_{-s}v)(x)$。$\lvert s\rvert=L$ 时 $I$ 与 $I+s$ 只交于一点。
(2) 由 (1)，系数 $c_n\ge0$，和有限；$\lVert\mathsf B_\lambda\rVert\le\sum_nc_n\bigl(\lVert\mathsf T_{\log n}\rVert+\lVert\mathsf T_{-\log n}\rVert\bigr)\le c_{p,\lambda}$。
(3) 取 $v=\mathcal U_\lambda f$、$w=\mathcal U_\lambda g$、$s=\log n$。对数把乘性卷积变成加性卷积：$(f^{*}*g)(n)=\int_{\mathbb R}\overline{\tilde v(-r)}\,\tilde w(s-r)\,dr=\int_{\mathbb R}\overline{\tilde v(x)}\,\tilde w(x+s)\,dx=\langle v,\mathsf T_{-s}w\rangle$；同理 $(f^{*}*g)(n^{-1})=\langle v,\mathsf T_sw\rangle$。零延拓使两式没有边界项。点值对一切 $L^{2}$ 向量有意义：$\lvert(\tilde v^{*}*\tilde w)(s)\rvert\le\lVert v\rVert\,\lVert w\rVert$，且平移强连续，故 $\tilde v^{*}*\tilde w$ 有连续代表元。
(4) 零延拓使压缩自动发生：$\langle v,\mathsf T_sv\rangle=\langle\tilde v,\tilde v(\cdot-s)\rangle_{L^{2}(\mathbb R)}=\int e^{-its}\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}$，再与 $-s$ 处的值相加。$\square$

### 2.4 三块分解

**定理 `PF-DECOMP`（三块分解）.** 令
$$\mathcal D_\infty:=\Bigl\{v\in\mathcal H:\int_{\mathbb R}m_\infty(t)\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}<\infty\Bigr\},\qquad \mathfrak a_\infty(v,w):=\int_{\mathbb R}m_\infty(t)\,\overline{\widehat v(t)}\,\widehat w(t)\,\frac{dt}{2\pi}.\tag{2.4}$$

1. $QW_\lambda[v]<\infty\iff QW_0[v]<\infty\iff v\in\mathcal D_\infty$，且在 $\mathcal D_\infty$ 上
$$QW_0=\mathfrak a_\infty+c_\infty-\mathsf B_\lambda,\qquad QW_\lambda=\mathfrak a_\infty+c_\infty-\mathsf B_\lambda+\Pi .\tag{2.5}$$
2. （跳跃表示）对 $v\in\mathcal H$，在 $[0,+\infty]$ 中 $\mathfrak a_\infty[v]=\frac12\int_{\mathbb R}\int_{\mathbb R}\lvert\tilde v(x+r)-\tilde v(x)\rvert^{2}\,dx\,\nu_\infty(r)\,dr$。
3. 令 $\nu_\lambda(dr):=\nu_\infty(r)\,dr+\sum_{1<n\le\lambda^{2}}c_n\,(\delta_{\log n}+\delta_{-\log n})$ 与
$$\mathcal E_\lambda[v]:=\frac12\int_{\mathbb R}\int_{\mathbb R}\lvert\tilde v(x+r)-\tilde v(x)\rvert^{2}\,dx\;\nu_\lambda(dr)\ \in[0,+\infty].\tag{2.6}$$
则 $\mathcal E_\lambda[v]<\infty\iff v\in\mathcal D_\infty$，在 $\mathcal D_\infty$ 上 $\mathcal E_\lambda=\mathfrak a_\infty+c_{p,\lambda}-\mathsf B_\lambda$，从而
$$QW_0=\mathcal E_\lambda-C_\lambda,\qquad QW_\lambda=\mathcal E_\lambda-C_\lambda+\Pi .\tag{2.7}$$
4. （Fourier 形式）在 $\mathcal D_\infty$ 上 $\mathcal E_\lambda[v]=\int\Psi_\lambda\lvert\widehat v\rvert^{2}\frac{dt}{2\pi}$，$QW_0[v]=\int\Theta_\lambda\lvert\widehat v\rvert^{2}\frac{dt}{2\pi}$，其中
$$\Psi_\lambda(t):=\int(1-\cos tr)\,\nu_\lambda(dr)=m_\infty(t)+2\!\!\sum_{1<n\le\lambda^{2}}\!\!c_n\bigl(1-\cos(t\log n)\bigr),\qquad \Theta_\lambda:=\Theta_{\rm arch}-2\!\!\sum_{1<n\le\lambda^{2}}\!\!c_n\cos(t\log n)=\Psi_\lambda-C_\lambda .$$

*证明.* (1) 由 (1.2) 与 `PF-LK`，阿基米德项等于 $\mathfrak a_\infty[v]+c_\infty\lVert v\rVert^{2}$（在 $(-\infty,+\infty]$ 中）；极点项与素数项是有界型（`PF-POLE`、`PF-PRIME`）。故有限性只由 $\mathfrak a_\infty[v]$ 决定，(2.5) 是 (1.2) 的逐项改写。
(2) 对固定的 $r$，$x\mapsto\tilde v(x+r)-\tilde v(x)$ 的 Fourier 变换是 $(e^{itr}-1)\widehat v(t)$，模平方为 $2(1-\cos tr)\lvert\widehat v(t)\rvert^{2}$，故
$$\int_{\mathbb R}(1-\cos tr)\,\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}=\frac12\int_{\mathbb R}\lvert\tilde v(x+r)-\tilde v(x)\rvert^{2}\,dx .\tag{2.8}$$
乘以 $\nu_\infty(r)$ 对 $r$ 积分，用 (2.2) 与 Tonelli 定理（被积函数非负）即得。
(3) 原子部分：由 (2.8)（取 $r=\pm\log n$）、平移不变性与 `PF-PRIME` (4)，
$$\tfrac12\sum_nc_n\Bigl(\lVert\tilde v(\cdot+\log n)-\tilde v\rVert^{2}+\lVert\tilde v(\cdot-\log n)-\tilde v\rVert^{2}\Bigr)=\sum_nc_n\Bigl(2\lVert v\rVert^{2}-\langle v,(\mathsf T_{\log n}+\mathsf T_{-\log n})v\rangle\Bigr)=c_{p,\lambda}\lVert v\rVert^{2}-\langle v,\mathsf B_\lambda v\rangle .$$
这是 $\mathcal H$ 上有界且非负的型。与 (2) 相加得 $\mathcal E_\lambda=\mathfrak a_\infty+c_{p,\lambda}-\mathsf B_\lambda$，有限性与 $\mathfrak a_\infty$ 相同；代入 (2.5) 并用 $C_\lambda=-c_\infty+c_{p,\lambda}$ 得 (2.7)。
(4) 由 (2)(3) 与 `PF-PRIME` (4)。$\square$

> 这就是 §A.1.1 的三块分解，即索引记录 `A-LEVY-DIRICHLET` `THM`（语料写 $C_\lambda=\log8\pi+\gamma+\frac\pi2+2\sum c_n$，与本文相同）。否定性报告把 (2.7) 的第一式写作 $QW^\circ_\lambda=\mathfrak e_\lambda-c_{D,\lambda}$（其引理 2.1）。`RH-1` 的 Dirichlet 型就是 $\mathcal E_\lambda$ 传输到乘性模型，只是其移位常数用符号相反的 $c_\infty$ 书写。

---

## 3 解析实现

**定理 `PF-REALIZE`（解析实现）.**

1. $(QW_0,\mathcal D_\infty)$ 与 $(QW_\lambda,\mathcal D_\infty)$ 是 $\mathcal H$ 上稠定、闭、下有界的二次型：$QW_0\ge-C_\lambda$，$QW_\lambda\ge-C_\lambda-\lVert\Pi\rVert$。它们与 $\mathfrak a_\infty$、$\mathcal E_\lambda$ 的型范数两两等价。
2. $E_\infty$ 是这四个型共同的 form core。
3. 相应的自伴算子满足
$$A^\circ_\lambda=H_\infty+c_\infty-\mathsf B_\lambda=\mathcal A_\lambda-C_\lambda,\qquad A_\lambda=A^\circ_\lambda+\Pi,\tag{3.1}$$
且 $A_\lambda$、$A^\circ_\lambda$、$H_\infty$、$\mathcal A_\lambda$ 的算子定义域相同。这里 $H_\infty\ge0$、$\mathcal A_\lambda\ge0$ 分别是 $\mathfrak a_\infty$、$\mathcal E_\lambda$ 的算子（`PF-KILLED`、`PF-SHIFTED`）；$A_{\infty,\lambda}:=H_\infty+c_\infty$ 是 (1.2) 阿基米德项的算子，其型是符号为 $\Theta_{\rm arch}$ 的 Fourier 乘子。
4. 这四个算子都有紧预解，谱离散。

*证明.* (1) $\mathfrak a_\infty$ 稠定、闭、非负（`PF-KILLED`）。由 (2.5) 与 (2.7)，$QW_0-\mathfrak a_\infty=c_\infty-\mathsf B_\lambda$、$\mathcal E_\lambda-\mathfrak a_\infty=c_{p,\lambda}-\mathsf B_\lambda$、$QW_\lambda-QW_0=\Pi$ 都是有界对称型。取 $\alpha$ 足够大，任两个平移后的型范数 $\mathfrak q[v]+\alpha\lVert v\rVert^{2}$ 之差被 $M\lVert v\rVert^{2}$ 控制，而每一个都不小于 $\lVert v\rVert^{2}$，故两两等价；$\mathfrak a_\infty$ 闭，于是四者都闭，定义域都是 $\mathcal D_\infty$。下界由 $\mathcal E_\lambda\ge0$ 与 $\lVert\Pi\rVert$ 得到。
(2) `CCM25-P3.3` `THM`：$E_\infty$ 是 $QW_\lambda$ 的 form core（`CCM25` 命题 3.4；完整写出的证明见 `CC21` 引理 2.2）。型范数等价，故它也是其余三者的 form core。
(3) 第一表示定理给出四个自伴算子。两个闭型相差一个有界对称型时，$g$ 属于一方的算子定义域，当且仅当 $f\mapsto\mathfrak q(f,g)$ 在型定义域上关于 $L^{2}$ 范数有界；这一条件对双方相同，算子相差对应的有界自伴算子（源文命题 3.1 末段的论证）。
(4) 设 $\lVert v_k\rVert^{2}+\mathfrak a_\infty[v_k]\le C$。由 `PF-LK` 第 2 条，$m_T:=\inf_{\lvert t\rvert>T}m_\infty(t)\to\infty$（$T\to\infty$），故 $\int_{\lvert t\rvert>T}\lvert\widehat{v_k}\rvert^{2}\frac{dt}{2\pi}\le C/m_T$ 对 $k$ 一致地小；又 $\tilde v_k$ 都支在 $I$ 上。由 Kolmogorov–Riesz 判据（空间与频率两侧一致紧），$\{v_k\}$ 在 $\mathcal H$ 中预紧。于是型定义域到 $\mathcal H$ 的嵌入是紧的，$H_\infty$ 预解紧；有界扰动保持紧预解（源文式 (25) 的 Neumann 级数分解），其余三者亦然。$\square$

> 源文命题 3.2 的紧预解另由 `CCM25-T3.6` `THM`（$A_\lambda$ 谱离散）经式 (25) 推出；两条路线一致。⚠️ 本文只断言 $E_\infty$ 是 **form core**。三角多项式是否构成**算子**核（即 $A^\circ_\lambda$ 在 $E_\infty$ 上本质自伴），本文不作断言；这正是 `PF-REALZEROS` 改用 form 版定理 `RZ-C` 的原因。

---

## 4 两个 Dirichlet 型

**命题 `PF-KILLED`（被杀灭的阿基米德 Dirichlet 型）.** $(\mathfrak a_\infty,\mathcal D_\infty)$ 稠定、闭、非负、对称，并有跳跃表示
$$\mathfrak a_\infty(v,w)=\frac12\int_{\mathbb R}\int_{\mathbb R}\overline{\bigl(\tilde v(x)-\tilde v(y)\bigr)}\,\bigl(\tilde w(x)-\tilde w(y)\bigr)\,\nu_\infty(x-y)\,dx\,dy ,\tag{4.1}$$
右端绝对收敛。其实部是 Markov 的，故 $\mathfrak a_\infty$ 是对称 Dirichlet 型；由 Beurling–Deny 判据，半群 $e^{-tH_\infty}$ 次 Markov，特别地保正。

*证明.* 稠定：由 (2.2) 与 $1-\cos r\le\min\{r^{2}/2,2\}$，$0\le m_\infty(t)\le\frac{t^{2}}2\int_{\lvert r\rvert\le1}r^{2}\nu_\infty(r)\,dr+2\int_{\lvert r\rvert>1}\nu_\infty(r)\,dr\le C(1+t^{2})$，故 $C_c^\infty(I^\circ)\subset\mathcal D_\infty$。闭：若 $(v_k)$ 关于 $\lVert v\rVert^{2}+\mathfrak a_\infty[v]$ 是 Cauchy 列，则 $v_k\to v$ 于 $\mathcal H$，$\widehat{v_k}\to\widehat v$ 于 $L^{2}(\frac{dt}{2\pi})$，且 $\sqrt{m_\infty}\,\widehat{v_k}$ 是 Cauchy 列；乘以可测函数 $\sqrt{m_\infty}$ 是闭算子，故其极限就是 $\sqrt{m_\infty}\,\widehat v$，于是 $v\in\mathcal D_\infty$ 且型范数收敛。非负、对称由 (2.4)。(4.1) 的对角形式是 `PF-DECOMP` (2)；对 $v,w\in\mathcal D_\infty$，关于测度 $\frac12\nu_\infty(x-y)\,dx\,dy$ 用 Cauchy–Schwarz，
$$\frac12\int\!\!\int\lvert\tilde v(x)-\tilde v(y)\rvert\,\lvert\tilde w(x)-\tilde w(y)\rvert\,\nu_\infty(x-y)\,dx\,dy\le\mathfrak a_\infty[v]^{1/2}\,\mathfrak a_\infty[w]^{1/2}<\infty ,$$
故可以在绝对收敛的二重积分下极化，得 (4.1)。Markov 性：设 $C:\mathbb R\to\mathbb R$ 满足 $C(0)=0$、$\lvert C(r)-C(s)\rvert\le\lvert r-s\rvert$。对实的 $v$，$\widetilde{C\circ v}=C\circ\tilde v$，逐点 $\lvert C(\tilde v(x))-C(\tilde v(y))\rvert\le\lvert\tilde v(x)-\tilde v(y)\rvert$，由对角形式得 $C\circ v\in\mathcal D_\infty$ 且 $\mathfrak a_\infty[C\circ v]\le\mathfrak a_\infty[v]$。$\square$

**命题 `PF-SHIFTED`（移位后的型）.** $(\mathcal E_\lambda,\mathcal D_\infty)$ 是稠定、闭、非负、对称的 Dirichlet 型，$0\le\mathcal E_\lambda[v]-\mathfrak a_\infty[v]\le2c_{p,\lambda}\lVert v\rVert^{2}$；其算子 $\mathcal A_\lambda=H_\infty+c_{p,\lambda}-\mathsf B_\lambda\ge0$，半群 $e^{-t\mathcal A_\lambda}$ 次 Markov。按 §A.1.1 的读法，$\mathcal A_\lambda$ 是在 $I$ 外被杀灭的对称 Lévy 过程的生成元：阿基米德部分的跳跃密度是 $\nu_\infty$，另加跳幅 $\pm\log n$、强度 $c_n$ 的复合 Poisson 跳跃。

*证明.* 由 `PF-DECOMP` (3)，$\mathcal E_\lambda-\mathfrak a_\infty=c_{p,\lambda}-\mathsf B_\lambda$，而 $\lvert\langle v,\mathsf B_\lambda v\rangle\rvert\le c_{p,\lambda}\lVert v\rVert^{2}$，故差值落在 $[0,2c_{p,\lambda}\lVert v\rVert^{2}]$ 内；型范数等价，$\mathfrak a_\infty$ 闭，故 $\mathcal E_\lambda$ 闭，定义域为 $\mathcal D_\infty$。非负、对称由 (2.6)。Markov 性与 `PF-KILLED` 相同：(2.6) 的被积函数非负，正规压缩逐点缩小差值，而 $\nu_\lambda\ge0$。$\square$

> 这是否定性报告的引理 2.2。$\mathcal A_\lambda$ 的概率读法是 `route-a/legacy/attempts/object/levy-dirichlet-form.md` 推论 1.1 的内容。

**命题 `PF-IRRED`（不可约）.** 设 $\mathfrak q$ 是 $\mathfrak a_\infty$ 或 $\mathcal E_\lambda$，$S_t$ 是相应的半群（$e^{-tH_\infty}$ 或 $e^{-t\mathcal A_\lambda}$）。若可测集 $B\subset I$ 使闭理想 $L^{2}(B)$ 在一切 $S_t$ 下不变，则 $\lvert B\rvert=0$ 或 $\lvert I\setminus B\rvert=0$。

*证明.* 反设 $0<\lvert B\rvert<\lvert I\rvert$。$S_t$ 自伴，故正交补 $L^{2}(I\setminus B)$ 也不变，两者约化 $S_t$、预解式与生成元 $G$（$G=H_\infty$ 或 $\mathcal A_\lambda$）。令 $u:=(G+1)^{-1}\mathbf 1_B$，$w:=(G+1)^{-1}\mathbf 1_{I\setminus B}$。由 $(G+1)^{-1}=\int_0^\infty e^{-s}S_s\,ds$ 与 $S_s$ 保正，$u,w\ge0$；约化性给出 $u$ 支在 $B$、$w$ 支在 $I\setminus B$（模零测集）；$G+1$ 单射，故 $u,w\ne0$。$Gw$ 支在 $I\setminus B$，第一表示定理给出
$$\mathfrak q(u,w)=\langle u,Gw\rangle=0 .\tag{4.2}$$
另一方面，支集不交时 (4.1) 与 (2.6) 的极化形式化为
$$\mathfrak q(u,w)=-\int_{\mathbb R}\int_{\mathbb R}u(x)\,\tilde w(x+r)\,dx\;\nu(dr)\ \le\ -\int_B\int_{I\setminus B}u(x)\,w(y)\,\nu_\infty(y-x)\,dy\,dx ,\tag{4.3}$$
其中 $\nu=\nu_\infty(r)\,dr$（对 $\mathfrak a_\infty$）或 $\nu=\nu_\lambda$（对 $\mathcal E_\lambda$，原子项非正，可以丢掉）；积分有限，因左端是有限的型值。右端严格为负：$u,w$ 非负非零，其正集有正测度，$B$ 与 $I\setminus B$ 不交，而 $\nu_\infty(y-x)>0$ 对 $x\ne y$ 处处成立。与 (4.2) 矛盾。$\square$

**推论 `PF-IMPROVE`（正性改进）.** 对 $\mathfrak q\in\{\mathfrak a_\infty,\mathcal E_\lambda\}$ 与一切 $t>0$，$S_t$ 正性改进：$0\le h\ne0\Rightarrow S_th>0$ a.e. 于 $I$。因此
$$e^{-tA_{\infty,\lambda}}=e^{-tc_\infty}e^{-tH_\infty},\qquad e^{-tA^\circ_\lambda}=e^{tC_\lambda}e^{-t\mathcal A_\lambda}\tag{4.4}$$
都正性改进（后者用 (3.1)）。

*证明.* 这是 Simon 遍历半群定理的特化，全部写出。$S_t$ 自伴、保正（`PF-KILLED`、`PF-SHIFTED`）、不可约（`PF-IRRED`）。

第一步（遍历性）：对非零的 $f,g\ge0$，存在 $s>0$ 使 $\langle f,S_sg\rangle>0$。否则令 $\mathcal J$ 为 $\{h:\lvert h\rvert\le\sum_jc_jS_{s_j}g,\ c_j\ge0,\ s_j>0\}$ 的 $L^{2}$ 闭包。对保正算子，$\operatorname{Re}(e^{i\vartheta}S_th)=S_t\operatorname{Re}(e^{i\vartheta}h)\le S_t\lvert h\rvert$，对可数稠密的一族 $\vartheta$ 取上确界得 $\lvert S_th\rvert\le S_t\lvert h\rvert$，故 $\mathcal J$ 是 $S_t$ 不变的闭理想。由强连续性 $g\in\mathcal J$，故 $\mathcal J\ne\{0\}$；由反设 $f\perp\mathcal J$，故 $\mathcal J\ne L^{2}(I)$。$L^{2}(I)$ 的闭理想形如 $L^{2}(B)$，与 `PF-IRRED` 矛盾。

第二步：固定 $t>0$ 与非零的 $f,g\ge0$。$z\mapsto\Phi(z):=\langle f,e^{-zG}g\rangle$ 在 $\operatorname{Re}z>0$ 上全纯，由第一步不恒为零，故零点孤立；$\Phi(s)\ge0$ 于 $s>0$，于是有 $s_n\downarrow0$ 使 $\Phi(s_n)>0$。取 $s_n<t$，令 $r:=(t-s_n)/2$，$h:=\min\{f,S_{s_n}g\}$，则 $h\ne0$。保正性给出 $S_rf\ge S_rh$、$S_rS_{s_n}g\ge S_rh$；$S_r$ 单射（谱乘子 $e^{-r\mu}$ 在 $[0,\infty)$ 上严格正），故 $S_rh\ne0$。于是 $\langle f,S_tg\rangle=\langle S_rf,S_rS_{s_n}g\rangle\ge\lVert S_rh\rVert^{2}>0$。若 $S_tg$ 在一个正测度集上为零，取 $f$ 为该集的指示函数即得矛盾，故 $S_tg>0$ a.e.。

(4.4) 中的标量因子为正，正性改进随之传递。$\square$

---

## 5 素数扰动下的比较

**命题 `PF-DYSON`（比较不等式）.** 对一切 $t>0$ 与 $0\le f\in\mathcal H$，$f\ne0$，
$$e^{-tA^\circ_\lambda}f\ \ge\ e^{-tA_{\infty,\lambda}}f\ >\ 0\qquad\text{a.e. 于 }I ;\tag{5.1}$$
第一个不等号是实 Banach 格中的序关系。

*证明.* 记 $T(t):=e^{-tA_{\infty,\lambda}}$，$\alpha:=\inf\operatorname{Sp}A_{\infty,\lambda}\ge c_\infty$，则 $\lVert T(s)\rVert\le e^{-\alpha s}$。令 $S_0(t):=T(t)$，$S_{j+1}(t):=\int_0^tT(t-s)\,\mathsf B_\lambda\,S_j(s)\,ds$（强算子拓扑下的积分，对每个向量是 Bochner 积分）。迭代得单纯形公式
$$S_j(t)=\int_{0<s_j<\cdots<s_1<t}T(t-s_1)\,\mathsf B_\lambda\,T(s_1-s_2)\,\mathsf B_\lambda\cdots\mathsf B_\lambda\,T(s_j)\,ds_j\cdots ds_1 ,$$
各 $T$ 因子的时间增量之和为 $t$，故 $\lVert S_j(t)\rVert\le e^{-\alpha t}(t\lVert\mathsf B_\lambda\rVert)^{j}/j!$，级数 $\sum_jS_j(t)$ 在算子范数下收敛（对紧区间中的 $t$ 一致）。有界扰动定理与其 Dyson–Phillips 展开（Kato 第 IX 章 §2）把和识别为 $e^{-t(A_{\infty,\lambda}-\mathsf B_\lambda)}=e^{-tA^\circ_\lambda}$（(3.1)）。被积式中每个因子都保正（$T$ 由 `PF-IMPROVE`，$\mathsf B_\lambda$ 由 `PF-PRIME`），对 $f\ge0$ 被积函数取值于闭凸锥 $L^{2}_{+}$，其 Bochner 积分亦然，故每个 $S_j(t)$ 保正；$L^{2}$ 的正锥是范数闭的，于是 $e^{-tA^\circ_\lambda}f-T(t)f=\sum_{j\ge1}S_j(t)f\ge0$。最后 $T(t)f>0$ a.e.（`PF-IMPROVE`）。$\square$

> 这是源文命题 5.2 的路线：先证阿基米德半群正性改进，再说明有界、保序正的素数扰动保持这一性质。`PF-IMPROVE` 对 $\mathcal E_\lambda$ 的那一半给出另一条更短的路线，见 §6 末的注。

---

## 6 Perron–Frobenius 基态

**命题 `PF-REFLECT`（反射不变性）.** $J\mathcal D_\infty=\mathcal D_\infty$；$\mathfrak a_\infty(Jv,Jw)=\mathfrak a_\infty(v,w)$，$\mathcal E_\lambda(Jv,Jw)=\mathcal E_\lambda(v,w)$；$J\mathsf B_\lambda=\mathsf B_\lambda J$，$J\Pi=\Pi J$。故 $J$ 保持 $A^\circ_\lambda$ 与 $A_\lambda$ 的算子定义域，并与二者对易；在乘性模型中这就是 $u\mapsto u^{-1}$ 下的不变性。

*证明.* $\widehat{Jv}(t)=\widehat v(-t)$ 而 $m_\infty$ 偶，得前两条；$\nu_\lambda$ 对称，得第三条。$J\mathsf B_\lambda=\mathsf B_\lambda J$ 由 `PF-PRIME` (1)(2)；$JE_\pm=E_\mp$，由 (1.1) 得 $J\Pi J=\Pi$。算子层面：若 $v\in\operatorname{Dom}A^\circ_\lambda$、$y=A^\circ_\lambda v$，则对型定义域中的 $q$，$QW_0(q,Jv)=QW_0(Jq,v)=\langle Jq,y\rangle=\langle q,Jy\rangle$，故 $Jv\in\operatorname{Dom}A^\circ_\lambda$ 且 $A^\circ_\lambda Jv=JA^\circ_\lambda v$；$J^{2}=1$ 给出反向包含。$A_\lambda$ 同理。$\square$

**定理 `PF-GROUND`（去极点型的 Perron–Frobenius 基态）.** 对每个 $\lambda>1$：$QW_0$ 是 $\mathcal H$ 上稠定、闭、下有界的二次型，其算子 $A^\circ_\lambda$ 有紧预解；$\epsilon^\circ_\lambda=\min\operatorname{Sp}A^\circ_\lambda$ 是**单重**孤立特征值；存在唯一的正规化基态 $\xi^\circ_\lambda$，它是实函数、a.e. 严格为正，并且是**偶**的：$\xi^\circ_\lambda(-x)=\xi^\circ_\lambda(x)$ a.e.（在乘性模型中即 $\xi^\circ_\lambda(u^{-1})=\xi^\circ_\lambda(u)$）。

*证明.* 解析部分是 `PF-REALIZE`。取 $\beta>-\epsilon^\circ_\lambda$，$K_\beta:=(A^\circ_\lambda+\beta)^{-1}$ 紧、正、自伴且非零，$\lVert K_\beta\rVert=(\epsilon^\circ_\lambda+\beta)^{-1}$ 是它的特征值；对应的本征向量 $\xi\in\operatorname{Ran}K_\beta=\operatorname{Dom}A^\circ_\lambda$ 满足 $A^\circ_\lambda\xi=\epsilon^\circ_\lambda\xi$，故谱下确界是最小值；紧预解使它孤立、重数有限。$e^{-tA^\circ_\lambda}$ 对一切 $t>0$ 正性改进（`PF-IMPROVE`，或 `PF-DYSON`）。于是 Perron–Frobenius–Faris 定理（Faris 1972；Reed–Simon IV 定理 XIII.44）的前提全部满足：$A^\circ_\lambda$ 下有界自伴，谱底是特征值，半群正性改进。它给出 $\dim\ker(A^\circ_\lambda-\epsilon^\circ_\lambda)=1$，且该本征空间由一个实的、a.e. 严格正的函数张成；正规化与严格正性使 $\xi^\circ_\lambda$ 唯一。由 `PF-REFLECT`，$J\xi^\circ_\lambda$ 也是 $\epsilon^\circ_\lambda$ 的正规化本征函数，且 $(J\xi^\circ_\lambda)(x)=\xi^\circ_\lambda(-x)>0$ a.e.；唯一性给出 $J\xi^\circ_\lambda=\xi^\circ_\lambda$。$\square$

> 索引记录 `A-PF-WEAK-VARIANT` `THM` 对应本定理：记录断言两条定性事实（谱底单重、基态 a.e. 严格为正从而偶），把紧预解列为前提；本定理把闭性、紧预解与这两条事实一并证明。本定理的证明沿用 `PF-IMPROVE`（Beurling–Deny 判据）与 Faris／Reed–Simon IV 定理 XIII.44 的路线；记录所断言的两条事实另有一条不经这些引用的语料内证明（`A-PF-FARIS-IN-CORPUS` `THM`：保正、遍历、谱底单重、基态 a.e. 严格为正且偶；`UNVER-LIT-PERRON-FROBENIUS` `CLOSED`）。

**推论 `PF-SECTOR`（扇区推论）.**

1. $\mu_1^{+}=\epsilon^\circ_\lambda$；它是 $A^{\circ,+}_\lambda$ 的单重特征值，本征函数 $\xi^\circ_\lambda$ a.e. 严格为正。
2. $\mu_1^{-}>\mu_1^{+}$ 严格成立。
3. $\langle P,\xi^\circ_\lambda\rangle>0$，$\langle E_\pm,\xi^\circ_\lambda\rangle>0$。

*证明.* $A^\circ_\lambda$ 与 $J$ 对易，故 $\operatorname{Sp}A^\circ_\lambda=\operatorname{Sp}A^{\circ,+}_\lambda\cup\operatorname{Sp}A^{\circ,-}_\lambda$，重数相加。$\epsilon^\circ_\lambda$ 的本征空间一维，由偶函数 $\xi^\circ_\lambda$ 张成，故它在 $\mathcal H^{+}$ 中重数为一，在 $\mathcal H^{-}$ 中不是特征值；$A^{\circ,-}_\lambda$ 谱离散，所以 $\mu_1^{-}>\epsilon^\circ_\lambda=\mu_1^{+}$。$P$ 与 $E_\pm$ 处处为正，而 $\xi^\circ_\lambda>0$ a.e.，得 (3)。$\square$

> 这就是 §A.3 各条定理引用的前提「(H4)」。例如 `A-GAP-CRITERION-INFDIM`(i) 与 `A-RANK-ONE-MULTIPLICITY`(i) 所用的 $m_1^{+}>0$（$P$ 在 $\mu_1^{+}$ 本征空间上的投影的平方范数）来自 (3)。

**注 `PF-NO-ODD`（奇扇区）.** `PF-GROUND` 与 `PF-SECTOR` 对奇扇区只给出 $\mu_1^{-}>\mu_1^{+}$，**不**给出 $\mu_1^{-}$ 的单重性，也不给出奇本征函数的节点结构或符号信息；本文对这些不作断言。凡需要 $\mu_1^{-}$ 单重（或 $\mu_k^{\pm}$ 的其它单重性）的论证，须另行证明。结构上的原因：奇函数不能在 $I$ 上保号，Perron–Frobenius 论证没有可用的正锥。若改在半区间 $(0,a)$ 上表示奇扇区，$\mathcal E_\lambda$ 的非对角核成为 $-\bigl(\nu_\lambda(x-y)-\nu_\lambda(x+y)\bigr)$：阿基米德部分因 $\nu_\infty$ 在 $(0,\infty)$ 上递减而保持非正，但素数原子的反射部分 $c_n\delta(x+y-\log n)$ 使它在直线 $x+y=\log n$ 上取正号，Beurling–Deny 判据的前提因此不成立（宇称约化见 `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 2–3）。偶扇区对应的核是 $-\bigl(\nu_\lambda(x-y)+\nu_\lambda(x+y)\bigr)$，处处非正。

**注（三条证明路线）.** (a) 源文路线：阿基米德半群正性改进（`PF-IMPROVE` 对 $\mathfrak a_\infty$），再由 `PF-DYSON` 传给 $e^{-tA^\circ_\lambda}$。(b) 语料路线（`route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 4，即 `A-PF-WEAK-VARIANT` 所依据的论证）：由 (3.1)，$e^{-tA^\circ_\lambda}=e^{tC_\lambda}e^{-t\mathcal A_\lambda}$，而 $\mathcal E_\lambda$ 是跳跃测度处处严格正的 Dirichlet 型（`PF-SHIFTED`），不可约（`PF-IRRED`），故正性改进（`PF-IMPROVE`）；这条路线不需要 Dyson–Phillips 展开，并且对 Beurling 广义素数数据（原子位置 $0<\ell_j\le L$、权 $c_j>0$）逐字成立。(c) PDF 手稿 §6（引理 6.1、6.3，命题 6.4）把阿基米德半群与素数半群分别证为保正，再用 Lie–Trotter 乘积公式合成；本文未核这条路线的细节，不以它为依据。

---

## 7 去极点型不是 Dirichlet 型

本节说明：Dirichlet 结构属于**移位后**的型 $\mathcal E_\lambda=QW_0+C_\lambda$，不属于 $QW_0$ 本身。移位常数 $C_\lambda\ge-c_\infty=5.3721\ldots>0$ 不是归一化，它是非负性与 Markov 性的全部来源。

### 7.1 否定性定理

**定理 `PF-NONDIR`（去极点型不是 Dirichlet 型）.** 令 $V_0=L^{-1/2}\mathbf 1_I$（$\lVert V_0\rVert=1$），并对 $L>0$ 令
$$A(L):=\frac1L\int_{\mathbb R}\nu_\infty(r)\,\min(\lvert r\rvert,L)\,dr .\tag{7.1}$$

1. $V_0\in\mathcal D_\infty$，$\mathfrak a_\infty[V_0]=A(L)$，且
$$A(L)=\frac2L\sum_{k\ge0}\frac{1-e^{-s_kL}}{s_k^{2}}\ \in(0,\infty).\tag{7.2}$$
2. $$QW_0[V_0]=A(L)+c_\infty-2\!\!\sum_{1<n\le\lambda^{2}}\!\!c_n\Bigl(1-\frac{\log n}{L}\Bigr)\ \le\ A(L)+c_\infty .\tag{7.3}$$
3. $A$ 在 $(0,\infty)$ 上连续、严格递减，$A(0^{+})=+\infty$，$A(+\infty)=0$。故 $A(L)+c_\infty$ 有唯一零点 $L^{*}$；数值上 $L^{*}=0.2294593662\ldots$，$\lambda^{*}:=e^{L^{*}/2}=1.1215702172\ldots$（§11 [3]）。
4. 对每个 $\lambda>\lambda^{*}$，$\epsilon^\circ_\lambda\le QW_0[V_0]<0$。因此 $QW_0$ 不是非负型，从而不是 Dirichlet 型，FOT11 意义下的正则性对它无从谈起。这覆盖一切 $\lambda\ge\sqrt2$，即素数和非空的全部情形。

*证明.* (1) 由 `PF-DECOMP` (2)，$\lvert\tilde V_0(x+r)-\tilde V_0(x)\rvert^{2}$ 在 $x$ 与 $x+r$ 恰有一个属于 $I$ 时等于 $L^{-1}$，否则为零；这样的 $x$ 构成测度为 $2\min(\lvert r\rvert,L)$ 的集合，故 $\mathfrak a_\infty[V_0]=\frac12\int L^{-1}\cdot2\min(\lvert r\rvert,L)\,\nu_\infty(r)\,dr=A(L)$。由 (2.1) 与 $\int_0^\infty e^{-sr}\min(r,L)\,dr=\frac{1-e^{-sL}}{s^{2}}$ 逐项积分（Tonelli）得 (7.2)；各项为正且不超过 $s_k^{-2}$，故级数收敛，$A(L)\in(0,\infty)$，$V_0\in\mathcal D_\infty$。
(2) $\langle V_0,\mathsf T_sV_0\rangle=\frac1L\lvert I\cap(I+s)\rvert=\frac{(L-\lvert s\rvert)^{+}}{L}$，而 $\log n\le\log\lambda^{2}=L$，故 $\langle V_0,(\mathsf T_{\log n}+\mathsf T_{-\log n})V_0\rangle=2\bigl(1-\frac{\log n}{L}\bigr)$。代入 (2.5) 即得等式；不等式成立是因为 $c_n>0$ 且 $1-\frac{\log n}{L}\ge0$。
(3) 对固定的 $r\ne0$，$\min(\lvert r\rvert,L)/L=\min(\lvert r\rvert/L,1)$ 关于 $L$ 不增，并在 $L>\lvert r\rvert$ 上严格递减；$\nu_\infty>0$ 处处，故 $L_1<L_2$ 时 $A(L_1)>A(L_2)$。连续性：(7.2) 的各项连续，且被 $s_k^{-2}$ 一致控制。两端：$A(L)\ge\int_{\lvert r\rvert\ge L}\nu_\infty(r)\,dr\to+\infty$（$L\downarrow0$，因 $\nu_\infty(r)\sim\frac1{2\lvert r\rvert}$ 在 $0$ 处不可积）；$A(L)\le\frac1L\int\lvert r\rvert\,\nu_\infty(r)\,dr\to0$（$L\to\infty$）。于是 $A+c_\infty$ 由 $+\infty$ 严格递减到 $c_\infty<0$，零点唯一。
(4) $V_0$ 属于型定义域且 $\lVert V_0\rVert=1$，由变分刻画 $\epsilon^\circ_\lambda\le QW_0[V_0]$。$\lambda>\lambda^{*}\iff L>L^{*}\Rightarrow A(L)+c_\infty<0$，再用 (7.3)。Dirichlet 型按定义是非负的闭对称型（FOT11 §1.1）。最后 $\sqrt2>\lambda^{*}$。$\square$

> 这是否定性报告的定理 3.1。闭式 (7.2) 是本文补的：它由 (2.1) 逐项积分得到，与 (2.2) 的 Fourier 乘子形式互校到 $10^{-28}$（§11 [2]）。报告 §4 表 (a) 的「傅里叶乘子」一列与跳跃表示差约 $10^{-3}$，来自那里的积分尾部截断，报告自己已说明。

**推论 `PF-BOUNDS`（谱底的界与单调性）.**

1. 对一切 $\lambda>1$，
$$-C_\lambda\ \le\ \epsilon^\circ_\lambda\ \le\ QW_0[V_0]\ \le\ A(L)+c_\infty .\tag{7.4}$$
2. $\lambda\mapsto\epsilon^\circ_\lambda$ 在 $(1,\infty)$ 上单调不增。

*证明.* (1) 左端由 (2.7) 与 $\mathcal E_\lambda\ge0$，右端由 `PF-NONDIR` (2)(4)。(2) 设 $1<\lambda<\lambda'$，相应的 $a<a'$、$L<L'$，零延拓 $\iota:L^{2}(I_a)\to L^{2}(I_{a'})$ 是等距。对 $v\in L^{2}(I_a)$，$\widehat{\iota v}=\widehat v$，故阿基米德项不变；$\lvert s\rvert\le L$ 时 $\langle\iota v,\mathsf T_s\iota v\rangle=\langle v,\mathsf T_sv\rangle$，而 $L<\lvert s\rvert\le L'$ 时它为零，因为两个支集不交。于是 $\lambda$ 与 $\lambda'$ 之间新进入的素数幂项在 $\iota v$ 上为零，$\iota\mathcal D_\infty(\lambda)\subset\mathcal D_\infty(\lambda')$，且 $QW_0^{(\lambda')}[\iota v]=QW_0^{(\lambda)}[v]$。变分刻画给出 $\epsilon^\circ_{\lambda'}\le\epsilon^\circ_\lambda$。$\square$

> (1) 是否定性报告的推论 3.2。(2) 的论证与 `A-SECTOR-MONOTONE` `THM`（全型 $QW_\lambda$ 的相容性与扇区谱底的单调性）相同，只是没有极点项；本文把它写出来，是因为下面的数值结论要用它。
>
> **数值（`NUM`，§11 [6]）.** $N=12$ 的截面在 $\lambda=1.1132$ 处最小特征值为 $-1.5\times10^{-4}$。截面给出 $\epsilon^\circ_\lambda$ 的上界，故 $\epsilon^\circ_{1.1132}<0$，再由 (2)，$\epsilon^\circ_\lambda<0$ 对一切 $\lambda\ge1.1132$ 成立。这一结论只依赖一个浮点特征值，不是证书。截面谱底的变号点随 $N$ 左移：$N=12,14,16$ 时分别为 $1.113183$、$1.113170$、$1.113161$；截面只给上界，这些数不给出真变号点的下界。否定性报告写的 $\lambda^{\dagger}\approx1.113266$ 偏大，原因是其截面矩阵的求积误差（§11）。

### 7.2 killing 测度给出的第二重障碍

**注 `PF-KILLING`.** 把 (2.6) 的积分按「$x$ 与 $x+r$ 都在 $I$ 内」与「恰有一个在 $I$ 内」拆开，并用 $\nu_\lambda$ 的对称性，得
$$\mathcal E_\lambda[v]=\frac12\int_I\int_{\{r:\,x+r\in I\}}\lvert v(x+r)-v(x)\rvert^{2}\,\nu_\lambda(dr)\,dx+\int_I\lvert v(x)\rvert^{2}\,k_\lambda(x)\,dx,\qquad k_\lambda(x):=\nu_\lambda\bigl(\{r:\ x+r\notin I\}\bigr).\tag{7.5}$$
设 $QW_0$ 是 $L^{2}(X,dx)$（$X=I$，与 `PF-REGULAR` 相同）上的正则 Dirichlet 型。那么 $\mathcal E_\lambda=QW_0+C_\lambda$ 也是，且型定义域相同；由 Beurling–Deny 分解的唯一性（FOT11 定理 3.2.1），二者只在 killing 测度上相差 $C_\lambda\,dx$，而 (7.5) 读出 $\mathcal E_\lambda$ 的 killing 测度是 $k_\lambda\,dx$。于是必须 $k_\lambda\ge C_\lambda$ a.e.。

在 $x=0$ 附近这不可能成立，只要 $\lambda>\lambda_K:=1.0894011770\ldots$。事实上，记 $k_\infty(x):=\int_{\mathbb R\setminus I}\nu_\infty(y-x)\,dy$ 为阿基米德部分。对 $\lvert x\rvert$ 足够小，原子 $\pm\log n$ 只有在 $n\ge\lambda$ 时才可能把 $x$ 送出 $I$，每个至多贡献 $2c_n$；于是
$$k_\lambda(x)-C_\lambda\ \le\ k_\infty(x)+c_\infty-2\!\!\sum_{1<n<\lambda}\!\!c_n\ \le\ k_\infty(x)+c_\infty ,$$
而 $k_\infty(x)\to K(L):=2\int_{L/2}^{\infty}\nu_\infty(r)\,dr=2\sum_{k\ge0}\frac{e^{-s_kL/2}}{s_k}$（$x\to0$）。$K$ 严格递减，$K(L_K)=-c_\infty$ 于 $L_K=0.1712563328\ldots$，即 $\lambda_K=e^{L_K/2}=1.0894011770\ldots$（§11 [3]）。故 $L>L_K$ 时 $k_\lambda<C_\lambda$ 在 $0$ 的一个邻域上成立，矛盾。

这个阈值低于 `PF-NONDIR` 的 $\lambda^{*}$：在 $(\lambda_K,\lambda^{*}]$ 上 $QW_0[V_0]\ge0$，但 $QW_0$ 仍不可能是正则 Dirichlet 型。本文把它列为注而不是定理：论证以「$QW_0$ 是正则 Dirichlet 型」为反设，并依赖 FOT11 定理 3.2.1 的适用细节（正则性所取的空间 $X$），这些没有逐行核对。`PF-NONDIR` 不依赖它。

> 否定性报告注 3.3 称 $x=0$ 是 $k_\lambda$ 的最小值点。对阿基米德部分 $k_\infty$ 这成立（$k_\infty'(x)=\nu_\infty(a-x)-\nu_\infty(a+x)$ 在 $x>0$ 时为正），对原子部分一般不成立；上面的论证只用 $0$ 附近的值，不需要最小值点。报告的必要条件保留了 $2\sum_{1<n\le\lambda}c_n$ 一项，比这里的更强，结论相同。

### 7.3 正则性属于移位后的型

**命题 `PF-REGULAR`（$\mathcal E_\lambda$ 是正则 Dirichlet 型）.** 取紧空间 $X:=I=[-a,a]$ 与测度 $dx$。令 $g_k(x):=e^{kx}$（$x\in I$，$k\in\mathbb Z$；在乘性模型中即 $u^{k}$），$\mathcal A_{\mathbb C}:=\operatorname{span}_{\mathbb C}\{g_k:k\in\mathbb Z\}$，$\mathcal C:=E_\infty+\mathcal A_{\mathbb C}$。则

1. $\mathcal C\subset\mathcal D_\infty\cap C(X)$；
2. $\mathcal C$ 在型范数 $\bigl(\mathcal E_\lambda[v]+\lVert v\rVert^{2}\bigr)^{1/2}$ 下于 $\mathcal D_\infty$ 中稠；
3. $\mathcal C$ 在一致范数下于 $C(X)$ 中稠。

故 $(\mathcal E_\lambda,\mathcal D_\infty)$ 是 $L^{2}(X,dx)$ 上的正则对称 Dirichlet 型（FOT11 定义 1.1.5 的意义）。取实形式时用 $\mathcal C$ 中的实函数：$\overline{V_n}=V_{-n}$，$g_k$ 为实，故 $\mathcal C$ 对共轭封闭，实部仍在 $\mathcal C$ 中。

*证明.* 第 1 步（$g_k\in\mathcal D_\infty$）。由 `PF-DECOMP` (2)、平移不变性与 $\nu_\infty$ 的偶性，对 $v\in\mathcal H$ 在 $[0,+\infty]$ 中有
$$\mathfrak a_\infty[v]=\int_0^\infty\lVert\tilde v(\cdot+r)-\tilde v\rVert_{L^{2}(\mathbb R)}^{2}\,\nu_\infty(r)\,dr .\tag{7.6}$$
对 $g=g_k$ 与 $0<r\le L$：在 $[-a,a-r]$ 上差为 $e^{kx}(e^{kr}-1)$，在两段长度为 $r$ 的边缘上差的模不超过 $e^{\lvert k\rvert a}$，故 $\lVert\tilde g(\cdot+r)-\tilde g\rVert^{2}\le e^{2\lvert k\rvert a}\bigl(2r+L(e^{\lvert k\rvert r}-1)^{2}\bigr)\le e^{2\lvert k\rvert a}\bigl(2r+Lk^{2}r^{2}e^{2\lvert k\rvert L}\bigr)$；对 $r>L$，支集不交，$\lVert\tilde g(\cdot+r)-\tilde g\rVert^{2}=2\lVert g\rVert^{2}\le2Le^{2\lvert k\rvert a}$。又 $r\,\nu_\infty(r)\le1$ 对一切 $r>0$ 成立：由 $e^{2r}\ge1+2r$ 得 $1-e^{-2r}\ge\frac{2r}{1+2r}$，故 $r\nu_\infty(r)\le\frac{1+2r}2e^{-r/2}\le2e^{-3/4}<1$。于是 (7.6) 的积分在 $(0,L]$ 上被 $e^{2\lvert k\rvert a}\int_0^L\bigl(2+Lk^{2}re^{2\lvert k\rvert L}\bigr)dr$ 控制，在 $(L,\infty)$ 上被 $2Le^{2\lvert k\rvert a}\int_L^\infty\nu_\infty$ 控制，都有限。$E_\infty\subset\mathcal D_\infty$ 由 `PF-REALIZE` (2)；$V_n$ 与 $g_k$ 在 $X$ 上连续。
第 2 步。$E_\infty\subset\mathcal C\subset\mathcal D_\infty$，而 $E_\infty$ 是 $\mathcal E_\lambda$ 的 form core（`PF-REALIZE` (2)）。
第 3 步。$\mathcal A_{\mathbb R}:=\operatorname{span}_{\mathbb R}\{g_k\}$ 是 $C(X;\mathbb R)$ 的子代数（$g_jg_k=g_{j+k}$），含常数（$g_0=1$），分离点（$g_1$ 严格递增）；Stone–Weierstrass 定理给出它在 $C(X;\mathbb R)$ 中稠，$\mathcal A_{\mathbb C}=\mathcal A_{\mathbb R}+i\mathcal A_{\mathbb R}$ 在 $C(X;\mathbb C)$ 中稠。
实形式：$\mathcal E_\lambda$ 与共轭交换，故 $\mathcal E_\lambda[w]=\mathcal E_\lambda[\operatorname{Re}w]+\mathcal E_\lambda[\operatorname{Im}w]$；实的 $v$ 被 $h_j\in\mathcal C$ 逼近时，$\operatorname{Re}h_j\in\mathcal C$ 以不差的型范数逼近它。一致稠性对实函数由 $\mathcal A_{\mathbb R}$ 给出。$\square$

> 这是否定性报告的命题 5.1（报告称之为 `RH-1` 附录 A 核增广机制的迁移）。报告第 1 步把阿基米德型写成 $\pi\int_0^\infty\lVert g(\cdot+r)-g\rVert^{2}\nu_\infty(r)\,dr$，系数 $\pi$ 应为 $1$，见 (7.6)（审计 CV-19）；那里只用有限性，结论不受影响。报告用 $\nu_\infty(r)\le\frac1{2r}(1+M_0r)$，这里改用初等界 $r\nu_\infty(r)\le1$。

**推论 `PF-CORE-INHERIT`（$QW_0$ 能继承什么）.**

1. $QW_0$、$QW_\lambda$、$\mathfrak a_\infty$、$\mathcal E_\lambda$ 的型定义域都是 $\mathcal D_\infty$，型范数两两等价（`PF-REALIZE` (1)）。故 $\mathcal D_\infty$ 的一个子空间是其中一个型的 form core，当且仅当它是全部四个的 form core；特别地，$E_\infty$ 与 $\mathcal C$ 都是 $QW_0$ 的 form core。
2. 但对 $\lambda>\lambda^{*}$，$QW_0$ 本身不是 Dirichlet 型（`PF-NONDIR`）：它没有相伴的 Hunt 过程，没有 Beurling–Deny 分解，也谈不上 FOT11 意义下的正则性。「正则」只属于移位后的 $\mathcal E_\lambda$。
3. 单靠三角多项式不够：$V_n(-a)=V_n(a)=L^{-1/2}$ 对一切 $n$ 成立，故 $E_\infty$ 的一致闭包含于真闭子空间 $\{h\in C(X):h(-a)=h(a)\}$，$E_\infty$ 在 $C(X)$ 中不一致稠。$\mathcal A_{\mathbb C}$ 的作用是分开两个端点，同时保持乘法封闭。

*证明.* (1) 等价范数下 Cauchy 列与闭包相同。(2) 即 `PF-NONDIR` (4)。(3) $V_n(\pm a)=(-1)^{n}L^{-1/2}e^{\pm i\pi n}=L^{-1/2}$。$\square$

> 这是否定性报告的命题 5.2 与注 5.3。报告 §6 给源文的建议在本文中的落实：Dirichlet 型的称谓只给 $\mathfrak a_\infty$（`PF-KILLED`）与 $\mathcal E_\lambda$（`PF-SHIFTED`），素数项在 `PF-DYSON` 中作为有界保序正扰动处理；$V_n$ 在 §1.1 显式定义；`CC21` 引理 2.2 作为 form core 的第二来源列在 §0.4；form core 与算子核的区别见 §3 末的注。

### 7.4 数值

下表由本文的独立实现给出（§11 [6]；截面在基 $V_n$，$\lvert n\rvert\le12$ 上取，是 $\epsilon^\circ_\lambda$ 的 Rayleigh–Ritz 上界）。`NUM`。

| $\lambda$ | $L$ | $QW_0[V_0]$，(7.3) | 截面谱底（$N=12$） | $C_\lambda$ | 截面谱底 $+\,C_\lambda$ |
|---|---|---|---|---|---|
| $1.05$ | $0.09758$ | $+0.887663$ | $+0.815386$ | $5.372183$ | $6.187570$ |
| $1.10$ | $0.19062$ | $+0.195012$ | $+0.123469$ | $5.372183$ | $5.495652$ |
| $1.1216$ | $0.22951$ | $-0.000244$ | $-0.071492$ | $5.372183$ | $5.300691$ |
| $1.30$ | $0.52473$ | $-0.898749$ | $-0.968000$ | $5.372183$ | $4.404183$ |
| $\sqrt2$ | $0.69315$ | $-1.216843$ | $-1.285167$ | $6.352442$ | $5.067274$ |
| $2$ | $1.38629$ | $-2.815686$ | $-2.834099$ | $8.314157$ | $5.480057$ |
| $3$ | $2.19722$ | $-4.813754$ | $-4.825432$ | $12.447189$ | $7.621757$ |
| $5$ | $3.21888$ | $-7.924413$ | $-7.983943$ | $20.339204$ | $12.355261$ |

读法：
- 第三列是闭式 (7.3)，与否定性报告 §4 的同名列逐位一致。$\lambda=1.1216$ 一行的 $-0.000244$ 不是求积误差（报告的说法）：$1.1216>\lambda^{*}$，而 $A'(L^{*})=-4.604$，$A'(L^{*})(L-L^{*})\approx-2.4\times10^{-4}$。
- 第四列比报告的同名列低 $2.9\times10^{-4}$ 到 $9.7\times10^{-4}$。本文的截面矩阵元与源文附录 A 的数值表（§11）逐位一致，报告的截面矩阵元带有求积误差，最大到 $1.6\times10^{-3}$（§11）。结论的符号不受影响。
- 末列非负只是截面矩阵本身的一致性检查：$\mathcal E_\lambda\ge0$ 的截面必须半正定。它不检验 `PF-BOUNDS` 的左端，因为截面谱底是上界。

---

## 8 分布实现与实零点

本节在非中心化模型 $L^{2}([0,L],dy)$ 中工作。记 $\mathcal T:=\operatorname{span}\{U_n:n\in\mathbb Z\}$（$\sigma\mathcal T=E_\infty$），压缩平移 $(\mathsf S_sh)(y):=\mathbf 1_{[0,L]}(y)\,\tilde h(y-s)$（$\lvert s\rvert\le L$，$\mathsf S_s=\sigma^{-1}\mathsf T_s\sigma$），对 $h\in L^{2}([0,L])$ 令 $\widehat h(z):=\int_0^Lh(y)e^{-izy}\,dy$（$z\in\mathbb C$，整函数），于是 $\widehat{\sigma h}(z)=e^{iza}\,\widehat h(z)$。卷积 $(f*g)(y):=\int_{\mathbb R}f(x)g(y-x)\,dx$，对零延拓后的函数令 $f^{*}(y):=\overline{f(-y)}$，并置
$$q(f,g)(y):=(f^{*}*g)(y)+(f^{*}*g)(-y)\qquad(y\in\mathbb R).\tag{8.1}$$
传输后的型与算子：$\mathbf Q^\circ(f,g):=QW_0(\sigma f,\sigma g)$（$f,g\in\sigma^{-1}\mathcal D_\infty$），$S_\lambda:=\sigma^{-1}A^\circ_\lambda\sigma$。

**定理 `PF-DIST`（分布实现）.** 对 $\varphi\in C^{\infty}([0,L])$ 令
$$\mathcal D_\lambda(\varphi):=\int_0^L\nu_\infty(y)\bigl(\varphi(0)-\varphi(y)\bigr)\,dy+\varphi(0)\int_L^\infty\nu_\infty(y)\,dy+\frac{c_\infty}2\,\varphi(0)-\!\!\sum_{1<n\le\lambda^{2}}\!\!c_n\,\varphi(\log n).\tag{8.2}$$
则 $\mathcal D_\lambda$ 是 $[0,L]$ 上阶不超过一的实分布，并且：

1. 对一切 $f,g\in\mathcal T$，$q(f,g)$ 限制在 $[0,L]$ 上属于 $C^{\infty}([0,L])$，且 $\mathbf Q^\circ(f,g)=\mathcal D_\lambda\bigl(q(f,g)\bigr)$。用偶化 $\widetilde{\mathcal D}(\psi):=\mathcal D(\psi)+\mathcal D\bigl(\psi(-\,\cdot)\bigr)$（两项都限制在 $[0,L]$ 上取值）写，这就是 $\mathbf Q^\circ(f,g)=\widetilde{\mathcal D_\lambda}(f^{*}*g)$，即 `CvS25` 式 (6) 意义下由实分布 $\mathcal D_\lambda$ 给出的型，也是 `RZ-C` 的设定所用的写法。
2. $\mathbf Q^\circ$ 在 $\sigma^{-1}\mathcal D_\infty$ 上闭、下有界，$\mathcal T$ 是它的 form core；它的算子是 $S_\lambda=\sigma^{-1}A^\circ_\lambda\sigma$，下有界，预解紧。

证明由下面三条引理与其后的一段组成。

**引理 `PF-DIST-TRANSPORT`（传输到 $[0,L]$）.** 对 $f,g\in\sigma^{-1}\mathcal D_\infty$，
$$\mathbf Q^\circ(f,g)=\int_{\mathbb R}m_\infty(t)\,\overline{\widehat f(t)}\,\widehat g(t)\,\frac{dt}{2\pi}+c_\infty\langle f,g\rangle-\!\!\sum_{1<n\le\lambda^{2}}\!\!c_n\bigl\langle f,(\mathsf S_{\log n}+\mathsf S_{-\log n})g\bigr\rangle .\tag{8.3}$$

*证明.* 把 (2.5) 极化（各项都是 $\mathcal D_\infty$ 上的半双线性型）并代入 $\sigma f$、$\sigma g$。$\widehat{\sigma f}(t)=e^{ita}\widehat f(t)$，两个单模相位在 $\overline{\widehat{\sigma f}}\,\widehat{\sigma g}$ 中相消；$\sigma$ 是酉的；$\sigma^{-1}\mathsf T_s\sigma=\mathsf S_s$。$\square$

**引理 `PF-DIST-KERNEL`（核 $q$）.** 对 $f,g\in L^{2}([0,L])$：

1. $q(f,g)(y)=\bigl\langle f,(\mathsf S_y+\mathsf S_{-y})g\bigr\rangle$（$\lvert y\rvert\le L$），$q(f,g)(y)=0$（$\lvert y\rvert\ge L$）；$q(f,g)$ 连续、偶，$q(f,g)(0)=2\langle f,g\rangle$。
2. 对一切 $y\in\mathbb R$，
$$\int_{\mathbb R}\cos(ty)\,\overline{\widehat f(t)}\,\widehat g(t)\,\frac{dt}{2\pi}=\tfrac12\,q(f,g)(y).\tag{8.4}$$
3. 对 $0\le y\le L$，$q(U_m,U_n)(y)=\dfrac{\sin(2\pi my/L)-\sin(2\pi ny/L)}{\pi(n-m)}$（$m\ne n$），$q(U_n,U_n)(y)=2\bigl(1-\frac yL\bigr)\cos\frac{2\pi ny}L$。特别地 $f,g\in\mathcal T$ 时 $q(f,g)\vert_{[0,L]}\in C^{\infty}([0,L])$。

*证明.* (1) 代换 $u=-x$ 得 $(f^{*}*g)(y)=\int_{\mathbb R}\overline{\tilde f(u)}\,\tilde g(u+y)\,du=\langle f,\mathsf S_{-y}g\rangle$：$\tilde f$ 在 $[0,L]$ 外为零，压缩是自动的。再加上 $-y$ 处的值。连续性来自平移的强连续性；偶性来自定义；$\lvert y\rvert\ge L$ 时两个支集至多交于一点。(2) $\widehat{\tilde g(\cdot-y)}(t)=e^{-ity}\widehat g(t)$，Plancherel 给出 $\int e^{-ity}\,\overline{\widehat f}\,\widehat g\,\frac{dt}{2\pi}=\langle f,\mathsf S_yg\rangle$；与 $-y$ 处的值平均，再用 (1)。(3) 直接积分（源文式 (20)–(21)，即 `CCM25` 引理 2.3）；这些函数在 $[0,L]$ 上光滑。$\square$

**引理 `PF-DIST-ORDER`（$\mathcal D_\lambda$ 是阶不超过一的实分布）.** 对 $\varphi\in C^{1}([0,L])$，(8.2) 右端绝对收敛，且
$$\lvert\mathcal D_\lambda(\varphi)\rvert\le M_{\mathcal D}\bigl(\lVert\varphi\rVert_\infty+\lVert\varphi'\rVert_\infty\bigr),\qquad M_{\mathcal D}:=\int_0^Ly\,\nu_\infty(y)\,dy+\int_L^\infty\nu_\infty(y)\,dy+\frac{\lvert c_\infty\rvert}2+\!\!\sum_{1<n\le\lambda^{2}}\!\!c_n<\infty .\tag{8.5}$$
$\varphi$ 取实值时 $\mathcal D_\lambda(\varphi)\in\mathbb R$。

*证明.* 由中值定理 $\lvert\varphi(0)-\varphi(y)\rvert\le y\lVert\varphi'\rVert_\infty$，第一项被 $\lVert\varphi'\rVert_\infty\int_0^Ly\nu_\infty(y)\,dy$ 控制，这有限，因为 $y\nu_\infty(y)\le1$（`PF-REGULAR` 的证明）。第二项由 $\nu_\infty(y)=O(e^{-y/2})$ 有限；其余两项显然。$\nu_\infty$、$c_\infty$、$c_n$ 都是实数。$\square$

> 源文引理 A.4 把 (8.5) 的常数记作 $C_\lambda$，与移位常数 $C_\lambda$（§1.2、§A.1.1）同名；本文改记 $M_{\mathcal D}$。

*定理 `PF-DIST` 的证明.* 逐项处理 (8.3)。

(i) 阿基米德项。设 $h\in\sigma^{-1}\mathcal D_\infty$。由 (8.4)（取 $f=g=h$）与 $q(h,h)(0)=2\lVert h\rVert^{2}$，$\int(1-\cos ty)\lvert\widehat h(t)\rvert^{2}\frac{dt}{2\pi}=\frac12\bigl(q(h,h)(0)-q(h,h)(y)\bigr)$。乘以 $\nu_\infty(y)$ 对 $y$ 积分，用 (2.2) 与 Tonelli 定理（被积函数非负），得
$$\int_{\mathbb R}m_\infty(t)\,\lvert\widehat h(t)\rvert^{2}\,\frac{dt}{2\pi}=\int_{\mathbb R}\frac{\nu_\infty(y)}2\bigl(q(h,h)(0)-q(h,h)(y)\bigr)\,dy ,$$
两端有限且等于 $\mathfrak a_\infty[\sigma h]$。记 $\tau_y$ 为 $L^{2}(\mathbb R)$ 上的平移 $\tilde g\mapsto\tilde g(\cdot-y)$，由 `PF-DIST-KERNEL` (1)，$q(f,g)(0)-q(f,g)(y)=\bigl\langle(1-\tau_y)\tilde f,(1-\tau_y)\tilde g\bigr\rangle_{L^{2}(\mathbb R)}$；Cauchy–Schwarz 与 `PF-DECOMP` (2) 给出
$$\int_{\mathbb R}\frac{\nu_\infty(y)}2\,\bigl\lvert q(f,g)(0)-q(f,g)(y)\bigr\rvert\,dy\le\mathfrak a_\infty[\sigma f]^{1/2}\,\mathfrak a_\infty[\sigma g]^{1/2}<\infty ,$$
故可以极化。由 $\nu_\infty$ 与 $q(f,g)$ 的偶性，以及 $y\ge L$ 时 $q(f,g)(y)=0$，
$$\int_{\mathbb R}m_\infty\,\overline{\widehat f}\,\widehat g\,\frac{dt}{2\pi}=\int_0^L\nu_\infty(y)\bigl(q(f,g)(0)-q(f,g)(y)\bigr)\,dy+q(f,g)(0)\int_L^\infty\nu_\infty(y)\,dy ,$$
这正是 (8.2) 前两项在 $\varphi=q(f,g)$ 处的值。
(ii) 标量项与素数项。$c_\infty\langle f,g\rangle=\frac{c_\infty}2q(f,g)(0)$；$\langle f,(\mathsf S_{\log n}+\mathsf S_{-\log n})g\rangle=q(f,g)(\log n)$，且 $0<\log n\le L$。
(iii) 第 1 条。把 (i)(ii) 代入 (8.3)。$f,g\in\mathcal T$ 时 $q(f,g)\vert_{[0,L]}$ 光滑（`PF-DIST-KERNEL` (3)），是 (8.2) 的合法自变量；阶与实性由 `PF-DIST-ORDER`。偶化的写法：$\widetilde{\mathcal D_\lambda}(f^{*}*g)=\mathcal D_\lambda\bigl((f^{*}*g)\vert_{[0,L]}\bigr)+\mathcal D_\lambda\bigl((f^{*}*g)(-\,\cdot)\vert_{[0,L]}\bigr)=\mathcal D_\lambda\bigl(q(f,g)\bigr)$，两块各自在 $[0,L]$ 上光滑。
(iv) 第 2 条。$\sigma$ 是酉的，$\sigma\mathcal T=E_\infty$；由 `PF-REALIZE`，$QW_0$ 闭、下有界，$E_\infty$ 是 form core，$A^\circ_\lambda$ 预解紧。沿酉算子拉回，闭性、下有界性、form core 与紧预解都保持；由第一表示定理，拉回的型的算子是 $\sigma^{-1}A^\circ_\lambda\sigma$。$\square$

**注 `PF-DIST-EXPLICIT`（$\mathcal D_\lambda$ 是窗口化、不含极点项的 Weil 分布）.** 对 $f,g\in\mathcal T$ 令 $\varphi:=q(f,g)\vert_{[0,L]}$，$\widehat\varphi_c(t):=\int_0^L\varphi(y)\cos(ty)\,dy$。由 (8.4) 与 Fourier 反演，$\widehat\varphi_c$ 是 $\overline{\widehat f}\,\widehat g$ 的偶部；又 $\Theta_{\rm arch}=2\theta'$ 是偶函数，故
$$\mathcal D_\lambda(\varphi)=\int_{\mathbb R}\widehat\varphi_c(t)\,\frac{\theta'(t)}{\pi}\,dt-\!\!\sum_{1<n\le\lambda^{2}}\!\!c_n\,\varphi(\log n).\tag{8.6}$$
积分绝对收敛：$\varphi$ 在 $[0,L]$ 上光滑且 $\varphi(L)=0$，分部积分两次给出 $\widehat\varphi_c(t)=O(t^{-2})$，而 $\theta'(t)=O(\log\lvert t\rvert)$。(8.6) 是 Weil 显式公式限制到窗口上的阿基米德项与素数幂项，**不含**极点项。极点项对应的是 $[0,L]$ 上的光滑密度 $2\cosh(y/2)$：由 `PF-POLE` (1) 与代换 $u=e^{y}$（源文式 (13)），$\langle\sigma f,\Pi\sigma g\rangle=\int_0^Lq(f,g)(y)\,2\cosh(y/2)\,dy$，于是全型 $QW_\lambda$ 由 $\mathcal D_\lambda+2\cosh(y/2)\,dy$ 实现。在 $I$ 上的跳跃核表示中，这就是 `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 12 的分解 $\kappa=\kappa_0+2\cosh\frac\tau2$：核的正部恰是极点项。

**注 `PF-DIST-SHIFT`（对标量移位不敏感）.** 对 $c\in\mathbb R$，由 $q(f,g)(0)=2\langle f,g\rangle$，分布 $\mathcal D_\lambda+\frac c2\delta_0$ 实现 $\mathbf Q^\circ+c\langle\cdot,\cdot\rangle$。标量移位不改变 $S_\lambda$ 的本征函数，因此不影响 `PF-REALZEROS`。特别地，$\mathcal D_\lambda+\frac{C_\lambda}2\delta_0$ 实现 Dirichlet 型 $\mathcal E_\lambda$（传输到 $[0,L]$）。(8.2) 的正规化是既不含极点项、也不含移位的那一个。

**推论 `PF-REALZEROS`（去极点基态的 Fourier 变换零点全实）.** 令 $\eta_\lambda:=\sigma^{-1}\xi^\circ_\lambda\in L^{2}([0,L])$。则 $\widehat{\eta_\lambda}(z)=\int_0^L\eta_\lambda(y)e^{-izy}\,dy$ 是整函数，零点全在实轴上。等价地，$\widehat{\xi^\circ_\lambda}(z)=e^{iza}\,\widehat{\eta_\lambda}(z)=\int_{-a}^{a}\xi^\circ_\lambda(x)\cos(zx)\,dx$ 是偶整函数，在实轴上取实值，零点全实。

*证明.* 核对 `route-a/papers/real-zeros-simplicity.md` 的 `RZ-C` 的设定：$\mathcal D_\lambda$ 是 $[0,L]$ 上的实分布（`PF-DIST-ORDER`）；由它在三角多项式上给出的型 $\widetilde{\mathcal D_\lambda}(f^{*}*g)$ 是闭型 $\mathbf Q^\circ$ 在 form core $\mathcal T$ 上的限制，故可闭、下有界，闭包的算子是下有界自伴的 $S_\lambda$（`PF-DIST`）；三角多项式是 form core（同上）。再核对 `RZ-C` 的谱假设：$S_\lambda$ 与 $A^\circ_\lambda$ 酉等价，故 $\inf\operatorname{Sp}S_\lambda=\epsilon^\circ_\lambda$ 是单重孤立特征值，本征函数 $\eta_\lambda$（`PF-GROUND`）。`RZ-C` 给出结论。第二种说法：$\widehat{\sigma h}(z)=e^{iza}\widehat h(z)$ 对复 $z$ 同样成立，$e^{iza}$ 无零点；$\xi^\circ_\lambda$ 是实的偶函数（`PF-GROUND`）。$\square$

> 源文推论 A.7 引用 `CvS25` 定理 6.1（`CvS25-T6.1` `THM-COND`）。那条定理的前提里有「$Q$ 定义一个下有界的**本质自伴**算子」，而本文只证明三角多项式是 **form core**（§3 末的注），所以本文改用 form 版的 `RZ-C`（审计 CV-12）。`RZ-C` 不需要偶性；偶性在这里仍然成立：$\eta_\lambda(L-y)=\xi^\circ_\lambda(a-y)=\xi^\circ_\lambda(y-a)=\eta_\lambda(y)$。

---

## 9 与对数 Laplace 算子的关系

记 $g_\infty(t):=\Theta_{\rm arch}(t)-\log\lvert t\rvert$（$t\ne0$），
$$K_1:=\sup_{\lvert t\rvert\ge1}\lvert g_\infty(t)\rvert,\qquad K_2:=\sup_{\lvert t\rvert\le1}\lvert\Theta_{\rm arch}(t)\rvert .$$
在 $\mathcal H=L^{2}(I)$ 上定义对数型 $\ell_a[v]:=\int_{\mathbb R}\log\lvert t\rvert\,\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}$，定义域 $\mathcal D_{\log}:=\{v\in\mathcal H:\int_{\lvert t\rvert>1}\log\lvert t\rvert\,\lvert\widehat v(t)\rvert^{2}dt<\infty\}$；阿基米德余项型 $r_a[v]:=\int_{\mathbb R}g_\infty(t)\lvert\widehat v(t)\rvert^{2}\frac{dt}{2\pi}$。两者只经区间 $I$ 依赖 $\lambda$。

**定理 `PF-LOGLAP`（对数 Laplace 算子加两个有界扰动）.**

1. $K_1<\infty$，$K_2=\lvert c_\infty\rvert$。数值上 $K_1=\lvert\Theta_{\rm arch}(1)\rvert=2.0251\ldots$，在 $[1,200]$ 的网格上于 $t=1$ 取到（§11 [1]，`NUM`）；下面只用 $K_1<\infty$。
2. $r_a$ 是整个 $\mathcal H$ 上的有界型：$\lvert r_a[v]\rvert\le\bigl(K_1+\frac{2a}\pi(K_2+1)\bigr)\lVert v\rVert^{2}$。记 $R^\infty_\lambda$ 为它的有界自伴算子。
3. $\mathcal D_{\log}=\mathcal D_\infty$；$\ell_a$ 闭，$\ell_a\ge-\frac{2a}\pi$；其自伴算子 $\mathcal L_a$（区间 $I$ 上的对数 Laplace 算子）有紧预解。
4. $$A^\circ_\lambda=\mathcal L_a+R^\infty_\lambda-\mathsf B_\lambda,\qquad \lVert R^\infty_\lambda\rVert\le K_1+\frac{2a}\pi(K_2+1),\qquad \lVert\mathsf B_\lambda\rVert\le c_{p,\lambda},\tag{9.1}$$
三个算子 $A^\circ_\lambda$、$\mathcal L_a$、$H_\infty$ 的算子定义域相同。故 $\lVert A^\circ_\lambda-\mathcal L_a\rVert\le K_1+\frac{2a}\pi(K_2+1)+c_{p,\lambda}$。

*证明.* 点态界：对 $v\in\mathcal H$，$\lvert\widehat v(t)\rvert\le\lVert\tilde v\rVert_{L^{1}}\le\sqrt L\,\lVert v\rVert$，故 $\lvert\widehat v(t)\rvert^{2}\le2a\lVert v\rVert^{2}$。
(1) 由 `PF-LK` 第 3 条，$g_\infty(t)=-\log2\pi+O(\lvert t\rvert^{-1})$，而 $g_\infty$ 在 $\lvert t\rvert\ge1$ 上连续，故 $K_1<\infty$。由 `PF-LK` 第 2、3 条，$\Theta_{\rm arch}$ 关于 $\lvert t\rvert$ 递增，从 $c_\infty$ 增到 $\Theta_{\rm arch}(1)<0$，故 $\lvert t\rvert\le1$ 上 $\lvert\Theta_{\rm arch}\rvert\le\lvert c_\infty\rvert$，且在 $t=0$ 取等。
(2) $\lvert t\rvert\ge1$ 上 $\lvert g_\infty\rvert\le K_1$，贡献至多 $K_1\lVert v\rVert^{2}$（Plancherel）。$\lvert t\rvert\le1$ 上 $\lvert g_\infty(t)\rvert\le K_2+\log\frac1{\lvert t\rvert}$，用点态界，贡献至多 $\frac{2a}{2\pi}\lVert v\rVert^{2}\int_{-1}^{1}\bigl(K_2+\log\frac1{\lvert t\rvert}\bigr)dt=\frac{2a}\pi(K_2+1)\lVert v\rVert^{2}$。
(3) $m_\infty-\log\lvert t\rvert=g_\infty-c_\infty$ 在 $\lvert t\rvert\ge1$ 上有界，$m_\infty$ 在 $[-1,1]$ 上有界，故 $\mathcal D_{\log}=\mathcal D_\infty$；在其上 $\ell_a=\mathfrak a_\infty+c_\infty-r_a$，是闭型 $\mathfrak a_\infty$ 的有界扰动，故闭，且预解紧（`PF-REALIZE` (4) 的论证）。下界：$\ell_a[v]\ge-\int_{\lvert t\rvert\le1}\log\frac1{\lvert t\rvert}\lvert\widehat v\rvert^{2}\frac{dt}{2\pi}\ge-\frac{2a}{2\pi}\cdot2\lVert v\rVert^{2}$。
(4) 在 $\mathcal D_\infty$ 上 $QW_0=\mathfrak a_\infty+c_\infty-\mathsf B_\lambda=\ell_a+r_a-\mathsf B_\lambda$；算子层面的等式与定义域同 `PF-REALIZE` (3) 的论证。$\lVert\mathsf B_\lambda\rVert\le c_{p,\lambda}$ 是 `PF-PRIME` (2)。$\square$

> **扰动的大小.** $\frac{2a}\pi=\frac{\log\lambda^{2}}\pi$，而由素数定理 $\sum_{n\le x}\Lambda(n)n^{-1/2}\sim2\sqrt x$，$c_{p,\lambda}\sim4\lambda$：素数项是主项。
>
> **与语料记录的关系.** 这是 `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` 定理 1 的内容，那里写 $A^\circ_\lambda=\mathcal L_a+B_\lambda$，其 $B_\lambda$ 等于本文的 $R^\infty_\lambda-\mathsf B_\lambda$（§0.3 的 ⚠️），给出的范数界含素数项 $2\sum c_n=c_{p,\lambda}$，与 (9.1) 一致；那里用酉 Fourier 约定，与本文的 $\frac{dt}{2\pi}$ 约定给出同一个型。索引记录 `A-LOGLAP-IDENTIFICATION` `THM` 的 `concl` 与 (9.1) 一致。
>
> **与文献的关系.** 在 Chen–Weth 的记号下，$\mathcal L_a$ 是 $\frac12L_\Delta$（符号 $2\log\lvert t\rvert$）在 $I$ 上的 Dirichlet 实现。这个等同已按原文核验（`UNVER-LIT-CHENWETH-FORM` `CLOSED`）；本节直接用 Fourier 型定义 $\mathcal L_a$，结论不依赖它。

**命题 `PF-LOGLAP-SCALING`（伸缩协变）.** 令 $U_a:L^{2}(-1,1)\to L^{2}(-a,a)$，$(U_af)(x):=a^{-1/2}f(x/a)$（酉）。则 $U_a\mathcal D_{\log}(1)=\mathcal D_{\log}(a)$，$\ell_a[U_af]=\ell_1[f]-\log a\,\lVert f\rVert^{2}$，从而
$$\mathcal L_a=U_a\bigl(\mathcal L_1-\log a\bigr)U_a^{*}.\tag{9.2}$$
特别地 $\operatorname{Sp}\mathcal L_a=\operatorname{Sp}\mathcal L_1-\log a$，本征函数是 $\mathcal L_1$ 的本征函数经 $U_a$ 伸缩。

*证明.* $\widehat{U_af}(t)=a^{1/2}\widehat f(at)$，代换 $s=at$：$\ell_a[U_af]=\int\log\frac{\lvert s\rvert}a\,\lvert\widehat f(s)\rvert^{2}\frac{ds}{2\pi}=\ell_1[f]-\log a\,\lVert f\rVert^{2}$；定义域的对应同理。由第一表示定理得 (9.2)。$\square$

> 这是上述尝试文件的定理 2，即 `A-LOGLAP-SCALING` `THM` 的恒等式部分；该记录里的普适常数（$\mathcal L_1$ 的前几个特征值）是语料自己的数值，不属于本文。

---

## 10 辖域

**`PF-NONCONV`（源文的数值结论，本文不复核）.** 记 $\Xi(z):=\xi(\frac12+iz)$，$\mathfrak S:=\{z\in\mathbb C:\lvert\operatorname{Im}z\rvert<\frac12\}$。源文 §7.2 称：在计算所用的自然正规化下，去极点族基态的 Fourier 变换不在 $\mathfrak S$ 上内闭一致收敛到 $\Xi$；源文明言这是数值结论，不是带一致误差分析的解析定理。⚠️ 源包的数值目录里没有对应的脚本或输出，所用的正规化也没有写明；本文只转述，不复核。它在本语料中不能作为任何论证的输入，只用来说明去极点族不是 `CvS25`／`CCM25` 所要的那种逼近族（`CvS25-ZETA-WARN` `WARN`）。这与 `PF-POLE` 在结构上一致：删去的 $\Pi$ 是不定的秩二项，在偶扇区为正、在奇扇区为负；删去它改变的是基态问题本身，而不只是把基态的 Fourier 变换乘上一个无零点的因子。

**注 `PF-SCOPE`（本文结果的辖域）.**

1. **只关于去极点型与移位后的型。** `PF-GROUND` 不是 `CCM25-GAP1` `OPEN` 的证明。$\Pi$ 的核是 $2\cosh\frac{x-y}2>0$（`PF-DIST-EXPLICIT`），加回它之后非对角核成为 $-\nu_\lambda(x-y)+2\cosh\frac{x-y}2$，在 $\lvert x-y\rvert>\log\rho$ 处为正（$\rho=1.3247\ldots$ 为塑性数，`route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 11）。于是 $\lambda^{2}>\rho$ 时半群不再保正，Perron–Frobenius 论证失效；在 $\lambda^{2}\le\rho$ 的窗口内它对全型仍然成立（同一文件的推论 11.1）。源文 §7.3 列出全型需要的三类工具：定量的偶奇谱隙估计、适配秩二极点算子的比较原理，或直接作用于全型的另一种结构论证。语料 A 路线 §A.3 层把 `PF-SECTOR` 用作前提（H4），那是归约链的一环，不是证明。
2. **`PF-REALZEROS` 只关于去极点族。** 它不断言 $\widehat{\eta_\lambda}\to\Xi$（`PF-NONCONV` 给出反面的数值迹象），也不蕴含任何关于 RH 的结论。它说明的是：本文提供的两件事，即分布实现（`PF-DIST`）与单重偶基态（`PF-GROUND`），恰好是 form 版实零点定理 `RZ-C` 的两个前提。
3. **有限截断.** 源文 §7.3 明言对 $QW_\lambda$ 与每个有限截断 $QW^{N}_\lambda$ 的单重性都不作断言。同一作者的 PDF 手稿《截断半局部 Weil 二次型的谱底单性与基态偶性》（旧路径 `98-SOURCES/originals/truncated-semilocal-weil-ground-state.pdf`；当前副本已于 2026-10-25 按用户决定删除，[历史版本](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/history/audit_thirty-sources/originals/truncated-semilocal-weil-ground-state.pdf)）定理 1.1 声称对 $N\ge N_0(\lambda)$ 证明了有限截断的偶单性。作者说明该手稿第 7 章之后有错误；其结构输入 (4.3) 按字面为假（原件 `history/audit_thirty-sources/originals/e-map-properties.md` 定理 A′，本语料未独立核验）。索引把该主张登记为 `Guo26-T1.1` `CONJ`，缺口是 `UNVER-GUO26-INPUT-43` `OPEN`（第 7 章以后不审查：`UNVER-GUO26-AFTER-SEC7` `RETIRED`）。本文不依赖它。
4. **算术盲.** 本文的定理（显式常数除外）对 Beurling 广义素数数据逐字成立：把原子 $\pm\log n$、权 $c_n$ 换成任意 $0<\ell_j\le L$、$c_j>0$，证明不变（§6 末的注 (b)）。它们本身不用素数的任何算术性质。

---

## 11 数值索引

本文的数值只作佐证，不承担论证。标 `NUM` 的陈述只依赖下表的输出；其余陈述的地位来自证明。

| 文件 | 覆盖的标签 | 说明 |
|---|---|---|
| `route-a/papers/polefree-weil-form--check.py`，输出 `route-a/papers/polefree-weil-form--check.out.txt` | [1] `PF-LK`、`PF-POLE`、`PF-LOGLAP`；[2] `PF-NONDIR` 的 (7.2)；[3] `PF-NONDIR`、`PF-KILLING` 的阈值；[4] `PF-POLE` 的 (2.3)；[5] `PF-DIST`；[6] §7.4 的表与 `PF-BOUNDS` 的数值 | 本文的独立实现，按本文的公式写，不调用原件脚本。[1] 常数：$c_\infty$ 的两种写法、$\Theta_{\rm arch}(1)$、$\Theta_{\rm arch}$ 的正零点、$K_1$ 的网格值、$r\nu_\infty(r)$ 的网格上确界、$\lVert P\rVert^{2}$ 与 $\lVert N_\flat\rVert^{2}$。[2] (7.2) 与 Fourier 乘子积分在四个 $L$ 上相差不超过 $2\times10^{-28}$。[4] (2.3) 与两种求积（极点密度 $2\cosh\frac y2$；向量 $E_\pm$）在十五个元上相差 $10^{-30}$ 量级。[5] 30 位精度的 $\mathcal D_\lambda(q(U_m,U_n))$，与双精度 Gauss–Legendre 实现相差 $5\times10^{-15}$。[6] 截面谱底、变号点。运行约三分钟，无随机输入 |
| `history/audit_thirty-sources/originals/numerics/v10_dirichlet_obstruction.py` | `PF-NONDIR`、`PF-BOUNDS` | 否定性报告 §4 的来源：$A(L)$ 的跳跃表示与 Fourier 乘子（后者的尾部截断误差约 $10^{-3}$）；$L^{*}$；$N=12$ 截面；$N=14$ 截面的变号点。⚠️ 它的截面矩阵用 1600 个几何节点上的梯形公式求阿基米德积分，逐元误差最大到 $1.6\times10^{-3}$，$V_0$ 的对角元差 $3\times10^{-4}$ 到 $10^{-3}$（例如 $\lambda=2$ 时 $6\times10^{-4}$）；所以谱底一列只准到约 $10^{-3}$，变号点偏大约 $10^{-4}$。§7.4 的表与 [6] 给出改正后的值。闭式一列 $QW^\circ[V_0]$ 是准确的 |
| `history/audit_thirty-sources/originals/numerics/v11_distribution_realization.py` | `PF-DIST`、`PF-DIST-KERNEL` | 同一批矩阵元走三条路径：(A) Fourier 乘子；(B) 分布配对 (8.2)；(C) `CvS25` 命题 4.1 的均差公式。(B) 与 (C) 共用 $\mathcal D_\lambda$，逐位一致，检验的是均差结构；(A) 是独立的一路，残差在 $1.0\times10^{-7}$ 与 $1.2\times10^{-7}$ 之间，对同一 $\lambda$ 的各 $(m,n)$ 几乎相同，来自 $m_\infty(t)\sim\log\lvert t\rvert$ 的尾部截断。本文 [5] 复现了 (B)(C) 两列的全部打印数字 |
| `history/audit_thirty-sources/originals/numerics/numerics-output.txt` | — | 原作者的合并输出。在 Python 3.11.15、numpy 2.4.4、mpmath 1.3.0、sympy 1.14.0 下重跑本文所属的全部脚本，都正常结束；除去文件头与各脚本的标题行，97 行非空结果与之逐行一致。其余脚本属于 `route-a/papers/real-zeros-simplicity.md`，见该文的数值一节 |

复跑：`python3 papers/polefree-weil-form--check.py > papers/polefree-weil-form--check.out.txt`；原件脚本在其目录内逐个运行（依赖 numpy、mpmath、sympy；`history/audit_thirty-sources/originals/numerics/v11_distribution_realization.py` 约需五分钟）。

---

## 附录 A　旧编号与标签的对照

**去极点论文**（原件 `history/audit_thirty-sources/originals/polefree-weil-ground-state.md`）

| 旧编号 | 标签 | 式号的对应与备注 |
|---|---|---|
| 定理 1.1 | `PF-GROUND` | 解析部分即 `PF-REALIZE` |
| §1、§3.1 | (1.2)、`PF-POLE` (1) | 源文 (2)–(3) 的 $\Psi$、$\Psi^\circ$ 对应 (1.2) 的全型与去极点型；(13)–(14) 是极点项的对数形式 |
| 命题 3.1 | `PF-POLE` (2)(3)；(3.1) 的 $A_\lambda=A^\circ_\lambda+\Pi$ | 源文 (15) 即 (2.3)；(16)–(17) 是 (1.1) 的系数向量写法；(18) 即 (3.1) 第二式；(20)–(21) 即 `PF-DIST-KERNEL` (3) |
| 命题 3.2 | `PF-REALIZE` | 只断言 form core；(25) 是紧预解的 Neumann 级数 |
| 命题 4.1 | `PF-LK` | 源文 (27) 即 (2.1)，(28) 与 (31) 即 (2.2) |
| 命题 4.2 | `PF-KILLED`、`PF-DECOMP` (2) | 源文 (36)–(37) 即 (2.4)，(39) 即 (4.1) 的对角形式 |
| 命题 4.3 | `PF-IRRED` | 源文只对 $\mathfrak a_\infty$；本文同时处理 $\mathcal E_\lambda$ |
| 推论 4.4 | `PF-IMPROVE` | 同上 |
| 命题 5.1 | `PF-PRIME`、`PF-DECOMP` (1)、(3.1) | 源文 (55) 即 `PF-PRIME` (2)，(59) 即 (3.1) 第一式 |
| 命题 5.2 | `PF-DYSON` | |
| 命题 6.1 | `PF-REFLECT` | |
| §6.2 | `PF-GROUND` 的证明 | |
| §7.1、§7.3 | `PF-SCOPE` | |
| §7.2 | `PF-NONCONV` | 包内无数据 |
| 附录 A 定理 A.1 | `PF-DIST` | 源文 (86)–(87) 即 $\mathbf Q^\circ$ 与 (8.2)；源文 $V_n=\kappa_\lambda U_n$ 与本文 $V_n=\sigma U_n$ 是同一组向量的两种模型 |
| 引理 A.2 | `PF-DIST-TRANSPORT` | 源文 (88) 即 (8.3) |
| 引理 A.3 | `PF-DIST-KERNEL` | 源文 (89)–(90) 即 `PF-DIST-KERNEL` (1) 与 (8.4) |
| 引理 A.4 | `PF-DIST-ORDER` | 源文 (91) 即 (8.5)；常数 $C_\lambda$ 改记 $M_{\mathcal D}$ |
| 注 A.5 | `PF-DIST-EXPLICIT` | (8.6)；本文补了极点密度 $2\cosh\frac y2$ |
| 注 A.6 | `PF-DIST-SHIFT` | |
| 推论 A.7 | `PF-REALZEROS` | 改用 `RZ-C`（审计 CV-12） |
| 注 A.8 | `PF-SCOPE` (2) | |

**否定性报告**（原件 `history/audit_thirty-sources/originals/appendix-a-dirichlet-obstruction-report.md`）

| 旧编号 | 标签 | 备注 |
|---|---|---|
| 引理 2.1，式 (2.1)–(2.2) | `PF-DECOMP` (3)，(2.6)–(2.7) | 报告的 $\mathfrak e_\lambda$、$c_{D,\lambda}$ 即本文的 $\mathcal E_\lambda$、$C_\lambda$ |
| 引理 2.2 | `PF-SHIFTED` | |
| 注 2.3 | §2.4 末的注 | `RH-1` 的 $c_\infty$ 取相反符号 |
| 定理 3.1，式 (3.1)–(3.2) | `PF-NONDIR`，(7.1)、(7.3) | 本文补闭式 (7.2) |
| 推论 3.2 | `PF-BOUNDS` (1) | 本文补 `PF-BOUNDS` (2) 的单调性 |
| 注 3.3 | `PF-KILLING`，(7.5) | 「$x=0$ 是最小值点」对原子部分不成立，论证不需要它 |
| §4 | §7.4、§11 | 谱底一列与变号点按 §11 改正 |
| 命题 5.1 | `PF-REGULAR`，(7.6) | 系数 $\pi$ 改为 $1$（审计 CV-19） |
| 命题 5.2 | `PF-CORE-INHERIT` (1)(2) | |
| 注 5.3 | `PF-CORE-INHERIT` (3) | |
| §6 的五条建议 | §7.3 末的注 | |

**语料自己的文件**

| 位置 | 标签 |
|---|---|
| `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 1、推论 1.1 | `PF-LK`、`PF-DECOMP`、`PF-SHIFTED` 的概率读法 |
| 同上，定理 2–3（宇称约化） | `PF-NO-ODD` 的结构原因 |
| 同上，定理 4 | `PF-GROUND`（§6 末注的路线 (b)） |
| 同上，定理 10 的 $k_\lambda$、定理 12 | `PF-KILLING` 的 (7.5)、`PF-DIST-EXPLICIT` 的极点密度 |
| `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` 定理 1 | `PF-LOGLAP` |
| 同上，定理 2 | `PF-LOGLAP-SCALING` |
| `route-a/legacy/attempts/finite/sector-monotonicity.md` 引理 15 | `PF-BOUNDS` (2) 的论证 |

---

## 附录 B　重叠图

同一条数学内容在语料中出现在哪些地方、各自的编号、假设与记号的差别。「源文」指去极点论文，「报告」指否定性报告，两者的原件都在 `98-SOURCES/originals/`。

| 标签 | 源文 | 报告 | 语料 attempt | 索引记录 | 假设与记号的差别 |
|---|---|---|---|---|---|
| `PF-LK` | 命题 4.1 | §2 | `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 1，推论 1.1 | `A-LEVY-DIRICHLET` `THM` | 语料把密度写作 $w(\tau)=\frac{e^{\lvert\tau\rvert/2}}{2\lvert\sinh\tau\rvert}$、Lévy 测度写作 $\mu_\lambda$；§A.1.2 的 $b_k$ 即 $s_k$ |
| `PF-POLE` | 命题 3.1 | — | `route-a/legacy/attempts/object/levy-dirichlet-form.md`（$P$、$N$） | `CCM25-L4.1` `THM`、`A-BLIND-HYPERPLANE` `THM`、`CC21-L2.7` `THM` | 源文把极点算子记作 $P_\lambda$，与本文的偶向量 $P$ 同名；语料的奇向量 $N$ 即本文的 $N_\flat$ |
| `PF-PRIME`、`PF-DECOMP` | 命题 4.2、5.1 | 引理 2.1 | `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 1 | `A-LEVY-DIRICHLET` `THM` | ⚠️ $B_\lambda$ 一名三义（审计 CV-14c）：源文的 $B_\lambda$ 只含素数幂、保序正；对数 Laplace 文件的 $B_\lambda$ 含阿基米德余项，素数以负号进入；完备化 $\zeta$ 一文与 `RH-1` 的 $B_\lambda$ 指极点（边界）项。⚠️ $c_\infty$ 的符号：`RH-1` 与完备化 $\zeta$ 一文取 $\log\pi-\psi(\frac14)>0$。移位常数：本文与 §A.1.1 写 $C_\lambda$，报告写 $c_{D,\lambda}$ |
| `PF-REALIZE` | 命题 3.2 | — | — | `CCM25-P3.3` `THM`、`CCM25-T3.6` `THM`、`CC21-P2.1` `THM` | 只到 form core；`CC21` 引理 2.2 是完整写出的第二来源 |
| `PF-KILLED`、`PF-SHIFTED` | 命题 4.2 | 引理 2.2 | `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 1、4 | — | 源文只把 $\mathfrak a_\infty$ 称作 Dirichlet 型；$\mathcal E_\lambda$ 一名两义（审计 CV-25） |
| `PF-IRRED`、`PF-IMPROVE`、`PF-DYSON` | 命题 4.3、推论 4.4、命题 5.2 | — | `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 4；`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §4.1 | `A-PF-WEAK-VARIANT` `THM` 的 note | 语料的不可约性论证用 FOT11 引理 1.6.1（不变集的型刻画）与正的试验函数；源文与本文用预解式与 (4.3)，不需要该引理 |
| `PF-REFLECT`、`PF-GROUND` | 命题 6.1、定理 1.1 | — | `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 4 | `A-PF-WEAK-VARIANT` `THM`、`A-PF-FARIS-IN-CORPUS` `THM`（`UNVER-LIT-PERRON-FROBENIUS` `CLOSED`） | 记录断言两条定性事实（单重、正基态），紧预解列为前提；本文把它们一并证明。PDF 手稿 §6 的 Lie–Trotter 路线未核 |
| `PF-SECTOR`、`PF-NO-ODD` | — | — | A.3 层各文件的 (H4)；`route-a/legacy/attempts/limit/scaling-variation-sign-formula.md` 的 (H13) | `A-GAP-CRITERION-INFDIM`、`A-RANK-ONE-MULTIPLICITY`、`A-SCALING-VARIATION` | 奇扇区没有 Perron–Frobenius（审计 CV-6）：凡需要 $\mu_1^{-}$ 单重的论证（如 (H13)）须另证 |
| `PF-NONDIR`、`PF-BOUNDS`、`PF-KILLING` | — | 定理 3.1、推论 3.2、注 3.3 | `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 10（$k_\lambda$） | `A-SECTOR-MONOTONE` `THM`（单调性论证） | 报告的中心化区间写 $I_L$，本文写 $I$ |
| `PF-REGULAR`、`PF-CORE-INHERIT` | — | 命题 5.1–5.2、注 5.3 | — | — | 报告称之为 `RH-1` 附录 A 的迁移；系数 $\pi\to1$（审计 CV-19） |
| `PF-DIST` 一组、`PF-REALZEROS` | 附录 A（编者新增） | — | — | `CvS25-P4.1` `THM`、`CvS25-T6.1` `THM-COND`（前提不满足，未用） | 审计 CV-12；源文的 $\mathcal E_\lambda$ 指三角多项式空间（本文 $E_\infty$）；非中心化模型 |
| `PF-LOGLAP`、`PF-LOGLAP-SCALING` | — | — | `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` 定理 1、2 | `A-LOGLAP-IDENTIFICATION` `THM`、`A-LOGLAP-SCALING` `THM`、`UNVER-LIT-CHENWETH-FORM` `CLOSED` | 酉 Fourier 约定；$B_\lambda$ 的符号见上 |
| `PF-NONCONV`、`PF-SCOPE` | §7 | — | — | `CvS25-ZETA-WARN` `WARN`、`CCM25-GAP1` `OPEN`、`Guo26-T1.1` `CONJ` | — |

**源包中未并入本文的文件**

| 原件 | 内容 | 处理 |
|---|---|---|
| `history/audit_thirty-sources/originals/real-zeros-simplicity.md` | `CvS25` 定理 5.6／6.1 去掉宇称假设的版本 | 另成一文 `route-a/papers/real-zeros-simplicity.md`（标签 `RZ-*`），本文引其 `RZ-C` |
| [truncated-semilocal-weil-ground-state.pdf（历史版本）](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/history/audit_thirty-sources/originals/truncated-semilocal-weil-ground-state.pdf)；2026-10-25 按用户决定删除当前副本 | 84 页手稿；定理 1.1 声称有限截断的偶单性 | 索引 `Guo26-T1.1` `CONJ`；作者说明第 7 章之后有错误 |
| `history/audit_thirty-sources/originals/e-map-properties.md` | 手稿 §4.2 的结构输入 (4.3) 与映射 $\mathcal E$ 的性质；定理 A′：在 $\mathcal W=M^{\rm pr}_\infty(D)$ 的定义下 (4.3) 为假，缺陷恰是秩二极点项 | 写进 `UNVER-GUO26-INPUT-43` 的结论，标明本语料未独立核验。定理 A′ 的缺陷项与本文的 $\Pi$ 是同一个极点项 |
| `history/audit_thirty-sources/originals/completed-zeta-phi-g.md` | 完备化 $\zeta$ 的符号侧 $F_\lambda$ 与 Fourier 侧 $\Phi$、$G$ | 不并入。⚠️ $c_\infty$ 取相反符号，$B_\lambda$ 指极点项（§0.3） |
| `history/audit_thirty-sources/originals/kato-temple-failure-cc-model.md` | CC 模型下 Kato–Temple／Davis–Kahan 估计失效的机理 | 不并入。⚠️ 它把 CC 模型的谱写成 $0\le\mu_0\le\mu_1\le\cdots$，即假定截面矩阵半正定；对一切 $\lambda$ 的这种非负性等价于 RH（`CCM24-PN` `THM-COND`：前提是显式公式与 Weil 的正性判据），所以它的分析以 RH 的等价物为输入，只对所算的具体实例成立（审计 CV-20）。文中调用的诊断脚本不在源包内 |
| `history/audit_thirty-sources/originals/notation.md` | 源包共用的记号、文献键与状态标签 | 不并入。文献键：源包的 [CC21] 是语料的 `CC20`，[CC23] 是语料的 `CC21`；记号以本文 §0.3 为准 |

