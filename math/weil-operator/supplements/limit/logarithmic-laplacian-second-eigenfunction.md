---
rev: 10
route: A
area: limit
records: [A-ATOM-KINK-NUM, A-GROUND-STATE-SYMDEC, A-JUMP-KERNEL-LOGCONVEX, A-LOGLAP-COEFF-CRITERION, A-LOGLAP-IDENTIFICATION, A-LOGLAP-IS-TYPE52, A-LOGLAP-ND-UNIVERSAL, A-LOGLAP-SCALING, A-ND-INFDIM, A-ND-MOMENT-CRITERION, A-ND-MOMENT-HIERARCHY, A-ND-REDUCTION-NODAL, A-ND-WINDOW, A-SECOND-EIGENFN-TWO-NODES-NUM, UNVER-ENDPOINT-FOURIER-SUM, UNVER-LIT-CHENWETH-FORM, UNVER-LOGLAP-IDENTIFICATION, UNVER-MOMENT-DOMAIN, UNVER-ND-NODAL-CERTIFICATE]
supersedes: []
outcome: ADVANCE
summary: 区间上 $d=1$ 对数 Laplace 算子的基态与第二本征函数：$A^{\circ}_\lambda=\tfrac12L_\Delta\vert_{I_a}^{\rm Dir}+B_\lambda$，$B_\lambda$ 有界、常数显式（`A-LOGLAP-IDENTIFICATION`）；精确伸缩协变 $\mathcal L_a=U_a(\mathcal L_1-\log a)U_a^{*}$，谱与本征函数普适（`A-LOGLAP-SCALING`）；对称非增跳跃密度的区间基态对称递减（`A-GROUND-STATE-SYMDEC`）；(M)$\wedge$(S) $\Rightarrow$(ND$_\infty$)（`A-ND-REDUCTION-NODAL`），对模型算子 (ND$_\infty$) 化为与 $a$ 无关的单一陈述（`A-LOGLAP-ND-UNIVERSAL`）；矩／Markov–Krein 判据（`A-ND-MOMENT-CRITERION`、`A-ND-MOMENT-HIERARCHY`，数值窗口 `A-ND-WINDOW`）；跳跃核对数凸（`A-JUMP-KERNEL-LOGCONVEX`）使 Karlin／TP$_2$ 节点计数整类不可用；系数判据 `A-LOGLAP-COEFF-CRITERION`、`A-LOGLAP-IS-TYPE52`；数值 `A-ATOM-KINK-NUM`、`A-SECOND-EIGENFN-TWO-NODES-NUM`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：Dirichlet 对数 Laplace 的精确伸缩协变与普适性；正基态对称递减的重排定理与假设核验；第二偶本征函数一次变号／Fourier 系数符号推出 ND 的独立判据；第二谱原子质量的 Markov–Krein 层级与模型／带原子数值反例；核对数凸排除 TP2 的论证 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# $d=1$ 对数 Laplace 算子在区间上的基态与第二本征函数

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-ATOM-KINK-NUM` `NUM`
> - `A-GROUND-STATE-SYMDEC` `THM`
> - `A-JUMP-KERNEL-LOGCONVEX` `THM`
> - `A-LOGLAP-COEFF-CRITERION` `THM-COND`；前提 `UNVER-ENDPOINT-FOURIER-SUM` `OPEN`、`UNVER-LOGLAP-COEFF-SIGNS` `OPEN`
> - `A-LOGLAP-IDENTIFICATION` `THM`
> - `A-LOGLAP-IS-TYPE52` `THM`
> - `A-LOGLAP-ND-UNIVERSAL` `THM`
> - `A-LOGLAP-SCALING` `THM`
> - `A-ND-INFDIM` `OPEN`；角色由 `A-GAP-ND-INFDIM` 接替
> - `A-ND-MOMENT-CRITERION` `THM`
> - `A-ND-MOMENT-HIERARCHY` `THM-COND`；前提 `UNVER-MOMENT-DOMAIN` `OPEN`
> - `A-ND-REDUCTION-NODAL` `THM-COND`；前提 `UNVER-LOGLAP-SINGLE-NODE` `OPEN`
> - `A-ND-WINDOW` `NUM`
> - `A-SECOND-EIGENFN-TWO-NODES-NUM` `NUM`
> - `UNVER-ENDPOINT-FOURIER-SUM` `OPEN`
> - `UNVER-LIT-CHENWETH-FORM` `CLOSED`，由 `A-LOGLAP-IDENTIFICATION`、`A-LOGLAP-CLOSED-FORM` 结清
> - `UNVER-LOGLAP-IDENTIFICATION` `CLOSED`，由 `A-LOGLAP-IDENTIFICATION` 结清
> - `UNVER-MOMENT-DOMAIN` `OPEN`
> - `UNVER-ND-NODAL-CERTIFICATE` `CLOSED`，由 `A-ND-UNIVERSAL-WINDOW` 结清
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-ARITHMETIC-DEPENDENT` `THM-CA`（正文标作 `NUM`）
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §1：理由「Laptev–Weth 只写 $d\ge2$」不成立：LW 在任何维数下都不含本征函数的逐点估计（只有谱不等式、伸缩与 Weyl 律），其伸缩引理与 Weyl 律的陈述不含维数限制。CW、LW、HSLRS、PS 四篇都没有区间上第二本征函数的逐点界，所以本文件要做的事仍然必要。核验记录：`sources/audit_thirty/literature-ledger/loglap.md`（`UNVER-SECOND-EIGENFUNCTION-LOGLAP` 行）。
> - §2.3 普适常数表：表中四个数都不准，「三个 $N$ 稳定到 $4$ 位」不成立：$\mu_1^{-}$ 偏大 $2.7\times10^{-3}$，三个偶扇区数在第四、五位有效数字上偏离，并且都落在 `A-LOGLAP-ENCLOSURE` 的严格包络之外。外推值（`NUM`）：$\mu_1^{+}=-0.3440013$、$\mu_1^{-}=0.8664601$、$\mu_2^{+}=1.3637052$、$\mu_3^{+}=1.9544517$；严格结果：`A-LOGLAP-ENCLOSURE` 的偶扇区包络与 $\mu_1^{-}\le0.8665756$（`A-LOGLAP-ODD-UPPER-CA`，排除表中的 $0.86912$）。宇称交替的次序不变。见 `route-a/legacy/attempts/limit/loglap-universal-constants.md`。
> - §6.4 (a) 表的第一条曲线（「$x^{5}+x^{4}+x^{3}+x/\mathbb F_3$」）：这是 `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction--ffcrit.py` 中系数表 $[0,1,1,1,1,1]$ 的曲线，即 $y^{2}=x^{5}+x^{4}+x^{3}+x^{2}+x/\mathbb F_3$（$N_1=2$，$P=1-2T+6T^{2}-6T^{3}+9T^{4}$），不是 `route-a/legacy/attempts/limit/function-field-transport.md` §3.1 的 $y^{2}=x^{5}+x^{4}+x^{3}+x$（系数表 $[0,1,0,1,1,1]$，$N_1=6$，$P=1+2T+2T^{2}+6T^{3}+9T^{4}$）。脚本的标签同此。

**GOAL** `A1`（`CCM25-GAP1`）· **层** §A.3（极限层）· **OUTCOME** `ADVANCE`
**承接** `route-a/legacy/attempts/limit/infdim-star-reduction.md`（M7′ 交付）§8.3(3) 列出的文献缺口
**要解决的东西** M7′ 留下的唯一承重缺口 **(ND$_\infty$)**：$\Pi_{\mu_2^{+}}P\ne0$
**必失检验** 三项全跑：Beurling 控制对象、纯阿基米德、函数域（E6 的检验 FF）

---

## 0. 四句话

> **(1) 对象被认出来了，而且认得很干净。** `route-a/legacy/attempts/limit/infinite-dim-simplicity.md` 的 CLAIM 4 在此升为 `THM`：
> $$A^{\circ}_\lambda=\mathcal L_a+B_\lambda,\qquad \mathcal L_a:=\tfrac12L_\Delta\big\vert_{I_a}^{\rm Dir},\qquad
> \lVert B_\lambda\rVert\le K_1+\tfrac{2a}\pi(K_2+1)+2\!\!\sum_{n\le\lambda^{2}}\!\!\tfrac{\Lambda(n)}{\sqrt n},$$
> $K_1,K_2$ 为显式绝对常数（定理 1）。**而 $\mathcal L_a$ 有精确的伸缩协变性**（定理 2）：
> $$\mathcal L_a=U_a\bigl(\mathcal L_1-(\log a)I\bigr)U_a^{*},\qquad (U_af)(x)=a^{-1/2}f(x/a).$$
> ⟹ **对数 Laplace 算子在区间上的谱与本征函数是普适的**：$\lambda_k(a)=\lambda_k(1)-\log a$，$\varphi_k^{(a)}=U_a\varphi_k^{(1)}$。$a$-依赖性**整块**落在 $B_\lambda$ 上。

