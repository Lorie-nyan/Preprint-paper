---
rev: 18
route: A
area: semilocal
records: [A-XI-TOEPLITZ-KERNEL, A-TOEPLITZ-BENIGN, B-SEMILOCAL-THRESHOLD]
supersedes: []
outcome: ADVANCE
summary: 平均运动乘子的 Toeplitz 算子：$\Xi_{\mathsf V}=c\,\chi_{-\mathbf 1}U_+U_-$ 是显式 Wiener–Hopf 分解，$T_{\Xi_{\mathsf V}}$ 满射、核由 $\{\mathbf m:0\le\langle\mathbf m\rangle<\vartheta\}$ 标号：$r=1$ 时是指标 $+1$ 的 Fredholm 算子，$r\ge2$ 时非 Fredholm，都不可逆（`A-XI-TOEPLITZ-KERNEL`）；`A-TOEPLITZ-BENIGN`、`B-SEMILOCAL-THRESHOLD` 据此陈述，不引 Coburn–Douglas。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：Xi_V 的显式 Wiener–Hopf 分解；T_Xi 满射、核空间精确表达及 r=1 指标 +1；r≥2 时核无穷维、非 Fredholm 的明确构造 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 平均运动乘子 $\Xi_{\mathsf V}$ 的 Toeplitz 算子：显式 Wiener–Hopf 分解；$r=1$ 时指标 $+1$，$r\ge2$ 时非 Fredholm

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 18，其中的状态标注与此不同时以此为准）
>
> - `A-XI-TOEPLITZ-KERNEL` `THM`
> - `A-TOEPLITZ-BENIGN` `THM`
> - `B-SEMILOCAL-THRESHOLD` `THM`

**用途**。拆分计划代号 CD1，照决定十四的第三种做法：在语料内证明，既不入单 Coburn–Douglas，也不立缺口。

问题出在两条记录：`A-TOEPLITZ-BENIGN` 的 CONSEQUENCE 与 `B-SEMILOCAL-THRESHOLD` 定理 8 的 (T2) 写的是「平均运动非零 ⟹ 非 Fredholm」，并引 Coburn–Douglas。⑭-1 的判定（P7R14-1-01）是：在记录所用的空间 $H^2_\succ$ 上，这在 $r=1$ 时不成立。

本文写出 $\Xi_{\mathsf V}$ 的显式 Wiener–Hopf 分解，由它算出 $T_{\Xi_{\mathsf V}}$ 的核与值域。结论是：对每个 $r\ge1$，$T_{\Xi_{\mathsf V}}$ 是满射但不是单射，因而不可逆；$r=1$ 时它是指标 $+1$ 的 Fredholm 算子，$r\ge2$ 时核无穷维、不是 Fredholm 算子。证明只用 Toeplitz 乘性规则，规则本身在引理 1 中证明。

## 0. 记号

- $\mathsf V_f=\{p_1,\dots,p_r\}$，$r\ge1$。$\Gamma_+\cong\mathbb Z^r$（$\mathbf m\mapsto\prod p_i^{m_i}$），对偶环面为 $\mathbb T^r$，特征 $\chi_{\mathbf m}(\theta)=e^{i\mathbf m\cdot\theta}$，$\chi_p:=\chi_{\mathbf e_p}$。
- $\langle\mathbf m\rangle:=\sum_im_i\log p_i$，$\vartheta:=\langle\mathbf 1\rangle=\sum_{p\in\mathsf V_f}\log p$。在 $s$-变量下 $\theta_p=s\log p$，$\chi_{\mathbf m}=e^{is\langle\mathbf m\rangle}$。
- 阿基米德正锥 $C_\succ=\{\mathbf m:\langle\mathbf m\rangle\ge0\}$。$H^2_\succ=\overline{\mathrm{span}}\{\chi_{\mathbf m}:\mathbf m\in C_\succ\}\subset L^2(\mathbb T^r)$，$P_\succ$ 是到它的正交投影（`A-RIESZ-NONMULT`）。
- $W(\mathbb T^r)$ 是 Fourier 系数绝对可和的函数组成的 Wiener 代数。对 $a\in W(\mathbb T^r)$，令 $T_a:=P_\succ M_a|_{H^2_\succ}$，有 $\lVert T_a\rVert\le\lVert a\rVert_\infty$。
- $a$ 称为**解析**，若其 Fourier 谱含于 $C_\succ$；称为**反解析**，若含于 $-C_\succ$。
- 乘子由 `A-ANTICOMM-DIAGONAL` 给出（其中 $p^{-is}=\chi_p^{-1}$）：$\Xi_{\mathsf V}=\prod_{p\in\mathsf V_f}\Xi_p$，
  $$\Xi_p=\frac{(1-p^{3/2}\chi_p^{-1})(1-p^{-1/2}\chi_p)}{(1-p^{-5/2}\chi_p)(1-p^{-1/2}\chi_p^{-1})}.$$

