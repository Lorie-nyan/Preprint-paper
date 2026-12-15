---
rev: 10
route: A
area: finite
records: [A-ADDITIVE-OBSTRUCTION, A-ARITHMETIC-LOCUS, A-DARBOUX-BLOCKS, A-ENDPOINT-ALGEBRAIC, A-NSUM-TRAP-WARN, A-SECULAR-CRITERION, A-SECULAR-NUM, A-SPECTRAL-DUALITY, A-TYPE52-CLOSED-FORM, UNVER-AN-ANALOGUE]
supersedes: []
outcome: PARTIAL
summary: A1★ 化为两个显式标量函数的根的先后：$\Phi$ 的根是 $\epsilon_1^{(N)}$，$G$ 的根集就是奇扇区的谱（`A-SECULAR-CRITERION`、`A-SPECTRAL-DUALITY`），两者都由同一个矩阵 $\tilde A$ 与标量 $a_0$ 造出；两个宇称块由同一数列决定（`A-DARBOUX-BLOCKS`）、型 (5.2) 的闭式（`A-TYPE52-CLOSED-FORM`）、端点值的代数形式（`A-ENDPOINT-ALGEBRAIC`）；全部算术输入定位到 Chebyshev 误差在 $[0,L]$ 上的正弦／余弦系数（`A-ARITHMETIC-LOCUS`）。加性判据被 $\epsilon_2^{(N)}-\epsilon_1^{(N)}$ 的超指数小性击穿（`A-ADDITIVE-OBSTRUCTION`），正确的形状是乘性的；附警告 `A-NSUM-TRAP-WARN`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：有限型(5.2) Darboux块恒等式 NÃ−B̃N=2|b><1|；两个久期函数 G/Φ 的谱对偶及 c=ξ0G(ε+)；完整 a_n/b_n 闭式与 Chebyshev误差的有限窗 Fourier 系数；稳定求值和加性试探恒等式。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（M6）：两个久期函数、Darboux 谱对偶，与 A1★ 的算术轨迹

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-ADDITIVE-OBSTRUCTION` `THM`
> - `A-ARITHMETIC-LOCUS` `THM`
> - `A-DARBOUX-BLOCKS` `THM`
> - `A-ENDPOINT-ALGEBRAIC` `THM-COND`；前提 `UNVER-NONDEG-BEYOND-WINDOW` `OPEN`
> - `A-NSUM-TRAP-WARN` `WARN`
> - `A-SECULAR-CRITERION` `THM-COND`；前提 `UNVER-NONDEG-BEYOND-WINDOW` `OPEN`
> - `A-SECULAR-NUM` `NUM`
> - `A-SPECTRAL-DUALITY` `THM`
> - `A-TYPE52-CLOSED-FORM` `THM`
> - `UNVER-AN-ANALOGUE` `OPEN`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-GAP-APRIORI-COUNT` `CLOSED`，由 `A-BLOCK-LOWER-BOUND`、`A-WINDOW-CERTIFIED` 结清
> - `UNVER-LIT-CC21-ARCHIVE` `CLOSED`，由 `CC21-P2.1`、`CC21-L2.5`、`CC21-L2.6`、`CC21-L2.7` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - 正文（含表格与列表）中为下列记录所标的状态：这些记录的现行状态与正文所标不同，以此为准：`A-ENDPOINT-NONVANISHING` `THM-COND`（正文写作 `THM`）；`A-ENDPOINT-EQUIVALENCE` `THM-COND`（正文写作 `THM`）；`A-COMPLETENESS-OBSTRUCTION` `THM-CA`（正文写作 `NUM`）。
> - §1 的向量 $b$ 与 §6 等价形式表中 (E2)、(E8) 的 $b_1$：$b_1$ 在本文件中有两义：§1 起 $b=(b_1,\dots,b_N)$ 是型 (5.2) 的序列；§6 表中 (E2)、(E8) 的 $b_1:=\langle\beta,\xi_o\rangle$ 是奇基态与 $\beta$ 的交叠，即 `route-a/papers/real-zeros-simplicity.md` 的 $c_\beta$（`A-SIGN-FORMULA` 写作 $c_\beta$）。
> - CLAIM 3 的读法句（「第 $n$ 个正弦系数」）：应为余弦系数：由 (4.2)，$\int_0^L\sin(\omega_n\tau)\,d\nu=-\omega_n\int_0^L\tilde\psi(\tau)\cos(\omega_n\tau)\,d\tau$，所以 $b_n$ 里剩下的算术是 $d\nu$ 的第 $n$ 个正弦系数，即 $\tilde\psi$ 的第 $n$ 个余弦系数乘以 $-\omega_n$（`A-ARITHMETIC-LOCUS`）。
> - §10.3 NEXT 中「$\tilde\psi$ 的窗口形状」一条的「正弦系数」：同 CLAIM 3 读法句的更正：定理 3 压出的是 $\tilde\psi$ 在 $[0,L]$ 上的余弦系数（即 $d\nu$ 的正弦系数）；该条随后写出的 $-\omega_n\int_0^L\tilde\psi\cos(\omega_n\tau)d\tau$ 本身正确（`A-ARITHMETIC-LOCUS`）。
> - §5.3 注 5.5 中「本文 §8 在两引擎上把引理 S 的相对残差压到 $10^{-43}$（arb）」：§8 表 (F) 的「引理 S 相对残差」一列在 $\lambda^{2}=2.0,2.5,3.0,3.5,4.0$ 处为 $2.9\times10^{-43}$、$7.7\times10^{-43}$、$8.0\times10^{-42}$、$5.0\times10^{-40}$、$1.0\times10^{-37}$；「压到 $10^{-43}$」只对 $\lambda^{2}\le2.5$ 成立，整列的上界是 $1.0\times10^{-37}$。交叉检验的结论不变。

**GOAL** `A1`（`CCM25-GAP1` / `A-STAR-STATEMENT`）· **阶段** M6（`route-a/legacy/attempts/finite/endpoint-criterion.md` 的 NEXT）· **历史记录**

> **一句话**：本文件把 A1★ 化为**两个显式标量函数的根的先后**——$\Phi$ 的根是 $\epsilon_1^{(N)}$，$G$ 的根集**就是**奇扇区的整个谱——两者都只由**一个**矩阵 $\tilde A$ 与一个标量 $a_0$ 造出；同时把全部算术输入定位到**一个**量：Chebyshev 误差 $\tilde\psi$ 在有限窗口 $[0,L]$ 上的正弦／余弦系数。
>
> ⚠️ **本文件没有交付 A1★ 的无条件证明。** M6 没有闭合。§7 给出的不是"再试一次"，而是**为什么**没有闭合的定量陈述：一切加性（差式）判据都被 $\epsilon_2^{(N)}-\epsilon_1^{(N)}$ 的超指数小性击穿，而正确的形状是**乘性**的（实测 $\epsilon_2/\epsilon_1=63,175,220,342,636$ 且单调增），其唯一缺口正是 `A-GAP-APRIORI-COUNT` 点名的 $\underline{\epsilon_2}$。§10 给出四条新路线，其中两条（乘性分离 + 有限窗口 Weil 正性；$\tilde\psi$ 的窗口形状）是本文件结构结果直接打开的。

> **归属**：A1 第六次尝试的历史记录（历史记录起按 `route-a/legacy/attempts/object/type52-sign-formula-plan.md` 的 M0–M6 推进；M0–M5 已完成）。本文件是 M6。

> **关于 M11／`CvS25-A4`**：本文的定理 1、4、5、6、7 是**固定 $(\lambda,N)$ 下的有限维恒等式**，不经过 $N\to\infty$；定理 2、3 对每个 $n$ 逐项成立，也不经过极限。凡需要 $N\to\infty$ 之处（§6 的等价形式汇总第 (E4) 条）一律显式引用 `A-RITZ-CONVERGENCE`。

---

## CLAIM

记号见 §1。设 $\lambda>1$，$N\ge1$，$\mathsf M^{+,(N)}$、$\mathsf M^{-,(N)}$ 为 $QW_\lambda^N$ 的偶／奇宇称块，$\tilde A$ 为 $\mathsf M^{+,(N)}$ 去掉 $g_0$ 行列后的 $N\times N$ 块，$\tilde B=\mathsf M^{-,(N)}$。

> **CLAIM 1（定理 1，Darboux 块恒等式，拟证 `THM`）** 两个宇称块由**同一条数列** $(a_n,b_n)_{n\ge0}$ 完全决定：
> $\tilde A_{nm}=\frac{2(nb_n-mb_m)}{n^2-m^2}$，$\tilde B_{nm}=\frac{2(mb_n-nb_m)}{n^2-m^2}$（$n\ne m$），$\tilde A_{nn}=a_n+\frac{b_n}{n}$，$\tilde B_{nn}=a_n-\frac{b_n}{n}$，边框 $r_n=\sqrt2\,\frac{b_n}{n}$，角 $\tau_{00}=a_0$；并且
> $\mathcal N\tilde A-\tilde B\mathcal N=2\,|b\rangle\langle\mathbf 1|$，$\mathcal N=\mathrm{diag}(1,\dots,N)$，
> 等价地 $\tilde A-\tilde B=2\{\mathrm{diag}(b),\mathcal K_H\}$（$\mathcal K_H$ 为 Hilbert 矩阵）。**两个扇区只差一个秩一项与一次相似**；A1★(ii) 的全部内容坐在 $\mathcal N$ 的核（即 $g_0$ 那一行一列）上。

> **CLAIM 2（定理 2，完整 $QW_\lambda$ 的闭式，拟证 `THM`）** 对**一切** $\lambda>1$ 与一切 $n\ge0$（含活跃素数原子、含边界秩二项）：
> $\pi b_n=(\lambda-1)\frac{\omega_n}{\frac14+\omega_n^2}+\sum_{k\ge1}\frac{(1-\lambda^{-(4k+1)})\,\omega_n}{s_k^2+\omega_n^2}+\mathcal S_n$，
> $a_n$ 的闭式见 (3.4)。特别地：**边界秩二项 $\Pi$ 本身是型 (5.2) 的**，其 $b$-数据为 $\pi b_n^{\rm bdy}=4\sinh^2\frac a2\cdot\frac{\omega_n}{\frac14+\omega_n^2}$。这推广 `A-EVEN-BLOCK-CLOSED-FORM`（后者要求"无活跃原子"且只给偶块）。

> **CLAIM 3（定理 3，算术轨迹，拟证 `THM`）** 令 $\nu:=\sum_{1<m\le\lambda^2}\frac{\Lambda(m)}{\sqrt m}\delta_{\log m}-e^{\tau/2}\,d\tau$ 为 $(0,L]$ 上的符号测度，$\tilde\psi(\tau):=\nu((0,\tau])$。则
> $\pi b_n=\sum_{k\ge1}\frac{(1-\lambda^{-(4k+1)})\,\omega_n}{s_k^2+\omega_n^2}+\int_0^L\sin(\omega_n\tau)\,d\nu(\tau)$，且 $\int_0^L\sin(\omega_n\tau)\,d\nu=-\omega_n\int_0^L\tilde\psi(\tau)\cos(\omega_n\tau)\,d\tau$。
> 即：**边界项与 $\zeta_{\mathbb Q}$ 在 $s=0$ 的极点合起来，恰好是素数测度的 PNT 主项**；扣掉它之后，$b_n$ 里剩下的算术**恰是** $\tilde\psi$ 在窗口 $[0,L]$ 上的第 $n$ 个正弦系数，其余各项（$k\ge1$ 的平凡零点）是 $\lambda$ 的解析函数、不含算术。⚠️ $a_n$ 的同构版本（权 $-\big(2-\frac\tau a\big)\cos(\omega_n\tau)$，两式相差一个 $n$-无关常数）**不在本定理之内**：它只有数值核（注 4.2，`NUM`，`UNVER-AN-ANALOGUE`）。

> **CLAIM 4（定理 4，Darboux 谱对偶，拟证 `THM`）** 令 $d=\mathcal N^{-1}b$，
> $G(E):=1-2\langle\mathbf 1,(\tilde A-E)^{-1}d\rangle$。则对一切 $E\notin\mathrm{Sp}\,\tilde A$：
> $\det(\tilde B-E)=G(E)\cdot\det(\tilde A-E)$（有理函数恒等式），
> 因此在 $\mathrm{Sp}\,\tilde A\cap\mathrm{Sp}\,\tilde B=\emptyset$ 时 $\mathrm{Sp}\,\mathsf M^{-,(N)}=\{E:G(E)=0\}$：**奇扇区的整个谱是一个由偶块单独造出的标量函数的零点集**。配上 $\det(\mathsf M^{+,(N)}-E)=\Phi(E)\det(\tilde A-E)$（$\Phi$ 为熟知的边框久期函数），两个宇称扇区被同一组极点 $\mathrm{Sp}\,\tilde A$ 参数化。

