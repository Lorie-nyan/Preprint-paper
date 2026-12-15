# Route C O3S（模图截断向量）文字处置的最终独立增量复核报告

## §0 被审对象、哈希、方式与操作边界

**被审对象。** 本地子命题 O3-SEMILOCAL-TRUNCATION-OBSTRUCTION（O3S；Route C 计划 O3 的候选 (M1)，$\mathcal P=\{2\}$、$\sigma=\frac12$）在完整独立对抗复核（PASS，BLOCKER 0／MAJOR 0／MINOR 6＋可选 1，编号 O3SR-01…O3SR-07）之后所作的文字处置。本报告只复核处置，不修改任何被审文件，不开展新研究。下文「第 N 行」若无说明均指处置后正文的行号，「冻结稿第 N 行」指冻结稿行号。

**哈希（本人以 `sha256sum` 与自写脚本实测，均与任务所给一致）。**

| 文件（`library/` 下） | sha256 | 说明 |
|---|---|---|
| `route-c/proofs/route-c-o3-semilocal-truncation-vector.md` | `fb4e1172243d8638787565bd79de3dc279c61c1f8fa996d7c00fa278471289a5` | 处置后正文（73 441 字节，404 个换行） |
| `route-c/evidence/route-c-o3-stv-audited-draft.md` | `e7b807c0ad2d3427daaedf4beb59f6e4403bc4897cf76872d8b0de1ad4a3fc43` | 冻结稿（62 118 字节，387 个换行） |
| `route-c/reviews/route-c-o3-stv-adversarial-review.md` | `a9661481a12daf5a6412a4c2e2762d54cc78c17019360cb6e01625fff6945d95` | 完整复核原报告；与 `full-review-scratch/` 中的副本逐字节相同 |
| `route-c/reviews/route-c-o3-stv-review-disposition.md` | `c132f8c1b368e1194b1e3064c2613453a72a1289f587426990f775db4256bda7` | 处置文件 |
| `route-c/evidence/route-c-o3-stv-check.py` | `9d91b42e3d0f437db39041558850e82289e5cdb92d36bb0b8c246713713e4efc` | 作者脚本（与完整复核时相同） |
| `route-c/evidence/route-c-o3-stv-check.out.txt` | `ab956e932f9172b39d2c408634ae820449e56fa81e3bc0bb673cb70912471c98` | 作者输出（与完整复核时相同） |
| `route-c/evidence/route-c-o3-stv-input-excerpts.json` | `e1d84a1ed198bc3a9bf20d2f49aaf5c232d593cde3ac25c8610222f5270d769d` | 处置后的输入摘录 |
| `route-c/evidence/route-c-o3-stv-prior-artifacts.json` | `1d15c42db2fcef403555b42e83205845ba24634f2a51b52e16e556394009660a` | 轮前 440 个文件的 sha256 |
| `route-c/evidence/route-c-o3-stv-prior-metadata.json` | `6fb565986a0663437ac62a1583afe8c8c46e37165e6ab56ab6179ba99c898831` | 轮前三个元数据文件的 base64 副本 |
| `route-c/evidence/route-c-o3-stv-preincremental-validation.json` | `a9c29ad077dd2f7a883b34dea6749340ba2fee27b92e1402424f7225b08197d4` | 作者的预增量机械校验（PASS） |
| `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` | `40843ba8…ffea5`、`4be5190a…f57ee5`、`58d9901a…afe03` | 处置后的导航与台账 |

audit_twenty_seven 索引 `input-corpus/90-INDEX.jsonl` 的 sha256 `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`、`NCG-RH-audit_twenty_seven.zip` 的 sha256 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`，都与摘录所记一致。`git-head.txt` 为 `da86ba1b…`，`git-status.txt` 显示只有 Library 下的改动（三个元数据文件为已修改，其余为未跟踪的本地新增）。

**方式。**
1. 差异：自写 `inc_diff.py`（`difflib.SequenceMatcher`，`autojunk=False`，行级加行内字符级）比较冻结稿与处置后正文，逐处对照处置文件 §2 的条目（§2）。
2. 范围：自写 `inc_scope.py` 把 library 快照的每个文件与轮前清单比对，解码轮前元数据并检验 README 的后缀性质；自写 `inc_ledger.py` 对台账做结构化比较（§2.3、§4）。
3. 摘录：自写 `inc_excerpts.py`、`inc_excerpts2.py` 把摘录的 29 条记录与 audit_twenty_seven 索引逐键逐值比对，并核对 91-SOURCES 行、全部 CLASSIC 稳定名、`sonin-weak-form.md` 第 52–124 行与 `route-c/overview.md` 第 384 行（§4.4）。
4. 引用：直读 O1、O2、O3B、O3C、O3U、O4 与 `route-c/route-c-plan.md`、`route-c/route-c-alternatives.md`、`records/local-materials.md`、`handoff/HANDOFF.md` 的相关原文，逐处核对处置新写的转述与引用（§3）。
5. 数学：对处置触及的每一处数学陈述独立手推（O3SR-01 的边界项、定理 A(ii) 的共轭形式、注 3.5 的两种系数表示与 Cholesky 推导、注 5.3 的常数、注 6.2 的单素数改动、候选 (G) 的字典与「严格大于」），并以自写数值脚本抽查（§3、§4.6）。
6. 证据：作者脚本与作者探查脚本复制到本人草稿区，以 `python3 -I` 复跑并比对（§3.6、§4.6）。

**操作边界（已遵守）。** 只在 `/home/user/work/o3d-review/incremental-scratch/` 写文件（脚本在 `scripts/`，输出在 `out/`，复跑副本在 `rerun/`）；未写 `/home/user/RH` 与工作区其它任何位置（工作区只读）；未做任何 git 操作；未运行 session_open.py；未联网；未分配 rev；未改正式语料。全部 Python 以 `python3 -I` 运行，脚本放在草稿区，以路径参数读取工作区文件；`input-corpus/` 中的脚本一律未执行，只作数据读取。作者脚本与作者探查脚本只在复制到草稿区后运行。本任务只有本复核人一位，未派生其它代理。

## §1 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 4／可选 3／信息 1。不需要再做增量复核**：四条 MINOR 都只涉及正文的引用写法与用途清单（各一两行）以及台账文字，不改任何数学内容，处置人按 §5 改写后用逐行差异即可自行核对。

要点：

- **哈希与范围。** 所列全部 sha256 与实测一致。处置后正文相对冻结稿有 36 处改动（最小改动行数 95），每一处都对应到 O3SR-01…O3SR-07、A-01 或状态行、§10 audit_three、§11 的回填；没有未申报的数学改动，没有删去任何证明步骤。唯一「申报而未执行」的是 O3SR-02(6) 的第四处「O1 §(12)–(14)」（O3SI-01）。Library 快照相对轮前清单只改了 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` 三个文件，新增的 10 个文件都是本次记录文件；两份 README 的旧文本都是新文本的后缀；台账的改动都在 O3 任务、原目标说明、`local_research`、`history`（只追加，前 80 条不变）之内，`recommended_next_task` 未改；O4 的文件、状态与台账条目未改。
- **处置质量。** 七条复核意见与作者自查 A-01 的处置都充分、准确，未引入新的数学错误或状态夸大。本人独立核实：O3SR-01 的边界项符号（手推与 30 位数值）；O3SR-02 的引文与转述（O3B §8.2 引文逐字、$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_{[-\lambda,\lambda]}/\sqrt2$ 出自 O3B 命题 F 证明 (d) 并由引理 7.1(f) 直接得到、引理 D4 的证明确只用 (9)(11)、D1(iii)–(v)、D2(iii) 且都在注 5.2 范围内、O3B 推论 8.1 与 O3U 推论 8.1(a) 的转述、C-PRIME2-INVERSE-GRAM-LIMIT 的状态与 ref、O1 §4.1、A-JACOBI-RESONANCE 的窗口、「满射只在……用到」、CLASSIC-JacobiDeficiency 经 O2 引理 3.1(iv) 承重）；O3SR-03 的计数与 §10 模板（11 项齐全）；O3SR-04 注 3.5 的两种系数表示与 $T^{\mathsf T}=L^{-1}$ 的推导（手推，另以独立代码数值核验到 $10^{-12}$–$10^{-14}$）；O3SR-05 的措辞与定理 A(ii) 一致；O3SR-06 的新描述与作者探查脚本的复跑及完整复核人的输出一致；O3SR-07 的单素数改动、复系数共轭形式、$\Theta_{\rm bad}$ 数值、注 5.3 常数。
- **证据。** 作者证据脚本复制到草稿区以 `python3 -I` 复跑（64.3 s），输出与库内逐字节一致（sha256 `ab956e93…`）；作者探查脚本复跑，输出与正文所引一致。摘录的 29 条记录与 audit_twenty_seven 索引逐键逐值相同。
- **一致性。** 正文、处置文件、两份 README、台账、摘录 `note` 与完整复核的结论一致；O3 保持 `partially_proved`，正式 audit_twenty_seven OPEN，$\theta_{\mathsf V}$ 像未判定、观察 E 为 `NUM`，单素数推广为注记，$\vert\mathcal P\vert\ge2$、$\sigma\ne\frac12$ 未做，子问题 (i) 的覆盖不变。处置文件 §5 的提示词所列 26 个记录 ID 都存在，候选 (G) 的技术描述准确，约束与长期要求一致。
- **MINOR 四条：** O3SI-01（§10 audit_three 输入行仍为「O1 §(12)–(14)」）；O3SI-02（注 3.5 新引用的 A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 未同步到 §1.2、§1.4，与摘录 `note` 不一致）；O3SI-03（任务级 `incremental_audit_result` 仍是 O3C 的结果，与已换为 O3S 的 `full_audit_result` 错配，第三次出现）；O3SI-04（台账 z1_followups 第 7、8 条、原目标说明与 `decides` 中几处缺「P={2}」限定或引文不确）。

## §2 差异与范围核对

### 2.1 正文与冻结稿的差异

本人脚本 `inc_diff.py`（`difflib.SequenceMatcher`，`autojunk=False`）给出 36 个非相等的行级块，冻结稿一侧 39 行、处置后一侧 56 行，合计 95，与处置文件 §2 末段「36 处改动，最小改动行数为 95」一致。逐块对照如下（「新」指处置后行号）。

