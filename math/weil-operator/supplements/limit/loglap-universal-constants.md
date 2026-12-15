---
rev: 14
route: A
area: limit
records: [A-LOGLAP-ODD-UPPER-CA, A-LOGLAP-SCALING, A-LOGLAP-ODD-CONSTANT-NUM, BLOCKED-A-PARITY-ALTERNATION]
supersedes: []
outcome: ADVANCE
summary: 对数 Laplace 普适常数的复算与 (ALT) 阈值：$\mu_1^{+}$、$\mu_2^{+}$、$\mu_3^{+}$、$\mu_1^{-}$、$\mu_2^{-}$ 的外推值（`A-LOGLAP-ODD-CONSTANT-NUM`；`A-LOGLAP-SCALING` 的数值以此为准）；$\mu_1^{-}\le0.8665756$（`A-LOGLAP-ODD-UPPER-CA`）；宇称交替被真素数在 $\lambda^{2}\gtrsim2.65138$ 打掉（`BLOCKED-A-PARITY-ALTERNATION`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：mu_1^-(L_1)≤0.8665755676 的 Arb 上界；五个普适常数的大 N 外推及原错误值纠正；真素数宇称交替 ALT 的约 2.651377 阈值及 N=1920 检验 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 对数 Laplace 算子的普适常数与 (ALT) 阈值：复算、一条严格上界与一处外推

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 14，其中的状态标注与此不同时以此为准）
>
> - `A-LOGLAP-ODD-UPPER-CA` `THM-CA`
> - `A-LOGLAP-SCALING` `THM`
> - `A-LOGLAP-ODD-CONSTANT-NUM` `NUM`
> - `BLOCKED-A-PARITY-ALTERNATION` `WARN`

**用途**。`A-LOGLAP-SCALING` 把整条 $\lambda$-族的谱压成 $(-1,1)$ 上 $\mathcal L_1$ 的普适常数，并列出四个数值；`A-LOGLAP-ODD-CONSTANT-NUM` 给出另一组值，与前者在奇扇区相差 $2.7\times10^{-3}$，两值并列未定；`BLOCKED-A-PARITY-ALTERNATION` 用这些常数与有限 $N$ 的阈值。本文件复算五个常数，给 $\mu_1^{-}$ 一条球算术上界，并把 (ALT) 阈值推到 $N=1920$。

## CLAIM

> **命题 C1**（`NUM`，外推）。$\mu_1^{+}=-0.34400130$、$\mu_2^{+}=1.36370519$、$\mu_3^{+}=1.95445173$（各 $\pm5\times10^{-9}$），$\mu_1^{-}=0.86646014$、$\mu_2^{-}=1.70604850$（各 $\pm10^{-8}$）。偶三常数落在 `A-LOGLAP-ENCLOSURE` 的严格包络内；`A-LOGLAP-SCALING` 所列 $-0.34395$、$1.36381$、$1.95460$ 都在该包络**之外**，$0.86912$ 偏差 $2.66\times10^{-3}$。
> **命题 C2**（`THM-CA`）。$\mu_1^{-}\le0.8665755676$。于是 $0.86912$ 被严格排除；以 `A-LOGLAP-ENCLOSURE` 的 $\mu_2^{+}\ge1.3637038862$ 为前提，模型算子上 $\mu_2^{+}-\mu_1^{-}\ge0.4971283>0$，即 (ALT) 在模型算子上严格成立。
> **命题 C3**（`NUM`，外推）。真素数族的 (ALT) 阈值 $\lambda^{2}_{\rm ALT}(N)$ 随 $N$ 单调下降：$N=1920$ 时 $2.6513799$，外推极限 $2.651377$（$\pm2\times10^{-6}$）。语料的「$\approx2.6515$」在第五位有效数字上不对，应为 $\approx2.65138$。

## HYP

