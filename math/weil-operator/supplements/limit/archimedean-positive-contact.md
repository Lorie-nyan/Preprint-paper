---
rev: 24
route: A
area: limit
records: [A-ARCH-CONTACT-POSITIVE-CA, BLOCKED-A-POINTWISE-POSITIVITY-NX, A-ARCH-CONTACT-POSITIVE-NUM, RULE-NX-FIRST-ATTACK, A-STAR-SIMPLE-INF]
supersedes: []
outcome: ADVANCE
summary: 纯阿基米德完整算子在严格正性窗口内发生宇称接触；`A-ARCH-CONTACT-POSITIVE-CA` 给出无穷维尾界证书，点态正性障碍由证书承载，热保正框架及复核原件按断言归档。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：空原子 s*=lambda^2∈(2.100,2.102) 的严格接触证书；接触谱底 0.00104≤theta*<0.00106 及全窗口 H_a≥I/5000；主 Arb 实现与实空间 Ritz／Young–Schur 独立实现的参数、无限尾与输出说明 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 纯阿基米德成员的正谱底接触证书与热保正框架归档

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 24，其中的状态标注与此不同时以此为准）
>
> - `A-ARCH-CONTACT-POSITIVE-CA` `THM-CA`
> - `BLOCKED-A-POINTWISE-POSITIVITY-NX` `WARN`
> - `A-ARCH-CONTACT-POSITIVE-NUM` `NUM`；角色由 `A-ARCH-CONTACT-POSITIVE-CA` 接替
> - `RULE-NX-FIRST-ATTACK` `WARN`
> - `A-STAR-SIMPLE-INF` `OPEN`

## 1. 对象、结论与辖域

设 $s=\lambda^{2}=e^{2a}$，$I_a=(-a,a)$。原子族取空，完整算子记为 $H_a$：它仍包含阿基米德项与全部极点项，
$$H_a=H_a^\circ+\frac12\lvert P_a\rangle\langle P_a\rvert-\frac12\lvert N_a\rangle\langle N_a\rvert,\qquad P_a(x)=2\cosh(x/2),\quad N_a(x)=2\sinh(x/2).$$
这里 $H_a^\circ$ 是零延拓后压缩的 Fourier 乘子 $\Theta_\infty(t)=\operatorname{Re}\psi(1/4+it/2)-\log\pi$ 的闭型实现，Fourier 变换酉归一化。$\epsilon_1(s)$、$\epsilon_2(s)$ 分别是偶、奇扇区谱底，不是完整算子的前两枚特征值。该成员属于 $\mathcal B_a$；$s>2$ 时它与真素数族不同。

**结论（`A-ARCH-CONTACT-POSITIVE-CA` `THM-CA`）。** 存在
$$s_*\in(21/10,1051/500)=(2.100,2.102),\qquad \epsilon_1(s_*)=\epsilon_2(s_*)=\theta_*,\qquad \frac{13}{12500}\le\theta_*<\frac{53}{50000}.$$
也就是 $0.00104\le\theta_*<0.00106$。且对一切 $1<s\le1051/500$，
$$H_a\succeq\frac1{5000}I.$$
所以一个包含接触点且仍严格正的窗口确实存在，谱底至少有两个独立本征向量。证书不判定括号内根的个数，不判定这个根是首次接触，不认证 $2.101121$ 的外推坐标或失正性距离 $1.6\times10^{-3}$。

`A-ARCH-CONTACT-POSITIVE-NUM` `NUM` 保留 Galerkin 接触位置、截断收敛与失正性位置的精细读数；它在正性接触障碍中的角色由本证书承接。真素数族的 `A-STAR-SIMPLE-INF` `OPEN`、`CCM25-GAP1` `OPEN` 与热保正 P4（`UNVER-HEAT-POSITIVITY` `OPEN`）均未由此结清。

## 2. 从端点证书到真实接触

**相容性与单调性。** 纯阿基米德型在紧支撑函数上不含参数；改变 $a$ 只改变允许的支撑区间。零延拓保持宇称、$L^2$ 范数与型值，且形式定义域的隶属只取决于 $\int\log(2+|t|)|\widehat f(t)|^2dt<\infty$。这就是 `A-SECTOR-MONOTONE` `THM` 的相容性证明在空原子族上的应用。极小极大给出两个扇区谱底都随 $s$ 非增。

