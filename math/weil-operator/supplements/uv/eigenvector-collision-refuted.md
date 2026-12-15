---
rev: 10
route: A
area: uv
records: [A-MULT-TRANSPORT, A-NO-COLLISION-NO-JORDAN, BLOCKED-A-EIGENVECTOR-COLLISION, CM22-DARBOUX-NOT-L2, CM22-DIRAC-NORMAL, CM22-NUM-LOWLYING, CM22-NUM-ZERO-NOT-EIGENVALUE]
supersedes: []
outcome: REFUTED
summary: 本征向量碰撞的前提为假：在 CM22 的内积下本征向量标准正交，与两虚本征值多接近无关（`CM22-DIRAC-NORMAL`）；Jordan 块 $\iff0\in\mathrm{Sp}$，$\lambda=\sqrt2$ 处数值上 $0\notin\mathrm{Sp}$（`CM22-NUM-ZERO-NOT-EIGENVALUE`）；`CM22-DIRAC-NOT-SKEW` 的计算不在 CM22 的空间里（$\xi'_\mu\notin L^2(dx)$，`CM22-DARBOUX-NOT-L2`）。E2 的算子半边由 CM22 选定的内积推出（CM22 未陈述）；余下的在代数半边：乘法只能在 span 上定义（`A-MULT-TRANSPORT`）。经碰撞制造 Jordan 块的路线判否（`BLOCKED-A-EIGENVECTOR-COLLISION`，`A-NO-COLLISION-NO-JORDAN`）；低位虚本征值与零点的偏差（`CM22-NUM-LOWLYING`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：CM22 自选内积下正交 2×2 块直和、负谱斜自伴及零点处 Jordan 的准确命题；转移导数 xi_prime 不在原 L2(dx) 的 Wronskian／端点证明；由选错内积导致旧判否失效的逐项更正及负谱算子半边完成情况 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# E2 · 命题 theorem_thirty_seven_point_two 的检验：本征向量正交与间距无关、共线不可能——$\not D_w$ 在 CM22 自己的内积下是正交块直和（负谱部分斜自伴；整体正规 $\iff0\notin\mathrm{Sp}$）；`theorem_thirty_five` 的判否用错了内积，E2 的算子半边由 CM22 §4 一句话做完

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-MULT-TRANSPORT` `THM`
> - `A-NO-COLLISION-NO-JORDAN` `THM`
> - `BLOCKED-A-EIGENVECTOR-COLLISION` `WARN`
> - `CM22-DARBOUX-NOT-L2` `THM`
> - `CM22-DIRAC-NORMAL` `THM`
> - `CM22-NUM-LOWLYING` `NUM`
> - `CM22-NUM-ZERO-NOT-EIGENVALUE` `NUM`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `CM22-DIRAC-NOT-SKEW` `WARN`；角色由 `CM22-DIRAC-NORMAL` 接替
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - H2 与 §1.2 的引文：CM22 原文（PNAS 出版版，命题 4.3 证明末，第 6 页左栏）为「We choose the inner product on $\tilde{\mathcal H}^{+}$ for which $\mu^{-1/2}\widetilde\xi_\mu$ form an orthonormal basis.」文字与指数与引文一致，符号是转写：原文的空间是上标 $+$ 的 $\tilde{\mathcal H}^{+}$，向量是 $\widetilde\xi_\mu$，没有撇号。本文件的 $\xi'_\mu:=(\nabla-w)\xi_\mu$ 是原文 $\widetilde\xi_\mu$ 的转写，不是导数；本文件的 $W'^{sa}_+$、$\mathcal H_+$ 在原文作 $W'^{+}_{\rm sa}$、$\mathcal H^{+}$。核验记录：`sources/audit_thirty/literature-ledger/cm22.md`。
> - §1.2 所记的核验方式（「经摘录工具两次独立提取」）与 §5.1 末的 ⚠️ 段：该内积句已按出版版 PDF 第 6 页的 500 dpi 页面图像逐字核对（`CM22-P4.3` 的 `src`；`sources/audit_thirty/literature-ledger/cm22.jsonl#Q-A03`；读的是页面图像，不是纸本）：句子在命题 4.3 的证明末，文字与指数与引文一致。§5.1 的翻转有原文依据，不只是两次摘录一致。
> - 定理 A(i) 的间距，§0 CLAIM、§3「数值补充」、DEP 下的非 `THM` 输入清单与 §8 表 C′ 行中的「$0\notin\mathrm{Sp}\,W'^{sa}_+$」：(i) 所列 $6.87,5.28,4.55,4.11$ 是 $2\not D$ 的相邻虚本征值 $2|\mu_n|^{1/2}$ 的间距，平均间距为 $2\pi/\log\frac{t}{2\pi}$（$t=2|\mu|^{1/2}$；`CM22-T5.1` 数的是 $2\not D$ 的本征值；单个间距没有这样的渐近式）；$\not D_w$ 自己的虚本征值 $\pm i|\mu|^{1/2}$ 的间距是它的一半（平均 $\pi/\log\frac{t}{2\pi}$），前五个本征值之间为 $3.43,2.64,2.28,2.06$。「$0\notin\mathrm{Sp}\,W'^{sa}_+$」只在 $\lambda=\sqrt2$ 处数值核过（H4；`CM22-NUM-ZERO-NOT-EIGENVALUE` `NUM`），其它 $\lambda$ 未查：「整个 $\not D_w$ 正规、完全没有 Jordan 块」只在 $\lambda=\sqrt2$ 处有数值支持，状态是 `NUM`（未区间化，不是 `THM-CA`）；「Jordan 块 $\iff0\in\mathrm{Sp}$」与 $\mathcal K^-$ 上的斜自伴性对一切 $\lambda$ 成立（`A-NO-COLLISION-NO-JORDAN`、`CM22-DIRAC-NORMAL`）。
> - 注 E.1、E.2、§5.2 的「E2 的地图」、§8 表 E 行与 §9 NEXT 中的「有界性未证」：命题 E 两项有界、第二项且紧，由 `A-MULT-BOUNDED` 证明，不用任何渐近；$M_a$ 在 $\widetilde{\mathcal H}_+$ 上有唯一的有界延拓。但字面的乘法作用不是 $*$-表示（`A-MULT-NOT-SYMMETRIC`）；E2 的第一步化为压缩换位子 $P_-[\,|W|^{1/2},a]P_-$ 的有界性（`A-COMPRESSION-REDUCTION`）。
> - §5.2「E2 的地图」表中「验收：$1^+$-可和」一行：E2 的算子 $\not D^-$ 不是 $1^+$-可和的：$\lambda=\sqrt2$ 时它的度量维数为 $1$，但奇异值部分和按 $(\log N)^2$ 增长，$|\not D^-|^{-1}\notin\mathcal L^{(1,\infty)}$。这是 $\not D^-$ 本身的性质，对 E2 的任何三元组自动成立，不构成验收判据（`A-SUMMABILITY-ONEPLUS`）。
> - 标题；§0「E2 的形状因此再变一次」一段；「一句话」块；两张表中「算子半边」各行与 §5.1 一行：「算子半边由 CM22 §4 做完」应读作：在 CM22 选定的内积下 $\not D_w$ 限制到虚谱部分斜自伴（`CM22-DIRAC-NORMAL` `THM`）——这一半由该内积推出，CM22 未陈述；E2 链上未证的一步是压缩换位子的有界性（`CM22-GAP-TRUNC` `OPEN`；`route-a/overview.md` §A.5.2）。

