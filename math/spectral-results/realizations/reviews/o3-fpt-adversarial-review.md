# O3-FINITE-P-TRUNCATION-OBSTRUCTION 独立对抗复核报告

## §0 被审对象、哈希、复核方式与操作边界

被审本地子命题：O3-FINITE-P-TRUNCATION-OBSTRUCTION（下称 O3F；Route C 计划 O3 的候选 (G)：把 O3S 定理 A 从 $\mathcal P=\{2\}$ 推广到一切有限 $\mathcal P\ne\varnothing$、$\sigma=\frac12$）。正式基线 audit_twenty_seven 不变。本报告只做复核，不修改被审文件，不开展新研究，不改写证明。

**被审对象。** 冻结稿 `/home/user/work/o3e-review/full-review/proof.md`（551 个换行符，74 842 字节，末行有换行），实测 sha256 `8744a7121792cb014af1a76683efdb0b2c07d181f8f1dd4557604abf7827d9c4`，与要求一致；它与 `library/proofs/route-c-o3-finite-p-truncation-obstruction.md`、`library/evidence/route-c-o3-fpt-audited-draft.md` 逐字节相同（`cmp` 与本人脚本双重核对）。下文「第 N 行」均指冻结稿行号。

**复核方式。**
1. 哈希与输入：冻结稿及两份副本、zip、作者脚本与输出、excerpts JSON；zip 与 `input-corpus/` 逐文件逐字节比对；内部 `history/corpus-audit_thirty/MANIFEST.json`；excerpts 的 27 条记录与 `records/audit_thirty/records.jsonl` 逐键逐值比对；91-SOURCES 的 5 行（特别是 `CLASSIC-BakerLinearForms` 第 203 行）、`sonin-weak-form.md` 第 52–124 行、`route-c/overview.md` 第 384 行与原文逐字比对；§1.2、§1.4 每个输入的状态、ref、转述与「承重」标注；O3S、O3U、O3B、O2、O1 的式号、引理编号、步骤与量词在 `library/proofs/` 中逐处对照，凡写「与 O3S … 逐字相同」处，逐一核对 O3S 的论证是否用到 $\mathcal P=\{2\}$ 的特殊性（§2、§3.15）。
2. 逐条手推全部严格结论：字典 (1)(2)、$\kappa_{\mathcal P}$、$\|E_{\mathcal P}^{\pm1}\|$、计数界、酉性；引理 1.1–1.3、3.1–3.3、(7)、命题 B、C、注 3.4；引理 4.3 (a)–(e)（逐项估计与常数）；定理 A (i)(ii)(iii)；引理 5.1–5.3（含对引理 5.3 的反例尝试）；注 5.4、5.5；推论 D (a)–(f)；命题 7.1；注 6.1、6.2；§8（§3）。
3. 本次记录提示词逐项、主计划 O3 行、替代路线库 §7–§8 模板、`records/local-materials.md` 共同执行规则；Q-CONTROL／Q-INDEP／Q-CIRCULAR／Q-EQUIVARIANT（§3.14）。
4. 证据：作者脚本复制到草稿区以 `python3 -I` 原样复跑并逐字节比对；§9 表、注 4.4、观察 E 的每个数逐项比对；另写与作者脚本不共享代码的独立核验脚本（Gram–Cholesky 路线的半局部系数、$x$ 图像中独立构造的引理 4.3 检验函数、部分矩律、引理 1.3 型间隙与常数、引理 5.3 的数值对抗）（§4）。

**操作边界（已遵守）。** 只在 `/home/user/work/o3e-review/reviewer-scratch/` 写文件；未写 `/home/user/RH`，未写工作区其它任何位置（工作区本身只读）；未做任何 git 操作；未联网；未运行 session_open.py；未分配 rev；未改正式语料。全部 Python 均以 `python3 -I` 运行，脚本放在草稿区，以路径参数读取工作区文件；作者脚本先复制到草稿区 `rerun/` 再运行；`input-corpus/` 中的脚本一律未执行，只作数据读取。后台运行的命令由工具在其自身的任务目录中自动记录 stdout 日志（非本人脚本写入，未涉及工作区与语料）。环境：Python 3.13.16，numpy 2.5.3、mpmath 1.3.0、sympy 1.14.0（无 scipy）。本报告不依赖任何未经直读的文献；复核中用到的经典事实只限于 91-SOURCES 清单条目与背景分析。本任务只有本复核人一位，未派生其它代理。

## §1 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 6／可选 1。**

全部严格结论都已逐步手推核对，结论成立：字典 (1)(2)、$\kappa_{\mathcal P}$、$\|E_{\mathcal P}^{\pm1}\|$、计数界与 $V_{\mathcal P}$ 的酉性；引理 1.1–1.3、3.1–3.3、(5)–(7)、命题 B、C、注 3.4；引理 4.3 (a)–(e)；定理 A (i)(ii)(iii)（含 (ii)(a) 的代数刻画、(ii)(b) 的三类分离与 $|\mathcal P|=1$ 情形、(ii)(c) 的逻辑与严格性例子、(ii)(d) 恰为 (b) 的补、(iii) 的交换陈述）；引理 5.1–5.3；注 5.4、5.5；推论 D (a)–(f)；命题 7.1。关键环节逐一核对过：
- **字典与约定**：$E_{\mathcal P}g(x)=\sum_{n\in\mathbb N_{\mathcal P}}g(nx)$ 由膨胀公式与 $\ell_{\mathcal P}=\sum n^{-1/2}n^{is}$ 推出，$E_{\mathcal P}^{-1}=\prod_p(1-D_p)$，$\theta_{\mathsf V}=\prod_p\theta_p$、$\theta_pg=g-p^{-1}g(\cdot/p)$，与 A-CHAIN-IS-CCM24-27（sonin-weak-form H1 的求和集正是 $\Gamma_+\cap\mathbb Z=\mathbb N_{\mathcal P}$）及 CCM24-T1-S4 一致；(5) 对一般 $\mathcal P$ 成立只因它只用三项递推（$b_m=0$）与 $S$ 和膨胀的交换性。
- **引理 1.3**：Baker 的前提（非零代数数、实对数为定分支、$B\ge\max(2,\max|b_j|)$、常数只依赖 $n$ 与 $\alpha_j$）逐项满足；(b) 的指数界与中值定理一步、(c) 中 $\beta\notin\Gamma_{\mathcal P}$ 保证 $\Lambda\ne0$，都对。
- **引理 4.3**：坏集测度只要求 $r_N<y/10$（与 $\Xi$ 无关）；近处的单调性、远处的有限张成衰减与因子 $\frac{1+\theta^2}{8(1-\epsilon)}\le\frac{1.81}4<\frac12$（$M\ge21$ 时一致成立）、链投影中对 $\theta\notin\mathfrak B_N$ 的使用、取值的有界性、常数 $\frac{15}{34}$——每一步都对，且都只经区间依赖 $\theta$，故沿 $N_K$ 重选 $\theta_K$ 合法。
- **引理 5.1–5.3 与定理 A(ii)**：Laurent 环中 $1-X_p$ 两两不相伴的素元、按类分解、部分矩的极小元论证、引理 5.3 的断言 1、2 与组合论证都正确；本人构造的对抗 $\beta$（含 Liouville 型）都不能使 $H$ 余有限。(10) 的系数 $x_i^2N_K/q_i=q_ix_Cy_K$ 与共轭位置正确。
- **逻辑对照**：定理在阿基米德情形为假（O1 定理 C），证明恰在引理 4.3 主项的因子 $N$（$E_{\mathcal P}\chi$ 的第 $N$ 个膨胀拷贝）处用到 $E_{\mathcal P}\ne1$；没有暗用半局部链或半局部基的渐近；凡写「与 O3S 逐字相同」处，O3S 的原论证确实不依赖 $\mathcal P=\{2\}$，而 O3S 中依赖 $\{2\}$ 的步骤（近拷贝 $\ge y/2$、固定 $\theta_*$ 的自动避让、$\Theta_{\rm bad}$、轨道矩逆向刻画）都在本稿中重写。

**承重输入。** 没有任何 `NUM`、`CONJ`、`OPEN`、`THM-COND` 记录进入严格证明；Størmer／Pólya 型 $S$-单位间隙定理、Plancherel–Rotach 渐近、Mehler 核确未使用（91-SOURCES 中也确无这些条目），$\mathcal P$-单位间隙全部由引理 1.3 从入单的 CLASSIC-BakerLinearForms 推出；不使用 Friedrichs 延拓（不下有界的理由在本稿内由检验函数自足给出）。excerpts 的 27 条记录与 audit_twenty_seven 索引逐键逐值相同，91-SOURCES 五行、sonin-weak-form 第 52–124 行、04-ROUTE-C 第 384 行逐字相同；对 O3S、O3U、O3B、O2、O1 的式号、编号、步骤与量词的引用实质准确（§3.15）。O3 保持 `partially_proved`，UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。本次记录提示词各项都有明确回答（§2.5）。

**证据。** 作者脚本以 `python3 -I` 原样复跑（97.2 s），输出与库内逐字节一致（sha256 `f611f073…c093`）；§9 表、注 4.4、观察 E 的数字全部对得上（两处陈述与脚本不符，见 O3FR-02）。本复核人另写与作者脚本不共享代码的独立脚本（§4.3）：以 $x$ 图像格和加 Gauss–Hermite 精确求积算出 $\{2,3\}$ 的 Gram 矩阵 $|\ell_{\mathcal P}(\mathsf G)|^2$，前向 Cholesky 得半局部 Jacobi 系数与 $b^{(x_0)}$，**在 $M\le400$ 上逐位复现**作者的 [S][O][TH][N][D][P]，并以 $2.6\times10^{-11}$ 复核命题 C、以 $10^{-15}$／$2.9\times10^{-10}$ 复核命题 7.1；以 mpmath 在 $x$ 图像中直接构造引理 4.3 的检验函数（$N\le96$，$M\le32753$），复核主项、$|f'|/M$、链分量与注 5.5 的抵消（含一般 $x_*$ 的相位公式），并演示固定代数 $\theta$ 同样可行；部分矩律的多类与非平凡基点组合；引理 1.3 型间隙、常数与不等式；引理 5.3 的数值对抗。数值与稿件的严格陈述没有矛盾。

**六条 MINOR 都不影响任何定理：**
- O3FR-01：注 5.5 末句「必须对每个 $N$ 重选 $\theta$」言过其实（固定代数 $\theta$ 由引理 1.3(c) 也可行，数值证实）。
- O3FR-02：注 4.4「坏集外」不成立（这些 $N$ 处 $\mathfrak B_N$ 是整个区间）；§9 [A] 的 $\{2,3\}$ 数按 $\sqrt{n+1}$ 归一化而称「同一量」。
- O3FR-03：基点变换因子应在 $\Gamma_{\mathcal P}$ 而非 $\mathbb N_{\mathcal P}$；注 6.1「全部部分矩为零」应为「除 $N=1$ 外」。
- O3FR-04：路线比较遗漏 O3S 注 6.2／§10 点名的「更窄波包」路线，「不足三条」的说明不完整。
- O3FR-05：复用清单（O3S 注 3.4／3.5、引理 4.3 的尾项界、推论 D(d)(e)）、第 428 行的引用对象、Q-CONTROL 的 $|\mathcal P|=1$ 措辞、第 69／497 行把 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 的归结推广到整个像、第 14／42 行缺范围限定。
- O3FR-06：注 5.4 精确项应只对 $n\le N^3$ 求和（差 $o(1)$）。

**可选一条：** O3FR-07（§9 [S][B] 的措辞、注 5.5 一般 $x_*$ 的数值、缩小 (ii)(d) 的两种思路、audit_six 一格的主部式）。

建议按 §5 作文字处置；处置不改数学内容时无需再做实质性的增量复核，按 Library 惯例由处置人决定是否安排最终增量复核。

## §2 哈希与输入核对

### 2.1 哈希与快照

机械核对由本人脚本 `rev_check_inputs.py` 与 `rev_check_snapshot.py`（`python3 -I`，只读工作区，只写 stdout；输出 `rev_check_inputs.out.txt`、`rev_check_snapshot.out.txt`）完成，另以 `sha256sum`、`cmp` 手工复核。

| 项目 | 结果 |
|---|---|
| 冻结稿 `proof.md` | sha256 `8744a712…27d9c4`，与要求一致；74 842 字节、551 个换行符、末行有换行；与 `library/proofs/route-c-o3-finite-p-truncation-obstruction.md`、`library/evidence/route-c-o3-fpt-audited-draft.md` 逐字节相同 |
| 作者脚本／输出／摘录 | `route-c-o3-fpt-check.py` sha256 `791ad492…5b24ad`、`route-c-o3-fpt-check.out.txt` `f611f073…c093`、`route-c-o3-fpt-input-excerpts.json` `1d651ecf…60a0`，均与要求一致；`prior-artifacts.json` `16ffd908…a40`、`prior-metadata.json` `f1592b2d…611a` |
| `NCG-RH-audit_twenty_seven.zip` | sha256 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`，与要求一致 |
| zip 与 `input-corpus/` | zip 有 2469 个文件成员（全部在 `NCG-RH/` 前缀下），解包有 2469 个文件；无缺失、无多出；逐文件逐字节比较 0 个不同 |
| 内部 `history/corpus-audit_thirty/MANIFEST.json` | 2468 条的 sha256 与大小全部一致 |
| `records/audit_thirty/records.jsonl` | sha256 `27860187…52949fa5`，与 excerpts 所记 `index_sha256` 一致；excerpts 所记 `zip_sha256` 亦一致 |
| `route-c-o3-fpt-prior-artifacts.json`（452 条） | 与 library 快照逐条比对：0 处改动、0 处缺失；快照共 459 个文件，只多出本次记录 7 个（`route-c/proofs/route-c-o3-finite-p-truncation-obstruction.md` 与 `evidence/route-c-o3-fpt-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, prior-artifacts.json, prior-metadata.json}`） |
| `route-c-o3-fpt-prior-metadata.json` | 三个元数据文件（`README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`）的 base64 解码 sha256 与所记一致，与 prior-artifacts 一致，且与 library 当前文件一致（本次记录尚未改动导航与台账，与「待复核」相符）；`_note.file_count`=452 |
| 被复用的已审文件 | O3S `c80a8b06…`、O3U `091d1b7b…`、O3B `dca338b2…`、O2 `3bed2e43…`、O1 `114b4979…`，以及 `route-c/route-c-plan.md`、`route-c/route-c-alternatives.md`、`records/local-materials.md`、O3S 的三份复核／处置文件，均在轮前清单中且未改动 |
| `git-head.txt`、`git-status.txt` | HEAD `da86ba1b…`；O1–O4 与本次记录 Library 文件均为未跟踪的本地新增，三个导航／台账文件相对 HEAD 为已修改（此前各轮所致），符合「只写 Library、不提交」 |

### 2.2 输入记录逐字核对

- excerpts JSON 的 27 条记录在 `records/audit_thirty/records.jsonl` 中各恰有一份，整条（逐键逐值）相同；`missing_records` 为空。状态分布：THM 17 条（A-CHAIN-IS-CCM24-27、CCM24-T1-S4、CCM24-T4.6、CCM24-P4.5、CCM24-P2.4、CCM24-ALG-N、A-THM31-PHASE、C-ARCH-JACOBI、CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY、A-CM22-EIGVEC-IS-POLYSOL、A-MOMENTS-LATTICE、S-SONIN-SEMILOCAL）；`THM-COND` 2 条（A-NO-COMMUTATION、A-WEAK-SONIN-PHASE）；`NUM` 2 条（A-NV-NONLOCAL、A-SEMILOCAL-HAS-BANDS）；`CONJ` 1 条（A-JACOBI-RESONANCE）；`OPEN` 5 条（UNVER-PEETRE-LOCALITY、UNVER-NV-NONLOCAL-CERT、CCM24-GAP-ANS、UNVER-LIMIT-CIRCLE-EXTENSION、UNVER-C-PROLATE-REALIZATION）。稿件 §1.2、§1.4 所标状态与之全部一致；§1.4 各行的 ref 与记录的 `ref`／`src` 一致（A-WEAK-SONIN-PHASE 一行只摘「命题 5.4、5.6」，是三条记录 ref 的子集，可接受）。
- 91-SOURCES 的 5 个 CLASSIC 行（HermiteOscillator 第 189 行、JacobiDeficiency 第 190 行、MRieszDensity 第 191 行、CarlemanDeterminacy 第 192 行、BakerLinearForms 第 203 行）按所记行号与原文逐字相同；excerpts 列出的 40 个 CLASSIC 稳定名与 91-SOURCES 中出现的全部稳定名完全一致（对称差为空）。
- **`CLASSIC-BakerLinearForms` 的准确陈述**（第 203 行）：$\alpha_1,\dots,\alpha_n$ 为非零代数数，$\log\alpha_j$ 取定分支，$b_j\in\mathbb Z$，$\Lambda=\sum_jb_j\log\alpha_j\ne0$，$B\ge\max(2,\max_j|b_j|)$，则 $|\Lambda|>B^{-C}$，$C>0$ 只依赖 $n$ 与 $\alpha_1,\dots,\alpha_n$（可有效计算）。引理 1.3 的用法与之逐项相符（§3.3）：(a) 取 $\alpha_j=p_j$（正有理整数，取实对数为定分支），$b=e(\gamma)$，$\Lambda=\log\gamma\ne0$ 由唯一分解，$B=\max(2,\|e(\gamma)\|_\infty)$ 满足 $B\ge\max(2,\max_j|b_j|)$；(c) 取 $\alpha=(p_1,\dots,p_r,\beta)$（$\beta>0$ 代数，实对数），$b=(e(\gamma),1)$，$\max_j|b_j|=\max(1,\|e(\gamma)\|_\infty)$，故 $B=\max(2,\|e(\gamma)\|_\infty)$ 合法；$\Lambda\ne0$ 因 $\beta\notin\Gamma_{\mathcal P}$；常数只依赖 $(\mathcal P,\beta)$。(b) 用的是比 (a) 的 $B$ 更大的 $\log_2(4N)$，因 $C>0$ 只使下界变弱，合法。该行的「使用者」栏只列 A-MOMENTS-LATTICE；本稿是新的使用者（正式入库时由 Z1 处理，本次记录不改语料；稳定名已在清单中，承重合规）。
- `route-a/legacy/attempts/semilocal/sonin-weak-form.md` 第 52–124 行（第 52 行为 `## HYP`）与 excerpts 中的摘录逐字相同（按 `\n` 连接）。其中 H1 给出 $w_{\mathsf V}\eta_{\mathsf V}(f)(u)=u^{1/2}\sum_{\gamma\in\Gamma_+\cap\mathbb Z}f(\gamma u)$（求和指标正是 $\mathbb N_{\mathcal P}=\Gamma_+\cap\mathbb Z$，不是整个群），H2 给 $U_{\mathsf V}\theta_{\mathsf V}(f)=m_{\mathsf V}Uf$，引理 1 的表、引理 1.3(ii) 的 $\Psi^{\mathsf V}_v(u)=u^{1/2}\sum_{m\in\langle\mathsf V_f\rangle}\Phi_v(mu)$ 与「$L_{\mathsf V,f}=\sum_mm^{-1/2+is}$」——这些都对一般有限 $\mathsf V$ 写出，正是本稿 (2)(3) 的出处。
- `route-c/overview.md` 第 384 行与摘录逐字相同（「不预设辅助 $\sigma$ 变形具有 adelic 实现」）。
- **91-SOURCES 中没有 Plancherel–Rotach 渐近、Mehler 核、Størmer／Pólya 型 $S$-单位间隙定理、相干态或 Poisson 尾界的 CLASSIC 条目。** 逐行检索：「Rotach」「Mehler」「Tijdeman」「Pillai」「Thue」「Mahler」「coherent」「相干」「Sobolev」均无；「Størmer」只在第 310 行（`A-RESONANCE-FREQ-ARITH` 的优先权核查，关于反正切关系）、「Pólya」只在第 197 行（Hardy–Littlewood–Pólya 书名）、「S-unit」只在第 311 行（`A-MOMENTS-LATTICE` 的检索记录）、「Baker」在第 162、203、221 行（丢番图背景、入单行、A 路线入单说明）。excerpts 的 `91-SOURCES_note` 与稿件第 192 行「不在 91-SOURCES、不用」的判断正确。

