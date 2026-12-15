# 泄漏、近零谱簇与 Weil 型重建：从双矩候选到可消费的误差界



**派生数学补充｜原修订日期 2026-10-16；迁移日期 2026-10-25**

数学来源固定为 `Lorie-nyan/RH@782b04a36528bdd11dd086fec47de896affa2671`。本次记录发布基点为 `main@ca96cf1f9b82840a0e190900f6d4506534736954`，该提交已经收录前两专题；两篇本专题 TeX 原件在这两个提交之间没有变化。GAP2 消费者按该 main 提交的 已删除的 GAP2 历史来源 只读核对，不改变旧证明的来源提交，也不编辑 GAP2 主文。

## 导言：本专题的三个不同输出

[PL] 的核心输出是完整算子的**强残差界和近零谱子空间**；[EG] 的核心输出是固定窗口、固定有限素数集下，完整 Weil 型在光滑向量上的**多项式分级重建**。两者都不是基态识别定理。前者需要区分源函数与求和像、漏量与归一化残差；后者需要区分重建的型值与算子残差、多项式投影与物理空间 Galerkin 截断。本文把这些区别放在实际调用处。

本次必要补充有两组。第一组把 [PL] 中的模态逼近和系数逼近分开使用，证明三模双矩求和像以 $O(\lambda^{-1/2})$ 的对数坐标 $L^2$ 误差趋于与 CCM25 相同的候选，进而允许在主稿的向量识别目标中替换两模候选。第二组把 [EG] 的二次型误差写成真实低空间的完整矩阵误差，给出正则化、Gram 归一化和增长素数集情况下必须支付的预算。这些补充仍没有供给真正的最低方向或补空间谱下界。

**状态约定。** 两篇 TeX 是作者论文稿，来源归档不等于全篇独立复核。本次记录已阅读 [PL] 的域、残差、端点与尾项、传输、非退化、计数及三模方向证明，并阅读 [EG] 的变分、图范数、Gamma–Hermite 传输及重建证明。长证明直接复用；没有再次复制成平行论文。素数 $2$ 的反正弦极限仅作末节的范围说明，不作为本次新估计的前提。所有“本次补证”均为基于所列来源输入的作者推论，**未独立复核、未入正式索引**；既有正式记录保持原状态。本文的 `LR-*` 是局部引用标签，不是新建的正式记录或 GAP2 目标。

<a id="LR-COVERAGE"></a>
### 已有证明覆盖与本稿的增量（`LR-COVERAGE`）

| 内容 | 规范复用目标 | 本稿处理及用途 |
|---|---|---|
| 完整型与自伴实现 | [残差论文][SR] `eq:weil-form`、`lem:strong-domain`；[PL] `lem:closed` 的紧预解增量 | 只统一符号；共同域证明直接引用残差论文 |
| 双矩、端点修正和精确残差 | [PL] `lem:moment-space`；[残差论文][SR] `eq:image-derivative`、`prop:exact-action` 的最后偶投影之前的强身份 | 保留完整输入和输出；共同证明只引用残差论文，双矩块范围不缩窄 |
| 漏量传输、非退化与近零计数 | [PL] `thm:transfer`、`thm:nondeg`、`thm:main` | 保留阈值、范数、常数；不把谱簇当作基态 |
| 三模源方向 | [PL] `thm:m1`、`lem:approx`、`prop:relative-gap`、`prop:direction` | 新补求和像误差与两模候选的连接 |
| 原两模候选的尺度 | [RA] §4，`A-GAP2-CANDIDATE-L2-BOUND` | 复用正式 `THM`；不从变换收敛反推向量范数 |
| 固定有限素数集的完整型重建 | [EG] `prop:variation`、`prop:graph`、`prop:tail`、`thm:reconstruction` | 连续连接证明，新增低空间矩阵和正则化预算 |
| 整个谱投影、实零点与向量选择 | 第二专题 `SM-RITZ-PROJECTION`、`SM-RZ-INPUT`、`SM-RZ-DEGENERATE` | 仅作后续接口；沿用其原有前提和待审边界 |
| 素数 $2$ 的响应极限 | [EG] `thm:arcsine`、`thm:response` | 背景映射；不导入增长素数集或全矩阵估计 |

两篇论文的历史身份及原件哈希来自 [SRC]。旧研究中相关已审子命题、论文原件和本次派生推论是不同层级；没有用论文文件名或导入身份键冒充正式命题 ID，也没有把旧预算的 $\lambda^7$ 静默改成 [PL] 的 $\lambda^5$。

**旧专题稿到论文的对应。** 本次记录另核对 [T2]、[T10]、[V3] 的准确陈述与依赖范围。三者页首记为本地已审；本稿不据此将论文全文或本次补证标为已独立复核。

| 旧稿 | 与论文的重合范围 | 本次记录处置 |
|---|---|---|
| [T2] `T2-UNIT-KERNEL-DIRECTION` | 原三模双矩线的系数、单位源方向和秩一投影误差，对应 [PL] `prop:direction` | 旧稿明确未证明求和像收敛；§4.2—4.5 是本次新增连接，不冒称旧定理结论 |
| [T10] `T10-FIXED-M-POLYNOMIAL-TRANSFER` | 同一正相位双矩空间、完整残差及全部固定 $m$ 的传输 | 旧稿保留 $\lambda^7$ 与端点修正范数 $O(\lambda^{11/2})$；[PL] 的 $\lambda^5$ 使用其较强 $O(\lambda^{7/2})$ 修正界，分开引用 |
| [V3] `V3-FIXED-PARAMETER-RECONSTRUCTION` | 真正 $H_\mathcal P$ 投影、全线零延拓 $H^2$ 范数、显式 $B_{\lambda,\mathcal P}$ 及固定参数完整型重建 | 该部分已被 [EG] `prop:tail`、`thm:reconstruction` 覆盖；本次增量是实际低空间矩阵和联合预算，不另建平行重建定理 |


## 1. 完整对象、两种 Fourier 变换与双矩空间

<a id="LR-OBJECT"></a>
### 1.1 对象和记号（`LR-OBJECT`）

令 $\lambda>1$、$a=\log\lambda$、$I_a=(-a,a)$。本文始终在 $\mathcal H_a=L^2(I_a,dx)$ 上把完整 Weil 算子写作 $A_\lambda$，内积对第二变元线性。乘性空间和酉映射为

$$
\mathcal H_\lambda^{\rm mult}=L^2([\lambda^{-1},\lambda],du/u),
\qquad (Ug)(x)=g(e^x).
$$

[PL] 的 $A_\lambda$ 在乘性空间、$\widetilde A_\lambda$ 在加性空间；本文的 $A_\lambda$ 对应其 $\widetilde A_\lambda$。[EG] 使用对第一变元线性的内积；本文转写混合项时按上述约定极化，实二次型值和范数界不变。

$Z_av$ 表示零延拓。用于整函数识别的变换及其酉版本是

$$
\widehat v(z)=\int_{-a}^{a}v(x)e^{-izx}dx,
\qquad \mathscr FZ_av(t)=(2\pi)^{-1/2}\widehat v(t).
$$

prolate 源空间另用 $\mathcal Ff(\xi)=\int_{\mathbb R}f(t)e^{-2\pi it\xi}dt$。本文不用同一帽号混淆这两个频率尺度。

完整符号、极点和型域为

$$
\Theta_\lambda(t)=\Re\psi_\Gamma(\tfrac14+\tfrac{it}{2})-\log\pi
-2\sum_{2\le q\le\lambda^2}\frac{\Lambda(q)}{\sqrt q}\cos(t\log q),
$$
$$
(\Pi_\lambda v)(x)=\int_{I_a}2\cosh\frac{x-y}{2}\,v(y)dy,
\qquad
\mathcal V_a=\left\{v:\int_{\mathbb R}\log(2+|t|)|\mathscr FZ_av(t)|^2dt<\infty\right\},
$$
$$
\mathfrak w_\lambda[v]=\int_{\mathbb R}\Theta_\lambda(t)|\mathscr FZ_av(t)|^2dt
+\langle v,\Pi_\lambda v\rangle. \tag{1.1}
$$

求和遍历整数，包含全部有效素数幂；$\Lambda$ 是 von Mangoldt 函数。$A_\lambda$ 是该下有界闭型的自伴实现，预解紧；这里不假设非负。反射 $\Gamma v(x)=v(-x)$ 保持型和算子域并与算子交换。闭型、强域与反射接口分别见 [残差论文][SR] `lem:strong-domain`、`eq:reflection`；紧预解见 [PL] `lem:closed` 中保留的紧性证明。型域与算子域不混写。

<a id="LR-MOMENTS"></a>
### 1.2 浓集本征值、漏量与两个精确矩（`LR-MOMENTS`）

在源空间 $L^2(\mathbb R,dt)$ 上，令

