---
rev: 10
route: A
area: finite
records: [A-CRITICAL-CURVE-PERT, A-CRITICAL-LOCATION, A-CRITICAL-LOCUS, A-L2-UNREACHABLE, A-WEIGHT-AFFINE, UNVER-LOCATION-WINDOW-TWO-ATOMS]
supersedes: []
outcome: [ADVANCE, REFUTED]
summary: 单原子区 $2<\lambda^{2}\le3$ 的临界轨迹：沿 von Mangoldt 曲线移动单原子，允许集是区间且向 $\log2$ 塌缩，真素数以指数小余量停在里面（`A-CRITICAL-LOCATION`）；该区 A1★(ii) $\iff\xi_e(a)>0$（`A-CRITICAL-LOCUS`，前件 `UNVER-DPLUS-BETA`）；$QW_\lambda(\Lambda)=QW_\lambda(0)-\frac{\Lambda}{\sqrt2}\mathsf M_{\log2}$ 精确（`A-WEIGHT-AFFINE`）；权重微扰重现临界权（`A-CRITICAL-CURVE-PERT`）。判否：符号路线达不到 $L^{2}$ 层的验收（`A-L2-UNREACHABLE`）。两原子区的位置窗口未测（`UNVER-LOCATION-WINDOW-TWO-ATOMS`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：单原子权重仿射族、角窗支撑、权重微扰的前三阶系数、位置允许区间与临界余量表；M1 的 (D+)/(BETA) 条件性端点符号判据。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（M4，L2 层）：单原子区 $2<\lambda^{2}\le3$ 的临界轨迹——临界性是**位置**的，不只是权重的

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-CRITICAL-CURVE-PERT` `NUM`
> - `A-CRITICAL-LOCATION` `NUM`
> - `A-CRITICAL-LOCUS` `THM-COND`；前提 `UNVER-DPLUS-BETA` `OPEN`
> - `A-L2-UNREACHABLE` `NUM`
> - `A-WEIGHT-AFFINE` `THM`
> - `UNVER-LOCATION-WINDOW-TWO-ATOMS` `OPEN`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-ARITHMETIC-DEPENDENT` `THM-CA`（正文标作 `NUM`）
> - `A-COMPLETENESS-OBSTRUCTION` `THM-CA`（正文标作 `NUM`）
> - `UNVER-EPS1-INTERVAL-UB` `CLOSED`，由 `A-EPS1-INTERVAL-CA` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - 正文（含表格与列表）中为下列记录所标的状态：这些记录的现行状态与正文所标不同，以此为准：`A-COMPLETENESS-OBSTRUCTION` `THM-CA`（正文写作 `NUM`）。
> - §0 结论表「C1 测试」一行的「任何权重都不能修复」与 §4.4 末段的「任何权重都不行」：§4.3 的表只扫了权重 $w\in(0,3]$（「$w\in(0,3]$ 全域 $c<0$」），所以结论是「在 $w\in(0,3]$ 内没有权重能修复」，而且只是数值；`route-a/legacy/attempts/finite/certificate-audit.md` 已把这一句列为数值。

**目标** A1（`CCM25-GAP1`）｜ **计划** `route-a/legacy/attempts/object/type52-sign-formula-plan.md` §5 的 **M4（L2 层）**
**前置** `route-a/legacy/attempts/finite/n-uniform-window.md`（历史记录，M3）、`route-a/legacy/attempts/finite/positivity-map.md`（历史记录，M2）
**脚本** `route-a/legacy/attempts/finite/critical-locus--m4.py`、`route-a/legacy/attempts/finite/critical-locus--m4-locus.py`、`route-a/legacy/attempts/finite/critical-locus--m4-arb.py`

---

## 0. 结论

M4 的验收有两项：**(a)** A1★ 于 $\lambda^{2}\le3$ 为 `THM`（不引用证书，常数可手核）；**(b)** 临界曲线的解析重现；外加 **C1 测试**（同一证明对 Beurling 权重必须在临界权重处失效）。

