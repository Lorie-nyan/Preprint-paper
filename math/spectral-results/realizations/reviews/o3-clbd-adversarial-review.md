# O3-COUNTABLE-LINE-BOUNDARY-DATA 冻结稿：完整独立对抗复核报告

复核人：独立对抗复核（单一任务，专属只读工作区）。复核日期：2026-10-10。正式基线 audit_twenty_seven。

## §0 被审对象、哈希、复核方式与操作边界

**被审对象.** 本地子命题 O3-COUNTABLE-LINE-BOUNDARY-DATA（Route C 计划 O3 的第七个子命题，候选 (c∞)）的冻结稿 `/home/user/work/o3g-review/full-review/proof.md`（836 行）。下文「第 n 行」都指这份冻结稿的行号。

稿件声称（严格、本地新证或自证）：
- 引理 3.1、3.2：振荡尾和，其中 3.2 是啁啾尾和；
- 引理 4.1：带振荡余项的等模对角系统；
- 引理 5.1 与定理 C∞：可容许图卡，O3B 定理 C(b)(c) 对 (L∞) 成立；
- 推论 6.1、注 6.3；
- 定理 7.1、引理 7.2、推论 7.3、引理 7.4、推论 7.5；
- 推论 8.1（`THM-COND`）。

以下各条标为启发式或比较，不承重：注 5.3、注 6.2、注 7.6、注 8.2。

**哈希（实测）.**

| 文件 | sha256（实测） | 期望 | 结论 |
|---|---|---|---|
| `proof.md` | `9b707f9f86b3046ac78a9a6b57a08f19720f46e0239debc9f098972f10bb17b0` | 同左 | 一致 |
| `library/proofs/route-c-o3-countable-line-boundary-data.md` | 同上 | — | 与 `proof.md` 逐字节相同（`cmp`） |
| `library/evidence/route-c-o3-clbd-audited-draft.md` | 同上 | — | 与 `proof.md` 逐字节相同（`cmp`） |
| `library/evidence/route-c-o3-clbd-check.py` | `56bcd1cd195e5991c19e3405ab7ba8bdda6559da5073d2ad106a065a20a7a8d7` | 同左 | 一致 |
| `library/evidence/route-c-o3-clbd-check.out.txt` | `9f05e38200cd690af96f55490926603fc8c5b3bf1be1bafbca808af91675945b` | 同左 | 一致 |
| `library/evidence/route-c-o3-clbd-input-excerpts.json` | `b4760f79b9eb1dc5e77166c7146336230d035dd5762b4aa60a63a1a72d000674` | 同左 | 一致 |
| `library/evidence/route-c-o3-clbd-prior-artifacts.json` | `535bf726dbaae79540eb19daeca6f1c82d6d6dc6363f45a4d5f69c6dbaf6655b` | 任务说明未给 | 只作记录 |
| `library/evidence/route-c-o3-clbd-prior-metadata.json` | `3c9493328d9dd3dcbb34a155a2f8dc5365bb8694721e818b15b7151e6a698670` | 任务说明未给 | 只作记录 |
| `NCG-RH-audit_twenty_seven.zip` | `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e` | 同左 | 一致 |
| `input-corpus/90-INDEX.jsonl` | `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5` | excerpts 的 `index_sha256` | 一致 |

其它核对：
- `input-corpus/` 与 zip 逐文件比对：2469 个文件，缺失 0、不同 0、多余 0。
- prior-artifacts JSON 记录了 478 个轮初文件的哈希。它们在 `library/` 副本中全部一致，其中包括被复用的 O3B、O3CL、O3U、O2 四个证明文件。
- 被复用的四个文件的状态行都是「完整独立对抗复核 PASS、最终增量复核 PASS、均已处置」。

**复核方式.**
1. 通读冻结稿全文，再逐处对照 `library/proofs/` 中被引用的条目：
   - O3B：定义 3.1、引理 3.2、定理 C 及其证明第 1–4 步、推论 3.5、命题 D1、定理 D2、注 5.1、5.2、定义 5.3、命题 D3、引理 D4、推论 8.1；
   - O3CL：定义 3.1、引理 3.2、3.3、定理 A‴ 第 1–6 步、§5.1–§5.5、推论 6.2、§7、§8、§2 audit_two 行、§10；
   - O3U：§5 定理 A″（含 (4)(12)）、§6.1–§6.4 与 (19)–(26)；
   - O2：定义 4.1、引理 4.3、4.5、(21)(22)、引理 6.3 证明 (i)–(v)、(31)–(33)、引理 7.1；
   - O3F：引理 1.3。
2. 对全部承重引理与定理逐行手推，关键步骤写入 §3。
3. 用独立脚本逐字比对输入记录（§2）。
4. 把作者脚本复制到草稿区，以 `python3 -I` 原样复跑，与存档输出逐字节比对。另写四个与作者脚本不共享代码的独立核验脚本，覆盖任务说明 (a)–(e) 各项（§4）。

**操作边界（遵守情况）.**
- 只读工作区 `/home/user/work/o3g-review/full-review/` 未写入任何文件。
- 一切脚本与输出只写在 `/home/user/work/o3g-review/reviewer-scratch/`。
- 未写 `/home/user/RH`；未做 git 操作，未联网，未运行 session_open.py，未分配 rev，未改正式语料。
- Python 一律以 `python3 -I` 运行（numpy 2.5.3、sympy 1.14.0、mpmath 1.3.0）。
- 本报告不引用任何未经直读的文献。

## §1 总体结论

**PASS**：BLOCKER 0／MAJOR 0／MINOR 9／可选 3（O3LR-01–O3LR-09 为 MINOR，O3LR-10–O3LR-12 为可选）。

承重数学链已逐步手推，没有发现错误，也没有发现不能在本文件框架内补上的缺口。这条链依次是：
1. 引理 3.1、3.2；
2. 引理 4.1；
3. 引理 5.1(a)–(e)；
4. 定理 C∞(a)：(K1)–(K5) 逐条成立；
5. 定理 C∞(b)(c)：O3B 定理 C(b)(c) 的证明逐字适用；
6. 推论 6.1、注 6.3；
7. 定理 7.1、引理 7.2、推论 7.3、引理 7.4、推论 7.5；
8. 推论 8.1(a)。

主要核验结论如下。
- **核心机制成立.**
  - 在 $\Lambda$ 的特征标架中，对角振荡项与 $D$ 可交换，被精确并入 $D'=D\,\mathrm{diag}(1+x,1+\bar x)$。O3B 定义 3.1 与引理 3.2 都不要求 $\Lambda$、$D$ 光滑，所以这一步无条件。
  - 离对角项带啁啾相位 $e^{i(\nu j-2\Theta_j)}$。由引理 3.2，其尾和对一切 $\nu$ 一致地为 $O(j^{-1/4})$，所以一步 Harris–Lutz 变换后的余项是 $O(\mathfrak e^2j^{-5/4})$，可和。
  - 振幅由 Wronski 恒等式钉住（O3B 定理 C 第 3 步）。因此 $j^{-3/4}$ 归一的 Levinson 型边界值存在，不需要任何频率条件，也不需要小除数下界。
  - 恒等式 (6)、回到原坐标的计算、$J$-对称性都经复核人符号核对。
- **(H3⁺) 的使用正确.** O3U 引理 6.3′、O2 引理 6.3 证明 (i)–(v) 与 (31)–(33) 中涉及 $e^{\rm sm}$ 的界，在 $j$ 处只用到 $|k-m_j|\le2$ 的 $e^{\rm sm}_k$，确为逐点。把 $\eta$ 换为 $\eta_j$ 后各估计逐字成立，而且 $\sum_j\eta_j/j\le K\sum_m|e^{\rm sm}_m|/m$。
  - 证明不经过 O3CL 定理 B‴(i) 的 $c_*\eta<\frac14$，所以 (L∞) 中 $\eta$ 不必小。
  - 复核人的对抗数值 [c3] 取 $\eta=3$ 的稀疏共振块，(H3⁺) 成立而 $c_*\eta=24$；结果与定理相符（§4.5）。
- **数值.** 作者脚本复跑与存档逐字节相同（末行计时除外）。独立核验涵盖：引理 3.2 换 $\theta_\infty$、$\varrho$、复系数 $c$、两个 $\sigma$ 与更密的 $\nu$；两条新类内链；四个对抗配置；注 5.3 共振机制的九个变体与对照。它们都与稿件的严格陈述一致。
- **发现集中在非承重部分.** 一处代数错误（注 6.2 的 $\det G$），一处启发式系数差 2 倍（注 7.6），推论 8.1(b) 漏写门槛，§10 模板缺项，若干措辞与证据标签不准。都不影响任何定理。

## §2 哈希与输入核对

### 2.1 正式记录、经典清单与 04-ROUTE-C 的逐字比对

独立脚本 `reviewer-scratch/indep/check_inputs.py`（输出 `check_inputs.out.txt`）的结果：
- **17 条记录.** excerpts JSON 中的 17 条记录在 `records/audit_thirty/records.jsonl` 中各出现一次，作为 JSON 对象与索引行完全相同；`missing_records` 为空。这 17 条是：
  - C-ARCH-JACOBI、S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、CCM24-T1-S4；
  - A-JACOBI-RESONANCE、A-CLOSURE-DEFECT、A-RESONANCE-FREQ-ARITH、A-FREQ-IS-GUDERMANN、A-RESONANCE-SPECTRUM、UNVER-RESONANCE-LAST-STEP；
  - A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK；
  - A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION、A-PR-ARCHIMEDEAN-WKB、UNVER-C-PROLATE-REALIZATION。
- **91-SOURCES.** 第 190、203、210 行（CLASSIC-JacobiDeficiency、CLASSIC-BakerLinearForms、CLASSIC-KroneckerWeyl）与 excerpts 逐字相同。excerpts 的 40 个 CLASSIC 编号与 91-SOURCES 表格行的编号集合相同。
- **04-ROUTE-C.** 第 18–26 行（302 字符）与第 113–125 行（609 字符）与 excerpts 逐字相同。
- **91-SOURCES 关键词检索.**
  - 没有 Levinson、Harris、Lutz、Corput、Kusmin 的条目。
  - 「Landau」只出现在 Landau–Widom 与 Landau 公式（UNVER-LANDAU-FORMULA）中；「Liouville」只出现在 Sturm–Liouville 与 Liouville–Green 渐近中。两者都不是 Kusmin–Landau 不等式或 Liouville 下界。
  - 第 220 行把「Abel 分部求和」判为背景；第 221 行把 von Neumann 扩张理论判为背景。
  - 所以稿件第 206 行的说法属实；第 191 行把 von Neumann 理论标为「背景」，与清单口径一致。

### 2.2 §1.4 输入表的状态、ref 与转述

逐行对照索引记录的状态与 ref 字段：

| 稿件第 185–204 行的条目 | 索引状态 | 稿件所写 | 结论 |
|---|---|---|---|
| O3B、O3CL、O3U、O2 各行 | 本地 reviewed | 同 | 正确；所列式号、编号都存在，内容见 §2.4 |
| C-ARCH-JACOBI | THM | THM，ref 写「04-ROUTE-C §C.2」，经 O3U 引理 3.2 | 状态正确。索引 ref 为 `route-c/legacy/attempts/variation/weight-variation.md §6；classical-inputs.md §2`，O3B、O3CL 的输入表也这样写；稿件 ref 不准，见 O3LR-08 |
| CLASSIC-JacobiDeficiency | 经典清单 | 推论 6.1 直接使用 | 正确，用法见 §2.3 |
| A-JACOBI-RESONANCE | CONJ | CONJ，ref 写「single-prime-resonance.md 等」 | 状态正确。索引 ref 为 `sonin-weak-form.md Thm 4.2; numerics -1b`（O3CL 表同），见 O3LR-08 |
| A-CLOSURE-DEFECT | NUM | NUM | 正确 |
| A-RESONANCE-FREQ-ARITH | THM | THM，Prop B, Cor 2.1 | 正确；concl (a) 的恒等式与 $\Omega_2+\Omega_3=\pi$ 等例子转述准确 |
| A-FREQ-IS-GUDERMANN | THM | THM，Thm 5、Cor 5.1–5.2 | 正确。「只关于驱动项 $\mathcal C^{(k)}_{nn}$」准确；Cor 5.2 给出 $j\Omega_\gamma\equiv\Omega_{\gamma_j}$，$\gamma_j\in\mathbb Q$，所以 §8 第 729 行「二次谐波频率是有理型」有据 |
| A-RESONANCE-SPECTRUM | NUM | NUM | 正确；「$n\le10^3$、二次谐波加 $O(n^{-1/2})$、$j\ge3$ 谐波未分辨」与 concl 一致 |
| UNVER-RESONANCE-LAST-STEP | OPEN | OPEN | 正确 |
| A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION | THM-COND、OPEN | 同 | 正确，ref 与索引一致 |
| A-PR-ARCHIMEDEAN-WKB | THM-COND | 不使用 | 正确 |
| CLASSIC-BakerLinearForms、CLASSIC-KroneckerWeyl | 经典清单 | 不使用 | 正确，全文没有承重地使用 |
| S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、CCM24-T1-S4 | THM | 背景 | 可接受 |
| A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK | NUM | NUM | 正确 |
| UNVER-C-PROLATE-REALIZATION | OPEN | 目标 | 正确 |

### 2.3 承重核对

