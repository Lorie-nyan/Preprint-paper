# Route C O3 第七子命题 O3-COUNTABLE-LINE-BOUNDARY-DATA（可数谱线调制 prolate 链的 Levinson 型边界数据）处置后的最终独立增量复核报告

复核人：最终独立增量复核（单一任务，专属只读工作区）。复核日期：2026-10-10。正式基线 audit_twenty_seven。

## §0 被审对象、哈希、复核方式与操作边界

**被审对象。** 本地子命题 O3-COUNTABLE-LINE-BOUNDARY-DATA（Route C 计划 O3 的第七个子命题，候选 (c∞)：可数谱线调制 prolate 链在 (C) 与无结构余项可和 (H3⁺) 下的 Levinson 型边界数据、边界辛型与 $U(2)$／$U(1)^2$ 参数化）。冻结稿经完整独立对抗复核：PASS，BLOCKER 0／MAJOR 0／MINOR 9（O3LR-01…O3LR-09）＋可选 3（O3LR-10…O3LR-12）。本报告复核此后的全部处置：
- 处置后正文（相对冻结稿 36 处改动）；
- 证据脚本的标签改动与 [D] 的零频分类，`.frozen` 存档；
- 处置文件（含 §5 的下一项研究提示词）；
- 两份 README 的新首段、台账与预增量校验。

重点是 O3LR-11 写入 §0 与注 5.2 的范围陈述（「$c_*\eta$ 的损失一并去掉，不要求 $c_*\eta<\frac14$，(L∞) 含 O3CL 判据不覆盖的大 $\eta$ 链」），以及 O3LR-01、-02、-03、-10 的数学改动。本报告只复核，不修改任何被审文件，不开展新研究。

**行号约定。** 「第 N 行」若无说明指处置后正文；「冻结稿第 N 行」指冻结稿；「处置第 N 行」指处置文件；台账位置用键路径（`tasks[O3]` 即 `tasks[19]`，`goal` 即 `original_goals[2]`，即 UNVER-C-PROLATE-REALIZATION）。

**哈希。** 全部由本人以 `sha256sum` 与自写脚本实测，与任务说明所给值逐一一致。

| 文件（`library/` 下） | sha256 | 说明 |
|---|---|---|
| `route-c/proofs/route-c-o3-countable-line-boundary-data.md` | `9fdacc5c4ffc14ed23c23fc5ce8f4e9eb55e770bd9190b1a6caa3006cd976c2f` | 处置后正文（86 662 字节，873 个换行） |
| `route-c/evidence/route-c-o3-clbd-audited-draft.md` | `9b707f9f86b3046ac78a9a6b57a08f19720f46e0239debc9f098972f10bb17b0` | 冻结稿（79 571 字节，836 个换行），与完整复核报告 §0 所记相同 |
| `route-c/reviews/route-c-o3-clbd-adversarial-review.md` | `dc8c77788985aa8003bdd4836156a7f041a37bc216cf92babc11c524ea59cf80` | 完整复核原报告（788 个换行），与 `full-reviewer-scratch/` 中的副本逐字节相同（`cmp`） |
| `route-c/reviews/route-c-o3-clbd-review-disposition.md` | `fcb082db608073a10f36db53273a65bb30adfe2e1c7632bf3f65d666daa838e3` | 处置文件（177 个换行） |
| `route-c/evidence/route-c-o3-clbd-check.py` | `c345129a3156914f360ffed3764ce6a7612021872e18a98149a3d5a2d2b6762c` | 现行证据脚本 |
| `route-c/evidence/route-c-o3-clbd-check.out.txt` | `f96405dfcca9621d3686c35d94698f5969e806386702fb54dbe8089826aac783` | 现行输出（158 行，末行 `[done] 444 s`） |
| `route-c/evidence/route-c-o3-clbd-check.frozen.py` | `56bcd1cd195e5991c19e3405ab7ba8bdda6559da5073d2ad106a065a20a7a8d7` | 审定版脚本，与完整复核报告 §0、§4.1、§4.8 所记相同 |
| `route-c/evidence/route-c-o3-clbd-check.frozen.out.txt` | `9f05e38200cd690af96f55490926603fc8c5b3bf1be1bafbca808af91675945b` | 审定版输出，与完整复核报告 §0 所记相同；去掉末行后为 `d5349cf1…49f3`，与报告 §4.8 的 `orig.nolast`、`rerun.nolast` 相同 |
| `route-c/evidence/route-c-o3-clbd-input-excerpts.json` | `b4760f79b9eb1dc5e77166c7146336230d035dd5762b4aa60a63a1a72d000674` | 输入摘录，与完整复核时相同 |
| `route-c/evidence/route-c-o3-clbd-prior-artifacts.json` | `535bf726dbaae79540eb19daeca6f1c82d6d6dc6363f45a4d5f69c6dbaf6655b` | 轮前 478 个文件的 sha256 |
| `route-c/evidence/route-c-o3-clbd-prior-metadata.json` | `3c9493328d9dd3dcbb34a155a2f8dc5365bb8694721e818b15b7151e6a698670` | 轮前三个元数据文件的 base64 原文 |
| `route-c/evidence/route-c-o3-clbd-preincremental-validation.json` | `b603c5ff2c0db9b8c01ad1cb05adbf037de3e8b40437c64d20ef67296004664c` | 作者的预增量机械校验，`result: PASS` |
| `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json` | `2c7fad4b…4ea2`、`4adc1d90…de1`、`f9b98832…793b` | 处置后的导航与台账；全值与预增量校验的 `post_disposition_sha256` 逐一一致 |
| O3B、O3CL、O3U、O2 四个被复用的证明文件 | `dca338b2…467a`、`9c3f3faf…c043`、`091d1b7b…feba`、`3bed2e43…393d` | 都在轮前清单中，哈希与清单一致（§2.2） |

**语料。**
- `NCG-RH-audit_twenty_seven.zip` 的 sha256 为 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`。本人逐成员比较 zip 的 2469 个文件与 `input-corpus/`（只在内存中读取 zip，不解包到磁盘）：缺失 0、不同 0、多出 0（`inc_inputs.py`）。
- `input-corpus/90-INDEX.jsonl` 的 sha256 为 `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`，与摘录所记 `index_sha256` 一致。摘录的 17 条记录与索引中同 id 的记录作为 JSON 对象全部相等，每个 id 在索引中只出现一次。

**快照与状态文件。**
- `git-head.txt` 为 `da86ba1b812b5fc770e22197dfd179e31b294cc0`，与完整复核所记、预增量校验所记相同。
- `git-status.txt` 共 136 行；与预增量校验的 `git_status`（135 行）相比只多出校验文件本身 `?? Library/evidence/route-c-o3-clbd-preincremental-validation.json`，这是预期的。
- 完整复核人草稿区副本中 23 个有哈希的文件，sha256 与其报告 §4.8 所列逐一相符；副本中另有一个文件，即报告本身。

**复核方式。**
1. **范围。** 自写 `inc_scope.py`：把 library 快照逐文件与轮前清单比对，解码轮前元数据，检验两份 README 的后缀性质，对轮前台账与当前台账作结构化逐键比较。自写 `inc_ledger_text.py`：逐字段显示台账的改动（§2、§5.5）。
2. **差异。**
   - 自写 `inc_diff.py`、`inc_diff_full.py`：`difflib.SequenceMatcher(autojunk=False)`，行级加行内字符级，逐块对照处置文件 §2 与完整复核报告 §5。
   - 自写 `inc_struct.py`、`inc_validation.py`：比较式号、显示公式、陈述标题与节标题，复算差异行数与占位标记（§3.2、§5.6）。
3. **数学。** 对处置新写或改写的每一处数学陈述独立手推（§3.3、§3.4）。另写四个与作者脚本、完整复核人脚本都不共享代码的核验脚本：
   - `inc_sym.py`：sympy 符号核对注 6.2 与注 7.6；
   - `inc_audit_seventy_six.py`：以 60 位精度、到 $j=10^{12}$ 外推注 7.6 修正后的系数；
   - `inc_audit_seventy_six_series.py`：以 sympy 级数对 $\Omega=0$ 线精确推出该系数；
   - `inc_D_zero.py`：以 800 位超越数精度重算 [D] 的零频分类（方法与作者的 Gauss 整数法不同）。
4. **证据。** 作者现行脚本复制到本人草稿区，以 `python3 -I` 原样复跑并逐字节比对；比较审定版与现行版的源码与输出；核对 §9 与注 3.3 的新数字（§4）。`inc_T2M.py` 复算 [T2] 的 $\nu$ 计数与 [M] 的辐角。
5. **处置文件、提示词、台账与导航。**
   - 逐条对照处置文件、完整复核报告与正文。
   - §5 提示词：其中的记录 ID 对 audit_twenty_seven 索引逐一检索，CLASSIC 名对 91-SOURCES 逐一检索，所列 Library 文件逐一检查存在；与上一轮处置 §5 的提示词逐行比较（`inc_prompt.py`）。
   - 对 O3U (H3′)、引理 6.3′、§6.4，O3CL 定理 A‴、§5.5、推论 7.1，O3B 定义 3.1、引理 3.2、3.4、定理 C、命题 D1、D3、(M3)，O2 第 130 行，以及 A-CHAIN-IS-CCM24-27、CLASSIC-JacobiDeficiency 的原文作了对照（§3、§5）。

**操作边界（已遵守）。**
- **写入范围。** 只在 `/home/user/work/o3g-review/incremental-scratch/` 写文件：脚本在 `scripts/`，输出在 `out/`，作者脚本的复跑副本在 `rerun/`，另有本报告。未写 `/home/user/RH` 与只读工作区的任何位置。
- **禁止事项。** 未做任何 git 操作，未联网，未运行 session_open.py，未分配 rev，未改正式语料。
- **Python 的运行方式。** 全部 Python 以 `python3 -I` 运行，脚本放在草稿区，以路径参数读取快照文件。作者脚本只在复制到草稿区后运行。
- **未运行的脚本。** `input-corpus/` 中的脚本与完整复核人的脚本一律未执行，只读其输出。
- **后台运行。** 作者脚本的复跑以后台命令运行，标准输出、标准错误与计时都重定向到草稿区 `rerun/`。工具在其自身的任务目录中另记了该命令的状态，非本人脚本写入，不涉及快照与语料。
- **读取范围。** 只读取只读工作区 `incremental-review/` 与本人草稿区；未读取完整复核时的工作区 `full-review/`（作者误建测试文件一事因此只能对照报告核对，见 §5.1）。
- **环境与代理。** Python 3.13.16，numpy 2.5.3、mpmath 1.3.0、sympy 1.14.0（无 scipy）。本任务只有本复核人一位，未派生其它代理。

## §1 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 5／可选 5／信息 2。不需要再做增量复核（前提是只作文字处置）。** 五条 MINOR 分别是：
- 正文第 7 行的「对象」描述仍把对象限于 O3CL 定理 B‴(i) 的极限圆类，与 O3LR-11 新写的「(L∞) 含 O3CL 判据不覆盖的大 $\eta$ 链」不一致（O3LI-01）；
- 台账三处陈述结论时漏写门槛 $C_\pi^2<2\pi\lambda^2$，其中一处是拟在 Z1 登记的文本（O3LI-02）；
- 处置文件 §1「认可范围」把一句只在上一轮复核报告中出现的话归于本次记录复核人（O3LI-03）；
- 下一项研究提示词把临界情形 $C_\pi^2=2\pi\lambda^2$ 说成「A-CHAIN-IS-CCM24-27 所说的 Jordan 盒临界情形」（O3LI-04）；
- 处置 §5 的理由、提示词目标 (iii) 的前提与台账 `next_task_reason` 断言「$k_j-k_\infty$ 的 $j^{-1/2}$ 系数就是平均相位中 $\log n$ 项的系数」，与本文件注 7.6 的 $\Omega=0$ 线反例不符（O3LI-05）。

五条都不改任何定理、证明、式号、显示公式或证据输出。

要点：
- **哈希与范围。**
  - 所列 sha256 全部与实测一致；zip 与 `input-corpus/` 逐成员相同。
  - 冻结稿与原报告未被改动，原报告与复核人副本逐字节相同；`.frozen` 两件与完整复核报告 §0、§4.1、§4.8 所记相同。
  - 相对轮前 478 个文件，只改了 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`，没有缺失；新增 12 个文件都属于本次记录。
  - 两份 README 的旧文本是新文本的精确后缀。
  - 台账只在 O3 任务、UNVER-C-PROLATE-REALIZATION 目标、`local_research` 与 `history` 中有改动，`recommended_next_task` 未改。history 前 86 条与轮初逐条相同，只追加 1 条，没有重复事件。
- **差异对账。**
  - 36 个改动块、最小改动行数 103，都对应处置文件 §2 的某一条、状态行或 §11，没有处置之外的数学改动；只有 §10 两处措辞在处置表「位置」栏或 §11 摘要中漏列（O3LI-06）。
  - 式 (1)–(11) 不变；63 个显示式中只有注 7.6 的一个改变，与处置文件的自述相符；34 个陈述标题不变。
