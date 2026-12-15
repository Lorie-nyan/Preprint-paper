---
rev: 10
route: A
area: semilocal
records: [A-ELL-DECAY, A-INTEGRALITY-ARCHIMEDEAN, A-LOCAL-N-IS-MP, A-MOMENTS-LATTICE, A-NO-COMMUTATION, A-NO-Q-EXPANSION, A-NV-NONLOCAL, BLOCKED-A-MULTI-LAMBERT, UNVER-PEETRE-LOCALITY]
supersedes: []
outcome: REFUTED
summary: 一般位集的矩是 $S$-单位群上的格和（`A-MOMENTS-LATTICE`）：多重 Lambert 只是整数 $\gamma$ 的部分，真分数 $\gamma$ 给出 Diophantine 部分，$r\ge2$ 时没有 $q$-展开（`A-NO-Q-EXPANSION`，`BLOCKED-A-MULTI-LAMBERT`）；秩一分解对一切位集照搬且纯阿基米德，整性是系数的性质（`A-INTEGRALITY-ARCHIMEDEAN`）；CCM24 的半局部候选 $-\mathsf G^2+\lambda^2N_{\mathsf V}$ 不与截断交换（`A-NO-COMMUTATION`，前提 `UNVER-PEETRE-LOCALITY`；$N_{\mathsf V}$ 的非局部性 `A-NV-NONLOCAL`），猜测局部的 $N$ 只在 Meixner–Pollaczek 族（`A-LOCAL-N-IS-MP`）；衰减 `A-ELL-DECAY`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：一般半局部矩的格和及乘积／Diophantine 拆分；两个有限位以上不存在单 q 展开的证明；数算子非局部性及 Sonin 强形式的具体有限测试；需与 archimedean-integrality 更正文共同读取的逐子集整性来源 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# B1′ 的拆分：先把「剩余三项」变成可判否的子目标

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-ELL-DECAY` `NUM`
> - `A-INTEGRALITY-ARCHIMEDEAN` `THM`
> - `A-LOCAL-N-IS-MP` `CONJ`
> - `A-MOMENTS-LATTICE` `THM`
> - `A-NO-COMMUTATION` `THM-COND`；前提 `UNVER-NV-NONLOCAL-CERT` `OPEN`、`UNVER-PEETRE-LOCALITY` `OPEN`
> - `A-NO-Q-EXPANSION` `THM`
> - `A-NV-NONLOCAL` `NUM`
> - `BLOCKED-A-MULTI-LAMBERT` `WARN`
> - `UNVER-PEETRE-LOCALITY` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §3.5 (c) 的判定框架：「闭合成 $\mathfrak{sl}_2$ 当且仅当 (77)：$a_n^{2}-a_{n-1}^{2}=2n+\frac12$」与「`CCM24-T5.2` 的唯一性说明 $\delta^{\mathsf V}\equiv0\iff\mathsf V=\{\infty\}$」按 `CCM24-L5.1`、`CCM24-T5.2` 的直读更正：闭合 $\iff a_n^{2}-a_{n-1}^{2}=2(n+c)$ 对某个 $c>0$（正确归一化 $\sigma(k)=2(N+c)$）；$2n+\frac12$ 是 $c=\frac14$，由最低权 $\frac12$ 选出。$\delta^{\mathsf V}_n$ 是相对 $c=\frac14$ 的缺陷；$\delta^{\mathsf V}\equiv0\iff\mathsf V=\{\infty\}$ 由 Jacobi 矩阵决定测度（矩问题确定）直接得出，不需要唯一性。(c) 问的问题不受影响。
> - §3.1 的 $z_\ell$ 与秩一块、§3.2 的 $c_{n,I}$：$z_\ell$ 应为 $2\ell+\tfrac12$：按原写 $z_\ell=(2\ell+\tfrac12)i$，$-iz_\ell=2\ell+\tfrac12$ 是实点，而 $\Gamma$-因子的极点在 $s=\pm i(2\ell+\tfrac12)$。共轭后的 $\ell$-块：$(\widetilde T_\ell)_{ij}=2(iz_\ell)^{i}(iz_\ell)^{j}$（$i+j$ 为偶），矩阵元是 $2P_m(iz_\ell)P_k(iz_\ell)$，$P_m=2^{1/4}\mathcal P_m$（阿基米德矩泛函的总质量是 $g(0)=2^{-1/2}$），奇扇区的 $\mathcal P_m(iz_\ell)$ 是纯虚数：故 $T^\pm_\ell=\pm2\sqrt2\,|\eta_\ell\rangle\langle\eta_\ell|$（偶／奇扇区），§3.2 的公式应为 $c_{n,I}=\prod_{\ell\in I}(\pm2\sqrt2\,\alpha_\ell)\det[\langle\eta_\ell,\eta_{\ell'}\rangle_n]$，与 `route-a/legacy/attempts/semilocal/archimedean-integrality.md` §2(a) 一致。「$c_{n,I}$ 纯阿基米德、与 $\mathsf V$ 无关」的结论不变。
> - HYP 的 H4、§3.3 与 §5 表中 B1.2 一行：H4 所待的核对已经做完，而且不再需要文献：式 (53) 由本文的秩一结构推出、逐子集整性由分圆论证证成（`route-a/legacy/attempts/semilocal/archimedean-integrality.md` §2），$\sigma(\ell,m)\in\mathbb Z$ 由 `A-SIGMA-INTEGRALITY` 在语料内证明。`A-INTEGRALITY-ARCHIMEDEAN` 是 `THM`，没有文献输入；§3.3 的初等论证不成立（见该节开头的勘误）。
> - §4.3 的标题、§6 末条与 DEP 之后「非 `THM` 输入」一段中定理 E 的状态：定理 E 是 `NUM`（`A-NV-NONLOCAL`）：全程 30 位浮点，格和与 $\vartheta$-和的截断都没有误差界，区间证书未做（`UNVER-NV-NONLOCAL-CERT`）。推论 E1 因此以它与前提 R 为前提（`A-NO-COMMUTATION` `THM-COND`）。
> - 命题 B 的证明，⚠️「交换 $\sum_\gamma$ 与 $\sum_\ell$ 在 $r\ge2$ 时需要 $\gamma\to1$ 的下界」一段中的 Baker 型下界：下界应写成 $\lvert\sum_ik_i\log p_i\rvert\ge\max(2,\max_i\lvert k_i\rvert)^{-C}$（`CLASSIC-BakerLinearForms` 的 $B\ge\max(2,\cdot)$）：$\max_i\lvert k_i\rvert=1$ 时原式要求 $\lvert\Lambda\rvert\ge1$，与 $\lvert\log3-\log2\rvert=0.405$ 矛盾。有限多个小 $\mathbf k$ 不影响交换求和次序的论证，结论不变；索引 `A-MOMENTS-LATTICE` 的 `hyp` 已改（⑭-1，P7R14-1-12）。

**性质**：本文件是**拆分**，不是攻坚。它做的事只有三件：(1) 把 `04-PROBLEMS.md` B1′ 卡片的 (a)(b)(c) 三个「剩余项」逐条问「它的精确陈述是什么、直接的必要条件检验是什么」；(2) 为此做了两组便宜的计算（矩的结构、$N_{\mathsf V}$ 的局部性），其结果直接改写了 (a)(b) 的预期，并判否了 CCM24 自己的半局部候选的强 Sonin 性质；(3) 输出子目标 B1.0–B1.5 的卡片，写回 `04-PROBLEMS.md`。

⚠️ **关于 CCMq24 的一手核对方式（须如实记）**：`CCMq24` 不在 `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 中（`in_archive: false`）。本文件引用的 CCMq24 公式（命题 3.2、命题 4.1、推论 4.2、命题 5.2、式 (53)、定理 5.6）经摘录工具从 arXiv:2403.01247v1 的 HTML 版提取，**未人工翻阅 PDF**；凡承重于这些公式的结论在 `DEP` 中单列，登记为 `theorem_forty`。**但本文的引理 A、命题 B、定理 E 不以它们为前提**——它们从 `CCM24-T1-S4`（档案行 6884–6899）与 $\eta_{\mathsf V}$ 的定义（档案 (P10)）独立推出，CCMq24 的公式只用来**对表**。