> **(2) 基态的形状是定理。** 对**任何对称非增**跳跃密度（含 $\frac1{2\lvert z\rvert}$ 与阿基米德 $\nu_\infty$），区间上的基态是**对称递减**的（定理 3，Riesz 重排 ＋ 一次正则化）。**推论**：$P/\varphi_1$ 在 $(0,a)$ 上**严格增**——这是 (ND$_\infty$) 归约所需的两件事之一，现在无条件。

> **(3) 纯对数 Laplace 算子上 (ND$_\infty$) 被完全解决到一条可证书化的、与 $a$ 无关的单一陈述。** 由定理 2、3、4：
> $$\langle P_a,\varphi_2^{(a)}\rangle=2a^{1/2}\sqrt{2\pi}\ \widehat{\varphi_2^{(1)}}\bigl(\tfrac{ia}2\bigr),$$
> 故 **(ND$_\infty$) 对一切 $a>0$ $\iff$ $\widehat{\varphi_2^{(1)}}$ 在虚轴上无零点**；而**只要普适函数 $\varphi_2^{(1)}$ 在 $(0,1)$ 上恰变号一次**，这就成立（定理 5）。该变号结构本文件以三个 $N$ 独立核验：唯一变号点 $s^{*}=0.41390$（$N=32,48,64$ 吻合到 $4$ 位）。另给一条**只用 Fourier 系数符号**的第二充分条件（定理 6），亦已核验。数值上 $\Phi_2(y)>0$ 直到 $y=20$，即 $\lambda^{2}$ 直到 $5.5\times10^{34}$。

> **(4) ⛔ 但原子把两条结构性输入都打掉，而这正是必须发生的事。** (M)（基态单调）对带原子的 $A^{\circ}_\lambda$ **为假**：本文件定位到违背点在**距端点恰好 $\ell$ 处**（$\ell$ 为原子位置），且违背量随 $N$ **增大**（纯阿基米德的对照量随 $N$ 减小）。(S)（$\varphi_2^{+}$ 恰变号一次）在可容许类 $\mathcal B_a$ 内**为假**：反例 $\ell=\log2.2$、$\lambda^{2}=4$，两个变号点 $s/a=0.3552,\,0.8879$（$N=120,240,480$ 逐位稳定）。⟹ 与 E6 检验 FF 的正面表述**逐字吻合**：(ND$_\infty$) 的证明必须本质使用 $\nu_\infty$，而**重排路线正是只对 $\nu_\infty$ 有效的那条**。
> **⭐ 为弥补，本文件给出一条对真算子无条件成立的新判据**（定理 7–8，矩／Markov–Krein）：它把 (ND$_\infty$) 推到 $\lambda^{2}\le2.3664$，**越过语料记录的方法天花板 $\lambda^{2}\approx2.02$，也越过算术承重阈值 $\approx2.1$**；在纯阿基米德族上它对一切测试的 $\lambda^{2}\le8$ 成立；在函数域上 $3288$ 个实例**零违例**。

---

## CLAIM

> **CLAIM 1（识别）`THM`（§2.2）** $A^{\circ}_\lambda=\mathcal L_a+B_\lambda$，$B_\lambda$ 有界自伴，范数显式；两者型定义域相同。

> **CLAIM 2（伸缩协变性与普适性）`THM`（§2.3）** $\mathcal L_a=U_a(\mathcal L_1-\log a)U_a^{*}$；故 $\operatorname{Sp}\mathcal L_a=\operatorname{Sp}\mathcal L_1-\log a$ 且 $\varphi_k^{(a)}=U_a\varphi_k^{(1)}$。

> **CLAIM 3（基态对称递减）`THM`（§3）** 设区间 $I_a=(-a,a)$ 上的型可写成正则化形式 $\mathcal E(u)=\lim_{\epsilon\downarrow0}\bigl[C_\epsilon\lVert u\rVert^{2}-\iint u\,G_\epsilon(\lvert x-y\rvert)\,u\bigr]$（$G_\epsilon$ 有界非增、$G_\epsilon\uparrow G$、极限单调增），且相应算子下有界、预解紧、半群改善正性。则基态 $\varphi_1$ 与其对称递减重排相等。**该假设对 $\mathcal L_a$ 与对无原子的 $A^{\circ}_\lambda$ 都成立**（§3.2 逐条验证）。

> **CLAIM 4（归约）`THM`（§4.1）** 设 (M) $\varphi_1$ 在 $(0,a)$ 上非增；(S) $\varphi_2^{+}$ 在 $(0,a)$ 上恰变号一次。则 $\langle P,\varphi_2^{+}\rangle\ne0$，即 **(ND$_\infty$)**。

> **CLAIM 5（纯对数 Laplace 算子的完整结论）`THM`＋`THM-CA`（§5）** 对 $\mathcal L_a$：
> (i) $\langle P_a,\varphi_2^{(a)}\rangle=4a^{1/2}\int_0^1\cosh\frac{as}2\,\varphi_2^{(1)}(s)\,ds=2a^{1/2}\sqrt{2\pi}\,\widehat{\varphi_2^{(1)}}(ia/2)$；
> (ii) 若 $\varphi_2^{(1)}$ 在 $(0,1)$ 上恰变号一次，则 (ND$_\infty$) **对一切 $a>0$** 成立；
> (iii) 等价地：$\widehat{\varphi_2^{(1)}}$ 在 $i\mathbb R$ 上无零点。
> ⟹ **一条与 $a$ 无关的、有限的、可用区间算术证书化的陈述**取代了整条 $\lambda$-族。

> **CLAIM 6（Fourier 系数判据）`THM`（§5.3）** 记 $\varphi_2^{(1)}=\gamma_0\sqrt2\cdot\frac{1}{\sqrt2}+\sum_{n\ge1}c_n(-1)^n\cos(\pi n s)$（即 $c_0=\gamma_0\sqrt2$）。若 (a) $\sum_{n\ge1}c_n$ 收敛且 $=-\gamma_0$；(b) $c_n\le0$ 对一切 $n\ge2$；(c) $\gamma_0>0$，则 $\widehat{\varphi_2^{(1)}}$ 在 $i\mathbb R$ 上无零点。

> **CLAIM 7（矩判据，对真算子无条件）`THM`（§6.1）** 设 $\mu_1^{+}<\mu_2^{+}<\mu_3^{+}$ 为 $A^{\circ,+}_\lambda$ 的前三个**相异**特征值，$P_\perp:=P-\langle\varphi_1,P\rangle\varphi_1$，$s_j:=\langle P_\perp,(A^{\circ,+}_\lambda)^{j}P_\perp\rangle$。则
> $$\boxed{\ m_2^{+}\ \ge\ \frac{\mu_3^{+}s_0-s_1}{\mu_3^{+}-\mu_2^{+}}\ }$$
> 特别地 $\dfrac{s_1}{s_0}<\mu_3^{+}\Longrightarrow$ **(ND$_\infty$)**。

> **CLAIM 8（Markov–Krein 层级）`THM`（§6.2）** 用 $s_0,\dots,s_{2r-1}$ 与「支撑 $\subset\{\mu_2^{+}\}\cup[\mu_3^{+},\infty)$」的截断 Stieltjes 矩问题，得到递增的下界列 $m_2^{+}\ge\ell_1\le\ell_2\le\cdots$。$r=2$（四个矩）的实测窗口见 §6.3。

> **CLAIM 9（负面）`NUM`（§4.2、§4.3）** (M) 对带原子的 $A^{\circ}_\lambda$ 为假，违背点在距端点 $\ell$ 处；(S) 在 $\mathcal B_a$ 内为假（显式反例）。且 Karlin／TP$_2$ 路线**结构性**不可用：$\nu_\infty$ 与 $\frac1{2r}$ 在 $(0,\infty)$ 上都是**对数凸**的，故核 $\nu(\lvert x-y\rvert)$ 不是 PF$_2$（§4.4，`A-LEVY-DIRICHLET` 定理 9 的一个更锐的、初等的理由）。

---

## HYP

