# Jacobi 矩外包与重构的联合验收

> 本文保留独立提取包的完整数学论证。旧稿标题中的 THM/THM-COND 是包内证明类型；2026-10-10 的新上下文子代理复核范围及更正见[准入记录](../../sources/audits/semilocal-extracts/accepted-content.md)与[更正记录](../../sources/audits/semilocal-extracts/corrections.md)。它们不是外部同行评议；本次整理没有认证新数值或补足实际有限位前件。原稿及来源版本见[来源登记](../../sources/audits/semilocal-extracts/source-record.md)。
## CLAIM / DEP：对象与增量

本稿提取精确格和到严格有限系数外包的操作链。`A-MOMENTS-LATTICE THM`、`CCMq24-P3.1 THM`、`CCMq24-C4.2 THM`、`CCMq24-P4.1 THM` 承载格和、确定矩问题及 Hankel 背景；这些背景不另登记为新增成果。下面的局部锚点不属于 audit_twenty_seven 正式索引，THM 表示所写纯证明的类型，逐项接收范围以随附准入记录为准。

**SOURCE。** SJW `paper/chapters/03_lattice.tex:95–210`、`paper/chapters/06_interval_algorithm.tex:1–180`；modified Chebyshev 的偶测度实现定位为 `code/ccm_finite_S_intervals.py:756–808`，本稿显式展开其共同首一范数的代数等价性。第一阶段[逐项台账](../../sources/audits/semilocal-extracts/comparison-ledger.md)的 J-MOMENT 是判重入口。源码路径及行号按[来源清单](../../sources/audits/semilocal-extracts/baseline/source-inventory.json)的冻结字节。

内积共轭第一变量。固定有限素数集 $P=\{p_1,\ldots,p_d\}$，写

$$
r_p=p^{-1/2},\quad w(k)=\prod_{p\in P}r_p^{|k_p|},\quad
\Lambda(k)=\sum_{p\in P}k_p\log p,\quad g(t)=(\operatorname{sech}t)^{1/2}.
$$

复用精确公式 $\Psi(t)=\sum_{k\in\mathbb Z^d}w(k)g(t+\Lambda(k))$ 和概率特征函数 $\phi(t)=\Psi(t)/\Psi(0)$。原始正测度与概率测度相差常数；Jacobi 系数相同，Gram 范数和矩输入必须使用同一规范。

<a id="m1"></a>

## M1 — CLAIM：所有有限阶导数的矩形格尾（THM）

**HYP。** $K_p$ 为非负整数，$\Psi_K$ 只求和于 $|k_p|\le K_p$。定义

$$
Q_0(y)=1,\qquad Q_{j+1}(y)=(1-y^2)Q_j'(y)-\tfrac12 yQ_j(y),
\qquad B_j=\sum_\ell|[y^\ell]Q_j|.
$$

令

$$
A_p=\frac{1+r_p}{1-r_p},\qquad
T_p(K_p)=1+\frac{2r_p(1-r_p^{K_p})}{1-r_p},\qquad
\Omega_K=\prod_p A_p-\prod_p T_p(K_p).
$$

则对所有实 $t$，$|\Psi^{(j)}(t)-\Psi_K^{(j)}(t)|\le B_j\Omega_K$，并且 $1\le\Psi(0)$。

**PROOF。** $g'=-\frac12\tanh(t)g$，$\tanh'=1-\tanh^2$，归纳得 $g^{(j)}(t)=Q_j(\tanh t)g(t)$。由 $|\tanh t|\le1$、$g(t)\le1$，绝对值至多 $B_j$。权重总和为 $\prod A_p$，矩形内总和为 $\prod T_p$；二者相减就是矩形外的正权重质量。导数级数受 $B_j\prod A_p$ 控制，可逐项求导，并得到所述尾界。$k=0$ 项在 $t=0$ 为 1，其余项为正，给出分母下界。

为避免大数相减丧失区间精度，尾质量还可写为全部正项的望远镜式

$$
\Omega_K=\sum_{j=1}^d
\left(\prod_{i<j}T_{p_i}\right)
\frac{2r_{p_j}^{K_{p_j}+1}}{1-r_{p_j}}
\left(\prod_{i>j}A_{p_i}\right).
$$

此式由逐次用 $T_{p_j}$ 替换 $A_{p_j}$ 得到，与差式精确相等。$P$ 为空时空积为 1、尾为 0。

