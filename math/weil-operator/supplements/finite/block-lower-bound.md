---
rev: 10
route: A
area: finite
records: [A-BLOCK-LOWER-BOUND, A-CORNER-NORM, A-FINITE-N-INSTANCES, A-SECTOR-MONOTONE-K, A-SECTOR-STRUCTURE, A-WINDOW-CERTIFIED]
supersedes: []
outcome: ADVANCE
summary: 奇扇区谱底不需先验谱隙的严格下界：扇区的精确结构 $QW_0^{\rm odd}=\mathrm{diag}(\Theta_{\rm arch}(\omega_n))-\mathsf T-\sum_jc_j(S_{\ell_j}+S_{\ell_j}^*)$（`A-SECTOR-STRUCTURE`）、边角算子的范数界（`A-CORNER-NORM`）与块下界（`A-BLOCK-LOWER-BOUND`），球算术给出 A1★$_\infty$ 于 $1<\lambda^{2}\le3$ 的证书；连同 `route-a/legacy/attempts/finite/refined-tails-window.md` 的 $[3,4.5]$ 由 `A-WINDOW-CERTIFIED` 承载。附有限 $N$ 实例 `A-FINITE-N-INSTANCES` 与扇区单调性 `A-SECTOR-MONOTONE-K`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：Fourier 扇区精确矩阵元；周期化边角 Gram 与 1.5721/1.57211 范数预算；秩一 Sherman–Morrison 显式补项；远尾界、Gershgorin 惯性证书及至 λ²=3 的实际覆盖。新稿第8节只给普遍机制。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（阶段 1）：奇扇区谱底的严格下界机器——扇区的精确结构、边角算子的范数、块下界；A1 的无条件窗口证书

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-BLOCK-LOWER-BOUND` `THM`
> - `A-CORNER-NORM` `THM`
> - `A-FINITE-N-INSTANCES` `THM-CA`
> - `A-SECTOR-MONOTONE-K` `THM`
> - `A-SECTOR-STRUCTURE` `THM`
> - `A-WINDOW-CERTIFIED` `THM-CA`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-GAP-APRIORI-COUNT` `CLOSED`，由 `A-BLOCK-LOWER-BOUND`、`A-WINDOW-CERTIFIED` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §9(a)：证书文件 `route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl` 的下界出自两版引擎：$\lambda^{2}=1.3,2.2,2.5$ 三点的记录 $\mu$ 由去掉重复计数的修正件 `route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py` 逐位复现（存档引擎复现 0/5），$2.9$ 由存档引擎复现，$3.0$ 另有来源；把表 6.1–6.4 的数字都归于带重复计数的引擎，与此不符。证书不受影响：定向舍入下，存档引擎在全部 24 点的记录 $\mu$ 上重新认证成功（118 个下界），粘合 23/23 成立，最小倍率 $3.188$（`route-a/legacy/attempts/finite/certificate-audit.md` §1）。

（历史记录）· **目标** A1 · **上游** `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §6 阶段 1（关键路径）与 §4.3（有限 $N$ 目标；本文件两者都做）· **引擎** `route-a/legacy/attempts/finite/block-lower-bound--engine-c.py`（闭式，双精度）、`route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py`（闭式，**球算术**，python-flint 0.9.0 / arb，80 位）、`route-a/legacy/attempts/finite/block-lower-bound--schur.py`（块下界原型）、`route-a/legacy/attempts/finite/block-lower-bound--certs.py`（证书驱动）；对照引擎 A（实空间，历史记录）、引擎 B（求积，历史记录）· **输出** `route-a/legacy/attempts/finite/block-lower-bound.out.txt`、`route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl`

---

## 0. 一句话结论

**阶段 1 完成，且比计划走得远。** `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 把 A1 的全部证书路线归结到一个技术核心——奇扇区谱底 $\epsilon_2=\min\mathrm{Sp}\,\mathsf M^{-}$（或 $\alpha_2=\min\mathrm{Sp}\,QW_0^{-}$）的**不需要先验谱隙**的严格下界（`A-GAP-APRIORI-COUNT`）。本文件给出这台机器，并用它把 A1 证到一个无条件窗口：

