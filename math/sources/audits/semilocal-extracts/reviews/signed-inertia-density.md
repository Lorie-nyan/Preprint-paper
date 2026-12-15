---
route: [A.4, A.5, C]
outcome: INDEPENDENT-ADVERSARIAL-REVIEW-WITH-NEGATIVE-DIRECTION-HOLD
formal_record: false
reviewer: user-authorized-independent-subagent
audit_date: 2026-10-10
reviewed_anchors: [D1, D2, D3, D4, D5]
concrete_strict_negative_densities_accepted: 0
---

# 符号惯性密度的独立对抗复核

本稿由用户授权的新审阅上下文子代理独立回读原证、推导并裁定范围；不是外部人类 peer review，不变更 audit_twenty_seven 或 GitHub。原证为 `work/paper-reading/finite-type-trace-anomalies.tex`，已核其 SHA-256 为 `62e33fd7e4750f05366f7f0e64cc9ba59b3a1316bb2a2225ec68f359d4d28bff`，来源见[记录](../source-record.md)与[逐锚点清单](../baseline/compression-claims.json)。已读[更正 C01–C08](../corrections.md)、[阶段五计划](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/archive/papers/semilocal-jacobi-weil-and-finite-type-trace-anomalies.zip)、[外部输入](../baseline/compression-external-inputs.json)和[缺证台账](../baseline/compression-certificate-intake.json)。本次核的是比例极限与条件负密度的逻辑分界，不补未知的数值输入。

总裁定：D1–D3 为 `accepted-proof`，D4 为 `accepted-conditional`，D5 为 `retained-plan`。C08 的依赖整理有效：原有一阶负 Fourier 系数解除非零性门，标准分布定理给三序列惯性比例；实际严格有限负方向仍是 $\rho_->0$ 的必要证据前件。历史 108 项自检不作为独立审阅；新增[精确逻辑反例与代数检查](../checks/compression-review-algebra.py)仅支持本次推导，未计算任何 FTA 本征值或实际符号值。

<a id="d1"></a>

## D1 — accepted-proof · THM

**CLAIM。** 接受余维二限制的正负计数及 nullity 预算、极点型惯性 $(1,1,n-1)$ 和 $M_n$ 的更强正负 ±1 预算。

**HYP。** $n\geq2$，W5/W6 的两矩核与满列秩本原基；惯性排序始终为正、负、零。

**DEP-SOURCE。** 实际回读 FTA:5194–5251；W5 的 $\mu>0$、满行秩和精确消极点已经独立审阅。

**PROOF。** 最大正子空间 $U_+$ 与余维 $k$ 的 $V$ 满足 $\dim(U_+\cap V)\geq n_+(A)-k$；负子空间同理。限制中的定号子空间仍是整个空间中的定号子空间，得双边计数。若正、负损失为 $d_\pm\in[0,k]$，限制的 nullity 与原 nullity 差为 $-k+d_++d_-$，在 $[-k,k]$ 内。$B_n$ 满列秩使其矩阵型合同于限制型。$R_n$ 满射到 $\mathbb C^2$，拉回 $J_0$ 的 radical 正是 $\ker R_n$；补空间上一正一负，故极点型惯性如述。把极点型拆为正秩一减正秩一，每次定号秩一更新只可改变对应计数一个；组合得每个正负计数相对原 $A_n$ 至多差 1。rank 不等式给 nullity 差至多 2。

**CHECK。** 这里是有限维定号子空间和秩推理，不需要 $\|E_n\|$ 一致有界。極点条目可以指数增长，而计数影响仍有界。普通 $H_n$ 谱值不与限制在继承范数中的谱值相同，但惯性在可逆合同下确实相同。两个 nullity 预算不能误解为每个有限块都可逆。

**OPEN-VALUE。** 无承重缺口。该预算只运输符号计数，不给有限谱间隙、谱值分布或完整算子紧性。

<a id="d2"></a>

## D2 — accepted-proof · THM

**CLAIM。** 接受指数 Fourier 衰减、非零实解析性、有限圆周零集和零集测度零；接受 C08 对原证依赖的减轻。

**HYP。** 同一标准正实偶 bump，固定 $0<\ell<L/4$，包含 $L/8,L/10$。不能把正实 bump 的级数直接搬到任意复 bump。

