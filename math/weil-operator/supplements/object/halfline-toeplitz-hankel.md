---
rev: 28
route: A
area: object
records: [A-HALFLINE-TOEPLITZ-HANKEL, A-HALFLINE-ZERO-SIDE]
supersedes: []
outcome: ADVANCE
summary: 半局部 Weil 型的半线 Toeplitz ± Hankel 分解：型定义域 $Q=\mathcal Q_a$，$QW_\lambda(E_\pm w)=2[\mathsf T(w)\pm\mathsf X(w)]$ 与两扇区谱底的半线变分刻画（`A-HALFLINE-TOEPLITZ-HANKEL`）；零点侧表示、线上部分逐项半正定与离线轨道形式（`A-HALFLINE-ZERO-SIDE`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：H2/H3/H3.4：半线 T/X 的绝对收敛零点表示、线上逐项半正定、非实离线四点轨道和实离线两点轨道的精确系数；全型域=log权域的伸缩/磨光密度证明。新稿3.1只吸收素数侧折叠。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 半局部 Weil 型的半线 Toeplitz ± Hankel 分解与零点侧表示

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 28，其中的状态标注与此不同时以此为准）
>
> - `A-HALFLINE-TOEPLITZ-HANKEL` `THM`
> - `A-HALFLINE-ZERO-SIDE` `THM`

## 头部

### CLAIM

- `A-HALFLINE-TOEPLITZ-HANKEL`：引理 H0′（型定义域 $Q=\mathcal Q_a$ 与符号表示）、引理 H0（$\mathcal W$ 的线性、偶性、实性，以及 $QW_\lambda(u,v)=\mathcal W(u\star v^{*})$）、定理 H1（$QW_\lambda(E_\pm w)=2[\mathsf T(w)\pm\mathsf X(w)]$、一致性、素数侧显式式、半线变分刻画）、推论 H3.3 第 2 条。这是 `A-QW-IS-TOEPLITZ` 定理 2 的分裂在整个型定义域上、以显式公式素数侧 $\mathcal W$ 写出的形式。
- `A-HALFLINE-ZERO-SIDE`：定理 H2（零点侧表示）、定理 H3（线上部分逐项半正定）、推论 H3.3 第 1 条、推论 H3.4（轨道形式）与注 H3.4a、H3.4b。

### HYP

- `A-LEVY-DIRICHLET`、`A-INTERIOR-FORM-CORE`、`CCM25-P3.3`、`CCM25-T3.6`；
- `A-EXPLICIT-FORMULA-PROOF`（只用于 H2 及由它推出的各条）；
- `CLASSIC-DigammaSeriesBinet`；`CLASSIC-XiEntireFunctional`（只用于 H3.4：零点重数的对称性与 $\xi(1)\ne0$）；`CLASSIC-ZetaInfiniteZeros`（零点所在的闭带）；
- 背景见文末「依赖」。

### DEP

`A-QW-IS-TOEPLITZ`（同一分裂在基函数上的矩阵形式 $\mathsf M^\pm=\mathcal T\pm\mathcal H$，其定理 2）；`A-HANKEL-POLE-VS-TRIVIAL`（Hankel 部分的闭式，其推论 3.1，与 H1(ii) 的 $\mathsf X$ 式相符）；`A-EXPLICIT-FORMULA-REP`（全区间的零点侧表示；H0(b) 的三块对应也是其定理 1(iii) 的内容）；`A-NX-IMPLIES-RH`（注 H3.4a 与其 S1a 一致）；`A-SECTOR-MONOTONE`（H1(i) 与其引理 15 相容）。

---

## 0 约定

- **区间与变换**
  - $a>0$，$\lambda=e^{a}$，$I=I_a=[-a,a]$，$L=2a$。$\tilde v$ 表示零延拓到 $\mathbb R$。
  - $\hat v(z):=\int_Iv(x)e^{izx}dx$（$z\in\mathbb C$，整函数）。
  - 内积 $\langle f,g\rangle=\int\bar fg$。语料的 $L^2(I)$ 取复值，$QW_\lambda$ 是 Hermite 型。引理 H0′ 对复函数陈述；其余定理对**实值**函数陈述，H1(iii) 的证明第 6 步说明这样做不损失一般性。
- **记号**（三者互不相同）
  - $E=\operatorname{span}\{V_n\}$：`CCM25-P3.3` 的型核心，$V_n(x)=e^{i\omega_n(x+a)}/\sqrt L$，$\omega_n=2\pi n/L$。
  - $e_\pm(x)=e^{\pm x/2}$：极点向量。
  - $E_\pm$：半线到 $I$ 的偶、奇延拓算子（见「半线」一条）。
- **形式与型定义域**
  - $QW_\lambda$ 是半局部 Weil 型（`A-LEVY-DIRICHLET` `THM`）。
  - 记 $Q$ 为它的型定义域：由 `CCM25-P3.3` `THM`，$E$ 是型核心，$Q$ 是 $E$ 在型范数下的闭包。
  - 记
    $$\mathcal Q_a:=\Bigl\{v\in L^2(I):\ \lVert v\rVert_{\mathcal Q}^2:=\int_{\mathbb R}\lvert\hat v(t)\rvert^2\log(2+\lvert t\rvert)\,dt<\infty\Bigr\}.$$
    引理 H0′ 证明 $Q=\mathcal Q_a$。
- **两个扇区**
  - 反射 $(Rv)(x)=v(-x)$。
  - 偶、奇扇区的谱底分别为 $\epsilon_+(a)=\epsilon_1(\lambda)$、$\epsilon_-(a)=\epsilon_2(\lambda)$。由 min–max，它们是各扇区型定义域上 Rayleigh 商的下确界。
- **相关与卷积**（对 $L^2$ 函数逐点有定义、连续、紧支撑）
  - $(u\star v^{*})(x):=\int\tilde u(y)\tilde v(y+x)\,dy$；
  - $(u*v)(x):=\int\tilde u(y)\tilde v(x-y)\,dy$；
  - $g^\vee(x):=g(-x)$。