1. **扇区的精确结构（定理 2，`THM`）**。在 Fourier 扇区基 $f_n=\sqrt{2/L}\sin\omega_nx$（奇）、$g_n=\sqrt{2/L}\cos\omega_nx$（偶）下，
$$QW_0^{\rm odd}=\mathrm{diag}\bigl(\Theta_{\rm arch}(\omega_n)\bigr)-\mathsf T-\sum_jc_j(S_{\ell_j}+S_{\ell_j}^*),\qquad QW_0^{\rm even}=\mathrm{diag}\bigl(\Theta_{\rm arch}(\omega_n)\bigr)+\mathsf T^{+}-\sum_jc_j(S_{\ell_j}+S_{\ell_j}^*),$$
其中 $\mathsf T=\sum_k\beta_k|s_k\rangle\langle s_k|\succeq0$、$\mathsf T^{+}=\sum_k\beta_k|c_k\rangle\langle c_k|\succeq0$ 是**显式的秩一级数**（$s_k=\sinh b_kx$、$c_k=\cosh b_kx$、$\beta_k=2/(e^{b_kL}-1)$），$S_\ell$ 是杀死型平移，$\|S_\ell+S_\ell^*\|\le1$（$2\ell>L$ 时）。阿基米德算子在扇区里**就是** Lévy 指数的对角乘子加一个 Hilbert 型边角算子；素数项是一个范数 $\le c_j$ 的有界算子。这条结构全库此前没有。
2. **边角算子的范数（定理 3，`THM`）**：$\|\mathsf T\|\le t:=1.5721$（对窗口内一切 $\lambda$；数值上 $\|\mathsf T\|=\pi/2$，Hilbert 矩阵的本质谱顶）。证明是 Gram 矩阵上的 Schur 检验＋一条初等的逐元不等式＋凸性积分比较，其余量 $0.0013$。
3. **块下界（定理 4，`THM`）**：$QW_0^{\rm odd}\succeq\bigl[\begin{smallmatrix}A&B\\B^*&D_0\end{smallmatrix}\bigr]$，$D_0=\mathrm{diag}(\Theta_{\rm arch}(\omega_m)-\kappa)_{m>N}$，$\kappa=t+\sum_jc_j$；于是 $\lambda_k$ 的下界归结为一个 $N\times N$ 矩阵 $G(\mu)=A-\mu-B(D_0-\mu)^{-1}B^*$ 的**负惯性指数**（Haynsworth），**不需要任何先验谱隙**；这里使用对角基算子，其谱与扰动结构都有显式表达式。秩一项 $\mp\frac12|N\rangle\langle N|$、$\pm\frac12|P\rangle\langle P|$ 用 Sherman–Morrison **精确**处理（定理 4′）；无穷和的尾项全部显式（引理 5）；惯性用 Sylvester 合同＋Gershgorin 分块严格计数（引理 6）。
4. **双侧包络（`THM-CA`，球算术）**：$\lambda^2=2.5$、$N=240$ 时 $\epsilon_2\in[0.0016721,0.0017149]$、$\alpha_2\in[0.0200800,0.0201010]$、$\lambda_2(\mathsf M^{+})\in[0.0764221,0.0764534]$、$\epsilon_1\le1.0264\times10^{-5}$；下界的损失以 $O(1/N)$ 消失（表 6.1）。**`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 阶段 1 的验收判据（$n\le60$ 达到 $10^{-3}$）以两个数量级超额通过。**
5. **A1 的无条件窗口（定理 7，`THM-CA`）**：在网格 $\lambda^2\in\{1.3,1.35,\dots,2.9,3.0\}$ 上证书 $\bar\epsilon_1(\lambda_i)<\underline\epsilon_2(\lambda_{i+1})$ 与 $\bar\epsilon_1(\lambda_i)<\underline{\lambda_2(\mathsf M^{+})}(\lambda_{i+1})$ 全部成立，用 `A-SECTOR-MONOTONE`（第 $k$ 特征值版本，推论 6）粘成区间，与 `A-PLASTIC-WINDOW` 接上：**A1（(i)＋(ii)）对 $1<\lambda^2\le\Lambda_8=3$ 无条件成立**（§6.4；目标 $2.7$ 超额达到；$\lambda^{2}=3$ 用 $N=400$，§6.6）。这把 `A-NO-CROSSING` 的 $\lambda_c$ 下界从 $\sqrt{2.667}$（`THM-CA`，且经由矩层级）推到 $\sqrt3$。
6. **有限 $N$ 实例（定理 8，`THM-CA`）**：`CCM25` 定理 5.10 的字面假设（$QW_\lambda^{N}$ 偶单）在同一网格、$N=80/160/400$ 上逐点认证（$\epsilon_1^{(N)}$ 的区间宽 $\lesssim10^{-14}$）。
7. **控制对象（`Q-CONTROL`）**：对 Beurling 反例系统（$\lambda^2=2.3$、原子 $\log2.2$）同一台机器**严格判定 A1(ii) 为假**（$\epsilon_2\le-0.092996<-0.001612\le\epsilon_1$）。机器是算术盲的**工具**，输出不是算术盲的——恰如 `RULE-CONTROL-COMPLETENESS` 所要求。

**没有给出的**：$\epsilon_1$ 的符号（本文不碰；见 §0.5 (c)）；$\lambda^2>3$（机器仍适用；第二个原子 $n=3$ 在 $\lambda^{2}>3$ 才进入，且 $\epsilon_2$ 继续指数下降，每推进 $0.1$ 约需 $N$ 翻倍）；A1 对一切 $\lambda$ 的分析证明（本文是逐 $\lambda$ 证书，`A-COMPLETENESS-OBSTRUCTION` 依旧）。

---

## CLAIM · HYP · DEP（本文件作出的数学陈述）

| # | CLAIM | HYP | DEP | 状态 |
| --- | --- | --- | --- | --- |
| C1 | 定理 1：Fourier 基下 $QW_0$ 的矩阵元对**任意**对称 Lévy 测度 $\mu$（有限原子 $+$ 密度 $w$）显式：$Q_{nm}=(-1)^{m-n}\frac{\mathcal J_m-\mathcal J_n}{2\pi(m-n)}$，$\mathcal J_n=2\int_{(0,L)}\sin(\omega_n\tau)\mu(d\tau)$；对角见 (2.2) | `A-LEVY-DIRICHLET` 定理 1 的形式 $QW_0=\int\mathcal D_v\,d\mu_\lambda-C_\lambda\|v\|^2$ | `A-LEVY-DIRICHLET` | `THM` |
| C2 | 定理 2：扇区结构（上文 1） | 同上；级数 $w=\sum_ke^{-b_k|\tau|}$ | C1 | `THM` |
| C3 | 定理 3：$\|\mathsf T\|\le t(L)$，$t\le1.5721$ 于 $L\in[\log1.3,\log3]$ | 无（Schur 检验＋逐元不等式；$K_0=300$ 行的精确行和用球算术） | C2 | `THM`（行和部分为球算术证书，见 §4） |
| C4 | 定理 4／4′：块下界与惯性计数（含秩一项） | 目标算子 $=$ 对角（$\to\infty$）$+$ 有界（$+$秩一） | C2, C3 | `THM` |
| C5 | 引理 5：尾项显式界；引理 6：验证惯性 | 初等 | C1 | `THM` |
| C6 | 推论 6：$\lambda_k(\mathsf M^{\pm};\lambda)$ 对每个 $k$ 非增 | `A-SECTOR-MONOTONE` 引理 15 的一致性 | `A-SECTOR-MONOTONE` | `THM` |
| C7 | 定理 7：A1 于 $1<\lambda^2\le3$ | 球算术证书（§6.4、§6.6） | C1–C6, `A-PLASTIC-WINDOW` | `THM-CA` |
| C8 | 定理 8：$QW_\lambda^{N}$ 偶单于网格点 | 球算术证书 | C1 | `THM-CA` |

状态传播：C7 的输入链中唯一非 `THM` 的是球算术证书本身（软件：python-flint/arb；本文代码为新写，两套实现见 §6.5），故 C7、C8 是 `THM-CA`，不是 `THM`。**结论不含任何 `THM-COND` 输入**：不用 (W)、不用 (ND)、不用 `CCM25-T5.10`。

---

## 0.5 三项检验（先做）

**(a) 我的陈述在控制对象上成立吗？** 定理 1–4 对任意满足 $c_j\ge0$、$0<\ell_j\le L$ 的原子数据逐字成立（它们只用 `A-LEVY-DIRICHLET` 的形式与 $w$ 的指数级数），故对 Beurling 广义素数系统成立。**合法**：它们是下界**机器**，不是关于 $\zeta$ 的断言（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §6 阶段 1 的判断）。

**(b) 我的目标在控制对象上成立吗？** 目标是逐 $\lambda$ 的数值证书。对 `A-ARITHMETIC-DEPENDENT` 的控制对象（$\lambda^2=2.3$、单原子 $\ell=\log2.2$、$c=\log2.2/\sqrt{2.2}$），同一台机器给出（§6.3）$\epsilon_2\le-0.092996$（Rayleigh 上界）与 $\epsilon_1\ge-0.001612$（偶扇区 $k=1$ 的块下界），即**严格证明 A1(ii) 在那里为假**；$QW_\lambda^{N}$（$N=60$）也不偶单。⟹ 目标在控制对象上**不成立且被机器判出**：机器的输出承载算术（由被算的 $\epsilon_1,\epsilon_2$ 承载），没有完备性问题（`RULE-CONTROL-COMPLETENESS`）。

**(c) 是否偷渡 RH？** 本文所有结论是 $\epsilon_1$ 与 $\epsilon_2$、$\lambda_2(\mathsf M^{+})$ 的**相对位置**，对 $\epsilon_1$ 的符号不置一词；$\epsilon_1$ 的上界由 Rayleigh 商给出（对任何 $\lambda$ 都能给），下界从未使用。窗口 $\lambda^2\le\Lambda_8$ 也远低于任何与 RH 的零点有关的尺度。与 `ANTI-DIRECT-RHHARD` 相容。

---

## 1. 出发点与记号

取 `A-LEVY-DIRICHLET` 定理 1：$x=\log u$，$a=\log\lambda$，$I=[-a,a]$，$L=2a=\log\lambda^{2}$，$v\in L^{2}(I)$ 按零延拓到 $\mathbb R$，
$$QW_\lambda(v,v)=QW_0(v,v)+\tfrac12\langle v,P\rangle^{2}-\tfrac12\langle v,N\rangle^{2},\qquad QW_0(v,v)=\int_{\mathbb R}\mathcal D_v(\tau)\,\mu_\lambda(d\tau)-C_\lambda\|v\|^{2},$$
$$\mathcal D_v(\tau)=\tfrac12\int_{\mathbb R}|v(x+\tau)-v(x)|^{2}dx,\qquad \mu_\lambda(d\tau)=w(\tau)d\tau+\sum_j c_j\bigl(\delta_{\ell_j}+\delta_{-\ell_j}\bigr),\qquad w(\tau)=\frac{e^{|\tau|/2}}{2|\sinh\tau|}=\sum_{k\ge0}e^{-b_k|\tau|},$$
$b_k=2k+\frac12$，$e_k:=e^{-b_kL}$，原子 $(\ell_j,c_j)=(\log n,\Lambda(n)/\sqrt n)$，$1<n<\lambda^{2}$（$n=\lambda^{2}$ 的边界原子贡献恒为零：$\mathcal D_v(L)=\|v\|^{2}$，故 $2c\mathcal D_v(L)-2c\|v\|^{2}=0$；下文一律弃之），$C_\lambda=C_0+2\sum_jc_j$，$C_0=-\psi(\frac14)+\log\pi$，$P=2\cosh\frac x2$，$N=2\sinh\frac x2$。对复值 $u,v$ 用极化：$\mathcal D_{u,v}(\tau)=\frac12\int(u(x+\tau)-u(x))\overline{(v(x+\tau)-v(x))}\,dx$，它是 $\tau$ 的**偶函数**（代换 $y=x+\tau$）。

**Fourier 基与扇区基.** $e_n=L^{-1/2}e^{i\omega_nx}$，$\omega_n=2\pi n/L$，$n\in\mathbb Z$（这就是档案 (ZS3) 的 $V_n$ 到相位：$V_n=(-1)^{n}e_n$；$E_N=\mathrm{span}\{e_n:|n|\le N\}$）。宇称 $(Rv)(x)=v(-x)$ 与 $QW_\lambda$ 对易，$Re_n=e_{-n}$。实正交基
$$f_n=\frac{e_n-e_{-n}}{i\sqrt2}=\sqrt{\tfrac2L}\sin\omega_nx\ (n\ge1,\ \text{奇}),\qquad g_0=e_0,\quad g_n=\frac{e_n+e_{-n}}{\sqrt2}=\sqrt{\tfrac2L}\cos\omega_nx\ (n\ge1,\ \text{偶}).$$
$\mathsf M^{+}=QW_\lambda|_{\rm even}=QW_0^{\rm even}+\frac12|P\rangle\langle P|$，$\mathsf M^{-}=QW_\lambda|_{\rm odd}=QW_0^{\rm odd}-\frac12|N\rangle\langle N|$；$\epsilon_1=\lambda_1(\mathsf M^{+})$，$\epsilon_2=\lambda_1(\mathsf M^{-})$，$\alpha_2=\lambda_1(QW_0^{\rm odd})$，$\alpha_3=\lambda_2(QW_0^{\rm odd})$，$\lambda_2(\mathsf M^{+})$、$\lambda_2(QW_0^{\rm even})$ 同义。A1 于 $\lambda$ $\iff$ $\epsilon_1<\epsilon_2$ 且 $\epsilon_1<\lambda_2(\mathsf M^{+})$。

**Lévy 指数.** $\Theta_{\rm arch}(t)=\mathrm{Re}\,\psi(\frac14+\frac{it}2)-\log\pi=-C_0+2\sum_k\frac{t^{2}}{b_k(b_k^{2}+t^{2})}$，在 $|t|$ 中**递增**（`A-LEVY-DIRICHLET`）；$\Psi_\lambda(t)=\Theta_{\rm arch}(t)+C_0+2\sum_jc_j(1-\cos t\ell_j)$。

**记号.** $\mathcal J_n:=J_n+2\sum_jc_j\sin(\omega_n\ell_j)$，$J_n:=2\int_0^{L}w(\tau)\sin(\omega_n\tau)\,d\tau$；秩一向量的系数 $N_n:=\langle f_n,N\rangle$、$P_n:=\langle g_n,P\rangle$。

---

## 2. 定理 1：Fourier 基下 $QW_0$ 的矩阵元

> **定理 1** `THM`。设 $\mu$ 是 $\mathbb R$ 上的对称测度，$\mu=w\,d\tau+\sum_jc_j(\delta_{\ell_j}+\delta_{-\ell_j})$，$c_j\ge0$，$0<\ell_j<L$，$\int\min(1,\tau^{2})\mu<\infty$，$\mathcal A(u,v):=\int_{\mathbb R}\mathcal D_{u,v}\,d\mu$。则对 $n\ne m$
> $$\mathcal A(e_m,e_n)=(-1)^{m-n}\,\frac{\mathcal J_m-\mathcal J_n}{2\pi(m-n)},\qquad \mathcal J_n:=2\int_{(0,L)}\sin(\omega_n\tau)\,\mu(d\tau),\tag{2.1}$$
> 而对角为
> $$\mathcal A(e_n,e_n)=\frac2L\int_{(0,L)}\bigl[(L-\tau)(1-\cos\omega_n\tau)+\tau\bigr]\mu(d\tau)+2\mu\bigl((L,\infty)\bigr).\tag{2.2}$$
> 特别地，对 $\mu=\mu_\lambda$：$Q_{nm}:=\langle e_n,QW_0e_m\rangle=\mathcal A(e_m,e_n)-C_\lambda\delta_{nm}$，其中原子的对角贡献 $2c_j-2c_j\frac{L-\ell_j}{L}\cos(\omega_n\ell_j)$ 与 $C_\lambda$ 中的 $2c_j$ 相消：
> $$Q_{nn}=\Theta_{\rm arch}(\omega_n)+\frac2L\sum_{k\ge0}(1-e_k)\frac{b_k^{2}-\omega_n^{2}}{(b_k^{2}+\omega_n^{2})^{2}}-2\sum_jc_j\frac{L-\ell_j}{L}\cos(\omega_n\ell_j),\qquad J_n=2\sum_{k\ge0}(1-e_k)\frac{\omega_n}{b_k^{2}+\omega_n^{2}}.\tag{2.3}$$

*证.* 固定 $0<\tau<L$。$e_n(x+\tau)$ 支在 $I-\tau$，与 $I$ 的交 $[-a,a-\tau]$ 长 $L-\tau$，两个单侧差集 $I\setminus(I-\tau)=(a-\tau,a]$、$(I-\tau)\setminus I=[-a-\tau,-a)$ 各长 $\tau$。**对角**：在交上 $|e_n(x+\tau)-e_n(x)|^{2}=\frac2L(1-\cos\omega_n\tau)$，在两个差集上各为 $\frac1L$，故 $\mathcal D_{e_n}(\tau)=\frac1L[(L-\tau)(1-\cos\omega_n\tau)+\tau]$；$\tau>L$ 时 $\mathcal D_{e_n}=1$。用偶性积分即 (2.2)。**非对角**（$\Delta:=\omega_m-\omega_n$，$e^{\pm i\Delta a}=(-1)^{m-n}$，$\int_Ie^{i\Delta x}dx=0$）：
$$2L\,\mathcal D_{e_m,e_n}(\tau)=(e^{i\omega_m\tau}-1)(e^{-i\omega_n\tau}-1)\!\int_{-a}^{a-\tau}\!e^{i\Delta x}dx+\int_{a-\tau}^{a}\!e^{i\Delta x}dx+\int_{-a}^{-a+\tau}\!e^{i\Delta y}dy .$$
记 $E=\int_{a-\tau}^{a}e^{i\Delta x}dx=(-1)^{m-n}\frac{1-e^{-i\Delta\tau}}{i\Delta}$，则第一个积分 $=-E$，第三个 $=(-1)^{m-n}\frac{e^{i\Delta\tau}-1}{i\Delta}$。展开 $(e^{i\omega_m\tau}-1)(e^{-i\omega_n\tau}-1)(e^{-i\Delta\tau}-1)=-2i\sin\Delta\tau+2i\sin\omega_m\tau-2i\sin\omega_n\tau$（用 $e^{i\omega_m\tau}e^{-i\Delta\tau}=e^{i\omega_n\tau}$），三项相加，$\sin\Delta\tau$ 抵消，得 $2L\,\mathcal D_{e_m,e_n}(\tau)=(-1)^{m-n}\frac2\Delta(\sin\omega_m\tau-\sin\omega_n\tau)$；$\tau>L$ 时 $\mathcal D_{e_m,e_n}=\langle e_m,e_n\rangle=0$。用偶性与 $L\Delta=2\pi(m-n)$ 得 (2.1)。原子 $\ell=L$ 处 (2.1)(2.2) 的贡献为零，与弃之相容。**(2.3)**：把 $w=\sum_ke^{-b_k\tau}$ 逐项积分（单调收敛；$(1-\cos)$ 因子保证 $\tau\to0$ 可积），$\int_0^{L}(1-\cos\omega\tau)e^{-b\tau}d\tau=(1-e^{-bL})\frac{\omega^{2}}{b(b^{2}+\omega^{2})}$（用 $\sin\omega_nL=0$、$\cos\omega_nL=1$），$\int_0^{L}\tau\cos(\omega\tau)e^{-b\tau}d\tau=(1-e^{-bL})\frac{b^{2}-\omega^{2}}{(b^{2}+\omega^{2})^{2}}-\frac{Le^{-bL}b}{b^{2}+\omega^{2}}$，$\int_L^{\infty}e^{-b\tau}d\tau=e^{-bL}/b$，合并后 $e^{-bL}$ 的一次项相消，再用 $\Theta_{\rm arch}+C_0=2\sum_kt^{2}/(b_k(b_k^{2}+t^{2}))$；$J_n$ 同法。$\square$

**闭式（球算术用）.** $\sum_k\frac{\omega}{b_k^{2}+\omega^{2}}=\frac12\mathrm{Im}\,\psi(\frac14+\frac{i\omega}2)$，$\sum_k\frac{b_k^{2}-\omega^{2}}{(b_k^{2}+\omega^{2})^{2}}=\frac14\mathrm{Re}\,\psi'(\frac14+\frac{i\omega}2)$（$\psi'(z)=\sum_k(k+z)^{-2}$），故
$$J_n=\mathrm{Im}\,\psi\bigl(\tfrac14+\tfrac{i\omega_n}2\bigr)-2\sum_ke_k\frac{\omega_n}{b_k^{2}+\omega_n^{2}},\qquad Q^{\rm arch}_{nn}=\Theta_{\rm arch}(\omega_n)+\frac1{2L}\mathrm{Re}\,\psi'\bigl(\tfrac14+\tfrac{i\omega_n}2\bigr)-\frac2L\sum_ke_k\frac{b_k^{2}-\omega_n^{2}}{(b_k^{2}+\omega_n^{2})^{2}},$$
两条 $k$-级数以比 $e^{-2L}$ 几何收敛，尾部 $\le\frac{e_K}{1-e^{-2L}}\cdot\frac1{2b_K}$、$\le\frac{e_K}{1-e^{-2L}}\cdot\frac1{b_K^{2}}$。**引擎 C**（`route-a/legacy/attempts/finite/block-lower-bound--engine-c.py`）就是这些闭式；与引擎 B（数值求积）的全矩阵在 $\lambda^{2}=2.0,2.5,3.0$、$N=40$ 上逐元相差 $\le1.6\times10^{-14}$（输出 audit_eight-0）。

**扇区矩阵元（推论 1.1）.** 由 $Q_{-n,-m}=Q_{nm}$、$Q_{-n,m}=Q_{n,-m}$、$\mathcal J_{-n}=-\mathcal J_n$：对 $n\ne m\ge1$
$$Q^{\rm odd}_{nm}=\langle f_n,QW_0f_m\rangle=Q_{nm}-Q_{n,-m}=(-1)^{n+m}\frac{n\mathcal J_m-m\mathcal J_n}{\pi(m^{2}-n^{2})},\qquad Q^{\rm even}_{nm}=Q_{nm}+Q_{n,-m}=(-1)^{n+m}\frac{m\mathcal J_m-n\mathcal J_n}{\pi(m^{2}-n^{2})},$$
$Q^{\rm even}_{0m}=(-1)^{m}\frac{\mathcal J_m}{\sqrt2\,\pi m}$；对角 $Q^{\rm odd}_{nn}=Q_{nn}-\frac{\mathcal J_n}{2\pi n}$，$Q^{\rm even}_{nn}=Q_{nn}+\frac{\mathcal J_n}{2\pi n}$，$Q^{\rm even}_{00}=Q_{00}$。秩一向量：
$$N_n=\langle f_n,N\rangle=-4\sqrt{\tfrac2L}\,(-1)^{n}\frac{\omega_n\sinh\frac a2}{\frac14+\omega_n^{2}},\qquad P_n=\langle g_n,P\rangle=2\sqrt{\tfrac2L}\,(-1)^{n}\frac{\sinh\frac a2}{\frac14+\omega_n^{2}}\ (n\ge1),\quad P_0=\frac{8\sinh\frac a2}{\sqrt L},$$
$\|N\|^{2}=4(\sinh a-a)=m_0$，$\|P\|^{2}=4(\sinh a+a)$。（这些与 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 引擎 B 的 `_pq` 逐位相符。）

> **注（大 $m$ 的形状）.** 由 (2.1)，$Q^{\rm odd}_{nm}=(-1)^{n+m}\bigl[-\frac{\mathcal J_n}{\pi m}+\rho_{nm}\bigr]$，$\rho_{nm}=\frac{n(m\mathcal J_m-n\mathcal J_n)}{\pi m(m^{2}-n^{2})}=O(n/m^{2})$；$Q^{\rm even}_{nm}=(-1)^{n+m}\bigl[\frac{\mathcal J_m}{\pi m}+\rho'_{nm}\bigr]$，$\rho'_{nm}=\frac{n(n\mathcal J_m-m\mathcal J_n)}{\pi m(m^{2}-n^{2})}$。高模的耦合是**秩一主导**的（方向 $((-1)^{n}\mathcal J_n)_n$ 或 $((-1)^{n})_n$），这决定了引理 5 的尾项形状，也决定了本征函数尾部 $\chi_m\sim(-1)^{m}\langle u,\chi\rangle/(\pi m(d_m-\alpha))$，即 $\|P^{\perp}\chi\|^{2}\sim1/(N\log^{2}N)$——块下界的损失以 $O(1/N)$ 消失（表 6.1 实测）。

---

## 3. 定理 2：扇区的精确结构

> **定理 2** `THM`。令 $s_k(x)=\sinh(b_kx)$、$c_k(x)=\cosh(b_kx)$（$x\in I$），$\beta_k=\frac2{e^{b_kL}-1}$，$S_\ell$ 为杀死型平移 $(S_\ell v)(x)=v(x-\ell)\mathbf 1_{x-\ell\in I}$。则作为 $L^{2}_{\rm odd}(I)$、$L^{2}_{\rm even}(I)$ 上的自伴算子
> $$QW_0^{\rm odd}=\mathrm{diag}\bigl(\Theta_{\rm arch}(\omega_n)\bigr)_{n\ge1}-\mathsf T-\sum_jc_j\bigl(S_{\ell_j}+S_{\ell_j}^*\bigr)\big|_{\rm odd},\qquad \mathsf T:=\sum_{k\ge0}\beta_k|s_k\rangle\langle s_k|,\tag{3.1}$$
> $$QW_0^{\rm even}=\mathrm{diag}\bigl(\Theta_{\rm arch}(\omega_n)\bigr)_{n\ge0}+\mathsf T^{+}-\sum_jc_j\bigl(S_{\ell_j}+S_{\ell_j}^*\bigr)\big|_{\rm even},\qquad \mathsf T^{+}:=\sum_{k\ge0}\beta_k|c_k\rangle\langle c_k|,\tag{3.2}$$
> 其中对角部分取自 Fourier 基 $f_n$、$g_n$；$\mathsf T,\mathsf T^{+}\succeq0$ 有界（级数按单调收敛定义，范数见定理 3）；$\|S_\ell+S_\ell^*\|\le1$ 若 $2\ell>L$，一般 $\le2$。等价地，素数项可写成 $-c(S_\ell+S_\ell^*)=-2c\,\mathrm{diag}\bigl(\cos\omega_n\ell\bigr)+c\bigl(S_{L-\ell}+S_{L-\ell}^*\bigr)$（周期平移 $\tau_\ell+\tau_{-\ell}$ 减去回绕项）。

*证.* **(i) 素数项.** 对单个原子，$\int\mathcal D_v\,d[c(\delta_\ell+\delta_{-\ell})]=\frac c2\bigl[\|\tilde v(\cdot+\ell)-\tilde v\|^{2}+\|\tilde v(\cdot-\ell)-\tilde v\|^{2}\bigr]$（$\tilde v$ 零延拓）。展开：$\|\tilde v(\cdot\pm\ell)-\tilde v\|^{2}=2\|v\|^{2}-2\mathrm{Re}\langle v,S_{\mp\ell}v\rangle$，而 $S_{-\ell}=S_\ell^*$，故这一项 $=2c\|v\|^{2}-c\langle v,(S_\ell+S_\ell^*)v\rangle$，减去 $C_\lambda$ 中的 $2c$ 后恰为 $-c(S_\ell+S_\ell^*)$。周期平移 $\tau_\ell$（把 $I$ 视作圆 $\mathbb R/L\mathbb Z$）满足 $\tau_\ell=S_\ell+S_{L-\ell}^*$，$\tau_\ell e_n=e^{-i\omega_n\ell}e_n$，给出等价写法。范数：$S_\ell S_\ell^*=\mathbf 1_{[-a+\ell,a]}$、$S_\ell^*S_\ell=\mathbf 1_{[-a,a-\ell]}$，若 $2\ell>L$ 则 $S_\ell^{2}=0$ 且两指示函数支撑不交，于是 $(S_\ell+S_\ell^*)^{2}=S_\ell S_\ell^*+S_\ell^*S_\ell$ 的范数为 $1$。

**(ii) 阿基米德项，逐元恒等式.** 由 (2.1)(2.3) 与推论 1.1，对 $n\ne m\ge1$，用 $n\omega_m=m\omega_n=\frac L{2\pi}\omega_n\omega_m$ 与 $\omega_n^{2}-\omega_m^{2}=\frac{4\pi^{2}}{L^{2}}(n^{2}-m^{2})$：
$$nJ_m-mJ_n=2\sum_k(1-e_k)\Bigl[\frac{n\omega_m}{b_k^{2}+\omega_m^{2}}-\frac{m\omega_n}{b_k^{2}+\omega_n^{2}}\Bigr]=\frac{4\pi\omega_n\omega_m(n^{2}-m^{2})}{L}\sum_k\frac{1-e_k}{(b_k^{2}+\omega_n^{2})(b_k^{2}+\omega_m^{2})},$$
故 $Q^{\rm arch,odd}_{nm}=-\frac4L(-1)^{n+m}\omega_n\omega_m\sum_k\frac{1-e_k}{(b_k^{2}+\omega_n^{2})(b_k^{2}+\omega_m^{2})}$。另一方面 $\langle f_n,s_k\rangle=\sqrt{\frac2L}\int_{-a}^{a}\sin(\omega_nx)\sinh(b_kx)dx=-2\sqrt{\tfrac2L}(-1)^{n}\frac{\omega_n\sinh(b_ka)}{b_k^{2}+\omega_n^{2}}$，且 $\beta_k\sinh^{2}(b_ka)=\frac{1-e_k}2$，所以 $\beta_k\langle f_n,s_k\rangle\langle s_k,f_m\rangle=\frac4L(-1)^{n+m}\frac{(1-e_k)\omega_n\omega_m}{(b_k^{2}+\omega_n^{2})(b_k^{2}+\omega_m^{2})}$——逐 $k$ 相同。对角：$Q^{\rm arch,odd}_{nn}=Q^{\rm arch}_{nn}-\frac{J_n}{2\pi n}$，用 (2.3) 与 $\frac1{2\pi n}=\frac1{L\omega_n}$ 得 $\Theta_{\rm arch}(\omega_n)+\frac2L\sum_k(1-e_k)\frac{(b_k^{2}-\omega_n^{2})-(b_k^{2}+\omega_n^{2})}{(b_k^{2}+\omega_n^{2})^{2}}=\Theta_{\rm arch}(\omega_n)-\sum_k\beta_k\langle f_n,s_k\rangle^{2}$。偶扇区同法：$mJ_m-nJ_n=\frac{4\pi(m^{2}-n^{2})}{L}\sum_k\frac{(1-e_k)b_k^{2}}{(b_k^{2}+\omega_n^{2})(b_k^{2}+\omega_m^{2})}$，$\langle g_n,c_k\rangle=2\sqrt{\frac2L}(-1)^{n}\frac{b_k\sinh(b_ka)}{b_k^{2}+\omega_n^{2}}$（$n\ge1$）、$\langle g_0,c_k\rangle=\frac{2\sinh(b_ka)}{b_k\sqrt L}$，符号为 $+$；$n=0$ 的行与对角逐一核对相同（$Q^{\rm even}_{00}=\Theta_{\rm arch}(0)+\frac2L\sum_k\frac{1-e_k}{b_k^{2}}=\Theta_{\rm arch}(0)+\sum_k\beta_k\langle g_0,c_k\rangle^{2}$）。所有 $k$-级数绝对收敛（通项 $O(b_k^{-2})$）。

**(iii) 从逐元到算子.** 记 $S:\ell^{2}\to L^{2}_{\rm odd}$，$S(\xi)=\sum_k\xi_k\sqrt{\beta_k}s_k$；$G:=S^*S$ 是 Gram 矩阵 $G_{kk'}=\sqrt{\beta_k\beta_{k'}}\langle s_k,s_{k'}\rangle$。定理 3 证明 $\|G\|<\infty$，故 $S$ 有界，$\mathsf T:=SS^*$ 有界、$\succeq0$、$\|\mathsf T\|=\|G\|$，且 $\langle v,\mathsf Tv\rangle=\sum_k\beta_k|\langle s_k,v\rangle|^{2}$（部分和单调上升）。于是 $\langle f_n,\mathsf Tf_m\rangle=\sum_k\beta_k\langle f_n,s_k\rangle\langle s_k,f_m\rangle$ 绝对收敛并等于 (ii) 的级数。两边都是「对角 $+$ 有界」型算子：$\mathrm{diag}(\Theta_{\rm arch}(\omega_n))$ 在其自然定义域上自伴，$\Theta_{\rm arch}(\omega_n)\to\infty$；$QW_0^{\rm odd}$ 是闭的半有界形式（`CCM25-P3.3`），$E=\mathrm{span}\{f_n\}$ 是其核心（`CCM25-P3.3`：$\{V_n\}$ 张成的空间是核心，且宇称投影在形式范数下有界——形式与反射对易）。两个闭形式在公共核心 $E$ 上的矩阵元相同，且都在 $E$ 上闭包到同一个形式定义域 $\{v:\sum\Theta_{\rm arch}(\omega_n)|v_n|^{2}<\infty\}$（因为差是有界形式），故形式相同，算子相同。$\square$

> **注（来源：周期化）.** (3.1)(3.2) 的概念来源是一条精确的周期分解：把 $I$ 看作圆，$w_{\ne0}(\tau):=\sum_{j\ne0}w(\tau+jL)=\sum_k\beta_k\cosh(b_k\tau)$（$|\tau|\le L$，逐项几何求和），则杀死型形式 $=$ 周期 Lévy 形式 $+\ \langle v,W_{\ne0}v\rangle$，其中周期形式在 $e_n$ 上对角、本征值 $\Psi_{\rm arch}(\omega_n)$，而 $W_{\ne0}$ 的核 $w_{\ne0}(x-y)=\sum_k\beta_k[c_k(x)c_k(y)-s_k(x)s_k(y)]$，即 $W_{\ne0}=\mathsf T^{+}-\mathsf T$。**杀死项（对数发散的 $k(x)$）与周期化的差恰好相消**，留下一个在角点 $(a,-a)$ 处有 Hilbert 型奇性 $\frac1{2(x'+y')}$ 的有界算子——这就是 $\mathsf T$ 的范数为何是 $\pi/2$ 的原因（§4）。证明走逐元路线只是为了不引入周期形式的定义域讨论。
>
> **注（对 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` P1.1–P1.4 的取代）.** `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 拟用 Slepian 集中算子做基算子 $H_0=\Psi_{\rm arch}(T)(1-P_T)-C_\lambda$。定理 2 说明**根本不必**：Fourier 基已经把阿基米德算子对角化到一个显式有界项，且扰动 $V=-\mathsf T-\sum c_j(S+S^*)$ 有闭式矩阵元。prolate 路线被取代而非判否。

---

## 4. 定理 3：边角算子的范数

> **定理 3** `THM`。Gram 矩阵 $G_{kk'}=\sqrt{\beta_k\beta_{k'}}\langle s_k,s_{k'}\rangle$（$k,k'\ge0$）的元逐个为
> $$G_{kk'}=\frac{\dfrac{1-e_ke_{k'}}{b_k+b_{k'}}-\dfrac{e_{k'}-e_k}{b_k-b_{k'}}}{\sqrt{(1-e_k)(1-e_{k'})}}\ (k\ne k'),\qquad G_{kk}=\frac{\dfrac{1-e_k^{2}}{2b_k}-Le_k}{1-e_k},\tag{4.1}$$
> 全部 $>0$。令 $H_{kk'}=\frac1{b_k+b_{k'}}$（广义 Hilbert 矩阵的一半）、$\gamma_k=\frac{1+e_k}{\sqrt{1-e_k}}$（$\downarrow1$）。则
> **(a)** 逐元 $G_{kk'}\le\gamma_kH_{kk'}$ 对一切 $k'$（行 $k$）；
> **(b)** 取权 $p_k=(k+\frac12)^{-1/2}$，Schur 检验 $\|G\|\le\sup_kR_k$，$R_k=p_k^{-1}\sum_{k'}G_{kk'}p_{k'}$，且对 $k\ge1$ 有 $R_k\le\gamma_k\frac\pi2\sqrt{1+\frac1{2k}}$；
> **(c)** 因此 $\|\mathsf T\|=\|G\|\le t(L):=\max\bigl\{\max_{k\le K_0}R_k,\ \gamma_{K_0+1}\frac\pi2\sqrt{1+\tfrac1{2(K_0+1)}}\bigr\}$，前一项用球算术算（列和到 $k'\le K'$ 加尾部积分界）。$K_0=300$、$K'=6000$ 时对 $L\in[\log1.3,\log3]$ 一律 $t\le1.5721$（精确行和的最大值 $\le1.55$，远小于解析项 $1.5721$）。

*证.* (4.1)：$\langle s_k,s_{k'}\rangle=\frac{\sinh((b_k+b_{k'})a)}{b_k+b_{k'}}-\frac{\sinh((b_k-b_{k'})a)}{b_k-b_{k'}}$，$\sqrt{\beta_k\beta_{k'}}=2e^{-(b_k+b_{k'})a}/\sqrt{(1-e_k)(1-e_{k'})}$，用 $2e^{-(b_k+b_{k'})a}\sinh((b_k\pm b_{k'})a)=e^{-2b_{k'}a}\cdot(\text{…})$ 化简即得；正性由 $\sinh(b_kx)\sinh(b_{k'}x)\ge0$。
**(a)** 设 $k>k'$（$e_k<e_{k'}$）。因 $\frac{e_{k'}-e_k}{b_k-b_{k'}}\ge\frac{e_{k'}-e_k}{b_k+b_{k'}}$，分子 $\le\frac{(1-e_ke_{k'})-(e_{k'}-e_k)}{b_k+b_{k'}}=\frac{(1-e_{k'})(1+e_k)}{b_k+b_{k'}}$，故 $G_{kk'}\le H_{kk'}\frac{(1+e_k)\sqrt{1-e_{k'}}}{\sqrt{1-e_k}}\le\gamma_kH_{kk'}$。$k<k'$ 时对称地 $G_{kk'}\le\gamma_{k'}H_{kk'}\le\gamma_kH_{kk'}$（$\gamma$ 递减）。对角：$G_{kk}\le\frac{1-e_k^{2}}{2b_k(1-e_k)}=(1+e_k)H_{kk}\le\gamma_kH_{kk}$。
**(b)** Schur 检验（对称正矩阵、正权）是 Cauchy–Schwarz。由 (a)，$R_k\le\gamma_k\,p_k^{-1}\sum_{k'\ge0}H_{kk'}p_{k'}$。函数 $f(u)=\frac1{2(k+u+\frac12)}\cdot\frac1{\sqrt{u+\frac12}}$ 在 $u>-\frac12$ 上是两个正、递减、凸函数之积，故递减且凸；凸函数在区间上的均值不小于中点值，所以 $\sum_{k'\ge0}f(k')\le\int_{-1/2}^{\infty}f(u)\,du=\int_0^{\infty}\frac{dv}{k+v^{2}}=\frac{\pi}{2\sqrt k}$（$v=\sqrt{u+\frac12}$）。乘以 $p_k^{-1}=\sqrt{k+\frac12}$ 即得。
**(c)** 对 $k\le K_0$，$\sum_{k'>K'}G_{kk'}p_{k'}\le\gamma_k\int_{K'}^{\infty}f(u)du=\gamma_k\frac{1}{\sqrt k}\bigl(\frac\pi2-\arctan\sqrt{(K'+\frac12)/k}\bigr)$（$k\ge1$；$k=0$ 时 $=\gamma_0(K'+\frac12)^{-1/2}$）——递减函数的和不超过左端积分。其余由 (b)。$\square$

**数值事实（不入证明）.** 含尾部积分界的行和 $R_k$ 随 $k$ 单调上升趋于 $\pi/2$（$R_{10^{4}}=1.5679$；audit_eight-2 打印的是列截断到 $2\times10^{5}$ 、不含尾部的部分和，故大 $k$ 处偏低），Gram 矩阵截断的最大本征值以 $1/\log K$ 的速度上升（$K=6400$ 时 $1.206$）：$\|\mathsf T\|=\pi/2$ 且**不是本征值**——它是 Hilbert 型矩阵 $(\frac1{2(k+k'+\frac12)})$ 的本质谱顶（Rosenblum 型结果，不引用）。定理 3 的 $t=1.5721$ 与之只差 $0.0013$，来自 $\sqrt{1+1/(2K_0)}$。

---

## 5. 定理 4：块下界与惯性计数；秩一项；尾项；验证惯性

### 5.1 抽象形式

> **定理 4（块下界）** `THM`。设 $\mathcal H=\ell^{2}$，$\mathcal T=D+V$，$D=\mathrm{diag}(d_n)$，$d_n\to+\infty$，$V$ 有界自伴；$P$ 为到 $E=\mathrm{span}\{\delta_n:n\le N\}$ 的正交投影，$P^{\perp}=1-P$。设 $\kappa\ge0$ 使 $P^{\perp}VP^{\perp}\succeq-\kappa P^{\perp}$，$D_0:=P^{\perp}DP^{\perp}-\kappa P^{\perp}$，$A:=P\mathcal TP$（$N\times N$），$B:=PVP^{\perp}$（有界）。则
> **(i)** $\widetilde{\mathcal T}:=A+B+B^*+D_0=\mathcal T-P^{\perp}(V+\kappa)P^{\perp}\preceq\mathcal T$，两者形式定义域相同、预解式紧，故 $\lambda_k(\mathcal T)\ge\lambda_k(\widetilde{\mathcal T})$ 对一切 $k$；
> **(ii)** 若 $\mu<\inf_{m>N}(d_m-\kappa)$，则 $\#\{\lambda_k(\widetilde{\mathcal T})<\mu\}=n_-\bigl(G(\mu)\bigr)$，$G(\mu):=A-\mu-B(D_0-\mu)^{-1}B^*$（$N\times N$ 实对称）；
> **(iii)** 于是 $\lambda_k(\mathcal T)\ge\mu$ 只要 $n_-(G(\mu))\le k-1$；且若 $\bar G\preceq G(\mu)$ 则 $n_-(G(\mu))\le n_-(\bar G)$。

*证.* (i) $P^{\perp}(V+\kappa)P^{\perp}\succeq0$；$\widetilde{\mathcal T}=D+[V-P^{\perp}(V+\kappa)P^{\perp}]$ 仍是「对角 $+$ 有界」，形式定义域 $\{\sum d_n|u_n|^{2}<\infty\}$ 相同，紧预解式，极小极大给出逐 $k$ 的不等式。(ii) 对 $u=u_1+u_2$（$u_1=Pu$）：$\widetilde{\mathcal T}(u)-\mu\|u\|^{2}=\langle u_1,(A-\mu)u_1\rangle+2\mathrm{Re}\langle u_1,Bu_2\rangle+\langle u_2,(D_0-\mu)u_2\rangle$，配方：$=\langle u_1,G(\mu)u_1\rangle+\|(D_0-\mu)^{1/2}u_2+(D_0-\mu)^{-1/2}B^*u_1\|^{2}$。若 $W$ 是 $G(\mu)$ 的负子空间，$u_2:=-(D_0-\mu)^{-1}B^*u_1\in\mathrm{Dom}(D_0)$ 给出 $\widetilde{\mathcal T}-\mu$ 的同维负子空间；反之若 $\mathcal W$ 是 $\widetilde{\mathcal T}-\mu$ 的负子空间，$u\mapsto u_1$ 在 $\mathcal W$ 上单射（否则有 $u\in\mathcal W$，$u_1=0$，$\widetilde{\mathcal T}(u)-\mu\|u\|^{2}=\langle u_2,(D_0-\mu)u_2\rangle>0$），且像不交 $G(\mu)$ 的非负子空间（否则同样矛盾），故 $\dim\mathcal W\le n_-(G(\mu))$。计数与极小极大的等价是标准的。(iii) 由 (i)(ii) 与 $n_-$ 对 $\preceq$ 的单调性。$\square$

> **定理 4′（秩一项）** `THM`。同上设定，$\mathcal T'=\mathcal T+\sigma|v\rangle\langle v|$（$\sigma=\pm\frac12$），$v=v_1+v_2$（$v_1=Pv$）。令 $\Lambda:=D_0-\mu$，$q:=\langle v_2,\Lambda^{-1}v_2\rangle$，$w:=B\Lambda^{-1}v_2\in E$，$S:=B\Lambda^{-1}B^*$，$z:=w+\sigma qv_1$。若 $\Lambda\succ0$ 且 $1+\sigma q>0$（$\sigma>0$ 时自动），则 $\#\{\lambda_k(\widetilde{\mathcal T}+\sigma|v\rangle\langle v|)<\mu\}=n_-(G'(\mu))$，
> $$G'(\mu)=A+\sigma v_1v_1^*-\mu-S-\sigma\bigl(wv_1^*+v_1w^*\bigr)-\sigma^{2}q\,v_1v_1^*+\frac{\sigma}{1+\sigma q}\,zz^*,\tag{5.1}$$
> 且 $\lambda_k(\mathcal T')\ge\lambda_k(\widetilde{\mathcal T}+\sigma|v\rangle\langle v|)$。

*证.* 加同一个算子不改变 $\preceq$。复元块 $D_0-\mu+\sigma v_2v_2^*\succ0$ 的条件即所述；Schur 补为 $A+\sigma v_1v_1^*-\mu-(B+\sigma v_1v_2^*)(\Lambda+\sigma v_2v_2^*)^{-1}(B^*+\sigma v_2v_1^*)$，用 Sherman–Morrison $(\Lambda+\sigma v_2v_2^*)^{-1}=\Lambda^{-1}-\frac{\sigma\Lambda^{-1}v_2v_2^*\Lambda^{-1}}{1+\sigma q}$ 展开即 (5.1)（$B=0$ 时化为 $A-\mu+\frac{\sigma}{1+\sigma q}v_1v_1^*$，与直接计算一致）。其余同定理 4。$\square$

### 5.2 用到 $QW_0$ 上

按定理 2，在奇扇区 $\mathcal T=QW_0^{\rm odd}$，$D=\mathrm{diag}(\Theta_{\rm arch}(\omega_n))$，$V=-\mathsf T-\sum_jc_j(S_{\ell_j}+S_{\ell_j}^*)$，故可取
$$\kappa_{\rm odd}=t+\sum_jc_j\nu_j,\qquad \kappa_{\rm even}=\sum_jc_j\nu_j,\qquad \nu_j=\begin{cases}1&2\ell_j>L\\2&\text{否则}\end{cases}\tag{5.2}$$
（偶扇区 $V=+\mathsf T^{+}-\sum c_j(S+S^*)$，$\mathsf T^{+}\succeq0$ 直接丢掉）。另一可行选择（§6 的第一次跑）是把周期平移的对角 $-2c_j\cos(\omega_m\ell_j)$ 留在 $D_0$ 里、回绕项取 $2c_j$；(5.2) 在最坏情形与平均意义下都更好（$\nu_j=1$ 时 $\kappa$ 少 $c_j$，且 $D_0$ 不含振荡）。**$\inf_{m>N}(d_m-\kappa)$ 由 $\Theta_{\rm arch}$ 的单调性等于 $\Theta_{\rm arch}(\omega_{N+1})-\kappa$**，显式可算：$\lambda^{2}=2.5$ 时 $N\ge13$ 即可（$\kappa_{\rm odd}=2.062$）。秩一项：$\mathsf M^{-}$ 取 $\sigma=-\frac12$、$v=N$；$\mathsf M^{+}$ 取 $\sigma=+\frac12$、$v=P$；$v_2$ 的系数由推论 1.1 显式。

### 5.3 引理 5：尾项

无穷和 $S=\sum_{m>N}\frac{b_mb_m^*}{d_m-\kappa-\mu}$（$b_m:=(Q^{\rm sec}_{nm})_{n\le N}$）、$w$、$q$ 截到 $m\le M$，余项须有**上界**（因为它们在 $G$ 中带负号，用上界得到 $\bar G\preceq G$）。

> **引理 5** `THM`。记 $d^{\rm lo}:=\Theta_{\rm arch}(\omega_{M+1})-\kappa-\mu>0$，$\mathcal J^{\rm far}:=\frac\pi2+\frac2{\omega_{M+1}}+\frac{2\sum_ke_k}{\omega_{M+1}}+2\sum_jc_j\ge\sup_{m>M}|\mathcal J_m|$，$\mathcal J^*:=\max(\mathcal J^{\rm far},\max_{n\le N}|\mathcal J_n|)$。则
> **(a)** $|\mathrm{Im}\,\psi(\frac14+iy)-\frac\pi2|\le\frac1y$（$y>0$），故 $|\mathcal J_m|\le\mathcal J^{\rm far}$ 对 $m>M$；
> **(b)** 奇扇区：$b_m=(-1)^{m}[-\frac{u}{\pi m}+r_m]$，$u_n=(-1)^{n}\mathcal J_n$，$\|r_m\|\le\frac{\mathcal J^*\sqrt{\sum_{n\le N}n^{2}}}{\pi m(m-N)}=:\frac{r_c}{m(m-N)}$；偶扇区：$b_m=(-1)^{m}[\frac{\mathcal J_m}{\pi m}e+r_m]$，$e_n=(-1)^{n}$（$n\ge1$）、$e_0=1/\sqrt2$，同样的 $\|r_m\|$ 界；
> **(c)** $\sum_{m>M}\frac{b_mb_m^*}{d_m-\kappa-\mu}\preceq\bar\sigma\,uu^*+\bar r\,I$（偶：$\bar\sigma\,ee^*$），$\bar\sigma=\frac1{\pi^{2}Md^{\rm lo}}$（偶：$\frac{(\mathcal J^{\rm far})^{2}}{\pi^{2}Md^{\rm lo}}$），$\bar r=\frac1{d^{\rm lo}}\Bigl[\frac{2\|u\|r_c}{\pi M(M-N)}+\frac{r_c^{2}}{M(M-N)^{2}}\Bigr]$（偶：$\|u\|\to\mathcal J^{\rm far}\|e\|$）；
> **(d)** $\|w-w_M\|\le\varepsilon_w$、$0\le q-q_M\le\varepsilon_q$，其中奇扇区 $|N_m|\le\frac{\nu L}{2\pi m}$（$\nu=4\sqrt{2/L}\sinh\frac a2$），$\varepsilon_w=\frac{\nu L}{2\pi d^{\rm lo}}\bigl[\frac{\|u\|}{\pi M}+\frac{r_c}{M(M-N)}\bigr]$，$\varepsilon_q=\frac{(\nu L/(2\pi))^{2}}{Md^{\rm lo}}$；偶扇区 $|P_m|\le\frac{\nu'L^{2}}{4\pi^{2}m^{2}}$（$\nu'=2\sqrt{2/L}\sinh\frac a2$），$\varepsilon_w=\frac{\nu'L^{2}}{4\pi^{2}d^{\rm lo}}\bigl[\frac{\mathcal J^{\rm far}\|e\|}{2\pi M^{2}}+\frac{r_c}{2M^{2}(M-N)}\bigr]$，$\varepsilon_q=\frac{(\nu'L^{2}/(4\pi^{2}))^{2}}{3M^{3}d^{\rm lo}}$；
> **(e)** 在 (5.1) 里以 $S_M,w_M,q_M$ 代 $S,w,q$，把 $\bar\sigma uu^*+\bar rI$ 减去，并把 $\sigma(w-w_M)$ 项、$\sigma^{2}(q-q_M)$ 项、$\frac\sigma{1+\sigma q}zz^*$ 的不确定部分按范数放到对角上（$\sigma<0$：用 $|c|\le\frac{1/2}{1-q_{\rm hi}/2}$ 乘 $z_Mz_M^*$ 再减 $|c|(2\|z_M\|\varepsilon_z+\varepsilon_z^{2})$；$\sigma>0$：保留 $c_{\rm lo}z_Mz_M^*$，减 $c_{\rm hi}(2\|z_M\|\varepsilon_z+\varepsilon_z^{2})$；$\varepsilon_z=\varepsilon_w+|\sigma|\varepsilon_q\|v_1\|$），所得 $\bar G\preceq G'(\mu)$。

*证.* (a) Binet 第二公式 $\psi(z)=\log z-\frac1{2z}-2\int_0^{\infty}\frac{t\,dt}{(t^{2}+z^{2})(e^{2\pi t}-1)}$（$\mathrm{Re}\,z>0$），$z=\frac14+iy$ 时 $|t^{2}+z^{2}|\ge|\mathrm{Im}\,z^{2}|=\frac y2$，$\int_0^{\infty}\frac{t\,dt}{e^{2\pi t}-1}=\frac1{24}$，故余项 $\le\frac1{6y}$；$\mathrm{Im}\log z=\arctan4y$，$\frac\pi2-\arctan4y\le\frac1{4y}$；$|\mathrm{Im}\frac1{2z}|\le\frac1{2y}$。合计 $\frac{11}{12y}$。再由 $J_m=\mathrm{Im}\,\psi-2\sum_ke_k\frac{\omega}{b_k^{2}+\omega^{2}}$ 与 $\frac{\omega}{b^{2}+\omega^{2}}\le\frac1\omega$。(b) 见 §2 的注：$\rho_{nm}=\frac{n(m\mathcal J_m-n\mathcal J_n)}{\pi m(m^{2}-n^{2})}$，$|m\mathcal J_m-n\mathcal J_n|\le(m+n)\mathcal J^*$。(c) $b_mb_m^*=\frac{uu^*}{\pi^{2}m^{2}}\mp\frac{ur_m^*+r_mu^*}{\pi m}+r_mr_m^*$，用 $\sum_{m>M}m^{-2}\le M^{-1}$、$\sum_{m>M}\frac1{m^{2}(m-N)}\le\frac1{M(M-N)}$、$\sum_{m>M}\frac1{m^{2}(m-N)^{2}}\le\frac1{M(M-N)^{2}}$ 与 $d_m-\kappa-\mu\ge d^{\rm lo}$。(d)(e) 同法，$\sum_{m>M}m^{-3}\le\frac1{2M^{2}}$、$\sum m^{-4}\le\frac1{3M^{3}}$。$\square$

### 5.4 引理 6：验证惯性

> **引理 6** `THM`。设 $\bar G$ 是 $N\times N$ 实对称**球矩阵**（每个元是一个区间），$G_\star\in\bar G$ 任一实对称矩阵。取任意实矩阵 $V$ 满足 $\|V^{\top}V-I\|_\infty<1$（行和范数，球算术验证），$F:=V^{\top}\bar GV$（球算术）。则 $G_\star$ 与 $V^{\top}G_\star V\in F$ 惯性相同（Sylvester），后者的谱含于 $F$ 的 Gershgorin 区间之并；把区间并成连通分支，$n_-(G_\star)\le\sum_{\text{分支}\cap(-\infty,0)\ne\emptyset}\#\{\text{分支内区间}\}$。

取 $V$ 为 $\bar G$ 中点矩阵的浮点本征向量矩阵，$F$ 近似对角，分支通常都是单点区间，计数精确到 $\pm0$。这就是 `route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py` 的 `count_negative_upper`。

### 5.5 推论 6：第 $k$ 特征值的单调性

> **推论 6** `THM`。对每个 $k\ge1$，$\lambda_k(\mathsf M^{+};\lambda)$ 与 $\lambda_k(\mathsf M^{-};\lambda)$ 在 $(1,\infty)$ 上非增。

*证.* `A-SECTOR-MONOTONE` 引理 15（一致性）给出：支在 $I_{\lambda_1}$ 的 $v$ 按零延拓后 $QW_{\lambda_2}(v,v)=QW_{\lambda_1}(v,v)$（形式定义域的隶属亦不变，因为两个符号只差有界项）。极小极大：$\lambda_k(\lambda)=\min_{\dim W=k}\max_{v\in W}QW(v,v)/\|v\|^{2}$，$W$ 取遍支在 $I_\lambda$、宇称固定的 $k$ 维子空间；约束集随 $\lambda$ 增大。$\square$

**粘合规则.** 对 $\lambda\in[\lambda_i,\lambda_{i+1}]$：$\epsilon_1(\lambda)\le\epsilon_1(\lambda_i)\le\bar\epsilon_1(\lambda_i)$，$\epsilon_2(\lambda)\ge\epsilon_2(\lambda_{i+1})\ge\underline\epsilon_2(\lambda_{i+1})$，$\lambda_2(\mathsf M^{+};\lambda)\ge\underline{\lambda_2}(\lambda_{i+1})$。故
$$\bar\epsilon_1(\lambda_i)<\min\bigl\{\underline\epsilon_2(\lambda_{i+1}),\ \underline{\lambda_2(\mathsf M^{+})}(\lambda_{i+1})\bigr\}\ \Longrightarrow\ \text{A1 于整个 }[\lambda_i,\lambda_{i+1}].\tag{5.3}$$

---

## 6. 实现、数值与证书

### 6.1 三套引擎与两条流水线

| 引擎 | 表示 | 精度 | 角色 |
| --- | --- | --- | --- |
| A（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md`） | 实空间中点网格 $M=1600$，定理 1 的形式直接离散 | 双精度，$O(h)$ 偏差 | 独立对照（不是变分的：可在真值两侧） |
| B（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md`） | Fourier $E_N$，矩阵元一维数值求积（`build_mp` 的移植） | 双精度 | 独立对照；与 C 逐元相差 $\le1.6\times10^{-14}$ |
| C（本文件，`route-a/legacy/attempts/finite/block-lower-bound--engine-c.py`） | Fourier $E_N$，定理 1 的闭式（digamma／trigamma＋几何尾） | 双精度 | Ritz 向量、块下界原型（`route-a/legacy/attempts/finite/block-lower-bound--schur.py`） |
| C-arb（本文件，`route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py`） | 同 C | **球算术 80 位** | 全部证书：定理 3 的行和、定理 4／4′ 的 $\bar G$、引理 6 的惯性、Rayleigh 上界、有限 $N$ 证书 |

两条独立流水线产出每个数字：（i）C-arb 的严格上下界；（ii）C 双精度原型（`route-a/legacy/attempts/finite/block-lower-bound--schur.py`，numpy 特征值＋二分）给出同一下界的浮点估计，A、B、C 的 Ritz 值给出上界估计。**一致性判据**：严格下界 $\le$ 浮点估计 $\le$ 严格上界，且 A 的值落在严格区间内（A 的 $O(h)$ 偏差 $\sim10^{-5}$，在 $N=240$ 的最窄区间处可越界，见 §6.2 注）。

**证书的内容**（每个 $\lambda$、每个目标 $\lambda_k(\mathcal T)$、每个 $\mu$）：(1) 定理 3 的 $t(L)$；(2) $\bar G$ 按引理 5 (e) 组装（$N$ 维球矩阵）；(3) $\inf_{m>N}(d_m-\kappa)-\mu>0$ 与（秩一情形）$1+\sigma q_{\rm hi}>0$ 的验证；(4) 引理 6 的惯性计数 $\le k-1$。**搜索**：在浮点估计 $\mu_0$ 处评估一次，读出第 $k$ 个 Gershgorin 分支的下端 $\ell_k$，在 $\mu_1=\mu_0+\ell_k-2\times10^{-7}$ 处**再评估一次确认**（表中的下界都是确认过的 $\mu_1$）。

### 6.2 收敛与双侧包络（$\lambda^{2}=2.5$，表 6.1）

| $N$ | $M$ | $\epsilon_2$ | $\alpha_2$ | $\lambda_2(\mathsf M^{+})$ | $\bar\epsilon_1$ | 秒 |
| --- | --- | --- | --- | --- | --- | --- |
| 40 | 6000 | $[0.0015916,\ 0.0018271]$ | $[0.0200489,\ 0.0201477]$ | $[0.0763562,\ 0.0767044]$ | $1.0389\times10^{-5}$ | 5 |
| 80 | 8000 | $[0.0016434,\ 0.0017617]$ | $[0.0200682,\ 0.0201207]$ | $[0.0764030,\ 0.0765286]$ | $1.0294\times10^{-5}$ | 12 |
| 120 | 12000 | $[0.0016584,\ 0.0017388]$ | $[0.0200743,\ 0.0201110]$ | $[0.0764139,\ 0.0764858]$ | $1.0276\times10^{-5}$ | 26 |
| 160 | 16000 | $[0.0016652,\ 0.0017271]$ | $[0.0200771,\ 0.0201061]$ | $[0.0764183,\ 0.0764680]$ | $1.0269\times10^{-5}$ | 49 |
| 240 | 24000 | $[0.0016721,\ 0.0017149]$ | $[0.0200800,\ 0.0201010]$ | $[0.0764221,\ 0.0764534]$ | $1.0264\times10^{-5}$ | 132 |
| C, $N=1500$ Ritz | — | $0.0016937$ | $0.0200920$ | $0.0764357$ | $1.0258\times10^{-5}$ | — |
| A, $M=1600$ | — | $0.0016885$ | $0.0200898$ | $0.0764065$ | $1.005\times10^{-5}$ | — |

读法：两侧都以 $O(1/N)$ 收敛（下界的损失 $N=40\to240$：$\epsilon_2$ 由 $1.0\times10^{-4}$ 降到 $2.2\times10^{-5}$，$\alpha_2$ 由 $4.3\times10^{-5}$ 到 $1.2\times10^{-5}$），与 §2 注的尾部质量 $\|P^{\perp}\chi\|^{2}\sim1/N$ 一致。$\epsilon_2$ 的损失约为 $\alpha_2$ 的两倍（$\mathsf M^{-}$ 的基态更靠端点）。**注**：A 的 $\lambda_2(\mathsf M^{+})=0.0764065$ 低于 $N\ge120$ 的严格下界——这是引擎 A 的 $O(h)$ 偏差（$h=5.7\times10^{-4}$），与 `A-ENGINE-WTAIL-WARN` 记录的实空间引擎的性质一致；A 的 $\epsilon_1$ 亦低于严格上界之下的 Ritz 值 $2.5\%$。这类偏差正是本文件以 C-arb 取代浮点引擎作为**承重**数值来源的理由。

`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 阶段 1 的验收判据是「$n\le60$ 个试验函数达到 $10^{-3}$」：这里 $N=40$ 已达 $10^{-4}$，$N=240$ 达 $10^{-5}$。**通过。**

