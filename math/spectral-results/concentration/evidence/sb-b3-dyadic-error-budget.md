# SB-audit_four：误差与参数预算

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b3-dyadic-error-budget.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


主证明及定量附录在使用前定义全部常数。记 alpha=lambda^2/2、c=alpha/ln2，固定 Lambda>0。正项级数 U_Lambda、V_Lambda 分别控制带符号通道取整和 Gram 修正；Gamma_Lambda 控制精确环带迹类余项。

| 估计 | 预算 | 范围 |
|---|---|---|
| 环带修正 | 核范数≤Gamma_Lambda | 0<lambda≤Lambda |
| 单频带迹 | abs(Tr T_k^2-alpha 2^k)≤ln2/pi | k≥0 |
| 单频带缺陷 | Tr(T_k^2-T_k^4)≤beta_0+beta_1 k | beta 见主稿 (15) |
| 取整重数 | abs(d_k-alpha 2^k)≤e_0^*+e_1^* k | 保留严格取整阈值 |
| 加权取整 / Gram | S_(3/2) 范数≤U、(1+sqrt2)V | 收敛正项级数 |
| 每个平方比较误差 | s_j(E_i)≤L_i j^(-16/15)，norm(E_i)_1≤16L_i | 附录 (A4) |
| 相对部分和 | abs(S_M(K)-S_M(Z^2)-L_lambda)≤K_* M^(-1/16) | M≥1；附录 (B4) |
| 远离原子的归一化计数 | ≤2^(-n)Q_(n+R)+sigma^(-15/16) sum L_i^(15/16) 2^(-n/16) | 距二进层>3sigma；n≥R |
| 相位计数特例 | 同上，R=0、sigma=min(1-2^-delta,2^(-(1-delta))-1/2)/4 | delta≤t≤1-delta |
| 指标模型补偿 | ≤2^(-k)[P_k+(alpha_Lambda/alpha_0)Q_k] | M 位于模型第 k 层；Q_k/(alpha_0 2^k)≤1/2 |
| 截断模型补偿 | ≤2^(-n)W_n | 所有 t∈[0,1)，包括零 |
| 实际截断能量比较 | ≤K_*(epsilon/a_*)^(1/16) | 附录 D.1 的显式最终阈值 |

计数绝对误差在给定截断上界时一致；相对误差和有限部收敛的一致性需要正下界 lambda_0。模型秩及阈值误差均为显式多项式乘二进衰减。b_lambda 由附录 (B5) 控制，未声称有初等闭式。

指数 1/16 是证明提供的非最优预算，并不确定真实过渡宽度。相位边距收缩时必须保留 sigma 依赖。精确二进计数还需要带符号分裂或精确重数信息，单靠迹类比较不足。所有阈值上均有精确恒等式 T=J+epsilon N；只有 J 的补偿一致穿过跳跃。

c ln M、c ln(1/epsilon) 使用自然对数；周期相位使用 log_2。Euler 深度、环带 k、多项式秩、谱指标 M、阈值 epsilon 分开记账。本预算不使用数值拟合、高次对角化、增长素数集或 Weil 型估计。

