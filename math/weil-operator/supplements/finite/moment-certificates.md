---
rev: 10
route: A
area: finite
records: [A-AN-CLOSED-FORM, A-CLOSED-MOMENTS, A-M1-M2-CLOSED-FORMS, A-MOMENT-GROWTH, A-MOMENT-HIERARCHY, A-MOMENT-STRUCTURE, A-audit_two-CERTIFIED, UNVER-MOMENT-GROWTH, UNVER-MOMENTS-K3]
supersedes: []
outcome: ADVANCE
summary: 矩层级的证书与结构：$N\in\mathrm{Dom}(QW_0)$ 且 $h=QW_0N$ 逐点初等（`A-AN-CLOSED-FORM`）；$m_1$、$m_2$ 的闭式与严格包络（`A-M1-M2-CLOSED-FORMS`）；$R_2<1$ 于 $\lambda^{2}\in\{2.3,\dots,2.448\}$ 逐点证书（`A-audit_two-CERTIFIED`，不扩窗）；$QW_0=A_0-\sum c_nS_n$，$m_1$ 一次、$m_2$ 二次于素数权（`A-MOMENT-STRUCTURE`）；增长猜想 `A-MOMENT-GROWTH` 与缺口 `UNVER-MOMENT-GROWTH`、`UNVER-MOMENTS-K3`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：N 在算子域及 QW0 N=h 的逐点初等闭式；m1 的 Li2 闭式、m2 的一维严格积分、对数端点 h0；矩对原子权的一/二次多项式结构；7个格点 audit_two<1 证书及解析向量归约。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（阶段 3）：矩的闭式与矩层级证书——$(\mathcal A\tilde N)(x)$ 的初等闭式（`theorem_seventy_one` 结清）、$N\in\mathrm{Dom}(QW_0)$、$m_1$ 的二重对数闭式、$m_2$ 的严格一维积分、$k=2$ Gauss–Radau 证书 $R_2<1$ 于 $\lambda^{2}\le2.448$、矩序列的算术结构

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-AN-CLOSED-FORM` `THM`
> - `A-CLOSED-MOMENTS` `THM`
> - `A-M1-M2-CLOSED-FORMS` `THM`
> - `A-MOMENT-GROWTH` `CONJ`
> - `A-MOMENT-HIERARCHY` `THM-COND`；前提 `UNVER-ODD-SECTOR-TESTS` `OPEN`
> - `A-MOMENT-STRUCTURE` `THM`
> - `A-audit_two-CERTIFIED` `THM-CA`
> - `UNVER-MOMENT-GROWTH` `OPEN`
> - `UNVER-MOMENTS-K3` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - 标题与 §0 中「$R_2<1$ 于 $\lambda^{2}\le2.448$」，以及 P3.2 的「真值门槛 $\lambda^{2}\approx2.4484$」：证书只在格点 $\lambda^{2}\in\{2.3,2.35,2.4,2.44,2.445,2.447,2.448\}$ 上成立（`A-audit_two-CERTIFIED` `THM-CA`，逐点，不粘合），不是区间结论；$2.4484$ 是 $k=2$ Gauss–Radau 判据的饱和点（$R_2(2.45)=1.0029$），不是 A1(ii) 的阈值：A1(ii) 于 $1<\lambda^{2}\le4.5$ 由 `A-WINDOW-CERTIFIED` `THM-CA` 给出。

**目标** A1（`CCM25-GAP1`：$QW_\lambda$ 谱底单、本征向量偶）· **性质** 第五次尝试 · 历史记录 · 按 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §6「阶段 3 · 矩的闭式与矩层级证书（结构目标）」（P3.1 闭式与 `A-CLOSED-MOMENTS`(d) 的更正；P3.2 $R_2<1$ 的认证；P3.3 矩序列的分析问题）。
**前置** `route-a/legacy/attempts/finite/blind-hyperplane-and-moments.md`（定理 27／27′：矩层级；注 27.1：`A1-P12`）、`route-a/legacy/attempts/finite/completeness-obstruction.md`（定理 35：$W$、$G_N$、$m_0$、$m_1$ 的 $\tau$-积分形式）、`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md`（§4.2 更正、§5.2 候选闭式、§5.3 门槛；命题 A＝`A-BS-UNCONDITIONAL`）、`route-a/legacy/attempts/finite/block-lower-bound.md` 与 `route-a/legacy/attempts/finite/refined-tails-window.md`（$\underline\alpha_2$ 的块下界机器、$\bar\epsilon_1$ 的增广 Ritz 上界）。本文只写**新增**的东西。
**引擎** `route-a/legacy/attempts/finite/moment-certificates--engine-m.py`（引擎 M：矩的 256 位球算术引擎，本文件承重）、`route-a/legacy/attempts/finite/moment-certificates--engine-d3.py`（引擎 D3：**从定义出发**的 mpmath 独立实现，不用闭式）、`route-a/legacy/attempts/finite/moment-certificates--certs.py`（$R_2$ 证书驱动，调用 `route-a/legacy/attempts/finite/refined-tails-window.md` 的 arb 引擎）、`route-a/legacy/attempts/finite/moment-certificates--checks.py`（复核 audit_ten-1…audit_ten-6）、`route-a/legacy/attempts/finite/moment-certificates--loglaw.py`（audit_ten-7）、`route-a/legacy/attempts/finite/moment-certificates--m1check.py`（定理 3 的 40 位数值核验）；证书文件 `route-a/legacy/attempts/finite/moment-certificates--certs.jsonl`（7 点）、`route-a/legacy/attempts/finite/moment-certificates--control.jsonl`（控制对象）、日志 `route-a/legacy/attempts/finite/moment-certificates.out.txt`。

---

## 0. 一句话结论

**阶段 3 的三个子目标全部结清，其中两个是纯数学、一个是球算术证书。**

**P3.1（闭式，`theorem_seventy_one` 结清）.** $N=2\sinh\frac x2$ 在 $QW_0$ 的**算子定义域**内（不只是形式域），且 $h:=QW_0N$ 逐点初等（定理 1）：

$$h(x)=N(x)\big[W(a-x)+W(a+x)\big]+e^{x/2}\big[\Phi_1(a+x)-\Phi_2(a-x)\big]-e^{-x/2}\big[\Phi_1(a-x)-\Phi_2(a+x)\big]-C_0N(x)-\sum_jc_j\big[\tilde N(x+\ell_j)+\tilde N(x-\ell_j)\big],\tag{0.1}$$

$W(u)=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})$，$\Phi_{1,2}$ 是 $z=e^{u/2}$ 的对数与反正切（(2.4)）。于是 $m_2=\lVert QW_0^-N\rVert^{2}=2\int_0^ah^{2}$ 是一个**初等被积函数的一维积分**（端点 $\log^{2}$ 奇性可积、可严格包络，定理 2 与引理 T），而 $m_1$ 的 $\tau$-积分求和成**二重对数闭式**（定理 3；`A-CLOSED-MOMENTS`(d) `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 更正的最终形式）。三者在 256 位球算术里一秒算完；闭式与「从定义直接数值积分」的独立实现逐点相符到 $10^{-30}$（audit_ten-1）。

**P3.2（证书）.** $k=2$ 的 Gauss–Radau 界有一个五行的初等证明（定理 4：Hermite 插值余项的符号）。以 `route-a/legacy/attempts/finite/refined-tails-window.md` 机器给出的严格 $\underline\alpha_2$（块下界）与 $\bar\epsilon_1$（增广 Ritz）为输入，在 $\lambda^{2}\in\{2.3,2.35,2.4,2.44,2.445,2.447,2.448\}$ 上**认证** $R_2<1$（表 10.1；$R_2=0.7049,\ 0.8107,\ 0.9104,\ 0.9854,\ 0.9945,\ 0.99816,\ 0.99996$），因而 A1(ii) 在这 7 点由**矩路线**独立成立（定理 5，`THM-CA`）。真值门槛 $\lambda^{2}\approx2.4484$（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 估计 $2.448$）被贴到 $4\times10^{-4}$ 之内——$\underline\alpha_2$ 的损失（$1.5$–$5\times10^{-5}$）小到不再是瓶颈。控制对象上判别法**正确地拒绝**（$c<0$；§4.3）。

**P3.3（结构）.** $QW_0=A_0-\sum_nc_nS_n$（$A_0$ 无原子算子，$S_n$ 平移压缩），故 $m_1$ 是原子权 $c_n$ 的**一次**多项式、$m_2$ 是**二次**多项式，系数都是只依赖 $(a,\ell_n)$ 的阿基米德积分（定理 6，表 10.2 给出 $\lambda^{2}=2.44,4.5$ 的全部系数）；$h$ 在端点的渐近 $h(x)=\frac{N(a)}2\log\frac1{a-x}+h_0+o(1)$ 有显式 $h_0$（命题 5）；$m_2\le\frac1{2\pi}\int|\hat N|^{2}\Theta_\lambda^{2}$（引理 7）。`A1-P12`（Carleman 确定性）归约为「$N$ 是 $QW_0^-$ 的解析向量」（引理 8）；其精确形式（猜想 5.4：$((QW_0^-)^{j}N)(x)\sim N(a)\kappa_j\log^{j}\frac1{a-x}$，$\kappa_j=\binom{2j}{j}4^{-j}$）在 $j=1$ 已证、$j=2$ 数值核到 $10^{-10}$（audit_ten-7：系数 $\frac34\cdot\frac{N(a)}2$）。

