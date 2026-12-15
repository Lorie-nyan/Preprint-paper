# O2 首个子命题复核处置：调制 prolate 链的二阶平均与极限圆判定

当前状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 14，均已处置）；最终独立增量复核 PASS（§4）。

## 1. 复核概况

- 被审对象：冻结稿 `route-c/evidence/route-c-o2-averaging-audited-draft.md`（sha256 79043acffa852bbe593bf368a5efa1257c863a1807942b6a4d47e0067ca53055），处置后正文 `route-c/proofs/route-c-o2-modulated-chain-averaging.md`。
- 第 1 位代理的[完整独立对抗复核原报告](o2-averaging-adversarial-review.md)，sha256：43fb90f883016731c66dc186276c27a4a0a18ea734ae27b81d20b577970e61a0；专属只读工作区（冻结稿、Library 副本、audit_twenty_seven 全新解包、route-c 交接文件）。报告按字节保存，未作任何改动。
- 结论：PASS；BLOCKER 0／MAJOR 0／MINOR 14。复核人逐步核过引理 3.1、§4 演算、定理 A 第 0–6 步、引理 6.1–6.3、(31)(32)、常数 $c_B$、$c_*$、定理 B、引理 7.1、命题 7.2、推论 8.1–8.3；独立数值以转角法测得关键组有效刚度 $k=1.0000$；作者证据脚本复跑逐字节一致。
- 作者自查 SF-01（输入 (S) 的量词顺序与「$m_0$ 可随 $\eta$ 变」矛盾）与 O2R-09(1) 相同，一并处置。

## 2. 逐条处置

