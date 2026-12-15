# 相容复结构与有限负惯性指数

本稿保留一般向量空间上的代数证明。后半原记号中的 $H^1$ 仅作带实结构、配对与作用的向量空间占位；实际算术 $H^1$ 的实结构、非退化反对称配对、逐零点向量和连续分块均未在此构造。



## 相容正复结构与限制辛群

### 1. 记号

$(V,\omega)$ 记实辛向量空间。$Sp(V,\omega)$ 记其辛群。称 $J\in\mathrm{End}(V)$ 为**相容复结构**，若

$$J^2=-\mathrm{id},\qquad \omega(Jx,Jy)=\omega(x,y);$$

称之为**正**的，若 $g_J(x,y):=\omega(x,Jy)$ 正定。记 $\mathfrak S(V,\omega)$ 为全体相容正复结构之集（有限维时即 Siegel 空间）。

$\mathbb P^1=\mathbb P^1(\mathbb C)$；$c(z)=\bar z$（**分裂实结构**）；$\sigma(z)=-1/\bar z$（**twistor 实结构**，`CCTw26-T5.1`）；$\mathbb D=\{|z|<1\}$，$\mathbb D^-=\{|z|>1\}$。

$\mathbb N^\times_{\mathrm{odd}}$ 记奇正整数的乘法幺半群，$\mathrm{Fr}_n$ 按 `CCTw26-P7.5`。

算子侧：$S=-i(x\partial_x+\tfrac12)$（标度生成元），$N_H$（完整 Hermite 指标），$a,a^*$（升降算子），$\varpi$（$\widetilde{SL_2}(\mathbb R)$ 的 metaplectic 表示）。

---

### 2. 第一项交付：把权 1 极化写成相容复结构

以下约定 $g_J(x,y)=Q(x,Jy)$ 与 $H^{1,0}=\ker(J-i)$，故 Hodge 正性写成 $iQ(v,\bar v)<0$。这是旧稿已登记的符号更正。

> **定理 1** `THM`（初等，完整证明）。设 $H_{\mathbb R}$ 是实向量空间，$H_{\mathbb C}=H_{\mathbb R}\otimes\mathbb C$，$Q$ 是 $H_{\mathbb R}$ 上的非退化**反对称**双线性形式。下列两组资料一一对应：
>
> **(A)** 权 $1$ 的实 Hodge 结构 $H_{\mathbb C}=H^{1,0}\oplus H^{0,1}$（$\overline{H^{1,0}}=H^{0,1}$）连同以 $Q$ 为极化形式的 Hodge–Riemann 双线性关系
> $$\text{(HR1)}\quad Q(H^{1,0},H^{1,0})=0,\qquad\qquad \text{(HR2)}\quad i\,Q(v,\bar v)<0\ \ (0\ne v\in H^{1,0});$$
>
> **(B)** 相容正复结构 $J\in\mathfrak S(H_{\mathbb R},Q)$。
>
> 对应由 **Weil 算子**给出：$J:=i$ 于 $H^{1,0}$、$-i$ 于 $H^{0,1}$；逆向由 $H^{1,0}:=\ker(J-i)\subset H_{\mathbb C}$ 给出。

**证明.** $(A)\Rightarrow(B)$：$J$ 由分解定义，显然 $J^2=-1$ 且 $J$ 与共轭交换（因为 $\overline{H^{1,0}}=H^{0,1}$），故 $J$ 是实算子。

*相容性*：取 $x,y\in H_{\mathbb R}$，写 $x=v+\bar v$、$y=w+\bar w$（$v,w\in H^{1,0}$）。则 $Jx=iv-i\bar v$、$Jy=iw-i\bar w$，故

$$Q(Jx,Jy)=Q(iv-i\bar v,\,iw-i\bar w)=-Q(v,w)+Q(v,\bar w)+Q(\bar v,w)-Q(\bar v,\bar w).$$

由 (HR1)，$Q(v,w)=0$；对其取共轭（$Q$ 实）得 $Q(\bar v,\bar w)=0$。于是 $Q(Jx,Jy)=Q(v,\bar w)+Q(\bar v,w)=Q(x,y)$，最后一步同样用了 (HR1) 消去 $Q(v,w)$ 与 $Q(\bar v,\bar w)$。✓

*正性*：$g_J(x,x)=Q(x,Jx)=Q(v+\bar v,\,iv-i\bar v)=-iQ(v,\bar v)+iQ(\bar v,v)=-2i\,Q(v,\bar v)=-2\bigl(iQ(v,\bar v)\bigr)$。

逐项算：$Q(v,\bar v)$ 与 $Q(\bar v,v)=-Q(v,\bar v)$，故 $g_J(x,x)=-iQ(v,\bar v)-iQ(v,\bar v)=-2i\,Q(v,\bar v)$。由 (HR2)，$iQ(v,\bar v)<0$，即 $Q(v,\bar v)\in i\mathbb R_{>0}$，故 $-2iQ(v,\bar v)>0$。✓ 且 $x=0\iff v=0$，故正定。

