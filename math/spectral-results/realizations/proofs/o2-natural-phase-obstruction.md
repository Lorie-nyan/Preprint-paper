# 路线 C O2：零点预算之后的自然相位障碍

日期：2026-10-17。规则：WR-1。实际研究对象仍为 $\mathcal P=\{2\},\sigma=1/2$。本稿接续同日《固定实点预解的定量截断与实际原权的交错约束》及《实际零点密度、有界误差与可和预算》。本文新证明只经作者自查，状态为 `proved_pending_review`。

**本次记录没有完成实际 N1 或 N2，也没有新增一个实际正参数 LC／LP 子域。** 新增的严格结果是一个针对推理接口的反例：上一轮的零点累计密度、平方可和预算，即使再加上 $a_n-\alpha_n=O(1)$ 和零点相对误差 $O(j^{-1/2})$，仍不足以推出全部正参数 LC。下面给出一个固定的代理 Jacobi 序列，其两条原形式链在一个预先指定的 $\lambda_*>0$ 为 LP，在所有其他 $\lambda>0$ 为 LC。代理系数不随待判参数 $\lambda$ 改变。

这不是实际 Gamma×Euler 权的反例，也不否定实际 N1。它将上一轮尚未证明的“自然变量 $\sqrt j$ 可能共振”线索变为完整离散证明，明确指出后续实际证明必须支付的相位信息。既有实际定理和审查等级均不改变。

## 1. 实际对象、承重输入和验收边界

实际权、正首项规范和算子为
\[
w(t)=\frac{\pi^{-1/2}|\Gamma(1/4+it/2)|^2}{1-2q\cos(\omega t)+q^2},\quad
q=2^{-1/2},\quad\omega=\log2,
\]
\[
tp_n=a_np_{n+1}+a_{n-1}p_{n-1},\qquad
\alpha_n=\sqrt{(n+1)(n+1/2)},\quad a_{-1}=0,
\]
\[
T_0(\lambda)=\overline{[-J^2+8\pi\lambda^2N+(2\pi\lambda^2-1/4)I]|_{c_{00}}}.
\tag{1.1}
\]
内积第一变量线性；矩阵计算使用列向量及 $x^*Ay$。原负非对角链经 $u_j=(-1)^jv_j$ 后，非对角元为正。记
\[
A_j^{(r)}=a_{2j+r}a_{2j+r+1},\quad
D_j^{(r)}=-a_{2j+r-1}^2-a_{2j+r}^2+16\pi\lambda^2j
+8\pi\lambda^2r+2\pi\lambda^2-1/4.
\tag{1.2}
\]
尾解空间是 $j\ge1$ 的二维递推解空间；亏指数仍由保留第零行的极小闭包计算。

实际 N1 要求有效 $C_R,n_0$，使原 $T=I-(\sqrt2/3)(U+U^*)$ 的尾逆角元满足
\[
|\mathscr R_{n+1}-\mathscr R_n|\le C_R(n+1)^{-1/2}\quad(n\ge n_0).
\tag{1.3}
\]
已有正首项接口为 $a_n^2/\alpha_n^2=\mathscr R_{n+1}/\mathscr R_n$。第一份接续主稿的加权逆证明及共同上端预算已完整读取，继续给
\[
|(\mathscr R_{n+1}-\mathscr R_n)-G_{n,(n+2)^3}|
\le C_{\rm cut}(n+2)^{-4/5}.
\tag{1.4}
\]
有限矩阵族的 $G_{n,(n+2)^3}=O(n^{-1/2})$ 全称估计仍未取得。本文没有将 (1.4) 重新计为 N1。

实际 N2 的量词仍是
\[
\forall\lambda>0\quad\forall r\in\{0,1\}:\qquad
d_r(\lambda)=\dim\ker((T_0^{(r)}(\lambda))^*-iI)\in\{0,1\}\text{ 的确定值}.
\tag{1.5}
\]
不预设 $d_r=1$。

