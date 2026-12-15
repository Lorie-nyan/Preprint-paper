---
rev: 14
route: A
area: finite
records: [A-ARB-ROUNDING-ROBUST, UNVER-ARB-ROUNDING, A-ARITHMETIC-DEPENDENT, A-FINITE-N-INSTANCES, A-GAP-WINDOW, A-ND-WINDOW-POINTWISE, A-LOGLAP-ENCLOSURE, A-LOGLAP-EIGENVECTOR-CA, A-ND-UNIVERSAL-WINDOW, A-ND-ENDPOINT-REDUCTION, A-S1-MODEL-CERTIFIED, A-POLY-RITZ-UPPER, A-audit_two-CERTIFIED, A-WINDOW-CERTIFIED, A-NONDEG-WINDOW, A-NV-NONLOCAL]
supersedes: []
outcome: ADVANCE
summary: `THM-CA` 证书审计：各证书补写 `cert` 并复跑核对；就近舍入翻转不了任何已记录的判定（`A-ARB-ROUNDING-ROBUST`，结清 `UNVER-ARB-ROUNDING`）；单原子控制见证严格判定（`A-ARITHMETIC-DEPENDENT`）；`A-ND-ENDPOINT-REDUCTION` 定为条件式、`A-NV-NONLOCAL` 定为数值；`A-LOGLAP-ENCLOSURE` 的松弛由球算术界住，包络按外舍改末位。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：164 个承重下界的定向舍入复跑、35/34 有限实例的计数澄清、四个单原子反例证书、log-Laplacian 六端点的松弛及向外舍入修订。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# `THM-CA` 记录的证书审计：`cert` 字段、复跑、定向舍入与一条控制对象证书

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 14，其中的状态标注与此不同时以此为准）
>
> - `A-ARB-ROUNDING-ROBUST` `THM-CA`
> - `UNVER-ARB-ROUNDING` `CLOSED`，由 `A-ARB-ROUNDING-ROBUST` 结清
> - `A-ARITHMETIC-DEPENDENT` `THM-CA`
> - `A-FINITE-N-INSTANCES` `THM-CA`
> - `A-GAP-WINDOW` `THM-CA`
> - `A-ND-WINDOW-POINTWISE` `THM-CA`
> - `A-LOGLAP-ENCLOSURE` `THM-CA`
> - `A-LOGLAP-EIGENVECTOR-CA` `THM-CA`
> - `A-ND-UNIVERSAL-WINDOW` `THM-CA`
> - `A-ND-ENDPOINT-REDUCTION` `THM-COND`；前提 `UNVER-ENDPOINT-SIGN` `OPEN`
> - `A-S1-MODEL-CERTIFIED` `THM-CA`
> - `A-POLY-RITZ-UPPER` `THM-CA`
> - `A-audit_two-CERTIFIED` `THM-CA`
> - `A-WINDOW-CERTIFIED` `THM-CA`
> - `A-NONDEG-WINDOW` `THM-CA`
> - `A-NV-NONLOCAL` `NUM`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `UNVER-NONDEG-INTERVAL` `CLOSED`，由 `A-NONDEG-INTERVAL-CA` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §3 控制对象表的「$\epsilon_2\le$」「$\epsilon_1\ge$」两列与包络列：表中的界按定向舍入应为（上界向上取、下界向下取；表中向内取值）：$2.3$／$\log2.2$：$\epsilon_2\le-0.094088$，$\epsilon_1\ge-0.0015196$；$2.3$／$\log2.1$：$\epsilon_2\le-0.049290$，$\epsilon_1\ge-0.000372$，包络 $[-0.0541,-0.0489]$；$2.9$／$\log2.37$：$\epsilon_2\le-0.219179$，$\epsilon_1\ge-0.144783$；$2.9$／$\log2.6$：$\epsilon_2\le-0.317802$，$\epsilon_1\ge-0.119793$，包络 $[-0.2032,-0.1980]$。证书值见 `route-a/legacy/attempts/finite/completeness-obstruction--control-cert.jsonl`。结论不变：四个见证的 $\epsilon_2-\epsilon_1$ 包络都严格为负。
> - §4 的矩阵层半径：§4 沿用的矩阵层半径 $1.746\times10^{-14}$ 是 `build` 以 $e_0=10^{-16}$ 算出的；真 $e_0=8.881\times10^{-16}$ 下为 $2.691\times10^{-14}$（$\Theta$ 元半径 $7.80\times10^{-14}\to1.20\times10^{-13}$，Schur／Cholesky 检验的逐元半径 $4.0$–$8.3\times10^{-14}$）。以真 $e_0$ 重跑：`route-a/legacy/attempts/finite/certificate-audit--e0-rerun.py`，输出 `route-a/legacy/attempts/finite/certificate-audit--e0-rerun.out.txt`；记录的外舍端点全部成立，其余输出各位不变。

