# O4-ARCH-FINITE-SECTIONS 最终独立增量复核报告

被审本地子命题：O4-ARCH-FINITE-SECTIONS（NCG-RH Route C 计划 O4 的阿基米德部分：原有限截断 $E_NWE_N$ 的预解行为，$\mathcal P=\varnothing$、主要情形 $\sigma=\frac12$、一切 $\lambda>0$）。本报告是最终独立增量复核，只核查作者对完整独立对抗复核（PASS；BLOCKER 0／MAJOR 0／MINOR 8＋可选 1，编号 O4R-01–O4R-09）所作的文字处置，以及随之更新的台账、两个 README、补充原文摘录与下一项研究提示词。复核人不是作者，没有修改任何被审文件，也没有开始新研究。正式基线 audit_twenty_seven 不变。

下文「第 N 行」指处置后正文 `library/proofs/route-c-o4-archimedean-finite-sections.md` 的行号；「冻结稿第 N 行」指 `library/evidence/route-c-o4-arch-audited-draft.md` 的行号；「处置第 N 行」指 `library/reviews/route-c-o4-arch-review-disposition.md` 的行号；「原报告」指 `library/reviews/route-c-o4-arch-adversarial-review.md`。

## 0. 被审对象、哈希、复核方式与操作边界

### 0.1 被审对象与哈希

下表 sha256 均为本复核人实测值，全部与任务给定值一致。

| 文件 | 行数／大小 | sha256 | 结果 |
|---|---|---|---|
| `route-c/proofs/route-c-o4-archimedean-finite-sections.md`（处置后正文） | 288 行，70 268 字节 | 945a1ba4ffc0d67f1dbb1d75ea63a27497b204b0a78addc054f1466cebbe562a | 一致 |
| `route-c/evidence/route-c-o4-arch-audited-draft.md`（完整复核所审冻结稿） | 286 行，64 749 字节 | 92ec14942b5a0901838031cb67b31a81dd0a9f88c8b527be3657b7854c2f7797 | 一致；与原报告 §0 所记冻结稿哈希、行数、字节数相同 |
| `route-c/reviews/route-c-o4-arch-adversarial-review.md`（完整复核原报告） | 632 行 | 0ff0d42cc762b9e14afaef70448cabaad2d97f24844464e95177075e54733a28 | 一致 |
| `route-c/reviews/route-c-o4-arch-review-disposition.md`（处置文件） | 103 行 | bbdaabc1793fe53ecb1dcf27c9df1612d5b58aba001b5b7f1ba8c3758e8072ca | 一致 |
| `route-c/evidence/route-c-o4-arch-check.py` | — | fe1e6073c6fbedce05513b27c9eadb931cba2bac4875c1a31bb045e310238308 | 一致；与原报告 §4.1 所记相同（未改） |
| `route-c/evidence/route-c-o4-arch-check.out.txt` | — | 99d694257bc57d04941ed088acec654a9f68f51b316609a10bc13f0ae678ed5d | 一致；与原报告 §4.1 所记相同（未改） |
| `route-c/evidence/route-c-o4-arch-input-excerpts.json` | — | 0ef5eda6d8f4fa4c7da6c824ec22c101cc1065311609a213d430064b69cd6c2a | 一致 |
| `route-c/evidence/route-c-o4-arch-input-excerpts-supplement.json`（新增） | — | 5ddc42ea82b949e8976f16679d40be2ddb8610346a0b7e09588fe69b687c9c4b | 一致 |
| `route-c/evidence/route-c-o4-arch-preincremental-validation.json`（作者机械校验，`result: PASS`） | — | 9e65f69255f4ef49786ae73a86ad61a56d96883fd40971dbcb85196ee877a63e | 一致 |
| `route-c/route-c-progress.json` | — | d5e9e77f5249a88664f643a10d75ac5ba9b1f1cb0a8174a901eb8351a2786233 | 一致 |
| `README.md` | — | 4301a91f687431daef723731706b1d42b74c5bf3698d4d38ad1e41cea6077c30 | 一致 |
| `route-c/proofs/README.md` | — | 83437dc5be9a5a737a0a633f123104abec31c44bf87cfedc8271de9ca43a7c3e | 一致 |
| `route-c/evidence/route-c-o4-arch-prior-artifacts.json`（轮前清单，415 条） | — | 07a031a840ec3e330fdf31b5e731d65e5dfec5b1d359fa768c614dbe7d8784d0 | 与作者校验文件 `post_disposition_sha256` 所记一致 |
| `route-c/evidence/route-c-o4-arch-prior-metadata.json` | — | 3f7a8585c8ed696c89d7320daf299c6e2a6feb0128b5c95fc4ca784fc09d7a10 | 同上 |
| `NCG-RH-audit_twenty_seven.zip` | — | 8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e | 一致 |
| `git-head.txt` | — | 内容 da86ba1b812b5fc770e22197dfd179e31b294cc0 | 与作者校验文件的 `HEAD` 一致 |

### 0.2 快照与输入的完整性

- **相对轮前清单的变化。** 用 `route-c-o4-arch-prior-artifacts.json` 逐条比对 library 快照：415 条中 412 条逐字节不变，0 条缺失；有变化的恰为被允许的三个文件 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`。快照共 426 个文件，清单之外多出 11 个，全部是本次记录 O4 文件：
  - 正文 `route-c/proofs/route-c-o4-archimedean-finite-sections.md`；
  - 复核相关文件两份：`route-c/reviews/route-c-o4-arch-adversarial-review.md`、`route-c/reviews/route-c-o4-arch-review-disposition.md`；
  - 证据与校验文件八份：`evidence/route-c-o4-arch-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, input-excerpts-supplement.json, preincremental-validation.json, prior-artifacts.json, prior-metadata.json}`。

  与完整复核时（422 个文件＝415＋7）相比，新增的正是原报告、处置、补充摘录与作者机械校验四个文件；正文由「与冻结稿逐字节相同」变为处置后的版本。没有越出允许范围的改动。
- **轮前元数据。** `route-c-o4-arch-prior-metadata.json` 中三份 base64（轮前 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`）解码后的 sha256 分别为 12bfe8fa…11f5、4148b5a6…8028、647cb99e…6d2f，与其自记的 sha256 及轮前清单三条一致。§5 的台账与 README 比对以这三份解码文件为基准。
- **git 状态。** `git-status.txt` 显示三个被允许的文件为 `M`，O1–O4 的 Library 文件均为未跟踪的本地新增；O4 的 11 个新增文件全部在列。作者校验文件内嵌的 `git_status` 缺 `route-c-o4-arch-preincremental-validation.json` 一行，这是因为它在写出自身之前采集，与工作区的 `git-status.txt` 不矛盾。
- **正式 audit_twenty_seven 语料。** `input-corpus/MANIFEST.json` 共 2468 条，逐条 sha256 与字节数全部一致，无缺失；盘上 2469 个文件，多出的一个是 `history/corpus-audit_thirty/MANIFEST.json` 本身。zip 的 2469 个成员（前缀 `NCG-RH/`）与解包逐字节相同。这与原报告 §2.1 的记录相同。

### 0.3 复核方式

1. **完整性。** 核对 0.1 的哈希与 0.2 的快照差异（本人脚本，不复用作者的校验脚本；作者校验文件只作对照）。
2. **差分审计。** 对冻结稿与处置后正文分别用 GNU `diff` 与 `difflib.SequenceMatcher(autojunk=False)` 做完整差分，再逐块做字符级差分，把每一处改动归到 O4R-01–O4R-09、§11／状态行或「未申报」（§3）。另核对 9 个陈列公式与 5 个式号。
3. **逐条处置。** 对照原报告 §5 的 O4R-01–O4R-09 与处置 §2 表，逐条核对正文的实际文字；对新增论证逐步手推（§2、§3.3）。
4. **引用核对。** 逐处直读上游原文：O3B（`route-c/proofs/route-c-o3-lc-boundary-data.md`）的 §3.1–§3.3、引理 3.2、定理 C、引理 3.4、命题 D1、定理 D2、命题 D3、定义 5.3、定理 E；O3U（`route-c/proofs/route-c-o3-unified-chain-averaging.md`）的定理 B′ 与推论 8.1；O1 的命题 F；`input-corpus/90-INDEX.jsonl` 中 A-PR-ARCHIMEDEAN、A-PR-ARCHIMEDEAN-WKB、A-CHAIN-BOUNDARY-PHASE、UNVER-DISCRETE-WKB-ERROR 的记录；以及补充摘录 JSON 与解包原文的逐字比对。
5. **数值。** 作者脚本复制到本人草稿区，以 `python3 -I` 原样复跑并 `cmp` 比对输出；另写与作者代码不共享的小脚本，逐项核对处置中引用的数值（[A] 的逐十倍程变化幅度、[T] 链 1 的读数、[D] 的 $\theta'$、[L] 的读数与 $n$ 的范围、§9 与注 5.2 中引用的完整复核数值）以及 O4R-02 的 Möbius 代数（§4）。
6. **台账与导航。** 以轮前解码文件为基准，对 `route-c/route-c-progress.json` 做结构化逐键比对；核对两个 README 的前置条目与旧文本后缀（§5）。
7. **提示词。** 把处置 §5 的提示词与 O3 第二轮处置 `route-c/reviews/route-c-o3-lcbd-review-disposition.md` §5 的提示词逐字比对，并对照 `records/local-materials.md` 的共同执行规则（§5）。
8. **未完成标记。** 在被审文件与全 Library 中检索「待核」「not_yet_run」「待完整复核」等标记（§5.5）。

### 0.4 操作边界

- **写入。** 只在 `/home/user/work/o4-review/incremental-scratch/` 中写文件（本报告、`work/` 下的脚本、差分与复跑输出、轮前元数据的解码副本）。没有写 `/home/user/RH`，没有写工作区其它任何位置（包括 `/home/user/work/o4-review/` 下的其它目录），没有修改任何被审文件。
- **禁止事项。** 没有做任何 git 操作；没有运行 session_open.py；没有联网；没有分配 rev；没有改正式语料。
- **Python。** 一律以 `python3 -I` 运行（Python 3.13.16；numpy 2.5.3、sympy 1.14.0、mpmath 1.3.0；环境无 scipy）。若干只读检查以 `python3 -I -`（脚本经标准输入）在快照或解包目录内执行：它们不写文件（解码副本除外，写入本人草稿区），且 `-I` 含 safe_path，`sys.path` 不含当前目录，不会从被审目录导入代码。此处如实说明。
- **工具日志。** 工具框架会把过长的命令输出自动另存到其会话目录（不在本人写入目录内，非本人创建）；这些只是本人命令的标准输出副本。
- **文献。** 本报告不引用、不依赖任何未经直读的文献；所用经典事实只有 91-SOURCES 清单条目与 00-PROTOCOL-WRITE「背景与外部定理的界线」所列背景（谱定理、Fubini／Tonelli、von Neumann 扩张理论、Hilbert／Banach 空间与向量值全纯函数的基本性质），以及初等代数。
- **代理。** 本任务只有本复核人一位，没有派生其它代理。

## 1. 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 6／可选 2／信息 3。**