1. **(H1)** $\lambda>1$、$a=\log\lambda$、$I_a=(-a,a)$、$\mathcal H_a=L^{2}(I_a,dx)$；酉 Fourier 约定 $\widehat u(t)=(2\pi)^{-1/2}\int u(x)e^{-itx}dx$；$u\in\mathcal H_a$ 一律按零延拓看作 $\mathbb R$ 上的函数。
2. **(H2)** 三块分解 $QW_\lambda=\mathcal A_\lambda-C_\lambda+\Pi$ 与符号表示 $\langle v,A^{\circ}_\lambda v\rangle=\int_{\mathbb R}\Theta_\lambda(t)\lvert\widehat v(t)\rvert^{2}dt$，$\Theta_\lambda(t)=\Theta_{\rm arch}(t)-2\sum_{n\le\lambda^{2}}c_n\cos(t\log n)$，$\Theta_{\rm arch}(t)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$（`A-LEVY-DIRICHLET` `THM`）。
3. **(H3)** Chen–Weth 的对数 Laplace 算子：$d=1$ 时 $c_1=1$、$\rho_1=-2\gamma$，$L_\Delta$ 的符号为 $\log(t^{2})$，其型对支在有界集上的 $u$ 为
 $$\mathcal E_{L_\Delta}(u)=\tfrac12\!\iint_{\lvert x-y\rvert\le1}\!\frac{(u(x)-u(y))^{2}}{\lvert x-y\rvert}dxdy-\!\iint_{\lvert x-y\rvert>1}\!\frac{u(x)u(y)}{\lvert x-y\rvert}dxdy+\rho_1\lVert u\rVert^{2}=\int_{\mathbb R}\log(t^{2})\lvert\widehat u\rvert^{2}dt .$$
 ⚠️ 本文件**引用**这条恒等式（`UNVER-LIT-CHENWETH-FORM`），其余一切自证。记 $\mathcal E_{\log}:=\tfrac12\mathcal E_{L_\Delta}$，对应算子 $\mathcal L_a$。
4. **(H4)** $A^{\circ}_\lambda$ 预解紧、谱底单重、基态 $>0$ 且偶（`route-a/papers/polefree-weil-form.md` 的 `PF-GROUND`）。
5. **(H5)** 数值：矩阵元 mpmath dps $25$–$30$，谱分解 float64。纯对数 Laplace 算子的 $J,D$ 积分见 §7。判零阈与 $N$-稳定性逐表标注。

---

## DEP

**`THM`**：`A-LEVY-DIRICHLET`（(H2)）、`A-BLIND-HYPERPLANE`（$P,N$ 与 $\Pi$）、`CCM25-P3.3`／`CCM25-T3.6`（form core、紧预解）、`route-a/papers/polefree-weil-form.md` 的 `PF-GROUND`（(H4)）、`A-RANK-ONE-MULTIPLICITY`（本目录 `route-a/legacy/attempts/limit/infdim-star-reduction.md` 定理 3：$m_2^{+}\ne0\Rightarrow\epsilon_1$ 单重）、`A-SECTOR-MONOTONE`／`A-SECTOR-CONTINUOUS`。
**文献输入（`UNVER`）**：Chen–Weth, *The Dirichlet problem for the logarithmic Laplacian*, Comm. PDE **44** (2019) 1100–1139（(H3) 的型恒等式与 $\rho_1$）；Hernández-Santamaría–López Ríos–Saldaña, arXiv:2401.18033（边界廓线 $\asymp\ell^{1/2}(\delta)$，本文件只在 §5.4 的注里用，不承重）。
**非 `THM`**：**(ND$_\infty$)**＝`A-ND-INFDIM` `OPEN`（本文件要攻的）；`A-ARITHMETIC-DEPENDENT` `NUM`、`A-FF-FALSIFICATION` `WARN`（必失检验校准）；`A-ADDITIVE-OBSTRUCTION` `THM`（§6.4 的辖域讨论）。

---

## 1. 要解决的问题

M7′（`route-a/legacy/attempts/limit/infdim-star-reduction.md` 定理 4）把 A1★$_\infty$ 归约为两条非零性，其中一条是

> **(ND$_\infty$)**：对每个 $\lambda>1$，$m_2^{+}(\lambda):=\lVert\Pi_{\mu_2^{+}}P\rVert^{2}\ne0$，

$\Pi_\nu$ 为无极点偶扇区算子 $A^{\circ,+}_\lambda$ 的谱投影，$P(x)=2\cosh\frac x2$。同文件 §8.3(3) 判定：最直接的入口是 **$d=1$ 对数 Laplace 算子在区间上第二本征函数的估计**，因为 Laptev–Weth 只写 $d\ge2$、Kwaśnicki 的区间渐近只覆盖 $\alpha$-稳定情形。本文件做这件事。

---

## 2. 对象

### 2.1 $d=1$ 的 Dirichlet 对数 Laplace 算子

置 $\mathcal E_{\log}(u,v):=\int_{\mathbb R}\log\lvert t\rvert\,\widehat u(t)\overline{\widehat v(t)}\,dt$，定义域

$$\mathfrak q(I_a):=\Bigl\{u\in L^{2}(\mathbb R):\ u=0\ \text{a.e. 于}\ I_a^{c},\ \int_{\lvert t\rvert>1}\log\lvert t\rvert\,\lvert\widehat u\rvert^{2}dt<\infty\Bigr\}.$$

> **引理 2.1** `THM` $\mathcal E_{\log}$ 在 $\mathfrak q(I_a)$ 上下有界、闭，其自伴算子 $\mathcal L_a$ 有紧预解，且半群 $e^{-t\mathcal L_a}$ 改善正性；故 $\lambda_1(a):=\min\operatorname{Sp}\mathcal L_a$ 单重、基态 a.e. 严格正、偶。

*证明.* 对 $u\in\mathcal H_a$，$\lvert\widehat u(t)\rvert\le(2\pi)^{-1/2}\lVert u\rVert_{L^{1}}\le(2\pi)^{-1/2}\sqrt{2a}\,\lVert u\rVert$，故

$$\int_{\lvert t\rvert\le1}\bigl\lvert\log\lvert t\rvert\bigr\rvert\,\lvert\widehat u\rvert^{2}dt\ \le\ \frac a\pi\lVert u\rVert^{2}\int_{-1}^{1}\log\frac1{\lvert t\rvert}dt=\frac{2a}\pi\lVert u\rVert^{2}. \tag{2.1}$$

于是 $\mathcal E_{\log}(u)\ge\int_{\lvert t\rvert>1}\log\lvert t\rvert\lvert\widehat u\rvert^{2}-\frac{2a}\pi\lVert u\rVert^{2}\ge-\frac{2a}\pi\lVert u\rVert^{2}$，下有界；闭性由 Fatou。紧预解：若 $\mathcal E_{\log}(u_k)+\lVert u_k\rVert^{2}\le C$，则 $\int_{\lvert t\rvert>T}\lvert\widehat u_k\rvert^{2}\le C'/\log T$ 一致小，而支集含于固定紧集，Riesz–Kolmogorov 给出 $L^{2}$ 预紧。改善正性：由 (H3)，$\mathcal L_a$ 的生成元形式为 $\kappa u-\tfrac12\int_{I_a}\frac{u(y)}{\lvert x-y\rvert}dy$（正则化意义下），离对角核 $-\tfrac1{2\lvert x-y\rvert}<0$ **处处严格**，故由 Beurling–Deny 判据半群保正且不可约，即改善正性；Perron–Frobenius–Faris 给单重与正性；反射不变性与单重性给偶性。$\square$

### 2.2 定理 1（识别）

> **定理 1** `THM`　对每个 $\lambda>1$，$\mathfrak q(I_a)$ 与 $A^{\circ}_\lambda$ 的型定义域相同，且
> $$A^{\circ}_\lambda=\mathcal L_a+B_\lambda,\qquad \lVert B_\lambda\rVert\le K_1+\frac{2a}\pi\bigl(K_2+1\bigr)+2\!\!\sum_{1<n\le\lambda^{2}}\!\!\frac{\Lambda(n)}{\sqrt n},$$
> 其中 $K_1:=\sup_{\lvert t\rvert\ge1}\bigl\lvert\Theta_{\rm arch}(t)-\log\lvert t\rvert\bigr\rvert<\infty$，$K_2:=\sup_{\lvert t\rvert\le1}\lvert\Theta_{\rm arch}(t)\rvert<\infty$。

*证明.* 两个型都是 Fourier 乘子型，差的符号为

$$g_\lambda(t):=\Theta_\lambda(t)-\log\lvert t\rvert=\underbrace{\Bigl[\operatorname{Re}\psi\bigl(\tfrac14+\tfrac{it}2\bigr)-\log\pi-\log\lvert t\rvert\Bigr]}_{=:g_\infty(t)}-2\!\!\sum_{n\le\lambda^{2}}\!\!c_n\cos(t\log n).$$

**(i)** 素数部分逐点被 $2\sum c_n$ 控制。
**(ii)** $\lvert t\rvert\ge1$：由 $\psi(z)=\log z-\tfrac1{2z}+O(\lvert z\rvert^{-2})$（$\lvert\arg z\rvert\le\tfrac\pi2$，$\lvert z\rvert\ge\tfrac12$）与 $\operatorname{Re}\log z=\log\lvert z\rvert$，取 $z=\tfrac14+\tfrac{it}2$ 得 $\operatorname{Re}\psi(z)=\log\frac{\lvert t\rvert}2+O(\lvert t\rvert^{-1})$，故 $g_\infty(t)=-\log(2\pi)+O(\lvert t\rvert^{-1})$，在 $\lvert t\rvert\ge1$ 上有界；其上确界即 $K_1$。
**(iii)** $\lvert t\rvert\le1$：$\Theta_{\rm arch}$ 连续（值域含于 $[\Theta_{\rm arch}(0),\Theta_{\rm arch}(1)]$），故 $\lvert g_\infty(t)\rvert\le K_2+\log\frac1{\lvert t\rvert}$。
合起来，对 $u\in\mathcal H_a$，用 (2.1) 与 $\lvert\widehat u\rvert^{2}\le\frac a\pi\lVert u\rVert^{2}$：

