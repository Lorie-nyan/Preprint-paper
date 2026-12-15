# SB-audit_five：量词、窗口误差及非有效边界

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b3-jump-error-budget.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


物理参数 lambda、排序谱指标 j、二进层 n、阈值 epsilon 始终区分。Q_k、L_i(Lambda) 完全沿用 audit_four 附录 (A4)、(C1) 的显式收敛上界，不使用新的谱拟合。

对 Lambda>0、0<eta<1/15，置：

    s_n=2^(-n), w_n=2^(-eta n), n_eta=max(1,ceil(2/eta)),
    e_n=2^(-n) Q_(n+1)
       +4^(15/16) [sum_(i=0)^2 L_i^(15/16)] 2^[-n(1-15 eta)/16].

除另有说明外，以下估计对 0<lambda≤Lambda 一致，且 n≥n_eta。

| 量 | 已证界或结论 |
|---|---|
| 窗口上方计数 | abs(s_n N(s_n(1+w_n))-alpha)≤e_n |
| 窗口下方计数 | abs(s_n N(s_n(1-w_n))-2alpha)≤e_n |
| 精确中心分解 | abs(r_n-alpha-U_n)≤e_n |
| 实际谱簇质量 | abs(U_n+theta_n+V_n-alpha)≤2e_n |
| [s_n,s_(n-1)] 上全阈值误差 | ≤6 max(e_n,e_(n-1))+2 max(abs(alpha-theta_n),abs(alpha-theta_(n-1)))；n≥n_eta+1 |
| 所有小阈值上的障碍 | 对任意被主体轮廓强制的延拓，limsup error≥(1/2)limsup abs(alpha-theta_n) |
| 非共振障碍 | 可数共振集外每个 lambda 均至少为 alpha/2=lambda^2/4 |
| 固定层在 (0,Lambda] 中的共振截断 | 至多 floor(D_Lambda 2^n) 个不同截断 |
| [lambda0,Lambda] 中强 H3 成立的截断 | 至多 1+floor(ln(Lambda/lambda0)/ln sqrt(2)) 个 |

U_n、V_n、theta_n 分别计数 s_n<mu≤s_n(1+w_n)、s_n(1-w_n)<mu<s_n、mu=s_n，再乘 s_n。eta=1/30 时，e_n=O_Lambda((n+1)^2 2^(-n)+2^(-n/32))。这只说明该分辨率下外部计数可控，未断言真实谱簇宽度等于 s_n w_n。

严格截断单调性和交叉参数唯一性是精确的定性结论。本次记录未证明导数下界、二进中心的一致谱隙、显式共振参数表或固定截断处的重数界。下障碍中的适应谱隙阈值来自紧性的存在性选取，并非数值证书。

在 [lambda0,Lambda] 上，中心阈值能量推论的误差至多为 e_n 加 audit_four 附录 (D3)–(D4) 在 epsilon=s_n 的实际截断能量误差。U_n 仍是未知的中心上方实际质量。只有精确相等质量的饱和本身一致时，上述预算才推出一致全阈值收敛；没有暗中加入这一假设。

