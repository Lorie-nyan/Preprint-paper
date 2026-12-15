# 类数为一的实二次域有效性阈值

本文保留固定类数假设，先由弧覆盖得到上界和初等下界，再用判别式一致的字符和界证明渐近下界。类数大于一时需逐理想类计数；不能只把 $R$ 换成 $hR$。

### HYP

- **H1** $K$ 实二次域，$r_1=2,r_2=0$，判别式 $d=|d_K|$，基本单位 $\varepsilon>1$，调节子 $R=\log\varepsilon$，$w_K=2$。为叙述清楚设 $h_K=1$（§5 说明一般情形）。
- **H2** Arakelov 除子 $D=\sum_\mathfrak p n_\mathfrak p\mathfrak p+a_1v_1+a_2v_2$，$\deg D=\sum n_\mathfrak p\log N\mathfrak p+a_1+a_2$；$H^0(D)=\{f\in K^\times:v_\mathfrak p(f)\ge-n_\mathfrak p,\ |f|_{v_i}\le e^{a_i}\}\cup\{0\}$；$\operatorname{div}(f)=\sum v_\mathfrak p(f)\mathfrak p-\sum_i\log|f|_{v_i}v_i$（乘积公式给 $\deg=0$）。
- **H3** $\gamma_K:=\inf\{t:\ \deg D\ge t\Rightarrow H^0(D)\ne\{0\}\}$（**有效性阈值**）。

## 1. Picard 群是圆柱

> **命题 B1** `THM`。设 $h_K=1$。则
> $$\overline{\mathrm{Pic}}(\mathcal O_K)\ \xrightarrow{\ \sim\ }\ \mathbb R\times(\mathbb R/R\mathbb Z),\qquad D\mapsto(t,\theta):=\bigl(\deg D,\ \tfrac12(a_1-a_2)\bigr),$$
> 其中每个类以 $D_{t,\theta}:=(\tfrac t2+\theta)v_1+(\tfrac t2-\theta)v_2$（有限部分为零）为代表。**$\overline{\mathrm{Pic}}^0\cong\mathbb R/R\mathbb Z$ 是周长为调节子的圆周。**

*证明.* $h_K=1$：取 $f$ 生成分式理想 $\prod\mathfrak p^{-n_\mathfrak p}$，则 $D+\operatorname{div}(f)$ 有限部分为零，故每类有形如 $a_1v_1+a_2v_2$ 的代表。两个这样的代表等价当且仅当相差 $\operatorname{div}(u)$、$u$ 为单位（否则有限部分非零）。由 $|N\varepsilon|=1$ 得 $|\varepsilon|_{v_1}=\varepsilon,|\varepsilon|_{v_2}=\varepsilon^{-1}$，故 $\operatorname{div}(\varepsilon)=(-R,+R)$，而 $\operatorname{div}(-1)=0$。于是 $\overline{\mathrm{Pic}}\cong\mathbb R^2/\mathbb Z\cdot(-R,R)$。在坐标 $t=a_1+a_2$、$\theta=\tfrac12(a_1-a_2)$ 下，格向量为 $(0,-R)$。$\square$

> 与 $\mathbb Q$ 对照（主文件 命题 3）：那里 $r_1+r_2-1=0$，$\overline{\mathrm{Pic}}^0=\{0\}$ 是**一个点**。这里是**一个圆周**。C1b 的全部意义在这一差别。

---

## 2. 有效性判据

