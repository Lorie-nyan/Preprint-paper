---
rev: 18
route: A
area: semilocal
records: [A-PRECURSIVE-FINITE-FREQUENCIES, UNVER-PRECURSIVE-FINITE-FREQUENCIES, A-NO-PRECURSIVE-COND]
supersedes: []
outcome: ADVANCE
summary: P-递归序列的振荡频率有限（`A-PRECURSIVE-FINITE-FREQUENCIES`）：$u_nn^{-\beta}$ 的 Fourier–Bohr 系数若在 $\Omega$ 处存在且非零，则 $e^{i\Omega}$ 是递推首项系数的特征多项式的根，频率模 $2\pi$ 至多 $d$ 个；证明只用初等工具，不经 Birkhoff–Trjitzinsky 型渐近；结清 `UNVER-PRECURSIVE-FINITE-FREQUENCIES`，`A-NO-PRECURSIVE-COND` 余下共振律与支撑无穷的前提。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：P-递归序列的非零 Fourier–Bohr 系数只能位于特征多项式单位圆根处；一般 beta 的生成函数／Abel／非奇点有界性自足证明；由共振频率无限性排除 P-递归的准确条件 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# P-递归序列的振荡频率有限：$u_nn^{-\beta}$ 的非零 Fourier–Bohr 系数只出现在递推特征多项式的单位圆根处

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 18，其中的状态标注与此不同时以此为准）
>
> - `A-PRECURSIVE-FINITE-FREQUENCIES` `THM`
> - `UNVER-PRECURSIVE-FINITE-FREQUENCIES` `CLOSED`，由 `A-PRECURSIVE-FINITE-FREQUENCIES` 结清
> - `A-NO-PRECURSIVE-COND` `THM-COND`；前提 `A-JACOBI-RESONANCE` `CONJ`、`UNVER-RESONANCE-SUPPORT-INFINITE` `OPEN`

**用途**。在语料内证明 `UNVER-PRECURSIVE-FINITE-FREQUENCIES` 的陈述并结清它；它是 `route-a/legacy/attempts/semilocal/no-pearson-closure.md` 定理 C（`A-NO-PRECURSIVE-COND`）的证明所需的一步。证明按 ⑭-1 复核的首选做法（`history/audit_thirty-sources/revision/p7-review/p7-review-14-1-ln1.md` P7R14-1-07）与 ⑬-4 复核的六步证明（`history/audit_thirty-sources/revision/p7-review/p7-review-13-2-4-math.md` §2.4）写出，有两处改动：Abel 型引理只与 $\Phi(r)=\sum_{n\ge1}n^\beta r^n$ 比较，不用 $\Gamma$ 函数；单位圆上非奇点处的有界性用沿半径的能量估计（一阶线性方程组 $Y'=BY$ 的 $\lvert Y\rvert^2$ 估计）代替解析延拓，不用线性解析常微分方程的局部存在定理。所用的都是初等工具，不经 Birkhoff–Trjitzinsky 或 Wimp–Zeilberger 的一般渐近理论。证明另给出频率的显式位置：$e^{i\Omega}$ 必是递推首项系数的特征多项式 $\chi$ 的根，频率模 $2\pi$ 至多 $d$ 个（$d$ 为递推的阶）。

## CLAIM

> **定理 1（`A-PRECURSIVE-FINITE-FREQUENCIES` `THM`）.** 设 $(u_n)_{n\ge0}$ 是复数列，$c_0,\dots,c_d\in\mathbb C[n]$ 不全为零，$n_0\ge0$，并且对一切 $n\ge n_0$
> $$\sum_{i=0}^{d}c_i(n)\,u_{n+i}=0$$
> （$u$ 是 P-递归的）。记 $r:=\max_i\deg c_i$，$\ell_i$ 为 $c_i$ 中 $n^r$ 的系数（$\deg c_i<r$ 时 $\ell_i=0$），
> $$\chi(y):=\sum_{i=0}^{d}\ell_i\,y^{i}\qquad(\chi\not\equiv0,\ \deg\chi\le d).$$
> 设 $\beta\in\mathbb R$，$\Omega\in\mathbb R$，并设
> $$c_\Omega:=\lim_{N\to\infty}\frac1N\sum_{n=1}^{N}u_n\,n^{-\beta}e^{-in\Omega}$$
> 存在且不为零。则 $\chi(e^{i\Omega})=0$。于是对每个 $\beta$，使 $c_\Omega$ 存在且不为零的 $\Omega$ 模 $2\pi$ 至多 $d$ 个；特别地，在 $(0,\pi)$ 中只有有限个。

