# O4 首个子命题复核处置：原有限截断 $E_NWE_N$ 的预解行为（阿基米德部分）

当前状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 8＋可选 1，均已文字处置）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 2＋信息 3，均已文字处置，§4）。

## 1. 复核概况

- **被审对象。** 冻结稿 `route-c/evidence/route-c-o4-arch-audited-draft.md`（sha256 92ec14942b5a0901838031cb67b31a81dd0a9f88c8b527be3657b7854c2f7797，286 行）；处置后正文为 `route-c/proofs/route-c-o4-archimedean-finite-sections.md`。
- **复核实例的更替。**
  - 第一位复核实例在专属只读工作区 `/home/user/work/o4-review/full-review/` 上开始复核。容器第一次重启后，它从保存的记录续做；第二次重启后无法恢复。它在草稿区留下两个核对脚本、八个独立核验脚本及其输出，没有写出报告。
  - 随后由一位新的复核实例接手，使用新的专属只读副本 `/home/user/work/o4-review/full-review-2/`，内容与前者相同。前一实例的草稿也以只读方式附在副本中。
  - 新实例逐行审读了这些脚本，在自己的草稿区复跑，输出逐字节一致；采用其结果之处，报告中都注明来源。它另写了一个独立脚本。全部数学核对、判断与报告文字都出自新实例（报告 §0、§7）。
- **原报告。** [完整独立对抗复核原报告](o4-arch-adversarial-review.md)，sha256 0ff0d42cc762b9e14afaef70448cabaad2d97f24844464e95177075e54733a28，按字节保存，未作任何改动。工作区内容包括：
  - 冻结稿；
  - Library 快照，与轮前清单 `route-c/evidence/route-c-o4-arch-prior-artifacts.json` 的 415 条全部一致，只多出本次记录 7 个 O4 文件；
  - audit_twenty_seven 全新解包（内部 MANIFEST 2468 条 sha256 全部一致，zip 的 2469 个成员与解包逐字节相同）与 `NCG-RH-audit_twenty_seven.zip`（sha256 8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e）；
  - `route-c/HANDOFF.md` 的副本、git 头与状态。
- **结论。** PASS；BLOCKER 0／MAJOR 0／MINOR 8（O4R-01–O4R-08）＋可选 1（O4R-09）。
  - **逐步手推核过的严格结论：** 引理 3.1–3.4、定理 A、定理 B (i)–(iv)、推论 B′、命题 C1–C4、引理 6.1、§7、命题 D、推论 D1、D2。关键环节包括：规范换算的方向 $T^{(r),\rm can}_\vartheta=T^{(r)}_{\vartheta+\Theta_\infty}$；两链指标偏差 $|n_r(N)+1-N/2|\le1$；引理 3.3 中速率的来源（显式图卡的 (K5) 余项恰为 $z\mathfrak n_j$）；定理 A 的常数与 $\delta$ 无关；定理 B(ii) 的计数论证；C4(b) 的凸性论证与 C4(c) 的谱平均。
  - **引用与承重：** 对 O1、O2、O3U、O3B 的引用在式号、编号、步骤与量词上实质准确（报告 §3.14 的对照表）。没有 `NUM`、`OPEN`、`THM-COND` 记录或猜想 6.2 进入严格证明；S-FINITESECTION-FLOW 没有被用作反证；不用 Friedrichs 延拓；新末端、选定子列与平均都另列。
  - **证据复跑：** 作者脚本原样复跑，输出逐字节一致（19.4 秒），§9 表的数字全部对得上。
  - **独立核验：** 九个与作者脚本不共享代码的脚本，覆盖：原指标上的直接五对角求解（不分链）；不用图卡的 Weyl 圆拟合与最小二乘规范参数；幂迭代计算算子范数振荡；Möbius 平均值公式下的精确圆平均；60 位精度的极限点对照；$\kappa_m$ 改由 O3B (16) 计算；对约 2000 个 $N$ 扫描定理 B(ii) 的下界，最小值与渐近常数 $2^{1/4}/(w_*|p|)$ 吻合。
  - **认可范围：** 复核人认可报告 §6 所列的已证范围与条件式；同意 O4 由 `not_started` 记为 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

