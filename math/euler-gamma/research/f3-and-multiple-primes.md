# Euler–Gamma：F3 与固定多个素数

保留原 §§26—31 的实际有限响应、相位、完整逆余量、条件收束与多素数对象。F3-audit_one/F3-audit_two 和实际多素数极限仍开放。F1/F2 输入见[速率补充](../supplements/rates.md)，数值源码见[有限响应计算](../computations/README.md)。

来源：固定 EG-DINF-5 原主稿，提交 `bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a`。原章节号、公式号与稳定标签保留；本次拆分不升级数学或复核状态。原 §§1—13 及已入论文的 §15 输入见[对象与引用字典](../foundations/notation-and-inputs.md)，全文去向见[来源映射](../source-map.md)。

## 26. 单对数因子的必要性：准确的剩余问题

定义非负实际序列
\[
B_n=\frac{\sqrt{n+1}}{\log(n+2)}|\rho_{n,2}(1/2)|.
\]
F2 证明了 \(\limsup_{n\to\infty}B_n<\infty\)，没有证明其严格为正。

<a id="eg-dinf-f3-001"></a>

**问题 26.1（EG-DINF-F3-001；开放）。** 证明或否定
\[
\exists c>0\ \forall N\in\mathbb N\ \exists n\ge N:
\quad |\rho_{n,2}(1/2)|
\ge c(n+1)^{-1/2}\log(n+2).
\tag{26.1}
\]
在 F2 的已证上界下，这等价于
\[
0<\limsup_{n\to\infty}B_n<\infty.
\tag{26.2}
\]
其准确否定为
\[
\forall c>0\ \exists N\ \forall n\ge N:\quad B_n<c,
\]
亦即 \(B_n\to0\)，或
\[
\rho_{n,2}(1/2)=o((n+1)^{-1/2}\log(n+2)).
\tag{26.3}
\]
否定 (26.1) 仍不自动给出无对数的 \(O((n+1)^{-1/2})\)；两者量词与强度不同。

F3 的消费者是判定已证 F2 中单对数因子是否在子序列意义下不可去除，并据此确定实际相邻乘子差的余项尺度。可以直接求实际相邻响应的振荡主项，或对真实变分与参数导数保留必要的相位，或者寻找可覆盖该周期 Euler 因子的实际正交多项式渐近。完整 \(d_n\) 渐近、所有参数区间的下界和所有素数的对应结论都不是前件。

当前断点精确如下：实际函数值比较的余项仅为 \(O(n^{-1/2})\)，解析传递的导数预算为 \(O(n^{-1/2}\log n)\)，均没有提取实际相邻响应在这个尺度上的非零主系数。四端点模型的纯虚幂、第一 Neumann 项的参数振荡，或某个作者试探向量的能量主项，单独不能排除完整有限逆与相邻次数之间的抵消。有限数值样本也不能支付 (26.1) 的任意大次数量词。

以下一般例子说明仅靠共同全纯有界性无法把单对数传递一概改成无对数；它不是实际 Euler–Gamma 序列的反例。固定 \(r>0,h=r/2\)，对整数 \(m\ge2\) 令
\[
f_m(z)=e^{-2m}\sin\!\left(\frac{m(z-\sigma_*)}{h}\right).
\]
在 \(|z-\sigma_*|<r\) 内，由
\(|\sin w|\le e^{|\operatorname{Im}w|}\) 有 \(|f_m|\le1\)。在实区间
\(|\sigma-\sigma_*|\le h\) 上，其最大模恰为 \(x_m=e^{-2m}\)，而
\[
|f_m'(\sigma_*)|=\frac m h e^{-2m}
=\frac1{2h}x_m\log(1/x_m).
\]
所以 F3 需要实际对象的新增相位或消去信息。这个例子只限定通用解析机制，既不证明也不否定 (26.1)。

## 27. 实际有限响应、可复跑数值与逐点条件归约

### 27.1 对象与本节的消费者

固定 \(p=2\)，

\[
\omega=\log2,\quad q=2^{-\sigma},\quad
c=\frac{1-q^2}{1+q^2},\quad
A_n(\sigma)=I-K_{n,2}(\sigma).
\]

这里 \(A_n\) 是原来实际 Gamma 正交基中的有限 Gram 矩阵，包含辅助缩放；

\[
d_n=(A_n^{-1})_{nn},\qquad
2\rho_n=(\log d_n-\log d_{n+1})'.
\]

本次记录最终目标是证明或否定

\[
\exists c_*>0\ \forall N\ \exists n\ge N:
\frac{\sqrt{n+1}}{\log(n+2)}|\rho_n(1/2)|\ge c_*.
\]

下述有限公式的消费者是：计算**真实**响应及其频率截断预算，并检查候选相位是否进入完整有限逆。§27.4 的消费者是：一旦实际逐点主项的最弱充分输入获得证明，立即完成余项微分、相邻抵消和任意大次数的正下界；它不将该输入登记成已证事实。

### 27.2 一次 Cholesky 分解同时给出全部有限响应

#### 27.2.1 实际导数公式

<a id="eg-dinf-f3-101"></a>

**命题 27.1（EG-DINF-F3-101；实际有限矩阵与直接微分）。** 固定 \(N\ge0\) 及实参数 \(\sigma>0\)。设

\[
A_N=L_NL_N^{\mathsf T}
\]

是正对角的实 Cholesky 分解，并令

\[
X_N=L_N^{-1}A_N'L_N^{-\mathsf T}.
\]

则对每个 \(0\le n\le N\)，