| # | 新行 | 改动内容（摘要） | 对应处置 | 判断 |
|---|---|---|---|---|
| 1 | 3 | 状态行改为完整复核 PASS、最终增量复核待做 | 回填 | 如实 |
| 2 | 7 | 记号约定引入 O3C、O3U（附文件名） | O3SR-02(2) | 准确（O3C 为该文件自称；O3U 为 O3C 文件已用的简称）；所附「二者只在路线比较与 §10 中引用」漏了 §1.2、§1.4（见 O3SI-07） |
| 3 | 11 | 定义处加「系数的可计算表示见注 3.5」 | O3SR-04 | 准确 |
| 4 | 16 | 定理 A(ii) 写明 $a_i\in\mathbb C$ | O3SR-07(2) | 准确（§3.7） |
| 5 | 19 | 边界项 $(\lambda^2-x_0^2)\to(x_0^2-\lambda^2)$ | O3SR-01 | 准确（§3.1） |
| 6 | 32 | 推论 D(c) 改为「定理 A(ii) 的判据不能排除的恰是 $\theta_{\mathsf V}$ 的像……本文件不判定……（观察 E 的数值提示不在）」 | O3SR-05 | 准确；括注的数值推广见 O3SI-05 |
| 7 | 54 | $p^\infty_j$ 补「首项系数为正」及其作用 | O3SR-02(9) | 准确 |
| 8 | 56 | 「酉性只在……」改为「满射只在 $P^{\rm seq}_{x_0}$ 为正交投影、$F_{\mathsf V}$ 在 $L^2_+$ 上可逆与定理 A(iii) 的交换陈述中用到（等距时 $\Pi_r$ 已是正交投影）」 | O3SR-02(9) | 准确（§3.2） |
| 9 | 75 | O3B 条目：§8.2 原句补全（逐字，见 §3.2）；「其相容性未证」改注为 O3B §0 第 8 条的概括；补推论 8.1 的条件性；$\mathbf 1_{(0,\lambda]}$ 的识别；命题 F 与引理 7.1–7.3「不进入本文件的证明」 | O3SR-02(1)(5)(8) | 准确 |
| 10 | 77 | 「O1 §(12)–(14)」→「O1 §4.1 的 (12)–(14)」 | O3SR-02(6) | 准确 |
| 11 | 87 | CM22／S-HERMITE 与 CLASSIC-JacobiDeficiency 分写，后者「经 O2 引理 3.1(iv)……承担推论 D(d)」 | O3SR-02(10) | 准确 |
| 12 | 92 | §1.3 证明清单加「（含注 3.5 的系数表示）」 | O3SR-04 | 准确 |
| 13 | 104 | §1.4 的 O3B 行补推论 8.1、引理 7.1(f) 与承重说明「引理 D4 与注 5.2 承担推论 D(d)」 | O3SR-02(5)(8) | 准确；承重说明一句未逐项申报，但属 O3SR-02 的承载补正，内容与推论 D(d) 一致（O3SI-08） |
| 14 | 106–107 | O1 行改「§4.1 的」；新增 O3C／O3U 行（承重否） | O3SR-02(2)(6)(8) | 准确 |
| 15 | 118–119 | CM22 行承重改「部分」；C-PRIME2 行补 C-PRIME2-INVERSE-GRAM-LIMIT、ref 与比值公式加极限 | O3SR-02(3)(10) | 准确（§3.2） |
| 16 | 124 | 背景行补 Gamma 积分与 von Neumann 基本事实 | O3SR-02(9) | 准确（Gamma 积分已复验） |
| 17 | 130–131 | audit_one 行补域条件、参数损失、`NUM`／`OPEN` 标注；audit_two 行竖线改写 | O3SR-03；A-01 | 准确；audit_one 参数损失格的假设性说法见 O3SI-07 |
| 18 | 133 | audit_four 行域条件补字样；「解释哪些候选不能被放大判据排除」 | O3SR-03；O3SR-05 | 准确 |
| 19 | 135 | audit_six 行域条件补字样 | O3SR-03 | 准确 |
| 20 | 138 | 路线计数改为两条适用（audit_two、audit_three）＋解释性 audit_four，audit_one 被阻断，说明「不凑数」 | O3SR-03 | 准确 |
| 21 | 199–202 | 新增注 3.5 | O3SR-04 | 准确（§3.4，含独立数值核验）；所引 A-GRAM／A-TAIL-DET 未同步到 §1.2、§1.4（O3SI-02） |
| 22 | 213 | 引理 4.1 证明中「§4.1 的」 | O3SR-02(6) | 准确 |
| 23 | 273–274 | 定理 A(ii) 证明的显示式改为共轭形式；加括注（共轭来源、$\Theta_{\rm bad}$ 的必要性与数值） | O3SR-07(2)(3) | 准确（§3.7） |
| 24 | 288 | 注 5.3 主项下界 $\lambda\cdot\to2\lambda\cdot$ | O3SR-07(4) | 准确（§3.7） |
| 25 | 294 | 推论 D(d) 证明：引理 D4 所用项改为 (9)、(11)、D1(iii)–(v)、D2(iii) | O3SR-02(4) | 准确（§3.2） |
| 26 | 298 | 注 6.2 补近处／远处拷贝位置、逆向刻画的 $\beta_n$ 与「注记，不列入结论」 | O3SR-07(1) | 准确（§3.7） |
| 27 | 319 | §8 第一条改为「放大判据不能排除的」并加「这并不说明它们在定义域中」 | O3SR-05 | 准确；括注同 #6 |
| 28 | 329–330 | [C][A] 竖线改写；[A] 注明记录窗口 | A-01；O3SR-02(7) | 准确 |
| 29 | 333–335 | [D][K][S] 竖线改写；[S]「近似 $\propto x_0$」 | A-01；O3SR-07(4) | 准确 |
| 30 | 341 | §9 末探查：方法、五个峰、$k=-1$ 峰的来源、漏峰原因与复算数值 | O3SR-06 | 准确（§3.6，已复跑） |
| 31 | 368 | §10 audit_three「已检验到哪步」回填 | 回填 | 如实 |
| 32 | 380 | §10 audit_one、audit_five 条补 `NUM`／`OPEN` 与「数值证据支持的判断」 | O3SR-03 | 准确 |
| 33 | 386–391 | §10 新增 audit_seven（排除）、选择依据、完成的证明及位置 | O3SR-03 | 准确 |
| 34 | 394–396 | §10 新增「原目标是否结清：否」；「建议下一项研究任务」写出候选 | O3SR-03 | 准确 |
| 35 | 400 | §11 复核摘要（含第 1 位代理中断的说明） | 回填 | 如实（§3.8） |
| 36 | 402–405 | §11 处置摘要与「最终独立增量复核待做」 | 回填 | 如实 |

**结论。** 36 处改动都能对应到 O3SR-01…O3SR-07、A-01 或状态行、§10 audit_three、§11 的回填；没有未申报的数学改动，也没有删去任何证明步骤或结论。唯一的「申报而未执行」：处置文件 §2 的 O3SR-02(6) 称四处「O1 §(12)–(14)」统一改写，但 §10 路线 audit_three 的「输入」行（第 365 行，冻结稿第 360 行）仍是「Hermite 代数（O1 §(12)–(14)）」，只改了三处（O3SI-01）。

**A-01（竖线改写）。** 冻结稿中表格行内数学式含裸竖线的片段 11 个、竖线字符 22 个（audit_two 行 4 个，[C]2、[A]2、[D]2、[K]10、[S]2），处置后全部改为 `\vert `／`\Vert `，本人脚本 `inc_pipes.py` 复查处置后正文与处置文件：表格行内数学式中的裸竖线为 0。行内字符级差异显示这些位置除竖线写法外无任何改动。

**式号与陈述。** 编号式 (1)–(7) 的位置与内容不变；定理、引理、命题、推论的结论不变（定理 A(ii) 只是把系数域写明为 $\mathbb C$，证明本来就覆盖复系数，完整复核 §3.11 已核对）。

### 2.2 Library 快照范围

本人脚本 `inc_scope.py`：

- 轮前清单 440 条：与 library 快照逐条比对，改动 3（`README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`），缺失 0；
- 新增 10 个文件，恰为本次记录文件：正文、`evidence/route-c-o3-stv-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, prior-artifacts.json, prior-metadata.json, preincremental-validation.json}`、完整复核原报告、处置文件；
- 轮前元数据 base64 解码后的 sha256 与所记及轮前清单一致；
- 两份 README 的旧文本都是新文本的后缀（`README.md` 前置 1 892 字节，`route-c/proofs/README.md` 前置 929 字节，各为一个新条目）；
- O4 的正文、复核、处置、证据文件都在「未改动」之列。

### 2.3 台账范围

本人脚本 `inc_ledger.py` 对轮前与当前台账做结构化比较，共 29 处差异，全部落在允许的范围内：

- `tasks[O3]`：`resolved_scope`、`remaining_gap`、`next_action`、`full_audit_result`、`full_scope_coverage.decision` 改写；`proof_files`、`audit_files`、`audit_disposition_files`、`evidence_files`（7 个）、`z1_followups`（3 条）、`completed_subclaims`（O3S 一条）只追加；
- `original_goals[2]`（UNVER-C-PROLATE-REALIZATION）：`local_resolution_note` 改写，`proof_files`、`audit_files` 各追加一项；`baseline_status: OPEN`、`local_resolution: partially_resolved`、`resolved_components` 不变；
- `local_research`：`current_subclaim`、`incremental_review`（PASS→`not_yet_run`）、`next_task_reason`、`round_started_by`、`next_round_decided_by` 改写，`previous_subclaims_this_task` 追加 O3C；
- `history`：由 80 条增至 81 条，前 80 条逐项相同；
- `recommended_next_task` 仍为 `"O3"`，未改（这本来就正确）；
- 其余顶层键（`baseline`、`release`、`current_delivery` 等）、其余 20 个任务（含 O4）、其余原目标逐项不变；O3、O4 的 `status` 都是 `partially_proved`；O3 的 `full_scope_coverage.status` 仍为 `not_covered_conditional_only`，`formal_index_status_unchanged` 仍为 `OPEN`。

**待回填项的位置。** 除任务所说的处置文件 §4、正文第 3、404 行与两份 README 新条目中的「最终增量复核待做」之外，台账另有 `local_research.incremental_review: "not_yet_run"`（预期的待回填项，信息）；O3S 子命题条目尚无 `incremental_audit_file`／`incremental_audit_result`（预期）。另有一个不是占位、而是过时的值：任务级 `tasks[O3].incremental_audit_result` 仍是 O3C 的「PASS; … (O3CI-01..O3CI-03) …」，而任务级 `full_audit_result` 已换成 O3S 的结果（O3SI-03）。作者的预增量校验以 `o3_task_incremental_result_is_this_round: false` 记下了这一点，但处置文件没有申报。正文与处置文件中再无其它占位或未完成标记（本人检索「待做」「待核」「待复核」「尚未完成」「进行中」「回填」：正文 2 处、处置文件 2 处（第 3 行与 §4）、README 各 1 处，均为上述预期位置）。

## §3 逐条处置的评估

以下逐条对照原报告 §5 的发现与「建议的最小修改」，判断处置是否充分、准确，是否引入新错误或新的过度断言。写「✓」处为本人独立推出或直读原文核实。

### 3.1 O3SR-01（§0 边界项符号）——充分、准确

第 19 行改为「含边界项 $(x_0^2-\lambda^2)(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)})$」，与建议逐字相同。

