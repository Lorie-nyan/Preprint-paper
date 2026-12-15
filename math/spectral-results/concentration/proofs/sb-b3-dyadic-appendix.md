<a id="sb-audit_four-quantitative-appendix--ideals-relative-traces-and-cutoff-errors"></a>
# SB-audit_four 定量附录：算子理想、相对迹与截断误差

> **版本说明：** 中文译稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/proofs/sb-b3-dyadic-appendix.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


本附录属于 [T7/T8 主稿](sb-b3-dyadic-fine-law.md)，不另计结果。全部论证针对该稿构造的原算子。状态为作者已自查、`proved_pending_review`，未作独立复核。

<a id="a-elementary-singular-value-facts-and-complete-constants"></a>
## A. 初等奇异值事实与完整常数

紧算子的余维 min–max 原理给出
\[
s_{2j-1}(XY)\le s_j(X)s_j(Y),\qquad
s_{2j-1}(X+Y)\le s_j(X)+s_j(Y). \tag{A1}
\]
对乘积，先限制到 \(Y\) 的范数至多 \(s_j(Y)\) 的子空间，再与 \(Y\) 下某个子空间的逆像相交，使 \(X\) 在后者上的范数至多 \(s_j(X)\)。余维之和至多 \(2j-2\)。对和则取两个适当子空间的交；通常极限论证处理 min–max 下确界。又对 \(X\in\mathcal S_p\)，有 \(s_j(X)\le\|X\|_p j^{-1/p}\)。因此取 \(p=3/2\)、\(q=5/2\)、\(\zeta=1/p+1/q=16/15\)，得
\[
s_j(XY)\le2^\zeta\|X\|_p\|Y\|_q j^{-\zeta}. \tag{A2}
\]
再对两个乘积用 (A1)，得到下文因子 \(4^\zeta\)。可和性即给迹类结论，无须拟 Banach Hölder 定理。

固定 \(\Lambda>0\)，使用主稿中的
\[
\rho=\ln2/\pi,\quad \beta_k=\beta_0+\beta_1 k,\quad
V_k=(\Lambda^2/2)2^k+\rho+2\beta_k,\quad
m_{0,k}=\lceil2\pi e\Lambda^2 2^k\rceil,
\]
及显式正项级数 \(\mathcal U=\mathcal U_\Lambda\)、\(\mathcal V=\mathcal V_\Lambda\)，并记
\[
\Gamma=2\sqrt3\Lambda+
 \frac{4\Lambda}{3}\{\cosh(2\pi\Lambda^2)-1\}
 +\Lambda\cosh(\pi\Lambda^2).
\]
下列级数均为正项收敛级数，可直接作为上界。令
\[
A_q=\sum_{k\ge0}2^{-k/2}
       ((\Lambda^2/2)2^k+\rho)^{1/q},\quad
Z_q=\left(\sum_{k\ge0}V_k2^{-qk/2}\right)^{1/q},\quad q=5/2.
\tag{A3}
\]
第一项按 \(2^{-k/10}\) 衰减，第二项的加项按多项式乘 \(2^{-k/4}\) 衰减。由 \(\|T_k\|\le1\)、\(\|T_k\|_q^q\le\operatorname{Tr}T_k^2\)、重数界及 \(\|W\|,\|\sqrt G\|\le\sqrt2\)，得 \(\|A\|_q\le A_q\)、\(\|Z\|_q\le Z_q\)、\(\|B\|_q,\|H\|_q\le2Z_q\)。

以 \(D_\Lambda\) 表示 audit_two 原弱界常数。由 \(\sum_{j\ge1}j^{-5/4}\le5\)，audit_two 给出
\[
\|C'\|_q\le C_q:=5^{2/5}\sqrt{D_\Lambda},
\]
因此主稿 (23) 各对的差满足
\[
\begin{aligned}
L_0&=4^{16/15}\Gamma(C_q+A_q),\\
L_1&=4^{16/15}\mathcal U(A_q+2Z_q),\\
L_2&=4^{16/15}(1+\sqrt2)\mathcal V(3Z_q),\\
s_j(\mathcal E_i)&\le L_i j^{-16/15},\qquad
\|\mathcal E_i\|_1\le16L_i. \tag{A4}
\end{aligned}
\]
例如 \(C'^2-\widehat A^2=C'(C'-\widehat A)+(C'-\widehat A)\widehat A\) 不要求交换性；其余算子对也使用保持次序的同一恒等式。第一对用 \(\|S_0\|_{3/2}\le\|S_0\|_1\le\Gamma\)，其余用主稿 (18)、(22)。故 (A4) 各项均先定义后应用。

