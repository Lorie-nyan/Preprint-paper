# O3（续八）：临界情形 $C_\pi^2=2\pi\lambda^2$ 的亏指数——第二层 Jordan 盒、有效判别量与两链分裂

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 3，均已处置）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 5＋可选 3＋信息 5，均已按文字处置）；见 §11。

本地子命题 O3-CRITICAL-CASE，正式基线 audit_twenty_seven。

本文件处理 O3 的候选 (d)。O3 第一子命题（[route-c-o3-unified-chain-averaging.md](o3-unified-chain-averaging.md)，下称 O3U）的定理 B′ 与第六子命题（[route-c-o3-countable-line-averaging.md](o3-countable-line-averaging.md)，下称 O3CL）的定理 B‴ 都把临界情形 $C_\pi^2=2\pi\lambda^2$ 除外。本文件判定这一情形的亏指数，给出决定它的 $j^{-1/2}$ 阶系数，并在 $k_\infty>0$ 时给出平均相位中 $\log n$ 项的显式系数。对象与 O3U、O3CL 相同：一般有限 $\mathcal P$、$\sigma>0$ 的 $W=-J_\sigma^2+\rho^2N+cI$（$\rho,c$ 保持阿基米德规范）在 $c_{00}$ 上的闭包 $T_0$ 沿两条 Fourier 子扇区链的亏指数。本文件的定理是**类定理**：对满足显式输入的系数列成立；对实际 $a_m(\mathcal P,\sigma)$ 不改变其条件性（§8）。

**不处理的内容。**
- 有效判别量为零的子情形 $\Delta^{(r)}=0$（注 5.8 只有启发式与 `NUM`）；
- 可数谱线时椭圆半边能否去掉附加条件 (C$_2$)（§6、注 6.2）；
- (C) 不成立的配置、实际链的输入、延拓选择 (M1)–(M4)、O4 与 Z1。

**复用。**
- 正式 THM：C-ARCH-JACOBI（经 O3U 引理 3.2）。
- 经典清单条目：CLASSIC-JacobiDeficiency（经 O3U 引理 3.1′(c)、O2 引理 7.1 与推论 7.1′）。
- 本地已审成果：O2、O3U、O3B、O3CL、O3LB（见记号约定），逐处标出，不重证。
- T1–T11、V1–V3、J1–J3、O1、O3 第三至第五子命题与 O4 首个子命题的已审成果不涉及、不重证。

**操作边界。** 本次记录不运行 session_open.py，不分配 rev，不改正式语料，不提交，不推送，不创建 PR；只写仓库根目录 Library。

**记号约定。**
- O2 即 [route-c-o2-modulated-chain-averaging.md](o2-modulated-chain-averaging.md)；O3B 即 [route-c-o3-lc-boundary-data.md](o3-lc-boundary-data.md)；O3LB 即 [route-c-o3-countable-line-boundary-data.md](o3-countable-line-boundary-data.md)。「O3U (k)」「O3CL 定理 A‴」等指相应文件的式与命题；本文件自己的式号不加前缀。
- 参数同 O3U (2)：$\rho^2=8\pi\lambda^2$，$c=2\pi\lambda^2-\frac14$，$\kappa=16\pi\lambda^2$；$c_\varepsilon:=\frac{\sqrt\kappa}2$，$\varepsilon_j=c_\varepsilon j^{-1/2}$，$s_j=2\sqrt\kappa\,j^{3/2}$（O2 §6.2）；链 $r\in\{0,1\}$，$m_j=2j+r$，$s_r:=(-1)^r$。
- 符号类 $\mathcal S^\mu_k$、三角类 $\mathcal T^\mu_k(F)$（O2 §4）、可数三角类 $\mathcal A^\mu_k$（O3CL 定义 3.1）；均值 $\langle\cdot\rangle$ 总对显式表示取；$\Delta$ 为链变量的前向差分，$(Sf)_j=f_{j+1}$；$\mathrm{Nil}(a)=\begin{pmatrix}0&0\\a&0\end{pmatrix}$；$\widehat N(\mu,k)=\begin{pmatrix}\mu&1\\-(\mu^2+k)&-\mu\end{pmatrix}$（O3U (4)）。
- 对常系数（有限或绝对可和的）三角级数 $f=\sum_\nu c_\nu e^{i\nu j}$，若 $f$ 无零频分量且 $\sum_\nu|c_\nu|/|e^{i\nu}-1|<\infty$，记 $\int f:=\sum_\nu\frac{c_\nu}{e^{i\nu}-1}e^{i\nu j}$（O2 (7)、O3CL (2)），则 $\Delta\int f=f$ 精确成立，$\int f$ 的均值为零。
- 矩阵范数为 $\mathbb C^2$ 上的算子范数，$\|X\|\le\sum_{a,b}|X_{ab}|$；求和指标用 $l,k$，$i$ 只表示虚数单位。
- **临界**指 $C_\pi^2=2\pi\lambda^2$，等价地 $\kappa=8C_\pi^2$。此时 O3U 引理 6.2′ 的 $\mu_\infty=\mu^{(r)}_\infty:=2\sqrt2\,s_rC_\pi/\sqrt\kappa=s_r\,\mathrm{sgn}\,C_\pi$，$\mu_\infty^2=1$，$k_\infty=1-\mu_\infty^2=0$。

## 0. 结论一览（准确量词）

**全文设定 (K).**
- **参数.** $\sigma>0$，$\lambda>0$，$r\in\{0,1\}$。
- **数列.** 正数列 $(a_m)$ 满足 O3CL 的 (H1′)、(H2∞)（含 (C)；谱线有限时就是 O3U 的 (H2′)），O3U (H3′) 中 $e^{\rm str}\in\mathcal T^0_3(F_e)$ 的部分与 (H4′)，并且：
  - **(Crit)** 临界：$C_\pi^2=2\pi\lambda^2$，故 $C_\pi\ne0$；
  - **(E$^\pi$)** $e^{\rm str}$ 在频率 $\pi$ 处的系数 $\hat e^\pi_m$（$\pi\notin F_e$ 时为 $0$）收敛到 $\hat e^\pi_\infty$，并且 $\sum_mm^{-3/4}|\hat e^\pi_m-\hat e^\pi_\infty|<\infty$；
  - 无结构余项 $e^{\rm sm}$ 有界，$\sup|e^{\rm sm}|\le\eta$。按用途分两档：**(R$_\Sigma$)** $\sum_mm^{-3/4}|e^{\rm sm}_m|<\infty$（$e^{\rm sm}\equiv0$ 是特例）；**(R$_\eta$)** 只要求 $\eta<\eta^{(r)}_*$（显式门槛，定理 5.5(ii)）。
- **谱线常数.** $c_0$ 为 $\Omega=0$ 那条线的 $C\cos\varphi$（没有这条线时为 $0$）；
$$\mathfrak P:=\sum_{\substack{(k,l):\ \Omega_k,\Omega_l\in(0,\pi)\\ \Omega_k+\Omega_l=\pi}}C_kC_l\cos(\varphi_k+\varphi_l)\qquad(\text{有序对；}k=l\text{ 当且仅当 }\Omega_k=\tfrac\pi2).\tag{0.1}$$
  (C) 下 $|\mathfrak P|\le(\sum_k|C_k|)^2$。$\mathfrak P$ 是 $(\hat\delta^{\rm osc}_m)^2$ 中 $(-1)^m$ 的 Bohr 系数的两倍，$\hat\delta^{\rm osc}_m:=\sum_{\Omega_k\in(0,\pi)}C_k\cos(\Omega_km+\varphi_k)$，故与所取分解无关（引理 5.1(e)）。
- **有效判别量.**
$$\Delta^{(r)}:=-\frac{C_\pi}{\sqrt2}\bigl(s_r+4\hat e^\pi_\infty-\mathfrak P\bigr)=-\sqrt\pi\,\lambda\,\bigl(\mu^{(r)}_\infty+\mathrm{sgn}(C_\pi)(4\hat e^\pi_\infty-\mathfrak P)\bigr).\tag{0.2}$$

1. **引理 3.1（锥，一般衰减率；本地自证）.** O3U 引理 5.1 推广到 $\omega_j\ge c_0j^{-\theta}$（$0<\theta<1$）与扰动 $\upsilon j^{-\theta}+\upsilon'j^{-1}+\varsigma_j$（$\sum\varsigma<\infty$），只要 $31\upsilon<2c_0$。

2. **定理 4.1（临界平均系统的判据；抽象，本地新证）.** 设 $W_{j+1}=(\Lambda_j+P_j)W_j$，$\Lambda_j=I+X_j$ 实，$x_{11},x_{22}\in\mathcal S^{-1}_1$，$x_{12}=cj^{-1/2}+$（$j^{-1/4}$ 加权可和的偏差），$x_{21}=-\beta j^{-1}+$（$j^{1/4}$ 加权可和的偏差），$c>0$，$\beta\ne0$，$\sum j^{1/4}\|P_j\|<\infty$，行列式乘积两侧以 $n^{-2\beta_0}$ 为界。令 $\Delta:=c\beta$。**Jordan 剪切** $T_j=\mathrm{diag}(1,j^{-1/4})$ 把系统化为 $I+j^{-3/4}B+O(j^{-1})$，$B=\begin{pmatrix}0&c\\-\beta&0\end{pmatrix}$，余项可和。
   - (i) $\Delta>0$：等模 Levinson 渐近；振幅 $\mathfrak p_j\asymp j^{-\beta_0+1/8}$，第一分量为 $\mathfrak p_j$ 乘有界振荡因子加 $o(\mathfrak p_j)$，第二分量 $O(j^{-\beta_0-1/8})$；相位 $\Theta_j=4\sqrt\Delta\,j^{1/4}+\Theta_\infty+o(1)$。
   - (ii) $\Delta<0$：对每个 $c_2<4\sqrt{|\Delta|}$，存在解与 $c_1>0$，使 $|W_n|\ge c_1e^{c_2n^{1/4}}$。(ii′) 若另有满足 $\|P^{\rm u}_j\|\le\upsilon/j$ 的无结构扰动，只要 $31\varkappa_c\upsilon<2\sqrt{|\Delta|}$（$\varkappa_c$ 见 (4.2)），结论仍成立。
   - **断点的准确位置.** 不剪切时，$\Lambda_j$ 的两个特征向量随 $j\to\infty$ 合并，$V_j$ 的条件数按 $j^{1/4}$ 增长，$V_{j+1}^{-1}V_j-I$ 不可和。剪切恢复一致的特征标架，代价是把 $(2,1)$ 元放大 $j^{1/4}$：$O(j^{-1})$ 的项变为主项 $\beta j^{-3/4}$，$O(j^{-5/4-\delta})$ 才可和。

3. **命题 5.3（$k_1$、$\mu_1$ 与 $\langle E''\rangle$ 的 $1/j$ 部分；本地新证，不要求临界）.** 在 (K) 去掉 (Crit) 的设定下，$S:=I+\mathrm{Nil}(-\mu_\infty)$，
$$\mu_j=\mu_\infty+\mu_1j^{-1/2}+\cdots,\quad\mu_1=\frac{2s_r\hat e^\pi_\infty}{\sqrt\kappa};\qquad k_j=k_\infty+k_1j^{-1/2}+\cdots,\quad k_1=-\frac{2\sqrt2\,C_\pi}{\kappa}\bigl(s_r+4\hat e^\pi_\infty\bigr);$$
其中 $\mathcal D_j:=S^{-1}\langle E''\rangle_jS+\varepsilon_j\langle\varrho^{\rm lin}\rangle_j\,\mathrm{Nil}(1)$，即从 $S^{-1}\langle E''\rangle_jS$ 中去掉已并入有效刚度 $k_j$ 的 $(2,1)$ 项 $-\varepsilon_j\langle\varrho^{\rm lin}\rangle_j$（这一项本身也是 $1/j$ 阶，见 (5.3) 与命题 5.3(b)）：
$$(\mathcal D_j)_{21}=\frac{\mathsf D_{21}}j+O(j^{-3/2}),\ \ \mathsf D_{21}=-\sqrt{\tfrac2\kappa}\,C_\pi\,\mathfrak P;\qquad(\mathcal D_j)_{12}=\frac{\mathsf D_{12}}j+O(j^{-3/2}),\ \ \mathsf D_{12}=-\frac{\sqrt{2\kappa}}2c_0;$$
$\mathrm{tr}\,\mathcal D_j=\mathrm{tr}\langle E''\rangle_j=-(\frac32+\frac\kappa4k_\infty)j^{-1}+O(j^{-3/2})$；无迹对角部分依赖第一次平均所取的原函数，不进入任何结论（注 5.4）。准确含义见命题 5.3 的陈述（$k_j$ 指进入 $(2,1)$ 元的有效刚度）。
   - **各部分的贡献.** $\pi$ 线：$\mu_\infty$、$k_\infty$、$k_1$ 中 $s_r$ 项、$\mathsf D_{21}$ 中的因子 $C_\pi$；$\Omega=0$ 的线：只进入 $\mathsf D_{12}$（在 $k_1$、$\mu_1$、$\mathsf D_{21}$ 中精确相消，包括与振荡谱线的二次交叉项）；振荡谱线：只经精确共振对 $\Omega_k+\Omega_l=\pi$ 进入 $\mathsf D_{21}$——一般位置的谱线与一切三次组合共振（$\Omega=\frac\pi3,\frac{2\pi}3$、$\Omega_k\pm\Omega_l\pm\Omega_m\in\pi\mathbb Z$）的贡献恒等抵消；$e^{\rm str}$：只有 $\hat e^\pi$；$\sigma$：这一阶不出现。
   - **机制.** 引理 5.2 的三个恒等式：均值的分部求和、一阶二次项的精确导数结构（O3CL 引理 5.2 的首阶形式）、一个逐点的三次恒等式。

4. **定理 5.5（临界链的亏指数判据；本地新证）.** 设 (K)。
   - (i) 若 $\Delta^{(r)}>0$，在 (R$_\Sigma$) 下，且谱线有限（或可数而满足 §6 的 (C$_2$)）：链 $r$ 极限圆。对每个 $z\in\mathbb C$，链方程的每个解满足 $u_j=j^{-5/8}(\mathcal A\cos\Theta_j+\mathcal B\sin\Theta_j)+o(j^{-5/8})$，$\Theta_j=4\sqrt{\Delta^{(r)}}\,j^{1/4}+\Theta_\infty+o(1)$，图卡与 $z$ 无关；第二分量满足 $y_{j-1}/s_{j-1}-(\Pi_j-\mu_\infty)u_j=O(j^{-7/8})$（$\Pi_j-\mu_\infty$ 是振荡谱线的 $O(1)$ 剪切，没有振荡谱线时为 $O(j^{-1/2})$）；Wronski 极限 $\lim\mathfrak W_n(u,v)=4\sqrt{\Delta^{(r)}}\,(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v))$。平均后的 $S$-标架中两个分量分别为 $j^{-5/8}=j^{-3/4}\cdot j^{1/8}$ 与 $O(j^{-7/8})=O(j^{-3/4}\cdot j^{-1/8})$，这就是 Jordan 剪切带来的 $j^{\pm1/8}$ 因子；$\sum|u_j|^2\asymp\sum j^{-5/4}<\infty$。
   - (ii) 若 $\Delta^{(r)}<0$，在 (R$_\eta$) 下（谱线有限或可数，只要 (C)；$\eta$ 小于显式门槛 $\eta^{(r)}_*$，$e^{\rm sm}\equiv0$ 时无条件）：链 $r$ 极限点；对每个 $z$ 与每个 $c_2<4\sqrt{|\Delta^{(r)}|}$，有解满足 $|W_j|\ge c_1e^{c_2j^{1/4}}$（$\eta=0$ 时）。这一半边只需 $\hat e^\pi_m\to\hat e^\pi_\infty$，不要 (E$^\pi$) 的速率。
   - (iii) $\Delta^{(r)}=0$ 本文件不判定。
   - (iv) **亏指数表.** 在 (i)(ii) 各自的条件下（椭圆侧 (R$_\Sigma$) 且谱线有限或满足 (C$_2$)；双曲侧 (R$_\Sigma$)，或 $\eta<\eta^{(r)}_*$），记 $\xi:=4\hat e^\pi_\infty-\mathfrak P$。$|\xi|<1$ 时两链类型相反，$\mathrm{def}(T_0)=(1,1)$，极限圆的是 $\mu^{(r)}_\infty=-1$（即 $s_rC_\pi<0$）的那条链；$\xi\,\mathrm{sgn}(C_\pi)>1$ 时两链都极限点，$\mathrm{def}(T_0)=(0,0)$；$\xi\,\mathrm{sgn}(C_\pi)<-1$ 时两链都极限圆，$\mathrm{def}(T_0)=(2,2)$；$|\xi|=1$ 时有一条链 $\Delta=0$。特别地，纯交错调制（$\xi=0$）的临界链 $\mathrm{def}(T_0)=(1,1)$。非临界情形两链类型总相同（$k_\infty$ 与 $r$ 无关）；临界情形的两链分裂来自 $k_1$ 中的 $s_r$ 项。
   - (v) $\mathrm{def}(T_0)=(1,1)$ 时 $T_0$ 的自伴延拓由一个 $U(1)$ 参数给出，全部与 $\Gamma$ 交换（推论 5.6）。

5. **推论 5.7（光滑链；与平均无关的第二条证明）.** 没有振荡谱线、$F_e\subset\{0,\pi\}$，并且大 $m$ 时 $e^{\rm sm}_m=t_m=0$ 时，$Q_j=4\Delta^{(r)}\sqrt j+o(\sqrt j)$。$\Delta^{(r)}<0$ 时 $Q_j$ 终于为负，O2 命题 7.2(c) 的单调解论证直接给出极限点，不需要平均与剪切。

6. **推论 6.1（可数谱线）.** 在 (C) 下，定理 5.5(ii)（极限点半边）对可数谱线成立；(i) 在附加条件 (C$_2$)（$E''$ 的完整二阶加权可和性）下成立。没有 (C$_2$) 时，截断尾部在剪切后变为 $O(\delta j^{-3/4})$，与主项同阶，本文件的方法不判定椭圆半边（注 6.2）。

7. **定理 7.1（$k_\infty>0$：平均相位的 $\log n$ 项；本地新证）.** 在 O3LB 的 (L∞) 下（O3B 的 (L) 是其特例），若另有 $\sum_mm^{-1}|\hat e^\pi_m-\hat e^\pi_\infty|<\infty$，则平均相位
$$\Theta_n=\sqrt{\kappa k_\infty}\,\sqrt n+L^{(r)}\log n+\Theta_\infty+o(1),\qquad L^{(r)}=\frac{\Delta^{(r)}_1}{\sqrt{\kappa k_\infty}},\qquad \Delta^{(r)}_1=-\frac{C_\pi}{\sqrt2}\bigl(s_r+4\hat e^\pi_\infty-\mathfrak P\bigr)-\frac{\sqrt2\,\kappa}4k_\infty c_0 .$$
   - $\Delta_1=c_\varepsilon^2k_1-c_\varepsilon\mathsf D_{21}+c_\varepsilon k_\infty\mathsf D_{12}$ 是 $\det(\Lambda_j-I)-\frac14\mathrm{tr}(\Lambda_j-I)^2-\varepsilon_j^2k_\infty$ 的 $j^{-3/2}$ 系数；在 $k_\infty=0$ 处它就是 $\Delta$。所以 $L$ 与 $\Delta$ 是同一个量在两侧的读法。
   - O3B (M3) 只指出 $k_1\ne0$ 时 $\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散，没有写系数；$k_1$ 单独给出的系数是 $c_\varepsilon k_1/(2\sqrt{k_\infty})$，准确的系数还有共振对（经 $\mathsf D_{21}$）与 $\Omega=0$ 的线（经 $\mathsf D_{12}$）两项；$L$ 可以在 $k_1\ne0$ 时为零，也可以在 $k_1=0$ 时非零（注 7.2）。只有 $\Omega=0$ 的线时 $L=-\frac{\sqrt{2\kappa}}4c_0$，与 O3LB 注 7.6 的复核数值一致。谱线有限、$e^{\rm sm}\equiv0$ 时，$\sqrt{\kappa k_\infty j}+L\log j$ 是渐近相位，(M3) 所说的「规范正规形相位」在本类中存在且系数显式；常数项不规范，(M3) 的选择问题不因此结清。

8. **§8 实际链的读法.** A 路线读法（$\sigma=\frac12$）的频率 $\Omega_\gamma=4\arctan\gamma-\pi$（$\gamma>0$）满足 $|\Omega_\gamma|<\pi$，没有 $\pi$ 线，$C_\pi=0$，临界情形不出现。本候选只对有 $\pi$ 线的 $(\mathcal P,\sigma)$ 相关，且对给定的链只在一个 $\lambda$ 值（$\lambda_c=|C_\pi|/\sqrt{2\pi}$）出现；对 $\{2,3\}$，它的作用是类定理的完整性与定理 7.1 对 (M3) 的输入。