**GOAL** `E2` · **成本** 约 4h · **OUTCOME** `REFUTED`（被证伪的是**本语料自产**的 `CM22-DIRAC-NOT-SKEW` 推论 theorem_thirty_five_point_one／theorem_thirty_five_point_two 对 CM22 算子的适用性，以及由它派生的三条记录；命题 theorem_thirty_seven_point_two 的前提被证伪，故它对 E2 **不构成障碍**）
**一手来源** `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 行 6154–6186（CM22 §4；sha256 通过）、行 6017–6060（§1 边界条件 (17)(18)、定理 1.6）；**PNAS 全文 §4 一句原文**（本文件唯一一次外部查证，见 §1.2；`91-SOURCES` §A0 所声明的版本）
**数值** `route-a/legacy/attempts/uv/eigenvector-collision--2-numerics.py`（本文 §6）

---

## 0. 头部（先于任何推导写下）

### CLAIM

> **(主结论·theorem_thirty_seven_point_two 判定)** 命题 theorem_thirty_seven_point_two 的前提——「CM22 的构造在某处强迫出非半单性」——**为假**，且假得彻底：
> 1. **精确碰撞不存在，但近碰撞存在**：$\mathrm{Sp}\,W'^{sa}_+$ 单（Sturm–Liouville，分离边界条件），故 $\not D_w$ 的虚本征值 $\pm i\sqrt{|\mu_n|}$ 两两不同；但由 `CM22-T5.1` 它们的间距 $\to0$，「两个虚本征值接近」的情形**确实存在**，问题**不是空的**——它由第 3 条回答：本征向量的正交性**与间距无关**。（⚠️ 本文初稿曾写「操作形式是空的」，由「两两不同」推「不接近」，是错的；已由审读改正。）
> 2. **Jordan 块只可能出现在 $0$ 处**：对 $\mu\ne0$，$\not D_w$ 在 $\mathrm{span}\{\xi_\mu,\xi'_\mu\}$ 上是 $\begin{pmatrix}0&\mu\\1&0\end{pmatrix}$，可对角化；$\not D_w$ 有 Jordan 块 $\iff 0\in\mathrm{Sp}\,W'^{sa}_+$，而 $0\notin\mathrm{Sp}\,W'^{sa}_+$（一次 shooting 计算，§6）。
> 3. **共线不可能**：在 CM22 **自己选定**的 $\widetilde{\mathcal H}_+$ 内积（「使 $\mu^{-1/2}\xi'_\mu$ 成为标准正交基」）下，$\not D_w$ 的本征向量**两两正交**（不论本征值多近）；负谱部分 $\mathcal K^-$ 上 $\not D_w$ **斜自伴**、正谱部分自伴，$\not D_w|_{\mathcal K^-}$ 酉等价于 $\begin{pmatrix}0&-|W_-|^{1/2}\\|W_-|^{1/2}&0\end{pmatrix}$——**与 $w$ 无关**。这两句**无条件**。「整个 $\not D_w$ 正规」还要 $0\notin\mathrm{Sp}\,W'^{sa}_+$（第 2 条，`NUM`，可证书化）。
>
> **(判否·本语料自产)** `CM22-DIRAC-NOT-SKEW` 的定理 1、2 作为**关于 $L^2(dx)\oplus L^2(dx)$ 形式伴随**的陈述**正确**，但其 H2「内积取 $L^2$」**不是 CM22 的内积**；推论 theorem_thirty_five_point_one（「对任何容许参数既不斜自伴也不正规」）与 theorem_thirty_five_point_two（「换任何自伴延拓都补不了」）**对 CM22 的算子不成立**。由此派生的三处判定作废：`A-NEGATIVE-SUBSPACE-REDUCES` 推论 1／2 的「被推翻」**撤销**（推论 1／2 成立）；`C98-JORDAN-THREE-FATES`(c)「在 CM22 复活且更锐」与 (d)「CM22 里没有反对称性」**判否**；`04-PROBLEMS` E2 卡片「算子半边未做完」「两半所需证明内容判反」**判否**。
>
> **(正面·并解释 CM22 为何必须换内积)** 对每个容许 $z$ 与每个本征函数 $\xi_\mu$，$\xi'_\mu=(\nabla-w_z)\xi_\mu\notin L^2((\lambda,\infty),dx)$：它在 $\infty$ 处是**振幅不衰减的有界振荡**。原因是一条边界形式恒等式：$\xi'_\mu=p^{-1/2}[u,\xi_\mu]/u$，而 $[u,\xi_\mu](\infty)=0\iff u$ 满足 (18) $\Rightarrow z\in\mathbb R$（逆命题不真，也不需要）。**所以 $\widetilde{\mathcal H}_+$ 不能是 $L^2(dx)$ 的「另一个副本」；CM22 换内积不是技巧，是被迫的。**
>
> **(E2 的形状因此再变一次)** 算子半边**已由 CM22 §4 做完**（其证明使用函数演算：$\not D_w|_{\mathcal K}$ 是 $W_-$ 的函数演算）；E2 的**全部**内容在代数半边，而代数半边的未证条件**恰恰来自** $\widetilde{\mathcal H}_+$ 不是 $L^2(dx)$：乘法算子在其上是否有界、$[\not D_w,a]$ 是否有界，都要在**转移后的内积**下重证，CM22 §6A 的「主项换位子有界」是在 $L^2$ 上说的，**不直接适用**。转移公式（命题 E）给出了精确形状。

### HYP

- **H1** `CM22-P4.3` 原文：$\not D_w=\begin{pmatrix}0&\nabla+w\\ \nabla-w&0\end{pmatrix}$ 于 $\mathcal H_+\oplus\widetilde{\mathcal H}_+$，$\nabla=p^{1/4}\partial_xp^{1/4}$，$p=x^2-\lambda^2>0$ 于 $(\lambda,\infty)$，$q=(2\pi\lambda)^2x^2$，$W=\partial_xp\partial_x+q=(\nabla+w)(\nabla-w)$，$w=w_z=\nabla u/u$，$u=u_1+zu_2$，$u_1,u_2$ 为 $Wu=0$ 的实无关解，$z\in\mathbb C\setminus\mathbb R$。
- **H2** ⭐ **CM22 §4 原文（本文件一手核对，§1.2）**：$\widetilde{\mathcal H}_+$ 的内积**被选为**「使 $\mu^{-1/2}\xi'_\mu$ 构成标准正交基」，其中 $\xi'_\mu:=(\nabla-w)\xi_\mu$，$\xi_\mu$ 为 $W'^{sa}_+$ 的（标准正交）本征函数；$\mathrm{Dom}\,\not D_w=\{\xi\oplus\xi':\xi\in\mathrm{Dom}\,W'^{sa}_+,\ (\nabla+w)\xi'\in\mathrm{Dom}\,W'^{sa}_+\}$。**这一句在 `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 的 CM22 §4 摘录中缺失**，而 `theorem_thirty_five` 的 H2 正是在这个缺口上填了 $L^2$。
- **H3** `CM22-T1.6`／`CM22-WPRIME-PLUS`：$W'^{sa}_+$ 是 $W$ 在 $(\lambda,\infty)$ 上带 (17)（$\lambda$ 处，LCNO）与 (18)（$\infty$ 处，LCO）的自伴延拓；谱离散、双向无界、**重数 1**。
- **H4** $\lambda=\sqrt2$（数值部分）；解析部分对一切 $\lambda>0$ 成立。
- **H5** 本文不使用任何关于零点位置或重数的知识。

### DEP

| ID | 状态 | 角色 |
|---|---|---|
| `CM22-P4.3` | `THM` | **承重**：$\not D_w$ 的形式（H1）＋ **$\widetilde{\mathcal H}_+$ 的内积**（H2，本文件补核） |
| `CM22-T1.6` · `CM22-WPRIME-PLUS` · `CM22-L1.1` | `THM` | 谱单、边界条件、LC 端点（H3） |
| `CM22-T5.1` | `THM` | 谱离散且单；只用其「单」 |
| `CM22-DIRAC-NOT-SKEW` | `THM` | ⛔ **本文限定其适用范围**：定理 1、2 成立；推论 theorem_thirty_five_point_one／theorem_thirty_five_point_two **不适用于 CM22 的算子** |
| `A-NEGATIVE-SUBSPACE-REDUCES` | `THM` | ✅ **本文恢复其推论 1、2** |
| `C98-JORDAN-THREE-FATES` | `THM-COND` | ⛔ **本文判否其 (c) 与 (d) 前半** |
| `A-JORDAN-DECOUPLED` | `THM` | 命题 theorem_thirty_seven_point_two 的出处；本文判定其前提为假 |
| `S-SHIFT-REFUTATION-ROBUST` | `THM` | 不受影响；且 D1.2″(iii) 的原构造**重新合法** |
| `CM22-GAP-TRUNC` | `OPEN` | 被复核的缺口；措辞须第三次更正 |
| `C98-GAP-JORDAN` | `OPEN` | 其 `note` 中「在 CM22 复活」须撤销 |
| `CvS25-A4` · `ANTI-DIRECT-RHHARD` · `SPEC-TWO` | `WARN` | 已遵守：不由截断推极限；不攻 RH；$\lambda=\sqrt2$ 只作引用 |

