# B3-O2：无主体偏移的有限惯性比较与更窄尺度的内窗律

**范围及验收状态。** 本文接续未发布的 T12、T13，固定仓库来源为 Lorie-nyan/RH@434f3e868dd84d15331d039f3f2e16a2eb70d82b。相对上一固定提交，实际使用的 SB 文件及根规则未变。新增综合结果记为 **T14 / SB-B3-SIGNED-INNER**；下述无条件结论为作者已证明、待独立复核（proved_pending_review）。只研究真实 \(K_\lambda=C_\lambda^2\)，\(\lambda>0\)。

**B3-O2 尚未全部闭合。** 本文完成 B3-O5 的无偏移有限矩阵入口；在已构造的大测度非共振类上完成 B3-O6 的误差窗条件；并对全部参数完成一种明确内尺度上的 B3-O7、B3-O8。所获内窗极限为 \(\alpha_\lambda\delta_0\)，原点的上／等／下分配及 B3-O6 的正惯性极限仍未求出。本文不以这个退化测度宣称中心份额已解。

## 1. 对象、继承输入与本次记录增量

所有 Hilbert 空间为复数域，内积对第二变元线性。原空间为 \(L^2((0,\lambda),du)\)，
\[
 C_\lambda=P_\lambda F_2P_\lambda,\qquad
 K_\lambda=C_\lambda^2,\qquad
 F_2=(I-D)^{-1}F_0(I-D),\quad Df(u)=f(2u),
\tag{SI1}
\]
其中 \(F_0\) 的核为 \(2\cos(2\pi uv)\)。复用 T1 的自伴紧收缩性、有限 Euler 范数表示及伴随修正，未对无穷分布核作逐点求和或求导。

