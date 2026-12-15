# B3-O1 路线 A/B 续作：统一认证、保留中心计数的滤波与真实伸缩比较

**范围与状态。** 本文接续 T12，研究真实 \(K_\lambda=C_\lambda^2\)，不改变 B3-O1 的验收目标。固定 main 为 03f06276326ba2ba8dbd99195a6a3366565e2fd0；T12 是另行交付、尚未推送的作者稿。新增综合记录 **T13 / SB-B3-AB-CONTINUATION** 的下述无条件部分为 proved_pending_review。**本次记录仍未证明实际 \(U_n(\lambda)\) 收敛或不收敛，未求出任何参数类上的结构性 \(u_\lambda\)。**

新增内容有两条相互配合的线索。其一，把 T12 的逐参数、逐层认证提升为从有限 Euler 数据构造的大测度紧参数类及统一精度表，准确判定路线 B 的零质量条件。其二，利用真实 Hankel 关系构造有限余维等距滤波：它对严格中心计数的影响由秩精确控制，同时消去真实伸缩修正的前若干 Taylor 项，给出超小窗口上的跨参数、跨层计数比较。后一个比较仍含真实窄窗质量，不能删除该项而宣布得到极限。

## 1. 固定对象及直接复用的输入

所有空间取复数域，内积对第二变元线性。原测度为 \(du\)，
\[
 C_\lambda=P_\lambda F_2P_\lambda,\qquad
 F_2=(I-D)^{-1}F_0(I-D),\quad Df(u)=f(2u),
 \qquad K_\lambda=C_\lambda^2 .
\tag{AB1}
\]
\(F_0\) 的核为 \(2\cos(2\pi uv)\)。T1 的自伴、紧性、范数收敛 Euler 表示，T4 的有限多项式近似，T9 的共振集结论，以及 T10 的外窗预算均按原量词复用。

记 \(s_n=2^{-n},r_n=2^{-n/2},w_n=2^{-n/30},\alpha_\lambda=\lambda^2/2\)。对 \(n\ge60\)，
\[
 U_n=s_n\#\{s_n<\mu_j\le s_n(1+w_n)\},\qquad
 |s_nN_\lambda(s_n)-\alpha_\lambda-U_n|\le e_{\Lambda,n}\to0
\tag{AB2}
\]
对 \(0<\lambda\le\Lambda\) 一致。本文不把这条既有接口重新计为新证明。

T12 的真实有限块记为 \(F_{n,\lambda}=F^+_{n,\lambda}\oplus F^-_{n,\lambda}\)，其有限 Euler 近似记为 \(\widehat F_{n,T}(\lambda)\)，
\[
 \|\widehat F_{n,T}-F_{n,\lambda}\|\le\delta_T,
 \quad\delta_T=4(1+\sqrt2)2^{-(T+1)/2},\quad T\ge n+8,
\]
\[
 n_+(F_{n,\lambda})=N_\lambda(s_n),\qquad
 \dim\ker F_{n,\lambda}=z_n(\lambda):=\dim\ker(K_\lambda-s_nI).
\tag{AB3}
\]
这些矩阵的有效维数只依赖 \(n,\Lambda\)，条目由有限多项式矩及可逆补块给出。T12 §§2—5 的证明事实上对所有整数 \(n\ge1\) 原样成立：其中 \(n\ge60\) 仅服务于后来调用的外窗 (AB2)，不进入补块的 \(q=(1+\sqrt2)/8<1/3\) 预算。以下参数集构造在所有 \(n\ge1\) 使用这一直接扩展；涉及 \(U_n\) 时仍取 \(n\ge60\)。

置
\[
 W_{n,T}(\lambda)=\operatorname{rank}
 \mathbf1_{[-\delta_T,\delta_T]}(\widehat F_{n,T}(\lambda)),
 \qquad \vartheta_n=s_nz_n .
\tag{AB4}
\]
T12 已证明：每个固定 \(n,\lambda\)，\(W_{n,T}\) 在充分大 \(T\) 后恰等于 \(z_n\)。本文不将这条逐层结论误作已有统一深度。