$(B)\Rightarrow(A)$：置 $H^{1,0}=\ker(J-i)$。由 $J$ 实得 $\overline{H^{1,0}}=\ker(J+i)=H^{0,1}$ 且 $H_{\mathbb C}=H^{1,0}\oplus H^{0,1}$（$J$ 可对角化，特征值 $\pm i$）。(HR1)：对 $v,w\in H^{1,0}$，由相容性 $Q(v,w)=Q(Jv,Jw)=Q(iv,iw)=-Q(v,w)$，故 $Q(v,w)=0$。(HR2)：由上一段的计算逆推，$iQ(v,\bar v)=-\tfrac12 g_J(v+\bar v,v+\bar v)<0$。∎

> **推论 1.1** `THM`。**若 $Q$ 是对称的，则不存在相容正复结构。**
>
> **证明.** 设 $J^2=-1$ 且 $Q(J\cdot,J\cdot)=Q$，$Q$ 对称。则
> $$Q(x,Jx)=Q(Jx,x)=Q(J^2x,Jx)=-Q(x,Jx),$$
> 第一步用对称性，第二步用相容性（把 $(x,Jx)$ 换成 $(Jx,J^2x)$），故 $Q(x,Jx)\equiv0$，正定性不可能。∎


> **命题 2** `THM`（初等；数值已复核）。$(V,\omega)=(\mathbb R^2,\omega_0)$ 时，映射
> $$J=\begin{pmatrix}a&b\\c&-a\end{pmatrix}\ \longmapsto\ z(J):=\frac{a+i}{c}$$
> 是 $\mathfrak S(\mathbb R^2,\omega_0)$ 到上半平面 $\mathfrak H_1$ 的双射，且把 $SL_2(\mathbb R)$ 的共轭作用变成 Möbius 作用。

**证明.** $J^2=(a^2+bc)\mathrm{id}$，故 $J^2=-1\iff a^2+bc=-1$；此时 $\det J=-a^2-bc=1$，而 $\omega_0(Jx,Jy)=\det(J)\,\omega_0(x,y)$，故相容性**自动**。正性：取 $e_1=(1,0)$ 得 $\omega_0(e_1,Je_1)=c$，取 $e_2=(0,1)$ 得 $-b$；由 $bc=-1-a^2<0$ 二者同号，故正性 $\iff c>0$。而 $J\binom z1=i\binom z1$ 给 $az+b=iz,\ cz-a=i$，解得 $z=(a+i)/c$，$\Im z=1/c>0$。逆映射由 $c=1/\Im z$、$a=\Re z/\Im z$、$b=(-1-a^2)/c$ 给出。共轭 ↔ Möbius 是直接计算。∎



---

### 3. 无穷维化：受限辛群、Shale 判据、metaplectic 覆叠

C4c 的第二句话是「指出受限辛群与 metaplectic 覆叠」。精确内容如下（标准理论，本文按标准形式使用）。

设 $(H,Q)$ 是实辛空间，$J_0\in\mathfrak S(H,Q)$ 使 $g_0=Q(\cdot,J_0\cdot)$ 完备（故 $H$ 是实 Hilbert 空间，$(H,J_0)$ 是复 Hilbert 空间）。对实线性有界 $A$ 作**复线性／反线性分解**

$$A=A_++A_-,\qquad A_+=\tfrac12(A-J_0AJ_0),\quad A_-=\tfrac12(A+J_0AJ_0),$$

$A_+$ 与 $J_0$ 交换，$A_-$ 反交换。

**定义**（Shale）。$Sp_{\mathrm{res}}(H,Q;J_0):=\{A\in Sp(H,Q):A_-\in\mathcal L^2\}$（Hilbert–Schmidt）。

> **定理 2**（Shale；文献，`THM`，未复证）。$A\in Sp(H,Q)$ 诱导的 Bogoliubov 自同构在 Fock 空间 $\mathcal F(H,J_0)$ 上**可幺正实现**当且仅当 $A\in Sp_{\mathrm{res}}$。实现算子构成 $Sp_{\mathrm{res}}$ 的一个中心扩张 $Mp_{\mathrm{res}}$（**metaplectic 覆叠**）。
>
> **受限 Siegel 圆盘** $\mathfrak S_{\mathrm{res}}:=\{J\in\mathfrak S(H,Q):J-J_0\in\mathcal L^2\}$；$Sp_{\mathrm{res}}$ 在其上传递，稳定子为 $U(H,J_0)$。

本文只用到定理 2 的一条初等推论：

> **引理 3** `THM`（初等）。设 $A\in Sp(H,Q)$，$t:=\|A_-\|_{\mathrm{op}}$。则 $\|A_+\|_{\mathrm{op}}=\sqrt{1+t^2}$，从而
> $$\|A\|_{\mathrm{op}}\le\sqrt{1+t^2}+t=e^{\operatorname{arcsinh}t},\qquad\text{即}\qquad \|A_-\|_{\mathrm{op}}\ \ge\ \sinh\bigl(\log\varrho(A)\bigr),$$
> 其中 $\varrho(A)$ 是谱半径。

