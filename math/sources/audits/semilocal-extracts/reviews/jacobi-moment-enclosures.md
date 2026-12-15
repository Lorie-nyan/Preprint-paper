---
outcome: INDEPENDENT-ADVERSARIAL-REVIEW
formal_record: false
reviewer: independent-subagent-jacobi-domains
draft: jacobi-moment-enclosures.md
reviewed_anchors: [M1, M2, M3, M4]
---

# Jacobi 矩外包与重构：独立对抗复核

本复核由新上下文中的独立子代理完成，与原稿撰写者分离；它不是外部人类 peer review。审阅对象是 [jacobi-moment-enclosures.md](../../../../spectral-results/realizations/jacobi-moment-enclosures.md) 的四个锚点。逐条回读冻结源码、重算承重恒等式并寻找反例；原稿及历史自检不是本次独立核验的依据。来源身份见 [source-record.md](../source-record.md)、[来源清单](../baseline/source-inventory.json) 和 [逐锚点清单](../baseline/extraction-claims.json)。本次涉及的九个 SJW 源码文件均重新核对散列，匹配冻结清单。

裁定为 2 项 `accepted-proof / THM`、2 项 `accepted-conditional / THM-COND`。这些是独立提取包内的可引用范围，不改变 audit_twenty_seven 或其他正式记录。没有重放区间程序，也没有接收任何 THM-CA 数值行。

<a id="m1"></a>

## M1

**CLAIM。** 接收有限阶导数的统一矩形格尾和分母下界，类型为 **THM**。

**HYP。** 有限素数集、非负整数矩形截断、正权重及 $g(t)=(\operatorname{sech}t)^{1/2}$。阶数先固定；常数 $B_j$ 可以依赖阶数。没有对阶数无穷或有限位集增长的一致性结论。

**DEP-SOURCE。** 实际回读 `SJW:paper/chapters/03_lattice.tex:95–210`，包括导数递推、M 判据、矩规范和正项尾式。既有精确格和作为声明的输入，不把来源身份当作格和的新增证明。

**PROOF。** 独立从 $g'=-yg/2$、$y'=1-y^2$ 重得 $g^{(j)}=Q_j(y)g$。因此每个格项的第 $j$ 阶导数绝对值至多 $B_jw(k)$。对所有不超过 $j$ 的导数分别用有限总权质量作支配，逐次应用微分定理，解决了“级数可求导”这个前件；不是只在 $t=0$ 形式求导。矩形内外质量由乘积几何级数精确计算，得到 $B_j\Omega_K$。

独立检查正项望远镜式：按第一个越出矩形的坐标分配补集，前面的坐标取 $T$，该坐标取 $A-T=2r^{K+1}/(1-r)$，后面的坐标取 $A$。这些部分互不重叠且覆盖全部补集。原点格项为 1 且其他项为正，故 $\Psi(0)\ge1$。

**CHECK。** 空素数集给出尾 0；$K_p=0$ 时尾因子仍是 $2r_p/(1-r_p)$。不存在把 union bound 错当精确质量、或把导数绝对值界用成导数符号的步骤。多项式系数范数是保守上界，并不需要达到函数导数的最优上确界。

**OPEN-VALUE。** 可引用解析尾规范；初等函数的外向舍入和实际程序输出另验。此定理不认证任何有限 Jacobi 系数，也不提供无限链的渐近。

<a id="m2"></a>

## M2

**CLAIM。** 接收归一化矩、变量缩放及 modified moments 的包含性，类型为 **THM-COND**。

**HYP。** 每个有限和及参数区间包含真值，所有运算外向舍入。分母与分子使用同一个原始正测度；$\tau>0$。这不是给定精度一定足够的断言。

**DEP-SOURCE。** 实际回读 `SJW:paper/chapters/06_interval_algorithm.tex:1–180` 和 `SJW:code/ccm_finite_S_intervals.py:368–510`。代码只作原始/概率输入、缩放和尾加法的接口定位，没有执行。

**PROOF。** 分母尾是正项，故 $\Psi(0)\in I_{0,K}+[0,\Omega_K]$；再与 $[1,\infty)$ 相交仍包含真值，且不含 0。分子尾一般无已知符号，须用对称区间。正分母除法遂保留包含性。由 $k\mapsto-k$ 及 $g$ 的偶性重得所有奇矩严格为 0。

缩放特征函数为 $\phi(t/\tau)$，故导数及未归一化矩尾都乘 $\tau^{-j}$，Jacobi 系数除以 $\tau$。对参考多项式的有限线性组合，直接三角不等式给出 $\Omega_K\sum_j|c_{\ell j}|B_j\tau^{-j}$。若采用概率测度，必须再除以同一个质量分母；有限点上先合并求值只改变区间宽度，不改变真值。