**边界（诚实的评估，§6）.** 矩路线在这 7 点认证的 A1(ii) 早已在 `A-WINDOW-CERTIFIED`（$\lambda^{2}\le4.5$，第 8–9 轮直接证书）之内，且 $k=2$ 在 $2.4484$ 饱和；本文件的价值是**结构性的**（计划原文：「结构目标」）——A1(ii) 在 $\lambda^{2}\le2.448$ 上化为**三个闭式数**加两个谱界的一个不等式，算术只通过 $c_2=\log2/\sqrt2$ 多项式地进入 $m_1,m_2$、并通过 $\alpha_2,\epsilon_1$ 进入。不建议做 $k\ge3$（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §6.1 已列为不要重走）。

---

## CLAIM · HYP · DEP（本文件作出的数学陈述）

| # | CLAIM | HYP（前提） | DEP（溯源） | 状态 |
|---|---|---|---|---|
| C1 | 定理 1：$N\in\mathrm{Dom}(QW_0)$，$QW_0N=\mathbf 1_I\Psi(D)\tilde N-C_\lambda N$；$\Psi(D)\tilde N$ 在 $(-a,a)$ 上等于绝对收敛的对称化积分 $(\mathcal A\tilde N)(x)$，且有闭式 (2.5)；于是 $h=QW_0N$ 由 (0.1) 给出 | `A-LEVY-DIRICHLET`（形式 $\int\mathcal D_v\,d\mu_\lambda-C_\lambda\|v\|^{2}$ 及其 Fourier 符号 $\Psi$）；Kato 第一表示定理；Plancherel | `A-LEVY-DIRICHLET` | `THM` |
| C2 | 定理 2 与引理 T：$m_2=\|h\|^{2}=2\int_0^ah^{2}$，$|h(x)|\le B_0+\frac{N(a)}2\log\frac1{a-x}$（$0\le x<a$），端点小片的显式积分界；$m_2$ 是可严格包络的一维积分 | C1 | `A-MOMENT-HIERARCHY` | `THM` |
| C3 | 定理 3：$\int_0^{2a}(m_0-G_N)w\,d\tau=F(e^{a})-F(1)$，$F$ 含 $\mathrm{Li}_2$；$m_1$ 的完全闭式；`A-CLOSED-MOMENTS`(d) 的 $k$-级数被闭式取代 | `A-CLOSED-MOMENTS`(a)(b)(c) 与 (d) 的 $\tau$-积分形式 | `A-CLOSED-MOMENTS` | `THM` |
| C4 | 定理 4：$k=2$ 的 Gauss–Radau 界 $\int\frac{d\tilde\rho}{s+c}\le\frac{w_0}c+\frac{w_1}{s_1+c}\le\frac{\tilde m_0}c$ 的初等证明；推论：$g(\epsilon_1)\le R_2$ | $\tilde m_1>0$，$c>0$（球算术逐点验证） | `A-MOMENT-HIERARCHY` | `THM` |
| C5 | 定理 5：在 7 个格点 $R_2<1$ 且 $c>0$，故 A1(ii) 在这些点由矩路线成立 | C1–C4；球算术证书（表 10.1）；第 8–9 轮的 $\underline\alpha_2$、$\bar\epsilon_1$ 机器；`A-BS-UNCONDITIONAL` | `A-MOMENT-HIERARCHY` | `THM-CA` |
| C6 | 命题 5：$h(x)-\frac{N(a)}2\log\frac1{a-x}\to h_0$（$x\to a^-$），$h_0$ 显式 | C1 | — | `THM` |
| C7 | 定理 6：$QW_0=A_0-\sum_nc_nS_n$；$m_1=\mathcal E_{\rm arch}(N)-C_0m_0-2\sum_nc_nG_N(\ell_n)$；$m_2=Q_0-2\sum_nc_nQ_1^{(n)}+\sum_{n,n'}c_nc_{n'}Q_2^{(nn')}$，系数为阿基米德积分 | C1 | `A-LEVY-DIRICHLET` | `THM` |
| C8 | 引理 7：$\tilde v\in\mathrm{Dom}\,\Psi(D)\Rightarrow v\in\mathrm{Dom}(QW_0)$，$QW_0v=\mathbf 1_I\Psi(D)\tilde v-C_\lambda v$，$\|QW_0v\|\le\|(\Psi(D)-C_\lambda)\tilde v\|$；引理 8：$N$ 为 $QW_0^-$ 的拟解析向量 $\Rightarrow\rho_N$ 确定 | Carleman 判据（Stieltjes 型） | `A-MOMENT-HIERARCHY` | `THM` |
| C9 | 猜想 5.4（`A1-P12` 的精确形式）：$((QW_0^-)^{j}N)(x)=N(a)\kappa_j\log^{j}\frac1{a-x}+O(\log^{j-1})$，$\kappa_j=\binom{2j}j4^{-j}$；$\lim m_{2j}^{1/(2j)}/j=e^{-1}$；$N$ 解析向量 | 首阶对数演算（§5.4，启发式） | — | `CONJ` |
| C10 | 两份实现相符（audit_ten-1…audit_ten-3、audit_ten-6）；$k$-级数截断律再次核实（audit_ten-4）；引理 7 的数值（audit_ten-5）；$j=2$ 的对数律（audit_ten-7） | — | — | `NUM` |

**状态传播.** C5 的最弱输入是球算术证书（`THM-CA`）与第 8–9 轮的证书机器（`THM-CA`）；不含 `THM-COND`。C1–C4、C6–C8 为纯数学。C9 是猜想，只影响定理 27′ 的**完备性**方向，不影响任何证书。

### 0.5 完备性检验（`00-CORE` 的 `Q-CONTROL`，两问都跑）

**（a）我的陈述在控制对象上成立吗？** 定理 1–4、6–8 对**任意**对称有限原子测度（Beurling 系统）逐字成立——证明里没有用到 $\ell_j=\log n$ 或 $c_j=\Lambda(n)/\sqrt n$。数值上：控制对象（$\lambda^{2}=2.3$，单原子 $(\log2.2,\log2.2/\sqrt{2.2})$，`route-a/legacy/attempts/finite/refined-tails-window.md` §5.4）上闭式 (0.1) 与从定义直接积分的 $h$ 相差 $\le10^{-30}$，$m_1$ 闭式与 $\langle N,h\rangle$ 一致，$m_2$ 两种求积一致（audit_ten-6）。**通过。**

**（b）我的目标在控制对象上成立吗？** 不成立（A1(ii) 在那里为假：`route-a/legacy/attempts/finite/refined-tails-window.md` 严格认证 $\epsilon_2\le-0.094089<-0.001520\le\epsilon_1$）。矩路线必须**拒绝**——它拒绝了，且拒绝的方式正是 `A-BS-UNCONDITIONAL` 的第一个子句：$\alpha_2\le-0.07430$（朴素 Ritz 上界）$<\epsilon_1$，故 $c=\underline\alpha_2-\bar\epsilon_1=-0.0734<0$，定理 4 不适用（§4.3）。**通过。** 对比：真素数系统在同一 $\lambda^{2}=2.3$ 处 $c=+0.0247$、$R_2=0.705$。

---

## 1. 记号与已知事实

$I=[-a,a]$，$L=2a=\log\lambda^{2}$；$N(x)=2\sinh\frac x2$，$\tilde v$ 是零延拓；$N(a)=2\sinh\frac a2$。$\mu=\mu_\lambda=w\,d\tau+\sum_jc_j(\delta_{\ell_j}+\delta_{-\ell_j})$，$w(\tau)=\frac{e^{|\tau|/2}}{2|\sinh\tau|}=\sum_{k\ge0}e^{-b_k|\tau|}$，$b_k=2k+\frac12$，$(\ell_j,c_j)=(\log n,\Lambda(n)/\sqrt n)$，$1<n<\lambda^{2}$（$n=\lambda^{2}$ 的边界原子对 $QW_0$ 贡献为零，见定理 6(a) 后的注）。$C_0=-\psi(\frac14)+\log\pi$，$C_\lambda=C_0+2\sum_jc_j$。

形式：$\mathcal E(v)=\int_{\mathbb R}\mathcal D_v(\tau)\mu(d\tau)$，$\mathcal D_v(\tau)=\frac12\|\tilde v(\cdot+\tau)-\tilde v\|^{2}_{L^{2}(\mathbb R)}$；$\mathfrak q(v)=\mathcal E(v)-C_\lambda\|v\|^{2}$ 在 $\mathrm{Dom}[\mathfrak q]=\{v\in L^{2}(I):\mathcal E(v)<\infty\}$ 上闭、下有界，$QW_0$ 是其自伴算子（`A-LEVY-DIRICHLET`）。Fourier 约定 $\hat f(\xi)=\int f(x)e^{-i\xi x}dx$，$\|f\|^{2}=\frac1{2\pi}\int|\hat f|^{2}$。符号

$$\Psi(\xi)=\int_{\mathbb R}(1-\cos\xi\tau)\,\mu(d\tau)=\Psi_{\rm arch}(\xi)+2\sum_jc_j(1-\cos\xi\ell_j),\qquad\Psi_{\rm arch}(\xi)=\sum_{k\ge0}\frac{2\xi^{2}}{b_k(b_k^{2}+\xi^{2})}=\Theta_{\rm arch}(\xi)+C_0,$$

$\Theta_{\rm arch}(\xi)=\mathrm{Re}\,\psi(\frac14+\frac{i\xi}2)-\log\pi$；于是 $\Psi-C_\lambda=\Theta_\lambda:=\Theta_{\rm arch}-2\sum_jc_j\cos(\xi\ell_j)$，且（`A-LEVY-DIRICHLET`，Plancherel 与 Tonelli）

$$\mathcal E(v)=\frac1{2\pi}\int_{\mathbb R}|\hat{\tilde v}(\xi)|^{2}\Psi(\xi)\,d\xi,\qquad \mathcal E(u,v)=\frac1{2\pi}\int\overline{\hat{\tilde u}}\,\hat{\tilde v}\,\Psi\,d\xi\quad(u,v\in\mathrm{Dom}[\mathfrak q]).\tag{1.1}$$

$\Psi(D)$ 记 $L^{2}(\mathbb R)$ 上符号为 $\Psi$ 的 Fourier 乘子（自伴、非负），$\mathrm{Dom}\,\Psi(D)=\{f:\int|\hat f|^{2}\Psi^{2}<\infty\}$。

矩层级（历史记录定理 27）：$\rho_N$ 是 $N$ 关于 $QW_0^-$ 的谱测度，$\mathrm{supp}\,\rho_N\subset[\alpha_2,\infty)$，$m_j=\int\mu^{j}d\rho_N$；$m_0=\|N\|^{2}=4(\sinh a-a)$，$m_1=\langle N,QW_0N\rangle=\mathcal E(N)-C_\lambda m_0$（形式域即可），$m_2=\|QW_0^-N\|^{2}$（**需要** $N\in\mathrm{Dom}(QW_0)$，否则 $m_2=\infty$——这正是定理 1 要证的）。$g(E)=\frac12\langle N,(QW_0^--E)^{-1}N\rangle=\frac12\int\frac{d\rho_N(\mu)}{\mu-E}$（$E<\alpha_2$），`A-BS-UNCONDITIONAL`：A1(ii) $\iff[\epsilon_1<\alpha_2\wedge g(\epsilon_1)<1]$。

定理 35（`A-CLOSED-MOMENTS`）：$W(u)=\int_u^\infty w=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})$；$G_N(\tau)=\int\tilde N(x)\tilde N(x+\tau)dx=4\sinh(a-\frac\tau2)-2(2a-\tau)\cosh\frac\tau2$（$0\le\tau\le2a$）；$\phi(\tau):=\mathcal D_N(\tau)=m_0-G_N(\tau)$（$0\le\tau\le2a$），$=m_0$（$\tau\ge2a$）；$\mathcal E(N)=2\int_0^{2a}\phi w\,d\tau+2m_0W(2a)+2\sum_jc_j\phi(\ell_j)$。