**连续性。** `A-FINITE-WEIGHT-ODD-PREFERRED` `THM` 的证明（`route-a/legacy/attempts/limit/heat-positivity-framework.md` §7.2）给出总权有限族的扇区连续性，空原子族是其中一例。直接看：伸缩把两个区间的宇称空间等距对应，乘子差由 $\sup_t|t\Theta_\infty'(t)|<\infty$ 控制为 $C|\log(a/b)|$，极点核在紧参数区间的伸缩差趋于零。双向使用 Rayleigh 原理即得连续性；这里不把只陈述真素数族的 `A-SECTOR-CONTINUOUS` `THM` 无说明地换族。由 `A-SECTOR-STRUCTURE` `THM`，扇区算子是趋于无穷的对角算子加有界自伴扰动及有界秩一项，故紧预解、谱底取到。

主证书验证以下有理端点界：

| $s$ | 偶谱底 | 奇谱底 |
|---|---|---|
| $21/10$ | $\epsilon_1<53/50000=0.00106$ | $\epsilon_2\ge3/2000=0.0015$ |
| $1051/500$ | $\epsilon_1\ge13/12500=0.00104$ | $1/5000\le\epsilon_2<259/250000=0.001036$ |

故 $\epsilon_2-\epsilon_1$ 在左端大于 $0.00044$，在右端小于 $-0.000004$。连续性与介值定理给 $s_*$。对括号内任意接触点，由偶谱底的单调性得到所列 $\theta_*$ 包络。由右端的两个下界及单调性，$1<s\le1051/500$ 上整个算子的谱底至少为 $1/5000$。这一步覆盖连续参数与无穷维算子，不需要逐参数网格或有限截断单性的上行桥。

## 3. 端点不等式怎样认证

### 3.1 主实现

脚本 `route-a/legacy/attempts/limit/archimedean-positive-contact--cert.py` 使用 python-flint 0.9.0 的 Arb 球算术，128 bits，$N=320$，显式复元模式 $N<m\le M=16000$，分块长度 1000。$s$ 由有理数 $21/10$、$1051/500$ 构造，传入 `lam2_exact`；`atoms_lc=[]`，不使用浮点素数成员判定。

标量矩阵元来自已定标的 `A-SECTOR-STRUCTURE` `THM`（`route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py`）：指数级数带几何尾球，digamma 与 trigamma 为 Arb 包络。上下界完整保留极点项。

- **上界**：在 Fourier 宇称空间选择中点矩阵的浮点本征向量，把每个浮点数视为精确二进有理数，在 Arb 中计算 $v^*H_av/(v^*v)$；范数分母严格正，Rayleigh 原理给真谱底上界。浮点本征分解只选择试探向量。
- **奇复元下界所需常数**：按 `A-CORNER-NORM` `THM`，对 $k\le300$ 的每行计算到 $k'\le6000$，补尾部积分界，并对 $k>300$ 用解析行界。两端逐行认证 $\|\mathsf T\|<63/40=1.575$。没有把参考引擎的默认常数当作定理。
- **下界**：按 `A-BLOCK-LOWER-BOUND` `THM` 的定理 4′，以 $\kappa=63/40$（奇）或 $0$（偶）压低去极点复元块；保留秩一极点，以 Sherman–Morrison 精确计算 Schur 补。逐个验证复元分母在所证正下界以上，奇侧还验证 $1-q/2>0$，其中 $q=\langle v_2,(D_0-\mu)^{-1}v_2\rangle$。
- **无穷尾**：$m>M$ 使用同一定理引理 5 的 $\mathcal J^{\rm far}$、秩一尾界及标量余量 $\bar r,\varepsilon_w,\varepsilon_q$，得到 $\bar G\preceq G'(\mu)$。本地实现把浮点选择极值改为对 Arb 上端点的精确取最大值；复元最小值直接由 $\Theta_\infty(\omega_{N+1})-\kappa-\mu$ 给出，并逐项验证。
- **正定性**：浮点特征向量矩阵只选择精确实矩阵 $V$；Arb 逐行认证 $\|V^TV-I\|_\infty<1$，故 $V$ 可逆。再验证 $V^T\bar GV$ 的每个 Gershgorin 区间严格为正，故 $\bar G\succ0$，负惯性为零，从而真谱底 $\ge\mu$。所有决定证书成功与否的比较都用整个球，未将球端点转成 float 后决定符号。

