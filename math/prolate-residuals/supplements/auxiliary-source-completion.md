# 原 0/4 源的双极点矩与增长 Euler 外场完成



本专题处理同一个普通 $dx$ 原始 prolate 算术像，不更换源、不假设底身份。两项主要结果分别补充临界权矩和窗口／素数集同时增长时的强外场极限；后者给出必须保留的完成算子及其准确局限。

## 固定对象与承重输入

令实 $\lambda>1$、$a=\log\lambda$、$I_a=(-a,a)$，$A_\lambda$ 为完整半局部 Weil 算子。源采用全阶数 $0,4$、物理测度 $du$、Fourier 核 $e^{-2\pi i u\xi}$：
\[
m_{j,\lambda}=\int_{-\lambda}^{\lambda}\varphi_{j,\lambda},\quad
f_\lambda=\frac{m_{0,\lambda}\varphi_{4,\lambda}
-m_{4,\lambda}\varphi_{0,\lambda}}{\sqrt{m_{0,\lambda}^2+m_{4,\lambda}^2}}.
\]
$\varphi_j,f_\lambda$ 在该源区间外置零；其有限 Fourier 身份只在区间内使用。相位按残差论文的 Hermite 极限选取。令
\[
q_\lambda=P_+\left(e^{x/2}\sum_{n\ge1}f_\lambda(ne^x)\right)\big|_{I_a},
\quad d_\lambda=\|q_\lambda\|,\quad b_\lambda=q_\lambda/d_\lambda,
\]
\[
\rho_\lambda=\langle b_\lambda,A_\lambda b_\lambda\rangle,\quad
r_\lambda=(A_\lambda-\rho_\lambda)b_\lambda,\quad R_\lambda=\|r_\lambda\|.
\]
$P_+$ 为 $x\mapsto-x$ 偶投影；内积第二变量线性。零延拓记 $\iota_a$，$X$ 是普通全线乘法 $x$。

唯一残差论文为 [Strong_Residual_Bound_Semilocal_Weil.tex](../papers/strong-residual.tex)。采用以下真实标签：eq:finite-fourier、eq:mori-leakage、app:hermite、npf:source-convergence、npf:image-norm、thm:sharp-upper／eq:sharp-upper。它们给强域及
\[
R_\lambda\le\|A_\lambda b_\lambda\|\le
M_\lambda=C_{\rm res}\lambda^{29/6}e^{-2\pi\lambda^2}
\]
（允许增大同一个常数），对所有充分大实参数成立；该渐近阈值未数值有效化。

设
\[
\alpha=\frac{16\,2^{1/4}}{\sqrt{33}},\quad
h(v)=\frac\pi2v^2(2\pi v^2-3)e^{-\pi v^2},\quad
k(x)=e^{x/2}\sum_{n\ge1}h(ne^x).
\]
Hermite 代入给 $f_\infty=\alpha h$。上述 npf:image-norm 的证明及 Gaussian 尾给
\[
\|\iota_aq_\lambda-\alpha k\|_2=O(\lambda^{-1/2}),\quad
d_\lambda=\alpha\|k\|_2+O(\lambda^{-1/2})>0,\quad
\iota_ab_\lambda\longrightarrow b_\infty:=k/\|k\|_2.
\tag{AOBS.S.1}
\]
$k$ 实偶、非零且两端超指数衰减。此处不把已有 $L^2$ 收敛提升为未经证明的临界加权收敛。

<a id="prop-AOBS-000002"></a>
## AOBS.000002：原源的临界双极点矩与单源 Fourier 均值