<a id="a1-a-common-weak-bound-for-all-six-positive-operators"></a>
### A.1 六个正算子的共同弱界

令
\[
e_0^*=\rho+2\beta_0,\quad e_1^*=2\beta_1,\quad
R=\Lambda^2+2e_0^*+2e_1^*+2.
\]
由 \(k+1\le2^k\)、\(k(k+1)\le2^{k+1}\)，模型重数给出 \(M_k\le audit_two^k\)，故 \(\mu_j(Z^2)\le R/j\)。有界因子的理想不等式给出 \(\mu_j(B^2),\mu_j(H^2)\le4R/j\)。由于 \(A=B+(A-B)\)，结合 (A1) 与 \(\|A-B\|_{3/2}\le\mathcal U\)，得
\[
s_j(A)\le\sqrt2(2\sqrt R+\mathcal U)j^{-1/2}.
\]
从而
\[
C_*:=\max\{D_\Lambda,\ 2(2\sqrt R+\mathcal U)^2,\ 4R\} \tag{A5}
\]
控制三组比较中的每个正算子的 \(j\mu_j\)，零本征空间不影响此断言。

<a id="b-relative-traces-of-non-trace-class-positive-compact-operators"></a>
## B. 非迹类正紧算子的相对迹

**引理。** 设 \(X,Y\) 为同一 Hilbert 空间上的正紧算子，且 \(E=X-Y\in\mathcal S_1\)，则
\[
S_M(X)-S_M(Y)\longrightarrow\operatorname{Tr}E. \tag{B1}
\]
若两列本征值还满足 \(\mu_j\le C_*/j\)，并有 \(s_j(E)\le Lj^{-16/15}\)，则对每个整数 \(M\ge1\)：
\[
|S_M(X)-S_M(Y)-\operatorname{Tr}E|
 \le (180\,2^{1/15}L+4C_*)M^{-1/16}. \tag{B2}
\]

**有限秩情形。** 若 \(E\) 秩至多 \(r\)，取由 \(Y\) 的前 \(M\) 个本征向量及 \(\operatorname{Ran}E\) 生成的子空间。其维数至多 \(M+r\)，包含 \(E\) 的支撑。由 \(Y\) 正性得 \(S_{M+r}(X)\ge S_M(Y)+\operatorname{Tr}E\)。交换 \(X,Y\) 可得反向移位不等式，故
\[
\operatorname{Tr}E-r\mu_{M+1}(X)
\le S_M(X)-S_M(Y)
\le\operatorname{Tr}E+r\mu_{M+1}(Y). \tag{B3}
\]
此证明允许无穷维核，只用有限维子空间上的有限迹。

**保持正性的迹类逼近。** 令 \(E_f\) 为 \(E\) 的自伴谱截断，秩至多 \(r\)，置 \(t=\|E-E_f\|_1\)。在 \(\ker E_f\) 上作余维论证，紧算子 \(Y+E_f\) 至多有 \(r\) 个负本征值。其负部 \(F=(Y+E_f)_-\) 的迹至多 \(t\)，因为 \(Y+E_f=X-(E-E_f)\)、\(X\ge0\)；也可对负的有限投影迹取上确界得到。置 \(X_0=Y+E_f+F\ge0\)，则
\[
\operatorname{rank}(X_0-Y)\le2r,\quad
\|X-X_0\|_1\le2t,\quad
|\operatorname{Tr}(X_0-Y)-\operatorname{Tr}E|\le2t.
\]
Ky Fan 变分原理给出 \(|S_M(X)-S_M(X_0)|\le2t\)。将 (B3) 用于 \(X_0,Y\)，先令 \(M\to\infty\)，再令 \(r\to\infty\)，证明 (B1)。无需相减无穷普通迹，也未调用未说明的相对 Lidskii 定理。

