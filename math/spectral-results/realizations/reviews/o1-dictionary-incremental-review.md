# O1 首个子命题（P=∅、σ=1/2 偶扇区字典）交付稿的最终独立增量对抗复核报告

**总结论：PASS。** BLOCKER 0 个；MAJOR 0 个；MINOR 5 个（M-01～M-05，均为引用定位、文字一致性与证据簿记事项，不触及任何定理陈述、证明步骤或结论），另有 2 条信息项（I-01、I-02，属预期的状态回填）。**没有必须修订项**；建议在回填增量复核结果时顺手更正 M-01 的行号（纯文字改动，按复核报告 §4 的规则不需再次增量复核）。交付稿相对冻结稿的全部 11 个差分块恰为处置文件 §2 所列的 N-01、N-02、N-03、N-04、N-05、N-08 与状态行／§2／§5 (F) 行／§7 的回填，没有任何未声明的改动；N-04 新增段与 N-05 新增句的数学经我独立核验成立。O1 标 reviewed（子问题 (ii)）站得住；(i)(iii) 仍未证；正式语料未被改动。

## §1 独立性与对象身份

**重算的 sha256（均在只读快照 `/home/user/work/o1-review/incremental-review/` 内由我自己计算）：**

| 文件 | sha256 | 与任务／处置给定值 |
|---|---|---|
| frozen-draft.md | d7c82febc023c7d21ea559d4e4cb31ea5a57a1821935ab55cd45eb8ed3274d1e | 一致 |
| Library/proofs/route-c-o1-archimedean-sequence-dictionary.md | 7ec8066dafd4f683f846e1c8eba15b1843df293b640c22825e924f50910578fb | 一致 |
| Library/reviews/route-c-o1-dictionary-adversarial-review.md | 7e365418b82a8c20cca756ee74c7aef070478519968ab8947b43e58683919847 | 一致（与 `/home/user/work/o1-review/full-review-report.md` 逐字节相同） |
| Library/reviews/route-c-o1-dictionary-review-disposition.md | ae286c7c66a62f1bc50aa635cbb8909bb01fabc8dcb69240d9939cd4b30251dd | — |
| Library/reviews/route-c-o1-dictionary-route-analysis.md | ad19d14750150f30b0d1b285c3884b1a66f5dfd10dac4e4ebc21aa7604ab01bc | 与处置 §1 所记一致 |
| Library/evidence/route-c-o1-dictionary-audited-draft.md | d7c82feb…3274d1e | 与冻结稿逐字节相同 |
| Library/evidence/route-c-o1-dictionary-check.py | 3931e1ce75aa30d8c03ed3b92fcd46dd7926a8a0d5a0bd68f3c667cb96106133 | 处置后版本 |
| Library/evidence/route-c-o1-dictionary-check.out.txt | 6fdc67cb8f516404ceb15f29c1f2f4e2045a5e50cd2ee28c8067dcd2b077205a | 处置后版本 |
| Library/route-c-progress.json | ee33edccdf34702f141e0b1df314426a16fd6e65032327736661d4847a95234f | — |
| Library/README.md | cb5400376b8ea1e2da2fa94eb89a7b9f344e3b491418991cd40b70a585878b2f | — |
| Library/proofs/README.md | 77fa01d59bcbf651458f4e2a6e24f64a232b06f1a685eb210c43c3571afd8ad9 | — |
| input-corpus/MANIFEST.json | rev=27；90-INDEX.jsonl 重算 27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5，与 MANIFEST 登记值一致 | 一致 |

- Library-manifest.json：369 条，快照 Library 实际 369 个文件，一一对应，sha256 全部一致，无多无缺。
- git-status.txt：3 个 ` M`（README.md、proofs/README.md、route-c-progress.json）与 12 个 `??`，全部在 `Library/` 之下；仓库中除 Library 之外无任何改动。git-diff-metadata.txt 的三段 diff 与我由 prior-metadata.json 解码旧件后的比对一致。
- proof-diff-vs-frozen.txt：我用 `diff -u frozen-draft.md Library/proofs/…dictionary.md` 重算，除两行时间戳头外与所给 159 行逐字节相同；11 个块，24 行替换为 24 行，两稿均 300 行。

