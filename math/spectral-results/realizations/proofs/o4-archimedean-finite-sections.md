# O4（阿基米德部分）：原有限截断 $E_NWE_N$ 的预解行为——渐近等价、严格不收敛与子列刻画

> 2026-10-25 现行校准：本稿所称 O3B 猜想 6.2 已由[规范边界参数定理 B 及推论 D](o3-canonical-boundary-parameter.md)证明；下文涉及这一输入的条件已由该既有定理满足。一般半局部范围不据此扩张。历史条件式保留用于识别原证明的输入位置。

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 8＋可选 1，均已文字处置，§11）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 2＋信息 3，均已文字处置，§11）。

本地子命题 O4-ARCH-FINITE-SECTIONS。正式基线 audit_twenty_seven。本文件处理 UNVER-C-PROLATE-REALIZATION 子问题 (iii)（「对选定的自伴实现，截断 $E_NWE_N$ 的强预解收敛与余项」）在 $\mathcal P=\varnothing$ 的部分：主要对象为 $\sigma=\frac12$、一切 $\lambda>0$ 与 O1 的指定实现 $T_{sa}$；§7 对 $\sigma\ne\frac12$ 与提议选择 $T_{sa}(\sigma)$ 作可选推广；§8 写明一般 $(\mathcal P,\sigma)$ 仍需的输入。复用本地已审成果 O1、O2、O3 首个子命题（下称 O3U）与第二个子命题（[route-c-o3-lc-boundary-data.md](o3-lc-boundary-data.md)，下称 O3B），逐处标出，不重证。复用正式 THM：C-ARCH-JACOBI；经典清单条目 CLASSIC-JacobiDeficiency（经 O2、O3B）；CM22-T1.6、CM22-L1.1、CM22-L1.3、S-HERMITE-DEFICIENCY、CLASSIC-HermiteOscillator 只经 O1 进入。T1–T11、V1–V3、J1–J3 不涉及。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

记号约定：「O1 (k)」「O2 (k)」「O3B (k)」「O3B 定理 C」等指相应文件的式与命题；本文件自己的式号不加前缀。

## 0. 结论一览（准确量词）

**全文设定.** $\mathcal P=\varnothing$，$a=\alpha(\sigma)$，即 $a_m^2=(m+1)(m+\sigma)$（C-ARCH-JACOBI），$\lambda>0$，$\rho^2=8\pi\lambda^2$，$c=2\pi\lambda^2-\frac14$，$\kappa=16\pi\lambda^2$，$w_*=2\sqrt\kappa$。主要结论取 $\sigma=\frac12$；§3–§6 中除涉及 $T_{sa}$ 的陈述外，对一切 $\sigma>0$ 成立（§7）。$W=-J^2+\rho^2N+cI$ 作用在 $c_{00}\subset\ell^2(\mathbb N_0)$ 上，$E_N$ 为到 $\mathrm{span}\{e_0,\dots,e_N\}$ 的正交投影（次数截断），原截断为压缩 $E_NWE_N$，嵌入为 $R_N(z):=(E_NWE_N|_{\mathrm{Ran}E_N}-z)^{-1}E_N$（在 $\mathrm{Ran}(I-E_N)$ 上为 $0$），$z\in\mathbb C\setminus\mathbb R$。「强预解收敛到自伴算子 $T$」指：对一切 $z\in\mathbb C\setminus\mathbb R$ 与一切 $f\in\ell^2$，$R_N(z)f\to(T-z)^{-1}f$；因 $\|R_N(z)\|\le|\mathrm{Im}\,z|^{-1}$，只需对测试向量 $f\in\{e_k\}$（或 $c_{00}$）验证；把 $E_NWE_N$ 在 $\mathrm{Ran}(I-E_N)$ 上补零所得自伴算子的预解与 $R_N(z)$ 只差 $-z^{-1}(I-E_N)\to0$（强），两种嵌入给出同一概念（引理 3.1(iii)）。

1. **引理 3.1（分链与压缩恒等式）.** $E_N$ 与 $\Gamma=(-1)^N$ 交换；经 O2 的 $U=U_0\oplus U_1$，$E_NWE_N$ 等于两条链 Jacobi 矩阵 $\mathfrak J^{(r)}$ 分别截到 $j\le n_r(N):=\lfloor(N-r)/2\rfloor$ 的有限压缩之直和；且 $E_NWE_N=-(E_NJE_N)^2-a_N^2\,e_N\otimes e_N+\rho^2E_NNE_N+cE_N$（压缩的边界项是一个秩一项，只落在含 $N$ 的那条链的末端对角元上）。

2. **定理 A（末端条件与延拓参数；本地新证）.** 对链 $r$、$n\ge1$ 与任意实数 $\delta$，记 $\mathfrak J^{\delta}_{[n]}$ 为 $\mathfrak J^{(r)}$ 截到 $\{0,\dots,n\}$ 并把末端对角元加 $\delta$ 的有限矩阵，$\alpha_n\in\mathbb R/\pi\mathbb Z$ 为 $\ell_n:=(A_n-\delta,\ \delta s_n/A_n)$ 的方向角，$\theta_n:=\Theta_{n+1}+\alpha_n+\frac\pi2$（$\Theta$ 为 O3B 引理 3.4 的显式图卡相位）。则对每个紧集 $K\subset\mathbb C\setminus\mathbb R$，存在 $C_K,n_K$，使对一切 $z\in K$、$n\ge n_K$ 与一切 $\delta$（常数不依赖 $\delta$）：
$$\bigl\|(\mathfrak J^{\delta}_{[n]}-z)^{-1}\oplus0-(T^{(r)}_{\theta_n}-z)^{-1}\bigr\|_{\rm HS}\le C_Kn^{-1/4},\qquad \bigl|\langle f_j,[\cdots]f_k\rangle\bigr|\le C_Kn^{-1/2}|P_{\min(j,k)}(z)|\ \ (j,k\le n).$$
原截断（$\delta=0$）给 $\theta_n=\Theta_{n+1}+\frac\pi2$；去掉压缩边界项的「朴素截断」（$\delta=a_N^2$，$N=2n+r$）给 $\theta_n=\Theta_{n+1}+O(n^{-1/2})$，两者相差 $\frac\pi2$。

3. **定理 B（原截断：渐近等价与严格不收敛；本地新证）.** 设 $\sigma=\frac12$（实际对一切 $\sigma>0$）。令 $\varphi_N:=\sqrt{\kappa N/2}+\frac\pi2$，$T^{\rm can}_{(\vartheta_0,\vartheta_1)}$ 为两链规范参数（O3B 命题 D3(d)）为 $(\vartheta_0,\vartheta_1)$ 的与 $\Gamma$ 交换的自伴延拓。则：
   - (i) 两条链截断参数的规范值都等于 $\varphi_N+O(N^{-1/2})$（模 $\pi$）；对紧集 $K\subset\mathbb C\setminus\mathbb R$，$\|R_N(z)-(T^{\rm can}_{(\varphi_N,\varphi_N)}-z)^{-1}\|_{\rm HS}\le C_KN^{-1/4}$，固定矩阵元的误差为 $O(N^{-1/2})$；
   - (ii) 阶 $N^{-1/4}$ 不可改进，且与比较参数无关：$\liminf_NN^{1/4}\inf_{\varphi}\|(R_N(z)-(T^{\rm can}_{(\varphi,\varphi)}-z)^{-1})e_0\|>0$；
   - (iii) 子列 $R_{N_k}$ 强预解收敛（于是在 HS 范数下收敛）当且仅当 $\varphi_{N_k}$ 模 $\pi$ 收敛；全部子列极限恰为 $\{T^{\rm can}_{(\varphi,\varphi)}:\varphi\in\mathbb R/\pi\mathbb Z\}$；
   - (iv) 原序列不强预解收敛，也不弱预解收敛：对每个 $z\notin\mathbb R$，$\langle e_0,R_N(z)e_0\rangle$ 的极限点集合恰为链 $0$ 的整个 Weyl 圆（半径 $1/(2|\mathrm{Im}\,z|\,\|P^{(0)}(z)\|^2)$）；并且 $\limsup_{N,N'\to\infty}\|R_N(z)-R_{N'}(z)\|=1/|\mathrm{Im}\,z|$。

4. **推论 B′（$T_{sa}$ 是否为子列极限）.** $T_{sa}$ 是原截断的某个子列的强预解极限，当且仅当它的两链规范参数相等：$\theta^{sa,\rm can}_0\equiv\theta^{sa,\rm can}_1\pmod\pi$。在 O3B 猜想 6.2（`NUM`，两链都等于 $\frac\pi2$）之下这成立，相应子列恰为 $\sqrt{\kappa N_k/2}\to0\pmod\pi$ 的子列，例如 $N_k=\lceil2k^2\pi^2/\kappa\rceil$。这一部分以猜想 6.2 为条件，单列。

5. **另列对象（命题 C1–C4；不替代原序列）.** (C1) **κ-匹配截断**：链 $r$ 的末端条件取 $\mathfrak W_n(u,\kappa^{(r)})=0$（$\kappa^{(r)}_n\ne0$ 时即 $\delta=A_n\kappa^{(r)}_{n+1}/\kappa^{(r)}_n$），两链长度各自趋于无穷时 HS 收敛到 $T_{sa}$，余项 $O(n^{-1/4})$，无条件。(C2) **两链分别选长**：两链各取 Dirichlet 截断长度 $n_r(k)$ 使截断参数趋于 $\theta^{sa}_r$，则收敛到 $T_{sa}$，无条件。(C3) **朴素截断** $-(E_NJE_N)^2+\rho^2E_NNE_N+cE_N$：渐近于两链规范参数相差 $\frac\pi2$ 的延拓族，同样不收敛，且（在猜想 6.2 下）子列极限中没有 $T_{sa}$。(C4) **Cesàro 平均**：$\frac1M\sum_{N\le M}R_N(z)$ 在 HS 范数下收敛到 $\bar R(z):=\frac1\pi\int_0^\pi(T^{\rm can}_{(\varphi,\varphi)}-z)^{-1}d\varphi$；$\bar R(z)$ 不是任何自伴算子的预解；$\langle e_0,\bar R(z)e_0\rangle$ 是密度为 $(\pi w_*\rho_0(\mu)^2)^{-1}$ 的绝对连续测度的 Stieltjes 变换（$\rho_0(\mu)=|(\mathcal A,\mathcal B)(P^{(0)}(\mu))|$）。

6. **命题 D 与一般参数.** 若两链都是极限点（$T_0$ 本质自伴），则原截断强预解收敛到 $\overline{T_0}$（核论证，无条件）；对实际 $\mathcal P\ne\varnothing$，在 O3U 推论 8.1(b) 的弱形式输入 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$（$(\mathrm S_{\mathcal P,\sigma})$ 即足够）下且 $C_\pi^2>2\pi\lambda^2$ 时得到收敛（`THM-COND`）。极限圆情形：在 O3B 的类 (L) 中（实际链以 $(\mathrm S^0_{\mathcal P,\sigma})$ 为条件），每条链的原截断参数都扫动，原截断不收敛（定性，`THM-COND`）；两链参数的联合关系、与指定实现的比较（缺 (M1)–(M4)）及临界情形未解。

7. **与语料记录的关系.** S-FINITESECTION-FLOW（`NUM`）的「截断长度就是延拓相位」在此有严格形式：原截断长度 $N$ 决定规范边界参数 $\varphi_N=\sqrt{\kappa N/2}+\frac\pi2$（偶扇区、序列模型）；S-CONST-WSA（`OPEN`）所说「Hermite 截断不收敛到 $W_{sa}$」在偶扇区由定理 B(iv) 严格给出（经 O1 的 $V$，$E_N$ 对应偶 Hermite 函数 $h_0,\dots,h_{2N}$ 的截断）。这两条拟在 Z1 登记，本次记录不执行。

O4 由 `not_started` 记为 `partially_proved`：阿基米德部分（$\mathcal P=\varnothing$、$\sigma=\frac12$、一切 $\lambda>0$）对原截断给出严格的否定结论与精确描述；一般 $(\mathcal P,\sigma)$ 只有条件式或未解。

**文献定位.** 「本地新证」指本文件给出的完整证明，不主张文献优先权（对外写「据我们所知」）。极限圆 Jacobi 矩阵有限截断与 Nevanlinna 参数、Weyl 圆、谱平均都是经典主题；本文件为自含起见给出所用部分的证明，不依赖未经直读的文献，也不使用不在 91-SOURCES 清单中的经典结论。

## 1. 对象、范围与输入

### 1.1 对象