$$
P_\lambda^t=\mathbf1_{[-\lambda,\lambda]},\qquad
\widehat P_\lambda^t=\mathcal F^{-1}P_\lambda^t\mathcal F,
\quad K_\lambda=P_\lambda^t\widehat P_\lambda^tP_\lambda^t,
\quad D_\lambda=(1-\widehat P_\lambda^t)P_\lambda^t.
$$

于是 $D_\lambda^*D_\lambda=P_\lambda^t-K_\lambda$。归一化实 prolate 模态记为 $\psi_{j,\lambda}$，零延拓后仍用此名。浓集本征值按完整指标排序：$1>\chi_0>\chi_1>\cdots>0$；在带内

$$
\mathcal F\psi_{j,\lambda}=\kappa_j\psi_{j,\lambda},
\qquad \kappa_j=(-i)^j\sqrt{\chi_j}.
$$

固定整数 $m\ge1$，置 $n_m=4m+4$、$J_m=\{0,4,\ldots,n_m\}$，

$$
S_{\lambda,m}=\operatorname{span}\{\psi_{j,\lambda}:j\in J_m\},
\qquad F_{\lambda,m}=\{f\in S_{\lambda,m}:f(0)=\mathcal Ff(0)=0\}. \tag{1.2}
$$

源函数为偶，$\kappa_j=\sqrt{\chi_j}>0$，但这不意味着其乘性求和像关于 $u\mapsto u^{-1}$ 为偶。两个矩分别是点值与积分；有限 $\lambda$ 时不能以一个矩替代另一个。

**既有结论及直接计算。** $\dim S_{\lambda,m}=m+2$、$\dim F_{\lambda,m}=m$，并且

$$
\|D_\lambda f\|_2^2=\sum_{j\in J_m}|z_j|^2(1-\chi_j),
\qquad
\|D_\lambda f\|_2\le\sqrt{1-\chi_{n_m}}\|f\|_2,
\quad f=\sum_jz_j\psi_{j,\lambda}. \tag{1.3}
$$

证明：$D^*D=P^t-K$ 在正交本征基中对角；偶模态的 $b_j=\psi_{j,\lambda}(0)$ 非零，否则 prolate 常微分方程的唯一性使模态为零。两矩的系数行为 $(b_j)$ 和 $(\kappa_jb_j)$，由于 $\kappa_j$ 两两不同，秩恰为二。[PL] `lem:moment-space` 先陈述足够用的 $\dim F\ge m$，随后注明准确维数；这里的等号没有增加假设。该接口直接服务 `G2-SRC-PL-MOMENTS`。

## 2. 求和像的算子域与精确残差

<a id="LR-BV-DOMAIN"></a>
### 2.1 内部跳跃不妨碍对数阶算子域，但妨碍直接调用 $H^2$ 重建（`LR-BV-DOMAIN`）

定义 $\mathcal E_\lambda f(u)=u^{1/2}\sum_{n\ge1}f(nu)$，$\lambda^{-1}\le u\le\lambda$，并记 $T_\lambda=U\mathcal E_\lambda$。对支于 $[-\lambda,\lambda]$ 的偶输入，实际求和有限。[残差论文][SR] `eq:local-sum-bound` 给全窗界；[PL] `lem:local-bound` 保留任意子窗 $[\alpha,\beta]$ 的增量：

$$
\|\mathcal E_\lambda f\|_{L^2([\alpha,\beta],du/u)}
\le\sqrt{2\lambda/\alpha}\|f\|_2,
\qquad \|T_\lambda\|\le\sqrt2\lambda. \tag{2.1}
$$

若 $f|_{[-\lambda,\lambda]}\in C^1$，令 $x_n=a-\log n$，$n<\lambda^2$。$g=T_\lambda f$ 的零延拓满足

$$
D(Z_ag)=g'(x)dx+g(-a+)\delta_{-a}
-f(\lambda)\sum_{1\le n<\lambda^2}\sqrt{\lambda/n}\,\delta_{x_n}. \tag{2.2}
$$

式 (2.2) 直接引用 [残差论文][SR] `eq:image-derivative`；全部内部接缝、两端点及严格约定 $n<\lambda^2$ 均包括在该式中。其 `lem:strong-domain`、`eq:log-square-domain` 与 `eq:strong-multiplier` 给出 $g\in D(A_\lambda)$ 及同一压缩强作用。该输入适用于这里的整个 $C^1$ 偶源类，故同时覆盖原两模与双矩块，不需要另写域证明。

但是一般 $f(\lambda)\ne0$，(2.2) 包含内部跳跃。即使消去了函数值的跳跃，也不能省略零延拓一阶导数的边界／接口条件而宣称属于 $H^2(\mathbb R)$。第 7 节的重建必须另核该正则性。偶投影保持 $D(A_\lambda)$，不自动保持投影前的范数下界。

<a id="LR-RESIDUAL"></a>
### 2.2 端点修正、全局抵消与外部项（`LR-RESIDUAL`）

设 $f$ 偶、支于 $[-\lambda,\lambda]$、区间内 $C^2$，且 $f(0)=\int f=0$。令

$$
p_\lambda(t)=\mathbf1_{[-\lambda,\lambda]}(t)
\left[\frac52(t/\lambda)^4-\frac32(t/\lambda)^2\right],
\quad \beta=f(\lambda),\quad v=f-\beta p_\lambda.
$$

$p_\lambda(0)=\int p_\lambda=0$、$p_\lambda(\pm\lambda)=1$，故 $v$ 保留双矩且端点为零。[残差论文][SR] `lem:poisson` 同时给 $\mathcal Fv(\xi)=O(\xi^{-2})$、绝对收敛和以下恒等式：

$$
\Phi_v(x)=e^{x/2}\sum_{n\ge1}v(ne^x)
=e^{-x/2}\sum_{n\ge1}\mathcal Fv(ne^{-x}), \tag{2.3}
$$

右侧绝对收敛；$\Phi_v=0$ 于 $[a,\infty)$，于 $-\infty$ 为 $O(e^{3x/2})$。定义分组后的外部尾项

$$
\ell_f(y)=e^{-y/2}\sum_{n\ge1}
\bigl(\mathcal Ff-\beta\mathcal Fp_\lambda\bigr)(ne^{-y}),
\quad y<-a, \tag{2.4}
$$

并在其余位置置零。全部频率自变量大于 $\lambda$。不能先拆成两个未必绝对收敛的级数；二者的 $\sin(2\pi\lambda\xi)/(\pi\xi)$ 首项正是必须相消的部分。

置 $c_q=\Lambda(q)/\sqrt q$、$\nu(r)=e^{-r/2}/(1-e^{-2r})$，对 $x\in I_a$ 定义

$$
\begin{aligned}
X_\infty\ell(x)&=\int_{-\infty}^{-a}\nu(x-y)\ell(y)dy,\\
X_\le\ell(x)&=\sum_{2\le q\le\lambda^2}c_q\ell(x-\log q),\qquad
X_>\ell(x)=\sum_{q>\lambda^2}c_q\ell(x-\log q),\\
X_\Pi\ell(x)&=-\int_{-\infty}^{-a}2\cosh((x-y)/2)\ell(y)dy,
\qquad \mathcal C_\lambda=A_\lambda T_\lambda p_\lambda.
\end{aligned} \tag{2.5}
$$

**未偶投影的完整输出（[残差论文][SR] `prop:exact-action` 的证明；[PL] `thm:residual` 的同一消费者）。** 对每个实 $\lambda>1$ 和上述 $f$，

$$
A_\lambda T_\lambda f=(X_\infty+X_\le+X_>+X_\Pi)\ell_f
+f(\lambda)\mathcal C_\lambda\quad\text{于 }L^2(I_a). \tag{2.6}
$$

**共同证明的唯一来源。** 全局完整消去及其截断极限、绝对收敛由 [残差论文][SR] `lem:global-cancellation`、`app:global-cancellation` 给出，不以 RH 为前提。式 (2.6) 引用该文 `prop:exact-action` 的证明中最后应用 $P_+$ 之前的强恒等式；这里取 $\alpha=f(0)=0$，并把论文的 $X_{\rm pr}$ 分成 $X_\le+X_>$。因此结论保留未投影的 $T_\lambda f$ 和整个双矩源类，包含每个固定 $m$ 的 $F_{\lambda,m}$，不把它缩成论文主定理的原 $0/4$ 候选。域输入仍是 §2.1 的同一个强域，四外项的 $L^2$ 归属引用该文 `prop:exterior`。

$q>\lambda^2$ 不在局部算子 (1.1) 中，却在这里的全局抵消中出现；删去它会改变残差恒等式。极点修正也不能用去极点型代填。该接口服务 `G2-SRC-PL-CLUSTER` 及 `G2-OPEN-LEDGER` 的残差项。

## 3. 从漏量到归一化残差，再到近零谱簇

<a id="LR-TRANSFER"></a>
### 3.1 传输定理与常数（`LR-TRANSFER`）