## CLAIM

> **定理 1（`A-XI-TOEPLITZ-KERNEL` `THM`）.** 设 $\mathsf V_f\ne\emptyset$ 有限，$r=\lvert\mathsf V_f\rvert$。
>
> (a) **分解。** $\Xi_{\mathsf V}=c\,\chi_{-\mathbf 1}\,U_+U_-$，其中 $c=\prod_p(-p^{3/2})$，$\chi_{-\mathbf 1}=\prod_p\chi_p^{-1}$，
> $$U_+=\prod_pu_{p,+},\quad u_{p,+}=\frac{(1-p^{-3/2}\chi_p)(1-p^{-1/2}\chi_p)}{1-p^{-5/2}\chi_p};\qquad U_-=\prod_p\frac1{1-p^{-1/2}\chi_p^{-1}}=m_{\mathsf V}^{-1}.$$
> $U_+^{\pm1}$ 是各 $\chi_p$ 的绝对收敛幂级数，谱在 $\mathbb Z^r_{\ge0}\subset C_\succ$；$U_-^{\pm1}$ 是各 $\chi_p^{-1}$ 的绝对收敛幂级数，谱在 $\mathbb Z^r_{\le0}\subset-C_\succ$。
>
> (b) **算子分解。** 在 $H^2_\succ$ 上 $T_{\Xi_{\mathsf V}}=c\,T_{U_-}T_{\chi_{-\mathbf 1}}T_{U_+}$；$T_{U_\pm}$ 可逆，且 $T_{U_\pm}^{-1}=T_{U_\pm^{-1}}$。
>
> (c) **核与值域。** $T_{\Xi_{\mathsf V}}$ 是满射，
> $$\ker T_{\Xi_{\mathsf V}}=T_{U_+^{-1}}\,\overline{\mathrm{span}}\{\chi_{\mathbf m}:0\le\langle\mathbf m\rangle<\vartheta\},\qquad\dim\ker T_{\Xi_{\mathsf V}}=\#\{\mathbf m\in\mathbb Z^r:0\le\langle\mathbf m\rangle<\vartheta\}\ge1 .$$
> 所以对每个 $r\ge1$，$T_{\Xi_{\mathsf V}}$ 都不可逆。
>
> (d) **$r=1$**（$\mathsf V_f=\{p\}$）。$\ker T_{\Xi_p}=\mathbb C\,u_{p,+}^{-1}$，值域是全空间。所以 $T_{\Xi_p}$ 是指标 $+1$ 的 Fredholm 算子。
>
> (e) **$r\ge2$**。对 $a=0,1,2,\dots$ 令 $\mathbf m_a=(a,-\lfloor a\log p_1/\log p_2\rfloor,0,\dots,0)$。这些 $\mathbf m_a$ 两两不同，且 $\langle\mathbf m_a\rangle\in[0,\log p_2)\subset[0,\vartheta)$。所以核无穷维，$T_{\Xi_{\mathsf V}}$ 不是 Fredholm 算子。
>
> 中间因子 $\chi_{-\mathbf 1}=e^{-is\vartheta}$ 承载了 $\Xi_{\mathsf V}$ 的平均运动 $\kappa(\Xi_{\mathsf V})=-\vartheta(\mathsf V_f)$（`A-TOEPLITZ-BENIGN` 的 THM 6）：$U_\pm$ 在环面上有连续的对数，平均运动为零。