---
## 2. 定理 1：$N$ 在算子定义域内，$QW_0N$ 的闭式（`theorem_seventy_one` 结清）

**引理 2.1（符号的增长）.** $0\le\Psi_{\rm arch}(\xi)\le17+\log(1+|\xi|)$，故 $0\le\Psi(\xi)\le17+4\sum_jc_j+\log(1+|\xi|)$ 对一切 $\xi\in\mathbb R$。

*证.* 项 $\frac{2\xi^{2}}{b(b^{2}+\xi^{2})}\le\frac2b\min\{1,\xi^{2}/b^{2}\}$。对 $|\xi|\ge1$：$\sum_{b_k\le|\xi|}\frac2{b_k}\le4+\sum_{1\le k\le|\xi|/2}\frac1k\le5+\log|\xi|$；$b_k$ 的间距为 $2$，故 $\sum_{b_k>|\xi|}b_k^{-3}\le|\xi|^{-3}+\frac12\int_{|\xi|}^\infty t^{-3}dt$，于是 $\sum_{b_k>|\xi|}\frac{2\xi^{2}}{b_k^{3}}\le\frac2{|\xi|}+\frac12\le\frac52$；合计 $\le8+\log|\xi|$。对 $|\xi|<1$：$\Psi_{\rm arch}(\xi)\le2\sum_kb_k^{-3}\le2\big(8+\sum_{k\ge1}(2k)^{-3}\big)=16+\frac{\zeta(3)}4<17$。原子部分 $\le4\sum_jc_j$。$\square$

（常数无关紧要，只需 $\Psi=O(\log)$；这也是 `A-LEVY-DIRICHLET` 里 $\Theta_{\rm arch}\sim\log|t|$ 的定量版。）

**引理 2.2（$\hat{\tilde N}$）.** $\hat{\tilde N}(\xi)=-4i\,\dfrac{\frac12\cosh\frac a2\,\sin(a\xi)-\xi\sinh\frac a2\,\cos(a\xi)}{\frac14+\xi^{2}}$，故 $|\hat{\tilde N}(\xi)|\le\dfrac{2\cosh\frac a2+4|\xi|\sinh\frac a2}{\frac14+\xi^{2}}$，从而 $\int|\hat{\tilde N}|^{2}(1+\Psi)^{2}d\xi<\infty$：$\tilde N\in\mathrm{Dom}\,\Psi(D)$，特别地 $N\in\mathrm{Dom}[\mathfrak q]$。

*证.* $\int_{-a}^{a}2\sinh\frac x2e^{-i\xi x}dx=-4i\int_0^{a}\sinh\frac x2\sin(\xi x)\,dx$，而 $\int\sinh(bx)\sin(cx)dx=\frac{b\cosh(bx)\sin(cx)-c\sinh(bx)\cos(cx)}{b^{2}+c^{2}}$（$b=\frac12$，$c=\xi$）。可积性由引理 2.1 的对数增长与 $|\hat{\tilde N}|^{2}=O(\xi^{-2})$。$\square$

**定理 1.** 设 $g:=\Psi(D)\tilde N\in L^{2}(\mathbb R)$。

**(i)** $N\in\mathrm{Dom}(QW_0)$，且 $QW_0N=\mathbf 1_I\,g-C_\lambda N$。

**(ii)** 对每个 $x\in(-a,a)$，积分
$$(\mathcal A\tilde N)(x):=\int_{\mathbb R}\Big[\tilde N(x)-\tfrac12\big(\tilde N(x+\tau)+\tilde N(x-\tau)\big)\Big]\mu(d\tau)\tag{2.1}$$
绝对收敛，$x\mapsto(\mathcal A\tilde N)(x)$ 在 $(-a,a)\setminus\{\pm|a-\ell_j|\}$ 上连续（在原子断点处有跳跃，来自 $\tilde N(x\pm\ell_j)$），且 $g=\mathcal A\tilde N$ 几乎处处于 $(-a,a)$。

**(iii)** 对 $x\in(-a,a)$，
$$(\mathcal A\tilde N)(x)=N(x)\big[W(a-x)+W(a+x)\big]+e^{x/2}\big[\Phi_1(a+x)-\Phi_2(a-x)\big]-e^{-x/2}\big[\Phi_1(a-x)-\Phi_2(a+x)\big]+\sum_jc_j\big[2N(x)-\tilde N(x+\ell_j)-\tilde N(x-\ell_j)\big],\tag{2.5}$$
其中，记 $Z=e^{u/2}$，
$$\Phi_1(u)=-\log\frac{Z+1}2+\frac12\log\frac{Z^{2}+1}2+\arctan Z-\frac\pi4,\qquad\Phi_2(u)=\log\frac{Z+1}2+\frac12\log\frac{Z^{2}+1}2-\arctan Z+\frac\pi4\qquad(u\ge0).\tag{2.4}$$

**推论.** $h:=QW_0N$ 由 (0.1) 给出（用 $C_\lambda=C_0+2\sum_jc_j$ 合并原子项），$h$ 是奇函数，在 $(-a,a)\setminus\{\pm|a-\ell_j|\}$ 上实解析（在 $\pm|a-\ell_j|$ 处有跳跃，来自 $\tilde N(x\pm\ell_j)$），在 $\pm a$ 处有对数奇性（引理 T），$h\in L^{2}(I)$。

*证.* **(i)** 对任意 $u\in\mathrm{Dom}[\mathfrak q]$，由 (1.1) 与引理 2.2，
$$\mathcal E(u,N)=\frac1{2\pi}\int\overline{\hat{\tilde u}}\,\big(\Psi\hat{\tilde N}\big)\,d\xi=\langle\tilde u,g\rangle_{L^{2}(\mathbb R)}=\langle u,\mathbf 1_Ig\rangle_{L^{2}(I)}$$
（中间一步是 Plancherel：$\hat g=\Psi\hat{\tilde N}\in L^{2}$，$\hat{\tilde u}\in L^{2}$）。于是 $\mathfrak q(u,N)=\langle u,\mathbf 1_Ig-C_\lambda N\rangle$ 对**全部** $u\in\mathrm{Dom}[\mathfrak q]$ 成立，由第一表示定理（Kato, *Perturbation Theory*, VI-§2.1 定理 2.1 (iii)）得 $N\in\mathrm{Dom}(QW_0)$，$QW_0N=\mathbf 1_Ig-C_\lambda N$。

**(ii)** *绝对收敛与连续性.* 固定 $x\in(-a,a)$，$d:=a-|x|>0$。当 $|\tau|<d$ 时被积函数为 $N(x)(1-\cosh\frac\tau2)$，$|\cdot|\le N(a)\frac{\tau^{2}}8\cosh\frac a2$；当 $|\tau|\ge d$ 时 $|\cdot|\le2N(a)$。而 $\int_{|\tau|<d}\tau^{2}w\,d\tau<\infty$（$w\sim\frac1{2|\tau|}$）、$\mu(\{|\tau|\ge d\})\le2W(d)+2\sum_jc_j<\infty$，故 (2.1) 绝对收敛；连续性由控制收敛（同一控制函数在 $x$ 的邻域内一致；被积函数对固定 $\tau$ 在 $x$ 处不连续仅当 $x\pm\tau=\pm a$，这些 $\tau$ 的 $\mu$-测度为零，除非它们是原子 $\pm\ell_j$——这正是断点 $x=\pm|a-\ell_j|$）。