## 2. 逐条处置

| 编号 | 复核意见摘要 | 处置 | 正文位置 |
|---|---|---|---|
| O4R-01 | 命题 C2 括注中的规范形式漏了 $+\frac\pi2$；按印出的式子选长会收敛到别的延拓（indep6 [K3]） | 接受。括注改为「以规范值写为 $\sqrt{\kappa(n_r(k)+1)}+\frac\pi2\to\theta^{sa,\rm can}_r\pmod\pi$，在猜想 6.2 下即 $\sqrt{\kappa(n_r(k)+1)}\to0\pmod\pi$」。主条件、证明与余项不变 | 命题 C2 |
| O4R-02 | (1) 引理 3.4(e) 的 Möbius 矩阵第一行符号错；(2) C4(c) 中 $T^{(0)}_0$ 读作参数为 $0$ 的延拓，原意是极小算子 | 接受。<br>(1) 矩阵改为 $\bigl(\begin{smallmatrix}q_2&-q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$，行列式 $p\times q$。<br>(2) 改为「否则链 0 的极小算子 $\mathfrak J^{(0)}_0\subset T^{(0)}_\vartheta$ 亦然」 | 引理 3.4(e) 证明；命题 C4(c) 证明 |
| O4R-03 | (1) $z\mapsto\beta(P(z))$ 在紧集上有界未写出，影响引理 3.4(b) 的下界、(d) 常数的一致性与 C4(c) 的全纯性；(2) 引理 6.1 应为 Banach 空间 | 接受。<br>• 引理 3.4(b) 的证明补「局部有界与连续」一段：由 O3B 引理 3.2 证明的 $\lvert y_j\rvert\le e^s\lvert y_{j_*}\rvert$（$s\le C(1+\sup_K\lvert z\rvert)$）与 $y_{j_*}$ 为 $z$ 的多项式，得 $\sup_K(\lvert p\rvert+\lvert q\rvert)<\infty$；同一估计给出 $y_j\to y_\infty$ 在 $K$ 上一致收敛，$p$、$q$ 连续；再由 (2) 第二式，$z\mapsto P(z),Q(z)$ 是 $\ell^2$ 值整函数。<br>• (d) 开头注明常数因此对 $z\in K$ 一致。<br>• C4(c) 改为引用这一段，图范数下的全纯性由 $\mathfrak JP=zP$ 得到，$\partial_\mu\beta(P)=\beta(\partial_\mu P)$ 由 $\beta$ 在图范数下连续（O3B 命题 D1(i) 与 Cauchy–Schwarz）。<br>• 引理 6.1 改为「设 $X$ 为 Banach 空间（本文件只用于 Hilbert–Schmidt 类）」。<br>• 另按报告 §3.4 第 1 步，在引理 3.3 证明中补 $\sup_j\lVert V_j^{-1}\rVert<\infty$（$V_j\to V_\infty$ 可逆） | 引理 3.3、3.4(b)(d) 证明；命题 C4(c) 证明；引理 6.1 |
| O4R-04 | 「与相位选取无关」「陈述不变」略强：带速率的陈述只在规范相位或差为 $O(n^{-1/2})$ 的相位下保持速率 | 接受。Q-EQUIVARIANT 与注 4.1 改为：换到规范相位，或任一满足 $\Theta'_n-\Theta_n-c=O(n^{-1/2})$ 的渐近相位时，参数同步平移、带速率的陈述不变；对一般渐近相位（O3B 定义 5.3），陈述以 $o(1)$ 形式成立 | §2 Q 检验；注 4.1 |
| O4R-05 | 命题 C3 末句以猜想 6.2 为条件，但输入表与 §10 的分类没有单列 | 接受。<br>• 输入表猜想 6.2 一行改为「只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式」。<br>• §1.3 与 §10 的「严格／条件」两栏把 C3 关于 $T_{sa}$ 的末句列为条件式。<br>• C3 补无条件等价式：$T_{sa}$ 属于朴素族当且仅当 $\theta^{sa,\rm can}_1-\theta^{sa,\rm can}_0\equiv\frac\pi2\pmod\pi$，且至多属于朴素族与原截断族之一（由 O3B 定理 D2(iii) 的参数唯一性）；原末句保留并标「条件式」 | §1.3；§1.4；命题 C3 及其证明；§10 |
| O4R-06 | 「适用路线至少三种」把只适用于极限点情形的 audit_eight 也算在内 | 接受。§2 表后改为：对阿基米德（极限圆）链，适用的机制是 audit_one（audit_three 为其推论）与 audit_two（余项取自 audit_one）；audit_eight 只在极限点区域适用（命题 D）。并逐条写出适用路线少于三种的原因（audit_four–audit_seven）。§10「本次记录选择继续的路线」同步改写 | §2；§10 |
| O4R-07 | (1) O3U 定理 B′(i) 漏 $\eta$ 条件；(2) $4\lambda\sqrt{\pi M}$ 相位写在 A-PR-ARCHIMEDEAN-WKB（`THM-COND`）中，A-PR-ARCHIMEDEAN（THM）只给 WKB 角；(3) O1 命题 F 只用于数值；(4) 推论 D1 只需弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ | 接受。<br>(1) §1.2 的 O3U 条改为「$C_\pi^2<2\pi\lambda^2$ 且 $c_*\eta<\frac14$（特别地 $\eta=0$）时两链极限圆；$C_\pi^2>2\pi\lambda^2$ 时两链极限点，对 $\eta$ 不作小性要求」，并注明极限点一侧只需弱形式。<br>(2) §1.2、§1.4 与注 5.1 改为「A-CHAIN-BOUNDARY-PHASE 所用的 $4\lambda\sqrt{\pi M}$ 规范」，注明显式相位 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+O(M^{-1/2})$ 写在 A-PR-ARCHIMEDEAN-WKB 推论 4.1（`THM-COND`，以 UNVER-DISCRETE-WKB-ERROR 为条件），A-PR-ARCHIMEDEAN 本身只给 WKB 角，$4\lambda\sqrt{\pi M}$ 是其部分和的主项。输入表把 A-PR-ARCHIMEDEAN-WKB 并入该行；其原文摘录另存于 `route-c/evidence/route-c-o4-arch-input-excerpts-supplement.json`（取自复核所用的同一份全新解包；不承重）。<br>(3) §1.2 与输入表注明 O1 命题 F 只供 §9 [T][K] 的 $\kappa_m$ 计算、不承重。<br>(4) §0 第 6 条、推论 D1 与 §8 的输入 (1) 改为 O3U 推论 8.1(b) 的弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$（$(\mathrm S_{\mathcal P,\sigma})$ 即足够） | §0 第 6 条；§1.2；§1.4；注 5.1；推论 D1；§8 |
| O4R-08 | §9 的证据描述：[A]「不增」字面不成立；[T] 链 1 无单调趋势；[L] 是双精度舍入噪声；「$\lambda=\sqrt2$ 时 $\lvert p\rvert\sim4\times10^4$」与注 5.2「谱测度约 0.999」不在作者输出中 | 接受（只改描述，脚本与输出不变）。<br>• [A] 改为「有界（原截断与朴素截断的逐十倍程最大值变化不超过 $0.012$，一般匹配末端随 $n$ 下降）」；按输出核对，最大变化为 $0.011$。<br>• [T] 的预言改为「子列偏差 $O(N_k^{-1/2})$（推论 B′(ii)）」，实测补「链 1 的读数随取整摆动，不单调」。<br>• [L] 补「处于双精度舍入水平，即截断值从 $n=500$ 起已在数值上收敛」，并引完整复核 60 位精度的 $\lvert g_{500}-g_{1000}\rvert\approx1.6\times10^{-38}$。<br>• §9 引言删去 $\lvert p\rvert\sim4\times10^4$，改为「$\lambda=\sqrt2$ 的试算（不在脚本中）……故未用」，并引复核的粗算 $\lvert p\rvert\approx8.5\times10^4$、$w_*(p\times q)\approx1.44$。<br>• 注 5.2 删去「约 0.999」，改为由 §9 [D] 的 $\theta'$ 读数说明平均谱测度在 $\mu\approx5.49$ 处有极窄的高峰，并引复核测得的峰位 $5.494$、半高全宽 $4.4\times10^{-4}$、$(5,6)$ 内质量 $0.9986$，注明本文件脚本不输出这三个数 | §9 引言与 [A][T][L] 行；注 5.2 |
| O4R-09（可选） | (1) 定理 B(ii) 可写成对一切比较参数一致的下界；(2) [G] 改报相对误差；(3) [T] 打印全部选定的 $N_k$ | (1) 采纳。定理 B(ii) 与 §0 第 3 条 (ii) 改为 $\liminf_NN^{1/4}\inf_\varphi\lVert(R_N(z)-F_z(\varphi))e_0\rVert>0$，「无论怎样选比较参数，阶 $N^{-1/4}$ 都不能改进」；证明改为对任意 $\varphi$ 取 $\vartheta=\varphi+\Theta^{(0)}_\infty$，原论证本已对 $\vartheta$ 一致，只改记号与结尾一句。渐近常数 $2^{1/4}/(w_*\lvert p\rvert)$ 只是复核的数值观察，不写入定理。<br>(2) 部分采纳：[G] 行改为「最大绝对误差」，并注明 $\delta$ 只影响末端的小矩阵元、相对误差的检验见完整复核 §3.3；脚本不改。<br>(3) 不采纳（脚本不改），理由见 §3；[T] 行的描述已按 O4R-08 改正 | 定理 B(ii) 及其证明；§0 第 3 条；§9 [G] |

除上表外，§11 写入复核与处置的摘要，状态行同步更新。已证结论无一削弱，未加入未证断言；陈述层面的改动为：定理 B(ii) 的加强（O4R-09(1)，其证明原已成立）、C2 括注的改正（O4R-01）、C3 新增的无条件等价式（O4R-05）、引理 6.1 的 Banach 假设（O4R-03）与推论 D1 的弱形式假设（O4R-07(4)）（按增量复核 O4I-03 改写本句）。

## 3. 不改动的部分与理由

- **证据脚本与输出不改。** `route-c/evidence/route-c-o4-arch-check.py`（sha256 fe1e6073c6fbedce05513b27c9eadb931cba2bac4875c1a31bb045e310238308）与 `route-c/evidence/route-c-o4-arch-check.out.txt`（sha256 99d694257bc57d04941ed088acec654a9f68f51b316609a10bc13f0ae678ed5d）保持复核时的版本。完整复核原样复跑，输出逐字节一致。O4R-08 与 O4R-09(2)(3) 所涉的都是描述：数值不承重，各条判读本身成立。改脚本就要重新冻结证据，收益很小，所以只改描述。§9 与注 5.2 中引用的完整复核数值都注明出处，按 `NUM` 对待。
- **定理 B(ii) 的渐近常数。** 复核扫描所得的最小值与 $2^{1/4}/(w_*|p|)$ 吻合，这只是数值观察；严格常数需要 $\max_\theta|p\times e(\theta)|$ 与 $|p|$ 的比较，本文件不证，因此不写入定理。
- **路线计数。** O4R-06 只是措辞问题。共同执行规则允许「适用路线较少时说明原因，不凑数」；§2 现已逐条写明 audit_four–audit_seven 不适用的原因，表中的八条路线保留。
- **猜想 6.2 的地位不变。** 推论 B′(ii)、§7 的子列部分与命题 C3 末句仍为条件式，不承重；本次记录不处理猜想 6.2 本身。

## 4. 最终独立增量复核

- **复核人与工作区。** 本用户回合的第三位代理，专属只读副本 `/home/user/work/o4-review/incremental-review/`（处置后的 Library 快照、audit_twenty_seven 全新解包的只读副本与 zip、HANDOFF 副本、git 头与状态），只在 `/home/user/work/o4-review/incremental-scratch/` 写文件。
- **原报告。** [最终独立增量复核原报告](o4-arch-incremental-review.md)，sha256 9716ad994a5a3f1d73e865cdf9b24e06bb044498a9b50f8c06676bbde645dbe3，按字节保存，未作任何改动。
- **结论。** PASS；BLOCKER 0／MAJOR 0／MINOR 6（O4I-01–O4I-06）＋可选 2（O4I-07、O4I-08）＋信息 3（O4I-09–O4I-11）。
  - 差分审计：正文 33 个改动区全部可归到 O4R-01–O4R-09、§11 或状态行，处置 §2 表申报的改动都已落实；9 个陈列公式与 5 个式号逐字未动。
  - 新增论证（引理 3.4(b) 的局部有界、连续与 $\ell^2$ 值整函数；引理 3.4(e) 的新矩阵；C4(c) 在图范数下的全纯性；C3 的无条件等价式；定理 B(ii) 对比较参数取 inf 的加强）都严密。
  - 证据：作者脚本原样复跑，输出逐字节一致；复核人的独立脚本确认 O4R-01 改正后的选长规则，以及 [A] 的逐十倍程变化最大为 $0.011$。
  - 台账只改了允许的部分；两个 README 的旧文本原样保留为后缀；下一项研究提示词与 O3 第二轮处置 §5 的版本相比恰好只有所列的三处改动。
  - 复核人认为不需要再做一次增量复核：六条 MINOR 都是局部的文字、指针与台账字段修正，可在回填未完成标记时一并完成。

### 4.1 增量复核意见的处置

以下均为文字、指针与台账字段的修改，没有改动任何定理陈述或证明，因此按复核人的意见不再做增量复核。

| 编号 | 意见摘要 | 处置 | 位置 |
|---|---|---|---|
| O4I-01（MINOR） | O4R-05 未同步到底：§1.2 O3B 条、Q-INDEP、输入表 O1 行与台账 `conditional_input` 仍漏列命题 C3 | 接受。§1.2 O3B 条改为「只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式」；Q-INDEP 与输入表 O1 行补「命题 C3（关于 $T_{sa}$ 的等价式）」；台账 `conditional_input` 改为同时列出推论 B′(ii)、C3 末句与 §7 的子列部分 | 正文 §1.2、§1.4、§2；台账 |
| O4I-02（MINOR） | 「两链规范参数相等即可使推论 B′(ii) 无条件」不准确：B′(ii) 指定的 $N_k$ 要求两链都为 $\frac\pi2$，仅相等只得推论 B′(i) 的成立部分 | 接受。处置 §5 的改动说明 2 与提示词新增段、正文 §10「建议下一项研究任务」、台账 `next_action` 与 `next_task_reason` 统一改为：两链相等使「$T_{sa}$ 是原截断某个子列的极限」（推论 B′(i) 的成立部分）成为无条件结论；两链都为 $\frac\pi2$（$\sigma=\frac12$）使推论 B′(ii) 也成为无条件结论 | 处置 §5；正文 §10；台账 |
| O4I-03（MINOR） | 「唯一的陈述改动是 O4R-09(1) 的加强」漏列 C2 括注、C3 等价式、引理 6.1 的 Banach 假设、D1 的弱形式假设 | 接受。处置 §2 末段与正文 §11 改为逐项列出这五处陈述改动，并写明已证结论无一削弱、未加入未证断言 | 处置 §2 末段；正文 §11 |
| O4I-04（MINOR） | §10 路线 audit_one 仍写「待完整复核」 | 接受。改为「全部完成，经完整复核（PASS）与最终增量复核（PASS）」 | 正文 §10 |
| O4I-05（MINOR） | §9 [T] 预言 $O(N_k^{-1/2})$ 的出处写成推论 B′(ii)，而 B′(ii) 只给 HS 余项 $O(N_k^{-1/4})$ | 接受。括注改为「矩阵元，由 (5) 第二式与推论 B′(ii) 证明中的 $\varphi_{N_k}-\frac\pi2=O(1/k)$」；按复核的附带说明，被测量写作 $\lvert\langle e_r,R_{N_k}e_r\rangle-m^{(r)}_{sa}\rvert/r^{(r)}$（链 $r$ 的 $f_0$ 即 $e_r$） | 正文 §9 [T] |
| O4I-06（MINOR） | `route-c/proofs/README.md` 新条目把推论 D2 归入「极限点情形」 | 接受。改为「命题 D 与推论 D1（极限点情形）、推论 D2（类 (L) 极限圆区域，定性）；实际 P≠∅ 为 THM-COND」 | `route-c/proofs/README.md` |
| O4I-07（可选） | 「C3 关于 $T_{sa}$ 的末句」指称有字面歧义 | 采纳。C3 中「；在猜想 6.2 下」改为「。在猜想 6.2 下」，「末句」只指条件式一句 | 命题 C3 |
| O4I-08（可选） | 台账对下一项研究提示词的指针未提本次记录更新版 | 采纳。台账 `next_action`、`next_task_reason` 与正文 §10 补「按本次记录处置 §5 作三处最小更新」 | 台账；正文 §10 |
| O4I-09（信息） | 台账 scope 与 §10 audit_eight 仍写 $(\mathrm S)$ 而非 $(\mathrm S^{\rm w})$ | 顺带统一：§10 audit_eight 改为「以 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$ 为条件，$(\mathrm S_{\mathcal P,\sigma})$ 即足够」；台账 scope 与 `conditional_input` 同步 | 正文 §10；台账 |
| O4I-10（信息） | 新增文字中的常数 $c$ 与 Levinson 变量 $y_{j_*}$ 同名；背景行未列向量值全纯函数的基本事实 | 采纳。Q-EQUIVARIANT 与注 4.1 改写为 $\Theta'_n-\Theta_n-c'=O(n^{-1/2})$（$c':=\lim(\Theta'_n-\Theta_n)$）；引理 3.4(b) 注明「Levinson 变量 $y_{j_*}$（引理 3.3 证明的记号，不是 §1.1 的 $y_j(u)$）」；输入表背景行补向量值全纯函数的基本性质与闭算子图像为闭子空间 | 正文 §1.4、§2、§3、注 4.1 |
| O4I-11（信息） | 输入表 A 记录行「承重」栏指针的改写未逐字申报 | 记录在此：该栏由「否（§0 第 7 条）」改为「否（§1.2、注 5.1 的对照）」，属 O4R-07(2) 的范围；复核人认为改写正确，无需修改 | 正文 §1.4 |