**非 `THM` 输入清单（依 `RULE-STATUS-PROP`）**：定理 A、B、C（块分解、负谱部分斜自伴）、推论 C.1、A.1 与命题 E **只用 H1–H3（三条 `THM`）与线性代数／常微分方程的标准事实**，**无非 `THM` 输入**——它们都只涉及 $\mu\ne0$ 的块。**唯一带 `NUM` 输入的陈述**是「$\not D_w$ 在整个 $\mathcal H_+\oplus\widetilde{\mathcal H}_+$ 上正规／完全没有 Jordan 块」：它等价于 $0\notin\mathrm{Sp}\,W'^{sa}_+$，而那是一次有限 shooting 计算（$\Delta(0)=-1.920$），状态 **`NUM`**，可区间算术证书化为 `THM-CA`（分层 (b)）。⚠️ 初稿把这一句也标成了 `THM`，审读指出后改正：若 $0\in\mathrm{Sp}$，H2 的基在 $\mu=0$ 处无定义，且该块是 Jordan 块——正规性就**是假的**，不只是未证。

**本文不给出任何关于 RH 的结论。**

---


## 1. 命题 theorem_thirty_seven_point_two 问的是什么，以及它建立在哪条记录上

### 1.1 操作形式

`A-JORDAN-DECOUPLED` 的命题 theorem_thirty_seven_point_two：**若** CM22 的构造强迫出非半单性——任何与 $\not D_w$ 同谱同本征结构的算子都必有 Jordan 块——**则** E2 不可能。上一条日志把它的操作形式定为：*查 $\not D_w$ 的本征向量在两个虚本征值接近时是必然共线还是只是可能*。

这条操作形式有一个隐含前提：**存在「两个虚本征值接近」的情形**。它来自 `C98-JORDAN-THREE-FATES`(c)：

> `CM22-T5.1` 说谱离散且单；`CM22-DIRAC-NOT-SKEW` 说 $\not D_w$ 不正规。非正规可对角化算子在本征值碰撞处本征向量共线，极限是 Jordan 块。

其中承重的是 **`CM22-DIRAC-NOT-SKEW`**（`theorem_thirty_five` 的判否）。本文先核它的前提。

### 1.2 `theorem_thirty_five` 判否用的内积不是 CM22 的内积

`CM22-DIRAC-NOT-SKEW` 的 `hyp` 第二条：「$L^2$ inner product, $p$ real」。其定理 1 算的是 $L^2((\lambda,\infty),dx)\oplus L^2((\lambda,\infty),dx)$ 上的**形式伴随**：$\not D_w^\dagger=-\not D_{\bar w}$。**这个计算是对的。** 问题在于 $\widetilde{\mathcal H}_+$ 是什么。

