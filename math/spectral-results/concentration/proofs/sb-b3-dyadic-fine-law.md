<a id="sb-b3--dyadic-spectral-clusters-and-oscillating-finite-parts"></a>
# SB-B3：二进谱簇与振荡有限部分

> **版本说明：** 中文译稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/proofs/sb-b3-dyadic-fine-law.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


**编号：** SB-audit_four，2026-10-15（America/Los_Angeles）。  
**固定 main：** `2e6908c433bd8be9438fc332ddd519b25496f39b`。  
**父研究提交：** `8d1bc0c8d236eef54d0ef05997e029dddc2011ed`，`codex/sb-plan`。  
**新记录：** T7（环带规范形）、T8（精细谱律与有限部分）。  
**等级：** `proved_pending_review`；经过作者自查，未作独立复核。  
**本次记录 B3 状态：** `partially_proved`；二进跳点／边界层上的无约束 H3 尚未判定。

<a id="0-results-qualifications-and-provenance"></a>
## 0. 结果、限定与来源

本文对真实算子给出新论证，与 audit_three 的对角逻辑检验例无关。Euler 表示、紧性、符号、弱理想界及 H2 复用 audit_one–audit_three，保持待审等级；不重证 H2，本研究记录不修改原计划。

置
\[
\alpha=\lambda^2/2,\qquad c=\alpha/\ln2.
\]
对每个固定实参数 \(\lambda>0\)，有以下结论。

1. 重标本征值测度在 \((0,\infty)\) 上具有真实的模糊极限：
   \[
   2^{-n}\sum_j\delta_{2^n\mu_j(\lambda)}
   \ \longrightarrow\ \alpha\sum_{k\in\mathbb Z}2^k\delta_{2^{-k}}. \tag{1}
   \]
   特别地，对每个 \(0<t<1\)，在此相位区间的闭子区间上一致有
   \[
   2^{-n-t}N_\lambda(2^{-n-t})
      =\lambda^2 2^{-t}+o(1). \tag{2}
   \]
   下文给出定量误差。连续相位剖面在 \(\log_2(1/\varepsilon)\) 中的最小周期为 1，不能据此抹平跳点。
2. 规范化计数没有常数极限，精确地，
   \[
   \liminf_{\varepsilon\downarrow0}\varepsilon N_\lambda(\varepsilon)=\alpha,
   \qquad
   \limsup_{\varepsilon\downarrow0}\varepsilon N_\lambda(\varepsilon)=2\alpha. \tag{3}
   \]
3. 存在有限实常数 \(b_\lambda\)，由 (30) 中收敛的算子迹与标量级数定义。令
   \(u_M=\{\log_2(M/\alpha)\}\)，则
   \[
   S_M-c\ln M
    =b_\lambda-c\ln\alpha
        +\alpha(2^{u_M}-1-u_M)+o(1). \tag{4}
   \]
   该结论沿全部整数 \(M\to\infty\) 成立，包括谱簇边界。周期修正的端点连续。因此通常谱指标有限部分不存在，而所列周期补偿后的极限存在。
4. 定义截断能量 \(J_\lambda(\varepsilon)=\operatorname{Tr}(K_\lambda-\varepsilon)_+\) 和 \(t_\varepsilon=\{\log_2(1/\varepsilon)\}\)。沿全部 \(\varepsilon\downarrow0\)，
   \[
   J_\lambda(\varepsilon)-c\ln(1/\varepsilon)
     =b_\lambda+\alpha(1-t_\varepsilon-2^{1-t_\varepsilon})+o(1). \tag{5}
   \]
   修正也可连续周期延拓。对严格阈值能量
   \(T_\lambda(\varepsilon)=\sum_{\mu_j>\varepsilon}\mu_j\)，有
   \[
   T_\lambda(2^{-n-t})-c(n+t)\ln2
     =b_\lambda+\alpha(1-t)+o(1),\quad0<t<1, \tag{6}
   \]
   且关于相位局部一致。其通常有限部分不存在；全局下、上极限分别为 \(b_\lambda\)、\(b_\lambda+\alpha\)。

