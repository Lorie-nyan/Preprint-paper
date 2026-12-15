# T17：真实中心的窄窗、Gamma 核心与有限阈值铅笔

日期：2026-10-17 UTC。接续 T15 的 RA27 与 T16 的 B-W。本文新证明的状态为 `proved_pending_review`；两项原目标仍为 `partially_proved`。本文没有证明正惯性密度收敛，没有取得结构性中心值，也没有证明真实反集中或实际振荡反例。

本次记录的实际增量是：将 B-W 无条件地迁移到 T16 的固定核心；识别这个真实核心的全部 Fourier 系数；把其移动阈值谱精确压缩到有尾逆预算的有限 Gamma–Cauchy 铅笔；并把 B-W 等价地放回 RA27 的同一个中心矩阵。所有表示均保留真实权重、相位和闭窗端点，不把表示公式本身当作待证渐近的答案。

## 1. 对象、量词与已有承重输入

内积对第二变元线性，特征值和谱投影秩均计重数。固定
\[
s_n=2^{-n},\quad r_n=2^{-n/2},\quad d=2^n,\quad
\alpha_\lambda=\lambda^2/2,\quad L=\ln2,\quad a=2^{-1/2}.
\tag{CP1}
\]
真实正算子为原稿的 \(K_\lambda\)，其非零谱为 \(\mu_j(\lambda)\)。T13 在 \(L^2(0,\infty;dx)\) 上的真实紧自伴 Hankel 算子记为 \(H_\lambda\)，满足 \(H_\lambda^2\simeq K_\lambda\)。本文只研究该集中算子，不引入完整 Weil 型结论。

对紧算子 \(A\) 及 \(r>w>0\)，定义闭窗
\[
W_A(r,w)=\operatorname{rank}\mathbf1_{[r-w,r+w]}(|A|).
\tag{CP2}
\]
T16 的 B-W 的完整量词是
\[
\forall\lambda>0\ \forall\epsilon>0:\qquad
d^{-1}W_{H_\lambda}(r_n,r_n e^{-\epsilon nd})\longrightarrow0.
\tag{CP3}
\]
以下等价命题逐个固定 \(\lambda>0\) 成立；除显式注明外，不宣称对参数一致收敛。

T15 已在同一零稳定化空间构造
\(X_\lambda\simeq K_\lambda\oplus0\)、\(Y_\lambda=Z_\lambda^2\oplus0\)。删去 \(X-Y\) 中绝对谱值大于 \(\eta_ns_n\) 的部分 \(A_n\)，令
\[
R_n=X-Y-A_n,\quad X'_n=Y+R_n=X-A_n,\quad
\eta_n=\frac1{16(n+1)},\quad \rho_n=\operatorname{rank}A_n.
\]
其已证预算为
\[
\|R_n\|\le\eta_ns_n,\qquad
\rho_n=O_\Lambda((n+1)2^{2n/3})=o_\Lambda(d),
\quad 0<\lambda\le\Lambda.
\tag{CP4}
\]
令 \(P_n=\mathbf1_{\{s_n\}}(Y)\)、\(Q_n=I-P_n\)，
\[
D_n=Q_n(Y-s_nI+R_n)Q_n,\qquad
S_{n,\lambda}=P_nR_nP_n-P_nR_nQ_nD_n^{-1}Q_nR_nP_n.
\tag{CP5}
\]
T15 给出 \(\dim P_n=\alpha_\lambda d+O_\Lambda(n+1)\)、
\(\operatorname{dist}(0,\sigma(D_n))\ge s_n(1/2-\eta_n)\)，并证明
\(U_n=d^{-1}n_+(S_{n,\lambda})+o_\Lambda(1)\)。因此 RA27 原目标原样保留：从真实结构独立确定 \(u_\lambda\)，然后证明
\[
\forall\lambda\in\mathcal J_{1,2,1/2}\ \forall\epsilon>0\
\exists n_0(\lambda,\epsilon)\ \forall n\ge n_0:\quad
|d^{-1}n_+(S_{n,\lambda})-u_\lambda|<\epsilon.
\tag{CP6}
\]
\(\mathcal J_{1,2,1/2}\subset[1,2]\) 是 T13 已构造、测度至少为 \(1/2\) 的紧非共振类。它只排除精确共振，不含本次记录需要的定量谱距结论。不能把未知极限本身定义为 \(u_\lambda\)。