独立推导：内积第一变量线性，$\langle\mathbf 1_{[-x_0,x_0]},W_\lambda\varphi\rangle=\int_{-x_0}^{x_0}\overline{W_\lambda\varphi}$，$W_\lambda=-\partial_x(\lambda^2-x^2)\partial_x+(2\pi\lambda)^2x^2$（实系数）。于是
$$\int_{-x_0}^{x_0}-\bigl((\lambda^2-x^2)\bar\varphi'\bigr)'dx=-(\lambda^2-x_0^2)\bigl(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)}\bigr)=(x_0^2-\lambda^2)\bigl(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)}\bigr)$$
✓（端点处 $\lambda^2-x^2$ 在 $\pm x_0$ 取同一值）。这与注 3.4 的 $(x_0^2-\lambda^2)h_{2m}'(x_0)$ 一致。本人脚本 `inc_note35.py` 以 mpmath（30 位）对非偶的 $\varphi(x)=e^{-\pi(x-0.3)^2}(1+ix/3)$ 复核：$x_0=0.7$ 时精确值 $5.2264251-0.58385998i$ 与新符号一致，旧符号给 $3.3987307-0.47762291i$；$x_0=1.6$ 时 $9.7083543-2.1724253i$ 对 $9.8348288-2.2342758i$。数字与原报告 §3.6 相同。「关于 $\Vert\varphi\Vert$ 无界」的结论不受影响。

### 3.2 O3SR-02（十处输入转述与承载）——九处充分准确，一处未执行完

1. **O3B 命题 F 与引理 7.1–7.3。** 改为「不进入本文件的证明；这里只借用引理 7.1(f) 中 $\iota$ 的约定来识别 O3B 的记号」。本人检索：二者在正文中只出现于第 75 行这一句与第 104 行（只用于识别），证明中确未使用 ✓。
2. **O3C、O3U。** 记号约定（第 7 行）引入二者并附文件名；§1.4 新增一行（第 107 行），承重为否。O3C 自称见 `route-c-o3-canonical-boundary-parameter.md` 第 7 行「后续文件可称本文件为 O3C」，其引理 3.1 在类 (L) 下（该文件第 182 行）✓；O3U 推论 8.1(a)：「在 $(\mathrm S_{\mathcal P,\sigma})$ 下，若 $C_\pi^2<2\pi\lambda^2$，则 $\mathrm{def}(T_0)=(2,2)$，每条 Fourier 子扇区链为 $(1,1)$」✓。小处：第 7 行说「二者只在路线比较与 §10 中引用」，实际 O3U 还出现在 §1.2（第 75 行）与 §1.4；第 107 行写的「只在 §1.2、audit_five 与 §10」是准确的（O3SI-07）。
3. **C-PRIME2-INVERSE-GRAM-LIMIT。** §1.4 的 C-PRIME2 行补该记录、ref `route-c/legacy/attempts/variation/prime2-inverse-gram-limit.md §§1–3` 与「比值公式与 $d_n\to d_\infty>0$，合起来给 $a_m/\alpha_m\to1$（经 O2 §1.2）」。audit_twenty_seven 索引中该记录为 THM，ref 逐字相同；O2 §1.2（第 46 行）与输入表（第 64–65 行）正是把 GRAM-RESPONSE 与 INVERSE-GRAM-LIMIT 并列，后者所用部分写作「$d_n\to d_\infty>0$」✓。推出 $a_m/\alpha_m=\sqrt{d_m/d_{m+1}}\to1$ ✓。摘录补入的记录与索引逐键逐值相同（§4.4）。
4. **引理 D4 所用项。** 推论 D(d) 的证明改为「只用 O3B (9)、(11)、命题 D1(iii)–(v)、定理 D2(iii)，均在 O3B 注 5.2 的范围内」。本人直读 O3B 引理 D4 的证明：第一句用 (9)，「非零」用 D1(iv)，唯一性用 D2(iii)，定义域一句用 (11)（$\mathrm{Dom}\,T^{(r)}_\theta$ 的定义）与 D1(iv)，末句明写「由命题 D1(iii)(v)」，并与 (11) 比较 ✓。O3B 注 5.2 说「命题 D1 的 (i)(iii)–(vi) 与定理 D2 的证明只用到：每条链亏指数 $(1,1)$，以及 $z=0$ 处两个 Wronski 量非零的实解」；(9) 是 D1(vi) 的显示式，(11) 是 D2(iii) 的显示式，D1(iii)(iv)(v) 都在 (i)(iii)–(vi) 之内 ✓。
5. **$\mathbf 1_{(0,\lambda]}$ 的识别与 §8.2 原句。** 第 75 行引号内的 185 个字符与 O3B 第 376 行（§8.2 (M1)）逐字相同（本人脚本 `inc_quote.py`），连同原文的「（THM）」；冻结稿的「……其相容性未证」改注为「O3B §0 第 8 条概括为『其相容性未证』」，该短语确在 O3B 第 31 行（§0 第 8 条）✓。识别：O3B 引理 7.1(f) 定义 $\iota:L^2(\mathbb R)_+\to\mathfrak h_{1/2}$，$f\mapsto\sqrt2f|_{(0,\infty)}$；O3B 命题 F 证明 (d)（第 362 行）明写「由引理 7.1(f)，$\iota^*g=g(|x|)/\sqrt2$，$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_I/\sqrt2$」，$I=[-\lambda,\lambda]$ ✓。所以正文「O3B 引理 7.1(f) 的 $\iota$：$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_{[-\lambda,\lambda]}/\sqrt2$」准确（等式本身写在命题 F 证明 (d)，由 7.1(f) 直接推出）；「按模图字面读 $\mathbf 1_{(0,\lambda]}\notin L^2(\mathbb R^\times_+,d^*u)$」✓（$\int_0^\lambda du/u=\infty$）。
6. **「O1 §(12)–(14)」。** O1 的 (12)–(14) 确在 §4.1（O1 第 138–156 行），$h_n=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}x)$ 确在 O1 第 146 行 ✓。但处置称「四处……统一」，实际只改了第 77、106、213 行三处；§10 路线 audit_three 的「输入」行（第 365 行）仍写「O1 §(12)–(14)」。台账 `full_audit_result` 与 history 新条目也把此项记为已完成。**未执行完（O3SI-01）。**
7. **§9 [A] 窗口。** A-JACOBI-RESONANCE（`CONJ`）的 concl 原文为「NUMERICS ($n\le2000$…)：…$0.678,0.667,0.660$ on $[100,300],[300,1000],[1000,2000]$」；新注「记录用 $n\le2000$，第三窗口为 $[1000,2000]$；本表取其子窗口 $[1000,1600)$」✓。
8. **O3B 推论 8.1。** §1.2 的 O3B 条目写「推论 8.1（实际链：$(\mathrm S^0_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$ 时有带渐近意义的边界值；只有 $(\mathrm S_{\mathcal P,\sigma})$ 且 $C_\pi^2<2\pi\lambda^2$ 时，O3U 推论 8.1(a) 给出两链极限圆，但只有标架图卡）」。对照 O3B 第 370 行：(a) $(\mathrm S^0)$ 且 $C_\pi^2<2\pi\lambda^2$ 时 (L) 成立、定理 C 等适用；(b) 只满足 $(\mathrm S)$ 且 $C_\pi^2<2\pi\lambda^2$ 时 O3U 推论 8.1(a) 给出两链极限圆、定理 D2 在标架图卡下成立，「本文件不给出带渐近意义的边界值」✓。§1.4 的 O3B 行同步补入，O3U 推论 8.1(a) 列在新的 O3C／O3U 行 ✓。
9. **措辞三处。** $p^\infty_j$「首项系数为正」✓（O2 §1.1 第 31 行 $p_n$ 亦取首项系数为正，这也是注 3.5 中 $t_{mm}>0$ 所需）。「满射只在 $P^{\rm seq}_{x_0}$ 为正交投影、$F_{\mathsf V}$ 在 $L^2_+$ 上可逆与定理 A(iii) 的交换陈述中用到（$V_{\{2\}}$ 等距时 $\Pi_r$ 已是正交投影）」：本人逐处核对，定理 A(i)(ii)、注 5.3、引理 4.3(a)（$\Vert\Pi_rf\Vert\le\Vert f\Vert$）、命题 7.1（$\Vert T\Vert\le\Vert E^{-1}\Vert$，$T=V_\infty^*E^{-1}V_{\{2\}}$）都只用等距；$P^{\rm seq}_{x_0}$ 为正交投影与 $F_{\mathsf V}P^{\mathsf V}_{x_0}F_{\mathsf V}^{-1}$ 的识别都只在 (iii) 中出现 ✓；与 §1.4「CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity 只在定理 A(iii) 的交换陈述」一致。背景行的 Gamma 积分 $\int_0^\infty e^{-\pi v^2}v^{a-1}dv=\frac12\pi^{-a/2}\Gamma(\frac a2)$ 本人以 $t=\pi v^2$ 换元复验 ✓；von Neumann 事实表述正确 ✓。
10. **CLASSIC-JacobiDeficiency 的承重。** §1.2 分写为「CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY（THM）. 阿基米德对照。CLASSIC-JacobiDeficiency（经典清单）. 经 O2 引理 3.1(iv) 给『每链亏指数为 $(0,0)$ 或 $(1,1)$』，承担推论 D(d)」；§1.4 该行承重改为「部分：……」。O2 引理 3.1(iv) 原文「$\mathrm{def}(T^r)\in\{(0,0),(1,1)\}$……（CLASSIC-JacobiDeficiency）」✓；四条 CM22／S 记录在索引中都是 THM ✓。

另：§1.4 的 O3B 行增补的「引理 D4 与注 5.2 承担推论 D(d)」未在处置表中逐项写出，但属本条的承载补正，内容与推论 D(d) 的证明一致（O3SI-08）。

### 3.3 O3SR-03（路线计数与 §10 模板）——充分、准确，无夸大

- **计数。** 第 138 行改为「机制不同且适用的路线有两条（audit_two、audit_three）；audit_four 是解释性的。直接渐近（audit_one）是自然的第三条路线，但其准确输入……不可得（……`NUM` 证据），故判为阻断；……适用路线不足三条，原因即此（按共同执行规则说明，不凑数）」。`records/local-materials.md` 共同执行规则原文「适用路线较少时说明原因，不凑数」✓。与原报告的建议实质相同。
- **audit_one 的阻断理由。** 第 130、380 行都注明 A-SEMILOCAL-HAS-BANDS（`NUM`）与 CCM24-GAP-ANS（`OPEN`），并写「这是数值证据支持的判断，不是定理」✓（两记录的状态与 note 已对照索引）。第 138 行把二者合称「`NUM` 证据」，按原报告的建议措辞，可以接受。
- **「—」格。** audit_one 的域条件「需对每个固定 $x_0$ 的逐点渐近（输入不可得）」、参数损失「无（若输入可得，可对一切 $x_0$ 作判定）」；audit_four「不涉及定义域（只作解释）」；audit_six「只在 $q=0$ 的小邻域内（形式一阶）」。都与各路线的机制相符。audit_one 参数损失格是对假设情形的说法，严格地说还要求渐近足够精确，可加「且足够精确」（O3SI-07，可选）。原报告只点名 audit_one、audit_four、audit_six 的「—」格；audit_seven 的输入、域条件两格仍为「—」，对排除路线合理。
- **§10 模板。** 对照 `route-c/route-c-alternatives.md` §8 模板的 11 项，处置后 §10 齐全：新增「路线 audit_seven（排除）」「本次记录选择继续的路线与依据」「本次记录实际完成的证明或反证及其文件位置」「原目标是否结清：否」，并把「建议下一项研究任务」写成具体候选，提示词指向处置文件 §5。各项内容与正文一致：选择依据（audit_three 不需半局部渐近、给出无条件否定；audit_two 给命题 7.1）✓；完成的证明及位置（定理 A 在 §5、所需引理在 §1.1、§3、§4、命题 B、C 与注 3.5 在 §3、注 5.3 与推论 D 在 §5、§6、命题 7.1 在 §7）✓；「原目标是否结清：否；O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i) 的覆盖不变」✓。没有夸大。
- 「建议下一项研究任务」中「（注 6.2：$\mathcal P$-单位膨胀点的间隙可由 CLASSIC-BakerLinearForms 控制……）」把注 6.2 的「这需要 Baker 型下界……或改用更窄的波包」读成了可行性断言，见 O3SI-06（可选）。

