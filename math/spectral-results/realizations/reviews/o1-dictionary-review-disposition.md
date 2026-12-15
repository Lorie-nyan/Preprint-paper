# O1：阿基米德序列模型与 W_sa 偶扇区字典的独立复核处置

当前状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 8，均已处置）；最终独立增量复核 PASS（§4）。

## 1. 单一范围与原始身份

仅交付 O1-ARCH-SEQUENCE-DICTIONARY，见[证明](../proofs/o1-archimedean-sequence-dictionary.md)。范围：$\mathcal P=\varnothing$、$\sigma=\tfrac12$、一切 $\lambda>0$ 的偶扇区字典——序列模型 $W=-J^2+\rho^2N+c$（$\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-\tfrac14$）在 $c_{00}$ 上经酉 $Ve_m=i^mh_{2m}$ 恰为 CM22 微分算子的矩阵；$c_{00}$ 的闭包 $T_0$ 是 $W_{\min}$ 的偶部，$T_0^*=T_{\max}$；$\Gamma=(-1)^N$ 分出两条 Fourier 子扇区链（显式 Jacobi 系数 (7)），亏指数 $(1,1)+(1,1)=(2,2)$；指定 $W_{sa}$ 的偶部拉回为 $\mathrm{Dom}(T_{sa})=\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b,\Gamma b\}$，$b=V^*\mathbf 1_I$（显式递推 (11)），边界条件为链上的 Wronskian 极限条件 (10)；CCM24 Hardy–Titchmarsh 字典的相位核清为 $\mathcal P_m=i^mp_m$、$\mathcal VVe_m=p_m$。原 UNVER-C-PROLATE-REALIZATION 的子问题 (i)（一般 $\mathcal P$ 的亏指数）与 (iii)（原截断的强预解行为）不在本次记录范围。

- [冻结完整审稿原件](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/evidence/route-c-o1-dictionary-audited-draft.md)，sha256：d7c82febc023c7d21ea559d4e4cb31ea5a57a1821935ab55cd45eb8ed3274d1e。
- 主线程的[候选路线与范围核查](o1-dictionary-route-analysis.md)，sha256：ad19d14750150f30b0d1b285c3884b1a66f5dfd10dac4e4ebc21aa7604ab01bc；参与推导，不算独立审稿。
- 第 1 位代理的[完整独立对抗复核原报告](o1-dictionary-adversarial-review.md)，sha256：7e365418b82a8c20cca756ee74c7aef070478519968ab8947b43e58683919847；专属只读工作区（冻结稿、Library 副本、audit_twenty_seven 全新解包、CM22 抽取与 CCM24 TeX 源、HANDOFF），未先读候选报告与证据脚本，原字节保存。
- 第 2 位代理的[最终独立增量复核原报告](o1-dictionary-incremental-review.md)，sha256：869c4d6f3a5de577f50a385071595774982a5af2ccbdf370a365e903d50978b0；专属只读快照（处置后的 Library、冻结稿、差分、git 状态、audit_twenty_seven 全新解包、原文抽取与 TeX 源）。本次记录两位代理、各一次任务，未使用第三位。

## 2. 意见及处置

