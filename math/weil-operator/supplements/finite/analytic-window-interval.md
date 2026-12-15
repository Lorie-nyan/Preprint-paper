---
rev: 14
route: A
area: finite
records: [A-ANALYTIC-WINDOW-INTERVAL-CA, A-STAR-ANALYTIC-WINDOW, A-NONDEG-WINDOW, A-ODD-CONCENTRATION-UB]
supersedes: []
outcome: ADVANCE
summary: 解析窗口的区间一致性：只覆盖 $U$ 递增段的论证改由 arb 证书承担，两条一元不等式在 $(1,2]$ 与 $(1,1.814906]$ 上成立（`A-ANALYTIC-WINDOW-INTERVAL-CA`）；`A-STAR-ANALYTIC-WINDOW`、`A-NONDEG-WINDOW` 的其余部分由 `A-EPS1-INTERVAL-CA`、`A-NONDEG-INTERVAL-CA` 补足；阈值与 $c_\psi$ 的末位按证书更正。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：命题 W1：U<Λ8 在 (0,log2] 与 E>U 至 λ²=1.814906 的实际 Arb 区间证书；U 严格凸、唯一极小点及 L≤0.05 的一致渐近预算。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 解析窗口的区间一致性：两条一元不等式的球算术证书

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 14，其中的状态标注与此不同时以此为准）
>
> - `A-ANALYTIC-WINDOW-INTERVAL-CA` `THM-CA`
> - `A-STAR-ANALYTIC-WINDOW` `THM-CA`
> - `A-NONDEG-WINDOW` `THM-CA`
> - `A-ODD-CONCENTRATION-UB` `THM`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `UNVER-EPS1-INTERVAL-UB` `CLOSED`，由 `A-EPS1-INTERVAL-CA` 结清
> - `UNVER-NONDEG-INTERVAL` `CLOSED`，由 `A-NONDEG-INTERVAL-CA` 结清

**用途**。`route-a/legacy/attempts/finite/n-uniform-window.md` 把 A1★ 在 $1<\lambda^{2}\le2$ 上归约为两条不含 $N$、不含特征值包络的一元不等式：
- (i) $U(L)<\Lambda_8(L)$（A1★(i)；§7.1），
- (ii) $E(\lambda)>U(L)$（A1★(ii)；§7.2），

其中 $L=\log\lambda^{2}$，$U(L)$ 是 $\tau_{00}$ 的初等上界（定理 G/H），$\Lambda_8(L)$ 是引理 $\Theta$ 的下界，$E(\lambda)$ 是定理 I 的奇扇区下界。该文件把 (i) 标为 `THM`、把 (ii) 在 $\lambda^{2}\le1.814905$ 上标为 `THM`，理由是「$E$ 关于 $a$ 递减已证，$U(L)$ 初等且单调性可手核，故区间一致」，(i) 则只有 $4000$ 点网格。本文件复核这一步，并给出替代的证明。

## CLAIM

> **命题 W1**（`THM-CA`）。(i) $U(L)<\Lambda_8(L)$ 对一切 $L\in(0,\log2]$；(ii) $E(\lambda)>U(L)$ 对一切 $1<\lambda^{2}\le1.814906$。证书：`route-a/legacy/attempts/finite/analytic-window-interval--rigorous.py`（python-flint 0.9.0 arb，精度 128 位，约 40 秒）。
> **推论**。与 `route-a/legacy/attempts/finite/n-uniform-window.md` 的归约（`A-EVEN-SECOND-EIG-LB`、`A-TAU00-ELEMENTARY-UB`、`A-THETA-ARCH-LOWER`、`A-ODD-GROUND-LB`、`A-EVEN-BLOCK-CLOSED-FORM`，均 `THM`）合起来：A1★(i) 对一切 $N\ge1$ 于 $1<\lambda^{2}\le2$、A1★(ii) 对一切 $N\ge1$ 于 $1<\lambda^{2}\le1.814906$ 成立，状态 `THM-CA`。

> **判定 W2**（复核结论）。原理由只覆盖一半：$U$ 在 $(1,2]$ 上先降后升（唯一极小点 $L_*\in[0.548774617,0.548774618]$，即 $\lambda_*^{2}\in[1.7311304198,1.7311304216]$；$U(L_*)\in[0.1593323543,0.1593323657]$）。在 $U$ 的递减段 $(1,1.7311304]$ 上 $E$ 与 $U$ 同向递减，端点比较推不出区间结论，且 $L\to0$ 时两者都 $\sim\log\frac1L\to+\infty$；原文对这一段没有论证。(i) 同样：$\Lambda_8(2\pi/L)$ 关于 $L$ 递减，在 $U$ 的递减段上不能只靠端点。结论本身为真（命题 W1），但原来的 `THM` 标法没有依据。

