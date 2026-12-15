# B3-O1：中心计数的有符号有限维认证及其渐近断点

**对象与范围。** 本文只研究素数 2 的真实浓缩算子 \(K_\lambda=C_\lambda^2\)，参数 \(\lambda>0\)。固定来源为 `Lorie-nyan/RH@03f06276326ba2ba8dbd99195a6a3366565e2fd0`。新增综合记录为 **T12 / SB-B3-CENTER-INERTIA**，数学性质为无条件定理（其中另列一般对象类障碍及条件应用），检查状态为 `proved_pending_review`。T11 已用于另行交付、尚未合入本基线的 B0 稿，本文不占用该编号。

**验收结论：B3-O1 尚未完成。** 本文没有证明任何明列非空参数类上 \(U_n\) 的极限存在，也没有给出真实 \(K_\lambda\) 的两条不同极限子列。所得是一个实际可构造、有统一补空间逆预算的中心惯性认证定理，以及不允许从更强无符号误差推出中心份额的严格障碍。逐层有限认证不等于层数趋于无穷的谱律。

## 1. 继承的对象、已有结论与增量

所有空间为复 Hilbert 空间，内积对第二变元线性。在 \(H_\lambda=L^2((0,\lambda),du)\) 上，
\[
 C=C_\lambda=P_\lambda F_2P_\lambda,\qquad K=C^2,\qquad
 F_2=(I-D)^{-1}F_0(I-D),
\]
其中 \(Df(u)=f(2u)\)，\(F_0\) 的核为 \(2\cos(2\pi uv)\)。T1 已证明 \(C=C^*\)、\(\|C\|\le1\) 及其真实 Euler 范数展开。以下始终保留有限核中的伴随修正 \(-\cos(\pi uv)\)。

固定任意 \(\Lambda>0\)，令 \(0<\lambda\le\Lambda\)。复用 T4 的显式多项式算子 \(R_j=R_{j,\Lambda,\lambda}\)：
\[
\begin{split}
 h_\Lambda&=\max\{0,\lceil\log_4\Lambda\rceil\},\quad
 A_\Lambda=2\pi e\Lambda^2+h_\Lambda+2,\quad \kappa=1+\sqrt2,\\
 m_j&=\lceil2\pi e\Lambda^22^j\rceil+2^j+h_\Lambda,\qquad
 \epsilon_j=\kappa2^{-(j+1)/2},\\
 E_j&=\operatorname{span}\{1,u^2,\ldots,u^{2m_j-2}\},\qquad
 R_j=R_j^*=P_{E_j}R_jP_{E_j},\\
 \|C-R_j\|&\le\epsilon_j,\qquad m_j\le A_\Lambda2^j.
\end{split}\tag{CI1}
\]
这些是既有 T4，不列为本次记录新证明。T6 §5 也已给出 \(R_j\) 的 Gram 矩阵与通常范数阈值夹逼，本文不把这些重新命名为新结果。

本次记录增量是：在固定维数 \(m_{n+5}\) 的两块中消去完整补空间，证明其逆的一致收缩预算；给出有限多项式数据对该有符号矩阵的 \(4\epsilon_j\) 误差；明确误差窗秩的极限正是实际精确重数；并给出非共振时逐层认证的有限终止性。另证明即便保留同一个周期有限部，任意快的无符号理想误差仍容许任意中心份额序列。