**处置的忠实与完整。**
- O4R-01–O4R-09 九条都已按原报告的意见落实到正文，内容正确（§2）。
- 完整差分的 33 个改动区全部可归到某一条处置、§11 或状态行；处置 §2 表所述的改动在差分中逐一可见，没有「申报了而未做」的项（§3.2）。
- 唯一未逐字申报的改动是输入表 A 记录行「承重」栏指针的改写，它属 O4R-07(2) 的范围且正确（O4I-11，信息）。
- 有三处应改而未改的文字：两处属 O4R-05 的同步，即 §1.2 O3B 条与 Q-INDEP 的列举（O4I-01）；一处是完整复核后未更新的状态，即 §10 路线 audit_one 的「待完整复核」（O4I-04）。
- [A] 一条，处置没有照搬原报告建议的「±0.005」，改写为「不超过 0.012」。按输出，这一偏离是正确的（§4.2）。

**数学内容。**
- 9 个陈列公式与 5 个式号逐字未动。
- 新增论证都严密，且只用已审输入：
  - 引理 3.3 的 $\sup_j\lVert V_j^{-1}\rVert<\infty$；
  - 引理 3.4(b) 的局部有界、连续与 $\ell^2$ 值整函数论证，以及 (d) 常数的一致性（$\lvert y_j\rvert\le e^s\lvert y_{j_*}\rvert$、$s$ 的界、$y_{j_*}$ 为 $z$ 的多项式、一致收敛，均与 O3B 原文相符）；
  - 引理 3.4(e) 的新 Möbius 矩阵（诱导 $m[b]$，行列式 $p\times q$）；
  - 命题 C4(c) 在图范数下的全纯性、$\beta$ 的图范数连续性与 $\partial_\mu\beta(P)=\beta(\partial_\mu P)$；
  - 命题 C3 的无条件等价式（由 O3B 定理 D2(iii) 的参数唯一性）；
  - 定理 B(ii) 对比较参数取下确界的加强：原证明本已对 $\vartheta$ 一致，记号已改全，§0 第 3 条已同步。
- 「数学内容不变」在实质上成立：没有已证结论被削弱，也没有加入未证断言。但处置的汇总句「唯一的陈述改动是 O4R-09(1) 的加强」字面上不准确。C2 括注的改正、C3 的新等价式、引理 6.1 的 Banach 假设、推论 D1 的弱形式假设也是陈述层面的改动，虽都已在 §2 表中申报（O4I-03）。

**引用。**
- O3U 定理 B′(i)(ii) 与推论 8.1(b) 的弱形式、O1 命题 F 只供数值，都与原文相符。
- A-PR-ARCHIMEDEAN-WKB 推论 4.1 的状态（`THM-COND`，以 UNVER-DISCRETE-WKB-ERROR 为条件）与内容相符；A-PR-ARCHIMEDEAN 只给 WKB 角，也相符。
- 补充摘录 JSON 与本人副本 `records/audit_thirty/records.jsonl` 第 752 行逐键逐字相同（§2）。

**证据。**
- 作者脚本原样复跑（16.1 秒），输出与库内逐字节一致。
- 处置改写的 [A][G][T][L] 与注 5.2 的数字都与输出相符；引用的完整复核数字与原报告一致，出处正确（§4.2、§4.3）。
- 本人另写的独立核验确认了 O4R-01 的改正（§4.4）：按改正规则选长，到 $m_{sa}$ 的中位距离为 $0.002$／$0.016$ 个半径；按旧规则为 $0.39$／$0.39$。

**台账、导航与提示词。**
- **台账。** 只改了被允许的部分：O4 任务、原目标 UNVER-C-PROLATE-REALIZATION（两个列表只追加，note 只改尾部）、`recommended_next_task`（O4→O3）、`local_research`、history 末尾追加一条。其余逐字不变。O4 记 `partially_proved`、子命题记 `reviewed`、正式 audit_twenty_seven 仍 `OPEN`，与正文、处置和原报告 §6 一致，没有过强表述。
- **README。** 两个 README 都是前置新条目，旧文本原样保留为后缀。
- **提示词。** 处置 §5 的提示词与 O3 第二轮处置 §5 相比恰好只有所列的三处改动，用户的长期约束逐字保留（§5）。

**六条 MINOR（均不影响任何已证结论）：**
- O4I-01：O4R-05 的同步不完整：§1.2 O3B 条、Q-INDEP（及输入表 O1 行）、台账 `conditional_input` 仍漏列命题 C3。
- O4I-02：「两链规范参数相等即可使推论 B′(ii) 成为无条件结论」不准确：B′(ii) 指定的 $N_k$ 要求两链都为 $\frac\pi2$。见于处置 §5（含提示词）、台账两处与正文 §10。
- O4I-03：处置汇总句「唯一的陈述改动是 O4R-09(1) 的加强」漏列了其它陈述层面的改动。
- O4I-04：正文 §10 路线 audit_one 仍写「待完整复核」。
- O4I-05：§9 [T] 预言「$O(N_k^{-1/2})$」的出处写作推论 B′(ii)，不准确（应为 (5) 第二式与 B′(ii) 的证明）。
- O4I-06：`route-c/proofs/README.md` 把推论 D2 归入「极限点情形」。

两条可选：O4I-07（「C3 末句」的字面歧义）、O4I-08（台账对下一项研究提示词的指针未提本次记录更新版）。三条信息：O4I-09–O4I-11。

**是否需要再做增量复核：不需要。** 六条 MINOR 都可在回填「待核」时以局部文字修改完成，不涉及任何定理、证明、公式或证据输出；修改应在处置 §4 逐条记录。若回填时对定理陈述或证明作了超出建议的实质改动，则应对该部分另做增量复核。待回填的标记共 6 处「待核」与台账 1 处 `not_yet_run`，位置见 §5.5。

## 2. 逐条处置核对表