⚠️ **本文件的一个非数学事实**：本会话开始时 `attempts/B1/` 里已有一份**上一次运行**留下的、未跑完的 `route-a/legacy/attempts/semilocal/moments-and-integrality--numerics.py` 与半份输出（同一会话的早先一次执行被中断）。本文把它整个重写、重跑；旧文件不保留。

---

## CLAIM

B1′ 的三个剩余项 (a)(b)(c) 中，(a) 的预期形式（「多重 Lambert 级数」）**为假**，(b) 按字面**不良定义**（$|\mathsf V_f|\ge2$ 时不存在 $q$-展开）但有一个**自动成立**的重述，(c) 很可能**判否**（Lambert／Catalan 结构是阿基米德位的极点结构，不是闭合条件）；而 B1 真正的、此前未被卡片写出的内容是 **Sonin 约束**——CCM24 自己的半局部候选 $W_{\lambda,\mathsf V}=-\mathsf G^2+\lambda^2N_{\mathsf V}$ 是否与半局部 Sonin 投影交换。本文给出判定它的一个便宜测试并跑了它：**强形式判否**（$N_{\mathsf V}$ 不是模变量的微分算子）。

## HYP

- **H1** `CCM24-T1-S4`（`THM`）：$F_\mu(E_{\mathsf V}f)=\prod_{p\in\mathsf V_f}L_p(\tfrac12-is)\cdot F_\mu w_\infty f$；谱测度 $dm_{\mathsf V}=|\prod_{v\in\mathsf V}L_v(\tfrac12-is)|^2ds$。
- **H2** 定义（档案 (P10)、(P8)）：$\eta_{\mathsf V}(f)=$ $\mathbf 1_{R_{\mathsf V}}\otimes f$ 在 $L^2(X_{\mathsf V})^{K_{\mathsf V}}$ 中的类；$w_{\mathsf V}\eta_{\mathsf V}=E_{\mathsf V}$，$E_{\mathsf V}(f)(u)=u^{1/2}\sum_{n\in\Gamma_+\cap\mathbb Z}f(nu)$；$\xi_{\mathsf V}=\eta_{\mathsf V}(h_0)$，$h_0=2^{1/4}e^{-\pi x^2}$；$\Gamma_+=\mathbb Q_{\mathsf V,+}^\times\cong\mathbb Z^{r}$，$r=|\mathsf V_f|$。
- **H3** 标准的 Beta 积分：$\int_{\mathbb R}\Gamma(a+ix)\Gamma(a-ix)e^{ixy}\,dx=2\pi\Gamma(2a)\,e^{ay}(1+e^y)^{-2a}$（本文数值复核到 15 位）。
- **H4**（仅 B1.2 的重述用到）CCMq24 命题 5.2／式 (53) 如摘录，且定理 5.6 的整性证明是**逐 $\ell$** 的（即 $\mathrm{Tr}\wedge^m\mathcal A_n=\sum_{|I|=m}c_I\prod_{\ell\in I}L_\ell$ 中每个 $c_I\in\mathbb Z[1/\sqrt2]$）。**未核（`theorem_forty`）**；本文 §3.3 给出一个独立的初等论证，但它也承重于式 (53) 的摘录。
- **H5**（B1.4 的判据）「候选算子与半局部 Sonin 投影交换」取 `CM22-COMMUTE` 的形式：$[W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]=0$（同一 $\lambda$）。档案对半局部候选写的约束是较弱的「负谱部分 $=$ Sonin 空间（至多差有限维）」（行 6972–6979）；本文判定的是强形式，弱形式留为 B1.4(ii)。
- **R**（正则性，Lemma C 用）：若 $N_{\mathsf V}$ 在 $\mathrm{span}\{\psi_k\}$ 上是局部算子（Schwartz 核支在对角线上），则它在那里是带**函数**系数的微分算子（Peetre 定理的适用性；分布系数版本未排除）。**未证（`UNVER-PEETRE-LOCALITY`）。**

## DEP

| 记录 | 状态 | 用于 |
|---|---|---|
| `CCM24-T1-S4` | `THM` | 引理 A、命题 B |
| `CCM24-T4.6`、`CCM24-P4.5` | `THM` | B1.4 的 Sonin 空间 |
| `CCM24-ALG`、`CCM24-ALG-N`、`CCM24-P2.4` | `THM` | 候选算子的形式；Jacobi 矩阵 (12)(13) |
| `CCM24-T5.2`、`CCM24-P5.1` | `THM` | B1.3 的闭合关系 (77)、缺陷 $\Upsilon$（档案行 7028–7045）；定理 D |
| `CCMq24-P4.1`、`CCMq24-C4.2`、`CCMq24-T5.6` | `THM`（**未入档案**，经工具摘录） | 只作**对表**；B1.2 的重述承重于 H4 |
| `CCM24-GAP-ANS` | `OPEN` | 被拆分的对象 |
| `CM22-COMMUTE` | `THM` | H5 的判据来源 |
| `S-SONIN-NOT-EQUIVARIANT` | `THM` | B1.4 的旁证 |
| `SPEC-TWO` | `WARN` | 遵守：§3.3 对 $\sqrt2$ 来源的说明**不是论证**，只是簿记 |
| `theorem_eleven` | 未结案（风险中） | §3.4 给出重判依据 |