对 $u\in L^2(I_a)$ 定义
\[
M_\pm(u)=\int_{-a}^ae^{\pm x/2}u(x)\,dx,\qquad
(\Pi_a u)(x)=e^{x/2}M_-(u)+e^{-x/2}M_+(u).
\]
$\Pi_a$ 是完整两个极点的有界自伴算子；$\pi_a[u]=\langle u,\Pi_a u\rangle$。则随全实参数 $\lambda\to\infty$，
\[
M_+(q_\lambda)=M_-(q_\lambda)
=\frac{\alpha}{8}+O(\lambda^{-1/2}\log\lambda),
\tag{AOBS.000002.1}
\]
\[
M_+(b_\lambda)=M_-(b_\lambda)=m_\lambda
=m_*+O(\lambda^{-1/2}\log\lambda),\qquad
m_*=\frac1{8\|k\|_2}>0.
\tag{AOBS.000002.2}
\]
特别地，
\[
\pi_a[b_\lambda]=2m_\lambda^2\longrightarrow2m_*^2,\quad
\|\Pi_a b_\lambda\|^2=4m_\lambda^2(\sinh a+a),\quad
\lambda^{-1}\|\Pi_a b_\lambda\|^2\longrightarrow2m_*^2.
\tag{AOBS.000002.3}
\]
取 $P_{\lambda^2}=\{p:p\le\lambda^2\}$，$F_P$ 为 WS-NX-008 的真正半局部 Fourier 酉对合，$H_\lambda=F_{P_{\lambda^2}}\iota_ab_\lambda$。则 $H_\lambda\in D(X)$，且
\[
\langle H_\lambda,XH_\lambda\rangle
=\rho_\lambda-2m_\lambda^2\longrightarrow-2m_*^2.
\tag{AOBS.000002.4}
\]
这是单一原候选的实际均值，不是导数配对中消去极点后的均值。

### 证明

首先从已有 $L^2$ Hermite 估计推出本论证所需的一致估计。对 $j=0,4$，
$\|\varphi_{j,\lambda}-1_{[-\lambda,\lambda]}\Phi_j\|_2=O(\lambda^{-2})$。
其区间内 $L^1$ 误差至多 $\sqrt{2\lambda}$ 倍此数，故为 $O(\lambda^{-3/2})$；区间外 Hermite 尾指数小。两模式 Fourier 相位均为 $+1$，而在 $|v|\le\lambda$，
\[
\kappa_j\varphi_{j,\lambda}(v)
=\int_{-\lambda}^{\lambda}\varphi_{j,\lambda}(u)e^{-2\pi iuv}\,du,
\quad \widehat\Phi_j=\Phi_j,\quad
\kappa_j=\sqrt{\chi_j}=1+o(\lambda^{-N})
\]
对任意固定 $N$，最后一项由 eq:mori-leakage。比较两个 Fourier 积分并用一致有界的 $\Phi_j$，得到
$\sup_{|v|\le\lambda}|\varphi_{j,\lambda}(v)-\Phi_j(v)|=O(\lambda^{-3/2})$。
残差论文 npf:image-norm 证明已给系数误差 $O(\lambda^{-3/2})$，因此
\[
\sup_{0\le v\le\lambda}|f_\lambda(v)-\alpha h(v)|
\le C\lambda^{-3/2}=:\delta_\lambda.
\tag{AOBS.000002.5}
\]
这里只使用这个已推出的阶，不使用未经核验的 $O(\lambda^{-2})$ 一致源估计。

暂不取偶投影，记原像为 $q^0_\lambda$，其两个矩为 $J_\pm$。令 $t=e^x$，换元并交换有限求和（$n\le\lambda^2$）得精确式
\[
J_+=\int_{1/\lambda}^{\lambda}
 f_\lambda(v)H_{\lfloor\lambda v\rfloor}\,dv,\qquad
J_-=\int_{1/\lambda}^{\lambda}
 \lfloor\lambda v\rfloor\,\frac{f_\lambda(v)}v\,dv,
\tag{AOBS.000002.6}
\]
其中 $H_N=\sum_{n=1}^N n^{-1}$。例如第一式来自
$\sum_{n\le\lambda^2}n^{-1}\int_{n/\lambda}^{\lambda}f_\lambda(v)\,dv$；
第二式来自
$\sum_{n\le\lambda^2}\int_{n/\lambda}^{\lambda}f_\lambda(v)\,dv/v$。
无须 $\lambda$ 或 $\lambda^2$ 为整数。反射交换 $J_+,J_-$，故两个偶像矩均为 $(J_++J_-)/2$。

在第一式中以 $\alpha h$ 代替 $f_\lambda$ 的误差为
$O(\delta_\lambda\lambda\log\lambda)=O(\lambda^{-1/2}\log\lambda)$。
对 $v\ge1/\lambda$，
$H_{\lfloor\lambda v\rfloor}=\log(\lambda v)+\gamma+O((\lambda v)^{-1})$。
由 $h(v)=O(v^2)$ 于零点及其 Gaussian 尾，积分误差为 $O(\lambda^{-1})$。又
\[
h(v)=-\frac\pi2\frac d{dv}(v^3e^{-\pi v^2}),\quad
\int_0^\infty h(v)\,dv=0,\quad
\int_0^\infty h(v)\log v\,dv
=\frac\pi2\int_0^\infty v^2e^{-\pi v^2}\,dv=\frac18.
\]
把积分区间补成半轴时产生 $O(\lambda^{-3}\log\lambda)$ 及 Gaussian 尾，所以
$J_+=\alpha/8+O(\lambda^{-1/2}\log\lambda)$。