**我读了：** 交付稿全文（300 行）；冻结稿经完整差分（未改动行由差分保证与交付稿相同）；处置文件、第 1 位代理的完整复核原报告、主线程的路线分析全文；证据脚本与输出（处置后版本全文，并与第 1 位代理只读工作区 `/home/user/work/o1-review/full-review/Library/evidence/` 中的处置前版本逐行 diff，该工作区的 prior-artifacts.json、prior-metadata.json 与本快照逐字节相同）；preincremental-validation.json、source-map.json、input-excerpts.json（结构与相关字段）；prior-artifacts.json、prior-metadata.json（base64 解码核 sha256）；route-c-progress.json 新旧全文的程序化比对及 O1、原目标、local_research 等对象逐字段；两份 README 的新增前缀；HANDOFF.md；route-c-plan.md 的 O1 行、route-c-prompts.md 的 O1 段、route-c-alternatives.md §7；语料记录 UNVER-C-PROLATE-REALIZATION、S-HERMITE-DEFICIENCY、CM22-T1.6、CM22-L1.3、CM22-L1.1、CCM24-T3.1；sources/cm22-default-mode.txt 第 142–160、178–230、250–277、283–372、400–545 行，cm22-layout-mode.txt 中 Ω 定义处（核 1/i 因子）；sources/ccm24-mainc2m24fine.tex 第 516–522、544–550、598–612 行。

**我没有读：** CM22 的 PDF 本身；Library 中 T1–T11／V1–V3／J1–J3 的证明与复核；语料的其它册子（只按 ID 读上述记录）；第 1 位代理的复核脚本（`/home/user/work/o1-review/reviewer-scratch/`，未打开）。本报告的全部判断独立于第 1 位代理的数值；其报告只用于核对处置是否忠实于意见。

## §2 全部差分的逐项核对表

