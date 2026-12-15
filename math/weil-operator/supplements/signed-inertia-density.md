---
route: [A.4, A.5, C]
outcome: PROOF-EXTRACTION-WITH-NEGATIVE-DIRECTION-HOLD
formal_record: false
baseline_archive: NCG-RH-audit_twenty_seven.zip
comparison_commit: da86ba1b812b5fc770e22197dfd179e31b294cc0
stage: full-compression-and-certificate-intake
modules: [T-DENSITY]
audit_state: historical-stage-note-see-accepted-content
certificate_state: negative-direction-not-replayed
---

> 2026-10-25 整理说明：顶部阶段字段属于历史提取时点。后续准入裁定及更正见 [accepted-content.md](../../sources/audits/semilocal-extracts/accepted-content.md) 与 [corrections.md](../../sources/audits/semilocal-extracts/corrections.md)。2026-10-10 的新上下文代理审查并非本次记录新增复核。B7–B8/F2/F4/D4 等保留原条件；两固定 bump 的严格负方向缺少原证书 payload，不能因此称其负密度已证。

# 符号惯性密度：解析非零性、有限维扰动与严格负方向门

> D1–D3 是解析证明；D4 的严格负密度及具体两个 bump 结论保留负方向证据前件。D5 是范围接口。没有将原文有限数值表登记为本次记录 THM-CA，独立接收仍待第五阶段。