### 6.3 控制对象（`A-ARITHMETIC-DEPENDENT` 的 Beurling 系统）

$\lambda^{2}=2.3$，单原子 $(\ell,c)=(\log2.2,\log2.2/\sqrt{2.2})$，$N=60$，$M=8000$（`route-a/legacy/attempts/finite/block-lower-bound--checks.py` audit_eight-3）：

| 量 | 严格 | 浮点（C 的 Ritz） |
| --- | --- | --- |
| $\epsilon_2$ | $\le-0.092996$（Rayleigh） | $-0.092996$ |
| $\epsilon_1$ | $\ge-0.001612$（偶扇区 $k=1$，定理 4′） | $-0.001412$ |
| $QW_\lambda^{N}$ 偶单？ | **否**（最低偶区间 $[-0.0014116,-0.0014116]$，最低奇区间 $[-0.0929957,-0.0929957]$） | 否 |

⟹ $\epsilon_2<\epsilon_1$ **严格成立**：A1(ii) 在控制对象上为假，被同一台机器判出。§0.5 (b) ✓。


### 6.4 网格证书与粘合（定理 7、定理 8）

网格 $\lambda^{2}\in\{1.3,1.35,1.4,1.5,\dots,2.3\}$ 用 $N=80$、$M=8000$，$\{2.4,2.45,\dots,2.9\}$ 用 $N=160$、$M=16000$，$3.0$ 用 $N=400$、$M=40000$（§6.6）；一律 $\kappa$ 取 (5.2)（`prime_mode='norm'`）、秩一项按定理 4′ 精确处理、$t=t(L)$ 逐点认证（全部等于 $1.5721$，由解析项 $\frac\pi2\sqrt{1+1/602}$ 决定）。每点耗时 $15$–$80$ 秒（$N=400$：$552$ 秒）。原始记录：`route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl`（每行一个 JSON：浮点估计、严格上下界、Gershgorin 分支、尾项常数、引擎 A 值、有限 $N$ 证书）。