> **CLAIM 5（定理 5，端点值的代数公式，拟证 `THM`）** 设 $\xi_e=(\xi_0,\boldsymbol\xi)$ 为 $\mathsf M^{+,(N)}$ 的基态，$c=\langle\eta,\xi_e\rangle=L^{1/2}\xi_e(a)$。则**恒等式**
> $c=\xi_0\,G(\epsilon_1^{(N)})$，其中条件 (a)（$\epsilon_1^{(N)}<\Lambda_0^{(N)}$）自动给出 $\xi_0\ne0$。
> 从而 $c=0\iff\epsilon_1^{(N)}\in\mathrm{Sp}\,\mathsf M^{-,(N)}$。⚠️ 这**不是**对 `A-ENDPOINT-NONVANISHING` 的假设削减——`route-a/legacy/attempts/finite/endpoint-criterion.md` 推论 2.1 本就是无条件的；本条的增量是把 $c$ 写成 $\tilde A$ 的一个**显式函数在 $\epsilon_1$ 处的取值**，于是「$c$ 的零点集」被辨认为「$\epsilon_1$ 落进奇谱的参数值集」。

> **CLAIM 6（定理 6，A1★(ii) 的三个等价形式，拟证 `THM`）** 设条件 (a)（$\epsilon_1^{(N)}<\Lambda_0$）与 $\epsilon_2^{(N)}<\Lambda_0$。以 $\psi$ 记 $\tilde B$ 的基态，$p_n=\frac{b_n}{n^2}$，$q_n=\frac1n$。则
> $\Phi(\epsilon_2^{(N)})=a_0-\epsilon_2^{(N)}-\frac{\langle p,\psi\rangle}{\langle q,\psi\rangle}$，
> 且下述三者等价：(i) A1★(ii)；(ii) $\Phi(\epsilon_2^{(N)})<0$；(iii) $G$ 在 $(-\infty,\epsilon_1^{(N)}]$ 上无零点。

> **CLAIM 7（判否／定量障碍，拟证 `THM`＋`NUM`）** (a) 一切"二次型／试探向量"型判据（2 维试探空间、$|\psi|$ 重排、$b_1\theta<0$、$-c\sigma>0$）都给出**同一形状**的恒等式：待定符号量 $=\;d^2(\epsilon_1-\epsilon_2)+\sum_{k\ge2}(\text{正})$，右端被第二项（$O(1)$）主导，故其逆不成立。(b) Cauchy–Schwarz 化的充分条件 $(a_0-\epsilon_1)\langle\mathbf 1,(\tilde A-\epsilon_1)^{-1}\mathbf 1\rangle<\frac12$ 是**真定理但太松**（arb $N=12$ 实测 $0.92,0.64,1.53,1.44,2.09$，$N=20$ 更大）。(c) 正确的形状是**乘性**的：$\epsilon_2/\epsilon_1$ 实测 $63,175,220,342,636$ 且单调增；缺口是 $\underline{\epsilon_2}$，即 `A-GAP-APRIORI-COUNT`。(d) ⛔ **更正历史记录 NEXT 第 1 条**："把 (a) 的证明推到大 $\lambda$ 一定可做"过于乐观：$\Lambda_0^{(N)}$ 自身超指数塌缩（$\lambda^2=4.5$ 时 $8.3\times10^{-10}$），而低阶 Ritz 上界 $\epsilon_1^{(1)},\epsilon_1^{(2)}$ 只到 $10^{-5},10^{-7}$ 量级，分别在 $\lambda^2\approx3.1$、$\lambda^2\approx3.7$ 失效。

---

## HYP