| 验收项 | 结果 |
|---|---|
| (a) A1★ 于 $\lambda^{2}\le3$ 为 `THM` | ❌ **判定为本方法族不可达**，并给出两条独立的定量理由（§5）。原则性理由是语料自己的 `A-COMPLETENESS-OBSTRUCTION` 推论 33.2；实操理由是 `route-a/legacy/attempts/finite/n-uniform-window.md` 的界在 $\lambda^{2}\approx2.004$ 处耗尽 |
| (b) 临界曲线的解析重现 | ✅ **达成并超出**：权重微扰在起点区把 $w^{*}$ 重现到 $0.00\%/0.20\%/1.46\%/6.73\%$（三阶，$\lambda^{2}=2.12/2.15/2.2/2.3$）；并且发现临界性的**位置形式**（§4），它比权重形式更锐 |
| C1 测试 | ✅ **通过，且强于要求**：对 $\ell=\log2.1,\log2.2,\log2.37,\log2.6$ 的 Beurling 原子，$c<0$ 且 A1★(ii) 为假——**任何权重都不能修复**，因为位置就是错的 |

**本文件三条主要结果**：

1. ⭐⭐ **恒等式（定理 M1，`THM`）**：在单原子区 $2<\lambda^{2}\le3$ 上，**若** (D+)、(BETA) 成立（二者是蕴含式的前件，数值支持见 `A-POS-MAP-NUM`），**则** A1★(ii) $\iff\xi_e(a)>0$。数值上两种求法的临界权重差 $\le3.5\times10^{-13}$。⟹ **M4 的两项验收是同一个对象**：临界曲线就是偶基态端点值的零集。
2. ⭐⭐ **仿射结构（定理 M2）** $QW_\lambda(\Lambda)=QW_\lambda(0)-\frac{\Lambda}{\sqrt2}\mathsf M_{\log2}$ 是**精确的一次族**，且 $2<\lambda^{2}<4$ 时 $\mathsf M_\ell$ 支在宽度 $\delta=\log(\lambda^{2}/2)$ 的角窗内。于是 $c(\lambda,\Lambda)$ 实解析，临界集是一条解析函数的零集；权重微扰是**收敛的**展开，不是形式的。
3. ⭐⭐⭐ **临界性的位置形式（新）**：沿 von Mangoldt 曲线 $\ell\mapsto(\ell,\ \ell e^{-\ell/2})$，允许的原子位置构成一个区间 $(\ell^{*}_-,\ell^{*}_+)$，而
   $$\ell^{*}_+(\lambda^{2})-\log2\ =\ 2.5\times10^{-2},\ 6.5\times10^{-3},\ 1.2\times10^{-3},\ 1.6\times10^{-4},\ \mathbf{1.0\times10^{-5}}\quad(\lambda^{2}=2.15,2.3,2.5,2.7,3.0),$$
   窗口宽度同时由 $0.623$ 收缩到 $0.074$。**真素数 $2$ 以指数小的余量停在窗口内**——这是「算术恰为临界」迄今最锐的形式，且它说明承重的是原子的**位置**，不是权重。

**另**：`theorem_eighty_seven` 结清——有限 $N$ 的 $w^{*}$ 按 $1/N$ 收敛，从 $N=160,320$ 做 Richardson 得 $0.71977/0.90487/0.98763$，与 `A-CRITICAL-WEIGHT` 记的连续值 $0.720/0.905/0.988$ 相符到 $3$–$4$ 位；差异是截断效应，不是矛盾。并给出纯阿基米德起点的连续值 $\lambda_c^{2}=2.101120$（语料记的 $2.107593$ 是 $N=40$ 的值）。

---

## CLAIM / HYP / DEP

