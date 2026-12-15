---
rev: 10
route: A
area: finite
records: [A-CORNER-CONCENTRATION-LB, A-CROSSING-EXCLUSION-NONDEG, A-ENDPOINT-DICTIONARY, A-ENDPOINT-EQUIVALENCE, A-ENDPOINT-NONVANISHING, A-ENDPOINT-NUM, A-ENDPOINT-ZERO-SUM, A-NONDEG-WINDOW, UNVER-NONDEG-INTERVAL, UNVER-SIGN-ANCHOR-FINITE-N]
supersedes: []
outcome: ADVANCE
summary: A1★ 归约到一个标量的符号：交叉排除只需定量非退化条件 (a) $\epsilon_1^{(N)}<\Lambda_0^{(N)}$（`A-CROSSING-EXCLUSION-NONDEG`）；在 (a) 处处成立、有符号锚点的区间上，A1★ $\iff$ 端点值 $c=L^{1/2}\xi_e(a)>0$（`A-ENDPOINT-EQUIVALENCE`，前提 `UNVER-SIGN-ANCHOR-FINITE-N`；逐点只有「$\Rightarrow$」，`A-ENDPOINT-NONVANISHING`）；带角窗原子的 $N$-一致下界（`A-CORNER-CONCENTRATION-LB`）给出 (a) 于 $\lambda^{2}\le2.015289137$（`A-NONDEG-WINDOW`，区间一致性见 `A-NONDEG-INTERVAL-CA`）；端点字典与零点和 `A-ENDPOINT-DICTIONARY`、`A-ENDPOINT-ZERO-SUM`、数值 `A-ENDPOINT-NUM`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：定理3：带单原子角窗的 N 一致浓缩界 Λ0≥Θ1(1−ρM)，ρM≤1 的量词；有限端点等价所需全区间(a)/有符号锚点；定理5端点零点和及 Landau 条件下朴素拆分发散。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（M5）：A1★ 归约到一个标量的符号——(POS-b) 与 (END) 退出承重链

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-CORNER-CONCENTRATION-LB` `THM`
> - `A-CROSSING-EXCLUSION-NONDEG` `THM-COND`；前提 `UNVER-NONDEG-BEYOND-WINDOW` `OPEN`
> - `A-ENDPOINT-DICTIONARY` `THM`
> - `A-ENDPOINT-EQUIVALENCE` `THM-COND`；前提 `A-CROSSING-EXCLUSION-NONDEG` `THM-COND`、`UNVER-NONDEG-BEYOND-WINDOW` `OPEN`、`UNVER-SIGN-ANCHOR-FINITE-N` `OPEN`
> - `A-ENDPOINT-NONVANISHING` `THM-COND`；前提 `A-STAR-STATEMENT` `OPEN`
> - `A-ENDPOINT-NUM` `NUM`
> - `A-ENDPOINT-ZERO-SUM` `THM-COND`；前提 `UNVER-LANDAU-FORMULA` `OPEN`
> - `A-NONDEG-WINDOW` `THM-CA`
> - `UNVER-NONDEG-INTERVAL` `CLOSED`，由 `A-NONDEG-INTERVAL-CA` 结清
> - `UNVER-SIGN-ANCHOR-FINITE-N` `OPEN`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-POS-REDUCTION` `THM-COND`；前提 `A-CROSSING-EXCLUSION-POS` `THM-COND`、`A-POS` `OPEN`；角色由 `A-ENDPOINT-EQUIVALENCE` 接替
> - `UNVER-EPS1-INTERVAL-UB` `CLOSED`，由 `A-EPS1-INTERVAL-CA` 结清
> - `UNVER-LIT-ZERO-TABLE` `RETIRED` → `A-ZERO-SAMPLING-NUM`、`A-ENDPOINT-NUM`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - H7 与 §6.2 的 Landau 公式：本语料的约定是 $\rho=\frac12+i\gamma_\rho$，线外零点的 $\gamma_\rho$ 为复数，所以求和范围应写 $0<\operatorname{Re}\gamma_\rho\le T$；按这一形式，Landau 公式不需要 RH。它在语料内未证，登记为 `UNVER-LANDAU-FORMULA`；定理 5 的发散一半以它为前提（`A-ENDPOINT-ZERO-SUM`）。
> - H5 的锚点：锚点「A1* 对一切 $N\ge1$ 于 $1<\lambda^{2}\le1.814905$ 成立」的状态是 `THM-CA`，不是 `THM`：原理由只覆盖 $U$ 的递增段，区间一致性由球算术证书给出（`A-ANALYTIC-WINDOW-INTERVAL-CA`，(ii) 到 $\lambda^{2}\le1.814906$，(i) 到 $\lambda^{2}\le2$；`route-a/legacy/attempts/finite/analytic-window-interval.md` 判定 W2）。`A-STAR-ANALYTIC-WINDOW` `THM-CA`（(ii) 于 $(1.814906,2]$ 由 `A-EPS1-INTERVAL-CA` 给出，该记录结清 `UNVER-EPS1-INTERVAL-UB`）；锚点所用的一段在 $\lambda^{2}\le1.814906$ 上由 `A-ANALYTIC-WINDOW-INTERVAL-CA` 给出。
> - §10 结算中「⭐ 优先级最高，因为它**一定可做**」一句：这一判断过于乐观：$\Lambda_0^{(N)}$ 自身超指数塌缩（$\lambda^{2}=4.5$ 时 $8.3\times10^{-10}$），低阶 Ritz 上界够不着，见 `route-a/legacy/attempts/finite/secular-duality.md` §7.4。条件 (a) 由 `A-NONDEG-WINDOW` `THM-CA` 覆盖到 $\lambda^{2}\le2.015289137$，其外是缺口 `UNVER-NONDEG-BEYOND-WINDOW` `OPEN`。

**目标** A1（`CCM25-GAP1`）｜ **计划** `route-a/legacy/attempts/object/type52-sign-formula-plan.md` §5 的 **M5**，按 `route-a/legacy/attempts/finite/endpoint-criterion-preparation.md` §3.2 的 M5′ 执行
**前置** 历史记录 `route-a/legacy/attempts/object/type52-sign-formula.md`、历史记录 `route-a/legacy/attempts/finite/positivity-map.md`、历史记录 `route-a/legacy/attempts/finite/n-uniform-window.md`、历史记录 `route-a/legacy/attempts/finite/critical-locus.md`
**脚本** `route-a/legacy/attempts/finite/endpoint-criterion--m5.py`（引擎 B）、`route-a/legacy/attempts/finite/endpoint-criterion--m5-arb.py`（arb 200 位 ＋ mpmath 50 位）

---

## 0. 结论

**一句话.** (POS) 的三条条件重新分配：**(POS-a) 升级为一条定量非退化条件 (a)**（偶基态不与常值正交，且有余量）、**(POS-b) 整条去掉**、**(POS-c) 变成结论本身**。交叉排除的证明照样走通；而 (END) 原本只用来把 (POS-b)$\wedge$(POS-c) 压成端点符号，现在无处可用。于是

$$\boxed{\ \text{在 (a) 处处成立、且左端点有 A1★ 锚点的区间上：}\quad \text{A1★}\ \Longleftrightarrow\ c(\lambda)=L^{1/2}\xi_e(a)\ \text{无零点}\ }$$

**除 (a) 与锚点外无其它前件**——不需要 (D+)、(BETA)（对比 `A-CRITICAL-LOCUS`），不需要 (POS-b)、(END)（对比 `A-POS-REDUCTION`＋`A-END-REDUCTION`），也不限于单原子区。
⚠️ **锚点不可省**：纯阿基米德控制对象在 $\lambda^{2}\in[2.15,2.30]$ 上 (a) 处处成立、$c$ 处处不为零（从 $-2.30\times10^{-2}$ 降到 $-1.05\times10^{-1}$），而 A1★(ii) 处处为假——那一段的左端点没有锚点（交叉发生在 $2.1076$）。
而 (a) 本身是可证的：本文件给出一条初等、$N$-一致的角窗浓缩下界，把 (a) 从 $\lambda^{2}\le2$ 推到 $\lambda^{2}\le2.015289$（同时**修补**预备件发现的记账缺口 F2）。

**本文件五条结果**：

1. ⭐ **引理 1（端点字典）**：对每个 $N\ge1$，$E_N$ 的奇元在 $\pm a$ 取零，偶元的**导数**在 $\pm a$ 取零；且 $\langle V_0,\xi\rangle=L^{-1/2}\int_I f_\xi$、$\langle\eta,\xi\rangle=L^{1/2}f_\xi(a)$（偶 $\xi$）。`THM`
2. ⭐⭐⭐ **定理 2（无 (POS-b) 的交叉排除）**：设 $\epsilon_1^{(N)}<\Lambda_0^{(N)}:=\lambda_1(\mathsf M^{+,(N)}|_{g_0^\perp})$（条件 (a)）。则 $\epsilon_1^{(N)}=\epsilon_2^{(N)}\Rightarrow c=0$。等价地 $c\ne0\Rightarrow$ 无交叉。`THM`
3. ⭐⭐ **定理 3（角窗浓缩下界）**：$2<\lambda^{2}<2.715409$（唯一活跃原子 $\ell=\log2$，$\delta=L-\log2$）时，对**一切** $N\ge1$ 与**每个使 $\rho_M\le1$ 的** $M\ge1$
   $$\Lambda_0^{(N)}\ \ge\ \Theta_1\Big(1-2c_2\big(\sqrt{A_M}+\Theta_{M+1}^{-1/2}\big)^{2}\Big),\qquad A_M=\frac2L\sum_{n\le M}\frac{1}{\Theta_n}\int_{a-\delta}^{a}\cos^{2}(\omega_nx)\,dx .$$ `THM`