*恒等 $g=\mathcal A\tilde N$.* 令 $g_0:=\mathcal A\tilde N$（对 $|x|\ne a$ 定义，$|x|>a$ 时同样绝对收敛）。取实值 $\phi\in C_c^\infty(\mathbb R)$。Fubini 可用：对 $|\tau|\le a$，被积函数 $F_\tau(x):=\tilde N(x)-\frac12(\tilde N(x+\tau)+\tilde N(x-\tau))$ 除了在测度 $\le4|\tau|$ 的集合 $\{x:\,||x|-a|<|\tau|\}$ 上（那里 $|F_\tau|\le2N(a)$）之外等于 $N(x)(1-\cosh\frac\tau2)\mathbf 1_{|x|<a}$，故 $\int|\phi||F_\tau|dx\le\|\phi\|_\infty N(a)\big(\frac{a\cosh(a/2)}{4}\tau^{2}+8|\tau|\big)=O(|\tau|)$，对 $w\,d\tau$ 在 $0$ 附近可积；对 $|\tau|>a$ 用 $|F_\tau|\le2N(a)$ 与 $\mu(|\tau|>a)<\infty$。于是
$$\int\phi\,g_0\,dx=\int\mu(d\tau)\int\phi F_\tau\,dx=\int\mu(d\tau)\,\frac1{2\pi}\int\hat\phi(\xi)\,\overline{\hat{\tilde N}(\xi)}\,(1-\cos\xi\tau)\,d\xi=\frac1{2\pi}\int\hat\phi\,\overline{\hat{\tilde N}}\,\Psi\,d\xi=\int\phi\,g\,dx,$$
第二个等号是 Parseval（$\hat F_\tau=\hat{\tilde N}(1-\cos\xi\tau)$），第三个是 Tonelli（$\int\mu(d\tau)\int|\hat\phi||\hat{\tilde N}|(1-\cos\xi\tau)d\xi=\int|\hat\phi||\hat{\tilde N}|\Psi<\infty$，$\hat\phi$ 速降、$\Psi=O(\log)$），最后一个又是 Parseval（$\hat g=\Psi\hat{\tilde N}$，$\Psi$ 实）。故 $g=g_0$ 几乎处处；在 $(-a,a)$ 上取 $g_0$ 这个（除断点外连续的）代表。

**(iii)** 对 $x\in(-a,a)$，把 $\mu$ 拆成 $w\,d\tau$ 与原子。原子：$\sum_jc_j\big[F_{\ell_j}(x)+F_{-\ell_j}(x)\big]=\sum_jc_j\big[2N(x)-\tilde N(x+\ell_j)-\tilde N(x-\ell_j)\big]$。阿基米德部分：$w$ 偶，故
$$\int F_\tau(x)\,w(\tau)\,d\tau=\lim_{\delta\downarrow0}\int_{|\tau|>\delta}\big[\tilde N(x)-\tilde N(x+\tau)\big]w(\tau)\,d\tau$$
（在 $|\tau|>\delta$ 上两式逐项绝对可积，由 $\tau\to-\tau$ 相等）。$\tilde N(x+\tau)=N(x+\tau)$ 当且仅当 $-a-x\le\tau\le a-x$，故
$$\int_{|\tau|>\delta}[\cdots]w=N(x)\Big[\int_{a-x}^\infty w+\int_{-\infty}^{-a-x}w\Big]+\int_{\substack{|\tau|>\delta\\-a-x\le\tau\le a-x}}\big[N(x)-N(x+\tau)\big]w(\tau)\,d\tau .$$
第一个方括号 $=W(a-x)+W(a+x)$。第二项：$N(x)-N(x+\tau)=e^{x/2}(1-e^{\tau/2})-e^{-x/2}(1-e^{-\tau/2})$；记 $z=e^{|\tau|/2}>1$，则 $w(\tau)=\frac{z^{3}}{z^{4}-1}$，并有（对 $\tau>0$）
$$(1-e^{-\tau/2})\,w(\tau)=\frac{z^{2}}{(z+1)(z^{2}+1)}=:r_1(z),\qquad(1-e^{\tau/2})\,w(\tau)=-\frac{z^{3}}{(z+1)(z^{2}+1)}=:-r_2(z),\tag{2.2}$$
而对 $\tau<0$ 两者互换：$(1-e^{\tau/2})w=r_1(z)$，$(1-e^{-\tau/2})w=-r_2(z)$（$z=e^{-\tau/2}$；用 $z^{4}-1=(z-1)(z+1)(z^{2}+1)$ 约去 $z-1$）。$0\le r_1,r_2\le1$，故 $\delta\to0$ 的极限就是普通积分，于是（在 $\tau<0$ 的一半里换元 $\sigma=-\tau\in[0,a+x]$）
$$\text{第二项}=e^{x/2}\Big[-\int_0^{a-x}r_2\,d\tau+\int_0^{a+x}r_1\,d\sigma\Big]-e^{-x/2}\Big[\int_0^{a-x}r_1\,d\tau-\int_0^{a+x}r_2\,d\sigma\Big]=e^{x/2}\big[\Phi_1(a+x)-\Phi_2(a-x)\big]-e^{-x/2}\big[\Phi_1(a-x)-\Phi_2(a+x)\big],$$
其中 $\Phi_i(u):=\int_0^ur_i(e^{\tau/2})\,d\tau$。最后 $d\tau=2\,dz/z$ 与部分分式
$$\frac{2z}{(z+1)(z^{2}+1)}=-\frac1{z+1}+\frac{z+1}{z^{2}+1},\qquad\frac{2z^{2}}{(z+1)(z^{2}+1)}=\frac1{z+1}+\frac{z-1}{z^{2}+1}\tag{2.3}$$
从 $1$ 积到 $Z=e^{u/2}$ 给出 (2.4)。推论：奇性由 $N$、$W(a-x)+W(a+x)$（偶）、$\Phi$-项（在 $x\to-x$ 下反号）与原子项（$\tilde N$ 奇）的奇偶性逐项得到；解析性与 $L^{2}$ 见引理 T。$\square$

**注 2.3（与 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §5.2 的关系）.** (2.5) 就是 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §5.2 的候选式（那里以 $x+a$ 写 $a+x$），当时只做了 $10^{-9}$ 的数值预检；本文件补的是 (i)(ii)——**算子定义域**与**主值积分的合法化**——这两步是 $m_2=\int\mu^{2}d\rho_N$ 这个等式成立所必需的，不是形式。(2.5) 的证明本身确是「五行部分分式」。

**注 2.4（哪里用了 $\mathrm{Re}\,\psi$ 的闭式）.** 没有用。(i)(ii) 只用 $\Psi=O(\log)$（引理 2.1，级数直接估计）；$\Theta_{\rm arch}$ 的 digamma 闭式只出现在历史记录机器算 $\underline\alpha_2$、$\bar\epsilon_1$ 时。

## 3. $m_2$ 的一维积分与 $m_1$ 的二重对数闭式

**引理 T（端点界）.** 设 $a\le1$（即 $\lambda^{2}\le e^{2}$；本文件 $\lambda^{2}\le4.5$）。对 $0\le x<a$，
$$|h(x)|\le B_0+\frac{N(a)}2\log\frac1{a-x},\qquad B_0:=N(a)\Big[\tfrac12\log8+\tfrac\pi4+W(a)+4\sum_jc_j+C_\lambda\Big]+8ae^{a/2}.$$
因此对 $0<\delta\le a$，记 $S=\log\frac1\delta$，$\beta=\frac{N(a)}2$，
$$\int_{a-\delta}^{a}h(x)^{2}dx\le e^{-S}\Big[(B_0+\beta S)^{2}+2\beta(B_0+\beta S)+2\beta^{2}\Big],\qquad\int_{a-\delta}^{a}|N(x)h(x)|dx\le N(a)\,e^{-S}\big(B_0+\beta S+\beta\big).\tag{3.1}$$

*证.* $|N(x)|\le N(a)$。由 $1-e^{-t}\ge\frac t{1+t}$：$W(u)\le\frac12\log\frac{2(2+u)}u+\frac\pi4\le\frac12\log\frac1u+\frac12\log(4+4a)+\frac\pi4\le\frac12\log\frac1u+\frac12\log8+\frac\pi4$（$u=a-x\le a\le1$）；$W(a+x)\le W(a)$（$W$ 递减）。$0\le\Phi_i(u)\le u\le2a$（$0\le r_i\le1$），故两个 $\Phi$-项合计 $\le4ae^{a/2}\le8ae^{a/2}$。原子项 $\le2N(a)\sum_jc_j\le4N(a)\sum_jc_j$，$C_\lambda|N|\le C_\lambda N(a)$。把 $|h|\le B_0+\beta\log\frac1{a-x}$ 平方后换元 $s=\log\frac1{a-x}$（$dx=e^{-s}ds$）：$\int_S^\infty(B_0+\beta s)^{2}e^{-s}ds=e^{-S}[(B_0+\beta S)^{2}+2\beta(B_0+\beta S)+2\beta^{2}]$；一次幂同理。$\square$

**定理 2（$m_2$）.** $m_2=\int\mu^{2}d\rho_N=\|QW_0^-N\|^{2}=\|h\|_{L^{2}(I)}^{2}=2\int_0^{a}h(x)^{2}dx<\infty$，$h$ 由 (0.1) 给出。严格计算方案（引擎 M）：把 $[0,a]$ 在原子断点 $\{|a-\ell_j|\}$ 处切开，末段 $[p,a)$ 再按 $[a-d2^{-k},a-d2^{-k-1}]$（$d=\frac{a-p}2$，$k=0,\dots,K-1$）几何细分，每一段上 $h$ 解析（离实轴最近的复奇点：$W(a\mp x)$ 的支点只在 $x=\pm a$，其余奇点虚部 $\ge\pi$），用 `acb_calc_integrate`（分段 Gauss–Legendre，误差严格）；最后一小片 $[a-d2^{-K},a]$ 用 (3.1) 的球 $[0,\text{界}]$。$K=110$ 时小片宽 $\sim10^{-35}$、尾界 $\sim10^{-31}$，全程 $<1$ 秒。

