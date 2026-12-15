# Route C · O3C（规范边界参数）完整复核后文字处置的最终独立增量复核报告

被审本地子命题：O3-CANONICAL-BOUNDARY-PARAMETER（O3 第三子命题，下称 O3C）完整独立对抗复核（PASS，0／0／6 MINOR＋可选 1，O3CR-01…O3CR-07）之后的纯文字处置（另含作者自查 A-01…A-03）。正式基线 audit_twenty_seven 不变。本报告只做复核，不修改任何被审文件，不开展新研究。

## 0. 被审对象、哈希、复核方式与操作边界

### 0.1 被审对象与哈希（本复核人以 `sha256sum` 实测）

任务给定的四个值（正文、冻结稿、原报告、处置文件前缀）全部一致。其余各值与完整复核原报告或作者 `preincremental-validation.json` 的 `post_disposition_sha256` 所记一致；校验文件本身的哈希按其 `self_hash_note` 不自记。

| 文件（相对 `incremental-review/`） | 实测 sha256 | 备注 |
|---|---|---|
| `library/proofs/route-c-o3-canonical-boundary-parameter.md` | `335091fe5dbf5ae985c8f2885d19f576d5b3b0dc86ff9f7f77c8cc772f952116` | 处置后正文，613 个换行符，79 105 字节 |
| `library/evidence/route-c-o3-cbp-audited-draft.md` | `205a86e0b3be95a406bf28a8a5e8f1716c88e3faef421638d1bae7c136e08d5f` | 冻结稿，608 个换行符，74 023 字节 |
| `library/reviews/route-c-o3-cbp-adversarial-review.md` | `2f78113ceecdccca223a38e81ffc160e66829fdea94d8c59c2fc7156b47a0fb5` | 完整复核原报告 |
| `library/reviews/route-c-o3-cbp-review-disposition.md` | `514f2ec2fa96d90a387c6b98532f4ea30507e41f318ca00a0b6e7fc3a9ad5e21` | 处置文件（给定前缀 `514f2ec2…` 一致） |
| `library/README.md` | `e820758d87ee32d9b8aaf1018b7dee0a283f3ed7ccfb0e7b3dc79518810e0d43` | 轮前 `824ecbfb…` |
| `library/proofs/README.md` | `8f27f94834c508984c9c999709a17129bf4f7aa8d14db3ff8b177e7857768a1f` | 轮前 `575bf932…` |
| `library/route-c-progress.json` | `48bdee50a524604f6b78932ab39f6bae092151d35b11518b3ad84803ec4bb120` | 轮前 `30c310b3…` |
| `library/evidence/route-c-o3-cbp-check.py` ／ `.out.txt` | `5519439b…cf02fe` ／ `562b817e4d0e09774fbfdb6dac3f7733f9e6ac2e06d487323e16f35e0c0ba593` | 与完整复核所记一致 |
| `library/evidence/route-c-o3-cbp-input-excerpts.json` | `c03e2e9e915849d21d24ab98295e8fbb999eb74378704ece545c54aa5d3a2d18` | |
| `library/evidence/route-c-o3-cbp-prior-artifacts.json` | `9bd4329ab07fd60843fb06fac97b527de82ace610221388ca6d620b2139e6038` | 轮前 428 条 |
| `library/evidence/route-c-o3-cbp-prior-metadata.json` | `6ebef9f3e22cf707d6f7bf65760a4fe719becb9bf0c2904fb3740843d557ed6e` | 轮前三个元数据文件的 base64 副本 |
| `library/evidence/route-c-o3-cbp-preincremental-validation.json` | `0e5784726b03a9d5e0d44fa246e27fe1ac87b4cdf5f3d129347fa9240c2d57d9` | 作者机械校验，`result: PASS` |
| `NCG-RH-audit_twenty_seven.zip` | `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e` | 与完整复核所记一致 |
| `git-head.txt` | `da86ba1b812b5fc770e22197dfd179e31b294cc0` | status 中三份元数据为 `M`，O1–O4 与本次记录文件为 `??`（只写 Library、未提交） |

### 0.2 复核方式

1. **差异与范围（机械，本复核人自写脚本，均以 `python3 -I` 在草稿区运行、以路径参数只读工作区文件）：**
   - `inc_diff_proof.py`、`inc_diff_fulllines.py`：`difflib.SequenceMatcher(autojunk=False)` 的逐行与行内字符差异，并整行打印每一处改动；
   - `inc_tags_check.py`：式号 `\tag{}`、显示公式块、标题、加粗标注的定理类条目在两稿间的对照；
   - `inc_scope_check.py`：轮前 428 条清单对快照逐条比对；轮前元数据 base64 解码与哈希核对（解码副本存草稿区 `prior__*`）；两份 README 的旧文本是否为新文本的后缀；台账顶层结构比对；
   - `inc_json_detail.py`、`inc_json_fields.py`、`inc_goal_lists.py`：台账逐字段差异（O3 任务、原目标、`local_research`、history），O3／O4 任务条目、子命题条目与 `local_research` 的全部字段，以及各文件列表是否只在末尾追加；
   - `inc_records.py`：从 audit_twenty_seven 的 `records/audit_thirty/records.jsonl` 读取记录（只读数据，不执行语料中任何脚本）；`inc_prompt_ids.py`：处置文件 §5 提示词所列记录 ID 是否都在 audit_twenty_seven 索引中；`inc_prompt_compare.py`：该提示词的末段约束与方法要求同上一轮提示词（O4 处置 §5）的对照；
   - `inc_sym_checks.py`：sympy／数值抽查（attempt 文件系数与链系数逐项相等、引理 5.4 第 1 步的控制级数、若干常数、(11) 的等价、精确 $N_k$ 的个数）。
2. **数学：** 逐处在上下文中通读全部改动行，并对处置触及的数学陈述（注 8.1(c)、P3、推论 C(i) 的集合、§0 第 4 条、引理 5.4 第 1 步、(11)、注 5.6、[O] 的预言等）独立手推。
3. **证据：** 作者脚本复制到草稿区（`author-route-c-o3-cbp-check.py`，sha256 与库内相同），以 `python3 -I` 原样复跑：用时 71.7 秒，stderr 为空，输出 `rerun-route-c-o3-cbp-check.out.txt` 的 sha256 为 `562b817e…a593`，与库内输出**逐字节一致**（`cmp`）。环境：Python 3.13.16，numpy 2.5.3，sympy 1.14.0，mpmath 1.3.0。
4. **惯例对照：** 读取 O3B、O4 两轮的增量复核与处置（同类过渡状态的先例，见 §5）。

### 0.3 操作边界（遵守情况，偏差如实列出）

除下文所述的一次误写（已移入草稿区）外，只在 `/home/user/work/o3c-review/incremental-scratch/` 写文件；未写 `/home/user/RH` 与工作区其它任何位置；未做任何 git 操作；未运行 session_open.py；未联网；未分配 rev；未改正式语料；`input-corpus/` 中的脚本一律未执行，只作数据读取；所有 Python 均以 `python3 -I` 运行。如实说明三类与「脚本放在草稿区、以路径参数读取」字面要求的偏差（均为只读或只改本人文件，且都加了 `-I`，当前目录不进入模块搜索路径）：
- 复核初期有四次以 `python3 -I -c` 运行的一行式只读检查（代码不在草稿区的文件中），当前目录分别为 `library/evidence/` 与 `library/`（Library 快照，不是语料目录）：查看 prior-artifacts／prior-metadata 的 JSON 结构（两次）、打印预增量校验 JSON、打印两份 README 新增的前缀。没有写任何文件。
- 一次以 `python3 -I -`（当前目录为本人草稿区）运行的补丁，只修正本人脚本 `inc_diff_proof.py` 中换行计数的转义错误，未读取工作区或语料；补丁代码另存为 `inc_patch1_diffscript_nl.py` 备查。
- 一次 `python3 -I -c` 打印依赖库版本，以及一次误输入的空 `python3 -I -`（程序为空，什么也没执行），当前目录都是本人草稿区。

此后全部检查均以草稿区中的脚本文件运行。

另有一处写位置的偏差：收尾核对 §0.4 表格时，一次 shell 重定向误把一个临时文件写到会话临时目录（`/tmp/claude-0/…/scratchpad/t04.sha`）。该文件只含从本报告 §0.4 提取的 34 行「哈希 文件名」，不含工作区或语料内容。随即把它移入本人草稿区（`inc_table04.sha`，用它以 `sha256sum -c` 核对了 §0.4 的 34 个哈希，全部 OK），并确认原处已无该文件。未触及工作区、`/home/user/RH` 或该临时目录中的其它文件。

