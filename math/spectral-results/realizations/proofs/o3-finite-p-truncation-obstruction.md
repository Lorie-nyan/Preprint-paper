# O3（续五）：一切有限 P、σ=1/2 的半局部截断向量——不相容定理的推广（候选 (G)）

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 1，均已文字处置，见 §11）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 3＋可选 4＋信息 1，均已文字处置，见 §11）。

本地子命题 O3-FINITE-P-TRUNCATION-OBSTRUCTION。正式基线 audit_twenty_seven。本文件处理 O3 的候选 (G)：把 O3 第四子命题（[route-c-o3-semilocal-truncation-vector.md](o3-semilocal-truncation-vector.md)，下称 O3S）的定理 A 从 $\mathcal P=\{2\}$ 推广到一切有限素数集 $\mathcal P\ne\varnothing$、$\sigma=\frac12$。结论仍是严格的否定：
- 模图截断向量的两条链分量都不在极大定义域中；
- 有限阶跃组合中，凡某一 $\Gamma_{\mathcal P}$-轨道类不被全部局部 Sonin 因子整除者，同样不在其中，本文件对这一点给出准确的适用范围与未判定部分；
- $T_0$ 的任何自伴延拓都不与半局部截断交换。

$|\mathcal P|\ge2$ 时出现两个 O3S 中没有的困难：
- 膨胀拷贝 $nx_0$（$n\in\mathbb N_{\mathcal P}$）可以相对靠近。这由 $\mathcal P$-单位之间的 Baker 型间隙下界（CLASSIC-BakerLinearForms）控制。
- Fourier 侧波包要避开一个在 $\mathbb R_+$ 中稠密的点集。这对每个高度重新选取 $\theta$，用计数与测度论证完成，不需要 Diophantine 输入。

此外，单一轨道矩为零的阶跃组合集合严格大于 $\theta_{\mathsf V}$ 像；指数受限的膨胀点给出「部分矩」，在定理 A(ii)(b) 的范围内恰好补上这一差距。

范围：一切有限 $\mathcal P\ne\varnothing$、$\sigma=\frac12$、一切 $\lambda>0$，且对 $W=-J^2+\rho^2N+cI$ 中任意实数 $\rho^2\ge0$、$c$ 成立。不处理：$\theta_{\mathsf V}$ 像的定义域归属；$\sigma\ne\frac12$；实际链输入 $(\mathrm S_{\mathcal P,\sigma})$；候选 (b′)、(d)；O4 的后续子命题；Z1。

复用本地已审成果（逐处标出，不重证）：
- O1（[route-c-o1-archimedean-sequence-dictionary.md](o1-archimedean-sequence-dictionary.md)）；
- O2（[route-c-o2-modulated-chain-averaging.md](o2-modulated-chain-averaging.md)）；
- O3U（[route-c-o3-unified-chain-averaging.md](o3-unified-chain-averaging.md)）；
- O3B（[route-c-o3-lc-boundary-data.md](o3-lc-boundary-data.md)）；
- O3S。凡 O3S 的证明逐字适用者，只写改动之处。

本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

记号约定：「O3S 引理 4.3」「O3S (6)」等指 O3S 的陈述与式；「O1 (8)」「O2 (3)」「O3U (1)」「O3B 引理 D4」同理；本文件自己的式号与编号不加前缀。后续文件可称本文件为 O3F。

## 0. 结论一览（准确量词）

**全文设定 $(\mathrm B_{\mathcal P})$.** $\mathcal P$ 为非空有限素数集，$\sigma=\frac12$，$\lambda>0$。$w=w_{\mathcal P,1/2}$ 为 O3U (1) 的权，$p_m$、$a_m=a_m(\mathcal P,\frac12)>0$、$J$ 如 O3U §1.1（$b_m=0$，O3U 引理 3.1′(b)）。$W:=-J^2+\rho^2N+cI$ 作用在 $c_{00}$ 上，$\rho^2\ge0$、$c\in\mathbb R$ 任意，其非零矩阵元为 O2 (3)（O3U 的阿基米德规范 $\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-\frac14$ 是特例）。$T_0$、$T_{\max}=T_0^*$、$\Gamma=(-1)^N$、$\ell^2_r$、$U_r$、$\mathfrak J^{(r)}_0$、$\mathfrak J^{(r)}_{\max}$ 如 O3B §1.1；链分解与「每链亏指数 $(0,0)$ 或 $(1,1)$」由 O3U 引理 3.1′(c) 对一切有限 $\mathcal P$ 成立。

记 $\mathbb N_{\mathcal P}$ 为素因子全在 $\mathcal P$ 中的正整数之集，$\Gamma_{\mathcal P}\subset\mathbb Q_{>0}^\times$ 为 $\mathcal P$ 生成的乘法群（$\cong\mathbb Z^{|\mathcal P|}$，$e(\gamma)\in\mathbb Z^{\mathcal P}$ 为其指数向量）。$V_{\mathcal P}:\ell^2\to L^2_+$，$e_m\mapsto\psi_m$ 是 A-CHAIN-IS-CCM24-27 的字典（$\mathsf V_f=\mathcal P$）在 $x$ 图像中的写法（§1.1）；模图截断 $P^{\mathsf V}_{x_0}$ 在 $x$ 图像中是乘以 $\mathbf 1_{[-x_0,x_0]}$。对 $x_0>0$ 令（系数的可计算表示见注 3.4）
$$b^{(x_0)}:=V_{\mathcal P}^*\mathbf 1_{[-x_0,x_0]},\qquad b^{\mathcal P}:=b^{(\lambda)}\quad(\text{候选 (M1) 的截断向量}).$$

