# Sonin 边界约化、扩张非唯一性与度量转移

> 本文保留独立提取包的完整数学论证。旧稿标题中的 THM/THM-COND 是包内证明类型；2026-10-10 的新上下文子代理复核范围及更正见[准入记录](../../sources/audits/semilocal-extracts/accepted-content.md)与[更正记录](../../sources/audits/semilocal-extracts/corrections.md)。它们不是外部同行评议；本次整理没有认证新数值或补足实际有限位前件。原稿及来源版本见[来源登记](../../sources/audits/semilocal-extracts/source-record.md)。
## CLAIM / DEP：本稿所用的 Sonin 对象

Sonin 空间记 $\mathcal M_{\lambda,S}$，$Q_{\lambda,S}$ 是其在声明 Hilbert 空间中的正交投影。`CCM24-T4.6 THM` 给出 $\theta_S\mathcal M_{\lambda,\infty}=\mathcal M_{\lambda,S}$ 的 Hilbertian 同构；`CCM24-P4.5 THM` 给出相邻的转移接口。本阶段回读 [arXiv:2310.18423v2, Theorem 4.6](https://arxiv.org/html/2310.18423v2) 的源码 `isosonin`，确认“有界可逆”及依赖 $S$ 的内积，未把它改为酉同构。已有的 Sonin 稳定性只复用。

**SOURCE。** SJW 附录 G:185–257、400–683，I:193–300、409–500、794–871。本稿优先使用附录 I 的正实 $r_P$ 度量坐标；复 Euler 相位坐标若使用，必须同时转换两端内积，不能与下式混用。判重见[逐项台账](../../sources/audits/semilocal-extracts/comparison-ledger.md)；`A-WEAK-SONIN-PHASE THM-COND` 的实际最大域门保留。

<a id="s1"></a>

## S1 — CLAIM：Euler 转移的伴随和 Gram 乘子（THM）

**HYP。**

$$
r_P(s)=\prod_{p\in P}|1-p^{-1/2+is}|^2,\qquad
dm_S=r_P^{-1}dm_\infty.
$$

有限 $P$ 使 $r_P$ 双侧有正界。先在未归一化循环测度空间定义 $T=M_{r_P}:L^2(dm_\infty)\to L^2(dm_S)$。

**PROOF。** 对 $f,g$，
$\langle Tf,g\rangle_S=\int\overline f g\,dm_\infty$，因此 $T^*g=g$（两端不同空间的恒等映射），$T^*T=M_{r_P}$。设 $Z_v=\int dm_v$、$d\mu_v=dm_v/Z_v$；概率坐标中的同一转移为

$$
T_{\mathrm{prob}}=\sqrt{Z_S/Z_\infty}\,M_{r_P},\qquad
T_{\mathrm{prob}}^*=\sqrt{Z_\infty/Z_S}\,I,
\qquad T_{\mathrm{prob}}^*T_{\mathrm{prob}}=M_{r_P}.
$$

直接在概率内积中积分验证常数。只有 $r_P=1$ 几乎处处时这个全空间转移才酉。此处不据全空间非酉性断言每个特殊子空间上的限制都非等距。

**CHECK。** $P$ 为空时 $r_P=1$。原始测度与概率测度的伴随常数不同，Gram 乘子相同；与 `A-THETA-MULTIPLIER THM` 的背景通过度量规范对应，不再重写乘子来源。

<a id="s2"></a>

## S2 — CLAIM：非酉像空间的正确正交投影（THM）

**HYP。** $B:\mathcal H_0\to\mathcal H_1$ 有界可逆，$\mathcal M\subset\mathcal H_0$ 闭，$i:\mathcal M\hookrightarrow\mathcal H_0$ 是等距包含，$P=ii^*$。设 $G=i^*B^*Bi$。

**PROOF。** $G\ge\|B^{-1}\|^{-2}I_\mathcal M$，故可逆。算子

$$
P_{B\mathcal M}=BiG^{-1}i^*B^*
$$

自伴，平方等于自身，因为中间的 $i^*B^*Bi=G$；它在 $Bi\mathcal M$ 上等于恒等，其像恰为 $B\mathcal M$，故是所求正交投影。

相似幂等 $BPB^{-1}$ 是正交投影当且仅当 $[P,B^*B]=0$。确实，其自伴等式两边左乘 $B^*$、右乘 $B$ 后等价于 $B^*BP=PB^*B$。

例如 $B=\begin{pmatrix}1&0\\1&1\end{pmatrix}$、$P=\operatorname{diag}(1,0)$，相似幂等为 $\begin{pmatrix}1&0\\1&0\end{pmatrix}$，而像直线的正交投影为 $\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$。这两个算子不能互换。

**CHECK / VALUE。** 在 Sonin 模型中用 $B=\theta_S$ 并声明相应坐标即可应用此式。度量修正不会自动证明 $Q$ 保持任何 prolate 域。

<a id="s3"></a>

## S3 — CLAIM：所选域约化与最大域约化的两个门（THM-COND）

**HYP。** $A$ 自伴，$Q$ 正交投影。

**PROOF。** $Q D(A)\subset D(A)$ 且 $AQ=QA$ 等价于 $Q$ 与非实预解交换，也等价于与全部 Borel 谱投影交换。第一项到第二项用 $(A-z)$ 的双射性；第二项反过来用 $D(A)=\operatorname{Ran}(A-z)^{-1}$。由预解生成的谱泛函演算得第三项，第三项则通过谱积分回到域和作用。因此“约化一个所选自伴实现”有精确的算子意义。

要在边界商上使用 $Q$，本稿另要求

$$
Q D(T_{\max})\subset D(T_{\max}),\qquad
T_{\max}Q=QT_{\max}\quad\text{于 }D(T_{\max}),
$$

其中 $T_{\max}=T_{\min}^*$、$T_{\min}$ 闭对称。图范数中 $Q$ 有界，因为 $\|Qu\|^2+\|T_{\max}Qu\|^2\le\|Q\|^2(\|u\|^2+\|T_{\max}u\|^2)$。设 Green 形式 $\omega(u,v)=\langle T_{\max}u,v\rangle-\langle u,T_{\max}v\rangle$，则 $\omega(Qu,v)=\omega(u,Qv)$。最小域是 Green 形式对全部最大域的零化子，故 $Q$ 也保持最小域，才可诱导 $D(T_{\max})/D(T_{\min})$ 上的幂等。

**CHECK / OPEN。** 所选域上的交换不能无证替代最大域前件。对实际一般有限位正参数的 $Q_{\lambda,S}$，本阶段没有取得最大域保持性，边界分类以下始终带此 HYP。

<a id="s4"></a>

## S4 — CLAIM：边界矩阵、Riccati 方程及所有不变域（THM-COND）

**HYP。** S3 的最大域门成立；亏指数 $(r,r)$，$r\ge1$，有普通边界三元组，Green 规范与[零参数稿 Z6](zero-parameter-domain-and-limit.md)相同。写 $x=(\Gamma_0u,\Gamma_1u)$，

$$
K=\begin{pmatrix}0&-I\\ I&0\end{pmatrix},\qquad J=iK,
\qquad \omega(u,v)=x^*Ky.
$$

**PROOF：边界作用。** 诱导矩阵 $M_Q$ 满足

$$
M_Q^2=M_Q,\qquad M_Q^*J=JM_Q.
$$

第一式来自 $Q^2=Q$，第二式来自 Green 交换。设 $M_Q=\begin{pmatrix}a&b\\c&d\end{pmatrix}$，相乘给出 $d=a^*$、$b^*=-b$、$c^*=-c$，再加完整幂等方程，不能只检查某个对角块。

若代表向量 $\Theta$ 满足 $(\Gamma_0\Theta,\Gamma_1\Theta)=(I,0)$，$\Phi$ 满足 $(\Gamma_0\Phi,\Gamma_1\Phi)=(0,-I)$，则四块分别为 $\Gamma_0Q\Theta,-\Gamma_0Q\Phi,\Gamma_1Q\Theta,-\Gamma_1Q\Phi$。这只是实际边界值的定义；不能用有限 Jacobi 主块代替它们。

**PROOF：不变域方程。** 令 $w_\pm=x_0\pm ix_1$。自伴边界域为 $L_U:\ w_-=Uw_+$，$U\in U(r)$。$M_Q$ 在此坐标的四块为

$$
\begin{aligned}
K_{++}&=\tfrac12(a+d+i(c-b)),&K_{+-}&=\tfrac12(a-d+i(c+b)),\\
K_{-+}&=\tfrac12(a-d-i(c+b)),&K_{--}&=\tfrac12(a+d-i(c-b)).
\end{aligned}
$$

将 $w_-=Uw_+$ 代入变换后的两分量，所有 $w_+$ 都保持图关系的充要条件为

$$
K_{-+}+K_{--}U=U(K_{++}+K_{+-}U).
$$

这是不需分母可逆的 Riccati 式。$M_Q$ 是投影，作用可能湮灭某向量；不能擅自写成要求 $K_{++}+K_{+-}U$ 可逆的 Möbius 式。

**PROOF：存在性与非唯一性。** Krein 自伴幂等的像和核互为 $J$ 正交补：若 $x=M_Qv$、$M_Qy=0$，则 $x^*Jy=v^*JM_Qy=0$；两者直和为全边界空间，所以各自非退化。若像的符号为 $(p,q)$，核的符号为 $(r-p,r-q)$。一个 $M_Q$ 不变中性域 $L$ 分解为像内和核内的中性子空间，维数至多

$$
\min(p,q)+\min(r-p,r-q)=r-|p-q|.
$$

自伴域要求极大中性维数为 $r$，故必须 $p=q=k$。反过来，两个平衡的空间都能取极大中性子空间，其直和构成不变自伴域。在各自选定的正负正交坐标中，这些选择分别由 $U(k)$ 和 $U(r-k)$ 参数化。$r\ge1$ 时至少有一个非平凡酉群，所以单个 Sonin 投影一般不能唯一选域。

若另有 Fourier 通道分解，每通道边界符号 $(1,1)$ 且 $M_Q$ 与通道算子交换，则各通道的秩 0 或 2 允许全部 $U(1)$ 角；秩 1 的非退化像/核不能容纳中性直线。不变性仍不给唯一角。

**CHECK。** 符号平衡是实际边界作用的必要充分条件，不是由形式矩阵或投影秩推得的事实。与 CM v1 中同时约化两个 cutoff 而选出 distinguished 域的结论不同：这里只施加一个 Sonin 幂等。

<a id="s5"></a>

## S5 — CLAIM：Fourier 不变的闭空间未必保持算子域（THM）

**HYP。** 在 $\ell^2(\mathbb N_0)$ 上，$Ae_n=(n+1)e_n$，$Fe_n=(-1)^ne_n$。取归一化 $v$，$v_{2k}=c/(k+1)$、$v_{2k+1}=0$；令 $Q=|v\rangle\langle v|$、$C=I-Q$。

**PROOF。** $v\in\ell^2$，但 $\sum(n+1)^2|v_n|^2=\infty$，所以 $v\notin D(A)$；$Fv=v$，故 $FQ=QF$、$FCF=C$，$\ker C\cap\ker FCF=\mathbb Cv$。然而 $e_0\in D(A)$、$Qe_0\ne0$ 且是 $v$ 的倍数，因而 $Qe_0\notin D(A)$。

**CHECK / VALUE。** 这是抽象域反例，说明 Fourier 交换及闭 Sonin 型交空间不足以推出域保持；它不是实际 prolate 作用失败的反例。

<a id="s6"></a>

## S6 — CLAIM：零端点 Sonin 强极限及与任意扩张的强靠近（THM）

**HYP。** 经典模型取 $C_\lambda=\mathbf1_{[-\lambda,\lambda]}$、$\widehat C_\lambda=\mathcal F C_\lambda\mathcal F^{-1}$，Fourier 核为模 1 的标准核；固定有限 $S$ 使用 CCM24 的 $\lambda$ 无关、有界可逆 $\theta_S$ 及嵌套 Sonin 空间。

**PROOF。** 截断核的 Hilbert–Schmidt 范数为 $2\lambda$，因此
$\kappa_\lambda=\|C_\lambda\widehat C_\lambda\|=\|C_\lambda\mathcal F C_\lambda\|\le2\lambda$。对 $\lambda<1/2$，$\operatorname{Ran}C_\lambda+\operatorname{Ran}\widehat C_\lambda$ 闭，且对该两空间中的 $e,f$ 有
$\|e+f\|^2\ge(1-\kappa_\lambda)(\|e\|^2+\|f\|^2)$。

令 $r=(I-Q_{\lambda,\infty})x=e+f$。由正交投影的定义，
$\|r\|^2=\langle x,r\rangle=\langle C_\lambda x,e\rangle+\langle\widehat C_\lambda x,f\rangle$，故

$$
\|(I-Q_{\lambda,\infty})x\|
\le(1-\kappa_\lambda)^{-1/2}
\bigl(\|C_\lambda x\|^2+\|\widehat C_\lambda x\|^2\bigr)^{1/2}\to0.
$$

控制收敛给出 $C_\lambda\to0$ 强算子，酉共轭给出 Fourier cutoff 同样趋零。这里关键还有上面的角度界，单独两个强极限不足够。

经典 Sonin 空间的并稠密；其 $\theta_S$ 像仍稠密。$\mathcal M_{\lambda,S}$ 随 $\lambda\downarrow0$ 嵌套增加，故正交投影强趋于 $I$，无需错误使用相似投影公式。结合[零参数稿 Z3](zero-parameter-domain-and-limit.md)可得任意允许的逐项自伴扩张的

$$
Q_{\lambda,S}-E_-(W_{\lambda,S}^{\Theta(\lambda)})\longrightarrow0
\quad\text{强算子}.
$$

逐向量范数至多是 $\|(I-Q)x\|+\|(I-E_-)x\|$，故结论不需要两个投影交换。

**SOURCE / CHECK。** SJW I:794–871；不新增计算证书。强靠近不给约化、范数或迹范数极限，也不选择正参数边界角。

## OPEN / VALUE：保留的实际缺口

S1–S2 给出正确的度量与正交投影；S3–S4 完成带最大域前件的边界分类；S5 防止以 Hilbert 空间不变性代替域作用；S6 完成零端点的投影拓扑增量。实际一般有限位正参数的最大域动作、边界矩阵及指定扩张仍未取得。

本稿不完成 `CM22-GAP-TRUNC OPEN` 的压缩换位子，不扩大 A.5 的既有 Calkin 结论，不结清 `UNVER-C-PROLATE-REALIZATION OPEN`。独立复核与接收清单在第五阶段；本阶段详见[报告](../../sources/audits/semilocal-extracts/extraction-report.md)。

## SOURCE：局部锚点到冻结原文

| 本区锚点 | 原文定位 |
|---|---|
| [S1](#s1) | SJW:I:193–300 |
| [S2](#s2) | SJW:G:185–257；SJW:I:193–300 |
| [S3](#s3) | SJW:I:409–500 |
| [S4](#s4) | SJW:G:400–683 |
| [S5](#s5) | SJW:I:409–500 |
| [S6](#s6) | SJW:I:794–871 |

SJW 的 D–I 为 `paper/appendices/` 中相应字母的整合附录；CODE 为 `code/ccm_finite_S_intervals.py`。完整路径、行段及散列在[锚点清单](../../sources/audits/semilocal-extracts/baseline/extraction-claims.json)逐项给出；代码只读作算法定位，未执行。
