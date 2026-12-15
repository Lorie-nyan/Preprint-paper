# Route C O3 第八子命题 O3-CRITICAL-CASE（临界情形 $C_\pi^2=2\pi\lambda^2$ 的亏指数）处置后的最终独立增量复核报告

复核人：最终独立增量复核（单一任务，专属只读工作区）。复核日期：2026-10-10。正式基线 audit_twenty_seven。

## §0 被审对象、哈希、复核方式与操作边界

**被审对象.** 本地子命题 O3-CRITICAL-CASE（Route C 计划 O3 的第八个子命题，候选 (d)：临界情形 $C_\pi^2=2\pi\lambda^2$ 的亏指数；Jordan 剪切、平均系统的 $1/j$ 系数、有效判别量 $\Delta^{(r)}=-\frac{C_\pi}{\sqrt2}(s_r+4\hat e^\pi_\infty-\mathfrak P)$ 逐链决定类型、两链可以类型不同；$k_\infty>0$ 时平均相位的 $\log n$ 系数）。冻结稿经完整独立对抗复核：PASS，BLOCKER 0／MAJOR 0／MINOR 6（O3KR-01…O3KR-06）＋可选 3（O3KR-07…O3KR-09）。本报告复核此后的全部处置：
- 处置后正文（相对冻结稿 19 个改动块）；
- 处置文件（§5 按用户的调整不含下一项研究提示词）；
- 两份 README 的新首段、台账与预增量校验。

重点是 O3KR-01（推论 8.1 的新前提与证明）与 O3KR-07（定理 5.5(ii) 末新增的「门槛不可去掉」一段），以及作者对复核人 O3KR-07 措辞所补的范围「$\sqrt{|\Delta|}\le c_\varepsilon$」。本报告只复核，不修改任何被审文件，不开展新研究。

**行号约定.** 「第 N 行」若无说明指处置后正文；「冻结稿第 N 行」指冻结稿；「处置第 N 行」指处置文件；台账位置用键路径（`tasks[19]` 即 O3，`original_goals[2]` 即 UNVER-C-PROLATE-REALIZATION，`completed_subclaims[7]` 即本子命题的条目）。

**哈希.** 全部由本人以 `sha256sum` 与自写脚本实测，与任务说明所给值逐一一致。

| 文件（`library/` 下） | sha256 | 说明 |
|---|---|---|
| `route-c/proofs/route-c-o3-critical-case.md` | `67d223b8a1fe10b0f9d15a73a8ecc75161fad404be95eb48ea2741f150995c3a` | 处置后正文（107 237 字节，509 个换行） |
| `route-c/evidence/route-c-o3-crit-audited-draft.md` | `20d34632f260fd5c979f65c2e5f69b75e353f2f6e44089024b1d7d3516a9af2d` | 冻结稿（100 385 字节，486 个换行），与完整复核报告 §0 所记 `proof.md` 的哈希相同 |
| `route-c/reviews/route-c-o3-crit-adversarial-review.md` | `88727cd9e681c3bb0bce69fb9aecaad936830b3c84c2f12d27206ce1e8a6e1fb` | 完整复核原报告（498 个换行），与 `full-reviewer-scratch/` 中的副本逐字节相同（`cmp`） |
| `route-c/reviews/route-c-o3-crit-review-disposition.md` | `b986724ae3055ca4a80f275749f027de24ffe6d599b0624cc83392099f9e7ca2` | 处置文件（94 个换行） |
| `route-c/evidence/route-c-o3-crit-check.py` | `2b8c2d61dfd243f9139612ad411448ecf6bdf65e9e20e9c1313e7748eb1422bd` | 证据脚本，与完整复核报告 §0 所记相同，处置未改 |
| `route-c/evidence/route-c-o3-crit-check.out.txt` | `c88936a6eef6dfe14606e8a37dbaa7ce9bf99fc709596eb5344a146d1db8caaa` | 存档输出（159 行，末两行为计时与 `EXIT 0`），与完整复核报告 §0 所记相同，处置未改 |
| `route-c/evidence/route-c-o3-crit-input-excerpts.json` | `e60910b8bfcc4ac4d4c61313acce9150a258c17ed1a5e55cdadb468dd072a84a` | 与完整复核报告 §0 所记相同 |
| `route-c/evidence/route-c-o3-crit-prior-artifacts.json` | `6e11a47f6f91ca2fca3299b23a053b6424f70ec559dfe9d2572ba8db9d0b824a` | 轮前 492 个文件的 sha256 |
| `route-c/evidence/route-c-o3-crit-prior-metadata.json` | `dd5b3bd139dc35380822fc63eb89ac72b94702286c09c533bb016ba24b92b19d` | 轮前三个元数据文件的 base64 原文 |
| `route-c/evidence/route-c-o3-crit-preincremental-validation.json` | `4b512f56784b07cf1cc633730840003d9615742f1f55040c084b2a27fbb9c1e3` | 作者的预增量机械校验，`result: PASS` |
| `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` | `223a5c41…450c`、`6a31454d…5535`、`db8b8fb2…66af` | 全值与任务说明一致，也与预增量校验的 `post_disposition_sha256` 一致 |
| O3U、O3CL、O3B、O3LB、O2，替代路线库、共同规则 | `091d1b7b…feba`、`9c3f3faf…c043`、`dca338b2…467a`、`5a37734a…1a1b`、`3bed2e43…d93d`、`399cb3e0…9a40`、`47e02dda…1e1e` | 都在轮前清单中，哈希与清单一致；五个证明文件的状态行均为「完整复核 PASS、增量复核 PASS」 |

