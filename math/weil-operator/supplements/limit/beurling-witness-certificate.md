---
rev: 17
route: A
area: limit
records: [A-GAP-FAILS-BEURLING-CA, BLOCKED-A-GAP-ON-BEURLING, A-SIMP-WEAKENING-FORCED, A-COMPLETENESS-OBSTRUCTION, A-SIMP-INF]
supersedes: []
outcome: ADVANCE
summary: (GAP) 在 $\mathcal B_a$ 上精确失效的介值证书（`A-GAP-FAILS-BEURLING-CA`）：$\lambda^{2}=3$、单原子 $\ell=\tfrac34\log3$，存在 $c^{*}\in(\tfrac{11}{32},\tfrac{13}{16})$ 使 $m_2^{+}=0$、$\epsilon_1=\mu_2^{+}$ 而 $\epsilon_1$ 单重；块下界、Galerkin 上界与本征向量残差包络，整段用 Weyl 平移。`BLOCKED-A-GAP-ON-BEURLING` 的见证由此有证书；弱化到 (SIMP) 是被迫的（`A-SIMP-WEAKENING-FORCED`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：lambda^2=3、ell=(3/4)log3、c*∈(11/32,13/16) 的严格实例；该实例 GAP_sec 失败但 SIMP 成立的球算术证书和复跑参数 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# (GAP) 在可容许控制对象上精确失效：$\lambda^{2}=3$、单原子 $\ell/2a=0.75$ 的介值证书

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 17，其中的状态标注与此不同时以此为准）
>
> - `A-GAP-FAILS-BEURLING-CA` `THM-CA`
> - `BLOCKED-A-GAP-ON-BEURLING` `WARN`
> - `A-SIMP-WEAKENING-FORCED` `NUM`
> - `A-COMPLETENESS-OBSTRUCTION` `THM-CA`
> - `A-SIMP-INF` `OPEN`

## 0. 头部

### CLAIM

**`A-GAP-FAILS-BEURLING-CA` `THM-CA`.** 取 $\lambda^{2}=3$（$2a=\log3$）与 Beurling 数据的单原子 $(\ell,c)$，$\ell=\tfrac34\log3$（$\ell/2a=0.75$）。则存在 $c^{*}\in(\tfrac{11}{32},\tfrac{13}{16})$，使在 $c=c^{*}$ 处：

1. $m_2^{+}=\langle P,\varphi_2^{+}\rangle^{2}=0$（(ND$_\infty$) 失效）；
2. $\epsilon_1=\mu_2^{+}$ **精确成立**，即 (GAP) 失效；
3. $\epsilon_1$ 在偶扇区中单重，即 (SIMP) 成立。

这把 `BLOCKED-A-GAP-ON-BEURLING` `WARN` 的见证由 `NUM` 升为 `THM-CA`：$\mathcal B_a$ 中确有 (GAP) 为假的成员，于是按 `A-COMPLETENESS-OBSTRUCTION` 推论 33.1（把 A1(ii) 换成 (GAP)，证明不变），(GAP) 是算术承重的（读法，没有单独的记录）。数值上 $c^{*}\approx0.5710$（$c^{*}/c_{\rm vM}\approx1.046$，`NUM`，与 `route-a/legacy/attempts/limit/simplicity-not-gap.md` §3.3 的表一致）。

记号：$A(c)=A^{\circ,+}_\lambda$ 是去极点偶块（特征值 $\mu_1^{+}<\mu_2^{+}<\cdots$，本征向量 $\varphi_k^{+}$），$\mathsf M^{+}(c)=A(c)+\tfrac12\lvert P\rangle\langle P\rvert$ 是 $QW_\lambda$ 的偶块，$\epsilon_1=\min\operatorname{Sp}\mathsf M^{+}$，$P=2\cosh\frac x2$，$\lVert P\rVert^{2}=4(\sinh a+a)$。

### HYP

