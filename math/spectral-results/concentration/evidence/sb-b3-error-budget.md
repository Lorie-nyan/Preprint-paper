# SB-audit_three：误差、截断与参数预算

> **版本说明：** 中文整理稿，原文见 [整理前固定提交](https://github.com/Lorie-nyan/RH/blob/a1f3c4d8bb4d15481194596a4d30c47eeaf1b6cb/route-c/sb/evidence/sb-b3-error-budget.md)。历史状态、任务与发布记录按所属编号解释；当前状态见 [连续主稿](../main.md)。原校验和指向原版本，本稿不冒称原字节。


完全采用证明稿的定义。对上界 Lambda>0，置 a=Lambda^2/2、H=a+39/(2 pi)、gamma=1+1/sqrt(2)、kappa=1+sqrt(2)、h=max(0,ceil(log_4 Lambda))、A=2 pi e Lambda^2+h+2、D=2 kappa^2 A。

    G = sqrt(a+H)+1/4
    Bplus  = 2a+H+4 gamma sqrt(D/2)+gamma^2/2
    Bminus = a log_2(A)+H+G+4 kappa sqrt(D A)+kappa^2 A
    B = max(Bplus,Bminus)

| 量 | 严格界或选取 | 范围 |
|---|---|---|
| norm(T-C)≤e0 的有限能量扰动 | abs(E_M(T)-E_M(C))≤4 e0 sqrt(D M)+M e0^2 | 紧 T；M≥1 |
| 有限 HS 平方比较 | ≤delta_N[2 sqrt(a(N+1)+H)+delta_N]≤G | delta_N=2^(-N-1) |
| 上界 Euler 深度 | ceil(log_2 M)；M 2^(-N-1)≤1/2 | 整数 M≥1 |
| 下界近似深度 | floor(log_2(M/A))；rank≤M，M 2^(-N-1)<A | M≥A |
| 小指标下界情况 | c_lambda ln M≤a log_2 A≤Bminus | 1≤M<A |
| 谱指标能量 | abs(S_M-c_lambda ln M)≤B | M≥1；0<lambda≤Lambda |
| H2 收敛速率 | ≤B/ln M | M≥2 |

对 0<lambda0≤lambda≤Lambda，置 a0=lambda0^2/2、ell=max(1,ceil((2B+1)/a0))、L=2^ell、d=1/(L-1)、Q=B+(a/ln2) max(ln D,(ell+1)ln2)。常数不求最优，d 可能很小；其定义不要求浮点计算 L。

| 量 | 严格界 | 范围 |
|---|---|---|
| 真实特征值 | d/j≤mu_j≤min(1,D/j) | j≥1 |
| 严格阈值计数 | max(0,ceil(d/epsilon)-1)≤N(epsilon)≤D/epsilon | epsilon>0 |
| 双侧计数 | d/(2epsilon)≤N(epsilon)≤D/epsilon | 0<epsilon≤d/2 |
| 阈值能量误差 | abs(T(epsilon)-c_lambda ln(1/epsilon))≤Q | 0<epsilon≤1 |
| 计数对数平均在除以 Y 之前的误差 | ≤Q+D | Y>0 |
| 单侧迹幂误差 | abs(Tr(K^(1+s))-c_lambda/s)≤Q | s>0 |
| 相对阈值矩阵夹逼 | nu_N((1+theta)sqrt(epsilon))≤N(epsilon)≤nu_N((1-theta)sqrt(epsilon)) | 0<theta<1；N 如 (22) |
| 所需矩阵秩 | ≤A max(1,kappa^2/(theta^2 epsilon)) | 同上 |

有界谱有限部不等于收敛有限部。本次记录尚未估计收缩阈值窗口内的计数及其跨尺度极限，未给逐点相对 o(1) 余项或周期轮廓。