- **(H1)** `CC21-P2.1` 的公式与 (Z2)–(Z7) 的定义按 `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 所记为准（文献输入，`UNVER-LIT-CC21-ARCHIVE`）。
- **(H2)** `A-LEVY-DIRICHLET`：$\langle v,QW_0v\rangle=\int_{\mathbb R}\mathcal D_v\,d\mu_\lambda-C_\lambda\|v\|^2$，$\mu_\lambda=w\,d\tau+\sum_mc_m(\delta_{\ell_m}+\delta_{-\ell_m})$，$w(\tau)=\sum_{k\ge0}e^{-s_k|\tau|}$，$s_k=2k+\frac12$；$QW_\lambda=QW_0+\frac12|P\rangle\langle P|-\frac12|N\rangle\langle N|$。
- **(H3)** `CCM25-L5.1`（型 (5.2)）：$\tau_{ij}=\langle V_i,QW_\lambda V_j\rangle$ 满足 $\tau_{ij}=\frac{b_i-b_j}{i-j}$（$i\ne j$）、$\tau_{ii}=a_i$，$a_{-j}=a_j$、$b_{-j}=-b_j$、$b_0=0$。
- **(H4)** 全部陈述对固定 $(\lambda,N)$；不假设 RH，不使用 $\epsilon_\lambda$ 的符号；定理 1、4、5、6、7(a)(b) 是纯线性代数，对任何型 (5.2) 实对称矩阵逐字成立。
- **(H5)** 定理 6 的等价性用到 $\epsilon_2^{(N)}<\Lambda_0^{(N)}$；若不然 A1★(ii) 由条件 (a) 直接得出（定理 6(1)）。

## DEP

| 记录 | 状态 | 用途 | 非 `THM`？ |
| --- | --- | --- | --- |
| `CC21-P2.1` | `THM` | $QW_\lambda$ 的显式表达式 | — |
| `CCM25-L5.1` | `THM` | 型 (5.2)；秩二换位子 | — |
| `A-LEVY-DIRICHLET` | `THM` | Lévy–Dirichlet 型，定理 2 的唯一输入 | — |
| `A-SECTOR-STRUCTURE` | `THM` | $QW_0$ 的 $\mathcal J_n$ 与对角闭式（定理 2 的 $QW_0$ 部分） | — |
| `A-QW-IS-TOEPLITZ` · `A-HANKEL-POLE-VS-TRIVIAL` | `THM` | Toeplitz$\pm$Hankel 分块；$k=0$ 项与边界项的相消（定理 3 的前一半） | — |
| `A-EVEN-BLOCK-CLOSED-FORM` | `THM` | 定理 2 推广之（见 §3.4 的对表） | — |
| `A-SIGN-FORMULA`（引理 S） | `THM` | 注 5.5、§7.1 的对照 | — |
| `A-ENDPOINT-DICTIONARY` | `THM` | $c=\langle\eta,\xi_e\rangle=L^{1/2}\xi_e(a)$ | — |
| `A-ENDPOINT-NONVANISHING` | `THM` | 定理 5 给出其纯代数证明 | — |
| `A-CROSSING-EXCLUSION-NONDEG` · `A-ENDPOINT-EQUIVALENCE` | `THM` | `route-a/legacy/attempts/finite/endpoint-criterion.md` 的条件 (a) 与端点等价定理 | — |
| `A-RITZ-CONVERGENCE` | `THM` | §6 (E4) 的 $N\to\infty$ 接口 | — |
| `A-GAP-APRIORI-COUNT` | `OPEN` | §7.3 认领的缺口 | ⚠️ `OPEN` |
| `A-COMPLETENESS-OBSTRUCTION` | `NUM` | `Q-CONTROL` 的判读；§7 的判决 | ⚠️ `NUM` |
| `A-ENGINE-WTAIL-WARN` | `WARN` | 遵守；⛔ 本文件初稿曾错误地把自己的求值误差记在它头上，已撤回（§3.4） | ⚠️ 遵守 |
| `A-NSUM-TRAP-WARN` | `WARN` | 本文件新建：(3.3)/(3.4) 的求值陷阱；一切下游求值须按命题 3.4 | ⚠️ 遵守 |
| `ANTI-REPROVE-PW` · `ANTI-DIRECT-RHHARD` · `CvS25-A4` | `WARN` | 遵守；见抬头与 §0.5 | ⚠️ 遵守 |

---

## `00-CORE` §0.6 三条检验（先跑，两问都问）

**控制对象**：$\lambda^2=2.3$，单原子 $(\log 2.2,\ \frac{\log2.2}{\sqrt{2.2}})$（Beurling）；对照真素数对象 $\lambda^2=2.3$，原子 $(\log 2,\ \frac{\log2}{\sqrt2})$。

**检验 1（独立性）。** 定理 1、4、5、6、7(a)(b) 只用型 (5.2) 的代数，定理 2、3 只用 $c_m\ge0$ 与 $\Gamma$-因子；把 $\zeta$ 换成任何有 Euler 积与函数方程的 Dirichlet 级数，陈述与证明逐字不变。**通过。**

**检验 2（等价性／"证明过多"）。** 本文处处不使用也不推出 $\epsilon_\lambda$ 的符号；定理 6 的 (iii) 与推论 6.3（$\epsilon_1<0\iff\Phi(0)<0$）只是把 Weil 正性**改写**成 Schur 补，不证明它。§9.2 对每条定理逐条跑了该检验。**通过。**

**检验 3（控制对象上的两问）。** 见 §8 表 (H)：

| 对象 | $\epsilon_1^{(20)}$ | $\epsilon_2^{(20)}$ | A1★(ii) | 定理 1 残差 | 定理 4 残差 | 定理 5 残差 | 定理 6 残差 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Beurling $2.2$ | $-1.391412\times10^{-3}$ | $-9.079494\times10^{-2}$ | **假** | $6.3\times10^{-15}$ | $8.9\times10^{-13}$ | $1.9\times10^{-16}$ | $2.8\times10^{-17}$ |
| 真素数 $2$ | $+8.993519\times10^{-5}$ | $+9.453262\times10^{-3}$ | 真 | $8.8\times10^{-15}$ | $3.5\times10^{-12}$ | $3.9\times10^{-15}$ | $1.4\times10^{-17}$ |

**第一问**（陈述在控制对象上逐字成立吗？）**是**——四条定理的残差都在机器精度。**第二问**（目标在那里为假吗？）**是**。
**判读**：定理 1、4、5、6 因此**必然不足以**单独完成 A1★(ii)（`A-COMPLETENESS-OBSTRUCTION`）。这不是缺陷，是设计：它们是**字典**（恒等式），不是不等式。唯一带算术的是**定理 3**——它不 bound 任何东西，它**计算**素数的位置（Cor 33.2 的处方："只有被计算的量携带算术"）。本文把这条处方落实到了 $b_n,a_n$ 的最后一位：算术恰好是 $\tilde\psi$ 在 $[0,L]$ 上的 Fourier 系数，**有限个素数、有限个窗口**。

---

## 1. 记号

$a=\log\lambda$，$L=2a$，$I=[-a,a]$，$\omega_n=\frac{\pi n}{a}=\frac{2\pi n}{L}$，$V_n(x)=(-1)^nL^{-1/2}e^{i\omega_nx}$，$E_N=\mathrm{span}\{V_n:|n|\le N\}$。

宇称基：$g_0=V_0$，$g_n=\frac{V_n+V_{-n}}{\sqrt2}$，$h_n=\frac{V_n-V_{-n}}{\sqrt2}$（$n\ge1$）。$\mathsf M^{+,(N)}$ 是 $QW_\lambda^N$ 在 $\{g_0,g_1,\dots,g_N\}$ 中的矩阵，$\mathsf M^{-,(N)}$ 在 $\{h_1,\dots,h_N\}$ 中。写
$$\mathsf M^{+,(N)}=\begin{pmatrix}a_0&r^{\mathsf T}\\ r&\tilde A\end{pmatrix},\qquad \mathsf M^{-,(N)}=\tilde B .$$
$\epsilon_1^{(N)}=\lambda_1(\mathsf M^{+,(N)})$，$\epsilon_2^{(N)}=\lambda_1(\mathsf M^{-,(N)})$，$\lambda_2^{+,(N)}=\lambda_2(\mathsf M^{+,(N)})$，$\Lambda_0^{(N)}=\lambda_1(\tilde A)$。本文固定 $(\lambda,N)$ 时省略上标。

向量：$b=(b_1,\dots,b_N)^{\mathsf T}$，$\mathbf 1=(1,\dots,1)^{\mathsf T}$，$\mathcal N=\mathrm{diag}(1,2,\dots,N)$，
$$d:=\mathcal N^{-1}b=\Big(\frac{b_n}{n}\Big),\qquad q:=\mathcal N^{-1}\mathbf 1=\Big(\frac1n\Big),\qquad p:=\mathcal N^{-2}b=\Big(\frac{b_n}{n^2}\Big).$$
$\eta=\sum_{|j|\le N}V_j$（端点求值：$\langle f,\eta\rangle=L^{1/2}f(a)$），$\beta=\sum_{|j|\le N}b_jV_j$，$D V_n=nV_n$。$\xi_e$、$\psi$ 分别是 $\mathsf M^+$、$\mathsf M^-$ 的（单位）基态，$c=\langle\eta,\xi_e\rangle$。

Lévy 侧：$s_k:=2k+\frac12$（语料他处写作 $b_k$；本文改名以避开型 (5.2) 的 $b_n$），$w(\tau)=\frac{e^{\tau/2}}{2\sinh\tau}=\sum_{k\ge0}e^{-s_k\tau}$，$W(u)=\int_u^\infty w=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})$，$c_m=\frac{\Lambda(m)}{\sqrt m}$，$\ell_m=\log m$，$\Theta_{\rm arch}(t)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}{2})-\log\pi$，$P=2\cosh\frac x2$，$N_\flat=2\sinh\frac x2$（为避开截断维数 $N$，本文把 `CC21` 的 $N$ 记作 $N_\flat$）。

两条算术和：
$$\mathcal S_n:=\sum_{1<m\le\lambda^2}\frac{\Lambda(m)}{\sqrt m}\sin(\omega_n\log m),\qquad
\mathcal C_n:=\sum_{1<m\le\lambda^2}\frac{\Lambda(m)}{\sqrt m}\Big(2-\frac{\log m}{a}\Big)\cos(\omega_n\log m).$$

---

## 2. 定理 1：Darboux 块恒等式

> **定理 1** `THM`（初等；输入只有 (H3)）。对 $n,m\ge1$：
> $$\tilde A_{nm}=\frac{2(nb_n-mb_m)}{n^2-m^2},\qquad \tilde B_{nm}=\frac{2(mb_n-nb_m)}{n^2-m^2}\quad(n\ne m),\tag{2.1}$$
> $$\tilde A_{nn}=a_n+\frac{b_n}{n},\qquad \tilde B_{nn}=a_n-\frac{b_n}{n},\qquad r_n=\sqrt2\,\frac{b_n}{n},\qquad (\mathsf M^+)_{00}=a_0.\tag{2.2}$$
> 从而 $r=\sqrt2\,d$，并且
> $$\boxed{\ \mathcal N\tilde A-\tilde B\,\mathcal N=2\,|b\rangle\langle\mathbf 1|\ }\tag{2.3}$$
> 等价地 $\tilde A=\mathcal N^{-1}\tilde B\,\mathcal N+2\,|d\rangle\langle\mathbf 1|$，以及
> $$(\tilde A-\tilde B)_{nm}=\frac{2(b_n+b_m)}{n+m},\qquad \tilde A-\tilde B=2\{\mathrm{diag}(b),\mathcal K_H\},\quad (\mathcal K_H)_{nm}=\frac1{n+m}.\tag{2.4}$$

**证明。** 由 (H3) 与 $b_{-m}=-b_m$、$a_{-n}=a_n$：对 $n\ne m$，$n,m\ge1$，
$$\tau_{nm}=\frac{b_n-b_m}{n-m},\quad \tau_{n,-m}=\frac{b_n+b_m}{n+m},\quad \tau_{-n,m}=\frac{-b_n-b_m}{-n-m}=\frac{b_n+b_m}{n+m},\quad \tau_{-n,-m}=\frac{-b_n+b_m}{-n+m}=\frac{b_n-b_m}{n-m}.$$
于是
$$\tilde A_{nm}=\langle g_n,QW g_m\rangle=\tfrac12(\tau_{nm}+\tau_{n,-m}+\tau_{-n,m}+\tau_{-n,-m})=\frac{b_n-b_m}{n-m}+\frac{b_n+b_m}{n+m}=\frac{2(nb_n-mb_m)}{n^2-m^2},$$
$$\tilde B_{nm}=\langle h_n,QW h_m\rangle=\tfrac12(\tau_{nm}-\tau_{n,-m}-\tau_{-n,m}+\tau_{-n,-m})=\frac{b_n-b_m}{n-m}-\frac{b_n+b_m}{n+m}=\frac{2(mb_n-nb_m)}{n^2-m^2}.$$
对角：$\tilde A_{nn}=\frac12(\tau_{nn}+2\tau_{n,-n}+\tau_{-n,-n})=a_n+\frac{b_n-b_{-n}}{2n}=a_n+\frac{b_n}{n}$，$\tilde B_{nn}=a_n-\frac{b_n}{n}$。边框：$b_0=0$ 给
$r_n=\frac1{\sqrt2}(\tau_{n0}+\tau_{-n,0})=\frac1{\sqrt2}\Big(\frac{b_n}{n}+\frac{-b_n}{-n}\Big)=\sqrt2\frac{b_n}{n}$。

(2.3)：对 $n\ne m$，$n\tilde A_{nm}-m\tilde B_{nm}=\frac{2n(nb_n-mb_m)-2m(mb_n-nb_m)}{n^2-m^2}=\frac{2(n^2-m^2)b_n}{n^2-m^2}=2b_n$；对 $n=m$，$n(a_n+\frac{b_n}{n})-n(a_n-\frac{b_n}{n})=2b_n$。两式合起来就是 (2.3) 的 $(n,m)$ 分量。(2.4)：$\tilde A_{nm}-\tilde B_{nm}=\frac{2(n-m)(b_n+b_m)}{n^2-m^2}=\frac{2(b_n+b_m)}{n+m}$（$n=m$ 时两边同为 $\frac{2b_n}{n}$），而 $\{\mathrm{diag}(b),\mathcal K_H\}_{nm}=\frac{b_n+b_m}{n+m}$。$\square$

**注 2.1（这就是秩二换位子的宇称分量）。** 设 $\mathcal D$ 为 $D$ 的"偶$\to$奇"分量：$\mathcal Dg_0=0$，$\mathcal Dg_n=n\,h_n$。由 `CCM25-L5.1` 的 $[D,QW_\lambda]=|\beta\rangle\langle\eta|-|\eta\rangle\langle\beta|$，$\beta$ 奇、$\eta$ 偶，取偶$\to$奇分量得
$$\mathcal D\,\mathsf M^{+}-\mathsf M^{-}\mathcal D=|\beta\rangle\langle\eta| .\tag{2.5}$$
在坐标中 $\beta=\sqrt2\sum_{n\ge1}b_nh_n$、$\eta=g_0+\sqrt2\sum_{m\ge1}g_m$，故 (2.5) 的 $(n,m)$（$m\ge1$）分量是 $n\tilde A_{nm}-\tilde B_{nm}m=2b_n$，第 $0$ 列是 $n\,r_n=\sqrt2\,b_n$——正是 (2.3) 与 (2.2)。**所以 (2.3) 是引理 S 的矩阵层面来源**：引理 S 是把 (2.5) 夹在两个基态之间。

**注 2.2（A1★(ii) 坐在哪里）。** (2.3) 说：$\tilde A$ 与 $\tilde B$ 相差"一次对角相似 $\mathcal N$ + 一个秩一项"。若 $\mathsf M^{+}$ **没有** $g_0$ 这一行一列，两个扇区就只差这点；A1★(ii) 的全部内容是**多出来的那一维** $g_0$（$\mathcal D$ 的核）如何把 $\epsilon_1$ 压到 $\epsilon_2$ 之下。这是 §5 把 $\mathsf M^+$ 写成"$\tilde A$ 的边框"而把 $\mathsf M^-$ 写成"$\tilde A$ 的秩一 Darboux 变换"的理由。

**注 2.3（重构）。** (2.1)–(2.2) 说：**整个** $QW_\lambda^N$（两个扇区）由 $(a_n,b_n)_{n\ge0}$ 重构。数值：两引擎在 $\lambda^2=1.8,\dots,4.5$ 上的重构误差 $\le2.2\times10^{-16}$（引擎 B）与 $\le4.2\times10^{-44}$（arb 引擎），见 §8 表 (A) 与 arb 输出的 `(T1) entries`。

---

## 3. 定理 2：完整 $QW_\lambda$ 的 $(a_n,b_n)$ 闭式

本节的唯一输入是 (H2)。令 $\rho:=\frac{2\sinh\frac a2}{\sqrt L}$。

### 3.1 边界秩二项是型 (5.2) 的

> **引理 3.1** `THM`。$\langle V_n,P\rangle=\dfrac{\rho}{\frac14+\omega_n^2}$，$\langle V_n,N_\flat\rangle=\dfrac{2i\,\omega_n\,\rho}{\frac14+\omega_n^2}$，从而 $\Pi:=\frac12|P\rangle\langle P|-\frac12|N_\flat\rangle\langle N_\flat|$ 的矩阵是
> $$\Pi_{nm}=2\rho^2\,\frac{\frac14-\omega_n\omega_m}{(\frac14+\omega_n^2)(\frac14+\omega_m^2)},\tag{3.1}$$
> 它是**型 (5.2)** 的：$\Pi_{nm}=\frac{b^{\rm bdy}_n-b^{\rm bdy}_m}{n-m}$（$n\ne m$）且 $\Pi_{nn}=a^{\rm bdy}_n$，其中
> $$\pi\,b^{\rm bdy}_n=4\sinh^2\tfrac a2\cdot\frac{\omega_n}{\frac14+\omega_n^2},\qquad a^{\rm bdy}_n=\frac{2\sinh^2\frac a2\,(1-4\omega_n^2)}{L\,(\frac14+\omega_n^2)^2}.\tag{3.2}$$

**证明。** $e^{\pm i\omega_na}=e^{\pm i\pi n}=(-1)^n$，故
$\int_{-a}^{a}e^{-i\omega_nx}e^{\pm x/2}dx=(-1)^n\frac{2\sinh\frac a2}{\frac12\mp i\omega_n}$。
把两式相加／相减并乘 $(-1)^nL^{-1/2}$ 得 $\langle V_n,P\rangle$、$\langle V_n,N_\flat\rangle$（用到 $\frac1{\frac12-i\omega}+\frac1{\frac12+i\omega}=\frac{1}{\frac14+\omega^2}$ 与 $\frac1{\frac12-i\omega}-\frac1{\frac12+i\omega}=\frac{2i\omega}{\frac14+\omega^2}$）。代入 $\Pi$ 并注意 $\langle V_n,N_\flat\rangle\overline{\langle V_m,N_\flat\rangle}=\frac{4\omega_n\omega_m\rho^2}{(\frac14+\omega_n^2)(\frac14+\omega_m^2)}$ 即得 (3.1)。
型 (5.2)：令 $u_n=\frac1{\frac14+\omega_n^2}$。初等计算
$$\omega_nu_n-\omega_mu_m=u_nu_m\big[\omega_n(\tfrac14+\omega_m^2)-\omega_m(\tfrac14+\omega_n^2)\big]=u_nu_m(\omega_n-\omega_m)\big(\tfrac14-\omega_n\omega_m\big),$$
故 $2\rho^2u_nu_m(\frac14-\omega_n\omega_m)=2\rho^2\frac{\omega_nu_n-\omega_mu_m}{\omega_n-\omega_m}=\frac{2a\rho^2}{\pi}\cdot\frac{\omega_nu_n-\omega_mu_m}{n-m}$，于是 $b^{\rm bdy}_n=\frac{2a\rho^2}{\pi}\omega_nu_n$；代入 $\rho^2=\frac{2\sinh^2\frac a2}{a}$ 得 (3.2) 的第一式。对角取 $m=n$ 于 (3.1) 即第二式。$\square$

**注 3.2。** 引理 3.1 单独已有用：`CCM25-L5.1` 只说 $QW_\lambda$ 是型 (5.2)；这里说**它的两个自然加项各自**都是型 (5.2)，且给出边界项的 $b$-数据闭式。

### 3.2 $b_n$ 的闭式

> **定理 2a** `THM`。对一切 $\lambda>1$、$n\ge1$：
> $$\pi b_n=(\lambda-1)\frac{\omega_n}{\frac14+\omega_n^2}+\sum_{k\ge1}\frac{(1-\lambda^{-(4k+1)})\,\omega_n}{s_k^2+\omega_n^2}+\mathcal S_n.\tag{3.3}$$

**证明。** 由 `A-SECTOR-STRUCTURE` 定理 1，$QW_0$ 的型 (5.2) 数据是 $b_n^{(0)}=\frac{\mathcal J_n}{2\pi}=\frac1\pi\int_{(0,L)}\sin(\omega_n\tau)\,\mu_\lambda(d\tau)$。连续部分逐项积分：$\omega_nL=2\pi n$ 给 $\cos(\omega_nL)=1$、$\sin(\omega_nL)=0$，故
$$\int_0^L\sin(\omega_n\tau)e^{-s_k\tau}d\tau=\frac{\omega_n\big(1-e^{-s_kL}\big)}{s_k^2+\omega_n^2}=\frac{\omega_n\big(1-\lambda^{-(4k+1)}\big)}{s_k^2+\omega_n^2},$$
原子部分给 $\mathcal S_n$（位于 $\ell=L$ 的原子贡献 $\sin(2\pi n)=0$）。于是
$\pi b_n^{(0)}=\sum_{k\ge0}\frac{(1-\lambda^{-(4k+1)})\omega_n}{s_k^2+\omega_n^2}+\mathcal S_n$。
再加引理 3.1 的 $\pi b^{\rm bdy}_n$：$k=0$ 项（$s_0=\frac12$）与边界项的系数相加为
$$\big(1-\lambda^{-1}\big)+4\sinh^2\tfrac a2=\big(1-\lambda^{-1}\big)+\big(\lambda+\lambda^{-1}-2\big)=\lambda-1 . \qquad\square$$

**注 3.3。** 这条相消**就是** `A-HANKEL-POLE-VS-TRIVIAL` 的"$k=0$ 项抵消边界项的 $e^{-|\tau|/2}$ 一半"在型 (5.2) 数据上的读法：剩下的 $(\lambda-1)\frac{\omega_n}{\frac14+\omega_n^2}$ 正是 $-\int_0^Le^{\tau/2}\sin(\omega_n\tau)\,d\tau$（§4 证）。指数 $\frac12$ 是 $\zeta_{\mathbb Q}$ 在 $s=1$ 的极点，$-(2k+\frac12)$（$k\ge1$）是平凡零点 $s=-2k$，$s=0$ 的极点已被吸收。

### 3.3 $a_n$ 的闭式

> **定理 2b** `THM`。对一切 $\lambda>1$、$n\ge0$，以 $I_k(\omega):=\int_0^L\tau\cos(\omega\tau)e^{-s_k\tau}d\tau=\operatorname{Re}\frac{1-(1+z L)e^{-zL}}{z^2}$（$z=s_k-i\omega$）记，
> $$a_n=\Theta_{\rm arch}(0)+2W(L)+2\sum_{k\ge0}\frac{(1-\lambda^{-(4k+1)})\,\omega_n^2}{s_k(s_k^2+\omega_n^2)}+\frac1a\sum_{k\ge0}I_k(\omega_n)-\mathcal C_n+\frac{2\sinh^2\frac a2\,(1-4\omega_n^2)}{L(\frac14+\omega_n^2)^2}.\tag{3.4}$$

**证明。** $G_{V_n}(\tau)=\frac{(L-|\tau|)_+}{L}e^{-i\omega_n\tau}$，故 $\mathcal D_{V_n}(\tau)=1-\frac{(L-|\tau|)_+}{L}\cos(\omega_n\tau)$，且 (H2) 给
$$a_n^{(0)}=\int_{\mathbb R}\Big[1-\frac{(L-|\tau|)_+}{L}\cos(\omega_n\tau)\Big]\mu_\lambda(d\tau)-C_\lambda .$$
原子部分：$2\sum_mc_m$ 与 $C_\lambda$ 中的 $2\sum_mc_m$ 相消，余 $-\sum_mc_m\big(2-\frac{\ell_m}{a}\big)\cos(\omega_n\ell_m)=-\mathcal C_n$（$\ell=L$ 的原子因 $2-\frac La=0$ 贡献零）。连续部分：$C_\lambda$ 的阿基米德部分给 $\Theta_{\rm arch}(0)$，而
$$2\int_0^\infty\Big[1-\frac{(L-\tau)_+}{L}\cos(\omega_n\tau)\Big]w\,d\tau=2\int_0^L(1-\cos\omega_n\tau)w\,d\tau+\frac2L\int_0^L\tau\cos(\omega_n\tau)w\,d\tau+2W(L),$$
三项分别给 (3.4) 的第三、第四项（用 $2\int_0^L(1-\cos\omega\tau)e^{-s\tau}d\tau=2(1-e^{-sL})\frac{\omega^2}{s(s^2+\omega^2)}$，同样用到 $\omega_nL=2\pi n$）与 $2W(L)$。最后加引理 3.1 的 $a^{\rm bdy}_n$。$\square$

### 3.4 数值上可用的等价形式（(3.5)–(3.6)），以及一条求值陷阱

(3.3)、(3.4) 里的 $k$-求和收敛很慢：(3.3) 的和按 $\frac1{k^{2}}$，尾巴是 $\frac{\omega_n}{4K}$（$K=2\times10^{4}$、$\omega_n\approx9$ 时已有 $10^{-4}$）；(3.4) 的两半分别按 $\frac1{k^{3}}$（$A_1$ 项）与 $\frac1{k^{2}}$（$\sum_kI_k$ 项，因为 $I_k\sim\frac1{4k^{2}}$，尾巴 $\frac1{4K}$），**所以 (3.4) 也有一个 $\frac1{k^{2}}$ 的半边**。把慢收敛的那一半用 $\psi$、$\psi'$ 精确求和，只留几何收敛（公比 $\lambda^{-4}$）的余项：

> **命题 3.4** `THM`（初等，部分分式）。记 $z_k=s_k-i\omega_n$。则
> $$\sum_{k\ge0}\frac{\omega_n}{s_k^{2}+\omega_n^{2}}=\tfrac12\operatorname{Im}\psi\big(\tfrac14+\tfrac{i\omega_n}{2}\big),\qquad
> 2\sum_{k\ge0}\frac{\omega_n^{2}}{s_k(s_k^{2}+\omega_n^{2})}=\Theta_{\rm arch}(\omega_n)-\Theta_{\rm arch}(0),\tag{3.5}$$
> $$\sum_{k\ge0}\int_0^{L}\tau\cos(\omega_n\tau)e^{-s_k\tau}d\tau=\tfrac14\operatorname{Re}\psi'\big(\tfrac14+\tfrac{i\omega_n}{2}\big)-\sum_{k\ge0}\lambda^{-(4k+1)}\operatorname{Re}\frac{1+z_kL}{z_k^{2}} .\tag{3.6}$$
> 把 (3.5)–(3.6) 代入 (3.3)、(3.4)，全部剩余求和的公比都是 $\lambda^{-4}$。

**证明。** $\frac{\omega}{s^{2}+\omega^{2}}=\frac1{2i}\big[\frac1{s-i\omega}-\frac1{s+i\omega}\big]$ 与 $s_k=2k+\frac12$ 给
$\sum_{k\ge0}\frac{\omega}{s_k^{2}+\omega^{2}}=\frac1{4i}\big[\psi(\tfrac14+\tfrac{i\omega}2)-\psi(\tfrac14-\tfrac{i\omega}2)\big]=\tfrac12\operatorname{Im}\psi(\tfrac14+\tfrac{i\omega}2)$。
第二式用 $\frac{\omega^{2}}{s(s^{2}+\omega^{2})}=\frac1s-\frac{s}{s^{2}+\omega^{2}}$ 与 $\frac{s}{s^{2}+\omega^{2}}=\frac12\big[\frac1{s-i\omega}+\frac1{s+i\omega}\big]$，同样配对求和得 $\operatorname{Re}\psi(\tfrac14+\tfrac{i\omega}2)-\psi(\tfrac14)$，即 $\Theta_{\rm arch}(\omega)-\Theta_{\rm arch}(0)$。(3.6)：$\int_0^{L}\tau e^{-z_k\tau}d\tau=\frac{1-(1+z_kL)e^{-z_kL}}{z_k^{2}}$ 与 $e^{-z_kL}=e^{-s_kL}e^{i\omega_nL}=\lambda^{-(4k+1)}$（$\omega_nL=2\pi n$），而 $\sum_{k\ge0}z_k^{-2}=\frac14\psi'(\tfrac14-\tfrac{i\omega}2)$，取实部。$\square$

**注 3.5（与 `A-SECTOR-STRUCTURE` 的对表）。** (3.5) 的第二式说 $\Theta_{\rm arch}(0)+2\sum_k(\cdots)=\Theta_{\rm arch}(\omega_n)$，(3.6) 的首项是 $\frac{1}{2L}\operatorname{Re}\psi'(\frac14+\frac{i\omega_n}{2})$——正是 `A-SECTOR-STRUCTURE` 定理 1 对角式里的两项。两条闭式因此在 $QW_0$ 部分逐字重合，本文件的增量是边界项与活跃原子。

> ⛔ **一条求值陷阱（本文件踩到并自查出来，登记为 `A-NSUM-TRAP-WARN`）。** 初稿的两份脚本分别用 `mpmath.nsum` 与 $K=2\times10^{4}$ 的截断来算 (3.3)/(3.4)，两者都有 $10^{-4}$ 量级误差，于是表 (B) 显示闭式与引擎 B 差 $10^{-4}$，而初稿把这笔差额**错误地**记在引擎 B 头上（引作 `A-ENGINE-WTAIL-WARN` 的"独立复现"）。⛔ **该归因撤回**：改用 (3.5)–(3.6) 求值后，闭式与引擎 B 一致到 $5.8\times10^{-16}$（$b_n$）、$4.7\times10^{-15}$（$a_n$），与 arb 扇区引擎一致到 $3.4\times10^{-36}$／$7.0\times10^{-37}$。**错的是求值方法，不是任何一台引擎。** 教训：两引擎规则抓到的不一定是引擎，也可能是**第三方**（这里是求和加速器在一个带指数扰动的 $\frac1{k^2}$-级数上的失效）。

### 3.5 与 `A-EVEN-BLOCK-CLOSED-FORM`（`route-a/legacy/attempts/finite/n-uniform-window.md` 定理 K）的关系

定理 K 给的是**偶块**的闭式，假设"$1<\lambda^2\le2$（无活跃原子）"；(3.3)–(3.4) 给的是**型 (5.2) 数据**的闭式，故由定理 1 同时决定两个扇区，且对**一切** $\lambda>1$ 成立（原子显式出现在 $\mathcal S_n,\mathcal C_n$ 里）。两者在公共定义域上一致：见 §8 表 (B)（引擎 B，$\le4.7\times10^{-15}$）与表 (K)（arb 扇区引擎，$\le3.4\times10^{-36}$）。

---

## 4. 定理 3：算术轨迹——边界项 $\oplus$ $s=0$ 极点 $=$ 素数的 PNT 主项

> **定理 3** `THM`。令 $\mu_{\rm pr}:=\sum_{1<m\le\lambda^2}\frac{\Lambda(m)}{\sqrt m}\delta_{\log m}$，$\nu:=\mu_{\rm pr}-e^{\tau/2}d\tau$（$(0,L]$ 上的符号测度），$\tilde\psi(\tau):=\nu((0,\tau])=\sum_{m\le e^\tau}\frac{\Lambda(m)}{\sqrt m}-2\big(e^{\tau/2}-1\big)$。则对一切 $n\ge1$
> $$\pi b_n=\underbrace{\sum_{k\ge1}\frac{(1-\lambda^{-(4k+1)})\,\omega_n}{s_k^2+\omega_n^2}}_{\text{平凡零点；}\lambda\text{ 的解析函数，无算术}}+\underbrace{\int_0^L\sin(\omega_n\tau)\,d\nu(\tau)}_{\text{全部算术}},\tag{4.1}$$
> $$\int_0^L\sin(\omega_n\tau)\,d\nu(\tau)=-\,\omega_n\int_0^L\tilde\psi(\tau)\cos(\omega_n\tau)\,d\tau.\tag{4.2}$$
（$a_n$ 的类比见注 4.2，它**只有数值核**，不在本定理之内。）

**证明。** (4.1)：由 (3.3)（等价地 (3.5)）只需 $\int_0^Le^{\tau/2}\sin(\omega_n\tau)\,d\tau=-(\lambda-1)\frac{\omega_n}{\frac14+\omega_n^2}$。确实
$$\int_0^Le^{\tau/2}\sin(\omega\tau)d\tau=\operatorname{Im}\frac{e^{(\frac12+i\omega)L}-1}{\frac12+i\omega}\;\overset{\omega L=2\pi n}{=}\;\operatorname{Im}\frac{\lambda-1}{\frac12+i\omega}=-(\lambda-1)\frac{\omega}{\frac14+\omega^2}.$$
(4.2)：分部积分，边界项 $\tilde\psi(L)\sin(\omega_nL)-\tilde\psi(0)\sin0=0$（两个理由都必要：$\sin(2\pi n)=0$ 与 $\tilde\psi(0)=0$）。$\square$

> **推论 3.1（A1★ 的算术输入是什么）。** 固定 $\lambda$。$QW_\lambda^N$ 的全部矩阵元由 (4.1) 与其 $a_n$ 类比决定；其中"算术"的部分**恰是** $\tilde\psi$ 在**有限窗口** $[0,L]=[0,\log\lambda^2]$ 上的 Fourier 系数。因此：
> (i) A1★ 在 $\lambda$ 处只依赖 $\{\Lambda(m):m\le\lambda^2\}$——有限多个素数幂；
> (ii) 任何只用 $c_m\ge0$ 与 $\mu_{\rm pr}$ 的计数函数的论证，其对算术的使用**落入**「只用 $\tilde\psi$ 的某个上界」这一类，因而落在 `A-COMPLETENESS-OBSTRUCTION` 的算术盲类里；
> (iii) 反之，一个**用到 $\tilde\psi$ 的形状**（而不是它的界）的论证不在该类里——这是 Cor 33.2 所说"被计算的量"的最具体形式。

**注 4.1（为什么这不是偷用 RH）。** $\tilde\psi$ 在 $[0,L]$ 上的取值对每个固定 $\lambda$ 是**有限**的初等数据（$\lambda^2<10^{10}$ 时可逐项写出），与零点位置无关；RH 只影响 $\tilde\psi(\tau)$ 在 $\tau\to\infty$ 的增长。把 A1★ 的算术定位在 $\tilde\psi|_{[0,L]}$ 上，因此既不蕴含也不使用 RH（§0.5 检验 2）。

> **注 4.2（$a_n$ 的类比：只有数值核，`NUM`，`theorem_one_hundred_one`）。** 分部积分那一半与 $b_n$ 同理；但「扣掉 $\int_0^L\big(2-\frac\tau a\big)\cos(\omega_n\tau)\,d\nu$ 之后余下一个 $n$-无关常数」需要 $k=0$ 的两项与 $a_n^{\rm bdy}$ 对 $\omega_n$ 的依赖整体相消，这是一次**独立**的计算，本文没有写出。数值上它成立：该常数在 $n=0,\dots,6$ 上的散布 $\le2\times10^{-15}$（引擎 B，表 (G)），外部复核在 $40$ 位上给 $\le1.2\times10^{-40}$ 并定出常数值 $-1.20690,-1.28312,-1.31743,-1.35303$（$\lambda^{2}=2.0,2.5,3.0,4.5$）。登记为 `theorem_one_hundred_one`。

---

## 5. 定理 4–6：两个久期函数与 Darboux 谱对偶

本节全部是线性代数。⚠️ **前提要写准**：设 $(\tilde A,\tilde B,r,a_0)$ 由**一条型 (5.2) 数据** $(a_n,b_n)$ 按 (2.1)–(2.2) 生成。（对任意实对称 $\tilde A$ 配任意 $b$，由 (2.3) 右端定义的 $\tilde B:=\mathcal N\tilde A\mathcal N^{-1}-2|b\rangle\langle q|$ 一般**不对称**——随机试验给 $\max|\tilde B-\tilde B^{\mathsf T}|=2.682$，而型 (5.2) 数据给 $7.6\times10^{-17}$，见 §8 表 (M)。对称性来自 (2.1) 的显式形式，**不是**来自 (2.3)。）记 $d=\mathcal N^{-1}b$。定义
$$\Phi(E):=a_0-E-2\big\langle d,(\tilde A-E)^{-1}d\big\rangle,\qquad
G(E):=1-2\big\langle \mathbf 1,(\tilde A-E)^{-1}d\big\rangle .\tag{5.1}$$

### 5.1 $\Phi$：偶扇区

> **引理 5.1**（边框久期函数，标准）。$\det(\mathsf M^+-E)=\Phi(E)\cdot\det(\tilde A-E)$。在 $(-\infty,\Lambda_0)$ 上 $\Phi'(E)=-1-2\|(\tilde A-E)^{-1}d\|^2\le-1$，$\Phi(-\infty)=+\infty$。记 $P_0$ 为 $\tilde A$ 在 $\Lambda_0$ 处的谱投影。则
> $$\epsilon_1<\Lambda_0\iff \Phi(\Lambda_0^-)<0\ \Longleftarrow\ P_0d\ne0;$$
> 在该情形 $\epsilon_1$ 是 $\Phi$ 在 $(-\infty,\Lambda_0)$ 上的**唯一**零点，且对 $E<\Lambda_0$：$E>\epsilon_1\iff\Phi(E)<0$。

**证明。** Schur 补：$\det\begin{pmatrix}a_0-E&r^{\mathsf T}\\ r&\tilde A-E\end{pmatrix}=\det(\tilde A-E)\big(a_0-E-r^{\mathsf T}(\tilde A-E)^{-1}r\big)$，而 $r=\sqrt2 d$。单调性由谱分解 $\Phi(E)=a_0-E-2\sum_k\frac{\alpha_k^2}{\Lambda_k-E}$（$\alpha_k=\langle\chi_k,d\rangle$）逐项求导。$P_0d\ne0$ 时 $\Phi(\Lambda_0^-)=-\infty$。$\square$

**注 5.2。** `route-a/legacy/attempts/finite/endpoint-criterion.md` 的条件 (a)（$\epsilon_1<\Lambda_0$）因此有了**等价**判据 $\Phi(\Lambda_0^-)<0$，并有一个只用 $\tilde A$ 的充分条件 $P_0d\ne0$。数值上 $\langle\chi_0,d\rangle$ 随 $\lambda$ 超指数塌缩（$0.181,\ 2.56\times10^{-2},\ 5.36\times10^{-4},\ 8\times10^{-6},\ \approx0$），所以"$P_0d\ne0$"这条充分条件在 $\lambda^2\ge4$ 已落到 float64 分辨率之下——必须用 $\Phi(\Lambda_0^-)<0$ 的形式（§7.4）。

### 5.2 $G$：奇扇区（Darboux 谱对偶）

> **定理 4** `THM`。对一切 $E\notin\mathrm{Sp}\,\tilde A$：
> $$\det(\tilde B-E)=G(E)\cdot\det(\tilde A-E)\qquad(E\notin\mathrm{Sp}\,\tilde A);\tag{5.2}$$
> 两边都是 $E$ 的有理函数，故 (5.2) 在去掉有限个点后成立即处处成立。若进一步 $\mathrm{Sp}\,\tilde A\cap\mathrm{Sp}\,\tilde B=\emptyset$，则 $\mathrm{Sp}\,\mathsf M^{-,(N)}=\{E:G(E)=0\}$（计重数）。

**证明。** 由 (2.3)，$\tilde B=\mathcal N\tilde A\mathcal N^{-1}-2|b\rangle\langle q|$（$q=\mathcal N^{-1}\mathbf 1$；核对：$\mathcal N\tilde A\mathcal N^{-1}-\tilde B=2|b\rangle\langle\mathbf 1|\mathcal N^{-1}=2|b\rangle\langle q|$）。故
$$\tilde B-E=\mathcal N(\tilde A-E)\mathcal N^{-1}-2|b\rangle\langle q|
=\mathcal N(\tilde A-E)\mathcal N^{-1}\Big[\mathbb 1-2\,\mathcal N(\tilde A-E)^{-1}\mathcal N^{-1}|b\rangle\langle q|\Big].$$
取行列式，$\det\mathcal N\cdot\det\mathcal N^{-1}=1$，而中括号是恒等加秩一，其行列式为
$$1-2\big\langle q,\mathcal N(\tilde A-E)^{-1}\mathcal N^{-1}b\big\rangle=1-2\big\langle \mathcal Nq,(\tilde A-E)^{-1}d\big\rangle=1-2\big\langle \mathbf 1,(\tilde A-E)^{-1}d\big\rangle=G(E).\ \square$$

> **推论 4.1（下游实际用的形式；无须任何不交假设）。** 对 $E<\Lambda_0$：$G(E)=0\iff E\in\mathrm{Sp}\,\tilde B$。
> **证明。** $(-\infty,\Lambda_0)$ 上 $\det(\tilde A-E)\ne0$，故 (5.2) 给 $\det(\tilde B-E)=0\iff G(E)=0$。$\square$
> （下面 §5.3、§5.4 的所有引用都限在 $E<\Lambda_0$ 上，用的是本推论而不是定理 4 的全局刻画——外部复核 audit_two 指出定理 4 加上不交假设后，这条传播必须写明。）

> ⛔ **一处已删的笔误（外部复核 audit_one 抓到）。** 初稿在定理 4 里附了一句「$\mathrm{Sp}\,\tilde B$ 与 $\mathrm{Sp}\,\tilde A$ 交错」。**那是假的**：整数反例 $N=3$、$a\equiv0$、$b=(0,1,-6,1)$ 给 $\mathrm{Sp}\,\tilde A=(-12.0202,\ 1.0085,\ 9.3451)$ 与 $\mathrm{Sp}\,\tilde B=(-8.2767,\ -1.2558,\ 11.1991)$——$\tilde B$ 有两个特征值落进同一个间隔；随机型 (5.2) 数据上 $339/400$ 违反交错；本文件自己的真素数数据在 $\lambda^{2}=2.2,2.5,3.0,4.0$ 上也违反。交错等价于「一切 $\alpha_k\beta_k$ 同号」，而本问题**恰恰不满足**——这正是注 5.3 的内容。该句不被任何后续证明使用，已删。

**注 5.3（本文最有用的一条）。** (5.2) 与引理 5.1 合起来说：**两个宇称扇区的谱都是同一组极点 $\mathrm{Sp}\,\tilde A$ 上的有理函数的零点**，
$$\Phi(E)=a_0-E-2\sum_k\frac{\alpha_k^2}{\Lambda_k-E},\qquad G(E)=1-2\sum_k\frac{\alpha_k\beta_k}{\Lambda_k-E},\qquad \alpha_k=\langle\chi_k,d\rangle,\ \beta_k=\langle\chi_k,\mathbf 1\rangle.$$
A1★(ii) 就是"$\Phi$ 的最小零点 $<$ $G$ 的最小零点"。$\Phi$ 的留数恒负（故 $\Phi$ 单调），$G$ 的留数符号不定（故 $G$ 一般不单调）——这个**符号不定性**是 A1★(ii) 的所需符号控制。

**直接证明（不经行列式）。** 设 $\tilde B\psi=E\psi$，$v:=\mathcal N^{-1}\psi\ne0$。把 (2.3) 移项得 $\tilde B\mathcal N=\mathcal N\tilde A-2|b\rangle\langle\mathbf 1|$，作用于 $v$：
$$E\,\mathcal Nv=\tilde B\mathcal Nv=\mathcal N\tilde Av-2b\langle\mathbf 1,v\rangle\ \Longrightarrow\ (\tilde A-E)v=2\langle\mathbf 1,v\rangle\,d.\tag{5.3}$$
若 $\langle\mathbf 1,v\rangle=0$ 则 $E\in\mathrm{Sp}\,\tilde A$；否则 $v=2\langle\mathbf 1,v\rangle(\tilde A-E)^{-1}d$，与 $\mathbf 1$ 配对得 $G(E)=0$。反向同样。$\square$

### 5.3 定理 5：端点值 $c$ 的代数公式

> **定理 5** `THM`。设 $\xi_e=(\xi_0,\boldsymbol\xi)$ 是 $\mathsf M^{+}$ 的基态，且条件 (a) 成立（$\epsilon_1<\Lambda_0$）。则 $\xi_0\ne0$ 且
> $$\boxed{\,c=\langle\eta,\xi_e\rangle=\xi_0\,G(\epsilon_1)\,}\tag{5.4}$$
> 从而 $c=0\iff G(\epsilon_1)=0\iff\epsilon_1\in\mathrm{Sp}\,\mathsf M^{-,(N)}$。

**证明。** 先证 $\xi_0\ne0$：若 $\xi_0=0$，本征方程的后 $N$ 行给 $(\tilde A-\epsilon_1)\boldsymbol\xi=0$ 且 $\boldsymbol\xi\ne0$，故 $\epsilon_1\in\mathrm{Sp}\,\tilde A$，与 $\epsilon_1<\Lambda_0=\min\mathrm{Sp}\,\tilde A$ 矛盾。
由 `A-ENDPOINT-DICTIONARY`，$\eta$ 在宇称基下的坐标是 $(1,\sqrt2,\dots,\sqrt2)$，故 $c=\xi_0+\sqrt2\langle\mathbf 1,\boldsymbol\xi\rangle$。本征方程的后 $N$ 行给 $(\tilde A-\epsilon_1)\boldsymbol\xi=-\xi_0r=-\sqrt2\,\xi_0\,d$，即 $\boldsymbol\xi=-\sqrt2\,\xi_0(\tilde A-\epsilon_1)^{-1}d$（$\epsilon_1<\Lambda_0$ 使逆存在）。代入：
$$c=\xi_0-2\xi_0\langle\mathbf 1,(\tilde A-\epsilon_1)^{-1}d\rangle=\xi_0\,G(\epsilon_1).$$
末句由推论 4.1（$\epsilon_1<\Lambda_0$）。$\square$

> **推论 5.4（`A-ENDPOINT-NONVANISHING` 的代数版本）。** 在条件 (a) 下：$\epsilon_1\notin\mathrm{Sp}\,\mathsf M^{-,(N)}\Rightarrow c\ne0$。
> ⚠️ **辖域诚实说明（外部复核 audit_one 指出）**：`route-a/legacy/attempts/finite/endpoint-criterion.md` 推论 2.1 证的是同一结论而**不需要条件 (a)**（其证明只用引理 S 的恒等式与 $D\xi_e=0\Rightarrow\xi_e=tV_0$）。本推论的假设因此**严格强于**它，不得记作「假设削减」。本文件的增量是等式 (5.4) 本身。

**注 5.5（与引理 S 的一致性）。** 引理 S 给 $(\epsilon_2-\epsilon_1)\,\langle\xi_o,D\xi_e\rangle=-c\,\langle\beta,\xi_o\rangle$。把 (5.4) 代入并用 (5.3) 可逐项复现之；本文 §8 在两引擎上把引理 S 的相对残差压到 $10^{-43}$（arb），作为定理 4、5 的独立交叉检验。

### 5.4 定理 6：A1★(ii) 的等价形式与 $\Phi(\epsilon_2)$ 的闭式

> **定理 6** `THM`。设 $\epsilon_1<\Lambda_0$。
> **(1)** 若 $\epsilon_2\ge\Lambda_0$，则 A1★(ii) 自动成立。
> **(2)** 若 $\epsilon_2<\Lambda_0$，则
> $$\text{A1★(ii)}\iff\Phi(\epsilon_2)<0\iff G\ \text{在}\ (-\infty,\epsilon_1]\ \text{上无零点}\iff G(\epsilon_1)\ne0\ \text{且}\ G>0\ \text{于}\ (-\infty,\epsilon_1].$$
> **(3)**（闭式）设 $\epsilon_2<\Lambda_0$，$\psi$ 为 $\tilde B$ 的基态。则 $\epsilon_2$ 自动单重、$\langle q,\psi\rangle\ne0$，且
> $$\boxed{\ \Phi(\epsilon_2)=a_0-\epsilon_2-\frac{\langle p,\psi\rangle}{\langle q,\psi\rangle}\ },\qquad p_n=\frac{b_n}{n^2},\ q_n=\frac1n.\tag{5.5}$$

**证明。** (1) $\epsilon_1<\Lambda_0\le\epsilon_2$。
(2) 第一个等价是引理 5.1（$E=\epsilon_2<\Lambda_0$）。第二个：$G(-\infty)=1>0$，而在 $(-\infty,\Lambda_0)$ 上 $G$ 的零点集是 $\mathrm{Sp}\,\tilde B$ 与该区间的交（推论 4.1），其最小元为 $\epsilon_2$；故"$G$ 在 $(-\infty,\epsilon_1]$ 上无零点"$\iff\epsilon_2>\epsilon_1$。第三个是连续性。
(3) 由 (2.3)，$\tilde A-E=\mathcal N^{-1}(\tilde B-E)\mathcal N+2|d\rangle\langle\mathbf 1|$。令 $R_E:=\mathcal N^{-1}(\tilde B-E)^{-1}\mathcal N$，Sherman–Morrison 给
$$(\tilde A-E)^{-1}=R_E-\frac{2\,R_E|d\rangle\langle\mathbf 1|R_E}{1+2\langle\mathbf 1,R_Ed\rangle},$$
于是（记 $U(E)=\langle\mathbf 1,R_Ed\rangle=\langle q,(\tilde B-E)^{-1}b\rangle$，$P(E)=\langle d,R_Ed\rangle=\langle p,(\tilde B-E)^{-1}b\rangle$）
$$\langle d,(\tilde A-E)^{-1}d\rangle=\frac{P(E)}{1+2U(E)},\qquad \Phi(E)=a_0-E-\frac{2P(E)}{1+2U(E)}.\tag{5.6}$$
先证单重与 $\langle q,\psi\rangle\ne0$：对 $\epsilon_2$-本征空间中任一 $\psi$，(5.3) 给 $(\tilde A-\epsilon_2)\mathcal N^{-1}\psi=2\langle\mathbf 1,\mathcal N^{-1}\psi\rangle\,d$；若 $\langle q,\psi\rangle=\langle\mathbf 1,\mathcal N^{-1}\psi\rangle=0$，则 $\mathcal N^{-1}\psi\ne0$ 落在 $\ker(\tilde A-\epsilon_2)$，与 $\epsilon_2<\Lambda_0$ 矛盾；于是 $\psi=2\langle q,\psi\rangle\,\mathcal N(\tilde A-\epsilon_2)^{-1}d$，本征空间一维。
$E\uparrow\epsilon_2$ 时 $(\tilde B-E)^{-1}$ 的最低模主导：$P(E)\sim\frac{\langle p,\psi\rangle\langle\psi,b\rangle}{\epsilon_2-E}$，$U(E)\sim\frac{\langle q,\psi\rangle\langle\psi,b\rangle}{\epsilon_2-E}$，故 $\frac{2P}{1+2U}\to\frac{\langle p,\psi\rangle}{\langle q,\psi\rangle}$。而 $\Phi$ 在 $\epsilon_2$（$<\Lambda_0$，非 $\Phi$ 的极点）连续，取极限即 (5.5)。（$\langle\psi,b\rangle=0$ 时，把 (2.3) 的转置 $\tilde A\mathcal N=\mathcal N\tilde B+2|\mathbf 1\rangle\langle b|$ 作用于 $\psi$ 得 $(\tilde A-\epsilon_2)\mathcal N\psi=2\langle b,\psi\rangle\mathbf 1=0$，即 $\epsilon_2\in\mathrm{Sp}\,\tilde A$，与 $\epsilon_2<\Lambda_0$ 矛盾。）$\square$

> **推论 6.1（不含逆矩阵的判据）。** 在定理 6 的假设下，
> $$\text{A1★(ii)}\iff \big[\langle p,\psi\rangle-(a_0-\epsilon_2)\langle q,\psi\rangle\big]\cdot\langle q,\psi\rangle>0 .$$
> 即：A1★(ii) 是**奇基态的两个加权矩**（权 $\frac{b_n}{n^2}$ 与 $\frac1n$）之间一条显式不等式。

> **推论 6.2（Cauchy–Schwarz 充分条件）。** 设条件 (a) 成立。若
> $$(a_0-\epsilon_1)\cdot\big\langle\mathbf 1,(\tilde A-\epsilon_1)^{-1}\mathbf 1\big\rangle<\tfrac12,\tag{5.7}$$
> 则 A1★(ii) 成立。
> **证明。** 记 $T(E)=\langle\mathbf 1,(\tilde A-E)^{-1}\mathbf 1\rangle=\sum_k\frac{\beta_k^{2}}{\Lambda_k-E}$；由 $\Phi$ 的定义 $\sum_k\frac{\alpha_k^{2}}{\Lambda_k-E}=\frac{a_0-E-\Phi(E)}{2}$。对 $E<\Lambda_0$ 所有分母为正，Cauchy–Schwarz 给
> $$2\Big|\sum_k\frac{\alpha_k\beta_k}{\Lambda_k-E}\Big|\ \le\ 2\sqrt{\frac{a_0-E-\Phi(E)}{2}}\sqrt{T(E)}\ =\ \sqrt{2\big(a_0-E-\Phi(E)\big)\,T(E)} .$$
> 两个因子在 $(-\infty,\Lambda_0)$ 上都递增（逐项 $\frac{d}{dE}\frac1{\Lambda_k-E}>0$），故上界在 $E=\epsilon_1$ 取到，那里 $\Phi=0$，上界为 $\sqrt{2(a_0-\epsilon_1)T(\epsilon_1)}$。若 (5.7) 成立则该上界 $<1$，于是 $G>0$ 于 $(-\infty,\epsilon_1]$，由定理 6(2) 得证。$\square$
> ⛔ **初稿此处少了一个 $\sqrt2$**（写成 $2\sqrt{(a_0-\epsilon_1)T}$），按字面读推不出结论；(5.7) 的陈述不受影响。外部复核 audit_one 抓到，已改。
> ⚠️ **太松，且它属于 audit_four 禁列。** 推论 6.2 是"任何算术盲的不等式链"的一个成员（`route-a/legacy/attempts/object/type52-sign-formula-plan.md` 的 audit_four 清单），本文件**只把它登记为判否**，不得当成可用判据。实测 (5.7) 的左端（arb，$N=12$）为 $0.917,\ 0.635,\ 1.528,\ 1.436,\ 2.092$（$\lambda^2=2,2.5,3,3.5,4$），**全部失败**（$\lambda^2=2.5$ 处差 $27\%$；该量依赖 $N$，$N=20$ 时余量更大）。原因见 §7.2：Cauchy–Schwarz 丢掉了 $d$ 与 $\mathbf 1$ 的**对齐信息**，而 A1★(ii) 恰恰坐在那里。

> **推论 6.3（Weil 正性的 Schur 形式）。** 设 $\Lambda_0>0$。则 $\epsilon_1\ge0\iff a_0\ge2\langle d,\tilde A^{-1}d\rangle$，$\epsilon_2\ge0\iff G$ 在 $(-\infty,0]$ 上无零点。（只是改写，不证明任何正性；见 §0.5 检验 2。）

---

## 6. A1★ 的等价形式汇总（本次记录之后的完整清单）

固定 $\lambda>1$。以下各条在 $\epsilon_1^{(N)}<\Lambda_0^{(N)}$（条件 (a)）下**都是 A1★(ii) 的改写**；除带 † 的 (E4) 外，都是固定 $(\lambda,N)$ 下的**等价**：

| 编号 | 形式 | 出处 |
| --- | --- | --- |
| (E1) | $\epsilon_1^{(N)}<\epsilon_2^{(N)}$ | 定义 |
| (E2) | $c\,b_1/d_S<0$，其中 $c=L^{1/2}\xi_e(a)$、$b_1=\langle\beta,\xi_o\rangle$、$d_S=\langle\xi_o,D\xi_e\rangle$ | 引理 S，`A-SIGN-FORMULA` |
| (E3) | 在 (a) 成立的区间上：$c$ 无零点（配一个锚） | `A-ENDPOINT-EQUIVALENCE` |
| (E4)† | 无穷维陈述 $\epsilon_1(\lambda)<\epsilon_2(\lambda)$ | `A-RITZ-CONVERGENCE` |
| **(E5)** | $\Phi(\epsilon_2^{(N)})<0$ | 定理 6(2) |
| **(E6)** | $G>0$ 于 $(-\infty,\epsilon_1^{(N)}]$；等价地 $G$ 的最小零点 $>\Phi$ 的（唯一）零点 | 定理 4 ＋ 定理 6(2) |
| **(E7)** | $\big[\langle p,\psi\rangle-(a_0-\epsilon_2)\langle q,\psi\rangle\big]\langle q,\psi\rangle>0$ | 推论 6.1 |
| **(E8)** | $\xi_0\,G(\epsilon_1^{(N)})$ 与 $b_1/d_S$ 异号（即 (E2) 用 (5.4) 重写） | 定理 5 |

† **(E4) 只是单向的**（外部复核 audit_one 指出）：`A-RITZ-CONVERGENCE`（引理 U）给的是「无穷维 A1 $\Rightarrow$ A1★ 对一切 $N\ge N_0(\lambda)$」；固定 $N$ 的 A1★(ii) **不**蕴含无穷维结论（两个 Ritz 值都自上收敛，序关系可以翻）。表中其余各条都是固定 $(\lambda,N)$ 下的等价。

**为什么 (E5)–(E8) 是进步。** (E2)、(E3) 把 A1★(ii) 归到**基态的一个数值**（端点值 $c$）上，而 $c$ 本身是超指数小量；(E5)–(E7) 把它归到**两个显式函数的根的先后**，这两个函数由**一个**矩阵 $\tilde A$（＝仅由 $(a_n,b_n)_{n\ge1}$ 造出）与**一个**标量 $a_0$ 决定，不含任何基态。(E8) 则给出 $c$ 的**代数**表达式：$c$ 的零点集 $=$ $\epsilon_1$ 落进奇谱的参数值集。换言之，`route-a/legacy/attempts/finite/endpoint-criterion.md`"A1★ 就是一个标量的符号"被本文件加强为"A1★ 就是**一个标量函数的最小零点的位置**"，而那个函数是写得出来的。

---

## 7. 为什么 M6 没有闭合：定量障碍

### 7.1 定理 7(a)：一切加性判据的同一形状

> **定理 7** `THM`。设 $\{\xi^{(k)}\}$、$\{\psi^{(k)}\}$ 为两扇区的单位正交本征基，$\mu_1=\epsilon_1\le\mu_2=\lambda_2^+\le\cdots$，$\nu_1=\epsilon_2\le\nu_2\le\cdots$。记 $\mathcal D^*$ 为 $\mathcal D$ 的伴随（$\mathcal D^*h_n=n\,g_n$），$w:=\mathcal D^*\psi$，$v:=\mathcal D\xi_e$，$d_S=\langle\mathcal D\xi_e,\psi\rangle$，$\theta:=\langle\mathcal D\eta,\psi\rangle$，$\sigma:=\langle\beta,\mathcal D\xi_e\rangle$。则
> $$\langle\beta,\psi\rangle\cdot\theta=\big\langle w,(\mathsf M^+-\epsilon_2)w\big\rangle=d_S^2\,(\epsilon_1-\epsilon_2)+\sum_{k\ge2}\gamma_k^2\,(\mu_k-\epsilon_2),\qquad \gamma_k=\langle\xi^{(k)},w\rangle,\tag{7.1}$$
> $$-c\,\sigma=\big\langle v,(\mathsf M^--\epsilon_1)v\big\rangle=d_S^2\,(\epsilon_2-\epsilon_1)+\sum_{k\ge2}\delta_k^2\,(\nu_k-\epsilon_1),\qquad \delta_k=\langle\psi^{(k)},v\rangle.\tag{7.2}$$

**证明。** (2.5) 的伴随是 $\mathsf M^+\mathcal D^*-\mathcal D^*\mathsf M^-=|\eta\rangle\langle\beta|$，作用于 $\psi$ 得 $(\mathsf M^+-\epsilon_2)w=\langle\beta,\psi\rangle\,\eta$；与 $w$ 配对，左端 $=\langle\beta,\psi\rangle\langle\eta,\mathcal D^*\psi\rangle=\langle\beta,\psi\rangle\theta$，右端按 $\mathsf M^+$ 的谱分解展开，$k=1$ 项的系数 $\gamma_1=\langle\xi_e,\mathcal D^*\psi\rangle=d_S$。(7.2) 同理，用 (2.5) 作用于 $\xi_e$：$(\mathsf M^--\epsilon_1)v=-c\,\beta$。$\square$

> **推论 7.1（判否）。** (7.1) 给出的充分条件"$\langle\beta,\psi\rangle\,\theta<0\Rightarrow$ A1★(ii)"是**空的**：右端第二项 $\ge\|w-\gamma_1\xi_e\|^2(\lambda_2^+-\epsilon_2)$，而第一项的量级是 $\epsilon_2-\epsilon_1$。只要 $\epsilon_2-\epsilon_1\ll\lambda_2^+-\epsilon_2$（数值上 $\lambda^2\ge2$ 全程如此），左端必为正。(7.2) 对"$-c\sigma>0$"同理。同一算法也解释了 `route-a/legacy/attempts/finite/endpoint-criterion.md` 的 2 维试探空间为何**恰好**临界（§8 表 (D)：相对亏空 $-8.5\times10^{-1},-2.7\times10^{-2},+6.8\times10^{-3},+1.9\times10^{-3},+5.7\times10^{-4}$，在 $\lambda^2\ge3$ 变号为失败）。

**注 7.2（已判否路线的定量确认，不重走）。** `route-a/legacy/attempts/object/levy-dirichlet-form.md` CLAIM 4(a) 已判定"Markov／重排"路线恰好回到已判否的 $\langle v^-,\mathcal Hv^-\rangle<0$。本文件顺手量了一个数字，用以**解释**失败模式而非重启该路线：把奇基态的实空间限制偶延拓（即 $|\Psi|$）作偶扇区试探函数，其 Rayleigh 商 $R$ 与同处的 $\epsilon_2$ 为

| $\lambda^2$ | $1.5$ | $1.6$ | $1.7$ | $1.8$ | $2.0$ | $2.2$ | $2.5$ | $3.0$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $R$ | $0.3957$ | $0.3475$ | $0.3203$ | $0.3073$ | $0.3089$ | $0.2352$ | $0.1602$ | $0.1179$ |
| $\epsilon_2$ | $0.6216$ | $0.4722$ | $0.3488$ | $0.2441$ | $0.0736$ | $0.0177$ | $1.70\times10^{-3}$ | $1.49\times10^{-5}$ |
| $R<\epsilon_2$ | 是 | 是 | 是 | **否** | 否 | 否 | 否 | 否 |

折点的代价是 $O(1)$（Lévy 测度在 $\tau\to0$ 有 $\frac1{2\tau}$ 的对数发散密度），而目标只有 $o(1)$：该路线**只在 $\lambda^2\le1.7$ 成立，$\lambda^2\ge1.8$ 必败**，且余量随 $\lambda$ 指数恶化。这就是"重排"在本问题上失效的定量原因，登记为 `NUM`。

### 7.2 为什么 Cauchy–Schwarz 太松

推论 6.2 把 $G$ 的正性归到 $|\sum_k\frac{\alpha_k\beta_k}{\Lambda_k-E}|$ 的上界。但 A1★(ii) 的真实机制在于**符号与对齐**：由 $G(\epsilon_2)=0$ 与 $\epsilon_2\ll\Lambda_0$，
$$\frac{2\alpha_0\beta_0}{\Lambda_0-\epsilon_2}=1-2\sum_{k\ge1}\frac{\alpha_k\beta_k}{\Lambda_k-\epsilon_2}=:\Gamma\ \Longrightarrow\ \epsilon_2=\Lambda_0-\frac{2\alpha_0\beta_0}{\Gamma}.$$
即 $\epsilon_2>0$ 要求 $\alpha_0\beta_0$ 与 $\Lambda_0$ **同阶**（arb 实测 $\frac{\alpha_0}{\Lambda_0}=0.541,\ 0.573,\ 0.598,\ 0.616$ 于 $\lambda^2=3.0,3.5,4.0,4.5$——缓慢上升，没有塌缩），而 $\Phi(\epsilon_1)=0$ 只给 $\alpha_0\le\sqrt{\frac{a_0\Lambda_0}{2}}$——**弱得多**的约束。Cauchy–Schwarz 用的正是后者，故必然丢掉 $\sqrt{\Lambda_0}$ 与 $\Lambda_0$ 之间那一整个量级。**要闭合必须证 $\alpha_0=\langle\chi_0,d\rangle$ 的量级，而不是它的界**——这又是 Cor 33.2 的处方。

### 7.3 正确的形状是乘性的

| $\lambda^2$ | $\epsilon_1^{(12)}$ | $\epsilon_2^{(12)}$ | $\epsilon_2/\epsilon_1$ | $\Lambda_0^{(12)}$ |
| --- | --- | --- | --- | --- |
| $2.0$ | $1.36685\times10^{-3}$ | $8.60933\times10^{-2}$ | $63.0$ | $5.5038\times10^{-1}$ |
| $2.5$ | $1.17967\times10^{-5}$ | $2.06609\times10^{-3}$ | $175.1$ | $5.4123\times10^{-2}$ |
| $3.0$ | $8.46432\times10^{-8}$ | $1.86057\times10^{-5}$ | $219.8$ | $1.1295\times10^{-3}$ |
| $3.5$ | $3.41004\times10^{-10}$ | $1.16729\times10^{-7}$ | $342.3$ | $1.7206\times10^{-5}$ |
| $4.0$ | $1.37536\times10^{-12}$ | $8.74884\times10^{-10}$ | $636.1$ | $1.7883\times10^{-7}$ |

两个底谱都超指数塌缩，**但比值单调增**。⚠️ 比值本身依赖 $N$（$\lambda^2=3$ 时 $N=12$ 给 $219.8$、$N=20$ 给 $274.1$），所以目标形状里的 $\bar\epsilon_1$、$\underline{\epsilon_2}$ 必须是 $N$-一致的；下表只说明余量的量级。所以 A1★(ii) 不是"两个 $O(1)$ 量相减"的问题，而是"两个超指数小量的**比**"的问题：正确的目标形状是
$$\bar\epsilon_1(\lambda)<\underline{\epsilon_2}(\lambda),\qquad \frac{\underline{\epsilon_2}}{\bar\epsilon_1}\ \text{只需}>1,\ \text{实际可用余量}\ \ge60 .$$
上界 $\bar\epsilon_1$ 由 Ritz（`A-EVEN-BLOCK-CLOSED-FORM`、`A-POLY-RITZ-UPPER`）给，**已有**；缺的是 $\underline{\epsilon_2}$，即 `A-GAP-APRIORI-COUNT`。现有的解析下界 `A-ODD-GROUND-LB`（定理 I）实际到达 $\lambda^2\approx2.004$，其**方法天花板**（即使换成精确的 prolate 特征值）是 $\lambda^2\approx2.02$——两者都在算术起作用的 $\lambda^2\approx2.1$ 之下。**这就是 M6 剩下的全部缺口**，并且它坐在 `A-COMPLETENESS-OBSTRUCTION` 的墙**正上**（不是墙前）：$\underline{\epsilon_2}$ 必须用素数：纯阿基米德数据在 $\lambda^2\in[2.15,2.30]$ 上使 A1★(ii) **为假**（$\epsilon_2<\epsilon_1$）。⚠️ `route-a/legacy/attempts/finite/endpoint-criterion.md` 复核里那句"$\epsilon_2<0<\epsilon_1$"在**右端点失效**——$\lambda^2=2.30$、$N=14$ 时 $\epsilon_1=-5.877\times10^{-4}$ 也为负，两者同号；为假的是**次序**，不是符号。

## 8. 数值（两引擎）

**引擎 B**（float64，Fourier 求积）＋**本文件闭式引擎**（定理 2 与命题 3.4）：脚本 `route-a/legacy/attempts/finite/secular-duality--m6.py`，依赖 `route-a/legacy/attempts/finite/recheck--engine-b.py`（矩阵装配）与 `route-a/legacy/attempts/finite/positivity-map--m2.py`（把引擎矩阵换到 $V$-基并抽出型 (5.2) 数据——表 (A) 承重，故一并声明）。输出 `route-a/legacy/attempts/finite/secular-duality--m6.out.txt`、`route-a/legacy/attempts/finite/secular-duality--m6.json`。

**第二引擎**（arb 扇区块，$220$ 比特球算术；mpmath dps $=50$）：脚本 `route-a/legacy/attempts/finite/secular-duality--m6-arb.py`，依赖 `route-a/legacy/attempts/object/type52-sign-formula--l0-arb.py` 与 `route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py`。输出 `route-a/legacy/attempts/finite/secular-duality--m6-arb.out.txt`、`route-a/legacy/attempts/finite/secular-duality--m6-arb.json`。两者在**表示**（求积装配 vs 闭式扇区块）与**算术**（双精度 vs 球算术）上独立。

**(A) 定理 1 的重构**：$\max|\tilde A_{\rm engine}-\tilde A(a,b)|\le2.2\times10^{-16}$、$\max|\tilde B_{\rm engine}-\tilde B(a,b)|\le1.1\times10^{-16}$（引擎 B，$\lambda^2=1.8,2.0,2.5,3.0,4.5$）；arb 引擎 $\le4.2\times10^{-44}$。

**(B)/(K) 定理 2 的闭式**（按命题 3.4 求值）：

| $\lambda^2$ | 引擎 B：$\max_n|b_n-b_n^{\rm cl}|$ | 引擎 B：$\max_n|a_n-a_n^{\rm cl}|$ | arb：$b_n$ | arb：$a_n$ |
| --- | --- | --- | --- | --- |
| $2.0$ | $5.8\times10^{-16}$ | $4.7\times10^{-15}$ | $3.4\times10^{-36}$ | $7.0\times10^{-37}$ |
| $2.5$ | $1.1\times10^{-16}$ | $3.1\times10^{-15}$ | $4.2\times10^{-37}$ | $8.5\times10^{-38}$ |
| $3.0$ | $1.4\times10^{-15}$ | $2.4\times10^{-15}$ | $4.9\times10^{-38}$ | $9.9\times10^{-39}$ |
| $4.5$ | $1.3\times10^{-15}$ | $2.2\times10^{-15}$ | $5.8\times10^{-39}$ | $1.2\times10^{-39}$ |

⛔ 初稿这张表是 $10^{-4}$／$10^{-5}$，并把差额错记在引擎 B 的求积截断上；**那是本文件自己的求值方法的误差**（见 §3.4 的求值陷阱注）。**两台引擎都是对的。**

**(C) 定理 3 的算术轨迹**：$\lambda^2=2$ 时 $\mathcal S_n=\mathcal C_n\equiv0$（唯一原子在 $\ell=L$，贡献零，与 `A-SECTOR-STRUCTURE` 一致）；(4.1)–(4.2) 的残差 $\le1.1\times10^{-16}$（$\lambda^2=2.0,2.5,3.0,4.5$）；注 4.2 的 $n$-无关常数在 $n=0,\dots,6$ 上散布 $\le2.0\times10^{-15}$。

**(D) 2 维试探空间的亏空**（`route-a/legacy/attempts/finite/endpoint-criterion.md` 判据的定量寿命）：相对亏空 $-8.54\times10^{-1},-2.68\times10^{-2},+6.80\times10^{-3},+1.86\times10^{-3},+5.66\times10^{-4},+1.01\times10^{-3}$（$\lambda^2=2.0,2.5,3.0,3.5,4.0,4.5$），自 $\lambda^2=3$ 起**变号为失败**，但相对余量塌向 $0$——正是推论 7.1 预言的"恰好临界"。同表的 $\Phi(\epsilon_2)$ 全程严格为负（A1★(ii) 为真）。

**(E)/(L) 条件 (a) 的非退化**（arb，$50$ 位）：$\langle\chi_0,d\rangle=1.814\times10^{-1},\ 2.556\times10^{-2},\ 5.361\times10^{-4},\ 7.679\times10^{-6},\ 7.909\times10^{-8},\ 5.129\times10^{-10}$（$\lambda^2=2.0,\dots,4.5$）。⭐ 它**处处非零**——充分条件 $P_0d\ne0$ 其实一直成立，只是 float64 在 $\lambda^2\ge4$ 看不见它（引擎 B 打印 $\approx0$）。这不削弱注 5.2 的结论（要证 (a) 仍须用 $\Phi(\Lambda_0^-)<0$ 的形式），但读者不应误以为条件退化了。

**(F) 定理 4／5／6**（arb，$N=12$）：

| $\lambda^2$ | $\max_{\nu\in\mathrm{Sp}\tilde B}\|G(\nu)\|$ | $\|c-\xi_0G(\epsilon_1)\|$ | $\|\Phi(\epsilon_2)-\text{(5.5)}\|$ | 引理 S 相对残差 |
| --- | --- | --- | --- | --- |
| $2.0$ | $6.1\times10^{-43}$ | $1.3\times10^{-50}$ | $7.7\times10^{-45}$ | $2.9\times10^{-43}$ |
| $2.5$ | $7.5\times10^{-43}$ | $2.2\times10^{-50}$ | $8.6\times10^{-46}$ | $7.7\times10^{-43}$ |
| $3.0$ | $2.9\times10^{-43}$ | $8.3\times10^{-50}$ | $1.6\times10^{-46}$ | $8.0\times10^{-42}$ |
| $3.5$ | $5.5\times10^{-44}$ | $4.5\times10^{-49}$ | $2.0\times10^{-47}$ | $5.0\times10^{-40}$ |
| $4.0$ | $8.6\times10^{-43}$ | $1.3\times10^{-47}$ | $8.0\times10^{-47}$ | $1.0\times10^{-37}$ |

行列式恒等式 (5.2) 在三个测试点 $E=-3,-\frac12,\frac{a_0}{3}$ 上的相对误差 $\le9.9\times10^{-43}$。引擎 B（$N=20$）给出同样结论，残差 $10^{-11}\sim10^{-17}$。

**(F·cs) 推论 6.2 的左端**（arb 每个 $\lambda^2$ 块的 `(Cor CS)` 行，$N=12$）：$0.916899,\ 0.635384,\ 1.527744,\ 1.436413,\ 2.092468$（$\lambda^2=2.0,2.5,3.0,3.5,4.0$）——全部 $\ge\frac12$，判据失败（§7.2）。⚠️ 该量依赖 $N$：引擎 B 在 $N=20$ 给 $1.263,\ 0.766,\ 1.601,\ 1.494$（$\lambda^2=2.0,2.5,3.0,3.5$），结论不变。控制对象（表 (H) 末列，$N=20$）：真素数 $\lambda^2=2.3$ 给 $0.811490$、Beurling $\log2.2$ 给 $1.704837$。

**(G) 定理 3 的 PNT 残差**：见 (C)（脚本输出里这张表单列为 `## (G)`）。