**用途**。`records/audit_thirty/SCHEMA.md` §1.2 要求每条 `THM-CA` 在 `cert` 字段写明脚本、精度与复跑命令（`E-CERT`）。本文件对缺 `cert` 的记录逐条找出证书脚本、复跑核对，并处理两件相关的事：arb 引擎的就近舍入（`UNVER-ARB-ROUNDING`）与控制对象 `A-ARITHMETIC-DEPENDENT` 的证书化。

复跑在语料的副本上做（路径修补后的脚本，未改动任何引擎）；比对口径：`.jsonl` 按叶子值逐位比较（`repr` 相同，排除耗时字段），文本按数值记号逐字比较并剔除耗时读数（`route-a/legacy/attempts/finite/certificate-audit--tokcmp.py`）。环境：python 3.11，python-flint 0.9.0，mpmath 1.3.0。原始复跑输出汇总在 `route-a/legacy/attempts/finite/certificate-audit--reruns.json`。

## CLAIM

> **结论 A**（逐条 `cert`）。十一条可以补 `cert`：`A-FINITE-N-INSTANCES`、`A-GAP-WINDOW`、`A-ND-WINDOW-POINTWISE`、`A-LOGLAP-ENCLOSURE`、`A-LOGLAP-EIGENVECTOR-CA`、`A-ND-UNIVERSAL-WINDOW`、`A-ND-ENDPOINT-REDUCTION`（证书部分）、`A-S1-MODEL-CERTIFIED`、`A-POLY-RITZ-UPPER`、`A-audit_two-CERTIFIED`、`A-WINDOW-CERTIFIED`。三条不能保留 `THM-CA`：`A-ND-ENDPOINT-REDUCTION`（前提 (EP) = `UNVER-ENDPOINT-SIGN` 未证，改 `THM-COND`）；`A-NONDEG-WINDOW`（薄片 $(2,2.0153]$ 只有网格核，改 `THM-COND`）；`A-NV-NONLOCAL`（30 位浮点、截断无误差界，改 `NUM`）。
> **结论 B**（`A-ARB-ROUNDING-ROBUST`，`THM-CA`）。python-flint 的 `float(arb)` 就近舍入不能翻转任何已记录的证书不等式：(b) 把一切报告出的上端补 $1$ ulp 后在原始文件上逐条重判全部成立；(c) 以定向舍入（`route-a/legacy/attempts/finite/certificate-audit--strict-patch.py`：精确比较零半径端点、向外舍入）在记录的 $\mu$ 处重做全部承重的下界证书（$164$ 个），结论不变。`UNVER-ARB-ROUNDING` 由此结清。
> **结论 C**（`A-ARITHMETIC-DEPENDENT` 升 `THM-CA`）。四个单原子 Beurling 见证的 $\epsilon_2-\epsilon_1<0$ 都由球算术严格判定，(W) $\mu_0<\alpha_2$ 同时判定。
> **结论 D**（`A-LOGLAP-ENCLOSURE` 的松弛项）。原证书以松弛吸收的四项由 `route-a/legacy/attempts/finite/certificate-audit--loglap-slack.py` 在球算术中界住。按外舍核对，记录的六个端点中三个比证书所给的界紧一到两个末位单位，改为 $\mu_1^{+}\le-0.3440008727$、$\mu_2^{+}\le1.3637058145$、$\mu_3^{+}\ge1.9544502293$；$\mu_2^{+}$ 单重与交替余量 $\ge0.4971283$ 不变（§4）。

