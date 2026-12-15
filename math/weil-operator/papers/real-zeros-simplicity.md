# 单重性假设下的实零点定理：去掉 `CvS25` 定理 5.6／6.1 的宇称假设

> **本文件的地位**　这是本组结果在语料中的带标签版本，也是它们**唯一的引用目标**。引用一律写「`route-a/papers/real-zeros-simplicity.md` ＋ 标签」（例如 `RZ-C`），不引节号，不引原件。原件 `history/audit_thirty-sources/originals/real-zeros-simplicity.md` 只作溯源。
>
> **来源与署名**　作者 Chen Guo 的手稿及配套文档中的一份（原件同上）。同一组结果的另一个版本是语料自己的尝试文件 `route-a/legacy/attempts/object/type52-parity-free-real-zeros.md`（定理 A、推论 B、定理 C、定理 D），索引记录 `CvS25-T5.6-NOPARITY`、`CvS25-PENCIL-INTERLACE`、`CvS25-T6.1-NOPARITY`、`CvS25-NOPARITY-COSTS` 以它为出处；两者的对照见附录 B。原件含语料内部的记录 ID（如 `CCM25-GAP1`）与 A1★ 等语料术语，并吸收了语料尝试文件中的更正：它是在语料的基础上写成的，不是语料的上游（审计 R-04）。文献键一律用语料的键（`sources/audit_thirty/README.md`）：源包的 [CC23] 是语料的 `CC21`。
>
> **状态**　本文的定理与引理都有完整证明（`RZ-C-KERNEL` 只给概要，完整证明见 `CvS25-T3.1-EXTREME` 的出处）。在索引里，以单重性为假设、结论为零点全实的 `RZ-A`、`RZ-B`、`RZ-C` 按 `records/audit_thirty/SCHEMA.md` §1.3 的政策 1 标 `THM-COND`：这一假设在本语料所用的对象上未证（截断型的谱底单是 `A-STAR-SIMPLE`，全型的谱底单重孤立见 `CCM25-GAP1`）；去极点型上它已证，`route-a/papers/polefree-weil-form.md` 的 `PF-REALZEROS` 由此无条件成立（`A-PF-REALZEROS` `THM`）。其余引理与 `RZ-COSTS` 是对任意型 (5.2) 数据的一般命题。状态以索引为准。用于 $\zeta$ 时，「最低谱值单重孤立」就是要害本身（`CvS25-ZETA-WARN` `WARN`）。数值只作佐证（§10）。
>
> **更正与澄清**　(1) `RZ-QSELFADJ`（源文引理 3）的第一个恒等式只在 $w\in\operatorname{span}\{\eta,\beta\}$ 时成立，本文把这一条写进前提，并补写 (iii)$\Rightarrow$(i) 所需的 $D\xi\ne0$（审计 CV-18）。(2) §2 的表按 `CvS25` 定理 5.6 的原前提写出，其中含「$\ker Q$ 一维」即单重性（审计 CV-3）。(3) 截断一律取型的限制 $Q\vert_{E_N}$，不取 $P_NAP_N$；上述尝试文件的定理 C 写的是后者，已登记更正（审计 CV-4）。(4) 数值输出里 $10^{15}$ 量级的「根」是浮点伪根，§10 说明（审计 CV-26）。(5) §12 的 `CvS25` 勘误，本文给出可以写出的证明；源文把它们标为 `THM-CA`，但包内没有对应的脚本，本文不用这个标签。

---

## 0 读法

### 0.1 一句话与三句话

**一句话**：`CvS25` 定理 6.1 中「本征函数为偶」这一假设可以完全去掉，结论在**单重性**假设下即成立（`RZ-C`）。

**三句话**：

1. 偶性在 `CvS25` 的证明里只承担一件事：保证 $c_\eta:=\langle\eta,\xi\rangle\ne0$，从而归一化 $\langle\eta,\xi\rangle=1$ 可行。
2. 当 $c_\eta=0$ 时，位移方程强制 $c_\beta:=\langle\beta,\xi\rangle\ne0$（`RZ-NO-DOUBLE-ZERO`：两者同时为零不可能），于是有一个单参数族的 $Q$-自伴秩一扰动，其特征多项式是 $-s\,[uP_\xi(s)+c_\beta^{-1}P_{b\xi}(s)]$；令 $u\to\infty$ 并用 Hurwitz 定理即得 $P_\xi$ 实根（`RZ-A`）。
3. ⚠️ 代价：去掉偶性保住的是**结论**（零点全实），丢掉的是**机制**（「零点 $=$ 一个显式自伴算子的谱」）。`CCM25` 定理 5.10 需要的是后者，故 `CCM25-GAP1` 的偶性需求并未因此被移除（`RZ-COSTS`）。

**两个定位**（§6.2、§6.3、§9）：「单重 ＋ 偶」在 `CvS25` 定理 6.1 中挂在无穷维算子 $A$ 上，**不**挂在任何截断 $Q_N$ 上；$Q_N$ 的最小特征值单重、$\xi_N$ 为偶，都是被推出来的，反向蕴含不成立（`CvS25-A4` `WARN`）。极限单重性的作用不是「让零点变实」（那由 `RZ-A` 在有限维一次完成），而是指定哪一个基态继承结论，并把子列收敛升级为全序列收敛；去掉它仍剩 `RZ-C-DEGENERATE`。

### 0.2 标签表

标签是稳定名，只在本表定义一次。末列给出索引里对应的记录（有的话），状态以索引为准。