**表 6.2（网格证书；每格：严格下界 / 严格上界；A = 引擎 A 的值）**

| $\lambda^{2}$ | $N$ | $t$ | $\underline\epsilon_2$ | $\bar\epsilon_2$ | A | $\underline{\lambda_2(\mathsf M^{+})}$ | $\bar\lambda_2$ | A | $\underline\alpha_2$ | $\bar\alpha_2$ | A | $\bar\epsilon_1$ | A | $\underline\alpha_3$ | $\underline{\lambda_2(QW_0^{+})}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.3 | 80 | 1.5721 | 1.058211 | 1.06092 | 1.058735 | 1.56956 | 1.56965 | 1.56954 | 1.058849 | 1.061553 | 1.059373 | 0.28966 | 0.2896 | 1.8986 | 1.5557 |
| 1.35 | 80 | 1.5721 | 0.9233735 | 0.9260866 | 0.923899 | 1.43775 | 1.43784 | 1.43773 | 0.9243292 | 0.9270344 | 0.9248532 | 0.2179 | 0.2179 | 1.7642 | 1.4211 |
| 1.4 | 80 | 1.5721 | 0.8084581 | 0.8111752 | 0.8089844 | 1.32614 | 1.32623 | 1.32612 | 0.8098055 | 0.8125116 | 0.8103296 | 0.16362 | 0.1636 | 1.6498 | 1.3065 |
| 1.5 | 80 | 1.5721 | 0.6206017 | 0.6233292 | 0.6211299 | 1.1458 | 1.14589 | 1.14578 | 0.6229613 | 0.6256695 | 0.6234859 | 0.090298 | 0.09027 | 1.4632 | 1.1197 |
| 1.6 | 80 | 1.5721 | 0.4711951 | 0.4739358 | 0.4717257 | 1.00527 | 1.00536 | 1.00526 | 0.4748735 | 0.4775842 | 0.4753985 | 0.047188 | 0.04717 | 1.3155 | 0.97169 |
| 1.7 | 80 | 1.5721 | 0.3478199 | 0.3505767 | 0.3483535 | 0.892361 | 0.89245 | 0.892343 | 0.3531186 | 0.3558321 | 0.3536441 | 0.022526 | 0.02251 | 1.1941 | 0.85009 |
| 1.8 | 80 | 1.5721 | 0.2431265 | 0.2459021 | 0.2436636 | 0.799958 | 0.800045 | 0.799941 | 0.2503365 | 0.2530531 | 0.2508625 | 0.009399 | 0.00939 | 1.0917 | 0.74753 |
| 1.9 | 80 | 1.5721 | 0.1524197 | 0.1552167 | 0.1529608 | 0.723662 | 0.723746 | 0.723646 | 0.161819 | 0.1645391 | 0.1623456 | 0.0033593 | 0.003355 | 1.0037 | 0.6593 |
| 2.0 | 80 | 1.5721 | 0.07252677 | 0.07534831 | 0.0730729 | 0.660635 | 0.660715 | 0.66062 | 0.08437918 | 0.08710361 | 0.08490711 | 0.0013303 | 0.001329 | 0.9267 | 0.58219 |
| 2.1 | 80 | 1.5721 | 0.0349536 | 0.03614164 | 0.0353163 | 0.524096 | 0.524453 | 0.524088 | 0.04850377 | 0.04961789 | 0.04884395 | 0.00057291 | 0.0005719 | 0.9032 | 0.43094 |
| 2.2 | 80 | 1.5721 | 0.01740133 | 0.01807657 | 0.01761193 | 0.345225 | 0.345552 | 0.345217 | 0.03238534 | 0.03298515 | 0.03257207 | 0.00023113 | 0.0002305 | 0.89979 | 0.26818 |
| 2.3 | 80 | 1.5721 | 0.008431663 | 0.008816558 | 0.008555654 | 0.215676 | 0.215916 | 0.215673 | 0.02471853 | 0.0250277 | 0.0248178 | 8.7738e-05 | 8.735e-05 | 0.89962 | 0.16027 |
| 2.4 | 160 | 1.5721 | 0.003909557 | 0.004019121 | 0.003944216 | 0.131063 | 0.13113 | 0.131041 | 0.02134361 | 0.02141686 | 0.02136732 | 3.1025e-05 | 3.082e-05 | 0.88422 | 0.093814 |
| 2.45 | 160 | 1.5721 | 0.002579883 | 0.002662231 | 0.002608065 | 0.100723 | 0.100781 | 0.100707 | 0.02052909 | 0.02057652 | 0.02054643 | 1.7983e-05 | 1.776e-05 | 0.78572 | 0.070926 |
| 2.5 | 160 | 1.5721 | 0.001665156 | 0.001727083 | 0.00168848 | 0.0764183 | 0.076468 | 0.0764065 | 0.02007709 | 0.02010613 | 0.02008979 | 1.0269e-05 | 1.005e-05 | 0.69273 | 0.053014 |
| 2.55 | 160 | 1.5721 | 0.001048796 | 0.001094773 | 0.00106794 | 0.0570592 | 0.0571022 | 0.0570504 | 0.01986259 | 0.01987905 | 0.01987188 | 5.8087e-06 | 5.594e-06 | 0.60932 | 0.039052 |
| 2.6 | 160 | 1.5721 | 0.0006426039 | 0.0006773394 | 0.0006591741 | 0.0417751 | 0.041812 | 0.0417701 | 0.01978837 | 0.01979776 | 0.01979589 | 3.2865e-06 | 3.049e-06 | 0.53387 | 0.028245 |
| 2.65 | 160 | 1.5721 | 0.0003828041 | 0.0004091906 | 0.000396966 | 0.0298613 | 0.029893 | 0.0298566 | 0.0197782 | 0.01978522 | 0.01978472 | 1.8875e-06 | 1.734e-06 | 0.46526 | 0.019971 |
| 2.7 | 160 | 1.5721 | 0.000221768 | 0.0002424959 | 0.0002349462 | 0.0207369 | 0.0207641 | 0.0207376 | 0.01976888 | 0.01977811 | 0.01977637 | 1.1191e-06 | 8.465e-07 | 0.40242 | 0.013737 |
| 2.75 | 160 | 1.5721 | 0.0001255501 | 0.0001425743 | 0.0001378772 | 0.0139154 | 0.0139385 | 0.0139179 | 0.01970368 | 0.01971997 | 0.01971299 | 6.9331e-07 | 4.219e-07 | 0.34459 | 0.0091426 |
| 2.8 | 160 | 1.5721 | 7.019688e-05 | 8.493907e-05 | 8.194466e-05 | 0.00898088 | 0.00900043 | 0.0089843 | 0.01952348 | 0.01955288 | 0.01953607 | 4.4685e-07 | 2.178e-07 | 0.29116 | 0.0058613 |
| 2.85 | 160 | 1.5721 | 3.928828e-05 | 5.277833e-05 | 5.081714e-05 | 0.00557176 | 0.00558824 | 0.00557643 | 0.01915277 | 0.01920436 | 0.01917126 | 2.9087e-07 | 7.844e-08 | 0.24165 | 0.0036184 |
| 2.9 | 160 | 1.5721 | 2.199981e-05 | 3.493833e-05 | 3.379224e-05 | 0.00336782 | 0.00338173 | 0.00337517 | 0.01847213 | 0.01856208 | 0.01850176 | 1.8025e-07 | -1.399e-07 | 0.19574 | 0.0021805 |
| 3.0 | 400 | 1.5721 | 5.576883e-06 | 1.519532e-05 | 1.458825e-05 | 0.00145005 | 0.00145833 | 0.00145816 | 0.01503693 | 0.01516192 | 0.01506643 | 5.5341e-08 | -3.022e-07 | — | — |

