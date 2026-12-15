# 固定重集的离散迹与函数域分歧扇区

定理 D 对固定有限重集与固定平移阶数成立，不包含随截断变化的重集或平移的一致估计。函数域应用仅覆盖分歧扇区。原有限位公式使用标量对角核和式，不把未经证明的普通迹类视为输入。

## 0. 记号（Con98 §VIII）

- $k$ 是正特征的全局域，常数域为 $\mathbb F_q$，亏格为 $g$。$C_k=J_k/k^*$，$C_{k,1}=\ker\lvert\cdot\rvert$ 紧且开，$\lvert C_k\rvert=q^{\mathbb Z}$（`CLASSIC-FnFieldIdeleNorm`）。$\mathcal U\subset C_{k,1}$ 是 $\prod_vR_v^*$ 的像，$l=[C_{k,1}:\mathcal U]$ 有限。$C_{k,1}$ 的特征记作 $\chi_0$，称它**分歧**，若 $\chi:=\chi_0|_{\mathcal U}\ne1$；$f_{\chi_0}$ 是它的导子的次数，$d_{\chi_0}:=2g-2+f_{\chi_0}$。
- 按 (VIII.27) 取定同构 $C_k\cong C_{k,1}\times N$，$N=q^{\mathbb Z}$，并取 $t\in C_k$ 为 $q\in N$ 的原像，$\lvert t\rvert=q$。$\chi_0$ 延拓为 $C_k$ 的特征 $\tilde\chi_0$，规定 $\tilde\chi_0(t)=1$。
- Haar 测度取 Con98 的标准化：$C_{k,1}$ 的总质量为 $\log q$（(VIII.9)），$C_k=\bigsqcup_nC_{k,1}t^n$ 上 $d^*x$ 是各陪集上的平移。于是 $2\log'\Lambda=\int_{\lvert\lambda\rvert\in[\Lambda^{-1},\Lambda]}d^*\lambda=(2N+1)\log q$，$\Lambda=q^N$。
- $L^2(C_k)_{\chi_0}:=\{\xi:\xi(ag)=\overline{\chi_0(a)}\,\xi(g),\ a\in C_{k,1}\}$。$E(f)(g)=\lvert g\rvert^{1/2}\sum_{q\in k^*}f(qg)$（(VIII.18)）把 Con98 的 $L^2(X)_{\chi_0}=\{f:f(a^{-1}x)=\chi_0(a)f(x)\}$（(VIII.5) 的全局形式）映入 $L^2(C_k)_{\chi_0}$。$\xi\in L^2(C_k)_{\chi_0}$ 由 $a_n:=\xi(t^n)$ 决定：$\xi(ut^n)=\overline{\chi_0(u)}\,a_n$，$\lVert\xi\rVert^2=\log q\sum_n\lvert a_n\rvert^2$。$\iota:\xi\mapsto(\log q)^{1/2}(a_n)_n$ 是 $L^2(C_k)_{\chi_0}$ 到 $\ell^2(\mathbb Z)$ 的酉同构。
- $(V(a)\xi)(g)=\xi(a^{-1}g)$（(VIII.20)）。在 $L^2(C_k)_{\chi_0}$ 上，$a\in C_{k,1}$ 时 $V(a)=\chi_0(a)$，而 $\iota V(t)\iota^{-1}$ 是平移 $(V\xi)(n)=\xi(n-1)$。所以对 $f\in\mathcal S(C_k)$ 有
  $$\iota V(f)\iota^{-1}=F_{\chi_0}(V)=\sum_mf_{\chi_0,m}V^m,\qquad f_{\chi_0,m}=\int_{C_{k,1}}f(ut^m)\chi_0(u)\,d^*u,$$
  其中 $F_{\chi_0}(u)=\sum_mf_{\chi_0,m}u^m$ 是三角多项式，且 $\hat f(\tilde\chi_0,w)=\int_{C_k}f\,\tilde\chi_0\lvert\cdot\rvert^w\,d^*x=F_{\chi_0}(q^w)$。$f$ 在某个开子群 $H\subset C_{k,1}$ 的平移下不变，所以 $\chi_0|_H\ne1$ 时 $F_{\chi_0}\equiv0$：只有有限个扇区上 $V(f)\ne0$。「$f$ 沿 $C_{k,1}$ 的 Fourier 变换只落在分歧特征上」指 $\chi_0$ 不分歧时 $F_{\chi_0}\equiv0$。
- $S_\Lambda$ 由 (VIII.21) 定义，$\iota S_{\Lambda,\chi_0}\iota^{-1}=S_N:=\{\xi\in\ell^2(\mathbb Z):\xi(n)=0,\ \lvert n\rvert>N\}$。$B_{\Lambda,0}$ 是 $L^2(X)_0$ 中由 $f\in\mathcal S(A)_0$ 张成的子空间，这些 $f$ 与 $\hat f$ 在 $\lvert x\rvert>\Lambda$ 时为零；$Q'_{\Lambda,0}=EQ_{\Lambda,0}E^*$ 是到 $E(B_{\Lambda,0})$ 的投影，$\Delta_\Lambda(f)=\mathrm{Tr}((S_\Lambda-Q'_{\Lambda,0})V(f))$（(VIII.24)）。$B_\Lambda$ 是 $L^2(X)$ 中由 $f\in\mathcal S(A)$ 张成的同类子空间，$Q_\Lambda$ 是到它的投影。

## CLAIM