```
CLAIM  C1 (Thm M1)  On 2 < lambda^2 <= 3, IF (D+) d>0 and (BETA) b1<0, THEN A1*(ii) <=> xi_e(a) > 0.
                    (D+),(BETA) are ANTECEDENTS of the implication, not imported facts.
CLAIM  C2 (Thm M2)  QW_lambda(Lambda) = QW_lambda(0) - (Lambda/sqrt2) M_{log2} EXACTLY, with
                    M_ell = S_ell + S_ell^*, and for 2<lambda^2<4 the operator M_ell is supported in the
                    corner window of width delta = log(lambda^2/2).  Hence c(lambda,Lambda) is real-analytic.
CLAIM  C3 (NUM)     the critical curve w*(lambda^2), its 1/N law and Richardson limit  [resolves theorem_eighty_seven]
CLAIM  C4 (NUM)     perturbation in the weight reproduces w* to 1.46% (3rd order) at lambda^2 = 2.2
CLAIM  C5 (NUM)     the LOCATION window (ell*_-, ell*_+) collapses onto log 2; margin 1.0e-5 at lambda^2=3
CLAIM  C6 (verdict) M4(a) is unreachable by inequality chains: `A-COMPLETENESS-OBSTRUCTION` Cor 33.2,
                    plus two quantitative failures of the `route-a/legacy/attempts/finite/n-uniform-window.md` machinery (Sec 5).

HYP    H1  2 < lambda^2 <= 3.  The ONLY atom with 1 < n <= lambda^2 and 0 < ell_n < L is n = 2 at
           ell = log 2; the atom at ell = L (n = 2 at lambda^2 = 2, n = 3 at lambda^2 = 3) contributes
           identically zero (`A-SECTOR-STRUCTURE`).  <- load-bearing, and it is what makes the regime
           a ONE-PARAMETER family.
H2  (D+) d = <xi_o, D xi_e> > 0 and (BETA) b1 = <beta, xi_o> < 0 -- ANTECEDENTS of C1, not facts.
    Numerical support only (`route-a/legacy/attempts/finite/positivity-map.md`, `A-POS-MAP-NUM`: 700 true-prime grid points and every control
    object, zero violations).  <- so C1 gives no UNCONDITIONAL conclusion about A1*(ii).
H3  Lemma S (`A-SIGN-FORMULA` `THM`): eps2^(N) - eps1^(N) = - c b1 / d, c = L^{1/2} xi_e(a).
H4  Engine B is the finite-N Fourier truncation; all N-free statements below are about the LIMIT and
    are obtained by Richardson in 1/N (the convergence law is measured, `NUM`).

DEP    `A-SIGN-FORMULA` `THM`, `A-SECTOR-STRUCTURE` `THM`, `A-LEVY-DIRICHLET` `THM`,
       `A-CRITICAL-WEIGHT` `NUM`, `A-ARITHMETIC-DEPENDENT` `NUM`, `A-COMPLETENESS-OBSTRUCTION` `NUM`,
       `A-POS-MAP-NUM` `NUM` (for H2), `route-a/legacy/attempts/finite/n-uniform-window.md`'s `A-ODD-GROUND-LB` / `A-STAR-ANALYTIC-WINDOW`.
```

**状态传播**：C2 的 `hyp` 只有 `THM` ⟹ `THM`。C1 也是 `THM`，因为 (D+)∧(BETA) 是**蕴含式的前件**而不是被引入的事实（`A-POS-MAP-NUM` 只是它们的数值支持，写在 `note` 里，不进 `hyp`；这与 `A-END-REDUCTION` 对 (END) 的处理一致）。⚠️ 由此：**本文件没有给出 A1★(ii) 在单原子区的无条件结论**——只给出了它与一个符号的等价。C3–C5 是 `NUM`（双引擎）。C6 是**判定**，依据 `A-COMPLETENESS-OBSTRUCTION` 为 `NUM`，故 C6 也是 `NUM` 级的判定——⛔ 不得写成「已证明不可能」。

---

## 0.5 三条检验

**第一条（独立于 RH）.** 本文件的对象是**含素数的**：单原子区的全部内容就是那一个原子。故本文件**不是**算术盲的，这正是 M4 要求的（M3 的窗口之所以能做成解析，恰因为那一段没有算术）。通过。

**第二条（等价陷阱）.** 本文件目标（临界轨迹的位置）与哪条已知定理等价？无。通过。

**第三条（控制对象，两问都跑）.** 这一条本次记录是**主结果**而不是旁证，见 §4.3（C1 测试）：
- **第二问「我的目标在控制对象上成立吗」**：**不成立**——$\lambda^{2}=2.3$ 的 $\ell=\log2.1,\log2.2$ 与 $\lambda^{2}=2.9$ 的 $\ell=\log2.37,\log2.6$ 上 A1★(ii) 全部为假（复现 `A-ARITHMETIC-DEPENDENT`）。
- **第一问「我的命题在控制对象上成立吗」**：**也不成立**——同一构造给出 $c<0$。两问**同时**为否，这正是 `RULE-CONTROL-COMPLETENESS` 要求的形状：本文件的陈述与目标在控制对象上一起失败，故它不是算术盲的伪归约。
- 比要求更强的一条：对这些 Beurling 位置，**任何**权重都不能把 $c$ 拉正（§4.3 表）。⟹ 承重的是**位置**。

