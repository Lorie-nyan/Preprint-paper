---
rev: 17
route: A
area: limit
records: [A-LOGLAP-ODD-LOWER-CA, A-LOGLAP-ODD-CONSTANT-NUM, A-LOGLAP-ODD-UPPER-CA]
supersedes: []
outcome: ADVANCE
summary: $\mu_1^{-}(\mathcal L_1)$ 的严格下界（`A-LOGLAP-ODD-LOWER-CA`）：奇扇区尾块用权 $j^{-1/2}$ 的 Schur 检验、Schur 补与耦合块的闭式上界、球矩阵的合同变换与 Gershgorin；$\mu_1^{-}\ge0.8663255093$，与上界 `A-LOGLAP-ODD-UPPER-CA` 合成 $[0.8663255093,0.8665755676]$，外推值在其中（`A-LOGLAP-ODD-CONSTANT-NUM`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：mu_1^-(L_1)≥0.8663255093 的严格奇尾块证书；与严格上界结合的 [0.8663255093,0.8665755676] 包络及具体无限尾预算 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# $\mu_1^{-}(\mathcal L_1)$ 的严格下界：奇扇区的尾块、Schur 补与球算术

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 17，其中的状态标注与此不同时以此为准）
>
> - `A-LOGLAP-ODD-LOWER-CA` `THM-CA`
> - `A-LOGLAP-ODD-CONSTANT-NUM` `NUM`
> - `A-LOGLAP-ODD-UPPER-CA` `THM-CA`

## 0. 头部

### CLAIM

**`A-LOGLAP-ODD-LOWER-CA` `THM-CA`.** 普适对数 Laplace 算子 $\mathcal L_1$ 奇扇区的谱底满足
$$\mu_1^{-}(\mathcal L_1)\ \ge\ 0.8663255093 .$$
与 `A-LOGLAP-ODD-UPPER-CA` `THM-CA`（$\mu_1^{-}\le0.8665755676$）合起来，$\mu_1^{-}\in[0.8663255093,\,0.8665755676]$（宽 $2.5\times10^{-4}$）；`A-LOGLAP-ODD-CONSTANT-NUM` 的外推值 $0.8664601$ 落在其中。由 `A-LOGLAP-SCALING`，$\mu_1^{-}(\mathcal L_a)=\mu_1^{-}(\mathcal L_1)-\log a$。

### HYP

- `A-LOGLAP-CLOSED-FORM` `THM`：正弦基 $v_n(s)=\sin(\pi n(1-s))$（$n\ge1$，标准正交，张成奇扇区，在型定义域内）下奇块的闭式 $\mathsf A_{ij}=\frac{b_i-b_j}{i-j}-\frac{b_i+b_j}{i+j}$（$i\ne j$），$\mathsf A_{ii}=D(i)-\frac{b_i}i$，$b_n=\frac{\mathrm{Si}(2\pi n)}{2\pi}$，$D(n)=\log(\pi n)-\mathrm{Ci}(2\pi n)$；型定义域与 form core 同该记录（与 `A-LOGLAP-ENCLOSURE` 用于偶扇区的设定相同），谱离散，$\mu_1^{-}$ 由 min-max 给出。
- `route-a/legacy/attempts/limit/universal-endpoint-certificate.md` 的三条 `THM` 部分：§1.1 的两条初等推论 (B1)(B2)——由 `A-LOGLAP-CLOSED-FORM` 的闭式与 `CLASSIC-SiCiAuxiliary`，$b_n=\frac14-\beta_n$，$0<\beta_n=\frac{f(2\pi n)}{2\pi}<\frac cn$，$\lvert\beta'(t)\rvert=g(2\pi t)<\frac c{t^{2}}$，$D(n)=\log(\pi n)+g(2\pi n)>\log(\pi n)$，$c=\frac1{4\pi^{2}}$；§3.1 引理 3.1 中 $P$ 的 Frobenius 界 $\lVert P\rVert_F^{2}\le\frac{2c^{2}}{N^{2}}$（初等，下面引理 T 的 (3) 所用）；§3.2 的引理 3.2（Schur 补下界，对任意对称分块成立）。
- `CCM25-P3.3` `THM`（$V_n$ 的线性包是 $QW_\lambda$ 的型核）与 `A-LOGLAP-IDENTIFICATION` `THM`（$A^{\circ}_\lambda=\mathcal L_a+B_\lambda$，$B_\lambda$ 有界，型定义域相同）：取 $\lambda=e$（$a=1$），$V_n\propto e^{i\pi ns}$；$QW_\lambda$ 与 $A^{\circ}_\lambda$ 只差有界的极点秩二项，有界扰动不改变型核，宇称投影在型范数下有界，所以正弦有限和 $\mathrm{span}\{v_n\}$ 是 $\mathcal L_1$ 奇部的型核（下面的矩阵不等式都在它上面算，再按闭包延拓）。
- `CLASSIC-Gershgorin`：合同变换后的正定性判定（严格对角占优且对角为正 ⟹ 正定）；Sylvester 惯性定律（背景）。
- 球算术：python-flint 0.9.0（arb），$128$ 位；$\mathrm{Si}$、$\mathrm{Ci}$、$\log$ 用 arb 的严格求值。