第二份接续主稿 ZD-1、ZD-2、SR-1、SR-2、DS-1 的证明和作者自查已读取。置
\[
b=(1-q)^{-2},\quad M_0=2\sqrt2\pi,\quad
F_j=\frac{(1/2)_j(1/4)_j}{j!(3/4)_j},\quad
\gamma=\frac{\Gamma(3/4)}{\sqrt\pi\Gamma(1/4)},
\]
\[
\bar P_j=\frac1{\sqrt b}|p_{2j}^0(0)|,
\quad\bar Q_j=\sqrt b\,|Q_{2j+1}^0(0)|,
\quad\zeta=\frac{bM_0}{2\gamma}.
\tag{1.6}
\]
参考恒等式和量级为
\[
\alpha_{2j}\bar P_j\bar Q_j=1,\quad
\alpha_{2j+1}\bar Q_j\bar P_{j+1}=1,
\quad\bar P_j^2=\frac{F_j}{bM_0},\quad
\bar Q_j^2=\frac{bM_0}{\alpha_{2j}^2F_j},
\quad F_j=\frac\gamma j+O(j^{-2}).
\tag{1.7}
\]
对实际 $P_j=|p_{2j}(0)|,Q_j=|Q_{2j+1}(0)|$，已有累计平方密度相对 (1.6) 为有效 $O(1)$，以及
\[
\sum_j\left[\zeta(P_j-\bar P_j)^2+\zeta^{-1}(Q_j-\bar Q_j)^2\right]<\infty,
\]
\[
\sum_j\frac{\log^2(P_j/\bar P_j)+\log^2(Q_j/\bar Q_j)}{j+1}<\infty,
\quad\sum_n\frac{\log^2(a_n/\alpha_n)}{\alpha_n}<\infty.
\tag{1.8}
\]
这些依旧是实际原权结论；以下代理定理只检验能否仅从这些预算推出 (1.5)。

## 2. 新定理：任意指定正参数处的孤立 LP 障碍

**定理 NP-1。** 任取 $\lambda_*>0$，令 $k_*=4\sqrt\pi\lambda_*$。存在一个固定正序列 $\widehat a_n$，其参考系数仍为 $\alpha_n$，满足：

1. $\widehat a_n-\alpha_n=O(1)$，且 $\log(\widehat a_n/\alpha_n)=O((n+1)^{-1})$。它有正有界标量比值表示 $\widehat a_n^2/\alpha_n^2=\widehat R_{n+1}/\widehat R_n$，并有 $|\widehat R_{n+1}-\widehat R_n|=O((n+1)^{-1})$。可使全部 $\widehat R_n$ 落在实际角元的允许区间 $[a_+^{-1},a_-^{-1}]$，其中 $a_\pm=1\pm2\sqrt2/3$。
2. 其一致规范的零点数据 $\widehat P_j,\widehat Q_j$ 满足
\[
\log(\widehat P_j/\bar P_j)=O(j^{-1/2}),\qquad
\log(\widehat Q_j/\bar Q_j)=O(j^{-1/2}),
\tag{2.1}
\]
\[
\sum_j\bigl(|\widehat P_j^2-\bar P_j^2|+
|\widehat Q_j^2-\bar Q_j^2|\bigr)<\infty.
\tag{2.2}
\]
它满足 (1.8) 以及相应相邻 $t$ 梯度平方可和；$\sum_n|1/\widehat a_n-1/\alpha_n|<\infty$。其累计密度因此具有与实际预算相同的对数主项和有界误差。还可使第一类累计误差非负，并使 (2.2) 的总量任意小。
3. 将这个**同一个** $\widehat a_n$ 代入 (1.1)—(1.2) 的算子族，得到
\[
\widehat d_0(\lambda)=\widehat d_1(\lambda)=
\begin{cases}0,&\lambda=\lambda_*,\\1,&\lambda>0,\ \lambda\ne\lambda_*.
\end{cases}
\tag{2.3}
\]
在非共振参数处，全部 $z=i$ 尾解为 $O(j^{-3/4})$，且存在由明确系数级数构造的正定能量证书。在共振参数处，每条链均有一个 $z=0$ 尾解，其首坐标为 $j^{-1/4}$ 乘正弦或余弦主项，因而不平方可和。

**对象边界。** $\widehat R_n$ 只是明确的标量序列；没有证明它是实际 $U$ 压缩逆的角元。定理也没有断言 $\widehat a_n$ 的谱测度等于实际 $w(t)dt$，或与 $w_0dt$ 全局可比。因此它否定的是“只消费上述预算即可判全部正参数 LC”的推理，不是否定实际 O2。

