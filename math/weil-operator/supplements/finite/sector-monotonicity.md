---
rev: 10
route: A
area: finite
records: [A-DERIV-BIJECTION, A-NO-CROSSING, A-PW-INEQUALITY, A-SECTOR-CONTINUOUS, A-SECTOR-MONOTONE]
supersedes: []
outcome: ADVANCE
summary: 扇区单调性与连续性（`A-SECTOR-MONOTONE`、`A-SECTOR-CONTINUOUS`）；无交叉归约：A1(ii) 对一切 $\lambda$ $\iff$ 基态从不偶／奇简并（`A-NO-CROSSING`）；导数双射（`A-DERIV-BIJECTION`）与 (PW)（`A-PW-INEQUALITY`，只是 A1(ii) 的充分条件）。推论 22 的「存在一个」读法与 (PW) 的自由极值读法已判否（`BLOCKED-A-PW-FREE-EXTREMAL`，见 `route-a/legacy/attempts/limit/infdim-unconditional-plan.md`；更正见本文件横幅）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：定理20：奇原函数偶试探的 Rayleigh 差等于协方差减极点代价的完整恒等式；其在真实奇极小元上的充分性；表E截断正 Hankel 的秩 r 双侧谱界。新稿没有重证该PW分解。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 阶段 3：单调性、无交叉归约，与导数双射下的 Paley–Wiener 形状

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-DERIV-BIJECTION` `THM`
> - `A-NO-CROSSING` `THM`
> - `A-PW-INEQUALITY` `OPEN`
> - `A-SECTOR-CONTINUOUS` `THM`
> - `A-SECTOR-MONOTONE` `THM`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - 推论 22、表 C 与文末未决项表的 A1-P6 一行：「若存在一个奇函数 $u\ne0$ 使 $\mathcal R^{-}[u]>\mathcal R^{+}[Ju]$，则 A1(ii) 成立」的「存在一个」读法是逻辑错误：由 $\epsilon_1\le\mathcal R^{+}[Ju]<\mathcal R^{-}[u]$ 只得 $\epsilon_1<\mathcal R^{-}[u]$，而 $\mathcal R^{-}[u]\ge\epsilon_2$ 对每个奇 $u$ 成立；只有 $u=u^{-}$（$\mathcal R^{-}[u^{-}]=\epsilon_2$）可用。反例：纯阿基米德 $\lambda^{2}=2.3$，A1(ii) 假而 $D[\sin(2\pi x/a)]=+0.415$（`BLOCKED-A-PW-FREE-EXTREMAL`）。取 $u=u^{-}$ 的形式是 A1(ii) 的充分条件，不是等价（`A-PW-INEQUALITY`），A1-P6 一行的「等价形状」同此。表 C 的逐点检验不支持「对一切奇 $u$」的自由形式：真素数上 $\min_uD[u]<0$ 从 $\lambda^{2}\approx2.23$ 起，$\lambda^{2}=3$ 处为 $-8.13\times10^{-2}$（`route-a/legacy/attempts/limit/infdim-unconditional-plan.md` §2.1），表 C 的测试向量没有碰到极小方向。
> - CLAIM 10、定理 18 (iii) 与其证明末句、方框，§6「给出了」中的定理 18 一项，以及 §7「排除交叉」一项的「在交叉点处基态二维」：「最低特征值二重简并，本征空间由一个偶向量与一个奇向量张成」与「在交叉点处基态二维」过头：证明只给出 $\lambda_c$ 处 $\dim\ker(A_{\lambda_c}-\theta)\ge2$，本征空间含一个非零偶向量与一个非零奇向量（两个扇区的谱底都是本征值，`CCM25-T3.6`；直和分解 `A-INFDIM-DECOMPOSITION`）。维数恰为 $2$ 须两个扇区的谱底在 $\lambda_c$ 处都单重：偶的一半是 (SIMP)（`A-SIMP-INF`）在 $\lambda_c$ 处的实例，奇的一半语料中没有记录；`A-MULTIPLICITY-TRANSFER-INF-PRIM` 只给 $\lvert m^{+}-m^{-}\rvert\le1$，由一半推不出另一半。全文的「偶／奇二重简并」「一偶一奇的二重简并」都读作「两个扇区的谱底相等」。记录 `A-NO-CROSSING` 的 `concl` 只说 $\epsilon_1(\lambda_c)=\epsilon_2(\lambda_c)$，不受影响；逐步证明见 `route-a/legacy/attempts/limit/offline-leading-order.md` §I.2。
> - (H5) 与 §2 定理 17 (a) 的左连续：$C_c^\infty(I^\circ)$ 是 $QW_\lambda$ 的型核心，出处是 `A-INTERIOR-FORM-CORE`，不是 `CCM25-P3.3`：后者只说 $E=\operatorname{span}\{V_n\}$ 是型核心。结论不受影响；记录 `A-SECTOR-CONTINUOUS` 的 `hyp` 点名 `A-INTERIOR-FORM-CORE`。

**GOAL** `A1`（`CCM25-GAP1`）· **阶段** 计划的阶段 3（按上一轮重排：3C／3D 优先，3B 已移出）


> ⚠️ **后续更正（历史记录）**：(a) 本文数值受引擎 bug 影响（`Wtail` 截断在 4000 项，而 $W$ 在 $s\to0$ 对数发散；闭式为 $W(u)=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})$），量级 $3\times10^{-5}$，不改变任何定性结论。(b) ⚠️ **塑性数窗口 $\lambda^{2}\le\rho$ 内没有任何素数幂在起作用**，故它是**纯阿基米德结论，不含算术**，不得引为素数项的证据。(c) 本文全部定理对 Beurling 广义素数系统逐字成立，而 A1(ii) 对该类**为假**——见 `route-a/legacy/attempts/finite/completeness-obstruction.md` §1 的完备性障碍。 (d) **`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md`**：推论 22 的 (PW) 已跑完备性检验并**通过**（它在控制对象上恰在 A1(ii) 失败处失败，故不降级）；但 §7 入口 1 设想的证法（Chebyshev＋Slepian 展布 vs 再生核）是算术盲的——在真素数的奇极小元处，阿基米德协方差**单独**从 $\lambda^{2}\approx2.12$ 起输给极点代价，素数协方差是决定项（`A-PW-ARITHMETIC-LOCUS`）。**`A1-P9` 不是漏洞，是 (PW) 的全部算术。**

> **归属**：A1 **第五次尝试**（共 6 轮）。本文件是历史记录。`history/corpus-audit_thirty/frozen/99-LOG-FROZEN.md` 中本 campaign 的五条条目以「第 k 轮」为主排序键——它们的日期早于上一条 2026-09-20，是因为本日志按**追加顺序**而非日期排序（与 C2′ 攻坚包并入时相同）。


**承接** 阶段 1–2 的定理 1–14。本文沿用其记号：$a=\log\lambda$，$I=[-a,a]$，$p=e^{x/2}$，$q=e^{-x/2}$，$P=p+q$，$N=p-q$，$\mathcal A_\lambda\succeq0$ 为杀死型 Lévy 生成元，$\Psi_\lambda$ 为其 Lévy 指数，$C_\lambda$ 为常数，$\epsilon_1(\lambda)=\min\mathrm{Sp}\,\mathsf M^+$，$\epsilon_2(\lambda)=\min\mathrm{Sp}\,\mathsf M^-$，$\rho=1.3247179572\ldots$ 为塑性数。

---

## CLAIM

> **CLAIM 8（单调性，拟证 `THM`）** 两个扇区的谱底 $\epsilon_1(\lambda)$、$\epsilon_2(\lambda)$ 都在 $(1,\infty)$ 上**非增**。这比 `CCM25-C3.7`／式 (3.27)（只说总极小值递减）细一级。

> **CLAIM 9（连续性，拟证 `THM`）** 二者都在 $(1,\infty)$ 上**连续**。⚠️ Suzuki `arXiv:2606.09096` 定理 1.3 只做了全空间的连续性，并明确指出 Bombieri 关于**限制到偶／奇子空间**的相应断言 "calls for a more careful analysis"。本文补上这一条。

> **CLAIM 10（无交叉归约，拟证 `THM`）** 设 $\lambda_c:=\sup\{\Lambda>1:\epsilon_1<\epsilon_2\ \text{于}\ (1,\Lambda)\}$。则 $\lambda_c\ge\sqrt\rho$，且若 $\lambda_c<\infty$ 则 $\epsilon_1(\lambda_c)=\epsilon_2(\lambda_c)$。⟹ **A1(ii) 对一切 $\lambda>1$ 成立 $\iff$ $QW_\lambda$ 的最低特征值从不出现「一偶一奇」的二重简并。** 这把「对每个 $\lambda$ 证一个不等式」换成「一次交叉永不发生」，并且起点是已证的。

> **CLAIM 11（导数双射与 Chebyshev 恒等式，拟证 `THM`）** $J:u\mapsto\int_{-a}^{x}u$ 是从**奇** $L^2(I)$ 到**偶** $H^1_0(I)$ 的双射，逆为 $v\mapsto v'$，且有**恒等式**
> $\mathcal R^-[u]-\mathcal R^+[Ju]=\frac{\mathrm{Cov}_{\hat\nu}(\Psi_\lambda,t^2)}{E_{\hat\nu}[t^2]}-\frac{\pi|\hat v(i/2)|^2}{\|\hat v\|^2}\Bigl(4+\frac1{E_{\hat\nu}[t^2]}\Bigr),\qquad \hat\nu=\frac{|\hat v|^2\,dt}{\|\hat v\|^2},\ v=Ju,$
> 其中 $\mathrm{Cov}_{\hat\nu}(\Psi_\lambda,t^2)\ge0$ 由 **Chebyshev 关联不等式**（$\Psi_\lambda$ 与 $t^2$ 同为 $|t|$ 的增函数）。

> **CLAIM 12（新的充分条件，拟证 `THM` ＋ `NUM` 的判定）** 由 CLAIM 11 立得：若对**某一个**奇函数 $u$ 有 $\mathcal R^-[u]>\mathcal R^+[Ju]$，取 $u=$ 奇极小元即得 **A1(ii)**。等价的自足形式是一个**纯 Paley–Wiener 的极值不等式**，不含算子、不含谱、不含 $\zeta$ 的零点。⭐ **实测：该条件在所有测试点上成立，且对所有测试的奇函数逐点成立**（每个 $\lambda$ 共 585 个测试向量，零违例）。**这是本语料中第一条经得住检验的 A1(ii) 充分条件。**

> **CLAIM 13（判否我自己上一轮的机制）** 阶段 1–2 的 `A1-P2` 曾提出「$2\mathcal M_\mu$ 在坠落区等效于无穷强的秩二壁垒」来解释交错。**判否**：$\mathcal M_w$ 的特征值以公比 $\approx0.26$ **几何衰减**，坠落尺度以上有约 $50$ 个，不是 $2$；且**秩一下界永远给不出 $\mu_k\ge e_{k+1}$**（严格交错的反向）。

## HYP · DEP

- **(H1)–(H3)** 同阶段 1–2。另加：
- **(H4)** `CCM25-T3.6` `THM`：$A_\lambda$ 预解紧、谱离散 ⟹ 每个宇称扇区的谱底存在且被取到。
- **(H5)** `CCM25-P3.3`（$=$ Suzuki 推论 1.2）`THM`：$C_c^\infty(I)$ 是 $QW_\lambda$ 的形式核。用于 CLAIM 9 的左连续性。
- **DEP** 追加：阶段 1–2 的定理 1（结构）、定理 4（PF）、定理 11＋推论 11.1（塑性数窗口）、定理 14（$\lambda\le\sqrt2$ 的逐项支配）。经典输入：Chebyshev 关联（和）不等式；Paley–Wiener 空间 $PW_a$ 的再生核 $K_a(z,w)=\frac{\sin(a(z-\bar w))}{\pi(z-\bar w)}$。

**`00-CORE` §0.6 与「证明过多」检验**：见 §6，逐条。

---

## 1. 一致性与单调性

> **引理 15（一致性）** `THM`。设 $1<\lambda_1<\lambda_2$，$v\in L^2(I_{\lambda_1})$ 在 $I_{\lambda_2}$ 上按零延拓。则
> $QW_{\lambda_2}(v,v)=QW_{\lambda_1}(v,v).$

*证.* 由 `CC21-P2.1`，两个形式只在素数项上不同，差为 $-2\sum_{\lambda_1^2<n\le\lambda_2^2}\frac{\Lambda(n)}{\sqrt n}G_v(\log n)$。对这些 $n$ 有 $\log n>\log\lambda_1^2=2a_1=\mathrm{diam}\,I_{\lambda_1}$，而 $G_v(\log n)=\int v(x)v(x+\log n)dx$ 的两个支撑不相交，故恒为 $0$。阿基米德项与极点项完全不依赖 $\lambda$（只经由支撑）。$\square$

> **定理 16（单调性）** `THM`。$\epsilon_1$ 与 $\epsilon_2$ 在 $(1,\infty)$ 上**非增**。

*证.* 由引理 15，$\epsilon_j(\lambda)=\min\{QW(v,v)/\|v\|^2\}$ 是**同一个**泛函在约束集 $\{v:\mathrm{supp}\,v\subseteq I_\lambda,\ v\ \text{偶／奇}\}$ 上的极小；该约束集随 $\lambda$ 单调增大（按零延拓保持宇称）。$\square$

> ★ 这细化了 `CCM25-C3.7`／(3.27)：那里只断言 $\min\mathrm{Sp}\,QW_\lambda=\min(\epsilon_1,\epsilon_2)$ 递减（⚠️ 档案用 $\mu_\lambda$ 记这个谱底；本文的 $\mu_\lambda$ 一律指定理 1 的 Lévy 测度，两者不同），本定理给出**每个扇区各自**递减。两个递减函数之差可以变号，这正是下面要处理的。

---

## 2. 连续性

> **定理 17（连续性）** `THM`。$\epsilon_1,\epsilon_2$ 在 $(1,\infty)$ 上连续。

*证.* 固定 $\lambda_0>1$，固定宇称（记极小值为 $\epsilon(\lambda)$）。

**(a) 左连续。** 由定理 16，$\ell:=\lim_{\lambda\uparrow\lambda_0}\epsilon(\lambda)\ge\epsilon(\lambda_0)$。反向：给定 $\eta>0$，由 (H5) 取 $v\in C_c^\infty(I_{\lambda_0})$（再取其偶／奇部分——宇称投影在形式范数下有界，因为形式与反射对易），`\|v\|=1`，$QW_{\lambda_0}(v,v)<\epsilon(\lambda_0)+\eta$。因 $\mathrm{supp}\,v$ 紧含于 $I_{\lambda_0}$，对充分接近 $\lambda_0$ 的 $\lambda<\lambda_0$ 有 $\mathrm{supp}\,v\subseteq I_\lambda$，由引理 15 得 $\epsilon(\lambda)\le QW_\lambda(v,v)=QW_{\lambda_0}(v,v)<\epsilon(\lambda_0)+\eta$。令 $\eta\downarrow0$。

**(b) 右连续。** 由定理 16，$r:=\lim_{\lambda\downarrow\lambda_0}\epsilon(\lambda)\le\epsilon(\lambda_0)$。取 $\lambda_k\downarrow\lambda_0$ 与归一化的极小元 $v_k$（由 (H4) 存在），宇称正确，$\mathrm{supp}\,v_k\subseteq I_{\lambda_k}$。由定理 1，
$\mathcal E_{\lambda_k}(v_k)=QW_{\lambda_k}(v_k,v_k)+C_{\lambda_k}-\tfrac12\langle v_k,P\rangle^2+\tfrac12\langle v_k,N\rangle^2\le\epsilon(\lambda_0)+C_{\lambda_1}+\mu_v(\lambda_1)=:K,$
一致有界（用 $\tfrac12\langle v,N\rangle^2\le\mu_v\|v\|^2$，$\tfrac12\langle v,P\rangle^2\ge0$）。由 $\mathcal E_{\lambda}\ge\mathcal E_{\rm arch}$（$\mathcal E$ 的每一项非负），$\{v_k\}$ 在 $\mathcal E_{\rm arch}$ 的形式范数下有界；由 (H4) 该形式域紧嵌入 $L^2(I_{\lambda_1})$，故沿子列 $v_k\to v$ 于 $L^2$，`\|v\|=1`，宇称正确，且 $\mathrm{supp}\,v\subseteq\bigcap_kI_{\lambda_k}=I_{\lambda_0}$。

$QW_\lambda$ 的三部分对这一收敛都下半连续或连续：阿基米德部分是闭的非负形式（弱下半连续）；极点项是秩二、$L^2$-连续；素数项 $-2\sum_{n\le\lambda_k^2}c_nG_{v_k}(\log n)$ 中，`G` 是 $L^2$-连续的双线性型，而**新进入**的素数（若 $\lambda_0^2$ 恰为素数幂）满足 $\log n\to2a_0$ 且 $G_v(2a_0)=0$（支撑只交于一点），故其贡献 $\to0$。于是
$\epsilon(\lambda_0)\le QW_{\lambda_0}(v,v)\le\liminf_kQW_{\lambda_k}(v_k,v_k)=\lim_k\epsilon(\lambda_k)=r.\qquad\square$

> ⚠️ **(b) 中「新素数进入时连续」这一步是必须写的**：$C_\lambda$ 在 $\lambda^2=$ 素数幂处**有跳跃**，而 $QW_\lambda$ 没有——因为 $\mathcal E_\lambda$ 的对应跳跃恰好抵消它。定理 1 的分解让这一点变得显然：$\mathcal E_\lambda-C_\lambda\|v\|^2$ 中新增的是 $2c_n[\mathcal D_v(\log n)-\|v\|^2]=-2c_nG_v(\log n)$，而 $G_v(\log n)\to0$。**若不写成定理 1 的形式，这里很容易把一个连续量误判成跳跃量。**

---

## 3. 无交叉归约

> **定理 18** `THM`。令 $\Delta(\lambda):=\epsilon_2(\lambda)-\epsilon_1(\lambda)$，
> $\lambda_c:=\sup\{\Lambda>1:\Delta>0\ \text{于}\ (1,\Lambda)\}\in[\sqrt\rho,+\infty].$
> 则：
> **(i)** $\lambda_c\ge\sqrt\rho=1.15096392525776$（由阶段 2 的推论 11.1：窗口内完整 $QW_\lambda$ 正性改进，基态单且严格为正因而偶，故 $\Delta>0$ 严格）；
> **(ii)** $\Delta$ 在 $(1,\infty)$ 上连续（定理 17），故 $\{\Delta>0\}$ 开；
> **(iii)** 若 $\lambda_c<\infty$ 则 $\Delta(\lambda_c)=0$，即 $QW_{\lambda_c}$ 的最低特征值二重简并，本征空间由一个**偶**向量与一个**奇**向量张成。
> 
> ⟹ $\boxed{\ \text{A1(ii) 对一切 }\lambda>1\iff QW_\lambda\ \text{的基态从不出现偶／奇二重简并}\ }$

*证.* (i)(ii) 已述。(iii)：由 $\lambda_c$ 的定义存在 $\lambda_n\downarrow\lambda_c$ 使 $\Delta(\lambda_n)\le0$，连续性给 $\Delta(\lambda_c)\le0$；又 $\Delta>0$ 于 $(1,\lambda_c)$，连续性给 $\Delta(\lambda_c)\ge0$。故 $=0$。此时两个扇区各自的谱底相等且各自被取到，得二重简并与两个宇称的本征向量。$\square$

> ★ **这是本文件的主要结构性收获，三点值得记住。**
> 
> 1. **它第一次把阶段 2 的塑性数窗口用起来了**：窗口不再只是一段小区间上的孤立定理，而是一个**传播的起点**。
> 2. **它把 A1(ii) 从「对每个 $\lambda$ 的不等式」变成「一个一维的无交叉问题」**。交叉是余维一的事件，但两个能级住在**不同的对称扇区**，故不发生 von Neumann–Wigner 能级排斥——**这正是它不平凡的原因**，也正是不能靠通有性搪塞过去的地方。
> 3. **它与 `CvS25-A4` 是同一个场景换了参数**：那里的重数 $2$ 出现在 $N\to\infty$ 的极限里，这里出现在 $\lambda$ 的某个有限值上。⚠️ 但二者不可混用：`CvS25-A4` 是 $N$-截断的反例，与本定理的 $\lambda$-参数无关。

---

## 4. 导数双射与 Chebyshev 恒等式

> **引理 19** `THM`。$J u(x):=\int_{-a}^{x}u(s)\,ds$ 是从 $\{u\in L^2(I):u\ \text{奇}\}$ 到 $\{v\in H^1_0(I):v\ \text{偶}\}$ 的**双射**，逆为 $v\mapsto v'$。

*证.* $u$ 奇 ⟹ $\int_{-a}^au=0$ ⟹ $Ju(a)=0=Ju(-a)$，故 $Ju\in H^1_0$；又 $Ju(-x)=-\int_x^au(-s)ds=\int_x^au(s)ds=Ju(a)-Ju(x)=-Ju(x)+0$… 逐步：$Ju(-x)=\int_{-a}^{-x}u$，令 $s=-s'$ 得 $=\int_x^{a}u(-s')ds'=-\int_x^au(s')ds'=-[Ju(a)-Ju(x)]=Ju(x)$，故偶。反之 $v\in H^1_0$ 偶 ⟹ $v'$ 奇且 $J(v')=v$。$\square$

> **定理 20（恒等式）** `THM`。设 $u\ne0$ 奇，$v=Ju$，$F:=\hat v\in PW_a$（偶、实），$\hat u=itF$。记
> $m_0=\int_{\mathbb R}|F|^2dt,\quad m_2=\int_{\mathbb R}t^2|F|^2dt,\quad \hat\nu=\frac{|F|^2dt}{m_0},\quad \beta=E_{\hat\nu}[t^2]=\frac{m_2}{m_0}.$
> 则
> $\boxed{\ \mathcal R^-[u]-\mathcal R^+[Ju]=\frac{\mathrm{Cov}_{\hat\nu}\bigl(\Psi_\lambda,t^2\bigr)}{\beta}-\frac{\pi|F(i/2)|^2}{m_0}\Bigl(4+\frac1\beta\Bigr)\ }$
> 其中 $\mathcal R^\pm$ 是 $\mathsf M^\pm$ 的 Rayleigh 商（含 $-C_\lambda$）。

*证.* 由定理 1 与 Plancherel（$\|v\|^2=\frac{m_0}{2\pi}$，$\mathcal E_\lambda(v)=\frac1{2\pi}\int\Psi_\lambda|F|^2dt$）：
$\mathcal R^+[v]=\frac{\int\Psi_\lambda|F|^2dt+4\pi|F(i/2)|^2}{m_0}-C_\lambda,\qquad \mathcal R^-[u]=\frac{\int\Psi_\lambda t^2|F|^2dt-\pi|F(i/2)|^2}{m_2}-C_\lambda .$
这里用了三件事：$v$ 偶 ⟹ $\langle v,P\rangle=2\langle v,p\rangle=2F(i/2)$，故 $\tfrac12\langle v,P\rangle^2=2F(i/2)^2$；$u$ 奇 ⟹ $\langle u,N\rangle=2\langle u,p\rangle$，而分部积分（$v(\pm a)=0$）给 $\langle u,p\rangle=\int v'e^{x/2}=-\tfrac12\langle v,p\rangle=-\tfrac12F(i/2)$，故 $\tfrac12\langle u,N\rangle^2=\tfrac12F(i/2)^2$；以及 $F(i/2)=\int v(x)e^{x/2}dx$（解析延拓，$v$ 紧支故整）。相减并用 $\frac{I_2}{m_2}-\frac{I_0}{m_0}=\frac{\mathrm{Cov}_{\hat\nu}(\Psi_\lambda,t^2)}{\beta}$ 即得。$\square$

**数值验收**（§5 表 B）：该恒等式在 $\lambda^2=1.5,2.0,2.5$ 上到 $10^{-10}$。

> **推论 21（Chebyshev）** `THM`。$\Psi_\lambda(t)$ 与 $t^2$ 都是 $|t|$ 的非减函数，$\hat\nu$ 偶，故由 **Chebyshev 关联不等式**
> $\mathrm{Cov}_{\hat\nu}\bigl(\Psi_\lambda,t^2\bigr)\ \ge\ 0 .$
> （$\Psi_\lambda$ 的单调性：由定理 1 的 Lévy 表示 $\Psi_\lambda(t)=\int(1-\cos t\tau)\mu_\lambda(d\tau)$ 不直接给单调，但其阿基米德部分 $=\mathrm{Re}\,\psi(\tfrac14+\tfrac{it}2)-\psi(\tfrac14)$ 在 $|t|$ 中严格增；素数部分是 $1-\cos$ 之和，**不单调**。⚠️ 故推论 21 对纯阿基米德情形（$\lambda\le\sqrt2$）**无条件成立**；一般 $\lambda$ 须把素数部分单列，见下面的注。）

> ⚠️ **注（必须写清，否则是一个漏洞）**：$\Psi_\lambda=\Psi_{\rm arch}+\Psi_{\rm prime}$，$\Psi_{\rm arch}$ 在 $|t|$ 中严格增（$\theta''>0$），$\Psi_{\rm prime}(t)=2\sum_nc_n(1-\cos(t\log n))$ 振荡。故
> $\mathrm{Cov}_{\hat\nu}(\Psi_\lambda,t^2)=\underbrace{\mathrm{Cov}_{\hat\nu}(\Psi_{\rm arch},t^2)}_{\ \ge0\ \text{（Chebyshev）}}+\mathrm{Cov}_{\hat\nu}(\Psi_{\rm prime},t^2),$
> 第二项不定。**$\lambda\le\sqrt2$ 时第二项为零**（无素数原子，`B-SEMILOCAL-THRESHOLD`）。这是 $\sqrt2$ 在本纲领中的**第三次**独立出现（前两次见阶段 2 的定理 14 与 `B-SEMILOCAL-THRESHOLD`）。

> **推论 22（新的充分条件）** `THM`。若存在**一个**奇函数 $u\ne0$ 使 $\mathcal R^-[u]>\mathcal R^+[Ju]$，则 **A1(ii) 成立**。特别地，取 $u=u^-$（奇极小元，$\mathcal R^-[u^-]=\epsilon_2$）：
> $\epsilon_1\le\mathcal R^+[Ju^-]<\mathcal R^-[u^-]=\epsilon_2 .$
> 由定理 20，其自足形式是一条**纯 Paley–Wiener 的极值不等式**：对偶的 $0\ne F\in PW_a$、$\int t^2|F|^2<\infty$，
> $\boxed{\ \mathrm{Cov}_{\hat\nu}\bigl(\Psi_\lambda,t^2\bigr)\ >\ \frac{\pi|F(i/2)|^2}{\|F\|^2_{L^2(\mathbb R)}}\bigl(1+4E_{\hat\nu}[t^2]\bigr)\ }\tag{PW}$
> **(PW) 中不含算子、不含谱、不含 $\zeta$ 的零点**：只有 Lévy 指数 $\Psi_\lambda$、点 `i/2`、与 Paley–Wiener 约束。

**两条配套的初等界**（`THM`，用于将来定量化）：

- **再生核界**：$PW_a$ 的再生核 $K_a(z,w)=\frac{\sin(a(z-\bar w))}{\pi(z-\bar w)}$ 给 $K_a(\tfrac i2,\tfrac i2)=\frac{\sinh a}{\pi}$，故
  $\frac{\pi|F(i/2)|^2}{\|F\|^2}\le\sinh a=\tfrac12(\lambda-\lambda^{-1}),$
  等号当且仅当 $F\propto K_a(\cdot,\tfrac i2)$，即 $v\propto p|_I$。（等价地：Cauchy–Schwarz $\langle v,p\rangle^2\le\|v\|^2\|p\|^2$，$\|p\|^2=\lambda-\lambda^{-1}$。）
- **Paley–Wiener 不能过度集中**：$F\in PW_a$ 不能集中在宽度 $\ll\pi/a$ 的频窗内（Slepian），故 $\hat\nu$ 的展布有下界，$\mathrm{Cov}_{\hat\nu}(\Psi_{\rm arch},t^2)$ 有非平凡下界。**(PW) 的机制就是这两条的竞争。**

---

## 5. 数值

引擎：阶段 1–2 建立的实空间 Dirichlet 引擎（$M=1400$–$1600$ 中点网格，双精度）。⚠️ 该引擎对 $\lambda^2\le2.5$ 的指数小量可靠；$\lambda^2\ge3$ 时 $\epsilon_1$ 已落到离散噪声底（出现负值），故只把 $\lambda^2\le2.5$ 的行当数据，$\lambda^2=3$ 的行只作趋势参考。$\lambda^2=5,9,13$ 的符号结论由 mpmath 频带引擎提供（阶段 1–2 表 E）。

**表 A（推论 22 的充分条件，逐 $\lambda$）**

| $\lambda^2$ | $\epsilon_1$ | $\epsilon_2$ | $\mathcal R^+[Ju^-]$ | $\mathcal R^+[Ju^-]/\epsilon_1$ | $\epsilon_2/\mathcal R^+[Ju^-]$ | 条件成立？ |
| --- | --- | --- | --- | --- | --- | --- |
| 1\.2000 | $5.200\times10^{-1}$ | $1.4233$ | $6.627\times10^{-1}$ | 1\.27 | 2\.15 | ✅ |
| 1\.3247 | $2.516\times10^{-1}$ | $9.892\times10^{-1}$ | $3.593\times10^{-1}$ | 1\.43 | 2\.75 | ✅ |
| 1\.5000 | $9.027\times10^{-2}$ | $6.211\times10^{-1}$ | $1.571\times10^{-1}$ | 1\.74 | 3\.95 | ✅ |
| 1\.8000 | $9.390\times10^{-3}$ | $2.437\times10^{-1}$ | $2.752\times10^{-2}$ | 2\.93 | 8\.85 | ✅ |
| 2\.0000 | $1.329\times10^{-3}$ | $7.307\times10^{-2}$ | $3.493\times10^{-3}$ | 2\.63 | 20\.9 | ✅ |
| 2\.2000 | $2.305\times10^{-4}$ | $1.761\times10^{-2}$ | $5.659\times10^{-4}$ | 2\.46 | 31\.1 | ✅ |
| 2\.5000 | $1.006\times10^{-5}$ | $1.688\times10^{-3}$ | $2.732\times10^{-5}$ | 2\.72 | 61\.8 | ✅ |

⭐ **两条读法**：(1) 导数双射给出的偶试验向量 $Ju^-$ **与真实偶极小元只差一个 $1.3$–$2.9$ 倍的因子**，而所需的裕量是 $\epsilon_2/\epsilon_1\sim10^2$–$10^3$ ⟹ **裕量是一个不断增大的因子，不是一个不断缩小的差**。(2) 这与 `A-PARITY-SANDWICH` 的失效形成鲜明对照：那里两端 $O(1)$、待判定量指数小；这里三个量**同为指数小**，比较是同量级的。

**表 B（定理 20 的恒等式与两侧量级）**

| $\lambda^2$ | Chebyshev 项 $\frac{\mathrm{Cov}}{\beta}$ | 极点代价 | 差 | 恒等式残差 |
| --- | --- | --- | --- | --- |
| 1\.5 | $1.0747$ | $6.106\times10^{-1}$ | $4.640\times10^{-1}$ | $6.3\times10^{-12}$ |
| 2\.0 | $1.1262$ | $1.0567$ | $6.958\times10^{-2}$ | $9.3\times10^{-11}$ |
| 2\.5 | $1.2325$ | $1.2308$ | $1.661\times10^{-3}$ | $2.6\times10^{-10}$ |

⚠️ **诚实标注**：恒等式的**两侧都是 $O(1)$**，其差随 $\lambda$ 指数变小——**这是 $O(1)$ 相消的第三个独立实例**（前两个：Markov 重排＝夹逼，见阶段 1–2 定理 7；买断，见命题 16／17）。所以 (PW) 虽然形状干净，但**紧**：证它需要一条不损失 $O(1)$ 的论证。

**表 C（逐点检验：$D[u]:=\mathcal R^-[u]-\mathcal R^+[Ju]$ 对一切奇 $u$）**

每个 $\lambda$ 用 585 个测试向量：奇块的前 60 个本征向量 · 200 个随机奇函数 · 24 个正弦模 · 最坏方向 $u=N=2\sinh\frac x2$ · 300 个最低 12 个奇本征向量的随机组合。

| $\lambda^2$ | 测试数 | 违例数 | $\min D$ | $D$ 在奇极小元处 |
| --- | --- | --- | --- | --- |
| 1\.2 | 585 | **0** | $5.203\times10^{-1}$ | $7.606\times10^{-1}$ |
| 1\.5 | 585 | **0** | $2.664\times10^{-1}$ | $4.640\times10^{-1}$ |
| 2\.0 | 585 | **0** | $6.958\times10^{-2}$ | $6.958\times10^{-2}$ |
| 2\.5 | 585 | **0** | $1.661\times10^{-3}$ | $1.661\times10^{-3}$ |
| 3\.0 | 585 | **0** | $1.481\times10^{-5}$ | $1.481\times10^{-5}$ |

⟹ **实测 (PW) 不只在极小元处成立，而是逐点成立**；且 $\lambda^2\ge2$ 时下确界恰在奇极小元处取到（故 (PW) 与 A1(ii) 在那里同样紧）。

**表 D（CLAIM 13：$\mathcal M_w$ 的特征值衰减，判否「有效秩二」）**

| $\lambda^2$ | $\theta_1,\dots,\theta_6$（$\mathcal M_w$） | 相邻比 $\theta_{j+1}/\theta_j$ | $\#\{\theta_j>10^{-k}\}$，$k=3,6,10,15$ |
| --- | --- | --- | --- |
| 2 | 1\.230, 0.611, 0.227, 0.0736, 0.0223, 0.00645 | 0\.497→0.270 | 7, 12, 18, 25 |
| 9 | 1\.300, 0.659, 0.237, 0.0734, 0.0212, 0.00584 | 0\.507→0.255 | 7, 12, 18, 24 |

⟹ 几何衰减，公比 $\to\approx0.26$；外推到坠落尺度 $10^{-30}$ 需 $j\approx50$。**「有效秩 $=2$」判否。** 且（`THM`，初等）**任何秩一下界 $2\mathcal M_\mu\succeq2\theta|h\rangle\langle h|$ 都给不出 $\mu_k\ge e_{k+1}$**：秩一正扰动的久期根**严格落在** $(e_k,e_{k+1})$ 内。故观察到的严格交错 $e_{k+1}<\mu_k<e_{k+2}$ 需要**有效秩 $\ge2$ 的壁垒 ＋ 关于重叠的额外信息**，而有效秩本身（$\approx50$）并不决定移位量。**`A1-P2` 的机制读法作废；交错本身仍是 `NUM`。**

**表 E（可搬的严格双侧界，`THM`）** 设 $\theta_1\ge\theta_2\ge\cdots$ 为 $\mathcal M_\mu$ 的特征值。则对每个 $r\ge0$、每个 $k$：
$e_k\ \le\ \mu_k\ \le\ e_{k+r}+2\theta_{r+1}\qquad(\lambda\le\sqrt2\ \text{时左端由定理 14}).$
*证.* 右：$2\mathcal M_\mu\preceq2\sum_{j\le r}\theta_j|h_j\rangle\langle h_j|+2\theta_{r+1}$，再用秩 $r$ 正扰动的交错 $\lambda_k(A+\text{rank-}r\succeq0)\le\lambda_{k+r}(A)$ 与 Weyl。$\square$

---

