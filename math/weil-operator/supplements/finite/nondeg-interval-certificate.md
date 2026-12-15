---
rev: 17
route: A
area: finite
records: [A-NONDEG-INTERVAL-CA, UNVER-NONDEG-INTERVAL, A-NONDEG-WINDOW, UNVER-NONDEG-BEYOND-WINDOW]
supersedes: []
outcome: ADVANCE
summary: 条件 (a) 于 $2<\lambda^{2}\le2.015289137$ 对一切 $N\ge1$ 的区间一致证书（`A-NONDEG-INTERVAL-CA`，结清 `UNVER-NONDEG-INTERVAL`）：界 $\Theta_1(1-\rho_M)$ 固定 $M$ 时关于 $\lambda$ 递减，在每片右端点求值，薄片向阈值几何加密；由此 `A-NONDEG-WINDOW` 是证书定理；阈值以外仍开放（`UNVER-NONDEG-BEYOND-WINDOW`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：固定 M 的 A_M/ρM/B_M 单调包络证明；(2,2.015289137] 的192片定向区间证书、ρM≤1 前提与二进右端点。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 条件 (a) 在 $2<\lambda^{2}\le2.015289137$ 上的区间一致证书：推论 3.3 的比较对一切 $N\ge1$

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 17，其中的状态标注与此不同时以此为准）
>
> - `A-NONDEG-INTERVAL-CA` `THM-CA`
> - `UNVER-NONDEG-INTERVAL` `CLOSED`，由 `A-NONDEG-INTERVAL-CA` 结清
> - `A-NONDEG-WINDOW` `THM-CA`
> - `UNVER-NONDEG-BEYOND-WINDOW` `OPEN`

## 0. 头部

### CLAIM

**`A-NONDEG-INTERVAL-CA` `THM-CA`.** 对每个 $2<\lambda^{2}\le2.015289137$，存在 $M\ge1$ 使
$$\rho_M(\lambda)\le1\qquad\text{且}\qquad \epsilon_1^{(1)}(\lambda)<\Theta_1\bigl(1-\rho_M\bigr)(\lambda).$$
于是由定理 3（`A-CORNER-CONCENTRATION-LB`）与 $\epsilon_1^{(N)}\le\epsilon_1^{(1)}$（$E_1\subseteq E_N$，min-max），条件 (a) $\epsilon_1^{(N)}<\Lambda_0^{(N)}$ 在该区间上对一切 $N\ge1$ 成立。与 $1<\lambda^{2}\le2$ 一段（`A-ANALYTIC-WINDOW-INTERVAL-CA` 的一元不等式证书）合起来，(a) 于 $1<\lambda^{2}\le2.015289137$ 对一切 $N\ge1$ 为 `THM-CA`；这结清缺口 `UNVER-NONDEG-INTERVAL`，`A-NONDEG-WINDOW` 由 `THM-COND` 升为 `THM-CA`。

记号同 `route-a/legacy/attempts/finite/endpoint-criterion.md` §1、§4：$a=\log\lambda$，$L=2a$，$\ell=\log2$，$\delta=L-\ell$，$\omega_n=\pi n/a$，$\Theta_{\rm arch}(t)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$，$\Theta_n=\Theta_{\rm arch}(\omega_n)$，$c_2=\log2/\sqrt2$，
$$A_M=\frac2L\sum_{n\le M}\frac1{\Theta_n}\int_{a-\delta}^{a}\cos^{2}(\omega_nx)\,dx=\frac2L\sum_{n\le M}\frac1{\Theta_n}\Bigl(\frac\delta2+\frac{\sin(2\omega_n\delta)}{4\omega_n}\Bigr),\qquad
\rho_M=2c_2\Bigl(\sqrt{A_M}+\Theta_{M+1}^{-1/2}\Bigr)^{2},\qquad B_M=\Theta_1(1-\rho_M).$$
$\epsilon_1^{(N)}$ 是 $QW_\lambda$ 在 $E_N$ 上偶块的最小特征值，$\Lambda_0^{(N)}=\lambda_1(\mathsf M^{+,(N)}|_{g_0^{\perp}})$。