**证明.** 在 $(H,J_0)$ 上把 $A$ 写成 Bogoliubov 形式 $\binom{\alpha\ \ \beta}{\bar\beta\ \ \bar\alpha}$（$\alpha\leftrightarrow A_+$，$\beta\leftrightarrow A_-$）。辛条件给出 $\alpha\alpha^*-\beta\beta^*=1$，故 $\|\alpha\|^2=\|\alpha\alpha^*\|=1+\|\beta\beta^*\|=1+\|\beta\|^2$。再由 $\|A\|\le\|\alpha\|+\|\beta\|$ 与 $\varrho(A)\le\|A\|$，取 $\log$ 即得。∎

> ★ **注意引理 3 的方向**：它把 $A_-$ 的大小由**特征值模长**从下界住，而不是由奇异值。§6 的一次数值实验（见下）显示：**用奇异值（辛奇异值）来猜这个下界是错的**——$A=R_\theta\cdot\mathrm{diag}(e^r,e^{-r})$ 的辛奇异值是 $e^{\pm r}$，但当 $|\cos\theta\cosh r|<1$ 时 $A$ 是椭圆型的、特征值在单位圆上，此时 $\min_J\|A_-\|_{HS}=0$。**判据是特征值模长，不是奇异值。** 这一点在写下 §6 之前踩过一次，记在此处以免重蹈。

---


## 迷向子空间、Jordan 链头与块号差

### 1. 记号

- $\kappa$ 是复向量空间 $V$ 上的反线性对合，$V_{\mathbb R}:=V^\kappa$，$V=V_{\mathbb R}\oplus iV_{\mathbb R}$。
- **Hermite 型** $h$ 对第一变元线性、对第二变元反线性，$h(y,x)=\overline{h(x,y)}$。子空间 $L$ **迷向**，若 $h|_{L\times L}=0$。根 $\operatorname{rad}h:=\{x:h(x,\cdot)=0\}$，根为零即**非退化**。**负惯性指数** $\nu(h):=\sup\{\dim N:N\text{ 是 }h\text{-负定的有限维子空间}\}\in\{0,1,\dots,\infty\}$，正惯性指数 $\pi(h):=\nu(-h)$。实对称型同样定义。不假设拓扑、完备性或维数有限。
- 线性算子 $T$：$R_\lambda(T):=\bigcup_k\ker(T-\lambda)^k$（广义本征空间），$D_\lambda(T):=\ker(T-\lambda)\cap\operatorname{Im}(T-\lambda)$。$x_1\in D_\lambda(T)\setminus0$ 恰是非平凡 Jordan 链 $(T-\lambda)x_2=x_1$、$(T-\lambda)x_1=0$ 的链头；有限维时 $\dim D_\lambda(T)$ 是 $\lambda$ 处大小 $\ge2$ 的 Jordan 块的个数。
- **相容结构**：$\kappa$-不变子空间 $V\subseteq H^1$ 上的线性算子 $J$ 称为相容的，若 $J\kappa=\kappa J$、$J^2=-1$、$Q(Jx,Jy)=Q(x,y)$。$g_J(x,y):=Q(x,Jy)$（$x,y\in V_{\mathbb R}$），$s_J$ 是 $g_J$ 的对称部分，$h_J(x,y):=s_J^{\mathbb C}(x,\kappa y)$ 是它的 Hermite 延拓（$s_J^{\mathbb C}$ 为复双线性延拓）。$Q$ 反对称时 $g_J$ 本身对称（§5 步骤 1），$h_J(x,y)=Q(x,J\kappa y)$。$g_J$ 的「负惯性指数」与「非退化」都指 $s_J$ 的。
- $\widetilde\vartheta(u):=u^{1/2}\vartheta(u)$。由 H2，$Q(\widetilde\vartheta(u)x,\widetilde\vartheta(u)y)=Q(x,y)$。记 $\sigma_\rho:=\tfrac12-\rho$；H4 的 $v_\rho$ 满足 $\widetilde\vartheta(u)v_\rho=u^{\sigma_\rho}v_\rho$。$\rho$ **线外**指 $\operatorname{Re}\sigma_\rho\ne0$，**线上**指 $\sigma_\rho\in i\mathbb R$。

---

### 2. 引理 A（`B-INDEF-NEUTRAL-BOUND`）