T16 的另一个承重输入是固定核心
\[
\mathcal T_\lambda=\mathcal T_\lambda^{(1)}
=\lim_{k\to\infty}a^{-k}H_{a^k\lambda}B_{1/2}.
\tag{CP7}
\]
极限为算子范数极限。对每个整数 \(m\ge1\)，真实滤波算子 \(H_\lambda^{(m)}\) 与核心 \(\mathcal T_\lambda^{(m)}\) 满足
\[
\begin{gathered}
H_\lambda^2-(H_\lambda^{(m)})^2\ge0,
\quad \operatorname{rank}\bigl(H_\lambda^2-(H_\lambda^{(m)})^2\bigr)\le m,\\
\mathcal T_\lambda^2-(\mathcal T_\lambda^{(m)})^2\ge0,
\quad \operatorname{rank}\bigl(\mathcal T_\lambda^2-(\mathcal T_\lambda^{(m)})^2\bigr)\le m-1,\\
\|H_\lambda^{(m)}-\mathcal T_\lambda^{(m)}\|
\le\zeta_{\Lambda,m}:=\frac{4\Lambda(\pi\Lambda^2)^{2m}}{(2m)!}.
\end{gathered}
\tag{CP8}
\]
这些是平方之差的有限秩陈述；没有假设 \(H-H^{(m)}\) 有限秩。

## 2. B-W 在真实算子与固定核心之间双向迁移

**定理 1（无条件等价）。** 对每个固定 \(\lambda>0\)，(CP3) 在该参数成立，当且仅当
\[
\forall\epsilon>0:\quad
d^{-1}W_{\mathcal T_\lambda}(r_n,r_n e^{-\epsilon nd})\to0.
\tag{CP9}
\]
此定理不预先假设滤波窗消失。

**证明。** 若 \(A,B\ge0\)、\(A-B\ge0\) 且差的秩至多 \(h\)，则对每个正阈值，严格计数差与非严格计数差各在 \([0,h]\) 内。因此对于任意闭区间 \([v,u]\subset(0,\infty)\)，
\[
|\operatorname{rank}\mathbf1_{[v,u]}(A)
-\operatorname{rank}\mathbf1_{[v,u]}(B)|\le h.
\]
这里使用 \(N^{\ge}(v)-N^>(u)\)，所以保留两个端点；预算是 \(h\)，不必付 \(2h\)。另一方面，\(\|C-D\|\le\delta\) 给出逐项奇异值差不超过 \(\delta\)，故 \(W_C(r,w)\le W_D(r,w+\delta)\)，只要膨胀后的下端点仍为正。

