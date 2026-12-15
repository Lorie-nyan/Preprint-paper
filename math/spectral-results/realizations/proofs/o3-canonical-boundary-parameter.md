# O3（续三）：阿基米德 σ 链的规范边界参数——猜想 6.2 的证明与 Prüfer 相位的对应

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 1，均已文字处置，见 §11）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 3＋可选 2＋信息 3，均已文字处置，见 §11）。

本地子命题 O3-CANONICAL-BOUNDARY-PARAMETER。正式基线 audit_twenty_seven。本文件处理 O3 的候选 (e)（规范边界参数）：在 $\mathcal P=\varnothing$ 的阿基米德 σ 链上证明 O3 第二个子命题（[route-c-o3-lc-boundary-data.md](o3-lc-boundary-data.md)，下称 O3B）的猜想 6.2，把指定实现 $T_{sa}(\sigma)$ 的边界条件写成显式形式，并严格给出规范相位与 A-CHAIN-BOUNDARY-PHASE 所用 Prüfer 相位的对应。范围：$\mathcal P=\varnothing$，一切 $\sigma>0$、$\lambda>0$，两条链 $r\in\{0,1\}$。不处理候选 (M1)、(b′)、(d)，不开展 O4 的后续子命题，不执行 Z1。复用本地已审成果 O3B、O4（[route-c-o4-archimedean-finite-sections.md](o4-archimedean-finite-sections.md)）、O3U（[route-c-o3-unified-chain-averaging.md](o3-unified-chain-averaging.md)）、O1（[route-c-o1-archimedean-sequence-dictionary.md](o1-archimedean-sequence-dictionary.md)），逐处标出，不重证；T1–T11、V1–V3、J1–J3 不涉及。所用的两条经典渐近（Laguerre 多项式在固定点的 Fejér 型渐近、Bessel 函数在无穷远的渐近）不在 91-SOURCES 清单中，本文件 §5 自证所需部分，只用背景分析（§1.4 末行）。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

记号约定：「O3B (k)」「O3B 定理 C」等指 O3B 的式与命题；「O4 引理 3.3」「O3U 引理 3.2」「O1 (8)」同理；本文件自己的式号不加前缀。后续文件可称本文件为 O3C。

## 0. 结论一览（准确量词）

**全文设定 (A).** $\mathcal P=\varnothing$，$\sigma>0$，$\lambda>0$，$a=\alpha(\sigma)$，即 $a_m=\sqrt{(m+1)(m+\sigma)}$（C-ARCH-JACOBI）；$\kappa:=16\pi\lambda^2$，$Y:=2\pi\lambda^2$，$w_*=2\sqrt\kappa=8\lambda\sqrt\pi$。链 $r\in\{0,1\}$ 的系数 $A_j$、$B_j$、链方程、$\mathfrak W_n$、$P(z)$ 如 O3B §0（正规范）。规范相位 $\Theta^{\rm can}_n:=\sqrt{\kappa n}=4\lambda\sqrt{\pi n}$（O3B 命题 D3(d)），相应的边界值记作 $(\mathcal A^{\rm can},\mathcal B^{\rm can})$；$\psi^{\rm can}_\theta$ 为 $z=0$ 处满足 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(\psi^{\rm can}_\theta)=(\cos\theta,\sin\theta)$ 的实解。$\mathfrak k^\sigma_m=\int_0^\lambda\varphi^\sigma_m(x)x^{2\sigma-1}dx$、$\mathfrak k^{\sigma,(r)}_j=\mathfrak k^\sigma_{2j+r}$ 与 $T_{sa}(\sigma)$ 如 O3B 命题 F。记
$$\theta_\sigma:=\frac{(2\sigma+1)\pi}4,\qquad \rho_\sigma:=\frac{\pi^{-3/4}\lambda^{\sigma-1/2}}{2\sqrt2}.$$

1. **引理 3.1（边界值即渐近系数；本地新证）.** 对 O3B 的整个类 (L) 与任一渐近相位成立：任意序列满足精确插值恒等式 $u_{n+1}=\alpha_n(u)\psi^{\rm c}_{n+1}+\beta_n(u)\psi^{\rm s}_{n+1}$，其中 $\alpha_n=\mathfrak W_n(u,\psi^{\rm s})/w_*$，$\beta_n=-\mathfrak W_n(u,\psi^{\rm c})/w_*$。因此每个 $u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 满足 $u_n=n^{-3/4}(\mathcal A(u)\cos\Theta_n+\mathcal B(u)\sin\Theta_n)+o(n^{-3/4})$；反之，$\mathrm{Dom}\,\mathfrak J_{\max}$ 中向量的这种首项渐近唯一决定其边界值；并且 $\mathrm{Dom}\,\mathfrak J_0=\{u\in\mathrm{Dom}\,\mathfrak J_{\max}:u_n=o(n^{-3/4})\}$。O3B §6 所说的「差分控制」因此不需要。

2. **定理 A（$\mathfrak k^\sigma_m$ 的渐近；本地新证）.** 在 (A) 下，$m\to\infty$ 时
$$\mathfrak k^\sigma_m=(2\pi)^{-3/4}\lambda^{\sigma-1/2}m^{-3/4}\Bigl[\cos\bigl(\sqrt{8\pi\lambda^2m}-\theta_\sigma\bigr)+o(1)\Bigr].$$
证明经三步：$H_\sigma$ 的本征方程把 $\mathfrak k^\sigma_m$ 化为端点 $x=\lambda$ 处的导数值（引理 4.1、4.2）；Laguerre 多项式在固定点 $Y$ 的 Fejér 型渐近（命题 5.5）；后者由 Bessel 积分表示与 Gamma 分布的集中性自证（§5）。

3. **定理 B（猜想 6.2 成立）.** 对一切 $\sigma>0$、$\lambda>0$、$r\in\{0,1\}$，
$$(\mathcal A^{\rm can},\mathcal B^{\rm can})(\mathfrak k^{\sigma,(r)})=\rho_\sigma(\cos\theta_\sigma,\sin\theta_\sigma).$$
因此 $T_{sa}(\sigma)$ 的两链规范参数都等于 $\theta_\sigma\pmod\pi$。$\sigma=\frac12$ 时，O1 边界向量的规范边界值为 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(\kappa^{(r)})=(-1)^r(0,\pi^{-3/4}/2)$；CM22 的 $W_{sa}$（偶部 $T_{sa}$）两链规范参数都等于 $\frac\pi2$，即「纯正弦」。

4. **推论 C（指定实现的显式边界条件）.** $\mathrm{Dom}\,T^{(r)}_{sa}(\sigma)$ 有三种等价描述：
   - $\{u\in\mathrm{Dom}\,\mathfrak J_{\max}:\exists\zeta\in\mathbb C,\ u_n=\zeta n^{-3/4}\cos(\sqrt{\kappa n}-\theta_\sigma)+o(n^{-3/4})\}$；
   - $\{u\in\mathrm{Dom}\,\mathfrak J_{\max}:\lim_n\mathfrak W_n(u,\psi^{\rm can}_{\theta_\sigma})=0\}$；
   - $\{u\in\mathrm{Dom}\,\mathfrak J_{\max}:\lim_n\mathfrak W_n(u,\mathfrak k^{\sigma,(r)})=0\}$。

   在 O3B 定理 D2 的 $U(2)$ 参数化（规范图卡）中，$T_{sa}(\sigma)$ 对应 $\mathsf U=-e^{2i\theta_\sigma}I_2=-ie^{i\sigma\pi}I_2$；$\sigma=\frac12$ 时 $\mathsf U=I_2$，即两链都有 $\mathcal A^{\rm can}=0$。$\mu$ 是链 $r$ 上的本征值，当且仅当 $P^{(r)}(\mu)_n=\rho n^{-3/4}\cos(\sqrt{\kappa n}-\theta_\sigma)+o(n^{-3/4})$（$\rho\in\mathbb R\setminus\{0\}$）；$\sigma=\frac12$ 时右端为 $\rho n^{-3/4}\sin(4\lambda\sqrt{\pi n})$。

5. **推论 D（与 O4 的接口；不是新的 O4 子命题）.** O4 中原以猜想 6.2 为条件的三处结论现在无条件成立：
   - 推论 B′(i) 的「成立」部分与 B′(ii)：$T_{sa}$ 是原截断沿 $N_k=\lceil2k^2\pi^2/\kappa\rceil$ 的 HS 预解极限，余项 $O(N_k^{-1/4})$；
   - 命题 C3 的末句：$T_{sa}$ 不在朴素截断族中；
   - §7 的子列部分：一般 $\sigma>0$ 时，$T_{sa}(\sigma)$ 恰为 $\sqrt{\kappa N_k/2}\to(2\sigma-1)\pi/4\pmod\pi$ 的子列的极限。

   O4 本身的文件与台账条目不改动。

6. **命题 E（规范相位与 Prüfer 相位；本地新证）.** 对实 $\mu$ 处的非零实解 $u$（如 $P^{(r)}(\mu)$），按 A-PR-ARCHIMEDEAN 命题 3 的三点精确反解定义 $\rho_M$、$\Psi_M$，则
$$M^{3/4}\rho_M=\rho_u+O(M^{-1/2}),\qquad \Psi_M\equiv\sqrt{\kappa M}-\theta_u+O(M^{-1/2})\pmod{2\pi},$$
其中 $\rho_u(\cos\theta_u,\sin\theta_u)=(\mathcal A^{\rm can},\mathcal B^{\rm can})(u)$。两种相位规范由此等同，符号法则为 $\Theta(\mu)\equiv-\theta^{\rm can}(\mu)\pmod\pi$（O3B 曾把它作为约定记录，未证）。由此得到：
   - A-CHAIN-BOUNDARY-PHASE 观察 5 的量子化条件 $\Theta\equiv\frac\pi2\pmod\pi$（双向、两链、一切 $\lambda>0$）成为定理；
   - 其前提中的形状 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+O(M^{-1/2})$ 对精确反解相位成立，不需 UNVER-DISCRETE-WKB-ERROR。

   仍未证：推论 4.1 的细形式 $c_{1/2}M^{-1/2}+O(M^{-3/2})$、$c_{1/2}(\mu)$ 的值与观察 6 的 Richardson 加速。UNVER-DISCRETE-WKB-ERROR 因此缩小而未结清。

7. **断点.** $\mathcal P\ne\varnothing$ 的选择（O3B §8.2 的 (M1)–(M4)）与 $\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的刻画都不受本文件影响。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

**文献定位.** 「本地新证」指本文件给出的完整证明，不主张文献优先权（对外写「据我们所知」）。§5 的内容是经典的：Fejér 公式、Bessel 函数在无穷远的渐近、Wendel 不等式（查找线索：Szegő《Orthogonal Polynomials》定理 8.22.2、Watson《Treatise on the Theory of Bessel Functions》§7.21，均未经直读核对）。它们不在 91-SOURCES 清单中，本文件不以其为输入，而是自证所需的 $o(1)$ 形式。

## 1. 对象、覆盖与输入

### 1.1 对象

设定 (A) 是 O3B 的类 (L) 中 $C_\pi=0$、$k_\infty=1$ 的阿基米德成员（O3U 推论 7.1）。链 $r$：$m_j=2j+r$，$A_j=a_{m_j}a_{m_j+1}>0$，$B_j=\rho^2m_j+c-a^2_{m_j}-a^2_{m_j-1}$（$\rho^2=8\pi\lambda^2$，$c=2\pi\lambda^2-\frac14$，$a_{-1}:=0$），链方程 $A_{j-1}u_{j-1}+B_ju_j+A_ju_{j+1}=zu_j$（$j\ge1$），$\mathfrak J=\mathfrak J^{(r)}$。记号如下：
- $\mathfrak W_n(u,v):=A_n(u_nv_{n+1}-u_{n+1}v_n)$；
- $y_j(u):=A_j(u_{j+1}-u_j)$，$s_j:=2\sqrt\kappa\,j^{3/2}$，$W_j(u):=(u_j,\ y_{j-1}(u)/s_{j-1})^{\mathsf T}$（O3B §3.1）；
- $Q_j:=B_j+A_j+A_{j-1}$，于是 $(\mathfrak Ju)_j=A_j(u_{j+1}-u_j)-A_{j-1}(u_j-u_{j-1})+Q_ju_j$（O2 (6)）。

**边界值.**
- *显式图卡。* 取 O3B 引理 3.4 的显式图卡（$\mathcal K_j=I$，门槛 $j_*$），其相位 $\Theta_n=\Theta^{(r)}_n=\sqrt{\kappa n}+\Theta^{(r)}_\infty+O(n^{-1/2})$（O3B (7)），边界值记为 $(\mathcal A,\mathcal B)$，即 O3B (8)；与 O4 一致，$\beta(u):=(\mathcal A(u),\mathcal B(u))^{\mathsf T}$。
- *规范相位。* $\Theta^{\rm can}$ 是渐近相位（O3B 命题 D3(d)），按 O3B 命题 D3(c) 以它代替图卡相位，相应的边界值、参数与 $z=0$ 参照解记作 $(\mathcal A^{\rm can},\mathcal B^{\rm can})$、$\theta^{\rm can}$、$\psi^{\rm c,can}$、$\psi^{\rm s,can}$，并记 $\psi^{\rm can}_\theta:=\cos\theta\,\psi^{\rm c,can}+\sin\theta\,\psi^{\rm s,can}$。
- *两者的换算（O3B 命题 D3(a)(c)(d)）。*
  - $(\mathcal A^{\rm can},\mathcal B^{\rm can})=R_{-\Theta_\infty}(\mathcal A,\mathcal B)$，其中 $R_t$ 为转角 $t$ 的旋转，故方向角满足「规范 $=$ 图卡 $-\Theta_\infty$」，模相同；
  - $T^{(r)}_\theta[\text{图卡}]=T^{(r),\rm can}_{\theta-\Theta_\infty}$，且 $\mathrm{Dom}\,T^{(r),\rm can}_\vartheta=\{u:\mathcal A^{\rm can}(u)\sin\vartheta=\mathcal B^{\rm can}(u)\cos\vartheta\}=\{u:[u,\psi^{\rm can}_\vartheta]=0\}$（O3B (11)，$[u,v]:=\lim_n\mathfrak W_n(u,v)$）；
  - $T^{\rm can}_{(\vartheta_0,\vartheta_1)}:=U^*(T^{(0),\rm can}_{\vartheta_0}\oplus T^{(1),\rm can}_{\vartheta_1})U$（O4 §1.1）。