4. ⭐⭐⭐ **定理 4（端点等价）**：(a) 在 $[\lambda_0,\Lambda]$ 上处处成立、且 A1★(ii) 在 $\lambda_0$ 成立（锚点）$\Rightarrow$ 上面方框里的等价；再加 $c(\lambda_0)>0$ 则升为 $c>0$（该符号锚点在有限 $N$ 上只是实测，新 `UNVER-SIGN-ANCHOR-FINITE-N`）。`THM`
5. ⭐⭐ **定理 5（$c$ 的零点和）**：$\epsilon_1^{(N)}\,c=\sum_\rho\widehat{f_\eta}(\gamma_\rho)\widehat{f_{\xi_e}}(\gamma_\rho)$，**绝对收敛**；而把它拆成「$c$ 项」与「其余」的朴素拆分**发散**（由 Landau 公式，发散的主项是 $\tfrac12N(T)$，次项带 $\Lambda(\lambda^{2})/\lambda$）。`THM`

**结清与降级**：`theorem_eighty_two`（(POS-b) 的 Hopf 路线）**不再承重**——(POS-b) 已从归约中去掉；`theorem_eighty_nine`（(END)）**不再承重**——(END) 的唯一用途是 `A-END-REDUCTION`，而该归约现已被定理 4 取代。预备件的 **F2**（窗口越界）与 **F7**（归一化冲突）在本文件处理：F7 由定理 2 自动定死（$\xi_0=\langle V_0,\xi_e\rangle>0$ 是 (a) 保证的规范），F2 的 (i) 侧由定理 3 修补、(ii) 侧按预备件的默认处置收缩到 $\lambda^{2}\le2$。

⛔ **$\epsilon_1$ 的符号本文件仍未碰**，且定理 5 **不**给出 $\operatorname{sgn}c$——它给的是 $\operatorname{sgn}(\epsilon_1 c)$（见 §6.3 的诚实记账）。

---

## CLAIM / HYP / DEP

```
CLAIM  L1 (Lemma 1)   For every N>=1 and every xi in E_N:  xi odd  => f_xi(+-a) = 0 ;
                      xi even => f_xi'(+-a) = 0 ;  <eta,xi> = L^{1/2} f_xi(a) for even xi ;
                      <V_0,xi> = L^{-1/2} int_I f_xi .
CLAIM  T2 (Thm 2)     Let Lam0^(N) := lambda_1( M^{+,(N)} restricted to g_0^perp ).  If (a) eps1^(N) < Lam0^(N),
                      then  eps1^(N) = eps2^(N)  =>  c = L^{1/2} xi_e(a) = 0.
                      Cauchy interlacing gives eps1 <= Lam0 <= lam2^+, so (a) also implies A1*(i).
CLAIM  T3 (Thm 3)     The corner-window concentration bound for Lam0^(N), uniform in N >= 1, elementary,
                      valid whenever 2 < lambda^2 < 2.715409 (so that Theta_1 > 0), the only active atom is
                      ell = log 2, AND rho_M <= 1 (the restriction is essential: for rho_M > 1 the step
                      S(1-rho_M) >= Theta_1(1-rho_M) reverses).
CLAIM  T4 (Thm 4)     On an interval where (a) holds at EVERY point and A1*(ii) holds at the left endpoint
                      (the ANCHOR -- not droppable, see the counterexample in Sec 0):
                      A1* on the interval  <=>  c has no zero there;  and with the extra sign anchor
                      c(lambda_0) > 0, <=> c > 0 there.
CLAIM  T5 (Thm 5)     eps1^(N) c = sum_rho fhat_eta fhat_xi (absolutely convergent), and the naive split
                      diverges.
CLAIM  C6 (range)     (a) holds for every N>=1 on  1 < lambda^2 <= 2  (`THM`, `route-a/legacy/attempts/finite/n-uniform-window.md`'s chain correctly
                      scoped) and on  2 < lambda^2 <= 2.015289137  (`THM-CA`: one-variable comparison of two
                      explicit functions, grid-checked on two engines -- the same interval-uniformity gap as
                      theorem_ninety_one, registered as theorem_ninety_seven).
CLAIM  N7 (NUM)       All tables of Sec 7 (two engines).

HYP    H1  `CCM25-L5.1`: QW_lambda^N in the basis V_n is of type (5.2); rank-two commutator
           [D,T] = |beta><eta| - |eta><beta|, D V_n = n V_n, eta = sum V_j, beta = sum b_j V_j.   [THM]
H2  `A-SECTOR-STRUCTURE`: in the even sector basis g_0 = V_0, g_n = sqrt(2/L) cos(omega_n x),
    M^{+,(N)} = diag(Theta_arch(omega_n)) + T^{+,(N)} - sum_j c_j (S_{ell_j}+S_{ell_j}^*)^{+,(N)}
    + (1/2)|P><P|,  with T^+ >= 0 and an atom at ell = L contributing identically zero.   [THM]
H3  `A-WEIGHT-AFFINE`: the atom enters EXACTLY as -c_2 M_ell, M_ell = S_ell + S_ell^*, and for
    a < ell < L the form <v,M_ell v> depends on v only through v|_[a-delta,a] (v even or odd).  [THM]
H4  `A-EXPLICIT-FORMULA-REP` + Prop Z (`A-BETA-ZERO-SUM`): tau_ij = sum_rho u_i(gamma) u_j(gamma),
    u_i(gamma) = 2 sin(gamma a)/(sqrt L (gamma + omega_i)), absolutely convergent.   [THM]
H5  Anchor: `A-STAR-ANALYTIC-WINDOW` -- A1* holds for every N >= 1 on 1 < lambda^2 <= 1.814905 (`THM`).
H6  Continuity of the entries of QW_lambda^N in lambda (round 12, Lemma C).   [THM]
H6' For the third equivalence of T4 only: the SIGN anchor c^{(N)}(lambda_0) > 0 at FINITE N.
    `A-PLASTIC-WINDOW` gives xi_e > 0 for the INFINITE-dimensional operator; the Ritz minimiser on E_N
    need not inherit it (the V-basis off-diagonal entries of QW^N are positive, so no finite-N
    Perron-Frobenius).  Measured for N = 1..160 on lambda^2 <= 1.8149; registered as theorem_ninety_nine.   [NUM]
H7  For T5 only: Landau's formula  sum_{0<gamma<=T} x^{i gamma} = -(T/2pi) Lambda(x)/sqrt x + O(log T)
    for fixed x > 1  -- CLASSICAL, cited not reproved (registered as theorem_ninety_eight).

DEP    `CCM25-L5.1`, `A-SIGN-FORMULA`, `A-CROSSING-CONSTRAINT`, `A-INTERTWINING`,
       `A-SECTOR-STRUCTURE`, `A-WEIGHT-AFFINE`, `A-LEVY-DIRICHLET`, `A-EVEN-SECOND-EIG-LB`,
       `A-EVEN-BLOCK-CLOSED-FORM`, `A-STAR-ANALYTIC-WINDOW`, `A-EXPLICIT-FORMULA-REP`,
       `A-BETA-ZERO-SUM`, `A-RITZ-CONVERGENCE`, `A-PLASTIC-WINDOW`.
```

**状态传播.** L1、T2、T4、T5 的 `hyp` 只含 `THM` 记录、初等代数与（T5 的）一条经典引用 ⟹ `THM`。
T3 的**逐点蕴含式**只含 `THM` 输入 ⟹ `THM`；C6 的**区间一致**陈述在 $\lambda^{2}>2$ 段只有网格核 ⟹ `THM-CA`（新 `UNVER-NONDEG-INTERVAL`）。
⚠️ **本文件没有给出任何关于 A1★ 的新的无条件窗口**：定理 4 是一条**等价**，它把 A1★ 换成 $c$ 的符号，不证明这个符号。
按 `A-COMPLETENESS-OBSTRUCTION`，这是正确的形状——算术必须坐在被计算的量上，而 $c$ 就是那个量。

---

## 0.5 三条检验

**第一条（独立于 RH）.** 本文件不以 RH 或任何 `THM-COND` 记录为前提；定理 5 使用 $\zeta$ 的零点，但只作为**恒等式**（`A-EXPLICIT-FORMULA-REP` 是无条件的字典），不使用零点的位置。**通过。**

**第二条（等价陷阱）.** 本文件目标（把 A1★ 换成一个标量的符号）与哪条已知定理等价？无。⚠️ 但要注意定理 4 的**方向**：它不证明 A1★，它把 A1★ 与 $c>0$ 划等号；这不是伪归约，因为两边都不是已知定理。**通过。**

**第三条（控制对象，两问都跑，见 §7.4）.**
- **第一问「我的命题对控制对象成立吗」**：定理 2、4 是型 (5.2) 代数加变分原理，对**每个**可容许对象逐字成立；定理 3 对任意单原子 $(\ell,c_\ell)$（$a<\ell<L$）逐字成立。**成立**——工具是算术盲的。
  伴随的**实测**现象（⚠️ **不是定理 4 的推论**：定理 4 是区间陈述，逐点的符号相符等价于 $b_1/d<0$，本文件没有证任何关于 $b_1,d$ 符号的东西）：
  在 (a) 成立处 $\operatorname{sgn}c=\operatorname{sgn}(\epsilon_2-\epsilon_1)$ 在 **13/13 个对象（真素数、纯阿基米德、Beurling、权重扫描）上逐点相符**，含交叉点 $\lambda^{2}=2.1076$（$c=-3.63\times10^{-6}$，间隙 $-4.52\times10^{-6}$）。