**辖域**。定理 1 只处理 $\Xi_{\mathsf V}$ 这一个符号，不是一般几乎周期符号的 Coburn–Douglas 型定理。Coburn–Douglas 讲的是半直线上的 Wiener–Hopf 算子，频率取遍 $\mathbb R$；在那里，只要平均运动非零，不论 $r$ 是多少，算子都不是 Fredholm 的。$H^2_\succ$ 只含 $\log\Gamma_+$ 中的频率，$r=1$ 时这些频率是离散的，所以答案不同（P7R14-1-01）。

## HYP

- `A-RIESZ-NONMULT` `THM`：舞台 $H^2_\succ$，由 $\Gamma_+$ 上的阿基米德序给出（唯一因子分解）。
- `A-ANTICOMM-DIAGONAL` `THM`：$\Xi_{\mathsf V}$ 的公式。
- 背景：Wiener 代数对乘法封闭（绝对收敛级数之积）；有界算子的乘积与逆；Fredholm 算子的定义（值域闭，核与余核有限维）。

## DEP

`A-TOEPLITZ-BENIGN`（THM 5 用的是同一条乘性规则；CONSEQUENCE 由本条改写）、`B-SEMILOCAL-THRESHOLD`（定理 8 的 (T2) 由本条改写）、`A-FORBIDDEN-BANDS`（其 (i) 的绕数 $-1$ 与 (a) 中的 $\chi_p^{-1}$ 因子相对应）。

---

## 1. 乘性规则

**引理 1.** 设 $f,g\in W(\mathbb T^r)$。若 $f$ 反解析或 $g$ 解析，则 $T_fT_g=T_{fg}$。

*证明.* 对 $h\in H^2_\succ$，
$$T_fT_gh=P_\succ\bigl(f\,P_\succ(gh)\bigr)=P_\succ(fgh)-P_\succ\bigl(f\,(1-P_\succ)(gh)\bigr).$$
$W(\mathbb T^r)$ 中的函数与 $L^2$ 函数之积的 Fourier 系数是二者系数的卷积，所以积的谱含于二者谱的和集。

- 若 $g$ 解析，$gh$ 的谱含于 $C_\succ+C_\succ\subset C_\succ$，故 $(1-P_\succ)(gh)=0$。
- 若 $f$ 反解析，$(1-P_\succ)(gh)$ 的谱含于 $\{\langle\mathbf m\rangle<0\}$，与 $f$ 的谱 $\{\langle\mathbf m\rangle\le0\}$ 相加仍落在 $\{\langle\mathbf m\rangle<0\}$ 中，故 $P_\succ$ 把这一项化为零。

两种情形都得 $T_fT_gh=P_\succ(fgh)=T_{fg}h$。$\square$

`A-TOEPLITZ-BENIGN` 的 THM 5 用的就是这条规则。这里的证明只用 $\langle\cdot\rangle$ 的可加性。

## 2. 定理 1 的证明

**(a)** 由 $1-p^{3/2}\chi_p^{-1}=-p^{3/2}\chi_p^{-1}(1-p^{-3/2}\chi_p)$ 代入即得。把 $u_{p,+}$ 看作 $\chi_p$ 的有理函数，它的零点 $p^{3/2}$、$p^{1/2}$ 与极点 $p^{5/2}$ 都在闭单位圆盘之外，所以 $u_{p,+}^{\pm1}$ 是 $\chi_p$ 的绝对收敛幂级数。另一方面，$u_{p,-}^{-1}=1-p^{-1/2}\chi_p^{-1}$，而 $u_{p,-}=\sum_{k\ge0}p^{-k/2}\chi_p^{-k}$。有限个这样的因子相乘，仍在 Wiener 代数中，谱分别在 $\mathbb Z^r_{\ge0}$ 与 $\mathbb Z^r_{\le0}$ 中。$U_-=m_{\mathsf V}^{-1}$，与 `A-TOEPLITZ-BENIGN` THM 5 的 $m_{\mathsf V}=\prod_p(1-p^{-1/2}\chi_p^{-1})$ 一致。