$\chi$ 是递推除以 $n^r$ 之后的极限常系数递推 $\sum_i\ell_iu_{n+i}=0$ 的特征多项式。定理不断言 $c_\Omega$ 存在；存在性要由别处给出（在 `A-NO-PRECURSIVE-COND` 中由共振律给出，§6）。

> **推论 1.1（`A-NO-PRECURSIVE-COND` 所用的情形）.** 对 P-递归的 $u$，$u_nn^{-3/2}$ 的 Fourier–Bohr 系数（存在时）只在有限个 $\Omega\in(0,\pi)$ 处不为零。这就是 `UNVER-PRECURSIVE-FINITE-FREQUENCIES` 在 $\beta=\frac32$ 时的陈述；定理 1 对一切 $\beta\in\mathbb R$ 给出该缺口的陈述。

## HYP

- 背景（初等）：Abel 分部求和；中值定理；幂级数在收敛圆盘内绝对收敛、可逐项求导、可与多项式相乘并重排；闭区间上的连续函数有界；导数处处 $\le0$ 的实函数不增；非零多项式只有有限个零点。
- 没有外部定理，也没有以记录 ID 点名的前提。

## DEP

`A-PRECURSIVE-FINITE-FREQUENCIES`：无输入记录。结清 `UNVER-PRECURSIVE-FINITE-FREQUENCIES`；使用者 `A-NO-PRECURSIVE-COND`。

---

## 1. 两步化归

**1.1 收敛半径。** 设有某个 $\Omega_0$ 使 $c_{\Omega_0}$ 存在。记 $S_N:=\sum_{n=1}^{N}u_nn^{-\beta}e^{-in\Omega_0}=c_{\Omega_0}N+o(N)$，则
$$u_NN^{-\beta}e^{-iN\Omega_0}=S_N-S_{N-1}=o(N),\qquad\text{即}\quad u_n=o(n^{1+\beta}).$$
所以 $U(z):=\sum_{n\ge0}u_nz^n$ 的收敛半径 $\ge1$。（没有这样的 $\Omega_0$ 时定理无事可证。）

**1.2 不妨 $\beta>-1$。** 取整数 $m\ge0$ 使 $\beta+m>-1$，令 $u'_n:=n^mu_n$，$\beta':=\beta+m$。对 $n\ge1$，$u'_nn^{-\beta'}=u_nn^{-\beta}$，所以 $c_\Omega$ 不变。$u'$ 仍是 P-递归的：对 $n\ge\max(n_0,1)$ 有 $n+i\ge1$，把 $u_{n+i}=(n+i)^{-m}u'_{n+i}$ 代入递推并乘以 $\prod_{j=0}^{d}(n+j)^m$，得
$$\sum_{i=0}^{d}c'_i(n)\,u'_{n+i}=0,\qquad c'_i(n):=c_i(n)\prod_{j\ne i}(n+j)^m .$$
$\prod_{j\ne i}(n+j)^m$ 是首一的 $dm$ 次多项式，所以 $\deg c'_i=\deg c_i+dm$，$r'=r+dm$，$c'_i$ 中 $n^{r'}$ 的系数仍是 $\ell_i$：**$\chi$ 不变**。以下设 $\beta>-1$。

## 2. 引理 A（生成函数满足的微分方程）

**引理 A.** 设 $U$ 的收敛半径 $\ge1$。则在 $\lvert z\rvert<1$ 上
$$p_0(z)U^{(R)}(z)+p_1(z)U^{(R-1)}(z)+\dots+p_R(z)U(z)=0,\qquad p_j\in\mathbb C[z],$$
其中 $R\ge0$，且首项系数是
$$p_0(z)=z^{r}\sum_{i=0}^{d}\ell_i\,z^{d-i}=z^{r+d}\,\chi(1/z)\qquad(\not\equiv0).$$

