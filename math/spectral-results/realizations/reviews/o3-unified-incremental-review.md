# O3-UNIFIED-CHAIN-AVERAGING 处置后版本最终独立增量复核报告

被审标题：「O3：一般有限 P、σ>0 的多谱线调制 prolate 链——统一二阶平均与亏指数二择一」

复核人：第 2 位代理（最终独立增量复核）。复核日期：2026-10-09。

## 0. 被审对象、哈希与复核方式

**被审对象与哈希。** 下表各值均由本人在只读快照中实测。

| 文件 | sha256 | 说明 |
|---|---|---|
| `proof-after-disposition.md` | `936a594dae414a8ac30ed2747589f76006dfa27cad88284fa7e56e2819d04b88` | 处置后正文，与指定值一致；与 `library/proofs/route-c-o3-unified-chain-averaging.md` 逐字节相同 |
| `frozen-draft.md` | `3e6fb2b99bb9eda21d8d5a32993201320f1c278b033d07e92085b94be5c327a1` | 冻结稿，与指定值一致；与 `library/evidence/route-c-o3-unified-audited-draft.md` 相同 |
| `proof-disposition.diff` | `230f3aefb2a4ab721f929d9d0f5858d6ad7001db31b5951ddde59a04fe9c82ea` | 本人以 `diff -u` 重新生成，除两行文件头外逐字一致 |
| `library/reviews/route-c-o3-unified-adversarial-review.md` | `9acda4127e1bcdc3dd8e402ca962f3d05b83798715f94bf731596e0a57304548` | 完整复核原报告；与处置文件及正文 §11 的记载一致 |
| `library/reviews/route-c-o3-unified-review-disposition.md` | `58b3469a201f7627fae10b26f1f036c029d30ba9f8b227db398a158f07aef563` | 处置文件 |
| `library/evidence/route-c-o3-unified-check.py` | `a8e440eb95f7f6de11308dacd4e6dbbf65d0beb63852e81993da09e66a7bfe57` | 处置后证据脚本 |
| `library/evidence/route-c-o3-unified-check.out.txt` | `5cb70f3a7c1d6a071450f48948d35486d9f3f9c394cbdbbebd51e4b1b695578a` | 处置后输出 |
| `library/evidence/route-c-o3-unified-input-excerpts.json` | `266a26e7c20e39b2221ef086ea11eab8ded6ade3fa94e5fef3566138de414117` | 增补后的输入摘录 |
| `library/evidence/route-c-o3-unified-preincremental-validation.json` | `8033f79632e3e6e8d98e4689f5be97eaa6f6330c4a2ba01ccc61de4986bc7c0d` | 增量复核前校验 |
| `library/route-c-progress.json` | `5e86f5f24b974e0bbb130870fd115582bf7b10e76764f7a5464c8229e87cef58` | 进度台账 |
| `library/README.md` | `2d0bf9f19c57e886e7cee1cc63348fe68418343e45402c6da829a2220142b9cb` | 根 README |
| `library/proofs/README.md` | `dc718600b387110470e610cfcac24848617f3afe3c79f1a8a65c39f065f67a3e` | 证明目录 README |
| `tracked-metadata.diff` | `bfc19561eaed5b685f75853465ef4a4fa54b5e2b4265c9ed55dbefddf5524259` | 三个受控元数据文件相对 HEAD 的差异 |
| `input-corpus/90-INDEX.jsonl` | `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5` | 与摘录 JSON 的记载一致；新解包共 2469 个文件 |

git HEAD 为 `da86ba1b812b5fc770e22197dfd179e31b294cc0`，与 `git-head.txt` 及校验文件的记载一致。

**复核方式。**

- 逐段通读 diff 的全部 17 个 hunk（删 44 行、增 56 行），并在处置后正文中通读每处改动的上下文。
- 用脚本扫描处置后正文中全部独立的 u、c、C、s_j、μ^±、γ 记号，核对改名是否彻底、有无误改。
- 对照 O2 证明核对新引用的 O2 条目。O2 证明的 sha256 为 `3bed2e43…d93d`，与 prior-artifacts 的记载一致。
- 从新解包索引取出新引用的记录，逐字核对：A-TWO-CYCLIC-VECTORS、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-NO-BLOCK、A-FLOQUET-BLOCK-LENGTH、BLOCKED-A-FLOQUET-BLOCK、C-PRIME2 三条、A-JACOBI-RESONANCE、A-DEFICIENCY-NUM。
- 复跑作者证据，逐字节比对。
- 为注 6.1、注 8.3 另写两个独立数值核验脚本，与作者代码无共享。
- 核对台账、两份 README、preincremental-validation.json 与 tracked-metadata.diff。

**操作边界。**

- 只在 `/home/user/work/o3-review/incremental-scratch/` 中写文件。
- 未修改 `/home/user/RH` 或只读快照中的任何文件。
- 未运行 session_open.py，未做任何 git 提交、推送或创建 PR，未联网。
- 一切 Python 均以 `python3 -I` 从 scratch 以绝对路径运行。
- 未读取第 1 位代理的工作目录。
- 本报告不引用任何未经直读的文献。

## 1. 总体结论

**PASS**：BLOCKER 0／MAJOR 0／MINOR 7（O3I-01–O3I-07，其中 O3I-06、O3I-07 为可选），另有信息性说明 3 条（I-1–I-3）。

1. **O3R-01–O3R-14 全部如实落实**（§3）。正文与证据中逐条可查，新增文字与其所引的 O2 原文和语料记录逐字相符。
2. **处置没有实质性数学改动**（§4）。
   - 定理 A″、B′ 与引理 3.1′、3.2、4.1、5.1、6.1′–6.3′、8.2 的陈述与证明，除记号改名外逐字不变。推论 7.1–8.1 的数学内容不变，其中推论 7.2(a) 只改了措辞。
   - 五组改名（u→𝔲、s_j→𝔖_j、μ^±→ϑ^±、c→c_1/c_3、C→γ_*）都彻底，没有误改链解 u_j、链标度 s_j、均值剪切 μ_j 或参数 c。
   - 新增的注 6.1、注 8.3、§2 路线说明、§10 各项和 §1.4 新行，数学上与承载上都准确，没有越出证据。两条新注另经独立数值核验。
