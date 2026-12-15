---
rev: 28
route: A
area: zeros
records: [A-EXPLICIT-FORMULA-PROOF, UNVER-WEIL-EXPLICIT-FORMULA, A-EXPLICIT-FORMULA-REP, A-MOMENT-ZERO-SUMS, A-BETA-ZERO-SUM, A-ENDPOINT-ZERO-SUM, CCM24-PN, A-NX-IMPLIES-RH, A-MOMENT-ZERO-SUMS-GENERAL]
supersedes: []
outcome: ADVANCE
summary: 显式公式在语料内的完整围道证明（衰减类 (D)，不要求紧支撑；`A-EXPLICIT-FORMULA-PROOF`），结清 `UNVER-WEIL-EXPLICIT-FORMULA`，依赖只有 `CLASSIC-*`；`A-EXPLICIT-FORMULA-REP`、`A-MOMENT-ZERO-SUMS`、`A-BETA-ZERO-SUM` 随之升级。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：不要求紧支/偶/实值的衰减类(D′)完整围道证明；D_L/D_E辖域转换、避零高度、对数导数部分分式、水平边控制和全部绝对收敛。新稿不包含该EF证明，也没有以公开一手文献完整替代其所有辖域。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 显式公式的语料内证明：衰减类 (D)，不要求紧支撑

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 28，其中的状态标注与此不同时以此为准）
>
> - `A-EXPLICIT-FORMULA-PROOF` `THM`
> - `UNVER-WEIL-EXPLICIT-FORMULA` `CLOSED`，由 `A-EXPLICIT-FORMULA-PROOF` 结清
> - `A-EXPLICIT-FORMULA-REP` `THM`
> - `A-MOMENT-ZERO-SUMS` `THM`
> - `A-BETA-ZERO-SUM` `THM`
> - `A-ENDPOINT-ZERO-SUM` `THM-COND`；前提 `UNVER-LANDAU-FORMULA` `OPEN`
> - `CCM24-PN` `THM-COND`；前提 `UNVER-WEIL-POSITIVITY-CRITERION` `OPEN`
> - `A-NX-IMPLIES-RH` `CONJ`
> - `A-MOMENT-ZERO-SUMS-GENERAL` `CONJ`

## 头部

### CLAIM

**定理 EF**（§1）：设 $g$ 连续，存在 $\delta\in(0,1]$，使 $G(s)=\int g(x)e^{(s-\frac12)x}dx$ 在闭带 $-\delta\le\sigma\le1+\delta$ 上绝对收敛，且 $\lvert G(\sigma+it)\rvert\le C_D(1+\lvert t\rvert)^{-1-\delta}$（条件 (D′)；不要求紧支撑、偶或实值）。则零点和、素数和与阿基米德积分都绝对收敛，并且
$$\sum_\rho m_\rho G(\rho)=G(1)+G(0)-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}\bigl[g(\log n)+g(-\log n)\bigr]+\frac1{2\pi}\int_{\mathbb R}\hat g(t)\,\Theta(t)\,dt ,$$
其中 $\rho$ 跑遍互不相同的非平凡零点，$m_\rho$ 是重数（§0）。缺口 `UNVER-WEIL-EXPLICIT-FORMULA` 的衰减类 (D) 的两种 Lebesgue 读法都落在 (D′) 中（引理 0），所以本定理结清该缺口。记录：`A-EXPLICIT-FORMULA-PROOF`。

### HYP

- `CLASSIC-XiEntireFunctional`、`CLASSIC-ZetaEulerLogDerivative`（与本文件同批入单，见 `sources/audit_thirty/README.md` §C.1）；
- `CLASSIC-HadamardOrderOne`、`CLASSIC-ZetaInfiniteZeros`、`CLASSIC-DigammaSeriesBinet`；
- 背景（`WRITE-RULES.md` §11 的界线内）：留数定理与 Cauchy 定理、Morera 与 Weierstrass 定理、唯一性定理、整函数零点孤立、$\Gamma$ 在 $\mathbb C$ 上亚纯、抽屉原理、Fubini–Tonelli、控制收敛、$L^1$ 函数的 Fourier 反演。

不依赖任何 `OPEN`、`THM-COND`、`CONJ` 记录，也不假设零点的位置。逐项的调用点见 §4。

### DEP

`UNVER-WEIL-EXPLICIT-FORMULA`（本文结清的缺口）；`route-a/legacy/attempts/zeros/explicit-formula-interface.md` §2.2（围道论证的骨架，本文写全）。使用者：`A-EXPLICIT-FORMULA-REP`，以及经它的 `A-MOMENT-ZERO-SUMS`、`A-BETA-ZERO-SUM`、`A-ENDPOINT-ZERO-SUM`；`CCM24-PN`；`A-NX-IMPLIES-RH`。

---

## 0 记号与约定

- **复变量**：$s=\sigma+it$。
- **完备 zeta 函数**：在 $\operatorname{Re}s>1$ 上定义
  $$\xi(s):=\tfrac12s(s-1)\pi^{-s/2}\Gamma(\tfrac s2)\zeta(s),$$
  它延拓为整函数（`CLASSIC-XiEntireFunctional`）。
- **零点**：
  - $\xi$ 的零点 $\rho$ 记作 $\rho=\beta+i\gamma$，其中 $\gamma:=\operatorname{Im}\rho$，$m_\rho:=\operatorname{ord}_\rho\xi$。
  - $\sum_\rho$ **跑遍互不相同的零点**，重数以因子 $m_\rho$ 显式写出；$\sum_\rho m_\rho F(\rho)$ 即语料按重数计的 $\sum_\rho F(\rho)$。
  - 由 `CLASSIC-ZetaInfiniteZeros`，这些零点作为集合就是 $\zeta$ 的非平凡零点，且 $0\le\beta\le1$；重数也相同，即 $\operatorname{ord}_\rho\xi=\operatorname{ord}_\rho\zeta$，见引理 1(v)。
  - 语料其余各处写 $\rho=\tfrac12+i\gamma_\rho$，即 $\gamma_\rho=-i(\rho-\tfrac12)$；本文的 $\gamma=\operatorname{Im}\rho=\operatorname{Re}\gamma_\rho$ 是纵坐标。
- **检验函数的两种变换**：
  - $G(s):=\int_{\mathbb R}g(x)e^{(s-\frac12)x}dx$；
  - $\hat g(z):=\int g(x)e^{izx}dx$。
  
  两者的关系为 $G(\tfrac12+it)=\hat g(t)$，$G(1)=\hat g(-\tfrac i2)$，$G(0)=\hat g(\tfrac i2)$，$G(\rho)=\hat g(\gamma_\rho)$。
- **常数**：(D) 中衰减界的常数记为 $C_D$；其余常数带下标。
- **算术与阿基米德记号**：$\Lambda$ 是 von Mangoldt 函数；$\psi=\Gamma'/\Gamma$；$\Theta(t):=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$。
- **两个辅助函数**：
  - $\Phi(s):=\frac1s+\frac1{s-1}-\frac12\log\pi+\frac12\psi(\frac s2)$，即 $\xi'/\xi$ 中 $\zeta'/\zeta$ 以外的部分；
  - $H(s):=G(s)+G(1-s)$。

---

## 1 定理

**衰减类 (D)**：`UNVER-WEIL-EXPLICIT-FORMULA` 的原文是
> 设 $g$ 连续，$G(s)=\int g(x)e^{(s-1/2)x}dx$ 为整函数，且在 $-\delta\le\sigma\le1+\delta$ 上 $|G(\sigma+it)|\le C(1+|t|)^{-1-\delta}$（衰减类 (D)）。