> **引理 A** `THM`。设 $V$ 是复向量空间。
>
> **(0) 复化。** 若 $s$ 是 $V_{\mathbb R}$ 上的非退化实对称型，则 $h(x,y):=s^{\mathbb C}(x,\kappa y)$ 是 $V$ 上的非退化 Hermite 型，且 $\nu(h)=\nu(s)$。
>
> **(1) 迷向子空间。** 若 $h$ 非退化、$\nu(h)=\nu<\infty$，则 $h$ 的每个迷向子空间至多 $\nu$ 维；若还有 $\pi(h)<\infty$，它也至多 $\pi(h)$ 维。并且对任一 $\nu$ 维负定子空间 $N$，$V=N\oplus N^{\perp}$ 且 $h|_{N^\perp}$ 正定。
>
> **(2) 保型算子。** 设线性算子 $T:V\to V$ 满足 $h(Tx,Ty)=h(x,y)$（这一步不需要非退化）。
> (a) 若 $\lambda\bar\mu\ne1$，则 $h(R_\lambda(T),R_\mu(T))=0$。
> (a′) 双线性型 $b$ 满足 $b(Tx,Ty)=b(x,y)$ 时，若 $\lambda\mu\ne1$，则 $b(R_\lambda(T),R_\mu(T))=0$。
> (b) 若 $|\lambda|=1$，则 $h(D_\lambda(T),\ker(T-\lambda))=0$。
> (c) $N_>:=\bigoplus_{|\lambda|>1}R_\lambda(T)\oplus\bigoplus_{|\lambda|=1}D_\lambda(T)$ 与 $N_<$（把 $|\lambda|>1$ 换成 $|\lambda|<1$）是迷向的直和。所以当 $h$ 非退化、$\nu(h)=\nu<\infty$ 时
> $$\sum_{|\lambda|>1}\dim R_\lambda(T)+\sum_{|\lambda|=1}\dim D_\lambda(T)\le\nu,\qquad\sum_{|\lambda|<1}\dim R_\lambda(T)+\sum_{|\lambda|=1}\dim D_\lambda(T)\le\nu .$$
>
> **(3) 精化。** 设 $|\lambda|=1$，$W\subseteq R_\lambda(T)$ 是有限维 $T$-不变子空间，$T|_W$ 的 Jordan 块大小为 $k_1,\dots,k_r$。则 $W$ 中有 $\sum_i\lfloor k_i/2\rfloor$ 维的迷向子空间 $U_W$，它与一切 $R_\mu(T)$（$|\mu|\ne1$）正交；于是 $h$ 非退化、$\nu(h)=\nu<\infty$ 时 $\sum_i\lfloor k_i/2\rfloor+\sum_{|\mu|>1}\dim R_\mu(T)\le\nu$。

**证明.** **(1)** 取 $\dim N=\nu$ 的负定子空间 $N$（$\nu$ 有限，上确界可达）。$h|_N$ 定号，故非退化，有限维线性代数给出 $V=N\oplus N^\perp$：对 $x\in V$，$n\mapsto h(x,n)$ 是 $N$ 上的反线性泛函，由 $h|_N$ 的非退化有唯一 $n_x\in N$ 使 $h(x-n_x,\cdot)|_N=0$。若 $w\in N^\perp$ 且 $h(w,w)<0$，则 $N\oplus\mathbb Cw$ 负定（$h(n+cw,n+cw)=h(n,n)+|c|^2h(w,w)$），与 $\dim N=\nu$ 的极大性矛盾；故 $h|_{N^\perp}\ge0$。若 $w\in N^\perp$ 且 $h(w,w)=0$，Cauchy–Schwarz 给出 $|h(w,w')|^2\le h(w,w)h(w',w')=0$（$w'\in N^\perp$），又 $h(w,N)=0$，故 $w\in\operatorname{rad}h=0$；所以 $h|_{N^\perp}$ 正定。设 $L$ 迷向，$p:L\to N$ 是沿 $N^\perp$ 的投影。若 $x\in L$ 且 $p(x)=0$，则 $x\in N^\perp$、$h(x,x)=0$，故 $x=0$；$p$ 单，$\dim L\le\nu$（$L$ 无穷维时，它的每个有限维子空间都迷向，同样得出 $\dim L\le\nu$）。对 $-h$ 用同一论证得 $\dim L\le\pi(h)$。

**(0)** 对 $x=a+ib$、$y=c+id$（$a,b,c,d\in V_{\mathbb R}$），$h(x,y)=s(a,c)+s(b,d)+i\bigl(s(b,c)-s(a,d)\bigr)$，由 $s$ 对称得 $h(y,x)=\overline{h(x,y)}$。若 $h(x,\cdot)=0$，取 $y=c\in V_{\mathbb R}$ 得 $s(a,c)=s(b,c)=0$ 对一切 $c$，故 $a=b=0$。若 $\nu(s)=\infty$，任意维数的 $s$-负定 $N_{\mathbb R}$ 给出 $h$-负定的 $N_{\mathbb R}\otimes\mathbb C$（$h(a+ib,a+ib)=s(a,a)+s(b,b)$），故 $\nu(h)=\infty$。若 $\nu(s)=\nu<\infty$，(1) 的论证对实对称型逐字成立：$V_{\mathbb R}=N_{\mathbb R}\oplus N_{\mathbb R}^\perp$，$s|_{N_{\mathbb R}^\perp}$ 正定；复化后 $V=N\oplus N'$ $h$-正交，$h|_N$ 负定、$h|_{N'}$ 正定（同一公式）。任一 $h$-负定子空间沿 $N'$ 投到 $N$ 是单的（核里的向量 $h$ 值 $\ge0$），故 $\nu(h)=\dim N=\nu$。

