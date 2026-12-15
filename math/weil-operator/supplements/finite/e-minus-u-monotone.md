---
rev: 17
route: A
area: finite
records: [A-E-MINUS-U-MONOTONE, A-STAR-II-SINGLE-POINT-CA, A-ENDPOINT-EQUIVALENCE]
supersedes: []
outcome: ADVANCE
summary: $E-U$ 的单调归约与 A1★(ii) 的单点证法（`A-E-MINUS-U-MONOTONE`、`A-STAR-II-SINGLE-POINT-CA`）：$t\Theta_{\rm arch}'(t)\ge1$（$t\ge1$），$U+\log a$ 严格递增，于是 $(1,1.814906]$ 上的 (ii) 只需端点值 $E_{\rm low}-U\ge9.8823912\times10^{-8}$（`A-ANALYTIC-WINDOW-INTERVAL-CA` 的证书输出）；`A-ENDPOINT-EQUIVALENCE` 的锚点单点出处写进其 note。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：t Θ′(t)≥1 (t≥1) 的 Euler–Maclaurin 有理函数下界及六次多项式正性；E+log a 与 U+log a 的严格反向单调性；单端点 λ²=1.814906 认证。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# $E-U$ 的单调归约与 A1★(ii) 的单点证法

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 17，其中的状态标注与此不同时以此为准）
>
> - `A-E-MINUS-U-MONOTONE` `THM`
> - `A-STAR-II-SINGLE-POINT-CA` `THM-CA`
> - `A-ENDPOINT-EQUIVALENCE` `THM-COND`；前提 `A-CROSSING-EXCLUSION-NONDEG` `THM-COND`、`UNVER-NONDEG-BEYOND-WINDOW` `OPEN`、`UNVER-SIGN-ANCHOR-FINITE-N` `OPEN`

## 0. 头部

### CLAIM

**`A-E-MINUS-U-MONOTONE` `THM`.** 记 $E(\lambda)$ 为定理 I 的 $N$-无关下界（`A-ODD-GROUND-LB`），$U(L)$ 为定理 H 的初等上界（`A-TAU00-ELEMENTARY-UB`），$a=\log\lambda$，$L=2a$，$\tau(t):=t\,\Theta_{\rm arch}'(t)$。则

- (i) $\tau(t)\ge1$ 对一切 $t\ge1$；
- (ii) $a\mapsto E(a)+\log a$ 在 $0<a<c_\psi$ 上严格递减；
- (iii) $a\mapsto U(2a)+\log a$ 在 $0<a\le\frac12\log2$ 上严格递增；

故 $E-U$ 在 $1<\lambda^{2}\le2$ 上关于 $\lambda$ 严格递减。

**`A-STAR-II-SINGLE-POINT-CA` `THM-CA`.** A1★(ii) 于 $1<\lambda^{2}\le1.814906$ 对一切 $N\ge1$ 成立：由上条，$E-U$ 在该区间上严格递减，而端点处 $E_{\rm low}-U\ge9.8823912\times10^{-8}$（`A-ANALYTIC-WINDOW-INTERVAL-CA` 的证书输出，certified；$E_{\rm low}\le E$），于是 $E>U$ 于整段，
$$\epsilon_1^{(N)}\le\tau_{00}\le U(L)<E(\lambda)\le\epsilon_2^{(N)}\qquad(N\ge1).$$
取同一份输出在 $\lambda^{2}=1.8149$ 处的 $E_{\rm low}-U\ge6.3452158\times10^{-6}$（裕量大六十余倍）则得 $1<\lambda^{2}\le1.8149$。这是该区间上 (ii) 的第二证法；(ii) 于 $(1,1.814906]$ 本来就是 `THM-CA`（`A-ANALYTIC-WINDOW-INTERVAL-CA`），`A-STAR-ANALYTIC-WINDOW` 的状态不因本条而变。

⚠️ 本文的 $E-U$ 单调归约与 `route-a/legacy/attempts/finite/analytic-window-interval.md` §1 (D) 的「引理 D（$a$-一致性）」不是同一条（后者只管 $\Phi(a)$ 在 $a\le0.025$ 上的递减），所以两条新记录另起名。

### HYP