## HYP

- 各证书的数学依据是记录本身 `hyp` 中点名的 `THM`（`A-SECTOR-STRUCTURE`、`A-CORNER-NORM`、`A-BLOCK-LOWER-BOUND`、`A-REFINED-FAR-TAIL`、`A-AUGMENTED-BLOCK-BOUND`、`A-SECTOR-MONOTONE-K` 等）；本文件不改动任何引擎。
- 就近舍入的引理：在正规范围内，$f=\mathrm{RN}(x)$ 满足 $\mathrm{pred}(f)\le x\le\mathrm{succ}(f)$，且舍入保持符号。

## DEP

| 记录 | 状态 | 用途 |
| --- | --- | --- |
| 上列十四条 `THM-CA` | `THM-CA` | 审计对象 |
| `UNVER-ARB-ROUNDING` | `OPEN` → 结清 | 结论 B |
| `UNVER-ENDPOINT-SIGN`、`UNVER-NONDEG-INTERVAL` | `OPEN` | 两条降为 `THM-COND` 的前提 |

## 1. 逐条（摘要；复跑记录见 `route-a/legacy/attempts/finite/certificate-audit--reruns.json`）

| 记录 | 证书脚本 | 复跑核对 | 备注 |
|---|---|---|---|
| `A-FINITE-N-INSTANCES` | `route-a/legacy/attempts/finite/block-lower-bound--certs.py`（24 点）、`route-a/legacy/attempts/finite/refined-tails--certs.py`（11 点）的 finiteN 块 | 35 个 finiteN 证书全部重算（`route-a/legacy/attempts/finite/certificate-audit--finiten-all.py`）：就近舍入 35/35 逐位一致，定向舍入 35/35 仍偶单 | 名称「宽度 $\lesssim10^{-14}$」实测最大 $7.44\times10^{-14}$（$\lambda^{2}=4.5$）；「分离裕量 $\ge10^{2}$」实测最小比值 $3.66$（$\lambda^{2}=1.3$，$N=80$） |
| `A-GAP-WINDOW` | `route-a/legacy/attempts/limit/gap-criterion-and-window--certs.py` | 18 个承重点全量重跑，228/228 叶子值逐位一致；(G1) 17 段最差倍率 1.592 | 定向舍入 18/18、17/17 |
| `A-ND-WINDOW-POINTWISE` | 同上（$[1.05,3.20]$ 的 17 点） | 逐位一致；最小倍率 1.000609（相对余量 $6.1\times10^{-4}$，约 $1$ ulp 的 $2.7\times10^{12}$ 倍） | (ND$_\infty$) 一步经 `A-ND-FROM-SECOND-EIG`，所用 17 点上 (GAP) 在同一文件逐点成立（倍率 $\ge2.007$） |
| `A-LOGLAP-ENCLOSURE` | `universal-endpoint-certificate--certify.py 3000 full` | 108 个数值中 107 个逐字一致（诊断量 $2\kappa-\tilde F(\infty)$：记录 $0$，复跑 $5.55\times10^{-17}$） | 原证书以松弛吸收的四项（$3\times3$ Ritz 块、$\lVert T-I\rVert$、$\lVert G_0\rVert$、$\psi,\psi'$）由 §4 的球算术证书界住；端点按外舍改三处末位（§4） |
| `A-LOGLAP-EIGENVECTOR-CA`、`A-ND-UNIVERSAL-WINDOW`、`A-S1-MODEL-CERTIFIED` | 同一次 $N=3000$ 运行 | 逐字一致 | — |
| `A-ND-ENDPOINT-REDUCTION` | 同一次运行的门槛表 | 逐字一致 | (EP) 不在证书内 ⟹ `THM-COND` |
| `A-POLY-RITZ-UPPER` | 引擎 `route-a/legacy/attempts/finite/refined-tails--grep.py`；驱动原未归档，按引擎自带调用重建为 `route-a/legacy/attempts/finite/refined-tails--grep-run.py` | $\lambda^{2}=2.5,4.0,4.5$ 的 $J=12/20/30$ 共 36 项逐位一致 | — |
| `A-audit_two-CERTIFIED` | `route-a/legacy/attempts/finite/moment-certificates--certs.py` | 承重点 2.448 全量 59/59 逐位一致；定向舍入、不膨胀重算 $R_2\le0.999962445137625<1$ | — |
| `A-WINDOW-CERTIFIED` | `route-a/legacy/attempts/finite/block-lower-bound--certs.py`、`route-a/legacy/attempts/finite/refined-tails--certs.py`、`route-a/legacy/attempts/finite/block-lower-bound--checks.py` | 4.5、3.0 点 1117/1117、1113/1113；audit_eight-5 段 209/209 | 见下「来源发现」 |
| `A-NONDEG-WINDOW` | —（网格核） | `route-a/legacy/attempts/finite/endpoint-criterion--m5-arb.py` 输出逐字节相同（101/101），但它在这一步用 50 位浮点，不是区间算术 | 薄片上余量 $19.7$ 倍，单调包络加 arb 应当一段可证，未做 |
| `A-NV-NONLOCAL` | —（30 位浮点） | 整份脚本 626/626 个数值一致 | 单点区间证书（证 $3\times3$ 系统非奇异、$k=3$ 残差非零）在数学上足够，未做 |

