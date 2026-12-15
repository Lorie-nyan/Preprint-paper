---
rev: 10
route: A
area: zeros
records: [A-EXPLICIT-FORMULA-REP, A-LAMBDA-LAWS-NUM, A-MOMENT-ZERO-SUMS, A-MOMENT-ZERO-SUMS-GENERAL, A-UNIFORM-GAP, A-ZERO-SAMPLING-NUM, UNVER-ARB-ROUNDING, UNVER-LIT-EXPLICIT-FORMULA, UNVER-ZERO-SIDE-CONTROL]
supersedes: []
outcome: ADVANCE
summary: 零点侧接口：在显式公式之下 $QW_\lambda(u,v)=\sum_\rho\frac12[\hat u(\gamma_\rho)\hat v(-\gamma_\rho)+\hat v(\gamma_\rho)\hat u(-\gamma_\rho)]$，极点、阿基米德、素数三块与 `A-LEVY-DIRICHLET` 逐项对应（`A-EXPLICIT-FORMULA-REP`，前提 `UNVER-WEIL-EXPLICIT-FORMULA`）；$m_1$、$m_2$、$m_3$ 的零点和（`A-MOMENT-ZERO-SUMS`，一般形式 `A-MOMENT-ZERO-SUMS-GENERAL`）；零点采样与 $\lambda$ 律的数值（`A-ZERO-SAMPLING-NUM`、`A-LAMBDA-LAWS-NUM`）；对一切 $\lambda$ 的最小陈述 `A-UNIFORM-GAP`；零点侧没有控制对象（`UNVER-ZERO-SIDE-CONTROL`：显式公式表示在控制对象上不适用而非为假）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：EF衰减类的完整Weil零点和字典；BV/log端点Fourier尾界与显式τK；m1/m2/m3的零点和及m3合法域；真实零点表、数值矩占比和三链复核。新稿第9节只保留接口边界。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 历史记录（阶段 4–5）：与 D2 的接口——$QW_\lambda$ 的显式公式（零点和）表示、$h$ 与矩 $m_1,m_2,m_3$ 的零点和、扇区矩阵作为零点采样向量的框架算子、$\lambda$-一致性的最小陈述；三名互不可见复核者对第 8–10 轮 `THM-CA` 链的复核（`theorem_seventy_four` 结清）

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-EXPLICIT-FORMULA-REP` `THM`
> - `A-LAMBDA-LAWS-NUM` `NUM`
> - `A-MOMENT-ZERO-SUMS` `THM`
> - `A-MOMENT-ZERO-SUMS-GENERAL` `CONJ`
> - `A-UNIFORM-GAP` `OPEN`
> - `A-ZERO-SAMPLING-NUM` `NUM`
> - `UNVER-ARB-ROUNDING` `CLOSED`，由 `A-ARB-ROUNDING-ROBUST` 结清
> - `UNVER-LIT-EXPLICIT-FORMULA` `RETIRED` → `UNVER-WEIL-EXPLICIT-FORMULA`、`UNVER-ROSSER-NT-BOUND`
> - `UNVER-ZERO-SIDE-CONTROL` `OPEN`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `CCM25-L5.4` `THM`（正文标作 `THM-COND`）
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §0.5 (c) 与 CLAIM C1、C2：「定理 1 无条件」指不用 RH。定理 1 所用的显式公式（本文件引 Barner、Weil、Iwaniec–Kowalski 定理 5.12）与引理 3 的显式 $N(T)$ 上界都在语料内另有证明：前者是 `A-EXPLICIT-FORMULA-PROOF` `THM`（结清 `UNVER-WEIL-EXPLICIT-FORMULA`；§2.2 的围道论证是它的骨架），后者是 `A-ZERO-COUNT-UPPER` `THM`（只进入数值尾界 $\tau_K$ 的常数；结清 `UNVER-ROSSER-NT-BOUND`）。所以 `A-EXPLICIT-FORMULA-REP` 与经它的 `A-MOMENT-ZERO-SUMS` 都是 `THM`。不用显式公式的部分（三块对应、引理 2 的变换界）见两条记录的 note。
> - §0 主结果 2 与 §2.3 推论 4 的陈述：推论 4 的第一式应为 $\langle f_n,\mathsf M^{-}f_m\rangle=\sum_\rho s_n(\gamma_\rho)s_m(\gamma_\rho)$：$\hat f_n=is_n$ 且 $s_n$ 是奇函数，故 $\hat f_n(-\gamma)\hat f_m(\gamma)=s_n(\gamma)s_m(\gamma)$（推论 4 证明的末行与 §0 主结果 2 写的就是这个）；写成 $\sum_\rho s_n(\gamma_\rho)s_m(-\gamma_\rho)$ 差一个符号。偶扇区的 $t_m$ 是偶函数，两种写法相同。两式对线外零点同样成立（没有复共轭）。§4.3 的数值用的是 $2\sum_ks_n(\gamma_k)s_m(\gamma_k)$，与素数侧闭式一致到 $2\times10^{-11}$（例：$\lambda^{2}=2.0$ 时 $\mathsf M^{-}_{11}=+0.152352$）。「$\mathsf M^{\mp}$ 是零点采样向量的框架算子」只在线上零点的读法下成立：线外零点给出的项不是 $|s(\gamma)\rangle\langle s(\gamma)|$ 型的半正定秩一项。
> - §3.3 的显示式与其后括注（极点项）：(EF) 用于 $g=N\star N^{*}$ 时，极点项是 $\hat g(\tfrac i2)+\hat g(-\tfrac i2)=\Pi(N,N)=-\tfrac12m_0^{2}$（$\langle N,E_\pm\rangle=\pm\tfrac12m_0$），零点和 $=QW_\lambda(N,N)=m_1+\Pi(N,N)=m_1-\tfrac12m_0^{2}$。所以显示式右端第一项应为 $-\tfrac12m_0^{2}$，括注中的「零点和 $=m_1-\Pi(N,N)$」应为 $m_1+\Pi(N,N)$。定理 6(a) 的 $m_1=\tfrac12m_0^{2}+\sum_\rho\hat N(\gamma_\rho)\hat N(-\gamma_\rho)$ 与表 4.1 不受影响。数值：前 $10^{5}$ 个零点的和与 $m_1-\tfrac12m_0^{2}$ 之差在四个 $\lambda^{2}$ 上都在尾界之内，与 $m_1+\tfrac12m_0^{2}$ 之差则是尾界的 $6.5$ 到 $96$ 倍（`route-a/legacy/attempts/zeros/explicit-formula-interface--tail-recheck.out.txt` 的 [4] 段）。
> - §2.1 引理 3（$\bar N$ 的出处与 $\tau_K$ 的数值）：按引理 3 的公式，$\tau_K=1.45\times10^{-3}$、$2.70\times10^{-4}$、$4.41\times10^{-5}$（$K=10^{3},10^{4},10^{5}$），不是正文的 $2.6\times10^{-3}$、$4.8\times10^{-4}$、$7.8\times10^{-5}$（约大 $1.8$ 倍）；同一行的近似式 $\frac1\pi\frac{\log(T/(2\pi))+1}{T}$ 与 `route-a/legacy/attempts/zeros/explicit-formula--explicit.py` 中的 `tau_tail` 都给出正确值。$\bar N$ 不应记作「Rosser 1941 的显式上界」：它的出处未经直读核验（据 `UNVER-ROSSER-NT-BOUND` 所记的转述，常数 $4.35$ 属 Backlund 1918，Rosser 1941 的常数更小），在语料内以该缺口为前提。$2\le t\le\gamma_{10^{5}}$ 一段 $N(t)\le\bar N(t)$ 已对零点表核过（余量 $\ge4.47$，`NUM`）。复算：`route-a/legacy/attempts/zeros/explicit-formula-interface--tail-recheck.py`。
> - §0 主结果 4、§2.1 注 2.1 与 §4.1 表 4.1 末列（尾界）：$v=N$ 的全变差是 $V(N)=\lvert N(a)\rvert+\lvert N(-a)\rvert+\int_I\lvert N'\rvert=4N(a)$（$N'=\cosh\frac x2>0$），不是注 2.1 与 `route-a/legacy/attempts/zeros/explicit-formula--explicit.py` 所用的 $2N(a)+2(2\cosh\frac a2-2)$，所以表 4.1 末列的尾界小了 $2.8$ 到 $3.4$ 倍。按 $V(N)=4N(a)$ 与正确的 $\tau_K$，$K=10^{5}$ 的尾界是 $1.21,1.88,2.38,8.88\times10^{-4}$（$\lambda^{2}=2.0,2.3,2.5,4.5$）；注 2.1 的 $e^{a}V(N)^{2}\tau_{10^{5}}$（$\lambda^{2}=2.5$）是 $2.38\times10^{-4}$，§0 的范围是 $1.2\times10^{-4}$ 到 $8.9\times10^{-4}$。表中各 $K$（另加 $K=1,2,5,100$）上的 $m_1-m_1^{(K)}$ 仍为正，且只占改正后尾界的 $2.8\%$ 到 $8.4\%$；注 2.1「截断误差比要认证的量大」的结论不变。§4.4 读法 (1) 的尾界由 `route-a/legacy/attempts/zeros/explicit-formula--sampling.py` 按全变差 $2\lvert w(a)\rvert+\int\lvert w'\rvert$ 算出，不受影响。复算：`route-a/legacy/attempts/zeros/explicit-formula-interface--tail-recheck.out.txt` 的 [2][3] 段。

**目标** A1（`CCM25-GAP1`：$QW_\lambda$ 谱底单、本征向量偶）· **性质** 第五次尝试 · 历史记录 · 按 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §6 的**阶段 4**（D2 接口，§7 的三层判断 → 命题 P4.1–P4.3）与**阶段 5**（对抗式复核与交付）。阶段 1–3 已在第 8–10 轮结清，本文件不重做。
**前置** `route-a/legacy/attempts/finite/00-ORIENTATION.md`（地图）；`route-a/legacy/attempts/object/levy-dirichlet-form.md`（`A-LEVY-DIRICHLET`：$QW_\lambda=\mathcal A_\lambda-C_\lambda+\Pi$、Fourier 符号 $\Theta_\lambda$）；`route-a/legacy/attempts/finite/block-lower-bound.md`（扇区基 $f_n,g_n$、`A-SECTOR-STRUCTURE`）；`route-a/legacy/attempts/finite/moment-certificates.md`（$h=QW_0N$ 的闭式、$m_1,m_2$、定理 6 的原子分解）。本文只写**新增**的东西。
**引擎与数据** `route-a/legacy/attempts/zeros/explicit-formula--zeros.py`（前 $10^{5}$ 个 $\zeta$ 零点，两法在会话内算出；表源与校验和见 §4.0）、`route-a/legacy/attempts/zeros/explicit-formula--explicit.py`（零点和 vs `route-a/legacy/attempts/finite/moment-certificates.md` 闭式：$m_1$、$h$ 逐点、$m_2$）、`route-a/legacy/attempts/zeros/explicit-formula--sampling.py`（Ritz 基态在零点上的采样、扇区矩阵元的零点和）、`route-a/legacy/attempts/zeros/explicit-formula--laws.py`（42 个格点证书的经验律）、`route-a/legacy/attempts/zeros/explicit-formula--review.py`（阶段 5 的机器复核，含 `theorem_seventy_four`）；输出 `route-a/legacy/attempts/zeros/explicit-formula--zeros.out.txt`、`route-a/legacy/attempts/zeros/explicit-formula--zeros-log.out.txt`、`route-a/legacy/attempts/zeros/explicit-formula--explicit.out.txt`、`route-a/legacy/attempts/zeros/explicit-formula--explicit.json`、`route-a/legacy/attempts/zeros/explicit-formula--sampling.out.txt`、`route-a/legacy/attempts/zeros/explicit-formula--sampling.json`、`route-a/legacy/attempts/zeros/explicit-formula--laws.out.txt`、`route-a/legacy/attempts/zeros/explicit-formula--laws.json`、`route-a/legacy/attempts/zeros/explicit-formula--review.out.txt`、`route-a/legacy/attempts/zeros/explicit-formula--review.json`。

---

## 0. 一句话结论

**阶段 4 把 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §7 的三层判断变成了命题；阶段 5 的复核没有改变任何状态。** 主结果：

1. **显式公式表示（定理 1，`THM`；P4.1）.** 在加性变量下，对 $u,v\in H^{1}(I)$（更一般地，对满足衰减条件 (D) 的函数对，含 $h=QW_0N$）：
$$QW_\lambda(u,v)=\sum_\rho\tfrac12\bigl[\hat u(\gamma_\rho)\hat v(-\gamma_\rho)+\hat v(\gamma_\rho)\hat u(-\gamma_\rho)\bigr],\qquad\rho=\tfrac12+i\gamma_\rho,$$
零点按重数、绝对收敛；线上零点的项是 $|\hat v(\gamma)|^{2}\ge0$。**三块的对应精确**：$\Pi=\tfrac12|P\rangle\langle P|-\tfrac12|N\rangle\langle N|$ 就是极点 $\rho=0,1$ 的项 $\hat g(\pm i/2)$；$\Theta_{\rm arch}=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$ 就是显式公式的阿基米德项（$-\log\pi$ 与 $\psi$ 逐字对应，$C_0=-\psi(\tfrac14)+\log\pi=-\Theta_{\rm arch}(0)$）；素数项 $-\sum_nc_n\langle u,S_nv\rangle$ 只到 $n<\lambda^{2}$（支撑条件使半局部截断精确）。无条件尾界（引理 3）：截到前 $K$ 个零点的误差 $\le e^{a}V(u)V(v)\,\tau_K$，$\tau_K=O(\log\gamma_K/\gamma_K)$，常数显式。
2. **扇区矩阵是零点采样向量的框架算子（推论 4）.** $\mathsf M^{-}_{nm}=\sum_\rho s_n(\gamma)s_m(\gamma)$、$\mathsf M^{+}_{nm}=\sum_\rho t_n(\gamma)t_m(\gamma)$，$s_n(\gamma)=\sqrt{2/L}(-1)^{n}\sin(a\gamma)\frac{2\omega_n}{\gamma^{2}-\omega_n^{2}}$、$t_n(\gamma)=\sqrt{2/L}(-1)^{n}\sin(a\gamma)\frac{2\gamma}{\gamma^{2}-\omega_n^{2}}$——`A-SECTOR-STRUCTURE` 的「对角 $+$ 边角算子 $+$ 素数平移」是同一矩阵的**素数侧**写法，这是**零点侧**写法；A1(ii) 因此是「偶采样向量族的框架下界低于奇采样向量族」。
3. **矩的零点和（定理 6，`THM`；P4.2）.** $m_1=\tfrac12m_0^{2}+\sum_\rho|\hat N(\gamma)|^{2}$，$m_2=\tfrac12m_0m_1+\sum_\rho\hat h(\gamma)\hat N(-\gamma)$，$m_3=\tfrac12m_1^{2}+\sum_\rho\hat h(\gamma)\hat h(-\gamma)$；**新证** $h\in\mathrm{Dom}[\mathfrak q]$，故 $m_3<\infty$ 且是原子权 $c_n$ 的**三次**多项式（把 `route-a/legacy/attempts/finite/moment-certificates.md` 定理 6 的 $j\le2$ 推到 $j=3$）；一般 $j$ 的模式 $m_{2k+1}=\tfrac12m_k^{2}+\sum_\rho|\hat u_k(\gamma)|^{2}$、$m_{2k}=\tfrac12m_{k-1}m_k+\sum_\rho\hat u_{k-1}(\gamma)\hat u_k(-\gamma)$（$u_k=(QW_0^{-})^{k}N$）在 `UNVER-MOMENT-GROWTH` 的定义域部分下成立，标 `CONJ`。**素数权与零点集这两种输入在 $m_j$ 上的对应就是显式公式本身**：`route-a/legacy/attempts/finite/moment-certificates.md` 的多项式 $m_1=\mathcal E_{\rm arch}(N)-C_0m_0-2\sum c_nG_N(\ell_n)$ 与 $\tfrac12m_0^{2}+\sum_\rho|\hat N(\gamma)|^{2}$ 相等，正是显式公式用于 $g=N\star N^{*}$。$h$ 本身有逐点零点和 $h(x)=\tfrac m02N(x)+\sum_{\gamma>0}8B(\gamma)\sin(\gamma x)$（推论 5）——**素数原子造成的 $h$ 的跳跃由零点和重建出来**。
4. **数值（`NUM`）.** 前 $10^{5}$ 个零点（两法互检、$395$ 个指标逐点对表到 $7\times10^{-9}$）：$m_1$ 的零点和与 256 位闭式之差 $1.0$–$5.2\times10^{-5}$，全部在无条件尾界（$3.6\times10^{-5}$–$3.1\times10^{-4}$）之内且符号正确；$h$ 逐点中位差 $10^{-7}$，三个素数跳跃各到 $1\%$；$m_2$ 收敛到 $10^{-4}$。**宇称差的载体**：Ritz 基态的 Rayleigh 商 $=\sum_\rho|\hat w(\gamma)|^{2}$ 的部分和——前 10 个零点承载偶基态能量的 $60\%$、奇基态的 $73\%$（$\lambda^{2}=2.5$），前 100 个承载宇称差 $\epsilon_2-\epsilon_1$ 的 $94\%$（$4.5$ 时 $87\%$；数字见 §4.4）。
5. **$\lambda$-一致性（§5，`NUM`／`OPEN`；P4.3）.** 42 个格点证书给出：$\log\bar\epsilon_1\approx12.19-8.65\lambda^{2}-0.33\lambda^{4}$（每 $\Delta\lambda^{2}=0.2$ 约 $8$–$12$ 倍），$\log\underline\epsilon_2\approx11.84-5.85\lambda^{2}-0.62\lambda^{4}$，$\epsilon_2/\epsilon_1\approx e^{0.95\lambda^{2}+2.5}$（$55\to760$）；$\underline\alpha_2$ 在 $[2.3,2.9]$ 平台于 $0.020$ 后超指数下落；$R_1=m_0/(2(\alpha_2-\epsilon_1))$ 从 $2.31$ 起 $>1$，到 $3.8$ 达 $1.9\times10^{3}$——即 $\rho_N$ 在谱底附近的质量必须小于 $m_0$ 的 $10^{-3}$。**最小陈述**（`A-UNIFORM-GAP` `OPEN`）：对一切 $\lambda$，$\epsilon_1<\alpha_2$ 且 $g_\lambda(\epsilon_1)<1$；其零点语言是：偶 $PW_a$ 函数在零点集上的最小采样能量严格低于奇的。本文**不试图证它**。
6. **阶段 5.** 三名复核者（严格性／簿记／外推）对第 8–10 轮 `THM-CA` 链的复核：**无状态改变**。无降级；发现两处**形式**缺口（不承重）：python-flint 的 `float()` 是就近舍入，第 8–9 轮报告的 Gershgorin 上端与 Ritz 上界可能比严格上端低 1 ulp（相对 $2^{-53}$；粘合裕量 $\ge3.19$、$\ge36$，`route-a/legacy/attempts/finite/moment-certificates.md` 已做 $2^{-40}$ 膨胀；本文件用定向舍入在三个格点重算，惯性计数与上界**不变**）；`A-audit_two-CERTIFIED` 的 `dep` 闭包经 `A-MOMENT-HIERARCHY` 含 `THM-COND`／`OPEN` 记录——那是**溯源**不是前提，`hyp` 扫描干净。`theorem_seventy_four` 结清：$\bar G(\mu)$ 的惯性在 $\lambda^{2}=2.5$、$N=60$、$M=4000$ 的三张证书上用 mpmath 区间算术独立重算，与 arb 一致。边角算子范数在 $L=\log2,\log4.5$ 重新认证，前 300 行和由第二实现复算到 $10^{-6}$。

**没有给出的**：$\epsilon_1$ 的符号（不碰）；A1 对一切 $\lambda$（本文只写出**必须证什么**）；$\lambda^{2}>4.5$ 的窗口（可选项未做，见 §7）。

---

## CLAIM · HYP · DEP（本文件作出的数学陈述）

| # | CLAIM | HYP（前提） | DEP（溯源） | 状态 |
|---|---|---|---|---|
| C1 | 定理 1：显式公式表示 $QW_\lambda(u,v)=\sum_\rho\frac12[\hat u(\gamma)\hat v(-\gamma)+\hat v(\gamma)\hat u(-\gamma)]$，(i) $u,v\in H^{1}(I)$：绝对收敛；(ii) 满足 (D) 的对（含 $(h,N)$、$(h,h)$）；三块（极点／阿基米德／素数）与 `A-LEVY-DIRICHLET` 的三块逐项对应 | `A-LEVY-DIRICHLET`（$QW_\lambda=\mathcal A_\lambda-C_\lambda+\Pi$ 及 Fourier 符号）；`A-MOMENT-STRUCTURE`(a)（$QW_0=A_0-\sum c_nS_n$）；Weil 显式公式（经典：Weil 1952、Barner 1981 的 BV 版本、Iwaniec–Kowalski 定理 5.12；本文 §2.2 给出 (ii) 所需的围道证明梗概，全部步骤绝对收敛）；零点计数 $N(T)\ll T\log T$ | `A-LEVY-DIRICHLET` | `THM` |
| C2 | 引理 2：$|\hat v(z)|\le e^{a|\operatorname{Im}z|}V(v)/|z|$（$v\in BV$）；$|\hat h(z)|\le C_he^{2a|\operatorname{Im}z|}(1+\log(2+|z|))/|z|$；引理 3：无条件尾界 $\tau_K$（Rosser 的 $N(T)$ 界） | 初等；Rosser 1941 的显式 $N(T)$ 界（经典，未人工核编号，`UNVER-LIT-EXPLICIT-FORMULA`） | — | `THM` |
| C3 | 推论 4：扇区矩阵元的零点和（框架算子形式）；推论 5：$h$ 的逐点零点和（高斯光滑极限） | C1；`route-a/legacy/attempts/finite/moment-certificates.md` 定理 1(ii)（$(\mathcal A\tilde N)(x)$ 在 $(-a,a)$ 上除断点外连续） | `A-SECTOR-STRUCTURE`、`A-AN-CLOSED-FORM` | `THM` |
| C4 | 定理 6：$m_1,m_2,m_3$ 的零点和；$h\in\mathrm{Dom}[\mathfrak q]$，$m_3<\infty$，$m_3=\mathcal E(h)-C_\lambda m_2$ 是 $c_n$ 的三次多项式（系数为阿基米德量） | C1、C2；`A-AN-CLOSED-FORM`（$N\in\mathrm{Dom}(QW_0)$、$h$ 的闭式与端点渐近）；`A-MOMENT-STRUCTURE` | `A-M1-M2-CLOSED-FORMS` | `THM` |
| C5 | 猜想 7：对一切 $k$，$u_k=(QW_0^{-})^{k}N$ 有定义、满足 (D)，从而 $m_{2k+1}=\frac12m_k^{2}+\sum_\rho|\hat u_k(\gamma)|^{2}$、$m_{2k}=\frac12m_{k-1}m_k+\sum_\rho\hat u_{k-1}(\gamma)\hat u_k(-\gamma)$，且 $m_j$ 是 $c_n$ 的 $j$ 次多项式 | `A-MOMENT-GROWTH` 的定义域部分（`UNVER-MOMENT-GROWTH`） | `A-MOMENT-GROWTH` | `CONJ` |
| C6 | 数值：前 $10^{5}$ 个零点；$m_1$、$h$、$m_2$、矩阵元的零点和 vs 闭式；Ritz 基态在零点上的采样、宇称差的载体 | 零点表（§4.0）；float64 求和；`route-a/legacy/attempts/finite/moment-certificates.md` 引擎 M 与 `route-a/legacy/attempts/finite/refined-tails-window.md` arb 引擎的参考值 | — | `NUM` |
| C7 | P4.3：经验律与最小陈述 `A-UNIFORM-GAP` | 42 个格点证书（`THM-CA` 的输出）与拟合 | `A-WINDOW-CERTIFIED`、`A-audit_two-CERTIFIED` | `NUM`／`OPEN` |
| C8 | 阶段 5：复核结论（无状态改变；`theorem_seventy_four` 结清；两处形式缺口登记为 `theorem_seventy_eight`、`theorem_seventy_nine`） | 机器复核脚本；三份互不可见的报告 | — | — |

**状态传播.** C1–C4 的输入全部 `THM`（经典结果按语料惯例视为已证并登记为待核编号，`theorem_seventy_eight`）；C5 是猜想；C6、C7 是 `NUM`。**没有任何 `THM-COND` 输入；本文不用 RH**——线上零点的项非负这一事实只在数值读法里出现（§4），定理 1 对线外零点逐字成立（$\hat u(\gamma)\hat v(-\gamma)$ 的共轭对配对）。

---

## 0.5 三项检验（先做；两问都问）

**(a) 我的陈述在控制对象上成立吗？** 控制对象（$\lambda^{2}=2.3$，单原子 $(\log2.2,\log2.2/\sqrt{2.2})$）**不在定理 1 的范围内**：定理 1 是把由局部数据 $(\Theta_{\rm arch},\{(\log n,\Lambda(n)/\sqrt n)\})$ 造出的半局部型与**这套局部数据所属的 $L$-函数**（$\zeta$）的零点集联系起来的恒等式。控制对象的「素数」$2.2$ 不属于任何有函数方程与阿基米德因子 $\Gamma_{\mathbb R}$ 的 $L$-函数（Beurling 系统 $\{2.2\}$ 的 $\zeta_B(s)=(1-2.2^{-s})^{-1}$ 无零点、无函数方程），所以**没有零点集可供陈述**——定理 1 在那里不是「假」，是**不适用**。这与历史记录以来的每一条定理都不同：它们对 $\mathcal B_a$ 逐字成立（算术盲），而定理 1 是本 campaign 里**第一条按构造就带算术的陈述**（输入是 $\zeta$ 的零点）。**因此它没有反偷渡证书，也不需要**：它是恒等式不是不等式，自身推不出关于 A1 的任何界；凡由它经算术盲的步骤（只用 $|\operatorname{Re}\rho-\frac12|\le\frac12$ 与 $N(T)$）导出的不等式，仍受 `A-COMPLETENESS-OBSTRUCTION` 约束。它的作用是**字典**：把「哪些素数、什么权重」翻译成「零点在哪里」（§3.4）。

**(b) 我的目标在控制对象上成立吗？** 不成立（第 8–9 轮严格判假：$\epsilon_2\le-0.094089<-0.001520\le\epsilon_1$）。与 (a) 一致：任何经定理 1 证 A1(ii) 的论证都必须使用零点集的某条性质，而控制对象没有零点集。**由此得到接口两侧各自的控制对象**：素数侧的 Beurling 对象保留「$c_n\ge0$ 的原子测度」、丢掉零点；零点侧的对应物是「带同一计数函数、同一极点、但不是 $\zeta$ 零点的对称点集 $Z$」——按显式公式反解，它的「素数分布」是一个缓增分布，一般**不是**支撑在 $\{\log n\}$ 上的正测度。A1(ii) 同时依赖两侧（历史记录：无原子为假；本文：无零点无陈述），这就是「算术在哪里」的精确形状（§3.4、§5.3）。

**(c) 是否偷渡 RH？** 不。定理 1 无条件（线外零点按共轭对处理）；$\epsilon_1$ 的符号未用、未碰；§4 的「线上零点项非负」只用于数值读法，并在无条件形式（Platt–Trudgian 高度以下无线外零点 $+$ 尾界）下写出。`Q-CIRCULAR`：定理 1 与哪条已知定理等价？——它**就是** Weil 显式公式在一类检验函数上的改写，不等价于任何关于 A1 的陈述。

---

## 1. 记号与约定

$I=[-a,a]$，$a=\log\lambda$，$L=2a$；$v\in L^{2}(I)$ 实值，$\tilde v$ 零延拓；本文的 Fourier 变换取 $\hat v(z):=\int_Iv(x)e^{izx}\,dx$（$z\in\mathbb C$；整函数，指数型 $a$，实轴上与 `A-LEVY-DIRICHLET` 的酉约定差常数 $\sqrt{2\pi}$）。Mellin：$u=e^{x}$，$M_v(s):=\int_0^{\infty}v(\log u)u^{s-1/2}\frac{du}u=\hat v(-i(s-\tfrac12))$。$\zeta$ 的非平凡零点写成 $\rho=\tfrac12+i\gamma_\rho$（$|\operatorname{Im}\gamma_\rho|<\tfrac12$，按重数），则 $M_v(\rho)=\hat v(\gamma_\rho)$、$M_v(1-\rho)=\hat v(-\gamma_\rho)$；$\rho\mapsto1-\rho$、$\rho\mapsto\bar\rho$ 保零点集。$E_\pm=e^{\pm x/2}$，$P=E_++E_-$，$N=E_+-E_-$，$\Pi=\tfrac12|P\rangle\langle P|-\tfrac12|N\rangle\langle N|$，$\Pi(u,v)=\langle u,E_+\rangle\langle E_-,v\rangle+\langle u,E_-\rangle\langle E_+,v\rangle$；$QW_\lambda=QW_0+\Pi$，$QW_0=A_0-\sum_{n<\lambda^{2}}c_nS_n$（`A-MOMENT-STRUCTURE`(a)：$A_0=$ 无原子算子，$S_nv=[\tilde v(\cdot+\ell_n)+\tilde v(\cdot-\ell_n)]|_I$，$\ell_n=\log n$，$c_n=\Lambda(n)/\sqrt n$），$A_0(u,v)=\frac1{2\pi}\int\overline{\hat u(t)}\hat v(t)\Theta_{\rm arch}(t)dt$，$\Theta_{\rm arch}(t)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$。形式定义域 $\mathrm{Dom}[\mathfrak q]=\{v:\int|\hat v|^{2}\log(2+|t|)dt<\infty\}$（`A-LEVY-DIRICHLET`：$\Theta_{\rm arch}\sim\log|t|$）。$V(v):=|v(a)|+|v(-a)|+\int_I|v'|$（$\tilde v$ 的全变差，$v\in BV(I)$）。

**显式公式（EF）.** 对 $g:\mathbb R\to\mathbb C$ 连续、紧支撑、有界变差，$\hat g(z)=\int g(x)e^{izx}dx$：
$$\sum_\rho\hat g(\gamma_\rho)=\hat g(\tfrac i2)+\hat g(-\tfrac i2)-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}\bigl[g(\log n)+g(-\log n)\bigr]+\frac1{2\pi}\int_{\mathbb R}\hat g(t)\bigl[\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi\bigr]dt,\tag{EF}$$
左端为 $\lim_{T\to\infty}\sum_{|\operatorname{Im}\rho|\le T}$（Barner 1981；$g$ 光滑时即 Weil 1952 的原始形式；Iwaniec–Kowalski *Analytic Number Theory* 定理 5.12 取 $F=\zeta$、$\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2)$，$2\operatorname{Re}(\Gamma_{\mathbb R}'/\Gamma_{\mathbb R})(\tfrac12+it)=\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi$）。$\hat g(\pm\tfrac i2)=\int g(x)e^{\mp x/2}dx$ 是极点 $s=1,0$ 的项（$M_g(1)$、$M_g(0)$）。本文另用 (EF) 的一个**衰减型**版本 (EF′)：$g$ 连续紧支撑，且存在 $C,\delta>0$ 使 $|\hat g(z)|\le C(1+|z|)^{-1-\delta}$ 于带 $|\operatorname{Im}z|\le\tfrac12+\delta$；§2.2 给出它的围道证明梗概（每一步绝对收敛，$\sum_\rho$ 绝对收敛）。

---

## 2. 定理 1：$QW_\lambda$ 的显式公式表示（P4.1）

> **定理 1** `THM`。
> **(i)** 设 $u,v\in H^{1}(I)$（或 $BV(I)$）。则
> $$QW_\lambda(u,v)=\sum_\rho\tfrac12\bigl[\hat u(\gamma_\rho)\hat v(-\gamma_\rho)+\hat v(\gamma_\rho)\hat u(-\gamma_\rho)\bigr]=\sum_\rho\hat u(-\gamma_\rho)\hat v(\gamma_\rho),\tag{2.1}$$
> 级数绝对收敛，且 $\sum_\rho|\hat u(\gamma_\rho)\hat v(-\gamma_\rho)|\le e^{a}V(u)V(v)\sum_\rho|\gamma_\rho|^{-2}$。特别地 $QW_\lambda(v,v)=\sum_\rho M_v(\rho)M_v(1-\rho)$，线上零点的项为 $|\hat v(\gamma)|^{2}$，线外零点按四元组 $\{\rho,1-\rho,\bar\rho,1-\bar\rho\}$ 配成实数。
> **(ii)** (2.1) 对满足下列条件 (D) 的实值对 $u,v\in\mathrm{Dom}[\mathfrak q]$ 仍成立（绝对收敛）：存在 $C,\delta>0$，$|\hat u(z)\hat v(-z)|\le C(1+|z|)^{-1-\delta}$ 于带 $|\operatorname{Im}z|\le\tfrac12+\delta$。$h=QW_0N$ 与 $N$、$h$ 与 $h$ 都满足 (D)（引理 2）。
> **(iii)（三块的对应）** (EF) 右端的三项分别等于 $\Pi(u,v)$、$A_0(u,v)$、$-\sum_{n<\lambda^{2}}c_n\langle u,S_nv\rangle$；素数和在 $n\ge\lambda^{2}$ 处逐项为零（支撑条件），$n=\lambda^{2}$ 的边界原子贡献为零，与 `route-a/legacy/attempts/finite/block-lower-bound.md`「弃去边界原子」相容。

*证.* **(iii)** 取 $g:=u\star v^{*}$，$g(x):=\int_{\mathbb R}\tilde u(y)\tilde v(y+x)dy$，$\operatorname{supp}g\subset[-2a,2a]$；Fubini 给 $\hat g(z)=\int\tilde u(y)e^{-izy}dy\int\tilde v(w)e^{izw}dw=\hat u(-z)\hat v(z)$。**极点项**：$\hat g(-\tfrac i2)=\hat u(\tfrac i2)\hat v(-\tfrac i2)$，$\hat u(\tfrac i2)=\int ue^{-x/2}=\langle u,E_-\rangle$，$\hat v(-\tfrac i2)=\langle v,E_+\rangle$；同理 $\hat g(\tfrac i2)=\langle u,E_+\rangle\langle v,E_-\rangle$；两者之和 $=\Pi(u,v)$（§1 的极化式；$v=u$ 时 $=2\langle u,E_+\rangle\langle u,E_-\rangle$，即 `A-BLIND-HYPERPLANE` 的二次型）。**素数项**：$g(\log n)+g(-\log n)=\int\tilde u(y)[\tilde v(y+\ell_n)+\tilde v(y-\ell_n)]dy=\langle u,S_nv\rangle$，而 $\tilde u(y)\tilde v(y\pm\ell_n)\equiv0$ 当 $\ell_n\ge2a$（两支撑不交，$\ell_n=2a$ 时交集为零测集），故 (EF) 的素数和恰是 $-\sum_{n<\lambda^{2}}c_n\langle u,S_nv\rangle$。**阿基米德项**：$\frac1{2\pi}\int\hat u(-t)\hat v(t)\Theta_{\rm arch}(t)dt=\frac1{2\pi}\int\overline{\hat u(t)}\hat v(t)\Theta_{\rm arch}(t)dt=A_0(u,v)$（$u$ 实值 $\Rightarrow\hat u(-t)=\overline{\hat u(t)}$；`A-LEVY-DIRICHLET` 的符号形式，$\Theta_{\rm arch}=\Psi_{\rm arch}-C_0$，两个约定差的常数 $2\pi$ 已吸收）。三项相加 $=\Pi(u,v)+A_0(u,v)-\sum c_n\langle u,S_nv\rangle=QW_\lambda(u,v)$（`A-MOMENT-STRUCTURE`(a)）。

**(i)** $u,v\in H^{1}(I)$ 时 $g$ 是 Lipschitz 的：$g'(x)=\int_I u(y)v'(y+x)\mathbf 1_{y+x\in I}dy+v(-a)\tilde u(-a-x)-v(a)\tilde u(a-x)$ 有界（$\tilde v'=v'\mathbf 1_I+v(-a)\delta_{-a}-v(a)\delta_a$），故 $g$ 连续、紧支撑、BV，(EF) 适用，左端 $=\lim_T\sum_{|\operatorname{Im}\rho|\le T}\hat u(-\gamma_\rho)\hat v(\gamma_\rho)$。绝对收敛：引理 2(a) 给 $|\hat u(-\gamma)\hat v(\gamma)|\le e^{2a|\operatorname{Im}\gamma|}V(u)V(v)/|\gamma|^{2}\le e^{a}V(u)V(v)/|\gamma|^{2}$（$|\operatorname{Im}\gamma|<\tfrac12$），而 $\sum_\rho|\gamma_\rho|^{-2}<\infty$（$N(T)\ll T\log T$，且 $|\gamma_\rho|\ge|\operatorname{Re}\gamma_\rho|=|\operatorname{Im}\rho|>0$）。对称化：零点集在 $\rho\mapsto1-\rho$（即 $\gamma\mapsto-\gamma$）下不变，绝对收敛级数可重排，得 (2.1) 的对称形式；$v=u$ 时线上零点（$\gamma$ 实）的项是 $\hat u(-\gamma)\hat u(\gamma)=|\hat u(\gamma)|^{2}$，线外零点 $\gamma=t-iy$ 与 $\bar\gamma$、$-\gamma$、$-\bar\gamma$ 四项之和为实。

**(ii)** 见 §2.2（(EF′) 的证明梗概）与引理 2(b)(c)。$\square$

### 2.1 引理 2：变换的界；引理 3：无条件尾界

> **引理 2** `THM`。**(a)** $v\in BV(I)$ 时，对 $z\ne0$：$|\hat v(z)|\le e^{a|\operatorname{Im}z|}V(v)/|z|$。**(b)** $h=QW_0N$（`route-a/legacy/attempts/finite/moment-certificates.md` (0.1)）满足：$h=h_{\rm reg}+\beta[\ell(a-x)-\ell(a+x)]$，$\beta=N(a)/2$，$\ell(u)=\log\frac1u$，其中 $h_{\rm reg}$ 在 $I$ 上绝对连续（在原子断点 $\pm|a-\ell_j|$ 处有跳跃）、$h_{\rm reg}'\in L^{1}(I)$；从而对 $|z|\ge1$、$|\operatorname{Im}z|\le1$：$|\hat h(z)|\le C_he^{2a|\operatorname{Im}z|}(1+\log(2+|z|))/|z|$，$C_h$ 只依赖 $(a,\{\ell_j,c_j\})$。**(c)** $(h,N)$ 与 $(h,h)$ 满足 (D)（分别取 $\delta=1-\varepsilon$）；$N,f_n,g_n,P\in H^{1}(I)$。

*证.* (a) 分部积分：$\hat v(z)=\bigl[\tfrac{v(x)e^{izx}}{iz}\bigr]_{-a}^{a}-\tfrac1{iz}\int_Iv'(x)e^{izx}dx$，$|e^{izx}|\le e^{a|\operatorname{Im}z|}$。(b) 由 `route-a/legacy/attempts/finite/moment-certificates.md` (0.1)：$W(u)=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})=\tfrac12\log\tfrac1u+\log2+\tfrac\pi4+O(u)$（$u\to0^{+}$），$W'=-w$ 在 $(0,2a]$ 上 $=-\tfrac1{2u}+O(1)$；故 $N(x)W(a-x)-\beta\ell(a-x)=-\tfrac12(N(a)-N(x))\ell(a-x)+(\text{光滑})$，其导数 $=O(\ell(a-x))\in L^{1}$；$\Phi_{1,2}$ 光滑，$N$ 光滑，原子项 $-c_j[\tilde N(x+\ell_j)+\tilde N(x-\ell_j)]$ 分段光滑、有跳跃。故 $h_{\rm reg}$ 如所述。变换：$\hat h_{\rm reg}$ 用 (a)（跳跃计入 $V$）；$\int_{-a}^{a}\ell(a-x)e^{izx}dx=e^{iza}\int_0^{2a}\log\tfrac1u\,e^{-izu}du$，分部积分（$\log\tfrac1u\cdot(e^{-izu}-1)\to0$ 于 $u\to0$）得 $=e^{iza}\Bigl[\log\tfrac1{2a}\tfrac{e^{-2iza}-1}{-iz}+\tfrac1{-iz}\int_0^{2a}\tfrac{e^{-izu}-1}u du\Bigr]$，而 $\int_0^{2a}\frac{|e^{-izu}-1|}u du\le\int_0^{1/|z|}|z|e^{|\operatorname{Im}z|u}du+\int_{1/|z|}^{2a}\frac{1+e^{|\operatorname{Im}z|u}}u du\le e^{2a|\operatorname{Im}z|}\bigl(1+2\log(2a|z|)\bigr)$。合并即 (b)。(c) 由 (a)(b)：$|\hat h(z)\hat N(-z)|\le C(1+\log(2+|z|))/|z|^{2}$，$|\hat h(z)\hat h(-z)|\le C(1+\log(2+|z|))^{2}/|z|^{2}$，均 $\le C'(1+|z|)^{-2+\varepsilon}$。$\square$

> **引理 3（无条件尾界）** `THM`。设 $u,v\in BV(I)$，$T=\gamma_K$ 为第 $K$ 个正零点的高度（$N(T)=K$）。则
> $$\Bigl|QW_\lambda(u,v)-\sum_{|\operatorname{Im}\rho|\le T}\hat u(-\gamma_\rho)\hat v(\gamma_\rho)\Bigr|\le e^{a}V(u)V(v)\,\tau_K,\qquad\tau_K:=2\Bigl[-\frac K{T^{2}}+2\int_T^{\infty}\frac{\bar N(t)}{t^{3}}dt\Bigr],$$
> $\bar N(t)=\frac t{2\pi}\log\frac t{2\pi}-\frac t{2\pi}+\frac78+0.137\log t+0.443\log\log t+4.35$（Rosser 1941 的显式上界，$t\ge2$）。数值上 $\tau_K\approx\frac1\pi\frac{\log(T/(2\pi))+1}{T}$：$K=10^{3},10^{4},10^{5}$ 时 $\tau_K=2.6\times10^{-3},4.8\times10^{-4},7.8\times10^{-5}$（以 $V(N)^{2}e^{a}$ 归一前）。

*证.* 尾项逐个 $\le e^{a}V(u)V(v)/t_\rho^{2}$（$t_\rho=|\operatorname{Im}\rho|\ge T$），$\sum_{t_\rho>T}t_\rho^{-2}=\int_T^{\infty}t^{-2}dN(t)=-\frac{N(T)}{T^{2}}+2\int_T^{\infty}\frac{N(t)}{t^{3}}dt$（Stieltjes 分部积分，$N(T)=K$），再用 $N\le\bar N$；因子 $2$ 计入 $\operatorname{Im}\rho<0$ 的零点。$\square$

**注 2.1（这就是 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §7 说的 $O(\log T/T)$）.** 对 $v=N$：$V(N)=2N(a)+2(2\cosh\frac a2-2)$，$\lambda^{2}=2.5$ 时 $e^{a}V(N)^{2}\tau_{10^{5}}=7.4\times10^{-5}$（表 4.1），而 $\epsilon_1(2.5)\approx10^{-5}$——**作为证书，零点和的截断误差比要认证的量大**，这不改变（也不改善）第 8–9 轮的直接证书；它的价值在概念（§3.4、§5.3）。要把尾界压到 $\epsilon_1$ 以下需要 $T\gtrsim10^{10}$ 个数量级的零点，或试验函数在端点高阶消失（$V$ 换成高阶变差，尾界 $O(T^{-k}\log T)$）。

### 2.2 (EF′) 的证明梗概（定理 1(ii) 所需）

设 $g$ 连续紧支撑（$\operatorname{supp}g\subset[-2a,2a]$），$G(s):=\hat g(-i(s-\tfrac12))=\int g(x)e^{(s-1/2)x}dx$（整函数），(D) 给 $|G(\sigma+it)|\le C(1+|t|)^{-1-\delta}$ 于 $-\delta\le\sigma\le1+\delta$。取 $\xi(s)=\tfrac12s(s-1)\Gamma_{\mathbb R}(s)\zeta(s)$；$\frac{\xi'}\xi=\frac1s+\frac1{s-1}+\frac{\Gamma_{\mathbb R}'}{\Gamma_{\mathbb R}}+\frac{\zeta'}\zeta$。对矩形 $\partial R_T=\{\sigma=1+\delta\}\cup\{\sigma=-\delta\}\cup\{t=\pm T\}$（$T$ 避开零点、取在 $|\frac{\zeta'}\zeta(\sigma+iT)|\ll\log^{2}T$ 的高度上，经典）作 $\frac1{2\pi i}\oint G(s)\frac{\xi'}\xi(s)ds$：留数 $=\sum_{|\operatorname{Im}\rho|<T}G(\rho)$（重数计入；$\xi$ 无极点，$s=0,1$ 处 $\xi'/\xi$ 正则）。水平段：$|G|\cdot|\xi'/\xi|\ll T^{-1-\delta}\log^{2}T\to0$。竖线 $\sigma=1+\delta$：$\frac{\zeta'}\zeta=-\sum\Lambda(n)n^{-s}$ 绝对收敛、$G\in L^{1}$，交换和与积分，$\frac1{2\pi i}\int_{(1+\delta)}G(s)n^{-s}ds=n^{-1/2}g(\pm\log n)$（Mellin 反演：$G(s)n^{-s}=n^{-1/2}\int g(x)e^{(s-1/2)(x-\log n)}dx$，$g$ 连续、$G\in L^{1}$ 使反演逐点成立；正负号由围道方向定，(EF) 的两个素数项各来自一条竖线）；$\frac1s+\frac1{s-1}$ 与 $\Gamma_{\mathbb R}'/\Gamma_{\mathbb R}$ 的积分把围道移到 $\sigma=\tfrac12$ 时经过极点 $s=1$（留数 $G(1)=\hat g(-\tfrac i2)$）。竖线 $\sigma=-\delta$ 用函数方程 $\xi(s)=\xi(1-s)$ 化为 $\sigma=1+\delta$ 上的同型积分（给另一个素数项与 $G(0)=\hat g(\tfrac i2)$）。$\sigma=\tfrac12$ 上：$\frac1{2\pi i}\int_{(1/2)}G(s)\bigl[2\frac{\Gamma_{\mathbb R}'}{\Gamma_{\mathbb R}}\bigr]ds=\frac1{2\pi}\int\hat g(t)[\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)-\log\pi]dt$（$G(\tfrac12+it)=\hat g(t)$，$|\hat g(t)|\log t$ 可积）。令 $T\to\infty$：左端级数由 (D) 与 $N(T)\ll T\log T$ 绝对收敛。$\square$ （这是 Weil／Barner 证明的标准骨架；本文只核对 (D) 使每一步绝对收敛。全部经典引用登记 `theorem_seventy_eight`；(EF) 的每个符号与常数已在 §4.1 用零点数值独立核过。）

### 2.3 推论 4：扇区矩阵是零点采样向量的框架算子

`route-a/legacy/attempts/finite/block-lower-bound.md` 的扇区基：$f_n=\sqrt{2/L}\sin\omega_nx$（奇，$n\ge1$），$g_0=L^{-1/2}$，$g_n=\sqrt{2/L}\cos\omega_nx$（偶），$\omega_n=2\pi n/L$，$a\omega_n=\pi n$。直接积分：
$$\hat f_n(t)=i\sqrt{\tfrac2L}(-1)^{n}\sin(at)\frac{2\omega_n}{t^{2}-\omega_n^{2}},\qquad\hat g_n(t)=\sqrt{\tfrac2L}(-1)^{n}\sin(at)\frac{2t}{t^{2}-\omega_n^{2}}\ (n\ge1),\qquad\hat g_0(t)=\frac{2\sin(at)}{t\sqrt L}.\tag{2.2}$$

> **推论 4** `THM`。记 $s_n(\gamma):=\sqrt{2/L}(-1)^{n}\sin(a\gamma)\frac{2\omega_n}{\gamma^{2}-\omega_n^{2}}$，$t_n(\gamma):=\sqrt{2/L}(-1)^{n}\sin(a\gamma)\frac{2\gamma}{\gamma^{2}-\omega_n^{2}}$（$n\ge1$），$t_0(\gamma):=\frac{2\sin(a\gamma)}{\gamma\sqrt L}$。则
> $$\langle f_n,\mathsf M^{-}f_m\rangle=\sum_\rho s_n(\gamma_\rho)s_m(-\gamma_\rho),\qquad\langle g_n,\mathsf M^{+}g_m\rangle=\sum_\rho t_n(\gamma_\rho)t_m(-\gamma_\rho),$$
> 绝对收敛；线上零点的项是 $s_n(\gamma)s_m(\gamma)$、$t_n(\gamma)t_m(\gamma)$（实）。即：在（假设或已验证的）线上零点范围内，$\mathsf M^{\mp}$ 是采样向量族 $\{(s_n(\gamma))_n\}_\gamma$、$\{(t_n(\gamma))_n\}_\gamma$ 的**框架算子** $\sum_\gamma|s(\gamma)\rangle\langle s(\gamma)|$；极点项 $\mp\tfrac12|N\rangle\langle N|$、$\pm\tfrac12|P\rangle\langle P|$ 与素数项**都已包含在零点和里**。

*证.* 定理 1(i) 用于 $f_n,f_m$（光滑）与 (2.2)；$\hat f_n$ 奇、$\hat g_n$ 偶，故 $\hat f_n(-\gamma)\hat f_m(\gamma)=-\hat f_n(\gamma)\hat f_m(\gamma)=s_n(\gamma)s_m(\gamma)$（$i^{2}=-1$ 抵消）。$\square$

**读法.** `A-SECTOR-STRUCTURE` 说 $QW_0^{\rm odd}=\mathrm{diag}(\Theta_{\rm arch}(\omega_n))-\mathsf T-\sum c_j(S_{\ell_j}+S^{*}_{\ell_j})$——那是**素数侧**（对角是阿基米德 Lévy 指数，边角算子是周期化，素数是杀死型平移）；推论 4 是**零点侧**：同一矩阵是 $\sum_\rho$ 秩一项。两者相等就是 (EF) 逐矩阵元成立（§4.3 数值核到尾界内）。A1(ii)「$\epsilon_1<\epsilon_2$」于是读作：**偶采样向量族 $\{t(\gamma)\}$ 的框架下界低于奇采样向量族 $\{s(\gamma)\}$ 的**——一条关于零点集 $\{\gamma\}$ 的宇称敏感采样陈述（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §7 第 2 层的精确形式）。$\sin(a\gamma)$ 因子是公共的：两族只差 $\frac{2\omega_n}{\gamma^{2}-\omega_n^{2}}$ 对 $\frac{2\gamma}{\gamma^{2}-\omega_n^{2}}$——奇族在 $\gamma\to\infty$ 时像 $\gamma^{-2}$，偶族像 $\gamma^{-1}$（偶基函数在 $\pm a$ 不为零）。

### 2.4 推论 5：$h=QW_0N$ 的逐点零点和

> **推论 5** `THM`。记 $B(\gamma):=\dfrac{\frac12\cosh\frac a2\sin(a\gamma)-\gamma\sinh\frac a2\cos(a\gamma)}{\frac14+\gamma^{2}}$，则 $\hat N(\gamma)=4iB(\gamma)$（`route-a/legacy/attempts/finite/moment-certificates.md` 引理 2.2 换约定），且对 $x\in(-a,a)\setminus\{\pm|a-\ell_j|\}$、$\sigma\downarrow0$：
> $$(h\star G_\sigma)(x)=\frac{m_0}2(N\star G_\sigma)(x)+\sum_\rho e^{-\gamma_\rho^{2}\sigma^{2}/2}e^{i\gamma_\rho x}\hat N(-\gamma_\rho)+r_\sigma(x),\qquad r_\sigma(x)\to0,$$
> $G_\sigma$ 为方差 $\sigma^{2}$ 的高斯核；线上零点成对给 $8B(\gamma)\sin(\gamma x)$。形式地 $h(x)=\frac{m_0}2N(x)+\sum_{\gamma>0}8B(\gamma)\sin(\gamma x)$（条件收敛，类比 $\psi(x)$ 的显式公式）。

*证.* 对 (EF) 取 $g=\phi\star N^{*}$，$\phi=G_\sigma(\cdot-x)$（光滑、非紧支撑：(EF) 对 Schwartz 检验函数成立，此时素数和取遍**全部** $n$）。右端 $=\langle\phi,F\rangle$，$F:=\Theta_{\rm arch}(D)\tilde N-\sum_{n\ge2}c_n[\tilde N(\cdot+\ell_n)+\tilde N(\cdot-\ell_n)]-\frac{m_0}2N_{\mathbb R}$（$N_{\mathbb R}(x)=2\sinh\frac x2$ 于全线；$\Pi(\phi,N)=\langle\phi,E_+\rangle\langle E_-,N\rangle+\langle\phi,E_-\rangle\langle E_+,N\rangle=-\frac{m_0}2\langle\phi,N_{\mathbb R}\rangle$，用 $\langle E_\pm,N\rangle=\pm\frac{m_0}2$）。在 $(-a,a)$ 上 $F=h-\frac{m_0}2N$（`route-a/legacy/attempts/finite/moment-certificates.md` 定理 1(ii)：$(\Theta_{\rm arch}(D)\tilde N)(x)=(\mathcal A_{\rm arch}\tilde N)(x)-C_0N(x)$ 在 $(-a,a)$ 上逐点成立且除断点外连续；$\ell_n\ge2a$ 的项在 $I$ 上为零），$r_\sigma$ 收集 $\phi$ 落在 $I$ 之外的部分与 $\ell_n>2a$ 的原子项（$\le\sum_nc_n\,N(a)\,e^{-(\ell_n-2a+d)^{2}/(2\sigma^{2})}$ 型，$d=\operatorname{dist}(x,\partial I)$）。左端 $\hat\phi(-\gamma)\hat N(\gamma)=e^{-i\gamma x}e^{-\gamma^{2}\sigma^{2}/2}\hat N(\gamma)$，对称化即所述。$\square$

---

## 3. 定理 6：矩序列作为接口（P4.2）

### 3.1 零点和

> **定理 6** `THM`。设 $u_0=N$，$u_1=h=QW_0N$（$=QW_0^{-}N$，$N$ 奇）。
> **(a)** $m_1=\langle N,h\rangle=\tfrac12m_0^{2}+\sum_\rho\hat N(\gamma_\rho)\hat N(-\gamma_\rho)=\tfrac12m_0^{2}+32\sum_{\gamma>0}B(\gamma)^{2}$（末式对线上零点）。
> **(b)** $m_2=\|h\|^{2}=\tfrac12m_0m_1+\sum_\rho\tfrac12[\hat h(\gamma_\rho)\hat N(-\gamma_\rho)+\hat N(\gamma_\rho)\hat h(-\gamma_\rho)]$。
> **(c)** $h\in\mathrm{Dom}[\mathfrak q]$；因此 $m_3=\int\mu^{3}d\rho_N=\mathfrak q(h,h)=\mathcal E(h)-C_\lambda m_2<\infty$，且 $m_3=\tfrac12m_1^{2}+\sum_\rho\hat h(\gamma_\rho)\hat h(-\gamma_\rho)$。
> **(d)** $m_3$ 是原子权 $(c_n)$ 的三次多项式：$m_3=\mathcal E_{\rm arch}(h)-C_0\|h\|^{2}-\sum_nc_n\langle h,S_nh\rangle$，$h=h_{\rm arch}-\sum_nc_nS_nN$，系数 $\mathcal E_{\rm arch}(h_{\rm arch})$、$\mathcal E_{\rm arch}(h_{\rm arch},S_nN)$、$\mathcal E_{\rm arch}(S_nN,S_{n'}N)$、$\|\cdot\|$ 与 $\langle\cdot,S_n\cdot\rangle$ 的各项都是只依赖 $(a,\ell_n,\ell_{n'})$ 的有限阿基米德量。

*证.* (a) 定理 1(i)（$N\in H^{1}$）：$QW_\lambda(N,N)=QW_0(N,N)+\Pi(N,N)$，$\Pi(N,N)=\tfrac12\langle P,N\rangle^{2}-\tfrac12\|N\|^{4}=-\tfrac12m_0^{2}$（$\langle P,N\rangle=0$）。$\hat N(\gamma)=4iB(\gamma)$，$\hat N$ 奇，线上项 $|\hat N(\gamma)|^{2}=16B^{2}$，$\pm\gamma$ 成对给 $32B^{2}$。(b) $m_2=\langle h,QW_0N\rangle=QW_0(h,N)$（$N\in\mathrm{Dom}(QW_0)$、$h\in L^{2}$，`A-AN-CLOSED-FORM`）$=QW_\lambda(h,N)-\Pi(h,N)$；$h$ 奇 $\Rightarrow\langle h,E_\pm\rangle=\pm\tfrac12m_1$，$\langle E_\mp,N\rangle=\mp\tfrac12m_0$，故 $\Pi(h,N)=-\tfrac12m_0m_1$；定理 1(ii) 用于 $(h,N)$（引理 2(c)；$h\in\mathrm{Dom}[\mathfrak q]$ 由 (c)）。(c) $\mathcal E(h)=\int\mathcal D_h\,d\mu<\infty\iff\int_0^{1}\mathcal D_h(\tau)w(\tau)d\tau<\infty$（$\tau\ge1$ 的部分 $\le2\|h\|^{2}\mu(|\tau|\ge1)$），$\mathcal D_h(\tau)=\tfrac12\|\tilde h(\cdot+\tau)-\tilde h\|^{2}$。分三部分：光滑内部 $O(\tau^{2})$；断点跳跃 $O(\tau)$；端点 $h=\beta\ell(a-x)+h_{\rm reg}$：$\int_{a-\tau}^{a}h^{2}\le C\int_0^{\tau}\log^{2}\tfrac1u\,du=O(\tau\log^{2}\tfrac1\tau)$，$\int_0^{1}[\log(u+\tau)-\log u]^{2}du=\tau\int_0^{1/\tau}\log^{2}(1+\tfrac1s)ds=O(\tau)$（被积函数在 $s\to0$ 与 $s\to\infty$ 都可积）。故 $\mathcal D_h(\tau)=O(\tau\log^{2}\tfrac1\tau)$，$w(\tau)\sim\tfrac1{2\tau}$，$\int_0^{1}\log^{2}\tfrac1\tau\,d\tau<\infty$。于是 $h\in\mathrm{Dom}[\mathfrak q]=\mathrm{Dom}(|QW_0|^{1/2})$，$m_3=\|(QW_0^{-})^{3/2}N\|^{2}$（谱定理；$QW_0^{-}\ge\alpha_2>0$ 于窗口内，一般情形用 $|QW_0^{-}|$ 并注意 $\rho_N$ 支撑于 $[\alpha_2,\infty)$）$=\mathfrak q(h,h)$。零点和：定理 1(ii) 用于 $(h,h)$，$\Pi(h,h)=-\tfrac12\langle N,h\rangle^{2}=-\tfrac12m_1^{2}$。(d) `A-MOMENT-STRUCTURE`(a)：$\mathfrak q=\mathcal E_{\rm arch}-C_0\|\cdot\|^{2}-\sum c_n\langle\cdot,S_n\cdot\rangle$，$h$ 对 $c$ 仿射；$S_nN$ 分段光滑有跳跃，$h_{\rm arch}$ 与 $h$ 同型奇性，均在 $\mathrm{Dom}[\mathfrak q]$ 内（同 (c)），故各系数有限。$\square$

**注 3.1（与 `UNVER-MOMENTS-K3` 的关系）.** `UNVER-MOMENTS-K3` 说 $m_3=\mathcal E(h)-C_\lambda m_2$「是二维积分、可严格包络但未做、不建议做」——定理 6(c) 证明了这个等式的**合法性**（$h\in\mathrm{Dom}[\mathfrak q]$），并给了它第二种表示（零点和）；数值上仍不建议做（门槛在直接窗口内）。

### 3.2 一般 $j$（猜想 7，`CONJ`）

> **猜想 7.** 对一切 $k\ge1$，$u_k:=(QW_0^{-})^{k}N$ 有定义（即 `A-MOMENT-GROWTH` 的定义域部分 $N\in\mathrm{Dom}((QW_0^{-})^{k})$，`UNVER-MOMENT-GROWTH`），$u_k$ 在端点有 $\log^{k}$ 型奇性、内部有跳跃，故 $|\hat u_k(z)|\le C_ke^{2a|\operatorname{Im}z|}(1+\log(2+|z|))^{k}/|z|$，于是
> $$m_{2k+1}=\tfrac12m_k^{2}+\sum_\rho\hat u_k(\gamma_\rho)\hat u_k(-\gamma_\rho),\qquad m_{2k}=\tfrac12m_{k-1}m_k+\sum_\rho\tfrac12[\hat u_{k-1}(\gamma)\hat u_k(-\gamma)+\hat u_k(\gamma)\hat u_{k-1}(-\gamma)],$$
> 且 $m_j$ 是 $(c_n)$ 的 $j$ 次多项式，系数为阿基米德量。**已证** $j\le3$（`route-a/legacy/attempts/finite/moment-certificates.md` 定理 6 与本文定理 6）。

证明的障碍与 `UNVER-MOMENT-GROWTH` 相同：$\mathrm{Dom}((QW_0^{-})^{k})$ 的归纳（$\Psi(D)$ 与压缩 $\mathbf 1_I$ 的交换子控制）。极点项的形状 $\tfrac12m_k^{2}$、$\tfrac12m_{k-1}m_k$ 是定理 1(iii) 的直接推论（$u_k$ 奇 $\Rightarrow\langle u_k,E_\pm\rangle=\pm\tfrac12m_k$），不依赖猜想。

### 3.3 与 `route-a/legacy/attempts/finite/moment-certificates.md` 定理 6 的接合：两种输入的对应就是显式公式

`route-a/legacy/attempts/finite/moment-certificates.md` 定理 6(b)：$m_1=\bigl[\mathcal E_{\rm arch}(N)-C_0m_0\bigr]-2\sum_{n<\lambda^{2}}c_nG_N(\ell_n)$（**素数侧**：一次多项式，$G_N(\ell)=4\sinh(a-\tfrac\ell2)-2(2a-\ell)\cosh\tfrac\ell2$）。本文定理 6(a)：$m_1=\tfrac12m_0^{2}+\sum_\rho|\hat N(\gamma_\rho)|^{2}$（**零点侧**）。两式相等 $\iff$ (EF) 用于 $g=N\star N^{*}$：
$$\sum_\rho|\hat N(\gamma_\rho)|^{2}=\underbrace{\tfrac12m_0^{2}}_{\hat g(\pm i/2)\text{ 抵消后的净极点项}}+\underbrace{\tfrac1{2\pi}\int|\hat N|^{2}\Theta_{\rm arch}}_{\mathcal E_{\rm arch}(N)-C_0m_0}-\underbrace{2\sum_nc_nG_N(\ell_n)}_{\text{素数项}}.$$
（注意极点项的符号：$\Pi(N,N)=-\tfrac12m_0^{2}$ 出现在 $QW_\lambda$ 里，移项后零点和 $=m_1-\Pi(N,N)$。）同样 $m_2$ 的二次多项式（`route-a/legacy/attempts/finite/moment-certificates.md` (c)）$=\tfrac12m_0m_1+\sum_\rho\hat h\hat N(-\cdot)$、$m_3$ 的三次多项式 $=\tfrac12m_1^{2}+\sum_\rho\hat h\hat h(-\cdot)$。**结论**：在 $m_j$ 上，「素数权 $c_n$」与「零点集」这两种输入的对应**不多不少就是显式公式**——没有额外的信息论内容；D2 若要供定理，供的只能是关于零点集本身的陈述（§5.3），或关于 $\rho_N$ 的增长律（`A-MOMENT-GROWTH`）。§4.1 用 $10^{5}$ 个零点把这个等式核到尾界之内（$m_1$：$1$–$5\times10^{-5}$）。

### 3.4 「算术在哪里」的精确形状

把三轮的结果并排：**素数侧**（`route-a/legacy/attempts/finite/moment-certificates.md`）——$m_1$ 的 $93\%$、$m_2$ 的 $41\%$ 来自单个原子 $c_2$（$\lambda^{2}=2.44$）；**零点侧**（本文 §4.1）——$m_1-\tfrac12m_0^{2}$ 的 $33\%$ 来自第一个零点、$66\%$ 来自前 10 个、$89\%$ 来自前 100 个（$\lambda^{2}=2.5$）。两种读法描述同一个数。控制对象（§0.5）在素数侧是「原子在 $\log2.2$」，在零点侧**不存在**。所以 A1(ii) 的算术依赖性可以这样精确表述：**它是关于 $\zeta$ 零点集 $\{\gamma\}$ 的一条陈述（推论 4 的框架下界比较），而该零点集经 (EF) 等价于素数分布**；任何只使用 (i) 计数函数 $N(T)$、(ii) $|\operatorname{Re}\rho-\tfrac12|\le\tfrac12$、(iii) 对称性的论证都对「与 $\zeta$ 有同样计数函数的任意对称点集」逐字成立——**这是零点侧的算术盲类**，它在零点侧扮演 $\mathcal B_a$ 在素数侧的角色。A1(ii) 在这个类上是否为假，本文没有检验（它需要造一个「假零点集」并按 (EF) 反解其素数侧），登记为 `theorem_eighty_one`（低优先级；见 §7）。

---

## 4. 数值（P4.1 的数值部分；全部 `NUM`）

### 4.0 零点表：来源与校验

沙盒无法访问 Odlyzko 的表与 LMFDB（代理拒绝），前 $10^{5}$ 个零点在会话内由**两种独立方法**算出（`route-a/legacy/attempts/zeros/explicit-formula--zeros.py`，记录 `route-a/legacy/attempts/zeros/explicit-formula--zeros-log.out.txt`）：**方法 A**（批量）——向量化 Riemann–Siegel $Z(t)$（Gabcke／Edwards 修正项 $C_0$–$C_3$，$\psi(p)$ 的导数由 mpmath 泰勒系数在 4001 点制表），网格步长（平均间距）$/96$ 上找变号、二分到 $10^{-10}$，对无变号的 $|Z|$ 局部极小做 $512$ 倍细扫（近切零点）；**方法 B**（参照）——`mpmath.zetazero(n)`（独立代码路径），用于 $n\le1500$ 的全部零点与其上每第 250 个指标（395 个），每个被查指标必须与方法 A 相符到 $10^{-7}$（漏掉或多出一个零点会移动其后全部指标而被抓到）。结果：$Z$ 与 `mpmath.siegelz` 在 40 个随机高度相差 $\le8.4\times10^{-9}$；395 个指标全部相符，最大差 $7.2\times10^{-9}$，无需修补；$\gamma_{10^{5}}=74920.827498994$；最小间距 $0.014702$（$n=95248$）。文件 `route-a/legacy/attempts/zeros/explicit-formula--zeros.out.txt`（每行一个 $\gamma_k$，12 位），**sha256 = `9768420f7e950b7126b2527bc8d4310ce6eef7a41a48523a401b5ab02d99d415`**。⚠️ 第一次运行用步长 $/16$ 在 $n\approx4\times10^{4}$ 前漏掉了零点（$\gamma_{10^{5}}$ 偏差 $8.1$），被方法 B 的对表当场抓到——两法规则这次抓的又是**实现**错误。

### 4.1 $m_1$：素数侧闭式 vs 零点侧（定理 6(a)；`route-a/legacy/attempts/zeros/explicit-formula--explicit.py`）

**表 4.1（$m_1^{(K)}=\tfrac12m_0^{2}+32\sum_{k\le K}B(\gamma_k)^{2}$ 对引擎 M 的 256 位闭式；末列为引理 3 的无条件尾界 $e^{a}V(N)^{2}\tau_K$）**

| $\lambda^{2}$ | $m_1$（闭式） | $K=10$ | $K=10^{3}$ | $K=10^{4}$ | $K=10^{5}$ | $m_1-m_1^{(10^{5})}$ | 尾界 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.0 | 0.0078812380 | 0.0038457 | 0.0075585 | 0.0078197 | 0.0078710 | $+1.02\times10^{-5}$ | $3.6\times10^{-5}$ |
| 2.3 | 0.0211129055 | 0.0140835 | 0.0206069 | 0.0210181 | 0.0210974 | $+1.55\times10^{-5}$ | $5.7\times10^{-5}$ |
| 2.5 | 0.0256623741 | 0.0175742 | 0.0250475 | 0.0255473 | 0.0256435 | $+1.89\times10^{-5}$ | $7.4\times10^{-5}$ |
| 4.5 | 0.0969102366 | 0.0754190 | 0.0952057 | 0.0965909 | 0.0968579 | $+5.23\times10^{-5}$ | $3.1\times10^{-4}$ |

四点的差都为正（缺的是线上零点的非负项）且在尾界之内——(EF) 的常数与符号（$-\log\pi$、$\operatorname{Re}\psi(\tfrac14+\tfrac{it}2)$、极点项 $\tfrac12m_0^{2}$、素数项的负号）由此得到独立检验。**零点部分 $m_1-\tfrac12m_0^{2}$ 的分布**：第一个零点承载 $9.7\%$（$2.0$）、$34.5\%$（$2.3$）、$32.8\%$（$2.5$）、$3.1\%$（$4.5$）；前 10 个 $46$–$66\%$；前 100 个 $82$–$89\%$；$10^{5}$ 个 $99.86$–$99.92\%$。$h$ 的闭式（float64）对引擎 M 逐点 $\le6.6\times10^{-14}$。

### 4.2 $h$ 逐点、$m_2$（推论 5、定理 6(b)）

高斯光滑（$\sigma=2\times10^{-4}$）的零点和 $\tfrac{m_0}2N(x)+\sum_{k\le10^{5}}e^{-\gamma_k^{2}\sigma^{2}/2}8B(\gamma_k)\sin(\gamma_kx)$ 对闭式 (0.1) 在 $|x|\le0.98a$ 的约 195 个点上（去掉断点的 $8\sigma$ 邻域）：最大差 $3.5$–$7.4\times10^{-5}$，中位差 $0.7$–$1.4\times10^{-7}$。**素数原子造成的 $h$ 的跳跃由零点和重建**（在 $\pm6\sigma$ 处读值）：$\lambda^{2}=2.5$ 处跳跃 $0.22560$ 对闭式 $0.22652$（$=c_2N(a)$）；$\lambda^{2}=4.5$ 的三个跳跃 $0.3727/0.4844/0.2684$ 对 $0.3773/0.4883/0.2668$（$=c_2N(a),c_3N(a),c_4N(a)$）。

$m_2^{(K)}=\tfrac12m_0m_1+\sum_{k\le K}8B(\gamma_k)H_s(\gamma_k)$，$H_s(\gamma)=2\int_0^{a}h\sin(\gamma x)dx$（$\gamma\le4000$：分段 Gauss–Legendre $+$ 端点对数奇性的 Si／Ci 闭式；$\gamma>4000$：$O(1/\gamma)$ 的端点／跳跃项 $+$ 精确对数部分，两式在 $\gamma\approx4000$ 处相差 $\le1\%$；$\gamma_1,\gamma_{10},\gamma_{100},\gamma_{1000}$ 处与 mpmath 求积 7 位一致）：$K=10^{3},10^{4},10^{5}$ 的差 $1.06\times10^{-3},2.60\times10^{-4},5.32\times10^{-5}$（$2.0$）；$2.10\times10^{-3},5.01\times10^{-4},1.01\times10^{-4}$（$2.5$）；$6.0\times10^{-3},1.42\times10^{-3},2.84\times10^{-4}$（$4.5$）——以 $\log^{2}T/T$ 收敛（$K$ 增 10 倍差缩 $4$–$5$ 倍），与 $|\hat h\hat N|\sim\log\gamma/\gamma^{2}$ 一致。**$m_2$ 的零点和没有像 $m_1$ 那样的显式尾界**（需要 $\hat h$ 在带上的显式常数，引理 2(b) 的 $C_h$ 本文未算成数字），故只报收敛。

### 4.3 扇区矩阵元（推论 4）

`route-a/legacy/attempts/zeros/explicit-formula--sampling.py`：arb 引擎（`A-SECTOR-STRUCTURE` 的闭式，含极点项）的 $\mathsf M^{\pm}_{nm}$ 对 $2\sum_{k\le10^{5}}s_n(\gamma_k)s_m(\gamma_k)$（奇）、$2\sum t_nt_m$（偶）。奇扇区 $(1,1),(1,2),(3,5)$：五个 $\lambda^{2}$ 上差 $\le2\times10^{-11}$（$\hat f_n\sim\gamma^{-2}$，尾 $\sim T^{-3}$）；偶扇区 $(0,0),(0,1),(1,1),(2,4)$：差 $0.6$–$2.7\times10^{-4}$，全部同号（尾 $\sim\log T/T$，$\hat g_n\sim\gamma^{-1}$）。例：$\lambda^{2}=2.5$，$\mathsf M^{-}_{11}=+0.005849$（两侧一致到 $5\times10^{-13}$），$\mathsf M^{+}_{00}=0.079057$ 对 $0.078960$。

### 4.4 Ritz 基态在零点上的采样：宇称差由哪些零点承载

对 $\lambda^{2}\in\{2.0,2.5,3.0,4.0,4.5\}$，取 $\mathsf M^{\pm}$ 在 $E_{160}$ 上（`route-a/legacy/attempts/finite/refined-tails-window.md` arb 引擎的 100 位矩阵元，中点）的最低本征向量 $w_1$（偶）、$w_2$（奇），mpmath 40 位对角化；Rayleigh 商 $=\bar\epsilon_{1,2}$ 的平凡 Ritz 上界（与 `route-a/legacy/attempts/finite/refined-tails-window.md` 表 9.1 的 plain 值相符）。由定理 1，$\langle w,\mathsf M^{\pm}w\rangle=\sum_\rho|\hat w(\gamma_\rho)|^{2}$（线上零点）；$S_K:=2\sum_{k\le K}|\hat w(\gamma_k)|^{2}$。

**表 4.2（$S_K/\langle w,\mathsf Mw\rangle$；「gap」列为 $(S_K(w_2)-S_K(w_1))/(\bar\epsilon_2-\bar\epsilon_1)$）**

| $\lambda^{2}$ | 扇区 | Rayleigh | $w(a)$ | 最大项的 $k$ | $K=1$ | $K=5$ | $K=10$ | $K=100$ | $K=10^{3}$ | $K=10^{5}$ | Rayleigh$-S_{10^{5}}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2.0 | 偶 | $1.330\times10^{-3}$ | $+5.6\times10^{-2}$ | 2,3,5 | 0.046 | 0.693 | 0.804 | 0.963 | 0.993 | 0.99978 | $+2.9\times10^{-7}$ |
| 2.0 | 奇 | $7.425\times10^{-2}$ | 0 | 2,1,4 | 0.260 | 0.651 | 0.772 | 0.949 | 0.996 | 1.00000 | $+1.4\times10^{-9}$ |
| 2.0 | gap | $7.292\times10^{-2}$ | | | 0.264 | 0.650 | 0.771 | 0.948 | 0.996 | 1.000 | |
| 2.5 | 偶 | $1.027\times10^{-5}$ | $-7.8\times10^{-3}$ | 4,3,5 | 0.001 | 0.404 | 0.605 | 0.923 | 0.984 | 0.99948 | $+5.3\times10^{-9}$ |
| 2.5 | 奇 | $1.727\times10^{-3}$ | 0 | 3,4,6 | 0.013 | 0.489 | 0.728 | 0.942 | 0.999 | 1.00000 | $+2.2\times10^{-11}$ |
| 2.5 | gap | $1.717\times10^{-3}$ | | | 0.014 | 0.490 | 0.728 | 0.942 | 0.999 | 1.000 | |
| 3.0 | 偶 | $5.543\times10^{-8}$ | $+5.7\times10^{-4}$ | 5,6,4 | 0.000 | 0.244 | 0.495 | 0.924 | 0.983 | 0.99946 | $+3.0\times10^{-11}$ |
| 3.0 | 奇 | $1.558\times10^{-5}$ | 0 | 5,4,6 | 0.000 | 0.487 | 0.656 | 0.911 | 0.998 | 1.00000 | $+2.6\times10^{-13}$ |
| 3.0 | gap | $1.553\times10^{-5}$ | | | 0.000 | 0.488 | 0.656 | 0.911 | 0.998 | 1.000 | |
| 4.0 | 偶 | $7.586\times10^{-13}$ | $+2.9\times10^{-6}$ | 10,9,11 | 0.000 | 0.000 | 0.419 | 0.881 | 0.968 | 0.99898 | $+7.8\times10^{-16}$ |
| 4.0 | 奇 | $5.066\times10^{-10}$ | 0 | 9,10,8 | 0.000 | 0.002 | 0.362 | 0.878 | 0.998 | 1.00000 | $+9.8\times10^{-18}$ |
| 4.0 | gap | $5.059\times10^{-10}$ | | | 0.000 | 0.002 | 0.362 | 0.878 | 0.998 | 1.000 | |
| 4.5 | 偶 | $2.899\times10^{-15}$ | $-2.3\times10^{-7}$ | 13,16,12 | 0.000 | 0.000 | 0.084 | 0.836 | 0.951 | 0.99840 | $+4.6\times10^{-18}$ |
| 4.5 | 奇 | $2.914\times10^{-12}$ | 0 | 10,11,9 | 0.000 | 0.000 | 0.225 | 0.869 | 0.998 | 1.00000 | $+6.2\times10^{-20}$ |
| 4.5 | gap | $2.911\times10^{-12}$ | | | 0.000 | 0.000 | 0.225 | 0.869 | 0.998 | 1.000 | |

读法：(1) 每个部分和都**从下方**逼近 Rayleigh 商，余量与 $w(a)$ 的尾 $\sim4w(a)^{2}\log T/(\pi T)$ 同阶（偶）或 $\sim T^{-3}$（奇：$f_n(\pm a)=0$）——这是在 Platt–Trudgian 高度以下无线外零点的前提下对定理 1 的又一次检验（无条件地，引理 3 给 $|{\rm Rayleigh}-S_{10^{5}}|\le e^{a}V(w)^{2}\tau_{10^{5}}\approx10^{-3}$，比观测余量大 $10^{4}$–$10^{15}$ 倍，见注 2.1）。(2) **宇称差 $\epsilon_2-\epsilon_1$ 的载体**：$\lambda^{2}=2.0$ 时第一个零点已承载 $26\%$、前 10 个 $77\%$；随 $\lambda$ 增大载体向高处移动——$4.5$ 时前 5 个零点承载 $<10^{-4}$、前 10 个 $23\%$、前 100 个 $87\%$、前 1000 个 $99.8\%$。「第一个零点 $14.13$ 对 $1/a$」的比较在 $\lambda^{2}\le4.5$ 上**不是**主导：主导的是 $\sin(a\gamma)$ 的节点结构（$\gamma=k\pi/a$）与基态的变换 $R_w(\gamma)$ 在零点处的消失。(3) **偶基态的端点值** $w_1(a)=5.6\times10^{-2},-7.8\times10^{-3},5.7\times10^{-4},2.9\times10^{-6},-2.3\times10^{-7}$——与 $\sqrt{\epsilon_1}=3.6\times10^{-2},3.2\times10^{-3},2.4\times10^{-4},8.7\times10^{-7},5.4\times10^{-8}$ 同步下落（§5.3 的机制：$\hat w_1(\gamma)\approx2w_1(a)\sin(a\gamma)/\gamma$ 在零点上必须 $\lesssim\sqrt{\epsilon_1}$）。这是本文数值部分最有结构意义的读数：**A1(ii) 的宇称差在零点语言里表现为偶基态被迫在端点消失、而奇基态在此基里天然消失，两者在零点集上的采样能量之比就是 $\epsilon_2/\epsilon_1$。**

---

## 5. $\lambda$-一致性的形状（P4.3；`NUM`／`OPEN`，不登记为定理）

### 5.1 42 个格点证书的经验律（`route-a/legacy/attempts/zeros/explicit-formula--laws.py`，输出 `route-a/legacy/attempts/zeros/explicit-formula--laws.out.txt`）

数据：`route-a/legacy/attempts/finite/block-lower-bound.md` 24 点（$\lambda^{2}\in[1.3,3.0]$）、`route-a/legacy/attempts/finite/refined-tails-window.md` 11 点（$[2.0,4.5]$）、`route-a/legacy/attempts/finite/moment-certificates.md` 7 点（$[2.3,2.448]$）；每点取**认证过的**界：$\bar\epsilon_1$（两种上界中较紧者）、$\underline\epsilon_2$、$\underline\alpha_2$、$\underline{\lambda_2(\mathsf M^{+})}$，同一 $\lambda^{2}$ 有两轮时取 `route-a/legacy/attempts/finite/refined-tails-window.md`（更紧）。**不重算任何证书。**

**表 5.1（节选；完整表见输出文件）**

| $\lambda^{2}$ | $\bar\epsilon_1$ | $\underline\epsilon_2$ | $\underline\alpha_2$ | $\underline{\lambda_2(\mathsf M^{+})}$ | $\epsilon_2/\epsilon_1$ | $\alpha_2/\epsilon_2$ | $R_1=\frac{m_0}{2(\underline\alpha_2-\bar\epsilon_1)}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.0 | $1.329\times10^{-3}$ | $7.286\times10^{-2}$ | $8.470\times10^{-2}$ | $6.606\times10^{-1}$ | 55 | 1.16 | 0.167 |
| 2.5 | $1.026\times10^{-5}$ | $1.675\times10^{-3}$ | $2.008\times10^{-2}$ | $7.643\times10^{-2}$ | 163 | 12.0 | 1.61 |
| 3.0 | $5.533\times10^{-8}$ | $1.463\times10^{-5}$ | $1.498\times10^{-2}$ | $1.458\times10^{-3}$ | 264 | 1024 | 3.74 |
| 3.4 | $6.854\times10^{-10}$ | $2.482\times10^{-7}$ | $1.702\times10^{-3}$ | $4.864\times10^{-5}$ | 362 | 6859 | 45.7 |
| 3.8 | $7.477\times10^{-12}$ | $4.585\times10^{-9}$ | $5.359\times10^{-5}$ | $1.148\times10^{-6}$ | 613 | 11690 | 1892 |
| 4.0 | $7.680\times10^{-13}$ | $4.256\times10^{-10}$ | $1.003\times10^{-5}$ | $1.532\times10^{-7}$ | 554 | 23555 | — |
| 4.5 | $2.961\times10^{-15}$ | $2.254\times10^{-12}$ | $6.720\times10^{-8}$ | $9.744\times10^{-10}$ | 761 | 29822 | — |

**经验律（$\lambda^{2}\ge2$，最小二乘于 $\log$）：**
$$\log\bar\epsilon_1\approx12.19-8.65\lambda^{2}-0.33\lambda^{4}\ (\text{最大残差 }0.18),\qquad\log\underline\epsilon_2\approx11.84-5.85\lambda^{2}-0.62\lambda^{4}\ (0.42),$$
$$\log\underline{\lambda_2(\mathsf M^{+})}\approx4.83+0.37\lambda^{2}-1.36\lambda^{4}\ (0.52),\qquad\log\underline\alpha_2\approx-16.88+12.03\lambda^{2}-2.66\lambda^{4}\ (1.00),\qquad\log\frac{\epsilon_2}{\epsilon_1}\approx2.49+0.95\lambda^{2}.$$
每 $\Delta\lambda^{2}=0.2$：$\bar\epsilon_1$ 缩 $8$–$12$ 倍（$2.5$–$4.5$；用户记忆中的「约 15 倍」偏高，$[1.3,2.0]$ 段只有 $3$–$8$ 倍），$\underline\epsilon_2$ 缩 $7$–$10$ 倍。**三条读数**：(1) $\epsilon_2/\epsilon_1$ 只以 $e^{0.95\lambda^{2}}$ 增长——比两者各自的衰减慢得多，A1(ii) 的裕量是两个超指数小量之比的**缓慢**增长；(2) $\alpha_2$ 在 $[2.3,2.9]$ 有平台（$0.0198$–$0.0247$，`A-PRIME-BLOCK-WARN` 的图像：素数项把奇谱底钉住），$\lambda^{2}\ge3$ 后超指数下落（$-2.66\lambda^{4}$），比 $\epsilon_1$ 快——外推不可信（$\alpha_2\ge\epsilon_2>\epsilon_1$ 恒成立），只说明 $\alpha_2$ 与 $\epsilon_1$ 的差距 $\alpha_2/\epsilon_1=2\times10^{7}$（$4.5$）不是稳定的量；(3) 历史记录的 $k=1$ 判别式 $R_1=\frac{m_0}{2(\alpha_2-\epsilon_1)}$ 从 $\lambda^{2}=2.31$ 起 $>1$，到 $3.8$ 达 $1.9\times10^{3}$：**Birman–Schwinger 判据 $g(\epsilon_1)=\frac12\int\frac{d\rho_N(\mu)}{\mu-\epsilon_1}<1$ 之所以仍成立，是因为 $\rho_N$ 在谱底 $\alpha_2$ 附近的质量 $\lesssim m_0/R_1$，即 $10^{-3}m_0$ 以下**——奇极点向量 $N$ 与 $QW_0^{-}$ 的低端本征函数几乎正交。矩层级 $k=2$ 在 $2.4484$ 饱和（表 10.1 的 $s_1=\tilde m_2/\tilde m_1$ 从 $1.42$ 降到 $1.20$，$w_0/m_0$ 从 $0.71$ 到 $0.67$）正是这个「质量在高处」的二阶近似耗尽之处。

### 5.2 最小陈述

**(MS)** 对一切 $\lambda>1$：$\epsilon_1(\lambda)<\alpha_2(\lambda)$ 且 $g_\lambda(\epsilon_1(\lambda))<1$。

这是 `A-BS-UNCONDITIONAL` 的两个子句对 $\lambda$ 取全称——按该定理它**等价于** A1(ii) 对一切 $\lambda$，所以「最小」的含义是：任何「对一切 $\lambda$ 的分析纲领」不多不少要证这两个数的次序，别无捷径（宇称分解、盲平面、矩层级都是它的改写）。表 5.1 说两个子句的**承重估计随 $\lambda$ 换位**：$\lambda^{2}\lesssim3$ 时 $\alpha_2\gg\epsilon_1$、$g(\epsilon_1)\approx g(0)=\frac12\langle N,(QW_0^{-})^{-1}N\rangle=\frac12m_{-1}$，A1(ii) 几乎就是 $\rho_N$ 的**负一阶矩** $m_{-1}<2$；$\lambda^{2}\gtrsim4.7$ 后（按 §5.1 的拟合外推，不可靠）$\alpha_2^{2}\ll\epsilon_1$，$g(\epsilon_1)-g(0)$ 不再可忽略，第一子句与第二子句同时承重。一个**充分**的一致陈述：

**(MS′)** 存在 $c>0$ 使对一切 $\lambda$：$\epsilon_1\le(1-c)\alpha_2$，且 $\rho_N\bigl([\alpha_2,\alpha_2+\Delta]\bigr)\le\frac{c\,\Delta}{m_0}\cdot m_0$——即 $\rho_N$ 在谱底的 $\Delta$-邻域内的质量与 $\Delta$ 同阶（无原子、无集中）。

（因为 $g(\epsilon_1)\le\frac12\int\frac{d\rho_N}{\mu-(1-c)\alpha_2}$，把 $[\alpha_2,\infty)$ 按二进制尺度分层估计即得 $g<1$ 的充分条件；本文不追求最优形式。）实测 $\rho_N$ 的集中度由 $R_1$ 表征（§5.1(3)），(MS′) 在窗口内成立但**未证**。

### 5.3 零点语言

由推论 4，在 RH（或线上零点）读法下 $\epsilon_1=\min_{w\ \text{偶}}\frac{\sum_\gamma|\hat w(\gamma)|^{2}}{\|w\|^{2}}$、$\epsilon_2=\min_{w\ \text{奇}}\frac{\sum_\gamma|\hat w(\gamma)|^{2}}{\|w\|^{2}}$，$w\in PW_a$ 型（支撑在 $I$）。**(MS-zero)**：对一切 $a>0$，**偶** $PW_a$ 函数在 $\zeta$ 零点集 $\{\gamma\}$ 上的最小采样能量严格小于**奇**的。表 5.1 的 $\epsilon_2/\epsilon_1\approx e^{0.95e^{2a}}$ 说这个次序随 $a$ 以双指数拉开，而 §4.4 说这个能量由前几十个零点承载（$\lambda^{2}\le4.5$）。`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §7 的「零点间距、第一个零点 $14.13$ 与 $1/a$ 的比较」在这里的精确形式是：$\hat w(\gamma)=\sin(a\gamma)\cdot R_w(\gamma)$（推论 4 的公共因子），偶基态 $w_1$ 必须使 $|R_{w_1}(\gamma_k)|$ 在**所有**零点上都 $\lesssim\sqrt{\epsilon_1}$，而 $R_w(\gamma)\to2w(a)/\gamma$——**因此偶基态的端点值必须像 $\sqrt{\epsilon_1}$ 一样小**（§4.4 实测：$w_1(a)=5.6\times10^{-2},7.8\times10^{-3},5.7\times10^{-4},2.9\times10^{-6},\dots$ 于 $\lambda^{2}=2.0,2.5,3.0,4.0$），奇函数在此基里自动为零。这就是 `CCM25-L7.3`「$\hat k_\lambda\to\Xi$」在有限 $\lambda$ 的影子：基态的变换在零点上几乎消失。**本文不试图证 (MS)、(MS′) 或 (MS-zero)。**

