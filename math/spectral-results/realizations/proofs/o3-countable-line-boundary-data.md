# O3（续七）：可数谱线调制 prolate 链的极限圆边界数据——啁啾尾和、可容许图卡与渐近相位

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 9＋可选 3，均已处置）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 5＋可选 5＋信息 2，均已文字处置）；见 §11。

本地子命题 O3-COUNTABLE-LINE-BOUNDARY-DATA，正式基线 audit_twenty_seven。

本文件处理 O3 的候选 (c∞)：把 O3 第二子命题（[route-c-o3-lc-boundary-data.md](o3-lc-boundary-data.md)，下称 O3B）的定理 C、命题 D1、定理 D2 推广到可数谱线。对象是 O3 第六子命题（[route-c-o3-countable-line-averaging.md](o3-countable-line-averaging.md)，下称 O3CL）定理 B‴ 的椭圆侧（$C_\pi^2<2\pi\lambda^2$）中无结构余项为零或可和的链，即 §0 的 (L∞)。其中 $\eta$ 不必小，含 O3CL 判据（$c_*\eta<\frac14$）不覆盖的链（注 5.2）。它对应主计划 O3 行的「边界型、延拓数据」，以及 UNVER-C-PROLATE-REALIZATION 子问题 (i) 中的延拓部分。

**不处理的内容。**
- 临界情形、(C) 不成立的配置；
- 不可和的无结构余项（$\sum_mm^{-1}|e^{\rm sm}_m|=\infty$；常数振幅的噪声，以及 $e^{\rm sm}_m\to0$ 而振幅为 $1/\log m$ 的余项都属此类）。对它只给出注 5.3 的共振例子（启发式与 `NUM`）；
- $\mathcal P\ne\varnothing$ 的延拓选择 (M1)–(M4)；
- O4 与 Z1。

**复用。**
- 正式 THM：C-ARCH-JACOBI（经 O1、O2、O3U）。
- 经典清单条目：CLASSIC-JacobiDeficiency（推论 6.1 中直接使用；另经 O2、O3B、O3CL）。
- 本地已审成果：O2、O3U、O3B、O3CL，逐处标出，不重证。
- T1–T11、V1–V3、J1–J3 不涉及。

**操作边界。** 本次记录不运行 session_open.py，不分配 rev，不改正式语料，不提交，不推送，不创建 PR；只写仓库根目录 Library。

**记号约定。**
- 「O3B (k)」「O3CL 定理 A‴」等指相应文件的式与命题。O2 即 [route-c-o2-modulated-chain-averaging.md](o2-modulated-chain-averaging.md)，O3U 即 [route-c-o3-unified-chain-averaging.md](o3-unified-chain-averaging.md)。本文件自己的式号不加前缀。
- 符号类 $\mathcal S^\mu_k$、可数三角类 $\mathcal A^\mu_k$ 与范数 $\|\cdot\|_{\mu,k}$ 同 O3CL 定义 3.1，特别地 $\|c\|_{-1,1}=\sup_j\max(j|c_j|,j^2|\Delta c_j|)$。
- $2\times2$ 矩阵的范数取四个元素绝对值之和，它是次乘性的。
- 求和指标用 $l,k$；$i$ 只表示虚数单位。
- $J:=\begin{pmatrix}0&1\\1&0\end{pmatrix}$；$\mathrm{Arg}$ 为 $(-\pi,\pi]$ 中的主辐角。

## 0. 结论一览（准确量词）

**全文设定 (L∞).**
- **参数.** $\sigma>0$，$\lambda>0$，$\rho^2=8\pi\lambda^2$，$c=2\pi\lambda^2-\frac14$，$\kappa=16\pi\lambda^2$（O3U (2)）。
- **数列.** 正数列 $(a_m)$ 满足 O3CL 的下列假设：
  - (H1′)；
  - (H2∞)，含条件 (C)：$\mathfrak C_w=\sum_k|C_k|w(\Omega_k)<\infty$，其中 $\Omega<\pi$ 时 $w(\Omega)=1/\cos(\Omega/2)$，$w(\pi)=1$；
  - (H3′)，并且无结构余项可和：$\sum_mm^{-1}|e^{\rm sm}_m|<\infty$（记作 (H3⁺)，$e^{\rm sm}\equiv0$ 是特例）。(H3′) 中的界 $\eta$ 不必小；
  - (H4′)。
- **门槛.** $C_\pi^2<2\pi\lambda^2$，从而 $k_\infty:=1-C_\pi^2/(2\pi\lambda^2)\in(0,1]$。

称之为**无结构余项可和的可数谱线类**。它包含：
- O3B 的 (L)（谱线有限、$e^{\rm sm}\equiv0$）；
- O3CL 推论 6.1、6.2 的可数谱线代理链。

链记号同 O3B §0：$A_j$、$B_j$、$\mathfrak J^{(r)}$、$P(z)$、$Q(z)$、$\mathfrak W_n(u,v)=A_n(u_nv_{n+1}-u_{n+1}v_n)$、$W_j(u)$、标度矩阵 $\widetilde M_j(z)$（O3B (1)）。

1. **引理 3.1、3.2（振荡尾和；本地自证）.** 设 $c\in\mathcal S^{-1}_1$。
   - **无啁啾尾和.** 设 $e^{i\nu}\ne1$，$d:=|e^{i\nu}-1|$。则 $\sum_{l\ge j}c_le^{i\nu l}$ 收敛，绝对值不超过 $5\|c\|_{-1,1}\min\{\frac1{jd},\,1+\log^+\frac1{jd}\}$。
   - **啁啾尾和.** 设 $\Theta_{l+1}-\Theta_l=\theta_\infty l^{-1/2}+\mathcal S^{-1}_1$，$\theta_\infty>0$。则对一切 $\nu\in\mathbb R$，$\sum_{l\ge j}c_le^{i(\nu l\pm2\Theta_l)}$ 一致地不超过 $K\|c\|_{-1,1}j^{-1/4}$。阶 $j^{-1/4}$ 在驻相点处达到（§9 [T2]）。

2. **引理 4.1（带振荡余项的等模对角系统；本地新证）.**
   - **系统.** $z_{j+1}=(D_j+\mathfrak E_j+P_j)z_j$，其中：
     - $D_j=\mathrm{diag}(\lambda_j,\bar\lambda_j)$，$\arg\lambda_j=\theta_\infty j^{-1/2}+\mathcal S^{-1}_1$；
     - $\mathfrak E$ 不含零频，表示系数属于 $\mathcal S^{-1}_1$ 且绝对可和，并且 $J\bar{\mathfrak E}J=\mathfrak E$；
     - $\sum\|P_j\|<\infty$。
   - **结论.** 存在只依赖 $(\lambda,\mathfrak E)$ 的离对角变换 $I+\widetilde Q_j$，$\|\widetilde Q_j\|=O(j^{-1/4})$，把系统共轭为 $D'_j+P'_j$。其中 $D'_j:=D_j\,\mathrm{diag}(1+x_j,1+\bar x_j)$，$x_j:=(\mathfrak E_j)_{11}/\lambda_j$，$\sum\|P'_j\|<\infty$。
   - **机制.** 对角振荡项彼此可交换，被精确吸收进 $D'$。离对角项在旋转标架中带啁啾相位 $e^{\mp2i\Theta_j}$，用引理 3.2 作一步离散 Harris–Lutz 变换移去。全程不需要任何小除数下界。

3. **定理 C∞（主定理；本地新证）.** 在 (L∞) 下，每条链都有 O3B 定义 3.1 意义下的可容许图卡，明确写为
$$\Lambda'_j=V_jD'_jV_j^{-1},\qquad\mathcal K'_j=(I-\mathrm{Nil}(H_j))\mathcal K_jV_j(I+\widetilde Q_j)V_j^{-1}.$$
其中各个量的来源：
   - $\mathcal K_j=L_j^{-1}T^{(1)}_j$ 与平均矩阵 $\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$ 来自 O3CL 定理 A‴ 的第 1、2 步；
   - 特征向量 $V_j$ 来自 O3U 第 4 步；
   - $H$ 是 O3U 引理 6.3′ 的预剪切。

   因此 O3B 定理 C(b)(c) 对 (L∞) 成立：
   - **渐近式.** 存在与 $z$ 无关的实相位 $\Theta'_j$（$\Theta'_j\to+\infty$，增量趋于 $0$），使每个 $z$ 处的每个解满足
$$u_j=j^{-3/4}\bigl(\mathcal A(u)\cos\Theta'_j+\mathcal B(u)\sin\Theta'_j\bigr)+o(j^{-3/4}).$$
   - **系数映射.** $u\mapsto(\mathcal A,\mathcal B)$ 是线性双射；实 $z$ 的实解给出实系数。
   - **Wronski 极限.** 跨 $z$ 地 $\lim\mathfrak W_n(u,v)=w_*(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v))$，$w_*=2\sqrt{\kappa k_\infty}$。
   - **衰减.** 每个解满足 $|u_j|\le K_uj^{-3/4}$。所以无结构余项可和时，O3CL 定理 B‴(i) 对可数谱线也可取 $\tau=0$，并且 $c_*\eta$ 的损失一并去掉：不要求 $c_*\eta<\frac14$，$\eta$ 大时两链仍为极限圆（推论 6.1）。

4. **推论 6.1（边界辛型与自伴延拓）.** 以下各条对 (L∞) 逐字成立：
   - O3B 推论 3.5（振幅律的 (i)(ii)，不含与 A-PR-ARCHIMEDEAN-WKB 的比较）；
   - O3B 命题 D1、定理 D2（含注 5.1）、定义 5.3；
   - O3B 命题 D3(a)(b)(c) 与 D3(e) 的前半；
   - O3B 引理 D4。

   具体地：
   - $T_0$ 的自伴延拓与 $U(2)$ 一一对应；
   - 与 $\Gamma$ 交换者恰为 $T^{(0)}_{\theta_0}\oplus T^{(1)}_{\theta_1}$，预解为 Hilbert–Schmidt 算子；
   - 渐近相位只确定到一个常数，渐近数据本身不挑选任何延拓。

5. **定理 7.1（平均相位与漂移）.** 平均相位 $\Theta_j:=\sum_{k<j}\arg\lambda^+_k$ 来自 $\Lambda_k$ 的特征值；漂移 $\vartheta_j:=\sum_{k<j}\mathrm{Arg}(1+x_k)$ 是显式的，与 $z$ 无关。
   - (a) 图卡相位为 $\Theta'_j=\Theta_j+\vartheta_j+\mathrm{const}$。
   - (b) $\vartheta_j=o(\log j)$。
   - (c) $\Theta$ 是渐近相位，当且仅当 $\vartheta_j$ 收敛。
   - (d) 充分条件是对数权条件
$$\text{(C}_{\log}\text{)}\qquad\sum_{\nu\ne0}\|e^\nu\|_{-1,1}\Bigl(1+\log^+\frac1{|e^{i\nu}-1|}\Bigr)<\infty,$$
其中 $e^\nu$ 是 $E''$ 的表示系数。

   另有两条判别（不属定理 7.1 本身）：
   - **谱线层面.** 引理 7.2 的谱优控与推论 7.3。
   - **A 路线型线表（$\gamma$ 有理）.** 有界阶组合频率有初等的 Liouville 下界 $|e^{i\nu}-1|\ge2\prod_l(p_l^2+q_l^2)^{-2|m_l|}$（引理 7.4）。所以只要 $\sum_\gamma|C_\gamma|w(\Omega_\gamma)\log(2+H(\gamma))<\infty$（$H$ 为高），(C$_{\log}$) 就成立（推论 7.5）。

   漂移能否在本类的某条链上发散，本文件不判定，注 7.6 只给启发式。

6. **注 6.3（$z\ne0$ 归结为 $z=0$）.** 设 $z=0$ 处两个实解 $P(0)$、$Q(0)$ 的 $W$ 向量为 $O(j^{-3/4})$，并有 (8) 型渐近。则经标架图卡的常数变易，一切 $z$ 处的解都有同一相位的渐近：$z$ 的扰动在 $z=0$ 基本解矩阵的坐标中可和。本文件的图卡直接与 $z$ 无关，与此相容。