> **命题 B2** `THM`。对 $f\in\mathcal O_K\setminus\{0\}$ 记 $n(f):=\log|N_{K/\mathbb Q}(f)|\ge0$，$s(f):=\tfrac12\log\bigl(|f|_{v_1}/|f|_{v_2}\bigr)$。则
> $$H^0(D_{t,\theta})\ne\{0\}\iff\exists f\in\mathcal O_K\setminus\{0\}:\ \bigl|s(f)-\theta\bigr|\le\tfrac{t-n(f)}2 .$$
> 又 $s(\varepsilon f)=s(f)+R$、$s(-f)=s(f)$，故 $(n,s\bmod R)$ 只依赖于**主理想** $(f)$；于是判据可改写为：$\theta$ 落在弧族
> $$I_\mathfrak a(t):=\Bigl[s(\mathfrak a)-\tfrac{t-\log N\mathfrak a}2,\ s(\mathfrak a)+\tfrac{t-\log N\mathfrak a}2\Bigr]\subset\mathbb R/R\mathbb Z,\qquad N\mathfrak a\le e^t,$$
> 之并中。**每个范数 $\le e^t$ 的理想贡献一条长为 $t-\log N\mathfrak a$ 的弧。**

*证明.* $H^0(D_{t,\theta})\ne0$ 即 $\exists f$ 有限位处整（$v_\mathfrak p(f)\ge0$，即 $f\in\mathcal O_K$）且 $|f|_{v_1}\le e^{t/2+\theta}$、$|f|_{v_2}\le e^{t/2-\theta}$。由 $\log|f|_{v_1}=\tfrac n2+s$、$\log|f|_{v_2}=\tfrac n2-s$，两式即 $s-\theta\le\tfrac{t-n}2$ 与 $-(s-\theta)\le\tfrac{t-n}2$。单位的作用：$|\varepsilon|_{v_1}/|\varepsilon|_{v_2}=\varepsilon^2$ 给 $s(\varepsilon f)=s(f)+R$。$\square$

---

## 3. 阈值的上下界

> **命题 B3（上界，Minkowski）** `THM`。$\gamma_K\le\tfrac12\log d$。
>
> *证明.* Minkowski 嵌入 $\iota(f)=(\sigma_1f,\sigma_2f)$ 把 $\mathcal O_K$ 送成 $\mathbb R^2$ 中余体积 $\sqrt d$ 的格。方盒 $B=\{|x_1|\le e^{t/2+\theta},|x_2|\le e^{t/2-\theta}\}$ 对称凸，体积 $4e^t$。Minkowski 定理：$\mathrm{vol}\,B>2^2\sqrt d$ 时 $B$ 含非零格点。故 $e^t>\sqrt d$ 即足，**且与 $\theta$ 无关**。$\square$

> **命题 B4a（下界，完全初等）** `THM`。$\gamma_K\,e^{\gamma_K}\ge R_K$，即 $\gamma_K\ge W(R_K)=\log R_K-\log\log R_K+o(1)$（$W$ 为 Lambert 函数）。
>
> *证明.* 令 $A(u):=\#\{\mathfrak a\ne0:N\mathfrak a\le u\}$。由命题 B2，$t$ 处被覆盖的总弧长至多
> $$\sum_{N\mathfrak a\le e^t}(t-\log N\mathfrak a)=\int_{1^-}^{e^t}(t-\log u)\,dA(u)=\Bigl[A(u)(t-\log u)\Bigr]_{1^-}^{e^t}+\int_1^{e^t}\frac{A(u)}u\,du=\int_1^{e^t}\frac{A(u)}u\,du,$$
> 两端边界项皆为零。二次域中范数 $m$ 的理想个数为 $a_m=\sum_{k\mid m}\chi_d(k)\le d(m)$（除数函数），故 $A(u)\le\sum_{m\le u}d(m)\le u(\log u+1)$，于是总弧长 $\le\int_1^{e^t}(\log u+1)du=\bigl[u\log u\bigr]_1^{e^t}=t\,e^t$。要覆盖周长为 $R$ 的圆周必须 $t\,e^t\ge R$。$\square$

> **命题 B4b（下界，锐化）** `THM`（含不可有效化的 $o(1)$）。设 $h_K=1$。则
> $$\gamma_K\ \ge\ \tfrac12\log d-\log2-o(1)\qquad(d\to\infty).$$

