---
rev: 10
route: A
area: finite
records: [A-EVEN-BLOCK-CLOSED-FORM, A-INTW-CLOSED-FORM, A-ODD-CONCENTRATION-UB, A-ODD-GROUND-LB, A-POSB-KERNEL-CRITERION, A-STAR-ANALYTIC-WINDOW, A-TAU00-ELEMENTARY-UB, A-THETA-ARCH-LOWER, UNVER-EPS1-INTERVAL-UB]
supersedes: []
outcome: ADVANCE
summary: A1★ 的窗口做成 $N$-一致：A1★(i) 于 $1<\lambda^{2}\le2$ 对一切 $N\ge1$（初等上界 `A-TAU00-ELEMENTARY-UB`、一致下界 `A-THETA-ARCH-LOWER`、闭式 `A-INTW-CLOSED-FORM`；区间一致性由 `A-ANALYTIC-WINDOW-INTERVAL-CA` 的证书给出）；奇时频浓缩算子顶特征值的显式上界（`A-ODD-CONCENTRATION-UB`）与奇基态下界 $\epsilon_2^{(N)}\ge E(\lambda)$（`A-ODD-GROUND-LB`）；偶块闭式（`A-EVEN-BLOCK-CLOSED-FORM`）把 A1★(ii) 归约为一条一元不等式 $E>\epsilon_1^{(2)}$（`A-STAR-ANALYTIC-WINDOW`）；(POS-b) 的核判据 `A-POSB-KERNEL-CRITERION`。方法的天花板在 $\lambda^{2}\approx2.02$。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：∫W 的 Li2/Ti2 闭式；τ00 初等上界 U；Θ 的一致有限和下界；奇浓缩算子 mψ(c) 与层饼谱底界 E(a)；无原子域内的实际 N 一致比较。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（M3，L1 层）：$N$-一致、无证书的解析窗口——$\int_0^LW$ 的闭式、$\Theta_{\rm arch}$ 的一致初等下界、奇扇区的层饼下界

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-EVEN-BLOCK-CLOSED-FORM` `THM`
> - `A-INTW-CLOSED-FORM` `THM`
> - `A-ODD-CONCENTRATION-UB` `THM`
> - `A-ODD-GROUND-LB` `THM`
> - `A-POSB-KERNEL-CRITERION` `THM`
> - `A-STAR-ANALYTIC-WINDOW` `THM-CA`
> - `A-TAU00-ELEMENTARY-UB` `THM`
> - `A-THETA-ARCH-LOWER` `THM`
> - `UNVER-EPS1-INTERVAL-UB` `CLOSED`，由 `A-EPS1-INTERVAL-CA` 结清
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-POS-REDUCTION` `THM-COND`；前提 `A-CROSSING-EXCLUSION-POS` `THM-COND`、`A-POS` `OPEN`；角色由 `A-ENDPOINT-EQUIVALENCE` 接替
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §7.1–§7.2：「$E$ 关于 $a$ 递减已证，$U(L)$ 初等且单调性可手核，故区间一致」只在 $U$ 的递增段 $[1.7311304,1.814905]$ 上有效；§7.1 的 $U<\Lambda_8$ 只有 $4000$ 点网格。两处由球算术证书给出（`A-ANALYTIC-WINDOW-INTERVAL-CA`，(ii) 到 $\lambda^{2}\le1.814906$），相应部分的状态是 `THM-CA`，不是 `THM`。数值：$E=U$ 的交点为 $\lambda^{2}=1.814906122$（正文 $1.814905117$）；§7.2 表的 $E$ 行第七位小数系统偏低约 $10^{-6}$，$\tau_{00}$ 行有六列偏低 $1.5\times10^{-6}$（float64 引擎的求积误差）；$\lambda^{2}=2$ 处的最小裕量为 $+0.002879492$。§7.2 的链 $E>\epsilon_1^{(2)}\ge\epsilon_1^{(N)}$ 只覆盖 $N\ge2$；$N=1$ 在 $1.814906<\lambda^{2}\le2$ 上的比较 $\epsilon_1^{(1)}<\langle h_1,QW_\lambda h_1\rangle$ 只在 $\lambda^{2}=2$ 一点做过，与 $\epsilon_1^{(2)}$ 的区间一致上界同属 `UNVER-EPS1-INTERVAL-UB`。§7.1 的渐近常数：$\Lambda_8-U$ 趋于 $1.3532$（正文 $2.354$，漏了 $\Theta_0$ 与 $U$ 的 $+1$）。见 `route-a/legacy/attempts/finite/analytic-window-interval.md`。
> - §5.1 引理 I.1：$c_\psi=4.874420382863563632542$（正文 $4.8744190$）；$\partial E/\partial c_\psi=0$，对定理 I 的 $E$ 无影响。$m_\psi$ 本身单调不减，定理 I 中取递增包络的一步可省。见 `route-a/legacy/attempts/finite/analytic-window-interval.md` §2。
> - §5 定理 P 及其后的辖域段：定理 P 只对 $L^{2}(I)$ 上 $QW_\lambda$ 的无穷维偶基态成立：证明用到 $\lvert\xi_e\rvert$ 属于型定义域、且 $\epsilon_1$ 是该定义域上偶 Rayleigh 商的极小值；在 $E_N$ 上两者都不成立（$E_N$ 对 $\lvert\cdot\rvert$ 不封闭），所以它不给出 `A-POS` 所说的有限 $N$ 的 (POS-b)。「(POS-b) 第一条无数值的充分条件」应读作 (POS-b) 无穷维形式的充分条件（`A-POSB-KERNEL-CRITERION`）。
> - §7.2 引擎 2（mpmath dps 30）在 $\lambda^{2}=2$ 处的读数一句：$E(\lambda^{2}=2)$ 写作 $+0.00593973008$，应为 $0.0059397304892$（低 $4.1\times10^{-10}$）。证书只用 $E_{\rm low}(2)=0.0059396939$，不受影响。

**目标** A1（`CCM25-GAP1`）｜ **计划** `route-a/legacy/attempts/object/type52-sign-formula-plan.md` §5 的 **M3（L1 层）**
**前置** `route-a/legacy/attempts/finite/positivity-map.md`（历史记录，M2）、`route-a/legacy/attempts/object/type52-sign-formula.md`（历史记录，M0–M1）
**脚本** `route-a/legacy/attempts/finite/n-uniform-window--m3.py`（闭式与阈值）、`route-a/legacy/attempts/finite/n-uniform-window--m3-core.py`（引擎 1）、`route-a/legacy/attempts/finite/n-uniform-window--m3-arb.py`（引擎 2）

