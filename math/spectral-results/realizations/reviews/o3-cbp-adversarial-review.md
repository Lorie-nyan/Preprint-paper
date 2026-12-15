# O3-CANONICAL-BOUNDARY-PARAMETER 完整独立对抗复核报告

被审本地子命题：O3-CANONICAL-BOUNDARY-PARAMETER（Route C 计划 O3 的候选 (e)：$\mathcal P=\varnothing$ 的阿基米德 σ 链上 O3B 猜想 6.2 的证明、指定实现 $T_{sa}(\sigma)$ 的显式边界条件、规范相位与 A-CHAIN-BOUNDARY-PHASE 的 Prüfer 相位的对应）。正式基线 audit_twenty_seven 不变；本报告只做复核，不修改被审文件，不开展新研究，不改写证明。

## 0. 被审对象、哈希、复核方式与操作边界

**被审对象。** 冻结稿 `/home/user/work/o3c-review/full-review/proof.md`（608 行，74 023 字节），实测 sha256 `205a86e0b3be95a406bf28a8a5e8f1716c88e3faef421638d1bae7c136e08d5f`，与要求一致；它与 `library/proofs/route-c-o3-canonical-boundary-parameter.md`、`library/evidence/route-c-o3-cbp-audited-draft.md` 逐字节相同（`cmp`）。下文「第 N 行」指冻结稿的行号。

**复核方式。**
1. 哈希与输入：冻结稿与两份副本；zip 与解包逐文件比对；轮前快照清单与 library 快照；excerpts JSON 中的记录、91-SOURCES 的 CLASSIC 行、plancherel-rotach-bands.md 第 144–200 行、04-ROUTE-C 第 384 行与语料原文逐字比对；91-SOURCES 中 Fejér／Bessel／Wendel 条目的检索；稿件 §1.2、§1.4 的状态、ref、转述与承重标注（§2）。
2. 逐条手推每个严格结论与证明的每一步，并逐处对照 O1、O2、O3U、O3B、O4 原文的式号、引理／定理编号、步骤与量词（§3；引用对照表见 §3 末）。
3. 本次记录提示词、主计划 O3 行、替代路线库 §7（O-B、O-D）与 §8 模板、`records/local-materials.md` 共同执行规则的逐项核对；Q-CONTROL／Q-INDEP／Q-CIRCULAR／Q-EQUIVARIANT（§3）。
4. 证据：作者脚本在复核人草稿区以 `python3 -I` 原样复跑并逐字节比对，§9 表逐项比对；另写与作者脚本不共享代码的独立核验脚本（§4）。

**操作边界（已遵守）。** 只在 `/home/user/work/o3c-review/reviewer-scratch/` 写文件；未写 `/home/user/RH`、未写工作区其它任何位置；未做任何 git 操作；未运行 session_open.py；未联网；未分配 rev；未改正式语料；所有 Python 均以 `python3 -I` 运行（唯一例外：复核中途有一次以 `python3 -`（未加 `-I`）运行了一小段只改写本人脚本文本的补丁代码，当时工作目录为本人草稿区，未读取语料或工作区文件；此后全部严格使用 `-I`，并以 `-I` 重跑了全部脚本；另有一个只改写本报告文字的小补丁脚本曾误写到会话临时目录，随即移入本人草稿区并从原处删除，见 `rev_report_fix1.py`），脚本放在草稿区，以路径参数读取工作区文件，未在语料目录内执行任何东西（Python 3.13.16，numpy 2.5.3、sympy 1.14.0、mpmath 1.3.0；环境无 scipy）。`input-corpus/` 中的脚本（`history/corpus-audit_thirty/toolchain/04-xref.py`、`history/corpus-audit_thirty/toolchain/90-validate.py` 等）一律未执行，只作为数据读取。本报告不引用、也不依赖任何未经直读的文献；复核中用到的经典事实只限于 91-SOURCES 清单条目与背景分析。本任务只有本复核人一位，未派生其它代理。

## 1. 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 6／可选 1。**