输出见 `route-a/legacy/attempts/limit/archimedean-positive-contact--cert.out.txt`。下界分别用于左端奇、右端偶、右端奇，合同正定余量约为 $1.69948\times10^{-4}$、$5.85438\times10^{-6}$、$1.19221\times10^{-4}$；这些显示值仅作诊断，验收条件是球的严格比较。

### 3.2 独立实现与复跑

独立实现给出同一括号内的正接触，包络为 $0.001\le\theta_*<0.001058$。它不承担主实现中更紧的 $0.00104$ 下界或整个 $1<s\le2.102$ 的统一型下界。

| 参数与扇区 | 独立严格界 | 方法 |
|---|---|---|
| $s=21/10$ 偶 | $\epsilon_1<529/500000$ | 偶多项式 degree 10 的 Rayleigh 商 |
| $s=21/10$ 奇 | $\epsilon_2\ge3/2500$ | Young 分裂 Schur 下界 |
| $s=1051/500$ 偶 | $\epsilon_1\ge1/1000$ | Young 分裂 Schur 下界 |
| $s=1051/500$ 奇 | $\epsilon_2<111/200000$ | 奇多项式 degree 11 的 Rayleigh 商 |

**实空间上界。** `route-a/legacy/attempts/limit/archimedean-positive-contact--poly-ritz.py` 自行装配 `A-G-REPRESENTATION` `THM` 的实空间恒等式，不调用 Fourier 引擎。对 $v_p(x)=(x/a)^p$，零延拓导数为 $p t^{p-1}dt+(-1)^p\delta_{-1}-\delta_1$（$t=x/a$），内部、端点与混合项全部保留；同宇称的端点项为 $2g(0)-2(-1)^p g(2a)$。多项式系数用 SymPy 有理数精确计算；$g(u)=\sum_{k\ge0}e^{-b_ku}/b_k^2$（$b_k=2k+1/2$）的矩算至 $K=80$，以 Hurwitz zeta 包住余和及未完全 gamma 的指数误差。具体地，$r$ 阶矩的余和介于 $T_r(1-\delta_r)$ 和 $T_r$，其中 $T_r=r!\,2^{-r-3}\zeta(r+3,K+1/4)$、$\delta_r=(r+1)e^{-b_KL}(b_KL)^r/r!<1$，脚本验证 $b_KL\ge r$。极点配对用带几何尾界的正 Taylor 级数。精确 Legendre 变换改善条件数，浮点运算只挑试探系数；最终用 Arb 320 bits 计算含范数分母的 Rayleigh 商，验证分母严格正。

**独立下界。** `route-a/legacy/attempts/limit/archimedean-positive-contact--young-schur.py` 用 Arb 160 bits，$N=128$、$M=16000$，另行认证奇边角常数 $t=2$（$K_0=8$、$K'=1000$）。将极点向量分为 $v_1+v_2$，奇侧使用
$$-\frac12|\langle v,u\rangle|^2\ge-\frac{1+\eta}{2}|\langle v_1,u_1\rangle|^2-\frac{1+\eta^{-1}}2\|v_2\|^2\|u_2\|^2,$$
其中 $\eta=10^{-3}$；偶侧使用系数 $(1-\eta)/2$ 与 $-(\eta^{-1}-1)\|v_2\|^2/2$ 的对应下界，$\eta=10^{-7}$。由此在 Schur 补之前处理极点，与主实现的精确秩一方式不同。逐模式累加复元，远尾沿 `A-BLOCK-LOWER-BOUND` `THM` 的秩一加标量界，自写区间 LDL 消元验证每个主元严格正。LDL 主元不当作特征值下界。这个下界实现共享已定标的 Fourier 标量矩阵元；其独立性在极点估计、块装配、尾界计算和正定验证，不声称标量公式也独立。

输出分别为 `route-a/legacy/attempts/limit/archimedean-positive-contact--poly-ritz.out.txt` 与 `route-a/legacy/attempts/limit/archimedean-positive-contact--young-schur.out.txt`。端点次序由独立上下界交叉分离；接触处正性由右端偶谱底下界和单调性推出，未使用右端奇谱底正性的额外估计。主证书与独立证书均不依赖拟合或截断趋向。

