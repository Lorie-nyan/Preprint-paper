# O3-LC-BOUNDARY-DATA 最终独立增量复核报告

被审本地子命题：O3-LC-BOUNDARY-DATA（NCG-RH Route C 计划 O3 的第二个子命题：η=0 有限谱线链的极限圆边界数据——Levinson 型渐近、边界辛型与自伴延拓）。本报告是第 2 位代理的最终独立增量复核，只核查作者对第 1 位代理完整独立对抗复核（PASS；BLOCKER 0／MAJOR 0／MINOR 7＋可选 1）及作者自查 A-01 的文字处置。复核人不是作者，未修改任何被审文件。正式基线 audit_twenty_seven 不变。下文「第 N 行」指处置后正文 `library/proofs/route-c-o3-lc-boundary-data.md` 的行号，「处置第 N 行」指处置文件的行号。

## 0. 被审对象、哈希、复核方式与操作边界

### 0.1 被审对象与哈希

以下 sha256 均为实测值，与任务给定值一致。

| 文件 | sha256 | 结果 |
|---|---|---|
| `library/proofs/route-c-o3-lc-boundary-data.md`（处置后正文，421 行） | 8f8d1498624ae1abd4cee85a997ca4d718d4eb898bac72c2723edad47dfdbbe4 | 一致 |
| `library/evidence/route-c-o3-lcbd-audited-draft.md`（冻结稿，416 行）及其副本 `frozen-draft.md` | 2be671b31c7729b1b24df75a6ba661e182664e8c9423d131c9252204b911bd75 | 一致，二者相同 |
| `library/reviews/route-c-o3-lcbd-adversarial-review.md`（完整复核原报告） | d15d3f0a1a1c71b54e55c8624feea64638cf6d40f8e7ab8c0bcefd4bba4c4a29 | 一致 |
| `library/reviews/route-c-o3-lcbd-review-disposition.md`（处置文件） | c188c6cc6dff4dded7860a0c543d58076fed50792d4e0ec7d938849916009b12 | 一致 |
| `library/evidence/route-c-o3-lcbd-check.frozen.py`（完整复核所审原脚本） | 951f119e33167f7803358227363cb29d81249ecc2185c423899e01c8ad9a7ae2 | 一致 |
| `library/evidence/route-c-o3-lcbd-check.py`（现脚本） | e22117013f6ae4edb6dcf001e22f9f968f19279fdcb66c48139870cb620de427 | 一致 |
| `library/evidence/route-c-o3-lcbd-check.out.txt`（输出） | 607dd275294ad86743c9d987caae5cb5725e0d3ea32e72eaefa7854c5fd69e42 | 一致 |
| `input-corpus/90-INDEX.jsonl` | 27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5 | 一致 |
| `git-head.txt` | 内容 da86ba1b812b5fc770e22197dfd179e31b294cc0 | 与作者校验文件中的 HEAD 一致 |

audit_twenty_seven zip 本体不在工作区，其 sha256（8971315472dd…933e）无法直接核对。能核的是：解包内的 `history/corpus-audit_thirty/MANIFEST.json` 共 2468 条，逐条 sha256 全部一致，无缺失；盘上 2469 个文件（多出的一个是 `history/corpus-audit_thirty/MANIFEST.json` 本身）。

### 0.2 复核方式

1. **完整性。** 核对上表哈希。用轮前清单 `route-c-o3-lcbd-prior-artifacts.json`（401 条）逐条比对快照。核对轮前元数据副本：`pre-round-metadata/` 的三个文件与清单哈希一致，也与 `route-c-o3-lcbd-prior-metadata.json` 中的 sha256 和 base64 内容一致。核对 `git-status.txt`。
2. **逐条处置。** 对照原报告 §5 的 O3BR-01–08 与处置文件 §2（含 A-01），逐条核对正文实际文字。
3. **差分审计。** 用 `diff -u` 自行重生成正文对冻结稿的差分与脚本差分，再逐块归类；另核对 21 个陈列公式与 16 个式号。
4. **引用核对。** 逐处直读上游原文：O1、O2、O3U 三个已审文件；`records/audit_thirty/records.jsonl` 中的 CM22-T1.6、A-CHAIN-BOUNDARY-PHASE、A-PR-ARCHIMEDEAN、A-PR-ARCHIMEDEAN-WKB、UNVER-DISCRETE-WKB-ERROR；`sources/audit_thirty/README.md` 第 189 行（CLASSIC-HermiteOscillator）。
5. **数值。** 现脚本复制到 scratch 后原样复跑，用 `cmp` 比对输出；逐项核对正文中被改动的数值陈述。另写与作者代码不共享的独立脚本：Wronski 量的符号精确核对、记号换算、母函数闭式、[Z] 预言值、[Q] 的 $d\theta/d\mu$ 与 $\Delta\mu$、本征向量的规范相位参数。
6. **台账与导航。** 结构化比对台账 JSON 的新旧两版；核对两个 README 的前置条目与旧文本后缀。
7. **提示词。** 把处置 §5 的提示词与上一轮（O3U 处置 §5）的提示词逐句比对，并对照 `records/local-materials.md` 的共同执行规则与 `route-c/HANDOFF.md`。
8. **待核标记。** 在被审文件与全 Library 中检索「待核」及其它未完成标记。

### 0.3 操作边界

- **写入。** 只在 `/home/user/work/o3b-review/incremental-scratch/` 写文件。未写 `/home/user/RH` 或工作区其它位置，未修改任何被审文件。
- **禁止事项。** 未做任何 git 操作，未运行 session_open.py，未联网。
- **Python。** 一律以 `python3 -I` 运行（Python 3.13.16）。scratch 内的脚本均从 scratch 目录运行，只经参数或绝对路径读取工作区文件。另有若干只读的单行检查（`python3 -I -c`）是在快照目录内执行的：它们不写文件，且 3.13 的 `-I` 含 safe_path，`sys.path` 不含当前目录，不会从快照导入代码。此处如实说明。
- **工具日志。** 复跑命令在后台执行时，工具链把该命令的标准输出另记在它自己的任务日志里（scratch 目录之外，非本人创建）。日志只含该命令打印的哈希、耗时与 `cmp` 结果。
- **文献。** 本报告不引用、不依赖任何未经直读的文献；所用经典事实只有 91-SOURCES 的清单条目和初等计算。
- **一次越界写入（已撤销）。** 定稿前的哈希复算中，曾误把一份 scratch 文件哈希清单（`hashes-now.txt`，只含 scratch 文件名与 sha256）重定向写到会话自带的临时目录（不在允许的写入目录内）。发现后立即删除；该临时目录中的其它内容未触碰，被审文件与工作区未受影响。

## 1. 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 6／可选 2／信息 3。**

**处置完整性。**
- O3BR-01–O3BR-08 与 A-01 的处置在实质上完整、准确；原报告的每条建议都已落实到正文。
- 差分的 13 个块全部可归到某条处置或状态回填，没有越出处置范围的改动。
- 未逐字申报的只有 §8.2 末句的替换和 §10 audit_three 条的模板补全细节，均在 O3BR-06、O3BR-07 范围内，且正确。

**数学内容。**
- 所有定理、引理、命题、推论的陈述与证明的数学内容不变：21 个陈列公式与 16 个式号逐字相同。
- 申报的两处数学新增都正确，并与上游原文一致：定理 C(b) 第 3 步「Wronski 量对任意 $z$ 为 1」，§6 开头的 $b^{(r)}$ 记号说明。