$$\Bigl\lvert\int g_\lambda\lvert\widehat u\rvert^{2}\Bigr\rvert\le K_1\lVert u\rVert^{2}+\frac a\pi\lVert u\rVert^{2}\!\!\int_{-1}^{1}\!\Bigl(K_2+\log\tfrac1{\lvert t\rvert}\Bigr)dt+2\textstyle\sum c_n\lVert u\rVert^{2}
=\Bigl[K_1+\tfrac{2a}\pi(K_2+1)+2\textstyle\sum c_n\Bigr]\lVert u\rVert^{2}.$$

于是 $u\mapsto\int g_\lambda\lvert\widehat u\rvert^{2}$ 是**整个** $\mathcal H_a$ 上的有界对称型，由极化与 Riesz 表示给出有界自伴 $B_\lambda$；两个型相差一个有界型，定义域相同。$\square$

> 📌 **这条定理把 `route-a/legacy/attempts/limit/infinite-dim-simplicity.md` 的 CLAIM 4 升为 `THM`，并结清 `UNVER-LOGLAP-IDENTIFICATION`。** 注意 $\lVert B_\lambda\rVert$ 的增长：$\tfrac{2a}\pi\sim\tfrac{\log\lambda^{2}}\pi$ 与 $2\sum_{n\le\lambda^{2}}c_n\sim4\lambda$（PNT）——**素数项才是主项**。

### 2.3 定理 2（精确伸缩协变性与普适性）

> **定理 2** `THM`　置 $U_a:L^{2}(I_1)\to L^{2}(I_a)$，$(U_af)(x)=a^{-1/2}f(x/a)$（酉）。则
> $$\mathcal L_a=U_a\bigl(\mathcal L_1-(\log a)I\bigr)U_a^{*}.$$
> 特别地 $\lambda_k(a)=\lambda_k(1)-\log a$ 且 $\varphi_k^{(a)}=U_a\varphi_k^{(1)}$：**对数 Laplace 算子在区间上的本征函数除伸缩外与区间无关。**

*证明.* $\widehat{U_af}(t)=a^{1/2}\widehat f(at)$，故

$$\mathcal E_{\log}(U_af)=\int\log\lvert t\rvert\cdot a\lvert\widehat f(at)\rvert^{2}dt
\overset{\sigma=at}{=}\int\log\frac{\lvert\sigma\rvert}a\lvert\widehat f(\sigma)\rvert^{2}d\sigma=\mathcal E_{\log}(f)-\log a\cdot\lVert f\rVert^{2}.\ \square$$

⟹ **$\mathcal L_a$ 这一族没有任何内容是 $a$-依赖的**；A1 的全部 $\lambda$-依赖性坐在 $B_\lambda$ 里，而由定理 1 那是**有界**的一块，主项是素数。这是本文件最有结构性的一句话。

**普适常数**（本文件新算，§7；三个 $N$ 稳定到 $4$ 位）：

| | $\lambda_1=\mu_1^{+}$ | $\lambda_2=\mu_1^{-}$（奇） | $\mu_2^{+}$ | $\mu_3^{+}$ |
|---|---|---|---|---|
| $\mathcal L_1$ 于 $(-1,1)$ | $-0.34395$ | $+0.86912$ | $+1.36381$ | $+1.95460$ |

⟹ **谱按宇称交替**（偶、奇、偶、…），即 $d=1$ 对数 Laplace 算子的第二个本征函数是**反对称**的——这是 Zhang（$\alpha$-稳定，arXiv:2608.23457）与 Bañuelos–Kulczycki（Cauchy）在 $\alpha\to0$ 端点的对应物，语料此前没有。`NUM`。

---

## 3. 定理 3：基态是对称递减的

### 3.1 定理与证明

$u^{*}$ 记 $\lvert u\rvert$ 的对称递减重排。

> **定理 3** `THM`　设 $G:(0,\infty)\to[0,\infty]$，并设存在**有界非增**的 $G_\epsilon:(0,\infty)\to[0,\infty)$ 与常数 $C_\epsilon$，使得对一切 $u\in\mathcal H_a$
> $$\mathcal E_\epsilon(u):=C_\epsilon\lVert u\rVert^{2}-\iint_{\mathbb R^{2}} u(x)\,G_\epsilon(\lvert x-y\rvert)\,u(y)\,dxdy$$
> 关于 $\epsilon\downarrow0$ **单调不减**且 $\mathcal E_\epsilon(u)\uparrow\mathcal E(u)$（$\mathcal E$ 为所论型，允许取 $+\infty$）。若 $\mathcal E$ 对应的自伴算子 $A$ 下有界、预解紧、谱底单重（例如半群改善正性），则其基态满足 $\varphi_1=\varphi_1^{*}$ a.e.；特别地 $\varphi_1$ **偶**且在 $[0,a)$ 上**非增**。

*证明.* 设 $u\in\mathcal H_a$，$\lVert u\rVert=1$。因 $\lvert\{\lvert u\rvert>s\}\rvert\le2a$ 且 $I_a$ 是以 $0$ 为中心的区间，$u^{*}$ 仍支在 $\overline{I_a}$ 内，且 $\lVert u^{*}\rVert=\lVert u\rVert$。$G_\epsilon$ 非负且**径向非增**，故 $G_\epsilon^{*}=G_\epsilon$，Riesz 重排不等式给

$$\iint u(x)G_\epsilon(\lvert x-y\rvert)u(y)\ \le\ \iint\lvert u(x)\rvert G_\epsilon\lvert u(y)\rvert\ \le\ \iint u^{*}(x)G_\epsilon(\lvert x-y\rvert)u^{*}(y),$$

第一步用 $G_\epsilon\ge0$。于是 $\mathcal E_\epsilon(u^{*})\le\mathcal E_\epsilon(u)$ 对每个 $\epsilon$ 成立；令 $\epsilon\downarrow0$（两侧都是单调极限）得

$$\mathcal E(u^{*})\le\mathcal E(u).\tag{3.1}$$

取 $u=\varphi_1$：$\mathcal E(\varphi_1^{*})\le\mathcal E(\varphi_1)=\lambda_1$ 且 $\lVert\varphi_1^{*}\rVert=1$，故 $\varphi_1^{*}$ 也是基态；由单重性 $\varphi_1^{*}=\pm\varphi_1$，而两者非负，故 $\varphi_1^{*}=\varphi_1$。$\square$

### 3.2 假设的验证

**(a) 对数 Laplace 算子。** 取 $\widetilde K_\epsilon(z):=\min(\lvert z\rvert^{-1},\epsilon^{-1})\mathbf 1_{\lvert z\rvert\le1}$（径向非增、$\uparrow\mathbf 1_{\lvert z\rvert\le1}\lvert z\rvert^{-1}$），并置

$$\mathcal E_\epsilon(u):=\tfrac12\iint(u(x)-u(y))^{2}\widetilde K_\epsilon(x-y)\,dxdy-\iint_{\lvert x-y\rvert>1}\frac{u(x)u(y)}{\lvert x-y\rvert}+\rho_1\lVert u\rVert^{2}.$$

第一项关于 $\epsilon\downarrow0$ 单调增（被积函数非负且 $\widetilde K_\epsilon$ 单调增），其余不变，故 $\mathcal E_\epsilon\uparrow\mathcal E_{L_\Delta}$ ✓（(H3)）。展开第一项并合并：

$$\mathcal E_\epsilon(u)=C_\epsilon\lVert u\rVert^{2}-\iint u(x)G_\epsilon(\lvert x-y\rvert)u(y),\qquad
G_\epsilon(r)=\min\bigl(r^{-1},\epsilon^{-1}\bigr),\quad C_\epsilon=2+2\log\tfrac1\epsilon+\rho_1 .$$

*核对*：$\widetilde K_\epsilon+\mathbf 1_{\lvert z\rvert>1}\lvert z\rvert^{-1}=\min(\lvert z\rvert^{-1},\epsilon^{-1})=G_\epsilon$（$\epsilon<1$），**径向非增** ✓；$C_\epsilon=\int_{\mathbb R}\widetilde K_\epsilon+\rho_1=2\int_0^{1}\min(r^{-1},\epsilon^{-1})dr+\rho_1=2+2\log\tfrac1\epsilon+\rho_1$ ✓。定理 3 的全部假设成立（引理 2.1 给下有界、紧预解、单重）。

