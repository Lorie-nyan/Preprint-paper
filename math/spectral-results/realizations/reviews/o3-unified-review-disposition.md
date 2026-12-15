# O3 首个子命题复核处置：一般有限 P、σ>0 的多谱线调制 prolate 链——统一二阶平均与亏指数二择一

当前状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 14，均已处置）；最终独立增量复核 PASS（§4）。

## 1. 复核概况

- 被审对象：冻结稿 `route-c/evidence/route-c-o3-unified-audited-draft.md`（sha256 3e6fb2b99bb9eda21d8d5a32993201320f1c278b033d07e92085b94be5c327a1），处置后正文 `route-c/proofs/route-c-o3-unified-chain-averaging.md`。
- 第 1 位代理的[完整独立对抗复核原报告](o3-unified-adversarial-review.md)，sha256：9acda4127e1bcdc3dd8e402ca962f3d05b83798715f94bf731596e0a57304548；专属只读工作区（冻结稿、Library 副本、audit_twenty_seven 全新解包（zip sha256 已核，2469 个文件）、route-c 交接文件、git 头与状态）。报告按字节保存，未作任何改动。
- 结论：PASS；BLOCKER 0／MAJOR 0／MINOR 14（O3R-13、O3R-14 为可选增强）。复核人逐步核过引理 3.1′、3.2，引理 4.1，定理 A″ 第 1–6 步与 (ii)、引理 5.1，引理 6.1′–6.3′，(25)(26) 与常数 $c_B$、$\varkappa_V$、$c_*$，定理 B′(i)(ii)，推论 7.1–7.3，推论 8.1 与引理 8.2；逐字核对了所引 A 路线记录与 16 条输入摘录；作者证据脚本复跑逐字节一致；另以四个与作者代码无共享的脚本做独立核验：六线配置（含两对交叉共振、自共振 $\pi/2$ 与带相位的交错线，$\sigma=3,0.1$）的精确周期平均与本人推导的 Kapitza 闭式对照，$k_J\to1-8C_\pi^2/\kappa$、误差 $O(J^{-1/2})$，$\mu$ 六位一致；链方程层面换解、换 $z=2.5$ 的零点回归；双曲侧增长率五位一致，含 $\eta=5$ 的三种无结构扰动；引理 3.2(b) 的 50 位核对（实际为 $1+\mathcal S^{-2}$，正文的 $1+\mathcal S^{-1}_\infty$ 成立而偏保守）。

## 2. 逐条处置