> ⚠️ **后续更正（历史记录）**：本文件多处把 $\lambda^{2}\le2.180451$ 写成 A1★(i) 的 `THM` 窗口、把 $\lambda^{2}\le2.003883$ 写成合成窗口。**两者都应读作 $\lambda^{2}\le2$**——那正是本文件自己的 `HYP H1`（「无活跃原子」）；$2.180451$ 与 $2.003883$ 是一元不等式的**闭合阈值**，不是归约成立的范围。§7.1 的收尾句（「A1★(i) 于 $1<\lambda^{2}\le2$ 对一切 $N\ge1$ 为 `THM`」）是正确表述。$\lambda^{2}>2$ 的 (i) 侧见 `A-NONDEG-WINDOW`（`route-a/legacy/attempts/finite/endpoint-criterion.md` §4）。


---

## 0. 结论

本文件把 A1★ 的窗口第一次做成**$N$-一致、不含任何证书**的解析结果。三条新界：

| 记号 | 内容 | 状态 |
|---|---|---|
| 定理 G | $\int_0^LW$ 的二重对数闭式 $\Rightarrow$ $\tau_{00}$ 的闭式 | `THM` |
| 定理 H | $\tau_{00}$ 的**初等**上界（只用 $\log,\cosh$；$L=\log2$ 处松弛 $0.00822$） | `THM` |
| 引理 $\Theta$ | $\Theta_{\rm arch}(t)\ \ge\ \Theta_{\rm arch}(0)+2\sum_{k<K}\frac{t^{2}}{b_k(b_k^{2}+t^{2})}+\tfrac12\log\!\big(1+\tfrac{t^{2}}{b_K^{2}}\big)$，对一切 $t>0,K\ge1$ | `THM` |
| 引理 I.1 | 奇扇区**浓缩算子**的显式一元上界 $\lambda_1(Q_c)\le m_\psi(c)$（试探向量 $\psi=\sqrt3\,x$） | `THM` |
| 定理 I | $\epsilon_2^{(N)}\ \ge\ E(\lambda)=\int_0^{c_\psi}\Theta_{\rm arch}(c/a)\,dm_\psi(c)-2(\sinh a-a)$，对**一切** $N\ge1$ | `THM` |
| 定理 K | 偶块 $\mathsf M^{+,(N)}$ 的 Lévy–Dirichlet 闭式 $\Rightarrow$ $\epsilon_1^{(N)}\le\epsilon_1^{(2)}$（$N\ge2$） | `THM` |
| 定理 P | (POS-b) 的 Perron 型核判据：$P(x)P(y)<w(|x-y|)+w(x+y)$ $\Rightarrow$ (POS-b)；初等形式到 $\lambda^{2}\le1.744453$ | `THM` |

由它们：

- ⭐ **A1★(i)**（$\epsilon_1^{(N)}<\lambda_2^{+,(N)}$）于 $1<\lambda^{2}\le\mathbf{2.180451}$ 对一切 $N\ge1$ 为 **`THM`**，证明是**一条完全初等、区间一致的手核链**（定理 H ＋ 引理 $\Theta$，$K=8$）。⟹ **`theorem_eighty_eight` 结清**，且窗口超出 M3 所需的 $2$。
- ⭐ **A1★(ii)**（$\epsilon_1^{(N)}<\epsilon_2^{(N)}$）于 $1<\lambda^{2}\le\mathbf{1.814905}$ 对一切 $N\ge1$ 为 **`THM`**（定理 I ＋ 定理 H；$E$ 对 $a$ 单调递减已证，故区间一致）。
- **A1★ 整体**于 $1<\lambda^{2}\le\mathbf{2.003883}$ 为 **`THM-CA`**，但这里的「CA」与既有窗口**性质不同**：它是**一条一元不等式** $E(\lambda)>\epsilon_1^{(2)}(\lambda)$，**不含 $N$、不含任何特征值球算术证书**；$\lambda^{2}=2$ 处裕量 $+0.00288$（约为承重量的 $48\%$）。

**M3 验收（「A1★ 于 $\lambda^{2}\le2$ 为 `THM`」）：半达成。** (i) 达标并超出；(ii) 的 `THM` 窗口到 $1.8149$，离 $2$ 差 $9\%$。差口已定位为**单一条目**：$\epsilon_1^{(2)}(\lambda)$ 的区间一致上界（`UNVER-EPS1-INTERVAL-UB`，见 §9）。不含证书这一条本文件全程满足。

---

## CLAIM / HYP / DEP

```
CLAIM  C1  (定理 G)  int_0^L W = 2[pi^2/8 + G - (Li2(q)-Li2(-q))/2 - Ti2(q)],  q = e^{-L/2}.
CLAIM  C2  (定理 H)  (2/L)int_0^L W <= log(4/L) + 1 + L^2/144 + pi/2 - L/(4 cosh(L/2)),  0 < L <= log 2.
CLAIM  C3  (引理 Theta)  Theta_arch(t) >= Theta_arch(0) + 2 sum_{k<K} t^2/(b_k(b_k^2+t^2)) + (1/2)log(1+t^2/b_K^2).
CLAIM  C4  (引理 I.1)  lambda_1(Q_c) <= m_psi(c) := beta(c)/2 + sqrt((A(c)-beta(c)/2)^2 + C(c)^2).
CLAIM  C5  (定理 I)  for all N>=1 and 1<lambda^2<=2:  eps_2^{(N)} >= E(lambda), E as in Sec 5; E decreasing in a.
CLAIM  C6  (定理 K)  M^{+,(N)} has the closed form of Sec 6; hence eps_1^{(N)} <= eps_1^{(2)} for N>=2.
CLAIM  C8  (Thm P)  if P(x)P(y) < w(|x-y|)+w(x+y) on (0,a)^2 then (POS-b) holds; elementary form
           w(L/2) > 1+cosh(L/2), i.e. 1 < lambda^2 <= 1.744452567.
CLAIM  C7  A1*(i) is THM on 1<lambda^2<=2.180451 ; A1*(ii) is THM on 1<lambda^2<=1.814905 ;
           A1* is THM-CA on 1<lambda^2<=2.003883.

HYP    H1  1 < lambda^2 <= 2.  Then no Beurling/prime atom is ACTIVE: the only atom with
           1 < n <= lambda^2 is n=2 at lambda^2=2, and it sits at ell = log 2 = L, where
           `A-SECTOR-STRUCTURE` says the contribution is identically zero (S_L kills L^2(I)).
           So on the closed window the form is PURELY ARCHIMEDEAN.  <- load-bearing
H2  The Fourier modes span a form core (CCM25 Prop 3.4, archive ZS7); parity projection is form-bounded.
H3  eps_2^{(N)} >= eps_2^{(infty)} = inf over odd unit v in L^2(I)   (E_N subset L^2(I)).
H4  eps_1^{(N)} <= eps_1^{(2)} for N>=2   (E_2 subset E_N).  N=1 is treated separately and exactly.

DEP    `A-LEVY-DIRICHLET` (the Fourier symbol form and the b_k-series for Theta_arch)
       `A-SECTOR-STRUCTURE` Thm 2 (T^{+/-} = sum_k beta_k |c_k><c_k| / -|s_k><s_k|; atom at ell=L is zero)
       `A-CLOSED-MOMENTS` (a) (W = artanh + arctan)
       `A-EVEN-SECOND-EIG-LB` (Prop A, `route-a/legacy/attempts/finite/positivity-map.md`)      `A-TAU00-CLOSED-FORM` (Prop B, `route-a/legacy/attempts/finite/positivity-map.md`)
       `CCM25-T5.10` (what A1* feeds), `A-POS-REDUCTION` (not used here)
       all THM.  No NUM, no THM-CA, no CONJ in any hyp of C1-C6.
```