**(2)(a)** 对 $a+b$ 归纳：设 $x\in\ker(T-\lambda)^a$、$y\in\ker(T-\mu)^b$，$a=0$ 或 $b=0$ 时 $x=0$ 或 $y=0$。写 $Tx=\lambda x+x'$、$Ty=\mu y+y'$，$x'\in\ker(T-\lambda)^{a-1}$、$y'\in\ker(T-\mu)^{b-1}$。则
$$h(x,y)=h(Tx,Ty)=\lambda\bar\mu\,h(x,y)+\lambda\,h(x,y')+\bar\mu\,h(x',y)+h(x',y'),$$
后三项按归纳假设为零，故 $(1-\lambda\bar\mu)h(x,y)=0$。**(a′)** 同一计算，$\bar\mu$ 换成 $\mu$。
**(b)** 设 $x_1=(T-\lambda)x_2$、$(T-\lambda)x_1=0$、$(T-\lambda)y=0$。则 $h(x_2,y)=h(Tx_2,Ty)=h(\lambda x_2+x_1,\lambda y)=|\lambda|^2h(x_2,y)+\bar\lambda h(x_1,y)$，由 $|\lambda|=1$ 得 $\bar\lambda h(x_1,y)=0$，即 $h(x_1,y)=0$。
**(c)** 不同特征值的广义本征空间线性无关，$D_\lambda(T)\subseteq R_\lambda(T)$，故和是直和。迷向：$|\lambda|,|\mu|>1$ 时 $|\lambda\bar\mu|>1$，由 (a)；$|\lambda|>1=|\mu|$ 时同样；$|\lambda|=|\mu|=1$、$\lambda\ne\mu$ 时 $\lambda\bar\mu\ne1$，由 (a)；$\lambda=\mu$ 时由 (b)（$D_\lambda\subseteq\ker(T-\lambda)$）。不等式由 (1)。$N_<$ 同理。

**(3)** 令 $S:=\lambda^{-1}T|_W$，它幺幂且保持 $h|_W$（$|\lambda|=1$）。$L:=\log S=\sum_{n\ge1}(-1)^{n+1}(S-1)^n/n$ 是有限和，幂零；$S^n=\exp(nL)$ 对一切 $n\in\mathbb Z$ 成立。$n\mapsto h(\exp(nL)x,\exp(nL)y)=\sum_{j,l}\tfrac{n^{j+l}}{j!\,l!}h(L^jx,L^ly)$ 是多项式，在 $\mathbb Z$ 上取常值，故是常数，其一次项给出 $h(Lx,y)+h(x,Ly)=0$，从而 $h(L^ax,L^by)=(-1)^bh(L^{a+b}x,y)=(-1)^ah(x,L^{a+b}y)$。$L=(S-1)\cdot(\text{与 }S\text{ 交换的可逆元})$，所以 $L$ 与 $T|_W-\lambda$ 的 Jordan 块大小相同。取 $L$ 的 Jordan 分解 $W=\bigoplus_iB_i$（$B_i$ 循环、$\dim B_i=k_i$），令 $a_i:=\lceil k_i/2\rceil$、$U_W:=\bigoplus_iL^{a_i}B_i$，$\dim L^{a_i}B_i=k_i-a_i=\lfloor k_i/2\rfloor$。对 $x\in B_i$、$y\in B_j$：若 $k_i\le k_j$，则 $a_i+a_j\ge2a_i\ge k_i$，$L^{a_i+a_j}x=0$；否则 $a_i+a_j\ge2a_j\ge k_j$，$L^{a_i+a_j}y=0$。两种情形都有 $h(L^{a_i}x,L^{a_j}y)=0$，故 $U_W$ 迷向。$U_W\subseteq R_\lambda(T)$，由 (a) 与 $R_\mu(T)$（$|\mu|\ne1$）正交，于是 $U_W\oplus\bigoplus_{|\mu|>1}R_\mu(T)$ 迷向，用 (1)。∎

> **注.** $\nu=0$ 时 (1) 与 (2) 就是 `B-POLARIZATION-RH` 定理 5 证明的 (iii)（定号的等距没有模长 $\ne1$ 的特征值）与半单性一步。数值：§9 的 $U(4,2)$ 例子取到等号 $1+1=2$，界是紧的。

---

### 3. 引理 B（`B-INDEF-BLOCK-SIGNATURE`）

**设定.** $B$ 是有限维复向量空间，带反线性对合 $\kappa$；$\widetilde\vartheta(u)=\exp((\log u)X)$（$u>0$），$X\kappa=\kappa X$；$Q$ 是 $B$ 上非退化、反对称、$\kappa$-实（$Q(\kappa x,\kappa y)=\overline{Q(x,y)}$）、$\widetilde\vartheta$-不变的双线性型。$R_a:=R_a(X)$。称线性算子 $J$ **可容许**，若 $J\kappa=\kappa J$、$J^2=-1$、$Q(J\cdot,J\cdot)=Q$，且 $J$ 与一切 $\widetilde\vartheta(u)$ 交换。$h_J(x,y):=Q(x,J\kappa y)$。