- **`NUM`／`CONJ`／`OPEN`／`THM-COND` 记录都不承重.**
  - A-JACOBI-RESONANCE、A-CLOSURE-DEFECT、A-RESONANCE-SPECTRUM、UNVER-RESONANCE-LAST-STEP 只出现在 §8 条件式的前提列表与 §9。
  - A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION 只出现在注 6.2 的比较中。
  - A-PR-ARCHIMEDEAN-WKB 被明确排除。
  - 推论 8.1 以 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 为显式输入；$\{2,3\}$ 读数段只列各前提的状态，结论写作条件式。
- **A-RESONANCE-FREQ-ARITH（THM）也不承重.** 引理 7.4 所用的恒等式 $e^{2i\Omega_\gamma}=((q+ip)/(q-ip))^4$ 在第 662 行一行自证，该记录只作一致性对照。复核人以精确整数重核了这一恒等式（§4.7）。
- **未入单的经典结果都在文件内自证.**
  - 离散 Levinson（等模对角）：经 O3B 引理 3.2，已审，文件内自证；
  - Harris–Lutz 一步变换：引理 4.1 逐式写出；
  - van der Corput／Kusmin–Landau 型估计：由引理 3.2 的二进块加 Abel 分部求和自证；
  - Liouville 下界：由引理 7.4 自证。

  逐处核对，没有发现以「标准结果」名义承重地调用文献的地方；第 120–126 行的「文献定位」只作定位。
- **CLASSIC-JacobiDeficiency 的直接使用**（推论 6.1 证明，第 559 行）是正确的。
  - 链矩阵 $\mathfrak J^{(r)}$ 的 $A_j=a_{m_j}a_{m_j+1}>0$，$B_j$ 为实数，满足清单条目的前提。
  - $z=i$ 处的多项式解 $P(i)$（O2 引理 7.1 的 $P$：$P_0=1$，满足全部行）就是清单中的 $P_k(i)$。
  - 定理 C∞(c) 给出 $P(i)=O(j^{-3/4})\in\ell^2$，由清单条目即得亏指数 $(1,1)$。

### 2.4 对已审本地文件的引用核对（式号、编号、步骤、量词）

1. **O3B 定理 C(b)(c) 的证明只用四样东西**（第 148–154、508–512 行）。逐步读 O3B 第 151–167 行：
   - 第 1 步用 $W_{j+1}=\widetilde M_j(z)W_j$（O3B (1)，即 O2 (21)(22)）、(K1)(K2)(K4)(K5)、$\sup\|V_j^{-1}\|<\infty$、O3B 引理 3.2，以及「$A_j>0$，所以链方程可向两侧唯一延拓」；
   - 第 2 步只用 (5) 与 (2)；
   - 第 3 步用 $P(0)$、$Q(0)$、$\mathfrak W_n=1$、(K3)(K4) 与 $s_n=2\sqrt\kappa n^{3/2}$；
   - 第 4 步用 (K3)(K4)、$\mathcal K$ 实、$\bar V=VJ$、$A$ 与 $B$ 为实数；
   - (c) 只用 (6) 与第 1、3 步。

   确认**没有用到 (L) 的其它部分**：(L) 只在定理 C(a) 构造图卡时出现。稿件所列「四样东西」之外，证明还隐含用到链方程的结构，即 $W_{j+1}=\widetilde M_jW_j$ 与 $B_j$ 为实数。这两点对任意正数列 $a_m$ 都成立，而且 (1) 已列入输入表，所以承载完整。
2. **O3U 引理 6.3′ 的证明 (v) 与 O2 引理 6.3 的证明 (i)–(v) 中的界都是逐点的**（第 428–436 行）。逐项核对 O2 第 404–421 行与 O3U 第 391–405 行：
   - (i)：$|A^{\rm r}_j|\le Kj(|e^{\rm sm}_{m_j}|+|e^{\rm sm}_{m_j+1}|+|t_{m_j}|+|t_{m_j+1}|)+K(\cdots)^2$；
   - (ii)：$\Phi(\alpha,e^{\rm sm})_{m_j}/s_j-\Delta H_j$ 只含 $g^{\rm sm}_j$ 与 $g^{\rm sm}_{j+1}$，即 $e^{\rm sm}_{m_j-2},\dots,e^{\rm sm}_{m_j+1}$；
   - (iii)：同 (i)；
   - (v)：每个 $\Phi(f,g)_m$ 只含 $f_{m-1}$、$f_m$ 与 $\Delta g_{m-2}$、$\Delta g_m$，即指标 $m-2,\dots,m+1$；
   - 预剪切 (31)(32) 中，$U_j$ 含 $H_j$（指标 $m_j-2$、$m_j-1$）与 $H_{j+1}$（指标 $m_j$、$m_j+1$）。

   所以在 $j$ 处只涉及 $|k-m_j|\le2$ 的 $e^{\rm sm}_k$；稿件取 $|k-m_j|\le3$，更宽。把 $\eta$ 换为 $\eta_j$ 后各估计逐字成立。二次项 $\Phi(e^{\rm sm},e^{\rm sm})$ 的界是 $K\eta_j\sup|e^{\rm sm}|$，常数依赖有限的 $\sup|e^{\rm sm}|$。

   关于 $\sum_j\eta_j/j\le K\sum_m|e^{\rm sm}_m|/m$：每个 $k$ 只在满足 $|k-r-2j|\le3$ 的至多 4 个 $j$ 中出现，且这些 $j\ge(k-r-3)/2$，所以成立。预剪切的其余修正（$O(|H|/j)$、$O(|H|\eta/j)$、$\varepsilon_jH_{j+1}H_j$）都是 $O(j^{-3/2})$，不论 $\eta$ 大小都可和。**确认.**
3. **O3CL 定理 A‴ 的第 1、2 步只用 (D1)–(D3)、(A4)、(A5)**（第 440 行）。读 O3CL 第 155–163 行：
   - 第 1 步用 (D1)、O2 (11)(12)、(D2) 中 $G$ 的形状（由此得 $G'$）、(D3)（得 $E'$）与 (A4)(A5)（控制 $U'$、$R'$）；
   - 第 2 步用 (4)、$Y$ 有界、$\|E'\|,\|U'\|=O(1/j)$ 与 (A5)。

   O3CL 第 149 行自己也写明：第 1、2 步「只用 (D1)–(D3)、(A4)、(A5)」。$U\equiv0$ 时 $U'=0$，(5) 就是稿件第 441 行的式子。**确认.**

   O3CL §5.5（第 267–281 行）对 (D1)(D2)(D3)(D3⁺) 的验证只用结构部分 $d=\delta+e^{\rm str}$，与 $e^{\rm sm}$ 无关；预剪切的修正可和。**确认.**
4. **$\Lambda$ 的特征数据与 $V_j=V_\infty+\mathcal S^{-1/2}_1$**（第 444–447 行）。对照 O3U 第 226–235 行（第 4 步与 (12)）与 O3CL 第 169 行（第 4–6 步把 $\widehat N$ 换为 $\bar N$ 后逐字成立）：
   - $\mathcal D=\varepsilon(\bar N-N_\infty)+\langle E''\rangle$ 是实矩阵，元素属于 $\mathcal S^{-1}_1$；
   - 特征值为 $1+\frac12\mathrm{tr}\mathcal D\pm i\omega$，$\omega/\varepsilon\in\sqrt{k_\infty}+\mathcal S^{-1/2}_1$；
   - $V_j=[v^+_j,v^-_j]$，由 $X$ 为实矩阵得 $v^-=\overline{v^+}$；$V_j=V_\infty+\mathcal S^{-1/2}_1$，$\det V_\infty=-2i\sqrt{k_\infty}$。

   O3CL 第 273 行给出 $\bar N_j=\widehat N(\mu_j,k_j)=\begin{pmatrix}\mu_j&1\\-1&-\mu_j\end{pmatrix}$，它无迹，所以第 451 行的 $\mathrm{tr}\mathcal D=\mathrm{tr}\langle E''\rangle$ 成立。O3CL 第 280 行的 $\varepsilon_j^2=\kappa/(4j)$ 即 $c_\varepsilon=\sqrt\kappa/2$。**确认.**
5. **其余引用.** 逐处对照以下条目，编号与内容都一致：O2 引理 4.3(a)(c)；O3CL 引理 3.2(b)(c)(d)、引理 3.3、(D3⁺) 的公式；O3B 命题 D3(a)(b)；O3CL 推论 6.2 的 $w(\Omega_\gamma)=\frac{1+\gamma^2}{2\gamma}$；O3CL §7 的 $(\mathrm S^\infty)$ 及其弱形式；O3CL audit_two 行与 audit_five 行；O3CL §10 断点 (4)；O3F 引理 1.3。

   例外有两处：注 7.6 对 $(2,1)$ 元的转述（见 O3LR-02）；推论 8.1(b) 漏写门槛（见 O3LR-03）。

### 2.5 范围陈述

- (L∞)（第 32–39 行）由三部分组成：O3CL 的 (H1′)(H2∞)(H3′)(H4′)，加 (H3⁺)，加 $C_\pi^2<2\pi\lambda^2$。
- **$\eta$ 的含义.** O3U 第 287 行的 (H3′) 是「$\sup_m|e^{\rm sm}_m|\le\eta$」。$\eta$ 是一个上界参数，不是小性条件；小性 $c_*\eta<\frac14$ 出现在 O3U 定理 B′(i) 与 O3CL 定理 B‴(i) 的结论里。稿件第 521 行「(H3′) 中 $\eta$ 是 $\sup_m|e^{\rm sm}_m|$」应改为「可取 $\eta=\sup_m|e^{\rm sm}_m|$」，见 O3LR-09。
- **$\eta=0$ 与 (H3⁺).** 「$\eta=0$ 即 $e^{\rm sm}\equiv0$」正确，因为 $\sup|e^{\rm sm}|\le\eta=0$。(H3⁺) 严格包含 $\eta=0$，而且**不要求 $\eta$ 小**：定理 C∞ 的证明只用 $U$ 可和，不经过 $c_*\eta<\frac14$。
- **结论的真实范围.** 由上，(L∞) 包含 $c_*\eta\ge\frac14$ 而 (H3⁺) 成立的链，例如稀疏块上的大余项。定理 C∞(c) 对这些链给出极限圆与 $O(j^{-3/4})$，而 O3CL 的判据对它们不给结论。所以稿件结论的范围比 O3CL 的极限圆判据更宽。
- 稿件没有明说这一点：第 71、519 行只说「可取 $\tau=0$」，实际上 $c_*\eta$ 的损失也一并去掉了，见 O3LR-11（可选）。复核人的对抗数值 [c3] 检验了 $\eta=3$ 的情形（§4.5）。
- 「$e^{\rm sm}_m\to0$ 时把有限个首项移入 $t$，可使 $\eta$ 任意小」（第 521 行）成立：有限个有界项满足 $\sum m^{-1/2}|t_m|<\infty$。

### 2.6 提示词合规

| 提示词要求 | 稿件位置 | 判定 |
|---|---|---|
| 只选一个 O3 所需、未被覆盖的严格子命题（优先 (c∞)） | 全文 | 符合 |
| 先核对 $z\ne0$ 能否经标架图卡的常数变易归结为 $z=0$ | 注 6.3（第 575–585 行） | 符合，证明正确（§3.7） |
| 断点的准确位置与所需条件的准确形式 | §2 第 235–241 行、注 4.2、定理 7.1 | 基本符合。「需要 (C$_{\log}$)」把充分条件说成所需条件，见 O3LR-05 |
| 至少比较 (audit_two)(RH)(audit_six′) 三类 | §2 第 210–241 行 | 符合：列出 audit_one–audit_seven，其中 audit_one、audit_two、audit_four 机制不同；对应关系见第 230–233 行 |
| (RH) 预期的 $\log^2$ 条件须准确推出或否定 | 第 235–239 行、注 4.2 | 符合（§3.10 逐一手推）：原标架（audit_three）需 $\lvert e^{i\nu}-1\rvert^{-1/2}$ 幂权；旋转标架而对角也作 HL 需 $\log^2$；audit_one 无需条件；平均相位只需一次对数权（充分条件） |
| 驻相穿越 $j\asymp1/\omega^2$ | 注 3.3、第 241 行 | 符合 |
| 与 Baker 型下界比较 | 注 8.2、§8 | 符合；对有界阶组合，Liouville 下界已足够（§3.9） |
| $\{2,3\}$ 落在哪一侧；$\Omega_2+\Omega_3=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$；振幅衰减只有 `NUM` | §8 第 724–744 行、§9 [D] | 符合 |
| 不得无依据调用 Friedrichs 延拓 | 全文 | 符合：没有使用；推论 6.1 只引 D3(e) 的前半（不下有界） |
| 较弱接口与 `NUM` 单列 | §1.3、注 5.3、§9 | 基本符合；个别数值判读与启发式的措辞越界，见 O3LR-06 |
| Q 检验四项 | 第 243–253 行 | 符合；「退化为 O3B 引理 3.4」不准，见 O3LR-09 |
| §10 按替代路线库 §8 模板 | 第 792–832 行 | 缺四项模板条目，见 O3LR-04 |
| O3 保持 `partially_proved`；正式 audit_twenty_seven 不变 | 第 118 行 | 符合 |
| 操作边界（不运行 session_open.py 等） | 第 21 行 | 符合（稿件自述；本复核不涉及作者会话） |

## §3 逐条数学核对

### 3.1 引理 3.1（无啁啾尾和，常数 5）