### HYP

- `A-CORNER-CONCENTRATION-LB` `THM`（定理 3）：设 $2<\lambda^{2}<2.715409$、唯一活跃原子是 $\ell=\log2$。对一切 $N\ge1$ 与每个使 $\rho_M\le1$ 的 $M\ge1$，$\Lambda_0^{(N)}\ge B_M$。
- `A-LEVY-DIRICHLET` `THM`：$\Theta_{\rm arch}(t)=\Theta_{\rm arch}(0)+2\sum_{k\ge0}\frac{t^{2}}{b_k(b_k^{2}+t^{2})}$（$b_k=2k+\frac12$），关于 $\lvert t\rvert$ 严格递增。
- `A-SECTOR-STRUCTURE` `THM`：扇区矩阵元的闭式（含原子 $\ell=\log2$、$c=\log2/\sqrt2$）；$QW_\lambda$ 在 $E_1$ 偶部（基 $g_0,g_1$）上的 $2\times2$ 块是 $Q^{\rm even}+\frac12vv^{\mathsf T}$，$v_n=\langle g_n,P\rangle$。由 `route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py` 在球算术中求值（按路径载入，$128$ 位），$\lambda^{2}$ 以球给出。
- 引理 E（§2，初等，本文证明）：固定 $M$ 时 $B_M$ 的单调包络。
- 球算术：python-flint 0.9.0（arb），$128$ 位；分割点都是二进有理数，判定只用整球比较。

### DEP

`UNVER-NONDEG-INTERVAL`（本文结清的缺口）；`A-NONDEG-WINDOW`（使用者）；`A-CORNER-CONCENTRATION-LB`、`A-LEVY-DIRICHLET`、`A-SECTOR-STRUCTURE`。

## 1. 为什么需要区间一致性

推论 3.3 在 $2<\lambda^{2}\le2.015289137$ 上把定理 3 的界与 $\epsilon_1^{(1)}$ 比较。两边都是 $\lambda$ 的显式函数（不含 $N$，不需要特征值包络），但「界 $>\epsilon_1^{(1)}$ 在整段成立」原来只在 $7$ 个格点与一次阈值二分上核过（`route-a/legacy/attempts/finite/endpoint-criterion.md` §7.2）。右端 $2.015289137$ 正是「界 $=\epsilon_1^{(1)}$」的阈值：该点界 $0.00672808851484$、$\epsilon_1^{(1)}=0.006728087920366$，差 $5.9\times10^{-10}$；左边的薄片 $(2,2.003883]$ 上余量约 $19$ 倍。

## 2. 引理 E（单调包络）

**引理 E.** 固定 $M\ge1$，在 $2<\lambda^{2}<2.715409$ 上：

- (1) 每个 $\Theta_n$（$n\ge1$）关于 $\lambda$ 严格递减，且 $\Theta_n\ge\Theta_1>0$；
- (2) $A_M$ 关于 $\lambda$ 不减；
- (3) 故 $\rho_M$ 关于 $\lambda$ 不减；
- (4) 若 $2\le x<y<2.715409$ 且 $\rho_M(y)\le1$，则对一切 $\lambda^{2}\in(x,y]$：$\rho_M(\lambda)\le1$ 且 $B_M(\lambda)\ge B_M(y)$。

*证.* (1) 由 `A-LEVY-DIRICHLET`，级数的每一项关于 $\lvert t\rvert$ 严格递增，故 $\Theta_{\rm arch}$ 关于 $\lvert t\rvert$ 严格递增；$\omega_n=\pi n/a$ 关于 $a$ 严格递减，故 $\Theta_n$ 严格递减。$\Theta_n\ge\Theta_1$ 同理（$\omega_n\ge\omega_1$）；$\Theta_{\rm arch}$ 的零点在 $t=6.2898\ldots$，故 $\Theta_1>0\iff\lambda^{2}<2.715409\ldots$（定理 3 的设定）。