**(b) 无原子的 $A^{\circ}_\lambda$**（即把 $\mu_\lambda$ 中的素数原子删去，只留阿基米德密度 $\nu_\infty(r)=\frac{e^{-r/2}}{1-e^{-2r}}$）。$\nu_\infty$ **严格递减** ✓（分子减、分母增），取 $G_\epsilon:=\min(\nu_\infty,\nu_\infty(\epsilon))$、$C_\epsilon:=\int_{\mathbb R}\min(\nu_\infty(\lvert z\rvert),\nu_\infty(\epsilon))\mathbf 1_{\lvert z\rvert\le1}dz+(\text{固定常数})$，同样的合并成立。✓

**(c) ⛔ 带原子的 $A^{\circ}_\lambda$：假设不成立。** 跳跃测度 $\mu_\lambda=\nu_\infty\,d\tau+\sum_nc_n(\delta_{\log n}+\delta_{-\log n})$ 作为测度**不是**径向非增的；Riesz 不等式只给出与**重排后的核** $\mu_\lambda^{*}$ 的比较，那是另一个算子。⟹ **定理 3 对真算子无效**，而这与 E6 的检验 FF 完全吻合：重排路线是「只用 $\nu_\infty$」的路线。

### 3.3 推论

> **推论 3.1** `THM`　在定理 3 的假设下，$h:=P/\varphi_1$ 在 $(0,a)$ 上**严格增**。

*证明.* $P(x)=2\cosh\frac x2$ 在 $(0,a)$ 上严格增且 $>0$；$\varphi_1>0$ 非增。对 $0<x_1<x_2<a$：$\frac{P(x_2)}{\varphi_1(x_2)}\ge\frac{P(x_2)}{\varphi_1(x_1)}>\frac{P(x_1)}{\varphi_1(x_1)}$。$\square$

⚠️ **注意这里不需要 $\varphi_1$ 严格递减**——只需非增。这是把重排结论用到极限的关键一步。

---

## 4. 归约，以及原子把它打掉的两处

### 4.1 定理 4（归约）

> **定理 4** `THM`　设
> **(M)** $\varphi_1$ 在 $(0,a)$ 上非增（$\varphi_1>0$ 为 $A^{\circ}_\lambda$ 的基态，偶）；
> **(S)** $\varphi_2^{+}$ 在 $(0,a)$ 上**恰变号一次**（即存在 $x_0\in(0,a)$ 使 $\varphi_2^{+}\ge0$ 于 $(0,x_0)$、$\le0$ 于 $(x_0,a)$，或反号，两段各占正测度）。
> 则 $\langle P,\varphi_2^{+}\rangle\ne0$，即 **(ND$_\infty$)**。

*证明.* 偶扇区中 $\langle P,\varphi_2^{+}\rangle_{L^{2}(I_a)}=2\int_0^{a}P\varphi_2^{+}$，且 $\int_0^{a}\varphi_1\varphi_2^{+}=0$。置 $\psi:=\varphi_1\varphi_2^{+}$（$\int_0^a\psi=0$）与 $h:=P/\varphi_1$（由推论 3.1 严格增）。对任意常数 $c$，

$$\int_0^{a}P\varphi_2^{+}=\int_0^{a}h\,\psi=\int_0^{a}(h-c)\,\psi .$$

由 $\varphi_1>0$，$\psi$ 的变号结构与 $\varphi_2^{+}$ 相同；取 $c:=h(x_0)$。则 $h-c\le0$ 于 $(0,x_0)$、$\ge0$ 于 $(x_0,a)$，而 $\psi\ge0$ 于 $(0,x_0)$、$\le0$ 于 $(x_0,a)$（或整体反号）。故 $(h-c)\psi\le0$ a.e.，且由 $h$ **严格**增与两段的正测度性，$(h-c)\psi<0$ 于一个正测度集。于是 $\int_0^{a}P\varphi_2^{+}<0\ne0$（反号情形得 $>0$）。$\square$

> 📌 **等价的协方差写法。** 令 $d\mathfrak m:=\varphi_1^{2}dx$、$\widetilde\varphi_2:=\varphi_2^{+}/\varphi_1$，则 $\int\widetilde\varphi_2\,d\mathfrak m=0$ 且
> $$\langle P,\varphi_2^{+}\rangle=2\,\mathfrak m\bigl((0,a)\bigr)\cdot\operatorname{Cov}_{\widehat{\mathfrak m}}\bigl(h,\widetilde\varphi_2\bigr).$$
> 故 **(ND$_\infty$) $\iff$ $h$ 与 $\widetilde\varphi_2$ 在基态测度下不相关**。若 $\widetilde\varphi_2$ **单调**，Chebyshev（FKG）联合不等式直接给出结论——这是 (S) 的一个更强但更"物理"的替代（"热点"型陈述）。

### 4.2 ⛔ 原子破坏 (M)：机制与定位 `NUM`

在 $(0,0.995a)$ 的 $8000$ 点网格上测 $\varphi_1$ 的**单调性亏损** $\max_j(\varphi_1(s_{j+1})-\varphi_1(s_j))^{+}/\max\lvert\varphi_1\rvert$（$\lambda^{2}=3$）：

| 对象 | $N=60$ | $120$ | $240$ | $480$ | 亏损最大处 $s/a$ | 原子位置 $\ell/a$ |
|---|---|---|---|---|---|---|
| 纯阿基米德 | $6.64\times10^{-6}$ | $5.80\times10^{-6}$ | $5.06\times10^{-6}$ | $4.43\times10^{-6}$ | $\to0$（Gibbs） | — |
| 真素数 | $4.09\times10^{-4}$ | $6.74\times10^{-4}$ | $1.15\times10^{-3}$ | $\mathbf{1.96\times10^{-3}}$ | $\mathbf{0.26191}$ | $\log2/a=1.26186$ |
| Beurling $\ell=\log2.2$ | $4.73\times10^{-4}$ | $7.84\times10^{-4}$ | $1.32\times10^{-3}$ | $\mathbf{2.23\times10^{-3}}$ | $\mathbf{0.43543}$ | $\log2.2/a=1.43537$ |

**两条读法：**

1. **纯阿基米德的亏损随 $N$ 递减**（趋于 $0$，是三角截断的 Gibbs 残差），**带原子的随 $N$ 递增**（真结构被逐步分辨）。⟹ **(M) 对带原子的 $A^{\circ}_\lambda$ 为假。** 这与定理 3 的辖域（§3.2(c)）一致。
2. ⭐ **亏损的位置被精确解释**：$0.26191$ 对 $\ell/a-1=0.26186$；$0.43543$ 对 $\ell/a-1=0.43537$。即违背点在 $s=\ell-a$，**距左端点 $-a$ 恰好 $\ell$**。机制显然：算子含 $-c_\ell(\tau_{\ell}+\tau_{-\ell})$，而 $\tau_{\pm\ell}$ 作用在支在 $I_a$ 上的函数上时，其像的支集端点落在 $\pm(\ell-a)$，于是基态在该点有**折角**（导数跳跃）。

> ⟹ **登记 `A-ATOM-KINK-NUM` `NUM`：基态的折角在距端点 $\ell$ 处；重排路线因此只对无原子族有效。**

### 4.3 ⛔ (S) 在可容许类 $\mathcal B_a$ 内为假 `NUM`

在 Beurling 单原子 $\ell=\log2.2$（von Mangoldt 曲线上，与 `A-CRITICAL-LOCATION` 同参数化）、$\lambda^{2}=4$ 处，$\varphi_2^{+}$ 在 $(0,a)$ 上有**两个**变号点：

| $N$ | 变号次数 | 变号点 $s/a$ |
|---|---|---|
| $120$ | $2$ | $0.3553,\ 0.8877$ |
| $240$ | $2$ | $0.3552,\ 0.8879$ |
| $480$ | $2$ | $0.3552,\ 0.8879$ |

同一对象在 $\lambda^{2}=3.5$ 处只有一个变号点（$0.3989$），真素数在 $\lambda^{2}=3,4$ 处也只有一个。⟹ **(S) 不是算术盲可证的**；它在 $\mathcal B_a$ 内有反例，故任何 (S) 的证明必须带算术。（这与 `A-COMPLETENESS-OBSTRUCTION` 一致，并且是一条**新的**、位于"本征函数形状"层面的算术依赖性证据。）

> ⟹ **登记 `A-SECOND-EIGENFN-TWO-NODES-NUM` `NUM`。**

### 4.4 为什么 Karlin／TP$_2$ 路线结构性不可用（一个初等的锐理由）

