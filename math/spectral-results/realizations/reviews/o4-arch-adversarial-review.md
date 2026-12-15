# O4-ARCH-FINITE-SECTIONS 完整独立对抗复核报告

被审本地子命题：O4-ARCH-FINITE-SECTIONS（Route C 计划 O4 的阿基米德部分：原有限截断 $E_NWE_N$ 的预解行为，$\mathcal P=\varnothing$、主要情形 $\sigma=\frac12$、一切 $\lambda>0$）。正式基线 audit_twenty_seven 不变；本报告只做复核，不修改被审文件，不开始新研究。

## 0. 被审对象、哈希、复核方式与操作边界

**被审对象。** 冻结稿 `/home/user/work/o4-review/full-review-2/proof.md`（286 行，64 749 字节），实测 sha256 `92ec14942b5a0901838031cb67b31a81dd0a9f88c8b527be3657b7854c2f7797`，与要求一致；它与 `library/proofs/route-c-o4-archimedean-finite-sections.md`、`library/evidence/route-c-o4-arch-audited-draft.md` 逐字节相同（`cmp`）。下文「第 N 行」指冻结稿的行号。

**前一复核实例的中断与本复核人对其草稿的使用。** 此前一位复核实例做同一任务，写出报告前因容器重启终止。其草稿区以只读副本 `prior-reviewer-scratch/` 提供：两个核对脚本（`check_prior.py`、`check_inputs.py`）、八个独立核验脚本（`indep1`–`indep8`）、作者脚本的一次复跑，以及各自的输出；没有报告正文。本复核人的处理方式如下。
1. 把这十个脚本复制到本复核人草稿区，逐行审读。两个核对脚本原把根目录写作 `/home/user/work/o4-review/full-review`，本复核人只把这个路径改为本人专属副本 `full-review-2`；它在每个脚本中出现两次（docstring 一处、`ROOT` 赋值一处），`diff` 只有这两行。八个独立脚本不读任何文件，未作任何改动。
2. 全部以 `python3 -I` 在本复核人草稿区复跑。十个脚本的输出都与前一实例的输出逐字节相同；核对脚本的输出不含路径，故改路径后输出也不变。
3. 在报告中凡采用这些脚本的结果，都注明「由前一复核实例编写，本复核人审读并复跑」。另外本复核人自己新写了一个与作者脚本、也与前一实例脚本都不共享代码的脚本 `rev2_own_checks.py`（§4.3）。
4. 全部数学核对、判断、发现分级与本报告的文字都是本复核人自己的；前一实例没有留下任何判断性文字可供采用。

**复核方式。**
1. 哈希与输入：冻结稿与两份副本；轮前快照清单与 library 快照；zip 与解包、内部 MANIFEST.json；excerpts JSON 中 14 条记录、91-SOURCES 的两个 CLASSIC 行、weight-variation.md §5（第 99–126 行）与 §7、04-ROUTE-C 第 384 行；稿件 §1.2、§1.4 的状态、ref、转述与承重标注（§2）。
2. 逐条手推每个严格结论，并逐处对照 O1、O2、O3U、O3B 原文的式号、引理／定理编号、步骤与量词（§3；引用对照表见 §3.14）。
3. O4 模板（`records/local-materials.md`「O4：原有限截断的预解行为」）、主计划 O4 行（`route-c/route-c-plan.md` 第 116 行）、替代路线库 §7（O-E、O-F、O-G）与 §8 模板，以及本次记录提示词（O3B 处置 §5.1 所载）的逐项核对；Q 检验（§3.12–§3.13）。
4. 证据：作者脚本原样复跑并逐字节比对，§9 表逐项比对；九个与作者脚本不共享代码的独立核验脚本（八个由前一实例编写、本复核人审读复跑，一个本复核人自写）（§4）。

**操作边界（已遵守）。** 只在 `/home/user/work/o4-review/reviewer-scratch-2/` 写文件；未写 `/home/user/RH`、未写工作区其它任何位置（包括 `reviewer-scratch/`）；未做任何 git 操作；未运行 session_open.py；未联网；未分配 rev；未改正式语料；所有 Python 均以 `python3 -I` 运行（numpy 2.5.3、sympy 1.14.0、mpmath 1.3.0；环境无 scipy）。本报告不引用、也不依赖任何未经直读的文献；用到的经典事实只有 91-SOURCES 清单条目与 00-PROTOCOL-WRITE「背景与外部定理的界线」所列背景（谱定理、Fubini、von Neumann 扩张理论、Hilbert 空间基本性质等）。本任务只有本复核人一位，未派生其它代理。

## 1. 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 8／可选 1。**

全部严格结论都已逐步手推核对，结论成立：引理 3.1–3.4、定理 A、定理 B (i)–(iv)、推论 B′、命题 C1–C4、引理 6.1、§7、命题 D 与推论 D1、D2。对 O1、O2、O3U、O3B 的引用，在式号、编号、步骤与量词上都实质准确，没有扩大使用。以下几个关键环节逐一核对过：

- 规范相位换算的方向与符号：$T^{(r),\rm can}_\vartheta=T^{(r)}_{\vartheta+\Theta_\infty}$，与 O3B 命题 D3(c)(d) 一致；
- 两链的指标偏差：$|n_r(N)+1-N/2|\le1$；
- 引理 3.3 中速率的来源：显式图卡的 (K5) 余项恰为 $z\mathfrak n_j$；
- 定理 A 的常数与 $\delta$ 无关；
- 定理 B(ii) 的计数论证；
- 命题 C4(b) 的凸性论证与 C4(c) 的谱平均。

**承重输入。** 没有 `NUM`、`OPEN`、`THM-COND` 记录或猜想 6.2 进入任何严格证明。S-FINITESECTION-FLOW 没有被用作反证；原截断的不收敛由定理 B(iv) 独立证明。实际 $\mathcal P\ne\varnothing$ 的结论标为 `THM-COND`。全文不使用 Friedrichs 延拓。新末端、选定子列与平均都另列，不替代原序列。

**证据。** 作者脚本复跑的输出与库内逐字节一致；§9 表的数字全部对得上。九个独立脚本（八个由前一复核实例编写、本复核人审读并复跑，一个本复核人自写）从不同方法确认了全部关键关系，其中包括：
- 原指标上的直接求解；
- 不用图卡的 Weyl 圆拟合与规范参数（最小二乘）；
- 直接用幂迭代计算算子范数振荡；
- 对约 2000 个 $N$ 扫描定理 B(ii) 的下界，最小值与渐近常数 $2^{1/4}/(w_*|p|)$ 吻合；
- 60 位精度的极限点对照。

**八条 MINOR 都不影响任何定理：**
- O4R-01：命题 C2 括注中的规范形式漏了 $+\frac\pi2$。这是一个错误的等价写法，按它选长会得到错误的极限；主条件与证明正确。
- O4R-02：引理 3.4(e) 中 Möbius 矩阵的符号笔误；C4(c) 中 $T^{(0)}_0$ 的记号歧义。
- O4R-03：$z\mapsto\beta(P(z))$ 的局部有界性未写出（一行可补）；引理 6.1 应为 Banach 空间。
- O4R-04：「与相位选取无关」只在规范相位（或差为 $O(n^{-1/2})$ 的相位）下保持速率。
- O4R-05：命题 C3 末句的条件性在 §1.4、§10 的分类中未单列。
- O4R-06：「适用路线至少三种」把不适用于阿基米德链的 audit_eight 也算在内。
- O4R-07：若干记录转述与引用不精确。
- O4R-08：§9 的四处证据描述，即 [A]「不增」、[T]「趋于 0」、[L] 的读数是舍入噪声，以及两个未记录的数字。

O4 记为 `partially_proved` 是恰当的（§6）。

## 2. 哈希与输入核对

### 2.1 哈希与快照