**(M) §5 开头那句非对称性**：随机对称 $\tilde A$ 配随机 $b$ 给 $\max|\tilde B-\tilde B^{\mathsf T}|=2.682$；型 (5.2) 数据（$\lambda^2=2.5$）给 $7.6\times10^{-17}$，且与 (2.1) 直接生成的 $\tilde B$ 相差 $4.4\times10^{-16}$。

**(H) `Q-CONTROL`**：见本文开头的表。

**(I) 重排路线的代价**：见注 7.2 的表。

**(J)/(L) 低阶 Ritz 上界与 $\Lambda_0$**：见 §7.4 的表（arb，$50$ 位）。

**外部对抗性复核的独立数值**（见 §9）：复核者用自建脚本、直接对 (H2) 的 Lévy–Dirichlet 定义做 $40$ 位求积，得 (3.3) 残差 $\le1.1\times10^{-41}$、(3.4) 残差 $\le2.3\times10^{-40}$（含 $\lambda^2=10$）；并在随机型 (5.2) 数据上对定理 1、4、5、6 做了大样本测试（$0$ 反例）。这是本文件闭式的**第三条**独立验证路径。

## 9. 对抗性复核

按语料纪律"正面结论按更高标准复核；判否只需一个反例"，本节对每条正面结论逐条自审。