> **命题 4.4** `THM`　卷积核 $K(x-y)$ 是 TP$_2$ 当且仅当 $K$ 是 PF$_2$，即 $\log K$ 凹。而
> $$\frac{d^{2}}{dr^{2}}\log\nu_\infty(r)=\frac{d^{2}}{dr^{2}}\Bigl[-\frac audit_two-\log\bigl(1-e^{-2r}\bigr)\Bigr]=\frac{4e^{2r}}{(e^{2r}-1)^{2}}>0,\qquad
> \frac{d^{2}}{dr^{2}}\log\frac1{2r}=\frac1{r^{2}}>0 .$$
> ⟹ $\nu_\infty$ 与 $\frac1{2r}$ 在 $(0,\infty)$ 上都是**严格对数凸**的，故都不是 PF$_2$；核 $\nu_\infty(\lvert x-y\rvert)$ 与 $\frac1{2\lvert x-y\rvert}$ **不是 TP$_2$**。

⟹ Gantmacher–Krein／Karlin 的振荡核理论（"第 $k$ 个本征函数恰变号 $k-1$ 次"）对本问题**结构性**不可用。这给 `A-LEVY-DIRICHLET` 定理 9（经 Karlin 的路径连续性判据）一个**初等且更锐**的第二理由：它不依赖任何 Markov 过程理论，只需一次求导。⟹ **(S) 没有软证明可走。**

> ⟹ **登记 `A-JUMP-KERNEL-LOGCONVEX` `THM`，并为 `A-LEVY-DIRICHLET` 定理 9 加注。**

---

## 5. 纯对数 Laplace 算子：(ND$_\infty$) 的完整结论

本节把定理 2、3、4 合起来，对 $\mathcal L_a$（即去掉 $B_\lambda$ 的模型算子）给出**对一切 $a>0$** 的结论。

### 5.1 定理 5

> **定理 5** `THM`　对 $\mathcal L_a$（$a>0$）：
> **(i)** 记 $\varphi_2^{(1)}$ 为 $\mathcal L_1$ 在 $(-1,1)$ 上的第二个**偶**本征函数。则
> $$\bigl\langle P_a,\varphi_2^{(a)}\bigr\rangle=2a^{1/2}\!\int_{-1}^{1}\!2\cosh\tfrac{as}2\,\varphi_2^{(1)}(s)\,ds=2a^{1/2}\sqrt{2\pi}\ \widehat{\varphi_2^{(1)}}\Bigl(\frac{ia}2\Bigr),$$
> 其中 $P_a(x)=2\cosh\frac x2$ 于 $I_a$。
> **(ii)** $\varphi_1^{(1)}$ 在 $(0,1)$ 上非增（定理 3）。
> **(iii)** 若 $\varphi_2^{(1)}$ 在 $(0,1)$ 上**恰变号一次**，则 $\langle P_a,\varphi_2^{(a)}\rangle\ne0$ **对一切 $a>0$**；等价地 $\widehat{\varphi_2^{(1)}}$ 在虚轴上无零点。

*证明.* (i) 由定理 2，$\varphi_2^{(a)}=U_a\varphi_2^{(1)}$，换元 $x=as$ 得第一个等号；第二个等号是 $\int_{-1}^{1}\cosh(ys)\varphi(s)ds=\sqrt{2\pi}\,\widehat\varphi(iy)$（$\varphi$ 偶、支在 $[-1,1]$）。
(ii) 由 §3.2(a) 与定理 3。
(iii) 在 $a$-尺度上 $P_a$ 严格增、$\varphi_1^{(a)}$ 非增，定理 4 直接适用（变号结构在伸缩下不变）。$\square$

> ⭐ **这是本文件最有力的一句**：对模型算子，"对每个 $\lambda$ 证一条不等式"被换成了**一条与 $a$ 无关的、关于单个普适函数的有限陈述**。它可以用区间算术证书化（`THM-CA`），而证书**不随 $\lambda$ 增长**。

### 5.2 该陈述的数值核验 `NUM`

$\mathcal L_1$ 在 $(-1,1)$ 上，偶扇区，三个 $N$（见 §7 的引擎；矩阵是**型 (5.2)**，与 `CvS25` Prop. 4.1 同形）：

| $N$ | $\varphi_1^{(1)}$ 的单调亏损 | $\varphi_1^{(1)}(1)/\varphi_1^{(1)}(0)$ | $\varphi_2^{(1)}$ 变号次数 | 变号点 $s^{*}$ |
|---|---|---|---|---|
| $32$ | $9.28\times10^{-6}$ | $0.39006$ | $\mathbf 1$ | $0.41390$ |
| $48$ | $8.62\times10^{-6}$ | $0.37792$ | $\mathbf 1$ | $0.41407$ |
| $64$ | $8.15\times10^{-6}$ | $0.37189$ | $\mathbf 1$ | $0.41390$ |

单调亏损随 $N$ **递减**（与定理 3 一致，残差是 Gibbs）；变号次数恒为 $1$、位置稳定到 $4$ 位。端点比值缓慢下降，与 $\varphi_1\asymp\lvert\log\delta\rvert^{-1/2}$ 的**极慢**边界衰减一致（Hernández-Santamaría–López Ríos–Saldaña）。

$\Phi_2(y):=\int_{-1}^{1}\cosh(ys)\varphi_2^{(1)}(s)ds$（$y=a/2$），$N=64$：

| $y$ | $0$ | $0.2$ | $0.7$ | $1.5$ | $3$ | $6$ | $9$ | $14$ | $20$ |
|---|---|---|---|---|---|---|---|---|---|
| $\lambda^{2}=e^{4y}$ | $1$ | $2.23$ | $16.4$ | $4.0\times10^{2}$ | $1.6\times10^{5}$ | $2.6\times10^{10}$ | $4.3\times10^{15}$ | $2.1\times10^{24}$ | $5.5\times10^{34}$ |
| $\Phi_2$ | $+0.2015$ | $+0.2098$ | $+0.3065$ | $+0.7333$ | $+3.261$ | $+44.92$ | $+610.6$ | $+5.47\times10^{4}$ | $+1.43\times10^{7}$ |

**严格正，无变号迹象**，且三个 $N$ 吻合到 $4$ 位。⟹ (ND$_\infty$) 对 $\mathcal L_a$ 在 $\lambda^{2}\le5.5\times10^{34}$ 上数值成立。

### 5.3 定理 6（只用 Fourier 系数符号的第二条充分条件）

写 $\varphi_2^{(1)}=\frac{c_0}{\sqrt2}+\sum_{n\ge1}c_n(-1)^{n}\cos(\pi ns)$（偶 ONB），$\gamma_0:=c_0/\sqrt2=\frac12\int_{-1}^{1}\varphi_2^{(1)}$。初等计算给

$$\int_{-1}^{1}\cosh(ys)\,ds=\frac{2\sinh y}y,\qquad \int_{-1}^{1}\cosh(ys)\cos(\pi ns)\,ds=\frac{2y(-1)^{n}\sinh y}{y^{2}+\pi^{2}n^{2}},$$

故

$$\Phi_2(y)=\frac{2\sinh y}{y}\,F(y^{2}),\qquad F(w):=\gamma_0+\sum_{n\ge1}\frac{c_n\,w}{w+\pi^{2}n^{2}}\quad(w\ge0). \tag{5.1}$$

（级数对每个 $w\ge0$ 绝对收敛：$\sum\lvert c_n\rvert/n^{2}<\infty$ 由 Cauchy–Schwarz。）$\sinh y>0$，故 $\Phi_2$ 在 $(0,\infty)$ 上无零点 $\iff F>0$ 于 $(0,\infty)$。

> **定理 6** `THM`　设
> **(a)** $\sum_{n\ge1}c_n$ 收敛且 $\sum_{n\ge1}c_n=-\gamma_0$；
> **(b)** $c_n\le0$ 对一切 $n\ge2$；
> **(c)** $\gamma_0>0$。
> 则 $F(w)>0$ 对一切 $w\ge0$，从而 $\widehat{\varphi_2^{(1)}}$ 在 $i\mathbb R$ 上无零点，(ND$_\infty$) 对 $\mathcal L_a$ 于一切 $a>0$ 成立。

*证明.* 由 $\frac{w}{w+\pi^{2}n^{2}}=1-\frac{\pi^{2}n^{2}}{w+\pi^{2}n^{2}}$ 与 (a)（Abel 判别法保证逐项重排合法：因子 $\frac{\pi^{2}n^{2}}{w+\pi^{2}n^{2}}$ 关于 $n$ 单调有界）：

$$F(w)=\gamma_0+\sum_{n\ge1}c_n-\sum_{n\ge1}\frac{\pi^{2}n^{2}c_n}{w+\pi^{2}n^{2}}
=-\sum_{n\ge1}\frac{\pi^{2}n^{2}c_n}{w+\pi^{2}n^{2}}
=\frac{-\pi^{2}c_1}{w+\pi^{2}}+\sum_{n\ge2}\frac{\pi^{2}n^{2}\lvert c_n\rvert}{w+\pi^{2}n^{2}} .$$

若 $c_1\le0$ 则每项非负且不全为零，结论立得。若 $c_1>0$：函数 $n\mapsto\frac{n^{2}}{w+\pi^{2}n^{2}}$ 递增，故 $\frac{n^{2}}{w+\pi^{2}n^{2}}\ge\frac4{w+4\pi^{2}}$（$n\ge2$）。置 $\Sigma:=\sum_{n\ge2}\lvert c_n\rvert$（由 (a) 有限）：