---

## 6. 阶段 5：对抗式复核（三名互不可见的复核者；机器部分在 `route-a/legacy/attempts/zeros/explicit-formula--review.py`，输出 `route-a/legacy/attempts/zeros/explicit-formula--review.out.txt`、`route-a/legacy/attempts/zeros/explicit-formula--review.json`）

**对象**：`A-WINDOW-CERTIFIED`、`A-FINITE-N-INSTANCES`、`A-POLY-RITZ-UPPER`、`A-audit_two-CERTIFIED`（`THM-CA`）及其 `THM` 输入 `A-SECTOR-STRUCTURE`、`A-CORNER-NORM`、`A-BLOCK-LOWER-BOUND`、`A-REFINED-FAR-TAIL`、`A-AUGMENTED-BLOCK-BOUND`、`A-EXTRA-MODE-LEMMA`、`A-G-REPRESENTATION`、`A-SECTOR-MONOTONE-K`、`A-AN-CLOSED-FORM`、`A-M1-M2-CLOSED-FORMS`。**方法**：按 `arXiv:2608.13637` 附录 B，三名复核者各领一种失效模式，各自只拿到自足的命题摘要、脚本与证书文件，互不知道彼此的结论；每人先写清单再执行，结论只有「无改变」「登记（不降级）」「降级」三种。**总结论：无状态改变；登记四项（`theorem_seventy_eight`–`theorem_eighty_one`）；`theorem_seventy_four` 结清。**