**来源发现（`A-WINDOW-CERTIFIED`）**。`route-a/legacy/attempts/finite/block-lower-bound--certs.jsonl` 的下界来自两个版本的引擎：$\lambda^{2}=1.3,2.2,2.5$ 的记录 $\mu$ 由修正件 `route-a/legacy/attempts/finite/refined-tails--engine-c-arb.py` 逐位复现，存档原件复现 0/5；$2.9$ 点相反；$3.0$ 点另有来源（存档驱动复跑的 $\mu$ 相差至多 $5.4\times10^{-6}$ 相对）。两版引擎唯一的差别是分块边界是否重复计数。`route-a/legacy/attempts/finite/block-lower-bound.md` §9(a) 把表 6.1–6.4 的数字都归于带重复计数的引擎，这对证书文件里 $\lambda^{2}=1.3,2.2,2.5$ 三点的下界不成立。这不影响证书：定向舍入下，存档原件在全部 24 个点的记录 $\mu$ 上重新认证成功（118 个下界），粘合 23/23 成立，最小倍率 3.188。

## 2. 就近舍入（结论 B；`route-a/legacy/attempts/finite/certificate-audit--margins.py`、`route-a/legacy/attempts/finite/certificate-audit--c2-strict.py`、`route-a/legacy/attempts/finite/certificate-audit--strict-patch.py`）

**(a) arb→float 的位置**：两个 arb 引擎的 `count_negative_upper`（分量端点 `float(lower/upper)`，链接与负性判定都在 float 上）；块下界与 (GAP) 驱动中的 `fl()`；同一批驱动与 audit_eight-3 的 `t_norm = float(tb.upper())`（角算子范数的认证上界被就近舍入后送进所有下界）；写证书文件时的 `float(...)`；按 float 键选最大值的几处。不受影响的：`T_NORM=1.57211` 的断言、$R_2$ 证书（已作 $2^{-40}$ 膨胀）、块下界的 $\mu$（本身是精确双精度数）、universal-endpoint 系列（float64 加 Higham 误差界）。

**(b) 文件层重判**（`route-a/legacy/attempts/finite/certificate-audit--margins.py`，输出 `route-a/legacy/attempts/finite/certificate-audit--margins.json`、`route-a/legacy/attempts/finite/certificate-audit--margins.out.txt`）：