(1)–(2) 的绝对计数误差对 \(0<\lambda\le\Lambda\) 一致；相对误差及有限部分渐近在指定紧区间 \(0<\lambda_0\le\lambda\le\Lambda\) 上一致。常数及迹类比较的保守幂次误差见[定量附录](sb-b3-dyadic-appendix.md)。不主张最优速率或稳定数值实现。

**尚未解决的限定。** (2) 未赋予整数相位处的值，也不处理相位距离任意快速趋零的情形。若将原 H3 理解为对所有足够小阈值成立的单一逐点 \(o(1)\)，其要求更强。§10 给出精确必要重数条件，本次记录既未假设也未证明该条件。B3 的剩余部分在此，H2 与有限部分问题已按上述范围解决。

<a id="1-objects-and-input-boundaries"></a>
## 1. 对象与输入边界

在 \(\mathcal H=L^2((0,\infty),du)\) 上保留
\[
F_0f(u)=2\int_0^\infty\cos(2\pi uv)f(v)\,dv,
\quad Df(u)=f(2u),\quad E=(I-D)^{-1},\quad F_2=EF_0E^{-1}.
\]
在 \(L^2(0,\lambda)\) 上取 \(C=C_\lambda=P_\lambda F_2P_\lambda\)、\(K=C^*C=C^2\)。内积对第一变量共轭线性。audit_one T1 将范数极限算子识别为内部的分布核
\[
\mathscr S(uv)-\cos(\pi uv),\qquad
\mathscr S(w)=\sum_{k\ge0}\cos(2\pi2^kw). \tag{7}
\]
该级数不作为逐点函数处理。其合法分布解释来自 audit_one，audit_two 给出 \(s_j(C)\le\sqrt{D_\Lambda/j}\)，对 \(0<\lambda\le\Lambda\) 一致。下文明确需要时调用 audit_three T5/T6 的 H2 与正计数下界。不使用 NX、O2 或无界 Jacobi 定理。

记 \(a=\lambda/2\)、\(I=(a,2a)\)、\(H_I=L^2(I,du)\)。物理环带不同于有限对数 Weil 区间；以下 Fourier 对合符号不同于反演宇称。

<a id="2-exact-annular-reduction-modulo-a-trace-class-operator"></a>
## 2. 模去迹类算子的精确环带归约

将 \((0,\lambda)\) 分解为 \(2^{-j}I\)、\(j\ge0\)。酉映射
\[
(\mathcal Uf)_j(x)=2^{-j/2}f(2^{-j}x),\quad x\in I,
\]
将 \(L^2(0,\lambda)\) 识别为 \(\ell^2(\mathbb N_0)\otimes H_I\)。置 \(v_j=2^{-j/2}\)、\(e=v/\sqrt2\)，于是 \(\|e\|=1\)。令 \(C_I\) 为 (7) 在 \(I\) 上的压缩。

对整数 \(m\ge0\)，分布平移恒等式为
\[
\mathscr S(2^{-m}w)=\mathscr S(w)+\sum_{r=1}^m\cos(2\pi2^{-r}w).
\]
先在有限个环带块的乘积测试函数上应用它，得到
\[
\mathcal UC\mathcal U^*=vv^*\otimes C_I+S. \tag{8}
\]
\(S\) 的 \((j,l)\) 块具有核 \(v_jv_l h_{j+l}(xy)\)，其中
\[
h_m(w)=\sum_{r=1}^m\cos(2\pi2^{-r}w)
          +\cos(\pi w)-\cos(2\pi2^{-(m+1)}w).
\]
特别地，\(h_0=0\)。每个块的修正已是通常整函数，不含无穷高频核。

为证全局迹类性，只展开此修正。对整数 \(r\ge1\) 令 \(q_r=2^{-2r}\)；\(h_m\) 中 \((-1)^r(2\pi w)^{2r}/(2r)!\) 的系数为
\[
\frac{q_r(2-q_r)}{1-q_r}(1-q_r^m). \tag{9}
\]
常数系数为 \(m\)，故 (8) 的常数项是由向量 \(v_j1_I(x)\)、\(jv_j1_I(x)\) 生成的两个秩一算子之和。\(r\ge1\) 对应项是由
\[
v_jx^{2r},\qquad v_jq_r^j x^{2r}.
\]
生成的秩一算子之差的标量倍。核范数和至多为 \(4\int_Ix^{4r}dx\)。由 \(q_r(2-q_r)/(1-q_r)\le2/3\)，阶乘级数按迹范数收敛，可用界为
\[
\|S\|_1\le2\sqrt3\lambda+
            \frac{4\lambda}{3}\{\cosh(2\pi\lambda^2)-1\}. \tag{10}
\]
其中 \(\sum j^22^{-j}=6\)、\(\sum2^{-j}=2\) 给出第一项。稠密性同时将 (8) 确认为有界算子恒等式，没有交换发散核积分。