### 9.1 逐条风险表

| 定理 | 可能的失效点 | 处置 |
| --- | --- | --- |
| 1 | $n=m$ 与 $b_0=0$ 的边界情形；$g_0$ 行的因子 $\sqrt2$ | 证明中分 $n\ne m$／$n=m$ 两写；$\sqrt2$ 与两引擎对表到 $10^{-44}$ |
| 2a | $\omega_nL=2\pi n$ 被默认；$n=0$ 时 $b_0=0$ 须单独说 | 定理 2a 显式限 $n\ge1$；(3.3) 的每一步都用到 $\cos(\omega_nL)=1,\sin(\omega_nL)=0$，已在证明中点名 |
| 2b | $W$ 的对数发散（`A-ENGINE-WTAIL-WARN`） | 用闭式 $W(u)=\operatorname{artanh}e^{-u/2}+\arctan e^{-u/2}$，不用截断级数；arb 交叉检验 $10^{-31}$ |
| 3 | 分部积分的边界项；$\ell=L$ 的原子 | $\tilde\psi(0)=0$ 与 $\sin(2\pi n)=0$ 均已点名；$\ell=L$ 原子在 $b_n$、$a_n$ 中各自贡献零，独立复核（表 (C)） |
| 4 | $\tilde B$ 由 (2.3) 定义是否**对称**；$E\in\mathrm{Sp}\tilde A$ 的除外集；$\mathrm{Sp}\tilde B=G^{-1}(0)$ 的条件 | 对称性由 (2.1)（显式对称）给出，**不**依赖 (2.3)——§5 开头已把前提改写为"由一条型 (5.2) 数据生成"（任意实对称 $\tilde A$ 配任意 $b$ 给不对称的 $\tilde B$）；(5.2) 作为有理函数恒等式；零点集刻画补上 $\mathrm{Sp}\tilde A\cap\mathrm{Sp}\tilde B=\emptyset$ |
| 5 | $\epsilon_1<\Lambda_0$ 与 $\xi_0\ne0$ 两个前提 | 两者都写进定理；$\xi_0=0$ 时 $\xi_e\perp g_0$，则 $\epsilon_1\in\mathrm{Sp}\tilde A$ 故 $\epsilon_1=\Lambda_0$，与前提矛盾——所以第一个前提蕴含第二个（已补入 §9.3） |
| 6(3) | $E\uparrow\epsilon_2$ 的极限交换；$\epsilon_2$ 的**单重性**；$\langle\psi,b\rangle=0$ 与 $\langle q,\psi\rangle=0$ | $\Phi$ 在 $\epsilon_2<\Lambda_0$ 处解析，极限即取值；单重性与 $\langle q,\psi\rangle\ne0$ 现由 (5.3) 一行推出（**初稿漏了单重性、把 $\langle q,\psi\rangle\ne0$ 写成假设**，复核 audit_one 指出）；$\langle\psi,b\rangle=0$ 由 (2.3) 的转置排除 |
| 7 | (7.1)(7.2) 的谱展开需要完备本征基 | 有限维实对称，自动 |
| 推论 6.2 | 两个根号内函数的单调性；**Cauchy–Schwarz 的常数** | 单调性逐项 $\frac{d}{dE}\frac{1}{\Lambda_k-E}>0$；⛔ 初稿的常数差一个 $\sqrt2$，已改（陈述不变） |
| 数值 | 闭式的**求值方法** | ⛔ 初稿用 `mpmath.nsum` 与 $K=2\times10^{4}$ 截断，误差 $10^{-4}$，且把它错记在引擎 B 头上。命题 3.4 改用 $\psi,\psi'$ 精确求和；三条独立路径（引擎 B、arb、复核者的 $40$ 位求积）全部一致。`A-NSUM-TRAP-WARN` |
| 辖域 | 与旧结果的强弱比较 | ⛔ 初稿把 `route-a/legacy/attempts/finite/endpoint-criterion.md` 推论 2.1 记成"另需非退化性"，实际它是无条件的。已改；**比较辖域必须读旧证明** |