- **Weil 泛函**
  - 记号：$c_n:=\Lambda(n)n^{-1/2}$；$\Theta(t):=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$。
  - $\Theta$ 是偶的实函数，且 $\Theta(t)=\log(2+\lvert t\rvert)+O(1)$ 对一切 $t$ 成立。理由如下：
    - 偶性来自 $\overline{\psi(z)}=\psi(\bar z)$（`CLASSIC-DigammaSeriesBinet`(a) 的级数）；
    - 由 (c)，$\lvert t\rvert\ge2$ 时 $\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)=\log\tfrac{\lvert t\rvert}2+O(t^{-2})$；
    - 在 $\lvert t\rvert\le2$ 上 $\Theta$ 连续。
  - 类 $\mathcal G:=\{g:\mathbb R\to\mathbb R$ 连续、紧支撑，且 $\hat g(t)\log(2+\lvert t\rvert)\in L^1(\mathbb R)\}$，其中 $\hat g(z)=\int g(x)e^{izx}dx$。
  - 定义：对 $g\in\mathcal G$，
    $$\mathcal W(g):=\hat g(\tfrac i2)+\hat g(-\tfrac i2)-\sum_{n\ge2}c_n\bigl[g(\log n)+g(-\log n)\bigr]+\frac1{2\pi}\int_{\mathbb R}\hat g(t)\Theta(t)\,dt.\tag{W}$$
    素数和对紧支撑的 $g$ 是有限和。
  - (W) 的右端就是显式公式的素数侧。显式公式（`A-EXPLICIT-FORMULA-PROOF`）对 $\mathcal G$ 中满足其条件 (D′) 的 $g$ 给出 $\mathcal W(g)=\sum_\rho\hat g(\gamma_\rho)$；本文只在 H2 中使用它。
- **半线**
  - $w\in L^2(0,a)$，$\hat w(z):=\int_0^aw(x)e^{izx}dx$；$\mathcal Q_a^{+}:=\{w\in L^2(0,a):\int\lvert\hat w(t)\rvert^2\log(2+\lvert t\rvert)dt<\infty\}$。
  - 偶、奇延拓：$(E_+w)(x):=w(\lvert x\rvert)$，$(E_-w)(x):=\operatorname{sgn}(x)\,w(\lvert x\rvert)$（$x\in I$）。
  - $BV[0,a]$ 的元素取右连续代表；零延拓的全变差记为 $V(w)=\lvert w(0^+)\rvert+\operatorname{Var}_{(0,a)}w+\lvert w(a^-)\rvert$。
- **$BV$ 的变换界**（初等，不用显式公式）：对 $w\in BV[0,a]$ 与 $z\ne0$，Lebesgue–Stieltjes 分部积分给 $\hat w(z)=-\frac1{iz}\int e^{izx}\,d\tilde w(x)$。$d\tilde w$ 的总质量为 $V(w)$，故
  $$\lvert\hat w(z)\rvert\le e^{a\lvert\operatorname{Im}z\rvert}\min\{\lVert w\rVert_{L^1},\,V(w)/\lvert z\rvert\}.\tag{BV}$$
  特别地 $BV[0,a]\subset\mathcal Q_a^{+}$，因为 $\int\min\{1,t^{-2}\}\log(2+\lvert t\rvert)dt<\infty$。
- **零点**
  - $\rho=\tfrac12+i\gamma_\rho$。$\sum_\rho$ 按重数计，等价于对互不相同的零点以重数 $m_\rho$ 加权。
  - 离线零点 $\rho=\tfrac12+\delta+i\gamma_0$（$\delta\ne0$）对应 $\gamma_\rho=\gamma_0-i\delta$。
  - 由 `CLASSIC-ZetaInfiniteZeros`，$\lvert\operatorname{Im}\gamma_\rho\rvert\le\tfrac12$（闭带）。

---

## 引理 H0′（型定义域与符号表示）　`THM`

**(i)** $Q=\mathcal Q_a$，并且型范数与 $\lVert\cdot\rVert_{\mathcal Q}$ 等价。

**(ii)** 对 $u,v\in\mathcal Q_a$（复值），有
$$QW_\lambda(u,v)=A_0(u,v)-\sum_{n<\lambda^2}c_n\langle u,S_{\log n}v\rangle+\Pi(u,v),$$
两边都是共轭双线性（Hermite）型。各项为：
- $A_0(u,v)=\frac1{2\pi}\int\overline{\hat u(t)}\hat v(t)\Theta(t)dt$；
- $(S_\ell v)(x)=\tilde v(x+\ell)+\tilde v(x-\ell)$（限制在 $I$ 上）；
- $\Pi(u,v)=\langle u,e_+\rangle\langle e_-,v\rangle+\langle u,e_-\rangle\langle e_+,v\rangle$。

当 $u$ 实值时，$\overline{\hat u(t)}=\hat u(-t)$。

*证.*
1. **在 $E$ 上的分解**：由 `A-LEVY-DIRICHLET` `THM`，$QW_\lambda=QW_0+\Pi$，且 $\langle v,QW_0v\rangle=\int\Theta_\lambda(t)\lvert F(t)\rvert^2dt$，其中 $\Theta_\lambda=\Theta-2\sum_{1<n\le\lambda^2}c_n\cos(t\log n)$。由此得 (ii) 在 $E$ 上成立：
   - 该记录写明的 Fourier 约定是 $F(t)=(2\pi)^{-1/2}\int v(x)e^{-itx}dx$，所以 $\lvert F(t)\rvert^2=\lvert\hat v(-t)\rvert^2/(2\pi)$。$\Theta$ 是偶函数，因此 $\int\Theta\lvert F\rvert^2=A_0(v,v)$。
   - $\int2\cos(t\ell)\lvert F\rvert^2dt=\langle v,S_\ell v\rangle$。
   - $n=\lambda^2$ 的边界原子在 $L^2(I)$ 上为零。
   - 极化后得到 Hermite 形式。
   - `A-MOMENT-STRUCTURE`(a)（$QW_0=A_0-\sum c_nS_n$）是同一事实的另一种写法。
2. **$Q\subset\mathcal Q_a$，且 $Q$ 在 $\mathcal Q_a$ 中闭**：由 `A-INTERIOR-FORM-CORE` `THM` 第 (1) 步，在 $E$ 上型范数平方 $\asymp\int\log(e+\lvert t\rvert)\lvert F\rvert^2$，且这一等价延拓到闭包 $Q$（该记录 concl 原话）。又 $\log(e+\lvert t\rvert)\asymp\log(2+\lvert t\rvert)$，所以：
   - 在 $Q$ 上，型范数与 $\lVert\cdot\rVert_{\mathcal Q}$ 等价，故 $Q\subset\mathcal Q_a$；
   - $Q$ 在型范数下完备，因而在等价范数 $\lVert\cdot\rVert_{\mathcal Q}$ 下完备。完备子空间是闭的，所以 $Q$ 是 $\mathcal Q_a$ 的闭子空间。