3. **证据可复现**（§5.1–§5.3）。
   - 作者脚本复跑逐字节一致。
   - input-excerpts.json 新增的 5 条与新解包索引逐字一致。
   - 「除六行标签外逐字不变」中可核验的部分全部成立；但冻结输出没有存档，用交付材料无法逐字节核实这一说法（O3I-05）。
4. **台账、README 与校验文件与实际一致**（§5.4–§5.6）。history 只追加 1 条，原 71 条不变；两份 README 的旧文本原样保留为后缀；校验文件各项核实无误，计数口径见 I-1。
5. **状态与范围陈述诚实**（§6）。
   - 实际 (P,σ) 只得到条件式；临界情形未判定。
   - 推论 7.1 不计为新成果。
   - O3 为 partially_proved；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 OPEN。
   - 没有无依据地调用 Friedrichs 延拓。
   - 唯一的量词遗漏出现在根 README 的导航条目（O3I-01）。
6. **处置文件 §5 的下一项研究提示词**遵守全部长期约束，准确概括了本次记录结论，也没有把条件式写成无条件结论（§5.7）。
7. 七条 MINOR 都不涉及数学。若按建议只作文字性处置，**无需再做增量复核**（§7）。

## 2. 逐条意见表

| 编号 | 严重度 | 位置 | 问题 | 建议 |
|---|---|---|---|---|
| O3I-01 | MINOR | `library/README.md` 新条目；次要部分：处置文件 §5 提示词 | 根 README 新条目写「C_π²<2πλ² 时两链极限圆、(2,2)」，漏掉无结构余项的小性条件 c_*η<¼（特别地 η=0）。η 不小时，定理 B′(i) 只给出 O(j^{−3/4+c_*η+τ})，并不判定极限圆。正文 §0 第 4 条、proofs/README 新条目、台账 scope 与 §5 提示词都写了这一条件，只有根 README 漏写。另外，§5 提示词在「c_*η<1/4」中用到 η，却没有交代 e、t 的假设（O2 轮提示词写了）。这一点只是概括不完整，不是夸大。 | 根 README 改为「C_π²<2πλ² 且 c_*η<¼（特别地 η=0）时两链极限圆、(2,2)」。提示词可选地补上「e 为有限频率三角符号列加上确界不超过 η 的无结构列，Σm^{−1/2}\|t_m\|<∞」。 |
| O3I-02 | MINOR | `route-c/route-c-progress.json`：O3 任务的 `completed_subclaims[0].scope` 与 `resolved_scope` 第 (3) 项 | 两处对定理 A″ 的摘要仍是处置前写法。(a) 记号没有按 O3R-09 同步，仍写「n^{−β+c_A u+τ}」「\|W_n\|≥c e^{c_2√n}」「O(u/j)」，正文已改为 𝔲、c_1。(b) (ii) 缺少 O3R-03 在 §0 第 3 条补上的两个量词：(A6⁻)，以及「对每个 c_2<2c_ε√\|k_∞\|」。 | 两处同步改为：「k_∞>0 时解的上界 n^{−β+c_A𝔲+τ}；k_∞<0 且 (A6⁻) 成立时，对每个 c_2<2c_ε√\|k_∞\|，存在 \|W_n\|≥c_1e^{c_2√n} 的解（对无结构 O(𝔲/j) 项的大小无要求）」。已追加的 history 条目不要改动。 |
| O3I-03 | MINOR | 正文 §11；处置文件 §3；正文 §2「选择 audit_two 的依据」 | 改动摘要措辞不够准确，共三处。(a) §11 与处置 §3 都说推论 7.1–8.1「陈述与证明不变（记号改名除外）」；实际上推论 7.2(a) 的陈述文字已按 O3R-01 改写，只是数学内容不变。(b) §11 列出的新增内容只有注 6.1 和注 8.3，漏了 §2「机制不同的适用路线不足三条的原因」一段，以及 §10 新增的模板项和「登记事项（Z1）」。处置 §3 提到了 §2 这一段。(c) §2 说「第 2、3、5、6 步逐字沿用、只换常数」；但第 2 步把 N_{k_j} 换成了矩阵 N̂_j（正文第 2 步已写明），第 3 步什么也没换，「只换常数」只对第 5、6 步准确。 | (a)(b) 改为：「数学内容不变；推论 7.2(a) 的措辞按 O3R-01 改写，其余陈述与证明只做记号改名；新增不承重的注 6.1、注 8.3、§2 的路线说明一段，以及 §10 的模板项与 Z1 登记事项」。(c) 改为：「第 2 步把 N_{k_j} 换为 N̂_j，第 3 步逐字沿用，第 5、6 步只换常数」。 |
| O3I-04 | MINOR | 正文 §1.4，「O2 定理 B、命题 7.2(c)(d)、注 7.3、推论 8.1、8.2、8.3」一行的承重列 | 注记「推论 8.3 只在 §2 audit_five 与 §8 的注中引用」不完整。O2 推论 8.3 还在两处被引用：§2 新增段落（「audit_four、audit_five 被已核记录或 O2 推论 8.3 阻断」），以及 §10「路线 audit_four、audit_five（排除）」。完整复核 O3R-06(a) 已列出 §10。这些引用都只用于路线排除与比较，所以「否」的判断本身正确。 | 改为「推论 8.3 只在 §2（audit_five 行与路线说明）、§8 注 8.3 与 §10 的路线排除中引用」。 |
| O3I-05 | MINOR | 处置文件 O3R-10 一行；evidence 目录 | 「复跑后输出除这六行标签外逐字不变」无法用交付材料逐字节核验。冻结输出（sha256 `6635eb8d…`）与冻结脚本（`dab50c98…`）都未存档，处置文件只给出新标签，没有旧标签原文。可核验的部分本人都核过，结果成立：带式号标签的输出行恰为 6 行（第 4–7、14、15 行），与处置所列的 (20)(21)、O2 (11)、O2 (12)、O2 (31)、(18)、(7) 一一对应；完整复核人曾对照冻结输出核过的 §9 数值，在复跑输出中全部原样出现。本人又按完整复核报告记载的旧式号做了两轮有界重构搜索，共 3,334,144 种标签与空白组合，均未命中 `6635eb8d…`。这只说明旧标签的确切字串未知，不构成反证。 | 在处置文件中逐行列出这 6 行的旧文本与新文本，或把冻结输出另存为 `route-c/evidence/route-c-o3-unified-check.frozen.out.txt` 并记录其哈希。这样任何人都能由现输出复原冻结输出，并核对 `6635eb8d…`。这是纯文档补充，无需重跑。 |
| O3I-06 | MINOR（可选） | 正文 §5 定理 A″(ii) 的证明中的 γ_* | O3R-09 的处置把指数常数 C 改名为 γ_*，而字母 γ 在本文件中已用作 A 路线的频率标号（Ω_γ、C_γ、γ∈Γ_+；见 §0 第 6 条、§1.2、推论 7.3 的证明、§8、§9）。二者从不出现在同一式中，误读风险很低，但与 O3R-09 消除同名记号的初衷略有出入。 | 改用未被占用的符号，例如 𝔤_*；或者在定义处注明「与频率标号 γ 无关」。 |
| O3I-07 | MINOR（可选） | 正文 §1.4 的 ref 列 | O3R-06(d) 只给被点名的两条记录补了数值部分：A-JACOBI-RESONANCE 补「numerics -1b」，A-FLOQUET-NO-BLOCK 补「§7、数值 N5、N6」。另外三条同类记录仍只列正文位置：A-CLOSURE-DEFECT（索引 ref 含「numerics -B1.3-numerics.py, -B1.3-precurs.py, -B1.3-precurs2.py」）、A-FREQ-IS-GUDERMANN（含「…single-prime-resonance--single-prime.out.txt (D),(H)」）、A-DEFICIENCY-NUM（含「numerics -numerics.py (C), -1b (C′)」）。结果 ref 列的口径不统一。这几行都不承重。 | 统一口径：补齐这三条的数值部分，或在表头注明「ref 列只列原文主位置，数值脚本从略」。 |

