# 旧方向选择链的停止说明


## 原总残差商

原普通单位两模候选记 bλ，Rλ=||(Aλ−ρλ)bλ||。旧 DIR-POSITIVE-QUOTIENT 对原正分母 Dλ=θ₁⁺−ρλ 证明：沿任意无界的正分母参数集合，Dλ≤Kλ¹⁹e^(−4πλ²)，而 Rλ/Dλ→∞。因此改动固定多项式或对数幂的上界不改变此商的失效；不由此断言原候选方向不收敛。

DIR-GAP-OBSTRUCTION 在同一无界集合且 GAP1 与原方向收敛成立时给 Rλ/g₊→∞，排除以统一逆范数乘原总残差的该估计，不排除源特定逆作用。证明来源为 固定版本 direction-criteria.md，稳定条目 DIR-POSITIVE-QUOTIENT、DIR-GAP-OBSTRUCTION。

## 条件选择与完整正性出口


旧 L4 对预定近根源像 Jλ=Ψλ−Zλ、约束 Lλ、恢复矩阵 Gλ=LλJλ 写出：若 ran Ψλ⊂rad QW、||Zλ||≤δλ、||Gλ⁻¹||≤Kλ，且 ker Lλ 上 qλ≥−ηλ||·||²，并有

\[
K_\lambda\delta_\lambda\to0,\qquad
\eta_\lambda(1+\|J_\lambda\|K_\lambda)^2\to0,
\]

则对固定测试 f，用 f−JλGλ⁻¹Lλf 消去约束，完整根缺陷控制交叉项，极限给偶 Weil 非负；配 NX/GAP1 后得完整 Weil 正性。该证明不调用 KT-DIR 或强残差上界。完整 Schur 余块 Dλ(zλ)≥0 的特化还须 zλ⁻→0；自由负阈值没有该条件时不由这条推导覆盖。

准确证明、前提和例外保留在 [固定版本 L2–L7](https://github.com/Lorie-nyan/RH/blob/a7396fd6e5de7fe451e34c4b843916a690f7f3cd/nx-kt-dir/proofs/route-admissibility-and-metaplectic-bridge.md)。这里仅记录蕴含关系，不把所有 Schur 正块都称为 RH 的等价陈述。

## 保留成果的用途

SRB 完整正文承担残差和实际强作用证明；PL 承担固定双矩块的近零谱簇结果。WS 实际使用的计数与外场输入保留在 [依赖说明](dependencies.md)列出的源稿。其余旧报告、数值编号与接续任务不自动迁为另一套活动目录；逐文件决定由本次迁移清单记录。GAP2 的真实目标和通用终端条件见 GAP2。