## 3. 序列构造及全部标量预算

先在充分大的整数 $J$ 之后定义
\[
\eta_j=\frac{\sin(2k_*\sqrt j)}{k_*\sqrt j}\quad(j\ge J).
\tag{3.1}
\]
有限头稍后选定。置
\[
\widehat P_j=\bar P_j e^{\eta_j},\qquad
\widehat Q_j=\bar Q_j e^{-\eta_j},
\]
\[
\widehat a_{2j}=\alpha_{2j},\qquad
\widehat a_{2j+1}=\alpha_{2j+1}e^{\eta_j-\eta_{j+1}}.
\tag{3.2}
\]
它们严格为正，且 (1.7) 直接给
\[
\widehat a_{2j}\widehat P_j\widehat Q_j=1,
\qquad\widehat a_{2j+1}\widehat Q_j\widehat P_{j+1}=1.
\tag{3.3}
\]
取总质量 $\widehat M=\widehat P_0^{-2}$，则 $\widehat P_0=\widehat M^{-1/2}$、$\widehat Q_0=\sqrt{\widehat M}/\widehat a_0$，零点递推与第二类初值完全一致。这不是任意拼接两类数据。若需测度实现，$\widehat a_n\asymp n$ 和 Carleman 判据给唯一自伴 Jacobi 乘法实现；以质量 $\widehat M$ 归一化其循环谱测度即可。其偶性来自中对角为零。这里不需要识别该谱测度的密度。

令 $c=1/k_*,\nu=2k_*$，把尾部延为实函数 $\eta(t)=c t^{-1/2}\sin(\nu\sqrt t)$。有
\[
\eta'(t)=\frac{c\nu}{2t}\cos(\nu\sqrt t)
-\frac c{2t^{3/2}}\sin(\nu\sqrt t).
\tag{3.4}
\]
因此 $\eta_j-\eta_{j+1}=O(j^{-1})$。结合 $\alpha_{2j+1}=2j+7/4+O(j^{-1})$ 得
\[
\delta_j:=\widehat a_{2j+1}-\alpha_{2j+1}
=-c\nu\cos(\nu\sqrt j)+O(j^{-1/2})
=-2\cos(2k_*\sqrt j)+O(j^{-1/2}).
\tag{3.5}
\]
常数允许依赖固定 $k_*,J$；不声称对 $k_*\downarrow0$ 一致。令
\[
\widehat R_{2j}=\widehat R_{2j+1}=e^{-2\eta_j}.
\tag{3.6}
\]
比值表示严格成立，(3.4) 和指数函数的均值定理给所需 $O(j^{-1})$ 相邻差。只要全部 $|\eta_j|\le1/4$，便有 $e^{-1/2}\le\widehat R_n\le e^{1/2}$，此区间严格包含于定理的允许区间。

由 $\bar P_j,\bar Q_j\asymp j^{-1/2}$ 和 $\eta_j=O(j^{-1/2})$，
\[
\widehat P_j-\bar P_j=O(j^{-1}),\quad
\widehat Q_j-\bar Q_j=O(j^{-1}),\quad
\widehat P_j^2-\bar P_j^2=O(j^{-3/2}),\quad
\widehat Q_j^2-\bar Q_j^2=O(j^{-3/2}).
\tag{3.7}
\]
于是 (2.1)—(2.2)、(1.8) 均成立；逆系数差为 $O(n^{-2})$，绝对可和。若定义 $\widehat t_{2j}=\sqrt\zeta\widehat P_j,\widehat t_{2j+1}=\widehat Q_j/\sqrt\zeta$，则 $\widehat t-\bar t\in\ell^2$。参考 $\bar t$ 的相邻梯度在上一稿 SR-2 证明中已严格可和；或者直接由 (1.7) 的参考乘积展开得到 $\Delta\bar t=O(n^{-3/2})$。故
\[
\sum_n(\widehat t_n-\widehat t_{n+1})^2<\infty.
\tag{3.8}
\]