**信息性说明（不计入意见数）。**

- **I-1。** 校验文件中 `proof_diff_vs_frozen_draft_changed_lines=126`，可以用 Python `difflib.unified_diff` 复现（默认 autojunk，按 `split('\n')` 切行）。最小差异是删 44 行、增 56 行，共 100 行，用 GNU diff 或 `autojunk=False` 均得此数。两者只是计数口径不同，可在字段旁注明。
- **I-2。** 校验文件的 `git_status` 比快照的 `git-status.txt` 少一项，即该校验文件本身。这是写入前取样所致，与其 `self_hash_note` 的说明一致。
- **I-3。** 台账 `local_research` 删去了 O2 轮写入的 `next_task_schedule`（当时待触发的定时任务），改记 `round_started_by_schedule`，说明本次记录由该触发启动，送达时间为 2026-10-09T15:31:57Z。触发已经发生，这一替换合理；台账顶层键的集合与顺序不变。

## 3. O3R-01–O3R-14 落实情况

| 编号 | 复核意见要点 | 落实位置与核对 | 结论 |
|---|---|---|---|
| O3R-01 | 「非共振条件可整体删去」与 O2 §0 第 4 条字面相反 | §0 第 5 条与推论 7.2(a) 都改为「定理 B′ 不需要非共振假设：O2 定理 B 的结论 k_∞=1 在 Ω∈{0,π/2} 仍成立，只在 Ω=π 处改为 1−8C_π²/κ」，并说明 O2 原话指的是该结论在 Ω=π 处失效。已对照 O2 §0 第 4 条原文「故定理 B 的非共振条件不可整体删去」，解释准确。 | 已落实 |
| O3R-02 | O(j^{3/2}) 部分是「精确离散导数」的说法过强 | §0 第 2 条改为「加权离散导数 s_j(Π_j−Π_{j+1}) 加 O(√j) 修正 𝔟_j（(20)(21)）；O(j) 的二次部分除 −g_j² 外是精确离散导数」，与 (20)(21) 及引理 6.1′(e) 一致。这里的 s_j 是链标度 2√κj^{3/2}，锥引理的求和改名为 𝔖_j 后，二者不再冲突。 | 已落实 |
| O3R-03 | §0 漏了 (ii) 的量词；§2 低估了对 O2 定理 A 的改动 | §0 第 3 条补上 (A6⁻) 和「每个 c_2<2c_ε√\|k_∞\|」，并写明对 𝔲 的大小没有要求。§2 改为「(i) 改动第 0、1、4 步……；(ii) 与引理 5.1 是新增的双曲论证」，与定理 A″ 的证明逐条相符。措辞细节见 O3I-03(c)。 | 已落实 |
| O3R-04 | §0、§8 省略了引理 8.2 的前提 | §0 第 7 条与 §8 第 3 项都写全了三项前提：无穷多条非零，振幅绝对可和，a_m−α_m 与全部谱线之和的差在尾部有界；并注明最后一项即 A-JACOBI-RESONANCE（CONJ）的「+O(1)」形式，未经证明。§0 还补了一句：「在这些前提确立之前，只能说 (S_{P,σ}) 对 \|P\|≥2 可能不成立」。与引理 8.2 及其后一段的逻辑一致。 | 已落实 |
| O3R-05 | O2 推论 8.3 的 α(σ) 版本是新断言；C-PRIME2 只在 P={2} 成立 | 改写为不承重的注 8.3，写明三类例子各自对应的定理条目，并注明「仅 P={2}、σ∈[¼,¾]」。对照 O2 推论 8.3 原文，(i) 为交错例，(ii) 为 a=α 与指数余弦例，确为三类。三类例子的归属本人逐一核过，并做了数值核验（§4.3）。 | 已落实 |
| O3R-06 | 输入表缺项；承重输入未点名；一处承重判断不准；ref 细节 | (a) 新增 A-TWO-CYCLIC-VECTORS、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-FLOQUET-BLOCK-LENGTH、C-PRIME2 三条以及 O2 推论 8.1、8.3，状态与 ref 都与索引逐字一致。(b) 承重行补上 O2 §6.2 的 (21)(22) 与引理 4.5，引言中的复用清单同步更新。(c) O2 命题 7.2(b) 的证明改记为承重，且注明只承重推论 7.2(b)。(d) A-JACOBI-RESONANCE 的 ref 补「numerics -1b」，A-FLOQUET-NO-BLOCK 的 ref 补「§7、数值 N5、N6」；§1.2 改为「name 字段（note 称之为 concl）」，与索引中的 name、concl、note 字段一致。摘录 JSON 增补的 5 条逐字一致。遗留的小问题见 O3I-04、O3I-07。 | 已落实 |
| O3R-07 | 代理链措辞偏松；与 A-FLOQUET-NO-BLOCK 的「全部发散」表面冲突 | 推论 7.3 后一段已改写。新增对 D(M)=Φ_C(M)−Φ_0(M) 的说明：定义出自 A-FLOQUET-BLOCK-LENGTH 的 concl，「全部发散」出自 A-FLOQUET-NO-BLOCK 的 concl，均已逐字核对。「§9 [A] 中含 Ω_2、Ω_6 的七线代理链实测 k_meas≈1、Σ\|u\|² 收敛」一句，与脚本的 p23 线表及复跑输出一致（k_meas=1.0025／0.9999，部分和收敛）。 | 已落实 |
| O3R-08 | 「保持 partially_proved」中「保持」不准 | §0 改为「O3 由 not_started 记为 partially_proved，本地子命题……记为 reviewed」，§10 改为「记为」。git HEAD 台账中 O3 确为 not_started。 | 已落实 |
| O3R-09 | 记号冲突 | 正文中的改名彻底，无遗漏、无误改（§4.2）。台账摘要未同步，见 O3I-02；新符号 γ_* 有轻微重叠，见 O3I-06。 | 正文已落实 |
| O3R-10 | 证据的运行时间与式号标签过时；§9 [S] 行把 O2 (31) 写成 (32) | docstring 改为「约 20 秒」（本人实测 15.0 秒），式号已同步。§9 [S] 行改为「(20)(21) 的 𝔟_j 恒等式（引理 6.1′(e)）」和「O2 (31) 的预剪切恒等式」，与 O2 (31) 原式及脚本实际检查的内容一致。复跑逐字节一致。「除六行外逐字不变」能否核验，见 O3I-05。 | 已落实 |
| O3R-11 | §10 模板项不全；处置文件 §5 的链接在冻结时不存在 | 路线 (b′) 补上「损失」「已检验到哪步」「下一步」；路线 (c) 补上「输入」「损失」「是否换对象」。对照 route-c-alternatives.md §8 模板已完整。处置文件 §5 已写出提示词，链接有效。 | 已落实 |
| O3R-12 | audit_three、audit_six 的参数损失为空；没有说明适用路线不足三条的原因 | audit_three 填「同 audit_two（与 audit_two 等价）」并写出关键引理；audit_six 已填写。新增「机制不同的适用路线不足三条的原因」一段，内容与路线表一致，符合 route-c-prompts.md 中「适用路线较少时说明原因，不凑数」的要求。 | 已落实 |
| O3R-13（可选） | 结论对一切 ρ>0、c∈ℝ 成立 | 新增不承重的注 6.1。取 λ:=ρ/√(8π)，则 ρ²=8πλ²，门槛 C_π²≷ρ²/4 正确。c 只进入 (21) 中 ϱ 分子的常数项，证明从未用到 c 的具体值；cI 是有界的实平移。另做了独立数值核验（§4.3）。 | 已落实 |
| O3R-14（可选） | THM-COND 的本地输入须在 Z1 登记 | §10 新增「登记事项（Z1）」，台账 z1_followups 同步记录两条。 | 已落实 |