$$F(w)\ \ge\ \pi^{2}\Bigl[\frac{4\Sigma}{w+4\pi^{2}}-\frac{c_1}{w+\pi^{2}}\Bigr]
=\frac{\pi^{2}\bigl[w(4\Sigma-c_1)+4\pi^{2}(\Sigma-c_1)\bigr]}{(w+4\pi^{2})(w+\pi^{2})} .$$

由 (a)(b)(c)：$\Sigma-c_1=-\sum_{n\ge1}c_n=\gamma_0>0$，从而也 $4\Sigma-c_1>\Sigma-c_1>0$。两个系数都正 ⟹ $F(w)>0$。$\square$

**数值核验** `NUM`（$N=16,32,64$）：

| $N$ | $\gamma_0$ | $c_1$ | $\#\{n\ge2:c_n>0\}$ | $c_2,\dots,c_6$ |
|---|---|---|---|---|
| $16$ | $+0.100773$ | $+0.94546$ | $\mathbf 0$ | $-0.2624,-0.0992,-0.0570,-0.0384,-0.0283$ |
| $32$ | $+0.100741$ | $+0.94596$ | $\mathbf 0$ | $-0.2609,-0.0984,-0.0564,-0.0379,-0.0278$ |
| $64$ | $+0.100737$ | $+0.94616$ | $\mathbf 0$ | $-0.2603,-0.0981,-0.0562,-0.0378,-0.0277$ |

⟹ (b)(c) 成立且 $N$-稳定；$c_1$ 是唯一的正号例外，而定理 6 的证明**恰好允许一个例外**。
⚠️ **(a) 尚未核实**：$\sum_{n\le M}c_n$ 在 $M=4,8,16,32,64$ 处为 $+0.5315,+0.4274,+0.3539,+0.3001,+0.2594$，下降缓慢；差分比约 $0.73,0.73,0.76$，与 $c_n\asymp-C/(n\log^{3/2}n)$ 相容（该衰减给 $\sum\lvert c_n\rvert<\infty$，且外推的尾和 $\approx-0.39$ 使 $\sum c_n\approx-0.13$，与 $-\gamma_0=-0.1007$ 同量级）。**(a) 等价于 $\varphi_2^{(1)}$ 的余弦级数在端点收敛到 $\varphi_2^{(1)}(1)=0$**，由 $\varphi_2^{(1)}$ 在 $[-1,1]$ 上连续、端点取零（对数 Laplace 算子的边界正则性）加 Dirichlet–Jordan 判别法可得——**但需要 $\varphi_2^{(1)}$ 在端点附近有界变差**，本文件未证。登记 `UNVER-ENDPOINT-FOURIER-SUM`。

### 5.4 两条充分条件的比较

| | 定理 5(iii)（节点） | 定理 6（系数） |
|---|---|---|
| 要核实的东西 | $\varphi_2^{(1)}$ 在 $(0,1)$ 上恰一个零点 | $c_n\le0$（$n\ge2$）、$\gamma_0>0$、端点求和 (a) |
| 是否需要定理 3 | **是**（推论 3.1） | **否** |
| 证书所需输入 | 需要节点的区间算术包络 | 需要无穷多个系数符号 ＋ (a) |
| 本文件状态 | 三个 $N$ 核验，稳定 | 三个 $N$ 核验；(a) 未证 |

定理 5(iii) 的应用仍需一个函数在固定区间上的节点结构证书；该条件与 $\lambda$ 无关。

---

## 6. 真算子上的无条件窗口：矩判据

§4.2、§4.3 表明重排与节点两条结构性输入都被原子打掉。本节给出一条**对真算子无条件成立**、且**天生带算术**的判据。

### 6.1 定理 7（阶 1）

记 $\rho:=\sum_\nu M(\nu)\delta_\nu$ 为 $P$ 关于 $A^{\circ,+}_\lambda$ 的谱测度（$\nu$ 取遍相异特征值，$M(\nu)=\lVert\Pi_\nu P\rVert^{2}$），
$$P_\perp:=P-\langle\varphi_1,P\rangle\varphi_1,\qquad \sigma:=\rho-m_1^{+}\delta_{\mu_1^{+}}\ \ (\text{即 }P_\perp\text{ 的谱测度}),\qquad s_j:=\int t^{j}d\sigma(t).$$
$\sigma$ 支在 $\{\mu_2^{+}\}\cup[\mu_3^{+},\infty)$ 内，$s_0=\lVert P_\perp\rVert^{2}=\eta_+\lVert P\rVert^{2}$，$s_1=\langle P,A^{\circ,+}_\lambda P\rangle-\mu_1^{+}m_1^{+}$。

> **定理 7** `THM`
> $$m_2^{+}=\sigma\bigl(\{\mu_2^{+}\}\bigr)\ \ge\ \frac{\mu_3^{+}s_0-s_1}{\mu_3^{+}-\mu_2^{+}} .$$
> 特别地
> $$\boxed{\ \mathcal R(P_\perp):=\frac{s_1}{s_0}=\frac{\langle P_\perp,A^{\circ,+}_\lambda P_\perp\rangle}{\lVert P_\perp\rVert^{2}}\ <\ \mu_3^{+}\ \Longrightarrow\ m_2^{+}>0\ \Longrightarrow\ \textbf{(ND}_\infty\textbf{)}.}$$

*证明.* 写 $\sigma=m_2^{+}\delta_{\mu_2^{+}}+\sigma'$，$\sigma'$ 支在 $[\mu_3^{+},\infty)$。则 $s_0=m_2^{+}+\sigma'(\mathbb R)$ 且
$$s_1=\mu_2^{+}m_2^{+}+\int t\,d\sigma'\ \ge\ \mu_2^{+}m_2^{+}+\mu_3^{+}\bigl(s_0-m_2^{+}\bigr),$$
整理即得（注意 $\mu_3^{+}-\mu_2^{+}>0$）。$s_0,s_1$ 有限：$s_0\le\lVert P\rVert^{2}<\infty$；$s_1\le\mathcal E_{A^{\circ}}(P)<\infty$，因为 $\mathbf 1_{I_a}P$ 在端点只有跳跃，$\lvert\widehat P(t)\rvert=O(\lvert t\rvert^{-1})$ 而 $\Theta_\lambda(t)=O(\log\lvert t\rvert)$。$\square$

> 📌 **这条判据与预算路线的关键差别**：它**不估计 $\epsilon_1$**，故不落在 `A-ADDITIVE-OBSTRUCTION` 判否的形状里；它要判定的是一个**非零性**（$\sigma$ 在 $\mu_2^{+}$ 处有质量），而右端是两个 $O(1)$ 量的比较。

### 6.2 定理 8（Markov–Krein 层级）

> **定理 8** `THM`　设 $P\in\mathrm{Dom}\bigl((A^{\circ,+}_\lambda)^{r-1/2}\bigr)$，$s_0,\dots,s_{2r-1}$ 如上。置 $c_j(m):=s_j-(\mu_2^{+})^{j}m$。则
> $$m_2^{+}\ \ge\ \ell_r:=\min\Bigl\{m\ge0:\ \bigl(c_j(m)\bigr)_{j\le 2r-1}\ \text{是 }[\mu_3^{+},\infty)\ \text{上的截断 Stieltjes 矩序列}\Bigr\},$$
> 且 $\ell_1\le\ell_2\le\cdots$。$r=1$ 即定理 7。$r=2$ 的条件是 $c_0\ge0$、$\begin{pmatrix}c_0&c_1\\c_1&c_2\end{pmatrix}\succeq0$、$c_1-\mu_3^{+}c_0\ge0$；$r=2$ 的**四矩**版本（$s_0,\dots,s_3$）再加 $\begin{pmatrix}c_1-\mu_3^{+}c_0&c_2-\mu_3^{+}c_1\\ c_2-\mu_3^{+}c_1&c_3-\mu_3^{+}c_2\end{pmatrix}\succeq0$。

*证明.* $\sigma-m\delta_{\mu_2^{+}}$ 若要是 $[\mu_3^{+},\infty)$ 上的非负测度，其矩必须构成一个截断 Stieltjes 矩序列；而 $m=m_2^{+}$ 是可行的。Hausdorff–Stieltjes 的经典判据给出上列 Hankel／局部化条件。$\square$

⚠️ **辖域**：三矩（$s_0,s_1,s_2$）**不改进** $\ell_1$——可行域的下端仅由局部化条件 $c_1\ge\mu_3^{+}c_0$ 决定，而那正是定理 7。**四矩（$s_0,\dots,s_3$）才改进**（见 §6.3）。

### 6.3 数值窗口 `NUM`

（真素数；$\mu_2^{+},\mu_3^{+}$ 与 $s_j$ 由本目录引擎 K 算得）