同 O1 §1.1：$\ell^2=\ell^2(\mathbb N_0)$，基 $e_m$，$W$ 的非零矩阵元为 $W_{m,m}=-(a_{m-1}^2+a_m^2)+\rho^2m+c$、$W_{m,m+2}=W_{m+2,m}=-a_ma_{m+1}$（O1 (5)，$a_{-1}:=0$）。$T_0$、$T_{\max}=T_0^*$、$\Gamma$、$\ell^2_r$ 同 O1、O2 引理 3.1。$U_r:\ell^2_r\to\ell^2(\mathbb N_0)$，$e_{2j+r}\mapsto(-1)^jf_j$，把 $W|_{\ell^2_r}$ 变为链 Jacobi 矩阵 $\mathfrak J=\mathfrak J^{(r)}$：$\mathfrak J_{j,j+1}=A_j:=a_{m_j}a_{m_j+1}>0$，$\mathfrak J_{j,j}=B_j$，$m_j=2j+r$（O2 (4)）；链方程 $A_{j-1}u_{j-1}+B_ju_j+A_ju_{j+1}=zu_j$（$j\ge1$，O2 (5)）。$P(z)$、$Q(z)$ 为 O2 引理 7.1 证明中的两个解（$P_0=1$ 且 $P$ 满足第 $0$ 行；$Q_0=0$，$Q_1=1/A_0$），$\mathfrak W_n(P,Q)=1$ 对一切 $n$ 与 $z$（O3B 定理 C(b) 第 3 步）。$\mathfrak W_n(u,v):=A_n(u_nv_{n+1}-u_{n+1}v_n)$，$y_j(u):=A_j(u_{j+1}-u_j)$，$s_j:=2\sqrt\kappa\,j^{3/2}$，$W_j(u):=(u_j,\ y_{j-1}(u)/s_{j-1})^{\mathsf T}$（O3B §3.1）。

链 $r$ 的边界值：取 O3B 引理 3.4 的显式图卡（$\mathcal K_j=I$，$\Lambda_j=\widetilde M_j(0)$，$V_j\to V_\infty=\bigl(\begin{smallmatrix}1&1\\ i&-i\end{smallmatrix}\bigr)$，门槛 $j_*$），其相位 $\Theta_j=\Theta^{(r)}_j$ 满足 $\Theta_n=\sqrt{\kappa n}+\Theta_\infty+O(n^{-1/2})$（O3B (7)）；$\beta(u):=(\mathcal A(u),\mathcal B(u))^{\mathsf T}$ 为 O3B (8) 的边界值。$T^{(r)}_\theta$（$\theta\in\mathbb R/\pi\mathbb Z$）为 O3B 定理 D2(iii) 的自伴延拓，$\mathrm{Dom}\,T^{(r)}_\theta=\{u:\beta(u)\in\mathbb C\,e(\theta)\}$；规范参数 $\vartheta=\theta-\Theta_\infty$（O3B 命题 D3(c)(d)：换相位 $\Theta\to\Theta^{\rm can}=\sqrt{\kappa n}$，$\Theta^{\rm can}-\Theta\to-\Theta_\infty$），记 $T^{(r),\rm can}_\vartheta:=T^{(r)}_{\vartheta+\Theta^{(r)}_\infty}$，$T^{\rm can}_{(\vartheta_0,\vartheta_1)}:=U^*(T^{(0),\rm can}_{\vartheta_0}\oplus T^{(1),\rm can}_{\vartheta_1})U$。

平面记号：$e(t):=(\cos t,\sin t)^{\mathsf T}$；$R(t)$ 为转角 $t$ 的旋转；对 $a,b\in\mathbb C^2$，$a\cdot b:=a_1b_1+a_2b_2$（双线性），$a\times b:=a_1b_2-a_2b_1$。$p=p(z):=\beta(P(z))$，$q=q(z):=\beta(Q(z))$。

截断：$E_N$、$n_r(N):=\lfloor(N-r)/2\rfloor$、$R_N(z)$ 如 §0；对链 $r$、$n\ge1$、$\delta\in\mathbb R$，$\mathfrak J^\delta_{[n]}:=(\mathfrak J_{jk})_{j,k\le n}+\delta f_n\otimes f_n$，$\mathfrak J_{[n]}:=\mathfrak J^0_{[n]}$，$R^\delta_n(z):=(\mathfrak J^\delta_{[n]}-z)^{-1}\oplus0$（在 $\overline{\mathrm{span}}\{f_j:j>n\}$ 上为 $0$）。目标：$T_{sa}=V^*W_{sa}^+V$（O1 定理 C），$=U^*(T^{(0)}_{\theta^{sa}_0}\oplus T^{(1)}_{\theta^{sa}_1})U$，$\theta^{sa}_r$ 为 $\beta(\kappa^{(r)})$ 的方向角，$\kappa^{(r)}_j=\kappa_{2j+r}$（O3B 定理 E）。

### 1.2 已覆盖与准确承载

- O1（本地 reviewed）：定理 A（$V e_m=i^mh_{2m}$，$V^*W_\lambda V=W$ 于 $c_{00}$）、定理 B、定理 C（$T_{sa}$ 与 (8)(9)）、推论 D、命题 F（(11) 的递推；只供 §9 的 $\kappa_m$ 计算，不承重）。$VE_NV^*$ 是到 $\mathrm{span}\{h_0,h_2,\dots,h_{2N}\}$ 的投影，故本文件的 $E_NWE_N$ 即偶扇区的 Hermite 截断。
- O2（本地 reviewed）：引理 3.1（分链、$T_0^*=T_{\max}$）；(4)(5)；引理 7.1（$P,Q$；极限圆时一切解属于 $\ell^2$）。
- O3U（本地 reviewed）：定理 B′（亏指数二择一：$C_\pi^2<2\pi\lambda^2$ 且 $c_*\eta<\frac14$（特别地 $\eta=0$）时两链极限圆；$C_\pi^2>2\pi\lambda^2$ 时两链极限点，对 $\eta$ 不作小性要求）、推论 7.1、推论 8.1（实际链以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件，极限点一侧只需其弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$）。只用于 §8。
- O3B（本地 reviewed）：定理 C 及其证明（Levinson 引理 3.2 的定量形式、(5)）、引理 3.4、命题 D1、定理 D2、命题 D3、引理 D4、定理 E、命题 F；猜想 6.2 为 `NUM`，只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式。
- C-ARCH-JACOBI（THM）：$a_m^2=(m+1)(m+\sigma)$。CLASSIC-JacobiDeficiency 只经 O2、O3B。
- 语料中的有限截断记录（均不承重）：S-FINITESECTION-FLOW（`NUM`，「截断长度就是延拓相位」，偶扇区 $2M$ 态 Hermite 截断的计数读数随 $M$ 扫动、不衰减）；S-CONST-WSA（`OPEN`，其结论句「Hermite 截断不收敛到 $W_{sa}$」以前者为据）；S-CONST-NOT-QUANTIZED（`THM-COND`）与 S-LCO-SPECTRAL-FLOW（THM，ODE 一侧 $(\lambda,\infty)$ 偶扇区旋转边界条件的谱流，本文件只作对照；其结论 (3) 的 $\Theta'=\lVert\varphi\rVert^2/\rho^2$ 是命题 C4(c) 证明中 $\theta'=\|P\|^2/(w_*\rho_0^2)$ 的 ODE 侧对应）；S-TRUNC-EXACT（THM，Hermite 截断的 Weyl 面积律，属计数而非预解）；A-TAIL-FLOOR（THM，截断二次型含随截断长度无界的边界项；它与引理 3.1(ii) 的 $-a_N^2e_N\otimes e_N$ 都是压缩在截断边缘产生的项；其引理 3.2 的 $N^{-1/4}$ 地板与定理 B(ii) 的阶出自同一尾部量级 $\|\chi_{>n}\|\asymp n^{-1/4}$）；A-CHAIN-BOUNDARY-PHASE（`NUM`）所用的 $4\lambda\sqrt{\pi M}$ 规范（$N=2M-1$ 时 $\sqrt{\kappa N/2}=4\lambda\sqrt{\pi M}+O(M^{-1/2})$）：相位 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+O(M^{-1/2})$ 写在 A-PR-ARCHIMEDEAN-WKB 推论 4.1（`THM-COND`，以 UNVER-DISCRETE-WKB-ERROR 为条件）与 A-CHAIN-BOUNDARY-PHASE 的 hyp 中；A-PR-ARCHIMEDEAN（THM）本身只给 WKB 角 $\theta_m=2\sqrt P\,m^{-1/2}+\cdots$（$P=\pi\lambda^2$），$4\lambda\sqrt{\pi M}$ 是其部分和的主项（A-PR-ARCHIMEDEAN-WKB 的原文摘录见 `route-c/evidence/route-c-o4-arch-input-excerpts-supplement.json`）。
- route-c/legacy/attempts/variation/weight-variation.md §5：「若 $E$ 是次数截断、$Q=1-E$，压缩第一恒等式给出 $EJ'E=[EBE,EJE]+EBQJE-EJQBE$。后一对边界项不能删除，$W$ 同理。」本文件按此把原截断理解为压缩 $E_NWE_N$，并在引理 3.1(ii) 中写出其边界项。
- UNVER-C-PROLATE-REALIZATION（`OPEN`）子问题 (iii)：目标，不是输入。

### 1.3 本文件证明什么、不证明什么

证明：引理 3.1–3.4；定理 A；定理 B；推论 B′ 的等价式（其「成立」部分以猜想 6.2 为条件）；命题 C1–C4（C3 关于 $T_{sa}$ 的末句以猜想 6.2 为条件）；命题 D 及其推论（实际链部分为 `THM-COND`）；§7 的推广。不证明：猜想 6.2（两链规范参数的值与相等性）；$\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的任何刻画；一般 $\mathcal P\ne\varnothing$ 的输入 $(\mathrm S_{\mathcal P,\sigma})$、$(\mathrm S^0_{\mathcal P,\sigma})$ 与指定实现 (M1)–(M4)；类 (L) 中两链截断参数的联合关系；临界情形；全 $L^2(\mathbb R)$（含奇扇区）上的截断。数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它。

| 记录或成果 | 状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| O3B 定理 C 及其证明（引理 3.2、(5)）、引理 3.4、命题 D1、定理 D2、命题 D3、引理 D4、定理 E、命题 F | 本地 reviewed | proofs/route-c-o3-lc-boundary-data.md | 边界值、$w_*$、延拓参数化、Green 核、规范相位、$T_{sa}$ 的参数 | 是 |
| O3B 猜想 6.2 | `NUM` | 同上 §6 | 两链规范参数均为 $\frac\pi2$（$\sigma=\frac12$） | 否（只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式） |
| O2 引理 3.1、(4)(5)、引理 7.1 及其证明 | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 分链、$T_0^*=T_{\max}$、$P,Q$ | 是 |
| O1 定理 A、C、推论 D；命题 F | 本地 reviewed | proofs/route-c-o1-archimedean-sequence-dictionary.md | $V$、$T_{sa}$、$b$；命题 F 的 $\kappa_m$ 递推 | 定理 A、C、推论 D 是（推论 B′、命题 C1–C2、命题 C3 关于 $T_{sa}$ 的等价式）；命题 F 否（只供 §9 [T][K]） |
| O3U 定理 B′、推论 7.1、推论 8.1 | 本地 reviewed | proofs/route-c-o3-unified-chain-averaging.md | 极限点／极限圆二择一（只在 §8） | 是（只在推论 D1、D2） |
| C-ARCH-JACOBI | THM | route-c/legacy/attempts/variation/weight-variation.md §6 | $a_m^2=(m+1)(m+\sigma)$ | 是 |
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md（Akhiezer 第 1、4 章；Schmüdgen 第 6 章） | 亏指数判据 | 是（经 O2、O3B） |
| CM22-T1.6、CM22-L1.1、CM22-L1.3、S-HERMITE-DEFICIENCY、CLASSIC-HermiteOscillator | THM／经典清单 | cm22.txt；shared/legacy/attempts/extension-flow.md Sec 3；91-SOURCES.md | 只经 O1 | 否（直接） |
| 背景：紧自伴算子（紧预解）的谱定理、闭算子与 Riemann 积分交换、Cauchy–Schwarz、Riemann 和；向量值全纯函数的基本性质（$\ell^2$ 值多项式在紧集上一致收敛的极限为整函数，连续线性泛函与全纯映射的复合仍全纯且与求导交换）、闭算子的图像为闭子空间 | 背景 | — | 命题 C4(c)、引理 6.1 | 是 |
| S-FINITESECTION-FLOW | `NUM` | shared/legacy/attempts/extension-flow.md Sec 5 | 截断读数随 $M$ 扫动 | 否（§0 第 7 条、§10） |
| S-CONST-WSA、S-CONST-NOT-QUANTIZED | `OPEN`、`THM-COND` | 同上 Sec 6、Sec 4 | Hermite 截断不收敛的断言 | 否 |
| S-LCO-SPECTRAL-FLOW、S-TRUNC-EXACT | THM | shared/legacy/attempts/lco-spectral-flow.md；extension-flow.md Sec 2 | ODE 侧谱流；截断面积律 | 否（对照） |
| A-TAIL-FLOOR | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 3.1、3.2 | 截断二次型的边界项 | 否（audit_four 与引理 3.1(ii) 的对照） |
| A-CHAIN-BOUNDARY-PHASE、A-PR-ARCHIMEDEAN、A-PR-ARCHIMEDEAN-WKB | `NUM`、THM、`THM-COND` | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Obs 5、6；Prop 1–3、Thm 4；Cor 4.1、4.2 | $4\lambda\sqrt{\pi M}$ 规范（显式相位见 A-PR-ARCHIMEDEAN-WKB 推论 4.1；A-PR-ARCHIMEDEAN 只给 WKB 角） | 否（§1.2、注 5.1 的对照） |
| weight-variation.md §5 的压缩恒等式 | 册内附注 | route-c/legacy/attempts/variation/weight-variation.md §5 | 「边界项不能删除」 | 否（引理 3.1(ii) 独立证明） |
| UNVER-C-PROLATE-REALIZATION | `OPEN` | route-c/legacy/attempts/variation/weight-variation.md §7；04-ROUTE-C.md 第 384 行 | 子问题 (iii) | 目标，不是输入 |