- `A-LOGLAP-CLOSED-FORM`（矩阵元闭式 $b_n=\mathrm{Si}(2\pi n)/(2\pi)$、$D(n)=\log(\pi n)-\mathrm{Ci}(2\pi n)$，以及其定理 A 证明中的指数基公式 $Q(n,m)$）。奇块 $\mathsf A^{-}_{ij}=\frac{b_i-b_j}{i-j}-\frac{b_i+b_j}{i+j}$、$\mathsf A^{-}_{ii}=D(i)-\frac{b_i}i$ 由 §2 的引理 O 导出。
- 命题 C2 另用 min–max（Rayleigh 商是最小特征值的上界）与球算术。
- 命题 C3 用 `route-a/legacy/attempts/limit/infinite-dim-simplicity--engine-k.py`（引擎 K，未改动），定义同 `route-a/legacy/attempts/limit/simplicity-not-gap.md` 的实验 E18-F：$g_N(\lambda^{2})=\lambda_2(A_e)-\lambda_1(A_o)$。

## DEP

| 记录 | 状态 | 用途 |
| --- | --- | --- |
| `A-LOGLAP-CLOSED-FORM` | `THM` | 矩阵元（偶块闭式、指数基公式；奇块经引理 O） |
| `A-LOGLAP-ENCLOSURE` | `THM-CA` | 偶常数的严格包络；命题 C2 的 $\mu_2^{+}$ 下界 |
| `A-LOGLAP-SCALING` | `THM` | 普适性（常数与区间无关） |

## 1. 常数（`route-a/legacy/attempts/limit/loglap-universal-constants--constants.py`，输出 `route-a/legacy/attempts/limit/loglap-universal-constants--constants.out.txt`）

无矩阵 Lanczos：矩阵–向量积拆为 Toeplitz $1/(i-j)$ 与 Hankel $1/(i+j)$，用 FFT；$N=400$、$1600$ 上与稠密分解对照（积之差 $\le3.6\times10^{-14}$，特征值之差 $\le5\times10^{-15}$）。

| $N$ | $\mu_1^{+}$ | $\mu_2^{+}$ | $\mu_3^{+}$ | $\mu_1^{-}$ | $\mu_2^{-}$ |
|---|---|---|---|---|---|
| 400 | −0.3439962268 | 1.3637137073 | 1.9544623126 | 0.8669113538 | 1.7064909427 |
| 1600 | −0.3440003889 | 1.3637065747 | 1.9544533760 | 0.8665755675 | 1.7061625203 |
| 6400 | −0.3440011250 | 1.3637054332 | 1.9544520113 | 0.8664894316 | 1.7060775494 |
| 102400 | −0.3440012888 | 1.3637051981 | 1.9544517401 | 0.8664620008 | 1.7060503539 |
| 409600 | −0.3440012941 | 1.3637051911 | 1.9544517323 | 0.8664606045 | 1.7060489645 |

奇扇区收敛是干净的 $1/N$（相邻差之比 $0.5105\to0.5018$）；偶扇区更快。外推取一阶、二阶 $1/N$-Richardson 与三点幂律，三者在 $10^{-8}$ 内一致。

**标签更正**：`A-LOGLAP-ODD-CONSTANT-NUM` 与 `route-a/legacy/attempts/limit/scaling-variation-sign-formula.md` §3.3 把 $0.867348\to0.866911\to0.866689\to0.866576$ 标为 $N=400/800/1600/3200$；实为 $N=200/400/800/1600$ 的值（$N=200$ 的值为 $0.8673475$）。

## 2. 严格上界（命题 C2）