| 差分块（交付稿行号） | 对应处置编号 | 数学／文字判断 |
|---|---|---|
| H1：第 6 行状态行「证明完成，待完整独立对抗复核」→「完整独立对抗复核 PASS（0／0／8，均已处置，见 §7）；最终独立增量复核待核」 | 状态行回填 | 文字，与处置一致；「待核」正确反映快照时点 |
| H2：§1.2 第 41 行 CM22 式号加前缀 CM22-(1)(3)(4)(17)(18)(19)，说明句改为「CM22 的式号一律写作 CM22-(n)；自编 (1)–(16) 与 (19)–(21)，(17)(18) 空置」；第 44、48 行 tag 改为 CM22-17、CM22-18 | N-02 | 文字。核 CM22 原文：(17) 在 cm22.txt:482–486，(18) 在 494–499，(19) 在 503–508，定义在 479–481，对应无误；(17)(18) 两条显示式的内容未变 |
| H3a：第 88 行定理 C 陈述加「（相对于 ker(T^{(r)}_max∓i) 中一组固定归一化的单位向量）」 | N-08 | 数学正确：(T_0^{(r)})^*=T_max^{(r)}，亏指数 (1,1) 时自伴延拓 ↔ 酉映射 ker(T*−i)→ker(T*+i)，化为 U(1) 相位须先定两侧单位向量；只是澄清，不改陈述内容 |
| H3b：第 95 行推论 D 末句「(17)+(18)」「(17)(18)」加前缀 | N-02 | 文字 |
| H4：§2 第 106 行「已证（待复核）」→「已证（完整独立对抗复核 PASS…）」；第 108 行「若独立复核通过，申请 O1 本地 reviewed」→「完整独立复核认可…O1 本地 reviewed…本地 reviewed 不自动成为正式 THM」 | §2 状态句回填 | 文字；范围句（(i)(iii) 仍 unresolved、正式 audit_twenty_seven 索引不变）保留并加强 |
| H5：§3 输入表「CM22 定义与式」行前缀；CM22-L1.3 行定位改为「证明文本…交错于 184–225 与 267–270」；CM22-T1.6 行改为「512–540（陈述 512–524，(i)(ii) 的证明 525–534，(iii) 的证明 535–540）」 | N-02、N-03 | CM22-T1.6 的三段定位与原文逐行相符（见 §6 第 7 项）；CM22-L1.3 的「267–270」不准确，结论句在 271–275，见 M-01 |
| H6：§4.2 注第 176 行公式改为 ⟨W_λh_{2m},h_{2m'}⟩=i^{m'−m}W_{m',m}，加例 ⟨W_λh_0,h_4⟩=+√(3/2) | N-01 | 数学正确：W_{m',m}=⟨W_λVe_m,Ve_{m'}⟩=i^m·conj(i^{m'})⟨W_λh_{2m},h_{2m'}⟩=i^{m−m'}⟨…⟩，故 ⟨W_λh_{2m},h_{2m'}⟩=i^{m'−m}W_{m',m}；m'=m±2 时 i^{±2}=−1 使 (m,m+2) 元为 +a_ma_{m+1}；m=0,m'=2：+a_0a_1=√(1·½·2·3/2)=√(3/2)，与 CCM24 (explicitjac1) 的 a_0=¼√(1·2·3·4) 相符；我的求积独立复算见 §6 第 3 项 |
| H7a：§4.4(e) 第 205 行加一句（消费的是 S-HERMITE-DEFICIENCY concl (b) 的演绎读法，不是 extension-flow.md §3.2 的数值表；奇扇区闭包由 (c) 的同一论证把 h_{2m} 换成 h_{2m+1} 得到） | N-05 | 数学正确：记录 concl (b) 的文字即「(4,4)＋每链 (0,0) 或 (1,1)＋Hermite 张成闭包＝W_min ⇒ 四链各 (1,1)」（我按 ID 读了记录）；(c) 的论证（Hermite 系数速降、W_λ 在 S 上对称、P_± 保持 S 并与 W_λ 交换）对奇 Hermite 函数逐字成立；该句不改变 (e) 的推理结构 |
| H7b：§4.5 第 0 步第 209 行「(17),(18)」加前缀 | N-02 | 文字 |
| H7c：§4.5 第 1 步第 211 行前缀，并在末尾新增按 L_β 原始定义核 Ω 四个配对为零的一段 | N-02、N-04 | 数学经我逐步核验成立，见下方「N-04 新增段的核验」 |
| H7d：§4.5 第 2 步第 213 行「CM22 式 (6)」「(8)」「(9)」「(10)」加前缀 | N-02 | 文字；核 cm22-layout-mode：CM22-(6) 的 Ω 确含 1/i 因子，与交付稿定义一致；(8)(9)(10) 分别在 cm22.txt:322、323、360 |
| H8：§4.5 第 4 步第 235 行加 θ_r 归一化说明 | N-08 | 同 H3a |
| H9：§4.6 第 250 行末句「(17),(18)」加前缀 | N-02 | 文字 |
| H10：§5 (F) 行加「（m=0,…,M−1）」、数值改写为 594.50→613.53、「M=400 的部分和为 m=0,…,399 之和 613.53」 | N-06 | 与处置后输出一致（613.53172）；我的独立复算 613.531719，见 §6 第 5 项 |
| H11a：§6 表 M2、M5 行 CM22 式号加前缀 | N-02 | 文字 |
| H11b：§7 由「待完整独立对抗复核…」改为复核结果、原报告 sha256、处置范围清单、冻结原件 sha256、「最终独立增量复核：待核，结果回填于此」 | §7 回填 | 文字；所列两个 sha256 经我重算一致；所述处置范围与实际差分一致 |

逐块核对后：没有任何未声明的改动；定理 A、命题 E、定理 B、定理 C、推论 D、命题 F 的陈述内容（N-08 的括注为澄清）、证明步骤的逻辑与全部结论均未改变；§4.5 第 3 步、§4.3、§4.7 完全未动。

**N-04 新增段的核验（§4.5 第 1 步末）。** 设 Ω(ξ,η)=(1/i)(⟨W_maxξ,η⟩−⟨ξ,W_maxη⟩)，内积在第一变量线性。(a) 偶奇配对为零：W_max 与 R 交换（§4.4(b) 已证），故 ξ 偶、η 奇时 W_maxξ 偶、W_maxη 奇，两个内积均为偶函数与奇函数的内积，为零；因此 Ω=Ω^+⊕Ω^-，而 β_-、β̂_- 为奇，L_{β−}(β)=L_{β̂−}(β)=0 自动成立，β∈L_β=∩_±ker L_{β±}∩∩_±ker L_{β̂±}（CM22 原文 cm22.txt:479 的定义，L_{β±}(ξ)=iΩ^±(ξ,β_±)、L_{β̂±}(ξ)=iΩ^±(ξ,β̂_±)，cm22.txt:453–460 的 (11)）只需 Ω(β,β)=Ω(β,β̂)=0，β̂∈L_β 只需 Ω(β̂,β)=Ω(β̂,β̂)=0——四个配对恰如交付稿所列。(b) Ω(β,β)=(1/i)(⟨qβ,β⟩−⟨β,qβ⟩)：⟨qβ,β⟩=∫qβ²dx 为实数，等于其共轭，故为零。(c) Ω(β,β̂)：W_max 与 F 交换（cm22.txt:252–255）给 W_maxβ̂=W_maxFβ=F(W_maxβ)=F(qβ)；F 酉给 ⟨β,F(qβ)⟩=⟨F^{-1}β,qβ⟩；因 β 偶、F²=R，F^{-1}=F³=F∘R，F^{-1}β=Fβ=β̂；故 ⟨β,F(qβ)⟩=⟨β̂,qβ⟩=conj⟨qβ,β̂⟩；qβ=(2πλ)²x²1_I 与 β̂=sin(2πλy)/(πy) 均实值，⟨qβ,β̂⟩ 为实，故 Ω(β,β̂)=(1/i)(z−z̄)=0。我另以求积核 ⟨qβ,β̂⟩=⟨β,F(qβ)⟩（λ=1：−4.0=−4.0；λ=1.3：1.89660788134951 两侧相同，差 2×10^{-31}）。(d) Ω 的 Hermite 性：Ω(η,ξ)=(1/i)conj(⟨ξ,Wη⟩−⟨Wξ,η⟩)=−(1/i)conj(z)=conj((1/i)z)=conj Ω(ξ,η)，故 Ω(β̂,β)=conj Ω(β,β̂)=0。(e) Ω(β̂,β̂)=0：β̂ 实值，W_maxβ̂=F(qβ) 是实偶函数的 Fourier 变换，故实值，⟨Wβ̂,β̂⟩∈ℝ。全部成立；该段作为与 CM22-(17)(18) 判定并列的第二路线，不替代、不削弱原第 1 步。

## §3 元数据与历史保护的核对结果

- prior-artifacts.json 共 357 文件；对照 Library-manifest.json（已核与磁盘一致）：354 个 sha256 原样保留，变化的恰为 README.md、proofs/README.md、route-c-progress.json 三份元数据，无缺失；新增文件 12 个，即本次记录的证明 1、复核／处置／分析 3、证据 8。
- prior-metadata.json：三份 base64 解码后的 sha256 均与其登记值及 prior-artifacts.json 一致。README.md 旧全文（6271 字节）是当前文本（7013 字节）的精确后缀，新增 742 字节前缀仅一段「当前 O1」导航；proofs/README.md 旧全文（7996 字节）是当前文本（8645 字节）的精确后缀，新增 649 字节同类前缀。两段前缀的内容（偶扇区字典、闭包为 W_min 偶部、Dom(T_0)∔span{b,Γb}、(ii) 本地 resolved、(i)(iii) 未解、partially_resolved、audit_twenty_seven 仍 OPEN、下一项研究 O2、增量复核待核）与证明 §2／§8 及处置一致。
- route-c-progress.json：顶层键集合不变；history 旧 67 条为新 68 条的精确前缀，新增 1 条 `O1_archimedean_sequence_dictionary_full_review`，内容与复核结果一致；tasks 列表 21 个对象（T1–T11、V1–V3、J1–J3、O1–O4）中仅 O1 变化，O2–O4 原样（not_started）；Z1 在 `release` 键，原样（not_started）；original_goals 六条中仅 UNVER-C-PROLATE-REALIZATION 变化，其余五条原样；baseline、delivery、current_delivery、storage_policy、status_definitions 等不变；recommended_next_task O1→O2，local_research 改为 formal_baseline audit_twenty_seven、current_task O1、current_subclaim O1-ARCH-SEQUENCE-DICTIONARY、full_review PASS、incremental_review pending、next_task O2、expected_next_formal_release audit_twenty_eight，与处置一致（pending 为本报告之前的正确状态）。
- O1 任务对象：status reviewed；proof_files、audit_files（含路线分析，沿用 J3 的既有做法，该文件自我声明「不算独立审稿」）、evidence_files（8 件，与磁盘新增证据一一对应）、audit_disposition_files；resolved_scope、completed_subclaims[0].scope 与证明 §2／§8 的宣称逐项相符（P=∅、σ=1/2、一切 λ>0；c_00 上矩阵相等；闭包＝W_min 偶部；(1,1)+(1,1)=(2,2)；Dom(T_sa)=Dom(T_0)∔span{b,Γb}；Wronskian 条件；c_00 不是 T_sa 的核；𝒫_m=i^mp_m）；remaining_gap 正确列出 (i)(iii) 未触及与三个可选项；full_scope_coverage.status 写作 `independently_confirmed_for_subproblem_ii`，requirements 五条均在证明中兑现。
- 原目标 UNVER-C-PROLATE-REALIZATION：记录 concl 明写「三个可判定的子问题，全部结清时本缺口结清」；(ii) 本地解决、(i)(iii) 未解，local_resolution 由 unresolved 改 partially_resolved 恰当，并附 resolved_components 与 local_resolution_note；baseline_status 保持 OPEN。`partially_resolved` 是本文件首次出现的取值（见 I-02）。
- 正式语料：input-corpus 为 audit_twenty_seven 全新解包，MANIFEST rev=27、90-INDEX.jsonl 哈希一致；仓库 git-status 只有 Library 下改动，未改正式语料、未运行 session_open、未分配 rev、未提交。

## §4 意见清单

- **M-01（MINOR，引用定位）** §3 输入表 CM22-L1.3 行（N-03 处置）写「证明文本在默认模式抽取中交错于 184–225 与 267–270」。核 cm22-default-mode.txt：267–270 只是被拆散的公式残片（「−f(x)∂x(λ²−x²)∂xφ(x)dx」「−λ」及空行），引理证明的结论句「which shows that W(P_λf)=P_λWf. In particular … ξ∈DomW_min ⇒ P_λξ∈DomW_max and W_maxP_λξ=P_λWξ.」在 271–274，「The claim now follows from the fact that W commutes with F」在 275。建议改为「184–225 与 267–275」。该行号来自第 1 位代理 N-03 的原话，主线程照录；不影响任何论证（证明只消费 f≡1 的情形并另给了直接验证）。
- **M-02（MINOR，文字一致性）** §1.2 已声明「CM22 的式号一律写作 CM22-(n)」，但 §3 输入表 CCM24-ALG-N 行仍写「CM22 式 (1)」。含义无歧义，建议改为 CM22-(1) 以符合「一律」。
- **M-03（MINOR，证据簿记）** evidence/route-c-o1-dictionary-source-map.json 的 `this_round_files` 记录的是冻结时点的哈希：证明 d7c82feb…（冻结稿）、check.py 5d5bd589…、check.out.txt 4a1b7820…；处置后的 check.py（3931e1ce…）与 check.out.txt（6fdc67cb…）哈希目前在 Library 内任何文件中都没有记录，处置后证明的哈希只在 preincremental-validation.json 中出现。处置 §3 链接的 `route-c/evidence/route-c-o1-dictionary-final-validation.json` 在快照中尚不存在（预期在本复核后生成）。建议最终 validation JSON 明确记录三者处置后的 sha256，并注明 source-map 的值为冻结时点值；input-excerpts.json 中 CM22-T1.6 摘录标注「512-534」亦为冻结时点的摘录范围，属历史证据，可不改。
- **M-04（MINOR，格式）** route-c-progress.json 处置后失去了文件末尾换行（旧件有，git diff 显示「\ No newline at end of file」）；两份 README 正常。建议补回，以免后续 diff 噪音。
- **M-05（MINOR，可选措辞）** N-04 新增段中「F 酉且 F^{-1}β=β̂」成立的理由是 β 偶、F²=R（故 F^{-1}=F∘R）；Ω(β̂,β̂)=0 中 F(qβ) 实值的理由是 qβ 实且偶。两处理由在第 2 步与 §1.2 均有依据，建议各加一个括注，使该段自含。不影响正确性。
- **I-01（信息，预期回填）** 交付稿 §7「最终独立增量复核：待核」、处置 §4、local_research.incremental_review=pending、两份 README 前缀「最终增量复核待核」须在本报告之后回填；处置 §1 预告本报告按字节保存为 `route-c/reviews/route-c-o1-dictionary-incremental-review.md` 并在 §4 填 sha256。
- **I-02（信息）** `partially_resolved` 为 original_goals.local_resolution 的新取值，status_definitions 只定义任务 status 的词汇；现有 local_resolution_note 已足以说明，可选地在进度文件中补一行定义。

## §5 状态与覆盖判断

- **O1 reviewed（子问题 (ii)）站得住。** 语料记录 (ii) 的要求是「P=∅、σ=1/2 时，在公共核上把（有限支撑序列上的极小算子）与 CM22-T1.6 的 W_sa 经 CCM24 的酉变换对应起来」。序列模型 ℓ² 经 V 恰是 L²_+（偶扇区），因此偶扇区字典就是 (ii) 的完整对象而非收窄；定理 A（c_00↔D_0 上形式作用逐元相等、相位明确）、命题 E（𝒱Ve_m=p_m，把 C 路线的实多项式基与 CCM24 字典严格接上）、定理 B（公共核闭包＝W_min^+，(2,2)=(1,1)+(1,1)）、定理 C 与推论 D（W_sa^+ 的定义域与 Wronskian 边界条件的序列形式）合起来回答了 (ii) 全部要点；route-c-plan.md O1 行「公共定义域、酉变换、扇区与指定 W_sa 的对应」与 HANDOFF 的 O1 描述均被覆盖。进度文件 `full_scope_coverage.status=independently_confirmed_for_subproblem_ii` 的措辞诚实。
- **范围纪律全部遵守：** 证明只宣称 (ii)，§1、§1.3 末段、§2、§8 三处明写 (i)(iii) 未触及，不给谱底、符号、单性、最低向量或 RH 的结论；定理 A 限于 c_00 的形式作用，定理 B 识别的是极小闭包，定理 C 识别指定延拓，§2 与 §6 明说 T_0≠T_sa，没有把形式作用冒充闭实现的识别；(4,4) 只按 (2,2)_even+(2,2)_odd、(2,2)_even=(1,1)+(1,1) 计数，未赋给任何子扇区；定理 C 后果明写 c_00（及 Dom(T_0) 的任何子空间）不是 T_sa 的核，真正的核是 c_00+span{b^{(0)},b^{(1)}}，没有把公共稠密域当作延拓的核；§2 与两份 README、进度文件均写明「本地 reviewed 不自动成为正式 THM」，正式 audit_twenty_seven 索引不变。
- **仍未证（证明自己已声明，不属 (ii) 验收条件）：** von Neumann 参数 θ_r 的值；κ_m 与 (Wb)_m 的渐近（数值上 |(Wb)_m|m^{3/4} 有界，未证）；Dom(T_0) 的逐项渐近刻画；奇扇区的对应字典；一般有限 P、σ>0 的亏指数（O2、O3）；原截断 E_NWE_N 的强预解行为（O4）。原目标整体 partially_resolved、正式 OPEN 的判断与此一致。

## §6 独立计算记录（简要）

脚本在 `/home/user/work/o1-review/reviewer-scratch-2/`（verify_identity.py、numerics.py、my-diff.txt、progress_old_new.json），mpmath 30 位；Hermite 函数由 mpmath 的 hermite 多项式与归一化常数独立生成，κ_m 由 1200 点 Gauss–Legendre 求积得到（不用递推 (11)），不复用证据脚本或第 1 位代理的任何代码。

1. 身份：上表 11 个 sha256；Library-manifest 369/369 一致；prior-artifacts 357 中 354 原样、3 份元数据变化、0 缺失；三份旧元数据 base64 解码 sha256 一致；两份 README 旧文为精确后缀；history 67 条前缀保持；仅 O1 任务对象与 UNVER-C-PROLATE-REALIZATION 目标变化。
2. 差分：`diff -u` 重算与所给文件除时间戳头外逐字节相同；11 块、24/24 行；逐块归属见 §2。
3. N-01：对 λ=1 与 λ=1.7、m,m'≤3，以求积算 ⟨W_λh_{2m},h_{2m'}⟩（W_λ 对解析 h_n 数值微分）与 i^{m'−m}W_{m',m} 比较，最大偏差 6.3×10^{-30}（λ=1）、2.5×10^{-29}（λ=1.7）；⟨W_λh_0,h_4⟩=1.22474487139=√(3/2)，⟨W_λh_2,h_6⟩=4.74341649025=¼√360，(0,0) 元 5.53318530718=2π−¾（λ=1），(0,1) 元 3×10^{-33}；与 CCM24 (explicitjac1) 的 a_0=¼√24 一致。
4. N-04：⟨qβ,β̂⟩ 与 ⟨β,F(qβ)⟩（F(qβ) 以余弦积分直接算）λ=1 时均为 −4.0，λ=1.3 时均为 1.89660788134951，差 ≤2×10^{-31}；其余步骤为代数推导，见 §2。
5. N-06：λ=1，双精度、求积 κ_m、形式作用 (Wb)_m：S(50)=594.497012、S(100)=603.558547、S(200)=609.378643、S(399)=613.527835、S(400)=613.531719；|(Wb)_399|²=0.003884。处置后输出 613.53172 与我一致；处置前输出 613.52783 恰为 S(399)，证实旧脚本「M=400」实际只加到 m=398（tail 长度 MB−1=399）。恒等式 (Wb)_m=(−i)^m(2πλ)²∫x²h_{2m} 在双精度下残差 7×10^{-12}。
6. N-06 脚本差分：处置前后 check.py 的差别仅为 MB 400→402、tail 范围 range(0,MB−1)→range(0,400)、envelope 末点 398→399 与三行打印标注；输出差别仅为两个 λ 的 M=400 部分和（613.52783→613.53172、13947.103→13947.109；无相位和 3.486e8→3.497e8）与 envelope 末点，(A)–(E)、(G) 及 (F) 的三项残差（7.9×10^{-40}、1.1×10^{-37}、2.1×10^{-36}、0／6.2×10^{-39}）逐行相同。
7. N-03：cm22.txt 512–524 为定理 1.6 陈述（中间夹页眉 514–517），525–534 为 (i)(ii) 的证明，535–540 为 (iii) 的证明，541 起为 (iv)；181–183 为引理 1.3 陈述，184–225 为其证明前半，256–265 为引理 1.1，267–275 为引理 1.3 证明的后半（结论句 271–275）；252–255 为 Fourier 不变性；(6) 含 1/i（layout 模式第 151–153 行）；(11) 在 453–460；L_β 定义在 479；(17)(18)(19) 在 482–508。
8. N-02：交付稿 \tag 集合为 {1,…,16,19,20,21,CM22-17,CM22-18}；正文无不带前缀的 (17)(18) 引用（仅 §1.2 的说明句与输入表的「CM22-(3)(4)(6)–(10)(17)–(19)」集合写法）；自编式号 (1)–(16)、(19)–(21) 的引用均有对应 tag；残留「CM22 式 (1)」一处（M-02）。

除本报告（`/home/user/work/o1-review/incremental-review-report.md`）与任务允许的自用脚本目录 `/home/user/work/o1-review/reviewer-scratch-2/` 外，我没有写入其它任何文件；只读快照 `/home/user/work/o1-review/incremental-review/` 与第 1 位代理的工作区均未被修改。