令 \(H_{-1}\) 为 \(H_I\) 上核为 \(\cos(\pi xy)\) 的算子，置
\[
A=2C_I+2H_{-1},\qquad \widehat A=ee^*\otimes A,
\qquad C'=\mathcal UC\mathcal U^*.
\]
则
\[
C'=\widehat A+S_0,\quad
S_0=S-2ee^*\otimes H_{-1}\in\mathcal S_1. \tag{11}
\]
通常余弦级数给出 \(\|2H_{-1}\|_1\le\lambda\cosh(\pi\lambda^2)\) 的界。将其与 (10) 相加，并将 \(\lambda\) 替为 \(\Lambda\)，所得常数记为 \(\Gamma_\Lambda\)，一致控制 \(\|S_0\|_1\)。\(\widehat A\) 的非零部分是 \(A\) 的一个副本，不是两个独立副本。

<a id="3-disjoint-fourier-bands-on-the-annulus"></a>
## 3. 环带上的互不相交 Fourier 频带

在半轴上令 \(L_bf(u)=\sqrt b f(bu)\)。对 \(b=2^k\)，定义
\[
U_k=L_{2^k}F_0,\quad P=1_I,\quad T_k=PU_kP\big|_{H_I}.
\]
Fourier／伸缩关系使 \(U_k\) 为自伴酉算子。因此 \(T_k\) 是自伴紧收缩算子，核为
\[
2\sqrt{2^k}\cos(2\pi2^kxy),\quad x,y\in I.
\]
且
\[
T_k^2=PQ_kP,
\quad Q_k=U_kPU_k=F_0 1_{2^kI}F_0,
\quad \sum_{k\ge0}T_k^2\le I_{H_I}. \tag{12}
\]
末式是精确不等式：区间 \(2^kI\) 除零测端点外两两不交。最后，
\[
A=\sum_{k\ge0}2^{-k/2}T_k \tag{13}
\]
按算子范数收敛。这是 (11) 中保留符号的算子，未丢弃通道相位。Cauchy–Schwarz 与 (12) 还给出 \(\|A\|\le\sqrt2\)。

<a id="31-trace-and-trace-defect-proved-on-the-actual-bands"></a>
### 3.1 在真实频带上证明迹与迹缺陷

令 \(\rho=\ln2/\pi\)，直接积分余弦平方得到
\[
\big|\operatorname{Tr}T_k^2-\alpha2^k\big|\le\rho. \tag{14}
\]
其中非常数项为 \(2b\iint_{I^2}\cos(4\pi bxy)dxdy\)：先关于 \(x\) 积分，以 2 控制正弦差，再在 \((a,2a)\) 上积分 \(dy/y\)。

处理缺陷时作到 \(L^2(\mathbb R)\) 的等距偶延拓，置 \(F=(-2a,-a)\cup(a,2a)\)。全轴频带投影的核为 \(q_b(z)=\int_{bF}e^{2\pi iz\xi}d\xi\)，其偶限制就是 (12) 的半轴投影。两个全轴投影均与反射交换。缺陷为正，其偶子空间迹不超过全迹，而全迹为
\[
\int_{x\in F}\int_{y\notin F}|q_b(x-y)|^2dy\,dx.
\]
由初等界
\[
|q_b(z)|\le\min\{2ab,2/(\pi|z|)\},\qquad
|F\setminus(F+z)|\le\min\{2a,2|z|\}
\]
将 \(z\) 积分在 \(1/(ab)\)、\(a\) 处分段，得
\[
0\le\operatorname{Tr}(T_k^2-T_k^4)
\le8+\frac{16}{\pi^2}\{1+\ln_+(a^22^k)\}
\le\beta_k:=\beta_0+\beta_1 k, \tag{15}
\]
其中对 \(0<\lambda\le\Lambda\) 一致有
\[
\beta_0=8+\frac{16}{\pi^2}\{1+\ln_+(\Lambda^2/4)\},
\qquad \beta_1=\frac{16\ln2}{\pi^2}.
\]
具体地，内区至多贡献 8；中区若非空，贡献 \(16\ln(a^2b)/\pi^2\)；外区至多 \(16/\pi^2\)。因此无需引用 prolate 渐近定理，即可得到所需时频迹缺陷界。