**状态传播**：C1–C6 的 `hyp` 中只有 `THM` 记录 ⟹ 它们本身可为 `THM`。C7 的前两句同理为 `THM`；第三句（$\le2.003883$）的最后一步是一条一元不等式的**区间一致性**，本文件只有 114＋200 点的双引擎核，故该句为 **`THM-CA`**，不得写成 `THM`。

---

## 0.5 三条检验

**第一条（独立于 RH）.** 通过，且是**平凡地**通过：由 H1，窗口内的二次型**没有素数项**，纯阿基米德族与真素数族**逐字重合**。这既是本文件能做成解析的原因，也是它的天花板——`A-CRITICAL-WEIGHT` 记载算术自 $\lambda^{2}\approx2.1$ 起承重，本文件的阈值 $2.0038$ 恰停在其下方。**必须明说：这不是 RH 方向上的进展**，只是把一段**本来就无算术**的区间从「每个 $(\lambda,N)$ 一张证书」升到「一条一元不等式」。

**第二条（等价陷阱）.** 本文件目标 A1★ 与哪条已知定理等价？无。A1★ 是 `CCM25-T5.10` 的假设，不是其结论；`CCM25-SIGN1`（$PW_\lambda$ 的偶单性）是**另一个算子**的同名性质（`ANTI-REPROVE-PW`），本文件未用。通过。

**第三条（控制对象，两问都跑）.** 引擎 B，$N=40$，窗口**内部**的 Beurling 单原子族 $(\ell,c)$，$\ell\in\{0.30,0.45,0.55,0.65\}$、$c\in\{0.2,0.5,1.0,2.0\}$，$\lambda^{2}\in\{1.6,2.0\}$，共 24 个配置：

- **第二问「我的目标在控制对象上成立吗」**：A1★ 在 **24/24 全部成立**（含 $c=2$ 的极端原子，那时 $\epsilon_1$ 已降到 $-2.26$）。⟹ 窗口内目标本身是算术盲地真的，`A-COMPLETENESS-OBSTRUCTION` 在此**不构成阻碍**。
- **第一问「我的命题在控制对象上成立吗」**：**失败 24/24**——定理 I 的界带 $-2\sum_jc_j$，链条要闭合需 $E-2c>\epsilon_1^{(2)}$，而 $24$ 个配置**无一满足**（其中 $22$ 个连 $E-2c>0$ 都不成立；$\lambda^{2}=2$、$c\ge0.2$ 时 $E-2c\le-0.394$）。⟹ 本文件论证**不证过多**，符合计划 §1 的新规则（候选论证须在控制对象上失败）。

两问的组合是本文件最该记住的一句：**窗口内目标为真且算术盲，而论证一见原子就断——这正是「解析窗口」应有的形状**；它也说明本方法不可能靠调参越过 $\lambda^{2}\approx2.1$。

---

## 1. 记号

沿用第 12–13 轮。$a=\log\lambda$，$L=2a$，$I=[-a,a]$，$\omega_n=\pi n/a=2\pi n/L$，$b_k=2k+\tfrac12$，
$w(\tau)=\frac{e^{\tau/2}}{2\sinh\tau}=\sum_{k\ge0}e^{-b_k\tau}$，$W(u)=\int_u^{\infty}w=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})=\sum_{k\ge0}\frac{e^{-b_ku}}{b_k}$，
$\Theta_{\rm arch}(t)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi=\Theta_{\rm arch}(0)+2\sum_{k\ge0}\frac{t^{2}}{b_k(b_k^{2}+t^{2})}$，$\Theta_{\rm arch}(0)=\psi(\tfrac14)-\log\pi=-5.372183419225665\ldots$
偶扇区规范基 $g_0=L^{-1/2}\mathbf 1_I$、$g_n=\sqrt{2/L}\cos(\omega_nx)$；奇扇区 $h_n=\sqrt{2/L}\sin(\omega_nx)$。
$\mathcal V(x)=W(a-x)+W(a+x)$（逃逸权），$P=2\cosh\frac x2$，$N=2\sinh\frac x2$，$\lVert N\rVert^{2}=4(\sinh a-a)$。

由 `A-LEVY-DIRICHLET`，对 $v\in L^{2}(I)$、$\lVert v\rVert=1$ 且 $1<\lambda^{2}\le2$（H1）：
$$\langle v,QW_\lambda v\rangle=\underbrace{\tfrac12\!\iint_{I^2}\!(v(x)-v(y))^{2}w(|x-y|)}_{D(v)}+\underbrace{\int_Iv^{2}\mathcal V}_{B(v)}+\Theta_{\rm arch}(0)+\tfrac12\langle P,v\rangle^{2}-\tfrac12\langle N,v\rangle^{2},$$
等价地在 Fourier 侧 $\langle v,QW_0v\rangle=\int_{\mathbb R}\Theta_{\rm arch}(t)|F(t)|^{2}dt$，$F(t)=(2\pi)^{-1/2}\int v(x)e^{-itx}dx$。

---

## 2. 定理 G：$\int_0^LW$ 的二重对数闭式（`theorem_eighty_eight` 的第一半）

**定理 G（`THM`）.** 记 $q=e^{-L/2}$，$G$ 为 Catalan 常数，$\mathrm{Ti}_2(z)=\tfrac12\operatorname{Im}[\mathrm{Li}_2(iz)-\mathrm{Li}_2(-iz)]$。则
$$\int_0^{L}W(u)\,du\;=\;2\Big[\tfrac{\pi^{2}}8+G-\tfrac12\big(\mathrm{Li}_2(q)-\mathrm{Li}_2(-q)\big)-\mathrm{Ti}_2(q)\Big].$$
故（配合 `A-TAU00-CLOSED-FORM`，$1<\lambda^{2}\le2$）
$$\tau_{00}=\frac2L\int_0^LW+\Theta_{\rm arch}(0)+\frac{32\sinh^{2}(L/4)}{L}\quad\text{是闭式，且}\quad\epsilon_1^{(N)}\le\tau_{00}\ \ \forall N\ge1 .$$