*证.* $QW_0$ 与宇称交换、$N$ 奇，故 $QW_0^-N=QW_0N=h$（定理 1），$m_2=\|h\|^{2}$ 是谱定理；有限性由引理 T。$\square$

**定理 3（$m_1$ 的闭式）.** 记 $F(z):=-m_0\log(z+1)+m_0\arctan z+2\cosh a\,\log(z^{2}+1)+2\,\mathrm{Li}_2(1-z)-2\log z\,\log(1+z)-2\,\mathrm{Li}_2(-z)$（$z\ge1$ 时各项实）。则
$$\int_0^{2a}\phi(\tau)w(\tau)\,d\tau=F(e^{a})-F(1),\qquad F(1)=(2\cosh a-m_0)\log2+\frac\pi4m_0+\frac{\pi^{2}}6,$$
$$m_1=2\big[F(e^{a})-F(1)\big]+2m_0W(2a)+2\sum_jc_j\big(m_0-G_N(\ell_j)\big)-C_\lambda m_0 .\tag{3.2}$$

*证.* 换元 $z=e^{\tau/2}\in[1,e^{a}]$：$w\,d\tau=\frac{2z^{2}}{z^{4}-1}dz$，$\tau=2\log z$，而由定理 35(b)
$$\phi=m_0-G_N=A_0+A_{-1}z^{-1}+A_1z-2(z+z^{-1})\log z,\qquad A_0=m_0,\ A_{-1}=2a-2e^{a},\ A_1=2a+2e^{-a}.$$
用 $\frac z{z^{4}-1}=\frac14\big(\frac1{z-1}+\frac1{z+1}\big)-\frac12\frac z{z^{2}+1}$，$\frac{z^{2}}{z^{4}-1}=\frac14\big(\frac1{z-1}-\frac1{z+1}\big)+\frac12\frac1{z^{2}+1}$，$\frac{z^{3}}{z^{4}-1}=\frac14\big(\frac1{z-1}+\frac1{z+1}\big)+\frac12\frac z{z^{2}+1}$：有理部分 $\frac{2z^{2}}{z^{4}-1}(A_0+A_{-1}z^{-1}+A_1z)$ 中 $\frac1{z-1}$ 的系数为 $\frac12(A_{-1}+A_0+A_1)=\frac12(4\sinh a-2e^{a}+2e^{-a})=0$（极点消去，与 $\phi(0)=0$ 一致），$\frac1{z+1}$ 的系数为 $\frac12(A_{-1}-A_0+A_1)=4a-4\sinh a=-m_0$，$\frac1{z^{2}+1}$ 的系数为 $A_0=m_0$，$\frac z{z^{2}+1}$ 的系数为 $A_1-A_{-1}=4\cosh a$；对数部分 $-\frac{2z^{2}}{z^{4}-1}\cdot2(z+z^{-1})\log z=-\frac{4z\log z}{z^{2}-1}=-2\log z\big(\frac1{z-1}+\frac1{z+1}\big)$，在 $z=1$ 处正则。原函数：$\int\frac{\log z}{z-1}dz=-\mathrm{Li}_2(1-z)$（$\frac d{dz}\mathrm{Li}_2(1-z)=-\frac{\log z}{z-1}$），$\int\frac{\log z}{z+1}dz=\log z\log(1+z)+\mathrm{Li}_2(-z)$（分部积分，$\frac d{dz}\mathrm{Li}_2(-z)=-\frac{\log(1+z)}z$）。合起来即 $F'(z)=\phi\cdot\frac{2z^{2}}{z^{4}-1}$ 于 $z>1$，$F$ 在 $[1,e^{a}]$ 上连续，故积分 $=F(e^{a})-F(1)$；$\mathrm{Li}_2(0)=0$，$\mathrm{Li}_2(-1)=-\frac{\pi^{2}}{12}$ 给出 $F(1)$。(3.2) 是定理 35(d) 的 $\tau$-积分形式代入。$\square$

**数值核验（`route-a/legacy/attempts/finite/moment-certificates--m1check.py`，40 位）.** $F'(z)$ 与被积函数在 $z=1.05,1.3,1.7,2.1$ 处相差 $\le4.5\times10^{-40}$；$F(e^{a})-F(1)$ 与 mpmath 求积在 $\lambda^{2}=1.5,2.5,4.5$ 处相差 $\le3.5\times10^{-40}$；$F(1)$ 的闭式相差 $\le4.6\times10^{-41}$。

**推论 3.1（`A-CLOSED-MOMENTS`(d) 的最终形式）.** $m_1$ 由 (3.2) 给出：初等函数与两个二重对数值 $\mathrm{Li}_2(1-e^{a})$、$\mathrm{Li}_2(-e^{a})$。历史记录的 $k$-级数（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §4.2 已判为 $O(k^{-2})$ 收敛、表值偏低）从此不再需要。audit_ten-4 又一次核实了截断律：$\lambda^{2}=2.0$ 处 $K=10,10^{2},10^{3},10^{4}$ 项部分和与 (3.2) 之差为 $6.16\times10^{-3},6.08\times10^{-4},6.07\times10^{-5},6.07\times10^{-6}$，预言 $N(a)^{2}/(2K)=6.07\times10^{-3},\dots,6.07\times10^{-6}$；$\lambda^{2}=2.5$ 处 $1.09\times10^{-2},1.07\times10^{-3},1.07\times10^{-4},1.07\times10^{-5}$ 对 $1.07\times10^{-2},\dots$。

**推论 3.2（一致性恒等式）.** $m_1=\langle N,h\rangle=2\int_0^{a}N(x)h(x)\,dx$（定理 1）——这给出与 (3.2) **完全独立的一条计算路线**（$x$-积分对 $\tau$-积分），引擎 M 两路都算并断言其球相交：7 个格点与控制对象上均相交，差的球半径 $\lesssim2\times10^{-30}$。

**表 10.0（矩；引擎 M 的球，256 位，此处截到 16 位；$\lambda^{2}=2.0$ 无原子——$n=2=\lambda^{2}$ 的边界原子贡献为零）**

| $\lambda^{2}$ | $m_0$ | $m_1$（(3.2)） | $m_2$（定理 2） | `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 浮点值 $m_1$ / $m_2$ |
| --- | --- | --- | --- | --- |
| $2.0$ | $0.0279192012532044$ | $0.0078812380080717$ | $0.0103308635384549$ | $0.007881238$ / $0.01033086$ |
| $2.3$ | $0.0485709849588382$ | $0.0211129055130687$ | $0.0293362482497056$ | $0.021112906$ / $0.02933625$ |
| $2.5$ | $0.0647851323527175$ | $0.0256623740676497$ | $0.0288787427234594$ | $0.025662374$ / $0.02887874$ |
| $4.5$ | $0.2916768519846736$ | $0.0969102365938458$ | $0.0996738455912195$ | — |

`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 的 mpmath／scipy 浮点值（$m_1$ 三路一致到 $10^{-6}$，$m_2$ 由候选闭式用 `quad`）与本文件的球在所示位数上一致；$4.5$ 处三个原子 $2,3,4$ 都在。

--- | --- | --- | --- | --- |
| $2.0$ | $0.0355016925\ldots$ | $0.00788123800807175$ | $0.0103308567\ldots$ | $0.007881238$ / $0.01033086$ |
| $2.3$ | $0.0485709849588382$ | $0.0211129055130687$ | $0.0293362482497056$ | $0.021112906$ / $0.02933625$ |
| $2.5$ | $0.0647851323527175$ | $0.0256623740676497$ | $0.0288787427234594$ | $0.025662374$ / $0.02887874$ |
| $4.5$ | — | $0.0969102365938458$ | $0.0996738455912195$ | — |