---

## 1. 记号与单原子区

沿用第 12–14 轮。$a=\log\lambda$，$L=2a$，$I=[-a,a]$，$\ell=\log2$，$c_2=\Lambda(2)/\sqrt2=\frac{\log2}{\sqrt2}=0.4901290717\ldots$，
$w=\Lambda/\log2$ 为权重比（$w=1$ 是真权重），$(S_\ell v)(x)=\tilde v(x-\ell)$，$\mathsf M_\ell=S_\ell+S_\ell^{*}$。

**单原子区.** 由 `A-LEVY-DIRICHLET` 与 `A-SECTOR-STRUCTURE`：$1<n\le\lambda^{2}$ 的原子里只有 $0<\ell_n<L$ 的才起作用，$\ell_n=L$ 的贡献恒为零（$S_L$ 把 $L^{2}(I)$ 杀光）。于是
$$2<\lambda^{2}\le3\ \Longrightarrow\ \text{唯一活跃原子是 }n=2,\ \ell=\log2 .$$
（$\lambda^{2}=2$ 处 $\ell=L$ 贡献零，$\lambda^{2}=3$ 处 $n=3$ 的 $\ell=L$ 贡献零。）**这使整段成为一个单参数族**，是本文件一切结论的结构前提。

## 2. 定理 M1：临界曲线就是端点值的零集

**定理 M1（`THM`；(D+) 与 (BETA) 是蕴含式的**前件**，不是被引入的事实——与 `A-END-REDUCTION` 对 (END) 的处理一致）.** 设 $2<\lambda^{2}\le3$，$d>0$、$b_1<0$。则对每个 $N$
$$\text{A1★(ii)}\quad\Longleftrightarrow\quad c:=L^{1/2}\xi_e(a)>0 .$$
*证.* 引理 S（`A-SIGN-FORMULA` `THM`）给 $\epsilon_2^{(N)}-\epsilon_1^{(N)}=-c\,b_1/d$；$b_1<0$、$d>0$ 时 $\operatorname{sign}(\epsilon_2-\epsilon_1)=\operatorname{sign}(c)$。$\square$

**数值核（引擎 B，$N=40$，两次独立求根）**：把临界权重分别定义为 $\{\epsilon_2-\epsilon_1=0\}$ 与 $\{c=0\}$ 的根，

| $\lambda^{2}$ | 2.15 | 2.2 | 2.3 | 2.4 |
|---|---|---|---|---|
| $w^{*}[\text{gap}]$ | $0.44208788990$ | $0.69593674301$ | $0.89702161812$ | $0.96267176029$ |
| $w^{*}[c=0]$ | $0.44208788990$ | $0.69593674301$ | $0.89702161812$ | $0.96267176029$ |
| 差 | $4.6\times10^{-14}$ | $3.5\times10^{-13}$ | $1.8\times10^{-14}$ | $1.9\times10^{-14}$ |

⟹ **M4 的两项验收合并为一个对象。** 这把 `route-a/legacy/attempts/finite/positivity-map.md` 的观察（「A1★(ii) 与端点符号在同一个 $w$ 上翻转」）升级为**同一条曲线**的两种参数化。

**单原子区的谱标度（引擎 B，$N=40$，真权重）**：

| $\lambda^{2}$ | 2.05 | 2.1 | 2.2 | 2.3 | 2.4 | 2.5 | 2.7 | 3.0 |
|---|---|---|---|---|---|---|---|---|
| $\epsilon_1$ | $8.85\text{e-}4$ | $5.75\text{e-}4$ | $2.32\text{e-}4$ | $8.82\text{e-}5$ | $3.13\text{e-}5$ | $1.04\text{e-}5$ | $1.14\text{e-}6$ | $5.76\text{e-}8$ |
| $\epsilon_2$ | $5.23\text{e-}2$ | $3.69\text{e-}2$ | $1.85\text{e-}2$ | $9.06\text{e-}3$ | $4.21\text{e-}3$ | $1.83\text{e-}3$ | $2.61\text{e-}4$ | $1.71\text{e-}5$ |
| $\epsilon_2/\epsilon_1$ | $59.1$ | $64.2$ | $79.8$ | $102.7$ | $134.6$ | $175.9$ | $229.3$ | $296.6$ |
| $c$ | $+0.05508$ | $+0.04687$ | $+0.03293$ | $+0.02245$ | $+0.01475$ | $+0.00931$ | $+0.00328$ | $+0.00084$ |
| $b_1$ | $-0.4567$ | $-0.3869$ | $-0.2879$ | $-0.2147$ | $-0.1577$ | $-0.1121$ | $-0.0484$ | $-0.0133$ |
| $d$ | $+0.4894$ | $+0.4993$ | $+0.5187$ | $+0.5376$ | $+0.5562$ | $+0.5745$ | $+0.6104$ | $+0.6576$ |