**DEP-SOURCE。** 实际回读 FTA:4563–4655、5268–5293、7727–7738，并读 C08。原文在 FTA:5286–5290 消费已认证负有限块来证非零，本提取稿改用同一原文已有的非零 lag 公式；这是已披露的局部推论，不是数值证书。

**PROOF。** W8 对 $k\geq1$ 给

$$
|\widehat g_\psi(k)|\leq e^{-Lk/2}\left[L+\frac{\|\psi\|_1^2e^\ell}{1-e^{-2(L-2\ell)}}\right].
$$

由实偶性得到负 lag 同界。取尾常数与有限 $|a_0^\infty|$ 的最大值，记为 $C_{\rm exp,\ell}$；因此对所有整数 $k$ 有 $|\widehat g(k)|\leq C_{\rm exp,\ell}e^{-L|k|/2}$。任意 $a<L/2$ 上，$|e^{ikz}|\leq e^{a|k|}$，几何 majorant 使 Fourier 级数在闭子条带正常收敛，定义开条带内全纯周期延拓。又 $a_1^\infty<0$ 与 $-Lr<0$ 直接给 $\widehat g(1)<0$，所以延拓不恒零。若圆周零点无限，紧性给域内聚点，违背非零全纯函数的孤立零点性质；故零集有限。

**CHECK。** 本复核用 $C_{\rm exp,\ell}$ 消歧：它是可按上式选取的 Fourier 界常数，不是 B1 的归一化 $C_\ell=(\ell I_0)^{-1/2}$，不能代入后者的数值。这个记号澄清不改变证明类型。只有 $C^\infty$ 不足以排除正测度零集；条带边界 $|\operatorname{Im}z|=L/2$ 也未获结论。

**OPEN-VALUE。** 非零性与零集门解析成立，没有缺包前件。负系数不保证函数负值：独立反例 $g(\theta)=2-\cos\theta$ 满足 $\widehat g(1)=-1/2$，却 $g\geq1$。因此本项绝不提供 $\rho_->0$。

<a id="d3"></a>

## D3 — accepted-proof · THM

**CLAIM。** 接受三序列的惯性比例极限 $(\rho_+,\rho_-,0)$；不接受任何具体严格正的负密度。

**HYP。** D2 的实 Wiener 符号；其零集测度零。$A_n$ 的尺寸是 $n+1$，$H_n$ 的尺寸是 $n-1$。