3. **$C_c^\infty(I^\circ)\subset Q$**：由 `A-INTERIOR-FORM-CORE` `THM`。
4. **$C_c^\infty(I^\circ)$ 在 $\mathcal Q_a$ 中稠密**。记权 $\omega(t)=\log(2+\lvert t\rvert)$，取 $v\in\mathcal Q_a$。
   - **伸缩**：对 $r\in(0,1)$ 令 $v_r(x)=v(x/r)$，它支撑在 $[-ra,ra]$ 中，且 $\hat v_r(t)=r\hat v(rt)$。
     - 算子 $D_r:f\mapsto rf(r\,\cdot)$ 在 $L^2(\omega\,dt)$ 上是压缩：
       $$\int r^2\lvert f(rt)\rvert^2\omega(t)\,dt=\int\lvert f(s)\rvert^2\,r\,\omega(s/r)\,ds\le\int\lvert f(s)\rvert^2\omega(s)\,ds .$$
     - 这里用到 $r\mapsto r\log(2+\lvert s\rvert/r)$ 在 $(0,1]$ 上递增：记 $u=\lvert s\rvert/r$，其导数为 $\log(2+u)-\frac u{2+u}$。这个量在 $u=0$ 处为 $\log2$，且关于 $u$ 的导数为 $\frac u{(2+u)^2}\ge0$，所以恒 $\ge\log2>0$。
   - **强连续**：对 $f\in C_c(\mathbb R)$，$D_rf\to f$ 一致收敛，且支撑含于固定紧集，所以在 $L^2(\omega)$ 中收敛。$C_c$ 在 $L^2(\omega)$ 中稠密，再加上 $\lVert D_r\rVert\le1$，得 $D_rf\to f$ 对一切 $f\in L^2(\omega)$ 成立。取 $f=\hat v$，得 $r\uparrow1$ 时 $v_r\to v$（在 $\lVert\cdot\rVert_{\mathcal Q}$ 下）。
   - **磨光**：取 $\varrho\in C_c^\infty(-1,1)$，$\varrho\ge0$，$\int\varrho=1$，$\varrho_\varepsilon=\varepsilon^{-1}\varrho(\cdot/\varepsilon)$。
     - 当 $\varepsilon<(1-r)a$ 时，$\varrho_\varepsilon*v_r\in C_c^\infty(I^\circ)$。
     - 其变换为 $\hat\varrho(\varepsilon t)\hat v_r(t)$，且 $\lvert\hat\varrho\rvert\le1$，$\hat\varrho(\varepsilon t)\to1$。由控制收敛（控制函数 $4\lvert\hat v_r\rvert^2\omega$），$\varepsilon\to0$ 时 $\varrho_\varepsilon*v_r\to v_r$。
5. **(i)**：由第 4、3 步，$\mathcal Q_a=\overline{C_c^\infty(I^\circ)}^{\mathcal Q}\subset\overline Q=Q$；再结合第 2 步即得。
6. **(ii)**：两边都是 $\mathcal Q_a$ 上关于 $\lVert\cdot\rVert_{\mathcal Q}$ 有界的共轭双线性型。
   - 左边：闭型关于自身的型范数有界，再用 (i) 的范数等价。
   - 右边：$\lvert\Theta(t)\rvert\le C\log(2+\lvert t\rvert)$；$S_\ell$、$\Pi$ 在 $L^2$ 上有界。
   - 两边在 $E$ 上相等（第 1 步），而 $E$ 在 $Q=\mathcal Q_a$ 中稠密（$Q$ 的定义加范数等价），所以两边在 $\mathcal Q_a$ 上处处相等。$\square$

---

## 引理 H0（$\mathcal W$ 的良定性、线性、偶性、实性，以及与 $QW_\lambda$ 的对应）　`THM`

**(a)** 设 $u,v\in\mathcal Q_a$（或 $\mathcal Q_a^{+}$）实值，则 $u\star v^{*}$、$u*v$、$(u*v)^\vee$ 都属于 $\mathcal G$。$\mathcal W$ 在 $\mathcal G$ 上线性，$\mathcal W(g^\vee)=\mathcal W(g)$，并且 $\mathcal W(g)\in\mathbb R$。

**(b)** 设 $u,v\in\mathcal Q_a$ 实值，则 $QW_\lambda(u,v)=\mathcal W(u\star v^{*})$。

*证.*
- **(a)**
  - 连续性与紧支撑：$L^2$ 函数的相关与卷积连续，支撑含于 $[-2a,2a]$。
  - 变换：由 Fubini，$\widehat{u\star v^{*}}(z)=\hat u(-z)\hat v(z)$，$\widehat{u*v}(z)=\hat u(z)\hat v(z)$，$\widehat{g^\vee}(z)=\hat g(-z)$。
  - 可积性：$\lvert\hat u(\pm t)\hat v(t)\rvert\le\tfrac12(\lvert\hat u(\pm t)\rvert^2+\lvert\hat v(t)\rvert^2)$，乘上 $\log(2+\lvert t\rvert)$ 后可积。
  - 线性：(W) 的四项各自线性；素数和是有限和；由 $\lvert\Theta\rvert\le C\log(2+\lvert t\rvert)$，阿基米德积分对 $\mathcal G$ 中每一项绝对收敛，可以逐项相加。
  - 偶性：
    - $\widehat{g^\vee}(\pm\tfrac i2)=\hat g(\mp\tfrac i2)$，两个极点项互换；
    - 素数项关于 $g\mapsto g^\vee$ 对称；
    - $\int\hat g(-t)\Theta(t)dt=\int\hat g(t)\Theta(-t)dt=\int\hat g(t)\Theta(t)dt$，因为 $\Theta$ 是偶函数。
  - 实性：$g$ 实值时，$\hat g(\pm\tfrac i2)=\int g\,e^{\mp x/2}\in\mathbb R$，素数项为实。又 $\hat g(-t)=\overline{\hat g(t)}$，即 $\operatorname{Im}\hat g$ 是奇函数，而 $\Theta$ 实且偶、积分绝对收敛，所以 $\int\hat g\Theta=\int\operatorname{Re}\hat g\cdot\Theta\in\mathbb R$。
- **(b)** 由引理 H0′(ii)，只需在 $g=u\star v^{*}$ 时逐块核对 (W) 的各项（这三块的对应也是 `route-a/legacy/attempts/zeros/explicit-formula-interface.md` 定理 1(iii) 的内容，本文直接推出）：
  - **极点项**：$\hat g(-\tfrac i2)=\hat u(\tfrac i2)\hat v(-\tfrac i2)=\langle u,e_-\rangle\langle v,e_+\rangle$，$\hat g(\tfrac i2)=\langle u,e_+\rangle\langle v,e_-\rangle$。两者之和为 $\Pi(u,v)$。
  - **素数项**：$g(\ell)+g(-\ell)=\int\tilde u(y)[\tilde v(y+\ell)+\tilde v(y-\ell)]dy=\langle u,S_\ell v\rangle$。当 $\ell\ge2a$ 时两支撑（几乎）不交，该项为 $0$。故素数和等于 $-\sum_{n<\lambda^2}c_n\langle u,S_{\log n}v\rangle$。
  - **阿基米德项**：$\frac1{2\pi}\int\hat u(-t)\hat v(t)\Theta(t)dt=\frac1{2\pi}\int\overline{\hat u(t)}\hat v(t)\Theta(t)dt=A_0(u,v)$。$\square$