**速率。** 此处 \(t\le15Lr^{-1/15}\)。由 (A1) 及 \(X-X_0\) 的迹界，得 \(\mu_{M+1}(X_0)\le2(C_*+2t)/(M+1)\)。以上不等式将 (B2) 左边控制为
\[
4t+4C_*r/M+8tr/M.
\]
取 \(r=\max\{1,\lfloor M^{15/16}\rfloor\}\)，则 \(r/M\le M^{-1/16}\)、\(r\ge M^{15/16}/2\)、\(t\le15\,2^{1/15}LM^{-1/16}\)。以 \(12t\) 控制两项含 \(t\) 的量，得到 (B2)，也覆盖 \(M=1\)。\(\square\)

对主比较链使用三次 (B2)，得
\[
|S_M(K)-S_M(Z^2)-\mathcal L_\lambda|
 \le K_*M^{-1/16},\quad
K_*=180\,2^{1/15}(L_0+L_1+L_2)+12C_*. \tag{B4}
\]
常数仅依赖物理截断上限。另有
\[
|b_\lambda|\le16(L_0+L_1+L_2)+2e_0^*+2e_1^*. \tag{B5}
\]

<a id="c-counting-errors-and-their-topology"></a>
## C. 计数误差与收敛拓扑

固定非二进 \(x>0\)，令 \(r_x=\lfloor\log_2(1/x)\rfloor\)。当 \(n+r_x\ge0\) 时，模型计数为 \(M_{n+r_x}\)。定义
\[
Q_k=\Lambda^2/2+e_0^*(k+1)+e_1^*k(k+1)/2,\quad k\ge0.
\]
则精确有
\[
|2^{-n}N_{Z^2}(2^{-n}x)-\alpha2^{r_x+1}|
 \le2^{-n}Q_{n+r_x}. \tag{C1}
\]
对位于 \((0,\infty)\) 紧子集内的 \(x\) 范围，取固定整数 \(R_x\ge|r_x|\)。若该范围周围余量 \(3\sigma\) 不越过二进能级，且 \(x>3\sigma\)，主稿 (26) 给出完整定量式
\[
|2^{-n}N_K(2^{-n}x)-\alpha2^{r_x+1}|
\le 2^{-n}Q_{n+R_x}
 +\sigma^{-15/16}\sum_{i=0}^2L_i^{15/16}\,2^{-n/16}. \tag{C2}
\]
使用 \(n\ge R_x\)。范围若有多个连通分支，分别应用同一分离余量，不跨越任何原子。

对相位 \(t\in[\delta,1-\delta]\)、\(0<\delta<1/2\)，取
\[
g_\delta=\min\{1-2^{-\delta},\ 2^{-(1-\delta)}-1/2\}>0,
\qquad\sigma=g_\delta/4.
\]
则 \(r_x=0\)、\(x=2^{-t}\)，并可用 \(Q_n\) 代替 \(Q_{n+R_x}\)。乘 \(2^{-t}\le1\) 得到主稿 (2) 的显式误差。正参数紧区间上，剖面有下界 \(\lambda_0^2/2\)，故该 \(o(1)\) 既是绝对误差也是相对误差。

**原子处及附近。** 若不控制联合速率，\(g_\delta\to0\) 时 (C2) 并无一致消失误差；主稿 (26) 的双边阈值夹逼仍有效。模糊极限针对 \(C_c((0,\infty))\) 测试，不要求原子处逐点计数收敛。端点包络见主稿 (28)，不能以未证连续性替代。

<a id="d-explicit-finite-part-model-errors"></a>
## D. 有限部分的显式模型误差