| 编号 | 复核意见摘要 | 处置 | 正文位置 |
|---|---|---|---|
| O3R-01 | 「非共振条件可整体删去」与 O2 §0 第 4 条字面相反 | 接受。改为「定理 B′ 不需要非共振假设：O2 定理 B 的结论 $k_\infty=1$ 在 $\Omega\in\{0,\frac\pi2\}$ 仍成立，只在 $\Omega=\pi$ 处改为 $1-8C_\pi^2/\kappa$，与 O2 命题 7.2 一致」，并说明 O2 的原话指结论 $k_\infty=1$ 在 $\Omega=\pi$ 处失效，二者不矛盾 | §0 第 5 条；推论 7.2(a) |
| O3R-02 | §0 第 2 条把 $O(j^{3/2})$ 部分说成精确离散导数，过强 | 接受。改为「加权离散导数 $s_j(\Pi_j-\Pi_{j+1})$ 加 $O(\sqrt j)$ 修正 $\mathfrak b_j$；$O(j)$ 的二次部分除 $-g_j^2$ 外是精确离散导数」 | §0 第 2 条 |
| O3R-03 | §0 漏掉 (ii) 的量词；§2 末段低估了对 O2 定理 A 的改动 | 接受。§0 第 3 条补 (A6⁻) 与「对每个 $c_2<2c_\varepsilon\sqrt{|k_\infty|}$」；§2 末段改为「(i) 改动第 0、1、4 步，第 2、3、5、6 步逐字沿用、只换常数；(ii) 与引理 5.1 是新增的双曲论证」 | §0 第 3 条；§2 |
| O3R-04 | 引理 8.2 的前提在 §0、§8 被省略 | 接受。两处都写全前提（振幅绝对可和；$a_m-\alpha_m$ 与全部谱线之和的差尾部有界），注明后者即 A-JACOBI-RESONANCE（CONJ）的「$+O(1)$」形式、本身未证；§0 补「在这些前提确立之前，只能说 $(\mathrm S_{\mathcal P,\sigma})$ 对 $|\mathcal P|\ge2$ 可能不成立」 | §0 第 7 条；§8 第 3 项 |
| O3R-05 | 「O2 推论 8.3 以 $\alpha(\sigma)$ 代入后照样成立」是新断言；C-PRIME2 只在 $\mathcal P=\{2\}$ | 接受（复核人已逐项核对该断言成立）。改写为不承重的注 8.3，写明三类例子各自对应的定理条目（交错例由定理 B′(ii)，$\alpha(\sigma)$ 由推论 7.1，指数余弦例 $\Omega\in(0,\pi)$ 由定理 B′(i)、$\eta=0$），并注明「仅 $\mathcal P=\{2\}$、$\sigma\in[\frac14,\frac34]$」 | §8 第 4 项与注 8.3 |
| O3R-06 | 输入表缺项、承重未点名、一处承重判断不准、ref 细节 | 接受。表中补 A-DEFICIENCY-NOT-PREASYMPTOTIC、C-PRIME2 三条、A-TWO-CYCLIC-VECTORS、A-FLOQUET-BLOCK-LENGTH、O2 推论 8.1 与 8.3；承重行补 O2 §6.2 的 (21)(22)、引理 4.5 与命题 7.2(b) 的证明（只承重推论 7.2(b)）；A-JACOBI-RESONANCE 的 ref 补「numerics -1b」，A-FLOQUET-NO-BLOCK 的 ref 补「§7、数值 N5、N6」；§1.2 改为「name 字段（该记录的 note 称之为 concl）」，并说明 concl 字段是频率律的驻相推导与数值；输入摘录 JSON 增补 `records_added_after_full_review` 五条，均不承重 | 引言；§1.2；§1.4；`route-c/evidence/route-c-o3-unified-input-excerpts.json` |
| O3R-07 | 推论 7.3 后的措辞偏松；与 A-FLOQUET-NO-BLOCK「全部发散」表面冲突 | 接受。改为「把 O2 推论 8.1（即 A-DEFICIENCY-NOT-PREASYMPTOTIC 的单频代理链）推广到有限谱线；对 A-DEFICIENCY-NUM 在真链 $n\le10^3$ 的迹象给出代理链层面的对应定理」；加一句说明该记录发散的是 Floquet 方法自己的可观测量 $D(M)=\Phi_C(M)-\Phi_0(M)$（块旋转角累加之差，定义见 A-FLOQUET-BLOCK-LENGTH），不是解的大小 | 推论 7.3 后一段 |
| O3R-08 | 「O3 保持 partially_proved」不准（台账中 O3 原为 not_started） | 接受。改为「O3 由 `not_started` 记为 `partially_proved`，本地子命题经独立复核后记为 `reviewed`」；§10 改为「记为」 | §0「未证断点」；§10 |
| O3R-09 | 记号冲突 | 接受。锥引理中的求和 $s_j\to\mathfrak S_j$；(A4) 的常数 $u\to\mathfrak u$（含定理 A″ 的陈述与证明、§0、§6.4）；第 4 步 $X$ 的特征值 $\mu^\pm_j\to\vartheta^\pm_j$；(9) 与 §6.4 的正常数 $c\to c_1$，(ii) 证明末的常数 $c\to c_3$，指数常数 $C\to\gamma_*$（增量复核 O3I-06 后再改为 $\mathfrak g_*$，避免与 A 路线频率标号 $\gamma$ 重名）；§5 记号段说明 $\lambda^\pm_j$ 沿用 O2、与参数 $\lambda$ 无关 | §0；§5；§6.4 |
| O3R-10 | 证据脚本的运行时间与式号标签过时；§9 [S] 行把 O2 (31) 记成 (32) | 接受。脚本 docstring 改为约 20 秒并同步式号（(20)(21)、O2 (11)(12)、O2 (31)、(7)、(18)），只改打印标签，复跑后输出除这六行标签外逐字不变（数值相同），新输出已存；增量复核 O3I-05 后另存冻结脚本与冻结输出（`route-c/evidence/route-c-o3-unified-check.frozen.py`，sha256 dab50c981099f1b438413bc8647bc86ea7683d694d09741d81043db24ad10a84；`route-c/evidence/route-c-o3-unified-check.frozen.out.txt`，sha256 6635eb8d64f2d106036024eb6ea82db0fceac2f28420bd95c2dd7aba4420024f），六行旧新标签见 §4.1；§9 [S] 行改为「(20)(21) 的 $\mathfrak b_j$ 恒等式（引理 6.1′(e)）」「O2 (31) 的预剪切恒等式」 | §9；`route-c/evidence/route-c-o3-unified-check.py` 与 `.out.txt` |
| O3R-11 | §10 的模板项不全；处置文件 §5 链接在冻结时不存在 | 接受。路线 (b′) 补「损失」「已检验到哪步」「下一步」；路线 (c) 补「输入」「损失」「是否换对象」；本文件 §5 已写出提示词，链接有效 | §10；本文件 §5 |
| O3R-12 | 路线比较中 audit_three、audit_six 的参数损失为空，未说明适用路线不足三条的原因 | 接受。audit_three 填「同 audit_two（与 audit_two 等价）」并写出关键引理（先消去角度方程中由 $\mathrm{Nil}(-\pi_j)$ 产生的 $O(1)$ 强迫项，即精确剪切所做的事）；audit_six 填「需在 audit_two 之上另证 Levinson 型渐近，只在无结构余项可和时直接可用」；新增一段说明机制不同的适用路线不足三条的原因 | §2 |
| O3R-13（可选） | 结论对一切 $\rho>0$、$c\in\mathbb R$ 成立 | 接受。加不承重的注 6.1：取 $\lambda:=\rho/\sqrt{8\pi}$，门槛为 $C_\pi^2\gtrless\rho^2/4$；$c$ 只进入 $\varrho$ 的常数项，且 $cI$ 是有界实平移，不改变亏指数 | 注 6.1 |
| O3R-14（可选） | THM-COND 的本地输入未写明须在 Z1 登记 | 接受。§10 新增「登记事项（Z1）」；进度台账 `z1_followups` 同步记录 | §10；`route-c/route-c-progress.json` |