| 标签 | 陈述 | 节 | 索引记录 |
|---|---|---|---|
| `RZ-SAMPLING` | 采样公式（`CvS25` 命题 5.5 在 $[0,L]$ 上的写法） | §1.2 | — |
| `RZ-ZERO-SET` | $\widehat{f_\xi}$ 的零点集；零点全实 $\iff$ $P_\xi$ 实根 | §1.2 | — |
| `RZ-SHIFT-EQ` | 位移方程 $DQ-QD=\lvert\beta\rangle\langle\eta\rvert-\lvert\eta\rangle\langle\beta\rvert$，无对称性假设 | §3 | `CvS25-L5.1` `THM` 的无假设版本 |
| `RZ-BASIC` | 基本恒等式 $(Q-\theta)D\xi=c_\beta\eta-c_\eta\beta$ | §3 | — |
| `RZ-QSELFADJ` | $Q$-自伴判据（限于 $w\in\operatorname{span}\{\eta,\beta\}$） | §3 | — |
| `RZ-DET` | 秩一行列式 $\det(D'_w-s)=-s[uP_\xi+vP_{b\xi}]$ | §3 | `CvS25-L5.3` `THM` 的两参数版本 |
| `RZ-SPAN` | 使 $QD'_w$ 对称的 $w$ 必在 $\operatorname{span}\{\eta,\beta\}$ 内 | §3 | — |
| `RZ-NO-DOUBLE-ZERO` | $(c_\eta,c_\beta)\ne(0,0)$ | §3 | — |
| `RZ-A` | **定理 A**：型 (5.2) 矩阵的单重极端特征向量给出实根的 $P_\xi$，无宇称假设 | §4 | `CvS25-T5.6-NOPARITY` `THM-COND` |
| `RZ-B` | 推论 B：$uP_\xi+vP_{b\xi}$ 对一切 $(u,v)$ 实根，$P_\xi$ 与 $P_{b\xi}$ 交错 | §5 | `CvS25-PENCIL-INTERLACE` `THM-COND` |
| `RZ-EVEN-APPROX` | 引理：form core ＋ 型的反射不变性给出偶的逼近三角多项式 | §6.0 | — |
| `RZ-C` | **定理 C**：form core 设定下，单重孤立的最低谱值给出零点全实的 $\widehat\xi$，无宇称假设 | §6.1 | `CvS25-T6.1-NOPARITY` `THM-COND` |
| `RZ-TRUNC-SIMPLE` | 命题：无穷维单重孤立 ＋ form core $\Rightarrow$ 大 $N$ 截断单重，附定量估计 | §6.2 | `A-INFDIM-IMPLIES-FINITE` `THM`（对应其第 3 条） |
| `RZ-TRUNC-EVEN` | 引理：$\xi_N$ 的偶性（`CvS25` §6 该步的两条正确论证） | §6.2 | — |
| `RZ-C-DEGENERATE` | 命题 C″：只有孤立性与沿子列的截断单重时的剩余结论 | §6.3 | — |
| `RZ-C-KERNEL` | 推论 C′：连续核情形中任一单重非零极端特征值（证明概要） | §6.4 | `CvS25-T3.1-EXTREME` `THM`（完整证明在该记录的出处） |
| `RZ-COSTS` | 保住结论、丢掉机制：奇分支中零点不是任何 $D'_w$ 的谱 | §8 | `CvS25-NOPARITY-COSTS` `THM` |
| `RZ-L1-COVERAGE` | 定理 C 对 `CCM25` 的 $N\to\infty$ 极限覆盖到哪里 | §9 | — |
| `RZ-ERRATA` | `CvS25` 的勘误与表述问题汇总 | §12 | — |

### 0.3 记号

本文用有限维的实 Euclid 记号；与 `route-a/overview.md` §A.8 的对应如下。

| 本文 | 含义 | 语料其它处 |
|---|---|---|
| $Q=Q(\Lambda,a,b)$ | 型 (5.2) 矩阵（Loewner 矩阵） | 名称沿用源文；`history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 的摘录（据 arXiv 版）称「形如 (11) 的矩阵」，指同一类矩阵 |
| $D$，$\eta$，$\beta$ | 对角矩阵、全一向量、$b$ | 与 `CvS25` §5 同 |
| $c_\eta$，$c_\beta$ | $\langle\eta,\xi\rangle$，$\langle\beta,\xi\rangle$ | $c_\eta$ 在对称设定下即端点值（`A-ENDPOINT-DICTIONARY`） |
| $U_n$，$E_N$ | $[0,L]$ 上的 Fourier 基与截断空间 | 中心化模型写 $V_n=\sigma U_n$（`route-a/papers/polefree-weil-form.md` §1.1） |
| $\gamma$ | 反射 $(\gamma h)(x)=h(L-x)$，$\gamma U_n=U_{-n}$ | 中心化模型中的 $J$ |
| $\mu_k^{(N)}$ | $Q_N$ 的第 $k$ 个特征值 | ⚠️ §A.8 的 $\mu_k$ 指全 Weil 算子；这里只作一般记号 |

---

## 1 记号与定义

### 1.1 型 (5.2) 矩阵

设 $J$ 是有限指标集，$\lvert J\rvert=n\ge2$，
$$\Lambda=(\lambda_j)_{j\in J}\subset\mathbb R\ \text{两两不同},\qquad a=(a_j)_{j\in J}\in\mathbb R^{J},\qquad b=(b_j)_{j\in J}\in\mathbb R^{J}.$$

**定义 1.1（型 (5.2) 矩阵）.** 实对称矩阵 $Q=Q(\Lambda,a,b)\in\mathbb R^{J\times J}$ 由 $Q_{jj}=a_j$，$Q_{jk}=\frac{b_j-b_k}{\lambda_j-\lambda_k}$（$j\ne k$）给出。经典名称是 $b$ 关于节点 $\Lambda$ 的一阶均差矩阵，即 Loewner 矩阵（Donoghue 1974）。

> `CvS25` §5 取 $J=\{-N,\dots,N\}$、$\lambda_j=j$，并另外假设 $a_{-j}=a_j$（偶）与 $b_{-j}=-b_j$（奇）；`CvS25` 命题 5.10 把 $\lambda_j=j$ 推广为任意满足 $\lambda_{-j}=-\lambda_j$ 的单谱。本文不作这三条对称性假设中的任何一条。

**定义 1.2（伴随数据）.** $D:=\operatorname{diag}(\lambda_j)_{j\in J}$，$\eta:=\sum_{j\in J}e_j$（全一向量），$\beta:=\sum_{j\in J}b_je_j=b$。一切内积为实 Euclid 内积 $\langle u,v\rangle=\sum_ju_jv_j$，转置为实转置。

**定义 1.3（伴随多项式）.** 对 $\zeta\in\mathbb R^{J}$ 置
$$P_\zeta(s):=\sum_{k\in J}\zeta_k\prod_{j\ne k}(\lambda_j-s)\in\mathbb R[s],\qquad\deg P_\zeta\le n-1 .$$
其首项系数为 $(-1)^{n-1}\sum_k\zeta_k$，且
$$P_\zeta(\lambda_k)=\zeta_k\prod_{j\ne k}(\lambda_j-\lambda_k),\tag{1.1}$$
故 $P_\zeta\equiv0\iff\zeta=0$。等价地，在 $s\notin\Lambda$ 处
$$P_\zeta(s)=\Bigl(\prod_j(\lambda_j-s)\Bigr)\sum_j\frac{\zeta_j}{\lambda_j-s}.\tag{1.2}$$

**定义 1.4（两个标量）.** 对 $\xi\in\mathbb R^{J}$ 置 $c_\eta:=\langle\eta,\xi\rangle=\sum_j\xi_j$，$c_\beta:=\langle\beta,\xi\rangle=\sum_jb_j\xi_j$。由首项系数，
$$\deg P_\xi=n-1\iff c_\eta\ne0,\qquad\deg P_{b\xi}=n-1\iff c_\beta\ne0,\tag{1.3}$$
其中 $b\xi:=(b_j\xi_j)_{j\in J}$。

### 1.2 Fourier 侧的字典

取 $L>0$，$J=\{-N,\dots,N\}$，$\lambda_j=j$，$U_j(x)=L^{-1/2}e^{2\pi ijx/L}$（$[0,L]$ 上的标准正交基）。对 $\xi\in\mathbb C^{J}$ 置 $f_\xi=\sum_j\xi_jU_j$，零延拓到 $\mathbb R$，并取 $\widehat{f_\xi}(z):=\int_0^Lf_\xi(x)e^{-izx}\,dx$（$z\in\mathbb C$）。

**引理 `RZ-SAMPLING`（采样公式；`CvS25` 命题 5.5 在非中心化区间 $[0,L]$ 上的写法）.**
$$\widehat{f_\xi}(z)=2\sqrt L\,e^{-izL/2}\sin\Bigl(\frac{zL}2\Bigr)\sum_{j\in J}\frac{\xi_j}{zL-2\pi j}.\tag{1.4}$$

*证明.* 逐项积分：$\int_0^Le^{i(2\pi j/L-z)x}dx=\frac{e^{-izL}-1}{i(2\pi j/L-z)}=\frac{-L(e^{-izL}-1)}{i(zL-2\pi j)}$（用了 $e^{2\pi ij}=1$）。乘以 $L^{-1/2}\xi_j$ 求和，再代入 $e^{-izL}-1=-2ie^{-izL/2}\sin\frac{zL}2$。$\square$

**推论 `RZ-ZERO-SET`.** $\widehat{f_\xi}$ 是整函数，且
$$\{\widehat{f_\xi}\ \text{的零点}\}=\Bigl\{\tfrac{2\pi n}L:\ n\in\mathbb Z,\ n\notin J\ \text{或}\ \xi_n=0\Bigr\}\cup\Bigl\{\tfrac{2\pi}Ls:\ P_\xi(s)=0\Bigr\},$$
其中 $P_\xi$ 按 $\lambda_j=j$ 取；第一族恒为实。故
$$\widehat{f_\xi}\ \text{的零点全实}\iff P_\xi\ \text{的根全实}.\tag{1.5}$$

*证明.* 记 $s=\frac{zL}{2\pi}$。$\sin\frac{zL}2$ 在 $z=\frac{2\pi n}L$ 处的单零点与求和式在 $j\in J$ 处的单极点相消，故 $\widehat{f_\xi}$ 是整函数；由 (1.2)，$\sum_j\frac{\xi_j}{zL-2\pi j}=\frac1{2\pi}\sum_j\frac{\xi_j}{s-j}=-\frac1{2\pi}P_\xi(s)\prod_j(j-s)^{-1}$，后一因子的极点全实。$\square$

> **本定理的分量在哪里.** 若 $\xi_j$ 全同号，$s\mapsto\sum_j\frac{\xi_j}{s-j}$ 是 Herglotz 函数，零点全实且与 $\{j\}$ 交错，这是 Stieltjes 的经典事实。`RZ-A` 的分量恰在于 $\xi_j$ 可以变号：是 $Q\succeq0$ 买下了实性。

---

## 2 文献定位

| 出处（语料记录） | 原陈述与原前提 | 本文的关系 |
|---|---|---|
| `CvS25` 引理 5.1（`CvS25-L5.1` `THM`） | 对称设定下 $Q\gamma=\gamma Q$；位移方程 | `RZ-SHIFT-EQ`：去掉全部对称性假设后逐字成立 |
| `CvS25` 引理 5.2（`CvS25-L5.2` `THM`） | 在 $Q\succeq0$、$Q\xi=0$、**$\xi$ 偶**、$\langle\eta,\xi\rangle=1$ 之下，$QD\xi=-\beta$，$D'=D-\lvert D\xi\rangle\langle\eta\rvert$ 对 $Q$-内积自伴 | `RZ-BASIC` 与 `RZ-QSELFADJ` 是其无宇称推广 |
| `CvS25` 引理 5.3（`CvS25-L5.3` `THM`） | 秩一行列式 | `RZ-DET` 是其两参数版本 |
| `CvS25` 定理 5.6（`CvS25-T5.6` `THM-COND`） | $Q$ 为实对称、半正定的型 (5.2) 矩阵（对称设定），$\ker Q$ **一维**，由 $\gamma$-偶的向量 $\xi$ 张成；结论：$P_\xi$ 实根，$\widehat\xi$ 零点全实 | `RZ-A` 是其无宇称推广；「$\ker Q$ 一维」即最小特征值单重，`RZ-A` 保留这一条 |
| `CvS25` 命题 5.10（`CvS25-P5.10` `THM-COND`） | 推广到满足 $\lambda_{-j}=-\lambda_j$ 的单谱 | `RZ-A` 不需要 $\lambda_{-j}=-\lambda_j$ |
| `CvS25` 定理 6.1（`CvS25-T6.1` `THM-COND`） | $Q$ 给出下有界的**本质自伴**算子，最低谱值是**单重孤立**特征值，本征函数**偶**（关于 $x\mapsto L-x$）；结论：$\widehat\xi$ 零点全实 | `RZ-C` 去掉偶性，并把「本质自伴」换成「三角多项式是 form core」（§6.0）；§6.2 厘清假设挂在哪个对象上，§6.3 给出去掉单重性后的剩余结论 |
| `CvS25` §6 证明中的偶性步 | 「偶函数构成闭子空间，故 $\epsilon$ 小时 $\xi_N$ 亦偶」 | 按字面不成立；`RZ-TRUNC-EVEN` 给出两条正确论证 |
| `CvS25` 附录 A（`CvS25-A4` `WARN`） | 截断单重 $\not\Rightarrow$ 极限单重 | 本文不解除这一障碍；§6.3 说明它打击的是「哪一个基态」的指称，不打击「存在某个基态」 |
| `CvS25` 注 2.3（`CvS25-audit_two_point_three` `THM`） | 极端特征值不单重时须取全部核向量零点之交 | 与上条一起说明单重性是本质的 |
| `CCM25` 定理 5.10（`CCM25-T5.10` `THM-COND`；前件是截断形式的偶单性） | 固定 $N$：$D_{\log}^{\lambda,N}$ 自伴，$\det_{\rm reg}=-i\lambda^{-iz}\widehat\xi(z)$，零点等于谱 | 用的是 `CvS25` 定理 **5.6**（有限维），假设施加于 $Q_N$；见 §9.1 |
| `CCM25` §7（Outlook） | $N\to\infty$ 与 $\lambda\to\infty$ 两个极限 | 定理 C 覆盖前者的函数收敛部分，余下的缺口见 §9.2 |

---

## 3 六条引理

以下固定 $Q=Q(\Lambda,a,b)$ 为型 (5.2) 矩阵，$D$、$\eta$、$\beta$ 如定义 1.2。

**引理 `RZ-SHIFT-EQ`（位移方程）.** 对任意实的 $a,b$ 与任意两两不同的实 $\Lambda$，
$$DQ-QD=\lvert\beta\rangle\langle\eta\rvert-\lvert\eta\rangle\langle\beta\rvert .\tag{3.1}$$
对角数据 $a$ 不进入；$a,b$ 的奇偶性与 $\Lambda$ 的反对称性都不需要。

*证明.* 取 $(j,k)$ 元。左边 $=(\lambda_j-\lambda_k)Q_{jk}$：$j\ne k$ 时由定义 1.1 等于 $b_j-b_k$，$j=k$ 时为 $0$。右边 $=\beta_j\eta_k-\eta_j\beta_k=b_j-b_k$，$j=k$ 时自动为 $0$。$\square$

> 型 (5.2) 的全部内容就是这一条：它等价于「$[D,Q]$ 的秩不超过二且形如 (3.1)」。

**引理 `RZ-BASIC`（基本恒等式）.** 设 $Q\xi=\theta\xi$（$\theta\in\mathbb R$，$\xi\in\mathbb R^{J}$）。则
$$(Q-\theta)\,D\xi=c_\beta\,\eta-c_\eta\,\beta .\tag{3.2}$$

*证明.* 把 (3.1) 作用在 $\xi$ 上：$DQ\xi-QD\xi=\beta\langle\eta,\xi\rangle-\eta\langle\beta,\xi\rangle=c_\eta\beta-c_\beta\eta$，左边 $=\theta D\xi-QD\xi$。移项即得。$\square$

> 偶情形的特化：$J$ 对称、$b$ 奇、$\xi$ 偶时 $c_\beta=0$，(3.2) 退化为 `CvS25` 引理 5.2(i) 的 $QD\xi=-c_\eta\beta$（取 $\theta=0$、$c_\eta=1$）。

**引理 `RZ-QSELFADJ`（$Q$-自伴判据）.** 设 $Q\succeq0$，$\ker Q=\mathbb R\xi$，$\eta$ 与 $\beta$ 线性无关，$w\in\operatorname{span}\{\eta,\beta\}$，并置 $D'_w:=D-\lvert D\xi\rangle\langle w\rvert$。则
$$QD'_w-(QD'_w)^{\mathsf T}=\bigl(1-\langle w,\xi\rangle\bigr)\bigl(\lvert\eta\rangle\langle\beta\rvert-\lvert\beta\rangle\langle\eta\rvert\bigr),\qquad D'_w\xi=\bigl(1-\langle w,\xi\rangle\bigr)\,D\xi ,\tag{3.3}$$
而且 $D\xi\ne0$。因此下列三条彼此等价：(i) $\langle w,\xi\rangle=1$；(ii) $QD'_w$ 对称，即 $D'_w$ 对 $Q$-半内积自伴；(iii) $D'_w\xi=0$。

*证明.* $QD'_w=QD-\lvert QD\xi\rangle\langle w\rvert$。由 $Q$、$D$ 对称得 $(QD)^{\mathsf T}=DQ$，由 (3.1)，$QD-(QD)^{\mathsf T}=QD-DQ=\lvert\eta\rangle\langle\beta\rvert-\lvert\beta\rangle\langle\eta\rvert$。由 (3.2)（$\theta=0$），$QD\xi=c_\beta\eta-c_\eta\beta$。写 $w=u\eta+v\beta$，则 $\langle w,\xi\rangle=uc_\eta+vc_\beta$；展开四项，$\lvert\eta\rangle\langle\eta\rvert$ 与 $\lvert\beta\rangle\langle\beta\rvert$ 的系数相消，得
$$-\lvert QD\xi\rangle\langle w\rvert+\lvert w\rangle\langle QD\xi\rvert=-\bigl(uc_\eta+vc_\beta\bigr)\bigl(\lvert\eta\rangle\langle\beta\rvert-\lvert\beta\rangle\langle\eta\rvert\bigr).$$
两式相加即 (3.3) 的第一式；第二式是 $D'_w\xi=D\xi-D\xi\langle w,\xi\rangle$。
$D\xi\ne0$：否则 $\xi$ 是 $D$ 的特征值为 $0$ 的本征向量，$\Lambda$ 两两不同，故 $\xi=te_k$（$t\ne0$，$\lambda_k=0$）；于是 $Qe_k=0$，即 $a_k=0$ 且 $b_j=b_k$ 对一切 $j$ 成立，$\beta=b_k\eta$，与 $\eta$、$\beta$ 线性无关矛盾。
等价性：(i)$\Rightarrow$(ii)(iii) 由 (3.3)。(ii)$\Rightarrow$(i)：$\eta,\beta$ 无关，故 $\lvert\eta\rangle\langle\beta\rvert-\lvert\beta\rangle\langle\eta\rvert\ne0$，系数须为零。(iii)$\Rightarrow$(i)：$D\xi\ne0$。$\square$

> 源文的引理 3 把 $w$ 写成 $\mathbb R^{J}$ 中任意向量，证明中却取 $w=u\eta+v\beta$；对一般的 $w$，(3.3) 的第一式不成立（审计 CV-18）。$w$ 限于该平面并不损失一般性：`RZ-SPAN` 说明使 $QD'_w$ 对称的 $w$ 只能在这里。源文把 $D\xi\ne0$ 指向引理 6 的证明，那里处理的是另一种情形；上面补写了直接的论证。
>
> 这是本文的枢纽：「$D'_w$ 对 $Q$-度量自伴」与「$\xi\in\ker D'_w$」是同一个线性条件 $\langle w,\xi\rangle=1$。`CvS25` 把它实现为 $w=\eta$（需 $c_\eta=1$）；本文让 $w$ 在整条仿射直线 $\{\langle w,\xi\rangle=1\}\cap\operatorname{span}\{\eta,\beta\}$ 上取值。

**引理 `RZ-DET`（秩一行列式）.** 设 $w=u\eta+v\beta$，$\langle w,\xi\rangle=1$。则对一切 $s\in\mathbb C$，
$$\det(D'_w-s)=-s\bigl[u\,P_\xi(s)+v\,P_{b\xi}(s)\bigr].\tag{3.4}$$

*证明.* 对 $s\notin\Lambda$，由秩一行列式公式，
$$\det(D'_w-s)=\det(D-s)\Bigl(1-\bigl\langle w,(D-s)^{-1}D\xi\bigr\rangle\Bigr)=\prod_j(\lambda_j-s)\Bigl(1-\sum_j\frac{w_j\lambda_j\xi_j}{\lambda_j-s}\Bigr).$$
用 $1=\sum_jw_j\xi_j$ 改写括号：$1-\sum_j\frac{w_j\lambda_j\xi_j}{\lambda_j-s}=\sum_jw_j\xi_j\bigl(1-\frac{\lambda_j}{\lambda_j-s}\bigr)=-s\sum_j\frac{w_j\xi_j}{\lambda_j-s}$。再由 (1.2) 并代入 $w_j=u+vb_j$。两边都是 $s$ 的多项式，故对一切 $s$ 成立。$\square$

> 取 $u=1$、$v=0$ 即 `CvS25` 引理 5.3。首项的 $-s$ 因子不可丢。

**引理 `RZ-SPAN`（$w$ 必落在 $\operatorname{span}\{\eta,\beta\}$ 内）.** 设 $Q\succeq0$，$\ker Q=\mathbb R\xi$，$\eta,\beta$ 线性无关，$QD\xi\ne0$。若 $w\in\mathbb R^{J}$ 使 $QD'_w$ 对称，则 $w\in\operatorname{span}\{\eta,\beta\}$ 且 $\langle w,\xi\rangle=1$。

*证明.* 由 (3.1) 与 $QD'_w=QD-\lvert QD\xi\rangle\langle w\rvert$，对称性要求 $\lvert QD\xi\rangle\langle w\rvert-\lvert w\rangle\langle QD\xi\rvert=\lvert\eta\rangle\langle\beta\rvert-\lvert\beta\rangle\langle\eta\rvert$。右端是值域为 $\operatorname{span}\{\eta,\beta\}$ 的秩二反对称矩阵；左端的值域含于 $\operatorname{span}\{QD\xi,w\}$。两者相等，故 $\operatorname{span}\{QD\xi,w\}=\operatorname{span}\{\eta,\beta\}$，特别地 $w$ 在其中。再由 `RZ-QSELFADJ` 得 $\langle w,\xi\rangle=1$。$\square$

> 作用：§4 的证明穷尽了这一族构造，不存在别的 $w$ 可选。§8 的「机制丢失」判断要用它。

**引理 `RZ-NO-DOUBLE-ZERO`（$c_\eta=c_\beta=0$ 不可能）.** 设 $Q\succeq0$，$\ker Q=\mathbb R\xi$，$\xi\ne0$，$\Lambda$ 两两不同。则 $(c_\eta,c_\beta)\ne(0,0)$。

*证明.* 反设 $c_\eta=c_\beta=0$。由 (3.2)（$\theta=0$），$QD\xi=0$，即 $D\xi\in\ker Q=\mathbb R\xi$，$D\xi=\mu\xi$。$D$ 对角且 $\lambda_j$ 两两不同，其本征向量只能是坐标向量：$\xi=te_k$，$t\ne0$。于是 $c_\eta=t\ne0$，矛盾。$\square$

> 常见写法把 $c_\eta=c_\beta=0$ 列为「第三种情形，结论平凡成立」；实际上它根本不发生。

---

## 4 定理 A（有限维，无宇称假设）

**定理 `RZ-A`.** 设 $\Lambda=(\lambda_j)_{j\in J}$ 两两不同，$a,b\in\mathbb R^{J}$，$Q=Q(\Lambda,a,b)$ 为型 (5.2) 矩阵。设 $\theta$ 是 $Q$ 的一个**极端**特征值（$\theta=\min\operatorname{Sp}Q$ 或 $\theta=\max\operatorname{Sp}Q$）且**单重**，$\xi$ 为其实本征向量。则 $P_\xi(s)=\sum_{k\in J}\xi_k\prod_{j\ne k}(\lambda_j-s)$ 的根全为实数。

不需要：$J$ 对称、$\lambda_{-j}=-\lambda_j$、$a$ 偶、$b$ 奇、$\xi$ 有任何宇称。

### 4.0 两步归约

**归约 1（极端 $\Rightarrow$ 最小）.** 若 $\theta=\max\operatorname{Sp}Q$，以 $\widetilde Q:=\theta I-Q$ 代 $Q$。由 $(\theta I-Q)_{jj}=\theta-a_j$、$(\theta I-Q)_{jk}=\frac{(-b_j)-(-b_k)}{\lambda_j-\lambda_k}$，$\widetilde Q=Q(\Lambda,\theta\mathbf 1-a,-b)$ 仍是型 (5.2)，其最小特征值为 $0$、单重、本征向量相同。故以下设 $\theta=\min\operatorname{Sp}Q$。

**归约 2（平移到 $0$）.** 以 $Q-\theta I=Q(\Lambda,a-\theta\mathbf 1,b)$ 代 $Q$，于是 $Q\succeq0$，$\ker Q=\mathbb R\xi$（一维，因 $\theta$ 单重）。

$D$ 在两步归约下不变，$\beta$ 至多变号（归约 1 把 $\beta$ 换成 $-\beta$，不影响 $\operatorname{span}\{\eta,\beta\}$；相应地 $P_{b\xi}\to-P_{b\xi}$）。

**平凡情形.** 若 $b$ 是常向量，$Q$ 是对角阵，$\xi=te_k$，$P_\xi(s)=t\prod_{j\ne k}(\lambda_j-s)$ 的根 $\{\lambda_j\}_{j\ne k}$ 全实。以下设 $b$ 不是常向量，即 $\eta$、$\beta$ 线性无关。

### 4.1 核心机制

**断言.** 设 $w\in\operatorname{span}\{\eta,\beta\}$ 满足 $\langle w,\xi\rangle=1$。则 $\det(D'_w-\,\cdot\,)$ 的根全实。

*证明.* 由 `RZ-QSELFADJ`，$QD'_w$ 对称且 $D'_w\xi=0$。于是 $D'_w$ 保持 $\ker Q=\mathbb R\xi$，下降为商空间 $E:=\mathbb R^{J}/\ker Q$ 上的线性算子 $D''_w$。$Q\succeq0$ 且 $\ker Q$ 恰是 $Q$ 的零化空间，故 $Q$ 在 $E$ 上诱导正定内积 $\langle\bar u,\bar v\rangle_Q:=\langle u,Qv\rangle$。由 $QD'_w$ 对称，
$$\langle\overline{D'_wu},\bar v\rangle_Q=\langle D'_wu,Qv\rangle=\langle u,(QD'_w)^{\mathsf T}v\rangle=\langle u,QD'_wv\rangle=\langle\bar u,\overline{D'_wv}\rangle_Q ,$$
即 $D''_w$ 在 $(E,\langle\cdot,\cdot\rangle_Q)$ 上自伴，谱全实。最后 $\det(D'_w-s)=-s\det(D''_w-s)$（在 $\ker Q$ 上 $D'_w$ 作用为 $0$），右端的根为 $\{0\}\cup\operatorname{Sp}D''_w\subset\mathbb R$。$\square$

### 4.2 两种情形（由 `RZ-NO-DOUBLE-ZERO`，二者穷尽）

**情形 1：$c_\eta\ne0$.** 取 $w:=c_\eta^{-1}\eta$，即 $(u,v)=(c_\eta^{-1},0)$，则 $\langle w,\xi\rangle=1$。由 `RZ-DET`，$\det(D'_w-s)=-c_\eta^{-1}s\,P_\xi(s)$。由 §4.1 的断言，左端根全实，故 $P_\xi$ 根全实。

> 这是 `CvS25` 的情形。这里没有用到 $c_\beta=0$：偶性在原证明中的唯一作用是保证 $c_\eta\ne0$（§8.1），而不是保证 $c_\beta=0$。

**情形 2：$c_\eta=0$（故 $c_\beta\ne0$）.** 对每个 $u\in\mathbb R$ 取 $w_u:=u\,\eta+c_\beta^{-1}\beta$，则 $\langle w_u,\xi\rangle=uc_\eta+c_\beta^{-1}c_\beta=1$。由 `RZ-DET`，
$$\det(D'_{w_u}-s)=-s\,F_u(s),\qquad F_u:=u\,P_\xi+c_\beta^{-1}P_{b\xi}.\tag{4.1}$$
由 §4.1，对每个 $u\in\mathbb R$，$F_u$ 的根全实。由 (1.3)，$c_\eta=0\Rightarrow\deg P_\xi\le n-2$，$c_\beta\ne0\Rightarrow\deg P_{b\xi}=n-1$；故 $\deg F_u=n-1$，首项系数 $(-1)^{n-1}c_\beta^{-1}\sum_jb_j\xi_j=(-1)^{n-1}$ 与 $u$ 无关，$F_u\not\equiv0$。令 $u\to+\infty$：$\frac1uF_u=P_\xi+\frac1{uc_\beta}P_{b\xi}$ 的系数逐个收敛到 $P_\xi$ 的系数，故在 $\mathbb C$ 上内闭一致收敛到 $P_\xi$；$\frac1uF_u$ 与 $F_u$ 同根，故在开上半平面 $\mathbb H^{+}$ 与开下半平面 $\mathbb H^{-}$ 上无零点。由 (1.1) 与 $\xi\ne0$，$P_\xi\not\equiv0$。Hurwitz 定理（内闭一致收敛、极限不恒为零、每项在区域内无零点 $\Rightarrow$ 极限在区域内无零点）给出 $P_\xi$ 在 $\mathbb H^{\pm}$ 内无零点，即根全实。$\blacksquare$

> 情形 2 的两处代价（§8 要用）：(α) $\deg P_\xi\le n-2$，比 $\det(D'_w-s)$（次数 $n$）至少少两次，除去因子 $-s$ 后仍少一次，所以 $P_\xi$ 的根不可能恰是任何 $D'_w$ 的谱；(β) 结论只作为极限得到，$u=\infty$ 处的算子不存在。

---

## 5 推论 B（零点交错）

**推论 `RZ-B`.** 在 `RZ-A` 的假设下，对一切 $(u,v)\in\mathbb R^{2}$，多项式 $uP_\xi+vP_{b\xi}$ 的根全实。等价地（Hermite–Kakeya–Obreschkoff 定理），$P_\xi$ 与 $P_{b\xi}$ 实根且交错（含退化情形：其一恒为零，或二者成比例）。

*证明.* 归一化条件 $uc_\eta+vc_\beta=1$ 在 $(u,v)$ 平面上确定一条仿射直线 $\ell$；由 §4.1 与 `RZ-DET`，$(u,v)\in\ell$ 时 $uP_\xi+vP_{b\xi}$ 实根。实根性在非零数乘下不变，而 $\bigcup_{t\ne0}t\,\ell=\{(u,v):uc_\eta+vc_\beta\ne0\}$。余下的直线 $\{uc_\eta+vc_\beta=0\}$ 上的点是前者的极限，再用一次 Hurwitz 定理（取极限多项式不恒为零的点；恒为零时结论空真）。最后引用 Hermite–Kakeya–Obreschkoff 定理。$\square$

---

## 6 定理 C（无穷维，去掉偶性）

### 6.0 口径：form core，而不是算子核

`CvS25` 定理 6.1 的正文写「$Q$ 给出一个下有界的**本质自伴**算子」，其 §6 证明首句写「三角多项式是算子 $A$ 的核」。但通篇只用到一件事：对任意 $\varepsilon>0$，存在三角多项式 $\eta_\varepsilon$ 使 $\lVert\eta_\varepsilon\rVert=1$、$\lVert\xi-\eta_\varepsilon\rVert<\varepsilon$、$Q[\eta_\varepsilon]<\theta+\varepsilon$。这是**二次型的核**（form core），严格弱于算子核。本文一律采用 form core 口径。相应地，截断 $Q_N$ 必须定义为**型的限制** $Q\vert_{E_N}$，而不是 $P_NAP_N$：后者预设 $E_N$ 含于算子定义域，这恰是 form core 不提供的东西。

**引理 `RZ-EVEN-APPROX`（偶的逼近向量）.** 设 $Q$ 下有界，其型在对合 $\gamma$（$(\gamma h)(x)=h(L-x)$）下不变，$\xi$ 为偶。若三角多项式是 form core，则上述 $\eta_\varepsilon$ 可取为偶的。

*证明.* 平移 $\theta$，归约到 $Q\succeq0$。取任意逼近 $\eta$（$\lVert\eta\rVert=1$，$\lVert\xi-\eta\rVert<\varepsilon$，$Q[\eta]<\varepsilon$），令 $\eta^{\rm ev}=\frac12(\eta+\gamma\eta)$，$\eta^{\rm od}=\frac12(\eta-\gamma\eta)$，二者仍是三角多项式。由 $Q[\gamma\eta]=Q[\eta]$，平行四边形律给出 $Q[\eta^{\rm ev}]+Q[\eta^{\rm od}]=\frac12\bigl(Q[\eta]+Q[\gamma\eta]\bigr)=Q[\eta]$，故 $Q[\eta^{\rm ev}]\le Q[\eta]$。又 $\gamma\xi=\xi$，$\xi-\eta^{\rm ev}$ 是 $\xi-\eta$ 的偶部，偶部投影是正交投影，故 $\lVert\xi-\eta^{\rm ev}\rVert\le\lVert\xi-\eta\rVert<\varepsilon$，从而 $\lVert\eta^{\rm ev}\rVert\ge1-\varepsilon$。置 $\eta_\varepsilon:=\eta^{\rm ev}/\lVert\eta^{\rm ev}\rVert$，则 $\lVert\xi-\eta_\varepsilon\rVert<2\varepsilon$，$Q[\eta_\varepsilon]\le\varepsilon/(1-\varepsilon)^{2}$。全部量都是 $O(\varepsilon)$，重新命名 $\varepsilon$ 即可。$\square$

> `CvS25` §6 中「存在偶的三角多项式 $\eta_\varepsilon$」不是额外假设，它由 form core 与型的 $\gamma$-不变性得到。`RZ-C` 不需要它，它是 `RZ-TRUNC-EVEN` (b) 的输入。

### 6.1 设定与定理 C

**设定**（同 `CvS25` §6，口径见 §6.0）. $\mathcal D$ 是 $[0,L]$ 上的实分布，$\widetilde{\mathcal D}(f):=\mathcal D(f)+\mathcal D(\tilde f)$（$\tilde f(x)=f(-x)$）为其偶化。设 $Q$ 是 $L^{2}[0,L]$ 上一个闭的、下有界的二次型，算子为 $A$；三角多项式含于其型定义域，在其上 $Q(f,g)=\widetilde{\mathcal D}(f^{*}*g)$；并且三角多项式是 $Q$ 的 **form core**。最后一条等价于：$Q$ 恰是三角多项式上那个型的闭包。

> **设定的文献依据.** 应用中 $Q$ 是事先给定的闭型（全型 $QW_\lambda$ 或去极点型 $QW_0$），要证的是三角多项式是它的 form core，即它等于三角多项式上那个型的闭包。`CvS25` 定理 6.1 把这一条（以更强的算子核形式）写入假设，对一般实分布没有给出判据；对一般 $\mathcal D$，三角多项式上的型甚至未必可闭、未必下有界（§11 的「form core（一般情形）」）。本语料关心的两种情形里它已被证明：
> - 全型 $QW_\lambda$：`CC21` 引理 2.2 给出完整写出的证明（$\lambda>1$，$U(u)=u^{i\pi/\log\lambda}$，$\mathbb C[U,U^{-1}]$ 是 $QW_\lambda$ 的核；换元 $L=2\log\lambda$ 后即三角多项式空间），配套的命题 2.3 与推论 2.4 给出「$QW_\lambda$ 的下界等于截断最小特征值的极限」，正是下面第 2 步所需的 min–max 上界；`CCM25` 命题 3.3–3.5 与定理 3.6 给出下有界、闭、form core 与紧预解（`CCM25-P3.3` `THM`、`CCM25-T3.6` `THM`）。
> - 去极点型 $QW_0$：`route-a/papers/polefree-weil-form.md` 的 `PF-REALIZE` 与 `PF-DIST` 给出显式实分布 $\mathcal D_\lambda$，使本设定对它被证明而非假设。
>
> ⚠️ `CC21` 引理 2.2 的证明机制决定了它的适用边界：它把型范数等价成对数权 Sobolev 范数 $\int\lvert\widehat f(s)\rvert^{2}(1+\log(1+s^{2}))\,ds$，再分三段逼近（伸缩收支集、磨光、圆上 Fourier 截断，配 $\lVert\widehat{U^{k}}\rVert_1^{2}=O(\log\lvert k\rvert)$）。最后一步依赖无界部分的权只有对数增长，所以它不是「对一般 $\mathcal D$ 三角多项式总是 form core」的证据；反之它说明 form core 与 $\mathcal D$ 的奇异程度直接挂钩。

**定理 `RZ-C`.** 在上述设定下，设 $\theta:=\inf\operatorname{Sp}A$ 是**单重孤立**特征值，$\xi\in L^{2}[0,L]$ 为其本征函数。则零延拓后的 Fourier 变换 $\widehat\xi(z)$ 是整函数，零点全在实轴上。不需要「$\xi$ 关于 $x\mapsto L-x$ 为偶」。

*证明.* 记 $\delta>0$ 为谱隙：$\operatorname{Sp}A\cap(\theta,\theta+\delta)=\varnothing$。设 $E_N:=\operatorname{span}\{U_n:\lvert n\rvert\le N\}$，$Q_N$ 为型 $Q$ 在 $E_N$ 上的限制（$E_N$ 含于型定义域），$\mu_1^{(N)}\le\mu_2^{(N)}\le\cdots$ 为其特征值。

**第 1 步（$Q_N$ 是型 (5.2)）.** 由 `CvS25` 命题 4.1（`CvS25-P4.1` `THM`），$Q$ 在基 $\{U_n\}$ 中的矩阵元为
$$q_{mn}=\frac{\psi(m)-\psi(n)}{m-n}\ (m\ne n),\qquad q_{nn}=\psi'(n),\qquad\psi(x)=\frac1\pi\int_0^L\sin\bigl(2\pi x(1-y/L)\bigr)\,\mathcal D(y)\,dy ,\tag{6.0}$$
都是实数（$\mathcal D$ 在光滑函数上的配对）。故 $Q_N=Q(\Lambda,a,b)$，$\Lambda=\{-N,\dots,N\}$，$b_n=\psi(n)$，$a_n=\psi'(n)$。由 `CvS25` 命题 4.2（`CvS25-P4.2` `THM`），$\mathcal D\mapsto(a,b)$ 是双射。

**第 2 步（截断的单重性与逼近）.** 取 $\epsilon\in(0,\delta/2)$。
- min–max 下界：$E_N$ 含于型定义域，故（型版 min–max，Reed–Simon IV §XIII.1）对一切 $k,N$ 有 $\mu_k^{(N)}\ge\theta_k$，$\theta_k$ 是 $A$ 的第 $k$ 个 min–max 值。特别地 $\mu_1^{(N)}\ge\theta$；$\theta$ 单重孤立给出 $\theta_2\ge\theta+\delta$，故 $\mu_2^{(N)}\ge\theta+\delta$。
- min–max 上界：因三角多项式是 form core，存在 $N_\epsilon$ 与单位向量 $\varphi\in E_{N_\epsilon}$ 使 $Q[\varphi]<\theta+\epsilon$；$E_N$ 关于 $N$ 递增，故 $\mu_1^{(N)}$ 关于 $N$ 非增，对一切 $N\ge N_\epsilon$ 有 $\mu_1^{(N)}<\theta+\epsilon$。

于是 $N\ge N_\epsilon$ 时 $\mu_1^{(N)}<\theta+\epsilon<\theta+\delta\le\mu_2^{(N)}$，$\mu_1^{(N)}$ 单重。记 $\xi_N\in E_N$ 为其单位本征向量，取定相位使 $\langle\xi,\xi_N\rangle\ge0$（$\xi$ 已归一化）。写 $\xi_N=\alpha\xi+\xi^{\perp}$（$\xi^{\perp}\perp\xi$，$\alpha\ge0$）。由型版谱分解，$\theta+\epsilon>\mu_1^{(N)}=Q[\xi_N]\ge\theta\alpha^{2}+(\theta+\delta)\lVert\xi^{\perp}\rVert^{2}=\theta+\delta\lVert\xi^{\perp}\rVert^{2}$，故 $\lVert\xi^{\perp}\rVert^{2}<\epsilon/\delta$。又 $\lVert\xi-\xi_N\rVert^{2}=(1-\alpha)^{2}+\lVert\xi^{\perp}\rVert^{2}=2(1-\alpha)\le2(1-\alpha^{2})=2\lVert\xi^{\perp}\rVert^{2}$，故
$$\lVert\xi-\xi_N\rVert<\sqrt{2\epsilon/\delta}\qquad\text{对一切 }N\ge N_\epsilon .\tag{6.1}$$

**第 3 步（对 $\xi_N$ 用 `RZ-A`）.** $Q_N$ 是型 (5.2)，$\mu_1^{(N)}$ 是其最小特征值且单重，`RZ-A` 给出 $P_{\xi_N}$ 的根全实；由 (1.5)，$\widehat{\xi_N}$ 的零点全实。这一步不需要 $\xi_N$ 有任何宇称——这是与 `CvS25` 原证明的唯一分歧点（原证明在此需论证 $\xi_N$ 为偶，见 `RZ-TRUNC-EVEN`）。

**第 4 步（取极限）.** 对 $u\in L^{2}[0,L]$ 与紧集 $K\subset\mathbb C$ 中的 $z$，由 Cauchy–Schwarz，
$$\lvert\widehat u(z)\rvert\le\lVert u\rVert_{L^{2}[0,L]}\Bigl(\int_0^Le^{2x\operatorname{Im}z}\,dx\Bigr)^{1/2}\le C_K\lVert u\rVert_{L^{2}[0,L]} .\tag{6.2}$$
由 (6.1)，$\xi_N\to\xi$（$N\to\infty$），故 $\widehat{\xi_N}\to\widehat\xi$ 在 $\mathbb C$ 上内闭一致。每个 $\widehat{\xi_N}$ 在 $\mathbb H^{\pm}$ 内无零点，且 $\widehat\xi\not\equiv0$。Hurwitz 定理给出 $\widehat\xi$ 在 $\mathbb H^{\pm}$ 内无零点。$\blacksquare$

### 6.2 「单重 ＋ 偶」挂在哪个对象上

`CvS25` 定理 6.1 的假设是：$Q$ 给出下有界、本质自伴的算子，**其**最低谱值是单重孤立特征值，本征函数偶（关于 $x\mapsto L-x$）。「其」指算子 $A$，不指任何 $Q_N$。因此假设挂在 $A$ 上，$Q_N$ 的最小特征值单重、$\xi_N$ 为偶，都是被推出来的，而且推导方向是单向的：
$$\underbrace{\theta=\inf\operatorname{Sp}A\ \text{单重孤立}}_{\text{假设（在 }A\text{ 上）}}+\underbrace{\text{三角多项式是 form core}}_{\text{假设}}\ \Longrightarrow\ \underbrace{\mu_1^{(N)}\ \text{单重}\ (N\ge N_\epsilon)}_{\text{结论（在 }Q_N\text{ 上）}}$$
反向蕴含不成立：`CvS25` 附录 A 给出一族截断矩阵，其极端特征值对每个有限 $n$ 都单重，而在 $n\to\infty$ 的极限中重数为二（`CvS25-A4` `WARN`；那里的事实 A.4 是数值观察）。

**命题 `RZ-TRUNC-SIMPLE`（上面的蕴含的定量形式）.** 设 $A$ 下有界自伴，$\theta=\inf\operatorname{Sp}A$ 是孤立特征值，重数 $m<\infty$，谱隙 $\delta>0$；$E_N$ 递增，其并是 $Q$ 的 form core，$Q_N:=Q\vert_{E_N}$。则
1. 对一切 $N$ 与 $k\le\dim E_N$，$\mu_k^{(N)}\ge\theta_k$，且 $\mu_k^{(N)}$ 关于 $N$ 非增；
2. $\mu_1^{(N)}\downarrow\theta$；若 $m\ge2$，还有 $\mu_2^{(N)}\downarrow\theta$；
3. 若 $m=1$，存在 $N_0$ 使 $N\ge N_0$ 时 $\mu_1^{(N)}<\theta+\delta\le\mu_2^{(N)}$，即 $\mu_1^{(N)}$ 单重，并有 (6.1) 的估计；
4. 若 $m\ge2$，$\mu_1^{(N)},\mu_2^{(N)}\to\theta$，第 3 条的论证失效；$\mu_1^{(N)}$ 是否单重不由 $A$ 决定。

*证明.* (1) 是型版 min–max：$E_N$ 含于型定义域故 $\mu_k^{(N)}\ge\theta_k$；$E_N\subset E_{N+1}$ 使取极小的族变大，故 $\mu_k^{(N)}$ 非增。(2) 第一句即 form core 的定义。第二句：取 $\ker(A-\theta)$ 中的标准正交对 $\xi^{(1)},\xi^{(2)}$ 与 form core 逼近 $\varphi^{(i)}$（$\lVert\varphi^{(i)}-\xi^{(i)}\rVert<\epsilon$，$Q[\varphi^{(i)}]<\theta+\epsilon$）；$\epsilon$ 小时二者线性无关，$V:=\operatorname{span}\{\varphi^{(1)},\varphi^{(2)}\}\subset E_N$（$N$ 大）是二维的，Gram 矩阵的扰动给出 $V$ 上 $Q[v]\le(\theta+C\epsilon)\lVert v\rVert^{2}$，故 $\mu_2^{(N)}\le\theta+C\epsilon$；再配合 (1) 的 $\mu_2^{(N)}\ge\theta_2=\theta$。(3) 即 `RZ-C` 证明的第 2 步（取 $\epsilon<\delta/2$，$N_0=N_\epsilon$）。(4) $m\ge2$ 给出 $\theta_1=\theta_2=\theta$，由 (2) 得两者都趋于 $\theta$；两者之差可正可零，不受 $A$ 控制。$\square$

> **$\epsilon$ 与 $N$ 的记账.** `CvS25` §6 的证明以 $\epsilon$ 为索引：先取 $\eta_\epsilon$，再令 $N$ 为其支撑半径 $N(\epsilon)$，最后写「$\epsilon\to0$ 时 $\xi_N$ 依范数收敛到 $\xi$」。但 $N(\epsilon)$ 不必单调，严格说那是以 $\epsilon$ 为指标的网。补上单调性即可：$E_N\subset E_{N+1}$ 使 $\mu_1^{(N)}$ 关于 $N$ 非增，上界 $\mu_1^{(N)}<\theta+\epsilon$ 对一切 $N\ge N_\epsilon$ 成立，下界 $\mu_2^{(N)}\ge\theta+\delta$ 对一切 $N$ 成立，于是 (6.1) 是关于 $N$ 的一致估计。`RZ-C` 的第 2 步即按此写。
>
> **可计算性.** (3) 中的 $N_0$ 由 form core 的逼近速度决定，本文不给出它的有效估计。

**引理 `RZ-TRUNC-EVEN`（$\xi_N$ 的偶性：`CvS25` 该步的正确论证）.** 设 §6.1 的设定成立，$\theta$ 单重孤立，$\xi$ 偶，$\epsilon<\delta/2$，$N\ge N_\epsilon$。则 $\gamma\xi_N=\xi_N$。

`CvS25` §6 在此处写：「偶函数构成 $L^{2}[0,L]$ 的闭子空间，$\xi$ 为偶，故 $\epsilon$ 足够小时 $\xi_N$ 也为偶。」按字面这不成立：与偶向量接近并不蕴含自身为偶；闭子空间只保证极限为偶。正确的论证有两条。

*证明 (a)（分次路线，用单重性）.* 对任意实分布 $\mathcal D$，由 (6.0)，$\psi$ 是奇函数（被积核含 $\sin(2\pi x(1-y/L))$），故 $b_{-n}=-b_n$，$a_{-n}=a_n$，$\lambda_{-n}=-\lambda_n$。于是 `CvS25` 引理 5.1(i) 适用：$\gamma Q_N=Q_N\gamma$，其中 $\gamma e_n=e_{-n}$（对应 $(\gamma h)(x)=h(L-x)$，因 $\gamma U_n=U_{-n}$），且 $\gamma E_N=E_N$。故 $\mu_1^{(N)}$ 单重 $\Rightarrow$ 其本征线 $\gamma$-不变 $\Rightarrow\gamma\xi_N=\pm\xi_N$。若 $\gamma\xi_N=-\xi_N$ 而 $\gamma\xi=\xi$，则 $\langle\xi,\xi_N\rangle=\langle\gamma\xi,\gamma\xi_N\rangle=-\langle\xi,\xi_N\rangle=0$，$\lVert\xi-\xi_N\rVert=\sqrt2$；而由 (6.1)，$\lVert\xi-\xi_N\rVert<\sqrt{2\epsilon/\delta}<1$。故 $\gamma\xi_N=\xi_N$。

*证明 (b)（投影路线，不调用 $\mu_1^{(N)}$ 的单重性）.* 由 `RZ-EVEN-APPROX` 取 $\eta_\epsilon$ 为偶，并设 $N$ 还满足 $\eta_\epsilon\in E_N$（这一路线只对这样的 $N$ 给出结论）；$Q_N$ 对应最小特征值的谱投影 $P$ 与 $\gamma$ 对易，故 $P\eta_\epsilon$ 为偶。由 $\mu_1^{(N)}\ge\theta$、$\mu_2^{(N)}\ge\theta+\delta$ 与 $Q[\eta_\epsilon]<\theta+\epsilon$，分解 $\eta_\epsilon=P\eta_\epsilon+(1-P)\eta_\epsilon$ 给出 $\lVert(1-P)\eta_\epsilon\rVert^{2}<\epsilon/\delta<1$，故 $P\eta_\epsilon\ne0$；取 $\xi_N:=P\eta_\epsilon/\lVert P\eta_\epsilon\rVert$。若 $P$ 的秩大于一，它给出基态空间中的一个偶向量；此路线仍需 $\theta$ 的孤立性来保证 $\mu_2^{(N)}\ge\theta+\delta$。$\square$

> 两条路线都只用 $Q$ 的 $\gamma$-不变性，而它对一切实分布自动成立。故 `CvS25` 这一步的结论正确，只是理由不成立。`RZ-C` 不需要这条引理（`RZ-A` 对宇称无要求），但若要保留 §8 意义上的「机制」，它是必需的。

### 6.3 退化极限：只假设「逐 $N$ 单重」能得到什么

若把假设从「$A$ 的基态单重」换成「对每个（或无穷多个）$N$，$Q_N$ 的最小特征值单重」，回答分三层：

1. 逐 $N$ 单重足以让每个 $\widehat{\xi_N}$ 的零点全实。这一步是纯有限维的，由 `RZ-A` 一次完成。
2. 它不足以把结论传到极限。Hurwitz 定理需要 $\widehat{\xi_N}$ 内闭一致收敛且极限不恒为零，即 $\xi_N$ 在 $L^{2}$ 中收敛到一个非零向量；这是 $\theta$ 的孤立性与单重性买下的（(6.1)），逐 $N$ 单重对此没有贡献。
3. 孤立性不可省。若 $\theta$ 不是孤立特征值（例如落在本质谱中），$\xi_N$ 可以弱收敛到 $0$，于是 $\widehat{\xi_N}\to0$ 内闭一致，Hurwitz 的前提失效。

在「孤立、有限重数」但不假设单重的中间地带，仍剩下一个非空的结论。

**命题 `RZ-C-DEGENERATE`（命题 C″）.** 设 §6.1 的设定成立，$\theta=\inf\operatorname{Sp}A$ 是孤立特征值，重数 $m<\infty$，谱隙 $\delta>0$，$G:=\ker(A-\theta)$。设存在无穷指标集 $\mathcal N\subset\mathbb N$，使 $N\in\mathcal N$ 时 $\mu_1^{(N)}$ 单重，$\xi_N$ 为其单位本征向量。则
1. $\operatorname{dist}_{L^{2}}(\xi_N,G)\to0$（$N\to\infty$ 沿 $\mathcal N$）；
2. $(\xi_N)_{N\in\mathcal N}$ 的 $L^{2}$ 子列极限集 $S$ 非空、紧，且 $S\subset\{\zeta\in G:\lVert\zeta\rVert=1\}$；
3. 每个 $\zeta\in S$ 的 $\widehat\zeta$ 是整函数且零点全实。

特别地，总存在一个基态，其 Fourier 变换的零点全实。若 $m=1$，则 $S=\{\xi\}$（$\xi_N$ 的相位取定后），本命题退化为 `RZ-C`。

*证明.* (1) 写 $\xi_N=P_G\xi_N+r_N$，$r_N\perp G$。型版谱分解给出 $\mu_1^{(N)}=Q[\xi_N]\ge\theta\lVert P_G\xi_N\rVert^{2}+(\theta+\delta)\lVert r_N\rVert^{2}=\theta+\delta\lVert r_N\rVert^{2}$；由 `RZ-TRUNC-SIMPLE` (2)，$\mu_1^{(N)}\to\theta$，故 $\lVert r_N\rVert\to0$。(2) $\dim G=m<\infty$，其单位球面紧；由 (1)，$\xi_N$ 到该球面的距离趋于 $0$，故有收敛子列，极限在球面上。(3) 设 $\xi_{N_k}\to\zeta$，$N_k\in\mathcal N$。每个 $Q_{N_k}$ 是型 (5.2)，$\mu_1^{(N_k)}$ 是最小特征值且单重，`RZ-A` 与 (1.5) 给出 $\widehat{\xi_{N_k}}$ 零点全实。由 (6.2)，$\widehat{\xi_{N_k}}\to\widehat\zeta$ 内闭一致；$\lVert\zeta\rVert=1$ 故 $\widehat\zeta\not\equiv0$；Hurwitz 定理。$\blacksquare$

> **读法.**
> - 单重性不是为了「让零点变实」（那由 `RZ-A` 在有限维完成）；它的作用是指定哪一个基态继承这个性质，并把子列收敛升级为全序列收敛。
> - 要 `CvS25` 定理 6.1 的字面结论（「$A$ 的基态 $\xi$ 的 $\widehat\xi$ 零点全实」），必须知道基态唯一，否则记号 $\xi$ 本身没有指称。
> - 要「存在某个基态使结论成立」，只需孤立性与沿一个子列的截断单重性。
> - `CvS25` 附录 A 的障碍（截断单重 $\not\Rightarrow$ 极限单重）打击的是第二条，对第三条无效。
>
> ⚠️ 两点不可混淆：(i) $m\ge2$ 时「$\mu_1^{(N)}$ 单重」是真正的额外假设，$A$ 不决定它（`RZ-TRUNC-SIMPLE` (4)）；只有 $m=1$ 时它才是推论（同 (3)）。所以「改为假设逐 $N$ 单重」不是更弱的假设体系，而是不同的假设体系。(ii) 本命题只断言 $S$ 中的元素有此性质，不断言 $G$ 的全部单位向量都有。
>
> **与 `CvS25` 附录 A 相容.** 在该例（$\mathcal D=\delta_0+2\pi b\sin(2\pi x)$，$L=1$）中，按事实 A.4（数值观察，`CvS25` 未给证明），极大特征值在极限的本征空间是 $\operatorname{span}\{\sin\pi x,\cos\pi x\}$（$m=2$），而 `CvS25` 命题 A.5(iii) 证明了 $f^{\pm}(x+\frac12)$ 的 Fourier 变换 $h^{\pm}$ 零点全实（极小侧的 $g^{\pm}$、$k^{\pm}$ 同）。这与本命题第 3 条一致；命题 A.5(iii) 只覆盖这两个特定向量，对 $G$ 中一般的 $a\sin\pi x+b\cos\pi x$ 未作断言，正好对应上面的 (ii)。

### 6.4 推论 C′

**推论 `RZ-C-KERNEL`（`CvS25` 定理 3.1 的对应改进；证明概要）.** 连续核情形（$h$ 为 $[-L,L]$ 上连续的实偶函数，$K$ 为核 $h(x-y)$ 的紧自伴算子）中，任何单重的非零极端特征值（最大或最小，不必模最大）的本征函数，其 Fourier 变换零点全实。

*证明概要.* 沿 `CvS25` 定理 3.1（`CvS25-T3.1` `THM`）的证明：用阶梯函数一致逼近 $h$，得有限秩算子 $R_n=\sum_{i,j}T_{ij}\lvert\chi_i\rangle\langle\chi_j\rvert\to K$（算子范数），其中 $T_{ij}=h_{\lvert i-j\rvert}$ 是实对称 Toeplitz 矩阵，$\chi_j$ 是长为 $\alpha$ 的区间的示性函数；在正交基 $\alpha^{-1/2}\chi_j$ 中 $R_n$ 的矩阵是 $\alpha T$。设 $\mu$ 是 $K$ 的单重非零极端特征值；它非零，故在 $\operatorname{Sp}K$ 中孤立，Cauchy 积分给出秩一谱投影 $P$ 与 $P_n\to P$，$\xi_n=P_n\xi$ 是 $R_n$ 在其相应极端特征值 $\mu_n$ 处的本征向量，$n$ 大时 $\mu_n$ 单重。取最大者时 $\mu_nI-\alpha T$、取最小者时 $\alpha T-\mu_nI$ 是半正定 Toeplitz 矩阵，核一维，由 $\xi_n$ 的系数张成；`CvS25` 命题 2.2（即其推论 1.1，Carathéodory–Fejér：`CvS25-C1.1` `THM`、`CvS25-P2.1` `THM`）给出核向量多项式的零点全在单位圆上。其后的零点计算与 Hurwitz 一步照搬。「模最大」在原证明中只用来挑出这个特征值。这里不用 `RZ-A`：Toeplitz 矩阵一般不满足 (3.1)。本文没有逐行写出各步，故只给概要。$\square$

---

## 7 与 `CvS25` 原证明的逐条对照

| 环节 | `CvS25`（定理 5.6／6.1） | 本文（`RZ-A`／`RZ-C`） |
|---|---|---|
| 对称性假设 | $J=\{-N,\dots,N\}$，$\lambda_{-j}=-\lambda_j$，$a$ 偶，$b$ 奇 | 全部不要；$\Lambda$ 任意两两不同 |
| 宇称算子 $\gamma$ | 枢纽（引理 5.1(i)：$Q\gamma=\gamma Q$，$D\gamma=-\gamma D$） | `RZ-A` 中不出现；只在 `RZ-TRUNC-EVEN` 中作为可选工具 |
| $c_\beta=\langle\beta,\xi\rangle$ | $=0$（$\beta$ 奇、$\xi$ 偶），是引理 5.2(i) 的前提 | 任意；经 `RZ-BASIC` 进入恒等式 |
| $c_\eta\ne0$ 的来源 | $D\xi$ 奇、$\ker Q$ 偶 $\Rightarrow D\xi\notin\ker Q\Rightarrow QD\xi\ne0\Rightarrow c_\eta\ne0$ | 不预设；由 `RZ-NO-DOUBLE-ZERO` 得 $(c_\eta,c_\beta)\ne(0,0)$，分两种情形 |
| 扰动向量 | $w=\eta$（归一化后） | $w$ 在 $\operatorname{span}\{\eta,\beta\}$ 的仿射直线 $\langle w,\xi\rangle=1$ 上；`RZ-SPAN` 证明不可能更多 |
| 特征多项式 | $-sP_\xi(s)$ | $-s[uP_\xi+vP_{b\xi}]$ |
| 结论的取得 | 直接（谱即根） | 情形 1 直接；情形 2 经 $u\to\infty$ 的 Hurwitz 极限 |
| 情形 $c_\eta=c_\beta=0$ | 不出现 | 证明其不可能 |
| 核的口径 | 正文写算子核 | form core（§6.0；这是实际所需，也是 `CC21` 引理 2.2 所给） |
| 截断 $Q_N$ 的定义 | 未区分 | 型的限制 $Q\vert_{E_N}$，不是 $P_NAP_N$ |
| $\xi_N$ 的偶性 | 「偶函数是闭子空间」，按字面不成立 | `RZ-TRUNC-EVEN` 的 (a)(b)；`RZ-C` 不需要 |
| $\epsilon$ 与 $N$ | 以 $\epsilon$ 为索引，$N=N(\epsilon)$ | 补单调性，化为真正的 $N\to\infty$（§6.2 的注） |
| 极限单重性的角色 | 未分析 | `RZ-C-DEGENERATE`：指定基态并升级收敛，不负责实根性 |

> 一句需要修订的通行表述是：「步骤 2 是全部关键：奇偶性把 $D\xi$ 推出核之外；若无分次结构，机制不成立。」更准确的是：若无分次结构，**机制**（谱实现）在 $c_\eta=0$ 时确实不成立，但**结论**（零点全实）仍然成立，代价是它只作为极限得到。这一区分是 §8 的全部内容。

---

## 8 这个改进买到了什么、没买到什么

### 8.1 偶性在 `CvS25` 与 `CCM25` 中是同一个用途

两处看似不同的偶性假设服务于同一个不等式 $c_\eta\ne0$：

| 出处 | 字面要求 | 实质 |
|---|---|---|
| `CvS25` 引理 5.2 | $\xi$ 偶，归一化 $\langle\eta,\xi\rangle=1$ | $c_\eta=\langle\eta,\xi\rangle\ne0$ |
| `CCM25` 定理 5.10 | $E_N=\ker\delta_N\oplus\mathbb C\xi$ | $\langle\delta_N,\xi\rangle\ne0$，而 $\delta_N=L^{-1/2}\eta$（`CCM25-C5.6`） |
| 端点字典（`A-ENDPOINT-DICTIONARY` `THM`） | $\xi$ 偶 $\Rightarrow\langle\eta,\xi\rangle=L^{1/2}\xi(a)$ | $c_\eta$ 就是端点值 |
| 奇扇区 | $E_N$ 的每个奇向量在端点取零（$h_n\propto\sin\omega_nx$，$\sin\omega_na=\sin\pi n=0$） | 奇 $\Rightarrow c_\eta=0$ |

所以在对称设定下，$\xi$ 奇 $\iff c_\eta=0\iff$ 端点值为零，即 `RZ-A` 的情形 2 恰好就是「奇扇区赢」的分支。

### 8.2 保住的是结论，丢掉的是机制

**命题 `RZ-COSTS`.** 在 `RZ-A` 的设定下设 $c_\eta=0$。则：(α) $\deg P_\xi\le n-2$，而对每个使 $D'_w$ 对 $Q$-半内积自伴的 $w$，$\det(D'_w-\,\cdot\,)$ 的次数恒为 $n$；(β) 由 `RZ-SPAN`，这样的 $w$ 只能是 $u\eta+c_\beta^{-1}\beta$。因此 $\widehat\xi$ 的零点不是任何 $D'_w$ 的谱：结论（零点全实）保住，机制（零点等于一个显式自伴算子的谱）丢失。

*证明.* (α) 由 (1.3) 与 $\det(D'_w-s)$ 的首项 $(-s)^{n}$。(β) 由 `RZ-SPAN` 与 $c_\eta=0$：$\langle w,\xi\rangle=vc_\beta=1$。由 (4.1)，$\det(D'_{w_u}-s)=-sF_u(s)$，$\deg F_u=n-1>\deg P_\xi$，故 $\operatorname{Sp}D'_{w_u}$ 不可能等于 $\{0\}$ 并上 $P_\xi$ 的根（按重数计）。$\square$

> 数值上（§10，`history/audit_thirty-sources/originals/numerics/v8_escape.py`）：在奇基态实例中，随 $u\to\infty$，$\operatorname{Sp}D'_{w_u}$ 中恰有一个特征值以 $\asymp u$ 的速度逃逸到无穷（符号依实例而定；实例 1 在 $u=10,10^{3},10^{5}$ 处为 $-65.6$、$-6.55\times10^{3}$、$-6.55\times10^{5}$，实例 2、3 向 $+\infty$ 逃逸）；除去恒为零的一个特征值，其余 $n-2$ 个收敛到 $P_\xi$ 的根。这就是那个「少掉的一次」。

`CCM25` 定理 5.10 要的正是机制：它的结论是 $D_{\log}^{\lambda,N}=D_{\log}^{\lambda}-\lvert D_{\log}^{\lambda}\xi\rangle\langle\delta_N\rvert$ 自伴，正则化行列式等于 $-i\lambda^{-iz}\widehat\xi(z)$，且 $\widehat\xi$ 的零点等于其谱。没有 $\langle\delta_N,\xi\rangle\ne0$，这个算子写不出来。

### 8.3 `CCM25-GAP1` 的偶性需求没有被移除

`RZ-C` 对 A 路线的正确定位：
1. 它不缩小 `CCM25-GAP1` 的交付物（仍需偶单重）。
2. 它消除一个误解——「若基态是奇的，`CvS25` 的结论就没有了」。结论仍在，没有的是谱实现。
3. 在只要求单重性的陈述下，`CvS25` 侧的结论对两个分支都成立，两分支的差别被压缩到「机制是否存在」这一点上。
4. 它不触及 `CvS25` 附录 A 的障碍（截断单重 $\not\Rightarrow$ 极限单重，`CvS25-A4` `WARN`）；`RZ-C-DEGENERATE` 只说明该障碍打击的是「指称哪一个基态」，不打击「存在某个基态」。
5. 它不触及完备性障碍：`RZ-A` 是算术盲的（对 Beurling 数据逐字成立），不可能单独完成偶单性。它是一件工具，不是一个判据。

---

## 9 两个层次：`CvS25` 定理 5.6／6.1 与 `CCM25` 的 $N$ 极限

### 9.1 同一个「单重 ＋ 偶」施加在三个对象上

| 出处 | 工作对象 | 「单重 ＋ 偶」施加于 | 结论 |
|---|---|---|---|
| `CvS25` 定理 5.6 | 型 (5.2) 矩阵 $Q_N$，固定 $N$ | $Q_N$（$\ker Q_N$ 一维且偶） | $P_{\xi_N}$ 实根 |
| `CvS25` 定理 6.1 | 算子 $A$，$N=\infty$ | $A$（$\inf\operatorname{Sp}A$ 单重孤立、本征函数偶）；$Q_N$ 的单重性与 $\xi_N$ 的偶性是推论（`RZ-TRUNC-SIMPLE`、`RZ-TRUNC-EVEN`） | $\widehat\xi$ 零点全实 |
| `CCM25` 定理 5.10 | $D_{\log}^{\lambda,N}$，固定 $N$ | $Q_N=QW_\lambda^{N}$（经 `CvS25` 定理 5.6） | $\widehat\xi$ 零点全实且等于 $\operatorname{Sp}D_{\log}^{\lambda,N}$ |

源文称已对照 `CCM25` 原文（§5.6）核对：定理 5.10 的三条是 (1) $D_{\log}^{\lambda,N}$ 在 $E'_N\oplus E_N^{\perp}$ 上自伴，其中 $E'_N=E_N/\mathbb C\xi$ 上的内积由 $QW_\lambda^{N}-\epsilon_N\langle\cdot\mid\cdot\rangle$ 的限制给出；(2) $\det_{\rm reg}(D_{\log}^{\lambda,N}-z)=-i\lambda^{-iz}\widehat\xi(z)$；(3) $\widehat\xi$ 整、零点全实，且等于 $\operatorname{Sp}D_{\log}^{\lambda,N}$。这与索引记录 `CCM25-T5.10` `THM-COND` 的结论一致。

> **关键观察.** `CCM25` 全程停在有限 $N$，用的是 `CvS25` 定理 5.6，不是定理 6.1。因此 `CCM25` 中的 $\xi$ 是截断型 $QW_\lambda^{N}$ 的基态，$\epsilon_N$ 是截断型的最小特征值；那里的「单重 ＋ 偶」是对 $Q_N$ 的要求，与 `CvS25` 定理 6.1 的假设（施加于 $A$）不是同一句话，不可互相搬运。

### 9.2 `CCM25` §7 的两个极限与定理 C 的覆盖

**注 `RZ-L1-COVERAGE`.** `CCM25` §7 提出两个极限，两者都未证明（紧随其后的 `CCM25` §8 标题即「The missing steps」）：
- **(L1)** 固定 $\lambda$，$N\to\infty$：$\det_{\rm reg}(D_{\log}^{\lambda,N}-z)$ 应收敛到 $-i\lambda^{-iz}\widehat{\xi_\lambda}(z)$，$\xi_\lambda$ 是无穷维型 $QW_\lambda$ 的基态；
- **(L2)** $\lambda\to\infty$：$\widehat{\xi_\lambda}$ 乘以适当常数后，在带 $\{\lvert\operatorname{Im}z\rvert<\frac12\}$ 的闭子带上一致收敛到 $\Xi$。

两者合起来再用一次 Hurwitz 即得 RH。`RZ-C` 对 (L1) 的覆盖：
1. ✅ 函数收敛部分已有：由 (6.1)，$\xi_N\to\xi_\lambda$ 于 $L^{2}$，速率 $\sqrt{2\epsilon/\delta}$；由 (6.2)，$\widehat{\xi_N}\to\widehat{\xi_\lambda}$ 内闭一致。代价是它建立在「$\inf\operatorname{Sp}A_\lambda$ 单重孤立」之上。
2. ⚠️ **归一化常数尚缺**：`CCM25` 定理 5.10(2) 中的 $\xi$ 按 `CvS25` 引理 5.2 的归一化取 $\langle\delta_N,\xi\rangle=1$（即 $c_\eta=\langle\eta,\xi\rangle=L^{1/2}$），不是 $\lVert\xi\rVert=1$；而 $\delta_N=L^{-1/2}\sum_{\lvert n\rvert\le N}V_n$ 随 $N$ 变化（$\lVert\delta_N\rVert=((2N+1)/L)^{1/2}$；在 $E_N$ 上它就是端点求值 $\langle\delta_N,\xi\rangle=\xi(\lambda)$，`CCM25-C5.6` `THM`）。由单位向量的收敛推出 $\det_{\rm reg}$ 的收敛，还需要 $c_\eta^{(N)}:=\langle\eta,\xi_N\rangle=L^{1/2}\langle\delta_N,\xi_N\rangle\to c\ne0$（$\xi_N$ 取单位归一化），即 $\xi_\lambda$ 的 Fourier 级数在端点处收敛且不退化——这是 `CCM25` §5.3 的 Dirichlet 核分析所处理的对象。本文不提供这一步。按 §8.1 的端点字典应有 $c=L^{1/2}\xi_\lambda(0^{+})$；对去极点型，`route-a/papers/polefree-weil-form.md` 的 `PF-GROUND` 给出基态 a.e. 严格为正，这使 $c\ne0$ 可信但未证。`UNVER-L1-NORMALISATION` `CLOSED`（原文的 $\delta_N$ 如上，`CCM25-C5.6`）；而 $c^{(N)}\to c\ne0$ 这一目标已被 `BLOCKED-A-ENDPOINT-CONSTANT-LIMIT` `WARN` 判否（实测 $c^{(N)}\asymp(\log N)^{-1/2}\to0$，`A-ENDPOINT-CONSTANT-DECAY-NUM`）。
3. ❌ 不覆盖 (L2)，也不覆盖 `CvS25` 附录 A 的障碍：`RZ-A`／`RZ-C` 是算术盲的。

(L2) 是原论文的闭子带加强预期。对 RH 的充分极限只需在整个开临界带内局部一致；固定实区间识别或对数尺度向量误差的条件归约见 `route-a/overview.md` §A.3.4 的 `A-GAP2-REAL-AXIS-REDUCTION` `THM-COND`、`A-GAP2-LOG-L2-REDUCTION` `THM-COND`。它们没有结清 `CCM25-GAP2` `OPEN`；`ANTI-DIRECT-RHHARD` 仅保留历史标识，不再限制选题。

> 所以在「$A_\lambda$ 的基态单重孤立」之下，(L1) 的函数收敛部分已不是开放问题——`CvS25` 定理 6.1 的证明就是它的证明（`RZ-C` 还去掉了偶性），只是 `CvS25` 与 `CCM25` 都没有把这条线画出来。剩下三件事：(a) 单重孤立性本身（`CCM25-GAP1` `OPEN`；去极点版由 `PF-GROUND` 兑现，全型仍开放）；(b) 上面的归一化常数；(c) (L2)。

---

## 10 数值

数值只作佐证，不承担论证：`RZ-A`、`RZ-C`、`RZ-C-DEGENERATE` 的地位来自 §3–§6 的证明。脚本与合并输出是原件，在 `98-SOURCES/originals/numerics/`；随机种子固定。在 Python 3.11.15、numpy 2.4.4、mpmath 1.3.0、sympy 1.14.0 下重跑全部脚本，除去文件头与各脚本的标题行，97 行非空结果与原件的合并输出 `history/audit_thirty-sources/originals/numerics/numerics-output.txt` 逐行一致。

| 脚本 | 核验的陈述 | 方法与规模 | 结果 |
|---|---|---|---|
| `history/audit_thirty-sources/originals/numerics/v1_identities.py` | `RZ-SHIFT-EQ`；`RZ-BASIC`；`RZ-QSELFADJ` 的反对称部分 | 位移方程用精确有理数，300 个随机无对称性实例，$n\in[3,8)$；另两项用 mpmath 60 位，各 120 个实例，$n\in[5,10)$；$w$ 取在 $\operatorname{span}\{\eta,\beta\}$ 内的仿射直线 $\langle w,\xi\rangle=1$ 上，此时 (3.3) 两边为零，检验的只是 (i)$\Rightarrow$(ii)（脚本注释称该项「对任意 $w$ 成立」，不对，见 `RZ-QSELFADJ` 后的注） | 0 处不符；最大绝对误差 $2.46\times10^{-59}$、$3.24\times10^{-57}$ |
| `history/audit_thirty-sources/originals/numerics/v4_det.py` | `RZ-DET`（含未归一化的一般式） | 60 位，80 个实例、每例 5 个随机 $s$ | 最大相对误差 $5.38\times10^{-58}$；一般式 $5.36\times10^{-58}$ |
| `history/audit_thirty-sources/originals/numerics/v5_realroots.py` | `RZ-A`：(a) 无对称性 $8\times8$ 最小本征向量；(b) 最大本征向量；(c) 对称设定的基态；(d)(e) 对照组：中间本征向量；另按基态宇称分组 | 各 2000 个实例；分组部分 4000 个对称实例（$N=5$） | (a)(b)(c) 非实根 0；对照组非实根 1558／2000 与 1882／2000，说明检验非平凡；偶基态 2544 例、奇基态 1456 例，两组都 0 非实根，奇组 $\lvert c_\eta\rvert\le1.43\times10^{-12}$，即情形 2 出现 |
| `history/audit_thirty-sources/originals/numerics/v7.py` | `RZ-NO-DOUBLE-ZERO`；`RZ-B` | 两组各 1500 个实例 × 25 个角度 | $c_\eta=c_\beta=0$ 出现 0 次；$c_\eta=0$ 出现 495 次（全在对称组）；铅笔全部实根 |
| `history/audit_thirty-sources/originals/numerics/v8_escape.py` | `RZ-COSTS` | 3 个奇基态实例，$u\in\{0,10,10^{3},10^{5}\}$ | 一个特征值以 $\asymp u$ 逃逸；除恒为零的一个外，其余收敛到 $P_\xi$ 的根 |
| `history/audit_thirty-sources/originals/numerics/v9_sampling.py` | `RZ-SAMPLING` | mpmath 40 位，$L\in\{1,2.7,0.61\}$，各 6 个复 $z$，与数值积分对比 | 最大相对误差 $3.97\times10^{-41}$ |

读法：
- 位移方程是精确有理数计算；恒等式与采样公式是高精度实例核验；定理 A、推论 B 与 `RZ-COSTS` 的几项是随机抽样，报告的是「在这些实例中没有反例」。
- `history/audit_thirty-sources/originals/numerics/v1_identities.py` 里还有一行秩一行列式的检验，中途降为双精度（报 $4.47\times10^{-10}$）；该项的数字以 `history/audit_thirty-sources/originals/numerics/v4_det.py` 为准。
- ⚠️ **浮点伪根**（审计 CV-26）：`history/audit_thirty-sources/originals/numerics/v8_escape.py` 打印的 $P_\xi$ 的根里各有一个 $10^{15}$ 量级的数（$-6.55\times10^{15}$、$5.52\times10^{14}$、$3.32\times10^{15}$），同一行报 $\deg P_\xi=10$。这是浮点伪根：这些实例的 $c_\eta$ 在浮点下是 $10^{-15}$ 到 $10^{-14}$ 量级而不是精确的零，于是首项系数 $(-1)^{n-1}c_\eta$ 留下一个极小的非零值，产生一个约为 $1/c_\eta$ 量级的根。精确算术下 $c_\eta=0$，$\deg P_\xi\le n-2=9$，这个根不存在。
- 未覆盖：`RZ-TRUNC-SIMPLE`、`RZ-TRUNC-EVEN` 与 `RZ-C-DEGENERATE` 是无穷维的谱论陈述，脚本不覆盖，它们的证明不依赖数值。`RZ-TRUNC-EVEN` (a) 的有限维结构部分（任意实分布给出 $b_{-n}=-b_n$、$a_{-n}=a_n$、$\gamma Q_N\gamma=Q_N$，$\mu_1^{(N)}$ 单重时 $\gamma\xi_N=\pm\xi_N$）由 (6.0) 直接可见；源文称另有一次独立复核（三个点质量加随机密度，$N=6$，五个实例），包内没有对应的脚本。

---

## 11 开放点

1. **form core（一般情形）.** `RZ-C` 的设定要求给定的闭型等于三角多项式上的型的闭包，即三角多项式是它的 form core；`CvS25` 定理 6.1 站在同一条假设上（它要的算子核更强）。对一般实分布没有判据：三角多项式上的型未必可闭、未必下有界。本语料用到的两种情形已证明：全型由 `CC21` 引理 2.2 与 `CCM25-P3.3` `THM`，去极点型由 `PF-REALIZE` 与 `PF-DIST`。
2. **归一化常数**（§9.2 的「归一化常数尚缺」）. $c_\eta^{(N)}=\langle\eta,\xi_N\rangle$ 的 $N\to\infty$ 极限存在且非零——这是把 `RZ-C` 的 $L^{2}$ 收敛转成 (L1) 中 $\det_{\rm reg}$ 收敛所缺的一步，对应 `CCM25` §5.3 的 Dirichlet 核分析。
3. **对偶单性真正要紧的.** `CvS25` 附录 A 的障碍、谱底隙、$N$-一致的次小特征值下界。`RZ-A`／`RZ-C`／`RZ-C-DEGENERATE` 对这些都没有贡献；`RZ-C-DEGENERATE` 只把障碍的打击面收窄到「指称哪一个基态」。
4. **与经典理论的接口.** `RZ-A` 的机制「在辅助正定度量下自伴 $\Rightarrow$ 零点全实」是 Hermite–Biehler 定理、Krein 弦理论与 de Branges 空间的核心思想；型 (5.2) 矩阵是 Loewner 矩阵（Donoghue 1974 列于 `CvS25` 的参考文献，正文未引）。应厘清 `RZ-A` 与 Loewner 定理（算子单调 $\iff$ 全部 Loewner 矩阵半正定）以及 Hermite–Biehler、de Branges 经典结果的边界。
5. **低优先级.** `CvS25` 命题 2.2 的小缺口、附录 B 以图代替不等式等表述层面的问题。`CvS25` 注 4.3 自承摘要与定理 1.2 的表述「slightly imprecise」（$\delta_0'$ 的对称化为零但二次型非零），精确陈述是定理 6.1。

---

## 12 `CvS25` 的勘误与表述问题

**注 `RZ-ERRATA`.** 下列问题都不进入 `RZ-A`／`RZ-C` 的任何一步。

1. **引理 7.3 的常数.** 陈述写
$$\frac{d^{n}}{dt^{n}}\operatorname{tr}f(D+tR)\Big|_{t=0}=n!\sum R_{i_1i_2}\cdots R_{i_ni_1}\,f'[\lambda_{i_1},\dots,\lambda_{i_n}]$$
（$f'$ 在 $n$ 个节点上的均差；`history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 的摘录同），而其证明的结尾写 $n!\sum R_{i_1i_2}\cdots R_{i_ni_1}\,f[\lambda_{i_1},\dots,\lambda_{i_n},\lambda_{i_1}]$（$f$ 在 $n+1$ 个节点上的均差，首尾重复）。二者相差一个因子 $n$：由 $\sum_{k=1}^{n}f[x_1,\dots,x_n,x_k]=f'[x_1,\dots,x_n]$（对各节点同时平移求导）与 $R_{i_1i_2}\cdots R_{i_ni_1}$ 在指标轮换下不变，证明版等于 $(n-1)!\sum R_{i_1i_2}\cdots R_{i_ni_1}\,f'[\lambda_{i_1},\dots,\lambda_{i_n}]$。证明版是对的：取 $n=2$、$f(x)=x^{2}$、$D=\operatorname{diag}(\lambda_1,\lambda_2)$、$R=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，真值 $\frac{d^{2}}{dt^{2}}\operatorname{tr}(D+tR)^{2}=2\operatorname{tr}R^{2}=4$，证明版给 $2!\cdot2\cdot1=4$，陈述版给 $2!\cdot2\cdot2=8$。$n=1$ 时两者一致，不能用来判定。所以陈述的常数应为 $(n-1)!$，或改用证明版的写法。
2. **§4.3 的因子 $\frac12$.** `CvS25` §4.3 写 $\frac12\frac{d^{2}}{dt^{2}}\operatorname{tr}f(D+tA)\vert_{t=0}=\sum_{i,j}A_{ij}A_{ji}q_{ij}$，其中 $b_i=f'(\lambda_i)$、$a_i=f''(\lambda_i)$。正确的是不带 $\frac12$ 的版本：
$$\frac{d^{2}}{dt^{2}}\operatorname{tr}f(D+tA)\Big|_{t=0}=\sum_{i,j}A_{ij}A_{ji}\,q_{ij}.$$
证明：$\frac{d}{dt}\operatorname{tr}f(D+tA)=\operatorname{tr}\bigl(f'(D+tA)A\bigr)$；再求导，由 Daleckii–Krein 公式 $\frac{d}{dt}f'(D+tA)\vert_0$ 在 $D$ 的本征基中的 $(i,j)$ 元是 $A_{ij}\,(f')[\lambda_i,\lambda_j]$，而 $(f')[\lambda_i,\lambda_j]=\frac{b_i-b_j}{\lambda_i-\lambda_j}=q_{ij}$（$i\ne j$），$(f')[\lambda_i,\lambda_i]=f''(\lambda_i)=a_i=q_{ii}$；取迹即得。这与第 1 条改正后的公式在 $n=2$ 时一致（$1!\sum R_{ij}R_{ji}f'[\lambda_i,\lambda_j]$），也与 `CvS25` 命题 7.5 一致：据 `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 摘录中的按语，原文写的正是不带 $\frac12$ 的二阶导数；那条按语称「因子 2 隐含」，依据的是未改正的引理 7.3 陈述，不成立。
3. **定理 6.1 的核口径.** 正文写算子核，实需 form core：§6.0 改口径，并把 $Q_N$ 定义为型的限制；证明不变。
4. **§6 证明的偶性步.** 「偶函数是闭子空间」按字面不成立：`RZ-TRUNC-EVEN` 给出两条正确论证，结论正确。
5. **§6 证明的极限步.** 以 $\epsilon$ 为索引，$N(\epsilon)$ 不必单调：§6.2 的注补单调性，化为真正的 $N\to\infty$。
6. **摘要与定理 1.2.** 作者自承「slightly imprecise」（`CvS25` 注 4.3），以定理 6.1 为准。

> 源文把第 1、2 条标为 `THM-CA`，称以 40 位精度的随机实例数值验证；包内没有对应的脚本，所以本文不用这个标签。源文还把第 1 条的陈述转述成 $f[\lambda_{i_1},\dots,\lambda_{i_n}]$（没有导数），据 $n=1$ 判陈述版错，并称常数 $n!$ 无误；这一转述与 `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 摘录的原式不符，本文按原式改正。第 1、2 条的结论在上面给出了证明。

---

## 附录 A　旧编号与标签的对照

原件 `history/audit_thirty-sources/originals/real-zeros-simplicity.md` 的编号：

| 旧编号 | 标签 | 备注 |
|---|---|---|
| 定义 1.1 | 定义 1.1 | |
| 注 1.2 | §1.1 的注 | |
| 定义 1.3、1.4、1.5 | 定义 1.2、1.3、1.4 | 编号顺移 |
| 引理 1.6，式 (1.4) | `RZ-SAMPLING` | |
| 推论 1.7，式 (1.5) | `RZ-ZERO-SET` | |
| 注 1.8 | §1.2 末的注 | |
| 引理 1，式 (3.1) | `RZ-SHIFT-EQ` | |
| 引理 2，式 (3.2) | `RZ-BASIC` | |
| 引理 3，式 (3.3) | `RZ-QSELFADJ` | 前提加上 $w\in\operatorname{span}\{\eta,\beta\}$；补写 $D\xi\ne0$ |
| 引理 4，式 (3.4) | `RZ-DET` | |
| 引理 5 | `RZ-SPAN` | |
| 引理 6 | `RZ-NO-DOUBLE-ZERO` | |
| 定理 A，式 (4.1) | `RZ-A` | |
| 推论 B | `RZ-B` | |
| 引理 6.0 | `RZ-EVEN-APPROX` | |
| 定理 C，式 (6.0)–(6.2) | `RZ-C` | |
| 命题 6.2 | `RZ-TRUNC-SIMPLE` | |
| 注 6.3 | §6.2 的注 | |
| 引理 6.4 | `RZ-TRUNC-EVEN` | |
| 命题 C″ | `RZ-C-DEGENERATE` | |
| 推论 C′ | `RZ-C-KERNEL` | 只给概要 |
| §8.2 的结论 | `RZ-COSTS` | 源文未单独编号 |
| §9.2 | `RZ-L1-COVERAGE` | |
| §10 的数值编号 | §10 按脚本名列出 | |
| §12 | `RZ-ERRATA` | 源文的 `THM-CA` 标签不沿用 |

---

## 附录 B　与语料其它文件的重叠

| 标签 | 语料尝试文件 `route-a/legacy/attempts/object/type52-parity-free-real-zeros.md` | 索引记录 | 差别 |
|---|---|---|---|
| `RZ-SHIFT-EQ` … `RZ-NO-DOUBLE-ZERO` | 引理 1–6 | `CvS25-L5.1` `THM`、`CvS25-L5.3` `THM`（原版） | 该文件的引理 3 同样在证明中取 $w=u\eta+v\beta$ 而陈述未限定；$D\xi\ne0$ 指向引理 6 |
| `RZ-A` | 定理 A | `CvS25-T5.6-NOPARITY` `THM-COND`；`CvS25-T5.6` `THM-COND`（原版） | 内容相同 |
| `RZ-B` | 推论 B | `CvS25-PENCIL-INTERLACE` `THM-COND` | 内容相同 |
| `RZ-C` | 定理 C | `CvS25-T6.1-NOPARITY` `THM-COND`；`CvS25-T6.1` `THM-COND`（原版，含本质自伴与偶性） | 该文件把截断写作 $P_NAP_N$（已登记更正），本文与该记录取型的限制（审计 CV-4） |
| `RZ-TRUNC-SIMPLE` | — | `A-INFDIM-IMPLIES-FINITE` `THM` | 该记录取「型的限制」，偶性一半点名 `RZ-TRUNC-EVEN` (a)，并写明 $N_0$ 不可有效计算，与本文一致（审计 CV-7） |
| `RZ-C-KERNEL` | 推论 C′ | `CvS25-T3.1-EXTREME` `THM`（完整证明）；`CvS25-T6.1-NOPARITY` 的 concl 只陈述推论 | 该文件的概要说「只把对截断矩阵的调用从 `CvS25-T5.6` 换成定理 A」；`CvS25` 定理 3.1 的证明用的是 Toeplitz 矩阵与命题 2.2，不用定理 5.6，本文按后者改写了概要 |
| `RZ-COSTS` | 定理 D | `CvS25-NOPARITY-COSTS` `THM` | 该文件把它列为定理并给出证明；本文按源文的 §8.2 写成命题 |
| `RZ-L1-COVERAGE` | §7 | `UNVER-L1-NORMALISATION` `CLOSED`（由 `CCM25-C5.6`） | 本文 §9.2 的「归一化常数尚缺」一项给出 `CCM25` 定理 5.10(2) 的归一化 |