- `A-SECTOR-STRUCTURE` `THM`：扇区矩阵元的闭式（对 Beurling 数据逐字成立），由 `route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py` 在球算术中求值；`A-LEVY-DIRICHLET` `THM`：原子 $(\ell,c)$ 在型中贡献 $c\int(\tilde v(x+\ell)-\tilde v(x))^{2}dx$，常数 $C_\lambda$ 中贡献 $2c$。
- `A-BLOCK-LOWER-BOUND` `THM`：扇区第 $k$ 个特征值的下界机器（Schur 矩阵 $\bar G(\mu)$ 的负惯性计数；远尾引理 5），与 Galerkin 上界（min-max）一起给出特征值的包络。
- `CCM25-P3.3` `THM`：$V_n$ 的线性包是 $QW_\lambda$ 的型核；Beurling 数据与真素数数据只差有界的原子项（$\lVert\mathsf M_\ell\rVert\le2$），型定义域与型核不变。耦合列属 $\ell^{2}$，所以三角多项式在 $A(c)$ 的算子定义域内，按坐标算的残差、Galerkin 上界与块下界都在这一型核上成立。
- `CCM25-T3.6` `THM`：$QW_\lambda$ 预解紧；Beurling 数据与真素数数据只差有界的原子项，预解紧保持，故 $A(c)$、$\mathsf M^{+}(c)$ 的谱离散。
- `CLASSIC-Gershgorin`：惯性计数（合同变换后的 Geršgorin 分量，Sylvester 惯性律是 min-max 的推论，背景）。
- 背景（§2 写出证明）：min-max 与 Weyl 不等式；残差–谱隙界；有界扰动下孤立单重特征值的 Riesz 投影连续；介值定理。
- 球算术：python-flint 0.9.0（arb），$128$ 位；判定只用整球比较。

### DEP

`A-GAP-CRITERION-INFDIM`、`A-GAP-ND-INFDIM`（(GAP) 与判据）；`A-SECTOR-STRUCTURE`、`A-LEVY-DIRICHLET`、`A-BLOCK-LOWER-BOUND`、`CCM25-P3.3`（矩阵元、包络与型核）；使用者：`BLOCKED-A-GAP-ON-BEURLING`（其见证）；note 中引用：`A-COMPLETENESS-OBSTRUCTION`、`A-SIMP-WEAKENING-FORCED`；相关：`A-SIMP-INF`。

## 1. 为什么要介值定理

(GAP) 失效是一条**等式** $\epsilon_1=\mu_2^{+}$，区间算术不能直接证等式；而固定 $\ell$ 时 $m_2^{+}(c)$ 在 $c^{*}$ 处是**二重**零点（$m_2^{+}=s^{2}$，$s=\langle P,\varphi_2^{+}\rangle$），也不能靠 $m_2^{+}$ 变号。可变号的是带符号的 $s$，但它依赖本征向量的符号约定。本文用一个固定向量 $u$ 把符号钉住：$f(c):=\langle P,\Pi_2(c)u\rangle=\langle P,\varphi_2^{+}\rangle\langle\varphi_2^{+},u\rangle$（$\Pi_2$ 是 $\mu_2^{+}$ 的谱投影）与 $\varphi_2^{+}$ 的符号无关；只要整段上 $\langle\varphi_2^{+}(c),u\rangle\ne0$，$f$ 的零点就是 $s$ 的零点。这是 `route-a/legacy/attempts/limit/simplicity-not-gap.md` §3.4 末所给方案的实现，(a)(b)(c) 三条都化为带 $O(10^{-2})$–$O(1)$ 绝对余量的严格不等式。

## 2. 引理

**引理 A（原子仿射进入，Weyl）.** $A(c)=A(0)-c\,\mathsf M_\ell$，$\mathsf M_\ell=S_\ell+S_\ell^{*}$（$S_\ell$ 是零延拓后平移 $\ell$ 再限制到 $I$），$\lVert\mathsf M_\ell\rVert\le2$；$\mathsf M^{+}(c)$ 同理。故对一切 $k$，$\mu_k^{+}(c)$ 与 $\lambda_k(\mathsf M^{+}(c))$ 关于 $c$ 是 $2$-Lipschitz 的。