固定 $m\ge1$，$n=n_m$，定义

$$
\mathsf C_n=(3^{n+1}-1)/\sqrt2,\quad
\Lambda_m^{\rm tr}=\max\left\{3,[n(n+1)]^{1/4},
[\pi^{-1}\log(16\mathsf C_n)]^{1/2}\right\},
$$
$$
E_m=\sqrt{2080(m+2)},\quad W_m=44+20E_m,\quad
B=|\psi_\Gamma(1/4)-\log\pi|+184,\quad C_m=BE_m+8W_m.
$$

对 $\lambda\ge\Lambda_m^{\rm tr}$，下列 [PL] 输入共同成立：

| 输出 | 范围和范数 | 实际证明位置 |
|---|---|---|
| $\lvert f(\lambda)\rvert\le E_m\lambda^{3/2}\lVert D_\lambda f\rVert_2$ | $f\in S_{\lambda,m}$ | `prop:endpoint`，带外延拓 ODE 的短区间下界 |
| $W_f\le W_m\lambda^3\Vert D_\lambda f\Vert _2$ | $W_f=\Vert \xi\mathbf1_{\lvert\xi\rvert>\lambda}(\mathcal Ff-f(\lambda)\mathcal Fp_\lambda)\Vert _2$ | `prop:weighted-tail`，Volterra 方程与共同首项抵消 |
| $\Vert \mathcal C_\lambda\Vert _2\le B\lambda^{7/2}$ | 所有 $\lambda>1$ | [残差论文][SR] `eq:fixed-image-bv`、`eq:pole-norm`；[PL] `prop:C-bound` 保留此原常数与范围的代入 |
| $\Vert \ell_f\Vert _{X_a}\le3W_f$ | $X_a=L^2(( -\infty,-a),e^{-2y}dy)$；双矩输入 | [残差论文][SR] `lem:tail-space`、`eq:tail-space` |
| 四个外部项的范数和 $\le8\lambda\Vert \ell_f\Vert _{X_a}$ | $\lambda\ge3$ | [残差论文][SR] `prop:exterior`、`prop:coarse`；保留原四块分组及 $8\lambda$ 预算 |

因此对 $f\in F_{\lambda,m}$，(2.6) 给

$$
\begin{aligned}
\|A_\lambda T_\lambda f\|_2
&\le\bigl(24W_m\lambda^4+BE_m\lambda^5\bigr)\|D_\lambda f\|_2\\
&\le C_m\lambda^5\|D_\lambda f\|_2. \tag{3.1}
\end{aligned}
$$

这就是 [PL] `thm:transfer` 的合成证明。端点项承担 $\lambda^5$，其余项为 $\lambda^4$；漏量是**振幅** $\sqrt{1-\chi_n}$，不是质量 $1-\chi_n$。一般带外 $L^2$ 范数不控制上述带权 $W_f$，所以传输定理的 prolate 块假设不能省去。

<a id="LR-NONDEGENERACY"></a>
### 3.2 必须独立支付求和像的非退化（`LR-NONDEGENERACY`）

[PL] `thm:nondeg` 给：对每个固定 $m$，存在显式 $c_m^B>0$ 和 $\Lambda_m^B$，使

$$
\|T_\lambda f\|_2\ge c_m^B\|f\|_2
\qquad(f\in S_{\lambda,m},\ \lambda\ge\Lambda_m^B). \tag{3.2}
$$

常数完整列于附录 A。其证明不是从源空间收敛直接推出：先在固定乘性区间 $[R_m,R_m+1]$，以 Hermite 多项式 Gram 行列式建立主项的正下界，控制求和中的 $n\ge2$ 项；再用 [PL] `sec:nondeg` 中 `lem:approx` 的块误差 $O_m(\lambda^{-2})$，结合局部算子范数 $O_m(\lambda^{1/2})$，把误差压到下界以内。完整证明复用 `lem:reference` 至 `thm:nondeg`，不省略远区间的正下界。

(3.2) 的常数不一致于 $m$，它适用于**未投影**的整个正相位源块像。任意取其奇部或偶部后，分母可能变小甚至为零。下节对三模偶投影给出另一条下界依据；不能把该依据自动推广到任意多模投影。

<a id="LR-CLUSTER"></a>
### 3.3 谱簇结论及完整计数证明（`LR-CLUSTER`）

令 $\Lambda_m=\max\{\Lambda_m^{\rm tr},\Lambda_m^B\}$、$\mathcal K_m=C_m/c_m^B$。对 $\lambda\ge\Lambda_m$，空间 $\mathcal L_{\lambda,m}=T_\lambda F_{\lambda,m}$ 维数为 $m$，包含于 $D(A_\lambda)$，而且

$$
\|A_\lambda g\|_2\le\delta_m(\lambda)\|g\|_2,
\qquad \delta_m(\lambda)=\mathcal K_m\lambda^5\sqrt{1-\chi_{4m+4}(\lambda)}.
\tag{3.3}
$$

证明是将 (1.3)、(3.1)、(3.2) 依次合成；后者同时保证求和映射单射。若 $P=\mathbf1_{[-\delta_m,\delta_m]}(A_\lambda)$ 的秩小于 $m$，就存在非零 $g\in\mathcal L_{\lambda,m}$ 满足 $Pg=0$。其谱测度支于 $|t|>\delta_m$，所以

$$
\|A_\lambda g\|_2^2=\int t^2d\mu_g(t)>\delta_m^2\|g\|_2^2,
$$

矛盾。因此该区间内至少有 $m$ 个特征值，**按重数计**。又对任何 $R>0$，

$$
\|(1-\mathbf1_{[-R,R]}(A_\lambda))g\|_2
\le\frac{\delta_m}{R}\|g\|_2. \tag{3.4}
$$

这里只要求 $g\in D(A)$，不要求 $g\in D(A^2)$；后一个算子的型域已经够用。此为 [PL] `lem:counting`、`thm:main`、`cor:approx` 的完整短证明。

这是对一个双侧区间的定位，不断言零点两侧分别存在特征值，不保证这些特征值相异或单重，也不排除区间下方存在更低负谱。例如 $\operatorname{diag}(-1,0)$ 在足够小的零邻域中恰有一个单特征值，但它不是谱底。另一个例子 $A=\operatorname{diag}(-M,M)$、$g=(1,1)/\sqrt2$ 有 $\langle g,Ag\rangle=0$ 而 $\|Ag\|=M$；小二次型值不足以代替 (3.3)。[PL] 关于更小 Rayleigh 商的讨论不能仅从本残差界中读出平方漏量阶，仍需另一个二次抵消估计。

<a id="LR-LEAKAGE-RATES"></a>
### 3.4 有效界与固定指标渐近分开使用（`LR-LEAKAGE-RATES`）

[PL] 的漏量估计部分列三种输入。初等 Hermite 试探空间证明给

$$
1-\chi_n(\lambda)\le8\mathsf C_n e^{-\pi\lambda^2}
\quad\text{当 }\mathsf C_ne^{-\pi\lambda^2}\le\tfrac12.
\tag{3.5}
$$

原稿附录 A 的 Hermite 漏量证明使用完整的 $n+1$ 维 Hermite 试探空间；稀疏指标 $0,4,\ldots,n$ 的空间维数不足以直接估计第 $n$ 个浓集特征值。由 (3.5)，$\delta_m\le\mathcal K_m\sqrt{8\mathsf C_n}\lambda^5e^{-\pi\lambda^2/2}$。

该稿引用 BJK 的有效界，在 $c=2\pi\lambda^2$、$n\le c/2.7$ 下给

$$
1-\chi_n\le\frac7{\sqrt{2\pi}}\frac{(4\pi)^n}{n!}
\lambda^{2n-1}e^{-2\pi\lambda^2},
$$
$$
\delta_m\le\mathcal K_m\sqrt7(2\pi)^{-1/4}\frac{(4\pi)^{n/2}}{\sqrt{n!}}
\lambda^{n+9/2}e^{-\pi\lambda^2}. \tag{3.6}
$$

本次记录核对了尺度代换与指数，并未重新审查 BJK 外部证明；其原出处为 [PL] 所引 arXiv:1804.01257v1 定理 3.2。需要完全沿本文已读自含输入工作时，使用 (3.5) 即可。固定 $n$ 的 Fuchs–Slepian 渐近另给
$1-\chi_n\sim(4\sqrt\pi\,8^n/n!)c^{n+1/2}e^{-2c}$；相应半径为常数乘 $\lambda^{n+11/2}e^{-2\pi\lambda^2}$。该渐近不提供有效起点，也不在 $n=n(\lambda)$ 增长时自动一致。

[PL] `lem:growth` 为其单独的增长维数推论提供 $\log\Lambda_m\le700(4m+5)^4$ 及相应常数增长界；不能只保留指数尾而丢弃这些前因子。本文后续识别只使用固定三模线，不以增长计数替代方向估计。