第二式不能用 $|\lfloor\lambda v\rfloor|\le\lambda v$ 后粗估，否则会破坏零积分消去。源是精确偶零积分，故
\[
J_-=-\lambda\int_0^{1/\lambda}f_\lambda(v)\,dv
-\int_{1/\lambda}^{\lambda}\{\lambda v\}\frac{f_\lambda(v)}v\,dv.
\tag{AOBS.000002.7}
\]
第一项为 $O(\lambda^{-2}+\delta_\lambda)$。第二项换成 $\alpha h$ 的误差至多 $2\delta_\lambda\log\lambda$。设 $g(v)=h(v)/v$；它在零点为零，$g'\in L^1(0,\infty)$。周期函数 $\{s\}-1/2$ 有有界周期原函数 $B(s)$，取 $B(0)=0$。分部积分给
\[
\left|\int_0^\infty(\{\lambda v\}-1/2)g(v)\,dv\right|
\le\frac{\|B\|_\infty}{\lambda}\|g'\|_1.
\]
补回 $(0,1/\lambda)$ 与 $(\lambda,\infty)$ 只产生 $O(\lambda^{-2})$ 及 Gaussian 尾。直接 Gaussian 积分给
\[
\int_0^\infty\frac{h(v)}v\,dv
=\frac\pi2\left(2\pi\frac1{2\pi^2}-3\frac1{2\pi}\right)=-\frac14.
\]
于是 $J_-=\alpha/8+O(\lambda^{-1}+\delta_\lambda\log\lambda)$。与 $J_+$ 平均即得 (1)，除以 (AOBS.S.1) 的同一个 $d_\lambda$ 得 (2)。

对实偶 $b_\lambda$，$\Pi_a b_\lambda=2m_\lambda\cosh(x/2)$，
$\pi_a[b_\lambda]=2m_\lambda^2$，且
$\int_{-a}^a\cosh^2(x/2)\,dx=a+\sinh a$，从而得到 (3)。