| 编号 | 复核意见 | 处置 |
|---|---|---|
| B／M | BLOCKER 0、MAJOR 0 | 无待修数学项；论证结构与结论不改 |
| N-01 | §4.2 注的相位公式印残 | 改为 $\langle W_\lambda h_{2m},h_{2m'}\rangle=i^{\,m'-m}W_{m',m}$，并写出 $\langle W_\lambda h_0,h_4\rangle=+\sqrt{3/2}$ 的例子 |
| N-02 | CM22 式号与本文件自编式号同号并存 | CM22 的式号一律写作 CM22-(n)，含 §1.2 的两条显示式（tag 改为 CM22-17、CM22-18）、§3 输入表、§4.5、§4.6、§5、§6；本文件自编式号保持 (1)–(16)、(19)–(21)，(17)(18) 空置并在 §1.2 说明，以免改动复核报告所引的式号 |
| N-03 | CM22-T1.6(iii) 的证明在 cm22.txt:535–540；CM22-L1.3 证明文本交错 | 输入表改为 512–540 并分段注明；CM22-L1.3 注明交错于 184–225 与 267–270 |
| N-04 | 可选加固：第 1 步可由 $L_\beta$ 的原始定义直接核 $\Omega(\beta,\beta)=\Omega(\beta,\widehat\beta)=0$ | 采纳：§4.5 第 1 步末补一段，按定义核 $\Omega$ 的四个配对为零（偶奇配对为零、实值、$W_{\max}$ 与 $\mathcal F$ 交换）；原经 CM22-(17)(18) 的判定保留，两条路线并列 |
| N-05 | 说明 S-HERMITE-DEFICIENCY (b) 的消费是记录的演绎读法，奇扇区闭包由同一论证得到 | 采纳：§4.4(e) 加一句 |
| N-06 | 证据 (F) 的 $M=400$ 部分和 613.5278 与复核的 613.5317 第五位不同，系求和范围约定 | 采纳：证据脚本改为对 $m=0,\dots,M-1$ 精确求和（$b_m$ 算到 $m\le402$），重跑后 $M=400$ 得 613.53172，与复核一致；§5 (F) 行注明范围 |
| N-07 | 入库准备：读者层禁用词（T-RELTIME／T-ROUND）须改写；命题 E 的补注须按 L-DIRECT 追加台账行（tex:518–520、555） | 记入 Z1 待办，本次记录不改正式语料；Library 文本不受文字守卫约束 |
| N-08 | $\theta_r$ 依赖亏向量的归一化选择 | 采纳：定理 C 陈述与 §4.5 第 4 步各加「相对于 $\ker(T^{(r)}_{\max}\mp i)$ 中固定归一化的单位向量」 |

相对完整冻结稿，改动限于：标题下状态行、§1.2 的式号前缀与说明句、定理 C 陈述与推论 D 末句的前缀／归一化说明、§2 的状态句、§3 输入表三行的定位、§4.2 注的公式、§4.4(e) 的一句、§4.5 第 0／1／2／4 步的前缀与第 1 步末的加固段、§4.6 末句的前缀、§5 (F) 行、§6 表的前缀、§7。没有改动任何定理的陈述内容、任何证明步骤的逻辑或任何结论。复核报告 §4 明示 N-01～N-05 的文字修改不需增量复核；N-04 为可选加固段（新增一段论证，不替代原论证），按本地规则「实质修改后做增量复核」的保守读法，仍安排一次最终独立增量复核（§4）。

## 3. 历史保护

[初始清单](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/evidence/route-c-o1-dictionary-prior-artifacts.json)357 文件；除 README.md、proofs/README.md、route-c-progress.json 外全部原字节保留。三份旧元数据以 base64 与 sha256 存于[证据](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/evidence/route-c-o1-dictionary-prior-metadata.json)，两份 README 的旧全文为当前文本的精确后缀。旧 67 条 history、T1–T11／V1–V3／J1–J3 的任务对象、其它五个原目标不改；原目标 UNVER-C-PROLATE-REALIZATION 的条目由 unresolved 改为 partially_resolved 并追加本次记录文件；O1 任务对象由 not_started 改为 reviewed（子问题 (ii)），O2–O4、Z1 不改。正式语料、audit_twenty_seven zip、route-c/ 交付档案均未改动。机械证据：[完整复核后](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/evidence/route-c-o1-dictionary-preincremental-validation.json)与[最终](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/evidence/route-c-o1-dictionary-final-validation.json)两份完整性检查（不冒称数学审查）。

## 4. 最终增量复核

第 2 位代理的最终独立增量复核：PASS; BLOCKER 0 / MAJOR 0 / MINOR 5 + 2 info (M-01 citation 267-275, M-02 residual CM22 式 (1), M-03 post-disposition hashes to be recorded in final validation, M-04 trailing newline of progress JSON, M-05 parentheticals in the N-04 paragraph; I-01 pending statuses backfilled, I-02 partially_resolved defined); all disposed textually, no mathematical change。原报告按字节保存（sha256 869c4d6f3a5de577f50a385071595774982a5af2ccbdf370a365e903d50978b0）。随后只回填状态、链接、摘要、进度与最终机械证据，不再改动数学正文；最终完整性证据为 ../evidence/route-c-o1-dictionary-final-validation.json，不冒称额外数学审查。

增量复核的 MINOR 与信息项及处置（均为文字、引用与簿记，不改数学）：

| 编号 | 意见 | 处置 |
|---|---|---|
| M-01 | CM22-L1.3 证明文本的交错行号应为 267–275 | 采纳，输入表改为 184–225 与 267–275 |
| M-02 | §3 输入表残留一处「CM22 式 (1)」 | 采纳，改为 CM22-(1) |
| M-03 | source-map.json 记录的是冻结时点的哈希，处置后的 check.py／.out.txt 与交付稿哈希无记录 | 采纳：最终完整性证据 final-validation.json 记录处置后全部本次记录文件的 sha256；source-map.json 保持冻结时点不改 |
| M-04 | route-c-progress.json 末尾缺换行 | 采纳，写出时补换行 |
| M-05 | N-04 段可加「β 偶、F²=R」「qβ 实偶」括注 | 采纳 |
| I-01 | 各处「待核」待回填 | 已回填（证明标题行与 §7、本文件、两份 README、进度台账） |
| I-02 | local_resolution 的新取值 partially_resolved 宜定义 | 采纳：进度台账 status_definitions 补 partially_resolved 的定义 |

增量复核认可的交付稿 sha256 为 7ec8066dafd4f683f846e1c8eba15b1843df293b640c22825e924f50910578fb；其后的改动只有 M-01、M-02、M-05 三处文字与 I-01 的状态回填，差分由 final-validation.json 以行数记录，没有使用第三位代理。

## 5. 停止边界与下一项研究

原 UNVER-C-PROLATE-REALIZATION 的子问题 (ii) 在 Library 本地解决；(i)(iii) 未解，原目标整体 partially_resolved；正式 audit_twenty_seven 仍 OPEN，等待全计划统一入库。O2–O4、Z1 未执行。仅存 Library，不运行 session_open、不分配 rev、不提交、不推送、不创建 PR。

下一项研究可直接发送的提示词：

执行提示已移交本地材料；研究问题与证明状态以本稿及所属计划为准。