(2) 代换 $x=as$，因 $\omega_nx=\pi ns$、$\frac2L\cdot a=1$：
$$\frac2L\int_{a-\delta}^{a}\cos^{2}(\omega_nx)\,dx=\int_{1-\delta/a}^{1}\cos^{2}(\pi ns)\,ds,\qquad \frac\delta a=2-\frac{\ell}{a}\in(0,2).$$
$\delta/a$ 关于 $a$ 递增，积分区间向左伸长而被积函数非负，故此项不减；$\Theta_n^{-1}$ 为正且递增。两个非负不减因子之积不减，求和即得。

(3) $\Theta_{M+1}^{-1/2}$ 递增，与 (2) 合起来 $\sqrt{A_M}+\Theta_{M+1}^{-1/2}$ 不减。

(4) 由 (3)，$\rho_M(\lambda)\le\rho_M(y)\le1$。于是 $1-\rho_M(\lambda)\ge1-\rho_M(y)\ge0$，又 $\Theta_1(\lambda)\ge\Theta_1(y)>0$：
$$B_M(\lambda)=\Theta_1(\lambda)\bigl(1-\rho_M(\lambda)\bigr)\ge\Theta_1(y)\bigl(1-\rho_M(\lambda)\bigr)\ge\Theta_1(y)\bigl(1-\rho_M(y)\bigr)=B_M(y).\qquad\square$$

⚠️ 第二个不等号用到 $\Theta_1(y)>0$，第一个用到 $1-\rho_M(\lambda)\ge0$；$\rho_M(y)\le1$ 这个条件就是定理 3 的量词，不可去。

## 3. 证书的结构

对一片 $\lambda^{2}\in(x,y]$：

- **下界侧.** 在 $1\le M\le120$ 中取使 $B_M(y)$ 最大者，要求整球 $\rho_M(y)<1$。由引理 E 与定理 3，对一切 $\lambda^{2}\in(x,y]$、一切 $N\ge1$：$\Lambda_0^{(N)}(\lambda)\ge B_M(\lambda)\ge B_M(y)$。$B_M(y)$ 是二进点 $y$ 上的点求值（$\Theta_n$ 由 arb 的复 digamma 求值）。
- **上界侧.** 对固定的 $c\in\mathbb R^{2}\setminus\{0\}$，$\epsilon_1^{(N)}(\lambda)\le\epsilon_1^{(1)}(\lambda)\le R_c(\lambda):=c^{\mathsf T}A(\lambda)c/c^{\mathsf T}c$，$A(\lambda)$ 是 $E_1$ 偶部上的 $2\times2$ 块（含原子与极点项）。把 $\lambda^{2}$ 以球 $[x,y]$ 代入扇区引擎，得到对每个 $\lambda^{2}\in[x,y]$ 都包含 $A(\lambda)$ 的球矩阵，故 $\sup_{[x,y]}R_c\le\operatorname{upper}\bigl(c^{\mathsf T}A([x,y])c/c^{\mathsf T}c\bigr)$。$c$ 取 $y$ 处中点矩阵的最低本征向量（精确的二进浮点数）。
- **闭式在球上的适用性.** $2\le\lambda^{2}\le3$ 时唯一的原子是 $\ell=\log2$，$L-\ell\ge0$；$L=\ell$ 时原子在闭式中的贡献为零（对角元含因子 $L-\ell$，$\mathcal J_n$ 中 $\sin(2\pi n\ell/L)=0$），与无原子的值一致，所以含 $\lambda^{2}=2$ 的球也给出正确的包络。引擎按球中点决定原子；各片的中点都在 $(2,3)$ 内，脚本断言恰有一个原子 $\ell=\log2$、$c=\log2/\sqrt2$。arb 的球半径向上舍入，含 $\lambda^{2}=2$ 的球可能略伸到 $2$ 以下，那里带原子的闭式不是 $QW_\lambda$；但判定只要求包络包含每个 $\lambda^{2}\in[2,y]$ 处的真块，球里多出的点只扩大包络。
- **判定与加密.** 自适应二分，直到 $\operatorname{upper}(R_c)<\operatorname{lower}(B_M(y))$。参数球把宽度放大约 $56$ 倍（实测：$R_c$ 的球半径 $\approx55.7\,(y-x)$）；右端余量只有 $5.9\times10^{-10}$，那里的片宽约 $10^{-11}$。离开阈值时 $B_M$ 以斜率约 $-8.7$ 增大（向左），$\epsilon_1^{(1)}$ 的斜率约 $-0.05$，可容许的片宽按比约 $1+8.7/56$ 几何增长，片数只随距离的对数增长。
- **分割点.** $x_A=2$；$x_B=2151652988/2^{30}\ge2.003883$；$x_E=2215833839463/2^{40}\ge2.015289137$（$x_E-2.015289137<8\times10^{-13}$）。证书覆盖 $(2,x_E]\supseteq(2,2.015289137]$。