9. **限制（严格部分与 `NUM` 分开）.**
   - $\Delta^{(r)}=0$：不判定。启发式（注 5.8）：若 $(2,1)$ 元的下一阶为 $j^{-3/2}$ 量级的常系数项，剪切 $\mathrm{diag}(1,j^{-1/2})$ 后为 Euler 型系统，两个指数之和为 $-1$，至少一个解不在 $\ell^2$；§9 [Z] 的数值与之相符。
   - 椭圆半边的无结构余项：剪切把 $O(\eta/j)$ 放大为 $O(\eta j^{-3/4})$，与主项同阶。O3U、O3CL 中只造成 $\tau$ 损失的无结构余项在临界椭圆情形一般是致命的：§9 [theorem_two] 中趋于零而满足 O3LB (H3⁺) 的交错共振余项 $e^{\rm sm}_m=A(-1)^mm^{-1/4}\cos(2\Theta_{m/2}+\phi)$ 使包络按 $j^{\gamma}$ 增长，实测 $\gamma$ 与启发式预言 $A/(2^{5/4}\omega_c)$ 相符；$A=0.2$ 时 $\gamma\approx0.224>\frac18$，$|u_j|^2\asymp j^{-0.80}$ 不可和（`NUM`，不承重）。双曲半边对小 $\eta$ 稳健（严格，定理 5.5(ii)）；门槛不可去掉，交错余项可以改变链的类型（定理 5.5(ii) 末）。

**文献定位.** 「本地新证」指本文件给出的完整证明，不主张文献优先权（对外写「据我们所知」）。定理 4.1 属于离散 Levinson／锥（二分）方法；Jordan 剪切是常微分方程中处理特征值合并的标准手法；连续类比的 Bessel 模型（§2 audit_four）只作对照，不承重。本文件不引用、也不依赖未经直读的文献。

**未证断点.** $\Delta^{(r)}=0$；可数谱线时去掉 (C$_2$)；椭圆半边在不可和无结构余项下的情形；实际链的任何输入（含是否存在 $\pi$ 线）；延拓选择。O3 保持 `partially_proved`；本地子命题 O3-CRITICAL-CASE 经独立复核后记为 `reviewed`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

## 1. 目标、对象与范围

### 1.1 对象

同 O3U §1.1 与 O3B §1.1：$W=-J_\sigma^2+\rho^2N+cI$ 作用在 $c_{00}$ 上，$T_0$ 为其闭包，$T_{\max}:=T_0^*$；$\Gamma=(-1)^N$；$T_0=T^0\oplus T^1$，$T^r$ 经 $U_r$ 酉等价于链 Jacobi 矩阵 $\mathfrak J^{(r)}$（O2 (4)）在 $c_{00}$ 上的闭包，链方程为 O2 (5)：$A_{j-1}u_{j-1}+B_ju_j+A_ju_{j+1}=zu_j$（$j\ge1$），$Q_j=B_j+A_j+A_{j-1}=\rho^2m_j+c+\Phi(a,a)_{m_j}$（O2 (6)）。一阶系统与标度为 O2 (21)(22)：$W_j=(u_j,\ y_{j-1}/s_{j-1})^{\mathsf T}$，$y_j=A_j(u_{j+1}-u_j)$，$W_{j+1}=\widetilde M_jW_j$，$\det\widetilde M_j=(1-\frac1j)^{3/2}$。

主计划 O3 的要求：「一般有限素数集、$\sigma>0$ 的亏指数及自伴延拓选择——完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果。双向无界时不擅用 Friedrichs 延拓。」本文件补上 O3U、O3CL 二择一的临界参数点，并给出临界极限圆链的边界数据；不使用 Friedrichs 延拓。

### 1.2 已覆盖与准确承载

- **O3U 定理 B′**：有限谱线类，$k_\infty=1-C_\pi^2/(2\pi\lambda^2)$；(i) $C_\pi^2<2\pi\lambda^2$ 且 $c_*\eta<\frac14$ 时两链极限圆；(ii) $C_\pi^2>2\pi\lambda^2$ 时两链极限点；(iii) 临界情形不判定。其证明（定理 A″）在 $k_\infty\ne0$ 时以 $\Lambda_j$ 的特征标架作 Levinson（椭圆）或锥（双曲）论证；$k_\infty=0$ 时 $\Lambda_j-I$ 的主部 $\varepsilon_jN_\infty$ 幂零，O3U (12) 的判别式退化，特征标架失效。O3U 引理 6.2′ 只给出 $\mu_j-\mu_\infty$、$k_j-k_\infty\in\mathcal S^{-1/2}_2$，没有写出系数。
- **O3CL 定理 B‴**：可数谱线、(C)，同样的二择一，临界情形不判定；定理 A‴ 的截断第二次平均与精确导数结构（引理 5.2）。
- **O3B、O3LB**：$k_\infty>0$ 的 Levinson 图卡、边界辛型与延拓参数化；O3B §8.2 (M3) 指出图卡相位可能含对数漂移（$k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零时 $\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散），但没有给出系数；O3LB 注 7.6 的复核数值给出 $\Omega=0$ 那条线的 $\log j$ 系数 $-\frac{\sqrt{2\kappa}}4c_0$（`NUM`）。
- **O2 命题 7.2**：纯交错调制 $a_m=\alpha_m\exp(C(-1)^mm^{-1/2})$，$C^2\gtrless2\pi\lambda^2$ 的二择一，临界值除外；(c) 的单调解论证。
- **A-CHAIN-IS-CCM24-27（THM）** 所说的「Jordan 盒临界情形（Kato 稳定性不可用）」指链传递矩阵的首阶 $I+\mathrm{Nil}$ 结构：$B_j$ 与 $-(A_j+A_{j-1})$ 的 $O(j^2)$ 部分相消，剩下 $O(j)$ 的势与 $O(j^2)$ 的动能竞争。这对一切这类链成立，由 O2 的标度 $\varepsilon_j$ 处理。本文件的临界情形是 $\varepsilon_j$ 标度下的**第二层** Jordan 盒：$\varepsilon_j$ 阶的矩阵 $N_\infty=\widehat N(\mu_\infty,0)$ 本身幂零。两者不同。
- **正式记录.** 准确状态见 §1.4。A 路线的频率律、选择规则、振幅与余项形式对 $d_n$ 都不是定理（`CONJ`／`NUM`），只出现在 §8 的读法中。

### 1.3 本文件证明什么、不证明什么

**证明：** 引理 3.1；定理 4.1；引理 5.1、5.2，命题 5.3；定理 5.5，推论 5.6、5.7；推论 6.1；定理 7.1；推论 8.1（作为以显式输入为条件的条件式）。

**不证明：** $\Delta^{(r)}=0$ 的情形（注 5.8 只给启发式）；可数谱线椭圆半边在 (C$_2$) 之外的情形；不可和无结构余项下的椭圆半边（注 5.9 只给启发式与 `NUM`）；实际链的任何渐近；延拓选择。数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