## HYP

- **(H1)** 辖域 $1<\lambda^{2}\le2$（没有活跃的素数原子；`route-a/legacy/attempts/finite/n-uniform-window.md` 的 HYP H1）。
- **(H2)** 归约各步取自 `route-a/legacy/attempts/finite/n-uniform-window.md` 定理 G、H、I、K 与引理 $\Theta$（索引记录见上）。
- **(H3)** 软件：python-flint 0.9.0（arb 球算术，`acb.integral` 带误差界的积分）。

## DEP

| 记录 | 状态 | 用途 |
| --- | --- | --- |
| `A-EVEN-SECOND-EIG-LB`、`A-TAU00-ELEMENTARY-UB`、`A-THETA-ARCH-LOWER` | `THM` | (i) 的归约 |
| `A-ODD-GROUND-LB`、`A-EVEN-BLOCK-CLOSED-FORM` | `THM` | (ii) 的归约 |
| `UNVER-EPS1-INTERVAL-UB` | `OPEN` | 不在本文件内：$1.814906<\lambda^{2}\le2$ 的 (ii) 对 $N\ge2$ 走 $E>\epsilon_1^{(2)}$，对 $N=1$ 走 $\epsilon_1^{(1)}<\langle h_1,QW_\lambda h_1\rangle$，两者的区间一致性都只有网格或单点 |

## 1. 证明结构（`route-a/legacy/attempts/finite/analytic-window-interval--rigorous.py`，输出 `route-a/legacy/attempts/finite/analytic-window-interval--rigorous.out.txt`）

**(A) $U$ 的形状。** $U$ 在 $(0,\log2]$ 上严格凸：$[0.05,\log2]$ 由 $55$ 个球验证；$(0,0.05]$ 有手算界 $U''\ge1/L^{2}-16.01/L-4\times10^{-6}>0$（证明链实际不依赖这一段）。唯一极小点如上。

**(B) (ii) 的递增段 $[1.7311304,1.814906]$。** 此处 $E-U$ 递减，只需端点值。$E$ 的严格下界 $E_{\rm low}$：层饼公式对任意截断 $c_n$ 都给 $E_{\rm low}\le E$；在每个格子区间上 $G(c)\le G(c_{i-1})+(c-c_{i-1})D_i$（逐元，$D_i$ 为球求值的上确界），$\lambda_{\max}$ 逐元单调且沿弦凸，故 $m$ 不超过弦；$\Theta$ 在 $t\in[0.3,200]$ 上凹（$\Theta''=\frac12\operatorname{Re}\zeta(3,\frac14+\frac{it}2)<0$，$400$ 个 Hurwitz $\zeta$ 球），故 $\int F'm\le\Delta F(\varphi_0+\varphi_h)/2$。细格 $h=2^{-14}$（$79865$ 段）：

| $\lambda^{2}$ | $E_{\rm low}$（严格） | $E_{\rm low}-U$ 严格下界 |
|---|---|---|
| 1.8149 | 0.1631267374619 | $\ge6.3452\times10^{-6}$ |
| 1.814905 | 0.1631219632641 | $\ge1.1398\times10^{-6}$ |
| 1.814906 | 0.1631210084285 | $\ge9.88\times10^{-8}$ |
| 1.8149061 | 0.1631209129451 | $\ge-5.3\times10^{-9}$（不能判定：真裕量 $2.2\times10^{-8}$ 小于本格的离散损失） |

**(C) (ii) 的递减段 $[0.05,L_-]$。** $22$ 段有限分割，每段要求 $E_{\rm low}(L_i)>U(L_{i-1})$（用 $E$ 关于 $a$ 递减与 $U$ 在该段递减）；最小裕量 $\ge0.0886$（最后一段 $[0.5402,0.5488]$）。夹缝 $[L_-,L_+]$：$E_{\rm low}(L_+)-\max U\ge0.0888$。