7. **推论 8.1（实际 $(\mathcal P,\sigma)$；`THM-COND`）.**
   - **一般结论.** 若实际 $a_m(\mathcal P,\sigma)$ 满足 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$，则定理 C∞、推论 6.1 与定理 7.1 对实际 $T_0$ 成立。$(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 与 O3CL 的 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 同型，只把「无结构余项可任意小」换成「无结构余项有界且可和」（§8）；它是本地命名，未证。
   - **$\{2,3\}$ 读法（$\sigma=\frac12$）.** 在 A 路线读法下（`CONJ`／`NUM`／假设）没有 $\pi$ 线，$k_\infty=1$。若另有：
     - $\sum_\gamma|C_\gamma|\gamma\log(2+H(\gamma))<\infty$（振幅衰减只有 `NUM`）；
     - $e^{\rm str}$ 的频率都是 $\Omega_\gamma$ 的整系数组合，

     则平均相位就是渐近相位。
   - **未改变的部分.** 延拓选择仍缺 (M1)–(M4)。

8. **注 8.2（对 O3CL §2 audit_two 行的更正，不承重）.** O3CL 的 audit_two 行说，A 路线组合频率的下界需要带高度依赖的有效 Baker 型界。对有界阶组合，$e^{i\nu}$ 是 $\mathbb Q(i)$ 中单位圆上的点，初等的 Liouville 下界（引理 7.4）已经足够，而且它只多项式地依赖于所含 $\gamma$ 的高。于是 audit_two 的加权可和性只需要振幅的多项式矩条件。

9. **断点.**
   - 漂移 $\vartheta$ 在本类链上是否可能发散，只有启发式；
   - 不可和的 $e^{\rm sm}$：只有 O3CL 定理 B‴(i) 的界与 O3B 注 5.2 的标架图卡。注 5.3 的共振例子（启发式与 `NUM`）提示，即使 $e^{\rm sm}_m\to0$，$j^{-3/4}$ 归一的边界值一般也不存在；
   - 临界情形与 (C) 不成立的配置；
   - 实际链的输入 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$；
   - 延拓选择 (M1)–(M4)。

   O3 保持 `partially_proved`；本地子命题经独立复核后记为 `reviewed`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

**文献定位.** 「本地新证」指本文件给出的完整证明，不主张文献优先权；对外写「据我们所知」。以下内容都是标准的：
- 离散 Levinson／Harris–Lutz 型对角化；
- Abel 求和；
- Kusmin–Landau、van der Corput 型指数和估计；
- Liouville 不等式。

本文件为自含起见给出所用部分的证明，不依赖未经直读的文献。

## 1. 目标、对象与范围

### 1.1 对象

同 O3U §1.1 与 O3B §1.1：
- $W=-J_\sigma^2+\rho^2N+cI$ 作用在 $c_{00}$ 上，$T_0$ 为其闭包，$T_{\max}:=T_0^*$；
- $\Gamma=(-1)^N$；
- $T_0=T^0\oplus T^1$，$T^r$ 经 $U_r$ 酉等价于 $\mathfrak J^{(r)}$ 在 $c_{00}$ 上的闭包 $\mathfrak J^{(r)}_0$（O2 引理 3.1）。

链上的陈述都在正规范 $\ell^2(\mathbb N_0)$ 中写出。

主计划 O3 的要求：「一般有限素数集、$\sigma>0$ 的亏指数及自伴延拓选择——完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果。双向无界时不擅用 Friedrichs 延拓。」

### 1.2 已覆盖与准确承载

- **O3B.** 对 (L)（$\eta=0$ 的有限谱线类）已证：
  - 定理 C：可容许图卡、Levinson 型渐近 (3)、跨 $z$ 的 Wronski 极限 (4)；
  - 命题 D1、定理 D2、命题 D3、引理 D4；
  - 注 5.2：标架图卡对一切极限圆链成立，但不带渐近意义。

  O3B 定理 C(b)(c) 的证明只用到四样东西：
  - 一张固定的可容许图卡（定义 3.1 的 (K1)–(K5)）；
  - O2 引理 7.1 的解 $P$、$Q$ 及 $\mathfrak W_n(P,Q)=1$；
  - 恒等式 O3B (5)、$s_n=2\sqrt\kappa n^{3/2}$ 与 $A_j>0$；
  - 等模对角的 Levinson 引理 O3B 引理 3.2。

  (L) 只在 O3B 定理 C(a) 中用来构造图卡。
- **O3CL.** 在 (C)、(H3′)(H4′) 下已证定理 B‴（亏指数二择一）。它的证明经定理 A‴ 的第 1、2 步给出：
  - 平均矩阵 $\Lambda=I+\varepsilon\bar N+\langle E''\rangle$；
  - 振荡项 $E''$，其元素属于 $\mathcal A^{-1}_1$。

  $E''$ 只有 $O(1/j)$ 的界：$\eta=0$ 时第二次平均截断后的尾部不可和，只能作为无结构项吸收，所以只得 $O(j^{-3/4+\tau})$，没有渐近式。这正是本文件要填补的断点（O3CL §10 断点 (4)）。
- **O3U.** 第 4 步：$\Lambda$ 的特征值、特征向量与 $V_\infty$。引理 6.3′：标度矩阵的分解与界 (24)。(19)–(21)：$g,h,\mathfrak w,\Pi,\pi,\mathfrak b,\varrho$。
- **正式记录.** 准确状态见 §1.4。A 路线的频率律、选择规则、振幅与余项形式对 $d_n$ 都不是定理（`CONJ`／`NUM`），只出现在 §8 的条件式与读数中。

### 1.3 本文件证明什么、不证明什么

**证明：**
- 引理 3.1、3.2、4.1；
- 引理 5.1、定理 C∞；
- 推论 6.1、注 6.3；
- 定理 7.1、引理 7.2、推论 7.3、引理 7.4、推论 7.5；
- 推论 8.1（作为以 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 为显式输入的条件式）。

**不证明：**
- 漂移 $\vartheta$ 在本类链上是否可能发散（注 7.6 只给启发式）；
- 不可和 $e^{\rm sm}$ 时的渐近（注 5.3 只有共振例子的启发式与数值）；
- 临界情形与 (C) 不成立的配置；
- 实际链的任何渐近；
- 延拓选择。

数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

| 记录／结果 | 状态 | ref | 准确用途 | 承重 |
|---|---|---|---|---|
| O3B 定义 3.1，引理 3.2，定理 C(b)(c) 的证明，(1)(2)(5)，推论 3.5，命题 D1，定理 D2，注 5.1、5.2，定义 5.3，命题 D3(a)(b)(c)(e)，引理 D4 | 本地 reviewed | proofs/route-c-o3-lc-boundary-data.md | 可容许图卡的定义；由图卡到渐近、Wronski 极限、边界辛型、延拓参数化 | 是 |
| O3CL 定义 3.1，引理 3.2、3.3，(3)–(5)，定理 A‴ 第 1、2 步，(8)–(15)，引理 5.1–5.3，§5.5 对 (D1)–(D3⁺) 的验证，定理 B‴(i) | 本地 reviewed | proofs/route-c-o3-countable-line-averaging.md | 可数三角类；$\mathcal K=L^{-1}T^{(1)}$、$\Lambda$、$E''$；两链极限圆 | 是 |
| O3U 第 4 步（含 (12)、$V_\infty$），引理 6.3′（(23)(24) 及其证明 (v)），§6.4 的 (25)(26)，(2)，(19)–(21) | 本地 reviewed | proofs/route-c-o3-unified-chain-averaging.md | $\Lambda$ 的特征数据；预剪切与无结构项的逐点界 | 是 |
| O2 (21)(22)，引理 4.3、4.5，引理 6.3 的证明 (i)–(v)，(31)–(33)，引理 7.1，引理 3.1 | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 标度矩阵；符号演算；$P,Q$ 与 $\mathfrak W_n(P,Q)=1$；分链 | 是 |
| C-ARCH-JACOBI | THM | [Gamma／Jacobi 输入](../inputs/classical-inputs.md) §2（`C-ARCH-JACOBI`）（入单后的推导） | 参照 $\alpha_m(\sigma)$（经 O3U 引理 3.2） | 是（经已审文件） |
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md | 亏指数 $(1,1)$ 的判据：推论 6.1 证明中命题 D1(iv) 由定理 C∞(c) 直接用它；另经 O3CL 定理 B‴(i)、O2 引理 7.1 | 是 |
| von Neumann 延拓理论 | 背景 | — | $\dim\mathrm{Dom}(\mathfrak J_{\max})/\mathrm{Dom}(\mathfrak J_0)=2$（经 O3B 命题 D1） | 是（背景） |
| A-JACOBI-RESONANCE | CONJ | route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 4.2; numerics -1b | A 路线的共振律（对 $d_n$） | 否（§8 前提的状态） |
| A-CLOSURE-DEFECT | NUM | route-a/legacy/attempts/semilocal/no-pearson-closure.md | 选择规则、$\{2,3\}$ 线表、近 1 族 | 否（§8、§9 [D]） |
| A-RESONANCE-FREQ-ARITH | THM | route-a/legacy/attempts/semilocal/no-pearson-closure.md Prop B, Cor 2.1 | $e^{i\Omega_\gamma}=-((1+i\gamma)/(1-i\gamma))^2$；$\Omega_2+\Omega_3=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$ 等恒等式 | 否（引理 7.4 自证所用恒等式；§8 的例子） |
| A-FREQ-IS-GUDERMANN | THM | route-a/legacy/attempts/semilocal/single-prime-resonance.md Thm 5、Cor 5.1–5.2 | $\Omega_\gamma=2\,\mathrm{gd}(\log\gamma)$，只关于驱动项 $\mathcal C^{(k)}_{nn}$，不是关于 $d_n$ | 否（§8 前提的状态） |
| A-RESONANCE-SPECTRUM | NUM | route-a/legacy/attempts/semilocal/single-prime-resonance.md | 单素数：$n\le10^3$ 内 $d_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+B_p\cos(2\Omega_pn+\psi_p)+O(n^{-1/2})$，$j\ge3$ 谐波未分辨 | 否（§8 余项形式的状态） |
| UNVER-RESONANCE-LAST-STEP | OPEN | — | 单素数主线的余下一步 | 否（§8） |
| A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION | `THM-COND`、`OPEN` | route-a/legacy/attempts/semilocal/sonin-weak-form.md Sec 5.4–5.7、命题 5.6 | 标架相位 $t(c)=\lim[c,v]_n/[c,w]_n$ 与前提 (H*)(H**) | 否（注 6.2 的比较） |
| A-PR-ARCHIMEDEAN-WKB | `THM-COND` | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Cor 4.1、4.2 | 不使用；推论 6.1 不含与它的比较 | 否 |
| CLASSIC-BakerLinearForms | 经典清单 | 91-SOURCES.md | 不使用；注 8.2 说明不需要它 | 否 |
| CLASSIC-KroneckerWeyl | 经典清单 | 91-SOURCES.md | 不使用 | 否 |
| S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、CCM24-T1-S4 | 见索引 | — | 背景与一致性（经 O1、O2、O3B） | 否 |
| A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK | NUM | — | 路线比较与 §9 的背景 | 否 |
| UNVER-C-PROLATE-REALIZATION | OPEN | — | 目标，不是输入 | 否 |

91-SOURCES 中没有离散 Levinson、Harris–Lutz、van der Corput、Kusmin–Landau 或 Liouville 不等式的条目。本文件对所用部分逐一自证（引理 3.1、3.2、4.1、7.4），不调用文献中的这些定理。

## 2. 路线比较

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 未证断点／结论 |
|---|---|---|---|---|---|
| audit_one：对角精确积出加啁啾 Harris–Lutz（**选择**） | 在 $\Lambda$ 的特征标架中，把振荡项 $\mathfrak E$ 分为对角与离对角两部分：对角部分与 $D$ 交换，直接并入 $D'$；离对角部分带啁啾相位 $e^{\mp2i\Theta}$，由一步 Harris–Lutz 变换移去，尾和由引理 3.2 控制；振幅由 Wronski 恒等式固定（O3B 定理 C 第 3 步） | O3CL 定理 A‴ 第 1、2 步在 (L∞) 下的输出；O3B 定义 3.1 与定理 C(b)(c) 的证明 | 同 O3U：链闭包，$T_0^*=T_{\max}$（O3U 引理 3.1′，即 O2 引理 3.1） | 相位要带显式漂移 $\vartheta$；平均相位是渐近相位当且仅当 $\vartheta$ 收敛，(C$_{\log}$) 是充分条件 | 定理 C∞、推论 6.1、定理 7.1 |
| audit_two：全频率二阶平均（KAM 型） | 对 $E''$ 的全部频率解第二个同调方程，余项可和，得到光滑 $\Lambda$ 的 O3B 型图卡 | $\sum_\nu\lVert e^\nu\rVert/\lvert e^{i\nu}-1\rvert<\infty$；对 A 路线有理线表，由引理 7.4 只需振幅的多项式矩 | 同上 | 条件比 (C$_{\log}$) 强得多（倒数权对对数权） | 不做；它蕴含 (C$_{\log}$)，结论被 audit_one 覆盖 |
| audit_three：不旋转的 Harris–Lutz | 在原标架中取 $Q=-\sum_{l\ge j}E''^{\rm osc}_l$ | 同 audit_one | 同上 | 余项含 $\varepsilon_j[\bar N_j,Q_j]$，大小为 $j^{-1/2}\lVert Q_j\rVert$；要可和，需 $\sum_\nu\lVert e^\nu\rVert\lvert e^{i\nu}-1\rvert^{-1/2}<\infty$ 型的幂权 | 劣于 audit_one：旋转标架是关键 |
| audit_four：慢频率的绝热穿越 | 把 $\lvert\nu\rvert\lesssim j^{-1/2}$ 的频率当作缓变系数，在 $j\asymp1/\nu^2$ 处估计穿越 | 一致的离散穿越估计 | 同上 | — | 在 audit_one 中由引理 3.2 的驻相块实现（第 1 步的坏集 $I$ 恰为穿越窗口），不单独需要 |
| audit_five：标架图卡与常数变易 | 以 $z=0$ 的两个实解为标架 | 每链亏指数 $(1,1)$ | 同上 | 没有渐近意义 | 只把 $z\ne0$ 归结为 $z=0$（注 6.3），不给出 $z=0$ 处的渐近 |
| audit_six：有限谱线截断加扰动 | 用 O3B 定理 C 处理截断，把其余谱线当扰动 | O3B 定理 C | 同上 | — | 被阻断：尾部谱线在传递矩阵中产生 $O(1)$ 的 $\mathrm{Nil}$ 项（O3CL audit_five） |
| audit_seven：Prüfer 相位–振幅 | 对角相角方程中平均 | 同 audit_one | 同上 | 同 audit_one | 与 audit_one 等价，漂移即缓变相位修正；不选 |

**机制不同的路线.**
- audit_one、audit_two、audit_four 三条机制不同：
  - audit_one 精确积出对角部分，靠啁啾抵消处理离对角部分；
  - audit_two 解全频率同调方程；
  - audit_four 靠绝热不变量。
- audit_four 的穿越分析在 audit_one 中由引理 3.2 实现。audit_two 需要比 (C) 强得多的输入，换来的是光滑的平均相位；这一结论 audit_one 在 (C$_{\log}$) 下同样给出。
- audit_three、audit_seven 劣于 audit_one 或与之等价，audit_five 不足，audit_six 被阻断。

在现有输入下，可执行而且结论最强的是 audit_one。

**与本次记录提示词三类路线的对应.**
- 提示词的 (audit_two) 即 audit_two。
- (RH) 有两种执行方式：在原标架中执行即 audit_three；在 $\Lambda$ 的特征标架中旋转后执行，并把对角部分精确积出，即 audit_one。
- (audit_six′) 即 audit_four。

提示词预期 (RH) 需要 $\sum_\omega\|e^\omega\|\log^2(2+1/|e^{i\omega}-1|)<\infty$ 型条件。准确结论如下：
- 在原标架中执行（audit_three），需要的是更强的幂权 $\sum_\nu\|e^\nu\||e^{i\nu}-1|^{-1/2}<\infty$；
- 在旋转标架中执行而对角部分也作 Harris–Lutz 处理，所需的正是 $\log^2$ 型条件（注 4.2）；
- audit_one 不需要任何频率条件就得到图卡与渐近边界值（定理 C∞）；
- 只有「平均相位就是渐近相位」需要条件。准确的充要条件是漂移 $\vartheta$ 收敛（定理 7.1(c)）；一次对数权的 (C$_{\log}$) 是充分条件（定理 7.1(d)）。任何对数权条件的必要性都未证，注 7.6 的启发式提示它在同号相位下大致是必要的。

$j\asymp1/\omega^2$ 处的驻相穿越由引理 3.2 的坏集处理（注 3.3）。

**Q 检验.**
- **对照组（Q-CONTROL）.**
  - 阿基米德链（$\mathcal P=\varnothing$）：$\mathfrak E=0$，$\vartheta\equiv0$。定理 C∞ 给出的图卡与 O3B 引理 3.4（及 O3B 定理 C(a)）的图卡相差可和项，相位只差收敛序列。
  - 有限谱线：$\mathfrak E$ 只有有限个频率，$\vartheta$ 收敛（引理 3.1）。若还有 $e^{\rm sm}\equiv0$（O3B 的 (L)），图卡相位与 O3B 定理 C 的图卡相位只差收敛序列（注 5.2）。
  - 阳性数值对照：§9 [C] 的 C1–C5（含近 $0$ 族、近 $\pi$ 族、紧邻线对、$\pi$ 线，以及满足 (H3⁺) 的递减噪声）。
  - 漂移的抽象演示：§9 [M]。
  - 阶的锐性：§9 [T2]。
  - 越界对照：C6（独立同分布噪声，$\eta=0.8$）在数值上仍稳定。这只提示（`NUM`，单一实现）(H3⁺) 对独立噪声可能不是必要的；严格论证需要随机级数几乎必然收敛的论证，本文件没有给出。C7、C8（注 5.3 的共振余项）是阴性对照：窗口矩按预测的幂律与对数律漂移，$\rho\to\pm1$，而 $G$ 仍约为 $1$。
- **独立性（Q-INDEP）.** 定理 C∞、定理 7.1 的证明不使用实际 $a_m(\mathcal P,\sigma)$ 的任何性质，也不使用 A 路线的数值记录。
- **循环性（Q-CIRCULAR）.** 输入 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 只涉及 $a_m$ 的渐近，不含任何亏指数或延拓信息；推论 8.1 的结论不反过来支持它。
- **等变性（Q-EQUIVARIANT）.** $\Gamma$ 约化同 O3U §3。两条链以同一论证处理；$w_*$ 与 $r$ 无关；与 $\Gamma$ 交换的延拓族为 $U(1)^2$。

## 3. 振荡尾和

**引理 3.1（无啁啾尾和）.** 设 $j_0\ge2$，$c\in\mathcal S^{-1}_1$（在 $j\ge j_0$ 上），$\nu\in\mathbb R$，$e^{i\nu}\ne1$，$d:=|e^{i\nu}-1|$。则 $T_j:=\sum_{l\ge j}c_le^{i\nu l}$ 收敛，并且对 $j\ge j_0$
$$|T_j|\le5\|c\|_{-1,1}\min\Bigl\{\frac1{jd},\ 1+\log^+\frac1{jd}\Bigr\}.\tag{1}$$

*证明.* 记 $\|c\|:=\|c\|_{-1,1}$，$\zeta:=e^{i\nu}$。

对 $j_0\le a<b$，由 $\zeta^l=(\zeta^{l+1}-\zeta^l)/(\zeta-1)$ 分部求和，
$$\sum_{l=a}^{b-1}c_l\zeta^l=\frac{c_{b-1}\zeta^b-c_a\zeta^a-\sum_{l=a+1}^{b-1}(c_l-c_{l-1})\zeta^l}{\zeta-1}.$$
其中 $|c_{b-1}|\le\|c\|/a$，$|c_a|\le\|c\|/a$，$\sum_{l>a}|c_l-c_{l-1}|\le\|c\|\sum_{l\ge a}l^{-2}\le2\|c\|/a$。故 $|\sum_{l=a}^{b-1}c_l\zeta^l|\le4\|c\|/(ad)$。

这是 Cauchy 列，所以级数收敛，且 $|T_a|\le4\|c\|/(ad)$。

$jd\ge1$ 时，$\min\{\cdot\}=\frac1{jd}$，(1) 已成立。

$jd<1$ 时，令 $L:=\lceil1/d\rceil>j$，则
$$|T_j|\le\|c\|\sum_{l=j}^{L-1}\frac1l+|T_L|\le\|c\|\Bigl(1+\log\frac{L-1}j\Bigr)+\frac{4\|c\|}{Ld}\le\|c\|\Bigl(5+\log\frac1{jd}\Bigr),$$
因为 $L-1<1/d$，$Ld\ge1$。而 $x>1$ 时 $x>1+\log x$，所以此时 $\min\{\cdot\}=1+\log\frac1{jd}$，得 (1)。$\square$

**引理 3.2（啁啾尾和）.** 设 $\theta_\infty>0$，实数列 $\theta_l=\theta_\infty l^{-1/2}+\varrho_l$（$l\ge j_0$），$\varrho\in\mathcal S^{-1}_1$；令 $\Theta_l:=\sum_{k=j_0}^{l-1}\theta_k$。

存在常数 $K$，只依赖 $\theta_\infty$、$\|\varrho\|_{-1,1}$ 与 $j_0$，使对一切 $c\in\mathcal S^{-1}_1$、$\nu\in\mathbb R$ 与 $\sigma\in\{1,-1\}$：级数 $\sum_{l\ge j}c_le^{i(\nu l+2\sigma\Theta_l)}$ 收敛，并且对一切 $j\ge j_0$
$$\Bigl|\sum_{l\ge j}c_le^{i(\nu l+2\sigma\Theta_l)}\Bigr|\le K\|c\|_{-1,1}\,j^{-1/4}.\tag{2}$$

*证明.* 记 $\|c\|:=\|c\|_{-1,1}$，$E_l:=e^{i(\nu l+2\sigma\Theta_l)}$，$\phi_l:=\nu+2\sigma\theta_l$，于是 $E_{l+1}=e^{i\phi_l}E_l$。

*第 0 步（门槛）.* 有
$$\theta_l-\theta_{l+1}=\theta_\infty\bigl(l^{-1/2}-(l+1)^{-1/2}\bigr)-\Delta\varrho_l,$$
其中第一项在 $\frac{\theta_\infty}2(l+1)^{-3/2}$ 与 $\frac{\theta_\infty}2l^{-3/2}$ 之间，$|\Delta\varrho_l|\le\|\varrho\|_{-1,1}l^{-2}$。所以存在 $j_1\ge j_0$（只依赖 $\theta_\infty$、$\|\varrho\|_{-1,1}$、$j_0$），使 $l\ge j_1$ 时
$$\tfrac{\theta_\infty}5l^{-3/2}\le\theta_l-\theta_{l+1}\le\theta_\infty l^{-3/2},\qquad0<\theta_l\le\tfrac\pi{16}.\tag{3}$$
$j_0\le j<j_1$ 时，$\sum_{l=j}^{j_1-1}|c_l|\le\|c\|j_1\le\|c\|j_1^{5/4}j^{-1/4}$。所以只需对 $j\ge j_1$ 证明 (2)，最后把常数增大 $j_1^{5/4}$。

*第 1 步（块估计）.* 断言：存在只依赖 $\theta_\infty$ 的 $K_1$，使对 $N\ge j_1$ 与 $N\le a<b\le2N$，
$$\Bigl|\sum_{l=a}^{b-1}c_lE_l\Bigr|\le K_1\|c\|N^{-1/4}.\tag{4}$$

令 $\rho_l:=\mathrm{dist}(\phi_l,2\pi\mathbb Z)\in[0,\pi]$，$d_l:=|e^{i\phi_l}-1|=2\sin(\rho_l/2)\in[\frac2\pi\rho_l,\rho_l]$。

点 $e^{i\phi_l}=e^{i\nu}e^{2i\sigma\theta_l}$ 随 $l$ 在单位圆上单调移动。由 (3)，块内 $l\in[N,2N)$ 处相邻两点的角距 $\delta_l:=2(\theta_l-\theta_{l+1})$ 满足
$$\delta_-:=\tfrac{2\theta_\infty}5(2N)^{-3/2}\le\delta_l\le\delta_+:=2\theta_\infty N^{-3/2},$$
总角距不超过 $2\theta_N\le\pi/8$。

*情形 B：块内的点都离 $1$ 很远.* 若块内的点到 $1$ 的角距都超过 $\pi/2$，则 $d_l\ge2\sin\frac\pi4=\sqrt2$。由引理 3.1 证明中的分部求和（$\zeta^l$ 换为 $E_l$、$\zeta-1$ 换为 $e^{i\phi_l}-1$，余项同下文 $g_l$ 的估计），左端不超过 $K\|c\|/N$。

*情形 A：其余情形.* 此时块内一切 $\phi_l$ 到同一个点 $2\pi n_0$ 的角距都不超过 $\pi/2+\pi/8$，并且 $\rho_l=|\phi_l-2\pi n_0|$。

令 $\eta:=N^{-3/4}$，$I:=\{l\in[a,b):\rho_l<\eta\}$（坏集）。

**(i) 坏集.** $\phi_l$ 单调，所以 $I$ 是一段连续整数（可能为空），并且
$$\#I\le\frac{2\eta}{\delta_-}+1=\frac{5\cdot2^{3/2}}{\theta_\infty}N^{3/4}+1.$$
于是
$$\sum_{l\in I}|c_lE_l|\le\frac{\|c\|}N\,\#I\le\Bigl(\frac{15}{\theta_\infty}+1\Bigr)\|c\|N^{-1/4}.$$

**(ii) 其余部分.** $\rho_l$ 作为 $l$ 的函数是 V 形的：先减后增，或者单调。以 $I$（$I$ 为空时以 $\rho$ 的极小点）为界，$[a,b)\setminus I$ 分成至多两段连续整数。

$I$ 为空时 $\rho$ 在块内单调，极小点是端点。理由：由 (3)，$\theta_N=\sum_{l\ge N}(\theta_l-\theta_{l+1})\ge\frac{2\theta_\infty}5N^{-1/2}$，又 $\theta_N\le\frac\pi{16}$，所以 $\theta_\infty\le\frac{5\pi}{32}N^{1/2}$，$\delta_+\le\frac{5\pi}{16}N^{-1}<2\eta$。若相邻两点位于 $2\pi n_0$ 的两侧，它们都不在 $I$ 中时相距至少 $2\eta>\delta_+$，不可能。所以 $\phi_l-2\pi n_0$ 在块内不变号。

在每一段 $R=[s,t)$ 上，记 $m(l)$ 为 $l$ 到 $R$ 中靠近 $I$（或极小点）的那个端点的距离。每走一步，$\rho$ 至少增加 $\delta_-$，所以
$$\rho_l\ge\eta+m(l)\delta_-,\qquad d_l\ge\tfrac2\pi\bigl(\eta+m(l)\delta_-\bigr).$$

令 $g_l:=c_l/(e^{i\phi_l}-1)$。因 $E_{l+1}-E_l=(e^{i\phi_l}-1)E_l$，分部求和得
$$\sum_{l=s}^{t-1}c_lE_l=g_{t-1}E_t-g_sE_s-\sum_{l=s+1}^{t-1}(g_l-g_{l-1})E_l.$$

- **端点项.** $|g_l|\le\|c\|N^{-1}\cdot\frac\pi2\eta^{-1}=\frac\pi2\|c\|N^{-1/4}$。
- **差分项.** 由 $|c_l-c_{l-1}|\le4\|c\|N^{-2}$、$|c_{l-1}|\le2\|c\|N^{-1}$ 与 $|e^{i\phi_l}-e^{i\phi_{l-1}}|\le\delta_{l-1}\le\delta_+$，
$$|g_l-g_{l-1}|\le\frac{4\|c\|}{N^2d_l}+\frac{2\|c\|\delta_+}{N\,d_ld_{l-1}}.$$

每个 $m$ 值在一段中至多出现一次，$\min(m(l),m(l-1))$ 的每个值至多出现两次。由此得两个求和估计。

第一个：
$$\sum_{l\in R}\frac1{d_l}\le\frac\pi2\sum_{m=0}^N\frac1{\eta+m\delta_-}\le\frac\pi2\Bigl[\frac1\eta+\frac1{\delta_-}\log\Bigl(1+\frac{N\delta_-}\eta\Bigr)\Bigr]\le K N^{3/2}(1+\log N)$$
（$1/\eta=N^{3/4}$，$1/\delta_-=\frac{5\sqrt2}{\theta_\infty}N^{3/2}$，$N\delta_-/\eta=\frac{\theta_\infty}{5\sqrt2}N^{1/4}$）。

第二个：
$$\sum_{l\in R}\frac1{d_ld_{l-1}}\le2\Bigl(\frac\pi2\Bigr)^2\sum_{m\ge0}\frac1{(\eta+m\delta_-)^2}\le\frac{\pi^2}2\Bigl[\frac1{\eta^2}+\frac1{\eta\delta_-}\Bigr]\le KN^{9/4}.$$

所以 $\sum_{l}|g_l-g_{l-1}|\le K\|c\|\bigl(N^{-1/2}(1+\log N)+\theta_\infty N^{-5/2}N^{9/4}\bigr)\le K\|c\|N^{-1/4}$。

合并 (i)(ii) 两段得 (4)。

*第 2 步（求和）.* 对 $j\ge j_1$ 与 $J>j$，把 $[j,J)$ 分成二进块 $[2^qj,2^{q+1}j)\cap[j,J)$（$q=0,1,\dots$）。每块落在某个 $[N,2N)$ 中，$N=2^qj\ge j_1$。由 (4)，
$$\Bigl|\sum_{l=j}^{J-1}c_lE_l\Bigr|\le K_1\|c\|j^{-1/4}\sum_{q\ge0}2^{-q/4}\le7K_1\|c\|j^{-1/4}.$$
把 $j$ 换成任意 $J_1<J_2$，可知部分和是 Cauchy 列，所以级数收敛；令 $J\to\infty$ 即得 (2)。$\square$

**注 3.3.** 两点说明。
- **坏集即穿越窗口.** 第 1 步的坏集 $I$ 是驻相点（$\phi\equiv0$，即 $\nu\equiv\mp2\theta_l$）附近长 $O(N^{3/4})$ 的窗口，也就是路线 audit_four 的「参数共振穿越」。它对尾和的贡献 $O(N^{-1/4})$ 是 (2) 的主项。这个阶不可改进：$\nu=2\theta_{4j}$ 时，$j^{1/4}|\sum_{l=j}^{16j}l^{-1}E_l|$ 在 $j=10^2$ 到 $10^5$ 上停在 $1.2$ 到 $2.6$ 之间（§9 [T2]）。
- **不需要小除数下界.** 引理 3.2 对一切 $\nu$ 一致成立，不要求 $\nu$ 离开 $0$ 或 $\pi$。

## 4. 带振荡余项的等模对角系统

**引理 4.1.** 设 $j\ge j_0$ 时给定：

(a) 复符号 $\lambda\in\mathcal S^0_1$，$|\lambda_j|\ge\frac12$，$\theta_j:=\arg\lambda_j\in(0,\pi)$ 满足引理 3.2 的假设（$\theta_j=\theta_\infty j^{-1/2}+\varrho_j$，$\theta_\infty>0$，$\varrho\in\mathcal S^{-1}_1$）；

(b) $2\times2$ 复矩阵 $\mathfrak E_j=\sum_{\nu\in F}\mathfrak E^\nu_je^{i\nu j}$，其中：
- $F\subset\mathbb R$ 至多可数，$\nu\in F$ 时 $e^{i\nu}\ne1$；
- $\mathfrak e:=\sum_{\nu\in F}\|\mathfrak E^\nu\|_{-1,1}<\infty$，各元素的范数相加；
- $J\overline{\mathfrak E_j}J=\mathfrak E_j$，即 $(\mathfrak E_j)_{22}=\overline{(\mathfrak E_j)_{11}}$、$(\mathfrak E_j)_{21}=\overline{(\mathfrak E_j)_{12}}$。

令
$$D_j:=\mathrm{diag}(\lambda_j,\bar\lambda_j),\qquad x_j:=\frac{(\mathfrak E_j)_{11}}{\lambda_j},\qquad D'_j:=\mathrm{diag}\bigl(\lambda_j(1+x_j),\ \overline{\lambda_j(1+x_j)}\bigr).$$

则存在 $j_2\ge j_0$，以及只依赖 $(\lambda,\mathfrak E)$ 的 $2\times2$ 矩阵 $\widetilde Q_j$（$j\ge j_2$），满足：
- 对角元为零，$J\overline{\widetilde Q_j}J=\widetilde Q_j$；
- $\|\widetilde Q_j\|\le K\mathfrak e\,j^{-1/4}\le\frac12$，$|x_j|\le\frac12$；
- 对每个满足 $\sum_j\|P_j\|<\infty$ 的矩阵序列 $P$，
$$(I+\widetilde Q_{j+1})^{-1}(D_j+\mathfrak E_j+P_j)(I+\widetilde Q_j)=D'_j+P'_j,\qquad\|P'_j\|\le K\bigl(\|P_j\|+\mathfrak e^2j^{-5/4}\bigr).\tag{5}$$

$K$ 只依赖引理 3.2 中的常数、$\|\lambda\|_{0,1}$ 与下界 $|\lambda|\ge\frac12$。特别地 $\sum_j\|P'_j\|<\infty$。

*证明.* 令 $\mathfrak p_j:=\prod_{k=j_0}^{j-1}|\lambda_k|$，$\Theta_j:=\sum_{k=j_0}^{j-1}\theta_k$，
$$\Phi_j:=\prod_{k=j_0}^{j-1}D_k=\mathrm{diag}(\mathfrak p_je^{i\Theta_j},\mathfrak p_je^{-i\Theta_j}).$$

*旋转标架中的振荡项.* 令 $\mathfrak e_j:=\Phi_{j+1}^{-1}\mathfrak E_j\Phi_j$。逐元素计算：
- 对角元：$(\mathfrak e_j)_{11}=x_j$，$(\mathfrak e_j)_{22}=\bar x_j$；
- $(1,2)$ 元：
$$(\mathfrak e_j)_{12}=\frac{(\mathfrak E_j)_{12}\,\mathfrak p_je^{-i\Theta_j}}{\mathfrak p_{j+1}e^{i\Theta_{j+1}}}=b_j:=\sum_{\nu\in F}\beta^\nu_je^{i(\nu j-2\Theta_j)},\qquad\beta^\nu_j:=\frac{(\mathfrak E^\nu_j)_{12}e^{-i\theta_j}}{|\lambda_j|};$$
- $(2,1)$ 元：同理 $(\mathfrak e_j)_{21}=\bar b_j$。

$e^{-i\theta_j}/|\lambda_j|$ 属于 $\mathcal S^0_1$：它有界，差分为 $O(|\Delta\theta_j|+|\Delta|\lambda_j||)=O(j^{-1})$。所以由 O2 引理 4.3(a)，$\beta^\nu\in\mathcal S^{-1}_1$，$\|\beta^\nu\|_{-1,1}\le K\|\mathfrak E^\nu\|_{-1,1}$。

*Harris–Lutz 变换.* 由引理 3.2（$\sigma=-1$），每个 $\sum_{l\ge j}\beta^\nu_le^{i(\nu l-2\Theta_l)}$ 收敛，绝对值不超过 $K\|\beta^\nu\|j^{-1/4}$。令
$$q_j:=-\sum_{\nu\in F}\sum_{l\ge j}\beta^\nu_le^{i(\nu l-2\Theta_l)},\qquad Q_j:=\begin{pmatrix}0&q_j\\ \bar q_j&0\end{pmatrix}.$$
外层和绝对收敛，$|q_j|\le K\mathfrak e\,j^{-1/4}$，$q_{j+1}-q_j=b_j$，所以 $Q_{j+1}-Q_j=\mathfrak e^{\rm o}_j$（$\mathfrak e_j$ 的离对角部分）。

取 $j_2$ 使 $j\ge j_2$ 时 $K\mathfrak e\,j^{-1/4}\le\frac14$ 且 $|x_j|\le2\mathfrak e/j\le\frac12$。于是 $|q_j|\le\frac14$，$\|\widetilde Q_j\|=2|q_j|\le\frac12$（见下）。

令 $\mathfrak r_j:=\Phi_{j+1}^{-1}P_j\Phi_j$。它的 $(a,b)$ 元模为 $|(P_j)_{ab}|/|\lambda_j|$，所以 $\|\mathfrak r_j\|\le2\|P_j\|$。由 $\Phi_{j+1}^{-1}D_j\Phi_j=I$，
$$\Phi_{j+1}^{-1}(D_j+\mathfrak E_j+P_j)\Phi_j=I+\mathfrak e_j+\mathfrak r_j .$$
记 $\mathfrak e^{\rm d}_j:=\mathrm{diag}(x_j,\bar x_j)$。由 $Q_{j+1}-Q_j=\mathfrak e^{\rm o}_j$，有精确的展开
$$(I+\mathfrak e_j+\mathfrak r_j)(I+Q_j)=(I+Q_{j+1})+\mathfrak e^{\rm d}_j+\mathfrak r_j+(\mathfrak e_j+\mathfrak r_j)Q_j,$$
所以
$$(I+Q_{j+1})^{-1}(I+\mathfrak e_j+\mathfrak r_j)(I+Q_j)=I+\mathfrak e^{\rm d}_j+\mathfrak r'_j,\qquad \mathfrak r'_j:=\bigl[(I+Q_{j+1})^{-1}-I\bigr]\mathfrak e^{\rm d}_j+(I+Q_{j+1})^{-1}\bigl[\mathfrak r_j+(\mathfrak e_j+\mathfrak r_j)Q_j\bigr].\tag{6}$$
（§9 [S2] 数值核对 (6)。）

$|q|\le\frac12$ 时 $(I+Q)^{-1}=(I-Q)/(1-|q|^2)$，所以 $\|(I+Q)^{-1}\|\le4$，$\|(I+Q)^{-1}-I\|\le4|q|$。又 $\|\mathfrak e_j\|\le2\|\mathfrak E_j\|\le2\mathfrak e/j$，于是
$$\|\mathfrak r'_j\|\le K\bigl(\mathfrak e^2j^{-5/4}+\|P_j\|\bigr).$$

*回到原坐标.* 令 $\widetilde Q_j:=\Phi_jQ_j\Phi_j^{-1}=\begin{pmatrix}0&q_je^{2i\Theta_j}\\ \bar q_je^{-2i\Theta_j}&0\end{pmatrix}$，则 $J\overline{\widetilde Q_j}J=\widetilde Q_j$，$\|\widetilde Q_j\|=2|q_j|$。由 $\Phi_{j+1}(I+Q_{j+1})^{-1}\Phi_{j+1}^{-1}=(I+\widetilde Q_{j+1})^{-1}$ 与 (6)，
$$(I+\widetilde Q_{j+1})^{-1}(D_j+\mathfrak E_j+P_j)(I+\widetilde Q_j)=\Phi_{j+1}(I+\mathfrak e^{\rm d}_j+\mathfrak r'_j)\Phi_j^{-1}=D_j(I+\mathfrak e^{\rm d}_j)+P'_j,$$
其中 $P'_j:=\Phi_{j+1}\mathfrak r'_j\Phi_j^{-1}$。这里用了对角矩阵的可交换性：$\Phi_{j+1}\mathfrak e^{\rm d}_j\Phi_j^{-1}=D_j\mathfrak e^{\rm d}_j$。$P'_j$ 的 $(a,b)$ 元模为 $|(\mathfrak r'_j)_{ab}||\lambda_j|$。而 $D_j(I+\mathfrak e^{\rm d}_j)=D'_j$，得 (5)。$\square$

**注 4.2（对角部分为何不需要尾和）.** $\mathfrak e^{\rm d}$ 与 $D$ 都是对角的，所以被并入 $D'$，而不是用 Harris–Lutz 变换移去。这一步没有余项，因此对角振荡不需要任何可和条件。代价是 $D'$ 不再是光滑符号：它带振荡因子 $1+x_j$，相应的相位带漂移 $\sum\mathrm{Arg}(1+x_k)$（§7）。

如果对角部分也用 Harris–Lutz 处理（$Q^{\rm d}_j=-\sum_{l\ge j}\mathfrak e^{\rm d}_l$），就需要它的尾和收敛并且 $\sum_j\|\mathfrak e_j\|\|Q^{\rm d}_j\|<\infty$。由引理 3.1，这大致是 $\sum_\nu\|\mathfrak E^\nu\|\log^2(2+1/|e^{i\nu}-1|)<\infty$，比定理 7.1(d) 的条件还强。

## 5. 定理 C∞

### 5.1 平均系统

**引理 5.1.** 设 (L∞)，固定 $r\in\{0,1\}$。则存在 $j_3$ 与与 $z$ 无关的实矩阵序列 $\mathcal K_j$（$j\ge j_3$），使下列各条成立。

(a) **预剪切.** 令 $H_j:=\alpha_{m_j-1}g^{\rm sm}_j/s_{j-1}$，$g^{\rm sm}_j:=e^{\rm sm}_{m_j-1}-e^{\rm sm}_{m_j-2}$（O3U 引理 6.3′）。则 $H_j\to0$，并且
$$\widehat M_j(z):=(I+\mathrm{Nil}(H_{j+1}))\widetilde M_j(z)(I-\mathrm{Nil}(H_j))=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG^{\rm q}_j+E_j+\widehat R_j(z),\qquad\sum_j\|\widehat R_j(z)\|<\infty,$$
其中 $G^{\rm q}$、$E$ 同 O3CL (12)(13)。

(b) **一阶平均.** $\mathcal K_j:=L_j^{-1}T^{(1)}_j$，$L_j=I+\mathrm{Nil}(-\Pi_j)$，$T^{(1)}_j=I+\varepsilon_jY_j$（$Y$ 为 O3CL (14)）。$\mathcal K_j$ 与 $\mathcal K_j^{-1}$ 有界，第一行趋于 $(1,0)$，$\det\mathcal K_j\to1$。对每个 $z$，
$$\mathcal K_{j+1}^{-1}\widehat M_j(z)\mathcal K_j=\Lambda_j+E''^{\rm osc}_j+R''_j(z),\qquad\sum_j\|R''_j(z)\|<\infty,$$
其中：
- $\Lambda_j:=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$；
- $E''$ 为 O3CL (D3⁺) 的序列：实，元素属于 $\mathcal A^{-1}_1$，与 $z$ 无关；
- $E''^{\rm osc}:=E''-\langle E''\rangle$。

(c) **平均矩阵的特征数据.** $\Lambda_j$ 实，特征值 $\lambda^\pm_j=1+\frac12\mathrm{tr}\,\mathcal D_j\pm i\omega_j$ 为非实共轭对，$\mathcal D_j:=\varepsilon_j(\bar N_j-N_\infty)+\langle E''\rangle_j$（O3CL 定理 A‴ 第 4–6 步记为 $D_j$；本文件的 $D_j$ 专指引理 4.1 的对角矩阵）。并且：
- $\lambda^+\in\mathcal S^0_1$，$|\lambda^+_j|\ge\frac12$；
- $\theta_j:=\arg\lambda^+_j=\theta_\infty j^{-1/2}+\varrho_j$，$\theta_\infty:=\frac12\sqrt{\kappa k_\infty}$，$\varrho\in\mathcal S^{-1}_1$；
- $V_j=[v_j,\bar v_j]$（O3U 第 4 步的 $V_j$）满足 $V_j\in V_\infty+\mathcal S^{-1/2}_1$，其中 $V_\infty=\begin{pmatrix}1&1\\-\mu_\infty+i\sqrt{k_\infty}&-\mu_\infty-i\sqrt{k_\infty}\end{pmatrix}$，$\det V_\infty=-2i\sqrt{k_\infty}$；
- $\Lambda_jV_j=V_j\,\mathrm{diag}(\lambda^+_j,\lambda^-_j)$。

(d) **振荡项.** $\mathfrak E_j:=V_{j+1}^{-1}E''^{\rm osc}_jV_j$ 满足引理 4.1(b)：
- 频率集为 $E''$ 表示中的非零频率；
- 系数为 $\mathfrak E^\nu_j:=V_{j+1}^{-1}e^\nu_jV_j$，$\|\mathfrak E^\nu\|_{-1,1}\le K\|e^\nu\|_{-1,1}$。

(e) **可和余项.** 令 $P_j(z):=V_{j+1}^{-1}(V_j-V_{j+1})\,\mathrm{diag}(\lambda^\pm_j)+V_{j+1}^{-1}R''_j(z)V_j$，则 $\sum_j\|P_j(z)\|<\infty$，并且
$$V_{j+1}^{-1}\mathcal K_{j+1}^{-1}\widehat M_j(z)\mathcal K_jV_j=\mathrm{diag}(\lambda^+_j,\lambda^-_j)+\mathfrak E_j+P_j(z).$$

*证明.* (a) O3U 引理 6.3′ 及其证明 (v)，以及 O2 引理 6.3 的证明 (i)–(v)，其中的界都是逐点的：在 $j$ 处只涉及 $|k-m_j|\le3$ 的 $e^{\rm sm}_k$ 与 $t_k$。把 (24) 中的 $\eta$ 换为 $\eta_j:=\max_{|k-m_j|\le3}|e^{\rm sm}_k|$，各个估计逐字成立：
- $|H_j|\le K\eta_j\varepsilon_j$；
- $|\mathcal Q^{\rm sm}_{m_j}|/A_j\le K\eta_j/j$，$|\mathcal Q^{\rm sm,2}_{m_j}|/s_j\le K\eta_j/j$；
- O3U 证明 (ii) 中 $\Phi(\alpha,e^{\rm sm})/s_j-\Delta H_j=O(\eta_jj^{-3/2})$；
- (iii) 中 $|A_j-A^{\rm str}_j|$ 的界。

所以 O3U (25)(26)（即 O2 (31)–(33)，$G$ 换为 $G^{\rm q}$，见 O3CL §5.5 的预剪切）给出
$$\widehat M_j(z)=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG^{\rm q}_j+E_j+U_j+\widehat R_j,\qquad\|U_j\|\le K(\eta_j+\eta_{j+1})/j.$$
由 (H3⁺)，$\sum_j\eta_j/j\le K\sum_m|e^{\rm sm}_m|/m<\infty$，所以 $U$ 可和，并入 $\widehat R$。

$z$ 只进入 O3B (1) 的 $z\mathfrak n_j$。$\|\mathfrak n_j\|=O(j^{-3/2})$，$H$ 有界，所以这一项可和。$H_j\to0$ 由 $\varepsilon_j\to0$ 与 $e^{\rm sm}$ 有界。

(b) O3CL §5.5 已对这一分解验证了 (D1)–(D3⁺) 与 (A5)；这里 (A4) 以 $U\equiv0$ 成立。O3CL 定理 A‴ 的第 1、2 步只用 (D1)–(D3)、(A4)、(A5)，给出其 (5)：
$$\mathcal K_{j+1}^{-1}\widehat M_j\mathcal K_j=I+\varepsilon_j\bar N_j+E''_j+R''_j\qquad(U'=0).$$
$L_j$、$T^{(1)}_j$ 只由 $\Pi$、$Y$ 构成，实且与 $z$ 无关。$L_j^{-1}=I+\mathrm{Nil}(\Pi_j)$ 有界，第一行为 $(1,0)$，行列式为 $1$。$\varepsilon_jY_j\to0$（$Y$ 有界），所以 $T^{(1)}_j$ 在大 $j$ 处可逆，逆有界，第一行趋于 $(1,0)$，行列式趋于 $1$。把 $E''$ 写成 $\langle E''\rangle+E''^{\rm osc}$ 即得 (b)。

(c) O3U 第 4 步（含 (12)）在把 $\widehat N$ 换为 $\bar N$ 后逐字成立，这是 O3CL 定理 A‴ 第 4–6 步的说明。它给出：
- $\mathcal D_j$ 实，元素属于 $\mathcal S^{-1}_1$；
- 大 $j$ 时 $\Lambda_j$ 的特征值为 $1+\frac12\mathrm{tr}\,\mathcal D_j\pm i\omega_j$，$\omega_j>0$，$\omega_j/\varepsilon_j\in\sqrt{k_\infty}+\mathcal S^{-1/2}_1$；
- $V_j=V_\infty+\mathcal S^{-1/2}_1$，$\det V_\infty=-2i\sqrt{k_\infty}$。

由此推出所需的各条：
- 因 $\varepsilon_j=c_\varepsilon j^{-1/2}$，$c_\varepsilon=\frac{\sqrt\kappa}2$（O3CL §5.5），由 O2 引理 4.3(a) 得 $\omega_j-\theta_\infty j^{-1/2}\in\mathcal S^{-1}_1$。
- $\mathrm{tr}\,\mathcal D_j=\mathrm{tr}\langle E''\rangle_j\in\mathcal S^{-1}_1$（$\mathrm{tr}\,\bar N=\mathrm{tr}\,N_\infty=0$），所以 $\lambda^+=1+\frac12\mathrm{tr}\,\mathcal D+i\omega\in1+\mathcal S^{-1/2}_1\subset\mathcal S^0_1$。
- $\theta_j=\arctan\bigl(\omega_j/(1+\frac12\mathrm{tr}\,\mathcal D_j)\bigr)$。函数 $(x,y)\mapsto\arctan(x/(1+y))-x$ 在原点附近光滑，并且为 $O(|x||y|+|x|^3)$。对 $x=\omega\in\mathcal S^{-1/2}_1$、$y=\frac12\mathrm{tr}\,\mathcal D\in\mathcal S^{-1}_1$，它属于 $\mathcal S^{-3/2}_1$（O2 引理 4.3(a)(c)，逐个变量应用）。所以 $\theta_j-\omega_j\in\mathcal S^{-3/2}_1$。

(d) $E''^{\rm osc}$ 以 $E''$ 的表示去掉零频项为表示，频率 $\nu\in\mathbb T\setminus\{0\}$，所以 $e^{i\nu}\ne1$。$V_{j+1}^{-1}$、$V_j$ 的元素属于 $\mathcal S^0_1$，由 O3CL 引理 3.2(b)（符号乘积）得 $\mathfrak E^\nu\in\mathcal S^{-1}_1$ 与范数界。

共轭对称：$\bar V_j=V_jJ$，$E''^{\rm osc}$ 实，所以
$$\overline{\mathfrak E_j}=\bar V_{j+1}^{-1}E''^{\rm osc}_j\bar V_j=JV_{j+1}^{-1}E''^{\rm osc}_jV_jJ=J\mathfrak E_jJ$$
（§9 [S1]）。

(e) $V_{j+1}^{-1}\Lambda_jV_j=V_{j+1}^{-1}V_j\,\mathrm{diag}(\lambda^\pm_j)$，$\|V_{j+1}-V_j\|\le Kj^{-3/2}$，$V^{-1}$ 有界。$\square$

### 5.2 主定理

**定理 C∞.** 设 (L∞)，$r\in\{0,1\}$。把引理 4.1 应用于引理 5.1(c)(d) 的 $\lambda:=\lambda^+$ 与 $\mathfrak E$，得到 $\widetilde Q_j$、$x_j=(\mathfrak E_j)_{11}/\lambda^+_j$ 与 $D'_j=\mathrm{diag}(\lambda'_j,\bar\lambda'_j)$，$\lambda'_j:=\lambda^+_j(1+x_j)$（$j\ge j_*:=\max(j_2,j_3)$）。

(a) **图卡.** 令
$$\mathcal K'_j:=(I-\mathrm{Nil}(H_j))\,\mathcal K_jV_j(I+\widetilde Q_j)V_j^{-1},\qquad\Lambda'_j:=V_jD'_jV_j^{-1}.\tag{7}$$
则 $(\mathcal K'_j,\Lambda'_j,V_j)_{j\ge j_*}$ 是链 $r$ 的一张可容许图卡（O3B 定义 3.1）。它的相位与振幅（O3B (2)）为
$$\Theta'_j=\sum_{k=j_*}^{j-1}\arg\lambda'_k,\qquad\mathfrak p'_j=\prod_{k=j_*}^{j-1}|\lambda'_k|.$$

(b) **渐近数据.** O3B 定理 C(b)(c) 的结论成立：
- 存在 $\mathfrak p'_\infty>0$，使 $j^{3/4}\mathfrak p'_j\to\mathfrak p'_\infty$。
- 对每个 $z\in\mathbb C$ 与每个解 $u$，有唯一的 $(\mathcal A(u),\mathcal B(u))\in\mathbb C^2$ 使
$$u_j=j^{-3/4}\bigl(\mathcal A(u)\cos\Theta'_j+\mathcal B(u)\sin\Theta'_j\bigr)+o(j^{-3/4}).\tag{8}$$
- $u\mapsto(\mathcal A,\mathcal B)$ 是线性双射；实 $z$ 的实解给出实系数；$(\mathcal A,\mathcal B)(\bar u)=\overline{(\mathcal A,\mathcal B)(u)}$。
- 对 $z_1$ 处的解 $u$ 与 $z_2$ 处的解 $v$，
$$\lim_n\mathfrak W_n(u,v)=w_*\bigl(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v)\bigr),\qquad w_*=2\sqrt{\kappa k_\infty}.\tag{9}$$

(c) **衰减.** 每个解满足 $|u_j|\le K_uj^{-3/4}$。

*证明 (a).* 逐条核对 O3B 定义 3.1。

**$\mathcal K'$ 实且可逆、与 $z$ 无关.** $V_j(I+\widetilde Q_j)V_j^{-1}$ 为实：由 $\bar V=VJ$ 与 $J\overline{\widetilde Q}J=\widetilde Q$，
$$\overline{V(I+\widetilde Q)V^{-1}}=VJ(I+\overline{\widetilde Q})JV^{-1}=V(I+\widetilde Q)V^{-1}.$$
它可逆（$\|\widetilde Q\|\le\frac12$）。$I-\mathrm{Nil}(H_j)$ 与 $\mathcal K_j$ 实且可逆，所以 $\mathcal K'_j\in GL(2,\mathbb R)$。所用各量（$H$、$\Pi$、$Y$、$\Lambda$、$V$、$E''$、$\widetilde Q$）都与 $z$ 无关。

**(K1)** $\Lambda'_j$ 实：$\overline{VD'V^{-1}}=VJ\overline{D'}JV^{-1}=VD'V^{-1}$。它的特征值为 $\lambda'_j$ 与 $\bar\lambda'_j$。$|x_j|\le2\mathfrak e/j$，所以 $|\mathrm{Arg}(1+x_j)|\le2|x_j|$，而 $\theta_j\asymp j^{-1/2}$。于是大 $j$ 时 $\arg\lambda'_j=\theta_j+\mathrm{Arg}(1+x_j)\in(0,\pi)$，$\mathrm{Im}\,\lambda'_j>0$。此外 $\Lambda'_jV_j=V_jD'_j$。（必要时增大 $j_*$。）

**(K2)** 由引理 5.1(c)。

**(K3)** $\mathcal K'_jV_j=(I-\mathrm{Nil}(H_j))\mathcal K_jV_j(I+\widetilde Q_j)$。
- $I-\mathrm{Nil}(H_j)$ 的第一行为 $(1,0)$，行列式为 $1$。
- $\mathcal K_jV_j$ 的第一行趋于 $(1,0)V_\infty=(1,1)$（引理 5.1(b)(c)）。
- $\widetilde Q_j\to0$。

所以 $\mathcal K'_jV_j$ 的第一行趋于 $(1,1)$，$\det(\mathcal K'_jV_j)=\det\mathcal K_j\det V_j\det(I+\widetilde Q_j)\to-2i\sqrt{k_\infty}$。