**(b)** $U_-$ 反解析，由引理 1，$T_{\Xi_{\mathsf V}}=T_{U_-}T_{c\chi_{-\mathbf 1}U_+}$。$U_+$ 解析，再由引理 1，$T_{c\chi_{-\mathbf 1}U_+}=c\,T_{\chi_{-\mathbf 1}}T_{U_+}$。可逆性同样由引理 1 得到：右因子解析时 $T_{U_+}T_{U_+^{-1}}=T_1=I=T_{U_+^{-1}}T_{U_+}$；左因子反解析时 $T_{U_-}T_{U_-^{-1}}=I=T_{U_-^{-1}}T_{U_-}$。

**(c)** 先看中间因子。$T_{\chi_{-\mathbf 1}}\chi_{\mathbf m}=P_\succ\chi_{\mathbf m-\mathbf 1}$：当 $\langle\mathbf m\rangle\ge\vartheta$ 时它等于 $\chi_{\mathbf m-\mathbf 1}$，当 $0\le\langle\mathbf m\rangle<\vartheta$ 时它等于 $0$。所以 $T_{\chi_{-\mathbf 1}}$ 是部分等距：它把 $\overline{\mathrm{span}}\{\chi_{\mathbf m}:\langle\mathbf m\rangle\ge\vartheta\}$ 等距地映满 $H^2_\succ$（因为 $\chi_{\mathbf n}=T_{\chi_{-\mathbf 1}}\chi_{\mathbf n+\mathbf 1}$），核为 $K:=\overline{\mathrm{span}}\{\chi_{\mathbf m}:0\le\langle\mathbf m\rangle<\vartheta\}$。

再看整体。由 (b)，$T_{\Xi_{\mathsf V}}=c\,A\,T_{\chi_{-\mathbf 1}}\,B$，其中 $A=T_{U_-}$、$B=T_{U_+}$ 可逆，$c\ne0$。所以值域是 $A(H^2_\succ)=H^2_\succ$，核是 $B^{-1}K=T_{U_+^{-1}}K$，$\dim\ker=\dim K$。$\mathbf m=0$ 属于指标集，所以 $\dim\ker\ge1$。

**(d)** $r=1$ 时，$\langle m\rangle=m\log p\in[0,\log p)$ 只有 $m=0$。核是 $T_{u_{p,+}^{-1}}\mathbb C\chi_0=\mathbb C\,u_{p,+}^{-1}$，因为 $u_{p,+}^{-1}$ 解析，$P_\succ u_{p,+}^{-1}=u_{p,+}^{-1}$。值域是全空间，闭且余维为 $0$。所以 $T_{\Xi_p}$ 是 Fredholm 算子，指标为 $1-0=+1$。这与经典的 $\operatorname{ind}T_\phi=-\operatorname{wind}\phi$ 以及 $\operatorname{wind}\Xi_p=-1$（`A-FORBIDDEN-BANDS` 的 (i)）一致，但证明不用这一经典结果。

**(e)** $r\ge2$ 时，$\langle\mathbf m_a\rangle=a\log p_1-\lfloor a\log p_1/\log p_2\rfloor\log p_2\in[0,\log p_2)$，而 $\vartheta\ge\log p_1+\log p_2>\log p_2$。$\mathbf m_a$ 的第一个坐标两两不同，所以指标集无穷，$\ker T_{\Xi_{\mathsf V}}$ 无穷维。Fredholm 算子的核是有限维的，所以 $T_{\Xi_{\mathsf V}}$ 不是 Fredholm 算子。这一步既不用 $\log p_i$ 在 $\mathbb Q$ 上的线性无关性，也不用 $\log\Gamma_+$ 的稠密性。$\square$

## 3. 对两条记录与一份 attempt 的改写

