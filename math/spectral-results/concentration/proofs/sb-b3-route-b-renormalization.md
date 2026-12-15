# B3-O1 路线 B 续作：一次秩损失的迭代、固定重标定算子与临界窄窗判据

**范围和结论。** 本文接续 T13 §8 的“路线 B 的当前剩余命题”，保留 T12—T15 的全部已有结论。来源 main 固定为 `434f3e868dd84d15331d039f3f2e16a2eb70d82b`。新增综合记录 **T16 / SB-B3-ROUTE-B-RENORMALIZATION**。下述直接证明的恒等式、估计和等价命题标记为 `proved_pending_review`。**一般参数的精确重数消失、真实滤波窄窗消失、固定参数中心份额极限，仍未证明；没有得到真实振荡反例。**

本次记录并非再次提出“一步伸缩可能有用”：它证明任意多步真实伸缩只需支付一次有限秩代价，构造其实际范数极限与固定有限区间表示，并准确刻画亚宏观秩滤波能消去的窄窗尺度。这三项相互连接。最后逐一核对重数定理、解析小值集和矩阵 Cartan 三种可能闭合机制，记录实际不能越过的输入。

## 1. 对象、量词和已有接口

空间为复 Hilbert 空间，内积对第二变元线性。沿用 T13 的真实算子
\[
K_\lambda=C_\lambda^2,\quad H_\lambda=V_\lambda C_\lambda V_\lambda^*,
\quad (V_\lambda f)(x)=\sqrt{\lambda e^{-x}}f(\lambda e^{-x}),
\quad x>0,
\tag{RB1}
\]
原空间测度为 \(du\)，对数空间为 \(L^2((0,\infty),dx)\)。\(H_\lambda\) 紧且自伴，\(H_\lambda^2\) 与 \(K_\lambda\) 酉等价。定义
\[
a=2^{-1/2},\quad L=\ln2,\quad \lambda_k=a^k\lambda,
\quad s_n=2^{-n},\quad r_n=\sqrt{s_n},\quad
N_\lambda(t)=\operatorname{rank}\mathbf1_{(t,\infty)}(K_\lambda).
\tag{RB2}
\]
所有计数含代数重数；自伴情形即谱子空间维数。\(\lambda>0\) 固定，\(\Lambda\ge\lambda\) 是任意固定上界。涉及一致估计时量词为 \(0<\lambda\le\Lambda<\infty\)。

T13 (AB2)、T10 给出 \(n\ge60\) 时
\[
|s_nN_\lambda(s_n)-\alpha_\lambda-U_n(\lambda)|\le e_{\Lambda,n},
\quad \alpha_\lambda=\lambda^2/2,
\quad e_{\Lambda,n}\le E_\Lambda[(n+1)^22^{-n}+2^{-n/32}].
\tag{RB3}
\]
\(U_n\) 是原题严格大于 \(s_n\) 的上侧中心份额；不重新定义为未知极限。T13 (AB5) 已证明存在 Euler 精度序列使归一化闭零窗消失，当且仅当
\[
\vartheta_n(\lambda):=s_n\dim\ker(K_\lambda-s_nI)\longrightarrow0.
\tag{RB4}
\]
T13 的构造非共振类及几乎处处结果保留；它们尚不包含下文的更强窄窗结论。

本次记录直接使用 [T13 §§4—6](sb-b3-ab-continuation.md) 已证明的等距滤波。令 \(S_t f(x)=\mathbf1_{x>t}f(x-t)\)，
\[
\beta_j=2j+\tfrac12,\quad e_j(x)=e^{-\beta_jx},\quad
B^{(m)}=\prod_{j=0}^{m-1}\left(I-2\beta_j\int_0^\infty e^{-\beta_jt}S_t\,dt\right),
\quad H_\lambda^{(m)}=H_\lambda B^{(m)}.
\tag{RB5}
\]
\(m\ge1\)；\(B^{(m)}\) 是余维 \(m\) 的等距算子，\(H_\lambda^{(m)}\) 紧自伴并满足完整 Hankel 关系。若 \(\mathscr P_m=I-B^{(m)}(B^{(m)})^*\)，则
\[
(H_\lambda^{(m)})^2=H_\lambda^2-H_\lambda\mathscr P_mH_\lambda,
\qquad 0\le N_\lambda(t)-N_{(H_\lambda^{(m)})^2}(t)\le m.
\tag{RB6}
\]
只声称平方之差为有限秩；一般不能把 \(H_\lambda-H_\lambda B^{(m)}\) 当成有限秩。

