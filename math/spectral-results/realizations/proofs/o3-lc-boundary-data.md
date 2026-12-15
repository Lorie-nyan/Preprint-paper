# O3（续）：η=0 有限谱线链的极限圆边界数据——Levinson 型渐近、边界辛型与自伴延拓

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 7＋可选 1，均已处置，见 §11）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 2＋信息 3，均已文字处置，见 §11）。

本地子命题 O3-LC-BOUNDARY-DATA。正式基线 audit_twenty_seven。本文件处理 O3 的候选方向 (c)（自伴延拓的边界数据），对应主计划 O3 行的「边界型、延拓数据」与 UNVER-C-PROLATE-REALIZATION 子问题 (i) 中的延拓部分。范围：O3 首个子命题（[route-c-o3-unified-chain-averaging.md](o3-unified-chain-averaging.md)，下称 O3U）定理 B′(i) 的极限圆区域中无结构余项为零（$\eta=0$）的有限谱线类；以及 $\mathcal P=\varnothing$ 时一切 $\sigma>0$ 的延拓选择。不处理候选 (b′)（无穷谱线）与 (d)（临界情形 $C_\pi^2=2\pi\lambda^2$），不处理原截断 $E_NWE_N$（O4），不执行 Z1。复用正式 THM：C-ARCH-JACOBI；经典清单条目 CLASSIC-JacobiDeficiency、CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity；CM22-T1.6、CM22-L1.1、CM22-L1.3、S-HERMITE-DEFICIENCY 与 CLASSIC-HermiteOscillator 只经 O1 进入（后者在引理 7.1(f) 中经 O1 的 $\{h_n\}$ 规范正交基与 $c_n>0$ 用到）。复用本地已审成果 O1、O2、O3U（逐处标出），不重证；T1–T11、V1–V3、J1–J3 不涉及。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

记号约定：「O3U (k)」「O3U 定理 A″」等指 O3U 文件的式与命题；「O2 (k)」「O1 (k)」同理（O2 即 [route-c-o2-modulated-chain-averaging.md](o2-modulated-chain-averaging.md)，O1 即 [route-c-o1-archimedean-sequence-dictionary.md](o1-archimedean-sequence-dictionary.md)）；本文件自己的式号不加前缀。

## 0. 结论一览（准确量词）

**全文设定 (L).** $\sigma>0$，$\lambda>0$，$\rho^2=8\pi\lambda^2$，$c=2\pi\lambda^2-\frac14$，$\kappa=16\pi\lambda^2$（O3U (2)）；正数列 $(a_m)$ 满足 O3U 的 (H1′)–(H4′)，其中 $e^{\rm sm}\equiv0$（即 $\eta=0$），并且 $C_\pi^2<2\pi\lambda^2$（$C_\pi$ 见 O3U (16)）；$k_\infty:=1-C_\pi^2/(2\pi\lambda^2)\in(0,1]$。称之为 **$\eta=0$ 的有限谱线类**。它包含阿基米德 σ 链 $a=\alpha(\sigma)$（一切 $\sigma>0$；$L=0$、$C_\pi=0$）、O3U 推论 7.3 的多谱线代理链、$C^2<2\pi\lambda^2$ 的交错调制链（O3U 推论 7.2(b)）。对链 $r\in\{0,1\}$，$A_j=a_{m_j}a_{m_j+1}>0$、$B_j$ 为 O2 (4) 的系数，$\mathfrak J=\mathfrak J^{(r)}$ 为 $\ell^2(\mathbb N_0)$ 上相应的 Jacobi 矩阵（O2 引理 3.1(iii) 的正规范），链方程即 O3U (3)：$A_{j-1}u_{j-1}+B_ju_j+A_ju_{j+1}=zu_j$（$j\ge1$）。$P(z)$、$Q(z)$ 是 O2 引理 7.1 证明中的两个解（$P$ 另满足第 $0$ 行，$P_0=1$；$Q_0=0$，$Q_1=1/A_0$）。记双线性 Wronski 量 $\mathfrak W_n(u,v):=A_n(u_nv_{n+1}-u_{n+1}v_n)$（不取共轭）。

1. **定理 C（Levinson 型渐近；本地新证）.** 在 (L) 下，每条链有可容许图卡（定义 3.1），由此得到与 $z$ 无关的实数列 $\Theta_j$（$\Theta_j\to+\infty$，$\Theta_{j+1}-\Theta_j\to0$），使对每个 $z\in\mathbb C$，链方程的每个解 $u$ 有唯一的 $(\mathcal A(u),\mathcal B(u))\in\mathbb C^2$ 满足
$$u_j=j^{-3/4}\bigl(\mathcal A(u)\cos\Theta_j+\mathcal B(u)\sin\Theta_j\bigr)+o(j^{-3/4});$$
$u\mapsto(\mathcal A,\mathcal B)$ 是 $z$ 处解空间到 $\mathbb C^2$ 的线性双射，实 $z$ 的实解给出实向量；对 $z_1$ 处的解 $u$ 与 $z_2$ 处的解 $v$（$z_1,z_2$ 任意），
$$\lim_{n\to\infty}\mathfrak W_n(u,v)=w_*\bigl(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v)\bigr),\qquad w_*:=2\sqrt{\kappa k_\infty}=8\lambda\sqrt\pi\,\sqrt{1-C_\pi^2/(2\pi\lambda^2)} .$$
O3U 定理 A″ 证明中的变换给出一张可容许图卡；阿基米德 σ 链上 $\Lambda_j:=\widetilde M_j(0)$ 本身就是显式图卡，且 $\Theta_j=\sqrt{\kappa j}+\Theta_\infty+O(j^{-1/2})$（引理 3.4）。推论 3.5（振幅律）：实解满足 $\limsup j^{3/4}|u_j|=|(\mathcal A,\mathcal B)(u)|$，其常数与 A-PR-ARCHIMEDEAN-WKB 推论 4.2（`THM-COND`，WKB 相位）的振幅常数形式一致；这里无条件，并对整个类成立。

2. **命题 D1（边界值与边界辛型）.** 以 $z=0$ 处 $(\mathcal A,\mathcal B)=(1,0)$、$(0,1)$ 的实解 $\psi^{\rm c}$、$\psi^{\rm s}$ 定义 $\mathcal A(u):=[u,\psi^{\rm s}]/w_*$、$\mathcal B(u):=-[u,\psi^{\rm c}]/w_*$（$u\in\mathrm{Dom}(\mathfrak J_{\max})$，$[u,v]:=\lim_n\mathfrak W_n(u,v)$）。它们在解上与定理 C 的系数一致；$[u,v]=w_*(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v))$；核恰为 $\mathrm{Dom}(\mathfrak J_0)$，满射；$\langle\mathfrak J_{\max}u,v\rangle-\langle u,\mathfrak J_{\max}v\rangle=w_*(\mathcal B(u)\overline{\mathcal A(v)}-\mathcal A(u)\overline{\mathcal B(v)})$。

3. **定理 D2（自伴延拓的参数化）.** $T_0$ 的自伴延拓与 $\mathsf U\in U(2)$ 一一对应：$\mathrm{Dom}(T_{\mathsf U})=\{u:\mathbf b(u)-i\mathbf a(u)=\mathsf U(\mathbf b(u)+i\mathbf a(u))\}$，$\mathbf a=(\mathcal A^{(0)},\mathcal A^{(1)})$，$\mathbf b=(\mathcal B^{(0)},\mathcal B^{(1)})$。与 $\Gamma$ 交换者恰为对角的 $\mathsf U=\mathrm{diag}(-e^{2i\theta_0},-e^{2i\theta_1})$，即 $T^{(0)}_{\theta_0}\oplus T^{(1)}_{\theta_1}$，$(\theta_0,\theta_1)\in(\mathbb R/\pi\mathbb Z)^2$，$\mathrm{Dom}(T^{(r)}_\theta)=\{\mathcal A\sin\theta=\mathcal B\cos\theta\}=\{u:\lim_n\mathfrak W_n(u,\psi_\theta)=0\}$。每个 $T^{(r)}_\theta$ 的预解是 Hilbert–Schmidt 算子，谱为 $\{\mu\in\mathbb R:(\mathcal A,\mathcal B)(P(\mu))\parallel(\cos\theta,\sin\theta)\}$，全为单重，本征向量为 $P(\mu)$；每个实 $\mu$ 恰为一个 $T^{(r)}_\theta$ 的本征值。注 5.2：参数化本身只用每条链亏指数 $(1,1)$，在实标架图卡下对一切极限圆链成立。

4. **命题 D3（渐近相位只确定到常数）与引理 D4（由一个向量选延拓）.** 任意两个渐近相位（定义 5.3）之差收敛到常数 $c$，系数相差旋转 $R_c$，参数随之平移 $\theta\mapsto\theta+c$。因此仅凭渐近数据不能挑出任何自伴延拓：对任一与 $\Gamma$ 交换的延拓与任一目标参数，存在渐近相位使其参数等于目标值。$T_0^{(r)}$ 不下有界；阿基米德链上亦不上有界；全文不使用 Friedrichs 延拓。引理 D4：若 $b\in\mathrm{Dom}(T_{\max})$ 的两条链分量都不在 $\mathrm{Dom}(T_0)$ 中且 $\langle\mathfrak J_{\max}b^{(r)},b^{(r)}\rangle\in\mathbb R$（$b^{(r)}$ 为链坐标中的分量，§1.1），则恰有一个与 $\Gamma$ 交换、定义域含 $b$ 的自伴延拓 $T_{[b]}$，其参数为 $(\mathcal A,\mathcal B)(b^{(r)})$ 的方向角。

5. **定理 E（$\mathcal P=\varnothing$、$\sigma=\frac12$：$W_{sa}$ 的位置）.** O1 的 $T_{sa}=V^*W_{sa}^+V$ 等于 $T^{(0)}_{\theta^{sa}_0}\oplus T^{(1)}_{\theta^{sa}_1}$，$\theta^{sa}_r$ 为 $(\mathcal A,\mathcal B)(\kappa^{(r)})$ 的方向角（$\kappa^{(r)}_j:=\kappa_{2j+r}$，$\kappa_m$ 见 O1 (8)）；$\mu$ 为 $T^{(r)}_{sa}$ 的本征值，当且仅当 $P^{(r)}(\mu)_n=\rho n^{-3/4}\cos(\Theta_n-\theta^{sa}_r)+o(n^{-3/4})$（$\rho\ne0$），当且仅当 $\lim_n\mathfrak W_n(P^{(r)}(\mu),\kappa^{(r)})=0$。这是 A-CHAIN-BOUNDARY-PHASE（`NUM`）「量子化条件即一个边界相位」的严格结构形式；参数的数值见猜想 6.2。

6. **命题 F（$\mathcal P=\varnothing$、一切 $\sigma>0$ 的明确选择；本地新证）.** Laguerre 字典 $V_\sigma$（$V_{1/2}$ 与 O1 的 $V$ 只差 $L^2(\mathbb R)_+\cong L^2(0,\infty)$ 的标准等距）把 $W$ 在 $c_{00}$ 上实现为「维数 $2\sigma$」的径向 prolate 微分式加常数；$b_\sigma:=V_\sigma^*\mathbf 1_{(0,\lambda]}\in\mathrm{Dom}(T_{\max})$；对 $\zeta_\lambda=\chi\log|\lambda^2-x^2|$ 有 $⟦V_\sigma^*\zeta_\lambda,b_\sigma|_{\ell^2_r}⟧=\lambda^{2\sigma}$（$r=0,1$），故两条链分量都不在 $\mathrm{Dom}(T_0)$ 中。于是 $T_{sa}(\sigma):=T_{[b_\sigma]}$ 是一个明确指定、与 $\Gamma$ 交换、预解为 Hilbert–Schmidt 算子的自伴延拓，$T_{sa}(\frac12)$ 即 O1 的 $T_{sa}$。对 $\sigma\ne\frac12$ 它是提出的选择：CM22-T1.6(iii) 型的刻画（与截断及其 Hankel 共轭交换的唯一性）未证。

7. **猜想 6.2（`NUM` 支持，不承重）.** 在阿基米德规范相位 $\Theta^{\rm can}_n=\sqrt{\kappa n}=4\lambda\sqrt{\pi n}$ 下，$T_{sa}(\sigma)$ 的两条链参数都等于 $(2\sigma+1)\pi/4\pmod\pi$；$\sigma=\frac12$ 时为 $\frac\pi2$（「纯正弦」，两条链都如此；与 A-CHAIN-BOUNDARY-PHASE（`NUM`，只测偶链）在 $4\lambda\sqrt{\pi M}$ 规范下的读数 $\Theta\equiv\frac\pi2$ 数值一致，但两种相位规范的等同本文件未证，按 A-PR-ARCHIMEDEAN 命题 3 的 Prüfer 约定 $\rho\cos\Psi=u_m$（该记录的 $\Psi_M$ 即此相位），对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$）；边界值的模为 $\pi^{-3/4}\lambda^{\sigma-1/2}/(2\sqrt2)$。§9 [Q][B]：$(\lambda,\sigma)$ 取八组：$\sigma=3.7$ 以外的七组与 $(2\sigma+1)\pi/4$ 的差 $\le4\times10^{-6}$（[B] 的六组 $\le3.0\times10^{-6}$，[Q] 的输出为 $1.570793$ 对 $\frac\pi2=1.570796$），$\sigma=3.7$ 为 $2.5\times10^{-5}$。

8. **断点（一般 $(\mathcal P,\sigma)$）.** 对实际链只得条件式：在 $(\mathrm S_{\mathcal P,\sigma})$ 的强形式（$e^{\rm sm}\equiv0$）下定理 C、D 适用；只有 $(\mathrm S_{\mathcal P,\sigma})$ 时本文件只给出标架图卡（推论 8.1）。本文件对 $\mathcal P\ne\varnothing$ 不给出明确选择；所缺输入可准确描述如下（这是描述，不是被证明的必要条件）：(M1) 一个在 $\mathrm{Dom}(T_{\max})$ 中、链分量为实向量乘常数且不在 $\mathrm{Dom}(T_0)$ 中的截断向量（$\sigma=\frac12$ 时的自然来源是 A-CHAIN-IS-CCM24-27 模图中的截断 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$，其相容性未证）；(M2) CM22-T1.6(iii) 型的刻画；(M3) 或者一个规范的正规形相位，外加为何沿用阿基米德参数值的理由；(M4) $\sigma\ne\frac12$ 时没有半局部几何实现（04-ROUTE-C 第 384 行：不预设辅助 $\sigma$ 变形具有 adelic 实现）。O3 保持 `partially_proved`。

**文献定位.** 「本地新证」指本文件给出的完整证明，不主张文献优先权（对外写「据我们所知」）。离散 Levinson 定理的等模对角情形、极限圆 Jacobi 算子的边界型与 Nevanlinna／边界三元组参数化、Laguerre 多项式与 Hankel 变换的公式都是标准内容；本文件为自含起见给出所用部分的证明，不依赖未经直读的文献。

## 1. 目标、对象与范围

### 1.1 对象

同 O3U §1.1：$W=-J_\sigma^2+\rho^2N+cI$ 作用在 $c_{00}$ 上，$T_0$ 为其闭包，$T_{\max}:=T_0^*=\{c\in\ell^2:Wc\in\ell^2\}$（O2 引理 3.1(i)，O3U 引理 3.1′(c)），$\Gamma=(-1)^N$，$\ell^2_r=\overline{\mathrm{span}}\{e_{2j+r}\}$。由 O2 引理 3.1(ii)(iii)，$T_0=T^0\oplus T^1$，$T^r$ 经 $U_r:e_{2j+r}\mapsto(-1)^jf_j$ 酉等价于 $\mathfrak J^{(r)}$ 在 $c_{00}$ 上的闭包 $\mathfrak J_0^{(r)}$；$\mathfrak J^{(r)}_{\max}:=(\mathfrak J^{(r)}_0)^*=\{u\in\ell^2(\mathbb N_0):\mathfrak Ju\in\ell^2\}$（同一论证）。下文链上的陈述都在正规范 $\ell^2(\mathbb N_0)$ 中写出，经 $U_0\oplus U_1$ 转回原空间；对 $u\in\ell^2$，$u^{(r)}:=U_r(u|_{\ell^2_r})$。主计划 O3 的要求：「一般有限素数集、$\sigma>0$ 的亏指数及自伴延拓选择——完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果。双向无界时不擅用 Friedrichs 延拓。」

### 1.2 已覆盖与准确承载

- O3U（本地 reviewed）：定理 A″ 证明的第 1–4 步、引理 3.1′、3.2、6.1′、6.2′、6.3′、定理 B′(i)、推论 7.1–7.3、§8 的 $(\mathrm S_{\mathcal P,\sigma})$ 与推论 8.1。本文件只在 $\mathfrak u=0$（$\eta=0$）时复用定理 A″ 证明中构造的变换，不重证。O3U §10 把候选 (c) 列为 O3 的下一子命题。
- O2（本地 reviewed）：引理 3.1；§6.2 的 (21)(22)；定理 A 证明的第 1–5 步（第 1 步的 (11)(12) 逐字成立、(13) 由 O3U 第 1 步的 (10) 代替；第 2–4 步的 (14)(15)(17)；第 5 步与 O3U 定理 A″(ii) 证明中的 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$、$M^{(3)}_j=\mathcal K_{j+1}^{-1}M_j\mathcal K_j$）；引理 4.3；引理 7.1 及其证明（解 $P$、$Q$；Wronski 量为 $1$ 在原文中于 $z=i$ 写出，本文件在任意 $z$ 使用，见定理 C(b) 第 3 步的一行验证）。
- O1（本地 reviewed）：定理 A（$V$ 与公共核上的字典）；定理 C（(8)(9)：$\mathrm{Dom}(T_{sa})=\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b|_{\ell^2_0},b|_{\ell^2_1}\}$，$b|_{\ell^2_r}\notin\mathrm{Dom}(T_0)$；O1 把 $b|_{\ell^2_r}$ 记作 $b^{(r)}$，本文件的 $b^{(r)}$ 另指 $U_r(b|_{\ell^2_r})$，见 §1.1 与 §6 开头的记号说明）；推论 D（(10)：边界条件 $\lim\mathcal W(c,b|_{\ell^2_r})=0$）；§4.3 的相位唯一性引理。O1 没有给出 $\theta_r$ 的值或 $\kappa_m$ 的渐近（O1 §2）。
- C-ARCH-JACOBI（THM）：$a_n^2=(n+1)(n+\sigma)$。CLASSIC-JacobiDeficiency、CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity（经典清单）。
- S-HERMITE-DEFICIENCY（THM）concl (c)：「与 $F$ 交换的自伴延拓构成 $U(1)^4$；CM22 的 $W_{\rm sa}$ 是其中还与 $P_\lambda$、$\hat P_\lambda$ 交换的那一个」（全 $L^2(\mathbb R)$、四条链）。定理 D2(iii) 是偶扇区两链的对应陈述，并给出参数的边界值意义。
- A-CM22-EIGVEC-IS-POLYSOL（THM）：$W_{sa}$ 的本征向量逐链为多项式解；其 note 的数值部分（`NUM`）列出 $\lambda=\sqrt2$ 的五个本征值。
- A-CHAIN-BOUNDARY-PHASE（`NUM`）：在 $4\lambda\sqrt{\pi M}$ 规范中多项式解的 Prüfer 相位常数 $\Theta(\mu)\equiv\frac\pi2\pmod\pi$（只测偶链）；note：证明需要「CM22 延拓的极限圆边界型在链的 Prüfer 相位中的表达」加 UNVER-DISCRETE-WKB-ERROR；⚠️ 2026-09-14：任何替代相位都须重新定标。
- A-PR-ARCHIMEDEAN（THM）、A-PR-ARCHIMEDEAN-WKB（`THM-COND`）、UNVER-DISCRETE-WKB-ERROR（`OPEN`）：离散 WKB 的形式、相位无 $\log$、以误差界为条件的振幅律。
- A-WEAK-SONIN-PHASE（`THM-COND`）、UNVER-LIMIT-CIRCLE-EXTENSION（`OPEN`）：标架相位 $t(c)=\lim[c,v]_n/[c,w]_n$ 与前提 (H*)(H**)。
- S-FINITESECTION-FLOW（`NUM`）、S-CONST-NOT-QUANTIZED（`THM-COND`）、S-CONST-WSA（`OPEN`）：有限截断的延拓相位扫动（O4 的语境）。
- A-CHAIN-IS-CCM24-27（THM）：半局部字典与模图截断 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$。A-SEMILOCAL-HAS-BANDS（`NUM`）：调制链上带边 WKB 图景失效。
- UNVER-C-PROLATE-REALIZATION（`OPEN`）：目标；04-ROUTE-C 第 384 行：「不预设辅助 $\sigma$ 变形具有 adelic 实现」。

