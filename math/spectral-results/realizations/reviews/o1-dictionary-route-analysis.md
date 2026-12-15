# O1 候选路线与范围核查：阿基米德序列模型与 W_sa 的偶扇区字典

本报告由主线程在起草证明之前写成，是候选机制的比较与范围核查，不是独立复核。读取对象：audit_twenty_seven 包内 04-ROUTE-C.md §C.0–§C.3、§C.6–§C.8，UNVER-C-PROLATE-REALIZATION、CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、CCM24-ALG-N、CCM24-ALG、CCM24-P2.4、CCM24-T3.1、CCM24-P2.1、C-ARCH-JACOBI、C-JACOBI-RESPONSE 的记录与承载横幅，shared/legacy/attempts/extension-flow.md §3、shared/legacy/attempts/prolate-restriction.md §2，CM22 出版版 PDF 的文本抽取（与语料台账所据抽取逐字节同源）与 CCM24 arXiv v2 TeX 源；Library 的主计划 O1、替代路线库 §7、J3 证明及其完整与增量复核、处置、进度台账。

## 1. 验收范围的核读

UNVER-C-PROLATE-REALIZATION 的 concl 把原缺口拆为三个可判定子问题；(ii) 要求在 P=∅、σ=1/2 时「在公共核上把它与 CM22-T1.6 的 W_sa 经 CCM24 的酉变换对应起来」，并指明这一情形的亏指数与延拓见 CM22-L1.1、CM22-T1.6、S-HERMITE-DEFICIENCY。主计划 O1 的交付边界：补齐 C 路线缺少的接口；分清公共稠密域与延拓的算子核；不把全空间 (4,4) 赋给一个子扇区；不重证已校准的全空间结果。

已覆盖的输入（不重证）：
- CCM24-ALG-N THM：W_λ = −S² + 4πλ²(N_H+1/2) − 1/4，并判定 CCM24-ALG 的 N 是偶扇区分次（N_H = 2N）。
- S-HERMITE-DEFICIENCY THM：四条 n mod 4 Hermite 链是 Fourier 本征空间，每条链亏指数 (1,1)；与 F 交换的自伴延拓构成 U(1)⁴，W_sa 是其中由 P_λ、P̂_λ 唯一挑出者。
- C-ARCH-JACOBI THM：a_n² = (n+1)(n+σ)。
- CCM24-T3.1 THM：Hardy–Titchmarsh 酉变换，h_{2n} ↦ (−1)^n 𝒫_n，S ↦ s，W_λ ↦ −s² + 2πλ²(4N+1) − 1/4。
- CM22-L1.1、CM22-L1.3、CM22-T1.6 THM：(4,4)；截断相容；W_sa 的定义 (17)–(19)、自伴性、与 F、P_λ、P̂_λ 的交换与唯一性。

尚未被这些成果覆盖、而 (ii) 需要的接口：
1. C 路线的序列模型用的是实正交归一多项式 p_m（首项为正）与实 Jacobi 矩阵 J，而 CCM24 的 𝒫_m 与 S 的 Hermite 基矩阵带虚数相位；语料里没有一条记录把 C 路线的形式矩阵 (−J²+ρ²N+c) 与 CM22 的微分算子在一组具体基下逐元等同，也没有写出相位。
2. 没有记录在序列侧区分「c_00 的闭包」与「W_sa 的偶部」，更没有在序列侧写出 W_sa 偶部的定义域或边界条件。
3. S-HERMITE-DEFICIENCY (c) 只说 W_sa 是 U(1)⁴ 中的一点，没有说是哪一点。

## 2. 机制比较