**`B-EFFECTIVITY-REAL-QUADRATIC-LOWER` `THM`**（$d_0(\delta)$ 不可有效化）。对每个 $\delta\in(0,1)$ 存在 $d_0(\delta)$，使判别式 $d=d_K\ge d_0(\delta)$、类数 $h_K=1$ 的每个实二次域 $K$ 满足
$$\gamma_K\ \ge\ \tfrac12\log d-\log2+\log(1-\delta).$$
与 `B-EFFECTIVITY-REAL-QUADRATIC` 的上界 (B3) 合起来：$-\log2-o(1)\le\gamma_K-\tfrac12\log d\le0$。

这是 `route-b/legacy/attempts/geometry/real-quadratic-refuted.md` 命题 B4b 的结论；那里的证明代入 $A(u)=\rho u+O(\sqrt u)$，隐含常数依赖 $d$，不成立（该文件横幅中的更正）。本文件按 `history/audit_thirty-sources/revision/verification-report.md` §4.3 给出的思路补出证明，弧覆盖一步照用命题 B2。

### HYP

- **(H1)** $K$ 为实二次域，$h_K=1$，判别式 $d>1$，基本单位 $\varepsilon_K>1$，调节子 $R=\log\varepsilon_K$（下文的 $\varepsilon$ 只记 Burgess 与 Siegel 的指数）；Arakelov 除子、$H^0(D)$ 与 $\gamma_K$ 的定义同 `B-EFFECTIVITY-REAL-QUADRATIC` 的 hyp。
- **(H2)** `B-EFFECTIVITY-REAL-QUADRATIC` 的 (B1)(B2)：次数为 $t$ 的类 $(t,\theta)$ 含有效除子当且仅当 $\theta\in\bigcup_{N\mathfrak a\le e^t}I_{\mathfrak a}(t)\subset\mathbb R/R\mathbb Z$，弧 $I_{\mathfrak a}(t)$ 长 $t-\log N\mathfrak a$；以及 (B4a) 证明中的恒等式：总弧长 $\mathcal L(t):=\sum_{N\mathfrak a\le e^t}(t-\log N\mathfrak a)=\int_1^{e^t}A(u)\,u^{-1}du$，$A(u)=\#\{\mathfrak a\ne0:N\mathfrak a\le u\}$（$t\ge0$）。
- **(H3)** `CLASSIC-QuadraticZetaFactor`：$\chi=\chi_d$ 是模 $d$ 的实本原特征，范数为 $m$ 的整理想个数 $a_m=\sum_{k\mid m}\chi(k)$，故 $A(u)=\sum_{k\ell\le u}\chi(k)$。
- **(H4)** `CLASSIC-QuadraticClassNumberFormula`：$L(1,\chi_d)=2h_KR/\sqrt d$；这里 $h_K=1$，$L(1,\chi)=2R/\sqrt d$。
- **(H5)** `CLASSIC-BurgessBound`（$r=2$，对任意模成立）：对每个 $\varepsilon>0$ 有 $C_\varepsilon$，使模 $q>1$ 的本原特征 $\chi$ 满足 $\bigl\lvert\sum_{M<n\le M+H}\chi(n)\bigr\rvert\le C_\varepsilon H^{1/2}q^{3/16+\varepsilon}$（一切整数 $M$ 与 $H\ge1$）。
- **(H6)** `CLASSIC-SiegelL1Bound`：对每个 $\varepsilon>0$ 有（不可有效计算的）$c(\varepsilon)>0$，使模 $q$ 的实本原特征 $\chi$ 满足 $L(1,\chi)\ge c(\varepsilon)q^{-\varepsilon}$。

### DEP