## 2. 路线 B 的零质量条件：精确必要充分性

**命题 T13(a)。** 对每个固定 \(\lambda>0\)，
\[
 \exists(T_n)_{n\ge1},\ T_n\ge n+8,\quad
 s_nW_{n,T_n}(\lambda)\longrightarrow0
 \quad\Longleftrightarrow\quad
 \vartheta_n(\lambda)\longrightarrow0 .
\tag{AB5}
\]
事实上对任意 \(T\ge n+8\)，都有 \(W_{n,T}\ge z_n\)。

**证明。** 将真实有限矩阵与近似矩阵的本征值按同一顺序排列。由范数扰动界，每个对应真实零值的近似值都落在闭窗 \([-\delta_T,\delta_T]\)，故 \(W_{n,T}\ge z_n\)，给出必要性。反向对每个 \(n\) 取 T12 保证存在的充分大 \(T_n\)，使 \(W_{n,T_n}=z_n\)，即可。证毕。

(AB5) 是关于存在精度序列的数学等价，不是对共振层可执行的停止算法；其中 \(T_n\) 可以依赖未知的非零谱距。它明确了路线 B 第一项在一般参数上的障碍：加深精度不能消除真实的 \(\vartheta_n\)。另一方面，\(\vartheta_n\to0\) 也不意味着 \(U_n\) 收敛；它只消除了第三种分配中的精确相等质量。

## 3. 从有限 Euler 数据构造非共振参数类及统一精度表

固定有理数 \(0<a<b\)，取 \(\Lambda=b\)，并固定有理数 \(0<\epsilon<b-a\)。本节的长度和“几乎处处”均指参数 \(\lambda\) 的 Lebesgue 测度。定义可认证的开集
\[
 \mathcal O_{n,T}
 =\{\lambda\in(a,b):
       \widehat F_{n,T}(\lambda)^2-\delta_T^2 I>0\}.
\tag{AB6}
\]
矩阵严格正定等价于全部近似本征值的绝对值严格大于 \(\delta_T\)，所以它正是 T12 的严格间隙判据；由 (AB3)，
\[
 \mathcal O_{n,T}\subset\mathcal R_n^c,\qquad
 \bigcup_{T\ge n+8}\mathcal O_{n,T}=(a,b)\setminus\mathcal R_n .
\tag{AB7}
\]
这里不要求 \(\mathcal O_{n,T}\) 随 \(T\) 单调。

**定理 T13(b)。** 只用 T12 的有限 Euler 矩阵和严格有限区间认证，可以依序构造整数 \(T_n\ge n+8\) 和有限个有理端点闭区间的并 \(G_n\subset(a,b)\)，使
\[
 |[a,b]\setminus G_n|<\epsilon\,2^{-n},\qquad
 \inf_{\lambda\in G_n}
 \lambda_{\min}\big(\widehat F_{n,T_n}(\lambda)^2-\delta_{T_n}^2I\big)>0.
\tag{AB8}
\]
于是
\[
 \mathcal J_{a,b,\epsilon}:=\bigcap_{n\ge1}G_n
 \subset [a,b]\setminus\mathcal R,\qquad
 |\mathcal J_{a,b,\epsilon}|\ge b-a-\epsilon>0 .
\tag{AB9}
\]
此紧集的每个参数、每一层均有
\[
 W_{n,T_n}(\lambda)=0,\qquad
 k_n(\lambda):=n_+(\widehat F_{n,T_n}(\lambda))
              =N_\lambda(s_n).
\tag{AB10}
\]
同一精度序列还满足：对几乎每个 \(\lambda\in[a,b]\)，(AB10) 对全部充分大 \(n\) 成立。对该几乎处处结论，允许起始层依赖 \(\lambda\)。