**(D) (ii) 的 $0<L\le0.05$。** 由引理 $\Theta$（$K=8$）：$\Theta(t)-\log t\ge\Theta_0+h(t)-\log b_8$，其中 $h(t)=2\sum_{k<8}\frac{t^{2}}{b_k(b_k^{2}+t^{2})}$、$b_k=2k+\frac12$。代入定理 I 的 $E(a)=\int\Theta(c/a)\,d\bar m(c)-2(\sinh a-a)$（$\bar m$ 是与 $a$ 无关的概率测度）得
$$E(a)-\log\tfrac1a\ \ge\ \Phi(a):=\int\Bigl[\Theta_0+h(c/a)+\log\tfrac c{b_8}\Bigr]d\bar m(c)-2(\sinh a-a).$$
**引理 D（$a$-一致性）**。$\Phi$ 对 $a$ 递减，故 $E(a)-\log\frac1a\ge\Phi(a_0)$ 对一切 $0<a\le a_0=0.025$。*证明.* 每一项 $\frac{t^{2}}{b(b^{2}+t^{2})}$ 在 $t\ge0$ 上递增，$c/a$ 随 $a$ 递减，所以 $h(c/a)$ 随 $a$ 递减；$d\bar m\ge0$ 与 $a$ 无关；$\frac{d}{da}\bigl[-2(\sinh a-a)\bigr]=-2(\cosh a-1)\le0$。$\square$

脚本对 $\Phi(a_0)$ 求严格下界 $\kappa_E$。层饼公式只需一个 $M\ge\bar m$：首段 $[0,2^{-8}]$ 用迹界 $\bar m(c)\le\beta(c)=\operatorname{tr}Q_c\le\frac{2c^{3}}{9\pi}$（由 $\tfrac12(1-\frac{\sin x}x)\le\frac{x^{2}}{12}$），并配 $\frac{d}{dc}\bigl[h(c/a_0)+\log c\bigr]\le\frac{4cS_3}{a_0^{2}}+\frac1c$（$h'(t)\le4tS_3$，$S_3=\sum_{k<8}b_k^{-3}$）；其余段用弦上界。结果 $\kappa_E\ge-1.1245059$。另一侧初等：$U(L)-\log\frac1a\le\kappa_U\le-2.0082173$（$L\le L_0$ 时各项单调）。裕量 $0.8837$。

**(E) (i)。** $(0,0.01]$ 上渐近界给 $\Lambda_8-U\ge1.33295$；$[0.01,\log2]$ 上 $185$ 个球全部为正。

## 2. 附带更正（数值，`route-a/legacy/attempts/finite/analytic-window-interval--num.py`，输出 `route-a/legacy/attempts/finite/analytic-window-interval--num.out.txt`）

- $c_\psi=4.874420382863563632542$（`A-ODD-CONCENTRATION-UB` 记 $4.8744190$，差 $1.4\times10^{-6}$）；严格下界 $c_\psi>4.87442038286$。$\partial E/\partial c_\psi=0$，对 $E$ 无影响。
- 阈值（数值）：$E=U$ 于 $\lambda^{2}=1.814906122$（原文 $1.814905117$）；$E=\tau_{00}$ 于 $1.820075452$；$E=\epsilon_1^{(1)}$ 于 $1.997812159$；$E=\epsilon_1^{(2)}$ 于 $2.003883156$；$\tau_{00}=\Theta(2\pi/L)$ 于 $2.208721768$；$U=\Lambda_8$ 于 $2.180451179$（一致）。
- `route-a/legacy/attempts/finite/n-uniform-window.md` §7.2 的表：$E$ 行在第七位小数上系统偏低约 $1.0\times10^{-6}$，$\tau_{00}$ 行有六列偏低 $1.5\times10^{-6}$，来自 float64 引擎在 $W$ 的对数奇点处的求积；$E(2)=0.0059397$，$E-\epsilon_1^{(2)}$ 于 $\lambda^{2}=2$ 为 $+0.002879492$（占 $E$ 的 $48.5\%$）。
- §7.1 的渐近常数：$U-\log\frac1L\to\log4+1+\frac\pi2+\Theta_0=-1.4151$，$\Lambda_8-\log\frac1L\to-0.0620$，差 $\to1.3532$（原文写 $2.9566$、$5.3103$、$2.354$，漏了 $\Theta_0$ 与 $U$ 的 $+1$；原表 $\lambda^{2}=1.0001$ 处裕量 $1.35309$ 与 $1.3532$ 相符）。
- 定理 I 的「$\bar m$ 为 $m_\psi$ 的递增包络」可简化：$G'(c)=\frac2\pi vv^{\mathsf T}\succeq0$，$m_\psi$ 本身单调不减，$\bar m:=\min(1,m_\psi)$。

