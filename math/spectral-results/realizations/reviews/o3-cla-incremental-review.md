# Route C O3 第六子命题 O3-COUNTABLE-LINE-AVERAGING（可数谱线调制 prolate 链的亏指数二择一）处置后的最终独立增量复核报告

## §0 被审对象、哈希、复核方式与操作边界

**被审对象。** 本地子命题 O3-COUNTABLE-LINE-AVERAGING（Route C 计划 O3 的第六子命题，候选 (b′)：把 O3U 定理 B′ 从有限谱线推广到可数谱线，定理 A‴、B‴）。冻结稿经完整独立对抗复核：PASS，BLOCKER 0／MAJOR 0／MINOR 8（O3CR-01…O3CR-08）＋可选 2（O3CR-09、O3CR-10）。本报告复核此后所作的处置：34 处精确替换得到的处置后正文、证据脚本的标签改动、处置文件、两份 README 的新首段、台账与预增量校验。重点是处置新增的三处数学内容（定理 B‴(i) 的 $\tau=0$ 补述、§5.1 的 Bohr 系数补述、路线表 audit_two 行的和频说法），以及观察 8.1 与注 8.2 的改写。本报告只复核，不修改任何被审文件，不开展新研究。

行号约定：「第 N 行」若无说明指处置后正文；「冻结稿第 N 行」指冻结稿；「处置第 N 行」指处置文件。

**哈希。** 全部由本人以 `sha256sum` 与自写脚本实测，与任务所给值逐一一致。

| 文件（`library/` 下） | sha256 | 说明 |
|---|---|---|
| `route-c/proofs/route-c-o3-countable-line-averaging.md` | `d9b3f0a12152e12ae4ba5a0caabf7b7c3ef42aa45ef18d874bd881aba34282ea` | 处置后正文（79 005 字节，382 个换行） |
| `route-c/evidence/route-c-o3-cla-audited-draft.md` | `3f1a1b3f1407ae6c4b4a1e7f41d5e6a6576e54e5d4e751da7d6d00cde45361df` | 冻结稿（70 186 字节，379 个换行），即完整复核的对象 |
| `route-c/reviews/route-c-o3-cla-adversarial-review.md` | `3b9f4bf308421b3863ecd3a8c7c7ac1cd20b858a35622c4d333699a5feaa24a2` | 完整复核原报告（996 个换行），与 `full-reviewer-scratch/` 中的副本逐字节相同 |
| `route-c/reviews/route-c-o3-cla-review-disposition.md` | `d7dfb7c62c438925f18086b616632e54d95aebc933d1aecf604914395c4c8e0a` | 处置文件（149 个换行） |
| `route-c/evidence/route-c-o3-cla-check.py` | `b13e7cfd84123c7e13ac29609293ffdd388b8fb0d2e20fbba8f059337b474ab7` | 改标签后的证据脚本 |
| `route-c/evidence/route-c-o3-cla-check.out.txt` | `6b958f97e72baede523c876838b8bc83ff4dd1861f6d07f998b5923b474e502e` | 其输出（105 行） |
| `route-c/evidence/route-c-o3-cla-check.frozen.py` | `bcb2fd0d3ef963ccc100b456f0a2eab57b13ec40d9e63c41ff406f4d176d2ea9` | 复核时的脚本，与完整复核报告 §0、§4.6 所记相同 |
| `route-c/evidence/route-c-o3-cla-check.frozen.out.txt` | `804910da346985de98cdd49dc794bfe2852c60cd57b85a4537a5287c14afebc4` | 复核时的输出，与完整复核报告 §0、§4.6 所记相同 |
| `route-c/evidence/route-c-o3-cla-input-excerpts.json` | `7385522f463c201bb651e60469d2817da7bb8115659f031f87c16e553dd125e8` | 输入摘录，与完整复核时相同 |
| `route-c/evidence/route-c-o3-cla-prior-artifacts.json` | `02d990ab55993976ef8c6ad0e27ce34655fba00f15c098561288e791297af197` | 轮前 464 个文件的 sha256 |
| `route-c/evidence/route-c-o3-cla-prior-metadata.json` | `8762791208ea3714ff4fa8880a3d57425914f079a5e20b73c04a23e5c224b72f` | 轮前三个元数据文件的 base64 原文 |
| `route-c/evidence/route-c-o3-cla-preincremental-validation.json` | `5cb570afade7e0d97e6836dce68ae0482d21fdf9879b05d6a191d96863f40360` | 作者的预增量机械校验，`result: PASS` |
| `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` | `be607335…af538e`、`3e8fb8cf…bcca56`、`dff04b62…40259f` | 处置后的导航与台账；全值与预增量校验的 `post_disposition_sha256` 逐一一致 |

**语料。**
- `NCG-RH-audit_twenty_seven.zip` 的 sha256 为 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`。
- 本人逐成员比较 zip 的 2469 个文件与 `input-corpus/`（只在内存中读取 zip，不解包到磁盘）：缺失 0、不同 0、多出 0（`inc_zip.py`）。
- `input-corpus/90-INDEX.jsonl` 的 sha256 为 `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`，与摘录所记 `index_sha256` 一致。摘录的 23 条记录与索引中同 id 的记录作为 JSON 对象全部相等，且每个 id 在索引中只出现一次（`inc_excerpts.py`）。

**快照与状态文件。**
- `git-head.txt` 为 `da86ba1b812b5fc770e22197dfd179e31b294cc0`，与完整复核所记相同。
- `git-status.txt` 只列出 `Library/` 下的三个已修改元数据文件与未跟踪的本地新增文件，与预增量校验所记的 `git_status` 一致（只多出校验文件本身）。
- 完整复核人草稿区副本中 15 个有哈希的文件，sha256 与其报告 §4.6 所列逐一相符。

**复核方式。**
1. **范围。** 自写 `inc_scope.py`：把 library 快照逐文件与轮前清单比对，解码轮前元数据，检验两份 README 的后缀性质。自写 `inc_ledger.py`、`inc_ledger_text.py`：对轮前台账、`route-c-progress.before-full-review-update.json` 与当前台账作结构化比较（§2.1、§2.2、§4.5）。
2. **差异。**
   - 自写 `inc_pairs.py`：把 `disposition-tools/disposition_pairs.txt` 在内存中重新作用于冻结稿，解析方式与 `apply_pairs.py` 相同，但不写任何文件。
   - 自写 `inc_diff.py`：`difflib.SequenceMatcher(autojunk=False)`，行级加行内字符级，逐块对照处置文件 §2 与完整复核报告 §5。
   - 自写 `inc_struct.py`：比较式号、显示公式、陈述标题与节标题（§2.3、§2.4）。
3. **数学。** 对处置新写或改写的每一处数学陈述独立手推（§3）。另写数值抽查脚本 `inc_math.py`，只用 numpy、mpmath、sympy，与作者脚本、完整复核人脚本都不共享代码。
4. **证据。** 作者改标签后的脚本复制到本人草稿区，以 `python3 -I` 原样复跑并逐字节比对；比较冻结脚本与改后脚本的源码；核对新标签内容（§4.1–§4.2）。
5. **处置文件、提示词、台账与导航。**
   - 逐条对照处置文件、完整复核报告与正文。
   - §5 提示词：其中的记录 ID 对 audit_twenty_seven 索引逐一检索，CLASSIC 名对 91-SOURCES 逐一检索（`inc_prompt.py`）；约束段与 `user_prompt_archive_record.txt` 逐字比较；本次记录用户提示词与上一轮处置 §5 的提示词逐字比较（`inc_prev_prompt.py`）。
   - 对 O3U、O2、O3F、O3B 与 A-FREQ-IS-GUDERMANN、A-RESONANCE-FREQ-ARITH、A-RESONANCE-SPECTRUM、A-CLOSURE-DEFECT 的转述对照原文（§3、§4）。

**操作边界（已遵守）。**
- **写入范围。** 只在 `/home/user/work/o3f-review/incremental-scratch/` 写文件：脚本在 `scripts/`，输出在 `out/`，作者脚本的复跑副本在 `rerun/`，另有本报告。未写 `/home/user/RH` 与快照其它任何位置。
- **禁止事项。** 未做任何 git 操作，未联网，未运行 session_open.py，未分配 rev，未改正式语料。
- **Python 的运行方式。** 全部 Python 以 `python3 -I` 运行，脚本放在草稿区，以路径参数读取快照文件。作者脚本只在复制到草稿区后运行。
- **未运行的脚本。**
  - `disposition-tools/` 中的 `apply_pairs.py`（会就地写目标）、`update_progress.py` 与 `validate.py`（会写 `/home/user/RH`）一律未运行，只读源码；替换表由本人的只读脚本在内存中复算。
  - `input-corpus/` 中的脚本一律未执行。
- **后台运行。** 作者脚本的复跑以后台命令运行，标准输出与标准错误都重定向到草稿区。工具在其自身的任务目录中另记了该命令的状态，非本人脚本写入，不涉及快照与语料。
- **环境与代理。** Python 3.13.16，numpy 2.5.3、mpmath 1.3.0、sympy 1.14.0（无 scipy）。本任务只有本复核人一位，未派生其它代理。

## §1 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 3／可选 5／信息 1。不需要再做增量复核。** 三条 MINOR 分别是：
- 处置文件对「陈述标题不变」的自述不实；
- 下一项研究提示词的现状一行漏写「且 $\eta=0$」；
- 台账四处把 (C) 简写为缺 $w(\pi)=1$ 的形式。

三条都不改任何数学陈述、证明、式号或证据输出，处置人改写后以逐行差异即可核对。

要点：
- **哈希与范围。**
  - 所列 sha256 全部与实测一致；zip 与 `input-corpus/` 逐成员相同。
  - 相对轮前 464 个文件，只改了 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`，没有缺失。新增的 12 个文件都是本次记录文件。
  - 两份 README 的旧文本是新文本的精确后缀。
  - history 由 84 条增至 85 条，前 84 条不变。其余任务、其余 5 个原目标与其余顶层键都未改。
  - 冻结脚本、冻结输出、摘录与两份 prior JSON 都与完整复核所审版本相同。
- **差异对账。**
  - 替换表 34 对在内存中复算：每对恰出现一次，结果与处置后正文逐字节相同。
  - 改动共 28 处，最小改动行数 93，与申报一致。
  - 每一处都对应 O3CR-01…O3CR-10 的处置或状态行／§11 的回填，没有未申报的数学改动。
  - 式号 (1)–(15) 与 24 个显示公式不变。
  - 例外：观察 8.1 的陈述标题加了「前渐近」，另有两个粗体小标题被改写；改动本身正确，但处置文件明言「全部陈述标题」不变（O3CI-01）。
- **新增数学内容：三处都成立**（§3.1–§3.3）。
  - **$\tau=0$。** $\mathcal K$ 有限时，$E''$ 的各组成部分（(13) 的 $E$、(14) 的 $Y$、$G'$、$L^{\pm1}$、$\bar N$，以及 $g^{\rm a}$、$g^{\rm r}$、$\varrho^{\rm q}$、$\varrho^{\rm lin}$、$X^{\rm lin}$）都只含 $2F_d$ 生成的有限个频率。于是第 3 步可取 $F'$ 为全部频率，$E''_{\rm t}=0$；$\eta=0$ 时 $U\equiv0$，$u''=0$，第 4–6 步给出不含 $\tau$ 的 $n^{-3/4}$。这与注 4.1、O3U (8) 的机制相同，也与 O3U 定理 B′(i) 的「$\eta=0$ 时 $|u_j|\le Kj^{-3/4}$」一致。注 6.3 的「两者给出相同的界」与 §0 第 4 条的「代价」一致。
  - **Bohr 系数。** $C_\pi=\lim\frac1M\sum_{m=M}^{2M-1}(-1)^m(a_m-\alpha_m)/\sqrt m$ 成立：
    - 逐项极限有显式界 $\min\{1,1/(M\cos\frac{\Omega_k}2)\}$，对 $\Omega_k\to\pi$ 不一致，但控制收敛只需 $\sum|C_k|<\infty$；
    - $e$、$t$ 项为 $O(M^{-1/2})$。

    关于 O2 注 4.2′ 的说明准确，因为该论证依赖 $\min_{\nu\ne0}|e^{i\nu}-1|>0$。
  - **audit_two 的和频括注。** $|\Omega_\gamma+\Omega_{\gamma'}|\asymp\log(\gamma\gamma')$，常数为 $2\,\mathrm{sech}(\log G)$ 与 $2$；$\gamma\gamma'\in\Gamma_{\mathcal P}\setminus\{1\}$，故 O3F 引理 1.3(a) 适用。
  - **数值支持。** 本人数值抽查（`inc_math.py`）与以上结论一致。