- **`A-TOEPLITZ-BENIGN`。** CONSEQUENCE 中的「mean-motion obstruction ($r\ge1$, fatal: non-Fredholm)」改为：平均运动障碍在每个 $r\ge1$ 都出现，此时 $T_{\Xi_{\mathsf V}}$ 不可逆；$r=1$ 时它是指标 $+1$ 的 Fredholm 算子，$r\ge2$ 时不是 Fredholm 算子（本条）。两种障碍逻辑独立这一结论不变：$w_{\mathsf V}$（$r\ge2$，$\kappa=0$，可逆）有序障碍而无平均运动障碍；$\Xi_{\{p\}}$（$r=1$，$\kappa=-\log p\ne0$，不可逆）有后者而无前者。`hyp` 中「non-zero mean motion implies non-Fredholmness (Coburn-Douglas)」一句去掉，改引本条；`note` 中 `L-NOREG` 的一段相应改写。
- **`B-SEMILOCAL-THRESHOLD`。** 定理 8 的 (T2)「triggers at $r\ge1$; non-Fredholm」改为：在 $r\ge1$ 触发，$T_{\Xi_{\mathsf V}}$ 不可逆；$r=1$ 时是指标 $+1$ 的 Fredholm 算子，$r\ge2$ 时不是 Fredholm 算子。`hyp` 加本条。
- **`route-a/legacy/attempts/semilocal/riesz-nonmultiplicativity.md`。** 以下各处在 `records/audit_thirty/corrections.jsonl` 登记更正：§0 表的 audit_six 行；§0.1 中「AP 分解与平均运动」一条；CLAIM 6 及其下的 (T2) 一行；HYP 的 H5；§6 定理 6 表的 (T2) 行与「只有 (T2)」行；§7.1 定理 8 表的「症状」行。

## 4. 数值核对（不是证明的一部分）

脚本是 `route-a/legacy/attempts/semilocal/mean-motion-toeplitz--check.py`，输出在 `route-a/legacy/attempts/semilocal/mean-motion-toeplitz--check.out.txt`。

- **(a) 分解式。** $p=2,3,5$ 时，分解式在单位圆上的相对残差不超过 $8\times10^{-16}$；$\Xi_p$ 的绕数都是 $-1.0000000$。
- **(d) $r=1$，$p=2$。** 截断矩阵 $T_N=(\hat\Xi_2(j-k))_{0\le j,k<N}$ 恰有一个奇异值趋于零：$N=20,40,80,160$ 时分别为 $3.0\times10^{-3}$、$2.9\times10^{-6}$、$2.8\times10^{-12}$、$1.2\times10^{-17}$。其余奇异值都 $\ge2.22$。核向量 $u_{2,+}^{-1}$ 的残差在 $N=160$ 时为 $6.9\times10^{-16}$。
- **(e) $r=2$，$\mathsf V_f=\{2,3\}$。** 对 $0\le\langle\mathbf m\rangle<\log6$ 的八个 $\mathbf m$，$\Xi U_+^{-1}\chi_{\mathbf m}$ 在阿基米德正锥上的质量占比不超过 $9.1\times10^{-16}$（用 $512^2$ 网格的二维 FFT 计算）；对 $\langle\mathbf m\rangle\ge\log6$ 的两个 $\mathbf m$（其一是边界点 $\langle\mathbf m\rangle=\log6$），这一占比是 $0.58$。盒子 $\lvert m_i\rvert\le5,10,20,40,80$ 中满足 $0\le\langle\mathbf m\rangle<\log6$ 的 $\mathbf m$ 分别有 $18$、$34$、$67$、$132$、$263$ 个。前四个数与 ⑭-1 的复算一致。

## 5. `L-NOREG` 判定

- 不引外部定理。Coburn–Douglas 的定理（半直线上的几乎周期符号）与 Toeplitz 指数定理都不用；前者只在 `sources/audit_thirty/README.md` 中作归属。
- 背景：Wiener 代数的乘法、有界算子的乘积与逆、Fredholm 算子的定义。
