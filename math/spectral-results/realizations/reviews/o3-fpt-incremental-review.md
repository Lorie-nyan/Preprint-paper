# Route C O3F（一切有限 P 的半局部截断不相容定理）文字处置的最终独立增量复核报告

## §0 被审对象、哈希、复核方式与操作边界

**被审对象。** 本地子命题 O3-FINITE-P-TRUNCATION-OBSTRUCTION（O3F；Route C 计划 O3 的候选 (G)：把 O3S 定理 A 从 $\mathcal P=\{2\}$ 推广到一切有限 $\mathcal P\ne\varnothing$、$\sigma=\frac12$）在完整独立对抗复核（PASS，BLOCKER 0／MAJOR 0／MINOR 6＋可选 1，编号 O3FR-01…O3FR-07）之后所作的文字处置，以及随之改动的两份 README 首段、台账与预增量校验。本报告只复核，不修改任何被审文件，不开展新研究。下文「第 N 行」若无说明均指处置后正文的行号，「冻结稿第 N 行」指冻结稿行号。

**哈希（本人以 `sha256sum` 与自写脚本实测，均与任务所给一致）。**

| 文件（`library/` 下） | sha256 | 说明 |
|---|---|---|
| `route-c/proofs/route-c-o3-finite-p-truncation-obstruction.md` | `8357ed515bd717ac4c62f53c6fbe29a47aeed5de1de728c67f9ef2b22335c698` | 处置后正文（83 627 字节，577 个换行） |
| `route-c/evidence/route-c-o3-fpt-audited-draft.md` | `8744a7121792cb014af1a76683efdb0b2c07d181f8f1dd4557604abf7827d9c4` | 冻结稿（74 842 字节，551 个换行） |
| `route-c/reviews/route-c-o3-fpt-adversarial-review.md` | `5533868f0b8d458b1ae24e13f46a7d874a93f846156502439af5b910e5e52c58` | 完整复核原报告（474 个换行）；与 `full-reviewer-scratch/` 中的副本逐字节相同 |
| `route-c/reviews/route-c-o3-fpt-review-disposition.md` | `d096a2efa8b932913d756dfe0a42542c3055c3964c3d8dcac047e08b4ea6c1cd` | 处置文件（129 个换行） |
| `route-c/evidence/route-c-o3-fpt-preincremental-validation.json` | `a7c27e898b23abcb3338214ceb1f3eac209ba9e224f5602fa579f44063a5c832` | 作者的预增量机械校验，`result: PASS` |
| `route-c/evidence/route-c-o3-fpt-check.py` | `791ad492964fc07d70a16927f277d3a71e9574fe8afb2423a4b19d315a5b24ad` | 作者证据脚本（与完整复核时相同） |
| `route-c/evidence/route-c-o3-fpt-check.out.txt` | `f611f0736c59b19e3622518d00602b68a681d8dae3d8bfe2b0bab3fb7e98c093` | 作者输出（与完整复核时相同） |
| `route-c/evidence/route-c-o3-fpt-input-excerpts.json` | `1d651ecfcc0c3475cd549786ee760a4292b6987b96a89246ccee75c9fd5660a0` | 输入摘录（与完整复核时相同） |
| `route-c/evidence/route-c-o3-fpt-prior-artifacts.json` | `16ffd908d9c3a20d62c9a0a1e34e78c84dc58437b23d813253a6c07902998a40` | 轮前 452 个文件的 sha256 |
| `route-c/evidence/route-c-o3-fpt-prior-metadata.json` | `f1592b2dee120f6868bc3ec299966d53094d5580a79cae1a8e3fe312c1ce611a` | 轮前三个元数据文件的 base64 副本 |
| `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` | `4367e674…d71c1d`、`8eecdbed…38bfb9`、`557b73bd…95f5f9` | 处置后的导航与台账（全值见预增量校验 `post_disposition_sha256`，本人实测一致） |

`NCG-RH-audit_twenty_seven.zip` 的 sha256 为 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`；本人逐成员比较 zip 的 2469 个文件与 `input-corpus/`：缺失 0、不同 0、多出 0（`inc_zip.py`）。`input-corpus/90-INDEX.jsonl` 的 sha256 `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`，与摘录所记 `index_sha256` 一致。`git-head.txt` 为 `da86ba1b…`；`git-status.txt` 的 108 行全部在 `Library/` 下（三个元数据文件为已修改，其余为未跟踪的本地新增），与预增量校验记录的 `git_status` 一致（只多出校验文件本身）。完整复核人草稿区副本中 15 个文件的 sha256 与其报告 §4.4 所列逐一相符。

**复核方式。**
1. 差异：自写 `inc_diff.py`（`difflib.SequenceMatcher`，`autojunk=False`，行级加行内字符级）比较冻结稿与处置后正文，逐块对照处置文件 §2 与完整复核报告 §5 的原文（§2）；自写 `inc_pairs.py` 把 `disposition-tools/disposition_pairs.txt` 在内存中重新作用于冻结稿，核对结果与处置后正文逐字节相同；自写 `inc_struct.py` 比较式号、显示公式与陈述标题。
2. 范围：自写 `inc_scope.py` 把 library 快照逐文件与轮前清单比对，解码轮前元数据并检验 README 的后缀性质；自写 `inc_ledger.py` 对轮前与当前台账作结构化比较（§2、§5）。
3. 数学：对处置新写或改写的每一处数学陈述独立手推（部分矩的形式幂级数刻画、注 5.5 的固定代数 $\theta$、注 5.4 的新求和范围与误差、定理 A(ii) 的基点括注、注 6.1、Q-CONTROL 的 $\mathfrak B_N$、audit_six 的主部、路线 audit_seven 的量级估计），并以与作者脚本、完整复核人脚本都不共享代码的小脚本作数值抽查（§3）。
4. 证据：作者脚本复制到本人草稿区以 `python3 -I` 原样复跑并逐字节比对；§9 表、注 4.4 中改动过的数字与说明对照输出、脚本源码与独立复算（§4）。
5. 台账、导航与处置文件：逐字段对照正文；处置文件 §5 提示词中的记录 ID 对 audit_twenty_seven 索引与 91-SOURCES 逐一检索；对 O3U、A-JACOBI-RESONANCE、A-CLOSURE-DEFECT、A-RESONANCE-FREQ-ARITH、A-NO-COMMUTATION 的转述对照原文（§5）。

**操作边界（已遵守）。** 只在 `/home/user/work/o3e-review/incremental-scratch/` 写文件（脚本在 `scripts/`，输出在 `out/`，复跑副本在 `rerun/`）；未写 `/home/user/RH` 与快照其它任何位置；未做任何 git 操作；未联网；未运行 session_open.py；未分配 rev；未改正式语料。全部 Python 以 `python3 -I` 运行，脚本放在草稿区，以路径参数读取快照文件；作者脚本只在复制到草稿区后运行；`disposition-tools/` 中会写 `/home/user/RH` 的脚本一律未运行，只阅读，其中替换表由本人的只读脚本在内存中复算；`input-corpus/` 中的脚本一律未执行。作者脚本的复跑以后台命令运行，其标准输出已重定向到草稿区；工具在其自身的任务目录中另记了该命令的终端日志（只有一行用时），非本人脚本写入，不涉及快照与语料。环境：Python 3.13.16，numpy 2.5.3、mpmath 1.3.0、sympy 1.14.0（无 scipy）。本任务只有本复核人一位，未派生其它代理。

## §1 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 3／可选 4／信息 1。不需要再做增量复核**：三条 MINOR 只涉及台账两个字段中的同一句、处置文件理由与台账中对 O3U 引理 8.2 的转述、注 4.4 中一个数值规则的文字描述，都不改任何数学陈述、证明、式号或证据输出，处置人改写后以逐行差异即可核对。

要点：
- **哈希与范围。** 所列 sha256 全部与实测一致；zip 与 `input-corpus/` 逐成员相同。相对轮前 452 个文件只改了 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`，新增 10 个文件都是本次记录文件；两份 README 的旧文本是新文本的精确后缀；history 82→83，前 82 条不变；其余 20 个任务（含 O1、O2、O4）、其余 5 个原目标、其余顶层键都未改。证据脚本、输出、输入摘录与轮前快照都未改动（处置文件 §3 属实）。
- **差异对账。** 处置后正文相对冻结稿 33 处改动、最小改动行数 90，与申报一致；替换表 29 对在内存中复算得到逐字节相同的正文。每一处都对应 O3FR-01…O3FR-07 的处置或状态行、§10 audit_one、§11 的回填；没有删去证明步骤，没有削弱已证结论，没有加入未证断言（audit_seven 的量级估计标「未证」）；式号 (1)–(10)、28 个显示公式、全部陈述标题不变。只有两个正确的说明性括注未逐字申报（O3FI-07）。七条处置都解决了原报告 §5 所指的问题，措辞基本准确；处置新写的文字中，注 4.4 对最大间隙规则的描述在 $N=48$ 与脚本不符（O3FI-03），另有两处范围措辞可补（O3FI-06，可选）。
- **新增数学内容。** 本人独立重推：部分矩 $\mathfrak m_C(N)=x_C[G_C\prod_p(1-X_p)^{-1}]_{e(N)}$ 与「$G_C\in(\Pi)\iff\mathfrak m_C$ 有限支撑」（含对 (ii)(a) 括注「$H$ 为多项式」的引用）成立；注 5.5 的固定代数 $\theta$ 条件「对一切 $\xi$，$\beta_\xi=\xi/(\theta x_*)\notin\Gamma_{\mathcal P}$」正确且充分，引理 1.3(c) 的前提（$\beta_\xi$ 代数、指数界 $\log_2N+O(1)$）到位，条件对每个 $\xi$ 都不可省；注 5.4 的新求和范围与误差 $O(y^2N^{-3}(\log N)^{\vert\mathcal P\vert})$ 正确，$n>N^3$ 的精确项确被第三条的粗界覆盖；定理 A(ii) 的基点括注、注 6.1 的「除 $N=1$ 外」、Q-CONTROL 的 $\mathfrak B_N$ 描述（需「$N$ 充分大」，O3FI-06）、audit_six 的主部都成立；audit_seven 的机制、输入、损失表述诚实，计数改为三条符合共同执行规则。数值抽查（精确有理数、sympy、mpmath 闭式相干态、独立 Lanczos）都与正文一致。
- **证据。** 作者脚本以 `python3 -I` 原样复跑（95.0 s），输出与库内逐字节一致；[A] 的 $\sqrt{n+1}$ 归一化由源码确认，独立 Lanczos 复算得 $/\sqrt n$ 为 $1.3210$、$/\sqrt{n+1}$ 为 $1.3186$（$n=276$）；[K] 的间距 $3\sim12$／$3\sim5$、[S] 的「不衰减」、[B] 的 $3^{12}$／$2^{19}$ 与 $3^{53}$／$2^{84}$ 都与输出或独立复算一致。
- **台账、导航与处置文件。** README 两段与正文一致；台账的量词大体准确，(ii)(b) 的范围、(ii)(d) 与 $\theta_{\mathsf V}$ 像未判定、「对一切有限 P」的表述都在，但 `scope`／`resolved_scope` 的 (2)(c) 末句漏了「在 (b) 的范围内」（O3FI-01）；(b′) 的理由在处置文件与台账中略去了 O3U 引理 8.2 的前提（O3FI-02）；z1_followups 新增四条与上一子命题条目的关系表述准确。处置文件 §5 提示词所列 19 个记录 ID 与 3 个 CLASSIC 名全部存在，对现状与 (b′) 背景的转述与原文一致、状态标注准确，约束段与本次记录提示词一致；对精确共振对的要求宜提及 O3U 推论 7.3（O3FI-04，可选）。申报的待回填项都只是占位，清单基本完整（另宜一并回填原目标 `audit_files` 与正文 §10 audit_one，O3FI-08）。
- **MINOR 三条：** O3FI-01（台账 (2)(c) 缺范围限定，O3FR-05(5) 未同步）；O3FI-02（(b′) 理由与 `remaining_gap`／`next_task_reason` 略去 O3U 引理 8.2 的前提，来源标注不一）；O3FI-03（注 4.4 与处置表对最大间隙规则的描述在 $N=48$ 与脚本不符）。