本任务只有本复核人一位，未派生其它代理。

### 0.4 草稿区文件（`/home/user/work/o3c-review/incremental-scratch/`）

本报告自身不列入（其哈希见最终回复）。全部脚本均以 `python3 -I` 运行。

| 文件 | sha256 | 说明 |
|---|---|---|
| `inc_diff_proof.py` | `7c08abb9fc967f6db783b4b077f95f174a647a741c0902037dfe7ea1596c2b32` | 逐行与行内差异（difflib，autojunk=False） |
| `inc_diff_proof.out.txt` | `4e15c50e5d2a5ee5626a57d5fd17db21c78849a6948e99eea8e5ec4eb553f57c` | 上者输出；stderr 为空 |
| `inc_diff_fulllines.py` | `3d80b5a07b991f4a6472edea31a342735ce13e03d0dbd47c7bed20e83d923c8d` | 整行打印 28 个差异块 |
| `inc_diff_fulllines.out.txt` | `5f413c3888a87d92621dafde50d1e8177e3d8e6c54d9641f7e24b1bfb67ae0a3` | 上者输出；stderr 为空 |
| `inc_patch1_diffscript_nl.py` | `4c4f7f3bdd5f37f219c7bfdae25efa36230127217cd1ce31df4127c89287e436` | §0.3 所述补丁的存档（已执行一次，不再执行） |
| `inc_tags_check.py` | `86a95ffcea7eee7f78a9dd65bd9a862383b12472a74377a9d44db6f19d24f0eb` | 式号、显示公式块、标题、定理类条目 |
| `inc_tags_check.out.txt` | `16b52d9533fec4d820c7cf1e8c6704c60895708c2688768f25203de2590de862` | 上者输出 |
| `inc_scope_check.py` | `eac180632318cc5124848927e6c3e45e8fbfdc2da4494df1fb2971c3afb51996` | 范围、元数据解码、README 后缀、台账顶层 |
| `inc_scope_check.out.txt` | `c1e6fff9bfbb5c31bc9968ce006cd593c694816cd219e3b3a93cbcb8236d2a23` | 上者输出；stderr 为空 |
| `prior__README.md` | `824ecbfb3bfba9959841ff8ce46e77922b77acb6e57ecb3e73a8f64c2ccccad7` | 由 prior-metadata.json 解码的轮前副本 |
| `prior__proofs__README.md` | `575bf9324b2f52d00b8e1417a58f539e2b6404d5891c28e8f36e0aa85a760bef` | 同上 |
| `prior__route-c-progress.json` | `30c310b3eb181843c7aa7b464011c1d6088cee7b22f82497da66683007407fa5` | 同上 |
| `inc_json_detail.py` | `513980a49708b5f78abe9fd550a48a7f4b03611df25ed7fc04871c676eef50b5` | 台账逐字段差异 |
| `inc_json_detail.out.txt` | `40a4c123599870f1570a3d17e50bea8a38934c4daaef7eb1e67b4638ced418d1` | 上者输出；stderr 为空 |
| `inc_json_fields.py` | `038637419ff8f37479c02d0a4438eac018ad2bf6f27d9d0da823ece41ae6d871` | O3／O4 条目与 local_research 的全部字段 |
| `inc_json_fields.out.txt` | `edff003e348ad96a7fa7ecf70eb53d32ec6770b368707bab95cb756ea5ae7714` | 上者输出 |
| `inc_goal_lists.py` | `05ce478184c39645b902f1703125723972af414c5a71ece268a6db08f41c5981` | 文件列表的前缀保持 |
| `inc_goal_lists.out.txt` | `4e639caa2401792b78e21d527af142c0f362d488e72fca57b7665dd9fedd05ac` | 上者输出 |
| `inc_records.py` | `980645b2c6bc1a16947d3a523a3326caba3bb97520d2a04b89dd064c5b855ea8` | 读取 audit_twenty_seven 索引记录（只读数据） |
| `inc_records.out.txt` | `505210f66d79d73673019ed9af1994cbfc99f6d4343631de39de952f8804e24b` | A-CHAIN-BOUNDARY-PHASE、UNVER-C-PROLATE-REALIZATION |
| `inc_records2.out.txt` | `925e249feee945ca784d6cd6153fd1aac83a98fb41ef40961b497373f3c7dbb6` | CCM24-T4.6、CCM24-P4.5、A-CHAIN-IS-CCM24-27、CCM24-P2.4、CCM24-ALG-N |
| `inc_prompt_ids.py` | `f229ccb624ee70cf651b630d9b02cd9a66b2b97e561c863689161a52baad4333` | 提示词记录 ID 对 audit_twenty_seven 索引与 91-SOURCES |
| `inc_prompt_ids.out.txt` | `bbf4bedccb976ff491a23e921e500bddbb05141b10a4081934bdcf86968ddfd7` | 上者输出 |
| `inc_prompt_compare.py` | `686e3658ccf7c43835e55ff8d6292bef544010805860be6ec2b693d88c8b6acf` | 提示词末段约束与方法要求的对照 |
| `inc_prompt_compare.out.txt` | `b39245d2c4df8afcc5200276e6353a216dcb0c62dc8697b50d57878f5b03010f` | 上者输出 |
| `inc_sym_checks.py` | `d26cdf25579b4e9d3f42597aa57079044a8bb539eb74e5e691a731fc9791a11e` | sympy／数值抽查 |
| `inc_sym_checks.out.txt` | `10fef94eb559f6a53f59939471708b7ea8d82e07b8c324f0cc7611a5bbec1ea5` | 上者输出 |
| `inc_make_filetable.py` | `519aa8ffdc3c3b26e410dd7e97b29840bcf76c473cd3d4d4c29eef38a5191475` | 生成本表（本脚本） |
| `inc_report_lint.py` | `f0790d90ec0f5352fced21c414ac51645a0fb2c376ae3609eacc3a12a85b3472` | 本报告的 Markdown／公式检查 |
| `inc_patch2_filetable_rows.py` | `bbc3fc549b92852d1bc7c27f5fac3fd7e6955aa4fd1ea8b5261a0d6f9427134f` | 给本表加行的补丁（存档） |
| `author-route-c-o3-cbp-check.py` | `5519439b1cb988c62c2e78fc31e435c4fe33638dea5db87db461165907cf02fe` | 作者脚本的原样副本 |
| `rerun-route-c-o3-cbp-check.out.txt` | `562b817e4d0e09774fbfdb6dac3f7733f9e6ac2e06d487323e16f35e0c0ba593` | 复跑输出，与库内逐字节一致 |
| `rerun-route-c-o3-cbp-check.err.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 复跑 stderr（空） |
| `rerun-time.txt` | `6fe030131d56be37d6242134ed018a508ed0891dc97dd1ac89fd0891eaff16b9` | 复跑用时（real 1m11.696s） |

## 1. 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 3／可选 2／信息 3。不需要再做增量复核**（三条 MINOR 与两条可选都可在回填本复核结果时以局部文字或台账字段修改完成，见 §6）。

- **范围。**
  - 相对轮前 428 条清单，只改了 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` 三个文件，新增的 10 个文件都是本次记录文件，0 个缺失。
  - 两份 README 的旧文本都是新文本的精确后缀。
  - 台账只改了 O3 任务、UNVER-C-PROLATE-REALIZATION 原目标、`local_research` 与 `history`；history 只追加一条，前 78 条不变。`recommended_next_task` 未改，仍正确。
  - O4 的文件、状态与台账条目未改。
- **差异。** 处置后正文相对冻结稿有 28 个差异块（31＋36＝67 行，34 处替换）。每一处都对应 O3CR-01…07、A-01…03 中的一条或状态行／§11 的回填，没有未申报的改动。式号 (1)–(13)、标题与 25 个定理类条目逐字不变，57 个显示公式块中只有申报过的 2 个改变。
- **处置质量。** 各条处置都充分、准确：
  - O3CR-01 的新措辞经独立重推，数学上正确：常数 $-\theta_u-C_\Sigma(M_1)$ 依赖 $M_1$ 与 $\mu$；$\sum\theta_m$ 恰与规范方向为 $-C_\Sigma(M_1)$ 的那个解（至多差正倍数）的相位渐近一致；
  - O3CR-02 消除了文献定位的自相矛盾；O3CR-03 对 audit_five、audit_two 的描述准确；
  - O3CR-04 的 §9 描述与脚本、输出逐项相符；正文引用的完整复核数字与原报告 §4.3 一致，只有「两链共 1572 个」的转述不准；
  - O3CR-05 的四项转述经 audit_twenty_seven 索引、attempt 文件原文与 O3B 原文核对无误；O3CR-06 的集合与因子经重推无误；
  - A-01…A-03 正确；状态行与 §11 如实。