（$\lambda^{2}=2.0$ 与 $4.5$ 的 $m_0,m_2$ 见 `route-a/legacy/attempts/finite/moment-certificates.out.txt`。）`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 的 mpmath／scipy 浮点值与本文件的球在所示位数上一致。

---
## 4. 矩层级 $k=2$：初等证明与证书

### 4.1 定理 4（$k=2$ 的 Gauss–Radau 界）

**定理 4.** 设 $\tilde\rho$ 是 $[0,\infty)$ 上的有限正测度，$\tilde m_j=\int s^{j}d\tilde\rho<\infty$（$j\le2$），$\tilde m_1>0$，$c>0$。令
$$s_1=\frac{\tilde m_2}{\tilde m_1},\qquad w_1=\frac{\tilde m_1^{2}}{\tilde m_2},\qquad w_0=\tilde m_0-w_1\ (\ge0\ \text{by Cauchy–Schwarz}).$$
则
$$\int_{[0,\infty)}\frac{d\tilde\rho(s)}{s+c}\ \le\ \frac{w_0}{c}+\frac{w_1}{s_1+c}\ \le\ \frac{\tilde m_0}{c}.\tag{4.1}$$

*证.* $f(s)=(s+c)^{-1}$ 在 $[0,\infty)$ 上 $C^{3}$，$f'''(s)=-6(s+c)^{-4}<0$。设 $p$ 是次数 $\le2$ 的 Hermite 插值多项式：$p(0)=f(0)$，$p(s_1)=f(s_1)$，$p'(s_1)=f'(s_1)$。插值余项：对每个 $s\ge0$ 存在 $\xi$ 使 $f(s)-p(s)=\frac{f'''(\xi)}{3!}\,s\,(s-s_1)^{2}\le0$。故 $f\le p$ 于 $[0,\infty)$，$\int f\,d\tilde\rho\le\int p\,d\tilde\rho$。两点公式 $\{(0,w_0),(s_1,w_1)\}$ 由构造精确积分 $1,s,s^{2}$（$w_0+w_1=\tilde m_0$，$w_1s_1=\tilde m_1$，$w_1s_1^{2}=\tilde m_2$），从而 $\int p\,d\tilde\rho=w_0p(0)+w_1p(s_1)=w_0f(0)+w_1f(s_1)$，即 (4.1) 的第一个不等号；第二个由 $w_1\ge0$ 与 $\frac1{s_1+c}\le\frac1c$。$\square$

**推论 4.1（证书的形状）.** 设 $\underline\alpha\le\alpha_2$，$\bar\epsilon\ge\epsilon_1$，$c:=\underline\alpha-\bar\epsilon>0$，$\tilde m_j:=\sum_i\binom ji(-\underline\alpha)^{j-i}m_i$（$j\le2$），$\tilde m_1>0$，并设
$$R_2:=\frac12\Big[\frac{w_0}{c}+\frac{w_1}{s_1+c}\Big]\quad(\text{以 }\tilde m_0,\tilde m_1,\tilde m_2\text{ 代入定理 4}).$$
则 $g(\epsilon_1)\le R_2$。特别地，**$R_2<1\Rightarrow$ A1(ii)**。

*证.* 取 $\tilde\rho$ 为 $\rho_N$ 在 $\mu\mapsto s=\mu-\underline\alpha$ 下的像（支撑于 $[\alpha_2-\underline\alpha,\infty)\subset[0,\infty)$），其矩正是 $\tilde m_j$（$m_2<\infty$ 由定理 2）。$g(\epsilon_1)=\frac12\int\frac{d\tilde\rho(s)}{s+\underline\alpha-\epsilon_1}\le\frac12\int\frac{d\tilde\rho(s)}{s+c}\le R_2$，因为 $\underline\alpha-\epsilon_1\ge c>0$。若 $R_2<1$ 则 $g(\epsilon_1)<1$，又 $\epsilon_1\le\bar\epsilon<\underline\alpha\le\alpha_2$，由 `A-BS-UNCONDITIONAL` 得 $\epsilon_1<\epsilon_2$。$\square$

这就是历史记录定理 27 的 $k=2$ 情形，此处的证明不引用 Markov–Krein／Karlin–Studden，只用 Hermite 插值余项；$R_2\le R_1=\frac{\tilde m_0}{2c}$（定理 26 的界）也在 (4.1) 里。

### 4.2 定理 5：证书

**定理 5** `THM-CA`。对 $\lambda^{2}\in\{2.3,\ 2.35,\ 2.4,\ 2.44,\ 2.445,\ 2.447,\ 2.448\}$（真素数原子 $\{2\}$），表 10.1 的 $\underline\alpha_2$、$\bar\epsilon_1$、$m_0,m_1,m_2$ 满足 $c>0$、$\tilde m_1>0$、$\tilde m_2>0$ 与 $R_2<1$（球算术上端）。故在这 7 个点上 $g(\epsilon_1)<1$ 且 $\epsilon_1<\alpha_2$，A1(ii)（$\epsilon_1<\epsilon_2$）成立。

**输入的来源（全部严格）.**
- $m_0=4(\sinh a-a)$；$m_1$ 由 (3.2)（并与 $\langle N,h\rangle$ 的积分相交，推论 3.2）；$m_2$ 由定理 2 的方案（引擎 M，256 位；`acb_calc_integrate` 的相对容差 $2^{-216}$、绝对容差 $2^{-236}$，$K=110$）。
- $\underline\alpha_2$：`route-a/legacy/attempts/finite/refined-tails-window.md` 机器 `RigEngine2.certify2('odd','QW0',1,mu)`（`route-a/legacy/attempts/finite/block-lower-bound.md` 定理 4 的块下界＋`route-a/legacy/attempts/finite/refined-tails-window.md` 引理 5′ 的精细远尾；$N=160$，$M=8000$，$J=4$，$t=1.57211$，每点重新认证 $\|\mathsf T\|\le1.5721004<t$），对 $\mu$ 二分 14 步，取最后一个通过认证的 $\mu$（它是一个精确的二进制浮点数，证书就是对这个数算的）。
- $\bar\epsilon_1$：`route-a/legacy/attempts/finite/refined-tails-window.md` 定理 4″(i) 的增广 Ritz 上界 `RigEngine2.ritz_aug('even','M',1)`（$E_{160}\oplus\mathrm{span}\{\xi\}$，$\xi$ 支撑于 $(160,1500]$）。报告值是 Gershgorin 分量上端的 `float`，为吸收 arf→float 的舍入，证书里用 $\bar\epsilon_1(1+2^{-40})$。
- $R_2$ 在 256 位球算术里由上述输入算出，`certified` 要求 `c>0`、`t1>0`、`t2>0`、`audit_two<1` 四个球比较都为真。

**表 10.1（矩层级 $k=2$ 证书；矩为 256 位球，此处截到所示位数；$\underline\alpha_2$ 后括号内为 $E_{1500}$ 浮点参考值与损失）**

| $\lambda^{2}$ | $m_0$ | $m_1$ | $m_2$ | $\underline\alpha_2$（参考，损失） | $\bar\epsilon_1$ | $c$ | $s_1$ | $w_0$ | $w_1$ | $R_1$ | $R_2$（上端） | $1-R_2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2.3$ | $0.0485709850$ | $0.0211129055$ | $0.0293362482$ | $2.477948669\times10^{-2}$（$2.483249\times10^{-2}$，$5.30\times10^{-5}$） | $8.755043\times10^{-5}$ | $2.46919363\times10^{-2}$ | $1.422435$ | $0.0345743$ | $0.0139967$ | $0.98354$ | $\mathbf{0.7049496097}$ | $2.951\times10^{-1}$ |
| $2.35$ | $0.0524551409$ | $0.0225760478$ | $0.0295589304$ | $2.269165142\times10^{-2}$（$2.272809\times10^{-2}$，$3.64\times10^{-5}$） | $5.256403\times10^{-5}$ | $2.26390874\times10^{-2}$ | $1.335532$ | $0.0364422$ | $0.0160129$ | $1.15851$ | $\mathbf{0.8107471192}$ | $1.893\times10^{-1}$ |
| $2.4$ | $0.0564547535$ | $0.0238221495$ | $0.0295096161$ | $2.135042783\times10^{-2}$（$2.137413\times10^{-2}$，$2.37\times10^{-5}$） | $3.099854\times10^{-5}$ | $2.13194293\times10^{-2}$ | $1.260926$ | $0.0385181$ | $0.0179367$ | $1.32402$ | $\mathbf{0.9103504327}$ | $8.965\times10^{-2}$ |
| $2.44$ | $0.0597349924$ | $0.0246625158$ | $0.0293249267$ | $2.066489971\times10^{-2}$（$2.068139\times10^{-2}$，$1.65\times10^{-5}$） | $2.006328\times10^{-5}$ | $2.06448364\times10^{-2}$ | $1.209280$ | $0.0403614$ | $0.0193736$ | $1.44673$ | $\mathbf{0.9853940915}$ | $1.461\times10^{-2}$ |
| $2.445$ | $0.0601499496$ | $0.0247577797$ | $0.0292945878$ | $2.059839099\times10^{-2}$（$2.061408\times10^{-2}$，$1.57\times10^{-5}$） | $1.898730\times10^{-5}$ | $2.05794037\times10^{-2}$ | $1.203300$ | $0.0406047$ | $0.0195452$ | $1.46141$ | $\mathbf{0.9945226923}$ | $5.477\times10^{-3}$ |
| $2.447$ | $0.0603162358$ | $0.0247952769$ | $0.0292820517$ | $2.057292207\times10^{-2}$（$2.058821\times10^{-2}$，$1.53\times10^{-5}$） | $1.857243\times10^{-5}$ | $2.05543496\times10^{-2}$ | $1.200938$ | $0.0407029$ | $0.0196133$ | $1.46724$ | $\mathbf{0.9981569693}$ | $1.843\times10^{-3}$ |
| $2.448$ | $0.0603994438$ | $0.0248138951$ | $0.0292756997$ | $2.056059877\times10^{-2}$（$2.057550\times10^{-2}$，$1.49\times10^{-5}$） | $1.836823\times10^{-5}$ | $2.05422305\times10^{-2}$ | $1.199762$ | $0.0407522$ | $0.0196473$ | $1.47013$ | $\mathbf{0.9999624451}$ | $3.755\times10^{-5}$ |

**读法.** (1) $R_1>1$ 从 $2.35$ 起（定理 26 的 $k=1$ 判别法在 $2.305$ 失效，历史记录表 D），$R_2<1$ 一直到 $2.448$：矩层级的第二层确实把窗口从 $2.305$ 推到 $2.448$，与历史记录表 D 的 $2.4511$（用当时偏低的 $m_1$ 表值）和 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 的 $2.448$ 相符。(2) 用真值（$E_{1500}$ 浮点 $\alpha_2,\epsilon_1$）算得 $R_2=0.9938$（$2.445$）、$1.0029$（$2.45$），门槛 $\approx2.4484$；证书里 $\underline\alpha_2$ 的损失 $1.5\times10^{-5}$ 使 $R_2$ 上升约 $7\times10^{-4}$（$\partial R_2/\partial\alpha_2\approx-30$ 到 $-50$，随 $\lambda$ 增大），所以 $2.448$ 仍过（真值 $R_2\approx0.9993$），而 $2.449$ 的真值已 $\approx1.001>1$，任何证书都不会过。`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §5.3 担心的「$2.44$ 处要求 $\underline\alpha_2$ 与 $\alpha_2$ 相差 $\lesssim3\times10^{-4}$」被超额满足了 20 倍。(3) 每点 $\approx70$ 秒，其中 $\underline\alpha_2$ 的二分占 $60$ 秒；矩不到 $1$ 秒。(4) **证书是逐点的**：矩路线没有 `route-a/legacy/attempts/finite/block-lower-bound.md` 推论 6 那样的单调性粘合规则（$m_j$ 随 $\lambda$ 增、$\alpha_2,\epsilon_1$ 随 $\lambda$ 减，$R_2$ 的单调性未证），本文件不声称区间。