下面安排可选的非负累计误差，不改变任何尾部结论。令 $\eta_j=0$ 对 $1\le j<J$。由 (3.7) 有
\[
L_J:=\sum_{j\ge J}\bar P_j^2|e^{2\eta_j}-1|\le C/\sqrt J.
\]
选一个同阶明确上界 $B_J\ge L_J$，令
\[
\eta_0=\tfrac12\log(1+B_J/\bar P_0^2).
\tag{3.9}
\]
例如以 $|e^{2\eta}-1|\le2e^{2/(k_*\sqrt J)}|\eta|$ 和 $F_j\le1/(j+1)$ 求和即可给 $B_J$。于是每个 $N\ge0$ 均满足
\[
0\le\sum_{j=0}^N(\widehat P_j^2-\bar P_j^2)\le2B_J.
\tag{3.10}
\]
第二类累计误差的绝对值也是 $O(J^{-1/2})$，包括由 (3.9) 引起的第零项。增大 $J$ 可使 (2.2) 总量任意小，并同时保证全部 $|\eta_j|\le1/4$。原实际 ZD-2 的正有限常数并不能排除这些定性预算；这里没有把代理测度宣称为实际权。

## 4. 原形式链的精确离散展开

对任意待判 $\lambda>0$，记 $k=4\sqrt\pi\lambda$，故 $\kappa_\lambda=k^2$。所有带帽系数在本节仍固定为 (3.2)。令 $\sigma_r=(-1)^r$。

**引理 NP-2。** 对每个固定 $\lambda>0,z\in\mathbb C,r=0,1$，以
\[
X_j=\begin{pmatrix}v_j\\
\widehat A_{j-1}(v_j-v_{j-1})/(2k(j-1)^{3/2})\end{pmatrix}
\]
表示原尾解，则 $X_{j+1}=\widehat M_j(z)X_j$，且
\[
\widehat M_j(z)=I+\frac{k}{2\sqrt j}\mathsf J+\frac1j B_r(\sqrt j)+O(j^{-3/2}),
\quad\mathsf J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\tag{4.1}
\]
\[
B_r(s)=\begin{pmatrix}-k^2/4&0\\
-\sigma_r\dfrac{c\nu^2}{2k}\sin(\nu s)&-3/2\end{pmatrix}.
\tag{4.2}
\]
余项是每项矩阵范数界，其常数依赖固定 $k,k_*,z,r$；它在 $j$ 上绝对可和。

**证明。** 先补足 (3.5) 所不能单独提供的差分速度。由光滑定义
\[
\delta(t)=\alpha_{2t+1}\{\exp(\eta(t)-\eta(t+1))-1\},
\]
以及 $\eta^{(h)}(t)=O(t^{-(h+1)/2})$（$h=0,1,2,3$），Taylor 带余项给
\[
\delta'(t)=\frac{c\nu^2}{2\sqrt t}\sin(\nu\sqrt t)+O(t^{-1}),\quad
\delta''(t)=O(t^{-1}).
\]
例如令 $f=\eta(t)-\eta(t+1)$，则 $f=-\eta'(t)+O(t^{-3/2})$、$f'=-\eta''(t)+O(t^{-2})$；
$\delta'=\alpha' (e^f-1)+\alpha e^f f'$，代入
$\eta''=-c\nu^2t^{-3/2}\sin(\nu\sqrt t)/4+O(t^{-2})$ 即得首式；再微分给第二式。因此
\[
\delta_j-\delta_{j-1}=\frac{c\nu^2}{2\sqrt j}\sin(\nu\sqrt j)+O(j^{-1}).
\tag{4.3}
\]
这里没有对一个任意 $O(j^{-1/2})$ 余项擅自作差提高阶。