| 证书族 | 条数 | 补 1 ulp 后 | 最小倍率／相对余量 |
|---|---|---|---|
| 块下界机器粘合 | 23 | 全部成立 | 3.188 |
| 块下界机器 finiteN 分离 | 24 | 全部成立 | 3.66 |
| 精细尾项机器粘合 | 8＋8 | 全部成立 | 36.1 |
| 精细尾项机器 finiteN | 11 | 全部成立 | 55.85 |
| (G1) 粘合 | 17 | 全部成立 | 1.592 |
| GAP 逐点 | 18 | 全部成立 | 2.007 |
| ND 逐点 | 17 | 全部成立 | 相对余量 $6.08\times10^{-4}$ |
| $R_2$ | 7 | 全部成立 | 本在 arb 中判定且有膨胀 |

惯性计数 195 个都由文件中存的分量结构判为符号精确。唯一论证不到的是 $t$ 的下舍，由 (c) 覆盖。

**(c) 严格复跑**（`route-a/legacy/attempts/finite/certificate-audit--c2-strict.py`）：块下界机器 24 点（118 个下界）、(GAP) 18 点（36 个）、精细尾项机器 3 点（9 个）、$R_2$ 的 2.448（1 个），另加 audit_eight-3 控制对象；$t$ 一律重新认证后上舍，上界一律定向上舍。实测：记录里的 $t$ 都比认证值低 1 ulp（$1.572100433558995$ 对 $1.5721004335589952$），多处上端比严格值低 1–3 ulp；全部证书在原来的 $\mu$ 处重新成立，计数与粘合、逐点结论都不变。

## 3. 控制对象（结论 C；`route-a/legacy/attempts/finite/completeness-obstruction--control-cert.py`，输出 `route-a/legacy/attempts/finite/completeness-obstruction--control-cert.jsonl`、`route-a/legacy/attempts/finite/completeness-obstruction--control-cert.out.txt`）

同一台机器（精细尾项 arb 引擎，100 位，$N=60$、$M=8000$、$J=4$、$M_\xi=1500$），定向舍入与精确比较；角算子范数在 $\log\lambda^{2}$ 处重新认证（原控制脚本直接用常数）；同时认证 (W) $\mu_0<\alpha_2$，不借用 `A-PF-WEAK-VARIANT`。

| $\lambda^{2}$／原子 | $\epsilon_2\le$ | $\epsilon_1\ge$ | $\epsilon_2-\epsilon_1$ 证书包络 | 数值 | (W) |
|---|---|---|---|---|---|
| 2.3／$\log2.2$ | −0.094089 | −0.0015195 | [−0.0977, −0.0925] | −0.0927 | ✓ |
| 2.3／$\log2.1$ | −0.049291 | −0.000371 | [−0.0540, −0.0489] | −0.0490 | ✓ |
| 2.9／$\log2.37$ | −0.219180 | −0.144782 | [−0.0796, −0.0743] | −0.0745 | ✓ |
| 2.9／$\log2.6$ | −0.317803 | −0.119792 | [−0.2031, −0.1980] | −0.1981 | ✓ |

$\lambda^{2}=2.9$ 的两个见证是**两个各自只有一个原子**的系统，不是一个双原子系统。仍只是数值的：点值本身、「$M=900\to1600$ 变动 $<3\times10^{-5}$」、端点值变量 $c$ 与「$(0,3]$ 内没有权重能修复」。

## 4. `A-LOGLAP-ENCLOSURE` 的松弛项（结论 D；`route-a/legacy/attempts/finite/certificate-audit--loglap-slack.py`，输出 `route-a/legacy/attempts/finite/certificate-audit--loglap-slack.out.txt`）

原证书（`route-a/legacy/attempts/limit/universal-endpoint-certificate--certify.py`，$N=3000$）把四个量交给显式松弛：$3\times3$ Ritz 块的特征值（`eigvalsh`）、$\lVert T-I\rVert_2$、$\lVert G_0\rVert_2$（作为 $G_0$ 浮点误差的代理）、`scipy` 的 $\psi,\psi'$。`records/audit_thirty/SCHEMA.md` §1.3 政策 2 要求 `THM-CA` 的非 `THM` 输入都是可重跑的有限证书，故补做如下。