> **定理 D（离散模型，带重数；`B-C98-L3-MULT` `THM`）.** 设 $F$ 是 $\mathbb C^*$ 中的有限重集，由相异的点 $z$ 与重数 $m_z\ge1$ 组成，$M=\sum_zm_z$。令
> $$E_N=\Bigl\{\xi\in S_N:\ \sum_nn^jz^n\xi(n)=0,\ z\in F,\ 0\le j<m_z\Bigr\},$$
> $Q_N$ 是 $\ell^2(\mathbb Z)$ 到 $W_N:=S_N\ominus E_N$ 的正交投影（Con98 写作 $S_N-E_N$）。
> (i) $2N+1\ge M$ 时 $\dim W_N=M$，$W_N$ 由 $e_{z,j}(n)=n^j\bar z^{\,n}\mathbf 1_{\lvert n\rvert\le N}$（$z\in F$，$j<m_z$）张成。
> (ii) 对每个 $k\in\mathbb Z$，$\lim_{N\to\infty}\mathrm{Tr}(Q_NV^k)=\sum_zm_z\,h_k(z)$，其中
> - $\lvert z\rvert>1$ 时，$k\ge0$ 取 $h_k(z)=\bar z^{-k}$，$k<0$ 取 $h_k(z)=z^{k}$；
> - $\lvert z\rvert<1$ 时，$k\ge0$ 取 $h_k(z)=z^k$，$k<0$ 取 $h_k(z)=\bar z^{-k}$；
> - $\lvert z\rvert=1$ 时 $h_k(z)=z^k$。
>
> 于是对有限支撑的 $(f_k)$ 与 $\hat f(u)=\sum_kf_ku^k$，$\lim_N\mathrm{Tr}(Q_N\sum_kf_kV^k)=\sum_zm_zH_f(z)$，$H_f(z)=\sum_kf_kh_k(z)$。$\lvert z\rvert\le1$ 时 $H_f(z)$ 是 $\hat f$ 在单位圆上的 Poisson 积分在 $z$ 处的值，$\lvert z\rvert>1$ 时是它在 $1/\bar z$ 处的值。

> **引理 4（调和测度）.** 设 $q>1$，$\rho=\sigma+i\tau$，$z=q^\rho$。$d\mu_\rho$ 是 $\rho$ 关于直线 $i\mathbb R$ 的调和测度：$\sigma\ne0$ 时 $d\mu_\rho(iy)=\dfrac{\lvert\sigma\rvert\,dy}{\pi(\sigma^2+(y-\tau)^2)}$，$\sigma=0$ 时是 $\rho$ 处的 Dirac 质量。则对一切 $m\in\mathbb Z$ 有 $\int q^{mw}\,d\mu_\rho(w)=h_m(z)$。因此对三角多项式 $F(u)=\sum_mf_mu^m$ 有 $\int F(q^w)\,d\mu_\rho(w)=H_f(z)$。

> **命题 E（分歧扇区的约化；`B-C98-L3-MULT`）.** 设 $\chi_0$ 分歧，$d=d_{\chi_0}$。令 $F_{\chi_0}$ 为 $L(\tilde\chi_0,s)$ 的零点 $s$（模 $\frac{2\pi i}{\log q}\mathbb Z$）经 $z=q^{s-\frac12}$ 所成的重集，重数取零点的阶。则：
> - $F_{\chi_0}$ 计重数共 $d$ 点；
> - $B_{\Lambda,\chi_0}=B_{\Lambda,0,\chi_0}$；
> - $N$ 充分大时 $\iota E(B_{\Lambda,0,\chi_0})=E_N(F_{\chi_0})$，从而 $\dim B_{\Lambda,\chi_0}=2N+1-d$。

> **定理 F（分歧扇区上的引理 3，一切重数；`B-C98-L3-MULT`）.** 设 $f\in\mathcal S(C_k)$ 沿 $C_{k,1}$ 的 Fourier 变换只落在分歧特征上。则
> $$\lim_{\Lambda\to\infty}\Delta_\Lambda(f)=\sum_{\chi_0}\ \sum_{\rho}N(\tilde\chi_0,\tfrac12+\rho)\int_{i\mathbb R}\hat f(\tilde\chi_0,w)\,d\mu_\rho(w),$$
> 其中 $\rho$ 取遍 $L(\tilde\chi_0,\frac12+\rho)$ 的全部零点（模 $N^\perp=\frac{2\pi i}{\log q}\mathbb Z$），$N(\cdot)$ 是零点的阶。这些零点都在闭带 $\lvert\operatorname{Re}\rho\rvert\le\frac12$ 中；本定理不假设它们的位置。Con98 把求和写作 $\rho\in B/N^\perp$（$B$ 为开带）；当 $\operatorname{Re}s=0,1$ 上没有零点时，两种写法一致。

> **定理 G（分歧扇区上的度零迹公式，不经 RH；`B-C98-GTF-DEG0-RAMIFIED` `THM`）.** 设 $h\in\mathcal S(C_k)$ 支撑于 $C_{k,1}$，且 $\hat h(\chi_0)=\int_{C_{k,1}}h(a)\chi_0(a)\,d^*a$ 只在分歧的 $\chi_0$ 处非零。则存在 $N_0$，使 $\Lambda=q^N$、$N\ge N_0$ 时
> $$\mathrm{Tr}(Q_\Lambda U(h))=2h(1)\log'\Lambda+\sum_v\int'_{k_v^*}\frac{h(u^{-1})}{\lvert1-u\rvert}\,d^*u$$
> 精确成立，两边都等于 $\sum_{\chi_0}\hat h(\chi_0)\,(2N+1-d_{\chi_0})$。特别地，Con98 的 (VIII.16) 对这样的 $h$ 成立。证明只用零点的个数，即 $L$ 的次数，不用零点的位置，也不经 (b)。

**辖域**。非分歧扇区（$\chi_0|_{\mathcal U}=1$，含 $\chi_0=1$）不在本文范围。那里缺三样东西，Con98 都没有写出：下界（引理 1 的 $\chi=1$）、$\zeta_k$ 的极点，以及 $B_\Lambda$ 与 $B_{\Lambda,0}$ 之间的换算（`UNVER-C98-VIII-CHI1`）。一旦在那里得到 $\iota E(B_{\Lambda,\chi_0})=E_N(F)$ 这一型的刻画，定理 D 照样给出极限。所以对一切扇区，引理 3 中关于重零点的一步都由定理 D 完成；非分歧扇区缺的只是子空间的刻画。

## HYP

