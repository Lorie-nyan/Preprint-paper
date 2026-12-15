# Bessel–Volterra 阈值匹配与有限阶源模型

2026-10-25 整理。保留 BES1–39 的完整陈述、规则端点与无穷端证明、全频源模型和完整传输误差。对每个先行固定 N，误差为 O(λ^(−4N−7/2))；并不由此断言模型总量首项或真实基态方向。原文中 ML、FS、RSP、PT 为来源接口；依赖分别由 SRB 的 app:endpoint、sharp:input-ratios、eff:wkb-definitions、eff:lemma-wkb、eff:exterior-fractional 提供。旧 ML 量级比较只描述应用，不作 BES-T 证明前件。后续 FIN/BES0 的残差平方优化不迁入。


## 本章的输入与输出

这里保留论文未覆盖的任意固定阶源重构、增长算术截断、有限 Fourier 输出及 BES0 模型替换。论文的实际相位、外部传输、端点和总量上下界分别由 `eff:wkb-definitions`、`eff:lemma-wkb`、`eff:proposition-exterior`、`app:endpoint`、`thm:sharp-upper`、`thm:natural-lower` 导入。旧 [RSP12](../papers/strong-residual.tex#L2837)–14、[PT13](../papers/strong-residual.tex#L2747)、EP、FS／ML 等别名按这些接口读取，不另存相同证明。

写 $\alpha=f_\lambda(0)$、$\beta=f_\lambda(\lambda)$、$H=4+\log\lambda$。原修正 $p^{\rm loc}$ 宽度为 $\lambda^{-3}$，$j_\lambda(u)=1-6(u/\lambda)^2+5(u/\lambda)^4$，$\widetilde r=\beta^{-1}\mathbf1_{|\xi|>\lambda}(\widehat f-\alpha\widehat j-\beta\widehat p^{\rm loc})$。$\mathcal S_\lambda$ 是论文 `eff:poisson-general` 的左外 Poisson 叠加，$\mathcal X$ 是完整外部作用。

**局部符号作用域。** BES 中 $R(t)$ 是明定振幅比，既不等于 $R_b$，也不作跨节公共记号；FIN 的源误差 $E$ 与截断误差 $\mathcal E_{\rm FIN,\lambda}$ 不是真底能量 $E_*$。所有模型阶数在参数极限之前固定。算术截止 $M,N$ 与目标 Fourier 截止 $J$ 分开。


## 实际 prolate 源的 Bessel 阈值匹配与任意固定阶传输精度

<a id="sec-7-57-1"></a>

### 实际输入、结论与用途

本节的标准 Bessel 输入为 NIST DLMF 的零阶 Bessel 方程、Wronskian、正实轴零点端与无穷端包络：§10.2，式 10.2.1—10.2.2；§10.5，式 10.5.2；§10.7，式 10.7.1、10.7.8（等价地 §10.17 的 10.17.3—10.17.4）。外部来源为 NIST DLMF §§10.2、10.5、10.7、10.17；已有核验记录对应版本 1.2.8。这里自行证明参数一致的 prolate 比较与传输，不引用一个未经核对的外部统一 PSWF 展开。

保持原单位零积分两模、原源 Fourier 规范、全部 Poisson 指标、完整外侧作用、原偶化与原中心化。记

$$
f_\lambda=\sum_{j=0,4}a_j\varphi_{j,\lambda},\qquad
g_j=\widehat\varphi_{j,\lambda},\quad
\beta_j=\varphi_{j,\lambda}(\lambda),\quad
\beta=f_\lambda(\lambda),\quad
e_j=\frac{a_j\beta_j}{\beta}.
\tag{BES1}
$$

<a id="eq-BES1"></a>

以下最终实参数范围包含原 EP 阈值；其中 $\beta>0$、$\sum_j|e_j|\le2$。$\vartheta_j$ 是原微分本征值，$\kappa_j=\sqrt{\chi_j}\in(0,1)$ 是压缩 Fourier 本征值；两者不混同。沿实际原相位，$g_j(\lambda)=\kappa_j\beta_j$。令 $c=2\pi\lambda^2$、$\omega=2\pi\lambda$。已有 $0\le\vartheta_j<64c$。

**定理 BES-T。** 对任意先行固定整数 $N\ge0$，可由实际 $\vartheta_j,\kappa_j,\beta_j,a_j$、明确的一维积分和有限次 Volterra 迭代构造同一实际尾 $\widetilde r_\lambda$ 的明确定义模型 $r_\lambda^{[N]}$，使

$$
\boxed{
\bigl\|P_+\mathcal X\mathcal S_\lambda
(\widetilde r_\lambda-r_\lambda^{[N]})\bigr\|
\le C_N\lambda^{-4N-7/2}.
}
\tag{BES2}
$$

<a id="eq-BES2"></a>

常数 $C_N$ 与 $\lambda$ 无关，只依赖固定阶数 $N$、两模及已审 PT 固定常数；阈值固定存在。模型在整个阈值带 $\lambda\le|\xi|\le2\lambda$ 使用先行定义的 Bessel 相位，在远区使用 RSP 的原实际相位及有限次反向 Volterra 修正。没有省略任何源子区。局部物理修正 $p^{\rm loc}$ 与原点修正 $j_\lambda$ 保持精确。

将原回加与原中心化作为模型本身的一部分，定义

$$
\mathscr T_\lambda^{[N]}=(I-P_b)P_+\left\{
\mathcal X\mathcal S_\lambda r_\lambda^{[N]}
+\frac{\alpha}{\beta}A_\lambda h_j
+A_\lambda h_{p^{\rm loc}}\right\}.
\tag{BES3}
$$

<a id="eq-BES3"></a>

由论文 `prop:exact-action` 的精确恒等式及两个正交投影的收缩性，

$$
\boxed{
\|T_\lambda-\mathscr T_\lambda^{[N]}\|
\le C_N\lambda^{-4N-7/2}.
}
\tag{BES4}
$$

<a id="eq-BES4"></a>

这里 $b_\lambda^{\rm src}$ 是原实际候选，绝非未知真基态。BES3 没有以未知 $T_\lambda$ 反演定义模型，也没有删除一个在小尺度上可能承重的回加或中心化量。

特别地，$N=0$ 给 $O(\lambda^{-7/2})$ 的实际范数传输误差，已为 ML 的下端尺度 $\mathfrak a_L=\lambda^{-7/2}\sqrt{\log\lambda}$ 的小量。$N=1$ 给 $O(\lambda^{-15/2})$，与当前 FS 上端结合，进一步控制这一既有 ML 下端尺度上的**绝对平方误差**。这给出实际阈值匹配及传输误差的控制；它不单独决定完整模型的质量或改善 $\|T_\lambda\|$ 上界。

<a id="sec-7-57-2"></a>

### 精确的规则端点 Bessel 化

对 $\xi\ge\lambda$，置

$$
v=\omega\sqrt{\xi^2-\lambda^2},\qquad
\xi=\lambda\sqrt{1+v^2/c^2}.
\tag{BES5}
$$

<a id="eq-BES5"></a>

实际原方程为

$$
\bigl((\xi^2-\lambda^2)g_j'\bigr)'
+(\omega^2\xi^2-\vartheta_j)g_j=0.
\tag{BES6}
$$

<a id="eq-BES6"></a>

若暂把 $g_j(\xi(v))$ 记为 $y(v)$，逐项换元给

$$
y''+\left(\frac1v+\frac{v}{c^2+v^2}\right)y'
+\left(1-\frac{\vartheta_j}{c^2+v^2}\right)y=0.
\tag{BES7}
$$

<a id="eq-BES7"></a>

核算方法：先令 $z=\sqrt{\xi^2-\lambda^2}$，则
$(Dg')'=\xi^2y_{zz}+(\lambda^2+2z^2)y_z/z$；除以 $\xi^2$ 并令 $v=\omega z$ 即得 BES7。取

$$
d(v)=\left(1+v^2/c^2\right)^{-1/4},\qquad y=d(v)w(v).
$$

直接微分 $d'/d=-v/[2(c^2+v^2)]$，使额外的一阶项恰好消失，得到

$$
w''+\frac1v w'+q_j^{\rm B}(v)w=0,
\qquad
q_j^{\rm B}(v)=1-\frac{\vartheta_j}{c^2+v^2}
-\frac{c^2+v^2/4}{(c^2+v^2)^2}.
\tag{BES8}
$$

<a id="eq-BES8"></a>

最后一个有理项不可省略；本证明将它吸收入主相位。否则用后面的同一绝对核估计只能得到较弱阶。

在 $c\ge130$ 下，$1/2\le q_j^{\rm B}\le1$。定义明确的相位、振幅

$$
k_j(v)=\sqrt{q_j^{\rm B}(v)},\qquad
s_j(v)=\int_0^v k_j(u)\,du,\qquad
\mathcal A_j(v)=\left(\frac{s_j(v)}{v k_j(v)}\right)^{1/2},
\quad \mathcal A_j(0)=1.
\tag{BES9}
$$

<a id="eq-BES9"></a>

令 $w(v)=\mathcal A_j(v)W_j(s_j(v))$。恒等式

$$
2\frac{\mathcal A_j'}{\mathcal A_j}k_j+k_j'+\frac{k_j}{v}
=\frac{k_j^2}{s_j}
$$

给出精确方程

$$
W_j''(s)+\frac1sW_j'(s)+(1+V_j(s))W_j(s)=0,
$$

$$
V_j(s_j(v))=
\frac{\mathcal A_j''(v)/\mathcal A_j(v)
+\mathcal A_j'(v)/(v\mathcal A_j(v))}{k_j(v)^2}.
\tag{BES10}
$$

<a id="eq-BES10"></a>

所有零点商按连续延拓理解。$q_j^{\rm B}$ 为偶解析函数，$s_j$ 为奇函数，$\mathcal A_j$ 为偶解析函数；故这一定义在 $v=0$ 有限。实际 $g_j$ 是 $\xi$ 的整函数，因此 $g_j(\xi(v))$ 在 $v=0$ 为偶解析函数。于是

$$
W_j(0)=\kappa_j\beta_j,\qquad W_j'(0)=0.
\tag{BES11}
$$

<a id="eq-BES11"></a>

这里的匹配常数由真实有限 Fourier 本征恒等式确定，没有未知的阈值幅度或自由相位。

<a id="sec-7-57-3"></a>

### 参数一致的 Bessel 缺陷积分

证明核心是

$$
\boxed{\int_0^\infty|V_j(s)|\,ds\le Cc^{-2}.}
\tag{BES12}
$$

<a id="eq-BES12"></a>

常数对全部 $0\le\vartheta_j/c\le64$ 一致。为避免把参数一致性隐藏在记号中，给出完整初等估计。

置 $t=v/c$、$\varepsilon=c^{-1}$、$b_j=\vartheta_j/c\in[0,64]$，并写

$$
Q(t)=1-\frac{b_j\varepsilon}{1+t^2}
-\varepsilon^2\frac{1+t^2/4}{(1+t^2)^2},\qquad
K(t)=\sqrt{Q(t)},\quad B(t)=\frac1t\int_0^tK(u)\,du,
\quad R(t)=\frac{B(t)}{K(t)}.
\tag{BES13}
$$

<a id="eq-BES13"></a>

于是 $k_j(ct)=K(t)$、$\mathcal A_j(ct)=R(t)^{1/2}$。有

$$
\frac12\le Q\le1,\qquad
0\le1-Q\le\frac{65\varepsilon}{1+t^2},\qquad
0\le K'\le C\varepsilon\frac{t}{(1+t^2)^2},\qquad
|K''|\le C\varepsilon(1+t^2)^{-2}.
\tag{BES14}
$$

<a id="eq-BES14"></a>

这里 $Q'\ge0$ 来自

$$
\left(\frac{1+t^2/4}{(1+t^2)^2}\right)'
=-\frac{t(7+t^2)}{2(1+t^2)^3}.
$$

故 $Q'\le132\varepsilon t/(1+t^2)^2$；再次微分得
$|Q''|\le C\varepsilon(1+t^2)^{-2}$，代入 $K'=Q'/(2\sqrt Q)$、$K''=Q''/(2\sqrt Q)-(Q')^2/(4Q^{3/2})$ 得其余式。所有常数仅依赖固定的上界 64。

由于 $K$ 单调不减，

$$
2^{-1/2}\le R(t)\le1,
\qquad
R(t)=1-\frac{I(t)}{tK(t)},\quad
I(t)=\int_0^t uK'(u)\,du.
\tag{BES15}
$$

<a id="eq-BES15"></a>

使用 $\int_0^\infty u^2(1+u^2)^{-2}\,du<\infty$，BES14 给

$$
|I(t)|\le C\varepsilon\min(t^3,1),\quad
|I'(t)|\le C\varepsilon\min(t^2,t^{-2}),\quad
|I''(t)|\le C\varepsilon\min(t,t^{-3}).
\tag{BES16}
$$

<a id="eq-BES16"></a>

在 $0<t\le1$ 与 $t\ge1$ 两区间分别微分 BES15，可得

$$
|R'(t)|\le C\varepsilon
\begin{cases}t,&0<t\le1,\\t^{-2},&t\ge1,\end{cases}
\qquad
|R''(t)|\le C\varepsilon
\begin{cases}1,&0<t\le1,\\t^{-3},&t\ge1.\end{cases}
\tag{BES17}
$$

<a id="eq-BES17"></a>

例如令 $L(t)=(tK(t))^{-1}$，则 $L=O(t^{-1})$、$L'=O(t^{-2})$、$L''=O(t^{-3})$；在第二导数 $-(I''L+2I'L'+IL'')$ 中，BES16 直接给上列两区间阶。小区间没有因 $t^{-1}$ 产生奇异项，因 $I=O(\varepsilon t^3)$。

令 $A(t)=R(t)^{1/2}$，则

$$
F(t):=\frac{A''(t)}{A(t)}+\frac{A'(t)}{tA(t)}
=\frac{R''}{2R}-\frac{(R')^2}{4R^2}+\frac{R'}{2tR},
$$

$$
|F(t)|\le C\varepsilon
\begin{cases}1,&0\le t\le1,\\t^{-3},&t\ge1.\end{cases}
\tag{BES18}
$$

<a id="eq-BES18"></a>

由 $ds=cK(t)dt$ 与 BES10，

$$
\int_0^\infty|V_j(s)|\,ds
=\frac1c\int_0^\infty\frac{|F(t)|}{K(t)}\,dt
\le C\frac{\varepsilon}{c}=Cc^{-2}.
$$

这证明 BES12，且同时证明 $V_j$ 在原点有限、在无穷远绝对可积。其一致性来自明确的有理式和有限的模态参数范围，而不是一个只对固定 $\lambda$ 的渐近余项。

<a id="sec-7-57-4"></a>

### 规则端点的有限 Bessel—Volterra 模型

零阶 Bessel 的 Wronskian 为
$J_0(s)Y_0'(s)-J_0'(s)Y_0(s)=2/(\pi s)$。定义

$$
G(s,t)=\frac{\pi t}{2}\{J_0(t)Y_0(s)-Y_0(t)J_0(s)\},
\quad 0<t\le s,
$$

$$
(\mathcal K_j u)(s)=\int_0^sG(s,t)V_j(t)u(t)\,dt.
\tag{BES19}
$$

<a id="eq-BES19"></a>

正实轴的零点端与无穷端公式及紧区间连续性给一个绝对常数 $C_B$，满足

$$
|J_0(s)|\le C_B(1+s)^{-1/2},\quad
|Y_0(s)|\le C_B(1+s)^{-1/2}(1+\log_+(1/s)).
\tag{BES20}
$$

<a id="eq-BES20"></a>

从 $0<t\le s$ 可直接得到

$$
|G(s,t)|\le C_B
\frac{t[1+\log_+(1/t)]}{\sqrt{1+s}\sqrt{1+t}}.
\tag{BES21}
$$

<a id="eq-BES21"></a>

本证明不使用渐近展开的微分或条件收敛交换；BES20 只需 DLMF 的固定零阶实轴包络，其常数是绝对常数。写
$\varpi(t)=t[1+\log_+(1/t)]/(1+t)$。此函数在 $(0,\infty)$ 有界，故 BES12、BES21 给

$$
\sqrt{1+s}|(\mathcal K_ju)(s)|
\le C\int_0^s|V_j(t)|\sqrt{1+t}|u(t)|\,dt.
\tag{BES22}
$$

<a id="eq-BES22"></a>

方程 BES10 和规则端点 BES11 的精确 Volterra 形式为

$$
W_j=\kappa_j\beta_j J_0-\mathcal K_jW_j.
\tag{BES23}
$$

<a id="eq-BES23"></a>

可从任意 $t=\epsilon>0$ 的变参数公式取 $\epsilon\downarrow0$ 得到：实际解及其一阶导数在零点的正则性排除了 $Y_0$ 齐次项；核在零端受 $t(1+|\log t|)$ 支配，因而积分收敛。BES22 在每个有限 $s$ 上给 Gronwall 界，再使用 BES12，得到

$$
\sup_{s\ge0}\sqrt{1+s}|W_j(s)|
\le C|\kappa_j\beta_j|\exp(Cc^{-2}).
\tag{BES24}
$$

<a id="eq-BES24"></a>

按**先行固定**的阶数 $N$ 定义

$$
U_j^{[N]}(s)=\sum_{r=0}^N(-\mathcal K_j)^rJ_0(s),
$$

$$
B_j^{[N]}(\xi)=\kappa_j\beta_j\,
d(v)\mathcal A_j(v)U_j^{[N]}(s_j(v)),
\qquad v=\omega\sqrt{\xi^2-\lambda^2}.
\tag{BES25}
$$

<a id="eq-BES25"></a>

$U_j^{[N]}$ 是有限次明确的三角积分；其输入没有未知实际解。由有序积分的阶乘界，BES22—BES24 给

$$
\sqrt{1+s}\,|W_j(s)-\kappa_j\beta_j U_j^{[N]}(s)|
\le C|\beta_j|e^{Cc^{-2}}
\frac{(Cc^{-2})^{N+1}}{(N+1)!}.
$$

因此对每个固定 $N$，全部 $\xi\ge\lambda$ 都有

$$
\boxed{
|g_j(\xi)-B_j^{[N]}(\xi)|
\le C_N|\beta_j|c^{-2N-2}
\left(1+v^2/c^2\right)^{-1/4}(1+v)^{-1/2}.
}
\tag{BES26}
$$

<a id="eq-BES26"></a>

这里用了 $s_j(v)\in[v/\sqrt2,v]$、$\mathcal A_j\in[2^{-1/4},1]$。特别，零阶 Bessel 模型的统一余项是 $O(c^{-2})$，并且精确涵盖 $v=O(1)$，也就是物理频率阈值层 $\xi-\lambda=O(\lambda^{-3})$。它不要求让一个额外匹配参数 $K$ 随 $\lambda$ 趋于无穷。

注意：虽然 BES26 本身覆盖无穷远，直接把有限阶 Bessel 模型延用到无穷远不够保证修正后源尾的临界加权可积性。BES26 在 $\xi\to\infty$ 仅给相对 $1/\xi$ 包络；其余项的有限散射相位不必与原端点正弦完全相同。下一节采用原无穷端相位的有限反向 Volterra 模型，建立所需的尾部估计。

<a id="sec-7-57-5"></a>

### 原无穷端相位的任意固定阶修正

沿已审 RSP 的符号，对 $\xi\ge2\lambda$ 定义

$$
D=\xi^2-\lambda^2,\quad
q_j^{\rm W}=\omega^2+\frac{c^2-\vartheta_j}{D}+\frac{\lambda^2}{D^2},\quad
p_j=\sqrt{q_j^{\rm W}},\quad
a_j^{\rm W}=(\omega/p_j)^{1/2},\quad
b_j^{\rm W}=a_j^{\rm W}/\sqrt D,
$$

$$
\Phi_j(\xi)=\omega\xi-\int_\xi^\infty(p_j(t)-\omega)dt,
\quad
Q_j^{\rm W}(\Phi_j(\xi))=\frac{(a_j^{\rm W})''(\xi)}{a_j^{\rm W}(\xi)p_j(\xi)^2}.
\tag{BES27}
$$

<a id="eq-BES27"></a>

这些就是原 RSP 相位，没有将 $\Phi_j$ 换成 $\omega\xi$。令

$$
(\mathcal L_ju)(\tau)
=\int_\tau^\infty\sin(t-\tau)Q_j^{\rm W}(t)u(t)\,dt.
\tag{BES28}
$$

<a id="eq-BES28"></a>

已审 RSP12—[RSP14](../papers/strong-residual.tex#L2837) 给精确方程
$Y_j=(\beta_j/\pi)\sin-\mathcal L_jY_j$，以及

$$
\eta_j(\xi):=\int_{\Phi_j(\xi)}^\infty|Q_j^{\rm W}(t)|dt
\le\frac{\lambda}{\xi^3},\qquad
b_j^{\rm W}(\xi)\le\frac2\xi.
\tag{BES29}
$$

<a id="eq-BES29"></a>

对固定整数 $M\ge0$，定义

$$
F_j^{[M]}(\xi)=\frac{\beta_j}{\pi}b_j^{\rm W}(\xi)
\sum_{r=0}^M(-\mathcal L_j)^r\sin(\Phi_j(\xi)).
\tag{BES30}
$$

<a id="eq-BES30"></a>

这也是先定义的有限迭代，$M=0$ 恢复 RSP 的原近似。有限区间反向迭代后取无穷限，或直接用绝对可积核的有序积分，给

$$
\boxed{
|g_j(\xi)-F_j^{[M]}(\xi)|
\le C_M|\beta_j|\,
\frac{\lambda^{M+1}}{\xi^{3M+4}},\qquad \xi\ge2\lambda.
}
\tag{BES31}
$$

<a id="eq-BES31"></a>

具体余项不超过
$(|\beta_j|/\pi)b_j^{\rm W}e^{\eta_j}\eta_j^{M+1}/(M+1)!$。所有高阶修正在无穷远都比原 $\sin(\omega\xi)/(\pi\xi)$ 主尾衰减更快，故不会破坏与原局部修正的精确 $1/\xi$ 尾相消。

<a id="sec-7-57-6"></a>

### 先行定义的全频率源模型与完整传输

对固定 $N\ge0$，取 $M=2N+1$，并定义

$$
G_j^{[N]}(\xi)=
\begin{cases}
B_j^{[N]}(\xi),&\lambda\le\xi<2\lambda,\\
F_j^{[2N+1]}(\xi),&\xi\ge2\lambda.
\end{cases}
\tag{BES32}
$$

<a id="eq-BES32"></a>

单个拼接点的值对以下 $L^2$ 等式无影响。两侧都按同一实际 $g_j$ 定量逼近，拼接误差已包含在 BES26、BES31 中；本模型不要求它自身是另一条物理紧支撑源的 Fourier 变换。它仅是 RPOL/RPN 所允许的明确带外输入模型。

按偶性延拓，并保持原修正不变：

$$
r_\lambda^{[N]}(\xi)=\mathbf1_{|\xi|>\lambda}
\left\{\sum_{j=0,4}e_j\frac{G_j^{[N]}(|\xi|)}{\beta_j}
-\widehat p^{\rm loc}_\lambda(\xi)
-\frac{\alpha}{\beta}\widehat j_\lambda(\xi)\right\}.
\tag{BES33}
$$

<a id="eq-BES33"></a>

有限频带上模型有限；无穷远仍保持 ST13/RSP38 的 $O_\lambda(\xi^{-2})$ 修正后尾。因此它属于原 $1/2<s\le3/4$ 的带外输入类。也可直接由原 $\widetilde r$ 的经既有审查的函数空间归属和下列误差的更快可积性验证；两种论证都不使用未知输出逆算子。

分解 $\widetilde r-r^{[N]}=E_{\rm near}+E_{\rm far}$。局部物理修正和原点项在差中严格相消。取固定权 $s=3/4$。在 $\lambda<\xi<2\lambda$ 上，只有 Poisson 指标 $m=1$ 活跃，因此

$$
D_s(\mathcal S E_{\rm near})^2
=\int_\lambda^{2\lambda}\xi^{2s}|E_{\rm near}(\xi)|^2d\xi.
\tag{BES34}
$$

<a id="eq-BES34"></a>

由 BES26 和 $\sum|e_j|\le2$，

$$
|E_{\rm near}(\xi)|\le C_Nc^{-2N-2}(1+v)^{-1/2}.
$$

而 $d\xi=v\,dv/(\omega^2\xi)$，故

$$
\int_\lambda^{2\lambda}\frac{d\xi}{1+v}
\le\frac1{\omega^2\lambda}
\int_0^{\sqrt3c}\frac{v}{1+v}dv
\le\frac{\sqrt3c}{\omega^2\lambda}
\le C\lambda^{-1}.
\tag{BES35}
$$

<a id="eq-BES35"></a>

因此

$$
D_s(\mathcal S E_{\rm near})
\le C_N\lambda^{s-1/2}c^{-2N-2}
\le C_N\lambda^{s-4N-9/2}.
\tag{BES36}
$$

<a id="eq-BES36"></a>

远带 BES31 给

$$
|E_{\rm far}(\xi)|\le
C_N\frac{\lambda^{2N+2}}{\xi^{6N+7}}\mathbf1_{\xi\ge2\lambda}.
\tag{BES37}
$$

<a id="eq-BES37"></a>

在 $h=e^{-y}>\lambda$ 上，其全部 Poisson 和绝对收敛，且

$$
\left|\sum_{m\ge1}E_{\rm far}(mh)\right|
\le C_N\lambda^{2N+2}h^{-6N-7}\sum_{m\ge1}m^{-6N-7}
\le C_N'\lambda^{2N+2}h^{-6N-7}.
$$

完整平方（含所有 $m\ne n$ 的交叉项）由这一个绝对和上界控制，得到

$$
D_s(\mathcal S E_{\rm far})^2
\le C_N\lambda^{4N+4}\int_\lambda^\infty h^{2s-12N-14}\,dh
\le C_N\lambda^{2s-8N-9}.
\tag{BES38}
$$

<a id="eq-BES38"></a>

论文 `eff:exterior-fractional`（旧 PT13） 在固定 $s=3/4$ 给
$\|\mathcal X\ell\|\le8\lambda^{1/4}D_{3/4}(\ell)$。代入 BES36、BES38，两个误差分别都是

$$
\|\mathcal X\mathcal S E_{\rm near}\|
+\|\mathcal X\mathcal S E_{\rm far}\|
\le C_N\lambda^{-4N-7/2}.
\tag{BES39}
$$

<a id="eq-BES39"></a>

PT13 保留阿基米德、全部素数幂与两个负极点；对误差用其完整算子范数并没有遗漏输出通道之间的交叉。偶化及原中心投影是收缩。于是 BES2—BES4 全部得到证明。

<a id="sec-7-57-7"></a>