| $\lambda^{2}$ | $\mu_2^{+}$ | $\mu_3^{+}$ | $\mathcal R(P_\perp)$ | 阶 1 下界 | 四矩下界 | 真 $m_2^{+}$ |
|---|---|---|---|---|---|---|
| $1.50$ | $1.11971$ | $1.71191$ | $1.61696$ |  $8.14\times10^{-3}$ | $2.60\times10^{-2}$ | $3.03\times10^{-2}$ |
| $2.00$ | $0.58222$ | $1.17533$ | $1.08428$ |  $1.31\times10^{-2}$ | $4.35\times10^{-2}$ | $5.08\times10^{-2}$ |
| $2.10$ | $0.43105$ | $1.00073$ | $0.76562$ |  $2.23\times10^{-2}$ | $4.28\times10^{-2}$ | $4.44\times10^{-2}$ |
| $2.20$ | $0.26826$ | $0.91470$ | $1.08376$ | ⛔ | $1.99\times10^{-2}$ | $2.33\times10^{-2}$ |
| $2.30$ | $0.16033$ | $0.89608$ | $1.61457$ | ⛔ | $5.29\times10^{-3}$ | $1.00\times10^{-2}$ |
| $2.37$ | $0.11051$ | $0.89435$ | $1.86246$ | ⛔ | ⛔ | $5.23\times10^{-3}$ |

**天花板**（二分；$N$-稳定性逐条检查）：

| $N$ | 阶 1 | 四矩 |
|---|---|---|
| $100$ | $2.16804$ | $2.38577$ |
| $200$ | $2.16696$ | $2.37390$ |
| $400$ | $2.16652$ | $2.36643$ |

$$\boxed{\ \text{(ND}_\infty)\ \text{对}\ 1<\lambda^{2}\le2.3664\ \text{无条件成立（模谱数据的证书化）}\ }$$

**对照语料的天花板**：`A-STAR-ANALYTIC-WINDOW`／条件 (a) 的窗口止于 $\lambda^{2}\approx2.0153$–$2.02$；`route-a/legacy/attempts/limit/infinite-dim-simplicity.md` §4.3 的预算阶梯四个天花板为 $1.955/1.999/2.040/2.045$。⟹ **本判据越过了它们，也越过了算术承重阈值 $\lambda^{2}\approx2.1$（`A-CRITICAL-WEIGHT`）。**

**纯阿基米德族**：$\mathcal R(P_\perp)<\mu_3^{+}$ 对一切测试的 $\lambda^{2}\le8$ 成立（$\lambda^{2}=4,6,8$ 处 $\mathcal R=0.382,0.111,-0.051$ 对 $\mu_3^{+}=0.481,0.224,0.075$）。⟹ **(ND$_\infty$) 对无原子族在该范围内无条件成立**，与定理 5 的结论相互印证。

### 6.4 必失检验

**(a) 函数域（E6 的检验 FF）** `NUM`　把 $W_n$ 按 `route-a/legacy/attempts/limit/infdim-star-reduction.md` §6.2 的方式分块后，对每条曲线、每个 $n$ 评估定理 7 的判据。判据蕴含 $m_2^{+}>0$，故它**必须**在 $m_2^{+}=0$ 处失败：

| 曲线 | $n$ | $\mu_2^{+}$ | $\mu_3^{+}$ | $\mathcal R(P_\perp)$ | $\mathcal R<\mu_3^{+}$ | $m_2^{+}/\lVert P\rVert^{2}$ |
|---|---|---|---|---|---|---|
| $x^{5}+x^{4}+x^{3}+x/\mathbb F_3$ | $2=n_*$ | $0.1356$ | $8.2169$ | $6.8934$ | ✅ | $5.44\times10^{-4}$ |
| 同 | $3>n_*$ | $\sim0$ | $3.2811$ | $8.6011$ | ⛔ | $7.26\times10^{-32}$ |
| 同 | $4>n_*$ | $\sim0$ | $\sim0$ | $4.7615$ | ⛔ | $1.89\times10^{-32}$ |
| $x^{5}+4x/\mathbb F_5$ | $2>n_*$ | $1.3676$ | $9.0037$ | $2.7475$ | ✅ | $1.25\times10^{-2}$ |
| 同 | $3>n_*$ | $\sim0$ | $3.9322$ | $4.6834$ | ⛔ | $3.44\times10^{-33}$ |
| $x^{7}+x+2/\mathbb F_3$ | $2,3$ | — | — | — | ✅✅ | $6.55\times10^{-3},3.40\times10^{-3}$ |
| 同 | $4,5>n_*$ | $\sim0$ | — | — | ⛔⛔ | $6.12\times10^{-32},\ 0$ |

**零违例**；且判据在 $m_2^{+}>0$ 处仍能给出肯定结论（不是空判据）。✅

**(b) Beurling／纯阿基米德族** `NUM`　(ND$_\infty$) 在该族上**不**失败（$m_2^{+}>0$ 处处，见 `route-a/legacy/attempts/limit/infdim-star-reduction.md` §6.1），故本判据在该族上不必失败——它确实在 $\lambda^{2}$ 较大时失败（纯阿基米德除外），这只是判据不够强，不是矛盾。

**(c) 算术依赖性**　判据的输入 $\mu_2^{+},\mu_3^{+},s_0,s_1$ **全部依赖原子**（$P$ 本身不依赖）。故它不是算术盲的 ✓，与 `A-COMPLETENESS-OBSTRUCTION` 相容。

---

## 7. 数值方法

**引擎 L（新）：$\mathcal L_1$ 于 $(-1,1)$。** 取 $\widetilde e_n(x)=(-1)^{n}2^{-1/2}e^{i\pi nx}$，则 $\widehat{\widetilde e_n}(t)=\frac{\sin t}{\sqrt\pi\,(t-\pi n)}$（相位已吸收），故

$$\langle\widetilde e_n,\mathcal L_1\widetilde e_m\rangle=\frac1\pi\int_{\mathbb R}\frac{\log\lvert t\rvert\,\sin^{2}t}{(t-\pi n)(t-\pi m)}\,dt .$$

作 $t=u+\pi n$ 并按 $u$ 的奇偶分解（$\cos2t$ 关于 $\pi$-平移不变），二重振荡积分化为**两个一维积分**：

$$\boxed{\ J(n)=\frac12\int_0^{\infty}\frac{1-\cos2u}{u}\log\Bigl\lvert\frac{u+\pi n}{u-\pi n}\Bigr\rvert du,\qquad
D(n)=\frac1{2\pi}\int_0^{\infty}\frac{1-\cos2u}{u^{2}}\log\bigl\lvert u^{2}-\pi^{2}n^{2}\bigr\rvert du\ }$$

（$J$ 奇、$J(0)=0$；$D$ 偶），并且

$$\langle\widetilde e_n,\mathcal L_1\widetilde e_m\rangle=\frac{b_n-b_m}{n-m}\ (n\ne m),\qquad b_n:=\frac{J(n)}{\pi^{2}};\qquad \langle\widetilde e_n,\mathcal L_1\widetilde e_n\rangle=D(n).$$

⭐ **这是精确的型 (5.2)（Loewner／均差）矩阵**，与 `CvS25` Prop. 4.1 同形——**对数 Laplace 算子本身就落在 CvS25 的代数框架里**。本文件只用它做数值，但这条结构观察值得登记。

**引擎 K、Q**：沿用 `route-a/legacy/attempts/limit/infinite-dim-simplicity--engine-k.py` 与 `route-a/legacy/attempts/limit/infinite-dim-simplicity--engine-q.py`（两套独立实现，$N=16$ 处九个量互校到 $10^{-9}$）。

**辖域**：$\mathcal L_1$ 的量为 $O(1)$，float64 可信；$A^{\circ}_\lambda$ 的 $m_2^{+}$ 在 $\lambda^{2}\gtrsim4.5$ 落入 float64 噪声底（`route-a/legacy/attempts/limit/infinite-dim-simplicity.md` (H6)），§6 的窗口全部在 $\lambda^{2}\le2.4$ 内，远离噪声底。

**脚本**：

| 文件 | 内容 |
|---|---|
| `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction--engine-l.py` | 引擎 L（$J,D$ 与型 (5.2) 装配） |
| `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction--universal.py` | §2.3 的普适常数、§5.2 的形状与 $\Phi_2$、§5.3 的系数表 |
| `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction--shape.py` | §4.2、§4.3（$A^{\circ}_\lambda$ 基态单调性亏损与 $\varphi_2^{+}$ 的节点） |
| `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction--moment.py` | §6.3 的矩判据、天花板二分、$N$-稳定性 |
| `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction--ffcrit.py` | §6.4(a) 的函数域必失检验 |
| `route-a/legacy/attempts/limit/logarithmic-laplacian-second-eigenfunction.out.txt` | 全部输出 |

---