### 1.3 本文件证明什么、不证明什么

证明：引理 3.2（等模对角 Levinson）、定理 C（含图卡存在）、引理 3.4、推论 3.5；命题 D1、定理 D2、命题 D3、引理 D4；定理 E；引理 7.1–7.3 与命题 F；推论 8.1（`THM-COND`）。不证明：猜想 6.2；$\eta>0$ 时的 Levinson 渐近；临界情形；无穷谱线；$\mathcal P\ne\varnothing$ 的延拓选择；$\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的任何刻画；原截断行为（O4）。数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它。

| 记录或成果 | 状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| O3U 定理 A″ (i) 证明第 1–4 步（含 (10)、第 4 步的 $V_\infty$ 与 $\det V_\infty=-2i\sqrt{k_\infty}$）与 (ii) 证明中 $\mathcal K_j$ 的定义、引理 3.1′、3.2(c)、6.1′、6.2′、6.3′、定理 B′(i) 及其证明 §6.4、推论 7.1 | 本地 reviewed | proofs/route-c-o3-unified-chain-averaging.md | 图卡的存在（定理 C(a)）；极限圆；阿基米德链的符号展开 | 是 |
| O2 引理 3.1、(21)(22)、定理 A 证明第 1–5 步、引理 4.3、引理 7.1 及其证明 | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 分链、标度系统、变换的构造、符号演算、$P,Q$ 与 Wronski 量 | 是 |
| O1 定理 A、定理 C（含 §4.5 第 4 步）、推论 D、§4.3 相位唯一性引理 | 本地 reviewed | proofs/route-c-o1-archimedean-sequence-dictionary.md | $V$、$b$、$\mathrm{Dom}(T_{sa})$ 与 (10)；$V_{1/2}$ 的识别 | 是（定理 E、命题 F(d)、引理 7.1(f)） |
| C-ARCH-JACOBI | THM | [Gamma／Jacobi 输入](../inputs/classical-inputs.md) §2（`C-ARCH-JACOBI`） | $a_m^2=(m+1)(m+\sigma)$ | 是（命题 F、引理 3.4） |
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md（Akhiezer 第 1、4 章；Schmüdgen 第 6 章） | $(1,1)$ 的判据 | 是（经 O3U、O2） |
| CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity | 经典清单 | 91-SOURCES.md（Akhiezer 第 2 章；Schmüdgen 第 4、6 章） | Laguerre 多项式的完备性 | 是（引理 7.1(b)） |
| von Neumann 延拓理论 | 背景 | — | 亏指数 $(n,n)$ 时 $\dim\mathrm{Dom}(T^*)/\mathrm{Dom}(T)=2n$ | 是（命题 D1(iv)） |
| 初等分析：Gamma 与 Beta 积分、$\sum_{k<n}k^{-1/2}=2\sqrt n+\zeta(\frac12)+O(n^{-1/2})$、控制收敛、Fubini–Tonelli、幂级数逐项运算 | 背景 | — | 引理 3.4、7.1、7.2 | 是 |
| CM22-T1.6、CM22-L1.1、CM22-L1.3 | THM | cm22.txt:512–540、256–265、181–183 | 只经 O1 | 否（直接） |
| CLASSIC-HermiteOscillator | 经典清单 | 91-SOURCES.md（Folland 第 1 章；Stein–Shakarchi 第 5 章） | $\{h_n\}$ 规范正交基、$c_n>0$（经 O1） | 否（直接；经 O1 进入引理 7.1(f)） |
| S-HERMITE-DEFICIENCY | THM | shared/legacy/attempts/extension-flow.md Sec 3 | concl (c) 的全空间 $U(1)^4$ 陈述 | 否（相容性） |
| A-CM22-EIGVEC-IS-POLYSOL | THM（note 含 `NUM`） | route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 5.2、Prop 5.4、5.5 | 本征向量为多项式解；五个本征值（`NUM`） | 否（注 6.1、§9） |
| A-CHAIN-BOUNDARY-PHASE | `NUM` | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Obs 5、6 | 量子化条件与 $\frac\pi2$ | 否（注 6.1、猜想 6.2） |
| A-PR-ARCHIMEDEAN、A-PR-ARCHIMEDEAN-WKB、UNVER-DISCRETE-WKB-ERROR | THM、`THM-COND`、`OPEN` | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 1–3、Thm 4、Cor 4.1、4.2、H5 | WKB 形式与振幅律；命题 3 的 Prüfer 约定 $\rho\cos\Psi=u_m$ | 否（推论 3.5 的比较、audit_four；§0 第 7 条与猜想 6.2 的符号对应） |
| A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION | `THM-COND`、`OPEN` | route-a/legacy/attempts/semilocal/sonin-weak-form.md Sec 5.4–5.7、命题 5.6 | 标架相位 $t(c)$ | 否（注 5.2） |
| S-FINITESECTION-FLOW、S-CONST-NOT-QUANTIZED、S-CONST-WSA | `NUM`、`THM-COND`、`OPEN` | shared/legacy/attempts/extension-flow.md Sec 4–6 | 截断相位扫动 | 否（audit_eight、§10） |
| A-CHAIN-IS-CCM24-27 | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | 模图截断 $P^{\mathsf V}_\lambda$ | 否（§8 的断点陈述） |
| A-SEMILOCAL-HAS-BANDS | `NUM` | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 8、Thm 9 | 调制链上 WKB 失效 | 否（audit_four） |
| CLASSIC-MeixnerPollaczek | 经典清单 | 91-SOURCES.md（Szegő 第 V 章 §5.1） | Laguerre 显式式与正交关系的出处（本文件由母函数自行推出） | 否 |
| UNVER-C-PROLATE-REALIZATION | `OPEN` | route-c/legacy/attempts/variation/weight-variation.md §7；04-ROUTE-C.md §C.2、第 384 行 | 原目标 | 目标，不是输入 |

## 2. 路线比较

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 结论／断点 |
|---|---|---|---|---|---|
| audit_one：von Neumann 亏向量 | $\mathrm{Dom}=\mathrm{Dom}(T_0)\dotplus\{u+\Theta u:u\in\ker(T_{\max}-i)\}$ | CLASSIC-JacobiDeficiency；von Neumann | 需 $P(\pm i)$ 的归一化 | 参数相对亏向量的归一化，没有渐近意义；$W_{sa}$ 的参数仍需 $P(\pm i)$ 的边界行为 | O1 用于存在性；与 audit_two、audit_three 等价，不选 |
| audit_two：Wronski 标架（Nevanlinna） | 用 $z_0$ 处两实解作 $[\cdot,v]$、$[\cdot,w]$ | 每链亏指数 $(1,1)$ | $T_{\max}=T_0^*$ | 图卡相差 $GL(2,\mathbb R)$，没有规范的欧氏结构 | 注 5.2：$\eta>0$ 时的退路；A-WEAK-SONIN-PHASE 的 $t(c)$ 属此 |
| audit_three：Levinson 于定理 A″ 之上（**选择**） | 定理 A″ 的 $z$ 无关变换加等模对角 Levinson，再以 Wronski 量定振幅 | (L)；O3U、O2 | 同上 | 需 $\eta=0$（无结构余项可和）；图卡只定到 $SO(2)$（命题 D3） | 定理 C、命题 D1、定理 D2、命题 D3 |
| audit_four：离散 WKB／Prüfer | $\theta_m$ 的展开与 Casoratian 振幅 | A-PR-ARCHIMEDEAN | — | 缺误差界（UNVER-DISCRETE-WKB-ERROR）；调制链上带边图景失效（A-SEMILOCAL-HAS-BANDS） | audit_three 在阿基米德链上给出其振幅部分的严格版（推论 3.5），相位用 $\Theta$ 而非 $\Psi_M$ |
| audit_five：Weyl $m$ 函数／Nevanlinna 矩阵 | 整函数 $A,B,C,D$ 给出一切延拓的谱测度 | 不定矩问题理论 | — | 需整函数的增长与零点信息 | 参数化与 D2 等价，对选择没有帮助；不选 |
| audit_six：ODE 侧字典 | 经 $V$（$\sigma=\frac12$）或 $V_\sigma$（$\mathcal P=\varnothing$）把边界向量拉回，用 $\log$ 试验函数检验非退化 | O1；引理 7.1–7.3 | 公共核；分部积分 | 只适用于 $\mathcal P=\varnothing$ | 定理 E、命题 F（选择的严格部分）；$\mathcal P\ne\varnothing$ 不可用 |
| audit_seven：Friedrichs／Krein | 半有界延拓 | — | — | $T_0$ 不下有界（命题 D3(e)），阿基米德链亦不上有界 | 不适用，不使用 |
| audit_eight：以有限截断 $E_NWE_N$ 为选择 | 截断边界条件 $u_{N+1}=0$ | S-FINITESECTION-FLOW（`NUM`） | — | 截断相位随 $N$ 扫动 | O4 的课题，不是选择原则 |

机制不同的适用路线：抽象算子论（audit_one、audit_two、audit_five，三者同属边界型机制，只是坐标不同）、渐近分析（audit_three）、ODE 字典（audit_six）。audit_three 给出带渐近意义、规范到 $SO(2)$ 的边界值；audit_six 给出选择；audit_two 是 $\eta>0$ 时的退路；audit_four、audit_seven、audit_eight 或被阻断、或不适用、或属于 O4。

**Q 检验。** 对照组（Q-CONTROL）：§9 [Q] 以 CM22 的五个本征值为阳性对照、一般 $\mu$ 为阴性对照；[B] 以 $\sigma=\frac12$ 为 Laguerre 递推的对照（与 O1 (11) 一致到 $8\times10^{-16}$）；[C] 在播种参照解上核对 Plücker 恒等式；[W] 含 $k_\infty<1$ 的交错链，检验 $w_*$ 对 $k_\infty$ 的依赖。独立性（Q-INDEP）：定理 C、D 只用 (L) 与 O3U、O2 的结构；定理 E 的证明只用 O1，不用任何本征值或数值；CM22 的本征值与 A 路线的 `NUM` 记录只进入 §9。循环性（Q-CIRCULAR）：$T_{sa}(\sigma)$ 由一个显式向量 $b_\sigma$ 定义，不由谱数据定义；定理 E(iii) 是推论，§9 的本征值核对不参与 $\theta^{sa}_r$ 的定义。等变性（Q-EQUIVARIANT）：$\Gamma$（定理 D2(iii)：对角 $\mathsf U$ 当且仅当与 $\Gamma$ 交换）；图卡变换（命题 D3：$SO(2)^2$ 等变，参数平移）；Hankel 宇称与 $\Gamma$（引理 7.2(d)）；复共轭（定理 C(b)）。

## 3. 定理 C：Levinson 型渐近

### 3.1 可容许图卡

记 O2 (22) 的标度矩阵为 $\widetilde M_j(z)$（显式写出 $z$）。因 $\widetilde Q_j=Q_j-z$ 只经 $-\widetilde Q_j/A_j$ 与 $-\widetilde Q_j/s_j$ 进入，
$$\widetilde M_j(z)=\widetilde M_j(0)+z\,\mathfrak n_j,\qquad \mathfrak n_j:=\begin{pmatrix}A_j^{-1}&0\\ s_j^{-1}&0\end{pmatrix},\qquad \|\mathfrak n_j\|=O(j^{-3/2}),\tag{1}$$
其中 $s_j=2\sqrt\kappa\,j^{3/2}$，$A_j=4j^2(1+O(j^{-1/2}))$（O3U 引理 6.3′ 的证明）；$\det\widetilde M_j(z)=(1-\frac1j)^{3/2}$（O2 (22)）。对链方程在 $z$ 处的解 $u$，令 $y_j:=A_j(u_{j+1}-u_j)$、$W_j(u):=(u_j,\ y_{j-1}/s_{j-1})^{\mathsf T}$（$j\ge2$），则 $W_{j+1}(u)=\widetilde M_j(z)W_j(u)$（O2 (21)(22)）。

**定义 3.1（可容许图卡）.** 固定链 $r$ 与 $j_*\ge2$。与 $z$ 无关的矩阵族 $(\mathcal K_j,\Lambda_j,V_j)_{j\ge j_*}$（$\mathcal K_j\in GL(2,\mathbb R)$，$\Lambda_j$ 为 $2\times2$ 实矩阵，$V_j\in GL(2,\mathbb C)$）称为链 $r$ 的**可容许图卡**，若：

(K1) $\Lambda_j$ 有非实共轭特征值 $\lambda^+_j$、$\lambda^-_j=\overline{\lambda^+_j}$，$\mathrm{Im}\,\lambda^+_j>0$；$V_j=[v_j,\bar v_j]$，$\Lambda_jV_j=V_j\,\mathrm{diag}(\lambda^+_j,\lambda^-_j)$；

(K2) $V_j\to V_\infty\in GL(2,\mathbb C)$，$\sum_j\|V_{j+1}-V_j\|<\infty$；

(K3) $\mathcal K_jV_j$ 的第一行趋于 $(1,1)$，$\det(\mathcal K_jV_j)\to-2i\sqrt{k_\infty}$；

(K4) $\lambda^+_j\to1$，$\sum_j\arg\lambda^+_j=+\infty$（$\arg$ 取 $(0,\pi)$ 内的值）；

(K5) 对每个 $z\in\mathbb C$，$\sum_{j\ge j_*}\|\mathcal K_{j+1}^{-1}\widetilde M_j(z)\mathcal K_j-\Lambda_j\|<\infty$。

相应地（$j\ge j_*$，空和为 $0$、空积为 $1$）令
$$\Theta_j:=\sum_{k=j_*}^{j-1}\arg\lambda^+_k,\qquad \mathfrak p_j:=\prod_{k=j_*}^{j-1}|\lambda^+_k|,\qquad \Phi_j:=\prod_{k=j_*}^{j-1}\mathrm{diag}(\lambda^+_k,\lambda^-_k)=\mathrm{diag}\bigl(\mathfrak p_je^{i\Theta_j},\ \mathfrak p_je^{-i\Theta_j}\bigr).\tag{2}$$
它们与 $z$ 无关；由 (K4)，$\Theta_j\to+\infty$，$\Theta_{j+1}-\Theta_j=\arg\lambda^+_j\to0$。由 (K1)，$V_j$ 把 $(\xi,\bar\xi)^{\mathsf T}$ 映为实向量 $2\,\mathrm{Re}(\xi v_j)$，故对实向量 $w$，$V_j^{-1}w$ 形如 $(\xi,\bar\xi)^{\mathsf T}$。

### 3.2 等模对角的 Levinson 引理

**引理 3.2.** 设对 $j\ge j_*$ 给定 $\lambda_j\in\mathbb C\setminus\{0\}$、$D_j:=\mathrm{diag}(\lambda_j,\bar\lambda_j)$ 与 $2\times2$ 复矩阵 $P_j$，$D_j+P_j$ 可逆，$\sum_j\|P_j\|/|\lambda_j|<\infty$。令 $\Phi_j:=\prod_{k=j_*}^{j-1}D_k$。则 $z_{j+1}=(D_j+P_j)z_j$（$j\ge j_*$）的每个解满足：$\Phi_j^{-1}z_j$ 收敛到某个 $y_\infty$，并且 $z_{j_*}\mapsto y_\infty$ 是 $\mathbb C^2$ 上的线性双射。

*证明。* 令 $y_j:=\Phi_j^{-1}z_j$，则 $y_{j+1}=(I+\mathfrak r_j)y_j$，$\mathfrak r_j:=\Phi_{j+1}^{-1}P_j\Phi_j$。$\Phi_j$ 对角且两个对角元模相同，故 $(\mathfrak r_j)_{ab}=(P_j)_{ab}(\Phi_j)_{bb}/((D_j)_{aa}(\Phi_j)_{aa})$，$|(\mathfrak r_j)_{ab}|=|(P_j)_{ab}|/|\lambda_j|\le\|P_j\|/|\lambda_j|$，$\|\mathfrak r_j\|\le4\|P_j\|/|\lambda_j|$（算子范数不超过元素绝对值之和），$s:=\sum_j\|\mathfrak r_j\|<\infty$。于是 $|y_j|\le e^s|y_{j_*}|$，$\sum_j|y_{j+1}-y_j|\le e^ss|y_{j_*}|$，$y_j$ 收敛，极限对 $y_{j_*}=z_{j_*}$ 线性。取 $j_1$ 使 $\sum_{j\ge j_1}\|\mathfrak r_j\|\le\frac12$，则 $\sup_{j\ge j_1}|y_j|\le e^{1/2}|y_{j_1}|$、$|y_\infty-y_{j_1}|\le\frac12e^{1/2}|y_{j_1}|$，故 $|y_\infty|\ge(1-\frac12e^{1/2})|y_{j_1}|$，$1-\frac12e^{1/2}>0.17$。$I+\mathfrak r_j=\Phi_{j+1}^{-1}(D_j+P_j)\Phi_j$ 可逆，故 $y_{j_1}=0$ 当且仅当 $y_{j_*}=0$。映射单射，从而为双射。$\square$

### 3.3 定理 C

**定理 C.** 设 (L)，$r\in\{0,1\}$。

(a) 链 $r$ 存在可容许图卡。

(b) 固定一张可容许图卡，$\Theta,\mathfrak p,\Phi$ 如 (2)。则存在 $\mathfrak p_\infty>0$ 使 $j^{3/4}\mathfrak p_j\to\mathfrak p_\infty$。对每个 $z\in\mathbb C$ 与 $z$ 处链方程的每个解 $u$，极限 $y_\infty(u):=\lim_j\Phi_j^{-1}V_j^{-1}\mathcal K_j^{-1}W_j(u)$ 存在；令
$$(\mathcal A(u),\mathcal B(u)):=\mathfrak p_\infty\bigl(y^+_\infty(u)+y^-_\infty(u),\ i(y^+_\infty(u)-y^-_\infty(u))\bigr),$$
则
$$u_j=j^{-3/4}\bigl(\mathcal A(u)\cos\Theta_j+\mathcal B(u)\sin\Theta_j\bigr)+o(j^{-3/4})\qquad(j\to\infty),\tag{3}$$
且满足 (3) 的系数对是唯一的。$u\mapsto(\mathcal A(u),\mathcal B(u))$ 是 $z$ 处解空间到 $\mathbb C^2$ 的线性双射；$z\in\mathbb R$ 且 $u$ 为实解时 $(\mathcal A,\mathcal B)(u)\in\mathbb R^2$；若 $u$ 是 $z$ 处的解，则 $\bar u$ 是 $\bar z$ 处的解，且 $(\mathcal A,\mathcal B)(\bar u)=\overline{(\mathcal A,\mathcal B)(u)}$。

