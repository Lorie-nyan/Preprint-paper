> 2026-10-25 按数学成果整理的派生正文。保留依据：满足同型原函数秩二对易式而分别落在 alpha*=0 与 beta*=0 的两个无穷维明确模型；真族／控制族对易矩阵元与正则方向数值检验；每个特征值处的完整正则子空间结构及与旧 Mellin 解释的区分 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 抽象接触结构的两个无限维分支模型

一般原函数、重数转移和真实算子首次接触命题的唯一证明见 [MT](../../papers/multiplicity-regularity.tex) 与 [ground-parity](../../papers/ground-parity-noncrossing.tex)。以下是旧稿§7完整精确反例，不能证明真实素数对象发生交叉。

## 7. 抽象结构不决定分支（`BLOCKED-A-PRIMITIVE-ABSTRACT`）

原稿给出两个无穷维模型。两者都在 $L^{2}(-1,1)$ 上，满足同型的定义域性质与秩二对易式，自伴、下有界、预解紧，谱底连续，接触前偶优先，而首次接触落在不同的支上。

**(a) 落在 $\beta_*=0$ 一支（原稿 SP7 补充稿 §5，已逐项核对）.**
- **算子.** $D e_n=d_ne_n$，$e_n=2^{-1/2}e^{i\pi nx}$；$d_0=d_{\pm1}=0$，$\lvert n\rvert\ge2$ 时 $d_n=\log(1+n^{2})$。
- **对易式.** $H^{1}\subset\operatorname{Dom}(D)$。$[D,J]\mathbf1=-2r_D$，$[D,J]\cos n\pi x=0$，$[D,J]\sin n\pi x=-\frac{d_n(-1)^{n}}{n\pi}\mathbf1$，其中 $r_D=\sum_{n\ge1}\frac{d_n(-1)^{n}}{n\pi}\sin n\pi x$。
- **族.** $D_s=D-s\lvert\mathbf1\rangle\langle\mathbf1\rvert$，对易向量 $r_s=r_D-sx$。$s>0$ 时 $\epsilon_+=-2s<0=\epsilon_-$；$s=0$ 时接触。
- **接触处.** $E^{+}_*=\operatorname{span}\{\mathbf1,\cos\pi x\}$，$E^{-}_*=\operatorname{span}\{\sin\pi x\}$，$\lVert P^{+}_*\mathbf1\rVert=\sqrt2$，$\langle r_D,\sin\pi x\rangle=0$。
- **它说明了什么.** 接触前 $\langle r_s,\sin\pi x\rangle=-2s/\pi\ne0$，到接触处才趋于零；$s>0$ 时基态是严格正的常数。

**(b) 落在 $\alpha_*=0$ 一支（原稿 SP6 附录 A）.**
- **算子.** $b_0=2$，$b_{\pm1}=0$，$\lvert n\rvert\ge2$ 时 $b_n=\log(1+n^{2})$。
- **族.** $D_s=D-s(\lvert C\rangle\langle C\rvert-\lvert S\rangle\langle S\rvert)$，$C=\cosh x$，$S=\sinh x$。这是极点项的类比。
- **接触处.** $s=0$ 时接触，$\ker D^{+}=\operatorname{span}\{\cos\pi x\}\perp\mathbf1$，而 $\langle r_D,\sin\pi x\rangle=2/\pi\ne0$。
- **它说明了什么.** 接触前偶谱底的均值非零，在接触处归一化后趋于零。适当选参数后，初始区间内的基态可以严格为正。

⟹ 两个模型合起来说明：(H6)、(H7) 都不能由原函数对易式的抽象结构（加连续性、窗口锚点、初始正基态、奇谱底单重）推出，必须用到真实的 $\Lambda(n)$ 与 $\log n$。两个模型都不是区间上 Weil 分布的限制，不是真算术族的反例。

**控制对象上的同一现象（数值，§8 读数 K）.** 取 $\mathcal B_a$ 中的两个单参数族：
- $\lambda^{2}=3$、单原子 $\ell=0.75\cdot2a$、权重 $c$。$c=0$（纯阿基米德）时奇优先，$\epsilon_2-\epsilon_1=-0.355$；$c$ 增大到 $c_*\approx0.57688$ 处接触，$c>c_*$ 偶优先。
- $\lambda^{2}=7$、原子 $(\log2,1)$、$(\log3,c_2)$、权重 $c_2$。在 $c_2\approx0.86175$ 处接触。

两族的接触处都落在 $\alpha_*=0$ 一支：
- 偶谱底的均值在各 $N$ 上 $\le10^{-14}$；
- $\beta_*=0.066$、$0.107$；
- 奇谱底恰是偶谱底的原函数，$\lvert\langle J_ah,k\rangle\rvert=1.0000000000$。

⟹ 控制对象上失效的是 (H6)，(H7) 成立。$\mathcal B_a$ 上 A1(ii) 可以失效（`A-ARITHMETIC-DEPENDENT`），所以控制对象上 (H6) 或 (H7) 必有一条失效，这与「(H6)$\wedge$(H7) 是算术承重的」相合（`Q-CONTROL`）。读数 K 进一步指出失效的是哪一条：在这两个族里，承重的是偶侧的 (H6)。这是数值观察，不是定理；模型 (a) 说明另一支在抽象层面同样可能出现。