真实伸缩修正 \(\mathcal G_\lambda\) 满足
\[
H_{\lambda/\sqrt2}=a(H_\lambda+\mathcal G_\lambda),\qquad
\|\mathcal G_\lambda B^{(m)}\|\le
\eta_{\lambda,m}:=\frac{3\lambda(\pi\lambda^2)^{2m}}{(2m)!}.
\tag{RB7}
\]
以下不把真实核当作普通逐点收敛函数，也不对原分布核求导。

## 2. 任意多步伸缩只支付一次秩损失

定义同一滤波下的累计修正
\[
\mathcal A_{\lambda,k}^{(m)}
=\sum_{j=0}^{k-1}a^{-j}\mathcal G_{\lambda_j}B^{(m)},\qquad
\zeta_{\Lambda,m}:=\frac{4\Lambda(\pi\Lambda^2)^{2m}}{(2m)!},
\tag{RB8}
\]
空和为零。**定理 T16(a)。** 对每个 \(m\ge1,k\ge0\)，
\[
a^{-k}H_{\lambda_k}^{(m)}=H_\lambda^{(m)}+\mathcal A_{\lambda,k}^{(m)},
\quad \|\mathcal A_{\lambda,k}^{(m)}\|\le\zeta_{\Lambda,m}.
\tag{RB9}
\]
累计修正有范数极限 \(\mathcal A_{\lambda,\infty}^{(m)}\)，且
\[
\|\mathcal A_{\lambda,\infty}^{(m)}-\mathcal A_{\lambda,k}^{(m)}\|
\le\zeta_{\Lambda,m}2^{-2mk}.
\tag{RB10}
\]

**证明。** 将 (RB7) 右乘同一个 \(B^{(m)}\)，除以 \(a^{j+1}\)，从 \(j=0\) 累加到 \(k-1\)，得到恒等式。必须在各层使用其真实参数 \(\lambda_j\)，而非每项都先放大到 \(\Lambda\)：
\[
a^{-j}\eta_{\lambda_j,m}
=\frac{3\lambda(\pi\lambda^2)^{2m}}{(2m)!}\,2^{-2mj}.
\]
几何级数和中 \(3/(1-2^{-2m})\le4\)，得 (RB9)；从 \(j=k\) 求尾和得 (RB10)。证毕。

若 \(\zeta=\zeta_{\Lambda,m}<r_n\)，则对**全部** \(k\ge0\)，
\[
N_\lambda((r_n+\zeta)^2)-m
\le N_{\lambda_k}(s_{n+k})
\le N_\lambda((r_n-\zeta)^2)+m.
\tag{RB11}
\]
这是任意多步但不含 \(km\) 的比较。

**证明。** 范数差不超过 \(\zeta\) 的两个紧算子，其同序奇异值相差不超过 \(\zeta\)。故 (RB9) 给出
\[
N_{(H_\lambda^{(m)})^2}((r_n+\zeta)^2)
\le N_{(H_{\lambda_k}^{(m)})^2}(a^{2k}s_n)
\le N_{(H_\lambda^{(m)})^2}((r_n-\zeta)^2).
\]
两端使用 (RB6)。下界只损失初始滤波的 \(m\)，上界只损失末端滤波的 \(m\)，没有中间层相加。\(a^{2k}s_n=s_{n+k}\)。严格阈值关系在等号处仍正确；后面的误差窗统一取闭窗。证毕。

