# O3 第二个子命题复核处置：η=0 有限谱线链的极限圆边界数据——Levinson 型渐近、边界辛型与自伴延拓

当前状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 7＋可选 1，均已处置）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 2＋信息 3，均已文字处置，§4）。

## 1. 复核概况

- 被审对象：冻结稿 `route-c/evidence/route-c-o3-lcbd-audited-draft.md`（sha256 2be671b31c7729b1b24df75a6ba661e182664e8c9423d131c9252204b911bd75，416 行）；处置后正文 `route-c/proofs/route-c-o3-lc-boundary-data.md`。
- 第 1 位代理的[完整独立对抗复核原报告](o3-lcbd-adversarial-review.md)，sha256 d15d3f0a1a1c71b54e55c8624feea64638cf6d40f8e7ab8c0bcefd4bba4c4a29。工作区为该代理专属的只读副本，内容包括：
  - 冻结稿；
  - Library 快照（与轮前清单 `route-c/evidence/route-c-o3-lcbd-prior-artifacts.json` 的 401 条全部一致）；
  - audit_twenty_seven 全新解包（内部 MANIFEST 2468 条 sha256 全部一致，`records/audit_thirty/records.jsonl` sha256 27860187…9fa5）；
  - git 头与状态。

  报告按字节保存，未作任何改动。
- 结论：PASS；BLOCKER 0／MAJOR 0／MINOR 7（O3BR-01–O3BR-07）＋可选 1（O3BR-08）。
  - **逐步核过的严格结论：** 定义 3.1 与 (K1)–(K5)、引理 3.2、定理 C、引理 3.4、推论 3.5、命题 D1、定理 D2、注 5.2、定义 5.3 与命题 D3、引理 D4、定理 E、引理 7.1–7.3、命题 F、注 7.4、推论 8.1 与 §8.2。符号、常数与相位约定（$(-i)^m$、$i^m$、$U_r$ 的 $(-1)^j$、$w_*=2\sqrt{\kappa k_\infty}$、$C'_\sigma$、$\lambda^{2\sigma}$）都正确。
  - **引用与承重：** 对 O1、O2、O3U 的引用在实质上准确；没有 `NUM`、`CONJ`、`OPEN` 或 `THM-COND` 记录作承重输入；20 条输入记录与 91-SOURCES 的 CLASSIC 行逐字一致。
  - **证据复跑：** 作者证据脚本原样复跑，输出逐字节一致（99 秒）。
  - **独立核验：** 复核人另写五个与作者代码不共享的脚本，覆盖：
    - 两个不用图卡的 $w_*$ 估计量，测了六类链，含作者未测的 $k_\infty=0.7921$；
    - 复 $z$ 处的渐近式；
    - Hankel–Laguerre 恒等式与命题 F(a)(b)，两链 $-\mathfrak W_n\to\lambda^{2\sigma}$；
    - 以 Wronski 边界条件对 $\mu$ 求根，重现 CM22 的五个本征值（相对 $\le7\times10^{-6}$）；
    - 自 $j=1$ 起算复测猜想 6.2：$\sigma\in\{0.3,0.5,1.6,2.4\}$ 时差 $\le3.6\times10^{-7}$，$\sigma=3.7$ 时 $3.6\times10^{-5}$。
  - **认可范围：** 复核人认可报告 §6 所列的已证范围。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

## 2. 逐条处置