模型在第 \(k\) 个非空能级内的部分和满足
\[
\left|S_M(Z^2)-\left[\alpha k+M2^{-k}-\alpha+\sum_le_l2^{-l}\right]\right|
\le2^{-k}P_k, \tag{D1}
\]
可取多项式
\[
P_k=\Lambda^2/2+e_0^*(k+2)+e_1^*\{2(k+1)+k(k-1)/2\}.
\]
因为遗漏级数尾至多 \(2^{1-k}[e_0^*+e_1^*(k+1)]\)，截至 \(k-1\) 的累计重数误差由 \(e_0^*k+e_1^*(k-1)k/2\) 控制；加上 \(\alpha2^{-k}\)，就是精确求和式的各项。

固定 \(\lambda\ge\lambda_0>0\) 及 \(\alpha_0=\lambda_0^2/2\)、\(\alpha_\Lambda=\Lambda^2/2\)。一旦 \(Q_k/(\alpha_02^k)\le1/2\)，能级位置给出 \(z=M/(\alpha2^k)\in[1,2]+[-q_k,q_k]\)、\(q_k=Q_k/(\alpha_02^k)\)。\(z\) 略小于 1 时，\(z-1-\log_2z\) 与周期化 \(2^{\{\log_2z\}}-1-\{\log_2z\}\) 的差恰为 \(1-z\)；\(z\) 略大于 2 时，差为 \((z-2)/2\)。因此周期补偿指标和的完整显式模型误差为
\[
2^{-k}\{P_k+(\alpha_\Lambda/\alpha_0)Q_k\}. \tag{D2}
\]
结合 (B4) 得到主稿 (32)。由所列不等式可求 \(k\) 的有限阈值；此后 \(M\) 与 \(2^k\) 在物理紧区间上一致可比。因此得到所述 \(O((1+\ln M)^2/M)\)，没有隐藏依赖指标的常数。

对 \(\varepsilon=2^{-n-t}\)、\(0\le t<1\)，主稿 (33) 的截顶模型误差至多为
\[
2^{-n}W_n,\quad
W_n=\alpha_\Lambda+e_0^*(n+2)
      +e_1^*\{n+2+n(n+1)/2\}. \tag{D3}
\]
该估计一致穿过跳点相位：计入恰在阈值处的本征值，截断能量增加零。

<a id="d1-passing-clipped-energies-to-the-actual-operator"></a>
### D.1 将截断能量传到真实算子

令 \(d_{03}>0\) 为 audit_three 在 \([\lambda_0,\Lambda]\) 上的显式下计数常数。选整数 \(n_0\ge4\) 使
\[
\alpha_\Lambda+(e_0^*+e_1^*)(n_0+1)^2
       \le\alpha_0 2^{n_0-1}.
\]
该整数存在，且更大整数仍成立，因为指数加倍而多项式相邻比小于 2。当 \(\varepsilon\le2^{-n_0}\) 时模型严格计数至少为 \(\alpha_0/(4\varepsilon)\)；当 \(\varepsilon\le d_{03}/2\) 时 audit_three 给真实下界 \(d_{03}/(2\varepsilon)\)。置
\[
a_*:=\min\{\alpha_0/4,d_{03}/2\},
\]
则对充分小阈值，截顶变分公式的两个最大化指标均至少为 \(a_*/\varepsilon\)。在这些指标处用 (B4)，得
\[
|J_K(\varepsilon)-J_{Z^2}(\varepsilon)-\mathcal L_\lambda|
 \le K_*(\varepsilon/a_*)^{1/16}. \tag{D4}
\]
(D3)–(D4) 给出全局截顶补偿的完整误差预算。连续相位处，通过主稿 (34) 加入 (C2) 的真实计数误差，得到严格阈值补偿；跳点处保留精确计数项，不为它任选一个值。

<a id="e-scope-of-the-quantitative-conclusions"></a>
## E. 定量结论的范围

保守指数 1/16 来自 \(3/2\)、\(5/2\)，不代表最优边界分析。常数不依赖谱拟合、未证 prolate 过渡律或数值条件数；几何因子、有限秩、非对角 Gram 列、Fourier 算子双符号分支及迹尾项均已计入。

幂次界与模糊原子律都不确定精确二进重数，任意薄的谱簇分裂仍可能超出这些预算的分辨尺度。主稿 (37) 是无约束 H3 的必要条件，不是已证真实谱性质。后续任务须处理实际分裂／重合机制，无须重复这些已完成的比较。
