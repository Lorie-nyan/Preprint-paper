---
rev: 10
route: A
area: limit
records: [A-EXCESS-ONE, A-FF-A1-VERDICT, A-FF-FALSIFICATION, A-FF-MARKOV-WINDOW, A-FF-ODD-BRANCH, A-FF-PARITY, A-FF-RANK-LAW, A-FF-SUBCRITICAL-NUM, A-FF-TRANSPORT, BLOCKED-A-GEOMETRY-A1]
supersedes: []
outcome: [REFUTED, ADVANCE]
summary: 把 A1 搬到函数域 $C/\mathbb F_q$（原子是闭点，没有阿基米德项）：$W_n$ 是有限 Toeplitz、符号为 $2g$ 个 Dirac，$\operatorname{rank}W_n=\min(\delta,2n+1)$，三区制完全判定——$n>n_*$ 时谱底为 $0$、两个宇称同时达到，故 A1(ii) 与 A1★ 为假，而 RH for $C$ 是定理（`A-FF-A1-VERDICT`、`A-FF-TRANSPORT`、`A-FF-RANK-LAW`、`A-FF-PARITY`、`A-FF-ODD-BRANCH`、`A-FF-MARKOV-WINDOW`）；几何不为 A1 供给独立输入（`BLOCKED-A-GEOMETRY-A1`，辖域只针对 A1）。正面收获：第二族控制对象（`A-FF-FALSIFICATION`：A1 的证明必须本质使用 $\nu_\infty>0$ 处处）与「余一」形状（`A-EXCESS-ONE`，未通过 `Q-CONTROL`）；数值 `A-FF-SUBCRITICAL-NUM`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：显式公式／闭点原子的完整函数域字典；临界窗基态 Laurent 多项式与 zeta 分子的逐系数识别及可分性条件；2162 条曲线、11560 个实例的扫描与独立复跑；Markov／塑性数窗口及正面余一机制的独立状态 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# E6：把 A1 搬到函数域

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-EXCESS-ONE` `HEUR`
> - `A-FF-A1-VERDICT` `THM`
> - `A-FF-FALSIFICATION` `WARN`
> - `A-FF-MARKOV-WINDOW` `NUM`
> - `A-FF-ODD-BRANCH` `THM`
> - `A-FF-PARITY` `THM`
> - `A-FF-RANK-LAW` `THM`
> - `A-FF-SUBCRITICAL-NUM` `NUM`
> - `A-FF-TRANSPORT` `THM`
> - `BLOCKED-A-GEOMETRY-A1` `WARN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §0 (1) 的末两句（「A1(i) 与 A1(ii) **一起**失败」「实测 $4344/4344$ 例无一例外」）：$n>n_*$ 时谱底在两扇区同时达到，A1(ii) 与 A1★ 恒假；A1(i)（偶扇区谱底单重）只在 $\varepsilon=-1$、$n=n_*+1$ 处为真（核的偶部维数 $n-n_*=1$），其余处处为假。§3.2 的样本（$2162$ 条曲线，$0\le n\le g+2$）中 $n>n_*$ 共 $4344$ 例：A1(ii) 与 A1★ 全假，A1(i) 真 $1$ 例，即 $y^{2}=x^{5}+4x/\mathbb F_5$ 的 $n=2$（样本中唯一的 $\varepsilon=-1$ 曲线）。复算：`route-a/legacy/attempts/limit/function-field-transport--e6-recheck.out.txt` [1]。
> - §0 (2)（「在临界窗口 $n=n_*$ 上 A1★ 恰好成立」与「$W_n\succeq0$ $\iff$ RH for $C$（Weil 判据）」）：临界窗口上 A1★ 成立当且仅当 $\varepsilon=+1$（定理 FF-3）；基态的 Fourier 变换是 $\zeta_C$ 的分子要求 $P$ 可分（§2 推论）。Weil 判据是「$W_n\succeq0$ 对一切 $n$」$\iff$ RH for $C$，单个 $n$ 上的正性一般不蕴含 RH（$W_0=(2g)$ 恒正定）；这里用到的只是 RH for $C$ $\Rightarrow W_{n_*}\succeq0$。
> - §1.3 的第三处结构性差异（「$W_n\succeq0\iff\lvert z_j\rvert=1\iff$ RH for $C$」）：等价链带量词：「$W_n\succeq0$ 对一切 $n$」$\iff$「$\lvert z_j\rvert=1$ 对一切 $j$」$\iff$ RH for $C$；单个 $n$ 上的正性一般不够（$W_0=(2g)$ 恒正定）。
> - §2 定理 FF-2、FF-3 的辖域，与 §6「已知边界」中「定理 FF-1/2/3 **不依赖**这一限制」一句：定理 FF-2、FF-3 要求 $\delta$ 为偶数，即 $\pm\sqrt q$ 同为或同不为逆根；$q$ 非平方时自动成立（$\pm\sqrt q$ 在 $\mathbb Q$ 上共轭），本文件的样本 $q\in\{3,5,7,11\}$ 都在其内。$q$ 为平方时 $\delta$ 可为奇数：$y^{2}=x^{5}+4x$ 看作 $\mathbb F_{25}$ 上的曲线，$P=(1-5T)^{4}$，$\delta=1$，$n_*$ 不是整数，没有 $n=n_*$ 这一区制；$\ker W_n$ 的偶部与奇部维数都是 $n$，$n=1$ 处 A1(i) 真、A1(ii) 假。索引按此写于 `A-FF-PARITY` `THM` 与 `A-FF-A1-VERDICT` `THM` 的前提。复算：`route-a/legacy/attempts/limit/function-field-transport--e6-recheck.out.txt` [6]。
> - §2 定理 FF-3 表的 $n>n_*$ 一行（「偶部维数 $n-n_*+1\ge2$、奇部 $n-n_*\ge1$」，A1(i) 列「**假**」）：核的偶部维数是 $n-n_*+\frac{1+\varepsilon}{2}$、奇部 $n-n_*+\frac{1-\varepsilon}{2}$（即证明中「$\varepsilon=-1$ 时两列互换」），故 A1(i) 列在 $\varepsilon=-1$、$n=n_*+1$ 处为真（偶部维数 $1$），其余处为假；A1(ii) 与 A1★ 两列恒假。索引按此写于 `A-FF-A1-VERDICT` `THM`。
> - §2 定理 FF-3 表的 $n=n_*$ 一行（A1(i) 列「**真**」）：$\varepsilon=+1$ 时偶扇区谱底是单重的 $0$，A1(i) 真是定理；$\varepsilon=-1$ 时核是奇的，偶扇区谱底 $>0$，它的单重性不由定理 FF-1、FF-2 决定。$y^{2}=x^{5}+4x/\mathbb F_5$、$n=1$ 上偶块的谱是 $\{4,8\}$，A1(i) 为真，这是数值事实。
> - §3.2 表的 $n>n_*$ 一行（A1(i) 列 $0.0\%$）：A1(i) 为真 $1$ 例（$1/4344$）：$y^{2}=x^{5}+4x/\mathbb F_5$、$n=2$。`route-a/legacy/attempts/limit/function-field-transport.out.txt` 的 FF-2 段 $q=5,g=2$ 一行记为 $1\ (0.1\%)$，合计行舍成 $0.0\%$。本表按 $0\le n\le g+2$ 计数（$g=3$ 时不到 $n=2g$）；其余各格逐格复现。复算：`route-a/legacy/attempts/limit/function-field-transport--e6-recheck.out.txt` [1]。
> - §3.5 表中核对 $n>n_*$ 区制的一行：该行只核谱底重数 $2(n-n_*)+1$、两宇称同时达到与 A1★ 为假，不核 A1(i)。同一样本（$1662$ 条曲线）中 A1(i) 在 $y^{2}=x^{5}+4x/\mathbb F_5$、$n=2$ 处为真，与定理 FF-3 的 $\varepsilon=-1$ 情形一致。
> - §5 登记表的 `A-FF-MARKOV-WINDOW` 一行（「$16\%$–$32\%$」）：$16\%$–$32\%$ 是 §3.4 四族的范围；加上 §3.5 复跑的 $q=11,g=2$（$21.6\%$）与 $q=5,g=3$（$5.3\%$），六族（$1662$ 条曲线）的范围是 $5\%$–$32\%$，`A-FF-MARKOV-WINDOW` `NUM` 按六族登记。复算：`route-a/legacy/attempts/limit/function-field-transport--e6-recheck.out.txt` [2]。
> - §4.2 首段（「其中 $\succeq0$ **就是** RH for $C$」）：$W_{n_*}\succeq0$ 由 RH for $C$ 推出；Weil 判据是「$W_n\succeq0$ 对一切 $n$」$\iff$ RH for $C$。$n=n_*$ 处 A1★ 另需 $\varepsilon=+1$（定理 FF-3）。
> - §4.5 首段的维数式与「A1★ $\iff$ 这个差 $=1$」：维数式 $\dim\ker W_n=(2n+1)-\delta$ 只在 $n\ge n_*$ 成立（$n<n_*$ 时核为零，而 A1★ 可以成立：`A-FF-SUBCRITICAL-NUM`）；$n\ge n_*$ 时 A1★ $\iff$（这个差 $=1$ 且 $\varepsilon=+1$）：$n=n_*$ 处差恒为 1，A1★ 还要求 $\varepsilon=+1$（定理 FF-3）。反例 $y^{2}=x^{5}+4x/\mathbb F_5$：$\delta=2$，$n_*=1$，$\varepsilon=-1$，$W_1$ 的核由奇向量 $(1,0,-1)$ 张成，差为 1 而 A1★ 为假（`route-a/legacy/attempts/limit/function-field-transport--e6-recheck.out.txt` 的 $n=n_*$ 一行）。记录 `A-EXCESS-ONE` 按此写。