`history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 行 6178 只写「On $H_+\oplus\widetilde H_+$ define $D_w=\ldots$」，**没有说 $\widetilde H_+$ 的内积**。`theorem_thirty_five` 在这个缺口上填了 $L^2$。本文件核对 PNAS 全文 §4（`91-SOURCES` §A0 声明的版本；经摘录工具两次独立提取，逐字一致），原文是：

> *Using the vectors $\xi'_\mu=(\nabla-w)\xi_\mu\in\widetilde{\mathcal H}_+$, the operator $\not D_w$ splits as a direct sum of two by two matrices of the form $\begin{pmatrix}0&\mu\\1&0\end{pmatrix}$ whose eigenvalues are $\pm\sqrt\mu$.*
> ***We choose the inner product on $\widetilde{\mathcal H}_+$ for which $\mu^{-1/2}\xi'_\mu$ form an orthonormal basis.***
> $\mathrm{Dom}\,\not D_w:=\{\xi\oplus\xi':\ \xi\in\mathrm{Dom}\,W'^{sa}_+,\ (\nabla+w)(\xi')\in\mathrm{Dom}\,W'^{sa}_+\}$ （式 (31)）

即：**$\widetilde{\mathcal H}_+$ 的内积是被选出来的，选法恰是让 $\not D_w$ 的每个 $2\times2$ 块在标准正交基下写出。** 这一句决定了下面的一切。

> ★ **语料层面的病根**：档案摘录漏掉了一句定义性的话，而这句话正是 `theorem_thirty_five` 的 H2 所填的那个空。`theorem_thirty_five` 的作者（本语料的上一个会话）没有回原文核这一句，就把「$L^2$」当成了默认值。**本文 §4 的定理 B 说明这个默认值不可能成立：在 $L^2(dx)$ 里 $\xi'_\mu$ 根本不是向量。**

---

## 2. 定理 C：在 CM22 的内积下 $\not D_w$ 是正交 $2\times2$ 块的直和（负谱部分斜自伴）

**记号.** $\{\xi_\mu\}_{\mu\in\mathrm{Sp}W'^{sa}_+}$ 为 $\mathcal H_+=L^2(\lambda,\infty)$ 的标准正交本征基（H3：谱离散、单）；$A:=\nabla-w$，$B:=\nabla+w$，$BA=W$（H1）；$\xi'_\mu:=A\xi_\mu$，于是 $B\xi'_\mu=BA\xi_\mu=\mu\xi_\mu$；$e_\mu:=|\mu|^{-1/2}\xi'_\mu$，由 H2 它们是 $\widetilde{\mathcal H}_+$ 的标准正交基（对 $\mu\ne0$；H2 的 $\mu^{-1/2}$ 与 $|\mu|^{-1/2}$ 只差模 1 的相位，不影响正交归一）。**关于 $\mu=0$**：H2 的归一化 $\mu^{-1/2}$ 在 $\mu=0$ 处无定义，CM22 写下它时已隐含 $0\notin\mathrm{Sp}\,W'^{sa}_+$（§6 数值确认）。下面的定理 C 对 $\mu\ne0$ 的块**无条件**成立；若 $0\in\mathrm{Sp}$，则须对 $\xi'_0=A\xi_0$（$\ne0$，因 $\ker A=\mathbb Cu$ 而 $\xi_0\notin\mathbb Cu$：$u$ 不满足 (18)，定理 B(ii)）另选一个与其余 $e_\mu$ 正交的归一化，此时多出一个 $2\times2$ Jordan 块（定理 A(iii)），整体不再正规。

> **定理 C** `THM`（输入：H1、H2、H3；线性代数）。在 $\mathcal H_+\oplus\widetilde{\mathcal H}_+$ 的标准正交基 $\{\xi_\mu\oplus0\}\cup\{0\oplus e_\mu\}$ 下，$\not D_w$ 是 $2\times2$ 块的正交直和：
> $$\not D_w\big|_{\mathrm{span}\{\xi_\mu\oplus0,\,0\oplus e_\mu\}}=|\mu|^{1/2}\begin{pmatrix}0&\mathrm{sgn}\,\mu\\ 1&0\end{pmatrix}.$$
> 因此，记 $\mathcal K^\mp:=\overline{\mathrm{span}}\{\xi_\mu\oplus0,\ 0\oplus e_\mu:\ \pm\mu<0\}$，有正交分解 $\mathcal H_+\oplus\widetilde{\mathcal H}_+=\mathcal K^-\oplus\mathcal K^+$，两者都约化 $\not D_w$，且
> - $\not D^-:=\not D_w|_{\mathcal K^-}$ **斜自伴**，谱 $\{\pm i|\mu|^{1/2}:\mu<0\}$；
> - $\not D^+:=\not D_w|_{\mathcal K^+}$ **自伴**，谱 $\{\pm\mu^{1/2}:\mu>0\}$；
> - 当 $0\notin\mathrm{Sp}\,W'^{sa}_+$（`NUM`，§6）时 $\not D_w=\not D^-\oplus\not D^+$ 是**正规**算子（定义域 (31) 是它的核，见引理 C.2），其本征向量 $\tfrac1{\sqrt2}\bigl(\xi_\mu\oplus\pm\mu^{-1/2}\xi'_\mu\bigr)$ 构成**标准正交基**；若 $0\in\mathrm{Sp}$，则在 $\mu=0$ 块的正交补上如此。**前两条（$\mathcal K^\mp$ 的约化与斜／自伴性）不依赖 $\mu=0$ 块是否存在。**
>
> *证明.* $\not D_w(\xi_\mu\oplus0)=0\oplus A\xi_\mu=0\oplus|\mu|^{1/2}e_\mu$；$\not D_w(0\oplus e_\mu)=|\mu|^{-1/2}B\xi'_\mu\oplus0=|\mu|^{-1/2}\mu\,\xi_\mu\oplus0=\mathrm{sgn}(\mu)|\mu|^{1/2}\,\xi_\mu\oplus0$。这给出块矩阵。$\mu<0$ 时块为 $|\mu|^{1/2}\begin{pmatrix}0&-1\\1&0\end{pmatrix}$，实反对称，故斜自伴；$\mu>0$ 时块为 $|\mu|^{1/2}\begin{pmatrix}0&1\\1&0\end{pmatrix}$，实对称，故自伴。不同 $\mu$ 的块两两正交：$\xi_\mu\perp\xi_\nu$（$\mathcal H_+$ 内），$e_\mu\perp e_\nu$（H2），$\mathcal H_+\perp\widetilde{\mathcal H}_+$。有限维正规块的正交直和是正规算子；块范数 $|\mu|^{1/2}\to\infty$，故无界、谱离散。$\square$

> **推论 C.1（酉模型，与 $w$ 无关）** `THM`。令 $\Phi:\widetilde{\mathcal H}_+\to\mathcal H_+$，$e_\mu\mapsto\xi_\mu$（酉）。在 $\mathrm{span}\{\xi'_\mu\}$ 上 $\Phi=\mathrm{sgn}(W)|W|^{-1/2}B$，在 $\mathrm{span}\{\xi_\mu\}$ 上 $\Phi^{-1}=A|W|^{-1/2}$（⚠️ 初稿写成 $|W|^{-1/2}B$ 与 $A\,\mathrm{sgn}(W)|W|^{-1/2}$，在 $\mu<0$ 上差一个符号，审读指出后改正；那一对也互逆，但把 $e_\mu$ 送到 $\mathrm{sgn}(\mu)\xi_\mu$，得到的是下式的转置），且
> $$(1\oplus\Phi)\,\not D_w\,(1\oplus\Phi)^{-1}=\begin{pmatrix}0&\mathrm{sgn}(W)\,|W|^{1/2}\\ |W|^{1/2}&0\end{pmatrix}=:\mathbb D,\qquad \mathbb D|_{\mathcal H^{<0}\oplus\mathcal H^{<0}}=\begin{pmatrix}0&-|W_-|^{1/2}\\ |W_-|^{1/2}&0\end{pmatrix}.$$
> **右端不含 $w$**：这就是 `CM22-P4.3`(ii)「谱与 $w$ 无关」的结构性原因——在 CM22 的内积下整个算子（不只是谱）与 $w$ 无关。**$w$ 的全部信息都在「哪些函数是 $\widetilde{\mathcal H}_+$ 的元素」里**，即在代数半边。
> *证明.* $\mathrm{sgn}(W)|W|^{-1/2}B\xi'_\mu=\mathrm{sgn}(\mu)|\mu|^{-1/2}\mu\,\xi_\mu=|\mu|^{1/2}\xi_\mu=\Phi\xi'_\mu$；$A|W|^{-1/2}\xi_\mu=|\mu|^{-1/2}\xi'_\mu=e_\mu$。块：$\not D_w(\xi_\mu\oplus0)=0\oplus|\mu|^{1/2}e_\mu\mapsto0\oplus|\mu|^{1/2}\xi_\mu$（左下块 $|W|^{1/2}$）；$\Phi^{-1}\xi_\mu=e_\mu$，$\not D_w(0\oplus e_\mu)=\mathrm{sgn}(\mu)|\mu|^{1/2}\xi_\mu\oplus0$（右上块 $\mathrm{sgn}(W)|W|^{1/2}$）。$\square$
>
> **引理 C.2（定义域 (31) 是核）** `THM`。把第二分量的函数 $\phi$（$B\phi\in L^2$）经 $\phi\mapsto\mathrm{sgn}(W)|W|^{-1/2}B\phi$ 认同为 $\mathcal H_+$ 的元素（这正是 $\Phi$ 在函数上的延拓，模 $\ker B$；也是 CM22 把 $\xi'_\mu$ 当作 $\widetilde{\mathcal H}_+$ 元素的唯一可能含义）。则 (31) 对应于 $\mathrm{Dom}\,W\oplus\mathrm{Dom}\,|W|^{3/2}$：$\xi\in\mathrm{Dom}\,W$ 照抄；$(\nabla+w)\xi'=B\xi'\in\mathrm{Dom}\,W$ 即 $\mathrm{sgn}(W)|W|^{1/2}\chi\in\mathrm{Dom}\,W$，$\chi:=\Phi\xi'$，即 $\chi\in\mathrm{Dom}\,|W|^{3/2}$。在该认同下 $\not D_w(\xi\oplus\xi')=B\xi'\oplus A\xi\mapsto\mathrm{sgn}(W)|W|^{1/2}\chi\oplus|W|^{1/2}\xi=\mathbb D(\xi\oplus\chi)$（第二分量：$\Phi(A\xi)=\mathrm{sgn}(W)|W|^{-1/2}W\xi=|W|^{1/2}\xi$）。而 $\mathrm{Dom}\,W\oplus\mathrm{Dom}\,|W|^{3/2}$ 含全部有限本征向量组合、且在 $\mathbb D$ 的图范数下稠密（$\mathbb D$ 的图范数是 $\||W|^{1/2}\cdot\|$ 型的，$\mathrm{Dom}\,|W|^{s}$、$s\ge\tfrac12$ 都是核）。故 $\not D_w|_{(31)}$ 可闭，闭包酉等价于 $\mathbb D$。$\square$

> ★ **一句话**：$\not D_w$ 限制到虚谱部分 $\mathcal K^-$，酉等价于 $W_-$ 的函数演算 $\begin{pmatrix}0&-|W_-|^{1/2}\\|W_-|^{1/2}&0\end{pmatrix}$。**E2 的算子半边由 CM22 §4 那一句内积选择做完，而其证明使用函数演算。**

---

## 3. 定理 A：碰撞不存在；Jordan 块只可能在 $0$ 处

> **定理 A** `THM`（输入：H1–H3）。
> (i) $\not D_w$ 的虚本征值 $\{\pm i|\mu|^{1/2}:\mu\in\mathrm{Sp}W'^{sa}_+,\ \mu<0\}$ **两两不同**：**精确碰撞不存在**。⚠️ 但**近碰撞存在**：由 `CM22-T5.1` 的计数律，相邻虚本征值的间距 $\sim2\pi/\log\frac{t}{2\pi}\to0$（§5.3 的表里前四个间距 $6.87,5.28,4.55,4.11$ 已在递减）。故命题 theorem_thirty_seven_point_two 的操作形式（「两个虚本征值接近时本征向量是否必然共线」）**不是空的**，它必须由定理 C 回答——而定理 C 的回答与间距无关。（本文初稿由「两两不同」推出「没有接近的情形」，是把「相异」当成了「分离」；审读指出后改正。）
> (ii) 对 $\mu\ne0$，$\not D_w$ 在 $\mathrm{span}\{\xi_\mu\oplus0,0\oplus\xi'_\mu\}$ 上的矩阵 $\begin{pmatrix}0&\mu\\1&0\end{pmatrix}$ 有两个相异本征值 $\pm\sqrt\mu$，**可对角化**；$\mu=0$ 时该矩阵是 $\begin{pmatrix}0&0\\1&0\end{pmatrix}$，**是 Jordan 块**。
> (iii) 因此：**$\not D_w$ 有 Jordan 块 $\iff 0\in\mathrm{Sp}\,W'^{sa}_+$**，且若有，恰是 $0$ 处一个 $2\times2$ 块 $\mathrm{span}\{\xi_0\oplus0,\,0\oplus A\xi_0\}$（$\not D_w(\xi_0\oplus0)=0\oplus A\xi_0$，$\not D_w(0\oplus A\xi_0)=W\xi_0\oplus0=0$）。这一条**与内积的选择无关，与 $w$ 无关**。
>
> *证明.* (i) 由 H3，$W'^{sa}_+$ 是 $(\lambda,\infty)$ 上带分离边界条件 (17)(18) 的二阶 Sturm–Liouville 算子（$\lambda$ 处 LCNO、$\infty$ 处 LCO，`CM22-L1.1`），故每个本征值的本征空间由「满足 $\lambda$ 处边界条件的解」张成，维数 $1$——这是 `CM22-T1.6`(iv) 与 `CM22-T5.1` 所记的「重数 1」。$\mu\mapsto|\mu|^{1/2}$ 在 $\mu<0$ 上单射。(ii) 直接计算。(iii) 由 H2 与引理 C.2，$\not D_w$（的闭包）是这些 $2\times2$ 块的正交直和，故广义本征向量全部落在各块里，由 (ii) 逐块判定；$\mu=0$ 块的二维性用到 $A\xi_0\ne0$（§2 记号段）。$\square$

> **数值补充（§6, N2）** `NUM`：$\Delta(\mu):=[\xi^{reg}_\mu,\theta]_\infty$ 恰在本征值处为零，而 $\Delta(0)=-1.9203$（$X=200,400,800$ 三次一致到 $2\times10^{-3}$，非零且稳定），故 **$0\notin\mathrm{Sp}\,W'^{sa}_+$，$\not D_w$ 完全没有 Jordan 块**。（附带：$[-300,15]$ 的扫描在 $(\mu_1,\chi_0)=(-39.383,11.800)$ 内无变号——但这只是佐证，步长 $0.5$ 的网格不能排除格点之间的二重根；排除 $0$ 的是 $\Delta(0)$ 的直接值。）该计算可区间算术证书化（`THM-CA` 级），本文不做。同一计算把正谱最小值 $11.799609$ 与 prolate 特征值 $\chi_0(4\pi)=11.799685$ 对上（相对误差 $6\times10^{-6}$，为尾项修正的 $O(X^{-2})$），**这同时验证了边界条件 (17)(18) 与 $q$ 的归一化都取对了**。

> **推论 A.1（theorem_thirty_seven_point_two 的判定）** `THM`（无条件：只涉及 $\mu<0$ 的块）。命题 theorem_thirty_seven_point_two 的前提「构造强迫出非半单性」**为假**：由定理 C，$\mathcal K^-$ 上 $\not D_w$ 斜自伴、本征向量标准正交，**无论两个虚本征值多接近，本征向量都不共线**——正交性不随间距塌缩；由定理 A(ii)，每个 $\pm i|\mu|^{1/2}$ 代数单。**theorem_thirty_seven_point_two 对 E2 不构成任何障碍；「E2 当场判否」的那条便宜路线不存在。** 判定完全落在定理 C 上，不用 A(i)。

---

## 4. 定理 B：$\xi'_\mu\notin L^2(dx)$——CM22 换内积是被迫的

本节解释**为什么** $\widetilde{\mathcal H}_+$ 不可能是 $L^2((\lambda,\infty),dx)$ 的另一个副本，从而 `theorem_thirty_five` 的 H2 不只是「与原文不同」，而是**不可能成立**。

**记号.** Lagrange 括号 $[f,g]:=p\,(fg'-gf')$。对 $Wf=\mu f$、$Wg=\nu g$ 有 $[f,g]'=f(pg')'-g(pf')'=(\nu-\mu)fg$。

> **引理 B.0（Liouville–Green 渐近）** `THM`（标准）。对任何 $\mu\in\mathbb C$ 与 $(W-\mu)u=0$ 的任何解 $u$，令 $K:=2\pi\lambda$，存在 $(\alpha,\beta)\in\mathbb C^2\setminus\{0\}$ 使
> $$x\,u(x)=\alpha\sin Kx+\beta\cos Kx+O(x^{-1}),\qquad x\,u'(x)=K(\alpha\cos Kx-\beta\sin Kx)+O(x^{-1}).$$
> *证明.* 代 $u=v/x$ 得 $(1-\lambda^2x^{-2})v''+2\lambda^2x^{-3}v'+(K^2-(\mu+2\lambda^2x^{-2})x^{-2})v=0$，即 $v''+K^2v=O(x^{-2})\,(v,v')$；由 Levinson 定理（或对 $v''+K^2v=r$ 作常数变易并迭代）得 $v=\alpha\sin Kx+\beta\cos Kx+O(x^{-1})$ 及导数的相应形式。$\square$
>
> 边界条件 (18) 的含义：(18) 是 $x^2(\theta\xi'-\theta'\xi)\to0$，$\theta=\sin(Kx)/x$。代入引理 B.0 得 $x^2(\theta\xi'-\theta'\xi)\to-K\beta$，故 **(18) $\iff\beta=0$**，即 $\xi\sim\alpha\sin(Kx)/x$。

> **引理 B.1（Darboux 算子的括号表示）** `THM`。对任何 $\xi$，$A\xi=(\nabla-w)\xi=p^{-1/2}\,[u,\xi]/u$。
> *证明.* $u\nabla\xi-\xi\nabla u=u(p^{1/2}\xi'+\tfrac{p'}{4p^{1/2}}\xi)-\xi(p^{1/2}u'+\tfrac{p'}{4p^{1/2}}u)=p^{1/2}(u\xi'-\xi u')=p^{-1/2}[u,\xi]$。$\square$

> **定理 B** `THM`（输入：H1、H3、引理 B.0、B.1）。对每个容许 $z\in\mathbb C\setminus\mathbb R$ 与每个本征函数 $\xi_\mu$（$\mu\ne0$）：
> (i) $[u,\xi_\mu](x)\to c_\infty:=K(\alpha_\mu\beta_u-\alpha_u\beta_\mu)$，收敛速率 $O(x^{-1})$；
> (ii) $c_\infty=0\iff\beta_u=0\iff u$ 满足 (18) $\Rightarrow z\in\mathbb R$；故**对容许 $z\notin\mathbb R$，$c_\infty\ne0$**。（逆命题不真：$\beta_2\ne0$ 时只有 $z=-\beta_1/\beta_2$ 这一个实值使 $\beta_u=0$；初稿写成 $\iff$，审读指出后改正。）
> (iii) $|\xi'_\mu(x)|^2=|[u,\xi_\mu]|^2/(p|u|^2)$ 在 $x\to\infty$ 时**有正的下界与有限的上界**，故 $\xi'_\mu\notin L^2((\lambda,\infty),dx)$；它是振幅不衰减的有界振荡。
> (iv) 在 $x\to\lambda^+$ 处 $\xi'_\mu$ 平方可积（$|\xi'_\mu|^2\sim c/((x-\lambda)\log^2(x-\lambda))$）；**唯一的障碍在 $\infty$**。
>
> *证明.* (i) $[u,\xi_\mu]'=\mu u\xi_\mu$，而 $|u\xi_\mu|=O(x^{-2})$（引理 B.0），故极限存在且差为 $O(x^{-1})$；极限值由引理 B.0 的主项代入 $p(u\xi'-\xi u')$ 算出（$\sin^2+\cos^2$ 合并后交叉项相消）。(ii) $\xi_\mu$ 满足 (18) 故 $\beta_\mu=0$，$\alpha_\mu\ne0$；于是 $c_\infty=K\alpha_\mu\beta_u$。$u=u_1+zu_2$ 给 $\beta_u=\beta_1+z\beta_2$，$\beta_i\in\mathbb R$。若 $\beta_2\ne0$，$\beta_u=0\Rightarrow z=-\beta_1/\beta_2\in\mathbb R$；若 $\beta_2=0$ 则 $\beta_1\ne0$（否则 $[u_1,u_2](\infty)=K(\alpha_2\beta_1-\alpha_1\beta_2)=0$，与 $[u_1,u_2]$ 为非零常数矛盾），$\beta_u=\beta_1\ne0$。(iii) 上界：$p|u|^2=(1-\lambda^2x^{-2})|xu|^2\le(|\alpha_u|+|\beta_u|)^2+o(1)$，故 $|\xi'_\mu|^2\ge(|c_\infty|^2-o(1))/((|\alpha_u|+|\beta_u|)^2+o(1))$。下界：$xu=f_1+zf_2+O(1/x)$，$f_i=\alpha_i\sin Kx+\beta_i\cos Kx$ 实值；$f_1,f_2$ 无公共零点（$\alpha_1\beta_2-\alpha_2\beta_1=\mp[u_1,u_2]/K\ne0$），而 $z\notin\mathbb R$ 故 $f_1+zf_2=0\iff f_1=f_2=0$，于是连续周期函数 $|f_1+zf_2|^2$ 无零点、有正下界 $c$，$p|u|^2\ge c-o(1)$，$|\xi'_\mu|^2\le(|c_\infty|^2+o(1))/(c-o(1))$。(iv) $[u,\xi_\mu](\lambda^+)=-\xi_\mu(\lambda)\,\eta_u(\lambda)=-z\,\xi_\mu(\lambda)\ne0$（取 $u_1$ 正则、$u_2$ 对数型，$\eta:=pu'$），$u\sim z\log(x-\lambda)/(2\lambda)$，$p\sim2\lambda(x-\lambda)$；$\int_0dx/(x\log^2x)<\infty$。$\square$

> **推论 B.2** `THM`。$\widetilde{\mathcal H}_+$（H2 的完备化）**不是** $L^2((\lambda,\infty),dx)$ 的子空间；「$\widetilde{\mathcal H}_+$ 是 $\mathcal H_+$ 的另一个副本」只能作为**抽象 Hilbert 空间同构**（推论 C.1 的 $\Phi$）来读，不能作为函数空间来读。特别地，**`CM22-DIRAC-NOT-SKEW` 的 H2 不可能是 CM22 的设定**：在那个 H2 下，$\not D_w$ 对 $\nu\ne0$ **一个本征向量都没有**（本征向量的第二分量必为 $\nu^{-1}\xi'_\mu$，而它不在空间里），于是 CM22 命题 4.3 的证明里「$\xi_\mu\oplus\pm\mu^{-1/2}\xi'_\mu$ 是本征向量」这一步在 $L^2\oplus L^2$ 中不成立（$\pm\sqrt\mu$ 是否落在连续谱或剩余谱里，本文不考察）。

> **注 B.3（Riccati 方程的常数项，顺带核对）.** 直接计算 $\nabla^2=\partial_xp\partial_x+\frac{p''}4-\frac{p'^2}{16p}$（$\nabla f=p^{1/2}f'+\frac{p'}{4p^{1/2}}f$ 再作用一次），故 $(\nabla+w)(\nabla-w)=\nabla^2-p^{1/2}w'-w^2=\partial_xp\partial_x+q$ 当且仅当 $p^{1/2}w'+w^2=-q+\frac{p''}4-\frac{p'^2}{16p}$——与 `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 行 6165 一致。`shared/legacy/attempts/prolate-restriction.md` §1 转录 PNAS 原文时写作「$p(x)/4$」（无撇），本文件摘录工具也返回同一形式：**要么 PNAS 印刷如此、要么两次转录都丢了撇**；无论哪种，$p=x^2-\lambda^2$ 时 $\frac{p''}4=\frac12$，而 $\frac p4$ 会使因子分解不成立，故以计算为准。本文只用分解恒等式本身，不受影响。
>
> ⚠️ **顺带更正 `CM22-DIRAC-NOT-SKEW` 定理 2 的措辞**：正确公式是
> $$\mathrm{Im}\,w_z=\frac{\mathrm{Im}(z)\,[u_1,u_2]}{p^{1/2}\,|u|^2},\qquad [u_1,u_2]=p(u_1u_2'-u_2u_1')\ \text{为非零常数},$$
> 原记录写的「$\mathrm{Im}(z)\mathcal W/|u|^2$，$\mathcal W$ 为常数 Wronskian」少了 $p^{-1/2}$（$x$-Wronskian $u_1u_2'-u_2u_1'=[u_1,u_2]/p$ **不是常数**）；原记录的数值核对取 $p\equiv1$，故没查出。「处处非实」的结论不受影响。§6 N1 以 $10^{-15}$ 相对精度核了修正后的公式。附带：$|w_z(x)|\asymp x$（不是有界的），$\mathrm{Im}\,w_z/x$ 在 $[400,800]$ 上介于 $1.85$ 与 $42.8$ 之间振荡。