*证.* 逐项积分 $W(u)=\sum_k e^{-b_ku}/b_k$ 给 $\int_0^LW=\sum_k(1-e^{-b_kL})/b_k^{2}$，两支分别是 $\sum_kb_k^{-2}=\tfrac14\psi'(\tfrac14)=\tfrac{\pi^{2}}4+2G$ 与 $\sum_kq^{2b_k}/b_k^{2}$；后者用 $b_k=2k+\tfrac12$ 拆成 $\mathrm{Li}_2$ 与 $\mathrm{Ti}_2$ 的组合。等价地直接对 $W=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})$ 分部积分：$\int_0^L\operatorname{artanh}(e^{-u/2})du=\tfrac{\pi^{2}}4-\mathrm{Li}_2(q)+\mathrm{Li}_2(-q)$ 之半的对应式，$\int_0^L\arctan(e^{-u/2})du=2G-2\,\mathrm{Ti}_2(q)$。$\square$

**两引擎核**（`route-a/legacy/attempts/finite/n-uniform-window--m3.out.txt`）：闭式对 $\int_0^LW$ 的 tanh-sinh 求积，在 $L=0.1,\,0.35,\,\log2,\,1.0$ 上差 $\le7.8\times10^{-26}$（mpmath dps 25）；$\tau_{00}$ 的闭式对引擎 B 在 $\lambda^{2}=1.2,1.5,1.8,1.9,2.0$ 上**逐位相符**（$12$ 位打印全同）。

## 3. 定理 H：$\tau_{00}$ 的初等上界（`theorem_eighty_eight` 的第二半）

**定理 H（`THM`）.** 对 $0<L\le\log2$，
$$\frac2L\int_0^LW\;\le\;\log\frac4L+1+\frac{L^{2}}{144}+\frac\pi2-\frac{L}{4\cosh(L/2)},$$
因而 $\displaystyle\tau_{00}\le U(L):=\log\frac4L+1+\frac{L^{2}}{144}+\frac\pi2-\frac{L}{4\cosh(L/2)}+\Theta_{\rm arch}(0)+\frac{32\sinh^{2}(L/4)}{L}.$

*证.* 两支分开。(a) $\operatorname{artanh}(e^{-u/2})=\tfrac12\log\coth\frac theorem_four$，而 $\coth t\le\frac1t+\frac t3$（$t>0$，由 $\sinh t\cosh t\ge t+\frac{t^{3}}3\cdot$ 的 Taylor 比较），取 $t=u/4$ 得 $\tfrac12\log\coth\frac theorem_four\le\tfrac12\log\frac4u+\tfrac12\log(1+\tfrac{u^{2}}{48})\le\tfrac12\log\frac4u+\frac{u^{2}}{96}$。积分：$\frac2L\int_0^L[\tfrac12\log\frac4u+\frac{u^{2}}{96}]du=\log\frac4L+1+\frac{L^{2}}{144}$。
(b) $\arctan(e^{-u/2})=\frac\pi4-\int_0^{u}\frac{ds}{4\cosh(s/2)}\le\frac\pi4-\frac{u}{4\cosh(u/2)}$（被积函数递减）。积分：$\frac2L\int_0^L\le\frac\pi2-\frac2L\int_0^L\frac{u\,du}{4\cosh(u/2)}\le\frac\pi2-\frac{L}{4\cosh(L/2)}$（再用一次递减性：$\frac2L\int_0^Lu\,f(u)du\ge\frac{2}{L}f(L)\frac{L^2}{2}=Lf(L)$）。$\square$

**松弛**（引擎 1）：$U(L)-\tau_{00}$ 在 $\lambda^{2}=1.2,1.5,1.8,1.9,2.0$ 上为 $0.000157,\ 0.001705,\ 0.005090,\ 0.006579,\ \mathbf{0.008224}$。⟹ `route-a/legacy/attempts/finite/positivity-map.md` §7.3 要求「把 $W$-积分界收紧 $0.12$」——本文件收紧了 $\mathbf{0.265}$（`route-a/legacy/attempts/finite/positivity-map.md` 的链在 $L=\log2$ 处损失 $0.273$，现降到 $0.0082$）。

## 4. 引理 $\Theta$：$\Theta_{\rm arch}$ 的一致初等下界

`route-a/legacy/attempts/finite/positivity-map.md` 的手核链在 $(1.888,2]$ 上不闭合，还有一半原因是**没有对 $\Theta_{\rm arch}(2\pi/L)$ 的初等下界**（截断 $b_k$-级数在 $L\to0$ 时失效：$\Theta_{\rm arch}(t)\sim\log\frac t{2\pi}$ 需要 $\sim t$ 项）。补上：

**引理 $\Theta$（`THM`）.** 对一切 $t>0$ 与一切 $K\ge1$，
$$\Theta_{\rm arch}(t)\;\ge\;\Theta_{\rm arch}(0)+2\sum_{k=0}^{K-1}\frac{t^{2}}{b_k(b_k^{2}+t^{2})}+\frac12\log\Big(1+\frac{t^{2}}{b_K^{2}}\Big).$$

*证.* 由 `A-LEVY-DIRICHLET` 的级数式，尾部 $2\sum_{k\ge K}f(b_k)$，$f(b)=\frac{t^{2}}{b(b^{2}+t^{2})}$ 关于 $b$ 递减；$b_k$ 步长为 $2$，故 $2\sum_{k\ge K}f(b_k)\ge\int_{b_K}^{\infty}f(b)\,db=\big[\tfrac12\log\tfrac{b^{2}}{b^{2}+t^{2}}\big]_{b_K}^{\infty}=\tfrac12\log\big(1+\tfrac{t^{2}}{b_K^{2}}\big)$。$\square$

在 $K=8$（$b_8=16.5$）、$t=2\pi/L$、$L=\log2$ 处：下界 $=+0.351236$，真值 $\Theta_{\rm arch}(9.0647)=+0.366005$，损失 $0.0148$。渐近正确：$L\to0$ 时两侧同为 $\log\frac1L+O(1)$。

## 5. 定理 I：奇扇区的 $N$-无关下界

### 5.1 引理 I.1（浓缩算子的显式一元上界）

设 $Q_c$ 是 $L^{2}(0,1)$ 上的**奇**时频浓缩算子，核 $\frac{\sin c(x-y)}{\pi(x-y)}-\frac{\sin c(x+y)}{\pi(x+y)}$（$0\preceq Q_c\preceq I$，关于 $c$ 单调增）。取 $\psi(x)=\sqrt3\,x$（$\lVert\psi\rVert=1$），$\sigma_t(x)=\sin(tx)$，
$$p(t)=\langle\psi,\sigma_t\rangle=\sqrt3\,\frac{\sin t-t\cos t}{t^{2}},\qquad \lVert\sigma_t\rVert^{2}=\frac12-\frac{\sin2t}{4t},\qquad q(t)^{2}=\lVert\sigma_t\rVert^{2}-p(t)^{2},$$
$$A(c)=\frac2\pi\!\int_0^cp^{2},\quad B(c)=\frac2\pi\!\int_0^cq^{2},\quad C(c)=\frac2\pi\!\int_0^c|p|\,q,\qquad A+B=\beta(c)=\frac c\pi-\frac{\mathrm{Si}(2c)}{2\pi}=\operatorname{tr}Q_c .$$