1. **分部求和式**（第 263 行）。由 $\zeta^l=(\zeta^{l+1}-\zeta^l)/(\zeta-1)$，
$$\sum_{l=a}^{b-1}c_l\zeta^l=\frac1{\zeta-1}\Bigl[c_{b-1}\zeta^b-c_a\zeta^a+\sum_{l=a+1}^{b-1}(c_{l-1}-c_l)\zeta^l\Bigr],$$
与稿件一致。
2. **界.**
   - 端点：$|c_{b-1}|,|c_a|\le\|c\|/a$。
   - 差分：$\sum_{l=a+1}^{b-1}|c_l-c_{l-1}|=\sum_{l=a}^{b-2}|\Delta c_l|\le\|c\|(a^{-2}+a^{-1})\le2\|c\|/a$。
   - 合计 $4\|c\|/(ad)$。部分和是 Cauchy 列，所以 $|T_a|\le4\|c\|/(ad)$。正确。
3. **$jd\ge1$.** 此时 $\min=\frac1{jd}$，而 $4\le5$。正确。
4. **$jd<1$.** 令 $L=\lceil1/d\rceil$，则 $L\ge j+1$，且 $L-1<1/d\le L$。
   - $\sum_{l=j}^{L-1}l^{-1}\le j^{-1}+\log\frac{L-1}j\le1+\log\frac1{jd}$；
   - $|T_L|\le4\|c\|/(Ld)\le4\|c\|$；
   - 合计 $\le\|c\|(5+\log\frac1{jd})\le5\|c\|(1+\log\frac1{jd})$。

   由 $x>1+\log x$（$x>1$）得 $\min=1+\log\frac1{jd}$。常数 5 正确。
5. **数值.** 复核人数值（§4.3）给出比值 $\le1.227$，作者为 $\le1.386$。

### 3.2 引理 3.2（啁啾尾和）

**第 0 步（门槛）.**
- 由中值定理，$l^{-1/2}-(l+1)^{-1/2}\in[\frac12(l+1)^{-3/2},\frac12l^{-3/2}]$；又 $|\Delta\varrho_l|\le\|\varrho\|l^{-2}$。所以对充分大的 $j_1=j_1(\theta_\infty,\|\varrho\|,j_0)$，(3) 成立。
- 头部：$j_0\le j<j_1$ 时，$\sum_{l=j}^{j_1-1}|c_l|\le\|c\|j_1\le\|c\|j_1^{5/4}j^{-1/4}$。最终常数取 $7K_1+j_1^{5/4}$，它只依赖 $(\theta_\infty,\|\varrho\|,j_0)$，与 $\nu$、$\sigma$、$c$ 无关。正确。

**第 1 步：$\delta_\pm$ 与两种情形.**
- 由 (3)，块内 $l\in[N,2N)$ 处 $\delta_l=2(\theta_l-\theta_{l+1})\in[\frac{2\theta_\infty}5(2N)^{-3/2},2\theta_\infty N^{-3/2}]$。整块的角变差不超过 $2\theta_N\le\pi/8$。正确。
- 情形 B：$d_l\ge\sqrt2$。端点项 $\le\sqrt2\|c\|/N$；差分项 $\le N\bigl(\frac{4\|c\|}{\sqrt2N^2}+\frac{2\|c\|\delta_+}{2N}\bigr)=O(\|c\|/N)$。正确。
- 情形 A。$\phi_l=\nu+2\sigma\theta_l$ 是**实数列**，严格单调：$\sigma=1$ 时递减，$\sigma=-1$ 时递增。
  - 若某个 $\rho_{l^*}\le\pi/2$，取 $n_0$ 使 $|\phi_{l^*}-2\pi n_0|\le\pi/2$。则块内一切 $l$ 满足 $|\phi_l-2\pi n_0|\le5\pi/8<\pi$，从而 $\rho_l=|\phi_l-2\pi n_0|$。
  - $\rho_l$ 是单调实数列减去常数后取绝对值，所以是 V 形或单调的。在这一 $n_0$ 的选取下结论成立。

**(i) 坏集.**
- 由 $\rho$ 的 V 形，$I$ 是连续的一段整数。
- $\phi_l$ 在宽为 $2\eta$ 的区间内、步长 $\ge\delta_-$，所以 $\#I<2\eta/\delta_-+1$。
- $2\eta/\delta_-=5\cdot2^{3/2}N^{3/4}/\theta_\infty\le15N^{3/4}/\theta_\infty$。
- 于是坏集的贡献 $\le(15/\theta_\infty+1)\|c\|N^{-1/4}$。正确。

**(ii) $\rho_l\ge\eta+m(l)\delta_-$.**
- **$I\ne\varnothing$ 时.** 记 $\psi_l:=\phi_l-2\pi n_0$，不妨设它递减，$l_c$ 为变号处（$\psi_l>0\iff l<l_c$）。设 $R$ 在 $I$ 右侧。若某个 $l\in R$ 满足 $l<l_c$，则 $I$ 的右端点 $l'$ 满足 $l'<l<l_c$，由单调性 $\rho_{l'}=\psi_{l'}\ge\psi_l=\rho_l\ge\eta$，与 $l'\in I$ 矛盾。所以 $R\subset[l_c,\infty)$；在 $R$ 上 $\rho=-\psi$，每步恰增加 $\delta_l\ge\delta_-$，又起点 $\rho_s\ge\eta$。左侧同理。
- **$I=\varnothing$ 时.** 稿件说「以 $\rho$ 的极小点为界」「每走一步 $\rho$ 至少增加 $\delta_-$」。若块内 $\phi_l-2\pi n_0$ 变号，变号的那一步 $\rho$ 的增量可小于 $\delta_-$，所以这里需要补一句理由。
  - 理由：由 (3)，$\theta_N=\sum_{l\ge N}(\theta_l-\theta_{l+1})\ge\frac{\theta_\infty}5\int_N^\infty x^{-3/2}dx=\frac{2\theta_\infty}5N^{-1/2}$。又 $\theta_N\le\pi/16$，所以 $\theta_\infty\le\frac{5\pi}{32}N^{1/2}$，从而 $\delta_+\le\frac{5\pi}{16}N^{-1}<2N^{-3/4}=2\eta$。
  - 而 $I=\varnothing$ 时，若相邻两点异号，它们的距离至少为 $2\eta>\delta_+$，不可能。所以块内不变号，$\rho$ 单调，极小点是端点，断言成立。
  - 证明正确，但这一步在稿件中是隐含的，见 O3LR-10（可选）。

**端点项与差分项.**
- 端点：$|g_l|\le\frac\pi2\|c\|N^{-1}\eta^{-1}=\frac\pi2\|c\|N^{-1/4}$。
- 差分：$|c_l-c_{l-1}|\le\|c\|N^{-2}$，$|c_{l-1}|\le\|c\|N^{-1}$；稿件取的常数 4 与 2 偏宽。正确。

**两个求和.**
- $\sum1/d_l\le\frac\pi2[\eta^{-1}+\delta_-^{-1}\log(1+N\delta_-/\eta)]$，其中 $\delta_-^{-1}=\frac{5\sqrt2}{\theta_\infty}N^{3/2}$，$N\delta_-/\eta=\frac{\theta_\infty}{5\sqrt2}N^{1/4}$。
- $\sum1/(d_ld_{l-1})\le\frac{\pi^2}2[\eta^{-2}+(\eta\delta_-)^{-1}]$，其中 $(\eta\delta_-)^{-1}=\frac{5\sqrt2}{\theta_\infty}N^{9/4}$。
- 「每个 $\min(m(l),m(l-1))$ 至多出现两次」偏宽，但成立。

**指数记账.**
- 坏集：$N^{3/4}\cdot N^{-1}$；
- 端点：$N^{-1}\eta^{-1}$；
- 第一个和：$N^{-2}\cdot N^{3/2}\log N$；
- 第二个和：$N^{-1}\delta_+\cdot N^{9/4}=2\theta_\infty\cdot\frac{5\sqrt2}{\theta_\infty}\frac{\pi^2}2N^{-1/4}$，其中 $\theta_\infty$ 恰好消去。

除第一个和是 $O(N^{-1/2}\log N)$ 外，各项都是 $N^{-1/4}$。$\eta=N^{-3/4}$ 正好使坏集（$\eta N^{1/2}$）与端点（$N^{-1}\eta^{-1}$）平衡，是最优的选取。$K_1$ 只依赖 $\theta_\infty$，对 $\nu$、$\sigma$ 一致。正确。

**第 2 步（二进求和）.** $\sum_q2^{-q/4}=1/(1-2^{-1/4})\approx6.29\le7$。把 $j$ 换成任意 $J_1$ 即得 Cauchy 性，级数收敛。正确。

**注 3.3.** 驻相点（$\nu\equiv\mp2\theta_l$）附近的窗口宽 $|f''|^{-1/2}\asymp\theta_\infty^{-1/2}N^{3/4}$，贡献 $\asymp N^{-1}\cdot N^{3/4}$，所以 $j^{-1/4}$ 不可改进。复核人的独立数值确认了这一点（§4.3）。

### 3.3 引理 4.1 与注 4.2

1. **旋转标架中的元素.** $(\mathfrak e_j)_{11}=(\mathfrak E_j)_{11}/\lambda_j=x_j$，$(\mathfrak e_j)_{22}=\bar x_j$（用到 $J\bar{\mathfrak E}J=\mathfrak E$）。
$$(\mathfrak e_j)_{12}=\frac{(\mathfrak E_j)_{12}}{|\lambda_j|}e^{-i(\Theta_j+\Theta_{j+1})}=\sum_\nu\frac{(\mathfrak E^\nu_j)_{12}e^{-i\theta_j}}{|\lambda_j|}e^{i(\nu j-2\Theta_j)},$$
$(\mathfrak e_j)_{21}=\bar b_j$。与稿件一致。
2. **$\beta^\nu$ 的类属.** $e^{-i\theta}/|\lambda|\in\mathcal S^0_1$：它有界（由 $|\lambda|\ge\frac12$），且 $\Delta\theta=O(j^{-3/2})$、$|\Delta|\lambda||\le|\Delta\lambda|=O(1/j)$。由 O2 引理 4.3(a) 得 $\beta^\nu\in\mathcal S^{-1}_1$。正确。
3. **$q_j$.** 外层对 $\nu$ 的和绝对收敛，所以 $q_{j+1}-q_j=b_j$。
   - 由引理 3.2 第 2 步对部分和的一致界与控制收敛，$q_j=-\lim_J\sum_{l=j}^{J-1}b_l$。
   - 所以 $q$（从而 $\widetilde Q$）只依赖序列 $\lambda$ 与 $\mathfrak E$，不依赖所取的表示，也与 $z$ 无关。正确。
4. **恒等式 (6).** 由 $Q_{j+1}-Q_j=\mathfrak e^{\rm o}_j$ 直接展开即得。复核人用 sympy 对一般 $2\times2$ 矩阵核对，差为零（§4.7）。
5. **范数界.** $|q|\le\frac12$ 时 $(I+Q)^{-1}=(I-Q)/(1-|q|^2)$，元素和范数 $\le(2+2|q|)/(3/4)\le4$；$\|(I+Q)^{-1}-I\|=\|(|q|^2I-Q)/(1-|q|^2)\|\le4|q|$。由此 $\|\mathfrak r'_j\|\le K(\mathfrak e^2j^{-5/4}+\|P_j\|)$。正确。
6. **回到原坐标.**
   - $\Phi_{j+1}(I+Q_{j+1})^{-1}\Phi_{j+1}^{-1}=(I+\widetilde Q_{j+1})^{-1}$；
   - 由对角矩阵可交换，$\Phi_{j+1}\mathfrak e^{\rm d}_j\Phi_j^{-1}=D_j\mathfrak e^{\rm d}_j$；
   - $P'_j$ 的 $(a,b)$ 元的模为 $|\lambda_j|\,|(\mathfrak r'_j)_{ab}|$；
   - $J\overline{\widetilde Q}J=\widetilde Q$，$\|\widetilde Q\|=2|q|$。

   sympy 核对差为零。正确。
7. **常数依赖.** 第 360 行说「$K$ 只依赖引理 3.2 中的常数与 $\sup|\lambda|$」。实际上 $K$ 还经由 $\|\beta^\nu\|\le K\|\mathfrak E^\nu\|$ 依赖 $\|\lambda\|_{0,1}$ 与下界 $|\lambda|\ge\frac12$。不影响结论，见 O3LR-11（可选）。
8. **注 4.2.** 若对角部分也作 Harris–Lutz，需要 $\sum_j\|\mathfrak e_j\|\|Q^{\rm d}_j\|<\infty$。由引理 3.1，
$$\sum_j\frac1j\min\Bigl\{\frac1{jd},1+\log^+\frac1{jd}\Bigr\}\approx\int_1^{1/d}\frac{1+\log(1/(xd))}x\,dx+O(1)=\log\frac1d+\frac12\log^2\frac1d+O(1).$$
所以条件确为 $\log^2$ 型，比 (C$_{\log}$) 强。推导正确。

### 3.4 引理 5.1(a)–(e)

- **(a) 预剪切.** 见 §2.4 第 2 条。
  - $H_j\to0$：由 $|H_j|\le K\eta_j\varepsilon_j$。
  - $z$ 只进入 $z\mathfrak n_j$，$\|\mathfrak n_j\|=O(j^{-3/2})$，经有界的预剪切后仍可和。
  - **确认**（不需要 $\eta$ 小）。
- **(b) 第一次平均.** 见 §2.4 第 3 条。
  - $\mathcal K_j=L_j^{-1}T^{(1)}_j$，其中 $L_j^{-1}=I+\mathrm{Nil}(\Pi_j)$，第一行为 $(1,0)$；$\mathrm{Nil}(a)=\begin{pmatrix}0&0\\a&0\end{pmatrix}$（O2 第 165 行）。
  - $\mathcal K_j$ 的第一行等于 $T^{(1)}_j$ 的第一行，趋于 $(1,0)$；$\det\mathcal K_j=\det(I+\varepsilon_jY_j)\to1$。**确认.**
