---
rev: 10
route: A
area: finite
records: [A-AUGMENTED-BLOCK-BOUND, A-EXTRA-MODE-LEMMA, A-FINITE-N-INSTANCES, A-G-REPRESENTATION, A-POLY-RITZ-UPPER, A-REFINED-FAR-TAIL, A-TWO-IMPLEMENTATIONS, A-WINDOW-CERTIFIED, UNVER-POLY-RITZ-ODD]
supersedes: []
outcome: ADVANCE
summary: 把 A1★$_\infty$ 的球算术证书推到 $1<\lambda^{2}\le4.5$（`A-WINDOW-CERTIFIED`，素数 $2$、$3$ 同时起作用）：精细远尾（`A-REFINED-FAR-TAIL`）、增广试验空间（`A-AUGMENTED-BLOCK-BOUND`）、$g$-表示（`A-G-REPRESENTATION`）、偶 Legendre 多项式 Ritz 上界（`A-POLY-RITZ-UPPER`）与第二份实现（`A-TWO-IMPLEMENTATIONS`）；分块边界的重复计数无害（`A-EXTRA-MODE-LEMMA`）；控制对象上严格判假。奇扇区的多项式 Ritz 界未做（`UNVER-POLY-RITZ-ODD`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：增广 Fourier 试验空间逆矩阵公式；精细远尾中的 Θ″/Θ‴ 显式界、三阶 EM/Abel、矩 Gram 包围及重复计数无害引理；至 λ²=4.5 的完整 CA 覆盖与相应数值。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（阶段 2）：上界与区间粘合——精细远尾、增广试验空间、$g$-表示的多项式 Ritz 上界、第二份实现；A1 的无条件窗口推进到 $1<\lambda^{2}\le4.5$

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-AUGMENTED-BLOCK-BOUND` `THM`
> - `A-EXTRA-MODE-LEMMA` `THM`
> - `A-FINITE-N-INSTANCES` `THM-CA`
> - `A-G-REPRESENTATION` `THM`
> - `A-POLY-RITZ-UPPER` `THM-CA`
> - `A-REFINED-FAR-TAIL` `THM`
> - `A-TWO-IMPLEMENTATIONS` `NUM`
> - `A-WINDOW-CERTIFIED` `THM-CA`
> - `UNVER-POLY-RITZ-ODD` `OPEN`

**目标** A1（`CCM25-GAP1`：$QW_\lambda$ 谱底单、本征向量偶）· **性质** 第五次尝试 · 历史记录 · 按 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §6「阶段 2 · 上界与区间粘合」（P2.1 显式试验函数／$g$-表示的严格上界；P2.2 粘合——`route-a/legacy/attempts/finite/block-lower-bound.md` 推论 6 已给；P2.3 塑性数端——已给；验收判据：每个证书数字由两份独立实现给出、证书文件可复现）。
**前置** `route-a/legacy/attempts/finite/block-lower-bound.md`（记号、定理 1–4′、引理 5–6、推论 6、粘合规则 (5.3)、控制对象、24 点证书）；本文只写**新增**的东西，引用历史记录的编号时冠以「历史记录」。
**引擎** `route-a/legacy/attempts/finite/refined-tails--engine-c-arb2.py`（精细远尾＋增广空间的 arb 引擎，本文件承重）、`route-a/legacy/attempts/finite/refined-tails--engine-d.py`（第二份实现：numpy/scipy float64，复元和**直接求和**）、`route-a/legacy/attempts/finite/refined-tails--grep.py`（$g$-表示，多项式 Ritz，arb 400 位）、`route-a/legacy/attempts/finite/refined-tails--certs.py`（证书驱动）、`route-a/legacy/attempts/finite/refined-tails--control.py`（控制对象）、`route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py`（`route-a/legacy/attempts/finite/block-lower-bound.md` arb 引擎的修正副本，§3.7）；证书文件 `route-a/legacy/attempts/finite/refined-tails--certs.jsonl`、`route-a/legacy/attempts/finite/refined-tails--engine-d.jsonl`、`route-a/legacy/attempts/finite/refined-tails--grep.jsonl`、`route-a/legacy/attempts/finite/refined-tails--control.json`；运行记录 `route-a/legacy/attempts/finite/refined-tails.out.txt`。

---

## 0. 一句话结论

在历史记录的下界机器上加三件东西——

**(a) 精细远尾**（引理 5′）：复元和 $m>M$ 的部分不再用范数丢掉，而是把耦合向量 $b_m$ 按 $1/m$ **展开到 $J$ 阶**（余项 $\sim(N/M)^{2J+2}$），把展开系数的**标量矩和** $\sum_{m>M}\mathcal J_m^{i}m^{-k}/\lambda_m$（$i=0,1,2$）用三阶 Euler–Maclaurin（非振荡部分）与三阶 Abel（素数振荡部分）严格包络——两者都靠 $\Theta_{\rm arch}$ 的二阶、三阶导数引理（引理 C）；

**(b) 上界**：Fourier 空间上的**增广** Rayleigh–Ritz（$E_N\oplus\mathrm{span}\{\xi\}$，$\xi$ 是基态的尾方向；定理 4″(i)）与一个**方法上独立**的上界——$QW_0$ 的 **$g$-表示**（定理 G：$QW_0(v,v)=\iint g(s-t)\,d\nu(s)d\nu(t)-C_\lambda\|v\|^{2}$，$\nu$ 是零延拓的分布导数，含边界点质量）上的**偶 Legendre 多项式** Ritz，全部矩为闭式（不完全 $\Gamma$ ＋ Hurwitz $\zeta$）；

**(c) 第二份实现**（引擎 D）：按 `route-a/legacy/attempts/finite/block-lower-bound.md` (5.1) 直接用 float64 计算证书矩阵 $\bar G(\mu)$，复元和**直接求和**到 $2\times10^{6}$，与 arb 引擎逐元对表（近程 $\lesssim10^{-16}$，含远尾 $\lesssim10^{-8}$——差异就是 D 自己的 $2\times10^{6}$ 之外的估计误差）；`theorem_seventy_two` 结清——

网格 $\{3.0,3.2,3.4,3.6,3.8,4.0,4.2,4.4,4.5\}$（$N=160$，$M=8000$）上全部粘合不等式 (5.3) 成立，裕量 $\underline\epsilon_2(\lambda_{i+1})/\bar\epsilon_1(\lambda_i)$ 在 $36$ 与 $62$ 之间（表 9.2），由 `A-SECTOR-MONOTONE-K` 粘合并接上 `route-a/legacy/attempts/finite/block-lower-bound.md` 的 $(1,3]$ ⟹ **A1 对一切 $1<\lambda^{2}\le4.5$ 无条件成立**（定理 9，`THM-CA`，无 `THM-COND` 输入）。这是首个**两个素数**（$2$、$3$）都起作用的算术窗口，$\lambda^{2}\in(4,4.5]$ 上还有第三个原子 $4=2^{2}$。

同时：**`theorem_seventy_three`**（增广试验空间的**下界**）实现并评估——固定 $N$ 时损失 $\div8$–$10$（表 9.4），但受「远模的 $\kappa$-倾倒」限制而非 $O(N^{-3})$，且推进窗口**不需要它**（精细远尾已把 $N=160$ 的损失压到 $\epsilon_2$ 的 $2$–$18\%$）；`route-a/legacy/attempts/finite/block-lower-bound.md` arb 引擎的分块累加在**分块边界重复计数一项**（§3.7）——证明其无害（多计一个复元模只会**降低**特征值，证书仍严格成立，只是稍弱），本文件修正。

---

## CLAIM · HYP · DEP（本文件作出的数学陈述）

| # | CLAIM | HYP（前提） | DEP（溯源） | 状态 |
|---|---|---|---|---|
| C1 | 定理 4″：增广试验空间 $E'=E_N\oplus\mathrm{span}\{\xi\}$ 上的块下界与 Ritz 上界；复元块 $\Pi\Lambda\Pi$ 在 $\mathrm{ran}\,\Pi$ 上的逆 $R=\Lambda^{-1}-\Lambda^{-1}\xi\xi^*\Lambda^{-1}/q_\xi$；Schur 补公式 (2.2) | `route-a/legacy/attempts/finite/block-lower-bound.md` 定理 4/4′ 的假设（`A-SECTOR-STRUCTURE`、`A-CORNER-NORM` 给出） | `A-BLOCK-LOWER-BOUND` | `THM` |
| C2 | 引理 C：$\Theta_{\rm arch}''(t)\le-t^{-2}+6t^{-3}$（$t>0$；$t>6$ 时 $<0$），$\Theta_{\rm arch}'''(t)\ge2t^{-3}-20.4\,t^{-4}$（$t>10.2$ 时 $>0$）；引理 H：$h_k=x^{-k}/\lambda$ 递减、凸、$h_k'''\le0$ | 无（Riemann 和的全变差误差界） | — | `THM` |
| C3 | 引理 E：$m\ge M+1$ 时 $\mathcal J_m=\frac\pi2+\frac{c_\varepsilon}m+\rho_m+s_m$，$|\rho_m|\le C_2m^{-2}$，$c_\varepsilon,C_2$ 显式 | $\mathrm{Im}\,\psi(x+iy)=\sum_{n\ge0}\frac y{(n+x)^{2}+y^{2}}$（级数定义）；二阶 Euler–Maclaurin | `A-SECTOR-STRUCTURE`（$\mathcal J_n$ 的闭式） | `THM` |
| C4 | 引理 EM（三阶 Euler–Maclaurin，$\|R\|\le\|f''(a)\|/(72\sqrt3)$）；引理 A（三阶 Abel，$\|R\|\le\Delta^{2}h_{M+1}/\|\rho-1\|^{3}$） | 引理 C、H | — | `THM` |
| C5 | 引理 5′：精细远尾——展开与余项、矩 Gram 包络 $\sum_{m>M}b_mb_m^*/\lambda_m\preceq\frac1{\pi^{2}}\widetilde W(K_{\rm mid}+D_\rho)\widetilde W^*+E_rI$、秩一偏差、装配 $\bar G\preceq G''(\mu)$ | C1–C4；$\lambda_m>0$（球算术验证） | `A-BLOCK-LOWER-BOUND` | `THM` |
| C6 | 定理 G：$v\in H^{1}(I)$ 时 $QW_0(v,v)=\iint g(s-t)\,d\nu(s)d\nu(t)-C_\lambda\|v\|^{2}$，$\nu=v'\mathbf 1_I\,dx+v(-a)\delta_{-a}-v(a)\delta_a$，$g(u)=\sum_ke^{-b_k|u|}/b_k^{2}+\sum_jc_j(\ell_j-|u|)_+$；多项式 Ritz 上界的闭式矩 | `A-LEVY-DIRICHLET`（$QW_0=\int\mathcal D_v\,d\mu_\lambda-C_\lambda\|v\|^{2}$） | `A-LEVY-DIRICHLET` | `THM` |
| C7 | 定理 9：A1 于 $1<\lambda^{2}\le4.5$ | C1–C6；球算术证书（表 9.1–9.2）；`A-SECTOR-MONOTONE-K`；`route-a/legacy/attempts/finite/block-lower-bound.md` 定理 7 | `A-WINDOW-CERTIFIED`（更新） | `THM-CA` |
| C8 | 定理 10：$QW_\lambda^{N}$（$N=160$）在 11 个网格点偶单 | 球算术 | `A-FINITE-N-INSTANCES`（更新） | `THM-CA` |
| C9 | 两份实现相符（引擎 D 对 arb：表 9.5）；$g$-表示上界与 Fourier 上界相容且在 $\lambda^{2}\ge4$ 更紧（表 9.6）；控制对象上目标严格判假（§5.4） | — | — | `NUM` |
| C10 | 引理 X（重复计数无害）：在复元里**再加一份**某个模（同耦合、同对角、同 $v$ 分量）得到的算子 $\hat{\mathcal T}$ 满足 $\lambda_k(\hat{\mathcal T})\le\lambda_k(\widetilde{\mathcal T})$，故重复计数的证书是一个（更弱的）合法证书 | 极小极大 | `A-BLOCK-LOWER-BOUND` | `THM` |

**状态传播.** C7 的最弱输入是球算术证书（`THM-CA`）；不含任何 `THM-COND`（不用 (W)、(ND)、`CCM25-T5.10`）。C1–C6、C10 为纯数学。

---

## 0.5 三项检验（先做）

**(1) RH-无关.** 全文不用 $\zeta$ 的任何零点；引擎对**任意**对称 Lévy 数据（含 Beurling 系统）逐字运行。
**(2) 不攻 RH.** 目标仍是 A1（谱底单且偶）；$\epsilon_1$ 的**符号**从未被用作目标或输入（本文件的 $\bar\epsilon_1$ 只作为粘合 (5.3) 的左端）。
**(3) 完备性（控制对象，两问都问）.** 取 `route-a/legacy/attempts/finite/block-lower-bound.md` 的 Beurling 控制对象（$\lambda^{2}=2.3$，单原子 $\ell=\log2.2$、$c=\log2.2/\sqrt{2.2}$；`A-ARITHMETIC-DEPENDENT`：A1(ii) 在此为**假**）。**第一问**——本文件的陈述在它上面是否成立：C1–C6、C10 与算术无关，逐字成立；**第二问**——目标在它上面是否成立：用**本文件同一份代码**（`route-a/legacy/attempts/finite/refined-tails--control.py`）得严格 $\epsilon_2\le-0.094089$（增广 Ritz）、$\epsilon_1\ge-0.001520$（块下界），故 $\epsilon_2<\epsilon_1$，A1(ii) **假**；$g$-表示的多项式上界给 $\epsilon_1\le-0.001416$，Fourier 增广 Ritz 给 $\epsilon_1\le-0.001420$，与块下界 $-0.001520$ 相容。工具算术盲，输出不盲（`RULE-CONTROL-COMPLETENESS` (b)）。

---

## 1. 记号与回顾

沿用 `route-a/legacy/attempts/finite/block-lower-bound.md`：$I=[-a,a]$，$L=2a=\log\lambda^{2}$，$\omega_n=2\pi n/L$，$b_k=2k+\frac12$，$e_k=e^{-b_kL}$，原子 $(\ell_j,c_j)$（$1<n<\lambda^{2}$，$\ell_j=\log n$，$c_j=\Lambda(n)/\sqrt n$；边界原子弃去）；奇扇区基 $f_n=\sqrt{2/L}\sin\omega_nx$（$n\ge1$），偶扇区基 $g_n=\sqrt{2/L}\cos\omega_nx$（$n\ge1$），$g_0=L^{-1/2}$；$\mathsf M^{-}=QW_0^{\rm odd}-\frac12|N\rangle\langle N|$，$\mathsf M^{+}=QW_0^{\rm even}+\frac12|P\rangle\langle P|$；$\epsilon_1=\lambda_1(\mathsf M^{+})$，$\epsilon_2=\lambda_1(\mathsf M^{-})$，$\alpha_2=\lambda_1(QW_0^{\rm odd})$。`route-a/legacy/attempts/finite/block-lower-bound.md` 定理 2：$QW_0^{\rm odd}=D_\Theta+X$，$D_\Theta=\mathrm{diag}(\Theta_{\rm arch}(\omega_n))$，$\Theta_{\rm arch}(t)=\mathrm{Re}\,\psi(\frac14+\frac{it}2)-\log\pi$，$X=-\mathsf T-\sum_jc_j(S_{\ell_j}+S_{\ell_j}^*)$，$\|X\|\le\kappa_{\rm odd}=t+\sum_jc_j\nu_j$（本文件取 $t=1.57211$——`route-a/legacy/attempts/finite/block-lower-bound.md` 定理 3 认证的常数是 $1.5721004\ldots$，正文里的「$1.5721$」是向下取整的口误；本文件引擎在每个网格点重新认证 $\|\mathsf T\|\le1.5721004<1.57211$，见 `route-a/legacy/attempts/finite/refined-tails.out.txt` §T）；偶扇区 $\kappa_{\rm even}=\sum_jc_j\nu_j$。`route-a/legacy/attempts/finite/block-lower-bound.md` 定理 4′、(5.1)：对 $\mu$ 满足 $\Lambda:=\mathrm{diag}(\Theta_{\rm arch}(\omega_m)-\kappa-\mu)_{m>N}\succ0$ 与 $1+\sigma q>0$，
$$\#\{\lambda_k(\widetilde{\mathcal T}+\sigma|v\rangle\langle v|)<\mu\}=n_-\bigl(G'(\mu)\bigr),\quad G'=A+\sigma v_1v_1^*-\mu-S-\sigma(wv_1^*+v_1w^*)-\sigma^{2}q\,v_1v_1^*+\tfrac{\sigma}{1+\sigma q}zz^*,$$
$S=B\Lambda^{-1}B^*$，$w=B\Lambda^{-1}v_2$，$q=\langle v_2,\Lambda^{-1}v_2\rangle$，$z=w+\sigma qv_1$，$b_m:=(Q^{\rm sec}_{nm})_{n\le N}$（$B$ 的列）。粘合规则 (5.3)：$\bar\epsilon_1(\lambda_i)<\min\{\underline\epsilon_2,\underline{\lambda_2(\mathsf M^{+})}\}(\lambda_{i+1})$ ⟹ A1 于 $[\lambda_i,\lambda_{i+1}]$。

**`route-a/legacy/attempts/finite/block-lower-bound.md` 的损失诊断（本文件的出发点）.** $\lambda^{2}=3$、$N=400$、$M=40000$ 时 $\underline\epsilon_2=5.58\times10^{-6}$ 对 Ritz 上界 $1.52\times10^{-5}$，损失 $9.6\times10^{-6}$；它**不是**压缩到 $E_N$ 的固有损失（float 原型给 $\lesssim4\times10^{-7}$），而是 `route-a/legacy/attempts/finite/block-lower-bound.md` 引理 5(c) 用范数丢掉远尾时的余项 $\bar r\sim(N/M)^{2}\mathcal J^{2}/d^{\rm lo}$。§3 把它换成 $\sim(N/M)^{2J+2}$ 的余项加**精确到 $10^{-9}$ 的矩和**，于是 $N=160$、$M=8000$ 就给出 $\underline\epsilon_2(3.0)=1.4631\times10^{-5}$（对 $E_{1500}$ 上的浮点参考值 $1.4992\times10^{-5}$，损失 $3.6\times10^{-7}$，全是压缩损失；$M=16000$ 给同一数字到 12 位）。

**远尾的记号.** 固定 $N<M$，写 $\lambda_m:=\Theta_{\rm arch}(\omega_m)-\kappa-\mu$（$m>M$），$\lambda(x):=\Theta_{\rm arch}(2\pi x/L)-\kappa-\mu$（实 $x\ge M+1$），$h_k(x):=x^{-k}/\lambda(x)$。所有球算术量在 100 位（$g$-表示 400 位）。

---

## 2. 定理 4″：增广试验空间

设 $\xi\in\ell^{2}$ 支在 $(N,M_\xi]$（$M_\xi\le M$），$\xi\ne0$，$E':=E_N\oplus\mathrm{span}\{\xi\}$，$P'$ 为到 $E'$ 的正交投影，$\Pi:=1-P'=P_N^{\perp}-\hat\xi\hat\xi^*$（$\hat\xi=\xi/\|\xi\|$）。

> **定理 4″** `THM`。设定同 `route-a/legacy/attempts/finite/block-lower-bound.md` 定理 4/4′（$\mathcal T=D_\Theta+X$，$\|X\|\le\kappa$；$\mathcal T'=\mathcal T+\sigma|v\rangle\langle v|$，$\sigma=\pm\frac12$）。
> **(i)（增广 Ritz 上界）** $\lambda_k(\mathcal T')\le\lambda_k(A'^{\rm on})$，$A'^{\rm on}$ 是 $\mathcal T'$ 在 $E'$ 的标准正交基 $\{f_1,\dots,f_N,\hat\xi\}$ 下的 $(N+1)\times(N+1)$ 矩阵：$A'^{\rm on}_{nn'}=\mathcal T'_{nn'}$，$A'^{\rm on}_{n\xi}=\langle f_n,\mathcal T\xi\rangle/\|\xi\|+\sigma v_n\langle\xi,v\rangle/\|\xi\|$，$A'^{\rm on}_{\xi\xi}=\langle\xi,\mathcal T\xi\rangle/\|\xi\|^{2}+\sigma\langle\xi,v\rangle^{2}/\|\xi\|^{2}$。
> **(ii)（增广块下界）** 令 $\widetilde{\mathcal T}':=\mathcal T'-\Pi(X+\kappa)\Pi\preceq\mathcal T'$；$\Lambda=P_N^{\perp}(D_\Theta-\kappa-\mu)P_N^{\perp}$ 如前。若 $\Lambda\succ0$，则 $\Pi\Lambda\Pi$ 在 $\mathrm{ran}\,\Pi$ 上可逆，逆为
> $$R=\Lambda^{-1}-\frac{\Lambda^{-1}\xi\xi^*\Lambda^{-1}}{q_\xi},\qquad q_\xi:=\langle\xi,\Lambda^{-1}\xi\rangle\tag{2.1}$$
> （$R\xi=0$，$R=\Pi R\Pi$）。记 $C:=P'\mathcal T P_N^{\perp}$（行指标 $f_n$ 与 $\xi$，列指标 $m>N$；$C_{\xi m}=\eta_m:=\sum_{m'}\xi_{m'}\mathcal T_{m'm}$），$S':=C\Lambda^{-1}C^*$，$w:=C\Lambda^{-1}\xi$，$S_R:=S'-ww^*/q_\xi=CRC^*$；$v_2=P_N^{\perp}v$，$v_1':=(v_n)_{n\le N}\oplus\langle\xi,v\rangle$，$w_v:=C\Lambda^{-1}v_2$，$q_v:=\langle v_2,\Lambda^{-1}v_2\rangle$，$\theta:=\langle\xi,\Lambda^{-1}v_2\rangle$，
> $$w_R:=w_v-\frac{\theta}{q_\xi}w,\qquad q_R:=q_v-\frac{\theta^{2}}{q_\xi},\qquad z_R:=w_R+\sigma q_Rv_1'.$$
> 若还有 $1+\sigma q_R>0$（$\sigma>0$ 时自动），则 $\#\{\lambda_k(\widetilde{\mathcal T}')<\mu\}=n_-(G''(\mu))$，
> $$G''(\mu)=A'+\sigma v_1'v_1'^*-\mu\,\mathcal G-S_R-\sigma\bigl(w_Rv_1'^*+v_1'w_R^*\bigr)-\sigma^{2}q_R\,v_1'v_1'^*+\frac{\sigma}{1+\sigma q_R}z_Rz_R^*,\tag{2.2}$$
> 其中 $A'$ 是 $\mathcal T$ 在（非归一化）基 $\{f_1,\dots,f_N,\xi\}$ 下的矩阵（$A'_{n\xi}=\langle f_n,\mathcal T\xi\rangle$，$A'_{\xi\xi}=\langle\xi,\mathcal T\xi\rangle$），$\mathcal G=\mathrm{diag}(1,\dots,1,\|\xi\|^{2})$ 是该基的 Gram 矩阵。于是 $\lambda_k(\mathcal T')\ge\mu$ 只要 $n_-(G''(\mu))\le k-1$；$\bar G\preceq G''$ 时 $n_-(G'')\le n_-(\bar G)$。$\xi=0$（$M_\xi=N$）时退化为 `route-a/legacy/attempts/finite/block-lower-bound.md` 定理 4′。

*证.* (i) 是极小极大（Rayleigh–Ritz）。(ii) $\Pi$ 是正交投影，$\|X\|\le\kappa$ 给 $\Pi(X+\kappa)\Pi\succeq0$，故 $\widetilde{\mathcal T}'\preceq\mathcal T'$，且两者形式定义域相同（差有界）、预解式紧，$\lambda_k(\mathcal T')\ge\lambda_k(\widetilde{\mathcal T}')$。$\widetilde{\mathcal T}'$ 在 $\mathrm{ran}\,\Pi$ 上的压缩是 $\Pi(D_\Theta-\kappa)\Pi+\sigma\Pi vv^*\Pi$（因 $\widetilde{\mathcal T}'-\mathcal T'$ 只在 $\mathrm{ran}\,\Pi$ 上，而 $\Pi\mathcal T'\Pi=\Pi(D_\Theta+X+\sigma vv^*)\Pi$），且 $P'\widetilde{\mathcal T}'\Pi=P'\mathcal T'\Pi=C\Pi+\sigma v_1'(\Pi v_2)^*$，这里 $C=P'\mathcal TP_N^{\perp}$ 用的是**完整**算子 $\mathcal T=D_\Theta+X$ 的矩阵元（$\xi$ 支在 $m>N$，所以 $C$ 的 $\xi$ 行 $\eta_m=\sum_{m'}\xi_{m'}\mathcal T_{m'm}$ 含 $m'=m$ 的对角项 $\mathcal T_{mm}=Q^{\rm sec}_{mm}$——是精确的扇区对角元，不是复元块里的 $\Theta_{\rm arch}(\omega_m)-\kappa$），而 $\Pi=P_N^{\perp}\Pi$ 给 $P'\mathcal T\Pi=C\Pi$。(2.1)：对 $y\in\mathrm{ran}\,\Pi$（即 $y\perp E_N$，$y\perp\xi$），$\Pi\Lambda Ry=\Pi\bigl(y-\xi\,\langle\xi,\Lambda^{-1}y\rangle/q_\xi\bigr)=y$，且 $\langle\xi,Ry\rangle=\langle\xi,\Lambda^{-1}y\rangle-q_\xi\langle\xi,\Lambda^{-1}y\rangle/q_\xi=0$，$Ry\perp E_N$，故 $Ry\in\mathrm{ran}\,\Pi$；$R\xi=0$ 与 $R^*=R$ 给 $R=\Pi R\Pi$。复元块 $\mathcal D:=\Pi\Lambda\Pi+\sigma(\Pi v_2)(\Pi v_2)^*$ 在 $\mathrm{ran}\,\Pi$ 上的 Sherman–Morrison 逆为 $R-\frac{\sigma}{1+\sigma q_R}(Rv_2)(Rv_2)^*$，$q_R=\langle v_2,Rv_2\rangle=q_v-\theta^{2}/q_\xi$，正定当且仅当 $\Lambda\succ0$ 且 $1+\sigma q_R>0$。Schur 补：$(C\Pi+\sigma v_1'v_2^*\Pi)\mathcal D^{-1}(\Pi C^*+\sigma\Pi v_2v_1'^*)$，用 $\Pi R\Pi=R$、$CRC^*=S_R$、$CRv_2=w_R$（$C\Lambda^{-1}\xi=w$）展开得 (2.2) 中减去的四项，同 `route-a/legacy/attempts/finite/block-lower-bound.md` (5.1) 的代数。计数：把 `route-a/legacy/attempts/finite/block-lower-bound.md` 定理 4(ii) 的配方在 $E'\oplus\mathrm{ran}\,\Pi$ 上重做——$u=u_1+u_2$，$u_1\in E'$，$\widetilde{\mathcal T}'(u)-\mu\|u\|^{2}=\langle u_1,G''u_1\rangle_{\rm coef}+\|\mathcal D^{1/2}u_2+\mathcal D^{-1/2}\tilde C^*u_1\|^{2}$，其中 $\langle\cdot,\cdot\rangle_{\rm coef}$ 是坐标二次型（这就是 $-\mu\mathcal G$ 而非 $-\mu I$ 的来历：$\|u_1\|^{2}=x^{\top}\mathcal Gx$）。二次型在任意基下的负惯性指数相同（Sylvester），故 $n_-(G'')$ 与基的归一化无关。$\square$

**注 2.1（$\xi$ 的选择与代价）.** 取 $\xi_m=(-1)^{m}/(\pi m(T_{mm}-\lambda_0))$（奇；偶扇区多一个因子 $\mathcal J_m$），$m\in(N,M_\xi]$，$\lambda_0$ 是浮点基态能量——这是耦合 $b_m$ 的秩一主导形状（`route-a/legacy/attempts/finite/block-lower-bound.md` §2 注）诱导的基态尾形状；$\xi$ 的**取值不需要严格**（任何 $\xi$ 都给合法的下界与上界，只影响紧度）。代价：$\eta_m$ 需要 $|{\rm supp}\,\xi|\times(M-N)$ 个扇区矩阵元；上界 (i) 只需 $A'$（$|{\rm supp}\,\xi|^{2}$ 个元），便宜得多，是本文件 $\bar\epsilon_1$ 的主力（表 9.1）。

**注 2.2（远尾里的 $\xi$ 行）.** $m>M$ 时 $\eta_m=(-1)^{m}\frac1\pi\sum_{j}\bigl(\mathcal J_mP_jm^{-(2j+2)}-Q_jm^{-(2j+1)}\bigr)+\dots$，$P_j=\sum_{m'}\xi_{m'}(-1)^{m'}m'^{2j+1}$，$Q_j=\sum_{m'}\xi_{m'}(-1)^{m'}m'^{2j}\mathcal J_{m'}$——与 $f_n$ 行同型（$n\mapsto m'$ 加权求和），故引理 5′ 的展开对 $\xi$ 行逐字适用，只是余项里 $N$ 换成 $M_\xi$、$\sum_nn^{4J+4}$ 加上 $(\sum_{m'}|\xi_{m'}|m'^{2J+2})^{2}$。$M_\xi/M=0.19$ 时需 $J\ge4$（§3.6）。

---

## 3. 精细远尾：引理 C、H、EM、A、E 与引理 5′

远尾 $m>M$ 的三个对象——$S_{\rm far}=\sum_{m>M}b_mb_m^*/\lambda_m$、$w_{\rm far}=\sum_{m>M}b_mv_m/\lambda_m$、$q_{\rm far}=\sum_{m>M}v_m^{2}/\lambda_m$——都要**上界**（$S$、$q$ 在 $G$ 中带负号；$w$ 的偏差按范数处理）。思路：$b_m$ 关于 $1/m$ 展开，把 $m$-依赖压成**标量矩和**，后者用引理 EM／A 严格包络。

### 3.1 引理 C：$\Theta_{\rm arch}$ 的二、三阶导数

由 $\mathrm{Re}\,\psi(\frac14+\frac{it}2)=-\gamma+\sum_{k\ge0}\bigl[\frac1{k+1}-\mathrm{Re}\frac1{k+\frac14+\frac{it}2}\bigr]$ 与 $\mathrm{Re}\frac1{k+\frac14+\frac{it}2}=\frac{2b_k}{b_k^{2}+t^{2}}$（$b_k=2k+\frac12$）：
$$\Theta_{\rm arch}(t)=-\gamma-\log\pi+\sum_{k\ge0}\Bigl[\frac1{k+1}-\frac{2b_k}{b_k^{2}+t^{2}}\Bigr],\quad\Theta'_{\rm arch}(t)=\sum_k\frac{4b_kt}{(b_k^{2}+t^{2})^{2}}>0\ (t>0).$$

> **引理 C** `THM`。对 $t>0$：
> $$\Theta''_{\rm arch}(t)=\frac4{t^{3}}\sum_{k\ge0}g(s_k)\le-\frac1{t^{2}}+\frac6{t^{3}},\qquad \Theta'''_{\rm arch}(t)=\frac{48}{t^{4}}\sum_{k\ge0}g_3(s_k)\ge\frac2{t^{3}}-\frac{20.4}{t^{4}},$$
> $s_k=b_k/t$，$g(s)=\frac{s(s^{2}-3)}{(s^{2}+1)^{3}}$，$g_3(s)=\frac{s(1-s^{2})}{(1+s^{2})^{4}}$。特别地 $\Theta''_{\rm arch}<0$ 于 $t>6$，$\Theta'''_{\rm arch}>0$ 于 $t\ge11$。

*证.* 逐项求导：$\frac{d^{2}}{dt^{2}}\frac{-2b}{b^{2}+t^{2}}=\frac{4b(b^{2}-3t^{2})}{(b^{2}+t^{2})^{3}}=\frac4{t^{3}}g(b/t)$，$\frac{d}{dt}\frac{4b(b^{2}-3t^{2})}{(b^{2}+t^{2})^{3}}=\frac{48tb(t^{2}-b^{2})}{(b^{2}+t^{2})^{4}}=\frac{48}{t^{4}}g_3(b/t)$（级数在 $t>0$ 的紧集上一致收敛，可逐项微分）。Riemann 和：$s_k=\delta(k+\frac14)$，$\delta=2/t$，对有界变差且趋于零的 $\phi$，$\bigl|\delta\sum_{k\ge0}\phi(\delta(k+\tfrac14))-\int_0^{\infty}\phi\bigr|\le\sum_k\int_{k\delta}^{(k+1)\delta}|\phi(\delta(k+\tfrac14))-\phi(s)|ds\le\delta\,V(\phi;[0,\infty))$。$\int_0^{\infty}g=\frac12\int_0^{\infty}\frac{u-3}{(u+1)^{3}}du=-\frac12$，$\int_0^{\infty}g_3=\frac12\int_0^{\infty}\frac{1-u}{(1+u)^{4}}du=\frac1{12}$（$u=s^{2}$）。全变差：$g'\propto-(3s^{4}-18s^{2}+3)$，极值在 $s=\sqrt2\mp1$，$g(\sqrt2-1)=-\frac{3+2\sqrt2}8$，$g(\sqrt2+1)=\frac{3-2\sqrt2}8$，故 $V(g)=2\bigl(\frac{3+2\sqrt2}8+\frac{3-2\sqrt2}8\bigr)=\frac32$；$g_3'\propto5s^{4}-10s^{2}+1$，极值在 $s^{2}=1\mp\sqrt{0.8}$，$g_3(0.32492)=0.194523$，$g_3(1.37638)=-0.017540$，$V(g_3)=2(0.194523+0.017540)=0.424127<0.425$。于是 $\sum_kg(s_k)\le\frac t2\cdot(-\frac12)+\frac32$，$\sum_kg_3(s_k)\ge\frac t{24}-0.425$，代回得两式（$48\times0.425=20.4$）。$\square$

> **引理 H** `THM`。设 $\lambda\in C^{3}[X_0,\infty)$，$\lambda>0$，$\lambda'>0$，$\lambda''\le0$，$\lambda'''\ge0$，$k\ge2$。则 $h_k(x)=x^{-k}/\lambda(x)$ 在 $[X_0,\infty)$ 上满足 $h_k>0$、$h_k'<0$、$h_k''\ge0$、$h_k'''\le0$，且 $h_k,h_k',h_k''\to0$。

*证.* $h=fg$，$f=x^{-k}$（$f'<0$，$f''>0$，$f'''<0$），$g=1/\lambda$：$g'=-\lambda'/\lambda^{2}\le0$，$g''=-\lambda''/\lambda^{2}+2\lambda'^{2}/\lambda^{3}\ge0$，$g'''=-\lambda'''/\lambda^{2}+6\lambda'\lambda''/\lambda^{3}-6\lambda'^{3}/\lambda^{4}\le0$。$(fg)'=f'g+fg'\le0$；$(fg)''=f''g+2f'g'+fg''\ge0$；$(fg)'''=f'''g+3f''g'+3f'g''+fg'''\le0$（四项各非正）。极限由 $x^{-k}$ 与 $\lambda$ 递增。$\square$

用到 $\lambda(x)=\Theta_{\rm arch}(2\pi x/L)-\kappa-\mu$：$X_0=M+1$ 处 $\omega_{M+1}\ge11$（本文件 $\omega_{M+1}\ge3\times10^{4}$）且 $\lambda(M+1)>0$（球算术验证），由引理 C 与 $\Theta'>0$ 满足引理 H 的全部假设。

### 3.2 引理 EM（三阶 Euler–Maclaurin）与引理 A（三阶 Abel）

> **引理 EM** `THM`。$f\in C^{3}[a,\infty)$，$f,f',f''\to0$，$f'''\le0$。则
> $$\sum_{n\ge a}f(n)=\int_a^{\infty}f+\frac{f(a)}2-\frac{f'(a)}{12}+R,\qquad|R|\le\frac{f''(a)}{72\sqrt3}\quad(f''(a)\ge0).$$

*证.* Euler–Maclaurin（一阶 Bernoulli 项、$\tilde B_3$ 型余项，DLMF 24.17.1 或 2.10.1）：$\sum_{n=a}^{b}f(n)=\int_a^{b}f+\frac{f(a)+f(b)}2+\frac{B_2}{2!}\bigl(f'(b)-f'(a)\bigr)+\int_a^{b}\frac{\tilde B_3(u)}{3!}f'''(u)\,du$，$\tilde B_3(u)=B_3(\{u\})$（在整点为零，故分部积分无边界项）。令 $b\to\infty$；$\max_{[0,1]}|B_3|=\frac1{12\sqrt3}$；$f'''\le0$ 给 $\int_a^{\infty}|f'''|=f''(a)$。$\square$

**校核（不承重）.** $f=x^{-2}$，$a=1$：右端 $1+\frac12+\frac16=\frac53$，$\sum=\frac{\pi^{2}}6$，$|R|=0.0218\le\frac6{72\sqrt3}=0.0481$。

> **引理 A** `THM`。$h$ 定义在整数 $m\ge M+1$ 上，$\Delta^{r}h_m\ge0$（$r=0,1,2,3$；$\Delta h_m=h_m-h_{m+1}$）且 $h_m\to0$；$\rho=e^{i\phi}\ne1$，$E_m=e^{i\phi m}$。则
> $$\sum_{m>M}E_mh_m=-\frac{E_{M+1}h_{M+1}}{\rho-1}-\frac{E_{M+2}\Delta h_{M+1}}{(\rho-1)^{2}}-\frac{E_{M+3}\Delta^{2}h_{M+1}}{(\rho-1)^{3}}+R,\qquad|R|\le\frac{\Delta^{2}h_{M+1}}{|\rho-1|^{3}},$$
> $\Delta h_{M+1}=h_{M+1}-h_{M+2}$，$\Delta^{2}h_{M+1}=h_{M+1}-2h_{M+2}+h_{M+3}$。

*证.* Abel 变换一次：$\sum_{m>M}E_mu_m=-\frac{E_{M+1}u_{M+1}}{\rho-1}+\frac{\rho}{\rho-1}\sum_{m>M}E_m\Delta u_m$（$u_m\to0$，$\Delta u_m\ge0$，$\sum\Delta u_m=u_{M+1}$）。对 $u=h,\Delta h,\Delta^{2}h$ 迭代三次，用 $\rho E_m=E_{m+1}$；末项 $\frac{\rho^{3}}{(\rho-1)^{3}}\sum_{m>M}E_m\Delta^{3}h_m$ 的模 $\le\frac{\sum\Delta^{3}h_m}{|\rho-1|^{3}}=\frac{\Delta^{2}h_{M+1}}{|\rho-1|^{3}}$。$\square$

引理 H 保证 $h=h_k$ 满足假设：$\Delta^{r}h_m=(-1)^{r}\int_{[0,1]^{r}}h^{(r)}(m+s_1+\dots+s_r)\,ds\ge0$。

### 3.3 引理 E：$\mathcal J_m$ 在远处的展开

> **引理 E** `THM`。$m\ge M+1$ 时
> $$\mathcal J_m=\frac\pi2+\frac{c_\varepsilon}m+\rho_m+s_m,\qquad c_\varepsilon=\frac L{4\pi}\Bigl(1-4\sum_{k\ge0}e_k\Bigr),\qquad s_m=\sum_j2c_j\sin(\theta_jm),\ \theta_j=\frac{2\pi\ell_j}L,$$
> $$|\rho_m|\le\frac{C_2}{m^{2}},\qquad C_2=\frac{\sqrt3}{16}\frac{L^{2}}{\pi^{2}}+\frac1{M+1}\Bigl[\frac3{64}\frac{L^{3}}{\pi^{3}}+\frac{L^{3}}{4\pi^{3}}\sum_{k\ge0}e_kb_k^{2}\Bigr].$$

*证.* $\mathcal J_m=J_m+s_m$（$\omega_m\ell_j=\theta_jm$），$J_m=\mathrm{Im}\,\psi(\frac14+iy)-2\sum_ke_k\frac{\omega}{b_k^{2}+\omega^{2}}$，$y=\frac\omega2=\frac{\pi m}L$。**(i)** $\mathrm{Im}\,\psi(x+iy)=\sum_{n\ge0}F(n)$，$F(u)=\frac y{(u+x)^{2}+y^{2}}$（$x=\frac14$）。二阶 Euler–Maclaurin：$\sum_{n\ge0}F(n)=\int_0^{\infty}F+\frac{F(0)}2-\frac{F'(0)}{12}+R_2$，$|R_2|\le\frac{\max|B_2|}2\int_0^{\infty}|F''|=\frac1{12}\int_0^{\infty}|F''|$。$F''$ 恰变号一次（在 $u_0+x=y/\sqrt3$，$u_0\ge0$ 因 $y\ge\sqrt3/4$），$\int_0^{\infty}|F''|=2|F'(u_0)|-|F'(0)|\le2|F'(u_0)|=\frac9{4\sqrt3y^{2}}$，故 $|R_2|\le\frac{\sqrt3}{16y^{2}}$。而 $\int_0^{\infty}F=\frac\pi2-\arctan\frac x y$，$\frac{F(0)}2=\frac y{2(x^{2}+y^{2})}$，$-\frac{F'(0)}{12}=\frac{xy}{6(x^{2}+y^{2})^{2}}$；用 $-\frac1{4y}\le-\arctan\frac1{4y}\le-\frac1{4y}+\frac1{192y^{3}}$、$\frac1{2y}-\frac1{32y^{3}}\le\frac y{2(1/16+y^{2})}\le\frac1{2y}$、$0\le\frac y{24(1/16+y^{2})^{2}}\le\frac1{24y^{3}}$：
$$\Bigl|\mathrm{Im}\,\psi(\tfrac14+iy)-\frac\pi2-\frac1{4y}\Bigr|\le\frac{\sqrt3}{16y^{2}}+\frac3{64y^{3}}.$$
**(ii)** $2\sum_ke_k\frac\omega{b_k^{2}+\omega^{2}}=\frac{2\sum_ke_k}\omega-2\sum_k\frac{e_kb_k^{2}}{\omega(b_k^{2}+\omega^{2})}$，第二项在 $[0,\frac{2\sum_ke_kb_k^{2}}{\omega^{3}}]$。合并，$\frac1{4y}-\frac{2\sum e_k}\omega=\frac{c_\varepsilon}m$；$y^{-2}=\frac{L^{2}}{\pi^{2}m^{2}}$，$y^{-3}\le\frac{L^{3}}{\pi^{3}(M+1)m^{2}}$，$\omega^{-3}\le\frac{L^{3}}{8\pi^{3}(M+1)m^{2}}$。$\sum_ke_kb_k^{2}$ 的尾 $\sum_{k\ge K}$ 有闭式（几何级数的一、二阶矩）。$\square$

### 3.4 引理 5′：精细远尾

记 $\mathcal J^{\rm far}:=\frac\pi2+\frac2{\omega_{M+1}}+\frac{2\sum_ke_k}{\omega_{M+1}}+2\sum_jc_j$（`route-a/legacy/attempts/finite/block-lower-bound.md` 引理 5(a)），$\mathcal J^*:=\max(\mathcal J^{\rm far},\max_{n\le N}|\mathcal J_n|,\max_{m'\in{\rm supp}\,\xi}|\mathcal J_{m'}|)$。奇扇区（偶扇区括号内）：$b_{m,n}=(-1)^{n+m}\frac{n\mathcal J_m-m\mathcal J_n}{\pi(m^{2}-n^{2})}$（偶：$\frac{m\mathcal J_m-n\mathcal J_n}{\pi(m^{2}-n^{2})}e_n$，$e_0=\frac1{\sqrt2}$，$e_{n\ge1}=1$）。

> **引理 5′** `THM`。固定 $J\ge0$，$N_x:=\max(N,M_\xi)$，$M>N_x$。
> **(a)（展开与余项）** 对 $m>M$，
> $$b_m=(-1)^{m}\Bigl[\tfrac1\pi\widetilde W\,c_m+r_m\Bigr],\quad \widetilde W=\bigl[\,p_j/M^{2j+2}\ \big|\ q_j/M^{2j+1}\,\bigr]_{j\le J},\quad c_m=\bigl(\mathcal J_m(M/m)^{2j+2}\bigr)_j\oplus\bigl(-(M/m)^{2j+1}\bigr)_j,$$
> $p_j=((-1)^{n}n^{2j+1})_n$，$q_j=((-1)^{n}n^{2j}\mathcal J_n)_n$（偶：$\tilde p_j=((-1)^{n}n^{2j}e_n)$ 配 $m^{-(2j+1)}$，$\tilde q_j=((-1)^{n}n^{2j+1}\mathcal J_ne_n)$ 配 $m^{-(2j+2)}$；$\xi$ 行按注 2.2），
> $$\|r_m\|\le\frac{r_J}{m^{2J+2}(m-N_x)},\qquad r_J=\frac{\mathcal J^*}\pi\Bigl[\sum_{n\le N}n^{4J+4}+\Bigl(\sum_{m'}|\xi_{m'}|m'^{2J+2}\Bigr)^{2}\Bigr]^{1/2}.$$
> **(b)（矩 Gram 包络）** 令 $K:=\sum_{m>M}c_mc_m^*/\lambda_m$（$2(J+1)$ 阶），其元为 $M^{\alpha+\alpha'}A^{(2)}_{\alpha+\alpha'}$、$-M^{\alpha+\beta'}A^{(1)}_{\alpha+\beta'}$、$M^{\beta+\beta'}A^{(0)}_{\beta+\beta'}$（$\alpha_j=2j+2$，$\beta_j=2j+1$；偶扇区互换），$A^{(i)}_k:=\sum_{m>M}\mathcal J_m^{i}h_k(m)$。若 $K\in K_{\rm mid}+[\,\pm\rho_{ij}\,]$（球算术包络），则对任意权 $s_i>0$
> $$\sum_{m>M}\frac{b_mb_m^*}{\lambda_m}\preceq\frac1{\pi^{2}}\widetilde W\bigl(K_{\rm mid}+D_\rho\bigr)\widetilde W^*+E_rI,\qquad D_\rho=\mathrm{diag}\Bigl(\sum_j\rho_{ij}\frac{s_j}{s_i}\Bigr),$$
> $$E_r=\frac1{\lambda_{M+1}}\Bigl[\frac{2\hat\beta\,r_J\,\varphi}{(2J+3)M^{2J+3}}+\frac{r_J^{2}\varphi^{2}}{(4J+5)M^{4J+5}}\Bigr],\quad\varphi=\frac1{1-N_x/M},\quad\hat\beta=\frac1\pi\sum_{j\le J}\Bigl(\frac{\mathcal J^{\rm far}\|p_j\|}{M^{2j+1}}+\frac{\|q_j\|}{M^{2j}}\Bigr)$$
> （偶：$\hat\beta=\frac1\pi\sum_j(\mathcal J^{\rm far}\|\tilde p_j\|M^{-2j}+\|\tilde q_j\|M^{-(2j+1)})$）；引擎取 $s_i=\|\widetilde W_{:,i}\|$。
> **(c)（矩和）** $A^{(0)}_k=B_k:=\sum_{m>M}h_k(m)$ 由引理 EM（$f=h_k$，$a=M+1$，$h_k',h_k''$ 用 $\Theta',\Theta''$ 的 polygamma 闭式）；以引理 E 记 $\mathcal J_m=\frac\pi2+\varepsilon_m+s_m$，$\varepsilon_m=\frac{c_\varepsilon}m+\rho_m$，$\bar\varepsilon:=\frac{|c_\varepsilon|}{M+1}+\frac{C_2}{(M+1)^{2}}$，$\bar s:=2\sum_jc_j$，$\Sigma_k(\phi):=\sum_{m>M}e^{i\phi m}h_k(m)$（引理 A），
> $$A^{(1)}_k=\tfrac\pi2B_k+c_\varepsilon B_{k+1}+[\pm C_2B_{k+2}]+\sum_j2c_j\,\mathrm{Im}\,\Sigma_k(\theta_j),$$
> $$A^{(2)}_k=\tfrac{\pi^{2}}4B_k+\pi\bigl(c_\varepsilon B_{k+1}+[\pm C_2B_{k+2}]\bigr)+\pi\sum_j2c_j\mathrm{Im}\,\Sigma_k(\theta_j)+2c_\varepsilon\sum_j2c_j\mathrm{Im}\,\Sigma_{k+1}(\theta_j)+[\pm2C_2\bar sB_{k+2}]+[\pm\bar\varepsilon^{2}B_k]$$
> $$\qquad+\sum_j2c_j^{2}\bigl(B_k-\mathrm{Re}\,\Sigma_k(2\theta_j)\bigr)+\sum_{j<j'}4c_jc_{j'}\bigl(\mathrm{Re}\,\Sigma_k(\theta_j-\theta_{j'})-\mathrm{Re}\,\Sigma_k(\theta_j+\theta_{j'})\bigr).$$
> **(d)（秩一项）** 奇：$v_m=(-1)^{m}\nu_m$，$\nu_m=-\varsigma\gamma_m/m$，$\varsigma=4\sqrt{2/L}\sinh\frac a2\cdot\frac L{2\pi}$，$\gamma_m=(1+\frac1{4\omega_m^{2}})^{-1}\in[\gamma_{\rm lo},1]$（$\gamma_{\rm lo}=\gamma_{M+1}$）；偶：$\nu_m=\varsigma'\gamma_m/m^{2}$，$\varsigma'=2\sqrt{2/L}\sinh\frac a2\cdot\frac{L^{2}}{4\pi^{2}}$。则 $w_{\rm far}=\frac1\pi\widetilde Wk_v+\delta_r$，$\|\delta_r\|\le E_{rw}:=\frac{r_J\varphi\,\varsigma}{(2J+3)M^{2J+3}\lambda_{M+1}}$（偶：$\frac{r_J\varphi\varsigma'}{(2J+4)M^{2J+4}\lambda_{M+1}}$），$k_v$ 的分量为（奇）$-\varsigma M^{\alpha_j}\bigl(A^{(1)}_{\alpha_j+1}\pm(1-\gamma_{\rm lo})\mathcal J^{\rm far}B_{\alpha_j+1}\bigr)$ 与 $\varsigma M^{\beta_j}[\gamma_{\rm lo}B_{\beta_j+1},B_{\beta_j+1}]$（偶：$+\varsigma'M^{\alpha_j}(A^{(1)}_{\alpha_j+2}\pm\dots)$，$-\varsigma'M^{\beta_j}[\gamma_{\rm lo}B_{\beta_j+2},B_{\beta_j+2}]$）；$q_{\rm far}\in\varsigma^{2}[\gamma_{\rm lo}^{2}B_2,B_2]$（偶：$\varsigma'^{2}[\gamma_{\rm lo}^{2}B_4,B_4]$）。
> **(e)（装配）** 在 (2.2)（或 `route-a/legacy/attempts/finite/block-lower-bound.md` (5.1)）里以 $S_{\le M}+\frac1{\pi^{2}}\widetilde W(K_{\rm mid}+D_\rho)\widetilde W^*+E_rI$ 代 $S'$，以 $w_{\le M}+\frac1\pi\widetilde W\,\mathrm{mid}(k_v)$ 代 $w$ 并记偏差 $\varepsilon_w:=\frac1\pi\sum_i\|\widetilde W_{:,i}\|\,\mathrm{rad}(k_{v,i})+E_{rw}$，$q\in q_{\le M}+q_{\rm far}$（球，半径 $\varepsilon_q$），其余按 `route-a/legacy/attempts/finite/block-lower-bound.md` 引理 5(e) 的松弛方案（$\varepsilon_z=\varepsilon_w+|\sigma|\varepsilon_q\|v_1'\|$ 等），所得 $\bar G\preceq G''(\mu)$。

*证.* (a) $\frac1{m^{2}-n^{2}}=\sum_{j\ge0}\frac{n^{2j}}{m^{2j+2}}$（$n<m$），截到 $j\le J$ 的余项：$|r_{m,n}|\le\frac{\mathcal J^*}\pi\sum_{j>J}\bigl(n^{2j+1}m^{-2j-2}+n^{2j}m^{-2j-1}\bigr)=\frac{\mathcal J^*}\pi\cdot\frac{n^{2J+2}}{m^{2J+2}(m-n)}$（几何级数求和后 $\frac{1+n/m}{1-n^{2}/m^{2}}=\frac1{1-n/m}$），$\xi$ 行同理（$n\mapsto m'$，加权 $|\xi_{m'}|$，$m-m'\ge m-M_\xi$）；平方求和。偶扇区的余项同型（$n=0$ 无余项）。(b) $b_mb_m^*=\frac1{\pi^{2}}\widetilde Wc_mc_m^*\widetilde W^*+\frac1\pi(\widetilde Wc_mr_m^*+r_mc_m^*\widetilde W^*)+r_mr_m^*$；$\|\frac1\pi\widetilde Wc_m\|\le\hat\beta/m$（$m>M$）；交叉项与平方项按范数放到 $E_rI$，用 $\frac1{m-N_x}\le\frac\varphi m$、$\lambda_m\ge\lambda_{M+1}$、$\sum_{m>M}m^{-k}\le\frac{M^{1-k}}{k-1}$。矩 Gram：$\sum_mc_mc_m^*/\lambda_m$ 的元是 $A^{(i)}$ 的 $M^{\cdot}$ 倍，逐项。$K\preceq K_{\rm mid}+D_\rho$：对 $|\Delta_{ij}|\le\rho_{ij}$，$x^*\Delta x\le\sum_{ij}\rho_{ij}|x_i||x_j|\le\sum_{ij}\frac{\rho_{ij}}2\bigl(\frac{s_j}{s_i}x_i^{2}+\frac{s_i}{s_j}x_j^{2}\bigr)=x^*D_\rho x$。(c) 直接展开 $\mathcal J_m^{2}=(\frac\pi2+\varepsilon_m+s_m)^{2}$，$s_m^{2}=\sum_j2c_j^{2}(1-\cos2\theta_jm)+\sum_{j<j'}4c_jc_{j'}[\cos(\theta_j-\theta_{j'})m-\cos(\theta_j+\theta_{j'})m]$，$2\varepsilon_ms_m=\frac{2c_\varepsilon}ms_m+2\rho_ms_m$；每个振荡和是引理 A 的 $\Sigma$，每个非振荡和是引理 EM 的 $B$。(d) $\frac{\omega}{1/4+\omega^{2}}=\frac{\gamma_m}\omega$，代入推论 1.1 的 $N_m$、$P_m$；$\gamma_m$ 单调 $\uparrow1$。$w_{\rm far}$ 的主项是 $\frac1\pi\widetilde W\sum_mc_m\nu_m/\lambda_m$，各分量是 (c) 型的和（$\gamma_m$ 用区间）；余项由 (a) 的 $\|r_m\|$ 与 $|\nu_m|\le\varsigma/m$。(e) 同 `route-a/legacy/attempts/finite/block-lower-bound.md` 引理 5(e)：$\delta w\,v_1'^*+v_1'\delta w^*$ 的范数 $\le2\varepsilon_w\|v_1'\|$ 等。$\square$

**注 3.1（引擎里的三个数值细节，均已严格化）.** (i) $\int_{M+1}^{\infty}h_k$ 用 Arb 的 `acb_calc_integrate`（`acb.integral`，被积函数 $u\mapsto u^{-k}/\lambda((M+1)u)$ 在**换元** $x=(M+1)u$ 后为 $O(1)$，避免绝对容差淹没 $k\ge8$ 的小积分；$\lambda$ 由 $(\psi(\frac14+i\pi x/L)+\psi(\frac14-i\pi x/L))/2-\log\pi$ 解析延拓，路径上实值；截到 $U=10^{16}$，尾 $\int_U^{\infty}\le U^{1-k}/((k-1)\lambda(U))$）。(ii) $K$ 的半径矩阵 $\rho$ 用列范数权 $s_i=\|\widetilde W_{:,i}\|$——大半径落在 $\widetilde W$ 的极小列（高 $j$）上，否则用 Frobenius 范数会把 $10^{-2}$ 的假损失塞进证书（开发中实测）。(iii) $w$ 的偏差按**列**计（$\varepsilon_w$ 的公式），同理。三者的效果：$\lambda^{2}=4.5$ 时远尾的全部松弛（$E_r$、$E_{rw}$、$D_\rho$ 项、秩一松弛）之和 $<10^{-13}$，而 $\epsilon_2=2.8\times10^{-12}$。

### 3.5 精度（矩和的独立校核，不承重）

$\lambda^{2}=2.5$、$\kappa+\mu=2.082$、$M=8000$：$B_2=1.5844\ldots\times10^{-5}$ 等 $A^{(i)}_k$（$k=2,3$）的严格球与 float64 直接求和（$m\le2\times10^{7}$，`math.fsum`）在打印的全部 8 位一致（差 $<10^{-12}$ 相对），且**分段和** $A^{(i)}_k(M{=}8000)-A^{(i)}_k(M{=}2\times10^{7})$ 与同区间直接求和一致到 $10^{-13}$——这是对引理 EM／A／E 的端到端校核（`route-a/legacy/attempts/finite/refined-tails.out.txt` §A）。

### 3.6 参数

$J=4$（$\xi$ 行的 $(M_\xi/M)^{2J+2}=0.19^{10}$ 使 $E_r\lesssim10^{-12}$；无 $\xi$ 时 $J=2$ 已够），$M=8000$（$M=16000$ 给同一下界到 12 位），$N=160$，$M_\xi=1500$（上界）。100 位。

### 3.7 引理 X：`route-a/legacy/attempts/finite/block-lower-bound.md` arb 引擎的分块边界重复计数

`route-a/legacy/attempts/finite/block-lower-bound.md` 的 `schur_matrix`／`_schur_matrix_rank1` 把 $m\in(N,M]$ 分成长 $\mathrm{CH}=4000$ 的块累加时写成 `range(m0, min(m0+CH, M)+1)`，使每个内部块边界 $m=N+1+4000i$ 被**计入两次**（本文件引擎 D 与一个 30 位 mpmath 直接求和在 $\lambda^{2}=4.5$ 的 $S_{11}$ 上暴露：三者相差 $1.7\times10^{-11}$、$9.9\times10^{-11}$，恰为各自的重复项）。

> **引理 X** `THM`。设 $\widetilde{\mathcal T}$ 是 `route-a/legacy/attempts/finite/block-lower-bound.md` 定理 4′ 的下界算子（复元对角 $\Lambda'$、耦合 $B$、秩一 $\sigma vv^*$）。任取复元模 $m^*$，令 $\hat{\mathcal T}$ 为在 $E_N\oplus\ell^{2}(m>N)\oplus\mathbb C$ 上、对新坐标用**同一**对角元 $\Lambda'_{m^*}$、同一耦合列 $b_{m^*}$、同一 $v$-分量 $v_{m^*}$ 得到的算子。则 $\lambda_k(\hat{\mathcal T})\le\lambda_k(\widetilde{\mathcal T})$（一切 $k$），而 $\hat{\mathcal T}$ 的 Schur 补正是 (5.1) 中 $S,w,q$ 多加一份 $m^*$ 项的矩阵。故重复计数的证书是 $\hat{\mathcal T}$ 的合法证书，蕴含同一 $\mu$ 下 $\widetilde{\mathcal T}$（从而 $\mathcal T'$）的下界。

*证.* $\hat{\mathcal T}$ 限制到「新坐标 $=0$」的子空间即 $\widetilde{\mathcal T}$；极小极大下限制到子空间只会抬高第 $k$ 特征值。Haynsworth 计数对 $\hat{\mathcal T}$ 逐字成立（复元块仍是「对角 $+$ 秩一」，正定条件相同）。$\square$

**结论.** `route-a/legacy/attempts/finite/block-lower-bound.md` 的 24 点证书**全部仍然成立**（只是各自弱了一个 $\sim\|b_{m^*}\|^{2}/\lambda_{m^*}\lesssim10^{-10}$ 的量）；本文件修正了该副本（`route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py`），表 9.1 的数字全部由修正后的引擎产生。教训登记在 `99-LOG-FROZEN` 的本文件条目：**一条三方对表（arb／float 直接求和／mpmath）在历史记录就能抓到它**；两引擎规则的价值再一次是「抓实现错误」而不只是「抓数学错误」。

---

## 4. 定理 G：$QW_0$ 的 $g$-表示与多项式 Ritz 上界

> **定理 G** `THM`。设 $v\in H^{1}(I)$（实值），$\tilde v$ 是零延拓，$\nu:=\tilde v'$（分布导数，一个有限测度）$=v'\mathbf 1_I\,dx+v(-a^{+})\delta_{-a}-v(a^{-})\delta_a$。则
> $$QW_0(v,v)=\iint_{\mathbb R^{2}}g(s-t)\,d\nu(s)\,d\nu(t)-C_\lambda\|v\|^{2},\qquad g(u)=\sum_{k\ge0}\frac{e^{-b_k|u|}}{b_k^{2}}+\sum_jc_j(\ell_j-|u|)_+,$$
> $C_\lambda=C_0+2\sum_jc_j$，$C_0=-\psi(\frac14)+\log\pi$；$QW_\lambda(v,v)=QW_0(v,v)+\frac12\langle P,v\rangle^{2}-\frac12\langle N,v\rangle^{2}$。

*证.* `A-LEVY-DIRICHLET`：$QW_0(v,v)=\int_{\mathbb R}\mathcal D_v\,d\mu_\lambda-C_\lambda\|v\|^{2}$，$\mathcal D_v(\tau)=\frac12\int|\tilde v(x+\tau)-\tilde v(x)|^{2}dx$，$\mu_\lambda=w\,d\tau+\sum_jc_j(\delta_{\ell_j}+\delta_{-\ell_j})$，$w(\tau)=\sum_ke^{-b_k|\tau|}$。对 $\tau>0$，$\tilde v(x+\tau)-\tilde v(x)=\nu((x,x+\tau])$（右连续代表元），故 $\mathcal D_v(\tau)=\frac12\iint|\{x:s,t\in(x,x+\tau]\}|\,d\nu(s)d\nu(t)=\frac12\iint(\tau-|s-t|)_+\,d\nu(s)d\nu(t)$（Fubini；$\nu$ 有限）。$\mathcal D_v$ 偶，故 $\int_{\mathbb R}\mathcal D_v\,d\mu_\lambda=\iint\Bigl[\int_0^{\infty}(\tau-|s-t|)_+\,\mu_\lambda(d\tau)\Bigr]d\nu d\nu$，而 $\int_0^{\infty}(\tau-|u|)_+w(\tau)d\tau=\sum_k\int_{|u|}^{\infty}(\tau-|u|)e^{-b_k\tau}d\tau=\sum_ke^{-b_k|u|}/b_k^{2}$，原子给 $c_j(\ell_j-|u|)_+$（$|u|\le2a=L$ 时 $(-\ell_j-|u|)_+=0$）。$H^{1}(I)\subset$ 形式定义域：$\mathcal D_v(\tau)\le\frac12\tau\bigl(v(a)^{2}+v(-a)^{2}\bigr)+O(\tau^{2})$ 而 $w\sim\frac1{2|\tau|}$，$\int_0\mathcal D_vw<\infty$。$\square$

**校核.** 常值函数 $v=L^{-1/2}$（$v'=0$，只剩边界质量）：定理 G 给 $\frac2L[g(0)-g(2a)]-C_\lambda$，与 `route-a/legacy/attempts/finite/block-lower-bound.md` (2.2) 的 $D(0)=\Theta_{\rm arch}(0)+\frac{\psi'(1/4)}{2L}-\frac2L\sum_k\frac{e_k}{b_k^{2}}-2\sum_jc_j\frac{L-\ell_j}L$ **逐项相等**（$\Theta_{\rm arch}(0)=-C_0$，$g(0)=\frac14\zeta(2,\frac14)+\sum c_j\ell_j=\frac{\psi'(1/4)}4+\sum c_j\ell_j$，$g(2a)=\sum_ke_k/b_k^{2}$）；球算术：两者差 $[\pm1.1\times10^{-25}]$（$\lambda^{2}=2.5$）。

**多项式 Ritz.** 偶试验空间 $V_J=\mathrm{span}\{P_{2j}(x/a):j\le J\}$（Legendre）。对偶多项式 $u,v$（$u_a:=u(a)=u(-a)$，$p=u'$，$q=v'$）：
$$\mathcal G(u,v)=\int_0^{2a}g(\mathsf u)\bigl[C_{pq}(\mathsf u)+C_{qp}(\mathsf u)\bigr]d\mathsf u+v_a\int_0^{2a}g(\mathsf u)\bigl[p(\mathsf u-a)-p(a-\mathsf u)\bigr]d\mathsf u+u_a\int_0^{2a}g(\mathsf u)\bigl[q(\mathsf u-a)-q(a-\mathsf u)\bigr]d\mathsf u+2u_av_a\bigl[g(0)-g(2a)\bigr],$$
$C_{pq}(\mathsf u)=\int_{-a+\mathsf u}^{a}p(s)q(s-\mathsf u)ds$（$0\le\mathsf u\le2a$ 上的多项式）。一切归结为矩 $m_r=\int_0^{2a}g(\mathsf u)\mathsf u^{r}d\mathsf u$：
$$m_r=\sum_{k<K}\frac{\gamma(r+1,2ab_k)}{b_k^{r+3}}+\frac{r!}{2^{r+3}}\zeta\bigl(r+3,K+\tfrac14\bigr)\bigl[1-\bar\delta_r,1\bigr]+\sum_jc_j\frac{\ell_j^{r+2}}{(r+1)(r+2)},\qquad0\le\bar\delta_r=\frac{(r+1)e^{-b_KX}(b_KX)^{r}}{r!}\ (X=2a,\ b_KX\ge r)$$
（$\gamma$ 下不完全 $\Gamma$，Arb 内置；$\zeta(\cdot,K+\frac14)$ Hurwitz；$\bar\delta_r$ 是 Poisson 尾 $\Pr[\mathrm{Poisson}(b_kX)\le r]$ 在 $k\ge K$ 的单调上界），$g(0)=\frac14\zeta(2,\frac14)+\sum c_j\ell_j$，$g(2a)=\sum_k e_k/b_k^{2}$，$\langle P,u\rangle=\int_I2\cosh\frac x2\,u$ 用 `acb.integral`。$\mathsf M^{+}(u,v)=\mathcal G(u,v)-C_\lambda\langle u,v\rangle+\frac12\langle P,u\rangle\langle P,v\rangle$；广义本征向量在浮点里选（$K=120$，400 位），**Rayleigh 商在球算术里算**——任何向量都给合法上界。$\epsilon_1\le\lambda_1(\mathsf M^{+}|_{V_J})$ 是 Rayleigh–Ritz。

**收敛（$\lambda^{2}=2.5$）.** $J=8,12,16,20,25,30$：$1.04898,1.03357,1.03106,1.02964,1.02832,1.02761\ (\times10^{-5})$——代数收敛（基态在端点有 $u\log u$ 型的正则性亏损，源于 $g''=w\sim\frac1{2|u|}$）。与 Fourier（$N=160$）增广 Ritz 的 $1.02697\times10^{-5}$ 相差 $0.06\%$。**但在 $\lambda^{2}\ge4$ 多项式上界反而更紧**（表 9.6：$\lambda^{2}=4.5$ 时 $2.96\times10^{-15}$ 对 Fourier 的 $3.14\times10^{-14}$）——高 $\lambda$ 的偶基态光滑而 Fourier 尾方向 $\xi$ 在 $M_\xi=1500$ 截断的残余 $\sim10^{-14}$ 成了地板。两种上界**都**满足粘合 (5.3)，表 9.2 两列分别列出。

---

## 5. 引擎、两份实现与控制对象

### 5.1 引擎

| 引擎 | 文件 | 算什么 | 算术 | 用途 |
|---|---|---|---|---|
| E2 | `route-a/legacy/attempts/finite/refined-tails--engine-c-arb2.py`（类 `RigEngine2`，继承 `route-a/legacy/attempts/finite/block-lower-bound.md` `RigEngine`） | 定理 4″ 的 $G''(\mu)$（含引理 5′ 的远尾、可选 $\xi$）、增广 Ritz 矩阵 $A'^{\rm on}$、验证惯性（`route-a/legacy/attempts/finite/block-lower-bound.md` 引理 6） | arb 100 位，全部为球 | **承重**：表 9.1 的所有下界与 Fourier 上界 |
| D | `route-a/legacy/attempts/finite/refined-tails--engine-d.py` | 同一 $\bar G(\mu)$：闭式矩阵元（scipy `digamma`，$N$ 个对角元用 mpmath 三伽马）、复元和**直接求和** $m\le2\times10^{6}$（分块矩阵乘）、$2\times10^{6}$ 之外的标量估计、(5.1) 装配、`eigvalsh` 惯性；增广 Ritz 矩阵 | float64 | 第二份实现（`theorem_seventy_two`）：逐元对表（表 9.5） |
| G | `route-a/legacy/attempts/finite/refined-tails--grep.py`（类 `GRep`） | 定理 G 的 $\mathsf M^{+}$ 在 Legendre 空间 $V_J$ 的矩阵、Rayleigh 商 | arb 400 位 | 方法独立的 $\bar\epsilon_1$（表 9.6） |
| C | `route-a/legacy/attempts/finite/block-lower-bound--engine-c.py`（`route-a/legacy/attempts/finite/block-lower-bound.md`）＋ `sector_block`（`route-a/legacy/attempts/finite/refined-tails--certs.py` 内） | $E_{1500}$ 上的浮点参考值、$\xi$ 的形状、Ritz 向量 | float64 | 不承重 |
| 驱动 | `route-a/legacy/attempts/finite/refined-tails--certs.py` | 每个 $\lambda^{2}$：参考值 → 上界（E2 增广 Ritz）→ 下界（E2，$\mu$ 二分 14 步）→ 有限 $N$ 证书 | — | 产出 `route-a/legacy/attempts/finite/refined-tails--certs.jsonl` |

E2 的 $\mu$-二分：从 $[0.7\,\lambda_{\rm ref},(1+10^{-4})\lambda_{\rm ref}]$ 出发（$\lambda_{\rm ref}$ 为 $E_{1500}$ 浮点值），每步一次证书；记录**最后一次通过**的 $\mu$（承重）与首次失败的 $\mu$（诊断）。每张证书：`valid`（$\lambda_{M+1}>0$、$1+\sigma q_R>0$ 由球算术）、Gershgorin 分支（单点分支，计数精确）。

### 5.2 引擎 D 对 E2（表 9.5）

对每个网格点、每个下界量（$\epsilon_2$、$\lambda_2(\mathsf M^{+})$、$\alpha_2$）在其**认证的 $\mu$** 上比较：$A$ 块、近程 $S_{\le M}$（同一求和范围）、远尾 $S_{>M}$（E2：引理 5′；D：直接求和到 $2\times10^{6}$ ＋ $q_0q_0^*B_2^{\rm est}/\pi^{2}$ 型估计）、装配后的 $\bar G$（最大逐元差 $\Delta G$）、两者的最低两个特征值、D 的负特征值个数对 E2 的认证计数。

| $\lambda^{2}$ | 量 | $\mu$ | $\Delta A$ | $\Delta S_{\le M}$ | $\Delta S_{>M}$ | $\Delta\bar G$ | $\lambda_{\min}$ D | $\lambda_{\min}$ E2(mid) | $n_-$ D / E2 认证 | $\bar\epsilon_1$ 增广 Ritz D / E2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2.0 | $\epsilon_2$ | 7.2860e-02 | 1.8e-15 | 6.0e-19 | 7.3e-13 | 7.3e-13 | 6.551e-07 | 6.551e-07 | 0 / $\le$0 | 1.329317e-03 / 1.329317e-03 |
|  | $\lambda_2(\mathsf M^{+})$ | 6.6064e-01 | 1.8e-15 | 4.6e-19 | 6.8e-13 | 6.8e-13 | 2.823e-06 | 2.823e-06 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 8.4700e-02 | 1.8e-15 | 5.1e-19 | 7.3e-13 | 7.3e-13 | 1.263e-06 | 1.263e-06 | 0 / $\le$0 |  |
| 2.5 | $\epsilon_2$ | 1.6750e-03 | 6.0e-14 | 6.8e-16 | 1.2e-12 | 1.3e-12 | 2.754e-08 | 2.754e-08 | 0 / $\le$0 | 1.025849e-05 / 1.025849e-05 |
|  | $\lambda_2(\mathsf M^{+})$ | 7.6427e-02 | 6.0e-14 | 3.8e-16 | 1.6e-09 | 1.6e-09 | 6.928e-07 | 6.926e-07 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 2.0084e-02 | 6.0e-14 | 7.1e-16 | 1.2e-12 | 1.3e-12 | 3.376e-07 | 3.376e-07 | 0 / $\le$0 |  |
| 3.0 | $\epsilon_2$ | 1.4631e-05 | 5.9e-14 | 1.6e-15 | 1.2e-12 | 1.2e-12 | 1.035e-10 | 1.035e-10 | 0 / $\le$0 | 5.532827e-08 / 5.532829e-08 |
|  | $\lambda_2(\mathsf M^{+})$ | 1.4578e-03 | 5.9e-14 | 9.4e-16 | 1.6e-09 | 1.6e-09 | 1.715e-09 | 1.710e-09 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 1.4982e-02 | 5.9e-14 | 1.6e-15 | 1.2e-12 | 1.2e-12 | 1.533e-09 | 1.533e-09 | 0 / $\le$0 |  |
| 3.2 | $\epsilon_2$ | 2.0031e-06 | 4.1e-14 | 6.1e-15 | 1.9e-12 | 1.9e-12 | 2.682e-11 | 2.682e-11 | 0 / $\le$0 | 6.049169e-09 / 6.049193e-09 |
|  | $\lambda_2(\mathsf M^{+})$ | 2.9658e-04 | 4.1e-14 | 3.3e-15 | 4.6e-09 | 4.6e-09 | 4.898e-10 | 4.848e-10 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 6.2999e-03 | 4.1e-14 | 6.1e-15 | 1.9e-12 | 1.9e-12 | 4.342e-08 | 4.342e-08 | 0 / $\le$0 |  |
| 3.4 | $\epsilon_2$ | 2.4821e-07 | 4.4e-14 | 1.9e-15 | 1.9e-12 | 1.9e-12 | 1.495e-12 | 1.493e-12 | 0 / $\le$0 | 6.853457e-10 / 6.853630e-10 |
|  | $\lambda_2(\mathsf M^{+})$ | 4.8638e-05 | 4.4e-14 | 1.0e-15 | 4.6e-09 | 4.6e-09 | 4.917e-11 | 4.810e-11 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 1.7025e-03 | 4.4e-14 | 1.7e-15 | 1.9e-12 | 1.9e-12 | 6.993e-09 | 6.993e-09 | 0 / $\le$0 |  |
| 3.6 | $\epsilon_2$ | 3.3773e-08 | 5.7e-14 | 3.4e-15 | 1.8e-12 | 1.8e-12 | 4.452e-13 | 4.426e-13 | 0 / $\le$0 | 8.692063e-11 / 8.694194e-11 |
|  | $\lambda_2(\mathsf M^{+})$ | 6.8991e-06 | 5.7e-14 | 1.7e-15 | 4.6e-09 | 4.6e-09 | 3.624e-11 | 3.606e-11 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 3.3054e-04 | 5.7e-14 | 3.5e-15 | 1.8e-12 | 1.8e-12 | 8.695e-11 | 8.695e-11 | 0 / $\le$0 |  |
| 3.8 | $\epsilon_2$ | 4.5846e-09 | 3.9e-14 | 2.1e-15 | 1.8e-12 | 1.8e-12 | 4.469e-14 | 4.221e-14 | 0 / $\le$0 | 7.453077e-12 / 7.477150e-12 |
|  | $\lambda_2(\mathsf M^{+})$ | 1.1477e-06 | 3.9e-14 | 1.3e-15 | 4.6e-09 | 4.6e-09 | 1.198e-11 | 1.195e-11 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 5.3591e-05 | 3.9e-14 | 2.1e-15 | 1.8e-12 | 1.8e-12 | 9.585e-10 | 9.585e-10 | 0 / $\le$0 |  |
| 4.0 | $\epsilon_2$ | 4.2561e-10 | 4.5e-14 | 3.6e-15 | 2.8e-10 | 2.8e-10 | 2.343e-14 | 2.119e-14 | 0 / $\le$0 | 7.528191e-13 / 7.854355e-13 |
|  | $\lambda_2(\mathsf M^{+})$ | 1.5315e-07 | 4.5e-14 | 1.7e-15 | 1.5e-06 | 1.5e-06 | 2.492e-12 | 8.522e-13 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 1.0025e-05 | 4.5e-14 | 3.5e-15 | 2.8e-10 | 2.8e-10 | 1.857e-10 | 1.857e-10 | 0 / $\le$0 |  |
| 4.2 | $\epsilon_2$ | 4.7454e-11 | 6.6e-14 | 5.6e-15 | 1.9e-12 | 1.9e-12 | 1.990e-14 | 1.529e-14 | 0 / $\le$0 | 9.493616e-14 / 1.226422e-13 |
|  | $\lambda_2(\mathsf M^{+})$ | 1.7854e-08 | 6.7e-14 | 2.4e-15 | 5.9e-09 | 5.9e-09 | 2.498e-13 | 2.499e-13 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 1.4046e-06 | 6.6e-14 | 5.7e-15 | 1.9e-12 | 1.9e-12 | 2.257e-11 | 2.257e-11 | 0 / $\le$0 |  |
| 4.4 | $\epsilon_2$ | 6.6972e-12 | 5.1e-14 | 4.9e-14 | 2.3e-12 | 2.3e-12 | 2.543e-14 | 1.951e-14 | 0 / $\le$0 | 1.114217e-14 / 3.627286e-14 |
|  | $\lambda_2(\mathsf M^{+})$ | 2.3987e-09 | 5.1e-14 | 2.1e-14 | 5.9e-09 | 5.9e-09 | 8.147e-14 | 8.128e-14 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 1.7621e-07 | 5.1e-14 | 4.9e-14 | 2.3e-12 | 2.3e-12 | 1.499e-12 | 1.499e-12 | 0 / $\le$0 |  |
| 4.5 | $\epsilon_2$ | 2.2535e-12 | 5.9e-14 | 4.5e-15 | 1.9e-12 | 2.0e-12 | 2.635e-14 | 2.056e-14 | 0 / $\le$0 | 1.983764e-15 / 3.143797e-14 |
|  | $\lambda_2(\mathsf M^{+})$ | 9.7443e-10 | 5.9e-14 | 1.9e-15 | 5.9e-09 | 5.9e-09 | 3.560e-14 | 3.710e-14 | 1 / $\le$1 |  |
|  | $\alpha_2$ | 6.7205e-08 | 5.9e-14 | 4.5e-15 | 1.9e-12 | 2.0e-12 | 1.220e-13 | 1.203e-13 | 0 / $\le$0 |  |

$\Delta\cdot$ = 最大逐元绝对差（矩阵元量级 $O(1)$）；$\lambda_{\min}$ 列对 $\lambda_2(\mathsf M^{+})$ 取第二小特征值（第一个是 $\epsilon_1<\mu$，计数允许一个负值）。D 的复元和到 $2\times10^{6}$ 加标量尾估计，故 $\Delta S_{>M}$ 反映 D 的估计误差。

读法：$\Delta A\sim5\times10^{-14}$、$\Delta S_{\le M}\sim10^{-15}$ 是 float64 的极限（相同求和范围）；$\Delta S_{>M}\sim2\times10^{-12}$（奇）／$5\times10^{-9}$（偶）是 D 自己在 $m>2\times10^{6}$ 之外的**估计**误差（D 只用 $b_m$ 的主项估计余下的尾；偶扇区的主项把 $\mathcal J_m$ 换成 $\frac\pi2$，故更粗），不是 E2 的误差——E2 的远尾球半径 $\lesssim10^{-9}$ 相对。两者的最低特征值一致到 $\Delta G$ 投影到基态的量（$10^{-15}$–$10^{-12}$），**惯性在全部 33 张证书上一致**（D 的负本征值个数 $\le$ E2 认证的上界，且相等）。增广 Ritz 的 $\bar\epsilon_1$：D 与 E2 的绝对差 $\le3\times10^{-14}$——这是 float64 在 $161\times161$ 本征问题上的噪声底（$\lambda^{2}=2.0$：相对差 $3\times10^{-12}$；$3.0$：$3\times10^{-7}$；$\ge4.2$ 时 $\epsilon_1$ 本身 $\lesssim10^{-13}$，float64 已不能分辨）。⚠️ **$\lambda^{2}=4.0$ 是精确共振点**：$\theta_2=2\pi\log2/\log4=\pi$，故 $2\theta_2\equiv0$，引理 A 对该频率失效（$\rho=1$），引擎对这一个振荡和改用平凡包络 $[-B_k,B_k]$（合法，只损失紧度：$4.0$ 处 $\underline\epsilon_2$ 的损失 $11\%$ 含此项）；E2 的远尾矩阵在该点含这项的对角占优放大 $D_\rho$，所以表 9.5 在 $4.0$ 的 $\Delta S_{>M}$（奇 $2.8\times10^{-10}$、偶 $1.5\times10^{-6}$）量的是这个放大量，不是分歧。精确共振可用 $\ell_4=2\ell_2$ 的整数关系严格识别并按 $\cos\equiv1$ 精确求和，本文件未做（不需要）。

### 5.3 $g$-表示对 Fourier（表 9.6）

| $\lambda^{2}$ | 多项式 $J{=}12$ | $J{=}20$ | $J{=}30$ | Fourier 增广 Ritz（$N{=}160$, $M_\xi{=}1500$） | Fourier 平凡 Ritz（$N{=}160$） | ref $E_{1500}$ | 更紧者 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.0 | 1.3295e-03 | 1.3294e-03 | 1.3293e-03 | 1.3293e-03 | 1.3296e-03 | 1.3293e-03 | Fourier |
| 2.5 | 1.0336e-05 | 1.0296e-05 | 1.0276e-05 | 1.0258e-05 | 1.0269e-05 | 1.0258e-05 | Fourier |
| 3.0 | 5.6440e-08 | 5.5780e-08 | 5.5512e-08 | 5.5328e-08 | 5.5433e-08 | 5.5322e-08 | Fourier |
| 3.2 | 6.2904e-09 | 6.1347e-09 | 6.0895e-09 | 6.0492e-09 | 6.0672e-09 | 6.0478e-09 | Fourier |
| 3.4 | 7.4956e-10 | 6.9637e-10 | 6.9117e-10 | 6.8536e-10 | 6.8783e-10 | 6.8514e-10 | Fourier |
| 3.6 | 9.0450e-11 | 8.8631e-11 | 8.7982e-11 | 8.6942e-11 | 8.7336e-11 | 8.6881e-11 | Fourier |
| 3.8 | 8.3673e-12 | 7.8025e-12 | 7.5927e-12 | 7.4772e-12 | 7.5306e-12 | 7.4464e-12 | Fourier |
| 4.0 | 1.2176e-12 | 7.9249e-13 | 7.6801e-13 | 7.8544e-13 | 7.8477e-13 | 7.5486e-13 | poly |
| 4.2 | 6.3160e-13 | 9.7907e-14 | 9.6218e-14 | 1.2264e-13 | 1.2887e-13 | 9.4529e-14 | poly |
| 4.4 | 2.5760e-13 | 1.1247e-14 | 1.0654e-14 | 3.6273e-14 | 4.1796e-14 | 8.4707e-15 | poly |
| 4.5 | 1.3491e-13 | 3.2842e-15 | 2.9612e-15 | 3.1438e-14 | 4.0118e-14 | 3.0848e-15 | poly |

两列都是严格上界（球算术 Rayleigh 商）。多项式列的球半径 $\le10^{-17}$（400 位）。

### 5.4 控制对象

见 §0.5(3)：`route-a/legacy/attempts/finite/refined-tails--control.json`。数值：浮点参考 $\epsilon_1=-0.001420$、$\epsilon_2=-0.094101$、$\lambda_2(\mathsf M^{+})=0.477614$；严格 $\epsilon_2\le-0.094089$（增广 Ritz，$N=60$，$M_\xi=1500$）、$\epsilon_1\ge-0.001520$（块下界 $\mu=\epsilon_1^{\rm ref}-10^{-4}$ 一次通过）、$\epsilon_2\ge-0.114101$（块下界）；$g$-表示 $\epsilon_1\le-0.001416$（$J=20$）、Fourier 增广 Ritz $\epsilon_1\le-0.001420$。

### 5.5 复核清单（正结论的更高标准）

1. **方向**：远尾三对象都取**上界**（§3 开头），秩一偏差按范数扣在对角，$D_\rho$ 与 $E_r$ 都是 $\succeq$ 方向的放大——`certify2` 里每个减项都是 $G''$ 的一个上界项的替代。
2. **正定性前提**：$\lambda(M+1)>0$、$\lambda_m>0$（$N<m\le M$，逐个球）、$1+\sigma q_R>0$（奇）——三者由球算术在每张证书里检查（`valid`）。
3. **引理 C／H 的定义域**：$\omega_{M+1}=2\pi(M+1)/L\ge11$——$M=8000$、$L\le\log4.5$ 时 $\ge3.3\times10^{4}$。
4. **$\xi$ 不承重**：$\xi$ 由浮点数据选取，其取值只影响紧度；$A'$、$\eta_m$、$w$、$q_\xi$、Gram 全部用 $\xi$ 的精确（二进制）值在球算术里算。
5. **二分只取通过的 $\mu$**：表 9.1 的下界是最后一个 `ok=True` 的 $\mu$。
6. **两份实现**：表 9.5；**三方**（含 mpmath）抓到了 `route-a/legacy/attempts/finite/block-lower-bound.md` 的重复计数（§3.7），并证明其无害（引理 X）。
7. **上界两条路**：表 9.2 的粘合对 Fourier 增广 Ritz 与多项式 Ritz **分别**成立。
8. **控制对象**：§5.4。
9. **单调性粘合的前提**：$\lambda_k(\mathsf M^{\pm};\lambda)$ 非增（`route-a/legacy/attempts/finite/block-lower-bound.md` 推论 6）；网格端点 $3.0$ 与 `route-a/legacy/attempts/finite/block-lower-bound.md` 共用（本文件在 $3.0$ 重新认证，数字更紧：表 9.1）。
10. **有限 $N$ 定理与无穷维定理分离**（`CvS25-A4`，M11）：定理 10 不蕴含定理 9。

---

## 6. 证书与定理 9、10

网格：$\lambda^{2}\in\{2.0,2.5,3.0\}$（与 `route-a/legacy/attempts/finite/block-lower-bound.md` 对照）$\cup\{3.2,3.4,3.6,3.8,4.0,4.2,4.4,4.5\}$；一律 $N=160$、$M=8000$、$J=4$、$M_\xi=1500$、$t=1.57211$（`A-CORNER-NORM`：`route-a/legacy/attempts/finite/block-lower-bound.md` 定理 3 的证书 `certify_T_norm`（$K_0=300$、$K'=6000$）在本文件 11 个 $L$ 上逐点重跑，均给 $\|\mathsf T\|\le1.5721004\ldots<1.57211$——前 300 行的最大行和随 $L$ 从 $1.5331$（$2.0$）缓升到 $1.5432$（$4.5$），决定性的仍是解析项 $\frac\pi2\sqrt{1+1/602}$；驱动脚本在每点断言这一点）。原子：$(1,3]$ 一个（$\log2$）；$(3,4]$ 两个（$\log2,\log3$）；$(4,4.5]$ 三个（$\log2,\log3,\log4$；$c_4=\frac{\log2}2$）。

**表 9.1（网格证书；严格下界／严格上界；ref = $E_{1500}$ 浮点参考值）**

| $\lambda^{2}$ | 原子数 | $\bar\epsilon_1$ Fourier 增广 | $\bar\epsilon_1$ 多项式 $J{=}30$ | $\epsilon_1$ ref | $\underline\epsilon_2$ | $\bar\epsilon_2$ | $\epsilon_2$ ref | $\underline{\lambda_2(\mathsf M^{+})}$ | $\bar\lambda_2(\mathsf M^{+})$ | ref | $\underline\alpha_2$ | $\bar\alpha_2$ | ref | $\underline\epsilon_2$ 损失/ref |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2.0 | 0 | 1.3293e-03 | 1.3293e-03 | 1.3293e-03 | 7.28598e-02 | 7.32338e-02 | 7.32321e-02 | 6.60641e-01 | 6.60647e-01 | 6.60647e-01 | 8.47002e-02 | 8.50625e-02 | 8.50609e-02 | 0.5% |
| 2.5 | 1 | 1.0258e-05 | 1.0276e-05 | 1.0258e-05 | 1.67495e-03 | 1.69385e-03 | 1.69374e-03 | 7.64265e-02 | 7.64359e-02 | 7.64357e-02 | 2.00838e-02 | 2.00921e-02 | 2.00920e-02 | 1.1% |
| 3.0 | 1 | 5.5328e-08 | 5.5512e-08 | 5.5322e-08 | 1.46310e-05 | 1.49935e-05 | 1.49917e-05 | 1.45777e-03 | 1.45810e-03 | 1.45807e-03 | 1.49820e-02 | 1.50974e-02 | 1.50969e-02 | 2.4% |
| 3.2 | 2 | 6.0492e-09 | 6.0895e-09 | 6.0478e-09 | 2.00315e-06 | 2.07787e-06 | 2.07713e-06 | 2.96583e-04 | 2.96830e-04 | 2.96814e-04 | 6.29986e-03 | 6.42561e-03 | 6.42442e-03 | 3.6% |
| 3.4 | 2 | 6.8536e-10 | 6.9117e-10 | 6.8514e-10 | 2.48210e-07 | 2.58486e-07 | 2.58383e-07 | 4.86375e-05 | 4.86950e-05 | 4.86906e-05 | 1.70248e-03 | 1.75147e-03 | 1.75102e-03 | 3.9% |
| 3.6 | 2 | 8.6942e-11 | 8.7982e-11 | 8.6881e-11 | 3.37728e-08 | 3.52310e-08 | 3.52181e-08 | 6.89910e-06 | 6.90992e-06 | 6.90879e-06 | 3.30537e-04 | 3.43836e-04 | 3.43731e-04 | 4.1% |
| 3.8 | 2 | 7.4772e-12 | 7.5927e-12 | 7.4464e-12 | 4.58458e-09 | 4.85464e-09 | 4.85223e-09 | 1.14772e-06 | 1.14969e-06 | 1.14946e-06 | 5.35915e-05 | 5.59309e-05 | 5.59127e-05 | 5.5% |
| 4.0 | 2 | 7.8544e-13 | 7.6801e-13 | 7.5486e-13 | 4.25608e-10 | 4.78550e-10 | 4.78271e-10 | 1.53155e-07 | 1.53697e-07 | 1.53635e-07 | 1.00251e-05 | 1.09860e-05 | 1.09819e-05 | 11.0% |
| 4.2 | 3 | 1.2264e-13 | 9.6218e-14 | 9.4529e-14 | 4.74540e-11 | 5.45229e-11 | 5.44682e-11 | 1.78536e-08 | 1.79735e-08 | 1.79611e-08 | 1.40463e-06 | 1.59777e-06 | 1.59678e-06 | 12.9% |
| 4.4 | 3 | 3.6273e-14 | 1.0654e-14 | 8.4707e-15 | 6.69724e-12 | 7.88351e-12 | 7.85663e-12 | 2.39868e-09 | 2.41639e-09 | 2.41427e-09 | 1.76206e-07 | 2.03930e-07 | 2.03790e-07 | 14.8% |
| 4.5 | 3 | 3.1438e-14 | 2.9612e-15 | 3.0848e-15 | 2.25351e-12 | 2.77955e-12 | 2.75732e-12 | 9.74427e-10 | 9.82198e-10 | 9.81140e-10 | 6.72047e-08 | 7.74802e-08 | 7.74297e-08 | 18.3% |

参数：$N=160$、$M=8000$、$J=4$、$M_\xi=1500$、$t=1.57211$、二分 14 步；「ref」为 $E_{1500}$ 闭式浮点值（Rayleigh–Ritz，本身是上界，不承重）。上界列为 Fourier 增广 Ritz（定理 4″(i)）与 $g$-表示多项式 Ritz（定理 G）。$\bar\epsilon_2$、$\bar\lambda_2$、$\bar\alpha_2$ 为 Fourier 增广 Ritz。⚠️ $\lambda^{2}\ge4.2$ 时 $\epsilon_1$ 的浮点参考值已在 float64 的噪声底（$1501\times1501$ 矩阵的本征值绝对误差 $\sim10^{-15}$），**不是**可靠数字——$4.5$ 处多项式上界 $2.96\times10^{-15}$ 甚至低于「ref」，这不矛盾（ref 不是界）。

**表 9.2（粘合 (5.3)：$\bar\epsilon_1(\lambda_i)$ 对 $\min\{\underline\epsilon_2,\underline{\lambda_2(\mathsf M^{+})}\}(\lambda_{i+1})$；两种 $\bar\epsilon_1$ 分别检验）**

| $[\lambda_i^{2},\lambda_{i+1}^{2}]$ | $\bar\epsilon_1^{\rm F}(\lambda_i)$ | $\bar\epsilon_1^{\rm poly}(\lambda_i)$ | $\underline\epsilon_2(\lambda_{i+1})$ | $\underline{\lambda_2(\mathsf M^{+})}(\lambda_{i+1})$ | 裕量 (F) | 裕量 (poly) | A1 于区间 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $[2.0,2.5]$ | 1.329e-03 | 1.329e-03 | 1.675e-03 | 7.643e-02 | 1.3 | 1.3 | ✓✓ |
| $[2.5,3.0]$ | 1.026e-05 | 1.028e-05 | 1.463e-05 | 1.458e-03 | 1.4 | 1.4 | ✓✓ |
| $[3.0,3.2]$ | 5.533e-08 | 5.551e-08 | 2.003e-06 | 2.966e-04 | 36.2 | 36.1 | ✓✓ |
| $[3.2,3.4]$ | 6.049e-09 | 6.089e-09 | 2.482e-07 | 4.864e-05 | 41.0 | 40.8 | ✓✓ |
| $[3.4,3.6]$ | 6.854e-10 | 6.912e-10 | 3.377e-08 | 6.899e-06 | 49.3 | 48.9 | ✓✓ |
| $[3.6,3.8]$ | 8.694e-11 | 8.798e-11 | 4.585e-09 | 1.148e-06 | 52.7 | 52.1 | ✓✓ |
| $[3.8,4.0]$ | 7.477e-12 | 7.593e-12 | 4.256e-10 | 1.532e-07 | 56.9 | 56.1 | ✓✓ |
| $[4.0,4.2]$ | 7.854e-13 | 7.680e-13 | 4.745e-11 | 1.785e-08 | 60.4 | 61.8 | ✓✓ |
| $[4.2,4.4]$ | 1.226e-13 | 9.622e-14 | 6.697e-12 | 2.399e-09 | 54.6 | 69.6 | ✓✓ |
| $[4.4,4.5]$ | 3.627e-14 | 1.065e-14 | 2.254e-12 | 9.744e-10 | 62.1 | 211.5 | ✓✓ |

裕量 $=\min\{\underline\epsilon_2,\underline{\lambda_2(\mathsf M^{+})}\}(\lambda_{i+1})/\bar\epsilon_1(\lambda_i)$；「✓✓」= 两种上界各自满足 (5.3)。$[3.0,4.5]$ 链全部成立：True。区间 $[2.0,2.5]$、$[2.5,3.0]$ 由 `route-a/legacy/attempts/finite/block-lower-bound.md` 的细网格覆盖，此处只作对照。

**表 9.3（有限 $N=160$ 证书：$QW_\lambda^{N}$ 偶单）**

| $\lambda^{2}$ | $N$ | 偶单 | $\epsilon_1^{(N)}$ 区间 | 次低偶 $\ge$ | 最低奇 $\ge$ |
| --- | --- | --- | --- | --- | --- |
| 2.0 | 160 | ✓ | $[0.0013296365501,\ 0.00132963655011]$ | 6.60671e-01 | 7.42544e-02 |
| 2.5 | 160 | ✓ | $[1.02690986443e-05,\ 1.02690986684e-05]$ | 7.64680e-02 | 1.72708e-03 |
| 3.0 | 160 | ✓ | $[5.54325595808e-08,\ 5.5432578146e-08]$ | 1.45933e-03 | 1.55805e-05 |
| 3.2 | 160 | ✓ | $[6.0671904768e-09,\ 6.06724393973e-09]$ | 2.97330e-04 | 2.14979e-06 |
| 3.4 | 160 | ✓ | $[6.87793831163e-10,\ 6.87825845101e-10]$ | 4.88120e-05 | 2.68341e-07 |
| 3.6 | 160 | ✓ | $[8.72980129677e-11,\ 8.73364198834e-11]$ | 6.93084e-06 | 3.65494e-08 |
| 3.8 | 160 | ✓ | $[7.48235576207e-12,\ 7.53056785311e-12]$ | 1.15340e-06 | 5.09146e-09 |
| 4.0 | 160 | ✓ | $[7.32354604296e-13,\ 7.84767060243e-13]$ | 1.54418e-07 | 5.06635e-10 |
| 4.2 | 160 | ✓ | $[6.17610744014e-14,\ 1.28873993194e-13]$ | 1.80942e-08 | 5.70236e-11 |
| 4.4 | 160 | ✓ | $[-2.09011255715e-14,\ 4.17958372927e-14]$ | 2.43313e-09 | 8.21648e-12 |
| 4.5 | 160 | ✓ | $[-3.43200216331e-14,\ 4.01179391232e-14]$ | 9.89160e-10 | 2.89224e-12 |

**表 9.4（`theorem_seventy_three`：增广试验空间的下界，同一 $\lambda^{2}$、$N$、$M$；「原型」= `route-a/legacy/attempts/finite/block-lower-bound.md` float 原型截断在 $E_{1500}$）**

| $\lambda^{2}$ | $N$ | 量 | 无 $\xi$：下界（损失） | 有 $\xi$（$M_\xi=1500$）：下界（损失） | 增广 Ritz 上界 | ref ($E_{1500}$) | 原型损失 无/有 $\xi$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.5 | 60 | $\alpha_2$ | 0.0200689119（2.31e-05） | 0.02008915024（2.90e-06） | 0.02009233986 | 0.02009204731 | 2.17e-5 / 1.9e-7 |
| 2.5 | 60 | $\epsilon_2$ | 0.001639106882（5.46e-05） | 0.001688221063（5.52e-06） | 0.001694382877 | 0.001693738594 | — |
| 3.0 | 160 | $\epsilon_2$ | 1.463078233e-05（3.61e-07） | 1.489436108e-05（9.73e-08） | 1.49935075e-05 | 1.499170394e-05 | — |
| 2.5 | 160 | $\alpha_2$ | 0.0200836307（8.42e-06） | — | 0.02010612773 | 0.02009204731 | — |

「原型」= `route-a/legacy/attempts/finite/block-lower-bound.md` numpy 原型（复元截断在 $E_{1500}$，见 `route-a/legacy/attempts/finite/block-lower-bound--schur.py` 的后继 `theorem_seventy_three` 原型；不严格）。同一 $N$ 下 $\xi$ 把损失压 $\approx10$ 倍；原型的 $1.9\times10^{-7}$ 达不到，差额是 $(1500,\infty)$ 的模被 $\kappa$-倾倒的损失（§6 末）。

> **定理 9（A1 的无条件窗口）** `THM-CA`。A1（$QW_\lambda$ 谱底单、本征向量偶）对一切 $1<\lambda^{2}\le\Lambda_9:=4.5$ 成立。

*证.* `route-a/legacy/attempts/finite/block-lower-bound.md` 定理 7 给 $(1,3]$。表 9.2 的每个区间 $[\lambda_i,\lambda_{i+1}]$（$3.0\le\lambda_i<\lambda_{i+1}\le4.5$）上 (5.3) 成立（Fourier 与多项式两种 $\bar\epsilon_1$ 各自成立），由 `route-a/legacy/attempts/finite/block-lower-bound.md` 推论 6（`A-SECTOR-MONOTONE-K`）得 $\epsilon_1(\lambda)<\epsilon_2(\lambda)$、$\epsilon_1(\lambda)<\lambda_2(\mathsf M^{+};\lambda)$ 于整个区间；由 $QW_\lambda=\mathsf M^{+}\oplus\mathsf M^{-}$（宇称分解），谱底 $=\epsilon_1$ 单且偶。表 9.1 的下界由定理 4″(ii)（$\xi=0$）＋引理 5′＋`route-a/legacy/attempts/finite/block-lower-bound.md` 引理 6 认证，上界由定理 4″(i)（Fourier）与定理 G（多项式）认证；所有数字为球算术。$\square$

> **定理 10（`CCM25` 定理 5.10 的字面假设的实例）** `THM-CA`。表 9.3 的每个 $(\lambda^{2},160)$ 处 $QW_\lambda^{N}$ 偶单；结合 `route-a/legacy/attempts/finite/block-lower-bound.md` 定理 8，共 35 个 $(\lambda^{2},N)$。由 `CvS25-A4`（M11）它们不蕴含定理 9。

**关于 `theorem_seventy_three` 的判断（表 9.4）.** 固定 $N=60$、$\lambda^{2}=2.5$：$\alpha_2$ 的损失 $2.3\times10^{-5}\to2.9\times10^{-6}$（$\div8$），$\epsilon_2$ 的 $5.5\times10^{-5}\to5.5\times10^{-6}$（$\div10$）；$\lambda^{2}=3.0$、$N=160$：$\epsilon_2$ 的 $3.6\times10^{-7}\to9.7\times10^{-8}$。但 `route-a/legacy/attempts/finite/block-lower-bound.md` float 原型（复元截在 $E_{1500}$）在 $2.5$、$N=60$ 的 $1.9\times10^{-7}$ 达不到：差额 $\approx2.7\times10^{-6}$ 是 $m>1500$ 的模被 $\kappa$-倾倒（复元对角用 $d_m-\kappa$ 而非 $T_{mm}$）的二阶损失，主项估计式 $\frac{\langle y,q_0\rangle^{2}\kappa}{\pi^{2}}\sum_{m>M_\xi}\frac1{m^{2}d_m(d_m-\kappa)}$（$\langle y,q_0\rangle^{2}\approx0.4$）给 $1.4\times10^{-6}$，与实测同量级。它只随 $M_\xi^{-1}\log^{-2}M_\xi$ 衰减，而 $\eta_m$ 的代价 $\propto M_\xi\cdot M$——所以 `theorem_seventy_three` 的预期「$O(N^{-3})$」**不成立**（原因：倾倒损失是 $\xi$ 之外的模的性质，与 $N$ 无关）；`theorem_seventy_three` 的正确结论是「固定成本下 $\div10$」。而窗口推进**不需要**它：$\lambda^{2}\ge3$ 时基态尾质量随 $\lambda$ 迅速减小，$N=160$ 的压缩损失已是 $\epsilon_2$ 的 $2$–$18\%$（表 9.1）。

---