### DEP

`A-LOGLAP-CLOSED-FORM`、`A-LOGLAP-ENCLOSURE`、`A-LOGLAP-ODD-UPPER-CA`、`A-LOGLAP-SCALING`、`CCM25-P3.3`、`A-LOGLAP-IDENTIFICATION`；使用者：`A-LOGLAP-ODD-CONSTANT-NUM`（外推值由此得到区间包络）。模型算子，不承重。

## 1. 结构分解（奇扇区）

由 (B1)，对 $i,j\ge1$：
$$\mathsf A=\mathrm{diag}\bigl(D(i)\bigr)-\tfrac12H_0+E,\qquad H_0=\Bigl(\frac1{i+j}\Bigr),\qquad E_{ij}=\underbrace{\frac{\beta_j-\beta_i}{i-j}}_{P_{ij}\ (P_{ii}=0)}+\underbrace{\frac{\beta_i+\beta_j}{i+j}}_{R_{ij}} .$$
（对角：$-\frac12H_0$ 贡献 $-\frac1{4i}$，$R_{ii}=\frac{\beta_i}i$，合起来 $-\frac{b_i}i$。）与偶扇区（$+\frac12H_0$，`route-a/legacy/attempts/limit/universal-endpoint-certificate.md` §1.2）相反，这里 Hilbert 型核带负号，所以偶扇区尾块引理 3.1 里「$H_0\succeq0$ 直接丢掉」的一步不能照搬；下面用加权的 Schur 检验代替。

## 2. 尾块下界

**引理 T.** 设 $N\ge1$，$\mathsf A_{22}$ 为指标 $>N$ 的主子块（二次型意义，在有限序列上）。则
$$\lambda_{\min}(\mathsf A_{22})\ \ge\ \Lambda_N:=\log\bigl(\pi(N+1)\bigr)-\arctan\sqrt{\tfrac{N+1}N}-\frac{(1+\sqrt2)\,c}{N}.$$

*证.* 三项分开。

(1) $D(m)>\log(\pi m)$（(B2)）。

(2) 对 $K=H_0^{(>N)}$ 与正权 $p_j=j^{-1/2}$，由 $2\lvert x_mx_j\rvert\le x_m^{2}\frac{p_j}{p_m}+x_j^{2}\frac{p_m}{p_j}$ 与 $K$ 的对称性，
$$\langle x,Kx\rangle\le\sum_{m>N}x_m^{2}\,r_m,\qquad r_m=\sum_{j>N}\frac{\sqrt m}{\sqrt j\,(m+j)}\le\sqrt m\int_N^{\infty}\frac{dx}{\sqrt x\,(m+x)}=2\arctan\sqrt{\tfrac mN}$$
（被积函数递减，和不超过积分；代换 $x=y^{2}$）。故 $-\frac12K\succeq-\mathrm{diag}\bigl(\arctan\sqrt{m/N}\bigr)$。