### 4.3 控制对象（§0.5(b) 的数字）

$\lambda^{2}=2.3$，原子 $(\log2.2,\log2.2/\sqrt{2.2})$（`route-a/legacy/attempts/finite/moment-certificates--control.jsonl`）：$m_0=0.0485709850$，$m_1=0.0121474231$，$m_2=0.0295995695$（真素数：$0.0211129055$，$0.0293362482$——$m_1$ 对原子位置敏感，见定理 6(b)：$-2c\,G_N(\ell)$ 在 $\ell=\log2.2$ 与 $\log2$ 处符号相同但大小不同）；$\underline\alpha_2=-7.486672\times10^{-2}$（参考 $-7.466904\times10^{-2}$，朴素 Ritz 上界 $\alpha_2\le-7.430279\times10^{-2}$），$\bar\epsilon_1=-1.419531\times10^{-3}$，故 $c=-7.3447\times10^{-2}<0$：推论 4.1 的前提不成立，`certified=False`。这与 `route-a/legacy/attempts/finite/refined-tails-window.md` 的判假（$\epsilon_2\le-0.094089<-0.001520\le\epsilon_1$）以及 `A-BS-UNCONDITIONAL`（A1(ii) 为假 $\Rightarrow$ $\epsilon_1\ge\alpha_2$ 或 $g(\epsilon_1)\ge1$；这里是前者：$\epsilon_1\ge-0.001520>-0.074303\ge\alpha_2$，两端都严格）一致。

---

## 5. P3.3：矩序列的结构（能证的部分）与增长律（猜想）

### 5.1 定理 6：$QW_0$ 的原子分解与 $m_1,m_2$ 对原子权的多项式依赖