*证.* 由 `A-LEVY-DIRICHLET`，型的变化是 $c\int(\tilde v(x+\ell)-\tilde v(x))^{2}dx-2c\lVert v\rVert^{2}=c\,(2\lVert v\rVert^{2}-2\langle\tilde v,\tilde v(\cdot+\ell)\rangle)-2c\lVert v\rVert^{2}=-c\langle v,\mathsf M_\ell v\rangle$；$\lVert S_\ell\rVert\le1$。$\mathsf M_\ell$ 与反射交换，保持偶扇区。最后一句是 Weyl 不等式（min-max）。$\square$

**引理 B（残差–谱隙界）.** 设 $A$ 自伴，$\mu$ 是单重孤立特征值、$\Pi$ 是其谱投影，$\theta\in\mathbb R$，$\delta=\operatorname{dist}(\theta,\operatorname{Sp}A\setminus\{\mu\})>0$。则对单位向量 $v$，$\lVert(1-\Pi)v\rVert\le\lVert(A-\theta)v\rVert/\delta$。

*证.* $(1-\Pi)$ 与 $A$ 交换，由谱定理 $\lVert(A-\theta)(1-\Pi)v\rVert\ge\delta\lVert(1-\Pi)v\rVert$，而左端 $=\lVert(1-\Pi)(A-\theta)v\rVert\le\lVert(A-\theta)v\rVert$。$\square$

**引理 C（投影的连续性）.** 若在 $c\in[c_-,c_+]$ 上 $\mu_2^{+}(c)$ 单重，且与 $\operatorname{Sp}A(c)$ 其余部分的距离有一致的正下界 $\delta_0$，则 $c\mapsto\Pi_2(c)$ 按范数连续，$f(c)=\langle P,\Pi_2(c)u\rangle$ 连续。

*证.* 固定 $c_0$，取圆周 $\Gamma=\{\lvert z-\mu_2^{+}(c_0)\rvert=\delta_0/2\}$。$\lvert c-c_0\rvert<\delta_0/8$ 时由引理 A，$\Gamma$ 上 $\operatorname{dist}(z,\operatorname{Sp}A(c))\ge\delta_0/4$，且 $\Gamma$ 内恰有 $\mu_2^{+}(c)$；$\Pi_2(c)=-\frac1{2\pi i}\oint_\Gamma(A(c)-z)^{-1}dz$，预解式恒等式 $(A(c)-z)^{-1}-(A(c_0)-z)^{-1}=(c-c_0)(A(c)-z)^{-1}\mathsf M_\ell(A(c_0)-z)^{-1}$ 给 $\lVert\Pi_2(c)-\Pi_2(c_0)\rVert\le\frac{\delta_0}2\cdot\frac{4}{\delta_0}\cdot\frac{2}{\delta_0}\cdot2\lvert c-c_0\rvert=\frac{8}{\delta_0}\lvert c-c_0\rvert$。$\square$

**引理 D（(GAP) 失效的谱刻画）.** 设在某个 $c$ 处 $m_2^{+}=0$、$\mu_2^{+}$ 单重，且 $\mu_2^{+}<\lambda_2(\mathsf M^{+})$。则 $\epsilon_1=\mu_2^{+}$，且 $\epsilon_1$ 是 $\mathsf M^{+}$ 的单重特征值。

*证.* $\varphi_2^{+}\perp P$，故 $\mathsf M^{+}\varphi_2^{+}=A\varphi_2^{+}=\mu_2^{+}\varphi_2^{+}$：$\mu_2^{+}\in\operatorname{Sp}\mathsf M^{+}$。它小于 $\lambda_2(\mathsf M^{+})$，只能是 $\lambda_1(\mathsf M^{+})=\epsilon_1$；$\lambda_1<\lambda_2$ 即单重。$\square$

## 3. 证书的结构与结论