*证.* 记 $\theta:=z\frac{d}{dz}$，$\partial:=\frac{d}{dz}$。对多项式 $c$ 与整数 $m\ge0$ 有 $c(\theta-i)z^m=c(m-i)z^m$。在 $\lvert z\rvert<1$ 上下面的级数都绝对收敛（$u_n$ 乘以 $n$ 的多项式后收敛半径仍 $\ge1$）。把递推乘以 $z^{n+d}$ 对 $n\ge n_0$ 求和，对每个 $i$ 令 $m=n+i$：
$$0=\sum_{i=0}^{d}z^{d-i}\sum_{m\ge n_0+i}c_i(m-i)u_mz^m=\sum_{i=0}^{d}z^{d-i}\Bigl(c_i(\theta-i)U-\sum_{m<n_0+i}c_i(m-i)u_mz^m\Bigr).$$
所以 $LU=P$，其中 $L:=\sum_iz^{d-i}c_i(\theta-i)$，$P(z):=\sum_iz^{d-i}\sum_{m<n_0+i}c_i(m-i)u_mz^m$ 是多项式。

由 $\theta(z^j\partial^j)=jz^j\partial^j+z^{j+1}\partial^{j+1}$ 归纳得 $\theta^k=z^k\partial^k+\sum_{j<k}s_{k,j}z^j\partial^j$（$s_{k,j}$ 为常数），于是 $(\theta-i)^k$ 的 $\partial$-阶为 $k$、首项系数为 $z^k$；$c_i(\theta-i)$ 的 $\partial$-阶为 $\deg c_i$，$\deg c_i=r$ 时首项系数为 $\ell_iz^r$。故 $L=\sum_{j=0}^{r}a_j(z)\partial^j$，$a_r(z)=z^r\sum_i\ell_iz^{d-i}$；$\ell_i$ 不全为零且单项式 $z^{d-i}$ 两两不同，所以 $a_r\not\equiv0$。

令 $k:=\deg P+1$（$P\equiv0$ 时 $k:=0$），对 $LU=P$ 求导 $k$ 次：$\partial^kP=0$。由 Leibniz 公式 $\partial^k(a_j\partial^jU)=\sum_{l=0}^{k}\binom kl a_j^{(l)}\partial^{j+k-l}U$，阶为 $r+k$ 的项只有 $a_r\partial^{r+k}U$。取 $R:=r+k$，$p_0:=a_r$。$\square$

## 3. 引理 B（Abel 型）

**引理 B.** 设 $\beta>-1$，$(w_n)_{n\ge1}$ 是复数列，$S_N:=\sum_{n=1}^{N}w_n=cN+o(N)$。对 $0<r<1$ 令
$$\Phi(r):=\sum_{n\ge1}n^\beta r^n,\qquad F(r):=\sum_{n\ge1}n^\beta w_nr^n$$
（$\lvert w_n\rvert\le\lvert S_n\rvert+\lvert S_{n-1}\rvert=O(n)$，两级数都绝对收敛）。则当 $r\to1^-$ 时 $\Phi(r)\to+\infty$，且 $F(r)=c\,\Phi(r)+o(\Phi(r))$。特别地，$c\ne0$ 时 $\lvert F(r)\rvert\to\infty$。

*证.* (a) 对每个 $M$，$\liminf_{r\to1^-}\Phi(r)\ge\sum_{n\le M}n^\beta$；$\beta>-1$ 时 $\sum_nn^\beta=\infty$，所以 $\Phi(r)\to+\infty$。