- **(c) 特征数据.**
  - $\omega=\varepsilon(\sqrt{k_\infty}+s)$，$s\in\mathcal S^{-1/2}_1$，于是 $\omega-\theta_\infty j^{-1/2}=c_\varepsilon j^{-1/2}s\in\mathcal S^{-1}_1$，$\theta_\infty=\frac12\sqrt{\kappa k_\infty}$。
  - $\lambda^+-1\in\mathcal S^{-1/2}_1$。
  - $\theta-\omega\in\mathcal S^{-3/2}_1$。写 $F(x,y)=\arctan\frac x{1+y}-x=x\bigl[\frac{\psi(x/(1+y))}{1+y}-1\bigr]$，其中 $\psi(t)=\arctan t/t$ 为偶函数。对 $\frac1{1+y}-1$ 与 $\psi(t)-1=\chi(t^2)$ 分别用 O2 引理 4.3(c)，各属于 $\mathcal S^{-1}_1$；再乘以 $x\in\mathcal S^{-1/2}_1$，用 4.3(a)。这正是稿件「逐个变量应用」的意思。
  - 所以 $\theta=\theta_\infty j^{-1/2}+\varrho$，$\varrho\in\mathcal S^{-1}_1$，满足引理 4.1(a) 与引理 3.2 的假设。**确认.**
- **(d) 振荡项.**
  - $V^{\pm1}$ 的元素属于 $\mathcal S^0_1$：$\det V\to-2i\sqrt{k_\infty}\ne0$，所以 $1/\det V\in\mathcal S^0_1$。
  - $\mathfrak e=\sum_\nu\|\mathfrak E^\nu\|\le K\sum_\nu\|e^\nu\|_{-1,1}<\infty$，用到 $E''\in\mathcal A^{-1}_1$（O3CL 定义 3.1：$\|f\|_{\mu,k}=\sum_\nu\|c^\nu\|_{\mu,k}$）。
  - 共轭对称：由 $\bar V=VJ$ 得 $\overline{V^{-1}}=JV^{-1}$，所以 $\overline{\mathfrak E}=J\mathfrak EJ$。表示的平移落在符号 $V_{j+1}^{-1}$ 上，不落在 $e^{i\nu j}$ 上。**确认.**
- **(e) 可和余项.** $V_{j+1}^{-1}\Lambda_jV_j=V_{j+1}^{-1}V_j\,\mathrm{diag}(\lambda^\pm_j)$，$\|V_{j+1}-V_j\|\le Kj^{-3/2}$。**确认.**

### 3.5 定理 C∞ 与注 5.2

**(a) 可容许图卡.** 逐条核对 O3B 定义 3.1：
- **$\mathcal K'$ 实且可逆、与 $z$ 无关.** 由 $\overline{V(I+\widetilde Q)V^{-1}}=VJ(I+\overline{\widetilde Q})JV^{-1}=V(I+\widetilde Q)V^{-1}$ 得实性；由 $\|\widetilde Q\|\le\frac12$ 得可逆。所用各量都与 $z$ 无关。**确认.**
- **(K1).**
  - $\overline{VD'V^{-1}}=VJ\overline{D'}JV^{-1}=VD'V^{-1}$，所以 $\Lambda'$ 为实矩阵。
  - $|x_j|\le2\mathfrak e/j$，$|\mathrm{Arg}(1+x)|\le\arcsin|x|\le\frac\pi2|x|$，而 $\theta_j\asymp j^{-1/2}$。所以大 $j$ 时 $\arg\lambda'_j=\theta_j+\mathrm{Arg}(1+x_j)\in(0,\pi)$。**确认.**
- **(K2).** 由引理 5.1(c)。
- **(K3).** $\mathcal K'_jV_j=(I-\mathrm{Nil}(H_j))\mathcal K_jV_j(I+\widetilde Q_j)$。
  - 第一行等于 $\mathcal K_jV_j$ 的第一行乘以 $(I+\widetilde Q_j)$，趋于 $(1,0)V_\infty=(1,1)$。
  - $\det=\det\mathcal K_j\cdot\det V_j\cdot(1-|q_j|^2)\to-2i\sqrt{k_\infty}$。**确认.**
- **(K4).** $\lambda'_j\to1$，$\sum\arg\lambda'_j\ge\sum(\theta_j-2|x_j|)=\infty$。**确认.**
- **(K5).** 由 $(I-\mathrm{Nil}(H))^{-1}=I+\mathrm{Nil}(H)$，
$$\mathcal K'^{-1}_{j+1}\widetilde M_j\mathcal K'_j=V_{j+1}(I+\widetilde Q_{j+1})^{-1}V_{j+1}^{-1}\mathcal K_{j+1}^{-1}\widehat M_j\mathcal K_jV_j(I+\widetilde Q_j)V_j^{-1}.$$
用引理 5.1(e) 与 (5)，它等于 $V_{j+1}(D'_j+P'_j)V_j^{-1}$。减去 $\Lambda'_j$ 后余下 $(V_{j+1}-V_j)D'_jV_j^{-1}+V_{j+1}P'_jV_j^{-1}$，可和。**确认.**

**(b)(c).** O3B 定理 C(b)(c) 的证明对任一可容许图卡成立（§2.4 第 1 条）。O3B 引理 3.2 只要求 $D_j=\mathrm{diag}(\lambda_j,\bar\lambda_j)$ 与 $\sum\|P_j\|/|\lambda_j|<\infty$，不要求 $D$ 光滑；振荡的 $D'$ 无妨。$\mathfrak p'$ 由 Wronski 恒等式钉住，所以 $\prod|1+x_k|$ 不需要任何条件。**确认.**

**注 5.2.** 谱线有限时，相位与 O3B 图卡相位只差收敛序列（由 O3B 命题 D3(b)）。「$\tau=0$」的说法正确，而且实际结论更强：$c_*\eta$ 的损失也一并去掉，并且不要求 $c_*\eta<\frac14$，见 §2.5 与 O3LR-11（可选）。

### 3.6 注 5.3（共振例子；启发式与 `NUM`）

逐步核对量级推导：
1. **预剪切.**
   - $g^{\rm sm}_j=-(-1)^r(\eta c_{m_j-1}+\eta c_{m_j-2})$，与稿件一致。
   - $H_j\approx g^{\rm sm}_j/\sqrt{\kappa j}$，$\varepsilon_jH_j\approx g^{\rm sm}_j/(2j)\approx-(-1)^r\eta\cos(2\sqrt{\kappa j}+\varphi)/j$，与第 528 行一致。
2. **$\mathcal U_j$ 可和.** 记 $e^{\rm sm}_m=(-1)^mf_m$，$f$ 缓变。
   - $\Phi(\alpha,e^{\rm sm})_m=(-1)^{m+1}[\alpha_m(f_{m+1}+f_m-f_{m-1}-f_{m-2})+(\alpha_m-\alpha_{m-1})(f_{m-1}+f_{m-2})]=O(\sqrt m)$；
   - $\Phi(e^{\rm sm},\alpha)_m=O(1)$，$\Phi(e^{\rm sm},e^{\rm sm})_m=O(1)$；
   - 所以 $\mathcal U_j=O(j^{-3/2})$，与第 529 行一致。
3. **$U_j$ 的形状.** $U_j=(-1)^r\eta\frac{\cos(\cdot)}j\,\mathrm{diag}(1,-1)+O(j^{-3/2})$，与第 530 行一致。
4. **特征标架.** $V_\infty^{-1}\mathrm{diag}(1,-1)V_\infty=J$，复核人用 sympy 核对。
5. **旋转标架.**
   - 由 O3B 命题 D3(b)(d)，阿基米德链的图卡相位与 $\sqrt{\kappa j}$ 只差收敛序列。复核人另行核对：此时 $\langle E''\rangle_{12}-\langle E''\rangle_{21}=O(j^{-3/2})$，所以 $\omega_j=\varepsilon_j(1+O(j^{-1}))$，相位中没有 $\log j$ 项，与上句相容。
   - $b_j$ 的两项（共振项与 $e^{-i(4\sqrt{\kappa j}+\cdot)}$ 啁啾项）推导正确。
   - 啁啾项的相位是 $\approx4\Theta_j$，不是 $\pm2\Theta_j$。要用引理 3.2 移去它，须把 $\theta$ 换成 $2\theta$（即 $\theta_\infty\to2\theta_\infty$）后应用，引理对任意 $\theta_\infty>0$ 成立，所以没有问题。稿件第 534 行没有写出这一换法，见 O3LR-12（可选）。
6. **结论.** 共振主部 $I+\frac{\eta}{2j}\begin{pmatrix}0&e^{i\psi}\\e^{-i\psi}&0\end{pmatrix}$ 的特征值为 $1\pm\frac\eta{2j}$，所以两个基本解按 $j^{-3/4}\exp(\pm\sum\eta/(2k))$ 变化。
   - $\eta$ 为常数时为 $j^{-3/4\pm\eta/2}$；$\eta<\frac12$ 时两解属于 $\ell^2$。
   - $\eta_m=A/\log m$ 时为 $j^{-3/4}(\log j)^{\pm A/2}$；此时 $\sum m^{-1}|e^{\rm sm}_m|=\infty$。
   - 推导正确。复核人的独立数值（§4.6）在九个变体与对照上全部印证，包括 $\varphi$、$\sigma$、$\lambda$ 无关性，以及失配 $\kappa$、去掉交错因子后效应消失。
7. **标注.** 注的标题与第 521 行都如实标为启发式与 `NUM`。
8. **「最弱可用形式」（第 543 行）.**
   - 其中严格的部分都正确：O3CL B‴(i) 的界；$c_*\eta<\frac14$ 时两链极限圆；O3B 注 5.2 的标架图卡与 $U(2)$／$U(1)^2$ 参数化。
   - 末句「共振例子表明……不能指望」是启发式结论。
   - 第 541 行「若一切解有公共的模因子……迫使 $\zeta_n^2$ 收敛」需要在 $W$ 向量（含差分）层面的渐近才能计算 Wronski 量，只给 $u_j$ 的标量渐近不够；它只是启发式论证。第 810 行（§10）却把它写成「已说明……被 Wronski 守恒排除」，见 O3LR-06。

### 3.7 推论 6.1、注 6.2、注 6.3

**推论 6.1.** 逐项核对 O3B 各命题证明所用的输入（O3B 第 179–245 行）：
- 推论 3.5(i)(ii) 只用 (3)(4)，即本文的 (8)(9)，加上 $\Theta\bmod2\pi$ 稠密。
- 命题 D1：
  - (i) 只用套叠恒等式；
  - (ii) 用「解为 $O(j^{-3/4})$」，由 C∞(c)；
  - (iii)(iv) 用亏指数 $(1,1)$，由 C∞(c) 与 CLASSIC-JacobiDeficiency（§2.3），另用 von Neumann 理论（背景）；
  - (v)(vi) 用 (iii) 与 $\psi^{\rm c}$、$\psi^{\rm s}$ 为实；
  - (vii) 只用链坐标的代数。
- 定理 D2：用 D1、(8) 的双射与 $P(\mu)$；(iv) 中 $[P(\mu),Q(\mu)]=1$。
- 命题 D3(a)(b)(c)：只用定义 5.3 与定理 C(b)。
- D3(e) 的前半：$B_j=\rho^2m_j+c-a_{m_j}^2-a_{m_j-1}^2$。在 (L∞) 下：
  - $|\delta_m|\le(\sum|C_k|)\sqrt m$；
  - $e^{\rm str}$、$e^{\rm sm}$、$t$ 有界（(H4′) 本身要求 $t$ 有界，O3U 第 289 行）；
  - 所以 $a_m=m+O(\sqrt m)$，$B_j=-8j^2+O(j^{3/2})\to-\infty$。正确。
- 引理 D4：用 D1(9)、D1(iv) 与 D2(iii)。

不含阿基米德部分（O3B 引理 3.4、D3(d)、D3(e) 后半、定理 E、命题 F），这一划分正确。**确认.**

**注 6.2.** 设 $p=(\mathcal A,\mathcal B)(P(0))$，$q=(\mathcal A,\mathcal B)(Q(0))$（列向量）。由 $[u,v]=w_*\det[a_u|a_v]$，
$$G=w_*\begin{pmatrix}q_2&-q_1\\-p_2&p_1\end{pmatrix},\qquad\det G=w_*^2\det[p|q].$$
又 $[P,Q]=1$ 给出 $w_*\det[p|q]=1$，所以 $\det G=w_*$。辛型的比较 $\omega(Ga,Gb)=\det G\,\omega(a,b)$ 与 O3B 注 5.2 的 $[u,v]=\mathcal A_F\mathcal B'_F-\mathcal B_F\mathcal A'_F$ 也给出同一结果。稿件第 570 行写 $\det G=w_*\det[\cdots]$，按 $[P,Q]=1$ 它等于 1，与正确值 $w_*$ 相差一个因子 $w_*$（sympy 核对，§4.7），见 O3LR-01。这一注不承重。