\[
d_n=(L_N)_{nn}^{-2},\qquad
\frac{d_n'}{d_n}=-(X_N)_{nn}.
\tag{27.1}
\]

特别地，对 \(0\le n<N\)，

\[
\rho_n=\frac12\bigl((X_N)_{n+1,n+1}-(X_N)_{nn}\bigr).
\tag{27.2}
\]

**证明。** \(A_N\) 的领先 \((n+1)\times(n+1)\) 块是 \(A_n\)，其 Cholesky 块也是 \(L_N\) 的对应领先块。有限逆角元为该块最后一个 Schur 补的倒数，即 \((L_N)_{nn}^{-2}\)。对 \(A_N=L_NL_N^{\mathsf T}\) 求导，左右分别乘 \(L_N^{-1}\)、\(L_N^{-\mathsf T}\)，得

\[
X_N=Y_N+Y_N^{\mathsf T},\qquad Y_N=L_N^{-1}L_N'.
\]

\(Y_N\) 为下三角且 \((Y_N)_{nn}=(L_N)'_{nn}/(L_N)_{nn}\)，故 \((\log d_n)'=-2(Y_N)_{nn}=-(X_N)_{nn}\)。由于下三角矩阵的第 \(n\) 行仅使用领先块，这些恒等式对所有 \(n\le N\) 同时成立。代入精确相邻公式得到 (27.2)。证毕。

原权重为偶函数，故 \(A_N,A_N'\) 在不同奇偶次数之间为零。计算可以对两块分别分解；最终必须按原次数交织两块的对角数据，再取相邻差。该公式没有中心差分步长误差。

#### 27.2.2 真实群矩阵与其导数的递推

令

\[
b_j(\sigma)=\sqrt{\frac{(\sigma)_j}{j!}},\qquad
u=m\omega,\quad a=\tanh u,
\]

\[
t_{j,n}(a,\sigma)=[\zeta^j]
\frac{(\zeta+a)^n}{(1+a\zeta)^{n+\sigma}}.
\]

[EG, (8.8)] 给出所有指标的实际公式

\[
D_\sigma(u)_{jn}
=i^{n-j}\frac{b_n}{b_j}(\cosh u)^{-\sigma}t_{j,n}.
\tag{27.3}
\]

实际 \(D_\sigma(u)\) 是复对称矩阵。旋转后的 \(t\) 不对称；奇数指标差的相位不得丢弃。

系数递推为

\[
t_{j,n}+a t_{j-1,n}
=a t_{j,n-1}+t_{j-1,n-1}.
\tag{27.4}
\]

为了只存三角块，可使用

\[
t_{0,n}=a^n,\qquad t_{0,0}=1,
\]

\[
t_{j,n}=a t_{j,n-1}+t_{j-1,n-1}-a t_{j-1,n}
\quad(1\le j<n),
\]

\[
t_{n,n}=t_{n-1,n-1}
-a\left(1+\frac{\sigma+n-1}{n}\right)t_{n-1,n}
\quad(n\ge1).
\tag{27.5}
\]

这里 \(m\ge1\) 为整数。最后一式来自实际复对称性

\[
t_{n,n-1}=-\frac{b_n^2}{b_{n-1}^2}t_{n-1,n}
=-\frac{\sigma+n-1}{n}t_{n-1,n}.
\]

固定频率 \(u\) 与 \(a\) 后，对 (27.4)—(27.5) 逐项求 \(\sigma\) 导数，得到 \(\dot t_{j,n}\)。没有对频率求导。另有

\[
\partial_\sigma\log b_j
=\frac12\sum_{k=0}^{j-1}\frac1{\sigma+k},
\qquad
c'=\frac{4\omega q^2}{(1+q^2)^2}.
\]

故实际截断 Gram 条目由

\[
A_N^{\langle M\rangle}
=cI+2c\sum_{m=1}^Mq^m\operatorname{Re}D_\sigma(m\omega)
\tag{27.6}
\]

直接给出，其每个群项的导数等于

\[
2cq^m i^{n-j}\frac{b_n}{b_j}(\cosh u)^{-\sigma}
\left[
\dot t_{j,n}
+\left(\frac{c'}c-m\omega-\log\cosh u
+\partial_\sigma\log b_n-\partial_\sigma\log b_j\right)t_{j,n}
\right],
\tag{27.7}
\]

取实部；中央项另加 \(c'I\)。这包含 Euler 系数、Gamma 范数及实际基底的全部参数变化。

#### 27.2.3 频率截断：已控制的误差及尚未认证的舍入

在 \(\sigma=1/2\) 处，取原文给出的 \(\|D_\sigma'(u)\|\le192\)（[EG, Proposition 8.10]，对所有实 \(u\) 一致）。令

\[
S_M=\frac{q^{M+1}}{1-q},\qquad
T_M=\frac{q^{M+1}((M+1)-Mq)}{(1-q)^2}.
\]

则全部维数 \(N\) 同时满足

\[
\|A_N-A_N^{\langle M\rangle}\|\le\delta_M:=2cS_M,
\]

\[
\|A_N'-(A_N^{\langle M\rangle})'\|
\le\tau_M:=2\{(c'+192c)S_M+c\omega T_M\}.
\tag{27.8}
\]

这些界来自绝对收敛的群级数及其导数，含全部无限频率尾，不依赖于 \(N\)。

以下给出把该尾传递到响应的一种非最优、显式公式。此处固定原区间 \(I=[1/4,3/4]\)。设

\[
\vartheta=\frac{2q}{1+q^2},\quad
a_0=1-\vartheta>0,\quad b_0=1+\vartheta,
\quad D_*\ge\sup_{\sigma\in I}\|A_N'(\sigma)\|
\]

可明确取 [EG, Corollary 8.11] 的
\[
q_*=2^{-1/4},\quad
\vartheta_*=\frac{2q_*}{1+q_*^2},\quad
J_*=\omega\left(1+\frac{2q_*}{1-q_*}+\frac{2q_*}{(1-q_*)^2}\right),
\quad D_*=J_*+192\vartheta_*.
\]
若 \(\delta_M<a_0\)，令

\[
E_0=\frac{\delta_M}{a_0(a_0-\delta_M)},
\]

\[
E_1=D_*E_0\left(\frac1{a_0}+\frac1{a_0-\delta_M}\right)
+\frac{\tau_M}{(a_0-\delta_M)^2}.
\]

则精确实数运算下的截断值满足

\[
|d_n-d_n^{\langle M\rangle}|\le E_0,
\quad
|d_n'-(d_n^{\langle M\rangle})'|\le E_1,
\]

\[
|\rho_n-\rho_n^{\langle M\rangle}|
\le b_0E_1
+\frac{D_*+\tau_M}{(a_0-\delta_M)^2}
b_0(b_0+\delta_M)E_0.
\tag{27.9}
\]

**证明。** 正性给 \(\|A_n^{-1}\|\le a_0^{-1}\)、\(\|(A_n^{\langle M\rangle})^{-1}\|\le(a_0-\delta_M)^{-1}\)。预解恒等式给逆差界 \(E_0\)。对

\[
d_n'=-e_n^{\mathsf T}A_n^{-1}A_n'A_n^{-1}e_n
\]

分别替换两边的逆及中央导数，得到 \(E_1\)。另由正上界得

\[
d_n\ge b_0^{-1},\qquad
d_n^{\langle M\rangle}\ge(b_0+\delta_M)^{-1},
\quad
|(d_n^{\langle M\rangle})'|
\le\frac{D_*+\tau_M}{(a_0-\delta_M)^2}.
\]

对 \(d'/d\) 作一次差分恒等式，再对相邻两项使用同一界，得到 (27.9)。证毕。

本次 \(M=110,\sigma=1/2\)，\(\delta_M\approx4.46719\times10^{-17}\)。**这些是频率截断的解析界，不是浮点舍入认证。** C++ 双精度递推与浮点 Cholesky 的累计舍入尚无区间包络；下节输出因此只能为 Num。小的分解残差也不自动认证全部生成矩阵条目的舍入误差。

### 27.3 真实有限数据及可检验的相位候选

#### 27.3.1 算法与复跑文件

生成器 `tmp/pdfs/eg_f3_gram.cpp` 实施 (27.3)—(27.7)，分别输出实际两奇偶块及其直接参数导数。`tmp/pdfs/eg_f3_analyze.py` 用 (27.1)—(27.2) 同时求出全部 \(n<N\) 的响应。矩阵频率取 \(M=110\)，最大次数取 \(N=4096\)，参数为 \(1/2\)。使用 NumPy 2.3.5、SciPy 1.17.0；原始样本及残差记录为 `tmp/pdfs/eg-f3-n4096-results.json`。

可复跑命令为

```bash
g++ -O3 -std=c++17 eg_f3_gram.cpp -o eg_f3_gram
./eg_f3_gram 4096 0.5 110 eg-f3-n4096
python3 eg_f3_analyze.py 4096 eg-f3-n4096
```

`eg_f3_single_D.cpp` 是同一三角递推的单频版本，输出实旋转矩阵 \(R_{jn}=i^{j-n}D_\sigma(u)_{jn}\)，用于独立比较实际源项与试探能量；恢复实际复矩阵必须乘回 \(i^{n-j}\)。

此次两奇偶块的浮点 Cholesky 重构最大条目误差分别约 \(2.22\times10^{-16}\)、\(1.67\times10^{-16}\)；变换后 \(X_N\) 的反对称最大条目约 \(1.1\times10^{-15}\)。这些数值仅是计算一致性诊断。

#### 27.3.2 窗口结果

表中的区间为左闭右开；RMS 按区间全部整数的算术平方平均取根。

| 次数窗口 | \(\max|\rho_n|\) | \(\max\sqrt n|\rho_n|\) | \(\operatorname{RMS}(\sqrt n\rho_n)\) | \(\max B_n\) |
|---|---:|---:|---:|---:|
| [10,50) | 0.186016 | 0.708984 | 0.479484 | 0.257014 |
| [100,200) | 0.0731278 | 0.806113 | 0.548817 | 0.163283 |
| [400,800) | 0.0423812 | 0.937354 | 0.637749 | 0.144894 |
| [800,1600) | 0.0329184 | 1.00757 | 0.688709 | 0.139940 |
| [1200,1500) | 0.0281511 | 1.00057 | 0.698738 | 0.138028 |
| [1600,3200) | 0.0251131 | 1.08695 | 0.742170 | 0.136885 |
| [3200,4096) | 0.0190963 | 1.11375 | 0.777394 | 0.134672 |

主要峰值与原文的对应窗口相容，但不能说所有条目在原文所报精度上一致：本次 \([10,50)\) 的 RMS 为 \(0.4794840786\ldots\)，原文报 \(0.480\)；本次 \([1200,1500)\) 为 \(0.6987384802\ldots\)，原文报 \(0.698\)。按通常三位小数舍入，本次数值分别为 \(0.479\)、\(0.699\)。这些差异保留为计算记录；没有将其未经核查地归因于中心差分。新计算采用直接参数微分，仍因舍入未认证而保持 Num。

#### 27.3.3 固定设计矩阵的相位拟合与区间平均

以下全部为 Num。固定
\[
\theta_0=2\arcsin(3/5),\quad
\Psi(\sigma)=-\frac{\log(1-2^{-2\sigma})}{2\pi},\quad
\psi=\Psi(1/2)=\frac{\log2}{2\pi},\quad
\phi_n=n\theta_0+\psi\log n.
\]
闭式中心值为
\[
D=D_2(1/2)=3\cdot2^{\frac4\pi\arctan(1/2)}
\approx4.516787280871537.
\]
对 \(y_n=\sqrt n(d_n-D)\)，固定最小二乘的七列设计矩阵
\[
\cos\phi_n,\ \sin\phi_n,\ n^{-1/2},\
n^{-1/2}\cos2\phi_n,\ n^{-1/2}\sin2\phi_n,\
n^{-1}\cos\phi_n,\ n^{-1}\sin\phi_n.
\]
若前两列系数为 \(a,b\)，定义 \(A_{\rm fit}=a-ib\)，以保证
\(a\cos\phi_n+b\sin\phi_n=\operatorname{Re}(A_{\rm fit}e^{i\phi_n})\)。
再对 \(\sqrt n\rho_n\) 使用十一列
\[
\log n\cos\phi_n,\ \log n\sin\phi_n,\ \cos\phi_n,\ \sin\phi_n,\
n^{-1/2},
\]
\[
n^{-1/2}\log n\cos2\phi_n,\ n^{-1/2}\log n\sin2\phi_n,\
n^{-1/2}\cos2\phi_n,\ n^{-1/2}\sin2\phi_n,\
n^{-1}\cos\phi_n,\ n^{-1}\sin\phi_n.
\]
对应首两列定义 \(C_{\rm fit}\)。程序 eg_f3_fit.py 保存全部回归系数、区间、残差及设计矩阵条件数；完整源码见附录 C。本文采用该固定脚本重新生成的数值，不沿用缺少固定回归记录的初步小数。

| 次数窗口 | \(|A_{\rm fit}|\) | \(\arg A_{\rm fit}\) | \(|C_{\rm fit}|\) | 由 \(A_{\rm fit}\) 代入相邻公式的模 |
|---|---:|---:|---:|---:|
| [400,4096) | 4.899670053 | 2.776810481 | 0.143651703 | 0.143603173 |
| [800,4096) | 4.899670264 | 2.776810876 | 0.143637653 | 0.143603179 |
| [1600,4096) | 4.899669167 | 2.776810806 | 0.143626497 | 0.143603147 |
| [2400,4096) | 4.899670222 | 2.776810770 | 0.143625661 | 0.143603178 |

最后一列使用下节条件推导给出的
\[
C=\frac{i\Psi'(1/2)A}{2D}(1-e^{i\theta_0}),\qquad
\Psi'(1/2)=-\frac{\log2}{\pi},\qquad
|C|=\frac{3|A|\log2}{5\pi D}.
\tag{27.11-Num}
\]
由此得到的有限样本候选是
\[
d_n-D\approx n^{-1/2}\operatorname{Re}
\{A e^{i(n\theta_0+\psi\log n)}\},
\quad |A|\approx4.899670,\quad \arg A\approx2.776811.
\tag{27.10-Num}
\]
改用负相位时必须同时将 \(A\) 共轭。该相位的 \(\psi\log2\approx0.07649\) 倍增改变量是所测试候选的计算值，不是另外一个已证明的实际相位定理。

七列设计矩阵的条件数从约 \(2.16\times10^3\) 增至 \(2.05\times10^4\)，十一列响应设计的条件数从约 \(5.44\times10^4\) 增至 \(2.41\times10^6\)。所以截断窗口之间所显示的稳定位数不是认证精度，拟合残差也不是任意大次数的误差界。这些拟合只支持继续检查完整有限逆的候选主项，不能证明 \(A\ne0\) 的无穷渐近或 F3。

对后文的区间相位平均
\[
S_N(1/2)=\frac1N\sum_{n=N}^{2N-1}\sqrt n(d_n-D)e^{-i\phi_n}
\]
可直接从同一完整有限数据得到：

| \(N\) | \(\operatorname{Re} S_N\) | \(\operatorname{Im} S_N\) | \(|S_N|\) |
|---:|---:|---:|---:|
| 128 | -2.269562301 | 0.865384555 | 2.428951104 |
| 256 | -2.288201420 | 0.877511017 | 2.450692009 |
| 512 | -2.290905675 | 0.875836299 | 2.452618608 |
| 1024 | -2.288208941 | 0.871489075 | 2.448549237 |
| 2048 | -2.288614180 | 0.874013730 | 2.449827517 |

这里只计算了中心单点与有限多个 \(N\)。后文条件定理所需的固定实邻域一致极限、非零极限及所有更大次数仍未获得证明。

### 27.4 一致实轴主项的完整 F3 条件收束

本节只把一个精确的**开放实际输入**接至 F3；所有开放输入均在命题陈述中显式保留。

#### 27.4.1 最弱中心导数输入

<a id="eg-dinf-f3-102"></a>

**命题 27.2（EG-DINF-F3-102；中心导数主项的条件归约；Thm-CON）。** 沿用实际 \(d_n,D_2\)，固定中心 \(\sigma_*=1/2\)、\(\theta_0=2\arcsin(3/5)\)、\(\psi=\log2/(2\pi)\)。假设存在复数 \(A\ne0\)，使真实序列满足

\[
d_n'(\sigma_*)-D_2'(\sigma_*)
=n^{-1/2}\log n\,
\operatorname{Re}\!\left(i\Psi'(\sigma_*)A
e^{i(n\theta_0+\psi\log n)}\right)
+o(n^{-1/2}\log n).
\tag{27.H1}
\]

则

\[
\rho_n(\sigma_*)
=n^{-1/2}\log n\,
\operatorname{Re}\!\left(Ce^{i(n\theta_0+\psi\log n)}\right)
+o(n^{-1/2}\log n),
\tag{27.12}
\]

其中

\[
C=\frac{i\Psi'(\sigma_*)A}{2D_2(\sigma_*)}
(1-e^{i\theta_0})\ne0.
\tag{27.13}
\]

从而 F3 为真；具体可取任意 \(0<c_*<|C|/\sqrt2\)。

**证明。** 已审 F2 给 \(d_n(\sigma_*)=D_2(\sigma_*)+O(n^{-1/2})\)，且实际 \(d_n\) 有固定正下界。因此

\[
\frac{d_n'}{d_n}-\frac{D_2'}{D_2}
=n^{-1/2}\log n\,
\operatorname{Re}\!\left(
\frac{i\Psi'(\sigma_*)A}{D_2(\sigma_*)}e^{i\phi_n}
\right)+o(n^{-1/2}\log n),
\]

\(\phi_n=n\theta_0+\psi\log n\)。分母的替换产生 \(O(n^{-1}\log n)\)，固定 \(D_2'\) 乘函数值误差产生 \(O(n^{-1/2})\)，二者都属于所示小 \(o\)。

其次

\[
\phi_{n+1}-\phi_n=\theta_0+O(n^{-1}),\qquad
\frac{(n+1)^{-1/2}\log(n+1)}{n^{-1/2}\log n}=1+O(n^{-1}).
\]

故先组合相邻项再使用 \(2\rho_n=(\log d_n-\log d_{n+1})'\)，恰好得到 (27.12)—(27.13)，没有漏掉因子 \(1/2\) 或相邻相位 \(1-e^{i\theta_0}\)。

由于 \(0<\theta_0<\pi\)，有 \(e^{2i\theta_0}\ne1\)。有限几何和有共同界，而

\[
|(n+1)^{2i\psi}-n^{2i\psi}|\le\frac{2|\psi|}{n}.
\]

Abel 求和于是给

\[
\sum_{n=2}^Ne^{2i\phi_n}=O(1+\log N)=o(N).
\]

因此

\[
\frac1N\sum_{n=2}^N
\left(\operatorname{Re}(Ce^{i\phi_n})\right)^2
\longrightarrow\frac{|C|^2}{2}.
\tag{27.14}
\]

(27.12) 的归一化小 \(o\) 使同一平方平均极限也适用于 \(\sqrt n\rho_n/\log n\)，以及 \(B_n\)。若某个 \(c_*<|C|/\sqrt2\) 之后再无 \(B_n\ge c_*\)，平方平均的极限至多为 \(c_*^2<|C|^2/2\)，矛盾。故对每个 \(N\) 都存在 \(n\ge N\) 满足该下界，正是 F3。已审 F2 同时给 \(\limsup B_n<\infty\)。证毕。

此收束只需要主频满足 \(e^{2i\theta_0}\ne1\)，不要求另行证明相位等分布或 \(\theta_0/\pi\) 无理，也没有把精确振幅极限加入 F3 的前件。

#### 27.4.2 从一致函数值主项支付导数小 \(o\)

<a id="eg-dinf-f3-103"></a>

**命题 27.3（EG-DINF-F3-103；一致主项的条件归约；Thm-CON）。** 设 \(I_*\) 是以 \(1/2\) 为中心的一个固定非退化实区间，包含于已审实际共同复解析邻域的实截面内。假设存在一个在该邻域内全纯的复函数 \(A(z)\)，且 \(A(1/2)\ne0\)，使真实角元满足

\[
\sup_{\sigma\in I_*}
\left|
d_n(\sigma)-D_2(\sigma)
-n^{-1/2}\operatorname{Re}\!\left(
A(\sigma)e^{i(n\theta_0+\Psi(\sigma)\log n)}
\right)
\right|=o(n^{-1/2}).
\tag{27.H2}
\]

这里

\[
\Psi(z)=-\frac1{2\pi}\operatorname{Log}(1-2^{-2z})
\]

取正实轴相容的共同全纯分支，且每个实 \(\sigma\in I_*\) 上 \(\Psi(\sigma)\) 为实数。则 (27.H1) 成立，从而 F3 为真。

**证明。** 必须先给实部表达选择全纯延拓，不能把 \(\operatorname{Re}\) 当作全纯运算。令

\[
A^\#(z)=\overline{A(\overline z)},
\]

并在关于实轴对称的充分小固定圆盘上定义

\[
Q_n(z)=\frac{n^{-1/2}}2
\left[A(z)e^{in\theta_0}n^{i\Psi(z)}
+A^\#(z)e^{-in\theta_0}n^{-i\Psi(z)}\right].
\tag{27.15}
\]

它在实轴上恰为 (27.H2) 中的主项。由于 \(\operatorname{Im}\Psi(1/2)=0\)，可缩小圆盘使其闭包上

\[
|\operatorname{Im}\Psi(z)|\le\kappa<1/2.
\]

于是 \(Q_n\) 的模至多为 \(C n^{-1/2+\kappa}\)，在该固定圆盘上一致有界。已审 §15 的真实 \(d_n\)、闭式 \(D_2\) 也在该圆盘上一致有界，故

\[
E_n=d_n-D_2-Q_n
\]

具有同一个与 \(n\) 无关的复上界 \(M\)。缩小实截面仍保持 (27.H2)，因而存在 \(\epsilon_n\to0\)，使

\[
\sup_{I_*}|E_n|\le\epsilon_n n^{-1/2}.
\]

对 \(E_n\) 使用主稿 §22 已审单对数解析传递。若实上界为零，恒等定理直接给 \(E_n'=0\)；否则，对充分大的 \(n\) 利用 \(x\mapsto x[1+\log(M/x)]\) 在 \(0<x\le M\) 单调递增，得到

\[
|E_n'(1/2)|
\le C\epsilon_n n^{-1/2}
\left[1+\log\frac{M n^{1/2}}{\epsilon_n}\right]
=o(n^{-1/2}\log n).
\tag{27.16}
\]

最后一步由 \(\epsilon_n\to0\) 及 \(\epsilon_n\log(1/\epsilon_n)\to0\) 得到，无须假定 \(\epsilon_n\) 具有幂率，也无须给真实误差添加正下界。

对明确的全纯主项 (27.15) 求导，再取实轴中心，得

\[
Q_n'(1/2)
=n^{-1/2}\operatorname{Re}\!\left[
\bigl(A'(1/2)+i\Psi'(1/2)A(1/2)\log n\bigr)e^{i\phi_n}
\right].
\]

其中 \(A'\) 项为 \(O(n^{-1/2})\)，由 (27.16) 正好得到 (27.H1)。随后命题 27.2 完成 F3 的全部量词。证毕。

这里没有假定实际误差可以直接求导。**开放输入仍是 (27.H2) 的完整实际角元、一致小 \(o\) 余项及实际非零振幅。** 只知道某一源项、某个试探能量项或某个固定频率配对的同式主项，不能替代它。

### 27.5 三类实际机制的判断与精确剩余

#### 27.5.1 完整有限逆与 Schur 补

命题 27.1 给出了原实际响应的直接微分计算；有限频率截断也有 (27.8)—(27.9) 的统一解析预算。数据中的非零振荡不是第一 Neumann 项或模型有限角的计算结果。不过，将精确有限维公式写成无穷次渐近，仍需证明完整逆的主项或足够弱的非零平均；Cholesky 对角公式本身不控制 \(n\to\infty\)。这是目前的真实断点。

#### 27.5.2 行列式、相邻抵消及奇偶分解

有限余子式公式给 \(d_n=\det A_{n-1}/\det A_n\)；将其代入精确相邻响应恒等式，得到 \(2\rho_n=\partial_\sigma(L_{n-1}-2L_n+L_{n+1})\)。这里 \(L_n=\log\det A_n\)，并约定空矩阵行列式 \(\det A_{-1}=1\)、\(L_{-1}=0\)。偶性把问题变成两个相邻的正半轴权重：若 \(x=t^2\)，则偶次数的首一多项式对应

\[
d\nu_\sigma(x)=x^{-1/2}w_{\{2\},\sigma}(\sqrt x)\,dx,
\]

奇次数对应 \(x\,d\nu_\sigma(x)\)。若 \(P_m\) 是前者的首一多项式，写 \(R_m(x)=[P_{m+1}(x)-P_{m+1}(0)P_m(x)/P_m(0)]/x\)。它首一且关于 \(x\,d\nu_\sigma\) 正交，因对次数小于 \(m\) 的 \(S\)，\(\int R_mSx\,d\nu_\sigma=0\)。又 \(\int R_m^2x\,d\nu_\sigma=-[P_{m+1}(0)/P_m(0)]\int P_m^2\,d\nu_\sigma\)，因为 \(R_m-P_m\) 的次数小于 \(m\)。支撑在正半轴内保证 \(P_m(0)\ne0\)。于是范数比给出

\[
a_{2m}(\{2\},\sigma)^2
=-\frac{P_{m+1}(0;\sigma)}{P_m(0;\sigma)}.
\]

因此也可通过这两个实际半轴权重的固定端点值比来研究偶次数响应。此路径需要周期 Euler 因子下的实际端点渐近及参数余项；当前没有把某个只适用于经典 Laguerre 权重的定理套用于它。该重写尚未支付 F3 的主项或下界。

#### 27.5.3 参数相位、驻点与全部试探误差

真实数据支持 \(n^{i\Psi(\sigma)}\) 进入完整角元的首个振荡项；对这个参数相位求导自然产生 \(\log n\)。这说明检查固定首频驻点具有明确消费者。必须继续证明：其系数在完整有限逆中仍非零、其余一阶能量和残差平方在所需相位平均或逐点意义下不会抵消它。F2 的 \(O(n^{-1/2})\) 实际误差与 \(O(n^{-1/2}\log n)\) 导数上界没有给这些余项小 \(o\) 性质。单独首阶 Neumann 项的直接 Jacobi 相位不含上述对数指数，不能代替完整重求和。

**本节的最终数学状态：** F3 保持开放；命题 27.2、27.3 是具有明确实际开放输入的条件归约；Num 支持正向候选，却不排除更大次数上的改变。后续如果取得 (27.H1) 或 (27.H2)，余项微分、相邻因子与任意大次数的子序列下界已由本节完整支付，无须再把这些步骤拆成新的开放前件。

## 28. 实际四端点主相位、精确源项取消与完整有限逆余量

### 28.1. 对象和量词

固定 \(p=2,\omega=\log2\)，以下渐近命题均取整数 \(n\ge2\)。除全 Euler 频率求和外，先令
\[
J=[a,b]\Subset(0,1),\qquad
\gamma_\sigma=\frac{1-\sigma}{2},\qquad
\gamma_*=\frac{1-a}{2}<\frac12,\qquad
\epsilon_n=n^{-(1+a)/2}\log^2(n+2).
\tag{28.1}
\]
所有常数允许依赖 \(J\) 和所选的固定模型函数。需要全频求和时另取 \(J\Subset(1/4,1)\)；本次记录中心消费者采用 \(J_0=[3/8,5/8]\)。

沿用 §23：
\[
\begin{gathered}
t_0=\arcsin(3/5),\quad\theta_0=2t_0,\quad
\xi_1=t_0,\ \xi_2=\pi-t_0,\ \xi_3=\pi+t_0,\ \xi_4=2\pi-t_0,\\
E_+=(\xi_1,\xi_2),\quad E_-=(\xi_3,\xi_4),\quad
q=2^{-\sigma},\ r=q^2,\ c=\frac{1-r}{1+r},\\
\psi=-\frac{\log(1-r)}{2\pi},\quad
D=D_2(\sigma)=\frac{1+r}{(1-r)^{1+\nu}},\quad
\nu=1-\theta_0/\pi,\quad \kappa_0=\frac34 .
\end{gathered}
\tag{28.2}
\]
模型基函数是 §23.1 的负 Hardy 函数 \(g\)。本文写
\[
G=Dg,\quad H_\pm=\mathbf1_{E_\pm}G,\quad
R_\pm=G-H_\pm-rH_\mp,\quad
V_0=c(1-r\mathbf1_{E_+\cup E_-})G.
\tag{28.3}
\]
因此 \(P_{\le0}G=G,\ P_{\le0}V_0=e_0\)，而 \(G_0=D\)。内积第一变量线性。实际空间、\(\iota_n,P_n,Q_n,D_\sigma(u),\mathsf A_\sigma,\mathsf A_{n,\sigma}\) 均完全沿用 §24；没有替换成一个模型 Fourier 群。

对纯模型函数 \(F=m_Fg\)，记分段实乘数为
\((m_{F,0},m_{F,+},m_{F,-})\)，分别对应 \(E^c,E_+,E_-\)。它们就是 §23.1 的表。\(V_0-e_0\) 等含光滑项的函数以线性展开处理。

### 28.2. 全物理半线上的 Gamma 加权替换

<a id="eg-dinf-f3-201"></a>

#### 命题 28.1（EG-DINF-F3-201）：完整权重的两个不同函数空间预算

令
\[
\mathfrak b_j=\left(\frac{(\sigma)_j}{j!}\right)^{1/2},\qquad
U_n^\pm[F](\xi)
=\sum_{k\ge-n}F_k
\left(\frac{\mathfrak b_{n+k}}{\mathfrak b_n}\right)^{\pm1}e^{ik\xi}.
\tag{28.4}
\]
这里的和包括全部正频率；它不是 §23.7 中 \(|k|\le n/3\) 的有限截断。对 §23.1 的固定函数族，\(U_n^\pm\) 在 \(L^2\) 中定义，且一致地
\[
\begin{split}
&\|U_n^+[F]\|_\infty+\|U_n^-[F]\|_2\le C_J,\\
&\|U_n^+[F]-F\|_1\le C_J n^{\gamma_*-1}\log^2(n+2),\\
&\|U_n^-[F]-F\|_1\le C_J n^{-1}\log^2(n+2).
\end{split}
\tag{28.5}
\]
这些是零阶实参数估计。第一行不声称 \(U_n^-\) 一致有界；它在端点可有可积的实幂奇性。

**证明。** 下文所有角距离取模 \(2\pi\)，\(L^1,L^2\) 采用归一化圆周测度。精确相邻比和紧参数范围给出
\[
\frac{\mathfrak b_{j+1}}{\mathfrak b_j}
=\sqrt{1-\frac{2\gamma_\sigma}{j+1}},\qquad
C_J^{-1}(j+1)^{-\gamma_\sigma}
\le\mathfrak b_j\le C_J(j+1)^{-\gamma_\sigma}.
\tag{28.6}
\]
第二式可直接把相邻对数展开成
\(-\gamma_\sigma/(j+1)+O_J((j+1)^{-2})\) 后求和；有限个起始指标因 \(a>0\) 有统一上下界。因而对 \(k\ge-n\)，两种权重分别与
\(((n+k+1)/(n+1))^{\mp\gamma_\sigma}\) 相当。它们在 \(k\) 上分别单调递减、单调递增，且在 \(|k|\le n/2\) 上满足
\[
|w_k^\pm-1|\le C_J|k|/n.
\]
在全部 \(k\ge-n\) 上有
\[
|w_{k+1}^\pm-w_k^\pm|
\le C_J w_k^\pm/(n+k+1).
\tag{28.7}
\]
在靠近 \(k=-n\) 的最后一步可增大 \(C_J\)；直接相邻比保证同一界。

先证 \(U_n^+\) 一致有界。正频率的权重从一单调降至零；对命题 23.6 的一致有界单侧部分和作 Abel 求和，即得该部分的 \(L^\infty\) 界。负频率写 \(k=-l\)。在 \(0\le l\le n/2\)，权重有统一上界和总变差，仍可用命题 23.6。在 \(n/2<l\le n\)，使用 §23.3 已证的 \(|F_{-l}|\le C_J/l\) 及 (28.6)，直接得到
\[
\sum_{n/2<l\le n}|F_{-l}|
 \frac{\mathfrak b_{n-l}}{\mathfrak b_n}
\le C_J n^{\gamma_\sigma-1}
 \sum_{s=0}^{\lfloor n/2\rfloor}(s+1)^{-\gamma_\sigma}
\le C_J .
\tag{28.8}
\]
因为 \(\gamma_\sigma\le\gamma_*<1\)，最后常数一致。正频率也在 \(L^2\) 中收敛，所以这个有界函数正是 (28.4) 的 \(L^2\) 和。

以下证明两个差的 \(L^1\) 界。由 (23.10)—(23.12)，只需对有限个移位纯幂
\(l^{-1-i\lambda}e^{il\delta}\)，\(0<\lambda_*\le|\lambda|\le\Lambda\)，分别处理正、负频率。二级项和余项稍后用绝对和处理。

把不存在的 \(k<-n\) 的权重定义为零。对每个单侧差序列 \(a_l=(w_l-1)l^{-1-i\lambda}\)，定义
\[
\operatorname{Var}(a)=|a_1|+\sum_{l\ge1}|a_{l+1}-a_l|.
\]
这些序列都趋零。有限 Abel 恒等式再取极限给
\[
\left|\sum_{l\ge1}a_le^{il\delta}\right|
\le \frac{C\operatorname{Var}(a)}
{\operatorname{dist}(\delta,2\pi\mathbb Z)}
\quad(\delta\ne0).
\tag{28.9}
\]
为避免掩藏边界损失，分别核定四个总变差。

* \(U^+\) 的正频率：在 \(l\le n\)，(28.7) 与
  \(|\Delta l^{-1-i\lambda}|\le C l^{-2}\) 给两个求和项各至多
  \(C_J n^{-1}\sum_{l\le n}l^{-1}\)。在 \(l>n\)，利用 \(w_l^+\le1\)，两项的总和均为 \(O_J(n^{-1})\)。故总变差至多 \(C_J\log(n+2)/n\)。
* \(U^+\) 的负频率：在 \(l\le n/2\) 同上。在 \(n/2<l<n\)，权重单调增长，所以
  \(\sum |\Delta w_l^+|/l\le (C/n)w_n^+\le C_J n^{\gamma_\sigma-1}\)。
  另一项由 (28.8) 给
  \(\sum (w_l^++1)/l^2\le C_J/n\)。
  从 \(l=n\) 到 \(n+1\) 的权重突降至零，单独付
  \(C_Jn^{\gamma_\sigma-1}\)；其后的纯幂尾总变差为 \(O(n^{-1})\)。
* \(U^-\) 的负频率：权重从一降到 \(\mathfrak b_n/\mathfrak b_0\)，再降到零，全程不超过一。在 \(l\le n/2\) 得 \(C_J\log(n+2)/n\)；余下区间权重的总变差至多一，除以 \(l\ge n/2\)，所以只付 \(C_J/n\)。
* \(U^-\) 的正频率：在 \(l\le n\) 同样付 \(C_J\log(n+2)/n\)。在 \(l>n\)，权重满足 \(w_l^-\le C_J(l/n)^{\gamma_\sigma}\)，所以两个差分项的和均由
  \[
  C_Jn^{-\gamma_\sigma}\sum_{l>n}l^{-2+\gamma_\sigma}
  \le C_J/n
  \]
  控制。这里 \(\gamma_\sigma<1\) 足够，常数在 \(J\) 上一致。

因此 \(U^+\) 两个首项差的总变差至多
\[
C_J\{n^{\gamma_\sigma-1}+\log(n+2)/n\}
\le C_J n^{\gamma_*-1}\log(n+2),
\tag{28.10}
\]
而 \(U^-\) 的相应总变差至多 \(C_J\log(n+2)/n\)。

\(U^+\) 已有一致 \(L^\infty\) 界，原函数的单侧纯幂和也由引理 23.5 一致有界。对每个端点把 (28.9)—(28.10) 与这个平凡界取最小值，再对角距离积分，即得
\(\|U_n^+-F\|_1\le C_J n^{\gamma_*-1}\log^2(n+2)\)
的首项部分。

对 \(U^-\)，不能错误地使用这个 \(L^\infty\) 截断。负频率仍有一致有界性；正频率在 \(0<|\delta|\le1/n\) 直接分为
\(l\le n\)、\(n<l\le |\delta|^{-1}\)、\(l>|\delta|^{-1}\)。
第一段由有界纯幂部分和和有界权重变差控制；中段绝对求和至多
\(C_J(n|\delta|)^{-\gamma_\sigma}\)。末段用几何相位 Abel 求和，其端点加总变差至多
\(C_Jn^{-\gamma_\sigma}|\delta|^{1-\gamma_\sigma}\)，除以 \(|\delta|\) 后得到同一界。于是
\[
|U_n^-[F](\xi_j+\delta)|
\le C_J\{1+(n|\delta|)^{-\gamma_\sigma}\}
\quad(0<|\delta|\le1/n)
\tag{28.11}
\]
对单个首项成立；有限个端点求和也成立。这个小区间上的 \(L^1\) 贡献为 \(O_J(n^{-1})\)，因为 \(\gamma_\sigma<1\)。在距离至少 \(1/n\) 的区域，(28.9) 和已证总变差给 \(C_J n^{-1}\log^2(n+2)\) 的积分界。

最后处理二级项 \(O_J(l^{-2})\) 和余项 \(O_J(l^{-3})\)。在 \(l\le n/2\)，权重差乘 \(l^{-2}\) 的绝对和至多 \(C_J\log(n+2)/n\)；在负频率边缘，(28.8) 除以额外的 \(l\asymp n\) 后至多 \(C_J/n\)；在正频率 \(l>n\)，即使使用增长权重也有
\(n^{-\gamma_\sigma}\sum_{l>n}l^{-2+\gamma_\sigma}=O_J(n^{-1})\)。
丢失的负频率尾也为 \(O_J(n^{-1})\)。固定三角多项式的差是 \(O_J(n^{-1})\)。故这些项不改变 (28.5)。

为补齐 (28.4) 的函数空间定义，\(U_n^-\) 的正频率平方尾受
\[
C_J n^{-2\gamma_\sigma}
\sum_{k>n} k^{-2+2\gamma_\sigma}\le C_J/n
\]
控制；\(\gamma_\sigma<1/2\) 正是这里所需条件。其余部分的平方和一致有界，证明 \(U_n^-\in L^2\) 和 (28.5) 第一行。证毕。

<a id="eg-dinf-f3-202"></a>

#### 命题 28.2（EG-DINF-F3-202）：实际双输入的完整加权替换

对固定 \(u>0\)，定义
\[
H_u(v)=v-2\arg(1+\tanh u\,e^{iv}),\quad
\phi_u(v)=H_u(v)-v,\quad
A_{u,\sigma}(v)=(\cosh u)^{-\sigma}
(1+\tanh u\,e^{iv})^{-\sigma}.
\]
则对 §23.1 中任意两个固定函数 \(F,H\)，
\[
\begin{split}
\langle D_\sigma(u)\iota_nF,\iota_nH\rangle
={}&\frac1{2\pi}\int_0^{2\pi}
A_{u,\sigma}(v)e^{in\phi_u(v)}
F(H_u(v)+\pi/2)\overline{H(v+\pi/2)}\,dv\\
&+O_{J,u}(\epsilon_n).
\end{split}
\tag{28.12}
\]
在第一行的积分中已经没有任何 \(n\) 依赖 Gamma 权重。常数允许依赖固定 \(u\)；本命题本身不宣称该余项可按全部 \(u=m\omega\) 一致求和。

**证明。** 对有限输入，精确公式 (23.25) 给
\[
\frac1{2\pi}\int A_{u,\sigma}e^{in\phi_u}
U_n^+[F](../README.md)\,
\overline{U_n^-[H](../README.md)}\,dv.
\tag{28.13}
\]
让输入的正 Fourier 截断趋于无穷。实际向量在 \(\ell^2\) 中收敛，而 \(D_\sigma(u)\) 酉。两种加权函数也在 \(L^2\) 中收敛；固定 \(u\) 时，\(H_u\) 是光滑圆周微分同胚，Jacobian 及其倒数均有界。因此 Cauchy–Schwarz 保证乘积积分在 \(L^1\) 中收敛，得到完整的 (28.13)。

关键的乘积替换采用以下恒等式（两个函数的角自变量仍各取 (28.13) 中的值）：
\[
U^+[F]\,\overline{U^-[H]}-F\overline H
=U^+[F](\overline{U^-[H]}-\overline H)
+(U^+[F]-F)\overline H.
\tag{28.14}
\]
第一项使用 \(\|U^+\|_\infty\) 和 \(U^-\) 的 \(L^1\) 差；第二项使用原函数 \(H\) 的一致有界性和 \(U^+\) 的 \(L^1\) 差。固定微分同胚只改变常数。即使两个奇点在同一个 \(v\) 上重合，此分解也控制乘积；没有把两个未经控制的奇性相乘。再用 \(A_{u,\sigma}\) 的一致有界性，即得 (28.12)。负 \(u\) 由酉伴随及交换两个输入取得。证毕。


### 28.3. 驻点、半相位和双端点相位

<a id="eg-dinf-f3-203"></a>

#### 引理 28.3（EG-DINF-F3-203）：带纯虚幂的单侧二次驻相

若 \(\beta\) 位于固定实紧集，\(\kappa_0>0\)，且 \(\chi\in C_c^\infty([0,\infty))\) 在零点附近等于一，则
\[
\int_0^\infty \chi(s)s^{i\beta}e^{\pm in\kappa_0 s^2}\,ds
=\frac12\Gamma\!\left(\frac{1+i\beta}{2}\right)
e^{\pm i\pi(1+i\beta)/4}
(n\kappa_0)^{-(1+i\beta)/2}+O_M(n^{-M}).
\tag{28.15}
\]
一般光滑单侧幅度的常数项乘以上式，减掉常数项后的余量为 \(O(n^{-1})\)，常数在所述紧集上统一。若相位为
\(\phi(0)\pm\kappa_0 s^2+O(s^3)\) 且是非退化驻点，同样成立，首项再乘 \(e^{in\phi(0)}\)。

**证明。** 先把 \(x=s^2\) 代入，并使用带正阻尼的 Gamma–Laplace 积分；其幂的实部为 \(1/2>0\)。远离零点的补项经任意多次分部积分后可取阻尼趋零，证明第一式。这正是引理 23.2 的证明对半整数实部的同一应用，所需可积性仍成立。对一般幅度先做两阶 Taylor 展开：一次项对应 \(x^{i\beta/2}\)，其积分为 \(O(n^{-1})\)；二阶余项可先截于 \(s=n^{-1/2}\)，近段绝对积分为 \(O(n^{-3/2})\)，远段用 \((2in\kappa_0 s)^{-1}\partial_s\) 两次分部积分得到同阶界。固定阶光滑导数及 \(\beta\) 范围保证常数一致。一般非退化相位用保留符号的光滑坐标
\(y=\operatorname{sgn}(s)\sqrt{|\phi(s)-\phi(0)|/\kappa_0}\)
化成精确二次式；Jacobian 在零点为一，首项系数不变。证毕。

固定非驻点处的单侧纯虚幂积分为 \(O_J(n^{-1})\)。证明是以相位为局部坐标后，使用引理 23.2 的 \(d=0\) 公式；在零指数时也包含普通跳跃的端点项。因而一个固定 \(u\) 的全部非驻相端点不能产生 \(n^{-1/2}\) 级主项。

<a id="eg-dinf-f3-204"></a>

#### 引理 28.4（EG-DINF-F3-204）：实际临界几何

在 \(u=\omega\) 时，\(\tanh u=3/5\)。\(\phi_\omega\) 的两个驻点为
\[
v_+=\pi/2+t_0,\qquad v_-=2\pi-v_+.
\]
直接微分给
\[
\begin{array}{c|cc}
 &v_+&v_-\\ \hline
\phi_\omega&-\theta_0&\theta_0\\
\phi_\omega''&3/2&-3/2\\
H_\omega+\pi/2&\xi_2&\xi_1\\
v+\pi/2&\xi_3&\xi_4\\
A_{\omega,\sigma}&e^{-i\sigma t_0}&e^{i\sigma t_0}
\end{array}
\tag{28.16}
\]
两个驻点处 \(H_\omega'=1\)。

**核算。** 写 \(t=3/5\)。有
\[
H_\omega'(v)=\frac{1-t^2}{1+2t\cos v+t^2},
\]
所以驻点条件是 \(\cos v=-t\)。代入即可得上述各项；在 \(v_+\)，
\(\arg(1+te^{iv_+})=t_0\) 且
\(\cosh\omega\,|1+te^{iv_+}|=1\)。相位二次系数故为 \(\kappa_0=3/4\)；此处 \(\kappa_0\) 与 (1.1) 的 \(\kappa=1-c\) 不同。

<a id="eg-dinf-f3-205"></a>

#### 定理 28.5（EG-DINF-F3-205）：一个实际源项的非零半相位

令
\[
\mathcal S_n(\sigma)
=\langle D_\sigma(\omega)\iota_nH_+,e_n\rangle.
\]
则在 \(J\) 上一致地
\[
\mathcal S_n(\sigma)
=2n^{-1/2}\operatorname{Re}
\left\{C_{\rm src}(\sigma)e^{-in\theta_0}
n^{-i\psi(\sigma)/2}\right\}
+O_J(\epsilon_n),
\tag{28.17}
\]
其中
\[
C_{\rm src}
=\frac{D}{4\pi}\,
\kappa_0^{-1/2-i\psi/2}
\Gamma\!\left(\frac{1+i\psi}{2}\right)
e^{\,\psi(\theta_0-\pi/4)}
e^{\,i\pi/4-i\sigma t_0}
(\sin\theta_0)^{-i\psi}.
\tag{28.18}
\]
此系数对每个 \(0<\sigma<1\) 都不为零。

**证明。** 对输出 \(e_0\)，(28.12) 化为只有输入 \(H_+\) 的积分。在 \(v_+\) 的局部坐标 \(s=v-v_+\) 下，输入位于 \(\xi_2+s+O(s^2)\)。它只在 \(s<0\) 非零，且由 (23.4)—(23.5)，首项是
\[
D e^{\pi\psi/2}M_2(0)|s|^{i\psi},\qquad
M_2(0)=e^{\psi(\theta_0-\pi/2)}
(\sin\theta_0)^{-i\psi}.
\]
于是引理 28.3 的指数是 \(\beta=\psi\)，不是 \(2\psi\)。将
\(A(v_+)=e^{-i\sigma t_0}\)、归一化测度 \(1/(2\pi)\) 和单侧积分的因子 \(1/2\) 全部保留，正好得到 (28.18)。另一个驻点贡献为其共轭：模型族满足
\(H_+(\pi-\xi)=\overline{H_+(\xi)}\)，实际积分在 \(v\mapsto2\pi-v\) 下也变成共轭。非驻点贡献为 \(O(n^{-1})\)，实际权重替换误差由 (28.12) 给 \(O(\epsilon_n)\)。

非零性可由 Gamma 乘积恒等式
\[
\left|\Gamma\!\left(\frac12+iy\right)\right|^2
=\frac{\pi}{\cosh(\pi y)}>0
\tag{28.19}
\]
直接核准（NIST DLMF 5.4.4，取 \(y=\psi/2\)）；其余因子都非零。证毕。

这个真实源项只含半个参数对数相位。它不能单独代替完整逆角 \(d_n-D\) 的主项。

<a id="eg-dinf-f3-206"></a>

#### 定理 28.6（EG-DINF-F3-206）：实际双输入的完整临界系数

对 §23.1 中任意两个纯模型函数 \(F=m_Fg,H=m_Hg\)，令
\[
\mathfrak b(F,H)
=m_{F,+}m_{H,0}+m_{F,0}m_{H,-},
\tag{28.20}
\]
\[
\mathcal C(\sigma)
=\frac{\Gamma(1/2+i\psi)}{4\pi}
\kappa_0^{-1/2-i\psi}
e^{\,i\pi/4-i\sigma t_0}
e^{\,\psi(2\theta_0-3\pi/2)}
(\sin\theta_0)^{-2i\psi}.
\tag{28.21}
\]
则在 \(J\) 上一致地
\[
\langle D_\sigma(\omega)\iota_nF,\iota_nH\rangle
=2n^{-1/2}\operatorname{Re}
\left\{\mathfrak b(F,H)\mathcal C(\sigma)
e^{-in\theta_0}n^{-i\psi}\right\}
+O_J(\epsilon_n).
\tag{28.22}
\]
这里允许 \(\mathfrak b(F,H)=0\)；但 \(\mathcal C\ne0\)。

**证明。** 在 \(v_+\)，输入端点是 \(\xi_2\)，指数 \(+\psi\)；输出端点是 \(\xi_3\)，指数 \(-\psi\)，取共轭后亦贡献 \(+\psi\)。所以乘积指数是 \(2i\psi\)。两者的左右模因子
\(e^{-(\pi\psi/2)\operatorname{sgn}s}\) 和
\(e^{+(\pi\psi/2)\operatorname{sgn}s}\) 精确抵消。
左侧常数乘数是 \(m_{F,+}m_{H,0}\)，右侧是
\(m_{F,0}m_{H,-}\)；两个半侧二次积分相同，故相加为 (28.20)。
又 \(M_2(0)\overline{M_3(0)}=M_2(0)^2\)。
在 (28.15) 中取 \(\beta=2\psi\)，连同 \(A(v_+)\) 即给 (28.21)。所有纯模型乘数在 \(\xi\mapsto\pi-\xi\) 下不变且为实数，所以第二个驻点为共轭贡献。余项与 (28.17) 同样控制。非零性由 (28.19) 取 \(y=\psi\) 得出。证毕。

对 \(u=-\omega\)，用
\[
\langle D_\sigma(-\omega)\iota_nF,\iota_nH\rangle
=\overline{\langle D_\sigma(\omega)\iota_nH,\iota_nF\rangle}
\tag{28.23}
\]
即可；必须交换有序输入，不能把 \(\mathfrak b(F,H)\) 当作对称函数。

<a id="eg-dinf-f3-207"></a>

#### 命题 28.7（EG-DINF-F3-207）：固定高频中的实际支撑消失

固定整数 \(m\ge2\)。正频率 \(D_\sigma(m\omega)\) 的两个驻点输入角均严格在 \(E_+\) 内，输出角均严格在 \(E_-\) 内；这些位置与 \(\sigma\) 无关。故
\[
\begin{split}
\langle D_\sigma(m\omega)\iota_nR_+,\iota_nH\rangle
&=O_{J,m}(\epsilon_n),\\
\langle D_\sigma(m\omega)\iota_nF,\iota_nR_-\rangle
&=O_{J,m}(\epsilon_n),
\end{split}
\tag{28.24}
\]
对固定模型族中任意 \(F,H\) 成立。输入为 \(H_-\) 或输出为 \(H_+\) 时也有同一消失结论。临界频率 \(m=1\) 时，
\[
\langle D_\sigma(\omega)\iota_nR_+,\iota_nH_+\rangle
,\quad
\langle D_\sigma(\omega)\iota_nH_-,\iota_nR_-\rangle
=O_J(\epsilon_n).
\tag{28.25}
\]

**证明。** 对 \(t=\tanh(m\omega)\)，驻点仍由 \(\cos v=-t\) 给出。设 \(t_m=\arcsin t\)。正、负半圆驻点的输入角分别为
\(\pi-t_m,t_m\)，输出角分别为 \(\pi+t_m,2\pi-t_m\)。
因 \(t_0<t_m<\pi/2\)，两个输入角在 \(E_+\) 内，两个输出角在 \(E_-\) 内。所列函数在相应驻点的固定邻域恒为零；余下积分只有非驻相的端点和光滑区，分别为 \(O(n^{-1})\) 与任意阶小量。再用 (28.12)。式 (28.25) 则由 (28.20) 的两项都为零得到。证毕。

### 28.4. 参数导数：只消费已经证明的实小量

对固定 \(u\) 和固定模型函数族，(28.12)、(28.17)、(28.22)、(28.24)—(28.25) 的差函数均在 \(J\) 内任意固定较小区间的共同复邻域上有一致有界全纯延拓。具体地，§15 的实际 \(D_z(u)\) 已有共同有界延拓；模型端点指数 \(\lambda_j(z)\) 全纯，取足够小的复邻域使 \(|\Im\lambda_j(z)|<1/4\)，即可用 \(|s|^{-1/4}\) 的平方可积支配证明各模型向量是全纯的 \(L^2\) 值函数。有限平移 \(\iota_n\) 是收缩。第二变量通过
\(\overline{H_{\bar z}}\) 的锐共轭作全纯化，不对复参数使用反全纯的内积记法。

显式主项也在同一复邻域全纯且一致有界：其可能的 \(n^{|\Im\psi(z)|}\) 增长被 \(n^{-1/2}\) 吸收，Gamma 因子在该紧邻域无极点。实部式采用
\[
C(z)n^{-i\beta(z)}
+\overline{C(\bar z)}n^{i\beta(z)}
\]
的全纯延拓；不是对复 \(z\) 直接取实部。

因此，§22 已证的单对数传递作用于实轴差 \(O_J(\epsilon_n)\)，当 \(1/2\in\operatorname{int}J\) 时给中心 \(\sigma=1/2\) 处差的导数
\[
O_J(\epsilon_n\log(n+2))
=o(n^{-1/2}\log n).
\tag{28.26}
\]
例如，(28.17) 可以真实地对参数求导，主对数来自
\(-i\psi'(\sigma)\log n/2\)；(28.22) 中则来自
\(-i\psi'(\sigma)\log n\)。这里
\[
\psi'(\sigma)=-\frac{(\log2)r}{\pi(1-r)},\qquad
\psi'(1/2)=-\frac{\log2}{\pi}\ne0.
\tag{28.27}
\]
本结论没有把实轴大 \(O\) 直接微分，也不需要证明两个带参数对数的无界角幅度之积有一致 \(L^\infty\) 界。

### 28.5. 实际源项的精确取消和普通能量的非零主项

以下固定 \(J\Subset(1/4,1)\)。设
\[
\begin{split}
x^{\mathrm b}&=\iota_nG-qD_\sigma(\omega)\iota_nH_+
-qD_\sigma(-\omega)\iota_nH_-,\\
z^{\mathrm b}&=\mathsf A_\sigma x^{\mathrm b},\qquad
V=\iota_nV_0,\qquad w=z^{\mathrm b}-V,\\
y&=Q_nx^{\mathrm b},\quad x=P_nx^{\mathrm b},\quad
\ell=P_nw,\quad \eta=e_n-\mathsf A_{n,\sigma}x .
\end{split}
\tag{28.28}
\]
实际几何级数恒等式 (24.29) 是
\[
w=c\sum_{k\ge1}q^kD_\sigma(k\omega)\iota_nR_+
+c\sum_{k\le-1}q^{|k|}D_\sigma(k\omega)\iota_nR_-.
\tag{28.29}
\]
全部级数按算子范数绝对收敛。

<a id="eg-dinf-f3-208"></a>

#### 命题 28.8（EG-DINF-F3-208）：任意次数的源项取消恒等式

定义普通能量
\[
\mathcal E_n=2\operatorname{Re}\langle x^{\mathrm b},V\rangle
-\langle x^{\mathrm b},z^{\mathrm b}\rangle.
\tag{28.30}
\]
它是实数，且
\[
\mathcal E_n
=\operatorname{Re}\langle x^{\mathrm b},V\rangle
-\operatorname{Re}\langle x^{\mathrm b},w\rangle.
\tag{28.31}
\]
对每个 \(n\) 精确地
\[
\mathcal J_n(x)
=\mathcal E_n+2\operatorname{Re}\langle y,w\rangle
-\langle\mathsf A_\sigma y,y\rangle.
\tag{28.32}
\]

**证明。** \(z^{\mathrm b}=\mathsf A_\sigma x^{\mathrm b}\) 且 \(\mathsf A_\sigma\) 自伴，故
\(\langle x^{\mathrm b},z^{\mathrm b}\rangle\) 为实数，给出 (28.31)。由 \(P_{\le0}V_0=e_0\)，
\[
P_nV=e_n
\]
是每个 \(n\) 的精确身份，丢失的 \(k<-n\) 不影响它。因此
\[
\langle y,V\rangle
=\langle Q_nx^{\mathrm b},V\rangle
=\langle x^{\mathrm b},Q_nV\rangle
=\langle x^{\mathrm b},V\rangle-\langle x^{\mathrm b},e_n\rangle.
\tag{28.33}
\]
将此式代入 §24.8.4 的精确变分展开，得到 (28.32)。第一变量线性只决定伴随移位的位置，不改变该恒等式。

特别地，(28.17) 的实际单源半相位包含在
\(\langle x^{\mathrm b},e_n\rangle\) 内；它与
\(\langle y,V\rangle\) 中的相应项精确相消。这里不是渐近抵消，也不是把单源项估计成更小量。证毕。

<a id="eg-dinf-f3-209"></a>

#### 定理 28.9（EG-DINF-F3-209）：普通能量的非零双端点主项

令
\[
C_{\mathcal E}(\sigma)=-4cqD^2\,\mathcal C(\sigma),
\qquad
\Phi_n(\sigma)=n\theta_0+\psi(\sigma)\log n .
\tag{28.34}
\]
则
\[
\boxed{\quad
\mathcal E_n(\sigma)
=D(\sigma)+2n^{-1/2}
\operatorname{Re}\{C_{\mathcal E}(\sigma)e^{-i\Phi_n(\sigma)}\}
+o_J(n^{-1/2}) .
\quad}
\tag{28.35}
\]
小 \(o\) 对 \(\sigma\in J\) 一致。\(C_{\mathcal E}(\sigma)\ne0\) 对全部 \(\sigma\in J\) 成立。

**证明。** 先计算 (28.31) 第一项。\(G\) 只有非正 Fourier 次数，而 \(V_0\) 只有非负次数，且 \(V_{0,0}=1\)。故
\[
\langle\iota_nG,\iota_nV_0\rangle=D
\tag{28.36}
\]
对每个 \(n\) 都精确成立。由 (28.20) 的乘数表，
\[
\mathfrak b(H_+,V_0)=\mathfrak b(V_0,H_-)=cD^2.
\]
应用 (28.22)—(28.23)，得到
\[
\operatorname{Re}\langle x^{\mathrm b},V\rangle
=D-4cqD^2 n^{-1/2}
\operatorname{Re}\{\mathcal C e^{-i\Phi_n}\}
+O_J(\epsilon_n).
\tag{28.37}
\]

现在计算 \(\langle x^{\mathrm b},w\rangle\)。中央 \(G\) 与 \(w\) 的 \(k=1,-1\) 项分别由
\[
\mathfrak b(R_+,G)=\mathfrak b(G,R_-)=D^2
\]
控制，共给
\[
4cqD^2 n^{-1/2}\operatorname{Re}\{\mathcal C e^{-i\Phi_n}\}.
\tag{28.38}
\]
中央 \(G\) 与每个固定 \(|k|\ge2\) 的项由 (28.24) 为 \(o_J(n^{-1/2})\)。

为了覆盖整个几何展开，逐类处理 \(x^{\mathrm b}\) 的两个外频率。把 \(j=1,-1\) 分别记作 \(H_j=H_+,H_-\)。

* 当 \(k=j\) 时，酉群合并后是
  \(\langle\iota_nH_j,\iota_nR_j\rangle\)。
  完整模型内积为零，因为两个函数支撑不交；丢失的 \(l<-n\) 尾由 \(|(H_j)_l|+|(R_j)_l|\le C_J/(1+|l|)\) 控制为 \(O_J(n^{-1})\)。
* \(j=1,k\ge2\) 时，交换共轭后是
  \(\langle D_\sigma((k-1)\omega)\iota_nR_+,\iota_nH_+\rangle\)。
  \(k=2\) 用 (28.25)，\(k\ge3\) 用 (28.24)，均为 \(o_J(n^{-1/2})\)。
* \(j=-1,k\le-2\) 时，交换酉因子后是
  \(\langle D_\sigma((|k|-1)\omega)\iota_nH_-,\iota_nR_-\rangle\)。
  同样分别由 (28.25)、(28.24) 控制。
* \(j=1,k\le-1\) 时，是正频率 \((|k|+1)\omega\) 的
  \(H_+,R_-\) 有序配对；输出 \(R_-\) 在驻点邻域为零。
* \(j=-1,k\ge1\) 时，交换共轭后是正频率 \((k+1)\omega\) 的
  \(R_+,H_-\) 有序配对；输入 \(R_+\) 在驻点邻域为零。

这列出了全部外频率项，且保留了每次酉移位后的有序输入。

固定频率的小 \(o\) 还需送入无限和。这里不使用 (28.12) 的未控制高频常数。对任意固定 \(L\ge1\)，定理 23.8 的实际加权界给
\[
\sup_{\sigma\in J}\sum_{|k|>M}
q^{|k|}
\left|\left\langle
D_\sigma((k-j)\omega)\iota_nF,\iota_nH
\right\rangle\right|
\le C_{J,L}M^{-L}n^{-1/2},
\quad j\in\{-1,0,1\}.
\tag{28.39}
\]
在这里 \(F,H\) 取前述固定有限族；\(q^{|k|}\le q^{-|j|}q^{|k-j|}\)，且 \(1+|k-j|\) 与 \(1+|k|\) 在该尾部相当。先令 \(M\) 固定并对有限和用 (28.24)—(28.25)，再令 \(M\to\infty\)，得到整个余和为一致的 \(o_J(n^{-1/2})\)。于是
\[
\operatorname{Re}\langle x^{\mathrm b},w\rangle
=4cqD^2 n^{-1/2}
\operatorname{Re}\{\mathcal C e^{-i\Phi_n}\}
+o_J(n^{-1/2}).
\tag{28.40}
\]
(28.37) 减 (28.40) 即得 (28.35)。因为 \(c,q,D>0\) 且 \(\mathcal C\ne0\)，其系数非零。证毕。

<a id="eg-dinf-f3-210"></a>

#### 推论 28.10（EG-DINF-F3-210）：普通能量的真实参数对数主项

取 \(1/2\in\operatorname{int}J\)。在 \(\sigma=1/2\)，(28.35) 的余项可求导为
\(o(n^{-1/2}\log n)\)。因此
\[
\mathcal E_n'
=D'+2n^{-1/2}\operatorname{Re}
\left\{\bigl(C_{\mathcal E}'-i\psi' C_{\mathcal E}\log n\bigr)
e^{-i\Phi_n}\right\}
+o(n^{-1/2}\log n).
\tag{28.41}
\]

**证明。** (28.28)—(28.31) 在共同复邻域上有一致有界全纯延拓。实际 \(D_z(k\omega)\) 的界对 \(k\) 一致；\(|q(z)|<1\) 在较小共同复域上成立，所以全部几何级数正常收敛。模型向量的全纯 \(L^2\) 延拓已经在 §28.4 核准。实部通过锐共轭对称化延拓。
若 (28.35) 的实轴余量写成 \(n^{-1/2}e_n\)，其中 \(e_n\to0\)，§22 传递给
\[
C n^{-1/2}e_n\{1+\log(n^{1/2}/e_n)\}
=o(n^{-1/2}\log n);
\]
当 \(e_n=0\) 时由解析唯一性处理。这正好允许微分 (28.35)。证毕。

### 28.6. 完整有限逆的精确剩余量

<a id="eg-dinf-f3-211"></a>

#### 命题 28.11（EG-DINF-F3-211）：完整剩余量与原、对偶夹逼

每个 \(n\) 都有精确等式
\[
d_n=\mathcal E_n+\mathcal T_n,
\tag{28.42}
\]
\[
\mathcal T_n
=2\operatorname{Re}\langle y,w\rangle
-\langle\mathsf A_\sigma y,y\rangle
+\langle\mathsf A_{n,\sigma}^{-1}\eta,\eta\rangle,
\qquad
\eta=-\ell+P_n\mathsf A_\sigma y.
\tag{28.43}
\]
而且
\[
\begin{split}
\mathcal E_n+2\operatorname{Re}\langle y,w\rangle
-\langle\mathsf A_\sigma y,y\rangle
\ \le\ d_n\ \le\
\mathcal E_n+2\operatorname{Re}\langle y,w\rangle
+\langle\mathsf A_\sigma^{-1}\ell,\ell\rangle .
\end{split}
\tag{28.44}
\]
在 \(J_0\) 上，已经严格知道 \(\mathcal T_n=O_{J_0}(n^{-1/2})\)；但本节尚未证明其同相平均趋零、存在极限或小于 (28.34) 的非零系数。

**证明。** (19.5) 的完成平方身份与 (28.32) 给 (28.42)—(28.43)，也给 (28.44) 左侧。右侧采用 (19.6) 的对偶变分式。向量 \(z^{\mathrm b}-\ell\) 可行，因为
\(P_n(z^{\mathrm b}-\ell)=e_n\)。其能量是
\[
\begin{split}
\langle\mathsf A_\sigma^{-1}(z^{\mathrm b}-\ell),
z^{\mathrm b}-\ell\rangle
&=\langle x^{\mathrm b},z^{\mathrm b}\rangle
-2\operatorname{Re}\langle x^{\mathrm b},\ell\rangle
+\langle\mathsf A_\sigma^{-1}\ell,\ell\rangle\\
&=\mathcal E_n+2\operatorname{Re}\langle y,w\rangle
+\langle\mathsf A_\sigma^{-1}\ell,\ell\rangle.
\end{split}
\]
第二个等号使用
\(\langle x^{\mathrm b},\ell\rangle
=\langle P_nx^{\mathrm b},w\rangle
=\langle x^{\mathrm b}-y,w\rangle\)。
这给右侧夹逼。

最后，(24.31) 给 \(\|y\|+\|\ell\|+\|\eta\|=O(n^{-1/4})\)，各算子及所需逆一致有界，所以两个平方项是 \(O(n^{-1/2})\)。
\(\langle y,w\rangle\) 则不能只用这个范数界：应使用
\(\langle y,z^{\mathrm b}\rangle=O(n^{-1/2})\) 的 (24.35)，并由
(28.33)、(24.33)，以及 (28.22)—(28.23)、(28.36) 所给出的完整配对界，得
\(\langle y,V\rangle=O(n^{-1/2})\)，两者相减才得到所需界。证毕。

#### 完整 F3 的最弱剩余消费者之一

定义实际剩余能量的同相二进区间平均
\[
T_N(\sigma)=\frac1N\sum_{n=N}^{2N-1}
\sqrt n\,\mathcal T_n(\sigma)e^{-i\Phi_n(\sigma)}.
\tag{28.45}
\]
(28.35) 给出已经严格确定的普通能量平均：
\[
\frac1N\sum_{n=N}^{2N-1}
\sqrt n\,(\mathcal E_n-D)e^{-i\Phi_n}
\longrightarrow \overline{C_{\mathcal E}(\sigma)}
\quad\hbox{在 \(J\) 上一致}.
\tag{28.46}
\]
证明是把主项展开成一个常数项和
\(C_{\mathcal E}e^{-2in\theta_0}n^{-2i\psi}\)；因为 \(e^{-2i\theta_0}\ne1\)，对几何相位作 Abel 求和给后者的平均 \(O_J(N^{-1})\)，一致小 \(o\) 也可平均。

因此，若将来能证明 \(T_N\to t(\sigma)\) 在固定中心实邻域上一致、\(t\) 连续，并且
\[
\overline{C_{\mathcal E}(1/2)}+t(1/2)\ne0,
\tag{28.47}
\]
则完整实际 \(d_n-D\) 的相同平均收敛到非零函数值。一个更强但便于证书化的充分条件是
\[
|t(1/2)|<|C_{\mathcal E}(1/2)|.
\tag{28.48}
\]
本节不把 (28.47) 或 (28.48) 标为已证。§29 的条件归约负责从实际平均极限连接到归一化响应的正 limsup；本节提供的精确接口是 (28.42)、(28.46) 及准确的实际剩余量 (28.43)。

正性本身不够：\(\mathcal T_n\) 含符号不定的
\(2\operatorname{Re}\langle y,w\rangle\)，而且两个非负平方项也可能通过不同端点间的实际 \(D_\sigma(\omega)\) 耦合携带同阶同相振荡。现有 \(O(n^{-1/2})\) 的常数没有证明小于 (28.48) 的阈值。

### 28.7. 第三种机制：三频率逆的实际 Schur 身份

前述固定频率计算的机制是实际全 Fourier 积分与 Mellin 驻相；§28.5–§28.6 的机制是原/对偶能量和源项的精确取消。这里另核准有限压缩与三频率全空间逆的 Schur 机制，检查能否避开移动锐投影的同阶余量。

令 \(U=D_\sigma(\omega)\)，并设
\[
\varsigma=\frac{(1-r)^2}{1+r},\qquad
\mathsf H=(1+r)I-q(U+U^*),\qquad
v_n=Q_n(U+U^*)e_n.
\]
由 (19.4)，\(\mathsf A_\sigma^{-1}=\varsigma^{-1}\mathsf H\)，并且
\[
(1-q)^2I\le\mathsf H\le(1+q)^2I.
\]
于是 \(Q_n\mathsf H Q_n\) 在 \(Q_n\mathscr H\) 上有有界逆。实际有限角满足精确等式
\[
\boxed{\quad
\varsigma d_n
=1+r-2q\,\operatorname{Re}\langle Ue_n,e_n\rangle
-q^2\left\langle
(Q_n\mathsf H Q_n)^{-1}v_n,v_n
\right\rangle.
\quad}
\tag{28.49}
\]
这是对 (19.6) 的可行向量 \(e_n+Q_nz\) 完成平方，或对
\(\varsigma^{-1}\mathsf H\) 按 \(P_n,Q_n\) 做 Schur 补，交叉块
\(Q_n\mathsf H P_ne_n=-qv_n\) 给出最后一项。该逆仍是原实际半线上的压缩逆。

其中显式对角乘子没有参数对数主相位。直接对光滑幅度使用 (28.16) 的两个驻点，可得
\[
\langle Ue_n,e_n\rangle
=(\pi\kappa_0 n)^{-1/2}
\cos(n\theta_0+\sigma t_0-\pi/4)+O_J(n^{-1}),
\tag{28.50}
\]
\[
\partial_\sigma\langle Ue_n,e_n\rangle
=-t_0(\pi\kappa_0 n)^{-1/2}
\sin(n\theta_0+\sigma t_0-\pi/4)+O_J(n^{-1}).
\tag{28.51}
\]
这里第二式也可直接对精确积分的光滑幅度求导：相位独立于 \(\sigma\)，幅度及导数有统一的任意固定阶角导数。所需 \(O(n^{-1})\) 已由 §28.3 的二次驻相证明覆盖；不调用更强余项。

因此三频率身份确实把本次记录对数响应的未知部分定位到 (28.49) 的实际 \(Q_n\) 压缩逆二次型。它没有自动消去这个未知量，也没有把其逆替换成模型 Schur 函数。

本次记录检查了进一步的边界缩放路线：F2 给出的临界残差范数为 \(O(n^{-1/4})\)，所以其二次能量恰能处于 \(n^{-1/2}\) 主阶。把它乘 \(n^{1/4}\) 后，向量不再是 §12 强极限所允许的固定输入；它会涉及 \(j-n\) 为 \(O(\sqrt n)\) 的移动窗口和两个不同端点的调制。因此，固定输入的强收敛或原来固定词长极限都不能直接用于这个逆二次型。

若走此路线，至少要建立实际移动窗口中压缩逆的极限并控制归一化残差的全部质量；还要支付不同端点被 \(D_\sigma(\omega)\) 联络后的交叉项。一个单端点范数的平方极限不能据此推出两个端点的同相 Fourier 系数为零。当前没有完成这个附加定理。较弱且直接连接 F3 的准确待证任务仍可采用 (28.45)—(28.48)，无需把完整逐点展开强加为前件。

### 28.8. 非抵消预算检查和数值诊断的边界

#### 严格预算检查

本次记录已知的三类平方或交叉量，均只能严格写成 \(O(n^{-1/2})\)。在中心参数，实际算子的精确范数界是
\[
1-\frac{2\sqrt2}{3}\le\mathsf A_{1/2}
\le1+\frac{2\sqrt2}{3},\qquad
\|\mathsf A_{1/2}^{-1}\|\le9+6\sqrt2.
\tag{28.52}
\]
它们来自实际乘子范围，不是数值拟合。把这些界与已有残差大 \(O\) 常数合并，只能得到一个有限常数，尚不能证明剩余同相平均小于 (28.48) 的明确阈值。原、对偶正性分别控制 (28.44) 两端的平方项，但没有固定公共交叉项的相位和符号。因而这次检查没有产生严格非抵消证书。

#### 仅作相位核对的 Num

显式系数 (28.18)、(28.21)、(28.34) 在 \(\sigma=1/2\) 的普通浮点评估为
\[
\begin{split}
C_{\rm src}&\approx0.7177440911+0.2835031168\,i,\\
\mathcal C&\approx0.1196420192+0.0358910470\,i,\\
C_{\mathcal E}&\approx-2.3012656162-0.6903497022\,i.
\end{split}
\]
这些小数没有区间误差证书；非零性的证明是 (28.19)，不依赖浮点数。普通能量的振幅 \(2|C_{\mathcal E}|\) 约为 \(4.80516645\)；改用正相位 \(e^{i\Phi_n}\) 后其系数角约为 \(2.85014781\)。


这些显式系数的计算源码完整置于附录 C.5。真实有限 Gram 逆的固定设计矩阵、窗口和复跑记录见 §27.3：其主项拟合振幅约为 \(4.899670\)，正相位系数角约为 \(2.776811\)。这组 Num 与普通能量的显式系数接近而不相同，不能据此删除完整 \(\mathcal T_n\)。本文不将探索性截断 Fourier 配对用作定理的输入。

## 29. 二进区间相位平均与 F3 的较弱充分输入

本节证明完整实际相位平均到中心响应的条件归约。其前件仍须研究；本节没有把平均的一致收敛或非零性作为已知事实。

### 29.1 多项式复增长下的导数消失

<a id="eg-dinf-f3-301"></a>

**引理 29.1（EG-DINF-F3-301）。** 设 \(x_*\in\mathbb R\)，\(\Omega=\{z:|z-x_*|<r\}\)，\(0<h<r\)，\(J=[x_*-h,x_*+h]\)。令 \(F_N\) 在 \(\Omega\) 全纯，且存在固定 \(C>0,K\ge0\)，使对全部 \(N\ge2\)
\[
\sup_\Omega |F_N|\le C N^K.
\tag{29.1}
\]
若 \(F_N|_J\) 一致收敛，则
\[
F_N'(x_*)=o(\log N).
\tag{29.2}
\]
此处实区间上的极限只须连续，不要求另有全纯延拓。常数只依赖所选圆盘、内实区间和增长预算。

**证明。** 极限记为 \(F\in C(J;\mathbb C)\)。给定 \(\varepsilon>0\)，存在复系数多项式 \(P_\varepsilon\)，使
\(\sup_J|F-P_\varepsilon|<\varepsilon\)。为完整说明这一近似，可将 \(J\) 仿射变为 \([0,1]\)，使用 Bernstein 多项式
\[
P_m(x)=\sum_{j=0}^m F(j/m){m\choose j}x^j(1-x)^{m-j}.
\]
对每个固定 \(\delta>0\)，将和式分为 \(|j/m-x|\le\delta\) 与其补集。前者误差由 \(F\) 的一致连续性模控制；后者用二项分布的方差 \(x(1-x)/m\le1/(4m)\) 得到不超过 \(\|F\|_\infty/(2m\delta^2)\) 的误差。先定 \(\delta\) 再令 \(m\to\infty\)，即得所需一致近似；实部、虚部同时适用。

对充分大 \(N\)，令 \(H_N=F_N-P_\varepsilon\)，则 \(\sup_J|H_N|\le2\varepsilon\)。固定多项式在圆盘上有界，故
\[
\sup_\Omega |H_N|\le C_\varepsilon N^{K+1}.
\]
令 \(r_0=\min(r/2,h)\)，先把全纯函数限制到半径 \(r_0\) 的同心圆盘，再把实最大值限制到其中的区间 \([x_*-r_0/2,x_*+r_0/2]\subset J\)。这样内区间半长恰为所用圆盘半径的一半，符合主稿定理 22.2 的准确假设。应用该单对数解析传递，得
\[
|H_N'(x_*)|
\le C_{r,h}\,2\varepsilon
\left[1+\log\frac{C_\varepsilon N^{K+1}}{2\varepsilon}\right]
\]
（若实际实最大值更小，可用 \(x\mapsto x[1+\log(M/x)]\) 在 \(0<x\le M\) 上的单调性；零最大值时恒等定理直接给出结论）。因此
\[
\limsup_{N\to\infty}\frac{|F_N'(x_*)|}{\log N}
\le2C_{r,h}(K+1)\varepsilon.
\]
\(P_\varepsilon'(x_*)/\log N\to0\)，而 \(\varepsilon\) 任意，得到 (29.2)。证毕。

### 29.2 对实际角元的相位平均归约

固定 \(x_*=\sigma_*=1/2\)。采用主稿 \(p=2\) 的实际角元 \(d_n\)、闭式 \(D=D_2\)、响应 \(\rho_n\)，以及 F2 已证的 \(J_0=[3/8,5/8]\) 上无对数函数值界与中心导数界。取足够小的固定圆盘 \(\Omega=\{z:|z-\sigma_*|<r\}\) 及对称实区间 \(J=[\sigma_*-h,\sigma_*+h]\subset J_0\)，其中 \(0<h<r\)，使主稿 §15.2 的全部 \(d_n,D\) 在 \(\Omega\) 全纯且一致有界。令
\[
\theta=2\arcsin(3/5),\qquad
\psi(\sigma)=-\frac1{2\pi}\log(1-2^{-2\sigma}).
\tag{29.3}
\]
实对数在 \(\Omega\) 中延为固定全纯支路；缩小圆盘可保证其存在。于是
\[
0<\theta<\pi,\qquad
\psi_*=\frac{\log2}{2\pi},\qquad
\psi_*'=-\frac{\log2}{\pi}\ne0.
\tag{29.4}
\]
对整数 \(N\ge2\)，定义由**完整实际角元**组成的复平均
\[
S_N(\sigma)=\frac1N\sum_{n=N}^{2N-1}
\sqrt n\,[d_n(\sigma)-D(\sigma)]\,
\exp\{-i[n\theta+\psi(\sigma)\log n]\}.
\tag{29.5}
\]
所有平方根和 \(\log n\) 都是正整数的实值，因此每个 \(S_N\) 在 \(\Omega\) 全纯。

<a id="eg-dinf-f3-302"></a>

**定理 29.2（EG-DINF-F3-302；Thm-CON；F3 的区间平均充分条件）。** 若存在连续函数 \(s:J\to\mathbb C\)，使
\[
\lim_{N\to\infty}\sup_{\sigma\in J}|S_N(\sigma)-s(\sigma)|=0,
\tag{29.6}
\]
则实际归一化响应满足
\[
\lim_{N\to\infty}\frac1N\sum_{n=N}^{2N-1}
\frac{\sqrt n}{\log n}\rho_n(\sigma_*)\,
e^{-i(n\theta+\psi_*\log n)}
=\frac{i\psi_*'(1-e^{i\theta})}{2D(\sigma_*)}\,s(\sigma_*).
\tag{29.7}
\]
特别地，若另有 \(s(\sigma_*)\ne0\)，则 F3 成立。令右端为 \(T_*\)，有
\[
\limsup_{n\to\infty}
\frac{\sqrt{n+1}}{\log(n+2)}|\rho_n(\sigma_*)|
\ge |T_*|>0.
\tag{29.8}
\]
更具体地，对任何 \(0<c<|T_*|\)，存在 \(N_c\)，使每个整数 \(N\ge N_c\) 的区间 \([N,2N)\) 至少有一个整数 \(n\) 满足 \(B_n\ge c\)。F2 同时给出有限的上极限。此定理对实际对象的应用仍携带尚未证明的 (29.6) 与非零条件；它没有声称这两个输入已成立。

**证明。** 记 \(\delta_n=d_n-D\)，\(\phi_n=n\theta+\psi_*\log n\)。F2 及 \(\sigma_*\) 处的实际正下界给出
\[
|\delta_n(\sigma_*)|\le Cn^{-1/2},\qquad
|\delta_n'(\sigma_*)|\le Cn^{-1/2}\log n
\quad(n\ge2).
\tag{29.9}
\]
共同复圆盘上的有界性及 \(\psi\) 的有界虚部给出
\[
\sup_\Omega|S_N|
\le C N^{1/2+\sup_\Omega|\operatorname{Im}\psi|}.
\]
由 (29.6) 与引理 29.1，
\[
S_N'(\sigma_*)=o(\log N).
\tag{29.10}
\]
对有限和逐项微分，不涉及无限求和交换：
\[
S_N'(\sigma_*)=
\frac1N\sum_{n=N}^{2N-1}\sqrt n\,\delta_n'(\sigma_*)e^{-i\phi_n}
-i\psi_*'\frac1N\sum_{n=N}^{2N-1}
\log n\,\sqrt n\,\delta_n(\sigma_*)e^{-i\phi_n}.
\tag{29.11}
\]
在 \(N\le n<2N\) 上，
\(\log n/\log N=1+O(1/\log N)\)。由 (29.9)，将第一和除以 \(\log N\) 后改为逐项除以 \(\log n\) 只产生 \(O(1/\log N)\)；第二和除以 \(\log N\) 后与 \(S_N(\sigma_*)\) 之差同样是 \(O(1/\log N)\)。因此
\[
U_N:=\frac1N\sum_{n=N}^{2N-1}
\frac{\sqrt n}{\log n}\delta_n'(\sigma_*)e^{-i\phi_n}
\longrightarrow i\psi_*'s(\sigma_*).
\tag{29.12}
\]
中心处把正分母展开，由 (29.9) 得
\[
\frac{d_n'}{d_n}
=\frac{D'}D+\frac{\delta_n'}D-\frac{D'}{D^2}\delta_n
+O(n^{-1}\log n).
\tag{29.13}
\]
系数 \(D,D'\) 在这里均取 \(\sigma_*\)。代入实际恒等式
\(2\rho_n=d_n'/d_n-d_{n+1}'/d_{n+1}\)，得
\[
\rho_n=\frac{\delta_n'-\delta_{n+1}'}{2D}
-\frac{D'}{2D^2}(\delta_n-\delta_{n+1})
+O(n^{-1}\log n).
\tag{29.14}
\]
乘以 \(\sqrt n/\log n\) 后，后两项在整个区间 \([N,2N)\) 上一致为
\(O(1/\log N)+O(N^{-1/2})\)，均趋零。

设 \(w_n=(\sqrt n/\log n)e^{-i\phi_n}\)。对 \(m\ge N+1\)，
\[
\frac{w_{m-1}}{w_m}
=e^{i\theta}
\left(\frac{m-1}{m}\right)^{1/2-i\psi_*}
\frac{\log m}{\log(m-1)}
=e^{i\theta}(1+O(N^{-1})).
\tag{29.15}
\]
由 (29.9)，每个 \(w_m\delta_m'\) 一致有界；故换元 \(m=n+1\) 后，上述权重误差的平均为 \(O(N^{-1})\)，两端各一个边界项的平均也为 \(O(N^{-1})\)。所以
\[
\frac1N\sum_{n=N}^{2N-1}w_n(\delta_n'-\delta_{n+1}')
=(1-e^{i\theta})U_N+o(1).
\tag{29.16}
\]
结合 (29.12)、(29.14)，得到 (29.7)。

记左边 (29.7) 的平均为 \(Z_N\)，则
\[
|Z_N|\le\max_{N\le n<2N}\frac{\sqrt n}{\log n}|\rho_n(\sigma_*)|.
\]
而
\[
\frac{B_n}{(\sqrt n/\log n)|\rho_n|}
=\sqrt{1+1/n}\frac{\log n}{\log(n+2)}
\longrightarrow1
\]
在上述增长区间一致成立（\(\rho_n=0\) 时用权重本身比较）。若 \(T_*\ne0\)，即可得每个充分大区间内的下界及 (29.8)。最后 \(1-e^{i\theta}\ne0\)、\(\psi_*'\ne0\)、\(D(\sigma_*)>0\)，故 \(s(\sigma_*)\ne0\) 正好保证 \(T_*\ne0\)。证毕。

### 29.3 这一归约减少了哪些开放输入

(29.6) 只要求一个完整实际角元的区间复平均有一致实参数极限，不要求逐个 \(d_n\) 的完整主项展开，不要求逐个余项的参数导数渐近，也不要求先证明相位在圆周上的稠密性。共同复解析性与已经完成的 F2 支付参数导数传递及所有相邻次数权重误差。

若实际逐点展开为
\[
d_n-D=n^{-1/2}\operatorname{Re}
\{A(\sigma)e^{i[n\theta+\psi(\sigma)\log n]}\}
+o_J(n^{-1/2}),
\]
则在足够正则的系数下通常预期 \(s=A/2\)；应用时仍需证明另一个相位的平均消失，不能仅从显示公式省略它。直接研究 (29.5) 可以绕过逐点展开这一更强前件。

现有 \(O(n^{-1/2})\) 角元界只说明 \(S_N\) 在实参数上有界，既不证明它收敛，也不证明任何非零极限。尤其含 \(n^{i\psi_*/2}\) 的慢相位在 \([N,2N)\) 的平均不因 \(N\to\infty\) 自动消失；完整有限逆中同阶项的重组仍须支付。因而本节是准确的条件进展，不是 F3 的完成。

## 30. F3 已得结论与准确剩余条件

### 30.1 已经支付的接口

本次记录没有证明或否定 §26 的实际 F3。新增的无条件结论是：§27 的有限角元与直接参数微分公式；§28 的完整 Gamma 加权替换、实际单源与双输入驻相系数、任意次数的源项取消、全部 Euler 频率下的普通能量主项及完整逆余量恒等式。§§27.4、29 给出具有明确开放前件的条件定理。它们解决了取得真实非零主项之后的参数导数、相邻抵消和无限量词，但不代替这个真实输入。

在本节统一使用 §28 的相位记号
\[
\Phi_n(\sigma)=n\theta_0+\psi(\sigma)\log n,
\quad \theta_0=2\arcsin(3/5),
\quad \psi(\sigma)=-\frac{\log(1-2^{-2\sigma})}{2\pi}.
\tag{30.1}
\]
§27 的 \(\Psi(\sigma)\) 与这里的 \(\psi(\sigma)\) 是同一函数；§27 另用小写 \(\psi\) 表示它在中心的值。以下 \(T_N\) 专指 (28.45) 的完整修正能量平均，响应平均采用 \(Z_N\)，避免混用。

### 30.2 一个已明确写出的完整实际剩余条件

固定足够小的中心对称区间 \(J\subset J_0\)，使其落在 §29 所选共同复邻域中。由 (28.42)—(28.43)，每个 \(n\) 精确地
\[
d_n=\mathcal E_n+\mathcal T_n,\qquad
\mathcal T_n=
2\operatorname{Re}\langle y,w\rangle-\langle\mathsf A_\sigma y,y\rangle
+\langle\mathsf A_{n,\sigma}^{-1}\eta,\eta\rangle .
\tag{30.2}
\]
这三个量使用实际物理半线、实际 \(P_n,Q_n\) 和完整有限逆。它们的统一 \(O(n^{-1/2})\) 预算已经支付，新的问题是其相位信息。

定义
\[
T_N(\sigma)=\frac1N\sum_{n=N}^{2N-1}
\sqrt n\,\mathcal T_n(\sigma)e^{-i\Phi_n(\sigma)} .
\tag{30.3}
\]
保留下面两个开放条件：

- **F3-audit_one：**存在连续 \(t:J\to\mathbb C\)，使 \(T_N\to t\) 在 \(J\) 上一致；
- **F3-audit_two：**\(\overline{C_{\mathcal E}(1/2)}+t(1/2)\ne0\)，其中 \(C_{\mathcal E}=-4cqD^2\mathcal C\) 已在 (28.21)、(28.34) 完全确定。

<a id="eg-dinf-f3-401"></a>

**推论 30.1（EG-DINF-F3-401；Thm-CON：完整修正的平均消费者）。** 若 F3-audit_one、F3-audit_two 成立，则 F3 成立，并且
\[
\limsup_{n\to\infty}B_n
\ge
\left|
\frac{i\psi'(1/2)(1-e^{i\theta_0})}{2D(1/2)}
\left(\overline{C_{\mathcal E}(1/2)}+t(1/2)\right)
\right|>0 .
\tag{30.4}
\]
对任何严格小于右端的正常数，所有充分大的整数 \(N\) 都能在 \([N,2N)\) 中找到满足对应下界的次数。

**证明。** (28.46) 及精确分解给出 §29 的实际平均
\[
S_N(\sigma)\longrightarrow
s(\sigma):=\overline{C_{\mathcal E}(\sigma)}+t(\sigma)
\quad\text{在 }J\text{ 上一致}.
\tag{30.5}
\]
显式 \(C_{\mathcal E}\) 连续，F3-audit_one 给 \(s\) 连续；F3-audit_two 给中心非零。现在逐项满足定理 29.2 的假设，故 (29.7)—(29.8) 直接给 (30.4) 及完整区间量词。证毕。

因此不必预设完整逐点渐近，也不必求出 \(t\) 的闭式。若能在证明 F3-audit_one 后给出
\[
|t(1/2)|<|C_{\mathcal E}(1/2)|,
\tag{30.6}
\]
也足以完成非抵消。反过来，在 F3-audit_one 已成立的前提下，若 F3 为假，推论必迫使
\(t(1/2)=-\overline{C_{\mathcal E}(1/2)}\)。这个条件说明所需判别量的具体内容；它没有排除精确抵消的可能。

### 30.3 本次记录已实际检查的不同机制

| 机制 | 已完成的实际工作 | 尚余的承重缺口 |
|---|---|---|
| 全实际 Gram 矩阵与直接参数微分 | Cholesky 对角恒等式、完整频率尾到响应的预算、固定 \(N=4096\) 的可复跑 Num | 有限样本不控制无限尾；需要真实主项、平均或直接下界证书 |
| 完整 Gamma 权重与 Mellin 驻相 | 支付两个端点重合时的乘积误差，区分半相位与全相位；全频普通能量系数非零 | 实际 \(\mathcal T_n\) 与主项同阶，不能略去 |
| 原、对偶变分及三频率全空间逆 | 精确源项取消、完整修正、双侧夹逼及 (28.49) 的 \(Q_n\) 压缩逆身份 | 移动 \(O(\sqrt n)\) 窗中的逆与端点交叉质量，需要比固定输入强极限更细的控制 |
| 相邻 Hankel 行列式与正半轴端点值 | 保留奇偶相邻权重及正确 Christoffel 端点比，核定现有外部渐近定理的实际对象 | 当前没有把周期 Euler 权重变换成符合所引定理全部假设的固定奇点权重 |

最后一项的外部检查有明确范围。Deift–Its–Krasovsky, *Asymptotics of Toeplitz, Hankel, and Toeplitz+Hankel determinants with Fisher–Hartwig singularities*（2011），Theorem 1.1 处理单位圆上的固定有限 Fisher–Hartwig 奇点符号；Theorem 1.20 及其 (1.35)—(1.36) 处理 \([-1,1]\) 上的相应 Hankel 权重。本题的原 Hankel 积分支撑在实线，偶性重写后支撑在正半轴，Euler 因子仍是 \(\cos(\log2\sqrt x)\) 的非平凡函数。本次记录没有提供把这些实际对象转成上述固定符号、同时保留中心参数余项的精确变换，故不以该文作为 F3 的现成证明。这只是所检查定理的适用边界，不是声称所有行列式方法都不适用。原始论文与定理位置见 https://arxiv.org/pdf/0905.0443 ，期刊记录见 https://annals.math.princeton.edu/2011/174-2/p12 。

### 30.4 数值与证明状态

§27.3 的有限样本支持完整角元含有参数对数相位的正向候选；但原论文两处 RMS 与本次记录计算在最后一位不同，且回归设计存在明显条件数增长，已经如实保留。数学非零性仅针对显式普通能量系数，由 Gamma 模平方恒等式证明；有限逆的实际非抵消没有得到认证。

F3 仍为开放问题，也不成为多素数问题的前置条件。F3-audit_one、F3-audit_two、(27.H1)、(27.H2) 及直接响应判别的准确条件均保存在本文件；不再要求从旧接续提示词获取数学定义。

下一节给出多素数问题的完整对象、定性与有效性验收、结构候选及单元依赖。这是下轮的研究准备；本次记录不把它记成新的多素数极限定理。

## 31. 多个素数同时出现：准确对象与开放输入

本节固定 [EG, §13.3(3)，第 49 页] 尚余的有限多素数问题。单素数、所有固定紧参数区间及有限阶定性收敛已经由本稿完成；以下目标针对任意固定有限素数集。这里给出研究对象与验收式，不把多素数极限定理登记为已证。

多素数问题在逻辑上不以 F3 的尖锐速率为前提。本节记录准确开放输入，不预设新的执行编号。

### 31.1 实际权重、与单素数相容的归一化

设 \(\mathcal P=\{p_1,\ldots,p_r\}\) 为固定非空有限素数集，\(r\ge1\)，\(0<\sigma<1\)。取
\[
q_p=p^{-\sigma},\quad \omega_p=\log p,\quad
E_{\mathcal P,\sigma}(t)
=\prod_{p\in\mathcal P}(1-2q_p\cos(\omega_pt)+q_p^2)^{-1},
\]
\[
w_{\mathcal P,\sigma}(t)=w_{0,\sigma}(t)E_{\mathcal P,\sigma}(t).
\tag{MP.1}
\]
原权重均不归一化为概率测度。定义正的上下包络
\[
\underline e_{\mathcal P}=\prod_p(1+q_p)^{-2},\qquad
\overline e_{\mathcal P}=\prod_p(1-q_p)^{-2},
\]
\[
\varsigma_{\mathcal P}
=\frac{2}{\underline e_{\mathcal P}+\overline e_{\mathcal P}},
\qquad
\vartheta_{\mathcal P}
=\frac{\overline e_{\mathcal P}-\underline e_{\mathcal P}}
{\overline e_{\mathcal P}+\underline e_{\mathcal P}}<1.
\tag{MP.2}
\]
这里只使用包络不等式，不把它们未经证明地称为某个实周期内同时达到的极值。直接逐因子估计给出
\[
\underline e_{\mathcal P}\le E_{\mathcal P,\sigma}\le\overline e_{\mathcal P},
\qquad
|1-\varsigma_{\mathcal P}E_{\mathcal P,\sigma}|
\le\vartheta_{\mathcal P}<1.
\tag{MP.3}
\]
当 \(\mathcal P=\{p\}\) 时，
\(\varsigma_{\mathcal P}=(1-q_p^2)^2/(1+q_p^2)\)，恰与本稿单素数规范相同。空集若用于校准，取所有空积为 \(1\)，则 \(\varsigma_\varnothing=1\)、\(\vartheta_\varnothing=0\)。

设 \(\phi_j(\cdot;\sigma)\) 为原 Gamma 权重的正交归一基，定义
\[
(\mathsf G_{n,\mathcal P})_{ij}
=\int_{\mathbb R}\phi_i\phi_jw_{\mathcal P,\sigma}\,dt,
\qquad
\mathsf L_{n,\mathcal P}=\varsigma_{\mathcal P}\mathsf G_{n,\mathcal P},
\]
\[
K_{n,\mathcal P}=I-\mathsf L_{n,\mathcal P},\qquad
d_{n,\mathcal P}=(\mathsf L_{n,\mathcal P}^{-1})_{nn}.
\tag{MP.4}
\]
因此每个固定 \(J=[a,b]\Subset(0,1)\) 上
\(\sup_{\sigma\in J,n}\|K_{n,\mathcal P}\|\le
\sup_J\vartheta_{\mathcal P}<1\)。

目标响应为原测度的
\[
\rho_{n,\mathcal P}
=\partial_\sigma\log
\frac{a_n(\mathcal P,\sigma)}{a_n(\varnothing,\sigma)}
=\frac12\partial_\sigma
\{\log d_{n,\mathcal P}-\log d_{n+1,\mathcal P}\}.
\tag{MP.5}
\]
最后一个有限恒等式沿用原文领先系数／范数的有限 Gram 论证，对上述纯标量归一化逐次计算即可核对；归一化在相邻比中抵消。下轮须在原权重上完成此规范核对。

### 31.2 全部多重频率与零后缀

对 \(\mathbf m\in\mathbb Z^r\)，定义
\[
\Omega(\mathbf m)=\sum_{p\in\mathcal P}m_p\log p,\qquad
Q_\sigma(\mathbf m)=\prod_{p\in\mathcal P}q_p^{|m_p|},\qquad
c_{\mathcal P}=\varsigma_{\mathcal P}\prod_p(1-q_p^2)^{-1}.
\tag{MP.6}
\]
有限 Euler 乘积的绝对收敛展开为
\[
\mathsf A_{\mathcal P,\sigma}
=c_{\mathcal P}\sum_{\mathbf m\in\mathbb Z^r}
Q_\sigma(\mathbf m)D_\sigma(\Omega(\mathbf m)),
\qquad
\mathsf L_{n,\mathcal P}=P_n\mathsf A_{\mathcal P,\sigma}P_n.
\tag{MP.7}
\]
零频率等价于 \(\mathbf m=\mathbf0\)：若 \(\Omega(\mathbf m)=0\)，指数化后用素数分解唯一性即可得所有 \(m_p=0\)。这只判定精确共振；当 \(r\ge2\) 时不能由此假设非零频率有统一正下界。

对于有限截止，则有可直接核验的粗界：若 \(\mathbf m\ne0\)、\(\|\mathbf m\|_1\le R\)，且 \(p_{\max}=\max\mathcal P\)，则
\[
|\Omega(\mathbf m)|\ge p_{\max}^{-R}.
\tag{MP.8}
\]
事实上，写 \(e^{\Omega}=A/B\)，其中互异正整数 \(A,B\le p_{\max}^R\)；对 \(A>B\) 使用
\(\log(A/B)\ge(A-B)/A\ge1/A\)，另一方向同理。因此有理独立不自动提供全局间隙，但有限词长和有限向量频率截止可以提供明确间隙。下轮若做有效性，应将所用 \(R\) 写成实际词长与频率截止的函数，不能把 (MP.8) 当成独立于截止的常数。

在 \(\mathfrak h=\ell^2(\mathbb Z)\) 上继续采用本稿
\[
\Pi_b=\mathbf1_{(-\infty,1]}
\{\cosh(2b)I-\sinh(2b)X\}\quad(b\ne0),
\qquad \Pi_0=P_{\le0}.
\tag{MP.9}
\]
下轮有序词必须保留所有向量后缀、实际 \(\Omega\) 及原乘积顺序。非零 \(\Pi_b\) 的弧指示函数公式在 \(b=0\) 处不得直接代入。

### 31.3 实际极限与可审查的结构候选

一个明确的候选扩展空间为
\[
\mathcal H_{\mathcal P}
=\bigoplus_{\mathbf m\in\mathbb Z^r}
\operatorname{ran}\Pi_{\Omega(\mathbf m)},\qquad
u_0=\delta_{\mathbf0}\otimes e_0.
\tag{MP.10}
\]
将全频率卷积矩阵
\[
\mathcal C_{\mathbf r,\mathbf s}
=c_{\mathcal P}Q_\sigma(\mathbf r-\mathbf s)I_{\mathfrak h}
\]
压缩到 \(\mathcal H_{\mathcal P}\)，记为 \(\mathcal L_{\mathcal P}\)。具体地，其块为
\[
(\mathcal L_{\mathcal P})_{\mathbf r,\mathbf s}
=c_{\mathcal P}Q_\sigma(\mathbf r-\mathbf s)
\Pi_{\Omega(\mathbf r)}\Pi_{\Omega(\mathbf s)}
:\operatorname{ran}\Pi_{\Omega(\mathbf s)}
\longrightarrow\operatorname{ran}\Pi_{\Omega(\mathbf r)}.
\tag{MP.11}
\]
卷积符号在 \(r\) 维圆环上的上下界及压缩正性，是下轮证明其一致可逆性的直接输入；这一模型尚须与实际完整角元匹配，不能因写出它而宣称极限已证。

**主要验收目标 MP-A。** 对每个固定有限 \(\mathcal P\)、每个 \(J=[a,b]\Subset(0,1)\)，证明
\[
d_{n,\mathcal P}\longrightarrow
D_{\mathcal P}:=\langle\mathcal L_{\mathcal P}^{-1}u_0,u_0\rangle
\quad\text{于 }C^1(J),
\qquad
\rho_{n,\mathcal P}\longrightarrow0\quad\text{于 }C^0(J).
\tag{MP.A}
\]
应继续处理可由共同复解析性直接获得的每个固定 \(C^k(J)\) 定性结论，但不得将定性收敛称为已完成原定理的有效性。

**原定理有效性验收 MP-E。** 原文 Theorems 1.3、1.5 含有效收敛要求。为完整对应这一部分，另须给出可计算的 \(N_{\mathcal P,J}(\varepsilon)\)，使每个 \(\varepsilon>0\) 与所有 \(n\ge N_{\mathcal P,J}(\varepsilon)\) 满足
\[
\|d_{n,\mathcal P}-D_{\mathcal P}\|_{C^1(J)}
+\|\rho_{n,\mathcal P}\|_{C^0(J)}\le\varepsilon.
\tag{MP.E}
\]
可计算性针对明确给定的素数集、有理端点 \(0<a<b<1\) 和正有理 \(\varepsilon\) 表述；若沿用原文另一种有效预算，则列出其与本式的转换。同时给出 \(D_{\mathcal P}\)、\(D_{\mathcal P}'\) 在可计算参数处的任意精度计算方法，或由 (MP.E) 加实际有限 Gram 及其导数的可计算性明确导出，以对应原文 Theorem 1.3 后的说明及 Remark 11.10。这里不预设最优幂率，不要求常数对增长的素数集或 \(p\) 统一。

**结构求值候选 MP-S。** 对圆周变量 \(\xi\)，令
\[
\mathcal I_\xi=
\{\mathbf m\in\mathbb Z^r\setminus\{\mathbf0\}:
\xi\in E_{\Omega(\mathbf m)}\}.
\]
在 \(\ell^2(\mathcal I_\xi)\) 上定义
\[
\mathcal B_\xi=
\bigl(c_{\mathcal P}Q_\sigma(\mathbf r-\mathbf s)\bigr)_
{\mathbf r,\mathbf s\in\mathcal I_\xi},\qquad
v_\xi=\bigl(c_{\mathcal P}Q_\sigma(\mathbf m)\bigr)_
{\mathbf m\in\mathcal I_\xi},
\]
\[
a_{\mathcal P,\sigma}(\xi)
=c_{\mathcal P}-\langle\mathcal B_\xi^{-1}v_\xi,v_\xi\rangle.
\tag{MP.S1}
\]
若 \(\mathcal I_\xi\) 为空，第二项规定为零。所需可逆性、可测性、一致正上下界、参数正则性及 Schur 压缩到零频率 Hardy 块都须证明。候选求值式为
\[
D_{\mathcal P}(\sigma)
=\exp\!\left\{-\frac1{2\pi}\int_0^{2\pi}
\log a_{\mathcal P,\sigma}(\xi)\,d\xi\right\}.
\tag{MP.S2}
\]
这属于具体无限条带矩阵的结构求值候选，不冒称已得到仅含有限初等函数的多素数闭式。单素数退化必须恢复本稿的
\(a_q=c(1-q^2\mathbf1_{E_+\cup E_-})\) 及 \(D_p\)。

### 31.4 分单元研究计划与消费者

| 单元 | 完整任务 | 下一消费者／验收 |
|---|---|---|
| MP0 | 回读原文 §13.3(3)；核对 (MP.1)—(MP.9) 与原 Gram、相邻系数规范；确认固定集、紧参数及有效性范围 | 固定实际对象；对象与规范核对 |
| MP1 | 将已有任意实非零频率的实际谱投影与有序词定理接到 \(\mathbb Z^r\)；保留零后缀；支付固定词长的全向量频率及参数尾 | 实际矩与模型矩匹配 |
| MP2 | 证明 \(\mathcal L_{\mathcal P}\) 的有界正性和统一可逆性；以收缩 Neumann 尾完成全词长求和，建立 (MP.A) 及可直接消费的固定阶定性结论 | 多素数实际角极限与响应 |
| MP3 | 将所选固定词／频率逼近量化；利用实际截止的 (MP.8) 或更好的有效界，完成 (MP.E) | 原 Theorems 1.3、1.5 的有效性对应 |
| MP4 | 核定 (MP.S1)—(MP.S2) 的全部条带 Schur 输入与单素数退化；若可精确求值则继续，不先假定乘法分解 | 多素数极限的结构刻画及计算入口 |
| MP5 | 推出原权重的首项系数、首一范数、递推比及乘子对角极限；由未参与推导的子代理独立审查准确合稿，处理实质意见 | 完整关联结果及明确复核范围 |

上述单元可按实际依赖交错推进；若直接机制已经支付某验收式，跳过其不再消费的辅助路径。至少比较：实际有序词与收缩求和；频率格点与条带 Schur；原正交多项式相对渐近或其他有实际适用定理的直接机制。实质障碍出现时不得只增加同类估计。

所需有限次数后果为
\[
\frac{\gamma_n(\mathcal P,\sigma)}{\gamma_n(\varnothing,\sigma)}
=\sqrt{\varsigma_{\mathcal P}d_{n,\mathcal P}},\qquad
\frac{h_n(\mathcal P,\sigma)}{h_n(\varnothing,\sigma)}
=\frac1{\varsigma_{\mathcal P}d_{n,\mathcal P}},
\]
\[
\frac{a_n(\mathcal P,\sigma)}{a_n(\varnothing,\sigma)}
=\sqrt{\frac{d_{n,\mathcal P}}{d_{n+1,\mathcal P}}},
\]
\[
V_{nn,\mathcal P}(\sigma)
=\psi_\Gamma(n+\sigma)-\log(2\pi)
-\partial_\sigma\log(\varsigma_{\mathcal P}d_{n,\mathcal P}),
\]
\[
V_{n+1,n+1,\mathcal P}-V_{nn,\mathcal P}
=\frac1{n+\sigma}+2\rho_{n,\mathcal P}.
\tag{MP.C}
\]
下轮应按所得准确参数正则性消费，不从定性极限擅自写出幂率。

### 31.5 当前状态与边界

(MP.A)、(MP.E)、(MP.S2) 当前均为准确的下轮待证目标；本节只是固定对象、归一化和可检验候选。单素数结论不能仅因 Euler 因子相乘而直接推广，也不能未经证明写成 \(D_{\mathcal P}=\prod_pD_p\)。多素数混合词含 \(\log p-\log q\) 等频率；其投影几何与乘积顺序须进入论证。

研究范围是任意固定有限素数集和固定紧参数区间。随 \(\lambda\to\infty\) 增长的 \(\mathcal P=\{p\le\lambda^2\}\)、统一重构常数及 RH 相关结论属于原文 §13.3(4) 或其他问题，不由本次记录或下轮的固定集目标自动覆盖。F3 与固定多素数问题分别保留原数学状态，后续是否开展研究由新的明确任务决定。

<!-- mathematical-body:end EG-DINF-5 -->