$[c_-,c_+]=[\tfrac{11}{32},\tfrac{13}{16}]$ 分成 $15$ 段、半宽 $H=\tfrac1{64}$；$u$ 是 $c=\tfrac{37}{64}$ 处 Galerkin 矩阵（$E_N$，$N=120$）的 $\mu_2^{+}$-本征向量（精确的二进浮点数，单位化在球算术中做）。

**(A) 每一段 $[c_0-H,c_0+H]$ 上**（包络都在 $c_0$ 处算，再用引理 A 平移 $2H$）：
- 上界：$\mu_k^{+}(c_0)\le\lambda_k(A_{NN}(c_0))$（min-max），后者由 $A_{NN}-\tau$ 的负惯性计数严格夹住；
- 下界：$\mu_2^{+}(c_0)$、$\mu_3^{+}(c_0)$、$\lambda_2(\mathsf M^{+}(c_0))$ 由块下界（`A-BLOCK-LOWER-BOUND`，显式补模 $M=4000$，远尾引理 5）；
- 验证 $\mu_1^{\rm up}+2H<\mu_2^{\rm lo}-2H$、$\mu_2^{\rm up}+2H<\mu_3^{\rm lo}-2H$（$\mu_2^{+}$ 单重、孤立，引理 C 的前提），$\mu_2^{\rm up}+2H<\lambda_2(\mathsf M^{+})^{\rm lo}-2H$（引理 D 的前提；`BLOCKED-A-GAP-ON-BEURLING` 的 note 在 (4) 中写作整段 $g=\nu_1'-\mu_2^{+}>0$，这里以 $\lambda_2(\mathsf M^{+})-\mu_2^{+}>0$ 实现，二者在 $c^{*}$ 处相同：那里 $P\perp\varphi_2^{+}$、$\epsilon_1=\mu_2^{+}$，$\nu_1'=\lambda_2(\mathsf M^{+})$）；
- 对 $u$：$\theta_u=\langle u,A(c_0)u\rangle$，完整残差 $r_u=\lVert(A(c_0)-\theta_u)u\rVert$（$E_N$ 块、到 $N<m\le M$ 各模的闭式耦合与 $m>M$ 的远尾界；远尾：对 $m>M$，$(A_{\cdot m})^{\mathsf T}u=(-1)^{m}\bigl[\frac{\mathcal J_m}{\pi m}e_u+\sum_{p\ge1}(-1)^{p}u_p\rho_{pm}\bigr]$，$e_u=\sum_p(-1)^{p}w_pu_p$（$w_0=2^{-1/2}$，其余为 $1$），$\rho_{pm}=\frac{p\,(p\mathcal J_m/m-\mathcal J_p)}{\pi(m^{2}-p^{2})}$，$\lvert\rho_{pm}\rvert\le\frac{p\,\mathcal J^{*}}{\pi m(m-p)}$，$\mathcal J^{*}\ge\max(\max_{p\le N}\lvert\mathcal J_p\rvert,\sup_{m>M}\lvert\mathcal J_m\rvert)$，后者由引理 5；于是该坐标 $\le\frac am+\frac b{m(m-N)}$，$a=\frac{\mathcal J_{\rm far}\lvert e_u\rvert}\pi$，$b=\frac{\mathcal J^{*}\sum_pp\lvert u_p\rvert}\pi$，用 $\sum_{m>M}m^{-2}\le M^{-1}$ 求和得远尾的平方 $\le\frac{a^{2}}M+\frac{2ab}{M(M-N)}+\frac{b^{2}}{M(M-N)^{2}}$），$\lVert(A(c)-\theta_u)u\rVert\le r_u+2H<\min(\theta_u-\mu_1^{+}(c),\,\mu_3^{+}(c)-\theta_u)$，由引理 B 得 $\lVert(1-\Pi_2(c))u\rVert<1$，即 $\langle\varphi_2^{+}(c),u\rangle\ne0$。