- **证据。** 作者脚本以 `python3 -I` 复跑，输出逐字节一致（71.7 秒）。
- **整体一致性。** 正文、处置、两份 README、台账与推荐提示词彼此一致，并与完整复核的结论一致，没有夸大（O3 `partially_proved`；正式 audit_twenty_seven `OPEN`；UNVER-DISCRETE-WKB-ERROR 只缩小；子问题 (i) 的覆盖不变；σ≠½ 时 $T_{sa}(\sigma)$ 仍为提议选择）。提示词所列 20 项记录都存在；末段约束与上一轮提示词逐字相同，与用户的长期要求一致。

**发现一览：**
- O3CI-01（MINOR）：§10 第 534 行「全部完成（待复核）」与第 589 行「待复核」在完整复核 PASS 后未同步（同 O4 轮 O4I-04）。
- O3CI-02（MINOR）：推论 D 后括注「两链共 1572 个」与原报告口径不符：1572 是 $N_k$ 的个数，两链各测；引用的 §4.3 [D] 也不含此数。
- O3CI-03（MINOR）：台账任务级 `incremental_audit_result` 仍为 O3B 的结果，与已换成 O3C 的 `full_audit_result` 错配（同 O3B 轮 O3BI-06）；「尚未完成」／`not_yet_run` 等待回填项未申报，作者校验的 `pending_markers_left: 0` 未统计它们。
- O3CI-04（可选）：推荐提示词中「Dom(T_sa(σ)) 由 lim 𝔚_n=0 刻画」未写 $u\in\mathrm{Dom}\,\mathfrak J_{\max}$。
- O3CI-05（可选）：§1.4 第 144 行仍写「不引用」（§0 已改为「不以其为输入」）；§1.4 的 O3B 行未同步列出 (2)、定义 5.3。
- O3CI-06（信息）：注 8.1(c) 的「不是」应读作「不恒等于」，个别 $\mu$ 处常数可为零，不影响结论。
- O3CI-07（信息）：audit_five 括注「即 O3B……另一途径」字面端点不同（$x=\lambda$ 对 $x\to\infty$），经 $\mathcal H_\sigma$ 对偶等价，可接受。
- O3CI-08（信息）：O4 台账条目的 `remaining_gap`／`next_action` 因有意不改而成为历史时点的文字，建议在 Z1 或下一次 O4 编号时加指针。

## 2. 差异与范围核对

### 2.1 Library 快照的范围（`inc_scope_check.py`）

- **文件集合。** 快照共 438 个文件＝轮前清单 428 条＋本次记录新增 10 个。轮前 428 条中 425 条逐字节不变，3 条改动，0 条缺失。改动的恰为允许的三个元数据文件：`README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`。新增的 10 个都是本次记录文件：
  - `route-c/proofs/route-c-o3-canonical-boundary-parameter.md`；
  - `evidence/route-c-o3-cbp-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, prior-artifacts.json, prior-metadata.json, preincremental-validation.json}`；
  - `reviews/route-c-o3-cbp-{adversarial-review.md, review-disposition.md}`。
  
  O1、O2、O3U、O3B、O4 的正文、复核、处置、证据，以及 `route-c/route-c-plan.md`、`route-c/route-c-alternatives.md`、`records/local-materials.md` 全部逐字节不变。结果与作者的 `preincremental-validation.json` 一致。
- **轮前元数据副本。** `prior-metadata.json` 中三份 base64 解码后的 sha256 与其所记值、与轮前清单三方一致；`_note` 记 `history_length` 78、`file_count` 428。
- **两份 README。** 旧全文都是新全文的**精确后缀**（`endswith` 为真）。`README.md` 只在顶部新增 811 个字符（一条「当前 O3（续三）」条目加一个空行），`route-c/proofs/README.md` 新增 498 个字符（同样结构）。
- **台账。** 顶层 19 个键与顺序不变。只有 4 个键的值改变：
  - `tasks`：只有下标 19（O3）改变；下标 20（O4）逐字不变；
  - `original_goals`：只有下标 2（UNVER-C-PROLATE-REALIZATION）改变；
  - `local_research`：7 个子键改变（`current_task`、`current_subclaim`、`incremental_review`、`next_task_reason`、`previous_subclaims_this_task`、`round_started_by`、`next_round_decided_by`）；
  - `history`：长度 78→79，前 78 条逐项相同，只追加一条 `O3_canonical_boundary_parameter_full_review`。
  
  `recommended_next_task` 未改，值为 `"O3"`，与推荐的下一项研究（O3 的 (M1)）仍相符。其余 14 个顶层键（`baseline`、`release`、`delivery`、`current_delivery` 等）逐字不变。O3 任务内的改动见 §4.3。

### 2.2 处置后正文相对冻结稿的差异（`inc_diff_proof.py`、`inc_diff_fulllines.py`、`inc_tags_check.py`）

- 608 行→613 行。非相等的差异块共 28 个，涉及旧行 31 行、新行 36 行，合计 67 行，与处置文件所称「最小改动行数 67」一致。28 个块内共有 34 处独立替换（第 2、4、11 块各两处，第 21 块四处），与处置文件所称「34 处替换」相容。
- 式号 (1)–(13) 的顺序与内容不变；17 个标题、25 个加粗标注的定理类条目逐字不变。57 个显示公式块中只有 2 个改变：推论 C(i) 的 $\sigma=\frac12$ 显示式（O3CR-06）与 (11)（A-01）。

逐处对照（行号为处置后正文的行号）：

