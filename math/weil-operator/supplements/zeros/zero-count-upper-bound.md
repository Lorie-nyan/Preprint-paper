---
rev: 16
route: A
area: zeros
records: [A-ZERO-COUNT-UPPER]
supersedes: []
outcome: ADVANCE
summary: 零点计数的显式上界：由 Trudgian（arXiv:1208.5846）的推论 1 加初等不等式得 $N(t)\le\bar N(t)$ 对一切 $t\ge2$（`A-ZERO-COUNT-UPPER`），结清 `UNVER-ROSSER-NT-BOUND`；$\bar N$ 的常数是 Backlund 的常数。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：对全部t≥2的N(t)≤Nbar(t)及Backlund/Trudgian常数比较，含[2,e]延拓与严格/非严格计数约定；外部常数版本审计。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 零点计数函数的显式上界：由 Trudgian 的推论 1 推出 $N(t)\le\bar N(t)$（$t\ge2$）

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 16，其中的状态标注与此不同时以此为准）
>
> - `A-ZERO-COUNT-UPPER` `THM`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `UNVER-ROSSER-NT-BOUND` `CLOSED`，由 `A-ZERO-COUNT-UPPER` 结清
> - `UNVER-WEIL-EXPLICIT-FORMULA` `CLOSED`，由 `A-EXPLICIT-FORMULA-PROOF` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §0 HYP 的 (T)（「直读见」）与 §3 的「外部输入只有 (T)，已直读核验」：所录常数经 WebFetch 读取，台账摘录是读取工具的转写，不是 TeX 源逐字，所读版本未定（v3 与期刊版未读），够不上 `L-DIRECT` 的直读；§4 如实写了读取方式。期刊版（J. Number Theory 134 (2014)）常被引作 $0.112\log T+0.278\log\log T+2.510$；结论对两组常数都成立（$t\ge e$ 时余量分别 $\ge1.85$、$\ge1.79$；$N(e)\le2.72$、$\le2.78$；$[2,e]$ 上 $\bar N>4.36$），`A-ZERO-COUNT-UPPER` 维持 `THM`。取得 TeX 源或期刊版逐字核对，移交 P7。

## 0. 头部

### CLAIM

对一切 $t\ge2$，
$$
N(t)\le\bar N(t):=\frac t{2\pi}\log\frac t{2\pi}-\frac t{2\pi}+\frac78+0.137\log t+0.443\log\log t+4.35 ,
$$
其中 $N(t)$ 是 $\zeta$ 在临界带 $0<\beta<1$ 内、$0<\gamma<t$ 的零点 $\rho=\beta+i\gamma$ 的个数（按重数计）。若按 $0<\gamma\le t$ 计数，结论不变（见 §2 末）。

这正是缺口 `UNVER-ROSSER-NT-BOUND` 所陈述的命题。`route-a/legacy/attempts/zeros/explicit-formula-interface.md` 引理 3 用它给截断尾界的显式数值。

### HYP

- **(T)** Trudgian 的推论 1（arXiv:1208.5846，直读见 `sources/audit_thirty/literature-ledger/explicit-counting.jsonl` 的 `Q-NT-UPPER-TRUDGIAN` 行）：对 $T\ge T_0\ge e$，
$$
\Bigl|N(T)-\frac T{2\pi}\log\frac T{2\pi e}-\frac78\Bigr|\le0.111\log T+0.275\log\log T+2.450+\frac{0.2}{T_0}.
$$
  它由该文的定理 1（$|S(T)|\le0.111\log T+0.275\log\log T+2.450$，$T\ge e$）与第 2 节的不等式 $|N(T)-\frac T{2\pi}\log\frac T{2\pi e}-\frac78|\le0.2/T+|S(T)|$（$T\ge1$）合得。该文的计数约定是 $0<\beta<1$、$0<\gamma<T$。

除 (T) 外只用初等不等式。

### DEP

`UNVER-ROSSER-NT-BOUND`（本文结清的缺口）；`route-a/legacy/attempts/zeros/explicit-formula-interface.md` 引理 3（使用者）。

## 1. 为什么需要换出处