- **第二问「我的目标对控制对象成立吗」**：**不成立**——A1★(ii) 在纯阿基米德 $\lambda^{2}\ge2.15$、Beurling $\ell=\log2.2$ 的 $\lambda^{2}\ge2.25$、权重 $0.9c_2$ 的 $\lambda^{2}=2.5$ 上为假（复现 `A-ARITHMETIC-DEPENDENT`）。
- ⟹ 两问的组合正是 `RULE-CONTROL-COMPLETENESS` 要的形状：**工具算术盲、输出不盲**。本文件没有、也不可能给出 $c>0$ 的算术盲证明。

---

## 1. 记号

沿用第 12–15 轮。$a=\log\lambda$，$L=2a$，$I=[-a,a]$，$V_n=(-1)^nL^{-1/2}e^{2\pi inx/L}$，$E_N=\mathrm{span}\{V_n:|n|\le N\}$，
$\omega_n=2\pi n/L=\pi n/a$，$D V_n=nV_n$，$\eta=\sum_{|j|\le N}V_j$，$\beta=\sum_jb_jV_j$，$\gamma V_n=V_{-n}$（宇称）。
偶扇区基 $g_0=V_0=L^{-1/2}$，$g_n=\sqrt{2/L}\cos(\omega_nx)$（$n\ge1$）；奇扇区基 $h_n=\sqrt{2/L}\sin(\omega_nx)$。
$\mathsf M^{\pm,(N)}$ 为 $QW_\lambda^{N}$ 的偶／奇块，$\epsilon_1^{(N)}=\min\mathsf M^{+,(N)}$，$\epsilon_2^{(N)}=\min\mathsf M^{-,(N)}$，$\lambda_2^{+,(N)}$ 为偶块第二特征值，
$\xi_e,\xi_o$ 为两扇区基态，$c=\langle\eta,\xi_e\rangle$，$b_1=\langle\beta,\xi_o\rangle$，$d=\langle\xi_o,D\xi_e\rangle$。
$\Theta_{\rm arch}(t)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$，$\Theta_n:=\Theta_{\rm arch}(\omega_n)$，$\Theta_1=\Theta_{\rm arch}(\pi/a)$；
$c_2=\Lambda(2)/\sqrt2=\log2/\sqrt2$，$\ell=\log2$，$\delta=L-\ell$。

**新记号.**
$$\Lambda_0^{(N)}\ :=\ \lambda_1\big(\mathsf M^{+,(N)}\big|_{g_0^\perp}\big)\ =\ \min\Big\{\tfrac{\langle v,\mathsf M^{+,(N)}v\rangle}{\lVert v\rVert^{2}}\ :\ 0\ne v\in E_N\ \text{偶},\ \langle V_0,v\rangle=0\Big\}.$$
**条件 (a)**：$\epsilon_1^{(N)}<\Lambda_0^{(N)}$。由 Cauchy 交错 $\epsilon_1^{(N)}\le\Lambda_0^{(N)}\le\lambda_2^{+,(N)}$，故
$$\textbf{(a)}\ \Longrightarrow\ \text{A1★(i)}\quad\text{且}\quad\epsilon_1^{(N)}\ \text{在偶扇区内单}.$$

---

## 2. 引理 1：端点字典

**引理 1.** 设 $N\ge1$，$\xi\in E_N$ 实系数、宇称纯，$f_\xi=\sum_j\xi_jV_j$。则
**(i)** $\xi$ 奇 $\Rightarrow f_\xi(\pm a)=0$；
**(ii)** $\xi$ 偶 $\Rightarrow f_\xi'(\pm a)=0$；
**(iii)** $\langle\eta,\xi\rangle=L^{1/2}f_\xi(a)$（对一切 $\xi\in E_N$，不需宇称）；
**(iv)** $\langle V_0,\xi\rangle=L^{-1/2}\int_If_\xi(x)\,dx$。

*证.* 由 $\omega_ja=\pi j$ 得 $(-1)^j=e^{i\omega_ja}$ 与 $\sin(\omega_ja)=0$（对一切 $N$、一切 $\lambda>1$ 精确成立，是基的恒等式）。展开
$$f_\xi(x)=L^{-1/2}\sum_j\xi_j(-1)^je^{i\omega_jx}.$$
$\xi$ 奇（$\xi_{-j}=-\xi_j$，$\xi_0=0$）时 $f_\xi(x)=L^{-1/2}\sum_{j\ge1}\xi_j(-1)^j\,2i\sin(\omega_jx)$，而 $\sin(\omega_ja)=\sin(\pi j)=0$，得 (i)。
$\xi$ 偶时 $f_\xi(x)=L^{-1/2}[\xi_0+2\sum_{j\ge1}\xi_j(-1)^j\cos(\omega_jx)]$，故 $f_\xi'(x)=-2L^{-1/2}\sum_{j\ge1}\xi_j(-1)^j\omega_j\sin(\omega_jx)$，同样在 $x=\pm a$ 为零，得 (ii)。
(iii)：$f_\xi(a)=L^{-1/2}\sum_j\xi_j(-1)^je^{i\omega_ja}=L^{-1/2}\sum_j\xi_j$（用 $(-1)^je^{i\omega_ja}=1$），而 $\langle\eta,\xi\rangle=\sum_j\xi_j$；不需宇称。
(iv)：$\{V_n\}$ 在 $L^{2}(I)$ 中标准正交，$V_0=L^{-1/2}$，故 $\langle V_0,\xi\rangle=\xi_0=\int_If_\xi\overline{V_0}=L^{-1/2}\int_If_\xi$。$\square$

> ⚠️ **与第一份预备件的 P5 对照**：那里把「$f_\xi'(\pm a)=0$ 对一切 $\xi\in E_N$」判否是对的——它**只对偶 $\xi$** 成立。(ii) 是它的正确形式，本文件两处用到它（定理 5 的衰减、§6.2 的读法）。

---

## 3. 定理 2：无 (POS-b) 的交叉排除

**定理 2.** 设 $N\ge1$、$\lambda>1$，且 **(a)** $\epsilon_1^{(N)}<\Lambda_0^{(N)}$。若 $\epsilon_1^{(N)}=\epsilon_2^{(N)}$，则 $c=0$。
等价地：**(a) 且 $c\ne0$ $\Rightarrow\epsilon_1^{(N)}\ne\epsilon_2^{(N)}$。**

*证.* 记 $T=QW_\lambda^{N}$，$\theta:=\epsilon_1^{(N)}=\epsilon_2^{(N)}$。分三步。

**第 1 步（(a) 的两个直接推论）.** 由 Cauchy 交错，$\Lambda_0^{(N)}\le\lambda_2^{+,(N)}$，故 (a) 给 $\epsilon_1^{(N)}<\lambda_2^{+,(N)}$：$\epsilon_1^{(N)}$ 在偶扇区内**单**。
又若 $\langle V_0,\xi_e\rangle=0$，则 $\xi_e$ 落在 $g_0^\perp$ 内，其 Rayleigh 商 $=\epsilon_1^{(N)}$，故 $\Lambda_0^{(N)}\le\epsilon_1^{(N)}$，与 (a) 矛盾。于是
$$\langle V_0,\xi_e\rangle\ne0. \tag{3.1}$$

**第 2 步（由 `CCM25-L5.1` 的对易子）.** 把 $[D,T]=|\beta\rangle\langle\eta|-|\eta\rangle\langle\beta|$ 作用到 $\xi_o$：
$$(T-\theta)D\xi_o=\eta\langle\beta,\xi_o\rangle-\beta\langle\eta,\xi_o\rangle=b_1\,\eta,$$
因为 $\eta$ 偶、$\xi_o$ 奇故 $\langle\eta,\xi_o\rangle=0$。同样把它作用到 $\xi_e$ 得 $(T-\theta)D\xi_e=-c\,\beta$（`A-SIGN-FORMULA` 的 (2.1)）。
与 $\xi_o$、$\xi_e$ 配对即得引理 S；在 $\theta_e=\theta_o=\theta$ 时左端为零，故（`A-CROSSING-CONSTRAINT`）
$$c\,b_1=0. \tag{3.2}$$

**第 3 步（反证）.** 设 $c\ne0$。由 (3.2) 得 $b_1=0$，于是第 2 步的第一式给 $(T-\theta)D\xi_o=0$：$D\xi_o$ 是 $T$ 在 $\theta$ 处的本征向量。
$D$ 在奇向量上单射（$(D\xi_o)_j=j\xi_{o,j}$ 而 $\xi_{o,0}=0$），故 $D\xi_o\ne0$；$D$ 反交换于宇称（$\gamma DV_n=nV_{-n}=-D\gamma V_n$），故 $D\xi_o$ **偶**。
由第 1 步 $\epsilon_1^{(N)}$ 在偶扇区内单，$\theta$ 的偶本征空间 $=\mathbb R\xi_e$，故
$$D\xi_o=\kappa\,\xi_e,\qquad \kappa\ne0 .$$
取第 $0$ 个坐标：$(D\xi_o)_0=0\cdot\xi_{o,0}=0$，故 $\kappa\,\xi_{e,0}=0$，即
$$\langle V_0,\xi_e\rangle=\xi_{e,0}=0 ,$$
与 (3.1) 矛盾。$\square$