**证据。**
- 现脚本原样复跑 95 秒，输出与库内 `.out.txt` 逐字节一致，stderr 为空。
- 正文改动的数值陈述都与输出相符：[Z] 的范围与 $j^{-1/2}$ 律、[Q] 的 $\le3.1\times10^{-5}$ 与 $\Delta\mu$ 折算、[B] 的说明、A-01 的 $\le4\times10^{-6}$。
- 独立核验支持这些数字。[Z] 的 24 个读数与 $\frac z{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 的相对差 $\le1.3\%$。
- 独立核验也支持 $\theta^{\rm can}\equiv-\Theta\pmod\pi$ 的取向：由本征向量拟合出的 $c_{1/2}(-39.38)=-11.84$，与 UNVER-DISCRETE-WKB-ERROR 的实测 $-11.60$ 同号、同量级。

**台账与导航。**
- 台账 history 前 73 条原样保留，只追加 1 条；只有 O3 任务、原目标 UNVER-C-PROLATE-REALIZATION、local_research 与 history 改动；recommended_next_task 仍为 "O3"，无需改动。
- 两个 README 都是前置新条目，旧文本完整保留为后缀。
- 处置 §5 的提示词逐字保留了用户的全部长期约束：其结尾约束段与上一轮完全相同。
- §5 的母函数闭式及「在闭单位圆盘上奇点只在 $t=1$」经独立推导与数值核验成立。

六条 MINOR 都是文字、引用、量词或一致性问题，不影响任何已证结论：
- O3BI-01：$u=\rho\cos\Psi$ 约定的出处应为 A-PR-ARCHIMEDEAN 命题 3；注 6.1(c) 引文漏「Prüfer」。
- O3BI-02：§9 [Q] 行「残差同号」的位置引起歧义（外推 Wronski 比并不同号）。
- O3BI-03：处置文件对改动范围的几处描述与差分不完全一致。
- O3BI-04：正文 §10「建议下一项研究任务」未与处置 §5 的优先候选同步。
- O3BI-05：三处导航／台账文字缺「σ≠½ 时为未刻画的提议选择」的限定。
- O3BI-06：台账任务级 `incremental_audit_result` 仍是 O3U 的结果，与已更新的 `full_audit_result` 错配，且台账的待回填项未申报。

## 2. 逐条处置核对表

| 编号 | 原报告的问题与建议 | 处置是否充分 | 所在位置（处置后） | 备注 |
|---|---|---|---|---|
| O3BR-01 | [Z] 衰减律应为 $j^{-1/2}$；几处截位；[Q] 外推 Wronski 比上界；docstring 运行时间 | 充分 | 注 3.3（第 169 行）；§9 开头（第 387 行）；[Z] 行（第 394 行）；[Q] 行（第 396 行）；脚本第 29 行 | 范围 $4.7\sim8.0$、$1.1\sim1.9$、$2.2\sim3.7$ 与输出相符；$\le3.1\times10^{-5}$ 与输出最大值 $3.03\times10^{-5}$ 相符；预言式经独立核算成立（§4.2）。$N$ 的取值未写明，见 O3BI-07(c) |
| O3BR-02 | $b^{(r)}$ 与 O1 记号冲突 | 充分 | §1.2 O1 条（第 45 行）；§6 开头记号说明（第 249 行）；注 6.1(a)（第 263 行） | 记号说明与 O1 (8)、§4.5 第 4 步、推论 D 的链坐标逐一核对一致（§3.3）。§0 第 4 条（第 23 行）仍写 $\langle T_{\max}b^{(r)},b^{(r)}\rangle$，原报告未列，见可选 O3BI-07(b) |
| O3BR-03 | 注 6.1(b) 对 CM22-T1.6 重数的转述过宽 | 充分 | 注 6.1(b)（第 263 行） | 与 `records/audit_thirty/records.jsonl` 中 CM22-T1.6 的 concl 原文一致；偶 prolate 本征函数 $\psi$ 的 $\mathrm{span}\{\psi,\mathcal F\psi\}$ 上 $\mathcal F^2=1$，分裂为 $\psi\pm\mathcal F\psi$；奇函数上 $\mathcal F^2=-1$，属奇扇区。数学正确 |
| O3BR-04 | $\theta^{\rm can}=\frac\pi2$ 被直接等同于 $\Theta\equiv\frac\pi2$ | 实质充分 | §0 第 7 条（第 29 行）；注 6.1(c)（第 263 行）；猜想 6.2（第 267 行）；§9 [Q]（第 396 行）；§10 Z1（第 413 行）；台账 `z1_followups` | 对应关系 $\theta^{\rm can}\equiv-\Theta\pmod\pi$ 数学上正确，并有数值佐证（§4.6）。但 $u=\rho\cos\Psi$ 的出处应为 A-PR-ARCHIMEDEAN 命题 3，注 6.1(c) 引文漏「Prüfer」（O3BI-01）；处置表称 [Q] 行写了对应关系，实际没有（O3BI-03(b)） |
| O3BR-05 | 对 O2、O3U 的引用位置不精确（四点） | 充分 | 引言（第 5 行）；§1.2 O2 条（第 44 行）；输入表（第 66、67、75 行）；定理 C(a) 证明（第 149 行）；C(b) 第 3 步（第 161 行）；D2(iv) 证明（第 213 行） | 四点出处逐一对照上游原文，全部属实（§3.3、§3.5）。「(11)(12)(13) 经 (10) 进入」的细节见信息 O3BI-10 |
| O3BR-06 | §8 与 §0 第 8 条措辞过强 | 充分 | §0 第 8 条（第 31 行）；推论 8.1(b)（第 370 行）；§8.2 末段（第 381 行）；台账 `remaining_gap`、`full_scope_coverage` | §8.2 末句另由「任何选择都只能通过引理 D4 或定理 D2(ii) 的形式进入」改为「按定理 D2(ii)，任何选择最终都表现为一个 $\mathsf U\in U(2)$」：处置表未列，但属本条范围，内容正确（O3BI-03(a)）。「唯一的、与 Γ 交换的延拓」可补定义域限定，见 O3BI-07(d) |
| O3BR-07 | §10 未逐项满足替代路线库 §8 模板 | 充分 | §10（第 403–408 行） | audit_three、audit_six、audit_two、(M1)、猜想 6.2 五条路线的关键引理、输入、损失、是否换对象、已检验到哪步、下一步六项俱全；「障碍类型及证据强度」按严格／条件／数值／猜测分列；各项内容与正文一致 |
| O3BR-08（可选） | [Q][B] 证据的精度说明 | 充分 | §9 [Q]（第 396 行）、[B]（第 397 行） | Δμ 折算经独立斜率复核成立（§4.3）；「残差同号」的放置有歧义（O3BI-02）；斜率范围见信息 O3BI-09 |
| A-01（作者自查） | 「八组 $\le3\times10^{-6}$」与 [Q] 的 $3.3\times10^{-6}$ 不符；§10 缺 σ=3.7 例外；复测转述未限定 σ 范围 | 结论充分 | §0 第 7 条（第 29 行）；§10（第 403 行）；§11（第 419 行）；台账 `scope` | 数字核对见 §4.4。[Q] 输出 $1.570793$ 印到 6 位，真实差在 $(2.83,3.83]\times10^{-6}$ 内，$\le4\times10^{-6}$ 无论如何成立。第三项所指文字不在冻结稿中（O3BI-03(c)）；§0 第 7 条的括注式例外见 O3BI-07(a) |

**是否遗漏建议。** 原报告 §5 的建议无一遗漏。原报告 §6 的「调制链上 $T_0$ 是否上有界」处置 §3 以「未声称、不影响『不用 Friedrichs』」说明不改，合理。

## 3. 差分审计

### 3.1 差分文件的忠实性

- `diffs/proof-vs-frozen-draft.diff` 的正文与我自行 `diff -u` 的结果逐字节相同，只有头两行的路径与时间戳不同。
- 差分共 13 块，33 个 `+` 行、28 个 `-` 行，合计 61，与作者校验文件的 `proof_diff_vs_frozen_draft_changed_lines_minimal: 61` 一致。
- `diffs/evidence-script-frozen-vs-current.diff` 与三个 `diffs/metadata-*.diff` 也都与快照重生成的结果相同。
- 脚本差异只有第 29 行 docstring：「about 3-5 minutes」改为「about 100 seconds」。

### 3.2 逐块归类

| 块（冻结稿→现稿） | 现稿行 | 改动 | 归属 |
|---|---|---|---|
| 1（-1,8 +1,8） | 3 | 状态行 | 状态回填（「待核」1） |
| | 5 | 引言补 CLASSIC-HermiteOscillator「只经 O1」 | O3BR-05(4) |
| 2（-26,9 +26,9） | 29 | §0 第 7 条：相位规范、对应关系、数值界 | O3BR-04、A-01 |
| | 31 | §0 第 8 条：「本文件只给出」「这是描述，不是被证明的必要条件」 | O3BR-06 |
| 3（-41,8 +41,8） | 44 | §1.2 O2 条：第 1–5 步、$\mathcal K_j$、$M^{(3)}_j$、Wronski 量在 $z=i$ | O3BR-05(1)(2) |
| | 45 | §1.2 O1 条：$b\vert_{\ell^2_r}$ 与「O1 记作 $b^{(r)}$」 | O3BR-02 |
| 4（-63,8 +63,8） | 66、67 | 输入表 O3U 行、O2 行 | O3BR-05(1)(3) |
| 5（-72,6 +72,7） | 75 | 输入表新增 CLASSIC-HermiteOscillator 行 | O3BR-05(4) |
| 6（-145,7 +146,7） | 149 | 定理 C(a) 证明补 $\mathcal K_j$ 定义出处、$V_\infty$／行列式出处 | O3BR-05(1)(3) |
| 7（-157,7 +158,7） | 161 | 定理 C(b) 第 3 步：Wronski 量对任意 $z$ 为 1 的一行验证 | O3BR-05(2)，申报的数学新增① |
| 8（-165,7 +166,7） | 169 | 注 3.3：$j^{-1/2}$ 律、预言式、尾和量级 | O3BR-01 |
| 9（-209,7 +210,7） | 213 | 定理 D2(iv) 证明补「（定理 C(b) 第 3 步的说明）」 | O3BR-05(2) |
| 10（-245,6 +246,8） | 249–250 | §6 开头记号说明 | O3BR-02，申报的数学新增② |
| 11（-257,11 +260,11） | 263 | 注 6.1(a)(b)(c) | O3BR-02、03、04 |
| | 267 | 猜想 6.2 的相位规范说明与变号说明 | O3BR-04 |
| 12（-364,7 +367,7） | 370 | 推论 8.1(b)「本文件不给出带渐近意义的边界值」 | O3BR-06 |
| 13（-375,42 +378,44） | 381 | §8.2 末段；末句替换（未逐字申报，见 O3BI-03(a)） | O3BR-06 |
| | 387 | §9 开头：docstring 与 frozen 脚本说明 | O3BR-01 |
| | 394、396、397 | [Z]、[Q]、[B] 行 | O3BR-01、04、08 |
| | 403–408 | §10 障碍类型与五条路线。audit_three 标题加「Levinson 图卡」、关键引理加命题 D3、损失加「图卡只定到 $SO(2)$」，属模板补全，未逐字申报 | O3BR-07、A-01 |
| | 413 | §10 Z1 登记事项 | O3BR-04 |
| | 419、421 | §11 | 状态回填（「待核」2） |

**结论。** 每一处改动都能归到某条处置或状态回填，没有未申报的实质改动。未逐字申报的两处（§8.2 末句、§10 audit_three 的模板补全细节）都在相应处置条目的范围内，内容正确。

### 3.3 两处申报的数学新增

**(1) 定理 C(b) 第 3 步（第 161 行）。** 新增一行：$\mathfrak W_0(P(z),Q(z))=A_0(P_0Q_1-P_1Q_0)=1$，且 $P(z)$、$Q(z)$ 都满足第 $j\ge1$ 行，故 $\mathfrak W_n$ 与 $n$ 无关。核对如下。
- **与 O2 原文一致。** O2 引理 7.1 的证明（O2 第 453–455 行）定义 $P(z)$ 为满足 $P_0=1$ 与全部行（含第 0 行）的解，$Q(z)$ 为满足 $Q_0=0$、$Q_1=1/A_0$ 与第 $j\ge1$ 行的解；Wronski 量等于 1 只在 (2) 中对 $\phi=P(i)$、$\psi=Q(i)$ 写出。这与正文 §0 设定（第 11 行）的定义及「O2 原文只在 $z=i$ 写出」的说法一致。
- **常值性。** 同一 $z$ 处两解 $u,v$ 满足第 $n\ge1$ 行时，$A_nu_{n+1}=(z-B_n)u_n-A_{n-1}u_{n-1}$（$v$ 同理），代入得 $\mathfrak W_n(u,v)=\mathfrak W_{n-1}(u,v)$，故 $\mathfrak W_n\equiv\mathfrak W_0$；又 $\mathfrak W_0=A_0(1\cdot A_0^{-1}-P_1\cdot0)=1$。
- **精确核验。** 我另对三条随机有理系数链做了符号精确核对（`verify_incremental.py` [W1]）：$\mathfrak W_n(P(z),Q(z))-1$ 作为 $z$ 的多项式恒为 0（$n=0,\dots,6$）。
- **一致性。** 定理 D2(iv) 在 $z=\mu$ 处引用同一事实，二者一致。

**(2) §6 开头的记号说明（第 249 行）。** 说明的内容是：本文件的 $b^{(r)}:=U_r(b|_{\ell^2_r})=((-1)^jb_{2j+r})_j$，与 O1 的 $b^{(r)}=b|_{\ell^2_r}$（链坐标中为 $(b_{2j+r})_j$）相差 $(-1)^j$。核对如下。
- **O1 的定义。** O1 (8) 后（O1 第 82 行）写作 $b^{(0)}:=(b_{2j})_j\in\ell^2_0$、$b^{(1)}:=(b_{2j+1})_j\in\ell^2_1$，且 $b=b^{(0)}+b^{(1)}$（O1 §4.5 第 4 步，第 235 行）。O1 推论 D（第 90 行）的链坐标为 $c_j:=c_{2j+r}$，不带符号，并配以 $E^{(r)}_j=W_{2j+r,2j+r+2}<0$。
- **本文件的约定。** §1.1（第 39 行）的 $U_r:e_{2j+r}\mapsto(-1)^jf_j$ 给出 $u^{(r)}_j=(-1)^ju_{2j+r}$，与 O2 引理 3.1(iii)「与 $(-1)^j$ 共轭把非对角元变号」一致。
- **换算。** 定理 E(i) 的 $b^{(r)}=(-i)^r\kappa^{(r)}$ 只在本文件记号下成立：$(-1)^j(-i)^{2j+r}=(-i)^r$；按 O1 的链坐标则为 $(-i)^{2j+r}=(-1)^j(-i)^r$。`verify_notation.py` 对 $j<12$、$r\in\{0,1\}$ 作符号核对，二式与命题 F (15) 的 $i^r$ 版本均为真。

**结论。** 两处新增本身都正确，与上游定义一致。

### 3.4 其它数学性文字与「数学内容不变」

- **式子未动。** 冻结稿与现稿的 21 个陈列公式逐字相同，16 个式号相同（`check_display_eqs.py`）。
- **定理类陈述。** 唯一改动是推论 8.1(b) 的措辞，从「但没有带渐近意义的边界值」改为「本文件不给出……」，是减弱，不改数学内容。
- **非承重的数学性附注。** 改动或新增的附注都正确：
  - 注 3.3 的尾和量级。图卡中 $V_\infty^{-1}z\mathfrak n_jV_\infty$ 的对角元为 $\mp\frac{iz}{4\sqrt{\kappa k_\infty}}j^{-3/2}+O(j^{-2})$，自 $j$ 至 $N$ 求和得 $\frac z{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$，含 $k_\infty<1$ 的情形。
  - §8.2 末句，由定理 D2(ii) 直接得到。
  - 注 6.1(b) 的分裂。
  - 猜想 6.2 的变号说明，在约定 $u=\rho\cos\Psi$ 下成立。
- **对 §11 与处置 §3 的判断。** 正文 §11 的「处置不改任何……陈述或证明的数学内容」准确；处置 §3 的字面表述过宽，见 O3BI-03(a)。

### 3.5 引用核对小结

- **O2 定理 A 证明（O2 第 202–262 行）。**
  - 第 1 步含 (11)(12)(13)；第 2 步 (14)；第 3 步 (15)；第 4 步 (16)(17)；第 5 步含 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$ 与 $M^{(3)}_j=\mathcal K_{j+1}^{-1}M_j\mathcal K_j$。
  - 第 4 步写出 $\det V_\infty=-2i\sqrt{k_\infty}$（$\mu_\infty=0$ 的版本）。
  - 正文第 44 行的列举全部属实。
- **O3U（O3U 第 154–262 行）。**
  - 定理 A″ 陈述（第 183 行）定义 $V_\infty$，第二行为 $-\mu_\infty\pm i\sqrt{k_\infty}$。
  - (i) 证明第 1 步给出 (10)：「O2 (11)(12) 逐字成立」「(10) 代替 O2 (13)」。
  - (i) 证明第 4 步（第 235 行）写出 $\det V_\infty=-2i\sqrt{k_\infty}$。
  - (ii) 证明（第 261 行）写出 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$。
  - 正文第 66、149 行的出处全部属实。
- **O1。**
  - (8)(9)(10)、§4.5 第 4 步与 $b^{(r)}$ 的定义见 §3.3(2)。
  - 「$b^{(r)}\notin\mathrm{Dom}(T_0^{(r)})$」是 O1 原文；现稿写作 $b|_{\ell^2_r}\notin\mathrm{Dom}(T_0)$，二者等价，因为 $T_0=T_0^{(0)}\oplus T_0^{(1)}$。
- **CM22-T1.6（`records/audit_thirty/records.jsonl` 第 84 行）。** concl 原文为「the negative eigenvalues are simple; the positive eigenvalues coming from the prolate eigenfunctions of $P_\lambda W_{sa}$ and their Fourier transforms have multiplicity 2」，并注明「possibly finitely many exceptions」不属于本条。注 6.1(b) 的新转述与之相符。
- **A-CHAIN-BOUNDARY-PHASE（第 295 行）。**
  - **原文内容。** hyp 以 A-PR-ARCHIMEDEAN-WKB 推论 4.1 给出形状 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+O(M^{-1/2})$；dep 含 A-PR-ARCHIMEDEAN；note 写「a proof needs the limit-circle boundary form of the CM22 extension expressed in the chain's Prufer phase」；⚠️ 2026-09-14 说明 Θ≡π/2 是对多项式解的 Prüfer 相位 $\Psi_M$ 说的，任何替代量都须重新定标。
  - **$u=\rho\cos\Psi$ 的出处。** 记录本身没有写出 $u=\rho\cos\Psi$。这一约定写在 A-PR-ARCHIMEDEAN（第 294 行）concl 的命题 3：「exact 3-point inversion $\rho\cos\Psi=u_m$, $\rho\sin\Psi=(u_m\cos\theta_m-u_{m+1})/\sin\theta_m$」。
  - **规范一致性。** 该记录所用的偶链为 $A_m=a^\infty_{2m}a^\infty_{2m+1}>0$，$B_m=-(a^{\infty\,2}_{2m-1}+a^{\infty\,2}_{2m})+16\pi\lambda^2m+2\pi\lambda^2-\frac14$。这与本文件链 $r=0$ 的正规范逐项相同，$M$ 即链指标，$4\lambda\sqrt{\pi M}=\sqrt{\kappa M}$。
  - **对应关系。** 若 Prüfer 形状成立（这本身以 UNVER-DISCRETE-WKB-ERROR 为条件），则 $u_M=\rho_\infty M^{-3/4}\cos(\sqrt{\kappa M}-(-\Theta))+o(M^{-3/4})$。由定理 C(b) 的系数唯一性与命题 D3(d) 得 $\theta^{\rm can}\equiv-\Theta\pmod\pi$。正文的对应关系与之相符，只是出处写法需改（O3BI-01）。
- **CLASSIC-HermiteOscillator（91-SOURCES 第 189 行）。** 内容为 $h_n=c_nH_n(\sqrt{2\pi}x)e^{-\pi x^2}$、$c_n>0$、规范正交基，出处为「Folland 第 1 章；Stein–Shakarchi 第 5 章」，与输入表第 75 行一致。

## 4. 数值、证据与复跑

### 4.1 原样复跑

- **过程。** 把现脚本（sha256 e2211701…6de427）复制到 scratch，在 scratch 目录内以 `python3 -I` 原样运行。
- **结果。** 用时 1 分 35 秒（real 94.96 s），stderr 为空。输出 sha256 为 607dd275294ad86743c9d987caae5cb5725e0d3ea32e72eaefa7854c5fd69e42，`cmp` 判定与库内 `.out.txt` 逐字节一致。
- **对照。** 处置所称「复跑 94 秒」、正文「约 100 秒」与新 docstring「about 100 seconds」都与此相符。

### 4.2 [Z]：范围、$j^{-1/2}$ 律与预言式

- **$N$ 的取值。** 脚本 [Z] 段以 `Nn=len(A)-2` 处的 Wronski 量零点配平相位，即 $N=10^6+8$；在 $[8\times10^5,9\times10^5]$ 上拟合常数；读数为窗口 $[J,J+2000]$ 内 $\max|p-cv|/\max|p|$。
- **预言与实测。** 按 $D(j)=\frac{7.5}{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 逐项计算（`verify_incremental.py` [Z]）：

| 链（$w_*=2\sqrt{\kappa k_\infty}$） | 预言 $10^4$、$10^5$、$5\times10^5$ | 实测 $r=0$ | 实测 $r=1$ |
|---|---|---|---|
| 阿基米德 σ=½，λ=1（14.1796） | 4.760e-3、1.144e-3、2.191e-4 | 4.73e-3、1.14e-3、2.19e-4 | 4.77e-3、1.14e-3、2.19e-4 |
| 阿基米德 σ=2，λ=0.7（9.92574） | 6.801e-3、1.634e-3、3.130e-4 | 6.83e-3、1.63e-3、3.12e-4 | 6.82e-3、1.63e-3、3.13e-4 |
| {2,3} 型四线，λ=0.6（8.50778） | 7.934e-3、1.906e-3、3.652e-4 | 7.83e-3、1.91e-3、3.64e-4 | 7.95e-3、1.90e-3、3.65e-4 |
| 交错 $C_\pi=1$，λ=1，$k_\infty=0.8408$（13.0024） | 5.191e-3、1.247e-3、2.389e-4 | 5.21e-3、1.24e-3、2.39e-4 | 5.19e-3、1.24e-3、2.38e-4 |

- **相符程度。** 24 个读数与预言的最大相对差为 1.3%，「相符」属实。
- **衰减律。** 实测比值 $D(10^4)/D(10^5)\approx4.15$、$D(10^5)/D(5\times10^5)\approx5.2$；预言为 4.16、5.22。纯 $j^{-1/2}$ 律应为 3.16、2.24，$j^{-1}$ 律应为 10、5。正文「按 $j^{-1/2}$；以 $n=N$ 处的 Wronski 匹配为基准时与……相符」的表述准确。
- **范围。** 实测极值为 $4.73\sim7.95$、$1.14\sim1.91$、$2.19\sim3.65$，按两位有效数字即「$4.7\sim8.0$、$1.1\sim1.9$、$2.2\sim3.7$」。

### 4.3 [Q]：$\le3.1\times10^{-5}$、残差同号、$d\theta/d\mu$ 与 $\Delta\mu$

- **上界。** 五个本征值处的输出数据：
  - 相位差：$-1.79$e-6、$-1.23$e-5、$-3.66$e-5（$r=0$）；$-5.78$e-6、$-2.22$e-5（$r=1$）。
  - 外推 Wronski 比：$-1.12$e-6、$+9.31$e-6、$-3.03$e-5（$r=0$）；$+4.06$e-6、$-1.77$e-5（$r=1$）。
  - 故「相位差 $\le3.7\times10^{-5}$」「外推的 Wronski 比 $\le3.1\times10^{-5}$」成立。
- **残差同号。** 同号（均为负）且绝对值随 $|\mu|$ 单调增大的是相位残差；外推 Wronski 比的符号交替。正文把「残差同号」放在 Wronski 比之后，造成歧义（O3BI-02）。
- **斜率的独立估计。** 恒等式 $\mathfrak W_n(P,\partial_\mu P)=\sum_{j\le n}P_j^2\to\|P\|^2$ 由 (10) 与 $\mathfrak J\partial_\mu P=\mu\partial_\mu P+P$ 得到；与 (4) 合起来给出 $d\theta/d\mu=\|P(\mu)\|^2/(w_*\rho^2)>0$，不依赖任何图卡。按此独立计算（链推进到 $2\times10^6$，$\rho^2$ 由 $[10^6,2\times10^6]$ 上的最小二乘拟合得到，并作尾部修正）：

| $\mu$ | $d\theta/d\mu$ | $\Delta\mu=-(\text{相位残差})/(d\theta/d\mu)$ |
|---|---|---|
| −39.383383（$r=0$） | 0.02958 | $+6.05\times10^{-5}$ |
| −94.281165（$r=1$） | 0.02773 | $+2.08\times10^{-4}$ |
| −152.570089（$r=0$） | 0.02622 | $+4.69\times10^{-4}$ |
| −214.007552（$r=1$） | 0.02496 | $+8.90\times10^{-4}$ |
| −278.402747（$r=0$） | 0.02387 | $+1.53\times10^{-3}$ |

- **对 Δμ 说法的核对。**
  - 正文的「$\Delta\mu\approx+6\times10^{-5}\sim+1.5\times10^{-3}$」与上表一致，符号也对：$\theta$ 随 $\mu$ 增，残差为负，故真根在参考值之右。
  - 斜率实为 $0.024\sim0.030$，略宽于正文的「$\approx0.025\sim0.029$」，不影响结论（信息 O3BI-09）。
- **交叉检验。** 把 $d\theta/d\mu$ 从 $\mu=-60$ 积分到 $-39.383383$（$r=0$，Simpson 9 点），得 $0.60190$。作者打印的 $\theta(-39.383383)-\theta(-60)=2.127264-1.525365=0.601899$，二者吻合，同时验证了作者的边界相位读数。
- **「与参考本征值本身的精度相当」。** 相对偏移为 $1.5\times10^{-6}\sim5.5\times10^{-6}$，与原报告所述 CM22-NUM-ZERO-NOT-EIGENVALUE 的 $6\times10^{-6}$ 相对精度相当。
- **完整复核的转述。** 正文写「完整复核……得同号、同量级的偏移，相对 $\le7\times10^{-6}$」。原报告的根为 $+1.6\times10^{-4}\ldots+1.9\times10^{-3}$，相对 $\le6.8\times10^{-6}$，转述准确。

### 4.4 [B] 与 A-01

- **[B] 的规范参数。** 六组非 3.7 参数的差为 1.2e-6、4.9／5.2e-7、1.1e-6、6.1e-7、4.7e-7、3.0e-6，「$\le3.0\times10^{-6}$」成立。σ=3.7 为 $-2.5$e-5／$+2.4$e-5，即「$2.5\times10^{-5}$」。
- **[B] 的模。** 非 3.7 组的最大相对差为 $3.3\times10^{-5}$（λ=1.5，σ=2），「$\le4\times10^{-5}$」成立。σ=3.7 为 $1.60$e-3／$1.63$e-3，即「$1.6\times10^{-3}$」。
- **[B] 的其它数字。** 递推误差 $\le6.6\times10^{-15}$，与 O1 的差 $8.2\times10^{-16}$，均与正文一致。「系本脚本方法的伪影」采用原报告 O3BR-08 的判断，原报告复测为 $6.7\times10^{-5}$，故「$\le7\times10^{-5}$」属实。
- **A-01。**
  - [Q] 打印值 $1.570793$ 对 $\frac\pi2=1.5707963$，名义差 $3.3\times10^{-6}$；按 6 位小数的舍入，真实差在 $(2.83,3.83]\times10^{-6}$ 内。
  - 因此「八组中 σ=3.7 以外的七组 $\le4\times10^{-6}$，σ=3.7 为 $2.5\times10^{-5}$」成立。
  - 我对本征向量的独立外推（§4.6）也给出 $\theta^{\rm can}\approx1.57075\sim1.57079$，与「$1.570793$＋残差」相差 $\le5\times10^{-6}$。

### 4.5 完整复核数字的转述（原报告 §4.3）

正文 §9、§10 与处置 §1 转述的完整复核数字逐项核对如下，全部准确：
- 五个本征值相对 $\le7\times10^{-6}$；
- 猜想 6.2 复测：σ∈{0.3,0.5,1.6,2.4} 时 $\le3.6\times10^{-7}$，σ=3.7 时 $3.6\times10^{-5}$；
- σ=3.7 的模 $6.7\times10^{-5}$；
- 六类链与 $k_\infty=0.7921$；
- 原样复跑 99 秒；
- [audit_two] 与 $\frac z{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 三位一致。

### 4.6 其它独立核验

- **[W1] Wronski 量。** 见 §3.3(1)。
- **[G] 母函数闭式（处置 §5）。**
  - **推导。** 由 (15) 与引理 7.1(c)，$\mathfrak k^\sigma_m/c_m=\int_0^\lambda L^{(\sigma-1)}_m(2\pi x^2)e^{-\pi x^2}x^{2\sigma-1}dx$。对 $|t|<1$，在 $[0,\lambda]$ 上逐项求和（$|L_m(u)|\le L_m(-u)$ 给出一致收敛）并用 (12)（$\nu+1=\sigma$），得
    $$\sum_mt^m\frac{\mathfrak k^\sigma_m}{c_m}=(1-t)^{-\sigma}\int_0^\lambda e^{-\pi s_tx^2}x^{2\sigma-1}dx=\tfrac12\pi^{-\sigma}(1+t)^{-\sigma}\gamma\bigl(\sigma,\pi\lambda^2s_t\bigr),\qquad s_t=\tfrac{1+t}{1-t},$$
    其中 $\mathrm{Re}\,s_t=\frac{1-|t|^2}{|1-t|^2}>0$。这正是处置 §5 的闭式。
  - **奇点结构。** 写 $\gamma(\sigma,w)=\Gamma(\sigma)w^\sigma\gamma^*(\sigma,w)$，其中 $\gamma^*$ 对 $w$ 为整函数，得
    $$F(t)=\tfrac12\lambda^{2\sigma}\Gamma(\sigma)\,(1-t)^{-\sigma}\,\gamma^*\bigl(\sigma,\pi\lambda^2\tfrac{1+t}{1-t}\bigr).$$
    - 它在 $\mathbb C\setminus[1,\infty)$ 上全纯。
    - $(1+t)^{-\sigma}$ 在 $t=-1$ 的表观奇点可去，$F(-1)=\lambda^{2\sigma}2^{-\sigma}/(2\sigma)$。
    - 在闭单位圆盘上唯一的奇点是 $t=1$：那里 $(1-t)^{-\sigma}$ 的支点与 $w\to\infty$ 的本性奇点叠加。故「其奇点只在 $t=1$」成立；与 Laguerre 多项式的 Perron 型渐近同类，鞍点路线是合理的方法建议。
  - **数值核验。**
    - 取 σ∈{0.3,0.5,1.7,3.7}、λ∈{0.7,1,1.5}，闭式的 Taylor 系数（$m<12$）与 $\mathfrak k_m/c_m$ 的直接求积相对差 $\le2.1\times10^{-12}$。
    - 在 $t\in\{-0.6,0.25,0.2+0.3i\}$ 处，闭式与母函数积分相对差 $\le7.9\times10^{-14}$。
    - 上述整函数改写与闭式一致；$F(-1+\varepsilon)$ 收敛到预言的可去值；$|F|$ 在单位圆的样本点上有界。
- **[Q2] 本征向量的规范相位参数。** 在三个窗口上拟合 $j^{3/4}P_j(\mu)=\rho\cos(\sqrt{\kappa j}-\theta)$，再按窗口内 $j^{-1/2}$ 的平均值线性外推。
  - **外推结果。** $r=0$ 为 $1.570790$、$1.570778$、$1.570751$，$r=1$ 为 $1.570785$、$1.570767$（$\frac\pi2=1.570796$），与作者「$1.570793$＋相位残差」相差 $\le5\times10^{-6}$。
  - **$c_{1/2}$ 与取向。** 外推斜率给出 $c_{1/2}(-39.38)=-11.84$（随 $|\mu|$ 增至 $-23.8$）。UNVER-DISCRETE-WKB-ERROR 记录的实测值为 $-11.60$，同号、同量级。按 $u=\rho\cos\Psi$，$\theta_{\rm fit}=-\Theta-c_{1/2}\langle j^{-1/2}\rangle$；若取向相反，所得 $c_{1/2}$ 将为 $+11.84$，与记录矛盾。这从数值上独立支持 $\theta^{\rm can}\equiv-\Theta\pmod\pi$ 的取向（仍不是证明）。

## 5. 台账、README 与下一项研究提示词

### 5.1 台账 `route-c/route-c-progress.json`

**改动范围。** 结构化比对（`check_ledger.py`）结果如下。
- 改动只在 `history`、`local_research`、`original_goals[2]`（UNVER-C-PROLATE-REALIZATION）与 `tasks[19]`（O3）。
- 其余顶层键与其它任务、目标不变。
- `recommended_next_task` 未改，仍为 "O3"，与本次记录结论相符，无需改动。

**history。** 长度 73→74，前 73 条逐项相同。新条目 `O3_lc_boundary_data_full_review` 与处置一致。全台账的 5 处「待核」都在 history[56–64] 的历史文字中，均为轮前已有。

**O3 任务（`tasks[19]`）。**
- **未变项。** status 仍为 `partially_proved`，title、target_record 不变。
- **追加项。** proof_files、audit_files、evidence_files、audit_disposition_files 均为只追加。
- **resolved_scope。** 以「 ｜ 第二子命题……」追加，旧文本保留为前缀。
- **O3U 子命题条目。** 原有键逐字不变，另补 `full_audit_result`、`incremental_audit_result`，二者与轮前的任务级同名字段逐字相同。
- **新子命题条目（O3-LC-BOUNDARY-DATA，status `reviewed`）。** 逐项核对：
  - `scope`：「η=0 有限谱线类」的设定准确；实际链为 THM-COND 条件式；σ≠½ 为「提议选择」；猜想 6.2 标 NUM；「两种相位规范的等同未证」；数值界「σ=3.7 以外的七组 ≤4×10⁻⁶」。均与正文一致，只有「按该记录约定」的出处问题见 O3BI-01。
  - `remaining_gap`：写明「P≠∅ 的延拓选择本地未给出」「这是描述，不是被证明的必要条件」「由引理 D4，满足 (M1) 即足够」，并列出 η>0、σ≠½ 刻画、猜想 6.2、Prüfer 关系等未证项，量词准确。
  - `full_audit_result`：与处置一致。
  - `z1_followups`：新增两条，与正文 §10 一致（出处问题同 O3BI-01）。
  - `full_scope_coverage.decision`：「actual chains only conditional」「no proved choice for P nonempty (missing inputs described as M1-M4; Lemma D4 gives sufficiency of M1)」准确，但缺 σ≠½ 的限定（O3BI-05）。
  - `next_action`：与处置 §5 一致。
- **错配。** 任务级 `incremental_audit_result` 仍是 O3U 的结果，而任务级 `full_audit_result` 已换成本子命题的结果（O3BI-06）。

**原目标（`original_goals[2]`）。** proof_files、audit_files 只追加。`local_resolution_note` 的量词如下：
- 「实际 (P,σ) 只得条件式，P≠∅ 无被证明的选择」准确；
- 缺 σ≠½ 的限定（O3BI-05）；
- 对 O2、O3U 旧结论的括注作了压缩，但不改其含义。

**local_research。**
- `current_subclaim`、`next_task_reason` 与处置一致。
- `incremental_review: "pending"` 是待回填项（O3BI-06）。
- `round_started_by_schedule` 换为 `round_started_by`（信息 O3BI-11）。

### 5.2 两个 README

- **结构。** `README.md` 与 `route-c/proofs/README.md` 都在首行前置「当前 O3（续）」条目并空一行；旧文本完整保留为后缀，经程序判定 `endswith(old)` 为真；新条目各含 1 处「待核」。
- **根 README 的内容。** 与正文一致：η=0 类的设定；Levinson 渐近与 $w_*$；U(2)／U(1)²；「渐近数据不选延拓」与不用 Friedrichs；定理 E；命题 F 的 σ≠½ 为未刻画的提议选择；实际链只得条件式；P≠∅ 未给出选择，所缺输入「描述为」(M1)–(M4)；猜想 6.2 为 NUM。
- **`route-c/proofs/README.md`。** 新条目与正文一致，但「命题 F（P=∅ 一切 σ>0 的明确选择 $T_{sa}(\sigma)$）」缺 σ≠½ 限定（O3BI-05）。

### 5.3 下一项研究提示词（处置 §5）

**长期约束。**
- 处置 §5 代码框的最后一段与上一轮（O3U 处置 §5）的最后一段经字符串比较完全相同。该段包含：完成一个子命题及独立复核后停止，实质修改后做增量复核；不开展 O4 或 Z1；只存仓库根目录 Library，本地保存，暂不提交；不改正式语料，不运行 session_open.py，不分配 rev，不提交、不推送、不创建 PR；剩余计划完成并复核后再统一入库、推送；每用户回合至多三位代理，每位一次任务，使用专属只读副本；结束时直接在聊天发送下一项研究提示词。
- 首段保留了「遵守 Library/route-c-prompts.md 和 route-c/HANDOFF.md，正式基线保持 audit_twenty_seven，沿用现有 Library 并保留历史」与「已审成果不重证」。
- 用户的长期约束全部忠实保留。

**删去的一句。** 上一轮的「O3 中凡依赖实际 $a_n$ 渐近的结论只能是条件式，须显式列出输入」本次记录未保留。它不在 `records/local-materials.md` 的共同执行规则中，也不属于用户长期约束清单，见可选 O3BI-08(d)。

**对本次记录成果的转述。** 量词准确：
- η=0 类；定理 C 的渐近与 $w_*$；命题 D1；定理 D2；命题 D3 与引理 D4；定理 E；
- 命题 F：「σ≠½ 时它是未刻画的提议选择」；
- 推论 8.1：THM-COND；
- §8.2：「描述为 (M1)–(M4)；引理 D4 给出 (M1) 的充分性」；
- 猜想 6.2：NUM，不承重，「两种相位规范的等同未证」，并保持 partially_proved。

唯一的出处问题是「按该记录 u=ρcosΨ 的约定」（O3BI-01）。

**候选的数学表述。**
- 优先候选 (e) 要求：至少 σ=½ 的纯正弦；最好一切 σ 的 $(2\sigma+1)\pi/4$ 与模；显式边界条件 $\lim\mathfrak W_n(u,\psi^{\rm can}_\theta)=0$；严格说明与 Prüfer 读数的关系。这些都与正文猜想 6.2、命题 D3(d)、定理 D2 的记号一致。
- 闭式及「奇点只在 $t=1$」经 §4.6 核实成立。
- 措辞上的改进建议（「Levinson 系数」「链分量是否为实」「严格对照」）见可选 O3BI-08。

### 5.4 「待核」与其它未完成标记

- **「待核」。** 在四个目标文件中恰为 6 处：
  - 正文第 3 行（状态行）与第 421 行（§11 末段）；
  - 处置第 3 行（状态行）与第 54 行（§4）；
  - 两个 README 新条目各 1 处。
  - 位置与作者校验文件的 `pending_markers_left: 6` 都正确。
- **其它标记。** 正文与处置文件中没有 TODO、TBD、FIXME、待补、待定、待填、`pending` 等其它未完成标记。
- **台账。** 台账新增了一个英文的未完成标记 `local_research.incremental_review: "pending"`，并有一个过时字段（任务级 `incremental_audit_result`）。二者不在申报的 6 处之内，见 O3BI-06。

## 6. 逐条发现

### O3BI-01（MINOR）A-CHAIN-BOUNDARY-PHASE 相关转述的两处出处／引文精度

**位置：**
- 正文：§0 第 7 条（第 29 行）、猜想 6.2（第 267 行）、注 6.1(c)（第 263 行）。
- 台账：O3-LC-BOUNDARY-DATA 的 `scope`（「按该记录约定」）与 `z1_followups` 第 4 条。
- 处置：O3BR-04 行（处置第 34 行）与 §5 提示词（处置第 81 行）。

**问题：**
(a) 多处写「按该记录 $u=\rho\cos\Psi$ 的约定，对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$」。但 A-CHAIN-BOUNDARY-PHASE 的原文（name、hyp、concl、note、⚠️ 2026-09-14）都没有写出 $u=\rho\cos\Psi$。这一约定出自 A-PR-ARCHIMEDEAN 的命题 3（concl：「exact 3-point inversion $\rho\cos\Psi=u_m$, $\rho\sin\Psi=(u_m\cos\theta_m-u_{m+1})/\sin\theta_m$」）。A-CHAIN-BOUNDARY-PHASE 经 hyp（A-PR-ARCHIMEDEAN-WKB 推论 4.1 的 $\Psi_M$ 形状）与 dep 继承它。

(b) 注 6.1(c) 把该记录的 note 引作「CM22 延拓的极限圆边界型在链相位中的表达」，漏了原文的「Prüfer」（「expressed in the chain's Prufer phase」）；§1.2（第 49 行）则正确地引作「在链的 Prüfer 相位中的表达」。修订后的下一句「定理 E(iii) 以图卡相位或任一渐近相位（……而非 Prüfer 相位）给出该边界型表达的严格形式」，恰恰要求引文保留「Prüfer」才能自洽。

**理由：**
- 本项目对正式记录的转述要求「准确承载」；约定决定 $\frac\pi2$ 与 $0$ 之别、$\theta^{\rm can}$ 与 $\pm\Theta$ 之别。
- 对应关系本身正确：§3.5 中链的规范与指标逐项一致；§4.6 中 $c_{1/2}$ 的符号检验支持其取向。
- 不影响任何结论，属引用精度问题。

**建议修正：**
- (a) 改为「按 A-PR-ARCHIMEDEAN 命题 3 的 Prüfer 约定 $\rho\cos\Psi=u_m$（该记录的 $\Psi_M$ 即此相位），对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$」，正文、台账、处置与 §5 提示词同步。
- (b) 注 6.1(c) 的引文改为「……在链的 Prüfer 相位中的表达」。

### O3BI-02（MINOR）§9 [Q] 行「残差同号」放置歧义

**位置：** §9 表 [Q] 行（第 396 行）「外推的 Wronski 比 $\le3.1\times10^{-5}$（残差同号且随 $|\mu|$ 增大，按 $d\theta/d\mu\approx\ldots$ 折合 $\Delta\mu\approx\ldots$）」。

**问题：** 括注紧跟在「外推的 Wronski 比」之后，按字面读是在说 Wronski 比同号。但输出中的五个外推 Wronski 比为 $-1.12$e-6、$+9.31$e-6、$-3.03$e-5、$+4.06$e-6、$-1.77$e-5，符号交替。同号且随 $|\mu|$ 单调增大的是相位残差：按 $|\mu|$ 排序为 $-1.79$e-6、$-5.78$e-6、$-1.23$e-5、$-2.22$e-5、$-3.66$e-5。按 $d\theta/d\mu$ 折合 $\Delta\mu$ 也只对相位残差有意义。

**理由：** 这是本次记录处置（O3BR-08）新写的文字。读者对照输出会发现字面陈述不成立。

**建议修正：** 把括注移到「相位差 $\le3.7\times10^{-5}$」之后，并写明「相位残差同号（均为负）且其绝对值随 $|\mu|$ 增大」。

### O3BI-03（MINOR）处置文件对改动范围的描述与差分不完全一致

**位置：** 处置 §3 第一项（处置第 43–47 行）；O3BR-04 行（处置第 34 行）；O3BR-06 行（处置第 36 行）；A-01 行（处置第 39 行）。

**问题：**
(a) §3 写「引理 3.2……推论 3.5、8.1 与定义 3.1、5.3 的陈述和证明都没有改动。新增的只有两处」。实际差分还有以下改动：
- 推论 8.1(b) 的陈述措辞改动（O3BR-06）；
- 定理 C(a) 证明补两处出处（$\mathcal K_j$ 的定义；$V_\infty$ 与行列式）；
- 定理 D2(iv) 证明补出处；
- §8.2 末句由「且任何选择都只能通过引理 D4 或定理 D2(ii) 的形式进入」改为「按定理 D2(ii)，任何选择最终都表现为一个 $\mathsf U\in U(2)$」，O3BR-06 行也未列出这一替换。

它们都不改变数学内容，正文 §11 带「数学内容」限定的说法是准确的；但处置 §3 的字面表述过宽。

(b) O3BR-04 行称「§0 第 7 条、猜想 6.2 与 §9 [Q] 行改为：『数值一致；两种相位规范的等同本文件未证；按该记录 $u=\rho\cos\Psi$ 的约定，对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$』」。§9 [Q] 行（第 396 行）实际只写「与 A-CHAIN-BOUNDARY-PHASE 的偶链读数数值一致，规范等同未证」，没有对应关系一句。

(c) A-01 行的第三项「§10 对完整复核复测的转述未限定 σ 范围」所指的文字不在冻结稿中：冻结稿全文没有「完整复核」字样，冻结稿 §10 只有「八组参数的数值支持（差 $\le3\times10^{-6}$）」。它描述的是处置过程中的中间稿，未作说明。

**理由：** 处置记录要能逐条对照冻结稿与差分复查；以往编号的增量复核对同类「改动摘要措辞」也按 MINOR 处理。

**建议修正：**
- (a) 改为「……的陈述和证明的数学内容都没有改动；文字改动限于出处补注（定理 C(a)、C(b) 第 3 步与 D2(iv) 的证明）、推论 8.1(b) 与 §8.2 末段的措辞（O3BR-06）；新增的数学性文字只有两处……」，并在 O3BR-06 行补列 §8.2 末句的替换。
- (b) 要么在 [Q] 行补写对应关系，要么把处置表的描述改为「[Q] 行改为『数值一致，规范等同未证』」。
- (c) 注明该项针对处置中间稿，或删去。

### O3BI-04（MINOR）正文 §10「建议下一项研究任务」未与处置 §5 同步

**位置：** 正文 §10 第 415 行。

**问题：** 该行仍为冻结稿的「继续 O3：候选 (b′)……、(d)……，或 (M1) 的半局部截断向量；提示词见处置文件 §5」。处置 §5 的提示词、根 README、台账的 `next_action` 与 `local_research.next_task_reason` 都把「(e) 证明猜想 6.2」定为优先候选，(M1)、(b′)、(d) 为备选；而 §10 的列表里根本没有 (e)。

**理由：** 正文自己指向处置 §5，读者会看到不一致的优先级。这一不一致是处置时改了推荐而未同步正文造成的。

**建议修正：** 改为「继续 O3：优先候选 (e) 规范边界参数（在 $\mathcal P=\varnothing$ 的阿基米德 σ 链上证明猜想 6.2，至少 $\sigma=\frac12$ 的纯正弦）；备选 (M1) 的半局部截断向量、(b′)、(d)；提示词见处置文件 §5」。

### O3BI-05（MINOR）三处导航／台账文字缺「σ≠½ 时为未刻画的提议选择」的限定

**位置：**
- `route-c/proofs/README.md` 新条目「命题 F（P=∅ 一切 σ>0 的明确选择 $T_{sa}(\sigma)$）」；
- 台账 `tasks[O3].full_scope_coverage.decision`「an explicit self-adjoint choice T_sa(sigma) for P=empty and every sigma>0」；
- 台账 `original_goals[UNVER-C-PROLATE-REALIZATION].local_resolution_note`「P=∅ 一切 σ>0 的明确选择 T_sa(σ)」。

**问题：** 正文在 §0 第 6 条、命题 F(e)、§10 都明确：对 σ≠½，$T_{sa}(\sigma)$「是一个明确指定、良定义的提议选择，不是一个被刻画的选择」。根 README、台账 `scope` 与处置 §5 的提示词也都带此限定，而上述三处没有。

**理由：** 这是本子命题最重要的量词之一。原报告 §1 特意确认它「在 §0 第 6 条、命题 F(e) 与 §10 都明确标为『提议选择』」；导航与台账应同等准确。

**建议修正：** 三处分别补「（σ≠½ 时为未刻画的提议选择）」或「(a proposed, uncharacterised choice for sigma≠1/2)」。

### O3BI-06（MINOR）台账的待回填项未申报，任务级复核结果错配

**位置：** 台账 `tasks[O3].incremental_audit_result`、`tasks[O3].full_audit_result`、`local_research.incremental_review`；处置文件状态行与 §4；作者校验文件 `pending_markers_left: 6`。

**问题：**
- **错配。** 任务级 `full_audit_result` 已换为 O3-LC-BOUNDARY-DATA 的完整复核结果。任务级 `incremental_audit_result` 仍是 O3U 的「PASS; BLOCKER 0 / MAJOR 0 / MINOR 7 (O3I-01..O3I-07…)…」，O3U 的两项结果已另抄入 `completed_subclaims[0]`。只读任务级字段的人会把二者配对，以为 O3-LC-BOUNDARY-DATA 的增量复核已 PASS 并给出 O3I 编号。
- **未申报的待回填项。** `local_research.incremental_review` 为 `"pending"`，是「待核」之外的又一个待回填标记。处置文件只申报 6 处「待核」，作者校验文件也只计「待核」。

**理由：** 这是回填前的过渡状态，不是数学问题；但当前状态有字段错配，且回填清单不完整，可能导致回填遗漏。

**建议修正：**
- **回填清单。** 回填时一并更新：
  - `local_research.incremental_review`；
  - 任务级 `incremental_audit_result`（换为本增量复核的结果）；
  - `completed_subclaims[1]` 补 `incremental_audit_file` 与 `incremental_audit_result`；
  - `tasks[O3].audit_files` 与 `original_goals[2].audit_files` 补本增量复核文件；
  - `evidence_files` 补最终校验文件；
  - `history` 追加增量复核事件。
- **过渡写法。** 回填前也可把任务级 `incremental_audit_result` 暂写为 "pending (O3-LC-BOUNDARY-DATA); O3U result in completed_subclaims[0]"。
- **申报。** 处置文件 §4 或作者校验文件中列出这些台账待回填项。

### O3BI-07（可选）正文措辞的一致性

**位置与建议：**
- (a) **§0 第 7 条（第 29 行）。** 现写「(λ,σ) 取八组，与 $(2\sigma+1)\pi/4$ 的差 $\le4\times10^{-6}$（……；σ=3.7 为 $2.5\times10^{-5}$）」。整句读来像「八组都 $\le4\times10^{-6}$」。建议与 §10、台账 `scope` 一致，改为「八组中 σ=3.7 以外的七组差 $\le4\times10^{-6}$（[B] 的六组 $\le3.0\times10^{-6}$，[Q] 的输出为 1.570793 对 π/2=1.570796），σ=3.7 为 $2.5\times10^{-5}$」。
- (b) **§0 第 4 条（第 23 行）。** 现写「$\langle T_{\max}b^{(r)},b^{(r)}\rangle\in\mathbb R$」。在新的记号说明之下，$b^{(r)}$ 是链空间向量；建议与引理 D4（第 243 行）一致写 $\mathfrak J_{\max}$，或写 $\langle T_{\max}b|_{\ell^2_r},b|_{\ell^2_r}\rangle$。两种写法的值相同，原报告 O3BR-02 未列此处。
- (c) **注 3.3（第 169 行）与 §9 [Z] 行（第 394 行）。** 二者未写出 $N$。脚本中 $N=10^6+8$，即链末端。写出「$N\approx10^6$（链末端）」后，读者可直接复算 §4.2 的预言值。
- (d) **§8.2 末段（第 381 行）。** 「满足 (M1) 的任一向量给出唯一的、与 Γ 交换的延拓」建议补「且定义域含该向量」，以对齐引理 D4 的唯一性限定；同一 U(1)² 族中与 Γ 交换的延拓并不唯一。

### O3BI-08（可选）处置 §5 提示词与动机段的措辞

**位置与建议：**
- (a) **处置第 83 行。** 「求出 $T_{sa}(\sigma)$ 的边界向量 $\mathfrak k^{\sigma,(r)}$ ……在规范相位 $\sqrt{\kappa n}$ 下的 Levinson 系数」：$\mathfrak k^{\sigma,(r)}$ 不是链方程的解，其系数由 (8)（命题 D1）定义为边界值。若走「带差分控制的逐点渐近」路线，二者一致，但这一点正是待证的。建议写「边界值 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(\mathfrak k^{\sigma,(r)})$（(8)）」。
- (b) **处置第 89 行。** (M1) 备选中的「链分量是否为实」应为「链分量是否为实向量乘常数（引理 D4 的前提）」。O1 的 $b$ 的奇链分量为 $-i\kappa^{(1)}$，并非实向量。
- (c) **处置第 63 行。** 「同时它给出 A-CHAIN-BOUNDARY-PHASE 的严格对照」建议补「（两种相位规范的等同另需证明）」，与 O3BR-04 的口径一致。
- (d) **删去的一句。** 可考虑恢复上一轮提示词中的「O3 中凡依赖实际 $a_n$ 渐近的结论只能是条件式，须显式列出输入」，它对备选 (M1)、(b′)、(d) 仍有约束意义。
- (e) **处置第 65 行。** 「其奇点只在 $t=1$」可写明「（在闭单位圆盘上；$t=-1$ 为可去点）」，避免读者因 $(1+t)^{-\sigma}$ 误判。

### O3BI-09（信息）[Q] 的斜率范围

独立估计（§4.3）得五个本征值处 $d\theta/d\mu=0.0296$、$0.0277$、$0.0262$、$0.0250$、$0.0239$，范围 $0.024\sim0.030$，略宽于正文的「$\approx0.025\sim0.029$」。折合的 $\Delta\mu$ 与正文「$+6\times10^{-5}\sim+1.5\times10^{-3}$」一致，符号也一致。无需改动；如愿可改为 $0.024\sim0.030$。

### O3BI-10（信息）「(11)(12)(13) 经 O3U 第 1 步的 (10) 进入」

正文第 44 行沿用了完整复核的措辞。O3U 原文是「O2 (11)(12) 逐字成立」「(10) 代替 O2 (13)」，即 (13) 以 (10) 的形式进入。现写法意思可接受，无需改动；如求精确，可写「(11)(12) 逐字、(13) 由 O3U (10) 代替」。

### O3BI-11（信息）台账的其它观察

- **子命题状态。** 在增量复核之前，O3-LC-BOUNDARY-DATA 子命题已记为 `reviewed`。这与 `status_definitions` 的「完整范围的正面证明及独立复核通过」相符：完整复核已 PASS。
- **编号来源。** `local_research.round_started_by_schedule`（含 O3U 编号的 trigger id 与触发时刻）被替换为 `round_started_by`。来源的文字描述仍在 history[71]「本次记录由 O2 轮结束时按用户要求设置的定时消息启动」；trigger id 只保存在 O3U 处置文件中。若希望台账自足，可把旧字段并入 O3U 子命题条目，与本次记录对 `full_audit_result` 的做法一致。
- **未改动项。** `recommended_next_task` 仍为 "O3"，正确。
- **zip 哈希。** zip 本体的 sha256 无法在工作区核对，见 §0.1。

## 7. 处置后是否需要再做增量复核

**不需要。** 理由如下：
- 本复核未发现 BLOCKER 或 MAJOR。
- 六条 MINOR 与两条可选都是文字、引用出处、量词、措辞与台账同步问题，修正时不涉及任何定理、引理、命题、推论的陈述或证明，也不涉及任何式子与证据输出。

**前提。** 作者按 O3BI-01–O3BI-06 作文字修正（O3BI-07、O3BI-08 自行取舍），并完成以下回填：
- 正文、处置与两个 README 中的 6 处「待核」；
- 台账各待回填项（见 O3BI-06）。

**记录要求。**
- 在处置 §4 逐条记录修正。
- 做一次机械自检，作为最终校验：哈希、相对本快照的最小差分，确认差分只落在所列位置，「待核」与 `pending` 已清零。

**何时需要再复核。** 若修正越出上述范围，尤其是改动任何数学陈述、证明或证据脚本的输出，则应另做增量复核。

## 8. scratch 目录文件清单

目录：`/home/user/work/o3b-review/incremental-scratch/`。全部脚本以 `python3 -I` 在该目录内运行。

| 文件 | 用途 | sha256 |
|---|---|---|
| `route-c-o3-lcbd-check.py` | 现证据脚本的原样副本 | e22117013f6ae4edb6dcf001e22f9f968f19279fdcb66c48139870cb620de427 |
| `rerun-route-c-o3-lcbd-check.out.txt` | 复跑输出（与库内逐字节一致） | 607dd275294ad86743c9d987caae5cb5725e0d3ea32e72eaefa7854c5fd69e42 |
| `rerun-route-c-o3-lcbd-check.err.txt` | 复跑 stderr（空） | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `rerun-time.txt` | 复跑耗时 | f8702bf94e82f042309a0e745618d1124de1cb5b25cbb3e56a31bbb9a846c471 |
| `regen-proof.diff` | 自行重生成的正文对冻结稿差分 | 30c595dc5d1d31399436fb4dc81b965beaa3c44e2cca21149f751479bd83f22f |
| `check_integrity.py`／`.out.txt` | 快照对 401 条轮前清单 | 7f599154c1a8fd9044c255e05a0ca7314502909fe592bd3b19f477dc687edb43／7b455a8787474f467100dd326d7d01eaf63b5fd9cfb504dc7531cd29a645b617 |
| `check_readmes.py`／`.out.txt` | README 前置条目与旧文本后缀 | ece71281142f6eb864d5109fe675273f50e05e979b7853867cd483147ef532da／5f07d1de442ac8c561794c1e121720286b22305fca6b5f47d93f8f183eb82625 |
| `check_ledger.py`／`.out.txt` | 台账结构化比对 | ebe11ad15f2fbeda486c229ed9fdaa63d02a224e5a243379a15867542a392e66／afec7ef20758bad10ecc895e8d2d6792bb4d3cca0bd5c50e7bb6262357d33b6e |
| `ledger-o3-fields.txt` | O3 任务字段新旧对照转储 | 473d3e3512f14c83a99e082bd77d41899c8af78b8bbb5709d9c439853b4e32f8 |
| `check_manifest.py`／`.out.txt` | audit_twenty_seven 解包内部 MANIFEST 核对 | 862c86ed5fa6e4f2cd2f8143011bdb7c442522ce8c7ec2a89c3bef02b2481f16／bbded4ef0298a105289fbd1b367aa290b81a430f6ee443047012437a3ddc458a |
| `extract_records.py`／`.out.txt` | 从 `records/audit_thirty/records.jsonl` 抽取 5 条记录原文 | 4fc4ae68c5a84e288bfdd8e56fa5e8f6bbfb3e4fc728f1a523ec2080fda4dcd4／c7cf5544288702ea16af1b4f2b28ffef5eca86cb9ca95ad8bdd2ab85d6e6012b |
| `check_display_eqs.py`／`.out.txt` | 陈列公式与式号比对 | 见下方补充表 |
| `verify_notation.py`／`.out.txt` | $b^{(r)}$ 记号换算的符号核对 | bd3c6f4838eff56313cd911f3b30466f6ab3e79776037aafa70adfdc902c54c4／cfa53357e0ac602e75f9e0aad9203ada56205f21e54177c9729b6e48301ef4d2 |
| `verify_incremental.py`／`.out.txt`／`.err.txt` | [W1]、[G]、[Z]、[Q] 独立核验 | d35ad584237c01f2c254ca680a275bfb57bac7c9cfdd742f65dd5b4fb8d7685a／c9891ba2bebc5985f0de3ed8b95725f9ae5f3e492bfbb55fd83e7fdddd0edf18／e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `verify_q2_canonical.py`／`.out.txt` | [Q2] 本征向量规范相位参数与 $c_{1/2}$ | ac282df2e7cad46946906cbbf65073e3aa8cdf0b8a597ce043f24ead3efc1c4d／77a1d634dc4034ee03f0132c60e63850edaeec708eef0ced5dda4e38fe8ce9c2 |
| `route-c/reviews/route-c-o3-lcbd-incremental-review.md` | 本报告 | 不能在文件内记录自身哈希；见最终回复 |

`check_display_eqs.py` 与 `.out.txt` 的哈希见文末补充表（该表在两文件写定后生成）。

**补充表（scratch 文件哈希）**

| 文件 | sha256 |
|---|---|
| `check_display_eqs.py` | 4cf0f216033427d044cdf454256cf6236593e1833d8b16a5631e56299f2b3a42 |
| `check_display_eqs.out.txt` | f26e40ff4a179f46db65c8a8d4ba3cc358a484a88cf61589b74939778cae00a8 |

上表与 §8 主表中的哈希均在报告定稿前对 scratch 目录逐一复算。scratch 目录之外，工具链为复跑命令另记了一份后台任务日志（非本人创建，见 §0.3）。