全部严格结论都已逐步手推核对，结论成立：引理 3.1（类 (L)、任一渐近相位）、引理 4.1、4.2、引理 5.1–5.4、命题 5.5、定理 A、定理 B (i)–(iii)、推论 C (i)–(iii)、推论 D (i)–(iii)、命题 E (a)–(d)。对 O1、O2、O3U、O3B、O4 的引用，在式号、编号、步骤与量词上都实质准确，没有扩大使用（对照表见 §3.13）。以下关键环节逐一核对过：
- 引理 3.1(b) 的「$o(1)\cdot O(n^{-3/4})$」论证：只需 (8) 的 Wronski 极限存在与 $\psi^{\rm c},\psi^{\rm s}$ 的首项渐近，不需要差分控制；
- §5 的自证完整：Poisson 表示确实来自 O3B 引理 7.2(a) 的证明；引理 5.2(b) 的截断、代换、$h_\pm$ 的光滑性与支撑、共轭与主支、相位常数 $\frac{\alpha\pi}2+\frac\pi4$；引理 5.3 的 $N=\lceil a\rceil$ 次分部积分的边界项与可积性；命题 5.5 的 Chebyshev 估计、平方根恒等式、特征函数的主支与余项常数；
- 定理 A 的常数 $(2\pi)^{-3/4}\lambda^{\sigma-1/2}$、幂次 $m^{-3/4}$、相位 $\sqrt{8\pi\lambda^2m}-\theta_\sigma$；定理 B 的 $m=2j+r$ 换算与 $\mathfrak k^{\sigma,(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$ 的出处；
- 规范与图卡的换算方向（规范 $=$ 图卡 $-\Theta_\infty$）与符号；$\sigma=\frac12$ 时 $\kappa^{(r)}=(-1)^r\sqrt2\,\mathfrak k^{1/2,(r)}$；
- 命题 E 中 O4 引理 3.3 的适用条件（$K=\{\mu\}$、显式图卡、$\beta(u)=(\mathcal A,\mathcal B)(u)$）、$\Theta_{M+1}-\Theta_M=O(M^{-1/2})$、两个 $\Theta_\infty$ 的相消与符号法则 $\Theta\equiv-\theta^{\rm can}\pmod\pi$；
- 推论 D 与 O4 推论 B′、命题 C3、§7 原文的逐字对照。

**承重输入。** 没有 `NUM`、`OPEN`、`THM-COND` 记录或猜想 6.2 进入任何严格证明；O3B (16) 只用于数值；全文不使用 Friedrichs 延拓。Fejér 公式、Bessel 渐近、Wendel 不等式确实不在 91-SOURCES 中（第 221 行还说明 Bessel 型渐近在语料里由缺口承载），稿件在 §5 自证了所需的 $o(1)$ 形式。O3 保持 `partially_proved`，正式 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，推论 D 不是新的 O4 子命题，Z1 未执行。本次记录提示词的各项要求都已满足（§3.12）。

**证据。** 作者脚本以 `python3 -I` 复跑，输出与库内逐字节一致（sha256 `562b817e…`）；§9 表的数字全部对得上。本复核人另写四个与作者脚本不共享代码的独立核验脚本（§4.3），从不同方法确认了全部关键关系，其中包括：
- 以直接求积（不用 O3B (16)，也不用引理 4.1/4.2）算出 $\mathfrak k^\sigma_m$ 到 $m=4\times10^5$，定理 A 的误差恰为 $O(m^{-1/2})$，$R_m=O(m^{-7/4})$；
- 不用图卡的两条路线（渐近拟合；以向后播种参照解按 (8) 求 Wronski 极限）复核定理 B 的完整向量，十种情形误差 $\le2.3\times10^{-7}$；由 Hermite 函数直接求积的 $\kappa^{(r)}$ 给出 $(-1)^r(0,\pi^{-3/4}/2)$；
- 命题 E 在 $\sigma\in\{0.3,0.5,2\}$、两条链上成立；$\sigma=2$ 两链的本征值处 Prüfer 读数收敛到 $-\theta_\sigma$（不是 $+\theta_\sigma$），这些本征值同时满足 O3B 命题 F(c) 的独立判据；
- 推论 D(iii) 沿精确 $N_k$ 在两条链上呈 $O(N^{-1/2})$ 收敛。

**六条 MINOR 都不影响任何定理：**
- O3CR-01：注 8.1(c) 与 P3 的「$\sum\theta_m$ 不是任何解的相位」不准确，应为「不是所论多项式解的相位，常数依赖求和起点」。
- O3CR-02：第 48 行「文献定位」先列 Szegő、Watson 的具体编号又说「不引用其出处」，且编号未经直读，应标为查找线索。
- O3CR-03：路线 audit_five 的排除理由「循环」不准确（实为归结为同类未解的转移问题）；§10 audit_two 未写机制差异。
- O3CR-04：§9 [B] 的「$m\le20$」、[O] 的「$\to0$」（固定容差、只测链 0）与 [A]「两条独立路线」共用数据的描述。
- O3CR-05：四处记录转述与引用不精确（「逐字相同」；观察 5 只陈述单向；「子问题 (i) 中的延拓数据」；§1.2/§1.4 漏列 D1(ii)、定义 5.3、D2(ii)、(2) 与 Hölder／Beta）。
- O3CR-06：§0 第 4 条与第 387 行的集合漏写「$u\in\mathrm{Dom}\,\mathfrak J_{\max}$」；第 307 行漏因子 $x^{\alpha/2}$。

**可选一条：** O3CR-07，证据覆盖的改进（[P] 加 $\sigma\ne\frac12$ 与链 1；[A] 加数据独立的路线；§10 audit_one 引用更强余项的数值佐证）。

建议按 §5 作文字处置；处置不改数学内容时无需再做实质性的增量复核，按 Library 惯例由处置人决定是否安排最终增量复核。

## 2. 哈希与输入核对

### 2.1 哈希与快照

全部机械核对由本复核人自写的 `rev_check_inputs.py`（以 `python3 -I` 运行，只读工作区，只写 stdout）完成，输出 `rev_check_inputs.out.txt`；另以 `sha256sum`、`cmp` 手工复核冻结稿、zip 与作者脚本。

| 项目 | 结果 |
|---|---|
| 冻结稿 sha256 | `205a86e0…08d5f`，与要求一致；与 `library/proofs/route-c-o3-canonical-boundary-parameter.md`、`library/evidence/route-c-o3-cbp-audited-draft.md` 逐字节相同（74 023 字节，608 个换行符，末行有换行） |
| `NCG-RH-audit_twenty_seven.zip` | sha256 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`，与要求一致 |
| zip 与 `input-corpus/` | zip 有 2469 个成员（全部在 `NCG-RH/` 前缀下，无目录项），解包有 2469 个文件；双方都没有多出的文件；逐文件逐字节比较，0 个不同 |
| 内部 `history/corpus-audit_thirty/MANIFEST.json` | 2468 条（`files` 键）的 sha256 与大小全部一致；清单外的文件只有 `history/corpus-audit_thirty/MANIFEST.json` 本身 |
| `records/audit_thirty/records.jsonl` | sha256 `27860187…49fa5`，与 excerpts JSON 记载的 `index_sha256` 一致；excerpts 记载的 `zip_sha256` 也一致 |
| `route-c-o3-cbp-prior-artifacts.json`（428 条） | 与 library 快照逐条比对：0 处改动、0 处缺失。快照共 435 个文件，只多出本次记录 7 个：`route-c/proofs/route-c-o3-canonical-boundary-parameter.md` 与 `evidence/route-c-o3-cbp-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, prior-artifacts.json, prior-metadata.json}` |
| `route-c-o3-cbp-prior-metadata.json` | 三个元数据文件（`README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`）的 base64 解码后 sha256 与所记一致，所记值与 prior-artifacts 一致，且与 library 当前文件一致：本次记录尚未改动导航与台账（与「待复核」相符）；`_note` 记 `file_count` 428 |
| 被复用的已审文件 | O1 `114b4979…`、O2 `3bed2e43…`、O3U `091d1b7b…`、O3B `dca338b2…`、O4 `6ded6d1f…`，以及 `route-c/route-c-plan.md`、`route-c/route-c-alternatives.md`、`records/local-materials.md`、`route-c/route-c-progress.json`、`README.md`、`route-c/proofs/README.md`，全部与轮前清单一致 |
| `git-head.txt`、`git-status.txt` | HEAD `da86ba1b…`；status 中 O1–O4 与本次记录的 Library 文件均为未跟踪的本地新增（三个导航／台账文件相对 HEAD 为已修改，系此前各轮所致，与轮前清单一致），符合「只写 Library、不提交」 |

### 2.2 输入记录逐字核对

- excerpts JSON 的 12 条记录（C-ARCH-JACOBI、CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、A-CHAIN-BOUNDARY-PHASE、A-CM22-EIGVEC-IS-POLYSOL、A-PR-ARCHIMEDEAN、A-PR-ARCHIMEDEAN-WKB、UNVER-DISCRETE-WKB-ERROR、A-CHAIN-IS-CCM24-27、UNVER-C-PROLATE-REALIZATION）在 `records/audit_thirty/records.jsonl` 中各恰有一份，整条（逐键逐值）相同；`missing_records` 为空。状态：THM 八条（C-ARCH-JACOBI、三条 CM22、S-HERMITE-DEFICIENCY、A-CM22-EIGVEC-IS-POLYSOL、A-PR-ARCHIMEDEAN、A-CHAIN-IS-CCM24-27）；`NUM` 一条（A-CHAIN-BOUNDARY-PHASE）；`THM-COND` 一条（A-PR-ARCHIMEDEAN-WKB）；`OPEN` 两条（UNVER-DISCRETE-WKB-ERROR、UNVER-C-PROLATE-REALIZATION）。稿件 §1.2、§1.4 所标状态与之全部一致。
- 91-SOURCES 的 6 个 CLASSIC 行（HermiteOscillator 第 189 行、JacobiDeficiency 第 190 行、MRieszDensity 第 191 行、CarlemanDeterminacy 第 192 行、MeixnerPollaczek 第 195 行、SzegoJacobiDarboux 第 206 行）按所记行号与原文逐字相同；excerpts 列出的 40 个 CLASSIC 稳定名与 91-SOURCES 中出现的全部稳定名完全一致（对称差为空）。
- `route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md` 第 144–200 行与 excerpts 中的摘录逐字相同（按 `\n` 连接）。其中第 147–150 行给出偶链系数与「取 $u_m\mapsto(-1)^mu_m$ 把 CCM24 (12)(13) 的负非对角化为正，对角不变」，第 152–157 行为命题 3（含三点精确反解），第 182–187 行为观察 5（式子是单向的「$\mu\in\mathrm{Sp}\Rightarrow\Theta\equiv\frac\pi2$」，另附两个非本征值的区分性数据）。
- 04-ROUTE-C 第 384 行与摘录逐字相同（「不预设辅助 $\sigma$ 变形具有 adelic 实现」）；§C.2（第 113 行起）的第 115 行确实提到 UNVER-C-PROLATE-REALIZATION，稿件第 143 行的出处「04-ROUTE-C.md §C.2、第 384 行」成立。
- **91-SOURCES 中没有 Fejér 公式、Bessel 渐近、Wendel 不等式的条目。** 逐行检索：「Fejér」只出现在第 150 行（Carathéodory–Fejér，Toeplitz 正定性），与 Laguerre 渐近无关；「Wendel」无；「Bessel」只出现在第 221 行，且该行明说 `CM22-PROLATE-AMPLITUDE-LAW` 所用的「Liouville–Green 与 Bessel 型一致渐近」由缺口 `UNVER-PROLATE-UNIFORM-ASYMPTOTICS` 承载、未入单；「8.22」只出现在第 195 行的 DLMF §18.22 查找线索。所以稿件第 5、48、144 行「不在 91-SOURCES 清单中、§5 自证」的判断正确，自证是必须的（§3.3–§3.7 核对自证是否完整）。

### 2.3 承重核对

承重的只有以下几类，均合规：
- 本地 reviewed 的 O3B、O4、O3U、O1（逐处见 §3 与 §3.13 的对照表）；
- C-ARCH-JACOBI（THM）；CLASSIC-JacobiDeficiency（经 O3B、O3U、O2）；
- A-PR-ARCHIMEDEAN（THM）只作为命题 E 的比较对象的定义（$\cos\theta_m$ 与三点精确反解），不用其证明内容；
- §1.4 末行所列背景：Gamma 函数的函数方程、Beta 积分、对数凸性（由 Hölder 不等式）、$\mathrm{Re}\,p>0$ 时 $\int_0^\infty e^{-pt}t^{a-1}dt=\Gamma(a)p^{-a}$（主支）、Fubini–Tonelli、控制收敛、Riemann–Lebesgue 引理、Chebyshev 不等式、幂级数唯一性、Bernoulli 不等式、中值定理、$\sum_{k<n}k^{-1/2}=2\sqrt n+\zeta(\frac12)+O(n^{-1/2})$。这些都在 00-PROTOCOL-WRITE「背景与外部定理的界线」所说的研究生教材基本工具之内（Riemann–Lebesgue 引理与 Fubini 在该处被点名）。人名结果 Wendel 不等式、Fejér 公式、Bessel 渐近、Laguerre 的 Bessel 积分表示、Bessel 的 Poisson 表示都没有作为外部输入使用：前四者在 §5 自证，Poisson 表示取自 O3B 引理 7.2(a) 的证明（该证明以 Beta 积分逐项积分推出，见 §3.4）。

特别核对的几点：
- 没有任何 `NUM`、`OPEN`、`THM-COND` 记录或 O3B 猜想 6.2 进入严格结论的证明。猜想 6.2 只作为证明目标出现（§0、§1.2、§6、§10）；A-CHAIN-BOUNDARY-PHASE、A-PR-ARCHIMEDEAN-WKB、UNVER-DISCRETE-WKB-ERROR 只出现在命题 E 的解释、注 8.1、§9 与 §10；A-CM22-EIGVEC-IS-POLYSOL 的三个本征值只进 §9 [P]。
- O3B (16)（两项递推）只在 §9 [K][A][O] 中用于数值（作者脚本的 `kappa_seq`），定理 A 的证明只用 (3)(5)(6)，不用 (16)。
- 全文不使用 Friedrichs 延拓（只在路线表 audit_seven 与 §10 的排除路线中出现，理由引 O3B 命题 D3(e)）。
- UNVER-C-PROLATE-REALIZATION 被正确地标为「目标，不是输入」。

### 2.4 转述核对

以下转述与原文一致（逐字或实质）：
- A-PR-ARCHIMEDEAN 命题 3：$\cos\theta_m=(\mu-B_m)/(2\sqrt{A_mA_{m-1}})$；三点精确反解 $\rho\cos\Psi=u_m$，$\rho\sin\Psi=(u_m\cos\theta_m-u_{m+1})/\sin\theta_m$；正规范说明（第 150 行）。本复核人逐项核对了 attempt 文件第 148–149 行的 $A_m=\frac14\sqrt{(4m+1)\cdots(4m+4)}$、$B_m=-(8m^2+2m+\frac12)+16Pm+2P-\frac14$（$P=\pi\lambda^2$）与 (A) 中 $\sigma=\frac12$、$r=0$ 的 $A_j=a_{2j}a_{2j+1}$、$B_j=\rho^2m_j+c-a^2_{2j}-a^2_{2j-1}$ 相等（含第 $0$ 行：$B_0=2\pi\lambda^2-\frac34$），所以「多项式解」在两边是同一个序列（至多差一个非零常数因子，模 $\pi$ 的陈述不受影响，见命题 E(c)）。稿件第 95 行说二者「逐字相同」，实际是写法不同、代入后逐项相等（不影响结论，并入 O3CR-05）。
- A-CHAIN-BOUNDARY-PHASE：观察 5 的三个读数与 $\frac\pi2$ 之差 $\le2.4\times10^{-4}$、两个非本征值 $0.2580$、$0.5098$；观察 6 的两级 Richardson；hyp 中形状取自 A-PR-ARCHIMEDEAN-WKB 推论 4.1（`THM-COND`）；note 的「a proof needs the limit-circle boundary form of the CM22 extension expressed in the chain's Prufer phase, plus UNVER-DISCRETE-WKB-ERROR」；⚠️ 2026-09-14 的「$\sum_m\theta_m$ 与 $\Psi_M$ 相差常数 $-16.4326$（实测）」「Floquet 块转角之和又相差另一个常数」「任何替代量都必须重新定标，照搬 $\pi/2$ 会得到无意义的判据」。
- UNVER-DISCRETE-WKB-ERROR 的 (a)（$u_m$ 对 WKB 解的相对误差阶；数值上 $\Psi_M$ 余项是干净的 $M^{-1/2}$，未证）与 (b)（$c_{1/2}(\mu)$ 的解析值，实测 $-11.60$）。
- A-PR-ARCHIMEDEAN-WKB 推论 4.1 的形状 $\Psi_M=4\lambda\sqrt{\pi M}+\Theta(\mu)+c_{1/2}(\mu)M^{-1/2}+O(M^{-3/2})$ 与推论 4.2 的振幅。
- A-CM22-EIGVEC-IS-POLYSOL：本征向量逐链为多项式解；其 note 的五个本征值中 $\mu_\star,\mu_3,\mu_5=-39.383383,-152.570089,-278.402747$ 属偶链 $\mathcal H^+$，与稿件第 103 行一致。
- S-HERMITE-DEFICIENCY concl (c)（$U(1)^4$ 与 $W_{sa}$ 的位置）；CLASSIC-MeixnerPollaczek 的出处（Szegő 第 V 章 §5.1，第 195 行）；C-ARCH-JACOBI 的两处 ref；CM22 三条的 src 行号（CM22-T1.6 的「512–540」沿用 O1 输入表的写法：陈述 512–524 加 (i)–(iii) 的证明，至 540）。

以下几处转述或出处不够精确（都不承重），见 O3CR-05：
- 稿件第 470 行说 A-CHAIN-BOUNDARY-PHASE「只陈述『本征值 ⇒ $\Theta\equiv\frac\pi2$』」。attempt 文件观察 5 的式子确是单向的，但记录的 name 写的是「CM22's self-adjoint extension, read on the even Hermite chain, IS the quantisation condition」，concl 又以两个非本征值说明「the criterion DISCRIMINATES」，即记录意在刻画（数值上两个方向都有佐证）。更准确的说法是：该记录在数值上把它当作刻画，式子只写了单向。
- 稿件第 596 行「本子命题使 UNVER-C-PROLATE-REALIZATION 子问题 (i) 中 $\mathcal P=\varnothing$ 的延拓数据完全显式」。该记录的子问题 (i) 只问亏指数（「求……极小算子的亏指数」），延拓数据属于主计划 O3 行与子问题 (iii) 的「选定的自伴实现」；O3B 处置 §5 也写明 (e)「不改变 UNVER-C-PROLATE-REALIZATION 子问题 (i) 的覆盖」。这一措辞沿袭了 O3B §0 的「子问题 (i) 中的延拓部分」，不影响任何结论。
- §1.2 第 84 行所列 O3B 的承载项漏了几处实际用到的编号：命题 D1(ii)（解属于 $\mathrm{Dom}\,\mathfrak J_{\max}$，引理 3.1(b) 需要 $\psi^{\rm c},\psi^{\rm s}\in\mathrm{Dom}\,\mathfrak J_{\max}$）、定义 5.3（引理 3.1 的前提）、定理 D2(ii)（推论 C(ii) 引用）、(2)（$\Theta$ 的定义，命题 E 用 $\Theta_{M+1}-\Theta_M=\arg\lambda^+_M$）。

### 2.5 主计划、模板与本次记录提示词

- 主计划 O3 行（`route-c/route-c-plan.md` 第 115 行）：「一般有限素数集、$\sigma>0$ 的亏指数及自伴延拓选择——完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果。双向无界时不擅用 Friedrichs 延拓」。稿件第 78 行逐字引用。
- O3 模板（`records/local-materials.md` 第 155–159 行）与共同执行规则（第 7–17 行）。
- 本次记录提示词：O4 处置 §5 所载（即 O3B 处置 §5 的候选 (e) 加三处最小更新）。逐项核对见 §3.12。

## 3. 逐条数学核对（要点与手推）

下文逐条重推每个严格结论；凡写「✓」处，本复核人已独立推出同一式子。数值佐证见 §4，不代替这里的推导。

### 3.1 引理 3.1（边界值即渐近系数；第 182–206 行）

**适用范围。** 引理对 O3B 的类 (L) 与任一渐近相位 $\Theta$（O3B 定义 5.3）陈述。O3B 命题 D3(c) 明说「用任一渐近相位代替图卡相位，定理 C(b)(c)、命题 D1、定理 D2 都成立（同一个 $w_*$）」，所以 $\psi^{\rm c},\psi^{\rm s}$（$z=0$ 处 $(\mathcal A,\mathcal B)=(1,0),(0,1)$ 的实解）、(8) 与 (4) 在任一渐近相位下都有定义且成立；$\Theta^{\rm can}$ 是渐近相位由 O3B 命题 D3(d) 给出。适用范围的陈述没有扩大。

**(a) 恒等式 (1)。** 对满足第 $j\ge1$ 行的 $f,g$：
$\mathfrak W_n-\mathfrak W_{n-1}=A_nf_ng_{n+1}-A_nf_{n+1}g_n-A_{n-1}f_{n-1}g_n+A_{n-1}f_ng_{n-1}=f_n(A_ng_{n+1}+A_{n-1}g_{n-1})-g_n(A_nf_{n+1}+A_{n-1}f_{n-1})=f_n(z-B_n)g_n-g_n(z-B_n)f_n=0$ ✓（$n\ge1$）。故 $\mathfrak W_n(\psi^{\rm c},\psi^{\rm s})$ 对 $n\ge0$ 为常数，由 O3B (4)（$z_1=z_2=0$）等于 $w_*(1\cdot1-0\cdot0)=w_*$ ✓。展开 $\mathfrak W_n(u,\psi^{\rm s})\psi^{\rm c}_{n+1}-\mathfrak W_n(u,\psi^{\rm c})\psi^{\rm s}_{n+1}$，含 $u_n$ 的两项 $A_nu_n\psi^{\rm s}_{n+1}\psi^{\rm c}_{n+1}$ 相消，余 $A_nu_{n+1}(\psi^{\rm c}_n\psi^{\rm s}_{n+1}-\psi^{\rm s}_n\psi^{\rm c}_{n+1})=u_{n+1}\mathfrak W_n(\psi^{\rm c},\psi^{\rm s})$ ✓。(1) 对任意复序列与一切 $n\ge0$ 成立（$A_n>0$）。

**(b) 渐近式 (2) 与「$o(1)\cdot O(n^{-3/4})$」。** $u\in\mathrm{Dom}\,\mathfrak J_{\max}$ 时，$\alpha_n(u)\to[u,\psi^{\rm s}]/w_*=\mathcal A(u)$、$\beta_n(u)\to-[u,\psi^{\rm c}]/w_*=\mathcal B(u)$：这需要极限 $[u,v]$ 对 $u,v\in\mathrm{Dom}\,\mathfrak J_{\max}$ 存在（O3B 命题 D1(i)）与 $\psi^{\rm c},\psi^{\rm s}\in\mathrm{Dom}\,\mathfrak J_{\max}$（O3B 命题 D1(ii)，稿件未点名此项，见 O3CR-05）✓。按定义 $\psi^{\rm c}_n=n^{-3/4}\cos\Theta_n+o(n^{-3/4})$、$\psi^{\rm s}_n=n^{-3/4}\sin\Theta_n+o(n^{-3/4})$，故 $|\psi^{\rm c}_{n+1}|+|\psi^{\rm s}_{n+1}|=O(n^{-3/4})$，于是 $(\alpha_n-\mathcal A)\psi^{\rm c}_{n+1}+(\beta_n-\mathcal B)\psi^{\rm s}_{n+1}=o(n^{-3/4})$ ✓；再把 $\mathcal A\psi^{\rm c}_{n+1}+\mathcal B\psi^{\rm s}_{n+1}$ 换成 $(n+1)^{-3/4}(\mathcal A\cos\Theta_{n+1}+\mathcal B\sin\Theta_{n+1})+o(n^{-3/4})$ 即得 (2) ✓。论证完整，不需要任何差分控制。（附带地，对 $v\in\mathrm{Dom}\,\mathfrak J_0$，(10) 的尾和与 Cauchy–Schwarz 还给出 $\alpha_n(v),\beta_n(v)=o(n^{-1/4})$，即 $v_n=o(n^{-1})$；稿件不需要这一加强。）

**(c) 唯一性。** 相减并乘 $n^{3/4}$ 得 $(a-\mathcal A)\cos\Theta_n+(b-\mathcal B)\sin\Theta_n\to0$。定义 5.3 要求 $\Theta_n\to+\infty$ 且增量趋于 $0$，故 $\Theta_n\bmod2\pi$ 在圆上稠密（O3B 定理 C(b) 第 4 步的论证逐字适用），复系数也成立 ✓。稿件把这一项称作「稠密性」论证，引用位置正确。

**(d)。** $\mathrm{Dom}\,\mathfrak J_0=\ker(\mathcal A,\mathcal B)$（O3B 命题 D1(iv)）加 (b)(c) ✓。

**注 3.2。** 对 O3B 猜想 6.2「证明所缺：$\mathfrak k^\sigma_m$ 带差分控制的渐近」的回应成立：对已知属于 $\mathrm{Dom}\,\mathfrak J_{\max}$ 的向量，首项渐近带 $o(n^{-3/4})$ 误差就够，差分方面的正则性由 $\mathfrak Ju\in\ell^2$ 经 (8) 提供。这是本稿的关键简化，正确。

### 3.2 引理 4.1、4.2 与 (6)（第 212–242 行）

**引理 4.1。** O3B 引理 7.1(d) 给 $H_\sigma\varphi_m=E_m\varphi_m$，$E_m=4\pi(2m+\sigma)$；乘 $x^{2\sigma-1}$ 得 $E_m\varphi_mx^{2\sigma-1}=-(x^{2\sigma-1}\varphi_m')'+4\pi^2x^{2\sigma+1}\varphi_m$ ✓。在 $[\epsilon,\lambda]$ 上积分：$E_m\int_\epsilon^\lambda\varphi_mx^{2\sigma-1}=-\lambda^{2\sigma-1}\varphi_m'(\lambda)+\epsilon^{2\sigma-1}\varphi_m'(\epsilon)+4\pi^2\int_\epsilon^\lambda x^{2\sigma+1}\varphi_m$；$\varphi_m$ 是 $x^2$ 的多项式乘 $e^{-\pi x^2}$，$\varphi_m'(\epsilon)=O(\epsilon)$，边界项 $O(\epsilon^{2\sigma})\to0$（$\sigma>0$）✓；另两项的被积函数可积（$x^{2\sigma-1}$ 可积），令 $\epsilon\to0$ 得 (3) ✓。界：$\bigl|\int_0^\lambda x^{2\sigma+1}\varphi_m\bigr|=|\langle x^2\mathbf 1_{(0,\lambda]},\varphi_m\rangle_\sigma|\le(\int_0^\lambda x^{2\sigma+3}dx)^{1/2}=\lambda^{\sigma+2}/\sqrt{2\sigma+4}$（$\|\varphi_m\|_\sigma=1$），乘 $4\pi^2/E_m=\pi/(2m+\sigma)$ ✓。这个界只给 $R_m=O(m^{-1})$，相对主项 $m^{-3/4}$ 只是 $O(m^{-1/4})$，但定理 A 只需 $o(m^{-3/4})$，够用 ✓。（数值上 $R_m=O(m^{-7/4})$，见 §4.3 [L41]；稿件 §10 audit_one 的「下一步」也提到对 $R_m$ 再作一次分部积分可改进余项。）

**引理 4.2。** 系数比较：$(-u)^k/k!$ 的系数之差 $\binom{m+\alpha+1}{m-k}-\binom{m+\alpha}{m-k-1}$，提出公因子 $\frac{\Gamma(m+\alpha+1)}{\Gamma(m-k+1)\Gamma(k+\alpha+2)}$ 后为 $(m+\alpha+1)-(m-k)=k+\alpha+1$，再用 $\Gamma(k+\alpha+2)=(k+\alpha+1)\Gamma(k+\alpha+1)$ 得 $\binom{m+\alpha}{m-k}$ ✓。$k=m$ 时第二项按 $1/\Gamma(0)=0$ 为零，等式两边都是 $1$ ✓。$\alpha>-1$ 保证 $k+\alpha+1>0$（显式式与母函数都需要）✓。导数式逐项求导、移指标 ✓。(5)：$F(u)=L^{(\sigma-1)}_m(u)e^{-u/2}$，$F'=e^{-u/2}[-L^{(\sigma)}_{m-1}-\frac12(L^{(\sigma)}_m-L^{(\sigma)}_{m-1})]=-\frac12e^{-u/2}[L^{(\sigma)}_m+L^{(\sigma)}_{m-1}]$，乘 $du/dx=4\pi x$ ✓（$\alpha=\sigma-1>-1$）。$m=0$ 时 $L_{-1}=0$，两式平凡成立。

**(6)。** $-\lambda^{2\sigma-1}\varphi_m'(\lambda)/E_m=\lambda^{2\sigma-1}\cdot2\pi\lambda c_me^{-\pi\lambda^2}[\cdots]/(4\pi(2m+\sigma))=\frac{\lambda^{2\sigma}c_me^{-Y/2}}{2(2m+\sigma)}[L^{(\sigma)}_m(Y)+L^{(\sigma)}_{m-1}(Y)]$，$e^{-\pi\lambda^2}=e^{-Y/2}$ ✓。系数为正，这决定了定理 A 的符号。

### 3.3 引理 5.1（Gamma 比值；第 248–261 行）

(a) 上界：$x+s=(1-s)x+s(x+1)$，对数凸性给 $\Gamma(x+s)\le\Gamma(x)^{1-s}(x\Gamma(x))^s=x^s\Gamma(x)$ ✓。下界：$x+1=s(x+s)+(1-s)(x+s+1)$（展开核对 ✓），$\Gamma(x+1)\le\Gamma(x+s)^s((x+s)\Gamma(x+s))^{1-s}=(x+s)^{1-s}\Gamma(x+s)$，即 $\Gamma(x+s)/(x^s\Gamma(x))\ge(x/(x+s))^{1-s}$ ✓。两个方向都对一切 $x>0$、$s\in[0,1]$ 成立。

(b) $(1+s/x)^{-(1-s)}\ge1-(1-s)s/x\ge1-\frac1{4x}$：Bernoulli 不等式 $(1+y)^{-q}\ge1-qy$ 是凸函数在 $0$ 处的切线不等式，对 $q\ge0$、$y>-1$ 都成立，稿件所限的范围更窄，无碍 ✓；$s(1-s)\le\frac14$ ✓。于是 $1-\frac1{4x}\le\Gamma(x+s)/(x^s\Gamma(x))\le1$ 对一切 $x>0$ 一致，代入 $x+k$（$x>|k|+1$ 时 $x+k>1$，$(x+k)^{-1}\le Cx^{-1}$）✓；整数平移是有限个因子 $1+i/x$ 的积或商 ✓。两个特例的 $(c,d)$ 正确：$c_m^2=4\pi(2\pi)^{\sigma-1}\Gamma(m+1)/\Gamma(m+\sigma)$；$\Gamma(n+\frac\alpha2+\frac34)/\Gamma(n+1)$ ✓。

### 3.4 引理 5.2（Bessel 函数；第 263–283 行）

(a) **出处核对。** O3B 引理 7.2(a) 的证明：「$\nu>-\frac12$ 时，用 Beta 积分 $\int_{-1}^1(1-s^2)^{\nu-1/2}s^{2n}ds=\Gamma(n+\frac12)\Gamma(\nu+\frac12)/\Gamma(n+\nu+1)$ 与 $\Gamma(n+\frac12)=(2n)!\sqrt\pi/(4^nn!)$ 逐项积分，得 $j_\nu(t)=(\sqrt\pi\Gamma(\nu+\frac12))^{-1}\int_{-1}^1(1-s^2)^{\nu-1/2}\cos(ts)ds$，故 $|j_\nu^{(k)}|\le1/\Gamma(\nu+1)$」。稿件乘 $(w/2)^\alpha$ 得 (a)，引用准确，量词（$\alpha>-\frac12$）一致；界 $|J_\alpha|\le(w/2)^\alpha/\Gamma(\alpha+1)$ 来自 $n=0$ 的 Beta 积分 ✓。Poisson 表示因此是已审成果中自证的式子，不是外部输入 ✓。

(b) **代换与截断。** $s=1-v$：$1-s^2=v(2-v)$，$e^{iws}=e^{iw}e^{-iwv}$，$(1-s^2)^{\alpha-1/2}=v^{a-1}(2-v)^{\alpha-1/2}$（$a=\alpha+\frac12$）✓。$\chi_+(1-v)=0$ 当 $v\ge\frac32$，故 $h_+$ 在 $[0,\infty)$ 上光滑、支撑于 $[0,\frac32]$，$h_+(0)=2^{\alpha-1/2}$ ✓；$I_-$ 同理，$\chi_-(-1+v)=1-\chi_+(-1+v)=0$ 当 $v\ge\frac32$，$h_-(0)=2^{\alpha-1/2}$ ✓。**共轭与分支。** $h_-$ 实值，$\int_0^\infty e^{iwv}v^{a-1}h_-dv=\overline{\int_0^\infty e^{-iwv}v^{a-1}h_-dv}=h_-(0)\Gamma(a)\overline{(iw)^{-a}}+o(w^{-a})$，$\overline{(iw)^{-a}}=w^{-a}e^{i\pi a/2}=(-iw)^{-a}$（主支）✓。相加：$2^{\alpha-1/2}\Gamma(a)w^{-a}\cdot2\cos(w-\frac{\pi a}2)$，$\frac{\pi a}2=\frac{(2\alpha+1)\pi}4$ ✓。代回 (a)：$(w/2)^\alpha2^{\alpha+1/2}w^{-\alpha-1/2}/\sqrt\pi=\sqrt{2/(\pi w)}$ ✓，相位常数 $\frac{\alpha\pi}2+\frac\pi4$ ✓。引理 5.3 的证明不用引理 5.2，无循环 ✓。

(c) $\alpha\ge0$ 时 $(0,2]$ 上 $|J_\alpha|\le1/\Gamma(\alpha+1)$，$[1,\infty)$ 上由 (b) 有界 ✓；$\varepsilon_\alpha$ 连续，$w\to0$ 时 $\sqrt wJ_\alpha\to0$，$w\to\infty$ 时 $\to0$，故有界 ✓。

### 3.5 引理 5.3（端点引理；第 285–298 行）

- $g:=h-h(0)e^{-v}$，$g(0)=0$，$vk(v)=\int_0^1vg'(tv)dt=g(v)$ ✓；$k$ 光滑，$k^{(i)}=\int_0^1t^ig^{(i+1)}(tv)dt$ 在有界集上有界；$v\ge v_0$（可取 $v_0\ge1$）时 $k=-h(0)e^{-v}/v$，各阶导数 $O(e^{-v})$ ✓。
- 第一部分：$\mathrm{Re}(1+iw)=1>0$，$\int_0^\infty e^{-(1+iw)v}v^{a-1}dv=\Gamma(a)(1+iw)^{-a}$（主支，背景）；$\arg(1+iw)=\frac\pi2-\arctan\frac1w=\arg(iw)+\arg(1-\frac iw)$，三个辐角都在 $(-\pi,\pi)$ 内且相加不越界，因式分解无分支修正 ✓；$(1-i/w)^{-a}=1+O(w^{-1})$ ✓。
- 第二部分：$\mathsf G=v^ak$，$N=\lceil a\rceil$。$0<v\le1$ 时 $|v^{a-i}|\le v^{a-j}$（$i\le j$）✓，$v\ge1$ 时 $|\mathsf G^{(j)}|\le Cv^ae^{-v}$（$[1,v_0]$ 上有界、其外指数衰减）✓。$j\le N-1$ 时 $a-j\ge a-N+1>0$，$\mathsf G^{(j)}(0^+)=0$ ✓；$j\le N$ 时 $a-j>-1$，$\mathsf G^{(j)}\in L^1$ ✓。$N$ 次分部积分的边界项在 $\epsilon\to0$、$R\to\infty$ 时消失 ✓，得 $(iw)^{-N}\int e^{-iwv}\mathsf G^{(N)}$（整数幂，无分支问题），Riemann–Lebesgue 给 $o(1)$，$w\ge1$、$N\ge a$ 时为 $o(w^{-a})$ ✓。
- 本复核人另以 mpmath 对一个 $C^\infty$ 紧支撑 bump（$h(0)=1$）在 $a\in\{0.3,0.8,2.2\}$ 核对了相位常数 $e^{-i\pi a/2}$：$w^a|I(w)-\Gamma(a)(iw)^{-a}|$ 由 $w=10$ 的 $0.06\sim3.3$ 降到 $w=1000$ 的 $<10^{-4}$（§4.3 [Y3]）。

### 3.6 引理 5.4（Laguerre 的 Bessel 积分表示；第 300–313 行）

第 1 步：$t^{\alpha/2}J_\alpha(2\sqrt{xt})=x^{\alpha/2}\sum_k\frac{(-x)^kt^{k+\alpha}}{k!\Gamma(k+\alpha+1)}$ ✓；$\int_0^\infty e^{-pt}t^{k+\alpha}dt=\Gamma(k+\alpha+1)p^{-k-\alpha-1}$，$p^{-k-\alpha-1}=p^{-\alpha-1}p^{-k}$（同一主支的 $\mathrm{Log}$，整数幂不越界）✓，求和得 $x^{\alpha/2}p^{-\alpha-1}e^{-x/p}$ ✓。Tonelli 的控制：绝对值级数之积分为 $x^{\alpha/2}(\mathrm{Re}\,p)^{-\alpha-1}e^{x/\mathrm{Re}\,p}$；稿件第 307 行漏写因子 $x^{\alpha/2}$，是不影响结论的笔误（并入 O3CR-06）。第 2 步：控制函数 $\sup|J_\alpha|\int e^{-(1-|\tau|)t}t^{\alpha/2}dt<\infty$ 需要 $\alpha\ge0$（引理 5.2(c)），与引理的假设一致 ✓；$p=1-\tau$，$\mathrm{Re}\,p>0$ ✓；$e^xe^{-x/(1-\tau)}=e^{-x\tau/(1-\tau)}$ ✓；O3B (12) 作为 $|\tau|<1$ 上的幂级数恒等式 ✓（实 $\tau\in(-1,1)$ 上比较系数已足够，复 $\tau$ 无妨）。

### 3.7 命题 5.5（固定点 Fejér 型渐近；第 315–337 行）

- 以 $\varepsilon:=\varepsilon_\alpha$ 写 $J_\alpha(w)=\sqrt{2/(\pi w)}[\cos(w-\phi_\alpha)+\varepsilon(w)]$ 对一切 $w>0$ 成立（定义）；$w=2\sqrt{xt}$ 时 $\sqrt{2/(\pi w)}=\pi^{-1/2}(xt)^{-1/4}$ ✓。代入 (7)：被积函数 $e^{-t}t^{n+\alpha/2-1/4}$，$b-1=n+\frac\alpha2-\frac14>-1$，$\int e^{-t}t^{b-1}f(t)dt=\Gamma(b)\mathbb Ef(\xi)$ ✓；前因子 $\frac{\Gamma(b)}{n!}\pi^{-1/2}e^xx^{-\alpha/2-1/4}$ ✓。
- **第 1 步。** $\mathbb P(\xi<b/2)\le\mathbb P(|\xi-b|\ge b/2)\le\mathrm{Var}\,\xi/(b/2)^2=4/b$ ✓；在 $\{\xi\ge b/2\}$ 上 $2\sqrt{x\xi}\ge\sqrt{2xb}$ ✓；$\varepsilon$ 有界且在无穷远趋于 $0$，故 $\mathbb E\varepsilon\to0$ ✓（这里用到的正是引理 5.2(c) 的有界性，$\alpha\ge0$）。
- **第 2 步。** 精确恒等式：令 $s=\sqrt\xi$、$r=\sqrt b$，$s-r-\frac{s^2-r^2}{2r}=-\frac{(s-r)^2}{2r}=-\frac{(\xi-b)^2}{2\sqrt b(\sqrt\xi+\sqrt b)^2}$ ✓；$0\le2\sqrt x\delta_\xi\le\sqrt x(\xi-b)^2/b^{3/2}$（$(\sqrt\xi+\sqrt b)^2\ge b$）✓，期望 $\le\sqrt x\,b^{-1/2}$ ✓。特征函数 $(1-i\varpi)^{-b}$ 取主支，与 $\mathrm{Re}\,p>0$ 的 Laplace 公式一致 ✓。$0<\varpi<1$ 时 $-b[\mathrm{Log}(1-i\varpi)+i\varpi]=b\sum_{k\ge2}(i\varpi)^k/k$，$k=2$ 项 $=-b\varpi^2/2=-x/2$ ✓，余项 $|r_b|\le b\varpi^3/(3(1-\varpi))=x^{3/2}b^{-1/2}/(3(1-\varpi))$ ✓（本复核人数值核对此界，最大比值 $0.999$，§4.3 [Y6]），$|e^{r_b}-1|\le|r_b|e^{|r_b|}$ ✓。
- **第 3 步。** $2\sqrt{xb}=2\sqrt{xn}+O(n^{-1/2})$，$\Gamma(b)/n!=n^{\alpha/2-1/4}(1+O(n^{-1}))$（引理 5.1(b)）✓；$x$ 固定，$e^x\cdot o(1)=e^{x/2}\cdot o(1)$ ✓。所得 (8) 的振幅 $\pi^{-1/2}e^{x/2}x^{-\alpha/2-1/4}n^{\alpha/2-1/4}$ 与相位 $2\sqrt{nx}-\frac{\alpha\pi}2-\frac\pi4$ 正确。数值上误差为 $O(n^{-1/2})$（作者 [F] 与本复核人 [Y5]：40 位 mpmath 递推，$n\le10^6$，$n^{1/2}\times$相对误差在 $0.05\sim5.9$ 之间不增长）。
- 注 5.6 的「经典形式带余项 $O(n^{\alpha/2-3/4})$」与「CLASSIC-SzegoJacobiDarboux 的 Laguerre 对应」都是不承重的说明；前者涉及未入单文献的具体编号，见 O3CR-02。

### 3.8 定理 A（第 341–355 行）

$\frac{\sigma\pi}2+\frac\pi4=\frac{(2\sigma+1)\pi}4=\theta_\sigma$ ✓。$L^{(\sigma)}_{m-1}(Y)$ 同形：$(m-1)^{\sigma/2-1/4}=m^{\sigma/2-1/4}(1+O(m^{-1}))$，$2\sqrt{(m-1)Y}=2\sqrt{mY}+O(m^{-1/2})$，后者以 $|\cos(t+\delta)-\cos t|\le|\delta|$ 并入 $o(1)$ ✓。常数：$\lambda^{2\sigma}\cdot2\sqrt\pi(2\pi)^{(\sigma-1)/2}\cdot2\pi^{-1/2}Y^{-\sigma/2-1/4}/4=\lambda^{2\sigma}(2\pi)^{(\sigma-1)/2}(2\pi)^{-\sigma/2-1/4}\lambda^{-\sigma-1/2}=(2\pi)^{-3/4}\lambda^{\sigma-1/2}$ ✓（sympy 亦核，[Y2]）；$e^{-Y/2}e^{Y/2}=1$ ✓；幂次 $-1+\frac{1-\sigma}2+\frac\sigma2-\frac14=-\frac34$ ✓；相位 $2\sqrt{mY}=\sqrt{8\pi\lambda^2m}$ ✓；$R_m=O(m^{-1})=o(m^{-3/4})$ ✓。所用的命题 5.5 需要 $\alpha=\sigma\ge0$，$x=Y$ 固定 ✓。**独立数值**：本复核人以直接求积（不用 O3B (16)，不用引理 4.1/4.2）算 $\mathfrak k^\sigma_m$ 到 $m=4\times10^5$，七组 $(\sigma,\lambda)$ 上 $m^{1/2}\times$窗口最大误差在四个窗口上恒定（如 $\sigma=\frac12,\lambda=1$ 为 $0.686,0.686,0.686,0.687$），即误差恰为 $O(m^{-1/2})$，强于所证的 $o(1)$（§4.3 [TA]）。

### 3.9 定理 B 与推论 C（第 357–402 行）

**定理 B。** $m=2j+r$：$(2j+r)^{-3/4}=(2j)^{-3/4}(1+O(j^{-1}))$；$\sqrt{8\pi\lambda^2(2j+r)}=\sqrt{\kappa j+\kappa r/2}=\sqrt{\kappa j}+O(j^{-1/2})$；$(2\pi)^{-3/4}2^{-3/4}=(4\pi)^{-3/4}=\pi^{-3/4}/(2\sqrt2)$ ✓。$\mathfrak k^{\sigma,(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$ 的出处：O3B 命题 F(a) 给 $b_\sigma\in\mathrm{Dom}\,T_{\max}$；$T_{\max}=T_0^*$ 与 $\Gamma$ 交换（O2 引理 3.1(ii)），$b_\sigma|_{\ell^2_r}=\frac12(b_\sigma\pm\Gamma b_\sigma)\in\mathrm{Dom}\,T_{\max}$；$T_0=T^0\oplus T^1$ 故 $T_{\max}=(T^0)^*\oplus(T^1)^*$，$U_r$ 把 $\mathrm{Dom}(T^r)^*$ 映到 $\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$（O3B §1.1）；$\mathfrak k^{\sigma,(r)}=i^{-r}b^{(r)}_\sigma$（O3B (15)）✓。O3B 命题 F(c) 的证明本身也以 $\langle\mathfrak J_{\max}b^{(r)}_\sigma,b^{(r)}_\sigma\rangle$ 预设了这一点。于是引理 3.1(c)（$\Theta=\Theta^{\rm can}$）给出完整向量 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(\mathfrak k^{\sigma,(r)})=\rho_\sigma(\cos\theta_\sigma,\sin\theta_\sigma)$，不只是模 $\pi$ 的方向 ✓。
- **规范与图卡的换算方向。** O3B 命题 D3(a)：$\Theta'_n-\Theta_n\to c$ 时系数为 $R_c(\mathcal A,\mathcal B)$。取 $\Theta=$图卡、$\Theta'=\Theta^{\rm can}$，$c=\lim(\sqrt{\kappa n}-\Theta_n)=-\Theta_\infty$（O3B (7)），故 $(\mathcal A^{\rm can},\mathcal B^{\rm can})=R_{-\Theta_\infty}(\mathcal A,\mathcal B)$、方向角「规范 $=$ 图卡 $-\Theta_\infty$」、$T_\theta[\text{图卡}]=T^{\rm can}_{\theta-\Theta_\infty}$（O3B 命题 D3(c)），与第 63–64 行、定理 B(i) 的 $\theta_r(\sigma)=\theta_\sigma+\Theta^{(r)}_\infty$、(ii) 的 $\theta^{sa}_r=\Theta^{(r)}_\infty+\frac\pi2$ 一致 ✓（$R_c$ 的方向本复核人用 sympy 核对，[Y2]；与 O4 §1.1 的「规范参数 $\vartheta=\theta-\Theta_\infty$」也一致）。
- **(ii) 的符号。** $(b_{1/2})_m=i^m\mathfrak k^{1/2}_m$（O3B (15)）$=b_m/\sqrt2=(-i)^m\kappa_m/\sqrt2$（O3B 命题 F(d)、O1 (8)），故 $\mathfrak k^{1/2}_m=(-1)^m\kappa_m/\sqrt2$，$\kappa^{(r)}_j=\kappa_{2j+r}=(-1)^{2j+r}\sqrt2\,\mathfrak k^{1/2}_{2j+r}=(-1)^r\sqrt2\,\mathfrak k^{1/2,(r)}_j$ ✓；$\sqrt2\rho_{1/2}=\pi^{-3/4}/2$ ✓。本复核人从 Hermite 函数直接求积 $\kappa_m$（$m\le10^5$，$\lambda=\sqrt2$），与 $(-1)^m\sqrt2\mathfrak k^{1/2}_m$ 的相对差 $2.4\times10^{-12}$，两链 $\kappa^{(r)}$ 的规范边界值拟合为 $(0,+0.2118886)$ 与 $(0,-0.2118886)$，正是 $(-1)^r(0,\pi^{-3/4}/2)$（§4.3 [H]）。这与 O3B §9 [Q] 的图卡值（链 0 $(0.111921,-0.179926)$）在 $\Theta^{(0)}_\infty\approx3.70\pmod{2\pi}$（O3B [C] 的 $-27.72$）下也相合。
- **(iii)** 线性与 $\sqrt{\kappa j}\bmod2\pi$ 的稠密性 ✓。

**推论 C。**
- (i) 三种描述：O3B (11)（规范相位）给 $\{\mathcal A^{\rm can}\sin\theta_\sigma=\mathcal B^{\rm can}\cos\theta_\sigma\}=\{(\mathcal A^{\rm can},\mathcal B^{\rm can})(u)\in\mathbb C(\cos\theta_\sigma,\sin\theta_\sigma)\}=\{[u,\psi^{\rm can}_{\theta_\sigma}]=0\}$；引理 3.1(b)(c) 把第一式换成渐近形状（$\zeta=0$ 对应 $\mathrm{Dom}\,\mathfrak J_0$）✓；第三式是 O3B 引理 D4 末式，$\overline{b^{(r)}_\sigma}=(-i)^r\mathfrak k^{\sigma,(r)}$ 只差非零常数 ✓。$\psi^{\rm can}_{\theta_\sigma}$ 的唯一性：系数映射是 $z=0$ 处解空间到 $\mathbb C^2$ 的双射（O3B 定理 C(b) 经 D3(c)），且满足该渐近的解其系数唯一，故即使在复解中也唯一，且为实 ✓。稿件 §0 第 26–27 行与推论 C(i) 的 $\sigma=\frac12$ 显示式（第 387 行）漏写「$u\in\mathrm{Dom}\,\mathfrak J_{\max}$」，见 O3CR-06。
- (ii) $2\theta_\sigma=\sigma\pi+\frac\pi2$，$-e^{2i\theta_\sigma}=-ie^{i\sigma\pi}$，$\sigma=\frac12$ 时 $=1$ ✓（O3B 定理 D2(iii) 的 $\mathsf U=\mathrm{diag}(-e^{2i\theta_0},-e^{2i\theta_1})$；参数化本身是 D2(ii)）。
- (iii) O3B 定理 D2(iv)（规范相位）：本征值当且仅当 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(P(\mu))\parallel(\cos\theta_\sigma,\sin\theta_\sigma)$，该向量在 $\mathbb R^2\setminus\{0\}$ 中，故为 $\rho(\cos\theta_\sigma,\sin\theta_\sigma)$，$\rho\in\mathbb R\setminus\{0\}$；反向由系数唯一性 ✓。
- 本复核人对 $\sigma=2$、$\lambda=0.7$ 两链各求出两个本征值（以 $\theta^{\rm can}(\mu)\equiv\theta_\sigma$ 求根），再用 O3B 命题 F(c) 的独立判据 $\lim\mathfrak W_n(P(\mu),\mathfrak k^{\sigma,(r)})=0$（$\mathfrak k$ 用本复核人的求积数据）核对：外推极限与尺度之比 $1\sim6\times10^{-6}$，而 $\mu+0.01$ 处为 $6\sim8\times10^{-4}$；$\sigma=\frac12$、$\lambda=\sqrt2$ 的五个本征值（链 0 三个、链 1 两个）亦然（§4.3 [EV]）。这同时核对了定理 B 与「两条链」的陈述。

### 3.10 推论 D（与 O4 的接口；第 404–422 行）

逐字对照 O4 原文：
- O4 推论 B′(i)：「$T_{sa}$ 是原截断某个子列的强预解极限，当且仅当 $\theta^{sa,\rm can}_0\equiv\theta^{sa,\rm can}_1\pmod\pi$；此时相应子列恰为满足 $\varphi_{N_k}\to\theta^{sa,\rm can}_0\pmod\pi$ 的子列，HS 余项为 $C_K(N_k^{-1/4}+|\varphi_{N_k}-\theta^{sa,\rm can}_0|)$」，$\varphi_N=\sqrt{\kappa N/2}+\frac\pi2$（O4 定理 B）。稿件第 414 行的转述逐项一致 ✓。由定理 B(ii) 两参数都是 $\frac\pi2$，子列条件即 $\sqrt{\kappa N_k/2}\to0\pmod\pi$ ✓。
- O4 推论 B′(ii)（原以猜想 6.2 为条件）：$N_k=\lceil2k^2\pi^2/\kappa\rceil$。核算：$\kappa N_k/2\in[k^2\pi^2,k^2\pi^2+\kappa/2)$，$\sqrt{k^2\pi^2+\epsilon}-k\pi\le\epsilon/(2k\pi)<\kappa/(4k\pi)$ ✓，$N_k\asymp k^2$ 故 $|\varphi_{N_k}-\frac\pi2|=O(N_k^{-1/2})$，HS 余项 $O(N_k^{-1/4})$，且对紧集 $K\subset\mathbb C\setminus\mathbb R$ 一致（O4 定理 B(iii) 的 $\sup_K$）✓。
- O4 命题 C3 末句：「无条件地，$T_{sa}$ 属于朴素截断的子列极限集当且仅当 $\theta^{sa,\rm can}_1-\theta^{sa,\rm can}_0\equiv\frac\pi2\pmod\pi$……在猜想 6.2 下（两参数相等），$T_{sa}$ 不在朴素族中（条件式）」。差为 $0$，结论成立 ✓。
- O4 §7：「推论 B′(i)(iii) 与命题 C1、C2 逐字成立……推论 B′(ii) 的条件改为猜想 6.2 的 $(2\sigma+1)\pi/4$（两链相等），子列为 $\varphi_{N_k}\to(2\sigma+1)\pi/4\pmod\pi$」。$\varphi_{N_k}\to\theta_\sigma$ 即 $\sqrt{\kappa N_k/2}\to\frac{(2\sigma-1)\pi}4\pmod\pi$ ✓；$X_k=k\pi+\frac{(2\sigma-1)\pi}4>0$（$k\ge1$，因 $\sigma>0$）✓，余项核算同上 ✓。
- 「不是新的 O4 子命题」「O4 的文件与台账不改动」「$\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 仍只是提议选择（O3B 命题 F(e)）」的限定都在 ✓。
- 本复核人沿 $N_k=\lceil\frac2\kappa(k\pi+\frac{(2\sigma-1)\pi}4)^2\rceil$（$\sigma=2$、$\lambda=0.7$、$z=i$，两链，1572 个 $N_k\le2.4\times10^6$）核对 $\langle f_0,R^{(r),0}_{n_r(N)}f_0\rangle=-Q_{n+1}/P_{n+1}$ 与 $m_{sa}$（规范边界值由拟合得到，不用图卡）之差：$N^{1/2}\times$距离$/$半径在两链上分别介于 $5.0\sim10.8$ 与 $24.7\sim53.8$，有界；一般 $N$ 的中位数为 $1.27$、$1.80$ 个半径（§4.3 [D]）。作者的 [O] 只测链 0，且用固定容差 $0.005$ 选 $N$，看不出趋于零（O3CR-04）。

### 3.11 命题 E 与注 8.1（第 424–484 行）

**(a)。** (12)：$1-\cos\theta_M=\frac{2\sqrt{A_MA_{M-1}}-\mu+B_M}{2\sqrt{A_MA_{M-1}}}$，代 $B_M=Q_M-A_M-A_{M-1}$ ✓（sympy [Y2]，$A_j>0$）。$Q_M=\kappa M+q_0+O(M^{-1})$、$A_M=4M^2(1+O(M^{-1}))$：O3U 引理 3.2(c) 原文为「$Q_j=\kappa j+\frac\kappa2r+c+1+\mathcal S^{-1}_\infty$，$A_j=\alpha_{m_j}\alpha_{m_j+1}=4j^2(1+\mathcal S^{-1}_\infty)$」，经 O3B 引理 3.4 的证明引用 ✓；另一条直接展开的说法（$a_m=m+\frac{1+\sigma}2+O(m^{-1})$）也对 ✓。$\sqrt{A_j}=g(j)$：$A_j^2=a^2_{m}a^2_{m+1}=(m+1)(m+\sigma)(m+2)(m+1+\sigma)$，$m=2j+r$，故 $e_i\in\{r+1,r+\sigma,r+2,r+1+\sigma\}$，均正 ✓；AM–GM 给 $g\le2t+\bar e$ ✓，$g'=\frac g2\sum\frac1{2t+e_i}\le\frac gt\le2+\bar e$（$t\ge1$）✓，中值定理（$M\ge2$）✓。分子 $\kappa M+O(1)$、分母 $8M^2(1+O(M^{-1}))$ ✓，$\sin^2\theta_M=\frac\kappa{4M}(1+O(M^{-1}))$，$\theta_M\in(0,\pi)$ 故取正根 ✓。与 A-PR-ARCHIMEDEAN 定理 4 的首项 $1-\cos\theta_m=2P/m+\cdots$（$\kappa/8=2\pi\lambda^2=2P$）一致 ✓。

**(b)。** (13)：$u_{M+1}=u_M+y_M/A_M$ 代入定义 ✓（sympy [Y2]）。$(1-\cos\theta_M)/\sin\theta_M=\tan(\theta_M/2)=O(M^{-1/2})$ ✓；$s_M/(A_M\sin\theta_M)=\frac{2\sqrt\kappa M^{3/2}}{4M^2\cdot\frac{\sqrt\kappa}2M^{-1/2}}(1+O(M^{-1}))=1+O(M^{-1})$ ✓。
- **O4 引理 3.3 的适用条件与 $\beta(u)$ 的含义。** 原文：「设 $a=\alpha(\sigma)$（$\sigma>0$），$\lambda>0$，链 $r$，取 O3B 引理 3.4 的显式图卡（门槛 $j_*$，相位 $\Theta$）。对每个紧集 $K\subset\mathbb C$，存在 $C_K$，使对一切 $z\in K$、$z$ 处链方程的每个解 $u$ 与一切 $j\ge j_*$：$|W_j(u)-j^{-3/4}R(-\Theta_j)\beta(u)|\le C_Kj^{-5/4}|\beta(u)|$」；$\beta(u)=(\mathcal A(u),\mathcal B(u))^{\mathsf T}$ 是显式图卡下的 O3B (8) 边界值，$R(t)$ 为转角 $t$ 的旋转（O4 §1.1）。$K=\{\mu\}$（实）合法 ✓。$R(-\Theta_j)\beta=(\mathcal A\cos\Theta_j+\mathcal B\sin\Theta_j,\ -\mathcal A\sin\Theta_j+\mathcal B\cos\Theta_j)$，$W_j=(u_j,y_{j-1}/s_{j-1})$，与第 456 行逐项一致 ✓（O4 证明中的 $V_\infty\Phi_jy_\infty=(\mathfrak p_j/\mathfrak p_\infty)R(-\Theta_j)\beta$ 本复核人亦手算核对）。
- $y_M/s_M$ 取 $j=M+1$：$\Theta_{M+1}-\Theta_M=\arg\lambda^+_M=\frac{\sqrt\kappa}2M^{-1/2}+O(M^{-3/2})$（O3B (2) 与引理 3.4 的证明），三角函数的变化 $O(M^{-1/2})$ 乘 $M^{-3/4}$ 得 $O(M^{-5/4})$；$(M+1)^{-3/4}-M^{-3/4}=O(M^{-7/4})$ ✓。
- 两式右端：$\mathcal A\cos\Theta+\mathcal B\sin\Theta=\rho_u\cos(\Theta-\theta^{\rm ch}_u)$，$\mathcal A\sin\Theta-\mathcal B\cos\Theta=\rho_u\sin(\Theta-\theta^{\rm ch}_u)$ ✓，故 $M^{3/4}\rho_Me^{i\Psi_M}=\rho_ue^{i(\Theta_M-\theta^{\rm ch}_u)}+O(M^{-1/2})$ ✓。**换算方向与符号**：$\theta_u=\theta^{\rm ch}_u-\Theta_\infty$（规范 $=$ 图卡 $-\Theta_\infty$），$\Theta_M=\sqrt{\kappa M}+\Theta_\infty+O(M^{-1/2})$，两个 $\Theta_\infty$ 相消，得 $\sqrt{\kappa M}-\theta_u$ ✓。$|e^{ia}-e^{ib}|\le|a-b|$；取模得振幅式，$\rho_u>0$（$u\ne0$，双射）推出 $\rho_M>0$，相除得相位式 ✓。(11) 的「等价地」应理解为连同振幅式一起等价，措辞可接受。
- **模 $2\pi$ 与模 $\pi$。** (b) 对给定的 $u$ 是模 $2\pi$ 的；(c) 中以 $-u$ 代 $u$ 时 $\Psi_M$ 与 $\theta_u$ 同时改变 $\pi$（$\rho_M\cos\Psi_M=u_M$ 两边变号），正倍数不变，所以模 $\pi$ 的陈述与解的归一无关 ✓，这也解决了 A-PR-ARCHIMEDEAN 的多项式解与 O3B 的 $P^{(r)}(\mu)$ 之间至多一个非零常数因子的差别（§2.4）。
- **(d)** 由推论 C(iii)、定理 B 与 (c)；$\sigma=\frac12$ 时 $-\frac\pi2\equiv\frac\pi2$ ✓。$\Theta(\mu):=-\theta_u$ 与 A-CHAIN-BOUNDARY-PHASE hyp 中形状的 $\Theta(\mu)$ 一致（该形状中 $\Theta(\mu)=\lim(\Psi_M-4\lambda\sqrt{\pi M})$）✓。
- **独立数值**：$\sigma\in\{0.3,0.5,2\}$、两条链、$\mu\in\{-50,0,7.3\}$，$M^{1/2}\times$相位差在 $M=10^3\sim10^6$ 上近似常数，$M^{1/2}\times$相对振幅差有界（$\le0.17$）；在 $\sigma=2$ 的本征值处 $\Psi_M-\sqrt{\kappa M}\bmod\pi$ 以 $M^{-1/2}$ 收敛到 $2.3562=-\theta_\sigma\bmod\pi$，而不是 $\theta_\sigma\bmod\pi=0.7854$——符号法则 $\Theta\equiv-\theta^{\rm can}$ 在它真正起作用的 $\sigma\ne\frac12$ 处得到核对（§4.3 [E][EV]）。作者 [P] 只测 $\sigma=\frac12$、链 0（O3CR-07）。

**注 8.1。**
- (a) 对 O3B 的约定记录（O3B §0 第 7 条与猜想 6.2）的转述准确；「$\sigma=\frac12$ 时 $\frac\pi2$ 对符号不敏感；一般 $\sigma$ 时 Prüfer 型读数在本征值处为 $-\theta_\sigma$」正确。
- (b) 三点都准确且不夸大：观察 5 的条件在 $\sigma=\frac12$ 下对两链、一切 $\lambda$ 成为双向定理（命题 E(d)）；note 所说的「极限圆边界型在链的 Prüfer 相位中的表达」由 O3B 定理 E、定理 B、命题 E 合起来给出，这一结论不再需要 UNVER-DISCRETE-WKB-ERROR；hyp 中的形状对精确反解相位成立。转述观察 5 时说该记录「只陈述『本征值 ⇒』」略为缩小，见 O3CR-05。
- (c) $\theta_m=\frac{\sqrt\kappa}2m^{-1/2}+O(m^{-3/2})$（由 (a)：$\theta=\arccos(1-\epsilon)=\sqrt{2\epsilon}(1+O(\epsilon))$）✓；$\sum_{m=M_1}^{M-1}\theta_m=\sqrt{\kappa M}+C_\Sigma(M_1)+O(M^{-1/2})$ ✓；$\Psi_M-\sum\theta_m\to-\theta_u-C_\Sigma(M_1)$ ✓，与 ⚠️ 2026-09-14「$\sum_m\theta_m$ 与 $\Psi_M$ 相差常数」一致，「Floquet 块转角之和不在本文件范围内」如实。但「$\sum\theta_m$ 不是任何解的相位」（第 476 行；第 164 行 P3 同）不准确：按 (b)，模 $2\pi$ 渐近地 $\sum_{m=M_1}^{M-1}\theta_m$ 正是 $\mu$ 处边界方向为 $-C_\Sigma(M_1)$ 的那个实解的精确反解相位（至多差 $o(1)$）；准确的说法是它不是所论多项式解的相位，且常数依赖求和起点与 $\mu$，见 O3CR-01。
- (d) 「仍未结清」四项列得准确。UNVER-DISCRETE-WKB-ERROR (a) 问的是「$u_m$ 对 WKB 解的相对误差随 $m$ 的阶」；命题 E(b) 给出精确反解振幅与相位以 $O(M^{-1/2})$ 收敛，相当于在包络意义下给出 $O(M^{-1/2})$ 的相对误差阶，但不给展开（「余项是干净的 $M^{-1/2}$」）；称「部分回答」既不夸大也不缩小。(b)（$c_{1/2}$ 的解析值）未动，观察 6 仍为 `NUM`，「缩小而未结清」准确。§9 [P] 的 $-11.81,-11.82,-11.77,-11.69$ 本复核人在精确根 $\mu=-39.383159$ 处独立得到 $-11.82,-11.77,-11.69$（$M=10^4,10^5,10^6$），只是数值，稿件也如此标注。

### 3.12 本次记录提示词、主计划、模板与 Q 检验

**本次记录提示词（O4 处置 §5 所载）逐项核对。**

| 要求 | 稿件 | 判断 |
|---|---|---|
| 至少证明 $\sigma=\frac12$ 时 $W_{sa}$ 偶部两链的「纯正弦」$\theta^{\rm can}=\frac\pi2$ | 定理 B(ii)、推论 C(i)(iii) | 满足 |
| 最好对一切 $\sigma>0$ 得到 $(2\sigma+1)\pi/4$ 与模 $\pi^{-3/4}\lambda^{\sigma-1/2}/(2\sqrt2)$ | 定理 B（完整向量，含符号） | 满足 |
| 把指定实现的边界条件写成显式的 $\lim\mathfrak W_n(u,\psi^{\rm can}_\theta)=0$ | 推论 C(i) 第二种描述 | 满足 |
| 严格说明与 A-CHAIN-BOUNDARY-PHASE 的 Prüfer 读数的关系：能否等同、符号约定、缺哪些输入 | 命题 E（等同与速率）、(c) 的符号法则 $\Theta\equiv-\theta^{\rm can}$、注 8.1（不需 UNVER-DISCRETE-WKB-ERROR 的部分与仍需的部分） | 满足；注 8.1(c) 一处措辞见 O3CR-01 |
| 先比较至少三种适用且机制不同的路线，写明准确输入、域条件、参数损失、未证断点 | §2 路线表：audit_one–audit_four 四条机制不同的适用路线（实变量分部积分加 Laplace 型集中、复变量母函数鞍点、离散求和、Hankel 侧驻相），audit_five–audit_seven 说明了不选或不适用的理由；提示词点名的四种方法（母函数加鞍点／Darboux、Hankel 驻相、(16) 分部求和加固定点渐近、ODE 侧转移）都已比较 | 满足；audit_five 的排除理由「循环」措辞不准，见 O3CR-03 |
| 经典渐近若不在 91-SOURCES，须文件内自证或单列为未入单输入且不承重 | §5 自证 Fejér 型渐近、Bessel 渐近、Wendel 不等式所需的 $o(1)$ 形式；§1.4 单列且标「否（由自证代替）」 | 满足（§2.2 已确认 91-SOURCES 无此三条；§3.3–3.7 确认自证完整）；文献定位一处措辞见 O3CR-02 |
| 不得无依据调用 Friedrichs 延拓 | 全文不用；audit_seven 以 O3B 命题 D3(e) 排除 | 满足 |
| 只得较弱接口时单列，保持 O3 `partially_proved`；数值不冒充一般结论 | 得到完整结论；O3 保持 `partially_proved`（第 46、596 行）；§9 标 `NUM`，各处注明「不承担结论」 | 满足 |
| 不重证已审成果（可引用） | 只引用 O1、O2、O3U、O3B、O4；对照见 §3.13 | 满足 |
| 不开展 O4 的后续子命题或 Z1 | 推论 D 明言只是把 O4 已审条件式与定理 B 合并、不是新的 O4 子命题、O4 文件与台账不改；Z1 只列「拟登记」 | 满足 |
| 只写 Library，不改语料、不运行 session_open.py、不分配 rev、不提交 | §2.1：本次记录只新增 7 个 Library 文件；导航与台账尚未改动 | 满足 |

**主计划 O3 行**（「完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果；双向无界时不擅用 Friedrichs」）：本子命题是 $\mathcal P=\varnothing$ 下延拓数据的显式化，范围陈述（第 5、78、507 行）准确，没有把 $\mathcal P\ne\varnothing$ 或实际链说成已覆盖。**替代路线库 §7**：O-B（缺陷递推端点分类的严格渐近与尾界）——引理 3.1 与定理 A 正是对非解向量的严格首项渐近；O-D（边界型与 Weyl 数据，明确选择的自伴边界条件，不能无依据选 Friedrichs）——推论 C 给出明确边界条件。**§8 模板**：第 505–604 行逐项具备（原目标及量词、断点与最强严格结论、障碍类型及证据强度、各路线的关键引理／输入／损失／是否换对象／已检验到哪步／下一步、本次记录选择的依据、完成的证明及位置、最小断点、原目标是否结清、建议下一项研究任务）；audit_two 一项未在 §10 内写出「与 A 的机制差异」（§2 表中已写）；下一项研究提示词按 Library 惯例留给处置文件 §5（O3B 亦然）。**共同执行规则**：符合。

**Q 检验。**
- Q-CONTROL：[J] 的 $\alpha=\frac12$ 精确情形是有效的阳性对照（$J_{1/2}=\sqrt{2/(\pi w)}\sin w$，$\cos(w-\frac\pi2)=\sin w$）；[A] 两条数值路线方法上独立（一条用 (8) 的 Wronski 量，一条用引理 3.1(c) 的渐近拟合），但数据同出于 O3B (16)（本复核人以直接求积补上数据独立性，§4.3）；[P] 的本征值／非本征值、[O] 的一般 $N$ 都是有意义的阳性／阴性对照。
- Q-INDEP：定理 A 只用 (15) 的积分定义与 §4–§5，不用链递推、数值或本征值 ✓；引理 3.1 只用 O3B 的边界值理论 ✓；命题 E 只用 O3B、O4、O3U 的渐近与 A-PR-ARCHIMEDEAN 的定义 ✓。
- Q-CIRCULAR：$T_{sa}(\sigma)$ 由 $b_\sigma$ 定义，定理 B 计算事先给定对象的参数；猜想 6.2 与 `NUM` 记录都不作前提；(16) 只用于数值 ✓。§5 内部的依赖顺序（5.3→5.2→5.4→5.5→定理 A）无循环 ✓。
- Q-EQUIVARIANT：$\Gamma$（两链）、$SO(2)$（图卡与规范相差 $R_{\Theta_\infty}$）、复共轭（$\mathfrak k$ 实，参数模 $\pi$；命题 E 模 $2\pi$ 跟踪符号）、$\lambda$ 标度（[A] 用了 $\lambda\in\{1,0.7,1.3\}$ 三个值）都已检查 ✓。

### 3.13 对 O1、O2、O3U、O3B、O4 引用的对照表

逐处对照原文，核对式号、编号、步骤与量词。

| 被引处 | 稿件中的用途（行） | 原文核对 |
|---|---|---|
| O3B §0 全文设定 (L)；O3U 推论 7.1（阿基米德链属于 (L)，$C_\pi=0$、$k_\infty=1$） | 设定 (A)、引理 3.1 的范围（54、182） | 一致 |
| O3B §1.1 分链（$T_0=T^0\oplus T^1$，$U_r$，$\mathfrak J^{(r)}_{\max}$） | $\mathfrak k^{\sigma,(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$（69、369） | 一致；$T_{\max}=(T^0)^*\oplus(T^1)^*$ 是正交直和取伴随的直接结果 |
| O3B (2)、引理 3.4 及其证明、(7) | 显式图卡、$\Theta_n=\sqrt{\kappa n}+\Theta_\infty+O(n^{-1/2})$、$\Theta_{M+1}-\Theta_M=\arg\lambda^+_M=O(M^{-1/2})$（60、457、459） | 一致 |
| O3B 定理 C(b)（双射、实性）、第 3 步（Wronski 量为常数）、第 4 步（稠密性）、(3)、(4) | 引理 3.1(a)(c)、推论 C(i)(iii)、命题 E(b)（196、204、393、397、459） | 一致 |
| O3B 命题 D1：(8)、(i)、(ii)、(iii)、(iv) | 引理 3.1(b)(d)、注 3.2（200、206、208） | 一致；(ii)（解属于 $\mathrm{Dom}\,\mathfrak J_{\max}$）被用到但 §1.2 未列（O3CR-05） |
| O3B 定义 5.3 | 引理 3.1 的前提（182、200） | 一致；§1.2 未列（O3CR-05） |
| O3B 定理 D2：(ii) 参数化、(iii) $\mathsf U$ 与 (11)、(iv) 本征值判据 | 推论 C(ii)(iii)、命题 E(c)（64、389、395、397、435） | 一致；(ii) 未在 §1.2 列出（O3CR-05） |
| O3B 命题 D3(a)(c)(d)(e) | 规范与图卡的换算（方向与符号见 §3.9）、$\Theta^{\rm can}$ 是渐近相位、$T_0$ 双向无界（61–64、157、369、371、459） | 一致 |
| O3B 引理 D4 末式 | 推论 C(i) 第三种描述（393） | 一致 |
| O3B 定理 E(i) | $\theta^{sa}_r$ 为 $(\mathcal A,\mathcal B)(\kappa^{(r)})$ 的方向角（373） | 一致 |
| O3B 命题 F：(15)、(a)、(c)、(d)、(e) | $\mathfrak k$ 的定义与 $\mathrm{Dom}\,T_{\max}$ 归属、$T_{sa}(\sigma)$ 的参数、$b_{1/2}=b/\sqrt2$、「提议选择」（69–71、371、422） | 一致 |
| O3B 引理 7.1(a)(c)(d)、(12) | Laguerre 显式式、正交基与 $c_m$、$H_\sigma$ 本征方程、母函数（68、74、215、226、234、313） | 一致 |
| O3B 引理 7.2(a) 的证明 | Bessel 的 Poisson 表示与 Beta 积分（271） | 一致，量词 $\nu>-\frac12$ 相同 |
| O3B §6 猜想 6.2 及其「证明所缺」、§0 第 7 条的 Prüfer 约定 | 证明目标、注 3.2、命题 E 与注 8.1(a)（20–22、208、40、467） | 一致，只作目标与对照 |
| O3B §9 [Q] 的 $0.211895$、(16) 与注 7.4 | Q-CONTROL [A]、§9 数据（169、489） | 一致，只进数值 |
| O3B §8.2 (M1)–(M4) | 断点（46、518、581） | 一致 |
| O3U 引理 3.2(c) | $Q_j=\kappa j+O(1)$、$A_j=4j^2(1+O(j^{-1}))$（89、443） | 一致（原文 $Q_j=\kappa j+\frac\kappa2r+c+1+\mathcal S^{-1}_\infty$） |
| O2 (6) | $Q_j$ 的定义与 $(\mathfrak Ju)_j$ 的差分形式（57） | 一致 |
| O1 (8)、定理 C、推论 D | $b_m=(-i)^m\kappa_m$、$T_{sa}$、非解向量写出的边界条件（71、400） | 一致 |
| O4 §1.1（$T^{\rm can}$ 的定义、$R(t)$、$\beta$） | 第 65 行、命题 E(b) | 一致 |
| O4 引理 3.3 (2) | 命题 E(b) 的 $O(j^{-5/4})$ 余项（455–456） | 一致；紧集 $K=\{\mu\}$、显式图卡、$\beta(u)=(\mathcal A,\mathcal B)(u)$、$j\ge j_*$，量词未扩大 |
| O4 定理 B（$\varphi_N$）、推论 B′(i)(ii)、命题 C3、§7 | 推论 D（408–418） | 逐字一致（§3.10） |

所有引用都在原结论的量词之内，没有扩大使用。

## 4. 证据：复跑、§9 表逐项比对、独立核验脚本

### 4.1 原样复跑

- 把 `library/evidence/route-c-o3-cbp-check.py`（sha256 `5519439b1cb988c62c2e78fc31e435c4fe33638dea5db87db461165907cf02fe`）复制到 reviewer-scratch，逐行审读后以 `python3 -I` 原样运行。该脚本不读任何文件，只写 stdout。
- 用时 70.8 秒（real 1m10.812s），与稿件「约 70 秒」相符；stderr 为空。
- 输出 `rerun-route-c-o3-cbp-check.out.txt` 的 sha256 为 `562b817e4d0e09774fbfdb6dac3f7733f9e6ac2e06d487323e16f35e0c0ba593`，与库内 `route-c-o3-cbp-check.out.txt` **逐字节一致**（`cmp`）。
- 审读脚本所见：[A] 的 Wronski 路线用 $\Phi_n^{-1}V_n^{-1}W_n$ 的图卡值与 $\Theta_\infty$ 的两点外推换到规范坐标（`rot(-Tinf, ·)`，方向与 §3.9 一致）；[P] 用 `thc2 = atan2(pc) - Tinf`（完整方向，模 $2\pi$）与 `atan2` 的精确反解，正是命题 E 的量；$\mathfrak k$ 由 (16) 的一阶递推在双精度下算到 $2.4\times10^6$，误差会线性累积（[A] 的 $10^{-5}$ 级模差与此相符），只供数值，不影响任何结论。

### 4.2 §9 表逐项比对

| 组 | 稿件所述 | 复跑输出 | 判断 |
|---|---|---|---|
| [S] | [S1]–[S8] sympy 全部为真 | S1–S8 全为 True | 一致 |
| [R] | 误差 $1.5\times10^{-17}$、相对 $9.1\times10^{-17}$、相对 $8.9\times10^{-16}$；Wendel 网格为真 | 相同 | 一致 |
| [B] | 四组 $(\sigma,\lambda)$，「$m\le20$」；$\le9.9\times10^{-32}$（$\sigma=0.3$ 为 $5.9\times10^{-21}$） | $4.9\times10^{-32}$、$5.9\times10^{-21}$、$4.9\times10^{-32}$、$9.9\times10^{-32}$ | 数值一致；脚本只取 $m\in\{0,1,2,5,10,20\}$，不是全部 $m\le20$（O3CR-04） |
| [J] | $\le0.062$、$0.000$（精确）、$\le0.672$、$\le3.908$ | 同 | 一致 |
| [F] | $n^{1/2}\times$误差有界：$0.05\sim5.3$ | 最小 $0.050$（$\sigma=0.3$，$n=10^3$），最大 $5.300$（$\sigma=3.7$ 窗口） | 一致 |
| [K] | $m=2\times10^6$ 处 $5.2\times10^{-5}\sim1.3\times10^{-3}$；窗口最大值乘 $m^{1/2}$ 为 $0.12\sim4.18$；误差按 $m^{-1/2}$ | $3.5\times10^{-4},6.0\times10^{-4},1.3\times10^{-3},5.2\times10^{-5},2.7\times10^{-4},3.4\times10^{-4}$；$0.84,1.17,2.25,0.12,4.18,0.73$ | 数值一致。脚本以窗口中点 $\sqrt{1.5\times10^5}$ 乘窗口最大值，只看一个窗口；本复核人的多窗口逐点 $m^{1/2}\times$误差（§4.3 [TA]）给出恒定的 $0.686,0.953,1.839,0.100,3.420,0.593$，正好是作者各值除以 $\sqrt{1.5}$，确认「按 $m^{-1/2}$」 |
| [A] | 角度差 $\le4\times10^{-7}$（Wronski）、$\le1.2\times10^{-4}$（拟合）；模相对差 $\le2.5\times10^{-5}$、$\le6.8\times10^{-6}$；例 $0.1498290$、$1.5707965$ 对 $0.1498279$、$\frac\pi2$ | 本复核人逐行计算：Wronski 角差最大 $4\times10^{-7}$（$\sigma=1.6$，$r=0$），拟合角差最大 $1.24\times10^{-4}$（$\sigma=2$，$r=1$），Wronski 模差最大 $2.5\times10^{-5}$（$\sigma=1.6$），拟合模差最大 $6.8\times10^{-6}$（$\sigma=2$，$r=1$）；例子一致 | 一致 |
| [P] | 各 $\mu$ 下近似常数，$-2.8$ 到 $-59.8$，绝对值随 $-\mu$ 增大；本征值处 $\theta^{\rm can}=1.570791,1.570782,1.570759$；$-\theta^{\rm can}\bmod\pi=0.257291,0.508619$（记录 $0.2580,0.5098$） | 全为负，绝对值从 $2.7989$（$\mu=5$，$M=10^6$）到 $59.7552$（$\mu=-1000$，$M=10^3$）；同一 $\lambda$ 内绝对值随 $-\mu$ 单调增大；其余数值相同 | 一致。本征值处 $\theta^{\rm can}$ 与 $\frac\pi2$ 的偏差（$5\times10^{-6}\sim3.7\times10^{-5}$）来自记录本征值本身的精度（本复核人求得的链本征值与记录值相对差 $4\sim9\times10^{-6}$，与 O3B 复核的「$\le7\times10^{-6}$」同量级，§4.3 [EV]） |
| [O] | 预言「选出的 $N$ 上 $\to0$」；选出 $N$（容差 $0.005$）$0.0126\sim0.0321$；一般 $N$ 中位数 $1.275$、最大 $2.002$ | 同 | 数值一致；但固定容差下的八个值看不出趋于零（量级正是容差造成的参数偏移），只测链 0（O3CR-04）。本复核人沿精确 $N_k$ 两链核对了 $O(N^{-1/2})$ 衰减（§4.3 [D]） |

§9 引言的「约 70 秒」「输出逐字节可复现」「$\mathfrak k$ 计算到 $m=2.4\times10^6$」「链方程推进到 $j=1.2\times10^6$」「$j_*=10$」「$n_0=2.5\times10^5$ 与 $4n_0$」都与脚本相符。正文中的其余数值（第 169 行 $0.211895$／$0.149829$ 与比值 $\sqrt2$〔实为 $1.414246$〕，第 377、420、484 行）也都能在复跑输出或 O3B §9 中找到。

### 4.3 独立核验脚本

均由本复核人编写，不与作者脚本共享代码，以 `python3 -I` 运行，只读本人草稿区的中间数据（`kq_*.npy`，由 indep1 生成），stderr 全部为空。

| 脚本（用时） | 与作者方法的差异 | 关键结果 |
|---|---|---|
| `rev_check_inputs.py`（1 s） | — | §2 的全部机械核对 |
| `rev_indep1_quadrature_thmA.py`（110 s） | $\mathfrak k^\sigma_m$ 由**直接求积**得到（$x$ 上复合 Gauss–Legendre，$x=0$ 处二进加密，面板分辨 $L_m(2\pi x^2)$ 的振荡，正交 Laguerre 函数递推在节点上向量化），不用 O3B (16)，也不用稿件的引理 4.1/4.2 | [Q0] 与 mpmath 直接求积之差 $\le2.8\times10^{-16}$（$\sigma=0.3$ 为 $5.2\times10^{-13}$）；[Q1] 两种节点密度、双精度与扩展精度递推的差 $\le1.1\times10^{-10}$（窗口 $[9\times10^4,10^5)$ 内相对 $10^{-8}$）；[TA] 定理 A：七组 $(\sigma,\lambda)$（含 $\lambda=\sqrt2$、$\sigma=3.7$），$m\le4\times10^5$，$m^{1/2}\times$误差的窗口最大值在四个窗口上恒定（$0.686$、$1.839$、$2.826$、$0.953$、$0.100$、$3.420$、$0.593$）；[L41] $R_m=\mathfrak k_m-D_m$（$D_m$ 由 40 位 mpmath 递推）满足 (3) 的界，且 $m^{7/4}R_m$ 有界（$0.01\sim0.81$），即 $R_m=O(m^{-7/4})$，远小于界 $O(m^{-1})$ |
| `rev_indep2_boundary_values.py`（45 s） | 不用图卡：(F) 以基 $j^{-3/4-k/2}\{\cos,\sin\}(\sqrt{\kappa j})$（$k\le2$）拟合 $\mathfrak k^{\sigma,(r)}$；(W′) 以 (8) 的定义：从 $j=2\times10^6$ 向后递推、按 $\cos/\sin\sqrt{\kappa j}$ 播种的 $z=0$ 参照解（规范值由带 $3\phi$ 谐波的拟合得到），Wronski 极限以 $\{1,n^{-1/2},n^{-1}\}\times\{1,\cos2\phi,\sin2\phi\}$ 外推；数据来自 indep1 的求积；解用差分形式 $x_{j+1}=x_j+y_j/A_j$ 递推 | 五组 $(\sigma,\lambda)$、两链共十种情形，(F) 与预言 $\rho_\sigma(\cos\theta_\sigma,\sin\theta_\sigma)$（完整向量，含符号）之差 $\le2.2\times10^{-7}$，(W′) $\le2.3\times10^{-7}$；参照解的 Wronski 常数与 $w_*$×拟合行列式之比偏离 $1$ 不超过 $2.2\times10^{-9}$。另以前向 $P(0)$、$Q(0)$ 作参照的 (W) 在 $\lambda=\sqrt2$ 时病态（$P(0)$ 极大，$p$、$q$ 几乎平行，$w_*p\times q=1.0063$），误差 $1.6\times10^{-3}$，这是数值方法的伪影，(W′) 已消除；其它情形 (W) $\le5.1\times10^{-7}$。[H] 由 Hermite 函数直接求积的 $\kappa_m$ 与 $(-1)^m\sqrt2\,\mathfrak k^{1/2}_m$ 的相对差 $2.4\times10^{-12}$（$m\le10^5$），$\kappa^{(r)}$ 的规范边界值 $(0,+0.2118886)$、$(0,-0.2118886)$，即定理 B(ii) 的 $(-1)^r(0,\pi^{-3/4}/2)$ |
| `rev_indep3_pruefer_eigen_O4.py`（125 s） | 命题 E 的 $\theta_u$ 由拟合得到（不用图卡）；扩展到 $\sigma\ne\frac12$ 与链 1；本征值用独立的命题 F(c) 判据复核；推论 D(iii) 沿精确 $N_k$、两链 | [E] $\sigma\in\{0.3,0.5,2\}$、两链、$\mu\in\{-50,0,7.3\}$ 共 18 种情形，$M^{1/2}\times$相位差在 $M=10^3\sim10^6$ 上近似常数（如 $-6.74,-6.75,-6.75,-6.69$），$M^{1/2}\times$相对振幅差 $\le0.17$；[EV] $\sigma=2$、$\lambda=0.7$：链 0 本征值 $-130.602409$、$-81.574098$，链 1 本征值 $-105.171235$、$-59.950416$；$\sigma=\frac12$、$\lambda=\sqrt2$：$-39.383159$、$-152.569254$、$-278.400376$（链 0），$-94.280767$、$-214.006230$（链 1）；在这些点上命题 F(c) 的 $\lim\mathfrak W_n(P,\mathfrak k)$ 与尺度之比为 $1.0\times10^{-6}\sim1.7\times10^{-5}$，$\mu+0.01$ 处为 $2.2\sim7.6\times10^{-4}$；$\Psi_M-\sqrt{\kappa M}\bmod\pi$ 以 $M^{-1/2}$ 收敛到 $-\theta_\sigma\bmod\pi$（$\sigma=2$ 时为 $2.3562$，不是 $0.7854$）；[D] 两链 $N^{1/2}\times\lvert g_N-m_{sa}\rvert/$半径介于 $5.0\sim10.8$ 与 $24.7\sim53.8$，一般 $N$ 中位数 $1.27$、$1.80$，最大 $2.00$ |
| `rev_indep4_classics.py`（184 s） | sympy／mpmath，参数与作者不同 | [Y1] (4) 对符号 $\alpha$（$m\le8$，含 $k=m$）、(5) 对符号 $\sigma$（$m\le6$）、显式系数与 O3B (12) 的系数（$m\le5$）全真；[Y2] (1)、(12)、(13)、定理 A/B 常数、$\mathsf U$、$R_c$ 的方向全真；[Y3] 引理 5.3 的相位常数（光滑 bump，$a\in\{0.3,0.8,2.2\}$）：$w^a\times$误差由 $w=10$ 的 $0.06\sim3.3$ 降到 $w=1000$ 的 $<10^{-4}$；[Y4] 引理 5.2(b) 经 $I(w)$：$w\times$相对误差有界；[Y5] 命题 5.5：40 位 mpmath 递推（$n\le10^4$ 与 `mpmath.laguerre` 一致到 $10^{-25}$），$n^{1/2}\times$误差在 $0.05\sim5.9$ 之间，到 $n=10^6$ 不增长；[Y6] 余项界成立（最大比值 $0.999$）；[Y7] Wendel（400 个随机点）与 (7)（三组新参数，相对误差 $\le8.5\times10^{-15}$） |

数值只作对照，不承担任何结论；本报告对每个严格结论的判断都基于 §3 的手推。

### 4.4 复核人文件清单（`/home/user/work/o3c-review/reviewer-scratch/`）

| 文件 | sha256 |
|---|---|
| route-c-o3-cbp-check.py（作者脚本的原样副本） | 5519439b1cb988c62c2e78fc31e435c4fe33638dea5db87db461165907cf02fe |
| rerun-route-c-o3-cbp-check.out.txt（复跑输出，与库内逐字节一致）／ rerun-time.txt | 562b817e4d0e09774fbfdb6dac3f7733f9e6ac2e06d487323e16f35e0c0ba593 ／ 1d91b7003421f8afeadf3690519dece649f33750a22eded60abebe71eab78783 |
| rev_check_inputs.py ／ .out.txt | 6a63e977986d3d6a5034b11ff163d53d8ed2b5660128bf082b15f3895d14d42e ／ 9d0d181e767df1c51620e992c9cb5e5cced958e46c0dd3ec9bf3bfa1c83182b7 |
| rev_indep1_quadrature_thmA.py ／ .out.txt | 74cb7e8379abc7738ed2176188c2034c4520ddf09fe420371dffa448bafa3e6a ／ ba57f117570f766b97b16bcec8ed44e6620a9d2c50c24c0a7cc900d95ab49ad0 |
| rev_indep2_boundary_values.py ／ .out.txt | 1bac41128df541d9aaee13177562b064f7fe9f3542594b8e5116fffc3abfdb61 ／ 9e7e61969634c8494b1e9c6247593da54698eab39d3eda6951315c5f92a47389 |
| rev_indep3_pruefer_eigen_O4.py ／ .out.txt | cfa3ed803655d9ef400f7701ed1c84d996eae12b801eaca982a193fa02e1e391 ／ 1ffbb18ee3d52bed532adf771d861be343015b21976267647bc358beac6555a3 |
| rev_indep4_classics.py ／ .out.txt ／ rev_indep4_time.txt | 80683ed61be4b4a7d63a8952461f8ca780dad3bdd2181539d9916f2c1a04f4be ／ 9d209b15adc2c26c77edd81709dceed70759c06559eb863438291a8fe086fa4b ／ 33b9307e11f2aad08dbed8be7a6594bcaceee8bd0fcbcb68a0f945aaa8ffc407 |
| kq_*.npy（indep1 的求积数据，七个） | 0.3/1：d8ff1e04…；0.5/1：7d1e1a73…；0.5/√2：3f0f76c9…；1.6/1.3：33c3307f…；1/0.6：a709a598…；2/0.7：351b38c7…；3.7/1.5：4d8c7750… |
| rev_report_fix1.py ／ rev_report_fix2.py ／ rev_report_fix3.py ／ rev_report_fix4.py（只改写本报告文字的小补丁脚本；后两个的 sha256 见最终回复） | 81d0fe9b0a4ddee9ae537a7be99e2555403fe6906107f3e25c101f96a98f09f7 ／ 8f659c5bbc303c4caa944afd954bfe5dcd5b49c0652c5887468d1614a2e1065d |
| 各 `*.err.txt`（六个） | 全部为空（e3b0c442…） |

## 5. 逐条发现

没有 BLOCKER，没有 MAJOR。六条 MINOR、一条可选。

### O3CR-01（MINOR）「$\sum\theta_m$ 不是任何解的相位」不准确

**位置：** 第 476 行（注 8.1(c)）；第 164 行（P3）；第 574 行（排除路线中的「不是解的相位」）。

**问题：** 对给定实 $\mu$，实解 $u$ 的规范边界方向 $\theta_u$ 可取 $\mathbb R/2\pi\mathbb Z$ 中任意值（边界映射是实解空间到 $\mathbb R^2$ 的双射）；而 $\sum_{m=M_1}^{M-1}\theta_m=\sqrt{\kappa M}+C_\Sigma(M_1)+O(M^{-1/2})$。按命题 E(b)，它模 $2\pi$ 渐近地（相差 $O(M^{-1/2})$）就是 $\theta_u\equiv-C_\Sigma(M_1)$ 的那个解的精确反解相位。所以「不是任何解的相位」按渐近意义读是错的；按精确意义读则是平凡的（任何精确反解相位的增量都不恒等于 $\theta_M$）。⚠️ 2026-09-14 真正说的是：$\sum\theta_m$ 不是所论多项式解的相位，二者相差一个依赖求和起点 $M_1$（与 $\mu$）的常数，所以 $\frac\pi2$ 不能搬过去。

**为何重要：** 注 8.1(c) 正是本次记录提示词要求严格说明与 ⚠️ 2026-09-14 关系的地方，P3 的排除理由也用了这句话。P3 不可用、警示成立这两个结论都不受影响。

**建议的文字修正：** 第 476 行改为「$\sum\theta_m$ 不是所论多项式解 $P^{(r)}(\mu)$ 的 Prüfer 相位：二者模 $2\pi$ 相差依赖于求和起点 $M_1$ 与 $\mu$ 的常数 $-\theta_u-C_\Sigma(M_1)$（按 (b)，它只与边界方向为 $-C_\Sigma(M_1)$ 的那个解的相位渐近一致），所以 $\frac\pi2$ 不能搬到它上面」；第 164、574 行相应改为「不是所论解的相位」。

### O3CR-02（MINOR）文献定位的措辞自相矛盾，所列编号未经直读

**位置：** 第 48 行；注 5.6（第 337 行）。

**问题：** 第 48 行先写「Fejér 公式（Szegő《Orthogonal Polynomials》定理 8.22.2，带更强的余项）、Bessel 函数渐近（Watson《Treatise》§7.21）」，紧接着说「本文件不引用其出处」，前后矛盾。这些书与编号不在 91-SOURCES 清单中，语料与本次记录输入中也没有直读核对的记录（91-SOURCES 第 221 行说 Bessel 型一致渐近由缺口 UNVER-PROLATE-UNIFORM-ASYMPTOTICS 承载）。注 5.6 的「经典形式带余项 $O(n^{\alpha/2-3/4})$」也是对未入单文献的转述。本复核人不依赖未经直读的文献，无法核对这些编号。

**为何重要：** 不承重；但与 Library 一贯的写法（O3B「文献定位」：「不依赖未经直读的文献」；91-SOURCES 对 DLMF 写「查找线索」）不一致，且字面自相矛盾。

**建议的文字修正：** 把编号标为「查找线索，未经直读核对」（或删去编号），把「本文件不引用其出处」改为「本文件不以其为输入」；注 5.6 的余项说法同样加「（查找线索）」或删去。

### O3CR-03（MINOR）audit_five 的排除理由「循环」不准确；§10 audit_two 未写机制差异

**位置：** 第 155 行（路线表 audit_five「循环；不选」）、第 159 行（「audit_five 循环」）、第 561 行（「循环，排除」）；第 537–543 行（§10 audit_two）。

**问题：** audit_five 不是循环论证。它把问题转化为试验向量（$\log$ 型与正则型）的规范边界值，而这需要 $n\to\infty$ 与 $x=\lambda$ 之间的转移定理——正是 O3B 猜想 6.2「证明所缺」所列的两种途径之一。表中的说明（「求试验向量的规范边界值是同类问题，需……转移定理」）本身正确，但标签「循环」把「归结为同类未解问题」说成了逻辑循环。另外 §8 模板要求「路线 B……说明与 A 的机制差异」，§10 的 audit_two 条目没有写（§2 表中已写）。

**为何重要：** 本次记录提示词要求核对排除理由，且点名了「ODE 侧在奇点 $x=\lambda$ 的边界转移」。适用路线的计数（audit_one–audit_four 四条）不受影响。

**建议的文字修正：** 三处「循环」改为「归结为同类未解问题（需 $x=\lambda$ 与 $n\to\infty$ 之间的转移定理）；不选」；§10 audit_two 补一句「与 audit_one 的机制差异：复变量的系数渐近（鞍点），而非实变量的端点分部积分与 Gamma 分布集中」。

### O3CR-04（MINOR）§9 的三处证据描述

**位置：** 第 497 行（[B]）；第 503 行（[O]）；第 169、377、501 行（[A]）。

**问题：**
1. [B] 写「$m\le20$」，脚本只取 $m\in\{0,1,2,5,10,20\}$。
2. [O] 的「预言」栏写「选出的 $N$ 上 $\to0$」，但脚本以固定容差 $0.005$ 选 $N$，打印的八个值 $0.0126\sim0.0321$ 不显示趋势（其量级正是容差带来的参数偏移），且只测链 0。判读「子列选择与 $\theta_\sigma$ 相符」成立，「$\to0$」没有被这组输出显示。
3. [A] 的两条路线方法上独立，但共用同一组由 O3B (16) 在双精度下算出的 $\mathfrak k$ 数据，「两条独立数值路线」宜注明这一点。

**证据：** 本复核人 indep3 [D] 沿精确的 $N_k$（1572 个，两链）显示 $N^{1/2}\times$距离$/$半径有界（链 0：$5.0\sim10.8$；链 1：$24.7\sim53.8$），即 $O(N^{-1/2})$ 衰减；indep1、indep2 以直接求积的独立数据复核了 [K][A]（§4.3）。

**为何重要：** 都不承重；但 §9 的描述应与输出逐项相符。

**建议的文字修正：** [B] 改为「$m\in\{0,1,2,5,10,20\}$」；[O] 的预言改为「选出的 $N$ 上距离为 $O(\text{容差})+O(N^{-1/2})$；一般 $N$ 扫满」，或改为沿精确 $N_k$ 输出并加链 1；[A] 注明「两条路线共用由 (16) 算出的数据」。

### O3CR-05（MINOR）记录转述与引用不精确（四处）

**位置：** 第 95 行；第 470 行（及第 97 行）；第 596 行；第 84–85 行（§1.2 的 O3B 承载清单）与第 145 行（§1.4 末行）。

**问题：**
1. 第 95 行说 attempt 文件的 $A_m$、$B_m$ 与 (A) 中 $\sigma=\frac12$、$r=0$ 的链「逐字相同」；实际写法不同（$\frac14\sqrt{(4m+1)\cdots(4m+4)}$、$-(8m^2+2m+\frac12)+16Pm+2P-\frac14$），代入后逐项相等（本复核人逐项核对，含第 $0$ 行）。
2. 第 470 行说 A-CHAIN-BOUNDARY-PHASE「只陈述『本征值 ⇒ $\Theta\equiv\frac\pi2$』」。attempt 文件观察 5 的式子确是单向的，但记录 name 为「CM22's self-adjoint extension, read on the even Hermite chain, IS the quantisation condition」，concl 并以两个非本征值说明「the criterion DISCRIMINATES」：记录在数值上把它当作刻画。「只陈述单向」略为缩小了原记录。
3. 第 596 行「使 UNVER-C-PROLATE-REALIZATION 子问题 (i) 中 $\mathcal P=\varnothing$ 的延拓数据完全显式」：该记录的子问题 (i) 只问亏指数；延拓数据属于主计划 O3 行，并在子问题 (iii)「对选定的自伴实现」中出现。O3B 处置 §5 写明 (e)「不改变 UNVER-C-PROLATE-REALIZATION 子问题 (i) 的覆盖」。（措辞承自 O3B §0 的「子问题 (i) 中的延拓部分」。）
4. §1.2 所列 O3B 承载项漏了实际用到的命题 D1(ii)（解属于 $\mathrm{Dom}\,\mathfrak J_{\max}$；引理 3.1(b) 需要 $\psi^{\rm c},\psi^{\rm s}\in\mathrm{Dom}\,\mathfrak J_{\max}$）、定义 5.3（引理 3.1 的前提）、定理 D2(ii)（推论 C(ii) 引用）、(2)（命题 E 用 $\Theta_{M+1}-\Theta_M=\arg\lambda^+_M$）；§1.4 末行的背景未列第 246 行对数凸性所用的 Hölder 不等式与（经 O3B 引理 7.2(a) 的）Beta 积分。

**为何重要：** 都不承重，结论不变；但 §1.2、§1.4 的作用正是给出准确承载，本次记录提示词也要求核对转述。

**建议的文字修正：**
1. 「逐字相同」改为「代入后逐项相等」。
2. 改为「该记录的式子只写单向（其 name 与两个非本征值的数据表明它在数值上把它当作刻画）」。
3. 改为「本子命题使主计划 O3 行在 $\mathcal P=\varnothing$ 时的延拓数据完全显式；UNVER-C-PROLATE-REALIZATION 子问题 (i)（亏指数）的覆盖不变」。
4. §1.2 补列命题 D1(ii)、定义 5.3、定理 D2(ii)、(2)；§1.4 末行补「Hölder 不等式、Beta 积分」。

### O3CR-06（MINOR）集合记号漏写定义域限定；一处笔误

**位置：** 第 26–27 行（§0 第 4 条的第二、三种描述）、第 387 行（推论 C(i) 的 $\sigma=\frac12$ 显示式）；第 307 行。

**问题：**
1. 这几处集合写成 $\{u:\cdots\}$，没有「$u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$」；推论 C(i) 的主显示式（第 384–385 行）有。Wronski 极限对 $\mathrm{Dom}\,\mathfrak J_{\max}$ 中的向量才有定义并刻画定义域，字面上 $\{u:\lim\mathfrak W_n(u,\psi)=0\}$ 不是 $\mathrm{Dom}\,T^{(r)}_{sa}(\sigma)$。
2. 第 307 行 Tonelli 控制的绝对值级数积分漏了因子 $x^{\alpha/2}$（应为 $x^{\alpha/2}(\mathrm{Re}\,p)^{-\alpha-1}e^{x/\mathrm{Re}\,p}$），不影响有限性。

**为何重要：** 陈述的准确性；不影响证明。

**建议的文字修正：** 三处集合前加「$u\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$：」；第 307 行补 $x^{\alpha/2}$。

### O3CR-07（可选）证据覆盖的改进

**位置：** §9 [P]、[A]；§10 audit_one「下一步」。

**建议：**
1. [P] 只测 $\sigma=\frac12$、链 0。命题 E(d) 的符号法则在本征值处只在 $\sigma\ne\frac12$ 时非平凡（$\sigma=\frac12$ 的本征值处 $\frac\pi2$ 对符号不敏感；一般 $\mu$ 处 [P] 已能区分符号），而命题 E 对两条链陈述。可加 $\sigma\ne\frac12$ 与链 1 的一组。本复核人 indep3 [E][EV] 已做：$\sigma=2$ 两链本征值处 $\Psi_M-\sqrt{\kappa M}\bmod\pi\to2.3562=-\theta_\sigma\bmod\pi$。
2. [A] 可加一条数据独立的路线（如直接求积，indep1/indep2）。
3. §10 audit_one「下一步」所说的加强（$\mathfrak k$ 的 $O(m^{-5/4})$ 余项）与本复核人的数值一致（$R_m=O(m^{-7/4})$、定理 A 的误差为 $O(m^{-1/2})$，indep1 [L41][TA]），可作为该处的数值佐证引用。

## 6. 认可的已证范围与未证范围

### 认可的已证范围

在 $\mathcal P=\varnothing$、一切 $\sigma>0$、一切 $\lambda>0$、两条链 $r\in\{0,1\}$ 上（引理 3.1 对 O3B 的整个类 (L)），以下结论的证明经逐步核对成立，所用输入只有本地 reviewed 的 O1、O2、O3U、O3B、O4 首个子命题，THM 记录 C-ARCH-JACOBI，经典清单 CLASSIC-JacobiDeficiency（经 O3B、O3U、O2），与背景分析：
- **引理 3.1**：精确插值恒等式 (1)；$\mathrm{Dom}\,\mathfrak J_{\max}$ 中每个向量满足首项渐近 (2)，且首项渐近唯一决定边界值；$\mathrm{Dom}\,\mathfrak J_0=\{u_n=o(n^{-3/4})\}$。对任一渐近相位成立，O3B 猜想 6.2 下所说的「差分控制」确实不需要。
- **引理 4.1、4.2 与 (6)**：$\mathfrak k^\sigma_m$ 的端点公式与余项界。
- **引理 5.1–5.4、命题 5.5**：Wendel 不等式、Gamma 比值、Bessel 渐近、端点引理、Laguerre 的 Bessel 积分表示、固定点 Fejér 型渐近的 $o(1)$ 形式，全部在文件内自证，只用背景分析与 O3B 引理 7.2(a) 证明中的 Poisson 表示；这三条经典渐近确实不在 91-SOURCES 清单中。
- **定理 A**：$\mathfrak k^\sigma_m=(2\pi)^{-3/4}\lambda^{\sigma-1/2}m^{-3/4}[\cos(\sqrt{8\pi\lambda^2m}-\theta_\sigma)+o(1)]$。
- **定理 B**：O3B 猜想 6.2 的全部内容：$(\mathcal A^{\rm can},\mathcal B^{\rm can})(\mathfrak k^{\sigma,(r)})=\rho_\sigma(\cos\theta_\sigma,\sin\theta_\sigma)$（完整向量），两链规范参数 $\equiv\theta_\sigma=\frac{(2\sigma+1)\pi}4\pmod\pi$，图卡读数 $\theta_\sigma+\Theta^{(r)}_\infty$；$\sigma=\frac12$ 时 $(\mathcal A^{\rm can},\mathcal B^{\rm can})(\kappa^{(r)})=(-1)^r(0,\pi^{-3/4}/2)$，$W_{sa}$ 偶部两链「纯正弦」。
- **推论 C**：$\mathrm{Dom}\,T^{(r)}_{sa}(\sigma)$ 的三种等价描述（渐近形状、$\lim\mathfrak W_n(u,\psi^{\rm can}_{\theta_\sigma})=0$、$\lim\mathfrak W_n(u,\mathfrak k^{\sigma,(r)})=0$）；$\mathsf U=-ie^{i\sigma\pi}I_2$（$\sigma=\frac12$ 时 $I_2$）；本征值判据。
- **推论 D**：O4 推论 B′(i) 的成立部分与 B′(ii)、命题 C3 末句、§7 的子列部分无条件成立。这是 O4 已审条件式与定理 B 的直接合并，不是新的 O4 子命题；O4 的状态不因此改变。
- **命题 E**：精确三点反解相位满足 $M^{3/4}\rho_M=\rho_u+O(M^{-1/2})$、$\Psi_M\equiv\sqrt{\kappa M}-\theta_u+O(M^{-1/2})\pmod{2\pi}$；两种相位规范等同，符号法则 $\Theta(\mu)\equiv-\theta^{\rm can}(\mu)\pmod\pi$；$\mu\in\mathrm{Sp}\,T^{(r)}_{sa}(\sigma)\iff\Theta(\mu)\equiv-\theta_\sigma\pmod\pi$。因此 A-CHAIN-BOUNDARY-PHASE 观察 5 的量子化条件在 $\sigma=\frac12$ 下对两链、一切 $\lambda>0$ 双向成立，其 hyp 中的形状对精确反解相位成立；这两点都不需要 UNVER-DISCRETE-WKB-ERROR。

上述认可不依赖 §5 的修正：六条 MINOR 都只需文字修正，不改变任何定理、引理、命题、推论的陈述或证明的数学内容。

### 未证范围（稿件如实列出，复核同意）

- $\mathcal P\ne\varnothing$ 的延拓选择（O3B §8.2 的 (M1)–(M4)）；实际链的输入 $(\mathrm S_{\mathcal P,\sigma})$；无穷谱线 (b′)；临界情形 (d)；$\eta>0$ 时的 Levinson 边界值。
- $\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的任何刻画：它仍是 O3B 命题 F(e) 所说的明确指定、未加刻画的提议选择；定理 B 与推论 D(iii) 不给它额外地位（04-ROUTE-C 第 384 行：不预设辅助 $\sigma$ 变形具有 adelic 实现）。
- $\Psi_M$ 的 $M^{-1/2}$ 展开与 $c_{1/2}(\mu)$ 的解析值（UNVER-DISCRETE-WKB-ERROR (b)）；观察 6 的两级 Richardson（`NUM`）；精确反解相位的实数提升（「相邻 $\Theta$ 之差 $=\mp\pi$」）；Floquet 块转角之和。UNVER-DISCRETE-WKB-ERROR 缩小而未结清。
- O4 的后续子命题；Z1（稿件只列拟登记事项，未执行）。

### 对 O3 状态的意见

O3 保持 `partially_proved` 是正确的：本子命题把 $\mathcal P=\varnothing$ 的延拓数据完全显式化，但一般有限 $\mathcal P$、实际链的亏指数与延拓选择都未结清。正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。本子命题经文字处置后可按 Library 惯例记为本地 reviewed 的子成果；O3B 猜想 6.2 可在 Z1 时按稿件 §10 的拟议改登为定理 B 的严格版。

## 7. 复核人声明

本报告由本复核人独立完成：全部数学核对、判断、发现分级与文字均为本人所作；所用脚本均由本人编写（作者脚本只原样复跑），与作者脚本不共享代码。复核期间只读工作区、只写本人草稿区（§0 所述的一次误写已移入草稿区并删除原件）；未修改被审文件，未开展新研究，未改写证明。