(c) 对任意 $z_1,z_2\in\mathbb C$、$z_1$ 处的解 $u$ 与 $z_2$ 处的解 $v$，
$$\lim_{n\to\infty}\mathfrak W_n(u,v)=w_*\bigl(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v)\bigr),\qquad w_*=2\sqrt{\kappa k_\infty}.\tag{4}$$

*证明 (a)。* 由 O3U 引理 6.3′（取 $e^{\rm sm}\equiv0$，此时 $H\equiv0$、$\mathcal U\equiv0$），$\widetilde M_j(0)=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+R^0_j$，其中 $\pi$、$G$（含 $\varrho$）、$E$ 由 $(a_m)$ 决定，与 $z$ 无关，为实矩阵，$E$ 的元素属于 $\mathcal T^{-1}_1$，$\sum\|R^0_j\|<\infty$。由 (1)，$\widetilde M_j(z)=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+R_j(z)$，$R_j(z):=R^0_j+z\mathfrak n_j$，$\sum_j\|R_j(z)\|<\infty$。O3U 定理 B′ 的证明（§6.4）已核验 (A1″)(A2″)(A3)(A5)，$\mu_\infty=2\sqrt2(-1)^rC_\pi/\sqrt\kappa$，$k_\infty=1-8C_\pi^2/\kappa>0$；$\eta=0$ 时 (A4) 以 $\mathfrak u=0$ 成立（$U\equiv0$）。按 O3U 定理 A″ 证明的第 1–4 步（O2 定理 A 证明第 1–4 步加 O3U 的改动；$\mathcal K_j$ 的定义见 O2 第 5 步与 O3U 定理 A″(ii) 的证明）构造 $L_j=I+\mathrm{Nil}(-\Pi_j)$、$T^{(1)}_j=I+\varepsilon_jY_j$（$Y=\int(G'-\langle G'\rangle)$）、$T^{(2)}_j=I+Z_j$（$Z=\int(E''-\langle E''\rangle)$）、$\Lambda_j=I+\varepsilon_j\widehat N_j+\langle E''\rangle_j$ 与 $V_j=[v^+_j,v^-_j]$。它们只由 $\Pi$、$G$、$E$ 决定（O3U (10)(11)，O2 (14)(15)），所以与 $z$ 无关，且 $L$、$T^{(1)}$、$T^{(2)}$、$\Lambda$ 为实矩阵。令 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$，第 1–3 步给出 $\mathcal K_{j+1}^{-1}\widetilde M_j(z)\mathcal K_j=\Lambda_j+R'''_j(z)$，$\sum_j\|R'''_j(z)\|<\infty$（O2 (15)，此处 $U'=0$；$R'''$ 由 $R(z)$ 经有界变换并加上结构部分的可和余项而成）。逐条核对：(K1)(K2) 即第 4 步（$\Lambda_j$ 实，特征值 $1+\frac{\mathrm{tr}D_j}2\pm i\omega_j$，$\omega_j>0$；$x_{11},x_{12}$ 实，故 $v^-_j=\overline{v^+_j}$；$V_j=V_\infty+\mathcal S^{-1/2}_1$，$\sum\|V_{j+1}-V_j\|<\infty$）。(K3)：$L_j^{-1}=I+\mathrm{Nil}(\Pi_j)$ 的第一行为 $(1,0)$，$\varepsilon_jY_j\to0$（$Y\in\mathcal T^0_1$ 有界），$Z_j\to0$（$Z\in\mathcal T^{-1}_1$），故 $\mathcal K_j$ 的第一行趋于 $(1,0)$，$\det\mathcal K_j=\det T^{(1)}_j\det T^{(2)}_j\to1$；$V_\infty$ 的第一行为 $(1,1)$，$\det V_\infty=-2i\sqrt{k_\infty}$（$V_\infty$ 见 O3U §5 定理 A″ 的陈述，行列式见其 (i) 证明第 4 步）。(K4)：$\omega_j/\varepsilon_j\to\sqrt{k_\infty}>0$，$\mathrm{tr}D_j\to0$，故大 $j$ 时 $\arg\lambda^+_j=\arctan\frac{\omega_j}{1+\mathrm{tr}D_j/2}\ge\frac13\sqrt{k_\infty}\varepsilon_j$，而 $\sum\varepsilon_j=\infty$。(K5) 即 $R'''$ 的可和性。$j_*$ 取第 2–4 步各门槛的最大者。

*证明 (b)。* 第 1 步（Levinson）。固定 $z$ 与 $z$ 处的解 $u$，令 $z_j:=V_j^{-1}\mathcal K_j^{-1}W_j(u)$（$j\ge j_*$）。由 $W_{j+1}=\widetilde M_j(z)W_j$ 与 $\Lambda_jV_j=V_j\mathrm{diag}(\lambda^\pm_j)$，
$$z_{j+1}=\bigl(\mathrm{diag}(\lambda^+_j,\lambda^-_j)+P_j\bigr)z_j,\quad P_j:=V_{j+1}^{-1}\bigl(\mathcal K_{j+1}^{-1}\widetilde M_j(z)\mathcal K_j-\Lambda_j\bigr)V_j+V_{j+1}^{-1}(V_j-V_{j+1})\mathrm{diag}(\lambda^+_j,\lambda^-_j).$$
由 (K2)(K5)、$\sup_j\|V_j^{-1}\|<\infty$ 与 $\lambda^\pm_j\to1$，$\sum_j\|P_j\|/|\lambda^+_j|<\infty$；$\mathrm{diag}(\lambda^\pm_j)+P_j=V_{j+1}^{-1}\mathcal K_{j+1}^{-1}\widetilde M_j(z)\mathcal K_jV_j$ 可逆。引理 3.2 给出 $y_j(u):=\Phi_j^{-1}z_j\to y_\infty(u)$，且 $z_{j_*}\mapsto y_\infty$ 为双射。$u\mapsto W_{j_*}(u)$ 是 $z$ 处解空间（二维）到 $\mathbb C^2$ 的双射（$W_{j_*}$ 确定 $u_{j_*}$ 与 $u_{j_*-1}$；$A_j>0$，链方程第 $j\ge1$ 行向两侧唯一延拓），故 $u\mapsto y_\infty(u)$ 是线性双射。

第 2 步（行列式恒等式）。对 $n\ge1$ 与任意两个序列 $u$、$v$，以 $u_n=u_{n+1}-y_n(u)/A_n$ 代入，
$$\mathfrak W_n(u,v)=u_{n+1}y_n(v)-y_n(u)v_{n+1}=s_n\det\bigl[W_{n+1}(u)\,\big|\,W_{n+1}(v)\bigr].\tag{5}$$
当 $u$、$v$ 为（可能在不同 $z$ 处的）解且 $n+1\ge j_*$ 时，$W_{n+1}=\mathcal K_{n+1}V_{n+1}\Phi_{n+1}y_{n+1}$，$\det\Phi_{n+1}=\mathfrak p^2_{n+1}$，故
$$\mathfrak W_n(u,v)=s_n\,\mathfrak p_{n+1}^2\,\det(\mathcal K_{n+1}V_{n+1})\,\det\bigl[y_{n+1}(u)\,\big|\,y_{n+1}(v)\bigr].\tag{6}$$
这里用到图卡与 $z$ 无关：同一个 $\mathcal K$、$V$、$\Phi$ 作用于 $u$ 与 $v$。

第 3 步（振幅）。取 $z=0$、$u=P(0)$、$v=Q(0)$。$\mathfrak W_n(P,Q)=1$（$n\ge0$）：O2 引理 7.1 的证明在 $z=i$ 写出这一点，对任意 $z$ 同理——$\mathfrak W_0(P(z),Q(z))=A_0(P_0Q_1-P_1Q_0)=1$，而 $P(z)$、$Q(z)$ 都满足第 $j\ge1$ 行，故 $\mathfrak W_n$ 与 $n$ 无关（定理 D2(iv) 在 $z=\mu$ 处用同一事实）。由第 1 步，$y_\infty(P)$、$y_\infty(Q)$ 线性无关；由 (K3)，$\det(\mathcal K_{n+1}V_{n+1})\to-2i\sqrt{k_\infty}$。由 (6)，$s_n\mathfrak p^2_{n+1}\to L:=\bigl(-2i\sqrt{k_\infty}\det[y_\infty(P)|y_\infty(Q)]\bigr)^{-1}\ne0$；左端为正，故 $L>0$。因 $s_n=2\sqrt\kappa\,n^{3/2}$ 且 $\mathfrak p_{n+1}/\mathfrak p_n=|\lambda^+_n|\to1$，得 $n^{3/4}\mathfrak p_n\to\mathfrak p_\infty:=(L/(2\sqrt\kappa))^{1/2}>0$；$\mathfrak p_\infty$ 只依赖图卡。

第 4 步（渐近式、唯一性与实性）。$u_j=e_1^{\mathsf T}W_j(u)=(e_1^{\mathsf T}\mathcal K_jV_j)\Phi_jy_j(u)$。由 (K3)，$e_1^{\mathsf T}\mathcal K_jV_j=(1,1)+o(1)$；$|\Phi^\pm_j|=\mathfrak p_j$；$y_j(u)=y_\infty(u)+o(1)$。故
$u_j=\mathfrak p_je^{i\Theta_j}y^+_\infty+\mathfrak p_je^{-i\Theta_j}y^-_\infty+o(\mathfrak p_j)=\mathfrak p_j\bigl[(y^+_\infty+y^-_\infty)\cos\Theta_j+i(y^+_\infty-y^-_\infty)\sin\Theta_j\bigr]+o(\mathfrak p_j)$，
再用 $\mathfrak p_j=j^{-3/4}\mathfrak p_\infty(1+o(1))$ 得 (3)。唯一性：$\Theta_j\to+\infty$ 且增量趋于 $0$，故对每个 $\varphi\in\mathbb R$ 有子列 $\Theta_{j_k}\to\varphi\pmod{2\pi}$；若 $a\cos\Theta_j+b\sin\Theta_j\to0$，则 $a\cos\varphi+b\sin\varphi=0$ 对一切 $\varphi$ 成立，$a=b=0$。双射：$u\mapsto y_\infty$ 双射，而 $y_\infty\mapsto(\mathcal A,\mathcal B)$ 的矩阵 $\mathfrak p_\infty\begin{pmatrix}1&1\\i&-i\end{pmatrix}$ 可逆。实性：$z$ 实、$u$ 实时 $W_j(u)$ 实，$\mathcal K_j$ 实，故 $V_j^{-1}\mathcal K_j^{-1}W_j=(\xi_j,\bar\xi_j)^{\mathsf T}$；$\Phi^-_j=\overline{\Phi^+_j}$，故 $y^-_j=\overline{y^+_j}$，取极限得 $\mathcal A=2\mathfrak p_\infty\mathrm{Re}\,y^+_\infty$、$\mathcal B=-2\mathfrak p_\infty\mathrm{Im}\,y^+_\infty$。共轭：$A$、$B$ 实，故 $\bar u$ 满足 $\bar z$ 处的链方程，$W_j(\bar u)=\overline{W_j(u)}$；若 $V_j(\xi,\zeta)^{\mathsf T}=w$，则 $V_j(\bar\zeta,\bar\xi)^{\mathsf T}=\bar w$，于是 $y_j(\bar u)=(\overline{y^-_j(u)},\overline{y^+_j(u)})$，$(\mathcal A,\mathcal B)(\bar u)=\overline{(\mathcal A,\mathcal B)(u)}$。

*证明 (c)。* 由 (6) 与第 1、3 步，$\lim_n\mathfrak W_n(u,v)=2\sqrt\kappa\,\mathfrak p_\infty^2\cdot(-2i\sqrt{k_\infty})\cdot\det[y_\infty(u)|y_\infty(v)]$。按定义 $y^\pm_\infty=(\mathcal A\mp i\mathcal B)/(2\mathfrak p_\infty)$，故 $\det[y_\infty(u)|y_\infty(v)]=i(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v))/(2\mathfrak p_\infty^2)$（§9 [S7] 符号核对），代入得 (4)。$\square$

**注 3.3（$z$ 无关性的作用）.** 相位 $\Theta$ 与振幅归一 $\mathfrak p$ 由图卡决定，与 $z$ 无关，$z$ 只进入可和余项 $R(z)$；这正是 (4) 对不同 $z$ 处的两个解成立的原因（§9 [Z]：$z_1=0$ 与 $z_2=7.5$ 处同相两解之差的相对大小按 $j^{-1/2}$ 衰减；以 $n=N$（$N\approx10^6$，链末端）处的 Wronski 匹配为基准时与 $\frac{z}{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 相符，这是 $z\mathfrak n_j$ 在图卡中非振荡对角部分的尾和量级 $\sum_{k\ge j}|z|k^{-3/2}\asymp|z|j^{-1/2}$）。若图卡随 $z$ 变化，跨 $z$ 的 (4) 一般不成立。

**引理 3.4（阿基米德 σ 链的显式图卡与规范相位）.** 设 $a=\alpha(\sigma)$（$\sigma>0$），$\lambda>0$，$r\in\{0,1\}$。则存在 $j_*$，使 $(I,\ \widetilde M_j(0),\ V_j)_{j\ge j_*}$ 是可容许图卡，其中 $V_j=[v_j,\bar v_j]$，$v_j=\bigl(1,\ (\lambda^+_j-(\widetilde M_j(0))_{11})/(\widetilde M_j(0))_{12}\bigr)^{\mathsf T}$；并且
$$\mathfrak p_n=\Bigl(\frac{j_*-1}{n-1}\Bigr)^{3/4}\ \ (\text{故 }\mathfrak p_\infty=(j_*-1)^{3/4}),\qquad \Theta_n=\sqrt{\kappa n}+\Theta_\infty+O(n^{-1/2}),\tag{7}$$
$\Theta_\infty$ 为依赖 $\sigma,\lambda,r,j_*$ 的常数。

*证明。* 由 O3U 引理 3.2(c)，$Q_j=\kappa j+q_0+\mathcal S^{-1}_\infty$（$q_0=\frac\kappa2r+c+1$），$A_j=4j^2(1+\mathcal S^{-1}_\infty)$；$s_{j-1}/s_j=(1-\frac1j)^{3/2}$。$\widetilde M_j(0)$ 的元素 $1-Q_j/A_j$、$s_{j-1}/A_j$、$-Q_j/s_j$、$s_{j-1}/s_j$ 都是 $j$ 的光滑符号（O2 引理 4.3(b)(c)）。$\det\widetilde M_j(0)=(1-Q_j/A_j)\frac{s_{j-1}}{s_j}+\frac{s_{j-1}}{A_j}\frac{Q_j}{s_j}=\frac{s_{j-1}}{s_j}=(1-\frac1j)^{3/2}$ 精确成立；$\mathrm{tr}\,\widetilde M_j(0)=2-(\frac\kappa4+\frac32)j^{-1}+\mathcal S^{-2}_\infty$；故 $4\det-\mathrm{tr}^2=\kappa j^{-1}+\mathcal S^{-2}_\infty$（§9 [S9] 对一切 $\sigma$、$r$ 符号核对），大 $j$ 时为正，特征值非实，$\lambda^+_j=\frac{\mathrm{tr}}2+\frac i2\sqrt{4\det-\mathrm{tr}^2}$，$|\lambda^+_j|^2=(1-\frac1j)^{3/2}$，套叠得 $\mathfrak p_n$。$\arg\lambda^+_j=\arctan\frac{\sqrt{4\det-\mathrm{tr}^2}}{\mathrm{tr}}=\frac{\sqrt\kappa}2j^{-1/2}+O(j^{-3/2})$，而 $\sum_{k=1}^{n-1}k^{-1/2}=2\sqrt n+\zeta(\frac12)+O(n^{-1/2})$，得 (7) 的 $\Theta$ 部分。$V_j$：$(\widetilde M_j(0))_{12}=\frac{\sqrt\kappa}2j^{-1/2}(1+\mathcal S^{-1}_\infty)$，$\lambda^+_j-(\widetilde M_j(0))_{11}=\frac12((\widetilde M)_{22}-(\widetilde M)_{11})+\frac i2\sqrt{4\det-\mathrm{tr}^2}$，其中 $(\widetilde M)_{22}-(\widetilde M)_{11}\in\mathcal S^{-1}_\infty$，故 $(v_j)_2\in i+\mathcal S^{-1/2}_\infty$，$V_j\to V_\infty=\begin{pmatrix}1&1\\i&-i\end{pmatrix}$，$\|V_{j+1}-V_j\|=O(j^{-3/2})$。核对：(K1) 已证；(K2) 同上；(K3)：$\mathcal K=I$，第一行恒为 $(1,1)$，$\det V_\infty=-2i=-2i\sqrt{k_\infty}$（$k_\infty=1$）；(K4)：$\lambda^+_j\to1$，$\arg\lambda^+_j\asymp j^{-1/2}$；(K5)：由 (1)，$\widetilde M_j(z)-\Lambda_j=z\mathfrak n_j$。$\square$

**推论 3.5（振幅律）.** 设 (L)，固定一张可容许图卡。(i) 对实 $z$ 处的实解 $u$，写 $(\mathcal A,\mathcal B)(u)=\rho_u(\cos\theta_u,\sin\theta_u)$，则 $j^{3/4}u_j=\rho_u\cos(\Theta_j-\theta_u)+o(1)$，$\limsup_jj^{3/4}|u_j|=\rho_u$，且 $u\ne0$ 时 $\rho_u>0$。(ii) 若实 $z$ 处的实解 $u$、$v$ 满足 $(\mathcal A,\mathcal B)(v)=R_{-\pi/2}(\mathcal A,\mathcal B)(u)$，则 $j^{3/2}(u_j^2+v_j^2)\to\rho_u^2=|\mathfrak W(u,v)|/w_*$（$\mathfrak W(u,v)$ 为常数 Wronski 量）。阿基米德情形 $w_*=8\lambda\sqrt\pi=8\sqrt P$（$P:=\pi\lambda^2$），(ii) 正是 A-PR-ARCHIMEDEAN-WKB 推论 4.2「$\rho_m^2\sim\frac c{8\sqrt P}m^{-3/2}$（$c$ 为 Casoratian）」的形式；这里对整个 $\eta=0$ 有限谱线类无条件成立，但所用相位是图卡相位 $\Theta$，不是 WKB 相位 $\Psi_M$。UNVER-DISCRETE-WKB-ERROR 的 (a)（$u_m$ 相对 WKB 解的误差阶）与 (b)（$c_{1/2}(\mu)$ 的解析值）不由此结清。

*证明。* (i) 由 (3) 与 $\Theta_j\bmod2\pi$ 稠密。(ii) $(\mathcal A,\mathcal B)(v)=\rho_u(\sin\theta_u,-\cos\theta_u)$，$j^{3/4}v_j=-\rho_u\sin(\Theta_j-\theta_u)+o(1)$，平方相加；由 (4)，$\mathfrak W(u,v)=w_*\rho_u^2(-\cos^2\theta_u-\sin^2\theta_u)=-w_*\rho_u^2$。$\square$

## 4. 边界值与边界辛型

**命题 D1.** 设 (L)，固定链 $r$ 的一张可容许图卡（或 §5 定义 5.3 的一个渐近相位）。令 $\psi^{\rm c}$、$\psi^{\rm s}$ 为 $z=0$ 处满足 $(\mathcal A,\mathcal B)(\psi^{\rm c})=(1,0)$、$(\mathcal A,\mathcal B)(\psi^{\rm s})=(0,1)$ 的实解（定理 C(b)）。对 $u,v\in\mathrm{Dom}(\mathfrak J_{\max})$ 令 $[u,v]:=\lim_n\mathfrak W_n(u,v)$，
$$\mathcal A(u):=\frac{[u,\psi^{\rm s}]}{w_*},\qquad \mathcal B(u):=-\frac{[u,\psi^{\rm c}]}{w_*}.\tag{8}$$
则：(i) 对 $u,v\in\mathrm{Dom}(\mathfrak J_{\max})$，$[u,v]$ 存在，等于 $-\sum_{j\ge0}((\mathfrak Ju)_jv_j-u_j(\mathfrak Jv)_j)$，双线性、反对称；(ii) 每个 $z\in\mathbb C$ 处链方程的每个解 $u$ 属于 $\mathrm{Dom}(\mathfrak J_{\max})$，且 (8) 与定理 C 的系数一致；(iii) $[u,v]=w_*(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v))$；(iv) $(\mathcal A,\mathcal B):\mathrm{Dom}(\mathfrak J_{\max})\to\mathbb C^2$ 满射，核为 $\mathrm{Dom}(\mathfrak J_0)$，$\mathrm{Dom}(\mathfrak J_{\max})=\mathrm{Dom}(\mathfrak J_0)\dotplus\mathrm{span}\{\psi^{\rm c},\psi^{\rm s}\}$；(v) $\mathcal A(\bar u)=\overline{\mathcal A(u)}$，$\mathcal B(\bar u)=\overline{\mathcal B(u)}$；(vi) 对 $u,v\in\mathrm{Dom}(\mathfrak J_{\max})$，
$$⟦u,v⟧:=\langle\mathfrak J_{\max}u,v\rangle-\langle u,\mathfrak J_{\max}v\rangle=-[u,\bar v]=w_*\bigl(\mathcal B(u)\overline{\mathcal A(v)}-\mathcal A(u)\overline{\mathcal B(v)}\bigr);\tag{9}$$
(vii) 对原空间中的 $c,d\in\mathrm{Dom}(T_{\max})$，O1 推论 D 的 $\mathcal W^{(r)}_n(c,d)=-\mathfrak W_n(c^{(r)},\overline{d^{(r)}})$。

*证明。* (i) 对任意序列 $u$、$v$ 与 $n\ge0$，套叠给（$A_{-1}:=0$）
$$\sum_{j=0}^n\bigl[(\mathfrak Ju)_jv_j-u_j(\mathfrak Jv)_j\bigr]=\sum_{j=0}^n\bigl[A_j(u_{j+1}v_j-u_jv_{j+1})-A_{j-1}(u_jv_{j-1}-u_{j-1}v_j)\bigr]=-\mathfrak W_n(u,v).\tag{10}$$
$u,v,\mathfrak Ju,\mathfrak Jv\in\ell^2$ 时左端绝对收敛。(ii) 由定理 C(b)（或 O3U 定理 B′(i)），$u=O(j^{-3/4})\in\ell^2$，$(\mathfrak Ju)_j=zu_j$（$j\ge1$），故 $\mathfrak Ju\in\ell^2$。由 (4)（$z_1=z$，$z_2=0$），$[u,\psi^{\rm s}]=w_*\mathcal A(u)$，$[u,\psi^{\rm c}]=-w_*\mathcal B(u)$。(iv)(iii) 若 $u\in\mathrm{Dom}(\mathfrak J_0)=\mathrm{Dom}(\mathfrak J_{\max}^*)$（$\mathfrak J_0$ 闭），则对 $v\in\mathrm{Dom}(\mathfrak J_{\max})$（共轭不变，$\mathfrak J$ 实），$\langle\mathfrak J_0u,\bar v\rangle=\langle u,\mathfrak J_{\max}\bar v\rangle$，即 $\sum(\mathfrak Ju)_jv_j=\sum u_j(\mathfrak Jv)_j$，$[u,v]=0$，由反对称亦 $[v,u]=0$。由定理 B′(i)，$\mathrm{def}(\mathfrak J_0)=(1,1)$，故 $\dim\mathrm{Dom}(\mathfrak J_{\max})/\mathrm{Dom}(\mathfrak J_0)=2$（von Neumann，背景）。$[\psi^{\rm c},\psi^{\rm s}]=w_*\ne0$，故 $\psi^{\rm c},\psi^{\rm s}$ 模 $\mathrm{Dom}(\mathfrak J_0)$ 线性无关（若 $\alpha\psi^{\rm c}+\beta\psi^{\rm s}\in\mathrm{Dom}(\mathfrak J_0)$，分别与 $\psi^{\rm s}$、$\psi^{\rm c}$ 配对得 $\alpha w_*=0$、$-\beta w_*=0$），得直和分解。写 $u=u_0+\mathfrak a\psi^{\rm c}+\mathfrak b\psi^{\rm s}$，配对得 $\mathcal A(u)=\mathfrak a$、$\mathcal B(u)=\mathfrak b$；由双线性得 (iii)，核与满射随之。(v) $\psi^{\rm c},\psi^{\rm s}$ 实。(vi) 由 (10)，$\langle\mathfrak Ju,v\rangle-\langle u,\mathfrak Jv\rangle=\sum[(\mathfrak Ju)_j\bar v_j-u_j(\mathfrak J\bar v)_j]=-[u,\bar v]$，再用 (iii)(v)。(vii) $c^{(r)}_j=(-1)^jc_{2j+r}$，O1 的 $E^{(r)}_j=-A_j$，代入 O1 推论 D 的 $\mathcal W^{(r)}_n(c,d)=E^{(r)}_n(c_{n+1}\bar d_n-c_n\bar d_{n+1})$（链坐标）即得。$\square$

## 5. 自伴延拓

**定理 D2.** 设 (L)，每条链固定一张可容许图卡（或渐近相位），$(\mathcal A^{(r)},\mathcal B^{(r)})$ 如 (8)。对 $u\in\mathrm{Dom}(T_{\max})$ 记 $\mathbf a(u):=(\mathcal A^{(0)}(u^{(0)}),\mathcal A^{(1)}(u^{(1)}))$、$\mathbf b(u):=(\mathcal B^{(0)}(u^{(0)}),\mathcal B^{(1)}(u^{(1)}))\in\mathbb C^2$，$\langle x,y\rangle:=x_1\bar y_1+x_2\bar y_2$。

(i) $\langle T_{\max}u,v\rangle-\langle u,T_{\max}v\rangle=w_*\bigl(\langle\mathbf b(u),\mathbf a(v)\rangle-\langle\mathbf a(u),\mathbf b(v)\rangle\bigr)$；$(\mathbf a,\mathbf b):\mathrm{Dom}(T_{\max})\to\mathbb C^4$ 满射，核为 $\mathrm{Dom}(T_0)$。

(ii) 对 $\mathsf U\in U(2)$，$T_{\mathsf U}:=T_{\max}|\{u:\mathbf b(u)-i\mathbf a(u)=\mathsf U(\mathbf b(u)+i\mathbf a(u))\}$ 是自伴算子；$\mathsf U\mapsto T_{\mathsf U}$ 是 $U(2)$ 到 $T_0$ 的自伴延拓全体的双射。

(iii) $T_{\mathsf U}$ 与 $\Gamma$ 交换（$\Gamma\mathrm{Dom}(T_{\mathsf U})\subset\mathrm{Dom}(T_{\mathsf U})$）当且仅当 $\mathsf U$ 为对角阵；此时唯一地 $\mathsf U=\mathrm{diag}(-e^{2i\theta_0},-e^{2i\theta_1})$，$(\theta_0,\theta_1)\in(\mathbb R/\pi\mathbb Z)^2$，$T_{\mathsf U}$ 在 $U_0\oplus U_1$ 下等于 $T^{(0)}_{\theta_0}\oplus T^{(1)}_{\theta_1}$，其中
$$\mathrm{Dom}(T^{(r)}_\theta):=\{u\in\mathrm{Dom}(\mathfrak J^{(r)}_{\max}):\ \mathcal A(u)\sin\theta-\mathcal B(u)\cos\theta=0\}=\{u:\ [u,\psi_\theta]=0\},\qquad \psi_\theta:=\cos\theta\,\psi^{\rm c}+\sin\theta\,\psi^{\rm s},\tag{11}$$
$T^{(r)}_\theta:=\mathfrak J^{(r)}_{\max}|\mathrm{Dom}(T^{(r)}_\theta)$。

(iv) 对每个 $\theta$，$T^{(r)}_\theta$ 的预解是 Hilbert–Schmidt 算子；谱由本征值组成；$\mu\in\mathbb R$ 是本征值当且仅当 $\mathcal A(P(\mu))\sin\theta-\mathcal B(P(\mu))\cos\theta=0$，此时本征空间为 $\mathbb CP(\mu)$。$(\mathcal A,\mathcal B)(P(\mu))\in\mathbb R^2\setminus\{0\}$，故每个 $\mu\in\mathbb R$ 恰是一个 $T^{(r)}_\theta$（$\theta\in\mathbb R/\pi\mathbb Z$）的本征值。

*证明。* (i) 由链分解与 (9) 相加；满射与核由命题 D1(iv)。

(ii) 记 $x=(\mathbf a,\mathbf b)\in\mathbb C^4$，$\omega(x,x'):=w_*(\langle\mathbf b,\mathbf a'\rangle-\langle\mathbf a,\mathbf b'\rangle)$，非退化斜 Hermite 型。第 1 步（自伴延拓与 Lagrange 子空间）：设 $T$ 自伴且 $T_0\subset T$，则 $T=T^*\subset T_0^*=T_{\max}$。令 $\mathcal L:=(\mathbf a,\mathbf b)(\mathrm{Dom}\,T)$。由 (i)，$\omega|_{\mathcal L\times\mathcal L}=0$；$\mathrm{Dom}\,T\supset\mathrm{Dom}\,T_0=\ker(\mathbf a,\mathbf b)$，故 $\mathrm{Dom}\,T=(\mathbf a,\mathbf b)^{-1}(\mathcal L)$；又 $\mathrm{Dom}\,T=\mathrm{Dom}\,T^*=\{v\in\mathrm{Dom}\,T_{\max}:\langle T_{\max}u,v\rangle=\langle u,T_{\max}v\rangle\ \forall u\in\mathrm{Dom}\,T\}=(\mathbf a,\mathbf b)^{-1}(\mathcal L^\omega)$（$\mathcal L^\omega$ 为 $\omega$ 正交补），由满射 $\mathcal L=\mathcal L^\omega$，$\dim\mathcal L=2$。反之若 $\mathcal L=\mathcal L^\omega$，$T_{\mathcal L}:=T_{\max}|(\mathbf a,\mathbf b)^{-1}(\mathcal L)$ 满足 $T_0\subset T_{\mathcal L}$，$T_{\mathcal L}^*\subset T_0^*=T_{\max}$，且 $v\in\mathrm{Dom}\,T_{\mathcal L}^*$ 当且仅当 $v\in\mathrm{Dom}\,T_{\max}$ 且 $(\mathbf a,\mathbf b)v\in\mathcal L^\omega=\mathcal L$，故 $T^*_{\mathcal L}=T_{\mathcal L}$。第 2 步（Lagrange 子空间与 $U(2)$）：令 $\mathbf p:=\mathbf b+i\mathbf a$，$\mathbf q:=\mathbf b-i\mathbf a$，直接计算 $\langle\mathbf p,\mathbf p'\rangle-\langle\mathbf q,\mathbf q'\rangle=-2i\,\omega(x,x')/w_*$（§9 [S7]）。若 $\mathcal L$ 二维且迷向，则 $\langle\mathbf q,\mathbf q'\rangle=\langle\mathbf p,\mathbf p'\rangle$ 在 $\mathcal L$ 上成立；$\mathbf p=0$ 推出 $\mathbf q=0$，从而 $\mathbf a=\mathbf b=0$，故 $x\mapsto\mathbf p$ 在 $\mathcal L$ 上单射、像为 $\mathbb C^2$，$\mathbf q=\mathsf U\mathbf p$ 定义酉的 $\mathsf U$。反之对 $\mathsf U\in U(2)$，$\mathcal L_{\mathsf U}:=\{x:\mathbf q=\mathsf U\mathbf p\}$ 二维（$(\mathbf a,\mathbf b)\mapsto(\mathbf p,\mathbf q)$ 是 $\mathbb C^4$ 的线性双射）且迷向；不同 $\mathsf U$ 给出不同 $\mathcal L_{\mathsf U}$。

(iii) $\Gamma$ 在 $\ell^2_r$ 上作用为 $(-1)^r$，故 $(\mathbf a,\mathbf b)(\Gamma u)=(J\mathbf a(u),J\mathbf b(u))$，$J=\mathrm{diag}(1,-1)$，$(\mathbf p,\mathbf q)\mapsto(J\mathbf p,J\mathbf q)$。$T_{\max}$ 与 $\Gamma$ 交换，故 $T_{\mathsf U}$ 与 $\Gamma$ 交换当且仅当 $\mathcal L_{\mathsf U}$ 在 $(\mathbf p,\mathbf q)\mapsto(J\mathbf p,J\mathbf q)$ 下不变，当且仅当 $J\mathsf UJ=\mathsf U$，即 $\mathsf U$ 对角。对角时 $\mathsf U=\mathrm{diag}(u_0,u_1)$，$|u_r|=1$，唯一地写 $u_r=-e^{2i\theta_r}$。$(\mathcal A,\mathcal B)=(\cos\theta,\sin\theta)$ 时 $(\mathcal B-i\mathcal A)/(\mathcal B+i\mathcal A)=(-ie^{i\theta})/(ie^{-i\theta})=-e^{2i\theta}$，故链 $r$ 上的条件为 $(\mathcal A,\mathcal B)(u)\in\mathbb C(\cos\theta_r,\sin\theta_r)$，即 (11) 的第一式；由命题 D1(iii)，$[u,\psi_\theta]=w_*(\mathcal A(u)\sin\theta-\mathcal B(u)\cos\theta)$，得第二式。

(iv) 固定 $\theta$ 与 $z\notin\mathbb R$。令 $\phi:=P(z)$，$\psi:=$ $z$ 处满足 $(\mathcal A,\mathcal B)(\psi)=(\cos\theta,\sin\theta)$ 的解（定理 C(b) 的双射与命题 D1(ii)）。常数 Wronski 量 $\mathrm W:=\mathfrak W_n(\phi,\psi)=[\phi,\psi]=w_*(\mathcal A(\phi)\sin\theta-\mathcal B(\phi)\cos\theta)$。若 $\mathrm W=0$，则 $\phi\in\mathrm{Dom}\,T^{(r)}_\theta$ 且 $\mathfrak J\phi=z\phi$（含第 $0$ 行），自伴算子有非实本征值，矛盾；故 $\mathrm W\ne0$。令 $G(j,k):=\phi_{\min(j,k)}\psi_{\max(j,k)}/\mathrm W$。由 $\phi,\psi\in\ell^2$，$\sum_{j,k}|G(j,k)|^2\le2\|\phi\|^2\|\psi\|^2/|\mathrm W|^2$，$G$ 是 Hilbert–Schmidt 算子。对 $f\in\ell^2$，$g:=Gf$，$g_j=(\psi_j\mathfrak a_j+\phi_j\mathfrak b_j)/\mathrm W$，$\mathfrak a_j:=\sum_{k\le j}\phi_kf_k$，$\mathfrak b_j:=\sum_{k>j}\psi_kf_k$。用 $\mathfrak a_{j-1}=\mathfrak a_j-\phi_jf_j$、$\mathfrak b_{j-1}=\mathfrak b_j+\psi_jf_j$ 与 $\psi_{j+1}\mathfrak a_{j+1}+\phi_{j+1}\mathfrak b_{j+1}=\psi_{j+1}\mathfrak a_j+\phi_{j+1}\mathfrak b_j$，第 $j\ge1$ 行给 $\mathrm W[(\mathfrak J-z)g]_j=\mathfrak a_j[(\mathfrak J-z)\psi]_j+\mathfrak b_j[(\mathfrak J-z)\phi]_j+f_j\mathfrak W_{j-1}(\phi,\psi)=f_j\mathrm W$；第 $0$ 行给 $\mathrm W[(\mathfrak J-z)g]_0=\mathfrak a_0((B_0-z)\psi_0+A_0\psi_1)=f_0\mathrm W$（$\phi_0=1$，$\phi$ 满足第 $0$ 行，$\mathrm W=A_0\psi_1+(B_0-z)\psi_0$）（§9 [S8]）。故 $\mathfrak Jg=zg+f\in\ell^2$，$g\in\mathrm{Dom}\,\mathfrak J_{\max}$。边界值：令 $\mathfrak a_\infty:=\sum_k\phi_kf_k$，$g=(\mathfrak a_\infty/\mathrm W)\psi+h$，$h_j=\alpha_j\psi_j+\beta_j\phi_j$，$\alpha_j:=(\mathfrak a_j-\mathfrak a_\infty)/\mathrm W\to0$，$\beta_j:=\mathfrak b_j/\mathrm W\to0$。因 $(\alpha_{j+1}-\alpha_j)\psi_{j+1}+(\beta_{j+1}-\beta_j)\phi_{j+1}=0$，有 $\mathfrak W_n(h,s)=\alpha_n\mathfrak W_n(\psi,s)+\beta_n\mathfrak W_n(\phi,s)$；对 $s\in\{\psi^{\rm c},\psi^{\rm s}\}$，$\mathfrak W_n(\psi,s)$、$\mathfrak W_n(\phi,s)$ 收敛（命题 D1(i)），故 $[h,s]=0$，$(\mathcal A,\mathcal B)(g)=(\mathfrak a_\infty/\mathrm W)(\cos\theta,\sin\theta)$，$g\in\mathrm{Dom}\,T^{(r)}_\theta$。于是 $(T^{(r)}_\theta-z)Gf=f$；$T^{(r)}_\theta-z$ 单射，故 $(T^{(r)}_\theta-z)^{-1}=G$。紧预解推出谱为离散的本征值。若 $T^{(r)}_\theta u=\mu u$，则 $\mathfrak Ju=\mu u$ 各行成立（含第 $0$ 行），由第 $0$ 行与递推 $u=u_0P(\mu)$，$u_0\ne0$；反之 $P(\mu)\in\ell^2$ 且 $\mathfrak JP(\mu)=\mu P(\mu)$，故 $\mu$ 是本征值当且仅当 $P(\mu)\in\mathrm{Dom}\,T^{(r)}_\theta$，即 (11)。$(\mathcal A,\mathcal B)(P(\mu))$ 实（定理 C(b)）且非零（否则 $P(\mu)\in\mathrm{Dom}\,\mathfrak J_0$，与 $[P(\mu),Q(\mu)]=\lim\mathfrak W_n(P(\mu),Q(\mu))=1$（定理 C(b) 第 3 步的说明）矛盾），故恰有一个 $\theta\in\mathbb R/\pi\mathbb Z$ 使 (11) 成立。$\square$

**注 5.1（边界三元组）.** (i) 说明 $(\mathbb C^2,\ \Gamma_0:=\sqrt{w_*}\,\mathbf a,\ \Gamma_1:=\sqrt{w_*}\,\mathbf b)$ 是 $T_{\max}$ 的边界三元组：$\langle T_{\max}u,v\rangle-\langle u,T_{\max}v\rangle=\langle\Gamma_1u,\Gamma_0v\rangle-\langle\Gamma_0u,\Gamma_1v\rangle$；(ii) 即自伴延拓与 $\mathbb C^2$ 中自伴线性关系（等价地 $U(2)$）的标准对应，此处自含证明。

**注 5.2（标架图卡；不需 Levinson 渐近）.** 命题 D1 的 (i)(iii)–(vi) 与定理 D2 的证明只用到：每条链亏指数 $(1,1)$，以及 $z=0$ 处两个 Wronski 量非零的实解。以 $P(0)$、$Q(0)$ 为标架，$(\mathcal A_F,\mathcal B_F)(u):=([u,Q(0)],-[u,P(0)])$ 满足 $[u,v]=\mathcal A_F(u)\mathcal B_F(v)-\mathcal B_F(u)\mathcal A_F(v)$（$w_*$ 换为 $1$）；定理 D2(iv) 中所需的「$z$ 处解在边界映射下为双射」改由下述论证给出：极限圆链在一切 $z$ 处的解都属于 $\ell^2$（O2 引理 7.1），若 $z$ 处的非零解 $u$ 属于 $\mathrm{Dom}\,\mathfrak J_0$，取同一 $z$ 处与之 Wronski 量非零的解 $v$，则 $[u,v]=\mathfrak W(u,v)\ne0$，与 $[u,v]=0$ 矛盾。因此 (ii)–(iv) 在标架图卡下对一切极限圆链成立，特别对 O3U 定理 B′(i) 中 $c_*\eta<\frac14$ 的链与以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件的实际链（O3U 推论 8.1(a)）成立。标架图卡依赖标架的选取（彼此相差 $GL(2,\mathbb R)$），不带渐近意义；Levinson 图卡把它规范到相差 $SO(2)$（命题 D3）。A-WEAK-SONIN-PHASE 的 $t(c)=\lim[c,v]_n/[c,w]_n$ 正是某个标架图卡下的斜率。

**定义 5.3（渐近相位）.** 固定链 $r$。实数列 $\Theta'$ 称为链 $r$ 的渐近相位，若 $\Theta'_n\to+\infty$、$\Theta'_{n+1}-\Theta'_n\to0$，并且对每个 $z\in\mathbb C$ 与 $z$ 处的每个解 $u$，存在 $(\mathcal A',\mathcal B')(u)\in\mathbb C^2$ 使 $u_n=n^{-3/4}(\mathcal A'\cos\Theta'_n+\mathcal B'\sin\Theta'_n)+o(n^{-3/4})$。（系数由定理 C(b) 第 4 步的稠密性论证唯一确定，从而对 $u$ 线性。）

**命题 D3.** 设 (L)。

(a) 任一可容许图卡的 $\Theta$ 是渐近相位。若 $\Theta$ 是渐近相位、$c\in\mathbb R$、$\Theta'_n-\Theta_n\to c$，则 $\Theta'$ 是渐近相位，系数为 $R_c(\mathcal A,\mathcal B)$，$R_c$ 为转角 $c$ 的旋转。

(b) 若 $\Theta$、$\Theta'$ 都是渐近相位，则存在 $c\in\mathbb R$ 使 $\Theta'_n-\Theta_n\to c$，且对一切解 $(\mathcal A',\mathcal B')=R_c(\mathcal A,\mathcal B)$。

(c) 用任一渐近相位代替图卡相位，定理 C(b)(c)、命题 D1、定理 D2 都成立（同一个 $w_*$），且 $T^{(r)}_\theta[\Theta]=T^{(r)}_{\theta+c}[\Theta']$。于是对任一与 $\Gamma$ 交换的自伴延拓 $T$ 与任一 $(\vartheta_0,\vartheta_1)\in(\mathbb R/\pi\mathbb Z)^2$，存在一对渐近相位使 $T$ 的参数为 $(\vartheta_0,\vartheta_1)$：仅凭定理 C 产生的渐近数据（相位只定到常数、振幅归一、$w_*$）不能挑出任何一个自伴延拓。

(d) 阿基米德 σ 链上 $\Theta^{\rm can}_n:=\sqrt{\kappa n}=4\lambda\sqrt{\pi n}$ 是渐近相位（引理 3.4 与 (a)），称为规范相位；相应的边界值与参数记作 $(\mathcal A^{\rm can},\mathcal B^{\rm can})$、$\theta^{\rm can}$。

(e) $T_0^{(r)}$ 不下有界；阿基米德 σ 链上 $T_0^{(r)}$ 亦不上有界。本文件不使用 Friedrichs 延拓。

*证明。* (a) 前半为定理 C(b)。后半：$\cos\Theta'_n=\cos(\Theta_n+c)+o(1)$ 等，故 $\mathcal A\cos\Theta_n+\mathcal B\sin\Theta_n=(\mathcal A\cos c-\mathcal B\sin c)\cos\Theta'_n+(\mathcal A\sin c+\mathcal B\cos c)\sin\Theta'_n+o(1)$。

(b) 取 $z=0$ 与实解 $u$、$v$ 使 $(\mathcal A,\mathcal B)(u)=(1,0)$、$(\mathcal A,\mathcal B)(v)=(0,1)$。$f:=u+iv$ 满足 $n^{3/4}f_n=e^{i\Theta_n}+o(1)$。按 $\Theta'$，$n^{3/4}f_n=\alpha e^{i\Theta'_n}+\beta e^{-i\Theta'_n}+o(1)$，$\alpha:=(\mathcal A'_f-i\mathcal B'_f)/2$，$\beta:=(\mathcal A'_f+i\mathcal B'_f)/2$。取模平方：$1=|\alpha|^2+|\beta|^2+2\mathrm{Re}(\alpha\bar\beta e^{2i\Theta'_n})+o(1)$。$\Theta'_n\to+\infty$ 且增量趋于 $0$，故 $e^{2i\Theta'_n}$ 的极限点充满单位圆，于是 $\alpha\bar\beta=0$。若 $\alpha=0$，则 $|\beta|=1$，$e^{i(\Theta_n+\Theta'_n)}\to\beta$；$\psi_n:=\Theta_n+\Theta'_n$ 的增量趋于 $0$ 而 $e^{i\psi_n}$ 收敛，于是 $\psi_n$ 在 $\mathbb R$ 中收敛（大 $n$ 时 $\psi_n$ 到 $\arg\beta+2\pi\mathbb Z$ 的距离小于 $\frac\pi3$，步长小于 $\frac\pi3$，最近的格点终将不变），与 $\psi_n\to+\infty$ 矛盾。故 $\beta=0$、$|\alpha|=1$、$e^{i(\Theta_n-\Theta'_n)}\to\alpha$，同理 $\Theta'_n-\Theta_n$ 在 $\mathbb R$ 中收敛到某个 $c$。由 (a) 与系数的唯一性得 $(\mathcal A',\mathcal B')=R_c(\mathcal A,\mathcal B)$。

(c) 定理 C(b)(c)、命题 D1、定理 D2 的证明只用了 (3) 型渐近、系数映射的双射性与 (4)；$R_c$ 保持双射性与行列式，故 (4) 以同一 $w_*$ 成立。若 $(\mathcal A,\mathcal B)=\rho(\cos\varphi,\sin\varphi)$（复系数时按线性），则 $\mathcal A'\sin(\theta+c)-\mathcal B'\cos(\theta+c)=\rho\sin(\theta-\varphi)=\mathcal A\sin\theta-\mathcal B\cos\theta$，故 $T_\theta[\Theta]=T_{\theta+c}[\Theta']$。给定 $T=T^{(0)}_{\theta_0}\oplus T^{(1)}_{\theta_1}[\Theta]$ 与目标值，取 $\Theta'^{(r)}:=\Theta^{(r)}+(\vartheta_r-\theta_r)$。

(d) 由 (7)，$\sqrt{\kappa n}-\Theta_n\to-\Theta_\infty$，用 (a)。

(e) $\langle\mathfrak Je_j,e_j\rangle=B_j=\rho^2m_j+c-a_{m_j}^2-a_{m_j-1}^2$；由 (H2′)–(H4′)，$a_m=m+O(\sqrt m)$，故 $B_j=-8j^2+O(j^{3/2})\to-\infty$。阿基米德链：取非零 $\psi\in C_c^\infty((-1,1))$，大 $j_0$，$L:=\lfloor j_0^{3/4}\rfloor$，$u_j:=\psi((j-j_0)/L)$（实，支撑远离 $0$）。由 $(\mathfrak Ju)_j=A_j\Delta u_j-A_{j-1}\Delta u_{j-1}+Q_ju_j$（O2 (6)）与分部求和，$\langle\mathfrak Ju,u\rangle=\sum_jQ_ju_j^2-\sum_jA_j(\Delta u_j)^2$；$Q_j=\kappa j+O(1)$，$A_j\le5j^2$，故 $\sum_jQ_ju_j^2\ge(\kappa(j_0-L)-C)\|u\|^2$，$\sum_jA_j(\Delta u_j)^2\le5(j_0+L+1)^2(\|\psi'\|_\infty/L)^2(2L+2)=O(j_0^{5/4})$，而 $\|u\|^2\ge c_\psi L$（Riemann 和），于是 $\langle\mathfrak Ju,u\rangle/\|u\|^2\ge\kappa j_0-O(j_0^{3/4})\to+\infty$。$\square$

**引理 D4（由一个向量选延拓）.** 设 (L)，$b\in\mathrm{Dom}(T_{\max})$，对 $r=0,1$：$b^{(r)}\notin\mathrm{Dom}(\mathfrak J^{(r)}_0)$ 且 $\langle\mathfrak J_{\max}b^{(r)},b^{(r)}\rangle\in\mathbb R$。则 $(\mathcal A,\mathcal B)(b^{(r)})\in\mathbb C^\times(\cos\theta_r,\sin\theta_r)$，$\theta_r\in\mathbb R/\pi\mathbb Z$ 唯一；$T_{[b]}:=T^{(0)}_{\theta_0}\oplus T^{(1)}_{\theta_1}$（经 $U_0\oplus U_1$）是唯一一个与 $\Gamma$ 交换且定义域含 $b$ 的自伴延拓；$\mathrm{Dom}\,T_{[b]}=\mathrm{Dom}\,T_0\dotplus\mathrm{span}\{b|_{\ell^2_0},b|_{\ell^2_1}\}$；且 $\mathrm{Dom}\,T^{(r)}_{\theta_r}=\{u:[u,\overline{b^{(r)}}]=0\}$。

*证明。* 由 (9)，$0=⟦b^{(r)},b^{(r)}⟧=w_*\cdot2i\,\mathrm{Im}(\mathcal B\bar{\mathcal A})$，即 $\mathcal B\bar{\mathcal A}\in\mathbb R$，故 $(\mathcal A,\mathcal B)(b^{(r)})\in\mathbb C\cdot\mathbb R^2$；非零由命题 D1(iv)。若 $T$ 自伴、与 $\Gamma$ 交换且 $b\in\mathrm{Dom}\,T$，则 $\Gamma b\in\mathrm{Dom}\,T$，$b|_{\ell^2_r}=(b\pm\Gamma b)/2\in\mathrm{Dom}\,T$，由定理 D2(iii)，$T=T^{(0)}_{\theta'_0}\oplus T^{(1)}_{\theta'_1}$ 且 $(\mathcal A,\mathcal B)(b^{(r)})\in\mathbb C(\cos\theta'_r,\sin\theta'_r)$，故 $\theta'_r=\theta_r$。反之 $T_{[b]}$ 的定义域含 $b$。定义域：$\mathrm{Dom}\,T^{(r)}_\theta$ 在 $\mathrm{Dom}\,\mathfrak J_0$ 上余维为 $1$ 且含 $b^{(r)}\notin\mathrm{Dom}\,\mathfrak J_0$。最后，写 $(\mathcal A,\mathcal B)(b^{(r)})=\zeta(\cos\theta_r,\sin\theta_r)$，由命题 D1(iii)(v)，$[u,\overline{b^{(r)}}]=w_*\bar\zeta(\mathcal A(u)\sin\theta_r-\mathcal B(u)\cos\theta_r)$。$\square$

## 6. $\mathcal P=\varnothing$、$\sigma=\frac12$：$W_{sa}$ 的边界参数

记号说明：本文件的 $b^{(r)}:=U_r(b|_{\ell^2_r})=((-1)^jb_{2j+r})_j$（§1.1 的约定），与 O1 的 $b^{(r)}=b|_{\ell^2_r}$（链坐标中为 $(b_{2j+r})_j$）相差因子 $(-1)^j$；下文 (i) 的公式只在本文件的记号下成立。

**定理 E.** 设 $a=\alpha(\frac12)$（O1 的对象），$\lambda>0$，$b=V^*\mathbf 1_I$ 为 O1 (8) 的向量，$\kappa_m$ 如 O1 (8)，$\kappa^{(r)}_j:=\kappa_{2j+r}\in\mathbb R$。在任一渐近相位下：

(i) $b^{(r)}=(-i)^r\kappa^{(r)}$；$(\mathcal A,\mathcal B)(\kappa^{(r)})\in\mathbb R^2\setminus\{0\}$；记其方向角为 $\theta^{sa}_r\in\mathbb R/\pi\mathbb Z$。

(ii) O1 的 $T_{sa}=V^*W_{sa}^+V$ 等于 $T_{[b]}=T^{(0)}_{\theta^{sa}_0}\oplus T^{(1)}_{\theta^{sa}_1}$；在定理 D2(ii) 的参数化中对应 $\mathsf U^{sa}=\mathrm{diag}(-e^{2i\theta^{sa}_0},-e^{2i\theta^{sa}_1})$。

(iii) $\mu\in\mathbb R$ 是 $T_{sa}$ 在链 $r$ 上（即 $W_{sa}$ 在 $\mathcal F=(-1)^r$ 的偶子扇区上）的本征值，当且仅当存在 $\rho\in\mathbb R\setminus\{0\}$ 使 $P^{(r)}(\mu)_n=\rho n^{-3/4}\cos(\Theta_n-\theta^{sa}_r)+o(n^{-3/4})$，当且仅当 $\lim_n\mathfrak W_n(P^{(r)}(\mu),\kappa^{(r)})=0$；各链上本征值单重，$(T_{sa}-z)^{-1}$ 是 Hilbert–Schmidt 算子。

(iv) 换渐近相位 $\Theta\to\Theta'$（$\Theta'-\Theta\to c$）时 $\theta^{sa}_r\to\theta^{sa}_r+c$。

*证明。* (i) O1 (8)：$b_m=(-i)^m\kappa_m$，故 $b^{(r)}_j=(-1)^jb_{2j+r}=(-1)^j(-i)^{2j+r}\kappa_{2j+r}=(-i)^r\kappa^{(r)}_j$。由 O1 定理 C（§4.5 第 4 步），$b|_{\ell^2_r}\notin\mathrm{Dom}\,T_0$，故 $(\mathcal A,\mathcal B)(\kappa^{(r)})\ne0$；$\kappa^{(r)}$、$\psi^{\rm c}$、$\psi^{\rm s}$ 都实，故它为实向量。(ii) $\langle\mathfrak J_{\max}b^{(r)},b^{(r)}\rangle=\langle\mathfrak J_{\max}\kappa^{(r)},\kappa^{(r)}\rangle\in\mathbb R$；O1 (9) 给 $\mathrm{Dom}\,T_{sa}=\mathrm{Dom}\,T_0\dotplus\mathrm{span}\{b|_{\ell^2_0},b|_{\ell^2_1}\}$，与引理 D4 的 $\mathrm{Dom}\,T_{[b]}$ 相同，二者都是 $T_{\max}$ 的限制，故相等；$(\mathcal A,\mathcal B)(b^{(r)})=(-i)^r(\mathcal A,\mathcal B)(\kappa^{(r)})$ 的方向角为 $\theta^{sa}_r$。(iii) 由定理 D2(iv) 与 (3)；由命题 D1(iii)，$[P^{(r)}(\mu),\kappa^{(r)}]=w_*(\mathcal A(P)\mathcal B(\kappa)-\mathcal B(P)\mathcal A(\kappa))$，为零当且仅当二者平行。(iv) 命题 D3(c)。$\square$

**注 6.1（与已有记录的关系）.** (a) O1 推论 D 的边界条件 $\lim\mathcal W(c,b|_{\ell^2_r})=0$（O1 的 $b^{(r)}$）由命题 D1(vii) 即 $[c^{(r)},\overline{b^{(r)}}]=0$（本文件的 $b^{(r)}=U_r(b|_{\ell^2_r})$），与引理 D4 的最后一式一致；定理 E 把它放进 $U(2)$ 参数化，并给出参数的渐近意义。O1 定理 C 中的 von Neumann 参数（相对于亏向量的固定归一化）与这里的 $\theta^{sa}_r$ 是同一延拓在两种坐标下的读数，二者由一个分式线性变换相联系，本文件不计算前者。(b) A-CM22-EIGVEC-IS-POLYSOL（THM）：$W_{sa}$ 的本征向量逐链为多项式解，与 (iii) 一致。CM22-T1.6：负本征值单重；来自 $P_\lambda W_{sa}$ 的 prolate 本征函数及其 Fourier 像的正本征值重数为 2，其中偶的 prolate 本征函数 $\psi$ 给出的二维本征空间 $\mathrm{span}\{\psi,\mathcal F\psi\}$ 在偶扇区分裂为 $\psi\pm\mathcal F\psi$，即两条链上各一维，奇的属于奇扇区；与 (iii) 的「每链单重」相容（该记录不断言每个正本征值都属此类）。(c) A-CHAIN-BOUNDARY-PHASE（`NUM`）断言 $4\lambda\sqrt{\pi M}$ 规范下多项式解的 Prüfer 相位常数在本征值处 $\equiv\frac\pi2$，其 note 说证明需要「CM22 延拓的极限圆边界型在链的 Prüfer 相位中的表达」加 UNVER-DISCRETE-WKB-ERROR。定理 E(iii) 以图卡相位或任一渐近相位（与 $z$ 无关，而非 Prüfer 相位）给出该边界型表达的严格形式，不需 WKB 误差界；「$\frac\pi2$」这个值见猜想 6.2，两种相位规范的等同本文件未证。Prüfer（WKB）相位 $\Psi_M$ 与 $\Theta^{\rm can}$ 的关系不在本文件内。(d) S-HERMITE-DEFICIENCY concl (c) 在全空间说「与 $F$ 交换者为 $U(1)^4$，$W_{sa}$ 是还与 $P_\lambda$、$\hat P_\lambda$ 交换的那一个」；定理 D2(iii) 与定理 E 是偶扇区的对应：$U(1)^2$，$W_{sa}$ 的参数为 $(\theta^{sa}_0,\theta^{sa}_1)$。

**猜想 6.2（规范相位下的参数值；`NUM` 支持，不承重）.** 对一切 $\sigma>0$、$\lambda>0$、$r\in\{0,1\}$，在规范相位 $\Theta^{\rm can}$（命题 D3(d)）下，命题 F 的 $T_{sa}(\sigma)$ 的参数为
$$\theta^{\rm can}_r(\sigma)\equiv\frac{(2\sigma+1)\pi}4\pmod\pi,\qquad\bigl|(\mathcal A^{\rm can},\mathcal B^{\rm can})(\mathfrak k^{\sigma,(r)})\bigr|=\frac{\pi^{-3/4}\lambda^{\sigma-1/2}}{2\sqrt2}$$
（$\mathfrak k^{\sigma,(r)}$ 见 (15)）。$\sigma=\frac12$ 时 $\theta^{\rm can}_r=\frac\pi2$：$W_{sa}$ 的本征向量满足 $P^{(r)}(\mu)_n=\pm\rho n^{-3/4}\sin(4\lambda\sqrt{\pi n})+o(n^{-3/4})$（纯正弦），对两条链都成立；它与 A-CHAIN-BOUNDARY-PHASE 在 $4\lambda\sqrt{\pi M}$ 规范下的读数 $\Theta\equiv\frac\pi2$（偶链）数值一致，但两种规范的等同未证，按 A-PR-ARCHIMEDEAN 命题 3 的 Prüfer 约定 $\rho\cos\Psi=u_m$（该记录的 $\Psi_M$ 即此相位），对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$（$\frac\pi2$ 对符号不敏感；一般 $\sigma$ 的值 $(2\sigma+1)\pi/4$ 若与 Prüfer 型读数比较须变号）。证据：§9 [Q][B]。启发：$\frac{(2\sigma+1)\pi}4=\frac{\sigma\pi}2+\frac\pi4$ 正是 $\mathcal H_\sigma\mathbf 1_{(0,\lambda]}(y)\propto y^{-\sigma}J_\sigma(2\pi\lambda y)\sim y^{-\sigma-1/2}\cos(2\pi\lambda y-\frac{\sigma\pi}2-\frac\pi4)$ 在 $y\to\infty$ 的相位（$\sigma=\frac12$ 时为 $\sin(2\pi\lambda y)/y$，即 CM22-(18) 的形状）；规范相位 $4\lambda\sqrt{\pi n}$ 对应 $x=2\sqrt{n/\pi}$ 处的 $2\pi\lambda x$。证明所缺：$\mathfrak k^\sigma_m$ 带差分控制的渐近（使 $\mathfrak W_n$ 中 $A_n\asymp n^2$ 放大的误差项可控），或一个把 $x\to\infty$ 的 ODE 相位传到 $n\to\infty$ 的链相位的转移定理。

## 7. $\mathcal P=\varnothing$、一切 $\sigma>0$：σ 族的明确选择

### 7.1 Laguerre 字典

记 $\mathfrak h_\sigma:=L^2((0,\infty),x^{2\sigma-1}dx)$，$\langle f,g\rangle_\sigma:=\int_0^\infty f\bar gx^{2\sigma-1}dx$，$\nu:=\sigma-1>-1$。以母函数
$$\sum_{m\ge0}L^{(\nu)}_m(u)\,t^m=(1-t)^{-\nu-1}\exp\Bigl(-\frac{ut}{1-t}\Bigr)\qquad(|t|<1)\tag{12}$$
定义 Laguerre 多项式（与 CLASSIC-MeixnerPollaczek 证明中所用者相同）。

**引理 7.1（Laguerre 字典）.** (a) $L^{(\nu)}_m(u)=\sum_{k=0}^m\binom{m+\nu}{m-k}\frac{(-u)^k}{k!}$，其中 $\binom{m+\nu}{m-k}:=\frac{\Gamma(m+\nu+1)}{\Gamma(m-k+1)\Gamma(k+\nu+1)}>0$；(audit_one) $(m+1)L_{m+1}=(2m+\nu+1-u)L_m-(m+\nu)L_{m-1}$；(audit_two) $uL_m'=mL_m-(m+\nu)L_{m-1}$；$uL_m''+(\nu+1-u)L_m'+mL_m=0$；$\int_0^\infty L_mL_ku^\nu e^{-u}du=\delta_{mk}\Gamma(m+\nu+1)/m!$。

(b) 多项式在 $L^2((0,\infty),u^\nu e^{-u}du)$ 中稠密；因而 $\{p(x^2)e^{-\pi x^2}\}$ 与 $\{p(x^2)e^{-\pi x^2/2}\}$（$p$ 遍历多项式）都在 $\mathfrak h_\sigma$ 中稠密。

(c) $\varphi^\sigma_m(x):=c_mL^{(\nu)}_m(2\pi x^2)e^{-\pi x^2}$，$c_m:=\bigl(4\pi(2\pi)^{\sigma-1}m!/\Gamma(m+\sigma)\bigr)^{1/2}$，构成 $\mathfrak h_\sigma$ 的规范正交基；$V_\sigma e_m:=(-i)^m\varphi^\sigma_m$ 定义酉算子 $V_\sigma:\ell^2\to\mathfrak h_\sigma$。

(d) 在 $(0,\infty)$ 上的 $C^2$ 函数上，令 $S_\sigma:=-i(x\partial_x+\sigma)$，$H_\sigma:=-x^{1-2\sigma}\partial_x(x^{2\sigma-1}\partial_x)+4\pi^2x^2$，
$$W^{\rm rad}_\sigma:=-x^{1-2\sigma}\partial_x\bigl(x^{2\sigma-1}(\lambda^2-x^2)\partial_x\bigr)+(2\pi\lambda)^2x^2 .\tag{13}$$
则 $(x\partial_x+\sigma)\varphi^\sigma_m=a_m\varphi^\sigma_{m+1}-a_{m-1}\varphi^\sigma_{m-1}$（$a_m=\sqrt{(m+1)(m+\sigma)}$，$a_{-1}:=0$），$H_\sigma\varphi^\sigma_m=4\pi(2m+\sigma)\varphi^\sigma_m$，$W^{\rm rad}_\sigma=\lambda^2H_\sigma-S_\sigma^2-\sigma^2$。

(e) 对 $e\in c_{00}$：$V_\sigma We=(W^{\rm rad}_\sigma+C'_\sigma)V_\sigma e$，$C'_\sigma:=c-4\pi\lambda^2\sigma+\sigma^2$；这里 $W=-J^2+\rho^2N+cI$，$J$ 的非对角元为 C-ARCH-JACOBI 的 $a_m$。

(f) $\sigma=\frac12$ 时，$\iota:L^2(\mathbb R)_+\to\mathfrak h_{1/2}$，$f\mapsto\sqrt2f|_{(0,\infty)}$ 为酉算子，$\iota h_{2m}=(-1)^m\varphi^{1/2}_m$，$\iota\circ V=V_{1/2}$（$V$ 为 O1 的酉算子），$W^{\rm rad}_{1/2}$ 是 O1 的 $W_\lambda$ 在偶函数上的表达式，$C'_{1/2}=0$。

*证明。* (a) 展开 (12) 得显式式。$G:=(1-t)^{-\nu-1}e^{-ut/(1-t)}$ 满足 $(1-t)^2\partial_tG=((\nu+1)(1-t)-u)G$，比较 $t^m$ 系数得 (audit_one)；$(1-t)t\partial_tG=(\nu+1)tG+u\partial_uG$ 给 (audit_two)；$(1-t)\partial_uG=-tG$ 给 $L_m'-L_{m-1}'=-L_{m-1}$，与 (audit_two) 求导后的式子联立消去 $L_{m-1}'$、$L_{m-1}$，得 Laguerre 方程。正交关系：$|s|,|t|<\frac13$ 时 $\int_0^\infty G(u,s)G(u,t)u^\nu e^{-u}du=\Gamma(\nu+1)(1-st)^{-\nu-1}=\sum_m\frac{\Gamma(m+\nu+1)}{m!}(st)^m$（用 $1+\frac s{1-s}+\frac t{1-t}=\frac{1-st}{(1-s)(1-t)}$；求和与积分可交换，因 $u\ge0$ 时 $|L_m(u)|\le L_m(-u)$，$\sum_m|t|^mL_m(-u)=(1-|t|)^{-\nu-1}e^{u|t|/(1-|t|)}$），比较系数。（§9 [S1] 对 $m\le7$ 作符号核对。）

(b) 测度 $\mu:=u^\nu e^{-u}du$（视为 $\mathbb R$ 上的测度）的矩为 $m_n=\Gamma(n+\nu+1)$，$m_{2n}^{1/(2n)}\le(2n+\nu+1)^{1+(\nu+1)/(2n)}\le Cn$，故 $\sum m_{2n}^{-1/(2n)}=\infty$；由 CLASSIC-CarlemanDeterminacy，$\mu$ 确定；由 CLASSIC-MRieszDensity，多项式在 $L^2(\mu)$ 中稠密。若 $f\in\mathfrak h_\sigma$ 与一切 $p(x^2)e^{-\pi x^2}$ 正交，作换元 $u=2\pi x^2$（$x^{2\sigma-1}dx=(2\pi)^{1-\sigma}(4\pi)^{-1}u^\nu du$），则 $g(u):=f(\sqrt{u/2\pi})e^{u/2}$ 满足 $\int|g|^2u^\nu e^{-u}du\propto\|f\|_\sigma^2<\infty$ 且与一切多项式正交，故 $g=0$，$f=0$。$e^{-\pi x^2/2}$ 的情形用 $u=\pi x^2$，同理。

(c) 由 (a) 的正交关系（换元 $u=2\pi x^2$）与 (b)。

(d) 记 $F_m:=L_m(2\pi x^2)e^{-\pi x^2}$，$y:=2\pi x^2$，$x\partial_x=2y\partial_y$。由 (audit_one)(audit_two)，$(x\partial_x+\sigma)F_m=[(m+1)L_{m+1}-(m+\nu)L_{m-1}]e^{-y/2}=(m+1)F_{m+1}-(m+\sigma-1)F_{m-1}$；归一化常数之比 $c_m/c_{m+1}=\sqrt{(m+\sigma)/(m+1)}$ 给出 $a_m$ 与 $a_{m-1}$。$H_\sigma$：记 $D_y:=y\partial_y$，则 $H_\sigma=\frac{2\pi}y(-4D_y^2-4\nu D_y)+2\pi y$，代入并用 Laguerre 方程得 $e^{y/2}H_\sigma(e^{-y/2}L_m)=4\pi(2m+\sigma)L_m$。$W^{\rm rad}$：$x^{1-2\sigma}\partial_x(x^{2\sigma+1}\partial_x)=x^2\partial_x^2+(2\sigma+1)x\partial_x=(x\partial_x+\sigma)^2-\sigma^2$，而 $W^{\rm rad}_\sigma=\lambda^2H_\sigma+x^{1-2\sigma}\partial_x(x^{2\sigma+1}\partial_x)$。（§9 [S2]–[S4] 符号核对。）

(e) 由 (d)：$S_\sigma V_\sigma e_m=-i(-i)^m(a_m\varphi_{m+1}-a_{m-1}\varphi_{m-1})=a_mV_\sigma e_{m+1}+a_{m-1}V_\sigma e_{m-1}=V_\sigma Je_m$（$-(-i)^{m+1}=(-i)^{m-1}$），$H_\sigma V_\sigma e_m=4\pi(2m+\sigma)V_\sigma e_m$；故 $(W^{\rm rad}_\sigma+C'_\sigma)V_\sigma e=V_\sigma\bigl(4\pi\lambda^2(2N+\sigma)-J^2-\sigma^2+C'_\sigma\bigr)e=V_\sigma(-J^2+\rho^2N+c)e$（$\rho^2=8\pi\lambda^2$）。

(f) $\iota$ 在偶函数上为酉算子。$\{\iota h_{2m}\}$ 与 $\{\varphi^{1/2}_m\}$ 都是 $\mathfrak h_{1/2}$ 的规范正交基，第 $m$ 个元素都形如「$x^2$ 的 $m$ 次实多项式乘 $e^{-\pi x^2}$」；按变量 $u=x^2$ 对测度 $e^{-2\pi u}u^{-1/2}du/2$ 应用 O1 §4.3 的相位唯一性引理，得 $\iota h_{2m}=\pm\varphi^{1/2}_m$；比较 $x^{2m}$ 系数的符号（$h_{2m}$ 为正，$L_m$ 的首项系数为 $(-1)^m/m!$）得 $(-1)^m$。于是 $\iota Ve_m=i^m\iota h_{2m}=(-i)^m\varphi^{1/2}_m=V_{1/2}e_m$。$\sigma=\frac12$ 时 $W^{\rm rad}_{1/2}=-\partial_x(\lambda^2-x^2)\partial_x+(2\pi\lambda)^2x^2$，$C'_{1/2}=c-2\pi\lambda^2+\frac14=0$。$\square$

### 7.2 Hankel 变换与 Γ

令 $j_\nu(t):=\sum_{n\ge0}(-1)^n(t/2)^{2n}/(n!\Gamma(n+\nu+1))$（整函数，偶；$j_\nu(t)=\mathring j_\nu(t^2)$，$\mathring j_\nu$ 整），对满足 $\int_0^\infty|f|(1+x)x^{2\sigma-1}dx<\infty$ 的 $f$ 令
$$\mathcal H_\sigma f(y):=2\pi^\sigma\int_0^\infty f(x)\,j_{\sigma-1}(2\pi xy)\,x^{2\sigma-1}dx .\tag{14}$$
（$\sigma=\frac12$ 时 $j_{-1/2}(t)=\cos t/\sqrt\pi$，$\mathcal H_{1/2}$ 是偶函数的 Fourier 变换。）

**引理 7.2.** (a) 对 $k=0,1,2$ 与 $t\in\mathbb R$，$|j_\nu^{(k)}(t)|\le C_k(1+|t|)$。

(b) $s>0$ 时 $\mathcal H_\sigma[e^{-\pi sx^2}](y)=s^{-\sigma}e^{-\pi y^2/s}$。

(c) $\mathcal H_\sigma\varphi^\sigma_m=(-1)^m\varphi^\sigma_m$。

(d) 设 $f\in\mathfrak h_\sigma\cap L^1(x^{2\sigma-1}dx)$ 在 $(0,\infty)$ 的某个紧子集外为零。则 $V_\sigma\Gamma V_\sigma^*f=\mathcal H_\sigma f$（a.e.），且 $\mathcal H_\sigma f(y)=\mathsf E(y^2)$，$\mathsf E$ 为整函数，$|(\mathcal H_\sigma f)^{(k)}(y)|\le C_k(1+y)$（$y\ge0$，$k\le2$）。

*证明。* (a) $\nu>-\frac12$ 时，用 Beta 积分 $\int_{-1}^1(1-s^2)^{\nu-1/2}s^{2n}ds=\Gamma(n+\frac12)\Gamma(\nu+\frac12)/\Gamma(n+\nu+1)$ 与 $\Gamma(n+\frac12)=(2n)!\sqrt\pi/(4^nn!)$ 逐项积分，得 $j_\nu(t)=(\sqrt\pi\,\Gamma(\nu+\frac12))^{-1}\int_{-1}^1(1-s^2)^{\nu-1/2}\cos(ts)\,ds$，故 $|j_\nu^{(k)}|\le1/\Gamma(\nu+1)$。$-1<\nu\le-\frac12$ 时，比较级数系数得 $j_\nu=(\nu+1)j_{\nu+1}+\frac t2j_{\nu+1}'$，而 $\nu+1>-\frac12$。（§9 [S6]。）

(b) $j_{\sigma-1}$ 的级数与 $\int_0^\infty e^{-\pi sx^2}x^{2n+2\sigma-1}dx=\Gamma(n+\sigma)/(2(\pi s)^{n+\sigma})$ 逐项积分（Tonelli：绝对值级数之和为 $e^{\pi y^2/s}/(2(\pi s)^\sigma)$），得 $2\pi^\sigma\sum_n\frac{(-1)^n(\pi y)^{2n}}{n!\Gamma(n+\sigma)}\frac{\Gamma(n+\sigma)}{2(\pi s)^{n+\sigma}}=s^{-\sigma}e^{-\pi y^2/s}$。（§9 [H]。）

(c) 由 (12)，$|t|<1$ 时 $e^{-\pi x^2}\sum_mt^mL_m(2\pi x^2)=(1-t)^{-\sigma}e^{-\pi s_tx^2}$，$s_t:=\frac{1+t}{1-t}$。$|t|<\frac13$ 时 $\sum_m|t|^m|L_m(2\pi x^2)|e^{-\pi x^2}\le(1-|t|)^{-\sigma}\exp\bigl(-\pi x^2\frac{1-3|t|}{1-|t|}\bigr)$，配合 (a) 的 $|j_{\sigma-1}(2\pi xy)|\le C(1+2\pi xy)$，可在 (14) 中逐项积分：$\sum_mt^m\mathcal H_\sigma[e^{-\pi x^2}L_m(2\pi x^2)](y)=(1-t)^{-\sigma}s_t^{-\sigma}e^{-\pi y^2/s_t}=(1+t)^{-\sigma}e^{-\pi y^2(1-t)/(1+t)}=e^{-\pi y^2}\sum_m(-t)^mL_m(2\pi y^2)$（(12) 取 $-t$）。比较 $t^m$ 系数。（§9 [H]。）

(d) 对 $g\in\mathrm{span}\{\varphi^\sigma_m\}$：$V_\sigma^*\varphi^\sigma_m=i^me_m$，故 $V_\sigma\Gamma V_\sigma^*\varphi^\sigma_m=(-1)^m\varphi^\sigma_m=\mathcal H_\sigma\varphi^\sigma_m$（(c)）；$V_\sigma\Gamma V_\sigma^*$ 自伴，故 $\langle V_\sigma\Gamma V_\sigma^*f,g\rangle_\sigma=\langle f,\mathcal H_\sigma g\rangle_\sigma$。由 (a) 与 Fubini（$|f(x)||g(y)|(1+xy)x^{2\sigma-1}y^{2\sigma-1}$ 可积），$\langle f,\mathcal H_\sigma g\rangle_\sigma=\int(\mathcal H_\sigma f)(y)\overline{g(y)}y^{2\sigma-1}dy$（核实且对称）。由 (a)，$|\mathcal H_\sigma f(y)|\le C(1+y)$，故 $h:=V_\sigma\Gamma V_\sigma^*f-\mathcal H_\sigma f$ 满足 $he^{-\pi y^2/2}\in\mathfrak h_\sigma$，且与一切 $p(y^2)e^{-\pi y^2/2}$ 正交；由引理 7.1(b)，$h=0$ a.e.。若 $f$ 的支撑含于 $(0,R]$，则 $\mathsf E(w):=2\pi^\sigma\sum_n\frac{(-1)^n(\pi^2w)^n}{n!\Gamma(n+\sigma)}\int f(x)x^{2n+2\sigma-1}dx$ 收敛（$|\int fx^{2n+2\sigma-1}|\le R^{2n}\int|f|x^{2\sigma-1}$），为整函数，且 $\mathcal H_\sigma f(y)=\mathsf E(y^2)$。导数界：在 (14) 中对 $y$ 求导（$\partial_y^k[j_\nu(2\pi xy)]=(2\pi x)^kj_\nu^{(k)}(2\pi xy)$，$x\le R$），用 (a)。$\square$

### 7.3 命题 F

**引理 7.3（分部积分）.** 记 $\mathsf p(x):=x^{2\sigma-1}(\lambda^2-x^2)$。设 $f\in\mathfrak h_\sigma$。

(a) 对每个 $m$，$\sum_kW_{mk}(V_\sigma^*f)_k=\langle f,(W^{\rm rad}_\sigma+C'_\sigma)V_\sigma e_m\rangle_\sigma$。

(b) 设 $f(x)=\mathsf F(x^2)$，$\mathsf F\in C^2([0,\infty))$，$|f|+|f'|+|f''|\le C(1+x)^K$。则 $\langle f,(W^{\rm rad}_\sigma+C'_\sigma)V_\sigma e_m\rangle_\sigma=\langle(W^{\rm rad}_\sigma+C'_\sigma)f,V_\sigma e_m\rangle_\sigma$（右端为绝对收敛积分，$W^{\rm rad}_\sigma f$ 按 (13) 逐点计算）。若 $g:=(W^{\rm rad}_\sigma+C'_\sigma)f\in\mathfrak h_\sigma$（例如 $f$ 有紧支撑），则 $V_\sigma^*f\in\mathrm{Dom}\,T_{\max}$ 且 $T_{\max}V_\sigma^*f=V_\sigma^*g$。若已知 $V_\sigma^*f\in\mathrm{Dom}\,T_{\max}$，则 $g\in\mathfrak h_\sigma$ 且同一公式成立。

*证明。* (a) $W$ 实对称、每行有限：$\sum_kW_{mk}\langle f,V_\sigma e_k\rangle_\sigma=\langle f,V_\sigma\sum_kW_{km}e_k\rangle_\sigma=\langle f,V_\sigma We_m\rangle_\sigma$，再用引理 7.1(e)。(b) 记 $\phi:=V_\sigma e_m$（$x^2$ 的多项式乘 $e^{-\pi x^2}$）。在 $[\epsilon,X]$ 上两次分部积分：$\int_\epsilon^Xf\,\overline{(-(\mathsf p\phi')')}dx=[-f\mathsf p\bar\phi'+f'\mathsf p\bar\phi]_\epsilon^X+\int_\epsilon^X(-(\mathsf pf')')\bar\phi\,dx$。$X\to\infty$：Gauss 衰减压过多项式增长；$\epsilon\to0$：$f'=2x\mathsf F'(x^2)=O(x)$，$\phi'=O(x)$，$\mathsf p=O(x^{2\sigma-1})$，边界项为 $O(\epsilon^{2\sigma})\to0$（$\sigma>0$）。所得被积函数 $(W^{\rm rad}_\sigma f)\bar\phi x^{2\sigma-1}$ 绝对可积：近 $0$ 处 $W^{\rm rad}_\sigma f=-(\lambda^2-x^2)f''-(2\sigma-1)(\lambda^2-x^2)f'/x+2xf'+(2\pi\lambda)^2x^2f$ 有界（$f'/x=2\mathsf F'(x^2)$），远处为多项式乘 Gauss。若 $g\in\mathfrak h_\sigma$，由 (a) 与上式，$T_{\max}$ 的形式作用给出 $V_\sigma^*g\in\ell^2$。若已知 $V_\sigma^*f\in\mathrm{Dom}\,T_{\max}$，则 $c_m:=\langle g,V_\sigma e_m\rangle_\sigma$ 平方可和；令 $G:=V_\sigma c\in\mathfrak h_\sigma$，则 $(G-g)e^{-\pi x^2/2}\in\mathfrak h_\sigma$（$g$ 多项式增长、近 $0$ 有界），且与一切 $p(x^2)e^{-\pi x^2/2}$ 正交；由引理 7.1(b)，$G=g$。$\square$

**命题 F.** 设 $\mathcal P=\varnothing$，$\sigma>0$，$\lambda>0$，$a=\alpha(\sigma)$。令 $\beta_\sigma:=\mathbf 1_{(0,\lambda]}\in\mathfrak h_\sigma$，$b_\sigma:=V_\sigma^*\beta_\sigma$，
$$(b_\sigma)_m=i^m\mathfrak k^\sigma_m,\qquad \mathfrak k^\sigma_m:=\int_0^\lambda\varphi^\sigma_m(x)\,x^{2\sigma-1}dx\in\mathbb R,\qquad b_\sigma^{(r)}=i^r\,\mathfrak k^{\sigma,(r)},\quad \mathfrak k^{\sigma,(r)}_j:=\mathfrak k^\sigma_{2j+r}.\tag{15}$$

(a) $b_\sigma\in\mathrm{Dom}\,T_{\max}$，$T_{\max}b_\sigma=V_\sigma^*((2\pi\lambda)^2x^2+C'_\sigma)\beta_\sigma$。

(b) 取 $0<\delta<\lambda/2$，$\chi\in C_c^\infty((\lambda-\delta,\lambda+\delta))$，$\chi\equiv1$ 于 $[\lambda-\frac\delta2,\lambda+\frac\delta2]$，$\zeta_\lambda:=\chi(x)\log|\lambda^2-x^2|$，$a_\sigma:=V_\sigma^*\zeta_\lambda$。则 $a_\sigma\in\mathrm{Dom}\,T_{\max}$，且 $⟦a_\sigma,b_\sigma⟧:=\langle T_{\max}a_\sigma,b_\sigma\rangle-\langle a_\sigma,T_{\max}b_\sigma\rangle=2\lambda^{2\sigma}$，$⟦a_\sigma,\Gamma b_\sigma⟧=0$，因而对 $r=0,1$，$⟦a_\sigma,b_\sigma|_{\ell^2_r}⟧=\lambda^{2\sigma}\ne0$，$b_\sigma|_{\ell^2_r}\notin\mathrm{Dom}\,T_0$。

(c) $T_{sa}(\sigma):=T_{[b_\sigma]}$（引理 D4）是 $T_0$ 的一个与 $\Gamma$ 交换的自伴延拓，$\mathrm{Dom}\,T_{sa}(\sigma)=\mathrm{Dom}\,T_0\dotplus\mathrm{span}\{b_\sigma|_{\ell^2_0},b_\sigma|_{\ell^2_1}\}$；它是唯一一个与 $\Gamma$ 交换且定义域含 $V_\sigma^*\mathbf 1_{(0,\lambda]}$ 的自伴延拓；参数 $\theta_r(\sigma)$ 为 $(\mathcal A,\mathcal B)(\mathfrak k^{\sigma,(r)})$ 的方向角；预解为 Hilbert–Schmidt 算子；$\mu$ 为链 $r$ 上的本征值当且仅当 $\lim_n\mathfrak W_n(P^{(r)}(\mu),\mathfrak k^{\sigma,(r)})=0$。

(d) $\sigma=\frac12$ 时 $b_{1/2}=b/\sqrt2$（$b$ 为 O1 的向量），$T_{sa}(\frac12)$ 即 O1 的 $T_{sa}=V^*W_{sa}^+V$。

(e) 未证：$\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的任何刻画（例如与 $V_\sigma^*\mathbf 1_{(0,\lambda]}V_\sigma$ 及其 Hankel 共轭交换的唯一性，即 CM22-T1.6(iii) 的类比），以及它与任何几何或半局部构造的对应（04-ROUTE-C 第 384 行：不预设辅助 $\sigma$ 变形具有 adelic 实现）。所以对 $\sigma\ne\frac12$，$T_{sa}(\sigma)$ 是一个明确指定、良定义的提议选择，不是一个被刻画的选择。

*证明。* (15)：$(b_\sigma)_m=\langle\beta_\sigma,(-i)^m\varphi_m\rangle_\sigma=i^m\mathfrak k^\sigma_m$；$b^{(r)}_{\sigma,j}=(-1)^ji^{2j+r}\mathfrak k^\sigma_{2j+r}=i^r\mathfrak k^{\sigma,(r)}_j$。

(a) 由引理 7.3(a)，$(T_{\max}b_\sigma)_m$ 的形式值为 $\langle\beta_\sigma,(W^{\rm rad}+C')\phi\rangle_\sigma$（$\phi:=V_\sigma e_m$）$=\int_0^\lambda\overline{(W^{\rm rad}+C')\phi}\,x^{2\sigma-1}dx$；$\int_0^\lambda-(\mathsf p\bar\phi')'dx=-[\mathsf p\bar\phi']_0^\lambda=0$（$\mathsf p(\lambda)=0$；$x\to0$ 时 $\mathsf p\bar\phi'=O(x^{2\sigma})$），故该值为 $\langle((2\pi\lambda)^2x^2+C')\beta_\sigma,\phi\rangle_\sigma$，是 $\mathfrak h_\sigma$ 中一个元素的系数，平方可和。

(b) 第 1 步（$a_\sigma\in\mathrm{Dom}\,T_{\max}$）。在 $(\lambda-\delta,\lambda)$ 与 $(\lambda,\lambda+\delta)$ 上分别对 $\langle\zeta_\lambda,(W^{\rm rad}+C')\phi\rangle_\sigma$ 作两次分部积分。在 $[\lambda-\frac\delta2,\lambda+\frac\delta2]$ 上 $\mathsf p\zeta_\lambda'=x^{2\sigma-1}(\lambda^2-x^2)\cdot\frac{-2x}{\lambda^2-x^2}=-2x^{2\sigma}$，跨过 $\lambda$ 连续；$\mathsf p\zeta_\lambda=O(|x-\lambda|\log|x-\lambda|)\to0$。故两侧在 $\lambda$ 处的边界项 $[-\zeta_\lambda\mathsf p\bar\phi'+\zeta_\lambda'\mathsf p\bar\phi]$ 相消（左侧上限给 $-2\lambda^{2\sigma}\bar\phi(\lambda)$，右侧下限给 $-(-2\lambda^{2\sigma}\bar\phi(\lambda))$），在 $\lambda\pm\delta$ 处 $\zeta_\lambda$ 为零。得 $\langle\zeta_\lambda,(W^{\rm rad}+C')\phi\rangle_\sigma=\langle g_\zeta,\phi\rangle_\sigma$，$g_\zeta:=-x^{1-2\sigma}(\mathsf p\zeta_\lambda')'+((2\pi\lambda)^2x^2+C')\zeta_\lambda$（$x\ne\lambda$ 处逐点计算）；在 $[\lambda-\frac\delta2,\lambda+\frac\delta2]$ 上 $-x^{1-2\sigma}(\mathsf p\zeta_\lambda')'=4\sigma$，故 $g_\zeta\in\mathfrak h_\sigma$（有界项加对数项，紧支撑）。由引理 7.3(a)，$a_\sigma\in\mathrm{Dom}\,T_{\max}$，$T_{\max}a_\sigma=V_\sigma^*g_\zeta$。

第 2 步。$⟦a_\sigma,b_\sigma⟧=\langle g_\zeta,\beta_\sigma\rangle_\sigma-\langle\zeta_\lambda,((2\pi\lambda)^2x^2+C')\beta_\sigma\rangle_\sigma=\int_{\lambda-\delta}^\lambda-(\mathsf p\zeta_\lambda')'dx=-\lim_{x\uparrow\lambda}\mathsf p\zeta_\lambda'(x)+\mathsf p\zeta_\lambda'(\lambda-\delta)=2\lambda^{2\sigma}$（所有函数实值；$\zeta_\lambda$ 在 $\lambda-\delta$ 附近为零；被积函数在 $\lambda$ 附近有界）。

第 3 步（$⟦a_\sigma,\Gamma b_\sigma⟧=0$）。$\Gamma$ 是与 $T_{\max}$ 交换的自伴酉算子，故 $⟦a_\sigma,\Gamma b_\sigma⟧=⟦\Gamma a_\sigma,b_\sigma⟧$。由引理 7.2(d)，$\Gamma a_\sigma=V_\sigma^*\eta$，$\eta:=V_\sigma\Gamma V_\sigma^*\zeta_\lambda=\mathcal H_\sigma\zeta_\lambda=\mathsf E(x^2)$，$\mathsf E$ 整，$|\eta^{(k)}|\le C(1+x)$（$k\le2$）。取 $\chi_1(x)=\mathfrak g(x^2)$，$\mathfrak g\in C^\infty$，$\chi_1\equiv1$ 于 $[0,\lambda+1]$，$\equiv0$ 于 $[\lambda+2,\infty)$；$\eta_1:=\chi_1\eta$，$\eta_2:=(1-\chi_1)\eta$。$\eta_1$ 是 $x^2$ 的光滑函数且有紧支撑，由引理 7.3(b)，$V_\sigma^*\eta_1\in\mathrm{Dom}\,T_{\max}$，$T_{\max}V_\sigma^*\eta_1=V_\sigma^*(W^{\rm rad}+C')\eta_1$，于是（$\eta_1$ 实）$⟦V_\sigma^*\eta_1,b_\sigma⟧=\int_0^\lambda-(\mathsf p\eta_1')'dx=-[\mathsf p\eta_1']_0^\lambda=0$。$V_\sigma^*\eta_2=\Gamma a_\sigma-V_\sigma^*\eta_1\in\mathrm{Dom}\,T_{\max}$，$\eta_2$ 满足引理 7.3(b) 的条件，故 $T_{\max}V_\sigma^*\eta_2=V_\sigma^*g_2$，$g_2:=(W^{\rm rad}+C')\eta_2\in\mathfrak h_\sigma$ 在 $[0,\lambda+1]$ 上为零；于是 $⟦V_\sigma^*\eta_2,b_\sigma⟧=\langle g_2,\beta_\sigma\rangle_\sigma-\langle\eta_2,((2\pi\lambda)^2x^2+C')\beta_\sigma\rangle_\sigma=0$（支撑不交）。相加得 $⟦\Gamma a_\sigma,b_\sigma⟧=0$。

第 4 步。$b_\sigma|_{\ell^2_0}=\frac12(b_\sigma+\Gamma b_\sigma)$，$b_\sigma|_{\ell^2_1}=\frac12(b_\sigma-\Gamma b_\sigma)$，$⟦\cdot,\cdot⟧$ 对第二变量共轭线性而系数为实，故 $⟦a_\sigma,b_\sigma|_{\ell^2_r}⟧=\frac12(2\lambda^{2\sigma}\pm0)=\lambda^{2\sigma}$。若 $b_\sigma|_{\ell^2_r}\in\mathrm{Dom}\,T_0=\mathrm{Dom}\,T_{\max}^*$，则 $\langle T_{\max}a_\sigma,b_\sigma|_{\ell^2_r}\rangle=\langle a_\sigma,T_0b_\sigma|_{\ell^2_r}\rangle=\langle a_\sigma,T_{\max}b_\sigma|_{\ell^2_r}\rangle$，$⟦a_\sigma,b_\sigma|_{\ell^2_r}⟧=0$，矛盾。

(c) 阿基米德 σ 链满足 (L)（O3U 推论 7.1：$L=0$，$e=t=0$，$C_\pi=0$）。由 (15)，$b^{(r)}_\sigma=i^r\mathfrak k^{\sigma,(r)}$，$\mathfrak k$ 实，$\langle\mathfrak J_{\max}b^{(r)}_\sigma,b^{(r)}_\sigma\rangle=\langle\mathfrak J_{\max}\mathfrak k^{\sigma,(r)},\mathfrak k^{\sigma,(r)}\rangle\in\mathbb R$；连同 (b)，引理 D4 适用。其余为定理 D2(iv)、引理 D4 与命题 D1(iii)。

(d) 由引理 7.1(f)，$\iota^*g=g(|x|)/\sqrt2$，$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_I/\sqrt2$，故 $b_{1/2}=V_{1/2}^*\mathbf 1_{(0,\lambda]}=V^*\iota^*\mathbf 1_{(0,\lambda]}=b/\sqrt2$；两延拓的定义域都等于 $\mathrm{Dom}\,T_0\dotplus\mathrm{span}\{b|_{\ell^2_0},b|_{\ell^2_1}\}$（O1 (9)）。$\square$

**注 7.4（边界向量的两项递推；只供数值，不承重）.** 记 $Y:=2\pi\lambda^2$，$\ell^\sigma_n(Y):=[n!/\Gamma(n+\sigma+1)]^{1/2}Y^{\sigma/2}e^{-Y/2}L^{(\sigma)}_n(Y)$，$c'_\sigma:=((2\pi)^{1-\sigma}/(4\pi))^{1/2}$。由 Laguerre 恒等式 $\frac d{dY}[2Y^{\nu+1}e^{-Y/2}L^{(\nu+1)}_{m-1}(Y)]=Y^\nu e^{-Y/2}(mL^{(\nu)}_m+(m+\nu)L^{(\nu)}_{m-1})$（§9 [S5] 对 $m\le6$ 符号核对）积分得
$$\mathfrak k^\sigma_m=-\sqrt{\tfrac{m+\sigma-1}m}\,\mathfrak k^\sigma_{m-1}+\frac{2c'_\sigma}{\sqrt m}Y^{\sigma/2}\ell^\sigma_{m-1}(Y),\qquad \mathfrak k^\sigma_0=c'_\sigma\frac{2^\sigma\gamma(\sigma,Y/2)}{\sqrt{\Gamma(\sigma)}}.\tag{16}$$
$\sigma=\frac12$ 时 $\mathfrak k^{1/2}_m=(-1)^m\kappa_m/\sqrt2$，(16) 化为 O1 (11)。§9 [B] 用 (16) 计算到 $m=4\times10^6$。

## 8. 一般 $(\mathcal P,\sigma)$：条件式与选择所缺的输入

**推论 8.1（实际 $(\mathcal P,\sigma)$；`THM-COND`）.** 设 $\mathcal P$ 有限、$\sigma>0$、$\lambda>0$。记 $(\mathrm S^0_{\mathcal P,\sigma})$ 为 O3U §8 的输入 $(\mathrm S_{\mathcal P,\sigma})$ 的强形式：存在一个分解使 $e^{\rm sm}\equiv0$（本地命名，未证）。(a) 若实际 $a_m(\mathcal P,\sigma)$ 满足 $(\mathrm S^0_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$，则 (L) 成立，定理 C、命题 D1、定理 D2、命题 D3、引理 D4 对实际 $T_0$ 成立。(b) 若只满足 $(\mathrm S_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$，则 O3U 推论 8.1(a) 给出两链极限圆，定理 D2 在标架图卡下成立（注 5.2）；本文件不给出带渐近意义的边界值。

*证明。* (a) $(\mathrm S^0)$ 即 (H1′)–(H4′) 以 $e^{\rm sm}\equiv0$ 成立（O3U 引理 3.1′ 保证 $a_m>0$、$b_n=0$）。(b) 注 5.2。$\square$

**8.2 $\mathcal P\ne\varnothing$ 的明确选择所缺的输入.** 由命题 D3(c)，渐近数据不选延拓；选择必须来自额外结构。按引理 D4，最直接的形式是一个截断向量。逐项列出：

- (M1) 一个向量 $b^{\mathcal P}\in\mathrm{Dom}(T_{\max})$，两条链分量都是实向量乘常数且不在 $\mathrm{Dom}(T_0)$ 中。$\sigma=\frac12$ 时的自然来源是 A-CHAIN-IS-CCM24-27（THM）的模图：截断为 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$，把 $\mathbf 1_{(0,\lambda]}$ 经该字典送回 $\ell^2$ 即得候选。未证：它属于 $\mathrm{Dom}(T_{\max})$（CM22-L1.3 型的「截断与 $W$ 相容」，半局部情形没有微分算子可供分部积分）；链分量的实性；逐链不在 $\mathrm{Dom}(T_0)$ 中（命题 F(b) 的类比，需要模图中的对数试验向量与 $F_{\mathsf V}$ 宇称的函数侧形式）。有了这三条，$T_{[b^{\mathcal P}]}$ 即由引理 D4 给出。
- (M2) 一个刻画原则：CM22-T1.6(iii)（与 $P_\lambda$、$\hat P_\lambda$ 交换的唯一性）的半局部或 σ 变形类比。语料与本文件都没有。
- (M3) 另一种思路是用规范的正规形相位加一个数值参数（例如沿用猜想 6.2 的 $(2\sigma+1)\pi/4$）。对调制链，图卡相位可能含对数漂移（例如 $C_\pi\ne0$ 时，O3U §9 [M] 显示 $\langle\varrho+(S\Pi)^2\rangle$ 按 $J^{-1/2}$ 衰减，若 $k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零，则 $\sum\varepsilon_j(k_j-k_\infty)$ 发散如 $\log n$），而一般的 $\mathcal S$ 类符号不保证有渐近展开；即使有正规形，也没有理由说明阿基米德的参数值应当延续。
- (M4) $\sigma\ne\frac12$ 且 $\mathcal P\ne\varnothing$ 时，Laguerre 路线与半局部字典都不适用；UNVER-C-PROLATE-REALIZATION 明言不预设辅助 σ 变形的 adelic 实现。

此外，对实际链，连边界图卡本身也以 $(\mathrm S^0_{\mathcal P,\sigma})$ 为条件（推论 8.1）。因此 $\mathcal P\ne\varnothing$ 时本文件不提出被证明的选择。严格成立的是命题 D3(c)（渐近数据不选延拓）与引理 D4（满足 (M1) 的任一向量给出唯一的、与 $\Gamma$ 交换且定义域含该向量的延拓，即 (M1) 的充分性）；(M1)–(M4) 是对所缺输入的准确描述，不是被证明的必要条件。按定理 D2(ii)，任何选择最终都表现为一个 $\mathsf U\in U(2)$。

**与 O4 的接口.** 定理 D2、E 与命题 F 给出 O4 需要的目标对象：$T^{(r)}_\theta$ 的定义域 $\{u:[u,\psi_\theta]=0\}$ 与边界图卡。S-FINITESECTION-FLOW（`NUM`）观察到的「截断长度就是延拓相位」可以在本文件的图卡里陈述为：原截断 $E_NWE_N$ 在第 $N$ 项施加的边界条件对应的参数 $\theta(N)$ 随 $N$ 扫动；其严格表述与证明属于 O4。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-lcbd-check.py`，输出 `route-c/evidence/route-c-o3-lcbd-check.out.txt`（sympy、mpmath 与双精度 numpy；约 100 秒）。链方程用正规范三项递推推进到 $j=10^6$（[W][Z]）或 $2\times10^6$（[C][Q][B]）。显式图卡（引理 3.4）取 $j_*=10$；边界值由 $\Phi_j^{-1}V_j^{-1}W_j$ 在 $n_0\approx5\times10^5$ 与 $4n_0$ 处作 $n^{-1/2}$ 的两级 Richardson 外推得到；非解向量的边界值用 (8)，参照解在 $j=10^4$ 处按图卡播种（初值使 $y\propto(1,1)$、$(-i,i)$），Wronski 极限取窗口平均后同样外推。处置时脚本只把 docstring 中的运行时间改为约 100 秒（O3BR-01），输出逐字节不变；完整复核所审的原脚本存为 `route-c/evidence/route-c-o3-lcbd-check.frozen.py`。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [S] | 引理 7.1(a)(d) 的 Laguerre 恒等式（母函数推出显式式、(audit_one)、(audit_two)、Laguerre 方程，归一化给出 $a_m$）、$H_\sigma$ 本征关系、$W^{\rm rad}_\sigma=\lambda^2H_\sigma-S_\sigma^2-\sigma^2$、(16) 的导数形式、$j_\nu$ 递推与 Poisson 表示、定理 D2 的 Cayley 代数与 $\mathcal L_{\mathsf U}$ 的迷向性、定理 C(c) 的行列式恒等式与常数 $2\sqrt{\kappa k}$、Green 核的各行、引理 3.4 的 $4\det-\mathrm{tr}^2=\kappa/j+O(j^{-2})$ | — | sympy 全部为真；随机核对误差 $\le4\times10^{-15}$；Green 核相对残差 $3.8\times10^{-16}$ | 代数恒等式核对 |
| [H] | 引理 7.2(b)(c)：$\mathcal H_\sigma[e^{-\pi sx^2}]$、$\mathcal H_\sigma\varphi^\sigma_m=(-1)^m\varphi^\sigma_m$（$\sigma\in\{0.3,2\}$，$m\le4$）与 $\varphi^\sigma_m$ 的正交归一 | 恒等式 | 误差 $\le2.7\times10^{-16}$ | Hankel–Laguerre |
| [W] | 窗口 Gram 量 $\lvert\mathfrak W\rvert/\sqrt{\det G}$，$G=2\langle j^{3/2}[u\,v]^{\mathsf T}[u\,v]\rangle$；阿基米德 $\sigma=\frac12$（$\lambda=1$）、$\sigma=2$（$\lambda=0.7$）、$\{2,3\}$ 型四线（$\lambda=0.6$）、交错 $C_\pi=1$ 加 $\Omega_2$（$\lambda=1$，$k_\infty=0.8408$） | $w_*=14.179631$、$9.925742$、$8.507778$、$13.002382$ | $j=9\times10^5$ 处 $14.17961$/$14.17962$、$9.92574$/$9.92575$、$8.50777$/$8.50778$、$13.00189$/$13.00281$ | 定理 C(c) 的 $w_*=2\sqrt{\kappa k_\infty}$ |
| [Z] | $z_1=0$ 与 $z_2=7.5$ 处同相两解之差 $\lvert p-cv\rvert/\lvert p\rvert$ | $\to0$ | 上述四组、两链在 $10^4,10^5,5\times10^5$ 处分别为 $4.7\sim8.0\times10^{-3}$、$1.1\sim1.9\times10^{-3}$、$2.2\sim3.7\times10^{-4}$（按 $j^{-1/2}$；以 $n=N$（$N\approx10^6$，链末端）处的 Wronski 匹配为基准时与 $\frac z{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 相符，见注 3.3 与完整复核 O3BR-01） | 相位与 $z$ 无关（注 3.3） |
| [C] | 显式图卡（$\sigma=\frac12$，$\lambda=\sqrt2$）：$\mathfrak p_nn^{3/4}$、$\Theta_n-\sqrt{\kappa n}$、播种参照解上的 Plücker 恒等式 | $(j_*-1)^{3/4}=5.196152$；收敛；$\mathfrak W=w_*\det$ | $5.196156$（$n=10^6$）；$-28.068,-27.828,-27.753,-27.729$（$n=10^3..10^6$，按 $n^{-1/2}$）；$20.0503445$ 对 $20.0503456$ | 引理 3.4、命题 D1(iii) |
| [Q] | CM22 $W_{sa}$（$\sigma=\frac12$，$\lambda=\sqrt2$）：O1 的 $\kappa^{(r)}$ 的边界值、$\theta^{sa}_r$；五个本征值（A-CM22-EIGVEC-IS-POLYSOL 的 `NUM`）处 $P^{(r)}(\mu)$ 的边界相位与 $\mathfrak W_n(P,\kappa)/(\text{尺度})$；一般 $\mu\in\{-60,-200,-500\}$ | 本征值处相位相等、Wronski 极限为 $0$；一般 $\mu$ 不为 $0$ | 相位差 $\le3.7\times10^{-5}$（相位残差同号（均为负），绝对值随 $\lvert\mu\rvert$ 增大；按 $d\theta/d\mu\approx0.024\sim0.030$ 折合 $\Delta\mu\approx+6\times10^{-5}\sim+1.5\times10^{-3}$，与参考本征值本身的精度相当；完整复核以 Wronski 边界条件独立求根，得同号、同量级的偏移，相对 $\le7\times10^{-6}$，见 O3BR-08、O3BI-02、O3BI-09），外推的 Wronski 比 $\le3.1\times10^{-5}$（符号交替）；一般 $\mu$ 处相位差 $0.26\sim1.31$、Wronski 比 $0.26\sim0.97$；规范相位参数 $\theta^{sa}_r-\Theta_\infty\equiv1.570793$（两链），$\frac\pi2=1.570796$；边界值的模 $0.211895$（$\pi^{-3/4}/2=0.211889$） | 定理 E(iii)；猜想 6.2 在 $\sigma=\frac12$ 的读数（与 A-CHAIN-BOUNDARY-PHASE 的偶链读数数值一致，规范等同未证；并推广到 $r=1$） |
| [B] | $\mathcal P=\varnothing$：(16) 对求积；$\sigma=\frac12$ 对 O1 (11)；$(\lambda,\sigma)\in\{(1,0.3),(1,2),(1,0.5),(0.7,0.3),(0.7,1),(1.5,2),(1.5,3.7)\}$ 两链 $\mathfrak k^{\sigma,(r)}$ 的边界值、规范相位参数 | 非零；猜想 6.2 | 递推误差 $\le7\times10^{-15}$，对 O1 $8.2\times10^{-16}$；边界值的模与 $\pi^{-3/4}\lambda^{\sigma-1/2}/(2\sqrt2)$ 相对差 $\le4\times10^{-5}$（$\sigma=3.7$ 为 $1.6\times10^{-3}$，系本脚本方法的伪影：完整复核自 $j=1$ 起算并用 Plücker 组合，同一参数下为 $\le7\times10^{-5}$，见 O3BR-08）；规范相位参数与 $(2\sigma+1)\pi/4$ 的差 $\le3.0\times10^{-6}$（$\sigma=3.7$ 为 $2.5\times10^{-5}$） | 命题 F(b) 的非零性（数值侧）；猜想 6.2 |

## 10. 障碍记录（替代路线库 §8 模板）

- **原目标及精确量词。** 一般有限 $\mathcal P$、全部 $\sigma>0$、给定 $\lambda>0$：$T_0$ 的亏指数与清楚指定的自伴延拓数据（主计划 O3：完整参数范围、边界型、延拓数据）；本子命题是其中的延拓数据部分（候选 (c)）。
- **断点位置与目前最强的严格结论。** 无条件：$\eta=0$ 有限谱线类上的 Levinson 渐近与跨 $z$ 的 Wronski 公式（定理 C，$w_*=2\sqrt{\kappa k_\infty}$）；边界值与辛型（命题 D1）；$U(2)$／$U(1)^2$ 参数化、Hilbert–Schmidt 预解与量子化条件（定理 D2）；渐近相位的 $SO(2)$ 不定性与「渐近数据不选延拓」（命题 D3）；由向量选延拓（引理 D4）；$W_{sa}$ 的参数（定理 E）；$\mathcal P=\varnothing$ 一切 $\sigma>0$ 的良定义选择 $T_{sa}(\sigma)$（命题 F）。条件：实际链以 $(\mathrm S^0_{\mathcal P,\sigma})$ 或 $(\mathrm S_{\mathcal P,\sigma})$ 为条件（推论 8.1）。断点：$\mathcal P\ne\varnothing$ 的选择（M1–M4）；$\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的刻画；猜想 6.2；$\eta>0$ 的 Levinson 渐近。
- **障碍类型及证据强度。** 严格：命题 D3(c)（渐近数据不足以选择）与引理 D4（(M1) 的充分性）；$\mathcal P=\varnothing$ 的选择（命题 F）。条件：实际链的图卡与参数化（推论 8.1，以 $(\mathrm S^0_{\mathcal P,\sigma})$ 或 $(\mathrm S_{\mathcal P,\sigma})$ 为输入）。数值：猜想 6.2（八组参数，$\sigma=3.7$ 以外的七组差 $\le4\times10^{-6}$，$\sigma=3.7$ 为 $2.5\times10^{-5}$；完整复核自 $j=1$ 起算独立复测，$\sigma\in\{0.3,0.5,1.6,2.4\}$ 时 $\le3.6\times10^{-7}$，$\sigma=3.7$ 时 $3.6\times10^{-5}$）。猜测：$\mathcal P\ne\varnothing$ 时的截断向量来自 A-CHAIN-IS-CCM24-27 模图的设想，没有严格构造。
- **路线 audit_three（Levinson 图卡，选择，已完成）。** 关键引理：引理 3.2、定理 C、命题 D1、定理 D2、命题 D3；输入：(L)、O3U 定理 A″ 的构造、O2 引理 7.1；损失：只覆盖 $\eta=0$（无结构余项可和），图卡只定到 $SO(2)$；是否换对象：否；已检验到哪步：全部完成并经完整复核；下一步：$\eta>0$ 时的边界值（见路线 audit_two 的下一步）。
- **路线 audit_six（ODE 字典，已完成 $\mathcal P=\varnothing$）。** 关键引理：引理 7.1–7.3、命题 F；输入：C-ARCH-JACOBI、CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity、O1；损失：只适用于 $\mathcal P=\varnothing$，对 $\sigma\ne\frac12$ 只给良定义而非刻画；是否换对象：否（同一 $T_0$，选择由 $b_\sigma$ 给出）；已检验到哪步：完成并经完整复核；下一步：$\sigma\ne\frac12$ 时 CM22-T1.6(iii) 型刻画（与 $\mathbf 1_{(0,\lambda]}$ 及其 Hankel 共轭交换的唯一性）。与 audit_three 的机制差异：用函数侧的分部积分与对数试验函数检验非退化，而非渐近分析。
- **路线 audit_two（标架图卡，退路）。** 关键引理：注 5.2、命题 D1 的 (i)(iii)–(vi)；输入：每链亏指数 $(1,1)$；损失：无渐近意义，标架相差 $GL(2,\mathbb R)$；是否换对象：否；已检验到哪步：对 $\eta>0$（$c_*\eta<\frac14$）与以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件的实际链给出参数化（定理 D2 在标架图卡下）。下一步：在 $\eta>0$ 时研究定理 A″ 的指数损失能否改进到边界值存在（例如对无结构项加 Cesàro 型条件）。
- **路线 (M1)：半局部截断向量（未做）。** 关键引理：A-CHAIN-IS-CCM24-27 模图中 $\mathbf 1_{(0,\lambda]}$ 的拉回属于 $\mathrm{Dom}(T^{\mathcal P}_{\max})$，以及逐链非退化；输入：半局部 Sonin 结构（CCM24-T4.6、CCM24-P4.5 等）；损失：至少要求 $\sigma=\frac12$（半局部字典只在此处），且对实际链的参数化本身仍以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件；是否换对象：否；已检验到哪步：只到问题的精确表述；下一步：先在 $\mathcal P=\{2\}$ 写出模图截断向量的系数，检验 $W$ 的形式作用是否平方可和（不需 Levinson 渐近）。
- **路线（猜想 6.2）：渐近传递（未做）。** 关键引理：$\mathfrak k^\sigma_m$ 带差分控制的渐近，或 ODE 相位到链相位的转移；输入：Laguerre／Hermite 函数在固定点的渐近（经典，需入单）；损失：只对阿基米德链（规范相位 $\sqrt{\kappa n}$ 只在那里已证可用）；是否换对象：否；已检验到哪步：数值（§9 [Q][B]）与启发（$y^{-\sigma}J_\sigma(2\pi\lambda y)$ 的相位）；下一步：从 (16) 出发，用分部求和估计 $\mathfrak k^\sigma_m$ 的尾部。
- **排除路线。** audit_four（WKB）：误差界缺失，调制链上失效；audit_seven（Friedrichs）：$T_0$ 不下有界；audit_eight（有限截断）：O4 的课题，相位扫动（S-FINITESECTION-FLOW）。
- **本次记录选择继续的路线与依据。** audit_three 加 audit_six：audit_three 给出带渐近意义、只差 $SO(2)$ 的边界值与完整参数化，audit_six 给出 $\mathcal P=\varnothing$ 的选择；二者合起来回答了候选 (c) 中可以严格回答的部分，并把 $\mathcal P\ne\varnothing$ 的缺口精确化。
- **本次记录实际完成的证明及其文件位置。** 本文件 §3–§8。
- **尚未解决的最小断点。** (1) $\mathcal P\ne\varnothing$ 的选择：(M1)+(M2)；(2) 猜想 6.2；(3) $\eta>0$ 时的边界值；(4) O3U 留下的 $(\mathrm S_{\mathcal P,\sigma})$、无穷谱线、临界情形。
- **登记事项（Z1）。** $(\mathrm S^0_{\mathcal P,\sigma})$ 是本地命名的强形式，拟与 $(\mathrm S_{\mathcal P,\sigma})$ 一并在 Z1 登记；猜想 6.2 拟登记为 `NUM` 记录，并在 A-CHAIN-BOUNDARY-PHASE 的 note 中指向本文件定理 E：定理 E 以图卡／渐近相位（而非 Prüfer 相位）给出该 note 所需边界型表达的严格形式；两种相位规范的等同与「$\frac\pi2$」的值仍未证。
- **原目标是否结清。** 否。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。
- **建议下一项研究任务。** 继续 O3：优先候选 (e) 规范边界参数（在 $\mathcal P=\varnothing$ 的阿基米德 σ 链上证明猜想 6.2，至少 $\sigma=\frac12$ 的纯正弦）；备选 (M1) 的半局部截断向量、(b′)（振幅绝对可和并满足频率分离条件的无穷谱线版本定理 B′）、(d)（临界情形 $C_\pi^2=2\pi\lambda^2$）；历史任务已导出本地；数学问题及当时处置见处置文件 §5。(e) 使指定实现的边界条件显式化，但不改变 UNVER-C-PROLATE-REALIZATION 子问题 (i) 的覆盖：若以结清 (i) 为先，应改攻实际链的输入 $(\mathrm S_{\mathcal P,\sigma})$，或寻找不经完整渐近而直接判定实际链亏指数的路线。

## 11. 独立复核及处置

完整独立对抗复核（第 1 位代理，专属只读工作区）：PASS；BLOCKER 0／MAJOR 0／MINOR 7（O3BR-01–O3BR-07）＋可选 1（O3BR-08），均已处置；原报告 `route-c/reviews/route-c-o3-lcbd-adversarial-review.md`（sha256 d15d3f0a1a1c71b54e55c8624feea64638cf6d40f8e7ab8c0bcefd4bba4c4a29，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-lcbd-review-disposition.md`。处置不改任何定理、引理、命题、推论的陈述或证明的数学内容：改正 [Z] 衰减律的描述与几处截位（O3BR-01）；补与 O1 的 $b^{(r)}$ 记号说明（O3BR-02）；改正两处记录转述（O3BR-03、O3BR-04）；补引用位置与 Wronski 量在一般 $z$ 的一行说明（O3BR-05）；减弱措辞（O3BR-06）；补全 §10 模板（O3BR-07）；补 §9 的精度说明（O3BR-08）。另有作者自查一处（处置文件 §2 的 A-01）：§0 第 7 条与 §10 的猜想 6.2 数值界由 $\le3\times10^{-6}$ 改为 $\le4\times10^{-6}$（[Q] 组的输出 $1.570793$ 对 $\frac\pi2=1.5707963$，差约 $3.3\times10^{-6}$），§10 补 $\sigma=3.7$ 的例外与完整复核复测的 $\sigma$ 范围。证据脚本只改 docstring 的运行时间，输出逐字节不变。冻结的审稿原件在 `route-c/evidence/route-c-o3-lcbd-audited-draft.md`（sha256 2be671b31c7729b1b24df75a6ba661e182664e8c9423d131c9252204b911bd75）。

最终独立增量复核（第 2 位代理，专属只读快照）：PASS；BLOCKER 0／MAJOR 0／MINOR 6（O3BI-01–O3BI-06）＋可选 2（O3BI-07、O3BI-08）＋信息 3（O3BI-09–O3BI-11），复核后均已文字处置；复核人判断无需再做增量复核。原报告 `route-c/reviews/route-c-o3-lcbd-incremental-review.md`（sha256 89224f42099130e2b7e8db228fde4e1602793535f2f0824474ead80902dd8d05，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-lcbd-review-disposition.md` §4.1。处置内容：Prüfer 约定的出处改为 A-PR-ARCHIMEDEAN 命题 3，注 6.1(c) 的引文补「Prüfer」（O3BI-01）；§9 [Q] 行的同号说明改挂在相位残差上，斜率范围改为 $0.024\sim0.030$（O3BI-02、O3BI-09）；§10 的下一项研究建议与处置 §5 同步（O3BI-04）；§0 第 4、7 条，注 3.3，§9 [Z] 行，§8.2 与 §1.2 的措辞（O3BI-07、O3BI-10）；另作者自查 A-02：§9 [Q] 行表格单元中的 $|\mu|$ 改为 $\lvert\mu\rvert$，以免竖线破坏表格。O3BI-03、O3BI-05、O3BI-06、O3BI-08 只涉及处置文件、导航与台账。这些修正不改任何定理、引理、命题、推论的陈述或证明的数学内容，不改式子与证据输出。