**有限区间认证与构造规则。** 固定一次所有整数、有限有理区间族及有限区间运算证书的有效枚举。对每个 \(n\)，交错检验 \(T\ge n+8\) 与这些有限区间族，取第一个同时通过长度条件与严格正定证书的候选作为 \((T_n,G_n)\)。采用交错枚举，不能在某个永远失败的候选上无限等待。

此处“通过严格正定证书”有具体有限含义。T12 的嵌套正交多项式矩阵只含有理运算、正数平方根、\(\pi\) 及在本范围有严格逆预算的有限矩阵逆。这些条目在 \([a,b]\) 上为可计算的实解析函数。可以给出有限有理分割，在每段上用带外包误差的区间运算严格证明 (AB6) 矩阵的全部顺序主子式为正；Gram–Schmidt 的平方根分母与逆矩阵分母亦须同时认证。Sylvester 判据给出所需正定性。若一个闭区间上的真实正定下界为正，继续细分并提高精度会得到这种有限证书。这里说明的是可终止构造的数学依据，没有声称已经运行所需巨大矩阵或交付实际数值证书。

**存在性与终止性证明。** 固定 \(n\)。T9 保证 \(\mathcal R_n\cap[a,b]\) 有限。删去这些点和两个端点的充分短开邻域，可得紧集 \(L\subset(a,b)\setminus\mathcal R_n\)，且 \(|L|>b-a-\epsilon2^{-n}\)。在固定正交多项式坐标中，\(F_{n,\lambda}\) 连续：它是连续有限矩阵 \(\widehat F_{n,T}\) 的一致范数极限。故 \(L\) 上真实谱距有严格正下界。

取一个充分大的共同 \(T\)，使 \(2\delta_T\) 小于该下界，则 \(L\subset\mathcal O_{n,T}\)。在此开集中选有限有理闭区间并 \(G\)，仍满足长度条件。其严格正定性在紧集上有正裕量，所述有限区间程序终会认证。因此有效枚举终止，得到 (AB8)。

每个 \(G_n\) 为紧集，且由并集测度界，
\[
 \left|\bigcup_{n\ge1}([a,b]\setminus G_n)\right|
 \le\sum_{n\ge1}\epsilon2^{-n}=\epsilon .
\]
这证明 (AB9) 及非空性。由 (AB6)—(AB7) 得 (AB10)。最后
\(\sum_n|[a,b]\setminus G_n|<\infty\)，第一 Borel–Cantelli 引理使几乎每个参数只在有限多个补集中，证明几乎处处断言。这里不需要独立性。证毕。

例如 \(\mathcal J_{1,2,1/2}\) 是明列构造的非共振参数类，测度至少 \(1/2\)。其定义不以未知 \(u_\lambda\) 或未知真谱作为算法输入。**这只完成路线 A 的非空参数类和认证精度前提，没有完成该类上的正指数极限。** 也未给出任何熟悉的指定常数（如 \(\lambda=1\)）属于该集的证明。

与 T12 相比，新处在于 \(T_n\) 对整个构造参数集共同适用，并对几乎每个参数最终适用；不是先给定任意 \(\lambda\) 再逐层追踪未知谱距。本节没有多项式时间、实用维数或显式增长率承诺。

## 4. 真实伸缩的正边界项恒等式

沿用 T9 的酉映射
\[
 (V_\lambda f)(x)=\sqrt{\lambda e^{-x}}f(\lambda e^{-x}),\qquad
 H_\lambda=V_\lambda C_\lambda V_\lambda^*
 \quad\text{on }L^2((0,\infty),dx).
\tag{AB11}
\]
令 \(S_t f(x)=\mathbf1_{x>t}f(x-t)\)，\(P_t=\mathbf1_{(0,t)}\)，\(t\ge0\)。则
\[
 H_{\lambda e^{-t/2}}=H_\lambda S_t=S_t^*H_\lambda ,
\]
\[
 H_{\lambda e^{-t/2}}^2
 =S_t^*H_\lambda^2S_t
 =H_\lambda^2-H_\lambda P_tH_\lambda\le H_\lambda^2 .
\tag{AB12}
\]