记真实闭窗质量
\[
\mathcal Q^\zeta_{n,m}(\lambda)
=s_n\operatorname{rank}\mathbf1_{[(r_n-\zeta_{\Lambda,m})^2,
                                      (r_n+\zeta_{\Lambda,m})^2]}(K_\lambda).
\tag{RB12}
\]
由 (RB11)，
\[
\sup_{k\ge0}s_n|N_\lambda(s_n)-N_{\lambda_k}(s_{n+k})|
\le ms_n+\mathcal Q^\zeta_{n,m}(\lambda).
\tag{RB13}
\]
所有端点本征值已包括在右侧，不能改成开窗以删除精确重数。

再用 (RB3) 与 \(2^k\alpha_{\lambda_k}=\alpha_\lambda\)，得到
\[
|U_n(\lambda)-2^kU_{n+k}(\lambda_k)|
\le ms_n+\mathcal Q^\zeta_{n,m}(\lambda)
       +e_{\Lambda,n}+2^ke_{\Lambda,n+k}.
\tag{RB14}
\]
因此若实际存在 \(m_n=o(2^n)\) 使 \(\mathcal Q^\zeta_{n,m_n}\to0\)，则
\[
\sup_{0\le k\le\lfloor n/64\rfloor}
|U_n(\lambda)-2^kU_{n+k}(a^k\lambda)|\longrightarrow0.
\tag{RB15}
\]
确实 \(2^ke_{\Lambda,n+k}\le E_\Lambda[(n+k+1)^22^{-n}+2^{(31k-n)/32}]\)，在该范围一致趋零。对计数 (RB13) 不必限制 \(k\)；对 \(U\) 不能未经检验把外窗误差放大到任意 \(k\)。本节条件结论中的窄窗输入尚未验证。

## 3. 固定重标定算子及其精确有限区间表示

定义
\[
\mathcal T_\lambda^{(m)}
:=H_\lambda^{(m)}+\mathcal A_{\lambda,\infty}^{(m)}
=\lim_{k\to\infty}a^{-k}H_{a^k\lambda}^{(m)}.
\tag{RB16}
\]
该定义为实际算子的范数极限，不含未知中心极限。它紧、自伴，并继承 \(\mathcal T S_t=S_t^*\mathcal T\)；后一点由各 \(H^{(m)}\) 的 Hankel 关系直接取范数极限。

还可从原始余弦修正得到绝对迹范数收敛公式。约定 \(e\otimes e:f\mapsto e\langle e,f\rangle\)，置
\[
d_\ell(\lambda)
=\frac{\lambda(-1)^\ell(\pi\lambda^2)^{2\ell}}{(2\ell)!}
 (2-2^{-2\ell}),\qquad
b_m(\beta_\ell)=\prod_{h=0}^{m-1}\frac{2(\ell-h)}{2(\ell+h)+1}.
\tag{RB17}
\]
T13 的展开给出
\[
\mathcal A_{\lambda,\infty}^{(m)}
=\sum_{\ell=m}^\infty
\frac{d_\ell(\lambda)b_m(\beta_\ell)}{1-2^{-2\ell}}\,e_\ell\otimes e_\ell.
\tag{RB18}
\]
**证明。** 每一层修正右乘 \(B^{(m)}\) 正好消去 \(\ell<m\) 项。其余项在乘 \(a^{-j}\) 后多出 \(2^{-2\ell j}\)。\(\ell\ge m\ge1\)，故可求几何和；分母至少 \(3/4\)，\(0<b_m(\beta_\ell)\le1\)，且 \(\|e_\ell\otimes e_\ell\|_1=1/(2\beta_\ell)\)。阶乘保证双重级数绝对迹范数收敛，从而合法交换两次求和。证毕。

**定理 T16(b)。** 极限算子满足两种精确关系
\[
\mathcal T_{\lambda/\sqrt2}^{(m)}=a\mathcal T_\lambda^{(m)},
\qquad
\mathcal T_\lambda^{(m)}S_L=S_L^*\mathcal T_\lambda^{(m)}
=a\mathcal T_\lambda^{(m)}.
\tag{RB19}
\]
第一式对 (RB16) 的极限指标移一位即得。第二式使用
\(H_\mu^{(m)}S_L=a(H_\mu^{(m)}+\mathcal G_\mu B^{(m)})\)，将 \(\mu=a^k\lambda\) 并乘 \(a^{-k}\)；修正项范数按 (RB7) 趋于零。