- `CLASSIC-FnFieldIdeleNorm`（承认的经典结果，`sources/audit_thirty/README.md` §C.1）：$\lvert C_k\rvert=q^{\mathbb Z}$，$C_{k,1}$ 紧且开，$C_k/C_{k,1}\cong\mathbb Z$。§0 的扇区分解、(VIII.27) 的分裂与 $h$ 在 $C_{k,1}$ 上的有限 Fourier 展开都用到它。
- `CLASSIC-FnFieldHeckeL`（承认的经典结果，`sources/audit_thirty/README.md` §C.1）：$C_k$ 的酉特征 $\omega$ 若在 $\mathcal U$ 上非平凡、导子次数为 $f$，则 $L(\omega,s)$ 是 $q^{-s}$ 的多项式，常数项为 $1$，次数恰为 $2g-2+f$，并有函数方程 $L(\omega,s)=\varepsilon(\omega,s)L(\omega^{-1},1-s)$，$\varepsilon(\omega,s)=\varepsilon(\omega,\frac12)q^{(2g-2+f)(\frac12-s)}$，$\varepsilon(\omega,\frac12)\ne0$。Con98 在第 2683 行把次数一项引作 [W1] Theorem VII.6。
- `C98-L1-VIII` `THM`。用到两样：一是下界，即 Con98 在引理 3 的证明中所引引理 1 的证明（向量 $U(g)\xi_\chi$ 属于 $B_\Lambda$ 且线性无关，线性无关性的论证见该记录的 note）；二是 (VIII.12)，即标量核和式 $\sum_q I_q=(2N+1)l-fl+(2-2g)l$（定理 G 用）。
- `C98-T4` `THM`：$S$-局部迹公式 (VIII.8)（定理 G 用）。`C98-T3` `THM`：局部迹公式，其 hyp 给出主值 $\int'$ 的定义（由加法特征 $\alpha_v$ 定出的分布；定理 G 只用它是 $k_v^*$ 上函数的线性泛函）。
- `C98-DELTA-POSTYPE` `THM`：$E$ 等距，$E(B_{\Lambda,0})\subset S_\Lambda$。该记录的 note 还补出正特征下的附录 I 引理 2：$E(f)$ 在 $C_k$ 上紧支撑，且 $E(\hat f)(g)=E(f)(g^{-1})$。这一补证覆盖附录 I 引理 3 的解析延拓。
- `C98-L3-VIII` `THM`：只用其证明中的约化一步，即零点条件 (VIII.28)，它出自附录 I 引理 3：对 $\operatorname{Re}s>0$ 与 $f\in\mathcal S(A)_0$，$\int E(f)\,\mathcal X_0\lvert x\rvert^{s-1/2}d^*x=c\,L(\mathcal X_0,s)\,\Delta'_s(f)$，其中 $c\ne0$，$\Delta'_s(f)$ 在 $\operatorname{Re}s>0$ 上全纯（第 3331 行）。带导数的形式在 §3.2 写出，与附录 I 的 (30)(31) 相同。
- 背景：有限维线性代数（Gram 矩阵、迹、矩阵求逆的连续性）、Riemann 和、Abel 分部求和、级数的控制收敛、Poisson 核的 Fourier 变换、绝对收敛的 Euler 积不为零。

## DEP

- `B-C98-L3-MULT`：`C98-L3-VIII`（所补的引理）、`C98-L1-VIII`、`C98-DELTA-POSTYPE`、`UNVER-C98-VIII-L3-MULT`（由本条结清）。
- `B-C98-GTF-DEG0-RAMIFIED`：`B-C98-L3-MULT`（命题 E）、`C98-T4`、`C98-T3`、`C98-L1-VIII`、`UNVER-C98-GTF-DEG0-DIRECT`（本条是它的分歧扇区部分）、`B-GRADED-REDUCTION`（度零纤维）。
- 台账 `sources/audit_thirty/literature-ledger/con98-ccm07.jsonl` 的 `Q-GV1-C98-L3-MULT` 一行记录 §1.7 与 §3.2 的直读。

---

## 1. 定理 D 的证明

### 1.1 (i)：广义 Vandermonde

**引理 1.1.** 设 $w$ 取遍有限集 $\Omega\subset\mathbb C^*$，各配重数 $m_w$，$M=\sum m_w$。则对任何整数 $a$ 与 $L\ge M$，函数 $n\mapsto n^jw^n$（$w\in\Omega$，$j<m_w$）限制在 $\{a,\dots,a+L-1\}$ 上线性无关。

*证明.* 设 $c(n)=\sum_{w,j}c_{w,j}n^jw^n$ 在 $n=a,\dots,a+M-1$ 处为零。令 $P(X)=\prod_w(X-w)^{m_w}=\sum_{i=0}^Mp_iX^i$，有 $p_M=1$，$p_0=\pm\prod_ww^{m_w}\ne0$。记 $\tau$ 为平移 $(\tau c)(n)=c(n+1)$。$(\tau-w)^{j+1}$ 把 $n^jw^n$ 化为零，所以 $P(\tau)c=0$，即对一切 $n\in\mathbb Z$ 有 $\sum_{i=0}^Mp_ic(n+i)=0$。$c$ 有 $M$ 个连续的零；因 $p_M=1$，递推向前推出 $c\equiv0$；因 $p_0\ne0$，递推向后也推出 $c\equiv0$。

再看 $n\ge0$ 的部分。$G_{w,j}(X):=\sum_{n\ge0}n^jw^nX^n=(X\frac{d}{dX})^j\frac1{1-wX}$。若 $G=A/(1-wX)^r$，$r\ge1$，且 $A(1/w)\ne0$，则 $XG'$ 的分子在 $X=1/w$ 处等于 $rA(1/w)\ne0$，分母是 $(1-wX)^{r+1}$。所以 $G_{w,j}$ 在 $X=1/w$ 处恰有 $j+1$ 阶极点，在其它点正则。若有 $c_{w,j}\ne0$，取这样的 $w$ 与其中最大的 $j$：$\sum c_{w,j}G_{w,j}$ 在 $1/w$ 处有 $j+1$ 阶极点，与 $\sum_{n\ge0}c(n)X^n=0$ 矛盾。$\square$