**(K4)** $\lambda'_j\to1$，$\sum_j\arg\lambda'_j\ge\sum_j(\theta_j-2|x_j|)=+\infty$。

**(K5)** 由 (7)、引理 5.1(a)(e) 与引理 4.1，
$$\mathcal K'^{-1}_{j+1}\widetilde M_j(z)\mathcal K'_j=V_{j+1}(I+\widetilde Q_{j+1})^{-1}V_{j+1}^{-1}\mathcal K_{j+1}^{-1}\widehat M_j(z)\mathcal K_jV_j(I+\widetilde Q_j)V_j^{-1}=V_{j+1}\bigl(D'_j+P'_j(z)\bigr)V_j^{-1},$$
其中 $P'(z)$ 是引理 4.1 对 $P=P(z)$ 给出的可和序列。所以
$$\mathcal K'^{-1}_{j+1}\widetilde M_j(z)\mathcal K'_j-\Lambda'_j=(V_{j+1}-V_j)D'_jV_j^{-1}+V_{j+1}P'_j(z)V_j^{-1},$$
可和。

相位与振幅即 O3B (2)。$\square$

*证明 (b)(c).* O3B 定理 C(b)(c) 的证明（第 1–4 步与 (c) 的证明）只用到以下几样，不用 (L) 的其它任何部分：
- 一张固定的可容许图卡；
- O3B 引理 3.2；
- O2 引理 7.1 的 $P(z),Q(z)$ 与 $\mathfrak W_n(P,Q)=1$；
- 恒等式 O3B (5)、$s_n=2\sqrt\kappa n^{3/2}$、$A_j>0$。