**语料与快照.**
- `NCG-RH-audit_twenty_seven.zip` 的 sha256 为 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`。本人在内存中逐成员比较 zip 的 2469 个文件与 `input-corpus/`（不解包到磁盘）：缺失 0、不同 0、多出 0（`inc_inputs.py`）。
- `input-corpus/90-INDEX.jsonl` 的 sha256 为 `27860187…9fa5`，与摘录所记 `index_sha256` 一致；摘录的 15 条记录与索引中同 id 的记录作为 JSON 对象全部相等，索引中没有重复 id。
- `git-head.txt` 为 `da86ba1b812b5fc770e22197dfd179e31b294cc0`，与预增量校验所记相同。`git-status.txt` 共 148 行，与预增量校验的 `git_status` 逐行相同（其中已含校验文件本身），全部路径都在 `Library/` 下。
- 完整复核人草稿区副本中，复核报告附表所列 19 个文件的 sha256 逐一相符；副本另有报告本身与 `checks/__pycache__/`（报告已说明后者是缓存）。

**复核方式.**
1. **范围.** 自写 `inc_scope.py`：把 library 快照逐文件与轮前清单比对，解码轮前元数据并验其哈希，检验两份 README 的后缀性质，对轮前台账与当前台账作逐键结构比较。自写 `inc_ledger_text.py`：逐字段显示台账的改动（§2、§5.3）。
2. **差异.** 自写 `inc_diff.py`（`difflib.SequenceMatcher(autojunk=False)`，行级加行内字符级），逐块对照处置文件 §2、§2 末「另外」与正文 §11；自写 `inc_struct.py` 比较显示式、式号、节标题、陈述标题，并查表格行中数学式内的裸竖线（§3.1、§3.2）。
3. **数学.** 对处置新写或改写的每一处数学陈述独立手推（§3.3）。另写两个与作者脚本、完整复核人脚本都不共享代码的核验脚本：
   - `inc_sym.py`：sympy 核对 O3KR-07 的平移与门槛分段、O3KR-04 的 $L=0$ 条件与系数分解、(0.2) 的两种写法与 (iv) 的表；
   - `inc_chain.py`：本人从定义写的一阶形式积分器（$\Delta\alpha_m$ 解析计算以避免相消），在 $J=10^6$ 上直接检验 O3KR-07 所引交错余项的符号与 O3KR-04 的「$k_1\ne0$ 而 $L=0$」。
4. **证据.** 作者脚本复制到本人草稿区，以 `python3 -I` 原样复跑并逐字节比对；核对 §9 新写的数（§4）。
5. **处置文件、README、台账与校验.** 逐条对照处置文件、完整复核报告与正文；对 O3B §8.2 (M3)、O3U 定理 B′(ii)、替代路线库 §8 模板、上一轮处置 §5 作原文对照；自写 `inc_validation.py` 复算预增量校验的哈希、差异行数与占位标记（§5）。

**操作边界（已遵守）.**
- **写入范围.** 只在 `/home/user/work/o3h-review/incremental-scratch/` 写文件：脚本在 `scripts/`，输出在 `out/`，作者脚本的复跑副本与其输出在 `rerun/`，另有本报告。未写 `/home/user/RH` 与只读工作区的任何位置。
- **禁止事项.** 未做任何 git 操作，未联网，未运行 session_open.py，未分配 rev，未改正式语料。
- **Python 的运行方式.** 全部 Python 以 `python3 -I` 运行，脚本放在草稿区，以路径参数读取快照文件。作者脚本只在复制到草稿区后运行。`input-corpus/` 中的脚本与完整复核人的脚本一律未执行，只读其源码与输出。
- **后台运行.** 作者脚本的复跑以后台命令运行，标准输出、标准错误与计时都重定向到草稿区 `rerun/`。运行环境在其自身的任务目录中另记了该命令的终端状态，不是本人脚本写入，不涉及快照与语料。
- **读取范围.** 只读取只读工作区 `incremental-review/` 与本人草稿区；未读取完整复核时的工作区 `full-review/`（处置 §1 对该工作区内容的描述因此只能对照报告核对，见 §5.1）。
- **环境与代理.** Python 3.13.16，numpy 2.5.3、mpmath 1.3.0、sympy 1.14.0（无 scipy）。本任务只有本复核人一位，未派生其它代理。

## §1 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 5／可选 3／信息 5。不需要再做增量复核（前提是只作文字处置）。**

五条 MINOR 都不改任何定理、证明、式号、行间公式或证据输出：
- 定理 5.5(ii) 末新增段所引复核人数值的符号与本段约定 $e^{\rm sm}_m=\eta(-1)^m$ 相反（复核人用的是 $-0.3(-1)^m$，本段公式下 $\eta=+0.3$ 会使该链更加双曲，本人独立积分器已确认）；另外「$|\eta|\ge$」在等号时 $\Delta'=0$ 不判定，应为「$>$」。同句被搬进了台账三处英文摘要（O3KI-01）。
- O3KR-01 的同类遗漏残留：第 472 行、台账 `local_resolution_note` 与拟在 Z1 登记的 `z1_followups[22]` 转述「$\Delta^{(r)}$ 的符号决定类型」时没有带按链的余项条件（O3KI-02）。
- 台账第 (4) 项仍是作者已在正文纠正的、缺少范围的「门槛与 $|\Delta|$ 同阶」（O3KI-03）。
- 台账 `conditional_input` 把定理 7.1（非临界，(L∞)）列入以临界类 (K) 为输入的类定理（O3KI-04）。
- 第 97 行对 O3B (M3) 的转述（「平均相位含 $\log n$ 项」）与新的第 73、433 行及注 7.2 不一致（O3KI-05）。

要点：
- **哈希与范围.**
  - 所列 sha256 全部与实测一致；zip 与 `input-corpus/` 逐成员相同。
  - 冻结稿与原报告未被改动，原报告与复核人副本逐字节相同；证据脚本与输出与完整复核报告 §0 所记相同。
  - 相对轮前 492 个文件，只改了三个元数据文件，没有缺失；新增 10 个文件都属于本次记录。两份 README 的旧文本是新文本的精确后缀。
  - 台账只在 O3 任务、UNVER-C-PROLATE-REALIZATION 目标、`local_research` 与 `history` 中有改动，`recommended_next_task` 未改；history 前 88 条与轮初逐条相同，只追加 1 条。
- **差异对账.** 19 个改动块（最小改动行数 59）都对应处置文件 §2、§2 末「另外」或 §11，没有处置之外的改动。36 个行间公式、20 个式号、20 个节标题、25 个陈述标题逐项不变；裸竖线的自查修正只改排版。处置表的两处「位置」标注不准（O3KI-06）。
- **逐条处置.**
  - **O3KR-01（重点）**：推论 8.1 的新前提与定理 5.5(i)(ii)(iv)、推论 6.1 的假设逐种情形对应，没有遗漏；只有可数谱线、(R$_\Sigma$) 而 $\eta\ge\eta_*$ 的双曲链要靠 §0 第 6 条及证明的直接合并（O3KI-10，信息）。§0 第 4 条 (iv) 的新句首与之一致。同类遗漏残留于他处（O3KI-02）。
  - **O3KR-02、-03、-05、-06、-08、-09**：正确，没有引入新错误。§10 现已逐项、按序符合模板，audit_five、audit_six 的理由与 §2 一致。
  - **O3KR-04**：新转述与 O3B 第 378 行一致。本人独立推出 $L=0\iff c_\varepsilon k_1=\mathsf D_{21}-k_\infty\mathsf D_{12}$ 与 $\Omega=0$ 线时 $k_1=0$、$L=-\frac{\sqrt{2\kappa}}4c_0\ne0$，并以独立积分器在一条 $k_1=-0.0675$ 的非临界链上测得 $L=0.00000$（另一链 $0.27263$，预言 $0.27264$）。残留见 O3KI-05、O3KI-09。
  - **O3KR-07（重点）**：数学都成立。
    - 交错余项等价于平移 $\hat e^\pi_\infty$，两链 $\Delta^{(r)}$ 都移动 $-2\sqrt2C_\pi\eta$，门槛确不可去掉。
    - 作者补的范围正确：(5.8) 在 $\sqrt{|\Delta|}\le c_\varepsilon$ 时等于 $\frac{2|\Delta|}{31c_\varepsilon\phi^2(1+\Pi^*)^2c_B}$，此外与 $\Delta$ 无关；在线性区与必要门槛之比不超过 $0.0123$，[theorem_one] 例为 $3.850\times10^{-4}$ 对 $\frac14$。
    - 与 O3U 定理 B′(ii) 的对照准确；§0 第 79 行与 [theorem_one] 的新判读正确。
    - 问题只在所引数值的符号与「$\ge$」（O3KI-01），以及台账未同步范围（O3KI-03）。
- **证据.** 作者脚本复跑 83.1 s，前 157 行与存档逐字节相同（sha256 `cdb462f5…fda8`，同完整复核报告 §4.1），只差计时行与存档的 `EXIT 0`。§9 新写的数与存档输出、复核人报告与原始输出一致（[C] 的存档标签见 O3KI-08）。
- **处置文件、README、台账与校验.**
  - 处置 §1–§3 的陈述与报告相符，§3 记下的复核人观察四条属实；§5、§6 对用户调整的处理与任务说明一致，不给下一项研究提示词、不设定时任务。
  - 两份 README 没有越界陈述。台账其余字段准确，O3 保持 `partially_proved`，正式状态 `OPEN`。
  - 预增量校验的结论、计数与哈希和快照一致，只有自身哈希一项与占位模式的构成两处记录不准（O3KI-07）。

## §2 范围与哈希核对

### 2.1 冻结稿、原报告与证据

- 冻结稿的实测哈希 `20d34632…9af2d` 等于完整复核报告 §0 所记 `proof.md` 的哈希（报告还记录它与当时 `library/proofs/`、`library/evidence/` 中的两份副本逐字节相同），故冻结稿未被改动。
- 原报告与 `full-reviewer-scratch/route-c-o3-crit-adversarial-review.md` 逐字节相同（`cmp` 无输出，两者哈希都是 `88727cd9…e1fb`）。
- 证据脚本 `2b8c2d61…22bd` 与输出 `c88936a6…8caaa` 都等于完整复核报告 §0 的表中所记；`full-reviewer-scratch/author-rerun/` 中的作者脚本副本也是 `2b8c2d61…22bd`。处置文件「脚本与输出逐字节不变」属实。

### 2.2 library 快照与轮前清单（`inc_scope.py`）

| 项 | 结果 |
|---|---|
| 轮前清单条目 | 492 |
| 其中哈希不变 | 489 |
| 被改动 | `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`，恰为允许改动的三个元数据文件 |
| 缺失 | 0 |
| 新增 | 10 个，全部属于本次记录：正文 `route-c/proofs/route-c-o3-critical-case.md`；两份复核文件 `route-c/reviews/route-c-o3-crit-adversarial-review.md`、`route-c/reviews/route-c-o3-crit-review-disposition.md`；证据 `evidence/route-c-o3-crit-` 下的 `audited-draft.md`、`check.py`、`check.out.txt`、`input-excerpts.json`、`prior-artifacts.json`、`prior-metadata.json`；预增量校验 `preincremental-validation.json` |

被复用的 O3U、O3CL、O3B、O3LB、O2、替代路线库与共同规则都在「不变」的 489 个之中。

### 2.3 轮前元数据与两份 README

- 轮前元数据的 `_note` 记 `file_count: 492`。三份 base64 原文解码后的 sha256 都与元数据所记一致，也都等于轮前清单中同名文件的哈希。
- 两份 README 的轮前文本都是新文本的**精确后缀**：
  - `README.md`：新增前缀 2 126 字节；
  - `route-c/proofs/README.md`：新增前缀 1 092 字节。

  两者都只多出一段首段与其后的空行，以「以下历史导航原样保留」结尾。

### 2.4 台账的结构比较

- 顶层键集合与顺序不变。有改动的顶层键只有 `original_goals`、`tasks`、`history`、`local_research` 四个；`recommended_next_task` 未改，仍为 `O3`（在允许改动之列，未改不违规，见 §5.3）。`current_delivery`、`delivery`、`baseline`、`release` 等其余键逐字节不变。
- 任务与目标的 id 序列不变。只有 `tasks[19]`（O3）与 `original_goals[2]`（UNVER-C-PROLATE-REALIZATION）有改动，其余 20 个任务与 5 个目标逐对象相同。
- 叶级差异共 23 处，全部落在上述四个键内：
  - `tasks[19]` 中，列表只在末尾追加：
    - `proof_files` 7→8，`audit_files` 14→15，`evidence_files` 64→71，`audit_disposition_files` 7→8；
    - `completed_subclaims` 7→8，`z1_followups` 21→24。
  - `tasks[19]` 中改写的值：`resolved_scope`（只在末尾追加第八子命题一段）、`remaining_gap`、`next_action`、`full_audit_result`、`full_scope_coverage.decision`。
  - `original_goals[2]` 中，`proof_files` 10→11、`audit_files` 21→22 只在末尾追加，`local_resolution_note` 改写。
  - `local_research` 中改写的值：`current_subclaim`、`incremental_review`（`PASS`→`not_yet_run`）、`next_task`、`next_task_reason`、`expected_next_formal_release`、`round_started_by`、`next_round_decided_by`；`previous_subclaims_this_task` 6→7，只在末尾追加。
- `history`：88→89，前 88 条与轮初逐条相同，只追加 1 条（`O3_critical_case_full_review`），没有重复条目。
- O3 的 `status` 保持 `partially_proved`；目标的 `baseline_status` 为 `OPEN`，`local_resolution` 保持 `partially_resolved`。

结论：范围与哈希全部符合任务说明的要求。

## §3 差异与处置逐条核对

### 3.1 差异对账（`inc_diff.py`）

冻结稿 486 行、处置后正文 509 行（按换行计）。`SequenceMatcher(autojunk=False)` 给出 19 个改动块：冻结稿侧触及 18 行，处置后侧 41 行，合计 59 行，与预增量校验的 `proof_diff_vs_frozen_draft_changed_lines_minimal: 59` 相同。逐块对照如下。

| # | 冻结稿 → 处置后 | 改动 | 对应的处置 |
|---|---|---|---|
| 1 | 3 → 3 | 状态行改为「完整独立对抗复核 PASS（…均已处置）；提交最终独立增量复核；见 §11」 | §2 末「另外」：状态行回写 |
| 2 | 48 → 48 | §0 第 2 条 (ii)：「存在解，对每个 $c_2$」改为「对每个 $c_2<4\sqrt{\lvert\Delta\rvert}$，存在解与 $c_1>0$」 | O3KR-02 |
| 3 | 61 → 61 | §0 第 4 条 (ii)：量词改为「对每个 $z$ 与每个 $c_2$，有解」 | O3KR-02 |
| 4 | 63 → 63 | §0 第 4 条 (iv) 句首加「在 (i)(ii) 各自的条件下（…）」 | O3KR-01 |
| 5 | 73 → 73 | §0 **第 7 条**（定理 7.1）对 (M3) 的转述 | O3KR-04（处置表写「§0 第 6 条」，见 O3KI-06） |
| 6 | 79 → 79 | §0 第 9 条第二小条末加「门槛不可去掉，交错余项可以改变链的类型」 | O3KR-07（处置表称「§0 断点条」，见 O3KI-06） |
| 7 | 138 → 138 | §2 记号段：$\langle E''\rangle^S_j$ 改为 $\mathcal D_j$ | O3KR-03 |
| 8 | 230 → 230 | 注 4.2：「（§5.2）」改为「（定理 5.5 第 1、2 步）」 | O3KR-03 |
| 9 | 347 → 347 | 定理 5.5(ii) 末追加「门槛不可去掉…」一段 | O3KR-07 |
| 10 | 433 → 433 | 注 7.2 对 (M3) 的转述与「$c_\varepsilon k_1=\mathsf D_{21}-k_\infty\mathsf D_{12}$ 时 $L=0$」 | O3KR-04 |
| 11 | 438 → 438 | 推论 8.1 的前提按链写出 | O3KR-01 |
| 12 | 440 → 440 | 推论 8.1 的证明 | O3KR-01 |
| 13 | 450 → 450 | §9 开头：三项递推 O2 (5)、漂移来源、复核人一阶形式的精度 | O3KR-08 |
| 14 | 457 → 457 | §9 [K]：两处裸竖线改为 `\lvert…\rvert`，判读末加交叉尺度 | 自查（排版）＋O3KR-09 |
| 15 | 461–462 → 461–462 | §9 [C] 实测栏删去一句、判读改写；[theorem_one] 判读改写 | O3KR-05；O3KR-07 |
| 16 | 插入 → 480–482 | §10 补「路线 audit_five、audit_six（阻断）」「本次记录选择继续的路线与依据」「本次记录实际完成的证明或反证及其文件位置」 | O3KR-06 |
| 17 | 482 → 485 | §10 末项改为不给下一项研究提示词 | §2 末「另外」 |
| 18 | 486 → 489–493 | §11：完整复核摘要 | §2 末「另外」（§11 写入复核结果） |
| 19 | 插入 → 495–509 | §11：处置摘要与增量复核占位 | 同上 |

每一处改动都对应处置文件 §2 的某一条、§2 末「另外」或 §11，没有处置之外的改动。

### 3.2 结构不变量（`inc_struct.py`）

| 项 | 冻结稿 | 处置后 | 结论 |
|---|---|---|---|
| 行间公式 `$$…$$` | 36 | 36 | 内容逐个相同 |
| 式号 `\tag{}` | 20 | 20 | 相同：(0.1)(0.2)、(3.1)(3.2)、(4.1)–(4.5)、(5.1)–(5.8)、(6.1)、(7.1)(7.2) |
| 节标题 | 20 | 20 | 相同 |
| 陈述标题（引理、定理、命题、推论、注、定义） | 25 | 25 | 相同 |
| 行内数学定界符逐行成对 | 是 | 是 | — |
| 表格行数学式内的裸竖线 | 2 处（冻结稿第 457 行 $u_j$ 与 $\log u$ 两边的竖线） | 0 | 自查的修正属实 |
| 表格各行的列数（屏蔽数学式后） | 一致 | 一致 | — |

处置文件「36 个行间公式与全部式号不变」实测成立。

### 3.3 逐条处置核对

#### O3KR-01（重点）：推论 8.1 的新前提与证明

**新前提与所引结果的逐项对应.** 推论 8.1 现在要求：(K) 的数列条件（满足 (C) 的谱线分解，含 $C_\pi\ne0$ 的 $\pi$ 线，$\hat e^\pi$ 满足 (E$^\pi$)）；对 $\Delta^{(r)}>0$ 的链，$e^{\rm sm}$ 满足 (R$_\Sigma$) 且谱线有限或满足 (C$_2$)；对 $\Delta^{(r)}<0$ 的链，(R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$。逐种情形对照：

| 情形 | 推论 8.1 的前提 | 承载的结果 | 对应 |
|---|---|---|---|
| 椭圆链，谱线有限 | (R$_\Sigma$) | 定理 5.5(i)：「设 $\Delta>0$ 与 (R$_\Sigma$)，谱线有限」 | 一致 |
| 椭圆链，可数谱线 | (C)、(R$_\Sigma$)、(C$_2$) | 推论 6.1(b)：「$\Delta^{(r)}>0$、(R$_\Sigma$) 与 (C$_2$)」 | 一致 |
| 双曲链，谱线有限 | (R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$ | 定理 5.5(ii)：「$e^{\rm sm}\equiv0$（或 (R$_\Sigma$)）」或「只有 (R$_\eta$)…$\eta<\eta^{(r)}_*$」 | 一致 |
| 双曲链，可数谱线，$\eta<\eta^{(r)}_*$ | 同上 | 推论 6.1(a) | 一致 |
| 双曲链，可数谱线，(R$_\Sigma$) 而 $\eta\ge\eta^{(r)}_*$ | 同上 | 推论 6.1(a) 的陈述只写 (R$_\eta$)；这一情形由 §0 第 6 条「定理 5.5(ii)（极限点半边）对可数谱线成立」覆盖，证明是定理 5.5 第 1 步（(R$_\Sigma$) 下 $U$ 进入 $P^\ell$）与推论 6.1(a) 截断论证的直接合并 | 实质成立，陈述层面可补一句（O3KI-10，信息） |
| (iv) 的表 | 两链的条件分别满足，且 $\Delta^{(r)}\ne0$ | 定理 5.5(iv)（「椭圆侧满足 (i) 的条件、双曲侧满足 (ii) 的条件时」）与推论 6.1 | 一致 |

- **没有遗漏.** 椭圆侧不再允许 (R$_\eta$) 代替 (R$_\Sigma$)，可数谱线椭圆侧要求 (C$_2$)，正是 O3KR-01 所缺的两项。
- **没有实质多余.** 推论对两侧都要求 (E$^\pi$) 的速率，比双曲侧所需（只要收敛）强；但 (E$^\pi$) 是 (K) 的一部分，与定理 5.5 的统一设定一致，不构成多余的新前提。
- **证明.** 「所列条件即定理 5.5(i)(ii) 与推论 6.1 对各条链的假设（O3U 引理 3.1′ 保证 $a_m>0$、$b_n=0$）；由定理 5.5(i)(ii)(iv) 与推论 6.1 得证」，与上表一致。
- **§0 第 4 条 (iv).** 句首「在 (i)(ii) 各自的条件下（椭圆侧 (R$_\Sigma$) 且谱线有限或满足 (C$_2$)；双曲侧 (R$_\Sigma$)，或 $\eta<\eta^{(r)}_*$）」与推论 8.1 的前提逐字对应。另注意：§0 第 4 条 (ii) 只写了 (R$_\eta$) 与「$e^{\rm sm}\equiv0$ 时无条件」，没有写 (R$_\Sigma$)；这比定理 5.5(ii) 窄，不是过度主张（O3KI-10）。

**其它转述.** 我逐处检索了正文、两份 README、台账、处置文件与 history 中转述推论 8.1 或亏指数判定的地方。
- **推论 8.1 本身的转述都带上了条件**（多数经命名 $(\mathrm S^{\rm crit}_{\mathcal P,\sigma})$ 带上，该命名现包含按链的余项条件）：
  - 正文：§1.3、§2 Q-CIRCULAR、§10「条件」一项；
  - 两份 README；
  - 台账：`resolved_scope`/`scope` 第 (7) 项、`remaining_gap`、`full_scope_coverage.decision`、`decides`、`z1_followups[21]`、`local_resolution_note`；
  - 处置文件 §1、§2。
- **作为结论转述「$\Delta^{(r)}$ 的符号决定类型」而没有带余项条件的有三处（另有 history 一处）**，与 O3KR-01 指出的问题同类，见 **O3KI-02**：
  1. 第 472 行（§10「断点位置与目前最强的严格结论」第一小条）：「临界有限谱线类（及可数谱线的双曲半边）的亏指数由 $\Delta^{(r)}$ 的符号决定」。这一行冻结稿已有，不在本次记录改动之内，但与新写的 §0 第 4 条 (iv) 不一致。
  2. `original_goals[2].local_resolution_note`：「临界情形 $C_\pi^2=2\pi\lambda^2$ 的有限谱线类与满足 (C) 的可数谱线类，链 r 的类型由有效判别量 $\Delta^{(r)}$ 的符号逐链决定」。
  3. `tasks[19].z1_followups[22]`（拟在 Z1 登记的文本）：「临界类的亏指数由有效判别量 $\Delta^{(r)}$ 的符号逐链决定」。
  4. `history[88]` 中文段同样未带条件，但其英文段写明了推论 8.1 的按链条件。

  (K) 只要求 $e^{\rm sm}$ 有界，不含 (R$_\Sigma$)，所以照字面读，这几处把椭圆侧推广到了 (R$_\eta$) 情形，正是 O3KR-01 依注 5.9、§9 [theorem_two] 所指出的不覆盖情形。

结论：推论 8.1 及其证明、§0 第 4 条 (iv) 的处置正确，没有引入新错误；同类遗漏残留于上列几处（O3KI-02）。

#### O3KR-02：§0 的量词

- 第 48 行：「(ii) $\Delta<0$：对每个 $c_2<4\sqrt{|\Delta|}$，存在解与 $c_1>0$，使 $|W_n|\ge c_1e^{c_2n^{1/4}}$」。定理 4.1(ii)：「对每个 $c_2<4\sqrt{|\Delta|}$，存在 $j_4\ge j_0$、在 $j\ge j_4$ 上的解 $W$ 与 $c_1>0$」。量词顺序一致（摘要省去 $j_4$，无碍）。
- 第 61 行：「对每个 $z$ 与每个 $c_2<4\sqrt{|\Delta^{(r)}|}$，有解满足 $|W_j|\ge c_1e^{c_2j^{1/4}}$（$\eta=0$ 时）」。定理 5.5(ii)：「对每个 $z$ 与每个 $c_2<4\sqrt{|\Delta|}$，链方程有解满足…」。一致。
- 处置未采用「在定理 4.1 第 4 步补强形式」的另一选项，理由（结论不需要强形式）成立。

#### O3KR-03：记号与引用

- 第 138 行：$\Lambda^S_j-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+\mathcal D_j$（$k_j$、$\mathcal D_j$ 见命题 5.3）。独立核对：
  - $\Lambda_j=I+\varepsilon_j\bar N_j+\langle E''\rangle_j$，$\bar N_j=\widehat N(\mu_j,1-\mu_j^2)$；
  - $S^{-1}\widehat N(\mu,k)S=\widehat N(\mu-\mu_\infty,k)$；
  - $\widehat N(\delta\mu,1-\mu_j^2)-\widehat N(\delta\mu,k_j)=\begin{pmatrix}0&0\\k_j-(1-\mu_j^2)&0\end{pmatrix}=\langle\varrho^{\rm lin}\rangle_j\,\mathrm{Nil}(1)$。

  故 $S^{-1}\Lambda_jS-I=\varepsilon_j\widehat N(\delta\mu_j,k_j)+S^{-1}\langle E''\rangle_jS+\varepsilon_j\langle\varrho^{\rm lin}\rangle_j\mathrm{Nil}(1)$。末两项之和正是命题 5.3 的 $\mathcal D_j:=S^{-1}\langle E''\rangle_jS-\varepsilon_j\begin{pmatrix}0&0\\-\langle\varrho^{\rm lin}\rangle_j&0\end{pmatrix}$，也是 §0 第 3 条的写法，$k_j$ 即 (5.3)。一致，原先「算两次」的问题消除。
- 注 4.2：「结构性余项都是 $O(j^{-3/2})$（定理 5.5 第 1、2 步）」。第 1 步列出并入 $\widehat R_j$ 的「$O(j^{-3/2})$ 的结构性项」，第 2 步给出 O3CL 第 2、3 步余项的界 $K\|\widehat R_j\|+Kj^{-3/2}+K\varepsilon_j\|U_j\|$。引用位置正确。

#### O3KR-04：(M3) 的转述（第 73、433 行）

- **O3B 原文**（O3B 第 378 行）：「对调制链，图卡相位可能含对数漂移（例如 $C_\pi\ne0$ 时，…若 $k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零，则 $\sum\varepsilon_j(k_j-k_\infty)$ 发散如 $\log n$），而一般的 $\mathcal S$ 类符号不保证有渐近展开；即使有正规形，也没有理由说明阿基米德的参数值应当延续。」
- 新转述「(M3) 只指出 $k_1\ne0$ 时 $\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散，没有写系数」与原文一致；「$k_1$ 单独给出的系数是 $c_\varepsilon k_1/(2\sqrt{k_\infty})$」是正文自己的计算（由 $\omega_j\approx\varepsilon_j\sqrt{k_j}$），措辞没有再归于 (M3)。
- **独立推导**（`inc_sym.py` [c]）。由 (7.1)(7.2)，$L=\Delta_1/\sqrt{\kappa k_\infty}$，$\sqrt{\kappa k_\infty}=2c_\varepsilon\sqrt{k_\infty}$，$\Delta_1=c_\varepsilon\bigl(c_\varepsilon k_1-\mathsf D_{21}+k_\infty\mathsf D_{12}\bigr)$。于是：
  - $L=\frac{c_\varepsilon k_1}{2\sqrt{k_\infty}}-\frac{\mathsf D_{21}}{2\sqrt{k_\infty}}+\frac{\sqrt{k_\infty}}2\mathsf D_{12}$，三项与注 7.2 所列逐一相同（$-\frac{\mathsf D_{21}}{2\sqrt{k_\infty}}=\frac{\sqrt{2/\kappa}\,C_\pi\mathfrak P}{2\sqrt{k_\infty}}$，$\frac{\sqrt{k_\infty}}2\mathsf D_{12}=-\frac{\sqrt{2\kappa k_\infty}}4c_0$）；
  - $L=0\iff c_\varepsilon k_1=\mathsf D_{21}-k_\infty\mathsf D_{12}$；
  - 只有 $\Omega=0$ 线时 $C_\pi=0$，故 $k_1=0$、$\mathsf D_{21}=0$、$k_\infty=1$，$L=\frac12\mathsf D_{12}=-\frac{\sqrt{2\kappa}}4c_0\ne0$（$c_0\ne0$）。

  注 7.2 新增的一句成立。
- **数值**（`inc_chain.py` T2，本人积分器，$J=10^6$）。取非临界 $\lambda=1$、$\sigma=\frac12$、$C_\pi=1.2$，加 $\Omega=0$ 线，$c_0=-0.0619427$（按上式使 $L^{(0)}=0$）。
  - 链 $r=0$：$k_1=-0.0675\ne0$，零点拟合（1701 个零点，$[2\times10^4,10^6]$）得 $L=+0.00000$（首项系数也放开时为 $+0.00001$）；
  - 链 $r=1$：预言 $L^{(1)}=0.27264$，实测 $0.27263$。

  「$L$ 可以在 $k_1\ne0$ 时为零」得到直接的数值确认。
- **残留.** 第 97 行（§1.2，冻结稿已有）仍说「O3B §8.2 (M3) 指出 $k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零时**平均相位含 $\log n$ 项**，但没有给出系数」。这与第 73、433 行的「只指出…$\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散」不一致；按注 7.2，「$k_1\ne0$ 时平均相位含 $\log n$ 项」一般也不成立。见 **O3KI-05**。
- **措辞.** 注 7.2 的「(M3) 以 $k_1$ 是否为零判断 $\log n$ 项的推理本身不完整」略强于 (M3) 的字面：(M3) 只给出单向、带「可能」的例子，并没有以「$k_1$ 是否为零」作双向判据；「$k_1=0$ 而 $L\ne0$」不与 (M3) 的字面矛盾。见 O3KI-09（信息）。

#### O3KR-05：§9 [C]

- 作者脚本第 331 行起的 [C] 组确是 30 条线的有限谱线链（`hdr('[C] countable class, hyperbolic half: 30 lines …')`）。
- 新判读与复核人的建议逐句相同：(C$_2$) 对有限谱线自动成立，两条链都在定理 5.5(i)(ii) 之内，有限截断的数值不能说明 (C$_2$) 的必要性。实测栏也删去了「在推论 6.1 的证明范围之外」。
- 另见 O3KI-08（可选）：存档输出第 140 行的标签仍是「(elliptic; outside the proved countable statement)」。

#### O3KR-06：§10 与替代路线库 §8 模板

模板（替代路线库第 98–110 行）共 11 项。§10 现有各项及其顺序：

| 模板项 | §10 | 顺序 |
|---|---|---|
| 原目标及精确量词 | 第 470 行 | 1 |
| 断点位置与目前最强的严格结论 | 第 471–474 行 | 2 |
| 障碍类型及证据强度 | 第 475 行 | 3 |
| 路线 A（关键引理；输入；损失；是否换对象；已检验到哪步；下一步） | 第 476 行 audit_one，六项俱全 | 4 |
| 路线 B（同上，说明机制差异） | 第 477 行 audit_two（机制差异：标量化） | 5 |
| 路线 C 及更多适用路线；排除路线须说明理由 | 第 478–480 行 audit_three、audit_four、audit_five/audit_six（新增，带理由） | 6 |
| 本次记录选择继续的路线与依据 | 第 481 行（新增） | 7 |
| 本次记录实际完成的证明或反证及其文件位置 | 第 482 行（新增） | 8 |
| 尚未解决的最小断点 | 第 483 行 | 9 |
| 原目标是否结清 | 第 484 行 | 10 |
| 建议下一项研究任务及可直接发送的提示词 | 第 485 行（按用户决定不给） | 11 |

- 逐项、按序符合模板。
- **新加三项与 §2、§3–§8 的一致性.**
  - audit_five 的排除理由（$V_j$ 的条件数 $\asymp j^{1/4}$，$V_{j+1}^{-1}V_j-I$ 的量级 $j^{-1}$ 不可和）与 §2 audit_five 行、§4「不剪切时的断点」一致；
  - audit_six 的排除理由（O3U 定理 B′ 的常数在 $\lambda_c$ 处不一致，极限过程不给出临界链本身的类型）与 §2 audit_six 行（「常数 $\varkappa_V$ 与 $\lambda_c$ 处发散」）一致；
  - 「本次记录实际完成…」所列与 §1.3 的「证明」清单逐项相同。
- 两处小的表述（信息，O3KI-12）：
  - 「audit_two、audit_three 只在光滑链上适用」对 audit_two 略简。§2 的说法是：一般链上 audit_two 需先平均，所需 $Q^{\rm eff}$ 即命题 5.3，故不另立。
  - audit_two–audit_four 各项没有逐项写出关键引理、输入、损失等，而以 §2 的表为准。完整复核没有就此提出要求。

#### O3KR-07（重点）：定理 5.5(ii) 末新增的一段

逐句核对第 347 行新增的文字。

1. **「交错余项 $e^{\rm sm}_m=\eta(-1)^m$ 等价于把 $\hat e^\pi_\infty$ 移动 $\eta$」.**
   - $\hat e^\pi_m$ 是 $e^{\rm str}$ 中 $(-1)^m$ 的系数（命题 5.3(a) 的证明写 $c^\pi_m=C_\pi\sqrt m+\hat e^\pi_m$）。把 $\eta(-1)^m$ 从 $e^{\rm sm}$ 移入 $e^{\rm str}$，同一数列得到 $\hat e^\pi_m\mapsto\hat e^\pi_m+\eta$ 的新分解，(E$^\pi$) 的速率不变，新分解的 $e^{\rm sm}$ 少了这一项。成立。
2. **「两条链的 $\Delta^{(r)}$ 都移动 $-2\sqrt2\,C_\pi\eta$」.**
   - 由 (0.2)，$\Delta^{(r)}$ 中 $\hat e^\pi_\infty$ 的系数为 $-\frac{C_\pi}{\sqrt2}\cdot4=-2\sqrt2C_\pi$，与 $r$ 无关。sympy 对 $s_r=\pm1$ 都给出 $-2\sqrt2C_\pi\eta$（`inc_sym.py` [a]）。成立。
3. **「符号适当且 $|\eta|\ge|\Delta|/(2\sqrt2|C_\pi|)$ 时链的类型改变」.**
   - $\mathrm{sgn}(C_\pi\eta)=\mathrm{sgn}\,\Delta$ 且 $|\eta|>|\Delta|/(2\sqrt2|C_\pi|)$ 时，新分解的 $\Delta'$ 与 $\Delta$ 异号且非零。新分解（谱线有限、$e^{\rm sm}\equiv0$，故 (R$_\Sigma$) 成立）适用定理 5.5(i) 或 (ii)，类型确实改变；这也严格说明了「门槛不可去掉」。
   - 但**等号时** $\Delta'=0$，定理 5.5(iii) 不判定（注 5.8 的启发式预言极限点，即双曲链在等号处类型不变）。所以「$\ge$」应为「$>$」。
   - 复核人原建议是「$\ge$ … 时**可**改变」，处置改成了确定的「改变」。见 **O3KI-01**。
4. **所引数值.** 复核人输出 `full-reviewer-scratch/checks/ind_esm_tests.out.txt` 原文是：
   - `[e1] e^sm = -0.30 (-1)^m (counted here as e^str): effective Delta^(0) = +0.3545`；
   - 链 $r=0$、$\lambda=1$、$C_\pi=\sqrt{2\pi}>0$（脚本第 14、18 行：`Cp = math.sqrt(2*PI)*lam`，`estr=[(PI, lambda m: -e, …)]`，`ehat_inf=-eta`）；
   - 实测 $\Delta_{\rm meas}=0.35466$，零点 17（预言 16.4），$w=2.404$；$\eta=0.05$ 时 $\Delta=-1.418$。

   数值本身与正文所引的 $\Delta=-1.7725\to0.3545$ 一致；**符号却不一致**：在正文本段的约定 $e^{\rm sm}_m=\eta(-1)^m$ 下，复核人的余项是 $\eta=-0.3$。按本段自己的公式，$\eta=+0.3$ 会把同一条链（§9 [K]/[theorem_one] 的默认构型：$\lambda=1$，$C_\pi=\sqrt{2\pi}$，$r=0$，$\Delta=-\sqrt\pi=-1.7725$）移到 $\Delta'=-1.7725-4\sqrt\pi\cdot0.3=-3.8994$，链更加双曲，不会变成极限圆。

   本人另以独立积分器在 $J=10^6$ 上直接验证（`inc_chain.py` T1）：

   | $e^{\rm sm}_m$ | 拟合 $Q_j/\sqrt j$ | 预言 $4\Delta'$ | 类型与实测 |
   |---|---|---|---|
   | $0$ | $-7.08981$ | $-7.08982$ | 双曲，增长率 $5.3254$（$4\sqrt{\lvert\Delta\rvert}=5.3253$） |
   | $+0.3(-1)^m$ | $-15.59759$ | $-15.59759$ | **双曲**，增长率 $7.8987$（$7.8988$），$[10^4,10^6]$ 无变号 |
   | $-0.3(-1)^m$ | $+1.41797$ | $+1.41796$ | 椭圆，变号 16（预言 16.4），包络 $j^{5/8}\lvert u\rvert$ 为 $1006/1012/1015$，Wronski 量 $1.0000000$ |

   作者自己的 §9 [K]「$\hat e^\pi=+0.5$：两链同为双曲」一行也说明：正的 $\hat e^\pi$ 移动使 $C_\pi>0$ 时的 $r=0$ 链更加双曲。

   这一符号错误同样出现在台账的三处英文摘要中（`tasks[19].full_audit_result`、`completed_subclaims[7].full_audit_result`、`history[88]`）：「an alternating remainder eta (-1)^m … (reviewer: eta = 0.3 turns Delta = -1.7725 into a limit-circle chain …)」。处置表 O3KR-07 行的「问题」栏写的是「交错余项 $-0.3(-1)^m$」，是对的。见 **O3KI-01**。
5. **「(5.8) 的门槛在 $\sqrt{|\Delta|}\le c_\varepsilon$ 时（此时 $\varkappa_c=c_\varepsilon/\sqrt{|\Delta|}$）与 $|\Delta|$ 同阶，只是常数保守」.** 由 (4.2)，$c=c_\varepsilon$，$\omega'_c=\sqrt{|\Delta|}/c_\varepsilon$。
   - $\sqrt{|\Delta|}\le c_\varepsilon$ 时 $\varkappa_c=1/\omega'_c$，(5.8) 化为 $\eta^{(r)}_*=\frac{2|\Delta|}{31c_\varepsilon\phi^2(1+\Pi^*)^2c_B}$，关于 $|\Delta|$ 线性；
   - $\sqrt{|\Delta|}\ge c_\varepsilon$ 时 $\varkappa_c=\omega'_c$，$\eta^{(r)}_*=\frac{2c_\varepsilon}{31\phi^2(1+\Pi^*)^2c_B}$，与 $\Delta$ 无关；
   - 两式在 $|\Delta|=c_\varepsilon^2$ 处连续（sympy，`inc_sym.py` [b]）。$\Pi^*$ 与 $c_B$ 只依赖谱线，不随 $\hat e^\pi_\infty$ 变，所以「与 $|\Delta|$ 同阶」成立。作者补上的范围是必要的。
   - 「常数保守」：临界时 $|C_\pi|=\sqrt{2\pi}\lambda$，在线性区 $\eta^{(r)}_*$ 与必要门槛 $|\Delta|/(2\sqrt2|C_\pi|)$ 之比为 $\frac{4}{31c_B\phi^2(1+\Pi^*)^2}=\frac{8}{31c_B(3+\sqrt5)(1+\Pi^*)^2}\le0.0123$（$c_B\ge4$，$\Pi^*\ge0$）。
   - [theorem_one] 例：$\eta^{(0)}_*=3.850\times10^{-4}$，必要门槛恰为 $\frac14$，比值 $0.0015$。与复核人复算的 $3.85\times10^{-4}$ 及其「必要门槛不超过约 0.25」一致。
6. **与 O3U 定理 B′(ii) 的对照.** O3U 第 312 行：「(ii) 若 $C_\pi^2>2\pi\lambda^2$，…两条链都是极限点…(ii) 对 $\eta$ 不作小性要求。」正文「对任意有界的无结构余项成立」准确。
7. **§0 断点条与 §9 [theorem_one].**
   - 第 79 行（§0 第 9 条第二小条）末加「门槛不可去掉，交错余项可以改变链的类型（定理 5.5(ii) 末）」，正确。
   - [theorem_one] 判读改为「对独立噪声的稳健性远超所证门槛（`NUM`）；交错余项下门槛与 $\lvert\Delta\rvert$ 同阶、不可去掉」。「交错余项下」的门槛指必要门槛 $|\Delta|/(2\sqrt2|C_\pi|)$，对一切 $\Delta$ 都与 $|\Delta|$ 成正比，正确。（[theorem_one] 的 $\Delta=-1.7725$ 也在 (5.8) 的线性区内。）
8. **台账.** `completed_subclaims[7].scope` 与 `tasks[19].resolved_scope` 第八子命题段第 (4) 项写「$\eta<\eta^{(r)}_*$ 时极限点（只需 $\hat e^\pi_m\to\hat e^\pi_\infty$；**门槛与 $|\Delta|$ 同阶且不可去掉**）」。这正是作者在正文与处置中已纠正的、缺少范围的原措辞。见 **O3KI-03**。

结论：新增段的数学（平移、门槛必要性、(5.8) 的分段阶、与 O3U 的对照）正确；所引数值的符号与本段约定相反，「$\ge$」应为「$>$」（O3KI-01）；台账一处沿用了无范围的措辞（O3KI-03）。

#### O3KR-08：§9 开头

- 作者脚本第 199–205 行的 `solve` 用三项递推 `u[jx+1] = -(A[jx-1]*u[jx-1] + B[jx]*u[jx])/A[jx]`，即 O2 (5)（$z=0$），与新描述一致。
- $B_j=-(a_{m-1}^2+a_m^2)+\rho^2m+c\approx-2m^2\approx-8j^2$，与 $A_j+A_{j-1}\approx8j^2$ 相消，「$B_j\approx-8j^2$」正确。
- 存档 [W] 两条链的 Wronski 量分别在 $[0.9999624,1.0000062]$ 与 $[0.9999477,1.0000961]$，合为 $[0.99995,1.0001]$（四舍五入），与正文、复核报告 §4.1 一致。
- 「复核人改用 O2 (21) 的一阶形式，偏离不超过 $3\times10^{-6}$」：复核报告 §4.1 原话是「Wronski 量在 $j=10^6$ 处偏离 1 不超过 $3\times10^{-6}$」。复核人各输出中 Wronski 量的最大偏离为 $2.91\times10^{-6}$（构型 B）；唯一例外是 c5（O2 命题 7.2 的指数型链），复核人已说明两解近乎平行、失去精度而不报。正文的转述与报告一致。

#### O3KR-09：§9 [K] 的交叉尺度

- 新句：「$\lvert\Delta\rvert$ 小时渐近区约从 $j\gg(q_0/4\Delta)^2$ 开始（$q_0$ 为 $(2,1)$ 元下一阶的常数，光滑链即 $Q_j=4\Delta\sqrt j+q_0+\cdots$ 的常数项），复核人在 $\Delta=\pm0.04$ 的长链上看到局部 $\Delta$ 按约 $10j^{-1/2}$ 收敛」。
- 与复核报告 §4.3 (c) 一致。由 $Q_j=4\Delta\sqrt j+q_0$ 知，主项压过下一阶当且仅当 $j\gg(q_0/4\Delta)^2$，尺度推导正确。
- 复核人原始输出 `ind_nearzero_long.out.txt`：
  - $+0.04$ 链：$(\Delta_{\rm loc}-0.04)\sqrt j$ 在 $j=2.6\times10^4$ 与 $7.9\times10^6$ 处分别为 $10.45$、$10.4$；
  - $-0.04$ 链：报告只说增长率逼近 $0.8$。本人把其增长率换算为 $|\Delta|_{\rm loc}=(a/4)^2$，同一偏差乘 $\sqrt j$ 约为 $10.7$（窗口 $1.8$–$4.2\times10^6$）。

  所以「$\pm0.04$」的说法与数据相符。
- 只是对 [K] 的判读补充，没有越界。

#### 自查与 §10 末项

- 第 457 行只把两处 `|…|` 换成 `\lvert…\rvert`（行内字符级差异逐处核对），内容不变。
- 第 485 行：「按用户的决定，本次记录是本会话关于路线 C 的最后一个任务，不给下一项研究提示词（处置文件 §5）；复核人对后续研究的观察记在处置文件 §3」。与处置 §5 和任务说明转述的用户调整一致。

## §4 证据复跑与独立核验

### 4.1 作者脚本的复跑

- 把 `library/evidence/route-c-o3-crit-check.py` 复制到 `incremental-scratch/rerun/`（副本 sha256 `2b8c2d61…22bd`，与原件相同），以 `python3 -I` 原样后台运行。墙钟 83.1 s（脚本自报 `Total time 82.6 s`），退出码 0，标准错误为空。
- 输出 `rerun/rerun.out.txt`（158 行）与存档 `route-c-o3-crit-check.out.txt`（159 行）的 `diff` 只有两处：计时行（82.6 s 对 85.1 s），以及存档另附的 `EXIT 0` 一行。
- 两者前 157 行的 sha256 都是 `cdb462f5715f2a1308f592eb74780d90aad421c8a6eee5d41c6bbd06ad30fda8`，与完整复核报告 §4.1 所记相同。

### 4.2 §9 中处置新写或改写的数

| 位置 | 正文的说法 | 来源核对 | 结论 |
|---|---|---|---|
| §9 开头（O3KR-08） | 三项递推 O2 (5)；$B_j\approx-8j^2$ 与 $A_j+A_{j-1}$ 相消；[W] 的 $[0.99995,1.0001]$；复核人一阶形式偏离不超过 $3\times10^{-6}$ | 脚本第 199–205 行；存档第 111–112 行 $[0.9999624,1.0000062]$、$[0.9999477,1.0000961]$；复核报告 §4.1；复核人输出最大偏离 $2.91\times10^{-6}$（c5 除外，见 §3.3） | 一致 |
| §9 [K]（O3KR-09） | $j\gg(q_0/4\Delta)^2$；$\Delta=\pm0.04$ 长链上局部 $\Delta$ 按约 $10j^{-1/2}$ 收敛 | 复核报告 §4.3 (c)；`ind_nearzero_long.out.txt`（$+0.04$：$10.4$；$-0.04$ 换算：$10.7$） | 一致 |
| §9 [C]（O3KR-05） | 30 线截断是有限谱线链；实测 $4.9264$（$4.9438$），变号 $39$（$39.1$） | 存档第 137–140 行 | 一致；存档标签见 O3KI-08 |
| §9 [theorem_one]（O3KR-07） | 增长率 $5.3161$、$5.3129$；$\eta^{(0)}_*\approx3.9\times10^{-4}$ | 存档第 145–146 行；本人 sympy 复算 $3.850\times10^{-4}$ | 一致 |
| 定理 5.5(ii) 末（O3KR-07） | 「$\eta=0.3$ 把 $\Delta=-1.7725$ 的双曲链变为 $\Delta=0.3545$ 的极限圆链」 | `ind_esm_tests.out.txt`：余项是 $-0.30(-1)^m$ | 数值一致，符号与本段约定相反（O3KI-01） |

### 4.3 独立核验

两个脚本都由本人从定义写成，不导入、不复制作者脚本或完整复核人脚本的代码。

**`inc_sym.py`（sympy）.**
- [a] $\hat e^\pi_\infty\mapsto\hat e^\pi_\infty+\eta$ 时，两链的 $\Delta^{(r)}$ 都移动 $-2\sqrt2C_\pi\eta$；复核人构型的必要门槛恰为 $\frac14$。复核人构型下各余项给出的 $\Delta'$：

  | $e^{\rm sm}_m$ | $\Delta'$ | 类型 |
  |---|---|---|
  | $+0.3(-1)^m$ | $-3.8994$ | 双曲 |
  | $-0.3(-1)^m$ | $+0.3545$ | 椭圆 |
  | $\pm0.05(-1)^m$ | $-2.1269$、$-1.4180$ | 双曲 |
  | $-\frac14(-1)^m$ | $0$ | 不判定 |
- [b] (5.8) 的两段式（线性区与常数区）及其在 $|\Delta|=c_\varepsilon^2$ 处的连续性；[theorem_one] 的 $\eta^{(0)}_*=3.850\times10^{-4}$ 与比值 $0.0015$；临界时比值的一般上界 $0.0123$。
- [c] (7.2) 的闭式；$L$ 的三项分解；$L=0\iff c_\varepsilon k_1=\mathsf D_{21}-k_\infty\mathsf D_{12}$；只有 $\Omega=0$ 线时 $k_1=0$、$L=-\frac{\sqrt{2\kappa}}4c_0$；一个 $k_1\ne0$ 而 $L^{(0)}=0$ 的非临界例子（$c_0=-0.06194271$，$L^{(1)}=0.27263757$）。
- [d] (0.2) 的两种写法对 $\mathrm{sgn}\,C_\pi=\pm1$、$s_r=\pm1$ 都相等；四种情形的极限圆条件与 §0 第 4 条 (iv) 的表一致。

**`inc_chain.py`（独立积分器，$J=10^6$）.**
- **算法.** 链 $r$ 用 $A_j=a_{m_j}a_{m_j+1}$、$Q_j=\rho^2m_j+c+a_m(a_{m+1}-a_m)-a_{m-1}(a_{m-1}-a_{m-2})$ 与一阶形式 $y_j=y_{j-1}-Q_jx_j$、$x_{j+1}=x_j+y_j/A_j$。参照项的差分 $\Delta\alpha_m=(2m+2+\sigma)/(\alpha_{m+1}+\alpha_m)$ 与谱线项的差分都解析计算，以免相消。
- **T1**（O3KR-07）：结果见 §3.3 的表。椭圆情形 Wronski 量在四个检查点都是 $1.0000000$；双曲情形两解都趋于增长模，浮点行列式失去全部有效数字，故不报。
- **T2**（O3KR-04）：结果见 §3.3。

### 4.4 本人文件清单

全部位于 `/home/user/work/o3h-review/incremental-scratch/`，Python 一律以 `python3 -I` 运行，输出由对应脚本的标准输出重定向得到。

| 文件 | sha256 | 用途 |
|---|---|---|
| `scripts/inc_scope.py` | `a60a3a1a0e667f24bb0debdba79bad9b2dd9f786cb3bb2d43f4b2b58bde724a3` | §2：快照、元数据、README 后缀、台账结构 |
| `out/inc_scope.out.txt` | `3f999f9c99cf24060a84378b79631c7ac343fbb94c9a18549039a165edea3e5f` | |
| `scripts/inc_ledger_text.py` | `0038a00fbaafbd62d181162a8637ac40c7d3c456dd42d9eba33662330d9cd160` | §5.3：台账逐字段新旧文本 |
| `out/inc_ledger_text.out.txt` | `421c648462477e0638b3ffeb865e3403b8b54227f6a141a5c327e3b18b56c9ce` | |
| `scripts/inc_diff.py` | `c85a0d11c0ae5d96fb5f9d4d806ac60672c465c8e97fa47634f2d6d4b1734932` | §3.1：行级与字符级差异 |
| `out/inc_diff.out.txt` | `b6be22b9ae4cac310df23b90abfef6f076553ad796a618639f930eec6226d8ec` | |
| `scripts/inc_struct.py` | `915573e3869975eddb03ef20abe47ea9b6b88191b089726a3f611c0d25b5ceda` | §3.2：公式、式号、标题、裸竖线 |
| `out/inc_struct.out.txt` | `2f657e54aa48e9acf85175191e347b9c645e06ca1929a60dbfb4f1fbcb64ae65` | |
| `scripts/inc_sym.py` | `343d6ce46fddaf3a05b3d5f891f847a5d8306fb66df792ebd1f807fba5179090` | §3.3、§4.3：sympy 核对 |
| `out/inc_sym.out.txt` | `6c73eea0ae334b7d08229e935ff30551986b90f101adc43793511b3fc9cbaf24` | |
| `scripts/inc_chain.py` | `fb8e0bd4d24b06e7be1fd1aa42b0344403a6c54a0c413dcd489407e3d97fcf83` | §3.3、§4.3：独立积分器（T1、T2） |
| `out/inc_chain.out.txt` | `81be646d9d116ca5e93b2042b71d493c32d9e1fac928b961e25a0493b22a2d68` | |
| `scripts/inc_validation.py` | `2e3c7693cade3ddc212ce9aa85c8ff7a4e5da8781928084b40791fb138408bff` | §5.4：复算预增量校验 |
| `out/inc_validation.out.txt` | `0d3732410e0336b1cff990773ff7168aa3edbe9178b11fd284dfa219be700962` | |
| `scripts/inc_inputs.py` | `620a43cb7c1921fe8612a9bc2853c411b22ba3c6656482942b3080404a165319` | §0、§5：语料、复核人副本哈希、链接、上一轮 §5、台账键值 |
| `out/inc_inputs.out.txt` | `92b75b534ff07265cd91a9e6e13f862978a96a0405f5c34b5c068909b59a582a` | |
| `rerun/route-c-o3-crit-check.py` | `2b8c2d61dfd243f9139612ad411448ecf6bdf65e9e20e9c1313e7748eb1422bd` | 作者脚本副本 |
| `rerun/rerun.out.txt` | `38998d0d7dc6882fed492ff28ad1b9c8a0279bc26713c4e153994a6d0f456f24` | 复跑输出（158 行） |
| `rerun/rerun.err.txt` | `418a5c17f33c70e99b0cc0a07fce69191489cfedc94164bfa903785777c5bd4b` | 标准错误为空，只记 `EXIT=0` |
| `rerun/rerun.time.txt` | `56e172afcbf27ad1d7e42dfdbc33a94d26c5bf3f8c279423c92d1575b89f9833` | 墙钟 |

`inc_chain.py` 与 `inc_inputs.py` 在首次运行后各作过一次小修（前者改为双曲情形不打印 Wronski 量，后者改正摘录记录的读取方式），表中是修改后的最终版，输出由最终版产生。

## §5 处置文件、README、台账与校验

### 5.1 处置文件 §1–§3

**§1 复核概况.** 逐句对照完整复核报告：

| 处置 §1 的陈述 | 报告出处 | 结论 |
|---|---|---|
| 冻结稿哈希、486 行；原报告哈希、498 行、按字节保存 | §0；本人实测 | 一致 |
| 专属只读工作区 `full-review/`，只写草稿区 `reviewer-scratch/` | §0「操作边界」 | 一致 |
| Library 快照与轮前 492 条一致，只多出本次记录 7 个文件（证明、冻结副本与证据 5 件） | §0「其它核对」 | 一致 |
| `input-corpus/` 与 zip 的 2469 个成员相同，0/0/0；zip 哈希 | §0 | 一致 |
| 工作区另有 `route-c/HANDOFF.md` 的副本、git 头与状态 | 报告未列 | 无从对照（本人未读 `full-review/`）；与本次记录增量工作区的布局（`handoff/`、`git-head.txt`、`git-status.txt`）相仿，git 头相同 |
| 复核人自述的操作情况，含 9 行脚本写到会话临时目录后删除的例外 | §0「操作边界」 | 一致（报告另提到后台任务的终端输出由环境写入，处置未转述，无碍） |
| PASS，BLOCKER 0／MAJOR 0／MINOR 6＋可选 3 | §1 | 一致 |
| 逐行手推的严格结论清单；推论 8.1 须补定理 5.5(i) 的条件 | §1、§6 | 一致 |
| 三处风险都已排除 | §2.3–§2.5、§6 | 一致 |
| 15 条摘录、第 190 行、CLASSIC 全集、04-ROUTE-C 两段；无 `NUM`／`CONJ`／`OPEN`／`THM-COND` 承重；经典结果自证或经已审文件 | §2.1、§2.2 | 一致 |
| 复跑前 157 行逐字节相同；几处判读不准（O3KR-05、-07–-09） | §4.1 | 一致 |
| 六个独立脚本及三个最大偏差 $7.0\times10^{-7}$、$4.6\times10^{-9}$、$2.1\times10^{-6}$；相对差 $\le5\times10^{-5}$；$\log n$ 系数差 $\le3\times10^{-5}$ | §4.2–§4.5、§6 | 一致（$4.01918$ 对 $4.01938$ 的相对差为 $5.0\times10^{-5}$） |
| 对抗尝试没有给出不符的数值；对提示词预期的更正准确 | §6 | 一致 |
| 「报告 §2.6 确认 O3 保持 `partially_proved`、正式 audit_twenty_seven 不变」 | §2.6 该行所核的冻结稿第 83、481 行含「正式 audit_twenty_seven … OPEN」 | 可以接受（经所核行间接得到，报告未明写「正式 audit_twenty_seven 不变」） |

**§2 逐条处置表.** 与正文改动逐条一致（§3.1、§3.3）。例外有二：
- O3KR-04 的「位置」写「§0 第 6 条」，实为 §0 第 7 条（第 73 行）；
- O3KR-07 的「§0 断点条」实为 §0 第 9 条「限制」的第二小条（第 79 行），而 §0 末的「**未证断点.**」段（第 83 行）未改。正文 §11 第 502 行也用了「§0 断点条」。

两者都见 O3KI-06。O3KR-07 行「处置」栏所述内容见 §3.3（「$\ge$」与「引复核人的数值」的符号问题见 O3KI-01）。

**§3 不改动的部分.**
- 「36 个行间公式与全部式号不变」实测成立。
- 「改动的陈述只有推论 8.1 与 §0 摘要的量词」：定理 5.5(ii) 的陈述块内也追加了一段（第 347 行）。处置 §3 第二条说它「不改变定理 5.5(ii) 的陈述与证明」，就原有结论而言属实，但文字确在陈述之内，宜改称「在陈述末追加说明」（O3KI-11，信息）。追加段本身是一个带一行证明的严格说明（经改写分解后由定理 5.5(i) 得到），见 §3.3。
- 「证据逐字节不变」属实。
- 「复核人 §6 对后续研究的观察」四条与报告 §6 末「对后续研究的观察」逐条相符：
  - $\Delta=0$ 需要 $j^{-3/2}$ 系数与 Euler 型离散 Levinson 引理，前者可用复核人 §4.2 的直接重构核对；
  - 可数谱线椭圆半边用 $\lvert\nu\rvert^{-1/6}$ 权与 O3LB 引理 3.2 的技术；
  - (R$_\Sigma$) 与 (H3⁺) 的间隙可做成反例命题，与 O3LB 注 5.3 同类；
  - 小 $\lvert\Delta\rvert$ 需要 $j\gg(q_0/4\Delta)^2$。

### 5.2 处置文件 §4–§6

- §4 为占位（「待第 2 位代理复核处置后的状态后写入」），属预期。
- **§5.**
  - 用户原话「调整：1.历史记录任务作为本会话关于路线C的最后一个任务，完成后打包推送到Github，以便PR和合并。这作为audit_thirty。……2.本次记录结束后，不需要下一项研究的提示词。」与任务说明对用户调整的转述（最后一个任务、作为 audit_thirty 入库并推送、不需要下一项研究提示词）一致；省略号内的原文本人无从核对。
  - 「不在聊天中发送下一项研究提示词，也不设定时任务」：定时任务原本用于投递下一项研究提示词，不设定时任务是这一决定的直接推论，处理合理。
  - 「入库的处置与核验另见 `route-c/` 下的 audit_thirty 交付文件」是指向尚未产生的文件的前向说明，本快照中无从核对。
- **§6.**
  - 「启动」与台账 `local_research.round_started_by` 一致；上一轮处置（`route-c/reviews/route-c-o3-clbd-review-disposition.md`）§5 确含候选 (d) 与 $C_\pi^2=2\pi\lambda^2$ 的提示词（`inc_inputs.py`）。
  - 「范围」：
    - 只写 Library，与 `git-status.txt`（148 行，全部在 `Library/` 下）一致；
    - git 头仍为 `da86ba1b…`，与处置 §1 所记完整复核时的头、上一轮增量复核报告所记的头相同，即本次记录未提交；
    - 「本地保存，暂不提交」「不提交、不推送、不创建 PR」与 `handoff/HANDOFF.md` 的原文一致；
    - 「用户调整之后，提交与推送只在本次记录复核完成、audit_thirty 入库核验之后统一进行，不创建 PR」与 HANDOFF「PR 和合并由用户处理」相容。
  - 「代理」三位、每位一次任务、专属只读副本，与 HANDOFF「每用户回合至多三位代理，每位一次任务，专属只读副本」一致；本人即第 2 位。
  - 「状态」与台账一致。
  - 「计划调整」中关于 audit_twenty_nine 与 main 分支归档文件的叙述无从核对，不影响数学结论。

### 5.3 README 与台账

**两份 README 的新首段**（全文见 `out/inc_scope.out.txt`）逐项对照正文：
- (K) 的组成；
- 引理 3.1 的 $31\upsilon<2c_0$；
- 定理 4.1 的剪切、振幅 $j^{-\beta_0+1/8}$、相位 $4\sqrt\Delta j^{1/4}$；
- 命题 5.3 的四个系数（「不要求临界」）；
- 定理 5.5 两侧的条件（「(R$_\Sigma$)，谱线有限或 (C$_2$)」「(R$_\Sigma$) 或 $\eta<\eta_*$，门槛不可去掉；只需 $\hat e^\pi_m\to\hat e^\pi_\infty$」）；
- $\lvert\xi\rvert<1$ 时 $(1,1)$；
- 定理 7.1 的 $L$；
- 推论 8.1「按链写全定理 5.5 的条件」；
- 注 5.8、5.9 不承重；
- 三个未判定项、`partially_proved`、正式 audit_twenty_seven 仍 OPEN、不给下一项研究提示词、随后作为 audit_thirty 入库。

全部与正文一致，没有越界陈述。「最终增量复核待做」属预期。新首段内的链接都指向存在的文件。

**台账**（`tasks[19]`、`completed_subclaims[7]`、`original_goals[2]`、`local_research`）：

| 键 | 核对 | 结论 |
|---|---|---|
| `completed_subclaims[7].scope` ＝ `resolved_scope` 第八子命题段 | (1)–(3)、(5)、(7) 与正文一致；第 (4) 项的条件写全了，但「门槛与 $\lvert\Delta\rvert$ 同阶」缺少范围；第 (6) 项定理 7.1 只写「$k_\infty>0$ 时」，挂在「临界类 (K)」的总括之下，没有写 (L∞)（含 (H3⁺)）与 $\hat e^\pi$ 的速率条件 | O3KI-03；O3KI-04 |
| `remaining_gap` | 新增「临界参数点以 $(\mathrm S^{\rm crit}_{\mathcal P,\sigma})$ 为条件」、三个类定理层面的未判定项、「语料中没有任何 $(\mathcal P,\sigma)$ 登记 $\pi$ 线」「平均相位的 $\log n$ 系数已显式给出」「(M3)…常数不规范，选择问题不因此结清」；删去已判定的「临界情形未判定」，几处旧叙述缩写（如删去 O3CL 注 8.2 的启发式括注），没有过度主张 | 准确 |
| `next_action` | 按用户调整：本次记录为最后一个任务，复核后作为 audit_thirty 入库并推送，不给下一项研究提示词、不设定时任务，后续线索见处置 §3 | 与处置 §5、§6 一致 |
| `conditional_input` | 把「Lemmas 5.1, 5.2, Proposition 5.3 …, Theorem 5.5, Corollaries 5.6, 5.7, 6.1 **and Theorem 7.1** are unconditional class theorems (input: the critical class (K) …, $C_\pi^2=2\pi\lambda^2$, (E$^\pi$), and per chain (R$_\Sigma$) … or $\eta<\eta_*$ …)」合写；定理 7.1 的输入是 O3LB 的 (L∞)（$C_\pi^2<2\pi\lambda^2$，(H3⁺)）加 $\sum m^{-1}\lvert\hat e^\pi_m-\hat e^\pi_\infty\rvert<\infty$，不是临界类 | O3KI-04 |
| `numerical_conjecture` | 注 5.8、5.9 与 [Z]、[theorem_two] 的数；复核人的交叉（「local Delta approaching 0.04 like 10 j^{-1/2}」） | 准确 |
| `decides` | 两侧条件写全，含「a smallness threshold that cannot be removed」；「completes the account of O3B (M3)」指 $\log n$ 系数，没有说选择问题已结清 | 准确 |
| `z1_followups[21]`、`[23]` | 推论 8.1 的本地命名输入（按链写全余项条件）、注 5.8／5.9 拟登记为 NUM | 准确 |
| `z1_followups[22]` | 「临界类的亏指数由有效判别量 $\Delta^{(r)}$ 的符号逐链决定」，未带余项条件 | O3KI-02 |
| `full_scope_coverage.decision` | 新段两侧条件写全；把旧段的「the critical case … not decided」改为「(the critical case is the eighth sub-claim)」；未判定项列了 $\Delta=0$ 与可数谱线去掉 (C$_2$)，没有列「不可和无结构余项下的椭圆半边」，但已判定部分明确限于 (R$_\Sigma$)，不构成过度主张 | 准确 |
| `full_audit_result`（两处） | 各条处置的英文摘要；O3KR-07 一句的「eta = 0.3」与「>=」同 O3KI-01 | O3KI-01 |
| `original_goals[2].local_resolution_note` | 新增第八子命题一段，未带余项条件；「(i) 其余」改为列出「临界情形的 $\Delta^{(r)}=0$ 与可数谱线临界椭圆半边去掉 (C$_2$)」 | O3KI-02 |
| `local_research` | `current_subclaim`、`incremental_review: not_yet_run`、`next_task`（audit_thirty 入库）、`next_task_reason`、`expected_next_formal_release`（audit_thirty 在 audit_twenty_nine 之上，由入库时的工具分配）、`round_started_by`、`next_round_decided_by`（不再有下一项研究）、`previous_subclaims_this_task` 追加 O3LB | 准确；不给下一项研究、随后作为 audit_thirty 入库的说明与处置一致 |
| 状态 | O3 `partially_proved`；目标 `baseline_status: OPEN`、`local_resolution: partially_resolved` | 符合 |

另有几点（信息，O3KI-13）：
- `tasks[19].incremental_audit_result` 仍是上一子命题（O3LB）的增量复核结果，而同级的 `full_audit_result` 已改为本子命题。预增量校验以 `o3_task_incremental_result_is_this_round: false` 如实标出，属于待回填项。
- `completed_subclaims[7]` 尚无 `incremental_audit_file`／`incremental_audit_result` 两键（前一条目 `[6]` 有）。
- 顶层 `recommended_next_task` 仍为 `O3`，与 `local_research.next_task`（audit_thirty 入库）含义不同（前者是研究计划中的下一任务），不矛盾。

### 5.4 预增量校验（`inc_validation.py`）

| 项 | 校验所记 | 本人实测 | 结论 |
|---|---|---|---|
| `result` | PASS | — | 与实测一致 |
| 轮前文件数／不变数／改动／缺失 | 492／489／三个元数据文件／0 | 同 | 一致 |
| `initial_history_prefix_preserved`／`history_length` | 88／89 | 同 | 一致 |
| `files_added_since_round_start` | 10 个 | 同（§2.2） | 一致 |
| README 后缀、其它任务与目标不变、只在 Library 改动 | true | 同 | 一致 |
| 差异行数（默认／最小） | 63／59 | 59 由 `SequenceMatcher(autojunk=False)` 精确复现；63 可由 `unified_diff` 复现：按 `split('\n')` 分行只计正文为 63，或按 `splitlines()` 分行连同两行文件头为 63（只计正文为 61），差别只在末尾空行与文件头的计法 | 一致 |
| 行间公式／编号公式 | 36／20 | 同 | 一致 |
| `frozen_draft_sha256`、`proof_sha256`、`HEAD`、`git_status`（148 行） | — | 同 | 一致 |
| `post_disposition_sha256` 13 项 | — | 12 项一致；校验文件自身一项记为 `cc6b1404…`，实际为 `4b512f56…` | 自身一项必然过时（文件不能含自身哈希），但与同文件 `self_hash_note`「this file does not record its own hash」矛盾；上一轮的校验没有这一项（O3KI-07） |
| `pending_markers_left` | 4 | 按所列模式（待核、待做、待复核、尚未完成、进行中、回填于此、not_yet_run）计数确为 4 | 计数一致，构成不准：见下 |
| `raw_pipes_in_table_math` | [] | 正文、处置文件、两份 README 新首段都为 0 | 一致 |
| `progress_json_ends_with_newline` | true | 同 | 一致 |

**占位标记的构成.** 模式计数的 4 处是：
- 处置第 3 行「待做」；
- 处置第 84 行「本次记录**进行中**，用户调整了计划」——这是叙述「本次记录进行期间」，不是占位，属**误计**；
- `README.md` 新首段「待做」；
- `route-c/proofs/README.md` 新首段「待做」。

反过来，真正待回填而模式未覆盖的有：
- 正文第 509 行与处置第 75 行的「待第 2 位代理复核处置后的状态后写入」；
- 处置第 60 行「增量复核之后再补」；
- 正文第 3 行状态行「提交最终独立增量复核」。

所以「当前只来自增量复核结果尚未回填的几处」在实质上成立（真占位都与增量复核有关），但计数 4 里含 1 处误计，又漏计了上列几处真占位，并不精确。若终版校验以模式计数归零为准，「本次记录进行中」会留下 1，而「待第 2 位代理…」即使漏改也不会被发现（O3KI-07）。

## §6 逐条发现

分级同完整复核：
- **BLOCKER**：结论不成立，或证明有不可修补的缺口；
- **MAJOR**：证明缺少实质步骤或承重输入不当，但可修补；
- **MINOR**：表述、常数、引用、转述、量词等方面的不准确，不影响主定理的结论；
- **可选**：建议；
- **信息**：只作记录。

本次 **BLOCKER 0、MAJOR 0**。

### O3KI-01（MINOR）定理 5.5(ii) 末新增段：所引数值的符号与本段约定相反；「$\ge$」应为「$>$」

- **位置.**
  - 正文第 347 行（定理 5.5(ii) 陈述末的新增段）；
  - 台账中同一句的英文摘要：`tasks[19].full_audit_result`、`tasks[19].completed_subclaims[7].full_audit_result`、`history[88]`（「an alternating remainder eta (-1)^m shifts … changing the type when |eta| >= … (reviewer: eta = 0.3 turns Delta = -1.7725 into a limit-circle chain with Delta = 0.3545)」）；
  - 处置第 53 行「处置」栏的「$\lvert\eta\rvert\ge$」。
- **问题.**
  1. 本段约定 $e^{\rm sm}_m=\eta(-1)^m$，并说它使两链的 $\Delta^{(r)}$ 移动 $-2\sqrt2C_\pi\eta$。随后引复核人数值「$\eta=0.3$ 把 $\Delta=-1.7725$ 的双曲链变为 $\Delta=0.3545$ 的极限圆链」。
     - 复核人的计算是链 $r=0$、$\lambda=1$、$C_\pi=\sqrt{2\pi}>0$、余项 $-0.30(-1)^m$（`ind_esm_tests.out.txt` 原文 `e^sm = -0.30 (-1)^m … effective Delta^(0) = +0.3545`），即本段约定下的 $\eta=-0.3$。
     - 按本段公式，$\eta=+0.3$ 把这条链（也是 §9 [K]、[theorem_one] 的默认构型）移到 $\Delta'=-3.8994$，链更加双曲。
     - 本人独立积分器在 $J=10^6$ 上直接确认：$+0.3(-1)^m$ 时增长率 $7.8987$（预言 $7.8988$），$-0.3(-1)^m$ 时才为椭圆（§3.3、§4.3）。作者自己的 §9 [K]「$\hat e^\pi=+0.5$：两链同为双曲」也与此一致。
     - 问题出在把复核人报告里两处不同的约定（例子用 $-\eta(-1)^m$，一般陈述用 $\eta(-1)^m$）合写成一句。
  2. 「符号适当且 $|\eta|\ge|\Delta|/(2\sqrt2|C_\pi|)$ 时链的类型改变」：等号时 $\Delta'=0$，定理 5.5(iii) 不判定（注 5.8 的启发式预言极限点，即双曲链在等号处类型不变）。复核人原建议写的是「$\ge$ … 时**可**改变」，处置改为确定的「改变」后，等号情形不再成立。
- **为何是问题.** 读者按本段自己的公式核对所引数值，会得到相反的结论。该句位于定理陈述块内，又被逐字搬进台账的英文摘要，后续引用时容易连同错误符号一起传播。不影响任何定理与证明，也不影响「门槛不可去掉」这一结论本身。
- **建议的最小修改.**
  - 正文第 347 行改为「（复核人的对抗数值：$\eta=-0.3$ 把链 $r=0$（$\lambda=1$，$C_\pi=\sqrt{2\pi}$）从 $\Delta=-1.7725$ 的双曲链变为 $\Delta=0.3545$ 的极限圆链）」，并把「$|\eta|\ge$」改为「$|\eta|>$」（或保留「$\ge$」而改回「可改变」，并注明等号时 $\Delta'=0$ 不判定）。
  - 台账三处英文摘要相应改为「eta = -0.3」「|eta| > …」；处置第 53 行改「$\ge$」为「$>$」。

### O3KI-02（MINOR）O3KR-01 的同类遗漏残留：几处转述「$\Delta^{(r)}$ 的符号决定类型」没有带余项条件

- **位置.**
  - 正文第 472 行（§10「断点位置与目前最强的严格结论」第一小条）：「临界有限谱线类（及可数谱线的双曲半边）的亏指数由 $\Delta^{(r)}$ 的符号决定」；
  - 台账 `original_goals[2].local_resolution_note` 的第八子命题段：「临界情形…的有限谱线类与满足 (C) 的可数谱线类，链 r 的类型由有效判别量 $\Delta^{(r)}$ … 的符号逐链决定」；
  - 台账 `tasks[19].z1_followups[22]`（拟在 Z1 登记的文本）：「临界类的亏指数由有效判别量 $\Delta^{(r)}$ 的符号逐链决定」；
  - （次要）`history[88]` 的中文描述段。
- **问题.** (K) 只要求 $e^{\rm sm}$ 有界，不含 (R$_\Sigma$)。椭圆侧（$\Delta^{(r)}>0$）的结论要求 (R$_\Sigma$)，可数谱线时另要 (C$_2$)；双曲侧要求 (R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$。上列几处没有写这些条件；照字面读，它们把椭圆侧推广到了只有 (R$_\eta$) 的情形。按注 5.9 与 §9 [theorem_two]，这正是 O3KR-01 指出的不覆盖情形。处置按 O3KR-01 补全了推论 8.1 与 §0 第 4 条 (iv)，这几处没有同步。
- **为何是问题.** 量词缺失，与新写的 §0 第 4 条 (iv)、推论 8.1 不一致。其中 `z1_followups[22]` 是拟在 Z1 登记的文本，`local_resolution_note` 是原目标层面的摘要，都是后续最可能被直接引用的位置。上一轮同类问题（O3LI-02，台账三处漏写门槛、其中一处是拟在 Z1 登记的文本）定为 MINOR。
- **建议的最小修改.** 在这几处加「（在定理 5.5(i)(ii) 各自的条件下：椭圆侧 (R$_\Sigma$) 且谱线有限或 (C$_2$)；双曲侧 (R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$）」，或简写为「按链满足定理 5.5 的余项条件时」。

### O3KI-03（MINOR）台账第 (4) 项沿用了缺少范围的「门槛与 $|\Delta|$ 同阶」

- **位置.** 台账 `tasks[19].completed_subclaims[7].scope` 与 `tasks[19].resolved_scope` 的第八子命题段第 (4) 项：「$\Delta^{(r)}<0$、(R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$ 时极限点（只需 $\hat e^\pi_m\to\hat e^\pi_\infty$；**门槛与 $|\Delta|$ 同阶且不可去掉**）」。
- **问题.** 这里的「门槛」指 $\eta^{(r)}_*$。由 (4.2)(5.8)：
  - 只在 $\sqrt{|\Delta|}\le c_\varepsilon$ 时 $\eta^{(r)}_*\propto|\Delta|$；
  - $\sqrt{|\Delta|}>c_\varepsilon$ 时 $\eta^{(r)}_*=\frac{2c_\varepsilon}{31\phi^2(1+\Pi^*)^2c_B}$，与 $\Delta$ 无关（§3.3，sympy 核对）。

  作者已发现复核人的 O3KR-07 措辞漏了这一范围，并在正文第 347 行与处置第 53 行改正；台账这一项仍是改正前的说法。
- **为何是问题.** 与正文、处置文件不一致，且恰是作者自己指出并纠正过的不准确。
- **建议的最小修改.** 改为「门槛不可去掉（交错余项可改变类型；(5.8) 在 $\sqrt{|\Delta|}\le c_\varepsilon$ 时与 $|\Delta|$ 同阶）」，或只写「门槛不可去掉」。

### O3KI-04（MINOR）台账 `conditional_input` 把定理 7.1 列入以临界类 (K) 为输入的类定理

- **位置.**
  - 台账 `tasks[19].completed_subclaims[7].conditional_input`：「Lemmas 5.1, 5.2, Proposition 5.3 (no criticality needed), Theorem 5.5, Corollaries 5.6, 5.7, 6.1 and Theorem 7.1 are unconditional class theorems (input: the critical class (K) on the given sequence, i.e. … C_pi^2 = 2 pi lambda^2, (E^pi), and per chain (R_Sigma) … or eta < eta_*^{(r)} …)」；
  - 同条目 `scope` 第 (6) 项（以及 `resolved_scope` 的同一段）只写「$k_\infty>0$ 时」。
- **问题.** 定理 7.1 的设定是 O3LB 的 (L∞)：$C_\pi^2<2\pi\lambda^2$，无结构余项满足 (H3⁺) $\sum m^{-1}|e^{\rm sm}_m|<\infty$，另加 $\sum m^{-1}|\hat e^\pi_m-\hat e^\pi_\infty|<\infty$（第 422 行）。它不是临界类，余项条件也不是 (R$_\Sigma$)／(R$_\eta$)。`scope` 第 (6) 项挂在「临界类 (K)」的总括之下，又没有写 (L∞)；若读成「(K) 去掉 (Crit)」，(R$_\eta$) 并不蕴含 (H3⁺)。
- **为何是问题.** `conditional_input` 是登记时描述输入的字段，把定理 7.1 的输入写成临界类与正文不符。
- **建议的最小修改.**
  - `conditional_input` 中把定理 7.1 单列：「Theorem 7.1 is an unconditional class theorem on O3LB's (L∞) (C_pi^2 < 2 pi lambda^2, (H3+)) with sum m^{-1}|hat e^pi_m - hat e^pi_inf| < infty」；
  - `scope`／`resolved_scope` 第 (6) 项加「（O3LB 的 (L∞) 下，另设 $\sum m^{-1}|\hat e^\pi_m-\hat e^\pi_\infty|<\infty$）」。

### O3KI-05（MINOR）第 97 行对 O3B (M3) 的转述与新转述及注 7.2 不一致

- **位置.** 第 97 行（§1.2「O3B、O3LB」一条，冻结稿已有，未改）：「O3B §8.2 (M3) 指出 $k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零时**平均相位含 $\log n$ 项**，但没有给出系数」。
- **问题.**
  - O3B 第 378 行的原文只说图卡相位「可能」含对数漂移，例子是「若 $k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零，则 $\sum\varepsilon_j(k_j-k_\infty)$ 发散如 $\log n$」。
  - 处置后的第 73、433 行正确地写成「只指出 $k_1\ne0$ 时 $\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散」。
  - 第 97 行却把 (M3) 说成断言「$k_1\ne0$ 时平均相位含 $\log n$ 项」；而按注 7.2（本人数值也确认，§3.3 T2），$k_1\ne0$ 时 $L$ 可以为零，这一蕴含一般不成立。
- **为何是问题.** 同一文件对同一出处有两种不同的转述，其中一种把一般不成立的命题归于 (M3)。性质与 O3KR-04（MINOR）相同；完整复核只就「没有给出系数」认可了第 97 行。
- **建议的最小修改.** 改为「O3B §8.2 (M3) 指出图卡相位可能含对数漂移（$k_j-k_\infty$ 的 $j^{-1/2}$ 系数非零时 $\sum\varepsilon_j(k_j-k_\infty)$ 按 $\log n$ 发散），但没有给出系数」。

### O3KI-06（可选）处置表与 §11 的位置标注

- **位置.**
  - 处置第 50 行（O3KR-04 行「位置」栏「§0 第 6 条」）；
  - 处置第 53 行（O3KR-07 行「位置」栏「§0 断点条」）；
  - 正文第 502 行（§11 O3KR-07 一条「§0 断点条」）。
- **问题.**
  - O3KR-04 改的是 §0 第 7 条（定理 7.1，第 73 行），第 6 条是推论 6.1。任务说明转述处置时也沿用了「§0 第 6 条」。
  - O3KR-07 改的是 §0 第 9 条「限制」的第二小条（第 79 行）。§0 末另有「**未证断点.**」一段（第 83 行），未改；「断点条」易被误读为后者。
- **建议的最小修改.** 改为「§0 第 7 条」与「§0 第 9 条第二小条」。

### O3KI-07（可选）预增量校验的两处记录

- **位置.** `route-c/evidence/route-c-o3-crit-preincremental-validation.json` 的 `post_disposition_sha256`（自身一项）、`self_hash_note`、`pending_markers_left` 与 `pending_markers_note`。
- **问题.**
  1. `post_disposition_sha256` 含校验文件自身一项，记为 `cc6b1404…`（早先版本的哈希），实际为 `4b512f56…`。同一文件的 `self_hash_note` 却说「this file does not record its own hash」。上一轮（clbd）的校验没有这一项。
  2. 占位模式计数为 4，但其中处置第 84 行的「本次记录**进行中**」是叙述，不是占位；真正待回填的正文第 509 行、处置第 75 行「待第 2 位代理复核处置后的状态后写入」、处置第 60 行「增量复核之后再补」不在模式之内（§5.4）。
- **为何是问题.** 只影响机械校验的记录准确性，不影响数学。但终版校验若以计数归零为准，会误报 1 处，并漏检上述真占位。
- **建议的最小修改.**
  - 终版校验去掉自身一项（或注明是早先草稿的哈希）；
  - 占位模式加入「待第 2 位代理」「之后再补」，并排除「本次记录进行中」这类叙述（或只在状态字段中匹配「进行中」）。

### O3KI-08（可选）§9 [C]：存档输出的标签与新判读相反

- **位置.** 第 461 行（§9 [C] 判读）；存档 `route-c-o3-crit-check.out.txt` 第 140 行。
- **问题.** O3KR-05 之后，§9 [C] 正确地判读为「30 线截断是有限谱线链，(C$_2$) 自动成立……椭圆一半同样在定理 5.5(i) 之内」。但按设计未改的存档输出第 140 行仍印着「(elliptic; outside the proved countable statement)」，脚本第 331 行的组标题也写「countable class」。
- **为何是问题.** 读者对照证据时会看到与正文相反的标签。上一轮在类似情形下改了标签并存档 `.frozen` 副本；本次记录选择不改证据，这本身可以接受。
- **建议的最小修改.** 在 §9 [C] 判读末加一句「（输出中的标签沿用复核前的判读）」。

### O3KI-09（信息）注 7.2 对 (M3) 推理的定性略强于原文

- **位置.** 第 433 行「所以 (M3) 以 $k_1$ 是否为零判断 $\log n$ 项的推理本身不完整」。
- **说明.** (M3) 只给出一个单向、带「可能」的例子（$k_1\ne0\Rightarrow\sum\varepsilon_j(k_j-k_\infty)$ 发散），并没有以「$k_1$ 是否为零」作双向判据；「$k_1=0$ 而 $L\ne0$」不与 (M3) 的字面矛盾。「$k_1\ne0$ 而 $L=0$」才说明该例子不是完整机制。数学内容（$L=0\iff c_\varepsilon k_1=\mathsf D_{21}-k_\infty\mathsf D_{12}$，$\Omega=0$ 线时 $k_1=0$、$L\ne0$）正确。可酌改为「(M3) 的例子（以 $k_1\ne0$ 说明对数漂移）不是完整机制」；不改也不构成错误。

### O3KI-10（信息）推论 6.1(a) 的陈述只写 (R$_\eta$)

- **位置.** 第 412 行（推论 6.1(a)）；第 438 行（推论 8.1）；第 61 行（§0 第 4 条 (ii)）。
- **说明.**
  - 推论 8.1 对 $\Delta^{(r)}<0$ 的链允许「(R$_\Sigma$) 或 $\eta<\eta^{(r)}_*$」。可数谱线、(R$_\Sigma$) 而 $\eta\ge\eta^{(r)}_*$ 的双曲链，不在推论 6.1(a) 的字面之内，而由 §0 第 6 条「定理 5.5(ii)（极限点半边）对可数谱线成立」覆盖。其证明是定理 5.5 第 1 步（(R$_\Sigma$) 下 $U$ 进入 $P^\ell$）与推论 6.1(a) 截断论证的直接合并（截断尾部只贡献任意小的 $\upsilon$），完整复核的建议措辞也是如此。
  - 另外 §0 第 4 条 (ii) 只写 (R$_\eta$) 与「$e^{\rm sm}\equiv0$ 时无条件」，没有写 (R$_\Sigma$)，比定理 5.5(ii) 窄，不是过度主张。
  - 若愿意，可把推论 6.1(a) 写成「(R$_\Sigma$) 或 (R$_\eta$)」。

### O3KI-11（信息）处置 §3 对定理 5.5(ii) 改动的描述

- **位置.** 处置第 64–65 行。
- **说明.** O3KR-07 的新增段位于定理 5.5(ii) 的陈述块之内（第 347 行，在 (iii) 之前）。「不改变定理 5.5(ii) 的陈述与证明」与「改动的陈述只有推论 8.1 与 §0 摘要的量词」就原有结论而言属实，但文字上陈述确有追加。宜称「在定理 5.5(ii) 陈述末追加一段说明（门槛的必要性），原有结论与证明不变」。追加段本身是带一行证明的严格说明（改写分解后由定理 5.5(i) 得到），正确性见 §3.3。

### O3KI-12（信息）§10 新增项的两处表述

- **位置.** 第 481 行与第 477–479 行。
- **说明.**
  - 「audit_two、audit_three 只在光滑链上适用」对 audit_two 略简。§2 的说法是：有振荡谱线时 audit_two 需先作平均，所需 $Q^{\rm eff}$ 正是命题 5.3，故不另立。
  - audit_two–audit_four 各项按模板应写的关键引理、输入、损失、是否换对象等以 §2 的表为准，§10 只简写。

  完整复核对此没有提出要求，§10 的项目与顺序已符合模板。

### O3KI-13（信息）增量复核之后的回填清单

本报告完成后，按惯例需要回填或同步的位置（均属预期，不是缺陷）：
- 正文第 3 行状态行与 §11 末「最终独立增量复核」一段（第 509 行）；
- 处置第 3 行状态行、§4（第 75 行）与第 60 行；
- 两份 README 新首段的「最终增量复核待做」；
- 台账：
  - `local_research.incremental_review`（`not_yet_run`）；
  - `tasks[19].incremental_audit_result`（现仍为 O3LB 的结果，预增量校验已以 `o3_task_incremental_result_is_this_round: false` 标出）；
  - `completed_subclaims[7]` 补 `incremental_audit_file`／`incremental_audit_result`；
  - `history` 追加增量复核事件；
- 终版校验（参照 O3KI-07）；
- O3KI-01–O3KI-05 若采纳，正文、处置文件与台账的相应文字需一并改动，其中 O3KI-01 涉及台账三处英文摘要。

## §7 结论与建议

**结论.** 处置后的 O3-CRITICAL-CASE 通过最终独立增量复核：**PASS，BLOCKER 0／MAJOR 0／MINOR 5／可选 3／信息 5**。完整复核的 9 条发现全部得到正确处置。新写的数学都经本人独立推导与数值核对：
- 推论 8.1 的按链前提；
- $\mathcal D_j$ 的记号；
- $L=0$ 的条件；
- 交错余项的平移与门槛必要性；
- (5.8) 的分段阶。

处置没有削弱任何定理，没有改变式号、行间公式或证据。发现均为文字层面：一处数值符号与一个不等号（O3KI-01），几处未同步的量词、范围与输入描述（O3KI-02–O3KI-04），一处旧转述（O3KI-05），以及记录与标注上的建议。

**对处置的建议（只作建议，不改稿）.**
1. 优先处理 O3KI-01：正文第 347 行把所引数值改为 $\eta=-0.3$（并写明链 $r=0$、$C_\pi=\sqrt{2\pi}$），「$|\eta|\ge$」改为「$|\eta|>$」，并同步台账三处英文摘要与处置第 53 行。
2. O3KI-02–O3KI-05 都是一两句话的文字修正：补余项条件、补或删「同阶」的范围、把定理 7.1 的输入单列、改写第 97 行。其中 O3KI-02 的 `z1_followups[22]` 与 O3KI-04 的 `conditional_input` 是拟在 Z1 或入库时使用的文本，宜在 audit_thirty 入库前改好。
3. 可选三条（O3KI-06–O3KI-08）与信息五条可随回填一并处理；O3KI-13 列出了本报告之后需要回填的位置。

**是否需要再做增量复核.** 不需要，前提是作者只按上述意见作文字处置：
- 改正 O3KI-01 的符号与不等号；
- 补齐 O3KI-02–O3KI-05 的条件与转述；
- 不改动任何定理陈述的数学内容、证明、式号、行间公式与证据。

建议由计划中的 audit_thirty 入库前独立复核（第 3 位代理）顺带核对 O3KI-01–O3KI-05 的落实情况，以及台账回填项（O3KI-13）与终版校验（O3KI-07）。若处置超出上述范围，例如改写定理 5.5(ii) 或推论 6.1 的陈述，则应另做一次增量复核。