最后采用 [WS-NX-008 §6.2–6.3](euler-identifiability.md#ws-nx-008) 中对全部 $u\in D(A_\lambda)$ 已证明的强域身份 (WS-NX-008.11)–(WS-NX-008.12)，不是只引用其正则本征源的主定理。它给
\[
C_P\iota_au=\iota_a(A_\lambda u-\Pi_a u)+R_{P,a}u,\quad
XF_P\iota_au=F_P(C_P\iota_au-X\iota_au).
\tag{AOBS.S.2}
\]
其中 $R_{P,a}u$ 支撑于窗外。原源强域由 thm:sharp-upper，故 (S.2) 可用。与 $F_P\iota_ab_\lambda$ 配对，外场正交消失，得到
$\langle H_\lambda,XH_\lambda\rangle
=\rho_\lambda-\pi_a[b_\lambda]-\langle b_\lambda,Xb_\lambda\rangle$。
最后一项由偶性为零，$|\rho_\lambda|\le M_\lambda\to0$，即得 (4)。证毕。

<a id="prop-AOBS-000003"></a>
## AOBS.000003：同增窗口原源外场极限与完整强完成

令 $Y=\lambda^2$、$L=\log Y=2a$，$P=P_Y$。采用完整有限位外场
\[
(R_{P,a}u)(x)=-\int_{-a}^a
 \frac{e^{-|x-y|/2}}{1-e^{-2|x-y|}}u(y)\,dy
-\sum_{p\le Y}\sum_{k\ge1}(\log p)p^{-k/2}
 \{U(x+k\log p)+U(x-k\log p)\},\quad |x|>a,
\tag{AOBS.000003.1}
\]
在窗内置零，$U=\iota_au$。所有 $k\ge1$ 均保留，包括 $p^k>Y$。定义
\[
(Vf)(y)=\int_{-\infty}^0e^{z/2}f(y-z)\,dz
=e^{y/2}\int_y^\infty e^{-s/2}f(s)\,ds.
\]
这是普通全线 $L^2$ 上范数 $2$ 的 Volterra 算子。则在全实 $\lambda\to\infty$ 上，
\[
\lambda^{-1}1_{\{y>-a\}}(R_{P,a}b_\lambda)(L+y)
\longrightarrow -Vb_\infty(y)\quad\text{于 }L^2(\mathbb R),
\tag{AOBS.000003.2}
\]
左侧外场经反射后有相同极限。因此
\[
\lambda^{-2}\|R_{P,a}b_\lambda\|^2\longrightarrow
c_V:=2\|Vb_\infty\|^2\in(0,8],
\quad
\lambda^{-2}\|(X-\rho_\lambda)H_\lambda\|^2\longrightarrow c_V.
\tag{AOBS.000003.3}
\]
对未加完成项的缺陷 $D_{\rm raw}u=(X-\rho_\lambda)F_P\iota_au$，任何满足
$\|D_{\rm raw}b_\lambda\|\le k_\lambda R_\lambda$ 的非负数 $k_\lambda$ 必有
\[
k_\lambda\ge c\,\lambda^{-23/6}e^{2\pi\lambda^2}
\tag{AOBS.000003.4}
\]
对所有充分大 $\lambda$，$c>0$ 固定。若某个参数的残差为零，该不等式形式的有限系数估计根本不成立。

可用的完整替代接口是明确的有界完成算子
\[
\mathcal C_\lambda u
=F_P\{-\iota_a(Xu+\Pi_a u)+R_{P,a}u\},\qquad
\|\mathcal C_\lambda\|=O(\lambda).
\tag{AOBS.000003.5}
\]
对每个 $u\in D(A_\lambda)$ 有强恒等式
\[
(X-\rho_\lambda)F_P\iota_au-\mathcal C_\lambda u
=F_P\iota_a(A_\lambda-\rho_\lambda)u.
\tag{AOBS.000003.6}
\]
特别在原 $q_\lambda$ 上，右侧范数恰为 $d_\lambda R_\lambda$；没有遗漏分母或两个极点。

### 证明

令 $\vartheta(t)=\sum_{p\le t}\log p$。只采用无条件 PNT $\vartheta(t)\sim t$ 及 $\vartheta(t)=O(t)$；原始来源及完整使用版本见 [AOBS.000001 的证明](../../arithmetic-prolate/arithmetic-prolate.pdf#page=227)。分部积分给
\[
S(t):=\sum_{p\le t}\frac{\log p}{\sqrt p}
=\frac{\vartheta(t)}{\sqrt t}
+\frac12\int_2^t\frac{\vartheta(s)}{s^{3/2}}\,ds
\sim2\sqrt t,\qquad S(t)\le C\sqrt t.
\]
在 $(-\infty,0]$ 定义有限正测度
\[
\mu_Y=\sum_{p\le Y}\frac{\log p}{\sqrt{Yp}}\,
\delta_{\log(p/Y)}.
\]
总质量 $S(Y)/\sqrt Y\to2$；对固定 $z\le0$，分布函数
$\mu_Y((-\infty,z])=S(Ye^z)/\sqrt Y\to2e^{z/2}$。
其负尾一致被 $Ce^{z/2}$ 控制。由分布函数收敛及该紧性，
$\mu_Y$ 弱收敛到 $e^{z/2}1_{z\le0}\,dz$：可先在固定紧区间以阶梯函数逼近连续函数，再用尾界控制区间外。

对固定 $f\in L^2(\mathbb R)$，其卷积乘子
$\int e^{-itz}\,d\mu_Y(z)$ 逐点趋向
$(1/2-it)^{-1}$，且一致有界。因此 Plancherel 及支配收敛给
$\mu_Y*f\to Vf$ 于 $L^2$。算子范数不超过测度总质量，结合 (AOBS.S.1)，即使源随 $\lambda$ 变化也有
\[
\mu_{\lambda^2}*(\iota_ab_\lambda)\longrightarrow Vb_\infty
\quad\text{于 }L^2.
\tag{AOBS.000003.7}
\]
这一步不要求对移动源取得 Fourier 一致点值估计。

在右外区 $x=L+y>a$，$U(x+\log p)=0$。故 (1) 中 $k=1$ 的负向平移部分，除以 $\sqrt Y=\lambda$ 并平移后，恰为
$-1_{\{y>-a\}}(\mu_Y*U)(y)$。由 (7) 及
$1_{\{y>-a\}}\to I$ 强收敛于固定 $L^2$ 空间，该式趋向 $-Vb_\infty$。
这里使用源的紧性，而非把固定窗口估计中的常数当作一致常数。

其余项不能直接删去，需证明缩放后趋零。既有 WS-NX-008.5 的 Archimedean 外场界为 $2\sqrt2\pi$，与窗口无关。全部高次幂之算子范数至多
\[
2\sum_{p\le Y}\sum_{k\ge2}(\log p)p^{-k/2}
=2\sum_{p\le Y}\frac{\log p}{p(1-p^{-1/2})}=O(\log Y),
\]
最后由 $\vartheta(t)=O(t)$ 分部积分。除以 $\sqrt Y$ 后两者都趋零。平移和输出截断不增范数，故得到 (2)。因为原 $b_\lambda$ 偶且 (1) 保持反射，左外区反射后的极限完全相同；两外区支撑互斥，故范数极限为 $2\|Vb_\infty\|^2$。$V$ 的乘子 $(1/2-it)^{-1}$ 处处非零，$b_\infty$ 是单位非零向量，故 $c_V>0$；$\|V\|=2$ 给 $c_V\le8$。

由强身份 (AOBS.S.2)，
\[
(X-\rho_\lambda)H_\lambda
=F_P\{\iota_a(r_\lambda-Xb_\lambda-\Pi_a b_\lambda)
+R_{P,a}b_\lambda\}.
\]
内外支撑正交，且 $r_\lambda,\Pi_a b_\lambda$ 偶、$Xb_\lambda$ 奇，所以
\[
\|(X-\rho_\lambda)H_\lambda\|^2
=\|r_\lambda-\Pi_a b_\lambda\|^2+\|Xb_\lambda\|^2
+\|R_{P,a}b_\lambda\|^2.
\tag{AOBS.000003.8}
\]
前两项由 AOBS.000002 及 $\|Xb_\lambda\|\le a$ 为
$O(\lambda+a^2+M_\lambda^2)$，除以 $\lambda^2$ 趋零。这证明 (3)。于是未完成输出至少为 $c'\lambda$；结合 $R_\lambda\le M_\lambda$ 得 (4)。此下界只排除该未完成缺陷的低代价源估计，并不排除所有辅助观测器。

最后 $\|\Pi_a\|\le\|e^{x/2}\|^2+\|e^{-x/2}\|^2=4\sinh a=O(\lambda)$，
$\|X|_{I_a}\|\le a$。完整外场界为
$2\sqrt2\pi+2\sum_{p\le\lambda^2}\log p/(\sqrt p-1)=O(\lambda)$，
故 (5) 有界。对每个 $u\in D(A_\lambda)$，(S.2) 给左端强域资格；将 (5) 代入正好得到 (6)。在 $u=q_\lambda=d_\lambda b_\lambda$ 上的范数声明由 $\iota_a$ 与 $F_P$ 酉等距直接成立。证毕。

## 实际用途与未闭合接口

AOBS.000002 到达既有 $\tau<1/2$ 加权源结论未覆盖的临界权 $e^{\pm x/2}$，并量化两极点的强作用 $\asymp\sqrt\lambda$。AOBS.000003 将固定窗口外场分析推进到真实联合尺度 $a=\log\lambda$、$P=P_{\lambda^2}$ 及原 0/4 源；此时完整外场强作用 $\asymp\lambda$。只按内部有效位移删去外部高次幂会改变恒等式，虽然在所证明的缩放极限中其总误差确为 $o(\lambda)$。

完成式 (6) 是有用的完整 prime–pole 强接口，仍不是 A—G 所需的非负观测器。其左端作为缺陷的核等于 $\ker(A_\lambda-\rho_\lambda)$，而非已识别的 $G_\lambda$；$\rho_\lambda$ 甚至未被证明为本征值。把该式平方只能得到移位 Weil 算子的平方型，不能推出全底湮灭或一维核。本次记录没有把此代数重写另计主要命题，也没有将一阶缺陷范数当成 $D^*Dq_\lambda$ 的强估计。

同一外场极限中的两个方向与极点矩，进入 [WS-AO-001／AOBS.000004](../README.md) 的明确相对复形。该复形提供可核算的完成场及上同调；仍须新增真实算术约束，才能识别完整最低线。