**引理 O**（奇块闭式，`THM`）。在 $(0,2)$ 上取正弦基 $v_n(s)=\sin(\pi n(1-s))$，$n\ge1$（对中点奇，标准正交，张成奇扇区，零延拓后在型定义域内）。则 $\mathcal L_1$ 的奇扇区矩阵元为
$$\mathsf A^{-}_{ij}=\frac{b_i-b_j}{i-j}-\frac{b_i+b_j}{i+j}\quad(i\ne j),\qquad \mathsf A^{-}_{ii}=D(i)-\frac{b_i}i .$$
*证明.* 由 $\sin(\pi n-\pi ns)=-(-1)^{n}\sin(\pi ns)$ 得 $v_n=\frac{(-1)^{n}i}{\sqrt2}\bigl(\widetilde e_n-\widetilde e_{-n}\bigr)$，$\widetilde e_n(s)=2^{-1/2}e^{i\pi ns}$。于是
$$\mathsf A^{-}_{ij}=\tfrac{(-1)^{i+j}}2\bigl[Q(i,j)-Q(i,-j)-Q(-i,j)+Q(-i,-j)\bigr].$$
`route-a/legacy/attempts/limit/universal-endpoint-certificate.md` §1.1 定理 A 的证明给出 $Q(n,m)=(-1)^{n+m}\frac{\tau_n-\tau_m}{\pi(n-m)}$（$n\ne m$）与 $Q(n,n)=D(|n|)$（对角积分在 $u\mapsto-u$ 下对 $n\mapsto-n$ 对称），$b_n=\tau_n/\pi$；换元 $\xi\mapsto-\xi$ 得 $\tau_{-n}=-\tau_n$。四项的符号因子都是 $(-1)^{i+j}$，与前因子相消：$Q(i,j)=Q(-i,-j)=\frac{b_i-b_j}{i-j}$，$Q(i,-j)=Q(-i,j)=\frac{b_i+b_j}{i+j}$（$i\ne j$）；对角上 $Q(i,i)=Q(-i,-i)=D(i)$，$Q(i,-i)=Q(-i,i)=\frac{b_i}i$。代入即得。偶块（余弦基 $u_n=\frac{(-1)^{n}}{\sqrt2}(\widetilde e_n+\widetilde e_{-n})$）同法给出 $\frac{b_i-b_j}{i-j}+\frac{b_i+b_j}{i+j}$ 与 $D(i)+\frac{b_i}i$，即定理 A。$\square$

矩阵元是型在 $\mathrm{span}\{v_1,\dots,v_N\}$ 上的精确值，不是截断近似，所以该子空间上任一向量的 Rayleigh 商都是 $\mu_1^{-}$ 的上界（min–max）。独立核对（`NUM`，对抗性复核）：基 $\varphi_n=(-1)^{n}\sin(\pi nx)$（$x\in(-1,1)$）下 $\langle\varphi_i,\mathcal L_1\varphi_j\rangle=2\pi ij\int_{\mathbb R}\log|\xi|\frac{\sin^{2}\xi}{(\pi^{2}i^{2}-\xi^{2})(\pi^{2}j^{2}-\xi^{2})}d\xi$ 的数值求积，$(1,1)$、$(2,2)$、$(5,5)$、$(1,2)$、$(1,3)$、$(2,5)$、$(3,7)$ 七个元与闭式之差 $\le3.6\times10^{-11}$。

取 $N=1600$ 的 Ritz 向量，矩阵元由 arb 的 $b_n$、$D(n)$ 严格装配，在球算术中算 Rayleigh 商：$[0.866575567543\pm1.5\times10^{-16}]$。由 min–max 它是 $\mu_1^{-}$ 的上界。$\mu_1^{-}$ 的严格下界未做（奇块尾块的 Schur 补机器没有移植），故 $\mu_2^{+}-\mu_1^{-}$ 只有严格下界。

## 3. (ALT) 阈值（`route-a/legacy/attempts/limit/loglap-universal-constants--alt-threshold.py`，输出 `route-a/legacy/attempts/limit/loglap-universal-constants--alt-threshold.out.txt`，原始运行记录 `route-a/legacy/attempts/limit/loglap-universal-constants--alt-threshold-fullrun.out.txt`）

| $N$ | 80 | 120 | 160 | 240 | 320 | 480 | 640 | 960 | 1440 | 1920 |
|---|---|---|---|---|---|---|---|---|---|---|
| $\lambda^{2}_{\rm ALT}$ | 2.651631492 | 2.651515132 | 2.651468118 | 2.651428054 | 2.651411086 | 2.651396454 | 2.651390161 | 2.651384606 | 2.651381386 | 2.651379949 |

$N=80/120/160$ 复现语料值。有效幂从 $1.52$ 漂到 $1.35$，不是干净的幂律；一阶 Richardson（上升到 $2.6513756$）与三点幂律（下降到 $2.6513769$）从两侧逼近，最小二乘给 $2.6513770$。