**引理 I.1（`THM`）.** $\displaystyle \lambda_1(Q_c)\;\le\;m_\psi(c):=\frac{\beta(c)}2+\sqrt{\Big(A(c)-\frac{\beta(c)}2\Big)^{2}+C(c)^{2}}\;\;(\le\beta(c)).$

*证.* 对单位 $u\in L^{2}(0,1)$ 写 $u=p_\ast\psi+u_\perp$，$|p_\ast|\le1$，$\lVert u_\perp\rVert=\sqrt{1-p_\ast^{2}}$；$\sigma_t=p(t)\psi+\sigma_t^{\perp}$，$\lVert\sigma_t^{\perp}\rVert=q(t)$。则 $\langle u,\sigma_t\rangle^{2}\le(|p_\ast||p(t)|+\sqrt{1-p_\ast^{2}}\,q(t))^{2}$，积分得
$\langle u,Q_cu\rangle\le A p_\ast^{2}+B(1-p_\ast^{2})+2C|p_\ast|\sqrt{1-p_\ast^{2}}$；令 $p_\ast=\sin\theta$ 并对 $\theta$ 取极大即得。$\square$

**锐度**（引擎 1，$260$ 点 Gauss–Legendre 离散化的 $\lambda_1$ 作对照）：

| $c$ | 0.5 | 1 | 2 | 3 | 3.5 | 4 | 4.5 | $c_\psi$ |
|---|---|---|---|---|---|---|---|---|
| $\lambda_1(Q_c)$ | $0.00858107$ | $0.06279127$ | $0.35564063$ | $0.70996324$ | $0.83324359$ | $0.91210742$ | $0.95680341$ | $0.97550867$ |
| $m_\psi(c)-\lambda_1$ | $1.7\!\times\!10^{-13}$ | $3.4\!\times\!10^{-10}$ | $6.2\!\times\!10^{-7}$ | $4.2\!\times\!10^{-5}$ | $1.9\!\times\!10^{-4}$ | $6.8\!\times\!10^{-4}$ | $1.9\!\times\!10^{-3}$ | $2.4\!\times\!10^{-2}$ |
| $\beta(c)-\lambda_1$ | $7.2\!\times\!10^{-8}$ | $9.2\!\times\!10^{-6}$ | $1.2\!\times\!10^{-3}$ | $1.8\!\times\!10^{-2}$ | $4.9\!\times\!10^{-2}$ | $8.8\!\times\!10^{-2}$ | $4.3\!\times\!10^{-2}$ | $2.4\!\times\!10^{-2}$ |

$c_\psi=4.8744190$ 是 $m_\psi$ 首次达 $1$ 之处（迹界的对应常数是 $c^{\ast}=3.9184151$）。**一个最朴素的试探向量 $\psi\propto x$ 已把迹界的损失砍掉两个数量级**——这是本文件唯一一处「新想法」。

### 5.2 定理 I

**定理 I（`THM`）.** 设 $1<\lambda^{2}\le2$（H1）。记 $\bar m$ 为 $m_\psi$ 的递增包络（$\bar m(0)=0$，$\bar m(c_\psi)=1$）。则对**一切** $N\ge1$
$$\epsilon_2^{(N)}\;\ge\;\epsilon_2^{(\infty)}\;\ge\;E(\lambda):=\int_0^{c_\psi}\Theta_{\rm arch}(c/a)\,d\bar m(c)\;-\;2(\sinh a-a),$$
且 $E$ 关于 $a$ **严格递减**。

*证.* 三步。
**(1) 极点项.** 奇 $v$ 有 $\langle P,v\rangle=0$，故 $\langle v,QW_\lambda v\rangle=\int\Theta_{\rm arch}|F|^{2}-\tfrac12\langle N,v\rangle^{2}\ \ge\ \int\Theta_{\rm arch}|F|^{2}-\tfrac12\lVert N\rVert^{2}$，而 $\tfrac12\lVert N\rVert^{2}=2(\sinh a-a)$。
**(2) 层饼.** $\Theta_{\rm arch}$ 关于 $|t|$ 严格增（`A-LEVY-DIRICHLET`）。记 $\mu(s)=\int_{|t|<s}|F|^{2}$。对任意 $T_0>0$，
$\int\Theta_{\rm arch}|F|^{2}\ \ge\ \Theta_{\rm arch}(T_0)-\int_0^{T_0}\Theta_{\rm arch}'(s)\mu(s)\,ds$。
**(3) 浓缩.** 对奇的单位 $v\in L^{2}(I)$，把 $v|_{(0,a)}$ 标准化并按 $x\mapsto x/a$ 换元，$\mu(s)=\langle\tilde u,Q_{as}\tilde u\rangle\le\lambda_1(Q_{as})\le\bar m(as)$。取 $T_0=c_\psi/a$（此处 $\bar m=1$）并代入：
$\int\Theta_{\rm arch}|F|^{2}\ \ge\ \Theta_{\rm arch}(c_\psi/a)-\int_0^{c_\psi}\Theta_{\rm arch}'(c/a)\bar m(c)\frac{dc}a$。
由 $\frac{d}{dc}\Theta_{\rm arch}(c/a)=\Theta_{\rm arch}'(c/a)/a$ 与分部积分（$\bar m(0)=0$、$\bar m(c_\psi)=1$）：
$$\Theta_{\rm arch}(c_\psi/a)-\int_0^{c_\psi}\bar m\,d\big[\Theta_{\rm arch}(c/a)\big]=\int_0^{c_\psi}\Theta_{\rm arch}(c/a)\,d\bar m(c).$$
**单调性.** $d\bar m$ 是 $[0,c_\psi]$ 上的概率测度（与 $a$ 无关）；对每个固定的 $c>0$，$a\mapsto\Theta_{\rm arch}(c/a)$ 递减（$\Theta_{\rm arch}$ 增、$c/a$ 减），而 $a\mapsto-2(\sinh a-a)$ 递减。$\square$

**辖域 ⚠️.** 三处损失可量化：(1) 把 $\tfrac12\langle N,v\rangle^{2}$ 放成 $\tfrac12\lVert N\rVert^{2}$，在 $\lambda^{2}=2$ 处损失 $\le0.0139$（真值约 $0.0084$，见 §8 的加权 Cauchy–Schwarz 备注）；(2) $\bar m$ 对 $\lambda_1$ 的损失 $\le2.4\times10^{-2}$（只在 $c$ 近 $c_\psi$ 处）；(3) 层饼本身（逐点约束不可能被单个 $v$ 同时取到）。三者合计使 $E(\lambda^{2}\!=\!2)=+0.005939$ 而真值 $\epsilon_2^{(\infty)}\approx+0.0725$——**界只用了真值的 $8\%$**，这是本方法的主要浪费处，也是 $\lambda^{2}$ 天花板卡在 $2.0$ 附近的原因。

