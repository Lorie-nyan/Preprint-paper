# O3（续四）：P={2}、σ=1/2 的半局部截断向量——不相容定理（候选 (M1) 的判定）

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 1，均已文字处置，见 §11）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 4＋可选 3＋信息 1，均已文字处置，见 §11）。

本地子命题 O3-SEMILOCAL-TRUNCATION-OBSTRUCTION。正式基线 audit_twenty_seven。本文件处理 O3 的候选 (M1)：把 A-CHAIN-IS-CCM24-27 模图中的截断 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$ 拉回实际 $\mathcal P=\{2\}$、$\sigma=\frac12$ 的序列空间，判定所得向量 $b^{\{2\}}$ 是否满足 O3B 引理 D4 的前提。结论是否定的，而且是严格的：$b^{\{2\}}$ 的两条链分量都不在 $\mathrm{Dom}(T_{\max})$ 中；任何以模图阶跃函数为端点数据的候选，只要其「轨道矩」不为零，同样不在其中；$T_0$ 的任何自伴延拓都不与 $P^{\mathsf V}_\lambda$ 交换。范围：$\mathcal P=\{2\}$、$\sigma=\frac12$、一切 $\lambda>0$，且对 $W=-J^2+\rho^2N+cI$ 中任意实数 $\rho^2\ge0$、$c$ 成立。不处理候选 (b′)、(d)、实际链输入 $(\mathrm S_{\mathcal P,\sigma})$，不开展 O4 的后续子命题，不执行 Z1。复用本地已审成果 O1（[route-c-o1-archimedean-sequence-dictionary.md](o1-archimedean-sequence-dictionary.md)）、O2（[route-c-o2-modulated-chain-averaging.md](o2-modulated-chain-averaging.md)）、O3B（[route-c-o3-lc-boundary-data.md](o3-lc-boundary-data.md)），逐处标出，不重证。所用 Hermite 函数的初等性质与相干态展开由 O1 采用的母函数定义推出（§4），Poisson 尾界与一维 Sobolev 型不等式在文内证明；不引用 Plancherel–Rotach 型渐近。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

记号约定：「O3B (k)」「O3B 引理 D4」等指 O3B 的式与命题；「O1 (8)」「O2 (3)」同理；本文件自己的式号不加前缀。「O3C」指 O3 第三子命题 [route-c-o3-canonical-boundary-parameter.md](o3-canonical-boundary-parameter.md)，「O3U」指 O3 首个子命题 [route-c-o3-unified-chain-averaging.md](o3-unified-chain-averaging.md)（二者只在 §1.2、§1.4、路线比较与 §10 中引用）。后续文件可称本文件为 O3S。

## 0. 结论一览（准确量词）

**全文设定 (B).** $\mathcal P=\{2\}$，$\sigma=\frac12$，$\lambda>0$。$w$、$p_m$、$a_m=a_m(\{2\},\frac12)$、$J$ 如 O2 §1.1；$W:=-J^2+\rho^2N+cI$ 作用在 $c_{00}$ 上，$\rho^2\ge0$、$c\in\mathbb R$ 任意（O2 (2) 的阿基米德规范 $\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-\frac14$ 是其特例）；$T_0$、$T_{\max}=T_0^*$、$\Gamma=(-1)^N$、$\ell^2_r$、$U_r$、$\mathfrak J^{(r)}_0$、$\mathfrak J^{(r)}_{\max}$ 如 O3B §1.1。$V_{\{2\}}:\ell^2\to L^2_+$，$e_m\mapsto\psi_m$ 是 A-CHAIN-IS-CCM24-27 的字典在 $x$ 图像中的写法（§1.1）；模图截断 $P^{\mathsf V}_{x_0}$ 在 $x$ 图像中是乘以 $\mathbf 1_{[-x_0,x_0]}$。对 $x_0>0$ 令（系数的可计算表示见注 3.5）
$$b^{(x_0)}:=V_{\{2\}}^*\mathbf 1_{[-x_0,x_0]},\qquad b^{\{2\}}:=b^{(\lambda)}\quad(\text{候选 (M1) 的截断向量}).$$

1. **定理 A（半局部截断不相容定理；本地新证）.** 在 (B) 下：
   - (i) 对每个 $x_0>0$ 与 $r\in\{0,1\}$，$b^{(x_0),(r)}\notin\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$。特别地 $b^{\{2\}}\notin\mathrm{Dom}(T_{\max})$，且两条链分量都不在相应链的极大定义域中。
   - (ii)（轨道矩）设 $g=\sum_{i=1}^na_i\mathbf 1_{[-x_i,x_i]}$，$a_i\in\mathbb C$，$x_i>0$ 互异。按 $x\sim x'\iff x/x'\in2^{\mathbb Z}$ 分类；若某一类 $C$ 的轨道矩 $\mathfrak m_C(g):=\sum_{i\in C}a_ix_i\ne0$，则 $V_{\{2\}}^*g$ 的两条链分量都不在相应链的极大定义域中。有限阶跃函数中全部轨道矩为零者恰为 $\theta_{\mathsf V}$（$x$ 图像中 $g\mapsto g-\frac12g(\cdot/2)$）作用于有限阶跃函数的像。
   - (iii)（与截断不交换）对每个 $x_0>0$ 与满足 $u(x_0)\ne0$ 的 $u\in V_{\{2\}}(c_{00})$（例如 $u=\psi_0>0$），$V_{\{2\}}^*(\mathbf 1_{[-x_0,x_0]}u)$ 的两条链分量都不在相应链的极大定义域中。于是 CM22-L1.3 的半局部类比不成立：$P^{\rm seq}_{x_0}:=V_{\{2\}}^*P^{\mathsf V}_{x_0}V_{\{2\}}$ 把 $e_0\in\mathrm{Dom}(T_0)$ 送出 $\mathrm{Dom}(T_{\max})$；$T_0$ 的任何自伴延拓都不与 $P^{\rm seq}_{x_0}$ 交换，也不与 $\Gamma P^{\rm seq}_{x_0}\Gamma$（模图中的 Fourier 侧截断 $F_{\mathsf V}P^{\mathsf V}_{x_0}F_{\mathsf V}^{-1}$）交换。

   结论与 $x_0$ 和 $\lambda$ 的相对位置无关，也与 $(\rho^2,c)$ 无关；这与阿基米德情形截然不同：那里 $\mathbf 1_{[-x_0,x_0]}\in\mathrm{Dom}(W_{\max})$ 当且仅当 $x_0=\lambda$。$x_0=\lambda$ 时主系数 $\lambda^2-x^2$ 在截断点为零（O1 定理 C 用的正是这一点）；$x_0\ne\lambda$ 时对 $\varphi\in C_c^\infty$，$\langle\mathbf 1_{[-x_0,x_0]},W\varphi\rangle$ 含边界项 $(x_0^2-\lambda^2)(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)})$，关于 $\|\varphi\|$ 无界（§9 [S] 为其数值面）。

2. **机制：膨胀放大（引理 4.3）.** 半局部旗 $\mathcal F^{(M)}_{\mathsf V}:=\mathrm{span}\{\psi_0,\dots,\psi_M\}$ 等于 $E\,\mathcal F^{(M)}_\infty$，$E$ 在 $x$ 图像中为 $Eg(x)=\sum_{k\ge0}g(2^kx)$，$\mathcal F^{(M)}_\infty=\mathrm{span}\{h_0,h_2,\dots,h_{2M}\}$。在 $\mathcal F^{(M)}_\infty$ 中取以 $y=2^Kx_0\asymp\sqrt M$ 为中心的相干态 $\chi$，则 $f=E\chi$ 的第 $K$ 个膨胀拷贝在 $x_0$ 处贡献 $2^K\chi'(y)$，于是 $\|f\|\le(1-2^{-1/2})^{-1}$ 而 $|f'(x_0)|\ge c_0M$。另一方面数算子项在 $\mathcal F^{(M)}_{\mathsf V}$ 上只有 $o(M)$（引理 3.3，只用 $b\in\ell^2$）。阿基米德情形没有膨胀拷贝，同样的导数泛函在 $\mathcal F^{(M)}_\infty$ 上数值上只按 $M^{3/4}$ 增长（§9 [D]），论证在那里不产生矛盾，与 O1 相容。

3. **命题 B（实性；本地新证）.** 对 $L^2_+$ 中每个实值函数 $g$，$i^m\langle g,\psi_m\rangle\in\mathbb R$；故 $(V_{\{2\}}^*g)^{(r)}\in(-i)^r\mathbb R^{\mathbb N_0}$。O3B 引理 D4 的实性前提对 $b^{\{2\}}$ 及一切此类候选自动成立；但由定理 A，它对 $b^{\{2\}}$ 已无意义。

4. **命题 C（形式作用的精确式；本地新证）.**
$$(Wb^{(x_0)})_m=2\,\overline{x_0^2\psi_m'(x_0)+(\rho^2m+c+\tfrac14)\int_0^{x_0}\psi_m\,dx}=2\,\overline{\sum_{k\ge0}\Bigl[2^kx_0^2\chi_m'(2^kx_0)+(\rho^2m+c+\tfrac14)2^{-k}\int_0^{2^kx_0}\chi_m\,dt\Bigr]},$$
$\chi_m:=E^{-1}\psi_m\in\mathcal F^{(m)}_\infty$。阿基米德情形（$E=1$）由 Hermite 方程化为 $2(-i)^m[(x_0^2-\lambda^2)h_{2m}'(x_0)+4\pi^2\lambda^2\int_0^{x_0}x^2h_{2m}]$（阿基米德规范），$x_0=\lambda$ 即 O1 §5 (F) 的恒等式。

5. **推论 D（对 O3 的结论）.**
   - (a) 候选 (M1) 的自然来源被严格排除：$b^{\{2\}}$ 不在 $\mathrm{Dom}(T_{\max})$ 中，O3B 引理 D4 不适用；逐链非退化的问题因此不出现。模图的 $\eta_{\mathsf V}$ 传输 $E\mathbf 1_{[-\lambda,\lambda]}$ 同样被排除（注 5.3）。
   - (b) O3B §8.2 的 (M2) 以 CM22-T1.6(iii) 的形式（与截断及其 Fourier 共轭交换的唯一性）在 $\mathcal P=\{2\}$ 不可能成立：根本不存在与 $P^{\rm seq}_\lambda$ 交换的自伴延拓。
   - (c) 在阶跃函数层面，定理 A(ii) 的判据不能排除的恰是 $\theta_{\mathsf V}$ 的像（全部轨道矩为零者）；本文件不判定它们是否在定义域中（观察 E 的数值提示其中的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 不在）。$\theta_{\mathsf V}$ 正是 CCM24-T4.6 把阿基米德 Sonin 空间送到半局部 Sonin 空间的映射（§8）。
   - (d) 若某个向量满足 (M1)，则两条链都是极限圆（无须 $(\mathrm S_{\mathcal P,\sigma})$），O3B 引理 D4 在注 5.2 的标架图卡下成立；定理 A 说明这样的向量不能取自模图截断，只能来自其它结构。
   - (e) 与语料的关系：A-NO-COMMUTATION（`THM-COND`，以 Peetre 型局部性与 $N_{\mathsf V}$ 非局部性的数值为前提）的强形式否定，在 $\mathcal P=\{2\}$ 由定理 A(iii) 在极大定义域层面无条件地给出，且对每个 $\lambda>0$ 与任意 $(\rho^2,c)$ 成立。

6. **观察 E（$\theta_{\mathsf V}$ 像；`NUM`，不承重）.** $b_\theta:=V_{\{2\}}^*\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 的轨道矩为零，定理 A 不判定它。精确恒等式（命题 7.1）把它归结为 $[N,T^{\mathsf T}]b^\infty\in\ell^2$。数值（$\lambda=1$，阿基米德规范，$m\le1590$）：两链上 $|(Wb_\theta)_m|m^{-1/4}$ 的块内均方根稳定在 $4.74\sim4.84$，最大值 $6.80\sim6.94$，即 $(Wb_\theta)_m$ 按 $m^{1/4}$ 增长；这强烈提示 $b_\theta\notin\mathrm{Dom}(T_{\max})$，但不是证明。

**未证断点.** $\theta_{\mathsf V}$ 像（轨道矩为零的候选）的定义域归属；$|\mathcal P|\ge2$ 的推广（需要 $\mathcal P$-单位膨胀点的分离，注 6.2）；(M1) 的其它来源；(M3)、(M4) 不变。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i)（实际链的亏指数）不受本文件影响。

## 1. 对象、覆盖与输入

### 1.1 对象

**序列侧.** (B) 中的 $W$ 的非零矩阵元为 O2 (3)（把 $\rho^2$、$c$ 换成任意实数）：
$$W_{m,m}=\rho^2m+c-a_m^2-a_{m-1}^2,\qquad W_{m,m+2}=W_{m+2,m}=-a_ma_{m+1}\qquad(a_{-1}:=0).$$
$T_{\max}=T_0^*=\{u\in\ell^2:Wu\in\ell^2\}$（形式矩阵作用；O2 引理 3.1(i) 与 O3B §1.1 的论证对任意实 $\rho^2,c$ 成立）。$T_0=T^0\oplus T^1$，$\mathrm{Dom}(T_{\max})\cap\ell^2_r=U_r^{-1}\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$；对 $u\in\ell^2$ 记 $u^{(r)}:=U_r(u|_{\ell^2_r})$。由伴随的定义，$u^{(r)}\in\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$ 当且仅当泛函 $d\mapsto\langle u,Wd\rangle$ 在 $c_{00}\cap\ell^2_r$ 上有界（$Wd\in c_{00}\cap\ell^2_r$，$u-u|_{\ell^2_r}\perp\ell^2_r$）。内积在第一个变量线性（与 O3B 相同）。