与缺口「如何验证」的差别：那里建议 $\epsilon_1^{(1)}$ 用单调上界。$2\times2$ 块一次求值约 $1$ 毫秒，几百片的代价可以忽略，所以上界侧直接用参数球，不需要为带原子的 $\epsilon_1^{(1)}$ 另证单调性；下界侧用的是缺口所说的单调包络（引理 E）。

## 4. 结果（`route-a/legacy/attempts/finite/nondeg-interval-certificate--cert.out.txt`）

- 校核（复现 `route-a/legacy/attempts/finite/endpoint-criterion.md` §7.2 与 `route-a/legacy/attempts/finite/endpoint-criterion--m5-arb.out.txt`）：$\lambda^{2}=2.003883$ 处 $M^{*}=25$、界 $0.143967344813049$、$\epsilon_1^{(1)}=0.00732425267063667$；$\lambda^{2}=2.015$ 处界 $0.00926353782676937$、$\epsilon_1^{(1)}=0.00674239882928901$；$\lambda^{2}=2.015289137$ 处界 $0.00672808851483540$、$\epsilon_1^{(1)}=0.00672808792036556$。
- **(a) 薄片 $(2,x_B]$**：$2$ 片。$(2,2.0019415]$：$M=37$，$B_M(y)\ge0.18637$，$\sup\epsilon_1^{(1)}\le0.12353$，裕量 $\ge0.0628$；$(2.0019415,x_B]$：$M=25$，$B_M(y)\ge0.1439673$，$\sup\epsilon_1^{(1)}\le0.12373$，裕量 $\ge0.0202$。（实测 $\epsilon_1^{(1)}$ 在此段不超过 $0.0076$；上界里多出的部分是参数球的放大。）
- **(b) $(x_B,x_E]$**：$190$ 片，向 $x_E$ 几何加密；靠近右端的各片都取 $M=15$，$\rho_{15}(x_E)=0.981051<1$。按右端到 $x_E$ 的距离 $r$ 分组，每个十进位约 $22$–$24$ 片，最窄的片宽 $5.3\times10^{-12}$。最小裕量 $5.88\times10^{-11}$，在距 $x_E$ 约 $2\times10^{-10}$ 的一片上。
- **右端点 $x_E$**：$B_{15}(x_E)=0.0067280885081794871$，$\epsilon_1^{(1)}(x_E)=0.0067280879203278099$（$2\times2$ 块最小特征值的闭式包络），差 $\ge5.8785\times10^{-10}$；两个包络的半径约 $10^{-36}$，远优于所需的 $10^{-12}$。
- 运行约 $1$ 秒。

## 5. 辖域与不做的事

- 结论到 $2.015289137$ 为止。这是定理 3 的界（对 $M$ 取最优）与 $\epsilon_1^{(1)}$ 相交之处；再往右比较本身失效（$\lambda^{2}=2.02$ 处 $\rho_{M^{*}}=1.083>1$，落在定理 3 的量词之外）。把 (a) 推过这里要走别的路（缺口 `UNVER-NONDEG-BEYOND-WINDOW`，等价判据 `A-NONDEG-PHI-CRITERION`）。
- 证书实际覆盖到二进点 $x_E$，略大于 $2.015289137$；记录只写 $2.015289137$。
- 本文只涉及条件 (a)（从而 A1★(i) 与偶扇区基态的单重）；不涉及 A1★(ii)、(GAP) 或无穷维的 (SIMP)。