⭐ 要点：$\epsilon_1,\epsilon_2$ 各塌缩四个数量级，而**相对裕量 $\epsilon_2/\epsilon_1$ 从 $59$ 单调涨到 $297$**。⟹ **M4 的正确提法是乘性的**（三个因子的符号），不是加性的（两个指数小量之差）。这解释了为什么 `route-a/legacy/attempts/finite/n-uniform-window.md` 那类两侧界在这一段必然失效。

## 3. 定理 M2：权重方向上的精确仿射结构

**定理 M2（`THM`）.** 设 $2<\lambda^{2}\le3$，原子固定在 $\ell=\log2$，权重 $\Lambda$ 可变，$c=\Lambda/\sqrt2$。则在 $L^{2}(I)$ 上
$$QW_\lambda(\Lambda)\;=\;QW_\lambda(0)\;-\;c\,\mathsf M_\ell,\qquad \mathsf M_\ell=S_\ell+S_\ell^{*},$$
**精确地**（不是一阶近似）。而且 $2<\lambda^{2}<4$ 时 $\ell\in(a,L)$，故 $\operatorname{supp}(S_\ell v)\subset[\ell-a,a]$：$\mathsf M_\ell$ 支在两端宽度 $\delta=L-\ell=\log(\lambda^{2}/2)$ 的**角窗**内，$\lVert\mathsf M_\ell\rVert\le2$ 且 $\lvert\langle v,\mathsf M_\ell v\rangle\rvert\le2\int_{a-\delta}^{a}v^{2}$（$v$ 偶或奇）。

*证.* 由 `A-LEVY-DIRICHLET`，加一个 $\pm\ell$ 处质量 $c$ 的原子，Dirichlet 型增加 $c\int_{\mathbb R}(\tilde v(x+\ell)-\tilde v(x))^{2}dx=2c\lVert v\rVert^{2}-2c\,\mathfrak c_v(\ell)$，同时 $C_\lambda$ 增加 $2c$；两者相消后净增 $-2c\,\mathfrak c_v(\ell)=\langle v,-c\mathsf M_\ell v\rangle$。支集与范数陈述是 $S_\ell$ 的定义。$\square$

**推论.** $\Lambda\mapsto(\epsilon_1,\epsilon_2,c,b_1,d)$ 在 $\epsilon_1$ 单的区间上**实解析**；临界集是一条解析函数 $\Lambda\mapsto c(\lambda,\Lambda)$ 的零集，其权重微扰展开（§4.1）**收敛**。$\delta\to0$（$\lambda^{2}\to2^{+}$）时 $\mathsf M_\ell\to0$：原子是从角窗里长出来的。

---

## 4. 临界曲线的解析重现（M4 验收 (b)）

### 4.1 权重方向：微扰展开重现起点区

由定理 M2，$c(w)=c_0+c_1w+c_2w^{2}+c_3w^{3}+\cdots$（$w=\Lambda/\log2$），系数由纯阿基米德算子的**预解式**给出：
$$c_0=L^{1/2}\xi_e^{(0)}(a),\qquad c_1=\tfrac{\log2}{\sqrt2}\big\langle\eta,\ (A_0-\epsilon_1^{(0)})^{-1}_{\perp}\mathsf M_\ell\,\xi_e^{(0)}\big\rangle,\quad\ldots$$
$A_0=QW_\lambda(0)|_{\rm even}$，$\eta$ 是端点泛函，$\perp$ 是对 $\xi_e^{(0)}$ 的投影。取 $k$ 阶截断的最小正根为 $w^{*}[k]$：