非 `THM` 输入：`CCM24-GAP-ANS`（`OPEN`，被拆分对象，不承重）；`theorem_eleven`（被重判，不承重）；H4（`theorem_forty`，只承重 §3.2–3.3「$c_{n,I}\in\mathbb Z[1/\sqrt2]$」这一句）；**R（`UNVER-PEETRE-LOCALITY`，只承重推论 E1「不交换」这一步；定理 E 本身不依赖它）**。其余结论无非 `THM` 输入。

---

## 0. 记号

$\mathsf V=\mathsf V_f\cup\{\infty\}$，$r=|\mathsf V_f|$，$q_p=1/p$。$\Gamma_+=\{\prod_{p\in\mathsf V_f}p^{k_p}:k\in\mathbb Z^r\}$；对 $\gamma\in\Gamma_+$ 写 $\gamma=a_\gamma/b_\gamma$（既约，$a_\gamma,b_\gamma$ 为 $\mathsf V$-光滑正整数）。$g(u):=(2\cosh u)^{-1/2}=(e^u+e^{-u})^{-1/2}$。$\alpha_\ell:=(-4)^{-\ell}\binom{2\ell}{\ell}$（$(1+x^2)^{-1/2}$ 的系数）。$\zeta_{\mathsf V}(1):=\prod_{p\in\mathsf V_f}(1-q_p)^{-1}$。
矩：$m_{2k}(\mathsf V):=\int s^{2k}\,|\Gamma(\tfrac14+\tfrac{is}2)|^2\prod_{p\in\mathsf V_f}|1-p^{-1/2+is}|^{-2}\,ds$（省去常数 $\pi^{-1/2}$，与 `CCM24-T1-S4` 的 $dm_{\mathsf V}$ 只差常数）；归一化矩 $c_{2k}:=m_{2k}/m_0$。

---

## 1. 引理 A（阿基米德因子的极点展开）`THM`（初等）

$$\int_{\mathbb R}|\Gamma(\tfrac14+\tfrac{is}2)|^2e^{isu}\,ds=4\pi^{3/2}\,g(u),\qquad g(u)=\sum_{\ell\ge0}\alpha_\ell\,e^{-(2\ell+\frac12)|u|}\quad(u\ne0).$$

**证明**：H3 取 $a=\tfrac14$、$x=s/2$。第二式：$g(u)=e^{-|u|/2}(1+e^{-2|u|})^{-1/2}$ 展开。**另一读法**（簿记）：$\Gamma(\tfrac14+\tfrac{is}2)\Gamma(\tfrac14-\tfrac{is}2)$ 在 $s=i(2\ell+\tfrac12)$ 的留数是 $\tfrac2i\tfrac{(-1)^\ell}{\ell!}\Gamma(\ell+\tfrac12)=\tfrac{2\sqrt\pi}{i}\alpha_\ell$，故 $u>0$ 时把围道推到上半平面，**逐项恰为 $4\pi^{3/2}\alpha_\ell e^{-(2\ell+1/2)u}$**——$\alpha_\ell$ 就是阿基米德局部因子 $L_\infty(\tfrac12\pm is)$ 的极点 $s=\pm i(2\ell+\tfrac12)$ 的留数。∎

数值（`route-a/legacy/attempts/semilocal/moments-and-integrality.out.txt` (A)）：$u=0,0.5,1.3,2.0$ 两边一致到 $10^{-14}$；留数 $\ell=0..3$ 一致到 $10^{-11}$。

## 2. 命题 B（一般 $\mathsf V$ 的矩：格和形式）`THM`（无非 `THM` 输入）

$$m_{2k}(\mathsf V)=4\pi^{3/2}\,\zeta_{\mathsf V}(1)\sum_{\gamma\in\Gamma_+}\frac{(-1)^k\,g^{(2k)}(\log\gamma)}{\sqrt{a_\gamma b_\gamma}}
\;=\;4\pi^{3/2}\,\zeta_{\mathsf V}(1)\Bigl[c_0(2k)+(-1)^k\sum_{\ell\ge0}f_k(2\ell+1)\,L^{\mathsf V}_\ell\Bigr],$$
其中 $c_0(2k)=(-1)^kg^{(2k)}(0)$（纯阿基米德矩），$f_k(2\ell+1)=2(2\ell+\tfrac12)^{2k}\alpha_\ell$（CCMq24 命题 4.1 的记号），而
$$\boxed{\ L^{\mathsf V}_\ell:=\sum_{\gamma\in\Gamma_+,\ \gamma>1}\frac{b_\gamma^{\,2\ell}}{a_\gamma^{\,2\ell+1}}\ }$$
是取代 Lambert 级数的对象。$r=1$ 时 $\gamma=p^n$、$b_\gamma=1$，$L_\ell=\sum_{n\ge1}q^{n(2\ell+1)}=\frac{q^{2\ell+1}}{1-q^{2\ell+1}}$，**恰为 CCMq24 命题 4.1 的 Lambert 级数**——对表通过（数值到 $10^{-12}$）。

**证明**：$\prod_p|1-p^{-1/2+is}|^{-2}=\sum_{m,n\in\mathbb N^r}\prod_ip_i^{-(m_i+n_i)/2}e^{is\langle m-n,\log p\rangle}$；按 $d=m-n\in\mathbb Z^r$ 归并，$\sum_{m_i-n_i=d_i}p_i^{-(m_i+n_i)/2}=p_i^{-|d_i|/2}(1-q_i)^{-1}$；$\prod_ip_i^{-|d_i|/2}=(a_\gamma b_\gamma)^{-1/2}$，$\langle d,\log p\rangle=\log\gamma$。代入引理 A 得第一式（绝对收敛：$|g^{(2k)}(u)|\le C_ke^{-|u|/2}$，故通项 $\le C_k/\max(a_\gamma,b_\gamma)$，而 $\sum_\gamma1/\max(a,b)<\infty$）。第二式：对 $\gamma>1$ 用引理 A 的展开，$\frac{1}{\sqrt{ab}}\gamma^{-(2\ell+1/2)}=\frac{b^{2\ell}}{a^{2\ell+1}}$；$\gamma<1$ 由 $g$ 偶性给同样贡献（因子 $2$ 进 $f_k$）。⚠️ **交换 $\sum_\gamma$ 与 $\sum_\ell$ 在 $r\ge2$ 时需要 $\gamma\to1$ 的下界**：$\sum_\ell|\alpha_\ell|(2\ell+\tfrac12)^{2k}(b/a)^{2\ell}\asymp(\log\gamma)^{-2k-1/2}$，而 $\gamma=a/b$ 可任意接近 $1$（Kronecker）；用 Baker 型下界 $|\sum k_i\log p_i|\ge\max|k_i|^{-C}$，配合 $a_\gamma\ge2^{\max|k_i|/2}$，得 $\sum_\gamma a^{-1}(\log\gamma)^{-2k-1/2}<\infty$。**$r=1$ 时不需要任何 Diophantine 输入**（$|\log\gamma|\ge\log p$）。∎

