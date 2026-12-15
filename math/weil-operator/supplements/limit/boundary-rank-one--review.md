---
rev: 20
route: A
area: limit
records: [UNVER-BOUNDARY-RANK-ONE, UNVER-LOGHOPF-COEFFICIENT]
supersedes: []
outcome: ADMIN
summary: `route-a/legacy/attempts/limit/boundary-rank-one.md` 引理 1–3 与定理 B 的独立复核与逐条处置：引理成立，定理 B 第 6 步有一处可补的缺口，补写（配对形式的移线引理）与补注写在本文件，待增量复核后入索引；定理 C 的 $G_{\rm reg}=\ker\kappa$ 部分未复核
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：复 Mellin 参数的积分公式补证；定理 B 第六步的配对移线引理与两列截断高度；epsilon 参数、单位分解与加权 Gagliardo 半范数补写 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# Mellin 引理与定理 B 的独立复核与处置

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 20，其中的状态标注与此不同时以此为准）
>
> - `UNVER-BOUNDARY-RANK-ONE` `CLOSED`，由 `A-BOUNDARY-RANK-ONE-EXACT` 结清
> - `UNVER-LOGHOPF-COEFFICIENT` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §3.1 中 $x>1$ 情形的括注「$k\le-1$ 时 $(1+k)_+=0$」：积分区域 $1/x\le\lvert k\rvert<1$ 不含 $k\le-1$；两个积分各自可积的理由是 $k\to-1^{+}$ 时 $(1+k)^{s}$ 可积（$\operatorname{Re}s>-1$）。增量复核与处置见 `route-a/legacy/attempts/limit/boundary-rank-one--review-incremental.md`。
> - §3.3「再取 $c\in(-1,-\frac12)$ 且 $c\le\sigma'-1-\varepsilon$（区间非空：$\sigma'-1-\varepsilon>-1$）」：$\sigma'>\varepsilon+\frac12$ 推出 $\sigma'-1-\varepsilon>-\frac12$，所以条件 $c\le\sigma'-1-\varepsilon$ 对任意 $c\in(-1,-\frac12)$ 自动成立。
> - §3.4 中段（$\chi_2g_r$ 的 $H^{p}$ 保持）：$p=2$ 时 Gagliardo 刻画不适用，直接用 $H^{2}$ 的链式法则；$1<p<2$ 时 Gagliardo 双积分中有一点落在紧集外的点对，由尾部估计 $\int_{\lvert h\rvert\ge\delta}\lvert h\rvert^{-1-2(p-1)}dh<\infty$ 控制。
> - §3.5 的常数 $\frac{C_\varepsilon}{2\pi}$：对应非酉约定 $\hat W(\tau)=\int W(v)e^{-i\tau v}dv$；正文 §1 用酉约定，换约定只改常数。

## 0. 说明

复核对象是 `route-a/legacy/attempts/limit/boundary-rank-one.md` 的引理 1–3 与定理 B，兼判定理 C、推论 C1 与原函数路线的关系。复核只读、在语料副本上进行。§1 照录报告（标题降一级），§2 是逐条处置，§3 是处置所需的补写。

处置的结果：
- 引理 1–3 与定理 B 的记录（拟定 `A-LOGLAP-MELLIN-HALFLINE`、`A-BOUNDARY-GERM`）**不在 rev 20 写入**：BRO-M-01 的补法改动了定理 B 第 6 步的论证，按协议须先经增量复核；引理一侧的补写（BRO-M-02）与它一并送审。
- 定理 C 的 $(\star\star)$ 部分与推论 C1 已被 `A-BOUNDARY-RANK-ONE-EXACT` 与 `A-MULTIPLICITY-TRANSFER-INF-PRIM` 覆盖，不另立记录；$G^{\pm}_{\rm reg}=\ker\kappa$ 部分未复核，不入索引。
- 正文中须改的句子登记在 `records/audit_thirty/corrections.jsonl`，由横幅显示。

## 1. 复核报告（照录）

### 结论

结论：
- 引理 1–3 可以标 `THM`，但引理 1 先删去 $x_-^{s}$ 部分。
- 定理 B 在第 6 步有一处可补的缺口，补上几行后可以标 `THM`。