---

## 定理 H1（半线 Toeplitz ± Hankel 分解）　`THM`

设 $w\in\mathcal Q_a^{+}$ 实值，$v_\pm:=E_\pm w$。则 $v_\pm\in\mathcal Q_a=Q$，$\lVert v_\pm\rVert^2=2\lVert w\rVert^2$，且
$$QW_\lambda(v_\pm)=2\bigl[\mathsf T(w)\pm\mathsf X(w)\bigr],\qquad\mathsf T(w):=\mathcal W(w\star w^{*}),\quad\mathsf X(w):=\mathcal W(w*w).\tag{H1}$$
双线性形式 $QW_\lambda(E_\pm u,E_\pm v)=2[\mathsf T(u,v)\pm\mathsf X(u,v)]$ 同样成立，其中 $\mathsf T(u,v)=\mathcal W(u\star v^{*})$，$\mathsf X(u,v)=\mathcal W(u*v)$。

此外有下面三条。

**(i) 一致性**　$\mathsf T(w)$、$\mathsf X(w)$ 只依赖 $w$（看作 $[0,\infty)$ 上、支撑含于 $[0,a]$ 的函数），与 $a$ 无关。因此对 $a\le a'$ 有 $\mathcal Q_a^{+}\subset\mathcal Q_{a'}^{+}$，且两个型在其上一致。这与 `A-SECTOR-MONOTONE` 引理 15 相容，但证明不需要它。

**(ii) 素数侧显式式**（记 $p_\pm(w):=\int_0^aw(x)e^{\pm x/2}dx$）
$$\mathsf T(w)=2p_+(w)p_-(w)-2\sum_{\log n<a}c_n\int_0^{a-\log n}w(y)w(y+\log n)\,dy+\frac1{2\pi}\int\lvert\hat w(t)\rvert^2\Theta(t)\,dt,$$
$$\mathsf X(w)=p_+(w)^2+p_-(w)^2-\sum_{\log n<2a}c_n\,(w*w)(\log n)+\frac1{2\pi}\int\hat w(t)^2\,\Theta(t)\,dt .$$
- $\mathsf T$ 是长 $a$ 的区间上的 Weil 型。由相关的平移不变性，$\mathsf T(w)=QW_{\lambda^{1/2}}(w(\cdot+a/2))$。它只含 $n<e^{a}$ 的素数幂。
- $\mathsf X$ 是 Hankel 型，核是 Weil 分布在 $[0,2a]$ 上的限制，含 $n<e^{2a}$ 的素数幂。端点 $\log n=a$ 或 $2a$ 的项为 $0$。

**(iii) 变分刻画**
$$\epsilon_\pm(a)=\inf_{0\ne w\in BV[0,a]}\frac{\mathsf T(w)\pm\mathsf X(w)}{\lVert w\rVert^2}=\inf_{0\ne w\in\mathcal Q_a^{+}}\frac{\mathsf T(w)\pm\mathsf X(w)}{\lVert w\rVert^2},$$
其中 $w$ 取实值。

*证.*
1. **$v_\pm\in\mathcal Q_a$ 与范数**：$\hat v_\pm(t)=\hat w(t)\pm\hat w(-t)$，故 $\int\lvert\hat v_\pm\rvert^2\log(2+\lvert t\rvert)\le2\int(\lvert\hat w(t)\rvert^2+\lvert\hat w(-t)\rvert^2)\log(2+\lvert t\rvert)<\infty$。由引理 H0′(i)，$\mathcal Q_a=Q$。$\lVert v_\pm\rVert^2=2\lVert w\rVert^2$ 是直接计算。
2. **相关恒等式**：记 $\check w(y)=w(-y)$（支撑在 $[-a,0]$），则 $\tilde v_\pm=\tilde w\pm\check w$。逐项计算四个相关：
   - $\int\tilde w(y)\tilde w(y+x)dy=(w\star w^{*})(x)$；
   - $\int\check w(y)\check w(y+x)dy=\int w(u)w(u-x)du=(w\star w^{*})(-x)=(w\star w^{*})(x)$（自相关是偶函数）；
   - $\int\tilde w(y)\check w(y+x)dy=\int w(y)w(-x-y)dy=(w*w)(-x)$；
   - $\int\check w(y)\tilde w(y+x)dy=\int w(u)w(x-u)du=(w*w)(x)$。
   
   于是
   $$v_\pm\star v_\pm^{*}=2\,(w\star w^{*})\pm\bigl[(w*w)+(w*w)^\vee\bigr].\tag{H1.1}$$
   双线性情形同理：$(E_\pm u)\star(E_\pm v)^{*}=u\star v^{*}+(u\star v^{*})^\vee\pm\bigl[(u*v)+(u*v)^\vee\bigr]$。注意 $u\ne v$ 时 $u\star v^*$ 一般不是偶函数，两项合成 $2\mathcal W(u\star v^*)$ 要等作用 $\mathcal W$ 之后，靠 $\mathcal W$ 的偶性。
3. **组装**：由 H0(b)、H0(a) 的线性与偶性，$QW_\lambda(v_\pm)=\mathcal W(v_\pm\star v_\pm^{*})=2\mathcal W(w\star w^{*})\pm2\mathcal W(w*w)$。双线性情形同理。
4. **(i)**：$\mathcal W(g)$ 只依赖 $g$，而 $w\star w^{*}$、$w*w$ 只依赖 $w$。
5. **(ii)**：把 (W) 代入。
   - 对 $w\star w^{*}$：$\hat g(\pm\tfrac i2)=\hat w(\mp\tfrac i2)\hat w(\pm\tfrac i2)=p_+p_-$，两项合计 $2p_+p_-$；$g$ 是偶函数，素数项为 $-2\sum c_ng(\log n)$；$\ell\ge a$ 时 $g(\ell)=0$。
   - 对 $w*w$：$\hat g(\tfrac i2)=\hat w(\tfrac i2)^2=p_-^2$，$\hat g(-\tfrac i2)=p_+^2$；$g$ 支撑在 $[0,2a]$，所以 $g(-\log n)=0$，且 $g(2a)=0$。
   - 阿基米德项分别是 $\lvert\hat w\rvert^2\Theta$ 与 $\hat w^2\Theta$ 的积分（$w$ 实值，$\hat w(-t)=\overline{\hat w(t)}$）。