| 块 | 新行 | 改动内容（摘要） | 对应处置 |
|---|---|---|---|
| 1 | 3 | 状态行：「草稿，待完整独立对抗复核」改为「完整独立对抗复核 PASS（0／0／6＋可选 1，均已文字处置）；最终独立增量复核尚未完成」 | 状态回填（处置 §2 末段） |
| 2 | 26–27 | §0 第 4 条第二、三种描述补「$u\in\mathrm{Dom}\,\mathfrak J_{\max}$」 | O3CR-06(1) |
| 3 | 48 | 文献定位：两处编号改为「查找线索……均未经直读核对」；「不引用其出处」改为「不以其为输入，而是」；另把「Bessel 函数渐近」写成「Bessel 函数在无穷远的渐近」，删去「带更强的余项」，Watson 书名写全 | O3CR-02 |
| 4 | 83–84 | §1.2 的 O3B 承载项补 (2)（$\Theta$、$\mathfrak p$、$\Phi$ 的定义）、命题 D1(ii)、定义 5.3、定理 D2(ii) | O3CR-05(4) |
| 5 | 95 | 「逐字相同」改为「写法不同，代入后逐项相等（含第 $0$ 行）」 | O3CR-05(1) |
| 6 | 97 | 观察 5：「式子写作单向的……记录的 name 则称 CM22 延拓『就是』这一量子化条件……（判据有区分力）」 | O3CR-05(2) |
| 7 | 145 | §1.4 末行补「由 Hölder 不等式得到的对数凸性」「Beta 积分（经 O3B 引理 7.2(a) 的证明）」 | O3CR-05(4) |
| 8 | 155 | 路线表 audit_five 结论栏：「循环；不选」改为「归结为同类未解问题（需 $x=\lambda$ 与 $n\to\infty$ 之间的转移定理）；不选」 | O3CR-03 |
| 9 | 159 | 计数句：「audit_five 循环」改为「audit_five 归结为同类未解的转移问题」 | O3CR-03 |
| 10 | 164 | P3：「不是任何解的相位」改为「不是所论解（多项式解 $P^{(r)}(\mu)$）的相位……（对 $\sum\theta_m$ 见注 8.1(c)）」 | O3CR-01 |
| 11 | 169 | Q-CONTROL [A]：方法独立、共用 O3B (16) 的同一组数据；引用完整复核的直接求积（十种情形 $\le2.3\times10^{-7}$）；比值写作 $1.414246\approx\sqrt2$ | O3CR-04(3)、O3CR-07(2)、A-03 |
| 12 | 307 | 引理 5.4 第 1 步的 Tonelli 控制补因子 $x^{\alpha/2}$ | O3CR-06(2) |
| 13 | 337 | 注 5.6：余项说法改为「经典文献给出带余项的形式，查找线索见 §0，未经直读核对」；补「§9 [F] 的数值显示误差实际为 $O(n^{-1/2})$」 | O3CR-02 |
| 14 | 377 | 定理 B 后括注：「方法独立、共用同一组数据」；引用完整复核的直接求积（$\le2.3\times10^{-7}$）与 Hermite 求积的 $(-1)^r(0,0.2118886)$ | O3CR-04(3)、O3CR-07(2) |
| 15 | 387 | 推论 C(i) 的 $\sigma=\frac12$ 显示式：三处集合补「$u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$」，第一处补「$\exists\zeta\in\mathbb C$」 | O3CR-06(1) |
| 16 | 420 | 推论 D 后括注：「以固定容差 $0.005$ 选出的 $N$」「其量级由容差决定」；引用完整复核沿精确 $N_k$ 的 $O(N^{-1/2})$ 核对（「两链共 1572 个」，见 O3CI-02） | O3CR-04(2) |
| 17 | 433 | (11)：「等价地」改为「与振幅式合起来等价于」 | A-01 |
| 18 | 470 | 注 8.1(b) 第一点：删去「（该记录只陈述……）」，改为「该记录的式子只写单向，并只测偶链；其 name 与两个非本征值的数据表明它在数值上把这一条件当作刻画」 | O3CR-05(2) |
| 19 | 476 | 注 8.1(c)：「$\sum\theta_m$ 不是任何解的相位」改为「不是所论多项式解 $P^{(r)}(\mu)$ 的 Prüfer 相位：二者模 $2\pi$ 相差……常数 $-\theta_u-C_\Sigma(M_1)$（按 (b)，它只与边界方向为 $-C_\Sigma(M_1)$ 的那个解的相位渐近一致）」 | O3CR-01 |
| 20 | 497 | §9 [B]：「$m\le20$」改为「$m\in\{0,1,2,5,10,20\}$」 | O3CR-04(1) |
| 21 | 500–503 | [K]：乘的是 $(1.5\times10^5)^{1/2}$，并指向完整复核 [TA]；[A]：「方法独立，共用由 O3B (16) 算出的同一组数据」；[P] 判读：「只测 $\sigma=\frac12$、链 $0$」并引用完整复核 [E][EV]；[O]：预言改为「$O(\text{容差})+O(N^{-1/2})$」，判读补「只测链 $0$……完整复核沿精确 $N_k$、两链核对」 | A-02；O3CR-04(3)；O3CR-07(1)；O3CR-04(2) |
| 22 | 535 | §10 audit_one「下一步」补完整复核的数值（$R_m=O(m^{-7/4})$、定理 A 误差 $O(m^{-1/2})$，[L41][TA]） | O3CR-07(3) |
| 23 | 541（新增行） | §10 audit_two 补「与 audit_one 的机制差异」 | O3CR-03 |
| 24 | 562 | §10 audit_five：「循环，排除」改为「归结为同类未解问题（……即 O3B 猜想 6.2『证明所缺』所列的另一途径），不选」 | O3CR-03 |
| 25 | 575 | §10 排除路线：「不是解的相位」改为「不是所论解的相位（注 8.1(c)）」 | O3CR-01 |
| 26 | 597 | §10「原目标是否结清」：改为「主计划 O3 行在 $\mathcal P=\varnothing$ 时的延拓数据完全显式；子问题 (i)（亏指数）的覆盖不变……」 | O3CR-05(3) |
| 27 | 609 | §11：完整复核摘要 | §11 回填 |
| 28 | 611–614（新增） | §11：处置摘要与「最终独立增量复核：尚未完成」 | §11 回填 |

**结论。** 每一处改动都能对应到 O3CR-01…07、A-01…03 中的一条，或状态行／§11 的回填；没有未申报的改动。第 3 块中「Bessel 函数在无穷远的渐近」「删去『带更强的余项』」「Watson 书名写全」三项属于 O3CR-02 所改的同一句，处置表以「……」概括，内容无误。证据脚本与输出未改：二者的哈希与完整复核所记一致，本复核人复跑的输出逐字节一致（§0.2）。

**应改而未改的三处（不在差异中）：**
- 第 534 行 §10 audit_one「已检验到哪步：全部完成（待复核）」与第 589 行「（……升为本地 reviewed 定理，待复核）」，在完整复核 PASS 后未更新（O3CI-01）；
- 第 144 行 §1.4 的经典渐近行仍写「不引用」，而 §0「文献定位」已改为「不以其为输入」并列出查找线索（O3CI-05）。

## 3. 逐条处置的评估

### 3.1 O3CR-01（$\sum\theta_m$ 与 Prüfer 相位）

**处置。** 注 8.1(c)（第 476 行）逐字采用原报告的建议文字；P3（第 164 行）与 §10 排除路线（第 575 行）改为「不是所论解的相位」，并指向注 8.1(c)。

**独立数学核对。**
1. **常数。** 由命题 E(a)，$1-\cos\theta_m=\frac\kappa{8m}+O(m^{-2})$，故 $\theta_m=\frac{\sqrt\kappa}2m^{-1/2}+O(m^{-3/2})$。于是 $\sum_{m=M_1}^{M-1}\theta_m=\sqrt{\kappa M}+C_\Sigma(M_1)+O(M^{-1/2})$，其中 $C_\Sigma(M_1)$ 有限，并经 $B_m$ 依赖 $\mu$。对 $u=P^{(r)}(\mu)$，命题 E(b) 给出 $\Psi_M\equiv\sqrt{\kappa M}-\theta_u+O(M^{-1/2})$，所以 $\Psi_M-\sum\theta_m\to-\theta_u-C_\Sigma(M_1)\pmod{2\pi}$。「二者相差依赖于 $M_1$ 与 $\mu$ 的常数 $-\theta_u-C_\Sigma(M_1)$」正确。
2. **括注。** 命题 E 对 $\mu$ 处的一切非零实解陈述（第 426 行）。实解到规范边界值的映射是到 $\mathbb R^2$ 的双射（O3B 定理 C(b)，经命题 D3(c)），所以规范方向 $\equiv-C_\Sigma(M_1)\pmod{2\pi}$ 的实解恰是某个解 $v$ 的正倍数，而精确反解相位对正倍数不变。由 (b)：
   - $\Psi_M(v)\equiv\sqrt{\kappa M}+C_\Sigma(M_1)+O(M^{-1/2})\equiv\sum\theta_m+O(M^{-1/2})$；
   - 方向不同的实解 $w$ 有 $\Psi_M(w)-\Psi_M(v)\to\theta_v-\theta_w\not\equiv0$。
   
   所以「它只与边界方向为 $-C_\Sigma(M_1)$ 的那个解的相位渐近一致」正确（「那个解」理解为至多差正倍数）。
3. **结论。** 「所以 $\frac\pi2$ 不能搬到它上面」正确：把量子化条件搬到 $\sum\theta_m$ 上，要加一个随 $M_1$、$\mu$ 变化的常数。这与 ⚠️ 2026-09-14 一致。
4. **细节（O3CI-06，信息）。** 「不是」应读作「不恒等于」。对固定的 $M_1$，常数 $-\theta_u(\mu)-C_\Sigma(M_1;\mu)$ 可能在个别 $\mu$ 处 $\equiv0\pmod{2\pi}$，此时二者在该点渐近一致。这不影响结论，紧随其后写出的精确常数也已把意思说清。

P3 中的「二者」还包括 Floquet 块转角之和。对它，「依赖求和起点的常数」的依据是记录中的 ⚠️（本文件明言其不在范围内），与冻结稿原意相同；处置只把比较对象限定为所论解。

**判断：** 充分、准确，没有引入新错误或新的过度断言。

### 3.2 O3CR-02（文献定位）

**处置。** §0（第 48 行）把 Szegő 定理 8.22.2、Watson §7.21 改标为「查找线索……均未经直读核对」，并把「不引用其出处」改为「不以其为输入，而是自证所需的 $o(1)$ 形式」。注 5.6（第 337 行）删去未核对的余项阶 $O(n^{\alpha/2-3/4})$，改为「经典文献给出带余项的形式，查找线索见 §0，未经直读核对」，并补「§9 [F] 的数值显示误差实际为 $O(n^{-1/2})$」。

**核对。**
- 原来的自相矛盾已消除，写法与 Library 惯例一致：O3B 的「不依赖未经直读的文献」，91-SOURCES 对 DLMF 写「查找线索」。
- 新增的数值说法以「数值显示」限定，与 §9 [F] 一致：$n^{1/2}\times$ 误差在 $0.05\sim5.3$ 之间有界，判读栏原有「误差实际为 $O(n^{-1/2})$」。
- Watson 书名写全属于查找线索（原书名前另有冠词 A），本复核人不依赖它，无影响。
- 遗留一处：§1.4 第 144 行仍写「不引用」（O3CI-05，可选）。

**判断：** 充分。

### 3.3 O3CR-03（audit_five 与 audit_two）