固定 \(\Lambda>0\)，以下常数仅依赖 \(\Lambda\)，参数范围为 \(0<\lambda\le\Lambda\)。记
\[
 s_n=2^{-n},\quad r_n=\sqrt{s_n},\quad
 w_n=2^{-n/30},\quad\alpha_\lambda=\lambda^2/2,\quad n\ge60,
\]
\[
 U_n=s_n\#\{s_n<\mu_j\le s_n(1+w_n)\},\quad
 z_n=\dim\ker(K_\lambda-s_nI),\quad\vartheta_n=s_nz_n.
\tag{SI2}
\]
计数均计重数，\(N_\lambda(t)=\#\{\mu_j>t\}\) 严格。T10 的既有接口为
\[
 |s_nN_\lambda(s_n)-\alpha_\lambda-U_n|\le e_{\Lambda,n},
\quad
 e_{\Lambda,n}=s_nQ_{n+1}
 +4^{15/16}\Big(\sum_{i=0}^2L_i^{15/16}\Big)2^{-n/32}.
\tag{SI3}
\]
其中 \(Q_k,L_i\) 按 T7/T8 定量附录定义。它们不是本次记录新增结论。

本次记录的实质增量有两部分。第一，在 T12 有限矩阵上作明确的谱序删除，使 B3-O5 不再带主体偏移 \(-\alpha_\lambda\)，同时追踪该删除对零窗的影响。第二，直接在真实通道误差上联合使用有限秩与 Hilbert–Schmidt 尾，改进原来的 \(j^{-16/15}\) 上界，取得
\[
 s_j(\mathcal E_i)\le \mathcal L_i
       \frac{\sqrt{1+\log_2j}}{j^{3/2}}\qquad(j\ge1).
\tag{SI4}
\]
这使可证明的相对内窗宽度从原来的 \(2^{-n/30}\) 缩到 \(2^{-n/2}\) 乘明确多项式因子。这里不声称最优宽度。

## 2. 直接对应上侧份额的有限自伴矩阵

复用 T12 的 \(N=n+5\)、\(E_N\)、\(m_N\) 和两符号 Schur 矩阵
\[
 F_{n,\lambda}=F^+_{n,\lambda}\oplus F^-_{n,\lambda},\qquad
 n_+(F_{n,\lambda})=N_\lambda(s_n),\quad
 \dim\ker F_{n,\lambda}=z_n.
\]
对任意整数 \(T\ge n+8\)，其完全由有限 Euler 多项式矩构成的近似为
\[
 \widehat F_{n,T}=\widehat F^+_{n,T}\oplus\widehat F^-_{n,T},
 \quad
 \widehat F^\sigma_{n,T}
 =\sigma\widehat A_T-r_nI+
   \widehat B_T(r_nI-\sigma\widehat D_T)^{-1}\widehat B_T^*,
\]
\[
 \|\widehat F_{n,T}-F_{n,\lambda}\|\le\delta_T,
 \qquad \delta_T=4(1+\sqrt2)2^{-(T+1)/2}.
\tag{SI5}
\]
分块的具体多项式系数、Gram 矩及逆预算见 T12 (CI11)—(CI15)，不是以未知真谱作输入。总有效维数为 \(d=2m_{n+5}\le64A_\Lambda2^n\)；计算条目仍可能需要更大的辅助空间 \(E_T\)。

置
\[
 b_{n,\lambda}=\lfloor\alpha_\lambda/s_n\rfloor,\qquad
 a_{\Lambda,n}=e_{\Lambda,n}+s_n.
\tag{SI6}
\]
由 T4 的 \(m_{n+5}\ge2\pi e\Lambda^2\,2^{n+5}\)，有 \(0\le b_{n,\lambda}<d\)。将有限矩阵 \(\widehat F_{n,T}\) 的本征值按重数递减排列为
\(\widehat f_1\ge\cdots\ge\widehat f_d\)，定义
\[
 M_{n,T,\lambda}
 =\operatorname{diag}(\widehat f_{b_{n,\lambda}+1},\ldots,\widehat f_d).
\tag{SI7}
\]
这只是一个有限实对称矩阵的谱演算。多重本征值不需要选取规范本征向量；对角数列的定义无歧义。删除数量只使用已知的 \(\alpha_\lambda\)，没有使用 \(U_n\) 或未知极限。

这些是精确数学公式。对于仅以任意实数或区间 oracle 给出的参数，不作统一有限算法承诺，尤其不忽略 floor 在整数边界处的判定问题。需要实际数值认证时，参数表示、整数选择、有限谱运算及舍入均须有独立的有效证书。

**定理 T14(a)：B3-O5 的无偏移形式。** 对全部上述参数、\(n\ge60,T\ge n+8\)，
\[
 s_n n_+(M_{n,T,\lambda}-\delta_TI)-a_{\Lambda,n}
 \le U_n(\lambda)\le
 s_n n_+(M_{n,T,\lambda}+\delta_TI)+a_{\Lambda,n}.
\tag{SI8}
\]
因此，例如明确取 \(T=n^2+8\)，即可在全部参数上得到 B3-O5 所要求的有限矩阵、明确 \(\delta_{n,\lambda}\) 和 \(a_{n,\lambda}\to0\)。这个固定深度选择本身不保证 B3-O6。

**证明。** 对任意实 \(t\)，谱序删除给出精确恒等式
\[
 n_+(M_{n,T,\lambda}+tI)
   =\big(n_+(\widehat F_{n,T}+tI)-b_{n,\lambda}\big)_+.
\tag{SI9}
\]
T12 的双边惯性比较和单调函数 \(x\mapsto(x-b)_+\) 因而夹住
\(s_n(N_\lambda(s_n)-b_{n,\lambda})_+\)。另一方面，由 (SI3)、\(U_n\ge0\) 和正部函数的 1-Lipschitz 性，
\[
 \left|U_n-s_n(N_\lambda(s_n)-b_{n,\lambda})_+\right|
 \le e_{\Lambda,n}+|\alpha_\lambda-s_nb_{n,\lambda}|
 \le a_{\Lambda,n}.
\tag{SI10}
\]
合并即得 (SI8)。证毕。

有限谱序删除是对原 T12 计数接口的精确实现，不意味着已识别一个空间上局域的“纯中心通道”。其用途是满足 B3-O5 的实际形式，并保留可检查的严格正指数及零窗。

## 3. 删除之后的误差窗：能完成什么

令
\[
 W^M_{n,T}=\operatorname{rank}
     \mathbf1_{[-\delta_T,\delta_T]}(M_{n,T,\lambda}),\qquad
 Z^M_n=\big[z_n-(b_{n,\lambda}-N_\lambda(s_n))_+\big]_+ .
\tag{SI11}
\]
**定理 T14(b)。** 固定 \(n,\lambda\) 后，\(W^M_{n,T}\) 在充分大 \(T\) 时等于 \(Z^M_n\)，且对每个允许的 \(T\) 都有
\[
 W^M_{n,T}\ge Z^M_n,\qquad
 \vartheta_n-e_{\Lambda,n}\le s_nZ^M_n\le\vartheta_n.
\tag{SI12}
\]
因此，对这一真实构造，
\[
 \exists T_n\ge n+8:\ s_nW^M_{n,T_n}\to0
 \quad\Longleftrightarrow\quad \vartheta_n\to0.
\tag{SI13}
\]

**证明。** 令 \(f_1\ge\cdots\ge f_d\) 为真实 \(F_{n,\lambda}\) 的本征值。有限维 min–max 给 \(|\widehat f_j-f_j|\le\delta_T\)。删除前 \(b\) 项后，剩余真实零值的个数恰为 (SI11) 的 \(Z^M_n\)。这些近似零值一直落在闭误差窗内；每个剩余非零值在充分大 \(T\) 后离开该窗。维数固定，故得到最终恒等及下界。又由 (SI3) 和 \(s_nb\le\alpha_\lambda\)，
\[
 s_n(b-N_\lambda(s_n))_+\le e_{\Lambda,n}.
\]
这证明 (SI12)，再逐层选择足够大的 \(T_n\)，得到 (SI13)。这里的存在性不提供共振层上的有效停止证书。证毕。

T13 已从有限数据构造：对有理 \(0<a<b\)、有理 \(0<\epsilon<b-a\)，有紧集
\(\mathcal J_{a,b,\epsilon}\subset[a,b]\setminus\mathcal R\)，测度至少 \(b-a-\epsilon\)，以及对整个集合共同适用的 \(T_n\)，使完整 \(\widehat F_{n,T_n}\) 的闭误差窗秩为零。于是本次记录矩阵在该类上满足
\[
 W^M_{n,T_n}(\lambda)=0,\qquad
 n_+(M_{n,T_n,\lambda})
   =\big(N_\lambda(s_n)-b_{n,\lambda}\big)_+ .
\tag{SI14}
\]
同一深度序列对区间中几乎每个参数最终成立。故 B3-O6 第一项在这些明列类上已完成；例如 \(\mathcal J_{1,2,1/2}\) 的测度至少 \(1/2\)。这复用 T13 的构造，不再计为一条新的参数集定理，也没有声称执行过该巨大有限认证。

对任何深度选择，(SI8) 还给出
\[
 \left|U_n-s_nn_+(M_{n,T_n,\lambda})\right|
 \le a_{\Lambda,n}+s_nW^M_{n,T_n}.
\tag{SI15}
\]
因此在窗质量消失时，两列具有同一聚点集和同一收敛性。**B3-O6 第二项仍需真实正惯性的渐近机制；(SI15) 是已证比较，不是该极限的证明。**

## 4. 真实通道误差的更强奇异值预算

本节回到 T7 的实际环带对象，避免用任意抽象模型改进目标。令 \(I=(\lambda/2,\lambda)\)，在 \(L^2(I,du)\) 上有
\[
 A=\sum_{k\ge0}2^{-k/2}T_k,\qquad
 B=\sum_{k\ge0}2^{-k/2}J_k,
\]
其中 \(T_k\) 的核为 \(2\sqrt{2^k}\cos(2\pi2^kxy)\)，
\(\Pi_k=\mathbf1_{(1/2,1]}(T_k^2)\)、\(J_k=\operatorname{sgn}(T_k)\Pi_k\)、\(d_k=\operatorname{rank}\Pi_k\)。
T7 的合成算子 \(W\)、Gram 算子 \(G=W^*W\)、带符号直和 \(Z\) 及 \(H=\sqrt GZ\sqrt G\) 保留原定义和非正交性。只调用其已证明的
\[
 \|T_k-J_k\|_2\le\sqrt{2\beta_k},\quad
 d_k\le\alpha_\Lambda2^k+\rho+2\beta_k,\quad
 \|(G-I)\iota_k\|_2\le2\sqrt{\beta_k},\quad 0\le G\le2I,
\tag{SI16}
\]
其中
\[
 \rho=\frac{\ln2}{\pi},\quad
 \beta_k=\beta_0+\beta_1k,\quad
 \beta_0=8+\frac{16}{\pi^2}(1+\ln_+(\Lambda^2/4)),\quad
 \beta_1=\frac{16\ln2}{\pi^2}.
\]
对整数 \(m\ge m_{0,k}=\lceil2\pi e\Lambda^22^k\rceil\)，单个真实核的 Taylor 近似 \(T_{k,m}\) 满足
\[
 \operatorname{rank}T_{k,m}\le m,\qquad
 \|T_k-T_{k,m}\|_2\le\Lambda2^{k/2}4^{-m}.
\tag{SI17}
\]
T7 (17) 的原核证明直接给出这个 HS 版本：实 Taylor 余项乘核振幅 \(2\sqrt{2^k}\)，再乘方形面积的平方根 \(|I|=\lambda/2\)。本节使用的是有限光滑通道，未处理无穷核的点值。

为给出全部常数，置
\[
 \beta_*=\beta_0+\beta_1,\quad
 d_*=(1-2^{-1/2})^{-2},\quad
 H_1=\sqrt{2\beta_*}\,d_*,\quad H_2=2\sqrt{\beta_*}\,d_*,
\]
\[
 \mathcal B=2\pi e\Lambda^2+\alpha_\Lambda+\rho+2\beta_0+\beta_1+3,
 \quad
 D_1=4\mathcal B(\Lambda+H_1),\quad D_Y=4\mathcal B H_2,
 \quad \ell(j)=1+\log_2j .
\tag{SI18}
\]

**有限秩—HS 尾引理。** 对全部 \(j\ge1\)，
\[
 s_j(A-B)\le D_1\frac{\sqrt{\ell(j)}}j,\qquad
 s_j((G-I)Z)\le D_Y\frac{\sqrt{\ell(j)}}j .
\tag{SI19}
\]

**证明。** 首先，对整数 \(K\ge0\)，
\[
 \sum_{k\ge K}2^{-k/2}\sqrt{k+1}
 \le d_*\sqrt{K+1}\,2^{-K/2}.
\]
这是因为 \(K+l+1\le(K+1)(l+1)\)，且
\(\sum_{l\ge0}\sqrt{l+1}\,2^{-l/2}\le d_*\)。
故 \(A-B\) 的 \(k\ge K\) 尾的 HS 范数不超过
\(H_1\sqrt{K+1}2^{-K/2}\)。整个级数在 HS 范数中收敛，并与原来的算子范数和一致。

对 \(k<K\)，用 \(T_{k,m_{0,k}+K}\) 代替 \(T_k\)，保留全部 \(J_k\)。这给出有限秩算子 \(X_K\)，且
\[
 \operatorname{rank}X_K
 \le\sum_{k<K}(m_{0,k}+K+d_k)\le\mathcal B2^K,
\]
\[
 \|A-B-X_K\|_2
 \le\Lambda K4^{-K}+H_1\sqrt{K+1}2^{-K/2}
 \le(\Lambda+H_1)\sqrt{K+1}2^{-K/2}\quad(K\ge1).
\tag{SI20}
\]
秩界逐项使用 \(\sum_{k<K}2^k=2^K-1\)、\(K\le2^K\)、
\(K(K-1)\le2^K\)、\(K^2\le2^{K+1}\)，不能将无限秩 \(T_k\) 直接计为有限秩。

对 \(Y=(G-I)Z\)，截取前 \(K\) 个直和域列得到 \(Y_K\)。其秩至多
\(\sum_{k<K}d_k\le\mathcal B2^K\)，而 (SI16) 给出
\[
 \|Y-Y_K\|_2\le H_2\sqrt{K+1}2^{-K/2}.
\tag{SI21}
\]
这里的列和在 HS 范数中绝对收敛，故仍是实际有界乘积 \(Y\)。

若 \(j\ge4\mathcal B\)，取 \(K=\lfloor\log_2(j/(2\mathcal B))\rfloor\ge1\)，则秩不超过 \(j/2\) 且 \(2^K>j/(4\mathcal B)\)。有限秩移位与 \(s_q(R)\le\|R\|_2/\sqrt q\) 给出
\[
 s_j(A-B)
 \le\sqrt{8\mathcal B}(\Lambda+H_1)\frac{\sqrt{\ell(j)}}j
 \le D_1\frac{\sqrt{\ell(j)}}j ,
\]
\(Y\) 同理。若 \(j<4\mathcal B\)，直接用全局 HS 界 \(H_1,H_2\)，亦被 (SI18) 的常数覆盖。证毕。

沿用 T7 中的 \(\|S_0\|_1\le\Gamma_\Lambda\)，以及
\[
 (\sqrt G-I)Z=(\sqrt G+I)^{-1}(G-I)Z,\qquad
 H-Z=((\sqrt G-I)Z)\sqrt G+((\sqrt G-I)Z)^*.
\]
由于逆范数至多 1，用两项奇异值和不等式，得到平方前的三组差
\[
 s_j(C'-\widehat A)\le D_0\frac{\sqrt{\ell(j)}}j,\quad
 s_j(A-B)\le D_1\frac{\sqrt{\ell(j)}}j,\quad
 s_j(H-Z)\le D_2\frac{\sqrt{\ell(j)}}j,
\]
\[
 D_0=\Gamma_\Lambda,\qquad D_2=2(1+\sqrt2)D_Y.
\tag{SI22}
\]
没有假定 \(G\) 可逆，也没有把 \(J_k\) 改为无符号投影。

**定理 T14(c)：更强的三组平方误差。** 令 \(C_*=C_*(\Lambda)\) 为 T7/T8 定量附录 (A5) 对六个正算子的共同弱界常数，置
\[
 \mathcal L_i=16\sqrt{C_*}\,D_i,\quad i=0,1,2.
\tag{SI23}
\]
则实际三组平方差
\(\mathcal E_0=C'^2-\widehat A^2\)、\(\mathcal E_1=A^2-B^2\)、
\(\mathcal E_2=H^2-Z^2\) 全部满足 (SI4)，对 \(0<\lambda\le\Lambda\) 一致。

**证明。** 每个平方前因子 \(X\) 的奇异值满足
\(s_j(X)\le\sqrt{C_*}\,j^{-1/2}\)，这正是旧共同弱界的平方根。对一对自伴算子 \(X,Y\)，保留乘积次序写
\[
 X^2-Y^2=X(X-Y)+(X-Y)Y.
\]
由 \(s_{2j-1}(PQ)\le s_j(P)s_j(Q)\) 和两项和不等式，得
\[
 s_{4j-3}(X^2-Y^2)
 \le2\sqrt{C_*}D_i\,\sqrt{\ell(j)}\,j^{-3/2}.
\]
对任意指标 \(q\) 取 \(j=\lceil q/4\rceil\)，有 \(4j-3\le q\)、\(j\ge q/4\)、\(\ell(j)\le\ell(q)\)，给出常数 16。证毕。

此改进不改变旧 T7/T8 的证明或状态，也未使用预先假定的中心分配。较强误差用在下面的真实窄窗上，而不是被误用为严格零阈值的符号估计。

## 5. 相对宽度 \(2^{-n/2}\) 乘多项式的真实窗口

定义完全明确的常数与序列
\[
 \Theta_\Lambda=4\max\{1,\mathcal L_0,\mathcal L_1,\mathcal L_2\},\qquad
 q_n=\left\lceil\frac{2^n}{n+1}\right\rceil,
\]
\[
 v_{\Lambda,n}=\Theta_\Lambda(n+1)^2\,2^{-n/2},\qquad
 h_{\Lambda,n}=\Theta_\Lambda(n+1)^3\,2^{-n/2},
\]
\[
 \mathfrak b_{\Lambda,n}
   =s_nQ_{n+1}+3s_n(q_n-1)
   \le s_nQ_{n+1}+\frac3{n+1}.
\tag{SI24}
\]
\(Q_k\) 仍为旧附录 (C1) 的明确二次多项式。

**定理 T14(d)：窄窗外计数。** 对整数 \(n\ge1\)，只要
\(v_{\Lambda,n}\le t\le1/4\)，便有
\[
 |s_nN_\lambda(s_n(1+t))-\alpha_\lambda|
 \le\mathfrak b_{\Lambda,n},
\]
\[
 |s_nN_\lambda(s_n(1-t))-2\alpha_\lambda|
 \le\mathfrak b_{\Lambda,n}.
\tag{SI25}
\]
这些估计对 \(0<\lambda\le\Lambda\) 一致。

**证明。** 因 \(q_n\le2^n\)、\(q_n\ge2^n/(n+1)\)，(SI4) 给
\[
 s_{q_n}(\mathcal E_i)
 \le\mathcal L_i(n+1)^2s_n^{3/2}
 \le s_nv_{\Lambda,n}/4.
\tag{SI26}
\]
在 T7 (26) 的三次实际 min–max 比较中取 \(\sigma=t/4\)。每组误差的严格奇异值计数
\(n(|\mathcal E_i|;s_n\sigma)\le q_n-1\)；相等时不计，故此处无需额外加 1。
两端移位阈值 \(1+t\pm3t/4\) 均在 \((1,2)\)，
\(1-t\pm3t/4\) 均在 \((1/2,1)\)。因而模型计数分别对应累计重数 \(M_{n-1}\)、\(M_n\)，由旧 (C1) 可用 \(s_nQ_{n+1}\) 控制。支付三组秩误差即得 (SI25)。证毕。

于是对真实半开窗口
\[
 \mathcal W_n(t)=\{j:s_n(1-t)<\mu_j\le s_n(1+t)\}
\]
有
\[
 \big|s_n\#\mathcal W_n(t)-\alpha_\lambda\big|
 \le2\mathfrak b_{\Lambda,n}.
\tag{SI27}
\]
当 \(v_{\Lambda,n}\le t_1\le t_2\le1/4\) 时，还得到
\[
 s_n\#\big(\mathcal W_n(t_2)\setminus\mathcal W_n(t_1)\big)
 \le4\mathfrak b_{\Lambda,n}.
\tag{SI28}
\]
上下端点的包含方式均由严格计数相减而来；(SI27) 包括所有精确中心本征值。

## 6. 全参数的明确内窗测度与阈值律

取 \(h_{n,\lambda}=h_{\Lambda,n}\)。对于单独指定的 \(\lambda\)，可以固定
\(\Lambda=\max\{1,\lambda\}\)；若要求共同参数范围，则固定同一个 \(\Lambda\)。
显然
\[
 \frac{h_{\Lambda,n}}{w_n}
 =\Theta_\Lambda(n+1)^3\,2^{-7n/15}\longrightarrow0,
 \qquad \frac{v_{\Lambda,n}}{h_{\Lambda,n}}=\frac1{n+1}.
\tag{SI29}
\]
所有以下渐近只要求充分大 \(n\)，此时
\(v_{\Lambda,n}\le w_n\le1/4\)；阈值由 (SI24) 的明确公式确定。前面有限多个 \(h_{n,\lambda}\) 仍按同一正数公式定义，不影响极限。

定义附件所要求的真实测度
\[
 \nu_{n,\lambda}
 =s_n\sum_{j\in\mathcal W_n(w_n)}
     \delta_{(\mu_j/s_n-1)/h_{\Lambda,n}},
 \qquad \nu_\lambda=\alpha_\lambda\delta_0.
\tag{SI30}
\]
**定理 T14(e)：B3-O7 在此内尺度成立。** \(\nu_\lambda\) 为有限正 Borel 测度，质量为 \(\alpha_\lambda\)。并且对全部充分大 \(n\)，
\[
 |\nu_{n,\lambda}(\mathbb R)-\alpha_\lambda|
 \le2\mathfrak b_{\Lambda,n},\qquad
 \nu_{n,\lambda}\{|x|>1/(n+1)\}\le4\mathfrak b_{\Lambda,n}.
\tag{SI31}
\]
对每个 \(f\in C_b(\mathbb R)\)，令
\(\omega_f(\epsilon)=\sup_{|x|\le\epsilon}|f(x)-f(0)|\)，则
\[
 \left|\int f\,d\nu_{n,\lambda}-\alpha_\lambda f(0)\right|
 \le(\alpha_\Lambda+2\mathfrak b_{\Lambda,n})\omega_f(1/(n+1))
       +10\mathfrak b_{\Lambda,n}\|f\|_\infty
 \longrightarrow0,
\tag{SI32}
\]
对 \(0<\lambda\le\Lambda\) 一致。此外对每个 \(R>0\)，
\[
 \limsup_{n\to\infty}\sup_{0<\lambda\le\Lambda}
       \nu_{n,\lambda}\{|x|>R\}=0.
\tag{SI33}
\]
这比附件要求的逐参数紧性更强。

**证明。** (SI27) 用于 \(t=w_n\) 给总质量界。若归一化坐标的绝对值大于 \(1/(n+1)\)，对应本征值在宽窗内但不在 \(\mathcal W_n(v_{\Lambda,n})\) 中；(SI28) 给尾质量界。下端点恰等于 \(-1/(n+1)\) 的可能质量不妨碍该包含关系。把积分分成内区和尾区，内区误差至多总质量乘 \(\omega_f\)，尾区误差至多 \(2\|f\|_\infty\) 乘尾质量，再支付总质量误差，得到 (SI32) 的系数 \(8+2=10\)。只使用 \(f\) 在原点连续及全局有界，不要求 \(f\) 在整个实轴上一致连续。最后固定 \(R>0\)，充分大 \(n\) 时 \(1/(n+1)<R\)，由 (SI31) 得 (SI33)。证毕。

**定理 T14(f)：B3-O8 的全部连续点。** 对每个固定实数 \(x\ne0\)，
\[
 \lim_{n\to\infty}s_nN_\lambda\big(s_n(1+h_{\Lambda,n}x)\big)
 =\begin{cases}
   2\alpha_\lambda,&x<0,\\
   \alpha_\lambda,&x>0.
  \end{cases}
 =\alpha_\lambda+\nu_\lambda((x,\infty)).
\tag{SI34}
\]
此收敛对 \(0<\lambda\le\Lambda\) 一致，充分大 \(n\) 后误差至多
\(\mathfrak b_{\Lambda,n}\)。

**证明。** 固定 \(x\ne0\) 后，\(t=h_{\Lambda,n}|x|\) 最终满足
\(v_{\Lambda,n}\le t\le1/4\)，因为二者比为 \((n+1)|x|\)，而 \(h_{\Lambda,n}\to0\)。直接应用 (SI25)。当 \(x<0\) 时阈值最终仍为正。证毕。

这里 \(x=0\) 是唯一非连续点，因为 \(\nu_\lambda(\{0\})=\alpha_\lambda>0\)。事实上对每个 \(n\) 都精确有
\[
 \nu_{n,\lambda}((0,\infty))=U_n,\qquad
 \nu_{n,\lambda}(\{0\})=\vartheta_n,\qquad
 \nu_{n,\lambda}((-\infty,0))=V_n.
\tag{SI35}
\]
三个指标函数均在极限的原点质量处不连续。故 (SI32) 不能给出这三个量的极限。全部归一化质量在此尺度收缩到 0，说明此尺度仍大于绝大部分实际谱偏移；不说明实际本征值等于中心。

## 7. 三种机制的结果与未闭合原因

### 7.1 有限惯性与误差窗机制

(SI7)—(SI15) 完成 B3-O5，并在 T13 的明确大测度类上把 B3-O6 第一项降为恒零。它排除了“主体项未真正移入矩阵”这个形式缺口，也精确量化删除主体时最多丢失的零质量。剩余障碍是随 \(n\) 增长的严格正指数；逐层有限认证没有提供跨层渐近。

一般参数上，(SI13) 仍要求 \(\vartheta_n\to0\)。没有证明该条件对所有共振参数成立，也不能通过增大 \(T\) 消去真实零值。

### 7.2 有限秩与 HS 尾机制

新估计 (SI4) 实际改进了旧平方误差，并得到更窄的明确内窗及全体有界连续测试函数的极限。它完成本次记录可以无条件闭合的 B3-O7、B3-O8。

但此机制只控制绝对谱位移，不能决定任意小偏移的符号。T12 §7 的一般对象类反例已经说明：即使无符号误差比任何幂都小，仍可保持任意上侧份额序列。本次记录不重复构造该反例，更不把它当作真实 \(K_\lambda\) 的反例。这里的新误差虽更强，仍没有跨越这个逻辑障碍。

### 7.3 精确缺陷、真实滤波与符号对称机制

真实对合给出 \(K_\lambda=I-P_\lambda F_2(I-P_\lambda)F_2P_\lambda\)，在 \(L^2(0,\lambda)\) 上右侧缺陷为正。这在谱端点 1 有明确方向；在中心 \(s_n\) 处则为
\((1-s_n)I-P_\lambda F_2(I-P_\lambda)F_2P_\lambda\)，两项竞争，不能由缺陷正性推出中心偏移方向。

T13 的有限余维滤波确实保留中心份额至 \(m2^{-n}\) 误差，并使伸缩修正超小；其跨参数比较仍含闭窗质量 \(\mathcal Q_{n,m}\)。本次记录新定理控制的是宽度至少 \(v_{\Lambda,n}\) 的外计数，而 T13 在 \(m=n^2\) 时的相对宽度远小于它。在更窄的闭中心窗，(SI31) 不给质量消失；它甚至容许全部 \(\alpha_\lambda\) 质量继续停留其中。故不能删去 \(\mathcal Q_{n,m}\)。

文献核对也没有提供缺失符号：[L1] 的半分结论要求固定自伴算子的酉反对称关系模去指定弱理想的小量；[L2] 的近周期定理只覆盖离谱端点固定距离的区域；[L3] 传递 Schur 惯性而不决定补矩阵符号。本次记录未构造真实中心矩阵的反对称酉共轭，不能预设 \(u_\lambda=\alpha_\lambda/2\)。

## 8. 精确余项与验收边界

本次记录各项状态如下：

| 目标 | 本次记录结论 | 量词与限制 |
|---|---|---|
| B3-O5 | 已证，(SI7)—(SI10) | 全部 \(\lambda>0\)，明确 \(a,\delta\)，有限真实数据 |
| B3-O6 窗质量 | 在 \(\mathcal J_{a,b,\epsilon}\) 全层为零；同一表在区间几乎处处最终为零 | 一般参数的存在性恰等价于 \(\vartheta_n\to0\) |
| B3-O6 正惯性极限 | 未证 | 尚无结构性 \(u_\lambda\)，也无真实反例参数及两条子列 |
| B3-O7 | 已证，(SI29)—(SI33) | 明确 \(h=\Theta_\Lambda(n+1)^3\,2^{-n/2}\)，极限 \(\alpha_\lambda\delta_0\) |
| B3-O8 | 已证，(SI34) | 极限测度的全部连续点 \(x\ne0\) |
| 原点分配 | 未证 | (SI35) 保留上、等、下三类；不由弱收敛推断 |

精确的下一承重目标可以直接在 \(\mathcal J_{1,2,1/2}\) 上陈述：对其 T13 共同精度表和本文 (SI7) 的真实有限矩阵，证明
\[
 \forall\lambda\in\mathcal J_{1,2,1/2}\quad
 s_nn_+(M_{n,T_n,\lambda})\longrightarrow u_\lambda
\tag{SI36}
\]
并从真实通道给出 \(u_\lambda\) 的结构性公式或严格分类；若不收敛，则须给真实参数及不同极限子列。这一类上误差窗前件已齐备，无须再以“先构造非共振类”作为缺失输入。

对全参数目标还须判定精确重数，或采用能直接处理中心零质量的其他比较。若希望得到非退化的更细过渡测度，须另选更小尺度并证明其紧性、全序列极限及原点分配；本文不宣称 \(h_{\Lambda,n}\) 是实际最细尺度。

若 (SI36) 或对应的全参数中心结论成立，中心计数与能量后果直接复用 T10/T12 的既有接口，不再重计为新定理。B3-O1、B3-O2、B3 均保持 partially_proved；B3-O3 的强 H3 例外问题及其他单元原状态保持。

## 9. 来源与适用范围

承重的内部来源是 T4、T7/T8 及其定量附录、T10、T12、T13；具体固定路径和哈希见本次记录来源记录。T14 的新预算在正文直接证明，不依赖以下外部定理作为未验证黑箱。

- **[L1]** A. Pushnitski、D. Yafaev，*Spectral asymptotics for compact self-adjoint Hankel operators*，J. Spectr. Theory 6 (2016), 921–953，[正式全文](https://ems.press/content/serial-article-files/33593)，Theorems 2.3、2.7、3.2、3.3。局部化处理固定有限族算子的正负幂次谱计数；半分机制另有酉反对称模弱理想前提。它没有给出本题移动二进中心的原子内分配。
- **[L2]** M. Levitin、A. V. Sobolev、D. Sobolev，*On the near periodicity of eigenvalues of Toeplitz matrices*，[作者稿](https://discovery.ucl.ac.uk/id/eprint/1575575/1/On%20the%20near%20periodicity%20of%20eigenvalues%20of%20Toeplitz%20Matrices.pdf)，页眉 arXiv:1006.2462v1（2010-06-12），§2、Theorem 2.1。保留平方压缩的正缺陷恒等式；近周期结论有有理跳点条件和离端点固定距离条件，不直接适用于本题中心。
- **[L3]** G. Berkolaiko、P. Kuchment，*Spectral shift via “lateral” perturbation*，J. Spectr. Theory 12 (2022), 83–104，[正式全文](https://ems.press/content/serial-article-files/33861)，Theorem 2.7，pp.88–89。核对自伴块、定义域、补块 Fredholm 及广义逆条件；本题 T12 已直接证明带显式可逆预算的特例，本文不重复计为新原理。

文献协作仅定位来源；本次记录检查为作者自查，没有使用子代理作独立复核。没有谱数值实验、Thm-CA 证书、研究内容提交、推送、PR 或合并。