写 $\widehat{\mathscr Q}_j=\widehat D_j+\widehat A_j+\widehat A_{j-1}$。参考部分为 $k^2j+O(1)$，且 $\widehat A_j=4j^2+O(j)$。相对于参考的精确增量分别是
\[
\Delta\mathscr Q_j^{(0)}=
\alpha_{2j}\delta_j+(\alpha_{2j-2}-2\alpha_{2j-1})\delta_{j-1}-\delta_{j-1}^2,
\]
\[
\Delta\mathscr Q_j^{(1)}=
(\alpha_{2j+2}-2\alpha_{2j+1})\delta_j+\alpha_{2j}\delta_{j-1}-\delta_j^2.
\tag{4.4}
\]
用 $\alpha_n=n+3/4+O(n^{-1})$ 和 (4.3) 得
\[
\widehat{\mathscr Q}_j^{(r)}=k^2j+
\sigma_r c\nu^2\sqrt j\sin(\nu\sqrt j)+O(1).
\tag{4.5}
\]
所以两条链的危险项符号相反，幅度相同。由原递推直接解出
\[
\widehat M_j(z)=\begin{pmatrix}
1-(\widehat{\mathscr Q}_j-z)/\widehat A_j&2k(j-1)^{3/2}/\widehat A_j\\
-(\widehat{\mathscr Q}_j-z)/(2kj^{3/2})&(1-1/j)^{3/2}
\end{pmatrix}.
\tag{4.6}
\]
代入 (4.5) 得 (4.1)—(4.2)。固定 $z$ 的贡献在左下角为 $O(j^{-3/2})$、左上角为 $O(j^{-2})$。行列式仍严格为 $(1-1/j)^{3/2}$。证毕。

## 5. 在自然相位中去除非共振项

令 $R(\theta)=\exp(\theta\mathsf J)$，取明确旋转 $X_j=R(k\sqrt j)Y_j$。因为
$k(\sqrt{j+1}-\sqrt j)=k/(2\sqrt j)+O(j^{-3/2})$，(4.1) 给
\[
Y_{j+1}=\left[I+\frac1j C_j+O(j^{-3/2})\right]Y_j,
\quad C_j=R(-k\sqrt j)\left[B_r(\sqrt j)+\frac{k^2}{8}I\right]R(k\sqrt j).
\tag{5.1}
\]
其中 $k^2I/8$ 来自旋转指数的二阶项，不可省去。$C_j$ 的迹恒为 $-3/2$。

用 $E_{21}=\begin{psmallmatrix}0&0\\1&0\end{psmallmatrix}$，直接算得
\[
R(-\theta)E_{21}R(\theta)=-\tfrac12\mathsf J+
\tfrac12\begin{pmatrix}-\sin2\theta&\cos2\theta\\\cos2\theta&\sin2\theta\end{pmatrix}.
\tag{5.2}
\]
因此 $C_j$ 是有限个 $e^{i\beta\sqrt j}$ 项与常矩阵之和。若 $k\ne k_*$，所有出现的非恒定频率均非零：它们属于 $\{\pm2k,\pm\nu,\pm(\nu+2k),\pm(\nu-2k)\}$。其常项为
\[
\bar C=-\tfrac34 I\qquad(k\ne k_*).
\tag{5.3}
\]
若 $k=k_*$，则 $\nu=2k$、$ck=1$，(5.2) 的 $\sin^2(2k\sqrt j)$ 产生常项
\[
\bar C=-\tfrac34I+\tfrac{\sigma_r}{2}
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\tag{5.4}
\]
两特征值分别为 $-1/4,-5/4$；宇称只交换增长方向。两者之和为 $-3/2$，与精确行列式相容。

为使去振荡步骤不依赖外部渐近定理，证明所需标量尾界。对每个固定实数 $\beta\ne0$，
\[
\sum_{m=j}^\infty\frac{e^{i\beta\sqrt m}}m=O_\beta(j^{-1/2}).
\tag{5.5}
\]
积分作 $t=s^2$ 代换后为 $2\int_{\sqrt j}^\infty e^{i\beta s}s^{-1}ds$，一次分部积分给所述界。和与积分之差由
$\int_j^\infty |(t^{-1}e^{i\beta\sqrt t})'|dt=O_\beta(j^{-1/2})$ 控制；有限区间先做估计再取极限即可。