## 2. 路线比较

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 结论／断点 |
|---|---|---|---|---|---|
| audit_one：Green 核加边界数据（**选择**） | 有限截断的预解核 $P_{\min}\chi_{\max}$，右端解由末端条件确定；用带速率的 Levinson 渐近把末端条件换成延拓参数 | O3B 定理 C、引理 3.4、命题 D1、定理 D2 | 两链极限圆；$T_{\max}=T_0^*$ | 需显式图卡才有速率（阿基米德链）；一般类 (L) 只有 $o(1)$ | 定理 A、B，命题 C1–C3 |
| audit_two：Weyl 函数／Nevanlinna 参数 | $\langle f_0,R^\delta_nf_0\rangle$ 与 Weyl 圆上的 Möbius 参数 $m_\theta$ | $p,q$ 与 $p\times q=1/w_*$ | 同上 | 只看到 $f_0$ 方向，余项需 audit_one | 与 audit_one 等价；用于不收敛（定理 B(iv)）与平均（命题 C4） |
| audit_three：两个不同子列极限（O-F） | 构造两个子列收敛到不同 $T_\theta$ | audit_one 的渐近等价与参数的稠密性 | 同上 | 无 | 由定理 B(iii) 直接得出 |
| audit_four：截断二次型／压缩恒等式 | $E_NWE_N=-(E_NJE_N)^2-a_N^2e_N\otimes e_N+\cdots$；截断型的边界项 | weight-variation.md §5；A-TAIL-FLOOR | 型核 | 边界项无界、不定号，型不收敛（A-TAIL-FLOOR）；型方法不给预解极限 | 只给引理 3.1(ii) 与朴素截断的识别；不选 |
| audit_five：经典不定矩问题的有限截断理论 | Gauss 求积测度与 N-极值解 | 不在 91-SOURCES 清单 | — | 需入单 | 不用；本文件自证所需部分 |
| audit_six：ODE 侧 Hermite 截断 | 在 $L^2(\mathbb R)$ 偶扇区直接比较 Hermite 截断与 CM22-(17)(18) | CM22-T1.6；S-FINITESECTION-FLOW（`NUM`） | 偶扇区 | 截断在 Hermite 基下非局部，无现成误差控制 | 经 O1 的 $V$ 与本文件等价；不单独展开 |
| audit_seven：Friedrichs／单调型收敛 | 半有界算子的截断收敛到 Friedrichs 延拓 | — | — | $T_0$ 上下都无界（O3B 命题 D3(e)） | 不适用，不使用 |
| audit_eight：核上的强图收敛 | $E_NWE_Nf=Wf$ 对 $\mathrm{supp}\,f\subset[0,N-2]$；本质自伴时得强预解收敛 | 本质自伴性 | $c_{00}$ 为核 | 只在极限点情形适用 | 命题 D |

对阿基米德（极限圆）链，适用的机制是 audit_one（Green 核与渐近，audit_three 为其推论）与 audit_two（Weyl 函数，余项取自 audit_one）；audit_eight（核上的强图收敛）只在极限点区域适用（命题 D）。适用路线少于三种的原因：audit_four 的截断型边界项无界、不定号，型方法不给预解极限；audit_five 不在 91-SOURCES 清单，所需部分即 audit_one 的自证；audit_six 经 O1 的 $V$ 与 audit_one 等价，且没有额外的误差控制；audit_seven 因 $T_0$ 上下都无界而不适用。

**Q 检验。** 对照组（Q-CONTROL）：§9 [G] 以有限矩阵直接求逆为对照；[A] 的三种末端条件给出三个不同的预言（$\alpha_n=0$、$\approx\frac\pi2$、一般角），[L] 以极限点链为阳性对照（截断收敛）。独立性（Q-INDEP）：定理 A、B 只用 O3B 的边界值与 O2 的 $P,Q$；$T_{sa}$ 的参数只经 O3B 定理 E 进入推论 B′、命题 C1–C2 与命题 C3（关于 $T_{sa}$ 的等价式）；猜想 6.2 只进入条件式。循环性（Q-CIRCULAR）：截断参数 $\theta_n$ 由末端条件与图卡相位定义，不由数值拟合定义；§9 的拟合只作核对。等变性（Q-EQUIVARIANT）：$E_N$ 与 $\Gamma$ 交换（引理 3.1）；换到规范相位，或任一满足 $\Theta'_n-\Theta_n-c'=O(n^{-1/2})$（$c':=\lim(\Theta'_n-\Theta_n)$） 的渐近相位时，$\theta_n$ 与 $T_\theta$ 的参数同步平移（O3B 命题 D3(c)），带速率的陈述不变；对一般渐近相位（O3B 定义 5.3），陈述以 $o(1)$ 形式成立。

## 3. 分链、截断预解核与带速率的渐近

**引理 3.1（分链与压缩恒等式）.** 设 $(a_m)$ 为正数列（$b_m=0$），$N\ge1$。

(i) $E_N\Gamma=\Gamma E_N$；$UE_NWE_NU^*|_{U\mathrm{Ran}E_N}=\mathfrak J^{(0)}_{[n_0(N)]}\oplus\mathfrak J^{(1)}_{[n_1(N)]}$，于是 $R_N(z)=U^*\bigl(R^{(0),0}_{n_0(N)}(z)\oplus R^{(1),0}_{n_1(N)}(z)\bigr)U$（$n_1(0)=-1$ 时链 $1$ 的块为空）。

(ii) $E_NJ^2E_N=(E_NJE_N)^2+a_N^2\,e_N\otimes e_N$，故 $E_NWE_N=-(E_NJE_N)^2-a_N^2\,e_N\otimes e_N+\rho^2E_NNE_N+cE_N$。记 $r_N:=N\bmod2$、$n:=n_{r_N}(N)$（$N=2n+r_N$），则 $\widetilde W_N:=-(E_NJE_N)^2+\rho^2E_NNE_N+cE_N=E_NWE_N+a_N^2\,e_N\otimes e_N$ 在 $U$ 下等于 $\mathfrak J^{(r_N),a_N^2}_{[n]}\oplus\mathfrak J^{(1-r_N)}_{[n_{1-r_N}(N)]}$。

(iii) 记 $W_N^\sharp:=E_NWE_N\oplus0$（在 $\mathrm{Ran}E_N\oplus\mathrm{Ran}(I-E_N)$ 上）。则 $(W_N^\sharp-z)^{-1}=R_N(z)-z^{-1}(I-E_N)$；对自伴算子 $T$，$R_N(z)\to(T-z)^{-1}$（强）当且仅当 $(W^\sharp_N-z)^{-1}\to(T-z)^{-1}$（强），当且仅当对一切 $k$，$R_N(z)e_k\to(T-z)^{-1}e_k$。