### 5.3 附带定理 P：(POS-b) 的 Perron 型核判据

本文件顺带得到一条 (POS-b) 的**充分条件**（`route-a/legacy/attempts/finite/positivity-map.md` 把 (POS-b) 列为 `OPEN`，此前只有数值）。

**定理 P（`THM`）.** 设 $1<\lambda^{2}\le2$。若对一切 $x,y\in(0,a)$
$$P(x)P(y)\;<\;w(|x-y|)+w(x+y),$$
则偶基态 $\xi_e$ 在 $I$ 上不变号，即 **(POS-b)** 成立。由 $w$ 凸且递减，右端在 $(0,a)^{2}$ 上的最小值是 $2w(a)$（取在 $(0,a)$ 与 $(a,0)$），左端的最大值是 $4\cosh^{2}(a/2)$，故一条**完全初等**的充分条件是
$$w(L/2)\;>\;1+\cosh(L/2)\qquad\Longleftrightarrow\qquad 1<\lambda^{2}\le\mathbf{1.744452567}.$$

*证.* 设 $\xi_e=\xi^{+}-\xi^{-}$ 变号。$|\xi_e|$ 与 $\xi_e$ 同范数，故 $Q(|\xi_e|)\ge Q(\xi_e)=\epsilon_1$，其中 $Q(v)=D(v)+B(v)+\Theta_{\rm arch}(0)+\tfrac12\langle P,v\rangle^{2}$。逐项作差：$B$ 与常数项不变；
$(v(x)-v(y))^{2}-(|v(x)|-|v(y)|)^{2}=4(v(x)v(y))^{-}$ 给 $D(\xi_e)-D(|\xi_e|)=4\!\iint_{\xi>0,\xi<0}\!|\xi||\xi|w$；
$\tfrac12[\langle P,|\xi_e|\rangle^{2}-\langle P,\xi_e\rangle^{2}]=2p^{+}p^{-}$，$p^{\pm}=\langle P,\xi^{\pm}\rangle\ge0$。故变号**必要**地要求 $p^{+}p^{-}\ge2\iint\xi^{+}\xi^{-}w$。
再用 $\xi_e$ 的偶性把两侧折到 $(0,a)$：记 $f=\xi^{+}|_{(0,a)},g=\xi^{-}|_{(0,a)}$，则 $p^{\pm}=2\int_0^aPf$（resp. $g$），
$\iint_{I^2}\xi^{+}(x)\xi^{-}(y)w(|x-y|)=2\!\int_0^a\!\!\int_0^a\! fg\,[w(|x-y|)+w(x+y)]$，于是必要条件变为
$(\int_0^aPf)(\int_0^aPg)\ge\int\!\!\int fg[w(|x-y|)+w(x+y)]$，与假设矛盾。$\square$

⚠️ **辖域**：$1.744453<1.814905$，所以这条**不**扩大本文件的窗口；它的价值是给了 (POS-b) 第一条无数值的充分条件，且把「$\xi_e$ 的偶性值多少」量化了——不用偶性时同一判据只到 $\lambda^{2}\le1.326770$。

## 6. 定理 K：偶块的闭式与 $\epsilon_1$ 的 $N$-一致上界

**定理 K（`THM`）.** 设 $1<\lambda^{2}\le2$。在基 $g_0,\dots,g_N$ 中，$\mathsf M^{+,(N)}_{mn}=D_{mn}+B_{mn}+\Theta_{\rm arch}(0)\delta_{mn}+\tfrac12\langle P,g_m\rangle\langle P,g_n\rangle$，其中（$h(v,\tau)=\frac{2\sin(v(L-\tau)/2)}v$，$h(0,\tau)=L-\tau$）
$$D_{0n}=0,\qquad D_{mn}=\frac4L\int_0^{L}w(\tau)\sin\frac{\omega_m\tau}2\sin\frac{\omega_n\tau}2\big[h(\omega_m-\omega_n,\tau)-h(\omega_m+\omega_n,\tau)\big]d\tau\ (m,n\ge1),$$
$$B_{00}=\frac2L\int_0^LW,\quad B_{0n}=\frac{2\sqrt2}L\int_0^a\cos(\omega_nx)\mathcal V(x)dx,\quad B_{mn}=\frac2L\int_0^a\big[\cos((\omega_m-\omega_n)x)+\cos((\omega_m+\omega_n)x)\big]\mathcal V(x)dx,$$
$$\langle P,g_0\rangle=\frac{8\sinh(L/4)}{\sqrt L},\qquad \langle P,g_n\rangle=2\sqrt{\tfrac2L}\,\frac{(-1)^{n}\sinh(L/4)}{\tfrac14+\omega_n^{2}}.$$
故 $\epsilon_1^{(N)}=\lambda_{\min}(\mathsf M^{+,(N)})$ 并且 $\epsilon_1^{(N)}\le\epsilon_1^{(2)}$ 对一切 $N\ge2$。把 $w,W$ 展成 $\sum_ke^{-b_k\cdot}$ 后每一项都是初等的（几何收敛，公比 $e^{-2L}=\lambda^{-4}$）；等价的 $\psi,\psi'$ 闭式见 `A-SECTOR-STRUCTURE` 定理 1。

*证.* 直接把 §1 的 Lévy–Dirichlet 型代到基上：$g_0$ 为常值故 $D_{0n}=0$；对 $m,n\ge1$ 用 $\cos\omega(x+\tau)-\cos\omega x=-2\sin\frac{\omega\tau}2\sin\omega(x+\frac\tau2)$ 与 $\int_{-(L-\tau)/2}^{(L-\tau)/2}\sin(\omega_mu)\sin(\omega_nu)du=\tfrac12[h(\omega_m-\omega_n,\tau)-h(\omega_m+\omega_n,\tau)]$。极点项由 $\int_{-a}^{a}\cos(\omega_nx)\cosh\frac x2dx=(-1)^{n}\frac{\sinh(L/4)}{\tfrac14+\omega_n^{2}}$。$\square$

**三引擎核**：闭式（mpmath dps 30，tanh-sinh）对引擎 B（float64，Toeplitz 组装）在 $\lambda^{2}=1.5,1.8,1.9,2.0$、$N\le4$ 上**逐元差 $\le8.9\times10^{-16}$**；对 `route-a/legacy/attempts/finite/refined-tails-window.md` arb 扇区引擎（240 位）在 $\lambda^{2}=1.8,2.0$、$N=1,2,3$ 上 $\epsilon_1$ 差 $\le4.7\times10^{-18}$（$\lambda^{2}=2$ 处 $1.6\times10^{-31}$）。