---

## 5. 对语料与对 E2 的后果

### 5.1 三条派生判定作废

| 记录／位置 | 原判定 | 本文判定 |
|---|---|---|
| `CM22-DIRAC-NOT-SKEW` 推论 theorem_thirty_five_point_one／theorem_thirty_five_point_two | $\not D_w$ 对任何容许参数既不斜自伴也不正规；换延拓补不了 | **只对 $L^2(dx)\oplus L^2(dx)$ 上的形式伴随成立，而那不是 CM22 的空间**（定理 C、推论 B.2）。定理 1、2 本身保留（措辞见 §4 末） |
| `A-NEGATIVE-SUBSPACE-REDUCES` 推论 1、2 | 09-11 被 `theorem_thirty_five` 推翻 | **恢复，且须精确到空间**：在 CM22 的 $\mathcal H_+\oplus\widetilde{\mathcal H}_+$ 中，移除实特征值是限制到正交约化子空间 $\mathcal K^-=\mathcal H^{<0}\oplus\widetilde{\mathcal H}_+^{<0}$（不是 $L^2\oplus L^2$ 的子空间），$\not D^-$ 斜自伴（定理 C）；D1.2″(iii) 的 $A:=2\not D|_{\mathcal K^-}$ 斜自伴，$U=\mathrm{sgn}(A/i)$ **合法** |
| `C98-JORDAN-THREE-FATES`(c)(d) | CM22 处 Jordan 障碍「复活且更锐」；「CM22 里没有反对称性」 | **判否**：CM22 用与 (b) 相同的机制（谱定理 ⟹ 无 Jordan 块）绕过，而且更便宜——**靠选内积**。代价不在算子而在代数（§5.2）。(a)(b) 不受影响。（(d) 的「反对称性」按 `theorem_thirty_five` 的用法即**斜自伴性**——本文判否的就是这个意思；若指别的实结构，本文不涉及） |
| `04-PROBLEMS` E2 卡片「算子半边未做完」「两半所需证明内容判反了」 | 09-11 | **判否**：算子半边由 CM22 §4 做完；代数半边是全部剩余内容，且须补充先前遗漏的有界性估计（§5.2） |
| `A-JORDAN-DECOUPLED` 命题 theorem_thirty_seven_point_two | E2 的可攻必要条件 | 逻辑上仍真，**前提已判为假**（推论 A.1）；作为「便宜判否路线」结案 |
| `99-LOG-FROZEN` §3 `theorem_thirty_five` | 判否 | **翻转**：在 CM22 的内积下 $\not D$ 在 $\mathcal H^{<0}$（准确说 $\mathcal K^-$）上**确是**斜自伴 |