> **函数侧的读法**（等价，但用不着）：由引理 S 的字典 $D=\frac{L}{2\pi i}\partial_x$ 于 $E_N$，且 $f_{\xi_o}=i\phi_o$（$\phi_o$ 实、奇），故 $f_{D\xi_o}=\frac{L}{2\pi}\phi_o'$，于是 $f_{\xi_e}\propto\phi_o'$；
> 由引理 1(i) $\phi_o(\pm a)=0$，得 $\int_If_{\xi_e}\propto\phi_o(a)-\phi_o(-a)=0$，再由引理 1(iv) 回到 $\xi_{e,0}=0$。
> ⭐ 这条读法说明**矛盾的几何内容**（交叉时偶基态必是奇本征函数的导数，而后者的积分恒为零）；
> 但正式证明用上面那一行坐标就够，**不需要实系数、不需要引理 1、不需要 $D$ 的微分算子字典**。（复核者 audit_one 指出的简化，已采纳。）

> ⭐⭐ **这一步就是本文件的全部技术内容**：历史记录的定理 X 在同一处用的是「$\xi_e$ 不变号」与「$\phi_o'$ 在 $(0,a)$ 上取两种符号」的矛盾（(POS-b)）。
> 但 $\phi_o'$ 的那两种符号来自 $\int_0^a\phi_o'=0$，而**这条积分等式本身就够了**：它说 $\xi_e\perp$ 常值。
> 「不变号」蕴含「积分不为零」，反之不然，所以 (3.1) 是**严格弱于** (POS-b) 的条件；而它由 (a) 免费得到，
> 因为 (a) 的**下界一半**正是 `A-EVEN-SECOND-EIG-LB` 那条链实际证明的东西（该链先界住压缩 $\Lambda_0$，再用 Cauchy 交错退到 $\lambda_2^{+}$——退这一步是白送的）。
> ⚠️ (a) 还需要**上界一半**（$\epsilon_1^{(N)}$ 的 $N$-一致上界 $\tau_{00}$／$\epsilon_1^{(1)}$）；推论 3.3 里两半都写全了。

**推论 2.1（$c\ne0$ 的自动性；预备件 F4 的定理化）.** 若 $\epsilon_1^{(N)}\notin\mathrm{Sp}\,\mathsf M^{-,(N)}$，则 $c\ne0$。
*证.* 设 $c=0$。由 $(T-\epsilon_1)D\xi_e=-c\beta=0$ 与 $\epsilon_1\notin\mathrm{Sp}\,\mathsf M^{-}$（$D\xi_e$ 奇）得 $D\xi_e=0$，即 $j\,\xi_{e,j}=0$ 对一切 $j$，故 $\xi_e=t\,V_0$（$t\ne0$）。
但那时 $c=\langle\eta,\xi_e\rangle=t\ne0$，矛盾。$\square$
⟹ **(POS-c) 的旧形式（「$c\ne0$」）在远离交叉处是自动的**，只在交叉处才有内容，而交叉处它就是结论本身。`route-a/legacy/attempts/finite/positivity-map.md` 把 `theorem_eighty_two` 的目标从「不为零」改成「同号」是对的；本推论从第二个方向确认，并把它变成定理。

---

## 4. 定理 3：角窗浓缩下界（条件 (a) 的证明）

本节设 $2<\lambda^{2}<2.715409$（保证 $\Theta_1>0$，见 §7.3）且唯一活跃原子是 $\ell=\log2$（即 $\lambda^{2}\le3$），$\delta=L-\ell\in(0,\log\tfrac32)$。

**引理 3.1（角窗）.** 设 $v\in L^{2}(I)$ 偶，$a<\ell<L$，$\delta=L-\ell$。则
$$\langle v,\mathsf M_\ell v\rangle=2\int_{a-\delta}^{a}v(x)\,v(\ell-x)\,dx,\qquad\text{故}\qquad
\big|\langle v,\mathsf M_\ell v\rangle\big|\ \le\ 2m(v),\quad m(v):=\int_{a-\delta}^{a}v^{2}.$$
*证.* $\langle v,S_\ell v\rangle=\int_{\mathbb R}\tilde v(x)\tilde v(x-\ell)dx$；被积函数的支集是 $[\ell-a,a]=[a-\delta,a]$，其上 $x-\ell\in[-a,a-\ell]$，由偶性 $\tilde v(x-\ell)=v(\ell-x)$ 而 $\ell-x$ 也跑遍 $[a-\delta,a]$（关于 $\ell/2$ 的反射）。$\langle v,S_\ell^{*}v\rangle$ 同值。Cauchy–Schwarz 给不等式（反射是 $L^{2}(a-\delta,a)$ 上的等距）。$\square$

**引理 3.2（浓缩）.** 设 $v=\sum_{n\ge1}v_ng_n$（偶、$\perp g_0$）、$\lVert v\rVert=1$，$S:=\sum_{n\ge1}\Theta_nv_n^{2}$。则对每个 $M\ge1$
$$m(v)\ \le\ S\Big(\sqrt{A_M}+\Theta_{M+1}^{-1/2}\Big)^{2},\qquad
A_M:=\frac2L\sum_{n\le M}\frac{1}{\Theta_n}\int_{a-\delta}^{a}\cos^{2}(\omega_nx)\,dx .$$
*证.* 记 $v=v^{L}+v^{H}$（$n\le M$／$n>M$）。$\Theta_n$ 对 $n$ 严格增（$\Theta_{\rm arch}$ 对 $|t|$ 严格增，逐项来自 $\operatorname{Re}\psi$ 的级数），故
$\lVert v^{H}\rVert^{2}=\sum_{n>M}v_n^{2}\le S/\Theta_{M+1}$。逐点 Cauchy–Schwarz：
$$\big(v^{L}(x)\big)^{2}\le\Big(\sum_{n\le M}\Theta_nv_n^{2}\Big)\Big(\sum_{n\le M}\frac{g_n(x)^{2}}{\Theta_n}\Big)\le S\cdot\frac2L\sum_{n\le M}\frac{\cos^{2}(\omega_nx)}{\Theta_n},$$
在 $[a-\delta,a]$ 上积分得 $\lVert v^{L}\rVert_{L^{2}(a-\delta,a)}^{2}\le S\,A_M$。三角不等式 $\sqrt{m}\le\lVert v^{L}\rVert_{L^{2}(c)}+\lVert v^{H}\rVert_{L^{2}(c)}\le\sqrt{SA_M}+\sqrt{S/\Theta_{M+1}}$。$\square$

（显式：$\int_{a-\delta}^{a}\cos^{2}(\omega_nx)dx=\frac\delta2+\frac{\sin(2\omega_n\delta)}{4\omega_n}\le\delta$，因 $\omega_na=\pi n$。）

**定理 3.** 在本节设定下，对一切 $N\ge1$ 与**每个使 $\rho_M\le1$ 的** $M\ge1$
$$\Lambda_0^{(N)}\ \ge\ \Theta_1\big(1-\rho_M\big),\qquad \rho_M:=2c_2\Big(\sqrt{A_M}+\Theta_{M+1}^{-1/2}\Big)^{2}.$$
*证.* 取 $v\in E_N$ 偶、$\perp g_0$、$\lVert v\rVert=1$。由 `A-SECTOR-STRUCTURE`（$\mathsf T^{+}\succeq0$）与 $\tfrac12|P\rangle\langle P|\succeq0$，
$$\langle v,\mathsf M^{+,(N)}v\rangle\ \ge\ \sum_{n\ge1}\Theta_nv_n^{2}-c_2\langle v,\mathsf M_\ell v\rangle\ \ge\ S-2c_2\,m(v)$$
（$v_0=0$ 用在第一步；第二步用引理 3.1）。代入引理 3.2 并用 $S\ge\Theta_1$：
$$\langle v,\mathsf M^{+,(N)}v\rangle\ \ge\ S\Big(1-2c_2\big(\sqrt{A_M}+\Theta_{M+1}^{-1/2}\big)^{2}\Big)\ \ge\ \Theta_1(1-\rho_M)$$
末一步用 $S\ge\Theta_1$，它要求 $1-\rho_M\ge0$——**这正是 $\rho_M\le1$ 的限制所在，不可去**：$\rho_M>1$ 时不等号反向，从 $S\ge\Theta_1$ 只能得到与 $N$ 有关的 $\Theta_N(1-\rho_M)\to-\infty$。对 $v$ 取下确界即得。$\square$

> ⚠️ **复核者 audit_one 指出的缺口，已按上面的量词修正。** 另一条粗糙路线（$m(v)\le\lVert v\rVert^{2}=1$，给 $\Lambda_0\ge\Theta_1-2c_2$）只在 $\rho_M\ge2c_2/\Theta_1$ 时蕴含所声称的界，
> 故区间 $1<\rho_M<2c_2/\Theta_1$ 上两条路线都不覆盖。**承重内容不受影响**：§7.2 的 $M^{*}$ 取的是使界最大的 $M$，而界为正必有 $\rho_M<1$，阈值 $2.015289137$ 完全落在安全区；
> 只有表 7.2 最后一行（$\lambda^{2}=2.02$，$\rho_{M^{*}}=1.083$）落在空隙里，该行的数字**未被证明**（实测无违例），已在表内标注。