**谱图像与 $x$ 图像.** $L^2_+:=\{f\in L^2(\mathbb R):f(-x)=f(x)\}$，$\langle f,g\rangle=\int_{\mathbb R}f\bar g\,dx$。
$$Uf(s):=\pi^{-1/2}\int_0^\infty f(v)v^{-1/2-is}\,dv$$
（A-THM31-PHASE 的 (P6)，CCM24-T1-S4；O1 命题 E）是 $L^2_+$ 到 $L^2(\mathbb R,ds)$ 上的酉算子（Mellin–Plancherel：$\|Uf\|^2=\pi^{-1}\cdot2\pi\int_0^\infty|f|^2=\|f\|^2$）。换元给出膨胀公式
$$U[g(t\,\cdot)](s)=t^{-1/2}t^{is}\,Ug(s)\qquad(t>0).\tag{1}$$
记 $\ell_\infty(s):=L_\infty(\frac12-is)$，$\ell_2(s):=L_2(\frac12-is)=(1-2^{-1/2}2^{is})^{-1}$，$L_{\mathsf V}:=\ell_\infty\ell_2$，$L_\infty(z)=\pi^{-z/2}\Gamma(z/2)$，$L_2(z)=(1-2^{-z})^{-1}$。$|L_{\mathsf V}(s)|^2=w(s)$（O2 (1)，$|L_v(\frac12-is)|=|L_v(\frac12+is)|$）。

**阿基米德基.** $h_n$ 如 CLASSIC-HermiteOscillator；$p^\infty_j$ 为 $|\ell_\infty|^2ds$ 的首项系数为正的实正交归一多项式（这一约定决定 $U(i^jh_{2j})=p^\infty_j\ell_\infty$ 的符号）。由 O1 命题 E 与直接的 Gamma 积分 $U(h_0)=2^{-3/4}\pi^{-1/2}\ell_\infty$，有 $U(i^jh_{2j})=p^\infty_j\ell_\infty$。记 $\mathcal F^{(M)}_\infty:=\mathrm{span}\{h_0,h_2,\dots,h_{2M}\}$，$\mathcal F_\infty:=\bigcup_M\mathcal F^{(M)}_\infty$，$V_\infty e_j:=i^jh_{2j}$（O1 的 $V$）。

**半局部基.** $\psi_m:=U^{-1}(p_mL_{\mathsf V})$，$V_{\{2\}}e_m:=\psi_m$，$\mathcal F^{(M)}_{\mathsf V}:=\mathrm{span}\{\psi_0,\dots,\psi_M\}$，$\mathcal F_{\mathsf V}:=V_{\{2\}}(c_{00})$。$\{\psi_m\}$ 规范正交。$V_{\{2\}}$ 是酉的：多项式在 $L^2(w\,ds)$ 中稠密，因为 $w\le(1-2^{-1/2})^{-2}|\ell_\infty|^2$，而阿基米德 Jacobi 系数 $a^\infty_n=\sqrt{(n+\frac12)(n+1)}\le n+1$（C-ARCH-JACOBI）给 $\int s^{2k}|\ell_\infty|^2ds\le(4k+2)^{2k}\int|\ell_\infty|^2ds$（$J_\infty^je_0$ 支撑在 $[0,j]$，$\|J_\infty v\|\le2(j+1)\|v\|$），于是 $\sum_k(\int s^{2k}w)^{-1/(2k)}=\infty$，由 CLASSIC-CarlemanDeterminacy 与 CLASSIC-MRieszDensity 得稠密。满射只在 $P^{\rm seq}_{x_0}$ 为正交投影、$F_{\mathsf V}$ 在 $L^2_+$ 上可逆与定理 A(iii) 的交换陈述中用到（$V_{\{2\}}$ 等距时 $\Pi_r$ 已是正交投影）；定理 A(i)(ii) 与 (iii) 的定义域结论只用 $V_{\{2\}}$ 是等距。

**$E$ 与 $\theta_{\mathsf V}$.** $E:=U^{-1}M_{\ell_2}U$，$\theta_{\mathsf V}:=(E^*)^{-1}=U^{-1}M_{m_{\mathsf V}}U$，$m_{\mathsf V}(s)=1-2^{-1/2-is}=1/\overline{\ell_2(s)}$（A-CHAIN-IS-CCM24-27 的 $\eta_{\mathsf V}$、$\theta_{\mathsf V}$）。$\|E\|=\sup|\ell_2|=(1-2^{-1/2})^{-1}$，$\|E^{-1}\|=1+2^{-1/2}$。由 (1) 与 $\ell_2=\sum_{k\ge0}2^{-k/2}2^{iks}$、$m_{\mathsf V}=1-2^{-1/2}2^{-is}$，在 $x$ 图像中
$$Eg(x)=\sum_{k\ge0}g(2^kx)\ (L^2\text{ 收敛}),\qquad E^{-1}g(x)=g(x)-g(2x),\qquad\theta_{\mathsf V}g(x)=g(x)-\tfrac12g(x/2).\tag{2}$$

**引理 1.1（半局部旗）.** 令 $t_{jm}:=\int p_mp^\infty_j|\ell_\infty|^2ds$。则 $t_{jm}\in\mathbb R$，$t_{jm}=0$ 当 $j>m$ 或 $j\not\equiv m\pmod2$，并且
$$\psi_m=E\chi_m,\qquad\chi_m:=\sum_{j\le m}t_{jm}\,i^jh_{2j}\in\mathcal F^{(m)}_\infty;\qquad\mathcal F^{(M)}_{\mathsf V}=E\,\mathcal F^{(M)}_\infty.\tag{3}$$
*证明.* $p_m$ 是 $m$ 次实多项式，在 $L^2(|\ell_\infty|^2ds)$ 中按 $p^\infty_j$ 展开得 $p_m=\sum_{j\le m}t_{jm}p^\infty_j$；$w$ 与 $|\ell_\infty|^2$ 都是偶函数，故 $p_m$、$p^\infty_j$ 的奇偶性为 $(-1)^m$、$(-1)^j$，奇偶不同则 $t_{jm}=0$。于是 $p_mL_{\mathsf V}=\ell_2\sum_jt_{jm}p^\infty_j\ell_\infty=\ell_2\,U(\chi_m)$，即 $\psi_m=E\chi_m$。两边都是 $M+1$ 维且 $E$ 单射，得最后一式。$\square$

**链投影与 $F_{\mathsf V}$.** 在 $L^2_+$ 上令 $F_{\mathsf V}:=V_{\{2\}}\Gamma V_{\{2\}}^*$（$F_{\mathsf V}\psi_m=(-1)^m\psi_m$），$\Pi_r:=V_{\{2\}}\mathbf 1_{\ell^2_r}V_{\{2\}}^*$。$F_\infty$ 为 Fourier 变换，$F_\infty h_n=(-i)^nh_n$（CLASSIC-HermiteOscillator）。

**引理 1.2.** 对 $\chi\in\mathcal F_\infty$，$F_{\mathsf V}(E\chi)=E(F_\infty\chi)$，从而 $\Pi_r(E\chi)=E\bigl(\frac12(\chi+(-1)^rF_\infty\chi)\bigr)$。
*证明.* $F_\infty(i^jh_{2j})=(-1)^ji^jh_{2j}$。由 (3)，$\chi_m$ 只含 $j\equiv m\pmod2$ 的项，故 $E(F_\infty\chi_m)=(-1)^mE\chi_m=(-1)^m\psi_m=F_{\mathsf V}\psi_m$；$\{\chi_m\}_{m\le M}$ 张成 $\mathcal F^{(M)}_\infty$，线性延拓即得。$\square$

**$W^{\mathsf V}$ 与 $D$.** 在 $\mathcal F_{\mathsf V}$ 上令 $W^{\mathsf V}\psi_n:=\sum_mW_{mn}\psi_m$（即 $V_{\{2\}}WV_{\{2\}}^*$），$N_{\mathsf V}\psi_n:=n\psi_n$。微分式 $S:=-i(x\partial_x+\frac12)$，$D:=x\partial_x+\frac12=iS$，
$$D^2=x^2\partial_x^2+2x\partial_x+\tfrac14=\partial_x\,x^2\partial_x+\tfrac14 .$$

### 1.2 已覆盖与准确承载