- **Ritz 上界**。$\Theta=V^{\mathsf T}AV$ 与 $T=V^{\mathsf T}V$ 在 arb 中装配：浮点矩阵 $A$ 与试验向量精确进入，$A$ 与真矩阵的距离由矩阵层的逐元半径 `rad` 计为 $\Theta_{ij}$ 的半径 $\mathrm{rad}\cdot\lVert v_i\rVert_1\lVert v_j\rVert_1$。若 $\Theta-xT$ 的 $LDL^{\mathsf T}$ 主元（不选主元）中至少 $k+1$ 个被认证为负，则由 Sylvester 惯性律与 min–max，$\mu_{k+1}^{+}<x$；$T$ 的主元全部认证为正。不用特征值解算器，也不用 $\lVert T-I\rVert$。
- **$G_0$ 与 $\psi,\psi'$**。$\psi(N+1+i)$ 与 $\psi'(N+1+i)=\zeta(2,N+1+i)$ 取 arb 包络，与 `scipy` 的值逐元比较：最大绝对误差 $2.6\times10^{-15}$ 与 $1.2\times10^{-19}$（相对 $\le4.8\times10^{-16}$）。按 IEEE-754 模型计入由 $\psi,\psi'$ 形成 $G_0$ 的几步浮点运算，得逐元界 $\lvert G_0^{\rm float}-G_0\rvert\le1.07\times10^{-15}$；原松弛 $4\epsilon\lVert G_0\rVert_2=1.5\times10^{-16}$ 不够。
- **Schur／Cholesky 检验**。在记录的下端 $\sigma$ 处重做原证书的检验（检验矩阵的构造与原证书逐项相同），逐元半径改为：矩阵层半径 ＋ $cG_0$ 的误差（$c$ 与对角平移都与在 arb 中由尾底下界 $\Lambda$ 与 $\lVert G_\rho\rVert$ 上界算出的值比较）＋ 构造检验矩阵时的舍入（原证书未计入）。逐元半径 $3.0$–$7.4\times10^{-14}$，总平移 $1.9$–$7.5\times10^{-8}$（主要是 Cholesky 本身的界）。

结果（外舍核对：上界要在记录的十位小数处成立，下界同样）：

| 端点 | 记录 | 证书 |
|---|---|---|
| $\mu_1^{+}$ 上端 | $-0.3440008728$ | 不成立；$\le-0.3440008727$（浮点 Ritz 值 $-0.3440008727595$） |
| $\mu_2^{+}$ 上端 | $1.3637058144$ | 不成立；$\le1.3637058145$（浮点 Ritz 值 $1.3637058144223$） |
| $\mu_3^{+}$ 上端 | $1.9544524617$ | 成立 |
| $\mu_1^{+}$ 下端 | $-0.3440021706$ | 成立 |
| $\mu_2^{+}$ 下端 | $1.3637038862$ | 成立 |
| $\mu_3^{+}$ 下端 | $1.9544502295$ | 不成立；$\ge1.9544502293$ |

原输出把包络按就近舍入印到十位小数：两个上端向下舍了，比 Ritz 值还小；$\mu_3^{+}$ 下端的差来自计入构造舍入后半径变大。结论不受影响：$v_2$ 的 Rayleigh 商在 $[1.3637058144222,1.3637058144223]$，$\mathrm{dist}(\theta,\mathrm{spec}\setminus\{\mu_2^{+}\})\ge0.590744415$（记录 $0.590744$），$\mu_2^{+}$ 单重；交替余量 $\mu_2^{+}-\mu_1^{-}\ge1.3637038862-0.8665755676=0.4971283186$（`A-LOGLAP-ODD-UPPER-CA`）。残差界沿用原证书；以认证的 $\delta$ 重跑窗口部分，Davis–Kahan 的 $\epsilon$ 相对变动 $2.7\times10^{-10}$，输出的各项（$[0,12]$ 上余量 $0.09637$、$Y=7803.8$、$c_n<0$ 于 $2\le n\le16$、七个 $Y_0$）在所印位数上不变。