> 三点说明。**(1) $N$-一致**：$M$ 与 $N$ 无关，$v^{H}$ 在 $M\ge N$ 时为零，故界对一切 $N\ge1$ 成立，也界住无穷维的对应量。
> **(2) $\delta\to0$ 的极限正确**：$\delta=0$ 时 $A_M=0$、$\rho_M=2c_2/\Theta_{M+1}\to0$（$M\to\infty$），界 $\to\Theta_1$——恰是 `A-EVEN-SECOND-EIG-LB`。
> **(3) 为什么要 $\Theta_1>0$**：引理 3.2 用 $\Theta_n>0$ 做权重。$\Theta_{\rm arch}$ 的零点在 $t=6.289835988836903$，故 $\Theta_1>0\iff\lambda^{2}<e^{2\pi/6.2898\ldots}=2.715409\ldots$

**推论 3.3（条件 (a) 的窗口）.** 对一切 $N\ge1$：
- $1<\lambda^{2}\le2$：(a) 成立（`THM`）。此段无活跃原子，$\Lambda_0^{(N)}\ge\Theta_{\rm arch}(2\pi/L)$（`A-EVEN-SECOND-EIG-LB` 的证明本身就先界住压缩），而 `route-a/legacy/attempts/finite/n-uniform-window.md` 的初等链给 $\Theta_{\rm arch}(2\pi/L)\ge\Lambda_8(L)>U(L)\ge\tau_{00}\ge\epsilon_1^{(N)}$。
- $2<\lambda^{2}\le2.015289137$：(a) 成立（`THM-CA`）。定理 3 的界与 $N$-一致上界 $\epsilon_1^{(N)}\le\epsilon_1^{(1)}$（$E_1\subseteq E_N$；$\epsilon_1^{(1)}$ 由 `A-EVEN-BLOCK-CLOSED-FORM` 给闭式）比较，是**两条显式一元函数**的比较；本文件在两个引擎上按网格核（§7.2），**区间一致性未证**（新 `UNVER-NONDEG-INTERVAL`，与 `UNVER-EPS1-INTERVAL-UB` 同型）。

---

## 5. 定理 4：端点等价

**定理 4.** 固定 $N\ge1$。设 $[\lambda_0,\Lambda]\subset(1,\infty)$，且
**(a)** 对**每个** $\lambda\in[\lambda_0,\Lambda]$ 成立；**(锚点)** $\epsilon_1^{(N)}(\lambda_0)<\epsilon_2^{(N)}(\lambda_0)$。
把 $\xi_e$ 按 $\langle V_0,\xi_e\rangle>0$ 归一化（由 (3.1) 合法，且由 $\epsilon_1$ 的单性与矩阵元的连续性，$\lambda\mapsto\xi_e$ 连续，故 $\lambda\mapsto c(\lambda)$ 连续）。则

$$\text{A1★ 于 }[\lambda_0,\Lambda]\quad\Longleftrightarrow\quad c(\lambda)\ne0\ \ \forall\lambda\in[\lambda_0,\Lambda];$$

若**另设**符号锚点 $c(\lambda_0)>0$，则两者又等价于 $c(\lambda)>0\ \forall\lambda\in[\lambda_0,\Lambda]$。

*证.* **A1★(i)** 在整段由 (a) 免费得到（§1）。以下只看 (ii)。

($\Rightarrow$) 若 $\epsilon_1<\epsilon_2=\min\mathrm{Sp}\,\mathsf M^{-}$，则 $\epsilon_1\notin\mathrm{Sp}\,\mathsf M^{-}$，由推论 2.1 得 $c\ne0$。

($\Leftarrow$) 设 $c$ 在 $[\lambda_0,\Lambda]$ 上无零点。令 $G(\lambda):=\epsilon_2^{(N)}(\lambda)-\epsilon_1^{(N)}(\lambda)$，它连续（H6 ＋ Weyl）。$G(\lambda_0)>0$。
若 $G$ 在某点 $\le0$，令 $\lambda^{*}=\inf\{\lambda:G(\lambda)\le0\}$；则 $\lambda^{*}>\lambda_0$，$G>0$ 于 $[\lambda_0,\lambda^{*})$，且由连续性 $G(\lambda^{*})\le0$ 与 $G(\lambda^{*})\ge0$，故 $G(\lambda^{*})=0$，即 $\epsilon_1=\epsilon_2$ 于 $\lambda^{*}$。
由定理 2（(a) 在 $\lambda^{*}$ 成立）得 $c(\lambda^{*})=0$，与假设矛盾。故 $G>0$ 于整段。

(最后一个等价) $c$ 连续、无零点、$c(\lambda_0)>0$，故 $c>0$。$\square$

> ⚠️ **两处不可省，复核者 audit_one 各给了理由**。
> **(i) 锚点不可省**：反例见 §0——纯阿基米德族在 $\lambda^{2}\in[2.15,2.30]$ 上 (a) 处处成立、$c$ 处处不为零，而 A1★(ii) 处处为假（那一段的左端在交叉 $2.1076$ 之右）。
> 定理 4 的 ($\Leftarrow$) 用的是「第一次失败」论证，没有锚点就没有「第一次」。
> **(ii) 符号锚点 $c(\lambda_0)>0$ 在有限 $N$ 上尚未证**：`A-PLASTIC-WINDOW` 给的是**无穷维**算子基态的正性（实空间核定号 ⟹ 半群正性改进），
> 而定理 4 是**固定有限 $N$** 的陈述，$E_N$ 上的 Ritz 极小元不自动继承它——实测 $QW_\lambda^{N}$ 在 $V$ 基里的非对角元有正的（$\lambda^{2}\le1.5$、$N\le20$ 上最大正元 $\approx+0.226$），**有限 $N$ 的 Perron–Frobenius 不成立**。
> 实测：$\lambda^{2}\le1.8149$、$N=1,\dots,160$ 上 $c^{(N)}>0$ 且 $f_{\xi_e}$ 无节点。**登记为 `theorem_ninety_nine`。**
> ⟹ **无条件的部分是第一个等价（「$c$ 无零点」）；「$c>0$」那一版多一条 `NUM` 级前提。**

> ⭐⭐⭐ **与既有归约的比较**（本文件最该记住的一张表）：
>
> | 归约 | 前件 | 覆盖 | 前件的现状 |
> |---|---|---|---|
> | `A-POS-REDUCTION`（历史记录） | (POS-a)＋(POS-b)＋(POS-c)＋锚点＋连续性 | 区间上的 A1★ | (POS-b) 计划标为「硬（算术承重）」，Perron 型判据只到 $\lambda^{2}\le\rho^{2}$ |
> | `A-END-REDUCTION`（`route-a/legacy/attempts/finite/positivity-map.md`） | (END) | 把 (POS-b)$\wedge$(POS-c) 压成端点符号 | (END) 未证（`theorem_eighty_nine`） |
> | `A-CRITICAL-LOCUS`（`route-a/legacy/attempts/finite/critical-locus.md`） | (D+)＋(BETA) | 逐点的 A1★(ii)，只在 $2<\lambda^{2}\le3$ | (D+) 无证明路线，两侧都有失效轨迹 |
> | **定理 4（本文件）** | **(a)＋锚点＋连续性** | **区间上的 A1★（含 (i)）** | **(a) 是 `THM`／`THM-CA` 于 $\lambda^{2}\le2.0153$** |
>
> ⟹ **`theorem_eighty_two`（(POS-b) 的 Hopf 路线）与 `theorem_eighty_nine`（(END)）都不再承重。** 前者要证的条件已从归约中消失；
> 后者的唯一用途（`A-END-REDUCTION`）已被定理 4 取代，而定理 4 不经过 (POS-b)，也就不需要把它压成端点符号。

---

## 6. 定理 5：$c$ 的零点和与朴素拆分的发散

### 6.1 绝对收敛的表示

**定理 5.** 设 $N\ge1$，$\xi_e$ 为 $\mathsf M^{+,(N)}$ 的基态。记
$$\widehat{f_\eta}(z)=\frac{2\sin(za)}{\sqrt L}\sum_{|j|\le N}\frac1{z+\omega_j},\qquad
\widehat{f_{\xi_e}}(z)=\frac{2\sin(za)}{\sqrt L}\sum_{|j|\le N}\frac{\xi_{e,j}}{z+\omega_j}.$$
则（对全部非平凡零点 $\rho=\tfrac12+i\gamma_\rho$ 计重数求和，**绝对收敛**）
$$\boxed{\ \epsilon_1^{(N)}\;c\ =\ \sum_\rho\widehat{f_\eta}(\gamma_\rho)\,\widehat{f_{\xi_e}}(\gamma_\rho)\ }$$