### 6.1 复核者 audit_one（严格性）

| 检查 | 做法 | 结果 |
| --- | --- | --- |
| `acb_calc_integrate` 的解析性前提 | 读 `route-a/legacy/attempts/finite/refined-tails-window.md` `h_integral`／`_integrand_factory`（$u^{-k}/(\theta(au)-\kappa)$，$\theta$ 由 digamma 解析延拓）与 `route-a/legacy/attempts/finite/moment-certificates.md` 引擎 M 的 `h`（`log(analytic=an)`）。Arb 的 Gauss–Legendre 误差界要求被积函数在子区间外的椭圆内解析、否则返回非有限球：`route-a/legacy/attempts/finite/refined-tails-window.md` 的被积函数只在 digamma 的极点与 $\theta=\kappa$ 处非解析，两处的球算术求值自动非有限（除以含零的球／含极点的 digamma），整数幂 `u**k` 无分支；`route-a/legacy/attempts/finite/moment-certificates.md` 显式传 `analytic` 给对数，端点支点用几何细分＋引理 T 的球，其余奇点离实轴 $\ge\pi$（$W$ 的 $\operatorname{artanh}$ 在 $e^{-u/2}=\pm1$、$\arctan$ 在 $\pm i$；$\Phi$ 的对数在 $Z=-1,\pm i$——距离 $\pi$ 或 $2\pi$，复核者逐个核对） | ✓ 无缺口 |
| 引理 C／E 的常数 | 15 个高度上数值核 $\Theta''\le-t^{-2}+6t^{-3}$、$\Theta'''\ge2t^{-3}-20.4t^{-4}$（最大违反量 $-9.4\times10^{-14}$、$+8.0\times10^{-18}$，即不违反）；7 个高度核引理 E（$-1.2\times10^{-10}$） | ✓ |
| 引理 EM、A | $\max_{[0,1]}|B_3|=\frac1{12\sqrt3}$，$\frac1{3!}\cdot\frac1{12\sqrt3}=\frac1{72\sqrt3}$ ✓；Abel 三次的余项 $\le\sum\Delta^{3}h/|\rho-1|^{3}=\Delta^{2}h_{M+1}/|\rho-1|^{3}$ ✓（$\Delta^{r}h\ge0$ 由引理 H） | ✓ |
| 引理 T 的常数 | 在 $x=a-10^{-k}$（$k\le29$）核 $|h|\le B_0+\frac{N(a)}2\log\frac1{a-x}$：$\lambda^{2}=2.44$ 余量 $\ge10.2$、$4.5$ 余量 $\ge22.8$（界很松，正确方向） | ✓ |
| 边角算子范数 | `certify_T_norm` 在 $L=\log2,\log4.5$ 重跑：$t=1.5721004336$，前 300 行的行和最大值 $1.533083$／$1.543163$，**第二实现**（float64 行和＋解析尾）给同样的 $1.533083$／$1.543163$（到 $2\times10^{-16}$）；决定性的解析项 $\gamma_{301}\frac\pi2\sqrt{1+\frac1{602}}=1.5721004$ 手算相符 | ✓（`A-CORNER-NORM` 的行和部分此前只有一份实现，现有两份） |
| 引理 X（`route-a/legacy/attempts/finite/block-lower-bound.md` 的补救） | 重新推导：$\hat{\mathcal T}$ 限制到「新坐标 $=0$」即 $\widetilde{\mathcal T}$，极小极大给 $\lambda_k(\hat{\mathcal T})\le\lambda_k(\widetilde{\mathcal T})$；重复计数的证书是 $\hat{\mathcal T}$ 的 Haynsworth 计数（复元块「对角＋秩一」正定条件相同），故证 $\lambda_k(\hat{\mathcal T})\ge\mu\Rightarrow\lambda_k(\widetilde{\mathcal T})\ge\mu$。**方向正确** | ✓ |
| `float` 上端的舍入吸收 | python-flint 0.9.0 的 `float(arb)`／`float(arf)` 是**就近**舍入（实测 $\mathrm{float}(\overline{1/3})<\overline{1/3}$）。`count_negative_upper` 的 Gershgorin 端点 `lo`／`hi` 与 `ritz_from_components` 的上界都经 `float`，故第 8–9 轮**报告的**上界可能比严格上端低 1 ulp（相对 $2^{-53}$），分支合并的比较也在 float 上做。`route-a/legacy/attempts/finite/moment-certificates.md` 做了 $2^{-40}$ 膨胀。**本文件用定向舍入（`math.nextafter` 直到 $\ge$ 严格上端）与精确 arb 比较在三个格点重算**：$\lambda^{2}=2.5$（$\epsilon_2$，$\mu=1.6750\times10^{-3}$）、$3.0$（$\lambda_2(\mathsf M^{+})$）、$4.5$（$\epsilon_2$）——惯性计数 $0/1/0$ 与文件相同、分支相同；$\bar\epsilon_1$ 的定向舍入上界与文件值之比 $1+1.65\times10^{-16}$（$2.5$）、$1+0$（$4.5$）。粘合裕量 $\ge3.19$（`route-a/legacy/attempts/finite/block-lower-bound.md`）、$\ge36$（`route-a/legacy/attempts/finite/refined-tails-window.md`），有限 $N$ 证书的分离裕量 $\ge10^{2}$ | **形式缺口，不承重**；登记 `theorem_seventy_nine`（建议：把两处 `float` 换成定向舍入，本文件的 `count_negative_strict`／`to_float_up` 可直接用） |
| 试验函数在定义域内 | Fourier 增广 Ritz：$E_N\oplus\mathrm{span}\{\xi\}$ 是有限 Fourier 和 ✓；多项式 Ritz：Legendre 多项式 $\in H^{1}(I)$，定理 G 只需 $H^{1}$ ✓；块下界不需要试验函数（Schur 补），算子恒等式用 `CCM25-P3.3` 的形式核心 ✓ | ✓ |

### 6.2 复核者 audit_two（簿记）

| 检查 | 结果 |
| --- | --- |
| 状态传播（`hyp` 逐字扫描） | `history/corpus-audit_thirty/toolchain/90-validate.py` 通过；四条 `THM-CA` 记录的 `hyp` 只点名 `THM` 记录与证书本身。**但** `A-audit_two-CERTIFIED` 的 **`dep` 闭包**（47 条）含 `A-SINGLE-POLE-CRITERION`（`THM-COND`）、`CCM25-T5.10`／`CCM25-L5.4`（`THM-COND`）、`CCM25-GAP1`／`A-GAP-ND`（`OPEN`）与两条 `NUM`（经 `A-MOMENT-HIERARCHY`→`A-BS-WINDOW`→…）；`A-FINITE-N-INSTANCES` 的闭包含 `CCM25-T5.10`。**判定**：这些是**溯源**（`dep` 记录题材与来源，`history/corpus-audit_thirty/toolchain/90-validate.py` 的 theorem_thirty_two 判据只扫 `hyp`）——`A-MOMENT-HIERARCHY` 的充分性半边只以 `A-BS-UNCONDITIONAL` 为前提（其 `hyp` 明写）；`A-FINITE-N-INSTANCES` 是关于 `CCM25-T5.10` 假设的实例。不降级；建议在两条记录的 `note` 写明「premises = `hyp`，`dep` 含溯源」（本文件已加） |
| 承重数字的两引擎来源 | $\bar\epsilon_1$：arb 增广 Ritz／引擎 D float64／多项式 Ritz（第三条路）；$\underline\epsilon_2,\underline\alpha_2,\underline{\lambda_2(\mathsf M^{+})}$：arb E2／引擎 D（逐元＋惯性）；$m_1$：闭式 (3.2)／$\langle N,h\rangle$ 积分／D3；$m_2$：arb 分段 GL／tanh-sinh／D3；$R_2$：arb／mpmath；$t$：arb 行和（本文件补第二实现）；零点表：Riemann–Siegel numpy／mpmath。**本文件新增**：$m_1,m_2$ 与扇区矩阵元各多了一条与前三条**方法上无关**的路——零点和（§4） | ✓ |
| `A-ENGINE-WTAIL-WARN` 型截断 | arb 引擎的 $k$-级数带严格几何尾（`etail`）；引擎 M 用闭式无级数；引擎 D 的远尾估计不承重。本文件的零点和是截断的：$m_1$ 与矩阵元有引理 3 的无条件尾界，$m_2$ 与 $h$ 逐点只有经验收敛（§4.2 已写明）。第一次零点扫描（步长 $/16$）漏零点被两法对表抓到（§4.0）——**第五次生效** | ✓（登记在 `A-ENGINE-WTAIL-WARN` 的注） |
| 表与文件 | `route-a/legacy/attempts/finite/block-lower-bound.md` 表 6.2（96 项）、`route-a/legacy/attempts/finite/refined-tails-window.md` 表 9.1（55 项）、`route-a/legacy/attempts/finite/moment-certificates.md` 表 10.1（7 项 $R_2$）逐项对 jsonl：**0 处不符** | ✓ |
| `theorem_seventy_four` | $\bar G(\mu)$ 的惯性用 **mpmath 区间算术**独立重算（Sylvester 合同＋Gershgorin，第二份实现）：$\lambda^{2}=2.5$、$N=60$、$M=4000$，三张证书（$\epsilon_2$ 于 $\mu=0.00163$、$\alpha_2$ 于 $0.02006$、$\lambda_2(\mathsf M^{+})$ 于 $0.0763$）计数 $0/0/1$ 与 arb 相同，最低分支端点相同到打印位；$\|V^{\top}V-I\|_\infty\le1.1\times10^{-14}$。**结清**（限于惯性步；$\bar G$ 的矩阵元本身仍只有 arb 一份严格实现＋引擎 D 的 float 对表） | ✓ `theorem_seventy_four` 结清 |
| 控制对象两问 | `route-a/legacy/attempts/finite/block-lower-bound.md` §0.5／§6.3、`route-a/legacy/attempts/finite/refined-tails-window.md` §0.5(3)／§5.4、`route-a/legacy/attempts/finite/moment-certificates.md` §0.5、本文件 §0.5：四轮都跑了两问，都有脚本 | ✓ |

### 6.3 复核者 audit_three（外推）

| 检查 | 结果 |
| --- | --- |
| 粘合链从原始文件重算 | `route-a/legacy/attempts/finite/block-lower-bound.md` 24 点、23 个区间：全部成立，最小裕量 $3.19$（$[1.3,1.35]$）；`route-a/legacy/attempts/finite/refined-tails-window.md` $[3.0,4.5]$ 的 8 个区间：Fourier 与多项式两种上界**各自**成立，最小裕量 $36.2/36.1$ | ✓ |
| 单调性方向 | `A-SECTOR-MONOTONE-K`：$\lambda_k(\mathsf M^{\pm};\lambda)$ 非增（约束集随 $\lambda$ 增大）。粘合用 $\epsilon_1(\lambda)\le\epsilon_1(\lambda_i)$（$\lambda\ge\lambda_i$）与 $\epsilon_2(\lambda)\ge\epsilon_2(\lambda_{i+1})$、$\lambda_2(\mathsf M^{+};\lambda)\ge\lambda_2(\lambda_{i+1})$（$\lambda\le\lambda_{i+1}$）——两个方向都是「非增」的正确用法 | ✓ |
| 区间端点 | 证书在 IEEE 双精度 $\lambda^{2}$ 上；相邻网格值单调、把 $[\mathrm{fl}(1.3),4.5]$ 铺满；$\mathrm{fl}(1.3)=1.3000000000000000444<\rho=1.3247$ 由 `A-PLASTIC-WINDOW` 覆盖；$4.5$ 在二进制中精确 | ✓ |
| $\epsilon_1$ 的分辨率 | 证书只用 $\epsilon_1$ 的**上界**，其真值（可能更小、甚至符号未知）不进入；有限 $N$ 证书在 $4.4$、$4.5$ 的 $\epsilon_1^{(N)}$ 区间跨 $0$（$[-2.1\times10^{-14},4.2\times10^{-14}]$）但偶单性只需与次低分支（$\ge2.4\times10^{-9}$）分离 | ✓ |
| $4.5$ 端上界过量 | Fourier 增广 Ritz 的地板 $3\times10^{-14}$、多项式 $10^{-15}$；$\epsilon_2(5.0)\approx4\times10^{-14}$。窗口没有被外推到 $4.5$ 以外；§5.1 的经验律不用于任何结论 | ✓ |
| `route-a/legacy/attempts/finite/moment-certificates.md` 的逐点性 | $R_2$ 证书不粘合、不声称区间 | ✓ |
| 控制对象两问在每轮 | 同 audit_two | ✓ |

### 6.4 复核结论与登记

无降级、无升级。新登记：`theorem_seventy_eight`（本文引用的经典显式公式版本——Weil 1952／Barner 1981／Iwaniec–Kowalski 定理 5.12——与 Rosser 1941 的 $N(T)$ 显式界的编号与陈述未人工核；本文 §2.2 给了 (EF′) 的自足梗概，故风险低）；`theorem_seventy_nine`（第 8–9 轮引擎的 `float` 上端与 float 分支合并：形式缺口，裕量 $\ge3$；修法现成）；`theorem_eighty`（零点表由会话内两法产出、未与 Odlyzko／LMFDB 的公开表逐位对照；395 个指标与 mpmath 相符，风险低）；`theorem_eighty_one`（零点侧的控制对象未造，§3.4）。`theorem_seventy_four` 结清。

---

