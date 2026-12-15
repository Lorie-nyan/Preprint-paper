# 闭实现、规范边界与原有限截断

本专题保留 O1、O3 的对象类结果、阿基米德规范边界参数、O4 原有限截断结论及一个明确的代理反例。完整证明在 `proofs/`；原复核记录在 `reviews/`，其审阅日期和源版本不被迁移替换。

## 已保留结果

| 对象与结果 | 唯一证明 | 范围 |
|---|---|---|
| 阿基米德微分/序列字典、公共核、极小/最大域和模 4 扇区 | [O1](proofs/o1-archimedean-sequence-dictionary.md) | 全空间亏指数与偶扇区数据分开使用 |
| 调制链与统一链平均 | [O2 平均](proofs/o2-modulated-chain-averaging.md)、[O3 统一平均](proofs/o3-unified-chain-averaging.md) | 一般对象类假设不表示真实算术链已满足输入 |
| 边界数据、可数谱线与临界情形 | [边界数据](proofs/o3-lc-boundary-data.md)、[可数谱线](proofs/o3-countable-line-averaging.md)、[可数边界](proofs/o3-countable-line-boundary-data.md)、[临界情形](proofs/o3-critical-case.md) | 保留完整条件与指定延拓的区别 |
| 阿基米德两链规范参数 | [规范边界参数](proofs/o3-canonical-boundary-parameter.md) | 对全部 $\sigma>0,\lambda>0$，显式指定 $T_{sa}(\sigma)=T_{[b_\sigma]}$ 的规范坐标为 $(2\sigma+1)\pi/4\bmod\pi$；这是已证结论 |
| 原次数截断不收敛与子列极限 | [O4](proofs/o4-archimedean-finite-sections.md) | 原序列与改变边界的截断不同；规范参数由前一项供给 |
| 半局部模图硬截断的域障碍 | [单素数](proofs/o3-semilocal-truncation-vector.md)、[有限素数集](proofs/o3-finite-p-truncation-obstruction.md) | 不推广为所有自伴延拓不存在 |
| 正系数代理族的相位反例 | [自然相位障碍](proofs/o2-natural-phase-obstruction.md) | 代理族不是实际 Gamma×Euler 权，不能据此宣布真实链 LP |

## 仍未完成的实际问题

实际 $\mathcal P=\{2\},\sigma=1/2$ 的原极小算子问题仍开放。设 $\rho_0=\sqrt2/3$，$S=D_2+D_2^*$，$x_n=P_{[n+1,\infty)}Se_n$，$B_n=P_{[n+1,\infty)}SP_{[n+1,\infty)}$，则固定真实参数下需要的有符号预解预算是

\[
\mathscr H_n(\rho_0)=\langle x_n,(I-\rho_0B_n)^{-1}x_n\rangle,\qquad
|\mathscr H_n(\rho_0)-\mathscr H_{n+1}(\rho_0)|\le C_H(n+1)^{-1/2}.
\]

所需 $C_H,n_0$ 及实际缺陷系统的全尾乘积/能量控制尚未取得。平方根幅度界不自动判定极限圆；逐阶绝对预算的失败也不反证单个实参数的完整有符号和。这里保留准确问题，不继续展开旧 O2 编号计划，不把它指定为新的 GAP2 方法。

旧实际调查、有限数值数组和多轮常数展开由[固定来源](https://github.com/Lorie-nyan/RH/tree/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c)追溯。它们没有被重新宣称为已完成的算术输入；不再整包保留为当前研究前置材料。

## 现行状态校准

O4 旧稿中“猜想 6.2”相关条件，由已证明的 O3 规范边界参数定理及其推论 D 供给；涉及该输入的推论按这一既有证明使用。对 $\sigma\ne1/2$，该 $T_{sa}(\sigma)$ 仍是既有提议选择，不附加 CM22 的特征性结论。一般有限素数 O3、真实 O2/N2 的开放状态不随之改变。状态调整只吸收已有后续定理，不产生新证明或独立复核。