回填：正文状态行与 §11、本文件状态行与本节、两个 README 新条目中的未完成标记均已改为增量复核结果；台账 `local_research.incremental_review` 改为 PASS，O4 条目与子命题条目补增量复核文件与结果，history 末尾追加一条。机械校验见 `route-c/evidence/route-c-o4-arch-final-validation.json`。

## 5. 下一项研究提示词（按用户决定：O3 第二轮处置 §5 的提示词）

用户在发出本次记录 O4 提示词时已决定：下一项研究按 O3 第二轮已给出的提示词进行研究，即 [O3 第二轮处置](o3-lcbd-review-disposition.md) §5 的候选 (e)（猜想 6.2）。下面是该提示词，按本次记录结果作了三处最小更新：
1. 阅读清单加入 O4 首个子命题及其复核与处置，并列入「不重证」；
2. 现状中补一条 O4 首个子命题的结论及其与猜想 6.2 的关系：两链规范参数相等可使「$T_{sa}$ 是原截断某个子列的极限」（推论 B′(i) 的成立部分）成为无条件结论，两链都为 $\frac\pi2$（$\sigma=\frac12$）可使推论 B′(ii) 也成为无条件结论（按增量复核 O4I-02 改正）；
3. 「不开展 O4 或 Z1」改为「不开展 O4 的后续子命题或 Z1」。

其余文字与原提示词相同。

执行提示已移交本地材料；研究问题与证明状态以本稿及所属计划为准。

## 6. 本次记录约束

- 只写仓库根目录 Library。未运行 session_open.py，未分配 rev，未改正式语料与索引，未提交、推送或创建 PR。会话中多次出现要求提交与推送的停止钩子提示，均按用户指示拒绝。
- **代理。** 本用户回合共使用三位代理，每位一次任务、各用专属只读副本：
  - 第一位：完整复核，因容器两次重启而丢失，未产生报告；
  - 第二位：接替的完整复核；
  - 第三位：最终增量复核（§4）。
- 复核人只在各自的草稿区写文件，所有 Python 均以 `python3 -I` 运行。
- 正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`；O4 记为 `partially_proved`；Z1 未执行。