## 4. 数学改动判断

### 4.1 diff 分类

diff 共 17 个 hunk，删 44 行、增 56 行。改动分为以下几类：

1. **状态。** 状态行与 §11。
2. **承载。** 引言的复用清单；§1.2 中 O2 与 A-JACOBI-RESONANCE 两个条目；§1.4 表，其中改写 4 行（O2 两行、A-JACOBI-RESONANCE 行、Floquet 行）、新增 3 行（A-TWO-CYCLIC-VECTORS、A-DEFICIENCY-NOT-PREASYMPTOTIC、C-PRIME2）。
3. **§0 概括。** 第 2、3、5、7 条与「未证断点」，改动限于措辞、量词、前提与状态。
4. **§2。** audit_three、audit_six 两行；「选择 audit_two 的依据」；新增一段路线说明。
5. **记号改名。** §5 记号段新增一句说明；涉及 (A3)–(A6)、(8)、(9)、定理 A″(ii) 后的说明、第 4–6 步、引理 5.1 的证明、(ii) 的证明，以及 §6.4。
6. **新增两条注。** 不承重的注 6.1、注 8.3。
7. **措辞改写。** 推论 7.2(a)；推论 7.3 后一段；§8「与已有记录的关系」第 3、4 项。
8. **证据与路线记录。** §9 [S] 行的标签；§10 中 (b′)、(c) 的模板项、Z1 登记事项，以及「保持」改为「记为」。