所以对 (a) 的图卡逐字成立。(c) 由 (8)。$\square$

**注 5.2（与 O3B 定理 C 的关系；$\tau=0$）.**
- **谱线有限时.** $E''$ 只有有限个非零频率。若还有 $e^{\rm sm}\equiv0$（O3B 的 (L)），(8) 的相位 $\Theta'$ 与 O3B 的图卡相位只差一个收敛序列（O3B 命题 D3(b)）。
- **$\Lambda'$ 不再光滑.** 本文件的 $\Lambda'$ 不是光滑符号，它带振荡因子 $1+x_j$。O3B 定义 3.1 不要求光滑性，所以这无妨。
- **$\tau=0$ 与 $\eta$ 不必小.** (c) 表明：无结构余项可和时，O3CL 定理 B‴(i) 对可数谱线也可取 $\tau=0$。O3CL 中的 $\tau$ 来自把尾部 $E''_{\rm t}$ 当作无结构项；本文件改为精确积出它的对角部分，并用啁啾抵消处理离对角部分，因而没有指数损失。同时 $c_*\eta$ 的损失也一并去掉：证明只用 $U$ 可和（引理 5.1(a)），不经过 $c_*\eta<\frac14$。所以 (L∞) 含有 O3CL 判据不覆盖的大 $\eta$ 链，例如稀疏块上的大余项（复核人以 $\eta=3$ 作过对抗数值，结果与定理相符）。

