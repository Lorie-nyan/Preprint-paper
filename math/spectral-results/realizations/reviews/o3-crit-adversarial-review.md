# O3-CRITICAL-CASE 冻结稿：完整独立对抗复核报告

复核人：独立对抗复核（单一任务，专属只读工作区）。复核日期：2026-10-10。正式基线 audit_twenty_seven。

## §0 被审对象、哈希、复核方式与操作边界

**被审对象.** 本地子命题 O3-CRITICAL-CASE（Route C 计划 O3 的第八个子命题，候选 (d)）的冻结稿 `/home/user/work/o3h-review/full-review/proof.md`（486 行）。下文「第 n 行」都指这份冻结稿的行号。

稿件声称（严格；本地新证或自证）：
- 引理 3.1：O3U 引理 5.1 的锥推广到间隙 $\omega_j\ge c_0j^{-\theta}$ 与扰动 $\upsilon j^{-\theta}+\upsilon'j^{-1}+\varsigma_j$；
- 定理 4.1：抽象临界平均系统（Jordan 剪切；(i) 等模 Levinson，(ii)(ii′) 锥）；
- 引理 5.1、5.2，命题 5.3：$\mu_1$、$k_1$、$\mathsf D_{21}$、$\mathsf D_{12}$、迹；注 5.4（规范不变性）；
- 定理 5.5：有效判别量 $\Delta^{(r)}$ 决定链 $r$ 的类型，(i) 极限圆链的边界数据，(ii) 极限点与 (R$_\eta$) 门槛，(iv) 亏指数表；
- 推论 5.6、5.7；推论 6.1；定理 7.1；推论 8.1（`THM-COND`）及 $\{2,3\}$ 的读法。

标为启发式、`NUM` 或比较、不承重的：注 5.8、5.9、6.2、7.2，§2 audit_four，§9 全部数值。

**哈希（实测）.**

| 文件 | sha256（实测） | 期望 | 结论 |
|---|---|---|---|
| `proof.md` | `20d34632f260fd5c979f65c2e5f69b75e353f2f6e44089024b1d7d3516a9af2d` | 同左 | 一致 |
| `library/proofs/route-c-o3-critical-case.md` | 同上 | — | 与 `proof.md` 逐字节相同（`cmp`） |
| `library/evidence/route-c-o3-crit-audited-draft.md` | 同上 | — | 与 `proof.md` 逐字节相同（`cmp`） |
| `library/evidence/route-c-o3-crit-check.py` | `2b8c2d61dfd243f9139612ad411448ecf6bdf65e9e20e9c1313e7748eb1422bd` | 同左 | 一致 |
| `library/evidence/route-c-o3-crit-check.out.txt` | `c88936a6eef6dfe14606e8a37dbaa7ce9bf99fc709596eb5344a146d1db8caaa` | 同左 | 一致 |
| `library/evidence/route-c-o3-crit-input-excerpts.json` | `e60910b8bfcc4ac4d4c61313acce9150a258c17ed1a5e55cdadb468dd072a84a` | 同左 | 一致 |
| `library/evidence/route-c-o3-crit-prior-artifacts.json` | `6e11a47f6f91ca2fca3299b23a053b6424f70ec559dfe9d2572ba8db9d0b824a` | 同左 | 一致（492 个条目） |
| `library/evidence/route-c-o3-crit-prior-metadata.json` | `dd5b3bd139dc35380822fc63eb89ac72b94702286c09c533bb016ba24b92b19d` | 同左 | 一致 |
| `NCG-RH-audit_twenty_seven.zip` | `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e` | 同左 | 一致 |
| `input-corpus/90-INDEX.jsonl` | `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5` | excerpts 的 `index_sha256` | 一致 |