- **逐条处置：全部正确，没有引入新错误**（§3.3、§3.4）。
  - **O3LR-01。** 独立推得 $G=w_*\begin{pmatrix}q_2&-q_1\\-p_2&p_1\end{pmatrix}$，$\det G=w_*^2\det[p|q]=w_*$，sympy 复核。
  - **O3LR-02。**
    - $e_{12}$、$e_{21}$ 中 $\mathcal P$ 的线性部分都是 $-\varepsilon^2(\mathcal P_j+\mathcal P_{j+1})$；$X^{\rm lin}$ 只在 $e_{12}$ 中一阶出现。
    - 新系数 $-\frac{\sqrt\kappa}{2\sqrt2}C\cos\varphi'\log\min(j,1/\Omega)$ 正确。本人以符号级数对一切 $\sigma,\lambda$ 与两条链精确推得 $\Omega=0$ 线的 $\theta_j=\frac{\sqrt\kappa}2j^{-1/2}-\frac{\sqrt{2\kappa}}4c_0j^{-1}+O(j^{-3/2})$，并以 60 位精度外推到十位数字。
    - 所引复核人数值与 `check_chains_n76.out.txt` 一致。
  - **O3LR-03。** 门槛与 O3CL 推论 7.1(a)、O3B 推论 8.1(b) 一致。
  - **O3LR-04。** §10 逐项、按序符合替代路线库 §8 模板，audit_three、audit_five、audit_six、audit_seven 的排除理由与 §2 一致。
  - **O3LR-05。** 正文、README、台账与提示词中再无把 (C$_{\log}$) 说成必要或「所需」的地方。
  - **O3LR-06。** 正文各处已降为「提示／启发式」；台账两处与注 5.3 首句的措辞可再统一（O3LI-08）。
  - **O3LR-07。** 新数字与现行输出一致。
  - **O3LR-08。** 两处 ref 与索引一致（A-JACOBI-RESONANCE 只差全角分号）。
  - **O3LR-09。** 与 O3B 引理 3.4、定理 C(a)、O3U (H3′) 一致；「阿基米德链 $\mathfrak E=0$」这一新增的精确化成立。
  - **O3LR-10。** 推导正确完整。
  - **O3LR-12。** 正确。
- **O3LR-11（重点）：范围陈述成立。**
  - 定理 C∞ 与推论 6.1 的证明链逐环不经过 $\eta$ 的小性：引理 5.1(a) 的逐点界线性于 $\eta_j$、$U$ 由 (H3⁺) 可和；O3CL 定理 A‴ 第 1、2 步以 $\mathfrak u=0$ 适用；引理 4.1 与 O3B 定理 C(b)(c) 的证明不含 $\eta$；命题 D1(iv) 由定理 C∞(c) 与 CLASSIC-JacobiDeficiency 直接得到。
  - (H3′) 本身只要求 $\sup|e^{\rm sm}|\le\eta$，不含小性。
  - 稀疏块上的大余项确在 (L∞) 中，且不能改写成小 $\eta$ 的分解。
  - 问题只在第 7 行没有同步（O3LI-01）。
- **证据。**
  - 现行脚本复跑 436.5 s，除末行计时外与库内输出逐字节相同。
  - 现行输出与审定版只在第 9、11、13、155 行与计时行不同，与处置文件、正文第 765 行所述相符。
  - [D] 的 366＝308＋58（其中 10 个不含相消对）由本人以 800 位超越数精度独立复算。
  - [T2] 的 151／109 与 [M] 的两个辐角也已复算。
- **处置文件、提示词、台账与 README。**
  - **处置文件。** §1–§3 基本准确：哈希、行数、复跑、独立核验的转述都对。「认可范围」一句没有出处（O3LI-03）；「只有两处措辞补充」不全（O3LI-06）。
  - **§5 提示词。**
    - 15 个记录 ID 与 CLASSIC-JacobiDeficiency 都存在且唯一；现状陈述含本次记录更正。
    - 候选 (d) 的设定（$k_\infty=0$、$\mu_\infty^2=1$、$N_\infty$ 非零幂零）正确，「预期」与 (iii) 都标为待证。
    - 方法要求与共同规则一致；末句符合要求。
    - 两处转述不准（O3LI-04、O3LI-05）。
  - **台账与 README。** 状态准确：O3 `partially_proved`，子命题 `reviewed`，正式 `OPEN`，复核结果字段「待做」或 `not_yet_run` 属预期。问题在三处漏门槛（O3LI-02）与几处措辞（O3LI-08、O3LI-09）。
  - **预增量校验。** 各项与快照一致，7 处占位标记都来自增量复核结果尚未回填的地方。

## §2 范围与哈希核对

### 2.1 冻结稿、原报告与 `.frozen` 存档

- **冻结稿未改动。** 实测 `9b707f9f…b0`，与完整复核报告 §0 表中 `proof.md` 及其两份副本所记相同。
- **原报告未改动。** `library/reviews/` 中的原报告与 `full-reviewer-scratch/route-c-o3-clbd-adversarial-review.md` 逐字节相同（`cmp`），sha256 `dc8c7778…f80`，与处置文件第 14 行、正文第 852 行、台账 `completed_subclaims[O3-COUNTABLE-LINE-BOUNDARY-DATA].full_audit_result` 所记相同。
- **`.frozen` 两件与复核所审版本相同。**
  - `check.frozen.py` = `56bcd1cd…a7d8`：即完整复核报告 §0 表中的 `check.py`、§4.1 的复跑副本、§4.8 的 `author-rerun/route-c-o3-clbd-check.py`。它与 `full-reviewer-scratch/author-rerun/route-c-o3-clbd-check.py` 逐字节相同。
  - `check.frozen.out.txt` = `9f05e382…945b`：即报告 §0 表中的 `check.out.txt`。去掉末行后的 sha256 为 `d5349cf1…49f3`，与报告 §4.8 的 `orig.nolast.txt`、`rerun.nolast.txt` 相同。
- **完整复核人草稿区副本。** 报告 §4.8 表列出 23 个文件及其 sha256，副本中逐一存在且全部相符；副本另含报告本身，此外没有其它文件。

### 2.2 Library 快照范围