(b) 记 $\varphi(n):=n^\beta r^n$，$\Delta_n:=\varphi(n)-\varphi(n+1)$。Abel 分部求和：
$$\sum_{n=1}^{M}n^\beta w_nr^n=\sum_{n=1}^{M}S_n\Delta_n+S_M\varphi(M+1),$$
$S_M=O(M)$ 而 $\varphi(M+1)$ 按 $r^M$ 衰减，令 $M\to\infty$ 得 $F(r)=\sum_{n\ge1}S_n\Delta_n$。取 $w_n\equiv1$（$S_n=n$）得 $\Phi(r)=\sum_{n\ge1}n\Delta_n$。所以
$$F(r)-c\,\Phi(r)=\sum_{n\ge1}e_n\Delta_n,\qquad e_n:=S_n-cn=o(n).$$

(c) 存在只依赖 $\beta$ 的常数 $C_\beta$，使 $\sum_{n\ge1}n\lvert\Delta_n\rvert\le C_\beta\Phi(r)$。写 $\Delta_n=(n^\beta-(n+1)^\beta)r^n+(n+1)^\beta r^n(1-r)$。由中值定理 $\lvert n^\beta-(n+1)^\beta\rvert=\lvert\beta\rvert\xi^{\beta-1}$（$n<\xi<n+1\le2n$），$\xi^{\beta-1}\le2^{\lvert\beta-1\rvert}n^{\beta-1}$，故第一部分对 $\sum n\lvert\cdot\rvert$ 的贡献 $\le\lvert\beta\rvert2^{\lvert\beta-1\rvert}\Phi(r)$。第二部分：$(n+1)^\beta\le2^{\max(\beta,0)}n^\beta$，而
$$(1-r)\sum_{n\ge1}n^{\beta+1}r^n=\sum_{n\ge1}\bigl(n^{\beta+1}-(n-1)^{\beta+1}\bigr)r^n$$
（逐项相减；$0^{\beta+1}=0$ 因 $\beta+1>0$）。由中值定理 $n^{\beta+1}-(n-1)^{\beta+1}=(\beta+1)\eta^\beta$（$n-1<\eta<n$）：$\beta\ge0$ 时 $\le(\beta+1)n^\beta$；$-1<\beta<0$、$n\ge2$ 时 $\le(\beta+1)(n-1)^\beta\le(\beta+1)2^{-\beta}n^\beta$；$n=1$ 时该差为 $1=n^\beta$。所以第二部分的贡献 $\le2^{\max(\beta,0)}\max(1,(\beta+1)2^{\lvert\beta\rvert})\,\Phi(r)$。

(d) 给定 $\varepsilon>0$，取 $N_\varepsilon$ 使 $n>N_\varepsilon$ 时 $\lvert e_n\rvert\le\varepsilon n$。则
$$\lvert F(r)-c\,\Phi(r)\rvert\le\sum_{n\le N_\varepsilon}\lvert e_n\rvert\,\lvert\Delta_n\rvert+\varepsilon C_\beta\Phi(r),$$
右边第一项是有限和，每项 $\le\lvert e_n\rvert(n^\beta+(n+1)^\beta)$，与 $r$ 无关。除以 $\Phi(r)\to\infty$：$\limsup_{r\to1^-}\lvert F-c\Phi\rvert/\Phi\le\varepsilon C_\beta$。$\varepsilon$ 任意。$\square$

## 4. 引理 C（单位圆上的非奇点处沿半径有界）

**引理 C.** 在引理 A 的设定下，设 $\lvert z_0\rvert=1$，$p_0(z_0)\ne0$。则 $\sup_{0\le t<1}\lvert U(tz_0)\rvert<\infty$。