**DEP-SOURCE。** 实际回读 FTA:5253–5266、5295–5338。另直接核读 [Gray 作者 PDF §4.4 Theorem 4.2 (4.47)、Corollary 4.1](https://ee.stanford.edu/~gray/toeplitz.pdf)，印刷 pp.55–58、PDF pp.63–66：连续测试版本要求实 Wiener 符号，分布函数在相应 level set 测度零时可以取极限。未把未回读的 Grenander–Szegő 原书版当作本次独立外部证据。

**PROOF。** D2 的指数系数保证绝对可和，满足所核外部定理。对 $p_c(\theta)=\sum c_je^{-ij\theta}$，$c^*A_nc=(2\pi)^{-1}\int g|p_c|^2$，而 $(2\pi)^{-1}\int|p_c|^2=\|c\|^2$，故全部谱值在 $[\min g,\max g]$ 内。用在 $[-\varepsilon,0]$ 下降的连续下逼近和在 $[0,\varepsilon]$ 下降的连续上逼近夹住负号指示函数；先取矩阵极限，再令 $\varepsilon\downarrow0$，由零 level set 测度零得到 $\rho_-$。正号同理，两个比例之和为 1，剩余 nullity 比例趋零。D1 的 $O(1)$ 计数差，以及 $(n+1)/(n-1)\to1$，把极限运输到 $H_n,M_n$。

**CHECK。** 上逼近在 $x=0$ 的值为 1，并不妨碍夹逼，因为推前测度在零点没有原子。不能直接对带指数增长极点的 $M_n$ 使用有界 Toeplitz 分布定理；本证明只用 D1 运输计数。若直接对 $H_n$ 应用定理，其符号是 $q_bg$，$q_b>0$ 恰保证同一符号密度。普通 $H_n$ 的谱值分布仍不是继承广义谱分布。

**OPEN-VALUE。** 比例极限可无条件接收，数值未知的 $\rho_-$ 只知非负。零比例不表示所有有限块可逆；没有得到有效的起点或机器认证的负弧。

<a id="d4"></a>

## D4 — accepted-conditional · THM-COND

**CLAIM。** 接受一个实际严格本原有限负方向到开放负弧、$\rho_->0$ 和三序列负惯性正线性密度的条件蕴含。

**HYP。** 同一固定 bump/model，某个 $n_0\geq2$ 有已严格证明的 $u\ne0$、$u^*H_{n_0}u<0$。原文打印的负区间、浮点负值、局部有限位的负方向均不足。

**DEP-SOURCE。** 实际回读 FTA:5340–5380；W5–W7、D1–D3 的解析步骤已独立审阅。FTA:5340–5342 所用具体前件为 $L/8$ 的 $n_0=8$、$L/10$ 的 $n_0=12$，对应[接入台账](../baseline/compression-certificate-intake.json)均缺承重证据。

**PROOF。** 由满列秩 $B_{n_0}$，$c=B_{n_0}u\ne0$。W7 的精确 Toeplitz 恒等式给 $u^*H_{n_0}u=(2\pi)^{-1}\int g|p_c|^2<0$。若连续函数 $g$ 处处非负，非负权积分绝不为负，故存在实际负点。该点的连续性邻域内可取 $\delta>0$ 及开放弧 $U$ 使 $g\leq-\delta$，所以 $\rho_-\geq\operatorname{meas}(U)/(2\pi)>0$。D3 三个比例趋此正数，等价于三个负计数各为 $\rho_-$ 乘尺寸加 $o(\text{尺寸})$；D1 的有限维操作无法消除该密度。

**CHECK。** 原文以 $p_c(e^{i\theta})$ 书写，本提取采用 $e^{-ij\theta}$；固定实偶 $g$ 下以 $\theta\mapsto-\theta$ 换元严格等价，相位未漏。D2 的负 Fourier 系数仅证明非零，$2-\cos\theta$ 已否定“负系数直接给负点”的捷径。也未从此证明 $\rho_+>0$。

**OPEN-VALUE。** 条件证明成立。当前两个指定模型的严格负密度仍未获得本次记录接收；一旦实际负方向以 THM-CA 成立，该依赖须随本链保留。证明不提供已认证的 $U,\delta$ 端点或可计算的大 $n$ 起点。

<a id="d5"></a>

## D5 — retained-plan · PLAN

**CLAIM。** 保留最小证据依赖和比较范围为接口；两条证明链必须分列。

**HYP。** 引用任何结论时携带同一模型、Gram、系数映射与实际证明类型。

**DEP-SOURCE。** 实际回读 FTA:5361–5380、8012–8017、8170–8188，以及 C08。原证末尾依赖图将数值负方向接在整体密度结论前，本次记录解析减依赖仅影响非零性和比例，不影响严格负密度门。

**PROOF。** 接收链是 W8 指数尾及一阶非零系数 $\Rightarrow$ D2 有限零集 $\Rightarrow$ 标准 Wiener 分布输入及 D1 $\Rightarrow$ D3 的三比例极限。另需实际严格有限负方向 $\Rightarrow$ D4 的真实负点/开放负弧 $\Rightarrow$ 同一极限的 $\rho_->0$。对每个固定 bump，第二链只需要一个确证负方向；要接收原完整有限表则另需 F4 的 12/12 case 和 2/2 bump。新增精确代数复算不能满足这些分析/谱证据前件。

**CHECK。** 正定有限型之间总可正合同，故同坐标失败不能否定任意几何系数映射。添加其他素数、改变 bump 或范数会改变符号，必须重新核对象。比例极限不保证每个有限块无零，不给完整算子的谱识别，也不等于原全局 Weil 正性问题的否证。

**OPEN-VALUE。** 接口准确，保留 PLAN。未证明/否证 RH；`UNVER-C-PROLATE-REALIZATION OPEN`、`A-STAR-SIMPLE-INF OPEN` 等正式状态保持。没有暗补任何未知输入。
