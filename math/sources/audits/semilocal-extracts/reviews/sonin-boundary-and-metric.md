---
outcome: INDEPENDENT-ADVERSARIAL-REVIEW
formal_record: false
reviewer: independent-subagent-jacobi-domains
draft: sonin-boundary-and-metric.md
reviewed_anchors: [S1, S2, S3, S4, S5, S6]
---

# Sonin 边界与度量：独立对抗复核

本复核由新上下文中的独立子代理完成，与原稿撰写者分离；它不是外部人类 peer review。对象为 [sonin-boundary-and-metric.md](../../../../spectral-results/realizations/sonin-boundary-and-metric.md)。实际回读 G/I 的伴随、投影、最大域、边界分类和零端点证明，以及 CCM24 的转移模型和 Theorem 4.6 证明。没有把原稿的历史自检或既有状态标签当作独立核验。

来源见 [source-record.md](../source-record.md)、[来源清单](../baseline/source-inventory.json)、[外部输入](../baseline/external-inputs.json) 和 [锚点清单](../baseline/extraction-claims.json)。G/I 的散列重新匹配冻结值；主源缓存 <code>work/stage-extraction/external/ccm24-mainc2m24fine.tex</code> 的散列重新匹配冻结的 CCM24 v2 源码。这里只确认本次实际回读的已保存副本。

裁定为 4 项 <code>accepted-proof / THM</code>、2 项 <code>accepted-conditional / THM-COND</code>。最重要的保留门是实际正参数 Sonin 投影对最大域的作用；抽象边界分类和零端点强极限均不关闭这个门。

<a id="s1"></a>

## S1

**CLAIM。** 接收正实 Euler 坐标中的伴随、Gram 乘子及归一化常数，**THM**。

**HYP。** 有限 $P$，
$$
r_P(s)=\prod_{p\in P}|1-p^{-1/2+is}|^2,\qquad
dm_S=r_P^{-1}dm_\infty.
$$
$T=M_{r_P}$ 从 $L^2(dm_\infty)$ 到 $L^2(dm_S)$；两端内积均按第一变量共轭。有限位因子的双侧正界使两端恒等映射和 $T$ 有界可逆。

**DEP-SOURCE。** 实际回读 <code>SJW:paper/appendices/I_prompt06_sonin_projection.tex:193–300</code>，以及 <code>CCM24:mainc2m24fine.tex:786–804,943–1029</code> 的 $V_S=M_SU_S$、Euler 测度和 $\theta_S$。在模型中，相位因子 $B_P^-$ 与变换端的 Euler 因子一并换坐标才产生 $B_P^-B_P^+=r_P$；不能保留一端相位而只改另一端度量。

**PROOF。** 直接在不同测度之间积分：
$$
\langle Tf,g\rangle_S
=\int\overline{r_Pf}\,g\,r_P^{-1}dm_\infty
=\langle f,g\rangle_\infty.
$$
故 $T^*=I$ 是相反方向、不同 Hilbert 空间之间的恒等映射，而 $T^*T=M_{r_P}$。令 $d\mu_v=dm_v/Z_v$，则
$$
T_{\rm prob}=\sqrt{Z_S/Z_\infty}\,M_{r_P},\qquad
T_{\rm prob}^*=\sqrt{Z_\infty/Z_S}\,I.
$$
独立核算概率内积中的 $Z_S^{-1}$ 后得到同一 Gram 乘子。若省略其中一个归一化常数，伴随公式即失效。

**CHECK。** 空 $P$ 给恒等酉映射。非空 $P$ 时每个因子在 $s=0$ 有正值、零一阶导数和正二阶导数，因而 $r_P''(0)>0$；全空间上的 Gram 乘子不是 $I$。这只否定全空间转移酉性，不能否定每一个特定子空间上的等距限制。

**OPEN-VALUE。** 接收度量公式。没有由可逆性或有界性推导任何 prolate 定义域保持性；固定有限 $P$ 的界也不成为遍历所有位集的一致界。

<a id="s2"></a>

## S2

**CLAIM。** 接收有界可逆像空间的正交投影公式和相似投影判据，**THM**。

**HYP。** $B:\mathcal H_0\to\mathcal H_1$ 有界可逆，$\mathcal M$ 闭，$i:\mathcal M\hookrightarrow\mathcal H_0$ 等距包含，$P=ii^*$。所有伴随取已声明的两端内积。