### 9.2 "证明过多"检验（逐条）

- **定理 1、4、5、6、7**：纯线性代数，对任意型 (5.2) 实对称矩阵成立——包括 A1★(ii) 为假的 Beurling 控制对象（§0.5 表实测）。故它们**不可能**单独证出 A1★(ii)：一致。
- **定理 2、3**：是恒等式（字典），不是不等式；它们对 Beurling 数据同样成立，只是 $\tilde\psi$ 换成该系统自己的误差函数——而后者不满足 PNT，这正是控制对象与真素数分开的地方。
- **推论 6.2**：是真不等式，实测在真素数与 Beurling 对象上**都失败**（真素数 $\lambda^{2}=2.3$ 给 $0.812$，Beurling $\log2.2$ 给 $1.705$，两者都 $>\frac12$）。⚠️ **这里初稿写过一句错话**：「若它成立会在 Beurling 对象上也成立并证出假命题，故它**必须**失败」。`A-COMPLETENESS-OBSTRUCTION` 约束的是**对整类 $\mathcal B_a$ 成立的陈述**，而 (5.7) 是一个在具体数据上取值的充分条件，完全可以在真素数处成立、在 Beurling 处失败而不矛盾。所以 (5.7) 的失败是**实测事实**，不是逻辑必然。（外部复核 audit_one 指出。）
- **推论 6.3**：只是 Schur 补改写，没有证明任何正性。

