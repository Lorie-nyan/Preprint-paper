# 半局部集中算子的谱结构

本文是 SB 的连续中文研究主稿，按“原对象—谱尾—均值—二进结构—跳跃边界—Weil 接口”组织现有结果，完整论证见[证明索引](#SB-PROOFS)。集中算子的谱论结果与其应用于完整 Weil 算子的条件接口分别记录；双度量、完整 Weil 响应和真实低谱比较仍未完成。2026-10-25 的整理保留这些结果及开放输入，没有选择新的 GAP2 路线，也不接续 Kato–Temple 路线。

audit_one–audit_five 的十条结果保留原有证明与检查等级。历史 RA27/B-W 研究以 main `2fcce783b44d19226e57ab72c2730d4fe5c601f1` 为来源，在 T12—T16 之后形成 T17：真实中心闭窗等价、显式 Gamma 核心及有尾逆预算的有限阈值铅笔；**实际中心份额的极限或振荡仍未确定**。证明与复核事实见[进度](progress.json)，历史发布提交与核验见[回执](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/sb/evidence/sb-b3-ra27-bw-publication.json)。该历史来源未包含另行交付的 B0/T11；本次目录迁移不据此宣称已合入或完成。

<a id="SB-OBJECT"></a>
## 1. 原对象：先固定空间、测度和两种谱

SB 的单素数问题在
\[
\mathcal H=L^2((0,\infty),du),\qquad
(\mathcal F_0f)(u)=2\int_0^\infty\cos(2\pi uv)f(v)\,dv
\]
上展开。令
\[
(Df)(u)=f(2u),\qquad
D^*f(u)=\frac12f(u/2),\qquad
E=(I-D)^{-1},\qquad \mathcal F_2=E\mathcal F_0E^{-1}.
\]
这里 \(\|D\|=2^{-1/2}\)，\(E\) 不是酉映射。audit_one 用实际 Fourier/伸缩关系证明 \(\mathcal F_2\) 是酉自伴对合，不能仅凭相似变换推出这一点。

对任意实数 \(\lambda>0\)，置
\[
P_\lambda=\mathbf1_{(0,\lambda]},\qquad
C_\lambda=P_\lambda\mathcal F_2P_\lambda,\qquad
K_\lambda=C_\lambda^*C_\lambda=C_\lambda^2
\]
并在 \(L^2(0,\lambda)\) 上理解压缩。\(C_\lambda\) 是可有两种符号的自伴紧收缩算子，\(K_\lambda\) 是正紧收缩算子。记其非零特征值按重数递减排列为
\[
\mu_1(\lambda)\ge\mu_2(\lambda)\ge\cdots>0.
\]

**本稿的 \(K_\lambda\) 与 GAP2 的完整半局部 Weil 算子 \(A_\lambda\) 是不同对象。** 前者的零端谱尾决定理想类与谱均值，接近一的集中端对应小泄漏；GAP2 要识别后者的真实最低谱方向及其变换极限。单有 \(\mu_j\to0\) 的渐近，并不识别 \(A_\lambda\) 的基态。两者测度、截断和相位字典的对齐属于实际接口工作，不能省略。GAP2 对象见完整算子。

<a id="SB-EULER"></a>
## 2. Euler 通道：从精确表示进入真实无限算子

audit_one 的 T1 给出算子范数收敛展开
\[
\mathcal F_2=\left(\frac12\sum_{k\ge0}D^k-D^*\right)\mathcal F_0.
\]
只截断 Euler 层和得到 \(C_\lambda^{[N]}\)，其有限核为
\[
c_\lambda^{[N]}(u,v)=
\sum_{k=0}^N\cos(2\pi2^kuv)-\cos(\pi uv),\qquad 0<u,v\le\lambda.
\]
伴随修正项必须保留。有限层核光滑且为 Hilbert–Schmidt，但有限层不等于有限秩。令 \(\gamma=1+2^{-1/2}\)，则
\[
\|C_\lambda-C_\lambda^{[N]}\|
\le \gamma\,2^{-(N+1)/2}.
\]
这说明真实压缩紧；无限振荡核由分布及算子极限定义，不假设它逐点收敛。

同一有限核满足
\[
\|C_\lambda^{[N]}\|_{\mathrm{HS}}^2
=\frac{\lambda^2}{2}(N+1)+R_N(\lambda),\qquad
|R_N(\lambda)|\le\frac{\Lambda^2}{2}+\frac{39}{2\pi}
\]
对 \(0<\lambda\le\Lambda\)、整数 \(N\ge0\) 一致。证明分别控制对角、层间交叉、修正平方和交叉项，并给出 Euler 有限部收敛的显式尾界。

这一计算不能单独证明真算子非 HS。audit_one 的 T2 另用真实分布核的局部 Fourier 系数，排除内部局部 \(L^1\) 核表示，从而证明
\[
C_\lambda\notin\mathcal S_2,\qquad K_\lambda\notin\mathcal S_1.
\]
C3 再给强 Schatten 阈值：\(K_\lambda\in\mathcal S_q\) 当且仅当 \(q>1\)。其初始特征值上界带对数损失，弱端点由下一步补足。[详细证明及编号](proofs/sb-b1-euler-channels.md)

<a id="SB-IDEAL"></a>
## 3. 共同多项式值域：补足弱端点

audit_two/T4 的关键是让所有保留通道使用**同一个多项式值域**。这把通道数的增长放入近似误差，而不会额外乘到秩预算上。

对任意上界 \(\Lambda>0\)，定义
\[
h=\max(0,\lceil\log_4\Lambda\rceil),\quad
A=2\pi e\Lambda^2+h+2,\quad
\kappa=1+\sqrt2,\quad D_\Lambda=2\kappa^2A.
\]
存在显式自伴有限秩近似 \(R_{N,\Lambda,\lambda}\)，使
\[
\begin{aligned}
\operatorname{rank}R_{N,\Lambda,\lambda}&\le A2^N,\\
\|C_\lambda^{[N]}-R_{N,\Lambda,\lambda}\|_{\mathrm{HS}}
&\le2^{-N-1},\\
\|C_\lambda-R_{N,\Lambda,\lambda}\|
&\le\kappa2^{-(N+1)/2}.
\end{aligned}
\]
由秩与奇异值极小极大原理，得到对全部 \(j\ge1\)、\(0<\lambda\le\Lambda\) 一致的
\[
\mu_j(\lambda)\le\min(1,D_\Lambda/j).
\]
结合 T2，
\[
K_\lambda\in\mathcal S_{1,\infty}\setminus\mathcal S_1,\qquad
C_\lambda\in\mathcal S_{2,\infty}\setminus\mathcal S_2.
\]
这就是 H1 的现有完整证明范围，B2 因而完成待复核。它提供后续能量比较的可求和控制和实际有限矩阵接口，尚不决定计数的逐点系数。[T4 与误差预算](proofs/sb-b2-critical-ideal.md)

<a id="SB-MEAN"></a>
## 4. 谱截断比较：从 Euler 能量到典范均值

令
\[
S_M(\lambda)=\sum_{j=1}^M\mu_j(\lambda),\qquad
c_\lambda=\frac{\lambda^2}{2\ln2}.
\]
audit_three/T5 证明存在显式 \(B_\Lambda\)，使
\[
|S_M(\lambda)-c_\lambda\ln M|\le B_\Lambda,
\qquad M\ge1,\quad0<\lambda\le\Lambda.
\]
因此 H2 的对数均值存在并等于 \(c_\lambda\)。这里确实比较了谱截断与 Euler 截断，而不是把 HS 层斜率直接除以 \(\ln2\)。

核心估计是：若 \(\|T-C_\lambda\|\le e_0\)，则有限奇异值能量满足
\[
\left|\sum_{j\le M}s_j(T)^2-S_M(\lambda)\right|
\le4e_0\sqrt{D_\Lambda M}+Me_0^2.
\]
上界和下界分别选 Euler 深度，并同时支付有限秩、HS 与范数误差，最终得到 \(O(1)\) 余项。

T6 在正紧参数区间 \(0<\lambda_0\le\lambda\le\Lambda\) 上进一步给显式 \(d>0\)，使
\[
\frac d j\le\mu_j(\lambda)\le\frac{D_\Lambda}{j}.
\]
对严格计数
\[
N_\lambda(\varepsilon)=\#\{j:\mu_j(\lambda)>\varepsilon\}
\]
得到 \(1/\varepsilon\) 尺度的双侧界、阈值能量
\[
T_\lambda(\varepsilon)=\sum_{\mu_j>\varepsilon}\mu_j
=c_\lambda\ln(1/\varepsilon)+O(1),
\]
以及对数 Cesàro 计数均值和单侧 Abel 迹幂
\[
\operatorname{Tr}(K_\lambda^{1+s})=\frac{c_\lambda}{s}+O(1),\qquad s>0.
\]
此处不宣称亚纯延拓。有界余项也不等于普通有限部收敛；这一问题由下一节的实际二进结构处理。[T5/T6](proofs/sb-b3-canonical-mean.md)

<a id="SB-DYADIC"></a>
## 5. 实际二进结构：主体计数律和周期补偿

audit_four/T7 从真实算子作环带归约，保留不交 Fourier 频带的符号、谱取整和非正交 Gram。模型平方 \(Z^2\) 在 \(2^{-k}\) 层的重数为
\[
d_k=\alpha_\lambda2^k+O_\Lambda(k),\qquad
\alpha_\lambda=\lambda^2/2.
\]
三组正算子比较通过匹配的中间非零谱连接真实对象与模型，其差满足
\[
s_j(E_i)\le L_i(\Lambda)j^{-16/15},\qquad i=0,1,2.
\]
相对迹对这些实际比较差定义；没有把两个非迹类算子的普通迹直接相减。附录给部分和、离原子计数及有限部误差的显式预算。

T8 得到在 \((0,\infty)\) 上的模糊测度极限
\[
2^{-n}\sum_j\delta_{2^n\mu_j(\lambda)}
\ \longrightarrow\
\alpha_\lambda\sum_{k\in\mathbb Z}2^k\delta_{2^{-k}}.
\]
因此对 \(\varepsilon=2^{-n-t}\)、\(0<t<1\)，
\[
\varepsilon N_\lambda(\varepsilon)
=\lambda^2\,2^{-t}+o(1),
\]
且对远离端点的相位闭子区间局部一致。其最小 \(\log_2\) 相位周期为 1，归一化计数的下、上极限分别为 \(\alpha_\lambda\)、\(2\alpha_\lambda\)，故常数极限不存在。

**H3 必须分版本记录。** 上述连续相位律及模糊律已经有待复核证明；跳跃附近任意薄窗口的全阈值版本需要额外信息。

T8 还证明普通指标有限部 \(S_M-c_\lambda\ln M\) 与普通严格阈值有限部 \(T_\lambda-c_\lambda\ln(1/\varepsilon)\) 都不收敛。指标部分和及截断能量
\[
J_\lambda(\varepsilon)=\sum_j(\mu_j-\varepsilon)_+,\qquad
T_\lambda=J_\lambda+\varepsilon N_\lambda
\]
具有全局连续周期补偿；严格阈值能量的相应补偿限于远离跳跃的相位。补偿常数 \(b_\lambda\) 由实际相对迹及收敛标量级数定义，不等同 audit_one 的 Euler 有限部。[T7/T8](proofs/sb-b3-dyadic-fine-law.md)、[定量附录](proofs/sb-b3-dyadic-appendix.md)

<a id="SB-JUMP"></a>
## 6. 精确中心与强 H3：已证判据，未定实际分裂

audit_five/T9 利用对数坐标的连续 Hankel 平移结构，证明每个排序特征值 \(\mu_j(\lambda)\) 随物理截断从 0 到 1 连续严格递增。每个
\[
\mu_j(\lambda_{j,n})=2^{-n},\qquad j,n\ge1
\]
有唯一解。共振集
\[
\mathcal R=\{\lambda_{j,n}:j,n\ge1\}
\]
可数，其外在任何二进层都没有精确相等。严格单调性不等于固定参数单谱，也不给导数下界。

置 \(s_n=2^{-n}\)、\(w_n=2^{-\eta n}\)，其中 \(0<\eta<1/15\)，并定义
\[
\begin{aligned}
U_n&=s_n\#\{j:s_n<\mu_j\le s_n(1+w_n)\},\\
V_n&=s_n\#\{j:s_n(1-w_n)<\mu_j<s_n\},\\
\theta_n&=s_n\dim\ker(K_\lambda-s_nI),\qquad
r_n=s_nN_\lambda(s_n).
\end{aligned}
\]
T10 给显式一致趋零误差 \(e_n\)，使
\[
|r_n-\alpha_\lambda-U_n|\le e_n,\qquad
|U_n+\theta_n+V_n-\alpha_\lambda|\le2e_n.
\]
\(\eta=1/30\) 时，可取
\[
e_n=O_\Lambda((n+1)^2\,2^{-n}+2^{-n/32}).
\]
这控制窗口外部计数，不确定真实簇宽，也不求出 \(U_n\)。

对固定 \(\lambda\)，**周期 1、覆盖所有趋零阈值的强 H3 当且仅当**
\[
\theta_n\longrightarrow\alpha_\lambda.
\]
整数相位值被迫等于 \(\alpha_\lambda\)。因此在 \(\mathcal R\) 外强版本失败，任意主体轮廓延拓的误差上极限至少 \(\lambda^2/4\)。成立参数集 \(\mathcal A\) 若非空，任意两不同元素之比至少为 \(\sqrt2\)；此分离结论针对 \(\mathcal A\)，不是整个 \(\mathcal R\)。

**B3 的实际余项**是 \(U_n\) 的值、极限或振荡，窗口内部更细的过渡律，以及可能例外参数的成员/空性判定。即使 \(\lambda\notin\mathcal R\) 从而 \(\theta_n=0\)，仍未确定上、下分裂。可数集外定理也不能未经额外论证判定某个指定数值 \(\lambda\)。[T9/T10](proofs/sb-b3-jump-obstruction.md)


<a id="SB-CENTER-INERTIA"></a>
### 6.1 中心惯性认证：新的可计算输入，尚缺跨层极限

T12 取 T4 多项式空间 \(E_{n+5}\)，在原带符号算子 \(C_\lambda\) 上令 \(P=P_{E_{n+5}}\)、\(Q=I-P\)，记 \(A=PCP,B=PCQ,D=QCQ\)。以 \(r_n=2^{-n/2}\)、\(q=(1+\sqrt2)/8<1/3\)，有
\[
\|B\|,\|D\|\le qr_n,\qquad
F_n^\sigma=\sigma A-r_nI+B(r_nI-\sigma D)^{-1}B^*,\quad \sigma=\pm1.
\]
补块严格负，故精确地
\[
N_\lambda(2^{-n})=n_+(F_n^+)+n_+(F_n^-).
\]
精确相等重数也等于两块核维数之和。总有效维数不超过 \(64A_\Lambda2^n\)。

用更深的真实 Euler 多项式 \(R_T\)，\(T\ge n+8\)，可独立构造有限矩阵 \(\widehat F_{n,T}=\widehat F_{n,T}^+\oplus\widehat F_{n,T}^-\)，其误差至多 \(\delta_T=4\kappa2^{-(T+1)/2}\)。它给出中心份额夹逼
\[
2^{-n}n_+(\widehat F_{n,T}-\delta_TI)-\alpha_\lambda-e_{\Lambda,n}
\le U_n\le
2^{-n}n_+(\widehat F_{n,T}+\delta_TI)-\alpha_\lambda+e_{\Lambda,n}.
\]
固定层下，闭误差窗的秩最终等于真实精确重数；非共振时，加深精度能在有限步认证本层严格计数。**逐层终止性不证明归一化计数随 \(n\) 收敛**，辅助计算空间也不保证只有有效块的大小。

同一稿给出一般正紧控制模型：保持相同周期有限部、迹零且比任意幂更快的奇异值误差，仍可实现任意中心上侧份额序列。这证明单纯改进无符号余项不足；控制模型不是真实 \(K_\lambda\) 的反例，也不复制 T9 的参数结构。

下一数学目标是从真实通道推出上述矩阵的归一化正指数极限及其结构性值，或在实际参数上证明不同子列极限；详见 [T12 §§6—9](proofs/sb-b3-center-inertia.md)。B3-O1 保持部分完成，B3-O2 的后续进展见 §6.3；B3-O3 强 H3 例外集原有断点保留。

### 6.2 路线 A/B 续作：统一认证与保持中心份额的滤波

T13 用 T12 的有限 Euler 数据构造紧集 \(\mathcal J_{a,b,\epsilon}\subset[a,b]\setminus\mathcal R\)，测度至少 \(b-a-\epsilon>0\)，并给出每层对整个集合共同适用的有限精度 \(T_n\)。在该类上，误差窗秩恒为零且 \(n_+(\widehat F_{n,T_n})=N_\lambda(s_n)\)；同一序列对区间几乎每个参数最终有此性质。这是可终止构造定理，尚未实际运行巨大矩阵或给出实用复杂度界。对一般固定参数，存在归一化窗秩消失的精度序列，恰等价于 \(\vartheta_n\to0\)。

在真实对数 Hankel 表示中，
\[
 H_{\lambda e^{-t/2}}=H_\lambda S_t,\qquad
 H_{\lambda e^{-t/2}}^2=H_\lambda^2-H_\lambda\mathbf1_{(0,t)}H_\lambda .
\]
物理平移的缺陷为无限秩。另用有限余维等距滤波 \(B^{(m)}\)，可以使
\[
 (H_\lambda B^{(m)})^2
 =H_\lambda^2-H_\lambda\mathscr P_mH_\lambda,\qquad
 |U_n^{(m)}-U_n|\le m2^{-n}.
\]
该滤波精确消去真实伸缩修正的前 \(m\) 个 Taylor 项，余项范数不超过
\[
 \eta_{\Lambda,m}=3\Lambda(\pi\Lambda^2)^{2m}/(2m)! .
\]
因此真实份额满足
\[
 |U_n(\lambda)-2U_{n+1}(\lambda/\sqrt2)|
 \le m2^{-n}+\mathcal Q_{n,m}(\lambda)
       +e_{\Lambda,n}+2e_{\Lambda,n+1},
\]
其中 \(\mathcal Q_{n,m}\) 是实际谱在 \((r_n\pm\eta_{\Lambda,m})^2\) 之间闭窗的归一化质量。它没有被证明消失；即使消失，跨参数递推仍需额外结构才能推出固定参数极限。T13 §7 的标量检验只否定“递推加参数单调性即足够”的推理，不是真实算子的反例。

路线 A 现在可直接选用 \(\mathcal J_{1,2,1/2}\)，但其真实归一化正指数极限和结构性值仍未证明。路线 B 的一般重数与窄窗分配亦需继续处理。[T13 §8](proofs/sb-b3-ab-continuation.md) 保存精确剩余命题；**B3-O1 仍未完成**。

### 6.3 B3-O2：直接有限比较与更窄的内窗

T14 从 T12 的真实有限矩阵 \(\widehat F_{n,T}\) 中，按谱序删除前 \(\lfloor\alpha_\lambda2^n\rfloor\) 个本征值，得到有限自伴矩阵 \(M_{n,T,\lambda}\)。以 \(\delta_T=4(1+\sqrt2)2^{-(T+1)/2}\)、\(a_{\Lambda,n}=e_{\Lambda,n}+2^{-n}\)，它满足
\[
 s_nn_+(M-\delta_TI)-a_{\Lambda,n}
 \le U_n\le s_nn_+(M+\delta_TI)+a_{\Lambda,n}.
\]
这实现了 B3-O5 不带主体偏移的实际形式。T13 构造类上的共同精度表使该矩阵闭误差窗的秩为零；一般参数上，存在归一化窗质量消失的精度序列仍恰等价于 \(\vartheta_n\to0\)。**归一化正惯性的极限仍未证明。**

对实际环带误差，低通道有限多项式秩与高通道 HS 尾联合给出更强预算
\[
 s_j(\mathcal E_i)\le\mathcal L_i
       j^{-3/2}\sqrt{1+\log_2j},\qquad i=0,1,2.
\]
由此选取明确常数 \(\Theta_\Lambda\)，在
\[
 h_{\Lambda,n}=\Theta_\Lambda(n+1)^3\,2^{-n/2},
 \qquad h_{\Lambda,n}/w_n\to0
\]
上证明附件定义的真实内窗测度满足
\[
 \nu_{n,\lambda}\Longrightarrow\alpha_\lambda\delta_0
\]
及紧性，所有 \(C_b(\mathbb R)\) 测试收敛对 \(0<\lambda\le\Lambda\) 一致。固定 \(x\ne0\) 时，
\[
 s_nN_\lambda(s_n(1+h_{\Lambda,n}x))
 \longrightarrow
 \begin{cases}2\alpha_\lambda,&x<0,\\ \alpha_\lambda,&x>0.\end{cases}
\]
这完成 B3-O7、B3-O8 在此明确尺度上的陈述，但极限在原点有全部质量。它不决定 \(U_n,\vartheta_n,V_n\) 的三向分配，也不识别最细过渡尺度。B3-O2 仍为部分完成。证明及精确余项见 [T14 §§2—8](proofs/sb-b3-signed-inner.md)。

### 6.4 路线 A：把精确中心问题置于真实单通道

T15 用 T7 的实际极分解将三组平方误差放在同一零稳定化空间，得到 \(X_\lambda\simeq K_\lambda\oplus0\)、\(Y_\lambda=Z^2\oplus0\) 及
\[
s_j(X_\lambda-Y_\lambda)\le
L_\Lambda\sqrt{1+\log_2j}\,j^{-3/2}.
\]
在层 \(s_n=2^{-n}\) 处，以 \(\eta_n=1/[16(n+1)]\) 删除绝对谱值大于 \(\eta_ns_n\) 的误差，删除秩为 \(O_\Lambda((n+1)2^{2n/3})\)。剩余误差的范数小于模型相邻能级间隙，所以能精确消去所有非中心能级，得到作用于实际第 \(n\) 通道、维数
\(d_n=\alpha_\lambda2^n+O_\Lambda(n+1)\) 的自伴矩阵 \(S_{n,\lambda}\)。

有限秩比较直接在严格中心成立，并保留相等值：
\[
U_n=s_nn_+(S_{n,\lambda})+o_\Lambda(1),\quad
\vartheta_n=s_nn_0(S_{n,\lambda})+o_\Lambda(1),\quad
V_n=s_nn_-(S_{n,\lambda})+o_\Lambda(1).
\]
明确误差见 [T15 RA19](proofs/sb-b3-route-a-center-channel.md)。这不要求一般参数的误差窗先消失，也不依赖零空间延拓的选择。新矩阵含真实误差的谱截断与无限补块逆，属于解析归约；可执行有限入口仍是 T12/T14。

进一步消元给出 \(S=P_nR_nP_n+L_n-H_n+\mathcal R_n\)，其中低能级耦合 \(L_n\ge0\)、高能级耦合 \(H_n\ge0\)，
\(\|\mathcal R_n\|\le4\eta_n^3s_n/(1-2\eta_n)\)。
直接项与两项差尚无可用符号；小余项也不能在未控制闭零窗质量时删除。稳定有理延迟 Hankel 及连续单侧核的有限截断均为 HS，T2 因而排除它们作为真实 \(C_\lambda\) 的直接等价模型。这些方法障碍不否定一般的无限状态或分布核方法。

原 [T13 AB31](proofs/sb-b3-ab-continuation.md) 现在等价于 [T15 RA27](proofs/sb-b3-route-a-center-channel.md)：在已构造参数类上证明实际 \(s_nn_+(S_{n,\lambda})\) 收敛并独立确定结构性 \(u_\lambda\)。**该极限仍未证明；本次记录未得到真实振荡反例。** T15 无条件部分为 proved_pending_review，B3-O1 仍 partially_proved。

### 6.5 路线 B：固定重标定核心与真实窄窗条件

T16 对同一个余维 \(m\) 等距滤波作任意 \(k\) 步伸缩，证明
\[
2^{k/2}H_{2^{-k/2}\lambda}^{(m)}
=H_\lambda^{(m)}+\mathcal A_{\lambda,k}^{(m)},\qquad
\|\mathcal A_{\lambda,k}^{(m)}\|\le
\zeta_{\Lambda,m}=\frac{4\Lambda(\pi\Lambda^2)^{2m}}{(2m)!}.
\]
真实小参数使修正几何可和；比较两端只支付一次 \(m\) 秩损失，避免逐层累加。归一化计数差由 \(m2^{-n}\) 加真实闭窗质量控制，对全部 \(k\ge0\) 一致；转成 \(U_n\) 时另计放大的外窗误差。

其范数极限 \(\mathcal T_\lambda^{(m)}\) 为实际紧自伴 Hankel 算子，满足精确伸缩与 \(S_{\ln2}^*\mathcal T=2^{-1/2}\mathcal T\)，从而具有在 \(L^2(0,\ln2)\) 上的无误差表示。固定 \(\mathcal K_\lambda^\circ=(\mathcal T_\lambda^{(1)})^2\)，可用相同闭窗预算比较其计数与真实 \(K_\lambda\)。核心仍非 HS；区间有限并不意味着谱已显式求出。

更精确地，存在 \(m_n=o(2^n)\) 使原 AB27 滤波窄窗消失，当且仅当对每个 \(\epsilon>0\)，
\[
2^{-n}\#\{j:|\sqrt{\mu_j(\lambda)}-2^{-n/2}|
\le2^{-n/2}e^{-\epsilon n2^n}\}\to0.
\]
该等价已证明，真实谱是否满足它仍开放。这是 T16 的 B-W；在其成立时，中心律等价于固定核心的 \(2^{-n}N_\lambda^\circ(2^{-n})\) 极限及结构性值，即 B-C。**B-W、B-C 均未证明，原路线 B 未闭合。** 三种外部机制的具体不匹配见 [T16 §5](proofs/sb-b3-route-b-renormalization.md)，该轮证明范围见[历史验收](reviews/sb-b3-route-b-acceptance.md)。