依次使用 (CP8) 的两个正有限秩比较和一个范数比较，得到
\[
\begin{aligned}
W_{H_\lambda}(r,w)&\le W_{\mathcal T_\lambda}(r,w+\zeta_{\Lambda,m})+2m-1,\\
W_{\mathcal T_\lambda}(r,w)&\le W_{H_\lambda}(r,w+\zeta_{\Lambda,m})+2m-1.
\end{aligned}
\tag{CP10}
\]
固定整数 \(q\ge1\)，取 \(m_n=\lceil d/q\rceil\)。阶乘下界或 Stirling 公式给出
\[
\ln(\zeta_{\Lambda,m_n}/r_n)
=-\frac{2\ln2}{q}nd+O_{\Lambda,q}(d+n),
\]
故充分大 \(n\) 时
\(\zeta_{\Lambda,m_n}/r_n\le e^{-(\ln2/q)nd}\)。给定 \(\epsilon>0\)，令
\(\epsilon'=\frac12\min\{\epsilon,\ln2/q\}>0\)。最终有
\[
r_n e^{-\epsilon nd}+\zeta_{\Lambda,m_n}
\le r_ne^{-\epsilon'nd}.
\]
如果 (CP9) 成立，(CP10) 除以 \(d\) 后给出 (CP3) 左侧的上极限不超过 \(2/q\)。依次令 \(n\to\infty\)、\(q\to\infty\) 得零。交换两算子即得逆向。整个过程先固定 \(q\)，没有把 \(\lceil d/q\rceil\) 对固定 \(q\) 误称为 \(o(d)\)。证毕。

## 3. 同一个真实中心矩阵承载两项目标

**定理 2（真实中心闭窗）。** 记 \(c_n=1+9\eta_n^2\)。对充分大 \(n\)、\(0<h\le s_n/8\)，有
\[
\begin{split}
\operatorname{rank}\mathbf1_{[-h,h]}(S_{n,\lambda})-2\rho_n
&\le\operatorname{rank}\mathbf1_{[s_n-h,s_n+h]}(K_\lambda)\\
&\le\operatorname{rank}\mathbf1_{[-c_nh,c_nh]}(S_{n,\lambda})+2\rho_n.
\end{split}
\tag{CP11}
\]
因而固定 \(\lambda>0\) 时，B-W 等价于
\[
\forall\epsilon>0:\qquad
d^{-1}\operatorname{rank}\mathbf1_{[-s_ne^{-\epsilon nd},\,s_ne^{-\epsilon nd}]}
(S_{n,\lambda})\longrightarrow0.
\tag{CP12}
\]

**证明。** 在 \(|t|\le s_n/8\) 上定义精确中心铅笔
\[
S_n(t)=P_nR_nP_n-tP_n
-P_nR_nQ_n(D_n-tQ_n)^{-1}Q_nR_nP_n.
\tag{CP13}
\]
补块间隙至少为 \(s_n(3/8-\eta_n)>s_n/3\)，故其逆范数不超过 \(3/s_n\)。微分给出
\[
S_n'(t)=-P_n-P_nR_nQ_n(D_n-tQ_n)^{-2}Q_nR_nP_n,
\qquad -c_nP_n\le S_n'(t)\le-P_n.
\tag{CP14}
\]
补块在这段参数区间没有过零，其正指数保持 T15 的 \(M_{n-1}\)。Schur 合同于是给出
\(N_{X'_n}(s_n+t)=M_{n-1}+n_+(S_n(t))\)，零重数也相等。

把 \(S_n(t)\) 的本征值按序排列，记为 \(\tau_i(t)\)。极小极大原理和 (CP14) 表明它们连续且严格递减，下降斜率的积分界在 \(1\) 与 \(c_n\) 之间。每个分支在 \([-h,h]\) 至多过零一次。若 \(|\tau_i(0)|\le h\)，它必在此闭区间过零；若它在此闭区间过零，则 \(|\tau_i(0)|\le c_nh\)。带重数的过零总数恰是 \(X'_n\) 在 \([s_n-h,s_n+h]\) 的谱投影秩，包括端点。得到了不含 \(2\rho_n\) 的 (CP11)。

再用 \(X-X'_n=A_n\) 的秩界。这里 \(A_n\) 未必半正，故分别比较上下两个阈值，闭窗秩差至多 \(2\rho_n\)。零延拓不影响正区间计数，得到 (CP11)。

最后，设 \(v=e^{-\epsilon nd}<1\)。奇异值闭窗平方后为
\([s_n(1-v)^2,s_n(1+v)^2]\)，它包含 \([s_n-s_nv,s_n+s_nv]\)，并包含于 \([s_n-3s_nv,s_n+3s_nv]\)。所有固定常数因子均可由将 \(\epsilon\) 改为 \(\epsilon/2\) 吸收；\(c_n\) 有界，且 \(d^{-1}\rho_n\to0\)。依次用 (CP11) 两侧即得充要性。证毕。

因此 RA27 需要这个真实 \(S_{n,\lambda}\) 的正惯性密度，B-W 需要同一个矩阵在 (CP12) 尺度的零附近质量。后者即使成立，也不单独决定正负两侧的份额。

## 4. 真实固定核心的全部 Fourier 系数

**定理 3（带权圆周 Hankel 表示）。** 令
\[
f(u)=\cos(2\pi u)-\frac{\sin(2\pi u)}{2\pi u},\qquad
\mathscr P(t)=\sum_{\ell\in\mathbb Z}f(e^{\ell L-t}).
\tag{CP15}
\]
右式定义一个 \(L\)-周期分布，不宣称逐点收敛。置 \(\omega_q=2\pi q/L\)，其 Fourier 系数为
\[
\begin{split}
b_0&=-1/L,\\
b_q&=\frac1L\frac{i\omega_q}{i\omega_q-1}(2\pi)^{-i\omega_q}
\Gamma(i\omega_q)\cosh(\pi\omega_q/2),\qquad q\ne0,\\
b_{-q}&=\overline{b_q},\qquad
|b_q|^2=\frac{\pi|\omega_q|}{2L^2(1+\omega_q^2)}
\coth\frac{\pi|\omega_q|}{2}\sim\frac1{4L|q|}.
\end{split}
\tag{CP16}
\]
在 \(L^2(0,L;dx)\) 上用正交归一基
\(\phi_q(x)=L^{-1/2}e^{i\omega_qx}\) 定义
\[
J_\lambda\phi_q
=L b_{-q}e^{i\omega_q\ln\lambda^2}\phi_{-q},
\qquad w(x)=e^{-x/2}.
\tag{CP17}
\]
则 \(J_\lambda\) 紧自伴。T16 的满等距映射
\((Eg)(x+jL)=a^jg(x)/\sqrt2\) 给出
\[
\mathcal T_\lambda=E\mathcal R_\lambda E^*,\qquad
\boxed{\ \mathcal R_\lambda=2\lambda M_wJ_\lambda M_w\ }.
\tag{CP18}
\]

**证明分布收敛及实际对象识别。** 小参数端 \(f(u)=O(u^2)\)。对任意光滑周期测试函数 \(\varphi\)，大参数端的积分
\(\int_1^\infty f(u)\varphi(-\ln u)\,du/u\) 收敛：sinc 项绝对可积，余弦项的振幅 \(\varphi(-\ln u)/u\) 导数为 \(O(u^{-2})\)，分部积分一次即可。这个估计由有限个测试函数半范数控制，因而定义分布。分割为 dyadic 区间即得 (CP15) 的分布周期化，重排指标给出周期性。

对核 \(h(z)=\lambda e^{-z/2}\cos(2\pi c e^{-z})\)，滤波 \(B_{1/2}\) 给出
\[
h(z)-\int_0^\infty e^{-t/2}h(z+t)\,dt
=\lambda e^{-z/2}f(c e^{-z}).
\]
T13 (AB11) 的有限 Euler 核是
\(\lambda e^{-z/2}[\sum_{j=0}^N\cos(2\pi2^j\lambda^2e^{-z})-\cos(\pi\lambda^2e^{-z})]\)。
所以 \(a^{-k}H_{a^k\lambda}B_{1/2}\) 的核，在先取 \(N\to\infty\) 后，分布意义为
\[
\lambda e^{-z/2}
\left[\sum_{\ell=-k}^\infty f(2^\ell\lambda^2e^{-z})
-f(2^{-k-1}\lambda^2e^{-z})\right].
\]
再取 \(k\to\infty\)，末项消失，得到
\(\lambda e^{-z/2}\mathscr P(z-\ln\lambda^2)\)。两个算子极限分别由 T1 和 T16 的范数收敛保证；这里的分布计算只识别已经存在的极限。

**证明 Fourier 系数。** 展开周期化后换元 \(u=e^{\ell L-t}\)，有
\[
b_q=\frac1L\int_0^\infty f(u)u^{i\omega_q-1}\,du.
\]
Mellin 积分在条带 \(-2<\operatorname{Re}s<1\) 中全纯：零端由二阶消失控制，大参数端余弦积分用一次分部积分，sinc 项用绝对收敛，紧子条带上连同对数导数一致。先在 \(0<\operatorname{Re}s<1\) 用带阻尼的 Gamma 积分求余弦项，正弦项再分部积分，得
\[
\int_0^\infty f(u)u^{s-1}\,du
=\frac{s}{s-1}(2\pi)^{-s}\Gamma(s)\cos(\pi s/2).
\tag{CP19}
\]
由解析延拓，此式在共同条带成立，右侧的表面奇点取可去值；特别 \(s=0\) 的值为 \(-1\)。代入 \(s=i\omega_q\) 得 (CP16) 前两行。Gamma 反射式与递推式给出
\(|\Gamma(iy)|^2=\pi/(y\sinh\pi y)\)；与 \(\cosh^2(\pi y/2)\) 相乘即得模平方公式。该模恒等式亦核对 NIST DLMF 5.4.3。

**证明算子表示。** Fourier 公式 (CP17) 等价于分布核
\(\mathscr P(x+y-\ln\lambda^2)\)。由 (CP16)，系数趋零并满足共轭关系，所以它定义有界紧自伴算子。\(q=0\) 的本征值为 \(-1\)，每对 \(q,-q\)、\(q\ge1\)，本征值为 \(\pm L|b_q|\)。对 \(E^*\mathcal T E\) 作区间分块，核中两个方向的几何求和各为 \(\sum_{j\ge0}a^{2j}=2\)，而两个等距归一化因子合为 \(1/2\)，总因子恰为 \(2\)。先对支撑于开区间的光滑函数作分布配对，再由有界性延拓，得到 (CP18)。证毕。

令 \(V=M_{e^x}\)，则 \(I\le V\le2I\)。对 \(r>0\)、\(\sigma\in\{+1,-1\}\)，定义真正的阈值铅笔
\[
\mathscr L_\sigma(r)=\sigma2\lambda J_\lambda-rV.
\tag{CP20}
\]
可逆合同 \(\sigma\mathcal R_\lambda-rI=M_w\mathscr L_\sigma(r)M_w\) 保留正指数和零重数，因此
\[
\begin{split}
N_\lambda^\circ(r^2)&=\sum_{\sigma=\pm1}n_+(\mathscr L_\sigma(r)),\\
\dim\ker(\mathcal T_\lambda^2-r^2I)&=
\sum_{\sigma=\pm1}n_0(\mathscr L_\sigma(r)).
\end{split}
\tag{CP21}
\]
各正指数有限，因为 \(-rV\le-rI\) 且 \(J_\lambda\) 紧。权重的全部矩阵元是
\[
V_{pq}=\frac1{L[1+i(\omega_q-\omega_p)]},\qquad
(V^{-1})_{pq}=\frac1{2L[1-i(\omega_q-\omega_p)]}.
\tag{CP22}
\]
故这是实际 Gamma 系数乘反射与 Cauchy 型 Toeplitz 权重之差，包含全部相位。合同不能删去 \(V\)；\(\mathcal R_\lambda^2=4\lambda^2M_wJ_\lambda M_{e^{-x}}J_\lambda M_w\)，中间权重也不能交换出去。

## 5. 有明确尾逆预算的有限阈值铅笔

**定理 4（精确有限消元及闭窗）。** 固定 \(\Lambda\ge\lambda>0\)，记
\[
\kappa^2=\frac L4\coth\frac{\pi^2}{L},\qquad
m_n=\max\{1,\lceil64\Lambda^2\kappa^2/r_n^2\rceil\}.
\tag{CP23}
\]
本节的 \(m_n\) 是 Fourier 截断阶数，**不是** §2 的等距滤波余维。令 \(P\) 投影到 \(\operatorname{span}\{\phi_q:|q|\le m_n\}\)，\(Q=I-P\)，\(V_Q=QVQ|_{Q\mathcal H}\)。对 \(r\in[r_n/2,3r_n/2]\)，定义
\[
\begin{split}
A_\sigma(r)&=rV_Q-\sigma2\lambda QJ_\lambda Q,\\
F_{n,\sigma}(r)&=\sigma2\lambda PJ_\lambda P-rPVP
+r^2PVQ A_\sigma(r)^{-1}QVP.
\end{split}
\tag{CP24}
\]
则 \(A_\sigma(r)\ge(r/2)I\)，且
\[
\begin{gathered}
\|A_\sigma(r)^{-1}\|\le2/r,\qquad
n_+(\mathscr L_\sigma(r))=n_+(F_{n,\sigma}(r)),\\
n_0(\mathscr L_\sigma(r))=n_0(F_{n,\sigma}(r)),\qquad
\dim F_{n,\sigma}=2m_n+1=O_\Lambda(d).
\end{gathered}
\tag{CP25}
\]
此外，\(-34I\le F_{n,\sigma}'(r)\le-I\)。故对于 \(0<w\le r_n/2\)，
\[
\sum_{\sigma=\pm1}\operatorname{rank}\mathbf1_{[-w,w]}(F_{n,\sigma}(r_n))
\le W_{\mathcal T_\lambda}(r_n,w)
\le\sum_{\sigma=\pm1}\operatorname{rank}\mathbf1_{[-34w,34w]}(F_{n,\sigma}(r_n)).
\tag{CP26}
\]

**证明。** 对 \(q\ge1\)，由 (CP16) 及 \(\omega/(1+\omega^2)\le1/\omega\) 得
\(L|b_q|\le\kappa/\sqrt q\)。\(P,Q\) 均约化 \(J_\lambda\)，所以
\[
2\lambda\|QJ_\lambda Q\|
\le\frac{2\Lambda\kappa}{\sqrt{m_n+1}}\le r_n/4\le r/2.
\]
这证明尾块的正下界。\(\mathscr L_\sigma\) 的尾块为 \(-A_\sigma\)，交叉块为 \(-rPVQ\)。精确 Schur 消元得 (CP24) 的正号修正，以及 (CP25) 的惯性与核维数等式。

为控制阈值移动，令
\[
Z_\sigma(r)v=(v,-rA_\sigma(r)^{-1}QVPv).
\]
这是消去尾部的图映射，满足
\(\mathscr L_\sigma(r)Z_\sigma(r)v=(F_{n,\sigma}(r)v,0)\)。
对 \(F=Z^*\mathscr L Z\) 微分时，\(Z'\) 的头部为零，故两项含 \(Z'\) 的交叉项为零，得到
\[
F_{n,\sigma}'(r)=-Z_\sigma(r)^*VZ_\sigma(r).
\tag{CP27}
\]
由 \(I\le V\le2I\)、\(\|rA^{-1}QVP\|\le4\)，有
\(I\le Z^*VZ\le34I\)。按序本征值的过零论证与定理 2 相同。用 (CP21) 在上下端点的严格／非严格计数差，得到 (CP26)，不遗漏精确等号质量。证毕。

尾逆有不依赖未知小谱的收敛预算。置
\(B_\sigma=(\sigma2\lambda/r)V_Q^{-1}QJ_\lambda Q\)，则 \(\|B_\sigma\|\le1/2\)，
\[
A_\sigma^{-1}=\frac1r\sum_{j=0}^\infty B_\sigma^jV_Q^{-1}.
\tag{CP28}
\]
截取 \(j=0,\ldots,T\) 后的尾逆误差不超过 \(2^{-T}/r\)，所得有限铅笔 \(F_{n,\sigma}^{[T]}\) 满足
\[
\|F_{n,\sigma}(r)-F_{n,\sigma}^{[T]}(r)\|
\le4r,2^{-T}.
\tag{CP29}
\]
尽管 \(B_\sigma\) 未必自伴，乘积 \(B_\sigma^jV_Q^{-1}\) 是交替排列的自伴因子之回文积，故每个截断仍自伴。为使 \(V_Q^{-1}\) 的含义也完全明确，可使用正算子分块逆恒等式
\[
V_Q^{-1}=QV^{-1}Q-QV^{-1}P(PV^{-1}P)^{-1}PV^{-1}Q.
\tag{CP30}
\]
其中 \(PV^{-1}P\ge I/2\)，有限逆无奇异性；全部乘法算子矩阵元已由 (CP22) 给出。式 (CP28)—(CP30) 是显式、收敛的解析表示。它仍含无限求和，本文没有运行条目求和与舍入误差认证，因此不称为已执行数值证书。

结合定理 1、(CP26) 以及固定常数的吸收，B-W 还等价于
\[
\forall\epsilon>0:\quad
d^{-1}\sum_{\sigma=\pm1}\operatorname{rank}
\mathbf1_{[-r_ne^{-\epsilon nd},\,r_ne^{-\epsilon nd}]}
(F_{n,\sigma}(r_n))\to0.
\tag{CP31}
\]
这避免了对未知中心补块先假设可逆：已消去的尾部确有明确下界。未解决的正是剩余 \(O(d)\) 维真实矩阵自身的超小零窗，而不是尾逆的存在。

## 6. 本次记录实际尝试的闭合机制与断点

### 6.1 保留全部通道的算子序与泄漏

令 \(P=\mathbf1_{(\lambda/2,\lambda)}\)、\(U_k=L_{2^k}F_0\)、\(T_k=PU_kP\)，以及 \(L_k=(I-P)U_kP\)。真实 Fourier 对合给出 \(U_jU_k=L_{2^{j-k}}\)；互不交叠的 dyadic 环带给出 \(PL_{2^{j-k}}P=\delta_{jk}P\)。故
\[
T_jT_k+L_j^*L_k=\delta_{jk}I.
\tag{CP32}
\]
对任意 \(c\in\ell^2\)，先用有限和恒等式，再用其尾和范数至多 \(\|c_{\rm tail}\|_2\) 取极限，得到
\((\sum c_kT_k)^*(\sum c_kT_k)+(\sum c_kL_k)^*(\sum c_kL_k)=\|c\|_2^2I\)。特别对 \(c_k=2^{-k/2}\)，真实环带算子 \(A=\sum c_kT_k\) 满足 \(A^2+\mathcal L^*\mathcal L=2I\)。这保留了交叉项，但仅把中心改写为 \((2-s_n)I-\mathcal L^*\mathcal L\)，未确定其符号。

更具体地，写 \(A=2^{-n/2}T_n+B_n\)，对单位向量 \(g\) 置 \(\delta=1-\|T_ng\|^2\)。由 \(\sum T_k^2\le I\) 得
\(\|B_ng\|\le\sqrt{2-s_n}\sqrt\delta\)，而
\[
\langle g,(A^2-s_nI)g\rangle
=-s_n\delta+2r_n\operatorname{Re}\langle T_ng,B_ng\rangle+\|B_ng\|^2.
\tag{CP33}
\]
现有交叉项界只有缺陷的平方根阶，负项却是缺陷一阶。加强无符号泄漏估计不能自动证明负项占优。需要保相位交叉矩阵或其 Schur 消元后的符号估计。没有据此选定 \(u_\lambda=0\)、\(\alpha_\lambda/2\) 或 \(\alpha_\lambda\)。

### 6.2 显式 Gamma 系数与行列式非消去

(CP16)—(CP31) 已把真实谱落到具体矩阵，且尾逆可控。但无权 \(J_\lambda\) 的 \(\pm\) 配对不等于 \(\mathcal R_\lambda^2\) 在正阈值两侧的配对。可逆合同必须同时保留 \(rV\)。裸 Cauchy 行列式的乘积公式也不能用于“Gamma 反射项减 Cauchy 权重再加 Schur 项”的行列式；其中存在相位相消，本文尚无其下界。

通常的 Gamma 大频率模渐近只能控制外层尺度，不能将极小本征值的符号或距离下界从余项中读出。尾逆逼近达到 \(e^{-\epsilon nd}\) 量级需要取相应深度的 \(T\)，但即使拥有任意精度的条目，仍需惯性或小谱质量估计。这是分析目标，不能以算法可写代替。

### 6.3 定量唯一延拓、解析小值集与 Schmidt 子空间

T9 的唯一延拓证明排除了整段初始空白，支撑严格参数单调。要由它推出 B-W，还需相应大量平移向量的 Gram 最小奇异值下界，且尺度必须随层受控。现有弱 Schatten 预算只控制上界，未给出这个观测下界；多项式尾误差也不能直接吸收到指数小的下界中。因此定性唯一延拓没有完成量化。

尝试将有限 Euler 近似代入 Remez／Cartan 机制时，仍缺可用于实际矩阵的共同复邻域、非零归一化及随维数增长的损失界。定理 4 只解决中心以外尾块的可逆性，不能把这个尾块下界当作剩余矩阵内部的大可逆补块。尤其本文没有证明“几乎处处参数的 B-W”，更没有从几乎处处结论推出指定紧类全体参数的 RA27。

Gérard–Pushnitski 的 weighted model space 定理给出奇异子空间的结构，而不会为本题自动提供其内函数次数或邻近奇异值间距。其 Lemma 1.3 中内函数符号的平方本来就可形成任意高有限维的投影，说明一般 Hankel 结构不能单独限制重数。该观察仅界定方法边界，不是本题的重数反例。本文所需估计不能从这个定理的名称直接推出。

## 7. 准确剩余命题及一个有实质内容的下一估计

**RA27 仍为 (CP6)。** 定理 2 没有给出任何 \(n_+(S_{n,\lambda})\) 的密度主项。下一步必须证明实际正负子空间的密度，或控制 (CP33)／T15 低高能级竞争的相位与符号。任何候选 \(u_\lambda\) 都须在极限证明之前由结构确定。

**B-W 仍为 (CP3)。** 定理 1、2、4 只证明 (CP3)、(CP9)、(CP12)、(CP31) 的相互等价。尚未证明它们中的任意一个对真实参数成立；精确非共振也不够。

下面给出 (CP31) 的一个具体但未验证的充分输入，便于避免把“求行列式下界”留成无尺度口号。令 \(\xi_{n,j}\) 为 \(F_{n,+}(r_n)\oplus F_{n,-}(r_n)\) 的本征值，总维数为 \(\mathfrak d_n=2(2m_n+1)=O_\Lambda(d)\)。若能从实际 Gamma–Cauchy 结构构造指标集 \(E_n\subset\{1,\ldots,\mathfrak d_n\}\)，使
\[
|E_n|=o(d),\qquad
\sum_{j\notin E_n}
-\ln\!\left(\min\{1,|\xi_{n,j}|/r_n\}\right)
=o(nd^2),
\tag{CP34}
\]
则 B-W 成立。约定零值的负对数为 \(+\infty\)，所以未删去的精确零值也必须处理。证明直接来自：每个 \(|\xi|\le r_ne^{-\epsilon nd}\) 的未删指标贡献至少 \(\epsilon nd\)，因而归一化个数至多
\[
\frac{|E_n|}{d}+
\frac1{\epsilon nd^2}\sum_{j\notin E_n}
-\ln\min\{1,|\xi_{n,j}|/r_n\}\longrightarrow0.
\]
特别，\(O_\lambda(d^2)\) 的同一截尾对数预算已经足够；\(O_\lambda(nd^2)\) 本身不够。条件 (CP34) 是 **Hyp**，不是本次记录已得下界。允许删除 \(o(d)\) 个方向，是因为 B-W 本身允许这种数量的精确或超近中心值；全行列式非零会是更强、可能不必要的要求。

若以后证明 B-W，T16 (RB25) 与 (CP21)、(CP25) 才给出
\[
U_n(\lambda)=d^{-1}\sum_{\sigma=\pm1}n_+(F_{n,\sigma}(r_n))
-\alpha_\lambda+o(1).
\tag{CP35}
\]
然后仍需独立确定右侧的结构性极限，才能闭合 RA27／B3-O1。这一后果是 **Thm-CON**，其开放输入和另需完成的符号任务均不可省略。没有新增完整内分布、强 H3 例外集空性、B0 或 GAP2 结论。

## 8. 来源、作者检查及范围

固定仓库来源为 `Lorie-nyan/RH` 的 `2fcce783b44d19226e57ab72c2730d4fe5c601f1`；T12—T16 从已交付累计补丁接续，未退回 main 上更早数学状态。直接承重位置为：T1 的 Euler 范数收敛；T7 的真实环带结构；T10 的中心质量接口；T13 (AB11)—(AB24) 的真实 Hankel 与滤波；T15 (RA9)—(RA19)、(RA27)；T16 (RB16)—(RB29)。既有来源哈希保留原有语义，本次记录读取的当前文件另列指纹。

外部原始来源：

1. [NIST DLMF §5.4，式 5.4.3](https://dlmf.nist.gov/5.4.E3)，核对纯虚轴 Gamma 模公式；(CP19) 及本次记录算子结论由正文直接证明。
2. P. Gérard、A. Pushnitski，[Weighted model spaces and Schmidt subspaces of Hankel operators](https://arxiv.org/pdf/1803.04295)，arXiv:1803.04295v2，2019-07-10。实际核对 Lemma 1.3（印刷页 5）、Theorem 1.5（印刷页 7）、Appendix A（印刷页 30）；其 Hardy 空间/BMOA 及奇异值假设只用于 §6.3 的方法边界，不作为已取得的实际谱距输入。没有将圆周 \(L^2\) 上的 \(J_\lambda\) 直接当作该文 Hardy Hankel 对象。

本次记录重点自查了：两个有限秩比较的方向；闭窗端点；先固定 \(q\) 再取极限；中心铅笔导数负号；分布核识别的两个极限；Gamma 零频可去值与因子 \(2\)；Cauchy 矩阵元的共轭方向；尾逆下界；图映射的负号与 \(34\) 常数。真实谱数值实验和参数集有限认证均未运行。T17 是一条综合记录，内部定理与失败机制不拆分计数。