记 $F_j=C_j-\bar C$，定义完全由已知系数给出的矩阵级数
\[
V_j=-\sum_{m=j}^\infty F_m/m.
\tag{5.6}
\]
则 $V_j=O(j^{-1/2})$、$V_{j+1}-V_j=F_j/j$。充分大 $j$ 后 $I+V_j$ 可逆。令 $Y_j=(I+V_j)Z_j$；由这个精确差分关系而非分别截断二次乘积，得到
\[
Z_{j+1}=\left[I+\frac{\bar C}{j}+E_j\right]Z_j,
\qquad\|E_j\|=O(j^{-3/2}).
\tag{5.7}
\]
事实上在忽略原 $O(j^{-3/2})$ 项时，变换后减去恒等阵的分子恰为 $\bar C/j+(\bar C+F_j)V_j/j$；乘 $(I+V_{j+1})^{-1}$ 后即给余项界。故没有留下裸 $V_j^2=O(j^{-1})$ 的不可和项。

常数在 $k\to k_*$ 时可以发散；本定理逐个固定参数判型，未要求跨共振参数一致。

## 6. 全参数判型及明确能量证书

### 6.1 非共振：全部非实尾解可和

设 $k\ne k_*$，取 $z=i$。由 (5.3)—(5.7)，
\[
Z_{j+1}=\{(1-3/(4j))I+E_j\}Z_j,\qquad\sum_j\|E_j\|<\infty.
\]
令 $p_{j+1}=(1-3/(4j))p_j$，取充分大正起点，则 $p_j\asymp j^{-3/4}$。除以 $p_j$ 后矩阵乘积的范数由 $\prod(1+Cj^{-3/2})<\infty$ 控制，故每个尾解 $Z_j=O(j^{-3/4})$。旋转和 $I+V_j$ 一致有界，所以 $v_j=O(j^{-3/4})$。这证明全部 $z=i$ 尾解平方可和。

还能在原 $X$ 坐标给出不借助未知解的能量：设
\[
L_j=R(k\sqrt j)(I+V_j),\qquad H_j=L_j^{-*}L_j^{-1}.
\tag{6.1}
\]
它们满足 $c_0I\le H_j\le C_0I$。由 (5.7) 的范数界，某个有限 $C_1$ 使
\[
\widehat M_j(i)^*H_{j+1}\widehat M_j(i)
\le\{1-3/(2j)+C_1j^{-3/2}\}H_j.
\tag{6.2}
\]
这是 $\tau=0,\epsilon_j=C_1j^{-3/2}$ 的证书，但对象是本节明确的代理系数。$H_j$ 由有限三角频率和 (5.6) 定义，不是从未知精确解反向定义。

### 6.2 共振：每条链都有不可和尾解

设 $k=k_*$，取实谱点 $z=0$。交换两个坐标后，两条链均化为
\[
Z_{j+1}=\left[\begin{pmatrix}1-1/(4j)&0\\0&1-5/(4j)\end{pmatrix}
+O(j^{-3/2})\right]Z_j.
\tag{6.3}
\]
下面只构造增长较慢衰减的一支，足以排除 LC。写 $Z_j=(x_j,y_j)^\mathsf T$，在充分晚的起点取 $x>0,y=0$。令 $t_j=y_j/x_j$。当 $|t_j|\le1/2$，分母为正，并有
\[
t_{j+1}=(1-1/j+O(j^{-3/2}))t_j+O(j^{-3/2}).
\]
在边界 $|t|=1/2$，内向的 $1/(2j)$ 大于余项；故晚尾的锥 $x>0,|t|\le1/2$ 保持。进一步迭代该标量不等式给 $t_j=O(j^{-1/2})$（乘积 $\prod_{h=m}^{j}(1-1/h+O(h^{-3/2}))=O(m/j)$ 即可）。于是
\[
\frac{x_{j+1}}{x_j}=1-1/(4j)+O(j^{-3/2}),\qquad
x_j=Cj^{-1/4}(1+o(1)),\quad C>0.
\tag{6.4}
\]
最后一步用对数求和，余项绝对可和，所以极限常数严格为正。还原旋转与 $I+V_j$，分别得到
\[
v_j=Cj^{-1/4}\{\cos(k_*\sqrt j)+o(1)\}\quad(r=0),
\]
\[
v_j=Cj^{-1/4}\{\sin(k_*\sqrt j)+o(1)\}\quad(r=1),
\tag{6.5}
\]
常数可因链而异。确实，
\[
\sum_{j\le N}j^{-1/2}\cos^2(k_*\sqrt j)=\sqrt N+O(\log N),
\tag{6.6}
\]
正弦同样成立：积分作 $t=s^2$ 代换，和积分误差由导数绝对积分 $O(\log N)$ 控制。$o(1)$ 项对加权平方和只贡献 $o(\sqrt N)$，故 (6.5) 均不属于 $\ell^2$。