**CHECK。** 检查了符号 $i^{-2k}=(-1)^k$、质量尾的单边性和原始/概率 Gram 的同一常数。原代码最高原始矩阶数为 $2N+2$，与取得 $a_N$ 的需求一致。代码中的额外缩放、预算和 Arb 正性声明没有因此获得程序正确性接收。

**OPEN-VALUE。** 可作条件性区间输入契约。不能把原始 modified moment 与概率 $m_0=1$ 混用；这种混用不满足本项 HYP。

<a id="m3"></a>

## M3

**CLAIM。** 接收四种有限重构的共同精确目标，类型为 **THM**。

**HYP。** 同一正、无限支撑测度、所需有限阶矩存在，参考链首一且与缩放变量一致。每个有限 Gram 正定。正交多项式及递推采用通常的实系数规范；偶测度只是令 $b_j=0$ 的额外特例。

**DEP-SOURCE。** 实际回读 `SJW:paper/chapters/06_interval_algorithm.tex:64–156` 及 `SJW:code/ccm_finite_S_intervals.py:756–808`。源码的 modified Chebyshev 分支限于偶测度；原稿显示的一般参考链代数另外独立核验。

**PROOF。** 首一三角基变换行列式为 1，因此 $\Delta_j=\prod_{k<j}h_k$。逐级 Schur 补是首一多项式对低次空间的平方距离，故无主元 LDL 枢轴就是 $h_k$，而不是不定矩阵上任意带置换的 LDL 对角项。乘法算子的对称性及次数正交给出 Stieltjes 的三项递推和 $a_{j-1}^2=h_j/h_{j-1}$。

为检查 modified Chebyshev 的下标，直接把 $P_j=(x-b_{j-1})P_{j-1}-a_{j-2}^2P_{j-2}$ 与 $xR_\ell=R_{\ell+1}+\alpha_\ell^0R_\ell+\beta_\ell^0R_{\ell-1}$ 代入积分，重得原稿的四项式。$R_j-P_j$ 次数小于 $j$，故 $\sigma_{jj}=h_j$。写 $P_j=x^j+p_jx^{j-1}+\cdots$、$R_j=x^j+r_jx^{j-1}+\cdots$，则

$$
\frac{\sigma_{j,j+1}}{h_j}=r_{j+1}-p_{j+1},\qquad
p_{j+1}=p_j-b_j,\quad r_{j+1}=r_j-\alpha_j^0,
$$

从而得到 $b_j=\alpha_j^0+\sigma_{j,j+1}/h_j-\sigma_{j-1,j}/h_{j-1}$。$j=0$ 的最后一项取 0，与初始化一致。

**CHECK。** 用标准库精确分数对一个非对称正的低阶 Gram 数据和另一条首一参考链核查了 23 个范数、对角系数及混合递推等式，全部相等。该有限人工数据只诊断一般公式中的符号与下标，不是 Euler 链数值证书，也不代替上述一般证明。特别核对 $\Delta_j$ 的维数 $j$ 与形式 q 的 $D_n$ 的维数 $n+1$。

重跑入口为 [精确代数检查](../checks/jacobi-review-algebra.py)，回执为 [Jacobi 代数回执](../baseline/jacobi-review-algebra-checks.json)。同一入口还保存 A5 的既有 21 项形式检查，不扩大测试范围。

**OPEN-VALUE。** 四法共享精确目标的代数论断可引用；附件程序全部分支的实现正确性、稳定性和精度优势仍未接收。

<a id="m4"></a>

## M4

**CLAIM。** 接收联合区间验收的包含性及失败解释，类型为 **THM-COND**。

**HYP。** M2 的包含性输入成立，每条运算图使用有效区间运算，正除数、范数、枢轴及正平方根均有严格正下端。通过算法、精度或预算门只针对预定有限指标。

**DEP-SOURCE。** 实际回读 `SJW:paper/chapters/06_interval_algorithm.tex:135–169`，并核对 M2–M3 的输入及共同目标。归档的既有 payload 不承担本项证明。

**PROOF。** 按有限运算图归纳，包含性在每一步传递；同一输入的重复使用会扩大外包，不会自行破坏包含。M3 保证几个图的真值相同，因此交集仍含真值。若两个被宣称有效的输出不相交，至少一个包含性或共同目标声明失效。

**CHECK。** 严格正量的区间碰零不能推出精确量为零：例如真值 1 可以被保守区间 $[-1,3]$ 包含。奇矩及偶测度的对角系数则允许退化区间 $[0,0]$，不属于正性失败。以更高显示位数输出同一个球不会补足正下端。

**OPEN-VALUE。** 联合验收规则可条件引用；所有程序重放和 THM-CA 接收继续留门。不能从有限验收或某一法的碰零外推矩问题奇异、全指标渐近或 LC/LP。