## §2 范围与差异对账

### 2.1 Library 快照范围

本人脚本 `inc_scope.py`：
- 轮前清单 452 条与快照逐条比对：改动 3（`README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`），缺失 0；
- 新增 10 个文件，恰为本次记录文件：正文、`evidence/route-c-o3-fpt-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, prior-artifacts.json, prior-metadata.json, preincremental-validation.json}`、完整复核原报告、处置文件；
- 轮前元数据 base64 解码后的 sha256 与所记及轮前清单一致；
- 两份 README 的旧文本都是新文本的精确后缀（`README.md` 前置 2 095 字节，`route-c/proofs/README.md` 前置 1 093 字节，各为一个新的首段）；
- 证据脚本、输出、输入摘录与轮前快照的 sha256 与完整复核报告 §2.1 所记相同，**处置文件 §3「证据脚本、输出与输入摘录都未改动」属实**。

### 2.2 台账范围

本人脚本 `inc_ledger.py` 对轮前（由 prior-metadata 解码）与当前台账作结构化比较，共 40 处差异，全部落在允许范围内：
- `tasks[O3]`：`resolved_scope`、`remaining_gap`、`next_action`、`full_audit_result`、`full_scope_coverage.decision` 改写；`proof_files`（+1）、`audit_files`（+1）、`evidence_files`（+7）、`audit_disposition_files`（+1）、`completed_subclaims`（+1，O3F）、`z1_followups`（+4）只追加，前缀不变；`status` 仍为 `partially_proved`，`full_scope_coverage.status` 仍为 `not_covered_conditional_only`，`formal_index_status_unchanged` 仍为 `OPEN`；
- `original_goals[2]`（UNVER-C-PROLATE-REALIZATION）：`local_resolution_note` 改写，`proof_files`、`audit_files` 各追加一项；`baseline_status: OPEN`、`local_resolution: partially_resolved`、`resolved_components`、`task_ids` 不变；
- `local_research`：`current_subclaim`、`incremental_review`（PASS→`not_yet_run`）、`next_task_reason`、`round_started_by`、`next_round_decided_by` 改写，`previous_subclaims_this_task` 追加 O3S；
- `history`：82→83 条，前 82 条逐项相同；
- 其余 20 个任务（含 O1、O2、O4）、其余 5 个原目标、其余顶层键（含 `recommended_next_task: "O3"`、`baseline`、`current_delivery` 等）逐项不变。

### 2.3 正文与冻结稿的差异

本人 `inc_diff.py` 给出 33 个非相等的行级块，冻结稿一侧 32 行、处置后一侧 58 行，合计 90，与处置文件 §2 末段「33 处改动，最小改动行数为 90」一致（预增量校验的 100 行是 `unified_diff` 默认计法）。`inc_pairs.py` 把替换表的 29 对在内存中依次作用于冻结稿：每个旧文本恰出现一次，结果与处置后正文逐字节相同（sha256 `8357ed51…`）。逐块对照如下（「新」指处置后行号）。

| # | 新行 | 改动内容（摘要） | 对应处置 | 判断 |
|---|---|---|---|---|
| 1 | 3 | 状态行：完整复核 PASS、最终增量复核待做 | 回填 | 申报的占位 |
| 2 | 14 | 导言「部分矩…」补「在定理 A(ii)(b) 的范围内」 | O3FR-05(5) | 准确 |
| 3 | 38 | 定理 A(ii) 基点括注：$\gamma\in\Gamma_{\mathcal P}$（与分量最小的基点相比时 $\in\mathbb N_{\mathcal P}$）、Laurent 环单位、比值只差 $\Gamma_{\mathcal P}$ 因子 | O3FR-03(1) | 准确（§3.4） |
| 4 | 42 | (ii)(c)「差额在 (b) 的范围内由部分矩排除」 | O3FR-05(5) | 准确 |
| 5 | 69 | §0 未证断点限定为阿基米德规范下的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ | O3FR-05(4) | 准确（命题 7.1 末句正是这一范围） |
| 6 | 133 | §1.2：O3S 注 3.4→注 3.5（系数表示） | O3FR-05(1) | 准确（O3S 第 197、199 行） |
| 7 | 135–137 | §1.2 补「引理 4.3 证明中的尾项的一致界」「推论 D(d)(e) 的论证」 | O3FR-05(1) | 准确（O3S 第 236–238、294 行） |
| 8 | 139 | 「O3S 引理 4.3（其尾项一致界除外）…重写」 | O3FR-05(1) | 准确 |
| 9 | 161 | §1.3 证明清单补「含引理 5.2 后的部分矩刻画」 | O3FR-03(3) | 准确 |
| 10 | 173 | §1.4 O3S 行同步（去注 3.4，补尾项一致界） | O3FR-05(1) | 准确，与 §1.2 一致 |
| 11 | 207 | 路线表新增 audit_seven（压缩波包） | O3FR-04 | 机制、输入、损失表述诚实（§3.8） |
| 12 | 209 | 路线计数改为三条（audit_one、audit_two、audit_seven），删「不足三条」一句 | O3FR-04 | 合规（§3.8） |
| 13 | 211 | 「选 audit_one 的理由」补 audit_seven 的比较 | O3FR-04 | 准确 |
| 14 | 213 | audit_six 说明：$S\chi_N$ 主部 $2\pi\theta y^2\Psi^{\rm ev}_\alpha$，两侧同号 | O3FR-07(4) | 准确（§3.6）；括注「$x\approx y$ 处…由偶性同号」为处置表未逐字写出的说明，正确（O3FI-07） |
| 15 | 218 | Q-CONTROL 的 $\vert\mathcal P\vert=1$ 描述 | O3FR-05(3) | 准确（§3.5）；括注「引理 1.3 平凡：$\vert\log\gamma\vert\ge\log p$」为处置表未逐字写出的补充，正确（O3FI-07）；「至多 $\vert\Xi\vert$ 个区间」宜补「$N$ 充分大时」（O3FI-06 第 1 项） |
| 16 | 222 | Q-CONTROL 主频改按 $\sqrt{n+1}$ | O3FR-02(2) | 与脚本一致 |
| 17 | 319 | 注 4.4：最大间隙规则、渐近区之前、间距 $3\sim12$／$3\sim5$、舍入水平 | O3FR-02(1) | 数字与输出一致；规则的文字描述与 $N=48$ 的实际取值不符，见 O3FI-03 |
| 18 | 350–351 | 引理 5.2 后新增部分矩的形式幂级数刻画 | O3FR-03(3) | 正确（§3.1） |
| 19 | 411–413 | 注 5.4 精确项只对 $n\le N^3$ 求和，误差 $O(y^2N^{-3}(\log N)^{\vert\mathcal P\vert})$ | O3FR-06 | 正确（§3.3） |
| 20 | 422 | 注 5.5：一般 $x_*$ 的独立核对；固定 $\theta$ 不能自动避开；逐 $N$ 重选；固定代数 $\theta$ 的替代 | O3FR-01、O3FR-07(2) | 正确（§3.2）；数值说明见 O3FI-08 第 1 项 |
| 21 | 433 | 推论 D(e) 写出两种交换概念 | O3FR-05(2) | 准确（A-NO-COMMUTATION 的 Lemma C 确为核／分布意义；O3S §0 第 5(e) 条用「极大定义域层面」） |
| 22 | 436 | 注 6.1「除 $N=1$ 外全为零」，放大判据「只在大高度 $N$ 检测」 | O3FR-03(2) | 正确（§3.5） |
| 23 | 440 | 注 6.2 补「更多的高度族」 | O3FR-07(3) | 准确（建议性，标「本文件不做」） |
| 24 | 479 | §9 [A]：$\{2,3\}$ 按 $\sqrt{n+1}$、标签仍写 `/sqrt n`、按 $\sqrt n$ 为 $1.3210$ | O3FR-02(2) | 与脚本及独立复算一致（§4.3） |
| 25 | 483 | §9 [S]「不衰减」 | O3FR-07(1) | 与输出一致 |
| 26 | 489 | §9 [K] 加注渐近区之前 | O3FR-02(1) | 准确 |
| 27 | 491 | §9 [B]「前者来自 $3^{12}$ 与 $2^{19}$」 | O3FR-07(1) | 与独立复算一致（§4.3） |
| 28 | 502 | §10 断点限定为阿基米德规范下的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ | O3FR-05(4) | 准确 |
| 29 | 518–519 | §10 audit_one「已检验到哪步」「下一步」 | 回填；O3FR-07(3) | 准确；回填时按 O3S 先例宜一并写入增量复核结果（O3FI-08 第 3 项） |
| 30 | 529–536 | §10 新增路线 audit_seven 条目 | O3FR-04 | 基本准确；「不用 Baker」需限定，见 O3FI-06 第 2 项 |
| 31 | 543 | §10「本次记录选择」补 audit_two、audit_seven 所需的新估计 | O3FR-04 | 准确 |
| 32 | 564 | §11 复核摘要 | 回填 | 与原报告一致 |
| 33 | 566–577 | §11 处置摘要与「最终独立增量复核：待做」 | 回填 | 与 §2 表一致；末行为申报的占位 |

**式号与陈述。** 式号 (1)–(10) 的位置与内容不变，28 个显示公式逐一相同，20 个陈述标题与 17 个节标题相同（`inc_struct.py`）。没有删去任何证明步骤：被删的文字只有「必须」（注 5.5）、「全部」（注 6.1）、「退化为…空集附近的有限集」（Q-CONTROL）、audit_six 主部式的旧写法、「适用路线不足三条…」一句与「（待复核）」类状态字样，每一处都被更准确的文字取代。定理、引理、命题、推论的结论未变；没有削弱已证结论。新增的数学内容（部分矩刻画、固定代数 $\theta$、注 5.4 的误差项）都附有正文内的推导或明确的引用，本人重推成立（§3）；audit_seven 行中的量级估计标明「量级估计，未证」，不承重。**没有未申报的数学改动**；只有第 14、15 块中两个正确的说明性括注未在处置表中逐字写出（归入 O3FI-07，可选）。

### 2.4 逐条处置的评估（对照完整复核报告 §5 原文）