### 4.2 改名核对

| 改名 | 范围 | 核对结果 |
|---|---|---|
| u→𝔲 | 只改 (A4) 的常数 | **改名范围。** 冻结稿中作 (A4) 常数用的 u 共 16 处，13 处单独出现，3 处出现在「c_Au」中，已全部改为 𝔲。处置后 𝔲 共 20 处，另 4 处是新增：§0 第 3 条净增 2 处，§5 记号段 1 处，§10 路线 (c) 1 处。<br>**未改的 u。** 处置后正文中单独出现的 u 还有 12 处：其中 11 处是链解，即 §6.4(ii) 的「解 u」「u∈ℓ²」「‖u‖」「u∉ℓ²」，推论 7.3 后一段与 §9 的 Σ\|u\|²、log\|u\|，以及 §10 的 A(u)、B(u)；另 1 处在 §5 记号段，指称 O2 的常数。冻结稿中的 10 处链解 u 一处未动，新增的 1 处也是链解。 |
| s_j→𝔖_j | 只改锥引理中的求和 | 冻结稿中 s_j、s_{j−1} 共 43 处。其中引理 5.1 证明里的 4 处求和已改为 𝔖_j，分别在定义处、υ𝔖_j、「下证 𝔖_j→0」和 sup 𝔖_j 中；其余 39 处指链标度 2√κj^{3/2}，未动。处置后 §0 第 2 条新增 1 处链标度 s_j，现共 40 处。 |
| μ^±→ϑ^± | 第 4 步中 X 的特征值 | 4 处全部改掉，正文中已无 μ^±。均值剪切 μ_j、μ_∞ 未动。 |
| c→c_1、c_3 | (9) 与 §6.4 中的正常数改为 c_1；(ii) 证明末的常数改为 c_3 | 冻结稿中这类泛用常数 c 共 7 处，现为 c_1 5 处、c_3 2 处。c_1 出现在 §0 第 3 条、定理 A″(ii) 的「c_1>0」、(9)，以及 §6.4(ii) 的两处。正文中余下单独出现的 c，要么是参数 c=2πλ²−¼（见 (2)、(3)、引理 3.2(c)、(21)、引理 6.2′、注 6.1），要么是条目标签「(c)」。 |
| C→γ_* | (ii) 证明中的指数常数 | 共 2 处，定义 1 处、使用 1 处。正文中余下单独出现的 C 都是振幅 C、C̄、C_π、C_l。 |
| 说明句 | §5 记号段 | 「λ^±_j 沿用 O2、与参数 λ 无关；O2 (A4) 的常数 u 记为 𝔲」。与 O2 (A4)「‖U_j‖≤u/j，u≥0 常数」以及 O2 第 4 步的记号一致。 |

- **新符号无冲突。** 𝔖、ϑ、𝔲、c_1、c_3 在全文中没有别的用法。若按完整复核的建议改成 S_j 和 ν^±，反而会分别与移位算子 S 和频率 ν 冲突，作者的选择更好。γ_* 的轻微重叠见 O3I-06。
- **表格完好。** 输入表 19 个数据行、路线表 8 个数据行、§9 表 6 个数据行，各行列数都与表头一致。

### 4.3 新增内容的数学核对

#### 注 6.1

- **门槛。** 对任意 ρ>0，令 λ:=ρ/√(8π)，则 ρ²=8πλ²，2πλ²=ρ²/4。于是门槛为 C_π²≷ρ²/4，k_∞=1−4C_π²/ρ²。
- **c 的作用。**
  - c 只经 Q_j=ρ²m_j+c+𝒬(a)_{m_j} 进入 (21) 中 ϱ 分子的常数项。
  - 引理 3.2(c)、引理 6.2′、引理 6.3′ 与 (24)–(26) 都没有用到 c=2πλ²−¼。
  - 更直接地看，W_{ρ,c}=W_{ρ,c(λ)}+(c−c(λ))I，有界实平移不改变亏指数。
  - 结论正确，标为不承重也恰当。
- **独立数值核验**（`tools/indep_note61.py`）。设置：ρ、c 不取阿基米德规范，c 取 −37.25 与 51.5，z=i，两链各算一遍。
  - 椭圆侧（σ=0.7、ρ=2、C_π=0.8，另加一条 Ω_2 线）：Σ\|P_j(i)\|² 在 10⁴、10⁵、10⁶ 处收敛。
  - 双曲侧（σ=0.7、ρ=1.3、C_π=0.8，同样另加一条 Ω_2 线）：拟合增长率 A=1.31905∼1.31914，预言值 √(8C²−2ρ²)=1.31909。
  - 双曲侧（σ=3、ρ=0.9、C_π=0.6）：A=1.12245∼1.12256，预言值 1.12250。
  - 两组双曲结果都与 c 无关。

#### 注 8.3

- **C-PRIME2 记录。** 三条记录的状态（THM）、范围（P={2}、I=[¼,¾]）与内容（比值公式、逆 Gram 末对角极限、响应趋零）都与索引逐字一致。
- **例子分类。** O2 推论 8.3 的例子确为三类。
- **交错例（一般 σ）。**
  - 剩余项为 ê=C(−1)^m m^{−1/2}(α_m−m)+α_m(cosh(Cm^{−1/2})−1)+(−1)^mα_m(sinh(Cm^{−1/2})−Cm^{−1/2})。
  - 由于 α_m(σ)−m∈(1+σ)/2+𝒮^{−1}_∞，得 ê∈𝒯^0_∞({0,π})，因此 (H1′)–(H4′) 成立，且 C_π=C。
  - C²>2πλ² 时，由定理 B′(ii) 两链都是极限点。