其它核对：
- `input-corpus/` 与 zip 逐文件比对（zip 内前缀 `NCG-RH/`）：2469 个文件，缺失 0、不同 0、多余 0。
- prior-artifacts JSON 的 492 个轮初哈希与 `library/` 副本逐一比对：一致 492，不同 0，缺失 0。`library/` 中不在快照里的恰是本次记录新增的 7 个文件（证明文件、冻结副本与证据 5 件）。
- prior-metadata JSON 中 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` 的 base64 原件解码后哈希自洽，并与 `library/` 中现行文件逐字节相同（本次记录尚未更新台账，符合「复核与处置之后再写 §11 与台账」）。
- 被复用的 O3U、O3CL、O3B、O3LB、O2 五个证明文件的状态行均为「完整独立对抗复核 PASS、增量复核 PASS、均已处置」。

**复核方式.**
1. 通读冻结稿全文；逐处对照 `library/proofs/` 中被引用的条目：
   - O3U：§1.1、(2)(4)(16)、引理 3.1′、3.2、定理 A″ 及其 (i)(ii) 的证明、引理 5.1 及其证明、(19)–(21)、引理 6.1′–6.3′ 及其证明 (i)–(v)、(24)、§6.4 的 (25)(26) 与 (i)(ii) 的证明；
   - O3CL：定义 3.1、引理 3.2、3.3、定理 A‴ 及其证明第 1–6 步与 (ii)、注 4.1、§5.1–§5.5（(9)–(15)、引理 5.1–5.3、(D1)–(D3⁺) 的验证）；
   - O3B：(1)、定义 3.1、引理 3.2、定理 C 及其证明 (a)(b)(c)、注 3.3、命题 D1、定理 D2、注 5.2、定义 5.3、命题 D3、§8.2；
   - O3LB：(L∞)、(H3⁺)、引理 5.1 及其证明、定理 7.1、引理 7.2、推论 7.3、注 7.6；
   - O2：§4、(21)(22)、定理 A 证明第 2–6 步、引理 6.3 及其证明 (i)–(v)、(31)–(33)、引理 7.1、推论 7.1′、命题 7.2。
2. 对全部承重引理与定理逐行手推，关键步骤写入 §3。特别追查了任务说明点名的三处：非临界假设是否被暗用；$\sum_jj^{1/4}\|\widehat R_j\|<\infty$ 的逐项来源；O3B 的复用。
3. 用独立脚本逐字比对输入记录（§2）。
4. 把作者脚本复制到草稿区，以 `python3 -I` 原样复跑，与存档输出逐字节比对；逐项核对 §9 表、§0 与正文中的数。另写六个与作者脚本不共享代码的独立核验脚本，覆盖任务说明 (a)–(d) 各项（§4）。

**操作边界（遵守情况）.**
- 只读工作区 `/home/user/work/o3h-review/full-review/` 未写入任何文件。
- 一切脚本与输出只写在 `/home/user/work/o3h-review/reviewer-scratch/`（作者脚本的副本在 `author-rerun/`，复核人脚本在 `checks/`）。如实说明一处例外：复核中途曾把一个修补本报告文字用的 9 行脚本写到会话临时目录（`/tmp/claude-0/…/scratchpad/fix1.py`），运行后立即删除；它不读写工作区，也不进入证据。作者脚本复跑时，后台任务的终端输出由运行环境写在 `/tmp/claude-0/…/tasks/`，不是复核人写的文件。
- 未写 `/home/user/RH`；未做 git 操作，未联网，未运行 session_open.py，未分配 rev，未改正式语料。
- Python 一律以 `python3 -I` 运行（Python 3.13.16，numpy 2.5.3，sympy 1.14.0，mpmath 1.3.0；无 scipy）。
- 本报告不引用任何未经直读的文献。

## §1 总体结论

**PASS**：BLOCKER 0／MAJOR 0／MINOR 6／可选 3（O3KR-01–O3KR-06 为 MINOR，O3KR-07–O3KR-09 为可选）。

- 全部严格结论（引理 3.1、定理 4.1、引理 5.1、5.2、命题 5.3、定理 5.5、推论 5.6、5.7、6.1、定理 7.1）经逐行手推成立；推论 8.1 作为条件式成立，但其前提须补上定理 5.5(i) 的附加条件（O3KR-01）。
- 非临界假设没有被暗用；$j^{1/4}$ 加权可和性逐项成立；O3B 的复用正确。
- 输入摘录与 audit_twenty_seven 语料逐字一致；状态与承重标注准确，没有 `NUM`／`CONJ`／`OPEN`／`THM-COND` 记录被当作承重前提；未入单的经典结果都在文件内自证或经已审本地文件承载。
- 作者脚本复跑与存档逐字节一致（除计时行）；§9 表与输出逐项一致。
- 复核人六个独立脚本（与作者脚本不共享代码）确认了命题 5.3 的全部系数、定理 5.5 的判据、振幅与 Wronski 常数、定理 7.1 的 $\log n$ 系数，并在对抗配置上没有找到反例。
- 稿件对提示词预期的更正（两链可以类型不同）准确。

## §2 哈希与输入核对

### 2.1 输入摘录与正式语料逐字比对

脚本 `checks/excerpts_compare.py`（输出 `checks/excerpts_compare.out.txt`）把 excerpts JSON 与 `input-corpus/` 原文逐字比对：

| 对象 | 结果 |
|---|---|
| 15 条记录（C-ARCH-JACOBI、S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、CCM24-T1-S4、A-JACOBI-RESONANCE、A-CLOSURE-DEFECT、A-RESONANCE-FREQ-ARITH、A-FREQ-IS-GUDERMANN、A-RESONANCE-SPECTRUM、UNVER-RESONANCE-LAST-STEP、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK、A-PR-ARCHIMEDEAN-WKB、UNVER-C-PROLATE-REALIZATION） | 每条在 `records/audit_thirty/records.jsonl` 中恰出现一次，JSON 对象与摘录完全相等（含全部字段）；`missing_records` 为空 |
| 91-SOURCES 的 `CLASSIC-JacobiDeficiency` 行 | 摘录声称在第 190 行；该行与摘录 `text` 逐字相同 |
| 91-SOURCES 的 CLASSIC 编号全集 | 摘录列 40 个，文件中 40 个，集合相等 |
| 04-ROUTE-C 第 18–26 行、第 113–125 行 | 与摘录逐字相同（302 与 609 个字符） |

状态（实测）：THM——C-ARCH-JACOBI、S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、CCM24-T1-S4、A-RESONANCE-FREQ-ARITH、A-FREQ-IS-GUDERMANN；CONJ——A-JACOBI-RESONANCE；NUM——A-CLOSURE-DEFECT、A-RESONANCE-SPECTRUM、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK；THM-COND——A-PR-ARCHIMEDEAN-WKB；OPEN——UNVER-RESONANCE-LAST-STEP、UNVER-C-PROLATE-REALIZATION。稿件第 118–131 行的状态列与此全部一致。

**91-SOURCES 中的经典结果.** 91-SOURCES 没有离散 Levinson、Harris–Lutz、Jordan 剪切或锥（二分）条目（关键词 Levinson、Harris、Lutz、Jordan、dichotomy 出现 0 次）。第 221 行明确把「Liouville–Green 与 Bessel 型一致渐近」列为未入单、由缺口承载。稿件第 134 行的说法准确。Euler–Maclaurin 公式在第 220 行登记为入单；稿件第 222 行的 $\sum_{k<j}k^{-3/4}=4j^{1/4}+\zeta(\frac34)+O(j^{-3/4})$ 只用到它的初等形式。

### 2.2 输入表（§1.4）与转述（§1.2）

逐行核对稿件第 110–132 行：

| 行 | 核对结果 |
|---|---|
| O3U、O3CL、O3B、O3LB、O2 的条目 | 所列式号、引理号、步骤都在相应文件中存在且内容相符（逐处对照见 §3）。「是／否」承重的标注与正文实际用法一致。 |
| C-ARCH-JACOBI | THM，ref 与索引一致（索引另有括注「入单后的推导」，稿件省去，无碍）；只经 O3U 引理 3.2 承重。 |
| CLASSIC-JacobiDeficiency | 经典清单；转述「$(0,0)$ 或 $(1,1)$；$(1,1)$ 当且仅当 $\sum|P_k(i)|^2<\infty$」与第 190 行相符（该行还写了「对某个，等价地每个，非实 $z$」，稿件取 $z=i$，无碍）；只经 O3U 引理 3.1′(c)、O2 引理 7.1、推论 7.1′ 承重。 |
| A-CHAIN-IS-CCM24-27 | THM，ref 一致；不承重。稿件第 99 行把记录中的「Jordan-box critical case: even an $O(n)$ perturbation of the entries is not relatively bounded」解读为链传递矩阵首阶的 $I+\mathrm{Nil}$ 结构（$B_j$ 与 $-(A_j+A_{j-1})$ 的 $O(j^2)$ 部分相消）。这是解读而非原文，但与三项递推的标准含义（传递矩阵首阶为 Jordan 块）一致，且该行不承重。 |
| A-JACOBI-RESONANCE、A-CLOSURE-DEFECT、A-RESONANCE-SPECTRUM、UNVER-RESONANCE-LAST-STEP、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK、A-PR-ARCHIMEDEAN-WKB、S-HERMITE-DEFICIENCY、CCM24-T1-S4、A-RESONANCE-FREQ-ARITH、A-FREQ-IS-GUDERMANN | 状态、ref 与索引一致（个别 ref 省去了 `.out.txt` 或节号，无碍）；全部标为不承重，正文也只在 §8 的读法、§9 [E] 的线表与背景中使用。 |
| UNVER-C-PROLATE-REALIZATION | OPEN；「目标，不是输入」。 |
| Bessel 渐近 | 未入单；只在 §2 audit_four 作对照，不承重。复核人用 sympy 核对了 audit_four 的显式解（§4.5 [s1]）。 |

**没有 `NUM`／`CONJ`／`OPEN`／`THM-COND` 记录被当作承重前提.** 逐条检查正文的严格证明（§3–§7），所用输入只有：O3U、O3CL、O3B、O3LB、O2 的已审条目，C-ARCH-JACOBI（经 O3U 引理 3.2），CLASSIC-JacobiDeficiency（经 O3U 引理 3.1′(c)、O2 引理 7.1、推论 7.1′），von Neumann 理论（背景），以及本文件自证的引理 3.1、定理 4.1。A 路线的 `CONJ`／`NUM` 记录只出现在 §8 的读法与 §9。推论 8.1 的前提 $(\mathrm S^{\rm crit}_{\mathcal P,\sigma})$ 明确标为「本地命名，未证」。

**§1.2 转述的准确性.** 关于 O3U 定理 B′、O3CL 定理 B‴、O3U 引理 6.2′（只给 $\mathcal S^{-1/2}_2$、不给系数）、O2 命题 7.2、O3LB 注 7.6 的转述都准确。一处不一致：第 97 行说 O3B §8.2 (M3)「没有给出系数」（这是准确的：O3B 第 380 行只说「若 $k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零，则 $\sum\varepsilon_j(k_j-k_\infty)$ 发散如 $\log n$」），而第 73、433 行说 (M3)「只写出 $k_1$ 的贡献 $\frac{c_\varepsilon k_1}{2\sqrt{k_\infty}}$」。(M3) 并没有写出这个系数，见 O3KR-04。

### 2.3 非临界假设是否被暗用（逐处读证明）

| 被复用的步骤 | 稿件的说法 | 复核结论 |
|---|---|---|
| O3CL 定理 A‴ 证明第 1–3 步 | 不用 (D2) 中的 $k_\infty\ne0$ | 成立。第 1 步只用 (D1) 与 O2 (11)(12)；第 2 步只用 (4)、$Y$、$G'$、$\bar N$ 有界与 (D3)；第 3 步只用 (D3⁺) 与 O2 引理 4.4（有限频率）或 O3CL 引理 3.2(e)。$k_\infty$ 只在第 4–6 步的特征标架（O3U (12)）中出现。 |
| O3CL §5.5 对 (D1)–(D3⁺) 的验证 | 除 $k_\infty\ne0$ 外不用非临界 | 成立。(D2) 的验证只给出 $k_j=1-\mu_j^2$、$\bar N_j=\widehat N(\mu_j,k_j)$ 与 (15)，$\mu_j-\mu_\infty\in\mathcal S^{-1/2}_2$ 不依赖 $C_\pi$ 的大小。 |
| O3LB 引理 5.1(a) | 逐点的预剪切界不用非临界 | 成立。证明只引用 O3U 引理 6.3′ 与 O2 引理 6.3 的逐点估计；$C_\pi^2<2\pi\lambda^2$ 只在 (c) 中出现。 |
| O3LB 引理 5.1(b) | $\mathcal K$ 的性质不用非临界 | 成立。只用 $\Pi$、$Y$ 有界、$L_j^{-1}$ 的第一行为 $(1,0)$、$\varepsilon_jY_j\to0$。稿件另加 $T^{(2)}_j=I+Z_j$（$Z_j=O(j^{-1})$），性质不变。 |
| O3LB 引理 7.2 | 证明只用 O3CL §5.5 的构造 | 成立。五个步骤（一次块、$\mathcal P$、二次块、矩阵、合成）都不涉及 $k_\infty$。 |
| O3U 引理 6.1′(c)、6.3′、(24)–(26) | — | 都不涉及 $k_\infty$。 |

### 2.4 $j^{1/4}$ 加权可和性的逐项追查（定理 5.5 第 1、2 步）

稿件第 355 行断言 $\widehat R_j(z)$ 的全部项都是 $O(j^{-3/2})$ 或 $O(\mathfrak e_jj^{-3/2})$。复核人按 O2 引理 6.3 证明 (i)–(v)、O3U 引理 6.3′ 证明 (i)–(v)、O3CL 引理 5.3 证明 (i)–(v) 与 O3U §6.4（O2 (31)–(33)）逐项列出并入 $R$（或 $\widehat R$）的量，在把 $(e^{\rm sm},t)$ 换为 $(e^{\rm sm}+t,0)$ 之后：

| 来源 | 项 | 逐点量级 |
|---|---|---|
| (1,2) 元 | $s_{j-1}/A_j-s_{j-1}/A^{\rm str}_j$（$\lvert A_j-A^{\rm str}_j\rvert\le Kj\mathfrak e_j$） | $O(\mathfrak e_jj^{-3/2})$ |
| (1,2) 元 | $s_{j-1}/A^{\rm str}_j-(\varepsilon_j-\varepsilon_jX^{\rm lin}_j)$：$\varepsilon_j\mathcal S^{-1}_\infty$、$\varepsilon_jX^{\rm q}_j$、$\varepsilon_jX_j^2$、$\varepsilon_jX_j^3(1+X_j)^{-1}$ | $O(j^{-3/2})$ |
| (2,1) 元 | $z/s_j$ | $O(j^{-3/2})$ |
| (2,1) 元 | $\Phi(\alpha,e^{\rm sm})_{m_j}/s_j-\Delta H_j=(\alpha_{m_j}-\alpha_{m_j+1})g^{\rm sm}_{j+1}/s_j+\alpha_{m_j-1}g^{\rm sm}_j(1/s_{j-1}-1/s_j)$ | $O(\mathfrak e_jj^{-3/2})$ |
| (2,1) 元 | $\mathcal Q^t/s_j$（其中 $\Phi(\alpha,t)/s_j$ 只有 $O(j^{-1/2}\lvert t\rvert)$ 的逐点界） | 替换后不存在（$t\equiv0$），已并入 $\mathcal Q^{\rm sm}$，从而进入 $U$ 与 $\Delta H$ |
| (1,1) 元 | $\lvert Q^{\rm str}_j/A_j-Q^{\rm str}_j/A^{\rm str}_j\rvert$ | $O(\mathfrak e_jj^{-3/2})$ |
| (1,1) 元 | $s_j\pi_j/A^{\rm str}_j-(\varepsilon_j\pi_j-\varepsilon_j\pi_jX^{\rm lin}_j)$（含 $\varepsilon_j\pi_jX^{\rm q}_j$）；$\kappa j(1+\varrho_j)X_j/(\alpha_{m_j}\alpha_{m_j+1})$ 等 | $O(j^{-3/2})$ |
| (1,1) 元 | $z/A_j$ | $O(j^{-2})$ |
| (2,2) 元 | $s_{j-1}/s_j-(1-\frac3{2j})$ | $O(j^{-2})$ |
| 预剪切 | $(I+\mathrm{Nil}(H_{j+1}))(\cdot)(I-\mathrm{Nil}(H_j))$ 对 $E$、$\mathcal U$、$R$ 的修正；$\varepsilon_jH_{j+1}H_j$ | $O(\mathfrak e_jj^{-3/2})$、$O(\mathfrak e_j^2j^{-3/2})$、$O(\lVert R_j\rVert)$ |
| O3CL 第 2 步 | $\rho_j$：$\varepsilon_j\mathfrak r_j$（(15)：$\lVert\mathfrak r_j\rVert\le K/j$）、$(\Delta\varepsilon_j)Y_{j+1}$、$\varepsilon_j(E'_j+U'_j)Y_j$；展开中的 $\varepsilon_{j+1}Y_{j+1}(\ldots)$、$\varepsilon_{j+1}^2Y_{j+1}^2(T^{(1)}_{j+1})^{-1}B_j$、$(\varepsilon_{j+1}\varepsilon_j-\varepsilon_j^2)Y_{j+1}\bar N_j$ | $O(j^{-3/2})$、$O(\mathfrak e_jj^{-3/2})$、$O(j^{-2})$ |
| O3CL 第 3 步（谱线有限，取全部频率） | $\varepsilon_j(\bar N_jZ_j-Z_{j+1}\bar N_j)$、$\mathfrak s_j$、$Z_{j+1}^2(\cdot)$、$Z\cdot U'$ | $O(j^{-3/2})$、$O(j^{-2})$、$O(\mathfrak e_jj^{-2})$ |

没有找到只有 $O(j^{-5/4})$ 或更差、或只可和而无逐点界的结构性项。唯一只有可和性（无逐点 $j^{-3/2}$ 界）的是 $t$ 项与 $e^{\rm sm}$ 项，而稿件恰好把它们放进了 $U$（逐点 $O(\mathfrak e_j/j)$），并用 (R$_\Sigma$) 与 (H4′) 推出 $\sum j^{-3/4}\mathfrak e_j<\infty$。这一替换是合法的：$e^{\rm sm}+t$ 有界，(H3′)(H4′) 仍成立；O3U、O2 中 $e^{\rm sm}$ 的全部估计都是逐点的（只涉及 $\lvert k-m_j\rvert\le3$ 的项），O3LB 引理 5.1(a) 的证明已写明这一点。(R$_\eta$) 情形下稿件第 378 行把 $U$ 再拆为 $U^{(\eta)}$ 与 $U^{(t)}$，$U^{(t)}$ 的逐点界 $K(\mathfrak e^t_j+\mathfrak e^t_{j+1})(1+\eta)/j$ 由 $\Phi(e^{\rm sm},t)$、$\Phi(t,t)$ 等二次项的估计给出，正确。

数值旁证（§4.2）：在四组新构型上直接由定义构造 O3CL 的 $E$、$G^{\rm q}$、$Y$、$\mathcal K$，测得 $j^{3/2}\lVert R_j\rVert$ 与第一次平均后的 $j^{3/2}\lVert R''_j\rVert$ 在 $j\in[10^5,6.4\times10^6]$ 上稳定（例如 $8.67\to8.74$、$21.1\to21.1$），与「逐点 $O(j^{-3/2})$」一致。

### 2.5 O3B 的复用

- **O3B 引理 3.2 的假设**：$\lambda_j\ne0$、$D_j+P_j$ 可逆、$\sum\lVert P_j\rVert/\lvert\lambda_j\rvert<\infty$。定理 4.1 第 3 步：$\mathrm{diag}(\lambda^\pm_j)+P^\sharp_j=V_{j+1}^{-1}T_{j+1}^{-1}(\Lambda_j+P_j)T_jV_j$ 可逆，$\sum\lVert P^\sharp_j\rVert<\infty$，$\lambda_j\to1$。满足。引理不需要依赖 $P$ 的门槛，故 $j_*$ 只由主部决定，与 $z$ 无关。
- **定理 C(b) 第 2–4 步的改写**：$W_j=\mathcal K^c_jV_j\Phi_jy_j$，$\det\Phi_j=\mathfrak p_j^2$，故 $\mathfrak W_n=s_n\mathfrak p_{n+1}^2\det(\mathcal K^c_{n+1}V_{n+1})\det[y|y]$；$\det(\mathcal K^c_jV_j)=\det\mathcal K_j\cdot\det S\cdot j^{-1/4}\det V_j$，$\det S=1$，$\det(I-\mathrm{Nil}(H_j))=1$，故 $j^{1/4}\det(\mathcal K^c_jV_j)\to\det V^c_\infty=-2i\omega_c$；$s_nn^{-1/4}=2\sqrt\kappa n^{5/4}$，于是 $n^{5/8}\mathfrak p_n\to(L/(2\sqrt\kappa))^{1/2}$。逐项手推无误；$\det[y(u)|y(v)]=\frac i{2\mathfrak p_\infty^2}(\mathcal A\mathcal B'-\mathcal B\mathcal A')$ 与 O3B (c) 相同，得 $w^c_*=2\sqrt\kappa\,\omega_c=4\sqrt\Delta$。
- **命题 D1、定理 D2、命题 D3 的「把 $n^{-3/4}$ 换为 $n^{-5/8}$ 后逐字成立」**：这些证明只用渐近式、系数映射的双射性、跨 $z$ 的 Wronski 极限、$\mathrm{def}=(1,1)$ 与 von Neumann 维数公式（O3B 注 5.2 与 D3(c) 的证明明写了这一点）。临界极限圆链的图卡不满足 O3B 定义 3.1 的 (K3)（$\det(\mathcal KV)\to-2i\sqrt{k_\infty}$），但 D1、D2、D3(a)(b) 的证明不经过 (K3)，只需上述数据，都由定理 5.5(i) 提供。成立。
- **两链权不同时的 $U(2)$ 坐标**：$\langle\mathbf p,\mathbf p'\rangle-\langle\mathbf q,\mathbf q'\rangle=\sum_rw^{c,(r)}_*[(b+ia)(\bar b'-i\bar a')-(b-ia)(\bar b'+i\bar a')]=-2i\sum_rw^{c,(r)}_*(b\bar a'-a\bar b')$，与第 389 行相同；其余同 O3B 定理 D2(ii) 第 2 步。对角 $\mathsf U$ 时 $\sqrt{w^{(r)}}$ 两边相消。成立。

### 2.6 提示词合规

| 要求 | 稿件位置 | 结论 |
|---|---|---|
| (i) $k_1$、$\mu_1$、$\langle E''\rangle$ 的 $1/j$ 部分的显式公式；$\Omega=0$ 线与 $\pi$ 线各自的贡献 | §0 第 3 条、命题 5.3 | 给出且正确（复核人独立重构四组构型、七条链一致，§4.2）。各部分贡献的说明（第 56 行）正确。 |
| (ii) 判据；$j^{\pm1/8}$ 因子；$\ell^2$ 判定；$\Delta=0$ | 定理 4.1、5.5，注 5.8 | 给出；$\Delta_{\rm eff}$ 正是提示词所说「$\kappa k_1/4$ 与 $\langle E''\rangle$ 的 $1/j$ 系数的线性组合」：$\Delta=c_\varepsilon^2k_1-c_\varepsilon\mathsf D_{21}$，$c_\varepsilon^2=\kappa/4$。$\Delta=0$ 只有启发式，已如实单列。 |
| (iii) $k_\infty>0$ 时 $\log n$ 系数及其与 $\Delta$ 的关系 | 定理 7.1、注 7.2 | 给出且正确（复核人两组新构型、四条链与预言之差不超过 $3\times10^{-5}$，§4.4）。 |
| 断点（特征向量合并、剪切形式、$\tau$ 损失是否致命） | 第 49 行、定理 4.1、注 5.9、注 6.2 | 给出：$B$、$O(j^{-1})$ 对角项与可和余项 $P^c$ 写全（(4.3)）；$\tau$ 损失型的无结构余项在椭圆半边一般致命（启发式与 `NUM`，标注正确）。 |
| 至少三类机制不同的路线 | §2 | audit_one（剪切加等模／二分）、audit_two（Liouville–Green）、audit_three（Prüfer／单调与比较）、audit_four（Bessel 可解模型）四类；audit_five、audit_six 被阻断并说明原因。符合。 |
| 经典结果自证或单列 | 第 134 行 | 符合。 |
| 数值（包络、$\sum\lvert u\rvert^2$、$j^{1/4}$ 相位、双曲增长率、$\log n$ 系数） | §9 | 符合。 |
| $\{2,3\}$ 的读法 | §8 | 符合；前提状态标注准确。 |
| 类定理不改变实际链的条件性；不擅用 Friedrichs | 第 7、91 行，推论 5.6 | 符合。 |
| 较弱接口与 `NUM` 单列；O3 保持 `partially_proved` | §0 第 9 条、§1.3、第 83、481 行 | 符合。 |
| §10 按替代路线库 §8 模板 | §10 | 缺「本次记录选择继续的路线与依据」「本次记录实际完成的证明或反证及其文件位置」两项；audit_five、audit_six 的排除理由只在 §2，见 O3KR-06。 |
| 提示词预期「$\Delta_{\rm eff}>0$ 两链极限圆、$\Delta_{\rm eff}<0$ 两链极限点」 | 定理 5.5(iv)、第 63 行 | 稿件的更正准确：$\Delta^{(0)}-\Delta^{(1)}=-\sqrt2\,C_\pi\ne0$，来自 $k_1$ 中 $\langle\varrho^{\rm lin}\rangle$ 的 $s_r$ 项。复核人的数值在五组构型（A、B、C、三次共振构型 c4，以及 O2 命题 7.2 的指数型交错链本身）上都看到两链类型相反（$\lvert\xi\rvert<1$，§4.3）。 |

## §3 逐条数学核对

### 3.1 引理 3.1（锥，一般衰减率）

1. **到 (3.2) 为止.** O3U 引理 5.1 证明中由「$\xi_j\ne0$、$\mathfrak k_j\le2$」推出 $|\xi_{j+1}|\ge(\lambda^+_j-3\zeta_j)|\xi_j|$ 与 O3U (14) 的推导只用 $\lambda^\pm_j\in[\frac12,2]$、$\lambda^+_j-\lambda^-_j=2\omega_j$、$\zeta_j\le\frac1{100}$，与 $\omega_j$ 的衰减率无关。复核常数：$(1-\omega)\mathfrak k\cdot12\zeta\le24\zeta$，$6\zeta(1+12\zeta)\le6.72\zeta$，合计 $\le30.72\zeta\le31\zeta$。$\omega_j\le\frac34$ 保证 $0<1-\omega_j\le1$。
2. **套叠恒等式.** 令 $P_i:=\prod_{l=i}^j(1-x_l)$（$P_{j+1}=1$），则 $P_{i+1}-P_i=x_iP_{i+1}$，对 $i=a,\dots,j$ 求和得 $\sum_ix_i\prod_{l>i}(1-x_l)=1-\prod_{l=a}^j(1-x_l)$。各乘积非负，故可逐项用 $i^{-\theta}\le\omega_i/c_0$，(a) 的界 $\upsilon/c_0$ 成立。
3. **(b) 的 $\mathfrak S_j\to0$.** $\sum_{l=i+1}^jl^{-\theta}\ge(j-i)j^{-\theta}$。$i\le j/2$：指数 $\ge\frac{c_0}2j^{1-\theta}$，乘 $\sum1/i\le1+\log j$；$i>j/2$：$\frac1i<\frac2j$，几何级数 $\le(1-e^{-c_0j^{-\theta}})^{-1}\le1+j^\theta/c_0$（由 $1-e^{-x}\ge x/(1+x)$）。两部分都趋于 $0$（用到 $\theta<1$）。
4. **$j_4$ 的选取.** $\mathfrak k_{j+1}\le31(\upsilon/c_0+\upsilon'\mathfrak S_j+\sum_{i\ge j_4}\varsigma_i)$；$\mathfrak S_j$ 的下标从 $j_3$ 起，$\sup_{j\ge j_4}\mathfrak S_j\to0$（$j_4\to\infty$），故可使括号内 $\le2/31$。归纳完成。

结论：引理 3.1 正确。$\theta=\frac12$、$\upsilon=0$ 时（O3U 的 $\upsilon$ 对应此处的 $\upsilon'$）即 O3U 引理 5.1。

### 3.2 定理 4.1

1. **剪切 (4.3).** $T=\mathrm{diag}(1,t)$，$(T_{j+1}^{-1}XT_j)_{ab}=(T_{j+1}^{-1})_{aa}x^{ab}(T_j)_{bb}$，故元素为 $x^{11}$、$t_jx^{12}$、$x^{21}/t_{j+1}$、$\tau_jx^{22}$，且 $T_{j+1}^{-1}T_j=\mathrm{diag}(1,\tau_j)$。$(2,1)$ 元：$(j+1)^{1/4}x^{21}+\beta j^{-3/4}=(j+1)^{1/4}(x^{21}+\beta/j)-\frac\beta j\bigl((j+1)^{1/4}-j^{1/4}\bigr)$，后者不超过 $\frac14|\beta|j^{-7/4}$。$P^c$ 的界与 (4.4) 逐项成立（(4.4) 用了「算子范数不超过元素绝对值之和」，主导项是 $(2,1)$ 元的 $(j+1)^{1/4}/j\approx j^{-3/4}$）。
2. **特征数据.** 设 $\lambda-1=d+\mu$，$d=\frac12(x^{11}+y^{22})$，$e=\frac12(y^{22}-x^{11})$，特征方程化为 $(\mu+e)(\mu-e)+\Delta j^{-3/2}=0$，即 $\mu^2=e^2-\Delta j^{-3/2}$。$e\in\mathcal S^{-1}_1$ 推出 $e^2j^{3/2}\in\mathcal S^{-1/2}_1$，$\omega_j\in\sqrt{|\Delta|}j^{-3/4}(1+\mathcal S^{-1/2}_1)$（O2 引理 4.3(c)）。由第一行，$v_2=(\lambda-1-x^{11})j^{3/4}/c=(e\pm i\omega)j^{3/4}/c$；$ej^{3/4}\in\mathcal S^{-1/4}_1$，故 $V_j\in V^c_\infty+\mathcal S^{-1/4}_1$，$\|V_{j+1}-V_j\|=O(j^{-5/4})$。$V^{c,-}_\infty$ 的 $V^{\mathsf T}V=\begin{pmatrix}1+\omega'^2&1-\omega'^2\\1-\omega'^2&1+\omega'^2\end{pmatrix}$，特征值 $2$、$2\omega'^2$，条件数 $\max(\omega',1/\omega')=\varkappa_c$。(4.5) 的 $P^\sharp$ 由 $V_{j+1}^{-1}(\Lambda^c+P^c)V_j=V_{j+1}^{-1}V_j\,\mathrm{diag}+V_{j+1}^{-1}P^cV_j$ 直接得到。(K1) 只要求 $x^{11},x^{22}$ 是符号：$(1,2)$、$(2,1)$ 元的偏差全部移入 $P^c$，主部 $\Lambda^c$ 的非对角元精确为 $cj^{-3/4}$、$-\beta j^{-3/4}$。这一安排把所需正则性压到最小，是正确的。
3. **振幅.** $|\lambda_k|^2=\det\Lambda^c_k$（实矩阵、共轭特征值）；$|\det(\Lambda^c+P^c)-\det\Lambda^c|\le(2+o(1))\|P^c\|+\|P^c\|^2$；$\det(\Lambda^c_k+P^c_k)=\tau_k\det(\Lambda_k+P_k)$；$\prod_{k=j'}^{n-1}\tau_k=(n/j')^{1/4}$。由 (K3) 得 $\mathfrak p_n^2\asymp n^{-2\beta_0+1/4}$。成立。
4. **相位.** $\arg\lambda_k=\arctan(\omega_k/(1+d_k))=\omega_k+O(\omega_k|d_k|+\omega_k^3)=\sqrt\Delta k^{-3/4}+O(k^{-5/4})$；$\sum_{k=1}^{j-1}k^{-3/4}=4j^{1/4}+\zeta(\frac34)+O(j^{-3/4})$。成立。
5. **分量界.** $W_j=T_jV_j\Phi_jy_j$；$V_j$ 第一行为 $(1,1)$；第二分量带 $j^{-1/4}$。$|y_j|\le e^s|y_{j_*}|$ 即 O3B 引理 3.2 证明中的估计。成立（常数依赖 $P$，从而依赖 $z$，无碍）。
6. **第 4 步的指数记账.** $\lambda^+_j-3\zeta_j\ge1-Kj^{-1}+(c_0-3\upsilon_s)j^{-3/4}-3\varsigma_j$；$\log(1+x)\ge x-x^2$，$\sum x^2<\infty$；$\sum_{j_4}^{n-1}j^{-3/4}\ge4(n^{1/4}-j_4^{1/4})$。指数 $4(c_0-3\upsilon_s)(1-\tau)\to4(\sqrt{|\Delta|}-3\varkappa_c\upsilon)$（$\tau\to0$），与 (ii′) 一致；$31\upsilon_s<2c_0$ 推出 $3\upsilon_s<c_0$。$|W_n|=|T_nV_nz_n|\ge n^{-1/4}\|V_n^{-1}\|^{-1}|\xi_n|$（$T_n$ 的最小奇异值为 $n^{-1/4}$）。成立。
7. **「不剪切时的断点」与注 4.2.** 主部特征向量 $(1,\pm i(\sqrt\Delta/c)j^{-1/4})^{\mathsf T}$，条件数 $\asymp j^{1/4}$，$V_{j+1}^{-1}V_j-I\asymp\frac1{4j}$，不可和；O3U 第 4 步的 Levinson 论证确实失效。注 4.2 所说「$(2,1)$ 元为 $O(j^{-5/4-\delta})$、其余为 $O(j^{-1-\delta})$ 即可」比 (K2) 的写法弱，但由同一证明（只用到 $\sum\|P^c_j\|<\infty$）确实成立。

复核人的合成系统数值（§4.5 [s4]）：$\Lambda_j=I+\begin{pmatrix}a/j&cj^{-1/2}\\-\beta/j&d/j\end{pmatrix}$ 精确迭代到 $3\times10^6$，相位系数 $4.66475$／$4.38177$（预言 $4\sqrt{c\beta}=4.66476$／$4.38178$），双曲增长 $4.66492$（$4.66476$），包络指数在 $\pm0.02$ 内与 $-\beta_0+\frac18$ 一致。

### 3.3 引理 5.1、5.2

- **5.1(a).** $\mathfrak w_j(\sqrt{m_j-1}+\sqrt{m_j-2})=\frac{(2j+O(1))\cdot2\sqrt{2j}(1+O(1/j))}{2\sqrt\kappa j^{3/2}(1+O(1/j))}\in2\sqrt{2/\kappa}(1+\mathcal S^{-1}_\infty)$，$-\mathfrak w_jg^\pi_j=\mu_\infty+\mathcal S^{-1}_\infty$；振荡谱线给 $-\sqrt{2/\kappa}\nabla a_{m_j-2}=p_{j-1}$（$m_{j-1}=m_j-2$）；$\Omega=0$ 线与 $e^{\rm str}$ 只到 $j^{-1/2}$。成立。
- **5.1(b).** 复核人用显式奇偶变量 $s=(-1)^{m_j}$ 独立展开（§4.5 [s2]）：$-\gamma_j^2+\hat\delta_m\gamma_{j+1}-\hat\delta_{m-2}\gamma_j=-4C_\pi^2+\mathcal Q+s_rC_\pi\Delta^3a_{m-2}+c_0(\nabla a_m-\nabla a_{m-2})$；$c_0C_\pi$ 项抵消，$C_\pi^2$ 的系数为 $-4-2+2=-4$。$g_j=\sqrt{m_j}\gamma_j+\mathcal T^0_3$、$h_j=m_j\hat\delta_m\gamma_{j+1}+\mathcal T^{1/2}_3$ 与 $m_j/(\kappa j)=\frac2\kappa+\mathcal S^{-1}_\infty$ 都正确。
- **5.1(c).** $\varepsilon_j/\sqrt{m_j}=\frac{\sqrt{2\kappa}}4j^{-1}(1+\mathcal S^{-1}_\infty)$；$\pi$ 线在 $\hat\delta_m+\hat\delta_{m+1}$ 中抵消到 $O(m^{-3/2})$。成立。
- **5.1(d)(e).** (e)：$\Omega_k\pm\Omega_l$ 落在 $\pi\mathbb Z$ 的只有 $\Omega_k+\Omega_l=\pi$（$\Omega_k-\Omega_l\in(-\pi,\pi)$）；$a_m^2$ 中 $(-1)^m$ 的系数为 $\frac12\mathfrak P$。Bohr 系数唯一性由绝对收敛的殆周期性给出。成立。
- **5.2(a).** $\Delta(FG)=f\cdot SG+F\cdot g$，常系数三角级数差分的均值为零；取 $g=f$ 与 $S\!\int f=\int f+f$ 得 $\langle f\int f\rangle=-\frac12\langle f^2\rangle$。成立。
- **5.2(b)(c).** sympy 独立核对（§4.5 [s3]）。成立。

### 3.4 命题 5.3

1. **结构与 (5.3).** $S^{-1}\widehat N(\mu,k)S=\widehat N(\mu-\mu_\infty,k)$。O3CL 把 $\varrho^{\rm lin}$ 放在 $E_{21}=-\varepsilon_j\varrho^{\rm lin}_j$（O3CL (13)）。下三角幺幂矩阵的两侧共轭 $(I+\mathrm{Nil}(a))E(I+\mathrm{Nil}(b))$ 的 $(2,1)$ 元为 $E_{21}+aE_{11}+bE_{22}+abE_{12}$，所以 $E_{21}$ 原样出现在 $S^{-1}\langle E''\rangle S$ 的 $(2,1)$ 元中，并入 $k_j$ 即 (5.3)。$\mathcal D_j$ 的定义在第 53 行与第 281 行一致。
2. **(a)(b).** $\mu_j=\langle\Pi^{\rm a}\rangle_{j+1}$，$\pi$ 部分为 $s_r\mathfrak w(c^\pi_{m-1}+c^\pi_{m-2})$，在 $j+1$ 处下标为 $m_j+1$、$m_j$，得 $\mu_1=2s_r\hat e^\pi_\infty/\sqrt\kappa$。$\langle\Phi(d,\alpha)\rangle$ 的 $\pi$ 部分为 $s_r(c^\pi_{m}+c^\pi_{m-1})(1+O(m^{-2}))=2\sqrt2s_rC_\pi\sqrt j+O(1)$（$\sqrt{m_j}+\sqrt{m_j-1}=2\sqrt{2j}+O(j^{-1/2})$）；$\mathfrak b_j=-g_{j+1}+3g_j+O(j^{-1/2})$（$(s_j/s_{j-1}-1)\alpha_{m_j-1}=3+O(1/j)$）；$\langle\mathfrak b\rangle=2\langle g\rangle+O(1)=-4\sqrt2s_rC_\pi\sqrt j+O(1)$。和为 $-2\sqrt2s_rC_\pi\sqrt j$，除以 $\kappa j$ 得 (b)。$2\mu_\infty\mu_1=8\sqrt2C_\pi\hat e^\pi_\infty/\kappa$，$k_1$ 的公式成立。$r^\mu$、$r^k$ 的界成立。
3. **(5.5).** 用第 1 条的共轭公式（$a=-\widetilde\Pi_{j+1}$、$b=\widetilde\Pi_j$）得 (5.5) 的前四项；$S^{-1}G'S=\widehat N(\widetilde\Pi_{j+1},1+\varrho^{\rm q})$，$S^{-1}YS=\begin{pmatrix}\mathcal P&0\\y&-\mathcal P\end{pmatrix}$，$y=2\mu_\infty\mathcal P-(\Pi^2+F)$，直接相乘得括号内四项。逐项手推无误。
4. **均值的取舍.** $\langle\mathcal P\rangle=0$ 精确；$\langle\widetilde\Pi\rangle=O(j^{-1/2})$；$\delta\mu=O(j^{-1/2})$；$E_{22}=-\frac3{2j}$ 精确。$T_1=-\langle p\pi^{(0)}\chi\rangle$（来自 $-\widetilde\Pi_{j+1}E_{11}$），$T_3=\langle pp_{j-1}\chi\rangle$（来自 $-\widetilde\Pi_{j+1}\widetilde\Pi_jE_{12}$，$E_{12}\approx-\chi/j$），$T_2=\frac\kappa4\langle p\varrho^{(0)}\rangle$，$T_4=\frac\kappa4(-\langle(\varrho^{(0)}+p^2)\int p\rangle-\langle py^{(0)}\rangle)$。被弃去的项都是 $O(j^{-3/2})$。
5. **$T_4$ 化简.** 由 O3CL (11) 的首阶形式 $\varrho^{(0)}_j=\Delta F^{(0)}_j-(\Pi^{(0)}_j)^2$ 可直接验证 $\Delta y^{(0)}=-(\varrho^{(0)}+p^2)-\mu_\infty^2$；稿件用 Bohr 系数唯一性推出同一式（两端主部之差是趋于零的绝对收敛三角级数，故恒为零），论证正确。于是 $\langle\varrho^{(0)}+p^2\rangle=-\mu_\infty^2$（与 $-8C_\pi^2/\kappa$ 一致），$y^{(0)}=\int q+\langle y^{(0)}\rangle$，$T_4=\frac\kappa4(\langle q\int p\rangle-\langle p\int q\rangle)=\frac\kappa4\langle p(\varphi+S\varphi+\int\ell+S\!\int\ell)\rangle$。成立。补充：在 O3U 规范中 $y^{U,(0)}=2\mu_\infty\int p-\int(\varrho^{(0)}+(\mu_\infty+p)^2)^{\rm osc}=\int q$，与 O3CL 规范只差常数 $\langle y^{(0)}\rangle$，而这个常数与 $p$ 配对时消失。故 [E] 引擎的约化公式在两种规范下都成立，注 5.4 中「§9 [E] 按 O3U 的形式计算」的说法无误。
6. **三次项、$c_0$ 项.** 三个系数 $\frac1{\sqrt{2\kappa}}$、$-\frac2{\sqrt{2\kappa}}$、$\frac1{\sqrt{2\kappa}}$ 正确，方括号逐点为零；$c_0$ 项为 $\sqrt{2/\kappa}c_0\langle(\nabla a)^2\rangle-\sqrt{2/\kappa}c_0\langle(\nabla a)^2\rangle=0$（$S\!\int\Delta\psi=S\psi=\nabla a_{m_j}$）。sympy 复核（§4.5 [s3]）。
7. **$C_\pi$ 项.** 复核人手推：$p$ 的分量系数 $-\sqrt{2/\kappa}z_k(w_k-1)$；$S\!\int\Delta^3a_{m-2}$ 的分量系数 $z_kw^{-2}(w-1)^3\cdot\frac{w^2}{w^2-1}=z_k\frac{(w-1)^2}{w+1}$。$(k,-k)$：$2\mathrm{Re}[(w-1)(\bar w-1)^2/(\bar w+1)]=2|w-1|^2\mathrm{Re}[(\bar w-1)/(\bar w+1)]=0$，因 $(\bar w-1)/(\bar w+1)=-i\tan\frac\Omega2$。共振对（$w_l=-\bar w$）：$(w-1)(w_l-1)^2/(w_l+1)=w(\bar w+1)^2=\bar w(1+w)^2$，$(w_l-1)(w-1)^2/(w+1)=-\bar w(w-1)^2$，和为 $\bar w\cdot4w=4$；自配对 $(i-1)^3/(i+1)=2$；零链频乘积取值 $s_r$。每个无序对 $\{k,l\}$ 贡献 $-\sqrt{2/\kappa}s_r\cdot4\cdot2\mathrm{Re}(z_kz_l)=-\sqrt{2/\kappa}s_r\cdot2C_kC_l\cos(\varphi_k+\varphi_l)$，即 $\mathfrak P$ 中两个有序对之和；自配对贡献 $-\sqrt{2/\kappa}s_rC_k^2\cos2\varphi_k$，即 $\mathfrak P$ 中的 $(k,k)$ 项。乘 $s_rC_\pi$ 得 $\mathsf D_{21}=-\sqrt{2/\kappa}C_\pi\mathfrak P$。成立。
8. **(d)(e).** 下三角共轭不改变 $(1,2)$ 元；$(G'Y)_{12}=-\mathcal P_j$，$(Y_{j+1}\bar N)_{12}=\mathcal P_{j+1}$，均值为零；$\langle\chi\rangle=\frac{\sqrt{2\kappa}}2c_0$。迹：$\mathrm{tr}(L_{j+1}EL_j^{-1})=\mathrm{tr}E+E_{12}\pi_j$，与 $\varepsilon\pi X^{\rm lin}$ 精确相消；$\varepsilon^2\langle\mathrm{tr}(G'Y-Y_{j+1}\bar N)\rangle=\varepsilon^2(2\langle\Pi_{j+1}\mathcal P_j\rangle-\langle\Delta Y_{21}\rangle)$，其中 $\langle\Delta Y_{21}\rangle=O(j^{-1})$，主项 $2\langle p\int p\rangle=-\langle p^2\rangle$。合计 $-\frac\kappa{4j}k_\infty-\frac3{2j}$，与 $\prod\det\Lambda_j\asymp n^{-3/2}$ 自洽。成立。
9. **可数谱线.** 除数比 $|e^{i\Omega}-1|/|e^{2i\Omega}-1|=\frac12w(\Omega)$、$|e^{i\Omega}-1|^3/|e^{2i\Omega}-1|=2\sin^2\frac\Omega2/\cos\frac\Omega2\le2w(\Omega)$ 正确；$\mathcal P-\int p$ 的系数仍带因子 $e^{i\Omega}-1$（O3CL (10)），由 (C) 控制。成立。

**独立数值核对（§4.2）.** 复核人直接由 O3CL 的定义构造 $E$、$G'$、$Y$、$\mathcal P$、$\bar N$、$E''$，以光滑窗数值平均得到 $\langle E''\rangle$，再外推。四组新构型 A–D（含两个共振对、$\Omega=\frac\pi2$ 线加 $\Omega=0$ 线、带 $\pi$ 频率与一般频率的 $e^{\rm str}$、$\mathfrak P<0$、$\sigma\in\{0.3,0.8,1.5,2.5\}$、$\lambda\in\{0.6,0.8,1.1,1.3\}$、一组非临界 $\pi$ 线），共七条链：$\mathsf D_{21}$、$\mathsf D_{12}$、迹的外推值与命题 5.3 之差分别不超过 $7.1\times10^{-7}$、$4.7\times10^{-9}$、$2.1\times10^{-6}$；$k_1$、$\mu_1$ 在 $\hat e^\pi$ 收敛快的构型上差不超过 $2\times10^{-8}$。在 $\hat e^\pi_m-\hat e^\pi_\infty\asymp m^{-0.3}$ 的构型上差约 $9\times10^{-4}$，这是 $j^{-1/2}$ 外推基对 $m^{-0.3}$ 的偏差，不是矛盾。

### 3.5 注 5.4（规范）

常数下三角 $Y_0$ 使平均矩阵改变 $\varepsilon_j^2(\langle G'\rangle Y_0-Y_0\bar N)=\varepsilon_j^2[\bar N,Y_0]+O(j^{-3/2})$；$[\widehat N(0,k),Y_0]=\mathrm{diag}(y_0,-y_0)$。对一般常数 $Y_0$，$[\widehat N(0,k),Y_0]$ 的 $(1,2)$、$(2,1)$ 元为 $y_{22}-y_{11}$、$-k(y_{11}-y_{22})$，故 $k\,\delta\mathsf D_{12}-\delta\mathsf D_{21}=0$，注 7.2 的说法也成立。O3U 规范与 O3CL 规范的 $Y$ 之差：$(2,1)$ 元 $\int(\varrho^{\rm q}+\Pi^2_{j+1})^{\rm osc}-(\Pi^2+F)$ 的差分为 $O(1/j)$，非零频系数为 $O(1/j)$，零频系数为 $-\langle\Pi^2+F\rangle$，是 $y_0+O(j^{-1/2})$；$\varrho^{\rm lin}$ 的振荡部只贡献 $O(j^{-1/2})$。两种分解中 $\varrho^{\rm lin}$ 的去向不同（O3U 在 $G$，O3CL 在 $E$），但 $L(\cdot)L^{-1}$ 不改变 $\mathrm{Nil}$ 矩阵，二者的平均矩阵只差 $\varepsilon^2\mathrm{diag}(y_0,-y_0)+O(j^{-3/2})$。成立（谱线有限时；可数谱线没有 O3U 规范，注 5.4 也只在有限谱线时被使用）。

### 3.6 定理 5.5

1. **第 1、2 步.** 见 §2.3、§2.4。成立。
2. **第 3 步.** $x^{12}=\varepsilon_j+\mathcal D_{12}$；$x^{21}=-\varepsilon_j(\delta\mu_j^2+k_j)+\mathcal D_{21}=-(c_\varepsilon k_1-\mathsf D_{21})/j+b_j$，$|b_j|$ 的界由 $\varepsilon_jr^k_j$、$\varepsilon_j\delta\mu_j^2=O(j^{-3/2})$ 与 (c) 的 $O(j^{-3/2})$ 给出；(E$^\pi$) 给出 $\sum j^{1/4}|b_j|\le K\sum j^{-3/4}|\hat e-\hat e_\infty|+K\sum j^{-5/4}<\infty$。$\beta=-\sqrt{2/\kappa}C_\pi(s_r+4\hat e^\pi_\infty-\mathfrak P)$，$c_\varepsilon\beta=\Delta^{(r)}$。(K3)：$\Lambda+U'+R'''=\mathcal K_{j+1}^{-1}\widehat M_j\mathcal K_j$，乘积套叠，$\beta_0=\frac34$。成立。
3. **第 4 步.** $\mathcal K_j$ 第一行 $=(1+\varepsilon_j\mathcal P_j)(1+Z_{11},Z_{12})=(1,0)+O(j^{-1/2})$（O3CL (14) 的 $Y_{12}=0$）；右乘 $S$ 不变；$T_jV_j$ 第一行为 $(1,1)$。第二分量：$W_j=(I-\mathrm{Nil}(H_j))L_j^{-1}(I+O(j^{-1/2}))SW^S_j$，$W^S_{j,2}=j^{-1/4}W^s_{j,2}=O(j^{-7/8})$，修正项为 $O(j^{-1/2}\cdot j^{-5/8})$，$H_ju_j=O(j^{-9/8})$，故 $y_{j-1}/s_{j-1}-(\Pi_j-\mu_\infty)u_j=O(j^{-7/8})$。成立。
4. **(5.7).** 见 §2.5。$w^c_*=2\sqrt\kappa\,\omega_c=2\sqrt\kappa\sqrt\Delta\cdot\frac2{\sqrt\kappa}=4\sqrt\Delta$。复核人数值（§4.3）：三条长链的分窗估计按 $j^{-1/2}$ 收敛，外推值 $5.32535$、$4.70880$、$4.01918$，预言 $5.32534$、$4.70879$、$4.01938$。
5. **第 5 步与 (5.8).** $\|L_j^{\pm1}\|\le1+|\Pi_j|$；$S$ 的奇异值为 $\frac{\sqrt5\pm1}2$，$\|S\|\|S^{-1}\|=\phi^2=\frac{3+\sqrt5}2$；$c_B=4\mathfrak c$ 来自 O3U (26)；(K2′) 的 $\upsilon=(1+\tau'')\phi^2(1+\Pi^*)^2c_B\eta$，门槛 $31\varkappa_c\upsilon<2\sqrt{|\Delta|}$ 化为 (5.8)。[theorem_one] 例的 $\eta_*$ 复算为 $3.85\times10^{-4}$（稿件「约 $3.9\times10^{-4}$」）。门槛的量级 $\eta_*\propto\sqrt{|\Delta|}/\varkappa_c\propto|\Delta|$（$\Delta\to0$ 时 $\varkappa_c=c/\sqrt{|\Delta|}$）。复核人另查一致性：同一个 $a$ 若同时有 $\Delta>0$ 的 (R$_\Sigma$) 分解与 $\Delta'<0$ 的 (R$_\eta$) 分解，则 $|\Delta'|\le2\sqrt2|C_\pi|\eta$；而 $|\Delta'|<c_\varepsilon^2$ 时 $\eta_*(\Delta')\le2.2\times10^{-4}|\Delta'|/\lambda$（$|\Delta'|\ge c_\varepsilon^2$ 时 $\eta_*\le0.0027\lambda$），远小于 $|\Delta'|/(2\sqrt2|C_\pi|)\approx0.14|\Delta'|/\lambda$，两条结论不会冲突。
6. **「(ii) 不需要 (E$^\pi$) 的速率」.** 只设收敛时 $b_j=o(j^{-1})$；把 $b_j\mathrm{Nil}(1)$ 移入 (K2′) 的 $P^{\rm u}$，余下的 $x^{21}+\beta/j=O(j^{-3/2})$ 仍满足 (K1)；$x^{11},x^{22}$ 的正则性来自 $\hat e^\pi\in\mathcal S^0_3$，与收敛速率无关；门槛是严格不等式，$\upsilon'$ 任意小。论证完整。椭圆半边需要速率：$o(j^{-1})$ 的 $(2,1)$ 偏差剪切后为 $o(j^{-3/4})$，一般不可和。复核人的对抗数值（§4.3 (c)，$s=0.15$）与此一致：双曲半边的增长率随 $j$ 向 $4\sqrt{|\Delta_\infty|}$ 靠拢；椭圆半边在 (E$^\pi$) 不成立时仍为极限圆，但相位不再是 $4\sqrt\Delta j^{1/4}+{\rm const}$（多出 $j^{1/4-s}$ 型项），这与定理只在 (E$^\pi$) 下陈述相位公式相符。
7. **第 6 步与 (iv).** $s_rC_\pi=|C_\pi|\mu^{(r)}_\infty$，临界时 $|C_\pi|/\sqrt2=\sqrt\pi\lambda$。表的读出：$\mu=+1$ 的链为极限圆当且仅当 $\mathrm{sgn}(C_\pi)\xi<-1$，$\mu=-1$ 的链当且仅当 $\mathrm{sgn}(C_\pi)\xi<1$。第 63 行四种情形全部正确。

### 3.7 推论 5.6、5.7，注 5.8、5.9

- **5.6(a)** 见 §2.5。**(b)**：$\mathrm{Dom}(T_0^*)/\mathrm{Dom}(T_0)\cong\mathrm{Dom}(\mathfrak J^{(r_c)}_{\max})/\mathrm{Dom}(\mathfrak J^{(r_c)}_0)\cong\mathbb C^2$；一维子空间 $\mathbb C(a,b)$ 迷向当且仅当 $b\bar a\in\mathbb R$；故自伴延拓恰为 $T^{(r_p)}\oplus T^{(r_c)}_\theta$，自动与 $\Gamma$ 交换。预解的 Hilbert–Schmidt 性质只用 $r_c$ 链（O3B 定理 D2(iv) 的构造）。**(c)** 见 §2.5。成立。
- **5.7.** 复核：$\pi_j=O(j^{-3/2})$（没有振荡部分，$\hat e^\pi\in\mathcal S^0_3$）；$\Phi(d,\alpha)+\mathfrak b=-2\sqrt2s_rC_\pi\sqrt j+O(1)$；$g_j^2=C_\pi^2(8j+4r-6)+8\sqrt2C_\pi\hat e^\pi\sqrt j+o(\sqrt j)$；$h_j-h_{j-1}=O(1)$（由 $\hat e\in\mathcal S^0_3$；比稿件写的 $o(\sqrt j)$ 更好）。合计 $Q_j=(\kappa-8C_\pi^2)j-2\sqrt2C_\pi(s_r+4\hat e^\pi_\infty)\sqrt j+o(\sqrt j)$，临界时为 $4\Delta\sqrt j+o(\sqrt j)$。单调解论证同 O2 命题 7.2(c)。第 395 行关于无结构余项的说明正确。成立。
- **注 5.8**（启发式）：剪切 $\mathrm{diag}(1,j^{-1/2})$ 后 $\mathrm{tr}M=-\frac32+\frac12=-1$；特征向量第一分量非零；$j^{-1-s}$ 情形的剪切指数 $(1+2s)/4$ 与振幅 $j^{-(5-2s)/8}$ 都对；Euler 方程 $4\rho(\rho+1)+q=0$，$\rho_1+\rho_2=-1$（sympy）。量级无误，标注如实。
- **注 5.9**（启发式与 `NUM`）：$x^{21}$ 多出 $-\varepsilon_j\delta k_j=2\,\mathrm{sgn}(C_\pi)\delta\hat e_{m_j}/j$；特征标架中 $\mathrm{Nil}(\epsilon)$ 的非对角耦合为 $\epsilon/(2i\omega_c)$（sympy）；$\epsilon j^{-3/4}=2A(2j)^{-1/4}j^{-3/4}\cos(\cdot)$ 的共振部分为 $\frac12e^{i\phi}$，得 $|a|=A/(2^{5/4}\omega_c)$。$A=0.2$、$\omega_c=0.37556$ 时 $|a|=0.2239$。该余项满足 (H3⁺) 而不满足 (R$_\Sigma$)。量级无误，标注如实。

### 3.8 §6

- (C$_2$) 的定义即 O3CL (1) 的加权范数作用于 $E''$；由 O3LB 引理 7.2（证明不用 $C_\pi^2<2\pi\lambda^2$，§2.3），$\|e^\nu_{ab}\|_{-1,1}\le K\mathfrak M^{*4}(\{\nu\})$，故 (6.1) 推出 (C$_2$)。
- 推论 6.1(a)：截断尾部 $\|E''_{\rm t}\|\le\delta/j$ 并入 $P^{\rm u}$，$S$-共轭乘 $\phi^2$，$\delta$ 任意小；第 2、3 步余项逐点 $O(j^{-3/2})$（截断头部有限，O2 引理 4.4 的 $\mathfrak s=O(j^{-2})$）。成立。(b)：$Z=\int(E''-\langle E''\rangle)$，O3CL 引理 3.3（$\mu=-1$）给出 $\|Z_j\|\le K/j$、$\|\mathfrak s_j\|\le Kj^{-2}$，交叉项为 $O(j^{-3/2})$。成立。
- 注 6.2（启发式）：驻相条件 $|\nu|=2\omega_j=2\sqrt\Delta j^{-3/4}$ 给出 $j_*=(2\sqrt\Delta/|\nu|)^{4/3}$；相位二阶导 $\asymp j^{-7/4}$，宽度 $\asymp j^{7/8}$，乘剪切后的系数 $\asymp j^{-3/4}$ 得 $j_*^{1/8}\asymp|\nu|^{-1/6}$。量级无误。

### 3.9 定理 7.1、注 7.2

- $\omega_j^2=-x^{12}x^{21}-\frac14(x^{11}-x^{22})^2=\varepsilon^2k_\infty+\Delta_1j^{-3/2}+O(j^{-3/2}|\hat e-\hat e_\infty|)+O(j^{-2})$：$x^{12}$、$x^{21}$ 的 $O(j^{-3/2})$ 误差乘 $\varepsilon$ 后为 $O(j^{-2})$，$\varepsilon\cdot\varepsilon r^k=O(j^{-3/2}|\hat e-\hat e_\infty|)+O(j^{-2})$。sympy（§4.5 [s6]）：$\omega_j$ 的 $j^{-1}$ 系数等于 $\Delta_1/(2c_\varepsilon\sqrt{k_\infty})$。$\arg\lambda^+_j-\omega_j\in\mathcal S^{-3/2}_1$（O3LB 引理 5.1(c) 的证明）。$L=\Delta_1/\sqrt{\kappa k_\infty}$，(7.2) 的三项代入无误。(L∞) 下命题 5.3 可用：平均矩阵 $\Lambda_j=I+\varepsilon\bar N+\langle E''\rangle$ 与 $e^{\rm sm}$ 无关，命题 5.3 的末段覆盖可数谱线。
- 渐近相位：两种规范的平均矩阵只差无迹对角 $O(j^{-1})$ 与 $O(j^{-3/2})$（§3.5），$\omega_j$ 只差 $O(j^{-3/2})$，相位差收敛；由 O3B 命题 D3(a)，$\Theta^{\rm nf}$ 是渐近相位。可数时用 O3LB 定理 7.1(a)(c)（图卡相位 $=\Theta+\vartheta+c_0$；$\Theta$ 为渐近相位当且仅当 $\vartheta$ 收敛）。转述准确。
- 注 7.2：$\Delta_1$ 的常数共轭不变性与规范不变性成立（§3.5）；三部分的分解正确。与 O3LB 注 7.6 的比较准确（该注经复核更正后的 $\Omega=0$ 线系数为 $-\frac{\sqrt{2\kappa}}4c_0$）。与 (M3) 的比较有一处转述不准，见 O3KR-04。「没有 $\pi$ 线时共振对的贡献也为零」正确。
- 复核人数值（§4.4）：两组新构型、四条链，$L$ 的实测与预言之差不超过 $3\times10^{-5}$。

### 3.10 §8

- 推论 8.1 的前提只列了「$e^{\rm sm}$ 满足 (R$_\Sigma$) 或 (R$_\eta$)」与 (C)，证明写「(K) 即定理 5.5 的假设」。但定理 5.5(i)（极限圆的链）还要求 (R$_\Sigma$) 与谱线有限（可数时另要 (C$_2$)，推论 6.1(b)）。按稿件自己的注 5.9，(R$_\eta$) 不能代替 (R$_\Sigma$)：[theorem_two] 型余项对任意 $\eta>0$ 都有 $\sup|e^{\rm sm}|\le\eta$ 的分解（把有限个首项移入 $t$），却（启发式与数值上）可破坏椭圆链的 $\ell^2$ 性。所以推论 8.1 照字面读会把定理 5.5(iv) 的表推广到它不覆盖的情形。§0 第 4 条 (iv) 的表也没有重复这些条件。见 O3KR-01。
- $\{2,3\}$ 的读法：每个前提的状态标注准确（A-JACOBI-RESONANCE `CONJ`，A-CLOSURE-DEFECT `NUM`，A-RESONANCE-FREQ-ARITH `THM`）。「没有 $\pi$ 线」「临界情形不出现」「A 路线型线表的平均相位没有 $\log n$ 项」都在「A 路线读法」与「定理 7.1 的条件」下陈述；$\cos\frac{|\Omega_\gamma|}2=\frac{2\gamma}{1+\gamma^2}>0$ 正确；A-JACOBI-RESONANCE 的求和范围是 $\gamma>1$，不含 $\gamma=1$（$\Omega_1=0$），故没有 $\Omega=0$ 线，$c_0=0$。「语料中没有任何记录为某个 $(\mathcal P,\sigma)$ 登记 $\pi$ 线」与复核人对 `records/audit_thirty/records.jsonl` 的检索一致。

## §4 证据

### 4.1 作者脚本的复跑与 §9 表的逐项比对

- 把 `library/evidence/route-c-o3-crit-check.py` 复制到 `reviewer-scratch/author-rerun/`（副本 sha256 `2b8c2d61…22bd`，与原件相同），以 `python3 -I` 原样运行：耗时 88.0 s，退出码 0。
- 输出 `author-rerun/rerun.out.txt`（158 行）与存档 `route-c-o3-crit-check.out.txt`（159 行）比对：前 157 行逐字节相同（两者前 157 行的 sha256 都是 `cdb462f5715f2a1308f592eb74780d90aad421c8a6eee5d41c6bbd06ad30fda8`）。只有末尾不同：计时行（88.0 s 对 85.1 s），以及存档另附的 `EXIT 0` 一行。这正是任务说明允许的差别。
- §9 表与输出逐项比对，全部一致：
  - [S]：sympy 全部为真；
  - [E]：88 例最大偏差 $2.665\times10^{-15}$；随机三线 $T_2=-1.3958$、$T_4=+1.1335$；
  - [Q]：12 例，例如 $-7.089815$、$-15.597594$；末例 $+8.507779$／$+8.507778$，「六位以上一致」成立；
  - [K]：12 种配置的增长率、变号数、包络、$\sum u^2$ 都与表中所引相同；$\sum_{j<10^5}u_j^2$ 与 $\sum_{j<10^6}u_j^2$ 之比在 $1.023$–$1.068$，即「2%–7%」；
  - [W]：Wronski 量在 $[0.9999477,1.0000961]$，表中写 $[0.99995,1.0001]$（四舍五入）；$w^c_*=5.3250$、$3.7730$；
  - [audit_three]：最后一个 $Q_j\ge0$ 的 $j$ 为 $10$，$Q_{10^6}/10^3=-7.0702$；
  - [L]：12 例与表中所引相同；
  - [C]：$4.9264$（$4.9438$），变号 $39$（$39.1$）；
  - [theorem_one]：$5.3161$、$5.3129$；$\eta^{(0)}_*$ 不在输出中，复核人复算为 $3.85\times10^{-4}$（§4.5 [s5]），与「约 $3.9\times10^{-4}$」一致；
  - [theorem_two]：$0.058$（$0.056$）、$0.224$（$0.224$）；
  - [Z]：$0.00000\sqrt j+19.3495$；$3.8557/3.8461/3.845\times10^5$；$5.0389/3.7832/4.4513\times10^5$；变号 $5$（$4.71$）；$r=1$ 的 $14.17963$、变号 $52$（$51.8$）。
- §0 与正文中引用的数（第 79、399 行的 $0.224$、$j^{-0.80}$；第 433 行「四组参数四至五位一致」引自 O3LB 的复核）与输出或 O3LB 复核记录一致。
- 判读上的两处保留：
  1. [C] 算的是 30 条线的有限谱线链，(C$_2$) 对它自动成立，它的两条链都直接落在定理 5.5(i)(ii)（谱线有限）之内。表中「$r=1$ ……在推论 6.1 的证明范围之外」与「椭圆侧的数值不依赖 (C$_2$)」的判读不准：有限截断的数值不能对 (C$_2$) 的必要性说任何话。见 O3KR-05。
  2. §9 开头说「链方程用 O2 (21) 的标量形式」推进；脚本实际用三项递推 $u_{j+1}=-(A_{j-1}u_{j-1}+B_ju_j)/A_j$。$B_j\approx-8j^2$ 与 $A_j+A_{j-1}$ 的 $O(j^2)$ 相消使 Wronski 量产生 $10^{-4}$ 量级的浮点漂移（存档 [W] 的 $[0.99995,1.0001]$ 即此）。复核人改用 O2 (21) 的一阶形式并以 $Q_j=\rho^2m_j+c+\Phi(a,a)_{m_j}$ 直接计算，Wronski 量在 $j=10^6$ 处偏离 1 不超过 $3\times10^{-6}$。这不影响任何结论，见 O3KR-08（可选）。

### 4.2 独立核验 (a)：命题 5.3 的直接重构（`checks/ind_averaging.py`）

方法与作者的 [E] 引擎完全不同：[E] 只计算稿件约化后的 $T_1$–$T_4$；复核人则从显式数列 $a_m$ 出发，按 O3U (19)–(21) 与 O3CL (9)(10)(13)(14)、(D3⁺) 的定义逐点构造 $g,h,\mathfrak w,\Pi,\Pi^{\rm a},\pi,\varrho^{\rm q},\varrho^{\rm lin},X^{\rm lin},F,E,G',L,\mathcal P=\int(S\Pi^{\rm a})^{\rm osc},\mu_j,\bar N,Y,E''$，然后以 $\cos^4$ 光滑窗（宽 $2W$，$W=0.02j_0$）数值平均 $jE''_j$ 与 $\sqrt j\varrho^{\rm lin}_j$，组成 $\mathcal D_{j_0}=S^{-1}\langle E''\rangle S+\varepsilon\langle\varrho^{\rm lin}\rangle\mathrm{Nil}(1)$、$k_{j_0}$、$\delta\mu_{j_0}$，以及与规范无关的 $\Delta_1:=j^{3/2}\bigl(\det X-\frac14(\mathrm{tr}X)^2-\varepsilon^2k_\infty\bigr)$。在 $j_0=10^5,4\times10^5,1.6\times10^6,6.4\times10^6$ 上按 $y_\infty+aj^{-1/2}+bj^{-1}$ 外推。同时逐点测量 O3CL 引理 5.3 的余项 $R_j=\widetilde M_j-(I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG^{\rm q}_j+E_j)$ 与第一次平均后的余项 $R''_j=\mathcal K_{j+1}^{-1}\widetilde M_j\mathcal K_j-(I+\varepsilon_j\bar N_j+E''_j)$。

构型（均为作者未用）：
- A：$\sigma=1.5$，$\lambda=0.8$，临界 $\pi$ 线，两个共振对（$0.8$、$\pi-0.8$；$1.25$、$\pi-1.25$）加一般线 $2.2$；$r=0,1$。
- B：$\sigma=0.3$，$\lambda=1.3$，相位 $0.4$ 的临界 $\pi$ 线，$\Omega=\frac\pi2$ 线，$\Omega=0$ 线（$c_0=0.5$），一般线 $1.9$；$e^{\rm str}$ 含 $\pi$ 频率（$\hat e^\pi_m=0.12+0.3m^{-1/2}$）、零频（$0.4$）与一般频率 $1.7$；$r=0,1$。
- C：$\sigma=2.5$，$\lambda=0.6$，$C_\pi<0$ 的临界 $\pi$ 线，相位使 $\mathfrak P<0$ 的共振对，$\Omega=\frac\pi2$ 线，$\Omega=\frac\pi3$ 线，$\hat e^\pi_m=-0.07+0.25m^{-0.3}$；$r=0,1$。
- D：$\sigma=0.8$，$\lambda=1.1$，非临界 $\pi$ 线（$C_\pi=0.55\sqrt{2\pi}\lambda$），两个共振对，$\Omega=0$ 线，$\hat e^\pi=0.2$。

结果（外推值／命题 5.3 与 (7.2) 的预言）：

| 链 | $\mathfrak P$ | $\mathsf D_{21}$ | $\mathsf D_{12}$ | 迹 | $k_1$ | $\mu_1$ | $\Delta_1$（临界时即 $\Delta^{(r)}$） |
|---|---|---|---|---|---|---|---|
| A, $r=0$ | $-0.022686$ | $+0.011343$／$+0.011343$ | $0$／$0$ | $-1.500000$／$-1.5$ | $-0.176309$／$-0.176309$ | $0$／$0$ | $-1.450131$／$-1.450131$ |
| A, $r=1$ | 同上 | $+0.011343$／同 | $0$／$0$ | $-1.500000$ | $+0.176309$／$+0.176309$ | $0$ | $+1.385795$／$+1.385795$ |
| B, $r=0$ | $-0.081793$ | $+0.040896$／$+0.040896$ | $-3.258617$／$-3.258617$ | $-1.500000$ | $-0.160577$／$-0.160577$ | $+0.026040$／$+0.026040$ | $-3.598669$／$-3.598667$ |
| B, $r=1$ | 同上 | $+0.040896$／同 | $-3.258617$／同 | $-1.500000$ | $+0.056419$／$+0.056419$ | $-0.026040$／同 | $+1.009708$／$+1.009713$ |
| C, $r=0$ | $-0.989992$ | $-0.494997$／$-0.494996$ | $0$ | $-1.499998$ | $+0.170132$／$+0.169257$ | $-0.032474$／$-0.032911$ | $+1.822487$／$+1.818530$ |
| C, $r=1$ | 同上 | $-0.494996$／同 | $0$ | $-1.499998$ | $-0.300026$／$-0.300901$ | $+0.032474$／$+0.032911$ | $-0.304458$／$-0.308415$ |
| D, $r=0$（$k_\infty=0.6975$） | $+0.173555$ | $-0.047728$／$-0.047728$ | $-1.654375$／同 | $-12.105703$／$-12.105703$ | $-0.126943$／同 | $+0.051290$／同 | $-6.243712$／同 |

- $\mathsf D_{21}$、$\mathsf D_{12}$、迹：最大偏差 $7.0\times10^{-7}$、$4.6\times10^{-9}$、$2.1\times10^{-6}$。
- C 构型 $k_1$、$\mu_1$、$\Delta_1$ 的偏差约 $9\times10^{-4}$、$4\times10^{-4}$、$4\times10^{-3}$，来自 $\hat e^\pi_m-\hat e^\pi_\infty\asymp m^{-0.3}$ 的慢收敛：外推基 $j^{-1/2},j^{-1}$ 抓不住 $j^{-0.3}$，所用窗口处残余的 $0.25(2j)^{-0.3}\approx0.002$–$0.004$ 与所见偏差同量级；这不是矛盾。
- 非临界的 D 构型确认了「命题 5.3 不要求临界」，迹 $-(\frac32+\frac\kappa4k_\infty)$ 在 $k_\infty\ne0$ 时也对。
- 余项：$\max j^{3/2}\lVert R_j\rVert$ 在 $j_0=10^5\to6.4\times10^6$ 上为 $8.67\to8.74$（A，$r=0$）、$27.06\to27.13$（B，$r=0$）、$8.59\to8.60$（C，$r=0$）等；$\max j^{3/2}\lVert R''_j\rVert$ 为 $21.1\to21.1$、$92.5\to93.1$、$19.9\to19.9$ 等，稳定。这与 §2.4 的「结构性余项逐点 $O(j^{-3/2})$」一致，支持 $\sum j^{1/4}\|\widehat R_j\|<\infty$ 与 $\sum j^{1/4}\|R''_j\|<\infty$。

### 4.3 独立核验 (b)(c)：临界链的类型、振幅与 Wronski 常数（`checks/ind_chain.py`、`ind_wronski_windows.py`、`ind_nearzero_long.py`、`ind_esm_tests.py`）

积分器：O2 (21) 的一阶形式 $y_j=y_{j-1}-(Q_j-z)x_j$、$x_{j+1}=x_j+y_j/A_j$，$Q_j=\rho^2m_j+c+\Phi(a,a)_{m_j}$ 直接计算（避免 $O(j^2)$ 相消），$P(0)$、$Q(0)$ 两解，Wronski 量 $A_n(u_nv_{n+1}-u_{n+1}v_n)\equiv1$ 作为精度控制。椭圆侧：以 Hann 窗（半宽 40）抹去链频率 $2\Omega_k$ 的快振荡，取零点，拟合 $\Theta(n_k)=an_k^{1/4}+b+cn_k^{-1/4}$，$\Delta_{\rm meas}=(a/4)^2$；包络取 $j^{5/8}|u|$ 的分窗极大；Wronski 常数由 $j^{5/8}u$、$j^{5/8}v$ 在拟合相位上的最小二乘系数 $(A,B)$ 求 $w=\mathfrak W/(A_uB_v-B_uA_v)$（与作者的极值比方法不同）。双曲侧：拟合 $\log|u_j|+\frac58\log j=aj^{1/4}+b+cj^{-1/4}$。

**(b) 新的临界链（$J=10^6$）.**

| 构型 | 类型 | $\Delta^{(r)}$ 预言 | 实测 | 其它 |
|---|---|---|---|---|
| A，$r=1$ | 椭圆 | $+1.38580$ | $\Delta_{\rm meas}=1.38584$；零点 32（预言 32.4） | 包络 $10.68/10.71/10.73/10.74$；$\sum u^2$：$98.83\to104.56$（$j\le10^5\to10^6$） |
| A，$r=0$ | 双曲 | $-1.45013$ | 增长率 $4.81730$（$4\sqrt{\lvert\Delta\rvert}=4.81686$，相对 $9\times10^{-5}$） | $10^4$ 后无变号 |
| B，$r=1$ | 椭圆 | $+1.00971$ | $1.00996$；零点 28（27.7） | 包络 $4808/4840/4856/4867$ |
| B，$r=0$ | 双曲 | $-3.59867$ | $7.58855$（$7.58806$，$6\times10^{-5}$） | — |
| C，$r=0$ | 椭圆 | $+1.81853$ | $1.82878$；零点 37（37.1） | $\hat e^\pi$ 按 $m^{-0.3}$ 收敛，有效 $\Delta_j$ 在拟合区间内由约 $1.87$ 降向 $1.832$（极限 $1.8185$），实测介于其间；包络 $1.160\to1.167$ |
| C，$r=1$ | 双曲 | $-0.30841$ | $2.19437$（$2.22140$，$-1.2\%$） | 同一慢收敛，有效 $|\Delta_j|$ 在拟合区间内由约 $0.27$ 增向极限 $0.308$ |

Wronski 常数（`ind_wronski_windows.py`，$J=4\times10^6$，分窗估计并按 $j^{-1/2}$ 外推）：

| 链 | $4\sqrt\Delta$ | 分窗估计（窗口中心 $8.8\times10^4\to2.8\times10^6$） | 外推 |
|---|---|---|---|
| 只有 $\pi$ 线，$\lambda=1$，$r=1$（作者 [W] 的对照） | $5.32534$ | $5.34855\to5.32944$ | $5.32535$ |
| A，$r=1$ | $4.70879$ | $4.74229\to4.71472$ | $4.70880$ |
| B，$r=1$ | $4.01938$ | $4.08727\to4.03129$ | $4.01918$ |

有限 $j$ 的偏差按 $j^{-1/2}$ 衰减，来源是 $n^{5/8}\mathfrak p_n\to\mathfrak p_\infty$ 的 $O(n^{-1/2})$ 修正。(5.7) 得到确认。

**(c) 对抗尝试.**
- **$\Delta$ 接近 0**（$\sigma=0.7$，$\lambda=1.1$，共振对加一般线，调 $\hat e^\pi$ 使 $\Delta^{(1)}=\pm0.04$）：$J=2\times10^6$ 时 $\Delta_{\rm meas}=0.0424$、双曲增长 $0.873$（预言 $0.800$），包络缓升。$J=10^7$ 的长链（`ind_nearzero_long.py`）显示这是前渐近交叉：相邻零点给出的局部 $\Delta$ 从 $0.104$（$j=2.6\times10^4$）单调降到 $0.0437$（$j=7.9\times10^6$），$\Delta_{\rm loc}-0.04$ 按 $j^{-1/2}$ 衰减（系数约 $10$，即下一阶 $j^{-3/2}$ 项）；双曲侧局部增长率 $0.44\to0.757$ 逼近 $0.8$。交叉尺度约为 $j\gg(q_0/4\Delta)^2$，$q_0$ 指 $(2,1)$ 元下一阶（$j^{-3/2}$）系数的量级（光滑链即 $Q_j=4\Delta\sqrt j+q_0+\cdots$ 的常数项，§9 [Z] 中 $q_0\approx19$）。与定理一致，没有矛盾；但说明 $|\Delta|$ 小时渐近区很远，见 O3KR-09（可选）。
- **$\hat e^\pi$ 慢收敛**（$\hat e^\pi_m=-0.05\pm0.6m^{-0.15}$，$s=0.15\le\frac14$，(E$^\pi$) 不成立）：椭圆链仍为极限圆（包络 $72.0\to67.2$ 或 $35.3\to36.6$，按 $\Delta_j^{-1/4}$ 漂移；$\sum u^2$ 收敛迹象），但拟合的 $\Delta_{\rm meas}$（$1.535$ 或 $2.304$）偏离极限值 $1.914$：相位多出 $j^{1/4-s}$ 型项，不再是 $4\sqrt\Delta j^{1/4}+{\rm const}$。这与定理只在 (E$^\pi$) 下陈述相位公式相符。双曲链的增长率 $5.07$ 或 $3.90$（极限 $4.52$），随 $j$ 向极限靠拢，符合「双曲半边不需要速率」（结论是对每个 $c_2<4\sqrt{|\Delta_\infty|}$ 终于成立）。
- **用共振对的相位切换类型**：两对等幅线，只改一条线的相位 $0\to\pi$，$\mathfrak P$ 由 $2.900$ 变为 $0.340$，链 $r=0$ 由椭圆（$\Delta=+3.368$，实测 $3.36796$）变为双曲（$\Delta=-1.170$，增长 $4.32870$／$4.32633$）。$\mathfrak P<0$ 的情形见构型 C。
- **三次共振与近 $\frac\pi2$ 对**：$\Omega_1+\Omega_2+\Omega_3=\pi$（$0.6+1.0+(\pi-1.6)$）加一对 $\frac\pi2\pm0.08$（这本身是精确共振对）：双曲 $4.62847$（$4.62800$），椭圆 $\Delta_{\rm meas}=2.20623$（$2.20626$）。三次共振不贡献，确认。
- **O2 命题 7.2 的指数型交错链本身**：$a_m=\alpha_m\exp(C(-1)^mm^{-1/2})$，$C=\sqrt{2\pi}\lambda$（临界）：$r=0$ 双曲 $5.32576$（$5.32534$），$r=1$ 椭圆 $\Delta_{\rm meas}=1.77294$（$1.77245$）。$\mathrm{def}(T_0)=(1,1)$ 的预言成立。（这条链初段 $a_1$ 很小，$P(0)$、$Q(0)$ 都被放大到 $10^8$ 量级而几乎平行，Wronski 量在浮点中失去精度，故此链不报 $w_*$。）
- **无结构余项**（`ind_esm_tests.py`）：给双曲链 $r=0$（$\Delta=-1.7725$）加 $-\eta(-1)^m$（$\eta>0$）：$\eta=0.05$ 仍双曲（$\Delta=-1.418$，增长 $4.76352$／$4.76313$）；$\eta=0.3$ 时链变为椭圆、极限圆（$\Delta=+0.3545$，实测 $0.35466$，$w=2.404$）。这说明定理 5.5(ii) 对无结构余项确实需要小性门槛（与 O3U 定理 B′(ii) 不同，后者不要求 $\eta$ 小）；必要门槛不超过 $|\Delta|/(2\sqrt2|C_\pi|)\approx0.25$，所证门槛 $3.9\times10^{-4}$ 偏保守但方向正确。§9 [theorem_one]「稳健性远超所证门槛」只对独立噪声成立，见 O3KR-07（可选）。椭圆链加满足 (R$_\Sigma$) 的独立噪声 $0.5\xi_mm^{-0.3}$：$\Delta_{\rm meas}=1.77223$（$1.77245$），包络恒定，$w=5.336$，与定理 5.5(i) 一致。

没有发现与定理 5.5 不符的数值。

### 4.4 独立核验 (d)：定理 7.1 的 $\log n$ 系数（`checks/ind_chain.py d`）

零点拟合 $\Theta(n_k)-\sqrt{\kappa k_\infty n_k}=L\log n_k+b+dn_k^{-1/2}$（另做首项系数也自由的拟合），$[2\times10^4,10^6]$：

| 构型 | 链 | $k_\infty$ | $L$ 实测 | 首项自由时 | $L$ 预言 (7.2) |
|---|---|---|---|---|---|
| d1：非临界 $\pi$ 线 $0.55\sqrt{2\pi}\lambda$，两个共振对，$\Omega=0$ 线 $c_0=0.3$，$\hat e^\pi=0.2$，$\sigma=0.8$，$\lambda=1.1$ | $r=0$ | $0.6975$ | $-0.95860$ | $-0.95859$（首项 $6.513280$ 与理论值相同） | $-0.95861$ |
| 同上 | $r=1$ | $0.6975$ | $-0.62934$ | $-0.62936$ | $-0.62934$ |
| d2：$C_\pi=-0.4\sqrt{2\pi}\lambda$，$\Omega=\frac\pi2$ 线，$\Omega=0$ 线 $c_0=-0.45$，一般线，$\hat e^\pi=-0.15$，$\sigma=2$，$\lambda=0.9$ | $r=0$ | $0.84$ | $+0.93680$ | $+0.93673$ | $+0.93683$ |
| 同上 | $r=1$ | $0.84$ | $+0.71859$ | $+0.71854$ | $+0.71861$ |

四例与 (7.2) 的差不超过 $3\times10^{-5}$；$\Omega=\frac\pi2$ 自配对、两个共振对、$c_0<0$、$C_\pi<0$、$\hat e^\pi<0$ 的符号都得到检验。

### 4.5 符号核对（`checks/ind_symbolic.py`）

- [s1] audit_four：$x^{-1/2}J_2,Y_2(4\sqrt\Delta x^{1/4})$ 满足 $(4x^2y')'+4\Delta\sqrt xy=0$（残差 $\le2.2\times10^{-16}$）；$x^{-1/2}I_2,K_2(4\sqrt{|\Delta|}x^{1/4})$ 满足 $\Delta<0$ 的方程（相对残差为机器精度）；Euler 情形 $\rho_{1,2}=-\frac12\pm\frac12\sqrt{1-q}$，和为 $-1$。
- [s2] 引理 5.1(b) 的展开（显式奇偶变量）：成立。
- [s3] 引理 5.2(b)、三次恒等式、$c_0$ 抵消：成立。
- [s4] 定理 4.1 的合成系统：见 §3.2。
- [s5] $\|S\|\|S^{-1}\|=\frac{3+\sqrt5}2$；[theorem_one] 的 $\eta_*=3.85\times10^{-4}$；$c_\varepsilon\sqrt{2/\kappa}=1/\sqrt2$；$2\sqrt\kappa\omega_c=4\sqrt\Delta$。
- [s6] 定理 7.1：$\omega_j$ 的 $j^{-1}$ 系数 $=\Delta_1/(2c_\varepsilon\sqrt{k_\infty})$。
- [s7] 注 5.9：$V^{-1}\mathrm{Nil}(\epsilon)V$ 的非对角耦合 $\epsilon/(2i\omega_c)$，$|a|=A/(2^{5/4}\omega_c)$，数值 $0.0560$、$0.2239$。

### 4.6 复核人文件清单

（sha256 见文末附表。）全部位于 `/home/user/work/o3h-review/reviewer-scratch/`：
- `route-c/reviews/route-c-o3-crit-adversarial-review.md`（本报告）；
- `author-rerun/route-c-o3-crit-check.py`（作者脚本副本）、`author-rerun/rerun.out.txt`、`author-rerun/rerun.err.txt`；
- `checks/excerpts_compare.py`、`checks/excerpts_compare.out.txt`；
- `checks/ind_averaging.py`、`checks/ind_averaging.out.txt`；
- `checks/ind_chain.py`、`checks/ind_chain_b.out.txt`、`checks/ind_chain_c.out.txt`、`checks/ind_chain_d.out.txt`；
- `checks/ind_wronski_windows.py`、`checks/ind_wronski_windows.out.txt`；
- `checks/ind_nearzero_long.py`、`checks/ind_nearzero_long.out.txt`；
- `checks/ind_esm_tests.py`、`checks/ind_esm_tests.out.txt`；
- `checks/ind_symbolic.py`、`checks/ind_symbolic.out.txt`。

（`checks/__pycache__/` 是 Python 导入 `ind_chain` 时自动生成的缓存，不是证据。）

## §5 逐条发现

分级：BLOCKER 指结论不成立或证明有不可修补的缺口；MAJOR 指证明缺少实质步骤或承重输入不当，但可修补；MINOR 指表述、常数、引用、转述、量词等方面的不准确，不影响主定理的结论；「可选」是建议。本次 **BLOCKER 0、MAJOR 0**。

### O3KR-01（MINOR）推论 8.1 与 §0 第 4 条 (iv) 没有带上定理 5.5(i) 的附加条件

- **位置.** 第 438、440 行（推论 8.1 及其证明）；第 63 行（§0 第 4 条 (iv) 的亏指数表）。
- **问题.**
  1. 推论 8.1 的前提写「$e^{\rm sm}$ 满足 (R$_\Sigma$) 或 (R$_\eta$)」与「一个满足 (C) 的谱线分解」，结论是「实际 $T_0$ 的亏指数由定理 5.5(iv) 的表给出（$\Delta^{(r)}\ne0$ 时）」，证明只写「(K) 即定理 5.5 的假设」。但 (K) 不是定理 5.5(i) 的全部假设：对 $\Delta^{(r)}>0$ 的链，定理 5.5(i) 还要求 (R$_\Sigma$) 与谱线有限；谱线可数时还要 (C$_2$)（推论 6.1(b)）。只有 (R$_\eta$)，或可数谱线而没有 (C$_2$) 时，极限圆一侧没有被证明。
  2. 按稿件自己的注 5.9 与 §9 [theorem_two]，(R$_\eta$) 不能代替 (R$_\Sigma$)：[theorem_two] 型交错共振余项对任意 $\eta>0$ 都有 $\sup|e^{\rm sm}|\le\eta$ 的分解（把有限个首项移入 $t$），却在启发式与数值上使椭圆链的包络按 $j^{\gamma}$ 增长，$\gamma>\frac18$ 时不在 $\ell^2$。所以推论 8.1 照字面读，可能把一条按 $\Delta^{(r)}>0$ 应判为极限圆、实际却是极限点的链也纳入。
  3. §0 第 4 条 (iv) 的表在「设 (K)」之下列出，也没有重复这些条件；正文定理 5.5(iv) 的括注（「椭圆侧满足 (i) 的条件、双曲侧满足 (ii) 的条件时」）是对的。
- **为何是问题.** 量词缺失。推论 8.1 是 `THM-COND` 的正式陈述，后续编号可能直接引用。（Library 先例：O3LB 复核 O3LR-03 对推论 8.1 漏写门槛定为 MINOR。）
- **建议的最小修改.** 推论 8.1 的前提改为：「对 $\Delta^{(r)}>0$ 的链，$e^{\rm sm}$ 满足 (R$_\Sigma$)，且谱线有限或满足 (C$_2$)；对 $\Delta^{(r)}<0$ 的链，$e^{\rm sm}$ 满足 (R$_\Sigma$)，或 $\eta<\eta^{(r)}_*$」；证明改为「由定理 5.5(i)(ii)(iv) 与推论 6.1」。§0 第 4 条 (iv) 句首加「在 (i)(ii) 各自的条件下」。

### O3KR-02（MINOR）§0 第 2 条 (ii) 的量词顺序与定理 4.1(ii) 不同

- **位置.** 第 48 行；对照第 196 行。
- **问题.** §0 写「存在解，对每个 $c_2<4\sqrt{|\Delta|}$ 有 $|W_n|\ge c_1e^{c_2n^{1/4}}$」（先存在、后任意）。定理 4.1(ii) 写「对每个 $c_2<4\sqrt{|\Delta|}$，存在 $j_4$、解 $W$ 与 $c_1$」（先任意、后存在），证明中 $j_4$ 随 $\tau$ 变。§0 第 4 条 (ii) 的「对每个 $z$ 有解满足 $|W_j|\ge c_1e^{c_2j^{1/4}}$，$c_2<4\sqrt{|\Delta^{(r)}|}$ 任意」也有同样的歧义。
- **为何是问题.** 摘要的量词强于定理。强形式其实成立（在 (K2) 下，锥中的解对一切 $j\ge j_4$ 留在锥中，逐点下界 $|\xi_{j+1}|\ge(\lambda^+_j-3\zeta_j)|\xi_j|$ 对任何更小的 $\tau$ 终于给出更好的增长率），但稿件没有写这一步。对极限点结论没有影响。
- **建议的最小修改.** §0 改为与定理一致的「对每个 $c_2<4\sqrt{|\Delta|}$ 存在解……」；或在定理 4.1 第 4 步末加一句：$\upsilon=0$ 时同一个解对一切 $c_2<4\sqrt{|\Delta|}$ 成立。

### O3KR-03（MINOR）两处记号与交叉引用

- **位置.** 第 138 行（§2 记号段）；第 230 行（注 4.2）。
- **问题.**
  1. 第 138 行写「$S$-标架中 $\Lambda^S_j-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+\langle E''\rangle^S_j$」。若 $k_j$ 是 (5.3) 的有效刚度，正确的余项是 $\mathcal D_j$（命题 5.3），而不是 $\langle E''\rangle^S_j$；照字面 $-\varepsilon_j\langle\varrho^{\rm lin}\rangle_j$ 被算了两次。若 $k_j$ 指 $1-\mu_j^2$，则又与 (5.3) 的 $k_j$ 冲突。
  2. 注 4.2 说「O3U、O3CL 平均步骤的结构性余项都是 $O(j^{-3/2})$（§5.2）」。这一逐点界是在定理 5.5 第 1、2 步（§5.3）论证的，§5.2 是命题 5.3。
- **为何是问题.** 记号前后不一致；交叉引用指错位置。数学不受影响。
- **建议的最小修改.** 第 138 行改为「$\Lambda^S_j-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+\mathcal D_j$（$k_j$、$\mathcal D_j$ 见命题 5.3）」；注 4.2 的「（§5.2）」改为「（定理 5.5 第 1、2 步）」。

### O3KR-04（MINOR）对 O3B §8.2 (M3) 的转述前后不一致

- **位置.** 第 73 行、第 433 行；对照第 97 行与 O3B 第 380 行。
- **问题.** O3B (M3) 原文只说：$C_\pi\ne0$ 时 $\langle\varrho+(S\Pi)^2\rangle$ 按 $J^{-1/2}$ 衰减，「若 $k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零，则 $\sum\varepsilon_j(k_j-k_\infty)$ 发散如 $\log n$」，没有写出任何系数。稿件第 97 行正确地说「没有给出系数」，第 73、433 行却说 (M3)「只写出 $k_1$ 的贡献 $\frac{c_\varepsilon k_1}{2\sqrt{k_\infty}}$」。
- **为何是问题.** 转述不准，且同一文件前后矛盾。
- **建议的最小修改.** 第 73、433 行改为「O3B (M3) 只指出 $k_1\ne0$ 时 $\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散，没有写系数；$k_1$ 单独给出的系数是 $\frac{c_\varepsilon k_1}{2\sqrt{k_\infty}}$，准确的系数还有……两项」。可顺带指出：(M3) 的推理本身不完整，因为 $L$ 可以在 $k_1\ne0$ 时为零（$c_\varepsilon k_1=\mathsf D_{21}-k_\infty\mathsf D_{12}$），也可以在 $k_1=0$ 时非零（只有 $\Omega=0$ 线）。

### O3KR-05（MINOR）§9 [C] 的判读越界

- **位置.** 第 461 行（§9 表 [C] 行的「实测」与「判读」两栏）。
- **问题.** [C] 算的是 30 条线的有限谱线链（作者脚本第 331–348 行）。(C$_2$) 对有限谱线自动成立，所以这条链的两半都直接落在定理 5.5(i)(ii)（谱线有限）之内。表中「$r=1$（……椭圆，在推论 6.1 的证明范围之外）」与「椭圆侧的数值不依赖 (C$_2$)（……与注 6.2 的启发式一致）」把有限截断的数值读成了关于可数谱线、关于 (C$_2$) 必要性的证据。
- **为何是问题.** 数值判读越过了它能支持的范围。O3CL 对其 [X] 组有同样的保留（「所算的是它的 29 线截断，(C) 对截断成立」）。
- **建议的最小修改.** 判读改为：「30 线截断是有限谱线链，(C$_2$) 自动成立；本组检验多谱线下判别量公式与双曲增长率（定理 5.5(ii)），椭圆一半同样在定理 5.5(i) 之内。有限截断的数值不能说明 (C$_2$) 对可数谱线是否必要。」

### O3KR-06（MINOR）§10 不完全符合替代路线库 §8 模板

- **位置.** 第 468–482 行。
- **问题.** 模板的「本次记录选择继续的路线与依据」「本次记录实际完成的证明或反证及其文件位置」两项没有单列（audit_one 行写了「（选择）」但没有写依据；「断点位置与目前最强的严格结论」列了结论，没有写文件位置）。被阻断的 audit_five、audit_six 只在 §2 说明理由，§10 没有出现。
- **为何是问题.** 提示词与共同执行规则要求按模板记录（同类问题见 O3LB 复核 O3LR-04）。
- **建议的最小修改.** 补两行：「本次记录选择 audit_one：只有它覆盖振荡谱线、共振对与可数谱线的双曲侧（§2）」；「本次记录完成：本文件 §3–§8（引理 3.1、定理 4.1、命题 5.3、定理 5.5、推论 5.6、5.7、6.1、定理 7.1、推论 8.1）」。再加一行「audit_five、audit_six 被阻断：audit_five 的 $V_j$ 条件数 $\asymp j^{1/4}$、$V_{j+1}^{-1}V_j-I$ 不可和；audit_six 的常数在临界点不一致」。

### O3KR-07（可选）注明 (R$_\eta$) 的小性门槛不是证明的副产物

- **位置.** 第 61、79 行，第 462 行（§9 [theorem_one]）。
- **问题.** 稿件写「双曲半边对小 $\eta$ 稳健」，[theorem_one] 判读「双曲半边的稳健性远超所证门槛」。复核人的对抗数值（§4.3）显示：在交错余项 $-\eta(-1)^m$ 下，$\eta=0.3$ 就把双曲链 $r=0$（$\Delta=-1.7725$）变成极限圆链（$\Delta=+0.3545$）。一般地，常数交错余项 $\eta(-1)^m$ 等价于把 $\hat e^\pi_\infty$ 移动 $\eta$，使两条链的 $\Delta^{(r)}$ 都移动 $-2\sqrt2\,C_\pi\eta$，所以某个与 $|\Delta|/|C_\pi|$ 同阶的门槛是必要的。这与 O3U 定理 B′(ii)（$C_\pi^2>2\pi\lambda^2$ 时对任意有界无结构余项成立）形成对照。
- **建议.** 在定理 5.5(ii) 后加一句：「门槛不可去掉：交错余项 $\eta(-1)^m$ 等价于把 $\hat e^\pi_\infty$ 移动 $\eta$，符号适当且 $|\eta|\ge|\Delta|/(2\sqrt2|C_\pi|)$ 时可改变链的类型；(5.8) 的门槛与此同阶于 $|\Delta|$，只是常数保守。」[theorem_one] 的判读改为「对独立噪声的稳健性远超所证门槛」。

### O3KR-08（可选）数值方法的描述与精度

- **位置.** 第 450 行（§9 开头）。
- **问题.** §9 说「链方程用 O2 (21) 的标量形式」推进；脚本实际用三项递推 $u_{j+1}=-(A_{j-1}u_{j-1}+B_ju_j)/A_j$。$B_j\approx-8j^2$ 与 $A_j+A_{j-1}$ 的相消使 Wronski 量在 $j\sim10^6$ 处漂移 $10^{-4}$ 量级（存档 [W] 的 $[0.99995,1.0001]$）。
- **建议.** 改写为「三项递推 O2 (5)」；或改用 O2 (21) 的一阶形式并以 $Q_j=\rho^2m_j+c+\Phi(a,a)_{m_j}$ 直接计算，复核人的实现使 Wronski 量偏离 1 不超过 $3\times10^{-6}$。

### O3KR-09（可选）小 $|\Delta|$ 时渐近区的位置

- **位置.** §9 [K] 的判读（「增长率的残差随 $|\Delta|$ 减小而增大」），注 5.8。
- **问题.** 复核人在 $\Delta^{(1)}=\pm0.04$ 的链上看到明显的前渐近交叉：局部 $\Delta$ 从 $0.104$ 单调降到 $j=7.9\times10^6$ 处的 $0.0437$，偏差按 $j^{-1/2}$ 衰减，系数约 $10$（来自 $(2,1)$ 元的下一阶 $j^{-3/2}$ 项）。渐近区大约从 $j\gg(q_0/4\Delta)^2$ 开始（$q_0$ 的含义见 §4.3）。这与定理一致，但说明 $|\Delta|$ 小时数值判读需要很长的链。
- **建议.** 在 §9 的判读或注 5.8 中加一句交叉尺度的说明；它也解释了 [K] 中残差随 $|\Delta|$ 增大的现象。

## §6 结论与对后续的建议

**结论.** 冻结稿的全部严格结论都成立：引理 3.1、定理 4.1、引理 5.1、5.2、命题 5.3、定理 5.5（含 (i) 的边界数据与 Wronski 常数 $4\sqrt\Delta$、(ii) 的门槛 (5.8) 与「不需要速率」、(iv) 的亏指数表）、推论 5.6、5.7、6.1、定理 7.1。任务说明点名的三处风险都已排除：
- 被复用的 O3CL 第 1–3 步、O3CL §5.5、O3LB 引理 5.1(a)(b) 与 7.2 的证明在 $k_\infty=0$ 时逐字成立（§2.3）；
- $\sum_jj^{1/4}\|\widehat R_j\|<\infty$ 的逐项来源成立：结构性余项逐点为 $O(j^{-3/2})$，无结构余项全部经 $(e^{\rm sm},t)\to(e^{\rm sm}+t,0)$ 进入 $U$，由 (R$_\Sigma$) 与 (H4′) 控制（§2.4，数值旁证见 §4.2）；
- O3B 的复用与在新标度下的改写正确（§2.5）。

复核人的独立数值从三个方向确认了显式公式：
- 由 O3CL 的定义直接构造并数值平均平均系统：$\mathsf D_{21}$、$\mathsf D_{12}$、迹的最大偏差为 $7.0\times10^{-7}$、$4.6\times10^{-9}$、$2.1\times10^{-6}$；
- 长链积分的类型、$j^{-5/8}$ 包络与 Wronski 常数：Wronski 常数的外推值与 $4\sqrt\Delta$ 的相对差不超过 $5\times10^{-5}$；
- $k_\infty>0$ 时的 $\log n$ 系数：与 (7.2) 之差不超过 $3\times10^{-5}$。

对抗尝试（$\Delta\approx0$、(E$^\pi$) 不成立的慢收敛、$\mathfrak P$ 变号、三次共振、O2 命题 7.2 的指数型链本身、交错与独立无结构余项）没有找到与定理 5.5 的严格陈述不符的数值。稿件对提示词预期的更正（两链可以类型不同，$|\xi|<1$ 时 $\mathrm{def}(T_0)=(1,1)$）准确。

发现均为 MINOR 或可选：
- 推论 8.1 与 §0 摘要的量词（O3KR-01、-02）；
- 两处记号与交叉引用（O3KR-03）；
- 对 O3B (M3) 的转述（O3KR-04）；
- §9 [C] 的判读（O3KR-05）；
- §10 模板（O3KR-06）；
- 三条可选建议（O3KR-07–09）。

**对处置的建议（只作建议，不改稿）.**
1. 优先处理 O3KR-01：把定理 5.5(i) 的附加条件 (R$_\Sigma$)、谱线有限或 (C$_2$) 写进推论 8.1 与 §0 第 4 条 (iv)。O3KR-02、-03、-04 是一两句话的文字修正。
2. O3KR-05、-06 涉及证据判读与模板合规，宜一并改。
3. O3KR-07 建议在定理 5.5(ii) 后注明小性门槛不可去掉（交错余项可以改变类型）。这能防止后续编号把 O3U 定理 B′(ii)「对任意有界无结构余项成立」误套到临界情形。
4. 处置若只改文字，按惯例做一次增量复核即可；若改动推论 8.1 的陈述，增量复核应核对新前提与定理 5.5、推论 6.1 的逐项对应。

**对后续研究的观察（不属于本稿的缺陷）.**
- $\Delta^{(r)}=0$：注 5.8 的 Euler 型启发式与作者 §9 [Z] 的数值一致；复核人 $\Delta=\pm0.04$ 的长链所见的交叉（§4.3）也与之相容。严格化需要两样东西：$(2,1)$ 元 $j^{-3/2}$ 项的显式系数（命题 5.3 的下一阶），以及 Euler 型离散 Levinson 引理。前者可沿用复核人 §4.2 的直接重构做数值核对。
- 可数谱线的椭圆半边：注 6.2 的慢谱线穿越估计（权 $|\nu|^{-1/6}$）是自然的下一步，可借用 O3LB 引理 3.2 的啁啾尾和技术。
- 无结构余项：临界椭圆半边的条件 (R$_\Sigma$) 与 (H3⁺) 之间的间隙（注 5.9）值得做成严格的反例命题；它与 O3LB 注 5.3 的备选任务是同一类问题。
- 小 $|\Delta|$ 的前渐近交叉（O3KR-09）提示：若将来用数值判读实际链的临界类型，需要 $j\gg(q_0/4\Delta)^2$ 的长度。

## 附表：复核人文件 sha256

路径相对于 `/home/user/work/o3h-review/reviewer-scratch/`；全部脚本以 `python3 -I` 运行，输出文件由对应脚本的标准输出重定向得到。

| 文件 | sha256 | 说明 |
|---|---|---|
| `author-rerun/route-c-o3-crit-check.py` | `2b8c2d61dfd243f9139612ad411448ecf6bdf65e9e20e9c1313e7748eb1422bd` | 作者脚本副本，与原件相同 |
| `author-rerun/rerun.out.txt` | `2e70590a1b44a0c953eee1f177e2d6379fd50a0cc8dc5ac90745a72cd48bbc32` | 复跑输出（158 行；前 157 行与存档逐字节相同） |
| `author-rerun/rerun.err.txt` | `418a5c17f33c70e99b0cc0a07fce69191489cfedc94164bfa903785777c5bd4b` | 标准错误为空，只记退出码 `EXIT=0` |
| `checks/excerpts_compare.py` | `e01b36518fb36336376fc82d2681f8d1547084732319014f4963265e06800634` | §2.1 |
| `checks/excerpts_compare.out.txt` | `11e33e72c34aad73053241ced478d7de8a9a2119614e4ff387870d20a2cb9615` | |
| `checks/ind_averaging.py` | `d8c05cd00e65e45b8d26c45393fb104b01d705606e33b102670d13a325a16e7b` | §4.2，核验 (a) |
| `checks/ind_averaging.out.txt` | `1d3f67f0428c317b486909ea291b84d5bfb38209d5931360e758ad93d78b805c` | |
| `checks/ind_chain.py` | `9767bd57e71dc5c03281e612f995eb2f86c58d07da2abfc18e7ddde545cd635c` | §4.3、§4.4，核验 (b)(c)(d)；一阶形式积分器 |
| `checks/ind_chain_b.out.txt` | `c758b566c796f337d5d806d4f5e4c1e3408f1a5b116552f6b6aef11517ab706f` | 参数 `b` |
| `checks/ind_chain_c.out.txt` | `e30ca6835ec3b4ab98e34fbb76ac64dd446adc34d523f48e43a23b0e8e6fbc4d` | 参数 `c` |
| `checks/ind_chain_d.out.txt` | `f1ebc79a55cb2f2b97c46f3c3f27b6eaf318913ffeac7409066ee53617ed03f3` | 参数 `d` |
| `checks/ind_wronski_windows.py` | `242156e5ac59970c236e0c8ab13f43440a82ef0912e7214cefa0bf658df251a6` | §4.3，Wronski 常数分窗外推 |
| `checks/ind_wronski_windows.out.txt` | `eec2a355474fcc3e93e250bb0d9ae286163a8642c17131c35219328753081e9d` | |
| `checks/ind_nearzero_long.py` | `9672ba6f10a22fdf216718e7fff3013b66187f15fd20225a071a5517e33826ae` | §4.3 (c)，$\Delta=\pm0.04$ 长链 |
| `checks/ind_nearzero_long.out.txt` | `0161a6294ada94745b88a405ac3fc13880e454de65ede8e857e43ceb6eac9696` | |
| `checks/ind_esm_tests.py` | `84eb084bf0be720eec8865ec258f13562e88e2ffe31be8179316b9b479a07a5c` | §4.3 (c)，无结构余项 |
| `checks/ind_esm_tests.out.txt` | `857f64059d18092d424172429efb03172ca8c5d6d117d43e0160406d5353b4a4` | |
| `checks/ind_symbolic.py` | `b2e7d833c43a043a216f598f3c8004cc286ec8e8cbad98876499cc909efe355d` | §4.5 |
| `checks/ind_symbolic.out.txt` | `ad823f53222cbd0c5c3c9e0c7336e35e7bc6588709090f143faf93487d1fd262` | |

`ind_wronski_windows.py`、`ind_nearzero_long.py`、`ind_esm_tests.py` 从 `ind_chain.py` 导入积分器；六个核验脚本都不导入、不复制作者脚本的代码。本报告不能包含自身的哈希，其 sha256 在定稿后计算，见复核人的最终回复。