全程只读。

### 总判定表

| 复核对象 | 判定 | 能否标 THM |
|---|---|---|
| 引理 1 的 $\Lambda x_+^{s}$ 部分 | 成立但须补注（BRO-M-02、M-08） | 能 |
| 引理 1 的 $\Lambda x_-^{s}=n(s)x^{s}$ 部分，及 ⚠️ 行中用反射公式的两式 | 计算无误，但用了未入单的外部公式（BRO-M-03） | 原样不能；从记录中删去（建议），或入单后能 |
| 引理 2 | 成立 | 能 |
| 引理 3 | 成立但须补注（BRO-M-07、M-08） | 能 |
| 定理 B 第 1–4 步 | 成立 | — |
| 定理 B 第 5 步 | 成立但须补注（BRO-M-05） | — |
| 定理 B 第 6 步：对 $\tilde u$ 用移线引理 | 成立 | — |
| 定理 B 第 6 步：对 $s\tilde u$ 用移线引理 | 有缺口，可补（BRO-M-01） | — |
| 移线引理 | 成立（BRO-M-08 小注） | — |
| 二进引理 | 成立但须补注（BRO-M-06） | — |
| 定理 B 第 7 步 (iii) | 成立 | — |
| 定理 B 整体 | 有缺口，几行可补 | 补 M-01、M-04、M-05、M-07 后能 |
| 定理 C | $(\star\star)$ 部分是 primitive-commutator.md 定理 6 的特例；「$G_{\rm reg}=\ker\kappa$」不是特例，本次未复核（BRO-M-11） | $(\star\star)$ 部分不必单列；$\ker\kappa$ 部分须另行复核 |
| 推论 C1 | 是定理 3（`A-MULTIPLICITY-TRANSFER-INF-PRIM`，`THM`）的特例 | 冗余，不必另立记录 |

### 必查项逐条核对（无问题的只列结论）

1. **引理 1.**
   - $I(s)$ 与差为 0：$t=1/(1+y)$ 换元后两段积分都正确。由 $\frac1{t(1-t)}=\frac1t+\frac1{1-t}$ 与 $\frac{t^{-s-1}-t^{-s}}{1-t}=t^{-s-1}$，差为 $\log2-\log2=0$。
   - $x>1$（自行展开）：令 $h=xk$，得 $2\Lambda x_+^{s}(x)=x^{s}\bigl[I(s)-\int_{1/x\le|k|<1}\frac{1-(1+k)_+^{s}}{|k|}-\int_{1/x\le|k|<1}\frac{(1+k)_+^{s}}{|k|}\bigr]=x^{s}(I(s)-2\log x)$。拆开的两个积分各自可积，因为 $k\le-1$ 时 $(1+k)_+=0$。结论成立。
   - (1.1) 对 $x_+^{s}$ 绝对收敛：$h=0$ 附近被积式为 $O(|h|)$；$h=-x$ 附近需 $\operatorname{Re}s>-1$；远端需 $\operatorname{Re}s<0$。
   - 从实 $s$ 推到复 $s$：可行（BRO-M-08）。
   - 数值：mpmath 在 $x=0.4$、$2.5$，$s=-0.3$、$-0.3+0.7i$、$-0.8-1.2i$ 上核对两式，残差在 $10^{-6}$ 至 $10^{-9}$，属求积误差。
2. **引理 2.**
   - Fubini 的支配函数正确，因子 $|r|$ 被 $\tilde\varphi$ 的速降吸收。
   - 分部积分的边界项为零。
   - 符号 $-\log x\,x^{r}=-\partial_r x^{r}$ 正确。
3. **引理 3.**
   - 约定 $\int F\varphi=\frac1{2\pi i}\int_{c}\tilde F\breve\varphi\,ds$ 与文中一致。
   - 「稠密」：$\{\breve\varphi(c+i\cdot)\}=\widehat{C_c^\infty}$ 在 $\mathcal S$ 中稠密，而 $\tilde G-m\tilde u-\tilde u'$ 在线上至多对数增长。
   - 引理的假设在定理 B 中成立：$0$ 附近 $G\in L^{2}$；无穷远 $G=O(1/x)$；中段由 (B2) 局部可积。