## 3. 不改动的部分与理由

- 数学内容不变：推论 7.2(a) 的措辞按 O3R-01 改写，引理 3.1′、3.2、4.1、5.1、6.1′–6.3′、8.2，定理 A″、B′ 与其余推论的陈述与证明只做记号改名（O3R-09、O3I-06）；复核未发现数学错误。处置加入的注 6.1、注 8.3、§2「机制不同的适用路线不足三条的原因」一段，以及 §10 的模板项与 Z1 登记事项都不承重。
- 复核人指出引理 3.2(b) 实际为 $1+\mathcal S^{-2}_\infty$；正文的 $1+\mathcal S^{-1}_\infty$ 成立且足够，不改。
- 复核人指出定理 A″(ii) 的指数常数 $\gamma_*$ 偏保守；不影响结论，不改。
- §8 关于 A 路线记录的勘误或登记线索只在 Library 记录；按本次记录约束不改正式语料，留 Z1 处理。

## 4. 最终独立增量复核

第 2 位代理的最终独立增量复核：PASS; BLOCKER 0 / MAJOR 0 / MINOR 7 (O3I-01..O3I-07, of which O3I-06/07 optional) + 3 info, all disposed textually after the review: root README quantifier c_*eta<1/4 and the eta/e/t hypotheses in the next prompt, ledger scope sync for Theorem A'' notation and quantifiers, change-summary wording (Cor 7.2(a) wording, added remarks, steps 2/3), O2 Cor 8.3 citation sites in the input table, frozen evidence script and output archived with hashes and the six relabelled lines listed, gamma_* renamed frak g_*, ref-column completion, minimal diff count added to validation; the reviewer judged no further incremental review necessary; no further mathematical change。[原报告](o3-unified-incremental-review.md)按字节保存，sha256 c8075358d19c2047168e3268c9b6a43b42b19271e66fdb8914b8c21322427ccf；专属只读快照（处置后的 Library、冻结稿与差分、跟踪元数据差分、git 状态、audit_twenty_seven 全新解包、route-c 交接文件）。随后只回填状态、链接、摘要、进度与最终机械证据；最终完整性证据为 ../evidence/route-c-o3-unified-final-validation.json，不冒称额外数学审查。

### 4.1 增量复核意见的处置