**处置。** audit_five 在三处（路线表第 155 行、计数句第 159 行、§10 第 562 行）改为「归结为同类未解问题（需 $x=\lambda$ 与 $n\to\infty$ 之间的转移定理）」。§10 audit_two 新增一行（第 541 行）：「与 audit_one 的机制差异：复变量的系数渐近（鞍点），而非实变量的端点分部积分与 Gamma 分布集中」。

**核对。**
1. **audit_five。** audit_five 与 $b_\sigma$ 作 Green 配对之后，仍需求试验向量的规范边界值。这是把问题转化为同类的转移问题，不是逻辑循环，新措辞准确。「机制不同的适用路线四条」的计数不变。
2. **audit_two。** 机制差异写得正确：audit_two 用母函数 $\sum(\mathfrak k_m/c_m)t^m$ 在本性奇点 $t=1$ 处作 Perron 型鞍点，是复变量方法；audit_one 是 $x=\lambda$ 处的实变量分部积分加 Gamma 分布集中（命题 5.5）。这与 §2 表中 audit_one、audit_two 两行一致。新行插在「损失」与「是否换对象」之间，满足 §8 模板「路线 B……说明与 A 的机制差异」的要求。
3. **§10 audit_five 的括注。** 括注写「即 O3B 猜想 6.2『证明所缺』所列的另一途径」。O3B 原文是「一个把 $x\to\infty$ 的 ODE 相位传到 $n\to\infty$ 的链相位的转移定理」，audit_five 说的是 $x=\lambda$，字面端点不同。二者经 O3B 引理 7.2(d) 的 $\mathcal H_\sigma=V_\sigma\Gamma V_\sigma^*$ 互相对应：
   - $f$ 在 $x=\lambda$ 处的奇性对应 $\mathcal H_\sigma f$ 在无穷远的振荡，例如 $\mathcal H_\sigma\mathbf 1_{(0,\lambda]}\propto y^{-\sigma}J_\sigma(2\pi\lambda y)$；
   - $\Gamma$ 在链 $r$ 上是数乘 $(-1)^r$，所以 $f$ 与 $\mathcal H_\sigma f$ 的链侧边界值只差符号。
   
   这一认定沿用完整复核 O3CR-03 的说法，可以接受（O3CI-07，信息）。

**判断：** 充分、准确。

### 3.4 O3CR-04 及正文中引用的完整复核数字

**§9 各项描述与脚本、输出的逐项对照。**

| 项 | 处置后描述 | 脚本／输出 | 判断 |
|---|---|---|---|
| [B] | $m\in\{0,1,2,5,10,20\}$ | 脚本第 121 行 `for m in (0, 1, 2, 5, 10, 20)`；输出列出这六个 $m$ | 相符 |
| [O] 预言 | 选出的 $N$ 上距离为 $O(\text{容差})+O(N^{-1/2})$；一般 $N$ 扫满 | 脚本第 293 行以 $\lvert\sqrt{\kappa N/2}-\frac{(2\sigma-1)\pi}4\rvert_{\bmod\pi}<0.005$ 选 $N$ | 合理。选出的 $N$ 满足 $\lvert\varphi_N-\theta_\sigma\rvert\le0.005\pmod\pi$，归一化距离预期为 $O(\lvert\varphi_N-\theta_\sigma\rvert)+O(N^{-1/2})$；八个实测值约为容差的 2.5–6.4 倍 |
| [O] 判读与推论 D 后括注 | 固定容差 $0.005$、量级由容差决定、只测链 $0$、看不出趋于零 | 输出标题为「chain 0」；八个值 $0.0126\sim0.0321$；一般 $N$ 的中位数 $1.275$、最大 $2.002$ | 相符 |
| [A]、Q-CONTROL、定理 B 后括注 | 方法独立，共用由 O3B (16) 算出的同一组数据 | 脚本的 $\mathfrak k$ 由 (16) 的递推算出（原报告 §4.1） | 相符 |
| [K]（A-02） | 窗口最大值乘 $(1.5\times10^5)^{1/2}$ | 脚本第 231 行 `math.sqrt(1.5e5)`；例如 $2.17\times10^{-3}\times387.3=0.84$ | 相符 |

**正文引用的完整复核数字，与原报告 §4.3 对照。**
- 「十种情形完整向量误差 $\le2.3\times10^{-7}$」「不用 O3B (16) 与引理 4.1、4.2」（第 169、377 行）：对应 indep2 的 (F) $\le2.2\times10^{-7}$、(W′) $\le2.3\times10^{-7}$（五组 $(\sigma,\lambda)$、两链），数据来自 indep1 的直接求积。一致。
- 「$(-1)^r(0,0.2118886)$」（第 377 行）：对应 [H] 的 $(0,\pm0.2118886)$；本复核人另算 $\pi^{-3/4}/2=0.2118886$。一致。
- [P] 判读中的「$\sigma=2$ 的本征值处 $\Psi_M-\sqrt{\kappa M}\bmod\pi\to2.3562=-\theta_\sigma\bmod\pi$」：对应 [E][EV]；$\theta_2=\frac{5\pi}4$，$-\theta_2\bmod\pi=\frac{3\pi}4=2.3562$。一致。
- §10 audit_one 中的「$R_m=O(m^{-7/4})$，定理 A 的误差为 $O(m^{-1/2})$（[L41][TA]）」：一致。它与该处所说「$\mathfrak k$ 的 $O(m^{-5/4})$ 余项」也相容，因为 $m^{-3/4}\cdot m^{-1/2}=m^{-5/4}$。
- 「沿精确 $N_k$、两链核对了 $O(N^{-1/2})$（§4.3 [D]）」（第 420、503 行）：一致。但第 420 行另写的「两链共 1572 个」与原报告的计数口径不符，引用位置也不含此数（O3CI-02）。

**判断：** 充分；有一处数字转述不准（O3CI-02）。

### 3.5 O3CR-05（四处转述与承载清单）

1. **系数。** 本复核人以 sympy 验证（`inc_sym_checks.py` (1)）：attempt 文件第 148–149 行写作 $A_m=\frac14\sqrt{(4m+1)\cdots(4m+4)}$、$B_m=-(8m^2+2m+\frac12)+16Pm+2P-\frac14$，与 (A) 中 $\sigma=\frac12$、$r=0$ 的 $A_j$、$B_j$ 逐项相等，第 $0$ 行两边都是 $2P-\frac34$。「写法不同，代入后逐项相等（含第 $0$ 行）」准确。
2. **观察 5。**
   - attempt 文件第 182–183 行的式子确是单向的（$\mu\in\mathrm{Sp}\Rightarrow\Theta\equiv\frac\pi2$），第 185 行原文即「判据有区分力」。
   - 索引中记录的 name 为「CM22's self-adjoint extension, read on the even Hermite chain, IS the quantisation condition」，concl 为「the criterion DISCRIMINATES」。
   - 第 97 行与注 8.1(b)（第 470 行）的新措辞忠实于原文，也没有夸大：它们说的是「在数值上当作刻画」，没有说「记录已证双向」。
3. **子问题 (i)。** 索引中 UNVER-C-PROLATE-REALIZATION 的 (i) 原文为「求……极小算子的亏指数」，(iii) 为「对选定的自伴实现……」。第 597 行与台账原目标说明（「这是主计划 O3 行在 $\mathcal P=\varnothing$ 时的延拓数据，不改变子问题 (i)（亏指数）的覆盖」）准确且同步。
4. **承载清单。**
   - O3B (2)（O3B 第 125 行）确为 $\Theta_j$、$\mathfrak p_j$、$\Phi_j$ 的定义；
   - 命题 D1(ii) 为「每个 $z$ 处链方程的每个解属于 $\mathrm{Dom}(\mathfrak J_{\max})$」；
   - 定义 5.3 为渐近相位；
   - 定理 D2(ii) 为 $U(2)$ 参数化；
   - §1.4 末行补的 Hölder 不等式（第 246 行对数凸性的出处）与 Beta 积分（第 271 行，经 O3B 引理 7.2(a) 的证明）也准确。
   
   遗留：§1.4 的 O3B 行（第 127 行）未同步列出 (2) 与定义 5.3（O3CI-05，可选）。

**判断：** 充分、准确。

### 3.6 O3CR-06（集合的定义域限定；一处笔误）