6. **(iii)**：
   - **实与复**：$\overline{V_n}=V_{-n}$，故 $\bar E=E$。由引理 H0′(ii) 的复形式，$QW_\lambda$ 与复共轭交换：$\Theta$ 实且偶，$S_\ell$、$e_\pm$ 都是实的。因此：
     - 对实的 $v_1,v_2$，$QW_\lambda(v_1,v_2)$ 为实且对称，所以 $QW_\lambda(v_1+iv_2)=QW_\lambda(v_1)+QW_\lambda(v_2)$；
     - $\lVert v_1+iv_2\rVert^2=\lVert v_1\rVert^2+\lVert v_2\rVert^2$；
     - 于是 Rayleigh 商在任一共轭不变子空间上的下确界，可以只在其实元素上取。
   - **扇区核心**：$RV_n=V_{-n}$，故 $RE=E$。由 H0(b) 与 $\mathcal W$ 的偶性（$Rv\star(Rv)^{*}=(v\star v^{*})^\vee$），$R$ 是型的等距，所以扇区投影 $P_\pm=\tfrac12(1\pm R)$ 与型交换，并在型范数下有界。因此 $P_\pm E$ 是扇区型的核心。
     - $P_\pm E$ 共轭不变。其实元素在偶扇区形如 $E_+w$（$w$ 为余弦多项式），在奇扇区形如 $E_-w$（$w$ 为正弦多项式），频率都是 $\pi n/a$，所以 $w\in BV[0,a]$。
   - **定义域**：由第 1 步与引理 H0′(i)，$E_\pm(\mathcal Q_a^{+})$ 含于扇区型定义域；由 §0 的 (BV)，$BV[0,a]\subset\mathcal Q_a^{+}$。
   - **下确界链**：记 $\mathcal R(v)=QW_\lambda(v)/\lVert v\rVert^2$。闭的半有界型在型核心上的 Rayleigh 商下确界，等于它在整个型定义域上的下确界，也就是谱底（型范数下的稠密性加 min–max）。于是
     $$\epsilon_\pm=\inf_{P_\pm E}\mathcal R=\inf_{(P_\pm E)_{\mathbb R}}\mathcal R\ \ge\ \inf_{E_\pm BV[0,a]}\mathcal R\ \ge\ \inf_{E_\pm\mathcal Q_a^{+}}\mathcal R\ \ge\ \epsilon_\pm .$$
     故处处取等号。再用 (H1) 与 $\lVert v_\pm\rVert^2=2\lVert w\rVert^2$ 换成半线上的 Rayleigh 商。$\square$

**数值核对**
- **素数侧对零点侧**（`route-a/legacy/attempts/object/halfline-toeplitz-hankel--check.py`，输出 `route-a/legacy/attempts/object/halfline-toeplitz-hankel--check.out.txt`；在语料根目录复跑 `python3 -B route-a/legacy/attempts/object/halfline-toeplitz-hankel--check.py route-a/legacy/attempts/zeros/explicit-formula--zeros.out.txt`）：
  - 取 $\lambda^2=3,10,30$，两类检验函数：$w=\sin(\pi x/a)e^{0.3x}$（端点为零）与 $w=1+0.7e^{-1.3x}$（端点跳跃）。比较 (ii) 与 H2，零点侧用语料的 $10^5$ 个零点加尾项估计。
  - 光滑情形：$\lvert\Delta\mathsf T\rvert,\lvert\Delta\mathsf X\rvert\le9\times10^{-12}$。
  - 跳跃情形：$\le2.1\times10^{-8}$，只有 $\lambda^2=3$ 的 $\mathsf X$ 一处是 $4.9\times10^{-6}$。
  - 这一处的原因是 Landau 共振（复核者指出并验证，已复跑确认；Landau 公式在语料中是缺口 `UNVER-LANDAU-FORMULA`，这里只用来解释这一处离群，不承重）：此时 $2a=\log3$ 恰是素数的对数，尾和 $\sum_{\gamma>\gamma_K}\cos(2a\gamma)/\gamma^2$ 由 Landau 公式含共振项。预测缺失尾项的绝对值为 $w(a)^2\log3/(\pi\sqrt3\,\gamma_K)=4.859\times10^{-6}$，实测 $4.860\times10^{-6}$。补上该项后残差为 $1.7\times10^{-9}$。符号随差的取向而定：取「零点侧减素数侧」时为负值。
  - 这同时在数值上核对了卷积型检验函数 $w*w$ 的显式公式：极点项 $p_\pm^2$、单侧素数项与符号。
- **与语料引擎的直接比对**（`route-a/legacy/attempts/object/halfline-toeplitz-hankel--engine.py`，输出 `route-a/legacy/attempts/object/halfline-toeplitz-hankel--engine.out.txt`；复跑 `python3 -B route-a/legacy/attempts/object/halfline-toeplitz-hankel--engine.py numerics/ccm-numerics.py`）：
  - 引擎是语料 `shared/numerics/audit_thirty/ccm-numerics.py` 的 GROUP A 构造器 `build_mp`：
    - 阿基米德部分用 Lévy 标量积分，与这里的 $\Theta$-Fourier 积分是两种独立表示；
    - 边界项 $\Pi$ 与素数和分开构造；
    - 基为 $V_n$；
    - 从语料载入，不写字节码。
  - 检验函数：偶扇区取 $[0,a]$ 上频率为 $\pi k/a$ 的余弦多项式，奇扇区取正弦多项式。这样 $v_\pm$ 精确落在 $\operatorname{span}\{V_n\}$ 中，引擎给出的值就是 $c^*Qc$。一般的三角多项式经 $E_\pm$ 延拓后不在其中。
  - 结果：$\lambda^2=3,10$，偶、奇各一，$\lvert QW_{\rm engine}(v_\pm)-2(\mathsf T\pm\mathsf X)\rvert\le4.5\times10^{-11}$，误差主要来自 Simpson 积分的尾项。这直接核对了 H0(b) 的归一化。
- **复核者的独立计算**（与本文脚本不共享代码；脚本不随附，数值不承重）：
  - 第一次复核：
    - 扇区矩阵元的比对：$2[\mathsf T\pm\mathsf X]$ 对语料 arb 扇区矩阵（$\lambda^2\in\{2,2.5,3,4,4.5\}$，35 个矩阵元），差 $\le4.9\times10^{-7}$，精度受参考值只印 6 位小数所限。
    - 半线 Ritz 值的比对：半线 Ritz 值对语料的 $\epsilon_1,\epsilon_2$（$\lambda^2=2,2.5$），相对差 $2.3\times10^{-13}$ 至 $1.2\times10^{-10}$。这同时确认了 $\epsilon_+=\epsilon_1$、$\epsilon_-=\epsilon_2$ 的标号。
  - 增量复核：
    - 在核心 $E$ 之外检验了 H0′(ii)：检验函数为 $C_c^\infty(I^\circ)\setminus E$ 中的一个鼓包函数，$\lambda^2=3$，$n=2$ 的素数项非零。
    - 符号侧与语料引擎的差：$N=48$ 时为 $7.1\times10^{-11}$。