| 记录／结果 | 状态 | ref | 准确用途 | 承重 |
|---|---|---|---|---|
| O3U §1.1、§3，引理 3.1′、3.2，(2)、(4)，(H3′)(H4′) 与 (16)，定理 A″ 证明第 1–4 步（含 (10)–(12)），引理 5.1（锥）及其证明，(19)–(21)，引理 6.1′（含 (c)）、6.2′，引理 6.3′ 及其证明 (i)–(v) 与 (24)，§6.4 的 (25)(26) 与 (ii) 的证明 | 本地 reviewed | proofs/route-c-o3-unified-chain-averaging.md | 对象与 $\Gamma$ 约化；分链、参照；参数；$\widehat N$；数列假设与常数 $\bar C$、$\mathfrak c$；剪切与平均；锥；链势分解；$\lvert\Pi_j\rvert$ 的界；预剪切；极限点的推出 | 是 |
| O3U 定理 B′（含 (iii)）、推论 8.1、audit_eight 行；O3CL 定理 B‴（含 (iii)）、推论 7.1、audit_two 行、§0 第 5 条 | 本地 reviewed | 同上；proofs/route-c-o3-countable-line-averaging.md | 被补全的结论（临界情形）；非临界 $\lambda$ 的读法；路线比较 | 否 |
| O3CL (2)、(4)，定义 3.1，引理 3.2、3.3，定理 A‴ 及其证明（第 1–3 步，含截断），注 4.1，§5.1，引理 5.1–5.3，(9)–(15)，§5.5 对 (D1)–(D3⁺) 的验证与预剪切 | 本地 reviewed | proofs/route-c-o3-countable-line-averaging.md | 原函数记号；$\lVert\Delta Y-(G'-\bar N)\rVert\le K/j$；可数三角类；$\mathcal K=L^{-1}T^{(1)}T^{(2)}$、$\bar N$、$E''$、$\Lambda$；Bohr 系数与表示无关；$E$ 的显式形式；精确导数结构 | 是 |
| O3B §1.1，(1)，定义 3.1，引理 3.2（等模 Levinson）及其证明，定理 C（含 (b) 第 2–4 步与 (3)–(6)），注 3.3，命题 D1 与 (9)，定理 D2（含 (ii)(iv) 的证明），注 5.2，定义 5.3，命题 D3(a)–(c)，§8.2 (M3) | 本地 reviewed | proofs/route-c-o3-lc-boundary-data.md | $z$ 的进入方式；Levinson 引理；图卡与 $z$ 无关；Wronski 恒等式与振幅归一；边界辛型与延拓；渐近相位；(M3) 的表述 | 是（(M3) 否，只作比较） |
| O3LB (L∞)、(H3⁺)，引理 5.1(a)–(c) 及其证明，引理 7.2 及其证明，推论 7.3，定理 7.1(a)(c)，引理 3.2，注 7.6 | 本地 reviewed | proofs/route-c-o3-countable-line-boundary-data.md | 定理 7.1 的设定；逐点的预剪切界与 $\mathcal K$ 的性质（这些证明不用非临界）；$E''$ 的谱优控（(6.1)）；平均相位、图卡相位与漂移；$\Omega=0$ 线的 $\log j$ 系数（`NUM`） | 是（(L∞)、引理 5.1、7.2、定理 7.1(a)(c)）；否（(H3⁺)、推论 7.3、引理 3.2、注 7.6，只作比较） |
| O2 (4)–(7)，§4（定义 4.1–4.2、引理 4.3–4.5），§6.2 与 (21)(22)，引理 6.3 的证明，定理 A 证明第 3 步，(31)–(33)，引理 7.1，推论 7.1′，命题 7.2（含 (c) 的证明） | 本地 reviewed | proofs/route-c-o2-modulated-chain-averaging.md | 链 Jacobi 矩阵与链方程；原函数；演算；标度系统；预剪切；第二次平均的交叉项；极限点判据；单调解 | 是 |
| C-ARCH-JACOBI | THM | [Gamma／Jacobi 输入](../inputs/classical-inputs.md) §2（`C-ARCH-JACOBI`） | 参照 $\alpha_m(\sigma)$（经 O3U 引理 3.2） | 是（经已审文件） |
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md；Akhiezer 第 1、4 章；Schmüdgen 第 6 章 | 亏指数 $(0,0)$ 或 $(1,1)$；$(1,1)$ 当且仅当 $\sum\lvert P_k(i)\rvert^2<\infty$ | 是（经 O3U 引理 3.1′(c)、O2 引理 7.1、推论 7.1′） |
| von Neumann 延拓理论 | 背景 | — | 亏指数相等时存在自伴延拓；$\dim\mathrm{Dom}(\mathfrak J_{\max})/\mathrm{Dom}(\mathfrak J_0)=2$ | 是（背景，经 O2 引理 7.1、O3B 命题 D1） |
| 04-ROUTE-C.md §C.1–§C.2 | 正文 | 第 18–26、113–125 行 | 对象与参数规范 | 是（经 O3U §1.1） |
| A-CHAIN-IS-CCM24-27 | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | 链公式；「Jordan 盒临界情形，Kato 不可用」 | 否（§1.2 区分两层 Jordan 盒） |
| A-JACOBI-RESONANCE | CONJ | route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 4.2；numerics -1b | A 路线共振律（对 $d_n$） | 否（§8 的读法） |
| A-CLOSURE-DEFECT | NUM | route-a/legacy/attempts/semilocal/no-pearson-closure.md Sec 3–5 | 选择规则、$\{2,3\}$ 线表、近 1 族 | 否（§8） |
| A-RESONANCE-FREQ-ARITH、A-FREQ-IS-GUDERMANN | THM | route-a/legacy/attempts/semilocal/no-pearson-closure.md Prop B、Cor 2.1；route-a/legacy/attempts/semilocal/single-prime-resonance.md Thm 5、Cor 5.1–5.2 | $\Omega_2+\Omega_3=\pi$ 等精确共振对的例子；$\lvert\Omega_\gamma\rvert<\pi$ | 否（§8、§9 [E] 的例子） |
| A-RESONANCE-SPECTRUM | NUM | route-a/legacy/attempts/semilocal/single-prime-resonance.md Sec 7.1、7.2、7.4 | 单素数余项形式 | 否（§8） |
| UNVER-RESONANCE-LAST-STEP | OPEN | route-a/legacy/attempts/semilocal/single-prime-resonance.md §6、§7.2、§7.3 | 单素数共振律余下的一步 | 否（§8） |
| A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK | NUM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Prop 4.3；route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 10；route-a/legacy/attempts/semilocal/floquet-block-refuted.md | 背景与路线比较 | 否 |
| A-PR-ARCHIMEDEAN-WKB | THM-COND | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Cor 4.1、4.2 | 不使用 | 否 |
| S-HERMITE-DEFICIENCY、CCM24-T1-S4 | THM | shared/legacy/attempts/extension-flow.md Sec 3；CCM24 Thm 1 | 背景与一致性 | 否 |
| UNVER-C-PROLATE-REALIZATION | OPEN | route-c/legacy/attempts/variation/weight-variation.md §7；04-ROUTE-C.md §C.2 | 原目标；O3 为子问题 (i) 的一般参数部分 | 目标，不是输入 |
| Bessel 函数的渐近（$J_2,Y_2,I_2,K_2$） | 未入单（经典） | — | §2 audit_four 的连续对照模型 | 否（不承重） |

91-SOURCES 中没有离散 Levinson、Harris–Lutz、Liouville–Green、Jordan 剪切或锥（二分）论证的条目。本文件所用部分逐一自证（引理 3.1、定理 4.1），其余经已审的本地文件（O3B 引理 3.2、O3U 引理 5.1 的证明）承载。

## 2. 路线比较

记号：$\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$ 为平均系统（O3U 第 3 步、O3CL 定理 A‴ 第 3 步），$S$-标架中 $\Lambda^S_j-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+\mathcal D_j$（$k_j$、$\mathcal D_j$ 见命题 5.3），临界时主部 $\varepsilon_j\widehat N(0,0)=\varepsilon_j\begin{pmatrix}0&1\\0&0\end{pmatrix}$。

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 未证断点／结论 |
|---|---|---|---|---|---|
| audit_one：Jordan 剪切加等模 Levinson／锥（**选择**） | $S$-标架中作 $\mathrm{diag}(1,j^{-1/4})$ 剪切，得 $I+j^{-3/4}B+O(j^{-1})$；$\Delta>0$ 时等模对角化后用 O3B 引理 3.2，$\Delta<0$ 时用一般衰减率的锥引理 3.1；振幅由行列式与 Wronski 恒等式固定 | O3U／O3CL 平均系统的显式 $1/j$ 系数（命题 5.3）；O3B 引理 3.2；O3U 引理 5.1 的证明 | 同 O3U：链闭包，$T_0^*=T_{\max}$（O3U 引理 3.1′） | 余项须 $j^{1/4}$ 加权可和：(E$^\pi$)、(R$_\Sigma$)；双曲半边只需 (R$_\eta$) 与 $\hat e^\pi_m\to\hat e^\pi_\infty$ | 定理 4.1、5.5；$\Delta=0$ 除外 |
| audit_two：化为二阶差分方程的 Liouville–Green 变换 | 把链写成 $\Delta(A\nabla u)+Q^{\rm eff}u=0$，以 $(A_jQ^{\rm eff}_j)^{-1/4}$ 归一、以 $\sum\sqrt{Q^{\rm eff}/A}$ 为相位 | 光滑链（无振荡谱线）：$Q_j=4\Delta\sqrt j+o(\sqrt j)$；有振荡谱线时需先作平均，得到 $Q^{\rm eff}$ 的 $\sqrt j$ 阶 | 同上 | 离散 Liouville–Green 的误差估计须自证 | 光滑链时与 audit_one 等价（$(A_jQ_j)^{-1/4}\asymp j^{-5/8}$，相位 $\sum\sqrt\Delta j^{-3/4}$）；一般情形 $Q^{\rm eff}$ 的二阶 Kapitza 修正正是命题 5.3 的内容，故不另立 |
| audit_three：Prüfer／比较与单调性 | 双曲侧 $Q_j<0$ 时取单调解（O2 命题 7.2(c)）；椭圆侧 Sturm 比较给振荡 | 光滑链：$Q_j=4\Delta\sqrt j+o(\sqrt j)$ | 同上 | 只对光滑链；椭圆侧只得振荡，不得 $\ell^2$ | 推论 5.7：光滑链的极限点半边的独立初等证明；有振荡谱线时 $Q_j$ 含 $O(j^{3/2})$ 的变号振荡，单调性失效（同 O3U audit_eight） |
| audit_four：显式对照模型（连续 Bessel） | $(4x^2y')'+4\Delta\sqrt x\,y=0$ 的解为 $x^{-1/2}Z_2(4\sqrt\Delta\,x^{1/4})$，$\Delta<0$ 时为 $x^{-1/2}I_2,K_2(4\sqrt{\lvert\Delta\rvert}x^{1/4})$ | Bessel 渐近（未入单，经典） | — | 连续类比，不是离散链 | 给出 $x^{-5/8}\cos(4\sqrt\Delta x^{1/4}+\cdot)$ 与 $x^{-5/8}e^{\pm4\sqrt{\lvert\Delta\rvert}x^{1/4}}$，与定理 4.1 的指数一致；$\Delta=0$ 的类比为 Euler 方程 $4\rho(\rho+1)+q=0$，$\rho_1+\rho_2=-1$（注 5.8）；不承重 |
| audit_five：O3U 的 $\Lambda$ 特征标架直接 Levinson | 不剪切 | — | — | — | 被阻断：$V_j$ 的条件数 $\asymp j^{1/4}$，$V_{j+1}^{-1}V_j-I$ 的量级 $j^{-1}$ 不可和（§4 开头） |
| audit_six：把临界链当作非临界链的极限 | 对 $\lambda\to\lambda_c$ 用 O3U 定理 B′ 的一致性 | — | — | 常数 $\varkappa_V$ 与 $\lambda_c$ 处发散 | 被阻断：二择一的常数在临界点不一致；极限过程不给出临界链本身的类型 |

**机制不同的路线.** audit_one（剪切后等模／二分）、audit_two（标量 Liouville–Green）、audit_three（单调性与比较）、audit_four（可解模型）四条机制不同。audit_two 在光滑链上与 audit_one 等价，在一般链上需要的 $Q^{\rm eff}$ 正是命题 5.3；audit_three 对光滑链的双曲侧给出独立的初等证明（推论 5.7），作为 audit_one 的交叉核对；audit_four 只作对照。audit_five、audit_six 被阻断。在现有输入下，覆盖全部情形（含振荡谱线、共振对、可数谱线的双曲侧）的只有 audit_one。

**Q 检验.**
- **对照组（Q-CONTROL）.** 阳性对照：光滑临界链（§9 [Q]：$\lim Q_j/\sqrt j=4\Delta^{(r)}$ 对 $\sigma$、$c_0$ 无关）；推论 5.7 的单调解（§9 [audit_three]）。零效应对照：一般位置的谱线、$\Omega=\frac\pi3$ 等三次共振、$\Omega=0$ 的线（命题 5.3 预言不改变 $\Delta$，§9 [E][K]）。共振对照：精确共振对与 $\Omega=\frac\pi2$ 的线（预言 $\mathsf D_{21}=-\sqrt{2/\kappa}C_\pi\mathfrak P$，可使两链都极限圆或都极限点）。阴性（越界）对照：§9 [theorem_two] 的交错共振余项（不满足 (R$_\Sigma$)）、§9 [Z] 的 $\Delta=0$。非临界交叉核对：§9 [L] 的 $\log n$ 系数（含 O3LB 注 7.6 的 $\Omega=0$ 情形）。
- **独立性（Q-INDEP）.** 定理 4.1、5.5、7.1 的证明不使用实际 $a_m(\mathcal P,\sigma)$ 的任何性质，也不使用 A 路线的数值记录。
- **循环性（Q-CIRCULAR）.** 推论 8.1 的输入只涉及 $a_m$ 的渐近，不含亏指数或自伴实现的信息；结论不反过来支持输入。
- **等变性（Q-EQUIVARIANT）.** $\Gamma$ 约化同 O3U §3。两条链以同一论证处理，但临界时类型可以不同：$\Delta^{(r)}$ 经 $s_r$ 依赖链。形式对称性核对：把 $m\mapsto m+1$ 作用于线场，交错部分变号，即 $(C_\pi,\hat e^\pi,\mathfrak P,r)\mapsto(-C_\pi,-\hat e^\pi,-\mathfrak P,1-r)$；(0.2) 在此下满足 $\Delta^{(r)}\mapsto\Delta^{(1-r)}$，与「平移一位交换两链」相容（只是首阶读法，$\alpha_m$ 不平移不变）。

## 3. 锥引理（一般衰减率）

**引理 3.1.** 设 $0<\theta<1$。对 $j\ge j_3$ 给定实数 $\lambda^\pm_j\in[\frac12,2]$、$\omega_j>0$，满足 $\lambda^+_j-\lambda^-_j=2\omega_j$、$\omega_j\ge c_0j^{-\theta}$（$c_0>0$），以及 $2\times2$ 复矩阵 $P_j$，$\|P_j\|\le\zeta_j:=\upsilon j^{-\theta}+\upsilon'j^{-1}+\varsigma_j\le\frac1{100}$，其中 $\upsilon,\upsilon'\ge0$，$31\upsilon<2c_0$，$\varsigma_j\ge0$，$\sum_j\varsigma_j<\infty$。则存在 $j_4\ge j_3$，使
$$z_{j+1}=\bigl(\mathrm{diag}(\lambda^+_j,\lambda^-_j)+P_j\bigr)z_j,\qquad z_{j_4}=(1,0)^{\mathsf T}\tag{3.1}$$
的解 $z_j=(\xi_j,\chi_j)^{\mathsf T}$ 对一切 $j\ge j_4$ 满足 $\xi_j\ne0$、$|\chi_j|\le2|\xi_j|$ 与 $|\xi_{j+1}|\ge(\lambda^+_j-3\zeta_j)|\xi_j|$。

$\theta=\frac12$、$\upsilon=0$ 即 O3U 引理 5.1。

*证明.* O3U 引理 5.1 证明中到 O3U (14) 为止的推导只用了 $\lambda^\pm_j\in[\frac12,2]$、$\lambda^+_j-\lambda^-_j=2\omega_j$ 与 $\zeta_j\le\frac1{100}$，逐字成立：若 $\xi_j\ne0$ 且 $\mathfrak k_j:=|\chi_j|/|\xi_j|\le2$，则 $|\xi_{j+1}|\ge(\lambda^+_j-3\zeta_j)|\xi_j|>0$，且
$$\mathfrak k_{j+1}\le(1-\omega_j)\mathfrak k_j+31\zeta_j ,\qquad 0<1-\omega_j\le1 .\tag{3.2}$$
设 $\mathfrak k_i\le2$ 对 $j_4\le i\le j$ 成立且 $\mathfrak k_{j_4}=0$。迭代 (3.2)：
$$\mathfrak k_{j+1}\le31\sum_{i=j_4}^j\zeta_i\prod_{l=i+1}^j(1-\omega_l).$$
分三部分估计。
- (a) 由 $i^{-\theta}\le\omega_i/c_0$ 与套叠恒等式 $\sum_{i=a}^jx_i\prod_{l=i+1}^j(1-x_l)=1-\prod_{l=a}^j(1-x_l)$（对任意实数 $x_l$，按 $j$ 归纳），
$$\sum_{i=j_4}^j\upsilon i^{-\theta}\prod_{l=i+1}^j(1-\omega_l)\le\frac\upsilon{c_0}\Bigl(1-\prod_{l=j_4}^j(1-\omega_l)\Bigr)\le\frac\upsilon{c_0}.$$
- (b) 由 $1-\omega_l\le e^{-c_0l^{-\theta}}$，$\sum_{i=j_4}^j\upsilon'i^{-1}\prod_{l>i}(1-\omega_l)\le\upsilon'\mathfrak S_j$，$\mathfrak S_j:=\sum_{i=j_3}^j\frac1i\exp\bigl(-c_0\sum_{l=i+1}^jl^{-\theta}\bigr)$。下证 $\mathfrak S_j\to0$。由 $\sum_{l=i+1}^jl^{-\theta}\ge(j-i)j^{-\theta}$：$i\le j/2$ 的部分不超过 $(1+\log j)\exp(-\frac{c_0}2j^{1-\theta})\to0$；$i>j/2$ 的部分中 $\frac1i<\frac2j$，而 $\sum_{i>j/2}\exp(-c_0(j-i)j^{-\theta})\le(1-e^{-c_0j^{-\theta}})^{-1}\le1+j^\theta/c_0$（$1-e^{-x}\ge x/(1+x)$），故该部分不超过 $\frac2j(1+j^\theta/c_0)\to0$（$\theta<1$）。
- (c) $\sum_{i\ge j_4}\varsigma_i\prod(1-\omega_l)\le\sum_{i\ge j_4}\varsigma_i$。

因 $31\upsilon/c_0<2$，可取 $j_4\ge j_3$ 使 $31\bigl(\upsilon'\sup_{j\ge j_4}\mathfrak S_j+\sum_{i\ge j_4}\varsigma_i\bigr)\le2-31\upsilon/c_0$。于是 $\mathfrak k_{j+1}\le2$，归纳得 $\mathfrak k_j\le2$、$\xi_j\ne0$ 对一切 $j\ge j_4$ 成立，下界随之成立。$\square$

**注 3.2（门槛的来源）.** (a) 说明与间隙同阶的扰动 $\upsilon j^{-\theta}$ 只要相对 $c_0$ 足够小，锥就保持不变；$\upsilon'j^{-1}$ 型扰动相对间隙 $c_0j^{-\theta}$ 为 $o(1)$，不需要小性。定理 4.1(ii′) 正是用 (a) 吸收被剪切放大的无结构项。

## 4. 定理 4.1：临界平均系统

**定理 4.1.** 设 $W_{j+1}=(\Lambda_j+P_j)W_j$（$j\ge j_0$，$W_j\in\mathbb C^2$），$\Lambda_j=I+X_j$ 为实矩阵，$X_j=(x^{ab}_j)$，$P_j$ 为复矩阵，$\Lambda_j+P_j$ 可逆，并设：

(K1) 存在常数 $c>0$、$\beta\ne0$，使 $x^{11},x^{22}\in\mathcal S^{-1}_1$（实），并且
$$\sum_jj^{-1/4}\bigl|x^{12}_j-cj^{-1/2}\bigr|<\infty,\qquad\sum_jj^{1/4}\bigl|x^{21}_j+\beta j^{-1}\bigr|<\infty .\tag{4.1}$$

(K2) $\sum_jj^{1/4}\|P_j\|<\infty$。

(K2′)（只用于 (ii′)）$P_j=P^{\rm u}_j+P^\ell_j$，$\|P^{\rm u}_j\|\le\upsilon/j$（$\upsilon\ge0$，$P^{\rm u}$ 无结构，可为复），$\sum_jj^{1/4}\|P^\ell_j\|<\infty$。

(K3) 存在 $\beta_0\in\mathbb R$ 与 $K_0$，使对一切 $j_0\le j'<n$，$K_0^{-1}(n/j')^{-2\beta_0}\le\prod_{k=j'}^{n-1}|\det(\Lambda_k+P_k)|\le K_0(n/j')^{-2\beta_0}$。（只用于 (i)。）

令 $\Delta:=c\beta$，$T_j:=\mathrm{diag}(1,j^{-1/4})$，$W^s_j:=T_j^{-1}W_j$。则：

(i) 若 $\Delta>0$ 并设 (K2)(K3)：存在 $j_*$、收敛到 $V^c_\infty:=\begin{pmatrix}1&1\\i\omega_c&-i\omega_c\end{pmatrix}$（$\omega_c:=\sqrt\Delta/c$）的矩阵 $V_j=[v_j,\bar v_j]$、复数 $\lambda_j$（$\mathrm{Im}\,\lambda_j>0$）与 $\Phi_j:=\prod_{k=j_*}^{j-1}\mathrm{diag}(\lambda_k,\bar\lambda_k)=\mathrm{diag}(\mathfrak p_je^{i\Theta_j},\mathfrak p_je^{-i\Theta_j})$，使对每个解，$y_j:=\Phi_j^{-1}V_j^{-1}W^s_j$ 收敛到 $y_\infty$，且 $W^s_{j_*}\mapsto y_\infty$ 是 $\mathbb C^2$ 上的线性双射。其中 $\mathfrak p_j\asymp j^{-\beta_0+1/8}$（两侧以常数为界），$\Theta_j=4\sqrt\Delta\,j^{1/4}+\Theta_\infty+o(1)$。特别地，每个解满足 $W_{j,1}=\mathfrak p_j(e^{i\Theta_j}y^+_\infty+e^{-i\Theta_j}y^-_\infty)+o(\mathfrak p_j)$，$|W_{j,1}|\le K|W_{j_*}|j^{-\beta_0+1/8}$，$|W_{j,2}|\le K|W_{j_*}|j^{-\beta_0-1/8}$。

(ii) 若 $\Delta<0$ 并设 (K2)：对每个 $c_2<4\sqrt{|\Delta|}$，存在 $j_4\ge j_0$、在 $j\ge j_4$ 上的解 $W$ 与 $c_1>0$，使 $|W_n|\ge c_1e^{c_2n^{1/4}}$（$n\ge j_4$）。

(ii′) 若 $\Delta<0$，设 (K2′)，并且 $31\varkappa_c\upsilon<2\sqrt{|\Delta|}$，其中
$$\varkappa_c:=\max(\omega'_c,1/\omega'_c),\qquad\omega'_c:=\sqrt{|\Delta|}/c .\tag{4.2}$$
则对每个 $c_2<4(\sqrt{|\Delta|}-3\varkappa_c\upsilon)$，(ii) 的结论成立。

**不剪切时的断点.** $\Lambda_j-I$ 的主部为 $\begin{pmatrix}0&cj^{-1/2}\\-\beta j^{-1}&0\end{pmatrix}$。其特征值为 $\pm i\sqrt\Delta j^{-3/4}$ 量级，特征向量 $(1,\pm i\sqrt{\Delta/c^2}\,j^{-1/4})^{\mathsf T}$ 在 $j\to\infty$ 时合并到 $(1,0)^{\mathsf T}$：特征向量矩阵的条件数按 $j^{1/4}$ 增长，$V_{j+1}^{-1}V_j-I$ 的量级 $j^{-1}$ 不可和，O3U 第 4 步的 Levinson 论证失效（§2 audit_five）。$T_j$ 正是把这两个方向按 $j^{-1/4}$ 拉开的剪切。

*证明.* **第 1 步（剪切）.** 令 $t_j:=j^{-1/4}$，$\tau_j:=t_j/t_{j+1}=(1+\frac1j)^{1/4}$。$W^s_{j+1}=T_{j+1}^{-1}(\Lambda_j+P_j)T_jW^s_j=(\Lambda^c_j+P^c_j)W^s_j$，其中
$$\Lambda^c_j:=\begin{pmatrix}1+x^{11}_j&cj^{-3/4}\\-\beta j^{-3/4}&(1+x^{22}_j)\tau_j\end{pmatrix},\qquad P^c_j:=\begin{pmatrix}0&t_jx^{12}_j-cj^{-3/4}\\x^{21}_j/t_{j+1}+\beta j^{-3/4}&0\end{pmatrix}+T_{j+1}^{-1}P_jT_j .\tag{4.3}$$
（直接相乘：$T_{j+1}^{-1}XT_j$ 的元素为 $x^{11}$、$t_jx^{12}$、$x^{21}/t_{j+1}$、$\tau_jx^{22}$。）由 (4.1)：$|t_jx^{12}_j-cj^{-3/4}|=j^{-1/4}|x^{12}_j-cj^{-1/2}|$；$|x^{21}_j/t_{j+1}+\beta j^{-3/4}|\le(j+1)^{1/4}|x^{21}_j+\beta j^{-1}|+|\beta|j^{-1}|(j+1)^{1/4}-j^{1/4}|\le2j^{1/4}|x^{21}_j+\beta j^{-1}|+|\beta|j^{-7/4}$；$T_{j+1}^{-1}P_jT_j$ 的各元素不超过 $(j+1)^{1/4}\|P_j\|$。所以在 (K2) 下 $\sum_j\|P^c_j\|<\infty$；在 (K2′) 下 $P^c_j=P^{c,\ell}_j+T_{j+1}^{-1}P^{\rm u}_jT_j$，$\sum\|P^{c,\ell}_j\|<\infty$，并且对每个 $\tau>0$，大 $j$ 时
$$\|T_{j+1}^{-1}P^{\rm u}_jT_j\|\le\frac\upsilon j\bigl(1+t_j+t_{j+1}^{-1}+\tau_j\bigr)\le(1+\tau)\,\upsilon\,j^{-3/4}.\tag{4.4}$$

**第 2 步（主部的特征数据）.** 令 $y^{22}_j:=(1+x^{22}_j)\tau_j-1\in\mathcal S^{-1}_1$（$\tau_j-1\in\mathcal S^{-1}_\infty$，O2 引理 4.3(a)(b)），$d_j:=\frac12(x^{11}_j+y^{22}_j)$、$e_j:=\frac12(y^{22}_j-x^{11}_j)$，二者属于 $\mathcal S^{-1}_1$。$\Lambda^c_j$ 的特征方程为 $(\lambda-1-d_j)^2=e_j^2-\Delta j^{-3/2}$。$e_j^2j^{3/2}\in\mathcal S^{-1/2}_1$。

- $\Delta>0$：大 $j$ 时特征值为 $\lambda^\pm_j=1+d_j\pm i\omega_j$，$\omega_j:=\sqrt{\Delta j^{-3/2}-e_j^2}=\sqrt\Delta\,j^{-3/4}\sqrt{1-e_j^2j^{3/2}/\Delta}\in\sqrt\Delta\,j^{-3/4}(1+\mathcal S^{-1/2}_1)$（O2 引理 4.3(c)）。特征向量 $v^\pm_j:=\bigl(1,\ (\lambda^\pm_j-1-x^{11}_j)j^{3/4}/c\bigr)^{\mathsf T}=\bigl(1,\ (e_j\pm i\omega_j)j^{3/4}/c\bigr)^{\mathsf T}$，其中 $e_jj^{3/4}/c\in\mathcal S^{-1/4}_1$，$\omega_jj^{3/4}/c\in\omega_c(1+\mathcal S^{-1/2}_1)$。故 $V_j:=[v^+_j,v^-_j]\in V^c_\infty+\mathcal S^{-1/4}_1$，$\det V^c_\infty=-2i\omega_c\ne0$，$\|V_{j+1}-V_j\|=O(j^{-5/4})$ 可和，大 $j$ 时 $\|V_j^{-1}\|$ 有界。$\Lambda^c_j$ 实，故 $\lambda^-_j=\overline{\lambda^+_j}$，$v^-_j=\overline{v^+_j}$。
- $\Delta<0$：大 $j$ 时 $\lambda^\pm_j=1+d_j\pm\omega_j$ 为实数，$\omega_j:=\sqrt{|\Delta|j^{-3/2}+e_j^2}\in\sqrt{|\Delta|}\,j^{-3/4}(1+\mathcal S^{-1/2}_1)$；$v^\pm_j=(1,(e_j\pm\omega_j)j^{3/4}/c)^{\mathsf T}$，$V_j\in V^{c,-}_\infty+\mathcal S^{-1/4}_1$，$V^{c,-}_\infty:=\begin{pmatrix}1&1\\\omega'_c&-\omega'_c\end{pmatrix}$，$\det V^{c,-}_\infty=-2\omega'_c$，$\|V_{j+1}-V_j\|=O(j^{-5/4})$。$V^{c,-}_\infty$ 的条件数为 (4.2) 的 $\varkappa_c$（$(V^{c,-}_\infty)^{\mathsf T}V^{c,-}_\infty$ 的特征值为 $2$、$2\omega'^2_c$）。

两种情形都令 $z_j:=V_j^{-1}W^s_j$。由 $\Lambda^c_jV_j=V_j\,\mathrm{diag}(\lambda^\pm_j)$，
$$z_{j+1}=\bigl(\mathrm{diag}(\lambda^+_j,\lambda^-_j)+P^\sharp_j\bigr)z_j,\qquad P^\sharp_j:=V_{j+1}^{-1}P^c_jV_j+V_{j+1}^{-1}(V_j-V_{j+1})\,\mathrm{diag}(\lambda^\pm_j).\tag{4.5}$$
在 (K2) 下 $\sum_j\|P^\sharp_j\|<\infty$。

**第 3 步（(i)：Levinson 与振幅）.** 设 $\Delta>0$。$\mathrm{diag}(\lambda^\pm_j)+P^\sharp_j=V_{j+1}^{-1}T_{j+1}^{-1}(\Lambda_j+P_j)T_jV_j$ 可逆，$\sum\|P^\sharp_j\|/|\lambda^+_j|<\infty$（$\lambda^\pm_j\to1$）。取 $j_*$ 为上述各门槛的最大者，令 $\lambda_j:=\lambda^+_j$、$\mathfrak p_j:=\prod_{k=j_*}^{j-1}|\lambda_k|$、$\Theta_j:=\sum_{k=j_*}^{j-1}\arg\lambda_k$。O3B 引理 3.2（等模对角的 Levinson 引理）给出 $y_j=\Phi_j^{-1}z_j\to y_\infty$ 与双射性。

*振幅.* $|\lambda_k|^2=\det\Lambda^c_k$。对 $2\times2$ 矩阵，$\det(\Lambda^c+P^c)=\det\Lambda^c+\mathrm{tr}(\mathrm{adj}(\Lambda^c)P^c)+\det P^c$，故大 $k$ 时 $|\det(\Lambda^c_k+P^c_k)-\det\Lambda^c_k|\le3\|P^c_k\|$；又 $\det(\Lambda^c_k+P^c_k)=\tau_k\det(\Lambda_k+P_k)$，$\det\Lambda^c_k\to1$，$\sum\|P^c_k\|<\infty$。于是 $\prod_{k=j'}^{n-1}\det\Lambda^c_k\asymp\prod_{k=j'}^{n-1}|\det(\Lambda_k+P_k)|\cdot\prod_{k=j'}^{n-1}\tau_k$，由 (K3) 与 $\prod_{k=j'}^{n-1}\tau_k=(n/j')^{1/4}$ 得 $\mathfrak p_n^2\asymp n^{-2\beta_0+1/4}$，即 $\mathfrak p_n\asymp n^{-\beta_0+1/8}$。

*相位.* $\arg\lambda_k=\arctan\bigl(\omega_k/(1+d_k)\bigr)=\omega_k+O(\omega_k|d_k|+\omega_k^3)=\sqrt\Delta\,k^{-3/4}+O(k^{-5/4})$。而 $\sum_{k=1}^{j-1}k^{-3/4}=4j^{1/4}+\zeta(\frac34)+O(j^{-3/4})$，故 $\Theta_j=4\sqrt\Delta\,j^{1/4}+\Theta_\infty+o(1)$。

*分量.* $W_j=T_jV_j\Phi_jy_j$。$V_j$ 的第一行为 $(1,1)$，故 $W_{j,1}=\mathfrak p_j(e^{i\Theta_j}y^+_j+e^{-i\Theta_j}y^-_j)$；$W_{j,2}=j^{-1/4}(V_j\Phi_jy_j)_2=O(j^{-1/4}\mathfrak p_j|y_j|)$。由 O3B 引理 3.2 的证明，$|y_j|\le e^{s}|y_{j_*}|$（$s$ 为该证明中的 $\sum_j\|\mathfrak r_j\|$），$|y_{j_*}|\le K|W_{j_*}|$，得 (i) 的界。

**第 4 步（(ii)(ii′)：锥）.** 设 $\Delta<0$。给定 $\tau\in(0,\frac1{10})$。大 $j$ 时 $\lambda^\pm_j\in[\frac12,2]$，$\lambda^+_j-\lambda^-_j=2\omega_j$，$\omega_j\ge c_0j^{-3/4}$，$c_0:=(1-\tau)\sqrt{|\Delta|}$。在 (K2) 下 $\|P^\sharp_j\|\le\varsigma_j$，$\sum\varsigma<\infty$；在 (K2′) 下，由 (4.4) 与 $\|V_{j+1}^{-1}\|\|V_j\|\to\varkappa_c$，大 $j$ 时 $\|P^\sharp_j\|\le\upsilon_sj^{-3/4}+\varsigma_j$，$\upsilon_s:=(1+\tau)^2\varkappa_c\upsilon$。取 $\tau$ 足够小使 $31\upsilon_s<2c_0$（可能，因 $31\varkappa_c\upsilon<2\sqrt{|\Delta|}$），引理 3.1（$\theta=\frac34$，$\upsilon'=0$）给出 $j_4$ 与解 $z$，$|\xi_{j_4}|=1$，$|\xi_{j+1}|\ge(\lambda^+_j-3\zeta_j)|\xi_j|$。由 $\lambda^+_j=1+d_j+\omega_j\ge1-Kj^{-1}+c_0j^{-3/4}$ 与 $\log(1+x)\ge x-x^2$（$|x|\le\frac12$），
$$\log|\xi_n|\ge(c_0-3\upsilon_s)\sum_{j=j_4}^{n-1}j^{-3/4}-K\log n-K\ge4(c_0-3\upsilon_s)(1-\tau)\,n^{1/4}-K\log n-K' .$$
$31\upsilon_s<2c_0$ 推出 $3\upsilon_s<c_0$，指数为正。最后 $|W_n|=|T_nV_nz_n|\ge n^{-1/4}\|V_n^{-1}\|^{-1}|z_n|\ge c\,n^{-1/4}|\xi_n|$（$T_n$ 的最小奇异值为 $n^{-1/4}$）；$\tau$ 任意小，多项式因子被吸收，得 (ii)（$\upsilon=0$）与 (ii′)。$\square$

**注 4.2（只需 $j^{1/4}$ 加权可和）.** (K1)(K2) 的权 $j^{\pm1/4}$ 正是剪切的放大与压缩：$(2,1)$ 元放大 $j^{1/4}$，$(1,2)$ 元压缩 $j^{-1/4}$，对角元不变。所以平均系统的余项只要 $(2,1)$ 元为 $O(j^{-5/4-\delta})$、其余为 $O(j^{-1-\delta})$ 即可；O3U、O3CL 平均步骤的结构性余项都是 $O(j^{-3/2})$（定理 5.5 第 1、2 步），满足这一点。双曲半边不需要 (K3)：多项式因子被 $e^{c_2n^{1/4}}$ 吸收。

## 5. 临界链

### 5.1 首阶符号与三个恒等式

固定链 $r$。按 O3U (19)–(21) 与 O3CL (9)，$d=\delta+e^{\rm str}$，$g_j=d_{m_j-1}-d_{m_j-2}$，$h_j=d_{m_j}g_{j+1}$，$\mathfrak w_j=\alpha_{m_j-1}/s_{j-1}$，$\Pi_j=-\mathfrak w_jg_j$，$\pi_j=\Pi_j-\Pi_{j+1}$，$\varrho=\varrho^{\rm q}+\varrho^{\rm lin}$，$X^{\rm lin}_j=d_{m_j+1}/\alpha_{m_j+1}+d_{m_j}/\alpha_{m_j}$。把谱线场分为三部分：
$$\hat\delta_m:=\frac{\delta_m}{\sqrt m}=a_m+C_\pi(-1)^m+c_0,\qquad a_m:=\hat\delta^{\rm osc}_m=\sum_{\Omega_k\in(0,\pi)}C_k\cos(\Omega_km+\varphi_k),\qquad\nabla a_m:=a_{m+1}-a_m .$$
在链变量中（$m=m_j$），$a_{m_j+s}$ 是常系数三角级数：$e^{i\Omega m_j}=e^{i\Omega r}e^{2i\Omega j}$，链频率为 $2\Omega$；移位 $S$ 把 $e^{i\Omega m}$ 乘以 $e^{2i\Omega}$。零链频的乘积 $e^{i\omega m_j}$（$2\omega\equiv0$）取值 $e^{i\omega r}$：$\omega\equiv\pi$ 时为 $s_r$。下文的均值都按此理解（O2 引理 4.5）。定义链变量的常系数序列
$$p_j:=-\sqrt{\tfrac2\kappa}\,\nabla a_{m_j},\qquad\chi_j:=\frac{\sqrt{2\kappa}}4\bigl(a_{m_j}+a_{m_j+1}+2c_0\bigr),\qquad\varphi_j:=\frac2\kappa\,a_{m_j-1}\nabla a_{m_j-2},\qquad\psi_j:=\nabla a_{m_j-2},\tag{5.1}$$
$$\mathcal Q_j:=-(\nabla a_{m_j-2})^2+a_{m_j}\nabla a_{m_j}-a_{m_j-2}\nabla a_{m_j-2},\qquad\ell_j:=\frac2\kappa\bigl(s_rC_\pi\,\Delta^3a_{m_j-2}+c_0\,(\psi_{j+1}-\psi_j)\bigr),\tag{5.2}$$
其中 $\Delta^3a_{m-2}=a_{m+1}-3a_m+3a_{m-1}-a_{m-2}$（变量 $m$ 的三阶差分）。

**引理 5.1（首阶符号）.** 设 (H1′)、(H2′)（有限谱线）、O3U (H3′)(H4′)。则：

(a) $\Pi_j=\mu_\infty+p_{j-1}+\mathcal T^{-1/2}_1$，$\Pi_{j+1}=\mu_\infty+p_j+\mathcal T^{-1/2}_1$，$\mu_\infty=2\sqrt2\,s_rC_\pi/\sqrt\kappa$。

(b) $\varrho^{\rm q}_j=-\frac{8C_\pi^2}\kappa+\frac2\kappa\mathcal Q_j+\ell_j+\mathcal T^{-1/2}_1$；$\varrho^{\rm lin}\in\mathcal T^{-1/2}_2$。

(c) $\varepsilon_jX^{\rm lin}_j=\chi_j/j+\mathcal T^{-3/2}_1$；$X^{\rm q}_j:=\frac{d_{m_j}d_{m_j+1}}{\alpha_{m_j}\alpha_{m_j+1}}\in\mathcal T^{-1}_1$；$\frac{\kappa j}{\alpha_{m_j}\alpha_{m_j+1}}=\frac\kappa{4j}+\mathcal S^{-2}_\infty$。

(d) 可数谱线、(C) 下，(a)–(c) 中的常系数序列是绝对收敛的三角级数，余项属于相应的 $\mathcal A^{\mu}_1$，范数由 $\mathfrak C_w$、$\|e^{\rm str}\|$ 与光滑符号的范数控制。

(e) $\mathfrak P$ 是 $a_m^2$ 中 $(-1)^m$ 的系数的两倍：$a_m^2$ 的表示中 $e^{i\pi m}$ 处的系数为 $\frac12\mathfrak P$。

*证明.* (a) $\pi$ 线：$g^\pi_j=C_\pi[(-1)^{m-1}\sqrt{m-1}-(-1)^{m-2}\sqrt{m-2}]=-s_rC_\pi(\sqrt{m_j-1}+\sqrt{m_j-2})$，而 $\mathfrak w_j(\sqrt{m_j-1}+\sqrt{m_j-2})\in2\sqrt{2/\kappa}\,(1+\mathcal S^{-1}_\infty)$（O3U 引理 3.2(a)，$\alpha_{m-1}=2j+O(1)$，$s_{j-1}=2\sqrt\kappa j^{3/2}(1-\frac1j)^{3/2}$），故 $-\mathfrak w_jg^\pi_j=\mu_\infty+\mathcal S^{-1}_\infty$。$\Omega=0$ 的线：$g^0_j=c_0(\sqrt{m_j-1}-\sqrt{m_j-2})=O(j^{-1/2})$，$\mathfrak w_jg^0_j\in\mathcal S^{-1}_\infty$。振荡谱线：$\sqrt{m-1}\cos(\Omega(m-1)+\varphi)-\sqrt{m-2}\cos(\Omega(m-2)+\varphi)=\sqrt{m}\,[\cos(\Omega(m-1)+\varphi)-\cos(\Omega(m-2)+\varphi)]+O(m^{-1/2})$，乘以 $-\mathfrak w_j$ 得 $-\sqrt{2/\kappa}\,\nabla a_{m_j-2}+\mathcal T^{-1/2}_\infty$。$e^{\rm str}$：$\mathfrak w_j(e^{\rm str}_{m-1}-e^{\rm str}_{m-2})\in\mathcal T^{-1/2}_3$。$\Pi_{j+1}$ 同理（$m\mapsto m+2$）。

(b) 由 O3CL (9)，$\varrho^{\rm q}_j=(-g_j^2+h_j-h_{j-1})/(\kappa j)$。$d_m=\sqrt m\,\hat\delta_m+e^{\rm str}_m$，故 $g_j=\sqrt{m_j}\,\gamma_j+\mathcal T^0_3$，$\gamma_j:=\hat\delta_{m_j-1}-\hat\delta_{m_j-2}$（$\sqrt{m-s}-\sqrt m=O(m^{-1/2})$）；$h_j=m_j\hat\delta_{m_j}\gamma_{j+1}+\mathcal T^{1/2}_3$，$h_{j-1}=d_{m_j-2}g_j=m_j\hat\delta_{m_j-2}\gamma_j+\mathcal T^{1/2}_3$。故 $-g^2+h_j-h_{j-1}=m_j\bigl[-\gamma_j^2+\hat\delta_{m_j}\gamma_{j+1}-\hat\delta_{m_j-2}\gamma_j\bigr]+\mathcal T^{1/2}_3$，除以 $\kappa j$（$m_j/(\kappa j)=\frac2\kappa+\mathcal S^{-1}_\infty$）。代入 $\hat\delta=a+C_\pi(-1)^m+c_0$，$\gamma_j=\nabla a_{m-2}-2s_rC_\pi$，$\gamma_{j+1}=\nabla a_m-2s_rC_\pi$，展开（§9 [S4] 符号核对）：
$$-\gamma_j^2+\hat\delta_m\gamma_{j+1}-\hat\delta_{m-2}\gamma_j=-4C_\pi^2+\mathcal Q_j+s_rC_\pi\,\Delta^3a_{m-2}+c_0(\nabla a_m-\nabla a_{m-2}),$$
其中 $s_rC_\pi$ 的线性项为 $s_rC_\pi[4\nabla a_{m-2}-2a_m+\nabla a_m+2a_{m-2}-\nabla a_{m-2}]=s_rC_\pi\Delta^3a_{m-2}$，$c_0C_\pi$ 项相消。$\varrho^{\rm lin}\in\mathcal T^{-1/2}_2$ 即 O3CL 引理 5.1(a)。

(c) $d_m/\alpha_m=\hat\delta_m/\sqrt m+O(m^{-1})$（$\sqrt m/\alpha_m=m^{-1/2}(1+O(m^{-1}))$），故 $X^{\rm lin}_j=(\hat\delta_{m_j}+\hat\delta_{m_j+1})/\sqrt{m_j}+\mathcal T^{-1}_3$。$\pi$ 线在 $\hat\delta_m+\hat\delta_{m+1}$ 中抵消（次阶 $C_\pi(-1)^m(\sqrt m/\alpha_m-\sqrt{m+1}/\alpha_{m+1})=O(m^{-3/2})$）。$\varepsilon_j/\sqrt{m_j}=\frac{c_\varepsilon}{\sqrt2}j^{-1}(1+\mathcal S^{-1}_\infty)$，$\frac{c_\varepsilon}{\sqrt2}=\frac{\sqrt{2\kappa}}4$。其余两式：$|d|\le K\sqrt m$；$\alpha_{m_j}\alpha_{m_j+1}=4j^2(1+\mathcal S^{-1}_\infty)$。

(d) 同上，逐项由 O3CL 引理 3.2(a)–(d)；各谱线对范数的贡献不超过 $K|C_k|$。

(e) $a_m^2=\frac12\sum_{k,l}C_kC_l[\cos((\Omega_k+\Omega_l)m+\varphi_k+\varphi_l)+\cos((\Omega_k-\Omega_l)m+\varphi_k-\varphi_l)]$；$\Omega_k,\Omega_l\in(0,\pi)$ 时 $\Omega_k-\Omega_l\in(-\pi,\pi)$，$\Omega_k+\Omega_l\in(0,2\pi)$，只有 $\Omega_k+\Omega_l=\pi$ 给出 $(-1)^m$。Bohr 系数与表示无关：$a$ 是绝对收敛的殆周期序列（(C) 下同 O3CL §5.1 关于 $C_\pi$ 的论证）。$\square$

**引理 5.2（三个恒等式）.** 设 $f,g$ 为无零频分量的常系数实三角级数（有限，或绝对可和且所用原函数的级数绝对收敛）。

(a)（均值的分部求和）$\langle f\cdot S\!\int g\rangle=-\langle(\int f)\,g\rangle$；特别地 $\langle f\int f\rangle=-\frac12\langle f^2\rangle$。

(b)（精确导数结构）$\frac2\kappa\mathcal Q_j+p_j^2=\varphi_{j+1}-\varphi_j$；$\psi_{j+1}-\psi_j=\nabla a_{m_j}-\nabla a_{m_j-2}$。

(c)（逐点三次恒等式）$(\nabla a_m)^2\bigl[(a_m+a_{m+1})+\nabla a_m-2a_{m+1}\bigr]=0$。

*证明.* (a) $\Delta(FG)_j=(\Delta F)_jG_{j+1}+F_j(\Delta G)_j$，取 $F=\int f$、$G=\int g$；常系数三角级数的差分的均值为零（零频系数乘以 $e^{i0}-1=0$）。第二式取 $g=f$，$S\!\int f=\int f+f$。(b) $\varphi_{j+1}=\frac2\kappa a_{m+1}\nabla a_m$；$\frac2\kappa[(\nabla a_m)^2+a_m\nabla a_m]=\frac2\kappa a_{m+1}\nabla a_m$，$\frac2\kappa[(\nabla a_{m-2})^2+a_{m-2}\nabla a_{m-2}]=\varphi_j$（§9 [S3]）。这是 O3CL 引理 5.2 的首阶形式：$\varphi=\frac2\kappa a_{m-1}\nabla a_{m-2}$ 是 $\Pi^2+F$ 的振荡二次部分的首阶。(c) 方括号为零。$\square$

### 5.2 平均系统的 $1/j$ 系数

**命题 5.3.** 设 (H1′)、(H2′)（有限谱线）、O3U (H3′)(H4′)，$e^{\rm str}$ 的 $\pi$ 系数满足 $\hat e^\pi_m\to\hat e^\pi_\infty$（不要求临界）。按 O3CL 定理 A‴ 的第 1–3 步（$Y$ 取 O3CL (14)，有限谱线时第 3 步取全部频率，O3CL 注 4.1）作平均（O3CL 的 (D2) 含 $k_\infty\ne0$ 一项，临界时不成立；但定理 A‴ 证明第 1–3 步不用这一项，它只在第 4–6 步的特征标架中出现；O3CL §5.5 对 (D1)–(D3⁺) 其余各条的验证也不用它），$\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$，$\bar N_j=\widehat N(\mu_j,1-\mu_j^2)$，$\mu_j=\langle S\Pi^{\rm a}\rangle_j$。令 $S:=I+\mathrm{Nil}(-\mu_\infty)$、$\delta\mu_j:=\mu_j-\mu_\infty$，并令
$$k_j:=1-\mu_j^2+\langle\varrho^{\rm lin}\rangle_j\qquad(\text{有效刚度}).\tag{5.3}$$
则 $S^{-1}\Lambda_jS-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+\mathcal D_j$，其中 $\mathcal D_j:=S^{-1}\langle E''\rangle_jS-\varepsilon_j\begin{pmatrix}0&0\\-\langle\varrho^{\rm lin}\rangle_j&0\end{pmatrix}$ 为实矩阵，元素属于 $\mathcal S^{-1}_1$，并且：

(a) $\delta\mu_j=s_r\kappa^{-1/2}j^{-1/2}(\hat e^\pi_{m_j+1}+\hat e^\pi_{m_j})+\mathcal S^{-1}_1$。特别地 $\delta\mu_j=\mu_1j^{-1/2}+r^\mu_j$，$\mu_1=2s_r\hat e^\pi_\infty/\sqrt\kappa$，$|r^\mu_j|\le Kj^{-1/2}(|\hat e^\pi_{m_j+1}-\hat e^\pi_\infty|+|\hat e^\pi_{m_j}-\hat e^\pi_\infty|)+Kj^{-1}$。

(b) $\langle\varrho^{\rm lin}\rangle_j=-\frac{2\sqrt2\,s_rC_\pi}\kappa j^{-1/2}+\mathcal S^{-1}_1$；于是 $k_j=k_\infty+k_1j^{-1/2}+r^k_j$，$k_\infty=1-\mu_\infty^2$，
$$k_1=-\frac{2\sqrt2\,s_rC_\pi}\kappa-2\mu_\infty\mu_1=-\frac{2\sqrt2\,C_\pi}\kappa\bigl(s_r+4\hat e^\pi_\infty\bigr),\qquad|r^k_j|\le K|r^\mu_j|+Kj^{-1}.\tag{5.4}$$

(c) $(\mathcal D_j)_{21}=\mathsf D_{21}/j+O(j^{-3/2})$，$\mathsf D_{21}=-\sqrt{2/\kappa}\,C_\pi\mathfrak P$。

(d) $(\mathcal D_j)_{12}=\mathsf D_{12}/j+O(j^{-3/2})$，$\mathsf D_{12}=-\frac{\sqrt{2\kappa}}2c_0$。

(e) $\mathrm{tr}\,\mathcal D_j=-(\frac32+\frac\kappa4k_\infty)j^{-1}+O(j^{-3/2})$。

可数谱线、(C) 下，若第 3 步取截断（O3CL 定理 A‴ 第 3 步）或在 (C$_2$) 下取全部频率，(a)–(e) 中的 $\langle E''\rangle$ 都是完整的零频系数（截断保持均值，O3CL 引理 3.2(e)），结论不变，$\mathfrak P$ 为绝对收敛的和。

*证明.* **结构.** $S$ 为常数矩阵，$S^{-1}\widehat N(\mu,k)S=\widehat N(\mu-\mu_\infty,k)$（§9 [S1]）。$S^{-1}\varepsilon_j\bar N_jS=\varepsilon_j\widehat N(\delta\mu_j,1-\mu_j^2)$；O3CL 把 $\varrho^{\rm lin}$ 放在 $E_{21}=-\varepsilon_j\varrho^{\rm lin}_j$（O3CL (13)），它在 $S^{-1}\langle E''\rangle S$ 的 $(2,1)$ 元中以 $-\varepsilon_j\langle\varrho^{\rm lin}\rangle_j$ 原样出现（见下面 (5.5)）；把它与 $1-\mu_j^2$ 合并即 (5.3)。$\mathcal D$ 的元素属于 $\mathcal S^{-1}_1$：$\langle E''\rangle$ 是 $\mathcal T^{-1}_1$（可数时 $\mathcal A^{-1}_1$）元素的零频系数，$\varepsilon_j\langle\varrho^{\rm lin}\rangle\in\mathcal S^{-1}_1$。

**(a)** O3U 引理 6.1′(b) 的证明（O3CL 引理 5.1(c)）：$\langle g\rangle_j=-s_r(c^\pi_{m_j-1}+c^\pi_{m_j-2})+(c^0_{m_j-1}-c^0_{m_j-2})$，$c^\pi_m=C_\pi\sqrt m+\hat e^\pi_m$，$c^0_m=c_0\sqrt m+\hat e^0_m$；$\mathfrak w_j=\kappa^{-1/2}j^{-1/2}(1+\mathcal S^{-1}_\infty)$。$\pi$ 线部分给 $\mu_\infty+\mathcal S^{-1}_\infty$（引理 5.1(a)），$\hat e^\pi$ 给 $s_r\kappa^{-1/2}j^{-1/2}(\hat e^\pi_{m_j-1}+\hat e^\pi_{m_j-2})(1+\mathcal S^{-1}_\infty)$，零频部分给 $\mathcal S^{-1}_1$。$\mu_j=\langle\Pi^{\rm a}\rangle_{j+1}$，$\Pi-\Pi^{\rm a}=\Pi^{\rm r}=O(j^{-1})$（O3CL 引理 5.1(b)）。

**(b)** $\langle\varrho^{\rm lin}\rangle_j=[\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j}+\langle\Phi(d,\alpha)\rangle_j+\langle\mathfrak b\rangle_j]/(\kappa j)$（O3CL (9)）。$\Phi(d,\alpha)_m=d_m\Delta\alpha_m-d_{m-1}\Delta\alpha_{m-2}$，$\Delta\alpha\in1+\mathcal S^{-2}_\infty$：链均值只来自 $\nu\in\{0,\pi\}$，$\pi$ 部分为 $s_r(c^\pi_{m_j}+c^\pi_{m_j-1})=2\sqrt2\,s_rC_\pi\sqrt j+O(1)$，零频部分为 $O(j^{-1/2})$。O3U (20)：$\mathfrak b_j=(\alpha_{m_j}-\alpha_{m_j+1})g_{j+1}+(s_j/s_{j-1}-1)\alpha_{m_j-1}g_j=-g_{j+1}+3g_j+O(j^{-1/2})$（$\alpha_m-\alpha_{m+1}\in-1+\mathcal S^{-2}_\infty$，$(s_j/s_{j-1}-1)\alpha_{m_j-1}\in3+\mathcal S^{-1}_\infty$，$|g|\le K\sqrt j$），$\langle g\rangle_j=-2\sqrt2\,s_rC_\pi\sqrt j+O(1)$，$\langle g\rangle_{j+1}-\langle g\rangle_j=O(j^{-1/2})$，故 $\langle\mathfrak b\rangle_j=-4\sqrt2\,s_rC_\pi\sqrt j+O(1)$。相加除以 $\kappa j$ 得第一式；$\hat e^\pi$ 只进入 $O(1)$ 项，贡献 $O(j^{-1})$。由 (a)，$1-\mu_j^2=1-\mu_\infty^2-2\mu_\infty\delta\mu_j-\delta\mu_j^2$，$2\mu_\infty\mu_1=8\sqrt2\,C_\pi\hat e^\pi_\infty/\kappa$。

**(c)** $S$-标架中的各矩阵：$S^{-1}L_{j+1}=I+\mathrm{Nil}(-\widetilde\Pi_{j+1})$、$L_j^{-1}S=I+\mathrm{Nil}(\widetilde\Pi_j)$，$\widetilde\Pi:=\Pi-\mu_\infty$；$S^{-1}G'_jS=\widehat N(\widetilde\Pi_{j+1},1+\varrho^{\rm q}_j)$；$S^{-1}YS=\begin{pmatrix}\mathcal P&0\\ y&-\mathcal P\end{pmatrix}$，$y:=2\mu_\infty\mathcal P-(\Pi^2+F)$（$\mathcal P$ 为 O3CL (14) 的原函数）；$S^{-1}\bar N_jS=\widehat N(\delta\mu_j,1-\mu_j^2)$。$E''=L_{j+1}EL_j^{-1}+\varepsilon_j^2(G'Y-Y_{j+1}\bar N)$（O3CL (D3⁺)），$E$ 为 O3CL (13)。直接相乘，
$$(S^{-1}E''_jS)_{21}=E_{21}-\widetilde\Pi_{j+1}E_{11}-\widetilde\Pi_{j+1}\widetilde\Pi_jE_{12}+\widetilde\Pi_jE_{22}+\varepsilon_j^2\Bigl[-(1+\varrho^{\rm q}+\widetilde\Pi_{j+1}^2)\mathcal P_j-\widetilde\Pi_{j+1}y_j-y_{j+1}\delta\mu_j-\mathcal P_{j+1}(\delta\mu_j^2+1-\mu_j^2)\Bigr].\tag{5.5}$$
取均值，按引理 5.1 只保留 $O(j^{-1})$：$\widetilde\Pi_{j+1}=p_j+\mathcal T^{-1/2}_1$，$\widetilde\Pi_j=p_{j-1}+\mathcal T^{-1/2}_1$（$\langle\widetilde\Pi\rangle=O(j^{-1/2})$），$\pi_j=p_{j-1}-p_j+\mathcal T^{-1/2}_1$，$E_{11}=\varepsilon_j\pi_jX^{\rm lin}_j-\frac\kappa{4j}(1+\varrho_j)+O(j^{-3/2})$，$E_{12}=-\chi_j/j+\mathcal T^{-3/2}_1$，$E_{22}=-\frac3{2j}+O(j^{-2})$，$\varrho=\varrho^{(0)}+\mathcal T^{-1/2}_1$，$\varrho^{(0)}:=-\frac{8C_\pi^2}\kappa+\frac2\kappa\mathcal Q+\ell$，$\mathcal P=\int p+\mathcal A^{-1/2}_1$（$S\Pi^{\rm a}$ 的振荡部为 $p+\mathcal T^{-1/2}_1$，O3CL 引理 3.3 以 (C) 控制除数）。各项：
- $\langle E_{21}\rangle=-\varepsilon_j\langle\varrho^{\rm lin}\rangle_j$，已并入 $k_j$；
- $\langle\widetilde\Pi_jE_{22}\rangle=O(j^{-3/2})$；$\langle\widetilde\Pi_{j+1}\rangle\frac\kappa{4j}=O(j^{-3/2})$；
- $\varepsilon_j^2\langle\mathcal P_j\rangle=0$，$\varepsilon_j^2\langle y_{j+1}\rangle\delta\mu_j=O(j^{-3/2})$，$\varepsilon_j^2\langle\mathcal P_{j+1}\rangle=0$；
- 余下的 $O(j^{-1})$ 部分为 $\mathsf D_{21}/j$，
$$\mathsf D_{21}=\underbrace{\langle p\,(p_{j-1}-\pi^{(0)}_j)\,\chi\rangle}_{T_1+T_3}+\underbrace{\frac\kappa4\langle p\,\varrho^{(0)}\rangle}_{T_2}+\underbrace{\frac\kappa4\Bigl(-\langle(\varrho^{(0)}+p^2)\textstyle\int p\rangle-\langle p\,y^{(0)}\rangle\Bigr)}_{T_4},\qquad\pi^{(0)}_j:=p_{j-1}-p_j,$$
  其中 $y^{(0)}$ 为 $y$ 的首阶（常系数）部分，$\varepsilon_j^2=\frac\kappa{4j}$。
$p_{j-1}-\pi^{(0)}_j=p_j$，故 $T_1+T_3=\langle p^2\chi\rangle$。

*$T_4$ 化简.* $y=2\mu_\infty\mathcal P-(\Pi^2+F)$。由 O3CL (15)（即 (11) 与 $\Delta\mathcal P=(S\Pi^{\rm a})^{\rm osc}+r^{\mathcal P}$），$\Delta y=2\mu_\infty(S\Pi^{\rm a})^{\rm osc}-(\varrho^{\rm q}_j+\Pi_{j+1}^2)+O(j^{-1})$。按引理 5.1，左端为 $\Delta y^{(0)}+o(1)$，右端为 $2\mu_\infty p-(\varrho^{(0)}+(\mu_\infty+p)^2)+o(1)$；两个主部都是（链变量的）常系数绝对收敛三角级数，其差趋于零，而这类级数的 Bohr 系数由序列唯一确定（系数是 $e^{-i\nu j}f_j$ 的均值），故差恒为零：$\Delta y^{(0)}=2\mu_\infty p-(\varrho^{(0)}+(\mu_\infty+p)^2)=-(\varrho^{(0)}+p^2)-\mu_\infty^2$。这就是 O3CL 引理 5.2 的首阶形式（引理 5.2(b)）。$y^{(0)}$ 有界，差分均值为零，故 $\langle\varrho^{(0)}+p^2\rangle=-\mu_\infty^2$，并且记 $q:=-(\varrho^{(0)}+p^2)^{\rm osc}$，有 $y^{(0)}=\int q+\langle y^{(0)}\rangle$。于是 $T_4=\frac\kappa4(\langle q\int p\rangle-\langle p\int q\rangle)$。由 (b)，$\varrho^{(0)}+p^2=-\frac{8C_\pi^2}\kappa+\Delta\varphi+\ell$，$q=-\Delta\varphi-\ell$，$\int q=-\varphi^{\rm osc}-\int\ell$。由 (a)，$\langle q\int p\rangle=-\langle p\,S\!\int q\rangle$。所以
$$T_4=\frac\kappa4\Bigl[\langle p(\varphi+S\varphi)\rangle+\langle p(\textstyle\int\ell+S\!\int\ell)\rangle\Bigr],\qquad T_2=\frac\kappa4\Bigl[\langle p(S\varphi-\varphi)\rangle-\langle p^3\rangle+\langle p\ell\rangle\Bigr],$$
$$T_2+T_4=\frac\kappa4\Bigl[2\langle p\,S\varphi\rangle-\langle p^3\rangle+2\langle p\,S\!\textstyle\int\ell\rangle\Bigr]\qquad(\ell+\int\ell=S\!\int\ell).$$

*三次项.* 写 $\chi=\chi^{\rm a}+\frac{\sqrt{2\kappa}}2c_0$，$\chi^{\rm a}:=\frac{\sqrt{2\kappa}}4(a_m+a_{m+1})$。代入 $p=-\sqrt{2/\kappa}\nabla a_m$、$S\varphi=\frac2\kappa a_{m+1}\nabla a_m$：
$$\langle p^2\chi^{\rm a}\rangle+\frac\kappa2\langle pS\varphi\rangle-\frac\kappa4\langle p^3\rangle=\frac1{\sqrt{2\kappa}}\Bigl\langle(\nabla a_m)^2\bigl[(a_m+a_{m+1})-2a_{m+1}+\nabla a_m\bigr]\Bigr\rangle=0$$
（引理 5.2(c)；系数 $\frac2\kappa\cdot\frac{\sqrt{2\kappa}}4=\frac1{\sqrt{2\kappa}}$，$\frac\kappa2\cdot\sqrt{\frac2\kappa}\cdot\frac2\kappa=\frac2{\sqrt{2\kappa}}$，$\frac\kappa4(\frac2\kappa)^{3/2}=\frac1{\sqrt{2\kappa}}$）。这对任意线表逐点成立，与频率是否共振无关。

*$c_0$ 项.* $\ell$ 的 $c_0$ 部分为 $\frac2\kappa c_0\Delta\psi$，$\int\Delta\psi=\psi$（$\psi$ 无零频），$S\!\int=\frac2\kappa c_0\nabla a_m$。故 $c_0$ 项之和为 $\frac{\sqrt{2\kappa}}2c_0\langle p^2\rangle+\frac\kappa2\cdot\frac2\kappa c_0\langle p\nabla a_m\rangle=\sqrt{\tfrac2\kappa}c_0\langle(\nabla a)^2\rangle-\sqrt{\tfrac2\kappa}c_0\langle(\nabla a)^2\rangle=0$。

*$C_\pi$ 项.* 余下 $\frac\kappa2\cdot\frac2\kappa s_rC_\pi\langle p\,S\!\int\Delta^3a_{m-2}\rangle$。逐分量：$a$ 的分量 $z_ke^{i\Omega_km}$（$z_k=\frac{C_k}2e^{i\varphi_k}$，$w_k=e^{i\Omega_k}$）在 $p$ 中系数为 $-\sqrt{2/\kappa}\,z_k(w_k-1)$，在 $S\!\int\Delta^3a_{m-2}$ 中为 $z_kw_k^{-2}(w_k-1)^3w_k^2/(w_k^2-1)=z_k(w_k-1)^2/(w_k+1)$。零链频的配对只有两类（引理 5.1(e) 的证明）：
- $(k,-k)$：贡献 $-\sqrt{2/\kappa}|z_k|^2\cdot2\,\mathrm{Re}\bigl[(w_k-1)(\bar w_k-1)^2/(\bar w_k+1)\bigr]=0$，因 $(\bar w-1)/(\bar w+1)=-i\tan\frac\Omega2$ 为纯虚数（§9 [S6]）。所以一般位置的谱线没有贡献。
- $(k,l)$、$\Omega_k+\Omega_l=\pi$：$w_l=-\bar w_k$，零链频乘积取值 $s_r$。两种顺序之和的系数为 $\bar w_k(1+w_k)^2-w_k(1-\bar w_k)^2=4$（$k\ne l$），自配对（$\Omega_k=\frac\pi2$，$w=i$）的系数为 $(i-1)^3/(i+1)=2$（§9 [S6]）。故这一类贡献 $-\sqrt{2/\kappa}\,s_r\cdot4\sum\mathrm{Re}(z_kz_l)$，按有序对求和即 $-\sqrt{2/\kappa}\,s_r\mathfrak P$（$\mathrm{Re}(z_kz_l)=\frac{C_kC_l}4\cos(\varphi_k+\varphi_l)$）。
所以 $\mathsf D_{21}=s_rC_\pi\cdot(-\sqrt{2/\kappa}\,s_r\mathfrak P)=-\sqrt{2/\kappa}\,C_\pi\mathfrak P$。

**(d)** $(S^{-1}E''S)_{12}=E_{12}+\varepsilon_j^2(G'Y-Y_{j+1}\bar N)_{12}$（下三角共轭不改变 $(1,2)$ 元），$(G'Y)_{12}=-\mathcal P_j$，$(Y_{j+1}\bar N)_{12}=\mathcal P_{j+1}$，均值为零；$\langle E_{12}\rangle=-\langle\chi\rangle/j+O(j^{-3/2})=-\frac{\sqrt{2\kappa}}2c_0/j+O(j^{-3/2})$。

**(e)** $\mathrm{tr}(L_{j+1}EL_j^{-1})=\mathrm{tr}(E\,L_j^{-1}L_{j+1})=\mathrm{tr}\,E+E_{12}\pi_j$，其中 $\varepsilon_j\pi_jX^{\rm lin}$ 项与 $E_{12}\pi_j$ 相消，剩 $-\frac\kappa{4j}(1+\varrho)-\frac3{2j}$；$\varepsilon_j^2\langle\mathrm{tr}(G'Y-Y_{j+1}\bar N)\rangle=\varepsilon_j^2(2\langle p\int p\rangle+O(j^{-1/2}))=-\varepsilon_j^2\langle p^2\rangle+O(j^{-3/2})$（引理 5.2(a)）。合计 $-\frac\kappa{4j}(1+\langle\varrho^{(0)}+p^2\rangle)-\frac3{2j}=-\frac\kappa{4j}(1-\mu_\infty^2)-\frac3{2j}$。（这与 $\prod\det\Lambda_j\asymp n^{-3/2}$ 一致：$\det(\Lambda-I)=\varepsilon^2k_\infty+O(j^{-3/2})$。）

**可数谱线.** 引理 5.1(d) 与 5.2 对绝对收敛的级数逐项成立；各原函数的除数由 (C) 控制：$\int p$ 的系数比为 $|e^{i\Omega}-1|/|e^{2i\Omega}-1|=\frac12w(\Omega)$，$\int\Delta^3a$ 的比为 $|e^{i\Omega}-1|^2/|e^{i\Omega}+1|\le2w(\Omega)$，$\int\Delta\psi$ 无除数。误差 $O(j^{-3/2})$ 的常数由 $\mathfrak C_w$ 控制。$\square$

**注 5.4（规范与不变量）.** 平均所用的原函数不唯一：O3U 取 $Y=\int(G'-\langle G'\rangle)$，O3CL 取 (14)（$Y_{21}=-(\Pi^2+F)$ 带非零均值）。二者相差一个非振荡的下三角 $Y_0=\begin{pmatrix}0&0\\y_0&0\end{pmatrix}$ 与 $O(j^{-1/2})$ 的项；前者使平均矩阵改变 $\varepsilon_j^2[\bar N^S,Y_0]+O(j^{-3/2})$，而 $\bar N^S=\widehat N(0,k_\infty)+O(j^{-1/2})$，$[\widehat N(0,k),Y_0]=\mathrm{diag}(y_0,-y_0)$，只改变无迹对角部分。所以 $\mathsf D_{21}$、$\mathsf D_{12}$、迹以及 $\Delta$、定理 7.1 的 $\Delta_1$ 与这一选择无关（§9 [E] 按 O3U 的形式计算，与命题 5.3 一致）；无迹对角部分依赖规范，不进入任何结论。

### 5.3 主定理

**定理 5.5.** 设 (K)，记 $\Delta=\Delta^{(r)}$。

(i) 设 $\Delta>0$ 与 (R$_\Sigma$)，谱线有限。则链 $r$ 极限圆，并且存在与 $z$ 无关的实矩阵 $\mathcal K^c_j$、复数 $\lambda_j$ 与 $V_j$（$j\ge j_*$），使对每个 $z\in\mathbb C$ 与 $z$ 处链方程的每个解 $u$：
$$u_j=j^{-5/8}\bigl(\mathcal A(u)\cos\Theta_j+\mathcal B(u)\sin\Theta_j\bigr)+o(j^{-5/8}),\qquad\frac{y_{j-1}}{s_{j-1}}-(\Pi_j-\mu_\infty)u_j=O(j^{-7/8}),\qquad\Theta_j=4\sqrt\Delta\,j^{1/4}+\Theta_\infty+o(1),\tag{5.6}$$
$u\mapsto(\mathcal A,\mathcal B)(u)$ 是解空间到 $\mathbb C^2$ 的线性双射，系数对唯一；$z$ 实、$u$ 实时系数为实；并且对 $z_1$ 处的解 $u$ 与 $z_2$ 处的解 $v$，
$$\lim_{n\to\infty}\mathfrak W_n(u,v)=w^c_*\bigl(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v)\bigr),\qquad w^c_*=4\sqrt\Delta .\tag{5.7}$$

(ii) 设 $\Delta<0$。若 $e^{\rm sm}\equiv0$（或 (R$_\Sigma$)），则对每个 $z$ 与每个 $c_2<4\sqrt{|\Delta|}$，链方程有解满足 $|W_j|\ge c_1e^{c_2j^{1/4}}$；链 $r$ 极限点（(ii) 中 (E$^\pi$) 可减弱为 $\hat e^\pi_m\to\hat e^\pi_\infty$，不要速率，见第 5 步末）。若只有 (R$_\eta$)，令
$$\eta^{(r)}_*:=\frac{2\sqrt{|\Delta|}}{31\,\varkappa_c\,\phi^2\,(1+\Pi^*)^2\,c_B},\qquad\phi^2:=\frac{3+\sqrt5}2,\quad c_B=4\mathfrak c,\quad\mathfrak c=1+\frac{\bar C}{\lambda\sqrt{2\pi}},\quad\Pi^*:=\limsup_j|\Pi_j|\le\frac{\bar C}{\lambda\sqrt{2\pi}},\tag{5.8}$$
（$\varkappa_c$ 为 (4.2)，$c=c_\varepsilon$；$\bar C$、$\mathfrak c$、$c_B$ 同 O3U (16)(26)，$\Pi^*$ 同 O3CL (D1)，其界由 O3U 引理 6.1′(c)），则 $\eta<\eta^{(r)}_*$ 时链 $r$ 仍极限点，增长率为任意 $c_2<4(\sqrt{|\Delta|}-3\varkappa_c\phi^2(1+\Pi^*)^2c_B\eta)$。门槛不可去掉：交错余项 $e^{\rm sm}_m=\eta(-1)^m$ 等价于把 $\hat e^\pi_\infty$ 移动 $\eta$，两条链的 $\Delta^{(r)}$ 都移动 $-2\sqrt2\,C_\pi\eta$，符号适当且 $|\eta|>|\Delta|/(2\sqrt2|C_\pi|)$ 时链的类型改变：改写后无结构余项为零，变为极限圆的一侧照用定理 5.5(i) 对谱线的条件；等号时平移后的判别量为零，不判定。复核人的对抗数值：$\eta=-0.3$ 把链 $r=0$（$\lambda=1$，$C_\pi=\sqrt{2\pi}$）从 $\Delta=-1.7725$ 的双曲链变为 $\Delta=0.3545$ 的极限圆链。(5.8) 的门槛在 $\sqrt{|\Delta|}\le c_\varepsilon$ 时（此时 $\varkappa_c=c_\varepsilon/\sqrt{|\Delta|}$）与 $|\Delta|$ 同阶，只是常数保守；这与 O3U 定理 B′(ii)（对任意有界的无结构余项成立）不同。

(iii) $\Delta=0$ 不在本定理内。

(iv) 两条链的亏指数按 (0.2) 由 $\mathrm{sgn}\,\Delta^{(0)}$、$\mathrm{sgn}\,\Delta^{(1)}$ 决定：$\mathrm{def}(T_0)=(n,n)$，$n=\#\{r:\Delta^{(r)}>0\}$（两个 $\Delta^{(r)}$ 都非零，椭圆侧满足 (i) 的条件、双曲侧满足 (ii) 的条件时）。§0 第 4 条的表即由 $\Delta^{(r)}=-\frac{|C_\pi|}{\sqrt2}\bigl(\mu^{(r)}_\infty+\mathrm{sgn}(C_\pi)\xi\bigr)$ 读出。

*证明.* **第 1 步（预剪切）.** 把 O3U (H3′)(H4′) 中的 $(e^{\rm sm},t)$ 换为 $(e^{\rm sm}+t,0)$：$e^{\rm sm}+t$ 有界，(H3′)(H4′) 仍成立。O3LB 引理 5.1(a) 的逐点界（$\eta_j$ 换为 $\mathfrak e_j:=\max_{|k-m_j|\le3}|e^{\rm sm}_k+t_k|$；该证明的逐点界不用非临界）给出
$$\widehat M_j(z)=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG^{\rm q}_j+E_j+U_j+\widehat R_j(z),\qquad\|U_j\|\le K(\mathfrak e_j+\mathfrak e_{j+1})/j ,$$
其中 $\widehat R_j(z)$ 由 $z\mathfrak n_j$（$\|\mathfrak n_j\|=O(j^{-3/2})$，O3B (1)）、$O(\mathfrak e_jj^{-3/2})$ 的项（O3U 引理 6.3′ 证明 (ii)(iii) 的 $\Phi(\alpha,e^{\rm sm})/s_j-\Delta H_j$、$A_j-A^{\rm str}_j$ 修正，预剪切修正 $O(|H|/j)$、$\varepsilon_jH_{j+1}H_j$）与 $O(j^{-3/2})$ 的结构性项（O3CL 引理 5.3 中并入 $R$ 的项，如 $\varepsilon_j\pi_jX^{\rm q}_j$）组成。所以 $\sum_jj^{1/4}\|\widehat R_j(z)\|<\infty$。(R$_\Sigma$) 与 (H4′)（$\sum m^{-1/2}|t_m|<\infty$）推出 $\sum_mm^{-3/4}|e^{\rm sm}_m+t_m|<\infty$，故 $\sum_jj^{1/4}\|U_j\|\le K\sum_jj^{-3/4}\mathfrak e_j<\infty$。

**第 2 步（平均）.** O3CL §5.5 已验证 (D1)–(D3⁺)（$k_\infty\ne0$ 一项除外，见命题 5.3 的说明）；O3CL 定理 A‴ 第 1–3 步（谱线有限，第 3 步取全部频率；不用 $k_\infty\ne0$）给出 $W^{(3)}_j:=\mathcal K_j^{-1}\widehat W_j$（$\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$）满足 $W^{(3)}_{j+1}=(\Lambda_j+U'_j+R'''_j)W^{(3)}_j$，$\|U'_j\|\le K\|U_j\|$。O3CL 第 2、3 步的余项：$\rho_j$ 与展开项以 $K\|\widehat R_j\|+Kj^{-3/2}+K\varepsilon_j\|U_j\|$ 为界，第 3 步的交叉项为 $O(\varepsilon_j/j)$、$O(j^{-2})$、$O(\|Z_j\|\|U'_j\|)$。所以 $\sum j^{1/4}\|R'''_j\|<\infty$。$\mathcal K_j$ 有界、逆有界，第一行趋于 $(1,0)$，$\det\mathcal K_j\to1$，与 $z$ 无关（O3LB 引理 5.1(b) 的证明，它只用 $\Pi$、$Y$ 有界，不用非临界；加上 $T^{(2)}_j=I+Z_j$，$Z_j=O(j^{-1})$）。

**第 3 步（验证定理 4.1 的假设）.** 令 $W^S_j:=S^{-1}W^{(3)}_j$，$\Lambda^S_j:=S^{-1}\Lambda_jS$，$P_j:=S^{-1}(U'_j+R'''_j)S$。由命题 5.3，$X_j:=\Lambda^S_j-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+\mathcal D_j$：
- $x^{11}=\varepsilon_j\delta\mu_j+\mathcal D_{11}$、$x^{22}=-\varepsilon_j\delta\mu_j+\mathcal D_{22}$ 属于 $\mathcal S^{-1}_1$（$\delta\mu\in\mathcal S^{-1/2}_2$，O3CL 引理 5.1(c)）；
- $x^{12}=\varepsilon_j+\mathcal D_{12}=c_\varepsilon j^{-1/2}+O(j^{-1})$；
- $x^{21}=-\varepsilon_j(\delta\mu_j^2+k_j)+\mathcal D_{21}$。由 (Crit)，$k_\infty=0$；由 (5.4) 与命题 5.3(c)，$x^{21}_j=-\beta j^{-1}+b_j$，
$$\beta:=c_\varepsilon k_1-\mathsf D_{21}=-\sqrt{\tfrac2\kappa}\,C_\pi\bigl(s_r+4\hat e^\pi_\infty-\mathfrak P\bigr),\qquad|b_j|\le Kj^{-1}\bigl(|\hat e^\pi_{m_j+1}-\hat e^\pi_\infty|+|\hat e^\pi_{m_j}-\hat e^\pi_\infty|\bigr)+Kj^{-3/2},$$
  由 (E$^\pi$)，$\sum j^{1/4}|b_j|<\infty$。$c_\varepsilon\beta=\Delta^{(r)}$（$c_\varepsilon\sqrt{2/\kappa}=1/\sqrt2$，§9 [S7]）。