记
\[
 s_n=2^{-n},\quad r_n=\sqrt{s_n}=2^{-n/2},\quad
 w_n=2^{-n/30},\quad \alpha_\lambda=\lambda^2/2,\quad n\ge60.
\tag{CI2}
\]
这里 \(r_n\) 表示带符号算子 \(C\) 的阈值，不使用旧稿同名的归一化计数记号。令 \(N_\lambda(t)=\#\{\mu_j(\lambda)>t\}\)，\(U_n\) 沿用附件的上端点包含、中心排除定义。T10 已给
\[
 |s_nN_\lambda(s_n)-\alpha_\lambda-U_n|\le e_{\Lambda,n},\qquad
 e_{\Lambda,n}\longrightarrow0.
\tag{CI3}
\]
可逐字采用 T10 式 (16) 在 \(\eta=1/30\) 的显式常数；本文不降低其参数一致范围。

## 2. 固定大小的真实有符号 Schur 矩阵

置 \(N=n+5\)，\(P=P_{E_N}\)，\(Q=I-P\)，并定义
\[
 A=PCP|_{E_N},\quad B=PCQ:QH_\lambda\to E_N,\quad D=QCQ|_{QH_\lambda},
 \qquad q=\frac{\kappa}{8}<\frac13.
\tag{CI4}
\]
因为 \(R_N=PR_NP\)，由 (CI1) 得
\[
 \|B\|\le q r_n,\qquad \|D\|\le q r_n.
\tag{CI5}
\]
此处并不把 \(E_N\) 当作 \(C\) 的谱子空间。

**定理 T12(a)：真实中心的惯性与重数。** 对符号 \(\sigma\in\{+1,-1\}\)，定义 \(E_N\) 上的自伴矩阵
\[
 F_{n,\lambda}^{\sigma}
 =\sigma A-r_nI+B(r_nI-\sigma D)^{-1}B^*.
\tag{CI6}
\]
则
\[
\begin{split}
 N_\lambda(s_n)&=n_+(F_{n,\lambda}^{+})+n_+(F_{n,\lambda}^{-}),\\
 \dim\ker(K-s_nI)&=\dim\ker F_{n,\lambda}^{+}+\dim\ker F_{n,\lambda}^{-},\\
 \|(r_nI-\sigma D)^{-1}\|&\le\frac{1}{(1-q)r_n}.
\end{split}\tag{CI7}
\]
两块总维数不超过 \(64A_\Lambda2^n\)。\(n_+\) 始终只计严格正本征值。

**证明。** (CI5) 使 \(r_nI-\sigma D\ge(1-q)r_nI\)。对 \(x\in E_N,y\in QH_\lambda\)，完成平方给
\[
\begin{split}
 \langle x+y,(\sigma C-r_nI)(x+y)\rangle
 ={}&\langle x,F_{n,\lambda}^{\sigma}x\rangle\\
 &-\left\langle y-\sigma(r_nI-\sigma D)^{-1}B^*x,
 (r_nI-\sigma D)\big[y-\sigma(r_nI-\sigma D)^{-1}B^*x\big]\right\rangle.
\end{split}\tag{CI8}
\]
这是有界可逆三角变换下的合同。补块严格负，故严格正指数为 \(n_+(F^\sigma)\)，零空间亦与 \(\ker F^\sigma\) 同维。也可直接用最大正子空间的变分刻画证明，不要求非零本征值简单。\(C\) 自伴，\(K=C^2\) 在 \(s_n\) 以上的谱恰由 \(C>r_n\) 与 \(C<-r_n\) 两部分构成；相等部分同理。最后 \(2m_N\le2A_\Lambda2^{n+5}\)。证毕。

这使用的是经典 Schur 惯性机制，并非新的惯性原理。文献 [L1] Theorem 2.7 给出更一般情形；这里全部算子有界，补块有显式严格负界，正文已直接证明所用特例。新内容在于 (CI5) 对真实 Euler 对象和本层规模的统一选择及后续误差。

## 3. 有正号的补空间消元尾

不能仅把 (CI6) 中的未知逆称为已解问题。先给出可逐项逼近的尾预算。对整数 \(L\ge0\)，令
\[
 F_{n,L}^{\sigma}=\sigma A-r_nI+
 \frac1{r_n}B\left(I+\frac{\sigma D}{r_n}\right)
 \sum_{\ell=0}^{L}\left(\frac{D^2}{r_n^2}\right)^\ell B^*.
\tag{CI9}
\]
则
\[
 F_{n,L}^{\sigma}\le F_{n,L+1}^{\sigma}\le F_{n,\lambda}^{\sigma},\qquad
 0\le F_{n,\lambda}^{\sigma}-F_{n,L}^{\sigma}
 \le\frac{r_n q^{2L+4}}{1-q}I.
\tag{CI10}
\]
**证明。** 在 \(D\) 的自伴谱演算中，
\((r_n-\sigma D)^{-1}=r_n^{-1}(I+\sigma D/r_n)(I-D^2/r_n^2)^{-1}\)。两个因子交换且第一个为正；几何级数逐项为正。尾范数至多
\(\|B\|^2r_n^{-1}(1+q)q^{2L+2}/(1-q^2)\)，代入 (CI5) 即得。证毕。

因此 \(n_+(F_{n,L}^{\sigma})\) 随 \(L\) 非减，对每个固定 \(n,\lambda\) 最终等于 \(n_+(F_{n,\lambda}^{\sigma})\)，包括 \(F^\sigma\) 有零本征值的情形：下逼近不会把零值推到正侧，全部真正正本征值由有限维范数收敛最终捕获。这里的“最终”没有关于 \(n\) 的统一阈值，不能据此交换 \(L\to\infty\) 与 \(n\to\infty\)。

## 4. 完全由有限 Euler 多项式数据构造矩阵

为使输入不包含未知真谱，取任意整数 \(T\ge n+8\)，在 \(E_T\supset E_N\) 中计算 \(R_T\)。置
\[
 \widehat A_T=PR_TP,\quad \widehat B_T=PR_TQ,\quad
 \widehat D_T=QR_TQ.
\tag{CI11}
\]
后三个算子在 \(E_T^\perp\) 上相应为零，所以以下逆只需在有限维 \(E_T\ominus E_N\) 上计算；它在其余补空间上的 \(r_n^{-1}I\) 不贡献乘积。定义
\[
 \widehat F_{n,T}^{\sigma}
 =\sigma\widehat A_T-r_nI+
 \widehat B_T(r_nI-\sigma\widehat D_T)^{-1}\widehat B_T^*,
 \qquad \delta_T=4\epsilon_T.
\tag{CI12}
\]

**有限坐标的明确选择。** 对 \(1,u^2,u^4,\ldots\) 按此顺序作 Gram–Schmidt，取首项系数为正的实正交规范多项式 \(p_0,p_1,\ldots\)。任何有限步只用正定 Gram 数据
\[
 G_{ab}=\frac{\lambda^{2a+2b+1}}{2a+2b+1}.
\tag{CI13}
\]
在此前 \(m_T\) 个基向量中，\(P\) 就是前 \(m_N\) 个坐标的投影。完整 \(R_T\) 矩阵为
\[
 [R_T]_{ij}=\sum_{a=0}^{m_T-1}c_{a,T}
 \left(\int_0^\lambda p_i(u)u^{2a}\,du\right)
 \left(\int_0^\lambda p_j(v)v^{2a}\,dv\right),
\]
\[
 c_{a,T}=\frac{(-1)^a(2\pi)^{2a}}{(2a)!}
 \left(\sum_{k=0}^{T}2^{2ka}-2^{-2a}\right).
\tag{CI14}
\]
所有积分均为有限多项式矩。\(a=0\) 时括号为 \(T\)，不能删除伴随修正。式 (CI11)–(CI14) 因而构造了真实通道的有限实对称矩阵，不以未知 \(N_\lambda(s_n)\)、未知谱投影或拟合系数作输入。

**定理 T12(b)：统一有限数据误差。** 对全部 \(0<\lambda\le\Lambda\)、\(n\ge60\)、\(T\ge n+8\)、两种符号，
\[
 \|\widehat D_T\|,\ \|\widehat B_T\|\le r_n/2,\qquad
 \|\widehat F_{n,T}^{\sigma}-F_{n,\lambda}^{\sigma}\|\le\delta_T.
\tag{CI15}
\]
因此令 \(\widehat F_{n,T}=\widehat F_{n,T}^{+}\oplus\widehat F_{n,T}^{-}\)，有
\[
 L_{n,T}:=n_+(\widehat F_{n,T}-\delta_TI)
 \le N_\lambda(s_n)\le
 H_{n,T}:=n_+(\widehat F_{n,T}+\delta_TI).
\tag{CI16}
\]
并且
\[
 0\le H_{n,T}-L_{n,T}
 \le\operatorname{rank}\mathbf1_{[-\delta_T,\delta_T]}(\widehat F_{n,T}).
\tag{CI17}
\]

**证明。** 三个分块的误差均不超过 \(\epsilon_T\)。由 \(T\ge n+8\)，
\(q+\epsilon_T/r_n\le\kappa/8+\kappa2^{-9/2}<1/2\)，得到第一式；两个真实/近似逆的范数均至多 \(2/r_n\)。写 \(R=(r_nI-\sigma D)^{-1}\)，\(\widehat R=(r_nI-\sigma\widehat D_T)^{-1}\)。预解恒等式给 \(\|R-\widehat R\|\le4\epsilon_T/r_n^2\)。分解
\[
 BRB^*-\widehat B_T\widehat R\widehat B_T^*
 =(B-\widehat B_T)RB^*
 +\widehat B_TR(B^*-\widehat B_T^*)
 +\widehat B_T(R-\widehat R)\widehat B_T^*.
\]
右侧三项各不超过 \(\epsilon_T\)，再加 \(A\) 块误差，得 \(4\epsilon_T\)。有限维极小极大原理与 (CI7) 给 (CI16)。两个严格正指数之差只计 \(\widehat F\) 位于 \((-\delta_T,\delta_T]\) 的本征值，故由闭窗秩控制。证毕。

有效块的总维数固定为 \(2m_{n+5}=O_\Lambda(2^n)\)，但计算其条目所用的辅助空间维数 \(m_T\) 随精度增长；本文不声称总计算成本仅为 \(O(2^n)\)。单项式 Gram 可能严重病态，精确公式亦不等于浮点认证。

## 5. 误差窗、精确重数与逐层终止

令 \(z_n(\lambda)=\dim\ker(K_\lambda-s_nI)\)。对每个固定 \(n,\lambda\)，
\[
 \lim_{T\to\infty}
 \operatorname{rank}\mathbf1_{[-\delta_T,\delta_T]}(\widehat F_{n,T})
 =z_n(\lambda).
\tag{CI18}
\]
事实上左侧在充分大 \(T\) 后就是右侧。证明是有限维逐本征值扰动：真 \(F^+\oplus F^-\) 的每个零值在误差 \(\delta_T\) 下仍落于闭窗；所有非零值最终离该窗。必须使用闭窗，端点不能被错误删掉。

因此若 \(\lambda\notin\mathcal R_n\)，依次取 \(T=n+8,n+9,\ldots\)，并在
\[
 \operatorname{dist}\bigl(0,\operatorname{spec}\widehat F_{n,T}\bigr)>\delta_T
\tag{CI19}
\]
首次成立时停止，此过程在有限步停止；所得
\[
 k_n(\lambda)=n_+(\widehat F_{n,T})=N_\lambda(s_n)
\tag{CI20}
\]
为真实中心严格计数。对 \(\lambda\notin\mathcal R=\bigcup_n\mathcal R_n\)，这对每一层均成立。没有要求 \(C\) 或 \(K\) 全谱简单。

这是精确实数矩阵意义下的有限终止断言。若要实施为数值认证，参数须能提供任意精度的有效区间，条目、逆及惯性亦须附舍入区间；在 (CI19) 的严格裕量存在时，增加精度可认证该裕量。本文未运行谱数值实验，也未提供 `Thm-CA` 证书。对只以抽象存在给出的非可计算实参数，不作算法可执行性承诺。

对共振层，(CI19) 不可能成立；确有 \(z_n\) 个真零值必须留在闭误差窗内。因此更深有限截断不能把精确重数凭空消除。即使 \(\delta_T\to0\)，未归一化的窗秩不必趋零。

## 6. 对 B3-O1 的实际输出及中心能量

把 (CI16) 代入继承的 (CI3)，得到全部参数有效的区间
\[
 s_nL_{n,T}-\alpha_\lambda-e_{\Lambda,n}
 \le U_n(\lambda)\le
 s_nH_{n,T}-\alpha_\lambda+e_{\Lambda,n}.
\tag{CI21}
\]
可再与 \(0\le U_n\le\alpha_\lambda+2e_{\Lambda,n}\) 相交。区间宽度不超过
\[
 s_n\operatorname{rank}\mathbf1_{[-\delta_T,\delta_T]}(\widehat F_{n,T})
 +2e_{\Lambda,n}.
\tag{CI22}
\]
特别在非共振参数，逐层认证后
\[
 \big|U_n(\lambda)-(s_nk_n(\lambda)-\alpha_\lambda)\big|\le e_{\Lambda,n}.
\tag{CI23}
\]
这是可认证中心计数对上侧份额的误差公式，不是 \(u_\lambda\) 的极限公式。

**条件应用 Thm-CON。** 若某个已明列参数类上另证，某项选择 \(T=T_n\) 满足
\[
 s_n\operatorname{rank}\mathbf1_{[-\delta_{T_n},\delta_{T_n}]}(\widehat F_{n,T_n})\to0,
 \qquad s_n n_+(\widehat F_{n,T_n})\to\alpha_\lambda+u_\lambda,
\tag{CI24}
\]
其中 \(u_\lambda\) 有独立结构性描述，则 (CI21) 给 \(U_n\to u_\lambda\)。在 \(\mathcal R^c\) 上，逐层采用 (CI19) 已使第一项恒为零；**第二项仍未证明**。这不提供一个新的已知极限，不能只把它改名为 \(u_\lambda\)。

中心能量不另有一个需要猜测的常数。令 \(d_{03},a_*,K_*,W_n\) 为 audit_four 附录 D.1、D3 的既有显式常数。在任意 \([\lambda_0,\Lambda]\subset(0,\infty)\) 及其规定的充分大 \(n\) 上，
\[
 \left|T_\lambda(s_n)-\alpha_\lambda n-b_\lambda-U_n\right|
 \le e_{\Lambda,n}+2^{-n}W_n+K_*(2^{-n}/a_*)^{1/16}.
\tag{CI25}
\]
此式直接复用 \(T=J+s_nN\)、T10 式 (28) 与原定量预算，非本次记录新定理。若 (CI24) 的缺失输入成立，即得附件 B3-O4 两式；若 \(U_n\) 有不同聚点，中心能量恰平移同一聚点集。本文没有以这项已知后果冒充完成 B3-O1。

## 7. 任意快的无符号误差仍不足：严格一般对象类障碍

以下是**一般正紧算子类定理**，不是真实 SB 算子的反例，也不模拟其参数严格单调性。

本节的 \(Z\) 专指下面定义的正对角控制模型，不是 T7 中先取平方的带符号块算子。

**定理 T12(c)。** 固定任意 \(\alpha>0\)。存在一个正紧收缩模型 \(Z\)，使对任意序列 \(p_k\in[0,1]\)，都可构造正紧收缩算子 \(X^{(p)}\)，满足：

1. \(X^{(p)}-Z\) 为迹零算子，且其奇异值比任意负幂更快衰减；
2. 所有 \(X^{(p)}\) 具有同一个二进模糊主体律和同一个谱规范有限部 \(b\)，指标和与截顶能量的周期补偿不变；
3. 没有任何正二进精确重合，且对 \(n\ge60\) 的充分大层，
   \[
   U_n(X^{(p)})=\alpha p_n+O(2^{-n}),
   \quad |O(2^{-n})|\le2^{1-n}.
   \tag{CI26}
   \]

**构造与证明。** 选整数 \(K_0\ge4\) 使 \(\alpha2^{K_0}\ge2\)，令 \(d_k=\lfloor\alpha2^k\rfloor\)，
\[
 Z=\tfrac13\oplus\bigoplus_{k\ge K_0}2^{-k}I_{d_k},\qquad
 c_\alpha=\min\{1,(32\alpha)^{-1}\},\quad
 \eta_k=c_\alpha2^{-k^2},\quad a_k=\lfloor p_kd_k\rfloor.
\tag{CI27}
\]
在第 \(k\) 块把 \(a_k\) 个值改为 \(2^{-k}(1+\eta_k)\)，其余改为 \(2^{-k}(1-\eta_k)\)。总迹增量为
\[
 \Delta_p=\sum_{k\ge K_0}(2a_k-d_k)2^{-k}\eta_k.
\tag{CI28}
\]
该级数绝对收敛，且 \( |\Delta_p|\le\alpha c_\alpha\sum_{k\ge K_0}2^{-k^2}<1/32\)。把第一个值改为 \(1/3-\Delta_p\)，就得到 \(X^{(p)}\)。首值位于 \((1/3-1/32,1/3+1/32)\)，其中无二进数；所有高层改变量非零且远小于相邻层间距，所以无精确二进重合，保持正性、紧性及收缩性。

差的高层奇异值为 \(2^{-k}\eta_k\)，重复 \(d_k\) 次，再加一个有限秩补偿。每个 \(t>0\) 都有
\(\sum_k d_k(2^{-k}\eta_k)^t<\infty\)。更强地，截至第 \(k\) 层总指标至多 \(1+\alpha2^{k+1}\)，而 \(2^{-k-k^2}\) 比 \(2^{-Ak}\) 对任意固定 \(A\) 更快衰减，故每个 \(A>0\) 都存在有限常数 \(C_{A,\alpha}\) 使
\[
 s_j(X^{(p)}-Z)\le C_{A,\alpha}j^{-A}\quad(j\ge1).
\tag{CI29}
\]
常数可对全部 \(p\) 一致选取。补偿确保差的迹为零。

当 \(n\ge\max\{60,K_0\}\) 时 \(\eta_n<w_n\)，且相邻层均在本层外窗以外。因此上侧数恰为 \(a_n\)，故
\(U_n=2^{-n}a_n\)，与 \(\alpha p_n\) 的差至多 \(2^{1-n}\)，证明 (CI26)。外上计数为 \(1+\sum_{K_0\le k<n}d_k\)，中心窗总数为 \(d_n\)，归一化误差 \(O_\alpha((n+1)2^{-n})\)。这同时给二进模糊律、连续相位律和外窗预算。

对模型 \(Z\) 的各块直接求和得到既有形式的周期指标/截顶补偿，有限个初始层只改变常数。由 audit_four 附录 B 的相对迹引理，
\(S_M(X^{(p)})-S_M(Z)\to\operatorname{Tr}(X^{(p)}-Z)=0\)；再由截顶变分公式及两个最大化指标趋于无穷，得 \(J_{X^{(p)}}(\varepsilon)-J_Z(\varepsilon)\to0\)。所以全部 \(p\) 的 \(b\) 相同。证毕。

例如恒取 \(p_n=p\) 实现任意中心极限 \(\alpha p\)；取偶数层 \(p_n=0\)、奇数层 \(p_n=1\)，实现明确子列极限 \(0,\alpha\)。**这些子列属于构造模型，不属于 \(K_\lambda\)**。其作用是排除“把 T7 的 \(16/15\) 改成任意大指数，再加相同有限部和无精确重合，就已确定实际中心份额”的推论；不否定可利用真实通道附加结构的证明。

## 8. 三条机制的研究结果与准确失败位置

### 8.1 通道舍入、无符号余项与更强理想

T7 将真实对象接到二进模型，已足够证明外窗。其绝对奇异值误差不记录簇内位移的正负。T12(c) 在保留同一周期有限部时仍允许任意分配，并把误差加强到全部 Schatten 类及任意幂次衰减。因此仅改进绝对误差指数不是闭合机制。尚需真实通道主项的符号分布或实际惯性渐近；不能由无精确相等推 \(U_n=\alpha/2\)。

### 8.2 参数缩放与平滑修正

真实核给出一个可核对的精确关系。令 \(S:H_\lambda\to H_{\lambda/\sqrt2}\)，
\((Sf)(u)=2^{1/4}f(\sqrt2u)\)。则
\[
 S^*C_{\lambda/\sqrt2}S=2^{-1/2}(C_\lambda+G_\lambda),\qquad
 G_\lambda(u,v)=2\cos(\pi uv)-\cos(\pi uv/2).
\tag{CI30}
\]
证明先对有限 Euler 层移指标，剩余最末通道按 T1 范数尾趋零；等价地，用已合法的分布恒等式
\(\mathscr S(w/2)=\mathscr S(w)+\cos(\pi w)\)。这得到修正的系数 2，不能只保留一个余弦项。

把 \(G_\lambda\) 的两个余弦都展开到 \(u^{2m-2}v^{2m-2}\)，余项算子范数至多
\[
 3\lambda\frac{(\pi\lambda^2)^{2m}}{(2m)!}.
\tag{CI31}
\]
故缩放修正的奇异值比任意幂更快衰减；不能因此把它作为有限秩或定号修正删除。平方后仍保留 \(CG+GC+G^2\) 的带符号贡献。T9 的严格参数单调性与 (CI30) 共同提供真实附加约束；本次记录未从中得到中心惯性递推或漂移符号。**只把 (CI31) 当作可以在中心忽略修正的理由无效**，原因正是 §7 的不连续性障碍。没有宣称该一般反例复现 (CI30) 或反驳两者联合的潜在方法。

### 8.3 有符号消元、有限认证与内部渐近

本次记录实际完成了 (CI5)–(CI23)，包括可控补空间逆及条目误差；在非共振参数，所选自适应精度下的误差窗质量为零。但每层认证深度可能依赖极小谱距，未取得关于 \(n\) 的统一上界，更未控制认证整数 \(k_n\) 的渐近分布。把有限个 \(k_n\) 的观察外推，或将有限停止性误写成统一停止性，都会留下原问题。

原始文献核查：固定有限多带 DPSS 的指数平坦簇 [L2, Theorem 3.4] 具有依赖完整带集的常数；没有提供本题可数 dyadic 通道的中心位移符号。两跳跃 Toeplitz 量子化 [L3, Theorem 1.3、(5.15)] 处理远离符号平台的间隙内部，未覆盖这里的平台中心。本文不将二者作为已经满足假设的承重定理；若走这条路，须另建真实算子的表示及增长带集的一致边界分析。

## 9. 下一步的精确数学断点

首要目标仍是附件 B3-O3（此处指 B3-O1 小节内的收敛公式）：对每个 \(\lambda>0\) 判定 \(U_n(\lambda)\) 是否收敛，并给结构性值或真实振荡分类。现有证明未判定任何指定数值参数的份额。

若采用本次记录矩阵路径，一个明确充分目标为：在一个先行明列、并确证属于 \(\mathcal R^c\) 的非空参数类 \(\mathcal J\) 上，为 (CI19) 的认证整数证明
\[
 \forall\lambda\in\mathcal J\ \forall\epsilon>0\ \exists n_0(\lambda,\epsilon)
 \ \forall n\ge n_0:\quad
 \left|2^{-n}k_n(\lambda)-\alpha_\lambda-u_\lambda\right|<\epsilon,
\tag{CI32}
\]
并独立给出 \(u_\lambda\) 的公式或分类。若不先排除共振，则用 (CI24)，另证明所选误差窗的归一化秩消失；若该条件路线不成立，可直接用保留零质量的 (CI7) 分析三向分裂。若收敛为假，须在真实参数上给出两条整数子列和严格不同极限，不能使用 §7 的模型代替。

可优先检验的机制是：从 (CI14) 的真实系数及 (CI9) 的正尾中导出经过剥离主体计数的惯性渐近；或将 (CI30) 的平滑修正保留到实际最小分裂尺度，建立可求符号的跨层关系；或构造真正匹配的边界局部模型并控制其零附近谱质量。三者都必须产生有符号信息。B3-O2 的完整内窗测度与 B3-O3 的强 H3 例外集空性不是本次记录的额外完成要求。

## 10. 来源与状态

- [S1] [T1 与前置规范](sb-b1-euler-channels.md) §§1–3；[T4](sb-b2-critical-ideal.md) §§2–5：真实 \(C\)、有限多项式与一致范数预算。
- [S2] [T5/T6](sb-b3-canonical-mean.md) §5：既有 Gram 和阈值夹逼，不重计。
- [S3] [T7/T8](sb-b3-dyadic-fine-law.md) §§2–9 及[定量附录](sb-b3-dyadic-appendix.md)：带符号比较、周期补偿、相对迹；[T9/T10](sb-b3-jump-obstruction.md) §§4–8：共振与外窗。
- [L1] G. Berkolaiko, P. Kuchment, [Spectral shift via “lateral” perturbation](https://ems.press/content/serial-article-files/33861), *Journal of Spectral Theory* 12 (2022), 83–104, Theorem 2.7, (14)–(15)。只作惯性机制的先行来源；本题所需特例见 (CI8)。
- [L2] Z. Zhu, M. B. Wakin, [Approximating Sampled Sinusoids and Multiband Signals Using Multiband Modulated DPSS Dictionaries](https://arxiv.org/pdf/1507.00029), arXiv:1507.00029v4 (2016-07-25), Theorems 3.3–3.4。
- [L3] P. Deift, A. Its, I. Krasovsky, [Eigenvalues of Toeplitz matrices in the bulk of the spectrum](https://arxiv.org/pdf/1110.4089), arXiv:1110.4089v2 (2012-09-20), Theorem 1.3, §5 (5.15)。

T12 的无条件部分有完整作者证明；(CI24)、(CI32) 的实际渐近输入仍开放。B3、B3-O1 保持 `partially_proved`。没有新增真实 \(u_\lambda\) 的值、真实不收敛参数、内部尺度律、强 H3 成员判定、Weil/NX/GAP2 结论或独立复核。