「$G(s)=\int\cdots$ 为整函数」有两种 Lebesgue 读法（积分作反常积分的读法本文不讨论），本文都覆盖（引理 0）：
- **(D$_L$)**：积分取 Lebesgue 意义，对每个 $s\in\mathbb C$ 绝对收敛，所定义的函数是整函数。这是记录所列三类检验函数实际满足的读法。
- **(D$_E$)，较弱的读法**：$g$ 连续且 $g\in L^1(\mathbb R)$；$\hat g$ 是某个整函数在实轴上的限制，记该整函数在 $s$-坐标下为 $G(s)$，满足 $G(\tfrac12+it)=\hat g(t)$；$G$ 满足上述衰减界。

记录的结论本身要用到 $\hat g$ 在 $\mathbb R$ 上的值与在 $\pm\tfrac i2$ 处的值；(D$_E$) 只要求这些值有意义（$g\in L^1$，$\hat g$ 有整延拓），再加衰减界。在这个意义上，(D$_E$) 是最弱的 Lebesgue 读法。

下面只用更弱的条件 **(D′)**：
- $g$ 连续；
- 对闭带 $-\delta\le\sigma\le1+\delta$ 上的每个 $s$，积分 $\int g(x)e^{(s-\frac12)x}dx$ 绝对收敛。由此 $G$ 在开带内全纯（控制收敛加 Morera 定理），在闭带上连续（控制函数 $\lvert g(x)\rvert(e^{(-\delta-\frac12)x}+e^{(\frac12+\delta)x})$）；
- 衰减条件：在 $-\delta\le\sigma\le1+\delta$ 上 $\lvert G(\sigma+it)\rvert\le C_D(1+\lvert t\rvert)^{-1-\delta}$。

由引理 0，(D$_L$) 蕴含 (D′)（同一 $\delta$），(D$_E$) 蕴含 (D′)（$\delta$ 换成 $\delta/2$）。

(D′) 严格更弱。例如 $g(x)=\operatorname{sech}x$：
- 取 $\delta<\tfrac12$ 时它满足 (D′)：$G(s)=\pi/\cos\bigl(\tfrac\pi2(s-\tfrac12)\bigr)$ 在竖带内指数衰减；
- 但积分只在 $-\tfrac12<\sigma<\tfrac32$ 上收敛，延拓在 $s=-\tfrac12$、$\tfrac32$ 有极点，所以它既不属于 (D$_L$)，也不属于 (D$_E$)。

不妨设 $\delta\le1$：条件对 $\delta>1$ 成立时，对 $\delta=1$ 也成立。

> **定理 EF**　设 $g$ 满足 (D′)。则：
> - **(a)** $\sum_\rho m_\rho\lvert G(\rho)\rvert<\infty$。
> - **(b)** $\sum_{n\ge2}\Lambda(n)n^{-1/2}\bigl(\lvert g(\log n)\rvert+\lvert g(-\log n)\rvert\bigr)<\infty$。更确切地，对 $c\in(1,1+\delta]$：
>   $$\lvert g(\log n)\rvert\le\tfrac1{2\pi}\lVert G(c+i\cdot)\rVert_{L^1}\,n^{\frac12-c},\qquad\lvert g(-\log n)\rvert\le\tfrac1{2\pi}\lVert G(1-c+i\cdot)\rVert_{L^1}\,n^{\frac12-c}.$$
> - **(c)** $\int\lvert\hat g(t)\Theta(t)\rvert dt<\infty$。
> - **(d)** 显式公式成立：
>   $$\sum_\rho m_\rho G(\rho)=G(1)+G(0)-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}\bigl[g(\log n)+g(-\log n)\bigr]+\frac1{2\pi}\int_{\mathbb R}\hat g(t)\,\Theta(t)\,dt.\tag{EF}$$
>   用语料的记号，这就是 $\sum_\rho\hat g(\gamma_\rho)=\hat g(\tfrac i2)+\hat g(-\tfrac i2)-\sum_n\frac{\Lambda(n)}{\sqrt n}[g(\log n)+g(-\log n)]+\frac1{2\pi}\int\hat g(t)[\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi]dt$，在 $G(\rho)=\hat g(\gamma_\rho)$、$G(1)=\hat g(-\tfrac i2)$、$G(0)=\hat g(\tfrac i2)$ 以及引理 1(v)（$\xi$ 与 $\zeta$ 的零点重数相同）之下，与 `UNVER-WEIL-EXPLICIT-FORMULA` 的结论一致。记录左端是按 $\zeta$ 的零点、按重数计的 $\sum_\rho G(\rho)$。

**辖域**：
- (D′) 不要求 $g$ 紧支撑、偶或实值；
- 记录点名的三类检验函数都满足 (D$_L$)，从而满足 (D′)：$u\star v^*$（$u,v\in BV$）、$(h,N)$ 与 $(h,h)$ 都紧支撑；推论 5 的 Gauss 光滑化函数有 Gauss 衰减；
- 数值佐证（§5）检验了非紧支撑的情形；独立复核另测了复值 $g$、非整的 $G$ 与只满足较弱读法的 $g$（见 §5 的独立检验）。

---

## 2 引理

### 引理 0（辖域：(D) 的两种读法都落在 (D′) 中）

- **(i)** (D$_L$) 蕴含 (D′)，$\delta$ 不变。
- **(ii)** 设 (D$_E$) 成立。则对一切 $x$，$\lvert g(x)\rvert\le C_ge^{-(\frac12+\delta)\lvert x\rvert}$，其中 $C_g=\frac{C_D}{2\pi}\int(1+\lvert t\rvert)^{-1-\delta}dt=\frac{C_D}{\pi\delta}$。因此在开带 $-\delta<\sigma<1+\delta$ 上积分 $\int g(x)e^{(s-\frac12)x}dx$ 绝对收敛，并且等于 $G(s)$。特别地，(D′) 对 $\delta/2$ 成立。

*证.*
- **(i)**：显然。衰减界在同一带上成立。
- **(ii)**：
  1. **反演**：由衰减界（取 $\sigma=\tfrac12$），$\hat g(t)=G(\tfrac12+it)$ 可积。$g$ 连续、$g\in L^1$，所以 Fourier 反演逐点成立：
     $$g(x)=\frac1{2\pi}\int_{\mathbb R}\hat g(t)e^{-itx}dt .$$
  2. **记号**：令 $\mathcal G(z):=G(\tfrac12+iz)$，它是整函数，在实轴上等于 $\hat g$。对 $z=t+i\tau$，有 $\tfrac12+iz=(\tfrac12-\tau)+it$，所以衰减界读作：$\lvert\tau\rvert\le\tfrac12+\delta$ 时 $\lvert\mathcal G(t+i\tau)\rvert\le C_D(1+\lvert t\rvert)^{-1-\delta}$。
  3. **$x>0$，积分线下移**：令 $\eta=\tfrac12+\delta$。对 $\mathcal G(z)e^{-izx}$ 在矩形 $[-R,R]\times[-\eta,0]$ 上用 Cauchy 定理。
     - 在两条竖边 $z=\pm R+i\tau$（$-\eta\le\tau\le0$）上，$\lvert e^{-izx}\rvert=e^{\tau x}\le1$，且 $\lvert\mathcal G\rvert\le C_D(1+R)^{-1-\delta}$，所以竖边的积分 $\to0$（$R\to\infty$）。
     - 于是 $\int\hat g(t)e^{-itx}dt=\int\mathcal G(t-i\eta)e^{-i(t-i\eta)x}dt=e^{-\eta x}\int\mathcal G(t-i\eta)e^{-itx}dt$，从而 $\lvert g(x)\rvert\le C_ge^{-\eta x}$。
  4. **$x<0$，积分线上移**：上移到 $\operatorname{Im}z=\eta$，同理得 $\lvert g(x)\rvert\le C_ge^{-\eta\lvert x\rvert}$。
  5. **绝对收敛与等同**：
     - 对 $\lvert\sigma-\tfrac12\rvert<\eta$，被积函数 $\lvert g(x)\rvert e^{(\sigma-\frac12)x}\le C_ge^{-(\eta-\lvert\sigma-\frac12\rvert)\lvert x\rvert}$ 可积。所以积分 $\widetilde G(s):=\int g(x)e^{(s-\frac12)x}dx$ 在开带内绝对收敛，并且全纯（控制收敛加 Morera）。
     - 在 $\sigma=\tfrac12$ 上 $\widetilde G(\tfrac12+it)=\hat g(t)=G(\tfrac12+it)$。$\widetilde G$ 与 $G$ 都在开带内全纯，并在一条线上相等，由唯一性定理在整个开带内相等。
     - 于是在闭带 $[-\tfrac\delta2,1+\tfrac\delta2]$ 上积分绝对收敛，且衰减界 $C_D(1+\lvert t\rvert)^{-1-\delta}\le C_D(1+\lvert t\rvert)^{-1-\delta/2}$ 成立，这就是 $\delta/2$ 的 (D′)。$\square$