| 编号 | 原报告的问题与建议 | 处置是否正确、完整 | 所在位置（处置后） | 核对要点与备注 |
|---|---|---|---|---|
| O4R-01 | C2 括注的规范形式漏 $+\frac\pi2$ | 正确、完整 | 命题 C2（第 203 行） | 由 $\theta^{sa,\rm can}_r=\theta^{sa}_r-\Theta^{(r)}_\infty$ 与 $\Theta^{(r)}_{n+1}-\Theta^{(r)}_\infty=\sqrt{\kappa(n+1)}+O(n^{-1/2})$（O3B (7)），主条件 $\Theta^{(r)}_{n_r(k)+1}+\frac\pi2\to\theta^{sa}_r$ 恰等价于 $\sqrt{\kappa(n_r(k)+1)}+\frac\pi2\to\theta^{sa,\rm can}_r\pmod\pi$。这与定理 B(i) 的 $\vartheta_r(N)=\sqrt{\kappa(n_r+1)}+\frac\pi2+O(N^{-1/2})$ 同一换算，与推论 B′(ii) 的 $\sqrt{\kappa N_k/2}\to0$（即 $\varphi_{N_k}\to\frac\pi2$）一致；在猜想 6.2 下即 $\sqrt{\kappa(n_r(k)+1)}\to0$，也对。主条件、证明与余项逐字未动。独立数值（§4.4）：按改正规则选长，到 $m_{sa}$ 的距离中位数为 $0.002/0.016$ 个半径，按旧规则为 $0.39/0.39$ |
| O4R-02 | (1) 引理 3.4(e) Möbius 矩阵第一行符号；(2) C4(c) 的 $T^{(0)}_0$ 应指极小算子 | 正确、完整 | 引理 3.4(e) 证明（第 141 行）；C4(c) 证明（第 227 行） | (1) 新矩阵 $\bigl(\begin{smallmatrix}q_2&-q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$ 诱导 $m[b]=-(q\times b)/(p\times b)$，行列式 $p\times q$（手推与 sympy，§3.3(4)、§4.4）。(2) 「链 0 的极小算子 $\mathfrak J^{(0)}_0$」与 O3B 引理 D4、命题 D1(iv) 的记号一致，逻辑不变（若 $T^{(0)}_\vartheta$ 半有界，其限制 $\mathfrak J^{(0)}_0$ 亦然，与 O3B 命题 D3(e) 矛盾） |
| O4R-03 | (1) $z\mapsto\beta(P(z))$ 在紧集上的有界性未写出，影响 (b)(d) 与 C4(c)；(2) 引理 6.1 应为 Banach 空间 | 正确、完整；新增论证严密 | 引理 3.3 证明（第 125 行）；引理 3.4(b)(d) 证明（第 141 行）；C4(c) 证明（第 227 行）；引理 6.1（第 211 行） | 逐步核对见 §3.3(1)(2)(3)(5)：$\lvert y_j\rvert\le e^s\lvert y_{j_*}\rvert$ 确在 O3B 引理 3.2 的证明中；$s\le C(1+\sup_K\lvert z\rvert)$ 由引理 3.3 证明的界对一切 $j\ge j_*$ 成立；$\Phi_{j_*}=I$，故 $y_{j_*}=V_{j_*}^{-1}W_{j_*}(u)$ 是 $z$ 的多项式；一致收敛、连续性与 $\ell^2$ 值整函数的结论成立。C4(c) 的图范数全纯性（$\mathfrak JP=zP$）、$\beta$ 在图范数下的连续性（O3B 命题 D1(i) 的级数表示与 Cauchy–Schwarz）、$\partial_\mu\beta(P)=\beta(\partial_\mu P)$ 均成立。引理 6.1 的应用只在 HS 类（Hilbert 空间）。记号 $y_{j_*}(u)$ 与 §1.1 的 $y_j(u)$ 同名，见 O4I-10（信息） |
| O4R-04 | 「与相位选取无关」「陈述不变」略强 | 正确、完整 | Q-EQUIVARIANT（第 102 行）；注 4.1（第 156 行） | 新表述与原报告建议一致。规范相位本身满足 $\Theta^{\rm can}_n-\Theta_n+\Theta_\infty=O(n^{-1/2})$（O3B (7)）。差为 $c+O(n^{-1/2})$ 的相位下，参数变化 $O(n^{-1/2})$，由引理 3.4(d) 的 Lipschitz 性被 (3)(4) 的速率吸收；一般渐近相位只得 $o(1)$。「O3B 定义 5.3」确为渐近相位的定义，「O3B 命题 D3(c)」确给出 $T_\theta[\Theta]=T_{\theta+c}[\Theta']$。式中常数 $c$ 未定义且与 $c=2\pi\lambda^2-\frac14$、$c(z)$ 同名，见 O4I-10（信息） |
| O4R-05 | C3 末句以猜想 6.2 为条件，但输入表与 §10 未单列 | 实质正确；同步不完整 | §1.3（第 62 行）；输入表（第 71 行）；C3 陈述与证明（第 207、209 行）；§10（第 270、271 行） | C3 的无条件等价式与「至多属于二者之一」正确，确由 O3B 定理 D2(iii) 的参数唯一性得出（§3.3(6)）。§1.3、§1.4 输入表、§10 两栏已一致标注。但：§1.2 O3B 条（第 54 行）仍写「猜想 6.2 只进入推论 B′ 与 §7 的条件式」；Q-INDEP（第 102 行）与输入表 O1 行（第 73 行）列举 $T_{sa}$ 参数／定义的使用位置时漏 C3；台账 `conditional_input` 仍写「only as the hypothesis of Corollary B'(ii)」（O4I-01）。改写后的 C3 最后一句同时含无条件与条件两部分，「C3 关于 $T_{sa}$ 的末句」的指称有字面歧义（O4I-07，可选） |
| O4R-06 | 「适用路线至少三种」把 audit_eight 算入 | 正确、完整 | §2 表后（第 100 行）；§10（第 277 行） | 新文字只把 audit_one（audit_three 为其推论）与 audit_two（余项取自 audit_one）列为阿基米德链的适用机制，audit_eight 只在极限点区域（命题 D）；audit_four–audit_seven 逐条给出不适用的原因，与表中各行一致。这符合共同执行规则：`records/local-materials.md` 第 11 行「默认展开至少三种……适用路线较少时说明原因，不凑数」，`route-c/route-c-plan.md` 第 140 行、`route-c/route-c-alternatives.md` 第 14 行同义。表中八条路线保留，处置 §3 的理由合理 |
| O4R-07 | (1) O3U B′(i) 漏 $\eta$ 条件；(2) $4\lambda\sqrt{\pi M}$ 相位的出处；(3) O1 命题 F 只用于数值；(4) D1 只需弱形式 | 正确、完整 | §0 第 6 条（第 29 行）；§1.2（第 51、53、56 行）；输入表（第 73、83 行）；注 5.1（第 189 行）；推论 D1（第 241 行）；§8（第 247 行） | (1) 与 O3U 定理 B′(i)(ii) 原文逐句相符（「若 $c_*\eta<\frac14$（特别地 $\eta=0$），两条链都是极限圆」「(ii) 对 $\eta$ 不作小性要求」）。(2) `records/audit_thirty/records.jsonl` 第 752 行 A-PR-ARCHIMEDEAN-WKB：status `THM-COND`，hyp 含 UNVER-DISCRETE-WKB-ERROR，concl 的 COR 4.1 为 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+c_{1/2}(\mu)M^{-1/2}+O(M^{-3/2})$，正文写作 $+O(M^{-1/2})$，是减弱后的正确形式；第 294 行 A-PR-ARCHIMEDEAN（THM）的 THM 4 只给 $\theta_m=t_1m^{-1/2}+\cdots$，$t_1=2\sqrt P$，$P=\pi\lambda^2$，部分和主项为 $4\sqrt{PM}=4\lambda\sqrt{\pi M}$；第 295 行 A-CHAIN-BOUNDARY-PHASE 的 hyp 确写该形状；输入表的 ref「Cor 4.1、4.2」与记录相符。补充摘录 JSON 的记录与本人副本 `records/audit_thirty/records.jsonl` 的该行逐键逐字相同（键序相同），其 `index_sha256` 与本人副本一致。(3) 作者脚本的 `kappa_O1` 正是 O1 (11)，只用于 [T][K]；正文证明不用该递推。(4) O3U 推论 8.1(b) 原文即「在 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ 下」，且 $(\mathrm S)\Rightarrow(\mathrm S^{\rm w})$。台账与 §10 audit_eight 条仍写 $(\mathrm S)$，不错，见 O4I-09（信息） |
| O4R-08 | §9 四处证据描述与两个无据数字 | 正确、完整 | §9 引言与 [A][T][L] 行（第 251、257、260、265 行）；注 5.2（第 191 行） | 逐项与输出相符（§4.2），引用的完整复核数字与原报告逐一相符且注明出处（§4.3）。[A] 处置没有照搬原报告建议的「$\pm0.005$」：输出中 $10^2\to10^3$ 的降幅达 $0.009$，「$\pm0.005$」不成立；改写的「不超过 $0.012$」成立，偏离正确。[T] 预言的出处写作「推论 B′(ii)」不准确，见 O4I-05 |
| O4R-09（可选） | (1) B(ii) 可写成对比较参数一致；(2) [G] 报相对误差；(3) [T] 打印全部 $N_k$ | (1) 正确；(2) 部分采纳，合理；(3) 不采纳，理由合理 | 定理 B(ii) 陈述与证明（第 165、173 行）；§0 第 3 条（第 21 行）；§9 [G]（第 256 行） | (1) 原证明本已对 $\vartheta$ 一致，加强完全由原论证覆盖，记号已改全（§3.3(7)）；常数未写入定理。(2) 改为「最大绝对误差」并指向原报告 §3.3 的相对误差检验，与脚本输出相符。(3) 改脚本须重新冻结证据，而 [T] 的描述已按 O4R-08 改正，对可选项不采纳是合理的 |
| 状态行、§11 | — | 正确 | 第 3 行；第 286–288 行 | 原报告与冻结稿的哈希正确；复核实例更替的说明与处置 §1、原报告 §0 一致；两处「待核」为待回填项（§5.5） |

**是否遗漏建议。** 原报告 §5 的建议无一遗漏；O4R-09(3) 的不采纳已在处置 §3 说明。原报告 §6 对台账的建议（resolved_scope 与 remaining_gap 的写法）已落实，见 §5.1。

## 3. 差分审计

### 3.1 规模与方法

- **两种差分一致。** GNU `diff`（普通格式）给出 33 个改动区；`difflib.SequenceMatcher(autojunk=False)` 按行给出同样的 33 个非 equal 操作码，位置逐一相同。`diff -u` 把相邻区并成 17 个块，共 35 个 `-` 行、37 个 `+` 行，合计 72，与作者校验文件的 `proof_diff_vs_frozen_draft_changed_lines_minimal: 72` 一致。作者另记的 82 是 `difflib.unified_diff` 默认（autojunk，按 `split('\n')` 切行）的计数，本人复算也得 82；差别只来自 junk 启发式，校验文件已注明。
- **公式未动。** 两版各有 9 个陈列公式、5 个式号 (1)–(5)，逐字相同；作者校验文件记的 `display_equation_count: 9`、`numbered_equation_count: 5` 属实。
- **逐块细查。** 对每个改动区再做字符级差分（`work/hunks.py`，输出 `work/hunks.txt`），据此归类。

### 3.2 逐块归类

行号为处置后正文的行号（冻结稿行号相同，最后一块除外）。

| 区 | 行 | 改动内容 | 归属 |
|---|---|---|---|
| 1 | 3 | 状态行：「草稿，待完整独立对抗复核」改为「完整独立对抗复核 PASS……；最终独立增量复核待核」 | 状态行（待核 1） |
| 2 | 21 | §0 第 3 条 (ii)：加「且与比较参数无关」与 $\inf_\varphi$ | O4R-09(1) 的同步 |
| 3 | 29 | §0 第 6 条：$(\mathrm S_{\mathcal P,\sigma})$ 改为「O3U 推论 8.1(b) 的弱形式输入 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$（$(\mathrm S_{\mathcal P,\sigma})$ 即足够）」 | O4R-07(4) |
| 4 | 51 | §1.2 O1 条：命题 F「只供 §9 的 $\kappa_m$ 计算，不承重」 | O4R-07(3) |
| 5 | 53 | §1.2 O3U 条：B′(i) 补 $c_*\eta<\frac14$（特别地 $\eta=0$），B′(ii)「对 $\eta$ 不作小性要求」；推论 8.1「极限点一侧只需其弱形式」 | O4R-07(1)(4) |
| 6 | 56 | §1.2 语料记录条：「$4\lambda\sqrt{\pi M}$ 规范」改归 A-CHAIN-BOUNDARY-PHASE；显式相位写在 A-PR-ARCHIMEDEAN-WKB 推论 4.1（THM-COND）与 A-CHAIN-BOUNDARY-PHASE 的 hyp；A-PR-ARCHIMEDEAN 只给 WKB 角；补充摘录的指针 | O4R-07(2) |
| 7 | 62 | §1.3：「命题 C1–C4（C3 关于 $T_{sa}$ 的末句以猜想 6.2 为条件）」 | O4R-05 |
| 8 | 71 | 输入表猜想 6.2 行：「只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式」 | O4R-05 |
| 9 | 73 | 输入表 O1 行：命题 F 另列为「否（只供 §9 [T][K]）」 | O4R-07(3) |
| 10 | 83 | 输入表 A 记录行：并入 A-PR-ARCHIMEDEAN-WKB（`THM-COND`，Cor 4.1、4.2）与说明；「承重」栏的指针由「否（§0 第 7 条）」改为「否（§1.2、注 5.1 的对照）」 | O4R-07(2)；指针改动未在处置 §2 逐字列出，但属同一处置范围且正确（§0 第 7 条本不提这三条记录），见 O4I-11 |
| 11 | 100 | §2 表后：路线计数改写，逐条写 audit_four–audit_seven 不适用的原因 | O4R-06 |
| 12 | 102 | Q-EQUIVARIANT：规范相位或差为 $O(n^{-1/2})$ 的相位保持速率；一般渐近相位只得 $o(1)$ | O4R-04 |
| 13 | 125 | 引理 3.3 证明补 $\sup_j\lVert V_j^{-1}\rVert<\infty$（$V_j\to V_\infty$ 可逆） | O4R-03（原报告 §3.4 第 1 步） |
| 14 | 141 | 引理 3.4 证明：(b) 补「局部有界与连续」一段；(d) 开头注明常数对 $z\in K$ 一致；(e) Möbius 矩阵第一行改为 $(q_2,-q_1)$。(a)(c)(f) 与 (e) 其余文字逐字未动（已程序核对） | O4R-03(1)、O4R-02(1) |
| 15 | 156 | 注 4.1：同区 12 | O4R-04 |
| 16 | 165 | 定理 B(ii) 陈述：加 $\inf_{\varphi\in\mathbb R/\pi\mathbb Z}$ 的形式与「无论怎样选比较参数」 | O4R-09(1) |
| 17 | 173 | 定理 B(ii) 证明：「记 $\vartheta:=\varphi_N+\Theta^{(0)}_\infty$」改为「任取 $\varphi$，记 $\vartheta:=\varphi+\Theta^{(0)}_\infty$」，三处 $\varphi_N\to\varphi$，结尾加「从而对 $\varphi$ 一致」；计数论证一字未动 | O4R-09(1) |
| 18 | 189 | 注 5.1：删「与 A-PR-ARCHIMEDEAN」，补显式相位的出处 | O4R-07(2) |
| 19 | 191 | 注 5.2：删「约 0.999」，改由 §9 [D] 的 $\theta'$ 读数与完整复核 §3.10 的三个数说明 | O4R-08 |
| 20 | 203 | 命题 C2 括注：加 $+\frac\pi2$ 与「在猜想 6.2 下即 $\sqrt{\kappa(n_r(k)+1)}\to0\pmod\pi$」 | O4R-01 |
| 21 | 207 | 命题 C3 陈述：加无条件等价式与「至多属于二者之一」，原末句改写为「在猜想 6.2 下（两参数相等）$T_{sa}$ 不在朴素族中（条件式）」 | O4R-05 |
| 22 | 209 | 命题 C3 证明：加「关于 $T_{sa}$ 的等价式由 O3B 定理 D2(iii) 的参数唯一性」 | O4R-05 |
| 23 | 211 | 引理 6.1：赋范空间改为 Banach 空间（本文件只用于 HS 类） | O4R-03(2) |
| 24 | 227 | 命题 C4(c) 证明：全纯性改引引理 3.4(b) 的证明，加 $\mathfrak JP(z)=zP(z)$、$\beta$ 在图范数下连续与 $\partial_\mu\beta(P)=\beta(\partial_\mu P)$；$T^{(0)}_0$ 改为「链 0 的极小算子 $\mathfrak J^{(0)}_0$」 | O4R-03(1)、O4R-02(2) |
| 25 | 241 | 推论 D1：假设改为 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$（$(\mathrm S)$ 即足够），引用改为推论 8.1(b) | O4R-07(4) |
| 26 | 247 | §8 输入 (1)：补「极限点一侧只需其弱形式」 | O4R-07(4) |
| 27 | 251 | §9 引言：删 $\lvert p\rvert\sim4\times10^4$，改写 $\lambda=\sqrt2$ 的试算并引原报告 §4.2 | O4R-08 |
| 28 | 256–257 | §9 [G]（最大绝对误差、相对误差见原报告 §3.3）；[A]（有界、变化不超过 $0.012$、一般匹配下降） | O4R-09(2)；O4R-08 |
| 29 | 260 | §9 [T]：预言改为 $O(N_k^{-1/2})$（推论 B′(ii)），实测补「链 1 的读数随取整摆动，不单调」 | O4R-08（出处写法见 O4I-05） |
| 30 | 265 | §9 [L]：补「双精度舍入水平」与 60 位精度的 $1.6\times10^{-38}$ | O4R-08 |
| 31 | 270–271 | §10「断点位置」与「障碍类型」：C3 关于 $T_{sa}$ 的末句列为条件式 | O4R-05 |
| 32 | 277 | §10「本次记录选择继续的路线」：只有 audit_one、audit_two 适用于阿基米德链，audit_eight 只在极限点区域 | O4R-06 |
| 33 | 286→286–288 | §11：完整复核与处置摘要、冻结稿哈希、复核实例更替说明、「最终独立增量复核：待核」 | §11（待核 2） |

**结论。** 33 个改动区全部可归到 O4R-01–O4R-09、§11 或状态行。没有越出处置范围的实质改动。唯一未在处置 §2 逐字列出的是区 10 中「承重」栏指针的改写，它属 O4R-07(2) 的范围，方向正确（O4I-11，信息）。处置 §2 表所述的每一项改动都在差分中找得到，没有「申报了而未做」的项。

另一方面，有三处应改而未改的文字：前两处属 O4R-05 的同步，第三处是完整复核后的陈旧状态。
- 第 54 行 §1.2 O3B 条「猜想 6.2……只进入推论 B′ 与 §7 的条件式」，漏 C3。此行不在差分中。
- 第 102 行 Q-INDEP「$T_{sa}$ 的参数只经 O3B 定理 E 进入推论 B′ 与命题 C1–C2」，漏 C3。同一行中只有 Q-EQUIVARIANT 部分按 O4R-04 改动（区 12），Q-INDEP 部分未动。
- 第 272 行 §10 路线 audit_one「全部完成，待完整复核」，完整复核后未更新。此行不在差分中。

见 O4I-01、O4I-04。

### 3.3 新增论证的逐步核对

**(1) 引理 3.3 的 $\sup_j\lVert V_j^{-1}\rVert<\infty$（第 125 行）。** 可容许图卡的定义要求 $V_j\in GL(2,\mathbb C)$（O3B 定义 3.1），且 $V_j\to V_\infty$ 可逆（O3B 引理 3.4）。求逆在 $GL(2,\mathbb C)$ 上连续，尾部一致有界，有限个前项各自有限，故上确界有限。O3B 定理 C(b) 第 1 步本身也用到同一事实。正确。

**(2) 引理 3.4(b) 的「局部有界与连续」（第 141 行）。** 逐句对照 O3B 原文：
- O3B 引理 3.2 的证明确有 $y_{j+1}=(I+\mathfrak r_j)y_j$、$\lVert\mathfrak r_j\rVert\le4\lVert P_j\rVert/\lvert\lambda_j\rvert$、$s:=\sum_j\lVert\mathfrak r_j\rVert$ 与 $\lvert y_j\rvert\le e^s\lvert y_{j_*}\rvert$。
- 引理 3.3 证明中的界 $\lVert\mathfrak r_j\rVert\le C(1+\lvert z\rvert)j^{-3/2}$ 对一切 $j\ge j_*$ 成立：其中各量 $\lVert V_j^{\pm1}\rVert$、$\lvert\lambda^\pm_j\rvert$ 有界，$\lvert\lambda^+_j\rvert^2=(1-\frac1j)^{3/2}$ 有正下界。求和即得 $s\le C(1+\sup_K\lvert z\rvert)$。
- 由 O3B (2)，$\Phi_{j_*}$ 为空积 $I$，故 $y_{j_*}=z_{j_*}=V_{j_*}^{-1}\mathcal K_{j_*}^{-1}W_{j_*}(u)=V_{j_*}^{-1}W_{j_*}(u)$（显式图卡 $\mathcal K=I$）。对 $u=P(z),Q(z)$，各分量 $P_j(z)$、$Q_j(z)$ 是 $z$ 的多项式，$W_{j_*}$ 只含 $u_{j_*}$、$u_{j_*-1}$，$V_{j_*}$ 与 $z$ 无关，故 $y_{j_*}$ 是 $z$ 的多项式。
- 于是 $\lvert\beta(u)\rvert\le C\lvert y_\infty\rvert\le Ce^s\lvert y_{j_*}\rvert$ 在 $K$ 上有界：$(\mathcal A,\mathcal B)=\mathfrak p_\infty(y^++y^-,\ i(y^+-y^-))$，矩阵固定。
- $\lvert y_\infty-y_j\rvert\le\sum_{k\ge j}\lVert\mathfrak r_k\rVert\,\lvert y_k\rvert\le e^s\lvert y_{j_*}\rvert\sum_{k\ge j}\lVert\mathfrak r_k\rVert$，在 $K$ 上一致趋于 0；各 $y_j$ 是 $z$ 的多项式乘常矩阵。故 $y_\infty$ 是连续函数的一致极限，连续（实际为整函数），$p$、$q$ 连续。
- 由 (2) 第二式（证明已延拓到 $j<j_*$）与 $\sup_K\lvert\beta\rvert<\infty$，得 $\lvert P_j(z)\rvert+\lvert Q_j(z)\rvert\le C_Kj^{-3/4}$。于是 $\ell^2$ 尾部 $\sum_{j>n}\lvert P_j(z)\rvert^2\le C_K^2\sum_{j>n}j^{-3/2}$ 在 $K$ 上一致趋于 0。部分和是 $\ell^2$ 值多项式，其紧集上的一致极限是 $\ell^2$ 值整函数（向量值全纯函数的基本性质，经 Cauchy 积分公式）。
- $c(z)=\min_\theta\lvert p(z)\times e(\theta)\rvert$ 是联合连续函数在紧集上取最小，故连续。在 $\mathbb C\setminus\mathbb R$ 中逐点为正，故在紧集上有正下界。

段首写「对紧集 $K\subset\mathbb C$」，含实轴，这正是 C4(c) 所需。论证严密，补上了原报告指出的循环（(2) 只给相对 $\lvert\beta\rvert$ 的界）。

**(3) 引理 3.4(d) 的一致性。** 常数 $\varepsilon_K=\min_{z\in K}c(z)/(2\lvert p(z)\rvert)$；Lipschitz 常数含 $1/(w_*c(z)^2)$（$dm/d\theta=-(p\times q)/(p\times e)^2$，§9 [S4]）、$\lVert P\rVert\le C_K\lvert p\rvert$；尾部常数含 $\lvert q\rvert$、$\lvert q\rvert\,\lvert p\rvert/c(z)$。这些量由 (b) 的证明在 $K\subset\mathbb C\setminus\mathbb R$ 上一致有界，开头一句准确。

**(4) 引理 3.4(e) 的矩阵。** 新矩阵作用于 $b$ 诱导 $(q_2b_1-q_1b_2)/(-p_2b_1+p_1b_2)=-(q\times b)/(p\times b)=m[b]$，行列式 $q_2p_1-q_1p_2=p\times q\ne0$（sympy 核对见 §4.4）。单射性论证因而前后一致。

**(5) 命题 C4(c) 的全纯性（第 227 行）。**
- $P$ 满足包括第 0 行在内的全部行，且 $P(z)\in\ell^2$，故 $P(z)\in\mathrm{Dom}\,\mathfrak J_{\max}$，$\mathfrak J_{\max}P(z)=zP(z)$。
- 于是 $z\mapsto(P(z),\mathfrak J_{\max}P(z))=(P(z),zP(z))$ 是取值于闭图像（$\mathfrak J_{\max}$ 闭）的全纯映射，即在图范数下全纯；其导数仍在图像中，故 $\partial_\mu P\in\mathrm{Dom}\,\mathfrak J_{\max}$。
- O3B 命题 D1(i) 给出 $[u,v]=-\sum_{j\ge0}((\mathfrak Ju)_jv_j-u_j(\mathfrak Jv)_j)$。由 (8)，$\mathcal A(u)=[u,\psi^{\rm s}]/w_*$、$\mathcal B(u)=-[u,\psi^{\rm c}]/w_*$；又 $\psi^{\rm c},\psi^{\rm s}\in\mathrm{Dom}\,\mathfrak J_{\max}$（D1(ii)）。用 Cauchy–Schwarz 得 $\lvert\beta(u)\rvert\le C(\lVert u\rVert+\lVert\mathfrak Ju\rVert)$，即 $\beta$ 在图范数下连续。
- 连续线性泛函与全纯映射复合仍全纯，且与求导交换。所以 $\beta(P(\mu))$ 实解析，$\partial_\mu\beta(P)=\beta(\partial_\mu P)$，此后的 $[P,\partial_\mu P]=w_*\beta\times\partial_\mu\beta$ 合法。

正确，补足了原报告指出的缺口。「链 0 的极小算子 $\mathfrak J^{(0)}_0$」与 O3B 引理 D4、命题 D1(iv) 的 $\mathfrak J^{(r)}_0$、$\mathfrak J_0$ 记号一致；O3B 命题 D3(e) 写作 $T^{(r)}_0$，正文已用文字说明为极小算子，歧义消除。

**(6) 命题 C3 的无条件等价式（第 207、209 行）。** C3 已证朴素截断的子列极限集恰为 $\{T^{\rm can}_{(\psi,\psi+\pi/2)}:\psi\in\mathbb R/\pi\mathbb Z\}$。由推论 B′ 的设定（O3B 定理 E(ii)(iv) 与命题 D3(c)），$T_{sa}=T^{\rm can}_{(\theta^{sa,\rm can}_0,\theta^{sa,\rm can}_1)}$。由 O3B 定理 D2(iii)，与 $\Gamma$ 交换的自伴延拓与 $(\theta_0,\theta_1)\in(\mathbb R/\pi\mathbb Z)^2$ 一一对应，规范参数只差固定平移，唯一性保持。
- 故 $T_{sa}$ 属于朴素族，当且仅当存在 $\psi$ 使 $\theta^{sa,\rm can}_0\equiv\psi$、$\theta^{sa,\rm can}_1\equiv\psi+\frac\pi2$，即 $\theta^{sa,\rm can}_1-\theta^{sa,\rm can}_0\equiv\frac\pi2\pmod\pi$（模 $\pi$ 下 $\pm\frac\pi2$ 相同）。
- 属于原截断族（对角族）则要求差 $\equiv0$（推论 B′(i)）。两者不能同时成立，故「至多属于二者之一」。

正确，且只用已审输入；它确由 O3B 定理 D2(iii) 的参数唯一性得出，与处置的说法一致。在猜想 6.2 下差为 0，故 $T_{sa}$ 不在朴素族中，标为条件式也正确。分类表述的一个字面歧义见 O4I-07。

**(7) 定理 B(ii) 的加强（第 165、173 行）。** 冻结稿的证明在取 $\vartheta:=\varphi_N+\Theta^{(0)}_\infty$ 之后：
- 第一步把 $(R_N(z)-F_z(\cdot))e_0$ 的链 0 分量分为支撑不交的两段，只保留尾段 $\chi_\vartheta\mathbf 1_{(n,\infty)}$。这一步对任意参数成立，与 $\chi$ 无关。
- 其余步骤证明的正是 $\inf_\vartheta\sum_{l>n}\lvert\chi_{\vartheta,l}\rvert^2\ge(w_*\lvert p\rvert)^{-2}(\frac1{16}n^{-1/2}-2C_Kn^{-1})$。其中：$\lvert\zeta_\vartheta\rvert\ge1/(w_*\lvert p\rvert)$ 对 $\vartheta$ 一致；$\epsilon_l$ 的界来自对一切解成立的 (2)；计数中的 $O(1)$、$O(\sqrt n)$ 误差在平移 $\vartheta$ 下一致。

因此对任意 $\varphi$ 取 $\vartheta=\varphi+\Theta^{(0)}_\infty$，原论证逐字覆盖 $\inf_\varphi$ 的形式；陈述中的 $\inf$ 只取在对角族上，与证明相符。证明的记号已改全（陈述、第一步与结尾三处），§0 第 3 条 (ii) 同步。渐近常数 $2^{1/4}/(w_*\lvert p\rvert)$ 没有写入定理，与处置 §3 一致。顺带说明：同一论证实际对链 1 参数任意的一切与 $\Gamma$ 交换的延拓都成立（$e_0$ 只见链 0）；正文不需要这一点，不作要求。

### 3.4 「数学内容不变；唯一的陈述改动是 O4R-09(1) 的加强」

- **已证结论。** 没有任何已证结论被削弱，也没有加入未经证明的断言；新增的论证都正确（3.3）。在这个意义上，「数学内容不变」可以接受。
- **字面申报不准确。** 处置第 38 行的「唯一的陈述改动是 O4R-09(1) 的加强」字面上不成立。除定理 B(ii)（及 §0 第 3 条）之外，以下也是定理类陈述层面的改动：
  - **命题 C2 陈述的括注**：错误的规范形式被改正（O4R-01）；
  - **命题 C3 陈述**：新增无条件等价式与「至多属于二者之一」（O4R-05），是一条新的（虽然简单的）断言；
  - **引理 6.1 的假设**：由赋范空间改为 Banach 空间（O4R-03(2)），使引理正确；
  - **推论 D1 与 §0 第 6 条的假设**：由 $(\mathrm S_{\mathcal P,\sigma})$ 减弱为 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$（O4R-07(4)），即结论加强。由 O3U 推论 8.1(b) 成立。
  
  此外，注 4.1、Q 检验的措辞改为精确的速率条件（O4R-04）。这些改动都已在处置 §2 表中逐条列出，内容也都正确；问题只在汇总句漏列。见 O4I-03。

## 4. 数值、证据与复跑

### 4.1 原样复跑

- **过程。** 把 `library/evidence/route-c-o4-arch-check.py`（sha256 fe1e6073…0308，与完整复核所审版本相同）复制到 `incremental-scratch/work/rerun/`，在该目录内以 `python3 -I` 原样运行，标准输出与标准错误分别重定向。脚本不读任何文件。
- **结果。** 用时 16.1 秒（real 0m16.131s；完整复核记 19.4 秒，正文写「约 20 秒」），stderr 为空。输出 sha256 为 99d694257bc57d04941ed088acec654a9f68f51b316609a10bc13f0ae678ed5d，`cmp` 判定与库内 `route-c-o4-arch-check.out.txt` **逐字节一致**。
- **结论。** 处置 §3「证据脚本与输出不改」属实：两文件的哈希与原报告 §4.1、§4.4 所记相同，复跑输出逐字节相同。

### 4.2 处置所改证据描述与输出的逐项比对

用本人脚本 `inc_checks_parse.py` 解析库内输出后逐项复算（不经作者代码）。

| 处 | 处置后的文字 | 输出（复算） | 判断 |
|---|---|---|---|
| [A] 范围 | 原截断 $0.78\sim0.93$、朴素 $0.64\sim0.78$、一般 $0.20\sim0.79$ | 原截断 $0.780\sim0.932$；朴素 $0.637\sim0.783$；一般 $0.204\sim0.785$ | 一致 |
| [A] 变化幅度 | 原截断与朴素截断的逐十倍程最大值变化不超过 $0.012$（处置：最大变化 $0.011$） | 八行中，相邻十倍程之差的绝对值最大 $0.009$（原截断 $10^2\to10^3$：$0.789\to0.781$、$0.791\to0.782$、$0.930\to0.922$、$0.932\to0.923$）；各行极差最大 $0.011$（$z=i$ 与 $z=2+i$ 的链 1 原截断）；最大升幅 $+0.005$（朴素：$0.778\to0.783$、$0.637\to0.642$） | 「不超过 $0.012$」与「最大变化 $0.011$」（按极差）都成立。输出只印三位小数，真实极差至多 $0.012$，故 $0.012$ 的写法计入了舍入。原报告建议的「$\pm0.005$ 以内」只对升幅成立，对 $10^2\to10^3$ 的降幅（$0.008\sim0.009$）不成立；处置未照搬，改写正确 |
| [A] 一般匹配 | 随 $n$ 下降 | 四行都严格单调下降：$0.509\to0.204$、$0.592\to0.205$、$0.785\to0.345$、$0.732\to0.346$ | 一致 |
| [A] $e_0$ 列 | 尾部乘 $n^{1/4}$ 在 $n=10^4,10^5$ 处约 $0.001$ | 四组均为 $0.001$（$n=10^3$ 为 $0.001\sim0.005$） | 一致（未改） |
| [G] | 最大绝对误差 $1.7\times10^{-11}$，矩阵元最大 $0.2$ | 三个 $\delta$ 均为 $1.7\times10^{-11}$，$\max\lvert\text{inverse}\rvert=0.201$ | 一致 |
| [T] 子列 | $0.0004\sim0.04$，链 1 的读数随取整摆动，不单调 | 链 0：$0.0144, 0.0057, 0.0040, 0.0037, 0.0004, 0.0010, 0.0004, 0.0009$；链 1：$0.0421, 0.0192, 0.0113, 0.0030, 0.0192, 0.0118, 0.0135, 0.0074$（$N_k=354,\dots,32799$） | 数值一致；链 1 确不单调。链 0 在末端也有小幅回升（$0.0004\to0.0010$、$0.0004\to0.0009$），正文只点名链 1，不算错（信息） |
| [T] 预言 | 子列偏差 $O(N_k^{-1/2})$（推论 B′(ii)） | — | 预言的阶正确：矩阵元偏差由 (5) 第二式的 $O(N^{-1/2})$ 与 $\varphi_{N_k}-\frac\pi2=O(1/k)=O(N_k^{-1/2})$ 合成。但推论 B′(ii) 本身只陈述 HS 余项 $O(N_k^{-1/4})$，出处写法不准确，见 O4I-05 |
| [L] | $10^{-14}\sim3\times10^{-12}$，处于双精度舍入水平，截断值从 $n=500$ 起已在数值上收敛 | 链 0：$1.05\times10^{-14}\sim2.40\times10^{-12}$；链 1：$8.23\times10^{-15}\sim3.40\times10^{-13}$；$n=500,1000,\dots,16000$，读数大体随 $n$ 增大 | 一致。读数随 $n$ 增大正是舍入累积的特征，与「舍入水平」的判读相符 |
| 注 5.2 引 [D] | $\theta'(5.5)\approx6.3$，$\theta'(0)\approx0.06$ | $\theta'(5.5)=6.3137$，$\theta'(0)=0.06307$（另有 $\theta'(-20)=0.0565$、$\theta'(20)=0.0762$，与注 6.2 的「$0.06\sim0.08$」一致） | 一致 |

### 4.3 正文与处置中引用的完整复核数值

| 引用处 | 引用内容 | 原报告出处 | 判断 |
|---|---|---|---|
| §9 引言 | $\lambda=\sqrt2$：$\lvert p\rvert\approx8.5\times10^4$、$w_*(p\times q)\approx1.44$（「复核报告 §4.2」） | §4.2「本复核人 [M4] 用最小二乘粗算得 $\lvert p\rvert\approx8.5\times10^4$，$w_*(p\times q)=1.44$」；§4.3 表 [M4] 同 | 一致，出处正确 |
| §9 [G] | 相对误差的检验见「完整复核 §3.3」 | §3.3：indep2 [C2a] 相对误差 $\le1.4\times10^{-14}$；indep1 [D2] 相对差 $\le2.1\times10^{-12}$ | 一致 |
| §9 [L] | 60 位精度 $\lvert g_{500}-g_{1000}\rvert\approx1.6\times10^{-38}$（「复核报告 §3.11」） | §3.11「[M2] 用 60 位精度重算……$1.6\times10^{-38}$（$n=500$）」 | 一致 |
| 注 5.2 | 峰在 $\mu\approx5.494$、半高全宽约 $4.4\times10^{-4}$、$(5,6)$ 内质量约 $0.9986$（「复核报告 §3.10」） | §3.10「indep4 [V4]：峰在 $\mu=5.4941$，半高全宽 $4.4\times10^{-4}$，$(5,6)$ 中的质量 $0.9986$」 | 一致；并已注明本文件脚本不输出这三个数 |
| 处置 §1 | 复跑 19.4 秒；九个独立脚本；约 2000 个 $N$ 的扫描与 $2^{1/4}/(w_*\lvert p\rvert)$ 吻合；60 位精度对照 | 原报告 §4.1、§4.3、§3.7 | 一致 |

### 4.4 复核人的独立核验（与作者代码不共享）

- **O4R-02(1) 的 Möbius 代数（sympy，`inc_checks_parse.py` [M]）。** 新矩阵 $\bigl(\begin{smallmatrix}q_2&-q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$ 作用于 $b$ 诱导的分式线性映射恒等于 $m[b]=-(q\times b)/(p\times b)$，行列式恒等于 $p\times q$；旧矩阵诱导 $-m[b]$，行列式为 $-p\times q$。与原报告 [M1a] 一致。
- **O4R-01 的选长规则（`inc_check_c2_rule.py`，不用任何图卡）。** $\lambda=1$、$\sigma=\frac12$、$z=i$，链推进到 $3\times10^5$：
  - $\kappa_m$ 按 O1 (11) 递推计算，与 mpmath 求积 $2\int_0^\lambda h_{2m}$ 在 $m=0,1,5,20$ 处相差 $\le2.7\times10^{-16}$；
  - $m_{sa}$ 取 κ-匹配截断（命题 C1）在末端窗口的平均；$\theta^{sa,\rm can}_r$ 由 $j^{3/4}\kappa^{(r)}_j$ 对 $\cos/\sin\sqrt{\kappa j}$ 的最小二乘得到：$1.5718$（链 0）、$1.5680$（链 1）；
  - 把 Dirichlet 截断按 $\phi(n)=\sqrt{\kappa(n+1)}\bmod\pi$ 分组。按改正后的规则（$\phi(n)+\frac\pi2\approx\theta^{sa,\rm can}_r$）选出的约 5 300 个长度，到 $m_{sa}$ 的距离中位数为 $0.0021$（链 0）、$0.0155$（链 1）个半径；按冻结稿印出的规则（$\phi(n)\approx\theta^{sa,\rm can}_r$），中位数为 $0.390$、$0.386$ 个半径，最小值也有 $0.357$、$0.381$；距离最小的 $\phi$ 分格中心为 $0.026$（格宽 $\pi/60$），落在改正规则的目标 $\approx0$（模 $\pi$）上。
  
  这独立确认了 O4R-01 的改正，也与原报告 indep6 [K3] 的量级（正确规则 $0.0005\sim0.0039$、印出规则 $0.38\sim0.57$ 个半径）相符。
- **§9 引言「$\lambda=\sqrt2$ 时边界值的模大得多」（`inc_check_envelope.py`）。** 以 $\max_{j\in[1.5\times10^5,3\times10^5)}j^{3/4}\lvert P_j(i)\rvert$ 作 $\lvert p\rvert$ 的粗代理（渐近地介于 $\lvert p\rvert/\sqrt2$ 与 $\lvert p\rvert$ 之间）：$\lambda=1$ 时为 $1.39\times10^2$，$\lambda=\sqrt2$ 时为 $8.49\times10^4$，后者与原报告的 $8.5\times10^4$ 相符。「大得多」属实。

以上数值只作对照，不承担任何结论；本报告对各条处置的判断都基于 §2、§3 的手推与原文核对。

## 5. 台账、README 与下一项研究提示词

### 5.1 台账 `route-c/route-c-progress.json`

**改动范围。** 以轮前解码副本（sha256 647cb99e…6d2f）为基准作结构化比对，结果如下。
- **顶层。** 键的集合与顺序不变。改动只在五处：`recommended_next_task`、`original_goals`（只动第 3 项，即 UNVER-C-PROLATE-REALIZATION）、`tasks`（只动 O4）、`history`、`local_research`。其余 14 个顶层键、其它 20 个任务、其它 5 个原目标逐项相同。
- **逐字不变。** 新旧两版都恰好等于 `json.dumps(…, indent=2, ensure_ascii=False)` 加末尾换行。因此结构相同的部分在文本上也逐字相同。
- **history。** 长度 76→77，前 76 条逐项相同；只在末尾追加 `O4_arch_finite_sections_full_review` 一条，内容与处置一致。
- **recommended_next_task。** 由 "O4" 改为 "O3"，与处置 §5 所记的用户决定、两个 README 一致。

**UNVER-C-PROLATE-REALIZATION（`original_goals[2]`）。**
- `proof_files`、`audit_files` 只追加：分别添加 O4 正文与完整复核原报告。各原目标历来只列复核报告、不列处置，此处同例。
- `local_resolution_note` 只改尾部：与旧文本的公共前缀为 351 个字符，旧尾「与 (iii) 未解。原目标整体……」换成新尾「未解；子问题 (iii)：O4 首个子命题……本地 reviewed（……），O4 partially_proved；(iii) 的 P≠∅ 部分（需指定实现，缺 (M1)–(M4)）未解。原目标整体 partially_resolved；正式 audit_twenty_seven OPEN，Z1 未执行。」。
- 新尾的量词准确：原截断不强不弱收敛、子列极限恰为对角族；$T_{sa}$ 为子列极限当且仅当两链规范参数相等，在猜想 6.2（NUM）下成立；另列对象不替代原序列。
- 在增量复核前写「本地 reviewed」，与上一轮的惯例相同：O3B 在其增量复核前即记为 reviewed，且完整复核原报告 §6 写明「处置 §5 后可记 reviewed」。

**O4 任务（`tasks[20]`）。** 逐字段核对：

| 字段 | 内容 | 判断 |
|---|---|---|
| `status` | `partially_proved`（原 `not_started`） | 正确。符合 `status_definitions`「仅部分子命题已证；必须链接证明并标明复核情况」与原报告 §6 的意见 |
| `proof_files`、`audit_files`、`audit_disposition_files` | O4 正文；完整复核原报告；处置 | 正确。增量复核报告待本复核之后追加 |
| `evidence_files` | 8 个：audited-draft、input-excerpts、prior-artifacts、prior-metadata、check.py、check.out.txt、preincremental-validation、input-excerpts-supplement | 与快照中的 8 个 O4 证据文件一一对应 |
| `resolved_scope` | 七项无条件结论与三项条件式 | 与正文一致，沿用原报告 §6 的建议写法，无过强表述。推论 D1 仍写作 $(\mathrm S_{\mathcal P,\sigma})$，未用弱形式（不错，O4I-09）。未提 C3 的新等价式与 B(ii) 的加强形式，属省略，不算过强 |
| `remaining_gap` | 猜想 6.2 的两链相等；一般 $(\mathcal P,\sigma)$ 的各项输入；$\sigma\ne\frac12$ 的提议选择；Z1 未执行 | 与正文 §1.3、§8、§10 一致 |
| `next_action` | 回到 O3，执行 O3 第二轮处置 §5 的提示词；「若证得两链规范参数相等（两链都等于 π/2 即足够），O4 推论 B′(ii) 即成为无条件结论」 | 后一句的逻辑不准确（O4I-02）；只指向 O3 第二轮处置 §5，未提本次记录处置 §5 的更新版（O4I-08） |
| `full_audit_result` | PASS 0/0/8＋可选 1，并概述各条处置 | 与处置一致。「mathematical content unchanged」的汇总口径见 O4I-03 |
| `completed_subclaims[0]` | id O4-ARCH-FINITE-SECTIONS，status `reviewed`；scope、remaining_gap 与任务级相同；`numerical_conjecture`「none new」 | 正确。`conditional_input` 写「Conjecture 6.2 (NUM) only as the hypothesis of Corollary B'(ii)」，漏 C3 末句与 §7 的子列部分（O4I-01） |
| `z1_followups` | 定理 B 拟作 S-FINITESECTION-FLOW 的严格对应；S-CONST-WSA 旁注；B′(ii) 以猜想 6.2 为条件 | 与正文 §10 的「登记事项」一致 |
| `full_scope_coverage` | `not_covered_archimedean_part_only`；decision 写明阶 $N^{-1/4}$ 尖锐、不强不弱收敛、子列极限刻画、$T_{sa}$ 的判据（在猜想 6.2 下成立）、另列对象、$\mathcal P\ne\varnothing$ 只有条件式或定性结论且缺 (M1)–(M4) 时指定实现未定义；`formal_index_status_unchanged: OPEN` | 准确，量词恰当 |

**local_research。** 改动 8 键：
- `current_task`：O3→O4；`current_subclaim`：O3-LC-BOUNDARY-DATA→O4-ARCH-FINITE-SECTIONS；
- `incremental_review`：PASS→`not_yet_run`，预期的待回填项；
- `next_task`：O4→O3；`previous_subclaims_this_task`：`[]`，O4 的首个子命题，正确；
- `round_started_by`、`next_round_decided_by`：分别指向 O3 第二轮处置 §5.1（本次记录 O4 提示词）与 §5（下一项研究 O3 提示词），与处置一致；
- `next_task_reason`：含「a proof that the two chains have equal canonical parameters would also make O4 Corollary B'(ii) unconditional」，同 O4I-02。

未改的 7 键里，`current_task_status: partially_proved`、`current_subclaim_status: reviewed`、`full_review: PASS` 对 O4 仍然正确，`formal_baseline: audit_twenty_seven`、`formal_index_unchanged: true` 不变。

### 5.2 两个 README

- **结构。** `README.md` 与 `route-c/proofs/README.md` 都在首行前置「当前 O4」条目并空一行。旧文本完整保留为后缀，程序判定 `endswith(old)` 均为真。两个链接（正文、处置）的相对路径都正确。
- **`README.md` 的新条目。** 与正文一致，量词恰当：
  - 共同空间与嵌入（$R_N(z)=(E_NWE_N-z)^{-1}E_N$ 按补零算子理解，与正文定义相同）；压缩恒等式；定理 A 的 $n^{-1/4}$；
  - $\varphi_N$ 与 HS 余项，「阶不可改进（对一切比较参数）」反映了 O4R-09(1)；
  - 不强不弱收敛、子列极限恰为对角族、极限点充满 Weyl 圆、算子范数振荡 $1/\lvert\mathrm{Im}\,z\rvert$；
  - 「$T_{sa}$ 是子列极限当且仅当两链规范参数相等（在 O3B 猜想 6.2（NUM）下成立，$N_k=\lceil2k^2\pi^2/\kappa\rceil$，条件式）」；另列对象「均另列，不替代原序列」；
  - 「$\mathcal P\ne\varnothing$ 只有条件式或定性结论（推论 D1、D2，THM-COND）」；
  - 下一项研究「O3 第二轮处置 §5 的提示词……更新版见本次记录处置 §5」。
- **`route-c/proofs/README.md` 的新条目。** 大体准确，但「命题 D 与推论 D1、D2（极限点情形；实际 $\mathcal P\ne\varnothing$ 为 THM-COND）」把推论 D2（类 (L) 的极限圆区域）也归入「极限点情形」，见 O4I-06。

### 5.3 下一项研究提示词（处置 §5）

**逐字比对。** 把处置 §5 代码框（第 60–93 行）与 O3 第二轮处置 `route-c/reviews/route-c-o3-lcbd-review-disposition.md` §5 的代码框（第 96–128 行）按行、再按字符比对（`work/prompt_diff.py`），差异恰为处置 §5 所列的三处：
1. **首段。** 阅读清单在「第二个子命题 route-c-o3-lc-boundary-data.md」后加「、O4 首个子命题 route-c-o4-archimedean-finite-sections.md」，「四者」改为「五者」；「O1、O2 与 O3 前两个子命题的已审成果不重证」改为「O1、O2、O3 前两个子命题与 O4 首个子命题的已审成果不重证」。
2. **现状。** 在猜想 6.2 一段之后新增一段（第 73 行），概述 O4 首个子命题的结论及其与猜想 6.2 的关系。
3. **结尾约束段。** 「不开展 O4 或 Z1」改为「不开展 O4 的后续子命题或 Z1」。

其余文字逐字相同。用户的长期约束全部原样保留：遵守 `records/local-materials.md` 与 HANDOFF、基线 audit_twenty_seven、只写 Library、不运行 session_open.py、不分配 rev、不提交不推送、每回合至多三位代理、结束时发送下一项研究提示词等。

**三处改动的内容。**
- 第 1、3 处准确。
- 第 2 处的事实陈述准确：HS 渐近于对角族、阶 $N^{-1/4}$ 且不可改进、不强不弱收敛、子列极限恰为对角族、推论 B′(i) 的等价式、O4 保持 partially_proved。但其中「只要证得猜想 6.2 中两链规范参数相等（σ=1/2 时两链都为 π/2 即足够），O4 推论 B′(ii)（$T_{sa}$ 为 $N_k=\lceil2k^2\pi^2/\kappa\rceil$ 子列的极限）即成为无条件结论」逻辑不准确：沿该 $N_k$ 有 $\varphi_{N_k}\to\frac\pi2$，所以推论 B′(ii) 需要两链都等于 $\frac\pi2$，而不只是相等。仅证得相等时，无条件成立的是推论 B′(i) 的「$T_{sa}$ 是某个子列的极限」。见 O4I-02。处置 §5 第 55 行的改动说明有同一问题。

### 5.4 处置文件的其它部分

- **§1。** 复核实例更替、工作区内容、结论与认可范围，与原报告 §0、§1、§2.1、§4.1、§6 一致。
- **§3。** 不改脚本、不写入渐近常数、路线计数、猜想 6.2 地位不变，四条理由都成立。
- **§6。** 本次记录约束与三位代理的说明，与 HANDOFF 的「每用户回合至多三位代理」相符。

### 5.5 「待核」等未完成标记

供作者在本复核之后回填，共 6 处「待核」与 1 处台账值。作者校验文件记 `pending_markers_left: 6`，与前 6 处相符。
1. 正文第 3 行（状态行）：「最终独立增量复核待核（§11）」。
2. 正文第 288 行（§11 末条）：「最终独立增量复核：待核。」
3. 处置第 3 行：「最终独立增量复核待核（§4）」。
4. 处置第 49 行（§4）：「待核。」
5. `README.md` 第 1 行（新条目）：「最终增量复核待核」。
6. `route-c/proofs/README.md` 第 1 行（新条目）：「最终增量复核待核」。
7. `route-c/route-c-progress.json` 第 2169 行：`local_research.incremental_review: "not_yet_run"`（预期）。

此外还有几项无标记的回填：
- O4 任务的 `audit_files` 与原目标的 `audit_files` 待追加本报告；
- O4 任务与子命题条目尚无 `incremental_audit_result` 字段；
- history 待追加增量复核一条。

全台账另有 5 处「待核」，在 history[56]、[58]、[60]、[62]、[64]（J2、J3 的历史条目），均为轮前已有，与本次记录无关。

**不是待回填项、而是陈旧状态的文字。** 正文第 272 行 §10 路线 audit_one「已检验到哪步：全部完成，待完整复核」。它不在作者的 6 处之内，完整复核已经 PASS，应改写（O4I-04）。

## 6. 逐条发现

没有 BLOCKER，没有 MAJOR。六条 MINOR、两条可选、三条信息。所有发现都在文字、引用、量词、导航与台账层面，不影响任何已证结论。

### O4I-01（MINOR）O4R-05 的同步不完整：猜想 6.2 与 $T_{sa}$ 参数的使用位置仍有几处漏列命题 C3

**位置：**
- 正文第 54 行（§1.2 O3B 条）；
- 正文第 102 行（Q-INDEP）与第 73 行（输入表 O1 行的「承重」栏）；
- 台账第 1798 行 `tasks[O4].completed_subclaims[0].conditional_input`。

**问题：**
1. 第 54 行仍写「猜想 6.2 为 `NUM`，只进入推论 B′ 与 §7 的条件式」。这与处置后的输入表第 71 行（「只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式」）、§1.3 与 §10 不一致，正是 O4R-05 所指的同一问题。
2. Q-INDEP 写「$T_{sa}$ 的参数只经 O3B 定理 E 进入推论 B′ 与命题 C1–C2」；输入表 O1 行写定理 A、C、推论 D「是（推论 B′、命题 C1–C2）」。但处置后 C3 新增的无条件等价式也用到 $T_{sa}$ 及其规范参数 $\theta^{sa,\rm can}_r$（经 O3B 定理 E 与命题 D3(c)）。
3. 台账写「Conjecture 6.2 (NUM) only as the hypothesis of Corollary B'(ii)」，漏了 C3 末句与 §7 的子列部分。

**证据：** 原文见上。差分（§3.2）中，第 54 行未动；第 73、102 行虽分别因 O4R-07(3)、O4R-04 有改动，但上述列举的文字未动。

**建议的最小修改：**
- 第 54 行改为「只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式」；
- Q-INDEP 与输入表 O1 行的括注补「命题 C3（关于 $T_{sa}$ 的等价式）」；
- 台账 `conditional_input` 改为「…only as the hypothesis of Corollary B'(ii), the last clause of Proposition C3 and the subsequence part of section 7」。

### O4I-02（MINOR）「两链规范参数相等即可使推论 B′(ii) 成为无条件结论」在逻辑上不准确

**位置：**
- 处置第 55 行（§5 改动说明 2）；
- 处置第 73 行（§5 提示词新增段）；
- 台账第 1787 行（O4 `next_action`）与第 2171 行（`local_research.next_task_reason`）；
- 正文第 282 行（§10「建议下一项研究任务」，冻结稿已有，原报告未指出）。

**问题：** 推论 B′(ii) 的陈述是「若 $\theta^{sa,\rm can}_0=\theta^{sa,\rm can}_1=\frac\pi2$，则沿 $N_k=\lceil2k^2\pi^2/\kappa\rceil$，$R_{N_k}(z)\to(T_{sa}-z)^{-1}$」。处置 §5 的提示词也把它注为「$T_{sa}$ 为 $N_k=\lceil2k^2\pi^2/\kappa\rceil$ 子列的极限」。沿该 $N_k$ 有 $\varphi_{N_k}\to\frac\pi2$，所以要它成立，两链参数必须都等于 $\frac\pi2$，仅相等是不够的。若只证得两链相等、公共值 $\theta^*\ne\frac\pi2$：
- 由推论 B′(i)，$T_{sa}$ 仍是原截断沿 $\varphi_{N_k}\to\theta^*$ 的某个子列的极限；
- 但沿 $N_k=\lceil2k^2\pi^2/\kappa\rceil$ 的极限是 $T^{\rm can}_{(\pi/2,\pi/2)}\ne T_{sa}$。

提示词里的括注「σ=1/2 时两链都为 π/2 即足够」给出的是充分条件，主句却说相等即足够。下一项研究的优先候选正是猜想 6.2，这一句会影响对「证到哪一步即可」的判断。

**证据：** 推论 B′(i)(ii) 的陈述（第 181、183 行）与定理 B(iii)。

**建议的最小修改：** 统一改为：「若证得两链规范参数相等，则『$T_{sa}$ 是原截断某个子列的极限』（推论 B′(i) 的成立部分）即为无条件结论；若进一步证得两链都为 $\frac\pi2$（σ=1/2），则推论 B′(ii)（沿 $N_k=\lceil2k^2\pi^2/\kappa\rceil$）也成为无条件结论。」台账与 `next_task_reason` 同步。

### O4I-03（MINOR）处置汇总句「唯一的陈述改动是 O4R-09(1) 的加强」不准确

**位置：** 处置第 38 行；正文 §11 第 286 行与台账 `full_audit_result` 的「数学内容不变／mathematical content unchanged」口径相同。

**问题：** 除定理 B(ii)（及 §0 第 3 条）外，处置还在以下定理类陈述上作了改动：
- 命题 C2 陈述括注的改正（O4R-01）；
- 命题 C3 陈述新增无条件等价式与「至多属于二者之一」（O4R-05）；
- 引理 6.1 的假设由赋范空间改为 Banach 空间（O4R-03(2)）；
- 推论 D1 与 §0 第 6 条的假设由 $(\mathrm S_{\mathcal P,\sigma})$ 减弱为 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$，即结论加强（O4R-07(4)）。

这些改动都已在处置 §2 表中逐条申报，内容也都正确（§3.3、§3.4），没有任何已证结论被削弱或加入未证断言；问题只在汇总句漏列。

**证据：** §3.2 的区 3、20、21、23、25。

**建议的最小修改：** 处置第 38 行改为：「已证结论无一削弱，未加入未证断言；陈述层面的改动为：定理 B(ii) 的加强（O4R-09(1)）、C2 括注的改正（O4R-01）、C3 新增的无条件等价式（O4R-05）、引理 6.1 的 Banach 假设（O4R-03）与推论 D1 的弱形式假设（O4R-07(4)）。」正文 §11 可同样补一句。

### O4I-04（MINOR）§10 路线 audit_one 的「待完整复核」在完整复核后未更新

**位置：** 正文第 272 行（§10 路线 audit_one：「已检验到哪步：全部完成，待完整复核」）。

**问题：** 完整复核已 PASS，此句成为陈旧状态。它不在作者校验文件所记的 6 处待回填标记之内，处置中也没有提到。上一轮 O3B 正文 §10 的同类条目写作「全部完成并经完整复核」。

**证据：** 原文；差分中该行未动。

**建议的最小修改：** 改为「全部完成，经完整复核（PASS）」；最终增量复核的结果可在回填时一并写入。

### O4I-05（MINOR）§9 [T] 行预言的出处写作「推论 B′(ii)」不准确

**位置：** 正文第 260 行（§9 [T] 的「预言」栏）。

**问题：** 预言「子列偏差 $O(N_k^{-1/2})$」本身正确：
- 被测量是单个矩阵元除以半径；
- 其偏差由 (5) 第二式的 $O(N^{-1/2})$ 与 $\lvert m_{\varphi_{N_k}}-m_{\pi/2}\rvert\le L_K\lvert\varphi_{N_k}-\frac\pi2\rvert=O(1/k)=O(N_k^{-1/2})$ 合成，后者用推论 B′(ii) 证明中的 $\sqrt{\kappa N_k/2}=k\pi+O(1/k)$ 与引理 3.4(d)。

但推论 B′(ii) 只陈述 HS 余项 $O(N_k^{-1/4})$，括注「（推论 B′(ii)）」读来像是该阶的出处，二者不符。

另有两点无需修改的附带说明（信息）：
- 该行对象写作 $\langle e_0,R_{N_k}e_0\rangle$，对链 1 实际是 $\langle e_1,R_{N_k}e_1\rangle$（脚本取链 1 的 $f_0$），冻结稿已然；
- 链 0 的读数在末端也有小幅回升（§4.2）。

**证据：** §4.2；推论 B′(ii) 与 (5) 的陈述。

**建议的最小修改：** 括注改为「（(5) 第二式与推论 B′(ii) 的证明）」，或「（矩阵元，由 (5) 与 $\varphi_{N_k}-\frac\pi2=O(1/k)$）」。

### O4I-06（MINOR）`route-c/proofs/README.md` 新条目把推论 D2 归入「极限点情形」

**位置：** `route-c/proofs/README.md` 第 1 行：「命题 D 与推论 D1、D2（极限点情形；实际 P≠∅ 为 THM-COND）」。

**问题：** 推论 D2 讨论的是 O3B 类 (L) 的极限圆区域（定性的不收敛），不是极限点情形；按字面，括注覆盖了 D2。根 README 的写法（「两链极限点时原截断收敛（命题 D）……P≠∅ 只有条件式或定性结论（推论 D1、D2，THM-COND）」）是对的。

**证据：** 正文推论 D2（第 243 行）。

**建议的最小修改：** 改为「命题 D 与推论 D1（极限点情形）、推论 D2（类 (L) 极限圆区域，定性）；实际 P≠∅ 为 THM-COND」。

### O4I-07（可选）「C3 关于 $T_{sa}$ 的末句」的指称有字面歧义

**位置：** 正文第 62 行（§1.3）、第 270–271 行（§10 两栏）；台账与输入表的「C3 末句」同。

**问题：** 处置后 C3 的最后一句以分号连接两部分：前半是无条件等价式与「至多属于二者之一」，后半是「在猜想 6.2 下……（条件式）」。按字面，「末句」包含前半的无条件结论，于是 §10「严格：……C1–C4（C3 关于 $T_{sa}$ 的末句除外）」会把新增的无条件等价式也排除在严格结论之外。这只会低估、不会高估结论；句中已标「无条件地」与「（条件式）」，读者大多能辨认。

**建议的最小修改：** 把第 207 行的「；在猜想 6.2 下」改为「。在猜想 6.2 下」，使「末句」只指条件式一句。

### O4I-08（可选）台账对下一项研究提示词的指针未提本次记录更新版

**位置：** 台账第 1787 行（O4 `next_action`）、第 2171 行（`local_research.next_task_reason`）；正文第 282 行。

**问题：** 三处都只指向 O3 第二轮处置 §5 的提示词。实际下一项研究提示词是本次记录处置 §5 的更新版（三处最小更新）。根 README 已写「更新版见本次记录处置 §5」，台账没有写。

**建议的最小修改：** 补「（按 `route-c/reviews/route-c-o4-arch-review-disposition.md` §5 作三处最小更新）」。

### O4I-09（信息）$(\mathrm S^{\rm w})$ 的同步

**位置：** 台账 `resolved_scope` 与子命题 `scope`（推论 D1「(S_{P,σ}) 且 C_π²>2πλ²」）、`conditional_input`（「(S_{P,sigma}) … only for Corollaries D1/D2」）；正文第 274 行（§10 路线 audit_eight「实际链以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件」）。

**说明：** 这些位置仍写 $(\mathrm S)$。由 $(\mathrm S)\Rightarrow(\mathrm S^{\rm w})$，均不错，只是不如处置后的推论 D1 精确。可在回填时顺带统一，不改也可以。

### O4I-10（信息）新增文字中的两处同名记号与背景列举

**位置：**
- 第 102、156 行：「$\Theta'_n-\Theta_n-c=O(n^{-1/2})$」；
- 第 141 行：「$y_{j_*}(u)=V_{j_*}^{-1}W_{j_*}(u)$」。

**说明：**
- 前者的常数 $c$ 未定义（应为 $\lim(\Theta'_n-\Theta_n)$），且与全文设定的 $c=2\pi\lambda^2-\frac14$、引理 3.4(b) 的 $c(z)$ 同名。
- 后者的 $y_{j_*}$ 是 Levinson 变量 $\Phi_j^{-1}V_j^{-1}W_j$，与 §1.1 的 $y_j(u):=A_j(u_{j+1}-u_j)$ 同名。这一同名用法承自 O3B（O3B §3.1 与引理 3.2、定理 C(b) 第 1 步同样两用 $y_j$），且引理 3.3 的证明已声明「沿用 O3B 定理 C(b) 证明的记号」。

上下文都能辨认，不影响正确性；如愿可把前者写成「$\Theta'_n-\Theta_n-c'=O(n^{-1/2})$（$c'=\lim(\Theta'_n-\Theta_n)$）」，后者写作「Levinson 变量 $y_{j_*}$」。

另外，输入表「背景」行（第 78 行）只列「紧自伴算子（紧预解）的谱定理、闭算子与 Riemann 积分交换、Cauchy–Schwarz、Riemann 和」。新增论证还用到向量值全纯函数的几条基本事实：$\ell^2$ 值多项式在紧集上一致收敛的极限是整函数；连续线性泛函与全纯映射复合仍全纯且与求导交换；闭算子的图像是闭子空间。它们在 00-PROTOCOL-WRITE「背景与外部定理的界线」所列背景之内（Hilbert 空间的基本性质；解对参数的解析依赖），冻结稿 C4(c) 原用的「Cauchy 估计」也属此类，不构成外部定理。可在背景行补列，不改也可以。

### O4I-11（信息）输入表 A 记录行「承重」栏指针的改写未逐字申报

**位置：** 正文第 83 行。

**说明：** 「否（§0 第 7 条）」改为「否（§1.2、注 5.1 的对照）」，处置 §2 只写了「输入表把 A-PR-ARCHIMEDEAN-WKB 并入该行」。新指针是对的：§0 第 7 条并不提及这三条记录，它们只在 §1.2 与注 5.1 中作对照。属 O4R-07(2) 的范围，无需修改。

### 关于是否需要再做一次增量复核

上述六条 MINOR 都是局部文字、引用、指针与台账字段的修正，不涉及任何定理、证明或证据脚本。按本报告的建议修改后，作者可在回填「待核」标记时一并完成，并在处置 §4 逐条记录所作修改。**不需要再做一次增量复核。** 只有一种情形例外：若作者在回填时对正文的定理陈述或证明作了超出上述建议的实质改动，则按惯例应对那部分再做增量复核。

## 7. 复核人声明

1. **只做复核。** 本复核人只做复核，没有修改任何被审文件或工作区中的任何文件，没有开始新研究。全部核对、判断、发现分级与本报告的文字都出自本复核人。本报告对完整复核原报告只作引用与核对，没有改动它。
2. **写入范围。** 只在 `/home/user/work/o4-review/incremental-scratch/` 中写文件：本报告、`work/` 下的脚本及其输出、复跑副本、差分文件、轮前元数据的解码副本，以及本报告的分节源文件（`work/sections/`，由 `work/assemble.py` 按顺序拼接成本报告，逐节写盘）。没有写 `/home/user/RH`，没有写工作区其它任何位置（包括 `/home/user/work/o4-review/` 下的 `full-review*`、`reviewer-scratch*` 与 `incremental-review/`）。
3. **禁止事项。** 没有做任何 git 操作；没有运行 session_open.py；没有联网；没有分配 rev；没有改正式语料；没有派生其它代理。
4. **运行环境。**
   - 所有 Python 都以 `python3 -I` 运行（Python 3.13.16；numpy 2.5.3、sympy 1.14.0、mpmath 1.3.0）。
   - 草稿区的脚本只经命令行参数或绝对路径读取工作区文件。另有若干只读的检查以标准输入脚本的方式在快照或解包目录内执行（见 §0.4），其结论已由 `check_integrity_ledger.py` 在草稿区完整复现。
   - `inc_check_c2_rule.py` 第一次运行时因本人脚本的数组长度错误（$\kappa_m$ 数组过短）以 IndexError 中止，未产生结果。已在草稿区就地改正后重跑；下表记录的是改正后的脚本与输出，其 stderr 为空。
   - 工具框架会把过长的命令输出另存到其会话目录，不在本人写入目录内，非本人创建。
5. **经典事实的来源。** 只用 91-SOURCES 清单条目（经 O2、O3B 的 CLASSIC-JacobiDeficiency 等）与 00-PROTOCOL-WRITE「背景与外部定理的界线」所列背景：谱定理、Fubini／Tonelli、von Neumann 扩张理论、Hilbert／Banach 空间与向量值全纯函数的基本性质，以及 Plücker 恒等式一类的初等代数。本复核人未引用任何未经直读的文献。
6. **草稿区文件清单**（目录 `/home/user/work/o4-review/incremental-scratch/work/`；各哈希均在定稿前复算）。

| 文件 | 用途 | sha256 |
|---|---|---|
| `rerun/route-c-o4-arch-check.py` | 作者证据脚本的原样副本 | fe1e6073c6fbedce05513b27c9eadb931cba2bac4875c1a31bb045e310238308 |
| `rerun/rerun-route-c-o4-arch-check.out.txt` | 复跑输出（与库内逐字节一致） | 99d694257bc57d04941ed088acec654a9f68f51b316609a10bc13f0ae678ed5d |
| `rerun/rerun-stderr.txt` | 复跑 stderr（空） | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `rerun/rerun-time.txt` | 复跑耗时 | 8ac8dac71b47e0b702e25e6607c85f6587141a01e921a78925ec6a6b482dd8c1 |
| `check_integrity_ledger.py`／`.out.txt`／`.err.txt` | 哈希、快照对轮前清单、轮前元数据解码、语料 MANIFEST 与 zip、台账结构化比对、README 后缀、未完成标记 | e5dac9be914a705c3963a5b893108205ef86d46d09ccfa899857e8020bd14717／b479cb131d6735cf0bd78ca574c19defc0541ec516846fc080678283386c4ff4／e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `proof-vs-frozen.diff` | 本人重生成的 `diff -u`（冻结稿→处置后正文） | 736bf66927600f53604780d92d5b10c2087405f3621c2943518a6592b500f7d9 |
| `hunks.py`／`hunks.txt` | 逐区字符级差分 | 13f82005947a65f606754fdde4ec93947cee9c9b1fd75460fa88ec17e1a8fc93／ecefd723ec9e4f88c519872690d29ccb6b010b6ae546ef29a4c50b4986ab4d54 |
| `prompt_diff.py`／`.out.txt` | 下一项研究提示词与 O3 第二轮处置 §5 提示词的逐字比对 | 300bd5bc1f77a090bb199e37dfa78d16a47cd9c206732331c053021b25840c22／754e78b028be97474c22909e0aa79cf9de86a040d64c45c16b223eca3dd41dd8 |
| `indep/inc_checks_parse.py`／`.out.txt` | Möbius 代数与 C2 规范换算的符号核对；解析作者输出复算 [A][T][D][L][G] | 3239f020b2cf907890696283233b2fb2f0f80171055e501e1519bfb0da21f67b／46beca363d0328a96876813eae70b68fb4451fe915bc7d5ce096e54c4fad1b9b |
| `indep/inc_check_c2_rule.py`／`.out.txt`／`.err.txt`／`.time.txt` | O4R-01 选长规则的无图卡独立核验 | 9f596e7a1ab85e13cb7c4e0ae03468986f5141507f457ef91f3b0fdf95994e5f／b1c1eec4c454d791ab9076a9ddf243dde105f51a355ecd215583749885581a66／e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855／a9cf421cba17dbfce4810a0afa990c1e1797e63c510dcb8e6363dde7e9282886 |
| `indep/inc_check_envelope.py`／`.out.txt` | $\lambda=1$ 与 $\sqrt2$ 时边界值大小的粗代理 | 4217c394bd14cf04d49cfd13ed47e02c3de83cec403dcf31cd426bb95d3f72d5／4120203337dd28018276886e7241acb256a75b3068b8f2d892a781dcc9e94050 |
| `prior/README.md`、`prior/proofs__README.md`、`prior/route-c-progress.json` | 轮前元数据的 base64 解码副本 | 12bfe8fa3009312d8707f62b21351f53d9d8eea362b798f878745432792911f5、4148b5a6b3eba98193c9dc2ea2b12cf48863562168be64521c55c6488cef8028、647cb99e7d30cc5480616574ec859c7cb71902b29509d7a075019f15084d6f2d |
| `assemble.py` | 把 `sections/` 的分节源文件拼接为本报告 | 10dfd7bc0cdcef2d3c0b17b71ca36f379a0b13a695fb50a9ed0b30222684d52a |
| `sections/*.md`（9 个） | 本报告的分节源文件 | 不单列（其拼接即本报告，其中 `s7.md` 含本表） |
| `../route-c-o4-arch-incremental-review.md` | 本报告 | 文件内不能记录自身哈希，见最终回复 |