取 $\Omega=\{\bar z:z\in F\}$，$a=-N$，$L=2N+1\ge M$，即知 $e_{z,j}$ 线性无关。又 $\langle\xi,e_{z,j}\rangle=\sum_n\xi(n)n^jz^n$（$\langle\xi,\eta\rangle=\sum\xi\bar\eta$），所以 $E_N=\{e_{z,j}\}^\perp\cap S_N$，$W_N=\mathrm{span}\{e_{z,j}\}$，$\dim W_N=M$。

### 1.2 用 Gram 矩阵写迹

**引理 1.2.** 设 $W$ 是 Hilbert 空间中的有限维子空间，基为 $v_1,\dots,v_M$，$G_{ab}=\langle v_b,v_a\rangle$，$Q$ 是到 $W$ 的投影，$T$ 有界。则 $\mathrm{Tr}(QT)=\mathrm{Tr}(QTQ)=\mathrm{Tr}(G^{-1}A)$，其中 $A_{ab}=\langle Tv_b,v_a\rangle$；右端与基的选取无关。

*证明.* $Qx=\sum_bc_bv_b$，其中 $(Gc)_a=\langle x,v_a\rangle$。所以 $QT$ 限制在 $W$ 上、在基 $\{v_b\}$ 下的矩阵是 $G^{-1}A$。$QT$ 有限秩，$\mathrm{Tr}(QT)=\mathrm{Tr}(QTQ)$。换基 $v\mapsto vC$ 时 $G\mapsto C^*GC$，$A\mapsto C^*AC$，迹不变。$\square$

### 1.3 适配基

把 $F$ 分成 $F_>$、$F_=$、$F_<$，分别对应 $\lvert z\rvert>1$、$=1$、$<1$。对 $z\in F$、$j<m_z$，在 $\lvert n\rvert\le N$ 上定义 $v_{z,j}$（其余处为零）：
- $z\in F_>$：$v_{z,j}(n)=(N-n)^j\,w_z^{\,N-n}$，其中 $w_z:=1/\bar z$，$\lvert w_z\rvert<1$；
- $z\in F_<$：$v_{z,j}(n)=(n+N)^j\,\bar z^{\,n+N}$；
- $z\in F_=$：$v_{z,j}(n)=N^{-1/2}(n/N)^j\,\bar z^{\,n}$。

对每个 $z$，$\mathrm{span}_j\{v_{z,j}\}=\mathrm{span}_j\{e_{z,j}\}$。例如 $z\in F_>$ 时 $w_z^{N-n}=\bar z^{-N}\bar z^{\,n}$，而 $(N-n)^j$ 是 $n$ 的 $j$ 次多项式，首项系数为 $(-1)^j$，换基矩阵是对角元非零的三角矩阵。所以 $\{v_{z,j}\}$ 是 $W_N$ 的基。记 $G^N$、$A^{N,k}$ 为引理 1.2 中对应于这组基与 $T=V^k$ 的矩阵。

### 1.4 极限

固定 $k$，令 $N\to\infty$。

(a) **$F_>$ 块。** 用坐标 $p=N-n\in[0,2N]$，$v_{z,j}$ 对应 $u_{z,j}(p)=p^jw_z^{\,p}$ 在 $[0,2N]$ 上的限制，$V^k$ 对应 $p\mapsto\xi(p+k)$。于是
$$\langle V^kv_b,v_a\rangle=\sum_{p,\,p+k\in[0,2N]}u_b(p+k)\overline{u_a(p)}.$$
因 $\sum_pp^{j+j'}\lvert w\rvert^p\lvert w'\rvert^p<\infty$，由控制收敛，它趋于 $\ell^2(\mathbb N)$ 中的 $\langle S_*^ku_b,u_a\rangle$。这里 $(S_*u)(p)=u(p+1)$ 是后移；$k<0$ 时 $S_*^k$ 理解为 $S^{\lvert k\rvert}$，$(Su)(p)=u(p-1)$，并约定 $u(-1)=0$。同理，Gram 块趋于 $\langle u_b,u_a\rangle_{\ell^2(\mathbb N)}$。

(b) **$F_<$ 块。** 用坐标 $p=n+N$，$v_{z,j}$ 对应 $u'_{z,j}(p)=p^j\bar z^{\,p}$，$V^k$ 对应 $p\mapsto\xi(p-k)$。所以 $\langle V^kv_b,v_a\rangle$ 在 $k\ge0$ 时趋于 $\langle S^ku'_b,u'_a\rangle$，在 $k<0$ 时趋于 $\langle S_*^{\lvert k\rvert}u'_b,u'_a\rangle$。

(c) **$F_=$ 块。** 对 $z,z'\in F_=$，
$$\langle V^kv_{z',j'},v_{z,j}\rangle=\bar z'^{\,-k}\,\frac1N\sum_n\Bigl(\frac{n-k}N\Bigr)^{j'}\Bigl(\frac nN\Bigr)^j(z\bar z')^n,$$
求和取 $\lvert n\rvert\le N$ 且 $\lvert n-k\rvert\le N$ 的 $n$。若 $z=z'$，它是 Riemann 和，趋于 $\bar z^{-k}\int_{-1}^1x^{j+j'}dx=z^kH_{jj'}$（$\lvert z\rvert=1$ 时 $\bar z^{-k}=z^k$），其中 $H_{jj'}:=\int_{-1}^1x^{j+j'}dx$。若 $z\ne z'$，令 $\zeta=z\bar z'$，则 $\lvert\zeta\rvert=1$，$\zeta\ne1$。对 $\varphi(n)=((n-k)/N)^{j'}(n/N)^j$ 作 Abel 分部求和：$\lvert\sum_{n=a}^b\varphi(n)\zeta^n\rvert\le(\lvert\varphi(b)\rvert+\mathrm{Var}_{[a,b]}\varphi)\cdot\frac2{\lvert1-\zeta\rvert}$。$\varphi$ 是 $n/N$ 的固定次数多项式，上确界与全变差都有与 $N$ 无关的界，所以除以 $N$ 后趋于 $0$。