<a id="4-spectral-rounding-and-a-summable-stronger-ideal-error"></a>
## 4. 谱舍入与可和的更强理想误差

用紧自伴谱演算定义
\[
\Pi_k=1_{(1/2,1]}(T_k^2),\quad
J_k=\operatorname{sgn}(T_k)\Pi_k,\quad d_k=\operatorname{rank}\Pi_k.
\]
于是 \(J_k^2=\Pi_k\)，符号保留。对 \([-1,1]\) 逐点有
\[
|x-\operatorname{sgn}(x)1_{\{x^2>1/2\}}|^2
 \le2x^2(1-x^2),
\quad |1_{\{x^2>1/2\}}-x^2|\le2x^2(1-x^2).
\]
由 (14)–(15) 得
\[
\|T_k-J_k\|_2^2\le2\beta_k,
\quad |d_k-\alpha2^k|\le\rho+2\beta_k,
\quad \Pi_k\le2T_k^2,\quad\sum_k\Pi_k\le2I. \tag{16}
\]
仅 HS 界不足以支持下述平方后的迹类比较，还需以下逼近。

对 \(m\ge m_{0,k}:=\lceil2\pi e\Lambda^22^k\rceil\)，将 audit_two 实 Taylor 论证用于单个环带核，得
\[
s_{m+1}(T_k)\le\Lambda\sqrt{2^k}\,4^{-m}. \tag{17}
\]
逼近多项式像包含于 \(\operatorname{span}\{1,x^2,\ldots,x^{2m-2}\}\)。由于 \(J_k\) 的秩为 \(d_k\)，
\(s_{m+d_k+1}(T_k-J_k)\le s_{m+1}(T_k)\)。

采用 \(p=3/2\)。在 \(\ell^p\) 中，用 \(\ell^2\) 范数控制前 \(m_{0,k}+d_k\) 个奇异值，再以 (17) 控制剩余几何尾项。令
\[
V_k=(\Lambda^2/2)2^k+\rho+2\beta_k,
\]
便得
\[
\sum_{k\ge0}2^{-k/2}\|T_k-J_k\|_{3/2}\le\mathcal U_\Lambda<\infty, \tag{18}
\]
其显式收敛控制级数为
\[
\mathcal U_\Lambda=
\sum_{k\ge0}\left[
 2^{-k/2}(m_{0,k}+V_k+1)^{1/6}\sqrt{2\beta_k}
 +\frac{\Lambda4^{-m_{0,k}}}{(1-4^{-3/2})^{2/3}}\right].
\]
第一加项为 \(O_\Lambda((k+1)^{2/3}2^{-k/3})\)，第二加项也可和。因此范数收敛的算子
\[
B=\sum_{k\ge0}2^{-k/2}J_k
\]
满足 \(A-B\in\mathcal S_{3/2}\)。未断言 \(\Pi_k\) 相互正交。

<a id="5-correcting-the-nonorthogonal-gram-operator"></a>
## 5. 非正交 Gram 算子的修正

令 \(\mathcal H_0=\bigoplus_{k\ge0}\Pi_kH_I\)，定义有界合成映射
\[
W:\mathcal H_0\to H_I,\quad W(x_k)=\sum_kx_k.
\]
由 (16) 得 \(\|W\|\le\sqrt2\)。置 \(G=W^*W\)，以 \(\iota_k\) 表示第 \(k\) 个直和项的嵌入。于是 \(0\le G\le2I\)，其对角块为恒等，且
\[
\|(G-I)\iota_k\|_2^2
 =\sum_{l\ne k}\operatorname{Tr}(\Pi_k\Pi_l)
 \le2\operatorname{Tr}\Pi_k(I-T_k^2)
 \le4\beta_k. \tag{19}
\]
中间不等式使用 \(\sum_{l\ne k}T_l^2\le I-T_k^2\)；最后使用 \(\Pi_k\) 上的 \(T_k^2>1/2\)。所有迹求和由正型单调收敛保证。