**DEP / 去重。** 使用[完整压缩 W1–W8](smooth-weil-compression.md#w1)，$A_n=\operatorname{Toep}_{n+1}(g_\psi)$，$E_n=R_n^*J_0R_n$，$M_n=A_n+E_n$，$H_n=B_n^*A_nB_n$，$n\geq2$。本稿是固定采样符号的惯性密度，不复写 `C-NEARZERO-EFFECTIVE THM` 的完整算子近零谱簇。标准 Szegő 定理作为外部输入，不作新增贡献。

**SOURCE。** FTA:5175–5383、7727–7738、8012–8017、8170–8188。[外部输入表](../../sources/audits/semilocal-extracts/baseline/compression-external-inputs.json)锁定实际回读范围；符号非零性的一步依赖整理见[更正 C08](../../sources/audits/semilocal-extracts/corrections.md#c08)。

<a id="d1"></a>

## D1 — CLAIM · THM：两矩余维二与极点秩二的惯性预算

**HYP。** W5/W6 的精确模型；惯性次序为 $(n_+,n_-,n_0)$。

**DEP / SOURCE。** FTA:5194–5251。

**PROOF。** 若 Hermitian 型 $A$ 在 $m$ 维空间上，$V$ 余维 $k$，最大正/负子空间与 $V$ 的交维数至少 $n_\sigma(A)-k$；任何 $V$ 内定号子空间也是整个空间的定号子空间。因此

$$
n_\sigma(A)-k\leq n_\sigma(A|_V)\leq n_\sigma(A),\quad\sigma\in\{+,-\}.
$$

记两个计数损失为 $d_+,d_-\in[0,k]$，nullity 差为 $-k+d_++d_-$，故其绝对值不超过 $k$。$B_n$ 满列秩使 $H_n$ 合同于 $A_n|_{V_n^0}$，所以

$$
n_\sigma(A_n)-2\leq n_\sigma(H_n)\leq n_\sigma(A_n),\qquad
|n_0(H_n)-n_0(A_n)|\leq2.
$$

$R_n$ 满行秩，$E_n$ 为 $J_0$ 的满射拉回；其 radical 是 $\ker R_n$，补空间上的惯性为 $(1,1)$，故 $\operatorname{In}(E_n)=(1,1,n-1)$。将 $E_n$ 写成一个正秩一型减去一个正秩一型：加正秩一项使 $n_+$ 增加 0 或 1、使 $n_-$ 减少 0 或 1；加负秩一项相反。合起来给

$$
|n_\sigma(M_n)-n_\sigma(A_n)|\leq1,\qquad
|n_0(M_n)-n_0(A_n)|\leq\operatorname{rank}E_n=2.
$$

最后 $B_n^*E_nB_n=0$ 在精确域成立。

**CHECK。** 极点条目的范数可随 $n$ 增长；惯性预算靠秩与正负方向数，未假定其范数一致有界。这里的 ± 1 比一般 rank 2 的 ± 2 更精确。

**OPEN / VALUE。** 有界维数扰动只影响 $O(1)$ 个符号计数，不能给有限谱间隙或保证每个有限块无零本征值。

<a id="d2"></a>

## D2 — CLAIM · THM：指数尾、非零实解析符号与零集测度零

**HYP。** W2 固定正实偶 bump，$0<\ell<L/4$；特别包括 $L/8,L/10$。

**DEP / SOURCE。** FTA:4563–4655、5268–5293、7727–7738；[W8](smooth-weil-compression.md#w8)；C08 明示非零性依赖的精简。

**PROOF。** W8 给 $k\geq1$ 时

$$
|\widehat g_\psi(k)|\leq r^k\left[L+\frac{\|\psi\|_1^2e^\ell}{1-e^{-2(L-2\ell)}}\right].
$$

实偶性给负 lag 同界，单独扩大常数以覆盖有限 $a_0^\infty$，得 $|\widehat g_\psi(k)|\leq C_\ell e^{-L|k|/2}$。任取 $0<a<L/2$，在 $|\operatorname{Im}z|\leq a$ 上 Fourier 级数 $\sum_k\widehat g_\psi(k)e^{ikz}$ 正常收敛，并定义 $|\operatorname{Im}z|<L/2$ 的周期全纯延拓；其圆周限制实解析。

非零性可以直接解析核出：W8 的正项级数给 $a_1^\infty<0$，W3 给有限位一阶系数 $-Lr<0$，所以

$$
\widehat g_\psi(1)=a_1^\infty-Lr<0.
$$

故 $g_\psi$ 不恒零，无需有限负方向作为此前件。非零全纯函数的零点孤立；圆周在全纯定义域内部且紧，若有无限圆周零点就有域内聚点，矛盾。于是圆周零集有限，特别测度为零。

**CHECK。** 原文用已认证负有限块证明非零；这里只展开原有一阶系数的立即推论，见 C08，不生成新的数值证书。一个负 Fourier 系数不保证函数有负值，因此不能在下一步偷得 $\rho_->0$。不声称条带边界收敛。普通 $C^\infty$ 本身不够推出零集测度零。

**OPEN / VALUE。** 实解析非零性及零集结论已脱离缺包门；符号严格负值仍待 D4。

<a id="d3"></a>

## D3 — CLAIM · THM：惯性比例的解析极限及三序列运输

**HYP。** D2 的固定符号；定义

$$
\rho_\pm(g_\psi)=\frac1{2\pi}\operatorname{meas}\{\theta\in[-\pi,\pi]:\ \pm g_\psi(\theta)>0\}.
$$

**DEP / SOURCE。** FTA:5253–5266、5295–5338；第一 Szegő eigenvalue-distribution 定理。原文引 Grenander–Szegő, *Toeplitz Forms and Their Applications* (1958)，本次记录直接核读的充分版本为 [Gray, *Toeplitz and Circulant Matrices: A Review*，§4.4，Theorem 4.2，(4.47) 和 Corollary 4.1](https://ee.stanford.edu/~gray/toeplitz.pdf)，印刷 pp.55–58（PDF pp.63–66）。D2 的绝对可和 Fourier 系数满足其 Wiener 条件。

**PROOF。** 上述外部定理对实 Wiener 符号及每个连续测试函数 $F$ 给

$$
\frac1{n+1}\operatorname{Tr}F(A_n)\longrightarrow\frac1{2\pi}\int_{-\pi}^\pi F(g_\psi(\theta))d\theta.
$$

特征值都处在 $[\min g_\psi,\max g_\psi]$：W7 的二次型积分及 $\int|\sum c_je^{-ij\theta}|^2d\theta/(2\pi)=\|c\|^2$ 给该 Rayleigh 界。为应用不连续符号指示函数，取 $f^-_\varepsilon$：$x\leq-\varepsilon$ 时为 1，$[-\varepsilon,0]$ 上线性降为 0，其后为 0；$f^+_\varepsilon$：$x\leq0$ 时为 1，$[0,\varepsilon]$ 上线性降为 0，其后为 0。则

$$
f^-_\varepsilon\leq\mathbf1_{(-\infty,0)}\leq f^+_\varepsilon.
$$

先用连续测试极限，再令 $\varepsilon\downarrow0$；D2 的零集测度零使两个极限都等于 $\rho_-$。对正号同样处理。因 $\rho_++\rho_-=1$，零本征值占比趋零。D1 的常数计数差及 $(n+1)/(n-1)\to1$ 给

$$
\frac{\operatorname{In}(A_n)}{n+1}\to(\rho_+,\rho_-,0),\qquad
\frac{\operatorname{In}(H_n)}{n-1}\to(\rho_+,\rho_-,0),\qquad
\frac{\operatorname{In}(M_n)}{n+1}\to(\rho_+,\rho_-,0).
$$

也可对 $H_n$ 的符号 $q_bg_\psi$ 直接应用定理；W7 的 $q_b>0$ 保持所有符号集合。

**CHECK。** 极限本身解析成立，$\rho_-$ 此时只知非负。$M_n$ 有无界的极点条目，未对它直接施加有界 Toeplitz 分布定理，而是用 D1 运输计数。零比例不意味着全部有限块可逆。普通 $H_n$ 本征值分布不等于 $(H_n,G_n)$ 的本征值分布；此处只运输惯性。

**OPEN / VALUE。** 没有负密度的数值、显式线性下界或“所有 $n\geq n_*$”的有效起点。

<a id="d4"></a>

## D4 — CLAIM · THM-COND：一个严格有限负方向到开放负弧及严格正的负惯性密度

**HYP。** 同一固定 bump/model 的某个 $n_0\geq2$ 有严格证明 $u\ne0$ 且 $u^*H_{n_0}u<0$。可由实际完整证书的负谱区间取得该前件；原文表格或浮点负值不满足它。

**DEP / SOURCE。** FTA:5340–5380；W5–W7，D1–D3；[证书稿 F4](compression-certificates.md#f4)。

**PROOF。** 令 $c=B_{n_0}u\ne0$，$p_c(\theta)=\sum_{j=0}^{n_0}c_je^{-ij\theta}$。W7 精确系数给

$$
0>u^*H_{n_0}u=c^*A_{n_0}c=\frac1{2\pi}\int_{-\pi}^\pi g_\psi(\theta)|p_c(\theta)|^2d\theta.
$$

若 $g_\psi\geq0$ 处处，该积分不可能负，故有 $\theta_0$ 使 $g_\psi(\theta_0)<0$。连续性给某 $\delta>0$ 和正测度开放弧 $U$，其上 $g_\psi\leq-\delta$，因而 $\rho_-\geq\operatorname{meas}(U)/(2\pi)>0$。D3 的三个负计数比都趋该正数，所以三序列负惯性线性增长；只减余维二或加本极点型不使其变成一致有界。

具体原文所选前件是 $\ell=L/8$ 的 $n_0=8$、$\ell=L/10$ 的 $n_0=12$；[接入表](../../sources/audits/semilocal-extracts/baseline/compression-certificate-intake.json)显示两项承重证据均未取得，故两项模型的 $\rho_->0$ 断言保持条件。这里没有同时断言 $\rho_+>0$。

**CHECK。** 负方向必须属于完整本原 $H_{n_0}$，不能使用孤立有限位块或普通局部正核的另一二次型。原文的 $p_c(e^{i\theta})$ 写法因固定实偶符号可用 $\theta\mapsto-\theta$ 与这里等价。本证明不提供实际 $U,\delta$ 的认证端点。

**OPEN / VALUE。** 条件链已证明；两项具体模型的 $\rho_->0$ 尚无本次记录 THM-CA 接收。若未来前件以 THM-CA 成立，其依赖沿本链保留。

<a id="d5"></a>

## D5 — CLAIM · PLAN：最小证据依赖与比较范围

**HYP。** 引用结论时连同其实际前件和证明类型。

**DEP / SOURCE。** FTA:5361–5380、8012–8017、8170–8188；[更正 C08](../../sources/audits/semilocal-extracts/corrections.md#c08)与[阶段报告](../../sources/audits/semilocal-extracts/compression-report.md)。

**PROOF / 范围论证。** 完整依赖可分成两条：W8 的指数尾和负一阶系数 $\Rightarrow$ D2 的实解析非零/零集门 $\Rightarrow$ 标准 Szegő 输入加 D1 $\Rightarrow$ D3 的比例极限；实际严格有限负方向 $\Rightarrow$ D4 的开放负弧 $\Rightarrow$ 同一极限的负密度严格为正。第二条不因第一条完成而自动满足。整个十二案谱表要 F4 的 12/12 接收；密度严格正性只需每个固定 bump 的一个确证负方向。

**CHECK。** 没有补造 $\rho_-$ 的小数值或所有大 $n$ 的起点。裸几何正定 Gram 与完整两位型的差别只在明确系数映射下比较，正例同坐标失败不排除任意正合同。添加其他素数贡献、改变 bump/范数/系数映射都要求重新核对象。

**OPEN / VALUE。** 没有推出全局 Weil 反例、全半局部算子识别、真实基态或 RH 的证明/否证。`UNVER-C-PROLATE-REALIZATION OPEN`、`A-STAR-SIMPLE-INF OPEN` 等正式状态不变；第五阶段独立对抗复核尚未开展。