**表 6.3（粘合 (5.3)：$\bar\epsilon_1(\lambda_i)$ 对 $\min\{\underline\epsilon_2,\underline{\lambda_2(\mathsf M^{+})}\}(\lambda_{i+1})$）**

| $[\lambda_i^{2},\lambda_{i+1}^{2}]$ | $\bar\epsilon_1(\lambda_i)$ | $\underline\epsilon_2(\lambda_{i+1})$ | $\underline{\lambda_2(\mathsf M^{+})}(\lambda_{i+1})$ | 裕量 $\underline\epsilon_2/\bar\epsilon_1$ | A1 于区间 |
| --- | --- | --- | --- | --- | --- |
| $[1.3,1.35]$ | 0.28966 | 0.9233735 | 1.43775 | 3.188 | ✓ |
| $[1.35,1.4]$ | 0.2179 | 0.8084581 | 1.32614 | 3.71 | ✓ |
| $[1.4,1.5]$ | 0.16362 | 0.6206017 | 1.1458 | 3.793 | ✓ |
| $[1.5,1.6]$ | 0.090298 | 0.4711951 | 1.00527 | 5.218 | ✓ |
| $[1.6,1.7]$ | 0.047188 | 0.3478199 | 0.892361 | 7.371 | ✓ |
| $[1.7,1.8]$ | 0.022526 | 0.2431265 | 0.799958 | 10.79 | ✓ |
| $[1.8,1.9]$ | 0.009399 | 0.1524197 | 0.723662 | 16.22 | ✓ |
| $[1.9,2.0]$ | 0.0033593 | 0.07252677 | 0.660635 | 21.59 | ✓ |
| $[2.0,2.1]$ | 0.0013303 | 0.0349536 | 0.524096 | 26.27 | ✓ |
| $[2.1,2.2]$ | 0.00057291 | 0.01740133 | 0.345225 | 30.37 | ✓ |
| $[2.2,2.3]$ | 0.00023113 | 0.008431663 | 0.215676 | 36.48 | ✓ |
| $[2.3,2.4]$ | 8.7738e-05 | 0.003909557 | 0.131063 | 44.56 | ✓ |
| $[2.4,2.45]$ | 3.1025e-05 | 0.002579883 | 0.100723 | 83.16 | ✓ |
| $[2.45,2.5]$ | 1.7983e-05 | 0.001665156 | 0.0764183 | 92.6 | ✓ |
| $[2.5,2.55]$ | 1.0269e-05 | 0.001048796 | 0.0570592 | 102.1 | ✓ |
| $[2.55,2.6]$ | 5.8087e-06 | 0.0006426039 | 0.0417751 | 110.6 | ✓ |
| $[2.6,2.65]$ | 3.2865e-06 | 0.0003828041 | 0.0298613 | 116.5 | ✓ |
| $[2.65,2.7]$ | 1.8875e-06 | 0.000221768 | 0.0207369 | 117.5 | ✓ |
| $[2.7,2.75]$ | 1.1191e-06 | 0.0001255501 | 0.0139154 | 112.2 | ✓ |
| $[2.75,2.8]$ | 6.9331e-07 | 7.019688e-05 | 0.00898088 | 101.2 | ✓ |
| $[2.8,2.85]$ | 4.4685e-07 | 3.928828e-05 | 0.00557176 | 87.92 | ✓ |
| $[2.85,2.9]$ | 2.9087e-07 | 2.199981e-05 | 0.00336782 | 75.63 | ✓ |
| $[2.9,3.0]$ | 1.8025e-07 | 5.576883e-06 | 0.00145005 | 30.94 | ✓ |