在 \(\mathcal H_0\) 上定义带符号紧块对角算子
\[
Z=\bigoplus_{k\ge0}2^{-k/2}J_k\big|_{\Pi_kH_I}. \tag{20}
\]
它对每个 \(q>2\) 属于 \(\mathcal S_q\)。其平方的本征值 \(2^{-k}\) 具有重数 \(d_k\)。用列秩 \(d_k\) 与 (19)：
\[
\|(G-I)Z\|_{3/2}
 \le \mathcal V_\Lambda:=
       \sum_{k\ge0}2^{1-k/2}V_k^{1/6}\sqrt{\beta_k}<\infty. \tag{21}
\]
该列和在 \(\mathcal S_{3/2}\) 中收敛，并由有限直和投影强收敛而与有界乘积一致。

由于 \((\sqrt G-I)Z=(\sqrt G+I)^{-1}(G-I)Z\)，有
\[
H:=\sqrt GZ\sqrt G,
\qquad \|H-Z\|_{3/2}\le(1+\sqrt2)\mathcal V_\Lambda. \tag{22}
\]
极分解 \(W=V\sqrt G\) 给出 \(B=VHV^*\)。\(H\) 在 \(\ker G\) 上为零，\(B\) 在 \(\overline{\operatorname{Ran}W}\) 外为零；其余部分酉等价，因此非零平方谱一致。未假设 \(G\) 可逆、隐藏正交性或去掉负号。

<a id="theorem-t7-a-trace-class-comparison-chain-to-actual-dyadic-clusters"></a>
### 定理 T7：通向真实二进谱簇的迹类比较链

