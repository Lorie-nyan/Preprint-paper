---
outcome: INDEPENDENT-ADVERSARIAL-REVIEW
formal_record: false
reviewer: independent-subagent-jacobi-domains
draft: zero-parameter-domain-and-limit.md
reviewed_anchors: [Z1, Z2, Z3, Z4, Z5, Z6, Z7]
---

# 零参数定义域与极限：独立对抗复核

本复核由新上下文中的独立子代理完成，与原稿撰写者分离；它不是外部人类 peer review。对象为 [zero-parameter-domain-and-limit.md](../../../../spectral-results/realizations/zero-parameter-domain-and-limit.md)。实际回读 F/H 的图核心、谱、变化边界和投影证明；同时读取经典主源缓存中的最大域、distinguished 域及 Theorem 2.6 证明。历史自检和“已读”标签不代替承重复核。

来源见 [source-record.md](../source-record.md)、[来源清单](../baseline/source-inventory.json)、[外部输入](../baseline/external-inputs.json) 和 [锚点清单](../baseline/extraction-claims.json)。F/H 散列重新匹配冻结值；经典缓存 <code>SJW:primary_sources/cm2112v1-source.tar</code> 的散列重新匹配发布清单，读取其成员 <code>Draft2.tex</code>。这些是已保存副本的本次回读，不声称重新取得原始附件。