本人脚本 `inc_scope.py` 的结果如下。
- **对照轮前清单。** 轮前清单 478 条与快照逐条比对：改动 3 个，即 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`；缺失 0；其余 475 个逐字节不变（含被复用的 O3B、O3CL、O3U、O2、`route-c/route-c-alternatives.md`、`records/local-materials.md`，以及上一轮的处置与增量复核报告）。
- **新增文件。** 共 12 个，恰为本次记录文件：
  - 正文 `route-c/proofs/route-c-o3-countable-line-boundary-data.md`；
  - 两份复核文件 `route-c/reviews/route-c-o3-clbd-adversarial-review.md`、`route-c/reviews/route-c-o3-clbd-review-disposition.md`；
  - 证据 9 件：`evidence/route-c-o3-clbd-` 下的 `audited-draft.md`、`check.py`、`check.out.txt`、`check.frozen.py`、`check.frozen.out.txt`、`input-excerpts.json`、`prior-artifacts.json`、`prior-metadata.json`、`preincremental-validation.json`。

  快照共 490 个文件，即 478＋12。

### 2.3 轮前元数据与两份 README

- **元数据解码。** `prior-metadata.json` 的 `_note` 为「round-start copies of the three metadata files that this round may change (base64)」，`file_count` 为 478。三份 base64 原文解码后的 sha256 与其中所记的 `sha256` 一致，也与轮前清单中同名文件的哈希一致：
  - `README.md`：`14f64814…4840`；
  - `route-c/proofs/README.md`：`42b11277…f7c0`；
  - `route-c/route-c-progress.json`：`ef428f50…ff58`。
- **README 后缀性质。** 两份 README 的旧文本都是新文本的精确后缀：
  - `README.md` 新增前缀 2621 字节（一个引用段加空行）；
  - `route-c/proofs/README.md` 新增前缀 1098 字节（同上）。

  旧的历史条目一字未动。

### 2.4 台账结构

把解码后的轮前台账与当前台账作逐键递归比较，差异共 21 处，全部落在允许的范围内：
- **`original_goals[2]`（UNVER-C-PROLATE-REALIZATION）。**
  - `proof_files` 由 9 条增至 10 条，`audit_files` 由 19 条增至 20 条，旧列表都是新列表的前缀；
  - `local_resolution_note` 在原第 1218 字符处插入本子命题一段，另把旧文末的「可数谱线类……数据」改为「无结构余项不可和时……、漂移能否发散」。
- **`tasks[19]`（O3）。**
  - 列表 `proof_files`、`audit_files`、`evidence_files`、`audit_disposition_files`、`completed_subclaims`、`z1_followups` 都只在末尾追加，旧列表是前缀；
  - 字符串 `resolved_scope` 只在末尾追加；`remaining_gap`、`next_action`、`full_audit_result` 与 `full_scope_coverage.decision` 改写；
  - `status` 仍为 `partially_proved`，`incremental_audit_result` 未改（仍是上一轮 O3CL 的结果，回填前的预期状态）。
- **`local_research`。** `current_subclaim`、`incremental_review`（`PASS` → `not_yet_run`）、`next_task_reason`、`round_started_by`、`next_round_decided_by` 改写，`previous_subclaims_this_task` 追加 O3-COUNTABLE-LINE-AVERAGING。
- **`history`。** 由 86 条增至 87 条：前 86 条与轮初逐条相同（作为 JSON 对象相等）；新增的一条为 `O3_countable_line_boundary_data_full_review`，在 history 中只出现一次，其前一条是上一轮的 `O3_countable_line_averaging_incremental_review`。全部 87 条中没有重复的 `event`。处置 §6 所说「删去了较早的一条误追加的重复项」后的状态因此正确，没有改动旧条目。
- **其余。** 其余 20 个任务（T1–T11、V1–V3、J1–J3、O1、O2、O4）、其余 5 个原目标与其余顶层键（含 `recommended_next_task`，仍为 `O3`）都未改。

## §3 差异与处置逐条核对

### 3.1 差异总表

`inc_diff.py`（`SequenceMatcher(autojunk=False)`）给出 36 个非相等块：最小改动行数 103（冻结稿侧 33 行、正文侧 70 行）；`difflib.unified_diff` 默认设置给 107。两者都与预增量校验所记相同。逐块对照处置文件 §2 与完整复核报告 §5 的结果如下。

| # | 冻结稿行 → 正文行 | 内容 | 对应处置 | 判定 |
|---|---|---|---|---|
| 1 | 3 → 3 | 状态行 | 处置 §2 末「正文状态行改为…」 | 相符 |
| 2 | 37 → 37 | (L∞) 的 (H3′) 条补「界 $\eta$ 不必小」 | O3LR-11（§0） | 正确，见 §3.4 |
| 3 | 71 → 71 | §0「衰减」条补 $c_*\eta$ 一句 | O3LR-11（§0） | 正确，见 §3.4 |
| 4 | 113 → 113 | §0 断点「表明」→「提示」 | O3LR-06（§0 断点条） | 相符 |
| 5–6 | 189、192 → 189、192 | 两处 ref | O3LR-08 | 相符，见 §3.3 |
| 7 | 212 → 212 | audit_one 行「当且仅当…充分条件」 | O3LR-05 | 相符 |
| 8 | 239 → 239 | §2「准确结论」末条 | O3LR-05 | 相符 |
| 9 | 245–246 → 245–246 | Q-CONTROL 两条 | O3LR-09(a)（「有限谱线一条同样改写」） | 正确，见 §3.3；另见 O3LI-10 |
| 10 | 250 → 250 | C6 改为「只提示」 | O3LR-06 | 相符 |
| 11 | — → 309–310 | 引理 3.2 第 1 步新增一段 | O3LR-10 | 正确，见 §3.3 |
| 12 | 337 → 339 | 注 3.3 求和上限 $16j$ | O3LR-07(d) | 相符 |
| 13 | 360 → 362 | 引理 4.1 的常数依赖 | O3LR-11 | 正确 |
| 14 | 519 → 521 | 注 5.2 第三条 | O3LR-11 | 正确，见 §3.4 |
| 15 | 521 → 523 | 注 5.3 中 $\eta$ 的措辞 | O3LR-09(b) | 相符 |
| 16 | 534 → 536 | 注 5.3 对 $2\theta$ 用引理 3.2 | O3LR-12 | 正确 |
| 17–18 | 541、543 → 543、545 | 「公共模因子」与末句标为启发式 | O3LR-06 | 相符 |
| 19 | 570 → 572 | 注 6.2 的 $\det G$ | O3LR-01 | 正确 |
| 20 | 630 → 632 | 引理 7.2 的常数依赖 | O3LR-11 | 正确 |
| 21–23 | 689、691、694 → 691、693、696–699 | 注 7.6 的 $\mathcal P$ 项、Fourier 系数与实序列、系数、复核人数值 | O3LR-02 | 正确，见 §3.3 |
| 24 | 720 → 725 | 推论 8.1(b) 补门槛；「表明」→「提示」 | O3LR-03、O3LR-06 | 正确 |
| 25 | — → 765–766 | §9 的 `.frozen` 存档说明 | O3LR-07 | 相符（§4） |
| 26 | 776–778 → 783–785 | [T2] 计数、[T2] 锐性上限、[M] 两个辐角 | O3LR-07(b)(c)(d) | 相符（§4.4） |
| 27 | 784 → 791 | §9 C6 | O3LR-06 | 相符 |
| 28 | 788 → 795 | §9 [D] 零频分类 | O3LR-07(e) | 相符（§4.5） |
| 29 | — → 801 | §10「原目标及精确量词」 | O3LR-04 | 相符 |
| 30 | 795 → 803 | §10 无条件结论：「且不要求 $c_*\eta<\frac14$」与「当且仅当…充分条件」 | 后半属 O3LR-05（§10）；前半属 O3LR-11，但 O3LR-11 的「位置」栏与 §11 都没有列 §10 | 内容正确；申报不全，见 O3LI-06 |
| 31 | 799 → 807 | §10 断点「注 5.3 提示」 | O3LR-06 | 相符 |
| 32 | 810 → 818 | §10「下一步」 | 后半属 O3LR-06；前半「以注 7.6 中修正后的系数为起点…且相位同号」随 O3LR-02 与复核人 §6 建议改写，处置表未逐字申报 | 内容正确；见 O3LI-06 |
| 33–34 | — → 830–836、844 | §10 排除路线及理由、选择依据、完成内容、是否结清 | O3LR-04 | 相符 |
| 35–36 | 836 → 852–874 | §11 完整复核与处置摘要；增量复核「待做」 | 处置 §2 末「§11 写入…摘要」 | 相符；§11 的 O3LR-05、-11 两条摘要漏 §10，见 O3LI-06 |

结论：每一处改动都对应处置文件 §2 的某一条、状态行或 §11，没有处置之外的数学改动。只有第 30、32 块的部分措辞在处置表「位置」栏或 §11 摘要中没有列出（O3LI-06，可选）。

### 3.2 式号、显示公式与陈述标题

`inc_validation.py` 与 `inc_struct.py` 的结果如下。
- **式号。** `\tag{1}`…`\tag{11}` 在两稿中相同，顺序相同。
- **显示公式。** 两稿各 63 个 `$$…$$`，逐个比较只有第 62 个不同，即注 7.6 的
$$-\frac{\sqrt\kappa}{4\sqrt2}\,C\cos\varphi'\log\min(j,1/\Omega)+O(C)\ \longrightarrow\ -\frac{\sqrt\kappa}{2\sqrt2}\,C\cos\varphi'\log\min(j,1/\Omega)+O(C).$$
  处置文件第 74 行「式 (1)–(11) 与 63 个显示式中的 62 个不变；变动的一个是注 7.6 的启发式系数」属实。
- **陈述标题与节标题。** 34 个引理、定理、推论、注、命题、定义、观察的粗体标题逐字相同；19 个节标题相同。粗体小标题只有注 5.2 第三条由「$\tau=0$.」改为「$\tau=0$ 与 $\eta$ 不必小.」（O3LR-11），另有 §10、§11 新增的条目标题。
- **陈述的措辞变化。** 引理、定理、推论的陈述中改动的有三处：引理 4.1 的常数依赖（第 362 行）、引理 7.2 的常数依赖（第 632 行）、推论 8.1(b)（第 725 行，补门槛并把「表明」改为「提示」）。处置文件第 74–76 行写作「只有两处措辞补充」，并把 8.1(b) 只记为补门槛（O3LI-06，可选）。

### 3.3 逐条处置核对（O3LR-11 另见 §3.4）

**O3LR-01（注 6.2，第 572 行）：正确。** 独立推导如下。
- 记 $[u,v]:=\lim_n\mathfrak W_n(u,v)$（O3B 命题 D1）。由定理 C∞(b) 的 (9)，$[u,v]=w_*\det[a_u|a_v]$，其中 $a_u:=(\mathcal A(u),\mathcal B(u))^{\mathsf T}$。
- 令 $p:=a_{P(0)}$、$q:=a_{Q(0)}$，二者都是实向量（定理 C∞(b)：实 $z$ 的实解有实系数）。于是
$$\mathcal A_F(u)=[u,Q(0)]=w_*(a_1q_2-a_2q_1),\qquad \mathcal B_F(u)=-[u,P(0)]=-w_*(a_1p_2-a_2p_1),$$
即 $G=w_*\begin{pmatrix}q_2&-q_1\\-p_2&p_1\end{pmatrix}$，$\det G=w_*^2\det[p|q]$。
- $\mathfrak W_n(P(0),Q(0))=1$ 对一切 $n$ 成立（O2 引理 7.1；O3B 定理 C 证明第 3 步），所以 $[P(0),Q(0)]=w_*\det[p|q]=1$，$\det G=w_*>0$，$G\in GL(2,\mathbb R)$。
- 旁证：由二维辛型的 Plücker 恒等式，$\mathcal A_F(u)\mathcal B_F(v)-\mathcal B_F(u)\mathcal A_F(v)=[u,v]\,[P(0),Q(0)]=[u,v]=w_*\det[a_u|a_v]$；左端又等于 $\det G\cdot\det[a_u|a_v]$，同样得 $\det G=w_*$。

`inc_sym.py` 的 sympy 核对：$G$ 如上；$\det G-w^2\det[p|q]=0$；在 $w\det[p|q]=1$ 下 $\det G=w$；Plücker 式的差为 $0$；冻结稿的式子 $w\det[p|q]$ 在同一条件下等于 $1$。括注「因为 $[P(0),Q(0)]=w_*\det[\cdots]=1$」准确。该注不承重，处置没有引入新错误。

**O3LR-02（注 7.6，第 691–699 行）：正确。**
- **$\mathcal P$ 项。** 用 O3CL (14) 的 $Y_j=\begin{pmatrix}\mathcal P_j&0\\-(\Pi_j^2+F_j)&-\mathcal P_j\end{pmatrix}$、$G'_j=\begin{pmatrix}\Pi_{j+1}&1\\-(1+\varrho^{\rm q}_j+\Pi_{j+1}^2)&-\Pi_{j+1}\end{pmatrix}$ 与 $\bar N_j=\begin{pmatrix}\mu_j&1\\-1&-\mu_j\end{pmatrix}$：
  - $(G'Y)_{12}=-\mathcal P_j$，$(Y_{j+1}\bar N)_{12}=\mathcal P_{j+1}$；
  - $(G'Y)_{21}=-(1+\varrho^{\rm q}_j+\Pi^2_{j+1})\mathcal P_j+\Pi_{j+1}(\Pi_j^2+F_j)$，$(Y_{j+1}\bar N)_{21}=-(\Pi^2_{j+1}+F_{j+1})\mu_j+\mathcal P_{j+1}$。

  所以 $\varepsilon_j^2(G'Y-Y_{j+1}\bar N)$ 的 $(1,2)$、$(2,1)$ 元中 $\mathcal P$ 的线性部分都是 $-\varepsilon_j^2(\mathcal P_j+\mathcal P_{j+1})$，在 $e_{12}-e_{21}$ 中精确相消。sympy 以一阶簿记参数复核，差为 $0$。正文「（O3CL (14) 与 $G'Y-Y_{j+1}\bar N$ 的 $(1,2)$、$(2,1)$ 元）」准确。
- **剩下的项与系数。**
  - O3CL (13) 中 $E_{12}=-\varepsilon_jX^{\rm lin}_j$。sympy 给出 $(L_{j+1}EL_j^{-1})_{12}=E_{12}$ 精确成立，而 $E_{12}$ 只以二阶项 $-E_{12}\Pi_j\Pi_{j+1}$ 进入 $(2,1)$ 元，所以 $X^{\rm lin}$ 只在 $e_{12}$ 中一阶出现。
  - 对一条小频率线 $C\sqrt m\cos(\Omega m+\varphi)$，$X^{\rm lin}_j=\frac{d_{m_j+1}}{\alpha_{m_j+1}}+\frac{d_{m_j}}{\alpha_{m_j}}\approx\frac{2C}{\sqrt{2j}}\cos(2\Omega j+\varphi')$，$\varepsilon_j=\frac{\sqrt\kappa}2j^{-1/2}$，所以实序列 $\varepsilon_jX^{\rm lin}_j\approx\frac{\sqrt{2\kappa}}2C\cos(\cdot)/j$，Fourier 系数为其一半 $\frac{\sqrt{2\kappa}}4C/j=\frac{\sqrt\kappa}{2\sqrt2}C/j$。两句都与正文第 693 行一致。
  - 由 $(V_\infty^{-1}EV_\infty)_{11}=\frac12(e_{11}+e_{22})+\frac i2(e_{12}-e_{21})$（sympy 复核），$\mathrm{Im}\,x_k\approx-\frac12\varepsilon_kX^{\rm lin}_k\approx-\frac{\sqrt{2\kappa}}4C\cos(2\Omega k+\varphi')/k$。对 $k<\min(j,1/\Omega)$ 求和，得 $-\frac{\sqrt{2\kappa}}4C\cos\varphi'\log\min(j,1/\Omega)$，而 $\frac{\sqrt{2\kappa}}4=\frac{\sqrt\kappa}{2\sqrt2}$。新系数正确，冻结稿的值恰为其一半。
- **本人的独立数值（`inc_audit_seventy_six.py`，与作者、复核人脚本不共享代码）。**
  - 方法：$\Omega=0$ 线 $a_m=\alpha_m(\sigma)+c_0\sqrt m$ 使 $\widetilde M_j(0)$ 为光滑符号，$(I,\widetilde M_j(0),V_j)$ 是可容许图卡（同 O3B 引理 3.4）。若每步相位之差 $\theta_j(c_0)-\theta_j(0)=\beta/j+O(j^{-3/2})$，则相位差中 $\log j$ 的系数就是 $\beta$。本人以 60 位精度计算 $\beta_j:=j(\theta_j(c_0)-\theta_j(0))$，$j=10^4,10^6,\dots,10^{12}$，并按 $j^{-1/2}$ 作 Richardson 外推。
  - 结果：五组 $(\sigma,\lambda,c_0)$（含复核人的四组，另加 $(1.7,0.45,-0.4)$）、两条链，外推值与 $-\frac{\sqrt{2\kappa}}4c_0$ 十位有效数字一致，例如 $(0.5,0.3,0.3)$ 时为 $-0.2255965447$；冻结稿的值恰为一半。另核 $\det\widetilde M_j(0)=(1-\frac1j)^{3/2}$，误差 $10^{-61}$。
- **本人的精确推导（`inc_audit_seventy_six_series.py`，sympy 级数，$\sigma$、$\lambda$、$c_0$ 都取符号）。**
  - 令 $h=j^{-1/2}$。$\det\widetilde M_j(0)=(1-h^2)^{3/2}$ 精确成立，$\mathrm{tr}\,\widetilde M_j(0)=2+t_2h^2+t_3h^3+O(h^4)$。由此
$$4\det-\mathrm{tr}^2=(-6-4t_2)h^2-4t_3h^3+O(h^4),\qquad \theta_j=\tfrac12\sqrt{-6-4t_2}\,h-\frac{t_3}{\sqrt{-6-4t_2}}\,h^2+O(h^3).$$
  - 级数给出 $Q_j/A_j=\frac\kappa4h^2-\frac{\sqrt2\kappa}4c_0h^3+O(h^4)$。$h^3$ 项只来自 $A_j=a_{m_j}a_{m_j+1}$ 的相对修正 $\sqrt2c_0j^{-1/2}$；$Q_j$ 中 $c_0$ 的一次项在 $B_j$ 与 $A_j+A_{j-1}$ 之间主阶相消，不影响 $h^3$ 项。于是 $t_2=-\frac\kappa4-\frac32$，$-6-4t_2=\kappa$，$t_3=\frac{\sqrt2\kappa}4c_0$，得
$$\theta_j=\frac{\sqrt\kappa}2j^{-1/2}-\frac{\sqrt{2\kappa}}4c_0\,j^{-1}+O(j^{-3/2}).$$
  - 这对一切 $\sigma>0$、$\lambda>0$ 与两条链成立，结果与 $\sigma$ 无关。所以 $\Omega=0$ 线的系数 $-\frac{\sqrt{2\kappa}}4c_0$ 是精确的，修正后的系数在 $\Omega\to0$ 的极限下得到严格确认。注 7.6 对 $\Omega>0$ 的近 $0$ 线仍是启发式，这一点不变。
- **所引复核人数值与 `full-reviewer-scratch/indep/check_chains_n76.out.txt` 一致。**
  - (i) 四组拟合 $b=-0.22560$、$+0.18800$、$-0.37601$、$-0.12189$，预测 $-0.22560$、$+0.18800$、$-0.37599$、$-0.12189$，即「四至五位一致」；
  - (ii) $\Omega=10^{-5}$、$C=0.3$：$[10^3,10^4]$ 上 $-0.2243$（正文写 $-0.224$），预测 $-0.2256$；$[10^5,10^6]$ 上 $+0.0370$，即复核人所说 $j\gtrsim1/(2\Omega)$ 后饱和。

  正文把这些数标为「复核人的数值（`NUM`，不承重）」，准确。
- **遗留。** 第 703 行「本文件没有核实上述相消与系数」未随之改写，与第 691 行「精确相消」、第 697–699 行的数值并列时读起来不一致（O3LI-07，可选）。

**O3LR-03（推论 8.1(b)，第 725 行）：正确。** 补上「且 $C_\pi^2<2\pi\lambda^2$」后与 O3CL 推论 7.1(a)（O3CL 第 310 行「若 $C_\pi^2<2\pi\lambda^2$」）及 O3B 推论 8.1(b)（O3B 第 370 行）一致；证明一行（第 727 行）不需改。同一门槛在台账三处仍缺（O3LI-02）。

**O3LR-04（§10）：已符合替代路线库 §8 模板。** 模板共 11 项（`route-c/route-c-alternatives.md` 第 96–110 行）。§10 的顺序为：
1. 原目标及精确量词（第 801 行，新增）；
2. 断点位置与目前最强的严格结论；
3. 障碍类型及证据强度；
4. 路线 audit_one、audit_two、audit_four，逐项写出关键引理、输入、损失、是否换对象、已检验到哪步、下一步，以及与 audit_one 的机制差异；
5. 排除的路线及理由（第 830–834 行，新增）：audit_three 需要幂权 $\sum_\nu\|e^\nu\||e^{i\nu}-1|^{-1/2}<\infty$；audit_five 没有渐近意义，只用于注 6.3；audit_six 被尾部谱线的 $O(1)$ 的 $\mathrm{Nil}$ 项阻断（O3CL audit_five）；audit_seven 与 audit_one 等价。四条理由都与 §2 表中的相应行一致；
6. 本次记录选择继续的路线与依据（第 835 行，新增）；
7. 本次记录实际完成的证明或反证及其文件位置（第 836 行，新增），与 §1.3 一致；
8. 尚未解决的最小断点；
9. 原目标是否结清（第 844 行，新增）：「O3 的原目标没有结清」，与模板的「否」一致；
10. 登记事项（Z1，模板外的附加项，与前几个子命题的写法相同）；
11. 建议下一项研究任务及提示词。

逐项、顺序都相符。

**O3LR-05：正确，且全文与导航中已无「所需」的说法。**
- 第 212、239、803 行与定理 7.1(c)(d)（第 598–600 行）一致：(c) 是充要条件，(d) 只给充分条件。
- 本人检索了正文、两份 README 的新首段、台账的全部新文本与处置 §5 的提示词中 (C$_{\log}$)、`C_log` 的每一次出现，都写作「充分条件」「下」或「sufficient」「under」。第 213、225 行的「条件比 (C$_{\log}$) 强得多」「audit_one 在 (C$_{\log}$) 下同样给出」也是充分条件的用法。没有把它写成必要或「所需」的地方。

**O3LR-06：正文的五处与附带的三处都已降为「提示／启发式」。**
- 已改：第 113、250、543、545、725、791、807、818 行。
- 遗留措辞（不越界，属可选，见 O3LI-08）：台账 `goal.local_resolution_note`「无结构余项不可和时一般没有 $j^{-3/4}$ 归一的边界值（注 5.3，启发式与 NUM）」；`tasks[O3].z1_followups[20]`「即 (H3⁺) 不能换成 e^sm→0」；注 5.3 首句「本注说明 (H3⁺) 不能换成 $e^{\rm sm}_m\to0$」。前两处与冻结稿第 799 行同型，该行完整复核未列为发现，作者仍改了正文，台账没有同步。

**O3LR-07：正确**（数字核对见 §4）。
- (a) 新 [M] 标签「$E_j=[[X_j,Y_j],[\bar Y_j,\bar X_j]]$……the second row carries $e^{-i\nu_nj}$」与代码一致：递推为 $z_1'=(\lambda+X)z_1+Yz_2$、$z_2'=\bar Yz_1+(\bar\lambda+\bar X)z_2$。
- (b) [M] 两个辐角分写；(c) [T2] 151／109；(d) 求和上限 $16j$；(e) [D] 的 308＋58（10）。

**O3LR-08：两处 ref 与 audit_twenty_seven 索引一致。**
- C-ARCH-JACOBI（第 189 行）与索引 `ref` 字段逐字相同：「route-c/legacy/attempts/variation/weight-variation.md §6；route-c/legacy/attempts/variation/classical-inputs.md §2（入单后的推导）」。
- A-JACOBI-RESONANCE（第 192 行）与索引「route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 4.2; numerics -1b」只差分隔符（全角「；」对半角「; 」），内容相同。

**O3LR-09：正确。**
- (a) 第 245 行。
  - 阿基米德链 $d=\delta+e^{\rm str}=0$，所以 $g=h=\Pi=\pi=F=X^{\rm lin}=\mathcal P=0$，$\varrho^{\rm q}=0$，$Y=0$，$L=I$。$E''=E$（O3CL (13)）的元素 $-\kappa j(1+\varrho_j)/(\alpha_{m_j}\alpha_{m_j+1})$、$0$、$-\varepsilon_j\varrho^{\rm lin}_j$、$-\frac3{2j}$ 都是光滑符号，其中 $\varrho^{\rm lin}_j=(\frac\kappa2r+c+\Phi(\alpha,\alpha)_{m_j})/(\kappa j)$。所以 $E''^{\rm osc}=0$、$\mathfrak E=0$、$x\equiv0$、$\vartheta\equiv0$，新写的「$\mathfrak E=0$，$\vartheta\equiv0$」比冻结稿的「只有有限个频率，或者为零」更准确，并且成立。
  - 此时 $\widetilde Q=0$，$\mathcal K'=I$，$\Lambda'=\Lambda=I+\varepsilon\bar N+E$。它与 O3B 引理 3.4 的 $\widetilde M_j(0)$ 相差 O3U 引理 6.3′ 的可和余项。两张都是可容许图卡，由 O3B 命题 D3(b)，相位只差收敛序列。O3B 定理 C(a) 的图卡在这里也是 $\mathcal K=I$（$Y=\int(G'-\langle G'\rangle)=0$，$Z=0$），结论相同。
  - 第 246 行的改写同样正确；它在比较 O3B 定理 C 时省略了 $e^{\rm sm}\equiv0$，见 O3LI-10（可选）。
- (b) 第 523 行「(H3′) 只要求 $\sup_m|e^{\rm sm}_m|\le\eta$，可取 $\eta=\sup_m|e^{\rm sm}_m|$」与 O3U 第 287 行的 (H3′) 原文一致；O3CL 第 188 行写明 (H3′)、(H4′) 同 O3U。

**O3LR-10（引理 3.2 第 1 步，第 309 行）：推导正确、完整。** 逐步如下。
1. 由 (3)，对 $l\ge N\ge j_1$，$\theta_l-\theta_{l+1}\ge\frac{\theta_\infty}5l^{-3/2}$。$\theta_l\to0$，所以 $\theta_N=\sum_{l\ge N}(\theta_l-\theta_{l+1})$。又 $l^{-3/2}\ge\int_l^{l+1}x^{-3/2}dx$，于是 $\theta_N\ge\frac{\theta_\infty}5\cdot2N^{-1/2}=\frac{2\theta_\infty}5N^{-1/2}$。
2. 由 (3) 的 $\theta_N\le\frac\pi{16}$，得 $\theta_\infty\le\frac{5\pi}{32}N^{1/2}$，从而 $\delta_+=2\theta_\infty N^{-3/2}\le\frac{5\pi}{16}N^{-1}$。
3. $\frac{5\pi}{16}N^{-1}<2N^{-3/4}=2\eta$ 等价于 $N^{1/4}>\frac{5\pi}{32}\approx0.491$，对一切 $N\ge1$ 成立。第 2 步的不等式要用到 $N\ge j_1$，这正是第 1 步的范围。
4. 情形 A 中 $\rho_l=|\phi_l-2\pi n_0|$（第 298 行）。若相邻两点 $l,l+1$ 位于 $2\pi n_0$ 的两侧且都不在 $I$ 中，则 $\delta_l=|\phi_l-\phi_{l+1}|=\rho_l+\rho_{l+1}\ge2\eta>\delta_+\ge\delta_l$，矛盾。$\phi_l=2\pi n_0$ 意味着 $\rho_l=0<\eta$，即 $l\in I$。所以 $I=\varnothing$ 时 $\phi_l-2\pi n_0$ 在所论区间内不变号。
5. $\rho_l=|\psi_l|$，$\psi$ 严格单调且不变号，所以 $\rho$ 单调，极小点是端点。由此第 311–312 行的「每走一步 $\rho$ 至少增加 $\delta_-$」与 $\rho_l\ge\eta+m(l)\delta_-$ 成立。

这正是完整复核报告 §3.2 给出的补充理由。正文说「在块内」，严格地说是在 $[a,b)$ 上（$I$ 是在 $[a,b)$ 上定义的），不影响结论。

**O3LR-12（注 5.3，第 536 行）：正确。**
- 第二项 $e^{-i(4\sqrt{\kappa j}+\varphi'')}$ 的相位约为 $-4\Theta_j$。把引理 3.2 用于 $\tilde\theta:=2\theta$，即 $\tilde\theta_\infty=2\theta_\infty$、$\tilde\varrho=2\varrho\in\mathcal S^{-1}_1$、$\tilde\Theta=2\Theta$，并取 $\sigma=-1$，正得 $e^{i(\nu l-4\Theta_l)}$ 型尾和。引理 3.2 对任意 $\theta_\infty>0$ 成立。
- 系数 $\frac{\eta}{2l}e^{-i(4\sqrt{\kappa l}-4\Theta_l+\varphi'')}$ 要属于 $\mathcal S^{-1}_1$，只需 $4(\sqrt{\kappa l}-\Theta_l)$ 的差分为 $O(l^{-1})$。正文要求的 $O(l^{-3/2})$ 更强。对阿基米德链它也成立：$\arg\lambda^+_l=\frac{\sqrt\kappa}2l^{-1/2}+O(l^{-3/2})$（O3B 引理 3.4 的证明），而 $\Lambda$ 与 $\widetilde M_l(0)$ 相差 $O(l^{-3/2})$。
- 正文写作「须另核」，留在启发式注内，处理得当。

### 3.4 O3LR-11（重点）：范围陈述与证明链的独立核对

**结论：范围陈述在数学上成立；证明链确实不经过任何 $\eta$ 的小性条件；但第 7 行对「对象」的描述没有随之更新，与新的范围陈述不一致（O3LI-01，MINOR）。**

新写入的陈述共四处：
- 第 37 行：「(H3′) 中的界 $\eta$ 不必小」；
- 第 71 行：「并且 $c_*\eta$ 的损失一并去掉：不要求 $c_*\eta<\frac14$，$\eta$ 大时两链仍为极限圆（推论 6.1）」；
- 第 521 行：「证明只用 $U$ 可和（引理 5.1(a)），不经过 $c_*\eta<\frac14$。所以 (L∞) 含有 O3CL 判据不覆盖的大 $\eta$ 链」；
- 第 803 行：「$\tau=0$，且不要求 $c_*\eta<\frac14$」。

本人沿证明链逐环核对如下。
1. **(H3′) 本身不含小性。** O3U 第 287 行：「$e^{\rm sm}$ 为实序列，$\sup_m|e^{\rm sm}_m|\le\eta$」；O3CL 第 188 行「同 O3U」。$c_*\eta<\frac14$ 只出现在 O3U 定理 B′(i)（O3U 第 310 行）与 O3CL 定理 B‴(i)（O3CL 第 194 行）的结论中。它的唯一用途是在 $|u_j|\le K_\tau j^{-3/4+c_*\eta+\tau}$ 之后取 $\tau$ 使 $-\frac32+2c_*\eta+2\tau<-1$（O3CL 第 283 行），以得到 $\ell^2$。
2. **引理 5.1(a)：逐点界与 $U$ 可和。**
   - O3U (24) 的三个界都对 $\eta$ 线性，常数只依赖 $\kappa$、$\bar C$ 与 $\tau$，并对「大 $j$」成立。(v) 中各项的估计显示，$\mathcal Q^{\rm sm}_{m_j}$ 的每一项都至少含一个 $|k-m_j|\le2$ 的 $e^{\rm sm}_k$，二次项被 $K\eta\,\eta_j$ 控制。所以把 $\eta$ 换为 $\eta_j$ 后，$\|U_j\|\le K(\eta_j+\eta_{j+1})/j$ 成立；其中 $K$ 只依赖有限的 $\sup|e^{\rm sm}|$、$\bar C$、$\kappa$，不要求 $\eta$ 小。
   - 每个 $k$ 至多出现在 4 个 $j$ 的窗口 $|k-m_j|\le3$ 中，而且 $j\ge(k-r-3)/2$，所以 $\sum_j\eta_j/j\le K\sum_m|e^{\rm sm}_m|/m<\infty$。
   - 预剪切的其余修正为 $O(|H_j|/j)$、$O(|H_j|\eta/j)$ 与 $\varepsilon_jH_{j+1}H_j$（O3CL 第 267 行），对任何有限 $\eta$ 都是 $O(j^{-3/2})$。$|H_j|\le K\eta_j\varepsilon_j\to0$；$I\pm\mathrm{Nil}(H)$ 是幺幂阵，不论大小都可逆。
3. **O3CL 定理 A‴ 第 1、2 步。** O3CL 第 155–163 行只用 (D1)–(D3)、(A4)、(A5)。$U$ 被并入 $\widehat R$ 后，(A4) 以 $\mathfrak u=0$ 成立，(A5) 由 (H3⁺) 成立。门槛 $\varepsilon_j\|Y_j\|\le\frac12$ 与 $\eta$ 无关。(D1)–(D3⁺) 在 O3CL §5.5（第 267–281 行）中只由结构部分 $d=\delta+e^{\rm str}$ 验证。
4. **引理 5.1(c)–(e) 与引理 4.1。** $\lambda^+$、$\mathfrak E$ 只来自结构部分；$P_j(z)$ 由第 2、3 环可和。引理 4.1 的常数只依赖引理 3.2 的常数、$\|\lambda\|_{0,1}$ 与下界 $|\lambda|\ge\frac12$，与 $\eta$ 无关。
5. **定理 C∞(a) 与 O3B 定理 C(b)(c) 的证明。** (K1)–(K5) 的核对（第 485–508 行）不涉及 $\eta$。O3B 定理 C(b)(c) 的证明（O3B 第 151–167 行）只用图卡、O3B 引理 3.2、(5)(6)、$\mathfrak W_n(P,Q)=1$、$s_n=2\sqrt\kappa n^{3/2}$ 与 $A_j>0$。
6. **推论 6.1 中的命题 D1(iv)。** 由定理 C∞(c)，$z=i$ 处的多项式解 $P(i)$ 满足 $|P_j(i)|\le Kj^{-3/4}$，所以 $\sum_j|P_j(i)|^2<\infty$。链矩阵的 $A_j=a_{m_j}a_{m_j+1}>0$（(H1′)），$B_j$ 为实数；CLASSIC-JacobiDeficiency（91-SOURCES 第 190 行）的前提成立，亏指数为 $(1,1)$。O3B 命题 D1(iv) 的证明（O3B 第 189 行）只用 $\mathrm{def}=(1,1)$ 与 von Neumann 理论。所以「$\eta$ 大时两链仍为极限圆」不经过 O3CL 定理 B‴(i)。这一段（第 561 行）与冻结稿第 559 行逐字相同，处置文件第 77 行「它不改变任何证明」属实。
7. **大 $\eta$ 的链确在 (L∞) 中，而且 O3CL 判据确实不覆盖它们。** 以复核人的 c3 为例：块 $[M_k,M_k(1+k^{-2}))$ 上取值 $\le3$，$M_k=1000\cdot5^k$，于是 $\sum_m m^{-1}|e^{\rm sm}_m|\lesssim3\sum_kk^{-2}<\infty$。这种余项无法改写成 $\eta$ 小的分解：
   - 放进 $t$ 要求 $\sum m^{-1/2}|t_m|<\infty$，而这里约为 $3\sum_kM_k^{1/2}k^{-2}=\infty$；
   - 它不是有限频率的光滑符号，放不进 $e^{\rm str}$；
   - 放进谱线部分则需 $(a-\alpha)/\sqrt m$ 中出现一个趋于 $0$ 的非零殆周期分量，而这不可能。

   所以 $c_*\eta\ge\frac14$ 无法避免。复核人报告 §4.5 记 $c_*\eta=24$。

**常数依赖（第 362、632 行）准确。**
- 引理 4.1：$\|\beta^\nu\|_{-1,1}\le K\|\mathfrak E^\nu\|_{-1,1}$ 经 $e^{-i\theta}/|\lambda|\in\mathcal S^0_1$ 用到 $\|\lambda\|_{0,1}$（其中含 $\sup|\lambda|$）与下界 $\frac12$；$P'$ 的元素模为 $|(\mathfrak r')_{ab}||\lambda|$，用到 $\sup|\lambda|$；其余常数来自引理 3.2。$K$ 不依赖 $\mathfrak e$，$j_2$ 依赖 $\mathfrak e$，与陈述相符。
- 引理 7.2：补上的 $r$ 与「所用光滑符号的范数」正是复核人所指。正文明言「下文只用 $K<\infty$」。

**其余范围陈述的一致性。**
- 第 545 行（不可和情形的「$c_*\eta<\frac14$（特别地 $e^{\rm sm}_m\to0$）时的两链极限圆」）与新陈述相容。
- 两份 README、台账 `scope`／`resolved_scope`／`decides`／`full_audit_result`、history 新条目与处置 §5 提示词都写作「不要求 $c_*\eta<\frac14$」或其英文，与正文一致。
- **唯一的不一致在第 7 行。** 「对象是 O3CL 定理 B‴(i) 的极限圆类中、无结构余项为零或可和的部分」。按 O3CL 定理 B‴(i)，其极限圆结论只在 $c_*\eta<\frac14$ 时给出；字面上，这句把对象限制在 $c_*\eta<\frac14$ 之内，与第 521 行「(L∞) 含有 O3CL 判据不覆盖的大 $\eta$ 链」相矛盾（O3LI-01）。

## §4 证据复跑与独立核验

### 4.1 源码比较（审定版 → 现行版）

`diff route-c-o3-clbd-check.frozen.py route-c-o3-clbd-check.py` 只有以下几处：
- 第 99 行：[T2] 锐性标签 `|S(j,16j)|` 改为 `|S(j,16j+1)| (sum over j<=i<=16j)`；
- 第 105 行：[M] 标签改为 `E_j = [[X_j, Y_j],[conj Y_j, conj X_j]], X_j = …, Y_j = … (so J conj(E) J = E: the second row carries e^{-i nu_n j})`；
- 第 267、278–282、290 行：[D] 新增计数 `npure`（各 $\gamma$ 的净重数都为 $0$）与 `nnopair`（不含 $(+\gamma,-\gamma)$ 对的零频），并加印到同一行。

没有改动任何数值计算。脚本只写标准输出，不读写其它文件。

### 4.2 作者现行脚本复跑

- **复跑方式。** 把 `library/evidence/route-c-o3-clbd-check.py` 复制为 `rerun/route-c-o3-clbd-check.py`（sha256 与原件相同，`c345129a…762c`），以 `python3 -I` 原样后台运行。
- **结果。** 退出码 0，墙钟 436.5 s，stderr 为空。输出 158 行，前 157 行与库内输出逐字节相同（去掉末行后两者的 sha256 都是 `4c551742…1e70`）；末行为计时，`[done] 436 s` 对库内的 `[done] 444 s`。

### 4.3 现行输出与审定版输出的比较

`diff route-c-o3-clbd-check.frozen.out.txt route-c-o3-clbd-check.out.txt` 只有 5 行不同：
- 第 9、11 行：[T2] 锐性两行，只改标签，数值 $1.934,2.622,2.364,2.559$ 与 $1.351,1.270,1.208,1.234$ 不变；
- 第 13 行：[M] 标签；
- 第 155 行：[D] 加印「`366 = 308 purely cancelling … + 58 from genuine relations (10 of them without any cancelling pair …)`」，其余文字与例子不变；
- 第 158 行：计时，438 s 对 444 s。

两份输出都是 158 行。这与正文第 765 行、处置第 61 行（「只差四行……与末行计时（墙钟 444 s）」）及第 78 行所述一致。台账 `full_audit_result` 与 history 新条目把这四行都称为「label lines」，而第 155 行实际加印了新的计数（O3LI-06，可选）。

### 4.4 §9、§8 与注 3.3 的数字（对照现行输出）

| 位置 | 正文所写 | 现行输出 | 判定 |
|---|---|---|---|
| §9 [T2]（第 783 行） | 151 个 $\nu$（含 109 个驻相值）；$\theta_\infty=0.5$ 时 $3.29$–$4.34$，$\theta_\infty=2$ 时 $1.94$–$2.25$ | $\nu$ 计数由 `inc_T2M.py` 按脚本的定义复算：`int(geomspace(5,5e6,110))` 中 $t=5$ 出现两次，唯一值 109 个，加 30 个正值、12 个负值共 151；sup 值 $3.286,3.800,4.177,4.341,4.189$ 与 $1.940,2.112,2.214,2.251,2.075$ | 一致 |
| §9 [T2] 锐性（第 784 行）、注 3.3（第 339 行） | $\sum_{l=j}^{16j}$；$1.93$–$2.62$、$1.21$–$1.35$；「停在 $1.2$ 到 $2.6$ 之间」 | 代码为 `S[16*j] - S[j-1]`，即 $\sum_{i=j}^{16j}$；数值同上 | 一致 |
| §9 [M]（第 785 行） | 变化 $2.4\times10^{-3}$（$j\ge10^5$ 后 $4\times10^{-4}$），停在 $0.9768+0.047i$；$\arg\Gamma_j$：$-0.119\to-0.150$；$\arg(\Phi^{-1}z)_1$：$-0.073\to-0.102$；漂移 $-0.031$ 与 $-0.029$ | $\lvert\Delta\rvert=2.436\times10^{-3}$、$4.19\times10^{-4}$；终值 $0.976841+0.047150i$；$\arg\Gamma$：$-0.11877\to-0.14983$（$-0.03106$）；$\arg(\Phi^{-1}z)_1$：$-0.07298\to-0.10160$（$-0.02862$） | 一致 |
| §9 [D]（第 795 行）、§8（第 747 行） | 18590 个组合，366 个零频＝308＋58，其中 10 个不含相消对；$\min\lvert\mathrm{Im}\,\mathfrak a\rvert=24$；最小非零 $6.5\times10^{-7}$ | `18590`、`366 = 308 … + 58 … (10 …)`、`24`、`6.487e-7` | 一致 |
| §9 其余各行（[S]、[T1]、[C] C1–C8、各例） | 冻结稿原值 | 与审定版输出逐字节相同（§4.3） | 不变 |

### 4.5 独立核验：[D] 的零频分类（`inc_D_zero.py`）

- **方法。** 与作者的 Gauss 整数法、复核人的 `check_counts.py` 都不共享代码，改用超越数高精度判别。$\Omega_\gamma=4\arctan\gamma-\pi$，组合 $\nu=2\sum_is_i\Omega_{\gamma_i}$ 满足 $e^{i\nu}=1$ 当且仅当 $X:=\frac4\pi\sum_is_i\arctan\gamma_i\in\mathbb Z$。
  - 本表中 $|\mathfrak a|\le\prod(p^2+q^2)^2$ 不超过 $10^{407}$，所以由 Liouville 下界，非零的 $|e^{i\nu}-1|\ge10^{-407}$。
  - 本人以 800 位精度计算，以 $10^{-600}$ 为阈值判零，阈值与下界之间有充分余量。
  - 枚举约定与作者相同：$r=1,\dots,4$ 的可重复多重集，乘以全部符号向量 $\{\pm1\}^r$。
- **结果。**
  - 组合 18590 个，零频 366 个；其中纯相消（各 $\gamma$ 的净重数都为 $0$）308 个，来自真正关系的 58 个；
  - 含 $(+\gamma,-\gamma)$ 对的零频 356 个，不含的 10 个，后者全部属于真正关系：$\pm(2,3)$、$\pm(2,2,\tfrac43)$、$\pm(2,-3,\tfrac43)$、$\pm(3,3,-\tfrac43)$、$\pm(2,2,3,3)$；
  - 最小非零 $|e^{i\nu}-1|=6.487\times10^{-7}$。

  这与正文第 795 行完全一致。
- **附记（信息，O3LI-11）。** 在上述约定下，含重复谱线的同一个带号多重集按符号排列被计多次，例如 $\{+\gamma,-\gamma\}$ 计为 $(+,-)$ 与 $(-,+)$ 两次。按不同的带号多重集计，零频为 109 个：纯相消 77 个、含相消对的真正关系 22 个、不含相消对的 10 个。正文没有说明这一计数约定。

### 4.6 独立核验：注 6.2 与注 7.6 的符号计算（`inc_sym.py`）、注 7.6 系数的外推（`inc_audit_seventy_six.py`）与精确级数（`inc_audit_seventy_six_series.py`）

结果已在 §3.3 写出，要点如下：
- $\det G=w_*^2\det[p|q]=w_*$，Plücker 式成立，冻结稿的式子给出 $1$；
- $(V_\infty^{-1}EV_\infty)_{11}$ 的公式成立；
- $\mathcal P$ 的线性部分在 $(1,2)$、$(2,1)$ 元中都是 $-(\mathcal P_j+\mathcal P_{j+1})$，差为 $0$；
- $X^{\rm lin}$ 只在 $(1,2)$ 元中一阶出现；
- $\Omega=0$ 线的 $\log j$ 系数在五组参数、两条链上外推到十位有效数字，与 $-\frac{\sqrt{2\kappa}}4c_0$ 一致；
- `inc_audit_seventy_six_series.py` 以符号级数对一切 $\sigma,\lambda$ 与两条链精确得到 $\theta_j=\frac{\sqrt\kappa}2j^{-1/2}-\frac{\sqrt{2\kappa}}4c_0j^{-1}+O(j^{-3/2})$。

这比复核人在 $[10^3,10^7]$ 上的拟合（四至五位）更强，并且与之相容。

### 4.7 复核人文件清单（`/home/user/work/o3g-review/incremental-scratch/`）

所有脚本都以 `python3 -I <脚本> <路径参数>` 在草稿区运行。

| 文件 | 内容 | sha256 |
|---|---|---|
| `scripts/inc_scope.py` | 快照对轮前清单、元数据解码、README 后缀、台账逐键比较 | `72dd536b664db03cc185ebab50877aaed33bc1ae205a6c0eb14687821ae3c906` |
| `out/inc_scope.out.txt` | 其输出 | `c5998f62e7a81f1f068a78fcf93416759f254f2642d5416384f15502869a6408` |
| `scripts/inc_ledger_text.py` | 台账改动字段的逐字比较 | `ab3308ac2fcb287c3daee97119043550fb4967f073af87482bc3c4fb964b9bb1` |
| `out/inc_ledger_text.out.txt` | 其输出 | `8a45c35200fe672a660d77f1f41d79e8dfa7de7dad51b5a8f8dc63c6295022ea` |
| `out/ledger_subclaim.txt` | 新子命题条目的全文转储 | `7b3d5aa8a5753d6bb27a37369a9fb17349523de04b0cdd0c56a189178e36fbed` |
| `scripts/inc_diff.py`、`scripts/inc_diff_full.py` | 冻结稿对正文的行级与字符级差异 | `8113057e0aa093ac5cf8c870549b7760a7cc200bf232113234c7c9479caee307`、`c52d254cb593304606dce7d06e862167df9ef67a1bfb96bc0f72743d5dfc26f6` |
| `out/inc_diff.out.txt`、`out/inc_diff_full.out.txt` | 其输出（36 块） | `20115fbb88700b1b21556a2aa744c27c4bdacbcace1027450d56eb78e72f80b9`、`f04d56fd975be65ee583c6e6e51d0f6a6ae52afe391e14f904f3c9992c74ad52` |
| `scripts/inc_struct.py` | 陈述标题、节标题、粗体小标题 | `39cdf79ce3f55236fb1a5df2ae1da50f433f4e803981c6ebe7e46425ffc4c4d5` |
| `out/inc_struct.out.txt` | 其输出 | `ba56e6daa7bbfae26e6506b27b9a4e98ae9fecb98a43e6b329273f7f2e22cd76` |
| `scripts/inc_validation.py` | 预增量校验各项的复算（哈希、git 状态、差异行数、式号与显示式、占位标记、状态、表格中的竖线） | `868a8d32d3abda8e64698a64d45419e0648d78a9ffebe2c6cad77a22aed10c2f` |
| `out/inc_validation.out.txt` | 其输出 | `dd90e87c10d85b23a69b63b88fe1e51d4b0f0dcab9c0dec31c6f4c7ff4f83a6d` |
| `scripts/inc_inputs.py` | zip 对语料、摘录对索引、两处 ref、复核人副本哈希、审定版输出去末行 | `1e35041fac81ccda95422114e1cd217984f83c48733643b6887af5c26b3d9514` |
| `out/inc_inputs.out.txt` | 其输出 | `674ca8e1957463faf2a2177bb848ebe948c630d73c6be0f3a2e48a4247001f65` |
| `scripts/inc_prompt.py` | §5 提示词的记录 ID、CLASSIC 名、文件存在性与上一轮提示词的逐行比较 | `5234ff7aa2749c0bdeb6d8747daa33edaf8ca112592da57d03edb8451e9049f1` |
| `out/inc_prompt.out.txt` | 其输出 | `7391a07401e7f25684b7deff156cfa7ce77f26d9f341baef793a182cca101e50` |
| `scripts/inc_sym.py` | 注 6.2、注 7.6 的 sympy 核对 | `0463de3a480f74b3af79fe7449fe4465fcb55aa299d4ae23958ddc258a106809` |
| `out/inc_sym.out.txt` | 其输出 | `87cf7b87fbf1842b3a21910bee80c03475cff2b559f428abc7ccae6f06011a43` |
| `scripts/inc_audit_seventy_six.py` | 注 7.6 系数的高精度外推 | `96caf889e978fc08684f0c1d9a5ee256541347d2b515a58ee879627329ca980e` |
| `out/inc_audit_seventy_six.out.txt` | 其输出 | `95d911102ed28e093ec3b59148cc9d2c81b18ebb015485f6db989a0a94a996d7` |
| `scripts/inc_audit_seventy_six_series.py` | 注 7.6 在 $\Omega=0$ 时系数的 sympy 精确级数 | `2c278fe8486c860f6230f99cd045c092010ff0bafe1a12ac3679c15ecb63d984` |
| `out/inc_audit_seventy_six_series.out.txt` | 其输出 | `7b89f3c7ac1682a4a4072ce2bb2e838cadd87c629d2720b047c859b769b829fa` |
| `scripts/inc_D_zero.py` | [D] 零频分类的超越数复算 | `aec34fc177586d4ffa68103b689e08600379ef80c598152e1858c703fde7d4d1` |
| `out/inc_D_zero.out.txt` | 其输出 | `4a545b1152f618be7d115c72ce0004d9fda20a10990ed2b97953737133bb787c` |
| `scripts/inc_T2M.py` | [T2] 的 $\nu$ 计数与 [M] 的辐角 | `b7085dbe555bc95db930a1b1c8f09a0b866466793d6df32748807b172940294d` |
| `out/inc_T2M.out.txt` | 其输出 | `7de6df91ed4c9648af51dc3b591df6f3af25dcfafba93b14c15d931ebbe1a034` |
| `scripts/inc_tablecheck.py` | 本报告表格中数学式内的竖线检查（报告整洁性） | `9d9dbc715b4e4937a522d8a46761c263daa9773641faa66daa018e68c0da5109` |
| `out/inc_tablecheck.out.txt` | 其输出（0 处） | `7ccf6ef2deb77e78a9e5086b12893953b03135fdfaaa80e663faa26c0dd40769` |
| `rerun/route-c-o3-clbd-check.py` | 作者现行脚本副本（与原件同哈希） | `c345129a3156914f360ffed3764ce6a7612021872e18a98149a3d5a2d2b6762c` |
| `rerun/rerun.out.txt` | 复跑输出（158 行，末行 436 s） | `14fa8119bf1644c244e43a9a4d123c7af9fafe4a319ca1cc3f3a1b49b12185a6` |
| `rerun/rerun.nolast.txt`、`rerun/orig.nolast.txt` | 复跑输出与库内输出各去掉末行（相同） | `4c551742603faa5d22f8b1a07e603761efc176e9fa5c562aa1cbd368e7601e70` |
| `rerun/rerun.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rerun/rerun.time.txt` | 退出码与墙钟（`exit=0 wall=436.5 s`） | `1b7d7034767aa2e383418d448809c1f686776931578449d43dbc7a264428fb82` |

本报告自身的 sha256 见交付说明。

## §5 处置文件、README、台账与校验

### 5.1 处置文件 §1–§3

**§1 复核概况（第 5–47 行）。** 逐条对照完整复核报告：
- **被审对象。** 冻结稿 836 行、sha256 正确。
- **复核人与工作区。**
  - 工作区路径与草稿区路径与报告 §0 一致；
  - 「2469 个成员逐文件相同」「478 条全部一致」与报告 §0 一致；
  - 「只多出本次记录 7 个文件」，报告未写这个数，本人无法从快照核对；它与完整复核时应有的 7 个本次记录文件相符：正文、冻结稿、脚本、输出、摘录、两份 prior JSON。
- **原报告。** 788 行、按字节保存，属实（§2.1）。
- **复核人自述的操作情况。** 与报告 §0「操作边界」及 §4.8 首段一致。
- **误建并删除测试文件的披露。** 这是作者的自述。快照中没有、也不应有任何痕迹，本人未读取完整复核时的工作区，无法独立核对。括注「复核人实测冻结稿与两份副本逐字节相同」有报告 §0 哈希表为证。
- **结论各条。** 与报告 §1、§2.1–§2.3、§4.1–§4.7 逐条相符，包括：手推过的结论清单、核心主张、(H3⁺) 的使用、17 条摘录与 91-SOURCES 三行、04-ROUTE-C 两段、四类经典结果的自证、430 s 复跑，以及四个独立脚本的覆盖范围。
- **认可范围（第 47 行）。** 写作「复核人认为本地子命题可在处置 MINOR 后记为 `reviewed`」。本次记录报告中**没有**这句话或同义的话：本人检索了「reviewed」「记为」「认可」，只在第 107 行出现，且是指 O3B 等已审文件。这句与上一轮 O3CL 原报告第 973 行逐字相同，显然沿用了上一轮处置（O3CL 处置第 29 行）的写法。本次记录报告就状态只说了 §2.6 表中「O3 保持 `partially_proved`；正式 audit_twenty_seven 不变——符合」，以及 §6「结论 PASS 仅针对这一哈希的冻结稿」（O3LI-03）。

**§2 逐条处置表（第 53–66 行）。** 各行的「问题」与报告 §5 的 O3LR-01…12 一致，「处置」与正文的实际改动一致（§3.1、§3.3）。例外是两处「位置」栏不全：
- O3LR-11 没有列 §10（第 803 行的「且不要求 $c_*\eta<\frac14$」）；
- O3LR-02 的改写还波及 §10 第 818 行的前半句。

见 O3LI-06。

**§3 不改动的部分（第 72–82 行）。**
- 「没有定理被削弱。式 (1)–(11) 与 63 个显示式中的 62 个不变」：属实（§3.2）。
- 「各引理、定理、推论的陈述只有两处措辞补充」：实际为三个陈述（推论 8.1(b)、引理 4.1、引理 7.2），而且 8.1(b) 还有 O3LR-06 的「表明」→「提示」（O3LI-06）。
- 「O3LR-11 的范围说明. 它不改变任何证明……」：属实（§3.4 第 6 环）。
- 「证据数字」：属实（§4.3）。复核人 `check_counts.py` 的输出确为「purely cancelling 308, genuine relations 58」。
- 「复核人 §6 的后续建议…写入 §5 的提示词备选」：属实。

### 5.2 §5 的下一项研究提示词（第 109–162 行）

`inc_prompt.py` 的机械核对：
- 15 个记录 ID 在 audit_twenty_seven 索引中各出现一次：A-CHAIN-IS-CCM24-27、A-CLOSURE-DEFECT、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-DEFICIENCY-NUM、A-FLOQUET-NO-BLOCK、A-FREQ-IS-GUDERMANN、A-JACOBI-RESONANCE、A-PR-ARCHIMEDEAN-WKB、A-RESONANCE-FREQ-ARITH、A-RESONANCE-SPECTRUM、C-ARCH-JACOBI、CCM24-T1-S4、S-HERMITE-DEFICIENCY、UNVER-C-PROLATE-REALIZATION、UNVER-RESONANCE-LAST-STEP。
- CLASSIC-JacobiDeficiency 在 91-SOURCES 中恰有一行。
- 所列 11 个 Library 文件都存在。
- 与上一轮处置 §5 的提示词逐行比较，改动只在以下几处：文件清单（「前七个子命题」）、读取的记录清单、「现状」各条、候选段与备选段，以及方法要求中「部分频率配置」改为「部分参数或系数符号」。约束段逐字未变，末句为「结束时直接在聊天发送下一项研究提示词，并以定时任务的形式发送和执行下一项研究的提示词。」，符合要求。

**现状陈述。** 与 Library 中的已审文件一致，并含本次记录的更正：
- O3U 的二择一与临界情形除外；
- O3B 的 Levinson 图卡、标架图卡与 (M1)–(M4)；(M3) 的转述与 O3B 第 378 行一致；
- 第三子命题的 $(2\sigma+1)\pi/4$；第四、第五子命题的结论；
- O3CL 的 (C) 带 $w(\pi)=1$；
- 本子命题：门槛、$\tau=0$ 与「不要求 $c_*\eta<\frac14$」、「当且仅当／充分条件」、更正后的系数 $-(\sqrt\kappa/(2\sqrt2))C\cos\varphi'\log\min(j,1/\Omega)$、注 5.3 的「提示」；
- O4 首个子命题。

**候选 (d) 的设定与预期。**
- 设定中的数学正确：$C_\pi^2=2\pi\lambda^2$ 时 $\mu_\infty^2=8C_\pi^2/\kappa=1$，$k_\infty=1-\mu_\infty^2=0$；$N_\infty=\widehat N(\mu_\infty,0)=\begin{pmatrix}\mu_\infty&1\\-\mu_\infty^2&-\mu_\infty\end{pmatrix}$ 非零而平方为 $0$（O3U (4)）。
- 目标 (ii) 写作「预期……须准确推出或否定」，(iii) 写作「核对……是否」，「断点的准确位置」是指令性的描述。这些都标为待证，没有当作结论。
- 有两处不准确：
  - 括注「（A-CHAIN-IS-CCM24-27 所说的 Jordan 盒临界情形）」张冠李戴：该记录（及 O2 第 130 行）所说的 Jordan 盒临界情形，是这类链首阶转移矩阵的二重根，Kato 稳定性因此不可用；它对一切这类链都成立，不是 $k_\infty=0$ 的门槛情形（O3LI-04）。
  - 理由段（第 97 行）与目标 (iii) 的前提「同一个 $j^{-1/2}$ 系数正是平均相位中 $\log n$ 项的系数」，与本文件注 7.6 及本人的数值不符（O3LI-05）。
- 备选「漂移的发散性」中「Ω=0 线的严格可算系数（其图卡相位中 log j 的系数为 −(√(2κ)/4)c_0，复核数值四至五位一致）」准确：本人以符号级数精确得到这一系数（§3.3）。只是推导尚未写入任何已审文件，下一项研究须自行写出。

**方法要求。** 与 `records/local-materials.md` 第 11 行的共同规则一致：至少三种机制不同的路线，不足时说明、不凑数；未入单的经典结果须自证或单列且不承重；双向无界时不擅用 Friedrichs；较弱接口单列；遇阻深入。

### 5.3 处置文件 §6（本次记录约束）

- **启动。** 与台账 `local_research.round_started_by`、正文无冲突。
- **范围。** 与 `git-status.txt` 一致：改动只在 `Library/` 下，且都未提交（三个已修改的元数据文件与未跟踪的本地新增文件）；正式 audit_twenty_seven 不变。
- **账本。** 删除重复项后的状态正确：前 86 条不变，只追加 1 条，事件名不重复（§2.4）。
- **代理与状态。** 与台账一致：O3、O4 为 `partially_proved`，原目标 `baseline_status` 为 `OPEN`，`local_resolution` 为 `partially_resolved`。

### 5.4 两份 README 的新首段

- **内容与正文一致。**
  - 两段都写明完整复核 PASS（0／0／9 MINOR＋可选 3 均处置）、增量复核「待做」（这是预期的，待回填），以及 O3 `partially_proved`、正式 audit_twenty_seven `OPEN`。
  - 根 `README.md` 的首段还写明以下各项：
    - (L∞) 的定义（含 $w(\pi)=1$、(H3⁺)、门槛 $C_\pi^2<2\pi\lambda^2$）；
    - 定理 C∞ 的「可取 $\tau=0$，且不要求 $c_*\eta<\frac14$」；
    - 定理 7.1 的「当且仅当……充分条件」；推论 8.1 的 `THM-COND`；
    - 注 5.3 的「启发式与 NUM……提示」。
  - `route-c/proofs/README.md` 的首段只列条目名与状态，并把注 5.3、注 7.6 标为启发式；它与正文的条目一一对应。
- **没有越界陈述。** 根 README 中「推论 8.1（THM-COND：以 $(\mathrm S^{\infty,+}_{\mathcal P,\sigma})$ 为条件；…）」没有重复写门槛；但同段 (L∞) 的定义已含门槛，作为导航摘要可以接受。

### 5.5 台账

| 键 | 核对结果 |
|---|---|
| `tasks[O3].status` | `partially_proved`，未变 |
| `completed_subclaims[O3-COUNTABLE-LINE-BOUNDARY-DATA].status` | `reviewed`，与正文第 118 行一致（按前几轮惯例在增量复核前记入） |
| `….scope` 与 `tasks[O3].resolved_scope` 末段（两处文字相同） | (1)–(6) 与正文一致：(L∞) 的定义含 $w(\pi)=1$、「(H3′) 的界 η 不必小」与门槛；「不要求 c_*η<1/4」；「准确的充要条件……充分条件」；更正后的系数；C7、C8 的数值与正文 §9 相同。(7) 写「以 (S^{∞,+}_{P,σ})……为输入，定理 C∞、推论 6.1、定理 7.1 对实际 T_0 成立」，漏门槛 $C_\pi^2<2\pi\lambda^2$（O3LI-02） |
| `tasks[O3].remaining_gap` | 基本准确，「提示一般不存在，启发式与 NUM」「充要条件是 ϑ 收敛，(C_log) 为充分条件」都对；「带渐近意义的边界数据与延拓参数化只得以 (S^{∞,+}_{P,σ}) 为条件」把延拓参数化也限于 $(\mathrm S^{\infty,+})$，而推论 8.1(b) 在 $(\mathrm S^\infty)$ 与门槛下已给出标架图卡上的 $U(2)$ 参数化（O3LI-09，可选）。子命题条目中的 `remaining_gap` 与此相同 |
| `tasks[O3].next_action` | 准确；候选 (d) 写作「预期……须准确推出或否定」「核对……是否」 |
| `….conditional_input` | 准确，但把纯算术的引理 7.4 与抽象的注 6.3 一并归入「(input: the class (L-infinity) …)」（O3LI-09，可选；同 O3CI-07 的类型） |
| `….numerical_conjecture` | 准确，措辞为 suggest，并注明 C6「outside the class, one realization」与系数「confirmed by the reviewer's numerics」 |
| `….decides` | 「asymptotic … boundary data exist for the countable-line class under (C) with summable unstructured remainder」漏门槛（O3LI-02）；其余与正文一致，含「iff the drift converges … (C_log) is sufficient (its necessity is not proved); no smallness c_* eta < 1/4 … is needed」 |
| `….full_audit_result` | 与处置表一致；「four label lines」不尽准确（O3LI-06） |
| `tasks[O3].z1_followups[17..20]` | [17] 的 $(\mathrm S^{\infty,+})$ 定义及其与 $(\mathrm S^0)$、$(\mathrm S^{\infty,\rm w})$、$(\mathrm S^\infty)$ 的关系与 §8 一致。[18] 的拟登记文本漏门槛（O3LI-02）。[19] 与注 8.2 一致。[20] 的「即 (H3⁺) 不能换成 e^sm→0」宜写「提示」（O3LI-08） |
| `tasks[O3].full_scope_coverage.decision` | 新段含门槛与「heuristically」，准确 |
| `goal.local_resolution_note` | 新段含门槛，准确；「一般没有 j^{−3/4} 归一的边界值（注 5.3，启发式与 NUM）」宜写「提示」（O3LI-08） |
| `local_research` | 字段准确：`current_subclaim`、`incremental_review: not_yet_run`（预期）、`next_round_decided_by`、`round_started_by`。`next_task_reason` 中「the same j^{-1/2} coefficient is the log n coefficient of the averaged phase」与 O3LI-05 同 |
| `tasks[O3].incremental_audit_result` | 仍为 O3CL 的结果，回填前的预期状态（O3LI-12） |

O3 保持 `partially_proved`，正式状态 `OPEN`，没有过度主张实际链或原目标的结清。

### 5.6 预增量校验（`route-c-o3-clbd-preincremental-validation.json`）

`result: PASS`。本人以 `inc_validation.py` 与 `inc_scope.py` 逐项复算，全部与快照一致：

| 校验项 | 所记 | 实测 |
|---|---|---|
| `prior_file_count`、`protected_unchanged_count` | 478、475 | 478、475 |
| `changed_prior_files`、`missing_prior_files` | 三个元数据文件、空 | 同 |
| `initial_history_prefix_preserved`、`history_length` | 86、87 | 86、87 |
| `files_added_since_round_start` | 11 个（不含校验文件本身） | 快照新增 12 个，即这 11 个加校验文件 |
| `other_tasks_unchanged`、`other_original_goals_unchanged`、`other_top_level_keys_unchanged`、`prolate_goal_lists_extended_only` | true | 均成立 |
| 两个 README 后缀 | true | 成立 |
| `proof_diff_…_changed_lines`、`…_minimal` | 107、103 | 107、103 |
| `numbered_equation_count`、`display_equation_count` | 11、63 | 11、63（只有第 62 个显示式改变） |
| `post_disposition_sha256`（14 项） | — | 全部一致 |
| `HEAD`、`git_status` | `da86ba1b…`、135 行 | 一致；`git-status.txt` 只多校验文件本身 |
| 状态 O1–O4、`recommended_next_task`、原目标 | reviewed／partially_proved×3、O3、partially_resolved／OPEN | 同 |
| `progress_json_ends_with_newline` | true | 成立 |
| `pending_markers_left` | 7 | 7：正文第 3、873 行；处置第 3、69、86 行；两份 README 新首段各 1 处（「待做」） |
| `o3_ledger_unfinished_values`、`o3_task_incremental_result_is_this_round` | 0、false | `tasks[O3]` 中无占位标记；`incremental_audit_result` 仍属上一轮 |
| `raw_pipes_in_table_math` | 空 | 空 |

这 7 处占位标记都来自增量复核结果尚未回填的地方，符合预期。其中处置第 69 行是对状态行改动的引述（「正文状态行改为『…；最终独立增量复核待做』」），回填时须一并改写，否则 `final` 阶段的标记计数不会为 0（O3LI-12）。台账 `local_research.incremental_review` 的 `not_yet_run` 不在该计数范围内，也须回填。

## §6 逐条发现

分级口径与完整复核相同：
- **BLOCKER**：结论不成立，或证明有不可修补的缺口；
- **MAJOR**：证明缺少实质步骤，或承重输入不当，但可修补；
- **MINOR**：数学、量词、引用、状态、数字与文字不一致，但不影响结论；
- **可选**：建议；
- **信息**：提示，不要求修改。

本次 **BLOCKER 0、MAJOR 0**。

### O3LI-01（MINOR）第 7 行对「对象」的描述与 O3LR-11 新写的范围陈述不一致

- **位置。** 处置后正文第 7 行：「对象是 O3 第六子命题（…O3CL）定理 B‴(i) 的极限圆类中、无结构余项为零或可和的部分。」对照第 37、71、521、803 行。
- **问题。**
  - O3CL 定理 B‴(i) 只在 $c_*\eta<\frac14$ 时给出两链极限圆（O3CL 第 194 行）。按字面，「B‴(i) 的极限圆类」是 $C_\pi^2<2\pi\lambda^2$ 且 $c_*\eta<\frac14$ 的链。
  - 处置后的第 521 行却明言「(L∞) 含有 O3CL 判据不覆盖的大 $\eta$ 链」，第 37、71、803 行也写「$\eta$ 不必小」「不要求 $c_*\eta<\frac14$」。
  - 第 7 行冻结稿原样保留，没有随 O3LR-11 更新。
- **为何是问题。** O3LR-11 是本次记录唯一扩大了明示范围的处置，完整复核人要求专门核对。范围陈述在引言与 §0、注 5.2 之间自相矛盾，读者可能把对象理解为 $c_*\eta<\frac14$ 的子类。§3.4 已核实，数学上正确的是新陈述。
- **建议的最小修改。** 第 7 行改为：「对象是 O3CL 定理 B‴ 的椭圆侧（$C_\pi^2<2\pi\lambda^2$）中无结构余项为零或可和的链，即 §0 的 (L∞)；其中 $\eta$ 不必小，含 O3CL 判据（$c_*\eta<\frac14$）不覆盖的链（注 5.2）。」

### O3LI-02（MINOR）台账三处陈述结论时漏写门槛 $C_\pi^2<2\pi\lambda^2$

- **位置。**
  - `tasks[O3].completed_subclaims[O3-COUNTABLE-LINE-BOUNDARY-DATA].scope` 第 (7) 项，及与之逐字相同的 `tasks[O3].resolved_scope` 末段第 (7) 项：「推论 8.1（THM-COND）：以 (S^{∞,+}_{P,σ})（线表满足 (C)，余项分解中无结构项有界且可和；本地命名，未证）为输入，定理 C∞、推论 6.1、定理 7.1 对实际 T_0 成立」；
  - `tasks[O3].z1_followups[18]`（拟在 Z1 登记的文本）：「满足 (C) 且无结构余项可和的可数谱线调制链类有 z 无关的 Levinson 型边界数据、边界辛型与 U(2)／U(1)² 参数化（一切解 O(j^{−3/4})）……拟作为本地 reviewed 定理登记」；
  - 同一子命题条目的 `decides`：「asymptotic (Levinson-chart) boundary data exist for the countable-line class under (C) with summable unstructured remainder」。
- **问题。** 三处都没有写 $C_\pi^2<2\pi\lambda^2$。$C_\pi^2>2\pi\lambda^2$ 时两链极限点（O3CL 定理 B‴(ii)），既没有边界数据，解也不是 $O(j^{-3/4})$。正文推论 8.1(a)（第 719 行）与 §0 第 7 条（第 101 行）、根 README、`goal.local_resolution_note`、`full_scope_coverage.decision` 与 history 新条目都写了门槛。
- **为何是问题。** 这是 O3LR-03 同一类型的量词缺失。其中一处是拟登记为本地 reviewed 定理的 Z1 文本，若照登，就成了一条错误的陈述（同 O3CI-03 的情形）。
- **建议的最小修改。**
  - (7) 改为「……为输入，且 $C_\pi^2<2\pi\lambda^2$ 时，定理 C∞、推论 6.1、定理 7.1 对实际 T_0 成立」；
  - `z1_followups[18]` 在「无结构余项可和的可数谱线调制链类」后补「在 C_π²<2πλ² 时」；
  - `decides` 补「with C_pi^2 < 2 pi lambda^2」。

  在生成台账的工具中改相应常量即可。

### O3LI-03（MINOR）处置 §1「认可范围」把一句本次记录复核报告中没有的话归于复核人

- **位置。** 处置第 47 行：「**认可范围.** 复核人认为本地子命题可在处置 MINOR 后记为 `reviewed`；O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。」
- **问题。**
  - 本次记录完整复核报告（`dc8c7778…f80`）中没有这句话或同义的话。「reviewed」只在报告第 107 行出现，指 O3B 等已审文件；「记为」「认可」都不出现。
  - 这句与上一轮 O3CL 原报告第 973 行（「本地子命题可以在处置 MINOR 之后记为 `reviewed`…」）及上一轮处置第 29 行逐字相同，是沿用的模板文字。
  - 本次记录报告关于状态只有 §2.6 表中「O3 保持 `partially_proved`；正式 audit_twenty_seven 不变——符合」与 §6「结论 PASS 仅针对这一哈希的冻结稿」。
- **为何是问题。** 任务说明要求核对 §1 的陈述（含复核人自述）是否准确。处置文件不应把复核人没有说过的判断归于复核人。子命题记为 `reviewed` 本身符合惯例（PASS，0／0），这一点不受影响。
- **建议的最小修改。** 改为：「**状态.** 复核报告未就子命题状态另行表态；按 PASS（BLOCKER 0／MAJOR 0）与惯例，本地子命题在处置后记为 `reviewed`。报告 §2.6 确认 O3 保持 `partially_proved`、正式 audit_twenty_seven 不变。」

### O3LI-04（MINOR）§5 提示词把临界情形 $C_\pi^2=2\pi\lambda^2$ 说成「A-CHAIN-IS-CCM24-27 所说的 Jordan 盒临界情形」

- **位置。** 处置第 130 行（提示词「设定」）：「此时 k_∞=0、μ_∞²=1，N_∞=N̂(μ_∞,0) 为非零幂零阵（A-CHAIN-IS-CCM24-27 所说的 Jordan 盒临界情形）。」
- **问题。**
  - A-CHAIN-IS-CCM24-27（THM）的原文是「Deficiency $\le1$ per chain; the Kato stability argument is NOT available (Jordan-box critical case: even an $O(n)$ perturbation of the entries is not relatively bounded)」。它说的是这类链在首阶上的二重根：$B_j$ 与 $-(A_j+A_{j-1})$ 的 $O(j^2)$ 部分相消，即 O2 第 130 行所说的「Jordan 盒临界情形」。这对一切这类链都成立，正是需要 $\varepsilon_j$ 标度与平均化的原因。
  - $C_\pi^2=2\pi\lambda^2$ 是 $\varepsilon_j$ 标度之后的第二层退化：$N_\infty=\widehat N(\mu_\infty,0)$ 幂零。这是两件不同的事。
  - 设定本身的数学（$k_\infty=0$、$\mu_\infty^2=1$、$N_\infty$ 非零幂零）是对的，问题只在括注。
- **为何是问题。** 提示词将以定时任务原样执行。括注把一条正式 THM 记录的内容转述错了，下一项研究可能据此把该记录引为临界情形的出处。共同规则要求转述正式记录时准确承载。
- **建议的最小修改。** 删去括注，或改为「（这是 $\varepsilon_j$ 标度下的第二层 Jordan 盒；A-CHAIN-IS-CCM24-27 所说的首阶 Jordan 盒临界情形（Kato 稳定性不可用）对一切这类链都成立，与此不同）」。

### O3LI-05（MINOR）处置 §5 理由与台账把「$k_j-k_\infty$ 的 $j^{-1/2}$ 系数」说成「平均相位中 $\log n$ 项的系数」，与本文件注 7.6 不符

- **位置。**
  - 处置第 97 行：「**与 (M3) 相连.** 同一个 $j^{-1/2}$ 系数，正是 O3B (M3) 指出的、阻碍规范正规形相位的平均相位中 $\log n$ 项的系数。」
  - 提示词目标 (iii)（处置第 134 行）的前提：「核对 k_1 是否正是 O3B (M3) 所说平均相位中 log n 项的系数」。
  - 台账 `local_research.next_task_reason`：「the same j^{-1/2} coefficient is the log n coefficient of the averaged phase that O3B (M3) identified as the obstacle…」。
- **问题。**
  - 在本文件与 O3CL 的约定中，$\mu_j=\langle S\Pi^{\rm a}\rangle_j$，$k_j=1-\mu_j^2$（O3CL 第 214、272 行）。对 $\Omega=0$ 的线，$g^{\rm a}$ 带因子 $e^{i\Omega}-1=0$，所以 $\mu_j=0$、$k_j\equiv1$、$k_1=0$。
  - 然而平均相位仍有 $\log j$ 项，系数为 $-\frac{\sqrt{2\kappa}}4c_0$。它经 $\langle E''\rangle_{12}=-\varepsilon X^{\rm lin}$ 进入 $\Lambda$。注 7.6 第 701 行明说「$\Omega=0$ 的部分在平均相位 $\Theta$ 中（经 $\langle E''\rangle$）」；复核人 n76 的数值、本人外推到十位的数值与本人的符号级数（§3.3）都给出这个系数。
  - 一般地，$\omega_j$ 的 $j^{-1}$ 项同时含 $\frac{c_\varepsilon}{2\sqrt{k_\infty}}k_1$ 与 $\langle E''\rangle$ 的 $1/j$ 系数（经 $\frac12(e_{12}-e_{21})$ 一类的一阶扰动），与目标 (ii) 的 $\Delta_{\rm eff}$ 同型。O3B (M3)（O3B 第 378 行）只写出了前者。
- **为何是问题。** 这是推荐下一项研究的理由中的一条数学断言，在本次记录已有反例（$\Omega=0$ 线：$k_1=0$ 而 $\log n$ 系数非零）。它不承重，提示词目标 (iii) 也写作「核对……是否」，但前提会把下一项研究引向错误的等式。
- **建议的最小修改。**
  - 第 97 行改为：「**与 (M3) 相连.** $k_\infty>0$ 时，平均相位中 $\log n$ 项的系数由 $k_j-k_\infty$、$\mu_j-\mu_\infty$ 的 $j^{-1/2}$ 系数与 $\langle E''\rangle$ 的 $1/j$ 部分共同决定（与 $\Delta_{\rm eff}$ 同型）；O3B (M3) 只写出前者，注 7.6 的 $\Omega=0$ 线（$k_1=0$，系数 $-\frac{\sqrt{2\kappa}}4c_0$）说明后者一般不为零。」
  - 目标 (iii) 改为「给出 $k_\infty>0$ 时平均相位中 $\log n$ 项的系数，核对它与 $k_1$、$\langle E''\rangle$ 的 $1/j$ 系数及 $\Delta_{\rm eff}$ 的关系」。
  - `next_task_reason` 同步改写。

### O3LI-06（可选）改动的申报与摘要有几处不全

- **位置与问题。**
  - (a) 处置第 65 行 O3LR-11 的「位置」栏只列「§0、注 5.2、引理 4.1、引理 7.2」，正文 §11 第 868 行也只写「§0 与注 5.2」。实际上 §10 第 803 行也加了「且不要求 $c_*\eta<\frac14$」。
  - (b) 正文 §11 第 862 行把 O3LR-05 写成「§2 两处」，而 §10 第 803 行也改了；处置表第 59 行列了 §10。
  - (c) §10 第 818 行前半由「核实注 7.6 中的相消与系数，构造 $\sum|C_k|\log(1/\Omega_k)=\infty$ 的例子」改为「以注 7.6 中修正后的系数为起点，构造…且相位同号的例子」。这随 O3LR-02 与复核人 §6 第 3 条而来，处置表没有列出。
  - (d) 处置第 74–76 行「各引理、定理、推论的陈述只有两处措辞补充」实际涉及三个陈述（推论 8.1(b)、引理 4.1、引理 7.2）；推论 8.1(b) 除补门槛外还有「表明」→「提示」，后者已在第 60 行 O3LR-06 中申报。
  - (e) 台账 `full_audit_result` 与 history 新条目说现行输出「identical except four label lines ([T2] sharpness twice, [M], [D])」。但第 155 行（[D]）不只是标签，还加印了新的计数 308／58／10。处置第 61、78 行与正文第 765 行的说法是准确的。
- **为何是问题。** 申报清单是增量复核与日后核对的依据。这些改动本身都正确，属于记账层面的问题。
- **建议。**
  - (a)(b) 在处置表与 §11 的相应条目中补「§10」；
  - (c) 在 O3LR-02 或 O3LR-06 的「位置」中补「§10 下一步」；
  - (d) 改为「三个陈述有措辞改动：推论 8.1(b) 补门槛并把『表明』改为『提示』，引理 4.1、7.2 补常数依赖」；
  - (e) `full_audit_result` 改为「three label lines ([T2] sharpness twice, [M]) and the [D] line with the added classification」。history 新条目按只追加规则不改，可在增量复核的新 history 条目中记一句更正。

### O3LI-07（可选）注 7.6 末段（第 703 行）「本文件没有核实上述相消与系数」宜随 O3LR-02 改写

- **位置。** 第 703 行，对照第 691 行（「两者在差中精确相消」）与第 697–699 行（复核人的数值）。
- **问题。** 处置后，相消已作为精确等式写出（经复核人 sympy 核对），系数也已更正并引用了复核人的数值。末段仍说「本文件没有核实上述相消与系数」，字面上不错，因为它们确实不是本文件的证明；但与前文并列时读起来自相矛盾。
- **建议。** 改为：「上述相消经复核人符号核对，系数经复核人数值核对（`NUM`）；它们都不是本文件的证明。本文件不主张漂移可以发散；§9 [M] 只在抽象模型中演示这一机制。」

### O3LI-08（可选）O3LR-06 的「提示」措辞未同步到台账两处与注 5.3 首句

- **位置与问题。**
  - (a) `goal.local_resolution_note` 新段：「无结构余项不可和时一般没有 j^{−3/4} 归一的边界值（注 5.3，启发式与 NUM）」。正文同类的第 807 行已改为「注 5.3 提示一般没有……」。
  - (b) `tasks[O3].z1_followups[20]`：「……（数值对照 C7、C8），即 (H3⁺) 不能换成 e^sm→0；不写作定理」。
  - (c) 注 5.3 首句（第 523 行）：「本注说明 (H3⁺) 不能换成 $e^{\rm sm}_m\to0$」。
- **为何是问题。** 三处都带「启发式与 NUM」或「不承重」的标注，不构成越界。完整复核也没有把冻结稿第 799 行同型的写法列为发现。只是与处置后正文的口径不完全统一。
- **建议。**
  - (a)(b) 改为「提示……」；
  - (c) 改为「本注以启发式提示……」。

### O3LI-09（可选）台账 `remaining_gap` 的「延拓参数化」与 `conditional_input` 的归类

- **位置与问题。**
  - (a) `tasks[O3].remaining_gap`，以及与之逐字相同的子命题条目 `remaining_gap`：「带渐近意义的边界数据与延拓参数化只得以 (S^{∞,+}_{P,σ}) 为条件」。推论 8.1(b) 在 $(\mathrm S^\infty_{\mathcal P,\sigma})$ 与门槛下已给出标架图卡上的定理 D2，即 $U(2)$ 参数化（O3B 注 5.2）。只有「带渐近意义」的那一部分才需要 $(\mathrm S^{\infty,+})$。同一字段后文「只有 O3B 注 5.2 的标架图卡」的说法与此相容，前句则把参数化本身也限于 $(\mathrm S^{\infty,+})$。
  - (b) 子命题条目 `conditional_input` 把引理 7.4（Gauss 有理点的 Liouville 下界，纯算术）与注 6.3（对任一满足所列渐近的极限圆链成立）一并归入「unconditional class theorems (input: the class (L-infinity) on the given sequence…)」。与上一轮 O3CI-07 同类。
- **建议。**
  - (a) 改为「带渐近意义的边界数据（及以其表述的延拓参数）只得以 (S^{∞,+}_{P,σ}) 为条件；标架图卡上的 U(2) 参数化在 (S^∞_{P,σ}) 与门槛下已有（推论 8.1(b)）」；
  - (b) 把引理 7.4 移入「unconditional abstract lemmas」，把注 6.3 写作「abstract (any limit-circle chain with the stated asymptotics)」。

### O3LI-10（可选）Q-CONTROL 第 246 行与注 5.2 首条在与 O3B 定理 C 比较时宜限于 $e^{\rm sm}\equiv0$

- **位置。** 第 246 行：「有限谱线：…；图卡相位与 O3B 定理 C 的图卡相位只差收敛序列（注 5.2）」；第 519 行：「**谱线有限时.** …(8) 的相位 $\Theta'$ 与 O3B 的图卡相位只差一个收敛序列」。
- **问题。** O3B 定理 C 只在 (L)（谱线有限且 $e^{\rm sm}\equiv0$）下给出图卡。谱线有限而 $e^{\rm sm}$ 非零但可和时，O3B 定理 C 不适用，「O3B 定理 C 的图卡相位」无所指。$\vartheta$ 收敛这半句则对一切有限谱线成立，因为 $U$ 已并入可和余项，$\mathfrak E$ 只含结构部分的有限个频率。作为对照组，本意显然是 O3B 的 (L)；第 42 行也写明 (L) 是「谱线有限、$e^{\rm sm}\equiv0$」。
- **建议。** 两处的「有限谱线」改为「有限谱线且 $e^{\rm sm}\equiv0$（O3B 的 (L)）」，或在比较半句前补「在 (L) 下」。

### O3LI-11（信息）[D] 的计数约定；A-JACOBI-RESONANCE 的 ref 分隔符

- **[D] 的计数约定。** 18590、366、308、58、10 都是按「可重复多重集 × 全部符号向量」计的。在这一约定下，含重复谱线的同一个带号多重集按符号排列被计多次，例如 $\{+\gamma,-\gamma\}$ 计为 $(+,-)$ 与 $(-,+)$ 两次。按不同的带号多重集计，零频为 109 个：纯相消 77 个、含相消对的真正关系 22 个、不含相消对的 10 个（`inc_D_zero.py`）。正文第 795 行与作者脚本的约定一致，本人复算的数字也一致，只是正文没有说明约定。不要求修改；若改，可在 [D] 行补「（按多重集×符号向量计）」。
- **A-JACOBI-RESONANCE 的 ref 分隔符。** 第 192 行写「Thm 4.2；numerics -1b」，索引原文为「Thm 4.2; numerics -1b」，只是全角与半角之别。

### O3LI-12（信息）本复核之后须回填的各项，以及校验的注意点

- **须回填的各项。**
  - 正文第 3 行状态行与 §11 第 873 行；
  - 处置第 3、86 行，以及第 69 行对状态行的引述；
  - 两份 README 新首段中的「待做」；
  - 台账：
    - `local_research.incremental_review`（`not_yet_run`）；
    - `tasks[O3].incremental_audit_result`（仍是上一轮 O3CL 的结果）；
    - 子命题条目的 `incremental_audit_file` 与 `incremental_audit_result` 两个键（前六个子命题的条目都有，本条尚无）；
    - `tasks[O3]` 与 `goal` 的 `audit_files`（加本报告），`tasks[O3].evidence_files`（加 final-validation）；
    - `history` 追加一条，可在其中记 O3LI-06(e) 的更正。
- **校验的注意点。** 若 `final` 阶段要求占位标记为 0，处置第 69 行的引述也会被计入，须改写（例如「正文状态行已回填」）。另宜沿用 O3CI-09 的建议，在 `final` 检查中断言正文 §11 含增量复核结果与本报告的 sha256。

## §7 结论与建议

**结论：PASS。BLOCKER 0／MAJOR 0／MINOR 5／可选 5／信息 2。**

- **数学部分无误。** 处置新写或改写的数学内容都由本人独立重推成立：
  - 注 6.2 的 $\det G=w_*^2\det[\cdots]=w_*$；
  - 注 7.6 的新系数，以及 $e_{12}$、$e_{21}$ 中 $\mathcal P$ 的线性部分的精确相消；系数在 $\Omega=0$ 的极限下由本人的符号级数精确确认，并有十位数字的外推；
  - 推论 8.1(b) 的门槛；
  - 引理 3.2 第 1 步新增的一段（$\theta_N\ge\frac{2\theta_\infty}5N^{-1/2}$，$\delta_+\le\frac{5\pi}{16}N^{-1}<2\eta$ 对一切 $N\ge1$，以及不变号的论证）；
  - 注 5.3 对 $2\theta$ 应用引理 3.2；
  - Q-CONTROL 中「$\mathfrak E=0$，$\vartheta\equiv0$」与两张图卡的关系；
  - 引理 4.1、7.2 的常数依赖。

  式 (1)–(11) 不变；63 个显示式中只有注 7.6 的一个改变；34 个陈述标题不变。
- **O3LR-11 的范围陈述成立。** 本人沿定理 C∞ 与推论 6.1 的证明链逐环核对：引理 5.1(a) 的逐点界与 $U$ 可和、O3CL 定理 A‴ 第 1、2 步、引理 4.1、O3B 定理 C(b)(c) 的证明、命题 D1(iv) 经定理 C∞(c) 与 CLASSIC-JacobiDeficiency 得到，都不经过任何 $\eta$ 的小性条件，(H3′) 本身也不含小性；大 $\eta$ 的链确在 (L∞) 中且不被 O3CL 判据覆盖。唯一的问题是第 7 行的对象描述没有随之更新（O3LI-01）。
- **证据。** 现行脚本复跑除计时外逐字节一致（436.5 s）。现行输出与审定版只在 [T2] 锐性两行、[M]、[D] 各一行与计时行不同。§9、注 3.3 的新数字全部核对无误。本人以独立方法重算 [D]：366＝308＋58，其中 10 个不含相消对。
- **范围与台账结构。** 哈希、快照范围、README 后缀、history 前 86 条与只追加 1 条、其余键不变，全部核对无误；预增量校验的每一项都与快照一致。
- **发现集中在处置文件、台账与提示词的文字。**
  - 五条 MINOR：
    - 第 7 行的对象描述（O3LI-01）；
    - 台账三处漏门槛（O3LI-02）；
    - 处置 §1 把上一轮复核的话归于本次记录复核人（O3LI-03）；
    - 提示词对 A-CHAIN-IS-CCM24-27「Jordan 盒临界情形」的误引（O3LI-04）；
    - 处置 §5 理由、提示词 (iii) 的前提与台账 `next_task_reason` 中关于 $\log n$ 系数的断言与注 7.6 不符（O3LI-05）。
  - 五条可选：改动申报与摘要（O3LI-06）、注 7.6 末段（O3LI-07）、「提示」措辞的同步（O3LI-08）、台账两处措辞（O3LI-09）、有限谱线对照限于 (L)（O3LI-10）。
  - 两条信息：[D] 的计数约定（O3LI-11）、回填清单与校验注意点（O3LI-12）。

**是否需要再做增量复核：不需要**，前提是作者只按本报告作文字处置。理由如下：
- 十二条发现涉及的都是以下文字：正文第 7 行的一句对象描述；可选的注 7.6 末段、注 5.3 首句、Q-CONTROL 与注 5.2 中的限定语；处置文件 §1、§2「位置」栏、§3、§5（理由段与提示词的两处）；台账字符串（及生成它的工具常量）。
- 这些修改不改任何定理、引理、推论、证明、式号、显示公式或证据输出。

处置人改写后，以逐行差异即可核对。建议回填时：
- 按 O3LI-12 一并回填正文状态行、§11 与处置第 69 行；
- 运行 `final` 校验；
- 人工确认正文 §11 含本报告的结论与 sha256。

若处置超出文字范围，例如改写定理 C∞、推论 6.1 或证明中的任何一步，则应另做一次增量复核。

**复核人声明。**
- 本复核只在 `/home/user/work/o3g-review/incremental-scratch/` 中写入文件，未修改 `/home/user/RH` 或只读工作区中的任何文件。
- 未运行 session_open.py 与语料中的脚本，未做任何 git 操作，未联网，未分配 rev，未改正式语料。
- 本报告只引用直读过的语料、Library 快照文件、完整复核人草稿区副本与本人的计算。
- 结论只针对 §0 所列哈希的处置后文件。