- `A-LEVY-DIRICHLET` `THM`：$\Theta_{\rm arch}(t)=\Theta_{\rm arch}(0)+2\sum_{k\ge0}\frac{t^{2}}{b_k(b_k^{2}+t^{2})}$，$b_k=2k+\frac12$，关于 $\lvert t\rvert$ 严格递增。
- `CLASSIC-EulerMaclaurin`（$m=4$，无穷和形式；余项 $\le\frac1{4!}\max_{[0,1]}\lvert B_4\rvert\int\lvert F^{(4)}\rvert$，$\max_{[0,1]}\lvert B_4\rvert=\frac1{30}$）。
- `A-ODD-GROUND-LB` `THM`（定理 I）：$E(a)=\int_0^{c_\psi}\Theta_{\rm arch}(c/a)\,d\bar m(c)-2(\sinh a-a)$，$d\bar m$ 是 $[0,c_\psi]$ 上与 $a$ 无关的概率测度，$\bar m$ 是 $m_\psi$ 的递增包络；且 $\epsilon_2^{(N)}\ge E$（$1<\lambda^{2}\le2$）。
- `A-ODD-CONCENTRATION-UB` `THM`（引理 I.1）：$m_\psi(c)\le\beta(c)=\frac c\pi-\frac{\mathrm{Si}(2c)}{2\pi}=\operatorname{tr}Q_c$。
- `A-TAU00-ELEMENTARY-UB` `THM`（定理 H）：$0<L\le\log2$ 时 $\tau_{00}\le U(L)=\log\frac4L+1+\frac{L^{2}}{144}+\frac\pi2-\frac{L}{4\cosh(L/2)}+\Theta_{\rm arch}(0)+\frac{32\sinh^{2}(L/4)}L$。
- 第二条另用：`A-TAU00-CLOSED-FORM` `THM`（$\epsilon_1^{(N)}\le\tau_{00}$）与 `A-ANALYTIC-WINDOW-INTERVAL-CA` `THM-CA`（端点值，`route-a/legacy/attempts/finite/analytic-window-interval--rigorous.out.txt`）。

### DEP

`A-E-MINUS-U-MONOTONE`：`A-LEVY-DIRICHLET`、`A-ODD-GROUND-LB`、`A-ODD-CONCENTRATION-UB`、`A-TAU00-ELEMENTARY-UB`；使用者 `A-STAR-II-SINGLE-POINT-CA`。`A-STAR-II-SINGLE-POINT-CA`：`A-E-MINUS-U-MONOTONE`、`A-ANALYTIC-WINDOW-INTERVAL-CA`、`A-TAU00-CLOSED-FORM`、`A-TAU00-ELEMENTARY-UB`、`A-ODD-GROUND-LB`；没有使用者。两条都不承重。

## 1. 为什么要这条归约

`A-ANALYTIC-WINDOW-INTERVAL-CA` 在 $(1,1.814906]$ 上证 $E>U$ 用了三块：$U$ 的严格凸性与唯一极小点、$U$ 递增段上的端点值、递减段上的 $22$ 段分割，外加 $L\le0.05$ 的引理 D。$E$ 关于 $a$ 递减是定理，但 $U$ 不单调（先减后增，极小点在 $L_*=0.5488$），所以 $E-U$ 的单调性不是白来的。把两边都加上 $\log a$：$E+\log a$ 与 $U+\log a$ 各自单调，差不变。$E+\log a$ 的递减归结为 $\tau(t)\ge1$；$\tau$ 在 $t\to\infty$ 时只比 $1$ 大 $\frac1{12t^{2}}$，在 $t<t_0$ 时小于 $1$（$\tau$ 在 $(0,\frac12)$ 上严格递增，见 §2 末；$t_0=0.2050873\ldots$ 是数值），所以大 $t$ 要带余项的展开，小 $t$ 要另想办法。

## 2. (i)：$\tau(t)\ge1$（$t\ge1$）

**引理 1.** $\tau(t)=4t^{2}\sum_{k\ge0}\dfrac{b_k}{(b_k^{2}+t^{2})^{2}}$。

*证.* 对 `A-LEVY-DIRICHLET` 的级数逐项求导：$\frac{d}{dt}\frac{t^{2}}{b(b^{2}+t^{2})}=\frac{2tb}{(b^{2}+t^{2})^{2}}$；导数级数在 $t$ 的紧集上被 $\sum_k2Tb_k^{-3}$ 控制，一致收敛，可逐项求导。乘以 $t$ 即得。$\square$

**引理 2（Euler–Maclaurin 下界）.** 对 $t\ge\frac{\sqrt3}2$，
$$\tau(t)\ \ge\ 1+Y(t),\qquad Y(t)=\frac{N(t^{2})}{15\,t^{4}(4t^{2}+1)^{5}},\qquad N(x)=1280x^{6}-13312x^{5}+36640x^{4}-9120x^{3}-1135x^{2}-140x-7 .$$