(3) $\lVert E^{(>N)}\rVert\le\lVert P^{(>N)}\rVert_F+\lVert R^{(>N)}\rVert_F\le\frac{\sqrt2c}N+\frac cN$：$P$ 与偶扇区引理 3.1 的 $P$ 是同一个矩阵（那里 $\lVert P\rVert_F^{2}\le\frac{2c^{2}}{N^{2}}$）；$0<R_{ij}\le\frac c{ij}$ 给 $\lVert R\rVert_F\le c\sum_{i>N}i^{-2}\le\frac cN$。

合起来 $\mathsf A_{22}\succeq\mathrm{diag}\bigl(\phi(m)\bigr)-\frac{(1+\sqrt2)c}N$，$\phi(m)=\log(\pi m)-\arctan\sqrt{m/N}$。$\phi'(m)=\frac1m-\frac{\sqrt N}{2\sqrt m\,(N+m)}>0$（因 $2(N+m)\ge4\sqrt{Nm}>\sqrt{Nm}$），故 $\min_{m>N}\phi=\phi(N+1)$。$\square$

与不加权的界 $\frac12\lVert H_0\rVert\le\frac\pi2$ 相比，$N=800$ 时 $\Lambda_N=7.04480$ 对 $6.25972$；原因是 $H_0$ 的范数只有在跨很多个二进尺度的向量上才接近 $\pi$，而那里对角 $\log(\pi m)$ 已经长大。

## 3. Schur 补与耦合块

**引理 S**（`route-a/legacy/attempts/limit/universal-endpoint-certificate.md` 引理 3.2）。设 $\Lambda\le\lambda_{\min}(\mathsf A_{22})$，$\mu^{*}<\Lambda$，$G=\mathsf A_{12}\mathsf A_{12}^{\mathsf T}$。则 $\mu_1(\mathsf A)\ge\min\bigl(\lambda_1(\mathsf A_{11}-\frac{G}{\Lambda-\mu^{*}}),\ \mu^{*}\bigr)$。无穷维下的适用：耦合列 $(\mathsf A_{im})_{m>N}$ 属 $\ell^{2}$（下式 $\lvert\mathsf A_{im}\rvert\le\frac1{2(m+i)}+\frac{4c}{i(m+i)}$），交叉项在型定义域上有定义；引理 T 的尾块下界在有限序列上成立，由型核的稠密性延拓到尾部的型定义域；$\mu_1(\mathsf A)$ 由型核上的 min-max 给出。

**耦合块.** 对 $i\le N<m$，由 (B1)
$$\mathsf A_{im}=-h^{(m)}_i+\rho_{im},\qquad h^{(m)}_i=\frac1{2(m+i)},\qquad \rho_{im}=\frac{2(m\beta_i-i\beta_m)}{m^{2}-i^{2}} .$$
$m\beta_i-i\beta_m=(m-i)\beta_i+i(\beta_i-\beta_m)$，而 $\beta_i<\frac ci$、$\lvert\beta_i-\beta_m\rvert\le c(\frac1i-\frac1m)$（(B2)），故 $\lvert m\beta_i-i\beta_m\rvert\le\frac{2c(m-i)}i$，$\lvert\rho_{im}\rvert\le\frac{4c}{i(m+i)}$。于是
$$g_\rho:=\sum_{m>N}\lVert\rho^{(m)}\rVert^{2}\le\sum_{m>N}\frac{16c^{2}}{m^{2}}\sum_{i\ge1}\frac1{i^{2}}\le\frac{16c^{2}}N\cdot\frac{\pi^{2}}6=\frac1{6\pi^{2}N}.$$
对任意 $t>0$，$-(h\rho^{\mathsf T}+\rho h^{\mathsf T})\preceq t\,hh^{\mathsf T}+t^{-1}\rho\rho^{\mathsf T}$，故
$$G\preceq(1+t)\,G_0+(1+t^{-1})\,g_\rho\,I,\qquad (G_0)_{ij}=\sum_{m>N}\frac1{4(m+i)(m+j)} .$$
$G_0$ 的元素：$i\ne j$ 时由部分分式与伸缩，$(G_0)_{ij}=\frac{H_{N+j}-H_{N+i}}{4(j-i)}$（$H_k$ 为调和数，有限和）；对角 $(G_0)_{ii}=\frac14\sum_{k>N+i}k^{-2}\le\frac1{4(N+i+\frac12)}$（$k^{-2}\le\int_{k-1/2}^{k+1/2}x^{-2}dx$）。以此上界替换对角得 $G_0'\succeq G_0$。不需要 digamma。