**同一句话的另一面**：$\eta_{\mathsf V}$ 的展开（unfolding）直接给出 $\langle e^{it\mathsf G}\xi_{\mathsf V}|\xi_{\mathsf V}\rangle=\sum_{\gamma\in\Gamma_+}\sqrt2\,(a_\gamma^2e^{t}+b_\gamma^2e^{-t})^{-1/2}$（$p$-adic 因子 $\int\mathbf 1_{R}(x)\mathbf 1_{R}(\gamma x)dx=1/b_\gamma$，阿基米德因子 $\sqrt2e^{t/2}(e^{2t}+\gamma^2)^{-1/2}$），即 CCMq24 命题 3.2 对**一般** $\mathsf V$ 的形式。

数值（`route-a/legacy/attempts/semilocal/moments-and-integrality.out.txt` (B)(C)）：$\mathsf V_f=\{2\},\{3\},\{2,3\},\{2,5\},\{2,3,5\}$、$k\le3$，直接求积 vs 格和（既约对 $\max(a,b)\le10^{13}$）相对误差 $\le10^{-13}$（$r=1$）、$\le10^{-11}$（$r=2$）、$\le2\times10^{-10}$（$r=3$）；$\ell$-展开式（$\ell\le6000$，相邻部分和平均）在 $\{2,3\}$ 上 $k\le2$ 一致到 $10^{-9}$。⚠️ **$\ell$-展开在 $r\ge2$ 时收敛极慢**：$\{2,3\}$、$k=2$ 的通项在 $\ell=100$ 处仍是 $44$；$\{2,3,5\}$、$k=2$ 在 $\ell=6000$ 处仍是 $10^4$（未收敛）。原因见观察 B3。**格和形式才是可用的那个。**

### 2.1 推论 B1（矩的分解：乘积部分 ＋ Diophantine 部分）`THM`

$$L^{\mathsf V}_\ell=\Bigl[\prod_{p\in\mathsf V_f}\frac1{1-q_p^{2\ell+1}}-1\Bigr]+\Delta_\ell(\mathsf V),\qquad
\Delta_\ell(\mathsf V):=\sum_{\substack{\gamma\in\Gamma_+,\ \gamma>1\\ b_\gamma>1}}\frac{b_\gamma^{\,2\ell}}{a_\gamma^{\,2\ell+1}}\ \ge0,$$
第一项来自 $\gamma\in\mathbb Z$（$b_\gamma=1$）——这就是卡片 (a) 预期的「多重 Lambert 级数」；第二项来自**真分数** $\gamma=a/b>1$、$b>1$，**当且仅当 $r\ge2$ 时非零**（$r=1$ 时没有 $a,b>1$ 的既约 $S$-单位）。$r=2$、$\mathsf V_f=\{p_1,p_2\}$ 时
$$\Delta_\ell=\sum_{m,n\ge1,\ p_1^m>p_2^n}q_1^{(2\ell+1)m}\,p_2^{\,2\ell n}+\sum_{m,n\ge1,\ p_2^n>p_1^m}q_2^{(2\ell+1)n}\,p_1^{\,2\ell m},$$
求和域是格 $\mathbb Z^2$ 被**无理**直线 $m\log p_1=n\log p_2$ 切出的半平面（Beatty 型），且通项含**正**幂 $p_2^{2\ell n}$。

⟹ **卡片 (a) 的预期「矩应为多重 Lambert 级数」判否。** 而且 Diophantine 部分不是小修正：$\mathsf V_f=\{2,3\}$ 时 $\Delta_\ell/L_\ell=0.45,0.73,0.88,0.99$（$\ell=0,1,2,5$）；$\{2,3,5\}$ 时 $0.68,0.89,0.96,0.998$（`route-a/legacy/attempts/semilocal/moments-and-integrality.out.txt` (C)）。**乘积部分随 $\ell$ 指数衰减，Diophantine 部分不——它很快成为全部。**

### 2.2 推论 B2（$|\mathsf V_f|\ge2$ 时不存在 $q$-展开）`THM`

把素数换成实参数 $p_i=1/q_i>1$（命题 B 的格和对任意实 $p_i>1$ 有定义），令 $\Phi_k(q):=c(2k,\mathsf V)$（未归一化矩，$=m_{2k}/(4\pi^{3/2}\zeta_{\mathsf V}(1))$）。则 $r\ge2$ 时 $\Phi_k$ 在 $q=0$ **不可微**，遑论幂级数。证（$k=0$）：$\Phi_0=\sum_{\gamma}(a_\gamma^2+b_\gamma^2)^{-1/2}$；沿射线 $q_2=\lambda q_1$，一阶项来自 $d=(\pm1,0),(0,\pm1),\pm(1,-1)$：
$$\Phi_0(q_1,\lambda q_1)=\tfrac1{\sqrt2}+q_1\Bigl(2+2\lambda+\frac{2\lambda}{\sqrt{1+\lambda^2}}\Bigr)+O(q_1^2),$$
方向导数不是 $\lambda$ 的线性函数（$\pm(1,-1)$ 项 $q_1q_2(q_1^2+q_2^2)^{-1/2}$ 在原点连续但不可微；其余项 $O(q_1^2)$ 对紧集上的 $\lambda$ 一致）。$r=1$ 时同一格和是 $q$ 的幂级数（$|\log\gamma|\ge\log p$ 使每项在 $|q|<1$ 解析且一致收敛）。数值：$\lambda=1,2,3$ 的斜率 $5.4146,7.7896,9.8988$ 对公式 $5.4142,7.7889,9.8974$（`route-a/legacy/attempts/semilocal/moments-and-integrality.out.txt` (D)，差是 $O(q)$ 项）。∎