> ⚠️ **本节全部翻转的一手依据只有一句话**（H2，档案里没有）。它经工具两次摘录一致，且定理 B 独立地证明 CM22 **必须**换内积——但「四条记录因一句未入档的原文而翻转」这件事本身要记下来（`theorem_thirty_eight`）。

### 5.2 E2 的真实剩余内容：代数半边及所需有界性估计

CM22 §6A：「$2\not D$ 连同 $[\lambda,\infty)$ 上光滑函数的乘法作用本会定义一个谱三元组，若非其谱兼有实部与虚部」。定理 C 把「若非」那一半清掉了：限制到 $\mathcal K^-$ 即得斜自伴算子。**但「乘法作用」这一半在 $\widetilde{\mathcal H}_+$ 上并不现成**，原因正是定理 B：

> **命题 E（乘法算子的转移公式）** `THM`（代数恒等式，在 $\mathrm{span}\{\xi'_\mu\}$ 上）。设 $a\in C^\infty(\lambda,\infty)$，$a'$ 紧支。在 $\mathrm{span}\{\xi'_\mu\}$ 上定义 $M_a\xi'_\mu:=a\xi'_\mu$。则经推论 C.1 的 $\Phi$，
> $$\Phi\,M_a\,\Phi^{-1}\;=\;\mathrm{sgn}(W)\,|W|^{-1/2}\,a\,|W|^{1/2}\,\mathrm{sgn}(W)\;+\;\mathrm{sgn}(W)\,|W|^{-1/2}\,(p^{1/2}a')\,A\,|W|^{-1/2}\qquad(\text{在 }\mathrm{span}\{\xi_\mu:\mu\ne0\}\text{ 上}).$$
> *证明.* 由推论 C.1（改正后的 $\Phi$、$\Phi^{-1}$），$\Phi M_a\Phi^{-1}=\mathrm{sgn}(W)|W|^{-1/2}B\,a\,A\,|W|^{-1/2}$，而 $BaA=aBA+[B,a]A=aW+p^{1/2}a'A$（$[\nabla,a]=p^{1/2}a'$），$|W|^{-1/2}aW|W|^{-1/2}=|W|^{-1/2}a|W|^{1/2}\mathrm{sgn}(W)$。$\square$ 两个外侧的 $\mathrm{sgn}(W)$ 是酉的，对有界性问题无影响；初稿漏掉它们（与推论 C.1 同一处符号错误）。
>
> **注 E.1（为何必须在 span 上定义）.** 在函数上，$\|\phi\|_\sim:=\||W|^{-1/2}B\phi\|_{L^2}$ 只是**半范数**，核为 $\ker B=\mathbb C\cdot(p^{1/2}u)^{-1}$（直接验证 $(\nabla+w)(p^{1/2}u)^{-1}=0$）。乘法 $M_a$ **不保持这个核**（$B(a(p^{1/2}u)^{-1})=p^{1/2}a'(p^{1/2}u)^{-1}=a'/u\ne0$），故 $M_a$ **不能定义在函数模 $\ker B$ 的商上**；它只能定义在 $\mathrm{span}\{\xi'_\mu\}$ 上（那里 $\|\cdot\|_\sim$ 是真范数，因 $B\sum c_\mu\xi'_\mu=\sum c_\mu\mu\xi_\mu$ 单射），再**靠有界性延拓**。**而有界性正是未证的。** 换言之，CM22 §6A 的「乘法作用」在 $\widetilde{\mathcal H}_+$ 上**只在 span 上有定义**，其延拓与换位子的有界性都未证；§6A 关于 $x\partial_x$ 与 $dx/x$ 的 Lipschitz 函数的断言是在 $L^2$ 上说的，**不直接搬得过来**。
>
> **注 E.2（两项的形状）.** 去掉酉因子 $\mathrm{sgn}(W)$ 后：第一项 $=a+|W|^{-1/2}[a,|W|^{1/2}]$；第二项 $=|W|^{-1/2}(p^{1/2}a')\cdot A|W|^{-1/2}$，其中 $A|W|^{-1/2}\xi_\mu=|\mu|^{-1/2}\xi'_\mu$ **不是** $L^2$ 中的有界算子（定理 B），但被紧支的 $p^{1/2}a'$ 截断后是。内点的拟微分阶数分别为 $0$ 与 $-1$，**预期**两项有界（第二项甚至紧）——但 $\infty$ 处的 LCO 端点承载本征函数的 $L^2$ 质量（WKB 启发式估计 $C_\mu^2\sim|\mu|^{1/2}/\log|\mu|$，**未证**，只作方向提示），朴素的半经典阶数计数不能直接用。**这是 E2 剩下的第一道题，本文不解。** 另：说「$M_a$ 尚无定义」略过——对 $a$ 有界、$a'$ 紧支，$M_a:\mathrm{span}\{\xi'_\mu\}\to\widetilde{\mathcal H}_+$ 是良定义的（$B(a\xi'_\mu)=a\mu\xi_\mu+p^{1/2}a'\xi'_\mu\in L^2$）；**缺的只是有界性**。

**E2 的地图（第四次改写）**：

| 半边 | 状态 | 依据 |
|---|---|---|
| 算子半边：$\not D|_{\mathcal K^-}$ 斜自伴、紧预解式、谱 $=\{\pm i|\mu|^{1/2}\}$ | ✅ **由 CM22 §4 做完**（在 H2 给出的抽象完备化上；(31) 是核，引理 C.2），且是 $W_-$ 的函数演算 | 定理 C、C.2、推论 C.1 |
| 代数半边 (a)：$M_a$ 在 $\widetilde{\mathcal H}_+$ 上有界 | ⛔ **只在 span 上有定义，有界性未证** | 命题 E、注 E.1、E.2 |
| 代数半边 (b)：$[\not D_w,M_a]=\begin{pmatrix}0&p^{1/2}a'\\p^{1/2}a'&0\end{pmatrix}$ 作为 $\mathcal H_+\to\widetilde{\mathcal H}_+$、$\widetilde{\mathcal H}_+\to\mathcal H_+$ 的算子有界 | ⛔ 未证；同类问题 | $[\nabla\pm w,a]=p^{1/2}a'$ |
| 代数半边 (c)：压缩到 $\mathcal K^-$ 后的算子系统非退化（C-3） | ⛔ 未跑 | `A-NEGATIVE-SUBSPACE-REDUCES` 的建议照旧 |
| 验收：$1^+$-可和 | 已备 | `A-SUMMABILITY-ONEPLUS` |

### 5.3 一条副产品：低位虚本征值与零点**不**逐个吻合（`NUM`）

§6 N2 顺带算出 $\lambda=\sqrt2$ 时 $2\not D$ 的前五个虚本征值 $2|\mu_n|^{1/2}$ 与零点 $t_n$：

| $n$ | $\mu_n$ | $2|\mu_n|^{1/2}$ | $t_n$ | 差 | 差／平均间距 |
|---|---|---|---|---|---|
| 1 | $-39.383$ | $12.551$ | $14.135$ | $-1.58$ | $-0.20$ |
| 2 | $-94.281$ | $19.420$ | $21.022$ | $-1.60$ | $-0.31$ |
| 3 | $-152.570$ | $24.704$ | $25.011$ | $-0.31$ | $-0.07$ |
| 4 | $-214.008$ | $29.258$ | $30.425$ | $-1.17$ | $-0.29$ |
| 5 | $-278.403$ | $33.371$ | $32.935$ | $+0.44$ | $+0.11$ |

偏差非常量、非单调，达局部平均间距的 $30\%$。这与 `CM22-T5.1`（**计数函数**前两项吻合）不矛盾，与 `CM22-NUM-100`（「肉眼不可分辨」——在跨度 $\sim250$ 的图上 $1.6$ 的偏差看不见）也不矛盾；**但它给 `A-JORDAN-DECOUPLED` 的论点「语料中没有逐个本征值 $=$ 逐个零点的认同」补了一条正面证据：在低位，这个认同就是不成立的。** ⚠️ 状态 `NUM`，且只算了 $\lambda=\sqrt2$、前五个。

---

## 6. 数值（`route-a/legacy/attempts/uv/eigenvector-collision--2-numerics.py`，输出存 `route-a/legacy/attempts/uv/eigenvector-collision.out.txt`）

**设定.** $W\xi=(p\xi')'+q\xi$，$p=x^2-\lambda^2$，$q=(2\pi\lambda)^2x^2$，$\lambda=\sqrt2$；以 $(\xi,\eta=p\xi')$ 为变量用 DOP853（rtol $10^{-12}$）从 $\lambda+10^{-9}$ 积分到 $X$；正则解取 $\xi=1,\eta=(\mu-q(\lambda))s_0$，对数型解取 $\xi=\log(s_0)/(2\lambda)$，$\eta=1+\frac{\mu-q(\lambda)}{2\lambda}(s_0\log s_0-s_0)$（Frobenius；脚本只在 $\mu=0$ 调用它）。$\infty$ 处的括号 $[\xi,\theta]_p=p(\theta\xi'-\theta'\xi)$ 加解析尾项 $(\mu-\lambda^2K^2)\alpha/(2X)$（由 $[\xi,\theta]_p'=(\mu\theta+\lambda^2\theta'')\xi$ 与引理 B.0 得），误差 $O(X^{-2})$。

**N2（$0\notin\mathrm{Sp}$；本征值）.** $\Delta(0)=-1.921976,\,-1.920606,\,-1.920269$（$X=200,400,800$）；$[-300,15]$ 上扫描（步长 $0.5$，$X=200$ 粗扫、$X=400$ 精化）得 $\mu\in\{-278.40,-214.01,-152.57,-94.28,-39.38,\ 11.7996\}$；$11.799609$ vs $\chi_0(4\pi)=11.799685$（审读复算：根随 $X=200,400,800$ 为 $11.799507,11.799609,11.799691$，误差 $-1.8\times10^{-4},-7.6\times10^{-5},+6\times10^{-6}$，尾项修正确实把 $1/X$ 偏差去掉；未修正时为 $11.153,11.477,11.639$）。$(\mu_1,\chi_0)$ 内 $\min|\Delta|=0.054$，无变号（佐证）。

**N1（定理 B）.** $\mu_1=-39.383$ 的本征函数 $\psi_1$（$L^2$ 归一）：$[u_1,\psi_1](x)$ 在 $x=100,400,800$ 为 $-2.7116,-2.6646,-2.6567$，$[u_2,\psi_1]$ 为 $8.0729,8.0366,8.0303$（$O(1/x)$ 收敛到非零极限）。$z=i$：$|[u_z,\psi_1](800)|=8.458$；$z=0.3+0.5i$：$4.023$；$z=-2+0.1i$：$18.73$。**对照** $u_\theta=\Delta_{log}u_1-\Delta_{reg}u_2$（实、满足 (18)）：$[u_\theta,\psi_1](x)=-0.271,-0.068,-0.034$（$x=100,400,800$，$\to0$ 如 $1/x$）。$\int_\lambda^X|(\nabla-w_i)\psi_1|^2dx=6.5\times10^4,\,1.3\times10^5,\,2.6\times10^5,\,5.1\times10^5$（$X=100,200,400,800$，**线性增长**）；$|(\nabla-w_i)\psi_1|$ 在 $[400,800]$ 上介于 $11.5$ 与 $55.4$。$\mathrm{Im}\,w_z$ 的修正公式相对误差 $1.1\times10^{-15}$，$[u_1,u_2]=1.000000$（常数到 $2\times10^{-11}$）。

**N3（定理 C 的有限维模型）.** 随机实对称 $W$（$8\times8$，谱两号皆有）、随机复可逆 $A$、$B:=WA^{-1}$：CM22 度量下 $\|\not D^\sharp\not D-\not D\not D^\sharp\|=1.4\times10^{-12}$（标准度量下 $3.3\times10^2$）；本征向量 Gram 矩阵与 $I$ 差 $5.6\times10^{-14}$；$\|(\not D^\sharp+\not D)V_-\|=2\times10^{-13}$，$\|(\not D^\sharp-\not D)V_+\|=2\times10^{-13}$；把一个 $\mu$ 置零后 $\dim\ker\not D=1$、$\dim\ker\not D^2=2$（$0$ 处一个 $2\times2$ Jordan 块，定理 A(iii)）。

---

## 7. 六项一致性检验

| 检验 | 结果 |
|---|---|
| **C-1 退化** | 不适用（算子论） |
| **C-2 数量** | 不适用：本文不构造新对象。副产品 §5.3 是对既有对象的数量检验，结果为**负**（低位不逐个吻合） |
| **C-3 非空** | **通过**：定理 A、B、C 对每个容许 $z$ 非空洞；E2 自己的 C-3（算子系统非退化）**仍未跑**。审读附带的一致性核对：由 $|\xi'_1|\in[11.49,55.36]$ 反推 $\sigma_1\sigma_2=0.1123$ 对 $[u_1,u_2]/K=0.1125$，预测的 $\int|\xi'_1|^2$ 密度 $636$／单位长度对实测 $636$–$641$，$|\mathrm{Im}\,w|/x$ 的界 $[1.85,42.9]$ 对实测 $[1.847,42.756]$——三组独立量互相一致到三位 |
| **C-4 非循环** | **通过**：全部证明只用 $W$ 的自伴性、Sturm–Liouville 单性、Liouville–Green 渐近与线性代数；不引用任何零点 |
| **C-5 位无关** | 不适用 |
| **C-6 已知不容** | **有冲突，且已解决**：与 `CM22-DIRAC-NOT-SKEW` 推论 theorem_thirty_five_point_one／theorem_thirty_five_point_two、`C98-JORDAN-THREE-FATES`(c)(d) 冲突——冲突源是那些记录的 H2，本文 §1.2、§4 判定其为错。`CvS25-A4` 已遵守（本文不由截断推极限）；`SPEC-TWO` 不涉及 |

---

## 8. 结论与状态

| # | 结论 | 状态 | 非 `THM` 输入 |
|---|---|---|---|
| C | 在 CM22 的内积下 $\not D_w$ 是 $2\times2$ 块的正交直和：$\mathcal K^-$ 上**斜自伴**、$\mathcal K^+$ 上自伴，本征向量标准正交 | `THM` | 无 |
| C′ | 整个 $\not D_w$ **正规**（$\iff0\notin\mathrm{Sp}\,W'^{sa}_+$） | `THM-CA` 级（证书 $\Delta(0)=-1.920$，未区间化） | `CM22-NUM-ZERO-NOT-EIGENVALUE` `NUM` |
| C.1 | $\not D_w|_{\mathcal K^-}$ 酉等价于 $\begin{pmatrix}0&-|W_-|^{1/2}\\|W_-|^{1/2}&0\end{pmatrix}$，与 $w$ 无关 | `THM` | 无 |
| A(i) | 虚本征值两两不同（精确碰撞不存在）；近碰撞存在，问题非空 | `THM` | 无 |
| C.2 | 定义域 (31) 是核，闭包酉等价于 $\mathbb D$ | `THM` | 无 |
| A(ii)(iii) | Jordan 块 $\iff0\in\mathrm{Sp}W'^{sa}_+$，与内积、$w$ 无关 | `THM` | 无 |
| — | $0\notin\mathrm{Sp}W'^{sa}_+$（$\Delta(0)=-1.920$） | `NUM`（可证书化） | — |
| **A.1** | **命题 theorem_thirty_seven_point_two 的前提为假（本征向量正交与间距无关）；theorem_thirty_seven_point_two 对 E2 无障碍；「当场判否」路线不存在** | `THM`（只用 $\mu<0$ 的块） | 无 |
| B | $\xi'_\mu\notin L^2(dx)$；$z\notin\mathbb R\Rightarrow c_\infty\ne0$ | `THM` | 无 |
| B.2 | $\widetilde{\mathcal H}_+\not\subset L^2(dx)$；`theorem_thirty_five` 的 H2 不可能是 CM22 的设定 | `THM` | 无 |
| §5.1 | `CM22-DIRAC-NOT-SKEW` 推论 theorem_thirty_five_point_one／theorem_thirty_five_point_two 对 CM22 算子**不适用**；`A-NEGATIVE-SUBSPACE-REDUCES` 推论 1／2 **恢复**；`C98-JORDAN-THREE-FATES`(c)(d) **判否**；E2 卡片「算子半边未做完」**判否** | `THM` | 无 |
| E | 乘法算子的转移公式（在 $\mu\ne0$ 的 span 上）；$M_a$ 只在 span 上有定义、有界性未证 | `THM`（恒等式） | 无 |
| §5.3 | 低位虚本征值与零点偏差达平均间距的 $30\%$ | `NUM` | — |

> **这不是 RH 的证明，也不含任何关于 RH 的断言。** 本文判定的是一条关于 CM22 算子的结构命题，并更正本语料自产的三条记录。

---