### 引理 1（基本事实）

**陈述**：
- (i) $\xi$ 是阶至多为 $1$ 的整函数，$\xi(0)=\frac12\ne0$。
- (ii) $\xi(s)=\xi(1-s)$，$\xi(\bar s)=\overline{\xi(s)}$。因此零点的多重集在 $\rho\mapsto1-\rho$ 与 $\rho\mapsto\bar\rho$ 下保持重数，并且在不是零点的 $s$ 处有
  $$\frac{\xi'}{\xi}(s)=-\frac{\xi'}{\xi}(1-s),\qquad\frac{\xi'}{\xi}(\bar s)=\overline{\frac{\xi'}{\xi}(s)}.$$
- (iii) 一切零点满足 $0\le\beta\le1$。
- (iv) 在 $\operatorname{Re}s>1$ 上，$\zeta(s)\ne0$，且
  $$\frac{\xi'}{\xi}(s)=\Phi(s)+\frac{\zeta'}{\zeta}(s),\qquad\frac{\zeta'}{\zeta}(s)=-\sum_{n\ge2}\Lambda(n)n^{-s}.$$
  后一级数绝对收敛，并且对 $\sigma\ge\sigma_0>1$ 一致地有 $\lvert\zeta'/\zeta(s)\rvert\le-\zeta'/\zeta(\sigma_0)$。
- (v) 每个零点 $\rho$ 满足 $\rho\ne0,1$，并且 $\operatorname{ord}_\rho\xi=\operatorname{ord}_\rho\zeta$。所以 $N(T)$ 等按 $\zeta$ 的重数所作的计数，与按 $m_\rho$ 的计数相同。

*证.*
- (i)(ii)：即 `CLASSIC-XiEntireFunctional` (i)(ii)。
  - 对函数方程求导，得 $\xi'(s)=-\xi'(1-s)$。
  - 对 $\xi(\bar s)=\overline{\xi(s)}$ 求导，得 $\xi'(\bar s)=\overline{\xi'(s)}$。
  - 重数的对称性：$\xi(1-s)=\xi(s)$ 与 $\overline{\xi(\bar s)}=\xi(s)$ 在 $\rho$ 附近展开，两边零点的阶相同。
- (iii)：`CLASSIC-ZetaInfiniteZeros`。
- (iv)：
  - 由 `CLASSIC-ZetaEulerLogDerivative`，$\operatorname{Re}s>1$ 上 $\zeta(s)\ne0$。
  - 由 `CLASSIC-DigammaSeriesBinet`(a)，$\psi=\Gamma'/\Gamma$ 在 $\mathbb C\setminus\{0,-1,-2,\dots\}$ 上全纯。$\Gamma$ 在 $\mathbb C$ 上亚纯（背景），所以它在那里既无零点也无极点：零点或极点都会是 $\psi$ 的极点。
  - 因此 $\xi$ 定义式中的每个因子在 $\operatorname{Re}s>1$ 上全纯且不为零。取对数导数，并用 $\frac d{ds}\log\Gamma(\tfrac s2)=\tfrac12\psi(\tfrac s2)$。
  - 级数与一致界即 `CLASSIC-ZetaEulerLogDerivative`。
- (v)：这是 `CLASSIC-XiEntireFunctional` (iii)。也可以直接看出：
  - 由 `CLASSIC-XiEntireFunctional` (i)，$\xi(0)=\xi(1)=\tfrac12\ne0$，所以零点 $\rho\ne0,1$；由引理 1(iii)，零点在闭带中。
  - 令 $E(s):=\tfrac12s(s-1)\pi^{-s/2}\Gamma(\tfrac s2)$。它在开集 $U:=\mathbb C\setminus\{0,1,-2,-4,\dots\}$ 上全纯且无零点：$s\notin\{0,-2,-4,\dots\}$ 时 $s/2$ 不是非正整数，再用上一条关于 $\Gamma$ 的事实；$\tfrac12s(s-1)$ 在 $U$ 上不为零；$\pi^{-s/2}$ 处处不为零。$U$ 含每个零点 $\rho$ 的一个邻域。
  - 由 `CLASSIC-XiEntireFunctional` (iii)，$\zeta$ 是 $\mathbb C$ 上的亚纯函数，唯一的极点是 $s=1$，所以 $\zeta$ 在 $\rho$ 的邻域内全纯。
  - $\xi$ 与 $E\zeta$ 在 $\operatorname{Re}s>1$ 上相等（$\xi$ 的定义）。两者都在 $\mathbb C$ 上亚纯（$\Gamma$ 的亚纯延拓属背景），由唯一性定理，作为亚纯函数在 $\mathbb C$ 上相等。
  - 所以在 $\rho$ 的邻域内 $\xi=E\zeta$，且 $E$ 全纯无零点，两者在 $\rho$ 处的阶相同。$\square$

### 引理 2（局部零点计数；E3a）

存在 $C_1$，使对一切 $T\in\mathbb R$，有 $\#\{\rho:\ T\le\gamma\le T+1\}\le C_1\log(\lvert T\rvert+3)$（按重数计）。

*证.* 分三种情形。
- **$T$ 大**：记 $N(x)$ 为 $0<\gamma\le x$ 的非平凡零点个数（按 $\zeta$ 的重数计；由引理 1(v)，与按 $m_\rho$ 计相同），$F(x)=\frac x{2\pi}\log\frac x{2\pi}-\frac x{2\pi}$。由 `CLASSIC-ZetaInfiniteZeros`，存在 $x_0\ge2$ 与 $C_N$，使 $x\ge x_0$ 时 $\lvert N(x)-F(x)\rvert\le C_N\log x$。对 $T\ge x_0+1$：
  $$\#\{T\le\gamma\le T+1\}\le N(T+1)-N(T-1)\le F(T+1)-F(T-1)+2C_N\log(T+1),$$
  而 $F(T+1)-F(T-1)=\int_{T-1}^{T+1}\frac1{2\pi}\log\frac x{2\pi}dx\le\frac1\pi\log(T+1)$。
- **$T$ 小**：对 $\lvert T\rvert\le x_0+2$，所论零点落在紧集 $[0,1]\times[-x_0-2,x_0+3]$ 中。由 `CLASSIC-XiEntireFunctional` (i)，$\xi\not\equiv0$ 是整函数，零点孤立，所以那里只有有限个零点（含重数）。
- **$T$ 负**：对 $T<-x_0-2$，由引理 1(ii) 的共轭对称（含重数），所论个数等于 $\#\{-T-1\le\gamma\le-T\}$，化为第一种情形。

合并三种情形，取 $C_1$ 足够大即可。$\square$

### 引理 3（部分分式；E3b）