**(B) 两端点 $c_\pm$**：取 Galerkin 的 $\mu_2^{+}$-本征向量 $v$（单位），$\theta=\langle v,A v\rangle$，完整残差 $r$，$\rho=r/\min(\theta-\mu_1^{+},\mu_3^{+}-\theta)\ge\lVert(1-\Pi_2)v\rVert$（引理 B）。写 $v=\alpha\varphi_2^{+}+w$，$\lVert w\rVert\le\rho$，则
$$f(c)=\alpha^{-2}\bigl(\langle P,v\rangle-\langle P,w\rangle\bigr)\bigl(\langle v,u\rangle-\langle w,u\rangle\bigr),$$
故 $\lvert\langle P,v\rangle\rvert>\lVert P\rVert\rho$ 且 $\lvert\langle v,u\rangle\rvert>\rho$ 时 $\operatorname{sign}f(c)=\operatorname{sign}(\langle P,v\rangle\langle v,u\rangle)$。

**结论.** 由 (A) 与引理 C，$f$ 在 $[c_-,c_+]$ 上连续；由 (B)，$f(c_-)>0>f(c_+)$；介值定理给出 $c^{*}$ 使 $f(c^{*})=0$。由 (A)，$\langle\varphi_2^{+}(c^{*}),u\rangle\ne0$，故 $\langle P,\varphi_2^{+}(c^{*})\rangle=0$，即 $m_2^{+}(c^{*})=0$；再由 (A) 的第三条与引理 D，$\epsilon_1(c^{*})=\mu_2^{+}(c^{*})$ 且单重。$\square$

## 4. 结果（`route-a/legacy/attempts/limit/beurling-witness-certificate--cert.out.txt`）

- (A)：$15$ 段全部通过。最小余量（精确下端点向下取；输出按就近舍入印出）：$\mu_2^{+}-\mu_1^{+}$ 一项 $1.847$，$\mu_3^{+}-\mu_2^{+}$ 一项 $0.7309$，$\lambda_2(\mathsf M^{+})-\mu_2^{+}$ 一项 $0.225$，$u$ 的重叠条件 $0.623$（都已扣去 $4H$ 的平移）。$r_u$ 在 $c=\tfrac{37}{64}$ 附近最小（$0.014$），到两端增至 $0.11$。
- (B)（精确端点向外取；证书输出按就近舍入印出）：$c=\tfrac{11}{32}$：残差 $\le0.01539$（远尾 $\le0.00338$），谱隙 $\ge0.7869$，$\rho\le0.01955$，$\langle P,v\rangle\ge0.1199$（阈值 $\lVert P\rVert\rho\le0.04149$），$\langle v,u\rangle\ge0.9973$，符号 $+$；$c=\tfrac{13}{16}$：残差 $\le0.01213$，谱隙 $\ge0.8462$，$\rho\le0.01434$，$\langle P,v\rangle\le-0.1281$（阈值 $\le0.03043$），$\langle v,u\rangle\ge0.9974$，符号 $-$。
- 运行约 $100$ 秒。

## 5. 辖域与不做的事

- 证的是一个 $\ell$（$\ell/2a=0.75$）、一个 $\lambda$（$\lambda^{2}=3$）上一个 $c^{*}$ 的存在；$c^{*}$ 只定位在 $(\tfrac{11}{32},\tfrac{13}{16})$ 内。其余支、其余 $\lambda$ 上的失效段（E18-J）与偶二重点仍是数值（`route-a/legacy/attempts/limit/simplicity-not-gap.md` §3.3）。
- 见证处 $\epsilon_2<\epsilon_1$（A1(ii) 失效，`A-GAP-FAILURE-INSIDE-PARITY-FAILURE-NUM`）没有证书化：那里的余量只有 $3.9\times10^{-3}$，而本文的 $c^{*}$ 定位宽度远大于此。
- 偶二重点的 Poincaré–Miranda 证书未做。
- 这条记录不影响对真素数族的窗口 `A-GAP-WINDOW` `THM-CA`。