*证明。* (i) $E_N$ 与 $\Gamma$ 都在基 $\{e_m\}$ 下对角。$E_NWE_N|_{\mathrm{Ran}E_N}$ 的矩阵为 $(W_{mk})_{m,k\le N}$，只连接同奇偶的指标，故按奇偶分块；链 $r$ 的块是 $(W_{2j+r,2j'+r})_{j,j'\le n_r(N)}$，与 $U_r$ 的对角符号阵共轭后即 $(\mathfrak J^{(r)}_{jj'})_{j,j'\le n_r(N)}$（O2 引理 3.1(iii) 的计算逐元成立）。(ii) $E_NJ^2E_N=E_NJ(E_N+(I-E_N))JE_N$；$(I-E_N)Je_m=0$（$m<N$），$(I-E_N)Je_N=a_Ne_{N+1}$，$E_NJe_{N+1}=a_Ne_N$（$J$ 的对角元为零），故 $E_NJ(I-E_N)JE_N=a_N^2e_N\otimes e_N$。$U_{r_N}e_N=\pm f_n$，$e_N\otimes e_N$ 变为 $f_n\otimes f_n$。(iii) 第一式按定义。$\|(I-E_N)f\|\to0$，$\|R_N(z)\|\le|\mathrm{Im}\,z|^{-1}$，$\|(T-z)^{-1}\|\le|\mathrm{Im}\,z|^{-1}$：一致有界的算子列在稠密集上强收敛即处处强收敛。$\square$

**引理 3.2（截断预解核）.** 设 $\mathfrak J$ 为 Jacobi 矩阵（$A_j>0$，$B_j\in\mathbb R$），$n\ge1$，$\delta\in\mathbb R$，$z\in\mathbb C\setminus\mathbb R$。令 $\psi$ 为满足第 $j\ge1$ 行、且 $(\psi_n,\psi_{n+1})=(A_n,\delta)$ 的解。则 $\mathfrak W_n(P,\psi)=A_n(\delta P_n-A_nP_{n+1})\ne0$；记 $\chi:=\psi/\mathfrak W_n(P,\psi)$，则 $R^\delta_n(z)$ 的核为 $K(j,k)=P_{\min(j,k)}\chi_{\max(j,k)}$（$j,k\le n$），其余为 $0$；$\chi=Q+gP$，
$$g=\langle f_0,R^\delta_n(z)f_0\rangle=-\frac{A_nQ_{n+1}-\delta Q_n}{A_nP_{n+1}-\delta P_n},\qquad \delta=0\text{ 时 }g=-\frac{Q_{n+1}}{P_{n+1}} .\tag{1}$$
并且 $A_n\psi_{n+1}=\delta\psi_n$ 等价于 $\ell\cdot W_{n+1}(\psi)=0$，$\ell:=(A_n-\delta,\ \delta s_n/A_n)\ne0$。

*证明。* $P$ 与 $\psi$ 都满足第 $1,\dots,n$ 行，故 $\mathfrak W_j(P,\psi)$ 在 $0\le j\le n$ 上为常数；$\mathfrak W_n(P,\psi)=A_n(P_n\delta-P_{n+1}A_n)$。若它为零，则 $A_nP_{n+1}=\delta P_n$，$P|_{[0,n]}$ 满足 $\mathfrak J^\delta_{[n]}$ 的全部行（第 $n$ 行：$A_{n-1}P_{n-1}+(B_n+\delta)P_n=A_{n-1}P_{n-1}+B_nP_n+A_nP_{n+1}=zP_n$），$z$ 是实对称矩阵的本征值，矛盾。验证 $(\mathfrak J^\delta_{[n]}-z)K=I$：对 $f$ 支撑于 $[0,n]$，$g_j:=\sum_kK(j,k)f_k=(\chi_j\mathfrak a_j+P_j\mathfrak b_j)$，$\mathfrak a_j:=\sum_{k\le j}P_kf_k$，$\mathfrak b_j:=\sum_{j<k\le n}\chi_kf_k$。第 $0$ 行与第 $1\le j\le n-1$ 行的计算与 O3B 定理 D2(iv) 的证明逐字相同（只用到 $P$ 满足第 $0$ 行、$P,\chi$ 满足这些行、$\mathfrak W_{j-1}(P,\chi)=1$）。第 $n$ 行：$\mathfrak b_n=0$，$\mathfrak a_{n-1}=\mathfrak a_n-P_nf_n$，$\mathfrak b_{n-1}=\chi_nf_n$，故 $A_{n-1}g_{n-1}+(B_n+\delta-z)g_n=\mathfrak a_n[A_{n-1}\chi_{n-1}+(B_n+\delta-z)\chi_n]+f_nA_{n-1}(P_{n-1}\chi_n-\chi_{n-1}P_n)=\mathfrak a_n\cdot0+f_n\mathfrak W_{n-1}(P,\chi)=f_n$，其中第一个方括号为零即 $\chi$ 的第 $n$ 行加上 $A_n\chi_{n+1}=\delta\chi_n$。有限矩阵的右逆即逆。$\chi-Q$ 与 $P$ 的 Wronski 量为零，故 $\chi=Q+gP$，$g=\chi_0=K(0,0)$；写 $\psi=c_PP+c_QQ$（$c_Q=\mathfrak W_n(P,\psi)\ne0$），$g=c_P/c_Q$，代入 $A_n\psi_{n+1}=\delta\psi_n$ 得 (1)。最后，$\psi_n=\psi_{n+1}-y_n(\psi)/A_n$，故 $A_n\psi_{n+1}-\delta\psi_n=(A_n-\delta)\psi_{n+1}+(\delta s_n/A_n)(y_n/s_n)=\ell\cdot W_{n+1}(\psi)$（§9 [S3]）；$A_n-\delta$ 与 $\delta$ 不同时为零。$\square$

**引理 3.3（显式图卡下带速率的渐近）.** 设 $a=\alpha(\sigma)$（$\sigma>0$），$\lambda>0$，链 $r$，取 O3B 引理 3.4 的显式图卡（门槛 $j_*$，相位 $\Theta$）。对每个紧集 $K\subset\mathbb C$，存在 $C_K$，使对一切 $z\in K$、$z$ 处链方程的每个解 $u$ 与一切 $j\ge j_*$：
$$\bigl|W_j(u)-j^{-3/4}R(-\Theta_j)\beta(u)\bigr|\le C_K\,j^{-5/4}|\beta(u)|,\qquad |u_j|\le C_Kj^{-3/4}|\beta(u)|,\qquad \|u\|_{\ell^2}\le C_K|\beta(u)| .\tag{2}$$

*证明。* 沿用 O3B 定理 C(b) 证明的记号，$\mathcal K_j=I$。Levinson 引理（O3B 引理 3.2）中 $P_j=V_{j+1}^{-1}(z\mathfrak n_j)V_j+V_{j+1}^{-1}(V_j-V_{j+1})\mathrm{diag}(\lambda^\pm_j)$（O3B (1)，$\widetilde M_j(z)-\Lambda_j=z\mathfrak n_j$）；由 O3B (1) 的 $\|\mathfrak n_j\|=O(j^{-3/2})$ 与引理 3.4 的 $\|V_{j+1}-V_j\|=O(j^{-3/2})$、$\sup_j\|V_j^{-1}\|<\infty$（$V_j\to V_\infty$ 可逆）、$\lambda^\pm_j\to1$，$\|\mathfrak r_j\|\le4\|P_j\|/|\lambda^+_j|\le C(1+|z|)j^{-3/2}$。取 $j_1(K)$ 使 $\sum_{j\ge j_1}\|\mathfrak r_j\|\le\frac12$（对 $z\in K$ 一致）。O3B 引理 3.2 的证明给 $|y_\infty|\ge0.17|y_{j_1}|$；对 $j\ge j_1$，$y_j=\bigl(\prod_{k\ge j}(I+\mathfrak r_k)\bigr)^{-1}y_\infty$ 且 $\|(I+\mathfrak r_k)^{-1}\|\le(1-\|\mathfrak r_k\|)^{-1}$，故 $|y_j|\le e|y_\infty|$；$j_*\le j<j_1$ 时 $y_j$ 由有限个对 $z$ 连续的可逆矩阵与 $y_{j_1}$ 联系，故 $\sup_{j\ge j_*}|y_j|\le C_K|y_\infty|$。于是 $|y_j-y_\infty|\le\sum_{k\ge j}\|\mathfrak r_k\||y_k|\le C_Kj^{-1/2}|y_\infty|$。由 $W_j=V_j\Phi_jy_j$、$\|V_j-V_\infty\|\le\sum_{k\ge j}\|V_{k+1}-V_k\|=O(j^{-1/2})$、$\|\Phi_j\|=\mathfrak p_j$：$|W_j-V_\infty\Phi_jy_\infty|\le C_K\mathfrak p_jj^{-1/2}|y_\infty|$。直接计算（§9 [S2]）：$y^\pm_\infty=(\mathcal A\mp i\mathcal B)/(2\mathfrak p_\infty)$ 给 $V_\infty\Phi_jy_\infty=(\mathfrak p_j/\mathfrak p_\infty)R(-\Theta_j)\beta$；$\mathfrak p_j/\mathfrak p_\infty=(j-1)^{-3/4}=j^{-3/4}(1+O(j^{-1}))$（O3B (7)）；$|y_\infty|\asymp|\beta|$（固定的可逆线性变换）。合起来得 (2) 的第一式；其第一分量给第二式（$j\ge j_*$），$j<j_*$ 的有限个分量由 $W_{j_*}(u)$ 经对 $z$ 连续的有限步反推控制；第三式由第二式与 $\sum_jj^{-3/2}<\infty$。$\square$

**引理 3.4（Weyl 圆与归一化解）.** 设同引理 3.3，$z\in\mathbb C\setminus\mathbb R$。

(a) $p\times q=1/w_*$。

(b) 对一切实 $\theta$，$p\times e(\theta)\ne0$；$c(z):=\min_\theta|p\times e(\theta)|>0$，且在 $\mathbb C\setminus\mathbb R$ 的紧集上有正下界。

(c) 对 $b\in\mathbb C^2$ 满足 $p\times b\ne0$，令 $m[b]:=-(q\times b)/(p\times b)$、$\chi[b]:=Q+m[b]P$。则 $\chi[b]$ 是 $z$ 处唯一满足 $\beta(\chi)\in\mathbb Cb$ 与 $\mathfrak W(P,\chi)=1$ 的解。记 $m_\theta:=m[e(\theta)]$、$\chi_\theta:=\chi[e(\theta)]$；$(T^{(r)}_\theta-z)^{-1}$ 的核为 $P_{\min}(\chi_\theta)_{\max}$，$\langle f_0,(T^{(r)}_\theta-z)^{-1}f_0\rangle=m_\theta$。

(d) 存在 $L_K,\varepsilon_K>0$（$K\subset\mathbb C\setminus\mathbb R$ 紧），使 $|b-e(\theta)|\le\varepsilon_K$ 时 $|m[b]-m_\theta|+\|\chi[b]-\chi_\theta\|_{\ell^2}\le L_K|b-e(\theta)|$；$|m_\theta-m_{\theta'}|+\|(T_\theta-z)^{-1}-(T_{\theta'}-z)^{-1}\|_{\rm HS}\le L_K|\theta-\theta'|$；且 $\sup_\theta\sum_{l>n}|\chi_{\theta,l}|^2\le L_Kn^{-1/2}$。

(e) $\theta\mapsto m_\theta$ 是 $\mathbb R/\pi\mathbb Z$ 到圆 $\mathcal C(z):=\{m\in\mathbb C:\mathrm{Im}\,z\,\|Q+mP\|^2=\mathrm{Im}\,m\}$ 上的双射；$\mathcal C(z)$ 的半径为 $r(z)=1/(2|\mathrm{Im}\,z|\,\|P(z)\|^2)$。

(f) $(T_\theta-z)^{-1}-(T_{\theta'}-z)^{-1}=(m_\theta-m_{\theta'})\,P\otimes P$（核 $P_jP_k$），其算子范数为 $|m_\theta-m_{\theta'}|\,\|P\|^2$；$\sup_{\theta,\theta'}\|(T_\theta-z)^{-1}-(T_{\theta'}-z)^{-1}\|=2r(z)\|P\|^2=1/|\mathrm{Im}\,z|$。

*证明。* (a) $P,Q$ 是 $z$ 处的解，$\mathfrak W_n(P,Q)=1$；由 O3B (4)（$z_1=z_2=z$）。(b) 若 $p\times e(\theta)=0$，则 $\beta(P)\in\mathbb Ce(\theta)$，$P\in\mathrm{Dom}\,T^{(r)}_\theta$ 且 $\mathfrak JP=zP$（含第 $0$ 行），自伴算子有非实本征值，矛盾（同 O3B 定理 D2(iv)）。局部有界与连续：对紧集 $K\subset\mathbb C$，O3B 引理 3.2 的证明给 $|y_j|\le e^s|y_{j_*}|$，$s=\sum_j\|\mathfrak r_j\|\le C(1+\sup_K|z|)$（引理 3.3 证明中的界），而 Levinson 变量 $y_{j_*}(u)=V_{j_*}^{-1}W_{j_*}(u)$（引理 3.3 证明的记号，不是 §1.1 的 $y_j(u)$） 对 $u=P(z),Q(z)$ 是 $z$ 的多项式，故 $\sup_K(|p(z)|+|q(z)|)<\infty$；同一估计给出 $|y_\infty-y_j|\le\sum_{k\ge j}\|\mathfrak r_k\|e^s|y_{j_*}|\to0$ 对 $z\in K$ 一致，各 $y_j$ 对 $z$ 连续，故 $p$、$q$ 对 $z$ 连续。再由 (2) 的第二式，$|P_j(z)|+|Q_j(z)|\le C_Kj^{-3/4}$ 对 $z\in K$ 一致，而各分量是 $z$ 的多项式，故 $z\mapsto P(z),Q(z)$ 是 $\ell^2$ 值整函数（部分和在紧集上一致收敛）。$c(z)$ 对 $z$ 连续，$\theta$ 跑过紧集，得下界。(c) $\beta(Q+mP)=q+mp$ 与 $b$ 平行当且仅当 $(q+mp)\times b=0$；$\mathfrak W(P,Q+mP)=1$。一个满足 $\mathfrak W(P,\chi)=1$ 的解必为 $Q+mP$。O3B 定理 D2(iv) 的 Green 核以 $\psi$ 为满足 $\beta(\psi)=e(\theta)$ 的解、$\mathrm W=\mathfrak W(P,\psi)$；$\psi/\mathrm W=\chi_\theta$。$f_0$ 处：$P_0=1$，$\chi_{\theta,0}=Q_0+m_\theta=m_\theta$。(d) 由 (b) 的证明，$|p|$、$|q|$、$1/c(z)$ 在 $K$ 上有界，下面的常数因此对 $z\in K$ 一致。$m[b]$ 在 $\{b:|p\times b|\ge c(z)/2\}$ 上为有理光滑函数；$|b-e(\theta)|\le c(z)/(2|p|)$ 时 $|p\times b|\ge c(z)/2$；$\chi[b]-\chi_\theta=(m[b]-m_\theta)P$，$\|P\|_{\ell^2}\le C_K|p|$（(2) 第三式）。$m_\theta$ 对 $\theta$ 光滑，$\theta$ 跑过紧集；HS 范数：核之差为 $(m_\theta-m_{\theta'})P_jP_k$，HS 范数 $|m_\theta-m_{\theta'}|\|P\|^2$。尾部：$|\chi_{\theta,l}|\le|Q_l|+|m_\theta||P_l|\le C_Kl^{-3/4}$（(2) 与 $|m_\theta|\le|q|/c(z)$）。(e) 单射：$e(\theta)\mapsto m[e(\theta)]$ 是射影直线上由 $\bigl(\begin{smallmatrix}q_2&-q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$（行列式 $p\times q\ne0$，作用于 $(\cos\theta,\sin\theta)$ 的 Möbius 变换）诱导的映射，故单射且连续，像为一圆（分母不为零，像有界）。像在 $\mathcal C(z)$ 中：令 $\chi=Q+mP$；$(\mathfrak J\chi)_0-z\chi_0=A_0Q_1=1$，$(\mathfrak J\chi)_j=z\chi_j$（$j\ge1$）。由 O3B (10)，$\sum_{j\le n}[(\mathfrak J\chi)_j\bar\chi_j-\chi_j(\mathfrak J\bar\chi)_j]=2i\,\mathrm{Im}\,z\sum_{j\le n}|\chi_j|^2+(\bar\chi_0-\chi_0)=-\mathfrak W_n(\chi,\bar\chi)$；令 $n\to\infty$：$2i\,\mathrm{Im}\,z\|\chi\|^2-2i\,\mathrm{Im}\,m=-[\chi,\bar\chi]=-w_*(\beta_1\bar\beta_2-\beta_2\bar\beta_1)$，$\beta=\beta(\chi)$（O3B 命题 D1(iii)(v)）。$[\chi,\bar\chi]=2iw_*\mathrm{Im}(\beta_1\bar\beta_2)=0$ 当且仅当 $\beta\in\mathbb C\cdot\mathbb R^2$，即 $m=m_\theta$ 对某个 $\theta$。所以 $\mathcal C(z)$ 恰为 $\{m_\theta\}$。半径：记 $S_{PP}=\|P\|^2$、$S_{QQ}=\|Q\|^2$、$S_{PQ}=\sum_jP_j\bar Q_j$，$y=\mathrm{Im}\,z$。$\mathcal C(z)$ 的方程为 $S_{PP}|m|^2+mS_{PQ}+\bar m\bar S_{PQ}+S_{QQ}-\mathrm{Im}\,m/y=0$，即 $|m-c_0|^2=r^2$，$r^2S_{PP}^2=|\bar S_{PQ}+\frac1{2iy}|^2-S_{QQ}S_{PP}=|S_{PQ}|^2-S_{PP}S_{QQ}+\frac1{4y^2}+\frac{\mathrm{Im}\,S_{PQ}}{y}$。同上的 Green 恒等式给 $[P,\bar P]=-2iyS_{PP}$、$[Q,\bar Q]=-2iyS_{QQ}$、$[P,\bar Q]=1-2iyS_{PQ}$（$P$ 满足第 $0$ 行而 $\bar Q$ 在第 $0$ 行差 $1$）。由 Plücker 恒等式（§9 [S1]）与 $[u,v]=w_*\beta(u)\times\beta(v)$：$[P,\bar P][Q,\bar Q]-[P,\bar Q][Q,\bar P]=w_*^2|p\times q|^2=1$，$[Q,\bar P]=-\overline{[P,\bar Q]}$，故 $-4y^2S_{PP}S_{QQ}+|1-2iyS_{PQ}|^2=1$，即 $|S_{PQ}|^2-S_{PP}S_{QQ}=-\mathrm{Im}\,S_{PQ}/y$。代入得 $r^2S_{PP}^2=\frac1{4y^2}$。(f) 由 (c)，$\chi_\theta-\chi_{\theta'}=(m_\theta-m_{\theta'})P$，$P_{\min}P_{\max}=P_jP_k$；秩一算子 $f\mapsto(m_\theta-m_{\theta'})P\sum_kP_kf_k$ 的范数为 $|m_\theta-m_{\theta'}|\,\|P\|\,\|\bar P\|$。由 (e)，$\sup|m_\theta-m_{\theta'}|=2r(z)$。$\square$

## 4. 定理 A：末端条件与延拓参数

**定理 A.** 设 $a=\alpha(\sigma)$（$\sigma>0$），$\lambda>0$，链 $r$，显式图卡如引理 3.3。对 $n\ge1$ 与 $\delta\in\mathbb R$，令 $\ell_n:=(A_n-\delta,\ \delta s_n/A_n)$，$\alpha_n\in\mathbb R/\pi\mathbb Z$ 为其方向角，$\theta_n:=\Theta_{n+1}+\alpha_n+\frac\pi2$。则对每个紧集 $K\subset\mathbb C\setminus\mathbb R$ 存在 $C_K,n_K$，使对一切 $z\in K$、$n\ge n_K$ 与一切实数 $\delta$：
$$\bigl\|R^\delta_n(z)-(T^{(r)}_{\theta_n}-z)^{-1}\bigr\|_{\rm HS}\le C_Kn^{-1/4},\qquad |\langle f_j,(R^\delta_n(z)-(T^{(r)}_{\theta_n}-z)^{-1})f_k\rangle|\le C_Kn^{-1/2}|P_{\min(j,k)}(z)|\ \ (j,k\le n),\tag{3}$$
$$\Bigl|\langle f_0,R^\delta_n(z)f_0\rangle-m_{\theta_n}(z)\Bigr|\le C_Kn^{-1/2}.\tag{4}$$
特别地：(i) 原（Dirichlet）截断 $\delta=0$：$\alpha_n=0$，$\theta_n=\Theta_{n+1}+\frac\pi2$。(ii) 朴素截断 $\delta=a_{2n+r}^2$：$\alpha_n=\frac\pi2-O(n^{-1/2})$，$\theta_n=\Theta_{n+1}+O(n^{-1/2})\pmod\pi$。

*证明。* 设 $\psi$、$\chi$ 如引理 3.2，$\beta:=\beta(\psi)$，按齐次性归一化 $|\beta|=1$。由引理 3.2，$\ell_n\cdot W_{n+1}(\psi)=0$；由 (2)，$\ell_n\cdot W_{n+1}(\psi)=(n+1)^{-3/4}\ell_n\cdot R(-\Theta_{n+1})\beta+O(|\ell_n|n^{-5/4})$，而 $\ell_n\cdot R(-\Theta_{n+1})\beta=(R(\Theta_{n+1})\ell_n)\cdot\beta=|\ell_n|\,e(\Theta_{n+1}+\alpha_n)\cdot\beta$。故
$$|e(\theta_n-\tfrac\pi2)\cdot\beta|\le C_Kn^{-1/2}.$$
在实正交基 $\{e(\theta_n),e(\theta_n-\frac\pi2)\}$ 中写 $\beta=c_ne(\theta_n)+\eta_n$，$c_n:=e(\theta_n)\cdot\beta$，$|\eta_n|\le C_Kn^{-1/2}$，$|c_n|\ge1-C_Kn^{-1/2}$。由齐次性，$\chi=\chi[\beta]=\chi[e(\theta_n)+\eta_n/c_n]$，引理 3.4(d)（$n\ge n_K$ 使 $C_Kn^{-1/2}\le\varepsilon_K/2$）给 $\|\chi-\chi_{\theta_n}\|\le L_KC'_Kn^{-1/2}$，$|g-m_{\theta_n}|$ 同阶，即 (4)。核之差为 $P_{\min(j,k)}X_{\max(j,k)}$，其中 $X_l:=(\chi-\chi_{\theta_n})_l$（$l\le n$），$X_l:=-\chi_{\theta_n,l}$（$l>n$）。对固定 $l=\max(j,k)$，满足此式的对 $(j,k)$ 的贡献不超过 $|X_l|^2(2\sum_{m\le l}|P_m|^2)$，故
$$\|R^\delta_n-(T_{\theta_n}-z)^{-1}\|_{\rm HS}^2\le2\|P\|^2\bigl(\|\chi-\chi_{\theta_n}\|^2+\textstyle\sum_{l>n}|\chi_{\theta_n,l}|^2\bigr)\le C_K(n^{-1}+n^{-1/2}),$$
用引理 3.4(d) 的尾部界。矩阵元：$|P_{\min}(\chi-\chi_{\theta_n})_{\max}|\le|P_{\min}|\,\|\chi-\chi_{\theta_n}\|$。(i) $\ell_n=(A_n,0)$。(ii) $A_n=a_Na_{N+1}$（$N=2n+r$），$\ell_n=a_N\bigl(a_{N+1}-a_N,\ s_n/a_{N+1}\bigr)$；$a_m=m+\frac{1+\sigma}2+O(m^{-1})$ 给 $a_{N+1}-a_N=1+O(N^{-2})$，$s_n/a_{N+1}=2\sqrt\kappa n^{3/2}/(2n+O(1))=\sqrt\kappa\,n^{1/2}(1+O(n^{-1}))$，故 $\alpha_n=\frac\pi2-\arctan\bigl(1/(\sqrt\kappa n^{1/2})\bigr)+O(n^{-3/2})$。$\square$

**注 4.1.** (3) 中的常数与 $\delta$ 无关：任何实末端修改都由一个方向角 $\alpha_n$ 刻画，截断的预解在 HS 范数下渐近等于参数 $\Theta_{n+1}+\alpha_n+\frac\pi2$ 的延拓。换到规范相位，或任一满足 $\Theta'_n-\Theta_n-c'=O(n^{-1/2})$（$c':=\lim(\Theta'_n-\Theta_n)$） 的渐近相位（O3B 命题 D3(c)）时，$\Theta_{n+1}$ 与 $T_\theta$ 的参数同步平移，带速率的陈述不变；对一般渐近相位（O3B 定义 5.3），(3)(4) 以 $o(1)$ 代替速率成立。

## 5. 定理 B：原截断

**定理 B.** 设 $\mathcal P=\varnothing$、$a=\alpha(\sigma)$（主要情形 $\sigma=\frac12$；证明对一切 $\sigma>0$ 成立），$\lambda>0$，$\varphi_N:=\sqrt{\kappa N/2}+\frac\pi2$，$F_z(\varphi):=(T^{\rm can}_{(\varphi,\varphi)}-z)^{-1}$。

(i) 记 $\vartheta_r(N)$ 为原截断在链 $r$ 上的规范参数，即 $\Theta^{(r)}_{n_r(N)+1}+\frac\pi2-\Theta^{(r)}_\infty$（定理 A(i) 换到规范相位）。则 $\vartheta_r(N)=\varphi_N+O(N^{-1/2})\pmod\pi$（$r=0,1$）；对紧集 $K\subset\mathbb C\setminus\mathbb R$，
$$\sup_{z\in K}\|R_N(z)-F_z(\varphi_N)\|_{\rm HS}\le C_KN^{-1/4},\qquad |\langle e_j,(R_N(z)-F_z(\varphi_N))e_k\rangle|\le C_{K,j,k}N^{-1/2}.\tag{5}$$

(ii) 对每个 $z\notin\mathbb R$，$\liminf_NN^{1/4}\inf_{\varphi\in\mathbb R/\pi\mathbb Z}\|(R_N(z)-F_z(\varphi))e_0\|>0$；特别地 $\liminf_NN^{1/4}\|(R_N(z)-F_z(\varphi_N))e_0\|>0$：无论怎样选比较参数，阶 $N^{-1/4}$ 都不能改进。

(iii) 对子列 $N_k\to\infty$，下列等价：$R_{N_k}$ 强预解收敛（到某个自伴算子）；$\varphi_{N_k}$ 在 $\mathbb R/\pi\mathbb Z$ 中收敛。收敛时极限为 $T^{\rm can}_{(\varphi,\varphi)}$（$\varphi=\lim\varphi_{N_k}$），且对紧集 $K$，$\sup_K\|R_{N_k}(z)-F_z(\varphi)\|_{\rm HS}\le C_K(N_k^{-1/4}+|\varphi_{N_k}-\varphi|)$。每个 $\varphi\in\mathbb R/\pi\mathbb Z$ 都出现。

(iv) 对每个 $z\notin\mathbb R$：$\langle e_0,R_N(z)e_0\rangle$ 的极限点集合等于链 $0$ 的 Weyl 圆 $\mathcal C^{(0)}(z)$；$\limsup_{N,N'\to\infty}\|R_N(z)-R_{N'}(z)\|=1/|\mathrm{Im}\,z|$。特别地，原截断不强预解收敛、也不弱预解收敛到任何算子。

*证明。* (i) 由引理 3.1(i)，$R_N(z)=U^*(R^{(0),0}_{n_0(N)}\oplus R^{(1),0}_{n_1(N)})U$。定理 A(i) 给链 $r$ 的块与 $(T^{(r)}_{\Theta_{n_r+1}+\pi/2}-z)^{-1}$ 的 HS 距离 $\le C_Kn_r^{-1/4}$；换到规范参数，$T^{(r)}_{\Theta_{n_r+1}+\pi/2}=T^{(r),\rm can}_{\vartheta_r(N)}$。由 O3B (7)，$\vartheta_r(N)=\sqrt{\kappa(n_r(N)+1)}+\frac\pi2+O(N^{-1/2})$；$|n_r(N)+1-N/2|\le1$，故 $\sqrt{\kappa(n_r+1)}-\sqrt{\kappa N/2}=O(N^{-1/2})$。由引理 3.4(d) 的 Lipschitz 性把 $\vartheta_r(N)$ 换成 $\varphi_N$，误差 $O(N^{-1/2})$；直和的 HS 范数平方相加，得 (5)。矩阵元：$e_j$ 属于某一条链，用 (3) 的第二式与 Lipschitz 性。

(ii) 记 $n:=n_0(N)$；任取 $\varphi\in\mathbb R/\pi\mathbb Z$，记 $\vartheta:=\varphi+\Theta^{(0)}_\infty$（$\varphi$ 对应的图卡参数），$\chi$ 为链 $0$ 原截断的右端解（引理 3.2，$\delta=0$）。因 $P_0=1$，$(R_N(z)-F_z(\varphi))e_0$ 在链 $0$ 中的分量恰为 $(\chi-\chi_{\vartheta})\mathbf 1_{[0,n]}-\chi_{\vartheta}\mathbf 1_{(n,\infty)}$，两项支撑不交，故其范数 $\ge\|\chi_{\vartheta}\mathbf 1_{(n,\infty)}\|$。只需证 $\inf_\vartheta\sum_{l>n}|\chi_{\vartheta,l}|^2\ge cn^{-1/2}$（$n$ 大）。$\beta(\chi_\vartheta)=\zeta_\vartheta e(\vartheta)$；由 $\mathfrak W(P,\chi_\vartheta)=1$ 与 O3B (4)，$\zeta_\vartheta=1/(w_*\,p\times e(\vartheta))$，$1/(w_*|p|)\le|\zeta_\vartheta|\le1/(w_*c(z))$。由 (2) 的第一分量，$\chi_{\vartheta,l}=\zeta_\vartheta l^{-3/4}\cos(\Theta_l-\vartheta)+\epsilon_l$，$|\epsilon_l|\le C_K|\zeta_\vartheta|l^{-5/4}$，故 $|\chi_{\vartheta,l}|^2\ge|\zeta_\vartheta|^2\bigl(l^{-3/2}\cos^2(\Theta_l-\vartheta)-2C_Kl^{-2}\bigr)$。相位计数：由 O3B (2) 与引理 3.4 的证明，$\omega_l:=\Theta_{l+1}-\Theta_l=\arg\lambda^+_l=\frac{\sqrt\kappa}2l^{-1/2}(1+O(l^{-1}))$，故在 $l\in[n,4n]$ 上 $\Theta_l$ 严格递增，$\omega_l\in[\frac{\sqrt\kappa}5n^{-1/2},\sqrt\kappa\,n^{-1/2}]$，且 $\omega_l$ 在任一长 $O(\sqrt n)$ 的 $l$ 区间内的相对变化为 $O(n^{-1/2})$。按 $\Theta_l-\vartheta$ 落入的区间 $[k\pi,(k+1)\pi)$ 把 $[n,4n]$ 分段：完整段有 $\frac{\sqrt\kappa}\pi\sqrt n+O(1)$ 个，每段含 $\frac\pi\omega(1+O(n^{-1/2}))+O(1)$ 个 $l$（$\omega$ 为段内任一步长），其中满足 $\cos^2(\Theta_l-\vartheta)\ge\frac12$ 的（相位落在总长 $\frac\pi2$ 的两段弧上）有 $\frac\pi{2\omega}(1+O(n^{-1/2}))+O(1)$ 个。于是 $\#\{l\in[n,4n]:\cos^2(\Theta_l-\vartheta)\ge\frac12\}=\frac32n+O(\sqrt n)\ge n$（$n$ 大，对 $\vartheta$ 一致），$\sum_{l\in[n,4n]}l^{-3/2}\cos^2(\Theta_l-\vartheta)\ge\frac12(4n)^{-3/2}\cdot n=\frac1{16}n^{-1/2}$；而 $\sum_{l>n}2C_Kl^{-2}\le2C_Kn^{-1}$。合起来 $\sum_{l>n}|\chi_{\vartheta,l}|^2\ge(w_*|p|)^{-2}(\frac1{16}n^{-1/2}-2C_Kn^{-1})$，对 $\vartheta$ 一致，从而对 $\varphi$ 一致；由 $n\ge N/2-1$ 得 (ii)。

(iii) 若 $\varphi_{N_k}\to\varphi$，由 (5) 与引理 3.4(d)，$\|R_{N_k}(z)-F_z(\varphi)\|_{\rm HS}\to0$，强预解收敛。反之设 $R_{N_k}(z)\to(T-z)^{-1}$ 强收敛（$T$ 自伴）。若 $\varphi_{N_k}$ 有两个不同的极限点 $\varphi\ne\varphi'$，沿相应子子列得 $(T-z)^{-1}=F_z(\varphi)=F_z(\varphi')$，$T^{\rm can}_{(\varphi,\varphi)}=T^{\rm can}_{(\varphi',\varphi')}$，与 O3B 定理 D2(ii)–(iii)（不同参数给出不同延拓）矛盾；$\mathbb R/\pi\mathbb Z$ 紧，故 $\varphi_{N_k}$ 收敛。$\varphi_N\to+\infty$ 且 $\varphi_{N+1}-\varphi_N\to0$，故每个 $\varphi$ 都是 $\{\varphi_N\bmod\pi\}$ 的极限点。

(iv) 由 (4) 与 (i)，$\langle e_0,R_N(z)e_0\rangle=m^{(0)}_{\vartheta_0(N)+\Theta^{(0)}_\infty}(z)+O(N^{-1/2})$（$e_0=U^*f_0$）；由引理 3.4(e)，$\theta\mapsto m_\theta$ 是 $\mathbb R/\pi\mathbb Z$ 到 $\mathcal C^{(0)}(z)$ 上的连续双射，而 $\vartheta_0(N)$ 在 $\mathbb R/\pi\mathbb Z$ 中稠密地扫动（同 (iii)），故极限点集合为整个圆。算子范数：由 (5) 与引理 3.4(f)（直和的范数取两块的最大者），$\|R_N-R_{N'}\|\le\max_r|m^{(r)}_\cdot-m^{(r)}_\cdot|\,\|P^{(r)}\|^2+o(1)\le1/|\mathrm{Im}\,z|+o(1)$；取 $N,N'\to\infty$ 使 $m^{(0)}$ 的两个值趋于 $\mathcal C^{(0)}(z)$ 的一对对径点，链 $0$ 的块之差的范数趋于 $2r^{(0)}(z)\|P^{(0)}\|^2=1/|\mathrm{Im}\,z|$。若 $R_N(z)$ 弱收敛到某个算子，则 $\langle e_0,R_N(z)e_0\rangle$ 收敛，矛盾。$\square$

**推论 B′（$T_{sa}$ 与原截断的子列）.** 设 $\sigma=\frac12$，$\theta^{sa,\rm can}_r:=\theta^{sa}_r-\Theta^{(r)}_\infty$ 为 $T_{sa}$ 在规范相位下的参数（O3B 定理 E(iv)）。

(i) $T_{sa}$ 是原截断某个子列的强预解极限，当且仅当 $\theta^{sa,\rm can}_0\equiv\theta^{sa,\rm can}_1\pmod\pi$；此时相应子列恰为满足 $\varphi_{N_k}\to\theta^{sa,\rm can}_0\pmod\pi$ 的子列，HS 余项为 $C_K(N_k^{-1/4}+|\varphi_{N_k}-\theta^{sa,\rm can}_0|)$。

(ii)（以 O3B 猜想 6.2 为条件；`NUM` 支持，不承重）若 $\theta^{sa,\rm can}_0=\theta^{sa,\rm can}_1=\frac\pi2$，则 $N_k:=\lceil2k^2\pi^2/\kappa\rceil$ 给出 $\sqrt{\kappa N_k/2}=k\pi+O(1/k)$、$\varphi_{N_k}\to\frac\pi2$，$R_{N_k}(z)\to(T_{sa}-z)^{-1}$（HS），余项 $O(N_k^{-1/4})$。

(iii) 对每条链单独：沿 $\vartheta_r(N_k)\to\theta^{sa,\rm can}_r$ 的子列，链 $r$ 的块 HS 收敛到 $(T^{(r)}_{sa}-z)^{-1}$；无条件。

*证明。* (i)(iii) 由定理 B(i)(iii)；$T_{sa}=T^{\rm can}_{(\theta^{sa,\rm can}_0,\theta^{sa,\rm can}_1)}$ 属于 $\{T^{\rm can}_{(\varphi,\varphi)}\}$ 当且仅当两参数相等（O3B 定理 D2(iii) 的参数唯一）。(ii) $\sqrt{\kappa N_k/2}=\sqrt{k^2\pi^2+O(\kappa)}=k\pi+O(1/k)$。$\square$

**注 5.1（与 S-FINITESECTION-FLOW、S-CONST-WSA 的关系）.** S-FINITESECTION-FLOW（`NUM`）的对象是偶扇区 $2M$ 态 Hermite 截断，即 $N=2M-1$；定理 B(i) 给出它的严格形式：截断长度 $N$ 决定规范参数 $\varphi_N=\sqrt{\kappa N/2}+\frac\pi2=4\lambda\sqrt{\pi M}+\frac\pi2+O(M^{-1/2})$，后者正是 A-CHAIN-BOUNDARY-PHASE 所用的 $4\lambda\sqrt{\pi M}$ 规范（显式相位见 A-PR-ARCHIMEDEAN-WKB 推论 4.1，`THM-COND`；A-PR-ARCHIMEDEAN 本身只给 WKB 角，见 §1.2）。定理 B(iv) 是 S-CONST-WSA 结论句「the Hermite finite sections do not converge to $W_{sa}$」在偶扇区的严格版本（经 O1 的 $V$）。该记录关于 $\Gamma_*$ 的问题本身不在本文件范围。二者的登记属于 Z1，本次记录不执行。

**注 5.2（$e_0$ 处振荡的尺度）.** $\langle e_0,R_N(z)e_0\rangle$ 的振荡幅度是 Weyl 圆的直径 $1/(|\mathrm{Im}\,z|\,\|P^{(0)}(z)\|^2)$，在 $\lambda=1$、$z=i$ 时约为 $5.8\times10^{-5}$（§9 [W]），因为 $e_0$ 几乎是一个本征向量：平均谱测度（命题 C4(c)）在 $\mu\approx5.49\approx B_0$ 处有极窄的高峰（§9 [D]：$\theta'(5.5)\approx6.3$，而 $\theta'(0)\approx0.06$；完整复核的独立脚本测得峰在 $\mu\approx5.494$、半高全宽约 $4.4\times10^{-4}$、$(5,6)$ 内的质量约 $0.9986$，见复核报告 §3.10，本文件脚本不输出这三个数）；算子范数下的振荡幅度却是 $1/|\mathrm{Im}\,z|$（引理 3.4(f)）。数值上判断截断是否收敛必须看参数或算子范数，不能只看单个矩阵元的大小。

## 6. 另列对象（不替代原序列）

**命题 C1（κ-匹配截断）.** 设 $\sigma=\frac12$，链 $r$，$\mathcal N_r:=\{n\ge1:\kappa^{(r)}_n\ne0\}$（无限集，因 $\kappa^{(r)}\notin\mathrm{Dom}\,\mathfrak J_0\supset c_{00}$，O3B 定理 E(i)）。对 $n\in\mathcal N_r$ 取 $\delta^\kappa_n:=A_n\kappa^{(r)}_{n+1}/\kappa^{(r)}_n$，即末端条件 $\mathfrak W_n(u,\kappa^{(r)})=0$。则对紧集 $K\subset\mathbb C\setminus\mathbb R$，$n\in\mathcal N_r$，
$$\|R^{\delta^\kappa_n}_n(z)-(T^{(r)}_{sa}-z)^{-1}\|_{\rm HS}\le C_K\bigl(n^{-1/4}+n^{-1/4}\tau^{(r)}_n\bigr),\qquad \tau^{(r)}_n:=\|\kappa^{(r)}_{>n}\|+\|(\mathfrak J\kappa^{(r)})_{>n}\|\to0,$$
且 $|\langle f_0,R^{\delta^\kappa_n}_nf_0\rangle-m_{\theta^{sa}_r}|\le C_Kn^{-1/4}\tau^{(r)}_n$。于是两链长度 $n_0\in\mathcal N_0$、$n_1\in\mathcal N_1$ 各自趋于无穷时，$U^*(R^{(0),\delta^\kappa}_{n_0}\oplus R^{(1),\delta^\kappa}_{n_1})U\to(T_{sa}-z)^{-1}$（HS），无条件。

*证明。* 右端解 $\psi$ 满足 $A_n\psi_{n+1}=\delta^\kappa_n\psi_n$，即 $\psi_{n+1}\kappa_n=\kappa_{n+1}\psi_n$，$\mathfrak W_n(\psi,\kappa)=0$。$\psi,\kappa\in\mathrm{Dom}\,\mathfrak J_{\max}$（$\kappa^{(r)}=i^rb^{(r)}$，$b\in\mathrm{Dom}\,T_{\max}$）。由 O3B (10)，$[\psi,\kappa]-\mathfrak W_n(\psi,\kappa)=-\sum_{j>n}[z\psi_j\kappa_j-\psi_j(\mathfrak J\kappa)_j]$，故 $|[\psi,\kappa]|\le\|\psi_{>n}\|(|z|\|\kappa_{>n}\|+\|(\mathfrak J\kappa)_{>n}\|)\le C_Kn^{-1/4}\tau_n$（$|\beta(\psi)|=1$ 时由 (2)）。$[\psi,\kappa]=w_*\beta(\psi)\times k$，$k:=\beta(\kappa^{(r)})\in\mathbb R^2\setminus\{0\}$ 的方向角为 $\theta^{sa}_r$（O3B 定理 E(i)）；故 $|e(\theta^{sa}_r-\frac\pi2)\cdot\beta(\psi)|\le C_Kn^{-1/4}\tau_n/|k|$。其余同定理 A 的证明（以 $\theta^{sa}_r$ 代替 $\theta_n$）。$\square$

**注 6.0.** 沿原序列 $E_N$ 的同一长度，κ-匹配截断在 $\kappa_{N-1}\kappa_N\ne0$ 的 $N$ 上有定义（两链末端的原指标为 $N-1$ 与 $N$）；这一集合是否包含全部大 $N$ 需要 $\kappa_m$ 的渐近，本文件不断言，§9 [K] 的计算范围内恒成立。另一个不依赖 $\kappa$ 的变体是「图卡匹配」：取 $\alpha_n:=\theta^{sa}_r-\Theta_{n+1}-\frac\pi2$ 对应的 $\delta_n$（$\alpha_n$ 不等于 $\ell$ 无法取到的方向 $\arg(-1,s_n/A_n)$ 时唯一），由定理 A 直接 HS 收敛到 $T^{(r)}_{sa}$，余项 $O(n^{-1/4})$。

**命题 C2（两链分别选长）.** 两链各取 Dirichlet 截断，长度 $n_0(k)$、$n_1(k)$ 独立选取，使 $\Theta^{(r)}_{n_r(k)+1}+\frac\pi2\to\theta^{sa}_r\pmod\pi$（由稠密性存在；以规范值写为 $\sqrt{\kappa(n_r(k)+1)}+\frac\pi2\to\theta^{sa,\rm can}_r\pmod\pi$，在猜想 6.2 下即 $\sqrt{\kappa(n_r(k)+1)}\to0\pmod\pi$）。则相应的两长度截断 HS 收敛到 $(T_{sa}-z)^{-1}$，余项 $O(\min_rn_r(k)^{-1/4}+\max_r|\Theta^{(r)}_{n_r+1}+\frac\pi2-\theta^{sa}_r|)$；无条件。这不是原序列 $E_NWE_N$ 的子列（原序列的两链长度锁定为 $n_r(N)$）。

*证明。* 定理 A(i) 与引理 3.4(d)。$\square$

**命题 C3（朴素截断）.** $\widetilde W_N=-(E_NJE_N)^2+\rho^2E_NNE_N+cE_N$ 的嵌入预解 $\widetilde R_N(z)$ 满足：链 $r_N=N\bmod2$ 的规范参数为 $\varphi_N-\frac\pi2+O(N^{-1/2})$，另一条链为 $\varphi_N+O(N^{-1/2})$；$\|\widetilde R_N(z)-(T^{\rm can}_{\vec\vartheta(N)}-z)^{-1}\|_{\rm HS}\le C_KN^{-1/4}$，其中 $N$ 偶时 $\vec\vartheta(N)=(\varphi_N-\frac\pi2,\varphi_N)$，$N$ 奇时 $\vec\vartheta(N)=(\varphi_N,\varphi_N-\frac\pi2)$。朴素截断同样不收敛；其子列极限恰为 $\{T^{\rm can}_{(\varphi-\pi/2,\varphi)}\}\cup\{T^{\rm can}_{(\varphi,\varphi-\pi/2)}\}$（模 $\pi$ 有 $\varphi+\frac\pi2\equiv\varphi-\frac\pi2$，两族是同一族 $\{T^{\rm can}_{(\psi,\psi+\pi/2)}:\psi\in\mathbb R/\pi\mathbb Z\}$，偶数 $N$ 与奇数 $N$ 各自稠密地扫过它），与原截断的子列极限集不相交。无条件地，$T_{sa}$ 属于朴素截断的子列极限集当且仅当 $\theta^{sa,\rm can}_1-\theta^{sa,\rm can}_0\equiv\frac\pi2\pmod\pi$，且它至多属于朴素族与原截断族二者之一。在猜想 6.2 下（两参数相等），$T_{sa}$ 不在朴素族中（条件式）。

*证明。* 引理 3.1(ii) 与定理 A(i)(ii)，同定理 B 的证明；$\varphi_N$ 沿偶数与奇数 $N$ 各自稠密。不相交：两链规范参数之差为 $\frac\pi2$ 与 $0$。关于 $T_{sa}$ 的等价式由 O3B 定理 D2(iii) 的参数唯一性。$\square$

**引理 6.1（等分布）.** 设 $X$ 为 Banach 空间（本文件只用于 Hilbert–Schmidt 类），$F:\mathbb R/\pi\mathbb Z\to X$ 连续，$\varepsilon_N\to0$。则 $\frac1M\sum_{N=1}^MF(\varphi_N+\varepsilon_N)\to\frac1\pi\int_0^\pi F(\varphi)\,d\varphi$。

*证明。* 由一致连续性，可设 $\varepsilon_N=0$，并只需对区间的示性函数证明频率收敛（再用阶梯函数在一致范数下逼近 $F$）。令 $g(N)=\sqrt{aN}$，$a=\kappa/2$。满足 $g(N)\in[k\pi+u,k\pi+v)$（$0\le u<v\le\pi$）的整数 $N$ 构成长 $((k\pi+v)^2-(k\pi+u)^2)/a+O(1)=(2k\pi(v-u)+v^2-u^2)/a+O(1)$ 的区间；对 $k\le K:=\lfloor g(M)/\pi\rfloor$ 求和，得计数 $\frac{(v-u)}\pi M+O(\sqrt M)$（$\pi^2K^2/a=M+O(\sqrt M)$）。$\varphi_N$ 只差常数平移 $\frac\pi2$。$\square$

**命题 C4（Cesàro 平均）.** 设 $\sigma=\frac12$（证明对一切 $\sigma>0$ 成立），$z\notin\mathbb R$。

(a) $\frac1M\sum_{N=1}^MR_N(z)\to\bar R(z):=\frac1\pi\int_0^\pi F_z(\varphi)\,d\varphi$（HS 范数；Riemann 积分）。

(b) $\bar R(z)$ 不是任何自伴算子的预解：不存在自伴算子 $T$ 与 $z_0\notin\mathbb R$ 使 $\bar R(z_0)=(T-z_0)^{-1}$。

(c)（谱平均）$\langle e_0,\bar R(z)e_0\rangle=\displaystyle\int_{\mathbb R}\frac{d\mu}{(\mu-z)\,\pi w_*\rho_0(\mu)^2}$，$\rho_0(\mu):=|\beta(P^{(0)}(\mu))|>0$；即平均族在 $e_0$ 处的谱测度绝对连续，密度为 $(\pi w_*\rho_0^2)^{-1}$。

*证明。* (a) $F_z$ 对 $\varphi$ 在 HS 范数下 Lipschitz（引理 3.4(d)），由 (5)，$R_N(z)=F_z(\varphi_N)+O_{\rm HS}(N^{-1/4})$；Cesàro 平均消去余项，引理 6.1 给 (a)。

(b) 设 $\bar R(z_0)=(T-z_0)^{-1}$。对 $f\in\ell^2$，$\varphi\mapsto F_{z_0}(\varphi)f\in\mathrm{Dom}\,T_{\max}$ 连续，$T_{\max}F_{z_0}(\varphi)f=f+z_0F_{z_0}(\varphi)f$ 也连续；Riemann 和与 $T_{\max}$ 的闭性给 $\bar R(z_0)f\in\mathrm{Dom}\,T_{\max}$、$(T_{\max}-z_0)\bar R(z_0)f=f$。故 $T\subset T_{\max}=T_0^*$，取伴随得 $T_0\subset T$。每个 $F_{z_0}(\varphi)$ 与 $\Gamma$ 交换，故 $\bar R(z_0)$ 与 $T$ 都与 $\Gamma$ 交换；由 O3B 定理 D2(iii)，$T=T^{(0)}_{\theta_0}\oplus T^{(1)}_{\theta_1}$（经 $U$），$\langle e_0,(T-z_0)^{-1}e_0\rangle=m^{(0)}_{\theta_0}(z_0)\in\mathcal C^{(0)}(z_0)$。另一方面 $\langle e_0,\bar R(z_0)e_0\rangle=\frac1\pi\int_0^\pi m^{(0)}_{\varphi+\Theta^{(0)}_\infty}(z_0)\,d\varphi$ 是圆 $\mathcal C^{(0)}(z_0)$ 上一个概率测度的重心，该测度是 $d\varphi/\pi$ 在连续双射 $\varphi\mapsto m_\varphi$ 下的像，不集中于一点；闭圆盘严格凸，故重心在开圆盘内，不在圆上。矛盾。

(c) 实 $\mu$ 时 $\beta(P(\mu))\in\mathbb R^2\setminus\{0\}$（O3B 定理 D2(iv)）；取方向角的连续提升 $\theta(\mu)$。由引理 3.4(b) 的证明，$z\mapsto P(z)$ 是 $\ell^2$ 值整函数，且 $\mathfrak JP(z)=zP(z)$，故它在 $\mathfrak J_{\max}$ 的图范数下全纯；$\beta$ 在图范数下连续（O3B 命题 D1(i) 的级数表示与 Cauchy–Schwarz），故 $\beta(P(\mu))$ 实解析、$\partial_\mu\beta(P)=\beta(\partial_\mu P)$，且 $\partial_\mu P\in\mathrm{Dom}\,\mathfrak J_{\max}$。$\partial_\mu P$ 满足 $(\mathfrak J-\mu)\partial_\mu P=P$（各行，含第 $0$ 行，因 $P_0\equiv1$）；由 O3B (10)，$\mathfrak W_n(P,\partial_\mu P)=\sum_{j\le n}P_j^2$，令 $n\to\infty$ 得 $\|P(\mu)\|^2=[P,\partial_\mu P]=w_*\beta\times\partial_\mu\beta=w_*\rho_0^2\theta'(\mu)$。故 $\theta'>0$。每个 $T^{(0)}_\vartheta$ 上下都无界（否则链 0 的极小算子 $\mathfrak J^{(0)}_0\subset T^{(0)}_\vartheta$ 亦然，与 O3B 命题 D3(e) 矛盾），有无穷多个本征值趋于 $\pm\infty$，它们都满足 $\theta(\mu)\in\vartheta+\pi\mathbb Z$（O3B 定理 D2(iv)），故 $\theta:\mathbb R\to\mathbb R$ 是递增双射。$T^{(0)}_\vartheta$ 的预解紧，本征向量 $P(\mu)/\|P(\mu)\|$ 构成规范正交基，$f_0$ 的谱测度为 $\sum_{\theta(\mu)\in\vartheta+\pi\mathbb Z}\|P(\mu)\|^{-2}\delta_\mu$（$P_0=1$）。对 $\vartheta\in[0,\pi)$ 平均并换元 $\vartheta=\theta(\mu)\bmod\pi$：$\frac1\pi\int_0^\pi\sum_{\theta(\mu)\in\vartheta+\pi\mathbb Z}h(\mu)\|P(\mu)\|^{-2}d\vartheta=\frac1\pi\int_{\mathbb R}h(\mu)\theta'(\mu)\|P(\mu)\|^{-2}d\mu=\int_{\mathbb R}h(\mu)\frac{d\mu}{\pi w_*\rho_0(\mu)^2}$（$h\ge0$ 可测；取 $h\equiv1$ 得总质量 $\frac1\pi\int_0^\pi\|f_0\|^2d\vartheta=1$）。取 $h(\mu)=(\mu-z)^{-1}$ 的实部与虚部的正、负部分（有界），由 Fubini 得 (c)。$\square$

**注 6.2.** (c) 中的密度在 $\mu\approx5.49$ 附近有极窄的高峰（§9 [D] 在 $\mu=5.5$ 处 $\theta'\approx6.3$，而 $\mu=0,\pm20$ 处 $\theta'\approx0.06\sim0.08$），对应 $e_0$ 几乎是本征向量（注 5.2）。

## 7. $\sigma\ne\frac12$（可选推广）

引理 3.1–3.4、定理 A、定理 B、命题 C3、C4 的证明只用了 $a=\alpha(\sigma)$ 的显式图卡（O3B 引理 3.4 对一切 $\sigma>0$ 成立）与 O3B 的边界值理论，故对一切 $\sigma>0$ 逐字成立，$\varphi_N=\sqrt{\kappa N/2}+\frac\pi2$ 与 $\sigma$ 无关。以 O3B 命题 F 的提议选择 $T_{sa}(\sigma)=T_{[b_\sigma]}$（参数为 $\beta(\mathfrak k^{\sigma,(r)})$ 的方向角）代替 $T_{sa}$：推论 B′(i)(iii) 与命题 C1、C2 逐字成立（C1 用 $\mathfrak k^{\sigma,(r)}\in\mathrm{Dom}\,\mathfrak J_{\max}$）；推论 B′(ii) 的条件改为猜想 6.2 的 $(2\sigma+1)\pi/4$（两链相等），子列为 $\varphi_{N_k}\to(2\sigma+1)\pi/4\pmod\pi$。须注意：$\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 只是一个明确指定、未加刻画的提议选择（O3B 命题 F(e)），语料不预设辅助 σ 变形具有 adelic 实现（04-ROUTE-C 第 384 行）；本节的结论不给它任何额外的地位。

## 8. 一般参数：已证部分与仍需的输入

**命题 D（极限点情形）.** 设 $(a_m)$ 为正数列、$b_m=0$，$W$ 如 O2 (3)，且两条链都是极限点（$T_0$ 本质自伴，$T:=\overline{T_0}$）。则对一切 $z\notin\mathbb R$，$R_N(z)\to(T-z)^{-1}$（强）。

*证明。* 设 $f\in c_{00}$，$\mathrm{supp}\,f\subset[0,N-2]$。$W$ 只连接相差 $0,\pm2$ 的指标，故 $Wf$ 支撑于 $[0,N]$，$E_NWE_Nf=Wf$，于是 $R_N(z)(W-z)f=f=(T-z)^{-1}(W-z)f$。$c_{00}$ 是自伴算子 $T$ 的核，故 $(T-z)c_{00}$ 在 $\ell^2$ 中稠密；$\|R_N(z)\|\le|\mathrm{Im}\,z|^{-1}$ 一致有界，得强收敛。$\square$

**推论 D1（实际 $\mathcal P\ne\varnothing$，极限点区域；`THM-COND`）.** 若实际 $a_m(\mathcal P,\sigma)$ 满足 O3U 推论 8.1(b) 的弱形式输入 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$（$(\mathrm S_{\mathcal P,\sigma})$ 即足够）且 $C_\pi^2>2\pi\lambda^2$，则由 O3U 定理 B′(ii)/推论 8.1(b) 两链极限点，原截断强预解收敛到唯一的自伴实现 $\overline{T_0}$。余项的阶不由本论证给出。

**推论 D2（类 (L) 的极限圆区域；定性；对实际链为 `THM-COND`）.** 设 $(a_m)$ 属于 O3B 的类 (L)（实际链以 $(\mathrm S^0_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$ 为条件，O3B 推论 8.1(a)）。则对每条链，$\|R^{(r),0}_n(z)-(T^{(r)}_{\Theta_{n+1}+\pi/2}-z)^{-1}\|_{\rm HS}\to0$（无速率），$\Theta$ 为任一可容许图卡的相位；因 $\Theta_n\to+\infty$、增量趋于零，每条链的截断参数稠密地扫动，原截断不强预解收敛。

*证明。* 定理 A 的证明只用了 Dirichlet 末端 $\ell=(1,0)$ 时 $W_{n+1}$ 的第一分量，即 $u_{n+1}=(n+1)^{-3/4}e(\Theta_{n+1})\cdot\beta(u)+o(n^{-3/4})|\beta(u)|$（O3B (3)；对二维解空间上的线性映射，逐个解的 $o(1)$ 即对归一化解一致的 $o(1)$），引理 3.4 的 (a)–(d) 只用了 O3B 命题 D1、定理 D2 与 $|u_j|\le Cj^{-3/4}|\beta|$ 型界（由 O3B 定理 C(b) 第 1–4 步）。以 $o(1)$ 代替各处速率即可。$\square$

**一般参数仍需的输入.** (1) 实际链的亏指数输入 $(\mathrm S_{\mathcal P,\sigma})$（极限点一侧只需其弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$）或其强形式 $(\mathrm S^0_{\mathcal P,\sigma})$（O3U、O3B），以确定极限点或极限圆并取得图卡；|P|≥2 时可能需要无穷谱线版本，σ≠1/2 时语料无共振律。(2) 极限圆区域的指定实现：$\mathcal P\ne\varnothing$ 时缺 O3B §8.2 的 (M1)–(M4)；没有它，(iii) 中「选定的自伴实现」本身未定义。(3) 类 (L) 中两条链截断参数的联合关系（阿基米德链由规范相位 $\sqrt{\kappa n}$ 给出；一般调制链的两条图卡相位之差是否收敛未证），它决定子列极限集是一维还是二维。(4) 带速率的余项需要定量图卡（阿基米德链有，一般类 (L) 没有）。(5) $\eta>0$ 的标架图卡情形：截断参数是否扫动未证。(6) 临界情形 $C_\pi^2=2\pi\lambda^2$ 未判定。(7) 全 $L^2(\mathbb R)$（含奇扇区）的截断不在序列模型之内。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o4-arch-check.py`，输出 `route-c/evidence/route-c-o4-arch-check.out.txt`（sympy 与双精度 numpy；约 20 秒）。链用正规范三项递推推进到 $j=1.2\times10^6$；边界值用显式图卡（$j_*=10$）在 $2.5\times10^5$ 与 $10^6$ 处作两级 Richardson 外推，以 $w_*(p\times q)=1$ 的偏差监控精度；截断参数由 $\langle f_0,R^\delta_nf_0\rangle$ 在 Weyl 圆的 Möbius 参数下反解。主要参数 $\lambda=1$、$\sigma=\frac12$。$\lambda=\sqrt2$ 的试算（不在脚本中）表明边界值的模大得多、外推精度不足以分辨 Weyl 圆，故未用；完整复核的粗算为 $|p|\approx8.5\times10^4$、$w_*(p\times q)\approx1.44$（复核报告 §4.2）。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [S] | 平面恒等式与 Plücker 恒等式、$V_\infty\Phi_jy_\infty=(\mathfrak p_j/\mathfrak p_\infty)R(-\Theta_j)\beta$、末端条件向量 $\ell$、$dm/d\theta=-(p\times q)/(p\times e)^2$、压缩恒等式 | 恒等式 | sympy 全为真；压缩恒等式误差 $4\times10^{-16}$ | 引理 3.1–3.4 的代数 |
| [G] | 引理 3.2 的核对直接求逆（$n=40$，$z=0.7+1.3i$，$\delta\in\{0,3.7,-12.5\}$） | 相等 | 最大绝对误差 $1.7\times10^{-11}$（矩阵元最大 $0.2$；$\delta$ 只影响末端的小矩阵元，相对误差的检验见完整复核 §3.3） | 引理 3.2 |
| [A] | 定理 A：$n^{1/2}\lvert\hat\theta_n-(\Theta_{n+1}+\alpha_n+\frac\pi2)\rvert$ 的逐十倍程最大值，$z\in\{i,2+i\}$，两链，三种末端（原、朴素、$\gamma=1.3$ 的一般匹配） | 有界 | 原截断 $0.78\sim0.93$、朴素 $0.64\sim0.78$、一般 $0.20\sim0.79$，从 $10^2$ 到 $10^6$ 有界（原截断与朴素截断的逐十倍程最大值变化不超过 $0.012$，一般匹配末端随 $n$ 下降）；原截断 $e_0$ 列之差的尾部范数乘 $n^{1/4}$ 在 $n=10^4,10^5$ 处约为 $0.001$ | 定理 A 与 $O(n^{-1/2})$ 的角度余项；定理 B(ii) 的阶 |
| [J] | 定理 B(i)：两链规范截断参数与 $\varphi_N$ | 差 $O(N^{-1/2})$ | $N^{1/2}(\vartheta_0-\vartheta_1)=\pm2.51$，$N^{1/2}(\vartheta_0-\varphi_N)\in\{0.39,-2.12\}$（按 $N$ 的奇偶），$N=10^3\sim2\times10^6$ 不变 | 两链联合扫动 |
| [W] | Weyl 圆半径与算子范数振荡 | $r=1/(2\mathrm{Im}\,z\lVert P\rVert^2)$；$2r\lVert P\rVert^2=1/\mathrm{Im}\,z$ | 半径相对差 $\le1.2\times10^{-3}$；$2r\lVert P\rVert^2=0.9989$（$\lVert P\rVert^2$ 截到 $10^6$） | 引理 3.4(e)(f) |
| [T] | $T_{sa}$ 的两链规范参数；沿 $N_k=\lceil2k^2\pi^2/\kappa\rceil$ 的 $\lvert\langle e_r,R_{N_k}e_r\rangle-m^{(r)}_{sa}\rvert/r^{(r)}$（链 $r$ 的 $f_0$ 即 $e_r$）对一般 $N$ | 猜想 6.2：$\frac\pi2$；子列偏差 $O(N_k^{-1/2})$（矩阵元，由 (5) 第二式与推论 B′(ii) 证明中的 $\varphi_{N_k}-\frac\pi2=O(1/k)$），一般 $N$ 充满 $[0,2]$ | 两链均为 $1.570797$；子列 $0.0004\sim0.04$（链 1 的读数随取整摆动，不单调），一般 $N$ 中位数 $0.13$／$0.36$、最大 $2.00$／$2.01$ | 推论 B′(ii) 的数值支持 |
| [K] | κ-匹配与图卡匹配截断对 $T_{sa}$ | 趋于 $0$ | κ-匹配 $1.2\times10^{-2}\to4.0\times10^{-4}$（链 0）、$1.2\times10^{-1}\to2.9\times10^{-3}$（链 1），$n=10^3\to10^6$；图卡匹配 $2.4\times10^{-3}\to1.0\times10^{-5}$、$2.0\times10^{-2}\to7.3\times10^{-5}$ | 命题 C1 与注 6.0 |
| [C] | Cesàro 平均对圆平均；圆平均到圆心的距离 | 收敛；距离小于半径 | $4.2\times10^{-4}\to2.9\times10^{-5}$（以半径为单位）；距离 $0.88$ 个半径 | 命题 C4(a)(b) |
| [D] | $\theta'(\mu)$ 对 $\lVert P\rVert^2/(w_*\rho_0^2)$，$\mu\in\{-20,0,5.5,20\}$ | 相等 | 比值 $1.0003\sim1.0023$（$\lVert P\rVert^2$ 截到 $3.9\times10^5$） | 命题 C4(c) 的恒等式 |
| [E] | $\varphi_N\bmod\pi$ 的八格频率 | $\frac18+O(M^{-1/2})$ | $M^{1/2}\max\lvert\text{频率}-\frac18\rvert=0.09,0.09,0.08$（$M=10^4,10^5,10^6$） | 引理 6.1 |
| [L] | 极限点链 $a_m=\alpha_m(\frac12)+(-1)^m\sqrt m$，$\lambda=0.3$（$C_\pi^2=1>2\pi\lambda^2$）的 $\lvert g_n-g_{2n}\rvert$ | 趋于 $0$ | $10^{-14}\sim3\times10^{-12}$，处于双精度舍入水平，即截断值从 $n=500$ 起已在数值上收敛（完整复核以 60 位精度测得 $\lvert g_{500}-g_{1000}\rvert\approx1.6\times10^{-38}$，复核报告 §3.11） | 命题 D 的阳性对照 |

## 10. 障碍记录（替代路线库 §8 模板）

- **原目标及精确量词。** UNVER-C-PROLATE-REALIZATION 子问题 (iii)：对有限 $\mathcal P$、$\sigma>0$ 与选定的自伴实现，原截断 $E_NWE_N$ 的强预解收敛与余项（主计划 O4：定义压缩预解的嵌入，证明强预解收敛及余项，或严格证明原截断不收敛）。本子命题是 $\mathcal P=\varnothing$ 的部分。
- **断点位置与目前最强的严格结论。** 无条件（$\mathcal P=\varnothing$，一切 $\sigma>0$、$\lambda>0$）：定理 A（任意实末端条件的截断 HS 渐近等于参数 $\Theta_{n+1}+\alpha_n+\frac\pi2$ 的延拓，余项 $O(n^{-1/4})$）；定理 B（原截断渐近于 $T^{\rm can}_{(\varphi_N,\varphi_N)}$，余项阶 $N^{-1/4}$ 且不可改进；子列极限集恰为对角族；原序列不强、不弱收敛，算子范数振荡 $1/|\mathrm{Im}\,z|$）；命题 C1–C4（κ-匹配与两链选长收敛到 $T_{sa}$；朴素截断与原截断不同族；Cesàro 平均收敛到非预解的 $\bar R$）。条件：推论 B′(ii)（以猜想 6.2 为条件，$T_{sa}$ 为原截断的子列极限）；命题 C3 关于 $T_{sa}$ 的末句（以猜想 6.2 为条件）；推论 D1、D2（实际 $\mathcal P\ne\varnothing$）。断点：两链规范参数相等（猜想 6.2 的一部分）；一般参数的输入与指定实现。
- **障碍类型及证据强度。** 严格：定理 A、B，命题 C1–C4（C3 关于 $T_{sa}$ 的末句除外）、D。条件：推论 B′(ii)、命题 C3 关于 $T_{sa}$ 的末句、§7 的子列部分、推论 D1、D2。数值：猜想 6.2 的两链等值（§9 [T]：两链均为 $1.570797$）。猜测：无。
- **路线 audit_one（Green 核加边界数据，选择，已完成）。** 关键引理：引理 3.2–3.4、定理 A；输入：O3B 定理 C、引理 3.4、命题 D1、定理 D2，O2 引理 7.1；损失：带速率只在显式图卡（阿基米德链）上，一般类 (L) 只有 $o(1)$；是否换对象：否（原截断 $E_NWE_N$）；已检验到哪步：全部完成，经完整复核（PASS）与最终增量复核（PASS）；下一步：一般类 (L) 的定量图卡与两链相位关系。
- **路线 audit_two（Weyl 函数，已完成）。** 关键引理：引理 3.4(e)(f)；输入：$p\times q=1/w_*$、Green 恒等式、Plücker 恒等式；损失：单个矩阵元的振荡幅度可以很小（注 5.2），需配合算子范数陈述；是否换对象：否；已检验到哪步：完成；下一步：无。
- **路线 audit_eight（核上的强图收敛，只在极限点情形）。** 关键引理：命题 D；输入：本质自伴性；损失：无余项速率；是否换对象：否；已检验到哪步：完成（实际链以 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ 为条件，$(\mathrm S_{\mathcal P,\sigma})$ 即足够）；下一步：在极限点区域给余项（需要 Weyl 点逼近的定量控制）。
- **路线（猜想 6.2 的两链等值）。** 关键引理：$\kappa_m$ 作为单个指标 $m$ 的序列具有 $m^{-3/4}\mathrm{Re}(Ce^{i\sqrt{\kappa m/2}})+o(m^{-3/4})$ 型渐近即可推出两链规范参数相等（两链的 $\sqrt{\kappa(2j+r)/2}=\sqrt{\kappa j}+O(j^{-1/2})$）；输入：Laguerre／Hermite 函数在固定点的渐近（经典，需入单或自证），或母函数鞍点分析（O3B 处置 §5 的候选 (e)）；损失：只对阿基米德链；是否换对象：否；已检验到哪步：数值；下一步：即下一项研究候选 (e)。
- **排除路线。** audit_four（型方法）：截断型的边界项无界（A-TAIL-FLOOR），型不给预解极限；audit_five（经典截断理论）：不在清单；audit_six（ODE 侧直接比较）：经 $V$ 与本文件等价，无额外误差控制；audit_seven（Friedrichs）：$T_0$ 上下都无界。
- **本次记录选择继续的路线与依据。** audit_one 加 audit_two：对阿基米德（极限圆）链只有这两种机制适用（理由见 §2 表后），audit_one 给出带余项的渐近等价，audit_two 给出不收敛与平均的精确形式；audit_eight 只在极限点区域适用，用于 §8 的命题 D。合起来回答了 O4 在阿基米德部分的原问题（严格否定加精确描述），并把一般参数的缺口精确化。
- **本次记录实际完成的证明及其文件位置。** 本文件 §3–§8。
- **尚未解决的最小断点。** (1) 两链规范参数相等（推论 B′ 的条件，属猜想 6.2）；(2) 一般 $(\mathcal P,\sigma)$ 的输入与指定实现；(3) 类 (L) 的定量余项与两链相位关系；(4) 极限点区域的余项速率；(5) 全 $L^2$ 的截断。
- **登记事项（Z1）。** 定理 B 拟作为 S-FINITESECTION-FLOW（`NUM`）的严格对应，并在 S-CONST-WSA 的结论句旁注明偶扇区的严格不收敛；推论 B′(ii) 以猜想 6.2 为条件。本次记录不执行 Z1。
- **原目标是否结清。** 否。O4 记为 `partially_proved`（阿基米德部分的原截断行为严格判定为不收敛）；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。
- **建议下一项研究任务。** 按用户决定，下一项研究回到 O3，执行 O3 第二轮处置 §5 的提示词（候选 (e) 猜想 6.2；按本文件处置 §5 作三处最小更新）。若证得两链规范参数相等，则「$T_{sa}$ 是原截断某个子列的极限」（推论 B′(i) 的成立部分）成为无条件结论；若进一步证得 $\sigma=\frac12$ 时两链都为 $\frac\pi2$，推论 B′(ii)（沿 $N_k=\lceil2k^2\pi^2/\kappa\rceil$）也成为无条件结论。

## 11. 独立复核及处置

- 完整独立对抗复核：[原报告](../reviews/o4-arch-adversarial-review.md)（sha256 0ff0d42cc762b9e14afaef70448cabaad2d97f24844464e95177075e54733a28），PASS；BLOCKER 0／MAJOR 0／MINOR 8（O4R-01–O4R-08）＋可选 1（O4R-09），均已文字处置，逐条见[处置](../reviews/o4-arch-review-disposition.md) §2。已证结论无一削弱，未加入未证断言；陈述层面的改动为：定理 B(ii) 的加强（O4R-09(1)，证明原已对 $\vartheta$ 一致）、C2 括注的改正（O4R-01）、C3 新增的无条件等价式（O4R-05）、引理 6.1 的 Banach 假设（O4R-03）与推论 D1 的弱形式假设（O4R-07(4)）。
- 被审冻结稿：`route-c/evidence/route-c-o4-arch-audited-draft.md`（sha256 92ec14942b5a0901838031cb67b31a81dd0a9f88c8b527be3657b7854c2f7797）。第一位复核实例在写出报告前因容器重启终止，复核由一位新实例在专属只读副本上完成（处置 §1）。
- 最终独立增量复核：[原报告](../reviews/o4-arch-incremental-review.md)（sha256 9716ad994a5a3f1d73e865cdf9b24e06bb044498a9b50f8c06676bbde645dbe3），PASS；BLOCKER 0／MAJOR 0／MINOR 6（O4I-01–O4I-06）＋可选 2（O4I-07、O4I-08）＋信息 3（O4I-09–O4I-11），均已文字处置（处置 §4.1）；复核人认为不需要再做增量复核。