---

## 定理 H2（零点侧表示）　`THM`

设 $w\in BV[0,a]$ 实值。则
$$\mathsf T(w)=\sum_\rho\hat w(-\gamma_\rho)\hat w(\gamma_\rho),\qquad\mathsf X(w)=\sum_\rho\hat w(\gamma_\rho)^2,\tag{H2}$$
两级数绝对收敛。

*证.*
1. **(D′) 成立**：令 $g\in\{w\star w^{*},\,w*w\}$，则 $\hat g(z)\in\{\hat w(-z)\hat w(z),\,\hat w(z)^2\}$。由 §0 的 (BV)，在带 $\lvert\operatorname{Im}z\rvert\le1$ 上
   $$\lvert\hat g(z)\rvert\le e^{2a}\min\{\lVert w\rVert_{L^1}^2,V(w)^2/\lvert z\rvert^2\}.$$
   于是 $G(s):=\hat g(-i(s-\tfrac12))$ 是整函数（$g$ 紧支撑），且在 $-\tfrac12\le\sigma\le\tfrac32$ 上 $\lvert G(\sigma+it)\rvert\le C(1+\lvert t\rvert)^{-2}$。这就是 `A-EXPLICIT-FORMULA-PROOF` 的条件 (D′)，取 $\delta=\tfrac12$（衰减指数 $2\ge\tfrac32$；$g$ 紧支撑，积分对一切 $s$ 绝对收敛）。
   - (D′) 不要求 $g$ 是偶函数，所以对非偶的 $w*w$ 同样适用。
2. **应用显式公式**：由 `A-EXPLICIT-FORMULA-PROOF` (a)(d)，$\mathcal W(g)=\sum_\rho G(\rho)=\sum_\rho\hat g(\gamma_\rho)$（按重数计），并且绝对收敛。$\square$

---

## 定理 H3（线上部分逐项半正定）　`THM`

设 $w\in BV[0,a]$ 实值。把 (H2) 写成对互不相同的零点 $\rho$、以重数 $m_\rho$ 加权的和。令 $\mathsf Q^\pm(w):=\mathsf T(w)\pm\mathsf X(w)$。

**(a)** 下式绝对收敛：
$$\mathsf Q^\pm(w)=\sum_\rho m_\rho\operatorname{Re}\bigl[\hat w(-\gamma_\rho)\hat w(\gamma_\rho)\pm\hat w(\gamma_\rho)^2\bigr].\tag{H3.0}$$

**(b)** 对线上零点（$\gamma_\rho\in\mathbb R$），(H3.0) 中的项等于 $2m_\rho(\operatorname{Re}\hat w(\gamma_\rho))^2$（取 $+$）或 $2m_\rho(\operatorname{Im}\hat w(\gamma_\rho))^2$（取 $-$），都 $\ge0$。

**(c)** 于是 $\mathsf Q^\pm=\mathsf Q^\pm_{\rm on}+\mathsf Q^\pm_{\rm off}$，其中 $\mathsf Q^\pm_{\rm on}$、$\mathsf Q^\pm_{\rm off}$ 分别是 (H3.0) 中线上、离线零点各项之和：
$$\mathsf Q^\pm_{\rm on}(w)=2\sum_{\gamma_\rho\in\mathbb R}m_\rho\bigl(\operatorname{Re}\text{ 或 }\operatorname{Im}\ \hat w(\gamma_\rho)\bigr)^2\ \ge0,\qquad \mathsf Q^\pm_{\rm off}(w)=\sum_{\gamma_\rho\notin\mathbb R}m_\rho\operatorname{Re}\bigl[\hat w(-\gamma_\rho)\hat w(\gamma_\rho)\pm\hat w(\gamma_\rho)^2\bigr].$$

这一形式**不需要**零点重数的对称性，也不需要知道离线零点是否为实数。

*证.*
1. **取实部**：$\mathsf T=\mathcal W(w\star w^{*})$ 与 $\mathsf X=\mathcal W(w*w)$ 都是 $\mathcal W$ 在实函数上的值，由 H0(a) 为实数。(H2) 的两级数绝对收敛，所以可以逐项取实部：$\mathsf T=\sum m_\rho\operatorname{Re}[\hat w(-\gamma_\rho)\hat w(\gamma_\rho)]$，$\mathsf X$ 同理。相加减即得 (a)。
2. **线上项**：对实的 $\gamma$ 与实值的 $w$，$\hat w(-\gamma)=\overline{\hat w(\gamma)}$。所以 $\hat w(-\gamma)\hat w(\gamma)=\lvert\hat w(\gamma)\rvert^2$，从而
   $$\operatorname{Re}\bigl[\lvert\hat w\rvert^2\pm\hat w^2\bigr]=\lvert\hat w\rvert^2\pm\bigl((\operatorname{Re}\hat w)^2-(\operatorname{Im}\hat w)^2\bigr)=2(\operatorname{Re}\hat w)^2\ \text{或}\ 2(\operatorname{Im}\hat w)^2 .$$
3. **(c)**：绝对收敛级数的子和。$\square$

## 推论 H3.3（变分夹逼）　`THM`

1. 由 H1(iii) 与定理 H3(c)：$\epsilon_\pm(a)\ge\inf_{0\ne w\in BV[0,a]}\mathsf Q^\pm_{\rm off}(w)/\lVert w\rVert^2$，右端可以是 $-\infty$。
2. 对任意实值的 $0\ne w\in BV[0,a]$：$\epsilon_\pm(a)\le\mathsf Q^\pm(w)/\lVert w\rVert^2$。只用 H1(iii)。

## 推论 H3.4（轨道形式）　`THM`

**额外输入**：零点重数对称，即 $m_\rho=m_{1-\rho}=m_{\bar\rho}$。
- 它由三条推出：$\xi(s)=\xi(1-s)$；$\xi(\bar s)=\overline{\xi(s)}$；$\xi$ 的零点恰为非平凡零点，且重数相同。
- 这三条是 `CLASSIC-XiEntireFunctional` 的 (ii)(iii)，重数对称是它的推论。`CLASSIC-ZetaInfiniteZeros` 只给出集合层面的对称。
- 本推论**不**假设 $\zeta$ 在 $(0,1)$ 上没有零点：实的离线零点作为两点轨道单列在 (H3.2) 中。