令
\[
\mathcal E_a=\{g\in L^2(0,\infty):g(x+L)=ag(x)\text{ a.e.}\},
\qquad
(Ef)(x+jL)=\frac{a^j}{\sqrt2}f(x),\quad0<x<L,
\tag{RB20}
\]
其中 \(j=0,1,\ldots\)。\(E:L^2(0,L)\to\mathcal E_a\) 是满等距，因为 \(\sum_{j\ge0}a^{2j}=2\)。由 (RB19)，\(\operatorname{ran}\mathcal T\subset\mathcal E_a\)；由自伴性，\(\mathcal T\) 在 \(\mathcal E_a^\perp\) 上为零。因此
\[
\mathcal T_\lambda^{(m)}=E\mathcal R_\lambda^{(m)}E^*,
\qquad \mathcal R_\lambda^{(m)}=E^*\mathcal T_\lambda^{(m)}E
\quad\text{on }L^2(0,L).
\tag{RB21}
\]
这是真实且无逼近误差的单区间表示。\(L^2(0,L)\) 仍为无限维；没有因此得到显式本征值或中心谱律。尤其不能只因区间有限就断言其核连续、算子为 HS。

为固定滤波阶数，若 \(1\le p\le m\)，令 \(B_{p,m}=\prod_{j=p}^{m-1}B_{\beta_j}\)。从 (RB16) 取极限可得
\[
\mathcal T_\lambda^{(m)}=\mathcal T_\lambda^{(p)}B_{p,m}
=B_{p,m}^*\mathcal T_\lambda^{(p)},
\quad
(\mathcal T_\lambda^{(m)})^2
=(\mathcal T_\lambda^{(p)})^2-
\mathcal T_\lambda^{(p)}\mathscr P_{p,m}\mathcal T_\lambda^{(p)},
\tag{RB22}
\]
其中 \(\mathscr P_{p,m}=I-B_{p,m}B_{p,m}^*\) 是秩 \(m-p\) 投影，空乘积为 \(I\)。等距性、余维和平方恒等式与 (RB6) 完全相同。故以下**固定**核心与计数有意义：
\[
\mathcal K_\lambda^\circ=(\mathcal T_\lambda^{(1)})^2,
\quad N_\lambda^\circ(t)=\operatorname{rank}\mathbf1_{(t,\infty)}(\mathcal K_\lambda^\circ),
\quad
0\le N_\lambda^\circ(t)-N_{(\mathcal T_\lambda^{(m)})^2}(t)\le m-1.
\tag{RB23}
\]
由 (RB19)，\(\mathcal K_{a^k\lambda}^\circ=2^{-k}\mathcal K_\lambda^\circ\)，特别有
\(N_{a^k\lambda}^\circ(s_{n+k})=N_\lambda^\circ(s_n)\)。

与真实计数的误差有显式控制：若 \(\zeta_{\Lambda,m}<r_n\)，
\[
N_\lambda((r_n+\zeta)^2)-m
\le N_\lambda^\circ(s_n)
\le N_\lambda((r_n-\zeta)^2)+(m-1),
\]
\[
|s_nN_\lambda(s_n)-s_nN_\lambda^\circ(s_n)|
\le ms_n+\mathcal Q^\zeta_{n,m}(\lambda).
\tag{RB24}
\]
证明是将 \(\|\mathcal T_\lambda^{(m)}-H_\lambda^{(m)}\|\le\zeta\) 的奇异值比较与 (RB6)、(RB23) 接合。下界损失 \(m\)，上界损失 \(m-1\)；粗化后得第二式。

所以，**若真实窄窗条件成立**，固定参数的原目标等价于固定核心的计数目标：
\[
U_n(\lambda)\to u_\lambda
\quad\Longleftrightarrow\quad
s_nN_\lambda^\circ(s_n)\to\alpha_\lambda+u_\lambda.
\tag{RB25}
\]
两者之差由 (RB3)、(RB24) 趋零。这里的 \(u_\lambda\) 必须另行结构性求出；(RB25) 本身不提供其数值或存在性。它构造了原 AB29 所缺边界对象的一个具体候选，但其小谱渐近仍未完成。