**GOAL** `A1`（`CCM25-GAP1`）· **类型** 实验报告（历史记录定位文件 §5 的 E6）
**对象** 光滑射影几何不可约曲线 $C/\mathbb F_q$，亏格 $g$；显式公式的原子是闭点，**无 archimedean 项**
**脚本** `route-a/legacy/attempts/limit/function-field-transport--a1test.py`（库）· `route-a/legacy/attempts/limit/function-field-transport--ffverify.py`（并入时新写的复核驱动）；算术模块见 §6；输出 `route-a/legacy/attempts/limit/function-field-transport.out.txt` 与 `route-a/legacy/attempts/limit/function-field-transport--verify.out.txt`
**规模** $2162$ 条 squarefree 曲线（$q\in\{3,5,7,11\}$，$g\in\{2,3\}$），$11560$ 个 $(\text{曲线},n)$ 实例

---

## 0. 三句话

> **(1) A1 在函数域上是假的——而且是在纲领需要的那个极限里假的。** 设 $\delta$ 为 $\zeta_C$ 的**相异**零点个数（$P$ 可分时 $\delta=2g$），$n_*:=\delta/2$。则对一切 $n>n_*$（即 $\lambda=q^{n}>q^{n_*}$），$W_n$ 的谱底是 $0$，重数恰为 $2(n-n_*)+1\ge3$，且**偶、奇两个扇区同时达到**——A1(i) 与 A1(ii) **一起**失败。实测 $4344/4344$ 例无一例外。而 RH 对 $C$ 是定理。
>
> **(2) 在临界窗口 $n=n_*$ 上 A1★ 恰好成立，但它在 Weil 正性的下游。** 那里 $\dim\ker W_{n_*}=1$，基态的 Fourier 变换**就是** $\zeta_C$ 的分子 $P$（逐系数、已验证到 $10^{-17}$），其零点全实即 RH for $C$。但这整套推理以 $W_n\succeq0$ 为输入，而 $W_n\succeq0$ $\iff$ RH for $C$（Weil 判据）。**几何在这里供给的是正性，A1 只是正性之后的维数计数。**
>
> **(3) ⟹ 历史记录 §5 的「整体域缝隙」仍然是空的。** 不存在一条「只对整体域成立、对 Beurling 不成立」的几何性质可以搬运来证 A1：在真正的整体域（函数域）上 A1 本身就是假的。**几何对 A1 出局。** 但换来两样正面的东西：一个**新的必失检验点**（§4.4）与 A1 的**「余一」形状**（§4.5）。