**零点的分组**
- 线上零点 $\gamma\in\mathbb R$：零点集在 $\gamma\mapsto-\gamma$ 下保持重数（$\rho\mapsto1-\rho=\bar\rho$），重数记 $m_\gamma$。
- 非实的离线零点：按轨道 $O(\rho)=\{\rho,1-\rho,\bar\rho,1-\bar\rho\}$ 分组，对应的 $\gamma$ 值为 $\{z,-z,\bar z,-\bar z\}$。取代表 $z=\gamma_0-i\delta$，$\gamma_0>0$，$\delta>0$；轨道上各点重数相同，记 $m_z$。
- 实的离线零点：$\rho=\tfrac12+\beta$，$0<\beta<\tfrac12$（$\beta\le\tfrac12$ 由闭带，$\beta\ne\tfrac12$ 因 $\xi(1)\ne0$），与 $1-\rho$ 组成两点轨道。对应的 $\gamma$ 值为 $\{-i\beta,i\beta\}$，重数记 $m_\beta$。记 $A_\beta=\hat w(-i\beta)=\int_0^aw\,e^{\beta x}$，$B_\beta=\hat w(i\beta)=\int_0^aw\,e^{-\beta x}$，两者都是实数。

**结论**
$$\mathsf Q^\pm_{\rm on}(w)=\sum_{\gamma>0}m_\gamma\,\bigl\lvert\hat w(\gamma)\pm\hat w(-\gamma)\bigr\rvert^2\;\bigl(+\,m_0(1\pm1)\hat w(0)^2\ \text{若}\ \zeta(\tfrac12)=0\bigr),\tag{H3.1}$$
$$\begin{aligned}\mathsf Q^{+}_{\rm off}(w)&=\sum_{z}2m_z\operatorname{Re}\bigl[(\hat w(z)+\hat w(-z))^2\bigr]+\sum_\beta m_\beta(A_\beta+B_\beta)^2,\\ \mathsf Q^{-}_{\rm off}(w)&=-\sum_{z}2m_z\operatorname{Re}\bigl[(\hat w(z)-\hat w(-z))^2\bigr]-\sum_\beta m_\beta(A_\beta-B_\beta)^2.\end{aligned}\tag{H3.2}$$
分开写：
- 线上一对给 $\mathsf T_\gamma=2m_\gamma\lvert\hat w(\gamma)\rvert^2$，$\mathsf X_\gamma=2m_\gamma\operatorname{Re}\hat w(\gamma)^2$；
- 非实离线一轨道给 $\mathsf T_z=4m_z\operatorname{Re}[\hat w(z)\hat w(-z)]$，$\mathsf X_z=2m_z\operatorname{Re}[\hat w(z)^2+\hat w(-z)^2]$；
- 实离线一对给 $\mathsf T_\beta=2m_\beta A_\beta B_\beta$，$\mathsf X_\beta=m_\beta(A_\beta^2+B_\beta^2)$。

*（不承重的注：$\zeta$ 在 $(0,1)$ 上没有零点是经典事实，所以 $\sum_\beta$ 其实是空和。这一事实未入单，本推论不依赖它。）*

*证.*
1. **重排**：由 H2 的绝对收敛，可以按轨道任意分组。
2. **实值函数的共轭关系**：对实的 $w$，$\overline{\hat w(\zeta)}=\int w(x)e^{-i\bar\zeta x}dx=\hat w(-\bar\zeta)$。
3. **线上一对 $\{\gamma,-\gamma\}$**：
   - $\mathsf T$ 的两项为 $\hat w(-\gamma)\hat w(\gamma)+\hat w(\gamma)\hat w(-\gamma)=2\lvert\hat w(\gamma)\rvert^2$；
   - $\mathsf X$ 的两项为 $\hat w(\gamma)^2+\overline{\hat w(\gamma)}^{\,2}=2\operatorname{Re}\hat w(\gamma)^2$；
   - 于是 $\mathsf T_\gamma\pm\mathsf X_\gamma=m_\gamma(2\lvert\hat w\rvert^2\pm2\operatorname{Re}\hat w^2)$。$+$ 号给 $4m_\gamma(\operatorname{Re}\hat w)^2=m_\gamma\lvert\hat w(\gamma)+\hat w(-\gamma)\rvert^2$，$-$ 号给 $4m_\gamma(\operatorname{Im}\hat w)^2=m_\gamma\lvert\hat w(\gamma)-\hat w(-\gamma)\rvert^2$。这与定理 H3(b) 中两个单项之和一致。
   - 若 $\tfrac12$ 是零点，$\gamma=0$ 一项为 $m_0(\hat w(0)^2\pm\hat w(0)^2)\ge0$。
4. **非实离线轨道 $\{z,-z,\bar z,-\bar z\}$**：由第 2 步，$\hat w(\bar z)=\overline{\hat w(-z)}$，$\hat w(-\bar z)=\overline{\hat w(z)}$。
   - $\mathsf T$ 的四项为 $2\hat w(z)\hat w(-z)+2\overline{\hat w(z)\hat w(-z)}=4\operatorname{Re}[\hat w(z)\hat w(-z)]$；
   - $\mathsf X$ 的四项为 $\hat w(z)^2+\hat w(-z)^2+\overline{\hat w(-z)}^{\,2}+\overline{\hat w(z)}^{\,2}=2\operatorname{Re}[\hat w(z)^2+\hat w(-z)^2]$；
   - 再用 $2\operatorname{Re}[(A\pm B)^2]=2\operatorname{Re}[A^2+B^2]\pm4\operatorname{Re}[AB]$ 即得 (H3.2) 的第一个和。
5. **实离线一对 $\{-i\beta,i\beta\}$**：$A_\beta$、$B_\beta$ 是实值函数对实指数的积分，所以是实数。
   - $\mathsf T$ 的两项为 $2A_\beta B_\beta$，$\mathsf X$ 的两项为 $A_\beta^2+B_\beta^2$，各乘 $m_\beta$。
   - 所以 $\mathsf T_\beta\pm\mathsf X_\beta=m_\beta(2A_\beta B_\beta\pm(A_\beta^2+B_\beta^2))$：取 $+$ 为 $m_\beta(A_\beta+B_\beta)^2$，取 $-$ 为 $-m_\beta(A_\beta-B_\beta)^2$。这就是 (H3.2) 的第二个和。$\square$