| 记录或清单项 | 状态 | 用于 |
|---|---|---|
| `B-EFFECTIVITY-REAL-QUADRATIC` | `THM` | (H2)：弧覆盖判据与弧长恒等式 |
| `CLASSIC-QuadraticZetaFactor` | 承认的经典结果 | §2 的 $A(u)$ |
| `CLASSIC-QuadraticClassNumberFormula`、`CLASSIC-BurgessBound`、`CLASSIC-SiegelL1Bound` | 承认的经典结果（本文件入单，`sources/audit_thirty/README.md` §C.1） | 引理 2、定理 |

**非 `THM` 输入**：无。外部定理三条按 `L-NOREG` 入单：陈述只涉及 Dirichlet 特征、$L(1,\chi)$ 与二次域，都是一般数学对象，有教科书证明。Pólya–Vinogradov 界不够：它在 $u\approx\sqrt d$ 处给 $\lvert S\rvert\ll\sqrt d\log d$，而主项只有 $\rho u\asymp R\gg_\varepsilon d^{1/2-\varepsilon}$。

---

## 1. 覆盖论证

> **引理 1** `THM`。若 $t\ge0$ 且 $\mathcal L(t)<R$，则 $\gamma_K\ge t$。

*证明.* 由 (H2)，次数为 $t$ 的类 $(t,\theta)$ 含有效除子当且仅当 $\theta$ 落在有限个弧 $I_{\mathfrak a}(t)$ 之并中；这些弧的总长 $\mathcal L(t)<R$，故其并的测度小于圆周长 $R$，有 $\theta$ 不被覆盖，即有次数为 $t$ 的除子 $D$ 使 $H^0(D)=\{0\}$。$\gamma_K=\inf\{t':\deg D\ge t'\Rightarrow H^0(D)\ne\{0\}\}$ 中的集合向上封闭且不含 $t$，也就不含任何 $t'\le t$，所以 $\gamma_K\ge t$。$\square$

---

## 2. 理想计数的误差

记 $S(v)=\sum_{1\le n\le v}\chi(n)$（$v<1$ 时为 $0$），$T(y)=\sum_{k>y}\chi(k)/k$，$\Delta(u)=A(u)-L(1,\chi)u$。下文 $\varepsilon\in(0,\tfrac1{48})$ 固定，$C=C_\varepsilon$ 是 (H5) 的常数。

> **引理 2** `THM`。(a) $\lvert S(v)\rvert\le Cv^{1/2}d^{3/16+\varepsilon}$（$1\le v$）；$\lvert S(v)\rvert\le Cd^{11/16+\varepsilon}$（一切 $v$）。
> (b) $\lvert T(y)\rvert\le3Cd^{3/16+\varepsilon}y^{-1/2}+Cd^{-5/16+\varepsilon}$（$1\le y\le d$）。
> (c) 对 $1\le y\le u\le d$：$\lvert\Delta(u)\rvert\le y+6Cd^{3/16+\varepsilon}uy^{-1/2}+Cd^{-5/16+\varepsilon}u$。
> (d) $d^{3/8}\le u\le d$ 时 $\lvert\Delta(u)\rvert\le(1+6Cd^{\varepsilon})u^{2/3}d^{1/8}+Cd^{-5/16+\varepsilon}u$；$1\le u<d^{3/8}$ 时 $\lvert\Delta(u)\rvert\le u(2\log d+4)$。

*证明.* (a) 第一式是 (H5)（$M=0$，$H=\lfloor v\rfloor\le v$）。$\chi$ 以 $d$ 为周期且非主，一个周期上的和为 $0$，故 $S(v)=S(v-d\lfloor v/d\rfloor)$，$\lvert S(v)\rvert\le\max_{1\le w\le d}\lvert S(w)\rvert\le Cd^{1/2+3/16+\varepsilon}$。