---

## 1. 字典

### 1.1 对象替换表

| | 数域 $\mathbb Q$（`CCM25` 设定） | 函数域 $C/\mathbb F_q$ |
|---|---|---|
| 模群 $\lvert C_K\rvert$ | $\mathbb R^{*}_{+}$（**连续**） | $q^{\mathbb Z}$（**离散**） |
| Haar 测度 | $d^{*}u=du/u$ | 计数测度 |
| 窗口 | $I_\lambda=[\lambda^{-1},\lambda]$ | $\{q^{k}:\lvert k\rvert\le n\}$，$\lambda=q^{n}$ |
| Hilbert 空间 | $L^{2}(I_\lambda,d^{*}u)$，**无穷维** | $\mathcal H_n=\ell^{2}(\{-n..n\})$，**维数 $2n+1$** |
| 对数坐标 | $x=\log u\in[-a,a]$，$a=\log\lambda$ | $k\log q$，$\lvert k\rvert\le n$ |
| 素数原子 | $\ell=\log m$，权 $\Lambda(m)m^{-1/2}$，$m\le\lambda^{2}$ | $\ell=k\log q$，权 $c_k=N_kq^{-k/2}$，$k\le2n$ |
| archimedean | Lévy 密度 $\nu_\infty(\tau)>0$ **处处** ＋ 常数 $c_\infty$ | **没有**；只剩对角常数 $S_0=2g$ |
| 极点项 | 秩二，核 $2\cosh\frac\tau2$ | 同：$q^{\lvert r\rvert/2}+q^{-\lvert r\rvert/2}$ |
| 宇称对合 | $u\mapsto u^{-1}$ | $k\mapsto-k$ |
| 零点个数 | 无穷（$N(T)\sim\frac{T}{2\pi}\log\frac{T}{2\pi e}$） | **每周期恰 $2g$ 个** |
| Weil 正性 | $\iff$ RH（`CCM07-P6.2`，未证） | $\iff$ RH for $C$（**Weil 定理，已证**） |

⚠️ **第一处结构性差异**：函数域的模群离散 $\Rightarrow$ **$\mathcal H_n$ 有限维**。于是「有限 $N$ 截断 vs 无穷维」这个历史记录全部工作所在的区分，在函数域上**根本不存在**：$N$ 与窗口参数 $n$ 是同一个参数。⟹ **E6 无法检验归约链的第 1、3 步**，只能检验 A1 的**内容**（谱底的单性与宇称）。

### 1.2 显式公式（五行）

$\log Z_C(T)=\sum_{k\ge1}\frac{N_k}{k}T^{k}$ 与 $Z_C(T)=\dfrac{\prod_{j=1}^{2g}(1-\alpha_jT)}{(1-T)(1-qT)}$ 给出 $N_k=q^{k}+1-\sum_j\alpha_j^{k}$，即（除以 $q^{k/2}$，记 $z_j:=\alpha_j/\sqrt q$）

$$\boxed{\ S_r:=\sum_{j=1}^{2g}z_j^{\,r}=\underbrace{\bigl(q^{r/2}+q^{-r/2}\bigr)}_{\text{极点项 }2\cosh\frac{r\log q}{2}}-\underbrace{N_r\,q^{-r/2}}_{\text{素数项}},\qquad r\ge1;\qquad S_0=2g.\ }$$

这**就是**显式公式：左端零点侧，右端 = 极点 − 素数，**没有 archimedean 项**。

> **注（$\mathbb F_1$ 侧的读法）** 把 $r=0$ 代入右端要求 $N_0=2-2g=\chi(C)=-\deg K_C$。即：**数域的 archimedean 常数 $c_\infty$ 在函数域上塌缩成一个整数 $2-2g$。** 这是 Connes–Consani 的 $\mathbb F_1$ 图景的一个具体刻度，形式观察，不承重。