**注 H3.4a（与全区间写法及 S1a 一致；输入同推论 H3.4）**
- 由 $\hat v_\pm(z)=\hat w(z)\pm\hat w(-z)$，非实离线轨道对 $QW_\lambda(v_+)$ 的贡献是 $2\cdot2m\operatorname{Re}[\hat v_+(z)^2]$。
- 对 $z=\gamma_0-i\delta$，$\hat v_+(z)=2\int_0^aw(x)\cos(zx)dx=2(C_1+iC_2)$，其中 $C_1=\langle w,\cos\gamma_0x\cosh\delta x\rangle$，$C_2=\langle w,\sin\gamma_0x\sinh\delta x\rangle$。
- 于是该贡献为 $16m(C_1^2-C_2^2)$，正是 `A-NX-IMPLIES-RH` `CONJ` 的 S1a 写出的秩二型。
- 奇扇区同理：贡献为 $16m(S_1^2-S_2^2)$，$S_1=\langle w,\sin\gamma_0x\cosh\delta x\rangle$，$S_2=\langle w,\cos\gamma_0x\sinh\delta x\rangle$（复核者用 30 位、40 位精度核对）。
- 线上部分：$QW_{\rm on}(v_+)=2\mathsf Q^+_{\rm on}(w)=\sum_{\pm\gamma}m\lvert\hat v_+(\gamma)\rvert^2$，与 `A-EXPLICIT-FORMULA-REP` 的「线上零点的项是 $\lvert\hat v(\gamma)\rvert^2$」一致。

**注 H3.4b（实离线一对与四点轨道公式的关系；输入同推论 H3.4）**
- 实离线一对的贡献 $\pm m_\beta(A_\beta\pm B_\beta)^2$，是把四点轨道公式 $\pm2m\operatorname{Re}[(\cdot)^2]$ 套用到两点轨道所得值的一半。所以 (H3.2) 把两者分开写。
- 定理 H3 的逐项形式 (H3.0) 对这种零点同样适用，无需另行处理。

---

## 依赖

| 结论 | 所用记录 |
|---|---|
| H0′、H0、H1、H3.3 第 2 条 | `A-LEVY-DIRICHLET`、`A-INTERIOR-FORM-CORE`、`CCM25-P3.3`、`CCM25-T3.6`（只用于把谱底与本征值等同）；可选的等价写法 `A-MOMENT-STRUCTURE`(a)；`CLASSIC-DigammaSeriesBinet`：(a) 用于 $\Theta$ 的偶性与实性，(c) 用于 $\Theta$ 的增长 |
| H2、H3、H3.3 第 1 条 | 另加 `A-EXPLICIT-FORMULA-PROOF` |
| H3.4、注 H3.4a、注 H3.4b | 另加 `CLASSIC-XiEntireFunctional`（零点重数的对称性；$\xi(1)\ne0$） |
| §0 的约定 | `CLASSIC-ZetaInfiniteZeros`（零点所在的闭带） |

全部是 `THM` 记录或已入单的 `CLASSIC` 条目，没有非 `THM` 输入。背景（`WRITE-RULES.md` §11 的界线内）：Fubini、控制收敛、Lebesgue–Stieltjes 分部积分、伸缩与磨光、min–max、绝对收敛级数的重排。

---

## 复核

两次独立对抗复核，各由一名只读子代理在语料副本上完成；复核者的计算与本文脚本不共享代码。两次的结论都是无数学错误、无阻断。

### 第一次复核

提出的问题与处置（全部采纳）：
1. `A-INTERIOR-FORM-CORE` 的 (1) 只给 $Q\subset\mathcal Q_a$ 与范数等价，不识别型定义域；符号表示从 $E$ 延拓到 $Q$ 的一步没有写出：新增引理 H0′，用伸缩加磨光证明 $C_c^\infty(I^\circ)$ 在 $\mathcal Q_a$ 中稠密，得 $Q=\mathcal Q_a$，再按有界性与稠密性把符号表示延拓到整个 $Q$。
2. 线上部分的半正定不应依赖零点重数的对称性：定理 H3 写成逐项取实部的形式 (H3.0)，不需要重数对称；轨道公式移入推论 H3.4，单列其输入。
3. 三块对应不应引自 `A-EXPLICIT-FORMULA-REP` 定理 1(iii)（该定理依赖显式公式，显式公式在 rev 27 尚未证明）：改由引理 H0′(ii) 加逐块核对直接推出。
4. 其余：数值离群点改为 Landau 共振的解释并复算；补与语料引擎的直接比对；$\Theta(t)=\log(2+\lvert t\rvert)+O(1)$ 的写法与 $\mathcal W$ 的实性；显式公式的适用类；措辞与依赖表。

### 增量复核

确认成立：引理 H0′ 的密度论证与延拓、引理 H0(a) 的实性、定理 H1 的双线性形式与「实与复」一段及下确界链、(H3.0) 与定理 H3(b)(c)。提出的问题与处置（全部采纳）：
1. (H3.2) 若只对四点轨道求和，就默认了 $\zeta$ 在 $(0,1)$ 上没有零点：实离线零点作为两点轨道并入 (H3.2)，补证明第 5 步；该经典事实降为不承重的注。复核者另行核对了两点轨道公式（差 $\le2\times10^{-40}$）。
2. 引理 H0′(ii) 改为复形式（Hermite 型）；伸缩估计改为压缩估计并附单调性的证明；极点向量改记 $e_\pm$，与延拓算子 $E_\pm$ 分开；依赖表补全；其余为措辞。

### 入库稿的复核

入库前，又由一名只读子代理在模拟入库后的语料副本上复核了两条记录、本文件、附件与露出行。结论：无阻断；数学内容与上文一致，依赖沿 `hyp` 的闭包全部是 `THM` 或已入单的 `CLASSIC`，附件复跑逐字节一致。复核者另以独立代码核对了 (H1)、双线性形式与 $\mathsf T(w)=QW_{\lambda^{1/2}}(w(\cdot+\frac a2))$（带内部跳跃的 $BV$ 检验函数，相差 $\le1.2\times10^{-13}$）、(H2)、(H3.0) 与轨道形式（人造零点集，40 位），以及 H1(ii) 的 $\mathsf X$ 式与 `A-HANKEL-POLE-VS-TRIVIAL` 推论 3.1 的一致性。提出的问题与处置（全部采纳）：
1. 记录名称「离线零点按轨道给出秩二不定项」对实离线零点不成立（两点轨道给秩一项）：名称与露出行改为只对非实离线零点说秩二不定项。
2. 零点侧记录中「按重数计」与 $\sum_\rho m_\rho$ 并用有歧义：写明后者对互不相同的零点求和。
3. 已证的条件以「由 `ID`」引出（协议 §2.2）。
4. 露出行的 $E_\pm$ 与 `route-a/overview.md` §A.1.1 的极点向量冲突：露出行改写为 $v_\pm$，记录注明记号。
5. 交代本文的分裂与 `A-QW-IS-TOEPLITZ`、`A-HANKEL-POLE-VS-TRIVIAL` 是同一分裂（头部与记录）。
6. 残留的「(D)」改为「(D′)」；附件说明文字中的计划痕迹删去。
7. 其余：记号补全、Landau 公式只解释离群而不承重、标题与复跑命令的统一。