### 2.3 承重核对

承重的只有以下几类，均合规：
- 本地 reviewed：O3S（§1.1、引理 1.1、1.2、3.2 的证明框架、3.3、4.1、4.2、引理 4.3 证明中的「尾项的一致界」、推论 3.2′、命题 B、C、7.1、注 3.5、定理 A(iii) 的交换论证、推论 D(d)(e) 的论证）；O3U（§1.1 (1)、引理 3.1′）；O3B（§1.1、引理 D4、注 5.2、§8.2）；O2（(3)、引理 3.1，经 O3U 引理 3.1′(c)）；O1（定理 A、命题 E、§4.1 的 (12)–(14)，经 O3S 引理 4.1、4.2；(8)、定理 C 只进 §7）。逐处对照见 §3.15。
- THM 记录 A-CHAIN-IS-CCM24-27、CCM24-T1-S4（一般有限 $\mathsf V$ 的问题表述与字典；稿件 (2)(3) 在文内由 (1) 重新推出，本人核对推导无误，§3.1）；C-ARCH-JACOBI（只在酉性的矩估计）。
- 经典清单：CLASSIC-BakerLinearForms（引理 1.3，经它进入引理 4.3(e)、引理 5.3、定理 A(i)(ii)(iii) 与注 5.4）；CLASSIC-HermiteOscillator；CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity（只为 $V_{\mathcal P}$ 的满射性，即 $P^{\rm seq}_{x_0}$ 为正交投影与 (iii) 的交换陈述）；CLASSIC-JacobiDeficiency（经 O3U 引理 3.1′(c)＝O2 引理 3.1(iv) 承担推论 D(d)）。
- 背景（§1.4 末行）：Mellin–Plancherel、换元、逐项求导、Cauchy–Schwarz、Bessel 不等式、控制收敛、Lebesgue 测度次可加性、$n!\ge(n/e)^n$、伴随与正交投影、Gamma 积分、唯一分解、Laurent 多项式环为 UFD、von Neumann 基本事实。另有未列出但无疑属于背景的：中值定理（引理 1.3(b)）、$|\log(1+t)|\le2|t|$（$|t|\le\frac12$，引理 5.3）、多项式环中一元首一多项式的带余除法（引理 5.1(c)）。

特别核对的几点：
- 没有任何 `NUM`、`CONJ`、`OPEN`、`THM-COND` 记录进入严格结论的证明。A-NO-COMMUTATION 等四条只在推论 D(e)；A-JACOBI-RESONANCE、A-SEMILOCAL-HAS-BANDS、CCM24-GAP-ANS 只在 §1.2、§2 audit_four 的阻断理由与 §9 [A]；A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION 只在注 6.1；A-MOMENTS-LATTICE、S-SONIN-SEMILOCAL（THM）只作比较；UNVER-C-PROLATE-REALIZATION 被正确地标为「目标，不是输入」。
- Størmer／Pólya 型 $S$-单位间隙定理、Plancherel–Rotach 渐近、Mehler 核确实没有被使用：$\mathcal P$-单位间隙全部由引理 1.3 从 CLASSIC-BakerLinearForms 推出；相干态展开与 Poisson 尾界取自已审 O3S 引理 4.2（O3S 由 O1 的母函数自证）；一维 Sobolev 型不等式、$H_L$ 上 $x^j$ 的范数界取自 O3S 引理 4.1。
- 全文不使用 Friedrichs 延拓（只在路线表 audit_six 中作为不适用路线出现；不下有界的理由在本稿内由引理 4.3 的检验函数直接给出，不再借 C-PRIME2 记录，见 §3.14）。
- A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY（单素数记录）只在注 3.4 的计算说明中出现，稿件已注明「对单素数」；命题 7.1 与注 3.4 的推导确实不用它们（§3.6、§3.13）。

### 2.4 转述核对

以下转述与原文一致（逐字或实质）：
- A-CHAIN-IS-CCM24-27 的一般 $\mathsf V$ 字典（第 142 行）：$\mathsf G$ 为乘以 $s$、$e_k=P^{\mathsf V}_kL_{\mathsf V}$、$\eta_{\mathsf V}\leftrightarrow L_{\mathsf V,f}$、$\theta_{\mathsf V}\leftrightarrow m_{\mathsf V}=\prod_p(1-p^{-1/2-is})=1/\overline{L_{\mathsf V,f}}$、模图截断 $\mathbf 1_{u\le\lambda}$、$E_{\mathsf V}$ 压缩式——与记录 concl 逐项相符；第 101 行「$\Psi_v(u)=u^{1/2}\sum_{m\in\langle\mathsf V_f\rangle}\Phi_v(mu)$ 即 (2) 的 $E_{\mathcal P}$」：sonin-weak-form H1 明写求和指标为 $\Gamma_+\cap\mathbb Z=\mathbb N_{\mathcal P}$，$\Phi_v$ 为 $x$ 图像函数，$u^{1/2}$ 即模图与 $L^2_+$ 的换算（O3S §1.2 已核），✓。
- CCM24-T1-S4（第 143 行）：$dm_S=|\prod_{v\in S}L_v(\frac12-is)|^2ds$ 只定到正常数；记录 note 说明命题 4.1(i) 的证明只写两个位的情形，按 L-NOREG 视为写出——一般有限 $S$ 的陈述在 audit_twenty_seven 中是 THM，✓。
- O3U 引理 3.1′（第 138 行）：(a) 权正、偶、各阶矩有限，(b) $a_m>0$、$b_m=0$，(c) O2 引理 3.1 的 (i)–(iv) 逐字成立——与 O3U 第 116 行逐字相符；O3U 推论 8.1(a) 是以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件的 `THM-COND`，✓。
- O3B §8.2 的 (M1) 引文（第 139 行）与 O3B 第 376 行逐字相符；$\mathbf 1_{(0,\lambda]}$ 经 O3B 引理 7.1(f) 的 $\iota$ 读作 $\mathbf 1_{[-\lambda,\lambda]}/\sqrt2$（O3B 第 289、362 行），✓。O3B 推论 8.1（实际链 Levinson 图卡以 $(\mathrm S^0)$、标架图卡以 $(\mathrm S)$ 为条件）的转述（第 74 行）✓。
- O2 (3)、引理 3.1（第 140 行），O1 定理 A、命题 E、(8)、定理 C、§4.1 的 (12)–(14)（第 141 行），✓（§3.15）。
- A-NO-COMMUTATION（第 60、428 行）：Cor E1 只对 $\mathsf V_f=\{2\},\{2,3\}$ 断言「存在 $\lambda$ 使 $[W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]\ne0$」，前提为 UNVER-PEETRE-LOCALITY 与 UNVER-NV-NONLOCAL-CERT——转述准确；A-NV-NONLOCAL 为 `NUM`、两条 UNVER 为 `OPEN`，✓。
- A-MOMENTS-LATTICE（第 61、147 行）：记录 hyp 说 Baker 只用于 $r\ge2$ 时 $\ell$-展开形式中交换 $\sum_\gamma$ 与 $\sum_\ell$；note（A-RIESZ-NONMULT 段）说 $\Delta_\ell$ 的唯一来源是 $\Gamma_+\cong\mathbb Z^r$ 上阿基米德全序与乘积序之差——推论 D(f) 的转述准确。
- S-SONIN-SEMILOCAL（第 148 行）：hyp 含「Carleman：$w_{\mathsf V}\le\prod_p(1-p^{-1/2})^{-2}w_\infty$」，concl 末句「THEOREM B MENTIONS NO OPERATOR」，✓。
- A-JACOBI-RESONANCE（§9 [A] 与 Q-CONTROL）：记录对 $\{2,3\}$ 登记四峰 $1.2870,1.8546,2.4810,0.7896=\Omega_2,\Omega_3,\Omega_6,\Omega_{3/2}$，✓；CCM24-GAP-ANS、A-SEMILOCAL-HAS-BANDS 的 note 关于半局部 Plancherel–Rotach 渐近不可得（`NUM` 证据），audit_four 的阻断理由准确并已注明「数值证据支持的判断」。
- CCM24-T4.6、CCM24-P4.5、A-CM22-EIGVEC-IS-POLYSOL Prop 5.4、UNVER-LIMIT-CIRCLE-EXTENSION 的 (H\*\*)、CM22-L1.3、CM22-T1.6 的转述（§8、注 6.1、定理 A(iii)）准确。
- UNVER-C-PROLATE-REALIZATION 子问题 (i)（只问亏指数）：「其子问题 (i)（实际链的亏指数）不受本文件影响」准确。

以下几处转述、引用或簿记不够精确（都不承重）；第 1、2 项并入 O3FR-05，第 3、4 项并入 O3FR-02：
1. 复用清单不一致：§1.2 第 133 行把 O3S **注 3.4**（阿基米德对照）列为逐字复用，但全文并未用它；实际复用的是 O3S **注 3.5**（第 262 行「与 O3S 注 3.5 相同」），§1.2 未列（§1.4 第 171 行两者都列）。第 137 行说 O3S 引理 4.3 在本文件中「重写」，而第 282 行逐字援用「O3S 引理 4.3 证明中的『尾项的一致界』」；这一步（它与 $\theta$ 无关，只用 $2M\ge\mu/(1-\epsilon)$，本人重推成立）没有出现在 §1.2 的复用清单与 §1.4 的 O3S 行中。O3S 推论 D(d)(e) 的论证在 §1.4 列出，§1.2 未列。
2. 第 428 行「两种交换概念的区分同 O3S 推论 D(e)」：O3S 推论 D(e) 本身只有限定语「在极大定义域层面」，「两种交换概念（A-NO-COMMUTATION 引理 C 用核／分布意义）」的明确区分写在 O3S 完整复核报告 §3.12 与 O3SI-04 中，引用对象应改为「O3S 推论 D(e) 的限定语（其含义见 O3S 复核 §3.12）」或直接写出。
3. §9 [A]（第 474 行）说 $\mathcal P=\{2,3\}$ 的 $1.3186,1.3782,1.3165$ 是「同一量」即 $\max|a_n-a^\infty_n|/\sqrt n$；作者脚本对 $\{2,3\}$ 实际除的是 $\sqrt{n+1}$（脚本 `dV = (aV - ainf)/np.sqrt(nn + 1)`，$\{2\}$ 则除 $\sqrt n$），输出标签也写成 `/sqrt n`。本人独立计算：$[100,300)$ 上按 $\sqrt n$ 为 $1.3210$，按 $\sqrt{n+1}$ 为 $1.3186$（与作者一致）。差别在第三位小数，不影响任何结论（§4.3）。
4. 注 4.4（第 316 行）说 $\theta$「按坏集外的最大间隙规则选取」：对 $N=27,\dots,96$，$r_N=(1+\log_2N)^2\approx33\sim58>y/10$，引理 4.3(a) 的前提 $r_N<y/10$ 不成立，$\mathfrak B_N$ 精确测度为 $0.3$，即**整个** $[\frac35,\frac9{10}]$（本人逐区间计算，§4.3）；脚本用的是最大间隙规则（直接侧间隙 $3\sim12$、Fourier 侧 $2\sim5$，远小于 $r_N$）。数值演示的是机制，不在引理 4.3 的渐近区中，「坏集外」一语不准确。

### 2.5 主计划、模板与本次记录提示词

- 主计划 O3 行（`route-c/route-c-plan.md` 第 115 行）：「一般有限素数集、$\sigma>0$ 的亏指数及自伴延拓选择——完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果。双向无界时不擅用 Friedrichs 延拓」。稿件把本子命题限定为 $\sigma=\frac12$、一切有限 $\mathcal P\ne\varnothing$ 的延拓选择候选 (M1)/(M2) 的截断形式，O3 保持 `partially_proved`；不使用 Friedrichs。✓
- 替代路线库 §7 末段（「只处理 $\mathcal P=\{2\}$、$\sigma=1/2$ 是中间成果；亏指数、阿基米德指定实现和原截断行为三项均须有最终结论」）与 §8 模板：§10 的逐项核对见 §3.14（模板各项俱全）。
- 共同执行规则（`records/local-materials.md` 第 7–17 行）与 O3 模板（第 155–159 行）：路线计数与说明见 §3.14 与 O3FR-04。
- **本次记录提示词逐项：**

| 提示词要求 | 稿件的回答 | 判断 |
|---|---|---|
| 写出一般 $\mathcal P$ 的 $x$ 图像字典 $E_{\mathcal P}g(x)=\sum_{n\in\mathbb N_{\mathcal P}}g(nx)$，$\theta_{\mathsf V}=(E_{\mathcal P}^*)^{-1}$；核对 $\mathcal F^{(M)}_{\mathsf V}=E_{\mathcal P}\mathcal F^{(M)}_\infty$、$F_{\mathsf V}E_{\mathcal P}=E_{\mathcal P}F_\infty$ 与 $V_{\mathcal P}$ 的酉性 | (2)、引理 1.1 (3)、引理 1.2、§1.1 酉性段 | ✓（§3.1–3.2） |
| 膨胀放大：用 $\mathcal P$-单位间隙下界（Baker 或自证的较弱形式）控制近拷贝；重做远拷贝与链投影（Fourier 侧避让） | 引理 1.3（由 Baker）；引理 4.3（近处／远处／链投影、坏集 $\mathfrak B_N$） | ✓（§3.3、§3.7） |
| 阶跃组合：单一轨道矩为零严格大于 $\theta_{\mathsf V}$ 像；判定其余轨道矩为零者，给出准确刻画或如实列出未判定部分 | 引理 5.1–5.3；定理 A(ii)(a)–(d)（部分矩；(ii)(d) 列为未判定） | ✓（§3.9–3.11） |
| 判定 $\mathbf 1_{[-x_0,x_0]}u$ 型向量与「不存在与截断交换的自伴延拓」对一切有限 $\mathcal P$；与 A-NO-COMMUTATION、A-MOMENTS-LATTICE 的关系如实标注 | 定理 A(iii)；推论 D(e)(f) | ✓（§3.12） |
| 注明实际链的亏指数与图卡以 $(\mathrm S^0)$／$(\mathrm S)$ 为条件，本候选只在极大定义域层面 | 第 74 行、§10 | ✓ |
| 先比较至少三种适用且机制不同的路线；不足三条时说明原因，不凑数 | §2：audit_one、audit_two 适用，audit_five 解释性，audit_three、audit_four 阻断，audit_six 排除 | 说明基本诚实，但遗漏前一轮明确点名的「更窄波包」路线，见 O3FR-04 |
| 未入单经典结果须自证或单列且不承重 | 第 192 行单列 Plancherel–Rotach、Mehler、Størmer／Pólya，均不用 | ✓ |
| 双向无界时不得无依据调用 Friedrichs | audit_six 排除并给出不下有界的理由 | ✓ |
| 较弱接口、`NUM` 单列；O3 保持 `partially_proved` | (ii)(d) 与观察 E 单列；第 74、540 行 | ✓ |
| Q-CONTROL／Q-INDEP／Q-CIRCULAR／Q-EQUIVARIANT | §2 末 | ✓（个别措辞见 O3FR-05） |
| 状态写法 `ID` `STATUS` | 记录名与状态并列，非 THM 状态加代码格式 | ✓（与此前各轮一致） |

## §3 逐条数学核对

下文逐条重推每个严格结论；写「✓」处表示本复核人已独立推出同一式子或同一步骤。数值佐证见 §4，不代替这里的推导。凡稿件写「与 O3S … 逐字相同」处，逐一核对了 O3S 的原论证是否用到 $\mathcal P=\{2\}$ 的特殊性（$2^{\mathbb Z}$ 的离散性、固定 $\theta_*$、近处拷贝距离 $\ge y/2$、$\|E^{-1}\|=1+2^{-1/2}$ 等），汇总在 §3.15。

### 3.1 字典与约定（§1.1，第 80–101、124 行）