*证.* 由命题 Z（`A-BETA-ZERO-SUM`，无条件）$\tau_{ij}=\sum_\rho u_i(\gamma_\rho)u_j(\gamma_\rho)$，$u_i(\gamma)=\frac{2\sin(\gamma a)}{\sqrt L(\gamma+\omega_i)}$，且该和绝对收敛。于是对任意实系数向量 $u,v$
$$u^{\mathsf T}\tau v=\sum_{i,j}u_iv_j\sum_\rho u_i(\gamma)u_j(\gamma)=\sum_\rho\Big(\sum_iu_iu_i(\gamma)\Big)\Big(\sum_jv_ju_j(\gamma)\Big)=\sum_\rho\widehat{f_u}(\gamma_\rho)\widehat{f_v}(\gamma_\rho),$$
换序合法是因为 $i,j$ 的和是有限的。取 $u=\eta$（$\eta_j\equiv1$）、$v=\xi_e$，左端 $=\langle\eta,\tau\xi_e\rangle=\epsilon_1^{(N)}\langle\eta,\xi_e\rangle=\epsilon_1^{(N)}c$。
绝对收敛的量化：$|z|\ge2\omega_N$ 时 $\big|\sum_j(z+\omega_j)^{-1}\big|\le\frac{2(2N+1)}{|z|}$，$\big|\sum_j\xi_{e,j}(z+\omega_j)^{-1}\big|\le\frac{2\sqrt{2N+1}}{|z|}$，故
$|\widehat{f_\eta}\widehat{f_{\xi_e}}|\le\frac{16(2N+1)^{3/2}}{L\,|z|^{2}}$，而 $\sum_\rho|\gamma_\rho|^{-2}<\infty$。$\square$

**尾律.** 由零点密度 $\tfrac1{2\pi}\log\tfrac t{2\pi}$ 与 $\sin^{2}$ 的均值 $\tfrac12$，截断到 $|\gamma|\le T$ 的尾是
$$\frac{2(2N+1)\,c}{\pi L}\cdot\frac{\log\frac{T}{2\pi}+1}{T}\;(1+o(1))\qquad(T\to\infty),$$
即 $O(\log T/T)$——与 `route-a/legacy/attempts/zeros/explicit-formula-interface.md` 对零点和作证书的判断一致（太慢）。§7.3 的数值把这条尾律核到 $10^{-6}$–$10^{-2}$。

### 6.2 朴素拆分发散

预备件 §2.4 提出的入口是：由 S2（`A-INTERTWINING`）$c\,G(\epsilon_1)=-\langle\beta,D\xi_e\rangle$，再把命题 Z 用于**奇**向量 $D\xi_e$。本节判定这条路。

**命题 5.1.** $\widehat{f_{D\xi_e}}(z)=\frac{L}{2\pi}\big[2f_{\xi_e}(a)\sin(za)-z\,\widehat{f_{\xi_e}}(z)\big]=O(|z|^{-2})$，故命题 Z 对 $D\xi_e$ 的零点和**绝对收敛**；
但把它按方括号内两项**拆开**，两个子和**各自发散**。
*证.* 第一式：$f_{D\xi_e}=\frac{L}{2\pi i}f_{\xi_e}'$，分部积分 $\widehat{f'}(z)=2if(a)\sin(za)-iz\widehat f(z)$（只用 $f_{\xi_e}\in C^{1}(I)$）。
引理 1(ii)（$f'_{\xi_e}(\pm a)=0$）用在另一处：它保证 $D\xi_e$ 的零延拓连续，从而命题 Z 对 $D\xi_e$ 可用。（⚠️ 复核者 audit_one 指出原稿把它挂在分部积分上，位置错。）
衰减：偶性给 $\sum_j\xi_{e,j}\omega_j=0$，故 $\sum_j\xi_{e,j}(z+\omega_j)^{-1}=c/z+0\cdot z^{-2}+O(|z|^{-3})$（$1/z^{2}$ 项**缺席**）。
代入后方括号内两项**各自是 $O(1)$ 的有界振荡**，其 $O(1)$ 首项精确抵消，余 $O(|z|^{-2})$。
（⚠️ 复核者 audit_one 更正：此前写「两项的 $O(|z|^{-1})$ 首项抵消」，量级记错——两项各自并不衰减；数值：$z=13337$ 处两项为 $+5.8808\times10^{-4}$ 与 $-5.8807\times10^{-4}$，和 $6.8\times10^{-9}$，乘 $z^{2}$ 保持 $O(1)$。）
发散：第一项给 $\sum_\rho\sin^{2}(\gamma_\rho a)$。由 Landau 公式（H7）$\sum_{0<\gamma\le T}\lambda^{2i\gamma}=-\frac{T}{2\pi}\frac{\Lambda(\lambda^{2})}{\lambda}+O(\log T)$，故
$$\sum_{0<\gamma_\rho\le T}\sin^{2}(\gamma_\rho a)=\tfrac12N(T)+\frac{T}{4\pi}\frac{\Lambda(\lambda^{2})}{\lambda}+O(\log T)\ \longrightarrow\ \infty,$$
因 $N(T)\sim\frac T{2\pi}\log\frac T{2\pi}$。第二项之和因此也发散（两者之差收敛）。$\square$

> ⟹ **历史记录 NEXT 第 1 条的入口要改写**：可用的是**整只**零点和（定理 5），不是「把 $c$ 摘出来」的拆分。
> 有意思的是，发散的**主项 $\tfrac12N(T)$ 是算术盲的**（只用计数函数），而**次项恰好带 $\Lambda(\lambda^{2})/\lambda$**——
> 即：把 $c$ 从零点侧摘出来的那一步，正好撞在「素数权重」这一项上。这与 `A-COMPLETENESS-OBSTRUCTION` 的读法一致。

### 6.3 诚实记账：定理 5 不给出 $\operatorname{sgn}c$

定理 5 给的是 $\operatorname{sgn}(\epsilon_1^{(N)}c)$。要从它读出 $\operatorname{sgn}c$ 必须知道 $\operatorname{sgn}\epsilon_1^{(N)}$，
而 $\epsilon_1$ 的符号是语料五轮从未触碰的对象（`ANTI-DIRECT-RHHARD` 邻域；且在 Beurling 控制对象上 $\epsilon_1<0$ 确实发生，见 §7.4 的 $\lambda^{2}=2.6$ 行）。
⛔ **因此定理 5 是一条表示，不是一条路线**；它的价值是把 $c$ 放进了显式公式的字典，M6 若要用它，必须先说明怎么处理 $\epsilon_1$ 的符号。

---

## 7. 数值核（双引擎；不承重）

引擎 B：float64，$e_n$ 基正交化后压到扇区（`route-a/legacy/attempts/finite/recheck--engine-b.py`）。
第二引擎：arb 200 位的扇区块闭式 ＋ mpmath 50 位特征系统与特殊函数（`route-a/legacy/attempts/finite/endpoint-criterion--m5-arb.py`），与引擎 B 在**表示**（闭式 vs 数值积分）与**实现**上都独立。

### 7.1 定理 2 的量（引擎 B，$N=40$）

| $\lambda^{2}$ | $\epsilon_1$ | $\Lambda_0$ | $\lambda_2^{+}$ | $\langle V_0,\xi_e\rangle$ | $c$ | 间隙 | (a) |
|---|---|---|---|---|---|---|---|
| 1.5 | $9.0329\text{e-}2$ | $1.0858$ | $1.1460$ | $+0.95954$ | $+2.7773\text{e-}1$ | $+5.3502\text{e-}1$ | 真 |
| 2.0 | $1.3327\text{e-}3$ | $5.4924\text{e-}1$ | $6.6084\text{e-}1$ | $+0.89153$ | $+5.6768\text{e-}2$ | $+7.6104\text{e-}2$ | 真 |
| 2.003883 | $1.2928\text{e-}3$ | $5.4557\text{e-}1$ | $6.5791\text{e-}1$ | $+0.89075$ | $+5.8298\text{e-}2$ | $+7.3259\text{e-}2$ | 真 |
| 2.5 | $1.0389\text{e-}5$ | $5.3012\text{e-}2$ | $7.6704\text{e-}2$ | $+0.81884$ | $+9.3111\text{e-}3$ | $+1.8167\text{e-}3$ | 真 |
| 3.0 | $5.7574\text{e-}8$ | $9.6754\text{e-}4$ | $1.4758\text{e-}3$ | $+0.76740$ | $+8.3881\text{e-}4$ | $+1.7020\text{e-}5$ | 真 |
| 4.5 | $2.6249\text{e-}15$ | $7.3233\text{e-}10$ | $1.1280\text{e-}9$ | $+0.67954$ | $+3.5326\text{e-}7$ | $+3.0451\text{e-}12$ | 真 |

⭐ **(a) 的余量 $\Lambda_0/\epsilon_1$ 从 $12$（$\lambda^{2}=1.5$）升到 $\gtrsim10^{4}$（$\lambda^{2}=3$，arb 复核：$1.5\times10^{4}$）**——(a) 是一条**越往上越松**的条件，与 (POS-b) 恰好相反。
⚠️ **$\lambda^{2}\ge3.5$ 的 $\epsilon_1$ 列已在 float64 分辨率之下**（$\lVert QW\rVert=O(1)$ 而 $\epsilon_1\lesssim10^{-10}$）：复核者独立重跑 $\lambda^{2}=4.5$ 得 $4.20\times10^{-15}$ 而非 $2.62\times10^{-15}$（同行其余各列逐位复现），故**那三行的 $\Lambda_0/\epsilon_1$ 不可复现，不得引用**；arb 第二引擎本文件只覆盖到 $\lambda^{2}\le3$。
$\Lambda_0^{(N)}$ 对 $N$ 单调下降并收敛（$\lambda^{2}=2.003883$：$N=1,2,5,10,20,40,80,160$ 给 $0.606012,0.563831,0.549674,0.546718,0.545809,0.545573,0.545528,0.545514$）。
**第二引擎**（arb，$N=20$）：$\lambda^{2}=2.003883$ 处 $\epsilon_1=0.001299516251340188$、$\Lambda_0=0.5458087711800459$、$\lambda_2^{+}=0.6581523637376506$，与引擎 B 逐位相同。