## 4. 亚宏观滤波阶数的精确临界反集中判据

本节将“再选一个更大的 \(m_n\)”变成可检验的数学命题。固定 \(c>0,\Lambda>0\)，记
\[
\delta_{c,m}=\frac{c\Lambda(\pi\Lambda^2)^{2m}}{(2m)!},
\quad
Q^{(c)}_{n,m}(\lambda)
=s_n\#\{j:|\sqrt{\mu_j(\lambda)}-r_n|\le\delta_{c,m}\},
\tag{RB26}
\]
只在 \(\delta_{c,m}<r_n\) 时使用它。对每个 \(\epsilon>0\)，另定义
\[
A_{n,\epsilon}(\lambda)
=s_n\#\left\{j:
|\sqrt{\mu_j(\lambda)}-r_n|
\le r_n\exp(-\epsilon n2^n)\right\}.
\tag{RB27}
\]
**定理 T16(c)。** 对固定 \(\lambda\le\Lambda\)，下列条件等价：

1. 存在整数 \(m_n\ge1\)，\(m_n=o(2^n)\)，最终 \(\delta_{c,m_n}<r_n\)，且 \(Q^{(c)}_{n,m_n}(\lambda)\to0\)；
2. 对每个固定 \(\epsilon>0\)，均有 \(A_{n,\epsilon}(\lambda)\to0\)。

\[
\boxed{\ \exists m_n=o(2^n):Q^{(c)}_{n,m_n}(\lambda)\to0
\quad\Longleftrightarrow\quad
\forall\epsilon>0:\ A_{n,\epsilon}(\lambda)\to0\ }.
\tag{RB28}
\]
左侧总包含最终窗口有效性。此条件不依赖固定正前因子 \(c\) 或所选固定上界 \(\Lambda\)。特别地，T13 的 \(c=3\) 原窄窗与本次记录 \(c=4\) 全迭代窄窗，在“存在亚宏观秩日程”的层面完全等价。

**必要性证明。** 置 \(A=\pi\Lambda^2>0\)。对 \(m_n=o(2^n)\)，
\[
\log\frac{r_n}{\delta_{c,m_n}}
=\log((2m_n)!)-2m_n\log A-\log(c\Lambda)-\frac n2\log2.
\]
利用 \(\log((2m)!)\le2m\log(2m)\)，右侧正部不超过
\(O_{c,\Lambda}(m_n\log(m_n+1)+n+1)=o(n2^n)\)。最后一步由最终 \(m_n\le2^n\) 与 \(m_n/2^n\to0\) 得到。故对任意固定 \(\epsilon>0\)，最终
\(r_ne^{-\epsilon n2^n}\le\delta_{c,m_n}\)。闭窗包含关系给出 \(A_{n,\epsilon}\le Q^{(c)}_{n,m_n}\to0\)。

**充分性证明。** 对每个固定正整数 \(q\)，先取 \(m_n(q)=\lceil2^n/q\rceil\)。阶乘估计 \(\log(M!)=M\log M-M+O(\log(M+1))\) 给出
\[
\frac{1}{n2^n}\log\frac{r_n}{\delta_{c,m_n(q)}}
\longrightarrow\frac{2\log2}{q}.
\tag{RB29}
\]
因此最终 \(Q^{(c)}_{n,m_n(q)}\le A_{n,\log2/q}\to0\)。依次选严格递增整数 \(N_q\ge q\)，使所有 \(n\ge N_q\) 均满足
\(Q^{(c)}_{n,m_n(q)}\le1/q\)、\(\delta_{c,m_n(q)}<r_n/2\)、\(m_n(q)/2^n\le2/q\)。对充分大 \(n\)，令
\(q(n)=\max\{q\le n:N_q\le n\}\)，再取 \(m_n=m_n(q(n))\)。则 \(q(n)\to\infty\)，所以 \(m_n/2^n\to0\) 且 \(Q^{(c)}_{n,m_n}\to0\)。有限个初始 \(n\) 任意补定义。证毕。