### 9.3 自审与外部复核抓到的五处（全部已改）

1. **定理 5 的冗余假设。** 初稿把「$\xi_0\ne0$」与「$\epsilon_1<\Lambda_0$」并列为假设；前者是后者的推论（若 $\xi_0=0$ 则 $(\tilde A-\epsilon_1)\boldsymbol\xi=0$ 且 $\boldsymbol\xi\ne0$，故 $\epsilon_1\in\mathrm{Sp}\,\tilde A$）。定理 5 只需条件 (a)。
2. ⛔ **但条件 (a) 不可去，而且辖域曾写反。** 初稿 CLAIM 5 写「不需要条件 (a)」，与定理 5 自身的假设冲突；更要紧的是 `route-a/legacy/attempts/finite/endpoint-criterion.md` 推论 2.1 本来就是**无条件**的，所以本文件的版本假设**更强**而不是更弱。CLAIM 5、推论 5.4 已改写，`A-ENDPOINT-ALGEBRAIC` 同步加注。**教训**：在写「这条比旧的更弱」之前，必须去读旧**证明**的假设，而不是读旧**记录的标题**。
3. ⛔ **定理 4 里附带的「交错」一句为假**，已删（§5.2 的注给了整数反例与本文件数据上的违例）。
4. ⛔ **推论 6.2 的证明少了一个 $\sqrt2$**，已改；(5.7) 的陈述不受影响。
5. ⛔ **定理 6(3) 的两处**：$\epsilon_2$ 的**单重性**原先没写（留数渐近需要它），现由 (5.3) 一行补出；「$\langle q,\psi\rangle\ne0$」从假设降为推论；证明末括注引错了式号（应为 (2.3) 的转置，不是 (5.3)），已改。

### 9.4 一条没有采用的"捷径"，及其证伪

曾考虑用 (7.1) 作充分条件"$\langle\beta,\psi\rangle\,\theta<0\Rightarrow$ A1★(ii)"。它**是**真定理（(7.1) 右端在 A1★(ii) 失败时非负），但推论 7.1 表明其前提在 $\lambda^2\ge2$ 从不成立（arb 引擎 $N=12$ 实测 $\langle\beta,\psi\rangle\,\theta=3.086,\ 0.1398,\ 2.743\times10^{-3},\ 5.401\times10^{-5},\ 8.685\times10^{-7}>0$，$\lambda^2=2.0,2.5,3.0,3.5,4.0$）。**本文件不把它登记为可用判据**，只登记为定理 7 的推论（说明"这一类判据为何为空"）。

---