- **O3FR-01（注 5.5 末句）——充分、准确。** 原报告指出「必须对每个 $N$ 重选 $\theta$」言过其实，建议改为「固定的 $\theta$ 不能自动避开…也可固定一个代数数 $\theta\notin\Gamma_{\mathcal P}\cdot\{x_{C'}/x_C\}$ 并用引理 1.3(c)」。处置后的条件「对一切 $\xi\in\Xi$，$\beta_\xi=\xi/(\theta x_*)\notin\Gamma_{\mathcal P}$」与原建议等价（$\theta\notin(\xi/x_*)\Gamma_{\mathcal P}$），并保留了「重选 $\theta$ 也适用于超越比值类」的说明，未把替代做法推广到超越比值类或 $\Xi_N$（§3.2）。
- **O3FR-02（注 4.4 与 §9 [A]）——基本充分，带一处新的不准确。** (2) $\sqrt{n+1}$ 的注明在 §9 [A] 与 Q-CONTROL 都已写入，与源码、输出和独立复算一致（§4.2）。(1)「坏集外」已删，改为「渐近区之前、$\mathfrak B_N$ 覆盖整个区间、演示机制」，准确；但新写的规则描述在 $N=48$ 与脚本不符（O3FI-03）。
- **O3FR-03（基点因子、注 6.1、可选的形式幂级数刻画）——充分、准确，可选部分也已采纳并附证明。** 括注改为 $\gamma\in\Gamma_{\mathcal P}$ 并说明与最小基点比较时在 $\mathbb N_{\mathcal P}$ 中、为 Laurent 单位、比值只差 $\Gamma_{\mathcal P}$ 因子（§3.4）；注 6.1 改为「除 $N=1$ 外」（§3.5）；引理 5.2 后的刻画正确（§3.1）。
- **O3FR-04（路线 audit_seven）——充分。** 路线表与 §10 都补了 audit_seven，写明机制、输入、域条件、损失与下一步，量级估计标「未证」，计数改为三条（§3.8）；§10 一处「不用 Baker」需限定（O3FI-06 第 2 项，可选）。
- **O3FR-05（复用清单、引用与五处措辞）——正文充分、准确；台账未完全同步。** (1) §1.2、§1.4 的复用清单与 O3S 原文（注 3.5、第 236–238 行的尾项一致界、推论 D(d)(e)）一致；(2) 推论 D(e) 写出两种交换概念，转述准确（§3.7）；(3) Q-CONTROL 改写准确（宜补「$N$ 充分大时」，O3FI-06 第 1 项）；(4) §0、§10 限定为阿基米德规范下的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$（台账与 README 的数值句未同步，O3FI-05）；(5) 导言与 (ii)(c) 补了范围限定（台账 `scope`／`resolved_scope` 的同一句未同步，O3FI-01）。
- **O3FR-06（注 5.4 精确项的求和范围）——充分、准确。** 改为对 $n\le N^3$ 求和并给出误差 $O(y^2N^{-3}(\log N)^{|\mathcal P|})$，注明 $n>N^3$ 的精确项含在第三条的粗界中，计两次的问题消除（§3.3）。
- **O3FR-07（可选四项）——全部采纳，准确。** [S]「不衰减」、[B] 第一个数的来源与输出一致；注 5.5 一般 $x_*$ 的数值说明与原报告一致（偏差最大 $1.9\times10^{-6}$，O3FI-08 第 1 项）；注 6.2 与 §10 补「更多的高度族」，标「本文件不做」；audit_six 的主部式改正（§3.6）。

## §3 新增数学内容的独立重推

下文逐处重推处置新写或改写的数学陈述；「✓」表示本人独立推出同一结论。数值抽查脚本 `inc_algebra.py`（精确有理数与 sympy）与 `inc_xpic.py`（mpmath 40 位，闭式相干态，不用 Hermite 递推）都不与作者脚本或完整复核人脚本共享代码。

### 3.1 引理 5.2 后的部分矩刻画（第 351 行）

设 $q_i=x_i/x_C\in\mathbb N_{\mathcal P}$（基点的选取保证这一点），则 $G_C$ 是多项式，$[G_C]_e=\sum_{i:\,e(q_i)=e}a_iq_i$。对 $N\in\mathbb N_{\mathcal P}$，$q_i\mid N\iff e(q_i)\le e(N)$（分量序），故由 (9)
$$\mathfrak m_C(N)=x_C\sum_{e\le e(N)}[G_C]_e .$$
另一方面，在形式幂级数环 $\mathbb C[[X]]$ 中 $\prod_p(1-X_p)^{-1}=\sum_{e\in\mathbb N_0^{\mathcal P}}X^e$，乘以多项式 $G_C$ 后 $X^{e}$ 的系数是 $\sum_{e'+e''=e}[G_C]_{e'}=\sum_{e'\le e}[G_C]_{e'}$（只因 $G_C$ 的指数都非负）。两式相同 ✓。$e:\mathbb N_{\mathcal P}\to\mathbb N_0^{\mathcal P}$ 是双射，$x_C>0$，故「$\mathfrak m_C$ 只在有限个 $N$ 上非零」等价于「$F:=G_C\prod_p(1-X_p)^{-1}$ 是多项式」。
- 若 $G_C\in(\Pi)$（Laurent 环中），写 $G_C=\Pi H$。由定理 A(ii)(a) 的括注，$H$ 是多项式（本人重推：$H=X^{e}H_0$，$H_0$ 多项式且不被任何 $X_q$ 整除；若某 $e_q<0$，则 $X^{e^-}G_C=X^{e+e^-}\Pi H_0$ 的左端被 $X_q$ 整除而右端不被整除——$X_q$ 是多项式环的素元，不整除 $\Pi$（$\Pi|_{X_q=0}\ne0$）也不整除 $H_0$——矛盾）✓。于是 $F=\Pi H\cdot\Pi^{-1}=H$，$\mathfrak m_C(N)=x_C[H]_{e(N)}$，有限支撑 ✓。
- 反之 $F=H$ 为多项式时 $G_C=F\cdot\Pi=\Pi H$ ✓。

引用「定理 A(ii)(a) 的括注」恰是所需的那一步（Laurent 环中的整除对多项式 $G_C$ 等价于多项式环中的整除，即商为多项式）✓。这一刻画与引理 5.1(c)、引理 5.2 一致：引理 5.2 的 $N_K=p^K\prod_{q\ne p}q^{(f_0)_q}$ 是一族明确的非零高度。数值（`inc_algebra.py` (a)）：$\mathcal P=\{2,3\}$、$\{2,3,5\}$ 各 40 个随机 $G_C$、全部 $e\in\{0,\dots,6\}^{\mathcal P}$，等式逐一成立（1 960 与 13 720 对，精确有理数）；$G=\Pi H$（随机 $H$）时 $\mathfrak m_C(N)=x_C[H]_{e(N)}$ 逐一成立；$G=\Pi H+1$ 时沿引理 5.2 的 $N_K$ 恒得 $x_Cb_{f_0}\ne0$ ✓。

### 3.2 注 5.5 的固定代数 $\theta$（第 422 行）

$y=Nx_*$，$\gamma=n/N\in\Gamma_{\mathcal P}$，$\beta_\xi=\xi/(\theta x_*)$：$\theta y\,|\gamma\beta_\xi-1|=\theta Nx_*\,|\frac nN\frac{\xi}{\theta x_*}-1|=|n\xi-\theta y|$ ✓。
- **代数性。** 「单个跳点」时 $\Xi=\{x_*\}$，$\beta=1/\theta$；「只含代数比值类」时 $\xi/x_*=q_i\,x_{C'}/x_C$ 为代数数。故 $\theta$ 代数即保证每个 $\beta_\xi>0$ 为代数数，引理 1.3(c) 的前提（代数、$\notin\Gamma_{\mathcal P}$）逐项满足 ✓。
- **指数界与分离。** $\gamma\beta_\xi\in[\frac14,4]$ 时 $n\le4N/\beta_\xi$，$\|e(\gamma)\|_\infty\le\max(\log_2(4N/\beta_\xi),\log_2N)=\log_2N+O(1)$；由中值定理 $|\gamma\beta_\xi-1|\ge|\log(\gamma\beta_\xi)|/4$，引理 1.3(c) 给 $|n\xi-\theta y|>\theta y\,(C\log N)^{-C_{\mathcal P,\beta_\xi}}/4\ge r_N$（$N$ 大）；$\gamma\beta_\xi\notin[\frac14,4]$ 时 $\ge\frac34\theta y\ge r_N$ ✓。$\Xi$ 有限，取常数的最大者。于是对一切大 $N$，$\theta\notin\mathfrak B_N$，引理 4.3(c)(e) 的 Fourier 侧前提成立，而直接侧的分离不受影响 ✓。这与定理 A(ii)(b) 第二条（直接侧代数比值类）的处理一一对应，「同样处理」的说法准确。
- **条件的必要性与充分性。** 条件对每个 $\xi$ 都必须检查：若某 $\beta_\xi\in\Gamma_{\mathcal P}$，则 $N/\beta_\xi\in\mathbb N_{\mathcal P}$ 时 $n=N/\beta_\xi$ 给出精确命中 $n\xi=\theta y$（注 5.5 的抵消机制）。本人数值（`inc_xpic.py` (4)）：$\theta=1/\sqrt2$、$\Xi=\{1\}$ 时，对 $N=2^K,3^K,6^K$（$\log_2N\le240$）Fourier 侧间隙与 $r_N$ 之比由 $\log_2N=20$ 起 $>10$ 并迅速增长，相对间隙 $0.0068\to0.0026$ 缓慢下降，与 $(\log N)^{-C}$ 型下界相容；$\theta=\frac34\in\Gamma_{\{2,3\}}$ 时 $N=2^{10}$ 精确命中；$\theta=1/\sqrt2$ 而 $\Xi\ni\sqrt2$ 时 $\beta=2\in\Gamma_{\mathcal P}$，同样精确命中——说明「对一切 $\xi\in\Xi$」不可省。
- **存在性**（正文未写，属显然）：$\bigcup_{\xi}(\xi/x_*)\Gamma_{\mathcal P}$ 含于数域 $K=\mathbb Q(\xi/x_*:\xi\in\Xi)$，取次数大于 $[K:\mathbb Q]$ 的代数数 $\theta\in[\frac35,\frac9{10}]$（如 $\frac34\,2^{1/d}$，$d>[K:\mathbb Q]$，$d\ge4$）即可；$\Xi=\{x_*\}$ 时任一无理代数数都行。
- 范围限定准确：没有声称固定 $\theta$ 适用于超越比值类或注 5.4 的随 $N$ 增长的 $\Xi_N$；「重选 $\theta$（只需计数与测度，也适用于超越比值类）」与引理 4.3(a) 一致（测度界与 $\Xi$ 中点的算术性质无关）✓。「固定的 $\theta$ 不能像 O3S 那样自动避开」也准确：固定 $\theta$ 需要引理 1.3(c)（Baker），而 O3S 中任一 $\theta_*\in(\frac12,1)$ 都行。

### 3.3 注 5.4 的新求和范围与误差（第 411–415 行）

对 $n\le N^3$，$\xi=\lambda/n$，$y/\xi=Nn\in\mathbb N_{\mathcal P}$，$\iota_N(\xi)=1$；由引理 4.3(c)，链 $r$ 的导数部分合计
$$\sum_{n\le N^3}\Bigl(\frac\lambda n\Bigr)^2\cdot Nn\cdot\tfrac12(\Psi^{\rm ev}_\alpha)'(y)=\tfrac12\lambda^2N(\Psi^{\rm ev}_\alpha)'(y)\sum_{n\le N^3}n^{-1}=\tfrac12\lambda\,y(\Psi^{\rm ev}_\alpha)'(y)\sum_{n\le N^3}n^{-1}\quad(\lambda N=y)\ \checkmark .$$
尾和：按二进分组 $\sum_{n\in\mathbb N_{\mathcal P},\,n>X}n^{-1}\le\sum_{j\ge0}A_{\mathcal P}(2^{j+1}X)/(2^jX)=O((\log X)^{|\mathcal P|}/X)$，取 $X=N^3$；$|y(\Psi^{\rm ev}_\alpha)'(y)|\le2^{1/4}2\pi\,y^2(1+o(1))$，故误差为 $O(y^2N^{-3}(\log N)^{|\mathcal P|})=O(N^{-1}(\log N)^{|\mathcal P|})=o(1)$ ✓（真实阶为 $(\log X)^{|\mathcal P|-1}/X$，所写的界更粗而正确；数值 `inc_algebra.py` (e)：$\mathcal P=\{2\},\{2,3\},\{2,3,5\}$、$X=10^3,10^6,10^9$ 时 尾和$\cdot X/(\log X)^{|\mathcal P|}$ 单调下降到 $0.09$、$0.07$、$0.03$）。
「$n>N^3$ 的精确项含在第三条的粗界中」与第三条相符 ✓：第三条对 $\xi=\lambda/n$（$n>N^3$）的「近处部分」是对一切 $n'\xi<4y$ 的拷贝用 $[0,4y]$ 上的上确界 $|\chi'|\le2^{1/4}\pi\cdot6y+\delta_N$，精确命中 $n'=Nn$（$n'\xi=y$）正在其中；单个精确项的模为 $(\lambda/n)^2\cdot Nn\cdot\frac12|(\Psi^{\rm ev}_\alpha)'(y)|\asymp\lambda y^2/n$，被该粗界的第 $n$ 项 $(\lambda/n)^2(4yn/\lambda)A_{\mathcal P}(4yn/\lambda)Cy\asymp\lambda y^2A_{\mathcal P}(\cdot)/n$ 控制，总和 $O(y^2(\log N)^{2|\mathcal P|}N^{-3})\to0$ ✓。这样处理后精确项不再被计两次（O3FR-06 所指的问题已解决）；最后的下界 $\lambda\zeta_{\mathcal P}(1)2^{1/4}\pi\theta y^2(1-o(1))$ 不变 ✓。另：$n\le N^3$ 时引理 4.3(c) 精确项中的尾项误差 $(Nn)\delta_N$ 乘 $(\lambda/n)^2$ 求和为 $\lambda^2N\delta_N\zeta_{\mathcal P}(1)\to0$，属「引理 4.3(c) 的余项另计」，与第二条的一致性估计合起来覆盖了全部余项 ✓。

### 3.4 定理 A(ii) 陈述中基点变换的新括注（第 38 行）

两个合格基点 $x_C,x'_C$（使一切 $q_i,q'_i\in\mathbb N_{\mathcal P}$）之比 $\delta:=x_C/x'_C$ 属于 $\Gamma_{\mathcal P}$（同一类），$q'_i=\delta q_i$，故 $G'_C=\sum a_i\delta q_iX^{e(q_i)+e(\delta)}=\delta X^{e(\delta)}G_C$ ✓。若 $x_C$ 是正文中「每个分量取最小值」的基点，则任一合格 $x'_C$ 满足 $e_p(x'_C/x_{i_0})\le\min_ie_p(x_i/x_{i_0})=e_p(x_C/x_{i_0})$，即 $\delta\in\mathbb N_{\mathcal P}$ ✓；一般两个合格基点之比只在 $\Gamma_{\mathcal P}$ 中（如 $C=\{\frac32,1,\frac94\}$ 时基点 $\frac18$ 与 $\frac1{12}$ 之比为 $\frac32$）✓。$\delta X^{e(\delta)}$ 是 Laurent 环的单位，(ii)(a) 的整除性不变；$G_C$ 是否被整除不变；比值 $x_{C'}/x_C$ 换基点后乘以 $\Gamma_{\mathcal P}$ 中的有理数，代数／超越不变，故 (b)(c)(d) 的条件不变 ✓。部分矩满足 $\mathfrak m'_C(N)=\mathfrak m_C(N/\delta)$（$N/\delta\notin\mathbb N_{\mathcal P}$ 时为零），非零高度族相应平移。数值（`inc_algebra.py` (b)）：$x_{\min}=\frac14$ 与 $x'_C=\frac18,\frac1{12},\frac1{48}$ 的编码与部分矩关系逐一成立 ✓。括注准确，且严格改正了冻结稿的「$\gamma\in\mathbb N_{\mathcal P}$」。

### 3.5 注 6.1「除 $N=1$ 外为零」与 Q-CONTROL 的 $\vert\mathcal P\vert=1$ 描述

**注 6.1（第 436 行）。** $\xi_j$ 在 $(0,\lambda)$ 上为零、在 $\lambda^+$ 处跳 $J$，按 $\mathbf 1_{[-x,x]}$ 的系数编码为 $-J$（基点 $\lambda$，$\gamma=1$）；$\theta_p$ 把在 $a$ 处的跳 $J$ 变为 $a$ 处的 $J$ 与 $pa$ 处的 $-J/p$，编码乘以 $1-X_p$，故 $\theta_{\mathsf V}\xi_j$ 的跳跃编码为 $-J\Pi$ ✓。由 §3.1，$\mathfrak m(N)=\lambda[-J\Pi\cdot\Pi^{-1}]_{e(N)}=-\lambda J\,[N=1]$ ✓（`inc_algebra.py` (c)：$\{2,3\}$、$\{2,3,5\}$ 时唯一非零的部分矩是 $N=1$ 处的 $-J\lambda$）。「放大判据只在大高度 $N$ 检测跳点处的导数项」与证明一致（$N_K\to\infty$）✓；括注「被 $\Pi$ 整除的类的部分矩只在有限个 $N$ 上非零」即 §3.1 ✓。

**Q-CONTROL（第 218 行）。** $\mathcal P=\{p\}$：$\gamma=p^k\ne1$ 时 $|\log\gamma|=|k|\log p\ge\log p$，引理 1.3 平凡 ✓。$N$ 充分大（$r_N<y/10$）时，$|n\xi-\theta y|<r_N$ 迫使 $n\xi\in(\frac y2,y)$，开区间 $(\frac y{2\xi},\frac y\xi)$ 至多含一个 $p$ 的幂，故每个 $\xi$ 至多贡献一个长 $2r_N/y$ 的 $\theta$-区间，$\mathfrak B_N$ 至多是 $|\Xi|$ 个这样的区间之并 ✓；$\Xi=\{x_*\}$、$N=p^K$ 时最近的两个幂 $p^K,p^{K-1}$ 与 $\theta N\in[0.6N,0.9N]$ 的距离 $\ge0.1N>r_N/x_*$，$\mathfrak B_N=\varnothing$ ✓。「O3S 用的是固定的 $\theta_*$ 与 $y/2$ 的间隙」准确（O3S 引理 4.3）。精确计算（`inc_algebra.py` (d)，$\mathcal P=\{2\},\{3\}$，$\Xi=\{1\}$ 与四点集）：渐近区内区间数 $\le|\Xi|$，$\Xi=\{1\}$ 时为空；但在 $r_N\ge y/10$ 的前渐近区可多于 $|\Xi|$（$\mathcal P=\{2\}$、$\Xi=\{1\}$、$N=2^{10}$ 时为两个区间）。正文此句未写「$N$ 充分大时」，属可选的补注（O3FI-06 第 1 项）。

### 3.6 audit_six 说明中 $S\chi_N$ 的主部（第 213 行）

$\Psi_\alpha'(x)=(-2\pi(x-y)+2\pi i\theta y)\Psi_\alpha(x)$，在 Gauss 主体 $|x-y|=O(1)$ 上 $x\Psi_\alpha'(x)=2\pi i\theta y^2\Psi_\alpha(x)\,(1+O(1/y))+O(y)\Psi_\alpha$；$\Psi^{\rm ev}_\alpha$ 为偶函数，$x(\Psi^{\rm ev}_\alpha)'(x)$ 为偶函数，故 $x\approx-y$ 处与 $x\approx y$ 处同号 ✓（冻结稿的「$-ix\cdot2\pi i\theta y$」只在 $x>0$ 一侧对，O3FR-07(4) 已改正）。$S=-i(x\partial_x+\frac12)$ 给 $S\chi_N\approx2\pi\theta y^2\Psi^{\rm ev}_\alpha$，$\|\Psi^{\rm ev}_\alpha\|\to2^{-1/2}$，范数 $\asymp y^2\asymp M_N$ ✓。数值（`inc_xpic.py` (3)）：$\|S\Psi^{\rm ev}_\alpha\|/(2\pi\theta y^2\|\Psi^{\rm ev}_\alpha\|)=1.0123,1.0031,1.0008,1.0002$（$y=3,6,12,24$，$\theta=0.75$），$x(\Psi^{\rm ev})'/\Psi^{\rm ev}$ 在 $x=\pm y$ 处都等于 $2\pi i\theta y^2$（到 $10^{-40}$）✓。只用于排除 audit_six，不承重。

### 3.7 推论 D(e) 的两种交换概念（第 433 行）

A-NO-COMMUTATION 的 concl 中 Lemma C 说 $[-\mathsf G^2,\mathbf 1_{u\le\lambda}]$「supported at $u=\lambda$（only $\delta_\lambda,\delta'_\lambda$ terms）」，确为 Schwartz 核（分布）意义下的交换子；本文件的交换是自伴延拓 $T$ 与有界 $P^{\rm seq}_\lambda$ 的 $P^{\rm seq}_\lambda T\subset TP^{\rm seq}_\lambda$ ✓。O3S §0 第 5(e) 条确用「在极大定义域层面」（O3S 第 34 行），其含义在 O3S 完整复核 §3.12 中说明 ✓。转述准确。

### 3.8 路线表 audit_seven 与 §10 audit_seven、路线计数

**机制与量级。** 位置宽度 $\sigma$ 的压缩态 $\sigma^{-1/2}2^{1/4}e^{-\pi(x-y)^2/\sigma^2}e^{2\pi i\theta yx}$ 在 $L^2$ 中归一，上确界 $\asymp\sigma^{-1/2}$；其 Fourier 变换是以 $\theta y$ 为中心、宽 $1/\sigma$、振幅 $\asymp\sigma^{1/2}$ 的反压缩波包，导数 $\asymp y\sigma^{1/2}$；主项（直接侧，权 $N$）$\asymp Ny\sigma^{-1/2}$，Fourier 侧每个拷贝（权 $\asymp N$）相对主项 $\asymp\sigma$，落在 $\theta y\pm\sigma^{-1}{\rm polylog}$ 内的拷贝只有多对数个（平凡计数 $A_{\mathcal P}$），其余被 Gauss 因子压成超多项式小量，故相对贡献 $O(\sigma\,{\rm polylog})$ ✓。直接侧：同类拷贝 $|nq_i-N|x_C\ge x_C$、有理比值 $a/b$ 类 $|nq_ia-Nb|x_C/b\ge x_C/b$（$a/b\notin\Gamma_{\mathcal P}$ 时无精确命中），压缩 Gauss 因子 $e^{-\pi x_C^2/(b^2\sigma^2)}=e^{-cy}$（$\sigma^2\asymp1/y$）超多项式小 ✓。$\langle H\rangle=\mu+O(\sigma^{-2})=\mu+O(y)$（$H=-\frac1{4\pi}\partial^2+\pi x^2$，$Hh_n=(n+\frac12)h_n$），所以 $M\asymp y^2$ 的截断原则上够用，但数分布的尾界确需新证（O3S 引理 4.2 只对相干态）。这些都与行内「量级估计，未证」「需新证」的标注相符，表述诚实。
**输入与损失。** 无理代数比值类：对 $d$ 次代数比值，Liouville 型平凡下界只保证 $|nq_i\beta-N|\gg N^{1-d}$（Roth 型也只到 $N^{-1-\epsilon}$），$d\ge2$ 时小于压缩宽度 $y^{-1/2}\asymp N^{-1/2}$，近拷贝不能被局部化自动压掉，仍需 Diophantine 输入（引理 1.3(c) 给 $\gg N(\log N)^{-C}$），写「仍需引理 1.3(c)」准确；超越比值类仍需引理 5.3 型论证 ✓；「可在单类与有理比值组合中（含定理 A(i)(iii)）绕开 Baker 与坏集」准确（注 5.4 的 $\Xi_N$ 也全在一类中）。§10 audit_seven 的「与 audit_one 的机制差异：…；不用 Baker」未限定于单类与有理比值组合，与下一行「损失：无理代数比值类仍需引理 1.3(c)」字面不一致（O3FI-06 第 2 项，可选）。
**计数。** 共同执行规则（`records/local-materials.md` 共同执行规则第二段）要求「默认展开至少三种适用且机制不同的方案…适用路线较少时说明原因，不凑数」。audit_seven 是 O3S 注 6.2 与 §10 明确点名的路线（O3S 第 298、396 行「或改用更窄的波包」），机制（局部化）与 audit_one（Diophantine 间隙）、audit_two（相位平均）不同；与 audit_two 一样「适用、未执行」，并写明关键思路、输入、损失与下一步。把计数改为三条（audit_one、audit_two、audit_seven）符合规则，不是凑数 ✓。「选 audit_one 的理由」一段对 audit_seven 的比较准确。

## §4 证据

### 4.1 原样复跑

作者脚本复制到 `rerun/`（sha256 `791ad492…5b24ad`，与库内相同），以 `python3 -I route-c-o3-fpt-check.py > route-c-o3-fpt-check.rerun.out.txt` 运行：退出码 0，墙钟 95.0 s（正文「约 1.5 分钟」✓），输出 sha256 `f611f0736c59b19e3622518d00602b68a681d8dae3d8bfe2b0bab3fb7e98c093`，与库内 `route-c-o3-fpt-check.out.txt` 及完整复核人的复跑输出逐字节相同（`cmp`）；`SUMMARY: ALL CHECKS PASS`。stderr 只有 [A] 组对 $n=0$ 除以 $\sqrt n$ 的 numpy `RuntimeWarning`（被窗口切片排除，与完整复核所记相同）。证据脚本、输出、输入摘录与轮前快照的 sha256 都与完整复核时相同（§2.1），处置文件 §3 的说法属实。

### 4.2 改动过的数字与说明

| 位置 | 正文（处置后） | 输出／源码／独立复算 | 判断 |
|---|---|---|---|
| §9 [A]、Q-CONTROL | $\{2,3\}$ 按 $\sqrt{n+1}$ 归一化，输出标签仍写 `/sqrt n`；按 $\sqrt n$ 第一窗口为 $1.3210$ | 源码第 150 行 $\{2\}$ 除 `np.sqrt(nn)`，第 185 行 $\{2,3\}$ 除 `np.sqrt(nn + 1)`，两行输出标签都是 `/sqrt n`；主频分析的 `seg = dV[200:NA]` 也用 $\sqrt{n+1}$ 归一化的 `dV`。本人独立 Lanczos（`inc_jacobi.py`）：$[100,300)$ 上 $/\sqrt n$ 为 $1.3210$、$/\sqrt{n+1}$ 为 $1.3186$，均在 $n=276$；$\{2\}$ 为 $0.6779$；阿基米德对照 $a_n$ 与 $\sqrt{(n+\frac12)(n+1)}$ 的相对差 $7.8\times10^{-16}$ | 一致 ✓ |
| §9 [S] | $0.55\sim4.95$，三个 $M$ 上不衰减 | 七组 $0.546\to0.551$、$0.964\to0.956$、…、$4.421\to4.946$；脚本判据为末值 $>0.5\times$ 首值 | 「不衰减」在此意义（比值不趋零）下准确 ✓ |
| §9 [B] | 前者来自 $3^{12}$ 与 $2^{19}$，后者来自 $3^{53}$ 与 $2^{84}$ 及其倍数 | 输出 $1.346\times10^{-2}$、$2.086\times10^{-3}$（三窗口）；本人（`inc_algebra.py` (g)）：窗口 $[10,50)$ 的最小值在 $N=3^{12}$、邻元 $2^{19}$；其后三个窗口分别在 $3^{53}$／$2^{84}$、$2^{15}3^{53}$／$2^{99}$、$2^{65}3^{53}$／$2^{149}$（比值都是 $3^{53}/2^{84}$） | 一致 ✓ |
| 注 4.4、§9 [K] | $N$ 在渐近区之前，$r_N>y/10$，$\mathfrak B_N$ 覆盖整个区间 | $r_N=(1+\log_2N)^2=26.7\sim57.5$，$y/10=1.8\sim9.6$；$\Xi=\{1\}$ 时 $n=1$ 或最近的 $\mathbb N_{\mathcal P}$ 元已使整个 $[\frac35,\frac9{10}]$ 落入 $\mathfrak B_N$（与完整复核的精确测度 $0.3$ 一致） | 一致 ✓ |
| 注 4.4 | 最小间距 $3\sim12$（直接侧）、$3\sim5$（Fourier 侧） | 输出 `gap(direct)=3,6,8,12`、`gap(Fourier)=3.00,3.60,5.00,4.50`（$N=27,48,72,96$；$N=18$ 时 $2$、$2.00$，不在注 4.4 的 $N$ 中）；本人独立重算相同 | 一致 ✓（完整复核建议文字中的「$2\sim5$」含 $N=18$，处置所写 $3\sim5$ 更准确） |
| 注 4.4 | 相对差 $\le5.6\times10^{-12}$（float64 的舍入水平）；$\vert f'\vert/M$ 与预言一致到 $3\times10^{-4}$；链分量各半到 $10^{-6}$ | 输出 $8.8\times10^{-13},3.9,5.6,5.4\times10^{-12}$；$0.9218/0.9221$ 等；判据 `abs(ch-1)<1e-6` | 一致 ✓（$N=27$ 的真实相对差 $4.7\times10^{-13}$ 来自距离 3 的近拷贝，与舍入同量级，完整复核已述） |
| 注 4.4 | 规则：「$\theta y$ 取 $(0.6y,0.9y)$ 中相邻 $\mathbb N_{\mathcal P}x_*$ 点之间最大间隙的中点」 | 源码 `gap_theta`：分点为 $\{0.6y,0.9y\}\cup\{n x\in(0.6y,0.9y)\}$，即**两端点也作分点**。本人复算三种读法（`inc_xpic.py` (2)）：源码规则给 $0.7778,0.7778,0.8250,0.8194,0.7969$（与输出相同）；字面读法（只取区间内相邻 $\mathbb N_{\mathcal P}$ 点）在 $N=48$ 给 $0.7083$；「相邻 $\mathbb N_{\mathcal P}$ 点、中点在区间内」给 $0.8750$（$N=48$）与 $0.6146$（$N=96$） | $N=48$ 处文字与实际规则不符（所选间隙是 $36$ 与端点 $0.9y=43.2$ 之间），见 O3FI-03 |
| 注 5.5 | 一般 $x_*$ 的比值公式由完整复核以独立代码在 $x_*=0.7,0.9$ 核对（到 $10^{-6}$） | 完整复核人输出 `rev_indep_b_xpicture.out.txt` 第 13–15 行；本人闭式相干态独立复算（`inc_xpic.py` (1)）：$\vert R+e^{-2\pi in_1Nx_*^2}\vert=1.9\times10^{-6}$（$N=27$、$x_*=0.7$，近拷贝距离 $2.1$ 所致）、$1.8\times10^{-11}$（$N=48$、$x_*=0.7$）、$1.0\times10^{-10}$（$N=32$、$x_*=0.9$），$N=96,128$ 时 $<10^{-40}$；$x_*=1$ 的两组对照为 $0.000000/2.000000$ | 公式成立 ✓；「到 $10^{-6}$」按量级读准确（最大偏差 $1.9\times10^{-6}$，见 O3FI-08 第 1 项） |
| 观察 E、§7、§0 第 5 条 | 未改动 | 与输出 [TH][O][O3] 相同（完整复核已逐项比对） | ✓ |

### 4.3 本人脚本与输出（`/home/user/work/o3e-review/incremental-scratch/`）

全部以 `python3 -I` 运行；sha256 见 §6 末的文件清单。`inc_jacobi.py`（独立 Lanczos，自写，$h=0.04$、$|s|\le920$、mpmath 对数 Gamma、长双精度向量，5.5 s）；`inc_algebra.py`（精确有理数与 sympy：部分矩刻画、基点变换、注 6.1、$\vert\mathcal P\vert=1$ 的坏集、注 5.4 的尾和、[B] 的间隙，2.7 s）；`inc_xpic.py`（mpmath 40／120 位、闭式相干态：闭式与 `mpmath.hermite` 展开一致到 $10^{-41}$、注 5.5 公式、最大间隙规则三种读法、audit_six 主部、固定代数 $\theta$ 的 Fourier 侧间隙，11.5 s）。数值与正文的严格陈述没有矛盾。

## §5 台账、导航与处置文件

### 5.1 台账：本子命题条目（`tasks[O3].completed_subclaims[4]`）

| 字段 | 核对 | 判断 |
|---|---|---|
| `id`、`status`、`proof_file`、`full_audit_file` | O3-FINITE-P-TRUNCATION-OBSTRUCTION、`reviewed`、正文与原报告路径 | ✓（`status` 在增量复核前写 `reviewed`，与此前各轮做法相同） |
| `scope` | 与任务级 `resolved_scope` 的第五段逐字相同。(1) 定理 A(i) ✓；(2)(a) 整除刻画与 $G_C\vert_{X_p=1}\equiv0$ ✓；(2)(b) 范围（某类不被整除、其余类中至多一类超越比值；$\vert\mathcal P\vert=1$ 无条件）✓；(2)(c) 所列单类／双类／代数比值／$\vert\mathcal P\vert=1$ ✓，但末句「$\vert\mathcal P\vert\ge2$ 时……差额由部分矩排除」**缺「在 (b) 的范围内」**——这正是 O3FR-05(5) 在正文第 14、42 行改正的同一缺陷，台账未同步（O3FI-01）；(2)(d) 未判定部分与 $\theta_{\mathsf V}$ 像 ✓（「每个不被整除的类都至少有两个超越比值类」是 (ii)(d) 的准确简写）；注 5.4 ✓；(3) 定理 A(iii) 与交换陈述「对一切有限 P」✓；(4) 机制与引理 1.3 的不等式 ✓；(5) 命题 B、C、注 3.4、命题 7.1、推论 D（含「在极大定义域层面」）✓；数值句只写「$\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$」，未注明 $\lambda=1$、阿基米德规范（O3FI-05） | 一处 MINOR |
| `full_audit_result` | 与任务级相同，逐条与处置文件 §2 相符；「rerun byte-identical, 97.2 s」与原报告 §4.1 相符；原报告 sha256 正确 | ✓ |
| `remaining_gap` | 与任务级相同（见 5.2） | 见 O3FI-02 |
| `conditional_input` | none；列出的无条件结论与正文 §10「条件：无」一致；CLASSIC-BakerLinearForms 为经典清单输入；观察 E 为 NUM | ✓ |
| `numerical_conjecture` | $\{2,3\}$（$m\le1590$）与 $\{2,3,5\}$（$m\le790$）与 §9 [TH][O3] 相符；未注明阿基米德规范与 $\lambda=1$（$\mathrm{Dom}(T_{\max})$ 依赖 $\rho^2$） | 可选（O3FI-05） |
| `decides` | (M1) 自然来源「for every finite P nonempty (sigma=1/2): negative」，并写明「within the range of Theorem A(ii)(b)」；(M2) 不可能 | ✓（量词准确） |
| `incremental_audit_file`／`incremental_audit_result` | 尚无 | 申报的占位 ✓ |

### 5.2 台账：O3 任务级字段与原目标

- **`resolved_scope`**：前四段逐字未变，只追加第五段（同 `scope`，含 O3FI-01 所指的缺漏）。
- **`remaining_gap`**：(b′) 的新括注「A-JACOBI-RESONANCE 的 note 记录 {2,3} 的数值谱线支撑含最佳有理逼近 $p^a/q^b\to1$；若实际链确有无穷多条非零谱线，由 O3U 引理 8.2，有限谱线形式 $(\mathrm S_{\mathcal P,\sigma})$ 不成立」——来源：A-JACOBI-RESONANCE（`CONJ`）的 note（2026-09-12 段）确有「for two primes the support is $\{p,q,pq,q/p\}$ plus the best rational approximations $p^a/q^b\to1$」，其数值出处是 A-CLOSURE-DEFECT（`NUM`），处置文件 §5 则写 A-CLOSURE-DEFECT，二者不一致但都不算错；**推理链缺前提**：O3U 引理 8.2 要求振幅绝对可和、频率在 $(0,\pi)$ 内两两不同，O3U §0 第 7 条与 §8 还明写需要「$a_m-\alpha_m$ 与全部谱线之和的差在尾部有界（即 A-JACOBI-RESONANCE（`CONJ`）的『$+O(1)$』形式，本身未证）」，括注只写「无穷多条非零」（O3FI-02）。其余改写（(M1) 对一切有限 $\mathcal P\ne\varnothing$、$\sigma=\frac12$ 被排除；阶跃层面只剩 $\theta_{\mathsf V}$ 像与 (ii)(d)；(M2) 对一切有限 $\mathcal P\ne\varnothing$ 不可能；删去「$\vert\mathcal P\vert\ge2$ 的放大定理未做」）与正文一致 ✓。
- **`next_action`**：推荐 (b′)，对 O3U §10 草图的概括基本准确（O3U 第 492 行），但「剪切后 (2,1) 元为精确离散导数」漏了「除 $O(j^{-1/2})$ 外」；「(θ)…（等价于 $[N,T^{\mathsf T}]b^\infty\in\ell^2$）」未注明阿基米德规范（命题 7.1 末句的前提；处置 §5 的提示词已写明）（均归 O3FI-05）；「近 1 族频率差的下界可由引理 1.3 的 Baker 型间隙给出」准确（§5.5）。
- **`full_audit_result`** ✓；**`full_scope_coverage.decision`** 追加句与定理 A(i)(ii)(b)(iii) 一致，「step data with two or more transcendental-ratio classes not decided」是 (ii)(d) 的简写 ✓；`status`、`formal_index_status_unchanged` 未变 ✓。
- **`z1_followups` 新增四条**（第 10–13 条）与上一子命题条目的关系：第 10 条把第 7 条（O3S 定理 A(iii)，P={2}，单素数为注记）「推广到一切有限 P」——准确，且保留「在极大定义域层面」；第 11 条「上面…一条中『$\vert\mathcal P\vert\ge2$ 未判定』由本条取代」——准确，第 8 条中对 P={2} 的登记文字仍有效，被取代的只是该半句，新文字的「在 O3F 定理 A(ii)(b) 的范围内」「全轨道矩为零严格弱于此」「含两个以上超越比值类的组合未判定」都与正文一致；第 12 条（CLASSIC-BakerLinearForms 使用者列、A-MOMENTS-LATTICE note）与完整复核 §2.2 的说明一致，但「与该记录 $\Delta_\ell$ 所来自的…之差**同源**」比推论 D(f)（「比较，不承重」）说得更强（O3FI-05）；第 13 条「与上面…注 6.1 与观察 E 一条合并」——准确。
- **`incremental_audit_result`**（任务级）仍是 O3S 的 O3SI 结果——申报的占位 ✓；其文字末尾「the reviewer judged that no further incremental review is needed」在回填前易被误读为本子命题的结论，回填时须一并改写（O3FI-08 第 3 项）。
- **原目标 UNVER-C-PROLATE-REALIZATION 的 `local_resolution_note`**：新增「O3 第五子命题…本地 reviewed（一切有限 P≠∅、σ=1/2、一切 λ>0：…阶跃候选在其定理 A(ii)(b) 的范围内凡不在 θ_V 像中者都被排除；…不改变子问题 (i) 的覆盖）」✓；子问题 (iii) 的 P≠∅ 部分改为「(M1) 的模图截断来源对一切有限 P≠∅（σ=1/2）已被排除，(M2) 的截断交换形式对一切有限 P≠∅ 不可能」✓（截断交换只在 $\sigma=\frac12$ 有意义）。`baseline_status: OPEN`、`partially_resolved` 不变 ✓。

### 5.3 台账：`local_research` 与 history

- `current_subclaim`、`full_review: PASS`、`incremental_review: not_yet_run`（申报的占位）、`current_subclaim_status: reviewed`、`previous_subclaims_this_task` 追加 O3S ✓；`next_round_decided_by` 指向本处置文件 §5 ✓。
- `next_task_reason`：「which by O3U Lemma 8.2 fails if the near-1 family p^a/q^b registered by route A (NUM) has infinitely many nonzero lines」——同 5.2 的缺前提（O3FI-02）；「the Baker-type gap of Lemma 1.3 of this round is the kind of separation its second averaging needs」对 $\{2,3\}$ 的实际线表成立，见 §5.5。
- `round_started_by`「identical to the recommended prompt in reviews/route-c-o3-stv-review-disposition.md section 5」：聊天内容不在快照中，无法核实（O3FI-08 第 4 项）。
- `history[82]`（`O3_finite_p_truncation_obstruction_full_review`）：内容与正文一致，但其中「全轨道矩为零严格弱于属于像，差额由部分矩排除」同样未把范围限定写在「差额」一句上（前文有「在定理 A(ii)(b) 的范围内凡不在 θ_V 像中者都被排除」，字面可两读）；history 只追加、最终校验要求快照中的 83 条前缀不变，故此条不应改，修正写入回填时新增的 history 条目即可（O3FI-01）。

### 5.4 两份 README 首段

`README.md` 与 `route-c/proofs/README.md` 的新首段与正文一致：定理 A(i)(ii)(iii) 的量词（(ii) 写明「其余类中至多一类与之比值为超越数」「$\vert\mathcal P\vert=1$ 无此条件」「差额在这一范围内由部分矩排除」）、机制（Baker 间隙、坏集外逐高度重选、注 5.5 说明避让必要）、推论 D（含「在极大定义域层面」）、O3 `partially_proved`、audit_twenty_seven OPEN ✓；`route-c/proofs/README.md` 列出「部分矩及其形式幂级数刻画」✓。唯一可补：`README.md` 的「观察 E…$\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 的形式作用按 $m^{1/4}$ 增长」只在 $\lambda=1$、阿基米德规范下算过（O3FI-05）。两处「最终增量复核待做」为申报的占位。

### 5.5 处置文件 §1–§6

- **§1** 与完整复核报告 §0–§4 一致（工作区、哈希、452 条快照、MANIFEST 2468 条、zip 2469 个成员、复跑 97.2 s、独立核验的各项数字）✓。
- **§2** 逐条处置与正文改动一一对应（§2.3）；O3FR-02 一行的规则描述与注 4.4 有同一不准确处（O3FI-03）。末段「数学内容只有以下四处改动或增补」与 §3「全部陈述与证明保持原样，只有 §2 末段所列的四处」偏窄：定理 A(ii) 陈述中的基点括注、注 6.1、Q-CONTROL 的 $\mathfrak B_N$ 描述、audit_six 的主部式也改写了数学陈述（都是量词或细节的更正，已在 §2 表中逐条申报，本人核对无误），另有两个说明性括注未逐字申报（O3FI-07）。
- **§3** 「证据脚本、输出与输入摘录都未改动」属实（§2.1、§4.1）；不写入正文的三项附带观察与原报告的定位一致 ✓。
- **§4** 占位 ✓；但只写「…与台账」，没有像上一轮处置 §4.1（O3SI-03）那样列出台账的待回填字段——这些字段已在本次记录任务说明中申报，回填时宜在 §4 中列明（O3FI-08 第 3 项）。
- **§5 推荐提示词。**
  - 记录 ID：本人脚本 `inc_prompt_ids.py` 从提示词中检出 24 个形如 ID 的记号：19 个记录 ID 全部在 `records/audit_thirty/records.jsonl` 中（THM 9〔含 C-PRIME2 三条〕、NUM 6、CONJ 1〔A-JACOBI-RESONANCE〕、OPEN 2〔UNVER-RESONANCE-LAST-STEP、UNVER-C-PROLATE-REALIZATION〕、WARN 1〔BLOCKED-A-FLOQUET-BLOCK〕），3 个 CLASSIC 名（JacobiDeficiency、BakerLinearForms、KroneckerWeyl）都在 91-SOURCES 第 190、203、210 行；O-B、O-D 是替代路线库 §7 的行名（`route-c/route-c-alternatives.md` 第 87、89 行）✓。
  - 现状概括：O3U（定理 B′ 一切频率配置、推论 8.1 的条件性、引理 8.2 的准确前提、§10 草图三点——与 O3U 第 492 行逐点相符，「第一次平均」的称呼与 O3U §9 [D] 的说明一致）✓；O3B ✓；O3 第三子命题 ✓；第四、第五子命题（含「在 O3F 定理 A(ii)(b) 的范围内」与引理 1.3 的不等式）✓；O4（与上一轮提示词同一句，已被上一轮增量复核接受）✓。
  - (b′) 背景：A-CLOSURE-DEFECT（`NUM`）的主集 $\{2,3,6,3/2\}$ 与近 1 族 $4/3,9/8,32/27$（振幅 $0.170,0.045,0.016$，随高度递减）✓；A-RESONANCE-FREQ-ARITH（THM）的 $\Omega_2+\Omega_3=\pi$ 等恒等式与「candidate frequency set has infinite $\mathbb Q$-rank mod $\pi$」✓；A-JACOBI-RESONANCE 为 `CONJ`、A-CLOSURE-DEFECT 为 `NUM`、UNVER-RESONANCE-LAST-STEP 为 `OPEN` ✓。「$\gamma,\gamma'$ 在有界范围内时 $\vert\Omega_\gamma-\Omega_{\gamma'}\vert$ 与 $\vert\log(\gamma/\gamma')\vert$ 同阶」：$\Omega_\gamma=4\arctan\gamma-\pi=2\,\mathrm{gd}(\log\gamma)$，$\frac{d\Omega}{d\log\gamma}=2\,\mathrm{sech}(\log\gamma)$ 在有界集上上下有界，故成立 ✓；于是近 1 族的差频（以及近 0 的和频 $\Omega_\gamma+\Omega_{\gamma'}\approx2\log(\gamma\gamma')$）可由引理 1.3(a) 给出下界 ✓。§5 理由第 3 条「正是其第二次平均所需的那类分离」对 $\{2,3\}$ 的实际线表成立：第二次平均的频率是 $2(\Omega\pm\Omega')$，而近共振只出现在近 1 族内部（主集只有有限条，$\Omega_2+\Omega_3=\pi$ 是精确关系），其差频与和频都由 $\Gamma_{\mathcal P}$ 元的对数控制；若推广到频率在别处聚集的一般可数谱线，接近 $\pi$ 的和频共振 $\Omega_\gamma+\Omega_{\gamma'}\approx\pi\iff\gamma'\approx(\gamma+1)/(\gamma-1)$ 是加法关系（$S$-单位方程型），引理 1.3 不直接适用，写一般分离条件时宜留意。另外提示词要求「说明」精确共振对（如 $\nu_k+\nu_l=\pi$）「怎样进入与 $2\pi\lambda^2$ 比较的有效常数」，而 O3U 推论 7.3 已证有限谱线时这类关系不产生额外均值（O3FI-04，可选）。§5 理由第 2 条的推理链缺 O3U 引理 8.2 的前提（O3FI-02）。
  - 约束段：与本次记录提示词（O3S 处置 §5 的候选 (G) 提示词）逐行比较（`inc_prompt_diff.py`），方法要求与收尾段只改了「较弱接口」的例子（由「部分 P 或部分阶跃组合」改为「部分频率配置」，与新候选相称），其余逐字相同 ✓。
- **§6** 范围、代理与状态与快照一致（git 状态只涉及 Library；本人为第 2 位代理）✓；「停止钩子提示均按用户指示拒绝」无法从快照核实（O3FI-08 第 4 项）。

### 5.6 待回填清单的完整性

申报的占位逐一核实只是占位：正文第 3、577 行；处置文件第 3 行与 §4；两份 README 首段的「最终增量复核待做」；台账任务级 `incremental_audit_result`（O3S 的值）、本子命题条目无增量复核字段、`audit_files` 与 `evidence_files` 无增量复核报告与最终校验、`local_research.incremental_review: not_yet_run`、history 将再增一条。预增量校验的 `pending_markers_left: 6` 恰为正文 2、处置文件 2（第 3 行与 §4 的「待做」）、README 各 1 ✓。清单之外，本人发现两处回填时宜一并处理、但未列入申报的位置（都不是错误，归 O3FI-08 第 3 项）：
1. 原目标 UNVER-C-PROLATE-REALIZATION 的 `audit_files` 也尚无增量复核报告（作者的 `update_progress.py` 在 `after_incremental_review` 阶段会追加，申报文字只说「audit_files」，宜写明含原目标）；
2. 正文 §10 audit_one 的「已检验到哪步：全部完成；完整独立对抗复核 PASS（§11）」——按 O3S 先例（O3S 第 368 行「经完整独立对抗复核与最终独立增量复核（均 PASS）」）回填时宜补增量复核结果。

除此之外没有未回填或不一致的状态字段：O3、O4 `partially_proved`，原目标 `OPEN`／`partially_resolved`，`recommended_next_task: "O3"`。

## §6 逐条发现与是否需要再复核

没有 BLOCKER，没有 MAJOR。MINOR 3 条（O3FI-01–O3FI-03），可选 4 条（O3FI-04–O3FI-07），信息 1 条（O3FI-08）。全部不涉及任何定理、引理、命题、推论的陈述或证明；处置新写的数学内容（§3）本人重推都成立。

### O3FI-01（MINOR）台账 `scope`／`resolved_scope` 第 (2)(c) 项缺「在 (b) 的范围内」——O3FR-05(5) 未同步到台账

**位置：** `tasks[O3].completed_subclaims[4].scope` 与 `tasks[O3].resolved_scope` 第五段的 (2)(c) 末句；`history[82]` 的同一句。对照正文第 14、42 行（O3FR-05(5) 已改）与两份 README（已写「在这一范围内」）。

**问题：** 台账写「$\vert\mathcal P\vert\ge2$ 时『全轨道矩为零』严格弱于『属于 $\theta_{\mathsf V}$ 像』，差额由部分矩 $\mathfrak m_C(N)=x_C\sum_{q_i\mid N}a_iq_i$ 排除」，没有范围限定。差额只在定理 A(ii)(b) 的范围内被排除：(ii)(d) 的组合（每个不被整除的类都有两个以上超越比值类）中，全轨道矩为零而不在像中的阶跃组合并未被排除。这正是完整复核 O3FR-05(5) 对冻结稿第 14、42 行指出、处置已在正文改正的缺陷；台账同一句沿用了旧写法。

**为何是问题：** 台账 `scope` 是 Z1 登记的直接依据，按字面会把 (ii)(d) 的未判定部分登记为已排除，扩大结论（同类问题见上一轮 O3SI-04）。同一条目的 (d)、`decides` 与 `full_scope_coverage` 的写法都正确，只是这一句不一致。

**建议的最小修改：** `scope` 与 `resolved_scope` 第五段的「差额由部分矩…排除」改为「差额在 (b) 的范围内由部分矩…排除」。`history[82]` 按只追加的规则不改（最终校验要求快照中的 83 条前缀不变），回填时在新的 history 条目中写明已更正。

### O3FI-02（MINOR）(b′) 的理由与 `remaining_gap` 把 O3U 引理 8.2 的结论写成只需「无穷多条非零」

**位置：** 处置文件 §5 理由第 2 条；台账 `tasks[O3].remaining_gap`（及 `completed_subclaims[4].remaining_gap`）的新括注；`local_research.next_task_reason`。

**问题：** 三处都写成「近 1 族若有无穷多条非零（谱线），由 O3U 引理 8.2，$(\mathrm S_{\mathcal P,\sigma})$ 不成立」。O3U 引理 8.2 的前提是振幅绝对可和、频率在 $(0,\pi)$ 内两两不同、无穷多条非零；而推出 $(\mathrm S_{\mathcal P,\sigma})$ 不成立还要求 $a_m-\alpha_m$ 与全部谱线之和的差在尾部有界——O3U §0 第 7 条与 §8（第 468 行）明写这一条「即 A-JACOBI-RESONANCE（`CONJ`）的『$+O(1)$』形式，本身未证」，并说「语料没有判定是哪一种」。另外来源标注不一致：台账写「A-JACOBI-RESONANCE 的 note 记录」，处置文件写「A-CLOSURE-DEFECT，NUM」（前者的 note 确有此句，数值出处是后者）。处置文件 §5 的提示词正文对引理 8.2 的转述是准确的，问题只在理由与台账。（台账 `z1_followups[1]`（O3U 轮写入，非本次记录改动）有同样的简写「若无穷多条非零则有限谱线形式不成立」，可顺带补全。）

**为何是问题：** 这是对已审结果的条件式的转述，略去了一个未证（`CONJ`）的前提和一个只有 `NUM` 支撑的前提，读者会以为「无穷多条非零」一经确认，$(\mathrm S_{\mathcal P,\sigma})$ 就严格不成立。

**建议的最小修改：** 三处改为「若近 1 族有无穷多条振幅非零且振幅绝对可和，并且 $a_m-\alpha_m$ 与全部谱线之和的差在尾部有界（A-JACOBI-RESONANCE 的『$+O(1)$』形式，`CONJ`，未证），则由 O3U 引理 8.2，$(\mathrm S_{\mathcal P,\sigma})$ 不成立」；来源统一写「A-CLOSURE-DEFECT（`NUM`；A-JACOBI-RESONANCE 的 note 与 ⛔ 更正转引）」。

### O3FI-03（MINOR）注 4.4 对最大间隙规则的文字描述与脚本在 $N=48$ 不符

**位置：** 正文第 319 行（注 4.4「$\theta y$ 取 $(0.6y,0.9y)$ 中相邻 $\mathbb N_{\mathcal P}x_*$ 点之间最大间隙的中点」）；处置文件 §2 O3FR-02 一行的同一描述；作者脚本 `gap_theta`。

**问题：** 脚本把两端点 $0.6y$、$0.9y$ 也作为分点，取 $[0.6y,0.9y]$ 被 $\mathbb N_{\mathcal P}x_*$ 点分成的子区间中最长者的中点。$N=27,72,96$ 时最长子区间恰在两个相邻 $\mathbb N_{\mathcal P}$ 点之间，两种说法一致；$N=48$ 时 $(28.8,43.2)$ 内只有 $32,36$，脚本选的是 $36$ 与端点 $43.2$ 之间（长 $7.2$），得 $\theta=0.8250$（与输出一致）。按正文的字面读法（区间内相邻 $\mathbb N_{\mathcal P}$ 点）得 $0.7083$；按「相邻 $\mathbb N_{\mathcal P}$ 点、中点在区间内」得 $0.8750$（$N=96$ 时 $0.6146$）。本人三种读法的复算见 `inc_xpic.py` (2)。所列的间距 $3\sim12$／$3\sim5$ 与输出一致，不受影响。

**为何是问题：** O3FR-02 的处置目的正是让注 4.4 的数值说明与脚本的实际计算一致；新写的规则描述在四个 $N$ 中有一个不符。不影响任何结论（数值不承重）。

**建议的最小修改：** 注 4.4 的括注改为「$\theta y$ 取 $[0.6y,0.9y]$ 被 $\mathbb N_{\mathcal P}x_*$ 点（连同两端点）分成的子区间中最长者的中点」；处置文件 O3FR-02 一行同步。

### O3FI-04（可选）推荐提示词中对精确共振对的要求未提 O3U 推论 7.3

**位置：** 处置文件 §5 提示词「优先候选 (b′)」第一条：「把精确共振对（如 $\nu_k+\nu_l=\pi$）单独记账，说明它们怎样进入与 $2\pi\lambda^2$ 比较的有效常数」。

**问题：** O3U 推论 7.3 已证：有限谱线时 $\Omega_2+\Omega_3=\pi$、$\Omega_5+\Omega_{3/2}=\pi$ 等关系不产生额外均值，有效刚度只由 $\pi$ 线的 $C_\pi$ 决定（O3U 第 22、438 行；定理 B′「一切频率配置」）。提示词的问法预设它们会进入有效常数，与已审结果的方向相反；下一项研究按字面去找这一贡献，可能浪费工作或误读。

**建议：** 改为「把精确共振对（如 $\nu_k+\nu_l=\pi$）单独记账，核对 O3U 推论 7.3 的抵消（有限谱线时不产生额外均值）在可数谱线下是否保持，以及它们是否进入与 $2\pi\lambda^2$ 比较的有效常数」。（附注：§5 理由第 3 条「Baker 型间隙正是第二次平均所需的那类分离」对 $\{2,3\}$ 的实际线表成立——近共振只出现在近 1 族内部，其差频与和频都由 $\Gamma_{\mathcal P}$ 元的对数控制；若推广到频率在别处聚集的一般可数谱线，接近 $\pi$ 的和频共振 $\Omega_\gamma+\Omega_{\gamma'}\approx\pi$ 对应加法关系 $\gamma'\approx(\gamma+1)/(\gamma-1)$，不由引理 1.3 控制，写分离条件时宜留意。）

### O3FI-05（可选）台账与 README 中几处限定语

**位置与问题：**
1. `completed_subclaims[4].numerical_conjecture`、`scope`／`resolved_scope` 的「数值（不承重）」句、`remaining_gap` 的「$\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 数值上不在 $\mathrm{Dom}(T_{\max})$ 中」、`README.md` 首段的观察 E 句：观察 E 只在 $\lambda=1$、阿基米德规范（$\rho^2=8\pi$，$c=2\pi-\frac14$）下计算，而 $\mathrm{Dom}(T_{\max})$ 依赖 $\rho^2$；正文 §0、§10 已按 O3FR-05(4) 写明「对阿基米德规范下的」，台账与 README 未写。（上一轮 O3SI-05 只把主语从整类像收窄到 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$，同样未写规范。）
2. `next_action`：「(θ)…（等价于 $[N,T^{\mathsf T}]b^\infty\in\ell^2$）」未注明阿基米德规范（命题 7.1 末句的前提；处置 §5 提示词已写）；「剪切后 (2,1) 元为精确离散导数」漏了 O3U 原文的「除 $O(j^{-1/2})$ 外」。
3. `z1_followups[12]`：「与该记录 $\Delta_\ell$ 所来自的阿基米德全序与乘积序之差**同源**」比推论 D(f)（「比较，不承重」）说得强。

**建议：** 1 补「（阿基米德规范，$\lambda=1$）」；2 补「（阿基米德规范）」与「除 $O(j^{-1/2})$ 外」；3 「同源」改为「可比（都涉及 $\Gamma_{\mathcal P}$ 上的乘积序）」或照推论 D(f) 原文。

### O3FI-06（可选）正文两处措辞的范围

1. **Q-CONTROL（第 218 行）**「$\mathfrak B_N$ 至多是 $\vert\Xi\vert$ 个长 $2r_N/y$ 的区间之并」只在 $r_N<y/10$（$N$ 充分大）时成立；前渐近区可多于 $\vert\Xi\vert$ 个（$\mathcal P=\{2\}$、$\Xi=\{1\}$、$N=2^{10}$ 时为两个，`inc_algebra.py` (d)）。建议句首补「$N$ 充分大时」（括注中的「$N$ 大则为空集」已有此限定）。
2. **§10 路线 audit_seven（第 531 行）**「与 audit_one 的机制差异：…；不用 Baker」与第 532 行「损失：无理代数比值类仍需引理 1.3(c)」字面不一致（引理 1.3(c) 即 Baker）。建议改为「同类与有理比值类只用整数间隙、不用 Baker；Fourier 侧不需坏集」。

### O3FI-07（可选）处置文件对数学改动的自述偏窄

**位置：** 处置文件 §2 末段「数学内容只有以下四处改动或增补」；§3「全部陈述与证明保持原样，只有 §2 末段所列的四处改动或增补」。

**问题：** 除所列四处外，定理 A(ii) **陈述**中的基点括注（$\gamma\in\Gamma_{\mathcal P}$）、注 6.1（「除 $N=1$ 外」）、Q-CONTROL 的 $\mathfrak B_N$ 描述、audit_six 的主部式也改写了数学陈述；另有两个说明性括注（第 213 行「$x\approx y$ 处…$x\approx-y$ 处由偶性同号」、第 218 行「引理 1.3 平凡：$\vert\log\gamma\vert\ge\log p$」）未在 §2 表中逐字写出。这些改动都已在 §2 表中按 O3FR 编号申报（两个括注除外），本人逐一核对无误（§3.4–§3.6），结论都不变。

**建议：** §2 末段改为「新增的数学内容有以下四处；此外 O3FR-03(1)(2)、O3FR-05(3)、O3FR-07(4) 更正了定理 A(ii) 的基点括注、注 6.1、Q-CONTROL 与 audit_six 的说明（均不改结论）」，§3 的「全部陈述…保持原样」改为「全部结论与证明保持原样」；两个括注可在回填时记入 §4。

### O3FI-08（信息）不要求改动的说明

1. 注 5.5「一般 $x_*$ 的比值公式…核对（到 $10^{-6}$）」：本人独立复算的最大偏差为 $1.9\times10^{-6}$（$N=27$、$x_*=0.7$，来自距离 $2.1$ 的近拷贝，前渐近区），其余情形 $\le10^{-10}$；按量级读准确（完整复核原报告「$10^{-6}$ 以内」略乐观）。
2. 注 5.5 固定代数 $\theta$ 的存在性正文未写，属显然（§3.2：取次数大于 $[\mathbb Q(\xi/x_*:\xi\in\Xi):\mathbb Q]$ 的代数数）。
3. 回填：申报清单核实无误（§5.6）。另宜一并处理：原目标 `audit_files` 追加本报告（作者 `update_progress.py` 已含此步）；正文 §10 audit_one「已检验到哪步」按 O3S 先例写入增量复核结果；任务级 `incremental_audit_result` 现为 O3S 的值且以「the reviewer judged that no further incremental review is needed」结尾，回填前易被误读；处置文件 §4 宜像上一轮 §4.1（O3SI-03）那样列明台账的待回填字段。最终校验的 `o3_task_incremental_result_is_this_round` 以 `O3FI-` 编号判定，本报告沿用这一编号。
4. 无法从快照核实：`round_started_by` 所说本次记录提示词与 O3S 处置 §5「逐字相同」；处置文件 §6 所说停止钩子提示均被拒绝。与快照中的其余记载不矛盾。
5. 注 4.4 的「Fourier 侧 $3\sim5$」是 $N\in\{27,48,72,96\}$ 的正确值；完整复核建议文字中的「$2\sim5$」含了 $N=18$，处置的取值更准确。
6. 作者证据脚本复跑 95.0 s，输出与库内逐字节一致；输入摘录 27 条记录与 audit_twenty_seven 索引逐键逐值相同（`inc_excerpts.py`）。

### 是否需要再复核

**不需要再做一轮增量复核。** 三条 MINOR 都是文字层面：O3FI-01 只改台账两处同一句（补一个范围限定），O3FI-02 改处置文件理由一句与台账两处字段，O3FI-03 改注 4.4 的一个括注与处置表一行；它们不改任何数学陈述、证明、式号或证据输出，处置人按上文改写后以逐行差异即可自行核对（可选项同此）。处置新写的数学内容——部分矩的形式幂级数刻画、固定代数 $\theta$ 的替代、注 5.4 的新求和范围与误差、定理 A(ii) 的基点括注、注 6.1、Q-CONTROL、audit_six、audit_seven——本人独立重推与数值抽查都成立，完整复核的 PASS 结论在处置后继续有效。

**本人文件清单（`/home/user/work/o3e-review/incremental-scratch/`；本报告自身的 sha256 见最终回复）。** 全部以 `python3 -I` 运行；Python 的 stderr 除复跑中作者脚本自身的 numpy 警告外均为空（三个 `.err.txt` 只含 shell `time` 的计时；以 `tee` 运行的脚本未单存 stderr，终端上亦为空）。

| 文件 | 说明 | sha256 |
|---|---|---|
| `scripts/inc_diff.py` | 冻结稿与处置后正文的行级＋行内差异 | `404d7ece694c2d10c4658aa1b170ce6eae690ccaa64d2b3d262f9e03efc66efc` |
| `out/inc_diff.out.txt` | 其输出（33 块，32＋58 行） | `e4b4ed13eb245b8bfaba55e3dc44f2701eba12243dd9f286e819b9fcde7432d1` |
| `out/inc_diff.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `scripts/inc_pairs.py` | 替换表在内存中重新作用于冻结稿（只读） | `e1b71a3d1d100588ccd55b3e11495526d0d559a054fdeccc18d520f66303ee95` |
| `out/inc_pairs.out.txt` | 其输出（29 对，各出现一次，结果逐字节相同） | `4e742838219832d6cb5a09f16317e843f84e258a5a2424ee90db75171017ea81` |
| `scripts/inc_struct.py` | 式号、显示公式、陈述与节标题比较 | `f88a9fad3d30d7aa3618353d2aca49cf96197029a014642360c3944c0944d5fa` |
| `out/inc_struct.out.txt` | 其输出 | `b83430c3d9207ade046a8020c60652e1f6c0fb458bcac3a0173e6d9f630b5f0a` |
| `scripts/inc_scope.py` | 快照对轮前清单、元数据解码、README 后缀 | `27c054949776342768404d0388644c7f3b0c7e25f9950899a42a492f0dd9ceb2` |
| `out/inc_scope.out.txt` | 其输出 | `26e1ee304ef320b3a76bfb970363c3826008dac0f84b7d2861cb12553a50ac75` |
| `out/inc_scope.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `out/prior-README.md` | 由 prior-metadata 解码的轮前副本 | `92eac45bda71009e5b5c3be89e12aea5b960fa720ce4e256b0d9cb1836f01794` |
| `out/prior-proofs__README.md` | 由 prior-metadata 解码的轮前副本 | `0020ddf35b992a258a7dd9fe8b6e20645ceeb3dc3ddb3836cfcaccdd8bf47ca7` |
| `out/prior-route-c-progress.json` | 由 prior-metadata 解码的轮前副本 | `540d3562688cdc9270c2cdc507911de2d4cac5e53816039e4a9483e80605f96d` |
| `scripts/inc_ledger.py` | 台账结构化比较 | `f1ccf96d398deefdfdccef0e1188bbbf7e27d94b2cc96d1124a2044f59c2a902` |
| `out/inc_ledger.out.txt` | 其输出（40 处差异） | `5b4fcd5b705baa9a3633a5e990dd2f3ed0c321d167bcc665558e3336d7338098` |
| `out/inc_ledger.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `scripts/inc_zip.py` | zip 与 input-corpus 逐成员比较 | `7827386fcad9b00b4ca62e6b2ae63dd6ce45fa91f4afeaef560bed832e6125a0` |
| `out/inc_zip.out.txt` | 其输出 | `3390b30558eea09f93eb3e794659da986120a21ea14c28127c987815483238fc` |
| `scripts/inc_excerpts.py` | 输入摘录 27 条记录对 audit_twenty_seven 索引 | `34f1c2f9031801695252d347801e86e3b90511f7e7ed542f351da8ba0074af7a` |
| `out/inc_excerpts.out.txt` | 其输出 | `71c92dc273bd7099680c5a7e26861d07de64b4da0d25cf50ed50999077a1f138` |
| `scripts/inc_prompt_ids.py` | 处置 §5 提示词的记录 ID 对索引与 91-SOURCES | `f1fac7ab238ecf42abac83a87b54da9236e10133e17c3029d366435d2912fdb7` |
| `out/inc_prompt_ids.out.txt` | 其输出 | `1a3d04e82fef8d3f306d4e05c712fefc518f16d983bcbfa52cbd62f529189144` |
| `scripts/inc_prompt_diff.py` | 本次记录提示词与新推荐提示词逐行比较 | `35b27ba83ff19cc09f39d776c0d779845b7919674f88aeda2fb574aa3e551533` |
| `out/inc_prompt_diff.out.txt` | 其输出 | `2950afe1063f6d2575d69123984432ddb1fe627ab7298558710d7cee4ca6a942` |
| `scripts/inc_jacobi.py` | 独立 Lanczos：[A] 窗口值 | `f56db9555e265e77e0e4ec176abaa8eaf1fd8410df3c11efa773b35264448222` |
| `out/inc_jacobi.out.txt` | 其输出（5.5 s） | `dd731599b48814b27b2a6da9e04ee711641f24409ce9cfdd901b60271066caa5` |
| `out/inc_jacobi.err.txt` | 只有 shell `time` 的计时 | `e4ed8c7c34b496c8958d5f2807d7a6cd265403ff6b070e9d4742de1ea7c3f07b` |
| `scripts/inc_algebra.py` | 部分矩刻画、基点、注 6.1、单素数坏集、尾和、[B] | `d73f6ce6b0772424afe089528122ab93596ef5124a01ab314d73cd27c5b3b46b` |
| `out/inc_algebra.out.txt` | 其输出（2.7 s） | `e95047a67fbf41ec6539ef9d2084715f979ec75444f54637b2b6d903b7cef0c7` |
| `out/inc_algebra.err.txt` | 只有 shell `time` 的计时 | `0290e8e460b0c2b9a3c3eb32e73b2e91d5f0bd42ab2388196801745d4cd816eb` |
| `scripts/inc_xpic.py` | 闭式相干态：注 5.5、最大间隙规则、audit_six、固定代数 θ | `5713403dbfd1659fe3913f6155705251797ecba9b6e0e8ba77dcd6ea86805fab` |
| `out/inc_xpic.out.txt` | 其输出（11.5 s） | `94fc68f573d73da175c26c31433c44b0c9488b032337ffb6ec0dc7ae9857d509` |
| `out/inc_xpic.err.txt` | 只有 shell `time` 的计时 | `b6e10e1f1dcc97b401d98f4d1f8aed75e90ee3facc73d2d41c6179a135751c48` |
| `rerun/route-c-o3-fpt-check.py` | 作者证据脚本副本 | `791ad492964fc07d70a16927f277d3a71e9574fe8afb2423a4b19d315a5b24ad` |
| `rerun/route-c-o3-fpt-check.rerun.out.txt` | 复跑输出（与库内逐字节一致） | `f611f0736c59b19e3622518d00602b68a681d8dae3d8bfe2b0bab3fb7e98c093` |
| `rerun/route-c-o3-fpt-check.rerun.err.txt` | 复跑 stderr（作者脚本的 numpy 警告） | `b43bc82ec7e82eb4a7c1254655bfbc64d272a1eee49b40d713708f0edb06f87d` |
| `rerun/rerun.elapsed.txt` | 复跑退出码与用时（95.0 s） | `4b0fc87a896f6cb93d7165581117093118316ae2d90549d6dcf077181b828798` |