### 1.3 $W_n$ 是有限 Toeplitz 矩阵，符号是 $2g$ 个 Dirac

Weil 二次型（零点侧）$W(f,g)=\sum_{j}\overline{\hat f(\theta_j)}\hat g(\theta_j)$，$\hat f(\theta)=\sum_kf_ke^{ik\theta}$，在标准基下

$$W_n[k,m]=S_{m-k}=S_{\lvert m-k\rvert}\quad(\text{$S$ 为偶})\qquad\Longrightarrow\qquad W_n\ \text{是实对称 Toeplitz 矩阵},$$

其符号是圆上的**原子测度** $\mu=\sum_{j=1}^{2g}\delta_{\theta_j}$。等价地 $W_n=V^{*}MV$，$V$ 是相异 $z_j$ 的 $\delta\times(2n+1)$ Vandermonde 矩阵，$M=\operatorname{diag}(\text{重数})\succ0$。

⚠️ **第二处结构性差异**：这**正是** `CvS25` §1 出发的 Carathéodory–Fejér 情形（`CvS25-C1.1`），也正是 Hallouin–Perret 用半正定 Toeplitz 矩阵处理函数域点数上界的对象。数域的 $QW_\lambda$ 只是「型 (5.2)」；函数域的 $W_n$ 是**真正的有限 Toeplitz**，且其符号是**有限原子**的。

⚠️ **第三处结构性差异**：$W_n\succeq0\iff\lvert z_j\rvert=1\iff$ RH for $C$。**矩阵 $W_n$ 本身由点数 $\{N_r\}$ 无条件定义**，正性才是 RH。

---

## 2. 结构定理

以下 $\delta:=\#\{\text{相异 }z_j\}=\deg\bigl(P/\gcd(P,P')\bigr)$（精确有理数计算），$n_*:=\delta/2$，
$Q_{\mathrm{red}}(z):=\prod_{\text{相异}}(z-z_j)$，$\varepsilon:=\prod_{\text{相异}}z_j\in\{\pm1\}$。

> **定理 FF-1（秩律）**`THM`　设 RH for $C$（Weil 定理）。则
> $$\operatorname{rank}W_n=\min(\delta,\,2n+1),\qquad \dim\ker W_n=\max(0,\,2n+1-\delta),$$
> 且 $\ker W_n=\bigl\{\,z^{-n_*}Q_{\mathrm{red}}(z)\,h(z)\ :\ h\ \text{窗口 }[-(n-n_*),n-n_*]\ \text{的 Laurent 多项式}\bigr\}$。

*证明.* $W_n=V^{*}MV$，$V$ 的行由相异 $z_j$ 给出，Vandermonde 故 $\operatorname{rank}V=\min(\delta,2n+1)$；$M\succ0$。核即 $\{f:\hat f(z_j)=0\ \forall j\}$，而窗口 $[-n,n]$ 的 Laurent 多项式在 $\delta$ 个点全消 $\iff$ 被 $Q_{\mathrm{red}}$ 整除。$\square$