**DEP-SOURCE。** 实际回读 <code>SJW:paper/appendices/G_prompt04_extension_selection.tex:185–257</code> 和 <code>SJW:paper/appendices/I_prompt06_sonin_projection.tex:193–300</code>，核对非酉转移及压缩 Gram，而非把 $\theta_S$ 默认酉化。

**PROOF。** 对 $G=i^*B^*Bi$，
$$
\langle v,Gv\rangle=\|Biv\|^2
\ge\|B^{-1}\|^{-2}\|v\|^2.
$$
因此 $G^{-1}$ 存在。$R=BiG^{-1}i^*B^*$ 自伴，并由中间因子 $i^*B^*Bi=G$ 得 $R^2=R$。$R$ 在 $B\mathcal M$ 上为恒等，像包含于该空间，所以正是其正交投影。像空间闭性来自 $B^{-1}$ 有界。

另一方面，$(BPB^{-1})^*=BPB^{-1}$ 左乘 $B^*$、右乘 $B$ 后等价于 $PB^*B=B^*BP$；该判据不需要把 $B$ 换成同空间算子。

**CHECK。** 独立的二维反例：
$$
B=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad P=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\quad BPB^{-1}=\begin{pmatrix}1&0\\1&0\end{pmatrix},
\quad R=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
相似幂等与像空间正交投影不同。S1 的 Gram 非常数也说明错误共轭公式需要额外交换前件。

**OPEN-VALUE。** 接收用于 $B=\theta_S$ 的正确 Hilbert 空间投影。这个有界公式没有无界算子域信息。

<a id="s3"></a>

## S3

**CLAIM。** 接收“所选自伴域约化”和“最大域上边界作用”的分别刻画，**THM-COND**；实际有限位正参数最大域门保留。

**HYP。** 第一部分是自伴 $A$、正交 $Q$。第二部分另外要求闭对称 $T_{\min}$、$T_{\max}=T_{\min}^*$ 以及
$$
QD(T_{\max})\subset D(T_{\max}),\qquad T_{\max}Q=QT_{\max}\quad\text{于 }D(T_{\max}).
$$
第二个前件不由第一部分替代。

**DEP-SOURCE。** 实际回读 <code>SJW:paper/appendices/I_prompt06_sonin_projection.tex:409–500</code> 的两个域门、Green 形式和反例接口；对照 S5 检查仅有 Fourier 不变性的不足。

**PROOF。** 若 $Q$ 保持 $D(A)$ 且与 $A$ 交换，则对 $u=(A-z)^{-1}x$ 有 $(A-z)Qu=Qx$，所以 $Q$ 与预解交换。反向利用 $D(A)=\operatorname{Ran}(A-z)^{-1}$ 同时恢复域保持和算子等式。预解交换等价于全谱泛函演算交换；Borel 谱投影交换也通过谱积分恢复域与作用。

最大域前件给图范数有界性，并逐项推出
$$
\omega(Qu,v)=\omega(u,Qv),\qquad
\omega(u,v)=\langle T_{\max}u,v\rangle-\langle u,T_{\max}v\rangle.
$$
若 $u\in D(T_{\min})$，对任意 $v\in D(T_{\max})$，右边为零。最小域恰是 Green 零化子，因此 $Qu\in D(T_{\min})$。这才使 $Q$ 在边界商上有良定义。

**CHECK。** 闭对称性和 $T_{\max}=T_{\min}^*$ 是零化子识别所需前件。仅在某个自伴扩张域内的交换，无从把 $Qv$ 定义为任意最大域向量上的合法图域动作。S5 的反例也阻断从有界闭空间不变性到无界域的跨越。

**OPEN-VALUE。** 抽象等价和传递可接收；本复核没有取得实际 $Q_{\lambda,S}$ 对 $D(T_{\max})$ 的保持性，也没有因此制造一个边界矩阵。

<a id="s4"></a>

## S4

**CLAIM。** 在 S3 最大域门和普通边界三元组下，接收边界幂等、Riccati 式及所有不变自伴域的分类，**THM-COND**。