**注 5.3（不可和余项可破坏边界值：共振例子；启发式与 `NUM`，不承重）.** 本注以启发式提示 (H3⁺) 不能换成 $e^{\rm sm}_m\to0$。（(H3′) 只要求 $\sup_m|e^{\rm sm}_m|\le\eta$，可取 $\eta=\sup_m|e^{\rm sm}_m|$；$e^{\rm sm}_m\to0$ 时把有限个首项移入 $t$，可使 $\eta$ 任意小。）以下各步只作量级推导，误差项没有全部控制，不作为命题主张。

取阿基米德链（无谱线，$e^{\rm str}=0$；$k_\infty=1$，$\mu_\infty=0$），并令
$$e^{\rm sm}_m=\eta_m(-1)^m\cos\bigl(\sqrt{2\kappa m}+\varphi\bigr),$$
其中 $\eta_m\ge0$ 有界、缓变。这时 $\Pi=\pi=0$，O3CL 的第一次平均可取 $Y=0$，$\mathcal K=I$；振荡只来自 $U$。

- **预剪切.** 记 $c_m:=\cos(\sqrt{2\kappa m}+\varphi)$。交错因子给出 $g^{\rm sm}_j=-(-1)^r(\eta_{m_j-1}c_{m_j-1}+\eta_{m_j-2}c_{m_j-2})$，又 $\sqrt{2\kappa m_j}=2\sqrt{\kappa j}+O(j^{-1/2})$，所以
$$\varepsilon_jH_j=-(-1)^r\eta_{m_j}\frac{\cos(2\sqrt{\kappa j}+\varphi)}j+O(j^{-3/2}).$$
同一交错因子使 $\Phi(\alpha,e^{\rm sm})_m=O(\sqrt m)$、$\Phi(e^{\rm sm},\alpha)_m=O(1)$，所以 $\mathcal U_j=O(j^{-3/2})$ 可和。于是 O3U (25) 的
$$U_j=(-1)^r\eta_{m_j}\frac{\cos(2\sqrt{\kappa j}+\varphi)}j\,\mathrm{diag}(1,-1)+O(j^{-3/2}).$$
- **特征标架.** 直接计算 $V_\infty^{-1}\mathrm{diag}(1,-1)V_\infty=J$（$V_\infty=\begin{pmatrix}1&1\\i&-i\end{pmatrix}$）。所以 $U$ 在 $\Lambda$ 的特征标架中只有离对角部分，误差 $O(j^{-3/2})$。
- **旋转标架.** 阿基米德链的图卡相位与规范相位 $\sqrt{\kappa j}$ 只差一个收敛序列（O3B 命题 D3(b)(d)）。于是引理 4.1 证明中的 $(1,2)$ 元为
$$b_j=\frac{(-1)^r\eta_{m_j}}{2j}\Bigl(e^{i\varphi'}+e^{-i(4\sqrt{\kappa j}+\varphi'')}\Bigr)+o(j^{-1}),$$
$\varphi',\varphi''$ 为常数。第二项是啁啾项，相位约为 $4\Theta_j$：对 $2\theta$（即 $2\theta_\infty$）应用引理 3.2 可以移去（须另核 $4(\sqrt{\kappa j}-\Theta_j)$ 的差分为 $O(j^{-3/2})$）。第一项不振荡，是**共振项**，任何 Harris–Lutz 变换都移不去。
- **结论（启发式）.** 旋转标架中的主部是 $I+\frac{|\beta_j|}j\begin{pmatrix}0&e^{i\psi}\\e^{-i\psi}&0\end{pmatrix}$，$|\beta_j|=\eta_{m_j}/2$，特征值为 $1\pm|\beta_j|/j$。所以两个基本解分别按
$$j^{-3/4}\exp\Bigl(\pm\sum_{k<j}\frac{\eta_{m_k}}{2k}\Bigr)$$
变化：
  - $\eta_m\equiv\eta$ 时为 $j^{-3/4\pm\eta/2}$。$\eta<\frac12$ 时两解仍属 $\ell^2$（启发式），但 (8) 不成立，没有 $j^{-3/4}$ 归一的边界值。
  - $\eta_m=A/\log m$ 时为 $j^{-3/4}(\log j)^{\pm A/2}$。这时 $e^{\rm sm}_m\to0$，$\sum_mm^{-1}|e^{\rm sm}_m|=\infty$；O3CL 定理 B‴(i) 对每个 $\tau>0$ 给出 $O(j^{-3/4+\tau})$ 与极限圆，(8) 仍不成立。

  两种情形中 Wronski 量都守恒，两解窗口二阶矩的 Gram 行列式被它钉住。被破坏的是系数的收敛：两解向增长方向对齐。这不是「带共同缓变因子」型的偏离：若一切解有公共的模因子 $\zeta_j$，则 $\mathfrak W_n\sim\zeta_n^2w_*(\cdots)$ 为常数，迫使 $\zeta_n^2$ 收敛。这一论证也是启发式的：计算 Wronski 量需要 $W$ 向量（含差分）层面的渐近，只有 $u_j$ 的标量渐近不够。
- **数值.** §9 [C] 的 C7（$\eta_m\equiv0.2$）与 C8（$\eta_m=1/\log m$）。
- **最弱可用形式.** 不可和情形下严格成立的是：O3CL 定理 B‴(i) 的界，以及 $c_*\eta<\frac14$（特别地 $e^{\rm sm}_m\to0$）时的两链极限圆；在极限圆时，O3B 注 5.2 的标架图卡及其上的 $U(2)$ 参数化（与 $\Gamma$ 交换者为 $U(1)^2$）。共振例子提示（启发式），不加结构条件时，带渐近意义的边界值不能指望。

## 6. 边界辛型与自伴延拓

**推论 6.1.** 设 (L∞)，每条链固定定理 C∞ 的图卡，或任一渐近相位（O3B 定义 5.3）。则下列结论成立：
- O3B 推论 3.5 的 (i)(ii)（振幅律；不含与 A-PR-ARCHIMEDEAN-WKB 的比较）；
- O3B 命题 D1 (i)–(vii)、定理 D2 (i)–(iv) 与注 5.1；
- O3B 命题 D3 的 (a)(b)(c) 与 (e) 的前半（$T^{(r)}_0$ 不下有界）；
- O3B 引理 D4。

$w_*=2\sqrt{\kappa k_\infty}$ 不变。

*证明.* 逐项核对这些证明所用的输入。
- **振幅律.** 推论 3.5(i)(ii) 只用 (8)(9)。
- **命题 D1.**
  - (ii) 用「解为 $O(j^{-3/4})$」：这里用定理 C∞(c)。
  - (iv) 用 $\mathrm{def}(\mathfrak J_0)=(1,1)$：由定理 C∞(c)，$z=i$ 处的一切解为 $O(j^{-3/4})$，属于 $\ell^2$，所以由 CLASSIC-JacobiDeficiency 亏指数为 $(1,1)$。$e^{\rm sm}\equiv0$ 时这也是 O3CL 定理 B‴(i) 的结论。另外用 von Neumann 理论（背景）。
  - (vii) 只用链坐标的代数。
  - 其余各项只用 (8)(9) 与 O2 引理 7.1。
- **定理 D2.** 用命题 D1、(8) 的双射性与 $P(\mu)$。
- **命题 D3(a)(b)(c).** 只用定义 5.3 与定理 C(b)。
- **命题 D3(e) 的前半.** 用 $a_m=m+O(\sqrt m)$。(L∞) 下 $|\delta_m|\le(\sum|C_k|)\sqrt m$，$e$、$t$ 有界，$\alpha_m=m+O(1)$，所以 $B_j=-8j^2+O(j^{3/2})\to-\infty$。
- **引理 D4.** 用命题 D1、定理 D2。

阿基米德部分不在推论内：O3B 引理 3.4、命题 D3(d)、D3(e) 的后半、定理 E、命题 F。$\square$

**注 6.2（与标架图卡、A-WEAK-SONIN-PHASE 的关系）.** O3B 注 5.2 的标架图卡对一切极限圆链成立，彼此相差 $GL(2,\mathbb R)$。定理 C∞ 把它规范到相差 $SO(2)$（O3B 命题 D3）：
- 若 $(\mathcal A_F,\mathcal B_F)(u)=([u,Q(0)],-[u,P(0)])$，则存在 $G\in GL(2,\mathbb R)$ 使 $(\mathcal A_F,\mathcal B_F)=G(\mathcal A,\mathcal B)$，而 $\det G=w_*^2\det[(\mathcal A,\mathcal B)(P(0))|(\mathcal A,\mathcal B)(Q(0))]=w_*$（因为 $[P(0),Q(0)]=w_*\det[\cdots]=1$）；
- A-WEAK-SONIN-PHASE（`THM-COND`）的 $t(c)=\lim[c,v]_n/[c,w]_n$ 是某个标架图卡下的斜率；在本类中它也是一个 Levinson 边界值比。

这只是比较，不承重。前提 (H*)(H**)（UNVER-LIMIT-CIRCLE-EXTENSION，`OPEN`）不因此结清。

**注 6.3（$z\ne0$ 归结为 $z=0$）.** 设某条极限圆链在 $z=0$ 处两个实解 $P(0)$、$Q(0)$ 的 $W$ 向量满足 $\|W_j\|\le Kj^{-3/4}$，并有 (8) 型的渐近，相位为某个 $\Theta^\circ$。则一切 $z$ 处的解都有同一相位 $\Theta^\circ$ 的 (8) 型渐近。

*证明.* 令 $\Phi^0_j:=[W_j(P(0))\,|\,W_j(Q(0))]$。由 O3B (5) 与 $\mathfrak W_n(P(0),Q(0))=1$，$\det\Phi^0_{n+1}=1/s_n$。所以
$$\|(\Phi^0_{n+1})^{-1}\|\le\|\Phi^0_{n+1}\|/|\det\Phi^0_{n+1}|\le Kn^{3/4}.$$
对 $z$ 处的解 $u$ 写 $W_j(u)=\Phi^0_jc_j$。由 O3B (1)，
$$c_{j+1}=\bigl(I+z(\Phi^0_{j+1})^{-1}\mathfrak n_j\Phi^0_j\bigr)c_j,$$
而 $\|(\Phi^0_{j+1})^{-1}\mathfrak n_j\Phi^0_j\|\le Kj^{3/4}j^{-3/2}j^{-3/4}=Kj^{-3/2}$，可和。所以 $c_j\to c_\infty$，$u\mapsto c_\infty$ 为双射，$W_j(u)=\Phi^0_j(c_\infty+o(1))$。

$u_j$ 是 $c_\infty$ 与 $P(0)$、$Q(0)$ 的线性组合，加上 $o(j^{-3/4})$，于是有同一相位的 (8)。$\square$

这一归结说明：带渐近意义的边界数据完全由 $z=0$ 的两个实解决定。定理 C∞ 的图卡本来就与 $z$ 无关（$z$ 只进入可和项），与此相容。

## 7. 相位：平均相位与漂移

**定理 7.1.** 设 (L∞)，取定理 C∞ 的图卡。令
$$\Theta_j:=\sum_{k=j_*}^{j-1}\theta_k\quad(\text{平均相位}),\qquad\vartheta_j:=\sum_{k=j_*}^{j-1}\mathrm{Arg}(1+x_k)\quad(\text{漂移}).$$

(a) 大 $j$ 时 $\arg\lambda'_j=\theta_j+\mathrm{Arg}(1+x_j)$，所以 $\Theta'_j=\Theta_j+\vartheta_j+c_0$，$c_0$ 为常数。

(b) $\vartheta_j=o(\log j)$。

(c) $\Theta$ 是渐近相位，当且仅当 $\vartheta_j$ 收敛。此时 $(\mathcal A,\mathcal B)[\Theta]=R_{-c}(\mathcal A,\mathcal B)[\Theta']$，其中 $c:=\lim(\Theta'_j-\Theta_j)$。

(d) 若 (C$_{\log}$)：$\sum_{\nu\in F\setminus\{0\}}\|e^\nu\|_{-1,1}\bigl(1+\log^+\frac1{|e^{i\nu}-1|}\bigr)<\infty$（$e^\nu$ 为 $E''$ 的表示系数），则 $\vartheta_j$ 收敛。

*证明.* (a) 由定理 C∞(a) 的 (K1) 部分。

(b) 给定 $\delta>0$，取有限集 $F_\delta\subset F\setminus\{0\}$，使 $\sum_{\nu\notin F_\delta}\|\mathfrak E^\nu\|\le\delta$。把 $x$ 分为 $x^{\rm h}$（$\nu\in F_\delta$）与 $x^{\rm t}$。
- 由引理 3.1，$\sum_kx^{\rm h}_k$ 收敛：有限个频率，系数 $(\mathfrak E^\nu_k)_{11}/\lambda^+_k\in\mathcal S^{-1}_1$。
- $|x^{\rm t}_k|\le2\delta/k$。
- $|\mathrm{Arg}(1+x)-\mathrm{Im}\,x|\le2|x|^2$（$|x|\le\frac12$），而 $\sum|x_k|^2<\infty$。

所以 $|\vartheta_j|\le C_\delta+2\delta\log j$；$\delta$ 任意，故 $\vartheta_j=o(\log j)$。

(c) $\Theta'$ 是渐近相位（定理 C∞(b)）。若 $\vartheta$ 收敛，则 $\Theta-\Theta'$ 收敛，由 O3B 命题 D3(a)（推论 6.1）知 $\Theta$ 是渐近相位，系数为旋转。反之，若 $\Theta$ 是渐近相位，由命题 D3(b)，$\Theta'-\Theta=\vartheta+c_0$ 收敛。

(d) 令 $a_\nu:=\|(\mathfrak E^\nu)_{11}/\lambda^+\|_{-1,1}\le K\|e^\nu\|_{-1,1}$。由引理 3.1，对每个 $\nu$，$S^\nu:=\sum_{k\ge j_*}(\mathfrak E^\nu_k)_{11}(\lambda^+_k)^{-1}e^{i\nu k}$ 收敛，尾和满足
$$|T^\nu_j|\le5a_\nu\Bigl(1+\log^+\frac1{|e^{i\nu}-1|}\Bigr),\qquad T^\nu_j\to0\ (j\to\infty).$$
由 (C$_{\log}$) 与控制收敛，$\sum_\nu T^\nu_j\to0$，$\sum_\nu|S^\nu|<\infty$。于是 $\sum_{k=j_*}^{j-1}x_k=\sum_\nu(S^\nu-T^\nu_j)$ 收敛：对固定的 $j$，关于 $\nu$ 绝对可和，可以交换求和次序。再由 (b) 证明中的 $|\mathrm{Arg}(1+x)-\mathrm{Im}\,x|\le2|x|^2$，$\vartheta_j$ 收敛。$\square$

**谱优控.** 为了从谱线数据判定 (C$_{\log}$)，记号如下。

对带表示 $(f^\omega)_\omega$ 的序列 $f$ 与 $\mathbb T$ 上的正原子测度 $\mathfrak m$，若对一切 $\omega$ 有 $\|f^\omega\|_{\mu,k}\le\mathfrak m(\{\omega\})$，写 $f\preccurlyeq_{\mu,k}\mathfrak m$。

由 O3CL 引理 3.2 与 (2) 得下列五条：
- (P1) 和：若 $f\preccurlyeq_{\mu,k}\mathfrak m$、$g\preccurlyeq_{\mu,k}\mathfrak m'$，则 $f+g\preccurlyeq_{\mu,k}\mathfrak m+\mathfrak m'$。
- (P2) 积：若 $f\preccurlyeq_{\mu,k}\mathfrak m$、$g\preccurlyeq_{\mu',k}\mathfrak m'$，则 $fg\preccurlyeq_{\mu+\mu',k}K\,\mathfrak m*\mathfrak m'$（$\mathbb T$ 上的卷积）。因为 $(fg)^\omega=\sum_{\nu+\nu'=\omega}f^\nu g^{\nu'}$，而 $\|f^\nu g^{\nu'}\|\le K\|f^\nu\|\|g^{\nu'}\|$。
- (P3) 符号乘积与平移 $S^{\pm1}$：保持 $\preccurlyeq K\mathfrak m$。
- (P4) 指标加倍 $f\mapsto(f_{2j+s})_j$：把 $\mathfrak m$ 推前到 $\nu\mapsto2\nu$，再乘 $K$。
- (P5) 原函数 O3CL (2)：若 $f\preccurlyeq_{\mu,1}\mathfrak m$，则 $\int f^{\rm osc}\preccurlyeq_{\mu,1}\mathfrak m^\flat$，$\mathfrak m^\flat(\{\omega\}):=\mathfrak m(\{\omega\})/|e^{i\omega}-1|$（$\omega\ne0$）。

**引理 7.2（$E''$ 的谱优控）.** 设 (L∞)，$d=\delta+e^{\rm str}$（变量 $m$）的表示频率为 $F_d$，系数范数 $a_\nu:=\|c^\nu\|_{1/2,3}$。令
$$\mathfrak M:=\delta_0+\sum_{\nu\in F_d}a_\nu\tilde w(\nu)\,\delta_{2\nu},\qquad\tilde w(\nu):=\begin{cases}1/|\cos(\nu/2)|,&\cos(\nu/2)\ne0,\\1,&\nu\equiv\pi\pmod{2\pi}.\end{cases}$$
它是 $\mathbb T$ 上的有限测度：由 (C)，$\mathfrak M(\mathbb T)\le1+K(\mathfrak C_w+\|e^{\rm str}\|)<\infty$。

则 O3CL §5.5 构造的 $E''$ 的每个元素满足 $E''_{ab}\preccurlyeq_{-1,1}K\,\mathfrak M^{*4}$。$K$ 只依赖 $\sigma$、$\lambda$、$r$、$\mathfrak M(\mathbb T)$、$F_e$（经其非零除数的下界）与所用光滑符号的范数；下文只用 $K<\infty$。

*证明.* 因 $\mathfrak M\ge\delta_0$，$a\le b$ 时 $\mathfrak M^{*a}\le\mathfrak M^{*b}$。下面按 O3CL §5.2–§5.5 与 O3U (19)–(21) 的构造逐层验证。

1. **一次块.** 由 (P4)，$d_{m_j+s}\preccurlyeq_{1/2,3}K\mathfrak M$（$|s|\le2$；$a_\nu\le a_\nu\tilde w(\nu)$）。$g$、$\Phi(d,\alpha)$、$\mathfrak b$（O3U (20)）、$X^{\rm lin}$ 都是 $d_{m_j+s}$ 的符号系数线性组合；$\Pi=-\mathfrak wg$、$\pi=\Pi-S\Pi$ 同理。所以它们都 $\preccurlyeq K\mathfrak M$，各自取相应的指标 $\mu$。
2. **原函数 $\mathcal P$.** 对谱线，$\Pi^{\rm a}$ 在 $2\nu$ 处的系数带因子 $e^{i\nu}-1$（O3CL (10) 与引理 5.1(b) 的显式系数）。对 $e^{\rm str}$，$e^{\rm str}_{m-1}-e^{\rm str}_{m-2}$ 在 $\nu$ 处的系数 $c^\nu_{m-1}e^{i\nu}-c^\nu_{m-2}$ 不带这一因子；但 $F_e$ 有限，$2\nu\not\equiv0$ 时除数 $|e^{2i\nu}-1|$ 有正下界 $d_e$。所以
$$S\Pi^{\rm a}\preccurlyeq_{0,3}K\sum_{\nu\in F_d\setminus F_e}a_\nu|e^{i\nu}-1|\,\delta_{2\nu}+K\sum_{\nu\in F_e}a_\nu\,\delta_{2\nu}.$$
由 (P5) 与 $|e^{2i\nu}-1|=|e^{i\nu}-1|\cdot2|\cos(\nu/2)|$，
$$\mathcal P=\textstyle\int(S\Pi^{\rm a})^{\rm osc}\preccurlyeq_{0,1}\frac K2\sum_{\nu\notin F_e}a_\nu\tilde w(\nu)\,\delta_{2\nu}+\frac K{d_e}\sum_{\nu\in F_e,\ 2\nu\not\equiv0}a_\nu\,\delta_{2\nu}\le K'\mathfrak M .$$
$2\nu\equiv0$ 的分量（$\nu\in\{0,\pi\}$）落在零频，不进入 $(\cdot)^{\rm osc}$。若 $2\nu\equiv2\nu'$（例如精确共振对 $\Omega_k+\Omega_l=\pi$ 给出 $2\Omega_k\equiv-2\Omega_l$），各分量分别满足这一界，由 (P1) 相加。
3. **二次块.** $h=d_{m_j}g_{j+1}$、$F=h/(\kappa j)$、$\varrho^{\rm q}$、$\varrho$（O3U (21) 的分子由符号、一次块与二次块组成）、$X^{\rm q}$、$\Pi^2$ 都 $\preccurlyeq K\mathfrak M^{*2}$（由 (P2)(P3)）。
4. **矩阵.** 各矩阵的元素：
   - O3CL (13) 的 $E$：$\preccurlyeq K\mathfrak M^{*2}$；
   - $L^{\pm1}$：$1$、$0$、$\pm\Pi$，$\preccurlyeq K\mathfrak M$（$1=\delta_0$）；
   - $G'$：$\Pi$、$1$、$-(1+\varrho^{\rm q}+\Pi^2)$、$-\Pi$，$\preccurlyeq K\mathfrak M^{*2}$；
   - O3CL (14) 的 $Y$：$\preccurlyeq K\mathfrak M^{*2}$；
   - $\bar N$：$\preccurlyeq K\delta_0$。
5. **合成.** $E''=L_{j+1}EL_j^{-1}+\varepsilon_j^2(G'Y-Y_{j+1}\bar N)$（O3CL (D3⁺)）。由 (P2)(P3)，$LEL^{-1}\preccurlyeq K\mathfrak M^{*4}$，$G'Y\preccurlyeq K\mathfrak M^{*4}$，$Y\bar N\preccurlyeq K\mathfrak M^{*2}\le K\mathfrak M^{*4}$。

各层都使用 O3CL 的「自然诱导的表示」，同频系数合并，(P1) 对合并成立。$\square$

**推论 7.3（谱线层面的对数权条件）.** 设 (L∞)，并且
$$\text{(C}^{\rm lines}_{\log}\text{)}\qquad\sum_{\omega\in\mathbb T\setminus\{0\}}\mathfrak M^{*4}(\{\omega\})\,\log\bigl(2+|e^{i\omega}-1|^{-1}\bigr)<\infty .$$
则 (C$_{\log}$) 成立，所以平均相位 $\Theta$ 是渐近相位。

由于 $\mathfrak M^{*4}(\{\omega\})=\sum_{\nu_1+\dots+\nu_4=\omega}\prod_q\mathfrak M(\{\nu_q\})$，(C$^{\rm lines}_{\log}$) 只要求：对一切和不为零的四元组（允许 $\nu_q=0$），$\prod_q\mathfrak M(\{\nu_q\})\cdot\log(2+1/|e^{i\sum\nu_q}-1|)$ 可和。

*证明.* 由引理 7.2，$\|e^\nu\|_{-1,1}\le K\mathfrak M^{*4}(\{\nu\})$；又 $1+\log^+(1/x)\le2\log(2+1/x)$。用定理 7.1(d)。$\square$

**引理 7.4（Gauss 有理点的 Liouville 下界）.** 对 $\gamma=p/q\in\mathbb Q_{>0}$（既约），令 $\Omega_\gamma:=4\arctan\gamma-\pi$。设 $\gamma_1,\dots,\gamma_n\in\mathbb Q_{>0}$，$m_1,\dots,m_n\in\mathbb Z$，$\omega:=2\sum_lm_l\Omega_{\gamma_l}$。若 $e^{i\omega}\ne1$，则
$$|e^{i\omega}-1|\ge2\prod_l(p_l^2+q_l^2)^{-2|m_l|}.\tag{10}$$

*证明.* $\frac{q+ip}{\sqrt{p^2+q^2}}=e^{i\arctan\gamma}$，所以 $e^{2i\Omega_\gamma}=e^{8i\arctan\gamma}=\bigl(\frac{q+ip}{q-ip}\bigr)^4$。这与 A-RESONANCE-FREQ-ARITH concl (a) 一致，§9 [S3] 核对。于是 $e^{i\omega}=\mathfrak a/\bar{\mathfrak a}$，其中
$$\mathfrak a:=\prod_l(q_l+i\,\mathrm{sgn}(m_l)p_l)^{4|m_l|}\in\mathbb Z[i].$$
所以
$$e^{i\omega}-1=\frac{\mathfrak a-\bar{\mathfrak a}}{\bar{\mathfrak a}}=\frac{2i\,\mathrm{Im}\,\mathfrak a}{\bar{\mathfrak a}}.$$
$e^{i\omega}\ne1$ 时 $\mathrm{Im}\,\mathfrak a$ 是非零整数，$|\mathrm{Im}\,\mathfrak a|\ge1$；而 $|\mathfrak a|=\prod_l(p_l^2+q_l^2)^{2|m_l|}$。$\square$

**推论 7.5（A 路线型线表）.** 设 (L∞)，并且：
- 谱线为 $\Omega_k=\Omega_{\gamma_k}$，$\gamma_k\in\mathbb Q\cap(1,\infty)$ 两两不同，没有 $\pi$ 线；
- $e^{\rm str}$ 的有限频率集 $F_e$ 中每个频率都是 $\sum_ln_l\Omega_{\gamma'_l}$ 型的整系数组合（$\gamma'_l\in\mathbb Q_{>0}$）。

记 $H(p/q):=\max(p,q)$。若
$$\sum_k|C_k|\,w(\Omega_{\gamma_k})\log\bigl(2+H(\gamma_k)\bigr)<\infty,\tag{11}$$
则 (C$^{\rm lines}_{\log}$) 成立，所以平均相位 $\Theta$ 是渐近相位。因 $w(\Omega_\gamma)=\frac{1+\gamma^2}{2\gamma}$（O3CL 推论 6.2），线表有界时 (11) 即 $\sum_k|C_k|\log H(\gamma_k)<\infty$。

*证明.* $\mathfrak M$ 的原子有三类：
- $0$；
- $\pm2\Omega_{\gamma_k}$，质量 $\le Ka_k\tilde w$，$a_k\le K|C_k|$；
- $\pm2\nu_e$（$\nu_e\in F_e$），有限个。

一个和 $\omega\not\equiv0$ 的四元组中，至多四个原子来自谱线或 $F_e$。由 (10)，且 $p^2+q^2\le2H^2$，
$$\log\bigl(2+|e^{i\omega}-1|^{-1}\bigr)\le K\Bigl(1+\sum_{\text{四元组中的谱线原子}}\log(2+H(\gamma_k))+L_e\Bigr),$$
其中 $L_e$ 是 $F_e$ 的组合所给出的有限常数。于是 (C$^{\rm lines}_{\log}$) 的和不超过
$$K\Bigl[\mathfrak M(\mathbb T)^4+4\,\mathfrak M(\mathbb T)^3\sum_k|C_k|w(\Omega_{\gamma_k})\log(2+H(\gamma_k))\Bigr]<\infty.\quad\square$$

**注 7.6（漂移的启发式，不承重）.** 设没有 $\pi$ 线（$\mu_\infty=0$，$k_\infty=1$，$V_\infty=\begin{pmatrix}1&1\\i&-i\end{pmatrix}$）。对实矩阵 $E$，$(V_\infty^{-1}EV_\infty)_{11}=\frac12(e_{11}+e_{22})+\frac i2(e_{12}-e_{21})$（§9 [S3]）。

对频率很小的一条线 $\Omega$，考察 $e_{12}-e_{21}$ 在链频率 $2\Omega$ 处的一次项：
- $\varepsilon^2\mathcal P$ 项：$e_{12}$ 与 $e_{21}$ 中 $\mathcal P$ 的线性部分都是 $-\varepsilon^2(\mathcal P_j+\mathcal P_{j+1})$（O3CL (14) 与 $G'Y-Y_{j+1}\bar N$ 的 $(1,2)$、$(2,1)$ 元），两者在差中精确相消；
- 带因子 $e^{i\Omega}-1$ 的项：$\varepsilon\varrho^{\rm lin}$、$\Pi$ 等，当 $\Omega\to0$ 时被压低；
- 剩下 $-\varepsilon_jX^{\rm lin}_j$，其 Fourier 系数约为 $\frac{\sqrt\kappa}{2\sqrt2}C/j$，对应的实序列约为 $\frac{\sqrt{2\kappa}}2C\cos(\cdot)/j$，不被压低。

于是 $\mathrm{Im}\,x_j\approx-\frac12\varepsilon_jX^{\rm lin}_j$。$\vartheta_j$ 中这条线的贡献约为
$$-\frac{\sqrt\kappa}{2\sqrt2}\,C\cos\varphi'\log\min(j,1/\Omega)+O(C).$$
冻结稿此处误为 $-\frac{\sqrt\kappa}{4\sqrt2}$，差 2 倍（复核 O3LR-02）。复核人的数值（`NUM`，不承重）：
- $\Omega=0$ 的线 $a_m=\alpha_m+c_0\sqrt m$ 使 $\widetilde M_j(0)$ 为光滑符号，其特征相位中 $\log j$ 的系数为 $-\frac{\sqrt{2\kappa}}4c_0$，四组参数四至五位一致；
- $\Omega=10^{-5}$、$C=0.3$ 的线在 $[10^3,10^4]$ 上实测 $-0.224$／单位 $\log j$（预测 $-0.2256$），并在 $j\gtrsim1/(2\Omega)$ 后饱和。

物理图像：在 $j\lesssim1/\Omega$ 的范围内，这条线像一条 $\Omega=0$ 的线，把局部 WKB 频率改变 $O(C/j)$，相位改变 $C\log j$。$\Omega=0$ 的部分在平均相位 $\Theta$ 中（经 $\langle E''\rangle$）；近 $0$ 的部分在 $\vartheta$ 中，累积到 $j\approx1/\Omega$ 为止。

所以若 $\sum_k|C_k|\log(1/\Omega_k)=\infty$ 且相位同号，例如 $\Omega_k=e^{-k^3}$、$C_k=k^{-2}$，可以预期 $\vartheta_j\asymp-(\log j)^{2/3}$ 发散，此时平均相位不是渐近相位。上述相消经完整复核人符号核对，系数经复核人数值核对（`NUM`）；它们都不是本文件的证明。本文件不主张漂移可以发散；§9 [M] 只在抽象模型中演示这一机制。

## 8. 实际 $(\mathcal P,\sigma)$ 的条件式

**定义（$(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$，本地命名，未证）.** 实际 $a_m:=a_m(\mathcal P,\sigma)$ 满足：存在满足 (C) 的标准形可数线表 $(C_k,\Omega_k,\varphi_k)_k$、$m_0$ 与实序列分解
$$a_m-\alpha_m(\sigma)-\delta_m=e^{\rm str}_m+e^{\rm sm}_m+t_m\qquad(m\ge m_0),$$
其中 $e^{\rm str}\in\mathcal T^0_3$（有限频率集），$e^{\rm sm}$ 有界且 $\sum_mm^{-1}|e^{\rm sm}_m|<\infty$，$t$ 有界且 $\sum m^{-1/2}|t_m|<\infty$。

与 O3CL §7 的输入比较：
- $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 蕴含弱形式 $(\mathrm S^{\infty,\rm w}_{\mathcal P,\sigma})$（取 $\eta=\sup|e^{\rm sm}|$）。
- 若还有 $e^{\rm sm}_m\to0$，它蕴含 $(\mathrm S^\infty_{\mathcal P,\sigma})$（对每个 $\eta$ 增大 $m_0$）。
- 例如余项为逐点 $O(m^{-1/2})$ 的无结构项时，两者都成立。
- O3B 推论 8.1 的 $(\mathrm S^0_{\mathcal P,\sigma})$ 是其谱线有限且 $e^{\rm sm}\equiv0$ 的特例。

**推论 8.1（`THM-COND`）.** 设 $\mathcal P$ 有限，$\sigma>0$，$\lambda>0$。

(a) 若实际 $a_m(\mathcal P,\sigma)$ 满足 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$，则 (L∞) 成立（O3U 引理 3.1′ 保证 $a_m>0$、$b_n=0$）。于是定理 C∞、推论 6.1、定理 7.1 对实际 $T_0$ 成立：
- 两链都有带渐近意义的边界数据；
- 自伴延拓按 $U(2)$ 参数化，与 $\Gamma$ 交换者为 $U(1)^2$。

若线表还满足 (C$^{\rm lines}_{\log}$)，平均相位就是渐近相位。

(b) 若只满足 $(\mathrm S^\infty_{\mathcal P,\sigma})$（无结构余项可任意小，但不一定可和）且 $C_\pi^2<2\pi\lambda^2$，则 O3CL 推论 7.1(a) 给出两链极限圆，定理 D2 在标架图卡下成立（O3B 注 5.2）。本文件对此不给出带渐近意义的边界值；注 5.3 提示，没有进一步的结构，这样的边界值一般不能指望（启发式）。

*证明.* (a) 由定义，(H1′)–(H4′)（以 $\eta=\sup|e^{\rm sm}|$）与 (H3⁺) 成立；用定理 C∞、推论 6.1、定理 7.1、推论 7.3。(b) 由 O3CL 推论 7.1(a) 与 O3B 注 5.2。$\square$

**$\{2,3\}$（$\sigma=\frac12$）的读数.** 推论 8.1(a) 所需的前提及其状态：
- **频率律.** 对 $d_n$ 的频率律是 A-JACOBI-RESONANCE（`CONJ`）。A-FREQ-IS-GUDERMANN 的频率律是 THM，但只关于驱动项 $\mathcal C^{(k)}_{nn}$，不是关于 $d_n$。
- **支撑.** 主集 $\{2,3,6,\frac32\}$ 加近 1 族（A-CLOSURE-DEFECT，`NUM`）。
- **振幅.** 绝对可和、为常数，这是假设。
- **余项.** 单素数情形，A-RESONANCE-SPECTRUM（`NUM`）在 $n\le10^3$ 内测得二次谐波加 $O(n^{-1/2})$，$j\ge3$ 的谐波未分辨。
  - 二次谐波的频率 $2\Omega_p=\Omega_{\gamma_2}$ 是有理型频率（A-FREQ-IS-GUDERMANN Cor 5.2）。
  - 若 $O(n^{-1/2})$ 是逐点的无结构界，它满足 (H3⁺)。
  - $|\mathcal P|\ge2$ 的余项结构没有测量。
- **单素数主线的余下一步.** UNVER-RESONANCE-LAST-STEP（`OPEN`）。

在这些前提下的读数：
- 没有 $\pi$ 线，$k_\infty=1$；(C) 等价于 $\sum_\gamma|C_\gamma|\gamma<\infty$。
- 定理 C∞ 给出两链的渐近边界数据。
- 若再有 $\sum_\gamma|C_\gamma|\gamma\log(2+H(\gamma))<\infty$（近 1 族 $\gamma=2^a/3^b$ 或 $3^b/2^a$ 的高为 $\max(2^a,3^b)$，即对指数的对数矩），且 $e^{\rm str}$ 的频率为有理型，则由推论 7.5，平均相位就是渐近相位。

关于算术的几点说明：
- **不需要 Baker 型输入.** 这里不需要 O3F 引理 1.3 的 Baker 间隙，也不需要 CLASSIC-BakerLinearForms。
- **零频组合.** 精确关系 $\Omega_2+\Omega_3=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$（A-RESONANCE-FREQ-ARITH）给出零频组合（§9 [D]），它们进入 $\langle E''\rangle$，不进入漂移。
- **最小非零除数.** §9 [D] 在 $r\le4$ 的组合中测得最小非零的 $|e^{i\omega}-1|$ 为 $6.5\times10^{-7}$，(10) 对一切组合成立（$|\mathrm{Im}\,\mathfrak a|\ge24$）。

这些都是条件式，不改变实际链的条件性。延拓选择仍缺 (M1)–(M4)：由推论 6.1 与 O3B 命题 D3(c)，渐近数据本身不挑选延拓。

**注 8.2（对 O3CL §2 audit_two 行的更正，不承重）.** O3CL 的 audit_two 行写道：一般组合是 $\log e^{i\Omega_\gamma}$ 的线性型，CLASSIC-BakerLinearForms 的常数对无穷多个 $\gamma$ 不一致，需要带高度依赖的有效形式（不在 91-SOURCES）。

这一判断对 Baker 型下界本身成立，但 audit_two 并不需要它：
- audit_two 所需的是有界阶（$r\le4$）组合的下界；
- $e^{i\omega}\in\mathbb Q(i)$ 是单位圆上的 Gauss 有理点，初等的 Liouville 型下界 (10) 已经给出 $|e^{i\omega}-1|\ge2\prod(p^2+q^2)^{-2}$，只多项式地依赖于所含 $\gamma$ 的高。

所以对 A 路线有理线表，audit_two 的加权可和性 $\sum\|e^\omega\|/|e^{i\omega}-1|<\infty$ 只需要振幅的多项式矩条件，例如 $\sum_\gamma|C_\gamma|\gamma H(\gamma)^4<\infty$ 加上 $F_e$ 的相应条件。

O3F 引理 1.3 处理的是另一个问题：$\mathcal P$-单位与整数的间隙，那里的组合系数无界，确实需要 Baker。本更正不影响 O3CL 的任何定理。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-clbd-check.py`，输出 `route-c/evidence/route-c-o3-clbd-check.out.txt`（numpy、sympy、mpmath；[S3]、[D] 用精确整数；约 7.5 分钟）。

完整复核所审的版本另存为 `route-c/evidence/route-c-o3-clbd-check.frozen.py` 与 `route-c/evidence/route-c-o3-clbd-check.frozen.out.txt`。处置 O3LR-07 时，现行脚本只改了 [M]、[T2] 锐性行的标签，并在 [D] 中加印零频的分类；其余输出与审定版逐字节相同（计时除外）。

**[C] 的记号.** 每条链取 $z=0$ 处两个实解 $u$（$x_1=1$，$y_0=0$）与 $v$（$x_1=0$，$y_0=1$），以及 $z=5$ 处的 $v_5$。
- 窗口二阶矩 $M_{ab}(J):=\operatorname{mean}_{J\le j<2J}j^{3/2}a_jb_j$，窗口 $J=10^4,\,5\cdot10^4,\,2\cdot10^5,\,4.9\cdot10^5$。
- Gram 比 $G(J):=4(M_{uu}M_{vv}-M_{uv}^2)w_*^2/\mathfrak W(u,v)^2$。由 (8)(9)，类内 $G(J)\to1$。
- 包络比 $\mathrm{env}(J):=\max_{\rm window}j^{3/4}|u_j|/\sqrt{2M_{uu}(J)}$，类内趋于 $1$。
- 斜率 $s_{ab}$：$\log M_{ab}$ 对 $\log J$ 的最小二乘斜率；$p_{ab}$：对 $\log\log(1.5J)$ 的斜率。边界值存在时两者都趋于 $0$。
- 相关系数 $\rho(J):=M_{uv}/\sqrt{M_{uu}M_{vv}}$。
- 跨 $z$ 的 Wronski 量 $\mathfrak W_n(u,v_5)$，$n=10^4,10^5,10^6$。

**判读.** $G$ 对相位不敏感，并且被 Wronski 量的守恒钉住：它检验的是 $w_*$ 的值，不检验边界值的存在。C7、C8 中 (8) 不成立而 $G$ 仍约为 $1$，正说明这一点。边界值的存在由 $s$、$p$ 趋于 $0$ 与 $\rho$ 的稳定来检验。

| 节 | 对象 | 结果 | 对照的陈述 |
|---|---|---|---|
| [S1] | 实矩阵 $A$、$V=[v,\bar v]$：$\overline{V^{-1}AV}=J(V^{-1}AV)J$，200 组随机样本 | 最大误差 $2.2\times10^{-12}$ | 引理 5.1(d) 的共轭对称 |
| [S2] | 恒等式 (6)，200 组随机样本 | 最大误差 $3.2\times10^{-15}$ | 引理 4.1 |
| [S3] | $e^{i\Omega_\gamma}=-((q+ip)/(q-ip))^2$（实测线表的 7 个 $\gamma$）；$(V_\infty^{-1}EV_\infty)_{11}$ 的公式（sympy） | 全部成立；差为 $0$ | 引理 7.4；注 7.6 |
| [T1] | $c_l=1/l$（$\lVert c\rVert_{-1,1}=1$），$\nu\in[10^{-6},\pi]$ 的 11 个值，$j\le3\times10^4$：$\lvert T_j\rvert$ 与 (1) 中 $\min\{\cdot\}$ 之比 | 比值在 $[0.648,1.386]$ 内 | 引理 3.1（常数 $5$） |
| [T2] | $\theta_l=\theta_\infty l^{-1/2}+0.3/l$，$c_l=1/l$，$N\le10^7$，151 个 $\nu$（含 109 个驻相值）：$\sup_{\nu,N}j^{1/4}\lvert\sum_{l=j}^{N-1}c_lE_l\rvert$ | $j=10$ 至 $10^5$：$\theta_\infty=0.5$ 时 $3.29$–$4.34$，$\theta_\infty=2$ 时 $1.94$–$2.25$ | 引理 3.2 |
| [T2] 锐性 | $\nu=2\theta_{4j}$：$j^{1/4}\lvert\sum_{l=j}^{16j}c_lE_l\rvert$ | $j=10^2$ 至 $10^5$：$\theta_\infty=0.5$ 时 $1.93$–$2.62$，$\theta_\infty=2$ 时 $1.21$–$1.35$ | 注 3.3：$j^{-1/4}$ 不可改进 |
| [M] | 抽象模型 $z_{j+1}=(D_j+\mathfrak E_j)z_j$：$\theta_j=0.8j^{-1/2}$，$\lvert\lambda_j\rvert=1-\frac3{4j}$，频率 $2^{-n}$（$n\le24$）与 $0.7$，系数约为 $n^{-2}/j$；$\Gamma_j:=\prod_{k<j}(1+x_k)$ | $(\Gamma^{-1}\Phi^{-1}z)_1$ 在 $j=10^4$ 至 $4\times10^6$ 内变化 $2.4\times10^{-3}$（$j\ge10^5$ 后 $4\times10^{-4}$），停在 $0.9768+0.047i$；同期 $\arg\Gamma_j$ 从 $-0.119$ 漂到 $-0.150$，$\arg(\Phi^{-1}z)_1$ 从 $-0.073$ 漂到 $-0.102$，两者的漂移（$-0.031$ 与 $-0.029$）相符 | 引理 4.1；定理 7.1(a)：漂移是显式的对角因子 |
| [C] C1 | $\{2,3\}$ 型代理：A-CLOSURE-DEFECT（`NUM`）的 7 条线（振幅 $0.570,\dots,0.016$），加 8 条近 1 线（最佳逼近 $2^a/3^b$，振幅 $0.016\cdot0.35^k$），任取相位；$\sigma=\frac12$，$\lambda=0.2$ | 两链：$G\in[0.99972,1.00000]$，最后窗口为 $1.00000$；$\mathrm{env}\in[1.0005,1.0033]$；$\lvert s\rvert\le0.0036$，$\lvert p\rvert\le0.042$；最后两窗口 $M$ 的相对变化 $\le3.9\times10^{-3}$，$\rho$ 的变化 $\le1.7\times10^{-3}$ | 定理 C∞(b)(c)，$w_*=2\sqrt\kappa$ |
| [C] C2 | 12 条近 0 线，$C_k=0.6/k^2$，$\Omega_k=e^{-k^{3/2}}$；$\sigma=\frac12$，$\lambda=0.3$ | $G\in[1.00001,1.00015]$；$\mathrm{env}\in[0.9992,1.0021]$；$\lvert s\rvert\le0.0012$；相对变化 $\le8.1\times10^{-4}$ | 同上；近 $0$ 族不需要小除数下界 |
| [C] C3 | 25 对紧邻线（间距 $10^{-3}\cdot2^{-k}$）加 40 条近 $\pi$ 线（$C_k=0.25/k^3$，$\Omega_k=\pi-0.6/k$），另一条无 $\sqrt m$ 因子的线；$\sigma=\frac32$，$\lambda=0.3$ | $G\in[0.99995,1.00005]$；$\mathrm{env}\in[1.0010,1.0128]$；$\lvert s\rvert\le0.0010$；相对变化 $\le1.4\times10^{-3}$ | 同上；$\sigma\ne\frac12$ |
| [C] C4 | $\pi$ 线 $C=0.3$ 加 40 条近 $\pi$ 线与 12 条近 0 线；$\sigma=\frac12$，$\lambda=0.3$，$k_\infty=0.8408$ | $G\in[0.99813,1.00191]$，最后窗口 $\lvert G-1\rvert\le2.8\times10^{-4}$；$\mathrm{env}\in[1.0007,1.0071]$；$\lvert s\rvert\le0.0014$；相对变化 $\le3.1\times10^{-4}$ | 同上，$w_*=2\sqrt{\kappa k_\infty}$ |
| [C] C5 | C1 加 $e^{\rm sm}_m=0.8\,\xi_mm^{-1/2}$（$\xi_m$ 独立，$U(-1,1)$），满足 (H3⁺) | 与 C1 相同到所印位数（$G$、$\mathrm{env}$、$s$、$p$） | 定理 C∞ 的 (H3⁺) 部分 |
| [C] C6（越界） | C1 加 $e^{\rm sm}_m=0.8\,\xi_m$（独立同分布，$\eta=0.8$，(H3⁺) 不成立） | 仍稳定：$G\in[0.99963,1.00000]$，$\lvert s\rvert\le0.0035$，相对变化 $\le3.9\times10^{-3}$ | 不在定理内；只提示（单一实现）独立噪声的随机抵消可能使它有效可和，未证 |
| [C] C7（越界，阴性对照） | 无谱线，$e^{\rm sm}_m=0.2(-1)^m\cos\sqrt{2\kappa m}$；$\sigma=\frac12$，$\lambda=0.3$ | $s\in[0.166,0.198]$（预测 $0.2$）；$\rho$：$+0.925\to+0.984$（$r=0$），$-0.887\to-0.974$（$r=1$）；最后两窗口 $M$ 的相对变化 $0.18$–$0.20$；$G\in[1.00005,1.00296]$ | 注 5.3：两解为 $j^{-3/4\pm0.1}$，(8) 不成立，$G$ 仍约为 $1$ |
| [C] C8（越界，阴性对照） | 无谱线，$e^{\rm sm}_m=(-1)^m\cos\sqrt{2\kappa m}/\log m$（$e^{\rm sm}_m\to0$） | $p\in[0.69,0.93]$（预测 $1$），$s\in[0.060,0.081]$；$\rho$：$+0.915\to+0.955$，$-0.884\to-0.935$；相对变化 $0.054$–$0.068$；$G\in[0.99963,1.00099]$ | 注 5.3：$j^{-3/4}(\log j)^{\pm1/2}$ |
| [C] 各例 | $\mathfrak W(u,v)$ 的守恒；跨 $z$ 的 $\mathfrak W_n(u,v_5)$ | 守恒到 $1.8\times10^{-13}$；$n=10^5$ 到 $10^6$ 的相对变化 $\le1.9\times10^{-2}$，增量递减 | 定理 C∞(b) 的跨 $z$ 极限（越界例中只反映 $\ell^2$） |
| [D] | $\{2,3\}$ 线表（7 条实测线加 4 条近 1 线，$a\le84$）的 $r\le4$ 阶带号组合，精确 Gauss 整数 | 18590 个组合（按「可重复多重集×符号向量」计），366 个精确零频：308 个是纯粹的 $\pm\gamma$ 相消（各 $\gamma$ 的净重数为 $0$），58 个来自真正的关系（如 $\Omega_2+\Omega_3=\pi$），其中 10 个不含相消对（按不同的带号多重集计，零频为 109 个：77＋22＋10，增量复核人的计算）；非零组合中 $\min\lvert\mathrm{Im}\,\mathfrak a\rvert=24$；最小非零 $\lvert e^{i\nu}-1\rvert=6.5\times10^{-7}$ | 引理 7.4、§8 |

**C7、C8 的补充.** 预测值来自注 5.3 的启发式：$M_{uu}\propto j^{2\lvert\beta\rvert}$，C7 中 $2\lvert\beta\rvert=0.2$；C8 中 $M_{uu}\propto(\log j)^{1}$。一般解兼有增长与衰减两个分量，所以有限窗口内拟合的斜率略低于预测值。$\rho\to\pm1$ 是两解向增长方向对齐。

## 10. 障碍记录（替代路线库 §8 模板）

- **原目标及精确量词.** 主计划 O3 行的「边界型、延拓数据」。本子命题（候选 (c∞)）：对 (L∞) 类，在一切 $\sigma>0$、$\lambda>0$ 与两条链 $r\in\{0,1\}$ 上，给出与 $z$ 无关的 Levinson 型边界数据、边界辛型与 $U(2)$／$U(1)^2$ 参数化。(L∞) 指 O3CL 的 (H1′)、(H2∞)（含 (C)）、(H3′)、(H4′)，加 (H3⁺)，且 $C_\pi^2<2\pi\lambda^2$。
- **断点位置与目前最强的严格结论.**
  - 无条件：定理 C∞、推论 6.1、定理 7.1。在 (C) 与可和的无结构余项下，可数谱线类每条链都有可容许图卡、带渐近意义的边界数据、边界辛型与 $U(2)$／$U(1)^2$ 参数化；$\tau=0$，且不要求 $c_*\eta<\frac14$；漂移 $\vartheta=o(\log j)$；平均相位是渐近相位当且仅当 $\vartheta$ 收敛，(C$_{\log}$) 是充分条件。
  - 条件：推论 8.1。
  - 断点：
    - 漂移在本类链上是否可能发散；
    - 不可和的 $e^{\rm sm}$（注 5.3 提示一般没有 $j^{-3/4}$ 归一的边界值，启发式与 `NUM`）；
    - 临界情形与 (C) 不成立的配置；
    - $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$；
    - 延拓选择 (M1)–(M4)。
- **障碍类型及证据强度.** 条件式。漂移发散只有启发式（注 7.6）与抽象模型（§9 [M]）。不可和余项破坏边界值只有启发式与数值（注 5.3，§9 C7、C8），未证。
- **路线 audit_one（选择）.**
  - 关键引理：引理 3.1、3.2、4.1、5.1，定理 C∞。
  - 输入：O3CL 定理 A‴ 第 1、2 步在 (L∞) 下的输出。
  - 损失：相位带显式漂移。
  - 不换对象。
  - 已检验到：定理 C∞、推论 6.1、定理 7.1 完成。
  - 下一步：判定漂移能否发散（以注 7.6 中修正后的系数为起点，构造 $\sum|C_k|\log(1/\Omega_k)=\infty$ 且相位同号的例子）；或把注 5.3 的共振例子做成严格命题（需要阿基米德链图卡相位收敛到规范相位的速率，以及共振项造成二分（dichotomy）时的离散 Levinson 型论证）。注 5.3 的启发式论证提示「带共同缓变因子」型的弱渐近被 Wronski 守恒排除；这未证，需要 $W$ 向量层面的渐近。
- **路线 audit_two（全频率二阶平均）.**
  - 与 audit_one 的机制差异：解全频率同调方程，得到光滑 $\Lambda$。
  - 输入：倒数权可和性；对 A 路线有理线表只需多项式矩（注 8.2）。
  - 损失：条件强。
  - 不换对象。
  - 已检验到：它蕴含 (C$_{\log}$)，结论被 audit_one 覆盖。
  - 下一步：无。
- **路线 audit_four（绝热穿越）.**
  - 与 audit_one 的机制差异：以绝热不变量代替啁啾抵消。
  - 在 audit_one 中由引理 3.2 的驻相块实现。
  - 下一步：若处理 O3CL §8 的 (C) 不成立的近 $\pi$ 族（候选 (b″)），需要另作穿越估计；那里的放大来自 $\pi-\Omega_k\to0$ 的一阶项，不是这里的二阶尾部。
- **排除的路线及理由.**
  - audit_three（不旋转的 Harris–Lutz）：余项需要幂权 $\sum_\nu\|e^\nu\||e^{i\nu}-1|^{-1/2}<\infty$，劣于 audit_one；
  - audit_five（标架图卡与常数变易）：没有渐近意义，只用于注 6.3 的归结；
  - audit_six（有限谱线截断加扰动）：尾部谱线在传递矩阵中产生 $O(1)$ 的 $\mathrm{Nil}$ 项，被阻断（O3CL audit_five）；
  - audit_seven（Prüfer 相位–振幅）：与 audit_one 等价，漂移即缓变相位修正。
- **本次记录选择继续的路线与依据.** audit_one：在现有输入下它不需要任何频率条件或小除数下界，并给出最强的结论（§2）。
- **本次记录实际完成的证明或反证及其文件位置.** 本文件 §3–§8：引理 3.1、3.2、4.1、5.1，定理 C∞，推论 6.1，注 6.3，定理 7.1，引理 7.2、7.4，推论 7.3、7.5，推论 8.1。注 5.3、7.6 只是启发式。
- **尚未解决的最小断点.**
  1. 漂移的发散性；
  2. 不可和的 $e^{\rm sm}$（含 $e^{\rm sm}_m\to0$ 的情形；注 5.3）；
  3. 临界情形；
  4. (C) 不成立（audit_six／(b″)）；
  5. $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$；
  6. (M1)–(M4)。
- **原目标是否结清.** 本子命题在其范围内结清。O3 的原目标没有结清：O3 保持 `partially_proved`，正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。
- **登记事项（Z1）.**
  - 推论 8.1 的输入 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 是本地命名，拟在 Z1 登记为 UNVER，并在推论的 hyp 中点名。
  - 注 8.2 对 O3CL audit_two 行的更正，拟在 Z1 时一并处理。
- **建议下一项研究任务及可直接发送的提示词.** 见处置文件 §5。

## 11. 独立复核及处置

**完整独立对抗复核.** 第 1 位代理在专属只读工作区上复核冻结稿 `route-c/evidence/route-c-o3-clbd-audited-draft.md`（sha256 9b707f9f86b3046ac78a9a6b57a08f19720f46e0239debc9f098972f10bb17b0）。结论 PASS：BLOCKER 0／MAJOR 0／MINOR 9（O3LR-01–O3LR-09）＋可选 3（O3LR-10–O3LR-12）。见[原报告](../reviews/o3-clbd-adversarial-review.md)，sha256 dc8c77788985aa8003bdd4836156a7f041a37bc216cf92babc11c524ea59cf80。
- 承重链逐步手推，没有错误：引理 3.1、3.2、4.1、5.1，定理 C∞，推论 6.1，注 6.3，定理 7.1，引理 7.2，推论 7.3，引理 7.4，推论 7.5，推论 8.1(a)。
- 作者脚本复跑，除末行计时外逐字节一致。
- 独立核验 (a)–(e) 都与严格陈述一致，其中包括 $\eta=3$ 而 (H3⁺) 成立的对抗配置。

**处置.** 全部采纳，详见[处置文件](../reviews/o3-clbd-review-disposition.md) §2。
- O3LR-01：注 6.2 的 $\det G$ 改为 $w_*^2\det[\cdots]=w_*$。
- O3LR-02：注 7.6 的系数改为 $-\frac{\sqrt\kappa}{2\sqrt2}C\cos\varphi'\log\min(j,1/\Omega)$；$e_{21}$ 中 $\mathcal P$ 的线性部分写为 $-\varepsilon^2(\mathcal P_j+\mathcal P_{j+1})$；引用复核人的数值。
- O3LR-03：推论 8.1(b) 补门槛 $C_\pi^2<2\pi\lambda^2$。
- O3LR-04：§10 按替代路线库 §8 模板补全四项，并列出排除路线的理由。
- O3LR-05：§2 两处与 §10 改为「充要条件是 $\vartheta$ 收敛，(C$_{\log}$) 是充分条件」。
- O3LR-06：C6、「公共模因子」论证、注 5.3 末句、推论 8.1(b) 与 §0 的措辞改为「提示」或「启发式」。
- O3LR-07：证据标签与 §9 的数字：[M] 的两个辐角、[T2] 的 151／109 与求和上限 $16j$、[D] 的零频分类 308＋58。审定版脚本与输出另存为 `.frozen`。
- O3LR-08：输入表两处 ref 按索引改写。
- O3LR-09：Q-CONTROL 中两张图卡的关系，以及 (H3′) 中 $\eta$ 的措辞。
- O3LR-10：引理 3.2 第 1 步补 $\delta_+<2\eta$，由此得 $I=\varnothing$ 时 $\rho$ 单调。
- O3LR-11：§0、注 5.2 与 §10 写明 $c_*\eta$ 的损失一并去掉、不要求 $c_*\eta<\frac14$；补全引理 4.1、7.2 的常数依赖。
- O3LR-12：注 5.3 写明对 $2\theta$ 应用引理 3.2。

没有定理被削弱；式 (1)–(11) 不变。

**最终独立增量复核.** 第 2 位代理在专属只读工作区上复核处置后的状态，结论 PASS：BLOCKER 0／MAJOR 0／MINOR 5（O3LI-01–O3LI-05）＋可选 5（O3LI-06–O3LI-10）＋信息 2（O3LI-11、O3LI-12）。见[增量复核报告](../reviews/o3-clbd-incremental-review.md)，sha256 f94d5603540e0916f184cb281201c315fa7898a09fe72384bab673561d1b7438。
- 处置新写或改写的数学内容都经复核人独立重推成立，其中包括 O3LR-11 的范围陈述：定理 C∞ 与推论 6.1 的证明链不经过任何 $\eta$ 的小性条件。
- 现行脚本复跑除计时外逐字节一致；[D] 的分类由独立方法重算。
- 发现都是文字层面的，已全部文字处置（处置文件 §4.1）：
  - 本文件第 7 行的对象描述随 O3LR-11 更新（O3LI-01）；
  - 注 5.3 首句、注 7.6 末段与注 5.2、Q-CONTROL 中与 O3B 定理 C 的比较限于 (L)（O3LI-07、O3LI-08、O3LI-10）；
  - [D] 的计数约定与 A-JACOBI-RESONANCE 的 ref 分隔符（O3LI-11）；
  - 本节的位置申报（O3LI-06）；
  - 其余在处置文件与台账中。
- 复核人判断：只作文字处置时不需要再做增量复核。定理、证明、式号、显示公式与证据输出都没有再改动。