> **引理 B** `THM`。
>
> **(1) 一般事实。** $\kappa R_a=R_{\bar a}$；$Q(R_a,R_b)=0$ 除非 $a+b=0$；可容许的 $J$ 保持每个 $R_a$；$h_J$ 是非退化、$\widetilde\vartheta$-不变的 Hermite 型，是 $g_J=Q(\cdot,J\cdot)$（在 $B^\kappa$ 上对称）的 Hermite 延拓；$h_J(R_a,R_b)=0$ 除非 $a+\bar b=0$。
>
> **(2) 线外块。** 若 $\operatorname{spec}X=\{\sigma,\bar\sigma,-\sigma,-\bar\sigma\}$，$\operatorname{Re}\sigma\ne0\ne\operatorname{Im}\sigma$：四个 $R_a$ 同维，记为 $m$；可容许的 $J$ 存在（例：$J=\varepsilon i$ 于 $R_\sigma\oplus R_{-\bar\sigma}$、$-\varepsilon i$ 于 $R_{-\sigma}\oplus R_{\bar\sigma}$，$\varepsilon=\pm1$）；每个可容许的 $J$ 都使 $h_J$ 的号差为 $(2m,2m)$，且 $R_\sigma\oplus R_{\bar\sigma}$ 是 $h_J$-迷向的。$X$ 是否半单不影响结论。
>
> **(3) 线上半单块.** 若 $\operatorname{spec}X=\{\sigma,-\sigma\}$，$\sigma\in i\mathbb R\setminus0$（于是 $-\sigma=\bar\sigma$），且 $X$ 半单：$H_0(x,y):=iQ(x,\kappa y)$ 是 $E_\sigma:=R_\sigma$ 上的非退化 Hermite 型；可容许的 $J$ 与 $E_\sigma$ 的 $H_0$-正交分解 $E_\sigma=E^+\oplus E^-$ 一一对应（$J=i$ 于 $E^+$、$-i$ 于 $E^-$，在 $E_{\bar\sigma}=\kappa E_\sigma$ 上由 $J\kappa=\kappa J$ 决定），并且 $h_J|_{E_\sigma}=(-H_0|_{E^+})\oplus H_0|_{E^-}$，$h_J|_{E_{\bar\sigma}}$ 与之共轭、与 $E_\sigma$ 正交，所以 $\nu(h_J)=2\bigl[\nu(-H_0|_{E^+})+\nu(H_0|_{E^-})\bigr]$。取 $E^+$ 为 $H_0$ 的极大负定子空间即得 $h_J$ 正定。$m=\dim E_\sigma=1$ 时恰有两个可容许的 $J$（$\pm i$ 于 $E_\sigma$），给出相反符号的定号 $h_J$。
>
> **(4) 线上一般块.** 若 $\operatorname{spec}X=\{\sigma,-\sigma\}$，$\sigma\in i\mathbb R\setminus0$：$J=\varepsilon i$ 于 $R_\sigma$、$-\varepsilon i$ 于 $R_{\bar\sigma}$ 可容许，$h_J|_{R_\sigma}=-\varepsilon H_0$，$\nu(h_J)\le\dim B<\infty$。若 $R_\sigma$ 对 $X$ 循环（单个 Jordan 块，大小 $k$），则可容许的 $J$ 只有这两个，$\nu(h_J)\in\{2\lfloor k/2\rfloor,2\lceil k/2\rceil\}$，两种符号各给一个值（$k$ 为偶数时两值相同）；$k\ge2$ 时没有可容许的 $J$ 使 $h_J$ 正定。
>
> **(5) 实的线外块.** 若 $\operatorname{spec}X=\{\sigma,-\sigma\}$，$\sigma\in\mathbb R\setminus0$：$h_J$（若可容许的 $J$ 存在）的号差为 $(m,m)$，$m=\dim R_\sigma$；$m$ 为奇数时可容许的 $J$ 不存在。