(b) 分部求和（$S$ 有界，$X\to\infty$ 时 $S(X)/X\to0$）：$T(y)=-S(y)/y+\int_y^\infty S(v)v^{-2}dv$。用 (a)：$\lvert S(y)\rvert/y\le Cd^{3/16+\varepsilon}y^{-1/2}$；$\int_y^d\lvert S\rvert v^{-2}dv\le Cd^{3/16+\varepsilon}\int_y^\infty v^{-3/2}dv=2Cd^{3/16+\varepsilon}y^{-1/2}$；$\int_d^\infty\lvert S\rvert v^{-2}dv\le Cd^{11/16+\varepsilon}d^{-1}$。

(c) 双曲线法：$y\in[1,u]$，$z=u/y$。满足 $k\ell\le u$ 的正整数对中，$k\le y$ 或 $\ell\le z$（否则 $k\ell>yz=u$），而 $k\le y$、$\ell\le z$ 的对都满足 $k\ell\le u$，故
$$A(u)=\sum_{k\le y}\chi(k)\Big\lfloor\frac uk\Big\rfloor+\sum_{\ell\le z}S\Big(\frac u\ell\Big)-S(y)\lfloor z\rfloor .$$
第一项 $=u\sum_{k\le y}\chi(k)/k-\sum_{k\le y}\chi(k)\{u/k\}=u\bigl(L(1,\chi)-T(y)\bigr)-\vartheta y$，$\lvert\vartheta\rvert\le1$。第二项：$u/\ell\le u\le d$，由 (a)，$\le Cd^{3/16+\varepsilon}u^{1/2}\sum_{\ell\le z}\ell^{-1/2}\le2Cd^{3/16+\varepsilon}u^{1/2}z^{1/2}=2Cd^{3/16+\varepsilon}uy^{-1/2}$。第三项 $\le Cy^{1/2}d^{3/16+\varepsilon}\cdot u/y$。合起来用 (b)。

(d) 第一式：取 $y=u^{2/3}d^{1/8}$（$u\ge d^{3/8}$ 保证 $y\le u$），则 $d^{3/16}uy^{-1/2}=u^{2/3}d^{1/8}$。第二式：$\lvert\Delta(u)\rvert\le A(u)+L(1,\chi)u$；$A(u)\le u(\log u+1)$（(B4a) 的证明：$a_m\le\tau(m)$）；$L(1,\chi)=\sum_{n\le d}\chi(n)/n+T(d)\le1+\log d+2\max_v\lvert S(v)\rvert/d\le\log d+3$（由 (b) 的分部求和与 $\lvert S\rvert\le d$）。$\square$

> **推论 2.1** `THM`。对 $1\le X\le\sqrt d$：
> $$\int_1^X\frac{\lvert\Delta(u)\rvert}u\,du\ \le\ F_\varepsilon(d):=(2\log d+4)\,d^{3/8}+\tfrac32(1+6Cd^{\varepsilon})\,d^{11/24}+Cd^{3/16+\varepsilon}.$$

*证明.* 由引理 2(d)，$[1,\min(X,d^{3/8})]$ 上被积函数 $\le2\log d+4$；$[d^{3/8},X]$ 上被积函数 $\le(1+6Cd^{\varepsilon})u^{-1/3}d^{1/8}+Cd^{-5/16+\varepsilon}$，积分 $\le\tfrac32(1+6Cd^{\varepsilon})X^{2/3}d^{1/8}+Cd^{-5/16+\varepsilon}X$，再用 $X\le d^{1/2}$。$\square$

**注 2.2.** 取固定的 $y=d^{15/32}$ 也可以：引理 2(c) 给 $\lvert\Delta(u)\rvert\le d^{15/32}+6Cd^{-3/64+\varepsilon}u+Cd^{-5/16+\varepsilon}u$（$u\ge y$），积分 $\ll_\varepsilon d^{15/32+\varepsilon}$，与主项之比 $\ll d^{-1/32+2\varepsilon}$。上面随 $u$ 变的取法给 $d^{11/24+\varepsilon}$，略好；两者都只用到 $r=2$ 的 Burgess 界。

---

## 3. 定理的证明