**注 6.3（$z\ne0$ 归结为 $z=0$）.**
- 由 O3B (5) 与 $\mathfrak W_n(P(0),Q(0))=1$，得 $\det\Phi^0_{n+1}=1/s_n$。
- 对 $2\times2$ 矩阵，$\|X^{-1}\|=\|\mathrm{adj}X\|/|\det X|=\|X\|/|\det X|$（元素和范数下 $\|\mathrm{adj}X\|=\|X\|$），所以 $\|(\Phi^0_{n+1})^{-1}\|\le Kn^{-3/4}\cdot2\sqrt\kappa n^{3/2}=Kn^{3/4}$。
- 由 O3B (1) 得 $c_{j+1}=(I+z(\Phi^0_{j+1})^{-1}\mathfrak n_j\Phi^0_j)c_j$，扰动为 $O(j^{3/4}\cdot j^{-3/2}\cdot j^{-3/4})=O(j^{-3/2})$，可和。
- 收敛到 $c_\infty$；无穷积可逆，所以 $u\mapsto c_\infty$ 是双射。
- 证明正确，完整回答了提示词的第一项。

### 3.8 §7：定理 7.1、引理 7.2、推论 7.3、引理 7.4、推论 7.5、注 7.6

**定理 7.1.**
- (a) 由 (K1) 部分，$\arg\lambda'=\theta+\mathrm{Arg}(1+x)$；常数 $c_0$ 吸收 $j_*$ 附近的有限修正。正确。
- (b) 对 $|x|\le\frac12$，$|\log(1+x)-x|\le|x|^2/(2(1-|x|))\le|x|^2$，所以 $|\mathrm{Arg}(1+x)-\mathrm{Im}\,x|\le2|x|^2$ 成立（偏宽）。再取有限的头部频率集 $F_\delta$，头部由引理 3.1 收敛，尾部 $\le2\delta(1+\log j)$，得 $|\vartheta_j|\le C_\delta+2\delta\log j$。正确。
- (c) 两个方向分别用 O3B D3(a) 与 D3(b)：
  - 若 $\vartheta$ 收敛，$\Theta$ 满足定义 5.3 的单调发散与增量趋零，由 D3(a) 它是渐近相位，系数为 $R_{-c}(\mathcal A,\mathcal B)[\Theta']$，其中 $c=\lim(\Theta'-\Theta)$；旋转方向复核无误。
  - 反之由 D3(b)，$\Theta'-\Theta$ 收敛。
  - 正确。
- (d) 由 (1)，$|T^\nu_j|\le5a_\nu(1+\log^+\frac1{jd})\le5a_\nu(1+\log^+\frac1d)$（$j\ge1$）。由 (C$_{\log}$) 与控制收敛，$\sum_\nu T^\nu_j\to0$。对固定的 $j$，$\sum_{k<j}x_k$ 关于 $\nu$ 绝对可和，可以交换求和次序。正确。