**CHECK。** $B_j$ 是有理系数多项式的可精确上界；$r_p$、$\log p$ 和 $g$ 的有限和评价仍须有外向舍入。尾公式本身不验证任何程序输出。

<a id="m2"></a>

## M2 — CLAIM：归一化矩、缩放与 modified moments（THM-COND）

**HYP。** 各有限和、参数与初等函数均有包含真值的区间；区间运算外向舍入。设 $I_{j,K}$ 包含 $\Psi_K^{(j)}(0)$，$I_{0,K}$ 包含 $\Psi_K(0)$。用 M1 给出

$$
D=\bigl(I_{0,K}+[0,\Omega_K]\bigr)\cap[1,\infty),\qquad
N_j=I_{j,K}+[-B_j\Omega_K,B_j\Omega_K].
$$

则偶数概率矩 $m_j=i^{-j}\Psi^{(j)}(0)/\Psi(0)$ 包含在 $i^{-j}N_j/D$ 中；奇数矩精确为 0。若变量缩放为 $x=s/\tau$，$\tau>0$，第 $j$ 阶矩和其原始尾界分别乘 $\tau^{-j}$。

**PROOF。** M1 给出分子包含关系；正尾与分母下界给出 $\Psi(0)\in D$ 且 $\inf D\ge1$。正分母的区间除法保留包含关系。格上的 $k\mapsto-k$、$g(-t)=g(t)$ 使 $\Psi$ 为偶函数，因此奇数阶导数及奇数矩为零。缩放的特征函数是 $\phi(t/\tau)$，链式法则给出 $\tau^{-j}$，Jacobi 系数相应除以 $\tau$。

对参考多项式 $R_\ell(x)=\sum_j c_{\ell j}x^j$，modified moment 为 $\nu_\ell=\int R_\ell\,d\mu$。若原始测度采用 $\Psi$ 的规范，其矩形尾的绝对上界为

$$
\Omega_K\sum_j |c_{\ell j}|B_j\tau^{-j}.
$$

先在同一格点直接计算多项式导数线性组合，再加这个尾，得到同一真值的外包。若用概率测度，再除以同一个 $D$。独立矩区间的线性组合也有效，但可能因忽略相关性而更宽。

**CHECK。** 正测度的整体常数不改变 Jacobi 系数，但不能将概率 $m_0=1$ 与原始 $\nu_\ell$ 混在一个 Gram 输入中。M2 的条件是包含性运算，不是某个特定精度足够的断言。

<a id="m3"></a>

## M3 — CLAIM：四种重构具有同一个精确目标（THM）

**HYP。** 使用同一正、无限支撑测度的矩，有限重构只需要有限阶矩。设 $H_j=(m_{a+b})_{a,b=0}^{j-1}$、$\Delta_j=\det H_j$、$\Delta_0=1$；首一正交多项式为 $P_j$，$h_j=\|P_j\|^2$。约定 $a_{-1}=0$。

**PROOF：Hankel / LDL。** 首一 Gram–Schmidt 的基变换为对角全 1 的三角矩阵，因此

$$
\Delta_j=\prod_{k=0}^{j-1}h_k>0,\qquad
a_j^2=\frac{h_{j+1}}{h_j}
=\frac{\Delta_{j+2}\Delta_j}{\Delta_{j+1}^2}.
$$

无主元 LDL 的对角枢轴正好是这些 $h_k$。这由逐步 Schur 补等于剔除低次多项式后的平方范数得到；它不是以不定矩阵的任意 LDL 代替正测度输入。

**PROOF：Stieltjes。** $xP_j$ 与次数 $<j-1$ 的多项式正交，因为乘 $x$ 后次数仍 $<j$；其 $P_{j+1}$ 系数由首一性等于 1，其 $P_j$ 系数为 $b_j=\int xP_j^2\,d\mu/h_j$。与 $P_{j-1}$ 配对并把 $x$ 移到另一侧，系数为 $h_j/h_{j-1}=a_{j-1}^2$。所以

$$
P_{j+1}=(x-b_j)P_j-a_{j-1}^2P_{j-1}.
$$

偶测度给出 $P_j$ 的宇称及 $b_j=0$。计算所得范数与 Hankel 枢轴是同一组 $h_j$。