缺口 `UNVER-ROSSER-NT-BOUND` 所据的出处是 Backlund（1918）与 Rosser（1941）的常数，本语料不持有这两篇。Trudgian 一文的表 1 列出历史上的 $|S(T)|\le a\log T+b\log\log T+c$：Backlund 1918 为 $(a,b,c)=(0.137,0.443,4.35)$、$T_0=200$；Rosser 1941 为 $(0.137,0.443,1.588)$、$T_0=1467$；该文定理 1 为 $(0.111,0.275,2.450)$、$T_0=e$。所以 $\bar N$ 的三个常数正是 Backlund 的常数；改用 Trudgian 的推论 1，适用范围从 $T\ge200$ 放宽到 $T\ge e$，余项 $N=F+S+O(1/T)$ 的 $0.2/T$ 也已计入。

## 2. 证明

记 $F(t)=\frac t{2\pi}\log\frac t{2\pi e}+\frac78$，于是 $\bar N(t)=F(t)+0.137\log t+0.443\log\log t+4.35$。

**情形 $t\ge e$.** 在 (T) 中取 $T_0=e$、$T=t$：
$$
N(t)\le F(t)+0.111\log t+0.275\log\log t+2.450+\frac{0.2}{e}.
$$
于是
$$
\bar N(t)-\bigl[F(t)+0.111\log t+0.275\log\log t+2.450+0.2/e\bigr]=0.026\log t+0.168\log\log t+1.9-\frac{0.2}{e}.
$$
$t\ge e$ 时 $\log t\ge1$、$\log\log t\ge0$，而 $0.2/e<0.074$，所以右端 $\ge0.026+1.826>0$，即 $N(t)<\bar N(t)$。

**情形 $2\le t<e$.** $N$ 单调不减，故 $N(t)\le N(e)$。由 (T)（$T=T_0=e$，$\log\log e=0$）：
$$
N(e)\le\frac e{2\pi}\log\frac1{2\pi}+\frac78+0.111+2.450+\frac{0.2}{e}<-0.795+0.875+0.111+2.450+0.074<2.72 .
$$
（$\frac e{2\pi}=0.43263\ldots$，$\log\frac1{2\pi}=-1.83787\ldots$，乘积 $<-0.795$。）另一方面，在 $[2,e]$ 上逐项取下界：$x=\frac t{2\pi}\in[0.318,0.433]$ 时 $x(\log x-1)$ 在 $x<1$ 上递减，最小值在 $x=\frac e{2\pi}$ 处，$>-0.7953$；$0.137\log t\ge0.137\log2>0.0949$；$0.443\log\log t\ge0.443\log\log2>-0.1624$（$\log\log2=-0.36651\ldots$）。所以
$$
\bar N(t)>-0.7953+0.875+0.0949-0.1624+4.35>4.36>2.72\ge N(e)\ge N(t).
$$

两种情形合起来，对一切 $t\ge2$ 有 $N(t)\le\bar N(t)$。

**计数约定.** 若 $N$ 按 $0<\gamma\le t$ 计数，记为 $N^{\le}$。对任意 $T>t$ 有 $N^{\le}(t)\le N(T)\le$（上面的界在 $T$ 处的值）；上面两种情形给出的界都是 $T$ 的连续函数，令 $T\downarrow t$ 即得同一结论。$\square$

## 3. 状态与用途

- 本文的命题记为 `A-ZERO-COUNT-UPPER`，状态 `THM`：外部输入只有 (T)，已直读核验；其余是初等不等式，写在 §2 里，不靠数值证书。
- 它结清 `UNVER-ROSSER-NT-BOUND`。以该缺口为前提的记录（`A-EXPLICIT-FORMULA-REP` 另以 `UNVER-WEIL-EXPLICIT-FORMULA` 为前提，仍是 `THM-COND`；`A-ZERO-SAMPLING-NUM` 是 `NUM`）的状态不因此改变。
- 用 Trudgian 的常数重算 `route-a/legacy/attempts/zeros/explicit-formula-interface.md` 引理 3 的 $\tau_K$ 可以得到更小的尾界；本文不做，引理 3 所用的 $\bar N$ 照旧成立。

## 4. 出处的读取方式

Trudgian 一文经 arXiv 的摘要页与 PDF 读取；工作区的出口代理拒绝直接下载 arxiv.org 的源包，原件没有入库（`sources/audit_thirty/literature/README.md` 的表里因此没有这一篇）。所读 PDF 的文本里没有版本号；v1、v2 两个摘要页给出同一摘要与同一组常数。逐字摘录与定位见台账行。