**证明。** 对 T9 的有限 Euler 核，
\[
 h_{N,\lambda}(z)=\lambda e^{-z/2}
 \left[\sum_{k=0}^N\cos(2\pi2^k\lambda^2e^{-z})
              -\cos(\pi\lambda^2e^{-z})\right],
\]
有 \(h_{N,\lambda}(z+t)=h_{N,\lambda e^{-t/2}}(z)\)。合法换元给出第一式，再按 T1 的算子范数收敛取极限。因 \(H_\lambda S_t\) 自伴且 \(S_tS_t^*=I-P_t\)，
\[
 (H_\lambda S_t)^2
 =(H_\lambda S_t)(S_t^*H_\lambda)
 =H_\lambda(I-P_t)H_\lambda ,
\]
也等于 \((H_\lambda S_t)^*(H_\lambda S_t)=S_t^*H_\lambda^2S_t\)。证毕。

取 \(L=\ln2\)，将 T12 (CI30) 写在同一对数空间上，得
\[
 H_{\lambda/\sqrt2}=2^{-1/2}(H_\lambda+\mathcal G_\lambda),
\quad
 g_\lambda(z)=\lambda e^{-z/2}
       [2\cos(\pi\lambda^2e^{-z})-\cos((\pi\lambda^2/2)e^{-z})],
\tag{AB13}
\]
其中 \(\mathcal G_\lambda\) 的 Hankel 核为 \(g_\lambda(x+y)\)。于是
\[
 H_\lambda\mathcal G_\lambda+\mathcal G_\lambda H_\lambda
       +\mathcal G_\lambda^2
 =H_\lambda(I-2P_L)H_\lambda .
\tag{AB14}
\]
(AB12) 的平方差是正的，但 (AB14) 的中心修正不是由此定号的：\(I-2P_L\) 有两种符号。尤其 \(P_L\) 是无限秩，不能将真实参数伸缩当成离散 Hankel 移一格的秩一扰动。

## 5. 有限余维等距滤波：严格中心计数的秩预算

下面直接证明所用经典 Hankel/内函数移位机制，避免用任意 Schatten 小误差替代严格中心控制。

对 \(\beta>0\)，定义有界算子
\[
 B_\beta=I-2\beta\int_0^\infty e^{-\beta t}S_t\,dt,
 \qquad
 (B_\beta f)(x)=f(x)-2\beta\int_0^x e^{-\beta(x-y)}f(y)\,dy .
\tag{AB15}
\]
令 \(e_\beta(x)=e^{-\beta x}\)，不作归一化。\(B_\beta\) 是等距算子，其值域为 \(e_\beta^\perp\)。它们彼此交换，并对所有 \(\lambda\) 满足 \(H_\lambda B_\beta=B_\beta^*H_\lambda\)。

