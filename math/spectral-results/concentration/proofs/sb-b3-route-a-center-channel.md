# B3-O1 路线 A 续研：真实中心通道的三种惯性与符号竞争

**范围与结论。** 本文接续 T13 的 (AB31)，并使用其后 T14 的实际误差估计。固定 main 为 434f3e868dd84d15331d039f3f2e16a2eb70d82b；未发布 T12、T13、T14 原样保留。新增综合结果 **T15 / SB-B3-ROUTE-A-CENTER-CHANNEL** 的无条件部分记为 proved_pending_review，只有作者自查。**(AB31) 仍未证明：尚未证明任何所要求参数类上的真实中心份额收敛，也未给出结构性 \(u_\lambda\)。**

本次记录取得的实质归约是：将原来的总计数问题移到第 \(n\) 个真实环带通道上，矩阵维数为 \(d_n=\alpha_\lambda2^n+O_\Lambda(n+1)\)。所删大误差的秩为 \(O_\Lambda((n+1)2^{2n/3})=o(2^n)\)，所以比较在精确阈值成立，包括真实相等本征值；无需先证明某个窄窗无质量。其余所有能级通过有统一逆界的补块精确消去。所得矩阵的正、零、负惯性分别近似 \(U_n,\vartheta_n,V_n\)。随后分离低、高能级耦合的相反符号，指出尚未闭合的具体估计，并严格排除两类有限系统的直接替代。

## 1. 对象、目标与承重输入

原空间为复 Hilbert 空间 \(L^2((0,\lambda),du)\)，内积对第二变元线性。沿用
\[
 C_\lambda=P_\lambda F_2P_\lambda,\quad
 F_2=(I-D)^{-1}F_0(I-D),\quad Df(u)=f(2u),\quad
 K_\lambda=C_\lambda^2,\quad \alpha_\lambda=\lambda^2/2.
\tag{RA1}
\]
\(F_0\) 的核为 \(2\cos(2\pi uv)\)。不把真实分布核当作逐点收敛函数。记 \(N_\lambda(t)=\operatorname{rank}\mathbf1_{(t,\infty)}(K_\lambda)\)、\(s_n=2^{-n}\)、\(w_n=2^{-n/30}\)，并计重数定义
\[
 \begin{aligned}
 U_n&=s_n\operatorname{rank}\mathbf1_{(s_n,s_n(1+w_n)]}(K_\lambda),\\
 \vartheta_n&=s_n\dim\ker(K_\lambda-s_n I),\\
 V_n&=s_n\operatorname{rank}\mathbf1_{(s_n(1-w_n),s_n)}(K_\lambda).
 \end{aligned}
\tag{RA2}
\]
在 \(n\ge60,\ 0<\lambda\le\Lambda\) 上，T10 给出
\[
 |s_nN_\lambda(s_n)-\alpha_\lambda-U_n|\le e_{\Lambda,n},
 \qquad |U_n+\vartheta_n+V_n-\alpha_\lambda|\le2e_{\Lambda,n},
 \qquad e_{\Lambda,n}\longrightarrow0 .
\tag{RA3}
\]
这里 \(e_{\Lambda,n}\) 是 T10 的原明确预算，依赖仅为 \(\Lambda,n\)，不是本次记录重新定义的 \(o(1)\)。

原目标是在 T13 已构造的 \(\mathcal J=\mathcal J_{1,2,1/2}\) 或另一合适真实参数类上，独立识别 \(u_\lambda\)，并证明
\[
 \forall\lambda\in\mathcal J\ \forall\epsilon>0\
 \exists n_0(\lambda,\epsilon)\ \forall n\ge n_0:\quad
 |s_nn_+(\widehat F_{n,T_n}(\lambda))-\alpha_\lambda-u_\lambda|<\epsilon .
\tag{RA4}
\]
T13 (AB10) 已给左端矩阵的正惯性等于真实 \(N_\lambda(s_n)\)。本次记录不再研究该逐层认证前件，也不以“令 \(u_\lambda\) 等于待证极限”回答结构性问题。