- **指数余弦例。**
  - 把指数展开到三阶后，e^{str} 的频率集是有限集 {0,±Ω,±2Ω,±3Ω}，余项 t=O(m^{−1})，且 C_π=0。
  - 对 Ω∈(0,π) 中任何值，由定理 B′(i) 取 η=0 都得到极限圆。这包括 O2 排除的 Ω=π/2，以及满足 3Ω=π 的 Ω=π/3。
- **两例都满足 O2 的信息 (I)。**
  - Σlog(a_m/α_m) 收敛，且尾部为 O(n^{−1/2})：交错例由交错级数判别法，指数余弦例由 Dirichlet 判别法。
  - 两例的调制因子都与 σ 无关，因此 σ 响应为零。
- **独立数值核验**（`tools/indep_note83.py`）。
  - 指数余弦例取两组：σ=2、Ω=π/2，以及 σ=0.3、Ω=π/3。Σ\|u\|² 都收敛。
  - 交错例在一般 σ 下的极限点侧，已包含在注 6.1 的两组双曲核验中。

#### §0 第 7 条与 §8 第 3 项

- 所列三项前提，正是引理 8.2 的前提，加上引理后一段所需的「尾部有界」；后者使有界项可以并入 e^{sm}。
- A-JACOBI-RESONANCE 的求和只取 γ>1，所以各 Ω_γ∈(0,π) 两两不同，满足引理 8.2 的要求。
- 表述准确，没有把条件式写成无条件结论。

#### §2 新段落与 §10 新增项

- 与路线表及 route-c-alternatives.md §7–§8 一致，没有新的数学断言。
- 路线 (c) 的「标准边界型理论（背景）」只出现在一条尚未开展的路线的输入清单里，不承重，也没有引用具体文献。下一项研究若采用这条路线，须按规则补证明或直读来源。

#### 推论 7.2(a) 与推论 7.3 后一段

数学内容与冻结稿相同，只是措辞更准确，并补了一处 NUM 对照。

### 4.4 判断

处置没有实质性数学改动。

- 定理 A″、B′ 及引理 3.1′、3.2、4.1、5.1、6.1′–6.3′、8.2 的陈述与证明，除记号改名外逐字不变；推论 7.1–8.1 的数学内容不变。
- 改名后的各式与原式一一对应。
- 新增的注 6.1、注 8.3 不承重，经复核正确。

因此，第 1 位代理对承重数学链所下的 PASS 结论可以原样适用于处置后版本，无需对改动部分另做完整的数学复核。

## 5. 证据、台账、README 与校验：命令与结果

### 5.1 作者证据复跑

```
cp /home/user/work/o3-review/incremental-review/library/evidence/route-c-o3-unified-check.py /home/user/work/o3-review/incremental-scratch/rerun/
cp /home/user/work/o3-review/incremental-review/library/evidence/route-c-o3-unified-check.out.txt /home/user/work/o3-review/incremental-scratch/rerun/archived.out.txt
python3 -I /home/user/work/o3-review/incremental-scratch/rerun/route-c-o3-unified-check.py > /home/user/work/o3-review/incremental-scratch/rerun/rerun.out.txt 2> /home/user/work/o3-review/incremental-scratch/rerun/rerun.err.txt
cmp /home/user/work/o3-review/incremental-scratch/rerun/rerun.out.txt /home/user/work/o3-review/incremental-scratch/rerun/archived.out.txt
```

- **运行环境。** Python 3.13.16，numpy 2.5.3，sympy 1.14.0。
- **运行结果。** 退出码 0，stderr 为空，用时 15.0 秒。
- **比对结果。** `cmp` 无差异。两份输出的 sha256 都是 `5cb70f3a…578a`，与 preincremental-validation 的记载一致。
- **被复跑脚本。** sha256 为 `a8e440eb…fe57`。

### 5.2 「除六行标签外逐字不变」的核对

- **标签行。** 现输出共 124 行，带式号标签的恰为第 4–7、14、15 行，共 6 行，与处置所列一一对应。本人已对照 O2 (11)(12)(31) 原式与脚本中的 sympy 检查，这些标签现在都正确。
- **数值。** 完整复核人曾对照冻结输出核过 §9 中的全部数值，它们在现输出中都原样出现：
  - [S]：4.44e−15、1.14e−15；
  - [I]：3.55e−15；
  - [M]：μ 与 k 的各值；
  - [A]：k_meas 为 0.9960∼1.0025，另有 0.9601 与 0.6881；包络指数 −0.751∼−0.756；
  - [H]：A=1.8644、1.3986、2.8209，0 次变号；
  - [D]：比值 0.5000∼1.5417。
- **重构搜索。** 冻结输出本身不在交付材料中。本人按完整复核报告记载的旧式号做了两轮有界重构搜索（`tools/reconstruct_frozen_out.py` 与 `tools/reconstruct_frozen_out2.py`，共 3,334,144 种组合），都没有命中 `6635eb8d…`。
- **结论。** 「数值相同」得到支持；逐字节的说法用现有材料无法复核，见 O3I-05。

### 5.3 input-excerpts.json

- **索引哈希。** `index_sha256` 与新解包索引一致（`27860187…a5`）。
- **新增 5 条。** `records_added_after_full_review` 中的 A-TWO-CYCLIC-VECTORS、C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT、C-PRIME2-RESPONSE-DECAY、A-FLOQUET-BLOCK-LENGTH，与索引对应行逐字一致：字典相等、键序相同，且以紧凑 JSON 重新序列化后与索引原行逐字节相同。
- **其余摘录。** 原有 16 条同样逐字一致。91-SOURCES 第 190 行、04-ROUTE-C 第 18–26 行与第 113–125 行的摘录也逐字一致（`tools/check_added_records.py`）。
- **承重说明。** note 字段写明这些记录都不承重，与正文 §1.4 一致。

### 5.4 台账 route-c-progress.json

**比较基准。**