这个对角日程仅为存在性构造；由于真实反集中输入未证，也没有给出其收敛模，不能称为已交付的可执行精度表。需要检验所有固定 \(\epsilon>0\)，而不是选一个极窄窗口证出一次结论。

一个更易使用但仍未验证的充分入口是：存在固定 \(C_\lambda<\infty\)，使
\[
s_n\#\{j:|\sqrt{\mu_j(\lambda)}-r_n|
                    \le r_ne^{-C_\lambda2^n}\}\longrightarrow0.
\tag{RB30}
\]
若它成立，明确选择 \(m_n=\lceil2^n/\sqrt n\rceil\) 即足够。事实上
\(\log(r_n/\zeta_{\Lambda,m_n})/(\sqrt n\,2^n)\to2\log2\)，故最终滤波窗包含于 (RB30) 的窗口，秩代价为 \(O(n^{-1/2})\)。这不是断言 (RB30) 已成立。

所有这些闭窗都包含精确共振质量：\(\vartheta_n\le A_{n,\epsilon}\)。所以 (RB28) 蕴含 (RB4)。反过来，现有论证只有精确重数消失，不能推出给定速度上的近共振质量消失。非共振给出每层某个正谱距，却不给出其与 \(e^{-\epsilon n2^n}\) 的比较。T14 的内窗弱极限 \(\alpha_\lambda\delta_0\) 也未控制这类随 \(n\) 缩小的集合。

## 5. 尝试闭合精确重数和窄窗的三种机制

### 5.1 紧支撑 Cauchy 变换的 Hankel 重数机制：直接模型不匹配