以语料根目录为工作目录：

```bash
OPENBLAS_NUM_THREADS=2 python3 route-a/legacy/attempts/limit/archimedean-positive-contact--cert.py
```

提高精度的核对命令为同一脚本加 `--precision 192`，输出见 `route-a/legacy/attempts/limit/archimedean-positive-contact--precision.out.txt`。独立实现复跑：

```bash
OPENBLAS_NUM_THREADS=2 python3 route-a/legacy/attempts/limit/archimedean-positive-contact--poly-ritz.py 6
OPENBLAS_NUM_THREADS=2 python3 route-a/legacy/attempts/limit/archimedean-positive-contact--young-schur.py
```

独立上界依赖 SymPy 1.14.0、NumPy 2.5.3、python-flint 0.9.0；主实现依赖 NumPy 与 python-flint；下界独立实现的计算只用 python-flint，加载共用标量引擎仍需 NumPy。脚本只向标准输出打印，不改语料。

## 4. 对障碍与历史研究规则的影响

`BLOCKED-A-POINTWISE-POSITIVITY-NX` `WARN` 的反例依据是本证书：在 $1<s\le1051/500$ 上型严格正，且其中有宇称接触。因此，对 $\mathcal B_a$ 的成员也适用、以逐点正性或包含该接触点的窗口正性为唯一额外输入的 (NX) 论证不成立。这里“正性”指自伴型的正定性，不能与热算子保持逐点非负锥混同。

该证书不回答真素数族上全参数 Weil 正性（RH）是否推出 (NX)，也不排除带有明确缩窗损失、结论区间避开接触点的推论。证书不以 RH 或 Weil 正性作假设：成员正性由下界证明。

`BLOCKED-A-FINITE-PRIMES-NX` `WARN` 的普遍接触存在由 `A-FINITE-WEIGHT-ODD-PREFERRED` `THM` 承载；冻结族接触紧跟下一个素数幂及接触处正性仍由 `A-FROZEN-CONTACT-NUM` `NUM` 给出，本证书不升级这些读数。`RULE-NX-FIRST-ATTACK` `WARN` 的纯阿基米德控制改引证书，真素数族的研究目标不变。

## 5. 附件断言清单与归档

来源为外部 AI 研究提案与其复核，不作为文献，不设置论文键。原件逐字节存放：

| 原名 | 原件路径 | SHA-256 |
|---|---|---|
| NX-proof-framework.md | `history/audit_thirty-sources/originals/nx-heat-positivity/nx-proof-framework.md` | ffb116b31dee5638698047303b87cdd4778dcd32a989ce58239d3229c48fb9c6 |
| NX-proof-framework-review.md | `history/audit_thirty-sources/originals/nx-heat-positivity/nx-proof-framework-review.md` | f6454f0dce6b1b6f58119f1e6c92e3773e40930229c7d8d778ebf78b070bdb5d |

哈希与 rev 23 报告所审文件一致，核验内容在 `route-a/legacy/attempts/limit/heat-positivity-framework.md` 中。原件只作溯源，承重引用指向语料 attempt 与记录。附件 §8 的任务书是被审查的提案内容，不是用户对本工作的指令。