### 3.4 O3SR-04（注 3.5，系数的可计算表示）——充分、准确

新增注 3.5（第 199–201 行），§0 定义处与 §1.3 加指向。逐项核对：

- **第一式。** $b^{(x_0)}_m=\langle\mathbf 1_{[-x_0,x_0]},\psi_m\rangle=2\int_0^{x_0}\overline{\psi_m}$。由 (3)，$\psi_m=\sum_{k\ge0}\chi_m(2^k\cdot)$（$L^2$ 收敛，故在 $L^1(0,x_0)$ 中收敛，可逐项积分），$\int_0^{x_0}\chi_m(2^kx)dx=2^{-k}\int_0^{2^kx_0}\chi_m$；$\chi_m=\sum_{j\le m}t_{jm}i^jh_{2j}$，$t_{jm}$、$h_{2j}$ 实，取共轭得 $(-i)^j$。于是 $b^{(x_0)}_m=2\sum_{j\le m}t_{jm}(-i)^j\sum_{k\ge0}2^{-k}\int_0^{2^kx_0}h_{2j}$ ✓（$j$ 和有限，$k$ 和因 $\int_0^Xh_{2j}$ 有界而绝对收敛）。共轭、$(-i)^j$、$2^{-k}$ 与积分上限 $2^kx_0$ 都对。
- **第二式。** $U$ 等距，$b_m=\langle U\mathbf 1_{[-x_0,x_0]},U\psi_m\rangle=\int U\mathbf 1_{[-x_0,x_0]}\,\overline{p_mL_{\mathsf V}}\,ds$；$U\mathbf 1_{[-x_0,x_0]}(s)=\pi^{-1/2}\int_0^{x_0}v^{-1/2-is}dv=\pi^{-1/2}x_0^{1/2-is}/(\frac12-is)$ ✓（在 $L^2(ds)$ 中，模为 $\pi^{-1/2}x_0^{1/2}(\frac14+s^2)^{-1/2}$）。作者脚本第 85–86 行的 `step_F` 正是此式，$b_m$ 由 `h*np.dot(step_F*phase, pt)` 求积，即第二式 ✓。
- **Gram 矩阵与 Cholesky。** $(V_\infty^*E^*EV_\infty)_{ij}=\langle E(i^jh_{2j}),E(i^ih_{2i})\rangle=\int\ell_2p^\infty_j\ell_\infty\overline{\ell_2p^\infty_i\ell_\infty}\,ds=\int p^\infty_ip^\infty_jw\,ds=G_{ij}$ ✓。由 $p_m=\sum_jt_{jm}p^\infty_j$ 与规范正交性，$\delta_{mn}=\sum_{i,j}t_{im}G_{ij}t_{jn}=(T^{\mathsf T}GT)_{mn}$ ✓。$t_{jm}=0$（$j>m$），故以 $j$ 为行、$m$ 为列的 $T$ 为上三角；$t_{mm}$ 为 $p_m$ 与 $p^\infty_m$ 首项系数之比，二者都取正，故对角为正 ✓。于是 $G=(T^{-1})^{\mathsf T}T^{-1}=T^{-\mathsf T}(T^{-\mathsf T})^{\mathsf T}$，$T^{-\mathsf T}$ 为对角为正的下三角阵，由 Cholesky 分解的唯一性 $L=T^{-\mathsf T}$，即 $T^{\mathsf T}=L^{-1}$、$t_{jm}=(L^{-1})_{mj}$ ✓。对无穷矩阵：$(T^{\mathsf T}GT)_{mn}$ 只涉及 $G_{ij}$（$i\le m$，$j\le n$），故每个前 $N\times N$ 截段上 $T_N^{\mathsf T}G_NT_N=I_N$，各截段的 Cholesky 因子相容，结论严格成立（正文写「只作计算，不承重」，定位恰当）。
- **独立数值核验**（`inc_note35.py`，与作者及完整复核人不共享代码：谱侧以精确三项递推得 $p^\infty_j$，以离散 Stieltjes 得 $p_m$，$x$ 侧以本人 Hermite 递推与 Gauss–Legendre 求 $\int_0^Xh_{2j}$，$m\le24$）：$\max\vert T^{\mathsf T}-L^{-1}\vert=1.0\times10^{-12}$，$\max\vert T^{\mathsf T}GT-I\vert=1.8\times10^{-12}$，$j>m$ 与 $j-m$ 奇时 $\vert t_{jm}\vert\le1.7\times10^{-15}$，对角全正；$x_0=1,0.7,1.9$ 时两式之差的相对值为 $3.4\times10^{-14}$、$1.3\times10^{-14}$、$6.7\times10^{-15}$，而把 $(-i)^j$ 误作 $i^j$ 的写法相差 $O(1)$（$1.7\sim2.0$）；$i^mb_m$ 的虚部 $\le1.4\times10^{-16}$（命题 B）。
- **「完整复核按第一式……逐位一致（复核报告 §4.3）」。** 原报告 §4.3 的 `rev_indep1` 正是以 $b^{(x_0)}=L^{-1}\beta$、$\beta_j=(-i)^j\sum_k2^{-k}\int_{-2^kx_0}^{2^kx_0}h_{2j}$（对称积分等于二倍半积分，与注 3.5 的因子 2 相符）计算，并「复现作者的全部数字到所印位数」；O3SR-04 原文亦写「结果与作者的谱侧计算逐位一致」。引用相符（「逐位」应理解为「到所印位数」；`full-review-scratch/rev_indep1_gram_cholesky.out.txt` 的 [A][C′][S′][N′][TH′] 各行都与所附作者数字到所印位数相同）✓。
- **同步遗漏。** 注 3.5 新引用 A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY（「只作计算，不承重」），但 §1.2 第 84 行仍说二者「只在路线比较 audit_two 与 §7 的解释中出现」，§1.4 第 115 行的用途栏仍只写「路线 audit_two」；处置后的摘录 `note` 已写成「only in route audit_two, section 7 (interpretation) and Remark 3.5」，处置文件 §3 又说改写 `note` 是为了「与正文 §1.4 一致」。承重（否）不受影响，只是用途清单不同步（O3SI-02）。

### 3.5 O3SR-05（「放大判据不能排除的」）——充分、准确

推论 D(c)（第 32 行）、§2 audit_four 行（第 133 行）、§8 第一条（第 319 行）都改为「（定理 A(ii) 的／放大）判据不能排除的恰是 $\theta_{\mathsf V}$ 的像（全部轨道矩为零）」的表述，并分别写明「本文件不判定它们是否在定义域中」（D(c)）、「本身不给出定义域信息」（audit_four）、「这并不说明它们在定义域中」（§8）。这与定理 A(ii) 的严格内容（某类轨道矩非零 ⟹ 两链都不在极大定义域中；有限阶跃函数中全部轨道矩为零 ⟺ 属于 $\theta_{\mathsf V}$ 的像）完全一致，不再有「通过检验」的肯定读法。台账 z1_followups 第 8 条同步为「膨胀放大判据不能排除的有限阶跃数据恰为 θ_V 像」✓。

新加的括注「（观察 E 的数值提示不在）」把只对 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$（$\lambda=1$）所作的数值读成了对整类 $\theta_{\mathsf V}$ 像的提示；台账 `full_scope_coverage.decision` 的「theta_V-images not decided, numerically negative」同此。措辞上的推广，不是严格断言（O3SI-05，可选）。

### 3.6 O3SR-06（§9 末波数探查）——充分、准确（已复跑）

本人把 `author-probe/` 的四个脚本复制到草稿区，以 `python3 -I` 经一个只把副本目录加入 `sys.path` 的启动器（`run_with_path.py`；`-I` 模式不把脚本目录放进 `sys.path`）运行：

- **原探查 `explore3.py`**（11.3 s）：半局部 $m=300$ 的前六个相距大于 3 的峰为 $568.0(1)$、$564.9(0.99)$、$571.0(0.99)$、$332.3(0.99)$、$171.8(0.98)$、$86.7(0.98)$——六个名额中三个被 $\approx568$ 及其两侧旁瓣占去，$\approx43$ 峰被挤出 ✓（与「原探查只取前六个相距大于 $3$ 的谱峰，被 $\approx568$ 附近的旁瓣占满」相符）；阿基米德 $m=300$ 为单一波数 $86.7$（预言 $86.64$）✓。
- **复算 `probe_fix.py`**（3.4 s，非「数分钟」）：局部极大的聚类为 $43.3(0.97)$、$86.7(0.98)$、$171.8(0.98)$、$332.3(0.99)$、$568.0(1.00)$，与第 341 行所写「$43.3$、$86.7$、$171.8$、$332.3$、$568.0$，相对高度 $0.97\sim1.00$」逐字一致 ✓。
- **方法描述。** `explore3.py`：$N=400$、步长 $0.05$ 的谱侧 Stieltjes 求积，$\psi(x)=x^{-1/2}(2\sqrt\pi)^{-1}\int e_m(s)x^{is}ds$（逆 Mellin），$x\in[0.6,1.4]$ 1601 点，窗 $e^{-((x-1)/0.12)^2}$，离散 Fourier 变换——与「$N=400$ 的谱侧 Stieltjes 求积与逆 Mellin 求值，乘以中心 $1$、宽 $0.12$ 的 Gauss 窗后作离散 Fourier 变换」相符 ✓。
- **$2^k\kappa(2^k\cdot1)$、$k=-1$。** 以 $\kappa(x)=\sqrt{4\pi(600+\frac12)-4\pi^2x^2}$（$h_{600}$ 的局部波数）计算：$k=-1,0,1,2,3$ 给 $43.4$、$86.6$、$171.9$、$332.6$、$566.8$ ✓。「$k=-1$ 的一个来自 $\chi_{300}$ 自身的低指标分量（完整复核：$t_{j,300}$ 在 $j\approx76\sim98$ 处有显著项）」与 `full-review-scratch/rev_indep4_wavenumber_probe.out.txt` 一致（最大项 $j=76,78,84,88,98$；只取 $k=0$ 拷贝时已有 $44.3$、$86.3$ 两峰）✓；本人另算：$h_{2j}$ 在 $x=1$ 的局部波数等于 $\frac12\kappa(\frac12)$ 恰在 $j\approx76.3$，与此吻合。「这与 audit_two 所说『$T$ 在指标上按倍数窗口扩散』相符」——audit_two 行原话即「$T$ 在指标上按倍数窗口扩散」✓。
- **「完整复核……独立复算，结果一致」。** 峰位一致（复核人：$[0.6,1.4]$ 上 $43.4$、$86.5$、$171.8$、$332.2$、$571.1$；$[0.8,1.2]$ 上 $43.9$、$86.0$、$171.8$、$332.4$、$567.7$）；相对高度依窗口而异，复核人在 $[0.6,1.4]$ 的 Hann 窗下 $\approx571$ 峰只有 $0.57$，在 $[0.8,1.2]$ 下五峰为 $0.89\sim1.00$。「五个强度相当的峰」对作者的 Gauss 窗与复核人的窄窗成立。可把「结果一致」写成「峰位一致」（O3SI-07，可选）。探查仍注明「不入脚本，不承重」✓。

