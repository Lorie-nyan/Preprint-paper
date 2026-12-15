# SB-audit_two：定量误差与秩预算

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b2-error-budget.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


范围为每个 Lambda>0、实数 0<lambda≤Lambda、N≥0、j≥1；不需要正的截断下界。采用 T4 的定义：

    h = max(0, ceil(log_4 Lambda))
    A = 2 pi e Lambda^2 + h + 2
    gamma = 1 + 1/sqrt(2)
    kappa = 1 + sqrt(2)
    D = 2 kappa^2 A
    m_N = ceil(2 pi e Lambda^2 2^N) + 2^N + h

| 量 | 已证界 | 来源 |
|---|---|---|
| 实数 abs(z)≤Z、m≥eZ 的 Taylor 误差 | abs(cos z-p_m(z))≤4^(-m) | §3，(11) |
| 多项式近似的秩 | rank R≤m_N≤A 2^N | §4 |
| 有限核 HS 误差 | ≤lambda(N+2)4^(-m_N)≤(N+2)4^(-2^N)≤2^(-N-1) | §5 |
| 真实 Euler 算子尾部 | tau_N=gamma 2^(-(N+1)/2) | audit_one T1 |
| 总算子误差 | eta_N=tau_N+2^(-N-1)≤kappa 2^(-(N+1)/2) | §5 |
| 全指标特征值界 | mu_j≤min(1,D/j) | §6 |
| 算子容差 eta>0 所需秩 | ≤A max(1,(kappa/eta)^2) | §7 的整数 N_eta |
| 集中算子平方误差 | norm(K-R^2)≤eta_N(2+eta_N) | §7 |
| 计数上界 | N_lambda(epsilon)≤D/epsilon；epsilon≥1 时为零 | §7 |
| 前 M 项特征值之和 | ≤D(1+ln M) | §7 |
| 强 q>1 类预算 | sum mu_j^q≤D^q(1+1/(q-1)) | §7 |

N+2 因子出现在有限核误差中，而不出现在秩中；它在秩转谱步骤之前被多项式精度吸收。HS 面积因子为 lambda。常数未作最优性主张。Euler 深度 N、Taylor 秩 m_N、谱指标 j 和物理截断 lambda 仅通过证明中的显式选取联系。

本次记录不包含谱计数下界、H2 系数、H3 轮廓、更细的 Lorentz 理想类分类或增长素数集估计。