| $\lambda^{2}$ | $c_0$（阿基米德） | $c_1$ | $c_2$ | $c_3$ | $w^{*}[1]$ | $w^{*}[2]$ | $w^{*}[3]$ | $w^{*}$（精确） | 误差 1／2／3 阶 |
|---|---|---|---|---|---|---|---|---|---|
| $2.11$ | $-0.0027634$ | $+0.0348445$ | $+0.0048173$ | $+0.0029557$ | $0.079307$ | $0.078456$ | $0.078416$ | $0.078416$ | $1.14\%$／$0.05\%$／$0.00\%$ |
| $2.12$ | $-0.0077556$ | $+0.0373889$ | $+0.0051349$ | $+0.0034117$ | $0.207430$ | $0.201835$ | $0.201132$ | $0.201127$ | $3.13\%$／$0.35\%$／$0.00\%$ |
| $2.15$ | $-0.0228087$ | $+0.0450584$ | $+0.0060129$ | $+0.0049636$ | $0.506203$ | $0.475971$ | $0.466064$ | $0.465148$ | $8.83\%$／$2.33\%$／$0.20\%$ |
| $2.20$ | $-0.0480805$ | $+0.0580922$ | $+0.0066273$ | $+0.0079719$ | $0.827657$ | $0.761503$ | $0.718037$ | $0.707736$ | $16.9\%$／$7.60\%$／$1.46\%$ |
| $2.25$ | $-0.0734342$ | $+0.0714735$ | $+0.0060581$ | $+0.0112315$ | $1.027433$ | $0.950807$ | $0.863204$ | $0.832201$ | $23.5\%$／$14.3\%$／$3.73\%$ |
| $2.30$ | $-0.0986785$ | $+0.0853560$ | $+0.0041244$ | $+0.0143901$ | $1.156081$ | $1.097843$ | $0.961534$ | $0.900867$ | $28.3\%$／$21.9\%$／$6.73\%$ |

⟹ **临界曲线在其整个起点区由纯阿基米德数据解析地重现**：三阶在 $\lambda^{2}\le2.2$ 上误差 $\le1.5\%$，在 $2.3$ 上 $6.7\%$。**这就是 M4 验收 (b)。**
**起点**（$w^{*}=0$ 之处，即纯阿基米德交叉）：$\lambda_c^{2}=2.107593261,\ 2.104452025,\ 2.102811617,\ 2.101966087$（$N=40,80,160,320$），Richardson 给 $\boxed{\lambda_c^{2}=2.101121}$。语料记的 $2.107593$ 是 $N=40$ 的值。

⚠️ **展开在 $\lambda^{2}\gtrsim2.4$ 处失效，而这不是技术问题**：那里 $w^{*}\to1$，$c(1)$ 已是指数小量，而展开的输入 $c_0,c_1,\dots$ 都是 $O(10^{-1})$；要从 $O(1)$ 的阿基米德数据解析出 $w=1$ 处的指数小值，正是 `A-COMPLETENESS-OBSTRUCTION` 说的那件做不到的事。**起点区可解析、尾区不可解析**，这条分界本身就是本文件要记的结论。

### 4.2 位置方向：临界性的锐形式（本文件最有价值的一条）

把单原子沿 **von Mangoldt 曲线** $\ell\mapsto\big(\ell,\ \Lambda(\ell)/\sqrt{n}=\ell e^{-\ell/2}\big)$ 移动（这正是语料 Beurling 控制对象类的参数化：$n=e^{\ell}$，权重 $\log n/\sqrt n$）。允许集 $\{c>0\}$ 是一个区间 $(\ell^{*}_-,\ell^{*}_+)$：