## 4. 证书

取 $N=800$，$\mu^{*}=0.8665755676$（`A-LOGLAP-ODD-UPPER-CA` 的上界，只作 Schur 参数；任何 $\mu^{*}<\Lambda_N$ 都合法，只要最后的 $\sigma\le\mu^{*}$），$t$ 取使 $t\langle v,G_0v\rangle+t^{-1}g_\rho$ 近似最小者（$v$ 为 $\mathsf A_{11}$ 的 Ritz 向量；任何 $t>0$ 都合法）。令
$$S'=\mathsf A_{11}-\frac{(1+t)G_0'+(1+t^{-1})g_\rho I}{\Lambda_N-\mu^{*}}\ \preceq\ \mathsf A_{11}-\frac{G}{\Lambda_N-\mu^{*}} .$$
$S'$ 在 arb 中装配（$800\times800$ 球矩阵）。取 $\mathrm{mid}(S')$ 的浮点本征向量矩阵 $V$（精确的二进浮点数），算 $B=V^{\mathsf T}S'V$、$C=V^{\mathsf T}V$（球矩阵乘法）。若 $B-\sigma C$ 严格对角占优且对角为正，则 $B-\sigma C\succ0$（Gershgorin），从而 $V$ 可逆且 $S'-\sigma I\succ0$（Sylvester）；由引理 S，$\mu_1^{-}\ge\min(\sigma,\mu^{*})=\sigma$。对 $\sigma$ 二分 $40$ 步。

**结果**（`route-a/legacy/attempts/limit/loglap-odd-lower-certificate--cert.out.txt`）：

- 标量：$b_1=0.225705833395070$，$D(1)=1.16729054759575$；(B1)(B2) 在 $n\le800$ 上逐个核对（球比较）。
- $\lambda_1(\mathsf A_{11})=0.8666886654$（Ritz，上界；$N=1600$ 时为 $0.8665755675$）。
- $\Lambda_{800}\ge7.04480392376$；$g_\rho\le2.1109\times10^{-5}$；$\langle v,G_0v\rangle=1.817\times10^{-3}$；$t=0.10778$。
- $S'-\sigma I\succ0$ 对 $\sigma=0.866325509362$；Gershgorin 行和最大 $5.44\times10^{-13}$（$\le5.5\times10^{-13}$）。外舍到十位：$\mu_1^{-}\ge0.8663255093$。
- 运行约 $6$ 秒。

**精度的来源.** 下界与真值之差主要来自 Schur 补用一致的分母 $\Lambda_N-\mu^{*}$ 代替尾块的真预解式（$O(1/N)$）：float64 原型给出 $N=400,800,1200,1600$ 时下界 $0.866169,0.866326,0.866374,0.866397$，而 Ritz 上界是 $0.866911,0.866689,0.866613,0.866576$。$N=800$ 时，同时取 $t=1$ 与不加权的尾块界，下界只有 $0.865997$；只把尾块界换成不加权的，下界是 $0.866272$。

## 5. 辖域与不做的事

- 模型算子 $\mathcal L_a$，不承重（`A-LOGLAP-ODD-UPPER-CA` 的 note：(ALT) 在真素数族上于 $\lambda^{2}\gtrsim2.65138$ 为假，`BLOCKED-A-PARITY-ALTERNATION`）。
- 只给 $\mu_1^{-}$ 的下界；$\mu_2^{-}$ 等不做。$\mu_1^{-}$ 的上界沿用 `A-LOGLAP-ODD-UPPER-CA`（$N=1600$ 的 Rayleigh 商），本文不另证。
- 与偶扇区证书（`A-LOGLAP-ENCLOSURE`）的差别：那里有限块的正定性用浮点 Cholesky 加舍入误差界（`CLASSIC-FloatRoundingBounds`），这里全部在球算术里做（合同变换＋Gershgorin），不需要浮点误差分析。