| 编号 | 复核意见摘要 | 处置 | 正文位置 |
|---|---|---|---|
| O3BR-01 | [Z] 的衰减律应为 $j^{-1/2}$ 而非 $j^{-1}$；几处截位；[Q] 外推 Wronski 比的上界；脚本 docstring 的运行时间 | 接受。<br>• 注 3.3 与 §9 [Z] 行改为：「按 $j^{-1/2}$ 衰减；以 $n=N$ 处的 Wronski 匹配为基准时，与 $\frac z{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 相符；这是 $z\mathfrak n_j$ 在图卡中非振荡对角部分的尾和量级 $\sum_{k\ge j}\lvert z\rvert k^{-3/2}\asymp\lvert z\rvert j^{-1/2}$」。<br>• [Z] 的范围改为 $4.7\sim8.0\times10^{-3}$、$1.1\sim1.9\times10^{-3}$、$2.2\sim3.7\times10^{-4}$。<br>• [Q] 改为 $\le3.1\times10^{-5}$。<br>• 脚本 docstring 改为「about 100 seconds」。复跑 94 秒，输出与原输出逐字节一致（sha256 607dd275294ad86743c9d987caae5cb5725e0d3ea32e72eaefa7854c5fd69e42）。<br>• 完整复核所审的原脚本另存为 `route-c/evidence/route-c-o3-lcbd-check.frozen.py`（sha256 951f119e33167f7803358227363cb29d81249ecc2185c423899e01c8ad9a7ae2）。现脚本 sha256 e22117013f6ae4edb6dcf001e22f9f968f19279fdcb66c48139870cb620de427，与冻结脚本只差 docstring 第 29 行。<br>• §9 开头注明上述两点 | 注 3.3；§9 开头与 [Z][Q] 行；`route-c/evidence` |
| O3BR-02 | $b^{(r)}$ 与 O1 记号冲突（O1：$b^{(r)}=b\vert_{\ell^2_r}$；本文件：$U_r(b\vert_{\ell^2_r})$） | 接受。<br>• §1.2 的 O1 条与注 6.1(a) 中把 O1 的向量写作 $b\vert_{\ell^2_r}$，并注明「O1 记作 $b^{(r)}$」。<br>• §6 开头（定理 E 前）加记号说明：本文件的 $b^{(r)}:=U_r(b\vert_{\ell^2_r})=((-1)^jb_{2j+r})_j$，与 O1 的 $b^{(r)}$ 相差 $(-1)^j$，定理 E(i) 的公式只在本文件的记号下成立 | §1.2；§6 开头；注 6.1(a) |
| O3BR-03 | 注 6.1(b) 对 CM22-T1.6 重数的转述过宽 | 接受。改为：「来自 $P_\lambda W_{sa}$ 的 prolate 本征函数及其 Fourier 像的正本征值重数为 2；其中偶的 prolate 本征函数 $\psi$ 给出的二维本征空间 $\mathrm{span}\{\psi,\mathcal F\psi\}$ 在偶扇区分裂为 $\psi\pm\mathcal F\psi$，即两条链上各一维；奇的属于奇扇区；与 (iii) 的『每链单重』相容（该记录不断言每个正本征值都属此类）」 | 注 6.1(b) |
| O3BR-04 | $\theta^{\rm can}=\frac\pi2$ 被直接等同于 A-CHAIN-BOUNDARY-PHASE 的 $\Theta\equiv\frac\pi2$ | 接受。<br>• §0 第 7 条与猜想 6.2 改为：「数值一致；两种相位规范的等同本文件未证；按 A-PR-ARCHIMEDEAN 命题 3 的 Prüfer 约定 $\rho\cos\Psi=u_m$，对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$」（约定的出处在增量复核 O3BI-01 后改正，见 §4.1）；§9 [Q] 行改为「数值一致，规范等同未证」。<br>• 猜想 6.2 补：「$\frac\pi2$ 对符号不敏感；一般 $\sigma$ 的值 $(2\sigma+1)\pi/4$ 若与 Prüfer 型读数比较，须变号」。<br>• 注 6.1(c) 改为：「定理 E(iii) 以图卡相位或任一渐近相位（与 $z$ 无关，而非 Prüfer 相位）给出该边界型表达的严格形式……两种相位规范的等同本文件未证」。<br>• §10 的 Z1 一句改为：「定理 E 以图卡／渐近相位（而非 Prüfer 相位）给出该 note 所需边界型表达的严格形式；两种相位规范的等同与『$\frac\pi2$』的值仍未证」。<br>• 进度台账的 `z1_followups` 同步 | §0 第 7 条；注 6.1(c)；猜想 6.2；§9 [Q]；§10；`route-c/route-c-progress.json` |
| O3BR-05 | 对 O2、O3U 的引用位置不精确（四点） | 接受。<br>(1) **O2 步骤。** §1.2 与输入表改为 O2 定理 A 证明第 1–5 步：第 1 步的 (11)(12)(13) 经 O3U 第 1 步的 (10) 进入；第 2–4 步为 (14)(15)(17)；第 5 步含 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$ 与 $M^{(3)}_j$，并见 O3U 定理 A″(ii) 的证明。定理 C(a) 证明补 $\mathcal K_j$ 定义的出处。输入表的 O3U 行补「(i) 证明第 1–4 步（含 (10)、$V_\infty$ 与 $\det V_\infty$）与 (ii) 证明中 $\mathcal K_j$ 的定义」。<br>(2) **Wronski 量的适用点。** 定理 C(b) 第 3 步补一行验证：$\mathfrak W_0(P(z),Q(z))=A_0(P_0Q_1-P_1Q_0)=1$，第 $j\ge1$ 行给出常值性，故对任意 $z$ 成立（O2 原文只在 $z=i$ 写出）。定理 D2(iv) 引用此说明。<br>(3) **行列式出处。** (K3) 的出处改为「$V_\infty$ 见 O3U §5 定理 A″ 的陈述，行列式见其 (i) 证明第 4 步」。<br>(4) **清单条目。** 引言「只经 O1 进入」的列举补 CLASSIC-HermiteOscillator（引理 7.1(f) 经 O1 用到 $\{h_n\}$ 规范正交基与 $c_n>0$）；输入表补一行（不承重，经 O1） | 引言；§1.2；§1.4；定理 C(a)(b) 证明；定理 D2(iv) 证明 |
| O3BR-06 | §8 与 §0 第 8 条的否定性或「严格」措辞过强 | 接受。<br>• 推论 8.1(b) 改为「本文件不给出带渐近意义的边界值」。<br>• §0 第 8 条改为：「本文件只给出标架图卡……本文件对 $\mathcal P\ne\varnothing$ 不给出明确选择；所缺输入可准确描述如下（这是描述，不是被证明的必要条件）」。<br>• §8.2 末段改为：「严格成立的是命题 D3(c)（渐近数据不选延拓）与引理 D4（满足 (M1) 的任一向量给出唯一的、与 $\Gamma$ 交换的延拓，即 (M1) 的充分性）；(M1)–(M4) 是对所缺输入的准确描述，不是被证明的必要条件」。<br>• §8.2 末句「且任何选择都只能通过引理 D4 或定理 D2(ii) 的形式进入」改为「按定理 D2(ii)，任何选择最终都表现为一个 $\mathsf U\in U(2)$」（增量复核 O3BI-03 补列；§8.2 另按 O3BI-07(d) 补「且定义域含该向量」，见 §4.1）。<br>• 台账的 `remaining_gap` 与 `full_scope_coverage` 同步 | §0 第 8 条；推论 8.1(b)；§8.2；`route-c/route-c-progress.json` |
| O3BR-07 | §10 未逐项满足替代路线库 §8 模板 | 接受。<br>• 「障碍类型及证据强度」按严格／条件／数值／猜测分列。<br>• audit_three 补「是否换对象」「已检验到哪步」「下一步」，并在标题补「Levinson 图卡」、关键引理补命题 D3、损失补「图卡只定到 $SO(2)$」（后三项由增量复核 O3BI-03 补列）。<br>• audit_six 补「是否换对象」「已检验到哪步」「下一步」。<br>• audit_two 补「关键引理」「输入」「损失」「是否换对象」「已检验到哪步」。<br>• (M1) 补「损失」「下一步」。<br>• 猜想 6.2 路线补「损失」「是否换对象」「已检验到哪步」 | §10 |
| O3BR-08（可选） | [Q][B] 证据的精度说明 | 接受。<br>• [Q] 行补：残差同号且随 $\lvert\mu\rvert$ 增大；按 $d\theta/d\mu\approx0.025\sim0.029$ 折合 $\Delta\mu\approx+6\times10^{-5}\sim+1.5\times10^{-3}$，与参考本征值本身的精度相当；完整复核以 Wronski 边界条件独立求根，得同号、同量级的偏移，相对 $\le7\times10^{-6}$（增量复核后按 O3BI-02、O3BI-09 改挂在相位残差上，斜率范围改为 $0.024\sim0.030$，见 §4.1）。<br>• [B] 行补：$\sigma=3.7$ 的模偏差 $1.6\times10^{-3}$ 系本脚本方法的伪影；完整复核自 $j=1$ 起算并用 Plücker 组合，同一参数下为 $\le7\times10^{-5}$ | §9 [Q][B] |
| A-01（作者自查） | §0 第 7 条与 §10 写「八组 $\le3\times10^{-6}$」，但 [Q] 组输出为 $1.570793$ 对 $\frac\pi2=1.5707963$，差约 $3.3\times10^{-6}$；§10 未列 $\sigma=3.7$ 的例外；§10 对完整复核复测的转述未限定 $\sigma$ 范围 | 改正。<br>• §0 第 7 条改为 $\le4\times10^{-6}$：[B] 的六组 $\le3.0\times10^{-6}$，[Q] 的输出为 $1.570793$ 对 $\frac\pi2=1.570796$，$\sigma=3.7$ 为 $2.5\times10^{-5}$。<br>• §10 改为「$\sigma=3.7$ 以外的七组差 $\le4\times10^{-6}$，$\sigma=3.7$ 为 $2.5\times10^{-5}$」。<br>• 完整复核的复测写为「$\sigma\in\{0.3,0.5,1.6,2.4\}$ 时 $\le3.6\times10^{-7}$，$\sigma=3.7$ 时 $3.6\times10^{-5}$」（此项针对处置 O3BR-07 时补入 §10 的中间稿文字，冻结稿中没有这句；增量复核 O3BI-03 指出）。<br>• 台账 `scope` 同步 | §0 第 7 条；§10；§11；`route-c/route-c-progress.json` |

## 3. 不改动的部分与理由

- **数学内容不变。** 引理 3.2、3.4、7.1–7.3、D4，定理 C、D2、E，命题 D1、D3、F，推论 3.5、8.1 与定义 3.1、5.3 的陈述和证明的数学内容都没有改动；21 个陈列公式与 16 个式号与冻结稿逐字相同（增量复核核实）。文字改动限于：出处补注（定理 C(a)、C(b) 第 3 步与 D2(iv) 的证明）；推论 8.1(b) 与 §8.2 末段的措辞（O3BR-06，及增量复核后的 O3BI-07(d)）。新增的数学性文字只有两处：
  - 定理 C(b) 第 3 步中「Wronski 量对任意 $z$ 为 1」的一行验证。这是原证明已在使用的事实，只补出处（O3BR-05(2)）。
  - §6 开头的记号说明（O3BR-02）。

  两处都不改变任何结论。
- **[Q][B] 的数值说明。** [Q] 的残差解读（受参考本征值精度所限）与 [B] $\sigma=3.7$ 的方法伪影只在 §9 注明，不改脚本、不重算。这样现输出与冻结脚本的输出逐字节相同，便于对照。
- **调制链是否上有界。** 复核人在其 §6 指出「调制链上 $T_0$ 是否上有界」未被声称。正文命题 D3 只对阿基米德链声称不上有界，「不使用 Friedrichs」只依赖「不下有界」，不改。
- **与 A 路线记录的登记。** 与 A-CHAIN-BOUNDARY-PHASE 等记录的登记线索只在 Library 记录（§10 登记事项、台账 `z1_followups`）；按本次记录约束不改正式语料，留 Z1 处理。

## 4. 最终独立增量复核

第 2 位代理的最终独立增量复核：PASS；BLOCKER 0／MAJOR 0／MINOR 6（O3BI-01–O3BI-06）＋可选 2（O3BI-07、O3BI-08）＋信息 3（O3BI-09–O3BI-11），复核后均已文字处置；复核人判断无需再做增量复核，前提是修正不越出所列范围（其 §7）。[原报告](o3-lcbd-incremental-review.md)按字节保存，sha256 89224f42099130e2b7e8db228fde4e1602793535f2f0824474ead80902dd8d05。工作区为该代理专属的只读快照：处置后的 Library、冻结稿与差分、跟踪元数据的差分与轮前副本、git 头与状态、audit_twenty_seven 全新解包、route-c 交接文件。复核要点：
- 正文对冻结稿的差分共 13 块，都能归到某条处置或状态回填；21 个陈列公式与 16 个式号与冻结稿逐字相同；申报的两处数学新增正确，并与上游原文一致。
- 现脚本复跑 95 秒，输出逐字节一致；[Z] 的 24 个读数与 $\frac z{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 的相对差 $\le1.3\%$；[Q] 的斜率与 $\Delta\mu$ 经独立核算一致。由本征向量拟合的 $c_{1/2}$ 与 UNVER-DISCRETE-WKB-ERROR 的实测值同号、同量级，从数值上支持 $\theta^{\rm can}\equiv-\Theta$ 的取向（不是证明）。
- §5 的母函数闭式与「在闭单位圆盘上奇点只在 $t=1$」经独立推导与数值核验成立；提示词结尾的长期约束段与上一轮逐字相同。
- 复核人如实报告一次越界写入：曾把一份只含 scratch 文件名与 sha256 的清单写到会话临时目录，随即删除。作者核实该文件已不存在，且处置前 Library 与快照逐字节一致。

随后只按 §4.1 作文字处置，并回填状态、链接、摘要、台账与最终机械证据。最终完整性证据为 `route-c/evidence/route-c-o3-lcbd-final-validation.json`，含相对增量复核快照的逐文件最小差分计数与台账回填项的核对；它不冒称额外的数学审查。

### 4.1 增量复核意见的处置

| 编号 | 意见摘要 | 处置 | 位置 |
|---|---|---|---|
| O3BI-01 | $\rho\cos\Psi=u_m$ 约定的出处是 A-PR-ARCHIMEDEAN 命题 3，不是 A-CHAIN-BOUNDARY-PHASE；注 6.1(c) 的引文漏「Prüfer」 | 接受。<br>• 正文 §0 第 7 条与猜想 6.2 改为「按 A-PR-ARCHIMEDEAN 命题 3 的 Prüfer 约定 $\rho\cos\Psi=u_m$（该记录的 $\Psi_M$ 即此相位），对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$」。<br>• 输入表 A-PR-ARCHIMEDEAN 行补此用途（不承重）。<br>• 注 6.1(c) 的引文改为「……在链的 Prüfer 相位中的表达」。<br>• 台账 `scope` 与 `z1_followups`、本文件 O3BR-04 行与 §5 提示词同步 | 正文 §0 第 7 条、§1.4、注 6.1(c)、猜想 6.2；本文件 §2、§5；`route-c/route-c-progress.json` |
| O3BI-02 | §9 [Q] 行「残差同号」挂在外推 Wronski 比之后，而 Wronski 比的符号交替 | 接受。括注移到「相位差 $\le3.7\times10^{-5}$」之后，写明「相位残差同号（均为负），绝对值随 $\lvert\mu\rvert$ 增大」；外推 Wronski 比之后注「符号交替」 | 正文 §9 [Q] |
| O3BI-03 | 本文件对改动范围的描述与差分不完全一致 | 接受。<br>(a) §3 第一项改为「数学内容不变」，并列出文字改动的范围；O3BR-06 行补列 §8.2 末句的替换；O3BR-07 行补列 audit_three 的标题、命题 D3 与 $SO(2)$ 损失。<br>(b) O3BR-04 行改为：[Q] 行只写「数值一致，规范等同未证」。<br>(c) A-01 第三项注明针对处置中间稿 | 本文件 §2、§3 |
| O3BI-04 | 正文 §10「建议下一项研究任务」未与 §5 同步 | 接受。改为优先候选 (e)，备选 (M1)、(b′)、(d)；并补一句：(e) 不改变子问题 (i) 的覆盖，若以结清 (i) 为先，应改攻实际链输入 $(\mathrm S_{\mathcal P,\sigma})$，或不经完整渐近而直接判定实际链亏指数的路线 | 正文 §10 |
| O3BI-05 | 三处导航／台账缺「σ≠½ 时为未刻画的提议选择」的限定 | 接受。`route-c/proofs/README.md` 新条目、台账 `full_scope_coverage.decision` 与原目标的 `local_resolution_note` 补此限定 | `route-c/proofs/README.md`；`route-c/route-c-progress.json` |
| O3BI-06 | 台账任务级 `incremental_audit_result` 仍为 O3U 的结果；`local_research.incremental_review` 为未申报的待回填项 | 接受。回填以下各项：任务级 `incremental_audit_result`；`completed_subclaims` 中本子命题的 `incremental_audit_file` 与 `incremental_audit_result`；任务与原目标的 `audit_files`；`evidence_files`（最终校验文件）；`local_research.incremental_review`；`history` 追加增量复核事件。O3U 的两项复核结果此前已抄入其子命题条目。最终校验文件另核这些回填项 | `route-c/route-c-progress.json`；最终校验 |
| O3BI-07（可选） | 正文措辞：§0 第 7 条的量词；§0 第 4 条宜用 $\mathfrak J_{\max}$；注 3.3 与 [Z] 行写出 $N$；§8.2 补「且定义域含该向量」 | 全部采纳（$N\approx10^6$，链末端） | 正文 §0 第 4、7 条，注 3.3，§8.2，§9 [Z] |
| O3BI-08（可选） | §5 提示词与动机段的措辞 | 全部采纳：<br>(a)「Levinson 系数」改为「边界值 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(\mathfrak k^{\sigma,(r)})$（由 (8) 定义）」；<br>(b) (M1) 改为「链分量是否为实向量乘常数（引理 D4 的前提）」；<br>(c) 动机段补「两种相位规范的等同另需证明」；<br>(d) 恢复「O3 中凡依赖实际 $a_n$ 渐近的结论只能是条件式，须显式列出输入」；<br>(e) 写明「在闭单位圆盘上其奇点只在 $t=1$（$t=-1$ 为可去点）」 | 本文件 §5 |
| O3BI-09（信息） | 独立估计的斜率范围为 $0.024\sim0.030$ | 采纳，正文改为 $0.024\sim0.030$（$\Delta\mu$ 不变） | 正文 §9 [Q] |
| O3BI-10（信息） | 「(11)(12)(13) 经 (10) 进入」可更精确 | 采纳，改为「(11)(12) 逐字成立、(13) 由 O3U 第 1 步的 (10) 代替」 | 正文 §1.2 |
| O3BI-11（信息） | 台账：子命题状态、`round_started_by_schedule` 的保存、`recommended_next_task`、zip 哈希 | 把 O3U 轮的 `round_started_by_schedule` 并入 O3U 子命题条目，使台账自足；其余无需改动 | `route-c/route-c-progress.json` |
| A-02（作者自查） | O3BR-08 处置写入 §9 [Q] 行的绝对值记号用了裸竖线，会破坏 Markdown 表格 | 改为 `\lvert\mu\rvert`；对正文与本文件的全部表格单元另行扫描，没有其它此类情形 | 正文 §9 [Q] |

以上处置都是文字性的，不改任何定理、引理、命题、推论的陈述或证明的数学内容，也不改式子与证据输出；按复核人的判断，无需再做增量复核。

## 5. 下一项研究提示词（O3 第三个子命题）

**为什么继续 O3。** 本次记录之后 O3 仍缺以下几项：
- 指定实现边界参数的显式值（猜想 6.2，`NUM`）；
- $\mathcal P\ne\varnothing$ 的选择（(M1)–(M4)）；
- 无穷谱线 (b′) 与临界情形 (d)。

**为什么优先猜想 6.2。** 它把 $T_{sa}(\sigma)$ 的边界条件写成规范相位下的显式式。这正是 O4 比较截断相位与指定参数时需要的同一规范；同时它给出与 A-CHAIN-BOUNDARY-PHASE 的严格对照（两种相位规范的等同另需证明）。

**可行性。** 母函数 (12) 给出闭式 $\sum_mt^m\mathfrak k^\sigma_m/c_m=\frac12\pi^{-\sigma}(1+t)^{-\sigma}\gamma\bigl(\sigma,\pi\lambda^2\frac{1+t}{1-t}\bigr)$，在闭单位圆盘上其奇点只在 $t=1$（$t=-1$ 为可去点），因此可走鞍点路线。

**与覆盖范围的关系。** (e) 不改变 UNVER-C-PROLATE-REALIZATION 子问题 (i) 的覆盖：本次记录之后，(i) 只对 $\mathcal P=\varnothing$ 无条件结清，对 $\mathcal P\ne\varnothing$ 只有以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件的结论。若以结清 (i) 为先，下一项研究应改以实际链的输入为优先候选；是否调整由用户决定。

可直接发送：

执行提示已移交本地材料；研究问题与证明状态以本稿及所属计划为准。

### 5.1 复核后的用户决定：下一项研究先开展 O4 的阿基米德部分

最终增量复核与收尾完成之后，用户决定下一项研究先开展 O4 的阿基米德部分（$\mathcal P=\varnothing$、$\sigma=\frac12$）。上面的 O3 提示词保留为 O3 的后续候选，不再是下一项研究提示词。依据：
- 阿基米德部分的指定实现与边界数据都已在本地严格给出：O1 的 $T_{sa}$，以及本子命题的定理 C、命题 D1、定理 D2、E。它们不依赖 $(\mathrm S_{\mathcal P,\sigma})$。
- 主计划允许 O2–O4 按已取得的输入推进，不机械等待无关支线；O4 的 `required_inputs`（O1、O3）在阿基米德部分已经具备。
- 这一决定不改变子问题 (i) 的覆盖情况；O2、O3 的断点保留在台账。

台账的 `recommended_next_task` 与 `local_research` 随之更新，导航同步；机械校验见 `route-c/evidence/route-c-o3-lcbd-postdecision-validation.json`。下一项研究提示词（已在聊天中发送）：

执行提示已移交本地材料；研究问题与证明状态以本稿及所属计划为准。

## 6. 本次记录约束

- **启动。** 本次记录由用户在聊天中发送的提示词启动（即 O3 首轮处置 §5 的提示词，2026-10-09T19:28:14Z）。
- **范围。** 正式基线保持 audit_twenty_seven；全部文件只写仓库根目录 Library。未改正式语料，未运行 session_open.py，未分配 rev；未提交、未推送、未创建 PR。
- **代理。** 每用户回合至多三位代理，每位一次任务，使用专属只读副本：第 1 位代理做完整独立对抗复核，第 2 位代理做最终独立增量复核。