**表 6.4（有限 $N$ 证书：$QW_\lambda^{N}$ 偶单）**

| $\lambda^{2}$ | $N$ | 偶单 | $\epsilon_1^{(N)}$ 区间 | 次低偶 $\ge$ | 最低奇 $\ge$ |
| --- | --- | --- | --- | --- | --- |
| 1.3 | 80 | ✓ | $[0.289664520514,\ 0.289664520514]$ | 1.56965 | 1.06092 |
| 1.35 | 80 | ✓ | $[0.217896968135,\ 0.217896968135]$ | 1.43784 | 0.926087 |
| 1.4 | 80 | ✓ | $[0.163617900323,\ 0.163617900323]$ | 1.32623 | 0.811175 |
| 1.5 | 80 | ✓ | $[0.0902981880809,\ 0.0902981880809]$ | 1.14589 | 0.623329 |
| 1.6 | 80 | ✓ | $[0.0471878845164,\ 0.0471878845164]$ | 1.00536 | 0.473936 |
| 1.7 | 80 | ✓ | $[0.0225263870395,\ 0.0225263870395]$ | 0.89245 | 0.350577 |
| 1.8 | 80 | ✓ | $[0.0093990403541,\ 0.0093990403541]$ | 0.800045 | 0.245902 |
| 1.9 | 80 | ✓ | $[0.00335927968027,\ 0.00335927968028]$ | 0.723746 | 0.155217 |
| 2.0 | 80 | ✓ | $[0.00133031804574,\ 0.00133031804575]$ | 0.660715 | 0.0753483 |
| 2.1 | 80 | ✓ | $[0.000572914784299,\ 0.000572914784305]$ | 0.524453 | 0.0361416 |
| 2.2 | 80 | ✓ | $[0.000231131389902,\ 0.000231131389908]$ | 0.345552 | 0.0180766 |
| 2.3 | 80 | ✓ | $[8.77380661651e-05,\ 8.7738066173e-05]$ | 0.215916 | 0.00881656 |
| 2.4 | 160 | ✓ | $[3.10247975714e-05,\ 3.10247976157e-05]$ | 0.13113 | 0.00401912 |
| 2.45 | 160 | ✓ | $[1.79831366713e-05,\ 1.79831366874e-05]$ | 0.100781 | 0.00266223 |
| 2.5 | 160 | ✓ | $[1.02690986443e-05,\ 1.02690986684e-05]$ | 0.076468 | 0.00172708 |
| 2.55 | 160 | ✓ | $[5.80867219389e-06,\ 5.80867222168e-06]$ | 0.0571022 | 0.00109477 |
| 2.6 | 160 | ✓ | $[3.28652271866e-06,\ 3.28652273124e-06]$ | 0.041812 | 0.000677339 |
| 2.65 | 160 | ✓ | $[1.88745057275e-06,\ 1.88745059971e-06]$ | 0.029893 | 0.000409191 |
| 2.7 | 160 | ✓ | $[1.11913034507e-06,\ 1.11913036668e-06]$ | 0.0207641 | 0.000242496 |
| 2.75 | 160 | ✓ | $[6.93309186773e-07,\ 6.93309202423e-07]$ | 0.0139385 | 0.000142574 |
| 2.8 | 160 | ✓ | $[4.46846807982e-07,\ 4.46846836654e-07]$ | 0.00900043 | 8.49391e-05 |
| 2.85 | 160 | ✓ | $[2.90869306067e-07,\ 2.90869329896e-07]$ | 0.00558824 | 5.27783e-05 |
| 2.9 | 160 | ✓ | $[1.80245756765e-07,\ 1.80245786388e-07]$ | 0.00338173 | 3.49383e-05 |
| 3.0 | 400 | ✓ | $[5.53413142578e-08,\ 5.53413785704e-08]$ | 0.00145833 | 1.51953e-05 |

