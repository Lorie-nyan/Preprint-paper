# Prolate 全阶数、相位与双矩秩

2026-10-25 整理。完整保留原 §§1–8 的命题和证明。PL 的 P1–P3 引经典文献，此补充保存原稿自身的自然实现、Legendre 锚点、单端频带移动证明和精确端点积分比率。实际相对差和单位方向的后续结论见 PL；原文中“尚未”的说法仅是原研究时点。

来源：[`route-c/proofs/route-c-t2-prolate-phase-rank.md`](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/route-c/proofs/route-c-t2-prolate-phase-rank.md#L9)，固定提交 `a7396fd6e5de7fe451e34c4b843916a690f7f3cd`，原行 9–349。原数学自带的独立复核与版本范围见 [来源记录](../reviews/source-review-provenance.json)；本次提取不构成新的数学复核。旧 T 编号只标识来源，不恢复研究记录或推进任务。

## 1. 命题、量词和承重输入

采用 04-ROUTE-C.md 的 Fourier 规范
\(\widehat f(\xi)=\int_{\mathbb R}e^{-2\pi i x\xi}f(x)\,dx\)。
对每个实数 \(\lambda>1\)，在 \(L^2(-\lambda,\lambda)\) 上令 \(T_\lambda\) 为有限 Fourier 算子，\(K_\lambda=T_\lambda^*T_\lambda\) 为原集中算子。原“全阶数”指整个空间上按集中本征值递减的编号，从 0 开始，不是偶块内部编号。

**命题。** 原集中谱全部简单，存在实值、归一化共同本征函数 \(\psi_{n,\lambda}\)，满足
\[
1>\chi_0(\lambda)>\chi_1(\lambda)>\cdots>0,\qquad
T_\lambda\psi_{n,\lambda}=\kappa_n(\lambda)\psi_{n,\lambda},
\qquad \kappa_n=(-i)^n\sqrt{\chi_n}.
\tag{1}
\]
\(\psi_{n,\lambda}\) 的奇偶性为 \((-1)^n\)，每个偶模式的原点值非零。因此，对原全阶数 \(j=0,4,8\)，
\[
1>\kappa_0>\kappa_4>\kappa_8>0,\qquad
b_j:=\psi_{j,\lambda}(0)\ne0.
\tag{2}
\]
原双矩矩阵
\[
M_\lambda=
\begin{pmatrix}
b_0&b_4&b_8\\
\kappa_0b_0&\kappa_4b_4&\kappa_8b_8
\end{pmatrix}
\tag{3}
\]
对每个 \(\lambda>1\) 恰为秩二，故原精确双矩空间 \(F_{\lambda,1}\) 恰为一维；上轮 T2 的 \(\beta_\lambda>0,s_\lambda>0\) 分层确实适用于这个实际族。这里没有断言 \(\beta_\lambda,s_\lambda\) 的统一下界。

此外，设 \(c=2\pi\lambda^2\)，\(\phi_j(\cdot;c)\) 为下文在 \((-1,1)\) 上规范化的实际模式。对 \(j=0,4,8\)，定义
\[
A_j(c)=\int_c^\infty|\phi_j(1;t)|^2\,\frac{dt}{t}.
\tag{4}
\]
这些积分有限，并且
\[
\kappa_j(\lambda)=e^{-A_j(c)},\qquad
0<A_0(c)<A_4(c)<A_8(c),\qquad A_j(c)\longrightarrow0.
\tag{5}
\]
写 \(G_{04}=A_4-A_0>0,\ G_{48}=A_8-A_4>0\)，实际差值比率满足精确式及乘性比较
\[
R_\lambda:=\frac{\kappa_0-\kappa_4}{\kappa_4-\kappa_8}
=\frac{e^{G_{04}}-1}{1-e^{-G_{48}}},
\qquad
1\le
\frac{R_\lambda}{G_{04}/G_{48}}
\le e^{G_{04}+G_{48}}\longrightarrow1.
\tag{6}
\]
(6) 是真实相对谱差的入口，尚不是 \(G_{04}/G_{48}\) 的渐近估计或界。

承重输入及边界：

- audit_twenty_five 的 CCM25-SIGN1，状态 THM：只用其 note 中已补证的 PW 最大加权闭型、自然边界实现、紧预解；不用其基态结论外推全部谱简单。该 note 的证明与文献原文的概述须区分。
- C-MOMENT-CORRECTION，状态 THM：只用原双矩对象、原 \(b_j,\kappa_j\) 的定义。
- 已复核 T1 §5：有限 Fourier 的解析代表与单射机制；下文对辅助参数重写所需的短论证。
- 已复核 T4：只在 §8、已完成全阶数识别后，使用原三模式 \(\chi_j(\lambda)\to1\)，作为无穷端积分的归一化。排序、相位、点值、秩二均不依赖 T4。
- 上轮已复核 T2：只在 §7 代入已证的秩分层与方差记号，不再证明通用矩阵引理。
- 背景：闭自伴紧谱理论、min–max、有界乘法扰动、正则 ODE 初值唯一性与参数连续性、多项式稠密性、Fourier 的 Plancherel 与整函数唯一性。Legendre 所需事实在 §4 直接验证。

04-ROUTE-C.md 的经典概述明确不为 THM 承重。本文没有直接引用其中的简单性、相位或原点非零作为前提；也没有使用未核验的 Fuchs/WKB 大参数公式。

## 2. 缩放与统一的自然实现

在 \(H=L^2(-1,1)\) 上使用内积 \(\langle f,g\rangle=\int\overline f g\)，令 \(p(x)=1-x^2\)，
\[
L_c=-\partial_x(p\partial_x)+c^2x^2,\qquad
F_cf(x)=\int_{-1}^1e^{-icxy}f(y)\,dy,\qquad c\ge0.
\tag{7}
\]
另令 \(Q_c\) 为核
\[
Q_c(x,y)=\frac{\sin(c(x-y))}{\pi(x-y)}
=\frac1{2\pi}\int_{-c}^c e^{it(x-y)}\,dt,\qquad
Q_c=\frac{c}{2\pi}F_c^*F_c
\tag{8}
\]
的紧正算子，连续对角值为 \(c/\pi\)。最后一式由一次积分直接得到。

取 \(U_\lambda f(t)=\sqrt\lambda f(\lambda t)\)，这是酉映射。代入物理空间的
\(PW_\lambda=-\partial_x((\lambda^2-x^2)\partial_x)+(2\pi\lambda x)^2\)，得
\[
U_\lambda PW_\lambda U_\lambda^{-1}=L_c,\qquad
U_\lambda T_\lambda U_\lambda^{-1}=\lambda F_c,\qquad
U_\lambda K_\lambda U_\lambda^{-1}=Q_c,\qquad c=2\pi\lambda^2.
\tag{9}
\]
特别是最后一式的系数使用 \(\lambda^2=c/(2\pi)\)，不能漏掉它。

为避免给 CCM25-SIGN1 增加未声明的小参数适用范围，先在原 \(\lambda=2\)、\(c_*=8\pi\) 使用该 THM 的实现，再减去或加上有界势 \((c^2-c_*^2)x^2\)。由有界自伴扰动，各 \(c\ge0\) 的算子域相同：
\[
\mathcal D=
\{f\in L^2(-1,1):f,pf'\in AC_{\rm loc},\ (pf')'\in L^2,\ 
\lim_{x\to\pm1}p(x)f'(x)=0\}.
\tag{10}
\]
它们对应同一最大加权型域上的 \(\int p|f'|^2+c^2x^2|f|^2\)；型范数等价，所以紧嵌入与紧预解保持。特别地 \(C^\infty[-1,1]\subset\mathcal D\)。本节没有用集中谱的次序。

## 3. 全部 ODE 模式：端点正则、端点非零、简单性

设非零 \(f\in\mathcal D\) 满足 \(L_cf=\theta f\)。在开区间它由方程逐步变为光滑。自然边界给出
\[
p(x)f'(x)=\int_x^1(\theta-c^2t^2)f(t)\,dt.
\tag{11}
\]
置 \(C=|\theta|+c^2\)，对 \(0<x<1\)，Cauchy–Schwarz 给
\[
|f'(x)|\le \frac{C\|f\|_2}{(1+x)\sqrt{1-x}}.
\tag{12}
\]
因此 \(f\) 在 1 有有限极限并连续延拓。再把 (11) 换元为
\[
f'(x)=\frac1{1+x}\int_0^1
[\theta-c^2(x+s(1-x))^2]f(x+s(1-x))\,ds.
\tag{13}
\]
右边连续到 1，故 \(f\in C^1\)；反复微分 (13)，由紧区间上的有界性归纳得到每阶导数连续。左端同理，因而 \(f\in C^\infty[-1,1]\)。

若 \(f(1)=0\)，令 \(M_r=\sup_{[r,1]}|f|\)，\(0<r<1\)。(11) 给 \(|f'|\le CM_r/(1+r)\)，于是
\[
M_r\le \frac{C(1-r)}{1+r}M_r.
\tag{14}
\]
取 \(r\) 足够近于 1（\(C=0\) 时不需此限制），便得 \(M_r=0\)；由内点 ODE 唯一性 \(f=0\)，矛盾。故 \(f(1)\ne0\)，同理 \(f(-1)\ne0\)。

若 \(f,g\) 有同一 \(\theta\)，则 \(p(fg'-f'g)\) 在开区间是常数。函数端点有界、自然通量为零，故常数为零。取某个 \(f(x_0)\ne0\) 的内点，零 Wronskian 与 ODE 初值唯一性给 \(g\) 是 \(f\) 的常数倍。复本征空间也至多一维。实算子允许选择实归一化本征函数。

紧预解及以上简单性给出完整正交基 \(\phi_n(\cdot;c)\)，按 ODE 本征值排列：
\[
\theta_0(c)<\theta_1(c)<\cdots,\qquad n=0,1,\ldots.
\tag{15}
\]
此处尚未识别它与集中谱次序的关系。

## 4. Legendre 锚点、连续分支及奇偶性

在 \(c=0\) 取
\[
P_n(x)=\frac1{2^n n!}\frac{d^n}{dx^n}(x^2-1)^n,\qquad
\ell_n=P_n/\|P_n\|_2,\qquad a_n=[x^n]\ell_n>0.
\tag{16}
\]
对次数小于 \(n\) 的多项式分部积分 \(n\) 次，所有边界项消失，故 \(P_n\) 与它正交；多项式稠密性给 \((\ell_n)\) 完整。把
\((x^2-1)((x^2-1)^n)'=2nx(x^2-1)^n\)
求 \(n+1\) 阶导数，直接得到 Legendre 方程
\((1-x^2)P_n''-2xP_n'+n(n+1)P_n=0\)。
这些多项式属于 \(\mathcal D\)，故
\[
\theta_n(0)=n(n+1),\qquad \phi_n(\cdot;0)=\ell_n,\qquad
\ell_n(-x)=(-1)^n\ell_n(x).
\tag{17}
\]

由 min–max 及 \(\|x^2\|_\infty=1\)，
\[
|\theta_n(c)-\theta_n(d)|\le |c^2-d^2|.
\tag{18}
\]
对固定 \(c_0,n\)，令 \(\gamma>0\) 为 \(\theta_n(c_0)\) 到其它 ODE 谱的距离，\(P_0\) 为其一维正交投影。对任一实归一化 \(\phi_n(c)\)，
\(\|(L_{c_0}-\theta_n(c_0))\phi_n(c)\|\le2|c^2-c_0^2|\)，
故谱展开给
\(\|(1-P_0)\phi_n(c)\|\le2|c^2-c_0^2|/\gamma\)。
在邻域内选择与 \(\phi_n(c_0)\) 内积为正的符号，便有 \(L^2\) 连续分支。各邻域可衔接；涉及平方或本征值的结论均与这个符号选择无关。

反射与 \(L_c\) 对易，一维本征空间的反射标量只能为 \(+1\) 或 \(-1\)。它随局部连续分支连续，因而在连通的 \([0,\infty)\) 上固定，(17) 给出
\[
\phi_n(-x;c)=(-1)^n\phi_n(x;c).
\tag{19}
\]

还需确证小参数下高阶原点导数的收敛。固定 \(r<1\)，在 \([-r,r]\) 上取方程 \(L_cu=\theta_n(c)u\) 的两个初值分别为 \((1,0),(0,1)\) 的基解 \(u_c,v_c\)。系数无奇点，参数连续，ODE 积分方程及其逐阶微分给这两个解在每个有限 \(C^k[-r,r]\) 范数中连续。写
\(\phi_n(c)=\alpha_cu_c+\beta_cv_c\)。系数由 \(u_c,v_c\) 在该区间的正定 \(L^2\) Gram 矩阵及与 \(\phi_n(c)\) 的两个内积唯一给出，因而由已证 \(L^2\) 连续性可知 \(\alpha_c,\beta_c\) 连续。这证明
\[
\phi_n(\cdot;c)\longrightarrow\ell_n
\quad\hbox{于每个 } C^k[-r,r]\quad(c\downarrow0).
\tag{20}
\]
此处的 \(\beta_c\) 只是局部 ODE 展开系数，与上轮 T2 的 \(\beta_\lambda\) 无关。

## 5. 对易与有限 Fourier 标量

设 \(E_c(x,y)=e^{-icxy}\)。直接求导：
\[
L_c^xE_c=L_c^yE_c
=[c^2(x^2+y^2-x^2y^2)-2icxy]E_c.
\tag{21}
\]
对任一 \(f\in C^\infty[-1,1]\)，两次分部积分的边界项
\(p(E_cf'-\partial_yE_c\,f)\) 为零；因此 \(L_cF_cf=F_cL_cf\)。
对本征函数可用 §3 的端点正则，\(F_c\phi_n\) 又是闭区间光滑函数，属于 \(\mathcal D\)。由简单性
\[
F_c\phi_n=\nu_n(c)\phi_n.
\tag{22}
\]
对 \(c>0\)，\(F_c\) 单射：若它在 \((-1,1)\) 为零，则整函数
\(z\mapsto\int_{-1}^1e^{-izy}f(y)\,dy\)
在实区间 \((-c,c)\) 为零，继而恒零，Fourier 单射给 \(f=0\)。所以 \(\nu_n(c)\ne0\)。

取实 \(\phi_n\)，共轭 (22) 给 \(F_c^*\phi_n=\overline{\nu_n}\phi_n\)，于是
\[
Q_c\phi_n=\rho_n(c)\phi_n,\qquad
\rho_n(c)=\frac{c}{2\pi}|\nu_n(c)|^2>0.
\tag{23}
\]
这一完整本征基包含 \(Q_c\) 的所有非零本征值，但目前 \(\rho_n\) 仍是 ODE 编号，不能预先叫原降序 \(\chi_n\)。

由 (8) 的频率截断表示，\(0\le Q_c\le I\)。若非零向量的 Rayleigh 商等于 1，它在 \((-1,1)\) 外零延拓后的 Fourier 变换须支撑于有限频带；该 Fourier 变换又是整函数，在频带外为零，只能恒零。故每个 \(\rho_n<1\)。

核的连续性给 \(F_c\) 的算子范数连续，局部连续的 \(\phi_n\) 给 \(\nu_n=\langle\phi_n,F_c\phi_n\rangle\) 连续。由奇偶性，偶 \(n\) 时 \(\nu_n\) 为实数，奇 \(n\) 时为纯虚数；尚待锚定其符号。

## 6. 单端频带移动排除全空间集中谱重根

固定 \(c>0\)，只改变上频带端点 \(b\)，在 \(b=c\) 附近定义
\[
Q^{(b)}(x,y)=\frac1{2\pi}\int_{-c}^{b}e^{it(x-y)}\,dt.
\]
令 \(a=(b-c)/2,\ d=(b+c)/2>0,\ V_af=e^{iax}f\)。直接换元：
\[
Q^{(b)}=V_aQ_dV_a^*,\qquad L^{(b)}=V_aL_dV_a^*.
\tag{24}
\]
由 §5 同时对 \(F_d,F_d^*\) 的对易，\(Q_d\) 与 \(L_d\) 在 \(C^\infty[-1,1]\) 上对易。调制保持此空间，所以 \(Q^{(b)}\) 与 \(L^{(b)}\) 在其中对易。

这里不需要声称整个无界算子族在共同算子域上可微。固定 \(C^\infty[-1,1]\) 向量即可：所有核及导数都送入这个空间；显式表达式
\[
L^{(b)}=-\partial_xp\partial_x+
ia(p'+2p\partial_x)+a^2p+d^2x^2
\]
允许逐项在 \(L^2\) 中求导。在 \(b=c\) 时，
\[
\dot L=i(p\partial_x-x)+cx^2,\qquad
\dot Q=\frac1{2\pi}|e^{icx}\rangle\langle e^{icx}|.
\tag{25}
\]
核的各阶导数在紧区间一致连续，因此 \(L^{(b)}Q^{(b)}f\) 的乘法求导也合法；无需对未定义的无界乘积形式求导。

将微分后的对易式
\([\dot L,Q_c]+[L_c,\dot Q]=0\)
作用于固定的 \(\phi_m\)，与 \(\phi_n\) 配对，所有出现函数都在允许域中，得
\[
(\rho_m-\rho_n)\langle\phi_n,\dot L\phi_m\rangle+
(\theta_n-\theta_m)\langle\phi_n,\dot Q\phi_m\rangle=0.
\tag{26}
\]
由 (22) 在 \(x=1\) 的点值（等式两边光滑，所以允许取端点），
\[
\langle\phi_n,\dot Q\phi_m\rangle
=\frac{\overline{\nu_n}\nu_m}{2\pi}
  \phi_n(1;c)\phi_m(1;c)\ne0.
\tag{27}
\]
其中每个因子由 §3、§5 非零。若 \(n\ne m\) 而 \(\rho_n=\rho_m\)，(26) 与 \(\theta_n\ne\theta_m\) 矛盾。因此所有 \(\rho_n(c)\) 两两不同，适用于不同奇偶性的模式。

只用对称带宽导数会出现两个端点的秩二和，不同奇偶模式的交叉元抵消；那条简化尝试不能排除全空间重根。单端移动正是本步骤所需的改进。

## 7. 小参数锚定相位与全阶数，再代入原双矩核

对 (22) 在 \(x=0\) 取 \(n\) 阶导数：
\[
\nu_n(c)\,\phi_n^{(n)}(0;c)
=(-ic)^n\int_{-1}^1y^n\phi_n(y;c)\,dy.
\tag{28}
\]
因 \(\ell_n\) 的最高项系数为 \(a_n>0\)，正交性给
\(\int y^n\ell_n(y)\,dy=1/a_n\)，而
\(\ell_n^{(n)}(0)=n!a_n\)。
由 §4 的 \(L^2\) 与 \(C^n\) 局部收敛，(28) 的分母在足够小的正 \(c\) 非零，故
\[
\nu_n(c)=(-i)^n\frac{c^n}{n!a_n^2}(1+o(1)),\qquad
\rho_n(c)=\frac{c^{2n+1}}{2\pi(n!a_n^2)^2}(1+o(1)).
\tag{29}
\]
这里 \(n\) 固定、\(c\downarrow0\)。没有断言 \(\phi_n^{(n)}(0;c)\) 在所有 \(c\) 非零，也没有把 (29) 当作大参数有效估计。

\(\nu_n/(-i)^n\) 在 \(c>0\) 连续、为实数且不为零；(29) 给小 \(c\) 时为正，所以处处为正。对任意固定 \(n<m\)，(29) 给小 \(c\) 时 \(\rho_n>\rho_m\)；§6 排除两者在任意正 \(c\) 相等，连续性给
\[
1>\rho_0(c)>\rho_1(c)>\cdots>0\qquad(c>0).
\tag{30}
\]
这只需对每一固定指标对使用小参数锚点，不需要对无穷多个 \(n\) 同时选择一个小阈值。由完整本征基，(30) 就是全空间集中谱的降序排列。于是原 \(\chi_n(\lambda)=\rho_n(2\pi\lambda^2)\)，
\(\kappa_n=\lambda\nu_n=(-i)^n\sqrt{\chi_n}\)，证明 (1)。

偶 \(n\) 的 \(\phi_n'(0;c)=0\)。若同时 \(\phi_n(0;c)=0\)，内点 ODE 唯一性推出它恒零，矛盾。因此每个偶模式原点非零；由
\(\psi_{n,\lambda}(x)=\lambda^{-1/2}\phi_n(x/\lambda;c)\)
得原 \(b_{2j}\ne0\)。特别地 (2) 成立，并且 (3) 的 0、4 两列子式
\(b_0b_4(\kappa_4-\kappa_0)\ne0\)。
原三维跨度的双矩核恰为一维。

最后只调用上轮 T2 已证的记号和恒等式：
\(\beta_\lambda^2=\sum_j|b_j|^2>0\)，
\(w_j=|b_j|^2/\beta_\lambda^2>0\)，
\(s_\lambda^2=\sum_{i<j}w_iw_j|\kappa_i-\kappa_j|^2>0\)。
由实际非零点值和严格谱差，每个固定 \(\lambda\) 都属于上轮的秩二层；本文没有重复其归一化、奇异值或扰动引理。

## 8. 实际相对谱差的端点积分表示及局限

对称频带核的算子范数导数是
\[
Q_c'(x,y)=\frac{e^{ic(x-y)}+e^{-ic(x-y)}}{2\pi}.
\]
不必预设本征函数可微。对局部连续规范 \(\phi_n(c)\)，自伴性给出精确差分恒等式
\[
(\rho_n(c+h)-\rho_n(c))\langle\phi_n(c),\phi_n(c+h)\rangle
=\langle\phi_n(c),(Q_{c+h}-Q_c)\phi_n(c+h)\rangle.
\]
内积趋于 1，核在算子范数中可微，故 \(\rho_n\) 可微，导数为上述二次型。代入端点 Fourier 值、奇偶性，得到
\[
\rho_n'(c)=\frac{|\nu_n(c)|^2|\phi_n(1;c)|^2}{\pi},
\qquad
\frac{d}{dc}\log\rho_n(c)=\frac{2|\phi_n(1;c)|^2}{c}>0.
\tag{31}
\]
端点值关于 \(c>0\) 连续：在局部规范下
\(\phi_n=F_c\phi_n/\nu_n\)，\(F_c:L^2\to C^k[-1,1]\) 连续而 \(\nu_n\ne0\)，即得此结论。因此 (31) 可按通常微积分积分。

此时才使用 T4 已审结论：对原 \(j=0,4,8\)，\(\chi_j(\lambda)\to1\)。
§7 已独立证明它等于 \(\rho_j(c)\)，所以 \(\rho_j(c)\to1\) 当 \(c\to\infty\)。对 (31) 从 \(c\) 积分到有限 \(C\)，再令 \(C\to\infty\)，非负积分单调收敛，得到
\[
A_j(c)=-\frac12\log\rho_j(c),\qquad j=0,4,8.
\tag{32}
\]
由 (30) 和正相位可得 (5)。而且
\[
\begin{split}
G_{04}(c)&=\int_c^\infty
\bigl(|\phi_4(1;t)|^2-|\phi_0(1;t)|^2\bigr)\,\frac{dt}{t},\\
G_{48}(c)&=\int_c^\infty
\bigl(|\phi_8(1;t)|^2-|\phi_4(1;t)|^2\bigr)\,\frac{dt}{t}.
\end{split}
\tag{33}
\]
各差的积分绝对收敛，因为绝对值不超过两个可积非负项之和。**本文没有证明被积差逐点为正**；\(G\) 的正性来自已证集中谱严格排序。

由 \(\kappa_j=e^{-A_j}\) 直接消去公共因子 \(e^{-A_4}\)，得到 (6) 的等式。对任意 \(x,y>0\)，
\(x\le e^x-1\le xe^x\)，\(ye^{-y}\le1-e^{-y}\le y\)；
代入 \(x=G_{04},y=G_{48}\) 得 (6) 的双边乘性界。又 \(G_{04}+G_{48}=A_8-A_0\to0\)，乘性因子趋于 1。

这是一个不损失相对精度的精确化简，**不决定 \(G_{04}/G_{48}\) 的数量级或极限**。T4 只供积分在无穷端的归一化；从各 \(\chi_j\to1\) 或 \(A_j\to0\) 本身不能推出该差值比率，也不能推出实际 \(s_\lambda\) 的有效下界。