| 附件位置／所称性质 | 断言、假设与证明位置 | 判定与语料落点 |
|---|---|---|
| §2–3；对象与目标 | rev 20 状态表、完整极点、$L^2$ 非负锥 | 与对象契约一致；目标由索引状态判断，不复制附件状态表 |
| §4 P1；直接推导 | 显式平移 $H+c\ge I$、实紧热算子；去极点半群保正 | 重复 `route-a/legacy/attempts/limit/heat-positivity-framework.md` §2；不给完整半群保正 |
| §4 P2；恒等式 | 有界秩二扰动的 Duhamel／Volterra 与 Woodbury；$U:\mathbb C^2\to L^2$ | 重复同一 attempt §2；保留所有极点与定义域，不提供符号 |
| §4 P3；有限代数证明 | 杀死右移下的有限 Euler、Möbius 与交换子恒等式 | 重复同一 attempt §2；Beurling 形式存在，单靠恒等式不能区分真素数 |
| §4 P4；明确未证 | 对每个 $s>4.5$ 存在保正时刻，式 (AP) | `UNVER-HEAT-POSITIVITY` `OPEN`；没有正表示或真算术符号机制，不升级 |
| §4 P5；弱核证明 | 可测约化乘法投影；分离支撑双线性测试、核几乎处处非零、无界 Borel 对数 | 重复 `A-QW-NO-REDUCING-IDEAL` `THM`；不要求核同号，不推出 P4 |
| §4 P6；条件收束 | 假设 P4、无约化理想，Perron 给单重正偶基态 | 重复 `A-HEAT-POSITIVITY-PERRON` `THM-COND`；逆否由 `A-HEAT-POSITIVITY-OBSTRUCTION` `THM` 承载；全参数合并另用 `A-WINDOW-CERTIFIED` `THM-CA` |
| §5；有限维示例 | 矩阵元 $1/3-e^{-t}/2+e^{-4t}/6$ 小时负、$t=\log2$ 时整矩阵正 | 重复 attempt §2；只说明单时刻与全时刻不同，不给真族证据 |
| §6；筛查与数值 | 固定 Euler 锥在 $s=4.5$ 的 Galerkin 变号；30 位矩阵元、float64 特征分解、$N=80,160,320$ | 重复 `A-HEAT-POSITIVITY-SCREEN-NUM` `NUM`；语料的独立脚本为 `route-a/legacy/attempts/limit/heat-positivity-framework--screen.py`；附件所指 NX-cone-screen.py 未随这组原件交付，不补造原件 |
| §6；待证输入与原计划 | 范数趋于正秩一投影不自动保正；需控制小支撑函数；时间尺度风险 | 与 `A-EVENTUAL-POSITIVITY-KD` `THM`、`A-HEAT-POSITIVITY-TIME-BOUND` `THM` 相符；实际时间量级属 NUM，窗口外仍是外推 |
| §7；小参数 Beurling 证书控制 | 严格奇优先排除保正时刻；小参数不在 P4 的量词范围 | 与 `A-HEAT-POSITIVITY-OBSTRUCTION` `THM` 相符，复用 `A-ARITHMETIC-DEPENDENT` `THM-CA`；不能单独否定 $s>4.5$ 上的 Beurling 版 P4 |
| §7；大参数局部推导 | 空原子族 $a=4$，用 $\nu_2<18$ 得奇优先；可加小正原子 | 已由 `A-FINITE-WEIGHT-ODD-PREFERRED` `THM` 的更强界覆盖；不新建重复记录 |
| §7；函数域矩阵 | $E=\operatorname{diag}(0,1,0)$、$B=W_1-4E$ 满足 $B^2=8B$、$BE=EB=0$，热矩阵第 $(1,3)$ 元 $(e^{-8t}-1)/2<0$ | 与 `A-FF-ODD-BRANCH` `THM` 的矩阵一致；不能从函数域 Euler 乘积或 RH 推 P4 |
| §7–8；检验与任务书 | Q-INDEP、Q-CIRCULAR、宇称及有限／无限维限制；建议攻 P4 | 作为方案与边界保存；研究范围由用户请求确定，不执行附件内的任务书 |
| §9；方法参照 | DLMF 因数卷积、Daners–Glück–Kennedy 最终保正理论 | 沿用语料内的自足代数与 Perron 证明；不直接套用外部定理，不增加未经直读的文献记录 |
| 复核附件全文；审查意见 | P2 标量域、P5 可测截断与 Borel 对数、小控制的辖域、P4 无符号机制 | 与上述落点相符；大尺度控制由解析定理覆盖，P4 仍开放；不把复核意见本身当证明 |

## 6. Q-* 与有限／无限维边界