1. **集合。** §0 第 4 条的三种描述现在都带「$u\in\mathrm{Dom}\,\mathfrak J_{\max}$」（第一种原已有），与 §1.1 的约定 $\mathfrak J=\mathfrak J^{(r)}$ 一致。推论 C(i) 的 $\sigma=\frac12$ 显示式三处都带「$u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$」，第一处补了 $\exists\zeta\in\mathbb C$，与主显示式（第 384–385 行）一致。

   数学核对：$\sigma=\frac12$ 时 $\theta_\sigma=\frac\pi2$，$\cos(t-\frac\pi2)=\sin t$，$\sqrt{\kappa n}=4\lambda\sqrt{\pi n}$。由引理 3.1(b)(c)（规范相位），$u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 满足 $u_n=\zeta n^{-3/4}\sin\sqrt{\kappa n}+o(n^{-3/4})$，当且仅当 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(u)=(0,\zeta)$。由 O3B (8)，$[u,\psi^{\rm s,can}]=w_*\mathcal A^{\rm can}(u)$，所以第二、三个集合相等。三者都等于 $\{\mathcal A^{\rm can}\sin\frac\pi2=\mathcal B^{\rm can}\cos\frac\pi2\}=\mathrm{Dom}\,T^{(r)}_{sa}(\frac12)$；$\zeta=0$ 对应 $\mathrm{Dom}\,\mathfrak J_0$（引理 3.1(d)）。
2. **引理 5.4 第 1 步。** $t^{\alpha/2}J_\alpha(2\sqrt{xt})=x^{\alpha/2}\sum_k\frac{(-x)^kt^{k+\alpha}}{k!\Gamma(k+\alpha+1)}$，且 $\int_0^\infty e^{-(\mathrm{Re}\,p)t}t^{k+\alpha}dt=\Gamma(k+\alpha+1)(\mathrm{Re}\,p)^{-k-\alpha-1}$，所以绝对值级数的积分恰为 $x^{\alpha/2}(\mathrm{Re}\,p)^{-\alpha-1}e^{x/\mathrm{Re}\,p}$（$x>0$，$\alpha\ge0$）。sympy 亦核（`inc_sym_checks.py` (2)）。

**判断：** 充分、准确。

### 3.7 O3CR-07（可选，证据覆盖）

处置以「引用完整复核的独立核验、不改作者脚本」的方式采纳：[P] 判读（第 502 行）、[A]（第 169、377、501 行）与 §10 audit_one（第 535 行）。所引数字见 §3.4，均与原报告一致。这一方式保住了 §9 的数字与库内输出逐字节对应；本复核人复跑确认了这一点。

**判断：** 充分，方式合理。

### 3.8 作者自查 A-01…A-03

- **A-01（(11) 的连接词）。** (b) 在 (11) 之前先写了振幅式 $M^{3/4}\rho_M=\rho_u+O(M^{-1/2})$，所以「与振幅式合起来等价于」有明确所指。等价性成立，记 $r=M^{3/4}\rho_M$、$r_0=\rho_u>0$、$\phi=\sqrt{\kappa M}-\theta_u$：
  - 一方面，$\lvert re^{i\Psi}-r_0e^{i\phi}\rvert\le\lvert r-r_0\rvert+r_0\lvert e^{i\Psi}-e^{i\phi}\rvert$；
  - 另一方面，$\lvert r-r_0\rvert\le\lvert re^{i\Psi}-r_0e^{i\phi}\rvert$，且 $r_0\lvert e^{i\Psi}-e^{i\phi}\rvert\le\lvert re^{i\Psi}-r_0e^{i\phi}\rvert+\lvert r-r_0\rvert$；
  - 模 $2\pi$ 的相位式 $\Psi\equiv\phi+O(M^{-1/2})$ 等价于 $\lvert e^{i\Psi}-e^{i\phi}\rvert=O(M^{-1/2})$。
  
  `inc_sym_checks.py` (4) 另以随机数值抽查了这组不等式。原来的「等价地」在字面上不准（单有相位式推不出复数式），新措辞正确，也与第 459 行证明中「先得复数式、再取模与相除」的顺序一致。
- **A-02。** 见 §3.4，脚本第 231 行确为 `math.sqrt(1.5e5)`。
- **A-03。** $0.211895/0.149829=1.414246$（`inc_sym_checks.py` (3)）。

### 3.9 状态行与 §11

- **状态行与 §11 的摘要。** 状态行（第 3 行）与 §11（第 609–613 行）如实：
  - 原报告与冻结稿的哈希正确；
  - 「四个与作者脚本不共享代码的脚本」与原报告 §4.3 一致；
  - 处置类别逐项列出；
  - 「证据脚本与输出未改动（复跑逐字节一致）」得到本复核人复跑的确认。
- **「不改任何定理……的陈述或证明的数学内容」。** 这一说法成立。推论 C(i) 的 $\sigma=\frac12$ 显示式、(11) 的连接词、引理 5.4 第 1 步三处是陈述或证明内部的文字改动，但都只是补漏、改笔误或改措辞，没有加强或削弱任何结论（不同于 O4 轮 O4I-03 的情形）。三处都已在处置 §2 表中注明位置，正文 §11 也逐项列出。
- **未同步的两处。** §10 第 534 行与第 589 行的「待复核」在完整复核 PASS 后未同步（O3CI-01）。

## 4. 整体一致性

### 4.1 正文、处置文件与原报告

- **处置 §2 与差异。** 处置 §2 的逐条表与 §2.2 的 28 个差异块一一对应；处置末段的「34 处替换」「最小改动行数 67」与本复核人的计数相容。
- **处置 §1 对原报告的概括。** 准确：两处操作偏差、各项计数（原报告 443 行、冻结稿 608 行、完整复核时 Library 只多出 7 个文件）、PASS 与各级个数、逐步核过的结论清单、四个独立核验脚本、认可范围（O3 保持 `partially_proved`；正式 UNVER-C-PROLATE-REALIZATION 仍 `OPEN`；猜想 6.2 可在 Z1 时改登为定理 B 的严格版），都与原报告 §0、§1、§2.1、§4.3、§6 一致。
- **处置 §3（不改动的部分）。** 与事实一致：数学内容未改；脚本与输出未改；原报告 §3 的附带观察（$v\in\mathrm{Dom}\,\mathfrak J_0\Rightarrow v_n=o(n^{-1})$）未写入正文；O4 的文件与台账条目未改。
- **与完整复核结论的一致性。** 处置后的正文、处置与台账都没有越出原报告 §6 认可的已证范围；未证范围（$\mathcal P\ne\varnothing$、实际链、$\sigma\ne\frac12$ 的刻画、$c_{1/2}$ 与 $M^{-1/2}$ 展开、Floquet 块转角之和、Z1）在正文 §1.3、§10，以及台账的 `remaining_gap` 中都保留。

### 4.2 两份 README

- 新条目只在顶部前置，旧文本为精确后缀（§2.1）。
- 根 README 条目的内容与正文一致：引理 3.1（注明对类 (L)）、定理 A（常数、相位，并注明自证）、定理 B（参数、模、纯正弦）、推论 C（显式边界条件、$\mathsf U$）、推论 D（三处条件式变为无条件）、命题 E（$\Theta\equiv-\theta^{\rm can}$；观察 5 成为定理；UNVER-DISCRETE-WKB-ERROR 缩小未结清）。状态方面：「O3 partially_proved；P≠∅ 的选择与实际链输入不变；正式 audit_twenty_seven 仍 OPEN」，并写明「本次记录由用户在聊天中发送的提示词启动；下一项研究由用户决定（推荐 (M1)，提示词见处置 §5）」。没有夸大。
- `route-c/proofs/README.md` 条目的结论清单与正文 §1.3 一致，并写明推论 D「不是新的 O4 子命题」。
- 两条都写「最终增量复核尚未完成」，属于待回填项（O3CI-03）。

### 4.3 台账

- **O3 任务（`tasks[19]`）。**
  - `status` 仍为 `partially_proved`。四个文件列表都只在末尾追加（前缀不变），追加的正是本次记录文件。
  - `resolved_scope` 与 `completed_subclaims[2].scope` 中第三子命题的六项与正文一致：推论 C 的集合带 $u\in\mathrm{Dom}\,\mathfrak J_{\max}$；推论 D 注明「不是新的 O4 子命题，O4 文件与台账条目不改」；命题 E 注明「$c_{1/2}(\mu)$、$M^{-1/2}$ 展开与观察 6 仍为 NUM/OPEN」。
  - `remaining_gap` 保留了全部断点，含「σ≠1/2 时 T_sa(σ) 为未刻画的提议选择」「c_{1/2}(μ) 与 Prüfer 相位的 M^{−1/2} 展开……未证」，并把旧文的「O4、Z1 未开始」改为「Z1 未执行」，与 O4 已开始的事实相符。
  - `next_action` 与处置 §5 一致。
  - `full_audit_result` 换为本子命题的结果，内容与处置一致；但任务级 `incremental_audit_result` 仍是 O3B 的结果（O3CI-03）。
  - `completed_subclaims[2]` 的 `status: reviewed`、`conditional_input: none`、`numerical_conjecture`（「none new; …Conjecture 6.2 is proved」）、`proves` 都准确；该条目尚无 `incremental_audit_file`/`incremental_audit_result`，属于待回填项。
  - `z1_followups`：第 [3] 条只追加「已由……定理 B 与命题 E 取代，见后两条」，第 [4]–[6] 条与正文 §10「登记事项」一致。
  - `full_scope_coverage` 的 `status`（`not_covered_conditional_only`）与 `original_target` 未改，`decision` 只追加第三子命题，并保留「a proposed, uncharacterised choice for sigma≠1/2」。子问题 (i) 的覆盖未变。