**(i)** 由 Hadamard 分解，存在 $B\in\mathbb C$，使对不是零点的 $s$ 有
$$\frac{\xi'}{\xi}(s)=B+\sum_\rho m_\rho\Bigl(\frac1{s-\rho}+\frac1\rho\Bigr),$$
级数在 $\mathbb C$ 去掉零点后的每个紧集上绝对且一致收敛。

**(ii)** 存在 $C_2$，使对 $-1\le\sigma\le2$、$\lvert t\rvert\ge2$ 且 $s$ 不是零点时，有
$$\Bigl\lvert\frac{\xi'}{\xi}(s)-\sum_{\lvert\gamma-t\rvert<1}\frac{m_\rho}{s-\rho}\Bigr\rvert\le C_2\log(\lvert t\rvert+3).$$

*证.*
- **(i)**
  - 由引理 1(i)，$\xi$ 是非零的、阶至多一的整函数，且 $\xi(0)\ne0$。由 `CLASSIC-HadamardOrderOne`（取 $F=\xi$，$m=0$）：$\sum_\rho m_\rho\lvert\rho\rvert^{-2}<\infty$，且 $\xi(s)=e^{A+Bs}\prod_\rho\bigl((1-s/\rho)e^{s/\rho}\bigr)^{m_\rho}$，乘积在紧集上一致收敛。
  - 对数导数：
    - 在紧集 $K$ 上，只要 $\lvert\rho\rvert\ge2\max_K\lvert s\rvert$，就有 $\bigl\lvert\frac1{s-\rho}+\frac1\rho\bigr\rvert=\frac{\lvert s\rvert}{\lvert\rho\rvert\lvert s-\rho\rvert}\le\frac{2\lvert s\rvert}{\lvert\rho\rvert^2}$，所以级数在去掉零点的紧集上绝对且一致收敛。
    - 部分乘积 $P_R(s):=e^{A+Bs}\prod_{\lvert\rho\rvert\le R}\bigl((1-s/\rho)e^{s/\rho}\bigr)^{m_\rho}$ 在紧集上一致收敛到 $\xi$（$R\to\infty$），由 Weierstrass 定理，其导数也一致收敛。在不含零点的紧集上，部分乘积对充分大的指标一致远离 $0$，所以 $P_R'/P_R=B+\sum_{\lvert\rho\rvert\le R}m_\rho\bigl(\frac1{s-\rho}+\frac1\rho\bigr)$ 一致收敛到 $\xi'/\xi$。
- **(ii)** 记 $s_2:=2+it$。
  1. **两点相减**：由 (i)，
     $$\frac{\xi'}{\xi}(s)-\frac{\xi'}{\xi}(s_2)=\sum_\rho m_\rho\Bigl(\frac1{s-\rho}-\frac1{s_2-\rho}\Bigr).$$
     $B$ 与 $1/\rho$ 相消。逐项差的模为 $\frac{\lvert s_2-s\rvert}{\lvert s-\rho\rvert\lvert s_2-\rho\rvert}$，其中 $\lvert s_2-s\rvert=2-\sigma\le3$，所以级数绝对收敛。
  2. **$s_2$ 处的值**：由引理 1(iv)，$\frac{\xi'}{\xi}(s_2)=\frac1{s_2}+\frac1{s_2-1}-\frac12\log\pi+\frac12\psi(1+\tfrac{it}2)+\frac{\zeta'}{\zeta}(s_2)$。逐项估计：
     - 前两项的模不超过 $2$；
     - $\lvert\zeta'/\zeta(s_2)\rvert\le-\zeta'/\zeta(2)$（引理 1(iv)）；
     - 由引理 5，$\lvert\psi(1+\tfrac{it}2)\rvert\le\log(\lvert t\rvert+3)+C_5$。
     
     故 $\lvert\frac{\xi'}{\xi}(s_2)\rvert\le\frac12\log(\lvert t\rvert+3)+C_4$。
  3. **远处的零点**（$\lvert\gamma-t\rvert\ge1$）：$\lvert s-\rho\rvert$ 与 $\lvert s_2-\rho\rvert$ 都 $\ge\lvert t-\gamma\rvert$，所以第 1 步的项 $\le3m_\rho/(t-\gamma)^2$。按 $k\le\lvert\gamma-t\rvert<k+1$（$k\ge1$）分组，每组至多两个单位窗口，由引理 2，其中零点个数 $\le2C_1\log(\lvert t\rvert+k+4)$。故
     $$\sum_{\lvert\gamma-t\rvert\ge1}\le\sum_{k\ge1}\frac{6C_1\log(\lvert t\rvert+k+4)}{k^2}\le6C_1\sum_{k\ge1}\frac{\log(\lvert t\rvert+3)+\log(k+2)}{k^2}=O(\log(\lvert t\rvert+3)).$$
     这里用了 $\log(x+y)\le\log x+\log(1+y)$（$x\ge1$，$y\ge0$）。
  4. **近处的零点**（$\lvert\gamma-t\rvert<1$）：$\lvert s_2-\rho\rvert\ge\operatorname{Re}(s_2-\rho)=2-\beta\ge1$，这些零点落在两个单位窗口 $[t-1,t]\cup[t,t+1]$ 中，由引理 2，个数 $\le2C_1\log(\lvert t\rvert+4)$。所以 $\sum_{\lvert\gamma-t\rvert<1}m_\rho\lvert s_2-\rho\rvert^{-1}\le2C_1\log(\lvert t\rvert+4)$。
  5. **合并**：把第 1 步中 $\lvert\gamma-t\rvert<1$ 的项写成 $\frac{m_\rho}{s-\rho}-\frac{m_\rho}{s_2-\rho}$，再由第 2–4 步即得 (ii)。$\square$

### 引理 4（好高度；E3c）

存在 $C_3$，使对每个 $T\ge3$，存在 $T'\in[T,T+1]$ 满足：
- 没有零点满足 $\lvert\gamma\rvert=T'$；
- 对一切 $\sigma\in[-1,2]$，$\lvert\frac{\xi'}{\xi}(\sigma\pm iT')\rvert\le C_3\log^2T$。

*证.*
1. **选高度**：设 $[T,T+1]$ 中零点的不同纵坐标有 $K'$ 个。由引理 2，$K'\le K:=C_1\log(T+3)$。这 $K'$ 个纵坐标连同端点 $T$、$T+1$，把 $[T,T+1]$ 分成至多 $K'+1$ 段，最长的一段长度 $\ge1/(K'+1)$。取 $T'$ 为该段的中点。
2. **$T'$ 离一切纵坐标都远**：
   - 对 $\gamma\in[T,T+1]$，$\lvert T'-\gamma\rvert\ge\frac1{2(K'+1)}$；
   - 对 $\gamma\notin[T,T+1]$，$\lvert T'-\gamma\rvert\ge\min(T'-T,\,T+1-T')\ge\frac1{2(K'+1)}$。
   
   所以 $T'$ 到一切纵坐标的距离都 $\ge\frac1{2(K+1)}$；特别地，没有零点满足 $\gamma=T'$。
3. **上界**：由引理 3(ii)，对 $s=\sigma+iT'$，
   $$\Bigl\lvert\frac{\xi'}{\xi}(s)\Bigr\rvert\le\sum_{\lvert\gamma-T'\rvert<1}\frac{m_\rho}{\lvert T'-\gamma\rvert}+C_2\log(T'+3)\le2C_1\log(T+4)\cdot2(K+1)+C_2\log(T+4)\le C_3\log^2T .$$
   这里用了 $\lvert s-\rho\rvert\ge\lvert\operatorname{Im}(s-\rho)\rvert=\lvert T'-\gamma\rvert$。
4. **$-T'$**：由引理 1(ii) 的共轭对称，零点集关于实轴对称，所以没有零点满足 $\gamma=-T'$；并且 $\frac{\xi'}{\xi}(\sigma-iT')=\overline{\frac{\xi'}{\xi}(\sigma+iT')}$。$\square$