## 4. 三模双矩候选的求和像识别

<a id="LR-THREE-MODE"></a>
### 4.1 原稿已提供的源方向与系数界（`LR-THREE-MODE`）

取 $m=1$，$j\in\{0,4,8\}$，令 $b_j=\psi_{j,\lambda}(0)$。双矩核的系数可取

$$
d_\lambda=\left(b_0^{-1},-(1+R_\lambda)b_4^{-1},R_\lambda b_8^{-1}\right),
\qquad R_\lambda=\frac{\kappa_0-\kappa_4}{\kappa_4-\kappa_8}>0. \tag{4.1}
$$

把系数代入 $(b_j)$、$(\kappa_jb_j)$ 即核对双矩。归一化 $v_\lambda=d_\lambda/\|d_\lambda\|$，$f_\lambda=\Psi_\lambda v_\lambda$，其中 $\Psi_\lambda$ 的列为这三个模态。源函数 $f_\lambda$ 不依赖各模态的符号选择。

设 $\Phi_j(t)=2^{1/4}(2^jj!)^{-1/2}H_j(\sqrt{2\pi}t)e^{-\pi t^2}$，$V$ 为相应三列的等距合成算子，$v_\infty=(\sqrt3,-2\sqrt2,0)/\sqrt{11}$。则

$$
f_\infty=Vv_\infty=C_0t^2(3-2\pi t^2)e^{-\pi t^2},
\quad C_0=\frac{8\,2^{1/4}\pi}{\sqrt{33}},
\quad f_\infty=-h/H,
$$
$$
h(t)=\frac\pi2t^2(2\pi t^2-3)e^{-\pi t^2},
\qquad H=\|h\|_2=\frac{\sqrt{33}}{16\,2^{1/4}}. \tag{4.2}
$$

以下 [PL] 输入在 $\lambda\ge\lambda_*=2^{15}/\sqrt{2\pi}$ 成立；模态符号按其 Hermite 重叠为正取定。置 $c=2\pi\lambda^2$、$K_*=1024$、$\mathsf D=13045425792/423567974041$，则

$$
\|\Psi_\lambda-P_\lambda^tV\|\le\eta_1\lambda^{-2},
\qquad R_\lambda\le\frac{2\mathsf D}{\sqrt\pi\lambda},
$$
$$
\|v_\lambda-v_\infty\|\le4R_\lambda+8\epsilon_\lambda,
\qquad \epsilon_\lambda=128K_*/c. \tag{4.3}
$$

第一式来自 `lem:approx`，$\eta_1$ 见附录 A；第二式是 `prop:relative-gap`；第三式是 `prop:direction` 证明中归一化系数的估计。其长证明使用 prolate 谱窗口、Riccati 障碍、Wronskian 和 Slepian 恒等式，本文复用准确输出而不重复。合并后原稿给 $\|f_\lambda-f_\infty\|_2=O(\lambda^{-1})$，但把它直接乘 (2.1) 只得到 $O(1)$。下面保留 (4.3) 的两种误差，避免这项损失。

<a id="LR-HERMITE-SUM"></a>
### 4.2 固定 Hermite 参考空间的求和界（`LR-HERMITE-SUM`；本次补证）

**引理。** 若 $g$ 在 $[0,\infty)$ 绝对连续，$g,g'\in L^1(0,\infty)$，则对 $u>0$，

$$
\sum_{n\ge1}|g(nu)|\le u^{-1}\|g\|_{1,+}+\|g'\|_{1,+}. \tag{4.4}
$$

因此，对其偶延拓及任意 $\lambda>1$，