为核对等距性，置 \(R_\beta=\int_0^\infty e^{-\beta t}S_tdt\)。其积分核直接给出
\(R_\beta+R_\beta^*=2\beta R_\beta^*R_\beta\)，故 \(B_\beta^*B_\beta=I\)。
解 \(B_\beta^*f=0\)：令
\(q(x)=\int_x^\infty e^{-\beta(y-x)}f(y)dy\)，则 \(f=2\beta q\) 且 \(q'=\beta q-f=-\beta q\)，所以核恰为 \(\mathbb C e_\beta\)。等距像闭，遂得值域陈述。卷积交换给出各 \(B_\beta\) 交换；T9 的 \(H_\lambda S_t=S_t^*H_\lambda\) 在范数可积的式 (AB15) 中给出 intertwining。以上求导只用于这个普通指数卷积，不对原分布核求导。

取
\[
 \beta_j=2j+\tfrac12,\qquad
 B^{(m)}=\prod_{j=0}^{m-1}B_{\beta_j},\qquad
 \mathscr P_m=\text{projection onto }
       \operatorname{span}\{e_{\beta_0},\ldots,e_{\beta_{m-1}}\},
 \quad B^{(0)}=I .
\tag{AB16}
\]
则
\[
 (B^{(m)})^*B^{(m)}=I,\qquad
 B^{(m)}(B^{(m)})^*=I-\mathscr P_m,\qquad
 H_\lambda B^{(m)}=(B^{(m)})^*H_\lambda .
\tag{AB17}
\]
确切地，
\[
 B_\beta^*e_\gamma=\frac{\gamma-\beta}{\gamma+\beta}e_\gamma .
\tag{AB18}
\]
因此 \(\operatorname{Ran}B^{(m)}\) 垂直于所列 \(m\) 个线性无关指数函数。等距算子的余维在有限乘积下相加，故恰为 \(m\)，证明 (AB17)。在原坐标中，\(\mathscr P_m\) 正是低次偶多项式
\(\operatorname{span}\{1,u^2,\ldots,u^{2m-2}\}\) 的正交投影经 \(V_\lambda\) 的像；它不是 T12 的大有效块 \(E_{n+5}\)。

**定理 T13(c)。** 定义真实滤波后的自伴紧算子及其平方
\[
 H_\lambda^{(m)}=H_\lambda B^{(m)},\qquad
 K_\lambda^{(m)}=(H_\lambda^{(m)})^2
 =H_\lambda^2-H_\lambda\mathscr P_mH_\lambda .
\tag{AB19}
\]
对所有 \(\lambda>0,m\ge0,t>0\)，
\[
 0\le N_\lambda(t)-N_\lambda^{(m)}(t)\le m .
\tag{AB20}
\]
若 \(U_n^{(m)}\) 用 \(K_\lambda^{(m)}\) 按 (AB2) 的同一严格/非严格端点定义，则
\[
 |U_n^{(m)}-U_n|\le m2^{-n},\qquad
 \left|\dim\ker(K_\lambda^{(m)}-s_nI)-z_n(\lambda)\right|\le m .
\tag{AB21}
\]
特别地，对任意整数序列 \(m_n=o(2^n)\)，两种上侧份额之差趋零，具有同一聚点集与同一收敛性，包括真实共振参数。

**证明。** (AB17) 给自伴性及 (AB19)。减项为正且秩至多 \(m\)，极小极大原理给 (AB20)，严格阈值处仍成立。把计数差记为 \(\xi_m(t)\in[0,m]\)；窗口计数的差恰为
\(s_n[\xi_m(s_n)-\xi_m(s_n(1+w_n))]\)，其绝对值至多 \(s_nm\)，而不是必须取 \(2s_nm\)。核维数界由两个算子之差的秩预算得出：一个核与扰动核相交的余维至多 \(m\)，交换二者得到双边界。证毕。

这是有限秩正差的精确后果，不依赖 \(\delta\to0\) 或阈值不在谱上。它给出了可合法用于中心问题的替换操作；T12(c) 所排除的任意快无符号扰动推理并不适用于这种有明确秩预算的替换。

## 6. 精确消去伸缩修正的低次项与超小窗比较

\(\mathcal G_\lambda\) 有按迹范数绝对收敛的展开
\[
 \mathcal G_\lambda
 =\sum_{j=0}^\infty d_j(\lambda)\,
       e_{\beta_j}\langle e_{\beta_j},\,\cdot\,\rangle,\qquad
 d_j(\lambda)=
 \lambda\frac{(-1)^j(\pi\lambda^2)^{2j}}{(2j)!}(2-2^{-2j}).
\tag{AB22}
\]
因为 \(\|e_{\beta_j}\|^2=(4j+1)^{-1}\)，阶乘级数给出迹范数绝对收敛。由 (AB18)，
\[
 \mathcal G_\lambda B^{(m)}
 =\sum_{j\ge m}d_j(\lambda)b_m(\beta_j)\,
      e_{\beta_j}\langle e_{\beta_j},\,\cdot\,\rangle ,
\quad
 b_m(\beta_j)=\prod_{\ell=0}^{m-1}
          \frac{2(j-\ell)}{2(j+\ell)+1}\in(0,1]\quad(j\ge m).
\tag{AB23}
\]
前 \(m\) 项被**精确**消去。剩余项的 \((-1)^j\) 符号仍保留；正的乘子不能把交错项变成定号尾。

令 \(\mathcal G_{\lambda,[m]}\) 为前 \(m\) 项。原坐标的实 Taylor 余项、区间积分算子范数及等距性给
\[
 \|\mathcal G_\lambda B^{(m)}\|
 =\|(\mathcal G_\lambda-\mathcal G_{\lambda,[m]})B^{(m)}\|
 \le\eta_{\Lambda,m}:=
 3\Lambda\frac{(\pi\Lambda^2)^{2m}}{(2m)!},
 \qquad 0<\lambda\le\Lambda .
\tag{AB24}
\]
此处 \(m\ge1\)；\(m=0\) 不需要该预算。常数 3 同时控制两个余弦修正，系数 2 不能遗漏。

由 (AB13) 和同一 \(B^{(m)}\)，有精确滤波关系
\[
 H_{\lambda/\sqrt2}^{(m)}
 =2^{-1/2}\big(H_\lambda^{(m)}
                    +\mathcal G_\lambda B^{(m)}\big).
\tag{AB25}
\]
因此对 \(n\ge1\)、\(\eta=\eta_{\Lambda,m}<r_n\)，奇异值范数扰动与 (AB20) 给出
\[
 N_\lambda((r_n+\eta)^2)-m
 \le N_{\lambda/\sqrt2}(s_{n+1})
 \le N_\lambda((r_n-\eta)^2)+m .
\tag{AB26}
\]
证明中先在两个滤波后算子上使用阈值 \(r_n\) 的奇异值夹逼，再对两边各用 \(0\le N-N^{(m)}\le m\)。不要求有符号算子的单个本征值分支连续或简单，也不能将此式的 \(n+1\) 改成 \(n\)。

进一步定义真实窄窗质量
\[
 \mathcal Q_{n,m}(\lambda)=2^{-n}
 \operatorname{rank}\mathbf1_{[(r_n-\eta_{\Lambda,m})^2,\,
                              (r_n+\eta_{\Lambda,m})^2]}(K_\lambda).
\tag{AB27}
\]
使用闭窗安全包含全部端点与精确中心重数。由 (AB26)，
\[
 \left|2^{-n}N_\lambda(s_n)
             -2^{-n}N_{\lambda/\sqrt2}(s_{n+1})\right|
 \le m2^{-n}+\mathcal Q_{n,m}(\lambda).
\tag{AB28}
\]
故对 \(n\ge60\)，
\[
 |U_n(\lambda)-2U_{n+1}(\lambda/\sqrt2)|
 \le m2^{-n}+\mathcal Q_{n,m}(\lambda)
       +e_{\Lambda,n}+2e_{\Lambda,n+1}.
\tag{AB29}
\]
这里 \(\alpha_{\lambda/\sqrt2}=\alpha_\lambda/2\)，两边主体计数准确抵消。

例如取 \(m_n=\lceil n^2\rceil\)。由 \((2m)!\ge(2m/e)^{2m}\)，
\[
 \eta_{\Lambda,m}\le
 3\Lambda\left(\frac{e\pi\Lambda^2}{2m}\right)^{2m},
 \qquad m_n2^{-n}\to0,\qquad
 \frac{\eta_{\Lambda,m_n}}{r_nw_n}\to0 .
\tag{AB30}
\]
所以 (AB29) 的窗宽已远小于 T10 的外窗。还可以选更快的 \(m_n=o(2^n)\)，在明确秩损失下进一步缩小窗口。然而 \(\mathcal Q_{n,m_n}\) 的消失没有被 (AB30) 证明；特别 \(\mathcal Q_{n,m_n}\ge\vartheta_n\)。在 \(\mathcal R^c\) 上只知道每一层存在某个空窗，也没有证明 \(m=o(2^n)\) 的滤波能到达该窗。

**条件归约 Thm-CON。** 若对一类真实参数能另证
\(\mathcal Q_{n,m_n}(\lambda)\to0\) 且 \(m_n=o(2^n)\)，则 (AB29) 给出
\(U_n(\lambda)-2U_{n+1}(\lambda/\sqrt2)\to0\)。即使得到这一关系，它也是跨参数的递推；尚需边界值、收敛机制或其他结构，才能推出固定 \(\lambda\) 的极限。若相邻两个参数的极限均已经存在，关系才进一步迫使
\(u_{\lambda/\sqrt2}=u_\lambda/2\)。

## 7. 三类机制的实际进展和不能越过的断点

| 机制 | 本次记录严格得到 | 仍缺少的输入 |
|---|---|---|
| 路线 A/B 的有限矩阵与参数剔除 | (AB5) 精确零质量判据；(AB8)—(AB10) 构造正测度紧非共振类、统一精度表及几乎处处最终认证 | \(2^{-n}k_n(\lambda)\) 的结构性极限或真实不同聚点 |
| 真实伸缩与正边界差 | (AB12) 保留完整正边界项；(AB14) 明确中心修正来自 \(I-2P_{\ln2}\) | 边界差不是有限秩，中心修正无已证定号；正差不产生固定参数的跨层计数递推 |
| 有限内函数移位、Taylor 消去及有符号比较 | (AB19)—(AB30) 精确秩损失和超小窗比较，适用于共振与非共振参数 | \(\mathcal Q_{n,m_n}\to0\) 及能决定固定参数份额的递推边界/主项 |

本次记录没有再用“更高 Schatten 指数”作为中心符号结论。有限秩滤波把可忽略部分与仍必须控制的窄窗明确分开，后者仍是实际谱条件。

还需排除一种逻辑跳步：即使窄窗项消失、跨参数递推成立，也不能只凭参数计数单调性宣布固定参数收敛。作纯标量检验
\[
 \widetilde U_n(\lambda)=\alpha_\lambda
 \left[\tfrac12+\tfrac1{10}\sin\big(\pi(n+\log_2\lambda^2)\big)\right].
\]
它满足 \(0\le\widetilde U_n\le\alpha_\lambda\) 及精确关系
\(\widetilde U_n(\lambda)=2\widetilde U_{n+1}(\lambda/\sqrt2)\)。
同时 \(\alpha_\lambda+\widetilde U_n(\lambda)\) 随 \(\lambda\) 严格递增：置 \(x=\lambda^2\)，其导数是
\(\frac12[\frac32+\frac1{10}\sin\phi+\frac{\pi}{10\ln2}\cos\phi]\)，下界
\(\frac12[\frac32-\frac1{10}(1+\pi/\ln2)]>0\)。
但在 \(\lambda=2^{1/4}\) 处，偶数层为 \(3\alpha_\lambda/5\)、奇数层为 \(2\alpha_\lambda/5\)。这是对“递推加参数单调性”这一推理的标量反例，**不是任何真实算子的谱反例**；它说明还需要选择实际解的额外边界或符号结构。

原始文献核查提供两个额外限制。Gérard–Pushnitski 的 Schmidt 子空间次数公式要求所选 \(s\) 本身是奇异值，不能在一般非共振中心直接使用，也未给出本题的乘子内因子。Gérard–Grellier 的移位 Hankel 秩一平方差支持 §5 所采用的机制，但物理平移 \(S_{\ln2}\) 的缺陷是 \(L^2(0,\ln2)\)，必须和有限 Blaschke 等距算子区分。Pushnitski–Sobolev 的周期 Hankel 带函数定理要求其明确的周期核与 Fourier 系数条件，且严格单调性只针对非平带；本题尚无满足这些条件、并保留窄窗符号的实际表示。没有将任何这些文献当作已补齐的渐近输入。

## 8. 精确剩余命题与验收边界

**路线 A 的当前剩余命题。** 可直接选用已构造且非空的
\(\mathcal J_{1,2,1/2}\)，或另行更合适的真实参数类。需要独立确定 \(u_\lambda\)，并证明
\[
 \forall\lambda\in\mathcal J\ \forall\varepsilon>0\
 \exists n_0(\lambda,\varepsilon)\ \forall n\ge n_0:\quad
 |2^{-n}n_+(\widehat F_{n,T_n}(\lambda))
             -\alpha_\lambda-u_\lambda|<\varepsilon .
\tag{AB31}
\]
不能把左侧未知极限本身定义成结构性答案。(AB10) 只是认证整数；参数集非空、统一精度存在和几乎处处认证均不推出 (AB31)。

**路线 B 的当前剩余命题。** 零窗条件在上述参数集已恒为零，并对区间几乎每个参数最终为零。对于一般参数，(AB5) 表明仍要判定 \(\vartheta_n\to0\) 或保留原点质量直接分析。无论采用哪一种，都还须求出严格正指数的跨层极限或实际振荡分类。

**采用真实伸缩时的可检验目标。** 先明确选 \(m_n=o(2^n)\)，证明 (AB27) 的真实窄窗质量趋零；若做不到，要判定余下质量在符号两侧的分配。之后必须给出把跨参数关系 (AB29) 闭合为固定参数结论的额外输入，不能只将 (AB29) 改名为中心谱律。候选方向是对滤波后的真实指数展开作有符号边界渐近，或对有限 Euler 惯性提供跨层直接估计；两者都需要产生实际正负主项。

完成原目标还须给出
\[
 2^{-n}N_\lambda(2^{-n})\to\alpha_\lambda+u_\lambda,\qquad
 T_\lambda(2^{-n})-\alpha_\lambda n\to b_\lambda+u_\lambda .
\tag{AB32}
\]
这两式在 \(U_n\) 收敛后由 T10/audit_four 立即得到，本次记录不另计为新结果。如果原收敛命题为假，必须给真实 \(\lambda\) 或真实参数类及两条明确整数子列的不同极限。本文没有这样的反例。完整内窗测度、强 H3 例外集空性、B0 应用接口或 GAP2 均未被加作本次记录目标。

## 9. 来源

- [S1] [T1：Euler 与对合](sb-b1-euler-channels.md)，[T4：有限多项式](sb-b2-critical-ideal.md)。
- [S2] [T9/T10](sb-b3-jump-obstruction.md) §§2、4—5、8：真实 Hankel、共振及外窗；[T7/T8](sb-b3-dyadic-fine-law.md) 与[定量附录](sb-b3-dyadic-appendix.md)只在既有中心能量接口中复用。
- [S3] [T12](sb-b3-center-inertia.md) §§2—5、8.2：矩阵误差、逐层窗秩和真实伸缩；保留原作者稿，不将其当作已合入 main。
- [L1] P. Gérard, S. Grellier, [Multiple singular values of Hankel operators](https://arxiv.org/pdf/1402.1716v1), arXiv:1402.1716v1, 2014-02-07，§1.1 (1.3)、Theorem 1。有限内函数移位的经典背景；本题使用部分在 §5 直接证明。
- [L2] P. Gérard, A. Pushnitski, [Weighted model spaces and Schmidt subspaces of Hankel operators](https://arxiv.org/pdf/1803.04295v2), 2019-07-10，Theorems 1.5、1.9；只作候选机制与假设边界核查。
- [L3] A. Pushnitski, A. Sobolev, [Hankel operators with band spectra and elliptic functions](https://arxiv.org/pdf/2307.09242v2), 2024-06-14，Definition 1.1、Theorem 7.1、§6.7；未作为本题已满足假设的承重输入。

**最终数学状态：**T13 所列无条件命题有完整作者证明；(AB31)、实际窄窗消失及固定参数分裂仍开放。B3-O1、B3 保持 partially_proved。
