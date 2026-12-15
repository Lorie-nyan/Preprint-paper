# O3-COUNTABLE-LINE-AVERAGING 冻结稿完整独立对抗复核报告

被审标题：「O3：可数谱线调制 prolate 链——一阶导数结构、截断二阶平均与亏指数二择一」

## §0 被审对象、哈希、复核方式与操作边界

- **被审对象。** `/home/user/work/o3f-review/full-review/proof.md`，379 行。
  - sha256 实测 `3f1a1b3f1407ae6c4b4a1e7f41d5e6a6576e54e5d4e751da7d6d00cde45361df`，与指定值一致。
  - 两份副本 `library/proofs/route-c-o3-countable-line-averaging.md`、`library/evidence/route-c-o3-cla-audited-draft.md` 的 sha256 相同，`cmp` 无差异，三份逐字节一致。
  - 下文「第 n 行」均指冻结稿 `proof.md` 的行号。
- **语料。** `input-corpus/` 与 `NCG-RH-audit_twenty_seven.zip`（sha256 实测 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`，与指定值一致）逐文件比对：2469 个文件，缺失 0、不同 0、多余 0（复核人脚本 `checks/zipcmp.py`）。`records/audit_thirty/records.jsonl` 的 sha256 为 `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`，与作者摘录 JSON 的记载一致。
- **作者证据。** sha256 实测：
  - `route-c-o3-cla-check.py`：`bcb2fd0d3ef963ccc100b456f0a2eab57b13ec40d9e63c41ff406f4d176d2ea9`，与指定值一致；
  - `route-c-o3-cla-check.out.txt`：`804910da346985de98cdd49dc794bfe2852c60cd57b85a4537a5287c14afebc4`，一致；
  - `route-c-o3-cla-input-excerpts.json`：`7385522f463c201bb651e60469d2817da7bb8115659f031f87c16e553dd125e8`，一致；
  - `route-c-o3-cla-prior-artifacts.json`：`02d990ab55993976ef8c6ad0e27ce34655fba00f15c098561288e791297af197`；
  - `route-c-o3-cla-prior-metadata.json`：`8762791208ea3714ff4fa8880a3d57425914f079a5e20b73c04a23e5c224b72f`。
- **被复用文件为已审版本。**
  - prior-artifacts 记载了 464 个 Library 文件的哈希，与工作区副本逐一相符：0 不符，0 缺失。
  - 工作区中不在该清单内的，恰好是本次记录新增的 7 个文件：证明、冻结稿、脚本、输出、摘录和两份 prior JSON。
  - 被复用文件的哈希前缀如下，均为已审版本：

    | 文件 | sha256 前缀 |
    |---|---|
    | O3U 证明 | `091d1b7b…` |
    | O2 证明 | `3bed2e43…` |
    | O3F 证明 | `37d34d95…` |
    | O3B 证明 | `dca338b2…` |
    | O3U 完整复核（与 O3U §11 所记一致） | `9acda412…` |
    | O3U 增量复核 | `c8075358…` |
    | O3U 处置 | `dd35c914…` |

  - `git-head.txt` 为 `da86ba1b812b5fc770e22197dfd179e31b294cc0`。
- **复核方式。**
  1. **手推。** 逐步手推承重数学链：
     - 定义 3.1、引理 3.2(a)–(e)、引理 3.3；
     - 定理 A‴：(i) 的第 1–6 步，以及 (ii)；
     - 引理 5.1(a)–(e)、引理 5.2、引理 5.3 (i)–(v)；
     - §5.5：预剪切、(14)(15)，以及 (D1)–(D3⁺)、(A4)–(A6) 的验证；
     - 定理 B‴(i)(ii)；
     - 推论 6.1、6.2，注 6.3；
     - §7 的 $(\mathrm S^\infty)$ 与推论 7.1；
     - §8。

     被引用的 O3U、O2、O3F、O3B 条目逐处对照原文（见 §3.9）。
  2. **语料核对。**
     - 作者摘录的 23 条记录，与新解包索引逐字段比对。
     - 91-SOURCES 的三行、04-ROUTE-C 的两段，逐字比对（复核人脚本 `checks/cmp_excerpts.py`）。
     - §1.4 每一行的状态、ref、转述与承重标注，逐条对照。
  3. **复跑。** 作者脚本复制到草稿区，以 `python3 -I` 原样复跑，输出逐字节比对。
  4. **独立核验。** 另写三个与作者脚本不共享代码的核验脚本，覆盖要求 7 的 (a)–(d)（见 §4.3–§4.5）：
     - `indep/indep_structure.py`；
     - `indep/indep_chain.py`；
     - `indep/indep_adversarial.py`。
- **操作边界。**
  - 工作区全程只读，只在 `/home/user/work/o3f-review/reviewer-scratch/` 写文件；未写 `/home/user/RH`。
  - 未做任何 git 操作，未联网，未运行 session_open.py，未分配 rev，未改正式语料。
  - 一切 Python 均以 `python3 -I` 运行。环境：Python 3.13.16、numpy 2.5.3、sympy 1.14.0、mpmath 1.3.0。
  - 本报告不引用任何未经直读的文献。

## §1 总体结论

**PASS**：BLOCKER 0／MAJOR 0／MINOR 8／可选 2（O3CR-01–O3CR-08 为 MINOR，O3CR-09、O3CR-10 为可选）。

承重数学链已逐步核过，未发现错误，也未发现无法在本文件框架内补上的缺口。这条链依次是：

1. 引理 3.2、3.3；
2. 定理 A‴：(i) 的第 1–6 步，以及 (ii)；
3. 引理 5.1–5.3；
4. §5.5 的预剪切与 (D1)–(D3⁺)(A4)–(A6) 的验证；
5. 定理 B‴(i)(ii)；
6. 推论 6.1、6.2 与 7.1。

主要核验结论如下。

- **核心主张「第二次平均不需要任何小除数下界」成立，且没有循环依赖。**
  - 依赖次序是单向的：$\delta\mapsto$ 有限头部 $F'$（$d_{F'}>0$ 自动成立）$\mapsto$ 依赖 $\delta$ 的阈值与常数。
  - 主部 $\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$、$\mu_\infty$、$k_\infty$、$\varkappa_V$ 都与 $\delta$ 无关。
  - 尾部 $\|E''_{{\rm t},j}\|\le\delta/j$ 对 $j$ 一致成立，作为无结构项进入行列式记账，只造成任意小的指数损失。
  - 代价是 $\eta=0$ 时指数只到 $-\frac34+\tau$，而常数在 $\tau\to0$ 时不一致。稿件如实写出了这一代价。
- **「一阶小除数只出现在 $\Omega\to\pi$ 处」成立。**
  - (11) 是对任意实序列 $d$ 都成立的代数恒等式：复核人手推，并以 60 位精度在随机序列上核过，残差为 $10^{-65}$。
  - 二次项全部经显式有界序列 $\Pi^2+F$ 的精确差分处理；线性的 $\varrho^{\rm lin}$ 移入 $E$。
  - 对角元的比值为 $1/(2\cos\frac\Omega2)$。
  - $\Omega_k\to0$ 的线、$\Omega_k=0$ 的线、$\pi$ 线与 $e^{\rm str}$ 都被正确处理。
- **(13) 的显式 $E$、(15) 的逐元素计算、预剪切的适用性都正确。** 预剪切只依赖 $G$ 的第一行，且要求 $(2,2)$ 元为零，而 $G^{\rm q}$ 满足这两点。
- **定理 A‴(ii) 确实不需要 (A6⁻)、行列式下界或 $E''$ 的结构。** 原因是主部 $I+\varepsilon_j\bar N_j$ 的特征值恰为 $1\pm\varepsilon_j\sqrt{|k_j|}$。
- **精确共振对与 O3U 推论 7.3 的可数版本表述准确。** 可数多个 $\Omega_k+\Omega_l=\pi$ 不进入门槛 $C_\pi^2\gtrless2\pi\lambda^2$。
- **输入与承重干净。**
  - 23 条摘录与语料逐字段相同；91-SOURCES 三行与 04-ROUTE-C 两段逐字相同。
  - 没有任何 `NUM`／`CONJ`／`OPEN`／`THM-COND` 记录承重。
  - 未入单的经典结果（Levinson、Harris–Lutz、Mathieu、Landau–Zener、有效 Baker）都没有承重。
  - 未出现 Friedrichs 延拓。
  - O3 保持 `partially_proved`，正式 audit_twenty_seven 为 `OPEN`。
- **证据可复现。**
  - 作者脚本复跑除末行计时外逐字节一致。
  - 三个独立脚本覆盖 8 至 1025 条线、新的频率族（在 $\pi$ 处以恰好满足 (C) 的速度累积、内点 lacunary 累积、强近 0 族、近与精确 $\pi$-共振对加 $\pi$ 线、近临界 $k=0.05$ 与 $-0.1$）、$z=i$ 与实 $z\neq0$，以及原始三项递推。
  - 结果全部与定理 B‴ 一致：$k$ 与预言相差在 0.003 以内（近临界 $k=0.05$ 时为 0.0003 与 0.0016；不计穿越恰好落在测量窗口 $[10^5,10^6]$ 内的单线对照 C1、C1b）；双曲增长率 $A$ 达 4 至 6 位；包络 $-0.751\sim-0.765$；$\sum|P_j(i)|^2$ 收敛。
  - 没有找到与 $k_\infty$ 或包络 $-\frac34$ 不符的数值。

**MINOR 的性质。** 8 条 MINOR 都属于以下几类，不改变任何严格结论：`NUM` 观察的措辞、§0 量词、路线表与模板缺项、输入表缺项、提示词逐项回答的缺漏、前提转述、注释中的小误差、证据标签。建议优先处理三条：

- **O3CR-01：** 观察 8.1 所算的 29 线截断满足 (C)，定理本身适用于它。「(C) 不成立」「表现为非 $\ell^2$」「放大停止增长」等读法与所算对象或数据不符。复核人数值支持把现象读作穿越机制。
- **O3CR-05：** 提示词点名的「模 $\pi$ 的无穷 $\mathbb Q$-秩」没有回答。
- **O3CR-03：** 路线表缺「域条件」，§10 缺若干模板项，「三条适用路线」措辞偏强。

## §2 哈希与输入核对

### 2.1 哈希

见 §0。

- 冻结稿及两份副本、zip、索引、脚本、输出、摘录，哈希全部与指定值或作者记载一致。
- input-corpus 与 zip 逐文件相同。
- 本稿复用的 Library 文件均为已审版本。

### 2.2 作者摘录与语料逐字比对

- **索引记录。** 摘录 JSON 的 `records` 共 23 条：
  - C-ARCH-JACOBI、S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、CCM24-T1-S4；
  - A-JACOBI-RESONANCE、A-CLOSURE-DEFECT、A-RESONANCE-FREQ-ARITH、A-RESONANCE-SPECTRUM、UNVER-RESONANCE-LAST-STEP；
  - A-SEMILOCAL-HAS-BANDS、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC；
  - A-FLOQUET-NO-BLOCK、BLOCKED-A-FLOQUET-BLOCK、A-FLOQUET-BLOCK-LENGTH；
  - A-MOMENTS-LATTICE、A-FREQ-IS-GUDERMANN、A-TWO-CYCLIC-VECTORS；
  - C-PRIME2-RESPONSE-DECAY、C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT；
  - UNVER-C2-CONSTANT-SPLIT、UNVER-C-PROLATE-REALIZATION。

  核对结果：
  - 每条都与 `input-corpus/90-INDEX.jsonl` 中同 id 的记录作为 JSON 对象**完全相等**，全部字段一致；
  - 每个 id 在索引中只出现一次；
  - `missing_records` 为 0。
- **91-SOURCES。**
  - `CLASSIC-JacobiDeficiency`、`CLASSIC-BakerLinearForms`、`CLASSIC-KroneckerWeyl` 三行，分别与语料第 190、203、210 行逐字相同。
  - 摘录记载的 CLASSIC 条目总数为 40，与语料一致，id 列表相同。
  - 语料第 221 行把 von Neumann 扩张理论列为「背景」，与稿件 §1.4 的「背景」标注一致。
- **04-ROUTE-C。**
  - 第 18–26 行、第 113–125 行与摘录逐字相同，含首尾换行。
  - 其中第 115–121 行给出 $W_{\rho,\sigma}=-J_\sigma^2+\rho^2N+cI$、$\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-1/4$，以及「辅助变形保持 $\rho,c$ 不随 $\sigma$ 改变」，与稿件 §1.1 一致。

### 2.3 §1.4 输入表逐行核对（状态、ref、转述、承重）

| 行 | 状态 | ref | 转述 | 承重标注 |
|---|---|---|---|---|
| CLASSIC-JacobiDeficiency | ✓ 经典清单 | ✓ | ✓。原文为「某个（等价地，每个）非实的 $z$」，稿件取 $z=i$，无误 | ✓ 是（经 O3U 引理 3.1′、O2 引理 7.1 与推论 7.1′） |
| von Neumann 延拓理论 | ✓ 背景（与 91-SOURCES 第 221 行口径相同） | — | ✓ | ✓ 只经 O2 引理 7.1 |
| 04-ROUTE-C §C.1–§C.2 | ✓ | ✓ 行号准确 | ✓ | ✓ |
| C-ARCH-JACOBI | ✓ THM | ✓ | ✓ $a_n^2=(n+1)(n+\sigma)$ | ✓（经 O3U 引理 3.2） |
| O3U 各条 | ✓ 本地 reviewed | ✓ | 条目不全，见 O3CR-04 | ✓ |
| O3U 定理 B′ 等 | ✓ | ✓ | ✓ | ✓ 否 |
| O2 各条 | ✓ 本地 reviewed | ✓ | ✓ | ✓ |
| O3F 引理 1.3 | ✓ 本地 reviewed | ✓ | ✓ 与 O3F 第 112–122 行一致（见 §3.9） | ✓ 否 |
| CLASSIC-BakerLinearForms | ✓ | ✓ | ✓「常数只依赖 $n$ 与 $\alpha_1,\dots,\alpha_n$」与第 203 行一致 | ✓ 否 |
| CLASSIC-KroneckerWeyl | ✓ | ✓ | ✓ | ✓ 否 |
| A-JACOBI-RESONANCE | ✓ CONJ | ✓。O3U 表另有「note 出自 single-prime-resonance.md §7」，本表省略，无碍 | ✓ note (c)(d) 与 ⛔ 更正均在 | ✓ 否 |
| A-CLOSURE-DEFECT | ✓ NUM | ✓ | ✓ 七条振幅、「其余 <0.002」、$\max(a,b)\le400$、$n<2000$，以及 $\tfrac11,\tfrac21,\tfrac32,\tfrac53$ 的读法 | ✓ 否 |
| A-RESONANCE-SPECTRUM | ✓ NUM | ✓ 省略了 `.out.txt` 部分，无碍 | 基本准确；但 §7 的读法省略了「$n\le10^3$ 内」与「$j\ge3$ 谐波未分辨」，见 O3CR-06 | ✓ 否 |
| A-RESONANCE-FREQ-ARITH | ✓ THM | ✓ | ✓ $e^{i\Omega_\gamma}=-(1+i\gamma)^4/(1+\gamma^2)^2$；但该记录 concl (b) 的「频率集在模 $\pi$ 下的无穷 $\mathbb Q$-秩」未转述、也未讨论，见 O3CR-05 | ✓ 否 |
| UNVER-RESONANCE-LAST-STEP | ✓ OPEN | ✓ | ✓ | ✓ 否 |
| A-MOMENTS-LATTICE | ✓ THM | ✓ | ✓（Cor B1 的 Diophantine 部分） | ✓ 否 |
| CCM24-T1-S4 | ✓ THM | ✓ | ✓ | ✓ 否 |
| A-DEFICIENCY-NUM 等三条 | ✓ NUM | ✓ | ✓ | ✓ 否 |
| A-FLOQUET-NO-BLOCK、BLOCKED-… | ✓ NUM、WARN | ✓ | ✓ | ✓ 否 |
| S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27 | ✓ THM | ✓ | ✓ | ✓ 否 |
| C-PRIME2 三条 | ✓ THM | ✓ | ✓ O3U 注 8.3 存在，内容相符 | ✓ 否 |
| UNVER-C-PROLATE-REALIZATION | ✓ OPEN | ✓ | ✓ 子问题 (i) | ✓ 目标 |

正文引用了、表中却缺失的记录：A-FREQ-IS-GUDERMANN。第 318 行以 THM 身份引用它，状态正确，摘录 JSON 也收录了它，但它不在 §1.4 表中。见 O3CR-04。

### 2.4 承重核对

- **承重链的组成。**
  - 本地已审的 O3U、O2（逐处核对见 §3.9）；
  - C-ARCH-JACOBI（THM），只用参照序列 $\alpha_m(\sigma)$ 的显式形式；
  - CLASSIC-JacobiDeficiency；
  - von Neumann 延拓理论（背景，经 O2 引理 7.1）；
  - 本文件的初等论证。
- **没有任何 `NUM`／`CONJ`／`OPEN`／`THM-COND` 记录被当作承重前提。**
  - A-JACOBI-RESONANCE（CONJ）、A-CLOSURE-DEFECT（NUM）、A-RESONANCE-SPECTRUM（NUM）、UNVER-RESONANCE-LAST-STEP（OPEN）只出现在 §7 的条件式读数与 §9。
  - 推论 7.1 的输入 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 显式列为本地命名、未证的输入。
- **未入单的经典结果没有被承重地使用。**

  | 结果 | 出现位置 | 用途 |
  |---|---|---|
  | Harris–Lutz／Benzaid–Lutz | 第 27 行 | 只用于文献定位 |
  | Levinson 型渐近 | 第 29、367、372 行 | 只出现在「未证断点」与 §10 |
  | Mathieu 方程、Landau–Zener | 第 88、339 行 | 只出现在 audit_six 行与启发式注 8.2 |
  | 带高度依赖的有效 Baker 界 | 第 84、367 行 | 只在 audit_two 行与 §10 中作为「不在 91-SOURCES」的缺失输入出现 |

  CLASSIC-BakerLinearForms、CLASSIC-KroneckerWeyl 与 O3F 引理 1.3 都标为「不用」，正文也确实没有用到。
- **Friedrichs 延拓。** 全文没有出现（grep 计数为 0）。

### 2.5 提示词合规逐项

| 提示词要求 | 稿件回答 | 判读 |
|---|---|---|
| 写出所需分离条件的准确形式：第一次平均在 $\nu_k\to\pi$ 一侧；第二次平均的「振幅乘积除以频率差」 | 只需 (C)：$\sum\lvert C_k\rvert/\cos(\Omega_k/2)<\infty$（第 18、183 行）；第二次平均截断吸收，不需要任何分离条件 | 明确、准确（§3.3–§3.4 已核） |
| 精确共振对单独记账；O3U 推论 7.3 在可数谱线下是否保持；是否进入与 $2\pi\lambda^2$ 比较的常数 | 引理 5.1(b) 作同频合并；推论 6.1(a)：可数多个精确对不产生额外均值，也不进入门槛 | 明确、准确 |
| 证明二择一或给出条件下的部分结论；临界情形与不满足条件的配置单列 | 定理 B‴(i)(ii)(iii)；§8 第 1–5 项 | 明确；§8 中 `NUM` 部分的措辞问题见 O3CR-01 |
| $\{2,3\}$ 的数值谱线落在条件的哪一侧：主集加近 1 族；$\Omega_2+\Omega_3=\pi$ 与模 $\pi$ 的无穷 $\mathbb Q$-秩；近 1 族在 0 处无小除数；Baker 间隙；加法关系；振幅衰减标为条件 | §7 读数与 §2 audit_two 行逐项作答；**唯独「模 $\pi$ 的无穷 $\mathbb Q$-秩」没有任何回答** | 见 O3CR-05 |
| 实际链的谱线形状不是定理；只给以显式输入为条件的类定理 | §0、§1.2、§7、§10 口径一致 | 准确 |
| 至少比较三种适用且机制不同的路线，写明准确输入、**域条件**、参数损失和未证断点；不足三条须说明原因，不凑数 | §2 表没有「域条件」列；audit_six 的参数损失为「—」；「三条适用路线」的说法偏强 | 见 O3CR-03 |
| 经典结果不在清单时须自证，或单列且不承重 | 符合（§2.4） | 合规 |
| 不擅用 Friedrichs 延拓 | 未出现 | 合规 |
| 较弱接口与 `NUM` 单列，不冒充一般结论 | 条件式与 `NUM` 均单列；观察 8.1 标 `NUM`，注 8.2 标启发式 | 合规；措辞问题见 O3CR-01 |
| Q 检验四项 | 第 95 行四项俱在 | 合规；Q-CONTROL 中「越界对照」的措辞见 O3CR-01 |
| §10 障碍记录按替代路线库 §8 模板 | 基本按模板；audit_two、audit_six 缺若干项 | 见 O3CR-03 |
| O3 保持 `partially_proved`；正式 audit_twenty_seven 为 `OPEN` | 第 29、374 行 | 合规 |
| 完成一个子命题后停止；不开展 O4 后续或 Z1；只写 Library；不提交 | 第 5 行；§10 只写「拟」登记 Z1 事项 | 合规（就被审稿件所能判断的范围而言） |

## §3 逐条数学核对

### 3.1 定义 3.1、引理 3.2、引理 3.3（可数三角符号类）

- **定义 3.1 自洽。**
  - 由 $|c^\nu_j|\le\|c^\nu\|_{\mu,0}j^\mu$，表示级数对每个 $j$ 绝对收敛。
  - 由 $F=-F$、$c^{-\nu}=\overline{c^\nu}$（$\nu\in\{0,\pi\}$ 时 $c^\nu$ 为实），级数之和为实。
  - 均值 $\langle f\rangle=c^0$ 依赖所取的表示。稿件第 105 行写明「所有均值都对文中显式构造的表示取」，全文也确实如此：$\mu_j$、$\langle E''\rangle$ 都取自显式构造的乘积表示。
  - 加权范数 (1) 排除了 $\nu=0$；$F$ 有限时退化为 O2 的 $\mathcal T^\mu_k(F)$。
  - 注意：O2 注 4.2′ 证明「均值与表示无关」时，用的是窗口平均与 $\min_\nu|e^{i\nu}-1|>0$；当频率在 0 处累积时，这一论证不直接适用。稿件没有使用该注；而定理的门槛量 $C_\pi$ 是 $a$ 本身的 Bohr 系数（见 O3CR-09），与所选分解无关。因此这里没有缺口。
- **引理 3.2(a)(b)。** 正确。
  - Leibniz 公式 $\Delta^i(cd)_j=\sum_{l=0}^i\binom il(\Delta^lc)_j(\Delta^{i-l}d)_{j+l}$ 由 $\Delta(fg)=(\Delta f)\,Sg+f\,\Delta g$ 归纳得到。
  - $(j+l)^t\le2^{|t|}j^t$（$0\le l\le k<j$）给出 $K=\sum_l\binom il2^{|\eta-i+l|}$，只依赖 $k,\eta$。
  - 二重级数满足 $\sum_{\nu,\nu'}\|c^\nu\|\|d^{\nu'}\|<\infty$，因此可按 $\omega=\nu+\nu'$ 重排。
  - 由 $\overline{c^\nu d^{\nu'}}=c^{-\nu}d^{-\nu'}$ 得 $e^{-\omega}=\overline{e^\omega}$。
  - 乘以符号时，各频率乘以同一个符号，除数不变，所以加权范数的界成立。
- **引理 3.2(c)。** 正确。$S$ 的表示为 $c^\nu_{j+1}e^{i\nu}$，频率与除数都不变。
- **引理 3.2(d)。** 正确。
  - 由 $\Delta_j=S_m^2-I=(S_m+I)\Delta_m$ 得 $|\Delta_j^ic^\nu_{2j+s}|\le2^i\max_l|(\Delta_m^ic^\nu)_{2j+s+l}|$。
  - 同为 $2\nu$ 的频率（$\nu$ 与 $\nu+\pi$）用三角不等式合并。
  - 链频率 $\pi$ 由 $\nu=\pm\frac\pi2$ 合并而来，系数为 $2\,\mathrm{Re}(c^{\pi/2}e^{i\pi s/2})$，是实数，符合定义。
  - 链频率 0 只来自 $\nu\in\{0,\pi\}$。
- **引理 3.2(e)。** 正确。
  - 取有限对称集 $F'\ni0$，使 $\sum_{\nu\notin F'}\|c^\nu\|_{\mu,0}\le\delta$。则 $\sup_jj^{-\mu}|f_j-f^{F'}_j|\le\delta$ **对一切 $j\ge j_0$ 一致成立**，这正是第 3 步需要的一致性。
  - 头部保留了 $c^0$，所以均值不变。
- **引理 3.3。** 正确。
  - 逐项有 $\Delta(c_je^{i\nu j})=c_j(e^{i\nu}-1)e^{i\nu j}+\Delta c_j\,e^{i\nu(j+1)}$。
  - 系数 $c^\nu/(e^{i\nu}-1)$ 的 $\|\cdot\|_{\mu,1}$ 之和恰为 $\|f\|^\flat_{\mu,1}$。
  - $-\nu$ 处的系数为 $\overline{c^\nu}/(e^{-i\nu}-1)=\overline{c^\nu/(e^{i\nu}-1)}$，故 $\int f^{\rm osc}$ 为实。
  - 余项满足 $|r_j|\le\sum_\nu\|c^\nu\|_{\mu,1}j^{\mu-1}/|e^{i\nu}-1|$。

### 3.2 定理 A‴（重点）

**第 1 步。** 与 O3U 定理 A″ 第 1 步相同。该步只用到：

- $\pi_j=\Pi_j-\Pi_{j+1}$；
- 幂零性；
- $\|L_j^{\pm1}\|\le1+|\Pi_j|$。

复核人重算了 $L_{j+1}(I+\mathrm{Nil}(-\pi_j))L_j^{-1}=I$ 与 $L_{j+1}G_jL_j^{-1}=G'_j$（对一般 $\varrho$），二者均成立。作者 [S] 的 sympy 核对复跑后同样为真。

**第 2 步（手推）。** 记 $X_j=\varepsilon_jG'_j+E'_j+U'_j+R'_j$。

1. 先算 $B_j$。由
   $$T^{(1)}_{j+1}-T^{(1)}_j=\varepsilon_j\Delta Y_j+(\Delta\varepsilon_j)Y_{j+1},\qquad \Delta Y_j=G'_j-\bar N_j+\mathfrak r_j,$$
   得
   $$B_j=X_j+\varepsilon_jX_jY_j-\varepsilon_j(G'_j-\bar N_j)-\varepsilon_j\mathfrak r_j-(\Delta\varepsilon_j)Y_{j+1}=\varepsilon_j\bar N_j+E'_j+U'_j+\varepsilon_j^2G'_jY_j+\rho_j .$$
   其中 $\rho_j$ 与第 159 行逐项相同。
2. 再估计 $\rho_j$。由 $\varepsilon_j\|Y_j\|\le\frac12$，$\|\rho_j\|\le\frac32\|R'_j\|+Kj^{-3/2}$。$\varepsilon_j\mathfrak r_j$ 与 $(\Delta\varepsilon_j)Y_{j+1}$ 都是 $O(j^{-3/2})$，可和。
3. 展开逆矩阵。$(I+A)^{-1}=I-A+A^2(I+A)^{-1}$ 成立，故
   $$(T^{(1)}_{j+1})^{-1}B_j=B_j-\varepsilon_{j+1}\varepsilon_jY_{j+1}\bar N_j-\varepsilon_{j+1}Y_{j+1}\bigl(E'_j+U'_j+\varepsilon_j^2G'_jY_j+\rho_j\bigr)+\varepsilon_{j+1}^2Y_{j+1}^2(T^{(1)}_{j+1})^{-1}B_j .$$
   - 第三项为 $O(j^{-3/2})+O(\|\rho_j\|)$。
   - 第四项为 $O(j^{-1})\cdot O(j^{-1/2}+\|R'_j\|)$。
   - 由 $\varepsilon_{j+1}\varepsilon_j-\varepsilon_j^2=O(j^{-2})$，第二项可以换成 $\varepsilon_j^2$。
4. 结论。得到 (5)：
   $$E''_j=E'_j+\varepsilon_j^2\bigl(G'_jY_j-Y_{j+1}\bar N_j\bigr).$$
   这就是 (D3⁺) 中的序列，与 O2 (14) 的形状一致（$N_{k_j}\to\bar N_j$）。

这一步只用到 (4)，以及 $Y$、$G'$、$\bar N$、$L^{\pm1}$ 的有界性，不涉及任何频率。

**第 3 步（截断第二次平均）。** 合法，没有循环依赖。依赖次序是单向的：

1. 先给定 $\delta$。由引理 3.2(e) 得有限的 $F'$；有限集自动满足 $d_{F'}>0$。
2. 于是 O2 引理 4.4 适用于头部：
   - $Z\in\mathcal T^{-1}_1(F')$，$\|Z_j\|\le K_\delta/j$，$\|\mathfrak s_j\|\le K_\delta j^{-2}$；
   - 阈值 $j(\delta)$ 使 $T^{(2)}$ 可逆且 $\|Z\|\le\frac12$；
   - 交叉项都可和，包括 $O(\varepsilon_j\|Z\|)$（含 $\varepsilon\bar NZ_j-Z_{j+1}\varepsilon\bar N$，不需要交换性）、$O(\|Z\|\|U'\|)$、$O(\|Z\|\|E''_{\rm t}\|)$ 与 $O(\|R''\|)$；它们的常数依赖 $\delta$。
3. **另一方面，与 $\delta$ 无关的量**有：
   - $\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$，因为头部保留了零频系数；
   - $\mu_\infty,k_\infty,\varkappa_V$；
   - 非可和项的系数 $u''=(1+\Pi^*+\tau)^2\mathfrak u+\delta$。
4. 因此最终指数只依赖 $u''$，常数 $K_{\tau'}$ 经 $\delta(\tau')$ 依赖 $\tau'$。$\tau'\to0$ 时常数可以发散，这正是 $\eta=0$ 时去不掉 $\tau$ 的原因；稿件如实写出了这一点（第 166 行、第 19 行「代价」）。
5. 尾部界 $\|E''_{{\rm t},j}\|\le\delta/j$ 对一切 $j$ 一致成立（见 §3.1）；它是实矩阵，作为无结构项并入 $U''$，没有隐含的一致性要求。

**结论：「第二次平均不需要任何小除数下界」这一核心主张成立。** 代价全部计入「任意小的指数损失」：指数对 $\delta$ 连续，常数不一致。

**第 4–6 步。** 照搬 O3U 是合法的：

- **第 4 步**只用到 $D_j=\varepsilon_j(\bar N_j-N_\infty)+\langle E''\rangle_j$ 为实且元素属于 $\mathcal S^{-1}_1$：$\varepsilon\in\mathcal S^{-1/2}_\infty$，$\bar N-N_\infty$ 的元素属于 $\mathcal S^{-1/2}_1$，$\langle E''\rangle\in\mathcal S^{-1}_1$。由此得到 O3U (12)、特征值与 $V_j=V_\infty+\mathcal S^{-1/2}_1$，与频率个数无关。
- **第 5 步：**
  - 行列式记账 $\det\Lambda_k\le|\det M^{(3)}_k|(1+(2+\tau)\|U''_k+R'''_k\|)$ 来自 $\det(\Lambda+P)=\det\Lambda+\mathrm{tr}(\mathrm{adj}\Lambda\,P)+\det P$ 与 $\Lambda\to I$；
  - $U''$ 只以范数 $u''/j$ 进入；
  - 由 (A6) 与 $\det\mathcal K\to1$，$\prod|\lambda^\pm|\le K_2n^{-\beta+(1+\tau)u''}$。
- **第 6 步：**加上 $\exp\sum\|U^\sharp\|/|\lambda|$，得到指数 $(1+\tau)^2(1+\varkappa_V)u''$；令 $\tau,\delta\to0$，即得 $c_A\mathfrak u+\tau'$。

**(ii)。** 正确，且确实不需要 (A6⁻)。

- **特征值显式。** 这里 $\Lambda_j=I+\varepsilon_j\bar N_j$ 不含 $\langle E''\rangle$，$\mathrm{tr}\,\bar N_j=0$，$\bar N_j^2=-k_jI$，所以特征值恰为 $1\pm\varepsilon_j\sqrt{|k_j|}$，不必经行列式求 $|\lambda^+|$。
- **特征向量。** 复核人验算：取 $v=(1,-\mu\pm\sqrt{|k|})^{\mathsf T}$，第二行 $-(k+\mu^2)-\mu x$ 与 $\lambda x$ 均等于 $-k-\lambda\mu$。
- **锥引理条件逐项满足。**
  - $\lambda^\pm\in[\frac12,2]$；
  - $\lambda^+-\lambda^-=2\omega_j$；
  - $\omega_j\ge c_0j^{-1/2}$；
  - $\|P_j\|\le\upsilon/j+\varsigma_j\le\frac1{100}$，其中 $\upsilon$ 可以任意大（锥引理中 $\mathfrak S_j\to0$ 与 $\upsilon$ 无关）。
- **增长估计。**
  - $\log(1+x)\ge x-x^2$ 在 $|x|\le\frac12$ 上成立；
  - $\sum\omega_j^2$、$\sum\zeta_j$ 都是 $O(\log n)$；
  - $\omega_j-c_\varepsilon\sqrt{|k_\infty|}j^{-1/2}=O(j^{-1})$；
  - 由此 $|\xi_n|\ge K^{-1}n^{-K}e^{2c_\varepsilon\sqrt{|k_\infty|}\sqrt n}$，多项式损失被吸收。
- **回到原变量。** $W_n=L_n^{-1}T^{(1)}_nV_nz_n$。

**注 4.1。** 陈述准确：

- 在 O3U 定理 A″ 的假设下，取 $Y=\int(G'-\langle G'\rangle)$，(D2)(D3)(D3⁺) 成立；
- $F'$ 取全部频率时没有尾部，$\mathfrak u=0$ 时指数为 $-\beta$；
- 定理 A‴(ii) 比 A″(ii) 少用 (A6⁻)，原因如上。

另一点可以注意（见 O3CR-10）：在定理 B‴ 中，若 $\mathcal K$ 有限，$E''$ 的表示也是有限的，同样没有尾部。

### 3.3 引理 5.1

**(a)** 正确。

- 单条线在变量 $m$ 中属于 $\mathcal A^{1/2}_\infty$，$\|\delta\|_{1/2,3}\le K\sum|C_k|$，而 (C) 蕴含 $\sum|C_k|<\infty$。
- 链变量中各量的类属由引理 3.2(b)–(d) 与光滑符号得到。
- $\varrho=\varrho^{\rm q}+\varrho^{\rm lin}$ 正是把 O3U (21) 的分子按 $d$ 的次数分组。

**(b)** 正确。

- **(10) 的代数。** 由
  $$\delta_{m-1}-\delta_{m-2}=\mathrm{Re}\sum_kC_ke^{i\varphi_k}e^{i\Omega_k(m-2)}\bigl(e^{i\Omega_k}\sqrt{m-1}-\sqrt{m-2}\bigr)$$
  与 $e^{i\Omega}\sqrt{m-1}-\sqrt{m-2}=(e^{i\Omega}-1)\sqrt{m-1}+(\sqrt{m-1}-\sqrt{m-2})$，逐项得到 (10)。
- **系数与除数。**
  - 链变量中 $e^{i\Omega(m_j-2)}=e^{2i\Omega j}e^{i\Omega(r-2)}$；$\Pi^{\rm a}$ 在 $2\Omega_k$ 处的系数为 $-\frac12\mathfrak w_j\sqrt{m_j-1}C_ke^{i\varphi_k}e^{i\Omega_k(r-2)}(e^{i\Omega_k}-1)$，其中 $\mathfrak w_j\sqrt{m_j-1}\in\sqrt{2/\kappa}(1+\mathcal S^{-1}_\infty)$。
  - 恒等式 $|e^{2i\Omega}-1|=|e^{i\Omega}-1|\,|e^{i\Omega}+1|$，且 $|e^{i\Omega}+1|=2\cos\frac\Omega2$（$0\le\Omega\le\pi$）。
  - 所以每条线对加权范数的贡献为 $\frac{|C_k|}{4\cos(\Omega_k/2)}\|\mathfrak w\sqrt{m-1}\|_{0,1}$，两项合计不超过 $K|C_k|w(\Omega_k)$。
- **同频合并。** 在 $[0,\pi]$ 内两两不同的频率中，$2\Omega_k\equiv\pm2\Omega_l$ 只可能是 $\Omega_k+\Omega_l=\pi$，这时二者的除数相同，用三角不等式即可。$e^{\rm str}$ 只有有限个频率，非零者的除数有正下界。
- **端点频率。**
  - $\Omega_k=0$ 的线，主部因子 $e^{i0}-1=0$；
  - $\Omega_k\to0$ 的线，比值 $\to\frac12$，没有小除数；
  - $\Omega_k=\pi$ 的线只有链频率 0，不进入加权范数。
- **余部界。** $0\le\sqrt{m-1}-\sqrt{m-2}\le\frac1{2\sqrt{m-2}}$ 与 $\mathfrak w\le Kj^{-1/2}$ 给出 $|\Pi^{\rm r}_j|\le Kj^{-1}\sum|C_k|$。复核人独立数值：$j|\Pi^{\rm r}_j|\le0.246$（§4.3）。

**(c)** 正确。

- **$\pi$ 线。** $\mathrm{Re}[C e^{i\varphi}(e^{i\pi}-1)e^{i\pi(m_j-2)}]=-2(-1)^rC\cos\varphi$，于是 $\Pi^{\rm a}$ 得到 $2(-1)^rC_\pi\mathfrak w_j\sqrt{m_j-1}\to2\sqrt2(-1)^rC_\pi/\sqrt\kappa=\mu_\infty$。
- **与 O3U 引理 6.1′(b) 相容。** 把 $\pi$ 线在 $g^{\rm a}$、$g^{\rm r}$ 中的部分相加，得到 $-(-1)^rC_\pi(\sqrt{m_j-1}+\sqrt{m_j-2})$，与 O3U 的 $\langle g\rangle$ 相同。
- **$e^{\rm str}$ 的零频贡献。** 为 $\mathfrak w\cdot\mathcal S^{-1}_2$ 或 $\mathfrak w\cdot\mathcal S^0_3$，均属于 $\mathcal S^{-1/2}_2$。
- **数值。** 复核人在四族不同配置上测得：$j\ge10^5$ 时 $|\mu_j-\mu_\infty|\le7.2\times10^{-4}$（§4.3）。

**(d)(e)** 正确：$|\delta_m|\le(\bar C+\tau)\sqrt m$ 由 $\limsup$ 的定义得到；O3U (21) 对任意实序列 $d$ 精确成立。

### 3.4 引理 5.2 与「一阶小除数只在 $\Omega\to\pi$」

**(11) 的手推。** 记 $\omega_j:=1/(\kappa j\mathfrak w_j^2)-1$。

- 由 $\frac{h_j}{\kappa(j+1)}+\frac{h_j}{\kappa j(j+1)}=\frac{h_j}{\kappa j}$，得
  $$F_{j+1}-F_j+\frac{h_j}{\kappa j(j+1)}=\frac{h_j-h_{j-1}}{\kappa j}.$$
- 由 $\Pi_j=-\mathfrak w_jg_j$，得
  $$-\Pi_j^2-\omega_j\Pi_j^2=-\frac{g_j^2}{\kappa j}.$$

两式相加，右端正好是 $\varrho^{\rm q}_j+\Pi^2_{j+1}$。**这是对任意实序列 $d$ 都成立的代数恒等式。**

**独立核验。**

- 复核人取 $|d_m|$ 达 $10^3$ 的随机序列（远超 $O(\sqrt m)$），以 60 位精度核对，相对残差为 $1.9\times10^{-65}$（§4.3 [I]）。
- 在各配置上，(11) 的双精度残差 $\le5.6\times10^{-16}$。

**界。**

- $\omega_j=\frac{4(j-1)^3}{j\alpha^2_{m_j-1}}-1$。其中 $\alpha^2_{m_j-1}=m_j(m_j-1+\sigma)$，所以 $\omega$ 是 $1/j$ 的解析函数，且在 $1/j=0$ 处为零，故 $\omega\in\mathcal S^{-1}_\infty$。
- $|h_j|\le Kj$ 与 $\Pi$ 有界给出 $|\varrho^{\rm rem}|\le K/j$。这两个界需要 $d=O(\sqrt m)$。正文第 235 行的量词「在 (H1′)–(H4′) 下」写得准确；§0 第 3 条却把恒等式的普适性和界的前提混在一起，见 O3CR-02。

**「一阶小除数只出现在 $\Omega\to\pi$ 处」成立。** 第一次平均需要原函数的有以下几部分：

1. $(2,1)$ 元的全部二次项：经 (11) 以 $Y_{21}=-(\Pi^2+F)$ 精确处理，不涉及除数；
2. $(2,1)$ 元的线性项：$\varrho^{\rm lin}$ 已移入 $E$，乘了 $\varepsilon_j$，是 $O(j^{-1})$，属于第二次平均；
3. 对角元：只含 $\Pi^{\rm a}$ 的振荡部，其比值为 $1/(2\cos\frac\Omega2)$；
4. $\Pi^{\rm r}$：$O(j^{-1})$，并入 (4) 的误差。

$\Omega_k=0$ 的线、$\Omega_k\to0$ 的线以及 $e^{\rm str}$ 都已在 3.3(b) 中逐一处理。

### 3.5 引理 5.3（$E$ 的显式形式 (13)）

逐元素对照 O3U 引理 6.3′ 的证明 (i)–(v)。记 $A^{\rm str}_j=\alpha\alpha(1+X)$，$X=X^{\rm lin}+X^{\rm q}$，其中 $|X^{\rm q}|\le K/j$。

- **(1,2) 元。**
  $$\frac{s_{j-1}}{A^{\rm str}_j}=\varepsilon_j(1+\mathcal S^{-1})\bigl(1-X^{\rm lin}+O(j^{-1})\bigr)=\varepsilon_j-\varepsilon_jX^{\rm lin}_j+O(j^{-3/2}).$$
  丢入 $R$ 的项有两类：$\varepsilon_j\cdot O(j^{-1})$；以及 O3U (i) 中 $s_{j-1}/A_j-s_{j-1}/A^{\rm str}_j$ 那部分，由 $|A-A^{\rm str}|\le Kj(\eta+|t|)+K$ 可和。
- **(2,1) 元。** 由精确的 (21) 得 $-\pi_j-\varepsilon_j(1+\varrho^{\rm q}_j)-\varepsilon_j\varrho^{\rm lin}_j$。$\Delta H$ 与 $\mathcal Q^{\rm sm,2}$ 同 O3U；$\Phi(\alpha,e^{\rm sm})/s-\Delta H=O(\eta j^{-3/2})$；$\mathcal Q^t/s$ 与 $z/s$ 可和。
- **(1,1) 元。**
  - $s_j\pi_j/A^{\rm str}=\varepsilon_j\pi_j-\varepsilon_j\pi_jX^{\rm lin}+O(j^{-3/2})$，因为 $\pi$ 有界；
  - $\kappa j(1+\varrho)/A^{\rm str}=\kappa j(1+\varrho)/(\alpha\alpha)+O(j^{-3/2})$，因为 $\varrho$ 有界；
  - 其余各项 $Q/A_j-Q/A^{\rm str}_j$、$\mathcal Q^t/A$、$z/A$ 同 O3U，可和。
- **(2,2) 元。** $(1-\frac1j)^{3/2}=1-\frac3{2j}+O(j^{-2})$。
- **(v) 与类属。** (24) 只用到 $\bar C$。$E$ 的元素属于 $\mathcal A^{-1}_2$，且 $\|E\|\le K/j$。

**丢入 $R$ 的项全部可和。**

**独立数值核验。**

- 复核人另算了一套：$Q$ 按 $B_j+A_j+A_{j-1}$ 直接计算，$\varrho$ 按 O3U (21) 的显式公式计算。在这种算法下 $R$ 的 $(2,1)$ 元确实在检验 (21)，而不是按定义恒为零。
- 结果：在四族配置、8 至 1025 条线、$j=10^3\sim10^6$ 上，$j^{3/2}\|R_j\|\le112$，对 $j$ 与线数都无增长（§4.3）。
- 分元素看：$(2,1)$ 元在舍入水平，$(2,2)$ 元 $\to0$，余项只由 $(1,1)$、$(1,2)$ 两元承担。这与上面的手推一致。

### 3.6 定理 B‴ 的证明

**预剪切。** 复核人重算了 $(I+\mathrm{Nil}(b))G(I-\mathrm{Nil}(a))-G$：

- 结果为 $\begin{pmatrix}-ag_{12}&0\\-ag_{22}+b(g_{11}-ag_{12})&bg_{12}\end{pmatrix}$；
- 当 $g_{22}=0$ 时，它只依赖第一行；
- $G^{\rm q}$ 与 $G$ 的第一行相同，$(2,2)$ 元都为零，所以 O2 (31) 在 $G^{\rm q}$ 下照样成立；
- $E$ 的 $(2,2)$ 元 $-\frac3{2j}$ 只产生 $O(|H|/j)$ 的修正，可和；
- (26) 的五项与 $c_B=4\mathfrak c$ 复算无误。

**(15) 逐元素。**

| 元 | 计算 | 差值 |
|---|---|---|
| (1,1) | $G'_{11}-\bar N_{11}=(S\Pi^{\rm a})^{\rm osc}_j+\Pi^{\rm r}_{j+1}$，$\Delta\mathcal P=(S\Pi^{\rm a})^{\rm osc}+r^{\mathcal P}$ | $r^{\mathcal P}-\Pi^{\rm r}_{j+1}$ |
| (1,2) | 两边都为 0 | 0 |
| (2,1) | $G'_{21}-\bar N_{21}=-(\varrho^{\rm q}_j+\Pi^2_{j+1})$，$\Delta Y_{21}=-(\varrho^{\rm q}_j+\Pi^2_{j+1}-\varrho^{\rm rem}_j)$（由 (11)） | $\varrho^{\rm rem}_j$ |
| (2,2) | 同 (1,1)，反号 | $-r^{\mathcal P}+\Pi^{\rm r}_{j+1}$ |

与 (15) 一致，范数 $\le K/j$。

**$\bar N$ 的选取。** $\bar N_j=\widehat N(\mu_j,1-\mu_j^2)$ 的 $(2,1)$ 元为 $-1$，$\det\bar N=1-\mu^2$。$k_\infty=1-8C_\pi^2/\kappa$ 的算术为 $\mu_\infty^2=8C_\pi^2/\kappa$、$\kappa=16\pi\lambda^2$。

**(D3⁺)。** 所涉各量的元素分别属于：

- $\Pi\in\mathcal A^0_3$，$\varrho^{\rm q}\in\mathcal A^0_2$，$\mathcal P\in\mathcal A^0_1$，$F\in\mathcal A^0_3$；
- $\mu\in\mathcal S^0_3$；
- $E\in\mathcal A^{-1}_2$。

再由 $\varepsilon^2=\kappa/(4j)$，得 $E''\in\mathcal A^{-1}_1$。

**(A4)–(A6)。** $\mathfrak u=(1+\tau')c_B\eta$；$\widehat R$ 可和；$\det\widehat M_j=(1-\frac1j)^{3/2}$，即 $\beta=\frac34$。

**(i)。**

- 常数：$c_A\le(1+\varkappa_V)\mathfrak c^2$，故 $c_A\mathfrak u\le(1+\tau')c_*\eta$。
- 由 (7) 化为 (18)：$1+\mu_\infty^2+k_\infty=2$，判别部分为 $4q_\pi$，$\varkappa_V=(1+\sqrt q)/\sqrt{1-q}$。
- 当 $c_*\eta<\frac14$ 时 $P(i)\in\ell^2$。这里所引的「O3U 引理 3.1′(c)」在抽象正数列下的准确出处是 O2 引理 3.1(iv)，见 O3CR-04。

**(ii)。** 论证与 O3U §6.4(ii) 相同：

- 若 $u\in\ell^2$，则 $|y_{j-1}|/s_{j-1}\le Kj^{1/2}\|u\|$，于是 $|\widehat W_j|=O(j^{1/2})$，与指数增长矛盾；
- 再由 O2 推论 7.1′ 得结论；
- 这里 $\eta$ 只需有限，$z$ 只进入可和项。

### 3.7 推论 6.1、6.2 与注 6.3

**推论 6.1。** 正确。

- 证明只用到 $C_\pi=0$、$m_0$ 的选取（$\alpha_m\ge m$）与定理 B‴(i)。
- (a) 与 O3U 推论 7.3 的关系表述准确：可数多个精确对在链变量中给出 $2\Omega_k\equiv-2\Omega_l$；它们在 $(2,1)$ 元中产生的、依赖相位的零频二次分量经 (11) 进入精确导数；其余乘积项（$E''$ 中）的零频部分只进入 $\langle E''\rangle$，即进入 $D_j$，由行列式控制。门槛只依赖 $C_\pi$。
- (b) 正确：定理中没有任何组合频率条件。

**推论 6.2。** 正确。

- $\gamma>1$ 时，$\frac{\Omega_\gamma}2=2\arctan\gamma-\frac\pi2$，$\cos\frac{\Omega_\gamma}2=\sin(2\arctan\gamma)=\frac{2\gamma}{1+\gamma^2}$。
- $\gamma<1$ 时，$|\Omega_\gamma|=\Omega_{1/\gamma}$，表达式在 $\gamma\mapsto1/\gamma$ 下不变。
- $\frac\gamma2\le\frac{1+\gamma^2}{2\gamma}\le\gamma$（$\gamma\ge1$），故 $\mathcal G$ 无界时 (C) 等价于 $\sum|C_\gamma|\gamma<\infty$。这也覆盖了 A-JACOBI-RESONANCE 未更正 concl 中「对一切 $\gamma\in\Gamma_+$ 求和」、频率向 $\pi$ 累积的读法。
- 「$x_\gamma=2\gamma/(\gamma^2+1)$ 是该记录 concl 中的共振点」与语料一致。

**注 6.3。** 相容性计算正确：

- (11) 在表示层面逐系数成立，两端的均值相同；
- $\langle\Pi^2+F\rangle$ 的差分是 $O(j^{-1})$；
- 加上 $\langle\varrho^{\rm lin}\rangle$，即得 O3U (22)。

但括注「$\langle\varrho^{\rm lin}\rangle\in\mathcal S^{-1/2}_2$（只来自 $\pi$ 线与 $e^{\rm str}$）」不准确。复核人逐项计算如下：

| 来源 | 对 $\langle\varrho^{\rm lin}\rangle$ 的贡献 |
|---|---|
| $\pi$ 线 | $O(j^{-1/2})$（$\Phi(d,\alpha)$ 与 $\mathfrak b$ 的零频为 $\asymp\sqrt j$）。$j^{-1/2}$ 阶只来自它 |
| $e^{\rm str}$ | $O(j^{-1})$ |
| 常数项 $(\frac\kappa2r+c+\Phi(\alpha,\alpha))/(\kappa j)$ | $O(j^{-1})$ |
| $\Omega=0$ 的 $\sqrt m$ 线 | $O(j^{-3/2})$ |

见 O3CR-07。

### 3.8 §7：$(\mathrm S^\infty)$、推论 7.1 与 $\{2,3\}$ 读数

**$(\mathrm S^\infty_{\mathcal P,\sigma})$。** 量词顺序正确：线表在前、不随 $\eta$ 变，分解在后、可随 $\eta$ 变，与 O3U 处置后的 $(\mathrm S)$ 一致。

**推论 7.1。** 正确。

- $c_*=4(1+\varkappa_V)\mathfrak c^3$ 只经 $C_\pi$、$\bar C$ 依赖线表，经 $\lambda$ 依赖参数，不依赖 $\eta$。因此可以先固定 $\tau'$，再取 $\eta$。
- (b)、(c) 正确。

**与 O3U 引理 8.2 的关系。** 「严格更弱」应理解为作为对正数列的性质类严格更弱。要构造在 $(\mathrm S^\infty)$ 中而不在 $(\mathrm S)$ 中的例子，需要线表满足 (C)，且余项具有 $\eta$ 分解；稿件两点都写了。「在条件式层面闭合 O3U §8 的缺口」这一说法以这两点为前提，表述可以接受。

**$\{2,3\}$ 读数中各前提的状态。**

| 前提 | 稿件所标状态 | 核对 |
|---|---|---|
| 频率律 | 对 $d_n$ 为 CONJ（A-JACOBI-RESONANCE），对驱动项为 THM（A-FREQ-IS-GUDERMANN，只关于 $\mathcal C^{(k)}_{nn}$） | 均与语料一致 |
| 支撑：主集加近 1 族 | NUM | A-CLOSURE-DEFECT 的 $\max(a,b)\le400$、$n<2000$，以及 A-JACOBI-RESONANCE ⛔ 更正，均与语料一致 |
| 振幅绝对可和 | 列为条件 | 正确 |
| 振幅为常数、余项具有 $\eta$ 分解 | 列为前提 | 对 A-RESONANCE-SPECTRUM 的转述欠完整，见 O3CR-06 |
| 无 $\pi$ 线 | 由 $\lvert\Omega_\gamma\rvert<\pi$ 与 $\gamma$ 有界得出 | 以支撑前提为条件，正确 |

其他两点：

- 「$\Omega_2+\Omega_3=\pi$ 由推论 6.1(a) 无害」正确。
- 「O3F 引理 1.3 控制 $|\log\gamma|$；近 $\pi$ 和频是加法关系，不由它控制」与 O3F 第 112–122 行一致。该引理 (a) 为 $|\log\gamma|>\max(2,\|e(\gamma)\|_\infty)^{-C_{\mathcal P}}$；audit_two 行省略了 $\max(2,\cdot)$，无碍。

**未回答的一项。** 提示词点名的「频率集在模 $\pi$ 下的无穷 $\mathbb Q$-秩」没有回答，见 O3CR-05。

### 3.9 被引用的 O3U、O2、O3F、O3B 条目逐处对照

凡稿件写「逐字成立」「同 O3U …」之处，复核人都核对了被引论证是否用到频率集有限：

- **O3U 定理 A″。**
  - 第 1 步：只用 $\pi_j=\Pi_j-\Pi_{j+1}$ 与幂零性，不用有限性。
  - 第 4 步：只用 $D\in\mathcal S^{-1}_1$ 与 (12) 的代数，不用有限性。
  - 第 5、6 步：只用范数与行列式，不用有限性。
  - (ii) 的 $V^-_\infty$ 与 (13)：不用有限性。
  - 引理 5.1（锥）：抽象引理，不用有限性。
- **O3U 引理 6.1′。** (a)(b)(c)(e) 只用 $d$ 的界与 (I1)(I2)，对可数表示同样成立；其中 (b) 已在 3.3(c) 复算。
- **O3U 引理 6.3′ 的证明 (i)–(v)。**
  - (i) 用 $|A-A^{\rm str}|$ 的界与 $X$ 的展开，只需 $|d|\le K\sqrt m$；
  - (ii) 用精确的 (21) 与 $t$、$e^{\rm sm}$ 项的界；
  - (iii) 用 $|Q^{\rm str}|\le Kj^{3/2}$ 与 $\pi,\varrho$ 有界；
  - (iv) 与频率无关；
  - (v) 只用 $\bar C$；
  - 以上都不依赖有限频率集。原文中「$\mathcal T^{-1}_1$」的概括被稿件写成显式的 (13)，已在 3.5 逐项核对。
- **O3U §6.4。** (25)(26) 只用 $G$ 的第一行与 (24)。
- **O3U 其余条目。** (4)、(7)、(16)、(18)、(19)–(21)、(22)，§6.1 的标准形，推论 7.3、8.1、引理 8.2、注 8.3，§10 的 (b′) 草图三点观察（与 O3U 第 492 行一致），均与原文相符。
- **O2。**
  - 定理 A 第 2 步：给定 (4) 后是纯代数展开。
  - 第 3 步：只对有限头部使用。
  - 引理 4.4：有限集 $d_F>0$。
  - 引理 4.5 的证明：即 $\Delta_j=(S_m+I)\Delta_m$。
  - (11)(12)(21)(22)(31)(32)，引理 7.1，推论 7.1′。

  核对无误；它们都不依赖有限频率集，或者只被用于有限头部。
- **O3F 引理 1.3。** 原文 (a)(b)(c) 与稿件的转述一致。
- **O3B。** 「O3B 的边界数据用 $\eta=0$ 有限谱线类的 Levinson 型渐近」与 O3B 定理 C 一致。O3B 注 5.2 的标架图卡对一切极限圆链成立，可以补述，见 O3CR-10。

### 3.10 §8 与观察 8.1、注 8.2

- **第 1、3、4、5 项。** 属于严格陈述，正确。
- **第 2 项的严格部分。**
  - $\cos\frac\Omega2=\sin\frac{\pi-\Omega}2$；在 $[0,\pi]$ 上 $\sin\frac x2\asymp x$，因此「(C) 的近 $\pi$ 部分就是 $\sum|C_k|/(\pi-\Omega_k)<\infty$」在相差常数的意义下成立。
  - 「证明在第一次平均处失效，$\mathcal P$ 可以无界」准确。
- **注 8.2 的推导。** 复核人逐步复算如下：
  - 由 $\dot x=\Pi x+y$、$\dot y=-x-\Pi y$ 得 $\ddot x+(1-\Pi^2-\dot\Pi)x=0$；
  - $s=\sum\varepsilon_j\approx\sqrt{\kappa j}$；
  - 瞬时频率 $4\epsilon s/\kappa=2$ 给出 $j_*=\kappa/(4\epsilon^2)$；
  - 停留时间 $\asymp\mu_0\kappa/\epsilon$，对数放大 $\asymp\mu_0^2\kappa/\epsilon\asymp C^2/\epsilon$。

  各步无误。复核人数值（§4.5，`NUM`）印证了穿越尺度：包络跳变集中在 $j_k$ 附近；$p=\frac12$ 时跳变不衰减；单线情形的放大量随 $C^2$ 缩放。
- **两处与所算对象不符的措辞。**
  1. 观察 8.1 及其「读法」、§0 第 7 条、§9 [X] 行和 Q-CONTROL 中，所算对象是 29 条线的截断。(C) 对这个截断成立，定理 B‴ 与 O3U 定理 B′ 都适用；
  2. 注 8.2 末句把穿越效应定位为「属于 $E''$ 的尾部」，这一定位不准确。

  两处都标为 `NUM`／启发式、不承重，不影响任何严格结论，但需要改写，见 O3CR-01。

### 3.11 路线比较与 §10

- **路线说明的诚实性。**
  - audit_one 的描述准确。
  - audit_five 的阻断理由成立，且说明得深入：尾部谱线在传递矩阵中产生 $O(\delta_K)$ 的 $\mathrm{Nil}$ 项，不可和；只有在全部谱线的精确剪切与第一次平均之后，二阶项才能截断。
  - audit_four 的说法与 Floquet 记录一致。
  - audit_three、audit_seven 与 audit_one 等价的说法可以接受。
- **audit_two 关于 O3F 引理 1.3 与 Baker 的说法准确。**
  - $\gamma,\gamma'$ 有界时，由中值定理，近 1 族的差频与和频与 $\Gamma_{\mathcal P}$-单位的对数同阶，Baker 常数只依赖 $\mathcal P$，是一致的；
  - 一般组合是 $\log e^{i\Omega_\gamma}$（$\in\mathbb Q(i)$）的线性型，所涉代数数组随 $\gamma$ 变化，常数不一致；
  - 稿件对这两点的区分是对的。
- **缺项。** 域条件列、audit_six 的参数损失、§10 模板中的若干项，以及「三条适用路线」措辞偏强，见 O3CR-03。

## §4 证据

### 4.1 作者脚本复跑

命令：

```
cp /home/user/work/o3f-review/full-review/library/evidence/route-c-o3-cla-check.py /home/user/work/o3f-review/reviewer-scratch/rerun/
cd /home/user/work/o3f-review/reviewer-scratch/rerun && python3 -I /home/user/work/o3f-review/reviewer-scratch/rerun/route-c-o3-cla-check.py > rerun.out.txt
```

结果：

- 退出码 0，stderr 为空，用时 4 分 17 秒（墙钟 256.6 s）。
- 输出共 105 行。与存档 out.txt 只在末行计时上不同：存档为 `[done] 242 s`，复跑为 `[done] 256 s`。前 104 行逐字节一致，两者前 104 行的 sha256 同为 `6ef912cb26e211767c5e98c367c866933d596dfb524cfaa6e49bd7aecc0a7bad`。
- 复跑输出全文的 sha256 为 `87fcb8a104bea0d2d039a56736ef52c3b2cd88aa3d47e64c95ff82448dd20263`。
- 脚本不读写任何文件，只依赖 numpy 与 sympy。

### 4.2 §9 表、观察 8.1 与 §0 的数字逐项对照（与复跑输出）

| 位置 | 稿件数字 | 输出 | 判读 |
|---|---|---|---|
| [S] | sympy 全真；cos 公式误差 $\le2.8\times10^{-16}$ | 7 项全为 True；误差 2.8e-16 | ✓ |
| [U] (11) 误差 | $\le5.6\times10^{-16}$ | 最大 5.6e-16 | ✓ |
| [U] 五个量的上界 | $\le$11.5、4.9、2.2、10.9、20.6 | 最大 11.50、4.81、2.13、10.83、20.52 | ✓ |
| [U] $\mu$ | $j\ge10^5$ 时与 $\mu_\infty=\pm0.22047$ 五位一致 | 一致 | ✓ |
| [U] 二阶最小除数 | 3.7e-4、6.2e-7、1.0e-12 | 3.72e-4、6.24e-7、1.00e-12 | ✓ |
| [U] $\Sigma_2$ | 1.85、2.64、6.44 | 1.846、2.642、6.438 | ✓ |
| [U] (C) 的和 | 5.13、5.34、5.37 | 5.1331、5.3420、5.3674 | ✓ |
| [D] 七条线 | $\sum C=1.613$，$\sum Cw=2.528$，最大权 3.08（$\gamma=6$） | 1.613、2.528、3.0833 | ✓ |
| [D] 近 1 族 | $\Omega\to1.5\times10^{-5}$，权 $\to1$ | 1.453e-05，1.000000 | ✓ |
| [D] 二阶除数 | 0.186（7、10 个）、8.4e-3（13 个）、4.4e-5（17 个） | 0.1857、0.1857、8.352e-3、4.372e-5 | ✓；所取「近 1 族」的口径见 O3CR-08 |
| [A] $k_{\rm meas}$ | 0.9999∼1.0025；0.8389∼0.8428；0.8153 | 一致 | ✓ |
| [A] 包络指数（$[10^5,9\times10^5]$） | −0.751∼−0.755 | 一致 | ✓ |
| [A] 构型 | 15 条（7 条加 8 条尾）；门槛 0.50 | 「(8 lines)」；$\sqrt{2\pi}\cdot0.2=0.501$ | ✓ |
| [H] | $A$ 拟合 1.8644、2.0852∼2.0853；无变号；$\log\lvert u\rvert\approx1.8\times10^3\sim2.1\times10^3$ | 一致（1829.1∼2067.3） | ✓ |
| 观察 8.1，$p=\frac12$ | $A=0.2$：0.1∼1.6；$A=0.5$：1.7→4.8、0.4→3.6；部分和 5.5、25.8、45.7、72.7 与 1.8、2.8、7.4、11.8 | 一致（其中 0.07 四舍五入为 0.1） | ✓ |
| 观察 8.1，$p=\frac12$ | $A=1$：13.0／10.9，$2\times10^8$／$3\times10^7$；$A=3$：89.9／84.2，$3.5\times10^{74}$／$3.5\times10^{69}$ | 一致 | ✓ |
| 观察 8.1，$p=\frac34$ | $A=1$：3.5 与 −0.4，部分和 13.6／1.614；$A=3$：「增速逐段下降（12.3→12.6，10.2→10.7）」 | 数字一致；但种子 1 的逐段增量为 +1.81、−0.61、+0.36、+0.35，种子 2 为 +0.61、+0.63、+0.36、+0.43，并非逐段下降 | 措辞，见 O3CR-01 |
| 观察 8.1，$p=1$ | 5.3／5.2；「部分和的增量递减」；368／444 | 数字一致；但逐十倍的增量为 122、137、78 与 169、175、52，并非递减 | 措辞，见 O3CR-01 |
| 观察 8.1，$p=\frac32$ | 0.6／1.3，部分和收敛 | 0.60／1.31；2.365／6.268 | ✓ |
| §0 第 7 条 | 「$A=3$ 时达 $10^{69}$ 以上」 | 3.47e69、3.46e74 | ✓ |
| §0 第 7 条 | 「$p=\frac34$ 则放大停止增长」 | $A=3$ 时两个种子在 $3\times10^5\to10^6$ 段仍分别增长 0.35 与 0.43 | 与数据不符，见 O3CR-01 |
| [X] 的 (C) 列 | 稿件说「(C) 不成立」 | 输出打印的是所算 29 线截断的 (C) 值：3.16e4、7.91e4、1.58e5、4.75e5、1.9e3、5.7e3、174、14.5，均为有限值 | 见 O3CR-01 |

### 4.3 独立核验 (a)：结构恒等式与余项（`indep/indep_structure.py`）

**方法。** 与作者的不同之处有四点：

1. $Q_j$ 按 $B_j+A_j+A_{j-1}$ 直接计算（O2 (4)(6)），不经 $\Phi$；
2. $\varrho$ 按 O3U (21) 的显式公式计算（直接求 $\Phi(\alpha,\alpha)$、$\Phi(d,\alpha)$、$\mathfrak b$），使 $R$ 的 $(2,1)$ 元成为对 (21) 的检验；
3. $\mathcal P$ 的系数由复核人自己推导，并用 $\Pi_{j+1}-\Pi^{\rm r}_{j+1}-\mu_j$ 的累积和作交叉核对，其中 $\Pi^{\rm r}$ 直接由 (10) 计算；
4. (11) 另以 60 位精度，在 $|d|$ 达 $10^3$ 的随机实序列上核对。

**配置。** 四族，频率族、振幅、相位、$\sigma$、$\lambda$ 都与作者不同：

- F1：在 $\pi$ 处累积，$\pi-\Omega_k=1/(k+2)$，$C_k=0.35(k+2)^{-2.15}$，(C) 勉强成立；
- F2：两侧 lacunary 地累积于内点 2，另加一条 $\Omega=0$ 的 $\sqrt m$ 线；
- F3：强近 0 族（$\sum C\approx3.3$）加 $\pi$ 线；
- F4：近 $\pi$-共振对（$\Omega_k+\Omega'_k=\pi+\delta_k$，$\delta_k\to0$）、精确 $\pi$-共振对加 $\pi$ 线。

线数为 8、32、128、512，每族约 1 倍到 2 倍于此（最多 1025 条）。$e^{\rm str}$ 含频率 $\pi$、0 与 1.1。$(\lambda,\sigma)\in\{(0.4,0.1),(1.2,3.0),(0.7,1.0)\}$。在 $j_0=10^3,10^4,10^5,10^6$ 各取 600 个连续 $j$，$r=0,1$。

**结果。** 取全部配置、线数与 $j_0$ 的最大值：

| 量 | 结果 |
|---|---|
| (11)，60 位，随机 $d$ | 相对残差 $1.9\times10^{-65}$ |
| (11)，双精度 | $\le5.6\times10^{-16}$ |
| O3U (21) 对直接 $Q$ 的残差（相对 $\kappa j$） | $\le2.2\times10^{-10}$，即舍入水平；随 $j$ 的舍入增长可预期 |
| (10) 分解的残差 | $\le5.7\times10^{-10}$，舍入水平 |
| $j^{3/2}\lVert R_j\rVert$（引理 5.3） | F1 约 10.5；F2 8.0–8.7；F3 88–112；F4 17–28 |
| $j\lVert(15)\rVert$ | $\le7.9$ |
| $j\lvert\varrho^{\rm rem}\rvert$ | $\le7.8$ |
| $j\lvert\Pi^{\rm r}\rvert$ | $\le0.246$ |
| $\sup\lVert Y\rVert$ | $\le5.4$ |
| $j\lVert E''\rVert$ | $\le83$ |
| $j^{3/2}\lVert R''\rVert$（第 2 步） | F1 约 11；F2 13–16；F3 79–94；F4 265–338 |
| $\lvert\mu-\mu_\infty\rvert$（$j\ge10^5$） | $\le7.2\times10^{-4}$ |
| 累积和交叉核对（$j\ge10^5$） | $\le2.6\times10^{-8}$ |

- 各量在每一族中，对 $j$ 从 $10^3$ 到 $10^6$ **以及对线数从 8 到 1025** 都没有增长趋势。例如 F4 的 $j^{3/2}\|R''\|$：线数为 17、65、257、1025 时，最大值分别为 289、327、301、338。
- 分元素看：$(2,1)$ 元在舍入水平，$(2,2)$ 元 $\to0$；$O(j^{-3/2})$ 只由 $(1,1)$、$(1,2)$ 两元承担。这与 §3.5 的手推一致。
- 结论：引理 5.2、5.3、(15) 与第 2 步的余项界对谱线数一致成立；独立复现了作者 [U] 的判读，且覆盖了作者没有用过的频率族。

### 4.4 独立核验 (b)：链方程，用不同的推进方式（`indep/indep_chain.py`）

**方法。**

- 推进：链 Jacobi 矩阵的**原始三项递推** $P_{j+1}=((z-B_j)P_j-A_{j-1}P_{j-1})/A_j$，$B_j=\rho^2m_j+c-a_{m_j}^2-a_{m_j-1}^2$。取正交多项式初值 $P_0=1$、$P_1=(z-B_0)/A_0$，即直接计算 CLASSIC-JacobiDeficiency 中的 $P_j(z)$。
- 两个 $z$：$z=i$ 用于亏指数判据 $\sum|P_j(i)|^2$；另取一个实数 $z\neq0$。
- $k$ 的测量：在 $[10^5,10^6]$ 上对零点位置作 $\sqrt{j_n}$ 关于 $n$ 的线性回归，斜率为 $\pi/\sqrt{\kappa k}$，而不是数变号。
- 双曲侧：对 $\log|P_j|$ 回归 $(\sqrt j,\log j,1)$。
- 精度：同一递推的 float64 与 80 位 long double 比较，相对差在 $j=10^3,10^4,10^5,3\times10^5$ 处为 7.6e-13、4.9e-12、9.9e-10、1.4e-9。

**结果。** 每个配置都算 $r=0,1$：

| 配置 | $\sigma,\lambda$ | 线数 | 预言 $k$ | 结果 |
|---|---|---|---|---|
| E0 阿基米德 | 0.5, 0.3 | 0 | 1 | $k_{\rm reg}=1.0000$；包络 −0.752/−0.753；$\sum\lvert P(i)\rvert^2$：2.616、2.626、2.629 |
| E5 $\{2,3\}$ 七线（A-CLOSURE-DEFECT 振幅，复核人相位）加 11 条近 1 尾 | 0.5, 0.2／1.0 | 18 | 1 | $k_{\rm reg}=1.0000$；包络 −0.751∼−0.757；部分和收敛（如 115522、116521、116837） |
| E1 $\pi$ 线（$k=0.64$）加 60 条近 $\pi$（(C) 勉强成立）加 30 条强近 0 | 0.25, 0.45 | 91 | 0.6400 | $k_{\rm reg}=0.6393/0.6399$；包络 −0.753/−0.754；$\sum\lvert P(i)\rvert^2$：5.672、5.688、5.694 |
| E2 lacunary(40) 加精确对(50) 加 $O(1)$ 线 | 4, 0.8 | 90 | 1 | $1.0000$；−0.752∼−0.753；46.08、48.99、49.91 |
| E3 近 $\pi$-共振对（和频趋于 $\pi$）加强近 0 | 0.5, 0.25 | 80 | 1 | $1.0000$；−0.754/−0.757；收敛 |
| E4 近临界 $\pi$ 线（$k=0.05$）加近 $\pi$ 加精确对 | 1.5, 0.35 | 111 | 0.0500 | $0.0503/0.0516$；包络 −0.761∼−0.765（$[10^4,9\times10^4]$ 上为 −0.78∼−0.81，近临界时前渐近较慢）；部分和收敛 |
| H1 $\pi$ 线（$k=-0.5$）加近 $\pi$ 加近 0 | 0.25, 0.45 | 91 | −0.5 | $A_{\rm fit}=2.25596\sim2.25597$，预言 2.25597 |
| H2 $\pi$ 线（$k=-0.1$）加精确对加随机 $\lvert e^{\rm sm}\rvert\le2$ | 3, 0.6 | 51 | −0.1 | $A_{\rm fit}=1.34541\sim1.34543$，预言 1.34520；$\eta=2$ 不改变增长率 |

全部结果与定理 B‴(i)(ii) 的预言一致：

- $k_\infty=1-C_\pi^2/(2\pi\lambda^2)$ 与 $\{\Omega_k\}$ 的配置无关；
- 椭圆侧包络为 $-\frac34$，$\sum|P_j(i)|^2<\infty$（极限圆）；
- 双曲侧 $\log|u|\approx\sqrt{|k_\infty|\kappa}\sqrt j$。

### 4.5 独立核验 (c)(d)：对抗配置与观察 8.1 的独立复核（`indep/indep_adversarial.py`）

推进方式同 §4.4：三项递推，正交多项式初值，$z=0.37$。记 $E(J):=\max_{|j-J|\le\text{周期}}\log(|u_j|j^{3/4})$。

**(c) 满足 (C) 的对抗配置。**

| 配置 | 结果 | 判读 |
|---|---|---|
| C1 单条近 $\pi$ 线，$\epsilon=0.003$，$C=0.12$，$\lambda=0.3$；$\mathfrak C_w=80$，预言穿越 $j_*=\kappa/(4\epsilon^2)=1.26\times10^5$ | $E$ 在 $10^2\sim10^5$ 上为 −0.26∼−0.83；到 $2\times10^5$ 跃至 7.61；此后 7.48、7.46（$r=1$ 同样：0.03→7.53→7.34） | 穿越恰在 $j_*$；穿越后包络回到 $j^{-3/4}$ 律，与 B′／B‴ 一致。$k_{\rm reg}=1.009/1.010$（C1b 为 $1.039/1.040$），偏差来自穿越落在测量窗口 $[10^5,10^6]$ 内 |
| C1b 同上，$C=0.25$（$\mathfrak C_w=167$） | 跃升约 33（$e^{33}\approx2\times10^{14}$），此后平稳（33.23、32.88、32.89）；$\sum_{j\le10^6}u_j^2=5.8\times10^{25}$、$1.3\times10^{26}$ | **满足 (C) 的链可以在 $j\le10^6$ 内出现天文数字的部分和与巨大的相对包络，但仍是极限圆。**放大量之比 $33.4/8.3\approx4.0$，与 $C^2$ 之比 4.34 同阶，支持注 8.2 的 $C^2/\epsilon$ 标度 |
| C2 $\epsilon_k=2^{-k}$，$C_k=4\cdot2^{-k}/k^{1.5}$；(C) 对无穷族也成立 | $E$ 平稳（3.80→3.72；6.84→6.79），包络 −0.760/−0.758，部分和收敛 | ✓ |
| C3 两侧 lacunary 累积于 1.2，加精确 $\pi$ 伴线，加强近 0 族（90 条） | $k_{\rm reg}=1.0000$，包络 −0.755/−0.752，部分和收敛 | ✓ 二阶除数在内点累积，无影响 |
| C4a $\pi$ 线 $0.9\times$门槛，加精确对，加近 $\pi$（111 条），预言 $k=0.19$ | $k_{\rm reg}=0.1892/0.1904$，包络 −0.759/−0.760，部分和收敛 | ✓ |
| C4b 同上，$1.1\times$门槛，预言 $k=-0.21$ | $A_{\rm fit}=1.13719$，预言 1.13714；无变号 | ✓ |

没有找到与 $k_\infty=1-C_\pi^2/(2\pi\lambda^2)$ 或包络 $-\frac34$ 不符的数值。C1、C1b 说明：在 (C) 成立的前提下，定理的常数可以随 $\mathfrak C_w$ 变得极大，但指数不变。

**(d) 观察 8.1 的独立复核。** 换相位种子（11、12；作者用 1、2），换 $\lambda\in\{0.3,0.5\}$（作者只用 0.3），换推进方式、初值与 $z$。

- **放大现象复现。**
  - $p=\frac12$：$E$ 在 $j\le10^6$ 上总体上升。$A=1$ 时为 3.6→9.7、3.0→13.0（$\lambda=0.3$），3.6→16.6、5.1→17.2（$\lambda=0.5$）；$A=3$ 时升到 89.8、91.1、109.6、103.6。
  - $A=0.5$ 时依种子而定：$\lambda=0.5$、种子 12 的部分和为 1.38、7.09、9.71、10.12，已近乎收敛。$\lambda=0.3$ 时两个种子的部分和都在增长（12.7、0.84）。
- **注 8.2 的穿越尺度得到数值印证。**
  - 窗口 $[j_k/1.5,1.5j_k]$（$j_k=\kappa/(4\epsilon_k^2)$）内的 $|\Delta E|$ 各组平均为 0.37∼13.45；相邻穿越之间的窗口 $[1.5j_k,j_{k+1}/1.5]$ 内只有 0.02∼1.08。22 组运行（含两组截断对照）无一例外，每组前者是后者的 8∼61 倍。
  - $p=\frac12$ 时各次跳变不衰减。例如 $\lambda=0.3$、$A=3$、种子 11：$k=4,\dots,9$ 的跳变为 +9.5、+10.1、+12.3、+14.0、+13.4、+13.5。
  - $p=\frac34$ 时跳变随 $k$ 减小。例如 $\lambda=0.5$、$A=3$、种子 12：+3.7、+0.35、+2.3、+1.9、+1.5。
  - 跳变的量级与 $2C_k^2/\epsilon_k$ 同阶：$A=1$ 时为 2，各组平均实测 1.56∼2.08；$A=3$ 时为 18，各组平均实测 11.8∼13.5。
  - 在 $[10^2,10^6]$ 内可见的穿越为 $k=4,\dots,9$（$\lambda=0.3$）或 $k=4,\dots,8$（$\lambda=0.5$），与稿件「约 6 次穿越」一致。
- **截断对照。** 同一族只取 $k=1,\dots,7$（$\lambda=0.3$，最后一次穿越在 $1.85\times10^4$）时，$E$ 在 $[3\times10^4,10^6]$ 上平稳：5.62、5.55、5.51、5.50 与 9.80、9.70、9.68、9.65。这正是定理 B′／B‴ 对有限截断的预言。
- **$p=\frac34$、$A=3$。** 在复核人的 4 组运行中，$3\times10^5\to10^6$ 段仍分别增长 0.45、0.52、1.16、0.92。
- **判读。**
  - 观察 8.1 的现象本身可以复现。
  - 机制与注 8.2 的穿越图景相符：每次穿越给出一次与相位有关的 $SL_2$ 型踢，量级约 $C_k^2/\epsilon_k$。
  - 但所算对象始终是有限截断，它满足 (C)，由定理 B‴ 与 O3U 定理 B′，其包络最终为 $O(j^{-3/4})$。$j\le10^6$ 上的放大是这些截断的前渐近现象，与无穷族的行为只能经穿越机制外推。部分和巨大并不表明「非 $\ell^2$」，C1b 即是一例。见 O3CR-01。

### 4.6 复核人文件清单

以下文件均在 `/home/user/work/o3f-review/reviewer-scratch/` 下。

| 文件 | 用途 | sha256 |
|---|---|---|
| `checks/zipcmp.py` | input-corpus 与 zip 逐文件比对 | `4decc75d3bcb932d508fdf3b9f792f824f569008af4fd80d6589bc4e34728853` |
| `checks/zipcmp.out.txt` | 其输出 | `bdc7ff9e7c58bdbccebe8336ec61a90fefb9ebdffc9306d09c6bd64282d644a7` |
| `checks/cmp_excerpts.py` | 23 条记录、91-SOURCES 三行、04-ROUTE-C 两段的逐字比对 | `6f0626d42388df0df52dd6922e7511599dad5ecd65d291e158c38280a7a71637` |
| `checks/cmp_excerpts.out.txt` | 其输出 | `018f09fe7495f53fb1ec4e24d9dbc47237f38469e744c5da27a9ba23a738e99b` |
| `rerun/route-c-o3-cla-check.py` | 作者脚本副本（与原件同哈希） | `bcb2fd0d3ef963ccc100b456f0a2eab57b13ec40d9e63c41ff406f4d176d2ea9` |
| `rerun/original.out.txt` | 存档输出副本 | `804910da346985de98cdd49dc794bfe2852c60cd57b85a4537a5287c14afebc4` |
| `rerun/rerun.out.txt` | 复跑输出 | `87fcb8a104bea0d2d039a56736ef52c3b2cd88aa3d47e64c95ff82448dd20263` |
| `rerun/rerun.err.txt` | stderr（内容只有复核人追加的 `exit=0`） | `19eaf43821a7660ec323a87c8457bf74823beb296c39f5e01aa8a683aa50f061` |
| `rerun/rerun.time.txt` | 计时 | `73057a94cb4fead987fa0aa9458e46256909942421f38a611e55d637286bc7a7` |
| `indep/indep_structure.py` | 独立核验 (a) | `a0fc8c6385803f08e5ac7165386f29eb4b29420f04075e275f3bb81569484453` |
| `indep/indep_structure.out.txt` | 其输出 | `4e79453f0316fe3eba3b62da43fafa4c1ab0e0ff971d9f02e1dea0fd11eee875` |
| `indep/indep_chain.py` | 独立核验 (b) | `6d3a599bcc841896fdab68c91a937236e51b6d88d549b4e1a48c88cc82ed9f44` |
| `indep/indep_chain.out.txt` | 其输出 | `68abbdcbdd58f39acdf053c78c40fb774c1ff13c062dd96d030bc94e0e3b33cc` |
| `indep/indep_adversarial.py` | 独立核验 (c)(d) | `c961a4fa618536278ec61aa66e753a14b650e68bbbc8d0085ff5f0aa97fefae2` |
| `indep/indep_adversarial.out.txt` | 其输出 | `0be369edf92533682c8e38fe5092d80511fec819a9c5de39722df08fb1487cb4` |
| `indep/*.time.txt` | 三个独立脚本的计时（2.8 s、25.2 s、22.8 s） | 略 |

每个输出都由表中同哈希的脚本以 `python3 -I` 生成。三个独立脚本只用 numpy、mpmath 与标准库，不导入、也不复制作者脚本的任何代码。本报告自身的 sha256 见交付说明。

**复核人声明。**

- 本复核只在 `/home/user/work/o3f-review/reviewer-scratch/` 中写入文件，未修改 `/home/user/RH` 或只读工作区中的任何文件。
- 未运行 session_open.py，未做任何 git 操作，未联网。
- 本报告只引用直读过的语料、Library 文件与本人的计算。
- 结论 PASS 仅针对哈希为 `3f1a1b3f…61df` 的冻结稿。若处置时作出实质性数学修改，应另做增量复核。

## §5 逐条发现

分级口径：

- **BLOCKER**：结论不成立，或证明有不可修补的缺口；
- **MAJOR**：证明缺少实质步骤，或承重输入不当，但可修补；
- **MINOR**：表述、常数、引用、转述等不准确，但不影响结论；
- **可选**：建议。

行号均指冻结稿 `proof.md`。

### O3CR-01（MINOR，建议优先处理）观察 8.1 所算的对象满足 (C)；若干 `NUM` 读法与数据或定理不符

**位置。**

- 第 25 行（§0 第 7 条）；
- 第 95 行（Q-CONTROL「越界对照为 (C) 不成立的 [X] 组」）；
- 第 331–337 行（观察 8.1 及其「读法」）；
- 第 339 行末句（注 8.2「(C) 成立时……它属于 $E''$ 的尾部 $O(\delta/j)$」）；
- 第 357 行（§9 [X] 行「定理不适用（$p\le1$）」）；
- 第 365、368、373 行（§10 把观察 8.1 作为 (C) 必要性的证据，并拟登记为 `NUM`）；
- 作者脚本 [X] 的表头「(C) holds iff p>1」。

**问题。**

1. **所算对象满足 (C)。** 观察 8.1 实际计算的是 $k=1,\dots,29$ 的有限截断，(C) 对它**成立**。作者输出本身打印的 (C) 值就是有限的：3.16e4、7.91e4、1.58e5、4.75e5、1.9e3、5.7e3、174、14.5。因此定理 B‴ 与 O3U 定理 B′ 都适用于所算的每一条链，并预言其包络最终为 $O(j^{-3/4})$（B′ 不带 $\tau$）、两链极限圆。
2. **不成立的说法。** 由此，以下说法对所算对象都不成立：
   - 「(C) 不成立」（第 25、332–334、337 行）；
   - 「定理不适用」（第 357 行）；
   - 「越界对照」（第 95 行）；
   - 「放大足够强时，$z=0$ 处这个解在可算范围内表现为非 $\ell^2$」（第 337 行）。

   这些链按定理都是极限圆。$j\le10^6$ 上的放大只是前渐近现象：只有 $j_k\le10^6$（$k\le9$）的穿越可见。
3. **§0 第 7 条与数据不符。** 第 25 行写「把衰减加快到 $C_k=A2^{-3k/4}$……则放大停止增长」。$A=3$ 的数据不支持这一点：作者两个种子在最后一段仍分别增长 0.35、0.43；正文第 333 行自己的措辞是「增速逐段下降」。
4. **描述性措辞不严格。**
   - 第 333 行「增速逐段下降」：种子 1 的逐段增量为 +1.81、−0.61、+0.36、+0.35；
   - 第 334 行「部分和的增量递减」：逐十倍的增量为 122、137、78 与 169、175、52。
5. **注 8.2 末句的定位不准。** 对有限多条线（例如复核人的 C1），$E''$ 根本没有尾部，穿越效应体现在第一、二次平均的阈值与可和余项的（很大的）总和之中，即定理常数之中。对可数族，也只有落在频率尾部的那些线（其 $E''$ 系数如 $-2\varepsilon^2\mathcal P^{(k)}$，量级 $\varepsilon^2C_k/\epsilon_k$）进入 $E''_{\rm t}$；头部线的效应在第二次平均与可和余项中。

**为何是问题。** 这些段落都标为 `NUM`／启发式、不承重，不影响任何严格结论。但：

- 它们把「被定理覆盖的截断」描述成「越界配置」；
- 把「有限窗口内的巨大部分和」读作「非 $\ell^2$」的迹象；
- §10 还计划把观察 8.1 登记为 `NUM` 记录。

复核人的 C1b 说明后一种读法不可靠：只有一条近 $\pi$ 线、满足 (C)，$\sum_{j\le10^6}u_j^2$ 却达 $10^{26}$，包络跳升 33，而按定理它是极限圆。

**复核人数值对正确读法的支持（§4.5）。** 正确的读法是：数值显示，定理的常数不受 $\sum|C_k|$ 控制，并随近 $\pi$ 的穿越次数增长。复核人的数值支持这一读法：

- 包络跳变集中在 $j_k=\kappa/(4\epsilon_k^2)$ 附近；
- $p=\frac12$ 时跳变不衰减；
- 7 线截断在最后一次穿越后不再增长。

**建议的最小修改。**

- 在观察 8.1 开头写明：「所算为 29 条线的截断，(C) 对它成立（$p\le1$ 各组的 $\mathfrak C_w$ 在 $1.7\times10^2$ 到 $4.8\times10^5$ 之间），定理 B‴／B′ 预言其最终为 $O(j^{-3/4})$；$j\le10^6$ 只含 $k\le9$ 的穿越，观察只作为无穷族在该窗口内的代理。」
- 把「(C) 不成立」改为「无穷族不满足 (C)」。
- 删去「表现为非 $\ell^2$」。
- §0 第 7 条把「放大停止增长」改为「放大的增速下降（$A=1$ 时稳定）」。
- 改正「增速逐段下降」「增量递减」两处措辞。
- §9 [X] 行改为「定理适用于所算截断；无穷族不满足 (C)（$p\le1$）」，Q-CONTROL 相应改写。
- 注 8.2 末句改为「(C) 成立时这一效应被定理吸收：头部线进入常数（阈值与可和余项），尾部线进入 $E''_{\rm t}$ 的任意小指数损失；不改变指数 $-\frac34$（$\eta=0$ 时至多差 $\tau$）」。
- 作者脚本 [X] 的表头同步改正（只改标签，不改数值）。

### O3CR-02（MINOR）§0 两处量词

**位置。** 第 15 行（§0 第 3 条）；第 13 行（§0 第 2 条）。

**问题。**

1. 第 15 行写：「对任意实序列 $d$，剪切后 $(2,1)$ 元中的全部二次项是一个显式**有界**序列的精确离散导数加 $O(j^{-1})$……$|\varrho^{\rm rem}_j|\le K/j$。」这把恒等式 (11) 的普适性（对任意实 $d$ 成立，复核人以 60 位精度在 $|d|\sim10^3$ 的随机序列上核过）和两个界混为一谈。「有界」与「$|\varrho^{\rm rem}|\le K/j$」需要 $d=O(\sqrt m)$，例如在 (H1′)–(H4′) 下。正文第 235 行的量词是准确的。
2. 第 13 行概括定理 A‴(ii) 时，漏了「对每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$」。这与 O3U 复核 O3R-03 的同类问题相同。

**为何是问题。** §0 是对外的「准确量词」一览。

**建议。**

- 第 15 行改为：「对任意实序列 $d$，(11) 精确成立；在 (H1′)–(H4′) 下，$\Pi^2+F$ 有界且 $|\varrho^{\rm rem}_j|\le K/j$。」
- 第 13 行补上 $c_2$ 的量词。

### O3CR-03（MINOR）路线比较与 §10 模板的合规缺项

**位置。** 第 81–93 行（§2 表与「机制不同的适用路线」）；第 366–368、375 行（§10）。

**问题。**

1. **缺「域条件」列。** 提示词要求「写明准确输入、域条件、参数损失和未证断点」，O3U 的路线表也有该列；本稿 §2 表没有。本稿的域条件实为「链闭包，$T_0^*=T_{\max}$，经 O3U 引理 3.1′ 与 O2 引理 3.1」，应写出。
2. **audit_six 的参数损失为「—」。**
3. **§10 对替代路线库 §8 模板缺项。**
   - audit_two 缺「是否换对象」「下一步」，以及「与 A 的机制差异」；
   - audit_six 缺「损失」「是否换对象」「下一步」；
   - audit_one 缺「下一步」。
4. **「三条机制不同的适用路线」说法偏强（第 93 行）。**
   - audit_two 的关键输入（带高度依赖的有效 Baker 型界）不在 91-SOURCES，须自证或登记；
   - audit_six 针对的是 (C) 之外的配置，且需要新的穿越估计；
   - 在现有可用输入下，可执行的只有 audit_one。

   提示词要求「适用路线不足三条时说明原因，不凑数」。稿件已诚实写出 audit_two、audit_six 缺输入，只是把它们称为「适用」不够准确。
5. **audit_two 的收益前后不一。** 第 84 行写「收益只是 $\eta=0$ 时去掉 $\tau$」，第 367 行另加「并可能给出可数谱线类的 Levinson 型渐近（边界数据所需）」。
6. **§10 末项的链接。** 它指向尚不存在的处置文件 §5。这与 O3U 复核 O3R-11 同类，处置时补齐即可。

**建议。**

- §2 表加「域条件」列（各行可写「同 O3U：链闭包，$T_0^*=T_{\max}$」）。
- audit_six 写出参数损失，例如「对近 $\pi$ 族改用 $\sum C_k^2/(\pi-\Omega_k)$，其余不变；需要穿越估计的一致常数」。
- §10 补齐模板项。
- 第 93 行改为：「机制不同的路线三条；在现有输入下可执行的只有 audit_one，audit_two 缺清单外的算术输入，audit_six 针对 (C) 之外的配置、缺新的穿越估计。」
- 统一 audit_two 的收益表述。

### O3CR-04（MINOR）输入表缺项与一处出处精度

**位置。** 第 52–75 行（§1.4 表）；第 42、318 行；第 282 行。

**问题。**

1. **A-FREQ-IS-GUDERMANN 不在表中。** 第 318 行以 THM 身份引用它（状态正确），摘录 JSON 也收录了它，但 §1.4 表中没有这一行。与此相关，第 42 行说「A 路线的频率律……都不是定理（`CONJ`／`NUM`）」，也应限定为「对 $d_n$ 不是定理」：对驱动项 $\mathcal C^{(k)}_{nn}$，频率律是 THM（A-FREQ-IS-GUDERMANN），第 318 行自己就是这样写的。
2. **O3U 的承重行（第 58 行）漏列了正文直接使用的条目：**
   - O3U (4)：$\widehat N$ 的定义，用于 (D2)；
   - O3U (12)(13)，以及定理 A″(ii) 证明中的 $V^-_\infty$：用于定理 A‴ 第 4 步与 (ii)；
   - O3U (16)：$C_\pi$、$\bar C$、$\mathfrak c$；
   - O3U §6.1 的标准形化归：第 189 行；
   - O3U 引理 6.1′(a)(b)：引理 5.1(a)(c) 的证明。
3. **出处精度。** 第 282 行以「O3U 引理 3.1′(c)」处理抽象正数列的链。O3U 引理 3.1′(c) 只对实际权 $w_{\mathcal P,\sigma}$ 陈述；对一般 $a_m>0$、$b_m=0$，准确出处是 O2 引理 3.1(iv)，O3U 3.1′(c) 也正是援引它。O3U 定理 B′ 的证明有同样写法，无害。

**建议。**

- 补入 A-FREQ-IS-GUDERMANN 一行：「THM；single-prime-resonance.md Thm 5、Cor 5.1–5.2；只关于驱动项 $\mathcal C^{(k)}_{nn}$；否（§7 前提状态）」；第 42 行改为「A 路线对 $d_n$ 的频率律……」。
- O3U 行补列上述条目。
- 第 282 行改引 O2 引理 3.1(iv)，或写作「O3U 引理 3.1′(c)（即 O2 引理 3.1(iv)，对一切正数列成立）」。

### O3CR-05（MINOR）提示词点名的「模 $\pi$ 的无穷 $\mathbb Q$-秩」没有回答

**位置。** §7 第 317–324 行；§1.4 第 67 行。

**问题。** 本次记录提示词要求核对「A-RESONANCE-FREQ-ARITH 的 $\Omega_2+\Omega_3=\pi$ 等恒等式与频率集在模 $\pi$ 下的无穷 $\mathbb Q$-秩」。稿件回答了前者（推论 6.1(a)），对后者全文没有任何回答；§1.4 的转述也没有提到该记录 concl 的 (b)。

**为何是问题。** 这是提示词逐项要求的回答之一。答案本身很短，但应当明确写出：

- 定理 B‴ 与 (C) 不含任何算术或线性独立性假设，所以无穷 $\mathbb Q$-秩不影响 $\{2,3\}$ 落在条件的哪一侧；它只与 audit_two（需要组合频率的下界）和 Floquet 型方法（需要同时逼近）有关。
- 另外，该记录 (b) 说的是候选频率集 $\{\Omega_{p^m}\}$。按选择规则（A-CLOSURE-DEFECT），这些线的振幅为零；记录的 note 也写明「(b) is a statement about the frequency SET, not about the observed support」。

**建议。** 在 §7 读数的末段补一句上述说明，并在 §1.4 该行的转述中补入 concl (b)。

### O3CR-06（MINOR）§7 对 A-RESONANCE-SPECTRUM 的转述欠完整

**位置。** 第 321 行。

**问题。**

- 「A-RESONANCE-SPECTRUM（`NUM`）测得余项为有限个 $O(1)$ 二次谐波……加 $O(n^{-1/2})$」省略了该记录的两个限定：「within $n\le10^3$」与「(5) $j\ge3$ IS NOT RESOLVED」。
- 单素数情形的二次谐波只有一条（$2\Omega_p$），「有限个」的说法不够具体。

**为何是问题。** 这是条件式前提的状态转述，应当与原文一样保守。

**建议。** 改为：「在 $n\le10^3$ 内测得 $d_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+B_p\cos(2\Omega_pn+\psi_p)+O(n^{-1/2})$；$j\ge3$ 的谐波未分辨」。

### O3CR-07（MINOR）注 6.3 的括注不准

**位置。** 第 300 行。

**问题。** 「$\langle\varrho^{\rm lin}\rangle\in\mathcal S^{-1/2}_2$（只来自 $\pi$ 线与 $e^{\rm str}$）」不准确。复核人逐项计算：

| 来源 | 贡献 |
|---|---|
| $\pi$ 线（$\Phi(d,\alpha)$ 与 $\mathfrak b$ 的零频为 $\asymp\sqrt j$） | $O(j^{-1/2})$，是唯一的 $j^{-1/2}$ 阶来源 |
| $e^{\rm str}$ | 只到 $O(j^{-1})$ |
| 常数项 $(\frac\kappa2r+c+\Phi(\alpha,\alpha))/(\kappa j)$ | $O(j^{-1})$，括注漏列 |
| $\Omega=0$ 的 $\sqrt m$ 线 | $O(j^{-3/2})$，括注漏列 |

**为何是问题。** 这是数学陈述上的小误差。所在注释不承重，结论 $\mathcal S^{-1/2}_2$ 本身正确。

**建议。** 改为「（$j^{-1/2}$ 阶只来自 $\pi$ 线；常数项、$e^{\rm str}$ 与 $\Omega=0$ 线只贡献 $O(j^{-1})$ 或更小）」。

### O3CR-08（MINOR）§9 [D] 与作者脚本的标签口径

**位置。** 第 354 行（§9 [D]）；作者脚本 `section_D` 与 docstring。

**问题。**

1. [D] 的「近 1 族」取 $|a\log2-b\log3|$ 的逐次极小，即最佳逼近。它不含 A-CLOSURE-DEFECT 读法中的中间分数 $\tfrac53$（即 $\gamma=32/27$）。
2. 它的头两项 $(2,1)$、$(3,2)$，即 $\gamma=4/3$、$9/8$，与七条实测线重复。因此「前 10、13、17 个频率」中有两个重复，前 17 个只有 15 个不同的频率。
3. 脚本 docstring 用了正文未定义的标签「(C1)」，指 $\sum|C_k|<\infty$。

**为何是问题。** 数值与文字的口径不一致。[D] 的判读（二阶除数退化）不受影响。

**建议。** 在 §9 [D] 行注明口径（最佳逼近；前 $n$ 个中含两个重复），或去重后重算；脚本标签与正文统一。

### O3CR-09（可选）写明 $C_\pi$ 与所选分解无关

**位置。** 第 189–191 行；第 103–105 行。

**建议。**

- 在 (H2∞) 后补一句：$C_\pi=\lim_{M\to\infty}\frac1M\sum_{m=M}^{2M-1}(-1)^m(a_m-\alpha_m)/\sqrt m$，即 $C_\pi$ 是 $a$ 本身的 Bohr 系数。理由：(C) 下 $\delta/\sqrt m$ 是绝对收敛的殆周期序列，而 $e$、$t$ 除以 $\sqrt m$ 后趋于零。因此 $k_\infty$ 与所取的 (H2∞) 分解无关。
- 同时说明：频率在 0 处累积时，O2 注 4.2′「均值与表示无关」的论证不直接适用，而本文件也不需要它，因为均值总对显式表示取。

这可以免去读者对「可数表示的均值依赖表示」的疑问。

### O3CR-10（可选）两处可加强的表述

**位置。** 第 300 行（注 6.3）；第 29、372 行。

**建议。**

1. **有限谱线时无 $\tau$。** $\mathcal K$ 有限时，$E''$ 的表示是有限的，定理 A‴ 第 3 步可以不留尾部（注 4.1 的情形）。所以定理 B‴(i) 的证明在 $\eta=0$ 时同样给出 $-\frac34$、不含 $\tau$。注 6.3「对有限谱线，B′ 是更强的陈述」可改为「两者给出相同的界」，或注明这一点。
2. **边界数据断点的准确范围。** O3B 注 5.2 的标架图卡边界数据对一切极限圆链成立，自然也包括本文件的可数谱线类。因此 §0 与 §10 的断点「可数谱线类的边界数据」准确地说，只涉及带渐近意义的（Levinson）图卡。建议补述。

## §6 结论与对后续的建议

**结论。** 对哈希为 `3f1a1b3f…61df` 的冻结稿，复核结论为 **PASS（BLOCKER 0／MAJOR 0／MINOR 8／可选 2）**。

稿件的严格内容成立：

- 定理 A‴（给定原函数的第一次平均，加截断的第二次平均）；
- 引理 5.2 的精确导数结构；
- 定理 B‴ 在 (C) 与 O3U (H3′)(H4′) 下的二择一，临界情形除外，对一切 $\sigma,\lambda>0$ 与一切组合频率配置成立；
- 推论 6.1、6.2；
- 以 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 为显式输入的推论 7.1（THM-COND）。

本地子命题可以在处置 MINOR 之后记为 `reviewed`；O3 保持 `partially_proved`，正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

**对处置的建议。** 只作建议，复核人不改稿。

1. **O3CR-01。** 只改 `NUM`／启发式段落的措辞、§0 第 7 条、§9 [X] 行、Q-CONTROL 与脚本表头，不改数值。此后再按 §10 的计划登记观察 8.1 为 `NUM`。

   登记文本宜写成：「29 线截断（满足 (C)）在 $j\le10^6$ 内的前渐近放大，跳变位于 $j_k\approx\kappa/(4\epsilon_k^2)$；无穷族不满足 (C)」。不要写「非 $\ell^2$ 迹象」。

   如愿补强证据，可加入复核人的两类对照：一是单条近 $\pi$ 线（满足 (C)，但部分和巨大）；二是 7 线截断在最后一次穿越后包络平稳。
2. **O3CR-02 至 O3CR-08。** 均为文字性处置，不触及定理、引理与证明。其中：
   - O3CR-03 的「域条件」列，可统一写「同 O3U：链闭包，$T_0^*=T_{\max}$」；
   - O3CR-05 只需在 §7 补两句。
3. **增量复核。** 若处置只做上述文字性改动，复核人认为不需要再做数学层面的增量复核。按惯例，仍可由另一位代理作一次简短的增量核对，检查措辞与哈希。

**对后续路线的建议。** 不属于本稿的修改要求。

- **audit_six（近 $\pi$ 的绝热穿越）。** 复核人数值支持注 8.2 的图景，有三点：
  1. 跳变位置为 $j_k=\kappa/(4\epsilon_k^2)$；
  2. 量级约为 $2C_k^2/\epsilon_k$，单线情形随 $C^2$ 缩放；
  3. $C_k^2/\epsilon_k$ 恒定时跳变不衰减。

  这与稿件第 341 行的推测（不登记）方向一致：(C) 的近 $\pi$ 部分或可换成 $\sum C_k^2/(\pi-\Omega_k)<\infty$ 型条件。其反面（$C_k^2/\epsilon_k$ 不可和）则提供了构造「无 $\pi$ 线的极限点链」的自然候选：lacunary 穿越、随机相位的 $SL_2$ 乘积。这些都只是数值迹象。要严格处理，需要一个关于离散参数共振穿越的一致估计，即 audit_six 行（第 88 行）中「需新证」的部分。该估计应在文件内自证，或者单列为未入单输入。
- **audit_two。** 收益不仅是去掉 $\tau$。$E''$ 有可和余项时，O3B 型 Levinson 渐近（带渐近意义的边界数据）才可望推广到可数谱线类。但所需的有效 Baker 型下界不在 91-SOURCES，须自证或登记。
- **实际链。** 本稿没有改变实际链的条件性。$\{2,3\}$ 的读数仍依赖四类前提：A-JACOBI-RESONANCE（CONJ）、A-CLOSURE-DEFECT（NUM）、振幅可和与 $\eta$ 分解（假设），以及单素数主线 UNVER-RESONANCE-LAST-STEP（OPEN）。