> **定理** `THM`（即 `B-EFFECTIVITY-REAL-QUADRATIC-LOWER`）。对每个 $\delta\in(0,1)$ 存在 $d_0(\delta)$，使 $d\ge d_0(\delta)$、$h_K=1$ 的实二次域满足 $\gamma_K\ge\tfrac12\log d-\log2+\log(1-\delta)$。$d_0(\delta)$ 不可有效化。

*证明.* 取 $\varepsilon=\tfrac1{100}$。由 (H4)(H6)，$R=\tfrac{\sqrt d}2L(1,\chi)\ge\tfrac{c(\varepsilon)}2d^{1/2-\varepsilon}$。令 $X=e^t=\tfrac{1-\delta}2\sqrt d$（$d$ 大时 $1\le X\le\sqrt d$）。由 (H2) 与 (H4)，
$$\mathcal L(t)=\int_1^X\frac{A(u)}u\,du=L(1,\chi)(X-1)+\int_1^X\frac{\Delta(u)}u\,du\le(1-\delta)R+F_\varepsilon(d).$$
由推论 2.1，$F_\varepsilon(d)/R\le\tfrac2{c(\varepsilon)}d^{-1/2+\varepsilon}F_\varepsilon(d)=O\bigl(d^{11/24+2\varepsilon-1/2}\log d\bigr)=O\bigl(d^{-1/24+2\varepsilon}\log d\bigr)\to0$。故有 $d_0(\delta)$ 使 $d\ge d_0(\delta)$ 时 $F_\varepsilon(d)<\delta R$，于是 $\mathcal L(t)<R$，由引理 1，$\gamma_K\ge t=\tfrac12\log d-\log2+\log(1-\delta)$。$C_\varepsilon$ 可有效计算，$c(\varepsilon)$ 不能（Siegel），所以 $d_0(\delta)$ 不可有效化。$\square$

**附件原证明失效之处**：附件 B4b 用 $A(u)=\rho u+O(\sqrt u)$，把 $O(\sqrt u)$ 当作与 $d$ 无关。实际上 $\sup_u\lvert A(u)-\rho u\rvert/\sqrt u$ 随 $L(1,\chi_d)$ 增大（核验报告 §4.3 对 $52$ 个域的实测在 $0.60$ 到 $9.51$ 之间，`NUM`），在 $u\approx\sqrt d$ 处不能当作 $O(d^{1/4})$。上面的引理 2 给出关于 $d$ 一致的误差：主项是 $L(1,\chi)u$，误差中只有 $d$ 的显式幂与可有效计算的 $C_\varepsilon$。

---

## 4. 未做与读法

- **一般类数**：附件 §6 称以 $h_KR_K$ 代 $R_K$ 即可照搬；$h_K>1$ 时 $\overline{\mathrm{Pic}}^0$ 有 $h_K$ 个分支，弧族按理想类分组，需逐类计数 $A_{\mathcal C}(u)$（要用到类群特征的 $L$ 函数），本文件不做。
- **更强的形式**：附件 §4 的表中 $\gamma_K/(\tfrac12\log d)$ 最大为 $0.998$，暗示 $\gamma_K=\tfrac12\log d-o(1)$；上面的论证只给 $-\log2-o(1)$，因为它只比较总弧长与周长，不计弧的重叠。未证。
- **有效性**：类数为 $1$ 的实二次域是否有无穷多个未知；本定理写成「对每个 $\delta$ 存在 $d_0(\delta)$」，对有限多个域空洞地成立。$d_0(\delta)$ 的不可有效性只来自 Siegel 定理。
- **读法**（不属断言）：推论 B5 的双侧式 $\gamma_K=\tfrac12\log d_K+O(1)=\tfrac12\deg\kappa_K+O(1)$ 由此成立，下界一侧不可有效化；本文不从阈值有限这一事实推断其与零点资料之间不存在其他联系。