- **原目标（`original_goals[2]`，UNVER-C-PROLATE-REALIZATION）。** `baseline_status: OPEN`、`local_resolution: partially_resolved` 未改。说明文字新增第三子命题，并写明「这是主计划 O3 行在 P=∅ 时的延拓数据，不改变子问题 (i)（亏指数）的覆盖」。子问题 (iii) 中 O4 的一句改为「原在 O3B 猜想 6.2（NUM）下成立，现由 O3 第三子命题定理 B 无条件成立（两链都为 π/2，N_k 子列 HS 收敛）」，与推论 D(i) 一致。
- **`local_research`。** 7 个改动的子键都正确；未改的 `full_review: PASS`、`current_subclaim_status: reviewed`、`current_task_status: partially_proved`、`formal_index_unchanged: true` 对本子命题仍然正确；`incremental_review: not_yet_run` 是待回填项。
- **`history`。** 只追加一条，前 78 条不变。新条目的描述与处置一致，并写明「仅 Library，无 session_open/rev/提交/推送/PR；正式 audit_twenty_seven 不变；Z1 未开始」。
- **O4（`tasks[20]`）与 O4 文件。** 均未改动（§2.1），符合处置 §3 与推论 D 的定位。O4 条目的 `remaining_gap`（「两链规范参数相等……未证」）与 `next_action`（「下一项研究回到 O3……」）因此成为历史时点的文字（O3CI-08，信息）。
- **夸大检查（任务所列各项）。**
  - O3 保持 `partially_proved`；
  - 正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍 `OPEN`（`baseline_status`、`formal_index_unchanged`）；
  - UNVER-DISCRETE-WKB-ERROR 只是缩小（正文注 8.1(d)、`z1_followups[5]` 的「(a) 部分回答、(b) 未动」）；
  - 子问题 (i) 的覆盖不变；
  - σ≠½ 时 $T_{sa}(\sigma)$ 仍为提议选择（正文 §0 第 7 条、§7 末段、§10，台账 `remaining_gap`、`decision`、原目标说明，提示词）。
  
  全部满足，没有发现夸大。

### 4.4 处置文件 §5 的推荐提示词

- **记录 ID（`inc_prompt_ids.py`）。** 「读取……」清单的 20 项全部存在：17 项在 audit_twenty_seven 的 `records/audit_thirty/records.jsonl` 中（状态：THM 11 项、NUM 3 项、THM-COND 1 项、CONJ 1 项、OPEN 1 项，按条目逐一打印），3 项 CLASSIC 稳定名在 91-SOURCES 中。提示词中其余 ID（A-PR-ARCHIMEDEAN、A-CHAIN-BOUNDARY-PHASE、UNVER-DISCRETE-WKB-ERROR、UNVER-C-PROLATE-REALIZATION）也都存在；O-B、O-D 是替代路线库 §7 的本地标签；O3-CANONICAL-BOUNDARY-PARAMETER 是本地子命题名。
- **现状概括。** 逐条与 Library 中的已审成果核对，准确：
  - O3U、O3B、O3C、O4 各条；
  - 「(S_{P,σ})（O2 的 (S) 即 P={2}、σ=1/2 的单线情形）」见 O3U 第 30、466 行；
  - CCM24-T4.6、CCM24-P4.5 为 Sonin 空间的结论；A-CHAIN-IS-CCM24-27 含字典、模图与 $F_{\mathsf V}e_k=(-1)^ke_k$，与「对数试验向量与 F_V 宇称」的提法相符；
  - 对 O3B 引理 D4 前提的转述「链分量为实向量乘常数」是原前提 $\langle\mathfrak J_{\max}b^{(r)},b^{(r)}\rangle\in\mathbb R$ 的充分形式，与 O3B §8.2 对 (M1) 的写法相同，沿用前几轮提示词，无碍。
  
  一处小的省略：「Dom(T_sa(σ)) 由 lim 𝔚_n(u,ψ^{can}_θ)=0 刻画」未写「u∈Dom 𝔍_max（逐链）」，正是 O3CR-06 改正的那一点（O3CI-04，可选）。
- **约束。** 末段约束与上一轮提示词（O4 处置 §5）逐字相同（`inc_prompt_compare.py`），内容与用户的长期要求、`route-c/HANDOFF.md` 一致：
  - 证明、复核与处置、证据、进度只存仓库根目录 Library，本地保存，暂不提交；
  - 不改正式语料、不运行 session_open.py、不分配 rev、不提交、不推送、不创建 PR；
  - 每用户回合至多三位代理，每位一次任务，使用专属只读副本；
  - 完成一个子命题及独立复核后停止，实质修改后做增量复核，不开展 O4 的后续子命题或 Z1；
  - 结束时在聊天发送下一项研究提示词。
  
  方法要求的五条与上一轮实质相同：两条逐字照抄；三条按 (M1) 调整了例子，即删去候选 (e) 专用的方法建议，「经典渐近」改为「经典结果」，较弱接口的例子改为「只有 Dom(T_max) 归属而无非退化，或条件式」。要点不变：至少三种机制不同的路线；不在 91-SOURCES 的经典结果须自证或不承重；不无依据调用 Friedrichs 延拓；较弱接口单列；数值不冒充一般结论。处置 §5 首句写明「下一项研究由用户决定」，没有替用户做决定。

## 5. 发现

没有 BLOCKER，没有 MAJOR。共 MINOR 3 条、可选 2 条、信息 3 条。

### O3CI-01（MINOR）§10 中两处「待复核」在完整复核 PASS 后未同步

**位置：**
- 正文第 534 行：§10 路线 audit_one「已检验到哪步：全部完成（待复核）」；
- 第 589 行：§10 登记事项「（猜想 6.2 由 `NUM` 升为本地 reviewed 定理，待复核）」。

**问题：** 完整复核已 PASS，这两处成为陈旧状态。它们不在处置申报的范围内，也不在作者校验的待回填计数中：校验文件记 `pending_markers_left: 0`，没有统计「待复核」。同类问题在 O4 轮记为 O4I-04（MINOR）；O3B 正文 §10 的同类条目写作「全部完成并经完整复核」。

**建议的修正：**
- 第 534 行改为「全部完成，经完整复核（PASS）与最终增量复核（结果见 §11）」；
- 第 589 行删去「待复核」，或改为「经完整复核（PASS）与最终增量复核」；
- 两处在回填本增量复核结果时一并完成。

### O3CI-02（MINOR）推论 D 后括注「两链共 1572 个」与原报告口径不符，引用位置也不含该数

**位置：** 正文第 420 行。

**问题：**
- **口径。** 原报告写作「两链，1572 个 $N_k\le2.4\times10^6$」（§3.10）与「沿精确的 $N_k$（1572 个，两链）」（§5 O3CR-04），1572 是 $N_k$ 的个数，每个 $N_k$ 在两条链上都核对。本复核人按 $\sigma=2$、$\lambda=0.7$（$\kappa=16\pi\lambda^2$）独立计算：$N_k=\lceil\frac2\kappa(k\pi+\frac{3\pi}4)^2\rceil$ 中满足 $2\times10^4\le N_k\le2.4\times10^6$ 的恰为 1572 个（$k=158,\dots,1729$；$k\ge1$ 时共 1729 个）。这一计数支持「1572 个 $N_k$、两链各测」的读法。正文写「两链共 1572 个」，字面意思是两链合计 1572 个，与之不符。
- **引用位置。** 所引「复核报告 §4.3 [D]」只给出 $N^{1/2}\times$距离$/$半径的范围，不含 1572 这个数。

不影响任何结论。

**建议的修正：** 改为「完整复核沿精确的 $N_k$（1572 个，$N_k\le2.4\times10^6$，两链）核对了 $O(N^{-1/2})$ 衰减（复核报告 §3.10、§4.3 [D]）」。

### O3CI-03（MINOR）台账任务级复核结果错配；待回填项未申报