1. **定理 A（一切有限 $\mathcal P$ 的半局部截断不相容定理；本地新证）.** 在 $(\mathrm B_{\mathcal P})$ 下：
   - (i) 对每个 $x_0>0$ 与 $r\in\{0,1\}$，$b^{(x_0),(r)}\notin\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$。特别地 $b^{\mathcal P}\notin\mathrm{Dom}(T_{\max})$，且两条链分量都不在相应链的极大定义域中。
   - (ii)（阶跃组合）设 $g=\sum_{i=1}^na_i\mathbf 1_{[-x_i,x_i]}$，$a_i\in\mathbb C$，$x_i>0$ 互异。按 $x\sim x'\iff x/x'\in\Gamma_{\mathcal P}$ 分类。对每一类 $C$ 取基点 $x_C$，使 $q_i:=x_i/x_C\in\mathbb N_{\mathcal P}$（$i\in C$；例如取定 $i_0\in C$，令 $e(x_C/x_{i_0})$ 的每个分量为 $\min_{i\in C}e_p(x_i/x_{i_0})$；换基点只把 $G_C$ 乘以单项式 $\gamma X^{e(\gamma)}$，$\gamma\in\Gamma_{\mathcal P}$（与上述分量最小的基点相比时 $\gamma\in\mathbb N_{\mathcal P}$）；它是 Laurent 多项式环的单位，比值 $x_{C'}/x_C$ 也只差 $\Gamma_{\mathcal P}$ 中的因子，故下列各条不变），并令
     $$G_C(X):=\sum_{i\in C}a_iq_iX^{e(q_i)}\in\mathbb C[X_p:p\in\mathcal P].$$
     - (a) $g$ 属于 $\theta_{\mathsf V}$ 作用于有限阶跃函数的像，当且仅当每个 $G_C$ 被 $\prod_{p\in\mathcal P}(1-X_p)$ 整除（在 Laurent 多项式环中；对多项式 $G_C$ 这与在多项式环中整除等价，因为没有 $X_q$ 整除 $\prod_p(1-X_p)$）；$G_C$ 不被整除当且仅当存在 $p$ 使 $G_C|_{X_p=1}\not\equiv0$。
     - (b) 若某一类 $C$ 的 $G_C$ 不被 $\prod_p(1-X_p)$ 整除，且其余各类中至多一类与 $C$ 的比值 $x_{C'}/x_C$ 是超越数，则 $V_{\mathcal P}^*g$ 的两条链分量都不在相应链的极大定义域中。$|\mathcal P|=1$ 时不需要这一比值条件。
     - (c) 于是对一切单类或双类组合、一切跳点两两之比为代数数的组合、以及 $|\mathcal P|=1$ 的一切组合：只要 $V_{\mathcal P}^*g$ 有一条链分量在相应链的极大定义域中，$g$ 就属于 $\theta_{\mathsf V}$（有限阶跃）的像。$|\mathcal P|\ge2$ 时「全轨道矩 $x_CG_C(1,\dots,1)$ 全为零」严格弱于「属于 $\theta_{\mathsf V}$ 像」，差额在 (b) 的范围内由部分矩排除（引理 5.2）。
     - (d) 未判定：$|\mathcal P|\ge2$ 且对每个不被整除的类 $C$，都至少有两个其它类与 $C$ 的比值为超越数的组合；以及 $\theta_{\mathsf V}$ 像本身。
   - (iii)（与截断不交换）对每个 $x_0>0$ 与满足 $u(x_0)\ne0$ 的 $u\in V_{\mathcal P}(c_{00})$（例如 $u=\psi_0>0$），$V_{\mathcal P}^*(\mathbf 1_{[-x_0,x_0]}u)$ 的两条链分量都不在相应链的极大定义域中。于是 CM22-L1.3 的半局部类比对一切有限 $\mathcal P$ 都不成立：$P^{\rm seq}_{x_0}:=V_{\mathcal P}^*P^{\mathsf V}_{x_0}V_{\mathcal P}$ 把 $e_0\in\mathrm{Dom}(T_0)$ 送出 $\mathrm{Dom}(T_{\max})$。$T_0$ 的任何自伴延拓都不与 $P^{\rm seq}_{x_0}$ 交换，也不与 $\Gamma P^{\rm seq}_{x_0}\Gamma$（模图中的 Fourier 侧截断 $F_{\mathsf V}P^{\mathsf V}_{x_0}F_{\mathsf V}^{-1}$）交换。

   结论与 $x_0$ 和 $\lambda$ 的相对位置无关，也与 $(\rho^2,c)$ 无关。$\mathcal P=\{2\}$ 时 (i)(iii) 与 O3S 定理 A 相同，(ii) 是 O3S 定理 A(ii)。$|\mathcal P|=1$ 时本定理把 O3S 注 6.2 的单素数注记变为证明。

2. **机制：带 Baker 间隙的膨胀放大（引理 4.3）.** $E_{\mathcal P}g(x)=\sum_{n\in\mathbb N_{\mathcal P}}g(nx)$，$\mathcal F^{(M)}_{\mathsf V}=E_{\mathcal P}\mathcal F^{(M)}_\infty$。取以 $y=Nx_0$（$N\in\mathbb N_{\mathcal P}$）为中心的相干态 $\chi$，则 $f=E_{\mathcal P}\chi$ 的第 $N$ 个膨胀拷贝在 $x_0$ 处贡献 $N\chi'(y)$，于是 $|f'(x_0)|\ge c_0M$，而 $\|f\|\le\kappa_{\mathcal P}:=\prod_p(1-p^{-1/2})^{-1}$。
   - 直接侧：其余拷贝 $nx_0$（$n\ne N$）与 $y$ 的距离在 $\frac N4\le n\le4N$ 时大于 $Nx_0/(4(\log_24N)^{C_{\mathcal P}})$（引理 1.3，由 CLASSIC-BakerLinearForms），否则不小于 $\frac34y$。
   - Fourier 侧：$\theta$ 在一个测度趋于零的坏集之外选取（引理 4.3(a)）。这一避让是必要的：若 $\theta N\in\mathbb N_{\mathcal P}$，某条链上的主项可以完全抵消（注 5.5，§9 [K]）。
   - 数算子项仍只有 $o(M)$（O3S 引理 3.3，逐字）。

3. **命题 B（实性）、命题 C（形式作用的精确式）、命题 7.1（$\theta_{\mathsf V}$ 像的恒等式）** 对一切有限 $\mathcal P$ 成立（§3、§7），$E$ 换为 $E_{\mathcal P}$。

4. **推论 D（对 O3 的结论）.**
   - (a) 候选 (M1) 的自然来源对一切有限 $\mathcal P$（$\sigma=\frac12$）被严格排除：$b^{\mathcal P}\notin\mathrm{Dom}(T_{\max})$，O3B 引理 D4 不能取这一来源。模图的 $\eta_{\mathsf V}$ 传输 $E_{\mathcal P}\mathbf 1_{[-\lambda,\lambda]}$ 同样被排除（注 5.4）。
   - (b) O3B §8.2 的 (M2) 以 CM22-T1.6(iii) 的形式（与截断及其 Fourier 共轭交换的唯一性）对一切有限 $\mathcal P$ 都不可能成立：根本不存在与 $P^{\rm seq}_\lambda$ 交换的自伴延拓。
   - (c) 在阶跃函数层面（(ii)(b) 的范围内），放大判据不能排除的恰是 $\theta_{\mathsf V}=\prod_p\theta_p$ 的像，即「被全部局部 Sonin 因子整除」者（§8）；只被部分局部因子整除不够（例如 $\mathcal P=\{2,3\}$ 时的 $\theta_2\mathbf 1_{[-1,1]}$）。本文件不判定 $\theta_{\mathsf V}$ 像是否在定义域中（观察 E 的数值提示其中的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 不在）。
   - (d) 若某个向量满足 (M1)，则两条链都是极限圆（无须 $(\mathrm S_{\mathcal P,\sigma})$），O3B 引理 D4 在 O3B 注 5.2 的标架图卡下成立；定理 A 说明这样的向量不能取自模图截断。
   - (e) 与语料的关系：A-NO-COMMUTATION（`THM-COND`，对 $\mathsf V_f=\{2\},\{2,3\}$，以 Peetre 型局部性与 $N_{\mathsf V}$ 非局部性的数值为前提）的强形式否定，由定理 A(iii) 在极大定义域层面对一切有限 $\mathcal P$、每个 $\lambda>0$ 与任意 $(\rho^2,c)$ 无条件地给出。
   - (f) 与 A-MOMENTS-LATTICE 的关系：该记录的 Diophantine 部分来自 $\Gamma_+\cong\mathbb Z^r$ 上阿基米德全序与乘积序之差；这里的部分矩是乘积序（整除）下的下集和，Baker 下界在两处都出现（那里用于交换求和次序，这里用于膨胀拷贝的间隙）。

5. **观察 E（$\theta_{\mathsf V}$ 像；`NUM`，不承重）.** $\mathcal P=\{2,3\}$、$\lambda=1$、阿基米德规范、$m\le1590$：
   - $b_\theta=V_{\mathcal P}^*\theta_{\mathsf V}\mathbf 1_{[-1,1]}$ 的形式作用在两链上按 $m^{1/4}$ 增长，块内均方根 $|(Wb_\theta)_m|m^{-1/4}\approx9.4\sim10.0$；
   - 而 $\theta_2\mathbf 1_{[-1,1]}$、$\theta_3\mathbf 1_{[-1,1]}$ 的累积范数按 $M^{5/4}$ 增长，与定理 A(ii) 一致（§9 [O][TH]）；
   - $\mathcal P=\{2,3,5\}$ 时同样（§9 [O3]）。

**未证断点.**
- $\theta_{\mathsf V}$ 像的定义域归属（对阿基米德规范下的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$，命题 7.1 把它归结为 $[N,T^{\mathsf T}]b^\infty\in\ell^2$）；
- $|\mathcal P|\ge2$ 时含两个以上超越比值类的阶跃组合（(ii)(d)）；
- $\sigma\ne\frac12$（没有半局部字典，O3B (M4)）；
- (M1) 的其它来源；(M3)、(M4)。

O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i)（实际链的亏指数）不受本文件影响：实际链的亏指数与边界图卡仍以 $(\mathrm S^0_{\mathcal P,\sigma})$ 或 $(\mathrm S_{\mathcal P,\sigma})$ 为条件（O3B 推论 8.1；O3U 推论 8.1(a)），而本文件的结论都在极大定义域层面，不依赖这些条件。

## 1. 对象、覆盖与输入

### 1.1 对象

**序列侧.** 见 $(\mathrm B_{\mathcal P})$。由 O3U 引理 3.1′(c)，$T_{\max}=T_0^*=\{u\in\ell^2:Wu\in\ell^2\}$（形式矩阵作用；论证与 $\rho^2,c$ 无关），$T_0=T^0\oplus T^1$。由伴随的定义，$u^{(r)}:=U_r(u|_{\ell^2_r})\in\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$ 当且仅当泛函 $d\mapsto\langle u,Wd\rangle$ 在 $c_{00}\cap\ell^2_r$ 上有界（O3S §1.1，逐字）。内积在第一个变量线性。

**谱图像与 $x$ 图像.** $L^2_+$、$U$、膨胀公式
$$U[g(t\,\cdot)](s)=t^{-1/2}t^{is}\,Ug(s)\qquad(t>0)\tag{1}$$
与 $\ell_\infty(s):=L_\infty(\frac12-is)$ 都如 O3S §1.1。对 $p\in\mathcal P$ 记 $\ell_p(s):=L_p(\frac12-is)=(1-p^{-1/2}p^{is})^{-1}$，$\ell_{\mathcal P}:=\prod_{p\in\mathcal P}\ell_p$，$L_{\mathsf V}:=\ell_\infty\ell_{\mathcal P}$；则 $|L_{\mathsf V}(s)|^2=w(s)$（O3U (1)，$|L_v(\frac12-is)|=|L_v(\frac12+is)|$）。展开各几何级数并相乘，
$$\ell_{\mathcal P}(s)=\sum_{n\in\mathbb N_{\mathcal P}}n^{-1/2}n^{is}\quad(\text{绝对且一致收敛}),\qquad\kappa_{\mathcal P}:=\sum_{n\in\mathbb N_{\mathcal P}}n^{-1/2}=\prod_{p\in\mathcal P}(1-p^{-1/2})^{-1}.$$

**计数函数.** $A_{\mathcal P}(X):=\#(\mathbb N_{\mathcal P}\cap[1,X])\le(1+\log_2X)^{|\mathcal P|}$（$X\ge1$）：$n=\prod_pp^{e_p}\le X$ 迫使 $0\le e_p\le\log_pX\le\log_2X$。

**阿基米德基.** 如 O3S §1.1：$p^\infty_j$ 为 $|\ell_\infty|^2ds$ 的首项系数为正的实正交归一多项式，$U(i^jh_{2j})=p^\infty_j\ell_\infty$（O1 命题 E 与 Gamma 积分），$\mathcal F^{(M)}_\infty:=\mathrm{span}\{h_0,\dots,h_{2M}\}$，$V_\infty e_j:=i^jh_{2j}$。

**半局部基.** $\psi_m:=U^{-1}(p_mL_{\mathsf V})$，$V_{\mathcal P}e_m:=\psi_m$，$\mathcal F^{(M)}_{\mathsf V}:=\mathrm{span}\{\psi_0,\dots,\psi_M\}$，$\mathcal F_{\mathsf V}:=V_{\mathcal P}(c_{00})$，$\{\psi_m\}$ 规范正交。

$V_{\mathcal P}$ 是酉的，论证同 O3S §1.1：$w\le\kappa_{\mathcal P}^2|\ell_\infty|^2$，又由 C-ARCH-JACOBI 有 $\int s^{2k}|\ell_\infty|^2\le(4k+2)^{2k}\int|\ell_\infty|^2$，于是由 CLASSIC-CarlemanDeterminacy 与 CLASSIC-MRieszDensity，多项式在 $L^2(w\,ds)$ 中稠密。S-SONIN-SEMILOCAL 的前提中也对一般有限 $\mathsf V$ 用了同一 Carleman 论证。满射只在 $P^{\rm seq}_{x_0}$ 为正交投影、$F_{\mathsf V}$ 在 $L^2_+$ 上可逆与定理 A(iii) 的交换陈述中用到；定理 A(i)(ii) 与 (iii) 的定义域结论只用 $V_{\mathcal P}$ 是等距。

**$E_{\mathcal P}$ 与 $\theta_{\mathsf V}$.** 令 $E_{\mathcal P}:=U^{-1}M_{\ell_{\mathcal P}}U$，$\theta_{\mathsf V}:=(E_{\mathcal P}^*)^{-1}=U^{-1}M_{m_{\mathsf V}}U$，其中 $m_{\mathsf V}(s)=\prod_p(1-p^{-1/2-is})=1/\overline{\ell_{\mathcal P}(s)}$（A-CHAIN-IS-CCM24-27 的 $\eta_{\mathsf V}$、$\theta_{\mathsf V}$）。

范数：$\|E_{\mathcal P}\|=\sup|\ell_{\mathcal P}|=\kappa_{\mathcal P}$（在 $s=0$ 取到），$\|E_{\mathcal P}^{-1}\|\le\prod_p(1+p^{-1/2})$。

由 (1)（$t=n$ 给 $n^{-1/2}n^{is}Ug=U[g(n\cdot)]$；$t=1/p$ 给 $p^{-1/2}p^{-is}Ug=p^{-1}U[g(\cdot/p)]$），在 $x$ 图像中
$$E_{\mathcal P}g(x)=\sum_{n\in\mathbb N_{\mathcal P}}g(nx)\ (L^2\text{ 收敛}),\qquad E_{\mathcal P}^{-1}=\prod_{p\in\mathcal P}(1-D_p),\qquad\theta_{\mathsf V}=\prod_{p\in\mathcal P}\theta_p,\quad\theta_pg:=g-p^{-1}g(\cdot/p),\tag{2}$$
其中 $D_pg:=g(p\,\cdot)$，各因子两两交换。$L^2$ 收敛是因为 $\|g(n\cdot)\|=n^{-1/2}\|g\|$，$\sum n^{-1/2}=\kappa_{\mathcal P}$；$U$ 酉，故可逐项。A-CHAIN-IS-CCM24-27 写的 $\Psi_v(u)=u^{1/2}\sum_{m\in\langle\mathsf V_f\rangle}\Phi_v(mu)$ 即 (2) 的 $E_{\mathcal P}$。

**引理 1.1（半局部旗）.** 令 $t_{jm}:=\int p_mp^\infty_j|\ell_\infty|^2ds$。则 $t_{jm}\in\mathbb R$，$t_{jm}=0$ 当 $j>m$ 或 $j\not\equiv m\pmod2$，并且
$$\psi_m=E_{\mathcal P}\chi_m,\qquad\chi_m:=\sum_{j\le m}t_{jm}\,i^jh_{2j}\in\mathcal F^{(m)}_\infty;\qquad\mathcal F^{(M)}_{\mathsf V}=E_{\mathcal P}\,\mathcal F^{(M)}_\infty.\tag{3}$$
*证明.* 与 O3S 引理 1.1 逐字相同（$w$ 与 $|\ell_\infty|^2$ 为偶函数，O3U 引理 3.1′(a)），只把 $\ell_2$ 换成 $\ell_{\mathcal P}$。$\square$

**链投影与 $F_{\mathsf V}$.** $F_{\mathsf V}:=V_{\mathcal P}\Gamma V_{\mathcal P}^*$，$\Pi_r:=V_{\mathcal P}\mathbf 1_{\ell^2_r}V_{\mathcal P}^*$；$F_\infty$ 为 Fourier 变换，$F_\infty h_n=(-i)^nh_n$（CLASSIC-HermiteOscillator）。

**引理 1.2.** 对 $\chi\in\mathcal F_\infty$，$F_{\mathsf V}(E_{\mathcal P}\chi)=E_{\mathcal P}(F_\infty\chi)$，从而 $\Pi_r(E_{\mathcal P}\chi)=E_{\mathcal P}\bigl(\frac12(\chi+(-1)^rF_\infty\chi)\bigr)$。
*证明.* 与 O3S 引理 1.2 逐字相同。$\square$

**引理 1.3（$\mathcal P$-单位的间隙；由 CLASSIC-BakerLinearForms）.** 存在只依赖 $\mathcal P$ 的 $C_{\mathcal P}>0$，使：
- (a) 对一切 $\gamma\in\Gamma_{\mathcal P}\setminus\{1\}$，$|\log\gamma|>\max(2,\|e(\gamma)\|_\infty)^{-C_{\mathcal P}}$；
- (b) 对 $N\in\mathbb N_{\mathcal P}$ 与 $n\in\mathbb N_{\mathcal P}\setminus\{N\}$，$\frac N4\le n\le4N$：
$$|n-N|>\frac{N}{4(\log_24N)^{C_{\mathcal P}}};\tag{4}$$
- (c) 对每个代数数 $\beta>0$、$\beta\notin\Gamma_{\mathcal P}$，存在 $C_{\mathcal P,\beta}>0$，使对一切 $\gamma\in\Gamma_{\mathcal P}$，$|\log(\gamma\beta)|>\max(2,\|e(\gamma)\|_\infty)^{-C_{\mathcal P,\beta}}$。

*证明.* (a) 在 CLASSIC-BakerLinearForms 中取 $\alpha_j=p_j$（$\mathcal P=\{p_1,\dots,p_r\}$，正实数，取实对数），$b_j=e_{p_j}(\gamma)$。由唯一分解，$\Lambda=\sum_jb_j\log p_j=\log\gamma\ne0$；$B=\max(2,\|e(\gamma)\|_\infty)$。

(b) 令 $\gamma=n/N$，则 $|e_p(\gamma)|\le\max(e_p(n),e_p(N))\le\log_p(4N)\le\log_2(4N)$，且 $\log_2(4N)\ge2$，故由 (a)，$|\log\gamma|>(\log_24N)^{-C_{\mathcal P}}$。又 $|\log\gamma|\le\log4$，由中值定理 $|e^{\log\gamma}-1|\ge e^{-\log4}|\log\gamma|$，于是 $|n-N|=N|\gamma-1|\ge N|\log\gamma|/4$。

(c) 取 $\alpha=(p_1,\dots,p_r,\beta)$、$b=(e(\gamma),1)$。$\Lambda=\log(\gamma\beta)\ne0$，否则 $\beta=\gamma^{-1}\in\Gamma_{\mathcal P}$；$B=\max(2,\|e(\gamma)\|_\infty)$。$\square$

**$W^{\mathsf V}$ 与 $D$.** 在 $\mathcal F_{\mathsf V}$ 上令 $W^{\mathsf V}:=V_{\mathcal P}WV_{\mathcal P}^*$，$N_{\mathsf V}\psi_n:=n\psi_n$；$S:=-i(x\partial_x+\frac12)$，$D:=x\partial_x+\frac12=iS$，$D^2=\partial_xx^2\partial_x+\frac14$（O3S §1.1）。

### 1.2 已覆盖与准确承载

- **O3S（本地 reviewed）.** 以下逐字复用，不重证：
  - §1.1 的 $U$、(1)、阿基米德基与链刻画；
  - 引理 1.1、1.2 的证明（$\ell_2\to\ell_{\mathcal P}$）；
  - 推论 3.2′ 的 (6)；引理 3.3（数算子项 $o(M)$）；
  - 命题 B、命题 C、命题 7.1 的证明（$E\to E_{\mathcal P}$）；
  - 注 3.5（$b^{(x_0)}$ 的系数表示）；
  - 引理 4.1（Hermite 函数的初等性质）与引理 4.2（相干态与 Poisson 尾界）；
  - 引理 4.3 证明中的「尾项的一致界」（只用其引理 4.1(b)、4.2(b)，与 $\theta$、$\mathcal P$ 无关）；
  - 定理 A(iii) 的交换论证；
  - 推论 D(d)(e) 的论证。

  O3S 引理 3.1(b)、引理 4.3（其尾项一致界除外）与定理 A(ii) 的证明在本文件中重写：引理 3.1(b)、引理 4.3、§5。O3S 注 6.2（单素数）由本文件定理 A 覆盖。
- **O3U（本地 reviewed）.** §1.1 (1)(2) 给一般 $(\mathcal P,\sigma)$ 的权、$a_m$、$W$、$T_0$；引理 3.1′：(a) 权的正性、偶性与各阶矩有限，(b) $a_m>0$、$b_m=0$，(c) O2 引理 3.1 的 (i)–(iv) 对一般 $\mathcal P$ 逐字成立；推论 8.1(a)（实际链亏指数的条件性，只在 §10）。
- **O3B（本地 reviewed）.** §1.1 的对象与链坐标；引理 D4 与注 5.2（推论 D(d)）；§8.2 对 (M1)–(M4) 的描述（「$\sigma=\frac12$ 时的自然来源是 A-CHAIN-IS-CCM24-27（THM）的模图：截断为 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$，把 $\mathbf 1_{(0,\lambda]}$ 经该字典送回 $\ell^2$ 即得候选」，其中的 $\mathbf 1_{(0,\lambda]}$ 按 O3B 引理 7.1(f) 的 $\iota$ 即 $\mathbf 1_{[-\lambda,\lambda]}/\sqrt2$，见 O3S §1.2）；推论 8.1（实际链图卡的条件性）。
- **O2（本地 reviewed）.** (3)（$W$ 的矩阵元，$b_n=0$ 时对一般 $\mathcal P$ 相同，O3U §1.1）；引理 3.1 经 O3U 引理 3.1′(c) 进入。
- **O1（本地 reviewed）.** 定理 A（$S$ 在 $\{i^mh_{2m}\}$ 下的矩阵为 $J_\infty$）、命题 E、(8)（$b^\infty$ 的坐标）、定理 C（$\mathbf 1_{[-\lambda,\lambda]}\in\mathrm{Dom}(W_{\max})$，只作对照与命题 7.1 的推论）、§4.1 的 (12)–(14)（经 O3S 引理 4.1、4.2）。
- **A-CHAIN-IS-CCM24-27（THM）.** 对一般有限 $\mathsf V$ 的字典：$\mathsf G$ 为乘以 $s$，$e_k=P^{\mathsf V}_kL_{\mathsf V}$，$\eta_{\mathsf V}$、$\theta_{\mathsf V}$ 为乘以 $L_{\mathsf V,f}$、$m_{\mathsf V}=\prod_p(1-p^{-1/2-is})$；模图截断 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$；$E_{\mathsf V}$ 压缩 $\Psi_v(u)=u^{1/2}\sum_{m\in\langle\mathsf V_f\rangle}\Phi_v(mu)$。本文件的 (2)(3) 是这些内容在 $x$ 图像中的写法（换算见 O3S §1.2）。
- **CCM24-T1-S4（THM）.** 一般有限 $S$ 的半局部谱测度 $dm_S=|\prod_{v\in S}L_v(\frac12-is)|^2ds$（只定到正常数，不影响正交归一多项式）。
- **CLASSIC-BakerLinearForms（经典清单）.** 承重：引理 1.3，进入引理 4.3(e) 与定理 A 的证明。
- **CLASSIC-HermiteOscillator、CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity（经典清单）；C-ARCH-JACOBI（THM）.** 同 O3S：前者给 $h_n$ 的性质；后三者只用于 $V_{\mathcal P}$ 的酉性。
- **CLASSIC-JacobiDeficiency（经典清单）.** 经 O3U 引理 3.1′(c)（即 O2 引理 3.1(iv)）给「每链亏指数 $(0,0)$ 或 $(1,1)$」，承担推论 D(d)。
- **A-MOMENTS-LATTICE（THM）.** 只作比较（推论 D(f)）；其 Baker 用法（$\ell$-展开中交换求和）与本文件无关。
- **S-SONIN-SEMILOCAL（THM）.** 只作比较：对一般 $\mathsf V$ 的 Carleman 确定性论证与本文件 §1.1 相同；其定理 B 不涉及算子。
- **A-NO-COMMUTATION（`THM-COND`）、A-NV-NONLOCAL（`NUM`）、UNVER-PEETRE-LOCALITY、UNVER-NV-NONLOCAL-CERT（`OPEN`）.** 只作比较（推论 D(e)）。
- **A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY（THM）.** 只在注 3.4 的计算说明中出现（$t_{jm}$ 的 Cholesky 计算，只作计算）；命题 7.1 与注 3.4 的推导都不用它们。
- **CCM24-T4.6、CCM24-P4.5（THM）.** 只在 §8：$\theta_S$ 是 Sonin 空间之间的 Hilbert 同构；局部 Sonin 空间由自反的 $\sigma_p=\epsilon_0-p^{-1}\epsilon_1$ 生成。不承重。
- **A-JACOBI-RESONANCE（`CONJ`）、A-SEMILOCAL-HAS-BANDS（`NUM`）、CCM24-GAP-ANS（`OPEN`）.** 背景与数值管线对照（§9 [A] 复现前者对 $\{2,3\}$ 记录的频率）；路线 audit_four 的阻断理由。不进入证明。
- **A-WEAK-SONIN-PHASE（`THM-COND`）、UNVER-LIMIT-CIRCLE-EXTENSION（`OPEN`）、A-CM22-EIGVEC-IS-POLYSOL（THM）.** 只在注 6.1。
- **CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY（THM）.** 阿基米德对照。
- **UNVER-C-PROLATE-REALIZATION（`OPEN`）.** 原目标；本文件不改变其子问题 (i) 的覆盖。

### 1.3 本文件证明什么、不证明什么

**证明：** 引理 1.1–1.3；引理 3.1–3.3；命题 B、命题 C（含注 3.4 的系数表示）；引理 4.3；引理 5.1–5.3（含引理 5.2 后的部分矩刻画）；定理 A（含 (i)(ii)(iii) 与 (ii)(a) 的代数刻画）；注 5.4（$\eta_{\mathsf V}$ 传输）；推论 D；命题 7.1。

**不证明：** $\theta_{\mathsf V}$ 像的定义域归属（观察 E 只是数值）；$|\mathcal P|\ge2$ 时 (ii)(d) 所列的组合；$\sigma\ne\frac12$；实际链的亏指数；(M1) 的其它来源；(M3)、(M4)；O4 的后续子命题；Z1。

数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它。

| 记录或成果 | 状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| O3S §1.1、引理 1.1、1.2、3.3、4.1、4.2、推论 3.2′、命题 B、C、7.1、注 3.5、引理 4.3 证明中的尾项一致界、定理 A(iii) 的交换论证、推论 D(d)(e) 的论证 | 本地 reviewed | proofs/route-c-o3-semilocal-truncation-vector.md | 逐字复用的引理与证明 | 是 |
| O3U §1.1 (1)(2)、引理 3.1′、推论 8.1(a) | 本地 reviewed | proofs/route-c-o3-unified-chain-averaging.md | 一般 $\mathcal P$ 的权、$a_m$、$W$、$T_0$、链分解 | 是（推论 8.1(a) 只在 §10） |
| O3B §1.1、引理 D4、注 5.2、§8.2、推论 8.1、引理 7.1(f) | 本地 reviewed | proofs/route-c-o3-lc-boundary-data.md | 对象、链坐标、(M1) 的表述与充分性、图卡的条件性 | 是（对象与问题表述；引理 D4 与注 5.2 承担推论 D(d)）；推论 8.1、引理 7.1(f) 否 |
| O2 (3)、引理 3.1 | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 矩阵元；经 O3U 引理 3.1′(c) | 是 |
| O1 定理 A、命题 E、(8)、定理 C、§4.1 的 (12)–(14) | 本地 reviewed | proofs/route-c-o1-archimedean-sequence-dictionary.md | $U(i^jh_{2j})=p^\infty_j\ell_\infty$、$S$ 的矩阵、Hermite 递推 | 是（§1.1、引理 3.1；(12)–(14) 经 O3S 引理 4.1、4.2）；定理 C 只作对照与命题 7.1 的推论 |
| A-CHAIN-IS-CCM24-27 | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | 一般 $\mathsf V$ 的字典、模图、截断、$\eta_{\mathsf V}$、$\theta_{\mathsf V}$ | 是（问题表述；(2)(3) 在本文件内由 (1) 重新推出） |
| CCM24-T1-S4 | THM | arXiv:2310.18423v2 Thm 1（式 (7)=(47)、(6)=(48)） | 一般 $S$ 的谱测度 | 是 |
| CLASSIC-BakerLinearForms | 经典清单 | 91-SOURCES.md（Baker, Transcendental Number Theory 第 2–3 章） | 引理 1.3 | 是 |
| CLASSIC-HermiteOscillator | 经典清单 | 91-SOURCES.md | $h_n$ 规范正交、本征方程、$F_\infty h_n=(-i)^nh_n$ | 是 |
| CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity | 经典清单 | 91-SOURCES.md | $V_{\mathcal P}$ 酉 | 是（只在定理 A(iii) 的交换陈述） |
| C-ARCH-JACOBI | THM | route-c/legacy/attempts/variation/weight-variation.md §6 | $a^\infty_n\le n+1$ | 是（只在酉性的矩估计） |
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md | 每链亏指数 $(0,0)$ 或 $(1,1)$ | 部分：经 O3U 引理 3.1′(c) 承担推论 D(d) |
| A-MOMENTS-LATTICE、S-SONIN-SEMILOCAL | THM | route-a/legacy/attempts/semilocal/moments-and-integrality.md Lemma A、Prop B、Cor B1；shared/legacy/attempts/semilocal-equivariance.md | 比较 | 否 |
| A-NO-COMMUTATION、A-NV-NONLOCAL、UNVER-PEETRE-LOCALITY、UNVER-NV-NONLOCAL-CERT | `THM-COND`、`NUM`、`OPEN`、`OPEN` | route-a/legacy/attempts/semilocal/moments-and-integrality.md 引理 C、推论 C1、E1、定理 E；route-a/legacy/attempts/finite/certificate-audit.md §1 | 比较 | 否 |
| A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY | THM | route-a/legacy/attempts/semilocal/single-prime-resonance.md | 注 3.4（只作计算） | 否 |
| CCM24-T4.6、CCM24-P4.5 | THM | arXiv:2310.18423v2 Thm 4.6、Prop 4.5 | Sonin 解释 | 否（§8） |
| A-JACOBI-RESONANCE、A-SEMILOCAL-HAS-BANDS、CCM24-GAP-ANS | `CONJ`、`NUM`、`OPEN` | sonin-weak-form.md 定理 4.2；plancherel-rotach-bands.md；CCM24 §4 | 管线对照；audit_four 的阻断理由 | 否 |
| A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION、A-CM22-EIGVEC-IS-POLYSOL | `THM-COND`、`OPEN`、THM | sonin-weak-form.md 命题 5.4、5.6 | 注 6.1 | 否 |
| CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY | THM | cm22.txt；shared/legacy/attempts/extension-flow.md Sec 3 | 阿基米德对照 | 否 |
| CCM24-P2.4、CCM24-ALG-N、A-THM31-PHASE | THM | CCM24 Prop 2.4；prolate-restriction.md Sec 2；sonin-weak-form.md Remark 1.2 | 归一化（经 A-CHAIN-IS-CCM24-27 与 O1） | 否 |
| UNVER-C-PROLATE-REALIZATION | `OPEN` | route-c/legacy/attempts/variation/weight-variation.md §7 | 原目标 | 目标，不是输入 |
| Plancherel–Rotach 型渐近、Mehler 核、Størmer／Pólya 型间隙定理 | 经典，不在 91-SOURCES | — | 不用（间隙由引理 1.3 从 Baker 推出） | 否 |
| 背景：Mellin–Plancherel、换元、逐项求导（局部一致收敛）、Cauchy–Schwarz、Bessel 不等式、控制收敛、Lebesgue 测度的次可加性、$n!\ge(n/e)^n$、伴随与正交投影的定义、Gamma 积分、唯一分解、多项式环（Laurent 多项式环）为唯一分解整环、von Neumann 亏指数理论的基本事实 | 背景 | — | 全文 | 是 |

## 2. 路线比较

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 结论／断点 |
|---|---|---|---|---|---|
| audit_one：Baker 间隙下的膨胀放大（**选择**） | 相干态中心放在一个 $\mathcal P$-单位的膨胀点 $y=Nx_0$；其余拷贝由 Baker 下界隔开；Fourier 侧 $\theta$ 在测度趋零的坏集外选取；部分矩处理阶跃组合 | O3S 的引理；CLASSIC-BakerLinearForms（引理 1.3）；计数函数 $A_{\mathcal P}$ | 只用 $\mathcal F_{\mathsf V}\subset\mathrm{Dom}(T_0)$ 与系数平方可和 | 含两个以上超越比值类的阶跃组合不判定（(ii)(d)）；对 $\theta_{\mathsf V}$ 像不敏感 | 定理 A；断点见 (ii)(d) |
| audit_two：相位去相关（对 $\theta$ 求二阶矩），不用 Baker | 导数泛函中各膨胀拷贝的相位以 $e^{2\pi i\theta yd}$ 随 $\theta$ 转动；对 $\theta$ 平均可分开距离 $d\gg1/y$ 的拷贝。同类拷贝为整数倍，距离 $\ge x_C\gg1/y$ | 只用 $\mathbb N_{\mathcal P}\subset\mathbb N$ 与相干态相位的显式式 | 同 audit_one | 不能分开距离 $\lesssim1/y$ 的拷贝（异类、超越比值时可能出现）；若与 audit_one 合用，只能把 (ii)(d) 缩小到「超近点加部分矩巧合」 | 未执行（audit_one 已足够）；列为缩小 (ii)(d) 的下一步 |
| audit_three：化为单素数（$E_{\mathcal P}=E_pE_{\mathcal P\setminus p}$） | 把 $E_{\mathcal P\setminus p}$ 当作有界可逆扰动，套用 O3S 引理 4.3 | O3S 引理 4.3 | 检验函数须在 $E_{\mathcal P}\mathcal F^{(M)}_\infty$ 中 | $E_{\mathcal P\setminus p}\chi\notin\mathcal F^{(M)}_\infty$；其拷贝与 $p$-拷贝交错，回到同一间隙问题 | 阻断 |
| audit_four：半局部基或链的渐近 | 由命题 C 直接求尾部 | 半局部基在固定点的渐近 | 需逐点渐近（输入不可得） | — | 阻断：A-SEMILOCAL-HAS-BANDS（`NUM`）、CCM24-GAP-ANS（`OPEN`）的 note；这是数值证据支持的判断 |
| audit_five：Sonin 刻画（CCM24-T4.6、CCM24-P4.5） | $\theta_{\mathsf V}=\prod_p\theta_p$ 把阿基米德 Sonin 空间送到半局部 Sonin 空间 | 字典 | 不涉及定义域（只作解释） | $\theta_{\mathsf V}$ 不与 $W$ 交错（命题 7.1 的缺陷项） | 解释哪些候选不能被放大判据排除（§8） |
| audit_six：Friedrichs | 半有界延拓 | — | — | $T_0$ 不下有界：对引理 4.3 的 $f_N$，$\langle W^{\mathsf V}f_N,f_N\rangle=-\Vert Sf_N\Vert ^2+\rho^2\langle N_{\mathsf V}f_N,f_N\rangle+c\Vert f_N\Vert ^2$；其中 $\Vert Sf_N\Vert \ge\Vert S\chi_N\Vert /\Vert E_{\mathcal P}^{-1}\Vert \asymp M_N$，数算子部分只有 $O(M_N)$ | 不适用，不使用 |
| audit_seven：更窄（压缩）的波包（O3S 注 6.2 与 §10 点名的「更窄的波包」） | 以局部化代替间隙：取位置宽度 $\sigma_N\to0$（如 $\sigma_N\asymp y^{-1/2}$）的压缩相干态，仍在 $\mathcal F^{(M)}_\infty$、$M\asymp y^2$ 之内；同类拷贝的整数间隙 $\ge x_C$、有理比值类（$x_{C'}/x_C=a/b$）的间隙 $\ge x_C/b$ 已足以压掉近拷贝；Fourier 侧是反压缩的宽波包，振幅 $\asymp\sigma_N^{1/2}$，多对数个拷贝相对主项只贡献 $O(\sigma_N\,\mathrm{polylog})$（量级估计，未证），不需要坏集 | 压缩态在 Hermite 基下的尾界（O3S 引理 4.2 只对相干态，需新证） | 同 audit_one | 无理代数比值类仍需引理 1.3(c)，超越比值类仍需引理 5.3 型论证；常数依赖新的尾界 | 未执行；可在单类与有理比值组合中（含定理 A(i)(iii)）绕开 Baker 与坏集 |

机制不同且适用的路线有三条：audit_one（Diophantine 间隙）、audit_two（相位去相关）与 audit_seven（压缩波包，以局部化代替间隙）；audit_five 是解释性的。audit_three、audit_four 是自然的其它路线，但 audit_three 回到同一间隙问题，audit_four 的输入不可得（`NUM` 证据）。audit_six 不适用。

选 audit_one 的理由：Baker 下界在经典清单中，给出比 audit_two 更强的分离（距离 $\gg N/(\log N)^{C}$，而非只是 $\gg1/y$），并使代数比值的异类也不干扰（引理 1.3(c)）。audit_two 不用任何 Diophantine 输入；它与 audit_one 的适用范围互不包含：audit_two 能处理距离 $\gg1/y$ 的异类近点，不论比值；audit_one 能处理至多一个超越比值类，不论其近点多近。二者合用可缩小 (ii)(d)；audit_two 的证明更长，留作下一步。audit_seven 只在单类与有理比值组合中省去 Baker 与坏集，且需要新的压缩态尾界；audit_one 的输入全部在经典清单与已审成果中，并覆盖代数比值类与单个超越比值类。

audit_six 一格中 $\|S\chi_N\|\asymp M_N$ 的说明：在 $x\approx\pm y$ 处 $x\partial_x\Psi^{\rm ev}_\alpha\approx2\pi i\theta y^2\Psi^{\rm ev}_\alpha$（$x\approx y$ 处 $\Psi_\alpha'\approx2\pi i\theta y\Psi_\alpha$，$x\approx-y$ 处由偶性同号），故 $S\chi_N$ 的主部为 $2\pi\theta y^2\Psi^{\rm ev}_\alpha$，范数 $\asymp y^2\asymp M_N$。这只用于排除路线，不承重。

**Q 检验.**
- *对照组（Q-CONTROL）.*
  - 逻辑对照：定理 A 在阿基米德情形为假（O1 定理 C）。证明恰在引理 4.3 主项中的因子 $N$ 处用到 $E_{\mathcal P}\ne1$：它来自 $E_{\mathcal P}\chi$ 的第 $N$ 个膨胀拷贝。
  - $|\mathcal P|=1$ 时证明与 O3S 的结构相同：间隙由 $p^{\mathbb Z}$ 的离散性自动成立（引理 1.3 平凡：$|\log\gamma|\ge\log p$），$N$ 充分大（$r_N<y/10$）时 $\mathfrak B_N$ 至多是 $|\Xi|$ 个长 $2r_N/y$ 的区间之并（$\Xi=\{x_*\}$ 时为空集）；O3S 用的是固定的 $\theta_*$ 与 $y/2$ 的间隙。
  - 数值对照（§9）：
    - 阿基米德链与 O1 一致；
    - $\mathcal P=\{2\}$ 的管线逐位复现 O3S 的数字；
    - $\mathcal P=\{2,3\}$ 时 $(a_n-a^\infty_n)/\sqrt{n+1}$ 的四个主频恰为 A-JACOBI-RESONANCE 对 $\{2,3\}$ 记录的 $\Omega_{3/2},\Omega_2,\Omega_3,\Omega_6$；
    - 部分矩律逐位成立（[M]）；
    - Fourier 侧避让的必要性（[K] 的对照：$\theta N\in\mathbb N_{\mathcal P}$ 时链 $0$ 的主项消失）。
- *独立性（Q-INDEP）.* 证明只用字典、$E_{\mathcal P}$ 的显式式、Hermite 代数、Poisson 尾界、系数的平方可和性、Baker 下界与计数；不用半局部链或半局部基的任何渐近，不用任何 `CONJ`、`NUM` 记录，不用 $(\mathrm S_{\mathcal P,\sigma})$。
- *循环性（Q-CIRCULAR）.* 候选向量由截断直接定义；检验函数显式给出（$N$、$\theta$ 的选取规则显式）；结论不以任何延拓的存在或性质为前提。
- *等变性（Q-EQUIVARIANT）.*
  - $\Gamma$／$F_{\mathsf V}$：逐链陈述，链投影由引理 1.2 写成 $E_{\mathcal P}$ 与 $F_\infty$ 的组合。
  - 膨胀：$E_{\mathcal P}$、$\theta_{\mathsf V}$ 与 $\Gamma_{\mathcal P}$-膨胀交换；定理 A(ii) 的分类即 $\Gamma_{\mathcal P}$-轨道，编码 $G_C$ 下乘以 $X_p$ 对应以 $p$ 膨胀。
  - 复共轭：命题 B。
  - 参数：结论对一切 $(\rho^2,c)$ 与 $x_0$ 成立，$\lambda$ 只经 $(\rho^2,c)$ 出现。

## 3. 函数侧的形式作用

**引理 3.1（$\mathcal F_{\mathsf V}$ 的正则性与 $\mathsf G$ 的作用）.** 设 $\chi\in\mathcal F_\infty$，$f:=E_{\mathcal P}\chi$，$L_x:=1+\log_2(1/x)$。
- (a) $f\in C^\infty((0,\infty))$，$f^{(\ell)}(x)=\sum_{n\in\mathbb N_{\mathcal P}}n^\ell\chi^{(\ell)}(nx)$，级数在每个 $[\delta,\infty)$ 上一致收敛。
- (b) 存在 $C=C(\chi,\mathcal P)$，使 $0<x\le1$ 时 $|f(x)|\le CL_x^{|\mathcal P|}$，$|f'(x)|\le Cx^{-1}L_x^{|\mathcal P|}$，$|f''(x)|\le Cx^{-2}L_x^{|\mathcal P|}$。
- (c) $Sf=E_{\mathcal P}(S\chi)$ 在 $(0,\infty)$ 上逐点成立，$U(Sf)=s\,Uf$；$S\psi_m=a_m\psi_{m+1}+a_{m-1}\psi_{m-1}$ 逐点成立；对每个 $f\in\mathcal F_{\mathsf V}$，在 $(0,\infty)$ 上逐点
$$W^{\mathsf V}f=D^2f+\rho^2N_{\mathsf V}f+cf.\tag{5}$$

*证明.* (a) $|\chi^{(\ell)}(t)|\le C_\ell e^{-\pi t^2/2}$；$x\ge\delta$ 时 $\sum_nn^\ell e^{-\pi n^2\delta^2/2}<\infty$。

(b) 对 $n\le1/x$ 用 $\|\chi\|_\infty$，共 $A_{\mathcal P}(1/x)\le L_x^{|\mathcal P|}$ 项。对 $n>1/x$ 按 $nx\in[2^j,2^{j+1})$（$j\ge0$）分组：每组至多 $A_{\mathcal P}(2^{j+1}/x)\le(j+1+L_x)^{|\mathcal P|}\le(2(j+1)L_x)^{|\mathcal P|}$ 项，每项 $\le\sup_{t\ge2^j}|\chi(t)|$。故
$|f(x)|\le L_x^{|\mathcal P|}\|\chi\|_\infty+L_x^{|\mathcal P|}\sum_{j\ge0}(2(j+1))^{|\mathcal P|}\sup_{t\ge2^j}|\chi(t)|$。
同理 $|f'(x)|\le\sum_{n\le1/x}n\|\chi'\|_\infty+x^{-1}\sum_{n>1/x}(nx)|\chi'(nx)|\le x^{-1}L_x^{|\mathcal P|}\bigl(\|\chi'\|_\infty+\sum_j(2(j+1))^{|\mathcal P|}\sup_{t\ge2^j}t|\chi'(t)|\bigr)$；$f''$ 用 $n^2\le x^{-2}$ 与 $t^2|\chi''(t)|$。

(c) 与 O3S 引理 3.1(c) 逐字相同：$S$ 与膨胀交换；$U(S\chi)=sU\chi$ 由 O1 定理 A 与 $U(i^jh_{2j})=p^\infty_j\ell_\infty$；$U(Sf)=\ell_{\mathcal P}U(S\chi)=sUf$；比较 O2 (3) 得 (5)。这里只用半局部系数 $a_m$ 的定义（$sp_m=a_mp_{m+1}+a_{m-1}p_{m-1}$，$b_m=0$），不用其任何渐近。$\square$

**引理 3.2（Green 恒等式）.** 设 $x_0>0$，$f\in\mathcal F_{\mathsf V}$，$u\in C^2((0,x_0])$，且存在 $k\ge0$ 使 $x\to0^+$ 时 $u$、$xu'$、$x^2u''$ 都是 $O((1+|\log x|)^k)$。则 O3S (5) 成立：
$$\int_0^{x_0}u\,D^2f\,dx=x_0^2\bigl[u(x_0)f'(x_0)-u'(x_0)f(x_0)\bigr]+\int_0^{x_0}(D^2u)f\,dx .\tag{6}$$
*证明.* 同 O3S 引理 3.2，只把引理 3.1(b) 的对数界换成 $L_x^{|\mathcal P|}$：$\delta$ 处的边界项 $O(\delta(1+|\log\delta|)^{k+|\mathcal P|})\to0$，被积函数多对数增长、可积。$\square$

于是 O3S 推论 3.2′ 的泛函式 (6)（对 $g=\mathbf 1_{[-x_0,x_0]}u$，$u$ 满足引理 3.2 的假设且 $u\in L^2(0,x_0)$）逐字成立：
$$\langle g,W^{\mathsf V}f\rangle=2\,\overline{x_0^2\bigl[\bar u(x_0)f'(x_0)-\bar u'(x_0)f(x_0)\bigr]+\int_0^{x_0}(D^2\bar u)f\,dx}+c\langle g,f\rangle+\rho^2\langle g,N_{\mathsf V}f\rangle .\tag{7}$$

**引理 3.3（数算子项为 $o(M)$）.** 即 O3S 引理 3.3，逐字：对 $g\in L^2_+$，$\gamma_m:=\langle g,\psi_m\rangle$，$\varepsilon_M(g):=(\sum_{m\le M}(m/M)^2|\gamma_m|^2)^{1/2}\to0$，且对 $f\in\mathcal F^{(M)}_{\mathsf V}$ 有 $|\langle g,N_{\mathsf V}f\rangle|\le M\varepsilon_M(g)\|f\|$。

**命题 B（实性）.** 对每个实值 $g\in L^2_+$ 与每个 $m$，$i^m\langle g,\psi_m\rangle\in\mathbb R$；故 $(V_{\mathcal P}^*g)^{(r)}\in(-i)^r\mathbb R^{\mathbb N_0}$。证明与 O3S 命题 B 逐字相同（$L_v(\frac12+is)=\overline{L_v(\frac12-is)}$ 对每个 $v$ 成立）。

**命题 C（形式作用的精确式）.** 对 $x_0>0$ 与每个 $m$，
$$(Wb^{(x_0)})_m=2\,\overline{x_0^2\psi_m'(x_0)+(\rho^2m+c+\tfrac14)\int_0^{x_0}\psi_m\,dx}
=2\,\overline{\sum_{n\in\mathbb N_{\mathcal P}}\Bigl[nx_0^2\chi_m'(nx_0)+(\rho^2m+c+\tfrac14)\frac1n\int_0^{nx_0}\chi_m\,dt\Bigr]},\tag{8}$$
$\chi_m:=E_{\mathcal P}^{-1}\psi_m$。证明与 O3S 命题 C 逐字相同（第二式由 (3) 与引理 3.1(a)；$E_{\mathcal P}$ 级数在 $L^2(0,x_0)\subset L^1(0,x_0)$ 中收敛，可逐项积分）。

**注 3.4（$b^{(x_0)}$ 的系数表示）.** 与 O3S 注 3.5 相同：
$$b^{(x_0)}_m=2\sum_{j\le m}t_{jm}(-i)^j\sum_{n\in\mathbb N_{\mathcal P}}\frac1n\int_0^{nx_0}h_{2j}(t)\,dt=\pi^{-1/2}\int_{\mathbb R}\frac{x_0^{1/2-is}}{\frac12-is}\,\overline{p_m(s)L_{\mathsf V}(s)}\,ds,$$
$b^{\mathcal P}=b^{(\lambda)}$。$t_{jm}=(L^{-1})_{mj}$，其中 $G=LL^{\mathsf T}$ 是 Gram 矩阵 $G:=(\int p^\infty_ip^\infty_jw\,ds)_{i,j}=V_\infty^*E_{\mathcal P}^*E_{\mathcal P}V_\infty$ 的 Cholesky 分解（由 $T^{\mathsf T}GT=I$，$T=(t_{jm})$ 为对角元为正的上三角阵）。这与 A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 对单素数的 Cholesky 结构一致；$G$ 即 $|\ell_{\mathcal P}(\mathsf G)|^2$ 在阿基米德基下的矩阵。只作计算，不承重。§9 的脚本用第二式。

## 4. 放大引理

O3S 引理 4.1（Hermite 函数的初等性质：递推、$\sup|h_n|\le(4\pi(n+\frac12))^{1/4}$、$\sup|h_n'|\le C_1(n+2)^{3/4}$、$H_L$ 上 $\|x^jg\|\le((L+j)/\pi)^{j/2}\|g\|$、$|v(x)|^2\le2\|v\|_{L^2(x,\infty)}\|v'\|_{L^2(x,\infty)}$）与 O3S 引理 4.2（相干态 $\Psi_\alpha=\sum_nc_n(\alpha)h_n$、$F_\infty\Psi_\alpha=\Psi_{-i\alpha}$、Poisson 尾界 $|c_{n_0}|^2\le e^{-\gamma_\epsilon\mu}$）逐字适用，下文直接引用。

**引理 4.3（一切有限 $\mathcal P$ 的膨胀放大）.** 固定有限集 $\Xi\subset(0,\infty)$、$x_*>0$、$\epsilon\in(0,\frac12]$。对 $N\in\mathbb N_{\mathcal P}$ 与 $\theta\in[\frac35,\frac9{10}]$ 令
$$y:=Nx_*,\quad\alpha:=\sqrt\pi\,y(1+i\theta),\quad\mu:=|\alpha|^2=\pi(1+\theta^2)y^2,\quad M:=\Bigl\lceil\frac{\mu}{2(1-\epsilon)}\Bigr\rceil,$$
$$\chi:=\sum_{n\text{ 偶},\,n\le2M}c_n(\alpha)h_n\in\mathcal F^{(M)}_\infty,\qquad f:=E_{\mathcal P}\chi\in\mathcal F^{(M)}_{\mathsf V},\qquad r_N:=(1+\log_2N)^2,$$
坏集 $\mathfrak B_N:=\{\theta\in[\frac35,\frac9{10}]:\ \exists\,\xi\in\Xi,\ n\in\mathbb N_{\mathcal P},\ |n\xi-\theta y|<r_N\}$。对 $\xi\in\Xi$，称 $\xi$ 在 $N$ 处**分离**，若对一切满足 $n\xi\ne y$ 的 $n\in\mathbb N_{\mathcal P}$ 有 $|n\xi-y|\ge r_N$。则：
- (a) $N$ 充分大时 $\mathrm{meas}(\mathfrak B_N)\le\frac{2r_N}y\sum_{\xi\in\Xi}A_{\mathcal P}(y/\xi)\to0$；
- (b) $\|\chi\|\le1$，$\|f\|\le\kappa_{\mathcal P}$，$\|\Pi_rf\|\le\|f\|$；
- (c) 若 $\xi\in\Xi$ 在 $N$ 处分离、$\theta\notin\mathfrak B_N$，则
  $$f'(\xi)=\iota_N(\xi)\,\frac y\xi\,(\Psi^{\rm ev}_\alpha)'(y)+R_N(\xi),\qquad(\Pi_rf)'(\xi)=\tfrac12f'(\xi)+R'_N(\xi),\qquad|f(\xi)|+|(\Pi_rf)(\xi)|\le C,$$
  其中 $\iota_N(\xi):=1$ 当 $y/\xi\in\mathbb N_{\mathcal P}$，否则为 $0$；$|R_N(\xi)|+|R'_N(\xi)|\le\varrho_N(\xi)\to0$（$N\to\infty$）。$\varrho_N(\xi)$ 与 $C$ 只依赖 $\xi$、$x_*$、$\epsilon$、$\mathcal P$，与 $\theta$ 无关。
- (d) $|(\Psi^{\rm ev}_\alpha)'(y)|\ge2^{1/4}\pi y(\theta-3e^{-4\pi y^2})$。
- (e) $x_*$ 本身对一切 $N\ge N_0(\mathcal P,x_*)$ 在 $N$ 处分离（引理 1.3(b)）。故对 $\Xi\ni x_*$、$\theta\in[\frac35,\frac9{10}]\setminus\mathfrak B_N$ 与任意 $c_0<c_0^*:=\frac{15}{34}2^{1/4}(1-\epsilon)/x_*$，$N$ 充分大时 $|(\Pi_rf)'(x_*)|\ge c_0M$（$r=0,1$），$|f'(x_*)|\ge2c_0M$。

*证明.* 记 $\tau:=\Psi^{\rm ev}_\alpha-\chi=\sum_{n\text{ 偶}>2M}c_nh_n$。由 $M$ 的定义，$2M\ge\mu/(1-\epsilon)$，且 $\pi y^2=\mu/(1+\theta^2)>2(1-\epsilon)(M-1)/(1+\theta^2)$。由 O3S 引理 4.3 证明中的「尾项的一致界」（只用 O3S 引理 4.1(b)、4.2(b)），
$\sup|\tau'|\le\delta_N:=C_1A_\epsilon(2M+3)^{3/4}e^{-\gamma_\epsilon\mu/2}$，$\sup|\tau|\le(4\pi)^{1/4}A_\epsilon(2M+3)^{1/4}e^{-\gamma_\epsilon\mu/2}$，
$F_\infty\tau$ 同界；$\mu\asymp N^2$，这些界比 $N$ 的任何负幂都小。

(a) 若 $|n\xi-\theta y|<r_N$ 且 $\theta\in[\frac35,\frac9{10}]$，则 $N$ 充分大（$r_N<y/10$）时 $n\xi\in(\frac y2,y)$，故 $n<y/\xi$：对每个 $\xi$ 至多 $A_{\mathcal P}(y/\xi)$ 个 $n$，每个 $n$ 去掉长度 $2r_N/y$ 的 $\theta$-区间。$A_{\mathcal P}(y/\xi)$、$r_N$ 是 $\log N$ 的多项式，$y\asymp N$。

(b) 同 O3S；$\|E_{\mathcal P}\|=\kappa_{\mathcal P}$。

(c) 由引理 3.1(a)，$f'(\xi)=\sum_{n\in\mathbb N_{\mathcal P}}n\chi'(n\xi)$。把 $n$ 分为三类。

*精确项* $n\xi=y$（至多一个，$n=y/\xi$，只在 $\iota_N(\xi)=1$ 时出现）：$n\chi'(y)=n(\Psi^{\rm ev}_\alpha)'(y)-n\tau'(y)$，后者 $\le(y/\xi)\delta_N$。

*近处* $n\xi<4y$、$n\xi\ne y$：由分离，$|n\xi-y|\ge r_N\ge1$。$y\ge1$ 时 $t\mapsto(t+y)e^{-\pi t^2}$ 在 $t\ge\frac12$ 上递减（导数为 $e^{-\pi t^2}(1-2\pi t(t+y))<0$），故 $|\Psi_\alpha'(n\xi)|\le2^{1/4}2\pi(r_N+y)e^{-\pi r_N^2}$；又 $|\Psi_\alpha'(-n\xi)|\le2^{1/4}2\pi(n\xi+2y)e^{-\pi(n\xi+y)^2}\le2^{1/4}12\pi ye^{-\pi y^2}$。这类 $n$ 至多 $A_{\mathcal P}(4y/\xi)$ 个，每个 $\le4y/\xi$，故其总贡献
$$\le A_{\mathcal P}(4y/\xi)\,\frac{4y}\xi\Bigl[2^{1/4}\pi\bigl((r_N+y)e^{-\pi r_N^2}+6ye^{-\pi y^2}\bigr)+\delta_N\Bigr]\to0,$$
因为 $e^{-\pi r_N^2}=e^{-\pi(1+\log_2N)^4}$ 比 $N$ 的任何负幂都小。

*远处* $n\xi\ge4y$：$\chi'\in H_{2M+1}$、$\chi''\in H_{2M+2}$，$\|\chi'\|\le(8\pi(M+1))^{1/2}$，$\|\chi''\|\le8\pi(M+1)$。由 O3S 引理 4.1(d)(c)（$j=2M+2$），对 $z\ge4y$，
$$|\chi'(z)|^2\le2\Bigl(\frac{4M+4}{\pi z^2}\Bigr)^{2M+2}\|\chi'\|\|\chi''\|,\qquad\frac{4M+4}{\pi z^2}\le\frac{(1+\theta^2)(M+1)}{8(1-\epsilon)(M-1)}\Bigl(\frac{4y}z\Bigr)^2.$$
$\theta\le\frac9{10}$、$\epsilon\le\frac12$ 给 $\frac{1+\theta^2}{8(1-\epsilon)}\le\frac{1.81}4<\frac12$，故 $M$ 充分大时右端 $\le\frac12(4y/z)^2$。按 $n\xi\in[2^j\cdot4y,2^{j+1}\cdot4y)$ 分组：每组至多 $A_{\mathcal P}(2^{j+3}y/\xi)$ 项，每项 $n\le2^{j+3}y/\xi$，且 $(4y/(n\xi))^{2M+2}\le4^{-j(M+1)}$。于是远处总贡献
$$\le\bigl(2(8\pi(M+1))^{3/2}\bigr)^{1/2}2^{-(M+1)}\sum_{j\ge0}\frac{2^{j+3}y}\xi A_{\mathcal P}\Bigl(\frac{2^{j+3}y}\xi\Bigr)4^{-j(M+1)}\le C\,M^{3/4}2^{-M}\frac y\xi\Bigl(1+\log_2\frac{8y}\xi\Bigr)^{|\mathcal P|}\to0 .$$

*链投影.* 由引理 1.2，$(\Pi_rf)'(\xi)=\frac12f'(\xi)+\frac{(-1)^r}2(E_{\mathcal P}F_\infty\chi)'(\xi)$。$F_\infty\chi=\Psi^{\rm ev}_{-i\alpha}-F_\infty\tau\in H_{2M}$，$\|F_\infty\chi\|\le1$。$-i\alpha=\sqrt\pi y(\theta-i)$，所以 $\Psi_{-i\alpha}$ 是以 $\theta y$ 为中心的波包，$|\Psi_{-i\alpha}'(z)|\le2^{1/4}2\pi(|z-\theta y|+y)e^{-\pi(z-\theta y)^2}$。$\theta\notin\mathfrak B_N$ 给 $|n\xi-\theta y|\ge r_N$（一切 $n$），故近处各项同上为超多项式小量；远处用同样的有限张成衰减（只用 $F_\infty\chi\in H_{2M}$ 与 O3S 引理 4.1(c)）；尾项用 $\delta_N$。于是 $(E_{\mathcal P}F_\infty\chi)'(\xi)\to0$。

*取值.* $|f(\xi)|\le\sum_n|\chi(n\xi)|$：精确项 $\le|\Psi^{\rm ev}_\alpha(y)|+\sup|\tau|\le2^{1/4}+o(1)$；近处与远处同上（远处用 O3S 引理 4.1(d)(c) 于 $\chi\in H_{2M}$）趋于零。$(\Pi_rf)(\xi)$ 同理。全部界只经 $\theta\in[\frac35,\frac9{10}]$ 依赖 $\theta$。

(d) 同 O3S 引理 4.3(b)：$a/\sqrt\pi=y$，$2\sqrt\pi b=2\pi\theta y$，$\Psi_\alpha'(y)=2\pi i\theta y\Psi_\alpha(y)$，$|\Psi_\alpha'(-y)|\le2^{1/4}2\pi y(2+\theta)e^{-4\pi y^2}$。

(e) $\xi=x_*$ 时 $y/\xi=N$，$\iota_N=1$。对 $n\in\mathbb N_{\mathcal P}\setminus\{N\}$：
- $\frac N4\le n\le4N$ 时，由 (4)，$|nx_*-y|>x_*N/(4(\log_24N)^{C_{\mathcal P}})$；
- 否则 $|nx_*-y|\ge\frac34y$。

两者对大 $N$ 都 $\ge r_N$，故 $x_*$ 分离。由 (c)(d) 与 $\pi y^2>2(1-\epsilon)(M-1)/(1+\theta^2)$，
$|(\Pi_rf)'(x_*)|\ge2^{1/4}\theta(1-\epsilon)(M-1)/((1+\theta^2)x_*)\cdot(1-o(1))-o(1)$；而在 $[\frac35,\frac9{10}]$ 上 $\theta/(1+\theta^2)\ge\frac{15}{34}$（该函数在 $[0,1]$ 上递增）。$\square$

**注 4.4（数值）.** $\mathcal P=\{2,3\}$、$x_*=1$、$\epsilon=\frac15$、$N\in\{27,48,72,96\}$，$\theta$ 按最大间隙规则选取（§9 [K]：$\theta y$ 取 $[0.6y,0.9y]$ 被 $\mathbb N_{\mathcal P}x_*$ 点（连同两端点）分成的子区间中最长者的中点）。这些 $N$ 远在引理 4.3 的渐近区之前：$r_N>y/10$，$\mathfrak B_N$ 覆盖整个 $[\frac35,\frac9{10}]$；数值中近拷贝与 $y$、$\theta y$ 的最小间距为 $3\sim12$（直接侧）与 $3\sim5$（Fourier 侧），因 Gauss 宽度为 $O(1)$ 而可忽略。故这里演示的是放大机制，不是引理 4.3 的定量结论。结果：$f'(x_*)$ 与主项 $N(\Psi^{\rm ev}_\alpha)'(y)$ 的相对差 $\le5.6\times10^{-12}$（float64 的舍入水平）；$|f'(x_*)|/M$ 与预言 $2^{5/4}\theta(1-\epsilon)/(1+\theta^2)$ 一致到 $3\times10^{-4}$；两链分量各为 $\frac12f'(x_*)$（到 $10^{-6}$）。

## 5. 定理 A 的证明

**(i).** 固定 $x_0>0$、$r\in\{0,1\}$，记 $g:=\mathbf 1_{[-x_0,x_0]}$，$b:=b^{(x_0)}$。设 $b^{(r)}\in\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$，则存在 $C_b$ 使 $|\langle b,Wd\rangle|\le C_b\|d\|$（$d\in c_{00}\cap\ell^2_r$），且 $\langle b,Wd\rangle=\langle g,W^{\mathsf V}V_{\mathcal P}d\rangle$（有限和，不用满射；O3S 定理 A(i) 的证明）。

取 $p\in\mathcal P$，$N_K:=p^K$，$x_*:=x_0$，$\Xi:=\{x_0\}$，$\theta_K\in[\frac35,\frac9{10}]\setminus\mathfrak B_{N_K}$（由引理 4.3(a)，$K$ 大时存在），$f_K$ 如引理 4.3。令 $V_{\mathcal P}d:=\Pi_rf_K$，则 $d\in c_{00}\cap\ell^2_r$，$\|d\|\le\kappa_{\mathcal P}$。由 (7)（$u\equiv1$）与引理 3.3，
$$|\langle g,W^{\mathsf V}\Pi_rf_K\rangle|\ge2x_0^2|(\Pi_rf_K)'(x_0)|-\tfrac12\sqrt{x_0}\|\Pi_rf_K\|-|c|\|g\|\|\Pi_rf_K\|-\rho^2M_K\varepsilon_{M_K}(g)\|\Pi_rf_K\|.$$
由引理 4.3(e)，右端 $\ge M_K(2x_0^2c_0-\rho^2\kappa_{\mathcal P}\varepsilon_{M_K}(g))-O(1)\to\infty$，与 $\le C_b\kappa_{\mathcal P}$ 矛盾。$\square$

**引理 5.1（类的代数）.** 固定一类 $C$ 与基点 $x_C$。把跳点在 $x_C\Gamma_{\mathcal P}$ 中的有限阶跃函数 $h=\sum_\gamma\beta_\gamma\mathbf 1_{[-\gamma x_C,\gamma x_C]}$ 编码为 Laurent 多项式 $\widehat h(X):=\sum_\gamma\beta_\gamma\gamma X^{e(\gamma)}\in\mathbb C[X_p^{\pm1}:p\in\mathcal P]$。则：
- (a) 编码是线性双射；$\theta_p$ 对应乘以 $(1-X_p)$，$\theta_{\mathsf V}$ 对应乘以 $\Pi(X):=\prod_{p\in\mathcal P}(1-X_p)$；
- (b) 类 $C$ 中有限阶跃函数的 $\theta_{\mathsf V}$ 像恰对应主理想 $(\Pi)$；
- (c) $\widehat h\in(\Pi)$ 当且仅当对每个 $p$，$\widehat h|_{X_p=1}\equiv0$；
- (d) 一般有限阶跃函数 $g=\sum_Cg_C$ 属于 $\theta_{\mathsf V}$（有限阶跃）的像，当且仅当每个 $g_C$ 属于；$g_C$ 的编码即 $G_C$。

*证明.* (a) $\theta_p\mathbf 1_{[-\gamma x_C,\gamma x_C]}=\mathbf 1_{[-\gamma x_C,\gamma x_C]}-p^{-1}\mathbf 1_{[-p\gamma x_C,p\gamma x_C]}$（因 $\mathbf 1_{[-a,a]}(\cdot/p)=\mathbf 1_{[-pa,pa]}$），编码为 $\gamma X^{e(\gamma)}-p^{-1}(p\gamma)X^{e(\gamma)+e_p}=\gamma X^{e(\gamma)}(1-X_p)$。

(b) 由 (a)，$\theta_{\mathsf V}h\leftrightarrow\Pi\cdot\widehat h$，而 $\widehat h$ 跑遍 Laurent 多项式环。

(c) Laurent 多项式环 $\mathcal L$ 是唯一分解整环（多项式环的局部化），其单位为 $cX^e$；$1-X_p$ 在多项式环中是素元且不整除任何 $X_q$，故在 $\mathcal L$ 中仍是素元，且两两不相伴。故 $\widehat h\in(\Pi)$ 当且仅当每个 $1-X_p$ 整除 $\widehat h$。固定 $p$：必要性用代换 $X_p\mapsto1$ 的环同态 $\mathcal L\to\mathcal L_p:=\mathbb C[X_q^{\pm1}:q\ne p]$；充分性：取 $k$ 使 $X_p^k\widehat h\in\mathcal L_p[X_p]$，它除以 $1-X_p$ 的余式为 $(X_p^k\widehat h)|_{X_p=1}=\widehat h|_{X_p=1}=0$，而 $X_p^k$ 是单位。

(d) $\theta_{\mathsf V}$ 保持类（$\theta_p$ 只作 $p$ 倍膨胀）。若 $g=\theta_{\mathsf V}h$，按类分解 $h=\sum h_C$，则 $g_C=\theta_{\mathsf V}h_C$；反之相加。$\square$

**引理 5.2（部分矩）.** 设 $G_C\notin(\Pi)$。取 $p$ 使 $B(Y):=G_C|_{X_p=1}=\sum_fb_fY^f\not\equiv0$（$Y=(X_q)_{q\ne p}$，$f\in\mathbb N_0^{\mathcal P\setminus p}$），取 $f_0$ 为 $\mathrm{supp}\,B$ 在分量序下的一个极小元，令 $K_0:=\max_{i\in C}e_p(q_i)$，并对 $K\ge K_0$ 令 $N_K:=p^K\prod_{q\ne p}q^{(f_0)_q}\in\mathbb N_{\mathcal P}$。定义部分矩
$$\mathfrak m_C(N):=x_C\sum_{i\in C:\ q_i\mid N}a_iq_i\qquad(q\mid N\iff N/q\in\mathbb N_{\mathcal P}).\tag{9}$$
则 $\mathfrak m_C(N_K)=x_Cb_{f_0}\ne0$（$K\ge K_0$）。

*证明.* $K\ge K_0$ 时 $e_p(q_i)\le K$ 自动成立，故 $q_i\mid N_K\iff e(q_i)|_{\mathcal P\setminus p}\le f_0$（分量序）。于是 $\sum_{q_i\mid N_K}a_iq_i=\sum_{f\le f_0}b_f$；由 $f_0$ 的极小性，$\mathrm{supp}\,B$ 中满足 $f\le f_0$ 的只有 $f_0$。$\square$

例：$\mathcal P=\{2,3\}$，$g=\theta_2\mathbf 1_{[-1,1]}=\mathbf 1_{[-1,1]}-\frac12\mathbf 1_{[-2,2]}$，$G=1-X_2$。全轨道矩 $G(1,1)=0$，但取 $p=3$ 得 $B=1-X_2$、$f_0=0$、$N_K=3^K$，$\mathfrak m(3^K)=1$；而 $2\mid N$ 时 $\mathfrak m(N)=0$（§9 [M]）。

一般地，由 (9)，$\mathfrak m_C(N)=x_C\sum_{e\le e(N)}[G_C]_e=x_C\bigl[G_C\cdot\prod_p(1-X_p)^{-1}\bigr]_{e(N)}$，其中 $[\cdot]_e$ 为 $X^e$ 的系数，$\prod_p(1-X_p)^{-1}=\sum_{e\in\mathbb N_0^{\mathcal P}}X^e$ 为形式幂级数。故 $G_C\in(\Pi)$ 当且仅当 $\mathfrak m_C$ 只在有限个 $N$ 上非零：$G_C=\Pi H$ 时 $H$ 为多项式（定理 A(ii)(a) 的括注），$\mathfrak m_C(N)=x_C[H]_{e(N)}$；反之若 $G_C\cdot\prod_p(1-X_p)^{-1}$ 是多项式 $H$，则 $G_C=\Pi H$。引理 5.2 给出一族明确的非零高度 $N_K$。

**引理 5.3（单个超越比值类的回避）.** 设 $\beta>0$，$\beta\notin\Gamma_{\mathcal P}$，$p\in\mathcal P$，$c\in\mathbb N_{\mathcal P}$，$N_K:=p^Kc$，$(r_K)$ 为正数列，$r_K=O(K^2)$，且 $r_K/N_K$ 自某项起单调递减（由 $r_K=O(K^2)$，$r_K/N_K\to0$）。则
$$H:=\{K\in\mathbb N:\ \mathrm{dist}(N_K,\mathbb N_{\mathcal P}\beta)<r_K\}$$
的补集无界。

*证明.* 对 $K\in H$ 取 $n_K\in\mathbb N_{\mathcal P}$，使 $|n_K\beta-N_K|<r_K$，令 $\gamma_K:=N_K/n_K\in\Gamma_{\mathcal P}$。令 $E_K:=\log_2(2N_K\max(1,\beta^{-1}))=K\log_2p+c_1$，$c_1:=\log_2(2c\max(1,\beta^{-1}))$；$E_K\ge1$ 且随 $K$ 递增。取 $K_1$ 使 $r_K/N_K$ 在 $K\ge K_1$ 上递减且 $\le\frac14$。则 $K\ge K_1$、$K\in H$ 时：
- $n_K\beta>N_K-r_K\ge N_K/2$，即 $n_K\ge N_K/(2\beta)$；同理 $n_K\le2N_K/\beta$；
- $|\beta-\gamma_K|=|n_K\beta-N_K|/n_K<2\beta r_K/N_K\le\beta/2$；
- $\|e(\gamma_K)\|_\infty\le\max_q\max(e_q(N_K),e_q(n_K))\le\max(\log_2N_K,\log_2n_K)\le E_K$。

*断言 1.* 若 $K_1\le K<K'$ 都在 $H$ 中且 $\gamma_K\ne\gamma_{K'}$，则 $(2E_{K'})^{-C_{\mathcal P}}<8r_K/N_K$。

理由：$\gamma_K/\gamma_{K'}\in\Gamma_{\mathcal P}\setminus\{1\}$ 的指数不超过 $E_K+E_{K'}\le2E_{K'}$，且 $2E_{K'}\ge2$，由引理 1.3(a)，$|\log(\gamma_K/\gamma_{K'})|>(2E_{K'})^{-C_{\mathcal P}}$。另一方面，由 $|\log(1+t)|\le2|t|$（$|t|\le\frac12$），
$$|\log(\gamma_K/\gamma_{K'})|\le\frac{2|\gamma_K-\beta|}\beta+\frac{2|\gamma_{K'}-\beta|}\beta<\frac{4r_K}{N_K}+\frac{4r_{K'}}{N_{K'}}\le\frac{8r_K}{N_K}.$$

于是 $E_{K'}>\frac12(N_K/(8r_K))^{1/C_{\mathcal P}}$，即 $K'>\Phi(K):=\bigl(\frac12(N_K/(8r_K))^{1/C_{\mathcal P}}-c_1\bigr)/\log_2p$；由 $N_K/r_K\ge c'p^K/K^2$，$\Phi(K)$ 随 $K$ 指数增长。

*断言 2.* 对每个 $\gamma\in\Gamma_{\mathcal P}$，$\{K\in H:K\ge K_1,\ \gamma_K=\gamma\}$ 有限：$\gamma\ne\beta$（因 $\beta\notin\Gamma_{\mathcal P}$），而 $|\beta-\gamma|<2\beta r_K/N_K\to0$。

若 $H$ 有限，结论显然。否则取 $K_2\ge K_1$，使 $K\ge K_2$ 时 $\Phi(K)>K+1$。对任意 $K^*\ge K_2$，取 $K_a\in H$，$K_a\ge K^*$，并令 $K_b:=\max\{K\in H:K\ge K_1,\ \gamma_K=\gamma_{K_a}\}$（由断言 2 有限；$K_b\ge K_a$）。$H$ 中大于 $K_b$ 的元 $K$ 都有 $\gamma_K\ne\gamma_{K_b}$，由断言 1 得 $K>\Phi(K_b)>K_b+1$。故 $K_b+1\notin H$，且 $K_b+1>K^*$。$\square$

**(ii).** (a) 即引理 5.1(c)(d)。

(b) 设 $G_C\notin(\Pi)$，按引理 5.2 取 $p$、$f_0$、$N_K$。固定 $r\in\{0,1\}$，并设 $(V_{\mathcal P}^*g)^{(r)}\in\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$；如 (i)，存在 $C_g$ 使 $|\langle g,W^{\mathsf V}V_{\mathcal P}d\rangle|\le C_g\|d\|$（$d\in c_{00}\cap\ell^2_r$）。令 $\Xi:=\{x_1,\dots,x_n\}$，$x_*:=x_C$，$y_K:=N_Kx_C$。断言：存在无穷多个 $K\ge K_0$，使每个 $x_i$ 都在 $N_K$ 处分离（阈值 $r_{N_K}$）。

- **$i\in C$.** 点 $nx_i=nq_ix_C$。若 $nq_i\ne N_K$，令 $\gamma:=nq_i/N_K\in\Gamma_{\mathcal P}\setminus\{1\}$。$\gamma\in[\frac14,4]$ 时，$\|e(\gamma)\|_\infty\le\log_2(4N_K)$（$nq_i\le4N_K$），由引理 1.3(a) 与中值定理（同 (4) 的证明），$|nx_i-y_K|\ge x_CN_K/(4(\log_24N_K)^{C_{\mathcal P}})$；$\gamma\notin[\frac14,4]$ 时，$|nx_i-y_K|\ge\frac34y_K$。两者对大 $K$ 都 $\ge r_{N_K}$。
- **$i\in C'\ne C$，$\beta:=x_{C'}/x_C$ 为代数数.** 点 $nx_i=nq_i\beta x_C=\gamma\beta y_K$，$\gamma:=nq_i/N_K\in\Gamma_{\mathcal P}$。$\gamma\beta\in[\frac14,4]$ 时 $\|e(\gamma)\|_\infty\le\log_2(4N_K/\beta)+O(1)$。由引理 1.3(c)，$|nx_i-y_K|\ge y_K|\log(\gamma\beta)|/4>y_K(C\log N_K)^{-C_{\mathcal P,\beta}}/4\ge r_{N_K}$；$\gamma\beta\notin[\frac14,4]$ 时 $\ge\frac34y_K$。
- **至多一个类 $C^\dagger$ 的比值 $\beta^\dagger$ 为超越数.** $\mathbb N_{\mathcal P}x_i=\mathbb N_{\mathcal P}q_i\beta^\dagger x_C\subset\mathbb N_{\mathcal P}\beta^\dagger x_C$，故 $\mathrm{dist}(y_K,\mathbb N_{\mathcal P}x_i)\ge x_C\,\mathrm{dist}(N_K,\mathbb N_{\mathcal P}\beta^\dagger)$。对 $\beta^\dagger$、$N_K=p^K\cdot\prod_{q\ne p}q^{(f_0)_q}$ 与 $r_K:=r_{N_K}/x_C$ 用引理 5.3（$r_K=O(K^2)$，且 $r_K/N_K$ 自某项起递减），得无穷多个 $K$ 使这一距离 $\ge r_{N_K}$；这一类没有精确命中（$y_K/x_i\notin\Gamma_{\mathcal P}$）。
- **$|\mathcal P|=1$.** 对任何 $\beta\notin p^{\mathbb Z}$，$\mathrm{dist}(p^K,p^{\mathbb N_0}\beta)\ge p^K(1-p^{-\nu})$，$\nu:=\mathrm{dist}(\log_p\beta,\mathbb Z)>0$。故一切其它类都分离，不需要比值条件。

沿这无穷多个 $K$，取 $\theta_K\notin\mathfrak B_{N_K}$（引理 4.3(a)，$\Xi$ 为全部跳点），$f_K$ 如引理 4.3。由引理 4.3(c)：
- $i\in C$ 且 $q_i\mid N_K$ 时，$f_K'(x_i)=(N_K/q_i)(\Psi^{\rm ev}_\alpha)'(y_K)+o(1)$；
- 其余 $i$，$f_K'(x_i)=o(1)$；
- 一切 $i$ 都有 $(\Pi_rf_K)'(x_i)=\frac12f_K'(x_i)+o(1)$，且 $f_K(x_i)$、$(\Pi_rf_K)(x_i)$ 有界。

由 $x_i^2\cdot N_K/q_i=q_ix_C\cdot y_K$ 与 (9)，
$$\sum_ia_i\overline{x_i^2(\Pi_rf_K)'(x_i)}=\tfrac12\,\mathfrak m_C(N_K)\,\overline{y_K(\Psi^{\rm ev}_\alpha)'(y_K)}+o(1),\qquad|\mathfrak m_C(N_K)|=x_C|b_{f_0}|>0.\tag{10}$$
$\langle g,W^{\mathsf V}\Pi_rf_K\rangle$ 由 (7) 对各项求和（$u\equiv1$）：导数项为 $2\sum_ia_i\overline{x_i^2(\Pi_rf_K)'(x_i)}$，其余项如 (i)。于是
$$|\langle g,W^{\mathsf V}\Pi_rf_K\rangle|\ge x_C|b_{f_0}|\,2^{1/4}\pi\theta_Ky_K^2(1-o(1))-o(M_K)-O(1)\to\infty$$
（$\pi y_K^2\ge2(1-\epsilon)(M_K-1)/(1+\theta_K^2)$，故主项 $\gtrsim M_K$），与 $\le C_g\kappa_{\mathcal P}$ 矛盾。

(c) 由 (a)(b) 取逆否：(b) 的条件在所列情形自动成立（单类时没有其它类；双类时任取不被整除的一类为 $C$，其余只有一类；代数比值时没有超越比值类；$|\mathcal P|=1$ 时不需要条件）。「严格弱于」：$|\mathcal P|\ge2$ 时，例如 $G=1-X_{p_1}$ 有 $G(1,\dots,1)=0$，而 $G|_{X_{p_2}=1}=1-X_{p_1}\not\equiv0$，所以 $G\notin(\Pi)$。

(d) 是所陈述的未判定部分。$\square$

**(iii).** 与 O3S 定理 A(iii) 的证明相同，改动如下。设 $u\in\mathcal F_{\mathsf V}$，$u(x_0)\ne0$，$g:=\mathbf 1_{[-x_0,x_0]}u$。由 (3)，$u=E_{\mathcal P}\chi_u$，$\chi_u\in\mathcal F_\infty$；由引理 3.1(b)，$u$、$xu'$、$x^2u''$ 为 $O(L_x^{|\mathcal P|})$，$D^2u=x^2u''+2xu'+\frac14u\in L^2(0,x_0)$，$g\in L^2_+$，引理 3.2 适用（$k=|\mathcal P|$）。由 (7)，
$$|\langle g,W^{\mathsf V}f\rangle|\ge2x_0^2|u(x_0)||f'(x_0)|-2x_0^2|u'(x_0)||f(x_0)|-2\|D^2u\|_{L^2(0,x_0)}\|f\|-|c|\|g\|\|f\|-\rho^2M\varepsilon_M(g)\|f\| .$$
以 $f=\Pi_rf_K$ 代入（引理 4.3，$\Xi=\{x_0\}$，$x_*=x_0$，$N_K=p^K$，$\theta_K\notin\mathfrak B_{N_K}$）：由引理 4.3(c)(e)，$|(\Pi_rf_K)(x_0)|\le C$，$|(\Pi_rf_K)'(x_0)|\ge c_0M_K$；由引理 3.3，右端 $\ge M_K(2x_0^2|u(x_0)|c_0-\rho^2\kappa_{\mathcal P}\varepsilon_{M_K}(g))-O(1)\to\infty$；如 (i) 得矛盾。

取 $u=\psi_0$：由 (3) 与 $U(h_0)=2^{-3/4}\pi^{-1/2}\ell_\infty$（$U^{-1}\ell_\infty=2\sqrt\pi e^{-\pi x^2}$），
$$\psi_0(x)=2\sqrt\pi\,p_0\sum_{n\in\mathbb N_{\mathcal P}}e^{-\pi n^2x^2}>0,\qquad p_0=\Bigl(\int w\,ds\Bigr)^{-1/2}.$$
于是 $V_{\mathcal P}^*(\mathbf 1_{[-x_0,x_0]}\psi_0)=P^{\rm seq}_{x_0}e_0\notin\mathrm{Dom}(T_{\max})$，而 $e_0\in\mathrm{Dom}(T_0)$。交换陈述的论证（$V_{\mathcal P}$ 酉，$P^{\rm seq}_{x_0}$ 为正交投影，$\Gamma T_0\Gamma=T_0$ 由 O3U 引理 3.1′(c)）逐字相同。$\square$

**注 5.4（$\eta_{\mathsf V}$ 传输）.** $g_\eta:=E_{\mathcal P}\mathbf 1_{[-\lambda,\lambda]}=\sum_{n\in\mathbb N_{\mathcal P}}\mathbf 1_{[-\lambda/n,\lambda/n]}$（$L^2$ 收敛）也不在 $V_{\mathcal P}\mathrm{Dom}(T_{\max})$ 中，两链分量皆然。

*证明.* 对 $f\in\mathcal F_{\mathsf V}$，$\langle g_\eta,W^{\mathsf V}f\rangle=\sum_n\langle\mathbf 1_{[-\lambda/n,\lambda/n]},W^{\mathsf V}f\rangle$（$L^2$ 中绝对收敛），按 (7) 每项的导数部分为 $2\overline{(\lambda/n)^2f'(\lambda/n)}$。由引理 3.1(b)，$(\lambda/n)^2|f'(\lambda/n)|=O(n^{-1}(\log n)^{|\mathcal P|})$，在 $\mathbb N_{\mathcal P}$ 上可和。

取 $x_*=\lambda$、$N=N_K=p^K$，$\Xi_N:=\{\lambda/n:n\in\mathbb N_{\mathcal P},n\le N^3\}$（多对数个点），$\theta\notin\mathfrak B_N$（对 $\Xi_N$，坏集测度 $\le2r_NA_{\mathcal P}(N^3)A_{\mathcal P}(N^4)/y\to0$），并取 $f=\Pi_rf_K$。

- *精确项.* 对 $n\le N^3$，点 $n'\lambda/n$ 中 $n'=Nn$ 落在 $y$ 上（引理 4.3(c) 的余项另计）。它们合计
$\sum_{n\le N^3}(\lambda/n)^2\cdot Nn\cdot\frac12(\Psi^{\rm ev}_\alpha)'(y)=\frac12\lambda\,y(\Psi^{\rm ev}_\alpha)'(y)\sum_{n\le N^3}n^{-1}=\frac12\lambda\,\zeta_{\mathcal P}(1)\,y(\Psi^{\rm ev}_\alpha)'(y)+O(y^2N^{-3}(\log N)^{|\mathcal P|})$，
其中 $\zeta_{\mathcal P}(1):=\sum_{n\in\mathbb N_{\mathcal P}}n^{-1}=\prod_p(1-p^{-1})^{-1}$；$n>N^3$ 的精确项含在下面第三条的粗界中。轨道矩的形式写法是 $\lambda\zeta_{\mathcal P}(1)\ne0$。
- *$n\le N^3$ 的非精确项.* $n'/(Nn)\in\Gamma_{\mathcal P}\setminus\{1\}$。比值在 $[\frac14,4]$ 中时指数 $\le4\log_2(4N)$，由引理 1.3(a)，距离 $\ge y(4\log_24N)^{-C_{\mathcal P}}/4\ge r_N$。于是每个 $\xi=\lambda/n$ 都分离，按引理 4.3(c) 的估计（$\xi=\lambda/n$ 的界对 $n\le N^3$ 一致：近处 $A_{\mathcal P}(4Nn)\cdot4Nn$ 乘超多项式小量，远处 $CM^{3/4}2^{-M}Nn(\log Nn)^{|\mathcal P|}$）乘以 $(\lambda/n)^2$ 后对 $n\le N^3$ 求和趋于零。
- *$n>N^3$ 的项.* 在 $[0,4y]$ 上 $|\chi'|\le2^{1/4}\pi\cdot6y+\delta_N$，故近处部分 $\le(\lambda/n)^2(4yn/\lambda)A_{\mathcal P}(4yn/\lambda)\cdot Cy$；远处部分 $\le(\lambda/n)\,y\,(1+\log_2(8yn/\lambda))^{|\mathcal P|}CM^{3/4}2^{-M}$（引理 4.3(c) 远处估计乘以 $(\lambda/n)^2$）。由 $\sum_{n\in\mathbb N_{\mathcal P},n>X}A_{\mathcal P}(Cn)/n\le C'(\log X)^{2|\mathcal P|}/X$，对 $n>N^3$ 的总和为 $O(y^2(\log N)^{2|\mathcal P|}N^{-3})+o(1)\to0$。Fourier 侧（$E_{\mathcal P}F_\infty\chi$）同理。
- *取值项与其余项.* $\sum_n|\frac14\int_0^{\lambda/n}f|\le\frac14\sum_n(\lambda/n)^{1/2}\|f\|$ 有界；$c$ 项与数算子项直接对 $g_\eta$ 用 Cauchy–Schwarz 与引理 3.3。

于是 $|\langle g_\eta,W^{\mathsf V}\Pi_rf_K\rangle|\ge\lambda\zeta_{\mathcal P}(1)2^{1/4}\pi\theta y^2(1-o(1))-o(M)-O(1)\to\infty$。$\square$

**注 5.5（Fourier 侧避让是必要的）.** 若 $\theta N=n_1\in\mathbb N_{\mathcal P}$（$x_*=1$），则 $E_{\mathcal P}F_\infty\chi$ 的第 $n_1$ 个拷贝的中心正落在 $n_1x_*=\theta y$ 上：
$$n_1\Psi'_{-i\alpha}(\theta y)=-2\pi i\,\theta Ny\,2^{1/4}e^{-i\pi\theta y^2},\qquad N\Psi_\alpha'(y)=2\pi i\,\theta Ny\,2^{1/4}e^{i\pi\theta y^2},$$
二者之比为 $-e^{-2\pi i\theta y^2}=-e^{-2\pi in_1N}=-1$。于是 $(\Pi_0f)'(x_*)$ 的主项完全抵消，$(\Pi_1f)'(x_*)$ 的主项加倍；对一般 $x_*$，比为模 $1$ 的数 $-e^{-2\pi in_1Nx_*^2}$，两链主项的模为 $|1\pm e^{i\varphi}|/2$ 倍。§9 [K] 的对照数值（$N=27,\theta=24/27$；$N=48,\theta=36/48$）给链 $0$ 的分量 $0.0000$、链 $1$ 的分量 $2.0000$（以 $\frac12f'$ 为单位）；一般 $x_*$ 的比值公式由完整复核以独立代码在 $x_*=0.7,0.9$ 核对（到 $2\times10^{-6}$）。$\mathcal P=\{2\}$ 时 O3S 用固定的 $\theta_*\in(\frac12,1)$ 已自动避开 $2^{\mathbb Z}$；$|\mathcal P|\ge2$ 时 $\mathbb N_{\mathcal P}/N$ 在 $\mathbb R_+$ 中渐稠，固定的 $\theta$ 不能像 O3S 那样自动避开。本文件对每个 $N$ 在坏集外重选 $\theta$（只需计数与测度，也适用于超越比值类）。对单个跳点或只含代数比值类的组合，也可固定一个代数数 $\theta\in[\frac35,\frac9{10}]$，使对一切 $\xi\in\Xi$ 有 $\beta_\xi:=\xi/(\theta x_*)\notin\Gamma_{\mathcal P}$（例如取次数大于 $[\mathbb Q(\xi/x_*:\xi\in\Xi):\mathbb Q]$ 的代数数 $\theta$；若 $\beta_\xi=\gamma\in\Gamma_{\mathcal P}$，则 $\theta=(\xi/x_*)/\gamma$ 落在该域中）：此时 $|n\xi-\theta y|=\theta y|\gamma\beta_\xi-1|$（$\gamma=n/N$），由引理 1.3(c) 与直接侧代数比值类同样处理。

## 6. 对 O3 的推论

**推论 D.** (a)–(f) 如 §0 第 4 条。

*证明.*
- (a) 是定理 A(i) 与注 5.4。
- (b) 是定理 A(iii)。
- (c) 是定理 A(ii) 与 §8。
- (d) 若 $b\in\mathrm{Dom}(T_{\max})$ 且 $b^{(r)}\notin\mathrm{Dom}(\mathfrak J^{(r)}_0)$，则链 $r$ 不是 $(0,0)$（否则 $\mathfrak J^{(r)}_0$ 自伴），由 O3U 引理 3.1′(c) 为 $(1,1)$。O3B 引理 D4 的证明只用 O3B (9)、(11)、命题 D1(iii)–(v)、定理 D2(iii)，均在 O3B 注 5.2 的范围内，在标架图卡下对一切极限圆链成立（O3S 推论 D(d)，逐字）。
- (e) A-NO-COMMUTATION 的 Cor E1 只对 $\mathsf V_f=\{2\},\{2,3\}$ 断言「存在 $\lambda$ 使 $[W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]\ne0$」，且前提为 UNVER-PEETRE-LOCALITY 与 UNVER-NV-NONLOCAL-CERT。定理 A(iii) 对一切有限 $\mathcal P$、每个 $\lambda$ 给出更强的、极大定义域层面的结论，且不用这两个前提。两种交换概念不同：这里是自伴延拓 $T$ 与有界算子 $P^{\rm seq}_\lambda$ 的交换（$P^{\rm seq}_\lambda T\subset TP^{\rm seq}_\lambda$），A-NO-COMMUTATION 引理 C 用的是核（分布）意义下的交换子；限定语「极大定义域层面」即为区分两者（O3S 推论 D(e) 用同一限定语，其含义见 O3S 完整复核 §3.12）。
- (f) 是比较，不承重。$\square$

**注 6.1（传输 Sonin 向量与 (H\*\*)）.** A-CM22-EIGVEC-IS-POLYSOL 命题 5.4：Sonin 本征函数 $\xi_j$ 在 $(0,\lambda)$ 上为零、在 $\lambda^+$ 处有非零跳跃。$\theta_{\mathsf V}\xi_j=\prod_p\theta_p\xi_j$ 的跳跃点在 $\lambda$ 的类中，其跳跃数据按引理 5.1 的编码等于 $\xi_j$ 在 $\lambda$ 处跳跃的编码乘以 $\Pi$（每个 $\theta_p$ 作用在跳跃上与作用在阶跃函数上相同），故按跳跃数据计算的部分矩除 $N=1$ 外全为零（一般地，被 $\Pi$ 整除的类的部分矩只在有限个 $N$ 上非零，见引理 5.2 后的说明），放大判据（只在大高度 $N$ 检测跳点处的导数项）不能排除它；$\xi_j$ 不是有限阶跃函数，定理 A 也不判定它。UNVER-LIMIT-CIRCLE-EXTENSION 的 (H\*\*) 第二半对一般 $\mathsf V$ 仍是 $\theta_{\mathsf V}$ 像的阿基米德尺度问题，与观察 E 同类。

**注 6.2（适用范围）.**
- $|\mathcal P|=1$ 的情形完全被定理 A 覆盖。O3S 注 6.2 的注记由此成为定理。
- $|\mathcal P|\ge2$ 时，定理 A(ii)(d) 的未判定部分来自异类点 $n x_{C'}$ 可能以任意好的精度逼近 $y$：比值 $\beta$ 为超越数时，Baker 下界不适用于 $\log(\gamma\beta)$。引理 5.3 说明单个这样的类只能在稀疏的高度上干扰（Baker 用于 $\gamma_K/\gamma_{K'}\in\Gamma_{\mathcal P}$）。两个以上这样的类，其干扰高度可能交替覆盖一切 $K$，本文件不排除这种 Liouville 型构形。audit_two 的相位去相关，以及换用更多的高度族（一切使 $[G_C\prod_p(1-X_p)^{-1}]_{e(N)}\ne0$ 的 $N$，不限于 $p^Kc$ 一族，并在不同的 $p$ 之间切换），都可能进一步缩小这一部分；本文件不做。
- $\sigma\ne\frac12$ 时没有半局部字典（O3B (M4)；04-ROUTE-C 第 384 行）。

## 7. $\theta_{\mathsf V}$ 像：精确恒等式与数值

记 $b^\infty:=V_\infty^*\mathbf 1_{[-\lambda,\lambda]}$（O1 (8)），$W^\infty:=D^2+\rho^2N_\infty+c$ 在 $\mathcal F_\infty$ 上，$T:=(t_{jm})$，$[N,T^{\mathsf T}]_{mj}=(m-j)t_{jm}$。

**命题 7.1.** 对一切 $g\in L^2_+$，$b_\theta(g):=V_{\mathcal P}^*\theta_{\mathsf V}g$ 满足（各分量都是有限和）
$$b_\theta(g)=T^{\mathsf T}\,V_\infty^*g,\qquad (Wb_\theta(g))_m=\bigl(T^{\mathsf T}\,W^\infty V_\infty^*g\bigr)_m+\rho^2\bigl([N,T^{\mathsf T}]\,V_\infty^*g\bigr)_m .$$
特别地，阿基米德规范下取 $g=\mathbf 1_{[-\lambda,\lambda]}$：$W^\infty b^\infty\in\ell^2$（O1 定理 C），$\|T^{\mathsf T}\|\le\|E_{\mathcal P}^{-1}\|\le\prod_p(1+p^{-1/2})$，故 $b_\theta\in\mathrm{Dom}(T_{\max})$ 当且仅当 $[N,T^{\mathsf T}]b^\infty\in\ell^2$。
*证明.* 与 O3S 命题 7.1 逐字相同（$E\to E_{\mathcal P}$，$T=V_\infty^*E_{\mathcal P}^{-1}V_{\mathcal P}$）。$\square$

**观察 E（`NUM`）.** $\mathcal P=\{2,3\}$、$\lambda=1$、阿基米德规范、$m\le1590$：
- $|(Wb_\theta)_m|m^{-1/4}$ 在 $[100,300)$、$[300,800)$、$[800,1590)$ 的均方根／最大值为 $9.51/17.65$、$9.96/17.55$、$9.42/17.39$（链 $0$）与 $9.53/18.00$、$9.96/17.74$、$9.42/17.48$（链 $1$）；
- 累积范数 $/M^{3/4}=8.52,8.51,8.03$（$M=400,800,1590$）；
- 对照：$\theta_2\mathbf 1_{[-1,1]}$、$\theta_3\mathbf 1_{[-1,1]}$ 的累积范数 $/M^{5/4}$ 稳定在 $1.25\sim1.36$；
- $\mathcal P=\{2,3,5\}$ 时 $\theta_{\mathsf V}\mathbf 1_{[-1,1]}$ 的 $/M^{5/4}$ 由 $1.90$ 降到 $0.73$，$\theta_5\mathbf 1_{[-1,1]}$ 稳定在 $1.67\sim1.78$（§9 [O][O3][TH]）。

读法同 O3S 观察 E：$\theta_{\mathsf V}$ 消去了被放大的部分，留下阿基米德尺度的增长，来源是命题 7.1 的缺陷项。数值强烈提示 $b_\theta\notin\mathrm{Dom}(T_{\max})$，但不是证明。

## 8. Sonin 路线的位置（CCM24-T4.6、CCM24-P4.5）

- 字典给 $\mathcal{So}_\lambda(X_{\mathsf V},\alpha)=\theta_{\mathsf V}\mathcal{So}_\lambda(\mathbb R)$，CCM24-T4.6 说 $\theta_S$ 是 Hilbert 同构。$m_{\mathsf V}(s)=\prod_p(1-p^{-1/2-is})$ 是局部 Sonin 生成元 $\sigma_p=\epsilon_0-p^{-1}\epsilon_1$ 的 Mellin 变换之积（每个因子的计算见 O3S §8，不承重）。
- 引理 5.1 把这一点翻成代数：在一个轨道类中，$\theta_p$ 是乘以 $1-X_p$，$\theta_{\mathsf V}$ 像是主理想 $(\prod_p(1-X_p))$，即「被全部局部 Sonin 因子整除」。定理 A(ii) 说，放大判据（部分矩）在 (ii)(b) 的范围内恰好检测每个因子 $1-X_p$ 的整除性；被部分因子整除（如 $\{2,3\}$ 中的 $\theta_2\mathbf 1_{[-1,1]}$）不够。
- Sonin 路线产生的候选（阿基米德截断数据经 $\theta_{\mathsf V}$ 传输）正是放大判据不能排除的那一类；这并不说明它们在定义域中。$\theta_{\mathsf V}$ 不与 $W$ 交错（命题 7.1 的缺陷项），Sonin 路线只告诉我们去哪一类里找 (M1) 向量。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-fpt-check.py`，输出 `route-c/evidence/route-c-o3-fpt-check.out.txt`：
- 只用 numpy；长双精度 Stieltjes，均匀网格 $h=0.05$，$|s|\le2.6N+80$；
- $N=1600$（$\mathcal P=\varnothing,\{2\},\{2,3\}$）与 $N=800$（$\{2,3,5\}$）；
- $x$ 图像部分自写 Hermite 递推，不用谱数据；
- 约 1.5 分钟，以 `python3 -I` 运行；两次复跑逐字节一致。

$\lambda=1$，阿基米德规范。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [C] | 阿基米德：$a_n$ 对 $\sqrt{(n+\frac12)(n+1)}$；$\sum_{m<M}\vert (Wb^\infty)_m\vert ^2$；导数泛函 $/M^{3/4}$ | 恒等；O1 §5 (F) 的 $594.50\to613.53$；有界 | $3.3\times10^{-15}$；$594.50,603.56,609.38,613.53$；$2.575,2.590,2.592$ | 管线对照 |
| [A] | $\mathcal P=\{2\}$ 的 $\max\vert a_n-a^\infty_n\vert /\sqrt n$ 三窗口；$\mathcal P=\{2,3\}$ 的 $\max\vert a_n-a^\infty_n\vert /\sqrt{n+1}$ 与 $(a_n-a^\infty_n)/\sqrt{n+1}$ 的主频（脚本对 $\{2,3\}$ 按 $\sqrt{n+1}$ 归一化，输出标签仍写 `/sqrt n`；按 $\sqrt n$ 第一窗口为 $1.3210$，完整复核的独立值） | O3S 的 $0.6779,0.6669,0.6600$；A-JACOBI-RESONANCE 对 $\{2,3\}$ 记录的 $\Omega_{3/2},\Omega_2,\Omega_3,\Omega_6$ | $0.6779,0.6669,0.6600$；$1.3186,1.3782,1.3165$；主频 $1.2871,1.8546,2.4810,0.7896$（另有 $0.5676=\Omega_{4/3}$、$0.2350=\Omega_{9/8}$） | 管线连续性与半局部管线对照 |
| [R] | 命题 B：$i^mb_m$ 的虚部（$x_0=0.5,1,2$ 与 $\theta_{\mathsf V}\mathbf 1_{[-1,1]}$）；$(-i)^m\psi_m(1)$、$(-i)^m\psi_m'(1)$ 的虚部 | $0$ | $1.6\times10^{-15}$；$4.2\times10^{-13}$（相对） | 实性 |
| [I] | 命题 C：$(Wb)_m$ 对 (8)，$x_0=1,0.7$ | 恒等 | 相对 $4.5\times10^{-14}$ | 精确式 |
| [D] | $(\sum_{m\le M}\vert \psi_m'(x_0)\vert ^2)^{1/2}/M^{5/4}$，$M=100,400,800,1590$ | 至少线性增长 | $0.778,0.862,0.881,0.921$（$x_0=1$）；$1.192,1.272,1.318,1.387$（$x_0=0.7$） | 放大现象 |
| [S] | 阶跃扫描 $x_0\in\{0.25,\dots,3\}$：累积 $\Vert Wb\Vert _M/M^{5/4}$，$M=400,800,1590$ | 无一平方可和 | $0.55\sim4.95$，三个 $M$ 上不衰减；除以 $x_0$ 后为 $1.47\sim2.26$ | 定理 A(i) |
| [O] | 定理 A(ii)：$\theta_2\mathbf 1_I$、$\theta_3\mathbf 1_I$、$\mathbf 1_{[2]}-2\mathbf 1_{[1]}$、$\mathbf 1_{[3]}-3\mathbf 1_{[1]}$、$\mathbf 1_{[6]}-6\mathbf 1_{[1]}$（全轨道矩为零、不在 $\theta_{\mathsf V}$ 像中）；$\mathbf 1_{[1]}-\mathbf 1_{[\sqrt2]}$、$\mathbf 1_{[1]}-\mathbf 1_{[\pi]}$（双类）；$\theta_{\mathsf V}\mathbf 1_I$（像） | 前七个按 $M^{5/4}$；最后一个降到 $M^{3/4}$ | $/M^{5/4}$：$1.31\sim1.36$、$1.25\sim1.34$、$2.63\sim2.72$、$3.75\sim4.02$、$10.75\sim11.11$、$2.85\sim3.08$、$4.93\sim5.42$；像：$0.426,0.301,0.201$，$/M^{3/4}=8.52,8.51,8.03$ | 部分矩律；$\theta_{\mathsf V}$ 像 |
| [O3] | $\mathcal P=\{2,3,5\}$，$N=800$：$\mathbf 1_I$、$\theta_5\mathbf 1_I$、$\theta_{\mathsf V}\mathbf 1_I$，$M=200,400,790$ | 前两个按 $M^{5/4}$，像下降 | $1.83\sim1.93$；$1.67\sim1.78$；$1.90,0.99,0.73$ | $\vert \mathcal P\vert =3$ |
| [TH] | 观察 E | — | 见 §7 | `NUM`，不承重 |
| [N] | 引理 3.3 的 $\varepsilon_M(\mathbf 1_{[-1,1]})$ | 递减趋零 | $0.1266,0.1062,0.0852,0.0633,0.0550,0.0473$（$M=50\sim1600$） | $o(M)$ |
| [P] | $\psi_0$ 的显式式 | 恒等、正 | 三点逆 Mellin 与显式式一致到 $10^{-10}$ | 定理 A(iii) 的输入 |
| [K] | 引理 4.3（$x$ 图像）：$N=18,27,48,72,96$，$\theta$ 由最大间隙规则（这些 $N$ 在渐近区之前，$\mathfrak B_N$ 是整个区间，见注 4.4）；对照 $\theta N\in\mathbb N_{\mathcal P}$ | $f'=N(\Psi^{\rm ev})'(y)+o(1)$；$\vert f'\vert /M\to$ 预言；链分量各半；对照中一链主项消失 | 相对差 $\le5.6\times10^{-12}$（$N\ge27$；$N=18$ 时 $3.1\times10^{-6}$）；$0.9218/0.9221$、$0.9340/0.9340$、$0.9328/0.9328$、$0.9273/0.9274$；链分量 $1.0000/1.0000$；对照 $0.0000/2.0000$ | 放大与避让的必要性 |
| [M] | 部分矩：$D(g)/(y(\Psi^{\rm ev})'(y))$ 对 $\theta_2\mathbf 1_I$、$\theta_3\mathbf 1_I$、$\theta_{\mathsf V}\mathbf 1_I$，$N=27,54,64,81$；双类在 $N=81$ | $\mathfrak m_C(N)/x_C$：$1-[2\mid N]$、$1-[3\mid N]$、$(1-[2\mid N])(1-[3\mid N])$；双类为 $1$ | 逐位一致：$1,0,0,1$；$0,0,1,0$；$0,0,0,0$；$1.000000$、$1.000000$ | 引理 5.2 |
| [B] | $\mathbb N_{\{2,3\}}$ 中相邻元的相对间隙（$N\le2^{200}$） | 不小于 $(\log N)^{-C}$ 型下界 | 各段最小相对间隙 $1.35\times10^{-2}$、$2.09\times10^{-3}$（前者来自 $3^{12}$ 与 $2^{19}$，后者来自 $3^{53}$ 与 $2^{84}$ 及其倍数）；（相对间隙）$\times\log_2(4N)\ge0.179$ | 引理 1.3 的数值面 |

## 10. 障碍记录（替代路线库 §8 模板）

**原目标及精确量词.** 一般有限 $\mathcal P$、全部 $\sigma>0$、给定 $\lambda>0$：$T_0$ 的亏指数与清楚指定的自伴延拓数据（主计划 O3）。本子命题是其中 $\sigma=\frac12$、一切有限 $\mathcal P\ne\varnothing$ 的延拓选择候选 (M1) 与 (M2) 的截断交换形式。

**断点位置与目前最强的严格结论.**
- 无条件（一切有限 $\mathcal P\ne\varnothing$、$\sigma=\frac12$、一切 $\lambda>0$、任意 $(\rho^2,c)$）：
  - 定理 A：截断向量 $b^{\mathcal P}$ 两链分量都不在极大定义域中；阶跃组合在 (ii)(b) 的范围内，凡不在 $\theta_{\mathsf V}$ 像中者都被排除；不存在与截断交换的自伴延拓；
  - 注 5.4（$\eta_{\mathsf V}$ 传输）、命题 B、C、7.1、推论 D。
- 断点：
  - $\theta_{\mathsf V}$ 像的定义域归属（对阿基米德规范下的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$，观察 E 给出数值否定）；
  - $|\mathcal P|\ge2$ 时 (ii)(d) 所列的组合；
  - (M1) 的其它来源；(M3)（需要 $(\mathrm S^0_{\mathcal P,\sigma})$ 型渐近）；(M4)；
  - 实际链的亏指数（仍以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件，O3U 推论 8.1(a)）。

**障碍类型及证据强度.**
- 严格：定理 A、注 5.4、命题 B、C、7.1、推论 D。
- 条件：无。
- 数值：观察 E。
- 猜测：无。

**路线 audit_one（选择，已完成）.**
- 关键引理：引理 1.3、4.3、5.2、5.3。
- 输入：O3S 的引理、CLASSIC-BakerLinearForms、计数函数。
- 损失：(ii)(d)；对 $\theta_{\mathsf V}$ 像不敏感。
- 是否换对象：否。
- 已检验到哪步：全部完成；经完整独立对抗复核与最终独立增量复核（均 PASS，§11）。
- 下一步：用 audit_two 或更多的高度族缩小 (ii)(d)（见注 6.2）。

**路线 audit_two（相位去相关，未执行）.**
- 关键思路：对 $\theta$ 求导数泛函的二阶矩；同类拷贝间距 $\ge x_C\gg1/y$。
- 与 audit_one 的机制差异：不用 Diophantine 输入，靠相干态相位随 $\theta$ 的转动分开拷贝。
- 损失：距离 $\lesssim1/y$ 的异类拷贝。
- 是否换对象：否。
- 已检验到哪步：只到机制的表述（§2）。
- 下一步：与 audit_one 合用，把 (ii)(d) 缩小到「超近点加部分矩巧合」的构形，或找到其它刻画。

**路线 audit_seven（压缩波包，未执行）.**
- 关键思路：位置宽度 $\sigma_N\to0$ 的压缩相干态，以局部化代替间隙（§2 audit_seven）。
- 与 audit_one 的机制差异：同类与有理比值类只用整数间隙、不用 Baker；Fourier 侧不需坏集。
- 损失：无理代数比值类仍需引理 1.3(c)，超越比值类仍需引理 5.3 型论证；需要压缩态在 Hermite 基下的新尾界。
- 是否换对象：否。
- 已检验到哪步：只到机制的表述与量级估计（§2）。
- 下一步：证明压缩态的 Hermite 尾界，给出定理 A(i)(iii) 不依赖 Baker 的证明。

**路线 audit_three、audit_four（阻断）.** audit_three 回到同一间隙问题；audit_four 需要半局部渐近，A-SEMILOCAL-HAS-BANDS（`NUM`）与 CCM24-GAP-ANS（`OPEN`）的 note 记录了其不可得（数值证据支持的判断）。

**路线 audit_five（解释性）.** 见 §8。

**路线 audit_six（排除）.** Friedrichs 延拓：$T_0$ 不下有界（§2 audit_six），不适用，不使用。

**本次记录选择继续的路线与依据.** audit_one：Baker 下界在经典清单中，给出强分离，并使代数比值的异类不干扰；Fourier 侧避让只需计数与测度；证明与 O3S 的结构一致，复用其全部初等引理；audit_two、audit_seven 各需新的估计（相位的二阶矩、压缩态的尾界），留作下一步。

**本次记录实际完成的证明或反证及其文件位置.** 本文件：引理 1.3（§1.1）；引理 3.1、3.2（§3）；引理 4.3（§4）；引理 5.1–5.3 与定理 A（§5）；注 5.4、注 5.5；推论 D（§6）；命题 7.1（§7）。数值对照见 §9 与 `route-c/evidence/route-c-o3-fpt-check.py`。

**尚未解决的最小断点.**
1. $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}\in\mathrm{Dom}(T_{\max})$？（数值：否，$\mathcal P=\{2\},\{2,3\},\{2,3,5\}$）
2. (ii)(d)；
3. $(\mathrm S_{\mathcal P,\sigma})$；
4. O3U 留下的无穷谱线、临界情形。

**原目标是否结清.** 否。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i)（实际链的亏指数）的覆盖不变。

**建议下一项研究任务.** 继续 O3。截断路线在 $\sigma=\frac12$ 的阶跃层面已基本走完（只剩 $\theta_{\mathsf V}$ 像与 (ii)(d)），故下一项研究宜转向以下之一：
- 子问题 (i) 的输入 $(\mathrm S_{\mathcal P,\sigma})$（O2 的 (S) 即 $\mathcal P=\{2\}$、$\sigma=\frac12$ 的单线情形），或不经完整渐近直接判定实际链亏指数的路线；
- (θ)：$\theta_{\mathsf V}$ 像的严格判定，即命题 7.1 的缺陷项在阿基米德尺度上的结构；
- (b′)、(d)。

历史任务原文已导出本地；数学问题及当时处置见处置文件 §5。

## 11. 独立复核及处置

完整独立对抗复核（第 1 位代理，专属只读工作区）：PASS；BLOCKER 0／MAJOR 0／MINOR 6（O3FR-01–O3FR-06）＋可选 1（O3FR-07），均已文字处置。原报告 `route-c/reviews/route-c-o3-fpt-adversarial-review.md`（sha256 5533868f0b8d458b1ae24e13f46a7d874a93f846156502439af5b910e5e52c58，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-fpt-review-disposition.md` §2。复核人逐步手推核对了字典 (1)(2)、$\kappa_{\mathcal P}$、$\|E_{\mathcal P}^{\pm1}\|$、计数界与 $V_{\mathcal P}$ 的酉性，引理 1.1–1.3（CLASSIC-BakerLinearForms 的前提逐项满足）、3.1–3.3、(5)–(7)、命题 B、C、注 3.4，引理 4.3 (a)–(e)（常数 $\frac{1.81}4<\frac12$ 与 $\frac{15}{34}$，对 $\theta$ 一致），定理 A (i)(ii)(iii)（含 (ii)(d) 恰为 (b) 的补），引理 5.1–5.3（含对引理 5.3 的反例尝试），注 5.4、5.5，推论 D (a)–(f) 与命题 7.1；确认凡写「与 O3S 逐字相同」处 O3S 的原论证不依赖 $\mathcal P=\{2\}$，没有 `NUM`／`CONJ`／`OPEN`／`THM-COND` 记录承重，Størmer／Pólya 型间隙定理、Plancherel–Rotach 渐近与 Mehler 核都没有使用，证明恰在引理 4.3 主项的因子 $N$ 处用到 $E_{\mathcal P}\ne1$。作者脚本复跑逐字节一致；与作者脚本不共享代码的独立脚本（Gram–Cholesky 路线在 $M\le400$ 上逐位复现 §9 的 [S][O][TH][N][D][P] 并核对命题 C、7.1；mpmath 构造引理 4.3 的检验函数并核对注 5.5 一般 $x_*$ 的公式；部分矩律的多类与非平凡基点组合；常数与不等式；引理 5.3 的数值对抗）与稿件的严格陈述没有矛盾。

处置不改任何定理、引理、命题、推论的结论与式号：
- 注 5.5 末句改为「固定的 $\theta$ 不能自动避开，本文件逐 $N$ 重选；对单个跳点或只含代数比值类的组合也可固定代数数 $\theta$」（O3FR-01）；
- 注 4.4 与 §9 [K] 说明数值所用的 $N$ 在引理 4.3 的渐近区之前、$\theta$ 按最大间隙规则选取；§9 [A] 与 Q-CONTROL 注明 $\{2,3\}$ 按 $\sqrt{n+1}$ 归一化（O3FR-02）；
- 基点变换的因子改为 $\gamma\in\Gamma_{\mathcal P}$，注 6.1 改为「除 $N=1$ 外为零」，引理 5.2 后补部分矩的形式幂级数刻画（O3FR-03）；
- 路线表与 §10 补 audit_seven（压缩波包），路线计数改为三条（O3FR-04）；
- §1.2、§1.4 的复用清单，推论 D(e) 的两种交换概念，Q-CONTROL 中 $|\mathcal P|=1$ 的措辞，$\theta_{\mathsf V}$ 像归结式的适用范围，§0 与定理 A(ii)(c) 的范围限定（O3FR-05）；
- 注 5.4 的精确项只对 $n\le N^3$ 求和（O3FR-06）；
- 可选项（O3FR-07）：§9 [S][B] 的措辞、注 5.5 一般 $x_*$ 的数值、注 6.2 与 §10 补缩小 (ii)(d) 的思路、audit_six 说明中的主部式。

证据脚本、输出与输入摘录都未改动（处置文件 §3）。冻结的审稿原件在 `route-c/evidence/route-c-o3-fpt-audited-draft.md`（sha256 8744a7121792cb014af1a76683efdb0b2c07d181f8f1dd4557604abf7827d9c4）。

最终独立增量复核（第 2 位代理，专属只读快照）：PASS；BLOCKER 0／MAJOR 0／MINOR 3（O3FI-01–O3FI-03）＋可选 4（O3FI-04–O3FI-07）＋信息 1（O3FI-08），复核后均已文字处置；复核人判断无需再做增量复核。原报告 `route-c/reviews/route-c-o3-fpt-incremental-review.md`（sha256 6f69f33e023fab5c76d7ab2bd0515bfe82ad1d7d8ddc2fb8c2bef2d6c38cb4a6，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-fpt-review-disposition.md` §4.1。复核人确认：
- 处置后正文相对冻结稿的 33 处改动（最小改动行数 90）都对应 O3FR 处置或状态行、§10 audit_one、§11 的回填；替换表在内存中复算得到逐字节相同的正文；式号 (1)–(10)、28 个显示公式与全部陈述标题不变；没有删去证明步骤，没有削弱已证结论，没有加入未证断言；
- 新增或改写的数学内容（引理 5.2 后的部分矩刻画、注 5.5 的固定代数 $\theta$、注 5.4 的新求和范围与误差、定理 A(ii) 的基点括注、注 6.1、Q-CONTROL、audit_six 的主部、audit_seven）独立重推与数值抽查都成立；
- 作者证据脚本复跑逐字节一致，输入摘录 27 条记录与 audit_twenty_seven 索引逐键逐值相同；§9 改动过的数字与输出或独立复算一致。

处置内容：
- 台账 scope／resolved_scope 第 (2)(c) 项补「在 (b) 的范围内」（O3FI-01）；
- 处置文件 §5 与台账对 O3U 引理 8.2 的转述补全前提，来源统一（O3FI-02）；
- 注 4.4 与处置表对最大间隙规则的描述改为「$[0.6y,0.9y]$ 被 $\mathbb N_{\mathcal P}x_*$ 点（连同两端点）分成的子区间中最长者的中点」（O3FI-03）；
- 推荐提示词改为核对 O3U 推论 7.3 的抵消在可数谱线下是否保持（O3FI-04）；
- 台账与 README 中观察 E 与 (θ) 的规范限定、next_action 的「除 $O(j^{-1/2})$ 外」、z1_followups 一条的措辞（O3FI-05）；
- Q-CONTROL 补「$N$ 充分大时」，§10 audit_seven 的「不用 Baker」限定于同类与有理比值类（O3FI-06）；
- 处置文件对数学改动的自述（O3FI-07）；
- 注 5.5 的「到 $2\times10^{-6}$」与固定代数 $\theta$ 的存在性说明，以及各处回填（O3FI-08）。

这些修正不改任何定理、引理、命题、推论的陈述或证明的数学内容，不改式号与证据输出。