| 编号 | 复核意见摘要 | 处置 | 正文位置 |
|---|---|---|---|
| O2R-01 | 「新」标签未经优先权核查 | 接受。五处改为「本地新证」；§0 末加「文献定位」：不主张优先权（与 04-ROUTE-C 口径一致，对外写「据我们所知」），说明定理 A 属离散 Harris–Lutz／Benzaid–Lutz 型方法、双根情形另有文献；复核人提示的文献线索未经直读，不引用、不依赖 | §0 |
| O2R-02 | J1–J3 的使用位置自述不全 | 接受。改为「只在 §8.2 的相容性附注与 §8.3 使用」 | §1.2 |
| O2R-03 | 出处字段与 $C_2$ 承载不精确 | 接受。改为 A-DEFICIENCY-NUM 的 concl（并引原句）；A-SEMILOCAL-HAS-BANDS 改述为禁带的直接测量；$C_2$ 写出两种拟合设计的值 0.650／0.669 与 UNVER-C2-CONSTANT-SPLIT（OPEN）；§2 末段同改 | §1.2、§2 |
| O2R-04 | 未承载 A-JACOBI-RESONANCE note (d) | 接受（作者核实原文：note (d) 登记二次谐波 $B_2=0.188$，其余 $O(n^-0.5)$，字面未列常数项）。§1.2 补承载；§8.2 补两点：其一，note (d) 形状补上常数项与 $\Omega_2$ 处 $O(1)$ 线后蕴含 (S)（无结构 $O(m^{-1/2})$ 尾在 $m\ge(K/\eta)^2$ 上进 $e^{\rm sm}$），不蕴含 (S$_0$)；其二，note (d) 字面形式在 (S) 型前提下与 J2 相容性附注不相容（作者重拟合：无常数 rms 0.1068，有常数 0.0136，常数 0.1059，$B_2=0.1879$），登记为 A 路线记录的勘误线索，留 Z1，本次记录不改语料；§10 的 (S2) 按建议改写 | §1.2、§8.2、§10 |
| O2R-05 | audit_nine「没有微分实现」过强 | 接受。改为「没有已知的微分实现（本文件不证明其不存在）」 | §2 |
| O2R-06（可选） | 均值与表示无关 | 接受。加注 4.2′（窗口平均，$L\asymp\sqrt j$，均值相差 $O(j^{\mu-1/2})$，故 $k_\infty$ 唯一），标明不承重 | §4 |
| O2R-07 | 记号冲突与对应不明 | 接受。小正数 $\delta\to\tau$（含推论 8.2 的 $\delta'\to\tau'$）；定理 A 的刚度扰动 $\rho\to\varrho$；$\Pi$ 的振幅 $K\to\varpi$；引理 6.3 证明中 $E_0,T_0\to e_*,t_*$；引理 6.3(ii) 六个 $t$ 项与三个界逐一写明 | 定理 A、§6、§7、§8.2 |
| O2R-08（可选） | 注 7.3 在 $\Omega=\pi/2$ 处不完整 | 部分接受。作者核对了首项：$\langle\Pi^2\rangle=\frac{2C^2}\kappa(1+(-1)^r\sin2\varphi)$，$q^{\delta\delta}$ 零频均值 $-\frac{2C^2}\kappa(-1)^r\sin2\varphi$，一阶均值 $-\frac{2C^2}\kappa$，和为零。注 7.3 补写此计算与推广路径（定理 A 中把 $\varpi^2/2$ 换成 $\langle\Pi^2_{j+1}\rangle$），但不把推广写成定理；留作 O3 候选 (b) | 注 7.3 |
| O2R-09 | (S) 的量词顺序、实性、§10 措辞 | 接受（同 SF-01）。(S) 改为「存在 $C,\varphi,\Omega$，使对每个 $\eta>0$ 存在 $m_0(\eta)$ 与实序列分解…」；§10 改述为尾部分解；J2 附注的前提同时放宽为「某个分解满足 $\sum e^{\rm sm}_m/m$ 收敛」（复核人指出不必 (S$_0$)） | §8.2、§10 |
| O2R-10（可选） | HEUR 可升为 NUM | 接受。作者独立复现（`route-c/evidence/route-c-o2-averaging-resonant-remainder-check.py`，λ=0.5，C∈{0,1.5}，A=0.5,1,2,3）：漂移 $0.11\sim0.12$、$0.247\sim0.249$、$0.499\sim0.500$、$0.749\sim0.750\approx A/4$；$A=2$ 时 $\sum|u|^2\propto j^{1/2}$。§8.2 原 `HEUR` 句改为 `NUM` 段，说明结构不可省、$c_*\eta$ 的损失真实而常数保守；升为定理需慢相位共振版本的定理 A，不做 | §8.2、§9 [U] |
| O2R-11 | 「数值相容」应量化 | 接受。改为：常数项 0.1059–0.1065 稳定；$C^2/4$ 依设计 0.106–0.112，相对差最大约 6%（作者重拟合：三幂设计 $C=0.6704$，$C^2/4=0.1124$），与 UNVER-C2-CONSTANT-SPLIT 同源；若接受 $\bar e=C^2/4$，数据倾向 $C\approx0.651$ | §8.2 |
| O2R-12 | (I) 措辞与 audit_six 阻断范围 | 接受。速率条件与「等价地」拆开并注明 (I) 不含显式速率常数；§0、§2、§8.3 把阻断范围限定为不含显式速率与常数的定性信息；补「下界可经修改有限多项满足、修改有限项不改变亏指数（引理 7.1、推论 7.1′）」；补显式速率可能排除交错例时改用 §8.2 那类 $O(1)$ 例子（目前只有 NUM） | §0、§2、§8.3 |
| O2R-13 | §9 表的可复现细节 | 接受。[A] 行补相位 $\varphi=0.3$ 与小 $m$ 截断 $m<\lfloor4C^2\rfloor+2$；[S] 行改为实际核验的 $\det G'=k$、$\mathrm{tr}\,G'=0$，并说明 (13) 由第 0 步与 (12) 推出（复核人另行核验）；表头补说明 | §9 |
| O2R-14 | 缺输入表与下一项研究提示词 | 接受。新增 §1.4 输入表（记录、正式状态、ref、所用部分、承重）；§10 补「建议下一项研究任务」一项；下一项研究提示词见本文件 §5 | §1.4、§10、本文件 §5 |

## 3. 不改动的部分与理由

- 定理 A、B、引理 3.1、6.1、6.2、7.1、命题 7.2 与推论 8.1、8.3 的陈述与证明不变，只做记号改名；推论 8.2 的输入 (S) 按 O2R-09 更正了量词与实性，J2 相容性附注的前提放宽，引理 6.3(ii) 逐项写明各界，均不改变结论。复核未发现数学错误。
- O2R-08、O2R-10 提示的推广（$\Omega\notin\pi\mathbb Z$；慢相位共振的无结构余项导致极限点）只以注与 `NUM` 段记录，不写成定理，避免在未复核的范围内扩大结论。
- O2R-04 指出的 A 路线记录勘误线索只在 Library 记录；按本次记录约束不改正式语料，留 Z1 处理。

## 4. 最终独立增量复核