| $\lambda^{2}$ | $L$ | $\ell^{*}_-$ | $\ell^{*}_+$ | $\ell^{*}_+-\log2$ | 窗口宽度 |
|---|---|---|---|---|---|
| $2.15$ | $0.765468$ | $0.095255$ | $0.718214850$ | $+2.507\times10^{-2}$ | $0.622960$ |
| $2.2$ | $0.788457$ | $0.131615$ | $0.708541724$ | $+1.539\times10^{-2}$ | $0.576927$ |
| $2.3$ | $0.832909$ | $0.185320$ | $0.699675678$ | $+6.528\times10^{-3}$ | $0.514355$ |
| $2.4$ | $0.875469$ | $0.231107$ | $0.695964186$ | $+2.817\times10^{-3}$ | $0.464857$ |
| $2.5$ | $0.916291$ | $0.274640$ | $0.694312557$ | $+1.165\times10^{-3}$ | $0.419672$ |
| $2.6$ | $0.955511$ | $0.318109$ | $0.693594822$ | $+4.476\times10^{-4}$ | $0.375485$ |
| $2.7$ | $0.993252$ | $0.362883$ | $0.693305443$ | $+1.583\times10^{-4}$ | $0.330422$ |
| $2.8$ | $1.029619$ | $0.416189$ | $0.693202008$ | $+5.483\times10^{-5}$ | $0.277013$ |
| $2.9$ | $1.064711$ | $0.538707$ | $0.693169440$ | $+2.226\times10^{-5}$ | $0.154462$ |
| $3.0$ | $1.098612$ | $0.618701$ | $0.693157205$ | $+\mathbf{1.002\times10^{-5}}$ | $\mathbf{0.074456}$ |

（$\log2=0.693147181$。$N=80$。）**窗口从两侧塌缩到 $\log2$**：右边缘自上而下趋于 $\log2$，左边缘自下而上追赶，宽度由 $0.62$ 降到 $0.074$。
$N$-收敛（$\ell^{*}_+$，$N=40,80,160,320$ 与 Richardson）：$\lambda^{2}=2.5$ 给 $0.694357256,\,0.694312557,\,0.694288907,\,0.694276339\to0.694263771$（余量 $+1.117\times10^{-3}$）；$\lambda^{2}=2.9$ 给 $0.693170220,\,0.693169440,\,0.693168971,\,0.693168715\to0.693168459$（余量 $+2.128\times10^{-5}$）。余量在 $N=40\to320$ 上只变 $4\%$／$8\%$ ⟹ **不是截断假象**。
衰减律：$\log(\ell^{*}_+-\log2)$ 对 $\lambda^{2}$ 的斜率为 $-9.2\pm1.2$，与 $\epsilon_1$、$\epsilon_2$、$1-w^{*}$ 的指数标度同阶。

⭐ **读法**：`A-CRITICAL-WEIGHT` 说「真权重渐近恰为临界」。本文件的位置形式说得更多——**在 $(\ell,\text{权重})$ 平面上，沿 von Mangoldt 曲线的允许集正在塌缩到唯一一点 $\ell=\log2$，而真素数就停在那里，余量 $10^{-5}$。** 承重的不是权重的大小，而是原子的**位置**。

### 4.3 C1 测试（M4 的附加验收）

同一构造换成 Beurling 原子 $\ell=\log n$、权重 $\log n/\sqrt n$（$n$ 非素数），引擎 B，$N=80$：

| $\lambda^{2}$ | $n$ | $\ell$ | 权重 | $c=L^{1/2}\xi_e(a)$ | A1★(ii) | 有权重能修复吗 |
|---|---|---|---|---|---|---|
| $2.3$ | $2$（真素数） | $0.693147$ | $0.490129$ | $+0.0224513$ | ✅ | — |
| $2.3$ | $2.1$ | $0.741937$ | $0.511985$ | $-0.0921990$ | ❌ | **不能**（$w\in(0,3]$ 全域 $c<0$） |
| $2.3$ | $2.2$ | $0.788457$ | $0.531578$ | $-0.1294070$ | ❌ | **不能** |
| $2.9$ | $2$（真素数） | $0.693147$ | $0.490129$ | $+0.0012752$ | ✅ | — |
| $2.9$ | $2.37$ | $0.862890$ | $0.560507$ | $-0.4736520$ | ❌ | **不能** |
| $2.9$ | $2.6$ | $0.955510$ | $0.592583$ | $-0.5769310$ | ❌ | **不能** |

（$\lambda^{2}=2.9$ 的 $2.37$ 与 $2.6$ 正是 `A-ARITHMETIC-DEPENDENT` 的两个反例，本文件独立复现。）
### 4.4 两引擎复核

`route-a/legacy/attempts/finite/refined-tails-window.md` 的 arb 扇区引擎（$220$ 位闭式块 $\to$ mpmath dps 30），与引擎 B 在**每一步**都独立：