4. **定理 B 第 2–4 步.**
   - $W'/W=\theta'-m$ 正确，数值误差约 $10^{-21}$。
   - $E$ 无零点、无极点；带去掉 $[0,1)$ 后单连通。
   - $\Psi$ 的展开中没有对数项。
   - $V=E(B_1+(-s)B_2)$ 在整个圆盘内解析，割线论证多余但无误。
   - $\kappa$ 是线性的：不同 $\eta$ 之差在 $0$ 附近为零，可并入 $g_r$。
5. **第 5 步.**
   - 对 $-1<\sigma<1$、$|\tau|\ge2$，辐角至多 $\pi-\arctan2<\tfrac{3\pi}4$，所以下界在整个带上一致。数值网格上 $\min(\operatorname{Re}m-\log|\tau|)\approx-0.011$。
   - (3.2) 正确。
   - $g_r$ 的加权界见 BRO-M-05。
6. **第 6 步.**
   - $q\le\min(p,\sigma'-c)$ 正是 Minkowski 不等式两项各自需要的条件。
   - 移线引理成立，用于 $\tilde u$ 成立；用于 $s\tilde u$ 时不满足引理的假设（BRO-M-01）。
7. **二进引理.**
   - 近区、远区估计成立；对称部分由「$y\in[x/2,2x]\iff x\in[y/2,2y]$」处理。
   - 「Fourier 侧 $H^{\varepsilon}$ 推出 Gagliardo 半范数有限」可由 Tonelli 与 Plancherel 一行写出，两个方向都成立。
8. **$\varepsilon$.** 应写成 $0<\varepsilon<\min(p-1,\tfrac12)$，区间内每个 $\varepsilon$ 都可用。
9. **第 7 步 (iii).** 成立。
10. **定标.** $\int_0^\infty\frac{w^{s}}{1+w}dw$ 要么入单，要么从记录中删去；它不进定理 B 的证明。

### 意见清单

**BRO-M-01（须修）· 定理 B 第 6 步：对 $s\tilde u$ 使用移线引理**

问题：移线引理有两条假设，对 $F=s\tilde u$ 都没有核对，一般也不能先验成立：
- 在起始线上，$F$ 是 $L^{2}(x^{-2c-1}dx)$ 中某个函数的 Mellin 变换；
- $F$ 在各竖线上的 $L^{2}$ 范数一致有界。

已知的只有 $\tilde u(c+i\cdot)\in L^{2}$；$xu'$ 先验只是一个分布。

修法：对 $\varphi\in C_c^\infty((0,\infty))$，有 $(x\varphi)'^{\,\breve{}}=-s\breve\varphi$，于是
$$\langle xu',\varphi\rangle=-\int u(x\varphi)'=\frac1{2\pi i}\int_{c}\tilde u\,s\breve\varphi\,ds.$$
把 $\tilde u\cdot(s\breve\varphi)$ 移线到 $\sigma'$：$s\breve\varphi$ 一致速降，$\tilde u$ 在各线上的 $L^{2}$ 范数一致有界（已证），所以移线成立。由 $q\ge1$，$s\tilde u(\sigma'+i\cdot)\in L^{2}$，它是某个 $w\in L^{2}(x^{-2\sigma'-1}dx)$ 的 Mellin 变换，于是 $xu'=w$。

建议把移线引理改写成配对形式：对 $\tilde u\cdot\breve\chi$ 陈述，$\breve\chi=s^{k}\breve\varphi$。

**BRO-M-02（须修）· 引理 1：「`CLASSIC-DigammaSeriesBinet` (a) 的积分形式」**

清单条目 (a) 只写了级数。修法：在证明中补两行——展开 $\frac1{1-t}=\sum t^{k}$，部分和 $\frac{(1-t^{K})(1-t^{s})}{1-t}$ 被可积的 $\frac{|1-t^{s}|}{1-t}$ 支配，逐项积分即得 (a) 的级数。对复的 $s$（$\operatorname{Re}s>-1$）同样成立；$\psi(-s)$ 同理。

**BRO-M-03（须修，定标）· 引理 1 第二式与 ⚠️ 行**

问题：
- $\Lambda x_-^{s}=n(s)x^{s}$ 用了 Beta 积分与 Euler 反射公式；
- ⚠️ 行中 $m=\psi(1+s)+\tfrac\pi2\cot\pi s$ 用了 $\psi$ 的反射公式；
- 这些都不在 §C.1。

它们不进定理 B 的证明：
- $m(-1-s)=m(s)$ 由定义直接得到；
- $m\sim\frac1{2s}$ 只需 $\psi(-s)=\psi(1-s)+\frac1s$；
- $n$ 只出现在 §6 的计划里。

修法（建议）：记录中删去这几式，正文可保留并标为「不入记录」。若要保留在记录中，须新建 CLASSIC 条目。

**BRO-M-04（须修）· 定理 B (ii) 中 $\varepsilon$ 的陈述**

改为「对任意 $0<\varepsilon<\min(p-1,\tfrac12)$」，并在第 6 步写出参数选取：
- $\sigma'\in(\varepsilon+\tfrac12,1)$；
- $c\in(-1,-\tfrac12)$，且 $c\le\sigma'-1-\varepsilon$。

此时 $1+\varepsilon\le\min(p,\sigma'-c)$，且 $\varepsilon<\beta_D$。另外，二进引理中的 $\min(\beta_D,\tfrac12)$ 多余，因为 $\beta_D<\tfrac12$ 恒成立。

**BRO-M-05（须修）· 第 5 步：$g_r$ 的加权 $L^{2}$ 一致界**

- 符号：在 $\tilde f(s)=\int fx^{-s-1}$ 的约定下，$(xf')^\sim=s\tilde f$；文中写成「乘以 $-s$」，有误。
- 分片论证要写出：单位分解 $\chi_1+\chi_2+\chi_3=1$。
  - 两端用二阶即可：$(0,x_0)$ 由 $|g_r|\le Cx$ 与 $g_r\in H^{2}$ 给出；$(x_1,\infty)$ 由 (B3) 给出。
  - 中段是分数阶 $p$，要说明光滑截断与 $x\mapsto\log x$ 在紧集上保持 $H^{p}$；用「$f\in H^{1}$ 且 $f'\in H^{p-1}$」加 Gagliardo 刻画即可。

**BRO-M-06（须修，轻）· 二进引理：$H^{\varepsilon}$ 与 Gagliardo 半范数的等价**

两个方向都要用，可一行写出：
$$\iint\frac{|W(v)-W(v')|^{2}}{|v-v'|^{1+2\varepsilon}}=\int\frac{\lVert W(\cdot+h)-W\rVert_2^{2}}{|h|^{1+2\varepsilon}}dh=C_\varepsilon\int|\tau|^{2\varepsilon}|\hat W|^{2}d\tau,$$
其中 $C_\varepsilon=\int\frac{|e^{ik}-1|^{2}}{|k|^{1+2\varepsilon}}dk<\infty$（$0<\varepsilon<1$）。这是背景，不必入单。

另：近区里 $x$ 可以到 $2$，所以「$x^{2\beta_D-2\varepsilon}\le1$」应改为「$\le2^{2\beta_D}$」。

**BRO-M-07（须修）· 陈述与一览表不一致**

- 表中写「$V$ 解析到 $\operatorname{Re}s<\beta$」，$\beta$ 没有定义；以正文为准，改为「整个带」。
- 表中引理 2、3 一行漏写了引理 3 关于 $G$ 的假设。
- 引理 3 的「$\int|G|x^{-\sigma-1}<\infty$（$-1<\sigma<-\tfrac12$）」应写作「对每个 $\sigma\in(-1,-\tfrac12)$」。

**BRO-M-08（可选）· 几处小补注**

- 引理 1 的计算对复的 $s$ 逐字成立，不必另作解析延拓。
- 引理 3 只对实 $\varphi$ 推出；结论对 $\varphi$ 是 $\mathbb C$-线性的，可延拓到复 $\varphi$。
- 移线引理需要两列：$T_n\to+\infty$ 与 $T_n'\to-\infty$；可积性由 $\iint|F(t+iT)|^{2}dT\,dt\le(\sigma'-c)\sup\lVert F\rVert^{2}$ 给出。

**BRO-M-09（可选）· 第 2 步：$\Gamma$ 无零点**

由 `CLASSIC-DigammaSeriesBinet` (a) 可直接推出：$\psi=\Gamma'/\Gamma$ 在 $\mathbb C\setminus\{0,-1,\dots\}$ 上解析，故 $\Gamma$ 在那里无零点。建议在 `hyp` 中写明。

**BRO-M-10（须修，记录的依赖）· (1.1) 的来源与 `dep`**

- (1.1) 是 Chen–Weth 定理 1.1 的点态表示。它写在 `A-LOGLAP-IDENTIFICATION` 的 `hyp` 里（已直读），不在其 `concl` 里。新记录的 `hyp` 应照这个先例，明写「CW 定理 1.1 式 (1.4)(1.5) 直读，$c_1=1$、$\rho_1=-2\gamma$ 的特化」，`dep` 列 `A-LOGLAP-IDENTIFICATION`。
- 引理 1–3 与定理 B 不用 `A-LEVY-DIRICHLET`、`A-INTERIOR-FORM-CORE`，这两条不应列进这几条记录的 `dep`。
- 这几条是作为工具的一般命题，状态应为 `THM`。

**BRO-M-11（须修）· 定理 C、推论 C1 与 primitive-commutator.md 的关系，以及 §0**

- 推论 C1 是定理 3 的特例，不必另立记录。
- 定理 C 的「余维 $\le1$」是定理 6 的特例；但定理 6 本身也在等待复核。
- 定理 C 的「$G^{\pm}_{\rm reg}=\ker\kappa$」不是定理 6 的特例。它依赖引理 4 与 (B1)–(B3) 的核对，本次未复核；要入索引须另行复核。
- §0 的「缺口收窄的拟定方式」与 primitive-commutator.md「不再执行」的说明矛盾，应删去或改写。

## 2. 逐条处置

「更正」指 `records/audit_thirty/corrections.jsonl` 中属于 `route-a/legacy/attempts/limit/boundary-rank-one.md` 的条目；「草稿」指待增量复核后写入的两条记录。

| 意见 | 级别 | 处置 | 去处 |
|---|---|---|---|
| BRO-M-01 | 须修 | 采纳。移线引理改写成配对形式，第 6 步按配对推出 $xu'$ 是加权 $L^{2}$ 函数；改动了论证，送增量复核 | §3.2；更正（第 6 步） |
| BRO-M-02 | 须修 | 采纳。由 `CLASSIC-DigammaSeriesBinet` (a) 的级数逐项积分得积分形式，支配函数写出 | §3.1；草稿 `hyp` |
| BRO-M-03 | 须修 | 采纳（建议的写法）。$\Lambda x_-^{s}$ 的公式与 ⚠️ 行中用反射公式的两式不入记录；定理 B 只用 $m(-1-s)=m(s)$ 与 $\psi(z+1)=\psi(z)+\frac1z$（由 (a) 的级数直接得到） | 草稿；更正（§0 表、§2.1） |
| BRO-M-04 | 须修 | 采纳。$\varepsilon$ 取 $(0,\min(p-1,\frac12))$ 中任意值，参数选取写出 | §3.3；草稿 `concl`；更正（定理 B (ii)） |
| BRO-M-05 | 须修 | 采纳。符号改为 $(xf')^{\sim}=s\tilde f$；单位分解的三段写出 | §3.4；更正（第 5 步） |
| BRO-M-06 | 须修 | 采纳。等价式由 Tonelli 与 Plancherel 一行写出（背景，不入单）；近区因子改为 $2^{2\beta_D}$ | §3.5；更正（二进引理） |
| BRO-M-07 | 须修 | 采纳。§0 表的 $\beta$ 改为「整个带」，引理 2、3 一行补写 $G$ 的假设，引理 3 的条件读作「对每个 $\sigma\in(-1,-\frac12)$」 | 更正（§0 表、§2.2） |
| BRO-M-08 | 可选 | 采纳 | §3.1、§3.2、§3.6 |
| BRO-M-09 | 可选 | 采纳。$\Gamma$ 在 $\mathbb C\setminus\{0,-1,\dots\}$ 上无零点由 (a) 推出（$\psi=\Gamma'/\Gamma$ 在那里解析），写进草稿 `hyp` | 草稿 |
| BRO-M-10 | 须修 | 采纳。草稿 `hyp` 照 `A-LOGLAP-IDENTIFICATION` 的先例写「CW 定理 1.1 式 (1.4)(1.5) 直读，$c_1=1$、$\rho_1=-2\gamma$ 的特化」，引台账行；`dep` 只列 `A-LOGLAP-IDENTIFICATION`；状态 `THM` | 草稿 |
| BRO-M-11 | 须修 | 采纳。推论 C1 不另立；定理 C 的 $\ker\kappa$ 部分不入索引；§0「缺口收窄的拟定方式」与 §5 的收窄句不执行 | 更正（§0、§5、§6 标题） |

## 3. 补写（待增量复核）

### 3.1 引理 1：积分形式与复的 $s$（BRO-M-02、BRO-M-08）

由 `CLASSIC-DigammaSeriesBinet` (a)，$\psi(1+s)+\gamma=\sum_{k\ge0}\bigl(\frac1{k+1}-\frac1{k+1+s}\bigr)$。对 $\operatorname{Re}s>-1$、$k\ge0$，$\int_0^1t^{k}(1-t^{s})dt=\frac1{k+1}-\frac1{k+1+s}$。部分和 $\sum_{k<K}t^{k}(1-t^{s})=\frac{(1-t^{K})(1-t^{s})}{1-t}$ 被 $\frac{\lvert1-t^{s}\rvert}{1-t}$ 支配；它在 $(0,1)$ 上可积：$t\to0$ 时 $\lvert1-t^{s}\rvert\le1+t^{\operatorname{Re}s}$，$t\to1$ 时 $\lvert1-t^{s}\rvert\le C(1-t)$。控制收敛给
$$\psi(1+s)+\gamma=\int_0^1\frac{1-t^{s}}{1-t}dt\qquad(\operatorname{Re}s>-1),$$
以 $-1-s$ 代 $s$ 得 $\psi(-s)+\gamma=\int_0^1\frac{1-t^{-s-1}}{1-t}dt$（$\operatorname{Re}s<0$）。引理 1 证明中的换元与拆分对 $-1<\operatorname{Re}s<0$ 的复 $s$ 逐字成立（各积分绝对收敛），不必另作解析延拓。$x>1$ 的情形：令 $h=xk$，$2\Lambda x_+^{s}(x)=x^{s}\bigl[I(s)-\int_{1/x\le\lvert k\rvert<1}\frac{1-(1+k)_+^{s}}{\lvert k\rvert}dk-\int_{1/x\le\lvert k\rvert<1}\frac{(1+k)_+^{s}}{\lvert k\rvert}dk\bigr]=x^{s}(I(s)-2\log x)$，两个积分各自可积（$k\le-1$ 时 $(1+k)_+=0$）。

### 3.2 定理 B 第 6 步：配对形式的移线引理（BRO-M-01）

**移线引理（配对形式）.** 设 $F$ 在 $\{c<\operatorname{Re}s<\sigma'\}$ 上解析、在闭带上连续，$M:=\sup_{c\le\sigma\le\sigma'}\lVert F(\sigma+i\cdot)\rVert_{L^{2}}<\infty$；设 $\breve\chi$ 在闭带上解析、连续，且在带上一致速降（例如 $\breve\chi=s^{k}\breve\varphi$，$\varphi\in C_c^\infty((0,\infty))$，$k\ge0$）。则 $\int_{\operatorname{Re}s=\sigma}F\breve\chi\,ds$ 与 $\sigma\in[c,\sigma']$ 无关。

*证明.* 线积分绝对收敛（Cauchy–Schwarz）。对矩形 $[c,\sigma]\times[T',T]$ 用 Cauchy 定理。令 $g(T):=\int_c^{\sigma'}\lvert F(t+iT)\rvert^{2}dt$；$\int_{\mathbb R}g\,dT\le(\sigma'-c)M^{2}$，故存在 $T_n\to+\infty$、$T'_n\to-\infty$ 使 $g(T_n),g(T'_n)\to0$。水平边上的积分不超过 $(\sigma'-c)^{1/2}g(T)^{1/2}\sup_t\lvert\breve\chi(t+iT)\rvert\to0$。$\square$

**应用.** 由第 6 步前半，$F=\tilde u$ 满足 $M<\infty$（(3.2) 与 Minkowski）。$u\in L^{2}$、$\operatorname{supp}u\subset[0,1]$、$c<-\frac12$，故 $x^{-c-1/2}u\in L^{2}$，在线 $c$ 上 Mellin–Parseval 成立：对 $\varphi\in C_c^\infty((0,\infty))$，$\int u\varphi\,dx=\frac1{2\pi i}\int_c\tilde u\breve\varphi\,ds$，其中 $\breve\varphi(s)=\int_0^\infty x^{s}\varphi\,dx$。又 $\bigl((x\varphi)'\bigr)^{\breve{}}=-s\breve\varphi$，故分布 $xu'$ 满足
$$\langle xu',\varphi\rangle:=-\int u\,(x\varphi)'dx=\frac1{2\pi i}\int_{\operatorname{Re}s=c}\tilde u\,s\breve\varphi\,ds .$$
用移线引理（$\breve\chi=\breve\varphi$ 与 $\breve\chi=s\breve\varphi$）把两式移到线 $\sigma'$。在线 $\sigma'$ 上 $\langle\tau\rangle^{q}\tilde u\in L^{2}$ 且 $q\ge1$，故 $\tilde u(\sigma'+i\cdot)$ 与 $s\tilde u(\sigma'+i\cdot)$ 都平方可积；由线 $\sigma'$ 上的 Plancherel，它们分别是某个 $v$、$w$（$x^{-\sigma'-1/2}v,\ x^{-\sigma'-1/2}w\in L^{2}$）的 Mellin 变换，且 $\int v\varphi=\frac1{2\pi i}\int_{\sigma'}\tilde u\breve\varphi$，$\int w\varphi=\frac1{2\pi i}\int_{\sigma'}s\tilde u\breve\varphi$。于是在 $(0,\infty)$ 上作为分布 $u=v$、$xu'=w$，即
$$\int_0^\infty\lvert u\rvert^{2}x^{-2\sigma'-1}dx<\infty,\qquad\int_0^\infty\lvert u'\rvert^{2}x^{1-2\sigma'}dx<\infty .$$
$1-2\sigma'<0$，在 $(0,X)$ 上 $x^{1-2\sigma'}\ge X^{1-2\sigma'}$，故 $u'\in L^{2}(0,X)$，$u\vert_{(0,X)}\in H^{1}$，$u(0^{+})$ 存在；它若不为零，则 $\int_0\lvert u\rvert^{2}x^{-2\sigma'-1}dx=\infty$（$-2\sigma'-1<-1$），矛盾，故 $u(0^{+})=0$。$w=xu'$ 的 Mellin 变换在线 $\sigma'$ 上是 $s\tilde u$，即 $u'$ 在线 $\sigma'-1$ 上的 Mellin 变换是 $s\tilde u(\sigma'+i\cdot)$，与正文 $H^{\varepsilon}$ 一段所用的一致。

### 3.3 $\varepsilon$ 的条件与参数选取（BRO-M-04）

定理 B (ii) 改为：对任意 $0<\varepsilon<\min(p-1,\frac12)$，$u'$ 的零延拓属于 $H^{\varepsilon}(\mathbb R)$。取 $\sigma'\in(\varepsilon+\frac12,1)$，再取 $c\in(-1,-\frac12)$ 且 $c\le\sigma'-1-\varepsilon$（区间非空：$\sigma'-1-\varepsilon>-1$）。则 $1+\varepsilon\le p$、$1+\varepsilon\le\sigma'-c$，即 $q=1+\varepsilon$ 可取；$\beta_D=\sigma'-\frac12\in(\varepsilon,\frac12)$。二进引理中的 $\min(\beta_D,\frac12)$ 多余，因 $\beta_D<\frac12$ 恒成立。

### 3.4 第 5 步：符号与分片（BRO-M-05）

约定 $\tilde f(s)=\int_0^\infty fx^{-s-1}dx$ 下，$(xf')^{\sim}=s\tilde f$（分部积分，边界项为零）。取光滑单位分解 $\chi_1+\chi_2+\chi_3=1$ 于 $(0,\infty)$：$\operatorname{supp}\chi_1\subset[0,x_0)$，$\operatorname{supp}\chi_3\subset(x_1,\infty)$，$\chi_2$ 支在 $(0,\infty)$ 的紧集上；$(x\partial_x)^{j}\chi_i$ 都有界。对 $c\le\sigma\le\sigma'<1$、$k\le2$，由 Mellin–Plancherel $\int\lvert s\rvert^{2k}\lvert\tilde f(\sigma+i\tau)\rvert^{2}d\tau=2\pi\int\lvert(x\partial_x)^{k}f\rvert^{2}x^{-2\sigma-1}dx$：
- $\chi_1g_r$：$H^{2}((0,x_0))\subset C^{1}$，故 $\lvert(x\partial_x)^{k}(\chi_1g_r)\rvert\le Cx$（$k\le1$），$\lvert(x\partial_x)^{2}(\chi_1g_r)\rvert\le C(x+x^{2}\lvert g_r''\rvert)$；$\int_0^{x_0}(x^{2}+x^{4}\lvert g_r''\rvert^{2})x^{-2\sigma-1}dx<\infty$（$\sigma<1$）。
- $\chi_2g_r$：由 (B2) 属于 $H^{p}$、紧支。换元 $v=-\log x$ 与乘以 $e^{\sigma v}$ 在紧集上保持 $H^{p}$（$1<p\le2$：$f\in H^{1}$ 且 $f'\in H^{p-1}$，后者用 Gagliardo 刻画，换元的 Jacobi 因子与距离比在紧集上上下有界），对 $\sigma\in[c,\sigma']$ 一致；线 $\sigma$ 上的 Mellin 变换是这个函数的 Fourier 变换。
- $\chi_3g_r$：由 (B3)，$\lvert(x\partial_x)^{k}(\chi_3g_r)\rvert\le C_kx^{-1}$（$k\le2$），$\int_{x_1}^\infty x^{-2}x^{-2\sigma-1}dx<\infty$（$\sigma>-1$）。

合起来 $\sup_{c\le\sigma\le\sigma'}\int\langle\tau\rangle^{2p}\lvert\tilde g_r(\sigma+i\tau)\rvert^{2}d\tau<\infty$。

### 3.5 二进引理：$H^{\varepsilon}$ 与 Gagliardo 半范数（BRO-M-06）

对 $W\in L^{2}(\mathbb R)$、$0<\varepsilon<1$，由 Tonelli 与 Plancherel，
$$\iint\frac{\lvert W(v)-W(v')\rvert^{2}}{\lvert v-v'\rvert^{1+2\varepsilon}}dv\,dv'=\int\frac{\lVert W(\cdot+h)-W\rVert_2^{2}}{\lvert h\rvert^{1+2\varepsilon}}dh=\frac{C_\varepsilon}{2\pi}\int\lvert\tau\rvert^{2\varepsilon}\lvert\hat W(\tau)\rvert^{2}d\tau,\qquad C_\varepsilon=\int\frac{\lvert e^{ik}-1\rvert^{2}}{\lvert k\rvert^{1+2\varepsilon}}dk<\infty,$$
两个方向都由此得到（背景，不入单）。近区中 $x$ 可到 $2$，因子的界是 $x^{2\beta_D-2\varepsilon}\le2^{2\beta_D}$。

### 3.6 其余小补注（BRO-M-08）

- 引理 3 只对实 $\varphi$ 写出；两端对 $\varphi$ 是 $\mathbb C$-线性的，故对复 $\varphi$ 成立。
- 移线引理的水平边要两列：$T_n\to+\infty$ 与 $T'_n\to-\infty$（§3.2 已写入）。

## 4. 增量复核的范围

§3 的全部补写；拟定记录 `A-LOGLAP-MELLIN-HALFLINE`、`A-BOUNDARY-GERM` 的文字（`hyp`、`concl`、`dep`）；更正登记中属于 `route-a/legacy/attempts/limit/boundary-rank-one.md` 的条目。