- (K2)：$\sum j^{1/4}\|P_j\|<\infty$（第 1、2 步）。
- (K3)：$\det(\Lambda_j+U'_j+R'''_j)=\det\widehat M_j\cdot\det\mathcal K_j/\det\mathcal K_{j+1}$，$\det\widehat M_j=(1-\frac1j)^{3/2}$，$\prod_{k=j'}^{n-1}=((j'-1)/(n-1))^{3/2}\det\mathcal K_{j'}/\det\mathcal K_n$；$\beta_0=\frac34$。$S$ 不改变行列式。

**第 4 步（(i)）.** 定理 4.1(i)：$\mathfrak p_j\asymp j^{-5/8}$，$\Theta_j=4\sqrt\Delta j^{1/4}+\Theta_\infty+o(1)$。令 $\mathcal K^c_j:=(I-\mathrm{Nil}(H_j))\mathcal K_jST_j$（实，与 $z$ 无关），则 $W_j(u)=\mathcal K^c_jV_j\Phi_jy_j(u)$，$y_j\to y_\infty$ 双射。$\mathcal K_jS$ 的第一行为 $(1,0)+O(j^{-1/2})$（$T^{(1)}=I+\varepsilon Y$、$T^{(2)}=I+Z$；$S$ 的第一行为 $(1,0)$），$(I-\mathrm{Nil}(H_j))$ 不改变第一行，$T_jV_j$ 的第一行为 $(1,1)$；故 $\mathcal K^c_jV_j$ 的第一行为 $(1,1)+O(j^{-1/2})$，$u_j=\mathfrak p_j(e^{i\Theta_j}y^+_\infty+e^{-i\Theta_j}y^-_\infty)+o(\mathfrak p_j)$；第二分量：$W^{(3)}_j=SW^S_j=(W^S_{j,1},\,-\mu_\infty W^S_{j,1}+W^S_{j,2})$，$W^S_{j,2}=j^{-1/4}W^s_{j,2}=O(j^{-7/8})$；$\mathcal K_j=L_j^{-1}(I+O(j^{-1/2}))$，$L_j^{-1}=I+\mathrm{Nil}(\Pi_j)$，$H_j=O(j^{-1/2})$。所以 $W_{j,2}=y_{j-1}/s_{j-1}=(\Pi_j-\mu_\infty)u_j+W^S_{j,2}+O(j^{-1/2}|W^S_j|)=(\Pi_j-\mu_\infty)u_j+O(j^{-7/8})$。

*振幅归一与 Wronski 极限.* 逐字同 O3B 定理 C(b) 第 2–4 步与 (c)：O3B (5) $\mathfrak W_n(u,v)=s_n\det[W_{n+1}(u)|W_{n+1}(v)]$，于是
$$\mathfrak W_n(u,v)=s_n\,\mathfrak p_{n+1}^2\det(\mathcal K^c_{n+1}V_{n+1})\det[y_{n+1}(u)|y_{n+1}(v)],\qquad\det(\mathcal K^c_jV_j)=\det\mathcal K_j\cdot j^{-1/4}\det V_j,\ \ j^{1/4}\det(\mathcal K^c_jV_j)\to-2i\omega_c .$$
取 $u=P(0)$、$v=Q(0)$，$\mathfrak W_n=1$，得 $s_nn^{-1/4}\mathfrak p_{n+1}^2\to L:=(-2i\omega_c\det[y_\infty(P)|y_\infty(Q)])^{-1}$，左端为正，故 $L>0$；$s_nn^{-1/4}=2\sqrt\kappa n^{5/4}$，$\mathfrak p_{n+1}/\mathfrak p_n=|\lambda_n|\to1$，所以 $n^{5/8}\mathfrak p_n\to\mathfrak p_\infty:=(L/(2\sqrt\kappa))^{1/2}$。令 $(\mathcal A,\mathcal B):=\mathfrak p_\infty(y^+_\infty+y^-_\infty,\ i(y^+_\infty-y^-_\infty))$ 得 (5.6) 的第一式；唯一性、双射与实性同 O3B 第 4 步（$\Theta_j\to\infty$、增量趋于零；$\mathcal K^c$ 实而 $V_j$ 两列共轭）。(5.7)：$\lim\mathfrak W_n=2\sqrt\kappa\,\mathfrak p_\infty^2(-2i\omega_c)\cdot\frac{i(\mathcal A(u)\mathcal B(v)-\mathcal B(u)\mathcal A(v))}{2\mathfrak p_\infty^2}=2\sqrt\kappa\,\omega_c(\cdots)$，$2\sqrt\kappa\,\omega_c=2\sqrt\kappa\sqrt\Delta/c_\varepsilon=4\sqrt\Delta$（§9 [S8]）。$z$ 只进入 $z\mathfrak n_j$，图卡与 $z$ 无关，故 (5.7) 对不同 $z$ 处的两个解成立（O3B 注 3.3）。

*极限圆.* $|u_j|\le Kj^{-5/8}$，$\sum j^{-5/4}<\infty$，$P^{(r)}(i)\in\ell^2$，由 O3U 引理 3.1′(c)（CLASSIC-JacobiDeficiency）链 $r$ 为 $(1,1)$。

**第 5 步（(ii)）.** $e^{\rm sm}\equiv0$ 或 (R$_\Sigma$) 时第 1–3 步不变（(K3) 不需要），定理 4.1(ii) 给出 $W^S$，$|W^S_n|\ge c_1e^{c_2n^{1/4}}$；$\widehat W=\mathcal K SW^S$，$\mathcal KS$ 有界且逆有界，故 $|\widehat W_n|\ge c'e^{c_2n^{1/4}}$。其余同 O3U §6.4 (ii)：$W_j=(I-\mathrm{Nil}(H_j))\widehat W_j$ 给出 O2 (21) 在 $j\ge j_4$ 上的解，向 $j<j_4$ 唯一延拓；若 $u\in\ell^2$，则 $|\widehat W_j|\le K'j^{1/2}$，矛盾。由 O2 推论 7.1′，$\mathrm{def}(T^r)=(0,0)$。

(R$_\eta$)：把 $U$ 分为只含 $e^{\rm sm}$ 的部分 $U^{(\eta)}$ 与含 $t$ 的部分 $U^{(t)}$。O3U (26) 给出 $\|U^{(\eta)}_j\|\le(1+\tau')c_B\eta/j$；$U^{(t)}$ 的逐点界为 $K(\mathfrak e^t_j+\mathfrak e^t_{j+1})(1+\eta)/j$（$\mathfrak e^t_j:=\max_{|k-m_j|\le3}|t_k|$），由 (H4′) 满足 $\sum j^{1/4}\|U^{(t)}_j\|<\infty$，并入 $P^\ell$。$U'^{(\eta)}=L_{j+1}U^{(\eta)}L_j^{-1}$（加上 $T^{(1)},T^{(2)}$ 的 $o(1)$ 修正）满足 $\|U'^{(\eta)}_j\|\le(1+\tau)(1+\Pi^*+\tau)^2c_B\eta/j$；$S$-共轭再乘 $\|S\|\|S^{-1}\|=\phi^2$（$S=\begin{pmatrix}1&0\\\mp1&1\end{pmatrix}$ 的奇异值为 $\frac{\sqrt5\pm1}2$）。于是 (K2′) 以 $\upsilon=(1+\tau'')\phi^2(1+\Pi^*)^2c_B\eta$ 成立，$\tau''\to0$；定理 4.1(ii′) 要求 $31\varkappa_c\upsilon<2\sqrt{|\Delta|}$，即 $\eta<\eta^{(r)}_*$。

*(ii) 不需要 (E$^\pi$) 的速率.* 只设 $\hat e^\pi_m\to\hat e^\pi_\infty$ 时，第 3 步的 $b_j$ 满足 $|b_j|=o(j^{-1})$。把 $b_j\mathrm{Nil}(1)$ 从 $X_j$ 移入 $P_j$：$X_j-b_j\mathrm{Nil}(1)$ 满足 (K1)；对任意 $\upsilon'>0$，大 $j$ 后 $\|b_j\mathrm{Nil}(1)\|\le\upsilon'/j$，可并入 (K2′) 的 $P^{\rm u}$。在更大的 $j_0$ 处起算定理 4.1(ii′)，条件变为 $31\varkappa_c(\upsilon+\upsilon')<2\sqrt{|\Delta|}$；$\upsilon'$ 任意小，故上面的结论与门槛都不变。椭圆半边需要 (E$^\pi$)：$o(j^{-1})$ 的 $(2,1)$ 偏差剪切后为 $o(j^{-3/4})$，一般不可和。

**第 6 步（(iv)）.** O3U 引理 3.1′(c)：$\mathrm{def}(T_0)=\mathrm{def}(T^0)+\mathrm{def}(T^1)$，每链为 $(0,0)$ 或 $(1,1)$。$\Delta^{(r)}$ 的两种写法由 $s_rC_\pi=|C_\pi|\mu^{(r)}_\infty$ 与 $|C_\pi|/\sqrt2=\sqrt\pi\lambda$（临界）得到。$\square$

**推论 5.6（边界数据与延拓）.** 设 (K)、(R$_\Sigma$)、谱线有限。
(a) 对 $\Delta^{(r)}>0$ 的链，O3B 命题 D1、定义 5.3（把 $n^{-3/4}$ 换为 $n^{-5/8}$）与命题 D3(a)(b) 逐字成立，$w_*$ 换为 $w^c_*=4\sqrt{\Delta^{(r)}}$；$4\sqrt{\Delta^{(r)}}\,n^{1/4}$ 是渐近相位。
(b) 若 $\Delta^{(0)}\Delta^{(1)}<0$，记 $r_c$ 为极限圆的链、$r_p$ 为另一条。则 $T_0$ 的自伴延拓恰为 $T^{(r_p)}\oplus T^{(r_c)}_\theta$（经 $U_{r_p}\oplus U_{r_c}$），$\theta\in\mathbb R/\pi\mathbb Z$，$\mathrm{Dom}(T^{(r_c)}_\theta)=\{u:\mathcal A(u)\sin\theta-\mathcal B(u)\cos\theta=0\}$，其中 $T^{(r_p)}$ 为链 $r_p$ 的闭包（自伴）；它们都与 $\Gamma$ 交换。
(c) 若两链都 $\Delta^{(r)}>0$，O3B 定理 D2 成立，只是两链的 $w^{c,(r)}_*=4\sqrt{\Delta^{(r)}}$ 可以不同：边界型按链分别带各自的 $w^{c,(r)}_*$，$U(2)$ 参数化相应改为 $\mathrm{Dom}(T_{\mathsf U})=\{u:\mathfrak w^{1/2}(\mathbf b-i\mathbf a)(u)=\mathsf U\,\mathfrak w^{1/2}(\mathbf b+i\mathbf a)(u)\}$，$\mathfrak w:=\mathrm{diag}(w^{c,(0)}_*,w^{c,(1)}_*)$；与 $\Gamma$ 交换者（对角 $\mathsf U$，权因子相消）仍为 $T^{(0)}_{\theta_0}\oplus T^{(1)}_{\theta_1}$，$(\theta_0,\theta_1)\in(\mathbb R/\pi\mathbb Z)^2$，预解与谱的陈述逐字不变。

*证明.* (a) O3B 命题 D1、D3 的证明只用渐近式 (3)、(4) 与系数映射的双射性（O3B 注 5.2 与 §1.2 的说明），由定理 5.5(i) 提供。(b) 设 $T$ 自伴且 $T_0\subset T$。$T\subset T_0^*=T^{(r_p)*}\oplus T^{(r_c)*}_0=T^{(r_p)}\oplus\mathfrak J^{(r_c)}_{\max}$（$T^{(r_p)}$ 自伴，$\mathrm{def}=(0,0)$）。边界型 $\langle T_{\max}u,v\rangle-\langle u,T_{\max}v\rangle$ 在 $r_p$ 分量上为零，在 $r_c$ 分量上为 O3B (9)（$w_*\to w^c_*$），其边界空间为 $\mathbb C^2$，Lagrange 子空间是一维的 $\mathbb C(\cos\theta,\sin\theta)$（同 O3B 定理 D2(ii) 第 1、2 步，维数减半）。于是 $T=T^{(r_p)}\oplus T^{(r_c)}_\theta$。与 $\Gamma$ 交换因为是链的直和。$r_c$ 分量 $T^{(r_c)}_\theta$ 的预解是 Hilbert–Schmidt 算子（O3B 定理 D2(iv) 的构造只用 $r_c$ 链上的数据）；$T^{(r_p)}$ 的谱本推论不讨论。(c) 同 (a)；权：令 $\mathbf p:=\mathfrak w^{1/2}(\mathbf b+i\mathbf a)$、$\mathbf q:=\mathfrak w^{1/2}(\mathbf b-i\mathbf a)$，则 $\langle\mathbf p,\mathbf p'\rangle-\langle\mathbf q,\mathbf q'\rangle=-2i\sum_rw^{c,(r)}_*\bigl(\mathcal B^{(r)}\overline{\mathcal A'^{(r)}}-\mathcal A^{(r)}\overline{\mathcal B'^{(r)}}\bigr)$，右端是带权的边界型，这就是 O3B 定理 D2(ii) 证明第 2 步所用的恒等式，其余逐字。$\square$

**推论 5.7（光滑链）.** 设 (K)，且没有振荡谱线、$F_e\subset\{0,\pi\}$（谱线只有 $\pi$ 线与可能的 $\Omega=0$ 线），并且大 $m$ 时 $e^{\rm sm}_m=t_m=0$。则 $Q_j=4\Delta^{(r)}\sqrt j+o(\sqrt j)$，$\Delta^{(r)}=-\frac{C_\pi}{\sqrt2}(s_r+4\hat e^\pi_\infty)$。若 $\Delta^{(r)}<0$，则 $z=0$ 时以 $u_{j_1-1}=u_{j_1}=1$ 为初值的解单调不减，链 $r$ 极限点（不需要平均、剪切与 (E$^\pi$) 的速率）。

*证明.* 没有振荡谱线时 $\Pi$ 无振荡部分，$\pi_j=O(j^{-3/2})$，$s_j\pi_j=O(1)$；由 O3U (21)，$Q^{\rm str}_j=s_j\pi_j+\kappa j(1+\varrho_j)$，$\kappa j\varrho_j=\frac\kappa2r+c+\Phi(\alpha,\alpha)+\Phi(d,\alpha)+\mathfrak b-g_j^2+h_j-h_{j-1}$。由命题 5.3(b) 的证明，$\Phi(d,\alpha)+\mathfrak b=-2\sqrt2s_rC_\pi\sqrt j+O(1)$；$g_j=-s_r(c^\pi_{m-1}+c^\pi_{m-2})+O(j^{-1/2})$，$g_j^2=8C_\pi^2j+8\sqrt2C_\pi\hat e^\pi_{m_j}\sqrt j+o(\sqrt j)$（$c^\pi=C_\pi\sqrt m+\hat e^\pi_m$，$\hat e^\pi_{m-1}+\hat e^\pi_{m-2}=2\hat e^\pi_{m_j}+o(1)$）；$h_j-h_{j-1}=O(1)+o(\sqrt j)$；$\Phi(\alpha,\hat e^0)=O(m^{-1})$、$\Phi(\alpha,\hat e^\pi(-1)^\cdot)=O(1)$（$\hat e^\nu\in\mathcal S^0_3$ 的差分为 $O(m^{-1})$）；大 $m$ 时没有 $e^{\rm sm}$、$t$ 项。合计 $Q_j=(\kappa-8C_\pi^2)j-2\sqrt2C_\pi(s_r+4\hat e^\pi_\infty)\sqrt j+o(\sqrt j)$；临界时 $\kappa=8C_\pi^2$。若 $\Delta^{(r)}<0$，存在 $j_1$ 使 $j\ge j_1$ 时 $Q_j<0$；O2 命题 7.2(c) 的论证（$y_{j_1-1}=0$，$y_j=y_{j-1}-Q_ju_j>y_{j-1}\ge0$，$u_{j+1}=u_j+y_j/A_j\ge u_j\ge1$）给出不在 $\ell^2$ 的解，由 O2 推论 7.1′ 极限点。$\square$

推论 5.7 要求尾部没有无结构余项：$\Phi(\alpha,e^{\rm sm}+t)$ 的量级可达 $m|e^{\rm sm}_m+t_m|$，即使 $e^{\rm sm}_m\to0$ 也可能压过 $4\Delta\sqrt j$，单调论证不适用（这时用定理 5.5(ii)，它经预剪切处理这些项）。

**注 5.8（$\Delta=0$；启发式，不承重）.** 若 $\Delta^{(r)}=0$，$(2,1)$ 元的主项消失。若其下一阶为 $-\beta'j^{-3/2}$（例如谱线有限、$e^{\rm str}$ 为常系数三角多项式、$\hat e^\pi$ 恒为常数时，$x^{21}$ 的余项为 $j^{-3/2}$ 的常系数项加更高阶），剪切 $\mathrm{diag}(1,j^{-1/2})$ 把系统化为 Euler 型 $I+j^{-1}M+o(j^{-1})$，$M=\begin{pmatrix}a&c_\varepsilon\\-\beta'&d+\frac12\end{pmatrix}$，$\mathrm{tr}\,M=-\frac32+\frac12=-1$（行列式 $(1-\frac1j)^{3/2}$ 与剪切因子 $(1+\frac1j)^{1/2}$）。两个指数 $\rho_{1,2}$ 之和为 $-1$，第一分量（$c_\varepsilon\ne0$，特征向量第一分量非零）至少有一个按 $j^{\mathrm{Re}\rho}$、$\mathrm{Re}\rho\ge-\frac12$ 变化，不在 $\ell^2$：预言极限点。若下一阶为 $j^{-1-s}$（$0<s<\frac12$，例如 $\hat e^\pi_m-\hat e^\pi_\infty\asymp m^{-s}$ 的有符号余项），剪切 $\mathrm{diag}(1,j^{-(1+2s)/4})$ 后与定理 4.1 同构，振幅 $j^{-(5-2s)/8}$，仍由符号决定类型。连续类比是 Euler 方程 $(4x^2y')'+qy=0$，$4\rho(\rho+1)+q=0$。把 Euler 型的离散 Levinson 定理与下一阶系数的计算写成证明，本文件不做。§9 [Z] 的数值与「极限点」的预言相符。

**注 5.9（无结构余项在椭圆半边；启发式与 `NUM`，不承重）.** 剪切后，$O(\eta/j)$ 的无结构 $(2,1)$ 元变为 $O(\eta j^{-3/4})$，与主项 $\beta j^{-3/4}$ 同阶。双曲侧由引理 3.1(a) 吸收（定理 5.5(ii)）。椭圆侧，一个与旋转相位共振的扰动可以通过参数共振改变振幅：取 $e^{\rm sm}_m=A(-1)^mm^{-1/4}\cos(2\Theta_{m/2}+\phi)$，它等于 $\hat e^\pi$ 的缓变扰动 $\delta\hat e_m=Am^{-1/4}\cos(\cdots)$。由命题 5.3(a)(b)，$x^{21}$ 多出 $2\,\mathrm{sgn}(C_\pi)\delta\hat e_{m_j}/j$；剪切并转到特征标架后，共振部分给出 $w'\approx(a/j)\bar w$，$|a|=A/(2^{5/4}\omega_c)$，于是包络按 $j^{|a|}$ 增长。这一余项满足 O3LB 的 (H3⁺)（$\sum m^{-1}|e^{\rm sm}_m|<\infty$）且 $e^{\rm sm}\to0$，但 $\sum m^{-3/4}|e^{\rm sm}_m|=\infty$，不满足 (R$_\Sigma$)。§9 [theorem_two] 的数值：$A=0.2$ 时包络漂移指数 $0.224$ 与预言相符；按此指数 $|u_j|^2\asymp j^{-0.80}$，$\sum|u|^2$ 发散（由所测指数推出）。所以在临界椭圆情形，(H3⁺) 不能代替 (R$_\Sigma$)，O3U／O3CL 中只造成 $\tau$ 损失的无结构余项在这里一般是致命的；这只是启发式与数值，不是证明。

## 6. 可数谱线

记 O3CL 定理 A‴ 第 3 步之前的序列 $E''$（(D3⁺)，元素属于 $\mathcal A^{-1}_1$）。

**(C$_2$)** $E''$ 的表示满足 $\|E''_{ab}\|^\flat_{-1,1}=\sum_{\nu\ne0}\|e^\nu_{ab}\|_{-1,1}/|e^{i\nu}-1|<\infty$（$a,b\in\{1,2\}$）。

谱线有限时 (C$_2$) 自动成立。一般情形，由 O3LB 引理 7.2（其证明只用 O3CL §5.5 的构造，不用 $C_\pi^2<2\pi\lambda^2$），$E''_{ab}\preccurlyeq_{-1,1}K\mathfrak M^{*4}$，所以
$$\sum_{\omega\ne0}\mathfrak M^{*4}(\{\omega\})/|e^{i\omega}-1|<\infty\tag{6.1}$$
是 (C$_2$) 的一个由线表直接检验的充分条件（O3LB 推论 7.3 的对数权换成倒数权；这正是 O3CL audit_two 行的「全频率二阶平均」条件）。

**推论 6.1.** 设 (K)，谱线可数，满足 (C)。
(a) 若 $\Delta^{(r)}<0$ 且 (R$_\eta$)（$\eta<\eta^{(r)}_*$，(5.8)），则链 $r$ 极限点。不需要 (C$_2$)。
(b) 若 $\Delta^{(r)}>0$、(R$_\Sigma$) 与 (C$_2$)，则定理 5.5(i) 与推论 5.6(a) 的结论成立。

*证明.* (a) O3CL 定理 A‴ 第 1–3 步，第 3 步截断（给定 $\delta>0$）：$W^{(3)}_{j+1}=(\Lambda_j+U''_j+R'''_j)W^{(3)}_j$，$U''_j=U'_j+E''_{{\rm t},j}$，$\|E''_{{\rm t},j}\|\le\delta/j$，$\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$（完整均值）。命题 5.3 对可数谱线成立（其末段），故第 3 步的验证逐字成立，只是 (K2′) 的 $\upsilon$ 换为 $\phi^2((1+\tau)(1+\Pi^*+\tau)^2c_B\eta+\delta)$；$\delta$ 任意小，条件仍为 $\eta<\eta^{(r)}_*$。O3CL 第 2、3 步的余项同定理 5.5 第 2 步，满足 $j^{1/4}$ 加权可和（$\mathfrak r$、$\mathfrak s$ 的界由 O3CL 引理 3.3 与 O3CL (4)）。其余同定理 5.5 第 5 步。
(b) 在 (C$_2$) 下第 3 步取 $Z:=\int(E''-\langle E''\rangle)$（O3CL 引理 3.3，$\mu=-1$），$\Delta Z=E''^{\rm osc}+\mathfrak s$，$\|\mathfrak s_j\|\le Kj^{-2}$；交叉项同 O2 定理 A 证明第 3 步，余项 $O(j^{-3/2})$ 加 $O(\|R''_j\|)$。于是没有尾部，定理 5.5 第 1–4 步逐字成立。$\square$

**注 6.2（没有 (C$_2$) 时的断点）.** 截断尾部 $E''_{\rm t}$ 是 $O(\delta/j)$ 的结构化振荡项，在 O3CL 中作为无结构项吸收，只造成 $\tau$ 损失。剪切后它变为 $O(\delta j^{-3/4})$：双曲侧由锥吸收（(a)）；椭圆侧，若把它当作无结构项，参数共振的最坏估计给出 $e^{C\delta n^{1/4}}$ 型增长，任何 $\delta>0$ 都破坏 $\ell^2$。真实的尾部是结构化的：一条频率 $\nu$ 的项在 $j\approx(2\sqrt\Delta/|\nu|)^{4/3}$ 处与 $j^{1/4}$ 旋转共振（慢谱线穿越；非对角耦合的驻相条件为 $|\nu|\equiv2\omega_j$）。启发式的驻相估计给出每次穿越的振幅变化约为（系数）$\times|\nu|^{-1/6}$；线性项的系数带因子 $|e^{i\Omega}-1|$，在 $\Omega\to0$ 处被压低。所以 (C$_2$) 的倒数权很可能远非必要，但把它换成 $|\nu|^{-1/6}$ 型权需要 O3LB 引理 3.2 型啁啾尾和在 $j^{1/4}$ 旋转下的版本与相应的 Harris–Lutz 乘积估计；本文件不做。

## 7. $k_\infty>0$：平均相位的对数项

**定理 7.1.** 设 O3LB 的 (L∞)（O3B 的 (L) 是其特例），$r\in\{0,1\}$，并设 $\hat e^\pi_m\to\hat e^\pi_\infty$、$\sum_mm^{-1}|\hat e^\pi_m-\hat e^\pi_\infty|<\infty$。令 $\Theta_n$ 为 O3LB 定理 7.1 的平均相位（$\Theta_n=\sum_{k<n}\arg\lambda^+_k$，$\lambda^\pm$ 为 $\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$ 的特征值，O3LB 引理 5.1(c)）。则
$$\Theta_n=\sqrt{\kappa k_\infty}\,\sqrt n+L^{(r)}\log n+\Theta_\infty+o(1),\qquad L^{(r)}=\frac{\Delta^{(r)}_1}{\sqrt{\kappa k_\infty}},\tag{7.1}$$
$$\Delta^{(r)}_1:=c_\varepsilon^2k_1-c_\varepsilon\mathsf D_{21}+c_\varepsilon k_\infty\mathsf D_{12}=-\frac{C_\pi}{\sqrt2}\bigl(s_r+4\hat e^\pi_\infty-\mathfrak P\bigr)-\frac{\sqrt2\,\kappa}4\,k_\infty c_0 .\tag{7.2}$$
若谱线有限且 $e^{\rm sm}\equiv0$（O3B 的 (L)），则 $\Theta^{\rm nf}_n:=\sqrt{\kappa k_\infty n}+L^{(r)}\log n$ 是渐近相位（O3B 定义 5.3）：每个解满足 $u_n=n^{-3/4}(\mathcal A'\cos\Theta^{\rm nf}_n+\mathcal B'\sin\Theta^{\rm nf}_n)+o(n^{-3/4})$，系数与 O3B 定理 C 的系数相差一个旋转。可数谱线时，同一结论在 O3LB 定理 7.1(c) 的条件（漂移收敛，例如 (C$_{\log}$)）下成立。

*证明.* 由命题 5.3（$k_\infty>0$；可数时用其末段），$S$-标架中 $X:=S^{-1}\Lambda_jS-I$ 满足 $x^{12}=\varepsilon_j+\mathsf D_{12}/j+O(j^{-3/2})$，$x^{21}=-\varepsilon_j(k_\infty+k_1j^{-1/2})+\mathsf D_{21}/j+O(j^{-1}|\hat e-\hat e_\infty|)+O(j^{-3/2})$（$|\hat e-\hat e_\infty|$ 记 $|\hat e^\pi_{m_j+1}-\hat e^\pi_\infty|+|\hat e^\pi_{m_j}-\hat e^\pi_\infty|$），$x^{11},x^{22}=O(j^{-1})$。特征值 $1+\frac12\mathrm{tr}X\pm i\omega_j$，$\omega_j^2=-x^{12}x^{21}-\frac14(x^{11}-x^{22})^2$，故
$$\omega_j^2=\varepsilon_j^2k_\infty+j^{-3/2}\bigl(c_\varepsilon^2k_1+c_\varepsilon k_\infty\mathsf D_{12}-c_\varepsilon\mathsf D_{21}\bigr)+O(j^{-3/2}|\hat e-\hat e_\infty|)+O(j^{-2}),$$
$\omega_j=c_\varepsilon\sqrt{k_\infty}\,j^{-1/2}+\frac{\Delta_1}{2c_\varepsilon\sqrt{k_\infty}}j^{-1}+O(j^{-1}|\hat e-\hat e_\infty|)+O(j^{-3/2})$（§9 [S7]）。$\arg\lambda^+_j=\omega_j+O(j^{-3/2})$（O3LB 引理 5.1(c) 的证明）。求和：$\sum_{k<n}k^{-1/2}=2\sqrt n+\zeta(\frac12)+O(n^{-1/2})$，$\sum_{k<n}k^{-1}=\log n+\gamma+O(n^{-1})$，$\sum_kk^{-1}|\hat e-\hat e_\infty|<\infty$。$2c_\varepsilon\sqrt{k_\infty}=\sqrt{\kappa k_\infty}$，$2c_\varepsilon\sqrt{k_\infty}\cdot$ 分母即 (7.1)。代入命题 5.3：$c_\varepsilon^2k_1=-\frac{C_\pi}{\sqrt2}(s_r+4\hat e^\pi_\infty)$，$-c_\varepsilon\mathsf D_{21}=\frac{C_\pi}{\sqrt2}\mathfrak P$，$c_\varepsilon\mathsf D_{12}=-\frac{\sqrt2\kappa}4c_0$，得 (7.2)。渐近相位：谱线有限、$e^{\rm sm}\equiv0$ 时，O3B 定理 C 的图卡相位 $\Theta'_n$ 是 O3U 规范下平均矩阵的 $\sum_{k<n}\arg\lambda^+_k$。由注 5.4，两种规范的平均矩阵只差无迹对角部分的 $O(j^{-1})$ 项与 $O(j^{-3/2})$ 项；$x^{11}-x^{22}=O(j^{-1})$，故 $\omega_j^2$ 只差 $O(j^{-2})$，$\omega_j$ 与 $\arg\lambda^+_j$ 只差 $O(j^{-3/2})$，$\Theta'_n-\Theta_n$ 收敛。于是 $\Theta^{\rm nf}_n-\Theta'_n$ 收敛到常数，由 O3B 命题 D3(a)，$\Theta^{\rm nf}$ 是渐近相位，系数相差一个旋转。可数时图卡相位为 $\Theta+\vartheta+\mathrm{const}$（O3LB 定理 7.1(a)），漂移 $\vartheta$ 收敛时同理（O3LB 定理 7.1(c)）。$\square$

**注 7.2（与 $\Delta$、(M3) 与 O3LB 注 7.6 的关系）.**
- $\Delta_1$ 是 $\det X-\frac14(\mathrm{tr}X)^2-\varepsilon_j^2k_\infty$ 的 $j^{-3/2}$ 系数，在常数共轭下不变，在注 5.4 的规范变化下也不变（$k_\infty\mathsf D_{12}-\mathsf D_{21}$ 的变化为 $k_\infty(y_{22}-y_{11})-k_\infty(y_{22}-y_{11})=0$）。在 $k_\infty=0$ 处 $\Delta_1=c_\varepsilon(c_\varepsilon k_1-\mathsf D_{21})=\Delta$。所以 $L$ 与 $\Delta$ 是同一个量在两侧的读法：$2c_\varepsilon\sqrt{k_\infty}\,L=\Delta_1$；从椭圆侧逼近临界点时，$\sqrt{\kappa k_\infty}\sqrt n$ 项消失，$\Delta_1$ 变成决定类型的主项。
- O3B §8.2 (M3) 只指出 $k_1\ne0$ 时 $\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散，没有写系数；$k_1$ 单独给出的系数是 $\frac{c_\varepsilon k_1}{2\sqrt{k_\infty}}$。准确的系数还有 $-\frac{\mathsf D_{21}}{2\sqrt{k_\infty}}=\frac{\sqrt{2/\kappa}\,C_\pi\mathfrak P}{2\sqrt{k_\infty}}$（共振对）与 $\frac{\sqrt{k_\infty}}2\mathsf D_{12}=-\frac{\sqrt{2\kappa k_\infty}}4c_0$（$\Omega=0$ 的线）。$\Omega=0$ 的线 $k_1=0$，只经 $\langle E''\rangle_{12}$ 进入；由 (7.2)，$c_\varepsilon k_1=\mathsf D_{21}-k_\infty\mathsf D_{12}$ 时 $L=0$，而只有 $\Omega=0$ 线时 $k_1=0$、$L\ne0$，所以 (M3) 的例子（以 $k_1\ne0$ 说明对数漂移）不是完整机制；没有 $\pi$ 线时 $k_\infty=1$，$L=-\frac{\sqrt{2\kappa}}4c_0$，与 O3LB 注 7.6 中复核人的数值（四组参数四至五位一致）一致，§9 [L] 独立复现。没有 $\pi$ 线时共振对的贡献也为零（它正比于 $C_\pi$）：A 路线型线表（$\Omega_2+\Omega_3=\pi$ 等共振对，没有 $\pi$ 线）的平均相位只有 $\Omega=0$ 线的 $\log n$ 项。
- (M3) 的「规范正规形相位」：在 O3B 的 (L) 下加上 $\hat e^\pi$ 的收敛速率，它存在且为 $\sqrt{\kappa k_\infty n}+L\log n$；常数 $\Theta_\infty$ 不规范（O3B 命题 D3(c)），(M3) 所问的「阿基米德参数值能否延续」不因此结清。

## 8. 实际 $(\mathcal P,\sigma)$ 的读法

**推论 8.1（`THM-COND`）.** 设 $\mathcal P$ 有限、$\sigma>0$。若实际 $a_m(\mathcal P,\sigma)$ 满足 (K) 的数列条件（一个满足 (C) 的谱线分解，含一条 $\pi$ 线 $C_\pi\ne0$，$e^{\rm str}$ 的 $\pi$ 系数满足 (E$^\pi$)），并且对 $\Delta^{(r)}>0$ 的链，$e^{\rm sm}$ 满足 (R$_\Sigma$) 且谱线有限或满足 (C$_2$)，对 $\Delta^{(r)}<0$ 的链，$e^{\rm sm}$ 满足 (R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$（本地命名 $(\mathrm S^{\rm crit}_{\mathcal P,\sigma})$，未证），则在 $\lambda=\lambda_c:=|C_\pi|/\sqrt{2\pi}$ 处，实际 $T_0$ 的亏指数由定理 5.5(iv) 的表给出（$\Delta^{(r)}\ne0$ 时）；其余 $\lambda$ 由 O3U 推论 8.1、O3CL 推论 7.1 给出。

*证明.* 所列条件即定理 5.5(i)(ii) 与推论 6.1 对各条链的假设（O3U 引理 3.1′ 保证 $a_m>0$、$b_n=0$）；由定理 5.5(i)(ii)(iv) 与推论 6.1 得证。$\square$

**$\{2,3\}$（$\sigma=\frac12$）的读法.** A 路线读法下（A-JACOBI-RESONANCE，`CONJ`；A-CLOSURE-DEFECT，`NUM`），谱线频率为 $\Omega_\gamma=4\arctan\gamma-\pi$（$\gamma>0$），$\gamma>1$ 时 $\Omega_\gamma\in(0,\pi)$；对一切 $\gamma>0$，$\cos\frac{|\Omega_\gamma|}2=\frac{2\gamma}{1+\gamma^2}>0$（O3CL §0 第 5 条），故 $|\Omega_\gamma|<\pi$，没有 $\pi$ 线：$C_\pi=0$，$k_\infty=1$，临界情形不出现，$(\mathrm S^{\rm crit})$ 不成立。所以本候选对 $\{2,3\}$ 的实际链没有直接意义；它的作用是：
- 类定理的完整性：O3U、O3CL 的二择一在全部参数上判定（$\Delta^{(r)}=0$ 除外）；
- 定理 7.1 对 (M3) 的输入：A 路线型线表含精确共振对（$\Omega_2+\Omega_3=\pi$，A-RESONANCE-FREQ-ARITH），但 $C_\pi=0$ 时共振对与 $\hat e^\pi$ 都不进入 $\log n$ 系数（二者都带因子 $C_\pi$）；A 路线读法中也没有 $\Omega=0$ 的线（近 1 族的频率趋于 $0$ 但不等于 $0$），$c_0=0$。所以在定理 7.1 的条件下，A 路线型线表的平均相位没有 $\log n$ 项：$\Theta_n=\sqrt{\kappa n}+\Theta_\infty+o(1)$；近 $0$ 谱线的效应在漂移 $\vartheta$ 中（O3LB 注 7.6），不在平均相位中。这些前提（线表、振幅、余项形式）的状态均为 `CONJ`／`NUM`。

语料中没有任何记录为某个 $(\mathcal P,\sigma)$ 登记 $\pi$ 线。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o3-crit-check.py`，输出 `route-c/evidence/route-c-o3-crit-check.out.txt`。链方程用三项递推 O2 (5) 在双精度下推进（$B_j\approx-8j^2$ 与 $A_j+A_{j-1}$ 的相消使 Wronski 量在 $j\sim10^6$ 处有 $10^{-4}$ 量级的浮点漂移，即 [W] 的 $[0.99995,1.0001]$；复核人改用 O2 (21) 的一阶形式，偏离不超过 $3\times10^{-6}$），$z=0$，$\lambda=1$、$\sigma=\frac12$（另注明者除外），初值 $u_0=1$、$u_1=-B_0/A_0$（$P(0)$），溢出时整体重标。$m<m_0$ 处取 $a_m=\alpha_m$ 以保正性。

| 组 | 对象 | 预言 | 实测 | 判读 |
|---|---|---|---|---|
| [S] | §3–§5 所用的代数恒等式：$S^{-1}\widehat N(\mu,k)S=\widehat N(\mu-\mu_\infty,k)$；剪切后矩阵与判别式首项 $-4c\beta j^{-3/2}$；引理 5.2(b)(c)；引理 5.1(b) 的展开；$(\bar w-1)/(\bar w+1)=-i\tan\frac\Omega2$；共振对系数 $4$、自配对系数 $2$；$\Delta=c_\varepsilon^2k_1-c_\varepsilon\mathsf D_{21}$；$\omega_j$ 的 $1/j$ 系数即定理 7.1 的 $L$；$w^c_*=4\sqrt\Delta$ | — | sympy 全部为真 | 符号核对 |
| [E] 引擎 | 按命题 5.3 证明中的 $T_1$–$T_4$ 逐项计算（O3U 规范，注 5.4），11 种线表 × $s_r=\pm1$ × $c_0\in\{0,0.7\}$ × 临界与非临界 $\pi$ 线，共 88 例：一般位置、随机三线、共振对、$\Omega=\frac\pi2$、$\Omega=\frac\pi3,\frac{2\pi}3$、$\Omega_2=2\Omega_1$、$\Omega_3=\Omega_1+\Omega_2$、$\Omega_1+\Omega_2+\Omega_3=\pi$、$\{2,3\}$ 型（$\Omega_2+\Omega_3=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$）、两对加 $\frac\pi2$ 线加一般线 | $\mathsf D_{21}=-\sqrt{2/\kappa}C_\pi\mathfrak P$，$\mathsf D_{12}=-\frac{\sqrt{2\kappa}}2c_0$，迹 $-\frac32-\frac\kappa4(1-\mu_\infty^2)$，$\langle\varrho^{(0)}+p^2\rangle=-\mu_\infty^2$ | 最大偏差 $2.7\times10^{-15}$；单项 $T_1$–$T_4$ 各自非零（例如随机三线 $T_2=-1.396$、$T_4=+1.134$），只有和满足公式 | 命题 5.3(c)–(e) 的独立数值核对；抵消不是逐项平凡的 |
| [Q] 光滑链 | 只有 $\pi$ 线（加 $\hat e^\pi$、$c_0$），$(\lambda,\sigma)\in\{(1,\frac12),(1,2),(1,0.3),(0.5,\frac12),(2,1)\}$，两种 $\mathrm{sgn}\,C_\pi$ | $\lim Q_j/\sqrt j=4\Delta^{(r)}=-2\sqrt2C_\pi(s_r+4\hat e^\pi)$，与 $\sigma$、$c_0$ 无关 | 12 例全部六位以上一致（例如 $-7.089815$／$-7.089815$；$\sigma=0.3$、$\hat e^\pi=0.3$：$-15.597594$／$-15.597594$；$c_0=0.7$ 不改变 $q$） | 推论 5.7 的 $Q_j$ 展开；$\sigma$、$\Omega=0$ 线在这一阶不出现 |
| [K] 临界链 | $\lambda=1$，$C_\pi=\sqrt{2\pi}$，两链 $r=0,1$，$j\le10^6$；12 种配置 | 椭圆（$\Delta>0$）：$u$ 的变号数 $\approx4\sqrt\Delta(j_2^{1/4}-j_1^{1/4})/\pi$，$\lvert u_j\rvert j^{5/8}$ 的窗口极大值为常数；双曲（$\Delta<0$）：$\frac{d\log\lvert u\rvert}{d j^{1/4}}\to4\sqrt{\lvert\Delta\rvert}$ | 只有 $\pi$ 线：$r=0$ 增长率 $5.3158$（预言 $5.3253$），$r=1$ 变号 $36$（$36.7$），包络 $153.5/153.6/153.7$（三个窗口）；加 $c_0=0.7$、一般线、两条一般线、$\Omega=\frac\pi3$：$\Delta$ 不变（增长率 $5.303$–$5.314$，变号 $36$–$37$）；共振对 $\mathfrak P=0.5$：$3.7438$（$3.7656$）与变号 $45$（$44.9$）；$\mathfrak P=1.5$：两链椭圆，变号 $26$（$25.9$）、$58$（$58.0$）；$\mathfrak P=-1.5$：两链双曲，$8.4032$（$8.4201$）、$3.7274$（$3.7656$）；$\Omega=\frac\pi2$、$\mathfrak P=0.81$：$2.2871$（$2.3213$）与变号 $49$（$49.3$）；$\hat e^\pi=\pm0.5$：两链同为双曲（$9.2186$／$9.2238$，$5.3163$／$5.3253$）或同为椭圆（变号 $36$、$63$，预言 $36.7$、$63.5$）；一般线加 $\hat e^\pi=0.3$：$7.8900$（$7.8988$）、$2.3520$（$2.3816$）；椭圆链的 $\sum_{j<10^5}u_j^2$ 与 $\sum_{j<10^6}u_j^2$ 只差 $2\%$–$7\%$ | 定理 5.5(i)(ii)(iv)：$\mathrm{def}(T_0)$ 实现 $(1,1)$、$(2,2)$、$(0,0)$ 三种；增长率的残差随 $\lvert\Delta\rvert$ 减小而增大，与 $O(j^{-1/4})$ 级修正相容；$\lvert\Delta\rvert$ 小时渐近区约从 $j\gg(q_0/4\Delta)^2$ 开始（$q_0$ 为 $(2,1)$ 元下一阶的常数，光滑链即 $Q_j=4\Delta\sqrt j+q_0+\cdots$ 的常数项），复核人在 $\Delta=\pm0.04$ 的长链上看到局部 $\Delta$ 按约 $10j^{-1/2}$ 收敛 |
| [W] | 两条椭圆链，$j\le4\times10^6$；$u=P(0)$，$v=Q(0)$ 减去其在窗口内对 $u$ 的投影（Wronski 量不变） | $\mathfrak W_n$ 为常数 $1$；$w^c_*=\lvert\mathfrak W\rvert/\sqrt{\max\cdot\min}$（$\max,\min$ 为 $j^{5/4}(u^2+v^2)$ 在 $[10^6,4\times10^6]$ 上的极值）$=4\sqrt\Delta$ | $\mathfrak W_n\in[0.99995,1.0001]$；$w^c_*=5.3250$（$4\sqrt\Delta=5.3253$），$3.7730$（$3.7656$） | (5.7) 与振幅 $j^{-5/8}$ |
| [audit_three] | 光滑双曲链 $r=0$ | $Q_j$ 终于为负，单调解 | $Q_j\ge0$ 的最后一个 $j$ 为 $10$；$Q_{10^6}/10^3=-7.070$；以 $u_{j_1-1}=u_{j_1}=1$ 出发的解在 $[j_1,10^6]$ 上单调不减 | 推论 5.7 的初等论证 |
| [L] $k_\infty>0$ | $u$ 的零点 $n_k$ 满足 $\Theta(n_k)=k\pi+\theta_0$；在 $[2\times10^4,10^6]$ 上拟合 $\Theta(n)=\sqrt{\kappa k_\infty n}+L\log n+\theta_0+d/\sqrt n$；6 种配置 × 两链 | (7.1)(7.2) | 12 例全部五位一致：只有 $\Omega=0$ 线（$c_0=0.5$）$-1.25330$／$-1.25331$（即 O3LB 注 7.6 的 $-\frac{\sqrt{2\kappa}}4c_0$）；$\pi$ 线 $1.5$ 加 $\hat e^\pi=0.2$、$c_0=0.3$：$-0.93858$／$-0.93859$、$-0.56513$／$-0.56514$；加共振对 $\mathfrak P=0.5$：$-0.09336$／$-0.09336$、$+0.28009$／$+0.28009$；加一般线：$\mp0.18672$／$\mp0.18673$（一般线无贡献）；只有共振对、无 $\pi$ 线：$\approx0$（$10^{-5}$）；$\lambda=0.8$、$C_\pi=-1.2$、共振对、$\hat e^\pi=-0.1$、$c_0=0.2$：$-0.29847$、$-0.67192$（预言相同） | 定理 7.1；$\Delta_1$ 的三部分（$k_1$、共振对、$\Omega=0$ 线）各自得到检验 |
| [C] 可数（截断） | 30 条线（$C_k\propto k^{-2}$、随机频率，含一个精确共振对），临界 $\pi$ 线 | $r=0$：$\Delta=-1.5276$，增长率 $4.9438$ | $4.9264$；$r=1$（$\Delta=2.0173$，椭圆）：变号 $39$（$39.1$），$\sum u^2$ 收敛迹象 | 30 线截断是有限谱线链，(C$_2$) 自动成立：本组检验多谱线下的判别量公式与双曲增长率（定理 5.5(ii)），椭圆一半同样在定理 5.5(i) 之内；有限截断的数值不能说明 (C$_2$) 对可数谱线是否必要（输出中的标签沿用复核前的判读） |
| [theorem_one] | 双曲链 $r=0$ 加独立同分布均匀噪声 $e^{\rm sm}$，$\eta=0.05$、$0.3$ | 定理 5.5(ii) 只保证 $\eta<\eta^{(0)}_*$（此例 $\eta^{(0)}_*\approx3.9\times10^{-4}$，常数未优化） | 增长率 $5.3161$、$5.3129$（无噪声 $5.3158$） | 对独立噪声的稳健性远超所证门槛（`NUM`）；交错余项下门槛与 $\lvert\Delta\rvert$ 同阶、不可去掉（定理 5.5(ii) 末） |
| [theorem_two] | 椭圆链 $r=1$ 加交错共振余项 $e^{\rm sm}_m=A(-1)^mm^{-1/4}\cos(2\Theta_{m/2}+0.3)$，$\Theta_j=4\sqrt\Delta j^{1/4}$ | 注 5.9：包络 $\propto j^{\gamma}$，$\gamma=A/(2^{5/4}\omega_c)$ | $A=0.05$：$\gamma=0.058$（预言 $0.056$）；$A=0.2$：$\gamma=0.224$（预言 $0.224$）$>\frac18$，故 $\lvert u\rvert^2\asymp j^{-0.80}$ 不可和 | (H3⁺) 不能代替 (R$_\Sigma$)（启发式与 `NUM`） |
| [Z] $\Delta=0$ | $\hat e^\pi=-\frac14$ 使 $\Delta^{(0)}=0$ | 注 5.8：Euler 型，$Q_j\to q_0$，$\rho=-\frac12\pm\frac i2\sqrt{q_0-1}$，$\lvert u\rvert^2\asymp j^{-1}$ | 拟合 $Q_j=0.00000\sqrt j+19.3495$；$(u^2+v^2)j$ 在三个十进区间的极大值 $3.856/3.846/3.845\times10^5$（常数）；$\sum u^2$ 每十进区间 $5.0/3.8/4.5\times10^5$（对数发散）；$[10^3,10^6]$ 上变号 $5$（预言 $\frac{\sqrt{q_0-1}}{2\pi}\ln10^3=4.71$）；$r=1$：$\Delta^{(1)}=3.545$，变号 $52$（$51.8$） | 与「极限点」的启发式预言相符（`NUM`，不承重） |

读法：[E] 与 [Q] 是命题 5.3 与推论 5.7 中显式系数的直接核对；[K][W][L] 检验定理 5.5、7.1 的结论（不是证明的一部分）；[theorem_two][Z] 是越界对照，只支持注 5.8、5.9 的启发式。

## 10. 障碍记录（替代路线库 §8 模板）

- **原目标及精确量词.** 一般有限 $\mathcal P$、$\sigma>0$、给定 $\lambda>0$：$T_0$ 沿两条 Fourier 子扇区链的亏指数（UNVER-C-PROLATE-REALIZATION 子问题 (i) 的 O3 部分）；本文件为其临界参数点的类定理。
- **断点位置与目前最强的严格结论.**
  - 无条件（类定理）：定理 4.1、命题 5.3、定理 5.5、推论 5.6、5.7、6.1(a)、定理 7.1。临界有限谱线类（及可数谱线的双曲半边；椭圆半边另需 (C$_2$)）的亏指数，在按链满足定理 5.5 的余项条件时（椭圆侧 (R$_\Sigma$)，双曲侧 (R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$），由 $\Delta^{(r)}$ 的符号决定；两链可以类型不同；临界极限圆链的振幅 $j^{-5/8}$、相位 $4\sqrt\Delta j^{1/4}$、Wronski 常数 $4\sqrt\Delta$；$k_\infty>0$ 时平均相位的 $\log n$ 系数显式。
  - 条件：推论 6.1(b)（(C$_2$)）、推论 8.1。
  - 断点：$\Delta^{(r)}=0$；可数谱线椭圆半边去掉 (C$_2$)；椭圆半边在不可和无结构余项下；实际链是否有 $\pi$ 线及 $(\mathrm S^{\rm crit})$；延拓选择 (M1)–(M4)。
- **障碍类型及证据强度.** $\Delta=0$ 只有启发式与数值（注 5.8，§9 [Z]）；无结构余项破坏椭圆半边只有启发式与数值（注 5.9，§9 [theorem_two]）；(C$_2$) 的必要性未判定（注 6.2）。
- **路线 audit_one（选择）.** 关键引理：引理 3.1、定理 4.1、引理 5.1、5.2、命题 5.3。输入：O3U／O3CL 平均步骤的输出，O3B 引理 3.2。损失：余项须 $j^{1/4}$ 加权可和。不换对象。已检验到：定理 5.5、7.1 完成。下一步：$\Delta=0$ 的下一阶（Euler 型离散 Levinson 加 $j^{-3/2}$ 系数的计算）；或可数谱线椭圆半边的啁啾穿越估计。
- **路线 audit_two（Liouville–Green）.** 与 audit_one 的机制差异：标量化。在光滑链上与 audit_one 等价；一般链所需的 $Q^{\rm eff}$ 即命题 5.3。下一步：无。
- **路线 audit_three（单调性）.** 推论 5.7：光滑链双曲半边的独立证明。下一步：无（有振荡谱线时失效）。
- **路线 audit_four（Bessel 模型）.** 只作对照。
- **路线 audit_five、audit_six（阻断）.** audit_five（不剪切、直接在 $\Lambda$ 的特征标架中作 Levinson）：$V_j$ 的条件数 $\asymp j^{1/4}$，$V_{j+1}^{-1}V_j-I$ 的量级 $j^{-1}$ 不可和。audit_six（临界链作非临界链的极限）：O3U 定理 B′ 的常数在 $\lambda_c$ 处不一致，极限过程不给出临界链本身的类型（§2）。
- **本次记录选择继续的路线与依据.** audit_one：只有它覆盖振荡谱线、共振对与可数谱线的双曲侧（§2）；audit_two、audit_three 只在光滑链上适用，audit_four 只作对照，audit_five、audit_six 被阻断。
- **本次记录实际完成的证明或反证及其文件位置.** 本文件 §3–§8：引理 3.1、定理 4.1、引理 5.1、5.2、命题 5.3、定理 5.5、推论 5.6、5.7、6.1、定理 7.1、推论 8.1。
- **尚未解决的最小断点.** (1) $\Delta^{(r)}=0$：证明 Euler 型临界链极限点（注 5.8），需要 $x^{21}$ 的 $j^{-3/2}$ 系数与 Euler 型离散 Levinson 引理。(2) 可数谱线椭圆半边：把 (C$_2$) 换成慢谱线穿越的 $|\nu|^{-1/6}$ 型权。(3) 实际链：$(\mathrm S^{\rm crit}_{\mathcal P,\sigma})$，首先是是否存在 $\pi$ 线。
- **原目标是否结清.** 否。O3 保持 `partially_proved`；原 prolate 目标仍为 `partially_resolved`；正式 audit_twenty_seven `OPEN`。
- **建议下一项研究任务及可直接发送的提示词.** 按用户的决定，本次记录是本会话关于路线 C 的最后一个任务，不给下一项研究提示词（处置文件 §5）；复核人对后续研究的观察记在处置文件 §3。

## 11. 独立复核及处置

**完整独立对抗复核.** 第 1 位代理在专属只读工作区上复核冻结稿 `route-c/evidence/route-c-o3-crit-audited-draft.md`（sha256 20d34632f260fd5c979f65c2e5f69b75e353f2f6e44089024b1d7d3516a9af2d）。结论 PASS：BLOCKER 0／MAJOR 0／MINOR 6（O3KR-01–O3KR-06）＋可选 3（O3KR-07–O3KR-09）。见[原报告](../reviews/o3-crit-adversarial-review.md)，sha256 88727cd9e681c3bb0bce69fb9aecaad936830b3c84c2f12d27206ce1e8a6e1fb。
- 全部严格结论逐行手推成立：引理 3.1、定理 4.1、引理 5.1、5.2、命题 5.3、定理 5.5（含 (i) 的边界数据与 Wronski 常数 $4\sqrt\Delta$、(ii) 的门槛与「不需要速率」、(iv) 的亏指数表）、推论 5.6、5.7、6.1、定理 7.1；推论 8.1 作为条件式成立，前提须补上定理 5.5(i) 的附加条件（O3KR-01）。
- 被复用的 O3CL 第 1–3 步、O3CL §5.5、O3LB 引理 5.1(a)(b) 与 7.2 的证明在 $k_\infty=0$ 时逐字成立；$\sum_jj^{1/4}\|\widehat R_j\|<\infty$ 的逐项来源成立；O3B 的复用与在新标度下的改写正确。
- 作者脚本复跑，前 157 行与存档逐字节相同（其后为计时与退出码）。
- 独立核验与作者脚本不共享代码：命题 5.3 的直接数值重构（$\mathsf D_{21}$、$\mathsf D_{12}$、迹的最大偏差 $7.0\times10^{-7}$、$4.6\times10^{-9}$、$2.1\times10^{-6}$）；长链的类型、$j^{-5/8}$ 包络与 Wronski 常数（与 $4\sqrt\Delta$ 的相对差不超过 $5\times10^{-5}$）；$k_\infty>0$ 时的 $\log n$ 系数（与 (7.2) 之差不超过 $3\times10^{-5}$）；对抗配置（$\Delta\approx0$、慢收敛的 $\hat e^\pi$、$\mathfrak P$ 变号、三次共振、交错与独立的无结构余项）没有给出与严格陈述不符的数值。

**处置.** 全部采纳，详见[处置文件](../reviews/o3-crit-review-disposition.md) §2。
- O3KR-01：推论 8.1 的前提按链补上定理 5.5(i)(ii) 的条件（椭圆链 (R$_\Sigma$) 且谱线有限或 (C$_2$)，双曲链 (R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$），证明改为由定理 5.5(i)(ii)(iv) 与推论 6.1；§0 第 4 条 (iv) 句首写明这些条件。
- O3KR-02：§0 第 2 条 (ii) 与第 4 条 (ii) 的量词改为与定理 4.1(ii) 一致的「对每个 $c_2$，存在解」。
- O3KR-03：§2 记号段改为 $\Lambda^S_j-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+\mathcal D_j$；注 4.2 的引用改为定理 5.5 第 1、2 步。
- O3KR-04：§0 与注 7.2 对 O3B (M3) 的转述改为「只指出 $k_1\ne0$ 时按 $\log n$ 发散，没有写系数」，并指出 $L$ 与 $k_1$ 是否为零互不决定。
- O3KR-05：§9 [C] 的判读改为：30 线截断是有限谱线链，(C$_2$) 自动成立，不能说明 (C$_2$) 对可数谱线是否必要。
- O3KR-06：§10 补「路线 audit_five、audit_six（阻断）」「本次记录选择继续的路线与依据」「本次记录实际完成的证明或反证及其文件位置」三项。
- O3KR-07：定理 5.5(ii) 末写明 (R$_\eta$) 的门槛不可去掉（交错余项可改变链的类型）；§0 第 9 条第二小条与 §9 [theorem_one] 的判读随之改写。
- O3KR-08：§9 开头写明脚本用三项递推 O2 (5) 推进，并说明 [W] 的浮点漂移来源。
- O3KR-09：§9 [K] 的判读补小 $\lvert\Delta\rvert$ 时的交叉尺度。
- 自查：§9 表 [K] 行公式中的裸竖线改为 $\lvert\cdot\rvert$；§10 末项按用户的决定改为不给下一项研究提示词。

没有定理被削弱；36 个行间公式与式号不变；证据脚本与输出不变。

**最终独立增量复核.** 第 2 位代理在专属只读工作区上复核处置后的状态（正文、处置文件、两份 README 的新首段、台账与预增量校验；冻结稿与完整复核原报告作对照）。结论 PASS：BLOCKER 0／MAJOR 0／MINOR 5（O3KI-01–O3KI-05）＋可选 3（O3KI-06–O3KI-08）＋信息 5（O3KI-09–O3KI-13）。见[原报告](../reviews/o3-crit-incremental-review.md)，sha256 6aa5212611603b7bb805bc188113d2f966dd1ac6fbffad0968927ea2f3920d9c。
- O3KR-01–O3KR-09 的数学处置都成立：推论 8.1 的按链前提、$\mathcal D_j$ 的记号、$L=0$ 的条件、交错余项的平移与门槛的必要性、(5.8) 的分段阶，复核人以自写的 sympy 脚本与独立积分器（$J=10^6$）核过；36 个行间公式与 20 个式号不变；作者脚本复跑，前 157 行与存档逐字节相同。
- 复核人的判断：只作文字处置（不改定理陈述的数学内容、证明、式号、行间公式与证据）时不需要再做增量复核；建议由 audit_thirty 入库前的第 3 位复核人顺带核对落实。

**增量复核的处置.** 全部按文字处置，详见[处置文件](../reviews/o3-crit-review-disposition.md) §4。
- O3KI-01：定理 5.5(ii) 末所引复核人数值的符号改正为 $\eta=-0.3$（链 $r=0$，$\lambda=1$，$C_\pi=\sqrt{2\pi}$），「$\ge$」改为「$>$」，并写明等号时不判定、变为极限圆的一侧照用定理 5.5(i) 对谱线的条件；台账三处英文摘要与处置表同步。
- O3KI-02：§10「无条件」一条写明按链的余项条件；台账的原目标摘要、拟在 Z1 登记的文本与历史记录同步。
- O3KI-03、O3KI-04：台账中定理 5.5 一项的门槛改为「不可去掉（(5.8) 在 $\sqrt{|\Delta|}\le c_\varepsilon$ 时与 $|\Delta|$ 同阶）」；定理 7.1 在台账中单列为 O3LB 的 (L∞) 下的类定理。
- O3KI-05：§1.2 对 O3B (M3) 的转述改为「图卡相位可能含对数漂移」并给出其例子的确切形式。
- O3KI-06–O3KI-08：处置表与本节的位置标注改为「§0 第 7 条」「§0 第 9 条第二小条」；终版校验不记自身哈希，占位模式按复核人的建议调整；§9 [C] 的判读注明输出标签沿用复核前的判读。
- O3KI-09：注 7.2 改为「(M3) 的例子（以 $k_1\ne0$ 说明对数漂移）不是完整机制」。O3KI-10–O3KI-13 只作记录：推论 6.1 的陈述不改（改动会触及定理陈述）；处置 §3 的说法按 O3KI-11 改写；§10 的路线各项以 §2 的表为准；回填清单逐项完成。

没有定理被削弱；36 个行间公式与式号不变；证据脚本与输出不变。
