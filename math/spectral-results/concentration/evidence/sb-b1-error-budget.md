# SB-audit_one：定量误差预算

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b1-error-budget.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


采用证明稿中的精确对象。N 为 Euler 深度，j 为谱指标，m 为局部测试频率，lambda 为物理截断参数；只在证明明确指定时联系这些指标。置 gamma=1+2^(-1/2)、b=3/(2 pi)、tau_N=gamma 2^(-(N+1)/2)。

| 量 | 已证预算 | 范围 |
|---|---|---|
| C 与 Euler 截断之差 | tau_N | lambda>0，整数 N≥0 |
| 范数容差 eta>0 对应的 N | max(0,ceil(2 log_2(gamma/eta))-1) | 显式整数，不使用网格 |
| K 与截断平方之差 | tau_N(2+tau_N) | 不假设交换 |
| 作用于 phi 的分布尾部 | [2^(-r(N+1))/((2 pi)^r(1-2^(-r)))] integral v^(-r) abs(partial_u^r phi) | r≥1；内部光滑紧支撑 |
| 非零 t 的 I_lambda(t) | min(lambda^2,b/abs(t)) | 实 t；另有 I_lambda(0)=lambda^2 |
| HS 平方减 lambda^2(N+1)/2 | lambda_1^2/2+13b | 对 N 和 0<lambda≤lambda_1 一致 |
| Euler 有限部尾项 | b(3N+37/4)2^(-N) | lambda>0 |
| 局部 Fourier 系数减 M_phi/2 | (B_phi/2)(3m+7)2^(-m) | m≥0；B_phi=(2 pi)^(-1) integral v^(-1) abs(partial_u phi) |
| 真实特征值 mu_j | min(1,[lambda^2(log_2 j+3)+39/pi+gamma^2]/j) | j≥1；可固定 lambda 上界 |

HS 余项依次来自振荡对角项 b/2、Euler 交叉项 6b、修正项平方 lambda_1^2/2+b/2、修正交叉项 6b，总和为 lambda_1^2/2+13b。三个非常数级数尾项为 b2^(-N-2)、3b(N+2)2^(-N)、3b2^(-N)。

谱估计采用 N=ceil(log_2 j) 和奇异值极小极大原理，仍有对数损失，本次记录尚未给出弱迹类证明。Euler 有限部不能直接作为 H2 的常数。若要在正紧 lambda 区间上一致见证局部不可积，可取支撑于 (lambda_0/4,lambda_0/2)^2 的非负光滑 phi，并使其独立于 lambda。

本次记录未给增长素数集、增长试探维数、Weil 残差或低谱块相对响应的预算。