已核对 Yattselev，*On the multiplicity of singular values of Hankel operators whose symbol is a Cauchy transform on a segment*，JOT 61(2) (2009), 239–251，[原文](https://jot.theta.ro/jot/archive/2009-061-002/2009-061-002-002.pdf)，Theorems 2.1–2.2，pp.243–244。其符号为线段上测度的 Cauchy 变换加有理项；支撑为 \((-1,1)\) 内的紧集，测度辐角有界变差。有界重数及进一步的最终单重结论还带文中相应假设，不能只凭“紧 Hankel”调用。

这里可直接排除该类的酉等价替代。若 \(\operatorname{supp}\nu\subset[-\rho,\rho]\)，\(\rho<1\)，则 Cauchy 变换的 Hankel 系数满足
\[
|h_j|=\left|\int x^j\,d\nu(x)\right|
\le\|\nu\|\rho^j,\qquad
\sum_{j\ge0}(j+1)|h_j|^2<\infty.
\tag{RB31}
\]
无单位圆极点的有理项在圆周邻域解析，其相关 Fourier 系数也指数衰减（其 Hankel 部分亦可由有限秩说明）。故该离散 Hankel 模型为 HS。

T2 已证明真实 \(H_\lambda\) 非 HS。由 (RB6)，若 \(H_\lambda^{(1)}\) 为 HS，则 \(H_\lambda^2\) 为迹类，矛盾。又 (RB18) 为迹类，因此
\[
H_\lambda^{(1)}\notin\mathcal S_2,\qquad
\mathcal T_\lambda^{(1)}\notin\mathcal S_2,
\qquad \mathcal R_\lambda^{(1)}\notin\mathcal S_2.
\tag{RB32}
\]
这排除了上述直接模型对真实算子和固定核心的酉表示；没有排除支撑触及端点、分布符号或其他不属于该定理对象类的扩展。也未否定原目标 \(\vartheta_n\to0\)。

### 5.2 解析小值集 / Remez 机制：缺跨层复杂度和归一化

核对 Brudnyi，*On Local Behavior of Analytic Functions*，arXiv:math/9908105v1（1999-08-19），[原文](https://arxiv.org/pdf/math/9908105)，Theorems 1.1、1.9，Proposition 1.7、Remark 2.2 及 Corollary 1.10 的证明。其小值集界依赖共同复邻域中的解析性、Chebyshev 度和非零归一化；度可由相应 valency/Bernstein 指数控制。

T12 的每个固定 Euler 矩阵是有限解析表达式，但 \(n,T\) 同时增长时，没有得到共同复域上的范数、行列式非零基准和上述度的所需增长界。T9/T13 所证真实参数族是范数连续，不能用有限解析逼近就升级为共同复邻域解析。尤其余弦频率随 Euler 层增长，实轴范数收敛不提供复域一致控制。即使固定矩阵可用小值集估计，还须将参数坏集估计转成指定 \(\lambda\) 的 (RB27)；这一步也未完成。

### 5.3 矩阵 Cartan / 大可逆补块机制：尚无初始逆估计

核对 Jitomirskaya–Liu–Shi，*Anderson localization for multi-frequency quasi-periodic operators on* \(\mathbb Z^d\)，[arXiv:1908.03805](https://arxiv.org/pdf/1908.03805)，该预印本 **Lemma 3.4** 与 Appendix A（发表版的对应编号为 Lemma 3.5）。除复邻域一致上界外，该引理要求每一点删去至多 \(M\) 个坐标后补块有统一逆界，并要求一个初始逆范数坏集测度界；结论依赖这些常数。

T12 的外补块可逆用于构造有限 \(F\)，不等于 \(F\) 内已有满足上述条件的大可逆补块。T15 的精确消元将剩余问题集中到维数约 \(\alpha_\lambda2^n\) 的中心通道，仍未给出该通道内可删除的亚宏观坏块及其余块的逆界。因此不能用“已经做过 Schur 消元”替代 Cartan 的输入。即使得到可求和参数坏集，通常也先给出几乎处处结论，仍须单独处理用户要求的一般固定参数或保留其零质量。

以上三项是实际适用性检验，不是三个新结果记录。外部定理没有作为 (RB8)—(RB32) 证明的黑箱前提。严格参数单调性亦只给出定性交叉；本次记录未从 T9 的无初始区间零化结论推出统一本征值速度或重数上界。

## 6. 当前剩余命题与可直接衔接的后果

新增结果把路线 B 的伸缩分支压缩为两项具体问题：

**B-W（真实临界反集中）。** 对目标参数类的每个 \(\lambda\)，证明 (RB27) 对所有 \(\epsilon>0\) 趋零，或证明更强的 (RB30)。由 (RB28)，这与存在满足原 T13 (AB27) 的 \(m_n=o(2^n)\) 日程精确等价。若失败，须识别实际剩余质量及其符号；不能任意删除共振方向。

**B-C（固定核心的中心计数）。** 在 B-W 成立的参数上，对 (RB16)、(RB23) 这个具体算子，证明
\[
2^{-n}N_\lambda^\circ(2^{-n})\longrightarrow c_\lambda,
\qquad c_\lambda\text{ 由独立的结构公式确定},
\quad u_\lambda=c_\lambda-\lambda^2/2,
\tag{RB33}
\]
或给出实际不同子列及严格不同的极限。精确伸缩 (RB19) 改变参数，不能单独证明固定 \(\lambda\) 的 (RB33)；取 \(k\to\infty\) 的范数极限也不能自动与 \(n\to\infty\) 的移动阈值极限交换。

若 B-W 与 B-C 解决，(RB25) 立即完成中心份额，T13 (AB32) 的计数和能量后果随之成立：
\[
s_nN_\lambda(s_n)\to\alpha_\lambda+u_\lambda,
\qquad T(s_n)-\alpha_\lambda n\to b(\lambda)+u_\lambda.
\tag{RB34}
\]
其中 \(T\)、\(b\) 保持原文定义；这只是已有接口的条件推论，不另算新增定理。

若不采用伸缩分支，原路线 B 仍可直接证明 (RB4)，并在保留三向质量的情况下分析 T12 的真实正惯性或 [T15](sb-b3-route-a-center-channel.md) 的实际单通道三惯性。这一替代入口并不要求先证明更强的 B-W，但其正惯性极限同样开放。

本次记录没有为某个熟悉指定参数（例如 \(\lambda=1\)）认证 B-W，没有实际运行无限参数集构造或大矩阵数值谱。完整内分布、强 H3 例外集是否为空、B0 和 GAP2 未被额外加入目标。**路线 B 与 B3-O1 整体维持 `partially_proved`；新定理仅经作者自查，未进行独立数学复核。**