**HYP。** 等亏指数 $(r,r)$，有限 $r\ge1$；满射普通边界三元组，最小域为两边界值同时为零的核。采用与 [Z6 复核](zero-parameter-domain-and-limit.md#z6) 一致的第一变量共轭规范：
$$
K=\begin{pmatrix}0&-I\\I&0\end{pmatrix},\quad J=iK,\quad
x=(\Gamma_0u,\Gamma_1u),\quad\omega(u,v)=x^*Ky.
$$
若使用 Fourier 通道结论，还要实际通道分解、每通道符号 $(1,1)$ 及投影与通道作用交换。

**DEP-SOURCE。** 实际回读 <code>SJW:paper/appendices/G_prompt04_extension_selection.tex:400–683</code>。另对照 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:437–672</code> 统一 Green、Cayley 规范；未把 G 中不同书写约定混算。

**PROOF。** 边界商上的矩阵 $M$ 满足 $M^2=M$、$M^*J=JM$。独立相乘 $M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ 后得到 $d=a^*$、$b^*=-b$、$c^*=-c$；仍须完整幂等式。代表 $\Theta,\Phi$ 的边界值分别为 $(I,0),(0,-I)$ 时，四块为
$$
a=\Gamma_0Q\Theta,\quad b=-\Gamma_0Q\Phi,\quad
c=\Gamma_1Q\Theta,\quad d=-\Gamma_1Q\Phi.
$$
这些是实际最大域作用后的边界值，有限 Jacobi 主块不提供替代值。

令 $w_\pm=x_0\pm ix_1$。变换后的块独立相乘为
$$
\begin{aligned}
K_{++}&=\tfrac12(a+d+i(c-b)),&
K_{+-}&=\tfrac12(a-d+i(c+b)),\\
K_{-+}&=\tfrac12(a-d-i(c+b)),&
K_{--}&=\tfrac12(a+d-i(c-b)).
\end{aligned}
$$
自伴域的极大中性空间是 $w_-=Uw_+$，$U\in U(r)$。代入 $M$ 保持图关系，逐个 $w_+$ 比较得到
$$
K_{-+}+K_{--}U=U(K_{++}+K_{+-}U).
$$
这里没有假设任何块可逆；投影可以湮灭向量，所以加入 Möbius 分母可逆会错误删除合法域。

**CHECK。** 核和像互为 $J$ 正交补，并由直和满空间得各自非退化。若像符号为 $(p,q)$，核符号为 $(r-p,r-q)$，不变中性空间分解成像内和核内两部分，其维数至多
$$
\min(p,q)+\min(r-p,r-q)=r-|p-q|.
$$
自伴域要求维数 $r$，所以存在当且仅当 $p=q=k$。平衡时两个部分的极大中性空间分别由 $U(k)$、$U(r-k)$ 参数化；$r\ge1$ 使至少一个酉群非平凡，投影不唯一选域。此处“所有域”依赖在两个非退化部分中选定的正负坐标，并非直接复用原边界 $U$ 坐标的一个固定块式。

每个 $(1,1)$ 通道中，秩 1 的非退化直线定号，不能包含中性直线；秩 0、2 允许全部 $U(1)$ 角。这是通道前件下的分类，不是单凭投影总秩作判决。

**OPEN-VALUE。** 接收抽象完整分类。实际 $M_Q$、其符号、通道适配以及具体自伴域仍未取得；只要求一个 Sonin 投影不等于经典主源中要求两个 cutoff 同时约化的 distinguished 选择。

<a id="s5"></a>

## S5

**CLAIM。** 接收 Fourier 不变 Sonin 型闭空间不能单独推出算子域保持的反例，**THM**。

**HYP。** 在 $\ell^2(\mathbb N_0)$ 上，$Ae_n=(n+1)e_n$，$Fe_n=(-1)^ne_n$。归一化 $v$ 满足 $v_{2k}=c/(k+1)$、$v_{2k+1}=0$；$Q=|v\rangle\langle v|$、$C=I-Q$。

**DEP-SOURCE。** 实际回读 <code>SJW:paper/appendices/I_prompt06_sonin_projection.tex:409–500</code>，独立计算向量、域及交换。

**PROOF。** $\sum|v_n|^2<\infty$，但
$$
\sum(n+1)^2|v_n|^2
=c^2\sum_{k\ge0}\frac{(2k+1)^2}{(k+1)^2}=\infty.
$$
因此 $v\notin D(A)$。同时 $Fv=v$ 给 $FQ=QF$、$FCF=C$，所以 $\ker C\cap\ker FCF=\mathbb Cv$。$e_0\in D(A)$ 而 $Qe_0$ 是非零的 $v$ 倍数，直接违反域保持。

**CHECK。** $A$ 是标准对角自伴算子，$F$ 酉且与 $A$ 交换，$C$ 是正交投影；反例连这些更强结构也具有。缺陷准确发生在 $Q$ 的域动作上。

**OPEN-VALUE。** 接收逻辑反例；它不证明实际 prolate Sonin 投影失去域保持，只证明现有有界不变性不足以关闭 S3 的门。

<a id="s6"></a>

## S6

**CLAIM。** 接收固定有限位集的零端点 Sonin 投影强趋于 $I$，以及与任意允许自伴扩张负谱投影的强靠近，**THM**。

**HYP。** 经典 cutoff $C_\lambda=\mathbf1_{[-\lambda,\lambda]}$，$\widehat C_\lambda=\mathcal F C_\lambda\mathcal F^{-1}$；标准 Fourier 核模为 1。固定有限 $S$ 的 $\theta_S$ 与 $\lambda$ 无关，有界可逆，并满足 $\theta_S\mathcal M_{\lambda,\infty}=\mathcal M_{\lambda,S}$。采用与零参数谱稿相同的固定载体。

**DEP-SOURCE。** 实际回读 <code>SJW:paper/appendices/I_prompt06_sonin_projection.tex:794–871</code>。外部承重点为 <code>CCM24:mainc2m24fine.tex:943–1029</code>，包括转移构造、ground-state 对偶和 <code>isosonin</code> 的证明；其 Theorem 4.6 给物理 even 载体间的 Hilbertian 同构及依赖 $S$ 的内积，而非默认酉同构。[Z3 复核](zero-parameter-domain-and-limit.md#z3) 的共同核心与谱端点门也已实际核过。

**PROOF。** 全物理空间上截断 Fourier 核的 Hilbert–Schmidt 范数平方为 $(2\lambda)^2$，因此
$$
\kappa_\lambda=\|C_\lambda\widehat C_\lambda\|
=\|C_\lambda\mathcal F C_\lambda\|\le2\lambda.
$$
cutoff 和 Fourier 保持物理 even 载体，限制后的算子范数至多是全空间界；这里没有把 even 限制的 Hilbert–Schmidt 范数误称为恰好 $2\lambda$。

$\lambda<1/2$ 时，对 $e\in\operatorname{Ran}C_\lambda$、$f\in\operatorname{Ran}\widehat C_\lambda$，
$$
\|e+f\|^2\ge(1-\kappa_\lambda)(\|e\|^2+\|f\|^2).
$$
该界使两空间之和闭，故 Sonin 的正交补确实是这个和，而不只是它的闭包。令 $r=(I-Q_{\lambda,\infty})x=e+f$，则
$$
\|r\|^2=\langle x,r\rangle
=\langle C_\lambda x,e\rangle+\langle\widehat C_\lambda x,f\rangle.
$$
Cauchy–Schwarz 和角度界合并为
$$
\|r\|\le(1-\kappa_\lambda)^{-1/2}
\bigl(\|C_\lambda x\|^2+\|\widehat C_\lambda x\|^2\bigr)^{1/2}\longrightarrow0.
$$
cutoff 的强零极限来自控制收敛；Fourier 酉共轭给另一项。界的常数在小 $\lambda$ 区间有一致上界。

**CHECK。** 独立反例验证角度门不能删除：在 $\ell^2(\mathbb N_0)$ 上，$P_n$ 投影到 $e_n$，$R_n$ 投影到归一化的 $e_n+\varepsilon_ne_0$，$\varepsilon_n>0$ 趋零。两投影都强趋零，但像空间之和包含 $e_0$，其正交补投影永远湮灭 $e_0$，不能强趋于 $I$。这里角度趋于平行，恰缺上面的一致分离。

经典 Sonin 空间随 $\lambda\downarrow0$ 增加且并稠密；有界可逆、$\lambda$ 无关的 $\theta_S$ 把并传成稠密并，空间等式传递嵌套性。增加的闭空间正交投影因此强趋于 $I$，无需也不能用 $\theta_SQ\theta_S^{-1}$ 作为正交投影。固定 $S$ 的转移足够；不需要对所有 $S$ 的一致有界性。

由 Z3，任意逐参数合法扩张的 $E_-(W_{\lambda,S}^{\Theta(\lambda)})$ 同样强趋于 $I$。逐向量三角不等式遂给
$$
Q_{\lambda,S}-E_-(W_{\lambda,S}^{\Theta(\lambda)})\longrightarrow0
\quad\text{强算子}.
$$
此推导不需两个投影交换，也不需边界角连续。

**OPEN-VALUE。** 接收强拓扑端点结论。未取得固定正参数约化、范数或迹范数靠近，也未选择自伴扩张。S6 对 S3 最大域门没有累积依赖上的补强作用。