| 量 | arb（$N=40$） | 引擎 B（$N=40$） |
|---|---|---|
| 临界位置 $\ell^{*}_+$（$\lambda^{2}=2.5$） | $0.694357256445$ | $0.694357256$ |
| 临界权重 $w^{*}$（$\lambda^{2}=2.3$） | $0.897021618125$ | $0.897021618$ |
| C1 见证 $c$（真素数 $2$／Beurling $2.2$，$\lambda^{2}=2.3$） | $+0.02245127063$／$-0.138771136$ | $+0.0224513$／同号 |

⟹ **C1 测试通过，且比要求强**：验收只要求「同一证明对 Beurling 权重在临界权重处失效」，这里失效得更彻底——**任何权重都不行，因为位置就是错的**。这同时是 `Q-CONTROL` 两问的同时为否。

---

## 5. M4 验收 (a) 的判定：$\lambda^{2}\le3$ 不可由不等式链做成 `THM`

**原则性理由（语料自有）.** `A-COMPLETENESS-OBSTRUCTION` 推论 33.2：**界（不等式）是算术盲的；只有被计算的量才带算术。** 而本文件 §4.3 给出的正是它的第 $7$ 个见证：在 $2.1<\lambda^{2}\le3$ 上，A1★(ii) 对 Beurling 数据为假。任何对全体可容许 Beurling 数据成立的陈述链都推不出它。⟹ **要把 $\lambda^{2}\le3$ 做成 `THM`，证明必须把 $\log2$ 这个数（位置）作为计算输入，而不能只作为一个下界 $c\ge c_2$。** 本文件没有这样的机制定理。

**两条定量理由（`route-a/legacy/attempts/finite/n-uniform-window.md` 机器在这里的具体死法，均本文件实测）.**

1. **符号路线（层饼＋单调包络）在 $\lambda^{2}=2$ 就死。** 把定理 I 推广到带原子的符号 $\Theta_\lambda(t)=\Theta_{\rm arch}(t)-2c\cos(t\log2)$，用其单调包络 $\tilde\Theta(s)=\inf_{|t|\ge s}\Theta_\lambda(t)$ 做层饼：在 $\lambda^{2}=2$、$w=1$ 处得 $E_{\rm atom}=-0.5593$，而真值 $\epsilon_2^{(\infty)}=+0.0774$。损失 $0.637$。
   **原因是结构性的**：$\ell=L$ 的原子对 $L^{2}(I)$ 作用**恒为零**（$\mathfrak c_v(L)=0$），而符号 $\Theta_\lambda$ **看不见这个支集约束**，它照样扣掉 $2c\cos(tL)$ 的振幅。⟹ 傅里叶符号方法在原子靠近 $L$ 时系统性地失真。
2. **实空间路线（角窗端点质量）损失一个数量级且看不见符号。** 由定理 M2，$\lvert\langle v,\mathsf M_\ell v\rangle\rvert\le2\int_{a-\delta}^{a}v^{2}$，配合 `route-a/legacy/attempts/finite/n-uniform-window.md` 的浓缩界给 $\lambda^{2}=2.05$ 处代价 $\le0.2135$；而**真实效应是 $+0.0114$ 的增益**（原子把 $\epsilon_2$ 由 $4.084\times10^{-2}$ 抬到 $5.229\times10^{-2}$，因为奇基态的自相关 $\mathfrak c_{\xi_o}(\ell)<0$）。最坏情形界差 $18$ 倍**且符号相反**。
   而 `route-a/legacy/attempts/finite/n-uniform-window.md` 在 $\lambda^{2}=2$ 的裕量只有 $+0.00288$ ⟹ **无证书窗口过不了 $\lambda^{2}\approx2.004$**，与 `route-a/legacy/attempts/finite/n-uniform-window.md` 登记的天花板 $2.02$ 一致。

**⟹ 判定（`NUM` 级，不是「已证不可能」）**：M4 验收 (a) 在本方法族内不可达；可达的上界是 `route-a/legacy/attempts/finite/n-uniform-window.md` 的 $\lambda^{2}\le2.0039$。要推进必须换对象——把 $c$ 的符号变成**被计算的**算术量（§6 的 NEXT）。

---