**$U$、(1)。** $U f(s)=\pi^{-1/2}\int_0^\infty f(v)v^{-1/2-is}dv$ 是 $L^2_+\to L^2(\mathbb R,ds)$ 的酉算子（O3S §1.1，已审）；换元 $v\mapsto v/t$ 给 $U[g(t\cdot)](s)=\pi^{-1/2}\int g(tv)v^{-1/2-is}dv=t^{-1/2}t^{is}Ug(s)$ ✓。

**$\ell_p$、$\ell_{\mathcal P}$、$\kappa_{\mathcal P}$。** $L_p(z)=(1-p^{-z})^{-1}$，$z=\frac12-is$ 时 $p^{-z}=p^{-1/2}p^{is}$，故 $\ell_p(s)=(1-p^{-1/2}p^{is})^{-1}=\sum_{k\ge0}p^{-k/2}p^{iks}$；有限个绝对收敛级数相乘、按 $n=\prod p^{k_p}$ 重排（唯一分解保证每个 $n\in\mathbb N_{\mathcal P}$ 恰出现一次）得 $\ell_{\mathcal P}(s)=\sum_{n\in\mathbb N_{\mathcal P}}n^{-1/2}n^{is}$，$\sum n^{-1/2}=\prod_p(1-p^{-1/2})^{-1}=\kappa_{\mathcal P}$，一致收敛 ✓。$|L_{\mathsf V}|^2=|\ell_\infty|^2|\ell_{\mathcal P}|^2$，而 O3U (1) 在 $\sigma=\frac12$ 给 $w=|\mathcal L_{\mathcal P}(\frac12+it)|^2$；$|1-p^{-1/2-is}|=|1-p^{-1/2+is}|$、$|\Gamma(\frac14-\frac{is}2)|=|\Gamma(\frac14+\frac{is}2)|$，故 $|L_{\mathsf V}(s)|^2=w(s)$ ✓。

**范数。** $|\ell_p(s)|=|1-p^{-1/2}e^{is\log p}|^{-1}\le(1-p^{-1/2})^{-1}$，各因子在 $s=0$ 同时取等，故 $\|E_{\mathcal P}\|=\sup|\ell_{\mathcal P}|=\kappa_{\mathcal P}$ ✓；$|\ell_{\mathcal P}^{-1}|\le\prod_p(1+p^{-1/2})$ ✓（$|\mathcal P|\ge2$ 时上确界由 Kronecker 只是逼近，稿件写「$\le$」正确；数值 §4.3 indep-d）。

**计数界。** $n=\prod_pp^{e_p}\le X$ 迫使 $0\le e_p\le\lfloor\log_pX\rfloor$，每个 $e_p$ 至多 $1+\log_2X$ 种取法 ✓。

**(2)。** $E_{\mathcal P}:=U^{-1}M_{\ell_{\mathcal P}}U$：$\|g(n\cdot)\|=n^{-1/2}\|g\|$，$\sum_nn^{-1/2}<\infty$，级数 $\sum_ng(n\cdot)$ 在 $L^2$ 中绝对收敛；$U$ 连续，$U\sum_ng(n\cdot)=\sum_nn^{-1/2}n^{is}Ug=\ell_{\mathcal P}Ug$（右端级数在 $L^\infty$ 中一致收敛，乘 $Ug$ 在 $L^2$ 中收敛）✓。$U[(1-D_p)g]=(1-p^{-1/2}p^{is})Ug=\ell_p^{-1}Ug$，故 $E_{\mathcal P}^{-1}=\prod_p(1-D_p)$ ✓。$\theta_{\mathsf V}=(E_{\mathcal P}^*)^{-1}=U^{-1}M_{1/\overline{\ell_{\mathcal P}}}U$，$1/\overline{\ell_p(s)}=1-p^{-1/2}p^{-is}=1-p^{-1/2-is}$，与 A-CHAIN-IS-CCM24-27 的 $m_{\mathsf V}=\prod_p(1-p^{-1/2-is})=1/\overline{L_{\mathsf V,f}}$ 一致（$L_{\mathsf V,f}(s)=\prod_p(1-p^{-1/2+is})^{-1}=\ell_{\mathcal P}(s)$）✓；由 (1) 取 $t=1/p$：$U[g(\cdot/p)]=p^{1/2}p^{-is}Ug$，故 $p^{-1/2}p^{-is}Ug=p^{-1}U[g(\cdot/p)]$，$\theta_pg=g-p^{-1}g(\cdot/p)$ ✓。与 A-CHAIN-IS-CCM24-27 的 $E_{\mathsf V}$：sonin-weak-form H1 写 $w_{\mathsf V}\eta_{\mathsf V}(f)(u)=u^{1/2}\sum_{\gamma\in\Gamma_+\cap\mathbb Z}f(\gamma u)$，求和集正是 $\mathbb N_{\mathcal P}$，$u^{1/2}$ 是模图 $L^2(\mathbb R_+^\times,d^*u)$ 与 $L^2_+$ 的换算（O3S §1.2 已核：$\Psi_{Uf}(u)=\frac1{2\pi}\int Uf(s)u^{is}ds=\pi^{-1/2}u^{1/2}f(u)$，无 $s\mapsto-s$），✓；数值上本人以 (2) 的 $x$ 图像式算 $\theta_{\mathsf V}\mathbf 1_{[-1,1]}=\mathbf 1_{[1]}-\frac12\mathbf 1_{[2]}-\frac13\mathbf 1_{[3]}+\frac16\mathbf 1_{[6]}$ 的系数，与作者的乘子 $m_{\mathsf V}$ 谱侧计算逐位一致（§4.3 indep-a 的 [O]、[TH]）。

**酉性。** $w\le\kappa_{\mathcal P}^2|\ell_\infty|^2$；$\int s^{2k}|\ell_\infty|^2/\int|\ell_\infty|^2=\|J_\infty^ke_0\|^2\le\prod_{j<k}(2(j+1))^2\le(4k+2)^{2k}$（$a^\infty_n\le n+1$，C-ARCH-JACOBI），故 $m_{2k}(w)^{-1/(2k)}\ge c/(4k+2)$，Carleman 级数发散，测度确定，M. Riesz 给多项式在 $L^2(w)$ 中稠密；$L_{\mathsf V}$ 无零点，$\phi\mapsto\phi L_{\mathsf V}$ 是 $L^2(w)\to L^2(ds)$ 的酉映射，$\{p_mL_{\mathsf V}\}$ 是规范正交基，$V_{\mathcal P}$ 酉 ✓。这一论证与 $\mathcal P$ 的大小无关（只用 $w\le\kappa^2|\ell_\infty|^2$），S-SONIN-SEMILOCAL 的 hyp 确有同一不等式 ✓。「满射只在 $P^{\rm seq}_{x_0}$ 为正交投影、$F_{\mathsf V}$ 可逆与 (iii) 的交换陈述中用到」：$\Pi_r=V\mathbf 1_{\ell^2_r}V^*$ 在 $V$ 等距时已是正交投影，定义域结论只用 $\langle b,Wd\rangle=\langle g,W^{\mathsf V}Vd\rangle$（有限和），✓。

**$W^{\mathsf V}$、$D$。** $D=x\partial_x+\frac12$，$D^2=x^2\partial_x^2+2x\partial_x+\frac14=\partial_xx^2\partial_x+\frac14$ ✓。

### 3.2 引理 1.1、1.2（第 103–110 行）

**引理 1.1。** $p_m$ 是 $m$ 次实多项式，在 $L^2(|\ell_\infty|^2)$ 中按 $\{p^\infty_j\}_{j\le m}$ 展开；$w$（O3U 引理 3.1′(a)：$|1-p^{-1/2}e^{is\log p}|^2=1-2p^{-1/2}\cos(s\log p)+p^{-1}$ 为偶）与 $|\ell_\infty|^2$ 都是偶函数，故奇偶性不同则 $t_{jm}=0$ ✓。$p_mL_{\mathsf V}=\ell_{\mathcal P}\sum_jt_{jm}p^\infty_j\ell_\infty=\ell_{\mathcal P}U\chi_m$，$\psi_m=E_{\mathcal P}\chi_m$ ✓；$E_{\mathcal P}$ 单射（有界逆），维数相同得 $\mathcal F^{(M)}_{\mathsf V}=E_{\mathcal P}\mathcal F^{(M)}_\infty$ ✓。O3S 的证明只用了 $w$ 的偶性与 $E$ 的单射性，不用 $\mathcal P=\{2\}$ ✓。

**引理 1.2。** $F_\infty(i^jh_{2j})=(-1)^ji^jh_{2j}$；$\chi_m$ 只含 $j\equiv m\ (2)$ 的项，故 $E_{\mathcal P}F_\infty\chi_m=(-1)^m\psi_m=F_{\mathsf V}\psi_m$，线性延拓 ✓。只用奇偶性 ✓。

### 3.3 引理 1.3（第 112–122 行）

**(a)** 见 §2.2：Baker 的每个前提都满足；$\gamma\ne1$ 即 $e(\gamma)\ne0$，唯一分解给 $\log\gamma=\sum e_p\log p\ne0$ ✓。$|\mathcal P|=1$ 时平凡（$|\log\gamma|\ge\log2$）。

**(b)** $\gamma=n/N$，$e_p(\gamma)=e_p(n)-e_p(N)$，两者非负，故 $|e_p(\gamma)|\le\max(e_p(n),e_p(N))\le\log_p(4N)\le\log_2(4N)$（$n\le4N$）✓；$\log_2(4N)\ge2$ ✓。由 (a) 与 $C_{\mathcal P}>0$：$|\log\gamma|>\max(2,\|e\|_\infty)^{-C}\ge(\log_24N)^{-C}$ ✓。$|\log\gamma|\le\log4$；中值定理 $|e^u-1|=e^{\xi}|u|\ge e^{-|u|}|u|\ge|u|/4$ ✓，故 $|n-N|=N|\gamma-1|\ge N|\log\gamma|/4>N/(4(\log_24N)^C)$（严格不等号来自 (a) 的严格号）✓。

**(c)** $\alpha=(p_1,\dots,p_r,\beta)$ 为非零代数数，实对数为定分支；$b=(e(\gamma),1)$，$\max_j|b_j|=\max(\|e(\gamma)\|_\infty,1)$，故 $B=\max(2,\|e(\gamma)\|_\infty)\ge\max(2,\max_j|b_j|)$ ✓；$\Lambda=\log\gamma+\log\beta=\log(\gamma\beta)$，$\Lambda=0$ 迫使 $\beta=\gamma^{-1}\in\Gamma_{\mathcal P}$，矛盾 ✓；常数只依赖 $n=r+1$ 与 $(p_j,\beta)$ ✓。

数值面（§4.3 indep-d）：$\{2,3\},\{2,5\},\{3,5\},\{2,7\}$ 上 $\min_{\|e\|\le B}|\log\gamma|\asymp B^{-1}$（Dirichlet 尺度；经验指数 $0.97\sim1.34$），$\{2,3,5\}$ 上 $\asymp B^{-2}$（指数 $2.2$）；(4) 在 $\mathbb N_{\{2,3\}}\cap[1,2^{160}]$ 上以经验指数 $C=1.07$ 成立；均与 Baker 给出的某个 $C_{\mathcal P}$ 相容（Baker 的常数本身极大，这里只验证没有矛盾）。

### 3.4 引理 3.1（第 232–244 行）

**(a)** $\chi\in\mathcal F_\infty$ 为偶多项式乘 $e^{-\pi t^2}$，$|\chi^{(\ell)}(t)|\le C_\ell e^{-\pi t^2/2}$；$x\ge\delta$ 时 $\sum_nn^\ell e^{-\pi n^2\delta^2/2}<\infty$，导数级数在 $[\delta,\infty)$ 上一致收敛，可逐项求导 ✓。

**(b)（多对数界）** $n\le1/x$：$A_{\mathcal P}(1/x)\le(1+\log_2(1/x))^{|\mathcal P|}=L_x^{|\mathcal P|}$ 项，每项 $\le\|\chi\|_\infty$ ✓。$n>1/x$ 按 $nx\in[2^j,2^{j+1})$ 分组：组内 $n\le2^{j+1}/x$，项数 $\le A_{\mathcal P}(2^{j+1}/x)\le(1+(j+1)+\log_2\frac1x)^{|\mathcal P|}=(j+1+L_x)^{|\mathcal P|}\le(2(j+1)L_x)^{|\mathcal P|}$（$a+b\le2ab$ 对 $a,b\ge1$）✓，每项 $\le\sup_{t\ge2^j}|\chi(t)|$，对 $j$ 的级数因 Gauss 衰减收敛 ✓。$f'$：$\sum_{n\le1/x}n\le x^{-1}A_{\mathcal P}(1/x)$，$\sum_{n>1/x}n|\chi'(nx)|=x^{-1}\sum(nx)|\chi'(nx)|$，同样分组 ✓；$f''$：$\sum_{n\le1/x}n^2\le x^{-2}A_{\mathcal P}(1/x)$ 与 $t^2|\chi''(t)|$ ✓。这里的界比 O3S 引理 3.1(b) 的 $C/x$ 弱一个多对数因子（$|\mathcal P|\ge2$ 时 $\sum_{n\le X,n\in\mathbb N_{\mathcal P}}n\asymp X(\log X)^{|\mathcal P|-1}$），稿件相应改写了引理 3.2，✓。

**(c)** 链式法则 $x\partial_x[\chi(nx)]=(t\partial_t\chi)(nx)$，故 $S$ 与一切膨胀交换，由 (a) 逐项得 $Sf=E_{\mathcal P}(S\chi)$（逐点和与 $L^2$ 和一致）✓。O1 定理 A：$S(i^jh_{2j})=a^\infty_{j-1}i^{j-1}h_{2j-2}+a^\infty_ji^{j+1}h_{2j+2}$，与 $sp^\infty_j\ell_\infty=(a^\infty_jp^\infty_{j+1}+a^\infty_{j-1}p^\infty_{j-1})\ell_\infty$ 对应，故 $U(S\chi)=sU\chi$ ✓；$U(Sf)=\ell_{\mathcal P}sU\chi=sUf$ ✓。$U(S\psi_m)=sp_mL_{\mathsf V}=(a_mp_{m+1}+a_{m-1}p_{m-1})L_{\mathsf V}$（$b_m=0$，O3U 引理 3.1′(b)），两边在 $(0,\infty)$ 上连续，逐点相等 ✓；$D^2=-S^2$ 给 $D^2\psi_n=-a_na_{n+1}\psi_{n+2}-(a_n^2+a_{n-1}^2)\psi_n-a_{n-1}a_{n-2}\psi_{n-2}$，与 O2 (3) 比较得 (5) ✓。**(5) 对一般 $\mathcal P$ 成立的理由**正是：只用半局部系数的定义（三项递推、$b_m=0$）与 $S$ 和膨胀的交换性，不用 $a_m$ 的任何渐近，也不用 $\mathcal P$ 的大小 ✓。

### 3.5 引理 3.2、(7)、引理 3.3（第 246–253 行）

