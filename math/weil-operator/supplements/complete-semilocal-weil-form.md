> 2026-10-25 按数学成果整理的派生正文。保留依据：完整派生正文；graph-core/型对偶残差/whole-cluster Ritz投影等新增部分仍未独立复核。 原始来源及原指纹见 [sources.json](../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 完整半局部 Weil 型：算子实现、端点作用式与残差—谱下界接口

**派生专题稿 · 第一专题**  
**固定来源：** `Lorie-nyan/RH@782b04a36528bdd11dd086fec47de896affa2671`  
**现行位置：** `weil-operator/supplements/complete-semilocal-weil-form.md`；原路径见来源清单。  
**整理日期：** 2026-10-16

## 导言：本专题解决什么问题

在半局部 Weil 型的计算中，一个形式上正确的恒等式，只有在对象、定义域和归一化一致时才能成为残差估计或谱下界的输入。本专题围绕同一个完整算子，连接三个层次：零延拓上的闭型、区间内的强算子作用，以及包含无穷维补空间的谱下界证书。极点项和全部有效素数幂项始终保留；去极点型、有限压缩和一般有限原子模型分别记名，不互相替代。

基础分解与闭型实现已经由 [PF] 的 `PF-LK`、`PF-POLE`、`PF-PRIME`、`PF-DECOMP`、`PF-REALIZE` 完整覆盖。本文完整列出要调用的陈述及记号对应，证明仍以这些规范标签为目标，不复制一份平行的去极点论文。其所归并的 `route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 1、4，不再单独作为读者必须回溯的证明节点。[MR] 的 `lem:cores`、`prop:primitive-domain` 又已给出内部光滑核与非零端点的 $H^1$ 算子域结论，本文复用这一部分。尚有实际补充必要的是：[RT] 的带端点测度的 $g$ 表示、[BL] 的 Fourier 扇区结构与块下界，以及这些结果进入完整残差计算时需要明写的域和范数接口。

本次新增的内容限于技术衔接：一般 $H^1$ 向量的显式杀灭项界、复值 $g$ 表示及其可计算尾界、偶边角算子的显式有界性补证、由有界扰动结构推出的图范数核，以及强／弱残差分别通向谱投影的条件式。它们在正文中标明为本次补证或本次明写的推论，**不是新增的正式 audit_thirty 记录，也未经过独立复核**。已有记录的 `THM`、`THM-CA` 等状态不因本次整理而改变。[MR] 的原导入记录明确写明仅归档原件、未审计完整证明、未纳入当前 audit_thirty 冻结包；本次阅读并核对其指定域证明，不把整篇论文升级为已复核成果。

本稿保存 2026-10-16 整理的通用残差、型比较及谱分离接口；当时尚未核读 GAP2 主稿，原映射的空消费者字段保持历史含义。现行目标见 GAP2；这里的充分条件不恢复 KT 接续。本稿不证明 GAP2，不恢复 NX 的全参数攻关，也不以暂停 NX 为否定其已有结果的依据。下文的局部标签 `SWF-*` 只属于本专题。

## 1. 同一对象的三种实现

<a id="SWF-NOTATION"></a>
### 1.1 空间、变换与有限截断（`SWF-NOTATION`）

固定实数 $\lambda>1$，令
\[
a=\log\lambda,\qquad L=2a,\qquad I_a=(-a,a),\qquad
\mathcal H_a=L^2(I_a,dx).
\]
内积 $\langle v,w\rangle=\int_{I_a}\overline v\,w\,dx$ 对第一变元共轭线性。$Z_a$ 表示到 $\mathbb R$ 的零延拓，$R_a=Z_a^*$ 表示限制。乘性模型的酉传输是
\[
\mathcal U_\lambda:L^2([\lambda^{-1},\lambda],du/u)\longrightarrow\mathcal H_a,
\qquad (\mathcal U_\lambda f)(x)=f(e^x).
\]
全文采用酉 Fourier 变换
\[
(\mathcal Fh)(t)=(2\pi)^{-1/2}\int_{\mathbb R}h(x)e^{-itx}\,dx,
\qquad F_v=\mathcal FZ_av.
\]
[PF] 则写 $\widehat v=\sqrt{2\pi}\,F_v$，并以 $dt/(2\pi)$ 积分。两种约定的型完全相同。这里的频率变量 $t$ 不与 Route C 长椭球论文中以 $e^{-2\pi ix\xi}$ 定义的另一个 Fourier 变换混用。

反射记为 $\Gamma v(x)=v(-x)$，$\mathcal H_a^\pm=\ker(\Gamma\mp1)$。设
\[
\omega_n=\frac{2\pi n}{L},\qquad e_n(x)=L^{-1/2}e^{i\omega_nx},\qquad
V_n=(-1)^ne_n,\qquad E_N=\operatorname{span}\{e_n:|n|\le N\}.
\]
$E_N$ 与以 $V_n$ 定义的正式截断空间相同，但两组矩阵元相差对角酉共轭；不能逐元忽略 $(-1)^n$。$P_N$ 专指到 $E_N$ 的正交投影，不与极点向量或长椭球投影混名。闭区间与开区间在 $L^2$ 对象上无区别；端点迹只在另行给出正则性时使用。

<a id="SWF-BASE"></a>
### 1.2 规范输入：完整型、去极点型与公共定义域（`SWF-BASE`）

记
\[
\Theta_\infty(t)=\operatorname{Re}\psi\left(\frac14+\frac{it}{2}\right)-\log\pi,
\quad c_\infty=\Theta_\infty(0)<0,
\quad m_\infty(t)=\Theta_\infty(t)-c_\infty.
\]
对 $r\ne0$，阿基米德跳跃密度及其指数展开为
\[
\nu(r)=\frac{e^{|r|/2}}{2|\sinh r|}
=\sum_{k\ge0}e^{-b_k|r|},\qquad b_k=2k+\frac12.
\]
规范输入 `PF-LK` 给出
\[
m_\infty(t)=\int_{\mathbb R}(1-\cos tr)\nu(r)\,dr
=2\sum_{k\ge0}\frac{t^2}{b_k(b_k^2+t^2)}\ge0.
\tag{1.1}
\]
它随 $|t|$ 严格增加，并在无穷远具有对数增长。公共型域及阿基米德非负型为
\[
\mathcal V_a=\left\{v\in\mathcal H_a:
  \int_{\mathbb R}m_\infty(t)|F_v(t)|^2\,dt<\infty\right\},
\quad
\mathfrak e_\infty(v,w)=\int_{\mathbb R}m_\infty(t)\overline{F_v(t)}F_w(t)\,dt.
\tag{1.2}
\]
赋予 $\mathcal V_a$ 范数 $\|v\|_{\mathcal V_a}^2=\|v\|_2^2+\mathfrak e_\infty[v]$；它等价于 $\int\log(e+|t|)|F_v(t)|^2dt$ 的平方根。这里的“等价”先针对固定 $a$；没有附带全参数一致性断言。

对 $s\in\mathbb R$ 定义被杀灭的平移
\[
T_sv=R_a\bigl((Z_av)(\cdot-s)\bigr).
\]
它满足 $T_s^*=T_{-s}$、$\|T_s\|\le1$、$T_s=0$ 当 $|s|\ge L$。令
\[
\mathcal A_\lambda=\{n\in\mathbb N:1<n\le\lambda^2,\ \Lambda(n)>0\},
\quad c_n=\frac{\Lambda(n)}{\sqrt n},\quad \ell_n=\log n,
\]
\[
B_\lambda=\sum_{n\in\mathcal A_\lambda}c_n(T_{\ell_n}+T_{-\ell_n}),
\quad c_{p,\lambda}=2\sum_{n\in\mathcal A_\lambda}c_n,
\quad C_\lambda=-c_\infty+c_{p,\lambda}.
\tag{1.3}
\]
$B_\lambda$ 有界自伴，$\|B_\lambda\|\le c_{p,\lambda}$；它把非负函数送到非负函数，但**不因此是非负自伴算子**。

极点向量及算子记为
\[
E_\pm(x)=e^{\pm x/2},\quad P(x)=2\cosh(x/2),\quad N_\flat(x)=2\sinh(x/2),
\]
\[
\Pi_a=|E_+\rangle\langle E_-|+|E_-\rangle\langle E_+|
=\frac12|P\rangle\langle P|-\frac12|N_\flat\rangle\langle N_\flat|.
\tag{1.4}
\]
其中 $|u\rangle\langle v|$ 的作用是 $w\mapsto u\langle v,w\rangle$，核为 $2\cosh((x-y)/2)$。定义非负移位型
\[
\mathfrak e_\lambda(v,w)=\mathfrak e_\infty(v,w)
+\sum_{n\in\mathcal A_\lambda}c_n\langle v,(2-T_{\ell_n}-T_{-\ell_n})w\rangle.
\tag{1.5}
\]
于是规范三块分解为
\[
\begin{aligned}
q^\circ_\lambda(v,w)
&=\mathfrak e_\infty(v,w)+c_\infty\langle v,w\rangle-\langle v,B_\lambda w\rangle
 =\mathfrak e_\lambda(v,w)-C_\lambda\langle v,w\rangle,\\
q_\lambda(v,w)&=q^\circ_\lambda(v,w)+\langle v,\Pi_aw\rangle.
\end{aligned}
\tag{1.6}
\]
$q^\circ_\lambda$ 是没有附加标量移位的去极点型，$q_\lambda$ 才是本文的完整 Weil 型。尤其，$\mathfrak e_\lambda\ge0$ 不等于 $q^\circ_\lambda\ge0$。

**规范输入定理。** 对每个固定 $\lambda>1$，式 (1.2)、(1.5)、(1.6) 定义的四个型在同一稠密域 $\mathcal V_a$ 上闭且下有界；$E_\infty=\bigcup_NE_N$ 是共同的型核。若 $H_{\infty,a}$、$L_\lambda$、$A^\circ_\lambda$、$A_\lambda$ 是相应自伴算子，则
\[
A^\circ_\lambda=H_{\infty,a}+c_\infty-B_\lambda=L_\lambda-C_\lambda,
\qquad A_\lambda=A^\circ_\lambda+\Pi_a,
\tag{1.7}
\]
四者的算子域也相同，且都有紧预解。其公共算子域的无歧义定义是
\[
\mathcal D_a=\left\{u\in\mathcal V_a:\exists f\in\mathcal H_a\ 
\mathfrak e_\infty(v,u)=\langle v,f\rangle\quad(\forall v\in\mathcal V_a)\right\}.
\tag{1.8}
\]

这里不是把一个形式乘子任意压缩后再选择边界条件。闭型及第一表示定理已经确定实现，后续强作用式必须与 (1.8) 核对。

**证明来源与用途。** 本定理直接调用 [PF] `PF-DECOMP`、`PF-REALIZE`；Lévy 表示、素数压缩和极点分解分别调用 `PF-LK`、`PF-PRIME`、`PF-POLE`。对应正式输入包括 `A-LEVY-DIRICHLET`、`CCM25-L4.1`、`A-BLIND-HYPERPLANE`、`CCM25-P3.3`，均保持来源的 `THM`；没有独立索引 ID 的合并稿标签不另造 ID。这些结果提供后文全部残差与谱比较的共同对象，证明不再复制。

<a id="SWF-POLE-COMPARE"></a>
### 1.3 可以比较什么，不能替换什么（`SWF-POLE-COMPARE`）

由 (1.4)，
\[
\|P\|^2=4(a+\sinh a),\qquad \|N_\flat\|^2=4(\sinh a-a).
\]
因此令 $p_a=2(a+\sinh a)$、$n_a=2(\sinh a-a)$，有
\[
-n_aI\le\Pi_a\le p_aI,\qquad \|\Pi_a\|=p_a,
\qquad q_\lambda\ge-(C_\lambda+n_a)\|\cdot\|^2.
\tag{1.9}
\]
反射与全部型、算子对易，故
\[
A_\lambda^+=A_\lambda^{\circ,+}+\frac12|P\rangle\langle P|,
\qquad
A_\lambda^-=A_\lambda^{\circ,-}-\frac12|N_\flat\rangle\langle N_\flat|.
\tag{1.10}
\]
每个固定序号 $j$ 的完整与去极点特征值满足
\[
\lambda_j(A^\circ_\lambda)-n_a\le\lambda_j(A_\lambda)
\le\lambda_j(A^\circ_\lambda)+p_a.
\tag{1.11}
\]
**证明。** $P\perp N_\flat$，故 (1.4) 的两个非零特征值恰为 $p_a,-n_a$；(1.9) 与 (1.10) 随即成立。将 (1.9) 加到公共型域上的去极点型，再用极小极大原理，得 (1.11)。这些是规范极点分解的直接推论。

在 $P^\perp\cap N_\flat^\perp$ 上两型取值相同，但该子空间不自动在 $A^\circ_\lambda$ 下不变；“删去极点项”不是“限制到两个泛函的零化子”。[PF] `PF-GROUND`／`A-PF-WEAK-VARIANT` 的正、偶、单基态结论属于 $A^\circ_\lambda$，不能经 (1.7) 直接传给 $A_\lambda$。本节的用途是记账完整扰动的误差和宇称符号，而不是识别完整基态。

若将素数幂数据改成有限实原子列 $(\ell_j,c_j)$，闭型和有界扰动实现仍成立；但 (1.5) 的非负原子能量、保序性及相应 Dirichlet 论证要求 $c_j\ge0$。一般有限原子模型并非真正素数族的替代品。

## 2. 从型域到强残差：端点不能被省去

<a id="SWF-H1"></a>
### 2.1 已有的非零端点算子域结论（`SWF-H1`）

**已有命题。** 对固定 $a>0$ 和固定有限实原子列，
\[
H^1(I_a)\subset\mathcal D_a,
\qquad
A_\lambda h=R_a\mathcal F^{-1}(\Theta_\lambda F_h)+\Pi_ah,
\quad
\Theta_\lambda(t)=\Theta_\infty(t)-2\sum_n c_n\cos(t\ell_n),
\tag{2.1}
\]
且该包含对 $H^1$ 范数到图范数连续。此处没有 $h(\pm a)=0$ 的假设，也没有 $Z_ah\in H^1(\mathbb R)$ 的断言。

这一命题的完整证明已有 [MR] `prop:primitive-domain`、`eq:H1-action`、`eq:H1-Fourier`，本次已阅读并核对其分部积分、迹估计和表示定理步骤。关键输入是
\[
it\int_{I_a}h(x)e^{-itx}dx
=\int_{I_a}h'(x)e^{-itx}dx-h(a)e^{-ita}+h(-a)e^{ita}.
\tag{2.2}
\]
它使 $|F_h(t)|\le C_a\|h\|_{H^1}\min(1,|t|^{-1})$，因而 $\Theta_\lambda F_h\in L^2(\mathbb R)$；证明目标仍为该原标签，不在此重写。原论文的状态仍为包外作者稿、指定段落本次核对，不能用其导入事件代替数学复核。[MC] 的 `A-AN-CLOSED-FORM` 所处理的特定奇极点向量作用，与此处一般 $H^1$ 结论的范围也不同。

对一般 $u\in\mathcal V_a$，$\Theta_\lambda F_u\in L^2(\mathbb R)$ 是强乘子实现的一个**充分条件**。本稿不把这个全实线条件未经证明写成 (1.8) 的必要条件。第 4 节将另给出区间 Fourier 系数形式的完整算子域。

<a id="SWF-ENDPOINT-ACTION"></a>
### 2.2 一般 $H^1$ 作用式的显式补充（`SWF-ENDPOINT-ACTION`）

为使 (2.1) 能直接进入残差估计，定义
\[
W(s)=\int_s^\infty\nu(r)dr
=\operatorname{artanh}(e^{-s/2})+\arctan(e^{-s/2}),\quad s>0,
\]
\[
k_a(x)=W(a-x)+W(a+x),\qquad
\mathfrak j_a=\int_{-L}^{L}|r|^{1/2}\nu(r)dr<\infty.
\tag{2.3}
\]
$W$ 的闭式已见 `A-CLOSED-MOMENTS`；可直接求导并用无穷远极限核对。它在 $s\downarrow0$ 时是 $\frac12\log(4/s)+\frac\pi4+O(s)$，所以 $k_a\in L^2(I_a)$，而非端点有界函数。

**命题（本次显式补证）。** 对每个 $h\in H^1(I_a)$，在 $L^2(I_a)$ 中
\[
\begin{aligned}
A_\lambda h(x)={}&\int_{I_a}(h(x)-h(y))\nu(x-y)dy+k_a(x)h(x)+c_\infty h(x)\\
&-\sum_n c_n\bigl((Z_ah)(x-\ell_n)+(Z_ah)(x+\ell_n)\bigr)+\Pi_ah(x).
\end{aligned}
\tag{2.4}
\]
内部积分对每个内部点绝对收敛。并且
\[
\|A_\lambda h\|_2\le
\sqrt L\,\mathfrak j_a\|h'\|_2
+\|k_a\|_2\|h\|_\infty
+(|c_\infty|+c_{p,\lambda}+p_a)\|h\|_2.
\tag{2.5}
\]
这里可取
\[
\|k_a\|_2\le2\left(\int_0^L W(s)^2ds\right)^{1/2},\qquad
\|h\|_\infty\le L^{-1/2}\|h\|_2+\sqrt L\|h'\|_2.
\tag{2.6}
\]
所有常数只对写明的窗口和原子列作出保证；不声称在 $a\downarrow0$、$a\to\infty$ 或原子列增长时一致。

**证明。** 先将 $\nu$ 截去 $|r|<\varepsilon$。有限质量跳跃型的算子作用，按零延拓的内部与外部分开，为
\[
\int_{I_a,\ |x-y|>\varepsilon}(h(x)-h(y))\nu(x-y)dy
+h(x)\int_{\mathbb R\setminus I_a,\ |x-y|>\varepsilon}\nu(x-y)dy.
\]
$H^1$ 的绝对连续代表满足
$|h(x)-h(y)|\le\|h'\|_2|x-y|^{1/2}$。第一项的绝对值不超过 $\mathfrak j_a\|h'\|_2$，其被截掉部分一致趋零。第二项趋于 $k_a h$，且以 $k_a\|h\|_\infty\in L^2$ 控制。因此上式在 $L^2$ 中收敛。与任意 $v\in\mathcal V_a$ 配对，截断型由跳跃表示和 Cauchy–Schwarz 收敛到 $\mathfrak e_\infty(v,h)$，故表示定理识别其极限为 $H_{\infty,a}h$。加上 (1.7) 的有界项即得 (2.4)。分别取范数给出 (2.5)；(2.6) 来自三角不等式及一维绝对连续估计。证毕。

取 $h=1$ 时 $H_{\infty,a}1=k_a$，清楚显示杀灭项不能删去。用固定项数的指数级数在端点附近代替 $W$，不能仅凭内部点的收敛宣称一致误差趋零；这也解释了既有 `A-ENGINE-WTAIL-WARN` 的数学误差机制，本文不重跑或改动旧引擎。

<a id="SWF-STRONG-COMPRESSION"></a>
### 2.3 全实线估计与区间残差（`SWF-STRONG-COMPRESSION`）

对满足 $\Theta_\lambda F_h\in L^2(\mathbb R)$ 的 $h\in\mathcal V_a$ 和实数 $\tau$，完整强残差为
\[
r_\tau(h)=(A_\lambda-\tau)h
=R_a\left[\mathcal F^{-1}((\Theta_\lambda-\tau)F_h)+Z_a\Pi_ah\right].
\tag{2.7}
\]
故
\[
\|r_\tau(h)\|_{L^2(I_a)}
\le\left\|\mathcal F^{-1}((\Theta_\lambda-\tau)F_h)+Z_a\Pi_ah\right\|_{L^2(\mathbb R)}.
\tag{2.8}
\]
这是压缩不等式；外部项未被证明为零时不能写等号。式 (2.7) 由表示定理和 (1.7) 得到，式 (2.8) 只使用 $\|R_a\|=1$。它把 [MC] 中已用到的强压缩原则明写到含两极点的完整对象上；本次补充的是一般向量及完整残差的记账，不是把旧的特定向量计算重新定理化。

## 3. 带端点测度的型重建与可核查的 Ritz 输入

<a id="SWF-G-KERNEL"></a>
### 3.1 $g$ 核表示（`SWF-G-KERNEL`）

对 $h\in H^1(I_a)$，零延拓的分布导数是有限复测度
\[
\eta_h=D(Z_ah)=h'(x)1_{I_a}(x)dx+h(-a)\delta_{-a}-h(a)\delta_a.
\tag{3.1}
\]
定义连续有界偶核
\[
g_\lambda(s)=\sum_{k\ge0}\frac{e^{-b_k|s|}}{b_k^2}
+\sum_{n\in\mathcal A_\lambda}c_n(\ell_n-|s|)_+.
\tag{3.2}
\]
指数级数在整个实线上一致收敛。

**定理（[RT] 定理 G 的连续归并）。** 对任意 $v,w\in H^1(I_a)$，
\[
q_\lambda(v,w)=\iint g_\lambda(s-t)\,d\overline{\eta_v}(s)\,d\eta_w(t)
-C_\lambda\langle v,w\rangle+\langle v,\Pi_aw\rangle.
\tag{3.3}
\]
特别地，完整型的两个极点项是在 $g$ 表示之后精确加回的，不能并入一个未说明的正核。

**证明。** 令 $\mu_+(dr)=\nu(r)1_{r>0}dr+\sum_nc_n\delta_{\ell_n}(dr)$。对 $r>0$，
\[
(Z_ah)(x+r)-(Z_ah)(x)=\eta_h((x,x+r])
\]
在几乎处处意义下成立。对两个区间指示函数积分，得到
\[
\int_{\mathbb R}1_{(x,x+r]}(s)1_{(x,x+r]}(t)dx=(r-|s-t|)_+.
\]
由对称跳跃表示，$\mathfrak e_\lambda(v,w)$ 等于正半轴上差分内积对 $\mu_+$ 的积分。交换积分合法，因为绝对值由
$\|\eta_v\|_{\rm TV}\|\eta_w\|_{\rm TV}\int_0^\infty r\,\mu_+(dr)<\infty$
控制。又
\[
\int_{|s|}^\infty(r-|s|)e^{-b_kr}dr=\frac{e^{-b_k|s|}}{b_k^2},
\]
故该积分核正是 (3.2)。用 (1.6) 即得 (3.3)。证毕。

实值版本的正式记录是 `A-G-REPRESENTATION`，状态 `THM`；本次保留原证明的差分—重叠链，并明写复测度共轭和绝对收敛依据。用途是为任意 $H^1$ 试验族构造完整型矩阵，而不依赖实空间网格的数值离散。

常函数提供一个无需谱数据的一致性检验：其端点导数为 $\delta_{-a}-\delta_a$，于是
\[
\mathfrak e_\lambda[1]=2\bigl(g_\lambda(0)-g_\lambda(L)\bigr),\qquad
q_\lambda[1]=2\bigl(g_\lambda(0)-g_\lambda(L)\bigr)-C_\lambda L
+\tfrac12\left|\int_{I_a}P(x)dx\right|^2.
\tag{3.4}
\]
删去 (3.1) 的端点原子将使第一项错误地变成零。

<a id="SWF-G-MOMENTS"></a>
### 3.2 多项式矩阵与显式尾界（`SWF-G-MOMENTS`）

若试验函数是区间上的多项式，(3.3) 的内部卷积与端点项都归结为有限个 $g$ 矩。对整数 $r\ge0$，记 $M_r=\int_0^Lg_\lambda(s)s^rds$。逐项积分给出
\[
M_r=\sum_{k\ge0}\frac{\gamma(r+1,Lb_k)}{b_k^{r+3}}
+\sum_n\frac{c_n\ell_n^{r+2}}{(r+1)(r+2)},
\tag{3.5}
\]
其中 $\gamma$ 是未正规化的下不完全 Gamma 函数。另有
\[
g_\lambda(0)=\tfrac14\zeta(2,\tfrac14)+\sum_nc_n\ell_n,
\qquad g_\lambda(L)=\sum_{k\ge0}\frac{e^{-Lb_k}}{b_k^2}.
\tag{3.6}
\]
这些恒等式来自 [RT] 定理 G。为给出无需隐藏余项符号的版本，令 $K\ge0$ 为整数，
\[
T_{K,r}=\frac{r!}{2^{r+3}}\zeta(r+3,K+\tfrac14),
\qquad d_{K,r}=e^{-Lb_K}\sum_{j=0}^r\frac{(Lb_K)^j}{j!}.
\]
则
\[
(1-d_{K,r})T_{K,r}
\le\sum_{k\ge K}\frac{\gamma(r+1,Lb_k)}{b_k^{r+3}}
\le T_{K,r},
\tag{3.7}
\]
以及
\[
0\le\sum_{k\ge K}\frac{e^{-Lb_k}}{b_k^2}
\le\frac{e^{-Lb_K}}{b_K^2(1-e^{-2L})}.
\tag{3.8}
\]
**证明。** 整数阶恒等式
$\gamma(r+1,x)=r![1-e^{-x}\sum_{j=0}^rx^j/j!]$
中的被减项随 $x\ge0$ 单调下降，且在 $[0,1]$ 内。因此每个 $k\ge K$ 的括号介于 $1-d_{K,r}$ 和 $1$ 之间。对 $b_k^{-r-3}$ 求和即为 (3.7)；以 $b_K^{-2}$ 控制分母并求几何级数，得 (3.8)。这是对旧矩公式的本次显式补证，保持 $L,r,K$ 的依赖。

在 $s=0$，指数核级数的余项为 $\frac14\zeta(2,K+\frac14)=O(K^{-1})$，不是几何阶；只有固定正距离处才有 (3.8) 那样的指数因子。该区别决定了端点矩阵元的误差预算。

对线性无关试验函数 $h_1,\ldots,h_d$，须同时构造 Gram 矩阵 $G_{ij}=\langle h_i,h_j\rangle$ 和完整型矩阵 $Q_{ij}=q_\lambda(h_i,h_j)$。$G>0$，广义特征值问题 $Qc=\theta Gc$ 的第 $j$ 个值给出相应无穷维对象的第 $j$ 特征值的**上界**。证明是对该试验子空间应用极小极大原理；非正交多项式基不能以普通矩阵特征值替代广义特征值。这里没有谱下界、全参数收敛率或基态识别结论。

## 4. Fourier 扇区结构：把无穷维补空间保留下来

<a id="SWF-SECTOR-STRUCTURE"></a>
### 4.1 对角部分和边角算子（`SWF-SECTOR-STRUCTURE`）

采用实正交基
\[
f_n=\sqrt{2/L}\sin(\omega_nx)\quad(n\ge1),\qquad
h_n=\sqrt{2/L}\cos(\omega_nx)\quad(n\ge1),\qquad h_0=L^{-1/2}.
\]
令 $\rho_k=e^{-b_kL}$、$\beta_k=2/(e^{b_kL}-1)$，并在相应宇称空间定义
\[
T^-_a=\sum_{k\ge0}\beta_k|\sinh(b_kx)\rangle\langle\sinh(b_kx)|,
\quad
T^+_a=\sum_{k\ge0}\beta_k|\cosh(b_kx)\rangle\langle\cosh(b_kx)|.
\tag{4.1}
\]
这些级数先作为非负型的单调极限理解，不预设范数收敛。以 $D_a^\pm$ 表示在上述基中对角值为 $\Theta_\infty(\omega_n)$ 的算子。

**定理（[BL] 定理 2）。** 对每个固定 $a>0$ 和固定有限非负原子列，
\[
\begin{aligned}
A_\lambda^-&=D_a^- -T^-_a-B_\lambda|_{\mathcal H_a^-}-\tfrac12|N_\flat\rangle\langle N_\flat|,\\
A_\lambda^+&=D_a^+ +T^+_a-B_\lambda|_{\mathcal H_a^+}+\tfrac12|P\rangle\langle P|.
\end{aligned}
\tag{4.2}
\]
$T_a^\pm$ 是有界非负算子；恒等式是算子恒等式，不只是有限矩阵元的相等。正式记录 `A-SECTOR-STRUCTURE` 保持 `THM`。本节将它的有界性及域衔接接到第 1 节的闭型实现，闭式矩阵元集中放在附录 A。

<a id="SWF-CORNER-BOUNDS"></a>
### 4.2 两个边角算子的不同范数输入（`SWF-CORNER-BOUNDS`）

奇边角的 Gram 矩阵为
\[
\mathcal G_{kk'}=\sqrt{\beta_k\beta_{k'}}\int_{I_a}\sinh(b_kx)\sinh(b_{k'}x)dx.
\]
[BL] 定理 3 给出其正矩阵元：$k\ne k'$ 时
\[
\mathcal G_{kk'}=
\frac{\dfrac{1-\rho_k\rho_{k'}}{b_k+b_{k'}}-
\dfrac{\rho_{k'}-\rho_k}{b_k-b_{k'}}}
{\sqrt{(1-\rho_k)(1-\rho_{k'})}},
\]
而
\[
\mathcal G_{kk}=
\frac{(1-\rho_k^2)/(2b_k)-L\rho_k}{1-\rho_k}.
\tag{4.3}
\]
设 $p_k=(k+\frac12)^{-1/2}$、$\gamma_k=(1+\rho_k)/\sqrt{1-\rho_k}$，
$R_k=p_k^{-1}\sum_{k'\ge0}\mathcal G_{kk'}p_{k'}$。则对任意整数 $K_0\ge0$，
\[
\|T^-_a\|\le t_a:=
\max\left\{\max_{0\le k\le K_0}R_k,
\ \gamma_{K_0+1}\frac\pi2\sqrt{1+\frac1{2(K_0+1)}}\right\}<\infty.
\tag{4.4}
\]

**证明。** 积分双曲函数乘积给出 (4.3)。由指数的单调性，逐元
$\mathcal G_{kk'}\le\gamma_k/(b_k+b_{k'})$；例如 $k>k'$ 时，将分子第二项的分母 $b_k-b_{k'}$ 换成较大的 $b_k+b_{k'}$ 即得到这一上界。对 $k\ge1$，正、递减、凸函数
\[
u\longmapsto\frac1{2(k+u+\frac12)\sqrt{u+\frac12}}
\]
的中点求和不超过从 $-\frac12$ 开始的积分，后者等于 $\pi/(2\sqrt k)$。所以
$R_k\le\gamma_k\frac\pi2\sqrt{1+1/(2k)}$。$k=0$ 的行及其余有限行由通项 $O(k'^{-3/2})$ 收敛。加权 Schur 检验给出 $\|\mathcal G\|\le\sup R_k$，再由 $T^-_a$ 与 Gram 矩阵所定义的算子具有相同范数，得 (4.4)。该论证复用 `A-CORNER-NORM` 的解析部分。

有限行也可作显式截断：对整数 $H\ge0$，同一个逐元界及积分比较给出
\[
0\le R_k-p_k^{-1}\sum_{m=0}^{H}\mathcal G_{km}p_m
\le\gamma_k\sqrt{\frac{k+1/2}{H+1/2}}.
\tag{4.4a}
\]
因此 (4.4) 所需的有限行上界可以由有限和加已知尾项组成；这不是以一个未经控制的无穷和代替认证输入。

**偶边角有界性的显式补证。** 不能把 (4.4) 的奇边角读数直接用于 $T_a^+$。令 $U$ 为乘以 $\operatorname{sgn}x$，它把偶空间酉映到奇空间。对有限部分和，
\[
T^+_{a,K}-U^*T^-_{a,K}U
\]
的核是
$\sum_{k<K}\beta_k\cosh(b_k(|x|-|y|))$。该核一致被
\[
K_a:=\sum_{k\ge0}\beta_k\cosh(b_ka)<\infty
\]
控制，且其尾部可由
\[
\sum_{k\ge K}\beta_k\cosh(b_ka)
\le\frac{2e^{-b_Ka}}{(1-e^{-a})(1-e^{-2a})}
\tag{4.5}
\]
控制。因此核差在算子范数下收敛；$T^-_{a,K}$ 由有界的非负单调收敛在强算子拓扑下收敛，进而 $T^+_{a,K}$ 也强收敛为有界非负算子，且
\[
\|T_a^+\|\le t_a+LK_a.
\tag{4.6}
\]
这补足了使用偶扇区“对角加有界”时所需的显式界；没有声称该界最优，也不把它标为旧正式记录。

回到 (4.2) 的证明：附录 A 的矩阵元代入双曲向量的 Fourier 系数，逐项给出 $D_a^- -T_a^-$ 与 $D_a^++T_a^+$ 的阿基米德部分；原子部分正是 $-B_\lambda$。两侧在公共型核 $E_\infty$ 上相同，而 (4.4)、(4.6) 保证右侧为对角闭型的有界扰动。因此闭包相同，表示定理将逐元相等提升为算子相等。最后加上 (1.4)，得到完整的 (4.2)。这一步只用型核，不先假定算子核。

<a id="SWF-GRAPH-CORE"></a>
### 4.3 算子域与图范数核的明写推论（`SWF-GRAPH-CORE`）

**推论（本次明写，未独立复核）。** 固定 $a>0$，令 $u_n=\langle e_n,u\rangle$。由 (4.2) 可得
\[
\mathcal D_a=
\left\{u\in\mathcal H_a:\sum_{n\in\mathbb Z}
 (1+\log^2(e+|n|))|u_n|^2<\infty\right\},
\tag{4.7}
\]
\[
\mathcal V_a=
\left\{u\in\mathcal H_a:\sum_{n\in\mathbb Z}
 (1+\log(e+|n|))|u_n|^2<\infty\right\}.
\tag{4.8}
\]
相应的图范数、型范数分别与这些加权序列范数等价。$E_\infty$ 因而是 $A_\lambda$ 和 $A_\lambda^\circ$ 的算子核，且 $P_Nu\to u$ 在图范数下成立，$u\in\mathcal D_a$。

**证明。** 合并两个宇称空间后，(4.2) 将算子写成 $D+V$，其中 $D e_n=\Theta_\infty(\omega_n)e_n$，$V$ 有界自伴。固定 $a$ 时
$\Theta_\infty(\omega_n)=\log(e+|n|)+O_a(1)$。有界扰动不改变算子域，且
$\|(D+V)u\|\le\|Du\|+\|V\|\|u\|$ 与反向不等式给出图范数等价。对角域即为 (4.7)；充分移位后同样得到 (4.8)。有限 Fourier 部分和在这些加权序列范数中收敛，故为图范数核。证毕。

[PF] `PF-REALIZE` 末尾只确认型核、未断言本质自伴性；它与上述推论不构成矛盾。这里使用了额外的 `A-SECTOR-STRUCTURE` 和显式边角有界性，不能把“型核”一词本身解释成“算子核”。本次不据此改写 [PF] 的实零点证明或改动其状态；本推论在本稿的用途仅是合法处理 Fourier 强残差及图范数逼近。

## 5. 包含补空间的谱下界，而不是有限矩阵的猜测

<a id="SWF-BLOCK-COUNT"></a>
### 5.1 块下界与准确的蕴含方向（`SWF-BLOCK-COUNT`）

在本节中 $P_*$ 是某个有限坐标块投影，$Q_*=1-P_*$；它可以取完整 Fourier 截断，也可以取一个固定宇称扇区的前若干模。设
\[
T=D+V,\qquad D=\operatorname{diag}(d_j),\quad d_j\to+\infty,
\quad V=V^*\in\mathcal B(\mathcal H),
\]
并已有可证明的补空间下界 $Q_*VQ_*\ge-\kappa Q_*$。写
\[
A_*=P_*TP_*,\quad C_*=P_*VQ_*,\quad D_0=Q_*DQ_*-\kappa Q_*,
\quad
\widetilde T=\begin{pmatrix}A_*&C_*\\C_*^*&D_0\end{pmatrix}.
\]
则 $\widetilde T\le T$，两者具有相同型域和紧预解。

**定理（[BL] 定理 4，`A-BLOCK-LOWER-BOUND`）。** 若
\[
\mu<\inf\operatorname{Sp}(D_0),\qquad
G(\mu)=A_*-\mu-C_*(D_0-\mu)^{-1}C_*^*,
\tag{5.1}
\]
则
\[
\#\{j:\lambda_j(\widetilde T)<\mu\}=n_-(G(\mu)).
\tag{5.2}
\]
因此
\[
n_-(G(\mu))\le j-1\quad\Longrightarrow\quad\lambda_j(T)\ge\mu.
\tag{5.3}
\]
若 $\overline G\le G(\mu)$，还可用充分条件 $n_-(\overline G)\le j-1$。

**证明。** $T-\widetilde T=Q_*(V+\kappa)Q_*\ge0$。令 $\Lambda=D_0-\mu>0$，在型域上配方得到
\[
\langle (x,y),(\widetilde T-\mu)(x,y)\rangle
=\langle x,G(\mu)x\rangle
+\|\Lambda^{1/2}y+\Lambda^{-1/2}C_*^*x\|^2.
\tag{5.4}
\]
$G$ 的负子空间通过 $x\mapsto(x,-\Lambda^{-1}C_*^*x)$ 提升成同维负子空间。反过来，任意负子空间在 $x$ 坐标上的投影单射，且其像是 $G$ 的负子空间。因此负惯性相同，得到 (5.2)。紧预解下负惯性等于低于 $\mu$ 的特征值个数，极小极大原理再给出 (5.3)。$\overline G\le G$ 时负惯性单调，得最后断言。证毕。

**适用到完整 Weil 算子。** 可将 (4.2) 的极点项暂留给下一小节精确处理。对每个实际非零原子 $0<\ell_n<L$，
\[
\|T_{\ell_n}+T_{-\ell_n}\|\le\nu_n,
\qquad \nu_n=\begin{cases}1,&2\ell_n>L,\\2,&2\ell_n\le L.\end{cases}
\]
第一种情形由 $T_{\ell_n}^2=0$ 及其初、末支撑互不相交得到。于是去极点部分可取
\[
\kappa_-=t_a+\sum_nc_n\nu_n,
\qquad \kappa_+=\sum_nc_n\nu_n.
\tag{5.5}
\]
偶扇区只丢掉 $T_a^+\ge0$，没有假装它受奇边角常数控制。$d_j=\Theta_\infty(\omega_j)$ 随正频率增加，补空间对角下界因而可明确定位到首个遗漏频率。

形式化记录 `A-BLOCK-LOWER-BOUND` 的 `name` 字段出现了针对原算子的双向措辞，但其 `concl` 及 [BL] 定理 4 给出的正是 (5.2) 与单向的 (5.3)。这个差别不能抹去。例如取比较块
\[
\widetilde T=\begin{pmatrix}2&1\\1&2\end{pmatrix},\quad
T=\begin{pmatrix}2&1\\1&10\end{pmatrix},\quad \mu=\tfrac32.
\]
补空间对角 $2>\mu$，且 $\widetilde T\le T$；$\lambda_1(T)=6-\sqrt{17}>\mu$，但 $G(\mu)=\frac12-2<0$。加上不耦合的趋于无穷的对角尾即为同样的无穷维例子。此处的二维核对是本次新增的逻辑反例，**不是**真正 Weil 算子的反例。

<a id="SWF-RANK-ONE"></a>
### 5.2 两极点在各扇区的精确 Schur 处理（`SWF-RANK-ONE`）

设目标为 $T_\sigma=T+\sigma|v\rangle\langle v|$，完整偶、奇扇区分别取
$(\sigma,v)=(\frac12,P)$、$(-\frac12,N_\flat)$。写 $v=v_1+v_2$，并设
\[
q=\langle v_2,\Lambda^{-1}v_2\rangle,
\quad w=C_*\Lambda^{-1}v_2,
\quad S=C_*\Lambda^{-1}C_*^*,
\quad z=w+\sigma qv_1.
\]
**定理（[BL] 定理 4′）。** 除 $\Lambda>0$ 外，须有
\[
1+\sigma q>0.
\tag{5.6}
\]
此时比较算子 $\widetilde T+\sigma|v\rangle\langle v|$ 的低于 $\mu$ 的谱计数等于下列有限矩阵的负惯性：
\[
\begin{aligned}
G_\sigma(\mu)={}&A_*+\sigma v_1v_1^*-\mu-S
-\sigma(wv_1^*+v_1w^*)-\sigma^2qv_1v_1^*\\
&+\frac{\sigma}{1+\sigma q}zz^*.
\end{aligned}
\tag{5.7}
\]
从而 $n_-(G_\sigma)\le j-1$ 仍是 $\lambda_j(T_\sigma)\ge\mu$ 的充分条件。

**证明。** 补空间块为 $\Lambda+\sigma v_2v_2^*$，它正定当且仅当 (5.6) 成立。对其使用
\[
(\Lambda+\sigma v_2v_2^*)^{-1}
=\Lambda^{-1}-\frac{\sigma}{1+\sigma q}\Lambda^{-1}v_2v_2^*\Lambda^{-1},
\]
代入耦合 $C_*+\sigma v_1v_2^*$ 的 Schur 补，展开即得 (5.7)。再重复 (5.4) 的配方与比较论证。证毕。

对偶扇区 (5.6) 自动成立；奇扇区必须实际证明 $q<2$。这不是由“扰动只有秩一”自动得到的。为便于代数核对，(5.7) 还可化为
\[
G_\sigma=G+\frac{\sigma}{1+\sigma q}(v_1-w)(v_1-w)^*;
\tag{5.8}
\]
这是对既有公式的本次等价改写，并没有去掉分母的正性前提。

<a id="SWF-TAILS"></a>
### 5.3 一个闭合的尾界与有限认证接口（`SWF-TAILS`）

为了使 (5.7) 不是以未控制的无穷和作为输入，设 $M$ 大于有限块末指标，$Q_M$ 为剩余尾投影，
\[
d_M^{\rm lo}=\inf_{m>M}(d_m-\kappa-\mu)>0,
\qquad v_{>M}=Q_Mv.
\]
将 $S,w,q$ 中的对角补空间求和截到 $m\le M$。其余项满足
\[
0\le S-S_M\le\frac{\|V\|^2}{d_M^{\rm lo}}I,
\quad
\|w-w_M\|\le\frac{\|V\|\|v_{>M}\|}{d_M^{\rm lo}},
\quad
0\le q-q_M\le\frac{\|v_{>M}\|^2}{d_M^{\rm lo}}.
\tag{5.9}
\]
**证明。** 对角性使尾投影与 $\Lambda^{-1}$ 对易，且尾部 $0\le\Lambda^{-1}\le(d_M^{\rm lo})^{-1}$。分别将其夹在 $C_*Q_M$ 与其伴随、$C_*Q_M$ 与 $v_{>M}$、以及两个 $v_{>M}$ 之间，再用 $\|C_*\|\le\|V\|$。证毕。

这是本次给出的保守通用尾界，不替代 [BL] 引理 5 或 [RT] `A-REFINED-FAR-TAIL` 的精细展开。它对固定窗口随 $M\to\infty$ 收敛，第一项仅由 $d_M^{\rm lo}\asymp\log M$ 保证，不能据此声称足以分辨指数小的谱尺度。可计算的 $\|V\|$ 上界由 (4.4)、(4.6) 和原子范数给出。

附录 A 给出的极点 Fourier 系数还使尾向量范数显式。对 $M\ge1$，令
\[
C_N=\frac{2\sqrt{2L}\sinh(a/2)}\pi,
\qquad C_P=\frac{\sqrt{2/L}\,L^2\sinh(a/2)}{2\pi^2},
\]
则在奇、偶基中分别有
\[
\|(N_\flat)_{>M}\|\le C_N M^{-1/2},
\qquad \|P_{>M}\|\le C_P(3M^3)^{-1/2}.
\tag{5.10}
\]
证明是从系数逐项取 $C_N/m$、$C_P/m^2$，再比较 $\sum_{m>M}m^{-2}$、$\sum_{m>M}m^{-4}$ 与积分。不能混用两个宇称的衰减阶。

有限计算若给出实对称中点矩阵 $G_c$ 及逐元误差半径 $E_{ij}=E_{ji}\ge0$，则 $\varepsilon=\max_i\sum_jE_{ij}$ 保证
$G_c-\varepsilon I\le G_\sigma$。正分母 (5.6) 必须先用包含尾部的区间验证，不能在跨零的区间上求逆。随后可对这个 Loewner 下界作可验证合同变换；若 $\|W^TW-I\|<1$，则 $W$ 可逆，惯性保持。每个 Gershgorin 连通分支所含圆盘数给出其中的特征值数，将接触 $(-\infty,0)$ 的分支所含圆盘数相加，得到负惯性的上界。连同 (5.3)，这就是从有限矩阵到无穷维下界的实际闭合链。

[BL] 引理 6 和正式 `A-BLOCK-LOWER-BOUND` 保留这种认证方法的 `THM` 状态；具体运行记录属于各自 `THM-CA` 证书。本次只整理方法、证明 (5.9)–(5.10)，未重新执行旧证书，也不把普通浮点矩阵的特征值当成认证输出。

## 6. 截断、范数与投影：输出类型必须分开

<a id="SWF-RITZ-RESIDUAL"></a>
### 6.1 固定参数的 Ritz 极限与完整残差（`SWF-RITZ-RESIDUAL`）

固定 $\lambda$，将 $q_\lambda$ 限制到 $E_N$，得到完整有限矩阵 $A_{\lambda,N}$。对每个固定序号 $j$，当 $2N+1\ge j$ 时，
\[
\lambda_j(A_\lambda)\le\lambda_j(A_{\lambda,N}),
\qquad \lambda_j(A_{\lambda,N})\downarrow\lambda_j(A_\lambda).
\tag{6.1}
\]
**证明。** 子空间嵌套和极小极大原理给出上界与单调性。取前 $j$ 个真本征向量，利用公共型核逐个逼近；在这个有限维空间上，Gram 矩阵和型矩阵同时收敛，所以最大 Rayleigh 商趋于 $\lambda_j(A_\lambda)$。这给出所需反向极限不等式。第 4 节的图范数核还允许用实际 Fourier 部分和完成这种逼近。证毕。

这只是固定 $\lambda,j$ 的结论，没有显式收敛率或 $\lambda$ 一致阈值；有限截断中处处严格的差可以在极限中趋零，不能反向推出无穷维严格分离。

若 $u_N\in E_N$ 是归一化 Ritz 向量、$A_{\lambda,N}u_N=\tau_Nu_N$，则 $u_N\in\mathcal D_a$ 且
\[
P_N(A_\lambda-\tau_N)u_N=0,
\qquad r_N=(A_\lambda-\tau_N)u_N=(1-P_N)A_\lambda u_N,
\]
\[
\|r_N\|^2=\|A_\lambda u_N\|^2-\tau_N^2.
\tag{6.2}
\]
证明分别使用压缩定义、算子域隶属及 $\langle u_N,A_\lambda u_N\rangle=\tau_N$。有限矩阵残差为零不是完整残差为零。式 (6.2) 的右侧必须用完整强作用及无穷尾计算或包络，不能只在同一个有限矩阵中计算两项再相减。该接口是基础型核和算子实现的本次明写推论，不改变任何有限维证书的适用范围。

<a id="SWF-WEAK-RESIDUAL"></a>
### 6.2 型对偶残差与强残差不是同一个量（`SWF-WEAK-RESIDUAL`）

令 $\beta=C_\lambda+n_a+1$，则 $A_\lambda+\beta\ge1$。在 $\mathcal V_a$ 上采用精确范数
\[
\|v\|_{\mathcal V,\beta}^2=q_\lambda[v]+\beta\|v\|^2.
\]
对 $u\in\mathcal V_a$ 和实数 $\tau$，定义反线性泛函
\[
\mathcal R_{\tau,u}(v)=q_\lambda(v,u)-\tau\langle v,u\rangle.
\]
设 $(\theta_j,\phi_j)$ 是完整算子的正交本征系，$u_j=\langle\phi_j,u\rangle$。谱展开给出
\[
\|\mathcal R_{\tau,u}\|_{\mathcal V_\beta^*}^2
=\sum_j\frac{|\theta_j-\tau|^2}{\theta_j+\beta}|u_j|^2.
\tag{6.3}
\]
而当 $u\in\mathcal D_a$ 时，强残差范数为
\[
\|(A_\lambda-\tau)u\|^2=\sum_j|\theta_j-\tau|^2|u_j|^2.
\tag{6.4}
\]
**证明。** $\|v\|_{\mathcal V,\beta}^2=\sum_j(\theta_j+\beta)|v_j|^2$。将 $\mathcal R(v)=\sum_j(\theta_j-\tau)\overline{v_j}u_j$ 视为该加权 $\ell^2$ 空间的连续泛函，Riesz 表示即给出 (6.3)；右端有限，因为其权重受常数倍 $\theta_j+\beta$ 控制。对算子域使用谱定理即为 (6.4)。证毕。

这是本次补入的范数接口。它说明一个仅在型对偶范数下成立的重建误差，不能无条件移入需要 $L^2$ 强残差的谱估计。

<a id="SWF-PROJECTION"></a>
### 6.3 分离条件明确的谱投影估计（`SWF-PROJECTION`）

**命题（本次补写的谱定理接口）。** 设 $J\subset\mathbb R$ 为 Borel 集，$\mathsf P_J=1_J(A_\lambda)$。若已另行证明
\[
\delta=\inf\{|\theta-\tau|:\theta\in\operatorname{Sp}(A_\lambda)\setminus J\}>0,
\]
则对每个 $u\in\mathcal D_a$，
\[
\|(1-\mathsf P_J)u\|\le\delta^{-1}\|(A_\lambda-\tau)u\|.
\tag{6.5}
\]
若只知 $u\in\mathcal V_a$，相应需要的是另一个下界
\[
\eta=\inf_{\theta\in\operatorname{Sp}(A_\lambda)\setminus J}
\frac{|\theta-\tau|}{\sqrt{\theta+\beta}}>0,
\]
此时
\[
\|(1-\mathsf P_J)u\|\le\eta^{-1}\|\mathcal R_{\tau,u}\|_{\mathcal V_\beta^*}.
\tag{6.6}
\]
**证明。** 在 (6.4) 或 (6.3) 中只保留 $\theta_j\notin J$ 的项，以 $\delta^2$ 或 $\eta^2$ 提取它们的系数和即可。证毕。

输出是对**整个谱子空间**的距离，不是预先指定的基态方向。若另知 $\operatorname{rank}\mathsf P_J=1$、$\|u\|=1$ 且右端小于 $1$，才可正规化 $\phi=\mathsf P_Ju/\|\mathsf P_Ju\|$ 并得
\[
\|u-\phi\|\le\sqrt2\|(1-\mathsf P_J)u\|.
\tag{6.7}
\]
这是由 $\langle\phi,u\rangle=\sqrt{1-\|(1-\mathsf P_J)u\|^2}$ 得到的相位固定估计。近零谱簇的存在、向该簇投影的逼近、该簇秩一、该簇就是最低谱，仍是四个不同陈述。

<a id="SWF-GROUND-INTERFACE"></a>
### 6.4 能识别基态时，究竟已经输入了什么（`SWF-GROUND-INTERFACE`）

**条件推论。** 对完整算子的归一化 $u\in\mathcal D_a$，令
$\tau=q_\lambda[u]$、$\varepsilon=\|(A_\lambda-\tau)u\|$。若有经独立方法证明的
\[
\tau<\ell_2\le\lambda_2(A_\lambda),
\tag{6.8}
\]
则基态单重。若 $\mathsf P_0$ 为整个基态空间的投影，则
\[
\|(1-\mathsf P_0)u\|\le\frac\varepsilon{\ell_2-\tau},
\qquad
\tau-\frac{\varepsilon^2}{\ell_2-\tau}
\le\lambda_1(A_\lambda)\le\tau.
\tag{6.9}
\]

**证明。** 变分原理给出 $\lambda_1\le\tau$。若基态重数至少二，则 $\lambda_2=\lambda_1\le\tau$，与 (6.8) 矛盾。其余谱距 $\tau$ 至少 $\ell_2-\tau$，所以 (6.5) 给出投影界。对 $u$ 的谱测度积分，谱上
$(\theta-\lambda_1)(\theta-\ell_2)\ge0$，从而
\[
0\le\int(\theta-\lambda_1)(\theta-\ell_2)d\mu_u(\theta)
=\varepsilon^2-(\tau-\lambda_1)(\ell_2-\tau).
\]
重排即得特征值下界。这是此处实际使用的 Temple 型版本，只要求 $u\in D(A_\lambda)$，不要求 $u\in D(A_\lambda^2)$。证毕。

式 (6.8) 可以由第 5 节对**完整对象**的谱计数下界提供；它不能由“Ritz 第二值”作为上界来代替。只认证一个宇称扇区的第二特征值，也不足以排除另一个宇称扇区的低谱。本文证明的是这个条件接口，并未产生对所有 $\lambda$ 的 $\ell_2$ 或 $\varepsilon/(\ell_2-\tau)$ 控制。对 GAP2 的任何实际调用都必须分别提供完整残差、谱分离、谱簇位置与秩的输入。

## 7. 参数范围、来源差异与交接

<a id="SWF-ATOMIC-SCOPE"></a>
### 7.1 窗口增长与原子范围（`SWF-ATOMIC-SCOPE`）

在同一个固定窗口里遗漏原子集合 $\mathcal M$，完整算子与遗漏后的算子之差为
\[
-\sum_{n\in\mathcal M}c_n(T_{\ell_n}+T_{-\ell_n}),
\qquad
\|A_\lambda-A_{\lambda,\rm reduced}\|\le2\sum_{n\in\mathcal M}c_n.
\tag{7.1}
\]
可按 (5.5) 改善单项常数，且 $\ell_n=L$ 的项为零。由 (1.5) 看似非负的原子能量，还包含 $C_\lambda$ 中的 $2c_n$；两者同时改变后净差就是 (7.1)，不定号。既有 `A-PRIME-BLOCK-WARN` 的失效推理不能作为下界输入，而这个精确差式应保留。

若 $1<\lambda_1<\lambda_2$，将支于 $I_{\log\lambda_1}$ 的型域向量零延拓到较大窗口，完整型的取值保持相同：已有项不变，新出现的原子位移至少为旧窗口长，压缩相关为零；极点核的配对也不变。公共型域成员资格由同一个全实线 $m_\infty$ 积分判断。因此各个固定宇称扇区的第 $j$ 特征值随 $\lambda$ 非增。证明是对这些嵌套的型域子空间应用极小极大原理；这是 [BL] 推论 6、`A-SECTOR-MONOTONE-K` 的证明链。它允许按照正确端点方向拼接逐点上下界，但不意味着每个数值常数也随之获得区间一致认证。

[PL] 的近零簇主定理已经以完整 $A_\lambda$ 陈述，应在第三专题读取其残差恒等式、传输下界与相应证明后复用；本稿只核对其对象和主陈述，不将其当作本稿承重引理。[OP] 的 `thm:reconstruction` 则要求有限素数集 $\mathcal P$ 包含所有 $p\le\lambda^2$，试验函数具有明确的零延拓 $H^2$ 控制，其误差阶为 $O_{\lambda,\mathcal P}(\log(N+2)/(N+1))$。那里是加权多项式投影，不是本文的 $P_N$。其固定 $\mathcal P=\{2\}$ 的次数极限不能直接用于增长素数集；本稿没有审核其重建证明，也不据主陈述调用该估计。两篇论文的完整处理留在第三专题，不在本次记录重复扩写。

<a id="SWF-SOURCE-BOUNDARIES"></a>
### 7.2 本次发现或明确处理的差异（`SWF-SOURCE-BOUNDARIES`）

**谱下界的逻辑方向。** `records/audit_thirty/records.jsonl` 中 `A-BLOCK-LOWER-BOUND.name` 的双向措辞比其 `concl` 及 [BL] 定理 4 强。本稿只用 (5.2) 的比较算子等式及 (5.3) 的原算子充分条件，并给出不能反推的模型。建议主会话仅修订该名称的措辞，不改写有效定理或旧证书。

**角算子数值界的量词。** [BL] 定理 3(c) 的正文把一个数值上界写到 $L\in[\log1.3,\log3]$ 的区间；固定正式记录 `A-CORNER-NORM` 的后续范围注释明确将这些数值读数限定在证书各自格点，不对格点之间作断言。本稿采用对每个固定 $a$ 有效的符号界 (4.4)，没有导入那个未经同等范围证明的数值一致界。若后续需要区间常数，必须提交相应区间认证或解析比较。

**型核与算子核。** [PF] `PF-REALIZE` 只提供型核；`SWF-GRAPH-CORE` 另经 Fourier 对角结构及边角有界性得到图范数核。这是本次把额外输入接合后的推论，不能回写成原合并稿已经作出的断言。它不自动补齐其他论文应用本质自伴性定理时的全部分布、正则性或零点机制假设。

**原件身份与数学状态。** [CS]、[IM] 区分当前路径、原件身份与收录范围；其中 [MR] 的 `source_archive_only_not_formal_corpus_index`、`included_in_current_audit_thirty_archive=false` 和导入时 `mathematical_audit_performed=false` 均被保留。[CS] 前两篇 Route C 论文的历史来源提交也不替代本稿的固定基线。本文只对实际调用的 [MR] 域证明作本次局部核对，对其余部分不作全篇复核声明。

<a id="SWF-HANDOFF"></a>
### 7.3 交接说明（`SWF-HANDOFF`）

本次记录完成一个完整的第一专题：以 [PF] 的现成分解与实现为基础，接入 [MR] 已有 $H^1$ 域证明，连续归并 [RT] 的端点测度型表示与 [BL] 的扇区结构、块下界及秩一 Schur 公式，再给出完整强残差、型对偶残差、谱投影和条件基态识别的明确接口。所有主要陈述的来源、原标签、正式记录与本次处理方式列于同目录 `reorganization/chat-drafts/CLAIM-MAP.tsv`；该表不是新的 GAP2 依赖数据库。

主会话可按如下稳定标签引用：对象与域用 `SWF-BASE`；端点强作用与压缩用 `SWF-ENDPOINT-ACTION`、`SWF-STRONG-COMPRESSION`；试验型矩阵用 `SWF-G-KERNEL`、`SWF-G-MOMENTS`；无穷补空间下界用 `SWF-BLOCK-COUNT`、`SWF-RANK-ONE`；残差与谱分离的分别输入用 `SWF-WEAK-RESIDUAL`、`SWF-PROJECTION`、`SWF-GROUND-INTERFACE`。需要图范数核时，须连同本次补证状态引用 `SWF-GRAPH-CORE`，不能只引 `PF-REALIZE`。

尚未提供的是 GAP2 实际候选向量的正规化下界、完整残差的目标尺度、相应谱隔离与位置／秩识别，以及增长窗口或增长素数集的一致控制。主会话读到真实消费者 ID 后，可将上述标签挂入相应既有目标，并补填映射表消费者字段；在此之前均按辅助输入保留，不标“核心”。第二专题的重数转移与实零点关系、第三专题的泄漏与加权多项式重建尚未在本次记录完成；其已有完整论文应优先复用。与这些实际接口无关的高阶矩、零点采样及其他旁支只留作后续队列，不加入本次记录承重材料。

本稿没有改动 已删除的 GAP2 历史来源、已删除的 GAP2 历史来源、已删除的 GAP2 历史来源、仓库入口、原 attempts、原论文、正式索引或既有证书。相关状态差异和修改建议均止于本稿。

## 附录 A. 完整矩阵的可调用闭式

<a id="SWF-MATRIX"></a>
### A.1 去极点矩阵元及完整极点坐标（`SWF-MATRIX`）

此附录归并 [BL] 定理 1、推论 1.1，正式记录为 `A-SECTOR-STRUCTURE`，`THM`。目的仅是给第 4–5 节提供精确矩阵输入，不重新运行引擎。以下和式均针对固定 $a$ 及有效 $0<\ell_n<L$ 的原子。

令
\[
\mathcal J_j=
\operatorname{Im}\psi(\tfrac14+\tfrac{i\omega_j}2)
-2\sum_{k\ge0}\rho_k\frac{\omega_j}{b_k^2+\omega_j^2}
+2\sum_nc_n\sin(\omega_j\ell_n),\qquad \mathcal J_0=0.
\tag{A.1}
\]
在 $e_j$ 基中，记 $Q^\circ_{ij}=q^\circ_\lambda(e_i,e_j)$。若 $i\ne j$，
\[
Q^\circ_{ij}=(-1)^{j-i}\frac{\mathcal J_j-\mathcal J_i}{2\pi(j-i)}.
\tag{A.2}
\]
对角项为
\[
\begin{aligned}
Q^\circ_{jj}={}&\Theta_\infty(\omega_j)
+\frac1{2L}\operatorname{Re}\psi'(\tfrac14+\tfrac{i\omega_j}2)
-\frac2L\sum_{k\ge0}\rho_k
\frac{b_k^2-\omega_j^2}{(b_k^2+\omega_j^2)^2}\\
&-2\sum_nc_n\frac{L-\ell_n}{L}\cos(\omega_j\ell_n).
\end{aligned}
\tag{A.3}
\]
这些是去极点矩阵元；完整矩阵必须加上 (1.4)，不能因公式中出现素数项就称其已经完整。

**计算依据。** 对 $0<s<L$，两个零延拓指数模的重叠区间长为 $L-s$。当 $i\ne j$，直接积分得到
\[
\langle e_i,(T_s+T_{-s})e_j\rangle
=\frac{2(-1)^{j-i}}{L(\omega_j-\omega_i)}
\bigl(\sin(\omega_is)-\sin(\omega_js)\bigr).
\]
将其代入跳跃型得到 (A.2)，其中
$\mathcal J_j=2\int_0^L\sin(\omega_js)\nu(s)ds+2\sum_nc_n\sin(\omega_j\ell_n)$。
逐个积分指数密度，再用 digamma 部分分式级数，即为 (A.1)。对角的阿基米德边界修正逐 $k$ 等于
\[
\frac2L(1-\rho_k)\frac{b_k^2-\omega_j^2}{(b_k^2+\omega_j^2)^2};
\]
其不带 $\rho_k$ 的和为 $\frac1{2L}\operatorname{Re}\psi'$。原子压缩直接给出 (A.3) 的最后一项。收敛依据是固定参数下相应 $b_k^{-2}$ 型可求和控制；带 $\rho_k$ 的余项还带几何因子。

对 $i,j\ge1$、$i\ne j$，奇、偶实基的非对角元分别为
\[
Q^{\circ,-}_{ij}=(-1)^{i+j}\frac{i\mathcal J_j-j\mathcal J_i}{\pi(j^2-i^2)},
\quad
Q^{\circ,+}_{ij}=(-1)^{i+j}\frac{j\mathcal J_j-i\mathcal J_i}{\pi(j^2-i^2)}.
\tag{A.4}
\]
偶基零行与对角分别为
\[
Q^{\circ,+}_{0j}=(-1)^j\frac{\mathcal J_j}{\sqrt2\pi j},\quad
Q^{\circ,\pm}_{jj}=Q^\circ_{jj}\pm\frac{\mathcal J_j}{2\pi j}\ (j\ge1),
\quad Q^{\circ,+}_{00}=Q^\circ_{00}.
\tag{A.5}
\]
极点坐标为
\[
\langle f_j,N_\flat\rangle
=-4\sqrt{2/L}(-1)^j\frac{\omega_j\sinh(a/2)}{1/4+\omega_j^2},
\tag{A.6}
\]
\[
\langle h_j,P\rangle
=2\sqrt{2/L}(-1)^j\frac{\sinh(a/2)}{1/4+\omega_j^2}\ (j\ge1),
\qquad \langle h_0,P\rangle=\frac{8\sinh(a/2)}{\sqrt L}.
\tag{A.7}
\]
按 (A.6)—(A.7) 加上相应的负、正秩一矩阵，得到完整奇、偶矩阵。常数模 $h_0$ 及其 $\sqrt2$ 因子不可遗漏。

## 固定来源对照

正文所有来源均读取于页首固定提交；以下缩写仅便于引用，不是新的记录 ID。`records/audit_thirty/records.jsonl` 用来核对正式记录状态，证明则以实际论文、attempt 的指定标签为依据。`records/audit_thirty/state.md` 未作为证明输入。

- **[PF]** `route-a/papers/polefree-weil-form.md`。规范合并稿；本稿承重标签为 `PF-LK`、`PF-POLE`、`PF-PRIME`、`PF-DECOMP`、`PF-REALIZE`、`PF-REFLECT`。`PF-GROUND` 仅用于划定去极点结论的范围。
- **[RA]** `route-a/overview.md`，对象章节及记号契约；用作对象定位，不代替证明。
- **[BL]** `route-a/legacy/attempts/finite/block-lower-bound.md`，定理 1–4、4′、引理 6、推论 6；解析结构、块下界与认证方法。
- **[RT]** `route-a/legacy/attempts/finite/refined-tails-window.md`，第 4 节定理 G 及矩公式；精细谱尾部分本次记录不作为新增承重输入。
- **[MC]** `route-a/legacy/attempts/finite/moment-certificates.md`，指定域／强作用与矩证明段落；原有特定向量结论不扩大成一般谱识别。
- **[MR]** `route-c/papers/Multiplicity Transfer and Regularity Defects for Semilocal Weil Operators.tex`，`sec:operator`、`lem:cores`、`prop:primitive-domain`、`eq:H1-action`、`eq:H1-Fourier`；指定证明已阅读，本稿不审核其余全篇。
- **[CS]** `route-c/papers/CURRENT-SOURCES.json`；**[IM]** `route-c/papers/IMPORT-2026-10-13-route-a-multiplicity.json`。仅用于原件身份与收录状态。
- **[PL]** `route-c/papers/Prolate Leakage and Near-Zero Spectral Clusters of the Semilocal Weil Operator.tex`，`thm:main` 及设定；本次记录只作覆盖定位。
- **[OP]** `route-c/papers/Orthogonal Polynomials of the Semilocal Euler-Gamma Measure-Effective Reconstruction of the Weil Form and an Arcsine Limit Theorem at the Prime Two.tex`，`thm:reconstruction` 与设定；本次记录只作范围定位，不使用未审读证明。

[PF]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/papers/polefree-weil-form.md
[RA]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/01-ROUTE-A.md
[BL]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/attempts/A/finite/block-lower-bound.md
[RT]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/attempts/A/finite/refined-tails-window.md
[MC]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/NCG-RH-audit_thirty/attempts/A/finite/moment-certificates.md
[MR]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/Multiplicity%20Transfer%20and%20Regularity%20Defects%20for%20Semilocal%20Weil%20Operators.tex
[CS]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/CURRENT-SOURCES.json
[IM]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/IMPORT-2026-10-13-route-a-multiplicity.json
[PL]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/Prolate%20Leakage%20and%20Near-Zero%20Spectral%20Clusters%20of%20the%20Semilocal%20Weil%20Operator.tex
[OP]: https://github.com/Lorie-nyan/RH/blob/782b04a36528bdd11dd086fec47de896affa2671/route-c/papers/Orthogonal%20Polynomials%20of%20the%20Semilocal%20Euler-Gamma%20Measure-Effective%20Reconstruction%20of%20the%20Weil%20Form%20and%20an%20Arcsine%20Limit%20Theorem%20at%20the%20Prime%20Two.tex