| 项目 | 结果 |
|---|---|
| 冻结稿 sha256 | `92ec1494…7797`，一致；与 library 中两份副本逐字节相同 |
| `route-c-o4-arch-prior-artifacts.json`（415 条） | 与 library 快照逐条比对：0 差异、0 缺失。快照共 422 个文件，比清单只多出本次记录 7 个 O4 文件：`route-c/proofs/route-c-o4-archimedean-finite-sections.md` 与 `evidence/route-c-o4-arch-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, prior-artifacts.json, prior-metadata.json}` |
| 被复用的已审文件 | O1 `114b4979…`、O2 `3bed2e43…`、O3U `091d1b7b…`、O3B `dca338b2…`，以及 `route-c/route-c-plan.md`、`route-c/route-c-alternatives.md`、`records/local-materials.md`、`route-c/route-c-progress.json`、`README.md`、`route-c/proofs/README.md`，全部与清单一致 |
| `NCG-RH-audit_twenty_seven.zip` | sha256 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`，与要求一致 |
| input-corpus 与内部 MANIFEST.json | 2468 条的 sha256 与大小全部一致；无清单外文件；zip 的 2469 个成员（含 MANIFEST.json 本身）与解包逐字节相同 |
| `records/audit_thirty/records.jsonl` | sha256 `27860187…9fa5`，与 excerpts JSON 记载的 `index_sha256` 一致；excerpts 记载的 `zip_sha256` 也一致 |
| `git-head.txt`、`git-status.txt` | HEAD `da86ba1b…`；status 显示 O1–O4 的 Library 文件均为未跟踪的本地新增，与「只写 Library、不提交」的约束一致 |

（上表的机械核对由前一复核实例编写的 `check_prior.py`、`check_inputs.py` 完成，本复核人审读并复跑；另用 `sha256sum`、`cmp` 手工复核了冻结稿、zip 与作者脚本。）

### 2.2 输入记录逐字核对

- excerpts JSON 的 14 条记录（C-ARCH-JACOBI、CM22-T1.6、CM22-L1.1、CM22-L1.3、S-HERMITE-DEFICIENCY、S-FINITESECTION-FLOW、S-TRUNC-EXACT、S-CONST-NOT-QUANTIZED、S-CONST-WSA、S-LCO-SPECTRAL-FLOW、A-TAIL-FLOOR、A-CHAIN-BOUNDARY-PHASE、A-PR-ARCHIMEDEAN、UNVER-C-PROLATE-REALIZATION）在 `records/audit_thirty/records.jsonl` 中各恰有一份，逐键逐字相同；`missing_records` 为空。
- 91-SOURCES 的 CLASSIC-HermiteOscillator（第 189 行）与 CLASSIC-JacobiDeficiency（第 190 行）逐字相同。
- weight-variation.md §5（第 99–126 行）逐字相同；§7（第 145–151 行）逐字相同，唯一差别是原文件末尾的换行符未收入摘录；04-ROUTE-C 第 384 行逐字相同。
- 14 条记录的状态：THM 九条（C-ARCH-JACOBI、CM22-T1.6、CM22-L1.1、CM22-L1.3、S-HERMITE-DEFICIENCY、S-TRUNC-EXACT、S-LCO-SPECTRAL-FLOW、A-TAIL-FLOOR、A-PR-ARCHIMEDEAN）；`NUM` 两条（S-FINITESECTION-FLOW、A-CHAIN-BOUNDARY-PHASE）；`THM-COND` 一条（S-CONST-NOT-QUANTIZED）；`OPEN` 两条（S-CONST-WSA、UNVER-C-PROLATE-REALIZATION）。稿件 §1.4 表中的状态与这些原文全部一致。

### 2.3 承重核对

承重的只有以下几类，均合规：
- 本地 reviewed 的 O1、O2、O3U、O3B（逐处见 §3）；
- C-ARCH-JACOBI（THM）；
- CLASSIC-JacobiDeficiency（经 O2、O3B）；
- 背景事实：紧预解自伴算子的谱定理、闭算子与 Riemann 积分交换、Cauchy–Schwarz、Riemann 和、Tonelli／Fubini（命题 C4、引理 6.1），均在 00-PROTOCOL-WRITE 的背景界线之内。

特别核对的几点：
- 没有任何 `NUM`、`OPEN`、`THM-COND` 记录或 O3B 猜想 6.2 进入严格结论的证明。猜想 6.2 只出现在推论 B′(ii)、§7 的子列部分与命题 C3 的最后一句（均写作「以猜想 6.2 为条件」或「在猜想 6.2 下」）、§9 [T] 与 §10。命题 C3 这一处的分类问题见 O4R-05。
- S-FINITESECTION-FLOW（`NUM`）没有被用作反证：原截断的不收敛由定理 B(iv) 独立证明，该记录只在 §0 第 7 条、§1.2、注 5.1、§10 作对照。
- S-CONST-WSA（`OPEN`）、S-CONST-NOT-QUANTIZED（`THM-COND`）、A-CHAIN-BOUNDARY-PHASE（`NUM`）都不承重。
- UNVER-C-PROLATE-REALIZATION 子问题 (iii) 的引文与记录 concl 逐字一致（「对选定的自伴实现，截断 $E_NWE_N$ 的强预解收敛与余项」），并被正确地标为「目标，不是输入」。
- 实际 $\mathcal P\ne\varnothing$ 的结论（推论 D1、D2）以 $(\mathrm S_{\mathcal P,\sigma})$ 或 $(\mathrm S^0_{\mathcal P,\sigma})$ 为显式条件，标 `THM-COND`。

### 2.4 转述核对

以下转述与原文一致：
- S-FINITESECTION-FLOW 的对象是「2M 态偶扇区截断」（hyp），即 $v_{\max}=4M$、Hermite 指标 $n\le4M-2$ 的偶函数；在 O1 的 $Ve_m=i^mh_{2m}$ 下正是 $E_N$，$N=2M-1$。extension-flow.md §9 所用矩阵元 $d_n=-\frac{n^2+n+1}2+4\pi\lambda^2(n+\frac12)-\frac14$、$e_k=\frac14\sqrt{(n+1)\cdots(n+4)}$ 是 $W_\lambda$ 的精确矩阵元。本复核人手算核对了它们与 O1 (5) 的 $W_{m,m}$、$-W_{m,m+2}$ 的对应（$n=2m$），所以该记录的截断就是压缩 $E_NWE_N$（含边界项），不是朴素截断。注 5.1 的 $N=2M-1$ 与 $\sqrt{\kappa N/2}=4\lambda\sqrt{\pi M}+O(M^{-1/2})$ 正确。两链在 $N=2M-1$ 时都截到链指标 $M-1$，Dirichlet 条件落在链指标 $M$ 上，这与 A-CHAIN-BOUNDARY-PHASE 的 $\Psi_M=4\lambda\sqrt{\pi M}+\cdots$（$M$ 为链指标）是同一个 $M$。
- S-CONST-WSA 结论句「the Hermite finite sections do not converge to $W_{sa}$」；S-CONST-NOT-QUANTIZED 的 THM-COND 状态与 hyp。
- S-LCO-SPECTRAL-FLOW 结论 (3) 的 $\Theta'=\lVert\varphi\rVert^2/\rho^2$。
- S-TRUNC-EXACT 是相空间面积的精确计算。
- A-TAIL-FLOOR 引理 3.2 的地板 $\sqrt{\tau_N}$，$\tau_N\asymp N^{-1/2}$，故为 $N^{-1/4}$；引理 3.1 的截断二次型边界项。
- weight-variation.md §5 的压缩恒等式与「后一对边界项不能删除，$W$ 同理」（第 57 行的引文只改了排版）。

以下几处转述或出处不够精确（都不承重），合并为 O4R-07：
- A-PR-ARCHIMEDEAN（THM）本身只给 WKB 角 $\theta_m=2\sqrt P\,m^{-1/2}+\cdots$。显式的相位 $4\lambda\sqrt{\pi M}$ 写在 A-PR-ARCHIMEDEAN-WKB 推论 4.1（`THM-COND`）与 A-CHAIN-BOUNDARY-PHASE 的 hyp 中。第 56、83、189 行说「A-PR-ARCHIMEDEAN（THM）的 $4\lambda\sqrt{\pi M}$ 规范」，是由 $t_1=2\sqrt P$ 求和得到的读法。
- 第 53 行把 O3U 定理 B′ 概括为「$C_\pi^2<2\pi\lambda^2$ 两链极限圆」，漏了 B′(i) 的条件 $c_*\eta<\frac14$（特别地 $\eta=0$）。
- 第 73 行把 O1 命题 F 与承重项并列；它只在 §9 [T][K] 的 $\kappa_m$ 计算中用到。
- 推论 D1 只需 O3U 推论 8.1(b) 的弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$，写成 $(\mathrm S_{\mathcal P,\sigma})$ 是更强的假设，结论无误。

### 2.5 主计划、模板与本次记录提示词

- 主计划 O4 行（`route-c/route-c-plan.md` 第 116 行）：「定义压缩预解的嵌入，证明强预解收敛及余项，或严格证明原截断不收敛。匹配边界的新截断、子列或平均各自另列，不替代原问题」。
- O4 模板（`records/local-materials.md` 第 164 行）：「S-FINITESECTION-FLOW 是 NUM，不能作反证；……新末端边界、选子列和预解平均都另列，不替代原序列。可先完成阿基米德子范围，明确一般参数仍需哪些输入」。
- 本次记录提示词（O3B 处置 §5.1）。

三者的逐项核对见 §3.12；结论是全部满足，只有一处路线计数的措辞问题（O4R-06）。

## 3. 逐条数学核对（要点与手推）

### 3.1 预解嵌入、强预解收敛与测试向量（第 11 行、引理 3.1(iii)）

- $E_NWE_N|_{\mathrm{Ran}E_N}$ 是实对称矩阵，故 $\|R_N(z)\|\le|\mathrm{Im}\,z|^{-1}$；$\|(T-z)^{-1}\|\le|\mathrm{Im}\,z|^{-1}$。一致有界的算子列在稠密集上强收敛即处处强收敛，所以测试向量取 $\{e_k\}$ 或 $c_{00}$ 足够。成立。
- 补零嵌入：$W^\sharp_N:=E_NWE_N\oplus0$ 是有界自伴算子，$(W^\sharp_N-z)^{-1}=R_N(z)\oplus(-z)^{-1}I=R_N(z)-z^{-1}(I-E_N)$（$z\notin\mathbb R$ 故 $z\ne0$）。$(I-E_N)\to0$（强），两种嵌入给出同一收敛概念，后者正是有界自伴算子列的标准强预解收敛。成立。
- 使用方式：稿件所有正面的收敛陈述都在 HS 范数下（强于强收敛）；所有否定陈述（定理 B(iv)）都对 $e_0$ 的矩阵元证明（弱收敛的失败），因而对两种嵌入都推出强、弱预解收敛的失败。测试向量是明确的：$e_0$（定理 B(ii)(iv)）、$e_k$（(5) 第二式），以及经 HS 范数的全体 $\ell^2$。

### 3.2 引理 3.1（分链与压缩恒等式）

- (i)：$E_N$、$\Gamma$ 在基 $\{e_m\}$ 下对角；$W$ 只连接同奇偶指标。$U_r$ 的符号规范 $(-1)^j$ 把 $W_{2j+r,2j+2+r}=-a_{m_j}a_{m_j+1}$ 变为 $A_j>0$，与 O2 (4) 及 O2 引理 3.1(iii) 逐元一致。成立。
- (ii)：手推。对 $m<N$，$(I-E_N)Je_m=0$；$(I-E_N)Je_N=a_Ne_{N+1}$；$E_NJe_{N+1}=a_Ne_N$（对角元为零）。故 $E_NJ(I-E_N)JE_N=a_N^2e_N\otimes e_N$。又 $W=-J^2+\rho^2N+cI$ 的矩阵元正是 O1 (5)／O2 (3)：$W_{m,m}=-(a_{m-1}^2+a_m^2)+\rho^2m+c$、$W_{m,m+2}=-a_ma_{m+1}$。因此 $E_NWE_N=-(E_NJE_N)^2-a_N^2e_N\otimes e_N+\rho^2E_NNE_N+cE_N$，与本次记录提示词「前者等于后者再减去 $a_N^2e_Ne_N^{\mathsf T}$」一致。朴素截断 $\widetilde W_N=E_NWE_N+a_N^2e_N\otimes e_N$；$U_{r_N}e_N=\pm f_n$，故它在链 $r_N$ 上恰是末端对角元加 $\delta=+a_N^2$。成立。
- 数值：作者 [S5] 误差 $4.4\times10^{-16}$；独立脚本 indep1 [D1]（$\sigma\in\{0.3,0.5,2.0\}$，$N\in\{5,12,37\}$）给出朴素减原截断恰为 $(N,N)$ 处的 $a_N^2$，其余为零，矩阵元与 O2 (3) 的差 $\le2.3\times10^{-13}$。
- (iii)：成立。

### 3.3 引理 3.2（截断预解核与末端条件向量 $\ell$）

- $\mathfrak W_n(P,\psi)=A_n(P_n\delta-P_{n+1}A_n)$ 成立。它不为零：否则 $P|_{[0,n]}$（$P_0=1\ne0$）是实对称矩阵 $\mathfrak J^\delta_{[n]}$ 的非实本征向量。成立。
- 核的验证（本复核人逐行手推）：
  - 第 0 行：$(\mathfrak J g)_0-zg_0=\mathfrak a_0[(B_0-z)\chi_0+A_0\chi_1]$（$\mathfrak a_0=P_0f_0=f_0$）。由 $\mathfrak W_0(P,\chi)=1$、$P_0=1$、$A_0P_1=-(B_0-z)$ 得方括号为 $1$。
  - 第 $1\le j\le n-1$ 行：方括号分别是 $\chi$、$P$ 的第 $j$ 行，为零；修正项为 $f_j\mathfrak W_{j-1}(P,\chi)=f_j$。
  - 第 $n$ 行：第一个方括号为零，即 $\chi$ 的第 $n$ 行加上 $A_n\chi_{n+1}=\delta\chi_n$。
  
  这与 O3B 定理 D2(iv) 证明中第 $0$ 行与第 $j\ge1$ 行的计算相同（已对照原文）。成立。
- (1)：$\psi=c_PP+c_QQ$，$c_Q=\mathfrak W_n(P,\psi)$，$g=\chi_0=c_P/c_Q$；代入 $A_n\psi_{n+1}=\delta\psi_n$ 得 $g=-(A_nQ_{n+1}-\delta Q_n)/(A_nP_{n+1}-\delta P_n)$，分母非零。成立。
- $\ell$：以 $\psi_n=\psi_{n+1}-y_n/A_n$ 代入，得 $A_n\psi_{n+1}-\delta\psi_n=(A_n-\delta)\psi_{n+1}+(\delta s_n/A_n)(y_n/s_n)=\ell\cdot W_{n+1}(\psi)$；$\ell\ne0$。成立。
- 数值：作者 [G]；indep2 [C2a]（$\delta$ 取 $a_N^2$、$-7.5A_n$、$10^6A_n$，相对误差 $\le1.4\times10^{-14}$）；indep1 [D2]（原指标 $m$ 上的五对角直接求解，不经分链，与 (1) 的相对差 $\le2.1\times10^{-12}$，奇偶泄漏严格为 $0$）。

### 3.4 引理 3.3（显式图卡下带速率的渐近 (2)）

逐步核对：
1. **$\mathfrak r_j$ 的界。** 显式图卡 $\mathcal K_j=I$、$\Lambda_j=\widetilde M_j(0)$，(K5) 的余项恰为 $z\mathfrak n_j$（O3B (1)），$\|\mathfrak n_j\|=O(j^{-3/2})$。O3B 引理 3.4 的证明给 $\|V_{j+1}-V_j\|=O(j^{-3/2})$。$V_j\to V_\infty$ 可逆，故 $\sup_j\|V_j^{-1}\|<\infty$（稿件未写，但是直接的）。$\lambda^\pm_j\to1$。因此 Levinson 扰动矩阵（O3B 定理 C(b) 第 1 步的 $P_j$，不是解 $P$）满足 $\|P_j\|=O((1+|z|)j^{-3/2})$，$\|\mathfrak r_j\|\le4\|P_j\|/|\lambda^+_j|$（O3B 引理 3.2 证明中的同一不等式）$\le C(1+|z|)j^{-3/2}$，对 $z\in K$ 一致。成立。
2. **$|y_\infty|\ge0.17|y_{j_1}|$。** 这正是 O3B 引理 3.2 证明的结论（$1-\frac12e^{1/2}=0.1756$）。成立。
3. **$|y_j|\le e|y_\infty|$。** $y_j=\bigl(\prod_{k\ge j}(I+\mathfrak r_k)\bigr)^{-1}y_\infty$。当 $\sum_{k\ge j}\|\mathfrak r_k\|\le\frac12$ 时，$\prod(1-\|\mathfrak r_k\|)^{-1}\le\exp(2\log2\cdot\frac12)=2\le e$（因 $x\le\frac12$ 时 $-\log(1-x)\le(2\log2)x$）。对 $j_*\le j<j_1$：$I+\mathfrak r_j=\Phi_{j+1}^{-1}V_{j+1}^{-1}\widetilde M_j(z)V_j\Phi_j$ 可逆（$\det\widetilde M_j(z)=(1-\frac1j)^{3/2}\ne0$），且对 $z$ 连续，有限步的界对 $z\in K$ 一致。成立。
4. **余项。** $|y_j-y_\infty|\le C_Kj^{-1/2}|y_\infty|$。由 $W_j=V_j\Phi_jy_j$、$\|V_j-V_\infty\|=O(j^{-1/2})$、$\|\Phi_j\|=\mathfrak p_j$ 得 $|W_j-V_\infty\Phi_jy_\infty|\le C_K\mathfrak p_jj^{-1/2}|y_\infty|$。成立。
5. **主项。** 手算 $V_\infty\Phi_jy_\infty$，$y^\pm_\infty=(\mathcal A\mp i\mathcal B)/(2\mathfrak p_\infty)$：
   - 第一分量为 $(\mathfrak p_j/\mathfrak p_\infty)(\mathcal A\cos\Theta_j+\mathcal B\sin\Theta_j)$；
   - 第二分量为 $(\mathfrak p_j/\mathfrak p_\infty)(-\mathcal A\sin\Theta_j+\mathcal B\cos\Theta_j)$；
   - 合起来即 $(\mathfrak p_j/\mathfrak p_\infty)R(-\Theta_j)\beta$（与作者 sympy [S2] 一致）。
   
   $\mathfrak p_j/\mathfrak p_\infty=(j-1)^{-3/4}$（O3B (7)），$|(j-1)^{-3/4}-j^{-3/4}|=O(j^{-7/4})$。$|\beta|=\sqrt2\,\mathfrak p_\infty|y_\infty|$ 精确成立，因矩阵 $\mathfrak p_\infty\bigl(\begin{smallmatrix}1&1\\ i&-i\end{smallmatrix}\bigr)$ 是 $\sqrt2\mathfrak p_\infty$ 乘酉阵。于是 (2) 第一式成立，常数对 $z\in K$ 一致。
6. **其余两式。** 第二式由第一式的第一分量，加上 $j<j_*$ 的有限步反推（链方程第 $1,\dots,j_*-1$ 行，对 $z$ 连续）；第三式随之。成立。

**结论。** 速率确由 O3B 的结构给出：显式图卡没有结构余项，(K5) 余项恰为 $z\mathfrak n_j$。独立数值 indep7 [audit_one] 在规范相位下检验 (2)：$j^{5/4}|W_j-j^{-3/4}R(-\sqrt{\kappa j})\beta|/|\beta|$ 在 $k=10^3\ldots4\times10^5$ 上稳定（例如 $4.83$、$3.05$；$z=-30+2i$ 时为 $6.93$），$z\in\{i,2+i,10+0.1i,-30+2i\}$，两链，三个解。

### 3.5 引理 3.4（Weyl 圆、半径与秩一差）

- **(a)** 由 O3B (4)（$z_1=z_2=z$）与 $\mathfrak W_n(P,Q)=1$ 得 $p\times q=1/w_*$。成立。
- **(b)** 不为零：同 O3B 定理 D2(iv)，自伴算子不能有非实本征值。成立。紧集上的正下界需要 $z\mapsto p(z)$ 连续，稿件的理由「由 (2) 的一致界与逐项连续性」写得不完整：(2) 只给出相对 $|\beta(u)|$ 的界，还需要 $\sup_K|\beta(P(z))|<\infty$。这一点可由 O3B 引理 3.2 证明中的 $|y_j|\le e^s|y_{j_*}|$ 立即补出，$y_{j_*}(P(z))=V_{j_*}^{-1}W_{j_*}(P(z))$ 是 $z$ 的多项式；而且同一估计给出 $y_j\to y_\infty$ 在 $K$ 上一致收敛，从而 $p(z)$ 连续。见 O4R-03。
- **(c)** 成立。$m[b]$ 是零次齐次的；O3B 定理 D2(iv) 的 Green 核中 $\psi/\mathrm W=\chi_\theta$；$P_0=1$、$Q_0=0$ 给出 $\langle f_0,\cdot f_0\rangle=m_\theta$。
- **(d)** 本复核人用 Plücker 恒等式手推：$m[b]-m_\theta=-(p\times q)\,(e\times(b-e))/((p\times b)(p\times e))$。故 $|b-e|\le c(z)/(2|p|)$ 时 $|m[b]-m_\theta|\le2|b-e|/(w_*c(z)^2)$。HS 差为 $|\Delta m|\,\|P\|^2$；尾部 $\sup_\theta\sum_{l>n}|\chi_{\theta,l}|^2\le Cn^{-1/2}$ 用到 $|m_\theta|\le|q|/c(z)$。成立；常数的一致性依赖与 (b) 相同的局部有界性。
- **(e)** 本复核人逐式核对：
  - 对 $\chi=Q+mP$：$(\mathfrak J\chi)_0-z\chi_0=A_0Q_1=1$。由 O3B (10)：$2i\,\mathrm{Im}\,z\sum_{j\le n}|\chi_j|^2+(\bar\chi_0-\chi_0)=-\mathfrak W_n(\chi,\bar\chi)$。取极限并用 O3B 命题 D1(iii)(v)，得 $2i\,\mathrm{Im}\,z\|\chi\|^2-2i\,\mathrm{Im}\,m=-w_*(\beta_1\bar\beta_2-\beta_2\bar\beta_1)$。$\mathrm{Im}(\beta_1\bar\beta_2)=0$ 当且仅当 $\beta\in\mathbb C\cdot\mathbb R^2$，当且仅当 $m=m_\theta$。所以 $\mathcal C(z)=\{m_\theta\}$。成立。
  - 半径：圆方程 $S_{PP}|m|^2+m\bar B+\bar mB+S_{QQ}=0$，$B:=\bar S_{PQ}+\frac1{2iy}$，故 $r^2S_{PP}^2=|B|^2-S_{PP}S_{QQ}$。Green 恒等式给 $[P,\bar P]=-2iyS_{PP}$、$[Q,\bar Q]=-2iyS_{QQ}$、$[P,\bar Q]=1-2iyS_{PQ}$（$Q_0=0$、$(\mathfrak J\bar Q)_0-\bar z\bar Q_0=1$）。Plücker 形式 $(p\times\bar p)(q\times\bar q)-(p\times\bar q)(q\times\bar p)=|p\times q|^2$（本复核人 sympy [M1b] 对一般复向量验证为真）给出 $|S_{PQ}|^2-S_{PP}S_{QQ}=-\mathrm{Im}\,S_{PQ}/y$，代入得 $r=1/(2|y|S_{PP})$（sympy [M1c]）。成立。
  - 单射性论证中印出的 Möbius 矩阵 $\bigl(\begin{smallmatrix}-q_2&q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$ 有符号笔误：它诱导 $-m[b]$，行列式为 $-p\times q$；应为 $\bigl(\begin{smallmatrix}q_2&-q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$，行列式 $p\times q$（sympy [M1a]）。结论不受影响。见 O4R-02。
  - 数值：indep1 [D3] 不用任何图卡，用有限截断的 Weyl 值 $g_n$ 拟合圆，外推半径与 $1/(2y\|P\|^2)$ 的相对差为 $4\sim5\times10^{-6}$（两链，$z\in\{i,2+i\}$），直径乘 $\|P\|^2$ 为 $0.99999\sim1.00000$；indep1 [D4] 的 Plücker 型恒等式比值为 $1.000000$。
- **(f)** 秩一差 $f\mapsto(m_\theta-m_{\theta'})P\sum_kP_kf_k$ 的范数为 $|\Delta m|\,\|P\|\,\|\bar P\|$；$\sup|\Delta m|=2r$，故上确界为 $1/|\mathrm{Im}\,z|$。成立。indep3 [N3] 在 $z=-3+0.5i$ 处得 $2.000$。

### 3.6 定理 A

- **$\delta$ 无关性。** 按 $|\beta(\psi)|=1$ 归一化是合法的（$\chi=\psi/\mathfrak W_n(P,\psi)$ 与 $\psi$ 的倍数无关）。$\ell_n\cdot R(-\Theta)\beta=(R(\Theta)\ell_n)\cdot\beta$（$R$ 实正交，点积双线性）。$\ell_n$ 只通过方向进入，$|\ell_n|$ 两边约去，故 $|e(\theta_n-\frac\pi2)\cdot\beta|\le C_Kn^{-1/2}$ 的常数与 $\delta$ 无关。成立。
- **齐次性与引理 3.4(d) 的适用。** 在实正交基 $\{e(\theta_n),e(\theta_n-\frac\pi2)\}$ 中 $|c_n|^2+|e(\theta_n-\frac\pi2)\cdot\beta|^2=1$。$p\times\beta(\psi)\ne0$，因 $\mathfrak W(P,\psi)=w_*\,p\times\beta(\psi)\ne0$。故 $\chi=\chi[\beta]=\chi[e(\theta_n)+\eta_n/c_n]$ 合法；$n\ge n_K$ 时 $|\eta_n/c_n|\le2C_Kn^{-1/2}\le\varepsilon_K$，引理 3.4(d) 适用（允许复的 $b$）。成立。
- **HS 拆分。** 核之差为 $P_{\min}X_{\max}$：$l\le n$ 时 $X_l=(\chi-\chi_{\theta_n})_l$；$l>n$ 时 $X_l=-\chi_{\theta_n,l}$。$\max(j,k)=l$ 的数对贡献 $\le2|X_l|^2\sum_{m\le l}|P_m|^2$。于是 $\mathrm{HS}^2\le2\|P\|^2(\|\chi-\chi_{\theta_n}\|^2+\sum_{l>n}|\chi_{\theta_n,l}|^2)$，其中 $\chi-\chi_{\theta_n}=(g-m_{\theta_n})P$ 是整条解，其 $\ell^2$ 范数为 $O(n^{-1/2})$。HS 阶 $n^{-1/4}$ 由尾部决定；矩阵元界与 (4) 成立。
- **(i)** $\ell_n=(A_n,0)$，$\alpha_n=0$。成立。
- **(ii)** $\ell_n=a_N(a_{N+1}-a_N,\ s_n/a_{N+1})$。由 $a_m=m+\frac{1+\sigma}2+O(m^{-1})$ 得 $a_{N+1}-a_N=1+O(N^{-2})$、$s_n/a_{N+1}=\sqrt\kappa n^{1/2}(1+O(n^{-1}))$，故 $\alpha_n=\frac\pi2-\arctan(1/(\sqrt\kappa n^{1/2}))+O(n^{-3/2})$，$\theta_n\equiv\Theta_{n+1}+O(n^{-1/2})\pmod\pi$，与原截断相差 $\frac\pi2$。成立。indep8 在 $\sigma\in\{0.3,0.5,2\}$、$\lambda\in\{1,0.6\}$ 上测得 $n^{3/2}|\alpha_n-(\frac\pi2-\arctan\cdots)|$ 为常数 $0.12\sim0.41$。
- **数值。** indep2 [C2] 用最小二乘取规范边界值（不用图卡），在六种末端（含 $\delta=10^9A_n$）下 $n^{1/2}\times$ 角误差在 $n=10^3\ldots10^6$ 上稳定，即余项 $O(n^{-1/2})$ 对 $\delta$ 一致。
- 注 4.1「陈述不变」的精度见 O4R-04。

### 3.7 定理 B

**(i) 规范相位换算的方向与符号。** 由 O3B 命题 D3(c)，$T_\theta[\Theta]=T_{\theta+c}[\Theta']$，$c=\lim(\Theta'-\Theta)$。取 $\Theta'=\Theta^{\rm can}=\sqrt{\kappa n}$，由 O3B (7) 得 $c=-\Theta_\infty$，故规范参数等于图卡参数减 $\Theta_\infty$，$T^{(r),\rm can}_\vartheta=T^{(r)}_{\vartheta+\Theta^{(r)}_\infty}$。方向与符号都正确。直接核对：Dirichlet 条件 $\chi_{n+1}=0$ 推出 $\beta\perp e(\Theta_{n+1})$，图卡参数为 $\Theta_{n+1}+\frac\pi2$；在规范相位下 $\chi_l\approx\zeta l^{-3/4}\cos(\sqrt{\kappa l}-\vartheta)$，$\vartheta=\sqrt{\kappa(n+1)}+\frac\pi2$ 时在 $l=n+1$ 为零。一致。

**(i) 两链指标的偏差。** 逐一列出：$N$ 偶时 $n_0+1=\frac N2+1$、$n_1+1=\frac N2$；$N$ 奇时 $n_0+1=n_1+1=\frac{N+1}2$。故 $|n_r(N)+1-\frac N2|\le1$，$\sqrt{\kappa(n_r+1)}-\sqrt{\kappa N/2}=O(N^{-1/2})$。两链的规范相位都是各自链指标下的 $\sqrt{\kappa n}$（O3B 命题 D3(d)），链相关的常数 $\Theta^{(r)}_\infty$ 被换算吸收。于是两链参数都是 $\varphi_N+O(N^{-1/2})$，原截断扫过的是 $(\mathbb R/\pi\mathbb Z)^2$ 的对角线，不是整个环面。HS 估计由定理 A(i)、引理 3.4(d) 的 Lipschitz 性与平方和得到；不同链之间的矩阵元两边都为零。成立。

本复核人另作了一个独立的一致性检验。由 $\Theta_n=\sqrt{\kappa n}+\Theta_\infty+d\,n^{-1/2}+\cdots$ 与上面的指标表推出：$N^{1/2}(\vartheta_0-\varphi_N)$ 在 $N$ 偶与 $N$ 奇之间应相差 $\sqrt\kappa/(2\sqrt2)$，$\lambda=1$ 时为 $2.5066$。作者 [J] 的 $+0.389/-2.117$ 与 indep2 [C3] 的不用图卡的 $+0.388/-2.119$ 都给出差 $2.506$。$N^{1/2}(\vartheta_0-\vartheta_1)=\pm2.507$ 也与同一展开相容。

**(ii) 计数论证。** 严密：
- $\omega_l=\arg\lambda^+_l=\frac{\sqrt\kappa}2l^{-1/2}(1+O(l^{-1}))$ 取自 O3B 引理 3.4 的证明。稿件不需要也没有声称 $\omega_l$ 单调，只用到 $\omega_l>0$，以及在长 $O(\sqrt n)$ 的区间内相对变化为 $O(n^{-1/2})$，这是对的。
- 完整的 $\pi$ 段有 $(\sqrt\kappa/\pi)\sqrt n+O(1)$ 个，因 $\Theta_{4n}-\Theta_n=\sqrt{\kappa n}+O(n^{-1/2})$。每段中 $\cos^2\ge\frac12$ 的 $l$ 约占一半，误差为相对 $O(n^{-1/2})$ 加每段 $O(1)$，合计 $\frac32n+O(\sqrt n)$，对 $\vartheta$ 一致。
- 由此得下界 $\frac1{16}n^{-1/2}(w_*|p|)^{-2}$；$l>4n$ 的项只用 $|\chi|^2\ge0$。
- 证明的下界对一切 $\vartheta$ 一致，实际给出更强的结论：$R_N(z)e_0$ 到整个族 $\{F_z(\varphi)e_0\}$ 的距离 $\ge cN^{-1/4}$（O4R-09 建议写出）。

数值：
- indep2 [C6]：$\inf_\theta n^{1/2}\sum_{l>n}|\chi_{\theta,l}|^2=2.58\times10^{-7}$，与 $n$ 无关，为证明下界的 $16.1$ 倍。
- 本复核人 [M3]：在 $[10^4,2.6\times10^6)$ 的 2007 个 $N$ 上，$N^{1/4}\|(R_N-F_z(\varphi_N))e_0\|$ 的最小值在前后两半都等于 $6.044\times10^{-4}$，与渐近下界 $2^{1/4}/(w_*|p|)=6.033\times10^{-4}$ 吻合；$z=-4+0.5i$ 时为 $2.855\times10^{-4}$ 对 $2.854\times10^{-4}$。indep3 [N2] 中该量从 $0.0026$ 降到 $0.00065$，本复核人确认这只是随 $\varphi_N$ 摆动，不是趋于零。

**(iii)** 成立。依据：强极限唯一；O3B 定理 D2(ii)(iii) 给出不同参数对应不同延拓（预解决定算子）；$\mathbb R/\pi\mathbb Z$ 紧；$\varphi_N\to\infty$ 且增量趋于零，故稠密。

**(iv)** 成立：
- 极限点集合等于整个 Weyl 圆（引理 3.4(e) 的连续双射加稠密扫动）；
- $\limsup\|R_N-R_{N'}\|=1/|\mathrm{Im}\,z|$：上界由 (5) 与引理 3.4(f)，沿趋于对径点的数对达到；
- 弱收敛失败。

数值：indep1 [D3] 中极限点的最大角间隙为 $2\sim4\times10^{-3}$ rad；indep3 [N1] 在原指标上做幂迭代，直接算得 $\|R_N-R_{N'}\|=0.999993$（$z=i$）、$0.499988$（$z=0.5+2i$），从未超过 $1/|\mathrm{Im}\,z|$。

### 3.8 推论 B′

- **(i)** 成立：
  - 由定理 B(iii)、O3B 定理 E(ii)(iv) 与命题 D3(c)，$T_{sa}=T^{\rm can}_{(\theta^{sa,\rm can}_0,\theta^{sa,\rm can}_1)}$，$\theta^{sa,\rm can}_r=\theta^{sa}_r-\Theta^{(r)}_\infty$（方向与 3.7 相同）；
  - 由 O3B 定理 D2(iii) 的参数唯一性，$T_{sa}$ 属于对角族当且仅当两参数模 $\pi$ 相等。
- **(ii)** $N_k=\lceil2k^2\pi^2/\kappa\rceil=2k^2\pi^2/\kappa+\epsilon$，$\epsilon\in[0,1)$；$\sqrt{\kappa N_k/2}=\sqrt{k^2\pi^2+\kappa\epsilon/2}=k\pi+\kappa\epsilon/(4k\pi)+O(k^{-3})$，$\varphi_{N_k}\to\frac\pi2$。余项为 $C_K(N_k^{-1/4}+O(1/k))=O(N_k^{-1/4})$，因 $1/k\asymp N_k^{-1/2}$。这一部分以猜想 6.2 为条件，已单列。
- **(iii)** 单链，无条件。成立。
- 条件与无条件的分界清楚。数值：
  - 作者 [T]；
  - indep6 [K1] 用另一方法求 $\theta^{sa,\rm can}_r$：对 $\kappa^{(r)}$ 的逐点渐近作最小二乘（对 $u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 合法，因为 $u_{n+1}=a_n\psi^{\rm c}_{n+1}+b_n\psi^{\rm s}_{n+1}$，$a_n\to\mathcal A(u)$、$b_n\to\mathcal B(u)$）。两链都得 $1.570796$；
  - indep6 [K4]：沿 $N_k$ 的偏差为 $0.0002\sim0.04$ 个半径。

### 3.9 命题 C1、注 6.0、命题 C2、C3

- **C1。** 逐步成立：
  - $\mathcal N_r$ 是无限集，因 $\kappa^{(r)}\notin\mathrm{Dom}\,\mathfrak J_0\supset c_{00}$；由 O3B 定理 E(i)，$\beta(\kappa^{(r)})\ne0$，再由命题 D1(iv)。
  - $\delta^\kappa_n$ 当且仅当 $\mathfrak W_n(\psi,\kappa)=0$。
  - 按 O3B 的记号 $\kappa^{(r)}=i^rb^{(r)}$（定理 E(i)：$b^{(r)}=(-i)^r\kappa^{(r)}$），故 $\kappa^{(r)}\in\mathrm{Dom}\,\mathfrak J_{\max}$（O1 定理 C：$b\in\mathrm{Dom}\,T_{sa}\subset\mathrm{Dom}\,T_{\max}$）。
  - O3B (10) 给出尾部公式 $[\psi,\kappa]-\mathfrak W_n=-\sum_{j>n}[z\psi_j\kappa_j-\psi_j(\mathfrak J\kappa)_j]$；用 Cauchy–Schwarz 与 (2) 第二式得 $\|\psi_{>n}\|\le C_Kn^{-1/4}$。
  - $[\psi,\kappa]=w_*\beta(\psi)\times k$；$k$ 是实的非零向量（命题 D1(v)、定理 E(i)）；$\beta\times e(\theta)=\beta\cdot e(\theta-\frac\pi2)$。其余与定理 A 相同。
  
  $f_0$ 矩阵元的余项为 $O(n^{-1/4}\tau_n)$。本复核人 [M5] 测得包络 $|(\mathfrak J\kappa)_j|j^{3/4}\approx8.37$ 稳定、$n^{1/4}\|\kappa_{>n}\|\approx0.20$，故 $\tau_n\asymp n^{-1/4}$，矩阵元余项约为 $n^{-1/2}$，与作者 [K] 及 indep6 [K2] 每十倍程约 $3.1$ 倍的衰减吻合。
- **注 6.0。** 两链末端的原指标为 $N-1$ 与 $N$，正确。图卡匹配：$\delta\mapsto\ell=(A_n-\delta,\delta s_n/A_n)$ 描出一条不过原点、方向为 $(-1,s_n/A_n)$ 的直线，除这一方向外每个方向（模 $\pi$）恰由一个 $\delta$ 取到。正确。
- **C2。** 主条件 $\Theta^{(r)}_{n_r(k)+1}+\frac\pi2\to\theta^{sa}_r$ 与证明都正确。但括注「以规范值写为 $\sqrt{\kappa(n_r(k)+1)}\to\theta^{sa,\rm can}_r$」漏了 $+\frac\pi2$：正确的规范形式是 $\sqrt{\kappa(n_r(k)+1)}+\frac\pi2\to\theta^{sa,\rm can}_r$。按印出的式子选长会收敛到别的延拓。indep6 [K3] 的结果：按正确规则选长，到 $m_{sa}$ 的距离中位数为 $0.0005\sim0.0039$ 个半径；按印出的规则为 $0.38\sim0.57$ 个半径。见 O4R-01。
- **C3。** 成立：
  - 由引理 3.1(ii) 与定理 A(ii)，链 $r_N$ 为 $\varphi_N-\frac\pi2+O(N^{-1/2})$，另一链为 $\varphi_N+O(N^{-1/2})$；
  - 族的等同：模 $\pi$ 有 $(\varphi-\frac\pi2,\varphi)\equiv(\psi,\psi+\frac\pi2)$、$(\varphi,\varphi-\frac\pi2)\equiv(\psi,\psi+\frac\pi2)$；
  - 偶数 $N$、奇数 $N$ 各自稠密；与对角族不相交；
  - 末句以猜想 6.2 为条件，已在陈述中标出。
  
  indep2 [C3][C4] 不用图卡测得：朴素链对 $\varphi_N-\frac\pi2$ 的 $N^{1/2}\times$ 误差稳定在 $-2.02$，另一链对 $\varphi_N$ 为 $-2.12$。[C5] 在实本征值上（不用复 $z$）给出同样的结论。分类问题见 O4R-05。

### 3.10 引理 6.1 与命题 C4

- **引理 6.1。** 计数 $(v-u)M/\pi+O(\sqrt M)$ 正确，阶梯函数逼近正确。但「$X$ 为赋范空间」须改为 Banach 空间，或注明积分存在；本文件的应用中 $X$ 是 HS 类，完备，故无实质影响（O4R-03）。
- **C4(a)。** 成立。indep4 [V1] 对一切 $N$ 作平均（链 0 的长度为 $\lfloor N/2\rfloor$），与用 Möbius 平均值公式精确算出的圆平均比较，偏差从 $4.6\times10^{-3}$（$M=10^4$）降到 $1.6\sim2.3\times10^{-5}$ 个半径（$M=10^6\sim4\times10^6$）；最后的平台由边界值的提取精度决定。
- **C4(b)。** 逐步成立：
  - Riemann 和在图范数下收敛，$T_{\max}$ 闭，故 $\bar R(z_0)f\in\mathrm{Dom}\,T_{\max}$，$T\subset T_{\max}$；
  - 取伴随得 $T_0\subset T$；
  - $\bar R$ 与 $\Gamma$ 交换，故 $T$ 也与 $\Gamma$ 交换，O3B 定理 D2(iii) 适用；
  - 圆上不集中于一点的概率测度，其重心严格在开圆盘内（支撑线论证）。
  
  数值：作者 [C] 与 indep4 [V2] 都得 $0.8815$；后者是 Möbius 映射极点的模，为精确量。
- **C4(c)。** 逐步成立：
  - $\partial_\mu P\in\mathrm{Dom}\,\mathfrak J_{\max}$，需补局部有界性（O4R-03）；
  - $(\mathfrak J-\mu)\partial_\mu P=P$，含第 $0$ 行；
  - 由 O3B (10) 手推 $\mathfrak W_n(P,\partial_\mu P)=\sum_{j\le n}P_j^2$，于是 $[P,\partial_\mu P]=w_*\beta\times\partial\beta=w_*\rho_0^2\theta'$；
  - 由 O3B 命题 D3(e)，$\theta$ 是递增双射；证明中的「$T^{(0)}_0$」应指极小算子，见 O4R-02；
  - 谱测度 $\sum\|P(\mu)\|^{-2}\delta_\mu$，换元与 Tonelli／Fubini 正确；$\rho_0$、$\theta'$ 与相位选取无关。
  
  数值：
  - 作者 [D]：比值 $1.0003\sim1.0023$；
  - indep4 [V3]：总质量 $0.999962$；密度的 Stieltjes 变换与圆平均相对一致到 $3.8\times10^{-5}$，但这一精度还分辨不出半径尺度（$|{\rm diff}|/r=0.23$）；
  - indep4 [V4]：峰在 $\mu=5.4941$，半高全宽 $4.4\times10^{-4}$，$(5,6)$ 中的质量 $0.9986$，支持注 5.2、注 6.2。

### 3.11 §7、命题 D、推论 D1、D2 与 §8

- **§7。** 成立。所用材料对一切 $\sigma>0$ 都有效：
  - O3B 引理 3.4；
  - 类 (L) 含阿基米德 σ 链（O3U 推论 7.1）；
  - O3B 命题 D3(e)；
  - 定理 A(ii) 中 $a_m=m+\frac{1+\sigma}2+O(1/m)$。
  
  $T_{sa}(\sigma)$ 取自 O3B 命题 F(c)：参数为 $\beta(\mathfrak k^{\sigma,(r)})$ 的方向角；$\mathfrak k$ 实；$b_\sigma\in\mathrm{Dom}\,T_{\max}$（F(a)）；链分量不在 $\mathrm{Dom}\,T_0$（F(b)）。稿件明确标为「提议选择」（F(e)），并引 04-ROUTE-C 第 384 行。
- **命题 D。** 核论证成立：$\mathrm{supp}f\subset[0,N-2]$ 时 $E_NWE_Nf=Wf$；$c_{00}$ 是核，故 $(T-z)c_{00}$ 稠密；再用一致有界。数值：
  - indep5 [P1]（$C=1.5$、$\lambda=0.5$）：测试向量 $e_0,e_1,e_5,e_{10}$ 上 $\|R_Ne_k-R_{2N}e_k\|$ 从 $10^{-32}\sim10^{-36}$ 降到 $10^{-128}\sim10^{-133}$；阿基米德对照组为 $10^{-4}\sim0.26$，不衰减；
  - 本复核人 [M2] 用 60 位精度重算作者 [L] 的例子：$|g_n-g_{2n}|=1.6\times10^{-38}$（$n=500$）、$9.8\times10^{-54}$（$n=1000$），随后到 60 位精度的底；双精度则给出 $10^{-14}\sim2\times10^{-12}$，即舍入噪声。见 O4R-08。
- **推论 D1。** 成立，`THM-COND`。O3U 定理 B′(ii) 对 $\eta$ 不作小性要求；推论 8.1(b) 只需弱形式；实际链 $b_m=0$（O3U 引理 3.1′(b)）。
- **推论 D2。** 成立，定性，对实际链为 `THM-COND`（O3B 推论 8.1(a)）。逐解的 $o(1)$ 在二维解空间上对归一化解一致；尾部对 $\theta$ 一致，由 $|m_\theta|\le|q|/c(z)$ 与 $P,Q\in\ell^2$；Weyl 圆双射只用 Green 恒等式与命题 D1。indep5 [P2] 取交错链 $a_m=\alpha_m+0.5(-1)^m\sqrt m$（$\lambda=1$，类 (L)，$C_\pi\ne0$）：Weyl 值不收敛，扫过半径为 $1/(2y\|P\|^2)$ 的圆，相对差 $3\sim7\times10^{-6}$。
- **§8。** 所列 (1)–(7) 与 O3U §8、O3B §8.2 一致，未把任何缺口写成已证。

### 3.12 O4 模板、主计划与本次记录提示词的逐项核对

| 要求 | 稿件位置 | 判断 |
|---|---|---|
| 在共同空间 $\ell^2(\mathbb N_0)$ 定义预解嵌入 | §0 第 11 行、引理 3.1(iii) | 满足（两种嵌入，证明等价） |
| 强预解收敛的准确含义与测试向量 | 第 11 行 | 满足（一切 $z\notin\mathbb R$、一切 $f$；$\{e_k\}$／$c_{00}$ 足够） |
| 目标为 O1 的 $T_{sa}$ | §1.1 第 47 行 | 满足（$T_{sa}=V^*W_{sa}^+V$，经 O3B 定理 E 参数化） |
| 保留压缩边界项 | 引理 3.1(ii) | 满足；朴素截断另列为命题 C3 |
| 带明确余项的强预解收敛或严格不收敛 | 定理 B | 满足（HS 渐近等价，余项 $O(N^{-1/4})$；严格不收敛） |
| 联合分析两条链 | 定理 B(i) | 满足（两链都是 $\varphi_N+O(N^{-1/2})$，扫过对角线） |
| 刻画全部子列极限并说明 $T_{sa}$ 是否在其中（必要时以猜想 6.2 为条件并单列） | 定理 B(iii)、推论 B′ | 满足（等价式无条件；「成立」以猜想 6.2 为条件，单列） |
| 余项的范数与 $N$ 的阶 | (5)、定理 B(ii) | 满足（HS $N^{-1/4}$，不可改进；固定矩阵元 $N^{-1/2}$） |
| 至少比较三种机制不同的路线 | §2 | 满足（八条路线均有输入、域条件、损失、断点）；「适用路线至少三种」的措辞见 O4R-06 |
| 不在 91-SOURCES 的经典结论须自证或标为不承重 | 第 35 行、audit_five | 满足（不定矩问题的截断理论未用；所需部分自证；背景事实在界线内） |
| 不使用 Friedrichs 延拓 | audit_seven | 满足（全文未用） |
| 新末端边界、选定子列与预解平均分别另列 | §6（C1–C4）、推论 B′ | 满足（逐处写明「不替代原序列」） |
| 可选：$\sigma\ne\frac12$ 以 $T_{sa}(\sigma)$ 为提议选择 | §7 | 满足 |
| 写明一般参数仍需的输入 | §8 末段 | 满足（(1)–(7)，含 $(\mathrm S_{\mathcal P,\sigma})$、$(\mathrm S^0)$、(M1)–(M4)） |
| 弱接口单列，O4 记为 `partially_proved` | §0 末、§10 | 满足 |
| S-FINITESECTION-FLOW 不作反证（模板） | §1.2、注 5.1 | 满足 |
| 替代路线库 O-E（测试向量或稠密类上的余项）、O-F（两个不同子列极限）、O-G（调整边界的截断另列） | 定理 B、命题 C1–C4 | 满足 |
| §8 障碍记录模板 | §10 | 满足（audit_one、audit_two、audit_eight 与猜想 6.2 路线六项俱全；排除路线有理由；证据强度按「严格／条件／数值／猜测」写出）；C3 末句的分类见 O4R-05 |

### 3.13 Q 检验

- **Q-CONTROL：成立。** [G] 以直接求逆作对照；[A] 的三种末端条件给出三个不同的预言（$\alpha_n=0$、$\approx\frac\pi2$、一般角）；[L] 是极限点阳性对照。[L] 的读数描述见 O4R-08。
- **Q-INDEP：成立。**
  - 定理 A、B 只用 O3B 的边界值（定理 C、引理 3.4、(7)、命题 D1、定理 D2、命题 D3）与 O2 的 $P,Q$。
  - $T_{sa}$ 的参数只经 O3B 定理 E 进入推论 B′、命题 C1、C2；命题 C1 的末端条件还用到向量 $\kappa^{(r)}$ 本身（经 O1、定理 E(i)），这属于对象定义，不是参数输入。
  - 猜想 6.2 只进入条件式（含 C3 末句）。
- **Q-CIRCULAR：成立。**
  - $\theta_n$ 由末端条件向量 $\ell_n$ 与显式图卡相位定义；$\Theta_j=\sum\arg\lambda^+_k$ 由 $\widetilde M_k(0)$ 显式算出，不由数值拟合定义；$\varphi_N$ 是推出的。
  - §9 由 $g$ 的 Möbius 反解得到 $\hat\theta_n$，只用来与预言比较。
  - 独立脚本用不依赖图卡的最小二乘规范值重现了全部参数关系。
- **Q-EQUIVARIANT：基本成立。** $E_N$ 与 $\Gamma$ 交换。换渐近相位时，$o(1)$ 形式的陈述严格不变；但带速率的陈述只有在 $\Theta'-\Theta-c=O(n^{-1/2})$ 时才保持速率，规范相位满足这一条件（O3B (7)），一般的渐近相位只保证 $o(1)$。「定理 A、B 的陈述与相位选取无关」略强，见 O4R-04。

### 3.14 对 O1、O2、O3U、O3B 引用的对照表

逐处对照原文，核对式号、编号、步骤与量词。

| 被引处 | 稿件中的用途（行） | 原文核对 |
|---|---|---|
| O1 定理 A(i)(iii)：$Ve_m=i^mh_{2m}$；$V^*W_\lambda V=W$（$c_{00}$ 上） | $E_N$ 即偶 Hermite 截断（31、51） | 一致；$VE_NV^*$ 是到 $\mathrm{span}\{h_0,\dots,h_{2N}\}$ 的投影 |
| O1 定理 C（(8) $b_m=(-i)^m\kappa_m$；(9)） | $T_{sa}$；$b\in\mathrm{Dom}\,T_{\max}$（47、199） | 一致 |
| O1 推论 D、命题 F | 列为输入（51、73） | 命题 F 只供 §9 数值使用（O4R-07） |
| O2 (3)(4)(5) | $W$ 的矩阵元、$A_j$、$B_j$、链方程（41、237） | 一致 |
| O2 引理 3.1 | 分链、$T_0^*=T_{\max}$、$U_r$（41、114） | 一致；$U_r$ 的 $(-1)^j$ 符号规范使 $A_j>0$ |
| O2 引理 7.1 的证明 | $P(z)$、$Q(z)$ 的定义（41） | 一致；原文对一般 $z$ 定义了二者 |
| O3U 定理 B′(i)(ii)、推论 7.1、推论 8.1 | 只在 §8 与 §7 使用（53、241、243） | (ii) 与推论 8.1(b) 一致；第 53 行对 (i) 的概括漏了 $\eta$ 条件（O4R-07） |
| O3B (1)、(2)、(7) | 引理 3.3 中 $z\mathfrak n_j$、$\Theta$、$\mathfrak p$、$\Phi$；定理 B(i) 中 $\Theta_n=\sqrt{\kappa n}+\Theta_\infty+O(n^{-1/2})$（43、125、171） | 一致 |
| O3B (3)、(4)、(8)、(10) | 推论 D2；引理 3.4(a)、B(ii)；边界值；Green 恒等式（引理 3.4(e)、C1、C4(c)）（43、141、173、199、227、245） | 一致；(10) 的符号（$=-\mathfrak W_n$）使用正确 |
| O3B 引理 3.2 的证明 | $0.17$ 下界、$\lVert\mathfrak r_j\rVert\le4\lVert P_j\rVert/\lvert\lambda_j\rvert$（125） | 一致 |
| O3B 定理 C(b) 第 1 步、第 3 步 | Levinson 扰动 $P_j$ 的公式；对一切 $z$ 有 $\mathfrak W_n(P,Q)=1$（41、125） | 一致 |
| O3B 引理 3.4 及其证明 | 显式图卡、$V_j\to V_\infty$、$\lVert V_{j+1}-V_j\rVert=O(j^{-3/2})$、$\arg\lambda^+_j$ 的展开（43、125、173） | 一致 |
| O3B 命题 D1(i)(iii)(iv)(v) | $[u,v]=w_*\beta(u)\times\beta(v)$、核、实性（141、199） | 一致 |
| O3B 定理 D2(ii)(iii)(iv) | $T^{(r)}_\theta$ 的定义、参数唯一性、Green 核、本征值条件（43、120、141、175、225、227） | 一致 |
| O3B 命题 D3(c)(d)(e) | 规范换算的方向；$T_0$ 上下无界（43、162、227） | 一致；方向与符号见 §3.7 |
| O3B 定理 E(i)(ii)(iv) | $\theta^{sa}_r$、$\kappa^{(r)}=i^rb^{(r)}$、换相位时参数平移（47、179、195、199） | 一致（按 O3B 的记号，$b^{(r)}$ 是 $b$ 的 $\ell^2_r$ 分量经 $U_r$ 的像） |
| O3B 命题 F(a)(b)(c)(e) | §7 的 $T_{sa}(\sigma)$（233） | 一致；「提议选择」引自 F(e) |
| O3B 推论 8.1(a)、§8.2、注 5.2 | 推论 D2 的条件、(M1)–(M4)、标架图卡（243、247） | 一致 |
| O3B 猜想 6.2 | 推论 B′(ii)、§7、命题 C3 末句（25、183、207、233） | 只作条件，不承重 |

## 4. 证据：复跑、§9 表逐项比对、独立核验脚本

### 4.1 原样复跑

- 把 `library/evidence/route-c-o4-arch-check.py`（sha256 `fe1e6073c6fbedce05513b27c9eadb931cba2bac4875c1a31bb045e310238308`）复制到 reviewer-scratch-2，以 `python3 -I` 原样运行。该脚本不读文件，只写 stdout。
- 用时 19.4 秒（real 0m19.360s），与稿件「约 20 秒」相符；stderr 为空。
- 输出 `rerun-route-c-o4-arch-check.out.txt` 的 sha256 为 `99d694257bc57d04941ed088acec654a9f68f51b316609a10bc13f0ae678ed5d`，与库内 `route-c-o4-arch-check.out.txt` **逐字节一致**（`cmp`）。前一复核实例的复跑输出也与之逐字节一致。

### 4.2 §9 表逐项比对

| 组 | 稿件所述 | 复跑输出 | 判断 |
|---|---|---|---|
| [S] | sympy 全为真；压缩恒等式误差 $4\times10^{-16}$ | S1–S4 为 True；S5 为 $4.4\times10^{-16}$ | 一致 |
| [G] | 最大误差 $1.7\times10^{-11}$（矩阵元量级 $0.2$） | 三个 $\delta$ 都是 $1.7\times10^{-11}$，$\max\lvert\text{inverse}\rvert=0.201$ | 一致。该量是绝对误差，由 $(0,0)$ 附近的大元素决定；$\delta$ 只影响末端的小元素（O4R-09 建议） |
| [A] 原截断 | $0.78\sim0.93$ | $0.780\sim0.932$ | 一致 |
| [A] 朴素 | $0.64\sim0.78$ | $0.637\sim0.783$ | 数值一致。「从 $10^2$ 到 $10^6$ 不增」字面不成立：$0.779\to0.781$、$0.778\to0.783$、$0.638\to0.640$ 略增（O4R-08） |
| [A] 一般 | $0.20\sim0.79$ | $0.204\sim0.785$ | 一致 |
| [A] $e_0$ 列 | 尾部乘 $n^{1/4}$ 在 $n=10^4,10^5$ 约为 $0.001$ | 四组都是 $0.001$（$n=10^3$ 为 $0.001\sim0.005$） | 一致 |
| [J] | $\pm2.51$；$\{0.39,-2.12\}$；$N=10^3\sim2\times10^6$ 不变 | $\pm2.506/2.507$；$+0.388\sim0.390$、$-2.117$ | 一致；偶奇差 $2.506$ 与本复核人推出的 $\sqrt\kappa/(2\sqrt2)=2.5066$ 相符（§3.7） |
| [W] | 半径相对差 $\le1.2\times10^{-3}$；$2r\lVert P\rVert^2=0.9989$ | $1.11\sim1.13\times10^{-3}$；$0.99887\sim0.99889$ | 一致。该偏差来自把 $\lVert P\rVert^2$ 截到 $10^6$；indep1 作尾部外推后为 $5\times10^{-6}$ 与 $0.99999$ |
| [T] 参数 | 两链均为 $1.570797$ | 两链 $1.570797$ | 一致 |
| [T] 子列 | 子列 $0.0004\sim0.04$；一般 $N$ 中位数 $0.13/0.36$，最大 $2.00/2.01$ | 链 0 为 $0.0004\sim0.0144$，链 1 为 $0.0030\sim0.0421$；一般 $N$：$0.127/0.355$，$2.001/2.008$ | 数值一致。「子列趋于 0」在链 1 的打印范围内看不出单调趋势（$0.0030$ 之后回升到 $0.0192$）；这是 $O(N_k^{-1/2})$ 量配上随取整摆动的常数（O4R-08） |
| [K] | κ-匹配 $1.2\times10^{-2}\to4.0\times10^{-4}$、$1.2\times10^{-1}\to2.9\times10^{-3}$；图卡匹配 $2.4\times10^{-3}\to1.0\times10^{-5}$、$2.0\times10^{-2}\to7.3\times10^{-5}$ | $1.22\times10^{-2}\to3.97\times10^{-4}$；$1.17\times10^{-1}\to2.86\times10^{-3}$；$2.37\times10^{-3}\to1.03\times10^{-5}$；$2.03\times10^{-2}\to7.29\times10^{-5}$ | 一致 |
| [C] | $4.2\times10^{-4}\to2.9\times10^{-5}$；距离 $0.88$ 个半径 | $4.151\times10^{-4}\to2.896\times10^{-5}$；$0.8815$ | 一致 |
| [D] | 比值 $1.0003\sim1.0023$ | $1.0023,\ 1.0020,\ 1.0003,\ 1.0017$ | 一致；注 6.2 的 $\theta'(5.5)\approx6.3$、$\theta'(0,\pm20)\approx0.06\sim0.08$ 也一致 |
| [E] | $0.09,0.09,0.08$ | $0.090,0.089,0.077$ | 一致 |
| [L] | $10^{-14}\sim3\times10^{-12}$，「趋于 0」 | $8.2\times10^{-15}\sim2.4\times10^{-12}$ | 数值一致，但这些是双精度舍入噪声，且随 $n$ 增长；60 位精度下真实差为 $10^{-38}$（$n=500$）以下（[M2]）。判读「命题 D 的阳性对照」仍成立，「趋于 0」的描述不准确（O4R-08） |

§9 引言与注 5.2 中的另外三处陈述：
- 「$\lambda=\sqrt2$ 时 $\lvert p\rvert\sim4\times10^4$」不在脚本输出中。本复核人 [M4] 用最小二乘粗算得 $\lvert p\rvert\approx8.5\times10^4$，$w_*(p\times q)=1.44$，精度确实不足，与「未用」的结论相符，但所引的量级无据可查（O4R-08）。
- 注 5.2「约 $5.8\times10^{-5}$」等于 $2\times2.909\times10^{-5}$，一致。
- 注 5.2「谱测度约 $0.999$ 集中在 $\mu\approx5.49$」不在作者输出中；indep4 [V4] 给 $(5,6)$ 内平均谱测度 $0.9986$、$\min\lVert P(\mu)\rVert^2=1.001057$（$\mu=5.4943$），支持该陈述。

### 4.3 独立核验脚本

均不与作者脚本共享代码，输出存于 reviewer-scratch-2，全部以 `python3 -I` 运行、不读任何文件。前八个由前一复核实例编写，本复核人逐行审读、原样复制并复跑，输出与前一实例的输出逐字节相同；最后一个由本复核人编写。

| 脚本（用时） | 方法差异 | 关键结果 |
|---|---|---|
| `indep1_direct_index.py`（16 s；前一实例编写，本复核人审读并复跑） | 直接在原指标 $m$ 上构造 $E_NWE_N$；通用五对角消元（不用 $\pm1$ 对角为零这一结构、不分链）；Weyl 圆由有限截断的 Weyl 值拟合（不用图卡） | [D1] 压缩恒等式（三个 $\sigma$）；[D2] $\langle e_r,R_Ne_r\rangle$ 与 (1) 的相对差 $\le2.1\times10^{-12}$，整列核 $\le7.6\times10^{-11}$，奇偶泄漏为 $0$；[D3] 半径与 $1/(2y\lVert P\rVert^2)$ 的相对差 $4\sim5\times10^{-6}$，极限点的角间隙 $\le3.7\times10^{-3}$ rad；[D4] 有限层 Green 恒等式 $\le1.6\times10^{-10}$，Plücker 型恒等式比值 $1.000000$ |
| `indep2_canonical_params.py`（107 s；同上） | 规范边界值由 $j^{3/4}u_j$ 对 $\cos/\sin\sqrt{\kappa j}$ 的最小二乘（两窗 Richardson）得到，不用图卡 | [C1] $w_*(p\times q)=1.00001$；[C2] 六种末端（含 $\delta=10^9A_n$）下 $n^{1/2}\times$ 角误差稳定；[C3][C4] 两链对 $\varphi_N$、朴素链对 $\varphi_N-\frac\pi2$ 的偏差均为 $O(N^{-1/2})$（$z=i$ 与 $2+i$）；[C5] 实本征值版本；[C6] 定理 B(ii) 的下界有 16 倍余量 |
| `indep3_norm_oscillation.py`（51 s；同上） | 在原指标上对 $D^*D$ 作幂迭代，直接计算 $\lVert R_N-R_{N'}\rVert$；精确核求和得 HS 范数 | [N1] 最大值 $0.999993/1$、$0.499988/0.5$，从不超过 $1/\mathrm{Im}\,z$；[N2] $N^{1/4}\cdot$HS 有界（$0.22\sim0.96$）；[N3] 直径乘 $\lVert P\rVert^2$ 等于 $1/\mathrm{Im}\,z$（含 $z=-3+0.5i$ 时的 $2$） |
| `indep4_cesaro_spectral.py`（49 s；同上） | 圆平均用 Möbius 平均值公式精确计算；谱平均在实轴加密网格上积分 | [V1] Cesàro 平均（对一切 $N$）收敛到 $1.6\times10^{-5}$ 个半径；[V2] 重心距离 $0.8815$、$0.8800$（精确）；[V3] 总质量 $0.999962$；[V4] 峰宽 $4.4\times10^{-4}$，$(5,6)$ 内质量 $0.9986$ |
| `indep5_limit_point_and_classL.py`（20 s；同上） | 极限点链 $C=1.5$、$\lambda=0.5$，在测试向量上比较整列；类 (L) 交错链 $C_\pi=0.5$ | [P1] 向量差 $10^{-36}\to10^{-133}$，对照组不衰减；[P2] 类 (L) 链的 Weyl 值扫过半径为 $1/(2y\lVert P\rVert^2)$ 的圆（推论 D2） |
| `indep6_selection_rules.py`（23 s；同上） | $\kappa_m$ 改由 O3B (16)（Laguerre 路线）计算，并与 mpmath 求积对照；$\theta^{sa}$ 由 $\kappa^{(r)}$ 的逐点最小二乘得到 | [K0] 与求积之差 $\le1.1\times10^{-16}$；[K1] 两链 $\theta^{sa,\rm can}=1.570796$；[K2] κ-匹配的速率；[K3] 命题 C2 的正确规则与印出规则对比（O4R-01）；[K4] 推论 B′(ii) 的子列 |
| `indep7_rate_lemma33.py`（27 s；同上） | 在规范相位下逐点检验 (2) | $j^{5/4}\times$ 相对误差在 $10^3\sim8\times10^5$ 上稳定，四个 $z$、两链、三个解 |
| `indep8_alpha_naive.py`（$<1$ s；同上） | 定理 A(ii) 的闭式 | $n^{3/2}\lvert\alpha_n-(\frac\pi2-\arctan(1/(\sqrt\kappa n^{1/2})))\rvert$ 为常数（三个 $\sigma$、两个 $\lambda$） |
| `rev2_own_checks.py`（24 s；本复核人编写） | sympy 符号核对；60 位 mpmath；对约 2000 个 $N$ 的端到端扫描；$\lambda=\sqrt2$；$\tau_n$ | [M1] Möbius 矩阵笔误（O4R-02）、Plücker 形式、半径代数；[M2] [L] 的读数是舍入噪声（O4R-08）；[M3] $N^{1/2}\lvert\langle e_0,R_Ne_0\rangle-m_{\varphi_N}\rvert\le0.0020$，$N^{1/4}\lVert(R_N-F)e_0\rVert$ 的最小值 $6.044\times10^{-4}$，等于 $2^{1/4}/(w_*\lvert p\rvert)$（定理 B(i)(ii)）；[M4] $\lambda=\sqrt2$ 时 $\lvert p\rvert\approx8.5\times10^4$，提取精度不足；[M5] $\tau_n\asymp n^{-1/4}$ |

数值只作对照，不承担任何结论；本报告对每个严格结论的判断都基于 §3 的手推。

### 4.4 复核人文件清单（`/home/user/work/o4-review/reviewer-scratch-2/`）

| 文件 | sha256 |
|---|---|
| route-c-o4-arch-check.py（作者脚本的原样副本） | fe1e6073c6fbedce05513b27c9eadb931cba2bac4875c1a31bb045e310238308 |
| rerun-route-c-o4-arch-check.out.txt（复跑输出，与库内逐字节一致） | 99d694257bc57d04941ed088acec654a9f68f51b316609a10bc13f0ae678ed5d |
| check_prior.py ／ .out.txt（前一实例编写，只改根路径；输出与前一实例逐字节相同） | c4bca3a8539e371cdf4977a8f3ea25a6632f9449a62345e106dcc4794c4883b4 ／ 52c9980324299c9e651db2c43d6101e82332e3ed83589a19ad7670de81e97433 |
| check_inputs.py ／ .out.txt（同上；输出与前一实例逐字节相同） | 21ed09811b77a10689991a667f0b103e5332007e48a545a3e377593eb20499c2 ／ b8ad5c94f5768f8e89933139c6db7d6e6beeb1c8ab22e73e344e5488d8aee1a1 |
| indep1_direct_index.py ／ .out.txt | 21dd532ea4268efeabf989b89ed446c650d3ca0fece7bd0136977c235297d940 ／ 991e97bcb2cbdca2b831139a2d0a6d1c70e3edbcee664fc41078e18c5fadcc08 |
| indep2_canonical_params.py ／ .out.txt | 8d93cce4a57445e9392d6a47d3c919340d255a6abf00985e779b8eb828ce6e40 ／ ea4e06ff216fa8692c3b6df0b7f44b8b405534756db780d3b08d5a62750de9ba |
| indep3_norm_oscillation.py ／ .out.txt | 46fa5dffa94a53ffa44f1329163e3930f92305383ba00acd70d59bd39bb4c8f2 ／ 5ede5554d8bb7503117aff413741d168c4fffcb9381d1355873bb4e2725aac56 |
| indep4_cesaro_spectral.py ／ .out.txt | 97fc45ef52dd6b58bc54899090b82925093ae47805ee1be6cc15dd83eda01039 ／ a642ad0898192ef3217d0341ff7557f7942fb9d8c77ac119d22cbdc572038fbc |
| indep5_limit_point_and_classL.py ／ .out.txt | 6cf844d0e80c0b10a08557818e5a1201f4bc4f8bca454e94d1330c7b9cba9a02 ／ 1fde567c82d3776568044cb3ef97d8a084a5844362fb328621508b82dc82b4b6 |
| indep6_selection_rules.py ／ .out.txt | 7a8632b5376dd98ba9e505b40be15bae5e2e90be41500ee6efaaf2cdb70afce9 ／ adbaf8a368bf8d1266dc46edf144bc640af2b8d6371c4b6d3649308b3b4b556d |
| indep7_rate_lemma33.py ／ .out.txt | 49e7b3049d8ad46ee38e56c10eda2b7236e79d73896dc18e864beed3a09fa93b ／ 70f4709dcd6afbe061d97a0bfbee0f01a4654375532d5b90576dc36df1c3ac6c |
| indep8_alpha_naive.py ／ .out.txt | 0f32deb15bdf7f84488da10df4006984a0f308707e6d2a8636c2020a4286cb11 ／ 6397b65f0dce49c4978ca7b8637af0a7a718a64a869f83cf1bb03179ee7acf16 |
| rev2_own_checks.py ／ .out.txt（本复核人编写） | de0137fae51a96f06732040d7905359bff7751308ff6b1d35d7a65ee201b24e9 ／ cb04c812113cc94692d1bbc2a52788f81ba67b7b11258b4867ce7e2e11090b59 |
| run_one.sh ／ times.txt（运行与计时） | 482ed503fd68c7bbd99ae64e9b4820f6b43920797721e0a8aa3084eba727c17e ／ 7e340e4883f35852c0197792535bbb93aec24bc280a1fd4639e676f138cf327b |

八个 `indep*.py` 与前一实例草稿中的同名文件逐字节相同（`cmp`）；各 `*.err.txt` 均为空。

## 5. 逐条发现

没有 BLOCKER，没有 MAJOR。八条 MINOR、一条可选。

### O4R-01（MINOR）命题 C2 括注中的规范形式漏了 $+\frac\pi2$

**位置：** 第 203 行（命题 C2）。

**问题：** 主条件 $\Theta^{(r)}_{n_r(k)+1}+\frac\pi2\to\theta^{sa}_r\pmod\pi$ 正确，括注「以规范值写为 $\sqrt{\kappa(n_r(k)+1)}\to\theta^{sa,\rm can}_r\pmod\pi$」错误。由 $\Theta^{(r)}_{n+1}-\Theta^{(r)}_\infty=\sqrt{\kappa(n+1)}+O(n^{-1/2})$（O3B (7)）与 $\theta^{sa,\rm can}_r=\theta^{sa}_r-\Theta^{(r)}_\infty$，正确的规范形式是
$$\sqrt{\kappa(n_r(k)+1)}+\tfrac\pi2\to\theta^{sa,\rm can}_r\pmod\pi .$$
在猜想 6.2 下，这就是 $\sqrt{\kappa(n_r+1)}\to0\pmod\pi$，与推论 B′(ii) 的 $\sqrt{\kappa N_k/2}\to0$ 一致；印出的式子则与推论 B′(ii)、定理 B(i) 的换算互相矛盾。按印出的规则选长，极限是参数相差 $\frac\pi2$ 的延拓，不是 $T_{sa}$。

**证据：**
- 手推如上。
- indep6 [K3]（前一实例编写，本复核人审读并复跑），按两种规则选长后计算 $|g_n-m_{sa}|/r$ 的中位数：

| 规则 | 选出的长度数 | 链 0（$z=i$） | 链 1（$z=i$） | 链 0（$z=2+i$） | 链 1（$z=2+i$） |
|---|---|---|---|---|---|
| 正确规则 | 3633 | $0.0005$ | $0.0018$ | $0.0005$ | $0.0039$ |
| 印出规则 | 3589 | $0.386$ | $0.382$ | $0.571$ | $0.562$ |

**理由：** 证明用的是主条件，命题的结论与证明不受影响；但括注给出的是供读者使用的等价形式，又正落在本次记录要求核对的规范换算上。

**建议的最小修改：** 括注改为「以规范值写为 $\sqrt{\kappa(n_r(k)+1)}+\frac\pi2\to\theta^{sa,\rm can}_r\pmod\pi$」。

### O4R-02（MINOR）两处符号与记号笔误

**位置：** 第 141 行（引理 3.4(e) 证明的单射性一句）；第 227 行（命题 C4(c) 证明）。

**问题：**
1. 印出的矩阵 $\bigl(\begin{smallmatrix}-q_2&q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$ 作用于 $(\cos\theta,\sin\theta)$ 诱导的是 $(q\times b)/(p\times b)=-m[b]$，行列式为 $-p\times q$。这与文中的「行列式 $p\times q$」以及 $m[b]=-(q\times b)/(p\times b)$ 都差一个符号。
2. 「否则 $T^{(0)}_0\subset T^{(0)}_\vartheta$ 亦然」中的 $T^{(0)}_0$ 原意是链 0 的极小算子（O3B 命题 D3(e) 的 $T_0^{(r)}$）。但本文件把 $T^{(r)}_\theta$ 定义为参数 $\theta$ 的延拓，按字面它读作参数为 $0$ 的延拓。这一歧义承自 O3B：$T_0^{(r)}$ 与 $T^{(r)}_0$ 在 LaTeX 中渲染相同。

**证据：** 本复核人 sympy [M1a]：印出的矩阵诱导 $-m[b]$，行列式为 $-p\times q$；$\bigl(\begin{smallmatrix}q_2&-q_1\\ -p_2&p_1\end{smallmatrix}\bigr)$ 诱导 $m[b]$，行列式为 $p\times q$。

**理由：** 单射性只需要行列式非零；第 2 处的逻辑也成立。两处都不影响结论。

**建议的最小修改：**
1. 把矩阵第一行改为 $(q_2,-q_1)$。
2. 改为「否则链 0 的极小算子 $\mathfrak J^{(0)}_0\subset T^{(0)}_\vartheta$ 亦然」，与 §1.1 的 $\mathfrak J_0$ 记号一致。

### O4R-03（MINOR）两处一行即可补足的论证缺口

**位置：**
- 第 141 行：引理 3.4(b) 证明中的「$p$ 对 $z$ 连续……由 (2) 的一致界与逐项连续性」；
- 第 135 行：引理 3.4(d) 的常数对 $K$ 一致；
- 第 227 行：命题 C4(c) 中的「由 (2) 在复紧集上的一致界与 Cauchy 估计」；
- 第 211 行：引理 6.1 的「设 $X$ 为赋范空间」。

**问题：**
1. (2) 给出的界是相对于 $|\beta(u)|$ 的。要推出 $z\mapsto P(z)$ 在 $\ell^2$（以及图范数）中连续、全纯，还需要 $\sup_{z\in K}|\beta(P(z))|<\infty$，文中没有说明；照字面读，这一推理是循环的。受影响的有三处：(b) 在紧集上的正下界、(d) 对 $K$ 一致的常数（要求 $|p|$、$|q|$ 有界）、C4(c) 中 $P(\mu)$ 的全纯性。
2. $X$ 只是赋范空间时，连续函数的 Riemann 积分不一定落在 $X$ 中。

**证据（补法）：**
- O3B 引理 3.2 的证明给出 $|y_j|\le e^{s}|y_{j_*}|$，其中 $s=\sum_j\|\mathfrak r_j\|\le C(1+\sup_K|z|)$；$y_{j_*}(P(z))=V_{j_*}^{-1}W_{j_*}(P(z))$ 是 $z$ 的多项式。故 $\sup_K|\beta(P(z))|\le C_K$。
- 同一估计给出 $|y_\infty-y_j|\le\sum_{k\ge j}\|\mathfrak r_k\|\,e^{s}|y_{j_*}|\to0$ 在 $K$ 上一致成立，所以 $p(z)$、$q(z)$ 连续（实际上是整函数）。
- 引理 6.1 在本文件中只用于 $X=$ HS 类。它是 Hilbert 空间，完备。

**理由：** 所缺的都是例行步骤，所需事实已在被引的证明之中，不改变任何结论。

**建议的最小修改：**
1. 在引理 3.4(b) 的证明中加一句上述补法，(d) 与 C4(c) 引用这一句。
2. 引理 6.1 改为「设 $X$ 为 Banach 空间」。

### O4R-04（MINOR）「与相位选取无关」略强

**位置：** 第 102 行（Q-EQUIVARIANT：「故定理 A、B 的陈述与相位选取无关」）；第 156 行（注 4.1：「陈述不变」）。

**问题：** 设 $\Theta'-\Theta\to c$。则 $T_\theta[\Theta]=T_{\theta+c}[\Theta']$，而 $\theta_n$ 变为 $\theta_n+c+(\Theta'_{n+1}-\Theta_{n+1}-c)$。
- 以 $o(1)$ 形式写的陈述不变。
- 带速率的定理 A（HS 为 $n^{-1/4}$，(4) 为 $n^{-1/2}$）只在 $\Theta'_n-\Theta_n-c=O(n^{-1/2})$ 时保持原速率。规范相位满足这一条件（O3B (7)），定理 B(i) 的证明用的正是这一点。
- 一般的渐近相位（O3B 定义 5.3）只给出 $o(1)$。

**证据：** 手推如上。定理 B(i) 的证明本身也把换算误差 $O(N^{-1/2})$ 显式计入了余项。

**建议的最小修改：** 改为「换到规范相位，或任一满足 $\Theta'-\Theta-c=O(n^{-1/2})$ 的渐近相位时，$\theta_n$ 与 $T_\theta$ 的参数同步平移，带速率的陈述不变；对一般渐近相位，陈述以 $o(1)$ 形式成立」。

### O4R-05（MINOR）命题 C3 末句的条件性在分类中未单列

**位置：**
- 第 207 行：命题 C3 的「在猜想 6.2 下 $T_{sa}$ 不在其中」；
- 第 71 行：输入表中猜想 6.2 一行的「只进入推论 B′、§7 的条件式」；
- 第 270–271 行：§10 的「严格：定理 A、B，命题 C1–C4、D。条件：推论 B′(ii)、§7 的子列部分、推论 D1、D2」。

**问题：** C3 的陈述本身已标明「在猜想 6.2 下」。但输入表与 §10 的分类把 C3 整体列为严格结论，猜想 6.2 的使用位置也漏了 C3。

**证据：** 关于 $T_{sa}$，无条件能说的只有：$T_{sa}$ 属于朴素族，当且仅当 $\theta^{sa,\rm can}_1-\theta^{sa,\rm can}_0\equiv\frac\pi2$；它至多属于朴素族与原截断族二者之一。

**建议的最小修改：**
- 输入表改为「只进入推论 B′(ii)、命题 C3 末句与 §7 的条件式」；
- §10「条件」一栏补上「命题 C3 关于 $T_{sa}$ 的末句」；
- 可在 C3 中补上上述无条件等价式。

### O4R-06（MINOR）适用路线计数的措辞

**位置：** 第 100 行；第 277 行。

**问题：** 稿件写「机制不同的适用路线至少三种：audit_one、audit_two、audit_eight」。但：
- audit_eight 只适用于极限点情形，而本文件的主对象阿基米德链是极限圆；
- audit_two 按表中自述「与 audit_one 等价」「余项需 audit_one」。

所以对主对象而言，独立适用的机制实际是 audit_one（含推论 audit_three）与 audit_two 两种，audit_eight 只覆盖 §8 的极限点区域。另外五条路线已逐条排除并给了理由，在内容上满足共同规则「默认展开至少三种……适用路线较少时说明原因，不凑数」，只是计数的措辞把不适用于主对象的 audit_eight 也算了进去。

**建议的最小修改：** 改为「对阿基米德（极限圆）链，适用的机制是 audit_one（Green 核与渐近，audit_three 为其推论）与 audit_two（Weyl 函数，余项取自 audit_one）；audit_eight 只在极限点区域适用（命题 D）；audit_four–audit_seven 的排除理由见表」，并说明适用路线少于三种的原因。

### O4R-07（MINOR）记录转述与引用不精确

**位置：** 第 53、56、73、83、189、241 行。

**问题：**
1. 第 53 行把 O3U 定理 B′ 概括为「$C_\pi^2<2\pi\lambda^2$ 两链极限圆」，漏了 B′(i) 的条件 $c_*\eta<\frac14$（特别地 $\eta=0$）。本文件只在 §8 使用 O3U：D1 走 (ii) 侧，D2 走 O3B 的类 (L)（$\eta=0$），所以不影响结论。
2. 第 56、83、189 行说「A-PR-ARCHIMEDEAN（THM）的 $4\lambda\sqrt{\pi M}$ 规范」。该记录（THM）只给出 WKB 角 $\theta_m=t_1m^{-1/2}+\cdots$（$t_1=2\sqrt P$）；相位 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta+O(M^{-1/2})$ 写在 A-PR-ARCHIMEDEAN-WKB 推论 4.1（`THM-COND`）与 A-CHAIN-BOUNDARY-PHASE 的 hyp 中。$4\lambda\sqrt{\pi M}$ 是 $t_1$ 部分和的主项；把它当作真解的相位，属于 THM-COND 那一部分。此处只作对照，不承重。
3. 第 73 行把 O1 命题 F 与承重的项并列，但它只在 §9 [T][K] 计算 $\kappa_m$ 时用到。
4. 第 241 行：推论 D1 只需要 O3U 推论 8.1(b) 的弱形式 $(\mathrm S^{\rm w}_{\mathcal P,\sigma})$。写成 $(\mathrm S_{\mathcal P,\sigma})$ 只是假设偏强，结论没有错。

**建议的最小修改：** 逐条改正出处，或各补一句说明。

### O4R-08（MINOR）§9 的证据描述

**位置：** 第 251 行（§9 引言）；第 257、260、265 行（[A]、[T]、[L] 三行）；第 191 行（注 5.2）。

**问题：**
1. [A] 写「从 $10^2$ 到 $10^6$ 不增」，但朴素截断的读数 $0.779\to0.781$、$0.778\to0.783$、$0.638\to0.640$ 略有上升，字面不成立。
2. [T] 写「子列趋于 0」，但链 1 的打印值依次为 $0.0421,0.0192,0.0113,0.0030,0.0192,0.0118,0.0135,0.0074$，并不单调。这是 $O(N_k^{-1/2})$ 量，其常数随 $\lceil\cdot\rceil$ 的小数部分摆动。
3. [L] 的 $10^{-14}\sim3\times10^{-12}$ 是双精度的舍入噪声，而且随 $n$ 增大，并没有显示「趋于 0」的过程。60 位精度下 $|g_{500}-g_{1000}|=1.6\times10^{-38}$、$|g_{1000}-g_{2000}|=9.8\times10^{-54}$（[M2]）：极限点区域的截断收敛极快，在 $n=500$ 时已远低于双精度。
4. 有两个数字在作者输出中找不到。一是 §9 引言的「$\lambda=\sqrt2$ 时 $|p|\sim4\times10^4$」；本复核人粗算得 $|p|\approx8.5\times10^4$，但 $w_*(p\times q)=1.44$，提取精度不足。二是注 5.2 的「谱测度约 0.999」；indep4 [V4] 测得 $(5,6)$ 内为 $0.9986$，支持这一说法。

**理由：** 数值不承重；各条判读（有界、阳性对照、条件式的数值支持）本身都成立。

**建议的最小修改：**
1. [A] 改为「有界，逐十倍程最大值的变化在 $\pm0.005$ 以内」。
2. [T] 改为「子列的偏差为 $O(N_k^{-1/2})$（$0.0004\sim0.04$，链 1 随取整摆动）」。
3. [L] 改为「处于双精度舍入水平（$10^{-14}\sim3\times10^{-12}$），即截断值从 $n=500$ 起已在数值上收敛」，或改用高精度计算。
4. 把 $\lambda=\sqrt2$ 的尝试与 $e_0$ 的谱测度写进脚本输出，或删去这两个具体数字。

### O4R-09（可选）定理 B(ii) 的加强写法与证据改进

1. 定理 B(ii) 证明中的下界对一切 $\vartheta$ 一致，实际给出 $\inf_\varphi\|(R_N(z)-F_z(\varphi))e_0\|\ge cN^{-1/4}$：无论怎样选比较参数，都不能改进阶 $N^{-1/4}$。建议在陈述中写出这一点。渐近常数是 $2^{1/4}\inf_\vartheta|\zeta_\vartheta|=2^{1/4}/(w_*\max_\theta|p\times e(\theta)|)$；[M3] 扫描的最小值 $6.044\times10^{-4}$ 与 $2^{1/4}/(w_*|p|)=6.033\times10^{-4}$ 吻合。
2. [G] 可改报相对误差，因为 $\delta$ 只影响末端的小矩阵元。
3. [T] 可打印全部选定的 $N_k$，以显示 $O(N_k^{-1/2})$ 的趋势。

## 6. 认可的已证范围与未证范围

### 认可的已证范围

以下都是本地严格结论，处置 §5 后可记 reviewed；正式 audit_twenty_seven 不变。

1. **引理 3.1。** 分链；压缩恒等式 $E_NWE_N=-(E_NJE_N)^2-a_N^2e_N\otimes e_N+\rho^2E_NNE_N+cE_N$；「在 $\mathrm{Ran}(I-E_N)$ 上为 $0$」与「补零自伴算子」两种预解嵌入给出同一强预解收敛概念。
2. **引理 3.2。** 截断预解核 $P_{\min}\chi_{\max}$、Weyl 值 (1) 与末端条件向量 $\ell$。
3. **引理 3.3。** 阿基米德 σ 链在显式图卡下的带速率渐近 (2)，对 $z$ 在紧集上一致。
4. **引理 3.4。** $p\times q=1/w_*$；Weyl 圆恰为 $\{m_\theta\}$，半径 $1/(2|\mathrm{Im}\,z|\,\|P\|^2)$；延拓之间的预解差为秩一，其范数的上确界为 $1/|\mathrm{Im}\,z|$。
5. **定理 A。** 对一切 $\sigma>0$、$\lambda>0$、两条链与一切实 $\delta$：
   - 末端修改后截断的预解与 $T^{(r)}_{\Theta_{n+1}+\alpha_n+\pi/2}$ 的预解的 HS 距离 $\le C_Kn^{-1/4}$，常数与 $\delta$ 无关；Weyl 值的误差为 $O(n^{-1/2})$；
   - 原截断 $\alpha_n=0$；朴素截断与原截断相差 $\frac\pi2$。
6. **定理 B（原截断）。**
   - 两链的规范截断参数都是 $\varphi_N+O(N^{-1/2})$，$\varphi_N=\sqrt{\kappa N/2}+\frac\pi2$；
   - HS 余项为 $N^{-1/4}$，且不可改进；固定矩阵元的余项为 $N^{-1/2}$；
   - 子列强预解收敛当且仅当 $\varphi_{N_k}$ 模 $\pi$ 收敛；全部子列极限恰为对角族 $\{T^{\rm can}_{(\varphi,\varphi)}\}$；
   - 原序列既不强预解收敛，也不弱预解收敛；$\langle e_0,R_Ne_0\rangle$ 的极限点集合是整个 Weyl 圆；$\limsup\|R_N-R_{N'}\|=1/|\mathrm{Im}\,z|$。
7. **推论 B′(i)(iii)（无条件）。** $T_{sa}$ 是原截断某个子列的极限，当且仅当两链的规范参数相等；单条链上沿相应子列收敛。
8. **命题 C1–C4（另列对象，不替代原序列）。**
   - C1：κ-匹配截断 HS 收敛到 $T_{sa}$；C2：两链分别选长收敛到 $T_{sa}$（C2 的括注按 O4R-01 改正）；注 6.0 的图卡匹配；
   - C3：朴素截断渐近于两链参数相差 $\frac\pi2$ 的族，与原截断族不相交；
   - C4：Cesàro 平均在 HS 范数下收敛到 $\bar R(z)$；$\bar R$ 不是任何自伴算子的预解；$\langle e_0,\bar R e_0\rangle$ 是密度为 $(\pi w_*\rho_0^2)^{-1}$ 的绝对连续测度的 Stieltjes 变换。
9. **§7。** 上述结论对一切 $\sigma>0$ 成立。以提议选择 $T_{sa}(\sigma)$ 代替 $T_{sa}$ 时，推论 B′(i)(iii)、命题 C1、C2 成立。
10. **命题 D。** 对一般正数列 $a_m$（$b_m=0$），若两条链都是极限点，则原截断强预解收敛到 $\overline{T_0}$（核论证）。

### 条件式（复核认可其条件标注）

- **推论 B′(ii)、§7 的子列部分、命题 C3 的末句：** 以 O3B 猜想 6.2（`NUM`）为条件。C3 末句的分类按 O4R-05 补正。
- **推论 D1：** 以 $(\mathrm S_{\mathcal P,\sigma})$（实际只需其弱形式）与 $C_\pi^2>2\pi\lambda^2$ 为条件，`THM-COND`。
- **推论 D2：** 定性结论。对实际链，以 $(\mathrm S^0_{\mathcal P,\sigma})$ 与 $C_\pi^2<2\pi\lambda^2$ 为条件，`THM-COND`；对具体给定的类 (L) 链则无条件。

### 未证范围（稿件如实列出，复核同意）

- 猜想 6.2，即两链规范参数的值及其相等性。它决定 $T_{sa}$ 是否为原截断的子列极限。
- $\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的任何刻画。
- $\mathcal P\ne\varnothing$ 时的输入：$(\mathrm S_{\mathcal P,\sigma})$ 与 $(\mathrm S^0_{\mathcal P,\sigma})$ 本身、指定实现 (M1)–(M4)、类 (L) 中两链截断参数的联合关系、一般类 (L) 的定量余项、$\eta>0$ 的标架图卡情形、临界情形 $C_\pi^2=2\pi\lambda^2$、极限点区域的余项速率。
- 全 $L^2(\mathbb R)$（含奇扇区）上的截断。

### 对 O4 状态 `partially_proved` 的意见

**同意把 O4 由 `not_started` 记为 `partially_proved`。** 台账 `status_definitions` 规定 `partially_proved` 为「仅部分子命题已证；必须链接证明并标明复核情况」。

阿基米德部分走的是主计划 O4 行允许的「严格证明原截断不收敛」一支：原截断的严格否定，加上对其行为的精确描述。O4 整体仍不能记 `reviewed` 或 `refuted`，原因有二：
1. 一般 $(\mathcal P,\sigma)$ 只有条件式或未解；
2. 即使在 $\mathcal P=\varnothing$、$\sigma=\frac12$，「$T_{sa}$ 是否在子列极限集中」也仍以猜想 6.2 为条件。

`refuted` 要求在原对象、原量词下严格否定，而这里的否定只覆盖阿基米德子范围。正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，子问题 (iii) 未结清。

建议台账这样写：
- `resolved_scope`：「$\mathcal P=\varnothing$、一切 $\sigma>0$、$\lambda>0$：原截断不强、不弱预解收敛（严格否定）；两链联合参数为 $\varphi_N$；子列极限集为对角族；$T_{sa}$ 属于该集当且仅当两链规范参数相等（在猜想 6.2 下成立）」。
- `remaining_gap`：猜想 6.2，以及一般参数所需的输入。

**处置建议。** 八条 MINOR 都在文字、引用、记号与证据描述层面。C2 的括注与 C3 的分类是局部的文字修正，不改变任何数学内容，也不需要改动任何证明。按惯例，处置后做一次增量复核即可。

## 7. 复核人声明

1. **只做复核。** 本复核人只做复核，没有修改被审文件或工作区中的任何文件，也没有开始新研究。全部数学核对、判断与本报告的文字都出自本复核人。
2. **对前一实例草稿的使用。**
   - 只读取 `prior-reviewer-scratch/`。其中的脚本复制到本人草稿区后，先审读，再以 `python3 -I` 复跑。
   - 两个核对脚本只改了根路径（每个脚本两处）；八个独立脚本未作改动。
   - 凡采用其结果之处，都注明「由前一复核实例编写，本复核人审读并复跑」。
3. **写入范围。**
   - 本复核人只在 `/home/user/work/o4-review/reviewer-scratch-2/` 中写文件：本报告、§4.4 所列的脚本与输出、空的 stderr 记录（`*.err.txt`、`rerun-stderr.txt`）与计时文件（`times.txt`、`rerun-time.txt`）。
   - 第一次批量运行独立脚本时，环境中没有 `/usr/bin/time`，运行没有真正执行。由此产生的空输出与计时文件只在本人草稿区内，已删除，随后用 `run_one.sh` 重跑。
   - 没有写 `/home/user/RH`，也没有写工作区的其它位置，包括 `/home/user/work/o4-review/reviewer-scratch/` 与 `full-review-2/` 下的任何文件。
   - 后台运行时，工具框架会在其会话目录中自动保存任务日志。这些日志不是本复核人的脚本写的；全部脚本的输出都重定向到本人草稿区。
4. **禁止事项。**
   - 没有做任何 git 操作；没有运行 session_open.py。
   - 没有联网；没有分配 rev；没有改正式语料。
   - 没有派生其它代理。
5. **运行环境。** 所有 Python 都以 `python3 -I` 运行，只用 numpy、sympy、mpmath。所有脚本都不读取工作区以外的文件；独立脚本不读任何文件；两个核对脚本只读 `full-review-2/`。
6. **经典事实的来源。** 复核所用的经典事实只限 91-SOURCES 清单条目（CLASSIC-JacobiDeficiency、CLASSIC-HermiteOscillator 经 O1）与 00-PROTOCOL-WRITE「背景与外部定理的界线」所列背景：谱定理、Fubini／Tonelli、von Neumann 扩张理论、Hilbert 空间的基本性质，以及 Plücker 恒等式之类的初等代数。本复核人未引用任何未经直读的文献。
