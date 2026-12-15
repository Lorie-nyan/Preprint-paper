---
rev: 10
route: A
area: object
records: [A-LEVY-DIRICHLET, A-PF-WEAK-VARIANT, A-PLASTIC-WINDOW]
supersedes: []
outcome: ADVANCE
summary: 结构定理：$QW_\lambda=\mathcal A_\lambda-C_\lambda+\Pi$，$\mathcal A_\lambda$ 是被杀灭的对称 Lévy 生成元，阿基米德密度完全单调（`A-LEVY-DIRICHLET`）；A1(i) 经 Perron–Frobenius 归约（`A-PF-WEAK-VARIANT`，塑性数窗口 `A-PLASTIC-WINDOW`），A1(ii) 得精确割线归约。判否反射正性、TP$_2$／Karlin、Markov 重排与 CC20 的两条买断条件。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：从属Brown/完全Bernstein识别；无活跃原子时去极点两扇区逐k谱支配；纯跳跃/TP2路线与旧尝试、数值及撤回更正。新附录修正Σ非紧，不等于覆盖旧稿所有主张。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 阶段 1–2：Weil 二次型的 Lévy–Dirichlet 结构与无条件窗口

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-LEVY-DIRICHLET` `THM`
> - `A-PF-WEAK-VARIANT` `THM`
> - `A-PLASTIC-WINDOW` `THM`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `UNVER-LIT-CC21-ARCHIVE` `CLOSED`，由 `CC21-P2.1`、`CC21-L2.5`、`CC21-L2.6`、`CC21-L2.7` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §4.1 与 DEP 表的经典引用：「(i)(ii)$\Rightarrow$(iii) 是不可约 Dirichlet 型的标准事实」与「(iii)$\Rightarrow$(iv) 是 Perron–Frobenius」两处引用已由语料内的证明取代：`A-PF-FARIS-IN-CORPUS`（`route-a/legacy/attempts/object/perron-frobenius-in-corpus.md`），不再引用 Reed–Simon IV 与 Fukushima–Oshima–Takeda。
> - CLAIM 3：「在 CLAIM 6 的窗口内无条件成立」说过头。CLAIM 6 的窗口是 $\lambda\le\sqrt2$，本文件给出的 A1(i) 只到 $\lambda^{2}\le\rho$（推论 11.1）；$\rho<\lambda^{2}\le2$ 上还缺定理 5 的 $w_2>0$（§8 的「没有给出」与 §9 的 A1-P1）。定理 14 的逐项支配讲的是 $QW_0$ 的奇、偶两块，不涉及 $\mathsf M^{+}$ 谱底的单性。
> - §2 定理 1 之后的数值验收与 §7 表 A：「逐位相符（16 位）」只对 $t\le3$ 成立（两列之差 $\le3\times10^{-15}$）。$t=14.13$ 一行两列相差 $1.2\times10^{-7}$，是左列振荡积分的求积误差；右列（digamma）正确，40 位求积在表 A 的四个 $t$ 上都把恒等式复现到 $10^{-40}$。
> - §4.3 定理 6 的括号条件：方向写反了：$\beta_1\ge\min\mathrm{Sp}\,B'$（$B'=B+2\Sigma_\lambda$）时 A1(ii) **不成立**，不是「自动成立」。因为 $\mathsf M^-+C_\lambda\cong B'-2|p\rangle\langle p|\preceq B'$，故 $\min\mathrm{Sp}(\mathsf M^-+C_\lambda)\le\min\mathrm{Sp}\,B'\le\beta_1=\min\mathrm{Sp}(\mathsf M^++C_\lambda)$，即 $\epsilon_2\le\epsilon_1$。合起来：A1(ii) $\iff\beta_1<\min\mathrm{Sp}\,B'$ 且 $2\langle p,(B'-\beta_1)^{-1}p\rangle<1$。
> - §5.1 定理 7 的证明（第三步）：系数应为 $4$：取 $v>0$ 于 $(0,a)$，则 $\langle u,P\rangle=2\int_0^avP$、$\langle v,N\rangle=2\int_0^avN$，故 $\frac12\langle u,P\rangle^2+\frac12\langle v,N\rangle^2=2[(\int_0^avP)^2+(\int_0^avN)^2]=4[\langle v,p\rangle^2+\langle v,q\rangle^2]_{(0,a)}$，不是 $2[\cdots]$。与 $\mathcal E_\lambda(v)-\mathcal E_\lambda(u)=4\langle v,\mathcal M_\mu v\rangle_{(0,a)}$ 同除以 $4$，得到的正是定理 7 所写的不等式，结论不变。
> - §6.1 推论 11.1：「有界位势」应为「下有界位势」：$V_\lambda=k_\lambda-C_\lambda+8\sinh\frac a2\cosh\frac x2\ge-C_\lambda$，而 $k_\lambda(x)\ge W(a-x)$ 在 $x\to\pm a$ 时对数发散（$W(u)\sim\frac12\log\frac1u$，$W$ 见 `A-CLOSED-MOMENTS` (a)）。正性改进的论证只用到下有界。记录 `A-PLASTIC-WINDOW` 把杀灭并入跳跃型、位势取常数 $8\sinh a$，不受影响。
> - §6.2 命题 13 与其后的「机制」段；§8「判否了」的末条：命题 13 不成立。在表 E 的参数（$\lambda^{2}=5$，$N=24$；$\lambda^{2}=9$，$N=35$）上重算（附件 `route-a/legacy/attempts/object/levy-dirichlet--even-ground-recheck.py`，输出 `route-a/legacy/attempts/object/levy-dirichlet--even-ground-recheck.out.txt`；arb 扇区引擎 450 比特（约 135 位十进制），90 位十进制本征分解）：$\epsilon_1,\epsilon_2,e_2$ 与表 E 逐位一致，但偶基态在 41 点与 4001 点网格上都不变号，最小值在端点，$\xi_e(a)/\xi_e(0)=1.0\times10^{-8}$ 与 $1.0\times10^{-18}$；$N=8,12,20,40$ 亦然，与 `A-POS-MAP-NUM` 一致。同一矩阵在 $\lambda^{2}=9$ 以 20 位做本征分解，所得「基态」在 41 点网格上变号两次：分辨不出 $\epsilon_1$ 的计算就会造出这种节点。其后「机制」一段不是定理：久期根贴近 $e_2$ 推不出基态「本质上是 $\psi_2$」，因为 $\langle P,\psi_2\rangle$ 与 $e_2-\epsilon_1$ 同为指数小，$\psi_2$ 的系数是 $O(1)$（`A-REDUCED-RESPONSE-NUM`）；重算中 $\lvert\langle\xi_e,\psi_1\rangle\rvert=0.66,0.56$，$\lvert\langle\xi_e,\psi_2\rangle\rvert=0.60,0.60$（$\lambda^{2}=5,9$）。§8「窗口外的一切正性论证：偶基态变号」一条随之作废；窗口外的 (POS-b) 未证（`A-POS`）。
> - §7 表 B 下的一句：「$\lambda_1(\mathcal A^{\rm odd})=C_\lambda$ 到打印精度」只在 $\lambda^{2}=5$ 一行成立。两者之差是无极点奇块的谱底 $\mu_1^{-}=\min\mathrm{Sp}\,QW_0|_{\rm odd}$：$\lambda^{2}=2$ 时它不小（表中 $6.43734-6.35244=0.085$；arb 扇区引擎 $N=40,80$ 的 Ritz 值 $0.089$、$0.087$）；$\lambda^{2}=9,13$ 时表中末位之差 $2\times10^{-5}$、$1\times10^{-5}$ 是本文实空间引擎的离散误差（表 B 末列为 $10^{-4}$ 量级）：$\mu_1^{-}$ 的 Ritz 上界在 $N=40,80$ 只有 $2.4\times10^{-28}$、$1.3\times10^{-28}$（$\lambda^{2}=9$）与 $4.4\times10^{-44}$、$2.0\times10^{-48}$（$\lambda^{2}=13$）。
> - §5.3 定理 9 之后的一段：「Sturm 'k-th has k sign changes'? False」是脚本的输出行，被写进了数学模式（两个美元符号之间）；应读作普通文字：脚本对「第 $k$ 个本征函数恰有 $k$ 次变号」的检验返回 False。

**GOAL** `A1`（`CCM25-GAP1`）· **阶段** 计划的阶段 0–2


> ⚠️ **后续更正（历史记录）**：(a) 本文数值受引擎 bug 影响（`Wtail` 截断在 4000 项，而 $W$ 在 $s\to0$ 对数发散；闭式为 $W(u)=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})$），量级 $3\times10^{-5}$，不改变任何定性结论。(b) ⚠️ **塑性数窗口 $\lambda^{2}\le\rho$ 内没有任何素数幂在起作用**，故它是**纯阿基米德结论，不含算术**，不得引为素数项的证据。(c) 本文全部定理对 Beurling 广义素数系统逐字成立，而 A1(ii) 对该类**为假**——见 `route-a/legacy/attempts/finite/completeness-obstruction.md` §1 的完备性障碍。

> **归属**：A1 **第五次尝试**（共 6 轮）。本文件是历史记录。`history/corpus-audit_thirty/frozen/99-LOG-FROZEN.md` 中本 campaign 的五条条目以「第 k 轮」为主排序键——它们的日期早于上一条 2026-09-20，是因为本日志按**追加顺序**而非日期排序（与 C2′ 攻坚包并入时相同）。


**关于 M11／`CvS25-A4`**（按用户指示）：本文一切结论都是**对固定 $\lambda$ 的无穷维陈述**，证明不经过 $N$-截断。$N$-截断只出现在 §7 的数值中，且数值只用于证伪与标定。故 M11 不适用于本文的定理；若后续某步需要 $N\to\infty$，届时单独登记。

---

## CLAIM

设 $\lambda>1$，$a=\log\lambda$，$L=2a$，$I=[-a,a]$，$H=L^2(I,dx)$（加性变量 $x=\log u$）。

> **CLAIM 1（结构定理，拟证 `THM`）** $QW_\lambda$ 在 $H$ 上有分解
> $QW_\lambda=\mathcal A_\lambda-C_\lambda+\tfrac12|P\rangle\langle P|-\tfrac12|N\rangle\langle N|,$
> 其中 $\mathcal A_\lambda\succeq0$ 是一个**对称 Lévy 过程在 $I$ 外被杀死**的生成元，其 Lévy 测度、Lévy 指数与常数 $C_\lambda$ 全部显式；$P=2\cosh\frac x2$、$N=2\sinh\frac x2$。

> **CLAIM 2（弱化变体，按用户指示当定理，但本文给出完整证明）** $\mathcal A_\lambda$ 的跳跃核处处严格为正 ⟹ $e^{-tQW_0}$ 正性改进 ⟹ $QW_0=QW_\lambda-\Pi$ 的基态单、严格为正、偶。对**一切** $\lambda>1$。

> **CLAIM 3（A1(i)，拟证 `THM`）** $\min\mathrm{Sp}\,\mathsf M^+$ 的单性归约为一条**非退化**条件，不是谱隙估计；在 CLAIM 6 的窗口内无条件成立。

> **CLAIM 4（三条结构性障碍，拟证 `THM`）** (a) Markov／重排路线**恰好**给出已判否的 $\langle v^-,\mathcal Hv^-\rangle<0$；(b) 关于 $x\mapsto-x$ 的**反射正性恰好就是** $\mathcal H\preceq0$，对**一切** $\lambda>1$ 失效；(c) $\mathcal A_\lambda$ 是纯跳跃生成元 ⟹ 半群非 TP$_2$ ⟹ Karlin 振荡路线**结构性**不可用。

> **CLAIM 5（阶段 2 的第一级，拟证 `THM`）** 当 $\lambda^2\le\rho$（$\rho=1.3247179572\ldots$ 为**塑性数**，$z^3=z+1$ 的实根）时，**完整的** $QW_\lambda$ 本身正性改进，**A1 无条件成立**；$\rho$ 对该论证是**锐**的。

> **CLAIM 6（阶段 2 的第二级，拟证 `THM`）** 当 $\lambda\le\sqrt2$ 时（无素数原子），奇块在 $L^2(0,a)$ 上是偶块加一个**显式半正定** Hankel 算子，故 $\lambda_k(QW_0|_{\rm odd})\ge\lambda_k(QW_0|_{\rm even})$ **逐项**成立。越过 $\sqrt2$ 后该 Hankel 算子不定。

> **CLAIM 7（判否，拟证）** 两条"买断"型充分条件（$\lambda_2(QW_0^{\rm ev})<\min\mathsf M^-$；$\langle p,\Sigma^{-1}p\rangle<1$）**均失效**；完整 $QW_\lambda$ 的偶基态**变号**，故窗口之外没有任何正性论证可用。

---

## HYP

- **(H1)** `CC21-P2.1` `THM`（$=$ `CCM25` 式 (3.19)）的公式与 (Z2)–(Z7) 的定义按 `history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` 所记为准。⚠️ 文献输入，登记 `theorem_fifty_two`；本文的 §7 数值经**两套独立引擎**（mpmath 频带引擎与本文新建的实空间 Dirichlet 引擎）互校，最好 $1.3\times10^{-4}$ 相对精度。
- **(H2)** 引理 0（阿基米德项的加性形式，`route-a/legacy/attempts/object/toeplitz-hankel-shape.md` §1）：
  $-W_{\mathbb R}[G]=-(\log4\pi+\gamma)G(0)-\int_{\mathbb R}\frac{e^{|\tau|/2}G(\tau)-G(0)}{2|\sinh\tau|}\,d\tau .$
  初等换元，档案内已验收（两条独立路径差 $4.9\times10^{-15}$）。
- **(H3)** 全部陈述对固定 $\lambda$、在 $H$ 上；不假设 RH，不使用 $\epsilon_\lambda$ 的符号。

## DEP

| 记录 | 状态 | 用途 | 非 `THM`？ |
| --- | --- | --- | --- |
| `CC21-P2.1` | `THM` | $QW_\lambda$ 的显式表达式 | — |
| `CCM25-T3.6` | `THM` | $A_\lambda$ 谱离散、预解紧 ⟹ 基态存在 | — |
| `A-QW-IS-TOEPLITZ` | `THM` | 符号 $\kappa$ 与宇称分块 $\mathcal T\pm\mathcal H$ | — |
| `A-HANKEL-POLE-VS-TRIVIAL` | `THM` | $\mathcal H$ 的三项分解（本文 §5 重新推导并给出概念名） | — |
| `A-PARITY-SANDWICH` | `THM` | 夹逼及其失效（本文 §5 给出第二个独立理由） | — |
| `CC21-L2.7` ＋ `CC21-ERRATUM-2.29` | `THM` | 边界项秩一（本文以闭式 $\mu_u,\mu_v$ 独立重得） | — |
| `B-SEMILOCAL-THRESHOLD` | `THM` | $\lambda=\sqrt2$ 是素数原子够不着的最大区间 | — |
| `A-EPS2-IS-ODD-GROUND` · `A-TRUNCATION-NOT-CONVERGED` | **`NUM`** | 只作对表与标定，不作论据 | ⚠️ `NUM` |
| `ANTI-REPROVE-PW` · `ANTI-DIRECT-RHHARD` · `CvS25-A4` | **`WARN`** | 遵守；见下 §0.5 检验与本文抬头的 M11 说明 | ⚠️ 遵守 |
| Reed–Simon IV 定理 XIII.44（Perron–Frobenius）· Fukushima–Oshima–Takeda（不可约 Dirichlet 型）· Müntz–Szász · Schoenberg／Lévy–Khintchine · Karlin（全正与连续路径） | 经典 | §4、§5、§6 | 经典，未在本语料复证 |

**`00-CORE` §0.6 两条检验**

1. **独立性**：CLAIM 1–7 只涉及由 $\Lambda(n)$（$n\le\lambda^2$）与 $\Gamma$-因子构造的对象；把 $\zeta$ 换成任何有 Euler 积与函数方程的 Dirichlet 级数，陈述与证明**逐字不变**。**通过。**
2. **等价性**：本文**处处不使用也不推出 $\epsilon_\lambda$ 的符号**。$n_-(QW_\lambda)=0$ 就是 Weil 正性＝RH；本文只问**扇区归属**与**谱的相对位置**。§8 对每一条定理逐条跑了「证明过多」检验。**通过。**

---

## 1. 记号

$p(x)=e^{x/2}$，$q(x)=e^{-x/2}$，$P=p+q=2\cosh\frac x2$（偶），$N=p-q=2\sinh\frac x2$（奇）。
$G_v(\tau)=\int_{\mathbb R}v(x)v(x+\tau)dx$（$v$ 在 $I$ 外延拓为 $0$），
$\mathcal D_v(\tau):=\tfrac12\int_{\mathbb R}\bigl(v(x)-v(x+\tau)\bigr)^2dx=\|v\|^2-G_v(\tau)\ \ge 0 .$
$c_n:=\Lambda(n)/\sqrt n$；$\Lambda$ 为 von Mangoldt 函数。$\mathsf M^\pm$ 为 $QW_\lambda$ 的偶／奇宇称块，$\epsilon_1=\min\mathrm{Sp}\,\mathsf M^+$，$\epsilon_2=\min\mathrm{Sp}\,\mathsf M^-$（在 A1(ii) 成立的范围内 $\epsilon_1<\epsilon_2$ 即 $QW_\lambda$ 的前两个特征值）。

---

## 2. 定理 1：Lévy–Khintchine／Dirichlet 型结构

> **定理 1** `THM`（初等；输入只有 (H1)(H2)）。令
> $w(\tau):=\frac{e^{|\tau|/2}}{2|\sinh\tau|},\qquad \mu_\lambda(d\tau):=w(\tau)\,d\tau+\sum_{1<n\le\lambda^2}c_n\bigl(\delta_{\log n}+\delta_{-\log n}\bigr),$
> $C_\lambda:=-\psi(\tfrac14)+\log\pi+2\!\!\sum_{1<n\le\lambda^2}\!\!c_n \;=\;\log 8\pi+\gamma+\tfrac\pi2+2\!\!\sum_{1<n\le\lambda^2}\!\!c_n .$
> 则对一切实 $v\in H$：
> $\boxed{\ QW_\lambda(v,v)=\mathcal E_\lambda(v,v)-C_\lambda\|v\|^2+\tfrac12\langle v,P\rangle^2-\tfrac12\langle v,N\rangle^2\ }$
> $\mathcal E_\lambda(v,v)=\int_{\mathbb R}\mathcal D_v(\tau)\,\mu_\lambda(d\tau)=\frac12\iint_{\mathbb R^2}\bigl(v(x)-v(y)\bigr)^2\mu_\lambda(x-y)\,dx\,dy\ \ge 0 .$
> 此外 $\mu_\lambda$ 是 $\mathbb R$ 上的对称 **Lévy 测度**（$\int\min(1,\tau^2)\mu_\lambda(d\tau)<\infty$），其 Lévy 指数为
> $\Psi_\lambda(t)=\int_{\mathbb R}\bigl(1-\cos t\tau\bigr)\mu_\lambda(d\tau) =\underbrace{\mathrm{Re}\,\psi\bigl(\tfrac14+\tfrac{it}2\bigr)-\psi\bigl(\tfrac14\bigr)}_{=\,2[\theta'(t)-\theta'(0)]} +2\!\!\sum_{1<n\le\lambda^2}\!\!c_n\bigl(1-\cos(t\log n)\bigr),$
> 且 $\mathcal E_\lambda$ 正是乘子算子 $\Psi_\lambda(D)$（$D=-i\frac{d}{dx}$）压缩到支在 $I$ 的函数上所得的**杀死型 Dirichlet 形式**。

**证明.** 三步。

**(i) 阿基米德项。** 由 (H2)，把 $e^{|\tau|/2}G(\tau)-G(0)=(e^{|\tau|/2}-1)G(0)-e^{|\tau|/2}\mathcal D_v(\tau)$ 代入，得
$-W_{\mathbb R}[G_v]=\int_{\mathbb R}w(\tau)\mathcal D_v(\tau)\,d\tau-c_0\|v\|^2,\qquad c_0=\log4\pi+\gamma+\int_{\mathbb R}\frac{e^{|\tau|/2}-1}{2|\sinh\tau|}d\tau .$
后一积分收敛（$\tau\to0$ 时被积函数 $\to\frac14$；$|\tau|\to\infty$ 时 $\sim e^{-|\tau|/2}$），且由几何级数
$\frac{e^{\sigma/2}}{2\sinh\sigma}=\frac{e^{-\sigma/2}}{1-e^{-2\sigma}}=\sum_{k\ge0}e^{-s_k\sigma},\qquad s_k:=2k+\tfrac12,\tag{2.1}$
以及 $\frac1{2\sinh\sigma}=\sum_{k\ge0}e^{-(2k+1)\sigma}$，得
$\int_{\mathbb R}\frac{e^{|\tau|/2}-1}{2|\sinh\tau|}d\tau=2\sum_{k\ge0}\Bigl[\frac1{s_k}-\frac1{2k+1}\Bigr]=\psi(\tfrac12)-\psi(\tfrac14)=\log2+\tfrac\pi2 .$
故 $c_0=\log8\pi+\gamma+\frac\pi2=-\psi(\frac14)+\log\pi$（两式相等：$\psi(\frac14)=-\gamma-3\log2-\frac\pi2$）。

**(ii) 素数项。** $-\sum_n\Lambda(n)\langle v|V(n)v\rangle=-2\sum_nc_nG_v(\log n)=2\sum_nc_n\mathcal D_v(\log n)-2\bigl(\sum_nc_n\bigr)\|v\|^2$，因 $\mathcal D_v$ 偶，$2\mathcal D_v(\log n)=\mathcal D_v(\log n)+\mathcal D_v(-\log n)$。

**(iii) 极点项。** $\widehat F(\tfrac i2)+\widehat F(-\tfrac i2)=\int G_v(\tau)(e^{\tau/2}+e^{-\tau/2})d\tau=2\langle v,p\rangle\langle v,q\rangle=\tfrac12\langle v,P\rangle^2-\tfrac12\langle v,N\rangle^2$。

合并 (i)(ii)(iii) 即得框内等式，$C_\lambda=c_0+2\sum_nc_n$。

**Lévy 性与指数。** $w(\tau)\sim\frac1{2|\tau|}$（$\tau\to0$）故 $\int_{|\tau|<1}\tau^2w<\infty$；$w(\tau)\sim e^{-|\tau|/2}$（$|\tau|\to\infty$）故 $\int_{|\tau|>1}\mu_\lambda<\infty$。由 (2.1) 与 $\int_0^\infty(1-\cos t\tau)e^{-s\tau}d\tau=\frac{t^2}{s(s^2+t^2)}=\frac1s-\frac{s}{s^2+t^2}$，
$\int_{\mathbb R}(1-\cos t\tau)w(\tau)d\tau=2\sum_{k\ge0}\Bigl[\frac1{s_k}-\frac{s_k}{s_k^2+t^2}\Bigr] =\sum_{k\ge0}\Bigl[\frac1{k+\frac14}-\frac{k+\frac14}{(k+\frac14)^2+\frac{t^2}4}\Bigr] =\mathrm{Re}\,\psi\bigl(\tfrac14+\tfrac{it}2\bigr)-\psi\bigl(\tfrac14\bigr),$
最后一步用 $\psi(z)=-\gamma+\sum_{k\ge0}\bigl(\frac1{k+1}-\frac1{k+z}\bigr)$ 取实部。素数部分显然。$\square$

**数值验收**（§7 表 A）：上式在 $t=0.5,1,3,7,14.13$ 上逐位相符（16 位）；$c_0=5.3721834192257$ 由两个独立表达式给出同一值。

> ★ **读法**。$\Psi_\lambda$ 是 Schoenberg 意义下的**连续负定函数**，$\Psi_\lambda(0)=0$，$\Psi_\lambda(t)\sim\log|t|$。而乘子 $m(t)=\Psi_\lambda(t)-C_\lambda$ 在 $t=0$ 处取 $-C_\lambda<0$，在 $|t|$ 大处为正：**Weil 正性的所需符号控制就是"支在长度 $2a$ 的区间上的函数不能把质量放进 $m<0$ 的那条频带"**——这是一个不确定性／Landau–Widom 型陈述。本文不碰它（它就是 RH）。

**推论 1.1（概率识别）** `THM`。$w$ 在 $(0,\infty)$ 上**完全单调**（由 (2.1) 是指数的正叠加），故由 Bernstein–Bochner，$\Psi_\lambda$ 的阿基米德部分是**从属于 Brown 运动**的对称 Lévy 过程的指数：$\Psi_{\rm arch}(t)=\phi(t^2)$，$\phi(\xi)=2\sum_{k\ge0}\frac{\xi}{s_k(s_k^2+\xi)}$ 是完全 Bernstein 函数。⟹ **$\mathcal A_\lambda$ ＝（从属 Brown 运动）＋（跳幅为 $\pm\log n$、强度 $c_n$ 的复合 Poisson），在 $I$ 外杀死。** 素数就是这个过程的**可数个离散跳跃方向**。

**推论 1.2（不含常数的 A1(ii)）** `THM`。$C_\lambda$ 对两个扇区同量平移，故
$\boxed{\ \text{A1(ii)}\iff \min_{v\,\rm even}\frac{\mathcal E_\lambda(v)+\frac12\langle v,P\rangle^2}{\|v\|^2} \;<\;\min_{v\,\rm odd}\frac{\mathcal E_\lambda(v)-\frac12\langle v,N\rangle^2}{\|v\|^2}\ }$
**右端与左端都不含 $C_\lambda$、不含 $\zeta$ 的零点、不含任何符号未知的量**：$\mathcal E_\lambda\ge0$ 显式，$P,N$ 显式。这是本文给出的 A1(ii) 的"干净形状"。

---

## 3. 定理 2：宇称约化与那个半正定 Hankel 算子

对 $v$ 偶（奇），记 $u=v|_{(0,a)}$，则 $\|v\|^2=2\|u\|^2$。把 $\mathbb R^2$ 按符号分成四块并用 $\mu_\lambda$ 偶、$v(-x)=\pm v(x)$：

> **定理 2** `THM`（初等）。在 $L^2((0,a))$ 上定义
> $\mathcal Q(u,u):=\iint_{(0,\infty)^2}\bigl(u(x)-u(y)\bigr)^2\bigl[\mu_\lambda(x-y)+\mu_\lambda(x+y)\bigr]dxdy\quad(u\ \text{在}\ (a,\infty)\ \text{上取}\ 0),$
> $(\mathcal M_\mu u)(x):=\int_0^a\mu_\lambda(x+y)\,u(y)\,dy\qquad(\text{核 }\mu_\lambda(x+y)\text{ 的 Hankel 算子}).$
> 则
> $\mathcal E_\lambda(v)=\mathcal Q(u,u)\ \ (v\ \text{偶}),\qquad \mathcal E_\lambda(v)=\mathcal Q(u,u)+4\langle u,\mathcal M_\mu u\rangle\ \ (v\ \text{奇}).$
> 等价地，记 $A:=\tfrac12\,\mathcal Q$ 所表示的算子，则在 $L^2((0,a))$ 上
> $\boxed{\ \mathsf M^+\cong A+|P\rangle\langle P|-C_\lambda,\qquad \mathsf M^-\cong A+2\mathcal M_\mu-|N\rangle\langle N|-C_\lambda\ }$

*证.* 四块拆分：$(x,y)$ 同号的两块合起来给 $\iint_{(0,\infty)^2}(u_x-u_y)^2\mu_\lambda(x-y)$；异号的两块经 $y\mapsto-y$ 给 $\iint_{(0,\infty)^2}(u_x\mp u_y)^2\mu_\lambda(x+y)$（偶取 $-$、奇取 $+$）。用 $(u_x+u_y)^2=(u_x-u_y)^2+4u_xu_y$ 即得。极点项：$v$ 偶时 $\langle v,N\rangle=0$、$\langle v,P\rangle=2\langle u,P\rangle$；$v$ 奇时反之。除以 $\|v\|^2=2\|u\|^2$。$\square$

> **定理 3（半正定性）** `THM`。设 $e_k(x):=e^{-s_kx}$（$s_k=2k+\frac12$）。则在 $L^2((0,a))$ 上
> $\mathcal M_w=\sum_{k\ge0}|e_k\rangle\langle e_k|\ \succeq0,\qquad \mathcal M_w=|q\rangle\langle q|+\Sigma,\ \ \Sigma:=\sum_{k\ge1}|e_k\rangle\langle e_k|\succ0 .$
> $\Sigma$ 严格正（单射）：由 Müntz–Szász，$\sum_{k\ge1}s_k^{-1}=\infty$ ⟹ $\{e_k\}_{k\ge1}$ 在 $L^2((0,a))$ 中张成稠密子空间。
> **而含素数原子的 $\mathcal M_\mu=\mathcal M_w+\mathcal M_{\rm at}$ 中，$\mathcal M_{\rm at}$ 的核是 $\sum_nc_n\delta(x+y-\log n)$，即部分反射，其非零谱为 $\pm c_n$，故不定。**

*证.* $\mathcal M_w$ 的核是 $w(x+y)=\sum_ke^{-s_k(x+y)}=\sum_ke_k(x)e_k(y)$（$x+y>0$，用 (2.1)）。$e_0=q$。$\square$

> ⭐ **这解释了 `A-HANKEL-POLE-VS-TRIVIAL` 的三项分解的来源**：指数 $s_k=2k+\frac12$ 是 $\Gamma(\frac s2)$ 在 $s=0,-2,-4,\dots$ 的极点列经 $\Delta^{1/2}$ 转运，$k=0$ 项恰是 $\zeta_{\mathbb Q}$ 在 $s=0$ 的极点（它与边界项的 $q$ 相消），$k\ge1$ 是平凡零点。**在本文的框架里这三项不是"分解的选择"，而是 Lévy 测度 $\mu_\lambda$ 的 Hankel 化的完全单调展开——唯一的。**

---

## 4. 阶段 1 的三条定理

### 4.1 弱化变体（CLAIM 2）

> **定理 4** `THM`。对一切 $\lambda>1$：$QW_0:=QW_\lambda-\Pi=\mathcal A_\lambda-C_\lambda$，其中 $\mathcal E_\lambda$ 是跳跃核 $\mu_\lambda>0$ **处处严格正**的杀死型 Dirichlet 形式。故
> (i) $\mathcal E_\lambda$ 具 Markov 性（$|\,|v(x)|-|v(y)|\,|\le|v(x)-v(y)|$）；
> (ii) 不可约（跳跃核在 $I\times I$ 上处处 $>0$，无非平凡不变集）；
> (iii) ⟹ $e^{-t\mathcal A_\lambda}$（因而 $e^{-tQW_0}=e^{tC_\lambda}e^{-t\mathcal A_\lambda}$）**正性改进**；
> (iv) ⟹ $\min\mathrm{Sp}\,QW_0$ 是**单**特征值，本征向量可取**严格为正**；又 $QW_0$ 与反射对易 ⟹ 该本征向量**偶**；
> (v) ⟹ $\min\mathrm{Sp}\,QW_0|_{\rm odd}>\min\mathrm{Sp}\,QW_0|_{\rm even}$ **严格**。

（(iii)⟹(iv) 是 Perron–Frobenius，Reed–Simon IV 定理 XIII.44；(i)(ii)⟹(iii) 是不可约 Dirichlet 型的标准事实，Fukushima–Oshima–Takeda。）

**裕量的定量形状**（§7 表 B，`NUM`）：$\min QW_0|_{\rm even}=\lambda_1(\mathcal A^{\rm ev})-C_\lambda$ 是 $O(\lambda)$ 的**负**数，而 $\min QW_0|_{\rm odd}=\lambda_1(\mathcal A^{\rm odd})-C_\lambda$ 为**正**且指数小。即弱化变体以 $O(\lambda)$ 的巨大裕量成立。⚠️ 后者的指数小说明 $\lambda_1(\mathcal A^{\rm odd}_\lambda)=C_\lambda$ 精确到 $10^{-28}$（$\lambda^2=9$）——**这不是新的谜，它就是 `CC21-NUM-SMALLEIG` 的指数小现象换了个说法。**

### 4.2 A1(i)（CLAIM 3）

$\mathsf M^+=\mathcal B^++\mu_u|\hat u\rangle\langle\hat u|$ 是**正**秩一扰动，$\mu_u=\frac12\|P\|^2=(\lambda-\lambda^{-1})+2\log\lambda>0$，$\hat u=P/\|P\|>0$ 逐点。记 $\mathcal B^+=QW_0|_{\rm even}$ 的谱数据 $e_1<e_2\le e_3\le\cdots$，$w_j=|\langle\hat u,\psi_j\rangle|^2$。

> **定理 5** `THM`。由定理 4(iv)，$e_1$ 单且 $\psi_1>0$，故 $w_1=|\langle\hat u,\psi_1\rangle|^2>0$。于是：
> (i) $e_1$ 不是 $\mathsf M^+$ 的特征值，$\min\mathrm{Sp}\,\mathsf M^+>e_1$；
> (ii) $\min\mathrm{Sp}\,\mathsf M^+$ 落在 $(e_1,e_2]$ 内，且**只要 $\min\mathrm{Sp}\,\mathsf M^+<e_2$，它就是久期方程 $1=\mu_u\sum_j\frac{w_j}{E-e_j}$ 在 $(e_1,e_2)$ 上的唯一根，因而是单的**；
> (iii) **充分条件**：$w_2>0$（即 $\langle P,\psi\rangle\ne0$ 对 $e_2$ 的某个本征向量）$\Longrightarrow$ 久期函数在 $E\to e_2^-$ 时 $\to-\infty$，根必在 $(e_1,e_2)$ 内，而一切"被消去"的本征值 $\ge e_2$ ⟹ **A1(i) 成立**。

> ⭐ **这把 A1(i) 从一个谱隙估计变成了一条非退化陈述。** 与卡片"(i)(ii) 是两条并列的独立陈述"的定位不同，也强于 `A-EPS2-IS-ODD-GROUND`（那只是实测范围内 (i) 富余的 `NUM` 读数）。**剩下的唯一缺口是 $w_2>0$。** 登记见 §9。

### 4.3 A1(ii) 的精确归约（CLAIM 5 的前置）

> **定理 6** `THM`。设 $B:=A+|P\rangle\langle P|$（$\cong\mathsf M^++C_\lambda$），$\beta_1:=\min\mathrm{Sp}\,B$。由定理 2，$\mathsf M^-+C_\lambda=B+2\mathcal M_\mu-|P\rangle\langle P|-|N\rangle\langle N|=B+2\Sigma_\lambda-2|p\rangle\langle p|$，其中 $\Sigma_\lambda:=\Sigma+\mathcal M_{\rm at}$。于是
> $\boxed{\ \text{A1(ii)}\iff 2\bigl\langle p,\ (B+2\Sigma_\lambda-\beta_1)^{-1}\,p\bigr\rangle<1\ }$
> （当 $\beta_1<\min\mathrm{Sp}(B+2\Sigma_\lambda)$ 时；否则 A1(ii) 自动成立）。

*证.* 用 $|P\rangle\langle P|+|N\rangle\langle N|=2|p\rangle\langle p|+2|q\rangle\langle q|$ 与 $\mathcal M_w=|q\rangle\langle q|+\Sigma$：
$2\mathcal M_\mu-|N\rangle\langle N|-|P\rangle\langle P|=2|q\rangle\langle q|+2\Sigma_\lambda-2|p\rangle\langle p|-2|q\rangle\langle q|=2\Sigma_\lambda-2|p\rangle\langle p|$。
再用负秩一扰动的久期方程：$\min(B'-2|p\rangle\langle p|)>\beta_1\iff2\langle p,(B'-\beta_1)^{-1}p\rangle<1$，$B'=B+2\Sigma_\lambda$。$\square$

> ★ **读法**：**极点被完全消去了。** A1(ii) 现在是"**平凡零点（$\Sigma$）＋素数（$\mathcal M_{\rm at}$）能否在 $B$ 的谱底处打赢极点 $s=1$（$|p\rangle\langle p|$）**"这一条标量不等式。这与 `A-HANKEL-POLE-VS-TRIVIAL` 的读法一致，但那里是**算子不等式**（充分、且已判否），这里是**谱底处的标量不等式**（充要）。

---

## 5. 三条结构性障碍（CLAIM 4），全部给出证明

### 5.1 Markov／重排路线 $=$ 单试验向量夹逼，一分不多

> **定理 7** `THM`。设 $v$ 奇且在 $(0,a)$ 上不变号，$u=|v|$（偶）。则
> $\mathcal E_\lambda(v)-\mathcal E_\lambda(u)=2\!\!\iint_{v(x)v(y)<0}\!\!|v(x)v(y)|\,\mu_\lambda(x-y)\,dxdy=4\langle v,\mathcal M_\mu v\rangle_{(0,a)} .$
> 于是把 $u$ 当作 $\mathsf M^+$ 的试验向量，得到的充分条件**恰好是**
> $\Bigl(\int_0^a v\,e^{x/2}\Bigr)^2<\sum_{k\ge1}\Bigl(\int_0^a v\,e^{-s_kx}\Bigr)^2+\sum_{1<n\le\lambda^2}c_n\!\int v(x)v(\log n-x)dx,$
> 即 $\langle v,\mathcal Hv\rangle<0$——**`A-PARITY-SANDWICH` 已判否的那一条**。

*证.* 第一个等号：$v_xv_y\ge0$ 时 $(|v_x|-|v_y|)^2=(v_x-v_y)^2$；$v_xv_y<0$ 时二者之差为 $4|v_xv_y|$。第二个等号：$v$ 奇且在 $(0,a)$ 上定号 ⟹ $\{v_xv_y<0\}=\{x>0>y\}\cup\{y>0>x\}$，代 $y\mapsto-y$。第三步用定理 3 把 $\mathcal M_\mu$ 展开，并用 $e_0=q$ 与 $\frac12\langle u,P\rangle^2+\frac12\langle v,N\rangle^2=2[\langle v,p\rangle^2+\langle v,q\rangle^2]_{(0,a)}$ 消去 $q$ 项。$\square$
**数值验收**（§7 表 C）：第一个等式在 $\lambda^2=2,5,9$ 上到 $2\times10^{-6}$（离散误差）。

> ⛔ **后果**：**Dirichlet 型的 Markov 性在这里恰好与单试验向量的变分夹逼等价，不强一分。** 定理 1–3 给出的结构**不能**通过"重排"直接推进 A1(ii)。这是一条在动手之前就该知道的负结果。

### 5.2 反射正性恰好就是 $\mathcal H\preceq0$，对一切 $\lambda$ 失效

> **定理 8** `THM`。把 $I$ 按 $x\gtrless0$ 分开，$\theta:x\mapsto-x$。$QW_\lambda$ 的**跨反射耦合**算子（$L^2(I_-)\to L^2(I_+)$，作 $y\mapsto-y$ 的等同后）**恰是** Hankel 算子 $\mathcal H$（核 $\kappa(x+y)$）。Osterwalder–Schrader 型反射正性判据（耦合 $=-\sum_\alpha C_\alpha\otimes\theta C_\alpha\theta$，$C_\alpha$ 实）在此**等价于 $\mathcal H\preceq0$**，而后者对**一切** $\lambda>1$ 失效：
> 
> - 无素数时（$\lambda\le\sqrt2$）$\mathcal H=|p\rangle\langle p|-\Sigma$，由 $\Sigma$ 紧且 $p\notin\mathrm{ran}\,\Sigma^{1/2}$ 得 $\langle p,\Sigma^{-1}p\rangle=+\infty>1$，故 $n_+(\mathcal H)=1$（`A1` attempt 命题 5.1）；
> - 有素数时 $n_+(\mathcal H)=\infty$（命题 5.2）。

> ⛔ **后果**：**反射正性这条路在本问题上从未打开过。** 它不是"对大 $\lambda$ 失效"，是对每一个 $\lambda$ 都失效。这给 `A-PARITY-SANDWICH` 的判否提供了第二个、概念层面的理由，并为该判否命名。（全库检索：$reflection positivity$／反射正性零命中。）

### 5.3 全正／振荡路线结构性不可用

> **定理 9** `THM`（Karlin）。$\mathcal A_\lambda$ 是**纯跳跃**生成元（Lévy 三元组的 Gauss 部分为零：定理 1 的表示中没有 $\sigma^2\partial_x^2$ 项）。一维强 Markov 过程的转移核为 TP$_2$ **当且仅当**其路径连续。故 $e^{-t\mathcal A_\lambda}$ 的核**不是** TP$_2$，Karlin–Gantmacher 的振荡核／Sturm 变号数路线**结构性**不可用。

> ⟹ 这解释了 `shared/numerics/audit_thirty/ccm-numerics.py` A/E4 的读数：$QW_0$ 的**基态无节点**（$\sqrt{}$，正是定理 4），但 $Sturm 'k-th has k sign changes'? False$ 且 $e^{-0.15\,QW_0}$ 的 $15\times15$ 主块有 `33\%` 的负 $2\times2$ 子式。**那不是数值噪声，是定理。**

---

## 6. 阶段 2

### 6.1 完整形式的 Dirichlet 表示与塑性数窗口（CLAIM 5）

把极点项也并进跳跃核（在有界区间上合法，因 $\int_{-a}^a2\cosh\frac{x-y}2dy=8\sinh\frac a2\cosh\frac x2<\infty$）：

> **定理 10** `THM`。对一切 $\lambda>1$，
> $QW_\lambda(v,v)=\frac12\iint_{I^2}\bigl(v(x)-v(y)\bigr)^2\bigl(-\kappa(x-y)\bigr)dxdy+\int_IV_\lambda(x)\,v(x)^2dx,$
> $-\kappa(\tau)=\frac{e^{|\tau|/2}}{2|\sinh\tau|}-2\cosh\tfrac\tau2+\sum_{1<n\le\lambda^2}c_n\bigl(\delta_{\tau-\log n}+\delta_{\tau+\log n}\bigr),$
> $V_\lambda(x)=k_\lambda(x)-C_\lambda+8\sinh\tfrac a2\cosh\tfrac x2,\quad k_\lambda(x)=\!\!\int_{|y|>a}\!\!\mu_\lambda(x-y)dy .$

> **定理 11（锐窗口）** `THM`。在 $\tau\ne\log n$ 处，
> $-\kappa(\tau)\ge0\iff |\tau|\le\tau^\ast:=\log\rho,$
> 其中 $\rho=1.3247179572447\ldots$ 是**塑性数**，即 $z^3=z+1$ 的唯一实根。
> *证.* 令 $z=e^{|\tau|}$。$2\cosh\frac\tau2\le\frac{e^{|\tau|/2}}{2\sinh|\tau|}$ $\iff$ $(e^{|\tau|/2}+e^{-|\tau|/2})(e^{|\tau|}-e^{-|\tau|})\le e^{|\tau|/2}$ $\iff$ $z^3-z-1\le0$。$\square$
> 
> **推论 11.1（A1 的无条件窗口）** `THM`。若 $\lambda^2\le\rho$（即 $1<\lambda\le\sqrt\rho=1.1509639252577580$，$a\le\frac12\log\rho=0.14059978716$），则 $-\kappa(x-y)>0$ 在 $I^2$ 上几乎处处成立，$QW_\lambda$ 本身是"跳跃 Dirichlet 形式 ＋ 有界位势"，$e^{-tQW_\lambda}$ **正性改进**，故
> $\min\mathrm{Sp}\,QW_\lambda\ \text{单，本征向量严格为正因而偶}\ \Longrightarrow\ \textbf{A1 成立，无条件。}$
> 且 $\rho$ 对本论证**锐**：$\lambda^2>\rho$ 时 $-\kappa$ 在 $I^2$ 的一个正测度子集上为负。

> ⚠️ 该窗口里没有素数（$\lambda^2<2$），是纯阿基米德现象——与 `A1` attempt §6.2 关于 $\lambda=\sqrt2$ 的观察同型。**窗口很小，但它是本语料第一条关于 $QW_\lambda$ 偶单性的无条件定理。**

### 6.2 越过塑性数：为什么 $\sqrt2$ 不能用同一论证到达（CLAIM 7 的一半）

> **定理 12** `THM`。$\kappa$ 的**正部恰好就是极点项**：$\kappa=\kappa_0+2\cosh\frac\tau2$ 而 $\kappa_0<0$ 处处。⟹ "跳跃核有负部"与"存在一个秩二扰动"**是同一件事，不是两件事**。
> 
> **命题 13** `NUM`（§7 表 E）。$\lambda^2=5,9$ 时**完整** $QW_\lambda$ 的偶基态在 $41$ 点网格上有 **2 次变号**（$\min/\max=-1.0$、$-0.187$）。⟹ **窗口之外偶基态不定号，任何以"基态为正"为结论或前提的论证（PF、Krein–Rutman、正锥）都先验不可用。**
> 
> ★ 机制（`THM`，由定理 5 的久期方程）：$\min\mathrm{Sp}\,\mathsf M^+$ 是 $(e_1,e_2)$ 中的久期根，对应本征向量 $\propto(\mathcal B^+-E)^{-1}P$。$E\to e_1^+$ 时它趋于 $\psi_1>0$；$E\to e_2^-$ 时趋于 $\psi_2$（变号）。实测 $\epsilon_1=9.6\times10^{-38}\lll e_2=3.8\times10^{-31}$（$\lambda^2=9$），即 $E$ 紧贴 $e_2$，故基态**本质上是 $\psi_2$**。

### 6.3 $\sqrt2$ 作为第二个、独立的门槛（CLAIM 6）

> **定理 14** `THM`。设 $\lambda\le\sqrt2$（即 $\lambda^2\le2$，无素数原子，`B-SEMILOCAL-THRESHOLD`）。则 $\mathcal M_\mu=\mathcal M_w\succeq0$（定理 3），故由定理 2，在 $L^2((0,a))$ 上
> $QW_0|_{\rm odd}=QW_0|_{\rm even}+2\mathcal M_w\ \succeq\ QW_0|_{\rm even},$
> 因而由极小极大**逐项**
> $\boxed{\ \lambda_k\bigl(QW_0|_{\rm odd}\bigr)\ \ge\ \lambda_k\bigl(QW_0|_{\rm even}\bigr)\qquad\text{对一切 }k\ }$
> 这**远强于**定理 4(v)（后者只给 $k=1$）。
> 
> **命题 15** `NUM`（§7 表 D）。$\lambda^2>2$ 时 $\mathcal M_\mu$ **不定**，负惯性指数随 $\lambda$ 迅速增长（$\lambda^2=3,5,9,13,16$ 时在 $500$ 维离散上分别为 $184,248,250,247,248$；最负特征值 $-0.490,-1.057,-1.901,-2.279,-2.666$）。⟹ **定理 14 的机制在 $\sqrt2$ 处精确停止。**

> ★ **这是 $\lambda=\sqrt2$ 在本纲领中的第二次、独立的出现**：`B-SEMILOCAL-THRESHOLD` 从"素数原子够不着区间"得到它；定理 14 从"奇块减偶块的 Hankel 算子半正定"得到它。两者是同一个事实（原子的存在）的两个不同后果。⚠️ 按 `SPEC-TWO` `WARN` 的纪律：**不得**把它与 $\mathbb Z[1/\sqrt2]$、CM22 的 $\lambda=\sqrt2$ 并列作论证步骤。

### 6.4 两条"买断"型充分条件均判否（CLAIM 7 的另一半）

> **命题 16** `NUM`（§7 表 E）。由正秩一交错，$\epsilon_1=\lambda_1(\mathsf M^+)\le\lambda_2(QW_0|_{\rm even})=e_2$，故
> $e_2<\min\mathrm{Sp}\,\mathsf M^-\ \Longrightarrow\ \text{A1(ii)} .$
> **该充分条件失效**：$\lambda^2=5$ 时 $e_2=4.45\times10^{-12}$ 而 $\min\mathsf M^-=1.48\times10^{-14}$；$\lambda^2=9$ 时 $3.80\times10^{-31}$ 对 $3.25\times10^{-34}$。**差三个数量级，方向固定。**
> 
> **命题 17** `THM`。由定理 6，$(B+2\Sigma_\lambda-\beta_1)\succeq2\Sigma_\lambda$ 给出充分条件 $\langle p,\Sigma_\lambda^{-1}p\rangle<1$；无素数时它**恰是** $\mathcal H\preceq0$，由定理 8 对一切 $\lambda$ 为假。另一端（谱隙 $\gamma\to\infty$）给出的是夹逼的**必要**条件 $\langle v^+,\mathcal Hv^+\rangle<0$（实测为真）。**真问题严格落在两端之间**，而实测 $\gamma=\lambda_2(\mathsf M^+)-\epsilon_1$ 本身指数小，故靠近 $\gamma\to0$ 那一端。

> ⛔ **⟹ 计划的路线 3B（买断）在两个版本上都判否，应从活路名单移出。**

---

## 7. 数值

两套**完全独立**的引擎：mpmath 频带引擎（`shared/numerics/audit_thirty/ccm-numerics.py` 的 GROUP A 构造，$E_N$ 基）与本文新建的**实空间 Dirichlet 引擎**（定理 1 的 $\frac12\iint(v_x-v_y)^2\mu+\int kv^2-C\|v\|^2$ 直接离散，$M=1600$ 中点网格，双精度）。

**表 A（定理 1 的 Lévy 恒等式）**

| $t$ | $\int(1-\cos t\tau)w\,d\tau$ | $\mathrm{Re}\,\psi(\frac14+\frac{it}2)-\psi(\frac14)$ |
| --- | --- | --- |
| 0\.5 | 2\.040178824544769 | 2\.040178824544769 |
| 1\.0 | 3\.347037226122198 | 3\.347037226122198 |
| 3\.0 | 4\.627939359485265 | 4\.627939359485268 |
| 14\.13 | 6\.182397553466557 | 6\.182397674765063 |

$w$ 的完全单调性逐阶验过（$n\le4$）。$c_0=5.3721834192257$ 由 $-\psi(\frac14)+\log\pi$ 与 $\log8\pi+\gamma+\frac\pi2$ 两式给出同值。

**表 B（定理 1 的完整表示，两引擎对表）**

| $\lambda^2$ | $C_\lambda$ | $\lambda_1(\mathcal A^{\rm ev})$ | $\lambda_1(\mathcal A^{\rm odd})$ | $QW_0$ 偶底（本文引擎） | $QW_0$ 偶底（mpmath） | 相对差 |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 6\.35244 | 5\.06665 | 6\.43734 | $-1.28579$ | — | — |
| 5 | 9\.75368 | 6\.41912 | 9\.75368 | $-3.33456$ | $-3.33384$ | $2.2\times10^{-4}$ |
| 9 | 12\.44719 | 7\.61850 | 12\.44717 | $-4.82869$ | $-4.82794$ | $1.6\times10^{-4}$ |
| 13 | 15\.31595 | 9\.46459 | 15\.31594 | $-5.85136$ | $-5.85058$ | $1.3\times10^{-4}$ |

$\lambda_1(\mathcal A_\lambda)>0$ 处处（$\mathcal A_\lambda$ 是杀死型生成元，非负）✓。$\lambda_1(\mathcal A^{\rm odd})=C_\lambda$ 到打印精度。

**表 C（定理 7 的 Markov 恒等式）** $\lambda^2=2,5,9$，取 $v=\sin(\pi x/a)$（奇，$(0,a)$ 上定号）：$\mathcal E(v)-\mathcal E(|v|)$ 与 $4\langle v,\mathcal M_\mu v\rangle$ 分别为 `1.05418221/1.05418221`、`2.83967784/2.83967907`、`4.17245503/4.17245739`。

**表 D（定理 3／命题 15）** $\min\mathrm{eig}\,\mathcal M_w$ 在 $\lambda^2=2\ldots16$ 上均为 $-2\times10^{-16}$（机器零）✓ 半正定。$\mathcal M_\mu$：$\lambda^2=2$ 时 PSD；$\lambda^2\ge3$ 时最小特征值 $-0.490,-1.057,-1.901,-2.279,-2.666$。

**表 E（命题 13／16，mpmath）**

| $\lambda^2$ | $N$ | $\epsilon_1$ | $\epsilon_2$ | $e_2=\lambda_2(QW_0^{\rm ev})$ | $e_2<\epsilon_2$？ | 偶基态变号数 |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 24 | $1.4201\times10^{-17}$ | $1.4800\times10^{-14}$ | $4.4528\times10^{-12}$ | **False** | 2 |
| 9 | 35 | $9.5662\times10^{-38}$ | $3.2514\times10^{-34}$ | $3.7989\times10^{-31}$ | **False** | 2 |

**表 F（`NUM`，未证，供阶段 3 用）** $QW_0$ 的偶／奇谱在**小特征值区**呈严格交错 $e_1<e_2<\mu_1<e_3<\mu_2<\cdots$：$\lambda^2=9$、$N=35$ 上前 $11$ 项全部成立；$\lambda^2=5$、$N=24$ 上到 $\mu_3$ 成立、在 $e_5$ 处失效（高处，截断已粗）。**这正是 CC21 §2.5 "the odd matrix has one less small eigenvalue" 的精确形状。** 可能的机制（`HEUR`，未验）：$2\mathcal M_\mu$ 的前若干个特征值（$O(1)$）相对于坠落区的尺度（$10^{-30}$）等效于"无穷强"，故在该区内 $A+2\mathcal M_\mu$ 的谱等效于 $A$ 限制到一个余有限维子空间的谱，从而整体平移若干个指标。

---