**引理 7.2.**
- (P1)–(P5) 分别由 O3CL 引理 3.2(b)(c)(d) 与 (2) 直接得到。
- 由 $\mathfrak M\ge\delta_0$，$\mathfrak M^{*a}\le\mathfrak M^{*b}$（$a\le b$）。
- 第 1 层：$|C_k|\le2a_\nu$，$\tilde w\ge1$。
- 第 2 层：$\Pi^{\rm a}$ 在 $2\Omega_k$ 处的系数带因子 $e^{i\Omega_k}-1$（O3CL 引理 5.1(b)），而 $|e^{2i\nu}-1|=|e^{i\nu}-1|\cdot2|\cos\frac\nu2|$，所以 $\mathcal P$ 的系数 $\le\frac K2a_\nu\tilde w(\nu)$。$e^{\rm str}$ 的有限个频率由 $d_e$ 控制。精确共振对 $2\nu\equiv2\nu'$（$\nu'=\nu-\pi$）分别用各自的 $\tilde w$，合并后由 (P1) 成立。
- 第 3–5 层：$E''=L_{j+1}EL_j^{-1}+\varepsilon^2(G'Y-Y_{j+1}\bar N)$，与 O3CL (D3⁺) 逐字一致。各因子的阶分别为 $L\preccurlyeq\mathfrak M$、$E\preccurlyeq\mathfrak M^{*2}$、$G'\preccurlyeq\mathfrak M^{*2}$、$Y\preccurlyeq\mathfrak M^{*2}$、$\bar N\preccurlyeq\delta_0$，合成为 $\mathfrak M^{*4}$。
- 「$K$ 只依赖 $\sigma$、$\lambda$、$\mathfrak M(\mathbb T)$ 与 $F_e$」略有不全，还依赖 $r$ 与所用符号的范数。稿件自己说「下文只用 $K<\infty$」，见 O3LR-11（可选）。
- 结论正确。

**推论 7.3.** 由 $1+\log^+(1/x)\le2\log(2+1/x)$ 与引理 7.2。正确。

**引理 7.4.**
- $\frac{q+ip}{\sqrt{p^2+q^2}}=e^{i\arctan\gamma}$，所以 $e^{2i\Omega_\gamma}=e^{8i\arctan\gamma}=((q+ip)/(q-ip))^4$。
- $m_l<0$ 时取 $(q-ip)^{4|m|}$；于是 $e^{i\omega}=\mathfrak a/\bar{\mathfrak a}$，$e^{i\omega}-1=2i\,\mathrm{Im}\,\mathfrak a/\bar{\mathfrak a}$。
- $|\mathrm{Im}\,\mathfrak a|\ge1$，$|\mathfrak a|=\prod(p^2+q^2)^{2|m|}$，即得 (10)。
- 复核人在 3000 个随机有理线表上用精确 Gauss 整数核对（§4.7），无一失败。正确。

**推论 7.5.**
- $\mathfrak M$ 的原子有三类，分类正确。
- 由 (10) 与 $p^2+q^2\le2H^2$，$\log(2+|e^{i\omega}-1|^{-1})\le K(1+\sum\log(2+H)+L_e)$。
- 对四元组求和，得 $K[\mathfrak M(\mathbb T)^4+4\mathfrak M(\mathbb T)^3\sum_k|C_k|w\log(2+H)]$。
- 线表有界时，(11) 与 $\sum|C_k|\log H$ 等价（$H\ge2$）。
- 正确。

**注 7.6（启发式，不承重）.**
- 公式 $(V_\infty^{-1}EV_\infty)_{11}=\frac12(e_{11}+e_{22})+\frac i2(e_{12}-e_{21})$ 正确（sympy）。
- $\mathcal P$ 项：第 689 行说 $e_{21}$ 中有 $-2\varepsilon^2\mathcal P$。精确值是 $-\varepsilon^2(\mathcal P_j+\mathcal P_{j+1})$，与 $e_{12}$ 中的同一项**精确相消**（sympy）。所以结论（相消）正确，但所写的式子只是近似。
- 系数：$-\varepsilon X^{\rm lin}$ 的 Fourier 系数为 $\frac{\sqrt\kappa}{2\sqrt2}C/j$，这一点正确；但对应的实序列是 $\frac{\sqrt{2\kappa}}{2}C\cos(\cdot)/j$。于是 $\mathrm{Im}\,x\approx-\frac{\sqrt{2\kappa}}4C\cos(\cdot)/j$，漂移为
$$-\frac{\sqrt{2\kappa}}4\,C\cos\varphi'\log\min(j,1/\Omega)=-\frac{\sqrt\kappa}{2\sqrt2}\,C\cos\varphi'\log\min(j,1/\Omega).$$
稿件第 694 行写 $-\frac{\sqrt\kappa}{4\sqrt2}$，差 2 倍。
- 复核人独立核对了这一系数（§4.6）：$\Omega=0$ 线的图卡相位的 $\log j$ 系数在四组参数上与 $-\frac{\sqrt{2\kappa}}4c_0$ 四至五位一致；近 0 线（$\Omega=10^{-5}$）的实测漂移是 $-0.224$／单位 $\log j$（预测 $-0.2256$，稿件值 $-0.113$），并在 $j\gtrsim1/(2\Omega)$ 后饱和。见 O3LR-02。
- 定性图景与例子 $\vartheta\asymp-(\log j)^{2/3}$ 不受影响。

### 3.9 §8：$(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$、推论 8.1、$\{2,3\}$ 读数、注 8.2

**定义与比较（第 702–710 行）.** 四点都正确：
- $(\mathrm S^{\infty,+})$ 蕴含弱形式（取 $\eta=\sup|e^{\rm sm}|$）；
- 加上 $e^{\rm sm}\to0$ 时蕴含 $(\mathrm S^\infty)$；
- 逐点 $O(m^{-1/2})$ 的余项同时满足两者，因为 $\sum m^{-3/2}<\infty$；但它不能放进 $t$，因为 $\sum m^{-1/2}\cdot m^{-1/2}=\infty$；
- O3B 推论 8.1 的 $(\mathrm S^0)$ 是特例。

两者一般互不蕴含。
- 例如在 $m\in[2^k,2^k+2^{0.9k})$ 上取值 $0.9$ 的块余项：它满足 (H3⁺)，但不趋于 0，又放不进 $t$（$\sum m^{-1/2}|e^{\rm sm}_m|=\infty$），也不是 $e^{\rm str}$。所以它满足 $(\mathrm S^{\infty,+})$ 而不满足 $(\mathrm S^\infty)$。
- 反过来，注 5.3 的 $\eta_m=1/\log m$ 型共振余项满足 $(\mathrm S^\infty)$ 而不满足 $(\mathrm S^{\infty,+})$。这里要注意：光滑的 $1/\log m$ 本身属于 $\mathcal S^0_3$，可以归入零频的 $e^{\rm str}$，不能作为这一方向的例子。

稿件没有声称两者有包含关系，表述准确。

**推论 8.1.**
- (a) 正确：由 O3U 引理 3.1′(b)，$a_m>0$、$b_n=0$，所以 (L∞) 成立。
- (b) 写「若只满足 $(\mathrm S^\infty_{\mathcal P,\sigma})$……则 O3CL 推论 7.1(a) 给出两链极限圆」，漏了门槛 $C_\pi^2<2\pi\lambda^2$。O3CL 推论 7.1(a) 需要这一门槛，O3B 推论 8.1(b) 也明写了它。见 O3LR-03。

**$\{2,3\}$ 读数.** 各前提的状态标注都准确：
- 频率律：`CONJ`，驱动项的频率律为 THM；
- 支撑：`NUM`；
- 振幅：假设；
- 余项：`NUM`；
- 余下一步：`OPEN`。

另有两点：
- 「没有 $\pi$ 线，(C) 等价于 $\sum|C_\gamma|\gamma<\infty$」由 O3CL 推论 6.2 得出，正确。
- 精确关系 $\Omega_2+\Omega_3=\pi$、$\Omega_{4/3}=\Omega_3-\Omega_2$ 在链变量中给出零频组合，复核人用精确整数核对（§4.7），所以它们进入 $\langle E''\rangle$，不进入漂移。正确。

**注 8.2.**
- 对 O3CL audit_two 行（O3CL 第 85 行）的转述准确。
- 更正正确：有界阶组合的 $e^{i\omega}$ 是 $\mathbb Q(i)$ 中的单位复数，(10) 给出多项式依赖于高的下界，所以 audit_two 的倒数权条件只需振幅的多项式矩。
- 与 O3F 引理 1.3 的区分准确：O3F 引理 1.3 处理的是 $\mathcal P$-单位 $\gamma$ 的 $|\log\gamma|$ 与 $\mathcal P$-整数的间隙，指数 $e(\gamma)$ 无界，确实需要 CLASSIC-BakerLinearForms。
- 附注（不构成发现）：对近 1 族本身，Baker 给出 $\log(1/|\Omega_\gamma|)\lesssim\log a$，比 Liouville 的 $\lesssim a$ 更好。所以若用 Baker，(11) 可以放宽。稿件说「不需要」是对其所陈述的充分条件而言，并无不妥。

### 3.10 §2 路线比较、对提示词的回答、Q 检验与 §10

**audit_three 的幂权.** 在原标架中作 HL，余项含 $\varepsilon_j[\bar N_j,Q_j]$。
$$\sum_jj^{-1/2}\min\Bigl\{\frac1{jd},1+\log^+\frac1{jd}\Bigr\}\asymp d^{-1/2}.$$
所以条件为 $\sum\|e^\nu\||e^{i\nu}-1|^{-1/2}<\infty$，与第 214、236 行一致。

**路线论断逐项核对.**
- audit_one、audit_two、audit_four 机制不同，属实。
- audit_two 蕴含 (C$_{\log}$)：因为 $1+\log^+(1/d)\le K/d$。
- audit_four 由引理 3.2 的驻相块实现：小频率 $\nu$ 的驻相点在 $j\approx(2\theta_\infty/\nu)^2$，耦合为 $\|e^\nu\|/j$，穿越贡献为 $O(\|e^\nu\|N^{-1/4})$。所以不需要平方加权条件。这与 O3CL 注 8.2 的一阶近 $\pi$ 机制（$C^2/\epsilon$）不同，第 821 行的区分正确。

**对 $\log^2$ 预期的回答.** 第 235–239 行给出四点：原标架需幂权；旋转标架而对角也作 HL 需 $\log^2$；audit_one 无需条件；平均相位只需一次对数权。四点均经复核人手推（§3.3 第 8 条与本节）。唯一的不准确是第 212、239 行把 (C$_{\log}$) 写成平均相位的「所需」条件。按定理 7.1(c)，准确的充要条件是 $\vartheta$ 收敛，(C$_{\log}$) 只是充分条件，其必要性未证。见 O3LR-05。

**Q 检验.** 四项都有。第 245 行「定理 C∞ 退化为 O3B 引理 3.4」不准：阿基米德链上 C∞ 的图卡是 $(I,\ I+\varepsilon\bar N+\langle E\rangle,\ V)$，O3B 引理 3.4 的是 $(I,\ \widetilde M_j(0),\ V)$。二者相差可和项，都是可容许图卡，相位只差收敛序列，但不是同一张图卡。见 O3LR-09。

**§10.** 缺替代路线库 §8 模板的四项：
- 原目标及精确量词；
- 本次记录选择继续的路线与依据；
- 本次记录实际完成的证明或反证及其文件位置；
- 原目标是否结清。

此外，被排除的 audit_three、audit_five、audit_six、audit_seven 没有在 §10 中说明理由（理由只在 §2）。O3CL §10 是完整的范例。见 O3LR-04。

## §4 证据

### 4.1 作者脚本复跑

- **复跑方式.** 把作者脚本复制为 `reviewer-scratch/author-rerun/route-c-o3-clbd-check.py`（sha256 与存档相同：`56bcd1cd195e5991c19e3405ab7ba8bdda6559da5073d2ad106a065a20a7a8d7`），以 `python3 -I` 原样运行，用时 430 s。
- **比对结果.** 输出 `rerun.out.txt` 去掉末行计时后为 `rerun.nolast.txt`（sha256 `d5349cf1…49f3`），存档输出去掉末行后同样为 `d5349cf1…49f3`，两者逐字节相同。末行计时分别为 430 s 与 438 s。
- **代码审读.** 脚本只写标准输出，不读写其它文件。
- **[M] 节标签有误.** 打印的标签 `E_j = (1/j) sum_n [[x_n, y_n],[conj y_n, conj x_n]] e^{i nu_n j} (pattern J conj(E) J = E is kept by using e^{i nu j} in both rows)` 与代码不符。代码第 127 行对**整个和**取共轭，所以第二行带 $e^{-i\nu j}$，满足 $J\bar{\mathfrak E}J=\mathfrak E$，计算本身正确。而照标签的写法（两行都用 $e^{i\nu j}$），$J$-对称会被破坏。见 O3LR-07(a)。

### 4.2 §9 表、注 3.3、§8 与 §0 的数字逐项对照

与复跑输出逐项比对，以下各项**一致**：
- [S1] $2.2\times10^{-12}$；[S2] $3.2\times10^{-15}$；[S3] 全部成立，差为 0。
- [T1] 比值在 $[0.648,1.386]$ 内。
- [T2] $\theta_\infty=0.5$ 时 3.29–4.34，$\theta_\infty=2$ 时 1.94–2.25；锐性 1.93–2.62 与 1.21–1.35。注 3.3 的「1.2 到 2.6」相符。
- [M]：
  - 变化 $2.4\times10^{-3}$；$j\ge10^5$ 后为 $4\times10^{-4}$，复核人计算为 $4.2\times10^{-4}$；
  - 停在 $0.9768+0.047i$；
  - $\arg\Gamma_j$ 从 $-0.119$ 到 $-0.150$。
- [C] C1–C8 表中每个区间、上界、斜率、$\rho$ 的端值与相对变化都与输出一致，包括 C6 的 $3.94\times10^{-3}\to3.9\times10^{-3}$ 与 C7 的 $0.1655\to0.166$。
- [C] 各例：Wronski 量守恒到 $1.8\times10^{-13}$；跨 $z$ 的相对变化 $\le1.9\times10^{-2}$（最大为 C7 $r=1$ 的 1.916%），增量递减。
- [D] 18590 个组合，366 个零频，$\min|\mathrm{Im}\,\mathfrak a|=24$，最小非零值 $6.5\times10^{-7}$。§8 第 742 行与此相同。

以下各项**不一致或不准确**（均见 O3LR-07）：
- (b) [M] 行写「$(\Phi^{-1}z)_1$ 的辐角随 $\arg\Gamma_j$ 从 $-0.119$ 漂到 $-0.150$」，但这两个数是 $\arg\Gamma_j$。$\arg(\Phi^{-1}z)_1$ 本身从 $-0.0730$ 变到 $-0.1016$，漂移 $-0.029$，与 $\arg\Gamma$ 的漂移 $-0.031$ 吻合。
- (c) [T2] 写「152 个 $\nu$（含 110 个驻相值）」。作者脚本实际是 151 个 $\nu$、109 个驻相值：`np.unique(geomspace(5,5e6,110).astype(int))` 把 $t=5$ 合并了一次（`indep/check_counts.py`）。
- (d) [T2] 锐性行与注 3.3 写 $\sum_{l=j}^{16j-1}$，脚本计算的是 `S[16j]-S[j-1]`，即 $\sum_{l=j}^{16j}$。多一项，数值上可忽略。
- (e) [D] 写「366 个精确零频（如 $\Omega_2+\Omega_3=\pi$ 型）」。其中 308 个只是多重集中 $+\gamma$ 与 $-\gamma$ 的平凡相消，真正的关系只有 58 个。

### 4.3 独立核验 (a)：引理 3.1、3.2（`indep/check_tails.py`、`check_tails_sharpness.py`）

与作者脚本不共享代码。

**参数.**
- $\theta_\infty\in\{0.3,1,3\}$；
- $\varrho_l\in\{-1.2/l,\ 0.8\sin(\log l)/l\}$；
- 四种 $c\in\mathcal S^{-1}_1$：$1/l$、$(2+\sin\log l)/l$、复系数 $e^{i\log l}(1+0.5\cos(0.3\log l))/l$、$1/(l\log(l+2))$，各按数值算出的 $\|c\|_{-1,1}$ 归一（分别为 1、3.414、1.851、0.910）；
- $\sigma=\pm1$；
- 每组 314 个 $\nu$：两种符号的驻相值 $\pm2\theta_t$（$t$ 取 3 到 $5\times10^5$ 的 115 个几何点），两种符号的对数网格，以及 $\pm\pi$ 附近与 0；
- $j\in\{2,10,10^2,10^3,10^4,10^5,3\times10^5\}$；$J\le10^6$。

**统计量.** $\sup_{\nu,\sigma,J}j^{1/4}|\sum_{l=j}^{J-1}c_lE_l|/\|c\|_{-1,1}$。

| $\theta_\infty$ | $\varrho=-1.2/l$：四种 $c$ 的最大值 | $\varrho=0.8\sin(\log l)/l$：四种 $c$ 的最大值 | 随 $j$ 的趋势 |
|---|---|---|---|
| 0.3 | 6.91、4.92、4.34、1.90 | 5.90、4.37、3.54、1.49 | 无增长（例如 $c=1/l$：5.32、6.91、6.14、5.78、5.80、5.82、5.81） |
| 1.0 | 3.95、2.87、3.27、1.99 | 3.17、2.52、1.79、1.28 | 无增长 |
| 3.0 | 1.97、1.65、1.67、1.25 | 1.79、1.43、1.28、1.04 | 无增长 |

- 大 $j$ 处的最坏 $\nu$ 总是驻相值（$\sigma=+1$、$\nu=-2\theta_t$，或 $\sigma=-1$、$\nu=+2\theta_t$），与注 3.3 一致。
- 常数随 $\theta_\infty$ 大致按 $\theta_\infty^{-1/2}$ 变化，这是驻相窗口宽度的标度；证明给出的 $15/\theta_\infty$ 是更粗的上界。
- 锐性（$\nu=2\theta_{4j}$，$\sigma=-1$，$c=1/l$，$j=10^2$ 到 $10^5$）：$\theta_\infty=0.3$ 时 5.87、4.13、3.55、3.05；$\theta_\infty=1$ 时 2.24、1.66、1.75、1.76；$\theta_\infty=3$ 时 1.10、0.96、1.05、1.01。驻相点恰在 $j$ 时，$\theta_\infty=1$ 给出 1.65、1.61、1.62、1.64。$j^{-1/4}$ 阶确实达到。
- 引理 3.1：上述四种 $c$、11 个 $\nu$（$10^{-5}$ 到 $\pi$）、8 个 $j$；$N_{\max}$ 之外的尾项用两项展开修正。$|T_j|/(\|c\|\min\{\cdot\})$ 的最大值为 1.227（$\le5$）。

### 4.4 独立核验 (b)：类内链，用不同的推进方式（`indep/check_chains.py b`）

**方法.**
- 直接推进三项递推 $A_{j-1}u_{j-1}+B_ju_j+A_ju_{j+1}=zu_j$，其中 $B_j=\rho^2m_j+c-a_{m_j}^2-a_{m_j-1}^2$。作者用的是一阶 $(x,y)$ 形式；我验证了 $Q_j=B_j+A_j+A_{j-1}$ 与作者的 $Q_j$ 一致。
- 解取 O2 引理 7.1 的多项式解 $P(0)$、$Q(0)$（$\mathfrak W\equiv1$），以及复点 $z_2=2+3i$ 处的 $P(z_2)$。作者用的是 $x_1=1,y_0=0$ 等初值与实点 $z=5$。
- 窗口为 $J=10^4,3\times10^4,10^5,2\times10^5,4.5\times10^5$，$j\le10^6$。
- 统计量：$G$；$M$ 的特征值 $\mu_\pm$ 的对数斜率；包络比；以及新的**平坦性检验**——取最后窗口的 $M$，解 $M_{QQ}\tau^2+2M_{PQ}\tau+M_{PP}=0$，令 $f=P+\tau Q$；若边界值存在，则 $j^{3/4}|f_j|\to$ 常数，于是 $\mathrm{osc}=(\max-\min)/\mathrm{mean}\to0$。

**两条链.**
- B1：$\sigma=0.8$，$\lambda=0.25$。$\pi$ 线 $C=0.25$、$\varphi=0.4$（$C_\pi=0.2303$，$k_\infty=0.8650$）；30 条在内点 1.0 累积的线；20 条近 0 线；有界的 $e^{\rm str}$ 线 $0.3\cos(2.2m+0.7)$；$e^{\rm sm}=0.5$ 的稀疏尖峰，位于 $m=\lfloor1.3^k\rfloor$，不趋于 0，但 (H3⁺) 成立。
- B2：$\sigma=2.5$，$\lambda=0.5$。40 条近 $\pi$ 线（$C_k/\epsilon_k$ 可和）；20 对精确共振对 $\Omega+\Omega'=\pi$；衰减噪声 $0.6\xi_mm^{-0.3}$，(H3⁺) 成立。

**结果.**
- 最后窗口的 $G$：B1 为 1.00030 与 0.99970（从 1.0018、0.9978 单调趋近 1）；B2 为 1.00000 与 1.00000。$w_*=2\sqrt{\kappa k_\infty}$ 得到确认。
- 最后两窗口 $M$ 的相对变化 $\le2.7\times10^{-3}$；$|\mu_\pm$ 的斜率$|\le1.1\times10^{-3}$；包络比在 $[0.999,1.006]$ 内。
- 平坦性：$\mathrm{osc}$ 从 $9\times10^{-3}$（B1）、$1.6\times10^{-2}$（B2）降到 $2.6$–$3.0\times10^{-3}$。
- 跨 $z$（复 $z_2$）：$\mathfrak W_n(P(0),P(z_2))$ 与 $\mathfrak W_n(Q(0),P(z_2))$ 收敛，每十倍 $n$ 增量约缩小为三分之一，与 $j^{-1/2}$ 速率相符。
- $\mathfrak W(P,Q)$ 守恒到 $10^{-10}$。三项递推的舍入误差比一阶形式大，属意料之中。

### 4.5 独立核验 (c)：对抗配置（`indep/check_chains.py c`）

| 配置 | 设计意图 | 结果 |
|---|---|---|
| c1 | 强相干近 0 族 $\Omega_k=e^{-k}$、$C_k=0.5k^{-1.2}$、同相（$k\le14$；$\sum|C|\log(1/\Omega)=4.94$，(C) 的和为 1.34） | $G\to1.00002$；$M$ 收敛；$\mathrm{osc}$ 从 $7.0\times10^{-3}$ 降到 $1.8\times10^{-3}$。漂移不影响相位无关的矩，与定理 C∞ 相符 |
| c2 | $\pi$ 线 $C=0.35$（$k_\infty=0.7834$）加 30 对近 $\pi$ 紧邻线（相对间距 $10^{-3}$），$\sigma=1$ | $G=1.00034$／$0.99965$，单调趋近 1；$M$ 收敛；$\mathrm{osc}$ 递减 |
| c3 | (H3⁺) 但 $\eta=3$：稀疏块 $[M_k,M_k(1+k^{-2}))$（$M_k=1000\cdot5^k$）上的共振余项；$c_*\eta=24\gg\frac14$，O3CL B‴(i) 不给极限圆 | $\mu_+$ 跨第 3、4 块分别乘以 1.375／1.370 与 1.204／1.197，共振启发式的预测为 $(1+k^{-2})^3=1.372$ 与 1.199。最后一块（$j\le332031$）之后的窗口中 $G=1.00000$，$\mathrm{osc}=6.8\times10^{-4}$，包络比 1.000。解保持 $O(j^{-3/4})$，踢的乘积收敛，与定理 C∞ 相符 |
| c5 | 60 条线从两侧向 $\pi/2$ 累积，近共振对使 $E''$ 出现 $2\times10^{-4}\cdot0.6^k$ 的近零组合频率 | $G=1.00000$；$M$ 收敛；$\mathrm{osc}$ 从 $1.2\times10^{-2}$ 降到 $2.3\times10^{-3}$ |

没有找到与定理 C∞ 的严格陈述相矛盾的数值。

### 4.6 独立核验 (d)：注 5.3 的共振机制与注 7.6 的系数（`indep/check_chains.py d`、`n76`）

阿基米德链加 $e^{\rm sm}_m=\eta_m(-1)^m\cos(\sqrt{2\kappa m}+\varphi)$。统计量是 $M$ 的两个特征值 $\mu_\pm$ 的斜率，取最后三个窗口拟合；启发式预测为 $\pm\eta$（即解的指数偏移 $\pm\eta/2$）。

| 变体 | $(\eta,\varphi,\sigma,\lambda)$ 或律 | 斜率（$r=0$；$r=1$） | 预测 |
|---|---|---|---|
| d1 | $(0.15,0,0.5,0.3)$ | $\pm0.150$；$\pm0.148$ | $\pm0.15$ |
| d2 | $(0.30,1.3,0.5,0.3)$ | $\pm0.301$；$\pm0.299$ | $\pm0.30$ |
| d3 | $(0.30,0.7,1.7,0.45)$ | $\pm0.298$；$\pm0.301$ | $\pm0.30$ |
| d4 | $(0.20,2.0,3.0,0.25)$ | $\pm0.192$；$\pm0.200$ | $\pm0.20$ |
| d5 | $\eta_m=0.6/\log m$（对 $\log\log1.5J$） | $\pm0.594$；$\pm0.537$ | $\pm0.6$（窗口内 $m\approx3J$，修正后约 $\pm0.57$） |
| d6 | $\eta_m=1.2/\log m$，$\sigma=1.2$，$\lambda=0.35$ | $\pm1.094$；$\pm1.111$ | 约 $\pm1.14$ |
| d7 对照 | $\kappa$ 失配 $\times1.3$，$\eta=0.3$ | $|\cdot|\le1.5\times10^{-3}$ | 0（无共振） |
| d8 对照 | 去掉 $(-1)^m$，$\eta=0.3$ | $|\cdot|\le2.1\times10^{-3}$ | 0 |
| d9 类内 | $\eta_m=1.5/\log^2m$（(H3⁺) 成立） | 0.010；0.006 | 与 $1.5/\log^2(3J)\approx0.009$ 同阶，$J\to\infty$ 时趋于 0 |

在 d1–d6 中，$G\in[0.9997,1.0049]$（最大值为 d3 $r=1$ 首窗口的 1.00483），$|\rho|$ 随窗口向 1 增大（例如 d2 $r=0$ 最后窗口为 0.998）。可见指数偏移 $\pm\eta/2$ 与 $\varphi$、$\sigma$、$\lambda$ 无关，对数律成立，而且机制确为共振：失配或去掉交错因子后效应消失。注 5.3 的量级推导没有明显错误。

**注 7.6 的系数.**
- (i) $\Omega=0$ 线 $a_m=\alpha_m+c_0\sqrt m$。此时 $\widetilde M_j(0)$ 是光滑符号，本身就是可容许图卡。用无相消的判别式 $4yw-(1-x-s)^2$ 计算 $\arg\lambda^+_j$，到 $j=10^7$，把相位差拟合为 $a+b\log j+cj^{-1/2}$。四组参数下的结果：

| $(\sigma,\lambda,c_0)$ | 拟合的 $b$ | $-\frac{\sqrt{2\kappa}}4c_0$ | 稿件 $-\frac{\sqrt\kappa}{4\sqrt2}c_0$ |
|---|---|---|---|
| $(0.5,0.3,0.3)$ | $-0.22560$ | $-0.22560$ | $-0.1128$ |
| $(0.5,0.3,-0.25)$ | $+0.18800$ | $+0.18800$ | $+0.0940$ |
| $(2,0.5,0.3)$ | $-0.37601$ | $-0.37599$ | $-0.1880$ |
| $(0.5,0.3,0.3\cos1)$ | $-0.12189$ | $-0.12189$ | $-0.0610$ |

- (ii) 近 0 线 $\Omega=10^{-5}$、$C=0.3$。取 $\arg(V_\infty^{-1}W_j)_1$ 与阿基米德链之差：在 $[10^3,10^4]$ 上每单位 $\log j$ 变化 $-0.2243$（预测 $-0.2256$，稿件值 $-0.1128$）；在 $[10^5,10^6]$ 上为 $+0.037$，即在 $j\gtrsim1/(2\Omega)$ 后饱和。

所以稿件的系数差 2 倍，定性图景（$\log\min(j,1/\Omega)$ 型累积后饱和）正确。见 O3LR-02。

### 4.7 独立核验 (e)：引理 7.4（精确整数）与代数恒等式（`indep/check_algebra.py`）

- **引理 7.4.** 取 3000 个随机有理线表（至多 5 条线，$p,q\le60$，$|m|\le3$），用精确 Gauss 整数与 60 位 mpmath 核对以下三式，失败 0 次：
  - $e^{i\omega}=\mathfrak a/\bar{\mathfrak a}$；
  - $|e^{i\omega}-1|=2|\mathrm{Im}\,\mathfrak a|/|\mathfrak a|$；
  - $e^{i\Omega_\gamma}=-((q+ip)/(q-ip))^2$。

  (10) 全部成立，最小比值为 336。精确关系 $\Omega_2+\Omega_3=\pi$（链频率为 $2\pi$）与 $\Omega_{4/3}-\Omega_3+\Omega_2=0$ 给出 $\mathrm{Im}\,\mathfrak a=0$。
- **sympy 符号核对.**
  - 注 6.2 的 $\det G=w_*^2\det[p|q]=w_*$，稿件为 $w_*\det[\cdot]=1$；
  - $V_\infty^{-1}\mathrm{diag}(1,-1)V_\infty=J$；
  - $(V_\infty^{-1}EV_\infty)_{11}$ 的公式；
  - $(G'Y-Y_{j+1}\bar N)_{12}$ 与 $(2,1)$ 元中 $\mathcal P$ 的线性部分都是 $-(\mathcal P_j+\mathcal P_{j+1})$，差为 0；
  - 引理 4.1 的恒等式 (6) 与回到原坐标的恒等式，对一般 $2\times2$ 矩阵差为零。

### 4.8 复核人文件清单（`/home/user/work/o3g-review/reviewer-scratch/`）

所有脚本都以 `python3 -I <脚本> [参数]` 在草稿区运行；`check_tails.py` 的参数为 `L31`、`0.3`、`1.0`、`3.0`，`check_chains.py` 的参数为 `b`、`c`、`d`、`n76`。本报告自身的 sha256 见最终回复。

| 文件 | sha256 | 说明 |
|---|---|---|
| `author-rerun/route-c-o3-clbd-check.py` | `56bcd1cd195e5991c19e3405ab7ba8bdda6559da5073d2ad106a065a20a7a8d7` | 作者脚本的副本（与存档相同） |
| `author-rerun/rerun.out.txt` | `34edfdb05549fc750d46635afa7941a2f2b28941ff340dd1e5ccc69bc52dc893` | 复跑输出（末行 430 s） |
| `author-rerun/rerun.nolast.txt` | `d5349cf16cf94bf8c65179bb16972ad03e10e142ada1ad1637618f90d63649f3` | 复跑输出去掉末行 |
| `author-rerun/orig.nolast.txt` | `d5349cf16cf94bf8c65179bb16972ad03e10e142ada1ad1637618f90d63649f3` | 存档输出去掉末行（与上行相同） |
| `author-rerun/rerun.err.txt` | `19eaf43821a7660ec323a87c8457bf74823beb296c39f5e01aa8a683aa50f061` | 标准错误与退出码（`exit=0`） |
| `indep/check_inputs.py` | `8c75a70cd302f8c1d7f6cbf680342c335bfc32cb2c2c6dd57e74743984c25688` | 输入逐字比对：17 条记录、91-SOURCES、04-ROUTE-C、zip 与解包 |
| `indep/check_inputs.out.txt` | `1d6f0f27a3d4deb8f16c445dd5fecd4b7bea6e78c13fafe7e962be5c06dff1f8` | 其输出 |
| `indep/check_algebra.py` | `d65fbb928a94305eb0e918226a03235563084b64237881e1254b1040a273d490` | sympy 符号核对与引理 7.4 的精确整数核对 |
| `indep/check_algebra.out.txt` | `ce63e6b9a4eabb4213060652b0a3b468d9c7972ff4fc17df91df038818ab9192` | 其输出 |
| `indep/check_tails.py` | `c7264d41eb8ad1bdff83d1b95bf090d6fe33481b0ee9d3fdbaf3db03876c8432` | 引理 3.1、3.2 的数值核验 |
| `indep/check_tails_L31.out.txt` | `c1d32ef25c93f7afb0dee915dfddfc493de5abbf4d66a79f9f9f19677b402bb0` | 引理 3.1 |
| `indep/check_tails_th0.3.out.txt` | `d99645752f8b7c083b8ed4d581367a8139c54f3fa2b051d78d85413554c5e99b` | 引理 3.2，$\theta_\infty=0.3$（末尾锐性小节因 $16j>N_{\max}$ 越界中止，主扫描完整） |
| `indep/check_tails_th1.0.out.txt` | `cbb38f3a5de9a17c3351d23b02c445b51cae40722953fd69b928c0da4f304c9b` | 引理 3.2，$\theta_\infty=1$（同上） |
| `indep/check_tails_th3.0.out.txt` | `cb725fe7c0d6a47bed1d09cbac4ce802bcfe7e1b111af1bec849584e5e5491f2` | 引理 3.2，$\theta_\infty=3$（同上） |
| `indep/check_tails_sharpness.py` | `4ae203bb7cd3109521e867ab6a4ef76acec01fbe7cc46cced12e40cd762dd6da` | 锐性补算（$N_{\max}=2\times10^6$） |
| `indep/check_tails_sharpness.out.txt` | `2e88aa3587810a947f9728d4306787fd9661a94706bf4214bc1ac7c349063fad` | 其输出 |
| `indep/check_counts.py` | `185363aa65d0105fc013dc62fd2eb4fbef1ee85fedb2c0e33674d5a9cb6eb008` | [T2] 的 $\nu$ 计数与 [D] 零频分类 |
| `indep/check_counts.out.txt` | `e6b6a07cfd4f60d7234e2529fb669b54256db5f133d87aeb5dff433c037c8383` | 其输出 |
| `indep/check_chains.py` | `fd6278b3aa42c78f1860709888cc4f844cb0d35b483e59edee3a5aa27cb7edaa` | 链的独立核验：b、c、d、n76 四组 |
| `indep/check_chains_b.out.txt` | `95a3ba311baeb8ed9d172b5e67a74684412f9e4eb6a8a102ce60c6bf293b80d8` | (b) 类内链 |
| `indep/check_chains_c.out.txt` | `5798935b63bec2283a6147d48c30623e57d774cfaa436d94f7464dedd46f715e` | (c) 对抗配置 |
| `indep/check_chains_d.out.txt` | `39319ee5318d3b0c9599f27b2db8c1fa925b9bb6949657d18be5777b4a7318c7` | (d) 注 5.3 的共振机制 |
| `indep/check_chains_n76.out.txt` | `422e3cca67c927dccd8f098b4c44564938f39863b60027c8d2ec74a2140a43d5` | 注 7.6 的系数 |

## §5 逐条发现

分级：BLOCKER 指结论不成立或证明有不可修补的缺口；MAJOR 指证明缺少实质步骤或承重输入不当，但可修补；MINOR 指表述、常数、引用、转述等方面的不准确，不影响结论；「可选」是建议。本次 **BLOCKER 0、MAJOR 0**。

### O3LR-01（MINOR）注 6.2 中 $\det G$ 的公式错误

- **位置.** 第 570 行。
- **问题.** 稿件写 $\det G=w_*\det[(\mathcal A,\mathcal B)(P(0))\,|\,(\mathcal A,\mathcal B)(Q(0))]$。由 $[u,v]=w_*\det[a_u|a_v]$，$G=w_*\begin{pmatrix}q_2&-q_1\\-p_2&p_1\end{pmatrix}$，所以 $\det G=w_*^2\det[p|q]$。由 $[P(0),Q(0)]=1$，即 $w_*\det[p|q]=1$，得 $\det G=w_*$；而稿件的式子给出 1。辛型比较 $\omega_F=\det G\cdot\omega$ 与 $\omega_F=[\cdot,\cdot]=w_*\omega$ 给出同一结论（sympy，§4.7）。
- **为何是问题.** 这是数学式子的错误。该注虽不承重，但它给出的是标架图卡与 Levinson 图卡之间的换算，后续文件可能直接引用。
- **建议的最小修改.** 改为「$\det G=w_*^2\det[\cdots]=w_*$（因 $[P(0),Q(0)]=1$）」。

### O3LR-02（MINOR）注 7.6 的漂移系数差 2 倍；$(2,1)$ 元的转述是近似

- **位置.** 第 689 行（「$e_{21}$ 中有 $-2\varepsilon^2\mathcal P$」）、第 693–694 行。
- **问题.**
  1. $-\varepsilon X^{\rm lin}$ 的 Fourier 系数为 $\frac{\sqrt\kappa}{2\sqrt2}C/j$，这一点正确；但对应的实序列为 $\frac{\sqrt{2\kappa}}2C\cos(\cdot)/j$。所以 $\vartheta$ 中的贡献是 $-\frac{\sqrt{2\kappa}}4C\cos\varphi'\log\min(j,1/\Omega)=-\frac{\sqrt\kappa}{2\sqrt2}C\cos\varphi'\log\min(\cdot)$，稿件写的是 $-\frac{\sqrt\kappa}{4\sqrt2}$。复核人的两种独立数值都确认了 2 倍的值（§4.6）：$\Omega=0$ 线图卡相位的 $\log j$ 系数，四组参数四至五位一致；$\Omega=10^{-5}$ 线的实测漂移 $-0.224$。
  2. $(G'Y-Y_{j+1}\bar N)_{21}$ 中 $\mathcal P$ 的线性部分精确为 $-(\mathcal P_j+\mathcal P_{j+1})$，与 $e_{12}$ 的同一项精确相消；稿件写成 $-2\varepsilon^2\mathcal P$，只是近似。
- **为何是问题.** 数值与文字不一致。该注本身声明「没有核实……系数」，不承重；但系数会被下一项研究「判定漂移能否发散」直接使用。
- **建议的最小修改.** 改为 $-\frac{\sqrt\kappa}{2\sqrt2}C\cos\varphi'\log\min(j,1/\Omega)$，并把 $e_{21}$ 的项写为 $-\varepsilon^2(\mathcal P_j+\mathcal P_{j+1})$。可注明 $\Omega=0$ 时该系数可由 $\widetilde M_j(0)$ 的特征相位严格算出：$\theta_j$ 的 $j^{-1}$ 项为 $-\frac{\sqrt{2\kappa}}4c_0$。

### O3LR-03（MINOR）推论 8.1(b) 漏写门槛 $C_\pi^2<2\pi\lambda^2$

- **位置.** 第 720 行。
- **问题.** (b) 写「若只满足 $(\mathrm S^\infty_{\mathcal P,\sigma})$……则 O3CL 推论 7.1(a) 给出两链极限圆」。O3CL 推论 7.1(a) 的前提含 $C_\pi^2<2\pi\lambda^2$；O3B 推论 8.1(b) 明写「若只满足 $(\mathrm S_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$」。
- **为何是问题.** 量词缺失；按字面，$C_\pi^2>2\pi\lambda^2$ 时 (b) 不成立，此时两链是极限点。
- **建议的最小修改.** 在「$(\mathrm S^\infty_{\mathcal P,\sigma})$」后补「且 $C_\pi^2<2\pi\lambda^2$」。

### O3LR-04（MINOR）§10 不完全符合替代路线库 §8 模板

- **位置.** 第 792–832 行。
- **问题.** 缺模板的四项：「原目标及精确量词」「本次记录选择继续的路线与依据」「本次记录实际完成的证明或反证及其文件位置」「原目标是否结清」。另外，被排除的 audit_three、audit_five、audit_six、audit_seven 没有在 §10 中说明理由，理由只写在 §2。O3CL §10 是完整的范例。
- **为何是问题.** 提示词与共同执行规则要求按模板记录。
- **建议的最小修改.** 补四行：
  - 原目标：O3 的边界型与延拓数据；本子命题为 (L∞) 类的 Levinson 边界数据。
  - 选择 audit_one 的依据：无需频率条件。
  - 完成内容：§3–§8。
  - 结清情况：否，O3 保持 `partially_proved`，正式 audit_twenty_seven 为 `OPEN`。

  并用一行列出 audit_three、audit_five、audit_six、audit_seven 的排除理由。

### O3LR-05（MINOR）把 (C$_{\log}$) 写成平均相位的「所需」条件

- **位置.** 第 212 行（audit_one 行「只用平均相位需要 (C$_{\log}$)」）、第 239 行（「只有『平均相位就是渐近相位』需要条件，而且是一次对数权的 (C$_{\log}$)」）。
- **问题.** 定理 7.1(c) 给出准确的充要条件：$\vartheta$ 收敛。(d) 只证明 (C$_{\log}$) 是**充分**条件；它的必要性未证，注 7.6 也只有启发式。在线之间相位相消时，(C$_{\log}$) 不成立而 $\vartheta$ 仍可能收敛。
- **为何是问题.** 提示词要求「所需条件的准确形式」「须准确推出或否定」。现在的措辞把充分条件说成了所需条件。
- **建议的最小修改.** 改为「平均相位是渐近相位当且仅当 $\vartheta$ 收敛（定理 7.1(c)）；一次对数权的 (C$_{\log}$) 是充分条件（7.1(d)）。任何对数权条件的必要性都未证（注 7.6 的启发式提示它在同号相位下大致是必要的）」。

### O3LR-06（MINOR）数值观察与启发式被写成结论

- **位置.**
  - 第 250 行（Q-CONTROL）与第 784 行（§9 C6）：「说明 (H3⁺) 对独立噪声不是必要的」；
  - 第 541 行：「Gram 行列式被它钉住」「若一切解有公共的模因子 $\zeta_j$……迫使 $\zeta_n^2$ 收敛」；
  - 第 810 行（§10）：「注 5.3 已说明『带共同缓变因子』型的弱渐近被 Wronski 守恒排除」；
  - 第 543 行末句：「共振例子表明……不能指望」。
- **问题.**
  1. C6 是 $j\le10^6$ 内的一个样本实现，只能「提示」独立噪声下 (H3⁺) 可能不必要。严格论证需要随机级数（几乎必然收敛）的论证，稿件没有给出。
  2. 「公共模因子」论证只有在 $W$ 向量（含差分）层面的渐近下才能计算 Wronski 量，所以是启发式。第 541 行在启发式注内，问题不大；但第 810 行在 §10 中去掉了限定，把它当作已确立的事实。
- **为何是问题.** 共同规则要求数值与启发式不得冒充一般结论。
- **建议的最小修改.**
  - 第 250、784 行的「说明」改为「提示（`NUM`，单一实现）」；
  - 第 810 行改为「注 5.3 的启发式论证提示……（未证；需 $W$ 向量层面的渐近）」；
  - 第 543 行末句加「（启发式）」。

### O3LR-07（MINOR）证据的标签与 §9 表述的若干不准确

- **位置.** 作者脚本第 105 行与输出第 13 行（[M] 标签）；第 776、777、778、788 行；第 337 行。
- **问题.**
  - (a) [M] 标签声称 $\mathfrak E_j=\frac1j\sum_n\begin{pmatrix}x_n&y_n\\\bar y_n&\bar x_n\end{pmatrix}e^{i\nu_nj}$，而且「两行都用 $e^{i\nu j}$ 以保持 $J\bar EJ=E$」。照此写法 $J$-对称恰被破坏。代码实际对整个和取共轭（第二行带 $e^{-i\nu j}$），是正确的；只有标签错了。
  - (b) [M] 行的 $-0.119\to-0.150$ 是 $\arg\Gamma_j$；$\arg(\Phi^{-1}z)_1$ 本身是 $-0.073\to-0.102$。
  - (c) [T2] 写「152 个 $\nu$（含 110 个驻相值）」，实际为 151 与 109。
  - (d) [T2] 锐性与注 3.3 写 $\sum_{l=j}^{16j-1}$，脚本算的是 $\sum_{l=j}^{16j}$，数值上可忽略。
  - (e) [D] 的「366 个精确零频（如 $\Omega_2+\Omega_3=\pi$ 型）」中有 308 个是 $\pm\gamma$ 的平凡相消，真正的关系只有 58 个。
- **为何是问题.** 数值、标签与文字不一致。不影响任何结论。
- **建议的最小修改.**
  - 改脚本标签，或把旧版另存（同 O3CL 的 `.frozen` 惯例）；
  - [M] 行写明两个辐角各自的数值；
  - [T2] 改为 151／109，求和上限改为 $16j$（或改脚本）；
  - [D] 写「366 个（其中 58 个为非平凡关系，如 $\Omega_2+\Omega_3=\pi$）」。

### O3LR-08（MINOR）输入表两处 ref 不准

- **位置.** 第 189 行（C-ARCH-JACOBI）与第 192 行（A-JACOBI-RESONANCE）。
- **问题.** C-ARCH-JACOBI 的索引 ref 为 `route-c/legacy/attempts/variation/weight-variation.md §6；route-c/legacy/attempts/variation/classical-inputs.md §2`，稿件写「04-ROUTE-C §C.2」。A-JACOBI-RESONANCE 的索引 ref 为 `route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 4.2; numerics -1b`，稿件写「single-prime-resonance.md 等」。O3B、O3CL 的输入表对这两条都按索引写。
- **为何是问题.** 引用不准确。两者都不直接承重，前者经已审文件承重。
- **建议的最小修改.** 按索引 ref 改写这两格。

### O3LR-09（MINOR）两处措辞不准

- **位置.** 第 245 行、第 521 行。
- **问题.**
  - (a) 「定理 C∞ 退化为 O3B 引理 3.4」：阿基米德链上 C∞ 的图卡是 $(I,\ I+\varepsilon\bar N+\langle E\rangle,\ V)$，O3B 引理 3.4 的图卡是 $(I,\ \widetilde M_j(0),\ V)$。二者相差可和项，相位只差收敛序列，但不是同一张图卡。
  - (b) 「(H3′) 中 $\eta$ 是 $\sup_m|e^{\rm sm}_m|$」：(H3′) 只要求 $\sup\le\eta$。
- **为何是问题.** 表述不准确，不影响结论。
- **建议的最小修改.**
  - (a) 改为「定理 C∞ 给出一张与 O3B 引理 3.4（及 O3B 定理 C(a)）的图卡相差可和项的图卡，相位只差收敛序列」；
  - (b) 改为「可取 $\eta=\sup_m|e^{\rm sm}_m|$」。

### O3LR-10（可选）引理 3.2 第 1 步 $I=\varnothing$ 时的单调性一句

- **位置.** 第 307–310 行。
- **问题.** $I=\varnothing$ 时，「以 $\rho$ 的极小点为界」「每走一步 $\rho$ 至少增加 $\delta_-$」在 $\phi_l-2\pi n_0$ 变号的那一步可能不成立。证明仍然正确，因为由 (3)，$\theta_\infty\le\frac{5\pi}{32}N^{1/2}$，从而 $\delta_+<2\eta$；所以 $I=\varnothing$ 时块内不变号，$\rho$ 单调（§3.2）。
- **建议.** 补一句：「由 (3)，$\theta_N\ge\frac{2\theta_\infty}5N^{-1/2}$，故 $\delta_+<2\eta$；$I=\varnothing$ 时 $\rho$ 在块内单调」。也可以改为「以 $\phi_l-2\pi n_0$ 的变号处为界」。

### O3LR-11（可选）把结论的真实强度与常数依赖写全

- **位置.** 第 71、519 行；第 360 行；第 630 行。
- **建议.**
  - 定理 C∞(c) 在 (H3⁺) 下同时去掉了 O3CL B‴(i) 中的 $\tau$ **与** $c_*\eta$，并且不要求 $c_*\eta<\frac14$。所以 (L∞) 包含 O3CL 判据不覆盖的大 $\eta$ 链（复核人 [c3] 中 $\eta=3$）。宜明写这一点，并在 §0 的范围说明中点出。
  - 引理 4.1 的 $K$ 还依赖 $\|\lambda\|_{0,1}$ 与下界 $|\lambda|\ge\frac12$；引理 7.2 的 $K$ 还依赖 $r$ 与所用符号的范数。

### O3LR-12（可选）注 5.3 中啁啾项的消去须把引理 3.2 中的 $\theta$ 换为 $2\theta$

- **位置.** 第 534 行。
- **建议.** 第二项的相位约为 $4\Theta_j$，不在引理 3.2 所写的 $\pm2\Theta$ 形式内。补一句「对 $2\theta$（即 $2\theta_\infty$）应用引理 3.2」即可，系数的类属须另核 $4(\sqrt{\kappa j}-\Theta_j)$ 的差分为 $O(j^{-3/2})$。

## §6 结论与对后续的建议（只作建议，不改稿）

1. **结论.** 冻结稿（sha256 `9b707f9f…b0`）**PASS**：BLOCKER 0／MAJOR 0／MINOR 9／可选 3。
   - 引理 3.1、3.2、4.1、5.1、定理 C∞、推论 6.1、注 6.3、定理 7.1、引理 7.2、推论 7.3、引理 7.4、推论 7.5、推论 8.1(a) 的证明都成立。
   - 核心新意确实不需要任何小除数下界或频率条件：对角振荡精确积出，离对角部分靠啁啾尾和的 $j^{-1/4}$ 一致界作一步 Harris–Lutz 变换。
   - (H3⁺) 下 $\eta$ 不必小。
   - 结论 PASS 仅针对这一哈希的冻结稿。
2. **处置建议.**
   - O3LR-01、-02、-03 是数学式子或量词层面的修正，宜优先处理。
   - O3LR-04 与 O3LR-05 涉及提示词合规与对「所需条件」的准确回答。
   - O3LR-06–O3LR-09 为措辞、证据标签与 ref。
   - 这些修改都不触及承重证明。若处置只限于此，按惯例仍应做一次增量复核，以核对 O3LR-01、-02、-03 的改法；若同时把 O3LR-11 的「不要求 $c_*\eta<\frac14$」写入 §0 或定理陈述，该处属于范围陈述的实质变更，增量复核应专门核对。
3. **对后续的建议（不构成发现）.**
   - **漂移的发散性（断点 1）.** 现在有了严格可算的起点：$\Omega=0$ 线的相位系数 $-\frac{\sqrt{2\kappa}}4c_0$（§4.6）。可沿 O3LR-02 的修正系数，构造 $\sum|C_k|\log(1/\Omega_k)=\infty$ 且相位同号的例子；严格化时可仿 §4.6 的做法，用光滑的 $\Omega=0$ 截断图卡逐段比较。
   - **不可和余项（断点 2）.** 注 5.3 的机制在复核人的 [d] 组中非常稳健，这些数据可作为把它做成严格命题时的对照。严格化需要两步：一是阿基米德链图卡相位收敛到 $\sqrt{\kappa j}$ 的速率（复核人核到为 $O(j^{-1/2})$ 级，见 §3.6 第 5 条），二是共振二分（dichotomy）的离散 Levinson 论证。
   - **(H3⁺) 的必要性.** 对独立噪声，可以试证一个「几乎必然」版本（随机级数的 Kolmogorov 型收敛），以替代 O3LR-06 中的数值措辞；它不需要新的语料输入。