(d) **不同块之间。**
- $F_>$ 对 $F_<$：$\lvert V^kv_{z,j}(n)\rvert\le(2N+\lvert k\rvert)^jr^{N-n+k}$，$\lvert v_{z',j'}(n)\rvert\le(2N)^{j'}r'^{\,n+N}$，其中 $r=\lvert w_z\rvert$，$r'=\lvert z'\rvert$。令 $\varrho=\max(r,r')<1$，有 $r^{N-n}r'^{\,N+n}\le\varrho^{2N}$，所以内积不超过 $C_kN^{j+j'+1}\varrho^{2N}\to0$（$C_k$ 只依赖 $k$ 与 $r$）。
- $F_>$ 对 $F_=$：$\lvert v_{z',j'}\rvert\le N^{-1/2}$，而 $\lvert V^kv_{z,j}(n)\rvert=p^jr^p$（$p=N-n+k\ge0$），所以内积不超过 $N^{-1/2}\sum_{p\ge0}p^jr^{p}=O(N^{-1/2})$；两种次序同理。
- $F_<$ 对 $F_=$：同理，$O(N^{-1/2})$。

所以 $G^N\to G^\infty=\mathrm{diag}(G_>,\ \oplus_{z\in F_=}H^{(m_z)},\ G_<)$，$A^{N,k}\to A^{\infty,k}=\mathrm{diag}(A_>^{(k)},\ \oplus_{z\in F_=}z^kH^{(m_z)},\ A_<^{(k)})$。其中 $G_>$、$A_>^{(k)}$ 是 (a) 中的极限，$G_<$、$A_<^{(k)}$ 是 (b) 中的极限，$H^{(m)}=(H_{jj'})_{j,j'<m}$。

### 1.5 可逆性与模型空间的迹

$G_>$ 是 $\ell^2(\mathbb N)$ 中向量 $u_{z,j}$ 的 Gram 矩阵。这些向量线性无关：$w_z$ 两两不同且非零，由引理 1.1（取 $a=0$），它们在 $\{0,1,\dots,M-1\}$ 上的限制已经线性无关。所以 $G_>$ 正定。同理 $G_<$ 正定。$H^{(m)}$ 是 $1,x,\dots,x^{m-1}$ 在 $L^2[-1,1]$ 中的 Gram 矩阵，正定。所以 $G^\infty$ 可逆。

令 $U_>=\mathrm{span}\{u_{z,j}\}\subset\ell^2(\mathbb N)$。由
$$S_*u_{z,j}(p)=(p+1)^jw_z^{\,p+1}=w_z\sum_{i\le j}\tbinom jiu_{z,i}(p),$$
$U_>$ 是 $S_*$-不变子空间（后移不变的模型空间）。在按 $(z,j)$ 排列的基下，$S_*|_{U_>}$ 的矩阵对 $z$ 分块对角，每块上三角，对角元为 $w_z$。所以 $k\ge0$ 时 $\mathrm{Tr}(S_*^k|_{U_>})=\sum_{z\in F_>}m_zw_z^k$。在 $\ell^2(\mathbb N)$ 中用引理 1.2（$T=S_*^k$，$Q$ 为到 $U_>$ 的投影；$S_*^kU_>\subset U_>$，故 $QS_*^kQ|_{U_>}=S_*^k|_{U_>}$），得
$$\mathrm{Tr}(G_>^{-1}A_>^{(k)})=\sum_{z\in F_>}m_z\bar z^{-k}\qquad(k\ge0).$$
$k<0$ 时 $A_>^{(k)}=(A_>^{(\lvert k\rvert)})^*$，因为 $\langle S^mu_b,u_a\rangle=\overline{\langle S_*^mu_a,u_b\rangle}$；而 $G_>$ 自伴，$\mathrm{Tr}(G^{-1}A^*)=\overline{\mathrm{Tr}(G^{-1}A)}$。所以迹为 $\sum m_z\bar w_z^{\lvert k\rvert}=\sum m_zz^{k}$。两种情形都等于 $\sum_{z\in F_>}m_zh_k(z)$。

$U_<=\mathrm{span}\{u'_{z,j}\}$ 同样是 $S_*$-不变的，对角元为 $\bar z$。$k\ge0$ 时迹为 $\overline{\mathrm{Tr}(S_*^k|_{U_<})}=\sum m_zz^k$，$k<0$ 时为 $\mathrm{Tr}(S_*^{\lvert k\rvert}|_{U_<})=\sum m_z\bar z^{\lvert k\rvert}$。两种情形都等于 $\sum_{z\in F_<}m_zh_k(z)$。

$F_=$ 块的迹为 $\mathrm{Tr}\bigl((\oplus H^{(m_z)})^{-1}(\oplus z^kH^{(m_z)})\bigr)=\sum_{z\in F_=}m_zz^k$。

### 1.6 结论

由引理 1.2，$\mathrm{Tr}(Q_NV^k)=\mathrm{Tr}((G^N)^{-1}A^{N,k})$。由 §1.4，$G^N\to G^\infty$，$A^{N,k}\to A^{\infty,k}$；由 §1.5，$G^\infty$ 可逆。矩阵求逆在可逆矩阵处连续，所以迹趋于三个块的迹之和 $\sum_zm_zh_k(z)$。对 $\sum_kf_kV^k$ 的结论由线性得到。$\square$

非对角块对迹的一阶贡献为零（分块对角矩阵与非对角块矩阵之积的迹为零），二阶项与 $F_=$ 块内 Riemann 和的误差都是 $O(1/N)$，由此可以预期误差是 $O(1/N)$。数值上如此（§6）；定理 D 不断言这一速率。

### 1.7 原文的「$\eta_z$ 渐近正交」

Con98（main.tex 第 2696–2700 行）取单位向量
$$\eta_z(n)=\bar z^{\,n}\bigl(\lvert z^{2N+1}\rvert-\lvert z^{-(2N+1)}\rvert\bigr)^{-1/2}\bigl(\lvert z\rvert-\lvert z^{-1}\rvert\bigr)^{1/2},$$
断言它们渐近正交且张成 $S_N-E_N$，再由 (VIII.29) 逐个取极限。设 $z_1\ne z_2$ 同属 $F_>$。几何级数给出
$$\lvert\langle\eta_{z_1},\eta_{z_2}\rangle\rvert\longrightarrow\frac{(1-\lvert w_1\rvert^2)^{1/2}(1-\lvert w_2\rvert^2)^{1/2}}{\lvert1-w_1\bar w_2\rvert}\ne0,\qquad w_i=1/\bar z_i,$$
即 $\ell^2(\mathbb N)$ 中向量 $(w_1^p)_p$ 与 $(w_2^p)_p$ 夹角的余弦。同属 $F_<$ 的两点也是如此。属于不同块的点，以及单位圆上的点，确实渐近正交。所以原文这一步只在 $F_>$、$F_<$ 各至多一点时成立。数值例子见 §6 (3)：$z_1=1.6e^{0.4i}$，$z_2=2e^{-1.1i}$，内积的模为 $0.6587$。

结论之所以仍对，是因为别的机制。单零点时，$\eta_z$ 渐近地是压缩平移的本征向量：$(w^p)_p$ 是后移 $S_*$ 的本征向量，本征值为 $w$；$F_<$ 上同理。于是 $A_{ab}$ 渐近等于 $h_k(z_b)G_{ab}$（$k\ge0$）或 $h_k(z_a)G_{ab}$（$k<0$），迹 $\mathrm{Tr}(G^{-1}A)$ 与对角和 $\sum_z\langle V^k\eta_z,\eta_z\rangle$ 的极限都是 $\sum_zh_k(z)$，与正交与否无关。重零点时广义向量不再是本征向量，但 §1.5 的三角结构仍使迹等于本征值之和（计代数重数）。

## 2. 引理 4 的证明

Poisson 核的 Fourier 变换为 $\int_{\mathbb R}e^{i\xi y}\frac{\lvert\sigma\rvert}{\pi(\sigma^2+y^2)}dy=e^{-\lvert\sigma\rvert\lvert\xi\rvert}$。取 $\xi=m\log q$，并把 $y$ 平移 $\tau$，得 $\int q^{imy}d\mu_\rho(iy)=q^{im\tau-\lvert\sigma\rvert\lvert m\rvert}$。

- $\sigma>0$（$\lvert z\rvert>1$）：$m\ge0$ 时为 $q^{-m(\sigma-i\tau)}=q^{-m\bar\rho}=\bar z^{-m}$；$m<0$ 时为 $q^{m(\sigma+i\tau)}=z^m$。
- $\sigma<0$（$\lvert z\rvert<1$）：$m\ge0$ 时为 $q^{m(\sigma+i\tau)}=z^m$；$m<0$ 时为 $q^{-m\bar\rho}=\bar z^{-m}$。
- $\sigma=0$：为 $q^{m\rho}=z^m$。

三种情形都是 $h_m(z)$。$F$ 的情形由线性得到。$\square$

## 3. 命题 E 的证明

### 3.1 扇区

$U(a)$（$a\in C_{k,1}$）保持「$f$ 与 $\hat f$ 在 $\lvert x\rvert>\Lambda$ 时为零」，所以 $B_\Lambda$、$B_{\Lambda,0}$ 是 $C_{k,1}$-不变的。$E$ 把 $U(a)$ 换成 $\lvert a\rvert^{1/2}V(a)=V(a)$（(VIII.19)），所以 $S_\Lambda$、$Q'_{\Lambda,0}$ 与扇区分解交换。

在 $\chi_0\ne1$ 的扇区中，$f(a^{-1}x)=\chi_0(a)f(x)$ 推出 $f(0)=\chi_0(a)f(0)$ 与 $\int f=\chi_0(a)\int f$，从而 $f(0)=0$，$\int f=0$。所以 $\mathcal S(A)_{\chi_0}\subset\mathcal S(A)_0$，$B_{\Lambda,\chi_0}=B_{\Lambda,0,\chi_0}$。这里 $B_\Lambda\cap L^2(X)_{\chi_0}$ 由张成元的扇区投影 $P_{\chi_0}f=\int\overline{\chi_0(a)}U(a)f\,d_1a$ 张成，后者仍满足支撑条件。

### 3.2 带重数的零点条件

设 $f$ 是 $B_{\Lambda,0,\chi_0}$ 的张成元，$\xi=E(f)$。由 `C98-DELTA-POSTYPE` 的 note，$\xi$ 在 $C_k$ 上紧支撑；$\xi\in L^2(C_k)_{\chi_0}$，$a_n=\xi(t^n)$。令
$$\mathcal M(s):=\int_{C_k}\xi(x)\tilde\chi_0(x)\lvert x\rvert^{s-1/2}d^*x=\log q\sum_na_nq^{n(s-1/2)},$$
它是 $q^{-s}$ 的 Laurent 多项式，处处全纯，并有 $\mathcal M^{(j)}(s)=\log q\sum_na_n(n\log q)^jq^{n(s-1/2)}$。设 $s_0$ 是 $L(\tilde\chi_0,\cdot)$ 的 $m$ 阶零点，$z=q^{s_0-1/2}$。

(α) **$\operatorname{Re}s_0>0$。** 由附录 I 引理 3，在 $\operatorname{Re}s>0$ 上 $\mathcal M(s)=c\,L(\tilde\chi_0,s)\Delta'_s(f)$，$\Delta'_s(f)$ 全纯。由 Leibniz 公式，$\mathcal M^{(j)}(s_0)=0$（$j<m$），即 $\sum_nn^ja_nz^n=0$。这就是附录 I 的 (30)(31)（main.tex 第 4106–4124 行，那里写在定理 1 的证明中）。

(β) **$\operatorname{Re}s_0\le0$。** 由函数方程（`CLASSIC-FnFieldHeckeL`，$\varepsilon(\omega,s)$ 是不为零的整函数），$1-s_0$ 是 $L(\tilde\chi_0^{-1},\cdot)$ 的 $m$ 阶零点，且 $\operatorname{Re}(1-s_0)\ge1>0$。$\hat f\in\mathcal S(A)_0$（$f(0)=0$ 与 $\int f=0$ 在 Fourier 变换下互换）。对 $\hat f$ 与特征 $\tilde\chi_0^{-1}$ 用 (α)：
$$\int E(\hat f)(x)\,\tilde\chi_0^{-1}(x)\lvert x\rvert^{\frac12-s_0}(\log\lvert x\rvert)^jd^*x=0\qquad(j<m).$$
代入 $E(\hat f)(x)=E(f)(x^{-1})$（`C98-DELTA-POSTYPE` 的 note），令 $y=x^{-1}$，得 $\int\xi(y)\tilde\chi_0(y)\lvert y\rvert^{s_0-1/2}(-\log\lvert y\rvert)^jd^*y=0$，即同样的 $\sum_nn^ja_nz^n=0$。

条件只依赖 $z=q^{s_0-1/2}$，即只依赖 $s_0$ 模 $\frac{2\pi i}{\log q}\mathbb Z$。$E(B_{\Lambda,0})\subset S_\Lambda$ 给出 $\iota\xi\in S_N$。由线性与有限维，$\iota E(B_{\Lambda,0,\chi_0})\subset E_N(F_{\chi_0})$。

原文 (VIII.28) 只对 $\rho\in B/N^\perp$ 写出条件。全部零点都在开带 $0<\operatorname{Re}s<1$ 中，需要 $\operatorname{Re}s=1$ 上（经函数方程即 $\operatorname{Re}s=0$ 上）不为零。所引的次数定理只给出零点共 $2g-2+f$ 个（计重数），不给出这一点。(β) 使本文不需要它。

### 3.3 计数

- **$\#F_{\chi_0}=d$。** $\tilde\chi_0$ 是 $C_k$ 的酉特征，在 $\mathcal U$ 上等于 $\chi\ne1$，导子次数为 $f_{\chi_0}$。由 `CLASSIC-FnFieldHeckeL`，$L(\tilde\chi_0,s)=P(q^{-s})$，$P(0)=1$，$\deg P=d$。$s$ 模 $\frac{2\pi i}{\log q}\mathbb Z$ 的零点与 $P$ 的非零根一一对应，重数相同，计重数共 $d$ 个。
- **上界。** 由定理 D(i)，$2N+1\ge d$ 时这 $d$ 个条件线性无关，$\dim E_N(F_{\chi_0})=2N+1-d$。$E$ 等距，故 $\dim B_{\Lambda,\chi_0}\le2N+1-d$。
- **下界。** 固定 $\chi=\chi_0|_{\mathcal U}$。引理 1 的证明（`C98-L1-VIII`）给出纤维 $L^2(X)_\chi=\bigoplus_{\chi_0'|_{\mathcal U}=\chi}L^2(X)_{\chi_0'}$ 中的向量 $U(g)\xi_\chi$：它们属于 $B_\Lambda$ 且线性无关，其中 $g\in C_k/\mathcal U$，$q^{-N+d}\le\lvert g\rvert\le q^N$，共 $l(2N+1-d)$ 个。纤维中的 $l$ 个 $\chi_0'$ 导子相同，因为导子只依赖于在各 $R_v^*$ 上的限制，而 $R_v^*$ 的像含于 $\mathcal U$。所以它们的 $d$ 相同，各自满足上界 $2N+1-d$。$Q_\Lambda$ 与 $C_{k,1}$ 交换，$B_\Lambda\cap L^2(X)_\chi=\bigoplus B_{\Lambda,\chi_0'}$，维数 $\ge l(2N+1-d)$。所以每个 $\dim B_{\Lambda,\chi_0'}=2N+1-d$。这也正是 `C98-L3-VIII` 的 hyp 所写的下界。

于是 $N$ 充分大时 $\iota E(B_{\Lambda,0,\chi_0})=E_N(F_{\chi_0})$。$\square$

## 4. 定理 F 的证明

由 §0 与 §3.1，
$$\Delta_\Lambda(f)=\sum_{\chi_0}\mathrm{Tr}\bigl(\iota(S_{\Lambda,\chi_0}-Q'_{\Lambda,0,\chi_0})\iota^{-1}F_{\chi_0}(V)\bigr),$$
这是对 $F_{\chi_0}\not\equiv0$ 的有限个分歧 $\chi_0$ 求和。由命题 E，$N$ 充分大时 $\iota(S_{\Lambda,\chi_0}-Q'_{\Lambda,0,\chi_0})\iota^{-1}$ 就是定理 D 中 $F=F_{\chi_0}$ 的 $Q_N$。由定理 D(ii)，每一项趋于 $\sum_{z\in F_{\chi_0}}m_zH_{F_{\chi_0}}(z)$。由引理 4（$\rho=s-\frac12$，$z=q^\rho$），$H_{F_{\chi_0}}(z)=\int F_{\chi_0}(q^w)d\mu_\rho(w)=\int\hat f(\tilde\chi_0,w)d\mu_\rho(w)$。

零点的位置：$\operatorname{Re}s>1$ 时 Euler 积绝对收敛，不为零；$\operatorname{Re}s<0$ 时由函数方程化为 $L(\tilde\chi_0^{-1},1-s)$，同样不为零。所以 $0\le\operatorname{Re}s\le1$，即 $\lvert\operatorname{Re}\rho\rvert\le\frac12$。$\square$

在 (b)（全部零点在 $\operatorname{Re}s=\frac12$ 上）之下，$d\mu_\rho=\delta_\rho$，公式退化为显式公式的零点和。这是 `C98-T5` 的 (b)$\Rightarrow$(a) 方向所用的形式（`B-EQUIV-IS-WEIL-RH` 的 (ii)）。

## 5. 定理 G 的证明

**左端。** 在 $L^2(X)_{\chi_0}$ 上 $U(a)=\chi_0(a)$（$a\in C_{k,1}$），所以 $U(h)=\hat h(\chi_0)$。$h$ 在 $C_{k,1}$ 的某个开子群下不变，而 $C_{k,1}$ 紧，所以 $\hat h$ 有限支撑。于是 $Q_\Lambda U(h)=\sum_{\chi_0}\hat h(\chi_0)Q_\Lambda P_{\chi_0}$ 有限秩，迹为 $\sum\hat h(\chi_0)\dim B_{\Lambda,\chi_0}$。由命题 E，$N$ 充分大时这等于 $\sum\hat h(\chi_0)(2N+1-d_{\chi_0})$。

**右端。** 令 $h_{\chi_0}:=(\log q)^{-1}\overline{\chi_0}\cdot\mathbf 1_{C_{k,1}}$，则 $U(h_{\chi_0})=P_{\chi_0}$，且 $h=\sum\hat h(\chi_0)h_{\chi_0}$。(VIII.16) 的两边都对 $h$ 线性，所以只需对每个分歧的 $\chi_0$ 证明
$$2h_{\chi_0}(1)\log'\Lambda=2N+1,\qquad\sum_v\int'_{k_v^*}\frac{h_{\chi_0}(u^{-1})}{\lvert1-u\rvert}d^*u=-d_{\chi_0}.$$
第一式由 $2\log'\Lambda=(2N+1)\log q$ 得到。

对第二式，取有限位集 $S$，使它满足以下条件：
- 含 $S_0$（$\alpha$ 分歧的位）；
- 含各 $\hat h(\chi_0)\ne0$ 的 $\chi_0$ 分歧的位；
- 满足 §VIII 在 (VIII.5) 之前所设的两条：$\mathrm{mod}(C_S)=q^{\mathbb Z}$，以及「$D\times\prod_{v\notin S}R_v^*$ 是 $k^*$ 在 $J_k$ 上的基本区域」，后者等价于 $S$-整数环的类群平凡。

这两条在扩大 $S$ 时保持。

对 $u\in k_v^*$（看作 $v$ 处为 $u$、其余处为 $1$ 的 idele 的类），$\lvert u\rvert=1$ 当且仅当 $u\in R_v^*$，此时它的类属于 $\mathcal U$。所以 $h_{\chi_0}(u^{-1})=(\log q)^{-1}\chi_v(u)\mathbf 1_{R_v^*}(u)$，$\chi_v$ 是 $\chi=\chi_0|_{\mathcal U}$ 在 $R_v^*$ 的像上的限制。

- **$v\in S$。** Con98 的 $h_\chi=\lambda\bar\chi\mathbf 1_{\mathcal U_S}$，$\lambda=l/\log q$（(VIII.7)）。在 $k_v^*$ 上 $h_\chi(u^{-1})=\lambda\chi_v(u)\mathbf 1_{R_v^*}(u)=l\cdot h_{\chi_0}(u^{-1})$。主值 $\int'_{k_v^*}$ 是作用在 $k_v^*$ 上的函数 $u\mapsto F(u^{-1})$ 的线性泛函（由 $\alpha_v$ 定出，`C98-T3`），所以各 $v$ 项也相差因子 $l$。由 (VIII.8)（`C98-T4`）、(VIII.9) 与 (VIII.12)（`C98-L1-VIII`）：
  $$(2N+1)l+\sum_{v\in S}\int'_{k_v^*}\frac{h_\chi(u^{-1})}{\lvert1-u\rvert}d^*u+o(1)=(2N+1)l-fl+(2-2g)l.$$
  左端的和与 $\Lambda$ 无关，所以它等于 $(2-2g-f)l$。于是 $\sum_{v\in S}$ 的 $h_{\chi_0}$ 项之和为 $2-2g-f=-d_{\chi_0}$。
- **$v\notin S$。** $\chi_v=1$，$h_{\chi_0}(u^{-1})=(\log q)^{-1}\mathbf 1_{R_v^*}(u)$。取 $S'=S\cup\{v\}$ 与 $l'=[C_{S',1}:\mathcal U_{S'}]$；$\chi$ 在 $v$ 处不分歧，导子不变。对 $w\in S$，在 $k_w^*$ 上 $h^{S'}_\chi=(l'/l)h^S_\chi$，所以由上一款，$\sum_{w\in S}\int'h^{S'}_\chi=(2-2g-f)l'$。而 (VIII.12) 对 $S'$ 给出 $\sum_{w\in S'}\int'h^{S'}_\chi=(2-2g-f)l'$。所以 $v$ 项 $(l'/\log q)\int'_{k_v^*}\mathbf 1_{R_v^*}(u)\lvert1-u\rvert^{-1}d^*u=0$，$h_{\chi_0}$ 的 $v$ 项也为零。

合起来，右端等于 $\sum\hat h(\chi_0)(2N+1-d_{\chi_0})$，与左端相同。$\square$

这里的 (VIII.8)、(VIII.12) 都作为标量核和式使用；未调用原始截断乘积的普通算子迹类。整个证明用到四样东西：命题 E 的维数（下界取自引理 1 的证明，上界来自零点条件与次数）、$S$-局部迹公式，以及 (VIII.10)–(VIII.12) 的局部主值（经 `C98-L1-VIII`）。其中没有一处涉及零点的位置。这与 Con98 在定理 5 之前的断言一致（第 2508 行）。也与 `B-GRADED-REDUCTION` 的命题 B 一致：发散项 $2h(1)\log'\Lambda$ 全在度零纤维上，这里它分摊到各扇区，每个扇区贡献 $(2N+1)\hat h(\chi_0)$。