### 6.3 第零行与亏指数

半无限实 Jacobi 链的正非对角元保证尾部 LP／LC 二分。全部某一非实谱点尾解可和时，施加第零行留下恰一维的缺陷解；若某一实谱点存在不可和尾解，则不是 LC，故原极小闭包亏指数为零。所用精确版本见 Teschl 的在线书，2017-08-24 版，§2.6，Lemma 2.15—2.16 及其前面的亏指数讨论（印刷页 47—49；PDF 页 60—62）。该处允许无界系数，并证明“全部尾解可和”与谱点无关。

因此不能把 (6.5) 再强加第零行作为排除 LC 的额外要求；尾部出现一个不可和解已经足够。相反，在 LC 侧计算缺陷维数时必须恢复第零行。有限头 (3.9) 对两种尾部分类均无影响。(6.2)、(6.5) 和此二分共同完成 (2.3)，从而证明定理 NP-1。

## 7. 回到实际对象：三种机制各自仍欠什么

### 7.1 固定实点预解的有符号相邻配对

实际有符号恒等式仍为
\[
\Delta\mathscr R_n=\frac{\alpha_{n+1}}{\alpha_n}(\mathbf R_n)_{n,n+2}
+\frac{\alpha_{n-1}}{\alpha_n}\mathscr R_n\overline{(\mathbf R_nQ_nTe_{n-1})_{n+1}}.
\tag{7.1}
\]
本次记录检验了能否以 (1.8) 的非负和预算补齐 (7.1)：$x_n=\tfrac12\Delta\log\mathscr R_n$ 的平方和带权为 $1/n$，而 N1 要求逐点 $|x_n|\le C/\sqrt n$。从该总和单独不能得到这一尺度；正逆范数和既有远端误差也没有控制 (7.1) 的共同有符号消减。没有获得 $C_R,n_0$。

NP-1 的 $\widehat R$ 甚至有更强的相邻速度，但不是同一个 $T$ 的尾逆，所以既不提供实际 N1，也不反证它。固定阶 Taylor 障碍和第 15 稿未作为本次记录证明输入；没有消费或升级十六份待审尾迹稿。

### 7.2 原权的实际零点与正交密度

实际 ZD-2 与 SR-1／SR-2 无条件保留。尝试将累计误差差分成点值误差，仍只能得到常数量级；平方可和也不提供逐点根号速度。更强的实际点值候选
\[
\log(P_j/\bar P_j)=O(j^{-1/2})
\tag{7.2}
\]
仍未证明。NP-1 进一步说明，即使将来证明了 (7.2)，再加 N1，也不能省略第二阶相位层而直接宣布 LC：代理例同时满足这两个更强预算，却在 $\lambda_*$ 有 LP。

原权的幅度变分式使用实际变形正交密度 $p_n(t;q)^2w_q(t)$。参考 $q=0$ 的振荡界、零点处两个累计函数或无速度逆 Gram 极限，仍未给整个 $0\le q\le1/\sqrt2$ 路径的相邻测试积分 $O(n^{-1/2})$。本次记录没有取得新的可用实际密度速率。

### 7.3 原缺陷系统的弱平均／能量

DS-1 将实际两链写成质量和长度分别为 $(P_j^2,Q_j^2)$、$(Q_j^2,P_{j+1}^2)$ 的对偶串，范数是 $\sum m_j|f_j|^2$。它是实际等价，仍须保留原势 $16\pi\lambda^2j+8\pi\lambda^2r+2\pi\lambda^2-1/4$。

本次记录从这个机制辨认并严格验证了误差的危险尺度：一个 $O(j^{-1/2})$ 的相对零点波纹可以对应 $O(1)$ 的系数余项；在旋转相位 $k\sqrt j$ 中，它产生 $j^{-1}$ 常矩阵。其迹已经由行列式确定，但两个实特征值仍可分裂。平方可和和对数累计密度没有约束这个分裂。