⚠️ **边界**：本推论说的是**自然的格和函数**没有 $q$-展开。「是否存在某个别的 $\mathbb Z[1/\sqrt2]$-系数级数恰在素数对 $(1/p_1,1/p_2)$ 上取到这些值」是另一个问题（只在稀疏集上插值，可被 $\sin(\pi/q_1)\sin(\pi/q_2)$ 之类的项玩弄），本文不主张任何关于它的结论。

### 2.3 观察 B3（$L^{\mathsf V}_\ell$ 的衰减是次指数的）`NUM`

$r=1$：$L_\ell=q^{2\ell+1}(1+O(q^{2\ell+1}))$，**指数**衰减。$r\ge2$：$L_\ell\ge\max_{\gamma>1}a_\gamma^{-1}\gamma^{-2\ell}$，取 $\gamma=p_1^m/p_2^n$ 接近 $1$（$\log\gamma\approx c/m$，$a\approx p_1^m$），最优 $m\asymp\sqrt\ell$ 给 $L_\ell\gtrsim e^{-C\sqrt\ell}$。数值（$\mathsf V_f=\{2,3\}$，`route-a/legacy/attempts/semilocal/moments-and-integrality.out.txt` (E)）：$\ell=5,\dots,400$ 上 $\ell^{-1}\log L_\ell$ 从 $-0.55$ 单调趋 $0$（$-0.06$ 于 $\ell=400$），而 $\ell^{-1/2}\log L_\ell$ 停在 $-1.2\sim-1.5$；同 $\ell$ 的单素数 $L_\ell(2)$ 是 $10^{-242}$。**含义**：秩一展开 $\mathcal A^{\mathsf V}_n=\sum_\ell\alpha_\ell L^{\mathsf V}_\ell T_\ell$（§3）在 $r\ge2$ 时收敛慢得多，速率由 $\log p_i/\log p_j$ 的连分数控制。这与 `S-PHASE-AP`（频率 $k\log p$ 两两不同、与能量无关）是同一件事的另一面：**秩 $\ge2$ 的单位群经 Kronecker 稠密性进入分析。**

---

## 3. 对 (b)、(c) 的后果

### 3.1 秩一结构对一般 $\mathsf V$ 照搬 `THM`（给定命题 B）

Hankel 矩阵 $\mathcal D_n(\mathsf V)_{ij}=c(i+j,\mathsf V)$（$i+j$ 奇时为 $0$）。由命题 B，
$$\mathcal D_n(\mathsf V)-\mathcal D_n(\infty)=\sum_{\ell\ge0}\alpha_\ell\,L^{\mathsf V}_\ell\,\widetilde T_\ell,\qquad(\widetilde T_\ell)_{ij}=(-1)^{(i+j)/2}\,2\,(2\ell+\tfrac12)^{i+j}\,\mathbf 1_{i+j\ \text{even}},$$
而 $\widetilde T_\ell$ 在偶／奇坐标子空间上各是**秩一**（$v_\ell(i)=(i(2\ell+\tfrac12))^i$ 的实／虚部），**与 $\mathsf V$ 无关**。共轭以 $\mathcal D_n(\infty)^{-1}$ 后就是 CCMq24 命题 5.2 的 $\mathcal A_n^\pm=\sum_\ell\alpha_\ell L_\ell T_\ell^\pm$，$\eta_\ell(m)=\mathcal P_m(-iz_\ell)$、$z_\ell=(2\ell+\tfrac12)i$——**即阿基米德正交多项式在 $\Gamma$-因子极点处的取值**（引理 A 的另一读法）。半局部信息**全部**压缩在标量序列 $(L^{\mathsf V}_\ell)_\ell$ 里。

### 3.2 (b) 的重述