- 以 prior-metadata 中用 base64 保存的处置前副本为基准，其 sha256 为 `57b193e1…03c4`。
- 这一哈希与 O2 轮 final-validation 记录的处置后哈希相同，说明基准确实是 O2 轮结束时的状态。

**与处置前副本的比较。**

- **顶层键。** 集合与顺序均不变。有改动的只有 original_goals、tasks、history、local_research 四项；recommended_next_task 仍为 "O3"，合理。
- **tasks。** 共 21 项，顺序不变，只有 O3 有改动：
  - status 由 not_started 改为 partially_proved；
  - completed_subclaims[0].status 为 reviewed，与 O2 轮先例一致；
  - z1_followups 新增 2 条；
  - full_scope_coverage 为 not_covered_conditional_only，正式状态仍为 OPEN。
- **original_goals。** 只有 UNVER-C-PROLATE-REALIZATION 一项有改动，涉及 local_resolution_note、proof_files、audit_files 三个字段；local_resolution 仍为 partially_resolved，baseline_status 仍为 OPEN。
- **history。** 原 71 条作为前缀原样保留，只追加了 1 条（O3_unified_chain_averaging_full_review）。
- **local_research。**
  - current_task 为 O3，incremental_review 为 pending，current_subclaim_status 为 reviewed，next_task 为 O3。
  - expected_next_formal_release 注明「audit_twenty_eight 只在最终集成时由工具分配」，本次记录未分配 rev。

**与 git HEAD 的比较。**

- 将 tracked-metadata.diff 反向应用于现文件，复原出 HEAD 版本；复原文件的 blob 哈希与 diff 中 index 行的记载一致。
- HEAD 中 O3 的状态为 not_started。
- HEAD 的 67 条 history 是现台账 history 的前缀。
- 除 O1–O3 外的各任务、除 prolate 目标外的各原目标，均与 HEAD 相同。

摘要的同步问题见 O3I-02。

### 5.5 两份 README

- **相对处置前副本。** library/README.md 与 library/proofs/README.md 的处置前文本（取自 prior-metadata）都是现文本的逐字节后缀。新条目只加在开头，长度分别为 1250 和 947 字节。
- **相对 git HEAD。** HEAD 中的文本同样是现文本的后缀。
- **新条目内容。** 根 README 的量词问题见 O3I-01。proofs/README 的新条目写明了 c_*η<1/4，准确无误。

### 5.6 preincremental-validation.json 逐项核对

| 字段 | 记载 | 实测 | 结论 |
|---|---|---|---|
| prior_file_count、protected_unchanged_count、changed_prior_files、missing_prior_files | 387、384、3 个元数据文件、无 | 387、384；改动的是 README.md、proofs/README.md、route-c-progress.json；无缺失。另有 10 个新增的 O3 文件，合计 397 个 | 一致 |
| changed_only_allowed_metadata | true | 同上 | 一致 |
| initial_history_prefix_preserved、history_length | 71、72 | 71、72 | 一致 |
| other_tasks_unchanged、other_original_goals_unchanged、other_top_level_keys_unchanged | true | 见 §5.4 | 一致 |
| README_old_text_is_suffix、proofs_README_old_text_is_suffix | true | true | 一致 |
| proof_diff_vs_frozen_draft_changed_lines | 126 | 按 difflib 默认口径为 126；最小差异为 100 | 口径不同，见 I-1 |
| numbered_equation_count、named_equation_tags | 26；I1、I2 | (1)–(26) 与 (I1)(I2) | 一致 |
| frozen_draft_sha256、proof_sha256、HEAD | 见该文件 | 与实测值一致 | 一致 |
| git_status、changes_only_in_Library | 42 项、true | 快照为 43 项，多出的一项是该校验文件本身；改动只在 Library 中 | 一致（见 I-2） |
| O3_status、O2_status、O1_status；prolate 目标的本地与正式状态 | partially_proved、partially_proved、reviewed；partially_resolved、OPEN | 相同 | 一致 |
| post_disposition_sha256（12 个文件） | 见该文件 | 12 个全部吻合 | 一致 |
| progress_json_ends_with_newline | true | true | 一致 |
| pending_markers_left | 6 | 共 6 处：正文第 3、506 行，处置文件第 3、39 行，两份 README 各 1 处 | 一致 |

### 5.7 处置文件 §5 的下一项研究提示词

- **长期约束。** 提示词逐项包含了用户的全部长期约束，与 route-c-prompts.md 第 13、15 行逐条对应：
  - 只存在仓库根目录 Library，本地保存；
  - 不改正式语料、不运行 session_open.py、不分配 rev；
  - 不提交、不推送、不创建 PR；
  - 每用户回合至多三位代理，每位一次任务，使用专属只读副本；
  - 结束时在聊天中发送下一项研究提示词；
  - 不开展 O4 或 Z1。
- **结论概括。**
  - 定理 B′ 写明了「C_π²<2πλ² 且 c_*η<1/4」，临界情形写明未判定。
  - 推论 7.1 标为已被 O2 覆盖。
  - 推论 8.1 写成以 (S_{P,σ}) 为输入的条件式。
  - 「O3 保持 partially_proved」中，「保持」到下一项研究时是正确的用词。
  - 没有把条件式写成无条件结论。
- **所引对象。** 提示词引用的对象都存在，且与内容相符：
  - 「替代路线库 §7（O-B、O-D）」确在 §7。
  - CM22-T1.6 在索引中存在。
  - 「全体为 U(2)，与 Γ 交换者为 U(1)²」与 def(T_0)=(2,2) 及 Γ 分链一致，且写成待证目标，而非已证结论。
- **小问题。** 提示词没有交代 η 的含义，见 O3I-01 的可选部分。

## 6. 状态与范围的诚实性

逐项确认如下：