> **定理 7（A1 的无条件窗口）** `THM-CA`。A1（谱底单、本征向量偶）对一切 $1<\lambda^{2}\le\Lambda_8:=3$ 成立。
>
> *证.* 表 6.3 的 23 个区间由 (5.3) 与推论 6 各自给出 A1；它们覆盖 $[\mathrm{fl}(1.3),3]$（右端点 $3.0$ 在二进制中精确）；$(1,\rho]$、$\rho=1.3247\ldots>1.3$ 由 `A-PLASTIC-WINDOW` 无条件覆盖。$\square$
>
> **定理 8（`CCM25` 定理 5.10 的字面假设的实例）** `THM-CA`。表 6.4 的每个 $(\lambda^{2},N)$ 处 $QW_\lambda^{N}=QW_\lambda|_{E_N}$ 偶单（定义 5.3），故 `CCM25` 定理 5.10 的结论在这些 $(\lambda,N)$ 上无条件成立。由 `CvS25-A4`（M11），这些实例**不**蕴含无穷维 A1——无穷维 A1 由定理 7 单独给出。

裕量的形状（表 6.3 末列）：$\underline\epsilon_2/\bar\epsilon_1$ 从 $3$（$\lambda^{2}=1.3$）单调升到 $\approx118$（$2.65$–$2.7$），再回落到 $76$（$2.9$）、$31$（$3.0$）——回落来自下界损失（$\sim10^{-5}$）开始与 $\epsilon_2$ 本身（$3.5\times10^{-5}$、$1.5\times10^{-5}$）可比，不是来自 $\epsilon_2-\epsilon_1$ 的收窄（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §5.1 的比值 $\epsilon_2/\epsilon_1$ 在 $2.9$ 处约 $190$）。**要把窗口推过 $3$，需要的是更大的 $N$（或 §7 的增广试验空间），不是新的想法。**