---

## 7. 窗口

### 7.1 A1★(i)：完全初等、区间一致（`theorem_eighty_eight` 结清）

由命题 A（`A-EVEN-SECOND-EIG-LB`，$1<\lambda^{2}\le2$ 时右端无素数项）与定理 G/H：
$$\epsilon_1^{(N)}\ \le\ \tau_{00}\ \le\ U(L)\qquad\text{与}\qquad\lambda_2^{+,(N)}\ \ge\ \Theta_{\rm arch}(2\pi/L)\ \ge\ \Lambda_8(L),$$
$\Lambda_K(L)$ 是引理 $\Theta$ 的右端（$t=2\pi/L$）。于是 **A1★(i) 归约为一条两个初等函数之间的一元不等式** $U(L)<\Lambda_8(L)$：

| $\lambda^{2}$ | 1.0001 | 1.01 | 1.1 | 1.3 | 1.5 | 1.7 | 1.888 | 1.95 | **2.0** | 2.1 | 2.15 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $U(L)$ | $+7.79547$ | $+3.21247$ | $+1.10244$ | $+0.38386$ | $+0.20316$ | $+0.15993$ | $+0.17161$ | $+0.18178$ | $+0.19161$ | $+0.21478$ | $+0.22780$ |
| $\Lambda_8(L)$ | $+9.14856$ | $+4.54836$ | $+2.29229$ | $+1.29549$ | $+0.87296$ | $+0.61183$ | $+0.43608$ | $+0.38763$ | $+0.35124$ | $+0.28461$ | $+0.25399$ |
| 裕量 | $+1.35309$ | $+1.33589$ | $+1.18984$ | $+0.91163$ | $+0.66980$ | $+0.45190$ | $+0.26447$ | $+0.20585$ | $\mathbf{+0.15963}$ | $+0.06984$ | $+0.02619$ |

$4000$ 个对数均布的 $L\in(10^{-6},\log2]$ 上**最小裕量 $+0.15962964$，取在右端点 $\lambda^{2}=2$**；链在 $1<\lambda^{2}\le\mathbf{2.180451179}$ 上闭合。$L\to0$ 的渐近也正确：$U\sim\log\frac1L+2.9566$，$\Lambda_8\sim\log\frac1L+5.3103$，差 $\to+2.354$。

> ⟹ **`theorem_eighty_eight` 结清**：`route-a/legacy/attempts/finite/positivity-map.md` 要的是「把 $\int_0^LW$ 的上界收紧 $0.12$」；本文件收紧 $0.265$（定理 H），并补上了 `route-a/legacy/attempts/finite/positivity-map.md` 缺的另一半——$\Theta_{\rm arch}$ 的一致初等下界（引理 $\Theta$）。**A1★(i) 于 $1<\lambda^{2}\le2$ 对一切 $N\ge1$ 为 `THM`，不含证书。**

### 7.2 A1★(ii)：定理 I 对上界

$N=1$ 单独精确处理：$\epsilon_2^{(1)}=\langle h_1,QW_\lambda h_1\rangle$ 是一个显式标量，$\lambda^{2}=2$ 处 $=+0.152352$，而 $\epsilon_1^{(1)}=+0.0075429$——差 $20$ 倍，无需任何界。$N\ge2$ 用 $\epsilon_1^{(N)}\le\epsilon_1^{(2)}$ 与定理 I：

| $\lambda^{2}$ | 1.3247 | 1.5 | 1.7 | 1.8 | 1.9 | 1.95 | 1.99 | **2.0** |
|---|---|---|---|---|---|---|---|---|
| $E(\lambda)$（定理 I） | $+0.9244841$ | $+0.5560140$ | $+0.2825994$ | $+0.1775022$ | $+0.0863379$ | $+0.0449494$ | $+0.0135634$ | $\mathbf{+0.0059386}$ |
| 迹界 $\beta$ 的对应值 | $+0.8978222$ | $+0.5293484$ | $+0.2559288$ | $+0.1508288$ | $+0.0596617$ | $+0.0182717$ | $-0.0131156$ | $-0.0207406$ |
| $\tau_{00}=\epsilon_1^{(0)}$ | $+0.3473127$ | $+0.2014563$ | $+0.1561599$ | $+0.1568443$ | $+0.1668052$ | $+0.1743947$ | $+0.1814824$ | $+0.1833812$ |
| $\epsilon_1^{(1)}$（$2\times2$） | $+0.2655998$ | $+0.1032290$ | $+0.0334443$ | $+0.0189475$ | $+0.0113172$ | $+0.0090981$ | $+0.0078127$ | $+0.0075429$ |
| $\epsilon_1^{(2)}$（$3\times3$） | $+0.2573667$ | $+0.0952877$ | $+0.0263767$ | $+0.0125733$ | $+0.0058133$ | $+0.0040885$ | $+0.0032224$ | $\mathbf{+0.0030602}$ |
| 裕量 $E-\epsilon_1^{(2)}$ | $+0.6671174$ | $+0.4607272$ | $+0.2562227$ | $+0.1649288$ | $+0.0805246$ | $+0.0408609$ | $+0.0103410$ | $\mathbf{+0.0028790}$ |

$114$ 点（$\lambda^{2}\in(1.002,2]$）＋$200$ 点（$\lambda^{2}\in[1.005,2]$）两张网格：**最小裕量 $+0.002879022$（引擎 1），取在 $\lambda^{2}=2$**；
引擎 2（mpmath dps 30，tanh-sinh，与引擎 1 在 $m_\psi$、层饼积分、块三处**全部独立**）在同一点给 $E=+0.00593973008$、$\epsilon_1^{(2)}=+0.00306023851$、裕量 $+0.002879492$——两引擎在承重点上相差 $1.1\times10^{-6}$，为裕量的 $0.04\%$；引擎 1 偏低（保守）。$E$、$\epsilon_1^{(1)}$、$\epsilon_1^{(2)}$ 与裕量在两张网格上都**单调递减**（$0$ 个上升步）。阈值：

| 判据 | 阈值 $\lambda^{2}\le$ | 状态 |
|---|---|---|
| A1★(i)：$U(L)<\Lambda_8(L)$（**全初等**） | $2.180451179$ | `THM` |
| A1★(i)：$\tau_{00}<\Theta_{\rm arch}(2\pi/L)$（闭式） | $2.208723551$ | `THM` |
| A1★(ii)：$E>U(L)$（**全初等、区间一致**） | $\mathbf{1.814905117}$ | `THM` |
| A1★(ii)：$E>\tau_{00}$（闭式） | $1.820075889$ | `THM` |
| A1★(ii)：$E>\epsilon_1^{(1)}$（$2\times2$） | $1.997811529$ | `THM-CA` |
| A1★(ii)：$E>\epsilon_1^{(2)}$（$3\times3$） | $\mathbf{2.003882517}$ | `THM-CA` |
| 参照：迹界 $\beta$ ＋ $2\times2$（本次记录之前能到的最好） | $1.962037062$ | — |