### 7.2 定理 3 的界与推论 3.3 的阈值

| $\lambda^{2}$ | $\delta$ | $\Theta_1$ | $M^{*}$ | $\rho_{M^{*}}$ | 界 $\Theta_1(1-\rho)$ | $\epsilon_1^{(1)}$ | 真 $\Lambda_0^{(40)}$ |
|---|---|---|---|---|---|---|---|
| 2.0001 | $5.00\text{e-}5$ | $0.365933$ | 261 | $0.247223$ | $+0.2754658$ | $0.0075372$ | $0.549145$ |
| 2.001 | $5.00\text{e-}4$ | $0.365283$ | 56 | $0.407829$ | $+0.2163101$ | $0.0074858$ | $0.548307$ |
| **2.003883** | $1.94\text{e-}3$ | $0.363208$ | 25 | $0.603622$ | $\mathbf{+0.1439673}$ | $0.0073243$ | $0.545573$ |
| 2.01 | $4.99\text{e-}3$ | $0.358828$ | 16 | $0.836307$ | $+0.0587375$ | $0.0069963$ | $0.539445$ |
| 2.015 | $7.47\text{e-}3$ | $0.355272$ | 15 | $0.973925$ | $+0.0092635$ | $0.0067424$ | $0.534058$ |
| 2.02 ⚠️ | $9.95\text{e-}3$ | $0.351737$ | 24 | $\mathbf{1.083093}$ | $(-0.0292269)$ | $0.0065004$ | $0.528282$ |

⚠️ **最后一行 $\rho_{M^{*}}>1$，落在定理 3 的量词之外**（见 §4 的按语）：该行括号里的数**未被证明**，只作走势参考；实测无违例。承重的阈值行 $\rho_{M^{*}}<1$，均在定理覆盖内。

**阈值**（界 $=\epsilon_1^{(1)}$）：$\lambda^{2}=2.015289137$。**第二引擎**（mpmath 50 位，独立求值 $\Theta_{\rm arch}$）：在该点界 $=0.00672808851484$、$\epsilon_1^{(1)}=0.006728087920365563$，差 $5.9\times10^{-10}$；
$\lambda^{2}=2.003883$ 处界 $=0.143967344813$ 与引擎 B 逐位相同。**在 F2 的薄片 $(2,\,2.003883]$ 上余量是 $19.7$ 倍。**

### 7.3 定理 5 的零点和

零点表：`route-a/legacy/attempts/zeros/explicit-formula--zeros.out.txt` 的前 $10^{5}$ 个零点（$T=74920.827$；`UNVER-LIT-ZERO-TABLE` 未与 Odlyzko／LMFDB 逐位对照）。

| $\lambda^{2}$ | $N$ | 目标 $\epsilon_1c$ | 部分和 $|\gamma|\le T$ | 解析尾 | 部分和＋尾 | 相对偏差 |
|---|---|---|---|---|---|---|
| 1.8 | 2 | $+3.7018795\text{e-}3$ | $+3.4808631\text{e-}3$ | $+2.2102\text{e-}4$ | $+3.7018836\text{e-}3$ | $+1.1\times10^{-6}$ |
| 2.0 | 1 | $+1.5851571\text{e-}3$ | $+1.5010955\text{e-}3$ | $+8.0272\text{e-}5$ | $+1.5813673\text{e-}3$ | $-2.4\times10^{-3}$ |
| 2.0 | 2 | $+4.6390633\text{e-}4$ | $+3.6284421\text{e-}4$ | $+9.6506\text{e-}5$ | $+4.5935008\text{e-}4$ | $-9.8\times10^{-3}$ |
| 2.5 | 1 | $+3.4309845\text{e-}6$ | $-4.6477393\text{e-}6$ | $+8.0787\text{e-}6$ | $+3.4309651\text{e-}6$ | $-5.7\times10^{-6}$ |
| 2.5 | 2 | $+7.7926267\text{e-}7$ | $-9.2063605\text{e-}6$ | $+9.9856\text{e-}6$ | $+7.7923872\text{e-}7$ | $-3.1\times10^{-5}$ |
| 3.0 | 1 | $+3.0048830\text{e-}5$ | $+1.4172480\text{e-}5$ | $+1.4963\text{e-}5$ | $+2.9135030\text{e-}5$ | $-3.0\times10^{-2}$ |

截断律核对（$\lambda^{2}=2$，$N=1$）：$T=10^{4},3\times10^{4},5\times10^{4},7.4\times10^{4}$ 的相对偏差为
$-1.79\times10^{-2},-5.97\times10^{-3},-3.58\times10^{-3},-2.42\times10^{-3}$——与 $O(\log T/T)$ 相符。
⚠️ **部分和在 $\lambda^{2}=2.5$ 处是负的而目标是正的**：$10^{5}$ 个零点远不够；这条和只作表示，不作证书（`route-a/legacy/attempts/zeros/explicit-formula-interface.md` 的判断维持）。

### 7.4 `Q-CONTROL`：控制对象（引擎 B，$N=40$）

| 对象 | $\lambda^{2}$ | (a) | $c$ | 间隙 | 符号相符 | A1★(ii) |
|---|---|---|---|---|---|---|
| 真素数 | 2.0 / 2.5 / 3.0 | 真 | $+5.68\text{e-}2$ / $+9.31\text{e-}3$ / $+8.39\text{e-}4$ | $+7.61\text{e-}2$ / $+1.82\text{e-}3$ / $+1.70\text{e-}5$ | 是 | 真 |
| 纯阿基米德 | 2.05 | 真 | $+3.0714\text{e-}2$ | $+3.9750\text{e-}2$ | 是 | 真 |
| 纯阿基米德 | 2.10 | 真 | $+4.0870\text{e-}3$ | $+5.1101\text{e-}3$ | 是 | 真 |
| 纯阿基米德 | **2.1076** | 真 | $\mathbf{-3.6315\text{e-}6}$ | $\mathbf{-4.5172\text{e-}6}$ | 是 | 假 |
| 纯阿基米德 | 2.15 / 2.30 | 真 | $-2.30\text{e-}2$ / $-1.05\text{e-}1$ | $-2.78\text{e-}2$ / $-1.16\text{e-}1$ | 是 | 假 |
| Beurling $\ell=\log2.2$ | 2.25 / 2.30 / 2.60 | 真 | $-9.80\text{e-}2$ / $-1.39\text{e-}1$ / $-4.05\text{e-}1$ | $-7.92\text{e-}2$ / $-9.10\text{e-}2$ / $-8.13\text{e-}2$ | 是 | 假 |
| 权 $0.9c_2$ 于 $\log2$ | 2.5 | 真 | $-4.159\text{e-}2$ | $-1.202\text{e-}2$ | 是 | 假 |
| 权 $1.1c_2$ 于 $\log2$ | 2.5 | 真 | $+1.485\text{e-}1$ | $+1.617\text{e-}2$ | 是 | 真 |

**13/13 逐点相符**，包括交叉点两侧 $10^{-6}$ 量级的符号（$\lambda^{2}=2.1076$）。
⚠️ **这是实测，不是定理 4 的推论**：定理 4 给的是区间陈述；逐点的 $\operatorname{sgn}c=\operatorname{sgn}(\epsilon_2-\epsilon_1)$ 由引理 S 等价于 $b_1/d<0$，而本文件没有证任何关于 $b_1,d$ 符号的东西（那正是 `A-CRITICAL-LOCUS` 的前件 (D+)∧(BETA)）。
⚠️ $\lambda^{2}=2.6$ 的 Beurling 行上 $\epsilon_1<0$——(a) 仍真（它是比较，不是正性），但这提醒：**$\epsilon_1$ 的符号在控制对象上确实会翻**（呼应 §6.3）。

---

## 8. 簿记修正（承预备件 F2、F3、F7）

**F7（归一化）——本文件自动解决.** 定理 2 的 (3.1) 证明了 $\langle V_0,\xi_e\rangle\ne0$（在 (a) 下），于是
$$\textbf{规范}:\quad \langle V_0,\xi_e\rangle>0,\qquad \phi_o\ge0\ \text{于}\ (0,a)$$
是**由定理保证合法**的唯一自然选择，本文件全部符号陈述都在它之下。⟹ 建议把它写进 `A-SIGN-FORMULA` 与 `A-CRITICAL-LOCUS` 的 `hyp`。
（`A-SIGN-FORMULA` 的 `concl` 用的是 $c>0$ 规范——在那套规范下 (D+) 与 A1★(ii) 互为改写，`A-CRITICAL-LOCUS` 会退化为同义反复；本文件的规范没有这个问题，因为 $\langle V_0,\xi_e\rangle$ 与 $c$ 是两个不同的泛函。）

**F2（窗口越界）.**
- **(i) 侧**：由推论 3.3，A1★(i) 于 $1<\lambda^{2}\le2$ 为 `THM`（`route-a/legacy/attempts/finite/n-uniform-window.md` 的链，辖域正确）、于 $2<\lambda^{2}\le2.015289137$ 为 `THM-CA`（定理 3 ＋ `UNVER-NONDEG-INTERVAL`）。
  `route-a/legacy/attempts/finite/n-uniform-window.md` 前台八处写的 $2.180451$ 是**一元不等式 $U(L)<\Lambda_8(L)$ 的闭合阈值**，不是 A1★(i) 的窗口。