经典源码缓存是本次新增的回读身份，旧外部输入对它只登记过 web PDF。容器 SHA-256 为 <code>d67b8719bf5c22db9bc86af64a2dc821deb0238327ecb7613722ed47d1fd98ae</code>，匹配 SJW <code>release_manifest_sha256.txt:72</code>；成员 <code>Draft2.tex</code> 为 54,217 字节，SHA-256 为 <code>436460365b5dab63f6eac58f4c6f54a96d1a7d46c3c0193a719f71610e7fff9c</code>。标题、作者及域/定理结构又与 [arXiv v1 条目](https://arxiv.org/abs/2112.05500v1) 和 [主源 PDF 第 2、6–7 页](https://arxiv.org/pdf/2112.05500v1) 交叉核对。源码下载未成功，故本次不声称本地 tar 与当前远端下载字节相等；本次缓存登记另由第五阶段来源汇总保存。

裁定为 5 项 <code>accepted-proof / THM</code>、2 项 <code>accepted-conditional / THM-COND</code>。Z4 有一项来源覆盖补明：全物理空间的谱句不能单独负责 even Hermite–Jacobi 载体；下面在相同经典域内给出直接检查。该补明不改变 Z4 类型，也不补做有限位研究。

<a id="z1"></a>

## Z1

**CLAIM。** 接收 $W_0$ 的多项式图核心、本质自伴性和确定域，**THM**。

**HYP。** 固定有限位集的偶、正谱测度，并有 $\int e^{a|s|}(1+s^4)\,d\mu_S<\infty$。前算子是已声明谱变换下多项式上的 $-s^2-1/4$。

**DEP-SOURCE。** 实际回读 <code>SJW:paper/appendices/F_prompt03_weyl_and_boundary.tex:537–581</code> 和 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:90–206</code>。核对指数尾、谱模型、加权多项式稠密及宇称约化。

**PROOF。** 对 $\nu=(1+s^4)\mu_S$，正交于多项式的 $g\in L^2(\nu)$ 给有限复测度 $\overline g\,\nu$。Cauchy–Schwarz 给任意 $b<a/2$ 的指数全变差矩；对更小局部带还可支配任意阶导数，因此 Laplace 变换全纯。全部矩为零令其全部原点导数为零；解析唯一性和虚轴 Fourier 唯一性相继推出测度为零。这里确实证明了加权空间稠密，而非只复用普通 $L^2$ 稠密。

乘子图权 $1+(s^2+1/4)^2$ 与 $1+s^4$ 双侧等价，故多项式是完整自伴乘子的图核心。有限 Jacobi 向量在谱变换下恰为多项式，初始表达式的闭包遂等于该乘子。偶测度使两个宇称投影保持多项式、与乘子对易且图范数收缩，各块也有图核心。

**CHECK。** 有限测度正交中的共轭位置与原稿的第一变量共轭约定一致。没有把一般本质自伴算子的平方在任意核心上仍本质自伴当作定理使用；本项靠独立的含 $s^4$ 图稠密证明。

**OPEN-VALUE。** 接收零参数唯一实现；这不决定正参数扩张。

<a id="z2"></a>

## Z2

**CLAIM。** 接收零参数连续负谱、逆范数和非紧预解，**THM**。

**HYP。** Z1 的乘法实现，测度全支撑且非原子。实际 Gamma–有限 Euler 测度满足更强的处处正密度条件，但证明没有偷加离散谱前件。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:90–178</code> 的测度与谱证明。

**PROOF。** 连续乘子 $-s^2-1/4$ 在全支撑测度下的本质值域为 $(-\infty,-1/4]$。每个水平集至多含两点，非原子性排除所有本征向量。每个谱邻域对应正测度非原子集，其 $L^2$ 无限维，所以谱全属本质谱。乘子绝对值的本质下确界为 $1/4$，因此逆范数恰为 4，负谱投影为 $I$。

独立检查非紧性：取某有正测度的有限区间，预解乘子的绝对值在那里有正下界；区间内可取正交单位序列，乘子像范数不趋零。正交序列弱趋零，故紧算子的必要条件被违反。

**CHECK。** 谱端点 $-1/4$ 属谱但不是特征值；全负谱不等于存在负谱最底本征态。

**OPEN-VALUE。** 接收乘法模型谱事实，不识别任何正参数真实基态。

<a id="z3"></a>

## Z3

**CLAIM。** 接收任意逐项自伴扩张的零参数强预解极限及负半轴投影强极限，**THM**。

**HYP。** 固定同一 Hilbert 载体和有限位集；每个 $A_j$ 扩张声明的 $W_{\lambda_j}|_{c_{00}}$，$\lambda_j\downarrow0$。自伴扩张的存在是该序列的前提；不要求边界参数正则。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:180–239</code>，并独立核对 Z1 的图核心。

**PROOF。** $(W_0-i)c_{00}$ 稠密；在该集上预解恒等式右侧是 $(A_j-i)^{-1}\lambda_j^2Vu$，由统一自伴预解界趋零。每个 $Vu$ 有限支撑，完整域不用一致。统一有界性将收敛延伸至全空间；标准预解恒等式再给全部非实点。

负半轴的无穷端不能仅靠局部指标夹逼处理。独立核原稿的谱质量步骤：$C_0$ 测试函数收敛且极限谱测度总质量等于固定向量范数平方；取覆盖足够大极限质量的紧截断，就得到近似测度的紧性。其余只需在 0 附近夹逼指标，因极限在 0 无原子而消去误差。得到投影弱收敛到 $I$ 后，用 $\|(I-P_j)x\|^2=\|x\|^2-\langle x,P_jx\rangle$ 得逐向量范数收敛。

**CHECK。** 强预解结论只使用极限的共同图核心，未暗用所有扩张的共同完整域、相同边界角或边界参数收敛。该量词是扩张无关，而不是规范扩张已被选定。

**OPEN-VALUE。** 可引用强预解与负谱强极限；范数、秩、迹范数以及原截断收敛均未随之取得。与 Sonin 投影的合并结论另依赖 S6。

<a id="z4"></a>

## Z4

**CLAIM。** 接收“范数预解加一致零间隙仍不足”及经典族负投影范数极限失败，**THM**。需补明经典 even 载体的来源检查。

**HYP。** 第一部分是原稿明示的公共域对角反例。第二部分是正参数经典 distinguished 实现，经固定 Hermite–Jacobi 酉识别到本包的无穷位载体。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:241–270,316–436,756–833</code>。主源回读 <code>CM-prolate-v1:Draft2.tex:251–312,567–633</code>，并核对 <code>CCM24-v2:mainc2m24fine.tex:825–843</code> 的 even Hermite 载体。

**PROOF：抽象部分。** 仅第 $n$ 坐标的预解差非零，其模为 $2n/(n^2+1)\to0$；负投影则差一个正交 rank-one 投影，范数恒 1。该失效来自谱经过无穷端换号，不经过零间隙。对每个固定向量，坐标尾仍给投影强收敛。

**PROOF：经典载体补明。** CM Theorem 2.6(iv) 的原句是全 $L^2(\mathbb R)$ 的双侧无界谱，单独不能推出 even 子空间的正谱。这里的 Jacobi 载体对应物理空间 $L^2(\mathbb R)^{ev}$，基向量是偶 Hermite 模式，谱变量 $s$ 中的两条 Jacobi 宇称则对应 Fourier grading，而不是物理 even/odd 两空间的混合。

固定 $a>0$，取非零偶 $\chi\in C_c^\infty((-a/2,a/2))$，令 $f_k(x)=\chi(x)\cos(kx)$。它是偶 Schwartz 函数，包含在 CM 原前算子及 distinguished 域中。域内分部积分给

$$
\langle \mathcal W_a f_k,f_k\rangle
=\int (a^2-x^2)|f_k'|^2+(2\pi ax)^2|f_k|^2\,dx.
$$

支撑上 $a^2-x^2\ge3a^2/4$，$\|f_k\|^2\to\|\chi\|^2/2>0$，导数的主项为 $-k\chi\sin(kx)$。Riemann–Lebesgue 与交叉项界给归一化二次型至少 $c_a k^2-O_a(k)\to+\infty$。故 even restriction 的正谱子空间非零。这同时抵抗坐标约定中有限的常数位移和正比例：高频二次型仍趋正无穷；本包采用的无穷位表达式按 Hermite 归一化与物理式相同。

于是每个正参数的 even 负投影均不等于 $I$，其距 $I$ 的范数恰为 1；强趋 $I$ 则由 Z3 在固定酉载体上得出。

**CHECK。** 本条补明的是全空间定理到所用载体的引用范围，不是宣称主源定理错误。应在汇总更正中记录此补明。原反例没有断言经典实际族也范数预解趋零参数。

**OPEN-VALUE。** 接收两个拓扑否证的正确限定；不声称任何有限位族的范数极限。

<a id="z5"></a>

## Z5

**CLAIM。** 接收正参数 distinguished 族在恒等物理识别下完整域不同，**THM**。

**HYP。** 原稿的物理表达式、分布最大域、$a,b>0$ 且 $a\ne b$，以及 CM distinguished 域纳入 $\beta_a=\mathbf1_{[-a,a]}$。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:316–436</code>；主源实际回读 <code>CM-prolate-v1:Draft2.tex:297–312,471–495,499–610</code>。后者给最大域、$\beta_+$、边界函数和 $\mathcal L_\beta$，不限于一个摘要域名称。

**PROOF。** 先乘后求导：$(b^2-x^2)\beta_a'=(b^2-a^2)(\delta_{-a}-\delta_a)$。因此作用后的非 $L^2$ 部分恰是 $-(b^2-a^2)(\delta'_{-a}-\delta'_a)$，没有被遗漏的可抵消势项；势乘子作用于有界紧支撑函数，属于 $L^2$。故 $b\ne a$ 时不在最大域。

当 $b=a$ 时分布奇异部分消失。主源定义的 $\beta$ 边界条件在有限奇异端满足零通量，且该函数在无穷端为零；所以 $\beta_a$ 的确在自己的 distinguished 域。这一步不能仅由“在最大域”推断。

**CHECK。** $\beta_a$ 也是物理偶函数，故这个域差异同样适用于上述 even 载体。反例排除未经变换的公共完整域，并不否定合适的图平凡化。

**OPEN-VALUE。** 接收实际经典域反例；一般有限位域的参数正则性仍开放。

<a id="z6"></a>

## Z6

**CLAIM。** 接收图平凡化前件下的边界预解正则性，**THM-COND**。

**HYP。** 固定正参数区间、固定亏指数，普通满射边界三元组；原稿列出的四个有界算子族在固定图空间中范数连续、$C^k$ 或实解析，边界路径同样正则。实际族满足这些条件仍是接口门。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:428–672</code>，包含图块逆、Weyl/Green 恒等式、Cayley 参数及 Krein 公式的证明。

**PROOF。** 固定图空间上的块算子 $d\mapsto((T_{\max,t}-z)G_td,\Gamma_{0,t}G_td)$ 在参考点双射；自伴参考域和亏空间分解负责两分量的解，而图有界逆负责规范。可逆群开放和逆映射正则性产生参考预解、$\gamma$ 场及 Weyl 函数的正则性。

独立检查第一变量共轭规范的符号：取 $u=R_D(z)f$、$v=\gamma(\bar z)h$，Green 式两侧的谱参数项相消，得到 $\Gamma_1R_D(z)=\gamma(\bar z)^*$。代入 $\Gamma_1=B\Gamma_0$ 给 $(B-M)x=\gamma(\bar z)^*f$，所以局部 Krein 项为正号；代入 $C\Gamma_0+D\Gamma_1=0$ 给 $(C+DM)x=-D\gamma(\bar z)^*f$，全局式为负号。非实点上自伴性排除这些有限矩阵的核。

**CHECK。** $U=-I$ 时 $D=0$，全局式正确退回参考 Dirichlet 预解；$U+I$ 图失效不表示路径失效。实能量处须另验共同预解集；复参数全纯延拓须检查整个块系统，不能把取伴随操作当作全纯。

**OPEN-VALUE。** 接收条件性变化域定理；不接收实际 $G_t$ 或边界映射估计，也不跨零点的边界维数变化。

<a id="z7"></a>

## Z7

**CLAIM。** 接收三个各自独立的负谱投影/有限簇范数连续充分门，**THM-COND**。

**HYP。** 逐条携带原稿完整前件。整段负谱必须位于同一个有限负带，或有界变换范数连续且谱一致避零；有限曲线结论只负责该被隔离谱簇。

**DEP-SOURCE。** 回读 <code>SJW:paper/appendices/H_prompt05_lambda_and_spectral_flow.tex:756–806</code>。

**PROOF。** 共同有限负带允许以同一 $f\in C_c(\mathbb R)$ 精确表示所有负投影；范数预解下的 $C_0$ 演算适用。第二条在有界变换的共同谱闭集上以一个连续函数表示 sign，并由一致零隙使 $E_-=(I-\operatorname{sign}F)/2$ 成立。第三条以共同曲线的预解积分得范数连续/解析；局部预解恒等式在紧曲线上提供所需统一界。

**CHECK。** Riesz 投影负号与预解规范 $(A-z)^{-1}$ 一致，曲线采用正向。第一条的共同下端不能删除：删除后 Z4 对角反例立即违反所要结论。零穿越时只能保持包住穿越簇的总投影，不能把它等同于该簇内负分支。

**OPEN-VALUE。** 接收足够条件；实际族是否满足任一门另验，不把范数预解本身升级为整负半轴范数连续。