**位置：** 台账 `tasks[O3].incremental_audit_result` 与 `tasks[O3].full_audit_result`；`tasks[O3].completed_subclaims[2]`；`local_research.incremental_review`；处置第 3 行与 §4；作者校验文件的 `pending_markers_left: 0`。

**问题：**
- **错配。** 任务级 `full_audit_result` 已换为本子命题的结果，任务级 `incremental_audit_result` 仍是 O3B 的「PASS; … (O3BI-01..O3BI-06) …」。只读任务级字段的人会把二者配对，误以为 O3C 的增量复核已经 PASS、编号为 O3BI。
  - O3B 的两项结果已另存于 `completed_subclaims[1]`，信息没有丢失。
  - 同一错配在 O3B 轮已记为 O3BI-06（MINOR）。其处置是复核后回填，并建议回填前可先写过渡值、同时申报回填清单。本次记录既没有采用过渡写法，也没有申报清单。
- **待回填项。** 本次记录的未完成标记写作「尚未完成」与 `not_yet_run`，不是「待核」，而作者校验文件的 `pending_markers_left: 0` 没有统计它们。实际的待回填项有：
  - 正文第 3、613 行；
  - 处置第 3、63 行；
  - `README.md` 与 `route-c/proofs/README.md` 新条目各 1 处；
  - `local_research.incremental_review`；
  - O3CI-01 的两处「待复核」。

**建议的修正：** 回填本增量复核结果时一并更新：
- 任务级 `incremental_audit_result`（换为本增量复核的结果）；
- `completed_subclaims[2]` 补 `incremental_audit_file` 与 `incremental_audit_result`；
- `tasks[O3].audit_files` 与 `original_goals[2].audit_files` 追加本报告；`evidence_files` 追加最终校验文件；
- `local_research.incremental_review`；`history` 追加增量复核事件；
- 正文状态行与 §11、处置第 3 行与 §4、两份 README 新条目；
- 最终校验把「尚未完成」「not_yet_run」「待复核」都计为未完成标记，并确认已清零。

若暂不回填，可先把任务级字段写为 `"pending (O3-CANONICAL-BOUNDARY-PARAMETER); O3B result in completed_subclaims[1]"`。

### O3CI-04（可选）推荐提示词中的显式边界条件句缺定义域限定

**位置：** 处置 §5 提示词「现状」中 O3 第三子命题的第二条。

**问题：** 该句写作「显式边界条件：Dom(T_sa(σ)) 由 lim 𝔚_n(u,ψ^{can}_θ)=0（θ=(2σ+1)π/4）刻画，等价于 u_n=ζn^{-3/4}cos(√(κn)−θ)+o(n^{-3/4})」，省去了「u∈Dom 𝔍_max（逐链）」，而这正是 O3CR-06 在正文中改正的一点。作为概括不致误解，但与正文、台账的写法不一致。

**建议：** 改为「逐链地，Dom T^{(r)}_sa(σ)={u∈Dom 𝔍^{(r)}_max: lim 𝔚_n(u,ψ^{can}_θ)=0}，等价于存在 ζ 使 u_n=ζn^{-3/4}cos(√(κn)−θ)+o(n^{-3/4})」。

### O3CI-05（可选）§1.4 与 §0、§1.2 的同步

**位置：** 正文第 144 行（§1.4「Fejér 公式、Bessel 函数渐近、Wendel 不等式」一行的「本文件所用部分」栏）；第 127 行（§1.4 的 O3B 行）。

**问题：**
1. §0「文献定位」已改为「不以其为输入」并列出未经直读的查找线索，第 144 行仍写「不引用」，两处措辞不一。
2. §1.2 已补列 O3B (2) 与定义 5.3，§1.4 的 O3B 行没有同步列出。

两处都不承重。

**建议：** 第 144 行「不引用」改为「不以其为输入」；第 127 行补「(2)、定义 5.3」。

### O3CI-06（信息）注 8.1(c) 的「不是」应读作「不恒等于」

**位置：** 正文第 476 行（同义处第 164 行）。

**说明：** 新措辞数学上正确（§3.1）。对固定的 $M_1$，常数 $-\theta_u(\mu)-C_\Sigma(M_1;\mu)$ 可能在个别 $\mu$ 处 $\equiv0\pmod{2\pi}$，此时 $\sum\theta_m$ 与 $P^{(r)}(\mu)$ 的 Prüfer 相位在该点渐近一致。「$\frac\pi2$ 不能搬过去」的结论不受影响，因为要能搬过去，该常数须对一切 $\mu$、$M_1$ 为零。紧随其后的精确常数已把含义说清，不要求改动；如愿意，可写作「一般不是」或「不等同于」。

### O3CI-07（信息）§10 audit_five 括注中「另一途径」的端点

**位置：** 正文第 562 行。

**说明：** O3B 猜想 6.2「证明所缺」的第二途径写的是「把 $x\to\infty$ 的 ODE 相位传到 $n\to\infty$ 的链相位」，audit_five 写的是「$x=\lambda$ 与 $n\to\infty$ 之间」。二者经 O3B 引理 7.2(d) 的 $\mathcal H_\sigma=V_\sigma\Gamma V_\sigma^*$ 对应：$\Gamma$ 在链 $r$ 上是数乘 $(-1)^r$，$f$ 在 $x=\lambda$ 的奇性与 $\mathcal H_\sigma f$ 在无穷远的振荡给出同一组链侧边界值（至多差符号），所以是同一转移问题的两面。这一认定沿用完整复核 O3CR-03 的说法，可以接受。若求字面一致，可写作「同类的转移定理（经 $\mathcal H_\sigma$ 对偶，即 O3B 猜想 6.2『证明所缺』的第二途径）」。

### O3CI-08（信息）O4 台账条目成为历史时点的文字

**位置：** 台账 `tasks[O4].remaining_gap`（「两链规范参数相等（推论 B′(ii) 的条件，属 O3B 猜想 6.2）未证」）、`tasks[O4].next_action`（「按用户决定，下一项研究回到 O3……」）。

**说明：** 按处置 §3 与推论 D 的定位，本次记录有意不改 O4 的文件与台账条目；推论 D 的后果记在 O3 条目、原目标说明与 `z1_followups[6]`。这符合「不改 O4」的要求，现在不要求改动。不过只看 O4 条目的读者会得到过时的印象。建议在 Z1 或下一次 O4 编号时，在 O4 条目中加一句指向 O3C 推论 D 的说明。

## 6. 结论与建议

**结论：PASS。** 本次记录文字处置对 O3CR-01…O3CR-07 与作者自查 A-01…A-03 的处理充分、准确：
- 没有引入错误的严格结论，没有删去必要内容，也没有新的过度断言；
- 定理、引理、命题、推论的数学内容与式号都未改；
- 证据脚本与输出未改，复跑逐字节一致；
- 改动只落在允许的三个元数据文件与本次记录新增文件上；
- O3 保持 `partially_proved`，正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍 `OPEN`，UNVER-DISCRETE-WKB-ERROR 只是缩小，子问题 (i) 的覆盖不变，σ≠½ 时 $T_{sa}(\sigma)$ 仍为提议选择；
- O4 的文件、状态与台账条目未改。

本复核人对处置所触及的数学陈述逐一独立重推，结论成立，包括：注 8.1(c) 的常数与括注、推论 C(i) 与 §0 第 4 条的集合、引理 5.4 第 1 步的控制、(11) 的等价、注 5.6 与 [O] 的预言。

**是否需要再做增量复核：不需要。** 三条 MINOR 与两条可选都是局部的文字、引用与台账字段修正，不涉及任何定理、证明、公式或证据输出，可以在回填本增量复核结果时一并完成。建议：
1. **记录。** 在处置 §4 逐条记录本报告各条发现的处置。
2. **回填。** 按 O3CI-03 所列清单回填全部待回填项，同时完成 O3CI-01、O3CI-02 的修正，并视情况采纳 O3CI-04、O3CI-05。
3. **最终机械校验：**
   - 各文件的哈希；
   - 相对本快照的最小差分只落在上述位置；
   - 「尚未完成」「not_yet_run」「待复核」「待核」都已清零；
   - 台账 history 的前 79 条不变；
   - O4 与其它已审文件逐字节不变。

若回填时对定理陈述或证明作了超出上述建议的实质改动，应对该部分另做增量复核。

**认可。** 按本报告，O3-CANONICAL-BOUNDARY-PARAMETER 可在回填后按 Library 惯例记为本地 reviewed 子成果，其最终独立增量复核结果为 PASS（0／0／3 MINOR＋可选 2＋信息 3）。处置 §5 的推荐提示词所列记录都存在，现状概括与已审成果一致，约束与用户的长期要求一致，可以按原样提交给用户决定是否采用（O3CI-04 为可选的措辞改进）。