**证明.** **(1)** $\kappa(X-a)^k=(X-\bar a)^k\kappa$，故 $\kappa R_a=R_{\bar a}$。$R_a\subseteq R_{u^a}(\widetilde\vartheta(u))$。若 $a+b\ne0$，取 $u>0$ 使 $u^{a+b}\ne1$（$\operatorname{Re}(a+b)\ne0$ 时任一 $u\ne1$；$a+b=it$、$t\ne0$ 时取 $\log u=\pi/|t|$），由引理 A(2)(a′) 得 $Q(R_a,R_b)=0$。$J$ 与一切 $\widetilde\vartheta(u)$ 交换，故与 $X=\tfrac{d}{dt}\widetilde\vartheta(e^t)|_{t=0}$ 交换，保持 $R_a$。$h_J$ 是 Hermite 型：
$$\overline{h_J(x,y)}=Q(\kappa x,\kappa J\kappa y)=Q(\kappa x,Jy)=-Q(Jy,\kappa x)=-Q(J^2y,J\kappa x)=Q(y,J\kappa x)=h_J(y,x),$$
依次用 $\kappa$-实、$J\kappa=\kappa J$、反对称、相容。在 $B^\kappa$ 上 $h_J(x,y)=Q(x,Jy)=g_J(x,y)$，同一计算给出 $g_J$ 对称。$Q$ 非退化、$J$ 与 $\kappa$ 双射，故 $h_J$ 非退化。$\widetilde\vartheta$-不变：$h_J(\widetilde\vartheta x,\widetilde\vartheta y)=Q(\widetilde\vartheta x,\widetilde\vartheta J\kappa y)=h_J(x,y)$（$J$、$\kappa$ 与 $\widetilde\vartheta$ 交换，$\log u$ 为实数）。最后一句由引理 A(2)(a)：$u^a\overline{u^b}=u^{a+\bar b}$，$a+\bar b\ne0$ 时取 $u$ 使之 $\ne1$。

**(2)** 四个指数两两不同（$\operatorname{Im}\sigma\ne0$、$\sigma\ne0$、$\operatorname{Re}\sigma\ne0$）。由 (1)，$Q$ 把 $R_\sigma$ 只与 $R_{-\sigma}$ 配对，$B=\bigoplus R_a$ 与 $Q$ 的非退化给出 $Q|_{R_\sigma\times R_{-\sigma}}$ 非退化，$\dim R_\sigma=\dim R_{-\sigma}$；$\kappa$ 给出 $\dim R_\sigma=\dim R_{\bar\sigma}$；故四者都是 $m$。$R_\sigma\oplus R_{\bar\sigma}$ 中 $a,b\in\{\sigma,\bar\sigma\}$ 时 $a+\bar b\in\{2\operatorname{Re}\sigma,2\sigma,2\bar\sigma\}$，都 $\ne0$，由 (1) 它 $h_J$-迷向，维数 $2m$。$h_J$ 在 $4m$ 维空间上非退化，引理 A(1) 给出 $\nu(h_J)\ge2m$、$\pi(h_J)\ge2m$，故号差恰为 $(2m,2m)$。例中的 $J$：在每个 $R_a$ 上是数乘，与 $\widetilde\vartheta$ 交换，$J^2=-1$；$Q$ 只配对 $R_\sigma$ 与 $R_{-\sigma}$、$R_{\bar\sigma}$ 与 $R_{-\bar\sigma}$，相应数乘之积为 $(\varepsilon i)(-\varepsilon i)=1$；$\kappa$ 把 $R_\sigma$ 送到 $R_{\bar\sigma}$、把 $R_{-\bar\sigma}$ 送到 $R_{-\sigma}$，数乘 $\varepsilon i$ 变成 $\overline{\varepsilon i}=-\varepsilon i$，与 $J$ 在目标上的值相符。

**(3)** $X$ 半单，$\widetilde\vartheta(u)$ 在 $E_\sigma$、$E_{\bar\sigma}$ 上是数乘 $u^{\pm\sigma}$，所以保持 $E_\sigma$ 的线性算子都与它交换。$Q(E_\sigma,E_\sigma)=0$（$2\sigma\ne0$），$Q|_{E_\sigma\times E_{\bar\sigma}}$ 非退化，$\kappa:E_\sigma\to E_{\bar\sigma}$ 是反线性双射，故 $H_0$ 非退化；Hermite：$\overline{H_0(x,y)}=-iQ(\kappa x,y)=iQ(y,\kappa x)=H_0(y,x)$。对 $x,y\in E_\sigma$，$Q(x,\kappa y)=-iH_0(x,y)$，$Q(Jx,J\kappa y)=Q(Jx,\kappa Jy)=-iH_0(Jx,Jy)$；$Q$ 由它在 $E_\sigma\times E_{\bar\sigma}$ 上的值与反对称决定，所以 $J|_{E_\sigma}$ 满足 $Q(J\cdot,J\cdot)=Q$ 当且仅当它是 $H_0$-等距。可容许的 $J$ 在 $E_\sigma$ 上满足 $A^2=-1$，可对角化，特征值 $\pm i$；作为 $H_0$-等距，其 $i$、$-i$ 特征子空间正交（$i\cdot\overline{(-i)}=-1\ne1$，引理 A(2)(a)）。反过来，任一 $H_0$-正交分解给出的 $J$（在 $E_{\bar\sigma}$ 上令 $J\kappa x:=\kappa Jx$）可容许。对 $y\in E^\pm$，$h_J(x,y)=Q(x,\kappa Jy)=-iH_0(x,\pm iy)=-i\cdot(\mp i)H_0(x,y)=\mp H_0(x,y)$；$h_J(E_\sigma,E_{\bar\sigma})=0$（$J\kappa E_{\bar\sigma}\subseteq E_\sigma$）；$h_J(\kappa x,\kappa y)=\overline{h_J(x,y)}$。$E^+$ 取 $H_0$ 的极大负定子空间时，由引理 A(1) 的证明 $E^-=(E^+)^{\perp}$ 上 $H_0$ 正定，故 $h_J$ 正定。$m=1$ 时 $E_\sigma=\mathbb Cv$，$H_0(v,v)=c\ne0$，$J=\pm i$ 给出 $h_J(v,v)=\mp c$。