### 引理 5（digamma 与 $\Theta$ 的界）

- (i) 存在 $C_5$，使对 $-1\le\sigma\le2$、$\lvert t\rvert\ge2$，有 $\lvert\psi(\tfrac s2)\rvert\le\log(\lvert t\rvert+3)+C_5$。同一界对 $\psi(1+\tfrac{it}2)$ 成立。
- (ii) $\Theta$ 是连续的偶实函数，并且对一切 $t$ 有 $\lvert\Theta(t)\rvert\le C_\Theta\log(2+\lvert t\rvert)$。
- (iii) 对实的 $t$，$\operatorname{Im}\psi(\tfrac14+\tfrac{it}2)$ 是 $t$ 的奇函数。

*证.*
- (i)：
  - 令 $z=s/2$，则 $\lvert z\rvert\ge\lvert t\rvert/2\ge1$，$\operatorname{Re}z\in[-\tfrac12,1]$，$\lvert\operatorname{Im}z\rvert\ge1$。所以 $\lvert\arg z\rvert\le\frac\pi2+\arctan\frac12<\pi-1$。
  - 由 `CLASSIC-DigammaSeriesBinet`(c)（取其中的角度参数 $\delta_\Gamma=1$），$\psi(z)=\log z-\frac1{2z}+O(1)$，于是
    $$\lvert\psi(z)\rvert\le\log\lvert z\rvert+\pi+\tfrac12+O(1)\le\log(\lvert t\rvert+3)+C_5 .$$
    这里 $\lvert z\rvert\le(2+\lvert t\rvert)/2$。
  - $z=1+\tfrac{it}2$ 同理。
- (ii)(iii)：
  - 由 (a)，$\overline{\psi(z)}=\psi(\bar z)$，所以 $\psi(\tfrac14-\tfrac{it}2)=\overline{\psi(\tfrac14+\tfrac{it}2)}$：实部为偶函数，虚部为奇函数。
  - $\psi$ 在 $\operatorname{Re}z>0$ 上全纯，所以 $\Theta$ 连续。
  - 对 $\lvert t\rvert\ge2$，由 (c)，$\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)=\log\lvert\tfrac14+\tfrac{it}2\rvert+O(1)$；对 $\lvert t\rvert\le2$，用连续性。$\square$

### 引理 6（竖线上的 Mellin 反演）

设 $g$ 连续，$c\in\mathbb R$，$\int\lvert g(x)\rvert e^{(c-\frac12)x}dx<\infty$，且 $\int\lvert G(c+it)\rvert dt<\infty$。则对每个 $n>0$：
$$\frac1{2\pi i}\int_{(c)}G(s)\,n^{-s}\,ds=n^{-1/2}g(\log n),\qquad\lvert g(\log n)\rvert\le\frac1{2\pi}\lVert G(c+i\cdot)\rVert_{L^1}\,n^{\frac12-c}.$$

*证.*
- 令 $\varphi(y):=g(y+\log n)e^{(c-\frac12)y}$。$\varphi$ 连续，且 $\varphi\in L^1$（换元 $x=y+\log n$）。
- 直接计算：
  $$G(c+it)\,n^{-c-it}=\int g(x)e^{(c-\frac12+it)x}e^{-(c+it)\log n}dx=n^{-1/2}\int\varphi(y)e^{ity}dy=n^{-1/2}\hat\varphi(t).$$
  所以 $\hat\varphi\in L^1$。
- $\varphi$、$\hat\varphi$ 都可积且 $\varphi$ 连续，由 Fourier 反演逐点成立，$\varphi(0)=\frac1{2\pi}\int\hat\varphi(t)dt$，即
  $$g(\log n)=\frac{n^{1/2}}{2\pi}\int G(c+it)n^{-c-it}dt=n^{1/2}\cdot\frac1{2\pi i}\int_{(c)}G(s)n^{-s}ds .$$
- 不等式由此直接得到。$\square$

把同一引理用于 $g^\vee(x)=g(-x)$：它的变换是 $G(1-s)$，而 $\int\lvert g(-x)\rvert e^{(c-\frac12)x}dx=\int\lvert g(x)\rvert e^{((1-c)-\frac12)x}dx$。所以在相应条件下，
$$\frac1{2\pi i}\int_{(c)}G(1-s)n^{-s}ds=n^{-1/2}g(-\log n).$$

---

## 3 定理 EF 的证明

固定 $c:=1+\delta/2$，则 $1-c=-\delta/2$，且 $1<c\le\tfrac32$。在开带 $-\delta<\sigma<1+\delta$ 上：
- $G$ 全纯：(D′) 的积分在闭带上绝对收敛，用控制收敛加 Morera 定理（背景）；
- $G$ 在闭带上连续；
- 闭矩形 $[1-c,c]\times[-T,T]$ 含于开带内。

**第 0 步：(a)、(b)、(c)。**
- **(a)**：一切零点满足 $0\le\beta\le1$（引理 1(iii)），落在 (D′) 的带内，所以 $m_\rho\lvert G(\rho)\rvert\le C_Dm_\rho(1+\lvert\gamma\rvert)^{-1-\delta}$。按单位窗口 $[k,k+1)$（$k\in\mathbb Z$）分组，由引理 2，
  $$\sum_\rho m_\rho(1+\lvert\gamma\rvert)^{-1-\delta}\le\sum_{k\in\mathbb Z}C_1\log(\lvert k\rvert+3)\,(1+\min(\lvert k\rvert,\lvert k+1\rvert))^{-1-\delta}<\infty .$$