- **实际 (P,σ)。** 只得到以 (S_{P,σ})、(S^w_{P,σ}) 为输入的条件式。§0 第 6 条、§1.1、§1.3、§8、§10、两份 README、台账与 §5 提示词的说法一致。
- **临界情形。** C_π²=2πλ² 未判定，见 §0 第 4 条 (iii) 与定理 B′(iii)。
- **推论 7.1。** 不计为新成果，见 §0 第 1 条及推论 7.1 后的说明。
- **O3 状态。** O3 记为 partially_proved，与台账和 HEAD 的对照一致；子命题为 reviewed，增量复核为 pending。
- **正式状态。** 正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 OPEN；原 prolate 目标仍为 partially_resolved。
- **Friedrichs 延拓。** 全文只在 §10 路线 (c) 中出现一次，是禁止性提示，没有任何调用。§5 提示词中同样只作禁止性提示。
- **量词遗漏。** 唯一一处在根 README 的导航条目，见 O3I-01。

## 7. 是否需要再次增量复核

不需要，前提是按建议只作文字性处置。O3I-01–O3I-07 只涉及导航、台账摘要、改动摘要、承载注记、证据文档以及记号与 ref 的一致性，不触及任何定理、引理、证明或数值。

处置时，作者应按惯例自检以下各项：

- 正文没有新的数学改动；
- 台账的 history 只追加，不改旧条目；
- 两份 README 的旧文本仍是现文本的后缀；
- 改动文件的哈希重新记入 final-validation；
- 本报告已链接到正文 §11 与处置文件 §4；
- 6 处「待核」标记已清除。

若处置时改动了任何定理、引理、证明或常数，则应另做增量复核。

## 8. 复核人文件清单

以下文件都在 `/home/user/work/o3-review/incremental-scratch/` 下，后一列为 sha256。

| 文件 | sha256 |
|---|---|
| my-proof.diff | `1ad4354ea46528437f3cf1a1f972c263d2b7251a5f84186ef4f2ea38ecfdb477` |
| rerun/route-c-o3-unified-check.py | `a8e440eb95f7f6de11308dacd4e6dbbf65d0beb63852e81993da09e66a7bfe57` |
| rerun/rerun.out.txt | `5cb70f3a7c1d6a071450f48948d35486d9f3f9c394cbdbbebd51e4b1b695578a` |
| tools/scan_u.py | `a86077072aa7c7f44c269c890e5de4ac25dd566a41fdf1d8e993f6316e0446b8` |
| tools/scan_c.py | `47ff1b58f61c84d0a1385cd239186aee3b5a2c87f1abe604c55e55dc0436e960` |
| tools/table_cols.py | `c37dd590213a974a96c74919abfd75fc0c43064d286700510a97b17726f2a4e2` |
| tools/check_added_records.py | `e8f026997de95955b01dfc32d96520f17c8e42cdfaa9fccb5e71a5cefb3df6ea` |
| tools/check_refs.py | `a8f3c2a4445be99e7b9c7efae1e4185450c1716d37cb892e7448fcd14471ff4e` |
| tools/check_prior.py | `83680a9945e131e459e74fc50627b7da4370a713b29974770fff8887db802630` |
| tools/check_progress.py | `9c7202a5509a368044ad6b674e6632303af8f24222bc1262ad4854602257edc3` |
| tools/check_progress2.py | `802c433623d3819780e7acd658c09f0fe29e3ac1ebf4acb346029555783f613d` |
| tools/check_progress3.py | `8b8dd2ed48515002f241035beca7435a38a4d60738c1b1ea27852730bc08a0d0` |
| tools/reconstruct_frozen_out.py | `6beb5192f55e6638b1c937273adda8bc410f1535de8a0398db998b15214e4aca` |
| tools/reconstruct_frozen_out2.py | `30df936c8d8e65ce28bad16b2a7244de273523aff48612ac7ba5ae349a67c94e` |
| tools/indep_note61.py | `a699aa158857adb83601b5d9573354103c97885bd9eec83c5e0e3ae5256af4e2` |
| tools/indep_note61.out.txt | `d14f1bf5067630a580916c10b6a04fefbdd5fece9827e2bd2721b342c9b86dd8` |
| tools/indep_note83.py | `ba6e278ea90b5f2aa9704c8f4654fcf3e05a3bceb32ba6fc6eb12ed75ca6ce50` |
| tools/indep_note83.out.txt | `8f291472dceacb1962e7b3a90a87104610a24aa232c93d19f1b9c93e0a5aa86d` |
| prior/prior_route-c-progress.json | `57b193e1f776fdb2e14b998d606c9be4cc7f7999943ca42c8c4fc611def403c4` |
| prior/prior_README.md | `42b48f4a14f9ebd00548f080eac9e5a59eb4c0a3b7f266c2608d1f34551515d5` |
| prior/prior_proofs_README.md | `1dbf52abe20495146830bb6dec9bd073d552ab0c108f6c607ec73d0423f2c6c3` |
| headrec/Library/route-c-progress.json（HEAD 复原件） | `26e477d73d324da67c8ee0176903f64b1860231a01b07f90d32132061404edd0` |
| headrec/Library/README.md（HEAD 复原件） | `b67ec3154b6a06b86814fe16d15d925876151e900a97656c8c920fe5da3f0aa8` |
| headrec/Library/proofs/README.md（HEAD 复原件） | `aef85a2f08d78dcad55d4bd35719f073a8b2e7af0206910ddaeb26a7becfa320` |

## 9. 复核人声明

- 本复核只在 `/home/user/work/o3-review/incremental-scratch/` 中写入文件，未修改 `/home/user/RH` 或只读快照中的任何文件。
- 未运行 session_open.py，未做任何 git 提交、推送或创建 PR，未联网。
- 一切 Python 均以 `python3 -I` 运行。
- 本报告只引用直读过的语料、Library 文件与本人的计算，不引用任何未经直读的文献。
- PASS 结论只针对哈希为 `936a594d…19d04b88` 的处置后正文，以及 §0 表中所列哈希的证据、台账与 README。
