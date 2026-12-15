---
rev: 10
route: A
area: limit
records: [A-ENDPOINT-NEGATIVE-DIP, A-ENDPOINT-SIGN-CONTROLS-ND-NUM, A-LOGLAP-CLOSED-FORM, A-LOGLAP-EIGENVECTOR-CA, A-LOGLAP-ENCLOSURE, A-ND-CERT-HORIZON, A-ND-CERT-TWO-ROUTES, A-ND-ENDPOINT-REDUCTION, A-ND-UNIVERSAL-WINDOW, A-P-CYCLIC-BOTTOM-NUM, UNVER-ENDPOINT-SIGN, UNVER-GALERKIN-RESIDUAL-UNIFORM, UNVER-LIT-CHENWETH-FORM, UNVER-LOGLAP-BOUNDARY-ASYMPTOTICS, UNVER-ND-NODAL-CERTIFICATE]
supersedes: []
outcome: ADVANCE
summary: 模型算子上的 (ND$_\infty$) 做成区间算术证书并证明这类证书有视界：$\mathcal L_1$ 在端点中心基下的矩阵元闭式（`A-LOGLAP-CLOSED-FORM`）；前三个偶本征值的包络、$\mu_2^{+}$ 单重与本征向量包络（`A-LOGLAP-ENCLOSURE`、`A-LOGLAP-EIGENVECTOR-CA`），(ND$_\infty$) 对 $\mathcal L_a$ 于 $\log\lambda^{2}\le31215$（`A-ND-UNIVERSAL-WINDOW`）；包络型证书的精确视界（`A-ND-CERT-HORIZON`）；(EP) $\Rightarrow$(ND$_\infty$) 对一切 $\lambda$（`A-ND-ENDPOINT-REDUCTION`，前提 `UNVER-ENDPOINT-SIGN`），跨视界的两条路（`A-ND-CERT-TWO-ROUTES`，另一条的缺口 `UNVER-GALERKIN-RESIDUAL-UNIFORM`）。辖域只对模型算子，不进 A1 的承重链。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：Si/Ci 闭式矩阵及 Hilbert 角块分解；模型前三偶谱、第二本征向量的严格包络与 e0 纠错复跑；Phi2(y)>0 到 y=7803.8、log(lambda^2)≤31215 的严格窗口；固定 Lp 范数精度的证书视界、精确 Ysharp 与端点符号归约；端点残差系数恒等式及两条跨视界路线的不同未证输入 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 普适端点证书：定理 5(iii) 的区间算术实现，与它的视界

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-ENDPOINT-NEGATIVE-DIP` `THM-COND`；前提 `UNVER-LOGLAP-POINTWISE-EQUATION` `OPEN`
> - `A-ENDPOINT-SIGN-CONTROLS-ND-NUM` `NUM`
> - `A-LOGLAP-CLOSED-FORM` `THM`
> - `A-LOGLAP-EIGENVECTOR-CA` `THM-CA`
> - `A-LOGLAP-ENCLOSURE` `THM-CA`
> - `A-ND-CERT-HORIZON` `THM`
> - `A-ND-CERT-TWO-ROUTES` `THM`
> - `A-ND-ENDPOINT-REDUCTION` `THM-COND`；前提 `UNVER-ENDPOINT-SIGN` `OPEN`
> - `A-ND-UNIVERSAL-WINDOW` `THM-CA`
> - `A-P-CYCLIC-BOTTOM-NUM` `NUM`
> - `UNVER-ENDPOINT-SIGN` `OPEN`
> - `UNVER-GALERKIN-RESIDUAL-UNIFORM` `OPEN`
> - `UNVER-LIT-CHENWETH-FORM` `CLOSED`，由 `A-LOGLAP-IDENTIFICATION`、`A-LOGLAP-CLOSED-FORM` 结清
> - `UNVER-LOGLAP-BOUNDARY-ASYMPTOTICS` `OPEN`
> - `UNVER-ND-NODAL-CERTIFICATE` `CLOSED`，由 `A-ND-UNIVERSAL-WINDOW` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §3.4 普适常数表与 §3 收敛表的 $N=3000$ 一行：包络按就近舍入印到十位（收敛表九位）小数，三个端点比证书所给的界紧一到两个末位单位：外舍后为 $\mu_1^{+}\in[-0.3440021706,-0.3440008727]$、$\mu_2^{+}\in[1.3637038862,1.3637058145]$、$\mu_3^{+}\in[1.9544502293,1.9544524617]$。原证书以松弛吸收的四项（$3\times3$ Ritz 块的特征值、$\lVert T-I\rVert_2$、$\lVert G_0\rVert_2$、`scipy` 的 $\psi,\psi'$）由 `route-a/legacy/attempts/finite/certificate-audit--loglap-slack.py` 在球算术中界住；$\mathrm{dist}\ge0.590744$、$\mu_2^{+}$ 单重与窗口部分不受影响（`route-a/legacy/attempts/finite/certificate-audit.md` §4）。
> - §6.1 定理 H 与 §8.2：定理 H 的证明只覆盖 $1\le p<\infty$（且 $\widetilde\varphi$ 依赖 $y$）；$p=\infty$ 与「一个固定的 $\widetilde\varphi$ 对一切大 $y$」两种加强要用 $\varphi_2^{(1)}(1^{-})=0$，这需要 $\varphi_2^{(1)}\in L^{\infty}$（Chen–Weth 定理 1.11 的前提），不在所持文献的陈述里（`A-ND-CERT-HORIZON` 只断言 $p<\infty$）。§8.2：构造性检验在 $y=8336.6$ 处看到最优扰动使判据失败（输出 §C3），$Y^{\sharp}=8315.6$ 是由 $\widetilde F$ 与 $\Gamma\varepsilon$ 算出的精确视界；两者是同一视界的公式值与网格读数，结论（$Y=7803.8<Y^{\sharp}$，证书未越界）不变。
> - §1.3(b) 与 §7.4 命题 7.4：命题 7.4 的证明在 $x_0$ 处逐点使用式 (1.1)，而逐点方程（连同 $\varphi_2^{(1)}\in L^{\infty}$）在语料内只有数值：残差随 $N$ 以 $1/N$ 衰减。「⟹ (1.1) 确立」应读作数值确认。`A-ENDPOINT-NEGATIVE-DIP` 因此是 `THM-COND`，前提 `UNVER-LOGLAP-POINTWISE-EQUATION`。
> - DEP 表中 `A-LOGLAP-ND-UNIVERSAL` 一行，以及 §5 开头的显示式 $\langle P_a,\varphi_2^{(a)}\rangle=4\sqrt a\,\Phi_2(a/2)$：系数应为 $2\sqrt a$：由 $\Phi_2(y)=\int_{-1}^{1}\cosh(ys)\varphi_2^{(1)}(s)ds$ 与 $\langle P_a,\varphi_2^{(a)}\rangle=a^{1/2}\int_{-1}^{1}2\cosh\frac{as}2\varphi_2^{(1)}(s)ds$ 得 $\langle P_a,\varphi_2^{(a)}\rangle=2\sqrt a\,\Phi_2(a/2)$，与 `A-LOGLAP-ND-UNIVERSAL` 的 (i) 一致（审计 F-17h）。正因子不影响符号与零点，判据 (5.1) 与定理的结论不变。`route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` 的定理 5(i) 写的是 $4a^{1/2}\int_0^1$，与本式一致，无误。
> - 正文（含表格与列表）中为下列记录所标的状态：这些记录的现行状态与正文所标不同，以此为准：`A-ND-REDUCTION-NODAL` `THM-COND`（正文写作 `THM`）。
> - `route-a/legacy/attempts/limit/universal-endpoint-certificate--matrix.py` 的 `build`（调用方传入 $b$、$D$ 时）：输入误差 $e_0$ 被写成 $10^{-16}$，而 `bD_float` 在 $N=3000$ 给出 $e_0=8.881\times10^{-16}$；按该函数自己的推导（逐元半径 $12e_0+8\varepsilon\max\lvert A\rvert$），矩阵层半径应为 $2.691\times10^{-14}$，证书用的是 $1.746\times10^{-14}$。以真 $e_0$ 重跑（`route-a/legacy/attempts/finite/certificate-audit--e0-rerun.py`，输出 `route-a/legacy/attempts/finite/certificate-audit--e0-rerun.out.txt`；两份证书脚本不改）：`A-LOGLAP-ENCLOSURE` 记录的六个端点、$\delta\ge0.590744$、交替余量，以及窗口部分（$\gamma_0>0$、$c_1>0$、$c_n<0$ 于 $2\le n\le16$、$[0,12]$ 上余量 $0.09637$、$Y=7803.8$、$Y_0$ 表）逐项仍成立。

> **一句话。** 把模型算子 $\mathcal L_1$ 的矩阵写成**闭式**之后，(ND$_\infty$) 的证书做成了：
> $\mu_1^{+},\mu_2^{+},\mu_3^{+}$ 有六位可验证包络，$\Phi_2(y)>0$ 在 $0\le y\le 7804$ 上**无条件证明**
> （即 (ND$_\infty$) 对 $\mathcal L_a$ 在 $\log\lambda^{2}\le3.12\times10^{4}$ 上成立）；
> 同时证明**对任何固定的范数精度 $\varepsilon$，包络型证书都有一个有限视界**（定理 H），并把该视界算成**精确**的
> $Y^{\sharp}=\sup\{y:\widetilde F>\Gamma\varepsilon\}=8.32\times10^{3}$——本文件的 $Y$ 只比它损失 $3.2\%$ 的有效精度。
> 要跨过视界只有两条路，而它们要的是**同一件东西**：$\varphi_2^{(1)}$ 在端点 $s=1$ 处的信息
> （逐点符号，或其 Fourier 部分和的 $N$-一致正下界）。
> 补上这一点符号（哪怕只在 $(0.95,1)$ 上），证书就把 **(ND$_\infty$) 对一切 $a>0$** 关掉（定理 E ＋ 推论 E.1）。
> 这**严格弱于**定理 5(iii) 的「恰变号一次」，且不再需要定理 3／推论 3.1。

---

## CLAIM

> 给定理 5(iii) 做区间算术证书：**一个固定函数（$\varphi_2^{(1)}$）、一个固定区间（$(-1,1)$）、与 $\lambda$ 完全无关**。

交付物分三层：

* **(C1)** 普适矩阵的**可验证包络**（标量层＋矩阵层）：$\mu_1^{+},\mu_2^{+},\mu_3^{+}$ 与谱隙的双侧界；
* **(C2)** **无条件窗口**：$\Phi_2(y)>0$ 对 $y\in[0,Y]$，$Y$ 显式且随截断线性增长；
* **(C3)** **端点归约**：把「对一切 $a>0$」的剩余内容压缩成一条**端点符号**陈述，并证明这条陈述**不可能**由任何范数包络推出（视界定理）。

## HYP

1. **(H1)** Chen–Weth 对数 Laplace 算子在 $d=1$ 的型恒等式，$c_1=1$、$\rho_1=-2\gamma$、符号 $\log t^{2}$。
   本文件 §1.3 用**实空间核表示**独立复算了 $14$ 个矩阵元（吻合 $\le4.7\times10^{-8}$），并给出 $\langle v_0,\mathcal L_1v_0\rangle=1-\gamma-\log2$ 的**手算**核对。⟹ `UNVER-LIT-CHENWETH-FORM` 的 $d=1$ 部分降级（见 §11.2）。
2. **(H2)** $\varphi_2^{(1)}\in L^{2}(-1,1)$，$\lVert\varphi_2^{(1)}\rVert_{2}=1$，$\mu_2^{+}$ 单重（本文件 §3.4 **证明**单重，不作假设）。
3. **(H3)** 浮点模型：IEEE-754 双精度，$u=2^{-53}$；主要用两条标准误差式——Higham 定理 3.5（矩阵–向量积）与定理 10.7（Cholesky）。**不使用 LAPACK 特征解的任何谱性质**：计算出的特征向量只当试验向量，判决性的不等式由可验证 Cholesky 与显式残差重新验证。
 ⚠️ **仍被显式松弛吸收（而非逐位界住）的量**：$3\times3$ Ritz 块的特征值与 $\lVert T-I\rVert_2$、$\lVert G_0\rVert_2$、以及 `scipy.special` 的 $\psi,\psi'$。它们在 $N=3000$ 时合计 $\lesssim1.2\times10^{-11}$，被 Cholesky 的余量 $\mathrm{bnd}\approx9\times10^{-8}$ 覆盖有余；但严格说它们是**假设**而不是定理，记在此处。

## DEP

| 依赖 | 状态 | 用在哪 |
|---|---|---|
| `A-LOGLAP-IDENTIFICATION`（定理 1：$A^{\circ}_\lambda=\mathcal L_a+B_\lambda$） | `THM` | §9 辖域声明（**不**用于主定理） |
| `A-LOGLAP-SCALING`（定理 2：$\mathcal L_a=U_a(\mathcal L_1-\log a)U_a^{*}$） | `THM` | §5：把 $a$ 全部消掉 |
| `A-LOGLAP-ND-UNIVERSAL`（定理 5(i)：$\langle P_a,\varphi_2^{(a)}\rangle=4\sqrt a\,\Phi_2(a/2)$） | `THM` | §5、§7 |
| `A-ND-REDUCTION-NODAL`（定理 4） | `THM` | §7 只用来做比较，不承重 |
| `A-LOGLAP-IS-TYPE52` | `THM` | §1.1 的基与型 (5.2) 结构 |
| Chen–Weth 型恒等式 | `THM-COND`＋本文件的独立核验 | (H1) |
| 对数 Laplace 算子的边界正则性（$\varphi\in C([-1,1])$、$\varphi(\pm1)=0$） | 文献，未逐行核 | 只用于定理 H 的 $p=\infty$ 附注；主线不用 |

⚠️ **不承重声明。** 本文件的一切结论都是关于**模型算子** $\mathcal L_a$ 的。真算子 $A^{\circ}_\lambda$ 与它差一个 $B_\lambda$，而 $\lVert B_\lambda\rVert$ **随 $a$ 增长**（定理 1 的常数含 $\frac{2a}{\pi}(K_2+1)$），所以**这些结论不转移到 A1 的承重链上**。§8.4 的控制对象核验给出了这句话的定量版本。

---

## 0. 结果一览

| 量 | 证书给出的值（$N=3000$） | 状态 |
|---|---|---|
| $\mu_1^{+}$ | $[-0.3440021706,\ -0.3440008728]$ | `THM-CA` |
| $\mu_2^{+}$ | $[\ \ 1.3637038862,\ \ \ 1.3637058144]$ | `THM-CA` |
| $\mu_3^{+}$ | $[\ \ 1.9544502295,\ \ \ 1.9544524617]$ | `THM-CA` |
| $\mathrm{dist}\bigl(\theta,\ \mathrm{spec}(\mathsf A^{+})\setminus\{\mu_2^{+}\}\bigr)$（$\theta$ 为 Rayleigh 商，$\mathsf A^{+}$ 为偶扇区） | $\ge0.590744$ | `THM-CA` |
| $\lVert\varphi_2^{(1)}-\widetilde\varphi\rVert_{2}$ | $\le\varepsilon=5.7529\times10^{-3}$ | `THM-CA` |
| $\gamma_0=\tfrac12\int_{-1}^{1}\varphi_2^{(1)}$ | $=0.1007369\pm\varepsilon/\sqrt2$，**$>0$** | `THM-CA` |
| $c_n<0$ | 对 $2\le n\le16$ | `THM-CA` |
| $\Phi_2(y)>0$ | 对一切 $y\in[0,\,7803.8]$ | `THM-CA` |
| ⟹ (ND$_\infty$) 对 $\mathcal L_a$ | $\log\lambda^{2}\le3.1215\times10^{4}$ | `THM-CA` |
| 端点归约的门槛 $Y_0$ | $\le172.63$（取 $s_0=0.95$） | `THM-CA` |
| **$Y/Y_0$** | $\mathbf{45.2}$ | ⟹ 推论 E.1 |
| 判据 (5.1) 在该 $\varepsilon$ 下的**精确**视界 $Y^{\sharp}$ | $8315.6$ | §6.2 |

**证书的效率**：$Y=7803.8$ 对 $Y^{\sharp}=8315.6$，即**在同一 $\varepsilon$ 下只损失 $3.2\%$ 的有效精度**（$\sqrt{Y^{\sharp}/Y}=1.032$）。判据本身已经用尽了 $L^{2}$ 球里的全部信息；再往前只能换信息，不能换手法。

---

## 1. 对象：闭式与两条独立核验

### 1.1 端点中心基与闭式 `THM`

在 $L^{2}(-1,1)$ 的偶扇区取**端点中心的**标准正交基

$$u_0(s)=\tfrac1{\sqrt2},\qquad u_n(s)=\cos\bigl(\pi n(1-s)\bigr)=(-1)^{n}\cos(\pi ns)\quad(n\ge1).$$

（等价地：令 $\psi(v):=\varphi(1-v)$，则 $\varphi$ 的系数就是 $\psi$ 的余弦系数——这正是 `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` §5.3 里 $c_n$ 的定义。）

> **定理 A**（闭式）`THM`　记 $\mathsf A_{nm}:=\langle u_n,\mathcal L_1u_m\rangle$。则
> $$\mathsf A_{00}=D(0),\qquad \mathsf A_{0j}=\sqrt2\,\frac{b_j}{j},\qquad \mathsf A_{ii}=D(i)+\frac{b_i}{i},$$
> $$\mathsf A_{ij}=\frac{b_i-b_j}{i-j}+\frac{b_i+b_j}{i+j}=\frac{2\,(i\,b_i-j\,b_j)}{i^{2}-j^{2}}\qquad(i\ne j,\ i,j\ge1),$$
> 其中
> $$\boxed{\,b_n=\frac{\mathrm{Si}(2\pi n)}{2\pi}\ (n\ge1),\quad b_0=0,\qquad D(n)=\log(\pi n)-\mathrm{Ci}(2\pi n)\ (n\ge1),\quad D(0)=1-\gamma-\log2.\,}$$

*证明.*（约定：$\tau_n$ 本身发散，下式一律按对称主值理解，只有 $\tau_n-\tau_m$ 与 $\tau_n+\tau_m$ 是收敛的组合；对主值求导用
$\mathrm{p.v.}\!\int_0^\infty\frac{\cos ax}{x^{2}-b^{2}}dx=-\frac{\pi}{2b}\sin ab$。）在 $\widetilde e_n(s)=2^{-1/2}e^{i\pi ns}$ 基下，由符号 $\log\lvert\xi\rvert$，

$$Q(n,m)=\frac1\pi\int_{\mathbb R}\log\lvert\xi\rvert\,\frac{\sin(\xi-\pi n)}{\xi-\pi n}\cdot\frac{\sin(\xi-\pi m)}{\xi-\pi m}\,d\xi
=(-1)^{n+m}\,\frac{\tau_n-\tau_m}{\pi(n-m)},$$

因为 $\sin(\xi-\pi n)=(-1)^{n}\sin\xi$，而 $\tau_n:=\frac1\pi\int\frac{\log\lvert\xi\rvert\sin^{2}\xi}{\xi-\pi n}d\xi$。换元 $\xi=u+\pi n$ 并用 $\frac{\sin^{2}u}{u}$ 为奇：

$$\tau_n=\frac1\pi\int_0^{\infty}\frac{\sin^{2}u}{u}\,\log\Bigl\lvert\frac{\pi n+u}{\pi n-u}\Bigr\rvert\,du .$$

因子 $(-1)^{n+m}$ 恰被端点中心基吸收，于是 $\mathsf A_{ij}=\frac{\tau_i-\tau_j}{\pi(i-j)}+\frac{\tau_i+\tau_j}{\pi(i+j)}$，即 $b_n=\tau_n/\pi$。对 $b$ 求导：$\partial_b\!\int_0^\infty\frac{\sin^2u}{u}\log\lvert\frac{b+u}{b-u}\rvert du=\frac{\pi\sin 2b}{2b}$，在 $b=0$ 取值 $0$，积分得 $\pi\,\tau(b)=\frac\pi2\mathrm{Si}(2b)$，故 $b_n=\tau_n/\pi=\frac{\mathrm{Si}(2\pi n)}{2\pi}$。对角线 $D(n)=\frac1\pi\int\frac{\sin^{2}u}{u^{2}}\log\lvert u+\pi n\rvert du$；其导数为 $\frac1b-\frac{\sin2b}{2b^{2}}$、初值 $1-\gamma-\log2$，积分得 $D(b)=\log b-\mathrm{Ci}(2b)+\frac{\sin2b}{2b}$，在 $b=\pi n$ 处 $\sin2b=0$。$\square$

**两条初等推论**（证书全程只用这两条结构信息）。用辅助函数

$$f(x)=\int_0^{\infty}\frac{e^{-xt}}{1+t^{2}}\,dt,\qquad g(x)=\int_0^{\infty}\frac{t\,e^{-xt}}{1+t^{2}}\,dt\qquad(x>0),$$

有 $\mathrm{Si}(2\pi n)=\frac\pi2-f(2\pi n)$、$\mathrm{Ci}(2\pi n)=-g(2\pi n)$，而 $f,g>0$ 且 $f(x)<\frac1x$、$g(x)<\frac1{x^{2}}$。于是

$$\textbf{(B1)}\quad b_n=\frac14-\beta_n,\qquad 0<\beta_n=\frac{f(2\pi n)}{2\pi}<\frac{c}{n},\qquad c:=\frac1{4\pi^{2}},\qquad \beta\ \text{严格递减（}\beta'=-g<0\text{）},$$
$$\textbf{(B2)}\quad D(n)>\log(\pi n),\qquad \lvert\beta'(t)\rvert=g(2\pi t)<\frac{c}{t^{2}} .$$

### 1.2 结构分解 `THM`

在 $i,j\ge1$ 上，由 (B1)，

$$\mathsf A_{ij}=\underbrace{\frac{1}{2(i+j)}}_{\frac12H_0}+E_{ij},\qquad
E_{ij}=\frac{\beta_j-\beta_i}{i-j}-\frac{\beta_i+\beta_j}{i+j}\ (i\ne j),\qquad E_{ii}=-\frac{\beta_i}{i},$$

其中 $H_0=\bigl(\frac1{i+j}\bigr)_{i,j\ge1}$ 是 $\{x^{i-1/2}\}$ 在 $L^{2}(0,1)$ 中的 Gram 矩阵，故 $H_0\succeq0$，且由 Hilbert 不等式 $\lVert H_0\rVert\le\pi$。**偶扇区拿到的是 $+\frac12H_0$**——这正是尾块下界 §3.1 好用的原因。

### 1.3 两条独立核验 `NUM`

**(a) 实空间（Chen–Weth 核）复算。** 对支在 $[-1,1]$ 的 $u,v$，

$$\langle u,\mathcal L_1v\rangle=\tfrac12\mathcal E(u,v),\quad
\mathcal E(u,v)=\tfrac12\!\!\iint\limits_{\lvert x-y\rvert\le1}\!\!\frac{\Delta u\,\Delta v}{\lvert x-y\rvert}
-\!\!\iint\limits_{\lvert x-y\rvert>1}\!\!\frac{u(x)v(y)}{\lvert x-y\rvert}+\rho_1\!\int uv .$$

对 $u=v=2^{-1/2}\mathbf 1$ **手算**三项得 $1+(1-2\log2)-2\gamma$，半之为 $1-\gamma-\log2=D(0)$ ✓。数值上，$14$ 个矩阵元（含 $(0,0),(1,1),(4,4),(6,6),(0,3),(1,4),(3,5),(5,8)$）与闭式吻合到 $\le4.7\times10^{-8}$（Gauss–Legendre，$700\times700$）。⟹ 闭式、符号约定 $A_{ij}=(-1)^{i+j}\mathsf A_{ij}$、归一化 $c_1=1,\rho_1=-2\gamma$ **同时**被独立确认。

**(b) 逐点方程复算。** 对 $x\in(0,1)$，由 $B_1(x)\cap(-1,1)=(x-1,1)$、$B_1(x)\setminus(-1,1)=(1,x+1)$：

$$\int_{x-1}^{1}\frac{\varphi(x)-\varphi(y)}{\lvert x-y\rvert}\,dy
=(2\mu+2\gamma)\varphi(x)-\varphi(x)\log\frac1{1-x}+\int_{-1}^{x-1}\frac{\varphi(y)}{x-y}\,dy . \tag{1.1}$$

在 $k=1,2,3$、$x=0.15,\dots,0.85$ 上核验（输出见 `[V2]` 四段）：残差随截断 $N$ **精确地以 $1/N$ 衰减**（$8.81,4.07,1.90,0.89\ (\times10^{-4})$ 于 $N=200,400,800,1600$），与 Fourier 截断在端点的 Gibbs 残留一致。⟹ (1.1) 确立（§7.4 用它）。

---

## 2. 标量层：$b_n$ 与 $D(n)$ 的可验证包络 `THM-CA`

两条**互相独立**的严格路线，全部在 `mpmath.iv` 区间算术里跑：

**(S1) 小 $n$（$n\le8$）：整函数幂级数。**
$\mathrm{Si}(z)=\sum_{k\ge0}\frac{(-1)^{k}z^{2k+1}}{(2k+1)(2k+1)!}$，$\mathrm{Ci}(z)=\gamma+\log z+\sum_{k\ge1}\frac{(-1)^{k}z^{2k}}{2k\,(2k)!}$。
在项已单调下降之后截断，交错级数余项不超过首个被舍项；$z\le16\pi$ 处的灾难性相消被区间宽度**如实记录**（用 $70$ 位工作精度）。

**(S2) 大 $n$（$n\ge9$）：包络型渐近展开。**
由恒等式 $\frac1{1+t^{2}}=\sum_{k<K}(-1)^{k}t^{2k}+\frac{(-1)^{K}t^{2K}}{1+t^{2}}$ **逐项积分**得

$$f(x)=\sum_{k<K}(-1)^{k}\frac{(2k)!}{x^{2k+1}}+(-1)^{K}r_K,\qquad 0<r_K\le\frac{(2K)!}{x^{2K+1}},$$

$g$ 同理（$(2k+1)!$、$x^{2k+2}$）。**余项的符号与大小都被给死**，故相邻两个截断把真值夹住——这是严格界，不是渐近估计。$K$ 取「使余项界小于 $10^{-24}$ 的最小值」，被最优截断指标 $\lfloor x/2\rfloor-1$ 封顶。

**结果**：$n\in\{1,\dots,2\times10^{4}\}$ 上区间宽度 $\le8.9\times10^{-25}$；与 `mpmath` 的 `si`/`ci`（$50$ 位）中点吻合到各自区间半宽以内。$D(0)$ 的宽度 $3.6\times10^{-71}$。

⟹ 转成双精度后，矩阵的**逐元半径**

$$\mathrm{rad}=1.75\times10^{-14}\qquad(N=3000)$$

（含区间宽度、浮点转换、以及每个元素不超过 $12$ 次双精度运算的舍入）。

---

## 3. 矩阵层：尾块、Schur 补、可验证 Cholesky

把指标按 $n\le N$ / $n>N$ 分块，$\mathsf A=\begin{pmatrix}\mathsf A_{11}&\mathsf A_{12}\\ \mathsf A_{21}&\mathsf A_{22}\end{pmatrix}$。

### 3.1 尾块下界 `THM`

> **引理 3.1**　$\displaystyle \lambda_{\min}(\mathsf A_{22})\ \ge\ \Lambda_N:=\log\bigl(\pi(N+1)\bigr)-\frac{1+\sqrt2}{4\pi^{2}N}.$

*证明.* $\mathsf A_{22}=\mathrm{diag}\bigl(D(i)\bigr)_{i>N}+\frac12H_0^{(>N)}+E^{(>N)}$。由 (B2) 第一项 $\succeq\log(\pi(N+1))$；第二项 $\succeq0$。第三项拆成 $P_{ij}=\frac{\beta_j-\beta_i}{i-j}$（$P_{ii}=0$）与 $R_{ij}=-\frac{\beta_i+\beta_j}{i+j}$。由 (B1)(B2)，$\lvert P_{ij}\rvert\le\frac{c}{\min(i,j)\max(\min(i,j),\lvert i-j\rvert)}$，故

$$\lVert P\rVert_{F}^{2}\le2c^{2}\sum_{m>N}\frac1{m^{2}}\Bigl(\sum_{d=1}^{m}\frac1{m^{2}}+\sum_{d>m}\frac1{d^{2}}\Bigr)\le4c^{2}\sum_{m>N}\frac1{m^{3}}\le\frac{2c^{2}}{N^{2}} ;$$

又 $\frac{\beta_i+\beta_j}{i+j}\le\frac{c}{ij}$ 给出 $\lVert R\rVert\le\lVert R\rVert_{F}\le c\sum_{i>N}i^{-2}\le\frac cN$。合起来 $\lVert E^{(>N)}\rVert\le\frac{(1+\sqrt2)c}{N}$。$\square$

$N=3000$：$\Lambda_N\ge9.151410$。

### 3.2 Schur 补下界 `THM`

> **引理 3.2**　设 $\Lambda\le\lambda_{\min}(\mathsf A_{22})$，$\mu^{*}<\Lambda$，$G:=\mathsf A_{12}\mathsf A_{12}^{\mathsf T}\succeq0$，$S^{*}:=\mathsf A_{11}-\frac{G}{\Lambda-\mu^{*}}$。则对每个 $k$
> $$\mu_k(\mathsf A)\ \ge\ \min\bigl(\lambda_k(S^{*}),\ \mu^{*}\bigr),$$
> 并且 $\mu_k(\mathsf A)\le\lambda_k(\mathsf A_{11})$（Rayleigh–Ritz）。

*证明.* 对 $x=(x_1,x_2)$ 与 $\mu\le\mu^{*}$，用 $2\langle x_1,\mathsf A_{12}x_2\rangle\ge-\frac{\lVert \mathsf A_{21}x_1\rVert^{2}}{\Lambda-\mu}-(\Lambda-\mu)\lVert x_2\rVert^{2}$ 得
$\langle x,(\mathsf A-\mu)x\rangle\ge\langle x_1,(S(\mu)-\mu)x_1\rangle$，$S(\mu)=\mathsf A_{11}-\frac{G}{\Lambda-\mu}\succeq S^{*}$。若 $\mu:=\mu_k(\mathsf A)<\min(\lambda_k(S^{*}),\mu^{*})$，取 $\mathsf A-\mu$ 的 $k$ 维非正子空间 $V$；在 $V$ 上 $x_1=0$ 蕴含 $x=0$（否则 $\langle x,(\mathsf A-\mu)x\rangle\ge(\Lambda-\mu)\lVert x_2\rVert^{2}>0$），故 $x\mapsto x_1$ 单射，于是 $\lambda_k(S(\mu))\le\mu$，与 $\lambda_k(S^{*})\le\lambda_k(S(\mu))\le\mu$ 矛盾。$\square$

**$G$ 的可计算上界。** 由闭式 $\mathsf A_{im}=\frac{2(m b_m-i b_i)}{m^{2}-i^{2}}$ 与 (B1)，令
$h^{(m)}_i=\frac1{2(m+i)}$（$i\ge1$）、$h^{(m)}_0=\frac{\sqrt2}{4m}$，则 $\mathsf A_{im}=h^{(m)}_i+\rho_{im}$ 且

$$\lvert\rho_{im}\rvert=\frac{2\lvert m\beta_m-i\beta_i\rvert}{m^{2}-i^{2}}\le\frac{4c}{m^{2}-i^{2}}\ (i\ge1),\qquad \lvert\rho_{0m}\rvert=\frac{\sqrt2\beta_m}{m}\le\frac{\sqrt2c}{m^{2}} .$$

于是对任意 $t>0$，$G\preceq(1+t)G_0+(1+t^{-1})\lVert G_\rho\rVert I$，其中 $G_0=\sum_{m>N}h^{(m)}h^{(m)\mathsf T}$ 有**闭式**

$$(G_0)_{ij}=\frac{\psi(N{+}1{+}j)-\psi(N{+}1{+}i)}{4(j-i)}\ (i\ne j),\qquad (G_0)_{ii}=\frac{\psi'(N{+}1{+}i)}{4},$$

（第 $0$ 行／列乘 $\frac{\sqrt2}2$），而

$$\lVert G_\rho\rVert\le\sum_{m>N}\lVert\rho^{(m)}\rVert^{2}\le\underbrace{\sum_{m>N}\frac{2c^{2}}{m^{4}}}_{i=0\ \text{行}}+\underbrace{\sum_{m>N}\frac{16c^{2}N}{(m^{2}-N^{2})^{2}}}_{i\ge1}\le\frac{2c^{2}}{3N^{3}}+\frac{2\pi^{2}c^{2}}{3N},$$

末步用 $m+N\ge2N$ 与 $\sum_{k\ge1}k^{-2}=\frac{\pi^{2}}6$。（数值上这条界偏松 $50$–$150$ 倍；真实量级是 $O(c^{2}\log N/N^{2})$。）

取 $t=1$。（$G_0$ 与 $m$ 直到 $4\times10^{6}$ 的蛮力求和吻合到该求和自身的尾项 $6.25\times10^{-8}$。）另有粗界 $\lVert \mathsf A_{12}\rVert_{F}^{2}\le0.17425$（独立的 sanity check，**不在判决路径上**）。

### 3.3 可验证 Cholesky 与惯性计数 `THM-CA`

> **引理 3.3**　设对称浮点矩阵 $M$（$n\times n$）的真值满足 $\lvert M-M^{\mathrm{true}}\rvert\le\mathrm{rad}$（逐元）。令
> $\mathrm{sh}=n\cdot\mathrm{rad}$、$\mathrm{bnd}=2n\gamma_{n+1}\max_i\lvert M_{ii}\rvert$。若双精度 Cholesky 对 $M-(\mathrm{sh}+\mathrm{bnd})I$ 顺利完成，则 $M^{\mathrm{true}}\succeq0$。

*证明.* Higham 定理 10.7：完成即存在 $\Delta$，$\lVert\Delta\rVert_2\le\mathrm{bnd}$，使 $M-(\mathrm{sh}+\mathrm{bnd})I+\Delta\succeq0$，故 $M\succeq\mathrm{sh}\cdot I$；又 $\lVert M-M^{\mathrm{true}}\rVert_2\le\lVert\cdot\rVert_F\le\mathrm{sh}$。$\square$

> **引理 3.4**（秩 $k$ 抬升计数）　设 $B$ 对称、$v_1,\dots,v_k$ 任意向量、$\kappa>0$。若 $B+\kappa\sum_j v_jv_j^{\mathsf T}\succeq0$，则 $B$ 至多有 $k$ 个负特征值。

*证明.* Weyl：$\lambda_{i+k}(B)\ge\lambda_i(B+P)+\lambda_{k+1}(-P)=\lambda_i(B+P)\ge0$。$\square$

**组合**：对给定 $\sigma$，令 $d=\Lambda_N-\sigma$、$\sigma'=\sigma+\frac{2\lVert G_\rho\rVert}{d}$，验证

$$\mathsf A_{11}-\frac{2G_0}{d}-\sigma' I+\kappa\sum_{j\le k}v_jv_j^{\mathsf T}\succeq0\qquad(\kappa=40)$$

即证得 $\lambda_{k+1}(\mathsf A_{11}-\frac{G}{d})\ge\sigma'-\frac{2\lVert G_\rho\rVert}{d}$，再由引理 3.2 得 $\mu_{k+1}(\mathsf A)\ge\sigma$。对 $\sigma$ 二分 $26$ 步。

### 3.4 普适常数 `THM-CA`

| $N$ | $\mu_1^{+}$ | $\mu_2^{+}$ | $\mu_3^{+}$ | 包络宽度（$\mu_2^{+}$） |
|---|---|---|---|---|
| $375$ | $[-0.344012063,-0.343995796]$ | $[1.363687198,1.363714482]$ | $[1.954429223,1.954463304]$ | $2.73\times10^{-5}$ |
| $750$ | $[-0.344005853,-0.343998990]$ | $[1.363698025,1.363708884]$ | $[1.954443040,1.954456218]$ | $1.09\times10^{-5}$ |
| $1500$ | $[-0.344003260,-0.344000314]$ | $[1.363702239,1.363706694]$ | $[1.954448241,1.954453521]$ | $4.45\times10^{-6}$ |
| $3000$ | $[-0.344002171,-0.344000873]$ | $[1.363703886,1.363705814]$ | $[1.954450229,1.954452462]$ | $1.93\times10^{-6}$ |

⟹ **$\mu_1^{+}<\mu_2^{+}<\mu_3^{+}$ 严格**，故 $\mu_2^{+}$ **单重**（在偶扇区内），且

$$\delta:=\mathrm{dist}\bigl(\theta,\ \mathrm{spec}(\mathsf A)\setminus\{\mu_2^{+}\}\bigr)\ \ge\ 0.590744,\qquad \theta=1.363705814\ (\text{Rayleigh 商}).$$

⚠️ 这里 $\mathrm{spec}(\mathsf A)$ 一律指**偶扇区**谱。$\mathcal L_1$ 与宇称交换，$v$ 与 $w_y$ 都是偶的，故整条 Davis–Kahan 论证在偶扇区内闭合；若误读成 $\mathrm{spec}(\mathcal L_1)$，则 $\lvert\theta-\mu_1^{-}\rvert=0.497123<0.590744$，所报的下界为假。

（奇扇区数值上 $\mu_1^{-}=0.866583$、$\mu_2^{-}=1.706170$、$\mu_3^{-}=2.157114$，`NUM`；偶奇交错的图像与 `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` §5.2 一致。）

---

## 4. 特征向量层：严格 $L^{2}$ 包络 `THM-CA`

取 $\mathsf A_{11}$ 的第二个计算特征向量 $v$（正交化、定号 $v_0>0$），零延拓到无穷维。残差

$$r=(\mathsf A-\theta)\,v,\qquad \lVert r\rVert^{2}=\underbrace{\lVert(\mathsf A_{11}-\theta)v\rVert}_{\le2.6\times10^{-12}}^{2}+\sum_{n>N}\Bigl(\sum_{m\le N}\mathsf A_{nm}v_m\Bigr)^{2}.$$

尾部：$n=N{+}1,\dots,40N$ **精确求和**；$n>40N$ 用 $\mathsf A_{nm}=\frac1{2(n+m)}+O(\frac{c}{n^{2}})$ 得 $r_n=\frac\kappa n+O(\frac W{n^{2}})$，
$\kappa=\frac12\sum_{m\ge1}v_m+\frac{\sqrt2}{4}v_0$，$W=\bigl(\frac12\sum m\lvert v_m\rvert+\sqrt2c\lvert v_0\rvert+4c\lVert v\rVert_1\bigr)\bigl(1-\tfrac{N^{2}}{K^{2}}\bigr)^{-1}$（$K=40N$ 时末因子 $\le1.00063$），故

$$\sum_{n>K}r_n^{2}\le\Bigl(\frac{\lvert\kappa\rvert}{\sqrt K}+\frac{W}{\sqrt3\,K^{3/2}}\Bigr)^{2}.$$

所有浮点量用 Higham 定理 3.5 的 $\gamma_n$ 界外扩；$\lVert v\rVert_2=1\pm10^{-15}$ 与 $\theta$ 的归一化差别（$\le1.4\times10^{-15}$）被统一的 $10^{-12}$ 相对松弛吸收。得 $\lVert r\rVert\le2.40307\times10^{-3}$（$N=3000$）。

> **定理 D**（Davis–Kahan）`THM-CA`　$\sin\angle(v,\varphi_2^{(1)})\le\frac{\lVert r\rVert}{\delta}$，故
> $$\lVert \varphi_2^{(1)}-v\rVert_{2}\ \le\ \sqrt2\,\frac{\lVert r\rVert}{\delta}\ =:\ \varepsilon\ =\ 5.75284\times10^{-3}\qquad(N=3000).$$

*证明.* $\lVert r\rVert^{2}=\sum_k(\mu_k-\theta)^{2}\lvert\langle\varphi_k,v\rangle\rvert^{2}\ge\delta^{2}\sin^{2}\angle$；又 $\lVert v-\varphi_2\rVert^{2}=2-2\cos\angle\le2\sin^{2}\angle$。$\square$

**直接推论**（$\lvert\langle w,\varphi_2\rangle-\langle w,v\rangle\rvert\le\lVert w\rVert\varepsilon$）：

$$\gamma_0=\frac{v_0}{\sqrt2}\pm\frac{\varepsilon}{\sqrt2}=0.100736928\pm0.004068\ \Longrightarrow\ \boxed{\gamma_0>0}\quad`THM\text{-}CA`,$$
$$c_1=0.946273\pm\varepsilon>0,\qquad c_n<0\ \text{对}\ 2\le n\le16\quad`THM\text{-}CA`,$$
$$\int_{s_1}^{1}\varphi_2^{(1)}\ \ge\ \Bigl[\,v\text{ 给出的值}\,\Bigr]-\sqrt{1-s_1}\,\varepsilon\quad(\S7\ \text{用}).$$

（$\gamma_0>0$ 与 $c_1>0$ 结清定理 6 的假设 (c) 与「唯一正号例外」的那一半；假设 (b) 只在有限段上被证。）

---

## 5. 证书主定理：无条件窗口 `THM-CA`

记 $\Phi_2(y)=\int_{-1}^{1}\cosh(ys)\varphi_2^{(1)}(s)\,ds$，$F(y^{2})=\frac{y}{2\sinh y}\Phi_2(y)$，$w_y(s)=\cosh(ys)$。由定理 5(i)，

$$\langle P_a,\varphi_2^{(a)}\rangle=4\sqrt a\,\Phi_2(a/2),\qquad \lambda^{2}=e^{2a}=e^{4y}.$$

令 $\widetilde F$ 为用试验向量 $v$ 算的同一函数，并令

$$\Gamma(y):=\frac{y\,\lVert w_y\rVert_{2}}{2\sinh y},\qquad \lVert w_y\rVert_2^{2}=1+\frac{\sinh 2y}{2y}
\qquad\Longrightarrow\qquad \Gamma(y)^{2}=\frac{y^{2}}{4\sinh^{2}y}+\frac{y\coth y}{4}.$$

$\Gamma$ 在 $[0,\infty)$ 上**单调增**（$y\coth y$ 增、$(y/\sinh y)^{2}$ 减而被压过；$y\to0$ 时 $\Gamma^{2}=\frac12+\frac{y^{4}}{90}+O(y^{6})$，`NUM` 于 $2\times10^{4}$ 点网格核验），$\Gamma(0)=\frac1{\sqrt2}$，$\Gamma(12)=1.73205$，$\max_{[0,12]}\lvert\Gamma'\rvert=0.1229\le0.13$，且由
$\sinh2y\le\frac{e^{2y}}2$、$2\sinh y=e^{y}(1-e^{-2y})$ 得无溢出的严格上界
$$\Gamma(y)\ \le\ \frac{y\sqrt{e^{-2y}+\frac1{4y}}}{1-e^{-2y}}\ \longrightarrow\ \frac{\sqrt y}{2}\qquad(y\ge1).$$

则 $\lvert F-\widetilde F\rvert\le\Gamma(y)\,\varepsilon$，故

$$\boxed{\ \widetilde F(y^{2})>\Gamma(y)\,\varepsilon\ \Longrightarrow\ F(y^{2})>0\ \Longrightarrow\ \langle P_a,\varphi_2^{(a)}\rangle\ne0 .}\tag{5.1}$$

**如何覆盖一整个区间**（不是一串网格点）：

* $y\in[0,12]$：步长 $h=10^{-3}$ 的网格。$\widetilde F$ 的 Lipschitz 常数为 $\frac{\lVert c\rVert_1}{\pi}$，因为
 $\bigl\lvert\frac{d}{dy}\frac{c_ny^{2}}{y^{2}+\pi^{2}n^{2}}\bigr\rvert=\frac{2y\pi^{2}n^{2}\lvert c_n\rvert}{(y^{2}+\pi^{2}n^{2})^{2}}\le\lvert c_n\rvert\min\bigl(\tfrac1{2y},\tfrac{2y}{\pi^{2}n^{2}}\bigr)\le\frac{\lvert c_n\rvert}{\pi}$。
 每个小格 $[y_j,y_{j+1}]$ 上取 $\min(\widetilde F(y_j^{2}),\widetilde F(y_{j+1}^{2}))-\frac{\lVert c\rVert_1}{\pi}\frac h2-\Gamma(y_{j+1})\varepsilon-0.13\,h\,\varepsilon$。
 余量 $\ \min_{[0,12]}(\widetilde F-\Gamma\varepsilon)\ \ge\ 0.09637>0$。
* $y\ge12$：**链式单调夹逼**。对一切 $w\ge w_0$，
 $$\widetilde F(w)\ \ge\ \gamma_0+\sum_{c_n>0}\frac{c_nw_0}{w_0+\pi^{2}n^{2}}+\sum_{c_n<0}c_n\ =:\ \widetilde F_{\flat}(w_0)$$
 （正系数项关于 $w$ 递增，负系数项 $\ge c_n$），而 $\Gamma$ 单调增。置 $Z_0=12$、$Z_{k+1}=1.6\,Z_k$：只要
 $$\widetilde F_{\flat}\bigl(Z_k^{2}\bigr)\ >\ \Gamma(Z_{k+1})\,\varepsilon ,$$
 整段 $[Z_k,Z_{k+1}]$ 即通过；逐段推进至失败，再在最后一段二分。
 ⚠️ **必须链式，不能只比一次**：单取 $w_0=144$ 做一次比较只给到 $Y\approx4.5\times10^{3}$；链式之所以更强，是因为
 $\widetilde F_{\flat}(w_0)\uparrow\widetilde F(\infty)=\gamma_0+\sum_{n\le N}c_n$，后者才是真正起作用的下界（$N=3000$ 时 $=0.254101$）。

> **定理 W**（证书）`THM-CA`　$\Phi_2(y)>0$ 对一切 $y\in[0,\,7803.8]$。等价地，**(ND$_\infty$) 对模型算子 $\mathcal L_a$ 在 $0<a\le1.5608\times10^{4}$、即 $\log\lambda^{2}\le3.1215\times10^{4}$ 上无条件成立**。

**截断依赖与标度律** `NUM`：

| $N$ | $\lVert r\rVert$ | $\varepsilon$ | $Y$ | $\log\lambda^{2}$ 上限 |
|---|---|---|---|---|
| $375$ | $8.115\times10^{-3}$ | $1.9428\times10^{-2}$ | $939.4$ | $3.76\times10^{3}$ |
| $750$ | $5.371\times10^{-3}$ | $1.2858\times10^{-2}$ | $1907.2$ | $7.63\times10^{3}$ |
| $1500$ | $3.581\times10^{-3}$ | $8.5738\times10^{-3}$ | $3862.5$ | $1.545\times10^{4}$ |
| $3000$ | $2.403\times10^{-3}$ | $5.7528\times10^{-3}$ | $7803.8$ | $3.122\times10^{4}$ |

$\lVert r\rVert\propto N^{-1/2}$（尾部 $r_n\simeq\kappa/n$），$\varepsilon\propto N^{-1/2}$，$Y\propto\varepsilon^{-2}\propto N$：实测比值 $2.03,2.02,2.02$。经验式 $\log\lambda^{2}\lesssim10.4\,N$。**每加倍一次截断，窗口就加倍**——下一节说明为什么每一个**固定**的 $N$ 都有有限视界，以及这个标度律为什么不是巧合。

---

## 6. 视界：范数信息的天花板

### 6.1 定理 H（逐 $y$ 的反例）`THM`

> **定理 H**　设 $1\le p\le\infty$。对任意 $\varepsilon>0$ 与任意 $Y$，存在 $y>Y$ 与 $\widetilde\varphi$，使
> $$\lVert\widetilde\varphi-\varphi_2^{(1)}\rVert_{L^{p}}\le\varepsilon\qquad\text{而}\qquad \langle w_y,\widetilde\varphi\rangle<0 .$$
> 因此**以「$\varphi_2^{(1)}$ 落在某个半径 $\varepsilon$ 的范数球里」为唯一输入的证书，无法判定 $\Phi_2>0$ 于 $(0,\infty)$**。

*证明.*（$p<\infty$）取端点凸块 $\chi_\eta:=\frac{\mathbf 1_{(1-\eta,1)\cup(-1,-1+\eta)}}{(2\eta)^{1/p}}$（$\lVert\chi_\eta\rVert_{L^p}=1$），$\widetilde\varphi=\varphi_2-\varepsilon\chi_\eta$。精确地

$$F_\chi(y):=\frac{y}{2\sinh y}\langle w_y,\chi_\eta\rangle=\frac{1-\frac{\sinh\bigl(y(1-\eta)\bigr)}{\sinh y}}{(2\eta)^{1/p}} .$$

取 $\eta=1/y$：$F_\chi(y)\to(1-e^{-1})(y/2)^{1/p}$（$p=2$ 时 $0.44698\sqrt y$）。另一方面**只用 $\varphi_2\in L^{2}$** 即得 $F(y^{2})=o(\sqrt y)$：把 $\int_0^{1}\varphi_2\,d\nu_y$（$d\nu_y=\frac{y\cosh(ys)}{\sinh y}ds$，$\nu_y\bigl((0,1)\bigr)=1$，密度记 $\rho_y$）在 $1-\delta$ 处劈开。$\int_0^{1}\rho_y^{2}=2\Gamma(y)^{2}\sim\frac y2$，左段 $\int_0^{1-\delta}\rho_y^{2}\le 2y\,e^{-2y\delta}$，故左段 $\le\lVert\varphi_2\rVert_{2}\sqrt{2y}\,e^{-y\delta}$、右段 $\le\lVert\varphi_2\rVert_{L^{2}(1-\delta,1)}\sqrt y$；取 $\delta=y^{-1/2}$ 得两段都是 $o(\sqrt y)$。于是存在 $y>Y$ 使 $F(y^{2})<\varepsilon F_\chi(y)$。$\square$

⚠️ **$\widetilde\varphi$ 依赖 $y$**（因 $\eta=1/y$）。要得到「一个固定的 $\widetilde\varphi$ 对**一切**大 $y$ 都坏」，须再用边界正则性 $\varphi_2^{(1)}(1^{-})=0$：此时固定 $\eta$ 即可，因为 $F(y^{2})\to\varphi_2^{(1)}(1)=0$ 而 $F_\chi(y)\to(2\eta)^{-1/p}>0$。**$p=\infty$ 同理**：$\varphi_2^{(1)}(1^{-})=0$ 给出 $\eta$ 使 $\varphi_2^{(1)}<\varepsilon$ 于 $(1-\eta,1)$，故 $\varphi_2^{(1)}-\varepsilon\mathbf 1_{(1-\eta,1)}<0$。⟹ **缺的不是精度，是端点处的信息。**

### 6.2 判据 (5.1) 的**精确**视界 `THM`＋`NUM`

$\chi_\eta$ 族只是一个**显式但次优**的对手（$0.44698\sqrt y<\Gamma(y)\sim0.5\sqrt y$）。最优的 $L^{2}$ 扰动是

$$\delta_y=-\varepsilon\,\frac{w_y}{\lVert w_y\rVert_2}\qquad\Longrightarrow\qquad \frac{y}{2\sinh y}\langle w_y,\delta_y\rangle=-\Gamma(y)\,\varepsilon\quad(\text{Cauchy–Schwarz 取等}),$$

它就是同一个端点凸块的光滑版本（$w_y/\lVert w_y\rVert$ 在 $s=\pm1$ 处以宽度 $1/y$ 集中）。于是

> **定理 H$^{\sharp}$**　对半径 $\varepsilon$ 的 $L^{2}$ 球，判据 (5.1) 的视界**恰为**
> $$Y^{\sharp}(\varepsilon)=\sup\bigl\{y:\ \widetilde F(y^{2})>\Gamma(y)\,\varepsilon\bigr\} .$$
> （$y<Y^{\sharp}$ 时判据成立；$y>Y^{\sharp}$ 时球内存在使 $F<0$ 的函数。）

数值（同一 $N$、同一 $\varepsilon$）：

| $N$ | $\varepsilon$ | 证书的 $Y$ | 精确视界 $Y^{\sharp}$ | 有效精度损失 $\sqrt{Y^{\sharp}/Y}-1$ | $\chi_\eta$ 族给的破坏点 |
|---|---|---|---|---|---|
| $375$ | $1.9428\times10^{-2}$ | $939.4$ | $1033.9$ | $4.9\%$ | $1.27\times10^{3}$ |
| $750$ | $1.2858\times10^{-2}$ | $1907.2$ | $2070.5$ | $4.2\%$ | $2.55\times10^{3}$ |
| $1500$ | $8.5738\times10^{-3}$ | $3862.5$ | $4149.5$ | $3.6\%$ | $5.11\times10^{3}$ |
| $3000$ | $5.7528\times10^{-3}$ | $7803.8$ | $8315.6$ | $\mathbf{3.2\%}$ | $1.03\times10^{4}$ |

⟹ **§5 的覆盖论证几乎不浪费**（$3$–$5\%$），而 $\chi_\eta$ 族给出的破坏点比真视界大 $23\%$（四个 $N$ 上稳定为 $1.225$–$1.230$），所以**不应**拿它当上界。

### 6.3 辖域：定理 H 封住的是**固定** $\varepsilon$，不是整个证书族 ⚠️

(ND$_\infty$)「对一切 $a>0$」是**逐点**陈述。定理 H 只说每个固定的 $\varepsilon$ 有有限视界；它**不排除**用一族证书（$\varepsilon_N\to0$，$Y_N\to\infty$）逐点覆盖 $(0,\infty)$。而本文件的数据恰恰指向 $Y_N\to\infty$，并且有一条**恒等式**解释了为什么：

> **命题 6.3**　`THM`　残差尾部的主系数恰为证书自身渐近下界的一半：
> $$\kappa\ =\ \tfrac12\sum_{m\ge1}v_m+\tfrac{\sqrt2}{4}v_0\ =\ \tfrac12\Bigl(\frac{v_0}{\sqrt2}+\sum_{n\ge1}v_n\Bigr)\ =\ \tfrac12\,\widetilde F(\infty).$$

*证明.* $\frac{\sqrt2}{4}=\frac12\cdot\frac1{\sqrt2}$，逐项对齐即可。$\square$（脚本核验：$2\kappa-\widetilde F(\infty)=0$ 到最后一位。）

于是 $\lVert r_N\rVert\approx\frac{\kappa_N}{\sqrt N}=\frac{\widetilde F_N(\infty)}{2\sqrt N}$、$\varepsilon_N=\frac{\sqrt2\lVert r_N\rVert}{\delta}$，而视界条件 $\widetilde F_N(\infty)\approx\Gamma(Y_N)\varepsilon_N=\frac{\sqrt{Y_N}}{2}\varepsilon_N$ 给出

$$\boxed{\,Y_N\ \approx\ \Bigl(\frac{2\widetilde F_N(\infty)}{\varepsilon_N}\Bigr)^{2}=8\,\delta^{2}N\,}$$

——$\widetilde F_N(\infty)\to0$ 与 $\varepsilon_N\to0$ **精确抵消**，剩下纯粹的 $N$。实测：

| $N$ | $\widetilde F_N(\infty)$ | $\widetilde F_N(\infty)\sqrt{\log N}$ | $8\delta^{2}N$ | $Y_N$ | 比 |
|---|---|---|---|---|---|
| $375$ | $0.297754$ | $0.72489$ | $1046.9$ | $939.4$ | $0.897$ |
| $750$ | $0.280776$ | $0.72242$ | $2093.9$ | $1907.2$ | $0.911$ |
| $1500$ | $0.266429$ | $0.72050$ | $4187.7$ | $3862.5$ | $0.922$ |
| $3000$ | $0.254101$ | $0.71899$ | $8375.5$ | $7803.8$ | $0.932$ |

⟹ **第二条路**（与 §7 的端点符号**并列**，非从属）：证明 $N$-一致的 Galerkin 残差界
$\lVert r_N\rVert\le C\,\widetilde F_N(\infty)/\sqrt N$ **与** $\widetilde F_N(\infty)\ge c(\log N)^{-1/2}$（实测 $\widetilde F_N(\infty)\approx0.719\,(\log N)^{-1/2}$，四个 $N$ 稳到三位），即得 $Y_N\to\infty$，从而对一切有限 $a$ 关掉 (ND$_\infty$)——**不需要 (EP)，不需要定理 E**。

⚠️ 但这两条路要的是**同一件东西**：$\widetilde F_N(\infty)=\gamma_0+\sum_{n\le N}c_n=\psi_N(0)$ 正是 $\psi(v)=\varphi_2^{(1)}(1-v)$ 的余弦部分和**在端点**的取值，其正性与 $(\log N)^{-1/2}$ 的量级就是端点渐近的 Cesàro 形式。⟹ 登记 `A-ND-CERT-TWO-ROUTES`：**逐点符号 (EP)** 与 **部分和的一致正下界**，是同一条端点信息的两种包装。

---

## 7. 端点归约：主结果

### 7.1 定理 E `THM`

> **定理 E**　设（归一化取 $\gamma_0>0$）存在 $s_0\in(0,1)$ 使
> $$\textbf{(EP)}\qquad \varphi_2^{(1)}\ \ge\ 0\quad\text{a.e. 于 }(s_0,1).$$
> 取任意 $s_1\in(s_0,1)$ 并令 $m:=\int_{s_1}^{1}\varphi_2^{(1)}>0$。则
> $$\Phi_2(y)>0\qquad\text{对一切}\quad y>Y_0:=\frac1{s_1-s_0}\,\log\frac{\sqrt{2s_0}}{m} .$$

*证明.* $\frac12\Phi_2(y)=\int_0^{1}\cosh(ys)\varphi_2$。三段：

* $\bigl\lvert\int_0^{s_0}\bigr\rvert\le\cosh(ys_0)\sqrt{s_0}\bigl(\int_0^{s_0}\varphi_2^{2}\bigr)^{1/2}\le\cosh(ys_0)\sqrt{s_0/2}$（因 $\int_0^{1}\varphi_2^{2}=\frac12$）；
* $\int_{s_0}^{s_1}\ge0$（被积函数非负）；
* $\int_{s_1}^{1}\ge m\cosh(ys_1)$。

用 $\frac{e^{u}}2\le\cosh u\le e^{u}$：只需 $e^{y(s_1-s_0)}>\frac{\sqrt{2s_0}}{m}$。$\square$

### 7.2 门槛表 `THM-CA`（$m$ 的下界由 §4 证书给出，$N=3000$）

| $s_0$ | $s_1$ | $\int_{s_1}^{1}\varphi_2^{(1)}$（试验值） | **可验证下界** $m$ | $Y_0$ | $Y/Y_0$ |
|---|---|---|---|---|---|
| $0.45$ | $0.70$ | $0.236194$ | $0.233043$ | $\mathbf{5.62}$ | $1389$ |
| $0.50$ | $0.75$ | $0.192591$ | $0.189714$ | $6.65$ | $1174$ |
| $0.60$ | $0.80$ | $0.147558$ | $0.144985$ | $10.11$ | $772$ |
| $0.70$ | $0.85$ | $0.103208$ | $0.100980$ | $16.41$ | $476$ |
| $0.80$ | $0.90$ | $0.061814$ | $0.059995$ | $30.49$ | $256$ |
| $0.90$ | $0.95$ | $0.025954$ | $0.024667$ | $79.92$ | $98$ |
| $\mathbf{0.95}$ | $\mathbf{0.98}$ | $0.008581$ | $0.007767$ | $\mathbf{172.63}$ | $\mathbf{45.2}$ |

### 7.3 推论 E.1（本文件的主结论）`THM-CA`

> **推论 E.1**　若 $\varphi_2^{(1)}\ge0$ a.e. 于 $(0.95,1)$（归一化 $\gamma_0>0$），则
> $$\langle P_a,\varphi_2^{(a)}\rangle\ne0\quad\textbf{对一切 }a>0,$$
> 即 **(ND$_\infty$) 对模型算子 $\mathcal L_a$ 对一切 $\lambda>1$ 成立**。

*证明.* $y\le Y=7803.8$ 由定理 W；$y>Y_0=172.63$ 由定理 E。$Y_0<Y$，两段相接。$\square$

⭐ **与定理 5(iii) 的比较。** 定理 5(iii) 要的是「$\varphi_2^{(1)}$ 在**整个** $(0,1)$ 上恰变号一次」，并且要经过定理 4（从而要推论 3.1、要基态单调性、要重排）。推论 E.1 只要**端点邻域里的一个符号**，并且：

| | 定理 5(iii) | 推论 E.1 |
|---|---|---|
| 要控制的定义域 | $(0,1)$ 全段 | $(0.95,1)$ |
| 要的信息 | 节点**个数** | 一个**符号** |
| 依赖定理 3／推论 3.1 | 是 | **否** |
| 定量输入 | 无 | $m,\gamma_0,\varepsilon$ 均已证书化 |
| 是否被「恰变号一次」蕴含 | — | **是**（严格弱） |

### 7.4 端点负陷的先验界（副产品）`THM`

由 §1.3(b) 的逐点方程 (1.1) 可以对「如果端点符号错了，能错多少」给一个界。

> **命题 7.4**　设 $\varphi_2^{(1)}\in L^{\infty}\cap C\bigl([s_0,1]\bigr)$，$\min_{[s_0,1]}\varphi_2^{(1)}=-m<0$ 在 $x_0\in[s_0,1)$ 取到。则
> $$m\Bigl(\log\frac1{1-x_0}-2\mu_2^{+}-2\gamma\Bigr)\ \le\ \lVert\varphi_2^{(1)}\rVert_{\infty}\log\frac1{x_0-s_0}+\lVert\varphi_2^{(1)}\rVert_{L^{1}} .$$

*证明.* 在 $x=x_0$ 处用 (1.1)。左端 $\int_{x_0-1}^{1}\frac{-m-\varphi_2(y)}{\lvert x_0-y\rvert}dy$：$y\in[s_0,1]$ 段被积函数 $\le0$；$y\in(x_0-1,s_0)$ 段 $\le\lVert\varphi_2\rVert_\infty\log\frac1{x_0-s_0}$。右端 $\ge m\log\frac1{1-x_0}-(2\mu_2^{+}+2\gamma)m-\lVert\varphi_2\rVert_{L^{1}}$（末项用 $x_0-y\ge1$）。$\square$

⟹ **越靠近端点，负陷越必须小**：$m\lesssim\bigl(\log\frac1{1-x_0}\bigr)^{-1}$。而端点处 $\varphi_2^{(1)}$ 本身的大小是 $\asymp\bigl(\log\frac1{1-s}\bigr)^{-1/2}$（与 `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.md` §5.2 的端点比值数据一致）。**差的正是一个 $\bigl(\log\bigr)^{1/2}$ 因子**——这是 (EP) 与现有先验估计之间**精确的**缺口，是这一充分条件尚需供给的估计。

---

## 8. 控制对象与必失检验

### 8.1 奇扇区（必失）`THM`

$P_a$ 偶，故 $\langle w_y,\varphi^{-}\rangle\equiv0$：判据 (5.1) **根本无法启动**（左端恒为 $0$）。⟹ 证书不会对一个真为零的对象给出肯定答案。

### 8.2 视界的构造性检验（必失）`NUM`

对本文件实际的 $\varepsilon=5.7528\times10^{-3}$，在 $L^{2}$ 球内显式造出使 $\Phi<0$ 的函数：最优扰动 $-\varepsilon w_y/\lVert w_y\rVert$ 在 $y>Y^{\sharp}=8315.6$ 处生效，端点凸块 $\chi_{1/y}$ 在 $y>1.03\times10^{4}$ 处生效。⟹ 证书**没有**越界声称（$Y=7803.8<Y^{\sharp}$），且余量只有 $3.2\%$——**该比的是 $Y^{\sharp}$，不是 $\chi_\eta$ 族**。

### 8.3 同一判据用在别的能级（旁证）`NUM`

对 $\mathcal L_1$ 偶扇区的前五个本征函数（归一化 $\gamma_0^{(k)}>0$，三个 $N$）：

| $k$ | $\mu_k^{+}$ | $\gamma_0^{(k)}=\widetilde F_k(0)$ | $\widetilde F_k(8)$ | $\widetilde F_{k,N}(\infty)$，$N=375/750/1500$ | $(0,\infty)$ 上变号次数 |
|---|---|---|---|---|---|
| $1$ | $-0.34400$ | $0.69513$ | $0.488$ | $0.2605/0.2489/0.2388$ | $0$ |
| $2$ | $1.36371$ | $0.10074$ | $0.682$ | $0.2978/0.2808/0.2664$ | $0$ |
| $3$ | $1.95445$ | $0.05209$ | $0.619$ | $0.3150/0.2951/0.2785$ | $0$ |
| $4$ | $2.32283$ | $0.03462$ | $0.505$ | $0.3274/0.3052/0.2870$ | $0$ |
| $5$ | $2.59134$ | $0.02573$ | $0.407$ | $0.3374/0.3132/0.2936$ | $0$ |

⟹ 在**截断层面** $\widetilde F_k>0$ 于 $(0,\infty)$，故同一台机器对 $k=1,\dots,5$ 各给出一个有限窗口，即 $m_k^{+}\ne0$ 在该窗口内。

⚠️ **不要读成「极小值在 $y=0$ 取到」**：$\widetilde F_{k,N}(\infty)$ 是**截断余弦级数在端点的取值**（Gibbs 量），随 $N$ 按 $(\log N)^{-1/2}$ 单调趋零；真的 $F_k(y)\to\varphi_k^{(1)}(1)=0$，故 $\inf_{y>0}F_k=0$ 且**取不到**。窗口宽度由 $\widetilde F_{k,N}(\infty)/\varepsilon_{k,N}$ 决定（§6.3），不由 $\gamma_0^{(k)}$ 决定。（`NUM`；只有 $k=2$ 跑了完整的验证流水线。）

### 8.4 算术控制对象：两条假设**不是**算术盲的 `NUM`

在**真算子** $A^{\circ}_\lambda$ 上（引擎 K；$\mu_k^{+}$ 与 $\langle P,\varphi_k\rangle$ 在 $N=240/480$ 吻合到 $5$ 位，而端点点值 $\varphi_k^{+}(a)$ 是截断余弦级数在端点求值、**只有符号稳定**，收敛性未验证），对三个控制对象检查证书的两条定量输入——$\gamma_0>0$ 与端点符号 $\varphi_k^{+}(a)>0$：

| 对象 | $\lambda^{2}$ | $k$ | $\gamma_0$ | $\varphi_k^{+}(a)$ | $m_k^{+}=\langle P,\varphi_k\rangle^{2}$ | 假设 |
|---|---|---|---|---|---|---|
| 纯阿基米德 | $3$ | $1$–$4$ | $+$ | $+$ | $4.4,\ 8.3\!\times\!10^{-2},\ 2.3\!\times\!10^{-2},\ 1.0\!\times\!10^{-2}$ | 全部成立 |
| 纯阿基米德 | $4$ | $1$–$4$ | $+$ | $+$ | $5.6,\ 1.1\!\times\!10^{-1},\ 3.0\!\times\!10^{-2},\ 1.3\!\times\!10^{-2}$ | 全部成立 |
| 真素数 | $3$ | $2$ | $+7.00\!\times\!10^{-3}$ | $\mathbf{-5.08\times10^{-2}}$ | $\mathbf{4.8\times10^{-7}}$ | ⛔ 破 |
| 真素数 | $4$ | $2$ | $+6.78\!\times\!10^{-3}$ | $\mathbf{-8.08\times10^{-4}}$ | $\mathbf{5.1\times10^{-15}}$ | ⛔ 破 |
| 真素数 | $4$ | $3$ | $+1.03\!\times\!10^{-2}$ | $\mathbf{-9.26\times10^{-2}}$ | $\mathbf{7.8\times10^{-7}}$ | ⛔ 破 |
| Beurling $\ell=\log2.2$ | $3$ | $2$ | $+8.02\!\times\!10^{-3}$ | $\mathbf{-2.35\times10^{-1}}$ | $\mathbf{2.4\times10^{-6}}$ | ⛔ 破 |
| Beurling $\ell=\log2.2$ | $4$ | $1$–$4$ | $+$ | $+$ | $5.7,\ 3.1\!\times\!10^{-4},\ 2.6\!\times\!10^{-2},\ 2.6\!\times\!10^{-2}$ | 全部成立 |

**读法（$24$ 行，零例外）：**

1. **端点符号与 $m_k^{+}$ 的大小是完全同步的**。端点符号成立的行，$m_k^{+}\ge3.1\times10^{-4}$；端点符号被破的行，$m_k^{+}\le2.4\times10^{-6}$。两组之间**隔着两个数量级、无重叠**。
2. **无原子的对象（纯阿基米德）八行全部成立**——与模型算子的结论一致（模型算子就是无原子的那一端）。
3. **原子把端点符号打掉**：真素数与 Beurling 各有低能级的 $\varphi_k^{+}$ 在端点变号，同时 $m_k^{+}$ 塌掉 $3$–$9$ 个数量级。

⟹ **(EP) 与 $\gamma_0>0$ 不是算术盲的**：它们恰好是原子要破坏的东西。这满足 `RULE-CONTROL-COMPLETENESS`（一条能被控制对象破坏的充分条件，才可能是真内容），并且与 `A-ATOM-KINK-NUM`、`A-SECOND-EIGENFN-TWO-NODES-NUM` 指向**同一个机制**：原子在距端点 $\ell$ 处造折角，折角把端点段的符号翻过去。

⟹ **登记 `A-ENDPOINT-SIGN-CONTROLS-ND-NUM` `NUM`**：在真算子上，$\varphi_k^{+}$ 的端点符号是 $m_k^{+}$ 是否塌陷的**精确预报器**。

---

## 9. 辖域：为什么这不是 A1 的承重件

定理 1 给的是 $A^{\circ}_\lambda=\mathcal L_a+B_\lambda$ 与 $\lVert B_\lambda\rVert\le K_1+\frac{2a}{\pi}(K_2+1)+2\sum c_n$——**随 $a$ 线性增长**。而本文件的窗口是在 $\mathcal L_a$ 上的，谱隙是 $O(1)$ 的。两者对不上：$\lVert B_\lambda\rVert$ 在 $a\gtrsim1$ 就超过谱隙 $\delta=0.59$。所以：

* ✅ 本文件**关掉**的是：模型算子上的 (ND$_\infty$)（定理 5(iii) 那条支线）。
* ⛔ 本文件**没有**给出：真算子上 (ND$_\infty$) 的任何新窗口。真算子的无条件窗口仍是矩判据的 $\lambda^{2}\le2.3664$（定理 7–8）。
* ⛔ 也**不应**把推论 E.1 读成「A1 的无穷维层面被推进了 $\lambda^{2}\le e^{3.1\times10^{4}}$」。§8.4 恰恰说明真算子在 $\lambda^{2}=3$ 就已经破坏了本证书的输入。

---

## 10. 脚本与输出

| 文件 | 内容 |
|---|---|
| `route-a/legacy/attempts/limit/universal-endpoint-certificate--scalars.py` | §2：$b_n,D(n)$ 的两条严格包络路线（`mpmath.iv`） |
| `route-a/legacy/attempts/limit/universal-endpoint-certificate--matrix.py` | §1.1、§3.1：闭式矩阵、$\Lambda_N$、$\lVert \mathsf A_{12}\rVert_{F}^{2}$ |
| `route-a/legacy/attempts/limit/universal-endpoint-certificate--certify.py` | §3.2–§5、§7.2：Schur＋Cholesky＋Davis–Kahan＋窗口＋门槛表 |
| `route-a/legacy/attempts/limit/universal-endpoint-certificate--verifyform.py` | §1.3(a)：实空间核的独立复算 |
| `route-a/legacy/attempts/limit/universal-endpoint-certificate--verifypw.py` | §1.3(b)：逐点方程 (1.1) 的独立复算 |
| `route-a/legacy/attempts/limit/universal-endpoint-certificate--controls.py` | §8.1–§8.3 |
| `route-a/legacy/attempts/limit/universal-endpoint-certificate--arithcontrol.py` | §8.4（真算子，引擎 K） |
| `route-a/legacy/attempts/limit/universal-endpoint-certificate.out.txt` | 全部输出 |

---