直接使用 T7 的实际环带构造。令 \(I=(\lambda/2,\lambda)\)、\(\mathcal H_I=L^2(I,du)\)，其通道算子为 \(T_k\)，
\[
 \Pi_k=\mathbf1_{(1/2,1]}(T_k^2),\quad
 J_k=\operatorname{sgn}(T_k)\Pi_k,\quad d_k=\operatorname{rank}\Pi_k,\quad
 \mathcal H_0=\bigoplus_{k\ge0}\Pi_k\mathcal H_I,\quad
 Z=\bigoplus_{k\ge0}2^{-k/2}J_k .
\tag{RA5}
\]
因此 \(Z^2\) 在第 \(k\) 块上恰为 \(2^{-k}I_{d_k}\)。为避免与投影混淆，将 T7 附录的累计误差常数写为
\[
 \begin{gathered}
 \rho=\ln2/\pi,\quad
 \beta_0=8+\frac{16}{\pi^2}\{1+\ln_+(\Lambda^2/4)\},\quad
 \beta_1=16\ln2/\pi^2,\\
 e_0^*=\rho+2\beta_0,\quad e_1^*=2\beta_1,\quad
 q_{\Lambda,k}=\Lambda^2/2+e_0^*(k+1)+e_1^*k(k+1)/2,\\
 |d_k-\alpha_\lambda2^k|\le e_0^*+e_1^*k,\qquad
 M_{n-1}:=\sum_{k=0}^{n-1}d_k,\qquad
 |s_nM_{n-1}-\alpha_\lambda|\le s_nq_{\Lambda,n-1}.
 \end{gathered}
\tag{RA6}
\]
\(\ln_+x=\max(0,\ln x)\)。最后一式直接来自 T7 的累计重数式，包含常数项 \(-\alpha_\lambda\)。