*证.* $R=0$ 时 $p_0U=0$ 于单位圆盘，$p_0\not\equiv0$，$U\equiv0$。设 $R\ge1$。$p_0$ 只有有限个零点且 $p_0(z_0)\ne0$，故有 $\delta\in(0,1)$ 使 $p_0(tz_0)\ne0$ 对 $t\in[1-\delta,1]$ 成立。对 $t\in[1-\delta,1)$ 令
$$Y(t):=\bigl(U(tz_0),U'(tz_0),\dots,U^{(R-1)}(tz_0)\bigr)\in\mathbb C^{R}.$$
$U$ 在开单位圆盘内全纯，$Y$ 在 $[1-\delta,1)$ 上连续可微，且由引理 A 的方程 $Y'(t)=z_0A(tz_0)Y(t)$，其中 $A(z)$ 是伴随矩阵（第 $j$ 行为第 $j+1$ 个单位行向量，$j<R$；末行为 $(-p_R/p_0,\dots,-p_1/p_0)$）。$A(tz_0)$ 在闭区间 $[1-\delta,1]$ 上连续，算子范数 $\le M$。于是
$$\frac{d}{dt}\lvert Y(t)\rvert^2=2\,\mathrm{Re}\langle Y(t),Y'(t)\rangle\le2M\lvert Y(t)\rvert^2 ,$$
$e^{-2Mt}\lvert Y(t)\rvert^2$ 不增，$\lvert Y(t)\rvert\le e^{M\delta}\lvert Y(1-\delta)\rvert$（$1-\delta\le t<1$）。$t\in[0,1-\delta]$ 上 $\lvert U(tz_0)\rvert$ 由连续性有界。$\square$

## 5. 定理 1 的证明

设 $c_\Omega$ 存在且不为零。由 §1.1，$U$ 的收敛半径 $\ge1$；由 §1.2，不妨 $\beta>-1$，$\chi$ 不变。令 $w_n:=u_nn^{-\beta}e^{-in\Omega}$，则 $\sum_{n\le N}w_n=c_\Omega N+o(N)$，且
$$F(r)=\sum_{n\ge1}n^\beta w_nr^n=\sum_{n\ge1}u_n\bigl(re^{-i\Omega}\bigr)^n=U(re^{-i\Omega})-u_0 .$$
由引理 B，$\lvert U(re^{-i\Omega})\rvert\to\infty$（$r\to1^-$）。若 $p_0(e^{-i\Omega})\ne0$，引理 C（$z_0=e^{-i\Omega}$）给出 $U(re^{-i\Omega})$ 有界，矛盾。所以 $p_0(e^{-i\Omega})=0$，即 $e^{-i(r+d)\Omega}\chi(e^{i\Omega})=0$，$\chi(e^{i\Omega})=0$。$\chi\not\equiv0$，次数 $\le d$，至多 $d$ 个根；$\Omega\mapsto e^{i\Omega}$ 模 $2\pi$ 是单射。$\square$

**注 5.1（与 `route-a/legacy/attempts/semilocal/no-pearson-closure.md` 证明思路的对照）。** `route-a/legacy/attempts/semilocal/no-pearson-closure.md` 中定理 C 的证明经 P-递归序列的渐近展开：渐近式中带非常数次指数相位的项系数为零，常数相位的项只在有限个 $\arg\rho_j$ 处贡献。定理 1 不需要这两步：非零系数的位置直接由引理 B（系数非零 $\Rightarrow$ 生成函数沿半径无界）与引理 C（$p_0\ne0$ 处有界）定出，次指数相位项不必单独处理（§7 第 [2] 段的 Laguerre 例子有相位 $\cos(2\sqrt n-\frac\pi4)$，$\chi=(y-1)^2$，$\Omega\notin2\pi\mathbb Z$ 处的系数都为零）。

## 6. 推论 1.1 与 `A-NO-PRECURSIVE-COND`

推论 1.1 是定理 1 取 $\beta=\frac32$。在 `A-NO-PRECURSIVE-COND` 中的用法（该记录的前提 (H1)(H2) 与 `route-a/legacy/attempts/semilocal/no-pearson-closure.md` §6 相同；(H2) 按 `UNVER-RESONANCE-SUPPORT-INFINITE` 的写法，只要支撑无穷）：

1. 由 (H1)，$u_n:=(a^{\mathsf V}_n)^2=(n+\frac12)(n+1)+2a^\infty_nd_n+d_n^2=n^2+2n^{3/2}f(n)+O(n)$，故 $u_nn^{-3/2}=n^{1/2}+2f(n)+O(n^{-1/2})$。
2. $\Omega\in(0,\pi)$ 时 $\sum_{n\le N}n^{1/2}e^{-in\Omega}=O(N^{1/2})$：记 $E_n:=\sum_{k\le n}e^{-ik\Omega}$，$\lvert E_n\rvert\le1/\lvert\sin\frac\Omega2\rvert$，分部求和 $\sum_{n\le N}n^{1/2}e^{-in\Omega}=N^{1/2}E_N-\sum_{n<N}E_n\bigl((n+1)^{1/2}-n^{1/2}\bigr)$，绝对值 $\le2N^{1/2}/\lvert\sin\frac\Omega2\rvert$。$O(n^{-1/2})$ 项的 Cesàro 平均趋于 $0$。所以 $u_nn^{-3/2}$ 在 $\Omega\in(0,\pi)$ 处的 Fourier–Bohr 系数存在，等于 $2\hat f(\Omega)$；在 $\Omega_\gamma$ 处为 $C_\gamma e^{i\varphi_\gamma}$。
3. 由 (H2)，$C_\gamma\ne0$ 的 $\gamma>1$ 有无穷多个，对应的 $\Omega_\gamma=4\arctan\gamma-\pi\in(0,\pi)$ 两两不同。若 $u$ 是 P-递归的，由推论 1.1 非零系数只在有限个 $\Omega\in(0,\pi)$ 处出现，矛盾。所以 $u$ 不是 P-递归的。

定量地：阶为 $d$ 的递推至多承载模 $2\pi$ 的 $d$ 个频率。单素数 $\{p\}$ 的测得支撑只有 $\pm\Omega_p$（`A-CLOSURE-DEFECT`），定理 1 对它不给出矛盾；`route-a/legacy/attempts/semilocal/no-pearson-closure.md` §5 的有限盒子搜索仍是该情形的唯一依据（`NUM`）。

## 7. 数值核对（不是证明的一部分）

脚本 `route-a/legacy/attempts/semilocal/precursive-finite-frequencies--check.py`（双精度，约 6 秒），输出 `route-a/legacy/attempts/semilocal/precursive-finite-frequencies--check.out.txt`。

| 段 | 内容 | 结果 |
|---|---|---|
| [1] | $u_n=n^2P_n(\cos t_0)$，$t_0=1.1$，$\beta=\frac32$；$\chi(y)=1-2y\cos t_0+y^2$，根 $e^{\pm it_0}$ | $N=4\times10^5$：$c_{t_0}=0.410933-0.098562i$（经典渐近式给出的参照值 $0.410937-0.098561i$）；$\Omega=0.3,0.7,1.5,2.0,2.5,3.0$ 处 $\le3.8\times10^{-6}$，随 $N$ 下降 |
| [2] | $u_n=L_n(1)$（Laguerre），$\beta=-\frac14$；$\chi(y)=(y-1)^2$ | $\Omega=0.5,1,2,3$ 处 $\le1.1\times10^{-5}$（$N=4\times10^5$），随 $N$ 下降 |
| [3] | 引理 B 与引理 C 于 [1]：$F(r)/\Phi(r)$ 与 $\lvert U(re^{-2i})\rvert$ | $1-r=10^{-5}$：$F/\Phi=0.410936-0.098561i$；正则点 $\Omega=2$：$\lvert U(re^{-2i})\rvert=0.73027,0.73030,0.73030$（$1-r=10^{-3},10^{-4},10^{-5}$） |
| [4] | §1.2：$u_n\to n^mu_n$ 时 $\chi$ 不变（[1] 的递推取 $\cos t_0=\frac12$，有理数精确运算） | $m=0,1,2,3$ 的 $\chi$ 系数都是 $(1,-1,1)$ |

## 9. `L-NOREG` 判定

- 定理 1 的证明只用 HYP 所列的初等工具，没有具名外部定理，不入单、不立缺口。P-递归 $\Rightarrow$ 生成函数满足线性微分方程（引理 A）在本文中写出；Abel 型引理（引理 B）写出；单位圆上非奇点处的有界性（引理 C）用能量估计写出。
- Birkhoff–Trjitzinsky 与 Wimp–Zeilberger 的渐近理论不再被语料使用；它们的原证明是否完整（⑭-1 复核所引的检索摘要，未直读）与本文无关。