**边界向量与指定实现.**
- $\varphi^\sigma_m(x)=c_mL^{(\sigma-1)}_m(2\pi x^2)e^{-\pi x^2}$，$c_m=(4\pi(2\pi)^{\sigma-1}m!/\Gamma(m+\sigma))^{1/2}$，构成 $\mathfrak h_\sigma=L^2((0,\infty),x^{2\sigma-1}dx)$ 的规范正交基（O3B 引理 7.1(c)），并满足 $H_\sigma\varphi^\sigma_m=E_m\varphi^\sigma_m$，$E_m:=4\pi(2m+\sigma)$，$H_\sigma=-x^{1-2\sigma}\partial_x(x^{2\sigma-1}\partial_x)+4\pi^2x^2$（O3B 引理 7.1(d)）。
- $\mathfrak k^\sigma_m=\int_0^\lambda\varphi^\sigma_mx^{2\sigma-1}dx$，$\mathfrak k^{\sigma,(r)}_j=\mathfrak k^\sigma_{2j+r}$，$b_\sigma=V_\sigma^*\mathbf 1_{(0,\lambda]}$，$b^{(r)}_\sigma=i^r\mathfrak k^{\sigma,(r)}$（O3B (15)）。由 O3B 命题 F(a) 与 O3B §1.1 的分链（$T_{\max}=(T^0)^*\oplus(T^1)^*$，$U_r$ 把 $\mathrm{Dom}(T^r)^*$ 映到 $\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$），$\mathfrak k^{\sigma,(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$。
- $T_{sa}(\sigma)=T_{[b_\sigma]}$ 的链 $r$ 参数为 $(\mathcal A,\mathcal B)(\mathfrak k^{\sigma,(r)})$ 的方向角（O3B 命题 F(c)；在任一渐近相位下读数，O3B 命题 D3(c)）。$T_{sa}(\frac12)$ 即 O1 的 $T_{sa}=V^*W^+_{sa}V$（O3B 命题 F(d)）。
- $\sigma=\frac12$ 时 $\mathfrak k^{1/2}_m=(-1)^m\kappa_m/\sqrt2$（由 O3B (15) 与 O3B 命题 F(d) 的 $b_{1/2}=b/\sqrt2$、O1 (8) 的 $b_m=(-i)^m\kappa_m$），故 O3B 定理 E 的 $\kappa^{(r)}_j=\kappa_{2j+r}$ 满足
$$\kappa^{(r)}=(-1)^r\sqrt2\,\mathfrak k^{1/2,(r)} .$$

**特殊函数.** Laguerre 多项式 $L^{(\alpha)}_n$ 由母函数 O3B (12) 定义（$\alpha>-1$）。对 $\alpha>-\frac12$、$w>0$，令
$$J_\alpha(w):=\sum_{k\ge0}\frac{(-1)^k(w/2)^{2k+\alpha}}{k!\,\Gamma(k+\alpha+1)}=(w/2)^\alpha j_\alpha(w),$$
其中 $j_\alpha$ 见 O3B §7.2。

主计划 O3 的要求：「一般有限素数集、$\sigma>0$ 的亏指数及自伴延拓选择——完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果。双向无界时不擅用 Friedrichs 延拓。」本文件是其中 $\mathcal P=\varnothing$ 的延拓数据部分：使 O3B 已给出的选择 $T_{sa}(\sigma)$ 的边界数据显式化。

### 1.2 已覆盖与准确承载

- **O3B（本地 reviewed）.** 本文件用到下列内容，不重证：
  - (2)（$\Theta$、$\mathfrak p$、$\Phi$ 的定义）、定理 C（(3)(4)(5)）、引理 3.4（显式图卡与 (7)）；
  - 命题 D1（(8)；(i) 极限存在，(ii) 解属于 $\mathrm{Dom}\,\mathfrak J_{\max}$，(iii) 辛型，(iv) 核与满射）、定义 5.3（渐近相位）、定理 D2（(11)；(ii) $U(2)$ 参数化，(iii)(iv)）、命题 D3（(a)(c)(d)(e)）、引理 D4、定理 E；
  - 命题 F（(15)、(a)(c)(d)）、引理 7.1(a)(c)(d)、引理 7.2(a) 的证明（$j_\nu$ 的 Poisson 表示与 Beta 积分）、母函数 (12)。

  O3B 的猜想 6.2（`NUM`）是本文件的证明目标，不作输入；O3B (16) 与注 7.4 只进入 §9 的数值。
- **O4（本地 reviewed）.** 引理 3.3（显式图卡下带速率的渐近，O4 (2)）只用于命题 E。定理 B、推论 B′、命题 C3、§7 只用于推论 D，后者把其中以猜想 6.2 为条件的部分换成本文件的定理 B。O4 的文件与台账条目不改动。
- **O3U（本地 reviewed）.** 引理 3.2(c)：$Q_j=\kappa j+q_0+\mathcal S^{-1}_\infty$，$A_j=4j^2(1+\mathcal S^{-1}_\infty)$，经 O3B 引理 3.4 的证明引用；只用其推论 $Q_j=\kappa j+O(1)$、$A_j=4j^2(1+O(j^{-1}))$（命题 E）。
- **O1（本地 reviewed）.** $T_{sa}$、$b$、$\kappa_m$ 只经 O3B 定理 E 与命题 F(d) 进入（定理 B(ii)、推论 C）。
- **C-ARCH-JACOBI（THM）.** $a_m^2=(m+1)(m+\sigma)$。
- **CLASSIC-JacobiDeficiency（经典清单）.** 每链亏指数 $(1,1)$（经 O3B、O3U、O2）。
- **A-PR-ARCHIMEDEAN（THM）.** 命题 3 的离散 WKB 量 $\cos\theta_m=(\mu-B_m)/(2\sqrt{A_mA_{m-1}})$ 与三点精确反解：
$$\rho\cos\Psi=u_m,\qquad \rho\sin\Psi=(u_m\cos\theta_m-u_{m+1})/\sin\theta_m .$$
  该记录的 ref 文件 route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md §3 说明：其三项递推为 $A_{m-1}u_{m-1}+B_mu_m+A_mu_{m+1}=\mu u_m$（取 $u_m\mapsto(-1)^mu_m$ 把负非对角化为正，即 O3B 的正规范）；其 $A_m$、$B_m$ 与 (A) 中 $\sigma=\frac12$、$r=0$ 的链写法不同，代入后逐项相等（含第 $0$ 行）。命题 E 把这些式子作为定义套用于一切 $\sigma>0$ 与两条链，只用其定义，不用其证明内容。
- **A-CHAIN-BOUNDARY-PHASE（`NUM`）.** 断言如下：
  - 观察 5（偶链）：式子写作单向的 $\mu\in{\rm Sp}\Rightarrow\Theta(\mu)\equiv\frac\pi2\pmod\pi$，记录的 name 则称 CM22 延拓「就是」这一量子化条件；三个本征值处的读数与 $\frac\pi2$ 的差 $\le2.4\times10^{-4}$，非本征值 $\mu=-500$、$-1000$ 给 $0.2580$、$0.5098$（判据有区分力）；
  - 观察 6：两级 Richardson 加速；
  - hyp：形状 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+O(M^{-1/2})$，取自 A-PR-ARCHIMEDEAN-WKB 推论 4.1（`THM-COND`）；
  - note：证明需要「CM22 延拓的极限圆边界型在链的 Prüfer 相位中的表达」加 UNVER-DISCRETE-WKB-ERROR；
  - ⚠️ 2026-09-14：量子化条件是对多项式解的 Prüfer 相位 $\Psi_M$ 说的；$\sum_m\theta_m$ 与 $\Psi_M$ 相差常数（实测 $-16.4326$），Floquet 块转角之和又相差另一个常数，「任何替代量都必须重新定标，照搬 $\pi/2$ 会得到无意义的判据」。
- **A-PR-ARCHIMEDEAN-WKB（`THM-COND`）、UNVER-DISCRETE-WKB-ERROR（`OPEN`）.** 前者给推论 4.1 的形状 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta+c_{1/2}M^{-1/2}+O(M^{-3/2})$ 与推论 4.2 的振幅。后者缺两项：(a) $u_m$ 相对 WKB 解的误差阶；(b) $c_{1/2}(\mu)$ 的解析值（实测 $-11.60$）。
- **A-CM22-EIGVEC-IS-POLYSOL（THM，note 含 `NUM`）.** $W_{sa}$ 的本征向量逐链为多项式解；$\lambda=\sqrt2$ 的偶链本征值 $-39.383383$、$-152.570089$、$-278.402747$（`NUM`，只进 §9）。
- **只经 O1 进入的输入.** CM22-T1.6、CM22-L1.1、CM22-L1.3、CLASSIC-HermiteOscillator。S-HERMITE-DEFICIENCY（THM）concl (c) 只作相容性对照。
- **不进入证明.** CLASSIC-MeixnerPollaczek 是 Laguerre 公式的出处（本文件由 O3B (12) 推出）。A-CHAIN-IS-CCM24-27 只出现在 §10 的 (M1)。UNVER-C-PROLATE-REALIZATION（`OPEN`）是原目标；04-ROUTE-C 第 384 行：不预设辅助 $\sigma$ 变形具有 adelic 实现。

### 1.3 本文件证明什么、不证明什么

**证明：**
- 引理 3.1（对整个类 (L)）；
- 引理 4.1、4.2，引理 5.1–5.4，命题 5.5；
- 定理 A、定理 B（即 O3B 猜想 6.2 的全部内容）、推论 C、推论 D（O4 中已审条件式的直接推论）、命题 E。

**不证明：**
- $\mathcal P\ne\varnothing$ 的延拓选择；$\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的任何刻画；
- $\Psi_M$ 的 $M^{-1/2}$ 展开与 $c_{1/2}(\mu)$；精确反解相位的实数提升（含 A-CHAIN-BOUNDARY-PHASE 的「相邻 $\Theta$ 之差 $=\mp\pi$」）；
- 候选 (M1)、(b′)、(d)；O4 的后续子命题；Z1。

数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它。

| 记录或成果 | 状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| O3B (2)、定理 C、引理 3.4、命题 D1、定义 5.3、定理 D2、命题 D3、引理 D4、定理 E、命题 F、引理 7.1(a)(c)(d)、引理 7.2(a) 的证明、(12) | 本地 reviewed | proofs/route-c-o3-lc-boundary-data.md | 边界值理论、规范相位、$\mathfrak k^\sigma$ 的定义与 $\mathrm{Dom}\,T_{\max}$ 归属、Laguerre 字典、$j_\nu$ 的 Poisson 表示 | 是 |
| O4 引理 3.3 | 本地 reviewed | proofs/route-c-o4-archimedean-finite-sections.md §3 | 显式图卡下 $W_j(u)$ 的 $O(j^{-5/4})$ 余项 | 是（命题 E） |
| O4 定理 B、推论 B′、命题 C3、§7 | 本地 reviewed | 同上 §5–§7 | 条件式的接口 | 是（只在推论 D） |
| O3U 引理 3.2(c)（经 O3B 引理 3.4 的证明） | 本地 reviewed | proofs/route-c-o3-unified-chain-averaging.md | $Q_j=\kappa j+O(1)$、$A_j=4j^2(1+O(j^{-1}))$ | 是（命题 E） |
| O1 定理 C、(8)（经 O3B 定理 E、命题 F(d)） | 本地 reviewed | proofs/route-c-o1-archimedean-sequence-dictionary.md | $T_{sa}$、$\kappa_m$ | 是（定理 B(ii)、推论 C，经 O3B） |
| C-ARCH-JACOBI | THM | [Gamma／Jacobi 输入](../inputs/classical-inputs.md) §2（`C-ARCH-JACOBI`） | $a_m^2=(m+1)(m+\sigma)$ | 是 |
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md（Akhiezer 第 1、4 章；Schmüdgen 第 6 章） | 每链亏指数 $(1,1)$ | 是（经 O3B） |
| A-PR-ARCHIMEDEAN | THM | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md 命题 3、§3 开头 | $\cos\theta_m$ 与三点精确反解的定义；正规范 | 定义（命题 E 的比较对象；不用其证明内容） |
| A-CHAIN-BOUNDARY-PHASE（含 ⚠️ 2026-09-14） | `NUM` | 同上 观察 5、6 | 量子化条件、形状假设、定标警示 | 否（命题 E 与注 8.1 使其严格化） |
| A-PR-ARCHIMEDEAN-WKB、UNVER-DISCRETE-WKB-ERROR | `THM-COND`、`OPEN` | 同上 推论 4.1、4.2，H5，观察 6 | 推论 4.1 的形状与 $c_{1/2}$ | 否（注 8.1） |
| A-CM22-EIGVEC-IS-POLYSOL | THM（note 含 `NUM`） | route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 5.2、Prop 5.4、5.5 | 多项式解；三个偶链本征值（`NUM`） | 否（§9 [P]） |
| CM22-T1.6、CM22-L1.1、CM22-L1.3 | THM | cm22.txt:512–540、256–265、181–183 | 只经 O1 | 否（直接） |
| CLASSIC-HermiteOscillator | 经典清单 | 91-SOURCES.md（Folland 第 1 章；Stein–Shakarchi 第 5 章） | 只经 O1 | 否（直接） |
| S-HERMITE-DEFICIENCY | THM | shared/legacy/attempts/extension-flow.md Sec 3 | concl (c) | 否（相容性） |
| CLASSIC-MeixnerPollaczek | 经典清单 | 91-SOURCES.md（Szegő 第 V 章 §5.1） | Laguerre 公式的出处（本文件由 O3B (12) 推出） | 否 |
| A-CHAIN-IS-CCM24-27 | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | 只在 §10 的 (M1) | 否 |
| UNVER-C-PROLATE-REALIZATION | `OPEN` | route-c/legacy/attempts/variation/weight-variation.md §7；04-ROUTE-C.md §C.2、第 384 行 | 原目标 | 目标，不是输入 |
| Fejér 公式、Bessel 函数渐近、Wendel 不等式 | 经典，不在 91-SOURCES | — | 不以其为输入；§5 自证所需的 $o(1)$ 形式 | 否（由自证代替） |
| 背景：Gamma 函数（函数方程、$\Gamma(\frac12)=\sqrt\pi$、由 Hölder 不等式得到的对数凸性、Beta 积分（经 O3B 引理 7.2(a) 的证明）、$\mathrm{Re}\,p>0$ 时 $\int_0^\infty e^{-pt}t^{a-1}dt=\Gamma(a)p^{-a}$ 取主支）、Fubini–Tonelli、控制收敛、Riemann–Lebesgue 引理、Chebyshev 不等式、幂级数唯一性、Bernoulli 不等式、中值定理；$\sum_{k<n}k^{-1/2}=2\sqrt n+\zeta(\frac12)+O(n^{-1/2})$（只在注 8.1(c)） | 背景 | — | §4、§5、§8 | 是 |

## 2. 路线比较

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 结论／断点 |
|---|---|---|---|---|---|
| audit_one：边界值读数＋端点分部积分＋固定点 Laguerre 渐近（**选择**） | 引理 3.1 把规范边界值化为 $\mathfrak k$ 的首项渐近；$H_\sigma$ 的本征方程把 $\mathfrak k_m$ 化为端点值 $\varphi_m'(\lambda)$；Bessel 积分表示加 Gamma 分布集中给 Fejér 型渐近 | O3B 命题 D1、D3、F(a)、引理 7.1、7.2(a) 的证明、O3B (12)；背景 | $\mathfrak k^{\sigma,(r)}\in\mathrm{Dom}\,\mathfrak J_{\max}$（O3B 命题 F(a)） | 只得 $o(1)$ 误差（足够；数值上为 $O(m^{-1/2})$） | 定理 A、B，推论 C；无断点 |
| audit_two：母函数＋鞍点 | $\sum_m(\mathfrak k_m/c_m)t^m=(1-t)^{-\sigma}\int_0^\lambda e^{-\pi x^2(1+t)/(1-t)}x^{2\sigma-1}dx$，$t=1$ 为本性奇点，系数用 Perron 型鞍点 | O3B (12)；Perron／Wright 型系数渐近（不在 91-SOURCES，需自证） | 无 | 关于 $x$ 与 $t$ 的二元鞍点与端点 $x=\lambda$ 交缠，$c_m$ 另需 Gamma 比 | 未采用；本稿未给二元鞍点与端点的完整控制 |
| audit_three：O3B (16) 的分部求和＋固定点渐近 | 展开两项递推得交错和 $\sum_k(-1)^k(\cdots)\ell_{k-1}(Y)$，Abel 求和取尾部 | O3B (16)；Fejér 型渐近 | 无 | 交错尾和 $\approx\frac12f_m+O(\Delta f)$，需要 $\ell_k$ 的差分控制，$o(1)$ 误差不够 | 断点为带差分的 Fejér 公式；不选（audit_one 用分部积分绕开） |
| audit_four：Hankel 侧驻相 | $\mathfrak k_m=(-1)^m\langle\mathcal H_\sigma\beta_\sigma,\varphi_m\rangle_\sigma$，$\mathcal H_\sigma\beta_\sigma\propto\lambda^\sigma y^{-\sigma}J_\sigma(2\pi\lambda y)$ | O3B 引理 7.2(d)；Laguerre 函数在振荡区的一致渐近（Plancherel–Rotach 型，不在 91-SOURCES） | 紧支撑函数上 $V_\sigma\Gamma V_\sigma^*=\mathcal H_\sigma$ | 需一致渐近与两个振荡因子的驻相 | 是 O3B 猜想 6.2 中 $J_\sigma$ 相位启发的来源；不选 |
| audit_five：ODE 侧 $x=\lambda$ 的边界转移 | 以 $\log$ 型与正则型试验向量和 $b_\sigma$ 作 Green 配对（O3B 命题 F(b)），再求试验向量的规范边界值 | O3B 命题 F(b)、引理 7.3 | 公共核、分部积分 | 求试验向量的规范边界值是同类问题，需 $n\to\infty$ 与 $x=\lambda$ 之间的转移定理 | 归结为同类未解问题（需 $x=\lambda$ 与 $n\to\infty$ 之间的转移定理）；不选 |
| audit_six：直接 Wronski 量 | 用 $\mathfrak k$ 的渐近直接算 $\lim\mathfrak W_n(\mathfrak k,\psi^{\rm can})$ | $\mathfrak k$ 与 $\Delta\mathfrak k$ 的渐近 | — | $A_n\asymp n^2$ 放大差分误差，需 $\Delta\mathfrak k$ 精确到 $o(n^{-7/4})$ | 被引理 3.1 取代（O3B §6 设想的「差分控制」不需要） |
| audit_seven：Friedrichs | 半有界延拓 | — | — | $T_0$ 双向无界（O3B 命题 D3(e)） | 不适用，不使用 |

机制不同的适用路线有四条：实变量的分部积分加 Laplace 型集中（audit_one），复变量的母函数鞍点（audit_two），离散求和（audit_three），Hankel 侧驻相（audit_four）。audit_five 归结为同类未解的转移问题，audit_six 被引理 3.1 取代，audit_seven 不适用。audit_one 的优势有三：只需 $o(1)$ 误差；所需经典渐近可以自证；端点 $x=\lambda$ 直接给出 $J_\sigma$ 的相位 $\theta_\sigma$。

**命题 E 的路线.**
- P1：O4 引理 3.3 的带速率渐近加三点反解的初等代数（**选择**）。
- P2：A-PR-ARCHIMEDEAN-WKB 的离散 WKB 路线，以 UNVER-DISCRETE-WKB-ERROR 为前提；现在不需要它。$c_{1/2}$ 仍需 P2，或 P1 推进到高一阶。
- P3：用 $\sum\theta_m$ 或 Floquet 块转角作相位。二者一般不是所论解（多项式解 $P^{(r)}(\mu)$）的相位，与其 $\Psi_M$ 相差依赖求和起点的常数（⚠️ 2026-09-14；对 $\sum\theta_m$ 见注 8.1(c)），不用。

**Q 检验.**
- *对照组（Q-CONTROL）.*
  - [J]：$\alpha=\frac12$ 时 Bessel 渐近精确，误差为零，作阳性对照。
  - [A]：两条方法独立的数值路线互为对照，一条是与 $z=0$ 两解的 Wronski 量，一条是渐近形式的最小二乘拟合；二者共用由 O3B (16) 算出的同一组 $\mathfrak k$ 数据。数据独立的核对由完整复核以直接求积完成（复核报告 §4.3：不用 O3B (16) 与引理 4.1、4.2，十种情形完整向量误差 $\le2.3\times10^{-7}$）。$\sigma=\frac12$ 的结果与 O3B §9 [Q] 一致：$\sigma=\frac12$ 时模与 $\lambda$ 无关，O3B 在 $\lambda=\sqrt2$ 测得 $\kappa^{(r)}$ 的模 $0.211895$，本文件在 $\lambda=1$ 测得 $\mathfrak k^{1/2,(r)}$ 的模 $0.149829$，比为 $1.414246\approx\sqrt2$。
  - [P]：CM22 本征值为阳性对照，一般 $\mu$ 与 $\lambda=1$ 的各值为阴性对照（$-\theta^{\rm can}\bmod\pi\ne\frac\pi2$）。
  - [O]：一般 $N$ 为阴性对照。
- *独立性（Q-INDEP）.* 定理 A 只用 $\mathfrak k$ 的积分定义 O3B (15) 与 §4–§5 的分析，不用链递推、数值或本征值。引理 3.1 只用 O3B 的边界值理论。命题 E 只用 O3B、O4 的渐近与 A-PR-ARCHIMEDEAN 的定义。§9 只作核对。
- *循环性（Q-CIRCULAR）.* $T_{sa}(\sigma)$ 由显式向量 $b_\sigma$ 定义（O3B 命题 F），不由其参数定义；定理 B 计算的是一个事先给定的对象的参数。猜想 6.2 与任何 `NUM` 记录都不作前提。递推 O3B (16) 只在 §9 [K][A][O] 中用于数值，证明不用它。
- *等变性（Q-EQUIVARIANT）.*
  - $\Gamma$：两条链结论相同，链指标的平移 $\sqrt{\kappa(j+r/2)}=\sqrt{\kappa j}+O(j^{-1/2})$ 被 $o(1)$ 吸收。
  - $SO(2)$ 图卡变换：规范与图卡相差 $R_{\Theta_\infty}$（O3B 命题 D3）。定理 B 在规范相位下陈述，不依赖 $j_*$ 与链。
  - 复共轭与符号：$\mathfrak k$ 为实，参数模 $\pi$；命题 E 模 $2\pi$ 并跟踪符号。
  - $\lambda$ 标度：模 $\propto\lambda^{\sigma-1/2}$，相位 $\theta_\sigma$ 与 $\lambda$ 无关，[A] 在三个 $\lambda$ 下核对。

## 3. 边界值即渐近系数

**引理 3.1.** 设 (L)（O3B §0 全文设定；特别地 (A)），固定链 $r$ 与一个渐近相位 $\Theta$（O3B 定义 5.3；例如可容许图卡的相位，或 (A) 下的 $\Theta^{\rm can}$），$\psi^{\rm c}$、$\psi^{\rm s}$ 与 $(\mathcal A,\mathcal B)$ 如 O3B (8)（相对于 $\Theta$，O3B 命题 D3(c)）。

(a) 对任意复序列 $u$ 与一切 $n\ge0$，
$$u_{n+1}=\alpha_n(u)\,\psi^{\rm c}_{n+1}+\beta_n(u)\,\psi^{\rm s}_{n+1},\qquad \alpha_n(u):=\frac{\mathfrak W_n(u,\psi^{\rm s})}{w_*},\quad \beta_n(u):=-\frac{\mathfrak W_n(u,\psi^{\rm c})}{w_*}.\tag{1}$$

(b) 每个 $u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 满足
$$u_n=n^{-3/4}\bigl(\mathcal A(u)\cos\Theta_n+\mathcal B(u)\sin\Theta_n\bigr)+o(n^{-3/4}).\tag{2}$$

(c) 若 $u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 且对某个 $(a,b)\in\mathbb C^2$ 有 $u_n=n^{-3/4}(a\cos\Theta_n+b\sin\Theta_n)+o(n^{-3/4})$，则 $(a,b)=(\mathcal A(u),\mathcal B(u))$。

(d) $\mathrm{Dom}\,\mathfrak J_0=\{u\in\mathrm{Dom}\,\mathfrak J_{\max}:u_n=o(n^{-3/4})\}$。

*证明。* (a) 对同一 $z$ 处满足第 $j\ge1$ 行的两解 $f$、$g$，$n\ge1$ 时
$$\mathfrak W_n(f,g)-\mathfrak W_{n-1}(f,g)=f_n(A_ng_{n+1}+A_{n-1}g_{n-1})-g_n(A_nf_{n+1}+A_{n-1}f_{n-1})=f_n(z-B_n)g_n-g_n(z-B_n)f_n=0$$
（与 O3B 定理 C(b) 第 3 步同）。$\psi^{\rm c}$、$\psi^{\rm s}$ 是 $z=0$ 处这样的两解，故 $\mathfrak W_n(\psi^{\rm c},\psi^{\rm s})$ 对 $n\ge0$ 不变。由 O3B (4)（$z_1=z_2=0$），其极限为 $w_*(1\cdot1-0\cdot0)=w_*$。故 $\mathfrak W_n(\psi^{\rm c},\psi^{\rm s})=w_*$ 对一切 $n\ge0$ 成立。展开：
$$w_*\bigl(\alpha_n\psi^{\rm c}_{n+1}+\beta_n\psi^{\rm s}_{n+1}\bigr)=A_n\bigl[(u_n\psi^{\rm s}_{n+1}-u_{n+1}\psi^{\rm s}_n)\psi^{\rm c}_{n+1}-(u_n\psi^{\rm c}_{n+1}-u_{n+1}\psi^{\rm c}_n)\psi^{\rm s}_{n+1}\bigr]=u_{n+1}\,\mathfrak W_n(\psi^{\rm c},\psi^{\rm s})=w_*u_{n+1},$$
$u_n$ 的两项相消（§9 [S6]）。

(b) 由 O3B 命题 D1(i) 与 O3B (8)，$u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 时 $\alpha_n(u)\to\mathcal A(u)$、$\beta_n(u)\to\mathcal B(u)$。按定义 5.3 与 $(\mathcal A,\mathcal B)(\psi^{\rm c})=(1,0)$、$(\mathcal A,\mathcal B)(\psi^{\rm s})=(0,1)$，有 $\psi^{\rm c}_n=n^{-3/4}\cos\Theta_n+o(n^{-3/4})$、$\psi^{\rm s}_n=n^{-3/4}\sin\Theta_n+o(n^{-3/4})$，特别地 $|\psi^{\rm c}_n|+|\psi^{\rm s}_n|=O(n^{-3/4})$。由 (1)，
$$u_{n+1}-\mathcal A\psi^{\rm c}_{n+1}-\mathcal B\psi^{\rm s}_{n+1}=(\alpha_n-\mathcal A)\psi^{\rm c}_{n+1}+(\beta_n-\mathcal B)\psi^{\rm s}_{n+1}=o(1)\cdot O(n^{-3/4}),$$
故 $u_{n+1}=(n+1)^{-3/4}(\mathcal A\cos\Theta_{n+1}+\mathcal B\sin\Theta_{n+1})+o(n^{-3/4})$，即 (2)。

(c) 与 (2) 相减得 $(a-\mathcal A)\cos\Theta_n+(b-\mathcal B)\sin\Theta_n\to0$。$\Theta_n\to+\infty$ 且增量趋于 $0$，故每个 $\varphi\in\mathbb R$ 是 $\Theta_n\bmod2\pi$ 的极限点（O3B 定理 C(b) 第 4 步），于是 $(a-\mathcal A)\cos\varphi+(b-\mathcal B)\sin\varphi=0$ 对一切 $\varphi$ 成立，$a=\mathcal A$，$b=\mathcal B$。

(d) 若 $u\in\mathrm{Dom}\,\mathfrak J_0$，则 $(\mathcal A,\mathcal B)(u)=0$（O3B 命题 D1(iv)），由 (2) 得 $u_n=o(n^{-3/4})$。反之，由 (c)（$(a,b)=(0,0)$）得 $(\mathcal A,\mathcal B)(u)=0$，再由 O3B 命题 D1(iv) 得 $u\in\mathrm{Dom}\,\mathfrak J_0$。$\square$

**注 3.2（为何不需要差分控制）.** O3B 猜想 6.2 下的「证明所缺」写的是：要用 $\mathfrak W_n$ 读边界值，需要 $\mathfrak k^\sigma_m$ 带差分控制的渐近，因为 $\mathfrak W_n$ 中有 $A_n\asymp n^2$ 乘一个差分。引理 3.1 表明，对已知属于 $\mathrm{Dom}\,\mathfrak J_{\max}$ 的向量，只需首项渐近带 $o(n^{-3/4})$ 误差即可。差分方面的正则性由 $\mathfrak J u\in\ell^2$ 提供；对 $\mathfrak k^{\sigma,(r)}$，这正是 O3B 命题 F(a)。引理 3.1(b) 也可以读作 O3B 命题 D1(iv) 的分解 $\mathrm{Dom}\,\mathfrak J_{\max}=\mathrm{Dom}\,\mathfrak J_0\dotplus\mathrm{span}\{\psi^{\rm c},\psi^{\rm s}\}$ 的渐近形式，其中 $\mathrm{Dom}\,\mathfrak J_0$ 的向量是 $o(n^{-3/4})$ 的。

## 4. $\mathfrak k^\sigma_m$ 化为端点值

**引理 4.1（分部积分）.** 设 (A)。对一切 $m\ge0$，
$$\mathfrak k^\sigma_m=-\frac{\lambda^{2\sigma-1}(\varphi^\sigma_m)'(\lambda)}{E_m}+R_m,\qquad R_m:=\frac{4\pi^2}{E_m}\int_0^\lambda x^{2\sigma+1}\varphi^\sigma_m(x)\,dx,\qquad |R_m|\le\frac{\pi\lambda^{\sigma+2}}{(2m+\sigma)\sqrt{2\sigma+4}}.\tag{3}$$

*证明。* 记 $\varphi_m:=\varphi^\sigma_m$。由 O3B 引理 7.1(d)，$H_\sigma\varphi_m=E_m\varphi_m$ 在 $(0,\infty)$ 上逐点成立；乘以 $x^{2\sigma-1}$ 得
$$E_m\varphi_mx^{2\sigma-1}=-(x^{2\sigma-1}\varphi_m')'+4\pi^2x^{2\sigma+1}\varphi_m .$$
在 $[\epsilon,\lambda]$ 上积分后令 $\epsilon\to0$。$\varphi_m$ 是 $x^2$ 的多项式乘 $e^{-\pi x^2}$，故 $0$ 附近 $\varphi_m'(x)=O(x)$，$x^{2\sigma-1}\varphi_m'(x)=O(x^{2\sigma})\to0$（$\sigma>0$）；各被积函数在 $(0,\lambda]$ 上可积（$x^{2\sigma-1}$ 可积）。这就得到 (3) 的等式。界：在 $\mathfrak h_\sigma$ 中用 Cauchy–Schwarz 与 $\|\varphi_m\|_\sigma=1$（O3B 引理 7.1(c)），
$$\Bigl|\int_0^\lambda x^{2\sigma+1}\varphi_m\,dx\Bigr|=\bigl|\langle x^2\mathbf 1_{(0,\lambda]},\varphi_m\rangle_\sigma\bigr|\le\Bigl(\int_0^\lambda x^{2\sigma+3}dx\Bigr)^{1/2}=\frac{\lambda^{\sigma+2}}{\sqrt{2\sigma+4}},$$
再乘以 $4\pi^2/E_m=\pi/(2m+\sigma)$。$\square$

**引理 4.2（导数公式）.** 对 $\alpha>-1$ 与 $m\ge0$（$L_{-1}:=0$），
$$L^{(\alpha)}_m=L^{(\alpha+1)}_m-L^{(\alpha+1)}_{m-1},\qquad \bigl(L^{(\alpha)}_m\bigr)'=-L^{(\alpha+1)}_{m-1},\tag{4}$$
从而
$$(\varphi^\sigma_m)'(x)=-2\pi x\,c_me^{-\pi x^2}\bigl[L^{(\sigma)}_m+L^{(\sigma)}_{m-1}\bigr](2\pi x^2).\tag{5}$$

*证明。* 由 O3B 引理 7.1(a) 的显式式 $L^{(\alpha)}_m(u)=\sum_{k=0}^m\binom{m+\alpha}{m-k}\frac{(-u)^k}{k!}$（$\binom{m+\alpha}{m-k}=\frac{\Gamma(m+\alpha+1)}{\Gamma(m-k+1)\Gamma(k+\alpha+1)}$）比较系数。

第一式：$L^{(\alpha+1)}_m-L^{(\alpha+1)}_{m-1}$ 中 $(-u)^k/k!$ 的系数为 $\binom{m+\alpha+1}{m-k}-\binom{m+\alpha}{m-k-1}$。由 $\Gamma(x+1)=x\Gamma(x)$，
$$\binom{m+\alpha+1}{m-k}-\binom{m+\alpha}{m-k-1}=\frac{\Gamma(m+\alpha+1)}{\Gamma(m-k+1)\Gamma(k+\alpha+2)}\bigl[(m+\alpha+1)-(m-k)\bigr]=\binom{m+\alpha}{m-k}$$
（$k=m$ 时第二项为零，等式仍成立；$k+\alpha+1>0$）。

第二式：$\frac d{du}L^{(\alpha)}_m=-\sum_{k'=0}^{m-1}\binom{m+\alpha}{m-1-k'}\frac{(-u)^{k'}}{k'!}=-L^{(\alpha+1)}_{m-1}$。

二者也可由 O3B (12) 读出：$(1-t)G_{\alpha+1}=G_\alpha$，$\partial_uG_\alpha=-tG_{\alpha+1}$。（§9 [S1]。）

(5)：$\varphi_m(x)=c_mF(2\pi x^2)$，$F(u):=L^{(\sigma-1)}_m(u)e^{-u/2}$。由 (4)（$\alpha=\sigma-1>-1$），
$$F'(u)=e^{-u/2}\Bigl[-L^{(\sigma)}_{m-1}-\tfrac12\bigl(L^{(\sigma)}_m-L^{(\sigma)}_{m-1}\bigr)\Bigr]=-\tfrac12e^{-u/2}\bigl[L^{(\sigma)}_m+L^{(\sigma)}_{m-1}\bigr],$$
再乘以 $du/dx=4\pi x$（§9 [S2]）。$\square$

由 (3)(5)，记 $Y=2\pi\lambda^2$：
$$\mathfrak k^\sigma_m=\frac{\lambda^{2\sigma}c_me^{-Y/2}}{2(2m+\sigma)}\bigl[L^{(\sigma)}_m(Y)+L^{(\sigma)}_{m-1}(Y)\bigr]+R_m .\tag{6}$$
（§9 [B] 以求积核对 (3)、(6)。）

## 5. 经典渐近的自证

本节只用 §1.4 末行的背景。对数凸性指 $\log\Gamma$ 在 $(0,\infty)$ 上凸，即 $\Gamma((1-s)x+sy)\le\Gamma(x)^{1-s}\Gamma(y)^s$，由 Hölder 不等式施于 $\int t^{x-1}e^{-t}dt$ 得到。

**引理 5.1（Gamma 比值）.** (a)（Wendel）$x>0$，$0\le s\le1$ 时，$\bigl(\frac x{x+s}\bigr)^{1-s}\le\frac{\Gamma(x+s)}{x^s\Gamma(x)}\le1$。

(b) 对固定实数 $c,d$，$x\to+\infty$ 时 $\Gamma(x+c)/\Gamma(x+d)=x^{c-d}(1+O(x^{-1}))$。特别地 $c_m=(4\pi(2\pi)^{\sigma-1})^{1/2}m^{(1-\sigma)/2}(1+O(m^{-1}))$；对 $\alpha\ge0$，$\Gamma(n+\frac\alpha2+\frac34)/n!=n^{\alpha/2-1/4}(1+O(n^{-1}))$。

*证明。* (a) 由对数凸性，$\Gamma(x+s)=\Gamma((1-s)x+s(x+1))\le\Gamma(x)^{1-s}\Gamma(x+1)^s=x^s\Gamma(x)$。同理
$$\Gamma(x+1)=\Gamma\bigl(s(x+s)+(1-s)(x+s+1)\bigr)\le\Gamma(x+s)^s\Gamma(x+s+1)^{1-s}=(x+s)^{1-s}\Gamma(x+s),$$
故 $\Gamma(x+s)\ge x\Gamma(x)(x+s)^{s-1}$。

(b) 由 (a) 与 Bernoulli 不等式 $(1+y)^{-q}\ge1-qy$（$y\ge0$，$0\le q\le1$），$1\ge(1+s/x)^{-(1-s)}\ge1-\frac1{4x}$，故 $\Gamma(x+s)=x^s\Gamma(x)(1+O(x^{-1}))$ 对 $s\in[0,1]$ 一致。写 $c=k+s$（$k\in\mathbb Z$，$s\in[0,1)$），$x>|k|+1$ 时：
- $\Gamma(x+c)=(x+k)^s\Gamma(x+k)(1+O(x^{-1}))$；
- $\Gamma(x+k)=x^k\Gamma(x)(1+O(x^{-1}))$（有限个因子 $x+i=x(1+i/x)$ 之积或商）；
- $(x+k)^s=x^s(1+O(x^{-1}))$。

故 $\Gamma(x+c)=x^c\Gamma(x)(1+O(x^{-1}))$；$d$ 同理，相除即得。两个特例分别取 $(c,d)=(1,\sigma)$、$x=m$（$c_m^2=4\pi(2\pi)^{\sigma-1}\Gamma(m+1)/\Gamma(m+\sigma)$），与 $(c,d)=(\frac\alpha2+\frac34,1)$、$x=n$。（§9 [audit_four] 在网格上核对 (a)。）$\square$

**引理 5.2（Bessel 函数）.** 设 $\alpha>-\frac12$。

(a) $w>0$ 时 $J_\alpha(w)=\dfrac{(w/2)^\alpha}{\sqrt\pi\,\Gamma(\alpha+\frac12)}\displaystyle\int_{-1}^1(1-s^2)^{\alpha-1/2}\cos(ws)\,ds$；因而 $|J_\alpha(w)|\le(w/2)^\alpha/\Gamma(\alpha+1)$。

(b) $w\to+\infty$ 时 $J_\alpha(w)=\sqrt{\dfrac2{\pi w}}\Bigl[\cos\bigl(w-\tfrac{\alpha\pi}2-\tfrac\pi4\bigr)+o(1)\Bigr]$。

(c) 若 $\alpha\ge0$，则 $\sup_{w>0}|J_\alpha(w)|<\infty$；函数 $\varepsilon_\alpha(w):=\sqrt{\pi w/2}\,J_\alpha(w)-\cos(w-\frac{\alpha\pi}2-\frac\pi4)$ 在 $(0,\infty)$ 上有界、连续，且 $w\to\infty$ 时趋于 $0$。

*证明。* (a) 即 O3B 引理 7.2(a) 证明中的 Poisson 表示 $j_\nu(t)=(\sqrt\pi\Gamma(\nu+\frac12))^{-1}\int_{-1}^1(1-s^2)^{\nu-1/2}\cos(ts)ds$（$\nu>-\frac12$）乘以 $(w/2)^\alpha$。界由 $|\cos|\le1$ 与 Beta 积分 $\int_{-1}^1(1-s^2)^{\alpha-1/2}ds=\sqrt\pi\Gamma(\alpha+\frac12)/\Gamma(\alpha+1)$（同一证明中 $n=0$ 的情形）得到。（§9 [audit_one]。）

(b) 令 $a:=\alpha+\frac12>0$，$I(w):=\int_{-1}^1(1-s^2)^{\alpha-1/2}e^{iws}ds$。权为偶函数，故 $I(w)$ 为实数，等于 (a) 中的余弦积分。取 $\chi_+\in C^\infty(\mathbb R)$，$0\le\chi_+\le1$，$\chi_+=0$ 于 $(-\infty,-\frac12]$，$\chi_+=1$ 于 $[\frac12,\infty)$，令 $\chi_-:=1-\chi_+$，$I=I_++I_-$。
- 在 $I_+$ 中代换 $s=1-v$（$1-s^2=v(2-v)$）：$I_+(w)=e^{iw}\int_0^\infty e^{-iwv}v^{a-1}h_+(v)\,dv$。其中 $0\le v<2$ 时 $h_+(v):=\chi_+(1-v)(2-v)^{\alpha-1/2}$，$v\ge2$ 时 $h_+(v):=0$。因 $v\ge\frac32$ 时 $\chi_+(1-v)=0$，且 $(2-v)^{\alpha-1/2}$ 在 $[0,\frac32]$ 上光滑，有 $h_+\in C^\infty([0,\infty))$，支撑含于 $[0,\frac32]$，$h_+(0)=2^{\alpha-1/2}$。
- 在 $I_-$ 中代换 $s=-1+v$：$I_-(w)=e^{-iw}\int_0^\infty e^{iwv}v^{a-1}h_-(v)\,dv$，$h_-(v):=\chi_-(-1+v)(2-v)^{\alpha-1/2}$，性质相同，$h_-(0)=2^{\alpha-1/2}$。

对 $I_+$ 用引理 5.3（下文；其证明不用本引理）；$h_-$ 为实值，对 $I_-$ 取共轭后用同一引理。得
$$I_\pm(w)=e^{\pm iw}2^{\alpha-1/2}\Gamma(a)(\pm iw)^{-a}+o(w^{-a}),\qquad(\pm iw)^{-a}=w^{-a}e^{\mp i\pi a/2}.$$
相加：$I(w)=2^{\alpha+1/2}\Gamma(\alpha+\frac12)w^{-\alpha-1/2}[\cos(w-\frac{(2\alpha+1)\pi}4)+o(1)]$。代入 (a)：
$$J_\alpha(w)=\frac{(w/2)^\alpha2^{\alpha+1/2}w^{-\alpha-1/2}}{\sqrt\pi}\bigl[\cos(w-\tfrac{\alpha\pi}2-\tfrac\pi4)+o(1)\bigr]=\sqrt{\frac2{\pi w}}\bigl[\cos(w-\tfrac{\alpha\pi}2-\tfrac\pi4)+o(1)\bigr].$$
（§9 [J]；$\alpha=\frac12$ 时 $J_{1/2}(w)=\sqrt{2/(\pi w)}\sin w$ 精确，[S4]。）

(c) 由 (a)，$\alpha\ge0$ 时 $|J_\alpha|\le1/\Gamma(\alpha+1)$ 于 $(0,2]$。在 $[1,\infty)$ 上 $\sqrt wJ_\alpha(w)$ 连续，且由 (b) 与有界函数 $\sqrt{2/\pi}\cos(\cdots)$ 之差趋于 $0$，故有界。合起来 $J_\alpha$ 在 $(0,\infty)$ 上有界。$\varepsilon_\alpha$ 连续；$w\to0$ 时 $\sqrt wJ_\alpha(w)\to0$，故 $\varepsilon_\alpha$ 在 $0$ 附近有界；$w\to\infty$ 时由 (b) 趋于 $0$。故 $\varepsilon_\alpha$ 有界。$\square$

**引理 5.3（端点引理）.** 设 $a>0$，$h\in C^\infty([0,\infty))$ 有紧支撑。则 $w\to+\infty$ 时
$$\int_0^\infty e^{-iwv}v^{a-1}h(v)\,dv=h(0)\Gamma(a)(iw)^{-a}+o(w^{-a}),\qquad(iw)^{-a}:=w^{-a}e^{-i\pi a/2}.$$

*证明。* 令 $g(v):=h(v)-h(0)e^{-v}$，$k(v):=\int_0^1g'(tv)\,dt$，则 $h(v)=h(0)e^{-v}+vk(v)$。$k\in C^\infty([0,\infty))$，其各阶导数 $k^{(i)}(v)=\int_0^1t^ig^{(i+1)}(tv)dt$ 在有界集上有界。设 $\mathrm{supp}\,h\subset[0,v_0]$，则 $v\ge v_0$ 时 $k(v)=-h(0)e^{-v}/v$，故 $k^{(i)}(v)=O(e^{-v})$。

第一部分：
$$h(0)\int_0^\infty e^{-(1+iw)v}v^{a-1}dv=h(0)\Gamma(a)(1+iw)^{-a}=h(0)\Gamma(a)(iw)^{-a}(1-i/w)^{-a}=h(0)\Gamma(a)(iw)^{-a}+O(w^{-a-1}).$$
这里取主支：$\arg(1+iw)=\frac\pi2-\arctan\frac1w=\arg(iw)+\arg(1-\frac iw)$，故因式分解无需分支修正。

第二部分：令 $\mathsf G(v):=v^ak(v)$，$N:=\lceil a\rceil\ge1$。对 $j\le N$，
$$\mathsf G^{(j)}(v)=\sum_{i=0}^j\binom ji\,a(a-1)\cdots(a-i+1)\,v^{a-i}k^{(j-i)}(v),$$
故 $0<v\le1$ 时 $|\mathsf G^{(j)}(v)|\le C v^{a-j}$，$v\ge1$ 时 $|\mathsf G^{(j)}(v)|\le Cv^ae^{-v}$。因 $N-1<a$，$j\le N-1$ 时 $\mathsf G^{(j)}(v)\to0$（$v\to0^+$）；因 $N<a+1$，各 $\mathsf G^{(j)}$（$j\le N$）属于 $L^1(0,\infty)$。在 $[\epsilon,R]$ 上分部积分 $N$ 次，每次为
$$\int_\epsilon^Re^{-iwv}\mathsf G^{(j)}dv=\Bigl[\frac{e^{-iwv}\mathsf G^{(j)}}{-iw}\Bigr]_\epsilon^R+\frac1{iw}\int_\epsilon^Re^{-iwv}\mathsf G^{(j+1)}dv ;$$
令 $\epsilon\to0$、$R\to\infty$，边界项消失，得 $\int_0^\infty e^{-iwv}\mathsf G\,dv=(iw)^{-N}\int_0^\infty e^{-iwv}\mathsf G^{(N)}dv$。由 Riemann–Lebesgue 引理，后一积分为 $o(1)$。$w\ge1$ 且 $N\ge a$，故第二部分为 $o(w^{-a})$。两部分相加即得。$\square$

**引理 5.4（Laguerre 多项式的 Bessel 积分表示）.** 设 $\alpha\ge0$，$x>0$，$n\ge0$。则
$$L^{(\alpha)}_n(x)=\frac{e^xx^{-\alpha/2}}{n!}\int_0^\infty e^{-t}t^{n+\alpha/2}J_\alpha(2\sqrt{xt})\,dt .\tag{7}$$

*证明。* 第 1 步（Laplace 变换）。设 $\mathrm{Re}\,p>0$。逐项积分：
$$t^{\alpha/2}J_\alpha(2\sqrt{xt})=x^{\alpha/2}\sum_k\frac{(-x)^kt^{k+\alpha}}{k!\Gamma(k+\alpha+1)},\qquad \int_0^\infty e^{-pt}t^{k+\alpha}dt=\Gamma(k+\alpha+1)p^{-k-\alpha-1},$$
故
$$\int_0^\infty e^{-pt}t^{\alpha/2}J_\alpha(2\sqrt{xt})\,dt=x^{\alpha/2}p^{-\alpha-1}e^{-x/p}.$$
交换求和与积分合法（Fubini–Tonelli）：绝对值的级数积分为 $x^{\alpha/2}\sum_kx^k(\mathrm{Re}\,p)^{-k-\alpha-1}/k!=x^{\alpha/2}(\mathrm{Re}\,p)^{-\alpha-1}e^{x/\mathrm{Re}\,p}<\infty$。

第 2 步。设 $|\tau|<1$。$\sum_n\frac{\tau^n}{n!}t^ne^{-t}=e^{-(1-\tau)t}$，且由引理 5.2(c)，
$$\sum_n\frac{|\tau|^n}{n!}\int_0^\infty e^{-t}t^{n+\alpha/2}\bigl|J_\alpha(2\sqrt{xt})\bigr|dt\le\sup|J_\alpha|\int_0^\infty e^{-(1-|\tau|)t}t^{\alpha/2}dt<\infty .$$
故由 Fubini 与第 1 步（$p=1-\tau$），
$$\sum_n\frac{\tau^n}{n!}\int_0^\infty e^{-t}t^{n+\alpha/2}J_\alpha(2\sqrt{xt})\,dt=x^{\alpha/2}(1-\tau)^{-\alpha-1}e^{-x/(1-\tau)} .$$
乘以 $e^xx^{-\alpha/2}$，右端成为 $(1-\tau)^{-\alpha-1}\exp(-x\tau/(1-\tau))=\sum_nL^{(\alpha)}_n(x)\tau^n$（O3B (12)）。两端都是在 $|\tau|<1$ 上收敛的幂级数，比较系数即得 (7)。（§9 [audit_two][audit_three]。）$\square$

**命题 5.5（固定点渐近；Fejér 型）.** 设 $\alpha\ge0$，$x>0$ 固定。$n\to\infty$ 时
$$L^{(\alpha)}_n(x)=\pi^{-1/2}e^{x/2}x^{-\alpha/2-1/4}n^{\alpha/2-1/4}\Bigl[\cos\bigl(2\sqrt{nx}-\tfrac{\alpha\pi}2-\tfrac\pi4\bigr)+o(1)\Bigr].\tag{8}$$

*证明。* 记 $\phi_\alpha:=\frac{\alpha\pi}2+\frac\pi4$，$\varepsilon:=\varepsilon_\alpha$（引理 5.2(c)），则对一切 $w>0$，$J_\alpha(w)=\sqrt{2/(\pi w)}[\cos(w-\phi_\alpha)+\varepsilon(w)]$；取 $w=2\sqrt{xt}$，$\sqrt{2/(\pi w)}=\pi^{-1/2}(xt)^{-1/4}$。令 $b:=n+\frac\alpha2+\frac34$，$\xi$ 为参数 $(b,1)$ 的 Gamma 随机变量（密度 $e^{-t}t^{b-1}/\Gamma(b)$，$\mathbb E\xi=b$，$\mathrm{Var}\,\xi=b$）。由 (7)，
$$L^{(\alpha)}_n(x)=\frac{\Gamma(b)}{n!}\,\pi^{-1/2}e^xx^{-\alpha/2-1/4}\Bigl\{\mathbb E\cos\bigl(2\sqrt{x\xi}-\phi_\alpha\bigr)+\mathbb E\,\varepsilon\bigl(2\sqrt{x\xi}\bigr)\Bigr\}$$
（各积分绝对收敛）。

第 1 步：$\mathbb E\,\varepsilon(2\sqrt{x\xi})\to0$。由 Chebyshev，$\mathbb P(\xi<b/2)\le4/b$；在 $\{\xi\ge b/2\}$ 上 $2\sqrt{x\xi}\ge\sqrt{2xb}$。故
$$\bigl|\mathbb E\,\varepsilon(2\sqrt{x\xi})\bigr|\le\sup_{w\ge\sqrt{2xb}}|\varepsilon(w)|+\frac{4\|\varepsilon\|_\infty}b\to0 .$$

第 2 步：$\mathbb E\cos(2\sqrt{x\xi}-\phi_\alpha)=e^{-x/2}\cos(2\sqrt{xb}-\phi_\alpha)+O(b^{-1/2})$。精确恒等式（§9 [S3]）
$$\sqrt\xi-\sqrt b-\frac{\xi-b}{2\sqrt b}=-\delta_\xi,\qquad \delta_\xi:=\frac{(\xi-b)^2}{2\sqrt b(\sqrt\xi+\sqrt b)^2}\ge0 .$$
记 $\varpi:=\sqrt{x/b}$，则 $2\sqrt{x\xi}=2\sqrt{xb}+\varpi(\xi-b)-2\sqrt x\,\delta_\xi$，且 $0\le2\sqrt x\,\delta_\xi\le\sqrt x(\xi-b)^2/b^{3/2}$，故 $\mathbb E[2\sqrt x\,\delta_\xi]\le\sqrt x\,b^{-1/2}$。由 $|\cos(A-\delta)-\cos A|\le|\delta|$，
$$\mathbb E\cos(2\sqrt{x\xi}-\phi_\alpha)=\mathrm{Re}\Bigl[e^{i(2\sqrt{xb}-\phi_\alpha)}\,\mathbb E\,e^{i\varpi(\xi-b)}\Bigr]+O(b^{-1/2}).$$
特征函数：$\mathbb Ee^{i\varpi\xi}=\Gamma(b)^{-1}\int_0^\infty e^{-(1-i\varpi)t}t^{b-1}dt=(1-i\varpi)^{-b}$（主支）。设 $b>x$，则 $0<\varpi<1$，
$$\mathbb E\,e^{i\varpi(\xi-b)}=\exp\bigl(-b[\mathrm{Log}(1-i\varpi)+i\varpi]\bigr)=\exp\Bigl(b\sum_{k\ge2}\frac{(i\varpi)^k}k\Bigr)=\exp\bigl(-\tfrac x2+r_b\bigr),$$
其中 $|r_b|\le b\varpi^3/(3(1-\varpi))=x^{3/2}b^{-1/2}/(3(1-\varpi))=O(b^{-1/2})$。故 $\mathbb Ee^{i\varpi(\xi-b)}=e^{-x/2}+O(b^{-1/2})$。

第 3 步。$2\sqrt{xb}=2\sqrt{xn}+O(n^{-1/2})$；$\Gamma(b)/n!=n^{\alpha/2-1/4}(1+O(n^{-1}))$（引理 5.1(b)）。合起来
$$L^{(\alpha)}_n(x)=\pi^{-1/2}e^xx^{-\alpha/2-1/4}n^{\alpha/2-1/4}(1+O(n^{-1}))\bigl[e^{-x/2}\cos(2\sqrt{nx}-\phi_\alpha)+o(1)\bigr],$$
$x$ 固定，$e^{x/2}\cdot o(1)=o(1)$，即 (8)。（§9 [F]。）$\square$

**注 5.6.** (8) 即 Fejér 公式在固定点的 $o(1)$ 形式（经典文献给出带余项的形式，查找线索见 §0「文献定位」，未经直读核对）。本文件只需 $o(1)$；§9 [F] 的数值显示误差实际为 $O(n^{-1/2})$。它是 91-SOURCES 中 CLASSIC-SzegoJacobiDarboux（Jacobi 情形）的 Laguerre 对应，本文件不使用后者。

## 6. 定理 A、定理 B 与推论 C

**定理 A.** 设 (A)。$m\to\infty$ 时
$$\mathfrak k^\sigma_m=(2\pi)^{-3/4}\lambda^{\sigma-1/2}m^{-3/4}\Bigl[\cos\bigl(\sqrt{8\pi\lambda^2m}-\theta_\sigma\bigr)+o(1)\Bigr].\tag{9}$$

*证明。* 用 (6)。由命题 5.5（$\alpha=\sigma>0$，$x=Y$；注意 $\frac{\sigma\pi}2+\frac\pi4=\theta_\sigma$），
$$L^{(\sigma)}_m(Y)=\pi^{-1/2}e^{Y/2}Y^{-\sigma/2-1/4}m^{\sigma/2-1/4}\bigl[\cos(2\sqrt{mY}-\theta_\sigma)+o(1)\bigr].$$
对 $m-1$：$(m-1)^{\sigma/2-1/4}=m^{\sigma/2-1/4}(1+O(m^{-1}))$，$2\sqrt{(m-1)Y}=2\sqrt{mY}+O(m^{-1/2})$，故同形。于是
$$L^{(\sigma)}_m(Y)+L^{(\sigma)}_{m-1}(Y)=2\pi^{-1/2}e^{Y/2}Y^{-\sigma/2-1/4}m^{\sigma/2-1/4}\bigl[\cos(2\sqrt{mY}-\theta_\sigma)+o(1)\bigr].$$
又 $c_m=2\sqrt\pi(2\pi)^{(\sigma-1)/2}m^{(1-\sigma)/2}(1+O(m^{-1}))$（引理 5.1(b)），$\frac1{2(2m+\sigma)}=\frac1{4m}(1+O(m^{-1}))$。相乘：
- 常数为 $\lambda^{2\sigma}\cdot2\sqrt\pi(2\pi)^{(\sigma-1)/2}\cdot2\pi^{-1/2}Y^{-\sigma/2-1/4}/4=(2\pi)^{-3/4}\lambda^{\sigma-1/2}$（$Y=2\pi\lambda^2$；§9 [S8]）；
- 幂次为 $m^{-1+(1-\sigma)/2+\sigma/2-1/4}=m^{-3/4}$；
- 相位为 $2\sqrt{mY}=\sqrt{8\pi\lambda^2m}$。

最后 $R_m=O(m^{-1})=o(m^{-3/4})$（引理 4.1）。$\square$

（§9 [K] 在六组 $(\sigma,\lambda)$ 上核对 (9)，误差按 $m^{-1/2}$ 衰减，强于所证的 $o(1)$。）

**定理 B（O3B 猜想 6.2）.** 设 (A)，$r\in\{0,1\}$。则
$$\mathfrak k^{\sigma,(r)}_j=\rho_\sigma\,j^{-3/4}\cos\bigl(\sqrt{\kappa j}-\theta_\sigma\bigr)+o(j^{-3/4}),\qquad (\mathcal A^{\rm can},\mathcal B^{\rm can})(\mathfrak k^{\sigma,(r)})=\rho_\sigma(\cos\theta_\sigma,\sin\theta_\sigma).\tag{10}$$
因此：

(i) $T_{sa}(\sigma)$ 的两链规范参数 $\theta^{\rm can}_0(\sigma)\equiv\theta^{\rm can}_1(\sigma)\equiv\theta_\sigma\pmod\pi$，即 $T_{sa}(\sigma)=T^{\rm can}_{(\theta_\sigma,\theta_\sigma)}$；以显式图卡读数，$\theta_r(\sigma)=\theta_\sigma+\Theta^{(r)}_\infty$。

(ii) $\sigma=\frac12$：$(\mathcal A^{\rm can},\mathcal B^{\rm can})(\kappa^{(r)})=(-1)^r(0,\pi^{-3/4}/2)$；O3B 定理 E 的 $W_{sa}$ 参数的规范值 $\theta^{sa,\rm can}_0=\theta^{sa,\rm can}_1=\frac\pi2$（纯正弦，两条链），以显式图卡读数为 $\theta^{sa}_r=\Theta^{(r)}_\infty+\frac\pi2$。

(iii) $(\mathcal A^{\rm can},\mathcal B^{\rm can})(b^{(r)}_\sigma)=i^r\rho_\sigma(\cos\theta_\sigma,\sin\theta_\sigma)$；并且 $\limsup_jj^{3/4}|\mathfrak k^{\sigma,(r)}_j|=\rho_\sigma$。

*证明。* 取 $m=2j+r$。$(2j+r)^{-3/4}=(2j)^{-3/4}(1+O(j^{-1}))$；$\sqrt{8\pi\lambda^2(2j+r)}=\sqrt{\kappa j+8\pi\lambda^2r}=\sqrt{\kappa j}+O(j^{-1/2})$；$(2\pi)^{-3/4}2^{-3/4}=(4\pi)^{-3/4}=\pi^{-3/4}/(2\sqrt2)$（§9 [S8]）。由 (9) 与 $|\cos(t+\delta)-\cos t|\le|\delta|$，
$$\mathfrak k^{\sigma,(r)}_j=\rho_\sigma j^{-3/4}\cos(\sqrt{\kappa j}-\theta_\sigma)+o(j^{-3/4})=j^{-3/4}\bigl(\rho_\sigma\cos\theta_\sigma\cos\sqrt{\kappa j}+\rho_\sigma\sin\theta_\sigma\sin\sqrt{\kappa j}\bigr)+o(j^{-3/4}).$$
$\mathfrak k^{\sigma,(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$（§1.1），$\Theta^{\rm can}$ 是渐近相位（O3B 命题 D3(d)），故引理 3.1(c) 给出 (10)。

(i) 由 O3B 命题 F(c) 与命题 D3(c)，链 $r$ 参数为 $(\mathcal A,\mathcal B)(\mathfrak k^{\sigma,(r)})$ 的方向角，在规范相位下读数为 $\theta_\sigma$；图卡读数由 $(\mathcal A,\mathcal B)=R_{\Theta_\infty}(\mathcal A^{\rm can},\mathcal B^{\rm can})$ 得到。

(ii) 由 §1.1，$\kappa^{(r)}=(-1)^r\sqrt2\,\mathfrak k^{1/2,(r)}$，故 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(\kappa^{(r)})=(-1)^r\sqrt2\,\rho_{1/2}(0,1)=(-1)^r(0,\pi^{-3/4}/2)$。$\theta^{sa}_r$ 是 $(\mathcal A,\mathcal B)(\kappa^{(r)})$ 的方向角（O3B 定理 E(i)），其规范值为 $\frac\pi2$。

(iii) $b^{(r)}_\sigma=i^r\mathfrak k^{\sigma,(r)}$，边界值线性；$\limsup$ 由第一式与 $\sqrt{\kappa j}\bmod2\pi$ 的稠密性。$\square$

（§9 [A] 以两条方法独立、共用同一组数据的数值路线核对 (10)：四组 $(\sigma,\lambda)$、两条链，角度差 $\le4\times10^{-7}$（Wronski 路线）与 $\le1.2\times10^{-4}$（拟合路线），模的相对差分别 $\le2.5\times10^{-5}$、$\le6.8\times10^{-6}$。完整复核另以直接求积的独立数据复核完整向量，误差 $\le2.3\times10^{-7}$，并由 Hermite 函数直接求积得到 $\kappa^{(r)}$ 的规范边界值 $(-1)^r(0,0.2118886)$（复核报告 §4.3）。）

**注 6.1（相位律的来源）.** 由证明可见，$\theta_\sigma=\frac{\sigma\pi}2+\frac\pi4$ 正是 $J_\sigma$ 的渐近相位。它经命题 5.5 进入，所取的是 Laguerre 多项式在固定点 $Y=2\pi\lambda^2$ 的值，即截断 $\mathbf 1_{(0,\lambda]}$ 的端点 $x=\lambda$。O3B 猜想 6.2 的启发（$\mathcal H_\sigma\mathbf 1_{(0,\lambda]}\propto y^{-\sigma}J_\sigma(2\pi\lambda y)$ 的相位）由此在链侧得到证明。模 $\rho_\sigma\propto\lambda^{\sigma-1/2}$ 与相位都不依赖链 $r$。

**推论 C（指定实现的显式边界条件）.** 设 (A)，$r\in\{0,1\}$，$T^{(r)}_{sa}(\sigma)$ 为 $T_{sa}(\sigma)$ 的链 $r$ 分量（经 $U_r$）。

(i) 定义域有三种等价描述：
$$\mathrm{Dom}\,T^{(r)}_{sa}(\sigma)=\bigl\{u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}:\ \exists\zeta\in\mathbb C,\ u_n=\zeta\,n^{-3/4}\cos(\sqrt{\kappa n}-\theta_\sigma)+o(n^{-3/4})\bigr\}$$
$$=\bigl\{u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}:\ \lim_n\mathfrak W_n(u,\psi^{\rm can}_{\theta_\sigma})=0\bigr\}=\bigl\{u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}:\ \lim_n\mathfrak W_n(u,\mathfrak k^{\sigma,(r)})=0\bigr\},$$
其中 $\psi^{\rm can}_{\theta_\sigma}$ 是 $z=0$ 处满足 $\psi^{\rm can}_{\theta_\sigma,n}=n^{-3/4}\cos(\sqrt{\kappa n}-\theta_\sigma)+o(n^{-3/4})$ 的唯一实解。$\sigma=\frac12$ 时为
$$\{u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}:\ \exists\zeta\in\mathbb C,\ u_n=\zeta\,n^{-3/4}\sin(4\lambda\sqrt{\pi n})+o(n^{-3/4})\}=\{u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}:\ \mathcal A^{\rm can}(u)=0\}=\{u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}:\ \lim_n\mathfrak W_n(u,\psi^{\rm s,can})=0\}.$$

(ii) 在 O3B 定理 D2(ii) 的参数化中（两链都用规范相位），$T_{sa}(\sigma)=T_{\mathsf U}$，$\mathsf U=-e^{2i\theta_\sigma}I_2=-ie^{i\sigma\pi}I_2$。$\sigma=\frac12$ 时 $\mathsf U=I_2$，条件 $\mathbf b-i\mathbf a=\mathbf b+i\mathbf a$ 即 $\mathbf a^{\rm can}(u)=0$（§9 [S8]）。

(iii) $\mu\in\mathbb R$ 是 $T^{(r)}_{sa}(\sigma)$ 的本征值，当且仅当存在 $\rho\in\mathbb R\setminus\{0\}$ 使 $P^{(r)}(\mu)_n=\rho\,n^{-3/4}\cos(\sqrt{\kappa n}-\theta_\sigma)+o(n^{-3/4})$。$\sigma=\frac12$ 时右端为 $\rho\,n^{-3/4}\sin(4\lambda\sqrt{\pi n})$：这是 $W_{sa}$ 在 $\mathcal F=(-1)^r$ 的偶子扇区上的纯正弦律。

*证明。* (i) 由 O3B (11)（规范相位，O3B 命题 D3(c)）与定理 B(i)，$\mathrm{Dom}=\{(\mathcal A^{\rm can},\mathcal B^{\rm can})(u)\in\mathbb C(\cos\theta_\sigma,\sin\theta_\sigma)\}=\{u:[u,\psi^{\rm can}_{\theta_\sigma}]=0\}$。由引理 3.1(b)(c)（规范相位），$u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 满足 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(u)=\zeta(\cos\theta_\sigma,\sin\theta_\sigma)$，当且仅当 $u_n=\zeta n^{-3/4}\cos(\sqrt{\kappa n}-\theta_\sigma)+o(n^{-3/4})$。第三种描述是 O3B 引理 D4 的末式，因 $\overline{b^{(r)}_\sigma}=(-i)^r\mathfrak k^{\sigma,(r)}$。$\psi^{\rm can}_\theta$ 的渐近与唯一性由定义及 O3B 定理 C(b) 的双射得到。$\sigma=\frac12$ 时 $\theta_\sigma=\frac\pi2$，$\cos(t-\frac\pi2)=\sin t$，$\sqrt{\kappa n}=4\lambda\sqrt{\pi n}$。

(ii) 由 O3B 定理 D2(iii)，$\mathsf U=\mathrm{diag}(-e^{2i\theta_0},-e^{2i\theta_1})$，代入 $\theta_0=\theta_1=\theta_\sigma$：$-e^{i(\sigma+\frac12)\pi}=-ie^{i\sigma\pi}$，$\sigma=\frac12$ 时为 $1$。

(iii) 由 O3B 定理 D2(iv)，$\mu$ 是本征值当且仅当 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(P(\mu))\parallel(\cos\theta_\sigma,\sin\theta_\sigma)$；$(\mathcal A^{\rm can},\mathcal B^{\rm can})(P(\mu))\in\mathbb R^2\setminus\{0\}$；再用 O3B (3)（规范相位）。$\square$

**注 6.2（与已有记录的关系）.**
- (a) O1 推论 D 的边界条件 $\lim\mathcal W(c,b|_{\ell^2_r})=0$、O3B 定理 E 与命题 F(c) 的 $\lim\mathfrak W_n(u,\mathfrak k^{\sigma,(r)})=0$ 都是用一个非解向量写出的边界条件。推论 C(i) 把它换成与一个显式的规范参照解 $\psi^{\rm can}_{\theta_\sigma}$ 的 Wronski 条件，也换成一个显式的渐近形状。
- (b) S-HERMITE-DEFICIENCY concl (c) 说 $W_{sa}$ 是 $U(1)^4$ 中还与 $P_\lambda$、$\hat P_\lambda$ 交换的那一个。在偶扇区的规范图卡中，它的坐标是 $\mathsf U=I_2$。
- (c) A-CHAIN-BOUNDARY-PHASE 的 STRUCTURAL POINT 说，CM22 条件 (18) 在 ODE 侧等价于 $\xi\sim\alpha\sin(Kx)/x$（「正弦规范」）。推论 C(iii) 是链侧「正弦规范」的严格形式；ODE 侧的陈述不在本文件范围内。

## 7. 与 O4 的接口

**推论 D.** 设 (A)。

(i) $\sigma=\frac12$。O4 推论 B′(i) 的「成立」部分无条件成立：$T_{sa}$ 是原截断某个子列的强预解极限，相应子列恰为 $\sqrt{\kappa N_k/2}\to0\pmod\pi$ 的子列。O4 推论 B′(ii) 也无条件成立：$N_k:=\lceil2k^2\pi^2/\kappa\rceil$ 给出 $R_{N_k}(z)\to(T_{sa}-z)^{-1}$（HS 范数，对紧集 $K\subset\mathbb C\setminus\mathbb R$ 一致），余项 $O(N_k^{-1/4})$。

(ii) O4 命题 C3 关于 $T_{sa}$ 的末句无条件成立：$T_{sa}$ 不属于朴素截断的子列极限集。

(iii) 一般 $\sigma>0$（O4 §7，以 $T_{sa}(\sigma)$ 代替 $T_{sa}$）。原截断收敛到 $T_{sa}(\sigma)$ 的子列恰为 $\sqrt{\kappa N_k/2}\to(2\sigma-1)\pi/4\pmod\pi$ 的子列。例如 $N_k:=\lceil\frac2\kappa(k\pi+\frac{(2\sigma-1)\pi}4)^2\rceil$（$k$ 充分大）给出 HS 收敛，余项 $O(N_k^{-1/4})$。

*证明。* (i) O4 推论 B′(i)：$T_{sa}$ 是子列极限当且仅当 $\theta^{sa,\rm can}_0\equiv\theta^{sa,\rm can}_1\pmod\pi$；此时子列恰为 $\varphi_{N_k}\to\theta^{sa,\rm can}_0$ 的子列，HS 余项为 $C_K(N_k^{-1/4}+|\varphi_{N_k}-\theta^{sa,\rm can}_0|)$，$\varphi_N=\sqrt{\kappa N/2}+\frac\pi2$。由定理 B(ii)，两参数都是 $\frac\pi2$，故条件成立，子列条件即 $\sqrt{\kappa N_k/2}\to0\pmod\pi$。对 $N_k=\lceil2k^2\pi^2/\kappa\rceil$，$\kappa N_k/2\in[k^2\pi^2,k^2\pi^2+\kappa/2)$，故 $\sqrt{\kappa N_k/2}-k\pi\in[0,\kappa/(4k\pi))$，$|\varphi_{N_k}-\frac\pi2|=O(1/k)=O(N_k^{-1/2})$，余项为 $O(N_k^{-1/4})$。这正是 O4 推论 B′(ii) 的证明，现在其条件已由定理 B 满足。

(ii) O4 命题 C3：$T_{sa}$ 属于朴素族当且仅当 $\theta^{sa,\rm can}_1-\theta^{sa,\rm can}_0\equiv\frac\pi2\pmod\pi$；此处差为 $0$。

(iii) O4 §7 说明推论 B′(i)(iii) 对 $T_{sa}(\sigma)$ 逐字成立，B′(ii) 的条件改为两链规范参数都等于 $(2\sigma+1)\pi/4$。由定理 B(i)，两参数都等于 $\theta_\sigma$，故子列恰为 $\varphi_{N_k}\to\theta_\sigma$，即 $\sqrt{\kappa N_k/2}\to\theta_\sigma-\frac\pi2=\frac{(2\sigma-1)\pi}4\pmod\pi$。记 $X_k:=k\pi+\frac{(2\sigma-1)\pi}4>0$，则 $\kappa N_k/2\in[X_k^2,X_k^2+\kappa/2)$，$\sqrt{\kappa N_k/2}-X_k\in[0,\kappa/(4X_k))$，$|\varphi_{N_k}-\theta_\sigma|=O(N_k^{-1/2})$，HS 余项为 $O(N_k^{-1/4})$。$\square$

（§9 [O]：$\sigma=2$、$\lambda=0.7$，以固定容差 $0.005$ 选出的 $N$ 上，链 $0$ 的 Weyl 值与 $T_{sa}(\sigma)$ 之差为 Weyl 圆半径的 $0.013\sim0.032$ 倍（其量级由容差决定），一般 $N$ 的中位数为 $1.275$ 倍。完整复核沿精确的 $N_k$（1572 个，$N_k\le2.4\times10^6$，两链）核对了 $O(N^{-1/2})$ 衰减（复核报告 §3.10、§4.3 [D]）。）

推论 D 只是把 O4 中已审的条件式与本文件的定理 B 合并，不是新的 O4 子命题。O4 的状态（`partially_proved`）与其文件、台账条目都不改动。对 $\sigma\ne\frac12$，$T_{sa}(\sigma)$ 仍只是 O3B 命题 F(e) 所说的提议选择，(iii) 不给它额外的地位。

## 8. 规范相位与 Prüfer 相位

**命题 E.** 设 (A)，$r\in\{0,1\}$，$\mu\in\mathbb R$，$u$ 为 $z=\mu$ 处链方程（第 $j\ge1$ 行）的非零实解，例如 $u=P^{(r)}(\mu)$。写 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(u)=\rho_u(\cos\theta_u,\sin\theta_u)$，$\rho_u>0$，$\theta_u\in\mathbb R/2\pi\mathbb Z$。仿 A-PR-ARCHIMEDEAN 命题 3，对使 $|\cos\theta_M|<1$ 的 $M$ 定义
$$\cos\theta_M:=\frac{\mu-B_M}{2\sqrt{A_MA_{M-1}}},\quad\theta_M\in(0,\pi);\qquad \rho_M\cos\Psi_M=u_M,\quad \rho_M\sin\Psi_M=\frac{u_M\cos\theta_M-u_{M+1}}{\sin\theta_M},$$
其中 $\rho_M\ge0$，$\rho_M>0$ 时 $\Psi_M\in\mathbb R/2\pi\mathbb Z$ 由此唯一确定。则：

(a) $1-\cos\theta_M=\frac\kappa{8M}+O(M^{-2})$，$\sin\theta_M=\frac{\sqrt\kappa}2M^{-1/2}(1+O(M^{-1}))$；特别地，存在 $M_0$ 使 $M\ge M_0$ 时 $|\cos\theta_M|<1$。

(b) $M^{3/4}\rho_M=\rho_u+O(M^{-1/2})$，且 $M$ 充分大时 $\rho_M>0$，
$$\Psi_M\equiv\sqrt{\kappa M}-\theta_u+O(M^{-1/2})\pmod{2\pi};\qquad\text{与振幅式合起来等价于}\quad M^{3/4}\rho_Me^{i\Psi_M}=\rho_ue^{i(\sqrt{\kappa M}-\theta_u)}+O(M^{-1/2}).\tag{11}$$

(c) 极限 $\lim_M(\Psi_M-\sqrt{\kappa M})$ 在 $\mathbb R/2\pi\mathbb Z$ 中存在且等于 $-\theta_u$，只依赖 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(u)$ 的方向。模 $\pi$ 写作：A-CHAIN-BOUNDARY-PHASE 的 $\Theta(\mu)$（取 $u=P^{(r)}(\mu)$）与 $P^{(r)}(\mu)$ 的规范方向角 $\theta^{\rm can}(\mu)$ 满足 $\Theta(\mu)\equiv-\theta^{\rm can}(\mu)\pmod\pi$。这里 $\theta^{\rm can}(\mu)$ 是使 $\mu\in{\rm Sp}\,T^{(r),\rm can}_\theta$ 的唯一 $\theta$（O3B 定理 D2(iv)）。

(d) 于是：对一切 $\sigma>0$ 与两条链，$\mu\in{\rm Sp}\,T^{(r)}_{sa}(\sigma)$ 当且仅当 $\Theta(\mu)\equiv-\theta_\sigma\pmod\pi$；$\sigma=\frac12$ 时当且仅当 $\Theta(\mu)\equiv\frac\pi2\pmod\pi$。对一切实 $\mu$、$\sigma>0$ 与两条链，模 $2\pi$ 有
$$\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+O(M^{-1/2}).$$

*证明。* (a) 由 $B_M=Q_M-A_M-A_{M-1}$，
$$1-\cos\theta_M=\frac{Q_M-\mu-(\sqrt{A_M}-\sqrt{A_{M-1}})^2}{2\sqrt{A_MA_{M-1}}}\tag{12}$$
（§9 [S7]；$2\sqrt{A_MA_{M-1}}-(A_M+A_{M-1})=-(\sqrt{A_M}-\sqrt{A_{M-1}})^2$）。我们用三个事实：
- $Q_M=\kappa M+O(1)$、$A_M=4M^2(1+O(M^{-1}))$：O3B 引理 3.4 的证明引自 O3U 引理 3.2(c)；也可由 $a_m=m+\frac{1+\sigma}2+O(m^{-1})$ 直接展开，二次项与一次项在 $Q_M=\rho^2m_M+c-a^2_{m_M}-a^2_{m_M-1}+A_M+A_{M-1}$ 中相消，剩 $\rho^2m_M+O(1)=\kappa M+O(1)$。
- $0<\sqrt{A_M}-\sqrt{A_{M-1}}=O(1)$：写 $\sqrt{A_j}=g(j)$，$g(t):=\prod_{i=1}^4(2t+e_i)^{1/4}$，$e_i\in\{r+1,r+\sigma,r+2,r+1+\sigma\}$ 均为正。由算术–几何平均，$g(t)\le2t+\bar e$（$\bar e$ 为 $e_i$ 的平均）。故 $t\ge1$ 时
$$0<g'(t)=\frac{g(t)}2\sum_i\frac1{2t+e_i}\le\frac{g(t)}t\le2+\bar e,$$
再用中值定理。
- 于是 (12) 的分子为 $\kappa M+O(1)$，分母为 $8M^2(1+O(M^{-1}))$，得 $1-\cos\theta_M=\frac\kappa{8M}+O(M^{-2})$。

从而 $1+\cos\theta_M=2+O(M^{-1})$，$\sin^2\theta_M=(1-\cos\theta_M)(1+\cos\theta_M)=\frac\kappa{4M}(1+O(M^{-1}))$。

(b) 记 $y_M=A_M(u_{M+1}-u_M)$。由定义，
$$\rho_M\sin\Psi_M=-u_M\frac{1-\cos\theta_M}{\sin\theta_M}-\frac{y_M}{s_M}\cdot\frac{s_M}{A_M\sin\theta_M}\tag{13}$$
（§9 [S7]）。由 (a)，$(1-\cos\theta_M)/\sin\theta_M=O(M^{-1/2})$，且
$$\frac{s_M}{A_M\sin\theta_M}=\frac{2\sqrt\kappa M^{3/2}}{4M^2(1+O(M^{-1}))\cdot\frac{\sqrt\kappa}2M^{-1/2}(1+O(M^{-1}))}=1+O(M^{-1}).$$
O4 (2)（即 O4 引理 3.3 的估计；$K=\{\mu\}$，显式图卡，$\beta(u)=(\mathcal A,\mathcal B)(u)$）给出 $j\ge j_*$ 时：
$$u_j=j^{-3/4}(\mathcal A\cos\Theta_j+\mathcal B\sin\Theta_j)+O(j^{-5/4}),\qquad \frac{y_{j-1}}{s_{j-1}}=j^{-3/4}(-\mathcal A\sin\Theta_j+\mathcal B\cos\Theta_j)+O(j^{-5/4}).$$
对 $u_M$ 取 $j=M$，对 $y_M/s_M$ 取 $j=M+1$。$\Theta_{M+1}-\Theta_M=\arg\lambda^+_M=O(M^{-1/2})$（O3B 引理 3.4 的证明），$(M+1)^{-3/4}=M^{-3/4}+O(M^{-7/4})$，故 $y_M/s_M=M^{-3/4}(-\mathcal A\sin\Theta_M+\mathcal B\cos\Theta_M)+O(M^{-5/4})$。连同 $u_M=O(M^{-3/4})$ 与 (13)：
$$\rho_M\cos\Psi_M=M^{-3/4}(\mathcal A\cos\Theta_M+\mathcal B\sin\Theta_M)+O(M^{-5/4}),\qquad \rho_M\sin\Psi_M=M^{-3/4}(\mathcal A\sin\Theta_M-\mathcal B\cos\Theta_M)+O(M^{-5/4}).$$
$\mu$ 实、$u$ 实，故 $(\mathcal A,\mathcal B)(u)\in\mathbb R^2\setminus\{0\}$（O3B 定理 C(b)）。写 $(\mathcal A,\mathcal B)=\rho_u(\cos\theta^{\rm ch}_u,\sin\theta^{\rm ch}_u)$（图卡方向角；模与规范边界值相同，二者只差旋转），则两式右端括号中的量分别为 $\rho_u\cos(\Theta_M-\theta^{\rm ch}_u)$ 与 $\rho_u\sin(\Theta_M-\theta^{\rm ch}_u)$。于是 $M^{3/4}\rho_Me^{i\Psi_M}=\rho_ue^{i(\Theta_M-\theta^{\rm ch}_u)}+O(M^{-1/2})$。由 O3B 命题 D3(a)(d)，$\theta_u=\theta^{\rm ch}_u-\Theta_\infty$；由 O3B (7)，$\Theta_M=\sqrt{\kappa M}+\Theta_\infty+O(M^{-1/2})$。故 $\Theta_M-\theta^{\rm ch}_u=\sqrt{\kappa M}-\theta_u+O(M^{-1/2})$，得 (11) 的第二式。取模得 $|M^{3/4}\rho_M-\rho_u|=O(M^{-1/2})$；$\rho_u>0$（O3B 定理 C(b) 的双射），故 $\rho_M>0$；相除得 $e^{i\Psi_M}=e^{i(\sqrt{\kappa M}-\theta_u)}+O(M^{-1/2})$，即第一式。

(c) 由 (b)。以 $-u$ 代 $u$ 时 $\Psi_M$ 与 $\theta_u$ 同时改变 $\pi$，故模 $\pi$ 的陈述与解的符号及常数倍无关。

(d) 由推论 C(iii) 与定理 B，$\mu\in{\rm Sp}\,T^{(r)}_{sa}(\sigma)$ 当且仅当 $\theta^{\rm can}(\mu)\equiv\theta_\sigma\pmod\pi$，再用 (c)；$\sigma=\frac12$ 时 $-\frac\pi2\equiv\frac\pi2$。形状式即 (11)，$\sqrt{\kappa M}=4\lambda\sqrt{\pi M}$，$\Theta(\mu):=-\theta_u$。$\square$

**注 8.1（命题 E 结清了什么，没有结清什么）.**

(a) *规范的等同与符号.* O3B 以「按 A-PR-ARCHIMEDEAN 命题 3 的 Prüfer 约定，对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$，两种规范的等同未证」记录了这一关系。命题 E 证明了它：精确反解相位减去 $4\lambda\sqrt{\pi M}$ 后收敛到 $-\theta^{\rm can}$，速率 $O(M^{-1/2})$，对一切 $\sigma>0$、两条链、一切实 $\mu$ 成立。$\sigma=\frac12$ 时 $\frac\pi2$ 对符号不敏感；一般 $\sigma$ 时 Prüfer 型读数在 $T_{sa}(\sigma)$ 的本征值处为 $-\theta_\sigma=-(2\sigma+1)\pi/4\pmod\pi$。

(b) *A-CHAIN-BOUNDARY-PHASE.* 有三点：
- 观察 5 的量子化条件现在是双向的定理，对两条链与一切 $\lambda>0$ 成立。该记录的式子只写单向，并只测偶链；其 name 与两个非本征值的数据表明它在数值上把这一条件当作刻画。
- 其 note 所说的证明所需——「CM22 延拓的极限圆边界型在链的 Prüfer 相位中的表达」——由 O3B 定理 E、本文件定理 B 与命题 E 合起来给出。另一项所需 UNVER-DISCRETE-WKB-ERROR 对这一结论不再需要。
- 其 hyp 中的形状 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+O(M^{-1/2})$（原取自 `THM-COND` 的 A-PR-ARCHIMEDEAN-WKB 推论 4.1）对精确反解相位成立。

(c) *⚠️ 2026-09-14 的定标警示.* 命题 E 处理的正是警示所指的量，即多项式解的 Prüfer 相位 $\Psi_M$（三点精确反解），减去的发散项正是 $4\lambda\sqrt{\pi M}$。由 (a) 的展开，$\theta_m=\frac{\sqrt\kappa}2m^{-1/2}+O(m^{-3/2})$，故
$$\sum_{m=M_1}^{M-1}\theta_m=\sqrt{\kappa M}+C_\Sigma(M_1)+O(M^{-1/2})$$
（用 $\sum_{k<n}k^{-1/2}=2\sqrt n+\zeta(\frac12)+O(n^{-1/2})$），从而 $\Psi_M-\sum_{m=M_1}^{M-1}\theta_m$ 在 $\mathbb R/2\pi\mathbb Z$ 中收敛到 $-\theta_u-C_\Sigma(M_1)$，其中常数依赖求和起点。$\sum\theta_m$ 一般不是所论多项式解 $P^{(r)}(\mu)$ 的 Prüfer 相位：二者模 $2\pi$ 相差依赖于求和起点 $M_1$ 与 $\mu$ 的常数 $-\theta_u-C_\Sigma(M_1)$（按 (b)，它只与边界方向为 $-C_\Sigma(M_1)$ 的那个解的相位渐近一致；该常数只在个别 $\mu$ 处可能模 $2\pi$ 为零），所以 $\frac\pi2$ 不能搬到它上面：要搬过去，须该常数对一切 $\mu$ 与 $M_1$ 为零。这与警示一致，并说明了 $\frac\pi2$ 属于哪一个可观测量。Floquet 块转角之和不在本文件范围内。

(d) *仍未结清.* 下列各项不由命题 E 给出：
- 推论 4.1 的细形式 $\Theta+c_{1/2}(\mu)M^{-1/2}+O(M^{-3/2})$ 与 $c_{1/2}(\mu)$ 的解析值（UNVER-DISCRETE-WKB-ERROR (b)）；
- 观察 6 的两级 Richardson（它以 $M^{-1/2}$ 展开为前提），仍为 `NUM`；
- UNVER-DISCRETE-WKB-ERROR (a) 只部分回答：精确反解的振幅与相位以 $O(M^{-1/2})$ 收敛（命题 E(b)），而数值上「余项是干净的 $M^{-1/2}$」（一个渐近展开）未证；
- 精确反解相位的实数提升及其对 $\mu$ 的依赖（记录中「相邻 $\Theta$ 之差 $=\mp\pi$」），这是关于提升约定的陈述。

因此 UNVER-DISCRETE-WKB-ERROR 缩小而未结清。§9 [P] 中 $M^{1/2}[(\Psi_M-\sqrt{\kappa M})+\theta^{\rm can}]$ 近似为常数：$\lambda=\sqrt2$、$\mu=-39.383383$ 时为 $-11.81,-11.82,-11.77,-11.69$（$M=10^3\sim10^6$），记录的 $c_{1/2}$ 实测为 $-11.60$。这些只是数值（`NUM`）。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-cbp-check.py`，输出 `route-c/evidence/route-c-o3-cbp-check.out.txt`（sympy、mpmath 与双精度 numpy；约 70 秒；以 `python3 -I` 运行，输出逐字节可复现）。
- **数据.** $\mathfrak k^\sigma_m$ 用 O3B (16) 计算到 $m=2.4\times10^6$（只供数值）。链方程用正规范三项递推推进到 $j=1.2\times10^6$。
- **边界值.** 显式图卡取 $j_*=10$；解的边界值由 $\Phi_j^{-1}V_j^{-1}W_j$ 在 $n_0=2.5\times10^5$ 与 $4n_0$ 处作两级外推。$\Theta_\infty$ 由 $\Theta_n-\sqrt{\kappa n}$ 在同两点外推。
- **非解向量.** 用 O3B (8) 的 Wronski 量（窗口平均后外推，Wronski 路线），或对 $j^{3/4}\mathfrak k^{\sigma,(r)}_j$ 在两个窗口上作 $\cos\sqrt{\kappa j}$、$\sin\sqrt{\kappa j}$ 的最小二乘拟合后外推（拟合路线）。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [S] | (4)（$\alpha=\sigma-1$，符号 $\sigma$，$m\le6$）、(5)（$m\le5$）、命题 5.5 的平方根恒等式、$J_{1/2}$ 与 Poisson 积分、$(2k)!$ 公式、(1)、(12)(13)、定理 A 与 B 的常数、推论 C(ii) 的 $\mathsf U$ | 恒等式 | [S1]–[S8] sympy 全部为真 | 代数核对 |
| [R] | 引理 5.2(a) 的 Poisson 表示、引理 5.4 第 1 步的 Laplace 变换（含复 $p$）、(7)、引理 5.1(a) | 恒等式与不等式 | 误差 $1.5\times10^{-17}$、相对 $9.1\times10^{-17}$、相对 $8.9\times10^{-16}$；Wendel 网格为真 | 经典表示 |
| [B] | 引理 4.1 的 (3)、(6)：$\mathfrak k^\sigma_m$ 对端点公式，$(\sigma,\lambda)\in\{(0.5,1),(0.3,1),(2,0.7),(1.6,1.3)\}$，$m\in\{0,1,2,5,10,20\}$ | 恒等式 | $\le9.9\times10^{-32}$（$\sigma=0.3$ 为 $5.9\times10^{-21}$，系 $x^{2\sigma-1}$ 端点处的求积精度） | 分部积分 |
| [J] | 引理 5.2(b)：$w\lvert\sqrt wJ_\alpha(w)-\sqrt{2/\pi}\cos(w-\frac{\alpha\pi}2-\frac\pi4)\rvert$，$\alpha\in\{0.3,0.5,1.6,3.7\}$，$w=10\sim10^4$ | $o(1)$ 误差（实际 $O(w^{-1})$） | $\le0.062$、$0.000$（精确）、$\le0.672$、$\le3.908$ | Bessel 渐近 |
| [F] | 命题 5.5：$n^{1/2}\times$ 误差，$(\sigma,\lambda)\in\{(0.5,1),(0.3,1),(2,0.7),(3.7,1.5)\}$，$n=10^3\sim2\times10^6$ 及窗口 $[10^5,2\times10^5)$ | $o(1)$ | 有界：$0.05\sim5.3$ | Fejér 型渐近（误差实际为 $O(n^{-1/2})$） |
| [K] | 定理 A：$\lvert m^{3/4}\mathfrak k^\sigma_m/\mathrm{amp}-\cos(\cdots)\rvert$，六组 $(\sigma,\lambda)$（含 $\sigma=3.7$、$\sigma=1$），$m=10^3\sim2\times10^6$ | $\to0$ | $m=2\times10^6$ 处 $5.2\times10^{-5}\sim1.3\times10^{-3}$；窗口 $[10^5,2\times10^5)$ 的最大值乘 $(1.5\times10^5)^{1/2}$ 为 $0.12\sim4.18$（完整复核的多窗口逐点核对见其报告 §4.3 [TA]） | 误差按 $m^{-1/2}$ |
| [A] | 定理 B：$\mathfrak k^{\sigma,(r)}$ 的规范边界值，四组 $(\sigma,\lambda)$、两链，Wronski 路线与拟合路线（方法独立，共用由 O3B (16) 算出的同一组数据） | 模 $\rho_\sigma$、角 $\theta_\sigma$ | 角度差 $\le4\times10^{-7}$（Wronski）、$\le1.2\times10^{-4}$（拟合）；模相对差 $\le2.5\times10^{-5}$、$\le6.8\times10^{-6}$；例：$\sigma=\frac12$、$\lambda=1$ 为 $0.1498290$、$1.5707965$ 对 $0.1498279$、$\frac\pi2$ | 猜想 6.2 的数值面（O3B §9 [Q][B] 的复现与推广） |
| [P] | 命题 E：$\sigma=\frac12$ 链 $0$，$\lambda=1$ 的 $\mu\in\{-60,-10,0,5\}$ 与 $\lambda=\sqrt2$ 的三个 CM22 本征值及 $\mu\in\{-500,-1000\}$；$M^{1/2}[(\Psi_M-\sqrt{\kappa M})+\theta^{\rm can}]$（模 $2\pi$，全方向），$M=10^3\sim10^6$ | 有界（$O(M^{-1/2})$ 余项） | 各 $\mu$ 下近似常数（$-2.8$ 到 $-59.8$，绝对值随 $-\mu$ 增大）；本征值处 $\theta^{\rm can}=1.570791,1.570782,1.570759$；$\mu=-500,-1000$ 处 $-\theta^{\rm can}\bmod\pi=0.257291,0.508619$（记录为 $0.2580,0.5098$） | 规范的等同、符号法则；阴性对照。只测 $\sigma=\frac12$、链 $0$；完整复核另在 $\sigma\in\{0.3,0.5,2\}$、两链核对，$\sigma=2$ 的本征值处 $\Psi_M-\sqrt{\kappa M}\bmod\pi\to2.3562=-\theta_\sigma\bmod\pi$（复核报告 §4.3 [E][EV]） |
| [O] | 推论 D(iii)：$\sigma=2$、$\lambda=0.7$、$z=i$，链 $0$ 截断的 Weyl 值 $-Q_{n+1}/P_{n+1}$ 与 $T_{sa}(\sigma)$ 的 $m_{sa}$ 之差除以 Weyl 圆半径 | 选出的 $N$ 上距离为 $O(\text{容差})+O(N^{-1/2})$；一般 $N$ 扫满 | 选出 $N$（$\sqrt{\kappa N/2}$ 距 $(2\sigma-1)\pi/4$ 模 $\pi$ 不超过 $0.005$）：$0.0126\sim0.0321$；一般 $N$：中位数 $1.275$，最大 $2.002$ | 子列选择与 $\theta_\sigma$ 相符；只测链 $0$，固定容差下看不出趋于零，完整复核沿精确 $N_k$、两链核对了 $O(N^{-1/2})$（复核报告 §4.3 [D]） |

## 10. 障碍记录（替代路线库 §8 模板）

**原目标及精确量词.** 一般有限 $\mathcal P$、全部 $\sigma>0$、给定 $\lambda>0$：$T_0$ 的亏指数与清楚指定的自伴延拓数据（主计划 O3：完整参数范围、边界型、延拓数据）。本子命题是其中 $\mathcal P=\varnothing$ 的延拓数据显式化，即候选 (e)。

**断点位置与目前最强的严格结论.**
- 无条件（$\mathcal P=\varnothing$，一切 $\sigma>0$、$\lambda>0$，两链）：
  - 引理 3.1（对整个类 (L)）；
  - 定理 A；
  - 定理 B（O3B 猜想 6.2 全部内容：参数 $\theta_\sigma$、模 $\rho_\sigma$；$W_{sa}$ 纯正弦）；
  - 推论 C（显式边界条件，$\mathsf U=-ie^{i\sigma\pi}I_2$）；
  - 推论 D（O4 中三处条件式变为无条件）；
  - 命题 E（规范相位与 Prüfer 相位的等同，速率 $O(M^{-1/2})$）。
- 断点：
  - $\mathcal P\ne\varnothing$ 的选择（(M1)–(M4)，不变）；
  - $\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的刻画（不变）；
  - 实际链的输入 $(\mathrm S_{\mathcal P,\sigma})$（不变）；
  - $c_{1/2}(\mu)$ 与 $\Psi_M$ 的细展开（UNVER-DISCRETE-WKB-ERROR 的剩余部分）。

**障碍类型及证据强度.**
- 严格：本文件 §3–§8 的全部结论。
- 条件：无。
- 数值：$c_{1/2}$ 的读数（§9 [P]，不承重）。
- 猜测：无。

**路线 audit_one（选择，已完成）.**
- 关键引理：引理 3.1、4.1、4.2，命题 5.5，定理 A。
- 输入：O3B 的边界值理论与命题 F，背景分析。
- 损失：只得 $o(1)$，但足够。
- 是否换对象：否。
- 已检验到哪步：全部完成，经完整复核（PASS）与最终增量复核（PASS），见 §11。
- 下一步：若需余项速率，可把命题 5.5 推进到 $O(n^{-1/2})$（[F] 显示成立），并对 $R_m$ 再用一次分部积分，由此得 $\mathfrak k$ 的 $O(m^{-5/4})$ 余项；本次记录不需要。完整复核的数值与此一致：$R_m=O(m^{-7/4})$，定理 A 的误差为 $O(m^{-1/2})$（其报告 §4.3 [L41][TA]）。

**路线 audit_two（母函数加鞍点，未做）.**
- 关键引理：$e^{-c(1+t)/(1-t)}$ 型函数的系数渐近。
- 输入：Perron／Wright 型定理（不在 91-SOURCES）。
- 损失：二元鞍点。
- 与 audit_one 的机制差异：复变量的系数渐近（鞍点），而非实变量的端点分部积分与 Gamma 分布集中。
- 是否换对象：否。
- 已检验到哪步：只到母函数的显式式。
- 下一步：无需（audit_one 已完成）；它可作为独立的第二证明供复核参照。

**路线 audit_three（O3B (16) 的分部求和，未做）.**
- 关键引理：带差分控制的 Fejér 公式。
- 输入：O3B (16)。
- 损失：差分控制。
- 是否换对象：否。
- 已检验到哪步：只到断点识别。
- 下一步：无需。

**路线 audit_four（Hankel 侧驻相，未做）.**
- 关键引理：Laguerre 函数在振荡区的一致渐近。
- 输入：不在 91-SOURCES。
- 损失：一致性。
- 是否换对象：否。
- 已检验到哪步：启发（O3B 猜想 6.2）。
- 下一步：无需。

**路线 audit_five（ODE 侧转移）.** 归结为同类未解问题（需 $x=\lambda$ 与 $n\to\infty$ 之间的转移定理；经 O3B 引理 7.2(d) 的 Hankel 对偶 $\mathcal H_\sigma=V_\sigma\Gamma V_\sigma^*$，它与 O3B 猜想 6.2「证明所缺」所列的第二途径（$x\to\infty$ 的 ODE 相位到 $n\to\infty$ 的链相位）是同一转移问题的两面），不选。

**路线 audit_six（直接 Wronski 量）.** 被引理 3.1 取代。

**路线 P1（命题 E，选择，已完成）.**
- 关键引理：O4 引理 3.3、(12)(13)。
- 损失：只到 $O(M^{-1/2})$，不给 $c_{1/2}$。
- 下一步（若要 $c_{1/2}$）：
  - 把 O4 引理 3.3 推进到 $W_j$ 的 $j^{-5/4}$ 项（Levinson 余项 $\sum_{k\ge j}\mathfrak r_k$ 的首项与 $V_j$ 的 $j^{-1/2}$ 项）；
  - 再把 (13) 展开到下一阶。

  这是 UNVER-DISCRETE-WKB-ERROR (b) 的一条具体路线，属 A 路线的数值加速，不是 O3 的承重断点。

**排除路线.** audit_seven（Friedrichs）：$T_0$ 双向无界（O3B 命题 D3(e)）。P3（$\sum\theta_m$／Floquet）：不是所论解的相位（注 8.1(c)）。

**本次记录选择继续的路线与依据.** audit_one：只需 $o(1)$ 误差，所需经典渐近可在文件内自证，端点 $x=\lambda$ 直接给出 $J_\sigma$ 相位。P1：O4 已给出所需速率。

**本次记录实际完成的证明及其文件位置.** 本文件 §3–§8。

**尚未解决的最小断点.**
- (1) $\mathcal P\ne\varnothing$ 的选择：(M1)+(M2)；
- (2) 实际链输入 $(\mathrm S_{\mathcal P,\sigma})$、无穷谱线 (b′)、临界情形 (d)（O3U 留下）；
- (3) $\eta>0$ 时的 Levinson 边界值（O3B 留下）；
- (4) $\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的刻画；
- (5) $c_{1/2}(\mu)$（A 路线，非 O3 承重）。

**登记事项（Z1）.** 本次记录不执行 Z1；拟登记如下：
- 定理 B 拟作为 O3B 猜想 6.2 的严格版登记（猜想 6.2 由 `NUM` 升为本地 reviewed 定理，经完整复核与最终增量复核）。
- 在 A-CHAIN-BOUNDARY-PHASE 的 note 中指向命题 E 与推论 C(iii)：
  - 观察 5 的量子化条件（双向、两链）与 hyp 中的形状已有严格证明，不经 UNVER-DISCRETE-WKB-ERROR；
  - 观察 6 与 $c_{1/2}$ 仍为 `NUM`/`OPEN`；
  - 规范等同的符号法则为 $\Theta\equiv-\theta^{\rm can}$。
- 在 UNVER-DISCRETE-WKB-ERROR 中注明 (a) 已部分回答（$O(M^{-1/2})$ 收敛），(b) 未动。
- O4 推论 B′(ii)、命题 C3 末句、§7 子列部分的条件拟注明已由本文件定理 B 满足（推论 D）。

**原目标是否结清.** 否。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。本子命题使主计划 O3 行在 $\mathcal P=\varnothing$ 时的延拓数据完全显式；UNVER-C-PROLATE-REALIZATION 子问题 (i)（亏指数）的覆盖不变，$\mathcal P\ne\varnothing$ 与实际链的覆盖也不变。

**建议下一项研究任务.** 继续 O3：
- 优先候选 (M1)：$\mathcal P=\{2\}$、$\sigma=\frac12$ 的半局部截断向量。问题有三：A-CHAIN-IS-CCM24-27 模图截断 $P^{\mathsf V}_\lambda$ 拉回 $\ell^2$ 后是否属于 $\mathrm{Dom}(T_{\max})$；链分量是否为实向量乘常数；是否逐链非退化。若成立，按 O3B 引理 D4 选出延拓。
- 备选 (b′)：振幅绝对可和并满足频率分离条件的无穷谱线版本定理 B′。
- 备选 (d)：临界情形 $C_\pi^2=2\pi\lambda^2$。
- 若以结清 UNVER-C-PROLATE-REALIZATION 子问题 (i) 为先，应改攻实际链输入 $(\mathrm S_{\mathcal P,\sigma})$，由用户决定。

历史任务已导出本地；数学问题及当时处置见处置文件 §5。

## 11. 独立复核及处置

完整独立对抗复核（第 1 位代理，专属只读工作区）：PASS；BLOCKER 0／MAJOR 0／MINOR 6（O3CR-01–O3CR-06）＋可选 1（O3CR-07），均已文字处置。原报告 `route-c/reviews/route-c-o3-cbp-adversarial-review.md`（sha256 2f78113ceecdccca223a38e81ffc160e66829fdea94d8c59c2fc7156b47a0fb5，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-cbp-review-disposition.md` §2。复核人逐步手推核对了引理 3.1、4.1、4.2、5.1–5.4、命题 5.5、定理 A、B、推论 C、D、命题 E，并以四个与作者脚本不共享代码的脚本作独立数值核验（直接求积的 $\mathfrak k^\sigma_m$、不用图卡的完整边界值向量、Hermite 函数直接求积的 $\kappa^{(r)}$、$\sigma\in\{0.3,0.5,2\}$ 两链的命题 E 与本征值、沿精确 $N_k$ 的推论 D(iii)）。

处置不改任何定理、引理、命题、推论的陈述或证明的数学内容：改正「$\sum\theta_m$ 不是任何解的相位」为「不是所论多项式解的相位」（O3CR-01）；文献编号改标为未经直读的查找线索（O3CR-02）；audit_five 的排除理由改为「归结为同类未解问题」，§10 audit_two 补机制差异（O3CR-03）；§9 [B][O][A] 的证据描述与输出逐项相符，并引用完整复核的独立核验（O3CR-04、O3CR-07）；四处记录转述与承载清单（O3CR-05）；集合记号补 $u\in\mathrm{Dom}\,\mathfrak J_{\max}$、引理 5.4 第 1 步补因子 $x^{\alpha/2}$（O3CR-06）。另有作者自查三处（处置文件 §2 的 A-01–A-03）：(11) 的「等价地」改为「与振幅式合起来等价于」；§9 [K] 注明窗口最大值所乘的是 $(1.5\times10^5)^{1/2}$；Q-CONTROL 中的比值写出实测 $1.414246$。证据脚本与输出未改动（复跑逐字节一致）。冻结的审稿原件在 `route-c/evidence/route-c-o3-cbp-audited-draft.md`（sha256 205a86e0b3be95a406bf28a8a5e8f1716c88e3faef421638d1bae7c136e08d5f）。

最终独立增量复核（第 2 位代理，专属只读快照）：PASS；BLOCKER 0／MAJOR 0／MINOR 3（O3CI-01–O3CI-03）＋可选 2（O3CI-04、O3CI-05）＋信息 3（O3CI-06–O3CI-08），复核后均已文字处置；复核人判断无需再做增量复核。原报告 `route-c/reviews/route-c-o3-cbp-incremental-review.md`（sha256 94d7177e17058219ac92bc83f136dee39d5b8053080cd91db3922c1c4c9c7e77，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-cbp-review-disposition.md` §4.1。复核人确认：处置后正文相对冻结稿的 28 处改动（67 行）都对应到 O3CR、A 条目或状态行与 §11 的回填，没有未申报的改动；式号与陈述编号不变；处置触及的数学陈述（注 8.1(c)、推论 C(i) 与 §0 第 4 条的集合、引理 5.4 第 1 步、(11)）重推成立；作者脚本复跑逐字节一致。处置内容：§10 两处陈旧的复核状态（O3CI-01）；推论 D 后括注的计数与出处（O3CI-02）；台账回填与最终校验对未完成标记的统计（O3CI-03）；推荐提示词补定义域限定（O3CI-04）；§1.4 与 §0、§1.2 同步（O3CI-05）；注 8.1(c) 与 P3 补「一般」（O3CI-06）；§10 audit_five 括注改写为经 Hankel 对偶的同一转移问题（O3CI-07）；O4 台账条目的过时措辞记为 Z1 事项，本次记录不改 O4（O3CI-08）。这些修正不改任何定理、引理、命题、推论的陈述或证明的数学内容，不改式号与证据输出。