**引理 3.2。** $D^2g=(x^2g')'+g/4$，在 $[\delta,x_0]$ 上两次分部积分得 $[x^2(uf'-u'f)]_\delta^{x_0}$ ✓。$\delta$ 处：$\delta^2|u||f'|\le\delta^2C(1+|\log\delta|)^k\delta^{-1}L_\delta^{|\mathcal P|}$，$\delta^2|u'||f|=\delta|\delta u'||f|$，都 $=O(\delta(1+|\log\delta|)^{k+|\mathcal P|})\to0$ ✓；$D^2f=x^2f''+2xf'+f/4=O(L_x^{|\mathcal P|})$，被积函数多对数增长、在 $(0,x_0]$ 上可积 ✓（$x_0>1$ 时 $[1,x_0]$ 上连续）。

**(7)。** $W^{\mathsf V}f$、$N_{\mathsf V}f$、$f$ 都在 $L^2$ 中，故 $D^2f\in L^2$；$f,g$ 偶、$D^2$ 实系数，$\langle g,D^2f\rangle=2\overline{\int_0^{x_0}\bar uD^2f}$，再用 (6) 于 $\bar u$ ✓。与 O3S 推论 3.2′ 逐字相同，后者不用 $\mathcal P=\{2\}$ ✓。$u\equiv1$ 时 $D^2\bar u=\frac14$，导数部分为 $2\overline{x_0^2f'(x_0)}$ ✓。

**引理 3.3。** 只用 Bessel 不等式与 $f\in\mathcal F^{(M)}_{\mathsf V}$ ✓（与 $\mathcal P$ 无关）。

### 3.6 命题 B、命题 C、注 3.4（第 255–264 行）

**命题 B。** 对每个 $v$（含 $p$：$\overline{(1-p^{-1/2+is})^{-1}}=(1-p^{-1/2-is})^{-1}$）有 $L_v(\frac12+is)=\overline{L_v(\frac12-is)}$，故 $e_m(-s)=(-1)^m\overline{e_m(s)}$，O3S 的推导逐字成立 ✓。数值：本人独立管线 $\max|\mathrm{Im}(i^mb_m)|/\max|b|=2.5\times10^{-14}$（10 个截断点）。

**命题 C。** $(Wb)_m=\sum_nW_{nm}\langle\mathbf 1,\psi_n\rangle=\langle\mathbf 1,W^{\mathsf V}\psi_m\rangle$（$W$ 实对称、有限和），再用 (7)（$u\equiv1$）✓。第二式：$\psi_m'(x_0)=\sum_nn\chi_m'(nx_0)$（引理 3.1(a)），$\int_0^{x_0}\psi_m=\sum_n\int_0^{x_0}\chi_m(nx)dx=\sum_n\frac1n\int_0^{nx_0}\chi_m$（$L^2(0,x_0)\subset L^1(0,x_0)$ 中收敛）✓。数值：本人以 Gram–Cholesky 系数独立核对，相对残差 $2.6\times10^{-11}$（$m\le417$，10 个截断点）。

**注 3.4。** $\langle\mathbf 1_{[-x_0,x_0]},\psi_m\rangle=2\overline{\int_0^{x_0}\psi_m}$，代入 $\chi_m=\sum_jt_{jm}i^jh_{2j}$（$t$、$h$ 实）得第一式 ✓；Plancherel 与 $U\mathbf 1_{[-x_0,x_0]}(s)=\pi^{-1/2}x_0^{1/2-is}/(\frac12-is)$ 得第二式 ✓。$p_m=\sum_jt_{jm}p^\infty_j$ 的正交归一性即 $T^{\mathsf T}GT=I$，$T$ 上三角、对角元为正（首项系数为正），故 $G=(T^{-\mathsf T})(T^{-\mathsf T})^{\mathsf T}$ 是 Cholesky 分解，$L=T^{-\mathsf T}$，$t_{jm}=(L^{-1})_{mj}$ ✓；$G_{ij}=\int p^\infty_ip^\infty_jw=\langle E_{\mathcal P}V_\infty e_i,E_{\mathcal P}V_\infty e_j\rangle$ ✓。由首项系数还得 $a_m=a^\infty_mL_{m+1,m+1}/L_{mm}$（本人独立管线所用）。本人用这一式（第一式，$x$ 图像格和计算 $G$）独立复现作者按第二式算出的全部 $M\le400$ 数据（§4.3 indep-a）。

### 3.7 引理 4.3（第 268–314 行）

**设定。** $y=Nx_*$，$\alpha=\sqrt\pi y(1+i\theta)$，$a/\sqrt\pi=y$，$b=\sqrt\pi\theta y$，$\mu=\pi(1+\theta^2)y^2$，$M=\lceil\mu/(2(1-\epsilon))\rceil$，故 $2M\ge\mu/(1-\epsilon)$、$\pi y^2=\mu/(1+\theta^2)>2(1-\epsilon)(M-1)/(1+\theta^2)$ ✓；$\chi\in\mathcal F^{(M)}_\infty$（只含偶 $n\le2M$）✓。

**尾项。** O3S 引理 4.3 证明中的「尾项的一致界」只用 O3S 引理 4.1(b)（$\sup|h_n'|\le C_1(n+2)^{3/4}$）与 4.2(b)（$n_0=2M\ge\mu/(1-\epsilon)$ 时 $|c_{n_0+l}|^2\le(1-\epsilon)^le^{-\gamma_\epsilon\mu}$），本人重推：$\sum_{n>2M}|c_n|(n+2)^{3/4}\le e^{-\gamma_\epsilon\mu/2}\sum_{l\ge1}(1-\epsilon)^{l/2}(2M+l+2)^{3/4}\le A_\epsilon(2M+3)^{3/4}e^{-\gamma_\epsilon\mu/2}$（$(2M+l+2)\le(2M+3)(1+l)$）✓。它与 $\theta$ 无关、只依赖 $\mu$ 与 $\epsilon$ ✓；$F_\infty\tau$ 系数模相同 ✓；$\mu\asymp N^2$，超多项式小 ✓。（这一步是逐字援用 O3S 引理 4.3 证明的一部分，而 §1.2 说 O3S 引理 4.3「重写」，复用清单未列，见 O3FR-05。）

**(a)** $\theta\in[\frac35,\frac9{10}]$、$|n\xi-\theta y|<r_N$、$r_N<y/10$ ⟹ $n\xi\in(\theta y-r_N,\theta y+r_N)\subset(\frac y2,y)$ ✓，故 $n<y/\xi$，至多 $A_{\mathcal P}(y/\xi)$ 个 $n$；每个 $n$ 去掉 $\theta$ 的一个长 $2r_N/y$ 的区间 ✓；测度 $\le\frac{2r_N}y\sum_\xi A_{\mathcal P}(y/\xi)$，分子为 $\log N$ 的多项式，$y\asymp N$，$\to0$ ✓。阈值条件 $r_N<y/10$ 只依赖 $x_*$，与 $\Xi$ 无关——这一点使注 5.4 能用随 $N$ 增长的 $\Xi_N$ ✓。数值（§4.3 indep-b）：$\Xi=\{1\}$、$\{2,3\}$ 时 $\mathfrak B_N$ 的精确测度在 $N=27,96,1024$ 为 $0.3$（整个区间，$r_N>y/10$），$N=2^{14}$ 为 $0.137$，$2^{18}$ 为 $0.019$，$2^{26}$ 为 $2\times10^{-4}$，$2^{30}$ 已小于 $10^{-4}$——渐近区从 $N\sim10^4$（$M\sim10^8$）才开始。

**(b)** $\|\chi\|^2\le\sum|c_n|^2=1$；$\|E_{\mathcal P}\|=\kappa_{\mathcal P}$；$\Pi_r$ 正交投影 ✓。

**「分离」的定义。** 只约束直接侧：对一切 $n\xi\ne y$，$|n\xi-y|\ge r_N$；Fourier 侧由 $\theta\notin\mathfrak B_N$ 单独保证 ✓。精确命中至多一个（$n=y/\xi$），当且仅当 $y/\xi\in\mathbb N_{\mathcal P}$ ✓。

**(c) 精确项。** $n\chi'(y)=n(\Psi^{\rm ev}_\alpha)'(y)-n\tau'(y)$，$n=y/\xi$，误差 $\le(y/\xi)\delta_N\to0$ ✓。

**(c) 近处（$n\xi<4y$，$n\xi\ne y$）。** $\Psi_\alpha'(x)=(-2\pi(x-y)+2\pi i\theta y)\Psi_\alpha(x)$，$|\Psi_\alpha'(x)|\le2^{1/4}2\pi(|x-y|+y)e^{-\pi(x-y)^2}$ ✓。$t\mapsto(t+y)e^{-\pi t^2}$ 的导数 $e^{-\pi t^2}(1-2\pi t(t+y))$ 在 $t\ge\frac12,y\ge1$ 时 $\le e^{-\pi t^2}(1-\frac32\pi)<0$ ✓，由分离 $t=|n\xi-y|\ge r_N\ge1$，得 $|\Psi_\alpha'(n\xi)|\le2^{1/4}2\pi(r_N+y)e^{-\pi r_N^2}$ ✓。反射项：$|-n\xi-y|=n\xi+y$，$|\Psi_\alpha'(-n\xi)|\le2^{1/4}2\pi(n\xi+2y)e^{-\pi(n\xi+y)^2}\le2^{1/4}12\pi ye^{-\pi y^2}$（$n\xi<4y$）✓。$(\Psi^{\rm ev})'(x)=\frac12(\Psi'(x)-\Psi'(-x))$，故 $|\chi'(n\xi)|\le2^{1/4}\pi((r_N+y)e^{-\pi r_N^2}+6ye^{-\pi y^2})+\delta_N$ ✓。项数 $\le A_{\mathcal P}(4y/\xi)$，权 $n\le4y/\xi$ ✓；$e^{-\pi r_N^2}=e^{-\pi(1+\log_2N)^4}$ 超多项式小 ✓。

**(c) 远处（$n\xi\ge4y$）。** $\chi'\in H_{2M+1}$、$\chi''\in H_{2M+2}$；O3S 引理 4.1(c)：$\|\chi'\|\le(4\pi(2M+\frac12))^{1/2}\le(8\pi(M+1))^{1/2}$，$\|\chi''\|\le(4\pi(2M+\frac32))^{1/2}\|\chi'\|\le8\pi(M+1)$ ✓。4.1(d)(c)，$j=2M+2$：$\|\chi'\|^2_{L^2(z,\infty)}\le(\frac{4M+3}{\pi z^2})^{2M+2}\|\chi'\|^2$，$\|\chi''\|^2_{L^2(z,\infty)}\le(\frac{4M+4}{\pi z^2})^{2M+2}\|\chi''\|^2$，故 $|\chi'(z)|^2\le2(\frac{4M+4}{\pi z^2})^{2M+2}\|\chi'\|\|\chi''\|$ ✓。$\frac{4M+4}{\pi z^2}=\frac{4M+4}{16\pi y^2}(\frac{4y}z)^2<\frac{(4M+4)(1+\theta^2)}{32(1-\epsilon)(M-1)}(\frac{4y}z)^2=\frac{(M+1)(1+\theta^2)}{8(1-\epsilon)(M-1)}(\frac{4y}z)^2$ ✓。$\theta\le\frac9{10}$、$\epsilon\le\frac12$：$\frac{1+\theta^2}{8(1-\epsilon)}\le\frac{1.81}4=0.4525<\frac12$ ✓；$\frac{M+1}{M-1}\cdot\frac{1.81}4\le\frac12$ 当且仅当 $M\ge21$（本人计算），即「$M$ 充分大」一致于 $\theta\in[\frac35,\frac9{10}]$、$\epsilon\in(0,\frac12]$ ✓（网格核对：$y\ge3$ 时实际比值 $\le0.937$）。于是 $|\chi'(z)|\le(2\|\chi'\|\|\chi''\|)^{1/2}2^{-(M+1)}(4y/z)^{2M+2}$。第 $j$ 组 $n\xi\in[2^j4y,2^{j+1}4y)$：项数 $\le A_{\mathcal P}(2^{j+3}y/\xi)$，$n\le2^{j+3}y/\xi$，$(4y/(n\xi))^{2M+2}\le4^{-j(M+1)}$ ✓；对 $j$ 求和以 $j=0$ 项为主，得 $CM^{3/4}2^{-M}\frac y\xi(1+\log_2\frac{8y}\xi)^{|\mathcal P|}\to0$ ✓（$y\asymp\sqrt M$）。

**(c) 链投影。** 引理 1.2 与引理 3.1(a)（$F_\infty\chi\in\mathcal F^{(M)}_\infty$）给 $(\Pi_rf)'(\xi)=\frac12f'(\xi)+\frac{(-1)^r}2(E_{\mathcal P}F_\infty\chi)'(\xi)$ ✓。$F_\infty\Psi_\alpha=\Psi_{-i\alpha}$，$-i\alpha=\sqrt\pi y(\theta-i)$，中心 $\theta y$，$|\Psi'_{-i\alpha}(z)|\le2^{1/4}(2\pi|z-\theta y|+2\pi y)e^{-\pi(z-\theta y)^2}$ ✓。$\theta\notin\mathfrak B_N$ 给对**一切** $n$ 有 $|n\xi-\theta y|\ge r_N$，近处各项与反射项（$|{-n\xi}-\theta y|\ge\frac35y$）都超多项式小 ✓；远处用同一有限张成衰减（$F_\infty\chi\in H_{2M}$，范数同界）✓；尾项 $F_\infty\tau$ 同 $\delta_N$ ✓。Fourier 侧没有精确项，故 $(E_{\mathcal P}F_\infty\chi)'(\xi)\to0$ ✓。所有界只经 $\theta\in[\frac35,\frac9{10}]$ 依赖 $\theta$ ✓（近处界不含 $\theta$；远处界用 $\theta\le\frac9{10}$；反射项用 $\theta\ge\frac35$）。

**(c) 取值。** 精确项 $\le2^{1/4}+\sup|\tau|$；近处 $\le A_{\mathcal P}(4y/\xi)(2^{1/4}e^{-\pi r_N^2}+\ldots)$；远处用 4.1(d)(c) 于 $\chi\in H_{2M}$ ✓。$\varrho_N(\xi)$、$C$ 只依赖 $\xi,x_*,\epsilon,\mathcal P$ ✓。

**(d)** $|\Psi'_\alpha(y)|=2^{1/4}2\pi\theta y$，$|\Psi'_\alpha(-y)|\le2^{1/4}(4\pi y+2\pi\theta y)e^{-4\pi y^2}$，故 $|(\Psi^{\rm ev}_\alpha)'(y)|\ge2^{1/4}\pi y(\theta-(2+\theta)e^{-4\pi y^2})\ge2^{1/4}\pi y(\theta-3e^{-4\pi y^2})$ ✓（网格数值核对无反例）。

**(e)** $\xi=x_*$，$y/\xi=N$，$\iota=1$ ✓。$\frac N4\le n\le4N$：由 (4)，$|nx_*-y|=x_*|n-N|>x_*N/(4(\log_24N)^{C})$；否则 $|nx_*-y|\ge\frac34y$ ✓；两者对大 $N$ 都 $\ge r_N$ ✓。$|(\Pi_rf)'(x_*)|\ge\frac12N|(\Psi^{\rm ev})'(y)|-o(1)\ge\frac12\cdot2^{1/4}\pi\theta y^2x_*^{-1}(1-o(1))-o(1)\ge2^{1/4}\theta(1-\epsilon)(M-1)/((1+\theta^2)x_*)(1-o(1))-o(1)$ ✓。$\theta/(1+\theta^2)$ 在 $[0,1]$ 上递增（导数 $(1-\theta^2)/(1+\theta^2)^2$），在 $\frac35$ 处为 $\frac{0.6}{1.36}=\frac{15}{34}$ ✓。于是任意 $c_0<c_0^*=\frac{15}{34}2^{1/4}(1-\epsilon)/x_*$ 时，$N$ 充分大（阈值与 $\theta$ 无关）有 $|(\Pi_rf)'(x_*)|\ge c_0M$，$|f'(x_*)|\ge2c_0M$ ✓。数值：$\epsilon=\frac15$、$x_*=1$ 时 $c_0^*=0.4197$，实测 $|(\Pi_rf)'|/M=0.448\sim0.473$（§4.3 indep-b）。

**$\theta$ 随 $N$ 重选的合法性。** 引理 4.3 对每个 $N$ 与每个 $\theta\in[\frac35,\frac9{10}]$ 构造一个 $f\in\mathcal F^{(M)}_{\mathsf V}$；(c)(e) 的误差界与阈值都只经区间依赖 $\theta$，所以沿 $N_K$ 取任意 $\theta_K\notin\mathfrak B_{N_K}$ 得到的序列 $f_K$ 满足同样的一致下界，矛盾论证只用 $|\langle g,W^{\mathsf V}\Pi_rf_K\rangle|\to\infty$ 与 $\|\Pi_rf_K\|\le\kappa_{\mathcal P}$，合法 ✓。

**逻辑对照。** $\mathcal P=\varnothing$ 时 $\mathbb N_{\mathcal P}=\{1\}$，只能取 $N=1$，$y=x_*$ 固定，没有放大；主项中的因子 $N$ 恰来自 $E_{\mathcal P}\chi$ 的第 $N$ 个膨胀拷贝，即证明在此处用到 $E_{\mathcal P}\ne1$ ✓；阿基米德情形 $\mathbf 1_{[-\lambda,\lambda]}\in\mathrm{Dom}(W_{\max})$（O1 定理 C），与定理 A(i) 在 $x_0=\lambda$ 处的否定相反，故证明必须用到 $E_{\mathcal P}\ne1$，确实如此 ✓。没有任何一步用到半局部链或半局部基的渐近（只用 $\psi_m=E_{\mathcal P}\chi_m$ 的结构与 $\{\psi_m\}$ 的规范正交性）✓。

### 3.8 定理 A(i)（第 320–324 行）

对偶刻画（O3S §1.1）：$b^{(r)}\in\mathrm{Dom}(\mathfrak J^{(r)}_{\max})$ 当且仅当 $d\mapsto\langle b,Wd\rangle$ 在 $c_{00}\cap\ell^2_r$ 上有界 ✓。$\langle b,Wd\rangle=\sum_m\langle g,\psi_m\rangle\overline{(Wd)_m}=\langle g,V_{\mathcal P}Wd\rangle=\langle g,W^{\mathsf V}V_{\mathcal P}d\rangle$（有限和，$V^*V=I$）✓。$V_{\mathcal P}d=\Pi_rf_K$，$d\in c_{00}\cap\ell^2_r$，$\|d\|\le\kappa_{\mathcal P}$ ✓。由 (7)（$u\equiv1$）：$|\langle g,W^{\mathsf V}\Pi_rf_K\rangle|\ge2x_0^2|(\Pi_rf_K)'(x_0)|-\frac12\sqrt{x_0}\|\Pi_rf_K\|-|c|\|g\|\|\Pi_rf_K\|-\rho^2M_K\varepsilon_{M_K}(g)\|\Pi_rf_K\|$（第二项：$|2\cdot\frac14\int_0^{x_0}f|\le\frac12\sqrt{x_0}\|f\|_{L^2(0,x_0)}$）✓；引理 4.3(e) 给右端 $\ge M_K(2x_0^2c_0-\rho^2\kappa_{\mathcal P}\varepsilon_{M_K}(g))-O(1)\to\infty$ ✓。$N_K=p^K$ 处 $x_0$ 的分离由引理 1.3(b)（即 Baker）给出——$|\mathcal P|\ge2$ 时这一步确实需要（如 $\{2,3\}$ 中 $3^{53}\approx2^{84}$），无法由 $\mathbb N_{\mathcal P}\subset\mathbb N$ 的整数间隙代替（整数间隙只给 $|n-N|\ge1$，而 $r_N\to\infty$）✓。

### 3.9 引理 5.1、5.2（第 326–346 行）

**5.1(a)** $\theta_p\mathbf 1_{[-a,a]}=\mathbf 1_{[-a,a]}-p^{-1}\mathbf 1_{[-pa,pa]}$ ✓，编码 $\gamma X^{e(\gamma)}-p^{-1}(p\gamma)X^{e(\gamma)+e_p}=\gamma X^{e(\gamma)}(1-X_p)$ ✓。编码把基 $\{\mathbf 1_{[-\gamma x_C,\gamma x_C]}\}_\gamma$ 送到 $\{\gamma X^{e(\gamma)}\}$，$e:\Gamma_{\mathcal P}\to\mathbb Z^{\mathcal P}$ 为双射，故线性双射 ✓。**(b)** ✓。**(c)** $\mathcal L=\mathbb C[X^{\pm1}]$ 是多项式环对乘性集 $\{X^e\}$ 的局部化，UFD，单位 $cX^e$；$1-X_p$ 在多项式环中不可约（一次）故素，且不整除任何 $X_q$，在局部化中仍为素元；$1-X_p$ 与 $1-X_q$ 不相伴 ✓；UFD 中两两不相伴的素元之积整除 $\widehat h$ 当且仅当每个都整除 ✓。必要性：$X_p\mapsto1$ 是环同态 ✓；充分性：$X_p^k\widehat h\in\mathcal L_p[X_p]$，除以首一的 $X_p-1$ 的余式为在 $X_p=1$ 的值 $=0$，$X_p^k$ 为单位 ✓。**(d)** $\theta_p$ 只作 $p$ 倍膨胀，保持类；$\theta_{\mathsf V}$ 单射，逐类分解 ✓。
定理 A(ii)(a) 括注「对多项式 $G_C$ 与在多项式环中整除等价」：若 $G=\Pi H$，$H=X^{-e}H_0$（$H_0$ 多项式、不被任何 $X_q$ 整除），则 $X^eG=\Pi H_0$；若 $e_q>0$ 则 $X_q\mid\Pi H_0$，$X_q$ 素且不整除 $\Pi$，矛盾；故 $e\le0$，$H$ 为多项式 ✓。

**基点。** 第 38 行的构造（每个分量取 $\min_{i\in C}e_p(x_i/x_{i_0})$）给出 $q_i\in\mathbb N_{\mathcal P}$ ✓。但括注「换基点只把 $G_C$ 乘以单项式 $\gamma X^{e(\gamma)}$，$\gamma\in\mathbb N_{\mathcal P}$」不准确：两个合格基点之比一般只在 $\Gamma_{\mathcal P}$ 中（例：$C=\{1\}$，基点 $\frac12$ 与 $\frac13$ 都合格，$G$ 分别为 $2X_2$ 与 $3X_3$，比为 $\frac32X_2X_3^{-1}$）；只有与第 38 行的「分量最小」基点比较时 $\gamma\in\mathbb N_{\mathcal P}$。「下列各条不变」仍成立（$\gamma X^{e(\gamma)}$ 是 $\mathcal L$ 的单位；部分矩满足 $\mathfrak m'_C(N)=\mathfrak m_C(N/\gamma)$，$f_0$、$N_K$ 相应平移；比值 $x_{C'}/x_C$ 只差 $\Gamma_{\mathcal P}$ 中的因子，代数／超越不变）。本人以基点 $\frac12$ 的类 $\{1,\frac32\}$（$G=2X_2-2X_3$）数值核对部分矩律，$N=32,54,27,36$ 处实测 $1.0000,0.0000,-1.0000,-3\times10^{-6}$，预言 $1,0,-1,0$（§4.3 indep-c）。见 O3FR-03。

**5.2** $K\ge K_0$ 时 $e_p(q_i)\le K$ 自动成立，$q_i\mid N_K\iff e(q_i)|_{\mathcal P\setminus p}\le f_0$ ✓；$b_f=\sum_{i:e(q_i)|_{\ne p}=f}a_iq_i$，故 $\sum_{q_i\mid N_K}a_iq_i=\sum_{f\le f_0}b_f=b_{f_0}$（极小性）✓。$|\mathcal P|=1$ 时 $B$ 为常数 $G_C(1)$，部分矩即 O3S 的轨道矩 ✓。例：$G=1-X_2$，$p=3$，$B=1-X_2$，$f_0=0$，$\mathfrak m(3^K)=1$，$2\mid N$ 时 $1-1=0$ ✓。

**补充（本人推导，可选建议）。** 由定义，$\mathfrak m_C(N)=x_C\sum_{e\le e(N)}[G_C]_e=x_C\,[G_C\cdot\prod_p(1-X_p)^{-1}]_{e(N)}$（形式幂级数的系数）。于是 $G_C=\Pi H$ 时 $\mathfrak m_C(N)=x_C[H]_{e(N)}$，只在有限个 $N$ 上非零；反之 $\mathfrak m_C$ 有限支撑 ⟺ $G_C/\Pi$ 为多项式 ⟺ $G_C\in(\Pi)$。这把引理 5.1(c) 与引理 5.2 合成一句话的刻画：**$G_C\in(\Pi)$ 当且仅当部分矩只在有限个 $N$ 上非零**；它也说明注 6.1 的「全部部分矩为零」应读作「除 $N=1$ 外为零」（$\theta_{\mathsf V}\xi_j$ 的跳跃编码是常数乘 $\Pi$，$H$ 为常数），见 O3FR-03。§9 [M] 的 $\theta_{\mathsf V}\mathbf 1_I$ 行（预言 $(1-[2\mid N])(1-[3\mid N])=[N=1]$）与此一致。

### 3.10 引理 5.3（第 348–366 行）

逐行重推：对 $K\in H$ 固定 $n_K$，$\gamma_K=N_K/n_K$ ✓。$E_K=\log_2(2N_K\max(1,\beta^{-1}))=K\log_2p+c_1$，$c_1\ge1$，$E_K\ge1$ 递增 ✓。$K\ge K_1$（$r_K/N_K$ 递减且 $\le\frac14$）：$n_K\beta>N_K-r_K\ge\frac34N_K$，$n_K\beta<\frac54N_K$，故 $N_K/(2\beta)\le n_K\le2N_K/\beta$ ✓；$|\beta-\gamma_K|=|n_K\beta-N_K|/n_K<2\beta r_K/N_K\le\beta/2$ ✓；$\|e(\gamma_K)\|_\infty\le\max(\log_2N_K,\log_2n_K)\le E_K$ ✓。

**断言 1.** $\|e(\gamma_K/\gamma_{K'})\|_\infty\le E_K+E_{K'}\le2E_{K'}$，$2E_{K'}\ge2$，引理 1.3(a) 给下界 $(2E_{K'})^{-C}$ ✓。上界：$\gamma_K/\beta=1+t$，$|t|<2r_K/N_K\le\frac12$，$|\log(1+t)|\le2|t|$（$|t|\le\frac12$ 时成立，最坏比在 $t=-\frac12$ 为 $0.693$）✓；$|\log(\gamma_K/\gamma_{K'})|\le|\log(\gamma_K/\beta)|+|\log(\gamma_{K'}/\beta)|<\frac{4r_K}{N_K}+\frac{4r_{K'}}{N_{K'}}\le\frac{8r_K}{N_K}$（单调）✓。于是 $E_{K'}>\frac12(N_K/(8r_K))^{1/C}$，$K'>\Phi(K)$，$\Phi$ 指数增长（$N_K/r_K\ge c'p^K/K^2$）✓。

**断言 2.** $\gamma\ne\beta$，$|\beta-\gamma|<2\beta r_K/N_K\to0$，故同一 $\gamma$ 只对应有限个 $K$ ✓。

**组合论证。** $K_2\ge K_1$ 使 $\Phi(K)>K+1$；任给 $K^*\ge K_2$，取 $K_a\in H$，$K_a\ge K^*$；$K_b:=\max\{K\in H,K\ge K_1:\gamma_K=\gamma_{K_a}\}\ge K_a$；$H$ 中 $>K_b$ 的元其 $\gamma$ 不同于 $\gamma_{K_b}$，由断言 1（$K_1\le K_b<K$）得 $K>\Phi(K_b)>K_b+1$，故 $K_b+1\notin H$ 且 $>K^*$ ✓。论证完整、正确；实际上还证明了更强的结论：$K_2$ 之后 $H$ 由若干「同一 $\gamma$ 的游程」组成，相邻游程之间的间隙按指数增长，$H$ 的密度为零。

**反例尝试（§4.3 indep-e）。** 问题：是否存在 $\beta\notin\Gamma_{\mathcal P}$ 使 $H$ 余有限？引理断言不存在；本人的对抗尝试与之一致：(1) $\beta=\pi,e,\sqrt2,\log3,\frac{1+\sqrt5}2,3^{1/3}$ 时 $H\cap[1,420]\subset[1,15]$；(2) 构造 Liouville 型 $\beta=\gamma(1+\delta)$（$\gamma\in\{\frac23,\frac{32}{27},\frac{256}{243},\frac{2^{19}}{3^{12}},\frac{2^{65}}{3^{41}},\frac{2^{84}}{3^{53}}\}$，$\delta=2^{-60},\dots,2^{-380}$ 量级），$H$ 恰为以 $\gamma$ 为常值的一个长游程，止于 $K\approx-\log_2\delta+2\log_2K$，之后（直到 $K=420$）不再出现——任何单个 $\beta$ 都只能挡住一段有限的高度，下一游程要等到 $\Phi(K_b)$ 之外。没有找到反例；构造不出反例与引理的证明机制一致（下一游程需要 $\gamma'$ 的指数 $\lesssim K$ 而 $|\log(\gamma/\gamma')|\lesssim K^2/2^K$，与 Baker 矛盾）。(3) 两个这样的 $\beta_1=\frac23(1+2^{-200}e)$、$\beta_2=\frac{2^{150}}{3^{90}}(1+2^{-430}\pi)$ **合起来**挡住了 $[1,420]$ 的每个高度——这正是定理 A(ii)(d) 不判定「两个以上超越比值类」的原因（有限版本的演示；余有限的并需要无穷多交替游程的 Liouville 构形，引理 5.3 不排除它），注 6.2 的说明如实。

### 3.11 定理 A(ii)（第 368–390 行）

**(a)** 即引理 5.1(c)(d) ✓。

**(b) 各类点的分离**（阈值 $r_{N_K}$，$N_K=p^K\prod_{q\ne p}q^{(f_0)_q}$，$y_K=N_Kx_C$）：
- *同类 $i\in C$.* $nx_i=nq_ix_C$，$nq_i\in\mathbb N_{\mathcal P}$。$nq_i\ne N_K$ 时 $\gamma=nq_i/N_K\in\Gamma_{\mathcal P}\setminus\{1\}$；$\gamma\in[\frac14,4]$ 时 $nq_i\le4N_K$，$\|e(\gamma)\|_\infty\le\log_2(4N_K)$，这正是引理 1.3(b) 以 $nq_i$ 代 $n$，得 $|nx_i-y_K|=x_C|nq_i-N_K|>x_CN_K/(4(\log_24N_K)^C)$ ✓；$\gamma\notin[\frac14,4]$ 时 $\ge\frac34y_K$ ✓；两者 $\ge r_{N_K}$（大 $K$）✓。
- *代数比值类.* $nx_i=nq_i\beta x_C=\gamma\beta y_K$ ✓（$x_i=q_ix_{C'}$，$x_{C'}=\beta x_C$）。$\gamma\beta\in[\frac14,4]$ 时 $nq_i\le4N_K/\beta$，$\|e(\gamma)\|_\infty\le\max(\log_2(4N_K/\beta),\log_2N_K)=\log_2N_K+O(1)$ ✓；中值定理给 $|nx_i-y_K|=y_K|\gamma\beta-1|\ge y_K|\log(\gamma\beta)|/4$，引理 1.3(c) 给 $>y_K(C\log N_K)^{-C_{\mathcal P,\beta}}/4\ge r_{N_K}$ ✓；否则 $\ge\frac34y_K$ ✓。无精确命中（$\beta\notin\Gamma_{\mathcal P}$）✓。
- *至多一个超越比值类.* $\mathbb N_{\mathcal P}x_i\subset\mathbb N_{\mathcal P}\beta^\dagger x_C$ ✓，$\mathrm{dist}(y_K,\mathbb N_{\mathcal P}x_i)\ge x_C\,\mathrm{dist}(N_K,\mathbb N_{\mathcal P}\beta^\dagger)$ ✓；引理 5.3 的条件：$c=\prod_{q\ne p}q^{(f_0)_q}\in\mathbb N_{\mathcal P}$，$r_K=r_{N_K}/x_C=(1+K\log_2p+\log_2c)^2/x_C=O(K^2)$，$r_K/N_K$ 相邻比 $\to1/p<1$，自某项起递减 ✓；$\beta^\dagger\notin\Gamma_{\mathcal P}$ ✓。得无穷多个 $K$ 使距离 $\ge r_{N_K}$ ✓。其余条件对一切大 $K$ 成立，故有无穷多个 $K\ge K_0$ 使所有 $x_i$ 同时分离 ✓。
- *$|\mathcal P|=1$.* $|p^k\beta-p^K|=p^K|p^{t}-1|$，$t=k-K+\log_p\beta$，$|t|\ge\nu$，$|p^t-1|\ge1-p^{-\nu}$ ✓。

**(10) 的系数与共轭。** $i\in C$、$q_i\mid N_K$：$f_K'(x_i)=(N_K/q_i)(\Psi^{\rm ev}_\alpha)'(y_K)+o(1)$（引理 4.3(c)，$\iota=1\iff y_K/x_i=N_K/q_i\in\mathbb N_{\mathcal P}$）✓；$x_i^2N_K/q_i=q_i^2x_C^2N_K/q_i=q_ix_Cy_K$ ✓；故 $\sum_ia_i\overline{x_i^2(\Pi_rf_K)'(x_i)}=\frac12\overline{y_K(\Psi^{\rm ev})'(y_K)}\,x_C\sum_{q_i\mid N_K}a_iq_i+o(1)=\frac12\mathfrak m_C(N_K)\overline{y_K(\Psi^{\rm ev}_\alpha)'(y_K)}+o(1)$ ✓（$a_i$ 不取共轭，与 (7) 的线性一致；有限个点，各 $o(1)$ 相加仍 $o(1)$）。导数项为 $2\times$ 上式，模 $\ge x_C|b_{f_0}|2^{1/4}\pi\theta_Ky_K^2(1-o(1))$（引理 4.3(d)）✓；其余项：$\frac14\int$ 项 $O(1)$、$c$ 项 $O(1)$、数算子项 $o(M_K)$ ✓；$\pi y_K^2\ge2(1-\epsilon)(M_K-1)/(1+\theta_K^2)$，主项 $\gtrsim M_K$，与 $\le C_g\kappa_{\mathcal P}$ 矛盾 ✓。数值：本人在 $x$ 图像中独立核对 (10) 的直接侧（$\sum_ia_ix_i^2f'(x_i)/(y\,(\Psi^{\rm ev})'(y))=\mathfrak m_C(N)$），包括作者 [M] 之外的组合：基点 $\frac12$ 的类、两个都不被整除且比值为代数数 $\sqrt2$ 的类（在 $x_*=1$、$N=81$ 得 $1.0000$，$N=54$ 得 $0$；在 $x_*=\sqrt2$、$N=32$ 得 $1.41421356=\sqrt2\cdot b_{f_0}$），以及三类 $\{1,\pi,e\}$（$N=81$ 得 $1.0000$；此构形属 (ii)(d)，数值只作演示）（§4.3 indep-c）。

**(c)** 单类：无其它类；双类：任取不被整除的一类为 $C$，其余只一类，比值条件自动成立；全部代数比值：无超越类；$|\mathcal P|=1$：无条件 ✓。逆否即得 ✓。「严格弱于」的例子 $G=1-X_{p_1}$ 由 $g=\theta_{p_1}\mathbf 1_{[-1,1]}$ 实现，单类，(b) 适用 ✓。

**(d)** (b) 的假设的否定（在 $g\notin$ 像，即至少一类不被整除的前提下）恰为「对每个不被整除的类，至少两个其它类的比值为超越数」，且 $|\mathcal P|=1$ 时不出现 ✓——(d) 恰是 (b) 的补，另加 $\theta_{\mathsf V}$ 像本身 ✓。

### 3.12 定理 A(iii)、注 5.4、注 5.5（第 392–417 行）

**(iii)。** $u=E_{\mathcal P}\chi_u$；引理 3.1(b) 给 $u,xu',x^2u''=O(L_x^{|\mathcal P|})$，$D^2u\in L^2(0,x_0)$，引理 3.2 以 $k=|\mathcal P|$ 适用 ✓。由 (7)：$|\langle g,W^{\mathsf V}f\rangle|\ge2x_0^2|u(x_0)||f'(x_0)|-2x_0^2|u'(x_0)||f(x_0)|-2\|D^2u\|_{L^2(0,x_0)}\|f\|-|c|\|g\|\|f\|-\rho^2M\varepsilon_M(g)\|f\|$ ✓；$f=\Pi_rf_K$：$|(\Pi_rf_K)(x_0)|\le C$，$|(\Pi_rf_K)'(x_0)|\ge c_0M_K$ ✓。$\psi_0=E_{\mathcal P}(t_{00}h_0)$，$U(h_0)=2^{-3/4}\pi^{-1/2}\ell_\infty$ 即 $p^\infty_0=2^{-3/4}\pi^{-1/2}$，$t_{00}=p_0/p^\infty_0$，$t_{00}h_0=p_0\cdot2^{3/4}\pi^{1/2}\cdot2^{1/4}e^{-\pi x^2}=2\sqrt\pi p_0e^{-\pi x^2}$ ✓，故 $\psi_0(x)=2\sqrt\pi p_0\sum_ne^{-\pi n^2x^2}>0$ ✓（本人独立管线在 $x=1,0.5,0.3$ 给 $0.0091298798$、$0.1056288201$、$0.2462837368$，与作者 [P] 十位一致）。交换陈述：自伴 $T\supset T_0$ 满足 $P^{\rm seq}T\subset TP^{\rm seq}$ ⟹ $P^{\rm seq}\mathrm{Dom}(T)\subset\mathrm{Dom}(T)\subset\mathrm{Dom}(T_{\max})$，与 $P^{\rm seq}e_0\notin\mathrm{Dom}(T_{\max})$ 矛盾；$\Gamma T_0\Gamma=T_0$ 给 Fourier 共轭的情形；$V_{\mathcal P}\Gamma P^{\rm seq}\Gamma V_{\mathcal P}^*=F_{\mathsf V}P^{\mathsf V}_{x_0}F_{\mathsf V}^{-1}$ 需要 $VV^*=I$（满射，已声明）✓。O3S 的这段论证不用 $\mathcal P=\{2\}$ ✓。

**注 5.4（$\eta_{\mathsf V}$ 传输）。** $\sum_n\mathbf 1_{[-\lambda/n,\lambda/n]}$ 在 $L^2$ 中绝对收敛（范数 $\sqrt{2\lambda/n}$，$\sum n^{-1/2}<\infty$）✓；逐项用 (7)；$(\lambda/n)^2|f'(\lambda/n)|=O(n^{-1}(\log n)^{|\mathcal P|})$ 可和 ✓；$c$ 项与数算子项对 $g_\eta$ 整体处理 ✓。$\Xi_N=\{\lambda/n:n\le N^3\}$ 随 $N$ 增长：(a) 的测度界只需 $r_N<y/10$（与 $\Xi$ 无关），坏集测度 $\le2r_NA_{\mathcal P}(N^3)A_{\mathcal P}(N^4)/y\to0$ ✓。分离：$n'/(Nn)\in[\frac14,4]$ 时 $n'\le4N^4$，指数 $\le\log_2(4N^4)\le4\log_2(4N)$，引理 1.3(a) 给距离 $\ge y(4\log_24N)^{-C}/4\ge r_N$ ✓。$n\le N^3$ 的非精确项：近处 $\sum_{n\le N^3}(\lambda/n)^2A_{\mathcal P}(4Nn)\cdot4Nn\cdot[\text{超多项式小}]\le4\lambda^2N\zeta_{\mathcal P}(1)A_{\mathcal P}(4N^4)[\cdots]\to0$；远处 $\sum_{n\le N^3}C\lambda^2M^{3/4}2^{-M}Nn^{-1}(\log Nn)^{|\mathcal P|}\to0$ ✓（Fourier 侧同理，$\theta\notin\mathfrak B_N$ 对整个 $\Xi_N$）。$n>N^3$：$[0,4y]$ 上 $|\chi'|\le2^{1/4}\pi\cdot6y+\delta_N$（因 $(t+y)e^{-\pi t^2}\le y+1$）✓；尾和 $\sum_{n>X}A_{\mathcal P}(Cn)/n=O((\log X)^{2|\mathcal P|}/X)$（二进分组；数值比值 $0.13\sim1.08$，§4.3 indep-d）✓，总和 $O(y^2(\log N)^{2|\mathcal P|}N^{-3})\to0$ ✓。主项 $\lambda\zeta_{\mathcal P}(1)2^{1/4}\pi\theta y^2$，$\mathcal P=\{2\}$ 时 $\zeta=2$，与 O3S 注 5.3 处置后的常数 $2\lambda\cdot2^{1/4}\pi\theta_*y^2$ 一致 ✓。**簿记**：第 406–407 行把精确项写成对一切 $n$ 求和并等于 $\frac12\lambda\zeta_{\mathcal P}(1)y(\Psi^{\rm ev})'(y)$；但引理 4.3(c) 的近似只对 $n\le N^3$ 使用，$n>N^3$ 的精确项已被第三条的粗界吸收。严格写法是对 $n\le N^3$ 求和，得 $\frac12\lambda y(\Psi^{\rm ev})'(y)\sum_{n\le N^3}n^{-1}=\frac12\lambda\zeta_{\mathcal P}(1)y(\Psi^{\rm ev})'(y)+O(y^2N^{-3}(\log N)^{|\mathcal P|})$，差 $o(1)$，结论不变（O3FR-06）。

**注 5.5。** $\Psi_{-i\alpha}(x)=2^{1/4}\exp(-\pi(x-\theta y)^2-2\pi iyx+i\pi\theta y^2)$，$\Psi_{-i\alpha}(\theta y)=2^{1/4}e^{-i\pi\theta y^2}$，$\Psi'_{-i\alpha}(\theta y)=-2\pi iy\Psi_{-i\alpha}(\theta y)$ ✓；$\Psi_\alpha(y)=2^{1/4}e^{i\pi\theta y^2}$，$\Psi'_\alpha(y)=2\pi i\theta y\Psi_\alpha(y)$ ✓；比 $\frac{n_1\Psi'_{-i\alpha}(\theta y)}{N\Psi'_\alpha(y)}=-\frac{n_1}{\theta N}e^{-2\pi i\theta y^2}=-e^{-2\pi in_1Nx_*^2}$ ✓（$n_1=\theta N$，$\theta y^2=n_1Nx_*^2$）；$x_*=1$ 时 $=-1$，链 0 主项抵消、链 1 加倍 ✓。本人独立核对（§4.3 indep-b）：$x_*=1$（$N=27,\theta=\frac{24}{27}$；$N=48,\theta=\frac{36}{48}$）得 $0.000000/2.000000$；**一般 $x_*$** 的公式也逐位成立：$x_*=0.7$、$N=27$、$n_1=24$ 得 $1.996054/0.125579$（预言 $1.996053/0.125581$），$x_*=0.7$、$N=48$ 得 $1.541026/1.274848$，$x_*=0.9$、$N=32$、$n_1=27$ 得 $0.963507/1.752613$，$(E_{\mathcal P}F_\infty\chi)'/f'$ 与 $-e^{-2\pi in_1Nx_*^2}$ 到 $10^{-6}$ 以内一致。
但第 417 行「$|\mathcal P|\ge2$ 时 $\mathbb N_{\mathcal P}/N$ 在 $\mathbb R_+$ 中渐稠，**必须**对每个 $N$ 重选 $\theta$」言过其实。必要的只是避开 $\theta y$ 落在（或过近于）$\mathbb N_{\mathcal P}\xi$ 的那些 $\theta$；对定理 A(i)(iii)（$\Xi=\{x_0\}$）以及一切只含代数比值类的组合，**固定**一个代数数 $\theta\in[\frac35,\frac9{10}]$、$\theta\notin\Gamma_{\mathcal P}\cdot\{x_{C'}/x_C\}$ 就对一切大 $N$ 有效：$|n\xi-\theta y|=\theta y|\gamma\beta-1|\ge\theta y|\log(\gamma\beta)|/4>\theta y(C\log N)^{-C'}/4\ge r_N$（引理 1.3(c)，$\beta=\xi/(\theta x_*)$ 代数且 $\notin\Gamma_{\mathcal P}$），这与稿件处理直接侧代数比值类的方式完全相同。本人数值：固定 $\theta=1/\sqrt2$ 时 Fourier 侧间隙在 $N=27,48,72,96$ 为 $1.09,1.94,2.91,3.88$（随 $N$ 增长），链分量与 $\frac12f'$ 之比为 $0.978/1.022$、$0.99999/1.00001$、$1.0000000/1.0000000$、$1.0000000/1.0000000$。对每个 $N$ 重选 $\theta$ 是使 Fourier 侧不需要 Diophantine 输入、并能处理超越比值类的**方便手段**，不是必要的（O3FR-01）。

### 3.13 推论 D、注 6.1、6.2、命题 7.1、观察 E、§8（第 419–459 行）

- **D(a)** 定理 A(i) 与注 5.4 ✓。**D(b)** 定理 A(iii)：不存在交换的自伴延拓，(M2) 的 CM22-T1.6(iii) 型唯一性刻画无从谈起 ✓。**D(c)** 「放大判据不能排除的恰是 $\theta_{\mathsf V}$ 像」限定在 (ii)(b) 的范围内，用的是 O3S 处置后的措辞（O3SR-05），✓；$\theta_2\mathbf 1_{[-1,1]}$ 的例子 ✓。**D(d)** (M1) 的向量使链 $r$ 有 $\mathrm{Dom}(\mathfrak J_{\max})\ne\mathrm{Dom}(\mathfrak J_0)$，非 $(0,0)$，由 O3U 引理 3.1′(c)（CLASSIC-JacobiDeficiency）为 $(1,1)$；O3B 引理 D4 的证明只用 O3B (9)、(11)、命题 D1(iii)–(v)、定理 D2(iii)，都在注 5.2 的标架图卡范围内（O3S 推论 D(d) 已审，与 $\mathcal P$ 无关）✓。**D(e)** 转述准确（§2.4）；「更强、无条件」的限定语「在极大定义域层面」保留 ✓；末句出处见 O3FR-05。**D(f)** 比较，不承重；「部分矩是乘积序（整除）下的下集和」✓（$\{i:q_i\mid N\}=\{i:e(q_i)\le e(N)\}$），与 A-MOMENTS-LATTICE note 的「阿基米德全序与乘积序之差」并列，表述准确。
- **注 6.1** 跳跃编码：$\xi_j$ 在 $\lambda$ 处跳跃 $J$ 对应 $\mathbf 1_{[-\lambda,\lambda]}$ 的系数 $-J$；$\theta_p$ 作用后跳跃为 $J$（在 $\lambda$）与 $-p^{-1}J$（在 $p\lambda$），编码 $-J(1-X_p)$ ✓；故编码为 $-J\Pi$ ✓。「全部部分矩为零」不精确：$\mathfrak m(N)=-\lambda J\prod_p(1-[p\mid N])$，在 $N=1$ 处非零；正确说法是「对一切 $N\ne1$ 为零」（一般地，$G_C\in(\Pi)$ 时部分矩只在有限个 $N$ 上非零，§3.9 末）（O3FR-03）。「放大判据不能排除它」作为说明可接受；「$\xi_j$ 不是有限阶跃函数，定理 A 也不判定它」✓。
- **注 6.2** ✓（「稀疏」可读作「密度为零」，与 §3.10 的游程结构一致；Liouville 型多类构形的说明与本人数值演示一致）。
- **命题 7.1** $\langle\theta_{\mathsf V}g,\psi_m\rangle=\langle(E^*)^{-1}g,E\chi_m\rangle=\langle g,\chi_m\rangle$ ✓；$W^{\mathsf V}\psi_m=E(D^2+\rho^2m+c)\chi_m$（$D$ 与膨胀交换）✓；$(D^2+c+\rho^2m)\chi_m=W^\infty\chi_m+\rho^2(m-N_\infty)\chi_m$ ✓；$T=V_\infty^*E_{\mathcal P}^{-1}V_{\mathcal P}$（$(T)_{jm}=\langle\chi_m,i^jh_{2j}\rangle=t_{jm}$）✓，$\|T^{\mathsf T}\|=\|T\|\le\|E_{\mathcal P}^{-1}\|$ ✓；$T^{\mathsf T}$ 下三角，分量为有限和 ✓；$W^\infty b^\infty\in\ell^2$（O1 定理 C）、$T^{\mathsf T}$ 有界，故 $\rho^2>0$ 时 $b_\theta\in\mathrm{Dom}$ ⟺ $[N,T^{\mathsf T}]b^\infty\in\ell^2$ ✓。数值：本人以 Gram–Cholesky 的 $T$ 核对 $T^{\mathsf T}b^\infty=V_{\mathcal P}^*\theta_{\mathsf V}\mathbf 1_{[-1,1]}$ 到 $1.0\times10^{-15}$，第二个恒等式残差 $2.9\times10^{-10}$（$m<417$）。
- **观察 E** 标 `NUM`、不承重 ✓；数字见 §4.2。「数值强烈提示……但不是证明」✓。
- **§8** ✓（只作解释，不承重）。

### 3.14 路线比较、Q 检验、§10 模板、范围与提示词合规

**路线。** audit_one（Baker 间隙放大，选择）：输入、域条件、损失、断点与证明一致 ✓。audit_two（对 $\theta$ 求二阶矩的相位去相关）：本人核对其机制在原则上可行（未作完整证明）——各膨胀拷贝在导数泛函中的相对相位为 $e^{2\pi i\theta y d}$，对 $\theta$ 在长 $\asymp1$ 的区间上平均，$|d|\gg1/y$ 的交叉项衰减，对角和 $\ge$ 主项平方，同类拷贝间距 $\ge x_C$（整数间隙），配合 Paley–Zygmund 型论证可得正测度的好 $\theta$；稿件把它列为「适用、未执行」并说明与 audit_one 的适用范围互不包含，判断诚实 ✓。audit_three、audit_four 的阻断理由 ✓（audit_four 注明「数值证据支持的判断」）。audit_five 解释性 ✓。audit_six（Friedrichs）：$\langle W^{\mathsf V}f,f\rangle=-\|Sf\|^2+\rho^2\langle N_{\mathsf V}f,f\rangle+c\|f\|^2$（$S$ 在 $\mathcal F_{\mathsf V}$ 上对称、$D^2=-S^2$）✓，$\|Sf_N\|\ge\|S\chi_N\|/\|E^{-1}\|\asymp M_N$，数算子部分 $\le\rho^2M_N\|f_N\|^2$，$\|f_N\|\ge\|\chi_N\|/\|E^{-1}\|\to$ 正常数，故 $\langle Wf,f\rangle/\|f\|^2\to-\infty$，不下有界 ✓；这一论证在本稿内自足，不再借 O3S 所用的 C-PRIME2 记录（那只对 $\{2\}$）✓。
**遗漏的一条路线。** O3S 注 6.2 与 O3S §10「建议下一项研究任务」两处都点名了间隙问题的另一出路「**或改用更窄的波包**」。本稿路线表既未列出也未排除它。这条路线机制不同（以局部化代替 Diophantine 间隙或相位平均）：取宽 $\sigma_N\to0$（如 $\sigma_N\asymp y^{-1/2}$）的压缩相干态，仍在 $\mathcal F^{(M)}_\infty$、$M\asymp y^2$ 之内；同类拷贝的整数间隙 $|n-N|x_C\ge x_C\gg\sigma_N$、有理比值类的间隙 $\ge x_C/b$ 即足以压掉近拷贝，不需要 Baker；Fourier 侧是反压缩的宽波包，振幅 $\asymp\sigma_N^{1/2}$，多对数个拷贝的贡献相对主项（$\asymp\sigma_N^{-1/2}$）为 $O(\sigma_N\,\mathrm{polylog})\to0$，甚至不需要坏集。代价：需要压缩态在 Hermite 基下的新的尾界（O3S 引理 4.2 只对相干态）；无理代数比值类与超越比值类仍需要 Diophantine 输入或引理 5.3 型论证。因此「适用路线不足三条，原因即此」（第 206 行）的说明不完整（O3FR-04）。这不影响所选路线与任何结论。

**Q 检验。** Q-CONTROL：逻辑对照准确（§3.7 末）；数值对照的各项与输出一致（§4.2）；「$|\mathcal P|=1$ 时……Fourier 侧坏集为空集附近的有限集」（第 215 行）措辞不清：$|\mathcal P|=1$ 时对固定 $\Xi$，$\mathfrak B_N$ 至多是 $|\Xi|$ 个长 $2r_N/y$ 的区间之并（$\Xi=\{x_*\}$ 时大 $N$ 为空集），「退化为 O3S 的证明」只是大意（O3S 用固定 $\theta_*$ 与 $y/2$ 的间隙），并入 O3FR-05。Q-INDEP ✓（§3.7 末）。Q-CIRCULAR ✓（候选由截断直接定义，检验函数显式，$\theta$ 的选取规则显式，不以延拓为前提）。Q-EQUIVARIANT ✓（$E_{\mathcal P}$、$\theta_{\mathsf V}$ 是谱侧乘子，与 $\Gamma_{\mathcal P}$-膨胀的乘子 $t^{-1/2}t^{is}$ 交换；编码下乘 $X_p$ 对应以 $p$ 膨胀）。

**§10 模板（替代路线库 §8）。** 原目标及量词、断点与最强严格结论、障碍类型（严格／条件／数值／猜测）、路线 audit_one/audit_two（关键引理、输入、损失、是否换对象、已检验到哪步、下一步；audit_two 写明与 audit_one 的机制差异）、audit_three–audit_six（排除理由）、本次记录选择依据、实际完成的证明及位置、最小断点、原目标是否结清（否）、建议下一项研究任务——各项俱全 ✓；可直接发送的提示词按 Library 惯例留待处置文件 §5（冻结时尚不存在，属流程正常）。

**范围与状态。** 第 16 行范围与第 74、540 行状态准确：O3 `partially_proved`，UNVER-C-PROLATE-REALIZATION `OPEN`，子问题 (i) 覆盖不变；实际链的亏指数与图卡仍以 $(\mathrm S^0)$／$(\mathrm S)$ 为条件（O3B 推论 8.1、O3U 推论 8.1(a)）✓；$\sigma\ne\frac12$ 不处理（O3B (M4)、04-ROUTE-C 第 384 行）✓。

### 3.15 对 O3S、O3U、O3B、O2、O1 的引用对照（含「逐字适用」的逐项核对）

| 稿件位置 | 引用 | 原文 | 结论 |
|---|---|---|---|
| 第 80、93 行 | O3S §1.1（对偶刻画、酉性论证） | O3S 第 46、56 行 | 逐字适用：只用 $T_{\max}=T_0^*$ 的形式刻画与 $w\le\kappa^2|\ell_\infty|^2$ ✓ |
| 第 105、110 行 | O3S 引理 1.1、1.2 | O3S 第 61–68 行 | 只用偶性、$E$ 单射、奇偶性 ✓ |
| 第 244 行 | O3S 引理 3.1(c) | O3S 第 167 行 | 只用 $S$ 与膨胀交换、O1 定理 A、三项递推 ✓ |
| 第 247–251 行 | O3S (5)、推论 3.2′ (6) | O3S 第 169–179 行 | 只需 $0$ 处多对数界，稿件已改 ✓ |
| 第 253 行 | O3S 引理 3.3 | O3S 第 181–185 行 | 与 $\mathcal P$ 无关 ✓ |
| 第 255、260 行 | O3S 命题 B、C | O3S 第 187–195 行 | 只用 $L_v$ 的实性、(6) ✓ |
| 第 262 行 | O3S 注 3.5 | O3S 第 199–201 行 | ✓（§1.2 误列为注 3.4，O3FR-05） |
| 第 268 行 | O3S 引理 4.1、4.2 | O3S 第 207–220 行 | Hermite／相干态的初等性质，与 $\mathcal P$ 无关 ✓ |
| 第 282 行 | O3S 引理 4.3 证明的「尾项的一致界」 | O3S 第 236–238 行 | 与 $\theta$、$\mathcal P$ 无关 ✓（复用清单未列，O3FR-05） |
| 第 288、307 行 | O3S 引理 4.3(a)、(b) | O3S 第 234、242 行 | ✓ |
| 第 398 行 | O3S 定理 A(iii) 的交换论证 | O3S 第 282 行 | 只用 $V$ 酉与 $\Gamma T_0\Gamma=T_0$ ✓ |
| 第 427 行 | O3S 推论 D(d) | O3S 第 294 行 | ✓ |
| 第 428 行 | O3S 推论 D(e)「两种交换概念」 | O3S 第 294 行只有限定语 | 区分写在 O3S 复核 §3.12，引用对象不准（O3FR-05） |
| 第 445 行 | O3S 命题 7.1 | O3S 第 304–308 行 | 只用 $\theta=(E^*)^{-1}$、(4)、$D$ 与膨胀交换 ✓ |
| 第 31、80、138 行 | O3U (1)(2)、引理 3.1′、推论 8.1(a) | O3U 第 36–47、116–120、452–457 行 | ✓ |
| 第 31、59、139、427 行 | O3B §1.1、引理 D4、注 5.2、§8.2、推论 8.1、引理 7.1(f) | O3B 第 37–39、243、217、374–381、370–372、289 行 | ✓ |
| 第 31、140 行 | O2 (3)、引理 3.1 | O2 第 36–39、101–116 行 | 只用 $a_m>0$、$b_m=0$，对任意实 $\rho^2,c$ ✓ |
| 第 89、141、396 行 | O1 定理 A、命题 E、(8)、定理 C、§4.1 (12)–(14) | O1 第 60–80、138–157 行 | ✓ |

O3S 中依赖 $\mathcal P=\{2\}$ 特殊性的步骤——近处拷贝距离 $\ge y/2$（O3S 第 244 行）、链投影中 $\nu=\min(\theta_*-\frac12,1-\theta_*)$ 的自动避让（第 253 行）、定理 A(ii) 的 $\Theta_{\rm bad}$ 有限与轨道矩的逆向刻画（第 267–276 行）、远处拷贝的指数和 $\sum_k2^k4^{-(k-K-2)(M+1)}$（第 250 行）——本稿都没有声称逐字复用，而是在引理 4.3、§5 中重写（引理 1.3、坏集 $\mathfrak B_N$、$A_{\mathcal P}$ 计数、引理 5.1–5.3）✓。没有发现把 $\mathcal P=\{2\}$ 的论证不加说明地搬到 $|\mathcal P|\ge2$ 的地方。

## §4 证据

### 4.1 原样复跑

作者脚本复制到 `reviewer-scratch/rerun/`（sha256 `791ad492…5b24ad`，与要求一致），以 `python3 -I route-c-o3-fpt-check.py > route-c-o3-fpt-check.rerun.out.txt` 运行：退出码 0，墙钟 97.2 s（「约 1.5 分钟」✓），输出 sha256 `f611f0736c59b19e3622518d00602b68a681d8dae3d8bfe2b0bab3fb7e98c093`，与库内 `route-c-o3-fpt-check.out.txt` 逐字节相同（`cmp`）。stderr 只有一条 numpy `RuntimeWarning: divide by zero`（脚本 [A] 组对 $n=0$ 除以 $\sqrt n$，被 `np.max` 的窗口切片排除，不影响 stdout）。脚本只用 numpy；$x$ 图像部分（[K][M]）只用 Hermite 递推，不用谱数据 ✓。

### 4.2 §9 表、注 4.4 与观察 E 的逐项比对

| 稿件 | 输出 | 结论 |
|---|---|---|
| [C] $3.3\times10^{-15}$；$594.50,603.56,609.38,613.53$；$2.575,2.590,2.592$ | 同 | ✓ |
| [A] $\{2\}$：$0.6779,0.6669,0.6600$；$\{2,3\}$：$1.3186,1.3782,1.3165$；主频 $1.2871,1.8546,2.4810,0.7896$，另 $0.5676=\Omega_{4/3}$、$0.2350=\Omega_{9/8}$ | 同 | 数字 ✓；但 $\{2,3\}$ 的三个数是按 $\sqrt{n+1}$ 归一化（脚本第 185 行；$\{2\}$ 在第 150 行除 $\sqrt n$），稿件称「同一量」（$/\sqrt n$）。本人独立值：$[100,300)$ 上 $/\sqrt n$ 为 $1.3210$，$/\sqrt{n+1}$ 为 $1.3186$（O3FR-02） |
| [R] $1.6\times10^{-15}$；$4.2\times10^{-13}$ | 同 | ✓ |
| [I] $4.5\times10^{-14}$ | 同 | ✓ |
| [D] $0.778,0.862,0.881,0.921$；$1.192,1.272,1.318,1.387$ | 同 | ✓ |
| [S] $0.55\sim4.95$；$/x_0$：$1.47\sim2.26$ | 最小 $0.546$、最大 $4.946$；$/x_0$ 最小 $1.466$、最大 $2.260$ | ✓；「三个 $M$ 上稳定」偏宽（$x_0=2$：$2.932\to3.408$，$x_0=3$：$4.421\to4.946$），可写「不衰减」 |
| [O] 七组 $/M^{5/4}$ 的区间与像的 $0.426,0.301,0.201$、$/M^{3/4}=8.52,8.51,8.03$ | 逐组相符（如 $\theta_2$：$1.335,1.314,1.360$） | ✓ |
| [O3] $1.83\sim1.93$；$1.67\sim1.78$；$1.90,0.99,0.73$ | $1.832,1.859,1.931$；$1.776,1.667,1.707$；$1.898,0.994,0.725$ | ✓ |
| [N] $0.1266,\dots,0.0473$ | 同 | ✓ |
| [P] 一致到 $10^{-10}$ | 打印 10 位小数一致 | ✓ |
| [K] 相对差 $\le5.6\times10^{-12}$（$N\ge27$；$N=18$ 时 $3.1\times10^{-6}$）；$0.9218/0.9221$ 等四对；链分量 $1.0000/1.0000$；对照 $0.0000/2.0000$ | 同 | ✓；作者的 $10^{-12}$ 量级是 float64 噪声底：本人 mpmath 计算 $N=48,72,96$ 时真实相对差为 $10^{-27}$ 量级，$N=27$ 时为 $4.7\times10^{-13}$（来自距离 3 的近拷贝 $e^{-9\pi}$） |
| [M] $1,0,0,1$；$0,0,1,0$；$0,0,0,0$；$1.000000$、$1.000000$ | 同 | ✓ |
| [B] $1.35\times10^{-2}$、$2.09\times10^{-3}$（来自 $3^{53}$ 与 $2^{84}$）；$\ge0.179$ | 四段最小相对间隙 $1.346\times10^{-2},2.086\times10^{-3}\times3$；乘积最小 $0.179$ | ✓（括注只解释第二个数；第一个来自 $3^{12}$ 与 $2^{19}$） |
| 注 4.4：相对差 $\le5.6\times10^{-12}$；$|f'|/M$ 与预言一致到 $3\times10^{-4}$；链分量各半到 $10^{-6}$ | $N=27$：$0.9218/0.9221$；链分量的判据 `abs(ch-1)<1e-6` 通过 | 数字 ✓；「$\theta$ 按坏集外的最大间隙规则选取」不准确：这些 $N$ 处 $\mathfrak B_N$ 是整个区间（O3FR-02） |
| 观察 E（第 448–451 行）与 §0 第 64 行 | [TH]、[O]、[O3] 行 | ✓ |

### 4.3 独立核验脚本（与作者脚本不共享代码）

全部以 `python3 -I` 在草稿区运行；输出文件见 §4.4。

- **indep-a `rev_indep_a_gram.py`（Gram–Cholesky，$x$ 图像格和；130 s）。** 用 §3.6 的第一式：$G_{ij}=\int p^\infty_ip^\infty_jw=\zeta_{\mathcal P}(1)(-1)^{(i-j)/2}[\delta_{ij}+2\sum_{\gamma>1}(a_\gamma b_\gamma)^{-1/2}\mathcal D_{ij}(\gamma)]$（$i\equiv j$），$\mathcal D_{ij}(\gamma)=\int h_{2i}(\gamma^{1/2}t)h_{2j}(\gamma^{-1/2}t)dt$ 以 $Q=841$ 点 Gauss–Hermite 精确求积（自写 Golub–Welsch＋Newton、Christoffel 权、带对数重标的归一 Hermite 递推），$\Gamma_{\{2,3\}}$ 截断到 2668 个 $\gamma$（与 1767 个的粗截断相比 $\max|G-G'|=1.1\times10^{-10}$）；前向 Cholesky 给 $t_{jm}=(L^{-1})_{mj}$、$a_m=a^\infty_mL_{m+1,m+1}/L_{mm}$；$b^{(x_0)}_m=2\sum_jt_{jm}(-i)^j\sum_n\frac1n\int_0^{nx_0}h_{2j}$，积分由 Hermite 三项关系（O1 (14) 的积分形式）递推。自检：$\mathcal D(1/\gamma)=\mathcal D(\gamma)^{\mathsf T}$、$\mathcal D_{ji}=(-1)^{i+j}\mathcal D_{ij}$、$\mathcal D_{00}=(\cosh\log\gamma)^{-1/2}$、$\mathcal D(1)=I$ 到 $10^{-15}$；$G$ 的谱 $[0.174,48.75]\subset[\prod(1+p^{-1/2})^{-2},\kappa^2]=[0.138,65.26]$。**结果**：$\{2\}$ 的 [A] 第一窗口 $0.6779$ ✓；$\{2,3\}$ 的 [A] 见上表；命题 B $2.5\times10^{-14}$；命题 C $2.6\times10^{-11}$（$m\le417$，10 个截断点）；命题 7.1 两式 $1.0\times10^{-15}$、$2.9\times10^{-10}$；在 $M=400$ 处**逐位复现**作者的 [S] 七个数（$0.546,0.964,1.243,1.681,2.299,2.932,4.421$）、[O] 八个数（$1.335,1.249,2.670,3.747,10.754,2.847,4.925,0.426/8.516$）、[TH] 第一块（$9.51/17.65$、$9.53/18.00$）、[N] 四个数、[D] 四个数、[P] 三个数（十位）。增长率：$M=100,200,400$ 上各组 $/M^{5/4}$ 不衰减、$\theta_{\mathsf V}$ 像 $/M^{5/4}$ 由 $1.42$ 降到 $0.43$ 而 $/M^{3/4}$ 为 $14.2,10.6,8.5$，与命题 C 及定理 A(ii) 的预言一致。
- **indep-b `rev_indep_b_xpicture.py`（引理 4.3 的检验函数，mpmath 30 位，无重标技巧；402 s，含 indep-c）。** 系数 $c_n(\alpha)$ 与 $h_n$ 都在 mpmath 中递推，$f'(\xi)=\sum_nn\chi'(n\xi)$（$n\xi\le5y$；$>4y$ 的项实测为 0）。**结果**：$N=27,48,72,96$、$x_*=1$、$\epsilon=\frac15$，$\theta$ 取「使 $\theta N$ 到 $\mathbb N_{\mathcal P}$ 距离最大」（$N=27,72$ 与作者同值，$N=48,96$ 得更好的 $0.875$、$0.900$）：$|f'/\text{主项}-1|=4.7\times10^{-13},1.7\times10^{-27},4.2\times10^{-28},6.4\times10^{-27}$；$|f'|/M=0.92183,0.94289,0.93280,0.94611$，预言 $0.92210,0.94295,0.93281,0.94611$；链分量各半到 $10^{-8}$；$|(\Pi_rf)'|/M\ge0.448>c_0^*=0.4197$；$|f(1)|=0.5946$（有界）。固定代数 $\theta=1/\sqrt2$：见 §3.12（Fourier 间隙随 $N$ 增长，$N\ge72$ 时链分量各半到 $10^{-8}$）。对照：§3.12（$x_*=1,0.7,0.9$ 都与注 5.5 的公式逐位一致）。坏集精确测度：§3.7(a)。
- **indep-c（同一脚本）部分矩律。** 作者 [M] 之外的组合：$\theta_2\mathbf 1_I$（$N=27$：$1$；$N=64$：$6\times10^{-32}$）；基点 $\frac12$ 的类 $\mathbf 1_{[1]}-\frac23\mathbf 1_{[3/2]}$（$G=2X_2-2X_3$，预言 $[2\mid N]-[3\mid N]$）：$N=32,54,27,36$ 得 $0.999999997,\ 6\times10^{-17},\ -1.00000023,\ -3.1\times10^{-6}$（$N=36$ 时 $y=18$，尚在前渐近区）；双类 $(\mathbf 1_{[1]}-\frac12\mathbf 1_{[2]})+(\mathbf 1_{[\sqrt2]}-\frac13\mathbf 1_{[3\sqrt2]})$：$x_*=1$，$N=81$ 得 $1.0$，$N=54$ 得 $7\times10^{-26}$；$x_*=\sqrt2$，$N=32$ 得 $1.41421356$（预言 $\sqrt2$）；三类 $\{1,\pi,e\}$：$N=81$ 得 $1.0$。全部与 $\mathfrak m_C(N)$ 一致。
- **indep-d `rev_indep_d_constants.py`（常数与不等式；4 s）。** §3.1、§3.3、§3.7 所引：$\theta/(1+\theta^2)$ 在 $[\frac35,\frac9{10}]$ 的最小值 $0.441176470588=\frac{15}{34}$ 且单调；$\frac{1+\theta^2}{8(1-\epsilon)}\le0.4525$；$\frac{M+1}{M-1}\cdot\frac{1.81}4\le\frac12\iff M\ge21$；$(t+y)e^{-\pi t^2}$ 的单调性；$|\log(1+t)|\le2|t|$；$|e^u-1|\ge|u|/4$；引理 4.3(d)；$A_{\mathcal P}(X)\le(1+\log_2X)^{|\mathcal P|}$（四个 $\mathcal P$，$X\le2^{49}$）；$\kappa_{\mathcal P}$、$\zeta_{\mathcal P}(1)$、$\sup|\ell_{\mathcal P}^{-1}|\le\prod(1+p^{-1/2})$；注 5.4 的尾和；远处因子 $\le0.937$（$y\ge3$）。引理 1.3 型间隙：见 §3.3。全部成立。
- **indep-e `rev_indep_e_lemma53.py`（引理 5.3 的数值对抗；15 s）。** 见 §3.10：没有找到使 $H$ 余有限的 $\beta$；单个 Liouville 型 $\beta$ 只挡住一段有限高度；两个合起来可挡住 $[1,420]$，与 (ii)(d) 的未判定说明一致。

数值与稿件的任何严格陈述都没有矛盾。

### 4.4 复核人文件清单（`/home/user/work/o3e-review/reviewer-scratch/`）

| 文件 | sha256 | 说明 |
|---|---|---|
| `rev_check_inputs.py` | `4a585545…44619c1e` | 哈希、zip／MANIFEST、excerpts 与索引、91-SOURCES、sonin-weak-form、04-ROUTE-C 逐字比对 |
| `rev_check_inputs.out.txt` | `7c5510a8…39126b14` | 其输出 |
| `rev_check_snapshot.py` | `020da29d…e71886aa` | 轮前快照与 library 比对 |
| `rev_check_snapshot.out.txt` | `6cb799a3…89bad35d` | 其输出 |
| `rerun/route-c-o3-fpt-check.py` | `791ad492…5a5b24ad` | 作者脚本副本 |
| `rerun/route-c-o3-fpt-check.rerun.out.txt` | `f611f073…7e98c093` | 复跑输出（与库内逐字节相同） |
| `rerun/rerun.elapsed.txt` | `ac8b2b45…d6cd5fea` | 墙钟 |
| `rev_indep_a_gram.py` | `96ef2498…1d40271f` | indep-a |
| `rev_indep_a_gram.out.txt` | `fdd64d06…c34c5104` | 其输出 |
| `rev_indep_b_xpicture.py` | `70dcca24…2ea04583` | indep-b、indep-c |
| `rev_indep_b_xpicture.out.txt` | `a126e4c8…9a28a4cc` | 其输出 |
| `rev_indep_d_constants.py` | `dcc14f11…14a97b57` | indep-d |
| `rev_indep_d_constants.out.txt` | `82873acd…3c9601e8` | 其输出 |
| `rev_indep_e_lemma53.py` | `f80cb5ec…49c232ef` | indep-e |
| `rev_indep_e_lemma53.out.txt` | `e7f8b6a4…7d3c5c59` | 其输出 |
| `route-c/reviews/route-c-o3-fpt-adversarial-review.md` | （见最终回复） | 本报告 |

## §5 逐条发现

没有 BLOCKER，没有 MAJOR。六条 MINOR、一条可选。全部不影响任何定理、引理、命题、推论的结论。

### O3FR-01（MINOR）注 5.5 的「必须对每个 $N$ 重选 $\theta$」言过其实

**位置：** 第 417 行末句（「$|\mathcal P|\ge2$ 时 $\mathbb N_{\mathcal P}/N$ 在 $\mathbb R_+$ 中渐稠，必须对每个 $N$ 重选 $\theta$」）；相关的第 12、50 行表述准确，不在此列。

**问题：** 注 5.5 证明的是「避开 $\theta N\in\mathbb N_{\mathcal P}$ 是必要的」（一条链的主项可以完全抵消），这一点正确，本人在 $x_*=1,0.7,0.9$ 三种情形逐位核对了比值 $-e^{-2\pi in_1Nx_*^2}$（§3.12）。但「必须对每个 $N$ 重选 $\theta$」作为数学断言不成立：对定理 A(i)(iii)（$\Xi=\{x_0\}$）以及只含代数比值类的组合，固定一个代数数 $\theta\in[\frac35,\frac9{10}]$、$\theta\notin\Gamma_{\mathcal P}\cdot\{x_{C'}/x_C\}$，由引理 1.3(c) 即得 $|n\xi-\theta y|\ge\theta y|\log(\gamma\beta)|/4>\theta y(C\log N)^{-C'}/4\ge r_N$ 对一切大 $N$ 成立——与稿件处理直接侧代数比值类的方式相同。本人数值：固定 $\theta=1/\sqrt2$ 时 Fourier 侧间隙在 $N=27,48,72,96$ 为 $1.09,1.94,2.91,3.88$，$N\ge72$ 时链分量与 $\frac12f'$ 之比到 $10^{-8}$ 为 1（§4.3 indep-b）。

**为何是问题：** 正文中的数学断言应与可证内容一致；读者可能误以为 Fourier 侧必须用测度论证、不能用 Diophantine 输入。重选 $\theta$ 是使 Fourier 侧不需要 Diophantine 输入、并能处理超越比值类的方便手段，不是必要的。

**建议的最小修改：** 末句改为「$|\mathcal P|\ge2$ 时 $\mathbb N_{\mathcal P}/N$ 在 $\mathbb R_+$ 中渐稠，固定的 $\theta$ 不能像 O3S 那样自动避开；本文件对每个 $N$ 在坏集外重选 $\theta$（只需计数与测度）。对单个跳点或只含代数比值类的组合，也可固定一个代数数 $\theta\notin\Gamma_{\mathcal P}\cdot\{x_{C'}/x_C\}$ 并用引理 1.3(c)。」

### O3FR-02（MINOR）注 4.4 与 §9 [A] 的两处数值陈述与脚本不符

**位置：** 第 316 行（注 4.4「$\theta$ 按坏集外的最大间隙规则选取」）；第 474 行（§9 [A]「$\mathcal P=\{2,3\}$ 的同一量……$1.3186,1.3782,1.3165$」）；作者脚本第 28 行文档串与第 185 行。

**问题：**
1. 注 4.4 的 $N\in\{27,48,72,96\}$ 处 $r_N=(1+\log_2N)^2\approx33\sim58$，而 $y/10=2.7\sim9.6$，引理 4.3(a) 的前提 $r_N<y/10$ 不成立；本人逐区间计算 $\Xi=\{1\}$ 时 $\mathfrak B_N$ 的精确测度，$N=27,96,1024$ 都是 $0.3$，即整个 $[\frac35,\frac9{10}]$（$N=2^{14}$ 才降到 $0.137$）。所以「坏集外」的 $\theta$ 在这些 $N$ 处不存在；脚本实际用的是最大间隙规则（直接侧间隙 $3\sim12$、Fourier 侧 $2\sim5$，都远小于 $r_N$，近拷贝只是因 Gauss 宽度 $O(1)$ 而可忽略）。数值演示的是放大机制，不是引理 4.3 渐近区中的情形。
2. 脚本对 $\{2\}$ 按 $\sqrt n$ 归一化（第 150 行），对 $\{2,3\}$ 按 $\sqrt{n+1}$ 归一化（第 185 行），输出标签两者都写 `/sqrt n`，稿件称「同一量」。本人独立计算 $[100,300)$ 上：$/\sqrt n$ 为 $1.3210$，$/\sqrt{n+1}$ 为 $1.3186$（与作者一致）。

**为何是问题：** §9 的数值虽不承重，但正文的数值陈述应与脚本实际计算一致；第 1 项还可能让读者误以为数值检验了引理 4.3 的分离阈值。

**建议的最小修改：** 注 4.4 改为「$\theta$ 按最大间隙规则选取（这些 $N$ 远在引理 4.3 的渐近区之前：$r_N>y/10$，$\mathfrak B_N$ 覆盖整个区间；数值中近拷贝的间距为 $2\sim12$，因 Gauss 宽度为 $O(1)$ 而可忽略）」，脚本文档串同步；§9 [A] 注明「$\{2,3\}$ 一栏按 $\sqrt{n+1}$ 归一化（按 $\sqrt n$ 第一窗口为 $1.3210$）」，或把脚本改为 $\sqrt n$ 后重跑（证据文件改动须另行登记）。

### O3FR-03（MINOR）基点变换的因子与注 6.1 的「全部部分矩为零」两处不精确

**位置：** 第 38 行括注（「换基点只把 $G_C$ 乘以单项式 $\gamma X^{e(\gamma)}$，$\gamma\in\mathbb N_{\mathcal P}$」）；第 431 行（注 6.1「故按跳跃数据计算的全部部分矩为零」）。

**问题：**
1. 两个合格基点（使一切 $q_i\in\mathbb N_{\mathcal P}$）之比一般只在 $\Gamma_{\mathcal P}$ 中：$C=\{1\}$ 时基点 $\frac12$、$\frac13$ 都合格，$G$ 分别为 $2X_2$、$3X_3$，比为 $\frac32X_2X_3^{-1}$。只有与第 38 行的「分量最小」基点相比时 $\gamma\in\mathbb N_{\mathcal P}$。「下列各条不变」仍成立（$\gamma X^{e(\gamma)}$ 是 Laurent 环的单位；部分矩 $\mathfrak m'_C(N)=\mathfrak m_C(N/\gamma)$；比值的代数性不变）。
2. $\theta_{\mathsf V}\xi_j$ 的跳跃编码为 $-\xi_j(\lambda^+)\Pi$（基点 $\lambda$），其部分矩 $\mathfrak m(N)=-\lambda\xi_j(\lambda^+)\prod_p(1-[p\mid N])$ 在 $N=1$ 处非零。一般地，$\mathfrak m_C(N)=x_C[G_C\prod_p(1-X_p)^{-1}]_{e(N)}$，$G_C=\Pi H$ 时 $\mathfrak m_C(N)=x_C[H]_{e(N)}$，只在有限个 $N$ 上非零（§3.9 末）。

**为何是问题：** 量词不准确；放大论证只用大 $N$，结论不受影响。

**建议的最小修改：** 第 38 行改为「$\gamma\in\Gamma_{\mathcal P}$（与上述分量最小的基点相比时 $\gamma\in\mathbb N_{\mathcal P}$）」；第 431 行改为「故按跳跃数据计算的部分矩除 $N=1$ 外全为零（一般地，被 $\Pi$ 整除的类的部分矩只在有限个 $N$ 上非零）」。可选：在引理 5.2 后加一句「部分矩是形式幂级数 $G_C/\Pi$ 的系数，$G_C\in(\Pi)$ 当且仅当它们只在有限个 $N$ 上非零」。

### O3FR-04（MINOR）路线比较遗漏前一轮点名的「更窄波包」路线

**位置：** 第 197–208 行（路线表与第 206 行「适用路线不足三条，原因即此」）；§10 第 508–528 行。

**问题：** O3S 注 6.2 与 O3S §10「建议下一项研究任务」两处都写明近拷贝分离的出路是「Baker 型下界（CLASSIC-BakerLinearForms）**或改用更窄的波包**」。本稿的路线表既未列出、也未排除后者。它的机制与 audit_one（Diophantine 间隙）、audit_two（相位平均）都不同：取宽 $\sigma_N\to0$（如 $\sigma_N\asymp y^{-1/2}$）的压缩相干态，仍在 $\mathcal F^{(M)}_\infty$、$M\asymp y^2$ 之内；同类拷贝的整数间隙 $|n-N|x_C\ge x_C$ 与有理比值类的间隙 $\ge x_C/b$ 已足以压掉近拷贝，不需要 Baker；Fourier 侧是反压缩的宽波包，振幅 $\asymp\sigma_N^{1/2}$，多对数个拷贝相对主项（$\asymp\sigma_N^{-1/2}$）只贡献 $O(\sigma_N\,\mathrm{polylog})$，连坏集都不需要。其准确输入是压缩态在 Hermite 基下的尾界（O3S 引理 4.2 只对相干态，需新证）；损失是无理代数比值与超越比值类仍需 Diophantine 输入或引理 5.3 型论证。共同执行规则要求「适用路线较少时说明原因」，第 206 行的说明因此不完整。

**为何是问题：** 本次记录提示词与共同执行规则对路线比较有明确要求，且该路线是上一轮明确传下的；不影响所选路线与任何结论（本次记录提示词本身指向 Baker 间隙）。

**建议的最小修改：** 路线表加一行「audit_seven：更窄（压缩）波包｜以局部化代替间隙｜压缩态的 Hermite 尾界（需新证）｜同 audit_one｜无理比值类仍需 Diophantine 输入｜未执行；可在 $|\mathcal P|\ge2$ 的单类与有理比值情形绕开 Baker」，第 206 行与 §10 相应改为三条适用路线（或说明为何不计入）。

### O3FR-05（MINOR）复用清单、引用与几处措辞

**位置与问题：**
1. 第 128–137 行（§1.2）：把 O3S **注 3.4**（阿基米德对照）列为逐字复用，但全文没有用它；实际复用的 O3S **注 3.5**（第 262 行）未列。第 137 行说 O3S 引理 4.3 在本文件中「重写」，而第 282 行逐字援用「O3S 引理 4.3 证明中的『尾项的一致界』」，这一步不在 §1.2 清单与 §1.4 的 O3S 行中。O3S 推论 D(d)(e) 的论证（第 427、428 行用到）在 §1.4 列出、§1.2 未列。
2. 第 428 行「两种交换概念的区分同 O3S 推论 D(e)」：O3S 推论 D(e) 本身只有限定语「在极大定义域层面」，两种交换概念（A-NO-COMMUTATION 引理 C 的核／分布意义）的明确区分在 O3S 完整复核报告 §3.12 与 O3SI-04。
3. 第 215 行 Q-CONTROL「$|\mathcal P|=1$ 时证明退化为 O3S 的证明：……Fourier 侧坏集为空集附近的有限集」：「空集附近的有限集」不是有意义的描述；$|\mathcal P|=1$、固定 $\Xi$ 时 $\mathfrak B_N$ 至多是 $|\Xi|$ 个长 $2r_N/y$ 的区间之并（$\Xi=\{x_*\}$ 时大 $N$ 为空），且本稿的证明与 O3S 并不逐字相同（O3S 用固定 $\theta_*$ 与 $y/2$ 的间隙）。
4. 第 69 行「$\theta_{\mathsf V}$ 像的定义域归属（命题 7.1 把它归结为 $[N,T^{\mathsf T}]b^\infty\in\ell^2$）」与第 497 行「$\theta_{\mathsf V}$ 像的定义域归属（观察 E，数值否定）」：这一归结与数值都只对阿基米德规范下的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 成立（命题 7.1 的归结要用 $W^\infty b^\infty\in\ell^2$，即 O1 定理 C，需 $\rho^2=8\pi\lambda^2$；对其它像元或 $\rho^2\ne8\pi\lambda^2$，第一项 $T^{\mathsf T}W^\infty V_\infty^*g$ 一般不在 $\ell^2$，归结式不同）；第 444、535 行写得准确。（O3S §10 有同样的字句，O3SI-05 已把推论 D(c)、§8 的数值提示限于 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$。）
5. 第 14 行「部分矩……恰好补上这一差距」与第 42 行「差额由部分矩排除」未带范围限定；排除只在 (ii)(b) 的范围内成立（(ii)(d) 的组合不在内）。

**为何是问题：** §1.2、§1.4 的作用正是给出准确承载；Q 检验与 §0 的措辞应与严格内容一致。全部不承重。

**建议的最小修改：** 1 §1.2 把「注 3.4（阿基米德对照）」改为「注 3.5（系数表示）」，加「引理 4.3 证明中的尾项一致界」「推论 D(d)(e) 的论证」，§1.4 的 O3S 行补后者之一；2 第 428 行改为「两种交换概念的区分见 O3S 推论 D(e) 的限定语（其含义在 O3S 完整复核 §3.12 中说明）」或直接写出一句；3 第 215 行改为「$|\mathcal P|=1$ 时间隙由 $p^{\mathbb Z}$ 的离散性自动成立，$\mathfrak B_N$ 至多是 $|\Xi|$ 个长 $2r_N/y$ 的区间之并，证明与 O3S 的结构相同」；4 第 69、497 行限定为「$\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$（阿基米德规范）的定义域归属」；5 第 14、42 行补「（在 (ii)(b) 的范围内）」。

### O3FR-06（MINOR）注 5.4 精确项的求和范围

**位置：** 第 406–407 行。

**问题：** 精确项写成对一切 $n\in\mathbb N_{\mathcal P}$ 求和并等于 $\frac12\lambda\zeta_{\mathcal P}(1)y(\Psi^{\rm ev}_\alpha)'(y)$；但引理 4.3(c) 的近似只对 $\xi=\lambda/n$、$n\le N^3$ 使用，$n>N^3$ 的精确项已被第 410 行的粗界吸收（「近处部分」包含精确命中）。严格写法是对 $n\le N^3$ 求和，得 $\frac12\lambda y(\Psi^{\rm ev})'(y)\sum_{n\le N^3}n^{-1}=\frac12\lambda\zeta_{\mathcal P}(1)y(\Psi^{\rm ev})'(y)+O(y^2N^{-3}(\log N)^{|\mathcal P|})$，差为 $o(1)$。

**为何是问题：** 证明中的等式应与所用估计的范围一致；按字面读，$n>N^3$ 的精确项被计了两次（一次在主项，一次在粗界）。结论不受影响。

**建议的最小修改：** 第 406–407 行改为「对 $n\le N^3$，点 $n'\lambda/n$ 中 $n'=Nn$ 落在 $y$ 上，合计 $\frac12\lambda y(\Psi^{\rm ev}_\alpha)'(y)\sum_{n\le N^3}n^{-1}=\frac12\lambda\zeta_{\mathcal P}(1)y(\Psi^{\rm ev}_\alpha)'(y)+o(1)$；$n>N^3$ 的精确项含在下一条的粗界中」。

### O3FR-07（可选）几处可改进的表述与可补的数值

1. §9 [S]「三个 $M$ 上稳定」可改为「不衰减」（$x_0=2$：$2.932\to3.408$；$x_0=3$：$4.421\to4.946$）；§9 [B] 的括注只解释第二个数，第一个 $1.35\times10^{-2}$ 来自 $3^{12}$ 与 $2^{19}$。
2. 注 5.5 的一般 $x_*$ 公式可补数值（本人：$x_*=0.7$、$N=27$、$n_1=24$ 时两链为 $1.99605/0.12558$，$x_*=0.9$、$N=32$、$n_1=27$ 时 $0.96351/1.75261$，与 $|1\mp e^{-2\pi in_1Nx_*^2}|$ 逐位一致）。
3. (ii)(d) 的缩小：除 audit_two 外，还可利用 $|\mathcal P|\ge2$ 时更多的高度族——只要 $[G_C/\Pi]_{e(N)}\ne0$，任何 $N$ 都给非零部分矩（例如改变 $N_K=p^Kc$ 中的 $c$，或在多个 $p$ 之间切换），本人的 (e4) 演示中两个 Liouville 型类对 $N_K=2^K$ 挡住了 $[1,420]$，但对 $N_K=3^K$ 第一类（$\gamma=\frac23$）根本不构成障碍。这只作下一步的建议。
4. audit_six 一格中「$S\chi_N$ 的主部为 $-i\,x\cdot2\pi i\theta y\,\Psi^{\rm ev}_\alpha$」只在 $x>0$ 一侧准确（$x<0$ 一侧符号相反），范数估计不受影响；可写「范数约 $2\pi\theta y^2$（$\Psi_\alpha'\approx2\pi i\theta y\Psi_\alpha$ 于 $x\approx y$）」。

## §6 结论与对后续的建议（只作建议，不改稿）

### 6.1 认可的已证范围

在 $(\mathrm B_{\mathcal P})$（一切有限 $\mathcal P\ne\varnothing$、$\sigma=\frac12$、一切 $\lambda>0$、任意实 $(\rho^2,c)$）下，以下结论的证明完整、正确，输入合规：
- 字典 (1)(2)、引理 1.1、1.2、$V_{\mathcal P}$ 的酉性；引理 1.3（由 CLASSIC-BakerLinearForms，前提逐项满足）；
- 引理 3.1–3.3、(5)–(7)、命题 B、命题 C、注 3.4 的两种系数表示；
- 引理 4.3（坏集测度、分离、近处／远处／链投影／取值的各项估计、常数 $\frac{1.81}4<\frac12$ 与 $c_0^*=\frac{15}{34}2^{1/4}(1-\epsilon)/x_*$，对 $\theta\in[\frac35,\frac9{10}]$ 一致）；
- 定理 A(i)；引理 5.1、5.2、5.3；定理 A(ii)(a)(b)(c)（(d) 恰为 (b) 的补）；定理 A(iii) 及交换陈述；
- 注 5.4（$\eta_{\mathsf V}$ 传输，簿记见 O3FR-06）、注 5.5 的相位计算；推论 D(a)–(f)；命题 7.1。

### 6.2 未证范围（稿件如实列出，复核同意）

$\theta_{\mathsf V}$ 像的定义域归属（观察 E 只是 `NUM`）；$|\mathcal P|\ge2$ 时每个不被整除的类都有两个以上超越比值类的组合（(ii)(d)；本人数值演示两个 Liouville 型类可挡住长的有限高度段，引理 5.3 不排除无穷交替的构形）；$\sigma\ne\frac12$；(M1) 的其它来源；(M3)、(M4)；实际链的亏指数（以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件）。

### 6.3 对 O3 状态的意见

O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i) 的覆盖不变。稿件这三处表述准确。本复核结论为 PASS（BLOCKER 0／MAJOR 0）；文字处置后是否登记为本地 reviewed、是否安排最终增量复核，按 Library 惯例由处置人决定（若处置只改文字、不改数学与证据，可不再做实质性增量复核；若按 O3FR-02 改脚本重跑，证据文件的改动应另行登记）。

### 6.4 建议

1. 按 §5 作文字处置：O3FR-01（注 5.5 末句）、O3FR-02（注 4.4 与 §9 [A]）、O3FR-03（基点因子与注 6.1）、O3FR-04（补「更窄波包」路线或说明）、O3FR-05（复用清单、引用与五处措辞）、O3FR-06（注 5.4 的求和范围）；O3FR-07 视需要采纳。
2. 下一步（与稿件 §10 一致）：(θ) 严格判定 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 的定义域归属，或回到子问题 (i) 的输入 $(\mathrm S_{\mathcal P,\sigma})$。若继续缩小 (ii)(d)，除 audit_two 外可先试：(a) 利用一切使 $[G_C/\Pi]_{e(N)}\ne0$ 的高度 $N$（不限于 $p^K\cdot c$ 一族），在多个 $p$ 之间切换；(b) 压缩波包（O3FR-04；需先证压缩态在 Hermite 基下的尾界），按本人的估计它在单类与有理比值情形可绕开 Baker、并使 Fourier 侧不需坏集。