T7 中还定义实际算子 \(C'=UC_\lambda U^*\)、\(\widehat A=ee^*\otimes A\)、\(B=WZW^*\)、\(G=W^*W\)、\(H=\sqrt GZ\sqrt G\)。T14 (SI23) 证明三组平方差
\[
 \mathcal E_0=C'^2-\widehat A^2,\quad
 \mathcal E_1=A^2-B^2,\quad
 \mathcal E_2=H^2-Z^2,\qquad
 s_j(\mathcal E_i)\le\mathcal L_i
            \sqrt{1+\log_2j}\,j^{-3/2}.
\tag{RA7}
\]
\(\mathcal L_i\) 是 T14 (SI16)—(SI23) 给出的明确 \(\Lambda\)-常数。三组算子起初不在同一空间；下一节补齐这一点，不能直接把它们形式相加。

## 2. 将三组真实误差放在同一空间

**引理 T15(a)。** 在 \(\mathscr H=\mathcal H_0\oplus\ell^2\) 上，可以固定实际正紧算子 \(X_\lambda,Y_\lambda\)，使 \(X_\lambda\) 酉等价于 \(K_\lambda\oplus0\)，\(Y_\lambda=Z^2\oplus0\)，且
\[
 E_\lambda:=X_\lambda-Y_\lambda=E_0+E_1+E_2,\qquad
 s_j(E_\lambda)\le L_\Lambda\sqrt{1+\log_2j}\,j^{-3/2},
 \quad L_\Lambda=3^{3/2}\sum_{i=0}^2\mathcal L_i.
\tag{RA8}
\]
每个 \(E_i\) 是对应 \(\mathcal E_i\) 经零直和、酉共轭所得。

**证明。** 在 T7 环带空间上，\(\widehat A^2\) 在 \(e\otimes\mathcal H_I\) 上等价于 \(A^2\)，在其正交补为零。添加一个无限维零直和后，可固定酉映射 \(U_1\)，把 \(\widehat A^2\oplus0\) 送到 \(A^2\oplus0\)。

由实际极分解 \(W=V\sqrt G\)，有 \(B=VHV^*\)，且 \(H\) 在 \(\ker G\) 上为零，\(B\) 在 \((\overline{\operatorname{Ran}W})^\perp\) 上为零。\(V\) 在 \((\ker G)^\perp\) 与 \(\overline{\operatorname{Ran}W}\) 之间是酉映射。向双方添加无限维零空间，延拓 \(V^*\) 得 \(U_2\)，使 \(U_2(B^2\oplus0)U_2^*=H^2\oplus0\)。这些延拓在每个参数上固定一次，不随 \(n\) 改变；不使用目标 \(K_\lambda\) 的本征值排序来匹配模型。

取
\(X=U_2U_1(C'^2\oplus0)U_1^*U_2^*\)、
\(X_1=U_2(A^2\oplus0)U_2^*\)、
\(X_2=H^2\oplus0\)。
则 \(E_0=X-X_1,E_1=X_1-X_2,E_2=X_2-Y\) 正是上述三组误差，故其奇异值界保持不变。

对 \(j\ge1\)，令 \(m=\lceil j/3\rceil\)。奇异值和不等式给出
\(s_{3m-2}(E)\le\sum_i s_m(E_i)\)。
因为 \(3m-2\le j,\ m\ge j/3,\ 1+\log_2m\le1+\log_2j\)，得到 (RA8)。证毕。

这里的模型不是任意拟合的谱列；它来自原算子的 \(T_k,\Pi_k,W\)。零空间延拓虽不唯一，§4 证明最终的归一化惯性结论不依赖这项选择。

## 3. 用小秩删除大误差，再精确消去补空间

设
\[
 \eta_n=\frac1{16(n+1)},\qquad
 J_{\Lambda,n}=\min\left\{j\ge1:
 L_\Lambda\sqrt{1+\log_2j}\,j^{-3/2}\le\eta_ns_n\right\}.
\tag{RA9}
\]
定义实际误差的谱截断
\[
 A_n^{\rm big}=E_\lambda\mathbf1_{(\eta_ns_n,\infty)}(|E_\lambda|),
 \quad R_n=E_\lambda-A_n^{\rm big},\quad
 r_{\lambda,n}=\operatorname{rank}A_n^{\rm big}.
\tag{RA10}
\]
大误差窗是严格的；等于截止值的特征方向保留在 \(R_n\)。于是
\[
 r_{\lambda,n}\le J_{\Lambda,n}-1,\qquad
 \|R_n\|\le\eta_ns_n .
\tag{RA11}
\]
这些定义使用真实误差的函数演算，给出解析构造，**不是已经运行的有限 Euler 数值程序**。

还可给出明确秩增长率。令
\[
 c_\Lambda=(16\max\{1,L_\Lambda\})^{2/3},\quad
 n_\Lambda=\min\{N\ge6:2c_\Lambda(N+1)\le2^{N/3}\}.
\tag{RA12}
\]
该整数存在。因 \(2^{n/3}/(n+1)\) 在 \(n\ge6\) 递增，所列不等式对全部 \(n\ge n_\Lambda\) 成立。取
\(j=\lceil c_\Lambda(n+1)2^{2n/3}\rceil\)，则 \(j\le2^n\)，故
\[
 L_\Lambda\sqrt{1+\log_2j}\,j^{-3/2}
 \le\frac{L_\Lambda}{c_\Lambda^{3/2}(n+1)}2^{-n}
 \le\eta_ns_n .
\]
所以
\[
 s_nr_{\lambda,n}\le s_n(J_{\Lambda,n}-1)
 \le c_\Lambda(n+1)2^{-n/3}\longrightarrow0 .
\tag{RA13}
\]
这在 \(0<\lambda\le\Lambda\) 上一致。

取第 \(n\) 个模型通道投影及其补投影
\[
 P_n=\mathbf1_{\{s_n\}}(Y_\lambda),\quad Q_n=I-P_n,\quad
 D_n=Q_n(Y_\lambda-s_nI+R_n)Q_n\big|_{Q_n\mathscr H}.
\tag{RA14}
\]
\(P_n\mathscr H\) 的维数恰为 \(d_n\)。若 \(d_n=0\)，下列中心矩阵取零维矩阵，所有惯性为零。补空间中其他非零能级是 \(2^{-k},k\ne n\)，还有新增零能级，因此其距离 \(s_n\) 至少为 \(s_n/2\)。从而
\[
 D_n\text{ 可逆},\qquad
 \|D_n^{-1}\|\le\frac1{s_n(1/2-\eta_n)},\qquad
 n_+(D_n)=M_{n-1}.
\tag{RA15}
\]
最后一式沿 \(Q_n(Y-s_nI+tR_n)Q_n,\ 0\le t\le1\) 的统一可逆路径保持。每个算子是 \(-s_nI\) 的紧扰动，正谱指数有限；谱隙不闭合，正谱投影连续，秩不变。这里没有对两个无限负指数作减法。

在真实第 \(n\) 通道上定义
\[
 S_{n,\lambda}
 =P_nR_nP_n-P_nR_nQ_nD_n^{-1}Q_nR_nP_n
 \quad\text{作用于 }P_n\mathscr H .
\tag{RA16}
\]
这是 \(d_n\) 维自伴矩阵，取任意正交基只改变酉共轭。

**引理 T15(b)：精确消元。** 置 \(X_n'=Y+R_n=X-A_n^{\rm big}\)，则
\[
 \begin{aligned}
 n_+(X_n'-s_nI)&=M_{n-1}+n_+(S_{n,\lambda}),\\
 \dim\ker(X_n'-s_nI)&=\dim\ker S_{n,\lambda}.
 \end{aligned}
\tag{RA17}
\]
**证明。** \(X_n'-s_nI\) 在 \(P_n\oplus Q_n\) 下的块矩阵为
\[
 \begin{pmatrix}P_nR_nP_n&P_nR_nQ_n\\
 Q_nR_nP_n&D_n\end{pmatrix}.
\]
用有界可逆三角算子
\(\left(\begin{smallmatrix}I&0\\-D_n^{-1}Q_nR_nP_n&I\end{smallmatrix}\right)\)
作合同，将其化为 \(\operatorname{diag}(S_{n,\lambda},D_n)\)。可逆合同保留正二次型子空间的最大维数，亦保留核维数；结合 (RA15) 得结论。证毕。

## 4. 在精确中心比较正、零、负三种质量

**定理 T15(c)。** 对全部 \(0<\lambda\le\Lambda,\ n\ge1\)，
\[
 \begin{aligned}
 |N_\lambda(s_n)-M_{n-1}-n_+(S_{n,\lambda})|
       &\le r_{\lambda,n},\\
 |\dim\ker(K_\lambda-s_nI)-\dim\ker S_{n,\lambda}|
       &\le r_{\lambda,n}.
 \end{aligned}
\tag{RA18}
\]
因此对 \(n\ge60\)，令
\(a_{\Lambda,n}=e_{\Lambda,n}+s_nq_{\Lambda,n-1}
+s_n(J_{\Lambda,n}-1)\)，有
\[
 \begin{aligned}
 |U_n-s_nn_+(S_{n,\lambda})|&\le a_{\Lambda,n},\\
 |\vartheta_n-s_nn_0(S_{n,\lambda})|
       &\le s_n(J_{\Lambda,n}-1),\\
 |V_n-s_nn_-(S_{n,\lambda})|
       &\le3e_{\Lambda,n}+s_nq_{\Lambda,n-1}
        +2s_n(J_{\Lambda,n}-1)+s_n(e_0^*+e_1^*n).
 \end{aligned}
\tag{RA19}
\]
这里 \(n_0=\dim\ker\)，全部误差对 \(0<\lambda\le\Lambda\) 一致趋零。

**证明。** \(X-X_n'=A_n^{\rm big}\) 的秩为 \(r_{\lambda,n}\)。有限秩扰动在任意严格阈值处改变正指数至多该秩：把正二次型子空间与 \(\ker A_n^{\rm big}\) 相交，损失维数至多 \(r_{\lambda,n}\)，交换两个算子再作同样论证。此论证不要求 \(X_n'\ge0\)。对核维数也成立，因为
\(\ker(X-s_nI)\cap\ker A_n^{\rm big}\subset\ker(X_n'-s_nI)\)，反向同理。两个核在 \(s_n>0\) 处有限维。配合 (RA17) 得 (RA18)。

第一条 (RA19) 由 (RA3)、(RA6)、(RA18) 相加；第二条直接归一化。(RA16) 为 \(d_n\) 维矩阵，所以 \(n_++n_0+n_-=d_n\)。用此恒等式、(RA2)—(RA3) 的三质量和及 \(|s_nd_n-\alpha_\lambda|\le s_n(e_0^*+e_1^*n)\)，得到第三条。最后用 (RA13) 及 \(q_{\Lambda,n-1}=O_\Lambda(n^2)\) 即得一致收敛。证毕。

**选择无关性。** 若改用另一允许的零空间延拓及另一分解 \(E=A_n^{\rm big}+R_n\)，只要 \(\|R_n\|<s_n/2\)、\(\operatorname{rank}A_n^{\rm big}=o(2^n)\)，同样消元得到 \(\widetilde S_n\)。由 (RA18)，两组正指数之差不超过两次删除的秩之和；核维数亦同。两组矩阵维数都为 \(d_n\)，负指数之差也为 \(o(2^n)\)。因此任何已有的归一化极限或振荡结论均不受这些选择影响。不能通过任意选择零空间延拓制造一个想要的 \(u_\lambda\)。

特别地，取 \(\Lambda=2\)，在 T13 的构造类 \(\mathcal J\) 上，
\[
 \vartheta_n=0,\quad
 s_nn_0(S_{n,\lambda})\le s_n(J_{\Lambda,n}-1)\to0,\qquad
 s_nk_n(\lambda)-\alpha_\lambda
       =s_nn_+(S_{n,\lambda})+o_\Lambda(1).
\tag{RA20}
\]
这个 \(o_\Lambda(1)\) 可取 \(s_nq_{\Lambda,n-1}+s_n(J_{\Lambda,n}-1)\)；使用 \(k_n=N_\lambda(s_n)\)，无须再加外窗误差。至此 (RA4) 等价于在实际 \(S_{n,\lambda}\) 上确定正惯性极限及其结构性值。只是删去已知主体、定位承重符号的归约；**等价式不证明极限存在。**

与 T12/T14 的有限入口相比，新矩阵处在真实单一通道，维数主项精确为 \(\alpha_\lambda2^n\)，而且三种惯性的比较不以零窗条件为前提。但它包含真实误差的谱截断与无限补空间的逆，尚不是新的可直接执行有限证书。数值认证仍应使用 T12/T14 的有限 Euler 矩阵。

## 5. 低、高能级耦合的相反符号与二阶余项

令
\[
 Q_n^<=\mathbf1_{[0,s_n)}(Y),\qquad
 Q_n^>=\mathbf1_{(s_n,\infty)}(Y),\qquad Q_n=Q_n^<+Q_n^>.
\tag{RA21}
\]
低能级包括所有 \(k>n\) 及零直和，高能级为 \(k<n\)。定义正半定矩阵
\[
 \begin{aligned}
 L_n&=P_nR_nQ_n^<(s_nI-Y)^{-1}Q_n^<R_nP_n\ge0,\\
 H_n&=P_nR_nQ_n^>(Y-s_nI)^{-1}Q_n^>R_nP_n\ge0,\\
 B_n^{(2)}&=P_nR_nP_n+L_n-H_n .
 \end{aligned}
\tag{RA22}
\]
逆只在所示谱子空间上理解，空子空间的贡献取零。

**命题 T15(d)。** 有
\[
 S_{n,\lambda}=B_n^{(2)}+\mathcal R_n,\qquad
 \|\mathcal R_n\|
 \le\gamma_n:=\frac{4\eta_n^3}{1-2\eta_n}s_n .
\tag{RA23}
\]
**证明。** 记 \(D_n^0=Q_n(Y-s_nI)Q_n\)。它的逆在高能级为正，在低能级为负，故 (RA16) 中用 \((D_n^0)^{-1}\) 代替 \(D_n^{-1}\) 恰得 (RA22)。又
\(D_n^{-1}-(D_n^0)^{-1}
=-D_n^{-1}(Q_nR_nQ_n)(D_n^0)^{-1}\)，
\(\|(D_n^0)^{-1}\|\le2/s_n\)。在左右再各乘一个 \(R_n\)，用 (RA11)、(RA15)，得
\[
 \|\mathcal R_n\|
 \le(\eta_ns_n)^2
       \frac{\eta_ns_n}{s_n(1/2-\eta_n)}\frac2{s_n}
 =\frac{4\eta_n^3}{1-2\eta_n}s_n .
\]
证毕。

低能级贡献 \(+L_n\)，高能级贡献 \(-H_n\)，直接项 \(P_nR_nP_n\) 无已知符号。这是实际耦合公式，不能只保留某个平方正项。特别地，T13 的伸缩正边界项也不能自动消去这里的负项。

二阶展开能否承载惯性需要额外的真实谱距估计。有限维 min–max 给出
\[
 \left|n_+(S_{n,\lambda})-n_+(B_n^{(2)})\right|
 \le \operatorname{rank}\mathbf1_{[-\gamma_n,\gamma_n]}(B_n^{(2)}).
\tag{RA24}
\]
取闭窗以包含零值及边界相等值。这个窗的归一化秩尚未证明趋零。即使 \(\gamma_n/s_n=O(n^{-3})\)，也不能删除 \(\mathcal R_n\)：中心矩阵的全部 \(d_n\) 个特征值可以比此量级更靠近零。T14 的测度在原点退化为 \(\alpha_\lambda\delta_0\)，并不提供 (RA24) 所需的下界。

本次记录尝试以低能级正项占优、以高能级负项占优，以及两者形成符号配对来确定 \(u_\lambda\)。当前真实恒等式均未给出所需二次型比较或配对变换；没有证明 \(u_\lambda=0,\alpha_\lambda,\alpha_\lambda/2\) 中的任何一个。这里失败的是符号推断，不是 (RA22)—(RA23) 的恒等式及余项估计。

## 6. 精确谱行列式机制的检验与直接替代障碍

另一条尝试是利用有理 Euler 因子寻找有限状态的精确谱方程，而不对中心使用范数渐近。以下结论只排除所述直接模型，不排除无限状态系统、正则化行列式或带额外信息的其他表示。

### 6.1 稳定有理延迟系统

Hwang–Nishino–Ohta [L1] §2 假设
\(G(s)=e^{-sL}F(s)\)，其中 \(F\) 稳定、严格真有理，具有有限维可控可观实现；§4 Theorem 2、(4.1)—(4.4) 由半可分 Gramian 导出精确有限维行列式，Theorem 3 将其改写为 Hamiltonian 矩阵指数。该模型的 Hankel 核为
\[
 h(t)=\mathbf1_{t>L}\mathsf C e^{\mathsf A(t-L)}\mathsf B,\qquad
 \|\Gamma_h\|_{\rm HS}^2
 =\int_0^\infty t\,\|h(t)\|_{\rm F}^2\,dt<\infty .
\tag{RA25}
\]
这里 \(\mathsf A\) 的特征值实部严格为负，\(\|\cdot\|_{\rm F}\) 为矩阵 Frobenius 范数。末式由
\(\int_0^\infty\int_0^\infty\|h(x+y)\|_{\rm F}^2dx\,dy
=\int_0^\infty t\|h(t)\|_{\rm F}^2dt\)
及有限维稳定矩阵指数的指数衰减直接证明。

但 T2 已证明真实 \(C_\lambda\notin\mathcal S_2\)、\(K_\lambda\notin\mathcal S_1\)，对每个 \(\lambda>0\) 成立。因此 \(C_\lambda\) 不可能与这样的 \(\Gamma_h\) 酉等价，也不可能在加零直和、有限个此类模型的直和及 Hilbert–Schmidt 修正后酉等价；有界可逆相似变换也不能改变这项理想类矛盾。对应地，\(K_\lambda\) 不可能等价于这些 \(\Gamma_h^*\Gamma_h\) 加迹类修正。

这把“尚未找到有限状态实现”加强为对上述直接替代的否定。不能因 Euler 因子在 \(e^{it\log2}\) 中有理，就调用稳定有限维有理传递函数的定理。本障碍不否定有限维、依谱参数而变的 Schur 矩阵：T12 与本文的补空间逆仍含完整无限算子，并不是固定有限状态实现。

### 6.2 连续单侧核的 canonical system

Suzuki [L2] 的实际版本为 arXiv:1907.07838v2（2020-10-06）。其 (K2)、(K3) 要求实连续核 \(\kappa\) 且 \(\kappa(x)=0\) 于 \(x<0\)；截断作用于 \(L^2(-\infty,t)\)，核为 \(\kappa(x+y)\)。对有限 \(t>0\)，该核非零处必有 \(x,y\in[-t,t]\)，故
\[
 \|K[t]\|_{\rm HS}^2
 \le4t^2\sup_{0\le u\le2t}|\kappa(u)|^2<\infty .
\tag{RA26}
\]
\(t\le0\) 时算子为零。所以有限截断本身也不能直接酉等价于真实 \(C_\lambda\)，即使允许 Hilbert–Schmidt 修正，理由同上。另其 (K5) 在工作区间预设 \(\pm1\) 不为本征值；Theorem 1.1 的 determinant ratio 构造不能自行给出本题随 \(n\) 改变阈值的穿越次数。文中 lacunary 指谱参数域受限，不是本题 dyadic Fourier 稀疏级数。

### 6.3 双谱交换算子与尚未可用的线索

Casper–Grünbaum–Yakimov–Zurrián [L3] Theorem 3 要求波函数属于 Wilson adelic Grassmannian 且满足 \(ac\) 不变性；Theorem 4(2) 处理满足这些条件的有限组波函数及交叉乘积。本次记录没有建立真实无限 dyadic 核的这种表示，也没有得到相应微分算子的中心量化式。因此不把其交换定理当作本题的已验证前提；更不主张已排除所有双谱表示。

Foias–Tannenbaum–Zames [L4] 的官方摘要与正文首页提示 inner × rational 符号及压缩移位的精确公式，但后续全文获取未完成，(3.8) 的全部附加条件未核实。本条只留作来源线索，没有任何本次记录证明依赖它。

## 7. 已尝试的机制、结果与失败点

| 机制 | 本次记录实际所得 | 对原目标仍缺什么 |
|---|---|---|
| 大误差作小秩删除，单通道精确消元 | (RA8)—(RA20)：真实三种中心质量归约到 \(d_n\) 维三种惯性；在精确阈值有效 | 真实 \(S_{n,\lambda}\) 的正惯性跨层渐近 |
| 低／高能级的符号分离及二阶展开 | (RA21)—(RA24)：正低项、负高项和明确三阶余项 | 二次型占优或配对结构；若丢弃余项，还缺闭零窗质量界 |
| 稳定有理延迟模型的精确谱行列式 | (RA25) 与 T2 排除有限状态模型的直接酉／相似替代 | 允许本题非 HS 奇性的无限状态或其他精确表示 |
| 连续核 canonical system／双谱交换结构 | (RA26) 排除连续单侧核有限截断的直接替代；核对双谱定理条件 | 适合真实分布核的版本及中心量化信息 |

这里至少三种机制在对象和失败环节上不同。没有把文献检索、一般反例或新增文件数量算作原目标的证明。也没有以任意 Schatten 小扰动模型代替真实 \(K_\lambda\) 构造反例。

## 8. 下一承重命题与本次记录状态

在 T13 已构造类 \(\mathcal J_{1,2,1/2}\) 上，当前精确问题变为：

**路线 A 的中心通道命题（未证）。** 从 (RA1)、(RA5)、(RA8)—(RA16) 的实际构造中，给出不以未知极限定义的 \(u_\lambda\)，证明
\[
 \forall\lambda\in\mathcal J_{1,2,1/2}\ \forall\epsilon>0\
 \exists n_0(\lambda,\epsilon)\ \forall n\ge n_0:
 \quad |s_nn_+(S_{n,\lambda})-u_\lambda|<\epsilon .
\tag{RA27}
\]
由 (RA18)、(RA20)，该命题与原 (AB31) 等价，而不是由本次记录自动推出。结构性答案可来自实际二次型的正负子空间密度、经证明的极限符号或真实量化公式；本次记录尚无候选值达到证明等级。

若选择二阶形式继续，则一个具体充分入口是同时证明
\[
 s_n\operatorname{rank}\mathbf1_{[-\gamma_n,\gamma_n]}(B_n^{(2)})\to0,
 \qquad s_nn_+(B_n^{(2)})\to u_\lambda
\tag{RA28}
\]
并独立识别 \(u_\lambda\)。两项都未证；(RA24) 只说明它们足以推出 (RA27)。也可直接处理精确 \(S_{n,\lambda}\)，无需先承担 (RA28) 的第一项。

若 (RA27) 完成，旧接口才给出
\(s_nN_\lambda(s_n)\to\alpha_\lambda+u_\lambda\) 与
\(T_\lambda(s_n)-\alpha_\lambda n\to b_\lambda+u_\lambda\)。
若要否定原目标，则必须在真实参数上证明不同子列极限，本文没有做到。

T15 的单通道三惯性归约、带符号消元及两项直接模型障碍为 proved_pending_review；B3、B3-O1、路线 A 的原目标继续为 partially_proved。没有新增独立复核、实际谱数值实验或已运行的巨大有限认证。没有推送研究内容。

## 9. 来源

- **内部输入：** [T7/T8](sb-b3-dyadic-fine-law.md) §§3—5 及 [定量附录](sb-b3-dyadic-appendix.md)；[T10](sb-b3-jump-obstruction.md)；[T12](sb-b3-center-inertia.md)；[T13](sb-b3-ab-continuation.md) (AB10)、(AB31)；[T14](sb-b3-signed-inner.md) (SI16)—(SI23)；[T2](sb-b1-euler-channels.md) §7。
- **[L1]** I. C. Hwang, H. Nishino, Y. Ohta, *On the Hankel Singular Values of Input Time Delay Systems*, Transactions of SICE 31(10) (1995), 1650–1657，§§2—4、Theorems 2—3。[原文](https://www.jstage.jst.go.jp/article/sicetr1965/31/10/31_10_1650/_pdf)。
- **[L2]** M. Suzuki, *An inverse problem for a class of lacunary canonical systems with diagonal Hamiltonian*, arXiv:1907.07838v2，pp.2–3，(K2)—(K5)、Theorem 1.1。[原文](https://arxiv.org/pdf/1907.07838)；已核对首页版本号。
- **[L3]** W. R. Casper, F. A. Grünbaum, M. Yakimov, I. Zurrián, *Reflective prolate-spheroidal operators and the KP/KdV equations*, PNAS 116(37) (2019), 18310–18315，Theorems 3、4。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6744922/)。
- **[L4]** C. Foias, A. Tannenbaum, G. Zames, *Some Explicit Formulae for the Singular Values of Certain Hankel Operators with Factorizable Symbol*, SIAM J. Math. Anal. 19(5) (1988), 1081–1089。[官方页面](https://epubs.siam.org/doi/10.1137/0519072)。仅检索线索，不作为已核验承重定理。

外部来源用于核对机制及其边界；(RA8)—(RA26) 中本次记录所用事实均在本文直接证明或明确回指已有作者证明。哈希、来源读取范围、验收及作者自查分别保存在本次记录 evidence/reviews 文件中。