| 机制 | 关键引理 | 输入 | 域条件、参数依赖 | 损失 | 退出条件 |
|---|---|---|---|---|---|
| M1 显式酉字典＋公共核 | V e_m = i^m h_{2m}；S V e_m = V J e_m；W_λ V = V W 于 c_00 | CCM24-ALG-N、Hermite 梯算子关系（母函数两行）、C-ARCH-JACOBI、CLASSIC-HermiteOscillator | c_00 ↔ span{h_{2m}} ⊂ S(R)；对一切 λ>0 | 只给极小闭包 | 若相位无法使矩阵逐元相等则失败；数值上可一眼判定 |
| M2 边界型／延拓参数经 CM22 的 Lagrange 子空间 | Dom(W_sa) = Dom(W_min) ∔ span{β±, β̂±}（CM22 定理 1.6(ii) 的证明句与引理 1.5）；偶部取 β_+ = 1_I、β̂_+ = F1_I；拉回得 Dom(T_sa) = Dom(T_0) ∔ span{b, Γb} | CM22 (6)–(10)、(17)(18)、引理 1.3、定理 1.6(i)(iii)、偶扇区亏指数 (2,2) | 需直接核 β_+、β̂_+ 满足 (17)(18)，并证二者模 Dom(W_min^+) 线性无关（Ω 配对的两个显式值） | von Neumann 参数 θ_r 不算出；CM22 (12)–(14) 的显式边界泛函不用 | 若 Ω(α_+, β_+) 算出为零则无关性论证失败，须改用 (13) 的 L_{α+} |
| M3 图范数核逼近 | c_00 + span{b^{(0)}, b^{(1)}} 是 T_sa 的核 | M2 的结论 | 同 M2 | 不给 Dom(T_0) 的逐项渐近刻画 | 依附 M2 |
| M4 亏向量的 von Neumann 参数化 | 每条链的亏向量是 (P_j(±i))_j（CLASSIC-JacobiDeficiency 判据）；θ_r 由 b^{(r)} 分解得到 | 链的正交多项式在 z=±i 的值 | 需 Σ_j P_j(±i) i^{2j+r} h_{4j+r} 在 ±λ 与 ∞ 处的边界行为 | 逐点渐近非本次记录所需 | 只在需要 θ_r 的数值时启动 |
| M5 Weyl 圆／ODE 的 Liouville 形式 | S-CONST-WSA 路线 (i) | CM22 半直线算子 | 在 ODE 侧工作后再转回 | 对 O1 不必要 | — |

选择：M1 作定理 A、B；M2 作定理 C、推论 D；M3 作推论。M4、M5 记录为备选，不用。

## 3. 两个需要事先核清的细节

1. **相位。** S = −i(x∂_x+1/2) 的 Hermite 基矩阵是纯虚的（x∂_x+1/2 实反对称），而 C 路线的 J 实对称；相位 i^m 使 V*SV = J。CCM24-T3.1(ii) 的「(−1)^n 𝒫_n」中的 𝒫_n 由 (basicpols) 给出，其首项系数为 i^n 2^n/√((2n)!)，即 𝒫_n = i^n p_n（p_n 实、首项为正）；因此 𝒱 h_{2n} = (−i)^n p_n，𝒱 V e_n = p_n。这一步把 CCM24 的酉字典与 C 路线的实多项式基严格接上。
2. **边界条件 (18) 的对象。** (18) 是偶部 ξ^+ 在 ±∞ 的条件；β̂_+ = sin(2πλy)/(πy) 使 (18) 的表达式恒为零（与 CM22 推论 1.7(ii) 偶本征函数在 ∞ 的首项 ∝ sin(2πλx)/x 一致）。β_+ = 1_I 使 (17) 与 (18) 平凡成立，W_max β_+ = (2πλ)²x²1_I（引理 1.3 的 f≡1 情形，或直接按分布计算：(λ²−x²)δ_{±λ} = 0）。

## 4. 不扩张的边界

本次记录不处理 (i)（一般 P 的亏指数）与 (iii)（原截断）。(iii) 的对象经本次记录变得具体：T_sa 的定义域 (9) 与 Wronskian 条件 (10)；S-FINITESECTION-FLOW NUM 所示的截断相位漂移因此可以精确提问，但本次记录不回答。