### 6.6 RA27 与 B-W：同一中心矩阵及显式核心

T17 首先证明 B-W 可以在真实 \(H_\lambda\) 与 T16 的固定核心 \(\mathcal T_\lambda\) 之间双向迁移，不需要预先假设窄窗消失。用正有限秩平方差比较闭窗、再作一次范数比较，代价为 \(2m-1\)；先取 \(m=\lceil2^n/q\rceil\)，再依次令 \(n\)、\(q\) 趋无穷，得到所有正 \(\epsilon\) 的反集中充要性。

在 T15 的同一个中心矩阵上，移动阈值的精确 Schur 铅笔满足
\[
-(1+9\eta_n^2)I\le S_n'(t)\le-I,
\qquad |t|\le s_n/8.
\]
因此真实 B-W 还等价于每个 \(\epsilon>0\) 时，\(S_{n,\lambda}\) 在闭窗 \([-s_ne^{-\epsilon n2^n},s_ne^{-\epsilon n2^n}]\) 中的归一化谱质量趋零。RA27 与 B-W 分别要求同一个实际矩阵的正惯性密度和零附近质量，不能彼此替代。

固定核心有新的完全显式带权表示
\[
\mathcal R_\lambda=2\lambda M_{e^{-x/2}}J_\lambda M_{e^{-x/2}}
\quad\text{on }L^2(0,\ln2),
\]
其中圆周 Hankel 算子 \(J_\lambda\) 的 Fourier 系数由 Gamma 函数给出，见 [T17 CP16—CP18](proofs/sb-b3-ra27-bw-core-pencil.md)。真实阈值是 \(\sigma2\lambda J_\lambda-rM_{e^x}\)，必须保留非恒定权重。其 Fourier 尾部在 \(O_\Lambda(2^n)\) 截断后具有明确负间隙，可作精确 Schur 消元，得到有限矩阵 \(F_{n,\sigma}(r)\)。尾逆 Neumann 截断误差至多 \(4r2^{-T}\)，而 \(-34I\le F'\le-I\)，故还得到 B-W 的有限 Gamma–Cauchy 铅笔版本。

这些结果给出具体实际条目和可控尾部，尚未给出剩余矩阵的行列式非消去或正惯性主项。完整通道泄漏、Gamma 相位行列式、定量唯一延拓和解析小值集的具体断点在 [T17 §6](proofs/sb-b3-ra27-bw-core-pencil.md)。一个足以证明 B-W 的下一估计是：删除 \(o(2^n)\) 个方向后，相对本征距离的截尾负对数和为 \(o(n4^n)\)，见 CP34；该真实预算仍未证。**RA27、B-W 及结构性 \(u_\lambda\) 均未闭合，没有实际振荡反例。**

<a id="SB-GAP2"></a>
## 7. 与完整 Weil 算子的历史条件接口

下表保留旧 SB 计划中 B0、B4–B7 的接口定义，用于说明集中谱结果应用到完整 Weil 算子时尚需哪些输入。它不是现行研究任务表，也不表示本次记录已选定 GAP2 的新方法。现有谱尾定理独立保留；候选极限、归一化、残差、完整补空间下界和真基态识别仍须分别论证。

| 历史接口 | 已有材料 | 应用所需输入 | 条件性用途 |
|---|---|---|---|
| **B0：对象与型域对齐** | Fourier/伸缩的 B1 约定已核对；原计划有 Mellin/导子/极点字典 | 原求和像、零延拓、接缝及型域/算子域的完整应用记录 | 保证残差、型比较和变换作用在同一对象上 |
| **B4：双度量集中端** | 原计划的内部 Gram、外部度量和泄漏恒等式；已有经典低模 | 真低通道 Gram 下界、保相位的矩阵比较及相对误差 | 控制候选方向、归一化与泄漏尺度 |
| **B5：完整 Weil 响应** | 完整型字典；固定参数重建与现有论文接口 | 独立构造的带符号矩阵响应，保留阿基米德、素数幂、两个极点、端点和接缝 | 向候选块及其补空间提供可用的型/算子估计 |
| **B6：增长素数族** | 若取得固定素数 B5 估计，可据此跟踪更新 | 实参数阈值上的增长损失和联合误差预算 | 支撑 \(\lambda\to\infty\) 的原对象结论 |
| **B7：真实低谱比较** | 既有完整残差、非退化、近零谱簇及条件扰动框架 | 指明相关谱分离，控制完整补空间，识别最低谱空间 | 将候选逼近转为真基态向量/变换比较 |


B3 的中心分裂保留为独立谱论问题，准确余项见[第 6 节](#SB-JUMP)；它不是所有可能 GAP2 方法的必要前件。未来是否采用某个接口，须由新的方案明确实际对象、所缺输入与用途，本次记录不作选择。

相关 TeX 正文由[论文导航](../../README.md)按当前专题定位。SB 的十二份证明文本（含一份定量附录）为 Markdown；各论文能提供的定义域、参数和结论，以原定理为准。

<a id="SB-PROOFS"></a>
## 8. 证明索引

| 结果 | 证明文件 | 主要消费位置 |
|---|---|---|
| T1、T2、C3 | [Euler 通道](proofs/sb-b1-euler-channels.md) | 原对象、真极限非迹类、后续尾预算 |
| T4 | [临界理想类](proofs/sb-b2-critical-ideal.md) | H1；T5 能量扰动、T7/T9 所需弱界 |
| T5、T6 | [典范均值](proofs/sb-b3-canonical-mean.md) | H2、计数尺度、有限矩阵及截断能量控制 |
| T7、T8 | [二进细谱律](proofs/sb-b3-dyadic-fine-law.md) | 实际谱模型、相位律和有限部 |
| T7/T8 的定量支撑 | [附录](proofs/sb-b3-dyadic-appendix.md) | 相对迹、误差常数和收缩边距 |
| T9、T10 | [跳跃障碍](proofs/sb-b3-jump-obstruction.md) | 参数严格性、共振集、强 H3 判据及分裂余项 |
| T12 | [中心惯性与方法障碍](proofs/sb-b3-center-inertia.md) | 实际有符号有限矩阵、误差窗、非共振逐层认证；中心极限仍开放 |
| T13 | [路线 A/B 续作](proofs/sb-b3-ab-continuation.md) | 统一参数认证、有限余维滤波与真实伸缩比较；实际中心渐近仍开放 |
| T14 | [有符号有限比较与内窗](proofs/sb-b3-signed-inner.md) | 无偏移有限入口、更强真实误差、退化内窗律；正惯性极限与原点分配仍开放 |
| T15 | [路线 A 的真实中心通道](proofs/sb-b3-route-a-center-channel.md) | 三惯性归约、带符号消元、直接模型障碍；AB31 / RA27 仍开放 |
| T16 | [路线 B 的重标定与窄窗](proofs/sb-b3-route-b-renormalization.md) | 任意步一次秩预算、固定核心、临界反集中等价；真实 B-W / B-C 仍开放 |
| T17 | [真实中心窄窗与 Gamma 核心](proofs/sb-b3-ra27-bw-core-pencil.md) | B-W 的真实核心／中心等价、有限阈值铅笔及尾逆预算；RA27 / B-W 仍开放 |

按需阅读对应 evidence 中的误差预算和来源记录；reviews 保存作者自查及历史验收范围，不充当独立复核。机器依赖导航见 [dependencies.json](dependencies.json)，当前状态见 [progress.json](progress.json)。

历史编号、旧任务及回执从 [会话索引](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/sb/SESSION-2026-10-15.md) 进入。原提案中的动态断点按历史来源解释；翻译方法、固定原文和校验范围见 [TRANSLATION-AUDIT.md](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/sb/TRANSLATION-AUDIT.md)。