- **其余数学与转述：准确**（§3.4–§3.7）。
  - 注 6.3 的括注：$\pi$ 线给出 $j^{-1/2}$，数值主项之比在 $j=10^6$ 时为 $1.0000022$；常数项与 $e^{\rm str}$ 为 $j^{-1}$，$\Omega=0$ 线为 $j^{-3/2}$。
  - §0 第 2、3 条的量词正确。
  - O3U 行新列的条目都在 O3U 中且被正文使用；只有 (13) 的位置括注不准（O3CI-05）。
  - 「O3U 引理 3.1′(c)（即 O2 引理 3.1(iv)…）」准确。
  - A-FREQ-IS-GUDERMANN、A-RESONANCE-FREQ-ARITH 的 concl (a)(b) 与 note、§7 对模 $\pi$ 无穷 $\mathbb Q$-秩的回答、A-RESONANCE-SPECTRUM 的两个限定，都与 audit_twenty_seven 索引原文逐字对应。
  - 状态标注准确，没有 `NUM`／`CONJ`／`OPEN`／`THM-COND` 记录承重。
- **观察 8.1、注 8.2 与证据**（§4.1–§4.3）。
  - **数字。** 全部与库内输出、冻结输出及完整复核人输出相符：$\mathfrak C_w$ 的范围、$k\le9$、6 次穿越、$0.35$／$0.43$、$122,137,78$ 与 $169,175,52$、单线对照的 33 与 $10^{26}$、7 线截断的 $1.85\times10^4$。
  - **读法。** 已不再说所算截断「(C) 不成立」「定理不适用」「非 $\ell^2$」，严格部分与 `NUM` 部分分开写出。
  - **证据脚本。** 只改了打印标签与文档串。复跑 256.2 s，与库内输出前 104 行逐字节相同；库内输出与冻结输出只在第 18、29–32、86–87 行与计时行不同。新标签的内容属实。
- **处置文件、提示词、台账与 README**（§4.4–§4.6）。
  - **处置文件。** §1 忠实转述了完整复核报告；§2 与正文的实际改动一致，只有一项「同步」没有对应改动（O3CI-04）。
  - **§5 提示词。**
    - 16 个记录 ID 与 3 个 CLASSIC 名在 audit_twenty_seven 索引与 91-SOURCES 中都存在，且各只出现一次。
    - 数学提示准确，没有越界断言：尾部部分和的量级、对数权的「预期」、$j\asymp1/\omega^2$ 的驻相穿越、$\Omega_{4/3}=\Omega_3-\Omega_2$、标架图卡归结为「先核对」。
    - 约束段只在末句增加了定时任务一句，与用户另发的消息一致。
    - 现状一行漏「且 $\eta=0$」（O3CI-02），并把辛型归于定理 D2（O3CI-08）。
  - **台账与 README。** 状态准确，与正文一致：O3 `partially_proved`，子命题 `reviewed`，audit_twenty_seven `OPEN`。具体包括：前渐近读法；「谱线有无穷多条且 $\eta=0$ 时」的 $\tau$ 措辞；Levinson 图卡与标架图卡的区分；$C_\pi$ 为 Bohr 系数。问题在 (C) 的简写（O3CI-03）与两处措辞（O3CI-07）。
  - **回填项。** 申报之外的回填项都在作者脚本的 `after_incremental_review` 分支中。只有正文 §11 的回填不受机械校验覆盖（O3CI-09）。

## §2 范围与差异核对

### 2.1 Library 快照范围

本人脚本 `inc_scope.py` 的结果如下。