> **定理 FF-2（宇称）**`THM`　$\{z_j\}$ 在 $z\mapsto1/z$ 下稳定（函数方程，**不需要 RH**），故 $Q_{\mathrm{red}}$ 反回文，$\phi(z):=z^{-n_*}Q_{\mathrm{red}}(z)$ 满足
> $$\phi(1/z)=\varepsilon\,\phi(z),\qquad \varepsilon=\prod_{\text{相异}}z_j=(-1)^{\#\{j\,:\,z_j=-1\}}\in\{\pm1\}.$$
> 特别地 $\varepsilon=-1\iff-\sqrt q$ 是 $\zeta_C$ 的逆根。$P$ 可分时 $\prod_{j}z_j=q^{-g}\prod_j\alpha_j=1$，故 $\varepsilon=+1$，$\phi$ **偶**。

*证明.* $z^{\delta}Q_{\mathrm{red}}(1/z)=\prod(1-z_jz)=\bigl(\prod(-z_j)\bigr)Q_{\mathrm{red}}(z)=(-1)^{\delta}\varepsilon\,Q_{\mathrm{red}}(z)$，$\delta$ 偶。配对 $\{z,1/z\}$ 乘积为 $1$，自配对点 $z=1$ 贡献 $+1$、$z=-1$ 贡献 $-1$。$\square$

> **定理 FF-3（A1 的完全判定）**`THM`　
>
> | 区制 | $\dim\ker W_n$ | 谱底 | A1(i) | A1(ii) | A1★ |
> |---|---|---|---|---|---|
> | $n>n_*$ | $2(n-n_*)+1\ \ge3$ | $0$，偶部维数 $n-n_*+1\ge2$、奇部 $n-n_*\ge1$ | **假** | **假** | **假** |
> | $n=n_*$ | $1$ | $0$，单，宇称 $=\varepsilon$ | **真** | $\varepsilon=+1$ | $\iff\varepsilon=+1$ |
> | $n<n_*$ | $0$ | $\epsilon_1,\epsilon_2>0$ | 非平凡 | 非平凡 | **可真可假** |

*证明.* 由 FF-1、FF-2：$n>n_*$ 时核 $=\phi\cdot\{h\}$，$\gamma$ 作用等同于作用在 $h$ 上，偶／奇维数如表（$\varepsilon=-1$ 时两列互换）。$n=n_*$ 时核由 $\phi$ 张成。$\square$

**推论（$\lambda\to\infty$）** 固定曲线时 $\lambda=q^{n}\to\infty$ 迫使 $n>n_*$，故 **A1 对一切大 $\lambda$ 为假，失败重数线性发散**。

**推论（临界窗口）** 若 $P$ 可分（$\delta=2g$，$\varepsilon=+1$），则在 $n=n_*=g$ 处 A1★ 成立，且基态显式为
$$\xi_k=p_{\,g-k}\;q^{-(g-k)/2},\qquad k=-g,\dots,g\qquad(P=\textstyle\sum_ip_iT^{i}),$$
其 Fourier 变换 $\hat\xi(\theta)=\xi(e^{i\theta})$ 的零点**恰好**是 $\zeta_C$ 的零点。⟹ `CCM25` 的「基态的 Fourier 变换 $=$ 完备化 zeta」在函数域的临界窗口上**逐字成立**，而「其零点全实」就是 RH for $C$，由 `CvS25-C1.1`（Carathéodory–Fejér）从 $W_g\succeq0$ 且余秩 $1$ 得出。

---

## 3. 数值验证

### 3.1 FF-1：逐条曲线的结构表（节选）

$y^{2}=x^{5}+x^{4}+x^{3}+x$，$/\mathbb F_3$，$g=2$，$N_1,N_2=6,10$，$P=[1,2,2,6,9]$，$\delta=4$：

| $n$ | $\lambda^{2}$ | $\dim$ | $\operatorname{rank}$ | $\min(\delta,\dim)$ | $\dim\ker$ | $\epsilon_1$（偶） | $\epsilon_2$（奇） | 重数 | 宇称 | A1★ |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | $1$ | 1 | 1 | 1 | 0 | $4.0000$ | — | 1 | 偶 | 真 |
| 1 | $9$ | 3 | 3 | 3 | 0 | $2.3670$ | $4.0000$ | 1 | 偶 | 真 |
| **2** | $81$ | 5 | 4 | 4 | **1** | $2.2\cdot10^{-16}$ | $2.2222$ | **1** | **偶** | **真** |
| 3 | $729$ | 7 | 4 | 4 | **3** | $\sim10^{-16}$ | $\sim10^{-15}$ | **3** | 两者 | **假** |
| 4 | $6561$ | 9 | 4 | 4 | **5** | $\sim10^{-16}$ | $\sim10^{-16}$ | **5** | 两者 | **假** |

基态预测式核验：$\lVert W_g\xi\rVert/(\lVert W_g\rVert\lVert\xi\rVert)=3.2\times10^{-17}$，$\lVert\xi-\gamma\xi\rVert/\lVert\xi\rVert=1.4\times10^{-16}$。

$g=3$ 的一条曲线（$y^{2}=x^{7}+x+2$，$/\mathbb F_3$，$P=1-6T^{3}+27T^{6}$）另外显示：$n=1$ 处 $W_1=6I_3$（重数 $3$），$n=2$ 处 $\epsilon_1=\epsilon_2$（重数 $2$）——**$n<n_*$ 的失败是真实存在的**，机制是零点集的额外对称（此处 $P\in\mathbb Z[T^{3}]$）。

### 3.2 FF-2：全扫描（$2162$ 条曲线，$11560$ 个实例）

秩律 $\operatorname{rank}W_n=\min(\delta,2n+1)$ 在**每一个** $(\text{曲线},n)$ 上逐点核验通过。

| 区制 | 实例数 | A1(i) | A1(ii) | A1★ |
|---|---|---|---|---|
| $n<n_*$ | $5054$ | $98.4\%$ | $87.8\%$ | $\mathbf{87.8\%}$ |
| $n=n_*$ | $2162$ | $100.0\%$ | $100.0\%$ | $\mathbf{100.0\%}$ |
| $n>n_*$ | $4344$ | $0.0\%$ | $0.0\%$ | $\mathbf{0.0\%}$ |

分曲线族：$q=3,g=2$（$162$ 条，$\delta=4$ 全可分）；$q=5,g=2$（$600$，$99.2\%$ 可分）；$q=7,g=2$（$400$，$98.2\%$）；$q=11,g=2$（$250$，$98.0\%$）；$q=3,g=3$（$600$，$99.7\%$）；$q=5,g=3$（$150$，$99.3\%$）。

### 3.3 FF-3：奇分支的一个**真算术**实例 ★

$y^{2}=x^{5}+4x$ 于 $\mathbb F_5$：$N_1=N_2=6$，$P=1-10T^{2}+25T^{4}=(1-5T^{2})^{2}$，$\alpha=\pm\sqrt5$，$z=\pm1$，$\delta=2$，$n_*=1$，$\varepsilon=-1$。

$$W_1=\begin{pmatrix}4&0&4\\0&4&0\\4&0&4\end{pmatrix},\qquad \operatorname{Sp}=\{0,4,8\},\qquad \xi=(-1,0,1)^{\mathsf T}\ \textbf{（奇）}.$$

- 谱底 $0$ **单**（A1(i) 真），但在**奇扇区**（A1(ii) 假）；
- $c_\eta=\langle\delta_N,\xi\rangle=\sum_k\xi_k=0$ **精确为零** $\Longrightarrow$ `CCM25-T5.10` 的构造 $D_{\log}^{\lambda,N}-\lvert D_{\log}^{\lambda}\xi\rangle\langle\delta_N\rvert$ **写不出来**；
- 但 $\hat\xi(\theta)\propto\sin\theta$，零点 $\theta\in\{0,\pi\}$ **全实**，且**正是** $\zeta_C$ 的零点（$z=\pm1$）。

> ⟹ **这是 `CvS25-NOPARITY-COSTS`（定理 D）的一个精确的、算术的实例**：去掉偶性保住了**结论**（零点全实），丢掉了**机制**（谱实现）。此前该分支只有 Beurling 控制对象的例子；现在它有一条**真曲线**。

### 3.4 FF-4：Markov／「塑性数」窗口

函数域的 Metzler 条件（$e^{-tW_n}$ 保正的必要条件 $W_n[k,m]\le0$，$k\ne m$）恰是
$$S_r\le0\ \ (1\le r\le2n)\iff \sum_j\alpha_j^{r}\le0\iff \boxed{N_r\ \ge\ q^{r}+1}\ \ (1\le r\le 2n),$$
即「**曲线在窗口内的每一层都比 $\mathbb P^{1}$ 点多**」。记满足此条件的最大 $n$ 为 $n_{\mathrm{met}}$。实测：

| 族 | 曲线数 | $n_{\mathrm{met}}\ge n_*$ 的比例 |
|---|---|---|
| $q=3,g=2$ | 162 | $31.5\%$ |
| $q=5,g=2$ | 400 | $31.0\%$ |
| $q=7,g=2$ | 300 | $29.0\%$ |
| $q=3,g=3$ | 400 | $16.2\%$ |

⟹ **Perron–Frobenius 型窗口在多数曲线上够不到临界窗口**，与数域的塑性数窗口（$\lambda^{2}\le\rho=1.3247$，远小于关心的范围）**定性相同**。这是两侧唯一一条正面的类比。

---

### 3.5 并入本语料时的独立复跑 ⭐

原报告的四段驱动没有随包送到（随包的是库与合并输出）。并入时另写 `route-a/legacy/attempts/limit/function-field-transport--ffverify.py`，
用同一个库、同一批算术模块，但**独立的驱动逻辑**重跑承重断言。样本取 §3.4 的族规模（$1662$ 条曲线、$8842$ 个实例）：

| 检验 | 内容 | 实例数 | 违例 |
|---|---|---|---|
| **V1** | 秩律 $\operatorname{rank}W_n=\min(\delta,2n+1)$（定理 FF-1） | $8842$ | $\mathbf 0$ |
| **V3>** | $n>n_*$：$\dim\ker=\operatorname{mult}=2(n-n_*)+1$，**两个宇称同时达到**，A1★ 假（定理 FF-3 第一行） | $3324$ | $\mathbf 0$ |
| **V3=** | $n=n_*$：$\dim\ker=1$、谱底单、A1★ $\iff\varepsilon=+1$（定理 FF-3 第二行） | $1662$ | $\mathbf 0$ |
| **V4** | 基态预测式 $\xi_k=p_{g-k}q^{-(g-k)/2}$ 张成 $\ker W_g$（残差与宇称偏差均 $<10^{-12}$） | $1644$ 条可分曲线 | $\mathbf 0$ |
| **V5** | 奇分支实例 $y^{2}=x^{5}+4x/\mathbb F_5$：$W_1$、谱 $\{0,4,8\}$、$\xi=(-1,0,1)$、$c_\eta=0$ | $1$ | $\mathbf 0$ |
| **V6** | Metzler 窗口比例（§3.4） | $6$ 族 | 见下 |

**V6 与 §3.4 的对照**：$q=3,g=2$ 的 $31.5\%$、$q=5,g=2$ 的 $31.0\%$、$q=7,g=2$ 的 $29.0\%$、$q=3,g=3$ 的 $16.2\%$
**四行逐位相符**；新增两行 $q=11,g=2$ 的 $21.6\%$ 与 $q=5,g=3$ 的 $5.3\%$。可分率 $1644/1662$；
$\varepsilon=-1$（临界窗口上基态为奇）的曲线恰 $\mathbf 1$ 条，即 §3.3 的那一条。

⚠️ **两点未复跑的**：

1. §3.2 的三区制成功率百分比（$5054/2162/4344$ 实例）用的是**更大的样本**（$2162$ 条曲线），与 §3.4 的族规模不同——
 §3.2 与 §3.4 本来就是两次不同规模的扫描。本次复跑用 §3.4 的规模，故不重算 §3.2 的百分比；
 `A-FF-SUBCRITICAL-NUM` 沿用原报告的数值并在 `note` 里写明这一点。
2. §1.2 的 $\mathbb F_1$ 侧读法是形式观察，不承重，未验。

---

## 4. 判读

### 4.1 `CCM25` 机制在真整体域上于 $\lambda\to\infty$ 处崩溃

定理 FF-3 加推论：固定曲线时 A1 对一切 $\lambda>q^{n_*}$ 为假，重数 $\asymp2\log_q\lambda$。**而 RH for $C$ 是定理。** ⟹ **`CCM25` 的谱实现机制不是 RH 在函数域上为真的原因。** 这不否证数域的纲领，但它取消了一种常见的论证方式：「该机制在函数域上奏效，故它抓住了 RH 的本质」。**它在函数域上不奏效。**

⚠️ 公允的另一读法：固定曲线只有 $2g$ 个零点，而 $\zeta$ 有无穷多个；要模拟数域必须让 $g\to\infty$ **同时** $n\le n_*$。在对角线 $n=n_*=g\to\infty$ 上一切**完美成立**（定理 FF-3 第二行 ＋ §2 推论）。所以准确的结论是：

> **函数域的非退化类比只有一条对角线 $n=n_*$；在它之外纲领退化。数域的「窗口 $\lambda$ 自由增大」在函数域上没有对应物。**

### 4.2 临界窗口上 A1 成立，但它在 Weil 正性的下游

$n=n_*$ 处的全部内容是：$W_{n_*}\succeq0$ 且余秩 $1$。其中 $\succeq0$ **就是** RH for $C$（Weil 判据，`CCM07-P6.2` 的函数域实例），余秩 $1$ 是 $\dim-\delta=1$ 的维数计数。⟹

> **在函数域上 A1 不是一个独立输入，而是 Weil 正性的推论。** 想「用几何证 A1」的路线在这里退化为「用几何证 Weil 正性」——那正是 B 路线，不是 A 路线的缺口。

这与语料已有的判断一致：`route-b/legacy/attempts/geometry/compatible-complex-structure-refuted.md` 结论 4——「度量若不取自零点，它就是 Weil 正性本身……不是新工具」。

### 4.3 「整体域缝隙」判空 ⟹ 几何对 A1 出局

历史记录 §5 留下的唯一几何入口是：**存在只对整体域成立、对 Beurling 系统不成立的性质**。E6 的结论：

- 在真整体域（函数域）上，A1 本身**为假**（$n>n_*$）或**为正性的推论**（$n=n_*$）；
- 故不存在可搬运的「几何证明的 A1」。

> **登记 `BLOCKED-A-GEOMETRY-A1` `WARN`：几何不为 A1 供给独立输入。** 任何「把 A1 几何化」的提案，必须先说明它在 $n>n_*$ 处为什么**不**适用于函数域——否则它证明的是一个假命题。

⚠️ **辖域**：这条只针对 **A1**。几何对 B 路线（Weil 正性）的地位不受影响。

### 4.4 正面收获之一：一个新的必失检验点 ★

函数域**不是** `A-ARITHMETIC-DEPENDENT` 的可容许类 $\mathcal B_a$ 的成员（它的原子在格 $\log q\cdot\mathbb Z$ 上，且**完全没有** archimedean 项）。它是一个**不同方向**的形变，因此提供**独立于 Beurling 的**第二条必失检验：

> **检验 FF（必失）**：任何声称证明 A1 的论证，若其每一步在「Lévy 测度无连续部分、原子落在一个格上、零点集有限」的情形下仍然成立，则它在 $n>n_*$ 的函数域上证出假命题，**立即判否**。
>
> **等价的正面表述**：**A1 的任何正确证明必须本质使用 archimedean Lévy 密度 $\nu_\infty>0$ 处处**（或等价地，零点计数的无界性）。这是 E6 给出的唯一一条**结构性必要条件**。

这与历史记录 §4 的结论合流：那里指出缺的定理是关于**去极点算子**谱测度的非集中估计，而去极点算子正是由 $\nu_\infty$ ＋ 素数原子造出来的。**两条独立的线索都指向 $\nu_\infty$ 必须承重。**

### 4.5 正面收获之二：A1 的「余一」形状 `HEUR`

函数域上 A1 的全部内容是一个**精确的维数计数**：

$$\dim\ker W_n=\underbrace{(2n+1)}_{\text{窗口自由度}}-\underbrace{\delta}_{\text{窗口"看见"的零点数}},\qquad \text{A1★}\iff\text{这个差}=1 .$$

数域侧的对应物不是恒等式而是**近似**：$QW_\lambda$ 无核（零点无穷多），但有一族**近零**特征值，其计数正是 `CC21-P4.2`（核维数 $\sim2\mu$，「恰好把等差数列的密度修正为零点的密度」）与 prolate 团簇计数所测的东西。E6 建议把 A1 读作

> **「窗口的有效自由度比它分辨的零点数恰好多一」**

而不是读作「一个超指数小量的符号」或「一条谱隙不等式」。

⚠️ **这只是形状建议，`HEUR`。** 它**尚未**通过 `Q-CONTROL`：Beurling 控制对象的零点侧不是有限和，「窗口看见的零点数」在那里还没有定义，所以这条建议**还不能**被控制对象检验。**先使其精确，再谈证明**（`00-CORE` §1.1 对 `HEUR` 的规定）。

---

## 5. 与语料的接口

**新记录**　✅ **十条均已建档**（并入本语料时登记；下表的「键」即索引里的 `id`，可直接 `grep '"id": *"A-FF-RANK-LAW"' 90-INDEX.jsonl` 取用）。

| 键 | 状态 | 内容 |
|---|---|---|
| `A-FF-TRANSPORT` | `THM` | 字典 ＋ $W_n$ 是有限 Toeplitz、符号为 $2g$ 个 Dirac、$\dim\mathcal H_n=2n+1$；显式公式无 archimedean 项 |
| `A-FF-RANK-LAW` | `THM` | $\operatorname{rank}W_n=\min(\delta,2n+1)$（定理 FF-1），$11560$ 个实例逐点核验 |
| `A-FF-PARITY` | `THM` | $\phi(1/z)=\varepsilon\phi(z)$，$\varepsilon=-1\iff-\sqrt q$ 是逆根（定理 FF-2） |
| `A-FF-A1-VERDICT` | `THM` | 三区制完全判定（定理 FF-3）：$n>n_*$ 必假、$n=n_*$ 真（当 $\varepsilon=+1$）、$n<n_*$ 可假 |
| `A-FF-ODD-BRANCH` | `THM` | $y^{2}=x^{5}+4x/\mathbb F_5$：$c_\eta=0$，谱实现失效，零点仍全实——`CvS25-NOPARITY-COSTS` 的算术实例 |
| `A-FF-SUBCRITICAL-NUM` | `NUM` | $n<n_*$ 区制 A1★ 成立率 $87.8\%$（$5054$ 例） |
| `A-FF-MARKOV-WINDOW` | `NUM` | Metzler 条件 $\iff N_r\ge q^{r}+1$；$n_{\mathrm{met}}\ge n_*$ 仅 $16\%$–$32\%$ |
| `BLOCKED-A-GEOMETRY-A1` | `WARN` | §4.3：几何不为 A1 供给独立输入 |
| `A-FF-FALSIFICATION` | `WARN` | §4.4：新的必失检验；A1 的证明必须本质使用 $\nu_\infty$ |
| `A-EXCESS-ONE` | `HEUR` | §4.5：A1 的「余一」形状；**未**通过 `Q-CONTROL`，需先精确化 |

**加注**

- `A-COMPLETENESS-OBSTRUCTION`：控制对象类从 Beurling 扩到「函数域」这一**独立方向**；两条检验互不蕴含。
- 「整体域缝隙」判空（§4.3），E6 结项；判否登记为 `BLOCKED-A-GEOMETRY-A1` `WARN`，册子侧见 `route-a/overview.md` §A.3.9 与 §A.6。
- `CCM25-CONJ-DOUBLE`：其 (b) 在函数域上于 $n>n_*$ 无意义（基态不唯一）；非退化类比只在对角线 $n=n_*$ 上。
- `A-PLASTIC-WINDOW`：函数域对应物为 $N_r\ge q^{r}+1$，定性行为相同（够不到临界窗口）。

---

## 6. 复现与边界

**脚本**（均为纯 Python，无外部数学库依赖，`numpy`/`mpmath` 仅用于谱分解）

| 文件 | 内容 |
|---|---|
| `route-a/legacy/attempts/limit/infdim-star-reduction--gf.py` | $\mathbb F_{p^k}$（Rabin 不可约性判据 ＋ **构造时自检**：全体非零元阶整除 $p^k-1$、平方元个数 $=(p^k-1)/2$）；超椭圆曲线点计数 |
| `route-a/legacy/attempts/limit/infdim-star-reduction--ffzeta.py` | squarefree 判定；由 $N_1..N_g$ ＋ 函数方程得 $P(T)$；Newton 恒等式得幂和；**自检**：由 $P$ 预测的 $N_{g+1}..N_{2g}$ 与暴力计数逐项相符 |
| `route-a/legacy/attempts/limit/function-field-transport--a1test.py` | $S_r$、$W_n$、宇称分块、秩／核／重数／宇称、$\delta$（**精确有理数** $\deg(P/\gcd(P,P'))$）、Metzler 窗口 |
| `route-a/legacy/attempts/limit/function-field-transport--ffverify.py` | **并入时新写的复核驱动**（V1–V6，见下） |

> ⚠️ **两点并入时的说明（不改动本报告的任何结论）**
>
> 1. **算术模块只保留一份。** 上表前两行的两个算术模块在本语料里存放在 M7′ 的附件名下（`route-a/legacy/attempts/limit/infdim-star-reduction--gf.py` 与 `route-a/legacy/attempts/limit/infdim-star-reduction--ffzeta.py`），因为 `route-a/legacy/attempts/limit/infdim-star-reduction.md` 的函数域检验先于本文件并入、且逐字复用了它们；两处是**同一个文件**（并入时逐字节比对相同），不做第二份拷贝。本文件的库用 `importlib` 按语料相对路径加载它们。
> 2. **原报告的四段驱动没有随包送到**，随包的是库 `route-a/legacy/attempts/limit/function-field-transport--a1test.py` 与合并输出。并入时另写了 `route-a/legacy/attempts/limit/function-field-transport--ffverify.py` 作为**独立驱动**重跑本报告的承重断言（V1 秩律、V3 三区制、V4 基态预测式、V5 奇分支、V6 Metzler 窗口），结果见 §3.5。原输出 `route-a/legacy/attempts/limit/function-field-transport.out.txt` 原样保留为记录。

**已知边界**

1. 曲线族限于 **imaginary 超椭圆** $y^{2}=f(x)$（$\deg f=2g+1$ 奇，$q$ 奇），$g\in\{2,3\}$、$q\in\{3,5,7,11\}$。定理 FF-1/2/3 **不依赖**这一限制；统计（§3.2）依赖。
2. 采用的是 `CCM25` 半局部设定在**模群** $q^{\mathbb Z}$ 上的搬运。若保留 idele 类群的紧部分（$\mathbb A^\times$ 的单位），会得到一个不同的（更大的）模型；本报告**不涉及**它。
3. §3.2 中 $n<n_*$ 的 $12.2\%$ 失败率是对**所测族**而言，不是密度断言。
4. $q$ 为偶特征（Artin–Schreier 模型）**未测**。定理不受影响；统计未覆盖。