**定理 6.** **(a)** 令 $A_0$ 为闭形式 $\mathcal E_{\rm arch}(v)-C_0\|v\|^{2}$（$\mathcal E_{\rm arch}=\int\mathcal D_v\,w\,d\tau$）的自伴算子，$S_nv:=\big[\tilde v(\cdot+\ell_n)+\tilde v(\cdot-\ell_n)\big]\big|_I$。则 $S_n$ 有界自伴、$\|S_n\|\le2$，$\mathrm{Dom}[\mathfrak q]=\mathrm{Dom}[\mathcal E_{\rm arch}]$，$\mathrm{Dom}(QW_0)=\mathrm{Dom}(A_0)$，且
$$QW_0=A_0-\sum_nc_nS_n .\tag{5.1}$$
**(b)** $m_1=\big[\mathcal E_{\rm arch}(N)-C_0m_0\big]-2\sum_nc_n\,G_N(\ell_n)$，其中 $\mathcal E_{\rm arch}(N)=2[F(e^{a})-F(1)]+2m_0W(2a)$（定理 3）。
**(c)** $m_2=Q_0-2\sum_nc_nQ_1^{(n)}+\sum_{n,n'}c_nc_{n'}Q_2^{(nn')}$，其中 $h_{\rm arch}:=A_0N$ 是 (0.1) 去掉原子项的部分（定理 1 用于无原子测度），
$$Q_0=\|h_{\rm arch}\|^{2}=2\int_0^{a}h_{\rm arch}^{2},\qquad Q_1^{(n)}=\langle h_{\rm arch},S_nN\rangle=2\int_{\ell_n-a}^{a}h_{\rm arch}(x)\,N(x-\ell_n)\,dx,\qquad Q_2^{(nn')}=\langle S_nN,S_{n'}N\rangle,$$
三者只依赖 $(a,\ell_n,\ell_{n'})$，不依赖权 $c$。特别地 $m_1$ 是 $(c_n)$ 的一次多项式、$m_2$ 是二次多项式，系数是阿基米德积分（历史记录推论 33.2 所说的「唯一算术承载量」在 $j\le2$ 上的显式形式）。

*证.* (a) 原子 $\pm\ell_n$ 对 $\mathcal E$ 的贡献是 $c_n\|\tilde v(\cdot+\ell_n)-\tilde v\|^{2}=2c_n\|v\|^{2}-c_n\langle S_nv,v\rangle$（$\langle\tilde v(\cdot+\ell),\tilde v\rangle=\langle\tilde v(\cdot-\ell),\tilde v\rangle$），而 $C_\lambda=C_0+2\sum c_n$ 恰好吃掉 $2c_n\|v\|^{2}$：$\mathfrak q(v)=\mathcal E_{\rm arch}(v)-C_0\|v\|^{2}-\sum_nc_n\langle S_nv,v\rangle$。$S_n$ 是 $L^{2}(\mathbb R)$ 上酉平移之和的压缩，有界自伴、范数 $\le2$；有界对称形式的扰动不改变形式域，且闭形式之和的算子是算子之和（Kato VI-§1.6）。(b) 由 (5.1)：$m_1=\langle N,A_0N\rangle-\sum c_n\langle N,S_nN\rangle$，$\langle N,S_nN\rangle=2\int\tilde N(x)\tilde N(x+\ell_n)dx=2G_N(\ell_n)$。(c) $QW_0N=h_{\rm arch}-\sum c_nS_nN$，展开范数平方；$Q_1$ 的积分式：$\int_Ih_{\rm arch}(x)\tilde N(x+\ell)dx=\int_Ih_{\rm arch}(y)\tilde N(y-\ell)dy$（$x=-y$，$h_{\rm arch}$、$\tilde N$ 皆奇），而 $\tilde N(x-\ell)\ne0$ 当且仅当 $x\in(\ell-a,\ell+a)$，与 $I$ 之交为 $(\ell-a,a)$。$\square$

**注（边界原子）.** 若 $\ell_n=2a$（$n=\lambda^{2}$），$S_nN=0$ 于 $I$，(5.1) 中该项为零——这就是「边界原子丢弃」的算子层面理由。

**表 10.2（定理 6(c) 的系数；引擎 M，256 位球，截到所示位数）**

| $\lambda^{2}$ | 原子 $n$ | $Q_0$ | $Q_1^{(n)}$ | $Q_2^{(nn')}$ | 重组的 $m_2$ | 直接的 $m_2$（定理 2） |
| --- | --- | --- | --- | --- | --- | --- |
| $2.44$ | $2$ | $0.017457442618699166$ | $5.85082428425569\times10^{-5}$ | $0.0496399725765$ | $0.02932492665477948806$ | $0.02932492665477948806$（球相同） |
| $4.5$ | $2,3,4$ | $0.16218196067643520$ | $0.110097103583962$，$0.150319410083585$，$0.00565548598390195$ | $\begin{pmatrix}0.174302383577&0.0767464352898&0.000288900671806\\ \cdot&0.263757650731&0.0683165825565\\ \cdot&\cdot&0.118123508363\end{pmatrix}$ | $0.09967384559121946567$ | $0.09967384559121946567$（球相同） |

读法：在 $\lambda^{2}=2.44$ 处，$m_2=Q_0-2c_2Q_1+c_2^{2}Q_2$ 的三项为 $0.017457-0.000057+0.011925$——**原子的二次项**（$c_2^{2}Q_2=0.2402\times0.0496$）贡献了 $m_2$ 的 $41\%$，交叉项可忽略；而 $m_1$ 的原子项 $-2c_2G_N(\log2)=+0.02301$（$G_N(\log2)=-0.023469<0$，因 $\log2>a$ 时 $N$ 与其平移在重叠区上反号）占 $m_1=0.024663$ 的 $93\%$。**算术在 $m_1$ 里几乎是全部，在 $m_2$ 里是一小半**——这与 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` `A-PW-ARITHMETIC-LOCUS` 的图像一致：无原子系统在 $\lambda^{2}\gtrsim2.1$ 后 A1(ii) 为假，矩路线在无原子系统上必须失败（$c$ 或 $R_2$ 之一出问题），失败的载体在 $k=2$ 层正是这两个原子项。

### 5.2 命题 5：端点渐近

**命题 5.** $x\to a^-$ 时 $h(x)-\frac{N(a)}2\log\frac1{a-x}\to h_0$，
$$h_0=N(a)\Big[\log2+\frac\pi4+W(2a)-C_0\Big]+e^{a/2}\Phi_1(2a)+e^{-a/2}\Phi_2(2a)-\sum_jc_j\,N(a-\ell_j).$$
*证.* $W(u)-\frac12\log\frac1u=\frac12\log\frac{u}{1-e^{-u/2}}+\frac12\log(1+e^{-u/2})+\arctan e^{-u/2}$ 在 $u\to0^{+}$ 时趋于 $\frac12\log2+\frac12\log2+\frac\pi4$；$N(x)W(a-x)-\frac{N(a)}2\log\frac1{a-x}=N(x)[W(a-x)-\frac12\log\frac1{a-x}]+\frac{N(x)-N(a)}2\log\frac1{a-x}$，末项 $O((a-x)\log\frac1{a-x})\to0$。其余各项在 $x=a$ 连续：$W(a+x)\to W(2a)$，$\Phi_i(a\mp x)\to\Phi_i(0)=0$ 或 $\Phi_i(2a)$，$\tilde N(a+\ell_j)=0$，$\tilde N(a-\ell_j)=N(a-\ell_j)$。$\square$

数值：$h_0=-0.4907616040$（$\lambda^{2}=2.44$）、$-0.8420476529$（$4.5$）；在 $x=a-10^{-12}$ 处直接算 $h-\frac{N(a)}2\log\frac1{a-x}$ 得 $-0.490761604043$、$-0.842047652874$（差 $\sim10^{-11}$，即 $O((a-x)\log)$）。

### 5.3 引理 7：压缩公式与全线比较

**引理 7.** 若 $v\in L^{2}(I)$ 且 $\tilde v\in\mathrm{Dom}\,\Psi(D)$，则 $v\in\mathrm{Dom}(QW_0)$，$QW_0v=\mathbf 1_I\Psi(D)\tilde v-C_\lambda v$，从而
$$\|QW_0v\|_{L^{2}(I)}\le\|(\Psi(D)-C_\lambda)\tilde v\|_{L^{2}(\mathbb R)}=\Big(\frac1{2\pi}\int|\hat{\tilde v}(\xi)|^{2}\,\Theta_\lambda(\xi)^{2}\,d\xi\Big)^{1/2}.$$
特别地 $m_2\le\frac1{2\pi}\int|\hat{\tilde N}|^{2}\Theta_\lambda^{2}d\xi$，右端里素数只通过符号 $\Theta_\lambda=\Theta_{\rm arch}-2\sum_nc_n\cos(\xi\log n)$ 出现。

*证.* 与定理 1(i) 逐字相同（把 $N$ 换成 $v$）。$\square$

audit_ten-5：$m_2/\text{右端}=0.43,\ 0.36,\ 0.15$ 于 $\lambda^{2}=2.3,2.44,4.5$（右端的 $|\xi|>2000$ 尾用粗界，故偏大）。压缩到 $I$ 丢掉的是 $\Psi(D)\tilde N$ 在 $I$ 之外的部分（$-\int\tilde N(x+\tau)\mu(d\tau)$，$|x|>a$）——它随 $\lambda$ 增大而占比增大。

### 5.4 增长律与确定性（`A1-P12`）：归约、猜想、证据

**引理 8（确定性的归约）.** 设 $\underline\alpha\in[0,\alpha_2]$。若 $N\in\mathrm{Dom}((QW_0^-)^{j})$ 对一切 $j$ 成立且
$$\sum_{j\ge1}\|(QW_0^-)^{j}N\|^{-1/j}=\infty\qquad(\text{$N$ 是 $QW_0^-$ 的拟解析向量}),$$
则 $\tilde\rho$（$\rho_N$ 平移 $\underline\alpha$）的 Stieltjes 矩问题确定，定理 27′ 的完备性成立。充分条件：$\|(QW_0^-)^{j}N\|\le C^{j}j!$（解析向量），或更弱的 $m_{2j}\le C^{j}(2j)!$。

*证.* $\tilde m_{2j}=\int(\mu-\underline\alpha)^{2j}d\rho_N\le m_{2j}=\|(QW_0^-)^{j}N\|^{2}$（$0\le\mu-\underline\alpha\le\mu$）。Carleman 判据（Hamburger 型；Akhiezer, *The Classical Moment Problem*, 附录；Shohat–Tamarkin 定理 1.10）：$\sum_j\tilde m_{2j}^{-1/(2j)}=\infty$ 蕴含 Hamburger 意义下确定，从而 Stieltjes 意义下确定；而 $\tilde m_{2j}^{-1/(2j)}\ge\|(QW_0^-)^{j}N\|^{-1/j}$，正是拟解析向量的级数。若 $\|(QW_0^-)^{j}N\|\le C^{j}j!$ 则 $\|\cdot\|^{-1/j}\ge\frac1{C(j!)^{1/j}}\ge\frac1{Cj}$，发散；若只有 $m_{2j}\le C^{j}(2j)!$ 则 $m_{2j}^{-1/(2j)}\ge\frac1{\sqrt C\,2j}$，同样发散。$\square$

**首阶对数演算（启发式）.** 在端点 $u=a-x\to0^{+}$ 附近 $\mathcal A_{\rm arch}$ 的核 $w(\tau)\sim\frac1{2|\tau|}$（$\log|D|$ 的核）。对 $f=\log^{j}\frac1u\,\mathbf 1_{u>0}$（$j\ge0$），把 $(\mathcal Af)(x)=\int[f(x)-f(x+\tau)]w\,d\tau$ 拆成 $\tau>u$（$f(x+\tau)=0$，给 $\log^{j}\frac1u\int_u^{O(1)}\frac{d\tau}{2\tau}\approx\frac12\log^{j+1}\frac1u$）与 $\tau<0$（换元 $\tau=-ut$：$\frac12\int_0^{1/u}\frac{\log^{j}\frac1u-(\log\frac1u-\log(1+t))^{j}}{t}dt\approx\frac12\log^{j+1}\frac1u\sum_{i=1}^{j}\binom ji\frac{(-1)^{i+1}}{i+1}=\frac12\cdot\frac j{j+1}\log^{j+1}\frac1u$，用 $\int_0^{X}\frac{\log^{i}(1+t)}tdt\approx\frac{\log^{i+1}X}{i+1}$ 与 $\sum_{i=0}^{j}\binom ji\frac{(-1)^{i}}{i+1}=\frac1{j+1}$），$\tau\in(0,u)$ 的部分是 $O(\log^{j}\frac1u)$。故
$$\mathcal A\big(\log^{j}\tfrac1u\big)\approx\frac{2j+1}{2(j+1)}\log^{j+1}\frac1u,\qquad\kappa_{j+1}=\frac{2j+1}{2j+2}\kappa_j,\quad\kappa_0=1\ \Longrightarrow\ \kappa_j=\frac{(2j-1)!!}{(2j)!!}=\binom{2j}{j}4^{-j}\sim\frac1{\sqrt{\pi j}} .$$
$j=0\to1$ 正是命题 5 的 $\frac{N(a)}2$（$\kappa_1=\frac12$）。**audit_ten-7**（`route-a/legacy/attempts/finite/moment-certificates--loglaw.py`，$\lambda^{2}=2.44$，60 位）：把 $(\mathcal A\tilde h)(a-u)$（$\tilde h$ 是 $h$ 的零延拓，积分从定义直接做）在 $u=10^{-4},\dots,10^{-28}$ 处算出，拟合 $A_2\log^{2}\frac1u+B\log\frac1u+C$：$A_2=0.1686392699$，与 $\kappa_2N(a)=\frac38N(a)=0.1686392699$ **相符到 $10^{-10}$**（$B=0.63994$，$C=-2.16213$，三个连续三元组的拟合稳定到所示位数）。所以第二次迭代的首阶系数不是 $\frac12\cdot\frac12$ 而是 $\frac12\cdot\frac34$——注 27.1「$|\langle N,\psi_j\rangle|^{2}\asymp j^{-2}$」那种谱侧的粗估看不见这个 $j^{-1/2}$ 因子，但它不改变指数尺度。

**猜想 5.4（`A1-P12` 的精确形式，`CONJ`）.** 对一切 $j\ge1$：$N\in\mathrm{Dom}((QW_0^-)^{j})$，$((QW_0^-)^{j}N)(x)=N(a)\kappa_j\log^{j}\frac1{a-x}+O(\log^{j-1}\frac1{a-x})$（$x\to a^{-}$；$-a$ 处反号），并且
$$\lim_{j\to\infty}\frac{m_{2j}^{1/(2j)}}{j}=\frac1e\qquad\big(\text{即 }m_{2j}=(2j)!\,e^{o(j)}\big),$$
特别地 $N$ 是 $QW_0^-$ 的解析向量，$\rho_N$ 的矩问题确定（引理 8），定理 27′ 的完备性成立。已证：$j=1$（定理 1、命题 5）；$j=2$ 的端点律数值到 $10^{-10}$（audit_ten-7）；历史记录表 E 的 $\tilde m_j\asymp j!$（$j\le5$ 网格收敛）与 $(2j)!^{1/(2j)}/j\to1/e$ 相容。**未证**：对一般 $j$ 的归纳需要 $\mathcal A$ 在「端点 $\log^{j}$ 型奇性＋内部跳跃」函数类上的精确作用（$\tau\in(0,u)$ 段与 $O(1)$ 尾的次阶项随 $j$ 的增长要能控制），以及 $\mathrm{Dom}((QW_0^-)^{j})$ 的归纳（$\log^{j}\in L^{2}$ 是显然的，难在把 $\Psi(D)\tilde f$ 的 $I$ 外部分与压缩的交换子控制住）。上述一般阶作用与定义域归纳仍未证明；本文件证书及定理 27 的充分性方向不依赖这两项。

**注 5.5（什么不能从这里得到）.** 猜想 5.4 只关乎完备性。即使它成立，矩路线在每个 $\lambda$ 处也只是把 A1(ii) 变成一个「存在 $k$」的有限判定，而不给 $k$ 的上界；A1(ii) 对**一切** $\lambda$ 的分析纲领仍需要对 $\alpha_2-\epsilon_1$ 与 $\rho_N$ 的形状有随 $\lambda$ 一致的控制（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §7 的 D2 接口），本文件不触及。

---