- **对照轮前清单。** 轮前清单 464 条与快照逐条比对：改动 3 个，即 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`；缺失 0。
- **新增文件。** 共 12 个，恰为本次记录文件：
  - 正文 `route-c/proofs/route-c-o3-countable-line-averaging.md`；
  - `evidence/route-c-o3-cla-` 前缀的 9 个文件：`audited-draft.md`、`check.py`、`check.out.txt`、`check.frozen.py`、`check.frozen.out.txt`、`input-excerpts.json`、`prior-artifacts.json`、`prior-metadata.json`、`preincremental-validation.json`；
  - 完整复核原报告 `route-c/reviews/route-c-o3-cla-adversarial-review.md`；
  - 处置文件 `route-c/reviews/route-c-o3-cla-review-disposition.md`。
- **轮前元数据。** 三个文件的 base64 解码后，sha256 与 prior-metadata 所记一致，也与 prior-artifacts 所记一致：`eee55a84…`、`4aabe672…`、`64f87248…`。
- **README 的后缀性质。** 两份 README 的轮前文本都是新文本的精确后缀：
  - `README.md` 前置 2 406 字节；
  - `route-c/proofs/README.md` 前置 1 091 字节。

  两者各为一个新的首段加一个空行，旧文本一字未动。
- **证据与快照文件。** 冻结脚本与冻结输出的 sha256 等于完整复核报告 §0、§4.6 所记的被审版本。摘录、prior-artifacts、prior-metadata 的 sha256 也与该报告所记相同。处置文件 §3「输入摘录与轮前快照都不改」属实。

### 2.2 台账范围

- **两份轮前副本相同。** `disposition-tools/route-c-progress.before-full-review-update.json` 与 prior-metadata 解码出的轮前台账逐字节相同，sha256 均为 `64f87248…`。因此两者给出同一个比较基准。
- **结构化比较。** 本人 `inc_ledger.py` 对轮前与当前台账作结构化比较，差异共 21 处，全部落在允许范围内：
  - **O3 任务 `tasks[O3]`。**
    - 改写：`resolved_scope`（只在末尾追加「｜ 第六子命题 …」一段，前缀不变）、`remaining_gap`、`next_action`、`full_audit_result`、`full_scope_coverage.decision`（只在末尾追加一段）。
    - 只追加、前缀不变：`proof_files`（+1）、`audit_files`（+1，完整复核报告）、`evidence_files`（+9，与快照中的本次记录证据文件一一对应）、`audit_disposition_files`（+1）、`completed_subclaims`（+1，O3-COUNTABLE-LINE-AVERAGING）、`z1_followups`（+3）。
    - 不变：`status` 仍为 `partially_proved`，`full_scope_coverage.status` 仍为 `not_covered_conditional_only`，`incremental_audit_result` 仍是上一子命题 O3F 的结果（见 §4.6）。
  - **原目标 `original_goals[2]`（`record_id` = UNVER-C-PROLATE-REALIZATION）。** `local_resolution_note` 改写：插入第六子命题一段，并改写「(i) 其余」一句。`proof_files`、`audit_files` 各追加一项。`baseline_status: OPEN`、`local_resolution: partially_resolved`、`resolved_components`、`task_ids` 不变。
  - **`local_research`。** 改写 `current_subclaim`、`incremental_review`（由 `PASS` 改为 `not_yet_run`）、`next_task_reason`、`round_started_by`、`next_round_decided_by`；`previous_subclaims_this_task` 追加 O3F。
  - **`history`。** 由 84 条增至 85 条，前 84 条逐项相同。新增的第 85 条（`history[84]`）的事件为 `O3_countable_line_averaging_full_review`。
  - **其余部分。** 其余任务（含 O1、O2、O4）、其余 5 个原目标、其余顶层键都逐项不变，包括 `recommended_next_task: "O3"`、`baseline`、`current_delivery`、`delivery` 等。O1 为 `reviewed`，O2、O3、O4 为 `partially_proved`。
- **与作者更新脚本对照。** `disposition-tools/update_progress.py` 以 `after_full_review` 阶段、配合 `scope.txt` 等输入运行时，应写出的字段与上述差异逐项吻合。本人只读其源码、未运行；`scope.txt`、`gap.txt`、`full_result.txt`、`next_action.txt`、`next_reason.txt` 与台账中的相应值逐字相同。

### 2.3 正文与冻结稿的差异

**总量与替换表复算。**
- **差异块。** 本人 `inc_diff.py` 给出 28 个非相等的行级块：冻结稿一侧 45 行，处置后一侧 48 行，合计 93。这与处置文件第 51 行「28 处改动，最小改动行数为 93」一致。预增量校验的 103 行是 `unified_diff` 的计法，本人以 `n=0` 复算也得 103。
- **替换表复算。** `inc_pairs.py` 把替换表的 34 对在内存中依次作用于冻结稿：
  - 每个旧文本在依次替换时恰出现一次，在原始冻结稿中也恰出现一次；
  - 34 个标签互不相同；
  - 结果与处置后正文逐字节相同（sha256 `d9b3f0a1…`）；
  - 每个新文本在处置后正文中恰出现一次。

**逐块对照。** 下表中「新」指处置后正文的行号。

| # | 新行 | 改动内容（摘要） | 对应处置 | 判断 |
|---|---|---|---|---|
| 1 | 3 | 状态行：完整复核 PASS，处置后提交最终增量复核（结果见 §11） | 回填 | 申报的占位 |
| 2 | 13 | §0 第 2 条补「与每个 $c_2<2c_\varepsilon\sqrt{\lvert k_\infty\rvert}$」 | O3CR-02(2) | 准确，与定理 A‴(ii) 第 149 行一致 |
| 3 | 15 | §0 第 3 条：恒等式对任意实 $d$ 成立；「$\Pi^2+F$ 有界、$\lvert\varrho^{\rm rem}\rvert\le K/j$」限于 (H1′)–(H4′)；粗体小标题删去「精确恒等式」 | O3CR-02(1) | 准确；小标题改动未申报（O3CI-01） |
| 4 | 19 | §0 第 4 条「代价」改为「谱线有无穷多条且 $\eta=0$ 时」，并补谱线有限时的情形 | O3CR-10(1) | 准确（§3.1） |
| 5 | 25 | §0 第 7 条：严格部分与前渐近 `NUM` 读法 | O3CR-01(4) | 准确（数字见 §4.3） |
| 6 | 29 | §0 未证断点：$\tau$ 限于谱线有无穷多条；边界数据限于 Levinson 图卡 | O3CR-10(1)(2) | 准确（与 O3B 注 5.2 一致，§4.4） |
| 7 | 42 | §1.2：「对 $d_n$」的限定；驱动项的频率律为 THM | O3CR-04(1) | 准确（§3.6） |
| 8 | 58 | §1.4 O3U 行补列 (4)、(12)(13)、$V^-_\infty$、(16)、§6.1、引理 6.1′(a)–(c)(e) | O3CR-04(2) | 条目都在 O3U 中，正文都用到；(13) 的位置括注不准（O3CI-05） |
| 9 | 67–68 | A-RESONANCE-FREQ-ARITH 行分列 concl (a)(b) 与 note；新增 A-FREQ-IS-GUDERMANN 行 | O3CR-05(2)、O3CR-04(1) | 与索引原文一致（§3.6） |
| 10 | 82–90 | 路线表：加「域条件」列；audit_one 损失；audit_two 加和频与统一后的收益；audit_six 的准确输入、损失与末栏「前渐近」 | O3CR-03(1)(2)(5)(6)、O3CR-10(1)、O3CR-01 | 准确（§3.3）；audit_six 末栏的「前渐近」二字是同类改动，未逐字申报，可接受 |
| 11 | 94 | 表后一段改为「三条机制不同，只有 audit_one 可执行」；粗体小标题改为「机制不同的路线」 | O3CR-03(4) | 准确；小标题改动未申报（O3CI-01） |
| 12 | 96 | Q-CONTROL：「前渐近对照」 | O3CR-01(5) | 基本准确；[X] 组还含 $p=\frac32$（O3CI-06） |
| 13 | 190 | §5.1：$C_\pi$ 是 Bohr 系数；关于 O2 注 4.2′ 的说明 | O3CR-09 | 正确（§3.2） |
| 14 | 194 | 定理 B‴(i)：$\mathcal K$ 有限且 $\eta=0$ 时可取 $\tau=0$ | O3CR-10(1) | 正确（§3.1） |
| 15 | 283 | 定理 B‴(i) 证明：出处写作「O3U 引理 3.1′(c)（即 O2 引理 3.1(iv)…）」，并补 $\tau=0$ 一句 | O3CR-04(3)、O3CR-10(1) | 正确（§3.1、§3.5） |
| 16 | 301 | 注 6.3：「两者给出相同的界」与新括注 | O3CR-10(1)、O3CR-07 | 正确（§3.1、§3.4） |
| 17 | 322 | §7：A-RESONANCE-SPECTRUM 的转述 | O3CR-06 | 与原文一致（§3.6） |
| 18 | 325 | §7：模 $\pi$ 的无穷 $\mathbb Q$-秩 | O3CR-05(1) | 与原文一致（§3.6） |
| 19 | 332–336 | 观察 8.1：开头写明截断满足 (C)；各组括注；$p=\frac34$、$p=1$ 改为实测数据；标题加「前渐近」 | O3CR-01(1)(2) | 数字全部一致（§4.3）；标题改动与「陈述标题不变」的自述不符（O3CI-01） |
| 20 | 338 | 复核人两类对照 | O3CR-01(3) | 与复核人输出一致（§4.3） |
| 21 | 340–342 | 读法；注 8.2 末句 | O3CR-01(3)(6) | 准确（§3.7） |
| 22 | 351 | §9 脚本说明：只改标签，冻结版本另存 | O3CR-01(8)、O3CR-08 | 与源码比较一致（§4.1） |
| 23 | 357 | §9 [D] 的口径 | O3CR-08(1)(2) | 与脚本一致（§4.2） |
| 24 | 360 | §9 [X] 行 | O3CR-01(5) | 准确 |
| 25 | 367–371 | §10：断点、证据强度、audit_one、audit_two、audit_six 的模板项 | O3CR-10(1)(2)、O3CR-01(7)、O3CR-03(3)(5) | 准确 |
| 26 | 375–376 | §10：最小断点 (4)；Z1 拟登记文本 | O3CR-10(2)、O3CR-01(7) | 准确；Z1 文本与复核人建议逐字相同 |
| 27 | 378 | §10 末项改为指向处置文件的链接 | O3CR-03(7) | 链接有效 |
| 28 | 382 | §11 复核与处置摘要 | 回填 | 与处置文件一致；增量复核结果尚待回填（§4.6） |

**有无未申报的改动。** 没有删去任何证明步骤，没有削弱已证结论。被删的文字都被更准确的文字取代：
- 「(C) 不成立」「定理不适用」「越界对照」「表现为非 $\ell^2$」「放大停止增长」「增速逐段下降」「增量递减」「不能简单删去」；
- 「它属于 $E''$ 的尾部」；
- 「对有限谱线，B′ 是更强的陈述」；
- 「（只来自 $\pi$ 线与 $e^{\rm str}$）」；
- 脚本中的「(C1)」「OUTSIDE」「EXPLORATORY」。

本人全文检索确认，这些措辞不再以肯定的形式出现；「非 $\ell^2$」只剩第 340、376 行的否定用法。

新增的严格内容只有定理 B‴(i) 的 $\tau=0$ 及其证明一句、§5.1 的 Bohr 系数一段，以及 audit_two 行的和频括注（不承重），都附有正文内的推导；本人重推成立（§3）。没有未申报的数学改动。未逐字申报的只有措辞层面的三处：观察 8.1 标题、§0 第 3 条与 §2 表后段的粗体小标题（O3CI-01），以及 audit_six 末栏的「前渐近」二字。

### 2.4 式号、显示公式与陈述标题

本人 `inc_struct.py` 的比较结果：
- 式号 (1)–(15) 的位置与内容不变；
- 24 个显示公式逐一相同；
- 22 个节标题相同；
- 19 个陈述标题中有 18 个相同，唯一不同的是观察 8.1 的标题：
  - 冻结稿第 331 行：「**观察 8.1（`NUM`，不承重；§9 [X]）.**」
  - 第 332 行：「**观察 8.1（`NUM`，不承重，前渐近；§9 [X]）.**」

  这一改动本身正确，属于 O3CR-01 的前渐近读法。但处置文件第 46 行自述「不改式号 (1)–(15)、24 个显示公式与全部陈述标题」，与此不符；预增量校验也没有检查标题。另有两个非陈述的粗体小标题被改动：第 15 行（§0 第 3 条）与第 94 行（§2 表后段）。见 O3CI-01。

### 2.5 逐条处置的评估（对照完整复核报告 §5 原文）

- **O3CR-01（观察 8.1 等）：充分、准确。** 复核人建议的八项最小修改全部落实：
  - 开头的截断说明，以及 $\mathfrak C_w$ 的范围；
  - 「无穷族满足／不满足 (C)」的括注；
  - 删去「非 $\ell^2$」；
  - §0 第 7 条；
  - 两处措辞改为实测增量；
  - §9 [X] 行与 Q-CONTROL；
  - 注 8.2 末句；
  - 脚本表头。

  Z1 文本与复核人 §6 的建议逐字相同。数字全部核对无误（§4.3）。处置表第 (7) 项「未证断点的 (C) 一项同步」在正文中没有对应的改动（O3CI-04）。
- **O3CR-02（§0 量词）：充分、准确。**
- **O3CR-03（路线表与 §10 模板）：充分。**
  - 「域条件」列：audit_one 写明「同 O3U：链闭包，$T_0^*=T_{\max}$（O3U 引理 3.1′，即 O2 引理 3.1）」，audit_four 写「—」，其余行写「同上」，与处置表一致；
  - audit_six 的损失与准确输入、§10 的 audit_one、audit_two、audit_six 模板项、表后段的计数、audit_two 收益的统一与 §10 末项的链接，都已落实。
- **O3CR-04（输入表与出处）：充分。** A-FREQ-IS-GUDERMANN 行、§1.2 的「对 $d_n$」与出处写法都准确。O3U 行所列各条目都存在且被使用，只有 (13) 的位置括注不准（O3CI-05，可选）。
- **O3CR-05、O3CR-06、O3CR-07、O3CR-08：充分、准确**（§3.4、§3.6、§4.2）。
- **O3CR-09（可选）：已采纳，正确**（§3.2）。
- **O3CR-10（可选）：已采纳，正确**（§3.1）。断点改为「Levinson 图卡」，与 O3B 注 5.2 原文一致。

## §3 数学与转述核对

下文逐处重推处置新写或改写的数学陈述。「✓」表示本人独立推出同一结论。数值抽查见 `inc_math.py` 与 `out/inc_math.out.txt`，该脚本与作者脚本、完整复核人脚本都不共享代码。

### 3.1 定理 B‴(i) 的 $\tau=0$ 补述（第 194、283 行），以及注 6.3（第 301 行）

**(a) $\mathcal K$ 有限时 $E''$ 的表示有限。** 记 $F_d:=\{\pm\Omega_k:k\in\mathcal K\}\cup F_e$（变量 $m$）。$\mathcal K$ 有限，且 (H3′) 给出 $F_e$ 有限，故 $F_d$ 有限，$d=\delta+e^{\rm str}\in\mathcal T^{1/2}_3(F_d)$。由引理 3.2(b)–(d)（有限表示的和、积、平移、符号乘积与指标加倍仍是有限表示），逐项检查如下：
- (10) 的 $g^{\rm a}$、$g^{\rm r}$ 与 $g$，频率都含于 $2F_d$。$g^{\rm r}$ 只含谱线频率，没有新频率。
- $\Pi=-\mathfrak wg$、$\Pi^{\rm a}$、$\Pi^{\rm r}$、$\pi=\Pi-S\Pi$：$\mathfrak w$ 是符号，频率不变 ✓。
- $h=d_{m_j}g_{j+1}$、$F=S^{-1}h/(\kappa j)$ 与 $\varrho^{\rm q}$：频率含于 $2F_d+2F_d$ ✓。
- $\varrho^{\rm lin}$ 与 $X^{\rm lin}$：$\Phi(\alpha,\alpha)$ 是符号，$\Phi(d,\alpha)$、$\mathfrak b$、$X^{\rm lin}$ 关于 $d$ 线性，系数为符号，频率含于 $2F_d$ ✓。
- (13) 的 $E$：四个元素是上述各量与符号 $\varepsilon_j$、$\kappa j/(\alpha_{m_j}\alpha_{m_j+1})$、$\frac1j$ 的有限积 ✓。
- (14) 的 $Y$：$\mathcal P=\int(S\Pi^{\rm a})^{\rm osc}$ 由 (2) 逐频率给出，频率含于 $\Pi^{\rm a}$ 的非零频率；$\Pi^2+F$ 有限 ✓。
- $G'$（$\Pi_{j+1}$、$\varrho^{\rm q}$、$\Pi^2_{j+1}$）、$L^{\pm1}=I+\mathrm{Nil}(\mp\Pi)$ 与 $\bar N_j=\widehat N(\mu_j,k_j)$（$\mu_j$ 为符号）：都有限 ✓。

于是 $E''=L_{j+1}EL_j^{-1}+\varepsilon_j^2(G'Y-Y_{j+1}\bar N)$ 的元素属于 $\mathcal T^{-1}_1(F'')$，其中 $F''$ 有限，是 $2F_d$ 的至多四重和集的子集 ✓。

处置文件第 47 行写这一句「只用到 (H3′) 中 $e^{\rm str}$ 的频率集有限，以及 (14) 中 $Y$ 与 (13) 中 $E$ 的各项……只含有限个频率」。严格说还用到 $L$、$G'$、$\bar N$ 的有限性，但它们由同一个有限集 $F_d$ 构成，不构成缺口。

**(b) 第 3 步取 $F'$ 为全部频率。** 取 $F':=F''\cup\{0\}$（有限、对称）。于是 $E''_{\rm h}=E''$，$E''_{\rm t}=0$，O2 引理 4.4 适用（$d_{F'}>0$）。$\|E''_{\rm t}\|\le\delta/j$ 对 $\delta=0$ 也成立，故可取 $\delta=0$ ✓。

**(c) $\eta=0$ 时 $u''=0$。** $\eta=0$ 时 $e^{\rm sm}\equiv0$，故 $H\equiv0$、$\mathcal U\equiv0$，(25) 中 $U\equiv0$，(A4) 以 $\mathfrak u=0$ 成立。§5.5 写 $\mathfrak u=(1+\tau')c_B\eta$，在 $\eta=0$ 时同样为 $0$。于是 $U'=LUL^{-1}=0$，$U''=U'+E''_{\rm t}=0$，$u''=(1+\Pi^*+\tau)^2\mathfrak u+\delta=0$ ✓。

**(d) 第 4–6 步不含 $\tau$。** $u''=0$ 时：
- $\|U^\sharp_j\|\le(1+\tau)\varkappa_Vu''/j=0$；
- 行列式记账 $\det\Lambda_k\le|\det M^{(3)}_k|(1+(2+\tau)\|R'''_k\|)$ 的乘积收敛；
- $\prod_{k<n}|\lambda^\pm_k|\le K_2n^{-\beta}$；
- 第 6 步得 $|W_n|\le K|W_{j_0}|n^{-\beta}$。

$\beta=\frac34$，$|u_n|\le|\widehat W_n|$，即 $|u_j|\le Kj^{-3/4}$，常数不经 $\delta(\tau')$ 依赖 $\tau$ ✓。这正是 O3U 定理 A″ 的「$\mathfrak u=0$ 时可取 $\tau=0$」（O3U 第 195、237 行：「$\mathfrak u=0$ 时这些因子不出现……指数为 $-\beta$」）与注 4.1 的机制 ✓。

另有一条独立的验证途径：$\mathcal K$ 有限时 (H2∞) 就是 O3U (H2′)（第 190 行），而 O3U 定理 B′(i)（O3U 第 310 行）明写「$\eta=0$ 时 $|u_j|\le Kj^{-3/4}$」。补述因此与已审结果一致 ✓。

$t$ 与 $z$ 只进入可和项 $R$，不影响上述论证 ✓。$\mathcal K$ 有限是充分条件；第 19 行「代价」的措辞「谱线有无穷多条且 $\eta=0$ 时只得 $-\frac34+\tau$」说的是本文件所证明的结论，没有断言 $\tau$ 不能去掉，准确。

**(e) 注 6.3 与其它各处一致。**
- **$\eta>0$。** 两定理都是 $K_\tau j^{-3/4+c_*\eta+\tau}$，$c_*$ 相同（O3U (18)）。
- **$\eta=0$。** 两定理都是 $Kj^{-3/4}$。
- **(ii)。** 两者都给出「对每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$ 增长 $\ge c_1e^{c_2\sqrt n}$」：B′ 经 A″(ii)，用到 (A6⁻)，而 $\det\widehat M_j=(1-\frac1j)^{3/2}$ 满足它；B‴ 经 A‴(ii)，不用 (A6⁻)。

故「两者给出相同的界」准确 ✓。这与第 19 行 §0 第 4 条的「代价」、第 84 行 audit_one 行的损失、第 369 行 §10 audit_one 的损失一致；台账 `scope`、两份 README 也都写作「谱线有限且 $\eta=0$ 时可取 $\tau=0$」，与此一致。唯一漏写「且 $\eta=0$」的是处置文件 §5 提示词的现状一行（处置第 104 行），见 O3CI-02。

### 3.2 §5.1 的 Bohr 系数补述（第 190 行）

**(a) 极限式成立。** 对 $m\ge m_0$，
$$\frac{a_m-\alpha_m}{\sqrt m}=\sum_kC_k\cos(\Omega_km+\varphi_k)+\frac{e_m+t_m}{\sqrt m}.$$
- **余项。** $e^{\rm str}\in\mathcal T^0_3$ 有界，$|e^{\rm sm}|\le\eta$，$t$ 有界，故第二项为 $O(m^{-1/2})$。乘 $(-1)^m$ 后在窗口 $[M,2M)$ 上的平均为 $O(M^{-1/2})\to0$ ✓。
- **逐项极限。** 记 $A_k(M):=\frac1M\sum_{m=M}^{2M-1}(-1)^m\cos(\Omega_km+\varphi_k)$。
  - $\Omega_k=\pi$ 时，$(-1)^m\cos(\pi m+\varphi)=\cos\varphi$，$A_k(M)=\cos\varphi_k$。
  - $\Omega_k\in[0,\pi)$ 时，$(-1)^m\cos(\Omega m+\varphi)=\frac12[\cos((\Omega+\pi)m+\varphi)+\cos((\Omega-\pi)m+\varphi)]$，且 $|\sin\frac{\Omega\pm\pi}2|=\cos\frac\Omega2>0$，故
  $$|A_k(M)|\le\min\Bigl\{1,\ \frac1{M\cos(\Omega_k/2)}\Bigr\}\longrightarrow0 .$$
- **交换极限。** $|C_kA_k(M)|\le|C_k|$，$\sum|C_k|<\infty$，由控制收敛（Tannery 定理），$\sum_kC_kA_k(M)\to C_\pi$ ✓。

**(b) 对 $\Omega_k\to\pi$ 的谱线的一致性。** 上界 $\frac1{M\cos(\Omega_k/2)}$ 在 $\Omega_k\to\pi$ 时不一致，所以逐项收敛对 $k$ 不一致。但控制收敛只需逐项收敛加可和的控制，正文「由 $\sum|C_k|<\infty$ 的控制收敛保证」准确 ✓。

还可补一点：在 (C) 下，收敛甚至是一致定量的，$\sum_{\Omega_k<\pi}|C_k||A_k(M)|\le\mathfrak C_w/M$。

数值（`inc_math.py` (a)）：
- **配置。** 400 条在 $\pi$ 处累积、使 (C) 不成立的谱线（$\pi-\Omega_k=1/(k+1)$，$C_k=0.3k^{-1.3}$），加 400 条在 $0$ 处累积的谱线、一条 $C_\pi=0.37\cos0.6$ 的 $\pi$ 线、带 $\pi$ 分量的 $e^{\rm str}$、$|e^{\rm sm}|\le0.25$ 与稀疏的 $t$。
- **结果。** 窗口平均与 $C_\pi$ 之差在 $M=10^3,10^4,10^5,10^6$ 时为 $2.1\times10^{-2}$、$6.2\times10^{-3}$、$2.0\times10^{-3}$、$6.3\times10^{-4}$，按 $M^{-1/2}$ 下降。这正是 $e^{\rm str}$ 的 $\pi$ 分量除以 $\sqrt m$ 后的贡献，与 (a) 的余项一致。
- **非一致性的实测。** $\epsilon=10^{-5}$、$M=10^3$ 时 $|A(M)|=0.9999$，与上界一致。

**(c) 措辞。** 准确地说，$C_\pi$ 是序列 $(a_m-\alpha_m(\sigma))/\sqrt m$ 在频率 $\pi$ 处的 Bohr–Fourier 系数。$\alpha(\sigma)$ 是固定的，故它是 $a$（与 $\sigma$）的泛函，与所取的 (H2∞) 分解无关；$k_\infty=1-C_\pi^2/(2\pi\lambda^2)$ 只依赖 $a$ 与 $\lambda$。「$a$ 本身的 Bohr 系数」是可接受的简称，紧随其后的公式已给出准确含义 ✓。

**(d) 关于 O2 注 4.2′ 的说明。** O2 注 4.2′（O2 第 140 行）的论证用窗口平均与 $|\frac1L\sum e^{i\nu l}|\le\frac2{L|e^{i\nu}-1|}$，所得常数依赖 $\min_{\nu\ne0}|e^{i\nu}-1|$。频率在 $0$ 处累积时，这个最小值为 $0$，论证至多给出 $o(j^\mu)$，给不出 $O(j^{\mu-1/2})$。频率在其它点累积则不影响该论证。所以「频率在 $0$ 处累积时……不直接适用」准确 ✓。

「本文件不需要它」也准确：定义 3.1 末句（第 106 行）规定一切均值都对显式表示取；定理 A‴ 与 B‴ 的证明自始至终只用一个固定的显式表示；门槛 $\mu_\infty$、$k_\infty$ 只依赖 $C_\pi$，而 $C_\pi$ 已由 (a) 与表示无关 ✓。

### 3.3 路线表 audit_two 行的和频括注（第 85 行；§10 第 370 行）

**(a) 和频与 $\log(\gamma\gamma')$ 同阶。** 由 A-FREQ-IS-GUDERMANN 的 Cor 5.1，或直接由 $\mathrm{gd}(x)=2\arctan e^x-\frac\pi2$，有 $\Omega_\gamma=2\,\mathrm{gd}(\log\gamma)$。设 $\gamma,\gamma'\in(1,G]$（标准形），由 $\mathrm{gd}$ 为奇函数与中值定理（$\mathrm{gd}'=\mathrm{sech}$），
$$\Omega_\gamma+\Omega_{\gamma'}=2\bigl(\mathrm{gd}(\log\gamma)-\mathrm{gd}(-\log\gamma')\bigr)=2\,\mathrm{sech}(\xi)\,\log(\gamma\gamma'),\qquad|\xi|\le\log G .$$
因此
$$2\,\mathrm{sech}(\log G)\,\log(\gamma\gamma')\le|\Omega_\gamma+\Omega_{\gamma'}|\le2\log(\gamma\gamma'),$$
即 $|\Omega_\gamma+\Omega_{\gamma'}|\asymp|\log(\gamma\gamma')|$ ✓，与处置文件第 49 行的理由相同。

**(b) O3F 引理 1.3 适用。** $\gamma\gamma'\in\Gamma_{\mathcal P}$，且 $\gamma\gamma'>1$，故 $\gamma\gamma'\ne1$。O3F 引理 1.3(a)（O3F 第 112–115 行）给出
$$|\log(\gamma\gamma')|>\max(2,\|e(\gamma\gamma')\|_\infty)^{-C_{\mathcal P}},\qquad\|e(\gamma\gamma')\|\le\|e(\gamma)\|+\|e(\gamma')\| .$$
「和频同理，换为 $\gamma\gamma'$」成立 ✓。

**(c) 适用范围。** 括注只限于「近 1 族内」，此时和频趋于 $0$；近 $\pi$ 的和频仍写作「加法关系，不由引理 1.3 控制」，二者不混淆 ✓。这一句只用于路线比较（audit_two 未执行），不承重 ✓。

数值（`inc_math.py` (b)）：近 1 族的十个最佳逼近与 $\frac43,\frac98,\frac{32}{27},\frac32$ 的一切配对，$|\Omega_\gamma+\Omega_{\gamma'}|/\log(\gamma\gamma')\in[1.947,2.000]$，在预言区间 $[1.811,2]$ 内。

附带一点：该行所写的下界省略了 $\max(2,\cdot)$，这是冻结稿原有的写法，完整复核报告 §3.8 已判为无碍，新括注沿用它。

### 3.4 注 6.3 的新括注（第 301 行）

由 (9)，$\varrho^{\rm lin}_j=[\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j}+\Phi(d,\alpha)_{m_j}+\mathfrak b_j]/(\kappa j)$。链变量的零频只来自变量 $m$ 中 $\nu\in\{0,\pi\}$ 的分量（引理 3.2(d)）。逐项计算如下（$\Delta\alpha_m=1+O(m^{-2})$，$\mathfrak b_j\approx-g_{j+1}+3g_j$）：

| 来源 | 零频贡献 | 本人数值（`inc_math.py` (d)，$j=10^4\to10^6$ 的局部幂） |
|---|---|---|
| 常数项 $(\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j})/(\kappa j)$，$\Phi(\alpha,\alpha)\in1+\mathcal S^{-1}_\infty$ | $O(j^{-1})$ | $-0.96$、$-1.00$ |
| $\pi$ 线：$\Phi(d,\alpha)\approx2(-1)^rC_\pi\sqrt{2j}$，$\langle\mathfrak b\rangle\approx-4\sqrt2(-1)^rC_\pi\sqrt j$ | $-2\sqrt2(-1)^rC_\pi/(\kappa\sqrt j)$，即 $O(j^{-1/2})$ | $-0.48$、$-0.50$；窗口均值与主项预言之比在 $j=10^4,10^5,10^6$ 时为 $1.00021$、$1.000022$、$1.0000022$ |
| $e^{\rm str}$（$\nu=\pi$ 分量有界，$\nu=0$ 分量的差分属于 $\mathcal S^{-1}$） | $O(j^{-1})$ | $-0.96$、$-1.00$ |
| $\Omega=0$ 的 $\sqrt m$ 线：$\Delta d=O(m^{-1/2})$ | $O(j^{-3/2})$ | $-1.45$、$-1.49$ |
| $\Omega\in(0,\pi)$ 的线 | 无零频（$2\Omega\notin2\pi\mathbb Z$） | 只有窗口泄漏，正负交替 |

括注「$j^{-1/2}$ 阶只来自 $\pi$ 线；常数项……、$e^{\rm str}$ 与 $\Omega=0$ 的线只贡献 $O(j^{-1})$ 或更小」与此一致，也与完整复核报告 §3.7 的表一致 ✓。结论 $\langle\varrho^{\rm lin}\rangle\in\mathcal S^{-1/2}_2$ 不变 ✓。

### 3.5 §0 第 2、3 条的量词；O3U 行的新列条目；出处写法

**§0 第 2、3 条。**
- **第 2 条（第 13 行）。** 「对任意大小的无结构项与每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$」与定理 A‴(ii)（第 149 行）的量词逐项相同 ✓。
- **第 3 条（第 15 行）。** 恒等式 (11) 对任意实 $d$ 成立，见引理 5.2 第 234–235 行与证明第 238 行。「$\Pi^2+F$ 有界」由引理 5.1(a) 的 $\Pi,F\in\mathcal A^0_3$ 得到，「$|\varrho^{\rm rem}_j|\le K/j$」见第 236 行，二者都限于 (H1′)–(H4′) ✓。

**O3U 行（第 58 行）的新列条目，逐一核对。**

| 条目 | O3U 原文位置 | 正文用处 | 判断 |
|---|---|---|---|
| (4)：$\widehat N$ 的定义与 $\widehat N^2=-kI$ | O3U 第 157–159 行 | 第 136 行的 (D2)；第 171 行「由 O3U (4)，$\bar N_j^2=-k_jI$」 | ✓ |
| (12)：第 4 步的判别式 | O3U 第 226–229 行（定理 A″ 证明第 4 步） | 第 169 行第 4–6 步 | ✓ |
| (13)：锥系统 $z_{j+1}=(\mathrm{diag}(\lambda^\pm_j)+P_j)z_j$ | O3U 第 239–243 行，属于引理 5.1（锥），不在定理 A″ 的证明第 4–6 步内 | 第 171 行「$z_j$ 满足 O3U (13)」 | 条目准确；但行内写作「定理 A″ 证明第 1、4–6 步（含 (12)(13)）」，(13) 的位置不准（O3CI-05） |
| (ii) 证明中的 $V^-_\infty$ | O3U 第 261 行 | 第 171 行 | ✓ |
| (16)：$C_\pi$、$\bar C$、$\mathfrak c$ | O3U 第 292–296 行 | 第 190 行 | ✓ |
| §6.1 的标准形化归 | O3U 第 291 行 | 第 190 行 | ✓ |
| 引理 6.1′(a)–(c)(e) | O3U 第 329–347 行 | (b) 见第 226 行，(c) 见第 228 行，(e) 见第 210、230 行；(a) 未点名，其内容 $\mathfrak w\in\kappa^{-1/2}j^{-1/2}(1+\mathcal S^{-1}_\infty)$ 在第 220、226 行引理 5.1(a)(c) 的证明中使用 | ✓（与完整复核报告 O3CR-04(2) 的指认一致） |

**出处写法。** 第 283 行写「O3U 引理 3.1′(c)（即 O2 引理 3.1(iv)，对一切正数列 $a_m$、$b_m=0$ 成立）」。
- O2 引理 3.1（O2 第 101 行）对任意正数列、零对角的 Jacobi 矩阵陈述，(iv) 正是「$\mathrm{def}(T^r)\in\{(0,0),(1,1)\}$，且为 $(1,1)$ 当且仅当 $\sum_j|P^{(r)}_j(i)|^2<\infty$」。
- O3U 引理 3.1′(c)（O3U 第 116 行）把 O2 引理 3.1 的 (i)–(iv) 转到实际权上，理由是其证明只用 $b_n=0$、$a_n>0$。

因此该写法准确 ✓。第 84 行 audit_one 的域条件「O3U 引理 3.1′，即 O2 引理 3.1」同理 ✓。

### 3.6 转述与状态（对照 `records/audit_thirty/records.jsonl` 原文）

- **A-FREQ-IS-GUDERMANN（新行，第 68 行）。**
  - **状态与出处。** 状态 THM ✓。ref 为「single-prime-resonance.md Thm 5、Cor 5.1–5.2」✓；索引另列 `.out.txt (D),(H)`，表中省略，无碍。
  - **转述。** 「$\Omega_\gamma=2\,\mathrm{gd}(\log\gamma)$」即 Cor 5.1 ✓。「只关于驱动项 $\mathcal C^{(k)}_{nn}$，不是关于 $d_n$」对应 note「THIS IS A STATEMENT ABOUT $\mathcal C^{(k)}_{nn}$, NOT YET ABOUT $d_n$」，以及 name 中的「for $d_n$ itself it needs UNVER-RESONANCE-LAST-STEP」✓。
  - **承重与引用。** 标「否（§7 前提的状态）」✓。§1.2（第 42 行）与 §7（第 319 行）的引用与此一致 ✓。
- **A-RESONANCE-FREQ-ARITH（第 67 行）。**
  - **concl (a)。** 写作 $e^{i\Omega_\gamma}=-(1+i\gamma)^4/(1+\gamma^2)^2\in\mathbb Q(i)$。这与记录 name 中的写法相同，也等于 concl (a) 的 $-(\frac{1+i\gamma}{1-i\gamma})^2$ ✓。「$\Omega_2+\Omega_3=\pi$ 等频率关系是 Gauss 整数分解」对应 concl (a) 的「are Gaussian factorisations」✓。
  - **concl (b)。** 「候选频率集 $\{\Omega_\gamma:\gamma\in\Gamma_+\}$ 在模 $\pi$ 下有无穷 $\mathbb Q$-秩」对应 concl (b) 的末句「Hence the candidate frequency set … has infinite $\mathbb Q$-rank mod $\pi$」✓。
  - **note。** 括注「这是关于频率集的陈述，不是关于观测支撑的陈述」对应 note 的「so (b) is a statement about the frequency SET, not about the observed support」✓。
- **§7 对模 $\pi$ 无穷 $\mathbb Q$-秩的回答（第 325 行）。**
  - **不影响落在哪一侧。** 定理 B‴ 与 (C) 确实不含任何算术或线性独立性假设，故这一秩不影响 $\{2,3\}$ 落在条件的哪一侧 ✓。「只与 audit_two 和 Floquet 型方法有关」是合理的读法。
  - **$\Omega_{p^m}$ 的振幅。** 「(b) 所涉的候选频率 $\Omega_{p^m}$（$m\ge2$）……振幅为零」对应三条记录：
    - A-RESONANCE-FREQ-ARITH 的 note：「numerically the $\sqrt n$-resonances at $\gamma=p^m$, $m\ge2$, have ZERO amplitude」；
    - A-CLOSURE-DEFECT 的 concl (2)：「$C_4,C_8,C_{16}<10^{-4}$」「prime powers … are absent」；
    - A-RESONANCE-SPECTRUM 的 (3)：「consistent with amplitude 0」。

    正文标 `NUM` ✓。$m=1$ 的 $\Omega_p$ 在观测支撑中，正文只对 $m\ge2$ 作此断言，准确 ✓。
- **A-RESONANCE-SPECTRUM（第 322 行）。**
  - **逐字对照。** 「在 $n\le10^3$ 内测得 $d_n=C_p\sqrt n\cos(\Omega_pn+\varphi_p)+B_p\cos(2\Omega_pn+\psi_p)+O(n^{-1/2})$」与 concl 的「For $\mathsf V_f=\{p\}$, within $n\le10^3$: …」逐字对应 ✓。「$j\ge3$ 的谐波未分辨」对应「(5) $j\ge3$ IS NOT RESOLVED」✓。
  - **其余。** 「二次谐波是一条 $O(1)$ 谱线」对应 (2)：单素数只有 $2\Omega_p$ 一条，$B_2=0.188$、$B_3=0.035$ ✓。状态 `NUM`，不承重 ✓。
- **状态与承重总检。**
  - 新增与改写的段落中，`NUM`、`CONJ`、`OPEN`、`THM-COND` 记录都只出现在条件式读数、§8 与 §9：A-CLOSURE-DEFECT 用于选择规则，A-RESONANCE-SPECTRUM、UNVER-RESONANCE-LAST-STEP 用于 §7 前提，观察 8.1 与复核人对照标为 `NUM`，推论 7.1 标为 THM-COND。
  - 没有任何一条被写成承重 ✓。§1.4 表的承重栏只有经典清单、背景、04-ROUTE-C、C-ARCH-JACOBI、O3U、O2 为「是」，与完整复核报告 §2.4 相同 ✓。
  - 全文没有出现 Friedrichs 延拓。

### 3.7 观察 8.1 与注 8.2 的数学部分（第 332–342 行）

- **截断满足 (C)，定理适用。** 29 条线是有限和，故 $\mathfrak C_w<\infty$；$\eta=0$，小 $m$ 处改为 $\alpha_m$ 只改动有限项，计入 $t$。于是 O3U 定理 B′(i) 直接给出 $O(j^{-3/4})$（不带 $\tau$）与两链极限圆；按 §3.1，定理 B‴(i) 现在也给出同样不带 $\tau$ 的界。「定理 B‴ 与 O3U 定理 B′ 预言截断的包络最终为 $O(j^{-3/4})$、两链极限圆」准确 ✓。
- **穿越的位置与次数。** $j_k=\kappa/(4\epsilon_k^2)=\kappa4^k/4$。$\lambda=0.3$ 时 $\kappa=16\pi\lambda^2=4.5239$，于是 $j_9=2.96\times10^5\le10^6<j_{10}=1.19\times10^6$，$j_3=72.4<10^2\le j_4=290$。因此「$j\le10^6$ 只含 $k\le9$ 的穿越」「其中落在 $[10^2,10^6]$ 内的约 6 次」都准确，后者恰为 $k=4,\dots,9$ ✓（`inc_math.py` (e)）。
- **注 8.2 末句。** 「(C) 成立时这一效应被定理吸收：头部谱线进入常数（阈值与可和余项），尾部谱线进入 $E''_{\rm t}$ 的任意小指数损失；指数 $-\frac34$ 不变（$\eta=0$ 时至多差 $\tau$）」与定理 A‴ 的结构相符：
  - 第 167 行的阈值与 $K$ 依赖 $\delta$（经 $F'$）；
  - 尾部只以 $u''$ 中的 $\delta$ 进入指数。

  有限谱线时没有尾部，按 §3.1 也没有 $\tau$；「至多差 $\tau$」与此相容。该句属于启发式注释，标「未证，不承重」，所作的简化（尾部谱线对第一次平均的常数也有小贡献）可以接受。
- **§0 第 7 条的严格部分。** 「(C) 中 $\pi$ 附近的部分能否删去，本文件不判定」与 §8 第 2 项、§10 证据强度一行（第 368 行）一致 ✓。

## §4 证据、处置文件、提示词、台账与 README 核对

### 4.1 证据脚本：源码比较与复跑

**源码比较。** 冻结版 `check.frozen.py` 与库内 `check.py` 的 `diff` 只有四块：
- 文档串的 [X] 一行（第 6 行），改为两行（第 6–7 行）；
- [D] 节近 1 族的标题字符串（第 207 行 → 第 208 行）；
- [D] 节「first $n$ frequencies」一行（第 214 行 → 第 215–216 行）。新增的唯一可执行语句是 `lab = … if n == 7 else …`，只由 $n$ 生成标签字符串；
- [X] 节两行表头（第 333–334 行 → 第 335–336 行）。

没有任何计算被改动。全部 `import` 只有 `math`、`sys`、`time`、`numpy`、`sympy`，脚本不读写文件。处置文件 §3 与正文第 351 行的说明属实。

**复跑。**
- 命令：先把 `library/evidence/route-c-o3-cla-check.py` 复制到 `incremental-scratch/rerun/`（副本 sha256 `b13e7cfd…`，与原件相同），再执行 `python3 -I …/rerun/route-c-o3-cla-check.py > rerun.out.txt 2> rerun.err.txt`（后台运行）。
- 退出码 0，stderr 为空，墙钟 256.2 s，输出 105 行，全文 sha256 `dc6a9a6705f1df4b484dcd47b39df9ef033267e7e3ebc6d5484515b332aed4c7`。
- 前 104 行与库内输出逐字节相同，两者前 104 行的 sha256 同为 `fdc6a21f72e7caa2fc222fe57f2ac0207159aac806d8bc5f1174e8b933386a6e`。只有末行计时不同：复跑为 `[done] 255 s`，库内为 `[done] 244 s`。
- 库内输出与冻结输出相比，只在第 18、29–32、86–87 行（标签行）与第 105 行（计时）不同。改动的标签行中所含数值（$1.857\times10^{-1}$、$1.857\times10^{-1}$、$8.352\times10^{-3}$、$4.372\times10^{-5}$）也逐字未变。冻结输出前 104 行的 sha256 为 `6ef912cb…7bad`，与完整复核报告 §4.1 所记相同。

处置文件第 59 行「只在第 18、29–32、86–87 行……与末行计时上不同」属实。

### 4.2 新标签的内容属实

- **[D] 近 1 族的标题。**
  - **最佳逼近。** 脚本 `best_approx_log23` 取 $b$ 递增时 $|a\log2-b\log3|$（$a$ 为 $b\log_23$ 的最近整数）的逐次极小。所得 $(a,b)$ 为 $(2,1),(3,2),(8,5),(19,12),(65,41),(84,53),(485,306),(1054,665),(24727,15601),(50508,31867)$，正是 $\log_23=[1;1,1,2,2,3,1,5,2,23,\dots]$ 的渐近分数 $\frac21,\frac32,\frac85,\dots$。这是第二类最佳逼近，标为「best approximations」准确（`inc_math.py` (b) 以 30 位精度独立复算，列表相同）。
  - **头两项与七条线重复。** 头两项给出 $\gamma=2^2/3=\frac43$ 与 $3^2/2^3=\frac98$，与实测表重复 ✓。
  - **不含 $\frac{32}{27}$。** 中间分数 $\frac53$（$\gamma=\frac{32}{27}$）给出 $|5\log2-3\log3|=0.1699>0.1178$（$b=2$ 时的极小），不是逐次极小，故不在表中 ✓。
- **[D]「前 $n$ 个频率」。**
  - **构成。** `Oms` 依次是七条实测线，然后是近 1 族列表。因此 $n=7$ 时即七条实测线，$n=10,13,17$ 时为七条线加近 1 族的前 3、6、10 项，其中 $\frac43,\frac98$ 重复 ✓。
  - **重复不影响结果。** 重复频率给出的零除数被脚本的 `> 1e-12` 条件排除，故最小非零二阶除数不受重复影响。这与处置表 O3CR-08 的「不去重重算」理由相符。
- **[X] 表头。**
  - **截断满足 (C)。** 「every truncation satisfies (C)」：所印的 (C) 值都有限，即 $3.16\times10^4,7.91\times10^4,1.58\times10^5,4.75\times10^5,1.9\times10^3,5.7\times10^3,174,14.5$。本人独立复算为 $3.164\times10^4,7.911\times10^4,1.582\times10^5,4.746\times10^5,1901,5703,174.1,14.54$（`inc_math.py` (e)）✓。
  - **无穷族的三条判据。** 「For the INFINITE family: $\sum|C_k|<\infty$ for $p>0$; (C) iff $p>1$; $\sum C_k^2/(\pi-\Omega_k)<\infty$ iff $p>\frac12$」：
    - 由 $w(\pi-2^{-k})=1/\sin(2^{-k-1})\approx2^{k+1}$，$\sum C_kw\asymp\sum2^{(1-p)k}$；
    - 而 $\sum C_k^2/\epsilon_k=A^2\sum2^{(1-2p)k}$。

    三条判据都成立 ✓。
  - **其它标签。** 「the printed (C) is that of the computed truncation」与源码第 347 行相符：`Cw` 对 `spec`（$k=1,\dots,29$）求和 ✓。

### 4.3 观察 8.1、注 8.2 与 §0 第 7 条的数字

对照库内输出（下表第二栏的行号即该文件行号）、冻结输出与完整复核人输出 `full-reviewer-scratch/indep/indep_adversarial.out.txt`：

| 正文中的数字 | 来源与实测 | 判断 |
|---|---|---|
| $p\le1$ 各组的 $\mathfrak C_w$ 在 $1.7\times10^2$ 到 $4.8\times10^5$ 之间 | 库内输出第 89–95、97–103 行：最小 $174$（$p=1$），最大 $4.75\times10^5$（$p=\frac12$、$A=3$） | ✓ |
| $j\le10^6$ 只含 $k\le9$ 的穿越；其中落在 $[10^2,10^6]$ 内的约 6 次 | $\kappa=4.5239$，$j_k=1.131\cdot4^k$：$j_9=2.96\times10^5$，$j_{10}=1.19\times10^6$，$j_3=72$，$j_4=290$，故为 $k=4,\dots,9$；与复核人第 18 行等所列相同 | ✓ |
| $p=\frac34$、$A=3$：最后一段仍增长 $0.35$ 与 $0.43$（$12.3\to12.6$，$10.2\to10.7$） | 第 94 行 $12.29\to12.64$；第 102 行 $10.22\to10.65$ | ✓ |
| $p=1$、$A=3$：逐十倍的增量为 $122,137,78$ 与 $169,175,52$；部分和 $368$／$444$；相对包络 $5.3$／$5.2$ | 第 95 行 $30.58,152.3,289.2,367.6$，差为 $121.7,136.9,78.4$；第 103 行 $47.94,217,391.8,443.8$，差为 $169.1,174.8,52.0$；末值 $5.34$、$5.17$ | ✓ |
| $p=\frac12$ 的全部数字；$p=\frac34$、$A=1$；$p=\frac32$ | 第 89–93、96–101、104 行（未改动，完整复核报告 §4.2 已核） | ✓ |
| §0 第 7 条：$A=3$ 时达 $10^{69}$ 以上；$p=\frac34$「放大的增速下降（$A=1$ 时稳定）」 | $3.46\times10^{74}$、$3.47\times10^{69}$；$A=1$ 时末三点为 $3.53,3.50,3.51$ 与 $-0.50,-0.42,-0.38$，$A=3$ 时仍增长 | ✓，不再写「停止增长」 |
| 复核人单线对照：$\epsilon=0.003$、$C=0.25$、$\lambda=0.3$，跃升约 $33$，部分和达 $10^{26}$，此后回到 $j^{-3/4}$ 律 | 复核人输出第 4–5 行：$E$ 由约 $-0.7$（$3\times10^4$）跃至 $33.23$（$2\times10^5$），此后为 $32.88$、$32.89$（$r=1$：$33.65,33.34,33.28$）；$\sum_{j\le10^6}u_j^2=5.78\times10^{25}$、$1.32\times10^{26}$；$j_*=1.257\times10^5$，$\mathfrak C_w=166.7$ | ✓ |
| 7 线截断：最后一次穿越 $1.85\times10^4$ 之后平稳 | 复核人输出第 57–60 行：$K=7$，$j_7=1.85\times10^4$；$E$ 在 $3\times10^4$ 之后为 $5.62,5.55,5.51,5.50$ 与 $9.80,9.70,9.68,9.65$ | ✓ |
| 跳变集中在 $j_k$ 附近，量级与 $2C_k^2/\epsilon_k$ 同阶；$p=\frac12$ 时跳变不衰减 | 复核人：穿越窗口与相邻窗口的 $\lvert\Delta E\rvert$ 之比为 8 至 61 倍；$A=1$ 时平均 $1.56\sim2.08$（预言为 $2$），$A=3$ 时 $11.8\sim13.5$（预言为 $18$）；$A=3$、种子 11 的跳变为 $+9.50,+10.13,+12.33,+14.01,+13.41,+13.46$ | ✓ |

**读法与各处的一致性。** 读法已不再把所算截断说成「(C) 不成立」「定理不适用」「非 $\ell^2$」。严格部分与 `NUM` 部分在 §0 第 7 条、观察 8.1 与 §9 [X] 行中都分开写出。以下各处对同一读法的表述相互一致：
- §0 第 7 条（第 25 行）；
- Q-CONTROL（第 96 行）；
- §9 [X] 行（第 360 行）；
- §10 证据强度（第 368 行）；
- Z1 拟登记文本（第 376 行）；
- 台账的 `numerical_conjecture`、`z1_followups` 与 `resolved_scope` 中的数值句。

唯一的不精确是 Q-CONTROL 把 [X] 组整体描述为「无穷族不满足 (C) 的……截断」，而 [X] 组还含 $p=\frac32$（O3CI-06）。

### 4.4 处置文件

- **§1 对完整复核报告的转述：忠实。** 逐项对照如下：
  - 被审对象与行数；
  - 工作区与草稿区；
  - 「464 条全部一致，只多出本次记录 7 个文件」；
  - zip 的 2469 个成员；
  - 原报告的 sha256 与行数；
  - 操作情况（报告 §0、§4.6）；
  - 结论与计数；
  - 手推清单（与报告 §0 的「复核方式」第 1 项逐条相同）；
  - 核心主张与依赖次序；
  - (11) 的 60 位核对：报告为相对残差 $1.9\times10^{-65}$，处置文件写作「残差 $10^{-65}$」，属量级概括；
  - 引用与承重：23 条摘录，91-SOURCES 第 190、203、210 行，04-ROUTE-C 第 18–26、113–125 行；
  - 复跑（256.6 s）；
  - 独立核验的范围与数值；
  - 认可范围。

  以上都与报告 §0、§1、§2、§4、§6 相符。
- **§2 逐条处置：与正文的实际改动一致，「正文位置」准确**（§2.3 第 1–28 块）。例外是 O3CR-01 第 (7) 项「未证断点的 (C) 一项同步」：§0 未证断点、§10 断点与「尚未解决的最小断点」中的 (C) 一项都与冻结稿相同，没有对应的改动（O3CI-04）。
- **§2 末段与 §3 的自述。**
  - **属实的部分。**
    - 新增数学内容三处，前两处承重、第三处不承重；O3CR-02、O3CR-07 只更正量词与括注。
    - 34 处替换、28 处改动、93 行，正文 sha256 与 382 行。
    - 脚本与输出的 sha256 与差异行号，复跑 244 s。
    - 「复核人的独立脚本与输出未存入 Library」（快照中确无 `indep_*`）。
  - **不属实的一处。** 「不改……全部陈述标题」与观察 8.1 标题的改动不符（O3CI-01）。
  - **措辞的严格性。** 第 47 行「这一句只用到……」在严格意义上还需 $L$、$G'$、$\bar N$ 的有限性，但这些由同一有限频率集构成，不构成缺口（§3.1(a)）。
- **§5 推荐提示词。**
  - **记录 ID。** 提示词中出现的 16 个索引 ID 在 audit_twenty_seven 索引中都存在且各只出现一次：C-ARCH-JACOBI、S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、CCM24-T1-S4、A-JACOBI-RESONANCE、A-CLOSURE-DEFECT、A-RESONANCE-FREQ-ARITH、A-FREQ-IS-GUDERMANN、A-RESONANCE-SPECTRUM、UNVER-RESONANCE-LAST-STEP、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK、A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION，以及「范围」一句中的 UNVER-C-PROLATE-REALIZATION（`inc_prompt.py`）。
  - **CLASSIC 名。** CLASSIC-JacobiDeficiency、CLASSIC-BakerLinearForms、CLASSIC-KroneckerWeyl 在 91-SOURCES 中各有且只有一个条目行，即第 190、203、210 行。CLASSIC-JacobiDeficiency 另在第 221 行的叙述中被提及一次，那不是条目。
  - **其余记号。** O-B、O-D 是替代路线库 §7 的路线名，O3-COUNTABLE-LINE-AVERAGING 是本地名。
  - **对现状的转述：与各已审文件一致**，只有两处例外：
    - 「谱线有限时 $\tau=0$」漏「且 $\eta=0$」（O3CI-02）；
    - 「边界辛型与 U(2)／U(1)² 参数化（定理 D2）」中的辛型出自 O3B 命题 D1（O3CI-08）。

    逐项核对如下。
    - **O3B 注 5.2（O3B 第 217 行）。** 原文是「(ii)–(iv) 在标架图卡下对一切极限圆链成立……标架图卡依赖标架的选取（彼此相差 $GL(2,\mathbb R)$），不带渐近意义；Levinson 图卡把它规范到相差 $SO(2)$（命题 D3）」，标架为 $P(0)$、$Q(0)$。提示词的转述与此一致 ✓。
    - **O3B 定理 C（O3B 第 13–14 行）。** 条件是 (L)，即 $\eta=0$ 的有限谱线类；结论 $u_j=j^{-3/4}(\mathcal A\cos\Theta_j+\mathcal B\sin\Theta_j)+o(j^{-3/4})$ ✓。
    - **(M3)。** O3B 第 378 行为「规范的正规形相位」✓。
    - **定理 B‴。** 「满足 (C)（$\pi$ 线权为 1）……$C_\pi$ 是 $a$ 本身的 Bohr 系数，临界情形除外」✓。
    - **观察 8.1 的前渐近读法** ✓（缺 $p\le1$ 的限定，见 O3CI-06）。
    - **本次记录用户提示词。** `user_prompt_archive_record.txt` 与上一轮处置 `route-c/reviews/route-c-o3-fpt-review-disposition.md` §5 的提示词逐字节相同（`inc_prev_prompt.py`）✓。
  - **数学提示：准确，没有越界断言。**
    - **尾部部分和的量级。** $T_j(\omega):=\sum_{l\ge j}e^{i\omega l}/l$ 的量级为 $\min\{1/(j|e^{i\omega}-1|),\,1+\log^+(1/(j|e^{i\omega}-1|))\}$。
      - 上界来自两点：Abel 求和给出 $|T_j|\le2/(j|e^{i\omega}-1|)$；在 $L\approx1/|\omega|$ 处截断，给出 $\log(L/j)+O(1)$。
      - 下界来自两点：$j|\omega|\ll1$ 时，$T_j\approx-\log(1-e^{i\omega})-\log j-\gamma_E$，模约为 $\log(1/(j|\omega|))$；$j|\omega|\gg1$ 时，首项为 $e^{i\omega j}/(j(1-e^{i\omega}))$。
      - 数值（`inc_math.py` (f)，$\omega\in[10^{-4},3]$，$j\in[1,10^5]$）：$|T_j|$ 与该量之比在 $[0.69,1.39]$ 内，「约为」准确 ✓。
    - **对数权型条件。** 只写作「预期，例如 $\sum_\omega\|e^\omega\|\log^2(2+1/|e^{i\omega}-1|)<\infty$，须准确推出或否定」✓。这个预期本身合理：$\sum_j\frac1j\min\{\cdots\}\asymp\frac12\log^2(1/|\omega|)$。
    - **驻相穿越。** 特征标架中非对角元的相位为 $e^{i\omega j\pm2i\Theta_j}$，$\Theta_j\approx c\sqrt j$。驻相点满足 $\omega=\mp c/\sqrt j$，即 $j\asymp1/\omega^2$ ✓，与注 8.2 的 $j_*=\kappa/(4\epsilon^2)$ 机制相同。
    - **$\Omega_{4/3}=\Omega_3-\Omega_2$。** 这是 A-RESONANCE-FREQ-ARITH concl (a) 所列的恒等式。本人以 $\arctan\frac43-\arctan\frac17=\frac\pi4$ 精确核对，40 位数值差为 $0$；它与 $\Omega_2+\Omega_3=\pi$ 一起在三线、二线组合中给出零频 ✓。
    - **经标架图卡归结到 $z=0$ 的两个实解。** 只写作「先核对」与「可望……须在下一项研究核实」✓。
    - **「RH 远弱于 audit_two 的倒数权」「对近 1 族可能只需温和的振幅衰减」。** 都以「若如预期」「这是预期，须准确推出或否定」限定 ✓。
  - **约束段。** 「完成一个子命题及独立复核后停止……结束时直接在聊天发送下一项研究提示词」整段，以及「方法要求」段，与 `user_prompt_archive_record.txt` 逐字相同，只在末句多出「，并以定时任务的形式发送和执行下一项研究的提示词」。这与 `user_message_archive_record_second.txt`（「你需要在每轮结束后，以定时任务的形式发送和执行下一项研究的提示词」）一致 ✓。
- **§6 本次记录约束。**
  - **可以核实的部分，都属实。**
    - 启动提示词与上一轮推荐提示词逐字相同。
    - 用户另发消息的引文与 `user_message_archive_record_second.txt` 逐字相同，含原文的「接下里」。
    - 引号内的约束「本地保存，暂不提交；……不提交、不推送、不创建 PR」与用户提示词相符。
    - 文件只写 Library：快照的改动与新增都在 Library 内，`git-status.txt` 只列 Library 下的文件。
    - `git-head.txt` 仍为 `da86ba1b…`，与完整复核时相同，即本次记录至快照时没有新提交。
    - 状态（audit_twenty_seven OPEN、O3 与 O4 `partially_proved`）与台账一致。
    - 第 2 位代理（本复核人）使用专属只读副本、只做一次任务。
  - **本人无法核实的部分。** 聊天记录本身、会话中出现的停止钩子提示及其处理、第 1 位代理的工作区与草稿区的实际情况（只能依据其报告自述）、轮末是否在聊天中发送并以定时任务投递提示词（尚未发生）。

### 4.5 台账与 README

| 位置 | 核对内容 | 判断 |
|---|---|---|
| `tasks[O3].resolved_scope` 新段、`completed_subclaims[O3-CLA].scope` | 与 `scope.txt` 逐字相同；以下各项与正文一致：(C) 的准确形式（含 $w(\pi)=1$）；$C_\pi$ 为 Bohr 系数；「谱线有无穷多条且 $\eta=0$ 时为 $-\frac34+\tau$（谱线有限且 $\eta=0$ 时可取 $\tau=0$）」；机制；推论 6.1、6.2、7.1；数值句的前渐近读法（截断满足 (C)，只含 $k\le9$ 的穿越，不表示非 $\ell^2$，无穷族不能判定） | ✓ |
| `remaining_gap` | Levinson 图卡与标架图卡的区分：「O3B 注 5.2 的标架图卡对一切极限圆链成立，不在缺口内」；$\tau$ 只在谱线有无穷多条时；观察 8.1 只是前渐近 `NUM` | ✓ |
| `next_action`、`local_research.next_task_reason` | 与处置 §5 一致；RH 的对数权写作预期 | ✓ |
| `full_audit_result` | 与完整复核报告和处置文件一致 | ✓ |
| `completed_subclaims[O3-CLA]` 的 `status`、`numerical_conjecture` | `status: reviewed`；`numerical_conjecture` 带「for $p\le1$」限定与复核人对照 | ✓ |
| `completed_subclaims[O3-CLA].decides` | 「the deficiency dichotomy holds for countably many lines under (C) alone」：「alone」略去了其余假设，应指「(C) 是唯一的分离条件」 | 措辞，O3CI-07 |
| `completed_subclaims[O3-CLA].conditional_input` | 括注「input: condition (C) and O3U (H3′)(H4′)」只适用于定理 B‴、引理 5.1–5.3 与推论 6.1、6.2，不适用于抽象的定理 A‴ 与引理 3.2、3.3 | 措辞，O3CI-07 |
| `z1_followups` 新增三条 | 第一条的 (C) 写作「$\sum\lvert C_k\rvert/\cos(\Omega_k/2)<\infty$」，缺「$\pi$ 线权为 1」；第三条的 Z1 文本与正文第 376 行逐字相同 | 第一条见 O3CI-03 |
| `full_scope_coverage.decision` 新段 | 内容与正文一致，含 Levinson 与标架的区分；(C) 同样缺 $w(\pi)=1$ | O3CI-03 |
| `original_goals[2].local_resolution_note` 新段与 (i) 句 | 内容与正文一致；(C) 缺 $w(\pi)=1$ | O3CI-03 |
| `local_research` | `current_subclaim`、`full_review: PASS`、`current_subclaim_status: reviewed`、`current_task_status: partially_proved`、`round_started_by`、`next_round_decided_by` 均准确；`incremental_review: not_yet_run` | 回填项，O3CI-09 |
| `history[84]` | 与 `full_audit_result` 一致；(C) 缺 $w(\pi)=1$ | 只追加，不改；O3CI-03 |
| `README.md`、`route-c/proofs/README.md` 新首段 | 链接有效；(C) 的准确形式（含 $w(\pi)=1$）；Bohr 系数；「谱线有限且 $\eta=0$ 时可取 $\tau=0$」；前渐近读法；「带渐近意义的边界数据（Levinson 图卡）」；状态 O3 `partially_proved`、子命题 PASS、audit_twenty_seven OPEN；没有越界陈述 | ✓（「待复核」为申报的占位） |

关于 (C) 的简写：若有 $\Omega_k=\pi$ 的线，$1/\cos(\pi/2)$ 无定义。按字面读，「满足 $\sum|C_k|/\cos(\Omega_k/2)<\infty$」就排除了 $\pi$ 线，与紧随其后的 $k_\infty=1-C_\pi^2/(2\pi\lambda^2)$ 和推论 7.1(b) 的极限点侧相矛盾。正文第 18、184 行、`scope`、README 与处置 §5 提示词（第 102 行带「$\pi$ 线权为 1」）都写对了。见 O3CI-03。

### 4.6 未完成之处

**申报的占位**（本次复核后回填，不算发现）：
- 处置第 3 行「待复核」，处置 §4 第 70 行「回填于此」；
- 两份 README 新首段的「待复核」；
- 正文第 3 行的「结果见 §11」。

预增量校验的 `pending_markers_left: 4` 恰是前两项中的四处。

**申报之外、同样须回填的项**（对照 `update_progress.py` 的 `after_incremental_review` 分支与 `validate.py` 的 `final` 检查）：
- **正文 §11。** 第 382 行目前只有完整复核与处置的摘要，还没有增量复核的一句。正文第 3 行写「结果见 §11」。`validate.py` 的 `MARKERS` 不含「结果见」一类字样，正文中也没有「待复核」等标记，所以 `final` 阶段的机械校验发现不了 §11 漏回填，须人工核对。
- **台账。**
  - `local_research.incremental_review` 当前为 `not_yet_run`；
  - `tasks[O3].incremental_audit_result` 当前仍是 O3F 的结果，预增量校验的 `o3_task_incremental_result_is_this_round: false` 已如实记录；
  - `completed_subclaims[O3-CLA]` 缺 `incremental_audit_file` 与 `incremental_audit_result`；
  - `tasks[O3].audit_files` 与 `original_goals[2].audit_files` 缺增量复核报告；
  - `evidence_files` 缺 `route-c-o3-cla-final-validation.json`（该文件尚不存在）；
  - `history` 待追加增量复核一条。

  这些都在 `update_progress.py` 的 `after_incremental_review` 分支中实现，并由 `validate.py` 的 `final` 检查覆盖。

见 O3CI-09。除此之外，本人没有发现其它未完成之处。

### 4.7 复核人文件清单

以下文件均在 `/home/user/work/o3f-review/incremental-scratch/` 下。每个输出都由表中同哈希的脚本以 `python3 -I` 生成。本人脚本只用标准库与 numpy、mpmath、sympy，不导入、也不复制作者脚本或完整复核人脚本的任何代码。

| 文件 | 用途 | sha256 |
|---|---|---|
| `scripts/inc_scope.py` | 快照与轮前清单比对、README 后缀、解码轮前元数据 | `9241886137bf606e7b6db6f5e14e277399782f17d3ed0930de60bf1546aa0d1e` |
| `out/inc_scope.out.txt` | 其输出 | `c6cdf9ecd58a13310afeccd05a5e70fd281921b46a40fd37d490d6f9afd620a4` |
| `out/prior.README.md`、`out/prior.proofs_README.md`、`out/prior.route-c-progress.json` | 解码出的轮前元数据 | `eee55a84…a4ff`、`4aabe672…79fa`、`64f87248…b89a`（与 prior-metadata 所记相同） |
| `out/prefix.README.md`、`out/prefix.proofs_README.md` | 两份 README 的新首段（前置部分） | `7d23ac812fbf216ab5bea8c67a23989585e7bfa6dcfad99055e03b498ee9730a`、`e9101c07047dfd49a26fbd98012b614a9ee730168b7ffb4e7cd8e5166fa19717` |
| `scripts/inc_ledger.py` | 台账结构化比较 | `d36ab9b1c163b79b2f154e6a3280a13fb063f3acf149cf1e99a4d1668a9d4dca` |
| `out/ledger_prior_vs_before.txt` | 轮前元数据与 before-full-review-update 副本比较（0 处差异） | `15ae87a18d50bc0b418d1461d19f87c55b6393a4b3612dca887c1884401565d1` |
| `out/ledger_prior_vs_new.txt`、`out/ledger_before_vs_new.txt` | 轮前与当前台账比较（21 处差异；两份内容相同） | `d4d0d6ae4b161dfbb9746ee1cc2b65449829dbfe23c51e649f54de5afa288e58` |
| `scripts/inc_ledger_text.py` | 改写字段的字符级差异 | `a919758c9ea815aa16e6f09f08f0091d97a1706f97fd49d526c7bfcd892ed8dc` |
| `out/ledger_text.txt` | 其输出 | `3e8b42317d6f26634ce373f0a286d33d26b03350ca08ccc0d4ff38d3cf617516` |
| `scripts/inc_pairs.py` | 替换表在内存中复算 | `29f5ac3ccb59d418570639e12e1eccda20d50e9b6ade30845bd5052d10b0223f` |
| `out/inc_pairs.out.txt` | 其输出 | `45adf9b0c6fed1b380130bd3f37e133fc88744289238e27aad2bd212ccf1724d` |
| `scripts/inc_diff.py` | 行级、字符级差异 | `d1bcfd93d408adc13116ae15fde52feb6c00934436207b6023302d7a690a5b67` |
| `out/inc_diff.out.txt`、`out/inc_diff_full.out.txt` | 其输出（块列表；带字符级片段） | `d0c5375bca34fa121db563553b580d804f85ed428f1ea215fe3d68ed0ff1583b`、`d566affcc662e85fa8cbc974e55d0681d76bf2f3af550875a0bed2505e4154dd` |
| `scripts/inc_struct.py` | 式号、显示公式、陈述标题、节标题 | `a6455261f8a5608ca72fe0214cff78884164d6ed49df59a37809c54063dc6fde` |
| `out/inc_struct.out.txt` | 其输出 | `314653dc6e703d4a08d2b32c3b867fc359e4a5607b79d2797dd35650043e51e0` |
| `scripts/inc_math.py` | 数值抽查 (a)–(f)（§3） | `4061ece5349e281452b948566f9e950b3443be352d52d8f4fe9dbee28af80f5f` |
| `out/inc_math.out.txt` | 其输出 | `5dc1fa8d26e22e1e219b3aad20ba01424603a7fb3153080c7dd66d9af3468b06` |
| `scripts/inc_zip.py` | zip 与 `input-corpus/` 逐成员比较 | `f13862efcdd6eacdd46f08782c993ea1c1e6f5306cbe756871da15f0abf8874f` |
| `out/inc_zip.out.txt` | 其输出 | `b0840ee728e74d989d8c78f8027b1b036d95f0d8748e08e366700ce864055398` |
| `scripts/inc_excerpts.py` | 23 条摘录与索引比对 | `f75fab18524c19117ca4cf2184e1c45230ca1b2bb09fd3a44f77dcbb5d0214bd` |
| `out/inc_excerpts.out.txt` | 其输出 | `eecbb7a4b3d060a3e214e389f510a30872e7d85186eedf1969fda2acb5898539` |
| `scripts/inc_prompt.py` | §5 提示词的 ID 与 CLASSIC 名检索、约束段比较 | `15015e8e06cd2f78eed5ed0fe0e904c16b97a2218e4414b038be6c5f1971b66a` |
| `out/inc_prompt.out.txt` | 其输出 | `a01068ca5f385dde0c22c35175d5698936c0923f1adb7814f36a05f3b22c623c` |
| `scripts/inc_prev_prompt.py` | 本次记录用户提示词与上一轮推荐提示词比较 | `6fd05ed7d81e7244b525cd1d885bae38eb5f31bdc38cbe4bc8f0339ca12fef42` |
| `out/inc_prev_prompt.out.txt` | 其输出 | `1700ac5b9b8a495108166deeaa0bf49990cc217fbd4977e59f508619ef0e3c2d` |
| `scripts/inc_misc.py` | 台账字段与脚本输入、链接、占位标记、(C) 简写位置、回填状态 | `f00b975791342d780dc258afaa485d5e69c58cab3d83a82c4c5b95999c66549f` |
| `out/inc_misc.out.txt` | 其输出 | `cd70ce1e066732e6cfe7fb5b06ca08810d04efc3d2aacd07e7ada1e34f6d457f` |
| `scripts/inc_tablecheck.py` | 本报告表格中数学式内的竖线检查（报告整洁性） | `1d957a697e8f399b84df975921e69567c61c87ae23c926d7c99b59117952fbae` |
| `out/inc_tablecheck.out.txt` | 其输出（0 处） | `915207aadd246b1fb80e1abc914e64ae29725a15024e198539f2714e3ef92403` |
| `rerun/route-c-o3-cla-check.py` | 作者脚本副本（与原件同哈希） | `b13e7cfd84123c7e13ac29609293ffdd388b8fb0d2e20fbba8f059337b474ab7` |
| `rerun/rerun.out.txt` | 复跑输出（105 行，前 104 行与库内输出相同） | `dc6a9a6705f1df4b484dcd47b39df9ef033267e7e3ebc6d5484515b332aed4c7` |
| `rerun/rerun.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rerun/rerun.time.txt` | 退出码与墙钟（`exit=0 wall=256.2 s`） | `3f8feef358e7d815aaeb9613206cff5eaee067103a02231ecf84f57fd9fd7107` |

本报告自身的 sha256 见交付说明。

**复核人声明。**
- 本复核只在 `/home/user/work/o3f-review/incremental-scratch/` 中写入文件，未修改 `/home/user/RH` 或只读工作区中的任何文件。
- 未运行 session_open.py、`apply_pairs.py`、`update_progress.py`、`validate.py` 与语料中的脚本。
- 未做任何 git 操作，未联网。
- 本报告只引用直读过的语料、Library 文件、完整复核人草稿区副本与本人的计算。
- 结论只针对 §0 所列哈希的处置后文件。

## §5 逐条发现与结论

分级口径与完整复核相同：
- **BLOCKER**：结论不成立，或证明有不可修补的缺口；
- **MAJOR**：证明缺少实质步骤，或承重输入不当，但可修补；
- **MINOR**：数学、量词、引用、状态、数字与文字不一致，但不影响结论；
- **可选**：建议；
- **信息**：提示，不要求修改。

### O3CI-01（MINOR）处置文件关于「全部陈述标题不变」的自述与正文不符

- **位置。**
  - 处置第 46 行：「处置不改任何已有定理、引理、推论的结论，不改式号 (1)–(15)、24 个显示公式与全部陈述标题」。
  - 正文第 332 行（冻结稿第 331 行）：观察 8.1 的陈述标题。
  - 正文第 15 行（冻结稿第 15 行）与第 94 行（冻结稿第 93 行）：两个粗体小标题。
- **问题。**
  - 观察 8.1 的标题由「（`NUM`，不承重；§9 [X]）」改为「（`NUM`，不承重，前渐近；§9 [X]）」。
  - §0 第 3 条的小标题由「一阶导数结构（引理 5.2，精确恒等式）」改为「一阶导数结构（引理 5.2）」。
  - §2 表后段的小标题由「机制不同的适用路线」改为「机制不同的路线」。

  三处在处置表中都没有逐字申报，而第 46 行明言全部陈述标题不变。预增量校验也没有检查标题。
- **为何是问题。** 式号、显示公式与陈述标题这组「不变量」是增量复核与日后核对的依据，自述与实际不符。三处改动本身正确，分属 O3CR-01、O3CR-02、O3CR-03 的范围，不涉及数学。
- **建议的最小修改。** 第 46 行改为：「……不改式号 (1)–(15) 与 24 个显示公式；陈述标题中只有观察 8.1 加注「前渐近」（O3CR-01），另有 §0 第 3 条与 §2 表后段的粗体小标题随 O3CR-02、O3CR-03 改写」。正文不需改。

### O3CI-02（MINOR）§5 提示词现状一行，谱线有限时漏写「且 $\eta=0$」

- **位置。** 处置第 104 行（提示词「现状」中定理 B‴ 一条的子项）：「代价：谱线有无穷多条且 η=0 时只得 O(j^{−3/4+τ})；谱线有限时 τ=0。」
- **问题。** 谱线有限而 $\eta>0$ 时，定理 B‴(i) 与 O3U 定理 B′(i) 的界都仍是 $K_\tau j^{-3/4+c_*\eta+\tau}$，$\tau$ 并不消失（§3.1）。正文第 19、194、301 行、台账 `scope` 与 `resolved_scope`、两份 README 都写作「谱线有限且 $\eta=0$ 时」。
- **为何是问题。** 提示词将以定时任务原样执行，「现状」是下一项研究的出发点，其量词不应宽于正文。下一项研究候选 (c∞) 本就限于 $\eta=0$，所以实际影响很小。
- **建议的最小修改。** 改为「谱线有限且 η=0 时 τ=0」。

### O3CI-03（MINOR）台账四处把 (C) 简写为「$\sum\lvert C_k\rvert/\cos(\Omega_k/2)<\infty$」，缺「$\pi$ 线权为 1」

- **位置。** 以下文字分别来自 `update_progress.py` 的 `NEW_SEG`、`Z1_NEW[0]`、`ADD` 与 history 模板：
  - `original_goals[2].local_resolution_note` 的新段；
  - `tasks[O3].z1_followups[14]`，即推论 7.1 的 Z1 拟登记文本，(S^∞) 的定义写作「线表满足 (C) Σ|C_k|/cos(Ω_k/2)<∞」；
  - `tasks[O3].full_scope_coverage.decision` 的新段；
  - `history[84].description`。
- **问题。** $\Omega_k=\pi$ 时 $1/\cos(\pi/2)$ 无定义，正文的权规定为 $w(\pi):=1$（第 18、184 行）。按字面读，这四处的 (C) 排除了 $\pi$ 线，于是 $C_\pi\equiv0$：
  - 同句中的「$k_\infty=1-C_\pi^2/(2\pi\lambda^2)$」成为空话；
  - 若照 z1_followups 的文本登记 $(\mathrm S^\infty)$ 与 $(\mathrm S^{\infty,\rm w})$，推论 7.1(b) 的极限点侧也会被定义成空集。

  正文、`scope`、`resolved_scope`、两份 README 与处置 §5 提示词（第 102 行带「π 线权为 1」）都写对了。
- **为何是问题。** 数学条件的陈述与正文不一致。其中一处是拟登记为 UNVER 的定义文本。
- **建议的最小修改。**
  - 前三处在「Σ|C_k|/cos(Ω_k/2)<∞」后补「（π 线权为 1）」，或改写为「Σ_k|C_k|w(Ω_k)<∞，w(π)=1」。在 `update_progress.py` 中改相应常量即可。
  - `history[84]` 按只追加规则不改，在增量复核的新 history 条目中记一句更正，同 O3FI-01 的先例。

### O3CI-04（可选）处置表 O3CR-01 第 (7) 项中的「未证断点的 (C) 一项同步」没有对应改动

- **位置。** 处置第 35 行，第 (7) 项。
- **问题。** 以下三处都与冻结稿相同：
  - §0 未证断点中的「(C) 不成立……时的二择一」（第 29 行）；
  - §10 断点中的「(C) 不成立的配置」（第 367 行）；
  - 最小断点 (3)（第 375 行）。

  实际改动的是 §10「障碍类型及证据强度」一行（第 368 行），已由同项前半句申报。
- **建议。** 删去「未证断点的 (C) 一项同步」，或改为「未证断点中的 (C) 一项无需改动」。

### O3CI-05（可选）§1.4 O3U 行对 O3U (13) 的位置括注不准

- **位置。** 第 58 行：「定理 A″ 证明第 1、4–6 步（含 (12)(13)）」。
- **问题。** O3U (13) 是引理 5.1（锥）的系统（O3U 第 239–243 行），不在定理 A″(i) 证明的第 4–6 步内。正文在定理 A‴(ii) 的证明（第 171 行）中使用它。同一行另列了「引理 5.1（锥）」，所以不至于误导。
- **建议。** 改为「定理 A″ 证明第 1、4–6 步（含 (12)）……引理 5.1（锥，含 (13)）」。

### O3CI-06（可选）对 [X] 组的描述没有包含 $p=\frac32$ 的组内对照

- **位置。**
  - 第 96 行（Q-CONTROL）：「前渐近对照为 [X] 组：无穷族不满足 (C) 的近 π lacunary 族的 29 线截断（截断满足 (C)）」。
  - 同类简写：`README.md` 新首段的「近 π lacunary 族的 29 线截断（截断满足 (C)，无穷族不满足）」，以及处置第 106 行的「近 π lacunary 族的无穷族不满足 (C)」。
- **问题。** [X] 组含 $p=\frac12,\frac34,1,\frac32$（第 360 行）。其中 $p=\frac32$ 的无穷族满足 (C)（第 336 行），是组内对照。「无穷族不满足 (C)」只对 $p\le1$ 成立；观察 8.1 开头（第 332 行）与台账 `numerical_conjecture` 都写了「$p\le1$」。
- **建议。** 第 96 行补「（$p\le1$；$p=\frac32$ 为组内对照）」，README 与提示词补「$p\le1$ 时」。

### O3CI-07（可选）台账 `completed_subclaims[O3-COUNTABLE-LINE-AVERAGING]` 中两处措辞

- **位置。** `decides` 与 `conditional_input`，文字来自 `update_progress.py` 的 `sub` 字典。
- **问题。**
  - `decides` 写「the deficiency dichotomy holds for countably many lines under (C) alone」。「alone」略去了 O3U (H3′)(H4′)、椭圆侧的 $c_*\eta<\frac14$ 与临界情形的除外；正文 §0 第 4 条的准确说法是「所需的分离条件只有 (C)」。
  - `conditional_input` 的括注「(input: condition (C) and O3U (H3′)(H4′) on the given sequence)」挂在「Theorems A‴, B‴, Lemmas 3.2, 3.3, 5.1–5.3 and Corollaries 6.1, 6.2」整组之后。但抽象定理 A‴ 的输入是 (D1)–(D3⁺)、(A4)–(A6)，引理 3.2、3.3 是关于类 $\mathcal A^\mu_k$ 的演算，都不以 (C) 为输入。
- **建议。**
  - `decides` 改为「… holds for countably many lines with (C) as the only separation condition (critical case excluded) …」。
  - `conditional_input` 的括注改为只挂在 B‴、引理 5.1–5.3、推论 6.1、6.2 上。

### O3CI-08（可选）提示词把「边界辛型」归于 O3B 定理 D2

- **位置。** 处置第 100 行：「O3B：……、边界辛型与 U(2)／U(1)² 参数化（定理 D2）」。
- **问题。** O3B 中边界值与边界辛型是命题 D1（O3B 第 19 行），自伴延拓的 $U(2)$ 参数化与 $\Gamma$ 交换时的 $U(1)^2$ 是定理 D2（O3B 第 21 行）。
- **建议。** 改为「边界值与边界辛型（命题 D1）、U(2)／U(1)² 参数化（定理 D2）」。

### O3CI-09（信息）申报之外的回填项，以及机械校验的一个盲点

- **申报之外的回填项。** 除申报的四处标记与正文状态行外，下列各项也须在本次复核后回填，详见 §4.6：
  - 正文 §11 要补增量复核一句，现在只有完整复核与处置的摘要；
  - 台账 `local_research.incremental_review` 当前为 `not_yet_run`；
  - `tasks[O3].incremental_audit_result` 仍是 O3F 的结果；
  - `completed_subclaims[O3-CLA]` 缺 `incremental_audit_file` 与 `incremental_audit_result`；
  - 任务与原目标的 `audit_files` 缺增量复核报告；
  - `evidence_files` 缺 final-validation；
  - `history` 待追加一条。

  台账各项都在 `update_progress.py` 的 `after_incremental_review` 分支中实现，并由 `validate.py` 的 `final` 检查覆盖。
- **机械校验的盲点。** `validate.py` 的 `MARKERS`（待核、待做、待复核、尚未完成、进行中、回填于此、not_yet_run）不含正文第 3 行的「结果见 §11」，正文 §11 中也没有任何占位标记。因此 `final` 阶段的机械校验发现不了正文 §11 漏写增量复核结果。
- **建议。** 回填时人工核对正文第 3 行与 §11。或在 `final` 检查中断言正文 §11 含「增量复核」与本报告的 sha256。不强制。

### 结论

- **数学部分无误。** 处置新增的三处数学内容都由本人独立重推成立，并有不与作者、完整复核人共享代码的数值抽查支持：
  - 定理 B‴(i) 的 $\tau=0$ 补述及其证明一句；
  - §5.1 的 Bohr 系数补述，含关于 O2 注 4.2′ 的说明；
  - audit_two 行的和频括注。

  改写过的注 6.3 括注与 §0 量词也正确。没有削弱任何已证结论，没有加入未证断言。式号 (1)–(15) 与 24 个显示公式不变。
- **证据。** 证据脚本只改了标签。复跑除计时外逐字节一致，库内输出与冻结输出只在申报的标签行与计时行不同。
- **转述、状态与数字。** 观察 8.1 与注 8.2 的数字全部核对无误，读法已改为前渐近读法；转述、状态与承重准确。
- **处置文件、提示词、台账与 README。** 基本准确。九条发现都是自述、量词、引用位置与台账措辞层面的文字问题：
  - 三条 MINOR：标题不变的自述、提示词的 $\eta$ 量词、台账 (C) 简写缺 $w(\pi)=1$；
  - 五条可选；
  - 一条信息。

**是否需要再做增量复核：不需要。** 九条发现都只涉及处置文件、台账（与生成它的 `update_progress.py` 常量）、README 首段、正文的一句 Q-CONTROL 与一处输入表括注的措辞，不改任何定理、引理、推论、证明、式号、显示公式或证据输出。处置人改写后，以逐行差异即可核对。建议回填后按惯例运行 `validate.py final`，并人工核对正文 §11 与状态行（O3CI-09）。