**(4)** 数乘 $\varepsilon i$ 是 $H_0$-等距，(3) 的计算（不用半单）给出可容许与 $h_J|_{R_\sigma}=-\varepsilon H_0$。设 $R_\sigma$ 循环，$X|_{R_\sigma}=\sigma+N$，$N$ 是单个 $k$ 阶幂零块。与 $N$ 交换的算子是 $N$ 的多项式，$J|_{R_\sigma}=\sum_jc_jN^j$；$J^2=-1$ 给出 $c_0^2=-1$，再逐阶比较 $N^j$ 的系数（$2c_0c_j+\sum_{0<l<j}c_lc_{j-l}=0$）得 $c_j=0$（$j\ge1$）。所以 $J|_{R_\sigma}=\pm i$，$J|_{R_{\bar\sigma}}$ 由 $\kappa$ 决定。$\widetilde\vartheta(u)|_{R_\sigma}=u^\sigma\exp((\log u)N)$，$|u^\sigma|=1$，且 $\widetilde\vartheta$ 保持 $H_0$；照引理 A(3) 的多项式论证得 $H_0(Nx,y)+H_0(x,Ny)=0$，从而 $N^{\lceil k/2\rceil}R_\sigma$ 是 $\lfloor k/2\rfloor$ 维的 $H_0$-迷向子空间。由引理 A(1)，$H_0|_{R_\sigma}$ 的正、负惯性指数都 $\ge\lfloor k/2\rfloor$，二者之和为 $k$：$k$ 为偶数时都是 $k/2$，$k$ 为奇数时是 $\lfloor k/2\rfloor$ 与 $\lceil k/2\rceil$。$h_J=-\varepsilon H_0$ 于 $R_\sigma$、共轭于 $R_{\bar\sigma}$、二者正交，故 $\nu(h_J)=2\nu(-\varepsilon H_0|_{R_\sigma})$，换 $\varepsilon$ 即交换两个惯性指数。$k\ge2$ 时 $\lfloor k/2\rfloor\ge1$，$\nu(h_J)\ge2$。

**(5)** $\sigma$ 实，$\kappa R_\sigma=R_\sigma$；$R_\sigma$ 与 $R_{-\sigma}$ 都迷向（$\sigma+\bar\sigma=2\sigma\ne0$），由 (1) 与引理 A(1) 号差为 $(m,m)$。可容许的 $J$ 保持 $R_\sigma$ 且与 $\kappa$ 交换，故限制到 $m$ 维实空间 $R_\sigma^\kappa$ 上满足 $J^2=-1$，$m$ 必为偶数。∎

> **注.** (2) 说的是：线外块上的号差与 $J$ 的选取无关，迷向子空间 $R_\sigma\oplus R_{\bar\sigma}$ 正是收缩方向（$|u^\sigma|\ne1$）的广义本征空间，与 `B-POLARIZATION-RH` note 中的「收缩本征向量张成迷向子空间」一致。(4) 的 $k\ge2$ 情形是 `B-POLARIZATION-RH` (i)「Jordan 块排除正定」的定量形式。

---

### 4. 引理 0：$\zeta$ 在 $(0,1)$ 上没有零点

**证明.** $\operatorname{Re}s>1$ 时 $\eta(s):=\sum_{n\ge1}(-1)^{n-1}n^{-s}=(1-2^{1-s})\zeta(s)$。系数部分和有界的 Dirichlet 级数在 $\operatorname{Re}s>0$ 上局部一致收敛（Abel 分部求和），$\eta$ 在那里全纯；由解析延拓的唯一性，$\zeta(s)=\eta(s)/(1-2^{1-s})$ 在 $\operatorname{Re}s>0$ 中 $1-2^{1-s}\ne0$ 处成立，包括 $0<s<1$。对 $0<s<1$，$\eta(s)=\sum_{j\ge1}\bigl((2j-1)^{-s}-(2j)^{-s}\bigr)>0$（每项为正），$1-2^{1-s}<0$，故 $\zeta(s)<0$。∎

所以线外零点 $\rho$ 都不是实数，$\sigma_\rho$ 的实部、虚部都不为零，线外块都是引理 B(2) 的四元组块；$\zeta(\tfrac12)\ne0$，线上零点的 $\sigma_\rho\ne0$，线上块都是引理 B(3)(4) 的情形；引理 B(5) 不出现。§9 的网格复核给出 $\max_{0<s<1}\zeta(s)\approx-0.50092$（$s\to1^-$ 时 $\zeta(s)\to-\infty$，$s\to0^+$ 时 $\to-\tfrac12$）。

---