### 6.6 $\lambda^{2}=3$（$N=400$、$M=40000$，分块累加）

$\lambda^{2}=3$ 是窗口的自然右端：原子 $n=3$ 恰在边界（贡献为零，§1），$\lambda^{2}>3$ 才进入。这里 $\epsilon_2\approx1.5\times10^{-5}$，要求下界损失 $\lesssim10^{-5}$。$N=400$、$M=40000$（复元块分 20 块累加，单次评估 $80$–$90$ 秒）：

| 量 | 严格下界 | 严格上界（Ritz，$N=400$） | 引擎 A |
| --- | --- | --- | --- |
| $\epsilon_2$ | $5.5769\times10^{-6}$ | $1.51953\times10^{-5}$ | $1.4588\times10^{-5}$ |
| $\lambda_2(\mathsf M^{+})$ | $0.00145005$ | $0.00145833$ | $0.00145816$ |
| $\alpha_2$ | $0.0150369$ | $0.0151619$ | $0.0150664$ |
| $\epsilon_1$ | — | $5.5341\times10^{-8}$ | $-3.0\times10^{-7}$（$O(h)$ 偏差大于 $\epsilon_1$ 本身） |

粘合 $[2.9,3]$：$\bar\epsilon_1(2.9)=1.80\times10^{-7}<\min(5.58\times10^{-6},0.00145)$ ✓（裕量 $31$）。$QW_\lambda^{400}$ 偶单，$\epsilon_1^{(400)}\in[5.53413143\times10^{-8},5.53413786\times10^{-8}]$。损失 $9.6\times10^{-6}$（$\epsilon_2$）与 $O(1/N)$ 外推一致（$2.5$ 处 $N=240$ 为 $2.2\times10^{-5}$，$L$ 更大时尾部更重）。

### 6.5 复核清单（正结论的更高标准）

| 失效模式 | 检查 | 结果 |
| --- | --- | --- |
| 方向错（$\preceq$ 反了） | 定理 4 (i)：$\mathcal T-\widetilde{\mathcal T}=P^{\perp}(V+\kappa)P^{\perp}\succeq0$；引理 5 全部余项**减去**上界 | ✓；实测下界 $\le$ 一切 Ritz 值（表 6.1、6.2 的 $23\times3$ 个格无一例外） |
| 惯性计数的用法 | $\bar G\preceq G$ ⟹ $n_-(G)\le n_-(\bar G)$；Gershgorin 分支计数是**上**界 | ✓ |
| 复元块正定的条件 | $\inf(d_m-\kappa)-\mu>0$ 与 $1+\sigma q_{\rm hi}>0$ 逐次验证（`valid`） | ✓（$N=160$ 时 $\inf\ge1.7$） |
| 定理 3 的 $t$ | 逐 $L$ 认证；行和最大值 $1.55<1.5721$ | ✓ |
| 闭式的正确性 | C vs B 逐元 $10^{-14}$（audit_eight-0）；奇／偶扇区秩一级数的逐元恒等式数值核到 $2\times10^{-8}$（奇）／$4\times10^{-4}$（偶；尾部 $\sim1/K$，$K=4000$）（audit_eight-1）并解析证明 | ✓ |
| 秩一向量 | 与引擎 B 的 `_pq` 逐元 $10^{-16}$；$\|N\|^{2}=4(\sinh a-a)$ 与部分和一致 | ✓ |
| 引理 5(a) 的 Binet 界 | $\mathcal J^{\rm far}=2.5536$ vs 实测 $\max_{m\le M}|\mathcal J_m|=2.5499$ | ✓（紧） |
| 收敛 | 表 6.1 两侧 $O(1/N)$ 单调收紧 | ✓ |
| 控制对象 | §6.3 | ✓（判假） |
| 引擎 A 的偏差 | 落在区间内除 $N\ge120$ 的 $\lambda_2(\mathsf M^{+})$（差 $1.6\times10^{-5}$，$O(h)$） | 已解释 |
| 独立实现 | 严格引擎（arb）与浮点原型（numpy）为两份代码；闭式与求积为两份代码；**但定理 4′ 的 (5.1) 只有一份实现**（原型用的是不精确的 Sherman–Morrison） | ⚠️ 登记为待复核项 |

---

## 9. 勘误（`route-a/legacy/attempts/finite/refined-tails-window.md` 补记）

**(a) 分块边界的重复计数.** 本文 §6 的 arb 引擎（`route-a/legacy/attempts/finite/block-lower-bound--engine-c-arb.py`，`schur_matrix` 与 `_schur_matrix_rank1`）把 $m\in(N,M]$ 按长 $4000$ 的块累加时写成 `range(m0, min(m0+CH, M)+1)`，使每个内部块边界 $m=N+1+4000i$ 被**计入两次**（$S$、$w$、$q$ 各多一项）。历史记录的三方对表（arb／float64 直接求和／30 位 mpmath）在 $\lambda^{2}=4.5$ 的 $S_{11}$ 上暴露了它。**结论不受影响**：`route-a/legacy/attempts/finite/refined-tails-window.md` 引理 X（`A-EXTRA-MODE-LEMMA` `THM`）证明「在复元里再加一份某个模」得到的算子的特征值只会**更低**，故重复计数的证书是该更大算子的合法证书，蕴含原算子同一 $\mu$ 的下界——本文表 6.1–6.4 的每一个数字仍然严格成立，只是各弱了 $\lesssim\|b_{m^*}\|^{2}/\lambda_{m^*}\sim10^{-10}$。修正后的副本：`route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py`；本文件所指的原件**保持原样**（可复现表 6.x 的原数字）。
**(b) 常数 $t$.** 定理 3 认证的常数是 $t=1.5721004\ldots$（$=\frac\pi2\sqrt{1+1/602}$ 加前 300 行的球算术）；本文正文与 `A-CORNER-NORM` 的「$1.5721$」是向下取整的口误。证书文件 `route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl` 记录并使用的是 $1.572100433558995$（正确方向）。`route-a/legacy/attempts/finite/refined-tails-window.md` 统一用 $t=1.57211$。