**PROOF：modified Chebyshev。** 给定首一参考链
$R_{\ell+1}=(x-\alpha_\ell^0)R_\ell-\beta_\ell^0R_{\ell-1}$，设
$\sigma_{j\ell}=\int P_jR_\ell\,d\mu$。初始化 $\sigma_{0\ell}=\nu_\ell$、$\sigma_{-1,\ell}=0$，负下标项为 0。将两条三项递推代入积分得

$$
\sigma_{j\ell}=\sigma_{j-1,\ell+1}
+(\alpha_\ell^0-b_{j-1})\sigma_{j-1,\ell}
+\beta_\ell^0\sigma_{j-1,\ell-1}
-a_{j-2}^2\sigma_{j-2,\ell}.
$$

首一性和正交性给出 $\sigma_{jj}=h_j$。比较 $P_{j+1}$ 与 $R_{j+1}$ 的 $x^j$ 系数，再减去低一级的相同比较，得到

$$
a_{j-1}^2=\frac{\sigma_{jj}}{\sigma_{j-1,j-1}},\qquad
b_j=\alpha_j^0+\frac{\sigma_{j,j+1}}{\sigma_{jj}}
-\frac{\sigma_{j-1,j}}{\sigma_{j-1,j-1}}.
$$

在 $j=0$ 时最后一项取 0。因此 modified moments 是同一首一正交过程在参考链中的三角表达，不是另一个谱问题。四法给出相同 $a_j>0$ 的正平方根。此处展开代数等价性；不宣称附件实现的每个分支已经验证。

**CHECK。** $\Delta_j$ 是 $j\times j$ 行列式；[形式 q 稿](jacobi-asymptotic-gates.md)的 $D_n$ 是 $(n+1)\times(n+1)$，二者下标差 1。参考变量缩放时 $\alpha^0,\beta^0$ 必须一起缩放。

<a id="m4"></a>

## M4 — CLAIM：联合区间验收的包含性及失败语义（THM-COND）

**HYP。** M2 的输入有效，四种重构每步采用有效区间运算，凡精确量必须为正的除数、范数、枢轴和平方根被证明有正下端；目标指标及所需矩阶数预先固定。

**PROOF。** 对有限运算图归纳：输入包含真值；加减乘保持包含；除数不含 0 时区间除法保持包含；被开方区间的下端为正时正平方根保持包含。M3 保证四个图的真值相同，故它们的系数区间交集仍包含该真值。若还要求宽度或精度门，则通过者只提供这一有限指标范围的外包。

因此，正范数区间含 0 表示该次计算未认证；不能推出真范数为 0 或矩问题奇异。若声称都有效的两个区间不交，则至少一个包含性、输入或实现声明有错；这也不构成测度公式的数学反例。精确的奇数矩 0 不属于“必须正”的枢轴，不能套用碰零失败规则。

**CHECK / OPEN。** 归档中的 N=5 证书仅核对原始字节身份；本阶段没有执行验证器或重放。N=12 的原文报告、N=25 中 Stieltjes 的 $h_{20}$ 碰零，均不产生本阶段 THM-CA。大指标联合验收、精度选择及实际程序正确性仍需证书阶段。M4 不推出无限链渐近或 LC/LP 分类。

## VALUE：可引用范围与接口

M1–M4 给出有尾界、有分母门、共同精确目标和明确失败解释的有限外包规范。它补充 `A-MOMENTS-LATTICE THM` 的可执行接口，不改变 C 的已证响应，也不改变 `UNVER-C-PROLATE-REALIZATION OPEN`、`A-STAR-SIMPLE-INF OPEN` 的状态。

本稿的检查记录见[提取报告](../../sources/audits/semilocal-extracts/extraction-report.md)；历史独立对抗复核范围见随附准入记录。

## SOURCE：局部锚点到冻结原文

| 本区锚点 | 原文定位 |
|---|---|
| [M1](#m1) | SJW:LATTICE:95–210 |
| [M2](#m2) | SJW:INTERVAL:1–180；SJW:CODE:368–510 |
| [M3](#m3) | SJW:INTERVAL:1–180；SJW:CODE:756–808 |
| [M4](#m4) | SJW:INTERVAL:1–180 |

SJW 的 D–I 为 `paper/appendices/` 中相应字母的整合附录；CODE 为 `code/ccm_finite_S_intervals.py`。完整路径、行段及散列在[锚点清单](../../sources/audits/semilocal-extracts/baseline/extraction-claims.json)逐项给出；代码只读作算法定位，未执行。