- **O3B（本地 reviewed）.** §1.1 的对象与链分解；引理 D4（选择延拓的充分条件，即 (M1) 的充分性）；注 5.2（标架图卡）；§8.2 对 (M1)–(M4) 的描述（「$\sigma=\frac12$ 时的自然来源是 A-CHAIN-IS-CCM24-27（THM）的模图：截断为 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$，把 $\mathbf 1_{(0,\lambda]}$ 经该字典送回 $\ell^2$ 即得候选。未证：它属于 $\mathrm{Dom}(T_{\max})$……」，O3B §0 第 8 条概括为「其相容性未证」）；推论 8.1（实际链：$(\mathrm S^0_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$ 时有带渐近意义的边界值；只有 $(\mathrm S_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$ 时，O3U 推论 8.1(a) 给出两链极限圆，但只有标架图卡）。本文件判定该相容性不成立。O3B 的 $\mathbf 1_{(0,\lambda]}$ 是半直线 $x$ 图像中的函数（O3B 引理 7.1(f) 的 $\iota$：$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_{[-\lambda,\lambda]}/\sqrt2$），与本文件的 $\mathbf 1_{[-\lambda,\lambda]}$ 只差常数 $\sqrt2$；按模图字面读，$\mathbf 1_{(0,\lambda]}\notin L^2(\mathbb R^\times_+,d^*u)$。所以 $b^{\{2\}}=V_{\{2\}}^*\mathbf 1_{[-\lambda,\lambda]}$ 是该候选唯一有意义的读法，与阿基米德的 $b=V^*\mathbf 1_{[-\lambda,\lambda]}$（O1 (8)）同型。O3B 命题 F 与引理 7.1–7.3 不进入本文件的证明；这里只借用引理 7.1(f) 中 $\iota$ 的约定来识别 O3B 的记号。
- **O2（本地 reviewed）.** §1.1：权 (1)、参数 (2)、矩阵 (3)、$T_0$ 与 $T_{\max}$；引理 3.1（$\Gamma$ 约化）。
- **O1（本地 reviewed）.** 定理 A（$S$ 在 $\{i^mh_{2m}\}$ 下的矩阵为 $J_\infty$）、命题 E（$U(i^jh_{2j})=p^\infty_j\ell_\infty$）、(8)(11)（$b=V^*\mathbf 1_{[-\lambda,\lambda]}$ 的坐标与递推）、定理 C（$\mathbf 1_{[-\lambda,\lambda]}\in\mathrm{Dom}(W_{\max})$）、§5 (F)（数值，只进 §9）、§4.1 的 (12)–(14)（以母函数 $e^{2\xi t-t^2}=\sum_nH_n(\xi)t^n/n!$ 定义 $H_n$ 并由此导出的递推）。
- **A-CHAIN-IS-CCM24-27（THM）.** 字典：$\mathsf G$ 为乘以 $s$，$e_k=P^{\mathsf V}_kL_{\mathsf V}$，$\eta_{\mathsf V}f\mapsto L_{\mathsf V,f}Uf$，$\theta_{\mathsf V}f\mapsto m_{\mathsf V}Uf$，$\mathcal{So}_\lambda(X_{\mathsf V},\alpha)=m_{\mathsf V}U(\mathcal{So}_\lambda(\mathbb R))$；模图 $w_{\mathsf V}$ 为逆 Mellin，截断 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$；$E_{\mathsf V}$ 压缩 $\psi^{\mathsf V}_{2n}=E_{\mathsf V}(\phi^{\mathsf V}_{2n})$。本文件的 (2)(3) 是这些内容在 $x$ 图像（$L^2_+$，$dx$）中的写法：模图 $L^2(\mathbb R^\times_+,d^*u)$ 与 $L^2_+$ 由 $f\mapsto\sqrt2\,u^{1/2}f(u)$ 酉对应，乘法算子 $\mathbf 1_{u\le\lambda}$ 在两边相同；记录写的 $\Psi_v(u)=u^{1/2}\sum_m\Phi_v(mu)$ 即 (2) 的 $E$。
- **CCM24-T1-S4（THM）.** 半局部谱测度 $dm_{\mathsf V}=|\prod_vL_v(\frac12-is)|^2ds$，$\mathsf G$ 为乘以 $s$；与 O2 (1) 的 $w$ 相同（只差正常数，不影响正交归一多项式与 Jacobi 系数）。
- **CLASSIC-HermiteOscillator、CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity（经典清单）.** 前者给 $h_n$ 的规范正交性、本征方程 $(-\partial^2+4\pi^2x^2)h_n=4\pi(n+\frac12)h_n$ 与 $F_\infty h_n=(-i)^nh_n$；后两者只用于 $V_{\{2\}}$ 的酉性。
- **C-ARCH-JACOBI（THM）.** $a^\infty_n=\sqrt{(n+\frac12)(n+1)}$（酉性论证中的矩估计；§9 [C]）。
- **CCM24-T4.6、CCM24-P4.5（THM）.** 只在 §8：$\theta_S$ 是 Sonin 空间之间的 Hilbert 同构；$\mathbb Z_p^*$-不变的局部 Sonin 空间由自反的 $\sigma_p=\epsilon_0-p^{-1}\epsilon_1$ 生成。不承重。
- **A-NO-COMMUTATION（`THM-COND`）、A-NV-NONLOCAL（`NUM`）、UNVER-PEETRE-LOCALITY、UNVER-NV-NONLOCAL-CERT（`OPEN`）.** 只作比较（推论 D(e)）；定理 A 不用它们。
- **A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY（THM）.** 半局部 Gram 矩阵在阿基米德基下为 $T_p(\mathsf G)^{-1}=|\ell_2(\mathsf G)|^2$，系数比由 Cholesky 因子给出。只在路线比较 audit_two、§7 的解释与注 3.5（$t_{jm}$ 的 Cholesky 计算，只作计算）中出现；命题 7.1 的证明与注 3.5 的推导都不用它们。
- **A-JACOBI-RESONANCE（`CONJ`）、A-SEMILOCAL-HAS-BANDS、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC（`NUM`）.** 背景与数值管线对照（§9 [A] 复现前者的数值 $0.678/0.667/0.660$）。不进入证明。
- **A-WEAK-SONIN-PHASE（`THM-COND`）、UNVER-LIMIT-CIRCLE-EXTENSION（`OPEN`）、A-CM22-EIGVEC-IS-POLYSOL（THM）.** 只在注 6.1：传输 Sonin 向量 $\theta_{\mathsf V}\xi_j$ 的轨道矩为零，定理 A 不判定 (H\*\*)。
- **CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY（THM）.** 阿基米德对照。**CLASSIC-JacobiDeficiency（经典清单）.** 经 O2 引理 3.1(iv) 给「每链亏指数为 $(0,0)$ 或 $(1,1)$」，承担推论 D(d)。
- **UNVER-C-PROLATE-REALIZATION（`OPEN`）.** 原目标；本文件不改变其子问题 (i) 的覆盖。

### 1.3 本文件证明什么、不证明什么

**证明：** 引理 1.1、1.2；引理 3.1–3.3；命题 B、命题 C（含注 3.5 的系数表示）；引理 4.1–4.3；定理 A（含 (i)(ii)(iii) 及 (ii) 的逆向刻画）；注 5.3（$\eta_{\mathsf V}$ 传输）；推论 D；命题 7.1（精确恒等式）。

**不证明：** $\theta_{\mathsf V}$ 像的定义域归属（观察 E 只是数值）；$|\mathcal P|\ge2$ 或 $\sigma\ne\frac12$；实际链的亏指数；(M1) 的其它来源；(M3)、(M4)；O4 的后续子命题；Z1。

数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它。

| 记录或成果 | 状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| O3B §1.1、引理 D4、注 5.2、§8.2、推论 8.1、引理 7.1(f) | 本地 reviewed | proofs/route-c-o3-lc-boundary-data.md | 对象、链分解、(M1) 的表述与充分性；实际链图卡的条件性（推论 8.1）；$\iota$ 的约定（引理 7.1(f)，只用于识别 $\mathbf 1_{(0,\lambda]}$） | 是（对象与问题表述；引理 D4 与注 5.2 承担推论 D(d)）；推论 8.1、引理 7.1(f) 否 |
| O2 §1.1（(1)(2)(3)）、引理 3.1 | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 实际权、矩阵、$T_0$、$T_{\max}$ | 是 |
| O1 定理 A、命题 E、(8)(11)、定理 C、§4.1 的 (12)–(14) | 本地 reviewed | proofs/route-c-o1-archimedean-sequence-dictionary.md | $U(i^jh_{2j})=p^\infty_j\ell_\infty$、$S$ 的矩阵、Hermite 递推与母函数 | 是（§1.1、引理 3.1、§4）；定理 C 只作对照 |
| O3C 引理 3.1；O3U 推论 8.1(a) 与 §8 的 $(\mathrm S_{\mathcal P,\sigma})$ | 本地 reviewed | proofs/route-c-o3-canonical-boundary-parameter.md；proofs/route-c-o3-unified-chain-averaging.md | 路线 audit_five 的边界模（类 (L)）；实际链亏指数与图卡的条件性；§10 的剩余断点 | 否（只在 §1.2、audit_five 与 §10） |
| A-CHAIN-IS-CCM24-27 | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | 字典、模图、截断、$\eta_{\mathsf V}$、$\theta_{\mathsf V}$ | 是（问题表述；(2)(3) 在本文件内由 (1) 重新推出） |
| CCM24-T1-S4 | THM | arXiv:2310.18423v2 Thm 1（引言；式 (7)=(47)、(6)=(48)，证明见 Prop 4.1、4.2） | 半局部谱测度、$U$ | 是 |
| CLASSIC-HermiteOscillator | 经典清单 | 91-SOURCES.md（Folland 第 1 章；Stein–Shakarchi 第 5 章） | $h_n$ 规范正交、本征方程、$F_\infty h_n=(-i)^nh_n$ | 是 |
| CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity | 经典清单 | 91-SOURCES.md（Akhiezer 第 2 章；Schmüdgen 第 4、6 章） | 多项式稠密，$V_{\{2\}}$ 酉 | 是（只在定理 A(iii) 的交换陈述） |
| C-ARCH-JACOBI | THM | route-c/legacy/attempts/variation/weight-variation.md §6 | $a^\infty_n\le n+1$ | 是（只在酉性的矩估计） |
| CCM24-T4.6、CCM24-P4.5 | THM | arXiv:2310.18423v2 Thm 4.6、Prop 4.5 | Sonin 路线 | 否（§8 解释） |
| A-NO-COMMUTATION、A-NV-NONLOCAL、UNVER-PEETRE-LOCALITY、UNVER-NV-NONLOCAL-CERT | `THM-COND`、`NUM`、`OPEN`、`OPEN` | route-a/legacy/attempts/semilocal/moments-and-integrality.md 引理 C、推论 C1、E1、定理 E §4.2；route-a/legacy/attempts/finite/certificate-audit.md §1 | 比较 | 否 |
| A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY | THM | route-a/legacy/attempts/semilocal/single-prime-resonance.md Lemma 1.1、Thm 1–4、Note 4.1 | 路线 audit_two；注 3.5（只作计算） | 否 |
| A-JACOBI-RESONANCE、A-SEMILOCAL-HAS-BANDS、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、CCM24-GAP-ANS | `CONJ`、`NUM`、`OPEN` | route-a/legacy/attempts/semilocal/sonin-weak-form.md 定理 4.2、命题 4.3；plancherel-rotach-bands.md 命题 8、10，定理 9；CCM24 §4 | 背景、管线对照 | 否 |
| A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION、A-CM22-EIGVEC-IS-POLYSOL | `THM-COND`、`OPEN`、THM | sonin-weak-form.md 命题 5.4、5.6 | 注 6.1 | 否 |
| CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、CLASSIC-JacobiDeficiency | THM、经典清单 | cm22.txt；shared/legacy/attempts/extension-flow.md Sec 3；91-SOURCES.md | 阿基米德对照；每链亏指数为 $(0,0)$ 或 $(1,1)$ | 部分：CLASSIC-JacobiDeficiency 经 O2 引理 3.1(iv) 承担推论 D(d)；其余只作阿基米德对照 |
| C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT | THM | [Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `prop:gramidentity`、`eq:gramidentity`；[Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `thm:arcsine`（§12 完整证明） | 比值公式 $a_n/\alpha_n=\sqrt{d_n/d_{n+1}}$ 与 $d_n\to d_\infty>0$，合起来给 $a_m/\alpha_m\to1$（经 O2 §1.2） | 否（只在 §2 的 audit_seven 一格） |
| CCM24-P2.4、CCM24-ALG-N、A-THM31-PHASE | THM | CCM24 Prop 2.4；shared/legacy/attempts/prolate-restriction.md Sec 2；sonin-weak-form.md Remark 1.2 | 归一化（$\lambda_{\rm a}^2=8\pi\lambda^2$、$U$ 的式 (P6)、相位 $(\pm i)^n$） | 否（经 A-CHAIN-IS-CCM24-27 与 O1） |
| CLASSIC-BakerLinearForms | 经典清单 | 91-SOURCES.md | 只在注 6.2 点名 | 否 |
| UNVER-C-PROLATE-REALIZATION | `OPEN` | route-c/legacy/attempts/variation/weight-variation.md §7 | 原目标 | 目标，不是输入 |
| Plancherel–Rotach 型渐近、Mehler 核 | 经典，不在 91-SOURCES | — | 不用 | 否 |
| 背景：Mellin–Plancherel、换元、逐项求导（局部一致收敛）、Cauchy–Schwarz、Bessel 不等式、控制收敛、$n!\ge(n/e)^n$、伴随与正交投影的定义、Gamma 积分 $\int_0^\infty e^{-\pi v^2}v^{a-1}dv=\frac12\pi^{-a/2}\Gamma(\frac a2)$、von Neumann 亏指数理论的基本事实（亏指数 $(0,0)$ 的闭对称算子自伴） | 背景 | — | 全文 | 是 |

## 2. 路线比较

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 结论／断点 |
|---|---|---|---|---|---|
| audit_one：半局部基在 $x_0$ 处的渐近 | 由命题 C 直接求 $(Wb)_m$ 的尾部 | $\psi_m$ 在固定 $x_0$ 的 Plancherel–Rotach 型渐近 | 需对每个固定 $x_0$ 的逐点渐近（输入不可得） | 无（若输入可得且足够精确，可对一切 $x_0$ 作判定） | 阻断：半局部链没有可用的 Plancherel–Rotach 型渐近（A-SEMILOCAL-HAS-BANDS（`NUM`）与 CCM24-GAP-ANS（`OPEN`）的 note；这是数值证据支持的判断，不是定理）；$\psi_m$ 在 $x_0$ 附近含多个波数（§9 的探查） |
| audit_two：阿基米德坐标共轭 | $W^{\mathsf V}=EAE^{-1}$，$A=W^\infty+\rho^2(N_G-N_\infty)$ 在 $\mathcal F_\infty$ 上；$\mathrm{Dom}(W^{\mathsf V}_{\max})=\theta_{\mathsf V}\mathrm{Dom}(A^*)$ | (2)(3)；A-GRAM-IS-INVERSE-MULTIPLIER（$G=\vert \ell_2(\mathsf G)\vert ^2$） | $\Vert T\Vert \le1+2^{-1/2}$ | $N_G-N_\infty$ 无界，与 $N$ 同阶（数值与相空间图像都显示 $T$ 在指标上按倍数窗口扩散；本文件不证明这一点） | 精确，但判定需要 $N_G-N_\infty$ 的细节；对 $\theta_{\mathsf V}$ 像给出命题 7.1 |
| audit_three：对偶＋膨胀放大（**选择**） | 在 $\mathcal F^{(M)}_{\mathsf V}=E\mathcal F^{(M)}_\infty$ 中取相干态检验函数；$D^2$ 的边界项给 $\gtrsim M$，数算子项只有 $o(M)$ | (1)(2)(3)；O1 的 Hermite 递推与母函数；CLASSIC-HermiteOscillator | 只用 $\mathcal F_{\mathsf V}\subset\mathrm{Dom}(T_0)$ 与系数平方可和 | 只判定轨道矩非零者；对 $\theta_{\mathsf V}$ 像不敏感 | 定理 A；无断点 |
| audit_four：Sonin 空间刻画（CCM24-T4.6、CCM24-P4.5） | $\theta_{\mathsf V}$ 把 $\mathcal{So}_\lambda(\mathbb R)$ 送到 $\mathcal{So}_\lambda(X_{\mathsf V})$ | 字典 | 不涉及定义域（只作解释） | $\theta_{\mathsf V}$ 不与 $W$ 交错（命题 7.1 的缺陷项） | 解释哪些候选不能被放大判据排除（§8），本身不给出定义域信息 |
| audit_five：Levinson 边界模 | $\mathrm{Dom}\,\mathfrak J_{\max}$ 中向量的尾部落在二维边界模中（O3C 引理 3.1） | $(\mathrm S^0_{\{2\},1/2})$ 与 $b$ 的尾部渐近 | 类 (L) | 条件式 | 阻断：需要 audit_one 的渐近 |
| audit_six：对 $q=p^{-1/2}$ 的扰动 | 形式作用的一阶变分 | Bargmann 矩阵元（A-GRAM-IS-INVERSE-MULTIPLIER 定理 2） | 只在 $q=0$ 的小邻域内（形式一阶） | 局部参数 | 不能推出 $p=2$；不选 |
| audit_seven：Friedrichs | 半有界延拓 | — | — | $T_0$ 不下有界：实际链 $a_m/\alpha_m\to1$（O2 §1.2 所引 C-PRIME2 记录），故 $\langle We_m,e_m\rangle=W_{m,m}\to-\infty$（同 O3B 命题 D3(e) 的论证） | 不适用，不使用 |

机制不同且适用的路线有两条：阿基米德坐标中的算子共轭（audit_two）与对偶加旗内检验函数（audit_three）；audit_four 是解释性的。直接渐近（audit_one）是自然的第三条路线，但其准确输入（半局部基在固定点的渐近）不可得（A-SEMILOCAL-HAS-BANDS、CCM24-GAP-ANS 的 note，`NUM` 证据），故判为阻断；audit_five 依赖 audit_one 的渐近，audit_six 只给局部参数结果，audit_seven 不适用。适用路线不足三条，原因即此（按共同执行规则说明，不凑数）。audit_three 的优势：完全不需要半局部链或半局部基的渐近，只用 $E$ 的显式结构与阿基米德 Hermite 代数；代价是它只看到「被膨胀放大」的部分，即轨道矩，对轨道矩为零的候选（$\theta_{\mathsf V}$ 像）不作判定，那一部分属于 audit_two 的阿基米德尺度问题（§7）。

**Q 检验.**
- *对照组（Q-CONTROL）.*
  - 逻辑对照：定理 A 的结论在阿基米德情形是假的（O1 定理 C：$\mathbf 1_{[-\lambda,\lambda]}\in\mathrm{Dom}(W_{\max})$），所以证明必须在某处用到 $E\ne1$。用到之处恰是引理 4.3 主项中的因子 $2^K$，它来自 $E\chi$ 的第 $K$ 个膨胀拷贝；$E=1$ 时相干态在 $y\gg x_0$ 处，对 $\chi'(x_0)$ 的贡献是 Gauss 小量。
  - 数值对照（§9）：阿基米德链的系数与 O1 (8)(11) 一致，$\sum|Wb|^2$ 复现 O1 §5 (F) 的 $594.50\to613.53$；阿基米德阶跃扫描只在 $x_0=\lambda$ 平方可和；导数泛函在阿基米德旗上按 $2.59M^{3/4}$、在半局部旗上按 $\asymp M^{5/4}$ 增长。
- *独立性（Q-INDEP）.* 证明只用字典、$E$ 的显式式、Hermite 代数、Poisson 尾界与系数的平方可和性；不用半局部链的任何渐近，不用任何 `CONJ`、`NUM` 记录，不用 $(\mathrm S_{\mathcal P,\sigma})$。
- *循环性（Q-CIRCULAR）.* 候选向量由截断直接定义，不由谱数据定义；检验函数显式给出；结论不以任何延拓的存在或性质为前提。
- *等变性（Q-EQUIVARIANT）.*
  - $\Gamma$／$F_{\mathsf V}$：逐链陈述，链投影由引理 1.2 写成 $E$ 与 $F_\infty$ 的组合。
  - 膨胀：$E$、$\theta_{\mathsf V}$ 与 $2^{\mathbb Z}$ 膨胀交换，定理 A(ii) 的轨道分类正是膨胀等变的。
  - 复共轭：命题 B。
  - 参数：结论对一切 $(\rho^2,c)$ 与 $x_0$ 成立，$\lambda$ 只经 $(\rho^2,c)$ 出现。

## 3. 函数侧的形式作用

**引理 3.1（$\mathcal F_{\mathsf V}$ 的正则性与 $\mathsf G$ 的作用）.** 设 $\chi\in\mathcal F_\infty$，$f:=E\chi$。
- (a) $f\in C^\infty((0,\infty))$，$f^{(\ell)}(x)=\sum_{k\ge0}2^{k\ell}\chi^{(\ell)}(2^kx)$，级数在每个 $[\delta,\infty)$ 上一致收敛。
- (b) 存在 $C=C(\chi)$，使 $0<x\le1$ 时 $|f(x)|\le C(1+\log_2\frac1x)$，$|f'(x)|\le C/x$，$|f''(x)|\le C/x^2$。
- (c) $Sf=E(S\chi)$ 在 $(0,\infty)$ 上逐点成立，且 $U(Sf)=s\,Uf$。特别地 $S\psi_m=a_m\psi_{m+1}+a_{m-1}\psi_{m-1}$ 逐点成立，并且对每个 $f\in\mathcal F_{\mathsf V}$，在 $(0,\infty)$ 上逐点
$$W^{\mathsf V}f=D^2f+\rho^2N_{\mathsf V}f+cf.\tag{4}$$

*证明.* (a) $\chi=P(x)e^{-\pi x^2}$，$P$ 为偶多项式，故对每个 $\ell$ 有 $|\chi^{(\ell)}(t)|\le C_\ell e^{-\pi t^2/2}$。$x\ge\delta$ 时第 $k$ 项不超过 $C_\ell2^{k\ell}e^{-\pi4^k\delta^2/2}$，关于 $k$ 可和，各阶导数级数一致收敛，可逐项求导。

(b) 对 $0<x\le1$ 令 $k_x:=\lfloor\log_2(1/x)\rfloor$，则 $2^kx\le1$ 当且仅当 $k\le k_x$，而 $k>k_x$ 时 $t_n:=2^{k_x+1+n}x\ge2^n$（$n:=k-k_x-1$）。于是
$|f(x)|\le(k_x+1)\|\chi\|_\infty+\sum_{n\ge0}\sup_{t\ge2^n}|\chi(t)|$，
$|f'(x)|\le\sum_{k\le k_x}2^k\|\chi'\|_\infty+x^{-1}\sum_{n\ge0}t_n|\chi'(t_n)|\le x^{-1}\bigl(2\|\chi'\|_\infty+\sum_{n\ge0}\sup_{t\ge2^n}t|\chi'(t)|\bigr)$，
$f''$ 同理（权 $4^k\le4/x^2$ 与 $t_n^2|\chi''(t_n)|$）。

(c) 链式法则给 $x\partial_x[\chi(2^kx)]=(t\partial_t\chi)(2^kx)$，即 $S$ 与膨胀交换；由 (a)，$Sf=\sum_k(S\chi)(2^k\cdot)=E(S\chi)$。由 O1 定理 A，$S\chi\in\mathcal F_\infty$，且 $S(i^jh_{2j})=a^\infty_{j-1}i^{j-1}h_{2j-2}+a^\infty_ji^{j+1}h_{2j+2}$，与 $s\,p^\infty_j\ell_\infty$ 的三项递推一致，由 $U(i^jh_{2j})=p^\infty_j\ell_\infty$ 得 $U(S\chi)=sU\chi$。故 $U(Sf)=\ell_2U(S\chi)=s\,\ell_2U\chi=s\,Uf$。取 $f=\psi_m$：$U(S\psi_m)=s\,p_mL_{\mathsf V}=(a_mp_{m+1}+a_{m-1}p_{m-1})L_{\mathsf V}$，两边在 $(0,\infty)$ 上连续，故逐点相等。再用一次得 $D^2\psi_n=-S^2\psi_n=-a_na_{n+1}\psi_{n+2}-(a_n^2+a_{n-1}^2)\psi_n-a_{n-1}a_{n-2}\psi_{n-2}$，与 O2 (3) 比较得 $W^{\mathsf V}\psi_n=D^2\psi_n+(\rho^2n+c)\psi_n$，线性延拓得 (4)。$\square$

**引理 3.2（Green 恒等式）.** 设 $x_0>0$，$f\in\mathcal F_{\mathsf V}$，$u\in C^2((0,x_0])$ 且 $x\to0^+$ 时 $u$、$xu'$、$x^2u''$ 都是 $O(1+|\log x|)$。则（各积分绝对收敛）
$$\int_0^{x_0}u\,D^2f\,dx=x_0^2\bigl[u(x_0)f'(x_0)-u'(x_0)f(x_0)\bigr]+\int_0^{x_0}(D^2u)f\,dx .\tag{5}$$
特别地（$u\equiv1$）$\int_0^{x_0}D^2f\,dx=x_0^2f'(x_0)+\frac14\int_0^{x_0}f\,dx$。

*证明.* $D^2g=(x^2g')'+g/4$。对 $0<\delta<x_0$ 两次分部积分，
$\int_\delta^{x_0}u\,D^2f-\int_\delta^{x_0}(D^2u)f=\bigl[x^2(uf'-u'f)\bigr]_\delta^{x_0}$。
由引理 3.1(b)（$f=E\chi$），$\delta^2f'(\delta)=O(\delta)$、$f(\delta)=O(1+|\log\delta|)$；连同对 $u$ 的假设，$\delta\to0$ 时 $\delta$ 处的边界项趋于零。$D^2f=x^2f''+2xf'+f/4$ 与 $D^2u$ 都是 $O(1+|\log x|)$，与 $u$、$f$ 的乘积在 $(0,x_0]$ 上可积。$\square$

**推论 3.2′（泛函式）.** 设 $g=\mathbf 1_{[-x_0,x_0]}u$（$u$ 偶延拓，满足引理 3.2 的假设且 $u\in L^2(0,x_0)$），$f\in\mathcal F_{\mathsf V}$。则
$$\langle g,W^{\mathsf V}f\rangle=2\,\overline{x_0^2\bigl[\bar u(x_0)f'(x_0)-\bar u'(x_0)f(x_0)\bigr]+\int_0^{x_0}(D^2\bar u)f\,dx}+c\langle g,f\rangle+\rho^2\langle g,N_{\mathsf V}f\rangle .\tag{6}$$
*证明.* 由 (4)，$W^{\mathsf V}f$、$N_{\mathsf V}f$、$f$ 都在 $L^2$ 中，故 $D^2f\in L^2$ 且 $\langle g,W^{\mathsf V}f\rangle=\langle g,D^2f\rangle+\rho^2\langle g,N_{\mathsf V}f\rangle+c\langle g,f\rangle$。$f$、$g$ 为偶函数，$D^2$ 系数为实，$\langle g,D^2f\rangle=2\int_0^{x_0}u\,\overline{D^2f}=2\,\overline{\int_0^{x_0}\bar uD^2f}$，再对 $\bar u$ 用 (5)。$\square$

**引理 3.3（数算子项为 $o(M)$）.** 对 $g\in L^2_+$ 令 $\gamma_m:=\langle g,\psi_m\rangle$（由 Bessel 不等式 $(\gamma_m)\in\ell^2$），
$$\varepsilon_M(g):=\Bigl(\sum_{m\le M}(m/M)^2|\gamma_m|^2\Bigr)^{1/2}.$$
则 $\varepsilon_M(g)\to0$，且对 $f\in\mathcal F^{(M)}_{\mathsf V}$ 有 $|\langle g,N_{\mathsf V}f\rangle|\le M\varepsilon_M(g)\|f\|$。

*证明.* $f=\sum_{m\le M}f_m\psi_m$，$\langle g,N_{\mathsf V}f\rangle=\sum_{m\le M}m\bar f_m\gamma_m$，Cauchy–Schwarz 给不等式。又 $\varepsilon_M(g)^2\le M^{-1}\sum_{m\le\sqrt M}|\gamma_m|^2+\sum_{m>\sqrt M}|\gamma_m|^2\to0$。$\square$

**命题 B（实性）.** 对每个实值 $g\in L^2_+$ 与每个 $m$，$i^m\langle g,\psi_m\rangle\in\mathbb R$。因此 $u:=V_{\{2\}}^*g$ 满足 $u^{(r)}\in(-i)^r\mathbb R^{\mathbb N_0}$；若 $u^{(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$，则 $\langle\mathfrak J_{\max}u^{(r)},u^{(r)}\rangle\in\mathbb R$。

*证明.* 对实 $s$，$L_v(\frac12+is)=\overline{L_v(\frac12-is)}$，$p_m$ 实且奇偶性为 $(-1)^m$，故 $e_m(-s):=p_m(-s)L_{\mathsf V}(-s)=(-1)^m\overline{e_m(s)}$。$g$ 实时由定义 $\overline{Ug(s)}=Ug(-s)$。于是 $z:=\langle g,\psi_m\rangle=\int Ug\,\overline{e_m}\,ds$ 满足 $\bar z=\int Ug(-s)e_m(s)ds=(-1)^m\int Ug(s')\overline{e_m(s')}ds'=(-1)^mz$，即 $i^mz\in\mathbb R$。$u^{(r)}_j=(-1)^ju_{2j+r}\in(-1)^j(-i)^{2j+r}\mathbb R=(-i)^r\mathbb R$。最后一句因 $\mathfrak J$ 为实矩阵。$\square$

**命题 C（形式作用的精确式）.** 对 $x_0>0$ 与每个 $m$，
$$(Wb^{(x_0)})_m=2\,\overline{x_0^2\psi_m'(x_0)+(\rho^2m+c+\tfrac14)\int_0^{x_0}\psi_m\,dx}
=2\,\overline{\sum_{k\ge0}\Bigl[2^kx_0^2\chi_m'(2^kx_0)+(\rho^2m+c+\tfrac14)2^{-k}\!\int_0^{2^kx_0}\!\chi_m\,dt\Bigr]}.\tag{7}$$

*证明.* $(Wb)_m=\sum_nW_{mn}b_n$（有限和）$=\sum_nW_{nm}\langle\mathbf 1_{[-x_0,x_0]},\psi_n\rangle=\langle\mathbf 1_{[-x_0,x_0]},W^{\mathsf V}\psi_m\rangle$（$W$ 为实对称），再用 (6)（$u\equiv1$）与 $N_{\mathsf V}\psi_m=m\psi_m$、$\langle\mathbf 1_{[-x_0,x_0]},\psi_m\rangle=2\overline{\int_0^{x_0}\psi_m}$。第二式由 (3) 与引理 3.1(a)。$\square$

**注 3.4（阿基米德对照）.** $E=1$、$\chi_m=i^mh_{2m}$、阿基米德规范下 $\rho^2m+c+\frac14=2\pi\lambda^2(4m+1)$，Hermite 方程给 $2\pi(4m+1)\int_0^{x_0}h_{2m}=-h_{2m}'(x_0)+4\pi^2\int_0^{x_0}x^2h_{2m}$，于是 $(W^\infty b^\infty)_m=2(-i)^m[(x_0^2-\lambda^2)h_{2m}'(x_0)+4\pi^2\lambda^2\int_0^{x_0}x^2h_{2m}]$：导数项的系数 $x_0^2-\lambda^2$ 在 $x_0=\lambda$ 处为零，余下的是 $L^2$ 函数 $(2\pi\lambda x)^2\mathbf 1_{[-\lambda,\lambda]}$ 的系数（O1 §5 (F)）。半局部情形 (7) 的第 $k$ 个膨胀拷贝带来系数 $2^kx_0^2$ 与 $2^{-k}$ 的不匹配，没有任何 $x_0$ 能使全部拷贝的导数项同时相消；§4 把这一点变成严格的下界。

**注 3.5（$b^{(x_0)}$ 的系数表示；本次记录提示词第一项）.** 由 $\langle\mathbf 1_{[-x_0,x_0]},\psi_m\rangle=2\overline{\int_0^{x_0}\psi_m}$、(3) 与 $U\mathbf 1_{[-x_0,x_0]}(s)=\pi^{-1/2}x_0^{1/2-is}/(\frac12-is)$，
$$b^{(x_0)}_m=2\sum_{j\le m}t_{jm}(-i)^j\sum_{k\ge0}2^{-k}\int_0^{2^kx_0}h_{2j}(t)\,dt=\pi^{-1/2}\int_{\mathbb R}\frac{x_0^{1/2-is}}{\frac12-is}\,\overline{p_m(s)L_{\mathsf V}(s)}\,ds,$$
$b^{\{2\}}=b^{(\lambda)}$。两式都可直接计算。第一式中的 $t_{jm}$ 由 Gram 矩阵 $G:=(\int p^\infty_ip^\infty_jw\,ds)_{i,j}=V_\infty^*E^*EV_\infty$ 的 Cholesky 分解 $G=LL^{\mathsf T}$ 给出：$T^{\mathsf T}=L^{-1}$，即 $t_{jm}=(L^{-1})_{mj}$（因 $T^{\mathsf T}GT=I$，$T=(t_{jm})$ 是对角元为正的上三角阵；与 A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 的 Cholesky 结构一致，只作计算，不承重）。第二式是 §9 的脚本所用的谱侧求积。完整复核按第一式以 Gram–Cholesky 独立计算，与按第二式的作者数据逐位一致（复核报告 §4.3）。

## 4. 放大引理

记 $H_L:=\mathrm{span}\{h_n:n\le L\}$。

**引理 4.1（Hermite 函数的初等性质）.** 对一切 $n\ge0$：
- (a) $xh_n=\frac1{2\sqrt\pi}(\sqrt nh_{n-1}+\sqrt{n+1}h_{n+1})$，$h_n'=\sqrt\pi(\sqrt nh_{n-1}-\sqrt{n+1}h_{n+1})$；
- (b) $\sup|h_n|\le(4\pi(n+\frac12))^{1/4}$，$\sup|h_n'|\le C_1(n+2)^{3/4}$，$C_1:=2\sqrt\pi(4\pi)^{1/4}$；
- (c) 对 $g\in H_L$：$g'\in H_{L+1}$，$\|g'\|\le(4\pi(L+\frac12))^{1/2}\|g\|$，且对一切 $j\ge0$，$\|x^jg\|\le((L+j)/\pi)^{j/2}\|g\|$，从而对 $X>0$，$\int_X^\infty|g|^2\le((L+j)/(\pi X^2))^j\|g\|^2$；
- (d) 对 Schwartz 函数 $v$ 与 $x\in\mathbb R$：$|v(x)|^2\le2\|v\|_{L^2(x,\infty)}\|v'\|_{L^2(x,\infty)}$，以及 $\sup|v|^2\le\|v\|\|v'\|$。

*证明.* (a) O1 §4.1 的 (12)–(14) 由母函数导出 $\varphi_n$ 的递推 $\xi\varphi_n=\sqrt{n/2}\varphi_{n-1}+\sqrt{(n+1)/2}\varphi_{n+1}$、$\varphi_n'=\sqrt{n/2}\varphi_{n-1}-\sqrt{(n+1)/2}\varphi_{n+1}$，代入 $h_n(x)=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}x)$（O1 第 146 行）即得。(d) $|v(x)|^2=-\int_x^\infty(|v|^2)'\le2\int_x^\infty|v||v'|$；对 $(-\infty,x]$ 同理，两式相加得第二式。(b) $\|h_n'\|^2=\langle-h_n'',h_n\rangle\le\langle(-\partial^2+4\pi^2x^2)h_n,h_n\rangle=4\pi(n+\frac12)$，由 (d) 得第一式；第二式由 (a) 与第一式。(c) 由 (a)，$g'\in H_{L+1}$，$\|g'\|^2\le\langle(-\partial^2+4\pi^2x^2)g,g\rangle\le4\pi(L+\frac12)\|g\|^2$。乘以 $x$ 把 $H_L$ 映入 $H_{L+1}$：对 $g=\sum_{n\le L}g_nh_n$，$xg=\frac1{2\sqrt\pi}(\sum_n\sqrt{n+1}g_{n+1}h_n+\sum_n\sqrt ng_{n-1}h_n)$，范数不超过 $\frac{\sqrt L+\sqrt{L+1}}{2\sqrt\pi}\|g\|\le\sqrt{(L+1)/\pi}\|g\|$；迭代 $j$ 次得 $\|x^jg\|\le\prod_{i=1}^j\sqrt{(L+i)/\pi}\,\|g\|$。最后 $\int_X^\infty|g|^2\le X^{-2j}\|x^jg\|^2$。$\square$

**引理 4.2（相干态与 Poisson 尾界）.** 对 $\alpha=a+ib\in\mathbb C$ 令 $c_n(\alpha):=e^{-|\alpha|^2/2}\alpha^n/\sqrt{n!}$，
$$\Psi_\alpha(x):=2^{1/4}\exp\bigl(-\pi(x-a/\sqrt\pi)^2+2i\sqrt\pi\,bx-iab\bigr).$$
- (a) $\sum_nc_n(\alpha)h_n=\Psi_\alpha$（逐点绝对收敛，亦在 $L^2$ 中），$\sum_n|c_n|^2=1$；$|\Psi_\alpha(x)|=2^{1/4}e^{-\pi(x-a/\sqrt\pi)^2}$，$\Psi_\alpha'=(-2\pi(x-a/\sqrt\pi)+2i\sqrt\pi b)\Psi_\alpha$；$F_\infty\Psi_\alpha=\Psi_{-i\alpha}$；偶部 $\Psi^{\rm ev}_\alpha(x):=\frac12(\Psi_\alpha(x)+\Psi_\alpha(-x))=\sum_{n\text{ 偶}}c_nh_n$。
- (b) 设 $\mu:=|\alpha|^2>0$，$0<\epsilon<1$，整数 $n_0\ge\mu/(1-\epsilon)$。则 $n\ge n_0$ 时 $|c_{n+1}|^2\le(1-\epsilon)|c_n|^2$，且 $|c_{n_0}|^2\le e^{-\gamma_\epsilon\mu}$，$\gamma_\epsilon:=g(1/(1-\epsilon))>0$，$g(t):=1-t+t\log t$。

*证明.* (a) 由母函数 $\sum_nH_n(\xi)t^n/n!=e^{2\xi t-t^2}$（对一切复 $t$ 绝对收敛）与 $\varphi_n=(2^nn!\sqrt\pi)^{-1/2}H_ne^{-\xi^2/2}$，取 $t=\alpha/\sqrt2$：$\sum_n\frac{\alpha^n}{\sqrt{n!}}h_n(x)=(2\pi)^{1/4}\pi^{-1/4}\exp(-\frac{\xi^2}2+\sqrt2\alpha\xi-\frac{\alpha^2}2)$，$\xi=\sqrt{2\pi}x$。乘以 $e^{-|\alpha|^2/2}$ 并整理指数：$-\frac{\xi^2}2+\sqrt2\alpha\xi-\frac{\alpha^2+|\alpha|^2}2=-\frac{(\xi-\sqrt2a)^2}2+i\sqrt2b\xi-iab$，代回 $\xi$ 即 $\Psi_\alpha$。部分和在 $L^2$ 中收敛（系数平方可和、$h_n$ 规范正交），其 $L^2$ 极限与逐点极限相同。$F_\infty$ 一式由 $c_n(\alpha)(-i)^n=c_n(-i\alpha)$；偶部由 $h_n(-x)=(-1)^nh_n(x)$。(b) 比值为 $\mu/(n+1)\le\mu/n_0\le1-\epsilon$。由 $n!\ge(n/e)^n$，$|c_n|^2=e^{-\mu}\mu^n/n!\le\exp(-\mu\,g(n/\mu))$；$g(1)=0$，$g'(t)=\log t\ge0$（$t\ge1$），故 $n_0/\mu\ge1/(1-\epsilon)$ 时 $g(n_0/\mu)\ge\gamma_\epsilon>0$。$\square$

**引理 4.3（膨胀放大）.** 固定 $x_0>0$、$\theta_*\in(\frac12,1)$、$\epsilon\in(0,\frac12]$。对 $K\in\mathbb N$ 令
$$y:=2^Kx_0,\quad\alpha:=\sqrt\pi\,y(1+i\theta_*),\quad\mu:=|\alpha|^2=\pi(1+\theta_*^2)y^2,\quad M:=\Bigl\lceil\frac{\mu}{2(1-\epsilon)}\Bigr\rceil,$$
$$\chi:=\sum_{n\text{ 偶},\,n\le2M}c_n(\alpha)h_n\in\mathcal F^{(M)}_\infty,\qquad f:=E\chi\in\mathcal F^{(M)}_{\mathsf V}.$$
则：
- (a) $\|\chi\|\le1$，$\|f\|\le(1-2^{-1/2})^{-1}$，$\|\Pi_rf\|\le\|f\|$；
- (b) $f'(x_0)=2^K(\Psi^{\rm ev}_\alpha)'(y)+R_K$，其中 $|2^K(\Psi^{\rm ev}_\alpha)'(y)|\ge2^{1/4}\pi y^2x_0^{-1}(\theta_*-3e^{-4\pi y^2})$，$R_K\to0$（$K\to\infty$）；
- (c) $(\Pi_rf)'(x_0)=\frac12f'(x_0)+R'_K$，$R'_K\to0$（$r=0,1$）；
- (d) $\sup_K(|f(x_0)|+|(\Pi_rf)(x_0)|)<\infty$；
- (e) 因此对任意 $c_0<2^{1/4}\theta_*(1-\epsilon)/((1+\theta_*^2)x_0)$，存在 $K_0$，使 $K\ge K_0$ 时 $|(\Pi_rf)'(x_0)|\ge c_0M$（$r=0,1$），$|f'(x_0)|\ge2c_0M$。

*证明.* 记 $y_k:=2^kx_0$，$\tau:=\Psi^{\rm ev}_\alpha-\chi=\sum_{n\text{ 偶},\,n>2M}c_nh_n$。由 $M$ 的定义，$2M\ge\mu/(1-\epsilon)$，$\pi y^2=\mu/(1+\theta_*^2)>2(1-\epsilon)(M-1)/(1+\theta_*^2)$。

(a) $\|\chi\|^2\le\sum_n|c_n|^2=1$；$\|E\|=(1-2^{-1/2})^{-1}$；$\Pi_r$ 是正交投影。

尾项的一致界. 由引理 4.1(b) 与 4.2(b)（$n_0=2M$），
$$\sup|\tau'|\le C_1\sum_{n>2M}|c_n|(n+2)^{3/4}\le C_1A_\epsilon(2M+3)^{3/4}e^{-\gamma_\epsilon\mu/2}=:\delta_K,\qquad A_\epsilon:=\sum_{l\ge1}(1-\epsilon)^{l/2}(1+l)^{3/4},$$
同理 $\sup|\tau|\le(4\pi)^{1/4}A_\epsilon(2M+3)^{1/4}e^{-\gamma_\epsilon\mu/2}$。因 $\mu\asymp4^K$，$2^K\delta_K$ 与 $K2^K\sup|\tau|$ 都趋于零。$F_\infty\tau=\sum_{n>2M}(-i)^nc_nh_n$ 有相同的界。

(b) 由引理 3.1(a)，$f'(x_0)=\sum_{k\ge0}2^k\chi'(y_k)$。

主项（$k=K$）. $a/\sqrt\pi=y$，$2\sqrt\pi b=2\pi\theta_*y$，故 $\Psi_\alpha'(y)=2\pi i\theta_*y\Psi_\alpha(y)$，$|\Psi_\alpha'(y)|=2^{1/4}2\pi\theta_*y$；$|\Psi_\alpha'(-y)|\le2^{1/4}2\pi y(2+\theta_*)e^{-4\pi y^2}$。于是 $|(\Psi^{\rm ev}_\alpha)'(y)|\ge2^{1/4}\pi y(\theta_*-3e^{-4\pi y^2})$，乘以 $2^K=y/x_0$ 即所述下界；$2^K\chi'(y)$ 与之相差 $2^K|\tau'(y)|\le2^K\delta_K$。

近处拷贝（$0\le k\le K+1$，$k\ne K$）. $|y_k-y|\ge y/2$，$|y_k+y|\ge y$。$y\ge1$ 时 $t\mapsto(t+y)e^{-\pi t^2}$ 在 $t\ge y/2$ 上递减，故 $|\Psi_\alpha'(\pm y_k)|\le2^{1/4}2\pi(|{\pm y_k}-y|+y)e^{-\pi(\pm y_k-y)^2}\le2^{1/4}3\pi ye^{-\pi y^2/4}$，从而
$\sum_{k\le K+1,k\ne K}2^k|\chi'(y_k)|\le2^{K+2}(2^{1/4}3\pi ye^{-\pi y^2/4}+\delta_K)\to0$。

远处拷贝（$k\ge K+2$，$y_k\ge4y$）. $\chi'\in H_{2M+1}$，$\chi''\in H_{2M+2}$，$\|\chi'\|\le(8\pi(M+1))^{1/2}$，$\|\chi''\|\le8\pi(M+1)$（引理 4.1(c)）。由引理 4.1(d)(c)，取 $j=2M+2$，
$$|\chi'(x)|^2\le2\|\chi'\|_{L^2(x,\infty)}\|\chi''\|_{L^2(x,\infty)}\le2\Bigl(\frac{4M+4}{\pi x^2}\Bigr)^{2M+2}\|\chi'\|\|\chi''\| .$$
对 $x=y_k$，$\pi y_k^2=4^{k-K}\pi y^2$，故 $\frac{4M+4}{\pi y_k^2}<4^{-(k-K-2)}\cdot\frac{(1+\theta_*^2)(M+1)}{8(1-\epsilon)(M-1)}$。因 $\theta_*<1$、$\epsilon\le\frac12$，$\frac{1+\theta_*^2}{4(1-\epsilon)}<1$，故 $M$ 充分大时右端 $\le\frac12\cdot4^{-(k-K-2)}$。于是
$$\sum_{k\ge K+2}2^k|\chi'(y_k)|\le\bigl(2(8\pi(M+1))^{3/2}\bigr)^{1/2}2^{-(M+1)}\sum_{l\ge0}2^{K+2+l}4^{-l(M+1)}\le2\bigl(2(8\pi(M+1))^{3/2}\bigr)^{1/2}2^{K+2-(M+1)}\to0,$$
因为 $2^K=y/x_0=O(\sqrt M)$。合起来 $R_K\to0$。

(c) 由引理 1.2，$\Pi_rf=E(\frac12(\chi+(-1)^rF_\infty\chi))$，故 $(\Pi_rf)'(x_0)=\frac12f'(x_0)+\frac{(-1)^r}2(EF_\infty\chi)'(x_0)$。$F_\infty\chi=\Psi^{\rm ev}_{-i\alpha}-F_\infty\tau$，$-i\alpha=\sqrt\pi y(\theta_*-i)$：$\Psi_{-i\alpha}$ 是以 $\theta_*y$ 为中心、$|\Psi_{-i\alpha}'(x)|\le2^{1/4}2\pi(|x-\theta_*y|+y)e^{-\pi(x-\theta_*y)^2}$ 的波包。令 $\nu:=\min(\theta_*-\frac12,1-\theta_*)>0$；对一切 $k$，$|y_k-\theta_*y|\ge\nu y$（$k\le K$ 时 $y_k\le y/2$ 或 $y_k=y$；$k>K$ 时 $y_k\ge2y$），$|y_k+\theta_*y|\ge\theta_*y$。于是 $k\le K+1$ 的各项为 Gauss 小量乘 $2^{K+2}$，$k\ge K+2$ 的各项用 (b) 中对 $F_\infty\chi\in\mathcal F^{(M)}_\infty$ 同样的有限张成衰减，尾项用 $\delta_K$；故 $(EF_\infty\chi)'(x_0)\to0$。

(d) $|f(x_0)|\le\sum_k|\chi(y_k)|\le|\Psi^{\rm ev}_\alpha(y)|+(K+2)\sup|\tau|+\sum_{k\le K+1,k\ne K}|\Psi^{\rm ev}_\alpha(y_k)|+\sum_{k\ge K+2}|\chi(y_k)|$。第一项 $\le2^{1/4}$，第二、三项趋于零，第四项用引理 4.1(d)(c)（对 $\chi\in H_{2M}$）与 (b) 同样的估计趋于零。$(\Pi_rf)(x_0)$ 同理（另一半由 (c) 的估计趋于零）。

(e) 由 (b)(c) 与 $\pi y^2>2(1-\epsilon)(M-1)/(1+\theta_*^2)$：$|(\Pi_rf)'(x_0)|\ge2^{1/4}\theta_*(1-\epsilon)(M-1)/((1+\theta_*^2)x_0)\cdot(1-o(1))-o(1)$。$\square$

**注 4.4（数值）.** $x_0=1$、$\theta_*=\frac34$、$\epsilon=\frac15$ 时 $K=3,4$ 的 $f'(x_0)$ 与主项相差 $<0.1\%$，$|f'(x_0)|/M=0.910$、$0.913$（预言值 $2^{5/4}\theta_*(1-\epsilon)/(1+\theta_*^2)=0.913$），$\|f\|=1.000$，链分量之比为 $0.5000$（§9 [K]）。$\|f\|$ 远小于界 $3.414$：$E$ 在高频局部波包上的作用近似于乘以 $|\ell_2|^2$ 的平均值 $2$ 的平方根。

## 5. 定理 A 的证明

**(i).** 固定 $x_0>0$、$r\in\{0,1\}$，记 $g:=\mathbf 1_{[-x_0,x_0]}$，$b:=b^{(x_0)}$。设 $b^{(r)}\in\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$。由 §1.1，存在 $C_b$ 使对一切 $d\in c_{00}\cap\ell^2_r$ 有 $|\langle b,Wd\rangle|\le C_b\|d\|$。对 $d\in c_{00}$，$\langle b,Wd\rangle=\sum_m\langle g,\psi_m\rangle\overline{(Wd)_m}=\langle g,V_{\{2\}}Wd\rangle=\langle g,W^{\mathsf V}V_{\{2\}}d\rangle$。取 $V_{\{2\}}d:=\Pi_rf_K$（引理 4.3，$f_K\in\mathcal F^{(M_K)}_{\mathsf V}$，故 $d\in c_{00}\cap\ell^2_r$，$\|d\|\le(1-2^{-1/2})^{-1}$）。由 (6)（$u\equiv1$）与引理 3.3，
$$|\langle g,W^{\mathsf V}\Pi_rf_K\rangle|\ge2x_0^2|(\Pi_rf_K)'(x_0)|-\tfrac12\sqrt{x_0}\|\Pi_rf_K\|-|c|\|g\|\|\Pi_rf_K\|-\rho^2M_K\varepsilon_{M_K}(g)\|\Pi_rf_K\| .$$
（第二项来自 $|2\cdot\frac14\int_0^{x_0}f|\le\frac12\sqrt{x_0}\|f\|_{L^2(0,x_0)}$。）由引理 4.3(e)，右端 $\ge M_K(2x_0^2c_0-\rho^2(1-2^{-1/2})^{-1}\varepsilon_{M_K}(g))-O(1)\to\infty$，与 $|\langle b,Wd\rangle|\le C_b(1-2^{-1/2})^{-1}$ 矛盾。故 $b^{(r)}\notin\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$。$\square$

**(ii).** 设类 $C$ 的轨道矩 $\mathfrak m_C\ne0$。取 $x_*:=\min_{i\in C}x_i$，则 $i\in C$ 时 $x_i=2^{n_i}x_*$，$n_i\in\mathbb N_0$。对 $i\notin C$，$\nu_i:=\mathrm{dist}(\log_2(x_i/x_*),\mathbb Z)>0$。集合 $\Theta_{\rm bad}:=\{\theta\in[\frac12,1]:\theta x_*\in\bigcup_j2^{\mathbb Z}x_j\}$ 有限（每个 $j$ 至多两个值），取 $\theta_*\in(\frac12,1)\setminus\Theta_{\rm bad}$，令 $\nu_0:=\min_j\mathrm{dist}(\log_2(\theta_*x_*/x_j),\mathbb Z)>0$。以 $x_*$ 代 $x_0$ 作引理 4.3 的构造（$y=2^Kx_*$，$K>\max n_i$）。则对一切 $k$：
- $i\in C$：$2^kx_i=y$ 当且仅当 $k=K-n_i$，其余 $|2^kx_i-y|\ge y/2$；
- $i\notin C$：$|2^kx_i-y|\ge(1-2^{-\nu_i})y$；
- 一切 $j$：$|2^kx_j-\theta_*y|\ge(1-2^{-\nu_0})\theta_*y$。

与引理 4.3 的证明相同的三类估计（权 $2^k$ 满足 $2^kx_i\le4y\Rightarrow2^k\le4y/x_i$；$2^kx_i\ge4y$ 时用有限张成衰减）给出，对 $i\in C$，$f'(x_i)=2^{K-n_i}(\Psi^{\rm ev}_\alpha)'(y)+o(1)$；对 $i\notin C$，$f'(x_i)=o(1)$；对一切 $i$，$(\Pi_rf)'(x_i)=\frac12f'(x_i)+o(1)$，$f(x_i)$ 与 $(\Pi_rf)(x_i)$ 有界。由 $x_i^2\cdot2^{K-n_i}=x_i\cdot y$，
$$\sum_ia_i\overline{x_i^2(\Pi_rf)'(x_i)}=\tfrac12\,\mathfrak m_C\,\overline{y\,(\Psi^{\rm ev}_\alpha)'(y)}+o(1),\qquad|y(\Psi^{\rm ev}_\alpha)'(y)|\ge2^{1/4}\pi y^2(\theta_*-3e^{-4\pi y^2}).$$
$\langle g,W^{\mathsf V}\Pi_rf\rangle$ 由 (6) 对各项求和（$u\equiv1$），其余项如 (i)。于是 $|\langle g,W^{\mathsf V}\Pi_rf_K\rangle|\ge|\mathfrak m_C|2^{1/4}\pi\theta_*y^2(1-o(1))-o(M_K)-O(1)\to\infty$，与有界性矛盾。（由 (6)，$\langle g,W^{\mathsf V}f\rangle$ 的导数项是 $2\sum_ia_i\overline{x_i^2f'(x_i)}$，所以上式写成共轭形式；$a_i$ 为复数时亦然。排除 $\Theta_{\rm bad}$ 是必要的：若 $\theta_*\in\Theta_{\rm bad}$，Fourier 侧波包的中心 $\theta_*y$ 落在另一类的某个膨胀点上，该类在 $M$ 阶上出现；$o(1)$ 的出现依赖 $(1-2^{-\nu_0})\theta_*y\to\infty$，$\nu_0$ 小时进入渐近区很慢。完整复核的数值：对 $\{1,\sqrt2\}$，$\theta_*=2^{-1/2}\in\Theta_{\rm bad}$ 时另一类的贡献恒为 $0.317M$；$\theta_*=0.75$（$\nu_0=0.085$）时 $K=3,\dots,6$ 依次为 $0.21M$、$0.069M$、$8\times10^{-4}M$、$2\times10^{-11}M$（复核报告 §3.11、§4.3）。）

逆向刻画. $\theta_{\mathsf V}\mathbf 1_{[-x,x]}=\mathbf 1_{[-x,x]}-\frac12\mathbf 1_{[-2x,2x]}$ 在其类中的轨道矩为 $x-\frac12\cdot2x=0$，故 $\theta_{\mathsf V}$ 的像中全部轨道矩为零。反之，设 $g$ 的全部轨道矩为零；逐类处理，可设 $g=\sum_{n=n_0}^{n_1}a_n\mathbf 1_{[-2^nx_*,2^nx_*]}$，$\sum_na_n2^n=0$。令 $\beta_n:=2^{-n}\sum_{n_0\le m\le n}2^ma_m$（$n_0\le n<n_1$），$n\ge n_1$ 时 $\beta_n=0$（轨道矩为零）。则 $\theta_{\mathsf V}\bigl(\sum_n\beta_n\mathbf 1_{[-2^nx_*,2^nx_*]}\bigr)=\sum_n(\beta_n-\frac12\beta_{n-1})\mathbf 1_{[-2^nx_*,2^nx_*]}=g$，因 $\beta_n-\frac12\beta_{n-1}=a_n$。$\square$

**(iii).** 设 $u\in\mathcal F_{\mathsf V}$，$u(x_0)\ne0$，$g:=\mathbf 1_{[-x_0,x_0]}u$。由 (3)，$u=E\chi_u$，$\chi_u\in\mathcal F_\infty$；由引理 3.1(b)，$u$、$xu'$、$x^2u''$ 为 $O(1+|\log x|)$，$D^2u=O(1+|\log x|)\in L^2(0,x_0)$，$g\in L^2_+$。由 (6)，
$$|\langle g,W^{\mathsf V}f\rangle|\ge2x_0^2|u(x_0)||f'(x_0)|-2x_0^2|u'(x_0)||f(x_0)|-2\|D^2u\|_{L^2(0,x_0)}\|f\|-|c|\|g\|\|f\|-\rho^2M\varepsilon_M(g)\|f\| .$$
以 $f=\Pi_rf_K$ 代入，由引理 4.3(d)(e) 与引理 3.3，右端 $\to\infty$；如 (i) 得矛盾。取 $u=\psi_0$：由 (3) 与 $U(h_0)=2^{-3/4}\pi^{-1/2}\ell_\infty$，
$$\psi_0(x)=2\sqrt\pi\,p_0\sum_{k\ge0}e^{-\pi4^kx^2}>0,\qquad p_0=\Bigl(\int w\,ds\Bigr)^{-1/2}.$$
于是 $V_{\{2\}}^*(\mathbf 1_{[-x_0,x_0]}\psi_0)=P^{\rm seq}_{x_0}e_0\notin\mathrm{Dom}(T_{\max})$，而 $e_0\in\mathrm{Dom}(T_0)$：CM22-L1.3 的类比（「$\xi\in\mathrm{Dom}\,W_{\min}\Rightarrow P_\lambda\xi\in\mathrm{Dom}\,W_{\max}$」）不成立。若自伴 $T\supset T_0$ 满足 $P^{\rm seq}_{x_0}T\subset TP^{\rm seq}_{x_0}$（$V_{\{2\}}$ 酉，$P^{\rm seq}_{x_0}$ 为正交投影），则 $P^{\rm seq}_{x_0}\mathrm{Dom}(T)\subset\mathrm{Dom}(T)\subset\mathrm{Dom}(T_{\max})$，与 $P^{\rm seq}_{x_0}e_0\notin\mathrm{Dom}(T_{\max})$ 矛盾。$\Gamma T_0\Gamma=T_0$，若 $T$ 与 $\Gamma P^{\rm seq}_{x_0}\Gamma$ 交换，则自伴延拓 $\Gamma T\Gamma$ 与 $P^{\rm seq}_{x_0}$ 交换，同样不可能。$\square$

**注 5.1（$x_0$ 与 $\lambda$ 无关）.** 证明中 $\lambda$ 只经 $(\rho^2,c)$ 出现，而 $(\rho^2,c)$ 只进入 $o(M)$ 与 $O(1)$ 两项；导数项的系数是 $2x_0^2\ne0$。阿基米德情形同一导数项被数算子项在 $x_0=\lambda$ 处精确抵消（注 3.4），那里的抵消发生在 $M^{3/4}$ 的尺度上；半局部旗把导数泛函放大到 $\gtrsim M$，任何数算子项（$o(M)$）都无法抵消。

**注 5.2（逐链与 Lemma D4）.** O3B 引理 D4 的前提要求两条链分量同时在 $\mathrm{Dom}(\mathfrak J^{(r)}_{\max})\setminus\mathrm{Dom}(\mathfrak J^{(r)}_0)$ 中。定理 A(i) 对每条链分别否定第一步，因此对 $b^{\{2\}}$ 没有可选的链。

**注 5.3（$\eta_{\mathsf V}$ 传输）.** $g_\eta:=E\mathbf 1_{[-\lambda,\lambda]}=\sum_{k\ge0}\mathbf 1_{[-2^{-k}\lambda,2^{-k}\lambda]}$（$L^2$ 收敛，在 $0$ 处有对数增长）也不在 $V_{\{2\}}\mathrm{Dom}(T_{\max})$ 中，两链分量皆然。证明：$D^2f\in L^2$，故 $\langle g_\eta,D^2f\rangle=\sum_k\langle\mathbf 1_{[-2^{-k}\lambda,2^{-k}\lambda]},D^2f\rangle=\sum_k2\overline{(2^{-k}\lambda)^2f'(2^{-k}\lambda)+\frac14\int_0^{2^{-k}\lambda}f}$；数算子项与 $c$ 项直接对 $g_\eta$ 用引理 3.3 与 Cauchy–Schwarz。取 $x_0=\lambda$ 的检验函数 $\Pi_rf_K$：$(2^{-k}\lambda)^2f'(2^{-k}\lambda)=\sum_j4^{-k}\lambda^22^j\chi'(2^{j-k}\lambda)$，其中 $j-k=K$ 的项合计 $\sum_k4^{-k}\lambda^22^{K+k}\chi'(y)=2\lambda y\chi'(y)$；$j-k<0$（即 $2^{j-k}\lambda<\lambda$）的项，$\chi'$ 在 $[0,\lambda]$ 上不超过 $2^{1/4}2\pi(y+\lambda+y)e^{-\pi(y-\lambda)^2}+\delta_K$，以权 $\sum_k4^{-k}\sum_{j\le k}2^j\le2\sum_k2^{-k}$ 求和趋于零；其余 $j$ 的项与引理 4.3(b) 相同（多一个因子 $\sum_k2^{-k}=2$）。$\int_0^{2^{-k}\lambda}|f|\le C(\lambda)2^{-k/2}\|f\|$，可和。于是主项 $\ge2\lambda\cdot2^{1/4}\pi\theta_*y^2(1-o(1))\asymp M$，其余同 (i)；以 $\Pi_rf_K$ 代 $f_K$ 时，各点 $2^{-k}\lambda$ 与 $\theta_*y$ 的距离 $\ge\nu y$，引理 4.3(c) 的估计照用，两链分量皆然。轨道矩的形式写法是 $\sum_k2^{-k}\lambda=2\lambda\ne0$。

## 6. 对 O3 的推论

**推论 D.** (a)–(e) 如 §0 第 5 条。

*证明.* (a) 是定理 A(i) 与注 5.2、5.3。(b) 是定理 A(iii)。(c) 是定理 A(ii) 与 §8。(d)：若 $b\in\mathrm{Dom}(T_{\max})$ 且 $b^{(r)}\notin\mathrm{Dom}(\mathfrak J^{(r)}_0)$，则链 $r$ 的亏指数不能是 $(0,0)$（否则 $\mathfrak J^{(r)}_0=\mathfrak J^{(r)}_{\max}$ 自伴），由 O2 引理 3.1（每链 $(0,0)$ 或 $(1,1)$）为 $(1,1)$；O3B 引理 D4 的证明只用 O3B (9)、(11)、命题 D1(iii)–(v)、定理 D2(iii)，均在 O3B 注 5.2 的范围内，在标架图卡下对一切极限圆链成立。(e)：A-NO-COMMUTATION 的结论是「存在 $\lambda$ 使 $[W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]\ne0$」，前提为 UNVER-PEETRE-LOCALITY 与 UNVER-NV-NONLOCAL-CERT；定理 A(iii) 对每个 $\lambda$ 给出更强的定义域层面的结论，且不用这两个前提。$\square$

**注 6.1（传输 Sonin 向量与 (H\*\*)）.** A-CM22-EIGVEC-IS-POLYSOL 命题 5.4：$\mathcal H^+$ 链上的 Sonin 本征函数 $\xi_j$ 在 $(0,\lambda)$ 上为零、在 $\lambda^+$ 处有非零跳跃。$\theta_{\mathsf V}\xi_j=\xi_j-\frac12\xi_j(\cdot/2)$ 在 $\lambda$、$2\lambda$ 处的跳跃为 $\xi_j(\lambda^+)$、$-\frac12\xi_j(\lambda^+)$，按 $\mathbf 1_{[-x,x]}$ 的系数写为 $-\xi_j(\lambda^+)$、$\frac12\xi_j(\lambda^+)$，轨道矩 $-\xi_j(\lambda^+)\lambda+\frac12\xi_j(\lambda^+)\cdot2\lambda=0$。故 UNVER-LIMIT-CIRCLE-EXTENSION 的 (H\*\*) 第二半（$\theta_{\mathsf V}\xi_j\in\mathrm{Dom}\,J^{\mathsf V}_{\max}$）属于 $\theta_{\mathsf V}$ 像的问题，定理 A 不判定它；它与观察 E 是同一类阿基米德尺度问题。

**注 6.2（适用范围）.** 证明对任意单个素数 $\mathcal P=\{p\}$ 逐字成立：$E g(x)=\sum_kg(p^kx)$，$\|E\|=(1-p^{-1/2})^{-1}$，膨胀比 $p$ 代替 $2$（近处拷贝 $y_k\le y/p\le y/2$ 或 $y_k=py$，远处拷贝 $y_k\ge p^2y\ge4y$），$\theta_{\mathsf V}g=g-p^{-1}g(\cdot/p)$，轨道按 $p^{\mathbb Z}$ 分类，轨道矩不变，逆向刻画取 $\beta_n=p^{-n}\sum_{n_0\le m\le n}p^ma_m$（$\beta_n-p^{-1}\beta_{n-1}=a_n$）。这一推广是注记，不列入 §0、§1.3 与 §10 的结论（它们只陈述 $\mathcal P=\{2\}$）；完整复核核对了上述各处，确认逐字成立（复核报告 §3.14）。$|\mathcal P|\ge2$ 时 $E g(x)=\sum_{n}g(nx)$（$n$ 跑遍素因子在 $\mathcal P$ 中的正整数），近处拷贝的分离需要 $\mathcal P$-单位之间的间隙随高度增长，这需要 Baker 型下界（CLASSIC-BakerLinearForms）或改用更窄的波包；本文件不做。$\sigma\ne\frac12$ 没有半局部字典（O3B (M4)）。

## 7. $\theta_{\mathsf V}$ 像：精确恒等式与阿基米德尺度上的数值

记 $b^\infty:=V_\infty^*\mathbf 1_{[-\lambda,\lambda]}$（O1 (8)），$W^\infty:=D^2+\rho^2N_\infty+c$ 在 $\mathcal F_\infty$ 上（$N_\infty i^jh_{2j}=j\,i^jh_{2j}$；O1 定理 A），$T:=(t_{jm})$，$(T^{\mathsf T})_{mj}=t_{jm}$，$[N,T^{\mathsf T}]_{mj}=(m-j)t_{jm}$。

**命题 7.1.** 对一切 $g\in L^2_+$，$b_\theta(g):=V_{\{2\}}^*\theta_{\mathsf V}g$ 满足（各分量都是有限和；$W^\infty V_\infty^*g$ 指形式矩阵作用）
$$b_\theta(g)=T^{\mathsf T}\,V_\infty^*g,\qquad (Wb_\theta(g))_m=\bigl(T^{\mathsf T}\,W^\infty V_\infty^*g\bigr)_m+\rho^2\bigl([N,T^{\mathsf T}]\,V_\infty^*g\bigr)_m .$$
特别地，阿基米德规范下取 $g=\mathbf 1_{[-\lambda,\lambda]}$：$W^\infty b^\infty\in\ell^2$（O1 定理 C），$\|T^{\mathsf T}\|\le\|E^{-1}\|=1+2^{-1/2}$，故 $b_\theta\in\mathrm{Dom}(T_{\max})$ 当且仅当 $[N,T^{\mathsf T}]b^\infty\in\ell^2$。

*证明.* $\langle\theta_{\mathsf V}g,\psi_m\rangle=\langle(E^*)^{-1}g,E\chi_m\rangle=\langle g,\chi_m\rangle=\sum_jt_{jm}\langle g,i^jh_{2j}\rangle$（$t$ 实）。由 (4) 与 $D$ 与 $E$ 交换（引理 3.1(c)），$W^{\mathsf V}\psi_m=(D^2+\rho^2m+c)E\chi_m=E(D^2+\rho^2m+c)\chi_m$，于是 $(Wb_\theta)_m=\langle\theta_{\mathsf V}g,W^{\mathsf V}\psi_m\rangle=\langle g,(D^2+c+\rho^2m)\chi_m\rangle=\langle g,W^\infty\chi_m\rangle+\rho^2\langle g,(m-N_\infty)\chi_m\rangle$，展开 $\chi_m$ 即得（第一式的 $(Wb_\theta)_m$ 与 $\langle\theta_{\mathsf V}g,W^{\mathsf V}\psi_m\rangle$ 的等同同命题 C 的证明）。$\|T^{\mathsf T}\|$：$T=V_\infty^*E^{-1}V_{\{2\}}$。$\square$

**观察 E（`NUM`）.** $\lambda=1$、阿基米德规范、$m\le1590$：
- 两链上 $|(Wb_\theta)_m|m^{-1/4}$ 在 $[100,300)$、$[300,800)$、$[800,1590)$ 的均方根为 $4.83/4.74/4.79$（链 $0$）、$4.84/4.75/4.78$（链 $1$），最大值 $6.93/6.84/6.80$、$6.94/6.87/6.81$；
- 累积范数 $\|\Pi_{\le M}Wb_\theta\|/M^{3/4}=4.43,3.97,3.93,3.92$（$M=100,400,800,1590$）；
- 对照：轨道矩非零的 $\mathbf 1_{[-1,1]}$ 的累积范数按 $1.3M^{5/4}$ 增长，阿基米德 $b^\infty$ 的累积范数收敛到 $24.87$。

读法：$\theta_{\mathsf V}$ 消去了被放大的部分，留下阿基米德尺度（$M^{3/4}$，即单个系数 $\asymp m^{1/4}$）的增长，来源是命题 7.1 的缺陷项 $\rho^2[N,T^{\mathsf T}]b^\infty$。数值强烈提示 $b_\theta\notin\mathrm{Dom}(T_{\max})$。严格判定需要 $N_G-N_\infty$（等价地 $[N,T^{\mathsf T}]$）在阿基米德尺度上的结构，例如由 A-GRAM-IS-INVERSE-MULTIPLIER 的 Bargmann 矩阵元与 Cholesky 结构出发；本文件不做。

## 8. Sonin 路线的位置（CCM24-T4.6、CCM24-P4.5）

- 字典（A-CHAIN-IS-CCM24-27）给 $\mathcal{So}_\lambda(X_{\mathsf V},\alpha)=\theta_{\mathsf V}\mathcal{So}_\lambda(\mathbb R)$；CCM24-T4.6 说 $\theta_S$ 是 Hilbert 同构。定理 A(ii) 的逆向刻画说：有限阶跃函数中膨胀放大判据不能排除的恰是 $\theta_{\mathsf V}$ 的像（全部轨道矩为零）。因此，Sonin 路线产生的候选（阿基米德截断数据经 $\theta_{\mathsf V}$ 传输）正是放大判据不能排除的那一类；这并不说明它们在定义域中（观察 E 的数值提示其中的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 不在）。
- 对照（不承重）：取 CCM24-P4.5 的 $\epsilon_k$ 为壳层 $p^{-k}\mathbb Z_p^*$ 的特征函数，可以直接验证 $\sigma_p=\epsilon_0-p^{-1}\epsilon_1$ 自反。以 $\mathrm{vol}(\mathbb Z_p^*)=1$ 的乘性测度，$\int\sigma_p(x)|x|_p^{z}d^*x=1-p^{z-1}$，在 $z=\frac12-is$ 处为 $1-p^{-1/2-is}=m_{\mathsf V}(s)$。$\theta_{\mathsf V}$ 的乘子就是局部 Sonin 生成元的 Mellin 变换，轨道矩为零即「被局部 Sonin 因子整除」。
- 但 $\theta_{\mathsf V}$ 不与 $W$ 交错：命题 7.1 的缺陷项 $\rho^2[N,T^{\mathsf T}]$ 非零（观察 E）。Sonin 路线因此只告诉我们去哪一类里找 (M1) 向量，不提供定义域信息。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-stv-check.py`，输出 `route-c/evidence/route-c-o3-stv-check.out.txt`（只用 numpy；长双精度 Stieltjes，均匀网格 $h=0.05$，$|s|\le2.6N+80$，$N=1600$；约 1 分钟；以 `python3 -I` 运行）。$\lambda=1$，阿基米德规范。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [C] | 阿基米德：$a_n$ 对 $\sqrt{(n+\frac12)(n+1)}$；$b=V_\infty^*\mathbf 1_{[-1,1]}$ 对 O1 (8)(11)；$\sum_{m<M}\vert (Wb)_m\vert ^2$ | 恒等；O1 §5 (F) 的 $594.50\to613.53$ | $3.3\times10^{-15}$；$1.8\times10^{-12}$；$594.50,603.56,609.38,613.53$（$M=50,100,200,400$），$M=1590$ 为 $618.46$ | 管线对照 |
| [A] | 半局部 $\max\vert a_n-a^\infty_n\vert /\sqrt n$ 于 $[100,300),[300,1000),[1000,1600)$ | A-JACOBI-RESONANCE 记录 $0.678,0.667,0.660$（记录用 $n\le2000$，第三窗口为 $[1000,2000]$；本表取其子窗口 $[1000,1600)$） | $0.6779,0.6669,0.6600$ | 半局部管线对照 |
| [R] | 命题 B：$i^mb_m$ 的虚部（$x_0=0.5,1,2$ 与 $\theta_{\mathsf V}\mathbf 1_{[-1,1]}$）；$(-i)^m\psi_m(1)$、$(-i)^m\psi_m'(1)$ 的虚部 | $0$ | $\le1.5\times10^{-15}$；$\le6.1\times10^{-13}$（相对） | 实性 |
| [I] | 命题 C：$(Wb)_m$ 对 (7)，$x_0=1,0.7$，两种情形 | 恒等 | 相对 $\le4.2\times10^{-12}$ | 精确式 |
| [D] | $(\sum_{m\le M}\vert \psi_m'(x_0)\vert ^2)^{1/2}$，$M=100\sim1590$ | 阿基米德 $o(M)$；半局部 $\gtrsim M$ | 阿基米德 $/M^{3/4}=2.53\sim2.62$；半局部 $/M^{5/4}=0.65\sim0.73$（$x_0=1$）、$0.93\sim1.05$（$x_0=0.7$） | 放大现象 |
| [K] | 引理 4.3：$K=2,3,4$（$M=50,197,786$） | $\Vert f\Vert \le3.414$；$f'(x_0)\approx$ 主项；$\vert f'\vert /M\to0.913$；系数在 $M$ 之外为零；链分量各占一半 | $\Vert f\Vert =0.990,1.000,1.000$；$K=3,4$ 与主项的相对差 $7.4\times10^{-4}$、$5.9\times10^{-10}$；$\vert f'\vert /M=0.921,0.910,0.913$；相对 $\le1.2\times10^{-14}$；$K=3,4$ 链分量 $0.5002/0.4998$、$0.5000/0.5000$（$K=2$ 尚未进入渐近区：$0.427/0.573$） | 检验函数如设计工作；$\langle\mathbf 1_{[-1,1]},Wf\rangle$ 的 $D^2$ 部分等于 $2x_0^2\vert f'\vert $（$1434.63$），数算子部分只有 $15.6$ |
| [S] | 阶跃扫描 $x_0\in\{0.25,\dots,3\}$：阿基米德 $\Vert Wb\Vert _{1590}/1590^{3/4}$；半局部 $/1590^{5/4}$ | 阿基米德只在 $x_0=1$ 平方可和；半局部无一平方可和，系数近似 $\propto x_0$ | 阿基米德 $x_0=1$ 为 $0.099$（部分和收敛），其余 $0.99\sim41$；半局部 $0.354\sim4.23$，除以 $x_0$ 后为 $1.22\sim1.44$ | 定理 A(i)；轨道矩律 |
| [O] | 定理 A(ii)：$\mathbf 1_{[-1,1]}$、$\mathbf 1_{[-1,1]}-\frac14\mathbf 1_{[-2,2]}$、$\mathbf 1_{[-2,2]}$、$\mathbf 1_{[-1,1]}-\frac12\mathbf 1_{[-2,2]}$（轨道矩 $1,\frac12,2,0$） | 增长系数 $\propto$ 轨道矩；轨道矩为零时降到 $M^{3/4}$ | $/M^{5/4}$ 于 $M=1590$：$1.298,0.655,2.589,0.098$；比值 $0.504$、$1.994$；最后一项 $/M^{3/4}=3.92$ | 轨道矩律；$\theta_{\mathsf V}$ 像 |
| [TH] | 观察 E | — | 见 §7 | `NUM`，不承重 |
| [N] | 引理 3.3 的 $\varepsilon_M(\mathbf 1_{[-1,1]})$ | 递减趋零 | $0.104,0.079,0.066,0.054,0.045,0.038$（$M=50\sim1600$） | $o(M)$ |
| [P] | $\psi_0$ 的显式式 | 恒等、正 | 三点逆 Mellin 与显式式一致到 $10^{-10}$ | 定理 A(iii) 的输入 |

另做的探查（不入脚本，不承重）：$\psi_{300}$ 在 $x\in[0.6,1.4]$ 上的局部波数谱（$N=400$ 的谱侧 Stieltjes 求积与逆 Mellin 求值，乘以中心 $1$、宽 $0.12$ 的 Gauss 窗后作离散 Fourier 变换），阿基米德为单一波数 $86.7$（预言 $\sqrt{2\pi\cdot1201-4\pi^2}=86.6$），半局部同时含 $\approx43$、$86.7$、$\approx172$、$\approx332$、$\approx568$ 五个强度相当的峰，即 $2^k\kappa(2^k\cdot1)$（$k=-1,0,\dots,3$，$\kappa$ 为 $h_{600}$ 的局部波数）。其中 $k\ge0$ 的四个是 (7) 中膨胀拷贝的直接可见形式；$k=-1$ 的一个来自 $\chi_{300}=E^{-1}\psi_{300}$ 自身的低指标分量（完整复核：$t_{j,300}$ 在 $j\approx76\sim98$ 处有显著项），不是膨胀拷贝，这与 audit_two 所说「$T$ 在指标上按倍数窗口扩散」相符。（冻结稿只列了 $k\ge0$ 的四个峰：原探查只取前六个相距大于 $3$ 的谱峰，被 $\approx568$ 附近的旁瓣占满；改取局部极大后复算得 $43.3$、$86.7$、$171.8$、$332.3$、$568.0$，相对高度 $0.97\sim1.00$；完整复核以 Gram–Cholesky 数据独立复算，峰位一致（相对高度随窗口而异），见复核报告 §4.2 末行与 O3SR-06。）

## 10. 障碍记录（替代路线库 §8 模板）

**原目标及精确量词.** 一般有限 $\mathcal P$、全部 $\sigma>0$、给定 $\lambda>0$：$T_0$ 的亏指数与清楚指定的自伴延拓数据（主计划 O3）。本子命题是其中 $\mathcal P=\{2\}$、$\sigma=\frac12$ 的延拓选择的候选 (M1)。

**断点位置与目前最强的严格结论.**
- 无条件（$\mathcal P=\{2\}$、$\sigma=\frac12$、一切 $\lambda>0$、任意 $(\rho^2,c)$）：
  - 定理 A：截断向量 $b^{\{2\}}$ 及一切轨道矩非零的阶跃候选，两链分量都不在极大定义域中；$\theta_{\mathsf V}$ 像是轨道矩为零的阶跃函数的全体；不存在与截断交换的自伴延拓（CM22-L1.3 与 CM22-T1.6(iii) 的半局部类比不成立）；
  - 命题 B（实性）、命题 C（形式作用的精确式）、命题 7.1（$\theta_{\mathsf V}$ 像的精确恒等式）、推论 D。
- 断点：
  - $\theta_{\mathsf V}$ 像的定义域归属（观察 E，数值否定）；
  - (M1) 的其它来源；(M3)（需要 $(\mathrm S^0_{\mathcal P,\sigma})$ 型渐近）；(M4)；
  - 实际链的亏指数（仍以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件）；
  - $|\mathcal P|\ge2$ 的推广（注 6.2）。

**障碍类型及证据强度.**
- 严格：定理 A、命题 B、C、7.1、推论 D。
- 条件：无。
- 数值：观察 E。
- 猜测：无。

**路线 audit_three（选择，已完成）.**
- 关键引理：引理 3.2、3.3、4.3。
- 输入：字典、$E$ 的显式式、Hermite 代数（O1 §4.1 的 (12)–(14)）、CLASSIC-HermiteOscillator。
- 损失：对轨道矩为零的候选不敏感。
- 是否换对象：否。
- 已检验到哪步：全部完成，经完整独立对抗复核与最终独立增量复核（均 PASS）；复核与处置见 §11。
- 下一步：推广到 $|\mathcal P|\ge2$（用 CLASSIC-BakerLinearForms 控制 $\mathcal P$-单位膨胀点的间隙）。

**路线 audit_two（阿基米德坐标共轭，部分完成）.**
- 关键引理：命题 7.1。
- 输入：(2)(3)；A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY（解释）。
- 损失：$N_G-N_\infty$ 无界。
- 与 audit_three 的机制差异：算子共轭与三角分解，而非旗内检验函数。
- 是否换对象：否。
- 已检验到哪步：精确恒等式；数值（观察 E）。
- 下一步：在阿基米德尺度上分析 $[N,T^{\mathsf T}]b^\infty$，例如用 $G=|\ell_2(\mathsf G)|^2$ 的 Sylvester 型关系 $GD-D^\dagger G=[N_\infty,G]$（$D:=N_G-N_\infty$，$[N_\infty,G]$ 由 $[\mathbf H,D_2^k]=((1-4^{-k})(-\partial^2)+(1-4^k)4\pi^2x^2)D_2^k$ 显式给出）与相干态检验函数。

**路线 audit_one、audit_five（阻断）.** 都需要半局部基或半局部链的渐近；A-SEMILOCAL-HAS-BANDS（`NUM`）与 CCM24-GAP-ANS（`OPEN`）的 note 记录了其不可得（数值证据支持的判断）。

**路线 audit_four（解释性）.** 见 §8。

**路线 audit_six（不选）.** 局部参数结果。

**路线 audit_seven（排除）.** Friedrichs 延拓：$T_0$ 不下有界（§2 audit_seven），不适用，不使用。

**本次记录选择继续的路线与依据.** audit_three：它不需要半局部链或半局部基的任何渐近（audit_one、audit_five 的输入不可得），只用 $E$ 的显式结构、阿基米德 Hermite 代数与系数的平方可和性，并给出无条件的否定结论；audit_two 作为机制不同的第二条路线，给出 $\theta_{\mathsf V}$ 像的精确恒等式（命题 7.1）。

**本次记录实际完成的证明或反证及其文件位置.** 本文件：定理 A（§5；所需的引理 1.1、1.2、3.1–3.3、4.1–4.3 在 §1.1、§3、§4）、命题 B、C 与注 3.5（§3）、注 5.3 与推论 D（§5、§6）、命题 7.1（§7）；数值对照见 §9 与 `route-c/evidence/route-c-o3-stv-check.py`。

**尚未解决的最小断点.** (1) $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}\in\mathrm{Dom}(T_{\max})$？（数值：否）；(2) $(\mathrm S_{\{2\},1/2})$；(3) $|\mathcal P|\ge2$ 的放大定理；(4) O3U 留下的无穷谱线、临界情形。

**原目标是否结清.** 否。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i)（实际链的亏指数）的覆盖不变。

**建议下一项研究任务.** 继续 O3。候选：(G) 把定理 A 推广到一切有限 $\mathcal P\ne\varnothing$、$\sigma=\frac12$（注 6.2：近处拷贝的分离需要 $\mathcal P$-单位间隙的下界，例如 CLASSIC-BakerLinearForms，或更窄的波包；Fourier 侧波包对 $\Theta_{\rm bad}$ 的避让也须重做；$|\mathcal P|\ge2$ 时轨道是秩 $|\mathcal P|$ 的格，单一轨道矩为零的集合严格大于 $\theta_{\mathsf V}$ 像，须另作刻画）；(θ) 严格判定 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 的定义域归属（命题 7.1 的缺陷项 $\rho^2[N,T^{\mathsf T}]b^\infty$ 在阿基米德尺度上的结构；放大型检验在这里失效，因为对 $g=\theta_{\mathsf V}\mathbf 1_{[-x,x]}$ 与 $f=E\chi$，(6) 的导数项化为阿基米德的 $x^2\chi'(x)$，见复核报告 §6.4）；以及 (b′)、(d)、实际链输入 $(\mathrm S_{\mathcal P,\sigma})$。历史任务原文已导出本地；数学问题及当时处置见处置文件 §5。

## 11. 独立复核及处置

完整独立对抗复核（第 2 位代理，专属只读工作区；第 1 位代理因服务限额中断，未产出报告）：PASS；BLOCKER 0／MAJOR 0／MINOR 6（O3SR-01–O3SR-06）＋可选 1（O3SR-07），均已文字处置。原报告 `route-c/reviews/route-c-o3-stv-adversarial-review.md`（sha256 a9661481a12daf5a6412a4c2e2762d54cc78c17019360cb6e01625fff6945d95，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-stv-review-disposition.md` §2。复核人逐步手推核对了引理 1.1、1.2、3.1–3.3、推论 3.2′、命题 B、C、注 3.4、引理 4.1–4.3、定理 A (i)(ii)(iii)（含 (ii) 的轨道分类、$\Theta_{\rm bad}$ 与逆向刻画）、注 5.3、推论 D、命题 7.1 与 §8 的 $p$ 进对照；确认字典与 A-CHAIN-IS-CCM24-27 一致（无 $s\mapsto-s$，相位 $i^m$，$u^{1/2}$ 扭转与测度换算正确，模图截断在 $x$ 图像中即乘以 $\mathbf 1_{[-x_0,x_0]}$），$E\ne1$ 恰在引理 4.3 的主项处用到，没有暗用半局部链或半局部基的渐近。作者脚本复跑逐字节一致；五个与作者脚本不共享代码的独立脚本（Gram–Cholesky 路线逐位复现 §9 的 [A][C][D][S][O][N] 与观察 E；$x$ 图像中直接构造引理 4.3 的检验函数并推进到 $K=7$；常数与不等式抽查；轨道矩律的对抗组合与 $\Theta_{\rm bad}$ 的必要性；§9 末探查的复算）与稿件的严格陈述没有矛盾。

处置不改任何定理、引理、命题、推论的结论与式号：§0 阿基米德边界项的符号（O3SR-01）；§1.2、§1.4 的十处转述、引用与承载（O3SR-02，含 O3B §8.2 引文补全与 $\mathbf 1_{(0,\lambda]}$ 的识别、O3C／O3U 的引入、C-PRIME2-INVERSE-GRAM-LIMIT、O3B 推论 8.1、CLASSIC-JacobiDeficiency 经 O2 承担推论 D(d)）；路线计数与 §10 模板项（O3SR-03）；新增注 3.5 的系数表示（O3SR-04）；推论 D(c) 与 §8 改为「放大判据不能排除的恰是 $\theta_{\mathsf V}$ 的像」（O3SR-05）；§9 末探查补漏掉的 $\approx43$ 峰并说明方法（O3SR-06）；可选项（O3SR-07）：注 6.2 单素数推广的状态、定理 A(ii) 的复系数与共轭形式、$\Theta_{\rm bad}$ 必要性的说明、注 5.3 的常数收紧为 $2\lambda\cdot2^{1/4}\pi\theta_*y^2$、§9 [S] 的「近似」。证据脚本与输出未改动；输入摘录补入 C-PRIME2-INVERSE-GRAM-LIMIT 并改写说明字段（处置文件 §3）。冻结的审稿原件在 `route-c/evidence/route-c-o3-stv-audited-draft.md`（sha256 e7b807c0ad2d3427daaedf4beb59f6e4403bc4897cf76872d8b0de1ad4a3fc43）。

最终独立增量复核（第 3 位代理，专属只读快照）：PASS；BLOCKER 0／MAJOR 0／MINOR 4＋可选 3＋信息 1（O3SI-01–O3SI-04 为 MINOR，O3SI-05–O3SI-07 为可选，O3SI-08 为信息），复核后均已文字处置；复核人判断无需再做增量复核。原报告 `route-c/reviews/route-c-o3-stv-incremental-review.md`（sha256 4b7da79841c549133a07825ff1396f3ac158c216b9a71c63061e32a412cef635，按字节保存）；逐条处置见 `route-c/reviews/route-c-o3-stv-review-disposition.md` §4.1。复核人确认：
- 处置后正文相对冻结稿的 36 处改动（最小改动行数 95）都对应到 O3SR、A-01 或状态行、§10 audit_three 与 §11 的回填，没有未申报的数学改动，也没有删去证明步骤；
- 三处数学改动（定理 A(ii) 的复系数与共轭形式、注 5.3 的常数、注 3.5 的两种系数表示与 $T^{\mathsf T}=L^{-1}$ 的推导）独立重推成立，注 3.5 另以独立代码数值核验；
- 候选 (G) 的字典 $E_Pg(x)=\sum_{n\in\mathbb N_{\mathcal P}}g(nx)$、$\theta_{\mathsf V}=(E_P^*)^{-1}$，以及「$|\mathcal P|\ge2$ 时单一轨道矩为零的集合严格大于 $\theta_{\mathsf V}$ 像」（Laurent 多项式的理想论证）都正确；
- 作者证据脚本复跑逐字节一致，作者探查脚本复跑与 §9 末段一致，输入摘录的 29 条记录与 audit_twenty_seven 索引逐键逐值相同。

处置内容：
- §10 audit_three 的「输入」行补改为「O1 §4.1 的 (12)–(14)」（O3SI-01）；
- §1.2、§1.4 补注 3.5 对 A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 的引用（O3SI-02）；
- 台账任务级增量复核结果的回填与申报（O3SI-03）；
- 台账四处补「P={2}」限定或改正引文（O3SI-04）；
- 推论 D(c) 与 §8 的数值提示限于 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$（O3SI-05）；
- §10 对注 6.2 的转述改为需要间隙下界并补 Fourier 侧避让，处置文件 §5 与台账的理由同步（O3SI-06）；
- 五处小措辞（O3SI-07）。

这些修正不改任何定理、引理、命题、推论的陈述或证明的数学内容，不改式号与证据输出。