- **(ii) 侧**：按预备件的默认处置，`A-STAR-ANALYTIC-WINDOW` 的合成窗口收缩到 $\lambda^{2}\le2$（它的 (ii) 侧输入定理 I／定理 K 的 `hyp` 都写明「no active atom」，而 $2.003883$ 处裕量已为零，$O(2c_2)$ 的原子冲击无法被吸收——复核意见，本文件接受）。
- ⟹ 本文件在 `records/audit_thirty/records.jsonl` 给 `A-STAR-ANALYTIC-WINDOW`、`A-EVEN-SECOND-EIG-LB` 加 scope 注记（见 §10）。

**F3（控制对象的辖域）.** `A-CRITICAL-LOCUS`／`A-POS-MAP-NUM` 的 `note` 写「每一个控制对象，零违例」，其扫描上限是 $\lambda^{2}\le3$；
预备件在 $\lambda^{2}\gtrsim3.3$ 的单原子对象上测到 (D+) 失效。⟹ 加辖域限定（见 §10）。

---

## 8.5 三名复核者

按语料纪律「正面结论按更高标准复核」，本文件的五条定理送两名**不知道本文件结论**的独立复核者（第三名的职能——外推——由 §9 的「方法天花板」与 `Q-CONTROL` 承担）。

**audit_one（严格性线）**：对抗式复核五条证明，并在型 (5.2) 参数空间（$3\times3$／$5\times5$／$7\times7$）沿随机线段二分出 **4466 个 $\epsilon_1=\epsilon_2$ 的交叉点**做反例搜索。结果分成干净的两支：
(a) 成立的 1972 个点上 $\max|c|=5.1\times10^{-13}$（即 $c=0$，定理 2 的结论）；(a) 失效的 2494 个点上 $\max|b_1|=3.3\times10^{-14}$ 且 $\xi_{e,0}=0$——**全部落在证明里被 (a) 排除的那一支**。**定理 2 判成立。**
audit_one 另给出五处更正，全部采纳：① 第 2 步的符号笔误（$-b_1\eta\to+b_1\eta$）；② 第 3 步可以完全绕开函数侧（取第 $0$ 个坐标一行即可），已改为主证明；
③ **定理 3 的量词必须加 $\rho_M\le1$**（$\rho_M>1$ 时 $S\ge\Theta_1$ 的那一步反向），表 7.2 末行随之标注为未证；
④ **§0 的方框漏了锚点**，并给出反例（纯阿基米德 $\lambda^{2}\in[2.15,2.30]$：(a) 成立、$c\ne0$、A1★(ii) 却处处为假）——已改；
⑤ 命题 5.1 的「$O(|z|^{-1})$ 首项」量级记错，应为「$O(1)$ 首项抵消、$1/z$ 项因偶性缺席」。
audit_one 还判出 $c(\lambda_0)>0$ 在**有限 $N$** 上没有证明（`A-PLASTIC-WINDOW` 是无穷维结论，且 $QW^N_\lambda$ 在 $V$ 基里有正的非对角元，故有限 $N$ 的 Perron–Frobenius 不成立）——已列为定理 4 的显式前提并登记 `theorem_ninety_nine`。
以及：§7.1 的 $\lambda^{2}\ge3.5$ 三行 $\epsilon_1$ 在 float64 分辨率之下（$\lambda^{2}=4.5$ 独立重跑得 $4.20\times10^{-15}$ 而非 $2.62\times10^{-15}$），口号数字已相应下调并加注。

**audit_two（簿记线）**：八条新记录的状态传播**无违反**（`A-ENDPOINT-EQUIVALENCE` 标 `THM` 而 `dep` 含 `THM-CA` 记录合法——(a) 与锚点确是蕴含式的前件，`hyp` 与 `dep` 的区分用得准）；
日志格式合规，IMPACT 与索引实际改动 **18/18 逐条吻合**；五个校验器全过，生成物与仓库副本逐字节相同，歧义类清零。
audit_two 判出的主要缺陷是**同一个形状**：F2 的窗口收缩只落到了 `note` 上，而 `records/audit_thirty/by-route.md` 只输出 `name`——「反向索引正在逐字广告一个已被判定越界的窗口」。
本文件已按其优先级清单修补：`A-STAR-ANALYTIC-WINDOW` 的 `name`／`concl`／`hyp`、`CCM25-GAP1` 的 `route-a/legacy/attempts/finite/n-uniform-window.md` 段、A1 卡片 11(a)(d)、`attempts/README` `route-a/legacy/attempts/finite/n-uniform-window.md` 行、取向文件 §14.1／§14.4、`route-a/legacy/attempts/finite/n-uniform-window.md` 文件顶部的更正横幅、`theorem_eighty_nine` 与 `A-END-REDUCTION` 的 `hyp` 对齐、`UNVER-EPS1-INTERVAL-UB` 的「唯一缺口」评级、以及给 `A-POSB-KERNEL-CRITERION` 那条未登记的 $\rho^{2}$ 阈值补 `UNVER-KERNEL-THRESHOLD`。
audit_two 另指出「**消解**」是语料史上第一种「因无人依赖而结案」的处置（此前 43 条结案行全是「核实了真值」），已在 `U` 表里写明判据。

## 9. 评估（M5 验收）

计划 §5 的 M5：「(POS-c) 与转移：Hopf 引理；有限 $N$ 转移；引理 U」；预备件 §3.2 的 M5′：M5.0 簿记、M5.1 角窗下界、M5.2 (END)、M5.3 零点和、M5.4 转移。

| 项 | 结果 |
|---|---|
| M5.0 簿记（F2／F3／F7） | ✅ 完成（§8、§10） |
| M5.1 带活跃原子的 $N$-一致下界 | ✅ **达成并超出**：定理 3 不只补上 F2 的薄片（余量 $19.7$ 倍），还把 (a) 推到 $2.015289$ |
| M5.2 (END) 的证明（`theorem_eighty_nine`） | ⭕ **不再需要**——定理 4 的归约不经过 (POS-b)，(END) 的唯一用途随之消失。`theorem_eighty_nine` 降为「非承重」 |
| M5.3 $c$ 的零点和与收敛判定 | ✅ **达成**：定理 5（绝对收敛）＋命题 5.1（朴素拆分发散，且发散的次项带 $\Lambda(\lambda^{2})/\lambda$）；并给出 §6.3 的诚实记账 |
| M5.4 有限 $N$ 转移（`UNVER-CONTINUUM-COUNTERPART`） | ❌ **未动**（优先级低于端点符号；A1★ 本身是有限 $N$ 陈述） |
| 计划的「Hopf 引理」 | ⭕ **作废**：预备件 F1 给了结构理由，本文件给了替代品——不需要任何正性结构 |
| 计划的「引理 U」 | ⭕ 早在 M1 交付（`A-RITZ-CONVERGENCE`） |

**M5 判为达成。** 三条原定子项里一条完成（M5.3）、一条超额完成（M5.1）、一条被**消解**（M5.2）；另加两条计划外的主结果（定理 2、定理 4）。

**本文件最有价值的三条**：

1. ⭐⭐⭐ **「不变号」只在一处被用到，而那一处只需要「积分不为零」。** 历史记录定理 X 的矛盾是
   「$\xi_e$ 定号 vs $\phi_o'$ 变号」；但 $\phi_o'$ 变号的**唯一来源**是 $\int_0^a\phi_o'=0$，所以把矛盾提到
   $\langle V_0,\xi_e\rangle\ne0$ 这一层，条件立刻从「硬（算术承重）」变成「软（非退化）」。
   ⟹ **可迁移的教训：反证法里用到的条件，要提到它实际被用到的那一层，不要多要一分。**
2. ⭐⭐ **非退化条件恰好是既有引理已经证明的东西。** `A-EVEN-SECOND-EIG-LB` 的证明先界住压缩 $\Lambda_0$，
   再用 Cauchy 交错退到 $\lambda_2^{+}$——**退这一步是免费送掉的信息**。把它捡回来就得到 (a)。
   ⟹ **读既有证明时要问：它证到的比它陈述的多多少？**
3. ⭐ **角窗浓缩：把「原子作用在宽度 $\delta$ 的角窗内」这条支集信息换成一条初等不等式。** `route-a/legacy/attempts/finite/critical-locus.md` 判定
   傅里叶符号路线看不见支集约束、实空间角窗界差 $18$ 倍且符号相反——那是对 $\epsilon_2$ 说的；
   对 $\Lambda_0$（一个 $O(1)$ 量）同一条界绰绰有余。⟹ **同一件工具对指数小量没用，对 $O(1)$ 量可能刚好够。**

**方法天花板（诚实记账）.** 定理 4 是一条**等价**，不是一条窗口。它把 A1★ 换成 $c>0$，而 $c>0$ 的证明必须是算术的
（`A-COMPLETENESS-OBSTRUCTION`：$c$ 在控制对象上确实过零）。本文件**没有**、也不可能给出算术盲的 $c>0$。
(a) 的可证范围止于 $\lambda^{2}\approx2.0153$（定理 3 的 $\rho_M\to1$），而实测 (a) 的余量一路增长到 $10^{5}$ 倍——
**(a) 不是障碍，只是尚未被证到的软事实**；M6 若要把定理 4 用到大 $\lambda$，第一件事是把 (a) 的证明推上去，而那是一个**非退化**问题，不是算术问题。

---