推论 4.2 的形式 $a_n^{\mathsf V\,2}=(n+\tfrac12)(n+1)\frac{\Delta_{n-1}\Delta_{n+1}}{\Delta_n^2}$ 对任何 $\mathsf V$ 照搬（它只是 Hankel 行列式恒等式加阿基米德归一化）。由 Cauchy–Binet，
$$\Delta^{\mathsf V}_n=\det(1+\mathcal A^{\mathsf V}_n)=\sum_{I\subset\mathbb N\ \text{finite}}c_{n,I}\prod_{\ell\in I}L^{\mathsf V}_\ell,\qquad c_{n,I}=\Bigl(\prod_{\ell\in I}\alpha_\ell\Bigr)\det\bigl[\langle\eta_\ell,\eta_{\ell'}\rangle_n\bigr]_{\ell,\ell'\in I},$$
$c_{n,I}$ **纯阿基米德、与 $\mathsf V$ 无关**。于是「整性」在 $r\ge2$ 时**唯一可能的含义**是 $c_{n,I}\in\mathbb Z[1/\sqrt2]$。而这对 $r=1$ **就是**定理 5.6 的内容（在 H4 下）：$q$-展开系数是 $\sum_Ic_{n,I}\cdot[q^N]\prod_{\ell\in I}L_\ell$，后者是非负整数。**故 (b) 的答案：整性「持续」，但它从来不是半局部的性质——它是 $c_{n,I}$ 的性质，取代 Catalan 数的是「什么也不需要」。** 反过来，$r\ge2$ 时把 $\Delta^{\mathsf V}_n$ 按任何 $q_p$ 展开都不存在（推论 B2），故定理 5.6 的字面形式**不能**推广，也**不必**推广。

### 3.3 $c_{n,I}\in\mathbb Z[1/\sqrt2]$ 的一个初等理由（本文重构，非 CCMq24 原证；承重于 H4／`theorem_forty`）

> ⛔ **勘误（`route-a/legacy/attempts/semilocal/archimedean-integrality.md` §2(d)）**：下面的论证最后一步（「其余 $|p_\ell(j)|r_{\ell j}\in\mathbb Z[\tfrac12]$」）**不成立**——引理 5.5(ii) 只控制到分母 $\prod_{\ell\in I}\binom{2\ell}\ell^2$，$\prod\alpha_\ell$ 只补一个 $\prod\binom{2\ell}\ell$，奇分母未被排除。**结论仍然正确**，正确的证明是 CCMq24 分圆论证的逐系数化（theorem_forty-check §2(c)），并已精确验证到 $|I|\le3$、$\ell\le5$、块 $\le5$。原文保留如下，只作记录。

式 (53)：$\ell$-块的矩阵元是 $(-1)^{j+\ell}2^{3/2-2\ell-i-j}\sqrt{\sigma(\ell,i)\sigma(\ell,j)}$，$\sigma(\ell,m)=\binom{2\ell}\ell\binom{2m}mp_\ell(m)^2$，$\binom{2\ell}\ell p_\ell(m)\in\mathbb Z$。对 $I=\{\ell_1<\dots<\ell_m\}$，Cauchy–Binet 把 $c_{n,I}$ 写成 $\sum_J\det[\sqrt{\sigma(\ell,j)}\,r_{\ell j}]_{\ell\in I,j\in J}^2$；每个行列式的每一项都含**同一组**因子 $\prod_{\ell\in I}\sqrt{\binom{2\ell}\ell}\prod_{j\in J}\sqrt{\binom{2j}j}$，可整体提出，平方后成整数，剩下的 $|p_\ell(j)|r_{\ell j}\in\mathbb Z[\tfrac12]$；$2^{3/2}$ 的幂给出 $\sqrt2$。⚠️ 顺带：$\sqrt2$ 的来源是 $h_0=2^{1/4}e^{-\pi x^2}$ 的归一化与 $\sigma$ 中的中心二项式，**全在阿基米德位**。按 `SPEC-TWO`，这一句只是簿记，不是关于「三处 2」的任何论证。

### 3.4 对 `theorem_eleven` 的重判依据

`theorem_eleven` 说「$\mathbb Z[1/\sqrt2]$ 整性是独立于 metaplectic 路线的**半局部端**刚性证据」。§3.1–3.3 表明整性的载体 $c_{n,I}$ 是阿基米德正交多项式在 $\Gamma$-极点的取值——**它是阿基米德 $\mathfrak{sl}_2$ 刚性（`CCM24-T5.2`）的影子，不是半局部端的新刚性**；半局部端进来的只有标量 $L^{\mathsf V}_\ell$，而它们（$r\ge2$）是 Diophantine 的、不满足任何代数关系。`theorem_eleven` 的验证方案（对 $|\mathsf V|=3$ 试算整性）作为判据是失效的：它测的东西不携带半局部信息，且 $r\ge2$ 时根本没有 $q$-展开可供试算。**判否 `theorem_eleven` 的理由部分**：整性不是半局部刚性证据；B1′ 的「可行性上调」撤回，B1′ 的可行性现在系于 B1.4。

### 3.5 (c) 的判定框架（B1.3，本文未跑）

档案行 7028–7045：对任何偶测度的 Jacobi 矩阵 $A$，引理 5.1(i)(ii) **总**成立；闭合成 $\mathfrak{sl}_2$ 当且仅当 (77)：$a_n^2-a_{n-1}^2=2n+\tfrac12$。定义**闭合缺陷** $\delta^{\mathsf V}_n:=(a^{\mathsf V}_n)^2-(a^{\mathsf V}_{n-1})^2-2n-\tfrac12$（$=\Upsilon$ 的对角元 $\tfrac1id_n$ 减去阿基米德值）。`CCM24-T5.2` 的唯一性说明 $\delta^{\mathsf V}\equiv0\iff\mathsf V=\{\infty\}$。(c) 问的是：Lambert／Catalan 结构是否给出**另一条**唯一定出 $a^{\mathsf V}_n$ 的代数条件。由 §3.1，$a^{\mathsf V}_n$ 是 $c_{n,I}$（阿基米德）与 $L^{\mathsf V}_\ell$ 的万有函数；「代数闭合条件」若存在，必须是关于序列 $(L_\ell^{\mathsf V})_\ell$ 的条件。$r=1$ 时 $L_\ell=\Lambda(q^{2\ell+1})$、$\Lambda(x)=x/(1-x)$——一个真正的函数关系；$r\ge2$ 时 $L_\ell=\Lambda$-型关系**不存在**（推论 B1 的 Beatty 项不是任何一个变量的函数）。**判否路线**（便宜）：算 $\delta^{\mathsf V}_n$（$\mathsf V_f=\{2\}$ 与 $\{2,3\}$，$n\le20$，高精度 Hankel），对 $n$ 做多项式拟合；若 $\delta_n$ 不是 $n$ 的低次多项式，则 $A^{\mathsf V},N_{\mathsf V}$ 生成的不是任何有限生成多项式代数（Askey–Wilson 型也排除）。**另一条**：定理 D（§4）已说明局部性与闭合是同一件事——$N_{\mathsf V}$ 非局部即 $f$ 非仿射。

---

## 4. B1 的真正内容：Sonin 约束（B1.4）

### 4.1 候选算子是什么

档案行 6952–6960（CCM24 定理 4.1 与其后一段）：半局部 Hermite 算子 $N_{\mathsf V}$ 是循环对 $(\mathsf G,\xi_{\mathsf V})$ 的正交多项式基的分次，其本征函数 $\eta_{\mathsf V}(P^{\mathsf V}_n(x)e^{-\pi x^2})$ **依赖于 $\mathsf V$**（$\eta_{\mathsf V}$ 非酉），且 $N_{\mathsf V}\circ\eta_{\mathsf V}\ne\eta_{\mathsf V}\circ N_\infty$（注记 4.2）。**半局部 prolate 候选是 $W_{\lambda,\mathsf V}=(H+\tfrac12)^2+\lambda^2N_{\mathsf V}=-\mathsf G^2+\lambda^2N_{\mathsf V}$**（原文措辞）。档案随后写：CM22 的「Sonin 空间 $=$ 负谱部分（差有限维）」是**对半局部候选的又一条约束**（行 6972–6979）。**这条约束在 B1′ 卡片里没有出现。** 它才是 `CCM24-GAP-ANS` 中「pin down」的实质：算出 $a^{\mathsf V}_n$ 只是把候选写显式，不是验收。

### 4.2 强形式的验收判据与它的一个便宜必要条件

阿基米德机制（`CM22-COMMUTE`, M3）是 $[W_\lambda,P_\lambda]=0$：因 $W_\lambda=\partial(x^2-\lambda^2)\partial+\ldots$ 是**散度形**微分算子、二阶系数在截断点为零。半局部：$L^2(X_{\mathsf V})^{K_{\mathsf V}}\cong L^2(C_{\mathsf V})^{K_{\mathsf V}}\cong L^2(\mathbb R^\times_+,d^*u)$（$u$ = 模），$P^{\mathsf V}_\lambda$ 是乘以 $\mathbf 1_{u\le\lambda}$，$\mathsf G=-iu\partial_u$（因 $E_{\mathsf V}(e^{it\mathsf G}f)(u)=E_{\mathsf V}(f)(e^tu)$）；半局部 Sonin 空间全在 $K_{\mathsf V}$-不变部分内（`CCM24-T4.6`：它是 $\theta_{\mathsf V}$ 的像，$\sigma_p$ 是 $\mathbb Z_p^\times$-不变的）。

**引理 C**（局部性）`THM-COND`（前提 R）：若 $[-\mathsf G^2+\lambda^2N_{\mathsf V},\mathbf 1_{u\le\lambda}]=0$ 对一切 $\lambda>0$ 成立（每个 $\lambda$ 配自己的截断），则 $N_{\mathsf V}$ 的 Schwartz 核支在对角线上，从而（R）是 $u$ 的微分算子，且阶 $\le2$。证：$[-\mathsf G^2,\mathbf 1_{u\le\lambda}]=[(u\partial_u)^2,\mathbf 1_{u\le\lambda}]$ 支在 $\{u=\lambda\}$（只含 $\delta_\lambda,\delta'_\lambda$）；故 $[N_{\mathsf V},\mathbf 1_{u\le\lambda}]$ 亦然；对 $u_0<\lambda<v_0$ 其核在 $(u_0,v_0)$ 处等于 $-K_{N}(u_0,v_0)$，必为零；$\lambda$ 任意 ⟹ $K_N$ 离对角线为零。阶 $\le2$：阶 $m\ge3$ 的主系数会产生 $\delta^{(m-1)}_\lambda$，无物可消，对一切 $\lambda$ 为零即主系数恒零。∎

**推论 C1**（可数值判定的必要条件）：强形式成立 ⟹ 存在函数 $\alpha,\beta,\gamma$ 使 $\psi_k:=E_{\mathsf V}(P_k(\mathsf G)h_0)=P_k(-iu\partial_u)\psi_0$（$P_k$ 为 $\mu_{\mathsf V}$ 的正交多项式；$\psi_0(u)=2^{1/4}u^{1/2}\sum_{n\in\Gamma_+\cap\mathbb Z}e^{-\pi n^2u^2}$）满足 $\alpha\psi_k''+\beta\psi_k'+\gamma\psi_k=k\,\psi_k$，$k=0,1,2,3,\dots$。**测试**：用 $k=0,1,2$ 在每个 $u$ 逐点解出 $(\alpha,\beta,\gamma)$，代入 $k=3$ 看残差。控制组 $\mathsf V=\{\infty\}$（$N_\infty=\tfrac{H}{8\pi}-\tfrac14$ 是微分算子）残差必为零。

### 4.3 定理 E（$N_{\mathsf V}$ 不是模变量的微分算子）`THM-CA`

**陈述**：对 $\mathsf V_f=\{2\}$ 与 $\{2,3\}$，不存在带函数系数的二阶微分算子 $L$ 使 $L\psi_k=k\psi_k$（$k\le3$）。

**证据**（`route-a/legacy/attempts/semilocal/moments-and-integrality.out.txt` (F)，mpmath 30 位；$u\in\{0.5,0.7,0.9,1.1,1.4,1.8\}$）：

| $\mathsf V_f$ | $c_2$ | $c_4$ | $\alpha(u)$ | $\psi_3$ 归一化残差（最坏） |
|---|---|---|---|---|
| $\emptyset$（控制） | $1/2$ | $7/4$ | $\equiv-0.039788736=-\tfrac1{8\pi}$ | $1.8\times10^{-30}$ |
| $\{2\}$ | $0.15750454$ | $0.20234132$ | $+0.032\to-0.040$，**随 $u$ 变、变号** | $\mathbf{0.50}$（$u=0.7$） |
| $\{2,3\}$ | $0.07853781$ | $0.04649718$ | $+0.048\to-0.041$ | $\mathbf{1.66}$（$u=0.5$） |

控制组给出 $\alpha\equiv-\tfrac1{8\pi}$——恰是 $N_\infty=\tfrac1{8\pi}(-\partial^2+\ldots)$ 的二阶系数，残差在机器精度；两个半局部情形残差是 $O(1)$。残差在 $u\ge1.4$ 处变小（$0.01$、$0.002$）是因为大 $u$ 处 $\vartheta$-和被 $n=1$ 项主导、局部上「像阿基米德」——这本身说明非局部性来自 $n\ge2$ 的项，即来自素数。**这是有限计算（有限 $\vartheta$-和、$3\times3$ 线性方程、$O(1)$ 残差），原则上可区间算术证书化。**

**结构性佐证（定理 D 的矩检验）**：若 $N_\xi$ 是二阶微分算子，则 $f(n)=2(a_{n-1}^2-a_n^2)$ 仿射（定理 D），即 $a_n^2=(n+1)(n+2c)$（重标度后），谱测度属 Meixner–Pollaczek 族 $|\Gamma(c+i\kappa s/2)|^2ds$，其归一化矩满足尺度无关关系 $c_4/c_2^2=3+1/c$、$c_6/c_2^3=4/c^2+15/c+15$。控制组：$c=\tfrac14$、$c_6/c_2^3=139=139$ ✓（$c_6=139/8$ 与 CCMq24 §2 一致）。$\{2\}$：拟合 $c=0.194$，$c_6/c_2^3=378.5$ vs 预测 $198.7$ ✗；$\{2,3\}$：$693.4$ vs $165.5$ ✗。**两条独立的判据（逐点残差、矩不变量）给出同一结论。**

### 4.4 定理 D（局部性刚性）`CONJ`（骨架完整，两步标准步骤未写）

**陈述**：设 $(\mathsf G,\xi)$ 是 $L^2(\mathbb R_+^\times,d^*u)$ 上以 $\mathsf G=-iu\partial_u$ 为算子的偶循环对，$N_\xi$ 其数算子。若 $N_\xi$ 在 $\mathrm{span}\{\psi_k\}$ 上是带光滑系数的二阶微分算子，则 $f(n)=2(a_{n-1}^2-a_n^2)$ 仿射，谱测度属 Meixner–Pollaczek 族 $\{|\Gamma(c+i\kappa s/2)|^2ds\}_{c>0,\kappa>0}$；$c=\tfrac14,\kappa=1$ 是阿基米德对。**特别地，对 $\mathsf V_f\ne\emptyset$ 的 $\mu_{\mathsf V}$，$N_{\mathsf V}$ 不是二阶微分算子。**

**骨架**：`CCM24` 引理 5.1(iii)（档案行 7031）对任何 Jacobi 矩阵给出 $[A,[A,N]]=f(N)$。令 $L=N_\xi$，$Q:=[\mathsf G,[\mathsf G,L]]$——$L$ 二阶、$\mathsf G$ 一阶，故 $Q$ 是阶 $\le2$ 的微分算子（$[u\partial,\alpha\partial^2]=(u\alpha'-2\alpha)\partial^2+\ldots$），且 $Q\psi_k=f(k)\psi_k$。(i) 若 $Q$ 与 $L$ 主符号成比例（比例常数 $c_0$），则 $Q-c_0L$ 是阶 $\le1$ 的算子、以 $\psi_k$ 为本征函数、本征值 $f(k)-c_0k$；一阶算子 $\beta\partial+\gamma$ 的本征函数是 $\exp\int(\mu-\gamma)/\beta$，无零点，而 $\psi_k$（$k\ge1$）有零点（Sturm）⟹ $\beta\equiv0$ ⟹ $Q-c_0L$ 是乘法算子 ⟹ 常数 ⟹ $f$ 仿射。(ii) 主符号不成比例：对 $\psi_k$ 的高频渐近（WKB，$\psi_k''\approx-\omega_k^2\psi_k$，$\omega_k^2\approx k/(-\alpha)$）给出 $f(k)/k\to\alpha_Q(u)/\alpha(u)$ 对振荡区域内每个 $u$ 成立，故比值为常数——归到 (i)。**未写的两步**：Peetre 型「局部 ⟹ 微分算子」（这是 R）、(ii) 的 WKB 一致性。仿射 $f$ ⟹ MP 族：$a_n^2-a_{n-1}^2=\alpha n+\beta$ 解出 $a_n^2=(n+1)(\tfrac\alpha2n+\beta)$，即 Meixner–Pollaczek 递推（对称情形），测度 $|\Gamma(c+i\kappa s/2)|^2$；$c=\tfrac14$、$\kappa=1$ 即 `CCM24-T5.2`。

### 4.5 推论 E1（CCM24 候选不满足强 Sonin 约束）`THM-COND`（前提 R）

由定理 E 与引理 C 的逆否：对 $\mathsf V_f=\{2\}$、$\{2,3\}$，存在 $\lambda>0$ 使 $[W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]\ne0$。**更强的读法（在定理 D 下）**：形如 $-\mathsf G^2+\lambda^2N_\xi$ 的算子对一切 $\lambda$ 与截断交换，当且仅当 $\xi$ 属 Meixner–Pollaczek 族——那里没有任何 Euler 因子。**即：只要保留 `CM22-COMMUTE` 的机制（M3），「$-\mathsf G^2+\lambda^2N$」这个 ansatz 就装不进任何有限素数。** 半局部信息若要进来，只能经 (α) 弱形式（负谱 $=$ Sonin 差有限维，不要求交换）或 (β) 不同形状的 ansatz（例如 B2 的 $\mathrm{SL}_2(\mathbb A_{\mathsf V})$ Weil 表示，让 $p$-adic Weil 表示而非 $N$ 承载局部因子）。

### 4.6 与已有记录的关系

- `S-SONIN-NOT-EQUIVARIANT`：Sonin 空间不含 $\mathsf G$-不变子空间——阿基米德情形里 $-\mathsf G^2$ 的非交换性由 $\lambda^2N_\infty$ 精确抵消（散度形）。本文说明这一抵消是 MP 族的专利。
- `S-HERMITE-DEFICIENCY`：`CCM24-ALG` 不定义自伴算子（亏指数 $(4,4)$）。半局部 Jacobi 矩阵 $J^{\mathsf V,\pm}$（Prop 2.4 的 (12)(13)）渐近同型，亏指数问题照样存在，且**没有**半局部版的 CM22 边界条件——B1.4(iii)。
- `CCM24-GAP-ANS`：其 `concl` 应加一句：缺的不是系数，是候选。

---

## 5. 拆分（写回 `04-PROBLEMS.md` B1′ 卡片）

| 子目标 | 一句话 | 类型 | 状态（本文后） |
|---|---|---|---|
| **B1.0** | 一般 $\mathsf V$ 的矩公式与归一化（命题 B）；登记 `theorem_forty`–`theorem_forty_two` | 定义层 | ✅ 本文完成（`A-MOMENTS-LATTICE` `THM`） |
| **B1.1** | (a) 的结构：乘积部分 ＋ Diophantine 部分；无 $q$-展开 | 判否 (a) 的预期 | ✅ 本文完成（推论 B1、B2；`A-NO-Q-EXPANSION` `THM`） |
| **B1.2** | (b) 的重述与 `theorem_eleven` 重判：整性载体 $c_{n,I}$ 是阿基米德的 | 重述 ＋ 一次文献核（H4） | 重述完成（`A-INTEGRALITY-ARCHIMEDEAN` `THM-COND`）；H4＝`theorem_forty` 待核 |
| **B1.3** | (c)：闭合缺陷 $\delta^{\mathsf V}_n$ 的结构；Lambert／Catalan 不是闭合条件 | 判定，先试判否 | 未跑，路线已定（§3.5）；定理 D 已把它与 B1.4 绑成同一件事 |
| **B1.4** | Sonin 约束：(i) 强形式（交换）——**已判否**（定理 E、推论 E1）；(ii) 弱形式（负谱 $=$ Sonin 差有限维）；(iii) $J^{\mathsf V,\pm}$ 的亏指数与延拓 | **验收测试，B1 的实质** | (i) 完成；(ii)(iii) 未开 |
| **B1.5** | $L^{\mathsf V}_\ell$ 的 Diophantine 结构与 B3 的接口（Riesz 投影非乘性 $=$ 半局部 Toeplitz 条件） | 探索，后置 | 未开 |

---

## 6. 本文未做、且不得由本文推出的事

- 没有触碰正性、$\mu_\lambda\to0$、$k_\lambda\approx\xi_\lambda$（`ANTI-DIRECT-RHHARD`）。
- 没有对 B2（adelic Weil 表示）做任何断言；§4.5(β) 只是把它列为出路。
- 定理 D 是 `CONJ`：推论 E1 的「更强读法」依赖它，不得当定理引用。推论 E1 本身只依赖定理 E（`THM-CA`）与引理 C（前提 R）。
- `SPEC-TWO`：§3.3 末句是簿记，不得引用为论证。
- 弱形式 (ii) 未判：本文**不**主张 CCM24 候选的负谱与 Sonin 空间无关。