第 2 位代理的最终独立增量复核：PASS; BLOCKER 0 / MAJOR 0 / MINOR 9 (O2I-01..O2I-09) + 2 info, all disposed textually after the review: §10 audit_six/audit_eight-audit_nine scope and wording, quantifiers in navigation and O3 prompt, progress-ledger sync, stored fit-design evidence and §9 [F] sync, summary of non-rename changes, preincremental self-hash note, excerpts and refs, notation collisions and table bars; the reviewer judged no further incremental review necessary; no further mathematical change。[原报告](o2-averaging-incremental-review.md)按字节保存，sha256 38cc335843ef29c7d2c8f91b59f09a9ec7809c2a296172b73998e5b71d86bcd6；专属只读快照（处置后的 Library、冻结稿与差分、git 状态、audit_twenty_seven 全新解包、route-c 交接文件）。随后只回填状态、链接、摘要、进度与最终机械证据；最终完整性证据为 ../evidence/route-c-o2-averaging-final-validation.json，不冒称额外数学审查。

增量复核意见（均为 MINOR，复核人判断只需文字处置、无需再做增量复核）的处置：

| 编号 | 意见摘要 | 处置 |
|---|---|---|
| O2I-01 | §10 audit_eight/audit_nine 仍写「无微分实现」 | 改为「没有已知的微分实现（本文件不证明其不存在）」 |
| O2I-02 | §10 audit_six「严格阻断」未限定范围 | 补「限于不含显式速率与常数的定性渐近信息」，并改为「加入显式速率与常数或 Gram 振荡信息后须重新评估」 |
| O2I-03 | 导航段与 O3 提示词概括定理 B 时丢了量词 | proofs/README 补任意 τ>0、c_*η<1/4 与 η=0 时对一切 λ>0；§5 提示词改为「只要 c_*(C,λ)η<1/4 两链极限圆，η=0 时对一切 λ>0 成立」 |
| O2I-04 | 进度台账 O2 条目未同步 | resolved_scope 改用 τ 并给推论 8.3 加范围限定；remaining_gap 改用 §10 的 (S)／(S2) 措辞；新增 z1_followups 字段（note (d) 勘误线索；(S) 拟登记为 UNVER） |
| O2I-05 | 新增拟合数字未存证、§9 [F] 未同步、因果措辞易误读 | 新增 `route-c/evidence/route-c-o2-averaging-fit-designs.py` 与输出；§9 [F] 改为 0.106∼0.112（含三幂设计）并补无常数 rms；§8.2 改为「数值与此一致；由本附注，note (d) 的字面式在 (S) 型前提下不相容」 |
| O2I-06 | 「数学陈述与证明不变」的汇总不完全准确 | 正文 §11 与本文件 §3 改为列明 (S) 量词更正、J2 前提放宽、引理 6.3(ii) 逐项写明；台账 full_audit_result 同步更正，history 只追加不改 |
| O2I-07 | 预增量校验为自身登记的哈希必然失配 | 保留该历史文件不改；其自身条目视为不适用，最终哈希见 ../evidence/route-c-o2-averaging-final-validation.json |
| O2I-08 | 摘录包缺新引记录、§1.4 ref 简写 | 摘录包补收 UNVER-C2-CONSTANT-SPLIT、A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY（标注为复核后补收、不承重）；§1.4 的 ref 按索引原文补全 |
| O2I-09 | 新增记号碰撞、新旧记号对应、表格裸竖线 | 记录常数加上标 J；$\epsilon\to\upsilon_0$；$r_m\to\varsigma_m$；§9 注明证据输出中 K、rho 即 $\varpi$、$\varrho$；表格单元内的绝对值与范数统一改为 \lvert…\rvert、\lVert…\rVert |
| I-01、I-02 | 回填与转向 O3 的记录 | 已回填；定时执行的安排记入台账 local_research |

## 5. 下一项研究提示词（按用户决定开展 O3）

用户在本次记录中决定：O2 本次记录收尾后，下一项研究先开展 O3，并要求以定时计划自动执行。O2 的断点 (S) 保留在进度台账，O2 保持 `partially_proved`。可直接发送的提示词如下：

执行提示已移交本地材料；研究问题与证明状态以本稿及所属计划为准。

## 6. 本次记录约束

本次记录只写仓库根目录 Library：未运行 session_open.py，未分配 rev，未改正式语料或索引，未提交、未推送、未创建 PR。本次记录使用两位代理（完整复核、增量复核）、各一次任务，均在专属只读副本上工作。O3、O4、Z1 未开始。