### 3.7 O3SR-07（可选项）——全部采纳，准确

1. **注 6.2。** 补「近处拷贝 $y_k\le y/p\le y/2$ 或 $y_k=py$，远处拷贝 $y_k\ge p^2y\ge4y$」与「逆向刻画取 $\beta_n=p^{-n}\sum_{n_0\le m\le n}p^ma_m$（$\beta_n-p^{-1}\beta_{n-1}=a_n$）」，并写明「这一推广是注记，不列入 §0、§1.3 与 §10 的结论」。本人复核：$y_k=p^{k-K}y$，$k\le K-1$ 时 $\le y/p\le y/2$，$k=K+1$ 时 $=py\ge2y$，故 $\vert y_k-y\vert\ge y/2$ 仍成立；$k\ge K+2$ 时 $\ge p^2y\ge4y$，远处因子 $\frac{4M+4}{\pi y_k^2}$ 比 $p=2$ 时更小；链投影：$k\le K-1$ 时 $\theta_*y-y_k\ge(\theta_*-\frac1p)y\ge(\theta_*-\frac12)y$，$k\ge K+1$ 时 $y_k\ge2y$，$\nu$ 照用 ✓。$\theta_{\mathsf V}$：$m_{\mathsf V}=1-p^{-1/2}p^{-is}$，由 (1)（$t=1/p$）$p^{-1/2}p^{-is}Ug=p^{-1}U[g(\cdot/p)]$，得 $\theta_{\mathsf V}g=g-p^{-1}g(\cdot/p)$ ✓；$\beta_n-p^{-1}\beta_{n-1}=p^{-n}\sum_{m\le n}p^ma_m-p^{-n}\sum_{m\le n-1}p^ma_m=a_n$ ✓，$\beta_{n_1}=p^{-n_1}\cdot(\text{轨道矩}/x_*)=0$ ✓。定位为「注记，不列入结论」，与 §0、§1.3、§10 只陈述 $\mathcal P=\{2\}$ 相符；「完整复核核对了上述各处，确认逐字成立（复核报告 §3.14）」与原报告 §3.14 相符 ✓。
2. **定理 A(ii) 的复系数与共轭形式。** 陈述写明 $a_i\in\mathbb C$；证明中的显示式改为 $\sum_ia_i\overline{x_i^2(\Pi_rf)'(x_i)}=\frac12\mathfrak m_C\overline{y(\Psi^{\rm ev}_\alpha)'(y)}+o(1)$。由 (6)（$u\equiv1$）与内积第一变量线性，$\langle g,W^{\mathsf V}f\rangle=\sum_ia_i\langle\mathbf 1_{[-x_i,x_i]},W^{\mathsf V}f\rangle$，其导数项为 $2\sum_ia_i\overline{x_i^2f'(x_i)}$ ✓；代入 $(\Pi_rf)'(x_i)=\frac12f'(x_i)+o(1)$、$i\in C$ 时 $f'(x_i)=2^{K-n_i}(\Psi^{\rm ev}_\alpha)'(y)+o(1)$、$i\notin C$ 时 $o(1)$，以及 $x_i^2\cdot2^{K-n_i}=x_iy$（$x_i$ 实），得 $\frac12\overline{y(\Psi^{\rm ev}_\alpha)'(y)}\sum_{i\in C}a_ix_i+o(1)=\frac12\mathfrak m_C\overline{y(\Psi^{\rm ev}_\alpha)'(y)}+o(1)$——$a_i$ 不取共轭，$\mathfrak m_C$ 也不取共轭 ✓。后续下界只用模，结论不变 ✓。
3. **$\Theta_{\rm bad}$ 的说明。** 括注「若 $\theta_*\in\Theta_{\rm bad}$，Fourier 侧波包的中心 $\theta_*y$ 落在另一类的某个膨胀点上，该类在 $M$ 阶上出现」：$\theta_*x_*=2^mx_j$ 推出 $\theta_*y=2^{K+m}x_j$；若 $j\in C$ 则 $\theta_*$ 为 2 的幂，与 $\theta_*\in(\frac12,1)$ 矛盾，故确为「另一类」✓；该拷贝贡献 $2^{K+m}\cdot\vert(\Psi^{\rm ev}_{-i\alpha})'(\theta_*y)\vert\asymp y^2\asymp M$ ✓。「$o(1)$ 的出现依赖 $(1-2^{-\nu_0})\theta_*y\to\infty$」与证明中的距离下界一致 ✓。所引数值（$\{1,\sqrt2\}$，$\theta_*=2^{-1/2}$ 时恒为 $0.317M$；$\theta_*=0.75$、$\nu_0=0.085$ 时 $K=3,\dots,6$ 依次 $0.21M$、$0.069M$、$8\times10^{-4}M$、$2\times10^{-11}M$）与原报告 §3.11、§4.3 逐项相同 ✓（`full-review-scratch/rev_indep5_orbit_face.out.txt` 的原始值为 $2.10\times10^{-1}$、$6.93\times10^{-2}$、$8.19\times10^{-4}$、$1.60\times10^{-11}$ 与恒为 $3.17\times10^{-1}$，原报告与正文取一位有效数字）；$\nu_0$ 本人复算：$\vert\log_2(0.75/\sqrt2)\vert=0.915$，离整数 $0.085$ ✓。「排除 $\Theta_{\rm bad}$ 是必要的」应理解为对这一证明（各链的下界）必要，括注的上下文已表明这一点。
4. **注 5.3 的常数。** 以 $\Pi_rf_K$ 代入：$2\overline{\sum_k(2^{-k}\lambda)^2(\Pi_rf)'(2^{-k}\lambda)}$ 中 $j-k=K$ 的项合计 $2\cdot\frac12\cdot\sum_k2^{-k}\lambda y\chi'(y)=2\lambda y\chi'(y)$，模 $\ge2\lambda y\vert(\Psi^{\rm ev}_\alpha)'(y)\vert(1-o(1))\ge2\lambda\cdot2^{1/4}\pi\theta_*y^2(1-o(1))$ ✓，与原报告 §3.12 相同；若读作对 $f_K$ 本身，主项的模为其二倍，新下界仍成立。§9 [S] 改「系数近似 $\propto x_0$」✓。引理 3.1(b) 的 $4/x^2$ 保持原样，原报告已认可 ✓。

### 3.8 A-01 与回填摘要

- **A-01。** 见 §2.1：22 个竖线只改写法，表格内数学式的裸竖线为 0，内容不变 ✓。
- **状态行、§10 audit_three、§11。** 第 3 行「完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 1，均已文字处置，见 §11）；最终独立增量复核待做」✓。第 400 行的复核摘要与原报告 §0、§1、§4 相符（手推清单、字典核对、$E\ne1$ 的位置、作者脚本复跑逐字节一致、五个独立脚本）✓；「第 2 位代理，专属只读工作区；第 1 位代理因服务限额中断，未产出报告」与处置文件 §1、§6 一致。第 1 位代理的经过无法从本工作区直接核实（原报告只说「本任务只有本复核人一位，未派生其它代理」，与之不矛盾；`full-review-scratch/` 中只有第 2 位代理的文件）。第 402 行的处置摘要与处置表一致，只是未提摘录新增的 `revision` 字段（处置文件 §3 已写），无碍。

## §4 整体一致性

### 4.1 正文内部

处置后正文的定理、引理、命题、推论与证明彼此一致：定理 A(ii) 的复系数与证明的共轭形式相符；注 5.3 的新常数是对 $\Pi_rf_K$ 的准确主项；注 3.5 与命题 C 的证明、(3)、§9 脚本一致；推论 D(c)、§2 audit_four 行、§8 三处的「放大判据不能排除的」措辞统一；§10 的范围（$\mathcal P=\{2\}$）、证据强度（严格／条件无／数值观察 E／猜测无）与 §0、§1.3 一致；注 6.2 明确为注记、不列入结论。残留的不一致只有两处用途清单类问题：§10 audit_three「输入」行的「O1 §(12)–(14)」（O3SI-01）；§1.2、§1.4 中 A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 的用途未含注 3.5（O3SI-02）。另有第 7 行「二者只在路线比较与 §10 中引用」与 §1.2 的实际引用不符的小处（O3SI-07）。

### 4.2 正文与处置文件

处置文件 §2 的每一条都能在正文中找到相应改动（§2.1 对照表），反过来正文的每一处改动都在处置表或回填之列；唯一的「申报而未执行」是 O3SR-02(6) 的第四处（O3SI-01）。处置文件 §2 末段的申报准确：「不改任何定理、引理、命题、推论的结论，也不改式号 (1)–(7)」✓；「数学内容只有……三处改动，都经完整复核核对」✓（复系数与共轭形式见原报告 §3.11 附注，注 5.3 常数见原报告 §3.12，注 3.5 的两式与 $t_{jm}=(L^{-1})_{mj}$ 见原报告 O3SR-04 与 §4.3 的 `rev_indep1`；本人另行独立复核）；「已证结论无一削弱，未加入未证断言」基本准确——新加的非严格内容都有标注（$\Theta_{\rm bad}$ 括注引数值、注 6.2 为注记、探查不承重），§10「建议下一项研究任务」中「$\vert\mathcal P\vert\ge2$ 时单一轨道矩为零的集合严格大于 $\theta_{\mathsf V}$ 像」虽是文内未证的数学断言，但属建议且正确（§4.6）。处置文件 §1 对复核过程的叙述（工作区、哈希、MANIFEST、复跑 57.5 s、五个独立脚本及其结果、复核人自述的操作偏差）与原报告 §0–§4 逐项相符；第 1 位代理的经过无法从本工作区核实，但与其余记载不矛盾。处置文件 §3 关于摘录的三处改动属实（§4.4），关于「与正文 §1.4 一致」的一句因 O3SI-02 而不完全成立。

### 4.3 两份 README

两份 README 都只在顶部新增一个条目，旧文本原样保留为后缀（§2.2）。条目内容与正文、处置一致：状态「完整独立对抗复核 PASS（0／0／6 MINOR＋可选 1 均处置），最终增量复核待做」；范围「P={2}、σ=1/2、一切 λ>0、任意实 (ρ²,c)、两链」；定理 A (i)(ii)(iii) 的转述准确（(iii) 写明 $u\in V_{\{2\}}(c_{00})$、$u(x_0)\ne0$）；「放大判据不能排除的正是这一类」；观察 E 标 NUM、不承重；`route-c/proofs/README.md` 标「注 6.2（单素数推广，注记）」；「O3 partially_proved；正式 audit_twenty_seven 仍 OPEN」；「下一项研究由用户决定（推荐 (G)……提示词见处置 §5）」。小处：`README.md` 的「在 P={2} 无条件强化 A-NO-COMMUTATION 的强形式否定」比推论 D(e) 少了「在极大定义域层面」这一限定（O3SI-07）。

### 4.4 输入摘录

本人脚本 `inc_excerpts.py`、`inc_excerpts2.py`：

- 摘录的 29 条记录与 audit_twenty_seven 索引（911 条，无重复 ID）中的同名记录逐键逐值相同；`missing_records` 为空；
- 状态：THM 17、THM-COND 2、NUM 4、OPEN 5、CONJ 1，即原报告 §2.2 的 28 条加上 THM 的 C-PRIME2-INVERSE-GRAM-LIMIT；
- `index_sha256`、`zip_sha256` 与实测一致；6 个 91-SOURCES 行分别与第 189、190、191、192、195、203 行逐字相同；40 个 CLASSIC 稳定名与 91-SOURCES 的对称差为空；`sonin-weak-form.md` 第 52–124 行、`route-c/overview.md` 第 384 行与摘录逐字相同；
- 新增的 `revision` 字段如实说明了改动；改写后的 `note` 与正文 §1.4 的承重一致（CLASSIC-JacobiDeficiency 经 O2 引理 3.1(iv) 承担推论 D(d)；S-HERMITE-DEFICIENCY 只作阿基米德对照；两条 C-PRIME2 合起来给 $a_m/\alpha_m\to1$，只在 audit_seven）——只是它写了 A-GRAM／A-TAIL-DET 用于注 3.5，正文 §1.2、§1.4 却没有（O3SI-02）；
- 旧版摘录（sha256 `aa56e6eb…`）不在工作区，「原 28 条记录与其余字段逐字节不变」无法按字节复核；但这 28 条与索引逐键逐值相同，其余字段与语料逐字相同，内容上不变可以确认。`91-SOURCES_note` 仍写「section (12)-(14)」，属未改字段，无碍（O3SI-08）。

### 4.5 台账

逐项对照（§2.3 已确认改动范围）：

- **O3 任务。** `status: partially_proved` 不变 ✓。`resolved_scope` 追加「第四子命题」一段，与正文 §0 准确量词一致（$\mathcal P=\{2\}$、$\sigma=\frac12$、一切 $\lambda>0$、任意实 $\rho^2\ge0$、$c$、两链；(ii) 的 $a_i\in\mathbb C$；「其定义域归属未判定」；注 3.5 的系数表示；观察 E 为 NUM）✓。`remaining_gap` 写「(M1) 的模图截断来源已被严格排除（……定理 A，P={2}、σ=1/2；单素数情形见其注 6.2，注记）」「$\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 数值上不在 Dom(T_max) 中」「|P|≥2 的放大定理未做」✓。`next_action` 与处置 §5 一致 ✓。`full_audit_result` 换为 O3S 的结果，内容与处置表一致（其中把 O3SR-02(6) 记为已完成，见 O3SI-01）。`completed_subclaims` 新条目的 `status: reviewed`、`conditional_input: none`、`numerical_conjecture`（观察 E，NUM）准确；`decides` 的「(M1), natural source: negative」缺「for P={2}」（后半句的 (M2) 写了），见 O3SI-04。`full_scope_coverage.decision` 追加「for P={2}, sigma=1/2 …refuted…（fourth sub-claim; theta_V-images not decided, numerically negative）」，范围准确，「numerically negative」见 O3SI-05；`status: not_covered_conditional_only` 与 `formal_index_status_unchanged: OPEN` 不变，子问题 (i) 的覆盖不变 ✓。`z1_followups` 新增三条：第 7 条（A-NO-COMMUTATION 的 note）带「在极大定义域层面」✓，但括注「单素数逐字成立」未注「注记」；第 8 条的引文与范围有误；第 9 条准确（O3SI-04）。任务级 `incremental_audit_result` 仍是 O3C 的结果（O3SI-03）。
- **原目标 UNVER-C-PROLATE-REALIZATION。** `baseline_status: OPEN`、`local_resolution: partially_resolved` 不变 ✓；`local_resolution_note` 的子问题 (i) 部分追加的 O3S 一句带「（P={2}、σ=1/2、一切 λ>0：……；不改变子问题 (i) 的覆盖）」✓；子问题 (iii) 部分追加「(M1) 的模图截断来源已被排除，(M2) 的截断交换形式在 P={2} 不可能」——前半句未限定 $\mathcal P=\{2\}$，而所在句讲的是「(iii) 的 P≠∅ 部分」（O3SI-04）。
- **`local_research`。** 6 处改动（5 个子键改写、1 个列表追加）都正确：`current_subclaim` 为 O3S，`incremental_review: not_yet_run`（待回填），`previous_subclaims_this_task` 追加 O3C，`round_started_by` 与处置 §6 一致，`next_round_decided_by` 指向本次记录处置 §5；未改的 `full_review: PASS`、`current_subclaim_status: reviewed`、`current_task_status: partially_proved`、`formal_index_unchanged: true` 对本子命题仍正确 ✓。`next_task_reason` 的「what |P|>=2 needs is only …」见 O3SI-06。
- **`history`。** 新增第 81 条，前 80 条不变 ✓；内容与处置一致（含第 1 位代理中断的说明、57.5 s 复跑、摘录补记录），同样把 O3SR-02(6) 记为已完成（O3SI-01）。
- **其余。** `recommended_next_task: "O3"` 未改且正确；O4 任务条目、其余任务与原目标、`baseline`、`release`、`current_delivery` 均不变 ✓。

### 4.6 处置文件 §5 的推荐提示词

- **记录 ID。** 本人脚本 `inc_prompt_ids.py` 抽取提示词中的全部 26 个 ID：21 个在 audit_twenty_seven 索引中（A-CHAIN-IS-CCM24-27、A-GRAM-IS-INVERSE-MULTIPLIER、A-MOMENTS-LATTICE、C-ARCH-JACOBI、CCM24-ALG-N、CCM24-P2.4、CCM24-P4.5、CCM24-T1-S4、CCM24-T4.6、CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、S-SONIN-SEMILOCAL 为 THM，A-NO-COMMUTATION、A-WEAK-SONIN-PHASE 为 THM-COND，A-NV-NONLOCAL 为 NUM，UNVER-C-PROLATE-REALIZATION、UNVER-LIMIT-CIRCLE-EXTENSION、UNVER-NV-NONLOCAL-CERT、UNVER-PEETRE-LOCALITY 为 OPEN），5 个 CLASSIC 名在 91-SOURCES 中 ✓。提示词对 A-NO-COMMUTATION 标的「THM-COND」与索引一致 ✓。
- **对现状的概括。** 与上一轮（O3C 处置 §5）的提示词逐行比较（`inc_prompt_diff.py`）：O3U 一行未变；O3B、O3C、O4 三行压缩改写，内容与台账及各文件一致；新增的 O3S 一段与正文一致（字典、定理 A 三部分、「放大判据不能排除的正是这一类，其定义域归属未判定」、机制、单素数为注记、命题 B、C、7.1、观察 E 为 NUM）✓。小处：「1_{[−x_0,x_0]}u（u(x_0)≠0）」漏了 $u\in V_{\{2\}}(c_{00})$（README 有）（O3SI-07）。
- **候选 (G) 的技术描述。**
  - $E_Pg(x)=\sum_{n\in\mathbb N_{\mathcal P}}g(nx)$：$\ell_{\mathcal P}(s)=\prod_{p\in\mathcal P}(1-p^{-1/2}p^{is})^{-1}=\sum_{n\in\mathbb N_{\mathcal P}}n^{-1/2}n^{is}$（绝对收敛），由 (1)（$t=n$）$n^{-1/2}n^{is}Ug=U[g(n\cdot)]$，故在 $\sigma=\frac12$ 的字典下正确 ✓。
  - $\theta_{\mathsf V}=(E_P^*)^{-1}$：$m_{\mathsf V}=1/\overline{\ell_{\mathcal P}}$，$E_P^*=U^{-1}M_{\overline{\ell_{\mathcal P}}}U$，故 $(E_P^*)^{-1}=U^{-1}M_{m_{\mathsf V}}U=\theta_{\mathsf V}$ ✓；$x$ 图像中 $\theta_{\mathsf V}=\prod_{p\in\mathcal P}(1-p^{-1}D_{1/p})$，$D_{1/p}h=h(\cdot/p)$。
  - 「$\vert\mathcal P\vert\ge2$ 时单一轨道矩为零的集合严格大于 $\theta_{\mathsf V}$ 像」：把一个轨道类中的有限阶跃函数 $\sum c_{\mathbf a}\mathbf 1_{[-\mathbf p^{\mathbf a}x_*,\mathbf p^{\mathbf a}x_*]}$ 编码为 Laurent 多项式 $G=\sum c_{\mathbf a}\mathbf p^{\mathbf a}X^{\mathbf a}$（$X^{\mathbf a}=\prod_pX_p^{a_p}$），则 $(1-p^{-1}D_{1/p})$ 对应乘以 $(1-X_p)$，$\theta_{\mathsf V}$ 对应乘以 $\prod_p(1-X_p)$，轨道矩为 $x_*G(1,\dots,1)$。于是有限阶跃函数中的 $\theta_{\mathsf V}$ 像对应主理想 $(\prod_p(1-X_p))$，轨道矩为零对应极大理想 $(X_p-1)_{p}$。$\vert\mathcal P\vert=1$ 时二者相同（即定理 A(ii) 的逆向刻画）；$\vert\mathcal P\vert\ge2$ 时例如 $1-X_2$ 在后者而不在前者（在 $X_3=1$ 处不为零），故严格大于 ✓。
  - 提示词正文对 $\vert\mathcal P\vert\ge2$ 的困难列了近拷贝的间隙控制与「重做远拷贝与链投影（Fourier 侧波包的避让）的估计」，准确；但处置 §5 的理由与台账 `next_task_reason` 说所缺的「只是」间隙控制与阶跃刻画，略去了原报告 §6.4 点明的 Fourier 侧避让（每个 $K$ 重选 $\theta_*$ 并控制其离开 $\Theta_{\rm bad}$ 的距离）（O3SI-06，可选）。
  - (θ) 的「由命题 7.1，等价于 $[N,T^{\mathsf T}]b^\infty\in\ell^2$」以阿基米德规范为前提（命题 7.1 末句）；O2 的 $W$ 本来就取 O2 (2) 的这组参数，所以在提示词的语境中成立，加注更清楚（O3SI-07，可选）。
- **约束。** 与上一轮提示词逐字相同的约束段落包括：只存仓库根目录 Library、本地保存、暂不提交；不改正式语料、不运行 session_open.py、不分配 rev、不提交、不推送、不创建 PR；剩余计划完成并复核后再统一入库和推送；每用户回合至多三位代理、每位一次任务、专属只读副本；完成一个子命题及独立复核后停止、实质修改后做增量复核；结束时直接在聊天发送下一项研究提示词。方法要求新增「适用路线不足三条时说明原因，不凑数」（来自共同执行规则）与「只对部分 P 或部分阶跃组合成立」的弱接口示例。与 `records/local-materials.md` 共同执行规则、`handoff/HANDOFF.md` 及用户的长期要求一致 ✓。

### 4.7 与完整复核结论的一致性；有无夸大

处置后的全部材料都与完整复核的结论一致：O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`；$\theta_{\mathsf V}$ 像的定义域归属未判定，观察 E 只是 `NUM`；单素数推广只是注记；$\vert\mathcal P\vert\ge2$、$\sigma\ne\frac12$ 未做；子问题 (i) 的覆盖不变（正文 §0、§10，台账 `full_scope_coverage`、原目标说明都如此写）。没有状态升级或结论扩大。需要收紧的只是台账中几处范围限定与引文（O3SI-04）与数值提示的推广措辞（O3SI-05），都是局部文字。

## §5 发现

没有 BLOCKER，没有 MAJOR。MINOR 4 条（O3SI-01–O3SI-04），可选 3 条（O3SI-05–O3SI-07），信息 1 条（O3SI-08）。

### O3SI-01（MINOR）O3SR-02(6) 未执行完：§10 仍有一处「O1 §(12)–(14)」

**位置：** 正文第 365 行（§10 路线 audit_three「输入」）；处置文件 §2 的 O3SR-02 行第 (6) 项；台账 `tasks[O3].full_audit_result`、`completed_subclaims[3].full_audit_result` 与 `history[80]`（均写「O1 section 4.1 (12)-(14)」为已处置）。

**问题：** 处置称「四处『O1 §(12)–(14)』统一为『O1 §4.1 的 (12)–(14)』」，实际只改了第 77、106、213 行；第 365 行仍为「Hermite 代数（O1 §(12)–(14)）」，即原报告所列的冻结稿第 360 行。

**建议的修正：** 第 365 行改为「Hermite 代数（O1 §4.1 的 (12)–(14)）」。纯写法，不影响任何结论。

### O3SI-02（MINOR）注 3.5 新引用的两条记录未同步到 §1.2、§1.4

**位置：** 正文第 84 行（§1.2）、第 115 行（§1.4）；对照第 201 行（注 3.5）、摘录 `note`、处置文件 §3。

**问题：** 注 3.5 写「与 A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 的 Cholesky 结构一致，只作计算，不承重」；第 84 行仍说二者「只在路线比较 audit_two 与 §7 的解释中出现」，第 115 行的用途栏只写「路线 audit_two」。处置后的摘录 `note` 已写「only in route audit_two, section 7 (interpretation) and Remark 3.5」，处置文件 §3 又称改写 `note` 是为了与正文 §1.4 一致——正文没有跟上。承重（否）不受影响。（第 84 行原本也未列 audit_six 与 §10 audit_two 中的引用，原报告 §2.3 已记，不另列。）

**建议的修正：** 第 84 行改为「只在路线比较 audit_two、§7 的解释与注 3.5（$t_{jm}$ 的 Cholesky 计算，只作计算）中出现；命题 7.1 的证明与注 3.5 的推导都不用它们」；第 115 行用途栏改为「路线 audit_two；注 3.5（只作计算）」，承重仍为「否」。

### O3SI-03（MINOR）任务级 `incremental_audit_result` 与 `full_audit_result` 错配（同一问题第三次出现）

**位置：** 台账 `tasks[O3].incremental_audit_result` 与 `tasks[O3].full_audit_result`；处置文件（未申报）；作者预增量校验的 `o3_task_incremental_result_is_this_round: false`。

**问题：** 任务级 `full_audit_result` 已换为 O3S 的结果，任务级 `incremental_audit_result` 仍是 O3C 的「PASS; BLOCKER 0 / MAJOR 0 / MINOR 3 (O3CI-01..O3CI-03) …」。只读任务级字段的人会把二者配对，误以为 O3S 的增量复核已 PASS。同一问题在 O3B 轮（O3BI-06）与 O3C 轮（O3CI-03）都被列为 MINOR，O3BI-06 还建议回填前可先写过渡值、同时申报回填清单；本次记录作者校验以 `o3_task_incremental_result_is_this_round: false` 记下了这一点，但台账与处置文件都没有标注。

**建议的修正：** 回填本增量复核结果时同步改写任务级 `incremental_audit_result`，并在 `completed_subclaims[3]` 补 `incremental_audit_file`、`incremental_audit_result`；若回填前台账要单独保存，先写过渡值（例如 "pending (O3-SEMILOCAL-TRUNCATION-OBSTRUCTION); O3C result in completed_subclaims[2]"），并在处置文件中申报台账的待回填项（此字段与 `local_research.incremental_review`）。

### O3SI-04（MINOR）台账中几处范围限定与引文

**位置：** `tasks[O3].z1_followups` 第 8、7 条；`original_goals[2].local_resolution_note` 的子问题 (iii) 部分；`tasks[O3].completed_subclaims[3].decides`。

**问题：**
- (a) z1_followups 第 8 条：「O3-LC-BOUNDARY-DATA §8.2 (M1) 中『自然来源是 A-CHAIN-IS-CCM24-27 的模图……其相容性未证』拟改为『已被否定』；拟在 A-CHAIN-IS-CCM24-27 的 note 中登记：模图截断向量不在半局部链的极大定义域中，膨胀放大判据不能排除的有限阶跃数据恰为 θ_V 像」。引文不是原文：O3B §8.2 原文为「自然来源是 A-CHAIN-IS-CCM24-27（THM）的模图：……」，「其相容性未证」只在 O3B §0 第 8 条（O3B 第 31 行）——这正是处置在正文第 75 行已改正的拼接。更要紧的是范围：O3B 的 (M1) 是对一般 $\mathcal P\ne\varnothing$、$\sigma=\frac12$ 写的，A-CHAIN-IS-CCM24-27 也是一般有限 $\mathsf V$ 的记录，而定理 A 只证 $\mathcal P=\{2\}$；两处拟写的文字都未限定 $\mathcal P=\{2\}$。后一句在 $\vert\mathcal P\vert\ge2$ 时没有依据——那时单一轨道矩为零的集合严格大于 $\theta_{\mathsf V}$ 像（§4.6；处置 §5 自己也这样写），其余部分是否被排除正是候选 (G) 待判定的问题。按字面在 Z1 执行会扩大结论。
- (b) 原目标说明的子问题 (iii) 部分：「(iii) 的 P≠∅ 部分（需指定实现，缺 (M1)–(M4)；(M1) 的模图截断来源已被排除，(M2) 的截断交换形式在 P={2} 不可能）未解」——(M1) 半句未限定 $\mathcal P=\{2\}$，置于「P≠∅ 部分」中易读成一般 $\mathcal P$。
- (c) `completed_subclaims[3].decides`：「(M1), natural source: negative (…); (M2) … impossible for P={2}」——前半同样缺「for P={2}」（该条目的 `scope` 字段已限定，故只是字面不对称）。
- (d) z1_followups 第 7 条括注「单素数逐字成立」未注「注记」，而该条拟「作为本地 reviewed 定理登记」；正文注 6.2 明言单素数推广不列入结论。

这些都只是台账文字；正文、README、`resolved_scope`、`remaining_gap`、`full_scope_coverage` 的限定都正确，没有状态字段被改动。

**建议的修正：** (a) 改为「O3-LC-BOUNDARY-DATA §8.2 (M1) 的『σ=1/2 时的自然来源是 A-CHAIN-IS-CCM24-27（THM）的模图……』（§0 第 8 条概括为『其相容性未证』）拟补注：对 P={2}（σ=1/2）已被否定（O3S 定理 A），|P|≥2 未判定；拟在 A-CHAIN-IS-CCM24-27 的 note 中登记（P={2}）：……膨胀放大判据不能排除的有限阶跃数据恰为 θ_V 像」；(b) 改为「(M1) 的模图截断来源在 P={2} 已被排除」；(c) 改为「(M1), natural source, for P={2}: negative」；(d) 改为「单素数逐字成立（注 6.2，注记，不在登记范围内）」或删去该括注。

### O3SI-05（可选）数值提示的推广措辞

**位置：** 正文第 32 行（推论 D(c)）与第 319 行（§8）的括注；台账 `tasks[O3].full_scope_coverage.decision`。

**问题：** 括注「（观察 E 的数值提示不在）」的主语是整类 $\theta_{\mathsf V}$ 像，而观察 E 只算了 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$（$\lambda=1$）；台账「theta_V-images not decided, numerically negative」同此。不是严格断言，§7 的读法也指向同一倾向，但字面比证据宽。

**建议的修正：** 改为「（观察 E 的数值提示其中的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 不在）」；台账改为「theta_V(1_[-lambda,lambda]) numerically negative」。

### O3SI-06（可选）候选 (G) 的理由措辞

**位置：** 处置文件 §5 理由第 4 条；台账 `local_research.next_task_reason`；正文第 396 行（§10「建议下一项研究任务」）。

**问题：** 处置 §5 说 $\vert\mathcal P\vert\ge2$「所缺的只是 $\mathcal P$-单位膨胀点的间隙控制（CLASSIC-BakerLinearForms 已入单）与秩 $\vert\mathcal P\vert$ 格上的阶跃刻画」，台账写「what |P|>=2 needs is only …」，略去了原报告 §6.4 点明的 Fourier 侧波包避让（每个 $K$ 重选 $\theta_*$ 并控制其离开 $\Theta_{\rm bad}$ 的距离；$\nu_0$ 小时起始很慢）。提示词正文列了这一项，所以只是理由偏乐观。第 396 行「（注 6.2：$\mathcal P$-单位膨胀点的间隙可由 CLASSIC-BakerLinearForms 控制……）」把注 6.2 的「这需要 Baker 型下界（CLASSIC-BakerLinearForms）或改用更窄的波包；本文件不做」读成了可行性断言。

**建议的修正：** 「只是」改为「主要是」并补「Fourier 侧波包的避让」；第 396 行改为「（注 6.2：近处拷贝的分离需要 $\mathcal P$-单位间隙的下界，例如 CLASSIC-BakerLinearForms，或更窄的波包……）」。

### O3SI-07（可选）几处小措辞

1. 第 7 行「二者只在路线比较与 §10 中引用」：O3U 还在 §1.2（第 75 行）与 §1.4 引用；可改为与第 107 行一致的「只在 §1.2、§1.4、路线比较与 §10 中引用」。
2. 第 130 行 audit_one 的参数损失「无（若输入可得，可对一切 $x_0$ 作判定）」：判定还要求渐近足够精确，可写「若输入可得且足够精确」。
3. `README.md` 新条目与台账 `completed_subclaims[3].scope` 的「在 P={2} 无条件强化 A-NO-COMMUTATION 的强形式否定」比推论 D(e) 少了「在极大定义域层面」；这一限定把本文的交换概念与该记录 Lemma C 的核／分布意义区分开（原报告 §3.12），宜补上。
4. 第 341 行「完整复核以 Gram–Cholesky 数据独立复算，结果一致」：峰位一致，相对高度依窗口而异（复核人 $[0.6,1.4]$ Hann 窗下 $\approx571$ 峰为 $0.57$）；可写「峰位一致」。
5. 处置文件 §5 提示词的现状中「1_{[−x_0,x_0]}u（u(x_0)≠0）」漏了 $u\in V_{\{2\}}(c_{00})$；(θ) 的「等价于 [N,T^T]b^∞∈ℓ²」可注「（O2 (2) 的参数；命题 7.1 末句）」。

### O3SI-08（信息）不要求改动的说明

1. 待回填项：台账 `local_research.incremental_review: "not_yet_run"` 与 O3S 子命题条目尚无 `incremental_audit_*` 字段，都是预期状态，与处置文件 §4、正文第 3、404 行、两份 README 新条目的「最终增量复核待做」同属回填项；其余位置没有占位。`completed_subclaims[3].status` 与 `current_subclaim_status` 在增量复核前已写 `reviewed`，与 O3C 轮的做法相同。作者校验的 `pending_markers_left: 5`（正文 2、处置第 3 行、README 各 1）没有计入处置文件 §4 的「（复核进行中，结果回填于此。）」与台账的 `not_yet_run`，回填后的最终校验宜一并计入。
2. 正文第 104 行（§1.4 O3B 行）增补的「引理 D4 与注 5.2 承担推论 D(d)」未在处置表中逐项写出，内容准确，属 O3SR-02 的承载补正。
3. 摘录的 `91-SOURCES_note` 仍写「section (12)-(14)」，属未改字段，无碍。
4. 第 396 行「$\vert\mathcal P\vert\ge2$ 时……单一轨道矩为零的集合严格大于 $\theta_{\mathsf V}$ 像」是文内未证的断言，但属建议且正确（§4.6）。
5. 第 1 位代理因服务限额中断的经过无法从本工作区核实，与原报告及处置文件的其余记载不矛盾。
6. `author-probe/probe_fix.py` 在本人环境中只需 3.4 s（任务说明称约需数分钟），输出与正文所引逐字一致；作者证据脚本复跑 64.3 s，输出与库内逐字节一致。
7. `recommended_next_task` 仍为 "O3"，未改，正确。

## §6 结论与建议

**结论。** 处置后的 O3S 正文在数学上与完整复核所认可的冻结稿相同（结论、式号、证明步骤不变；三处经复核核对的数学改动——定理 A(ii) 的复系数与共轭形式、注 5.3 的常数、注 3.5 的系数表示——本人逐一独立复核无误）。七条复核意见与 A-01 都得到充分而准确的处置。整体 **PASS**（BLOCKER 0／MAJOR 0／MINOR 4／可选 3／信息 1），**不需要再做增量复核**。

**建议（由处置人按 Library 惯例办理，不改数学内容）：**
1. O3SI-01：正文第 365 行改为「O1 §4.1 的 (12)–(14)」。
2. O3SI-02：正文第 84、115 行补注 3.5 的用途（「只作计算」，承重仍为否）。
3. O3SI-03：回填本报告结果时同步任务级 `incremental_audit_result` 与 `completed_subclaims[3]` 的增量复核字段（或先写过渡值），并申报台账中的待回填项。
4. O3SI-04：台账 z1_followups 第 7、8 条、原目标说明子问题 (iii) 部分与 `decides` 补「P={2}」限定；第 8 条的引文改为 O3B 原文（并注明「其相容性未证」出自 O3B §0 第 8 条）。
5. 可选：O3SI-05（数值提示限于 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$）、O3SI-06（候选 (G) 理由中的「只是」与对注 6.2 的转述）、O3SI-07（五处小措辞）。
6. 回填时把本报告与本人脚本的 sha256 记入处置文件 §4 与台账；正文第 3、404 行、处置文件第 3 行与 §4、两份 README 新条目、`local_research.incremental_review` 一并更新。

处置文件 §5 的推荐提示词（候选 (G)）可以使用；若采纳 O3SI-06、O3SI-07 第 5 项，只需改其理由一句与现状、(θ) 各一处括注。

**本人文件清单（`/home/user/work/o3d-review/incremental-scratch/`；本报告自身的 sha256 见最终回复）。** 全部以 `python3 -I` 运行，stderr 均为空。

| 文件 | 说明 | sha256 |
|---|---|---|
| `scripts/inc_diff.py` | 冻结稿与处置后正文的行级＋行内差异 | `b52b6f7cb5e9cbd63961d054ac8be59d2ca7d13b026f88de53b4435813aab588` |
| `out/inc_diff.out.txt` | 其输出（36 块，39＋56 行） | `06df7b8671f0286611425381e64de0d35f06f72ff0ae3e0767e473aee914a845` |
| `scripts/inc_scope.py` | 快照对轮前清单、元数据解码、README 后缀 | `e572d8f4cafa8b0bba8f481a33c90f09ed3ac3d44ee73f2217b26cfd344465e6` |
| `out/inc_scope.out.txt` | 其输出 | `47eab7f69ec987bbd121bce2d9171b8b70016c37851344e107f5ad4da2859bcd` |
| `out/prior-README.md`、`out/prior-proofs__README.md`、`out/prior-route-c-progress.json` | 由 prior-metadata 解码的轮前副本 | `68aaac61…999873`、`a13e8425…0f313`、`3ab7c014…2b5c1` |
| `scripts/inc_ledger.py` | 台账结构化比较 | `98aeda662c1157563507cd33c216b5f0a71069e5b783a9284ea2bf6ba61f22d6` |
| `out/inc_ledger.out.txt` | 其输出（29 处差异） | `71fa7465345b46915950286776f7040f41912b59b61f392a027dba437f94479f` |
| `scripts/inc_excerpts.py` | 摘录 29 条记录对 audit_twenty_seven 索引 | `5ca456c0be9f8ca58c8d03633e113d000aab8679119d11027c048a6b305d3a6e` |
| `out/inc_excerpts.out.txt` | 其输出 | `137b83021c1fb4124b446c043bc0197c4ca60663e2443df77b37714027e0b8a4` |
| `scripts/inc_excerpts2.py` | 摘录其余字段对语料 | `792381ac0cd7ad3fc7fca94e950deb51389306ab57fdcc31c4b18aae44f5e292` |
| `out/inc_excerpts2.out.txt` | 其输出 | `cc9fe3763adf9c7c351feb02549702aebe218700cff80f6d5d70a58ef9182286` |
| `scripts/inc_quote.py` | O3B 引文逐字核对 | `5b9fe7768747d2e4c65cc16e744b33b78a641281b7eb416ea94c385b8337cc52` |
| `out/inc_quote.out.txt` | 其输出 | `3a7825844ea18e7480c2f2a86e6c547831111724c62652f93c9a85eb89d487ad` |
| `scripts/inc_pipes.py` | 表格行内数学式的裸竖线检索 | `37eb3f1fc60c2dcc6d8abba30760d664af5d6e40ee54d284b61521150ac217ff` |
| `out/inc_pipes.out.txt` | 其输出（处置后 0；冻结稿 11 段） | `11bba1d3f7cf9def86ae307400d9886c4a05f12e8427280e3f1f2c3075215704` |
| `scripts/inc_note35.py` | 注 3.5 两式与 Cholesky 的独立数值核验；O3SR-01 符号 | `a07ba26591ac09115b3945a7dc2bd73638a1601244469d1055bbe4ca796ad26f` |
| `out/inc_note35.out.txt` | 其输出（6.3 s） | `766d9fa9dca760de5390b9d5f5226e53eb82d43957c19681dd699d2b999d1cdc` |
| `scripts/inc_prompt_ids.py` | 提示词记录 ID 对索引与 91-SOURCES | `677a388429da2b16222278d8bdf9bdad67859f8164093105494e0f98ecc20312` |
| `out/inc_prompt_ids.out.txt` | 其输出（26 个，全部存在） | `fb58e9d07531b438b44763b85b5248cbce9d7d8ed370e89fecada048a28f4274` |
| `scripts/inc_prompt_diff.py` | 本次记录与上一轮提示词逐行比较 | `b608a17914420272448bbf70a36d85c1209127d417001a4452b8c58fe9ae66b0` |
| `out/inc_prompt_diff.out.txt` | 其输出 | `7ed8b5a42a125a16c68b61e7742cb97b59426208784fe563154300c4427aa00c` |
| `scripts/run_with_path.py` | 启动器：把草稿区副本目录加入 `sys.path` 后运行作者探查脚本 | `42c22c5e428371ba4ae275d8af35db620589b7c1d693aa97dd994ecb82ae00fc` |
| `rerun/stv-check/route-c-o3-stv-check.py` | 作者证据脚本副本 | `9d91b42e3d0f437db39041558850e82289e5cdb92d36bb0b8c246713713e4efc` |
| `rerun/stv-check/rerun-route-c-o3-stv-check.out.txt` | 复跑输出（与库内逐字节一致） | `ab956e932f9172b39d2c408634ae820449e56fa81e3bc0bb673cb70912471c98` |
| `rerun/stv-check/rerun-time.txt` | 复跑用时（64.3 s） | `2b1a541981f929cfc173a56952b2f82e79c7ef02e2f13b9ad77192f92231a094` |
| `rerun/author-probe/{explore1,explore2,explore3,probe_fix}.py` | 作者探查脚本副本（与 `author-probe/` 相同） | `9b931e8b…`、`57695cdc…`、`fc0fea45…`、`c96f62f7…` |
| `rerun/author-probe/explore3.out.txt` | 原探查复跑输出（11.3 s） | `7f697395595f313e4e6c143a136db8c21cac78530786511f8b8867a9f338bd71` |
| `rerun/author-probe/probe_fix.out.txt` | 局部极大复算输出（3.4 s） | `3e09dbbe690029dfd509289a5ed857ba1d452eeab469da5571297cea2792b5ec` |

另有各脚本的 `.err.txt`（均为空文件，sha256 `e3b0c442…b855`）与探查的计时文件。复跑时首次误用了环境中不存在的 `/usr/bin/time`，所得空输出已删除并以 shell 计时重跑；导入作者模块产生的 `__pycache__` 已从草稿区删除。以上均只发生在本人草稿区。