**为什么 $E>U(L)$ 那一行是 `THM` 而后两行只是 `THM-CA`**：$E$ 关于 $a$ 递减已证（定理 I），$U(L)$ 是初等函数、其单调性可手核，故那一行是两条初等函数的比较，**区间一致**；后两行的 $\epsilon_1^{(1)},\epsilon_1^{(2)}$ 虽是**闭式**（定理 K，不含任何证书），但「它们在整个区间上的上确界」本文件只有网格核，是 `NUM`。按 §0.2 传播律，合成状态取最弱者 ⟹ `THM-CA`。

### 7.3 与既有窗口的关系

| 记录 | 窗口 | 陈述 | $N$-一致？ | 证书？ |
|---|---|---|---|---|
| `A-PLASTIC-WINDOW` | $\lambda^{2}\le\rho=1.3247$ | 无穷维 A1 | —（无穷维） | 无 |
| `A-WINDOW-CERTIFIED` / `A-FINITE-N-INSTANCES` | $\lambda^{2}\le4.5$ | 逐个 $(\lambda,N)$ | **否** | 每点一张球算术证书 |
| **本文件 (i)** | $\lambda^{2}\le2.1805$ | A1★(i)，$\forall N\ge1$ | **是** | **无**（初等手核链） |
| **本文件 (ii)** | $\lambda^{2}\le1.8149$ | A1★(ii)，$\forall N\ge1$ | **是** | **无**（初等手核链） |
| **本文件合成** | $\lambda^{2}\le2.0038$ | A1★，$\forall N\ge1$ | **是** | 无证书，但一元不等式的一致性是 `NUM` |

---

## 8. 评估（M3 验收）

计划 §5 的 M3 验收：**「A1★ 于 $\lambda^{2}\le2$ 为 `THM`。验收：证明不引用任何证书；常数可手核或由单调性给出。」**

| 验收项 | 结果 |
|---|---|
| A1★(i) 于 $\lambda^{2}\le2$ 为 `THM` | ✅ 达成并超出（$\le2.1805$） |
| A1★(ii) 于 $\lambda^{2}\le2$ 为 `THM` | ❌ 只到 $\lambda^{2}\le1.8149$；到 $2.0038$ 是 `THM-CA` |
| 证明不引用任何证书 | ✅ 全程满足（定理 I 的输入是一元积分；定理 K 是闭式；无球算术特征值包络） |
| 常数可手核或由单调性给出 | ✅ (i) 全部；✅ (ii) 的 $E$ 侧（$E$ 对 $a$ 递减已证，$m_\psi$ 只在有限个 $c$ 上取值）；❌ (ii) 的 $\epsilon_1^{(2)}$ 侧（区间一致的上确界只有网格核） |

**结论：M3 半达成。** 差口是**单一条目**：$\epsilon_1^{(2)}(\lambda)$ 在 $\lambda^{2}\in[1.81,2]$ 上的区间一致上界（登记为 `theorem_ninety_one`）。已查明它可做：把试探向量在**重标度变量** $y=x/a$ 中固定（$\xi=a^{-1/2}U(x/a)$，$U\in\mathrm{span}\{1,\cos\pi y,\cos2\pi y\}$，对每个 $a$ 都在 $E_2$ 内），则 Rayleigh 商的三块各自单调：

- $D=\tfrac12\iint(U-U')^{2}\frac{G(a|y-y'|)}{|y-y'|}$，$G(u)=u\,w(u)$ 在 $u\in[0,\log2]$ 上**递增**（$G(0)=\tfrac12$，$G(\log2)=0.6534$）⟹ $D$ 对 $a$ 递增；
- $B=\int U^{2}[W(a(1-y))+W(a(1+y))]$，$W$ 递减 ⟹ $B$ 对 $a$ **递减**；
- $\tfrac12\langle P,\xi\rangle^{2}$ 对 $a$ 递增（$\int U\ge0$ 时）。

故在每个子区间 $[a_{i-1},a_i]$ 上 $\epsilon_1^{(2)}\le D(a_i)+B(a_{i-1})+\Theta_{\rm arch}(0)+\text{pole}(a_i)$——**有限个显式常数**即可闭合。本文件未做，因为它需要把 $(1.81,2]$ 分成量级 $10^{1}$–$10^{2}$ 个子区间并逐一手核，性价比低于先把 $E$ 做紧（见 NEXT）。

**本文件最有价值的三条**：

1. ⭐⭐⭐ **引理 I.1**：最朴素的试探向量 $\psi\propto x$ 把奇浓缩算子的迹界损失砍掉两个数量级（$c=3$ 处 $1.8\times10^{-2}\to4.2\times10^{-5}$），且 $A,C$ 只是初等函数的一维积分。这是本文件唯一的新想法，也是窗口从 $1.962$ 推到 $2.004$ 的全部来源。
2. ⭐⭐ **定理 I 的 Stieltjes 形式** $E=\int_0^{c_\psi}\Theta_{\rm arch}(c/a)\,d\bar m(c)-2(\sinh a-a)$：层饼分部积分之后，界变成 $\Theta_{\rm arch}$ 对一个**与 $\lambda$ 无关的概率测度**的平均，**单调性成为显然**。区间一致性在 $E$ 侧因此是定理而非网格。
3. ⭐ **引理 $\Theta$**：$\Theta_{\rm arch}$ 的一致初等下界。`route-a/legacy/attempts/finite/positivity-map.md` 的手核链停在 $1.888$，一半原因就是缺它（截断 $b_k$-级数在 $L\to0$ 失效）。

**方法天花板（诚实记账）**：定理 I 在 $\lambda^{2}=2$ 给出 $+0.005939$，真值 $\epsilon_2^{(\infty)}\approx+0.0725$，只用了 $8\%$。把 $\bar m$ 换成精确的 $\lambda_1(Q_c)$ 只把 $E$ 提到 $+0.009675$（阈值 $\to$ 约 $2.011$）；再加上 $-\tfrac12\langle N,v\rangle^{2}$ 的加权 Cauchy–Schwarz 细化（$\lvert\langle N,v\rangle\rvert\le\sqrt{A_T\,m}+\sqrt{B_T(1-m)}$，$A_T=\langle N,\mathcal P_TN\rangle$）再提 $+0.0017$。**⟹ 层饼＋浓缩这条路线的天花板在 $\lambda^{2}\approx2.02$**；要越过 $\lambda^{2}\approx2.1$（算术承重处）必须换路线，而这与 `Q-CONTROL` 的结论一致。

---