$$
\|T_\lambda P_\lambda^t g\|_2
\le\sqrt\lambda\bigl(\|g\|_{1,+}+\|g'\|_{1,+}\bigr). \tag{4.5}
$$

**证明。** 在每个 $[(n-1)u,nu]$ 上，$u|g(nu)|\le\int|g(t)|dt+u\int|g'(t)|dt$。求和即得 (4.4)，也证明级数绝对收敛。去掉 $nu>\lambda$ 的项不会增加绝对值上界。乘 $u^{1/2}$ 后，两项分别为 $A u^{-1/2}$、$B u^{1/2}$，它们在 $[\lambda^{-1},\lambda]$ 的 $L^2(du/u)$ 范数均以 $\sqrt{\lambda-\lambda^{-1}}$ 为系数。三角不等式给 (4.5)。证毕。

令

$$
L_j=\|\Phi_j\|_{1,+}+\|\Phi_j'\|_{1,+},\qquad
L_H=(L_0^2+L_4^2+L_8^2)^{1/2}<\infty.
$$

于是 $\|T_\lambda P_\lambda^t Vz\|_2\le L_H\sqrt\lambda\|z\|$。这是**固定参考空间**的估计，不是把 $T_\lambda$ 在全部源空间上的 $O(\lambda)$ 范数改成 $O(\sqrt\lambda)$。

<a id="LR-CANDIDATE-ALIGNMENT"></a>
### 4.3 三模求和像的对数坐标 $L^2$ 误差（`LR-CANDIDATE-ALIGNMENT`；本次补证）

在整条对数轴上记 $g_\infty(x)=\mathcal E(f_\infty)(e^x)$，其中 $\mathcal E$ 不截断乘性输出；$g_\lambda=T_\lambda f_\lambda$ 仍只定义于 $I_a$。则，在 (4.3) 的范围内，

$$
\|Z_ag_\lambda-g_\infty\|_{L^2(\mathbb R)}=O(\lambda^{-1/2}). \tag{4.6}
$$

**证明及可追踪误差。** 首先在输出窗口内分解

$$
f_\lambda-P_\lambda^tf_\infty
=(\Psi_\lambda-P_\lambda^tV)v_\lambda
+P_\lambda^tV(v_\lambda-v_\infty).
$$

第一项使用 (2.1)，第二项使用 (4.5)，得

$$
\|T_\lambda(f_\lambda-P_\lambda^tf_\infty)\|_2
\le\frac{\sqrt2\eta_1}{\lambda}
+L_H\sqrt\lambda\,(4R_\lambda+8\epsilon_\lambda). \tag{4.7}
$$

右侧至多为 $\sqrt2\eta_1\lambda^{-1}+A_1L_H\lambda^{-1/2}+A_2L_H\lambda^{-3/2}$，其中
$A_1=8\mathsf D/\sqrt\pi$、$A_2=1024K_*/(2\pi)$。这里只使用已经分别给出的块误差和系数误差。

还须补上输入截断和输出窗口尾项。对 $t\ge1$，设 $D_0=2\pi C_0$、$w(t)=D_0t^4e^{-\pi t^2}$。则 $|f_\infty(t)|\le w(t)$，$w$ 递减，且

$$
\sum_{nu>\lambda}|f_\infty(nu)|
\le w(\lambda)+u^{-1}\int_\lambda^\infty w(t)dt.
$$

两次递推积分给 $\int_\lambda^\infty t^4e^{-\pi t^2}dt\le\lambda^4e^{-\pi\lambda^2}$（$\lambda\ge1$）。因此原窗口内丢掉的输入尾项的范数至多

$$
2D_0\lambda^{9/2}e^{-\pi\lambda^2}. \tag{4.8}
$$

由于 $\mathcal Ff_\infty=f_\infty$、$f_\infty(0)=\int f_\infty=0$，Schwartz 类的 Poisson 公式给 $\mathcal E(f_\infty)(u)=\mathcal E(f_\infty)(1/u)$。对 $u\ge1$，同一求和界给
$|\mathcal E(f_\infty)(u)|\le2D_0u^{9/2}e^{-\pi u^2}$。于是窗口外两条尾的总 $L^2$ 范数至多

$$
2\sqrt2D_0\left(\int_\lambda^\infty u^8e^{-2\pi u^2}du\right)^{1/2}. \tag{4.9}
$$

(4.7)—(4.9) 相加定义显式上界 $e_\lambda=O(\lambda^{-1/2})$，证明 (4.6)。常数只用固定三模及所列 [PL] 常数，不藏入随 $\lambda$ 变化的高阶块参数。证毕。

该证明补足 `G2-SRC-PL-MOMENTS` 中已经明确列出的“源方向极限不能直接传过求和”的缺失接口。它并未比较任何真实本征向量。

<a id="LR-PARITY-RESIDUAL"></a>
### 4.4 偶候选、尺度及强残差可以同时保留（`LR-PARITY-RESIDUAL`；本次补证）

令 $\mathsf E_+=(1+\Gamma)/2$，在主文相同尺度上定义

$$
q^{(3)}_\lambda=-H\mathsf E_+g_\lambda,
\qquad k(x)=\mathcal E(h)(e^x).
$$

$k=-Hg_\infty$ 为实偶非零函数；(4.6) 和正交投影的压缩性给

$$
\|Z_aq^{(3)}_\lambda-k\|_2\le H e_\lambda=O(\lambda^{-1/2}),
\qquad \|q^{(3)}_\lambda\|_2\longrightarrow k_0:=\|k\|_2>0. \tag{4.10}
$$

$k_0>0$ 也可不用零点论证：$h(t)>0$ 于 $t\ge1$，所以 $\mathcal E(h)(u)>0$ 于 $u\ge1$。候选实偶性来自显式投影，不由源模态的正相位推断。

反射与完整算子交换，且 §2.1 已给域归属。因此对 $\lambda\ge\max\{\lambda_*,\Lambda_1^{\rm tr}\}$，

$$
q^{(3)}_\lambda\in D(A_\lambda),\qquad
\|A_\lambda q^{(3)}_\lambda\|_2
\le H C_1\lambda^5\sqrt{1-\chi_8(\lambda)}. \tag{4.11}
$$

只有当 $He_\lambda\le k_0/2$ 后，才可进一步用
$\|q^{(3)}_\lambda\|\ge k_0/2$ 将右侧除以候选范数。这个投影后的下界来自 (4.10)，不是从未投影的 (3.2) 直接继承。

[RA] §4 的正式 `A-GAP2-CANDIDATE-L2-BOUND` 给主稿两模偶候选 $q_\lambda$ 的零延拓也以 $O(\lambda^{-1/2})$ 趋于 $k$。于是

$$
\|q^{(3)}_\lambda-q_\lambda\|_{L^2(I_a)}=O(\lambda^{-1/2})
=o((\log\lambda)^{-1/2}). \tag{4.12}
$$

**对主稿的精确后果。** 在保留同一所选真实基态与标量 $d_j$ 时，沿任意 $\lambda_j\to\infty$，(G2-V) 用 $q_\lambda$ 或 $q^{(3)}_\lambda$ 表述彼此等价：由 (4.12) 两次使用三角不等式即可。这里替换的是候选，不是将候选宣布为基态。`G2-OPEN-LEDGER` 的候选比较项因此获得一个待独立复核的具体补证，而最低方向与补空间分离仍待供给。

<a id="LR-CANDIDATE-STRIP"></a>
### 4.5 三模候选的复域极限仍是候选极限（`LR-CANDIDATE-STRIP`；本次补证）

在本文变换约定下，已有归一化为 $\widehat k(z)=\Xi(z)/4$；$H$ 和 (4.2) 的负号均已计入 $q^{(3)}_\lambda$。对任意固定 $0\le\sigma<1/2$，有

$$
\sup_{|\Im z|\le\sigma}
\left|\widehat{q^{(3)}_\lambda}(z)-\Xi(z)/4\right|\longrightarrow0. \tag{4.13}
$$

**证明。** 在 $I_a$ 内，Cauchy–Schwarz 的常数为

$$
C(a,\sigma)=\begin{cases}\sqrt{2a},&\sigma=0,\\
[\sinh(2\sigma a)/\sigma]^{1/2},&\sigma>0.
\end{cases}
$$

乘以 (4.10) 的误差后，分别为 $O(\sqrt{\log\lambda}\lambda^{-1/2})$ 和 $O_\sigma(\lambda^{\sigma-1/2})$，均趋零。窗口外的加权 $L^1$ 尾由上一节的 Gaussian 界及反射对称控制：它至多为常数乘 $\int_\lambda^\infty u^{\sigma+7/2}e^{-\pi u^2}du$。故此误差对全部实部一致趋零。证毕。

(4.13) 没有证明 $\widehat{q^{(3)}_\lambda}$ 的零点全实。一个趋于 $\Xi/4$ 的偶候选与一个小强残差，仍不构成 Hurwitz 的 RH 证明；还须让实零点机制覆盖主文识别的那一真实基态。

## 5. Euler–Gamma 权的变分如何给出完整 Weil 型

<a id="LR-VARIATION"></a>
### 5.1 固定有限素数集的准确恒等式（`LR-VARIATION`）

设 $\mathcal P$ 为有限素数集，$\sigma>0$，定义

$$
\mathcal L_\mathcal P(s)=\pi^{-s/2}\Gamma(s/2)\prod_{p\in\mathcal P}(1-p^{-s})^{-1},
\quad w_{\mathcal P,\sigma}(t)=|\mathcal L_\mathcal P(\sigma+it)|^2,
$$
$$
V_{\mathcal P,\sigma}(t)=\partial_\sigma\log w_{\mathcal P,\sigma}(t)
=\Re\psi_\Gamma((\sigma+it)/2)-\log\pi
-2\sum_{p\in\mathcal P}\sum_{k\ge1}(\log p)p^{-k\sigma}\cos(kt\log p). \tag{5.1}
$$

权不归一化为概率测度。在 $\sigma=1/2$ 处简写 $L_\mathcal P,w_\mathcal P,V_\mathcal P$，并置 $H_\mathcal P=L^2(\mathbb R,w_\mathcal Pdt)$。对 $v\in C_c^\infty(I_a)$，令 $u_v=\widehat v/L_\mathcal P$，则
$\|u_v\|_{H_\mathcal P}=\sqrt{2\pi}\|v\|_2$。

**[EG] `prop:variation`。** 若 $\mathcal P$ 包含全部 $p\le\lambda^2$，则

$$
\mathfrak w_\lambda[v]
=\frac1{2\pi}\int V_\mathcal P|u_v|^2w_\mathcal Pdt+\langle v,\Pi_\lambda v\rangle
=\left.\partial_\sigma\frac1{2\pi}\int |u_v|^2w_{\mathcal P,\sigma}dt\right|_{1/2}
+\langle v,\Pi_\lambda v\rangle. \tag{5.2}
$$

求导时 $u_v$ **保持固定**；若把它随 $\sigma$ 同时改为 $\widehat v/\mathcal L_\mathcal P(\sigma+it)$，被积谱质量便恒定，得到的是另一个、不能用于此处的导数。

**证明。** (5.1) 的 Euler 级数对固定有限 $\mathcal P$ 及 $\sigma\ge\sigma_0>0$ 绝对一致收敛。$|\widehat v|^2$ 的反 Fourier 变换是支于 $(-2a,2a)$ 的自相关，故 $p^k>\lambda^2$ 的余弦积分为零。剩余项恰为 (1.1) 的所有有效素数幂。Stirling 控制和 $\widehat v$ 的快速衰减使谱质量的微分可入积分。[EG] `prop:variation` 的证明及其先行权估计给出完整支配界。极点项单独加回，证明 (5.2)。

这是支撑受限的积分恒等式，**不是** $V_\mathcal P=\Theta_\lambda$ 的点态恒等式；允许额外素数不影响原向量上的等式，但会影响下面投影重建的常数和矩阵。

<a id="LR-POLYNOMIAL-TRUNCATION"></a>
### 5.2 多项式分级不是物理区间上的 Ritz 空间（`LR-POLYNOMIAL-TRUNCATION`）

令 $R_N$ 为 $H_\mathcal P$ 到次数不超过 $N$ 的多项式空间的正交投影，定义

$$
\mathfrak w_{\lambda,N}^{\mathcal P}[v]
=\frac1{2\pi}\int V_\mathcal P|R_Nu_v|^2w_\mathcal Pdt
+\langle v,\Pi_\lambda v\rangle. \tag{5.3}
$$

这里极点按**原来的物理向量** $v$ 精确保留。原向量的支撑消去高素数幂，但 $R_Nu_v$ 一般不再对应一个支在 $I_a$ 的物理向量，所以 (5.3) 中必须保留 $V_\mathcal P$ 的**全部**素数幂。用 $\Theta_\lambda$ 替换它，会定义另一个截断，不能直接引用原误差证明。参见 [EG] `rem:beyond`。

若 $p_n$ 是 $w_\mathcal P$ 的正交归一多项式，$c_n(v)=\langle p_n,u_v\rangle_{H_\mathcal P}$，则 (5.3) 的积分是 $c(v)^*\mathsf V_Nc(v)/(2\pi)$，其中
$\mathsf V_{ij}=\int p_ip_jV_\mathcal Pw_\mathcal Pdt$。它重建物理向量上的型值，既不是 $A_\lambda$ 在 Fourier 空间 $E_N$ 上的型限制，也不赋予 $\mathsf V_N$ 的最低特征值以完整 Weil 谱底的意义。物理子空间的 Gram 矩阵仍需另算。

## 6. 完整型重建的证明链和低空间矩阵误差

<a id="LR-RECONSTRUCTION"></a>
### 6.1 固定窗口的有效重建（`LR-RECONSTRUCTION`）

记 $Q_\mathcal P=\prod_{p\in\mathcal P}p$、$d_\pm=\prod_{p\in\mathcal P}(1\pm p^{-1/2})$、$\kappa_\mathcal P=d_+/d_-$，

$$
B_{\lambda,\mathcal P}=\kappa_\mathcal P\lambda^2
\left[\frac{Q_\mathcal P^2}{2\pi}\left(\frac74+\sqrt2\right)+2\pi\right],
\quad C_\mathcal P=|\psi_\Gamma(1/4)-\log\pi|+4
+2\sum_{p\in\mathcal P}\frac{\log p}{\sqrt p-1},
$$
$$
G_{N,\mathcal P}=C_\mathcal P+\tfrac12\log(e+16\kappa_\mathcal P^2(N+1)^2),
\qquad
\mathcal R_N(\lambda,\mathcal P)=
\frac{B_{\lambda,\mathcal P}(G_{N,\mathcal P}+C_\mathcal P+2)}{4N+5}.
$$

**[EG] `thm:reconstruction`。** 对每个固定 $\lambda>1$、每个包含全部有效素数的有限 $\mathcal P$、全部 $N\ge0$，

$$
|\mathfrak w_{\lambda,N}^{\mathcal P}[v]-\mathfrak w_\lambda[v]|
\le\mathcal R_N(\lambda,\mathcal P)\|Z_av\|_{H^2(\mathbb R)}^2. \tag{6.1}
$$

起初 $v\in C_c^\infty(I_a)$，再按 $H^2(\mathbb R)$ 闭包延拓。范数固定为
$\|v\|_{H^2}^2=\|v\|_2^2+2\|v'\|_2^2+\|v''\|_2^2$。在此正则性单位球上，误差为 $O_{\lambda,\mathcal P}(\log(N+2)/(N+1))$。

**连续证明链。** 首先，Meixner–Pollaczek 的三项递推与权的比较
$d_+^{-2}w_\varnothing\le w_\mathcal P\le d_-^{-2}w_\varnothing$
给 $\|tp\|_{H_\mathcal P}\le2\kappa_\mathcal P(N+1)\|p\|_{H_\mathcal P}$。digamma 级数给 $V_\mathcal P$ 与 $\frac12\log(e+4t^2)$ 相差至多 $C_\mathcal P$；对 $\log^2$ 使用 Jensen 不等式后得到

$$
\|V_\mathcal PR_Nu\|_{H_\mathcal P}\le G_{N,\mathcal P}\|u\|_{H_\mathcal P},
\quad
\|V_\mathcal Pu_v\|_{H_\mathcal P}\le\sqrt{2\pi}(C_\mathcal P+2)\|v\|_{H^2}. \tag{6.2}
$$

第二步，把有限 Euler 分母写成有限平移：

$$
z_v(x)=\sum_{d\mid Q_\mathcal P}\frac{\mu(d)}{\sqrt d}\,v(x-\log d),
\quad u_v=\widehat z_v/L_\varnothing,
\quad\operatorname{supp}z_v\subset[-a,a+\log Q_\mathcal P],
\quad\|z_v\|_{H^2}\le d_+\|v\|_{H^2}.
$$

[EG] 重建证明中的酉变换 $\mathcal Uz(y)=(2|y|)^{-1/2}z(\log(\sqrt{2\pi}/|y|))$ 把 Gamma 多项式分级变成偶 Hermite 分级；谐振子的拉回表达式为

$$
\mathcal Kz=-\frac{e^{2x}}{2\pi}(z''+2z'+3z/4)+2\pi e^{-2x}z. \tag{6.3}
$$

其支撑上的 $e^{2x}$ 正是 $Q_\mathcal P^2$ 因子的来源。用 (6.3) 控制 Hermite 系数，第一项被略去的偶 Hermite 特征值为 $4N+5$；再用真正 $H_\mathcal P$ 投影的最佳逼近性，得

$$
\frac{\|(1-R_N)u_v\|_{H_\mathcal P}}{\sqrt{2\pi}}
\le\frac{B_{\lambda,\mathcal P}}{4N+5}\|v\|_{H^2}. \tag{6.4}
$$

这里用 Gamma–Hermite 构造的是一个比较多项式，不是将 $H_\mathcal P$ 的 $R_N$ 偷换成空素数权的投影。完整变换计算和 Bessel 估计见 [EG] `prop:tail` 及其先行 Gamma–Hermite 变换证明。

最后令 $p=R_Nu_v$、$e=u_v-p$。原向量的极点项精确相消，而

$$
\mathfrak w_{\lambda,N}^{\mathcal P}[v]-\mathfrak w_\lambda[v]
=-\frac1{2\pi}\Re\langle e,V_\mathcal P(u_v+p)\rangle_{H_\mathcal P}. \tag{6.5}
$$

代入 (6.2)、(6.4) 和 Cauchy–Schwarz 即得 (6.1)。这保留了原论文实际使用的无界乘子图范数控制；仅有投影的无速率强收敛不足以得到 (6.1)。

<a id="LR-MATRIX-BUDGET"></a>
### 6.2 物理低空间中的全矩阵重建（`LR-MATRIX-BUDGET`；本次补证）

**命题。** 取线性无关物理向量 $w_1,\ldots,w_r$，其零延拓属于上述 $H^2$ 闭包。令 $S z=\sum_i z_iw_i$，并置

$$
G_{ij}=\langle w_i,w_j\rangle_{L^2},\qquad
H_{ij}=\langle Z_aw_i,Z_aw_j\rangle_{H^2},
\quad M_{ij}=\mathfrak w_\lambda[w_i,w_j],
\quad M_{N,ij}=\mathfrak w_{\lambda,N}^{\mathcal P}[w_i,w_j].
$$

型按内积约定作 Hermitian 极化，$G>0$。则

$$
-\mathcal R_N H\le M_N-M\le\mathcal R_N H,
$$
$$
\|G^{-1/2}(M_N-M)G^{-1/2}\|
\le\mathcal R_N\,\|G^{-1/2}HG^{-1/2}\|. \tag{6.6}
$$

**证明。** 对任意复向量 $z$，(6.1) 作用于 $Sz$ 得
$|z^*(M_N-M)z|\le\mathcal R_N z^*Hz$，这就是两个 Loewner 不等式。作合同变换并对单位球取上确界，得到 (6.6)。证毕。

令 $\mathfrak S=\|G^{-1/2}HG^{-1/2}\|$。真实、重建低空间矩阵的每个归一化特征值相差至多 $\mathcal R_N\mathfrak S$，这是有限维 min–max 的直接推论。若讨论方向，还须和所需的**真实低矩阵谱隙**比较，再加上补空间 Schur 修正。$(6.6)$ 同时控制对角和全部混合项，不允许只用对角响应代替；$\mathfrak S$ 记录物理 Gram 条件数及 Sobolev 代价，可能随 $\lambda,r$ 增长。

该结果可以直接用于 `G2-PLAN-EFFECTIVE` 的 $P_\lambda A_\lambda P_\lambda$ 计算部分，但未估计 $Q_\lambda A_\lambda P_\lambda$ 或完整 $Q_\lambda A_\lambda Q_\lambda$。有限空间的准确矩阵仍只是一个低块，不是全算子的谱下界。

## 7. 正则性与增长素数集：两篇论文之间不能略去的预算

<a id="LR-H2-BRIDGE"></a>
### 7.1 $H^2$ 正则化必须同时控制域、型值和强残差（`LR-H2-BRIDGE`；本次补证）

零延拓属于 $H^2(\mathbb R)$ 要求区间函数属于 $H^2(I_a)$ 且 $v(\pm a)=v'(\pm a)=0$；若有内部分片接口，还要求函数值和一阶导数的迹匹配。这些都是分布导数不含 Dirac 及其导数的必要条件，并在一维分片 $H^2$ 情形足够。$H^2$ 支撑类可以用先收缩支撑再磨光在 $H^2$ 中逼近，故确为 (6.1) 所用的闭包。

(2.2) 的求和像通常不满足这些条件。因此不能把 [PL] 的候选直接代入 (6.1)，也不能把 $\|v\|_{H^2(I_a)}$ 当作 $\|Z_av\|_{H^2(\mathbb R)}$。

**可使用的合成界。** 设 $v\in D(A_\lambda)$，已构造 $\widetilde v$，其零延拓属于 (6.1) 的 $H^2$ 类，且

$$
\varepsilon=\|\widetilde v-v\|_2,
\quad d=\|A_\lambda\widetilde v-A_\lambda v\|_2,
\quad S_2=\|Z_a\widetilde v\|_{H^2}.
$$

则

$$
\|A_\lambda\widetilde v\|_2\le\|A_\lambda v\|_2+d,
$$
$$
|\mathfrak w_{\lambda,N}^{\mathcal P}[\widetilde v]-\mathfrak w_\lambda[v]|
\le\mathcal R_N S_2^2+\varepsilon\bigl(2\|A_\lambda v\|_2+d\bigr). \tag{7.1}
$$

**证明。** 第一式是三角不等式。第二式在 (6.1) 外再用
$\mathfrak w[\widetilde v]-\mathfrak w[v]=\langle\widetilde v-v,A\widetilde v\rangle+\langle Av,\widetilde v-v\rangle$，取绝对值即可。若使用中心能量残差 $A-\rho$，同样先写出该残差的图范数误差再使用。证毕。

(7.1) 是有条件的误差合成，不宣称对本候选已经取得所需一致正则化速率。单独 $\varepsilon\to0$ 不控制 $d$，磨光尺度缩小时 $S_2$ 还可能发散；这三个量与 $\mathcal R_N$ 必须一起进入 `G2-OPEN-LEDGER`。

<a id="LR-MISSING-PRIMES"></a>
### 7.2 缺失有效素数产生有符号的真实差项（`LR-MISSING-PRIMES`；本次明写）

若 $\mathcal P$ 未包含所有 $p\le\lambda^2$，定义 $\mathfrak w_\lambda^{\mathcal P}$ 为 (5.2) 右侧，令 $C_v(s)=\int\overline{Z_av(x)}Z_av(x+s)dx$。由同一自相关计算，

$$
\mathfrak w_\lambda[v]-\mathfrak w_\lambda^{\mathcal P}[v]
=-2\sum_{\substack{p\notin\mathcal P,\ k\ge1\\p^k\le\lambda^2}}
\frac{\log p}{p^{k/2}}\Re C_v(k\log p), \tag{7.2}
$$
$$
|\mathfrak w_\lambda[v]-\mathfrak w_\lambda^{\mathcal P}[v]|
\le2\sum_{\substack{p\notin\mathcal P,\ k\ge1\\p^k\le\lambda^2}}
\frac{\log p}{p^{k/2}}\|v\|_2^2.
$$

这是准确差项及一个保守上界，不是正型误差或随窗口自动消失的尾项。一个固定有限素数集最终会漏掉有效素数；多项式次数 $N\to\infty$ 只能重建其自身的局部数据，不能消除 (7.2)。相反，原向量上的超阈素数幂为零，与投影向量中必须保留的全部素数幂，是两个不同的事实。

<a id="LR-GROWING-PRIMES"></a>
### 7.3 可核对的联合极限充分条件（`LR-GROWING-PRIMES`；本次补证）

固定参数重建不自动给任意联合极限，但其显式常数允许选择一条受控对角序列。令 $\lambda_j\to\infty$，每个 $\mathcal P_j$ 有限并包含 $p\le\lambda_j^2$，且 $v_j$ 满足相应 $H^2$ 条件。记 $S_j=\|Z_{a_j}v_j\|_{H^2}$。足够的条件就是

$$
\mathcal R_{N_j}(\lambda_j,\mathcal P_j)S_j^2\longrightarrow0. \tag{7.3}
$$

对低空间矩阵把 $S_j^2$ 换成 (6.6) 的 $\mathfrak S_j$。若目标误差为 $\tau_j>0$，可以不求解对数不等式而使用 [EG] `cor:threshold`：

$$
D_\mathcal P=2C_\mathcal P+2+\tfrac12\log(e+16\kappa_\mathcal P^2),
\quad K_{\lambda,\mathcal P}=\tfrac14B_{\lambda,\mathcal P}(D_\mathcal P+2/e),
\quad\mathcal R_N\le\frac{K_{\lambda,\mathcal P}}{\sqrt{N+1}}.
$$

因此取

$$
N_j\ge\left\lceil\bigl(K_{\lambda_j,\mathcal P_j}S_j^2/\tau_j\bigr)^2\right\rceil
\tag{7.4}
$$

就保证型值误差至多 $\tau_j$；矩阵版本同样替换 $S_j^2$。证明仅将显式上界代入 (6.1) 或 (6.6)。阈值可能极大，它是充分选择，不是最优复杂度，也不证明任意预选次数序列有效。

$B_{\lambda,\mathcal P}$ 中有 $Q_\mathcal P^2$、$\kappa_\mathcal P$ 和 $\lambda^2$，$C_\mathcal P$ 也依赖全部素数。[EG] `thm:reconstruction` 后的参数依赖说明用素数定理说明最小选择 $\mathcal P=\{p\le\lambda^2\}$ 时 $B=\exp((2+o(1))\lambda^2)$；本文不需要该渐近来证明 (7.3)—(7.4)，直接使用显式有限乘积即可。候选的正则化或 Gram 代价还须另外相乘，不能只计 $B$。

## 8. 固定素数 $2$ 的反正弦极限：保留的范围与未消费内容

<a id="LR-FIXED-PRIME-RESPONSE"></a>
### 8.1 单素数结果不是增长素数集或完整矩阵控制（`LR-FIXED-PRIME-RESPONSE`）

[EG] 的另一半仅取 $\mathcal P=\{2\}$、$\sigma\in[1/4,3/4]$。在空素数 Meixner–Pollaczek 基中定义辅助矩阵 $K_n(\sigma)$，$\|K_n\|\le\vartheta<1$，并置归一化逆 Gram 末对角
$d_n=((I-K_n)^{-1})_{nn}$。令 $q=2^{-\sigma}$、$\varsigma=(1-q^2)^2/(1+q^2)$，则原稿的精确代数关系为

$$
\frac{a_n(\{2\},\sigma)}{a_n(\varnothing,\sigma)}
=\sqrt{\frac{d_n}{d_{n+1}}},
\qquad
\frac{\gamma_n(\{2\},\sigma)}{\gamma_n(\varnothing,\sigma)}
=\sqrt{\varsigma d_n}. \tag{8.1}
$$

`thm:arcsine` 陈述 $d_n\to d_\infty$ 在该闭 $\sigma$ 区间的 $C^1$ 范数中有效收敛，且极限有正上下界；“有效”是可计算精度阈值，**没有抽出关于 $n$ 的衰减速率**。极限级数的项是有序投影乘积：非零累积频率用反正弦谱投影，零累积频率用坐标半空间投影，而不是恒等算子。不能忽略次序而换成一个 Toeplitz 模型。

由 (8.1) 及 $C^1$ 收敛，`thm:response` 得
$\partial_\sigma\log(a_n(\{2\},\sigma)/a_n(\varnothing,\sigma))\to0$ 一致成立。`lem:response` 又给

$$
2\partial_\sigma\log a_n=\mathsf V_{n+1,n+1}-\mathsf V_{nn}. \tag{8.2}
$$

这只是相邻对角响应关系。它不控制完整非对角块，不控制有限低空间与无限补空间的耦合；更不将固定 $\{2\}$ 的 $C^1$ 极限变成增长素数集的估计。将其按 (5.2) 解释为完整物理窗口的输入时，仍须遵守全部有效素数条件；原稿采用的窗口为 $1<\lambda<\sqrt3$，不是 $\lambda\to\infty$。

本节只作已存在论文的准确范围映射，长篇反正弦／有序词极限证明未在本次记录重新独立审查，未被 (4.6) 或 (6.6) 消费。二阶级数项与 Toeplitz 预测不同，也不逻辑蕴含整个 $d_\infty\ne1/\varsigma$；原稿没有证明后一断言。数值拟合速率亦不进入本文的定理输入。

## 9. GAP2 的实际衔接与交接

<a id="LR-GROUND-INTERFACE"></a>
### 9.1 已有候选替换之后，真正还需证明什么（`LR-GROUND-INTERFACE`）

设 $q=q^{(3)}_\lambda$，充分大参数时以 (4.10) 归一化 $v=q/\|q\|$。由 (4.11) 得到强残差上界；但对主文 `G2-TOOL-SCHUR`，还必须证明完整补空间的压缩算子 $B_\lambda=Q_\lambda A_\lambda Q_\lambda$ 满足

$$
B_\lambda\ge\beta_\lambda I,\quad\beta_\lambda>\rho_\lambda:=\langle v,A_\lambda v\rangle,
\qquad
\|q\|\frac{\|Q_\lambda A_\lambda v\|}{\beta_\lambda-\rho_\lambda}
=o((\log\lambda)^{-1/2}). \tag{9.1}
$$

这里 $Q_\lambda=I-|v\rangle\langle v|$；其完整奇偶补空间均须被覆盖。若 (9.1) 成立，主文已有 Schur 方向公式与偶性推论给真实单偶基态及 (G2-V)，再按其已列实零点接口继续。本文没有证明 (9.1) 的下界或比率。

多模情况下，(6.6) 可帮助控制真实低块，但完整有效算子仍为
$PAP-PAQ(QAQ-E)^{-1}QAP$；它的能量依赖、自能修正、补空间可逆性和最低方向均不可删去。即使 (3.4) 将候选空间放进一个近零谱簇附近，也必须再识别簇内所选方向并排除更低谱。单性需要时按第二专题的固定参数结构使用，不重新建立一个无关的全参数 NX 前置任务。

<a id="LR-HANDOFF"></a>
### 9.2 交接说明（`LR-HANDOFF`）

本次记录完成泄漏—强残差—非退化—近零计数，以及 Euler–Gamma 变分—多项式尾界—完整型重建两条连续技术链。两篇 TeX 的已有长证明不再重写，正则性、归一化、参数常数和素数集条件在调用处保留。第一、第二专题正文以及其已有映射行保持不变。

**新增的可用补充。** `LR-HERMITE-SUM`、`LR-CANDIDATE-ALIGNMENT`、`LR-PARITY-RESIDUAL`、`LR-CANDIDATE-STRIP` 提供三模候选与主文两模候选的 $O(\lambda^{-1/2})$ 比较、偶投影后的非退化和相应残差；`LR-MATRIX-BUDGET` 提供全混合矩阵误差；`LR-H2-BRIDGE`、`LR-MISSING-PRIMES`、`LR-GROWING-PRIMES` 提供不可略去的正则化、缺素数差项和联合极限预算。全部新增内容保持“本次补证，未独立复核，未入正式索引”。

| 主会话既有消费者 | 可接入的本稿标签 | 接入后的准确变化 |
|---|---|---|
| `G2-SRC-PL-MOMENTS` | `LR-MOMENTS`、`LR-THREE-MODE`、`LR-CANDIDATE-ALIGNMENT` | 三模源方向之外补上求和像比较，不升级为基态识别 |
| `G2-SRC-PL-CLUSTER` | `LR-BV-DOMAIN`、`LR-RESIDUAL`、`LR-TRANSFER`、`LR-CLUSTER` | 明确算子域、强范数、真实漏量和计数范围 |
| `G2-RED-LOG-L2` | `LR-PARITY-RESIDUAL` | 候选可在两模与三模偶像之间等价替换；仍需真实基态误差 |
| `G2-PLAN-EFFECTIVE`、`G2-COR-CLUSTER-BUDGET` | `LR-RECONSTRUCTION`、`LR-MATRIX-BUDGET` | 为光滑实际低空间提供矩阵误差，不供给补空间下界 |
| `G2-OPEN-LEDGER` | `LR-H2-BRIDGE`、`LR-GROWING-PRIMES`、`LR-GROUND-INTERFACE` | 分列正则化、Sobolev／Gram 代价、素数集和谱分离预算 |

这些都是按当前主文标签提出的修改建议，本会话未编辑 `已删除的 GAP2 历史来源`。特别是主文“三模候选仍需与 $q_\lambda$ 比较”的句子可以加入本次待复核补证，而不能直接改成“已证明真实最低方向”。

发现并处理的边界包括：原强残差预算 $\lambda^5$ 不与旧来源 $\lambda^7$ 混写；求和像的 BV 域不等于重建的零延拓 $H^2$ 域；双侧区间计数不意味着两种符号都出现；固定素数 $2$ 的对角响应不等于增长素数集的完整型控制；第二级数项之差不决定整个极限之差。未发现需要在本次记录静默改动原件的理由，原件、旧 attempts、正式索引及证书均保留。

尚未完成的是 GAP2 所需真实低方向识别、完整谱分离和最终残差比率；若采用退化基态路线，还须按照第二专题给出所选向量继承实零点的证明。相关 O 系列、SB 系列及不被上述链直接消费的长篇背景，不纳入本次记录整理范围。

## 附录 A：固定 $m$ 的非退化常数

此附录转写 [PL] `sec:nondeg` 的常数定义及 `thm:nondeg` 的阈值，目的是使 (3.2)—(3.3) 可按原量词调用，并非新的常数优化。置 $n=4m+4$、$d=n+1$、$q_0=2n+3$，

$$
\begin{gathered}
R_m=16d^2,\qquad \mathfrak A_n=2d\,n!\,6^n,\qquad
\Delta_n=[(2n+1)2^{2n}d^n]^{-d},\\
\mathfrak T_n=d\mathfrak A_n^2(2R_m)^{2n},\qquad
\epsilon_n=(\Delta_n\mathfrak T_n^{-n})^{1/2},\qquad
s_m=\tfrac12\epsilon_ne^{-4(R_m+1)^2},\qquad c_m^B=s_m/2,\\
\mathfrak K_n=(2n+7)^2+(2n+3)^2,\qquad
\eta_m=\frac{3\mathfrak K_n\sqrt{m+2}}{2\pi},\qquad
\Lambda_m^{\rm app}=\left(\frac{4096q_0^3}{2\pi}\right)^{1/2},\\
\Lambda_m^B=\max\left\{\Lambda_m^{\rm app},R_m+1,
\left(\frac{2\sqrt{2/R_m}\eta_m}{s_m}\right)^{2/3}\right\}.
\end{gathered}
$$

三模线有独立的较好输入 [PL] `prop:m1-nondeg`：$\lambda\ge2^{32}$ 时 $\|T_\lambda f\|\ge\|f\|/6$，$f\in F_{\lambda,1}$。它仍是投影前的下界；§4.4 的偶投影下界使用另一条已经写明的论证。对 $m=1$，$72^{1/4}<3$ 且 $[\pi^{-1}\log(16\mathsf C_8)]^{1/2}<3$，故定义确给 $\Lambda_1^{\rm tr}=3$。本稿保留完整阈值定义，便于区别源方向、传输和非退化各自的适用起点。

## 固定来源与证明状态

**[PL]** `route-c/papers/Prolate Leakage and Near-Zero Spectral Clusters of the Semilocal Weil Operator.tex`，固定数学提交。原件 SHA-256（按来源清单登记）：`53a8bcd87bc9eeb6da9a3b53e2bddc2881b01aae83cb85d27d07ed2049498a24`。本次记录阅读所消费的完整证明链，不据此升级全篇或正式记录。

**[EG]** `route-c/papers/Orthogonal Polynomials of the Semilocal Euler-Gamma Measure-Effective Reconstruction of the Weil Form and an Arcsine Limit Theorem at the Prime Two.tex`，同一提交。原件 SHA-256（按来源清单登记）：`dc7bc6a2ce5b07c84f03e442bd24676637b52b47fb94b2e2e3a21eb6c2ba9220`。本次记录阅读重建部分的实际证明；反正弦长证明仅保留其原稿状态和范围。

**[RA]** `route-a/legacy/attempts/limit/ground-state-real-axis-reduction.md` §4，固定数学提交；规范候选尺度记录 `A-GAP2-CANDIDATE-L2-BOUND` 为 `THM`。其实际 Riemann 和及 Gaussian 尾证明已读，策略文字不带入本稿。

**[T2]** `route-c/proofs/route-c-t2-unit-kernel-direction.md` §§1—2；**[T10]** `route-c/proofs/route-c-t10-fixed-m-polynomial-transfer.md` §§1—2；**[V3]** `route-c/proofs/route-c-v3-fixed-parameter-reconstruction.md` §§1—4，均按固定数学提交读取。这里用于逐项核对旧陈述、已记录审查状态及论文覆盖，不声称本次记录重新审查这些历史文件的全部证明。其本地标签不是正式记录 ID；旧文中的操作指令不作为本次记录执行指令。

**[SRC]** `route-c/papers/CURRENT-SOURCES.json`、`route-c/papers/sources.json`，同一提交：用于原件身份、路径、校验及原导入阅读／审查范围。它们的身份键不是正式数学 ID；本次记录没有重新分配旧来源状态。

**前两专题** 按发布基点中原文件及局部标签引用：第一专题负责完整实现与基本残差／尾空间接口，第二专题负责重数、谱投影和实零点适用性。本稿不把它们的新增待审推论升级为已独立复核结论。

**GAP2 消费者** 为 已删除的 GAP2 历史来源，只读；与第二专题使用的 `6ebb3744b0107710f132db252c08cce58a1ebb60` 中该文件内容相同。共享 `reorganization/chat-drafts/CLAIM-MAP.tsv` 对每个实际来源和新增补证分别列行。

[PL]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/Prolate%20Leakage%20and%20Near-Zero%20Spectral%20Clusters%20of%20the%20Semilocal%20Weil%20Operator.tex
[EG]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/Orthogonal%20Polynomials%20of%20the%20Semilocal%20Euler-Gamma%20Measure-Effective%20Reconstruction%20of%20the%20Weil%20Form%20and%20an%20Arcsine%20Limit%20Theorem%20at%20the%20Prime%20Two.tex
[RA]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/attempts/A/limit/ground-state-real-axis-reduction.md
[SRC]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/sources.json

[T2]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/proofs/route-c-t2-unit-kernel-direction.md
[T10]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/proofs/route-c-t10-fixed-m-polynomial-transfer.md
[V3]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/proofs/route-c-v3-fixed-parameter-reconstruction.md


[SR]: ../papers/strong-residual.tex


## 当前规范正文

[PL](../papers/near-zero-clusters.tex)、[SRB](../papers/strong-residual.tex)、[Euler–Gamma](../../euler-gamma/papers/euler-gamma.tex) 与 GAP2 候选补证 为现行入口；上列固定提交链接和原哈希仅记录当时消费版本，不作为当前文件指纹。