存在三个显式正紧算子对
\[
(C'^2,\widehat A^2),\qquad(A^2,B^2),\qquad(H^2,Z^2), \tag{23}
\]
其差分别为迹类算子 \(\mathcal E_0,\mathcal E_1,\mathcal E_2\)；中间平方谱除零值外相同。定量附录还证明
\[
s_j(\mathcal E_i)\le L_i(\Lambda)j^{-16/15},\qquad i=0,1,2, \tag{24}
\]
其中常数由显式收敛级数给出，对 \(0<\lambda\le\Lambda\) 一致。

**证明。** 平方前的差为 (11)、(18)、(22)，属于 \(\mathcal S_{3/2}\)。平方前各因子均属于 \(\mathcal S_{5/2}\)：对 \(A\) 求和
\(2^{-k/2}(\alpha2^k+\rho)^{2/5}\)；对 \(Z\) 求和 \(d_k2^{-5k/4}\)；\(B,H\) 使用有界乘法；\(C'\) 用 audit_two 弱界。初等乘积不等式 \(s_{2j-1}(XY)\le s_j(X)s_j(Y)\) 与和不等式使平方差按 \(j^{-2/3-2/5}=j^{-16/15}\) 衰减。附录给出两个不等式及全部常数，故得到 (24) 与迹类性。谱识别来自 (11) 及上述极分解，重数满足 (16)。这是从原算子推出的规范形，未假定通道独立。\(\square\)

<a id="6-theorem-t8-counting-law-atoms-and-error-away-the-jumps"></a>
## 6. 定理 T8：计数律、原子与远离跳点的误差

令 \(M_k=\sum_{l=0}^kd_l\)、\(M_{-1}=0\)，置
\[
e_k=d_k-\alpha2^k,\quad
|e_k|\le e_0^*+e_1^*k,
\quad e_0^*=\rho+2\beta_0,\quad e_1^*=2\beta_1.
\]
则
\[
M_k=\alpha(2^{k+1}-1)+E_k,
\qquad |E_k|\le e_0^*(k+1)+e_1^*k(k+1)/2. \tag{25}
\]
因此 \(Z^2\) 的计数显式可求，误差关于 \(k\) 至多二次，覆盖全部阈值及严格计数约定。

对正紧算子 \(X,Y\)，设 \(F=X-Y\)；有限余维 min–max 给出
\[
N_Y(t+u)-n(|F|;u)\le N_X(t)
 \le N_Y(t-u)+n(|F|;u),\quad0<u<t.
\]
由 (24)，\(n(|\mathcal E_i|;u)\le(L_i/u)^{15/16}\)。沿三个算子对 (23) 应用，并利用中间谱匹配。对 \(x>3\sigma>0\)，
\[
N_{Z^2}(2^{-n}(x+3\sigma))-
  \sum_i(L_i2^n/\sigma)^{15/16}
\le N_K(2^{-n}x)
\le N_{Z^2}(2^{-n}(x-3\sigma))+
  \sum_i(L_i2^n/\sigma)^{15/16}. \tag{26}
\]
这是真实算子的定量夹逼。特别地，在 \(x>0\) 的任一紧集上，只要到 \(\{2^{-k}:k\in\mathbb Z\}\) 的距离大于 \(3\sigma\)，由 (25)–(26) 得
\[
2^{-n}N_K(2^{-n}x)
 =\alpha\sum_{\substack{k\in\mathbb Z\\2^{-k}>x}}2^k
 +O_{\Lambda,x\text{-range}}((n+1)^22^{-n})
 +O\left(\sigma^{-15/16}\sum_iL_i^{15/16}\,2^{-n/16}\right). \tag{27}
\]
第一误差可直接用 (25) 的多项式及有限有界指标偏移控制。以区间逼近紧支撑连续测试函数，得到 (1)。取 \(x=2^{-t}\) 时其中级数等于 2，故得到 (2)。因此连续相位上的规范化计数是最小周期为 1 的锯齿剖面 \(2\alpha2^{-t}\)，而非常数。

二进边界 \(x=2^{-m}\) 处，用固定小余量的 (26) 得
\[
\alpha2^m\le\liminf_n2^{-n}N_K(2^{-n-m})
\le\limsup_n2^{-n}N_K(2^{-n-m})\le2\alpha2^m. \tag{28}
\]
对趋于该边界的序列，以固定邻近阈值及单调性得到同样包络。远离边界时 (27) 一致；相位区间紧性加任意小固定余量给出 (3) 的全局包络。连续相位值可趋于两个端值，故 (3) 为等式。

模糊极限的原子说明：不能直接要求二进中心的阈值窗质量消失。此方法尚未确定各簇严格高于标称中心的质量。

<a id="7-relative-trace-lemma-and-the-finite-constant"></a>
## 7. 相对迹引理与有限常数

对正紧算子 \(X\)，以 \(S_M(X)\) 表示前 \(M\) 个正本征值之和，必要时补零。所需相对迹事实为
\[
X-Y\in\mathcal S_1,
\quad X,Y\ge0
\quad\Longrightarrow\quad
S_M(X)-S_M(Y)\longrightarrow\operatorname{Tr}(X-Y). \tag{29}
\]
附录给出完整有限秩逼近证明；\(X\)、\(Y\) 均不必为迹类，从而避免两个发散迹相减。若两列本征值还满足上界 \(C_*/j\)，并有 \(s_j(X-Y)\le Lj^{-16/15}\)，则误差显式为 \((180\,2^{1/15}L+4C_*)M^{-1/16}\)。

将其用于 (23)，中间谱相同，故
\[
S_M(K)-S_M(Z^2)=\mathcal L_\lambda+O_\Lambda(M^{-1/16}),
\quad\mathcal L_\lambda=\sum_{i=0}^2\operatorname{Tr}\mathcal E_i.
\]
由 (24) 每个迹绝对存在。定义
\[
b_\lambda=\mathcal L_\lambda+\sum_{k\ge0}e_k2^{-k}. \tag{30}
\]
标量级数由 (16) 绝对收敛。这是算子定义的有限常数，不是初等闭式或拟合常数；它与谱子空间的基选择无关。后续谱公式也唯一刻画它，辅助表示不改变其值；不将它识别为 audit_one 的 Euler 有限部分。

<a id="8-periodically-compensated-spectral-index-finite-part"></a>
## 8. 周期补偿后的谱指标有限部分

模型 \(Z^2\) 具有精确二进能级。在 \(M_{k-1}<M\le M_k\) 时，其部分和为
\[
S_M(Z^2)=\sum_{l<k}2^{-l}d_l+2^{-k}(M-M_{k-1})
 =\alpha k+M2^{-k}-\alpha+
    \sum_{l\ge0}e_l2^{-l}+O_\Lambda((k+1)^22^{-k}). \tag{31}
\]
有限个初始例外指标的贡献保留在收敛常数中。由 (25)，充分大指标下有 \(M/(\alpha2^k)\in[1,2]+O_{\lambda_0,\Lambda}((k+1)^22^{-k})\)，且对正参数紧区间一致。

在 (31) 中减去 \(c\ln M\)。在 \(1\le z\le2\) 上，\(\alpha(z-1-\log_2z)\) 化为 \(\alpha(2^u-1-u)\)，其中 \(u=\log_2z\)。端值均为零，连续周期延拓为 Lipschitz 函数。因此 \(z\) 小幅偏出 \([1,2]\) 不造成边界缺口。由 (29)–(31) 得到 (4)，误差为
\[
O_\Lambda(M^{-1/16})+
O_{\lambda_0,\Lambda}\big((1+\ln M)^2/M\big). \tag{32}
\]
逐指标模型误差见 (31)；要求 (25) 的多项式误差小于 \(\alpha_0 2^k/4\)（其中 \(\alpha_0=\lambda_0^2/2\)），即可确定一致的最终阈值。

修正 \(p(u)=2^u-1-u\) 非恒定，其最大值为零，在 \([0,1]\) 上最小值为
\[
p_*=(\ln2)^{-1}-1-\log_2((\ln2)^{-1})<0.
\]
每个相位均能沿整数指标 \(M_n=\lfloor\alpha2^{n+u}\rfloor\) 实现。因此通常指标余项的上、下极限分别为
\[
b_\lambda-c\ln\alpha,
\qquad b_\lambda-c\ln\alpha+\alpha p_*.
\]
两者不同，证明真实算子的通常谱指标有限部分不存在，同时给出全局连续周期补偿。

<a id="9-clipped-and-strict-threshold-finite-parts"></a>
## 9. 截断能量与严格阈值有限部分

对正紧算子 \(X\) 和 \(\varepsilon>0\)，恒等式为
\[
J_X(\varepsilon)=\operatorname{Tr}(X-\varepsilon)_+
  =\max_{M\ge0}\{S_M(X)-M\varepsilon\}
\]
当 \(\varepsilon\downarrow0\) 时，\(K\)、\(Z^2\) 的最大化指标均趋于无穷。在这两个指标处使用 (29) 关于 \(M\) 的一致收敛，得 \(J_K(\varepsilon)-J_{Z^2}(\varepsilon)\to\mathcal L_\lambda\)。

在正参数紧区间上，audit_three 对 \(K\) 的下计数界及 (25) 对 \(Z^2\) 的最终下计数界，使误差为 \(O_{\lambda_0,\Lambda}(\varepsilon^{1/16})\)；指标常数见附录。

写 \(\varepsilon=2^{-n-t}\)、\(0\le t<1\)。即使 \(t=0\)，也可在模型中计入能级 \(k=n\)，因为其截断能量贡献为零。直接求和得
\[
J_{Z^2}(\varepsilon)-c\ln(1/\varepsilon)
 =\sum_ke_k2^{-k}+\alpha(1-t-2^{1-t})
      +O_\Lambda((n+1)^22^{-n}). \tag{33}
\]
修正端值相同，故 (5) 全局成立，并有上述两项定量误差。这是截断能量结论，不是给严格计数跳点任选一个值。

对全部阈值，包括重合情形，有精确恒等式
\[
T_K(\varepsilon)=J_K(\varepsilon)+\varepsilon N_K(\varepsilon). \tag{34}
\]
结合 (2)、(5)、(34) 得到 (6)；结合 (28) 后的全局边界包络、(5)、(34) 得到
\[
\liminf_{\varepsilon\downarrow0}
 [T_K(\varepsilon)-c\ln(1/\varepsilon)]=b_\lambda,
\quad
\limsup_{\varepsilon\downarrow0}
 [T_K(\varepsilon)-c\ln(1/\varepsilon)]=b_\lambda+\alpha. \tag{35}
\]
因此通常严格阈值有限部分也不存在。其补偿极限仅在远离二进跳点的相位局部成立，而截顶补偿全局成立。跳点处 (5)、(34) 明确联系未定计数与阈值能量余项。

<a id="10-the-literal-unrestricted-h3-and-the-remaining-obstruction"></a>
## 10. 无约束 H3 与余下障碍

模糊原子极限不能被改写为间断计数的一致收敛。以下必要条件使余下问题具体化。

假设真实算子满足
\[
\varepsilon N_K(\varepsilon)-\Phi(\log_2(1/\varepsilon))\to0
\quad\text{through all }\varepsilon\downarrow0, \tag{36}
\]
其中剖面周期为 1，连续相位值由 (2) 确定。则
\[
2^{-n}\dim\ker(K-2^{-n}I)\longrightarrow\alpha,
\qquad \Phi(0)=\alpha. \tag{37}
\]

**证明。** 每个固定中心 \(2^{-n}>0\) 附近，紧性保证非零谱点孤立且重数有限。在中心两侧取任意接近的两个阈值，使其间无其他谱值，且相对距离趋零。两序列上强制剖面分别趋于 \(2\alpha\)、\(\alpha\)；计数差恰为中心重数。audit_two 弱界使前因子误差趋零，得第一断言。精确中心处严格计数排除该本征空间，与上阈值比较得第二断言。\(\square\)

本次记录未证明真实算子的 (37) 或其否定。中心附近的宏观谱簇不等于中心恰有宏观本征空间。迹类比较链不能判定任意微小尺度上的上下分裂或精确重合，故不无条件断言 (36)，也不能仅凭规范形扰动非零就判其失败。

**本次记录已解决：** 常数极限备选为假；连续相位剖面、最小周期及定量误差；显式模糊极限原子；两种通常有限部分不存在；全局指标与截顶周期补偿。**本次记录尚开放：** 精确中心／边界层计数，以及最强解释下无约束 H3 的成立或失败。B3 因此保留 `partially_proved`；H3 为 `partially_proved_continuity_phase`，H1/H2 等级不变。

<a id="11-checks-limits-of-application-and-sources"></a>
## 11. 核对、应用范围与来源

证明保留原 \(du\) 规范、Euler 伴随修正、紧 Fourier 压缩的两种符号、环带伸缩因子、非正交 Gram 算子及其可能的核、严格计数重数。有限秩 Taylor 论证仅增强舍入误差，不以病态单项式矩阵的数值对角化为证据。独立复核和数值谱实验均为零，不作全球优先权声明。

估计限于单素数 2。空素数迹类控制没有每层能量恒定的无穷二进频带，不具有此剖面。未建立多素数谱律、增长素数估计、Weil 谱底识别、NX、RH、O2 闭合或额外单性义务。原研究记录未改计划、既有稿件及正式 audit_thirty。

- **[S1]** 原 `route-c/sb/SB-Research-plan.md` §§2.5–2.7、B3 验收；原 blob `385528282ceb58e499bf45513e171a069f090be1`。
- **[S2]** [audit_one](sb-b1-euler-channels.md) T1/T2/C3；[audit_two](sb-b2-critical-ideal.md) T4；[audit_three](sb-b3-canonical-mean.md) T5/T6、§5；均待独立复核。audit_three 的平均只作归一化核对，不是环带谱簇论证的前提。
- **[S3]** 该轮任务只界定研究和发布范围，不承担数学证明；历史版本由稿首固定提交追溯。
- **[S4]** G. Dirr、F. vom Ende，*Von Neumann Type of Trace Inequalities for Schatten-Class Operators*，arXiv:1906.00758v1 §2.1（Schatten Banach／理想约定），当时核读一手 HTML。具体乘积 min–max、迹缺陷、相对迹与算术规范形论证均由正文及附录给出。
- **[S5]** [定量附录](sb-b3-dyadic-appendix.md)、[作者自查](../reviews/sb-b3-dyadic-author-check.md)、[误差预算](../evidence/sb-b3-dyadic-error-budget.md)、[来源依赖](../evidence/sb-b3-dyadic-source-dependencies.md)。