- **(b)**：由 (D′)，$G(c+i\cdot)$ 与 $G(1-c+i\cdot)$ 都可积，且积分在 $\sigma=c$、$\sigma=1-c$ 上绝对收敛。由引理 6 及其对 $g^\vee$ 的形式，得到 (b) 中的两个点值界。于是
  $$\sum_n\Lambda(n)n^{-1/2}\bigl(\lvert g(\log n)\rvert+\lvert g(-\log n)\rvert\bigr)\le C_b\sum_n\Lambda(n)n^{-c}=-C_b\frac{\zeta'}{\zeta}(c)<\infty ,$$
  其中 $C_b=\frac1{2\pi}(\lVert G(c+i\cdot)\rVert_{L^1}+\lVert G(1-c+i\cdot)\rVert_{L^1})$。
- **(c)**：$\lvert\hat g(t)\rvert=\lvert G(\tfrac12+it)\rvert\le C_D(1+\lvert t\rvert)^{-1-\delta}$，再由引理 5(ii)，$\lvert\hat g\Theta\rvert\le C_DC_\Theta(1+\lvert t\rvert)^{-1-\delta}\log(2+\lvert t\rvert)$，可积。

**第 1 步：留数定理。**
- 取 $T\ge3$，令 $T'$ 为引理 4 给出的好高度。设 $R$ 为以 $1-c\pm iT'$、$c\pm iT'$ 为顶点的矩形，取正向。
- 由 `CLASSIC-XiEntireFunctional` (i)，$\xi$ 是整函数，所以 $G\,\xi'/\xi$ 在 $R$ 的一个邻域内亚纯，极点只可能在零点处。零点 $\rho$ 处至多是单极点（$G(\rho)=0$ 时可去），留数为 $m_\rho G(\rho)$。
- $\partial R$ 上没有零点：竖边上 $\sigma=c>1$ 或 $\sigma=1-c<0$，而由 `CLASSIC-ZetaInfiniteZeros`（引理 1(iii)），零点满足 $0\le\beta\le1$；横边上 $\lvert t\rvert=T'$（引理 4）。
- $R$ 内恰有 $\lvert\gamma\rvert<T'$ 的全部零点。由留数定理，
  $$\frac1{2\pi i}\oint_{\partial R}G(s)\frac{\xi'}{\xi}(s)\,ds=\sum_{\lvert\gamma\rvert<T'}m_\rho G(\rho).\tag{3.1}$$

**第 2 步：横边趋于零。**
- 在上边 $s=\sigma+iT'$（$\sigma\in[1-c,c]\subset[-1,2]$）上：
  - 由 (D′)，$\lvert G(s)\rvert\le C_D(1+T')^{-1-\delta}$；
  - 由引理 4，$\lvert\xi'/\xi(s)\rvert\le C_3\log^2T$。
  
  上边的长度为 $2c-1\le2$，所以其积分 $\le2C_DC_3(1+T)^{-1-\delta}\log^2T\to0$。
- 下边同理。

**第 3 步：用函数方程把左边换到右边。**
- 左边从 $1-c+iT'$ 到 $1-c-iT'$。代换 $u=1-s$：$u$ 从 $c-iT'$ 走到 $c+iT'$，且 $ds=-du$。由引理 1(ii)，$\frac{\xi'}{\xi}(s)=-\frac{\xi'}{\xi}(u)$。于是
  $$\int_{\rm 左}G(s)\frac{\xi'}{\xi}(s)ds=\int_{c-iT'}^{c+iT'}G(1-u)\Bigl(-\frac{\xi'}{\xi}(u)\Bigr)(-du)=\int_{c-iT'}^{c+iT'}G(1-u)\frac{\xi'}{\xi}(u)\,du .$$
- 所以左边与右边之和为
  $$\int_{c-iT'}^{c+iT'}H(u)\frac{\xi'}{\xi}(u)\,du .$$
  由引理 1(iv)，在 $\sigma=c>1$ 上 $\frac{\xi'}{\xi}=\Phi+\frac{\zeta'}{\zeta}$，故此式等于
  $$\int_{c-iT'}^{c+iT'}H\Phi\,du+\int_{c-iT'}^{c+iT'}H\frac{\zeta'}{\zeta}\,du .\tag{3.2}$$

**第 4 步：素数项。**
- **绝对可积**：在 $\sigma=c$ 上，$\lvert H(c+it)\rvert\le2C_D(1+\lvert t\rvert)^{-1-\delta}$，因为 $c$ 与 $1-c$ 都在带内，所以 $H(c+i\cdot)\in L^1$。又由引理 1(iv)，$\lvert\zeta'/\zeta(c+it)\rvert\le\sum_n\Lambda(n)n^{-c}<\infty$。所以 $H\zeta'/\zeta$ 在整条线 $\sigma=c$ 上绝对可积，(3.2) 的第二个积分在 $T'\to\infty$ 时收敛到整条线上的积分。
- **交换求和与积分**：Tonelli 给出 $\sum_n\Lambda(n)\int_{(c)}\lvert H(u)\rvert\lvert n^{-u}\rvert\lvert du\rvert=\lVert H(c+i\cdot)\rVert_{L^1}\sum_n\Lambda(n)n^{-c}<\infty$。由 Fubini 可以逐项积分，再用引理 6 及其 $g^\vee$ 形式：
  $$\lim_{T'\to\infty}\frac1{2\pi i}\int_{c-iT'}^{c+iT'}H\frac{\zeta'}{\zeta}du=-\sum_{n\ge2}\Lambda(n)\frac1{2\pi i}\int_{(c)}\bigl(G(u)+G(1-u)\bigr)n^{-u}du=-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}\bigl[g(\log n)+g(-\log n)\bigr].$$

**第 5 步：非素数部分平移到 $\sigma=\tfrac12$。**
- **解析性**：$H$ 在 $\tfrac12\le\sigma\le c$ 上全纯；$\Phi$ 在该带内只有 $u=1$ 一个极点。
  - $\frac1u$ 的极点 $u=0$ 与 $\psi(\frac theorem_two)$ 的极点 $u=0,-2,-4,\dots$ 都在带外；
  - $\frac1{u-1}$ 在 $u=1$ 处的留数为 $1$。
  
  所以 $H\Phi$ 在 $u=1$ 处的留数为 $H(1)=G(1)+G(0)$。
- **平移**：对以 $\tfrac12\pm iT'$、$c\pm iT'$ 为顶点的矩形用留数定理：
  $$\int_{c-iT'}^{c+iT'}H\Phi\,du=2\pi i\,H(1)+\int_{\frac12-iT'}^{\frac12+iT'}H\Phi\,du-(\text{两条横边}).$$
- **横边**：在横边上，$\lvert H\rvert\le2C_D(1+T')^{-1-\delta}$。由引理 5(i)，$\lvert\Phi(\sigma\pm iT')\rvert\le2+\tfrac12\log\pi+\tfrac12(\log(T'+3)+C_5)$。所以两条横边的积分 $\to0$。
- **两条竖线上的可积性**：
  - 在 $\sigma=c$ 上，$\lvert u-1\rvert\ge\delta/2$；在 $\sigma=\tfrac12$ 上，$\lvert u-1\rvert\ge\tfrac12$。所以 $\Phi$ 在两条线上连续，且是 $O(\log(2+\lvert t\rvert))$：$\lvert t\rvert\ge2$ 时用引理 5(i)，$\lvert t\rvert\le2$ 时用连续性。
  - 于是 $H\Phi$ 在两条线上都绝对可积，令 $T'\to\infty$ 得
    $$\frac1{2\pi i}\int_{(c)}H\Phi\,du=G(1)+G(0)+\frac1{2\pi i}\int_{(1/2)}H\Phi\,du .$$
- **$\sigma=\tfrac12$ 上的积分**：令 $u=\tfrac12+it$，$du=i\,dt$。
  - $H(\tfrac12+it)=G(\tfrac12+it)+G(\tfrac12-it)=\hat g(t)+\hat g(-t)$，是 $t$ 的偶函数。
  - 由 $\frac1{\frac12+it}+\frac1{-\frac12+it}=\frac{2it}{-\frac14-t^2}$ 与引理 5(iii)，
    $$\Phi(\tfrac12+it)=\tfrac12\Theta(t)+i\Bigl(-\frac{2t}{\frac14+t^2}+\tfrac12\operatorname{Im}\psi(\tfrac14+\tfrac{it}2)\Bigr).$$
    其中 $\tfrac12\Theta(t)$ 是偶的实函数，括号内是奇的实函数。
  - 偶函数乘奇函数的积分为 $0$（积分绝对收敛），所以
    $$\frac1{2\pi i}\int_{(1/2)}H\Phi\,du=\frac1{2\pi}\int\bigl(\hat g(t)+\hat g(-t)\bigr)\tfrac12\Theta(t)\,dt=\frac1{2\pi}\int\hat g(t)\Theta(t)\,dt .$$
    最后一步用了 $\Theta$ 的偶性：$\int\hat g(-t)\Theta(t)dt=\int\hat g(t)\Theta(t)dt$。

**第 6 步：取极限。**
- 令 $T=k\to\infty$（$k\ge3$ 为整数），取对应的好高度 $T'_k\in[k,k+1]$。
- 由 (3.1)，以及第 2–5 步：
  - (3.1) 的左边 $=\frac1{2\pi i}[(3.2)\text{ 的两项}]+\frac1{2\pi i}(\text{横边})$；
  - 横边 $\to0$；
  - 素数项 $\to-\sum\frac{\Lambda(n)}{\sqrt n}[g(\log n)+g(-\log n)]$；
  - 非素数项 $\to G(1)+G(0)+\frac1{2\pi}\int\hat g\Theta$。
- (3.1) 的右边 $\sum_{\lvert\gamma\rvert<T'_k}m_\rho G(\rho)$ 由 (a) 收敛到 $\sum_\rho m_\rho G(\rho)$。

这就是 (EF)。$\square$

---

## 4 依赖与非 `THM` 输入

| 输入 | 状态 | 用在何处 |
|---|---|---|
| `CLASSIC-XiEntireFunctional`：(i) $\xi$ 整、阶至多一、$\xi(0)=\xi(1)=\frac12$；(ii) 函数方程、实性；(iii) $\zeta$ 的延拓、平凡零点、$\xi$ 与 $\zeta$ 的零点含重数等同 | 已入单（与本文件同批） | (i)：引理 1(i)(v)；引理 2（小 $T$：$\xi\not\equiv0$ 整，零点孤立）；引理 3(i)（Hadamard 的前提）；第 1 步（$G\xi'/\xi$ 亚纯，留数 $m_\rho G(\rho)$）。(ii)：引理 1(ii)；引理 2（负 $T$）；引理 4（$-T'$）；第 3 步（函数方程）。第 0 步 (a) 经引理 2 间接使用 (ii)，不另列。(iii)：引理 1(v)（$\zeta$ 在 $\mathbb C$ 上亚纯、唯一的极点是 $s=1$；$\xi$ 与 $\zeta$ 的零点含重数等同）；引理 2（$N(T)$ 的重数换成 $m_\rho$）；定理 EF (d) 与记录的对应 |
| `CLASSIC-ZetaEulerLogDerivative`：Euler 乘积，$\zeta\ne0$，$\zeta'/\zeta=-\sum\Lambda(n)n^{-s}$，一致界 | 已入单（与本文件同批） | 引理 1(iv)；引理 3(ii) 第 2 步；第 0 步 (b)；第 3 步（经引理 1(iv) 在 $\sigma=c$ 上分解 $\xi'/\xi$）；第 4 步 |
| `CLASSIC-HadamardOrderOne` | 已入单 | 引理 3(i) |
| `CLASSIC-ZetaInfiniteZeros` | 已入单 | 引理 1(iii)（闭带）；引理 2（$N(T)$ 渐近）；第 1 步（边界上无零点，$R$ 内恰为 $\lvert\gamma\rvert<T'$ 的零点）；把非平凡零点（作为集合）等同于 $\xi$ 的零点 |
| `CLASSIC-DigammaSeriesBinet`：(a) 级数与共轭对称，(c) Stirling 型渐近 | 已入单 | (a)：引理 1(iv)(v)（$\Gamma$ 在非正整数以外全纯且无零点）；引理 5(ii)(iii)；第 5 步（$\psi(\frac theorem_two)$ 的极点只在 $u=0,-2,\dots$；$\Phi$ 在两条竖线上连续）。(c)：引理 5(i)(ii) |
| 背景（`L-NOREG` 的界线内） | 背景 | 留数定理与 Cauchy 定理（第 1、5 步；引理 0 的积分线平移）；Morera 定理与控制收敛（§1 中 (D′) ⇒ $G$ 全纯；引理 0）；Weierstrass 定理（引理 3(i)）；整函数零点孤立（引理 2）；唯一性定理（引理 0；引理 1(v) 中 $\xi=E\zeta$ 作为亚纯函数相等）；$\Gamma$ 在 $\mathbb C$ 上亚纯（引理 1(iv)(v)）；抽屉原理（引理 4 选高度；`sources/audit_thirty/README.md` §C.1 的先例判为背景）；Fubini–Tonelli（第 4 步）；$L^1$ 函数的 Fourier 反演（引理 0、引理 6） |

**结论**：
- 定理 EF 不依赖任何 `OPEN`、`THM-COND`、`CONJ` 记录，也不假设零点的位置。
- 依赖都是已入单的 `CLASSIC` 条目（`CLASSIC-XiEntireFunctional`、`CLASSIC-ZetaEulerLogDerivative` 与本文件同批入单），所以定理 EF 是 `THM`（政策 1 (iv)）。
- 留数定理等判为背景：按 `L-NOREG`，「研究生教材中作为基本工具的事实……在其标准情形下使用时是背景」。这里的用法都是标准情形，所以判为背景；`sources/audit_thirty/README.md` §C.1 的先例也把 Fubini–Tonelli、Fourier 反演判为背景。语料另有先例把 Hurwitz 定理、Schwarz–Pick 入了单；若把这些也入单，只需再加一行 `CLASSIC`，不影响论证。

---

## 5 数值佐证（`NUM`，不承重）

脚本 `route-a/legacy/attempts/zeros/explicit-formula-proof--check.py`，输出 `route-a/legacy/attempts/zeros/explicit-formula-proof--check.out.txt`。在语料根目录复跑：
```
python3 route-a/legacy/attempts/zeros/explicit-formula-proof--check.py route-a/legacy/attempts/zeros/explicit-formula--zeros.out.txt
```
约 25 秒，mpmath 30 位。

1. **非紧支撑的 (D) 类检验函数，语料归一化**：
   - 设置：
     - 零点侧用语料的 $10^5$ 个零点表（按 `A-ZERO-SAMPLING-NUM` 的口径，取在线上），Gauss 因子使表外尾项 $<10^{-300}$；
     - 素数侧取 $n\le2\times10^5$；
     - 阿基米德项用 mpmath 求积。
   - 结果：

   | 检验函数 | 零点侧 | 右端 | 差 |
   |---|---|---|---|
   | $e^{-x^2/(2\cdot0.1^2)}$ | $0.269308113219017$ | $0.269308113219033$ | $1.6\times10^{-14}$ |
   | $e^{-x^2/(2\cdot0.3^2)}$ | $1.87367426151\times10^{-4}$ | 同左 | $7.3\times10^{-17}$ |
   | $e^{-x^2/2}$ | $\approx0$ | $1.3\times10^{-28}$ | $1.3\times10^{-28}$ |
   | $e^{-(x-0.7)^2/(2\cdot0.5^2)}$（非偶） | $-3.18685088293\times10^{-11}$ | 同左 | $3.8\times10^{-23}$ |
   | $e^{-(x+1.3)^2/(2\cdot0.4^2)}$（非偶） | $2.0413818475\times10^{-7}$ | 同左 | $1.0\times10^{-19}$ |

   - **相消**：在 $e^{-x^2/2}$ 这一例中，零点侧几乎为零，右端的三块（极点 $5.68$、素数 $-2.68$、阿基米德 $-3.00$）相消到 $10^{-28}$。
   - **对称化组合**：(EF) 的每一项在 $g\mapsto g^\vee$ 下不变：零点侧由 $\rho\mapsto1-\rho$，$G(1)+G(0)$ 两项对调，素数项对称，$\Theta$ 是偶函数。所以非偶的例子检验的是对称化组合 $g(\log n)+g(-\log n)$ 与 $G(1)+G(0)$，即 $g$ 的偶部，而不是两者各自的指派。作为对照：若误写为 $2g(\log n)$ 或 $2G(1)$，残差分别为 $1.26$ 与 $0.92$（$x_0=0.7$），$1.87$ 与 $1.43$（$x_0=-1.3$）。
   - **误差来源**（增量复核的独立重算：`route-a/legacy/attempts/zeros/explicit-formula-proof--residuals.py`、`route-a/legacy/attempts/zeros/explicit-formula-proof--residuals-tau1.py`）：
     - $\tau=0.1$、$0.3$ 与两个非偶例共四行受零点表限制。表中纵坐标保留 $12$ 位小数，前 $80$ 个与 `mpmath.zetazero` 相差 $\le5.1\times10^{-13}$；残差约为零点侧对纵坐标的导数乘以这一偏差，非偶两例的零点侧本身很小，残差也就小。用表中纵坐标与 40 位右端，可逐行复现这四个残差。
     - $\tau=1$ 一行的零点侧约 $2\times10^{-43}$，残差 $1.3\times10^{-28}$ 来自 mpmath 的 30 位运算：右端三块相消，30 位右端与 40 位右端之差恰为 $1.33\times10^{-28}$。
     - 改用 zetazero 纵坐标、40 位重算，五行残差都 $\le6.4\times10^{-38}$。
     - 脚本的首个版本用 float64 的 $\log p$ 构造 $\Lambda(n)$，使 $\tau=1$ 与两个非偶例三行停在 $10^{-18}$（复核指出）；改用 mpmath 的 $\log p$ 后降到上表的值。
   - 这一组检验的是非紧支撑的情形。
2. **E3a**：在零点表全程（$3\le T\le74920$）中，单位窗口内的零点数最多为 $3$，比值 $\max(\text{个数}/\log T)=0.425$。$T\ge1000$ 时 个数$/\log T$ 的平均为 $0.1305$，与按密度 $\frac1{2\pi}\log\frac T{2\pi}$ 预测的 $0.1305$ 一致。
3. **E3b**：在 $t=30.5$、$300.25$、$3000.6$、$30000.4$ 处，$\sigma\in[-1,2]$ 上的余项 $\lvert\xi'/\xi(s)-\sum_{\lvert\gamma-t\rvert<1}(s-\rho)^{-1}\rvert$ 最大分别为 $0.98$、$1.63$、$2.41$、$2.82$，约为 $0.28\log t$。
4. **E3c**：按引理 4 的选法，$T=50$、$500$、$5000$、$50000$ 时，$T'$ 到最近纵坐标的距离 $\ge\frac1{2(K'+1)}$。$\sigma\in[-1,2]$ 上 $\max\lvert\xi'/\xi(\sigma+iT')\rvert$ 为 $1.2$、$2.6$、$4.1$、$4.5$，与 $\log^2T$ 之比 $\le0.08$。
5. **对抗复核的独立检验**（`route-a/legacy/attempts/zeros/explicit-formula-proof--indep.py`，40 位，零点用 `mpmath.zetazero`）：
   - 复值、非偶、$G$ 非整的 $g=\operatorname{sech}(x)e^{(0.2+0.3i)x}$（属于 (D′) 而不属于 (D)），两侧差 $2.2\times10^{-39}$；
   - 复 Gauss 型函数，差 $7.4\times10^{-41}$；
   - $g=e^{-\lvert x\rvert+0.25x}$（$\lvert G\rvert\sim t^{-2}$，$G$ 非整），零点侧用闭式时差 $5.9\times10^{-31}$；
   - 第 5 步 $\Phi(\tfrac12+it)$ 的分解，差 $2\times10^{-31}$。
6. **增量复核的独立检验**（40 位）：
   - **只属于 (D$_E$) 的检验族**：$\mathcal G_B(z)=\exp(-\cosh(z/B))$ 是整函数，在 $\lvert\operatorname{Im}z\rvert<\pi B/2$ 上超指数衰减；对应 $g_B(x)=\frac B\pi K_{iBx}(1)$，Bessel 表示与直接求积相差 $\le10^{-41}$。由 $\lvert g_B(x)\rvert\asymp\lvert x\rvert^{-1/2}e^{-\pi B\lvert x\rvert/2}$（带振荡），积分在 $\lvert\sigma-\tfrac12\rvert\ge\pi B/2$ 处发散，所以 (D$_L$) 不成立；取 $\tfrac12+\delta<\pi B/2$ 时 (D$_E$) 成立。
   - **引理 0 的界**（`route-a/legacy/attempts/zeros/explicit-formula-proof--weak-reading.py`）：$B=1$、$\delta=1$ 时 $C_D=8.069$、$C_g=2.568$，$\max_{0\le x\le30}\lvert g_B(x)\rvert/(C_ge^{-1.5x})=0.207$；$B=4$ 时这一比值为 $0.270$。两例都满足引理 0 (ii) 的界。
   - **(EF) 在 $B=4$ 上**（`route-a/legacy/attempts/zeros/explicit-formula-proof--weak-reading-tail.py`）：零点侧 $7.2017187631273146\times10^{-8}$；右端的极点项 $0.7415219715$、素数项 $-0.0075036827$、阿基米德项 $-0.7340182168$。素数截断取 $n\le2000$、$6000$、$15000$、$40000$ 时，残差依次为 $4.2\times10^{-21}$、$8.8\times10^{-24}$、$4.0\times10^{-26}$、$2.3\times10^{-29}$，随素数尾项下降。经引理 0 推广后的定理，在一个不属于 (D$_L$) 的 $g$ 上数值成立。

---

## 6 复核

两次复核都由只读的独立子代理在语料副本上完成。

### 6.1 对抗复核（全文）

**结论**：数学主线正确，无阻断。逐步核对了围道方向、代换、极点与留数、各项估计、(D) 的辖域与非紧支撑情形、重数、好高度的选取、水平段、$\psi$ 的 Stirling 型界、$2\pi$ 与符号、$\eta$ 的范围、交换求和与积分的依据。复核者复跑了 §5 的脚本（逐位一致），并另测了复值 $g$、非整的 $G$ 与只有 $t^{-2}$ 衰减的 $g$（§5「对抗复核的独立检验」）。

提出的问题与处置（全部采纳）：
1. 衰减类 (D) 须照录缺口原文，并处理较弱的读法：§1 照录原文，分出 (D$_L$)、(D$_E$)；新增引理 0。
2. $\sum_\rho$ 的重数约定会导致重复加权：§0 定为「跑遍互不相同的零点，重数以 $m_\rho$ 显式写出」。
3. $N(T)$ 按 $\zeta$ 的重数计，引理 2 与 (d) 都用到 $\operatorname{ord}_\rho\xi=\operatorname{ord}_\rho\zeta$：新增引理 1(v)。
4. 依赖表须逐项列全调用点：§4 表补全。
5. 入单条目的「使用者」栏，以及 `A-EXPLICIT-FORMULA-REP` 所用含重数对称的出处：入库时补登；该记录的 `hyp` 新增一条引 `CLASSIC-XiEntireFunctional`。
6. 非偶例不检验 $g(\log n)$ 与 $g(-\log n)$ 的「指派」，因为 (EF) 在 $g\mapsto g^\vee$ 下逐项不变；残差的来源须重查：§5 改写，加误写对照；脚本改用 mpmath 的 $\log p$。
7. 其余：部分乘积须含 $e^{A+Bs}$（引理 3）；「单极点」改为「至多单极点」（第 1 步）；记号 $\delta_\Gamma$ 与常数的下标；E3a 的对照值改为按密度的预测值。

### 6.2 增量复核（处置后的版本）

**结论**：引理 0、引理 1(iv) 中关于 $\Gamma$ 的一句、引理 1(v) 都成立，无阻断。复核者构造了只满足较弱读法的检验族 $\mathcal G_B(z)=\exp(-\cosh(z/B))$，验证了引理 0 的界与 (EF)（§5「增量复核的独立检验」），并重算了 §5 五行残差的来源（§5「误差来源」）。

提出的问题与处置（全部采纳）：
1. `CLASSIC-XiEntireFunctional` (iii) 须写成「$\zeta$ 延拓为 $\mathbb C$ 上的亚纯函数，唯一的极点是 $s=1$」；引理 1(v) 中的 $\xi=E\zeta$ 由唯一性定理得到：已改。
2. 误差归因：四行受零点表纵坐标的 12 位小数限制，$\tau=1$ 一行受 30 位运算限制：§5 已改。
3. 记号与措辞：常数记 $C_g$，积分记 $\widetilde G$；「两种 Lebesgue 读法」；sech 例写明 $\delta<\frac12$ 与极点位置：已改。
4. 依赖表的背景行补唯一性定理、$\Gamma$ 的亚纯延拓与抽屉原理：已改。
5. 记录文字（重数约定、与缺口陈述的对应、数值、名称与前提文字）：入库的记录按此写成。