*证.* 记 $f(b)=\frac b{(b^{2}+t^{2})^{2}}$，$F(x)=f(2x+\frac12)$，于是 $\sum_{k\ge0}f(b_k)=F(0)+\sum_{j\ge1}F(j)$。对 $\sum_{j\ge1}F(j)$ 用 `CLASSIC-EulerMaclaurin`（$a=0$，$m=4$，$b\to\infty$；$F^{(j)}(x)\to0$，$F,F^{(4)}\in L^{1}$；$B_1=-\frac12$，$B_2=\frac16$，$B_3=0$，$B_4=-\frac1{30}$）：
$$\sum_{k\ge0}f(b_k)=\frac12\int_{1/2}^{\infty}f+\frac{f(\frac12)}2-\frac{f'(\frac12)}6+\frac{f'''(\frac12)}{90}+R,\qquad \lvert R\rvert\le\frac1{720}\int_0^\infty\lvert F^{(4)}\rvert=\frac1{90}\int_{1/2}^{\infty}\lvert f^{(4)}\rvert .$$
各项：$\frac12\int_{1/2}^\infty f=\frac1{1+4t^{2}}$；$f(\frac12)=\frac8{(1+4t^{2})^{2}}$；$f'(b)=\frac{t^{2}-3b^{2}}{(b^{2}+t^{2})^{3}}$，$f'(\frac12)=\frac{16(4t^{2}-3)}{(1+4t^{2})^{3}}$。尺度化 $f(b)=t^{-3}\varphi(b/t)$，$\varphi(u)=\frac u{(1+u^{2})^{2}}$，故 $f'''(b)=t^{-6}\varphi'''(b/t)$，
$$\varphi'''(u)=-\frac{12(5u^{4}-10u^{2}+1)}{(u^{2}+1)^{5}},\qquad \varphi^{(4)}(u)=\frac{120\,u(u^{2}-3)(3u^{2}-1)}{(u^{2}+1)^{6}} .$$
由 $\varphi^{(4)}$ 的符号，$\varphi'''$ 在 $[0,\frac1{\sqrt3}]$ 上增、$[\frac1{\sqrt3},\sqrt3]$ 上减、$[\sqrt3,\infty)$ 上增到 $0$；$\varphi'''(\frac1{\sqrt3})=\frac{81}{16}$，$\varphi'''(\sqrt3)=-\frac3{16}$。于是对 $u_0=\frac1{2t}\le\frac1{\sqrt3}$（即 $t\ge\frac{\sqrt3}2$），
$$\int_{1/2}^{\infty}\lvert f^{(4)}\rvert=t^{-6}\,\mathrm{TV}_{[u_0,\infty)}\varphi'''=t^{-6}\Bigl(\tfrac{81}{16}-\varphi'''(u_0)+\tfrac{81}{16}+\tfrac3{16}+\tfrac3{16}\Bigr)=t^{-6}\Bigl(\tfrac{21}2-\varphi'''(u_0)\Bigr),$$
$\varphi'''(u_0)=-\frac{768\,t^{6}(16t^{4}-40t^{2}+5)}{(1+4t^{2})^{5}}$。代入 $\tau=4t^{2}\sum f(b_k)$，把 $R$ 取最坏符号：
$$\tau(t)-1\ \ge\ \frac{4t^{2}}{1+4t^{2}}+\frac{16t^{2}}{(1+4t^{2})^{2}}-\frac{32t^{2}(4t^{2}-3)}{3(1+4t^{2})^{3}}-1+\frac{4}{90\,t^{4}}\Bigl(2\varphi'''(u_0)-\frac{21}2\Bigr)=Y(t);$$
通分即得 $N$（逐项展开；`route-a/legacy/attempts/finite/e-minus-u-monotone--check.py` 第 (1) 项在 $80$ 个有理点上精确核对这条有理函数恒等式）。$\square$

**引理 3.** $N(x)>0$ 对一切 $x\ge1$。

*证.* $N(x)=1280x^{4}\bigl[(x-5.2)^{2}+1.585\bigr]-(9120x^{3}+1135x^{2}+140x+7)$（$1280\cdot10.4=13312$，$1280\cdot28.625=36640$）。记 $g(x)=x[(x-5.2)^{2}+1.585]$，则 $N(x)/x^{3}=1280\,g(x)-(9120+1135x^{-1}+140x^{-2}+7x^{-3})$。$g'(x)=3x^{2}-20.8x+28.625$ 的根是 $x_{1,2}=\frac{20.8\mp\sqrt{89.14}}6$，$x_1\in(1.893,1.894)$，$x_2\in(5.040,5.041)$；$g$ 在 $[1,x_1]$ 上增、$[x_1,x_2]$ 上减、$[x_2,\infty)$ 上增。

- $1\le x\le3$：$g\ge\min\{g(1),g(3)\}=\min\{19.225,19.275\}=19.225$，减项 $\le10402$，故 $N/x^{3}\ge24608-10402>0$。
- $x\ge3$：$g\ge g(x_2)\ge5.040\,(1.585+0.159^{2})>8.1$，减项 $\le9120+\frac{1135}3+\frac{140}9+\frac7{27}<9515$，故 $N/x^{3}>10368-9515>0$。$\square$

（第 (2) 项另用有理数上的 Sturm 序列独立复核：$N$ 在 $(1,\infty)$ 内无实根，$N(1)=14206$。）

引理 2 与 3 给出 (i)。数值上 $\tau(t)-1$ 与 $Y(t)$：$t=1$ 为 $0.5412$ 对 $0.3031$；$t=2.26$（$Y$ 的最小处附近）为 $0.0361$ 对 $8.06\times10^{-5}$；$t=10$ 为 $8.363\times10^{-4}$ 对 $7.398\times10^{-4}$；$t\to\infty$ 时两者都是 $\frac1{12t^{2}}+O(t^{-4})$。另：每项 $\frac{t^{2}b_k}{(b_k^{2}+t^{2})^{2}}$ 的导数正比于 $b_k^{2}-t^{2}$，$b_0=\frac12$，故 $\tau$ 在 $(0,\frac12)$ 上严格递增；由引理 1，$0\le\tau(t)\le4t^{2}\sum_kb_k^{-3}\to0$（$t\to0$）。在 $(0,\frac12)$ 中 $\tau<1$ 当且仅当 $t<t_0$，$t_0=0.2050873\ldots$（数值，校核 (3)）。这只说明 §3 为什么要单独处理 $t<1$，证明不用它。

## 3. (ii)：$E+\log a$ 严格递减

$\Theta_{\rm arch}$ 光滑，$\tau$ 在 $[0,\infty)$ 上连续且 $\tau(t)\to1$（$t\to\infty$），故有界；$d\bar m$ 是与 $a$ 无关的概率测度，$a$ 在 $(0,c_\psi)$ 的紧子集上时被积函数的 $a$-导数 $-\tau(c/a)/a$ 一致有界，可在积分号下求导（控制收敛）：对 $t=c/a$，$\frac{d}{da}\bigl[\Theta_{\rm arch}(c/a)+\log a\bigr]=\frac1a\bigl(1-\tau(t)\bigr)$，故
$$\frac{d}{da}\bigl[E(a)+\log a\bigr]=\frac1a\int_{[0,c_\psi]}\bigl(1-\tau(c/a)\bigr)\,d\bar m(c)-2(\cosh a-1).$$
设 $0<a<c_\psi$，把积分拆成 $[0,a)$ 与 $[a,c_\psi]$：

- $[a,c_\psi]$ 上 $t\ge1$，由 (i) 被积函数 $\le0$；
- $[0,a)$ 上 $\tau\ge0$（$\Theta_{\rm arch}$ 增），被积函数 $\le1$，故该段 $\le\bar m(a)$。迹界：$\beta$ 递增（$\beta'(c)=\frac1\pi(1-\frac{\sin2c}{2c})\ge0$），$m_\psi\le\beta$，故递增包络 $\bar m\le\beta$；又 $\sin s\ge s-\frac{s^{3}}6$ 给 $\mathrm{Si}(x)\ge x-\frac{x^{3}}{18}$，所以 $\bar m(c)\le\beta(c)\le\frac{2c^{3}}{9\pi}$（即 `route-a/legacy/attempts/finite/analytic-window-interval.md` §1 (D) 所用的迹界）。

合起来，并用 $2(\cosh a-1)\ge a^{2}$：
$$\frac{d}{da}\bigl[E(a)+\log a\bigr]\ \le\ \frac1a\cdot\frac{2a^{3}}{9\pi}-a^{2}=-\Bigl(1-\frac2{9\pi}\Bigr)a^{2}<0.\qquad\square$$

小 $t$ 一段的亏量只有 $\frac{2}{9\pi}a^{2}\approx0.071a^{2}$，而 $-2(\sinh a-a)$ 的导数给出 $a^{2}$ 的余地，所以不需要 $\tau$ 在 $(0,1)$ 上的任何信息。

## 4. (iii)：$U+\log a$ 严格递增

以 $L=2a$ 代入定理 H 的 $U$（$\log\frac4L=\log2-\log a$，$\frac{L^{2}}{144}=\frac{a^{2}}{36}$，$\frac{L}{4\cosh(L/2)}=\frac a{2\cosh a}$，$\frac{32\sinh^{2}(L/4)}L=\frac{8(\cosh a-1)}a$）：
$$V(a):=U(2a)+\log a=\log2+1+\frac\pi2+\Theta_{\rm arch}(0)+\frac{a^{2}}{36}-\frac{a}{2\cosh a}+\frac{8(\cosh a-1)}a .$$
$$V'(a)=\frac a{18}-\frac1{2\cosh a}+\frac{a\sinh a}{2\cosh^{2}a}+\frac{8(a\sinh a-\cosh a+1)}{a^{2}}\ \ge\ 0-\frac12+0+4=\frac72>0,$$
末项用 $q(a)=a\sinh a-\cosh a+1-\frac{a^{2}}2\ge0$（$q(0)=0$，$q'(a)=a(\cosh a-1)\ge0$）。$\square$

## 5. 合起来；A1★(ii) 的单点证法

由 (ii)(iii)，$E-U=(E+\log a)-(U+\log a)$ 在 $0<a\le\frac12\log2$（即 $1<\lambda^{2}\le2$）上关于 $a$ 严格递减。于是 $(1,\lambda_1^{2}]$ 上 $E>U$ 只需 $E(\lambda_1)>U(L_1)$ 这一个点值。`route-a/legacy/attempts/finite/analytic-window-interval--rigorous.out.txt` 的细格（$h=2^{-14}$）给出（$E_{\rm low}\le E$ 为严格下界）：

| $\lambda_1^{2}$ | $E_{\rm low}-U$ 的严格下界 | 推出 (ii) 的区间 |
|---|---|---|
| $1.8149$ | $6.3452158\times10^{-6}$ | $1<\lambda^{2}\le1.8149$ |
| $1.814906$ | $9.8823912\times10^{-8}$ | $1<\lambda^{2}\le1.814906$ |

再由 $\epsilon_1^{(N)}\le\tau_{00}$（`A-TAU00-CLOSED-FORM`）、$\tau_{00}\le U$（定理 H）、$E\le\epsilon_2^{(N)}$（定理 I）即得 A1★(ii) 对一切 $N\ge1$（`A-STAR-II-SINGLE-POINT-CA`）。端点值引已有证书，不另建单点记录；第一证法所用的 $U$ 的凸性、$22$ 段分割与引理 D 在这里都不需要。

同一份输出在 $\lambda^{2}=1.5$ 处给 $E_{\rm low}-U\ge0.3528523$（certified；输出按就近舍入印作 $0.35285233$，精确下端点是 $0.35285232615\ldots$）：这是 `A-ENDPOINT-EQUIVALENCE` 所需锚点 $\epsilon_1^{(N)}<\epsilon_2^{(N)}$ 的单点出处，已写进该记录的 note。

## 6. 校核（不承重）：`route-a/legacy/attempts/finite/e-minus-u-monotone--check.py`

输出 `route-a/legacy/attempts/finite/e-minus-u-monotone--check.out.txt`：(1) 引理 2 的有理函数恒等式在 $80$ 个有理点上精确成立；(2) 引理 3 的数字与 Sturm 复核；(3) arb 求 $\tau(t)=-\frac t2\operatorname{Im}\psi'(\frac14+\frac{it}2)$（Hurwitz $\zeta(2,\cdot)$），在 $[1,60]$ 的 $5901$ 个格点上 $\tau-1-Y>0$，且 $\tau(t)=1$ 于 $t=0.2050873749$；(4) $V'(a)\ge3.500057$ 于 $a=0.001,\dots,0.347$。复跑：`python3 route-a/legacy/attempts/finite/e-minus-u-monotone--check.py`（约 $1$ 秒）。

## 7. 辖域与不做的事

- 结论是关于定理 I 的 $E$ 与定理 H 的 $U$ 这两个一元函数的；$E$ 作为 $\epsilon_2^{(N)}$ 的下界只在 $1<\lambda^{2}\le2$（无活跃原子）上成立，$U$ 只在 $0<L\le\log2$ 上定义。
- 不改变任何记录的状态：(ii) 于 $(1,1.814906]$ 已是 `THM-CA`；$(1.814906,2]$ 一段由 `A-EPS1-INTERVAL-CA` 给出，$E-U$ 在那里已经变负（数值交点 $1.814906122$），本文的单调性不能越过它。