| 编号 | 意见摘要 | 处置 | 位置 |
|---|---|---|---|
| O3I-01 | 根 README 新条目漏写 $c_*\eta<\frac14$；§5 提示词用到 $\eta$ 而未交代 $e$、$t$ 的假设 | 接受。根 README 改为「$C_\pi^2<2\pi\lambda^2$ 且 $c_*\eta<1/4$（特别地 $\eta=0$）时两链极限圆」；§5 提示词补「e 为有限频率三角符号列加上确界不超过 η 的无结构列、Σm^{-1/2}\|t_m\|<∞」 | `route-c/README.md`；本文件 §5 |
| O3I-02 | 台账中 O3 的 scope 摘要未同步记号与 (ii) 的量词 | 接受。`resolved_scope` 与 `completed_subclaims[0].scope` 第 (3) 项改为 $\mathfrak u$、$c_1$ 并补 (A6⁻) 与「对每个 $c_2<2c_\varepsilon\sqrt{\lvert k_\infty\rvert}$」；已追加的 history 条目不动 | `route-c/route-c-progress.json` |
| O3I-03 | 改动摘要措辞不准：推论 7.2(a) 的措辞已改；新增内容列举不全；第 2、3 步的描述 | 接受。正文 §11 与本文件 §3 改为「数学内容不变：推论 7.2(a) 的措辞按 O3R-01 改写，其余陈述与证明只做记号改名；新增不承重的注 6.1、注 8.3、§2 的路线说明一段，以及 §10 的模板项与 Z1 登记事项」；正文 §2 改为「第 2 步把 $N_{k_j}$ 换为 $\widehat N_j$，第 3 步逐字沿用，第 5、6 步只换常数」；台账 `full_audit_result` 同步 | 正文 §2、§11；本文件 §3 |
| O3I-04 | 输入表中 O2 推论 8.3 的引用位置注记不全 | 接受。改为「只在 §2（audit_five 行与路线说明）、§8 注 8.3 与 §10 的路线排除中引用」 | 正文 §1.4 |
| O3I-05 | 「除六行标签外逐字不变」无法用交付材料逐字节核验 | 接受。另存冻结脚本 `route-c/evidence/route-c-o3-unified-check.frozen.py`（sha256 dab50c98…0a84）与冻结输出 `route-c/evidence/route-c-o3-unified-check.frozen.out.txt`（sha256 6635eb8d…024f），二者取自完整复核的只读工作区，哈希与完整复核报告 §4.1 一致；冻结输出与现输出的差异恰为下列六行（第 4–7、14、15 行）：旧「(21) Phi(alpha,d) - s_j pi_j = b_j」→ 新「(20)(21) …」；旧「(11) L_{j+1}(I+Nil(-pi_j))L_j^{-1} = I」→ 新「O2 (11) …」；旧「(12) L_{j+1} G_j L_j^{-1} = G_j'」→ 新「O2 (12) …」；旧「(32) pre-shear correction」→ 新「O2 (31) pre-shear correction」；旧「cond(V_inf) = (1+sqrt q)/sqrt(1-q) for mu^2=q, k=1-q」→ 新「(18) cond(V_inf) = (1+sqrt q)/sqrt(1-q), mu^2=q, k=1-q」；旧「cond(V_inf) general closed form (15)」→ 新「(7) cond(V_inf) general closed form」（各行末的判定或误差值不变，空白随标签对齐） | `route-c/evidence` |
| O3I-06（可选） | $\gamma_*$ 与 A 路线频率标号 $\gamma$ 重名 | 接受。改记为 $\mathfrak g_*$（两处） | 正文定理 A″(ii) 的证明 |
| O3I-07（可选） | ref 列口径不一 | 接受。补齐 A-CLOSURE-DEFECT、A-FREQ-IS-GUDERMANN、A-DEFICIENCY-NUM 的数值部分 | 正文 §1.4 |
| I-1（信息） | 校验字段 126 行是 difflib 默认口径，最小差异为 100 行 | 最终校验文件另记最小差异计数（`autojunk=False`）并注明口径 | `route-c/evidence/route-c-o3-unified-final-validation.json` |
| I-2、I-3（信息） | 校验文件不含自身；`local_research` 以 `round_started_by_schedule` 取代已触发的 `next_task_schedule` | 无需改动 | — |

以上处置都是文字性的，不改任何定理、引理、证明或数值；复核人判断无需再做增量复核。

## 5. 下一项研究提示词（O3 第二个子命题）

按主计划与本次记录结论，O3 尚缺自伴延拓的边界数据（O4 需要指定的自伴实现），故下一项研究继续 O3。可直接发送：

执行提示已移交本地材料；研究问题与证明状态以本稿及所属计划为准。

## 6. 本次记录约束

本次记录由 O2 轮结束时按用户要求设置的定时消息启动（send_later，trigger trig_01MrVNxGakoYpRYv2FFDzhYJ，2026-10-09T15:31:57Z 送达）。正式基线保持 audit_twenty_seven；全部文件只写仓库根目录 Library；未改正式语料，未运行 session_open.py，未分配 rev，未提交、未推送、未创建 PR。每用户回合至多三位代理，每位一次任务，使用专属只读副本：第 1 位代理做完整独立对抗复核，第 2 位代理做最终独立增量复核。