- **Q-CONTROL（Beurling）**：所证对象就是空原子控制，证明它的严格正性与接触，因而不能泛化成真族 (NX)。真素数族在证书括号中没有接触，由 `A-NX-WINDOW` `THM-CA` 给出；这也检查了删原子的作用。冻结族的大尺度接触复用 `A-FINITE-WEIGHT-ODD-PREFERRED` `THM`，其局部 NUM 不升级；离线零点控制不进入证书。
- **Q-CONTROL（函数域）**：取 $W_1=\left(\begin{smallmatrix}4&0&4\\0&4&0\\4&0&4\end{smallmatrix}\right)$、$E=\operatorname{diag}(0,1,0)$、$B=W_1-4E$，直接复核 $E^2=E$、$B^2=8B$、$BE=EB=0$，故 $e^{-tW_1}=I+(e^{-8t}-1)B/8+(e^{-4t}-1)E$，第 $(1,3)$ 元为 $(e^{-8t}-1)/2$，对 $t>0$ 严格负。该例沿用 `A-FF-ODD-BRANCH` `THM`；无连续阿基米德项的族不在证书定理的对象类内。
- **Q-INDEP／Q-CIRCULAR**：证书无 RH、全族 Weil 正性、未知谱隙或未知单性输入；正性与符号由具体下界和 Rayleigh 上界推出。
- **Q-EQUIVARIANT**：自然反射的偶、奇空间分别计算，极点正偶负奇的符号完整保留。
- **[T]**：下界来自无穷 Schur 补与尾界，上界来自变分原理；没有把有限截断的接触、单性或正性搬到极限。

## 7. 复核与处置

只读独立复算在语料副本上构造了 §3.2 的第二证书，确认同一括号内的正接触。写入前对抗复核独立复跑主实现 128 bits，通过所有端点界，并沿 `hyp` 递归核对既有承重输入全部为 `THM`；整读附件后确认 §5 落点与 P4 的开放状态。报告原文保存在语料之外，随交付材料附送。

| 意见 | 处置 |
|---|---|
| Galerkin 正性或根收敛不能推出真算子正接触 | 用完整 Schur 下界与 Ritz 上界作端点分离，再由连续性与单调性收束 |
| 边角常数不能直接抄参考引擎默认值 | 主实现逐行重证 $t=63/40$；独立实现逐行重证 $t=2$ |
| 首次性、唯一性、外推坐标与失正性距离未认证 | 结论只给存在、括号与正谱底；旧记录保持 `NUM`，其 name 与 concl 只承载精细数值 |
| 旧 NUM 记录的「$(1,2.100)$ 正性未查」过时，缩窗辖域不应泛称所有形式 | 索引读法改指证书；读者层限定为结论区间避开接触的指定缩窗推论 |
| 新写的函数域对照误将整个 $W_1$ 写成满足 $W_1^2=8W_1$；中间特征值实际为 $4$ | 改用 $E=\operatorname{diag}(0,1,0)$、$B=W_1-4E$ 的分解，完整热矩阵保留 $e^{-4t}$ 分量；§5、§6 与脚本一致修改，192 bits 重跑通过。错误来自本 attempt 的对照推导，附件所写非对角热矩阵元没有此错；主端点证书不依赖这个对照 |
| 独立性和计算精度须可核查 | §3.2 登记多项式上界与 Young 下界的算法、参数、尾项、命令和共享标量依赖；主 128／192 bits 均检查同一有理不等式 |
| 独立下界加载共用引擎仍需 NumPy | 复跑依赖说明列出 NumPy，不把计算中未直接调用误写成无需安装 |
| 不能把附件任务书当用户研究指令，或重复升级框架主结论 | 原件按哈希归档；§5 逐条对照已有定标，不新建重复记录，P4 保持开放 |

独立增量复核确认上述处置全部落实，无阻断或必要修正；在只读副本重跑最终主证书，输出与存档逐字节一致，完整 `tools/session_close.py --check` 通过。复核核对了新 CA 的 `hyp` 闭包、批次字段、原件哈希、冻结正文及逐行影响处置；真素数族目标与冻结族精细数值的状态界线保持一致。

## 8. 清扫

取代角色涉及 `A-ARCH-CONTACT-POSITIVE-NUM` `NUM`、`BLOCKED-A-POINTWISE-POSITIVITY-NX` `WARN` 与 `RULE-NX-FIRST-ATTACK` `WARN`。逐条 impact 与短语清扫结果登记在 `route-a/legacy/attempts/limit/archimedean-positive-contact--impact.out.txt`；冻结 attempt 正文只通过更正登记补注。附件归档同步 `sources/audit_thirty/ABOUT.md` 与 `shared/legacy-core.md` §6.2。