因此，后续若走点值路线，还必须控制实际旋转后的共振投影或构造实际正定能量。若走已有 A‴，仍须支付有界一阶原函数、组装后二阶结构／有限头加任意小尾及可和余项；本文未调用 A‴ 得到任何新判型。NP-1 中余项 (3.5) 的差分仅为 $O(j^{-1/2})$，不能将其按定义塞入 $\mathcal T_3^0$，也不能把幅度约为 2 的尾部当作任意小无结构项。

## 8. 文献、作者检查和实际停止点

新证明的振荡求和、近恒等变换、增长锥和能量矩阵均在本文给出。查找了 Benzaid–Lutz 1987 的渐近积分论文和 Wigner–von Neumann 型 Jacobi 扰动文献；前者本次仅取得出版页／摘要，后者的检索记录不承担证明。没有把未取得的全文定理作为黑箱。Teschl 在线原文的 §2.6 已直接读取，用于无界半无限链的尾部分类与缺陷维数接口。这里只作方法与适用性核验，不作优先权声称。

作者自查重点为 (4.3) 的差分余项、(4.4) 的宇称符号、旋转二阶项 $k^2I/8$、(5.6) 的条件收敛尾及其差分方向、共振处的 $-1/4$ 指数，以及保留第零行后的维数。另作一次不承重的浮点代数诊断，参数、代码和局限存于自查文件；未计算或判型实际高阶系数。

最终断点保持为：实际 N1 的 (1.3)，实际 N2 的 (1.5)，以及实际密度／有符号配对／能量中的至少一条新速度与相位输入。NP-1 是严格方法障碍，不能作为实际 $d_r$ 的取值；没有证明实际对象含有或不含有这种自然相位共振。O2 仍 `partially_proved`，N1、N2 仍 `OPEN`，新作者证明为 `proved_pending_review`。O3 指定延拓、O4 原截断与 RH 均未结清。

## 9. 固定来源和 Git 事实

本次记录重新核定 `Lorie-nyan/RH` 的 main 为 `2fcce783b44d19226e57ab72c2730d4fe5c601f1`。专属分支 `research/route-c-o2-real-resolvent-20261017` 及本次记录发现的 `research/route-c-numerics-b3-b7-o2-o4-20261017` 均指向同一提交，无新增分支内容。旧四分支重新核定仍 ahead_by=0，具体头和比较记录见配套 JSON。

读取的是固定提交的规则、实现主稿、计划及与三机制直接相关的正文和自查；只对实际使用范围负责，不声称全仓数学核验。本次记录没有终端 Git 检出，没有创建或修改远程分支，没有提交、推送、PR、合并或写入 main。会话研究文件独立交付，接续提示词不存入仓库。

现行来源角色说明（2026-10-25）：下面两份旧稿仅为 §§1、7 中实际对象背景与既有预算的固定历史来源；它们的完整证明没有因本次整理被称为已吸收。本稿保留的代理定理 NP-1 在 §§3–6 自行构造系数、核对预算、证明离散展开与 LP／LC 分类，不把旧稿的实际 N1/N2 未证目标或实际密度结果作为其证明前件。§3.8 的参考梯度也在本稿由参考乘积展开直接给出。旧背景稿退出当前研究目录，不改变其原版本和审核状态。

直接来源：

- [第一份接续主稿](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/proofs/route-c-o2-real-resolvent-and-parity.md)及其作者自查、状态来源 JSON。
- [第二份接续主稿](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/proofs/route-c-o2-zero-density-and-sum-rules.md)及其作者自查、状态来源 JSON；尤其 §3—§6。
- 固定提交的 `route-c/realizations/main.md`、`proofs/route-c-o2-fixed-rho-resolvent-investigation.md` 及配套作者自查，`evidence/route-c-o2-fixed-rho-{schur,weight,energy}-analysis.md`。它们只提供原对象接口和准确开放边界。
- G. Teschl, *Jacobi Operators and Completely Integrable Nonlinear Lattices*, 在线版 2017-08-24，§2.6，Lemma 2.15—2.16：[作者 PDF](https://www.mat.univie.ac.at/~gerald/ftp/book-jac/jacop.pdf)。

