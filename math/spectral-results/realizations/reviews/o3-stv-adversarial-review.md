# O3-SEMILOCAL-TRUNCATION-OBSTRUCTION（O3S）独立对抗复核报告

## §0 被审对象、哈希、复核方式与操作边界

被审本地子命题：O3-SEMILOCAL-TRUNCATION-OBSTRUCTION（下称 O3S；Route C 计划 O3 的候选 (M1)：实际 $\mathcal P=\{2\}$、$\sigma=\frac12$ 的半局部截断向量）。正式基线 audit_twenty_seven 不变。本报告只做复核，不修改被审文件，不开展新研究，不改写证明。

**被审对象。** 冻结稿 `/home/user/work/o3d-review/full-review/proof.md`（387 行，62 118 字节，末行有换行），实测 sha256 `e7b807c0ad2d3427daaedf4beb59f6e4403bc4897cf76872d8b0de1ad4a3fc43`，与要求一致；它与 `library/proofs/route-c-o3-semilocal-truncation-vector.md`、`library/evidence/route-c-o3-stv-audited-draft.md` 逐字节相同（`cmp` 与本人脚本双重核对）。下文「第 N 行」均指冻结稿行号。

**复核方式。**
1. 哈希与输入：冻结稿及两份副本、zip、作者脚本与输出；zip 与 `input-corpus/` 逐文件逐字节比对；`history/corpus-audit_thirty/MANIFEST.json`；excerpts JSON 的 28 条记录与 `records/audit_thirty/records.jsonl` 逐键比对；91-SOURCES 的 6 个 CLASSIC 行、`sonin-weak-form.md` 第 52–124 行、`route-c/overview.md` 第 384 行与原文逐字比对；轮前快照（prior-artifacts、prior-metadata）与 library 快照比对；§1.2、§1.4 每个输入的状态、ref、转述与承重标注（§2）。
2. 逐条手推全部严格结论（引理 1.1、1.2、3.1–3.3、推论 3.2′、命题 B、C、注 3.4、引理 4.1–4.3、定理 A (i)(ii)(iii) 及 (ii) 的逆向刻画、注 5.3、推论 D、命题 7.1、§8 的 $p$ 进对照），逐处对照 O1、O2、O3B 原文的式号、编号、步骤与量词（§3）。
3. 本次记录提示词、主计划 O3 行、替代路线库 §7–§8、`records/local-materials.md` 共同执行规则与 O3 模板的逐项核对；Q-CONTROL／Q-INDEP／Q-CIRCULAR／Q-EQUIVARIANT（§3.14）。
4. 证据：作者脚本复制到草稿区以 `python3 -I` 原样复跑并逐字节比对；§9 表、注 4.4、观察 E 的每个数逐项比对；另写与作者脚本不共享代码的独立核验脚本（§4）。

**操作边界（已遵守）。** 只在 `/home/user/work/o3d-review/reviewer-scratch/` 写文件；未写 `/home/user/RH`，未写工作区其它任何位置（工作区本身只读）；未做任何 git 操作；未联网；未运行 session_open.py；未分配 rev；未改正式语料。全部 Python 均以 `python3 -I` 运行，脚本放在草稿区，以路径参数读取工作区文件（唯一例外：复核末尾为确认本人五个独立脚本的输出与最终代码相符而整体重跑一次时，重跑输出曾临时写到会话临时目录，随即移入本人草稿区的 `rerun-check/` 并从原处删除；工作区与语料均未涉及；此外，工具运行时为后台命令自动生成的日志在其自身的任务目录中，非本人脚本写入）；`input-corpus/` 中的脚本（`history/corpus-audit_thirty/toolchain/04-xref.py`、`history/corpus-audit_thirty/toolchain/90-validate.py` 等）一律未执行，只作数据读取。环境：Python 3.13.16，numpy 2.5.3、mpmath 1.3.0、sympy 1.14.0（无 scipy）。本报告不引用、也不依赖任何未经直读的文献；复核中用到的经典事实只限于 91-SOURCES 清单条目与背景分析。本任务只有本复核人一位，未派生其它代理。

## §1 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 6／可选 1。**

全部严格结论都已逐步手推核对，结论成立：引理 1.1、1.2，引理 3.1–3.3、推论 3.2′，命题 B、C（含注 3.4），引理 4.1–4.3，定理 A (i)(ii)(iii)（含 (ii) 的轨道分类、$\Theta_{\rm bad}$ 与逆向刻画），注 5.3，推论 D (a)–(e)，命题 7.1。关键环节逐一核对过：
- **字典与约定**：$U$ 即 (P6)／O1 的 $\mathcal U$；$U(i^jh_{2j})=p^\infty_j\ell_\infty$ 由 O1 命题 E 加 Gamma 积分与 $dm$ 归一化换算推出；$E$、$E^{-1}$、$\theta_{\mathsf V}$ 的 $x$ 图像式；模图 $\Psi=\pi^{-1/2}u^{1/2}\psi$（无 $s\mapsto-s$，$u^{1/2}$ 扭转与 $d^*u$／$dx$ 换算正确，截断在两边同为乘法算子）；Route C 的 $T_0$ 与 $W^{\mathsf V}$ 是同一对象；酉性的 Carleman 矩估计。
- **函数侧**：$W^{\mathsf V}=D^2+\rho^2N_{\mathsf V}+c$ 在 $\mathcal F_{\mathsf V}$ 上逐点成立（只用半局部系数的定义）；Green 恒等式在 $0$ 处的边界项由引理 3.1(b) 的对数界消去；(6) 的共轭位置；数算子项 $o(M)$ 只用 Bessel 不等式。
- **引理 4.3**：主项下界、尾项（Poisson 尾界）、近处拷贝（单调性）、远处拷贝（$H_L$ 上 $x^j$ 的范数界与 $\frac{1+\theta_*^2}{4(1-\epsilon)}<1$ 的使用）、链投影（$\nu=\min(\theta_*-\frac12,1-\theta_*)$）、有界性、常数 $c_0$——每一步都对。
- **定理 A**：对偶刻画、$\langle b,Wd\rangle=\langle g,W^{\mathsf V}V_{\{2\}}d\rangle$（只用有限和，不需满射）、$K\to\infty$ 的矛盾；(ii) 中 $\Theta_{\rm bad}$ 有限、$\nu_0>0$、$x_i^2\cdot2^{K-n_i}=x_iy$；(iii) 的交换陈述（满射已声明）。
- **逻辑对照**：定理在阿基米德情形为假，证明恰在引理 4.3 主项（$E\chi$ 的第 $K$ 个膨胀拷贝）处用到 $E\ne1$；没有暗用半局部链或半局部基的渐近。

**承重输入。** 没有任何 `NUM`、`CONJ`、`OPEN`、`THM-COND` 记录进入严格证明；Plancherel–Rotach 渐近、Mehler 核确未使用（91-SOURCES 中也确无这些条目）；Hermite 递推取自 O1 §4.1（母函数定义），相干态展开、Poisson 尾界、一维 Sobolev 型不等式文内自证；不使用 Friedrichs 延拓。对 O1、O2、O3B 的式号、编号、步骤与量词的引用实质准确（对照表 §3.15）。O3 保持 `partially_proved`，UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。本次记录提示词的各项都有明确回答（§3.14），其中系数表示与路线计数的写法需要文字补正。

**证据。** 作者脚本以 `python3 -I` 原样复跑（57.5 s），输出与库内逐字节一致（sha256 `ab956e93…`）；§9 表、注 4.4、观察 E 的数字全部对得上。本复核人另写五个与作者脚本不共享代码的独立核验脚本（§4.3），其中：以 A-GRAM-IS-INVERSE-MULTIPLIER 的 Gram 矩阵（膨胀矩阵元用精确 Gauss–Hermite 求积）加前向 Cholesky 独立算出半局部 Jacobi 系数与 $b^{(x_0)}$，**逐位复现作者的 [A][C][D][S][O][N] 与观察 E**，并以 $\le9\times10^{-11}$ 复核命题 C、以 $2.4\times10^{-9}$ 复核命题 7.1；在 $x$ 图像中直接构造引理 4.3 的检验函数，复现 [K] 并推进到 $K=7$（$|f'|/M\to0.9133$，预言 $0.91331$）；以 80 位 mpmath 核对 $K=5$ 时误差界；轨道矩律的对抗组合（两类矩 $\pm1$、总矩为 0 者仍发散）与 $\Theta_{\rm bad}$ 必要性的数值演示。数值与稿件的严格陈述没有矛盾。

**六条 MINOR 都不影响任何定理：**
- O3SR-01：第 19 行阿基米德边界项的符号写反（应为 $(x_0^2-\lambda^2)$，与注 3.4 一致）。
- O3SR-02：输入转述与引用的十处不精确（O3B 命题 F／引理 7.1–7.3「在路线比较中」实际未出现；O3C、O3U 未引入；C-PRIME2 只列一条；引理 D4 所用项列举不全；O3B §8.2 引文省略了 $\mathbf 1_{(0,\lambda]}$ 的识别；「O1 §(12)–(14)」；§9 [A] 窗口；未点名 O3B 推论 8.1；$p^\infty_j$ 首项系数、满射的用处、背景清单；第 117 行承重标注）。
- O3SR-03：路线计数把被阻断的 audit_one 算作「适用」；§10 缺「原目标是否结清」、audit_seven、选择依据与具体的下一项研究建议（指向尚不存在的 §11／处置文件）。
- O3SR-04：$b^{\{2\}}$ 的系数未以显式的可计算表示单列（提示词第一项）。
- O3SR-05：推论 D(c)／§8 的「能通过放大检验的恰是 $\theta_{\mathsf V}$ 的像」是未定义的说法，应改为「放大判据不能排除的恰是 $\theta_{\mathsf V}$ 的像」。
- O3SR-06：§9 末探查漏了与其它峰同样强的 $\approx43.4$ 波数（$k=-1$，来自 $\chi_{300}$ 自身），「即 $k=0,\dots,3$ 的膨胀拷贝」的归因不完整。

**可选一条：** O3SR-07（注 6.2 单素数推广的状态；定理 A(ii) 系数的实／复；$\Theta_{\rm bad}$ 必要性与渐近起始的说明；几处常数可收紧）。

建议按 §5 作文字处置；处置不改数学内容时无需再做实质性的增量复核，按 Library 惯例由处置人决定是否安排最终增量复核。

## §2 哈希与输入核对

### 2.1 哈希与快照

机械核对由本人脚本 `rev_check_inputs.py`（`python3 -I`，只读工作区，只写 stdout；输出 `rev_check_inputs.out.txt`）完成，另以 `sha256sum`、`cmp` 手工复核。

| 项目 | 结果 |
|---|---|
| 冻结稿 `proof.md` | sha256 `e7b807c0…ad4a3fc43`，与要求一致；62 118 字节、387 个换行符、末行有换行；与 `library/proofs/route-c-o3-semilocal-truncation-vector.md`、`library/evidence/route-c-o3-stv-audited-draft.md` 逐字节相同 |
| 作者脚本／输出 | `route-c-o3-stv-check.py` sha256 `9d91b42e…13e4efc`、`route-c-o3-stv-check.out.txt` sha256 `ab956e93…912471c98`，均与要求一致 |
| `NCG-RH-audit_twenty_seven.zip` | sha256 `8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e`，与要求一致 |
| zip 与 `input-corpus/` | zip 有 2469 个文件成员（全部在 `NCG-RH/` 前缀下，无目录项），解包有 2469 个文件；无缺失、无多出；逐文件逐字节比较 0 个不同 |
| 内部 `history/corpus-audit_thirty/MANIFEST.json` | 2468 条的 sha256 与大小全部一致；清单外只有 `history/corpus-audit_thirty/MANIFEST.json` 本身 |
| `records/audit_thirty/records.jsonl` | sha256 `27860187…52949fa5`，与 excerpts JSON 所记 `index_sha256` 一致；excerpts 所记 `zip_sha256` 亦一致 |
| `route-c-o3-stv-prior-artifacts.json`（440 条） | 与 library 快照逐条比对：0 处改动、0 处缺失。快照共 447 个文件，只多出本次记录 7 个：`route-c/proofs/route-c-o3-semilocal-truncation-vector.md` 与 `evidence/route-c-o3-stv-{audited-draft.md, check.py, check.out.txt, input-excerpts.json, prior-artifacts.json, prior-metadata.json}` |
| `route-c-o3-stv-prior-metadata.json` | 三个元数据文件（`README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`）的 base64 解码 sha256 与所记一致，与 prior-artifacts 一致，且与 library 当前文件一致（本次记录尚未改动导航与台账，与「待复核」相符）；`_note.file_count`=440 |
| 被复用的已审文件 | O1 `114b4979…`、O2 `3bed2e43…`、O3B `dca338b2…`，以及 `route-c/route-c-plan.md`、`route-c/route-c-alternatives.md`、`records/local-materials.md`，均与轮前清单一致 |
| `git-head.txt`、`git-status.txt` | HEAD `da86ba1b…`；O1–O4 与本次记录 Library 文件均为未跟踪的本地新增，三个导航／台账文件相对 HEAD 为已修改（此前各轮所致），符合「只写 Library、不提交」 |

### 2.2 输入记录逐字核对

- excerpts JSON 的 28 条记录在 `records/audit_thirty/records.jsonl` 中各恰有一份，整条（逐键逐值）相同；`missing_records` 为空。状态：THM 16 条（A-CHAIN-IS-CCM24-27、CCM24-T1-S4、CCM24-T4.6、CCM24-P4.5、CCM24-P2.4、CCM24-ALG-N、A-THM31-PHASE、C-ARCH-JACOBI、CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY、A-CM22-EIGVEC-IS-POLYSOL、C-PRIME2-GRAM-RESPONSE）；`THM-COND` 2 条（A-NO-COMMUTATION、A-WEAK-SONIN-PHASE）；`CONJ` 1 条（A-JACOBI-RESONANCE）；`NUM` 4 条（A-NV-NONLOCAL、A-SEMILOCAL-HAS-BANDS、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC）；`OPEN` 5 条（UNVER-PEETRE-LOCALITY、UNVER-NV-NONLOCAL-CERT、UNVER-LIMIT-CIRCLE-EXTENSION、CCM24-GAP-ANS、UNVER-C-PROLATE-REALIZATION）。稿件 §1.2、§1.4 所标状态与之全部一致。
- 91-SOURCES 的 6 个 CLASSIC 行（HermiteOscillator 第 189 行、JacobiDeficiency 第 190 行、MRieszDensity 第 191 行、CarlemanDeterminacy 第 192 行、MeixnerPollaczek 第 195 行、BakerLinearForms 第 203 行）按所记行号与原文逐字相同；excerpts 列出的 40 个 CLASSIC 稳定名与 91-SOURCES 中出现的全部稳定名完全一致（对称差为空）。
- `route-a/legacy/attempts/semilocal/sonin-weak-form.md` 第 52–124 行（第 52 行为 `## HYP`，第 124 行为空行）与 excerpts 中的摘录逐字相同（按 `\n` 连接）。其中 H1、H2 与 §0「记号」给出本稿所用的全部字典事实：$U_{\mathsf V}\eta_{\mathsf V}(f)=\prod_pL_p(\frac12-is)Uf$、$w_{\mathsf V}\eta_{\mathsf V}(f)(u)=u^{1/2}\sum_{\gamma}f(\gamma u)$、$U_{\mathsf V}\theta_{\mathsf V}(f)=m_{\mathsf V}Uf$、$F_{\mathsf V}\eta_{\mathsf V}=\eta_{\mathsf V}F_{e_{\mathbb R}}$、$L_{\mathsf V,f}(s)=\prod_p(1-p^{-1/2+is})^{-1}$、$m_{\mathsf V}=\prod_p(1-p^{-1/2-is})=1/\overline{L_{\mathsf V,f}}$、$e_k=P^{\mathsf V}_kL_{\mathsf V}$（首项系数正）、模图 $w_{\mathsf V}:\phi\mapsto\frac1{2\pi}\int\phi(s)u^{is}ds$、$P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$，以及引理 1.3(ii) 的 $\psi^{\mathsf V}_{2n}=E_{\mathsf V}(\phi^{\mathsf V}_{2n})$。
- `route-c/overview.md` 第 384 行与摘录逐字相同（「不预设辅助 $\sigma$ 变形具有 adelic 实现」）。
- **91-SOURCES 中没有 Plancherel–Rotach 渐近、Mehler 核、相干态、Poisson 尾界或一维 Sobolev 型不等式的条目。** 逐行检索：「Rotach」「Mehler」「coherent」「相干」「Sobolev」均无；「Plancherel」只出现在第 195 行（Meixner–Pollaczek 条目内的 Mellin–Plancherel 用语），「Poisson」只出现在第 347 行（文献表中的 Poisson 求和），「Bargmann」只在第 204 行附近的无关条目。所以 excerpts 的 `91-SOURCES_note` 与稿件第 5、122 行「不在 91-SOURCES、不用或文内自证」的判断正确（自证是否完整见 §3.7–§3.8）。

### 2.3 承重核对

承重的只有以下几类，均合规：
- 本地 reviewed 的 O1（定理 A、命题 E、§4.1 的 (12)–(14)；定理 C、(8)(11) 只作对照）、O2（§1.1 的 (1)(2)(3)、引理 3.1）、O3B（§1.1、引理 D4、注 5.2、§8.2）；逐处对照见 §3.15。
- THM 记录 A-CHAIN-IS-CCM24-27、CCM24-T1-S4（问题的表述与字典；稿件 (1)(2)(3) 在文内由膨胀公式与 O1 命题 E 重新推出）；C-ARCH-JACOBI（只在酉性的矩估计与经 O1 的阿基米德 Jacobi 系数）。
- 经典清单 CLASSIC-HermiteOscillator（$h_n$ 规范正交、本征方程、$F_\infty h_n=(-i)^nh_n$）；CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity（只为 $V_{\{2\}}$ 的满射性）；CLASSIC-JacobiDeficiency 只经 O2 引理 3.1 进入推论 D(d)。
- 背景（§1.4 末行）：Mellin–Plancherel、换元、逐项求导、Cauchy–Schwarz、Bessel 不等式、控制收敛、$n!\ge(n/e)^n$、伴随与正交投影的定义。另有未列出但无疑属于背景的：Gamma 积分 $\int_0^\infty e^{-\pi v^2}v^{a-1}dv=\frac12\pi^{-a/2}\Gamma(a/2)$；推论 D(d) 用到的 von Neumann 事实「亏指数 $(0,0)$ 的闭对称算子自伴」（并入 O3SR-02）。

特别核对的几点：
- 没有任何 `NUM`、`CONJ`、`OPEN`、`THM-COND` 记录进入严格结论的证明。A-NO-COMMUTATION 等四条只出现在推论 D(e) 的比较中；A-JACOBI-RESONANCE、A-SEMILOCAL-HAS-BANDS、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、CCM24-GAP-ANS 只出现在 §1.2、§2 路线表 audit_one 的阻断理由与 §9 [A]；A-WEAK-SONIN-PHASE、UNVER-LIMIT-CIRCLE-EXTENSION 只在注 6.1；UNVER-C-PROLATE-REALIZATION 被正确地标为「目标，不是输入」。
- Plancherel–Rotach 型渐近、Mehler 核确实没有被使用（只在路线表 audit_one 与 §1.4 第 122 行作为「不用」出现）。Hermite 递推（引理 4.1(a)）取自 O1 §4.1 的 (12)–(14)（O1 由母函数 $e^{2\xi t-t^2}$ 定义 $H_n$ 并推出），换算 $h_n(x)=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}x)$ 确在 O1 第 146 行；相干态展开（引理 4.2(a)）由同一母函数推出；Poisson 尾界（引理 4.2(b)）、一维 Sobolev 型不等式（引理 4.1(d)）、$h_n$ 与 $h_n'$ 的一致界（引理 4.1(b)）、$H_L$ 上 $x^j$ 的范数界（引理 4.1(c)）都在文内自证。本人逐一重推，均成立（§3.7–§3.8）。
- 全文不使用 Friedrichs 延拓（只在路线表 audit_seven 中作为不适用路线出现，理由同 O3B 命题 D3(e)）。
- A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 只在路线 audit_two、audit_six 与 §7、§10 的解释中出现；命题 7.1 的证明不用它们（本人核对：命题 7.1 只用 $\theta_{\mathsf V}=(E^*)^{-1}$、(3)、(4) 与 $D$ 和膨胀交换）。

### 2.4 转述核对

以下转述与原文一致（逐字或实质）：
- A-CHAIN-IS-CCM24-27 的字典（§1.2 第 78 行所列全部项目）与 concl 一致；本稿 §1.1 的 $x$ 图像写法与记录的谱图像、模图写法一致（换算见 §3.1：模图 $\Psi(u)=\pi^{-1/2}u^{1/2}\psi(u)$，没有 $s\mapsto-s$ 的差别，乘法算子 $\mathbf 1_{u\le\lambda}$ 在两边相同）。
- CCM24-T1-S4：$dm_S=|\prod_{v\in S}L_v(\frac12-is)|^2ds$，只定到正常数（记录 concl 的原话）；式号 (7)=(47)、(6)=(48) 与 Prop 4.1、4.2 的出处与记录的 ref/src 一致。
- A-THM31-PHASE：(P6) 的 $U(f)(s)=\pi^{-1/2}\int_0^\infty f(v)v^{1/2-is}d^*v$ 即稿件的 $U$；相位 $(\pm i)^n$。
- C-ARCH-JACOBI：$a_n^2=(n+1)(n+\sigma)$，$\sigma=\frac12$ 即 $a^\infty_n=\sqrt{(n+\frac12)(n+1)}$。
- CCM24-T4.6（$\theta_S$ 为 hilbertian isomorphism）、CCM24-P4.5（$\mathbb Z_p^*$-不变局部 Sonin 空间由自反的 $\sigma_p=\epsilon_0-p^{-1}\epsilon_1$ 生成）。
- CM22-L1.3（「$\xi\in\mathrm{Dom}\,W_{\min}\Rightarrow P_\lambda\xi\in\mathrm{Dom}\,W_{\max}$，$WP_\lambda\xi=P_\lambda W\xi$」）、CM22-T1.6（与 $P_\lambda$、$\hat P_\lambda$ 都交换的唯一自伴延拓）。
- A-NO-COMMUTATION：候选 $W_{\lambda,\mathsf V}=-\mathsf G^2+\lambda^2N_{\mathsf V}$、Cor E1「存在 $\lambda$ 使 $[W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]\ne0$」、前提为 UNVER-PEETRE-LOCALITY 与 UNVER-NV-NONLOCAL-CERT（数值非局部性）——推论 D(e) 的转述准确；关系的评述见 §3.12。
- A-CM22-EIGVEC-IS-POLYSOL Prop 5.4：$\mathcal H^+$、$\mu<0$ 时 Sonin 本征函数在 $(0,\lambda)$ 上为零、$\lambda^+$ 处有非零跳跃（注 6.1 的转述准确）。
- A-GRAM-IS-INVERSE-MULTIPLIER（$G_{ij}=\langle e_i,T_p(\mathsf G)^{-1}e_j\rangle=\frac1{1-p^{-1}}\sum_kp^{-|k|/2}\langle e_i,D_p^ke_j\rangle$）与 A-TAIL-DET-IDENTITY Thm 3（$a^{\{p\}}_n/a^\infty_n=L_{n+1,n+1}/L_{nn}$，前向 Cholesky）。
- A-JACOBI-RESONANCE 的数值 $0.678,0.667,0.660$；CCM24-GAP-ANS note 关于半局部 Plancherel–Rotach 渐近不可得的说法；UNVER-C-PROLATE-REALIZATION 子问题 (i)（只问亏指数）——稿件「其子问题 (i)（实际链的亏指数）不受本文件影响」准确。
- O3B §8.2 (M1) 的「未证」三项（属于 $\mathrm{Dom}(T_{\max})$、链分量实性、逐链不在 $\mathrm{Dom}(T_0)$）与 (M2) 的表述。

以下几处转述、引用或出处不够精确（都不承重），并入 O3SR-02：
1. 第 75 行说「（O3B 的）命题 F 与引理 7.1–7.3 只在路线比较中作对照」，但 §2 路线表与全文都没有出现 O3B 命题 F 或引理 7.1–7.3。
2. 第 133 行的「O3C 引理 3.1」与第 381 行的「O3U」不在 §1.2、§1.4 的输入清单中，记号约定（第 7 行）也没有引入这两个简称（O3C 是 `route-c-o3-canonical-boundary-parameter.md` 自称的简称，其引理 3.1 确为「$\mathrm{Dom}\,\mathfrak J_{\max}$ 中向量的首项渐近」，在类 (L) 下；O3U 是 `route-c-o3-unified-chain-averaging.md`）。
3. 第 118、135 行把「实际链 $a_m/\alpha_m\to1$」只归于 C-PRIME2-GRAM-RESPONSE；该记录只给比值公式 $a_n/\alpha_n=\sqrt{d_n/d_{n+1}}$，$d_n\to d_\infty>0$ 需要 C-PRIME2-INVERSE-GRAM-LIMIT（O2 §1.2 两者并列）。后者不在本稿输入表与 excerpts 中。
4. 第 289 行说「O3B 引理 D4 的证明只用 O3B (9)、命题 D1(iv)、定理 D2(iii)」；该证明的最后一句（$\mathrm{Dom}\,T^{(r)}_{\theta_r}=\{u:[u,\overline{b^{(r)}}]=0\}$）还用到命题 D1(iii)(v) 与 (11)。这些都在注 5.2 所说「(i)(iii)–(vi) 与定理 D2」之内，结论不受影响。
5. 第 75 行引 O3B §8.2 时省略了原文的「把 $\mathbf 1_{(0,\lambda]}$ 经该字典送回 $\ell^2$ 即得候选」。O3B 的 $\mathbf 1_{(0,\lambda]}$ 是半直线 $x$ 图像（O3B 命题 F 的 $V_\sigma$ 约定，$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_I/\sqrt2$），与本稿的 $\mathbf 1_{[-\lambda,\lambda]}$ 只差常数 $\sqrt2$；若按模图字面读作 $L^2(\mathbb R^\times_+,d^*u)$ 中的 $\mathbf 1_{(0,\lambda]}$，它不平方可积。稿件对此不作说明，读者需要自行完成这一识别。
6. 第 77、106、208、360 行的「O1 §(12)–(14)」是式号与节号的混写（O1 的 (12)–(14) 在 §4.1）。
7. §9 [A] 说复现 A-JACOBI-RESONANCE 的 $0.678,0.667,0.660$，但记录的第三个窗口是 $[1000,2000]$，脚本用 $[1000,1600)$（$N=1600$）。子窗口上的最大值 $0.6600$ 与记录的 $0.660$ 相容，但表中应注明窗口不同。
8. §1.2、§1.4 没有点名 O3B 推论 8.1（实际链的 Levinson 图卡以 $(\mathrm S^0_{\mathcal P,\sigma})$ 为条件、标架图卡以 $(\mathrm S_{\mathcal P,\sigma})$ 与 $C_\pi^2<2\pi\lambda^2$ 为条件）；本次记录提示词要求对此如实标注。稿件在 §2 audit_five、§10 中写了 $(\mathrm S^0)$／$(\mathrm S)$ 的条件性，内容正确，但缺出处。
9. 措辞三处：第 54 行 $p^\infty_j$ 未写「首项系数为正」；第 56 行「酉性……$\Pi_r$ 为正交投影时用到」；第 123 行背景清单漏 von Neumann 基本事实与 Gamma 积分（见 §3.1、§2.3）。
10. 第 117 行把 CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、CLASSIC-JacobiDeficiency 一行的承重标为「否」，括注说推论 D(d)「只用后两者的『至多 1』，经 O2 引理 3.1」。实际用到的只有 CLASSIC-JacobiDeficiency（经 O2 引理 3.1(iv)）；S-HERMITE-DEFICIENCY 是阿基米德链为 $(1,1)$ 的记录，与「至多 1」无关。推论 D(d) 是严格结论，所以 CLASSIC-JacobiDeficiency 经 O2 承重（本报告 §2.3 即如此记）。

### 2.5 主计划、模板与本次记录提示词

- 主计划 O3 行（`route-c/route-c-plan.md` 第 115 行）：「一般有限素数集、$\sigma>0$ 的亏指数及自伴延拓选择——完整参数范围、边界型、延拓数据；若只证某紧参数区域或小扰动范围，单列部分成果。双向无界时不擅用 Friedrichs 延拓」。稿件把本子命题限定为 $\mathcal P=\{2\}$、$\sigma=\frac12$ 的延拓选择候选 (M1)，O3 保持 `partially_proved`；不使用 Friedrichs。
- 替代路线库 §7 末段：「只处理 $\mathcal P=\{2\}$、$\sigma=1/2$ 是中间成果」——与稿件的范围说法一致。§8 模板的逐项核对见 §3.14（缺「原目标是否结清」等，并入 O3SR-03）。
- 共同执行规则（`records/local-materials.md` 第 7–17 行）与 O3 模板（第 155–159 行）：至少三种机制不同的适用路线、准确输入／域条件／参数损失／断点、条件式与数值单列、不冒充一般结论。逐项核对见 §3.14；本次记录提示词各项（系数表示、Dom 判定、实性、逐链非退化、引理 D4、$(\mathrm S^0)/(\mathrm S)$ 标注）的回答见 §3.14 的对照表。

## §3 逐条数学核对

下文逐条重推每个严格结论；写「✓」处表示本复核人已独立推出同一式子或同一步骤。数值佐证见 §4，不代替这里的推导。

### 3.1 §1.1 的字典与约定（第 42–71 行）

**$U$ 与酉性。** 对偶函数 $f$，$\|Uf\|^2=\pi^{-1}\cdot2\pi\int_0^\infty|f|^2dv=\int_{\mathbb R}|f|^2$（Mellin–Plancherel：$\int_{\mathbb R}|\int_0^\infty F(v)v^{-1/2-is}dv|^2ds=2\pi\int_0^\infty|F|^2$）✓；满射亦由 Mellin–Plancherel。$U$ 即 A-THM31-PHASE hyp 中的 (P6)：$\pi^{-1/2}\int_0^\infty f(v)v^{1/2-is}d^*v=\pi^{-1/2}\int_0^\infty f(v)v^{-1/2-is}dv$ ✓，也即 O1 §4.3 的 $\mathcal U$ ✓。

**(1)。** 令 $u=tv$：$U[g(t\cdot)](s)=\pi^{-1/2}\int g(u)(u/t)^{-1/2-is}du/t=t^{-1/2}t^{is}Ug(s)$ ✓（本人以 mpmath 对 $t=3$ 复核，误差 $3\times10^{-42}$）。

**$\ell_\infty$、$\ell_2$、$L_{\mathsf V}$。** $\ell_2(s)=(1-2^{-1/2+is})^{-1}$ 即记录的 $L_{\mathsf V,f}$ ✓；$|L_{\mathsf V}(s)|^2=\pi^{-1/2}|\Gamma(\frac14+\frac{is}2)|^2/(1-2q\cos(\omega s)+q^2)$ 即 O2 (1) 的 $w$ ✓（mpmath 复核到 $4\times10^{-39}$）。

**阿基米德基。** $U(h_0)(s)=\pi^{-1/2}2^{1/4}\int_0^\infty e^{-\pi v^2}v^{-1/2-is}dv=\pi^{-1/2}2^{1/4}\cdot\frac12\pi^{-(1/2-is)/2}\Gamma(\frac{1/2-is}2)=2^{-3/4}\pi^{-1/2}\ell_\infty(s)$ ✓（mpmath $9\times10^{-23}$）。由 O1 命题 E，$\mathcal U(i^jh_{2j})=\mathcal U(h_0)\,p^{\rm O1}_j$，$p^{\rm O1}_j$ 对概率测度 $dm=(2\pi)^{-3/2}|\Gamma(\frac14+\frac{is}2)|^2ds$ 规范正交、首项系数为正；而 $|\mathcal U(h_0)|^2=2^{-3/2}\pi^{-1}\cdot\pi^{-1/2}|\Gamma(\frac14+\frac{is}2)|^2$ 恰是 $dm$ 的密度，于是 $q_j:=2^{-3/4}\pi^{-1/2}p^{\rm O1}_j$ 对 $|\ell_\infty|^2ds$ 规范正交且首项系数为正，即 $q_j=p^\infty_j$，得 $U(i^jh_{2j})=p^\infty_j\ell_\infty$ ✓。（稿件第 54 行写 $p^\infty_j$ 为「实正交归一多项式」，未写「首项系数为正」；这一约定对等式的符号是必要的，O1、O2 都有此约定，并入 O3SR-02 的措辞项。）

**$E$、$\theta_{\mathsf V}$ 与 (2)。** $\ell_2=\sum_{k\ge0}2^{-k/2}2^{iks}$，由 (1) 以 $t=2^k$，$2^{-k/2}2^{iks}Ug=U[g(2^k\cdot)]$，故 $Eg=\sum_kg(2^k\cdot)$（$\|g(2^k\cdot)\|=2^{-k/2}\|g\|$，$L^2$ 收敛）✓；$1/\ell_2=1-2^{-1/2}2^{is}$ 给 $E^{-1}g=g-g(2\cdot)$ ✓；$m_{\mathsf V}=1/\overline{\ell_2}=1-2^{-1/2}2^{-is}$，以 $t=\frac12$，$2^{-1/2}2^{-is}Ug=\frac12U[g(\cdot/2)]$，故 $\theta_{\mathsf V}g=g-\frac12g(\cdot/2)$ ✓。$\theta_{\mathsf V}=(E^*)^{-1}$ 与记录 H2 的 $\langle\theta_{\mathsf V}f|\eta_{\mathsf V}g\rangle=\langle f|g\rangle$ 一致 ✓。$\|E\|=(1-2^{-1/2})^{-1}$、$\|E^{-1}\|=1+2^{-1/2}$ ✓。mpmath 对 $h_0$ 复核 $U(Eh_0)=\ell_2U(h_0)$（$10^{-20}$）与 $U(\theta_{\mathsf V}h_0)=m_{\mathsf V}U(h_0)$（$2\times10^{-23}$）。

**与 A-CHAIN-IS-CCM24-27、CCM24-T1-S4 的一致性。** 记录的模图 $w_{\mathsf V}:\phi\mapsto\frac1{2\pi}\int\phi(s)u^{is}ds$；本稿的 $x$ 图像 $\psi=U^{-1}\phi$ 满足 $\psi(x)=\frac1{2\sqrt\pi}\int\phi(s)x^{is-1/2}ds$（Mellin 反演），故 $\Psi(u)=\pi^{-1/2}u^{1/2}\psi(u)=(2\pi)^{-1/2}\cdot\sqrt2u^{1/2}\psi(u)$：
- $s$ 的符号一致（两边都是 $u^{+is}$ 反演、$v^{-is}$ 正变换），**没有 $s\mapsto-s$ 的差别** ✓；
- $u^{1/2}$ 扭转与 $d^*u$／$dx$ 的换算：$\|\sqrt2u^{1/2}f\|^2_{L^2(d^*u)}=2\int_0^\infty|f|^2du=\|f\|^2_{L^2_+}$ ✓（常数 $(2\pi)^{-1/2}$ 只是 $w_{\mathsf V}$ 的归一化）；
- 乘法算子 $\mathbf 1_{u\le\lambda}$ 在两边相同 ✓，即模图截断在 $x$ 图像中是乘以 $\mathbf 1_{[-\lambda,\lambda]}$；
- 记录的 $w_{\mathsf V}\eta_{\mathsf V}(f)(u)=u^{1/2}\sum_\gamma f(\gamma u)$、$\Psi_v(u)=u^{1/2}\sum_m\Phi_v(mu)$ 在 $x$ 图像中正是 (2) 的 $E$ ✓；
- 相位：记录引理 1.3(i) 的 $\psi_{2n}=(-1)^ncu^{1/2}h_{4n}$ 与本稿 $U^{-1}(p^\infty_{2n}\ell_\infty)=i^{2n}h_{4n}$ 一致 ✓（A-THM31-PHASE 的 $(\pm i)^n$ 由 O1 命题 E 定为 $i^n$）；
- $e_k=P^{\mathsf V}_kL_{\mathsf V}$（首项系数正）即本稿 $U\psi_m=p_mL_{\mathsf V}$ ✓；CCM24-T1-S4 的 $dm_S=|\prod_vL_v(\frac12-is)|^2ds$ 只定到正常数，不影响 Jacobi 系数 ✓。

**候选向量的读法。** O3B §8.2 写「把 $\mathbf 1_{(0,\lambda]}$ 经该字典送回 $\ell^2$」。O3B 的 $\mathbf 1_{(0,\lambda]}$ 是半直线 $x$ 图像（O3B 命题 F，$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_I/\sqrt2$），与本稿 $\mathbf 1_{[-\lambda,\lambda]}$ 只差常数；模图字面上的 $\mathbf 1_{(0,\lambda]}\notin L^2(d^*u)$。所以 $b^{\{2\}}=V_{\{2\}}^*\mathbf 1_{[-\lambda,\lambda]}$ 是唯一有意义的读法，也与阿基米德的 $b=V^*\mathbf 1_I$（O1 (8)）同型；它等于 $P^{\mathsf V}_\lambda$ 作用于 $\theta_{\mathsf V}(1)=\frac12$（常数在 $\theta_{\mathsf V}$ 下只乘 $\frac12$），而 $\theta_{\mathsf V}(P_\lambda1)$ 是观察 E 的对象、$\eta_{\mathsf V}(P_\lambda1)$ 是注 5.3 的对象——三种自然候选稿件都已涉及 ✓。稿件未写出这一识别（O3SR-02 第 5 项）。

**$T_0$、$W^{\mathsf V}$ 是同一对象。** O2 §1.1 的 $T_0$ 是 (3) 定义的 $W$ 在 $c_{00}$ 上的闭包（$a_m$ 为 $w$ 的 Jacobi 系数）；本稿的 $W^{\mathsf V}=V_{\{2\}}WV_{\{2\}}^*$ 定义在 $\mathcal F_{\mathsf V}=V_{\{2\}}(c_{00})$ 上，故 $V_{\{2\}}T_0V_{\{2\}}^*$ 是 $W^{\mathsf V}$ 的闭包 ✓。$T_{\max}=T_0^*$ 的形式刻画与链分解（O2 引理 3.1(i)–(iii)、O3B §1.1）只用 $W$ 是实对称五对角矩阵，对任意实 $\rho^2,c$ 成立 ✓（第 46 行的说法准确）。第 46 行「$u^{(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$ 当且仅当 $d\mapsto\langle u,Wd\rangle$ 在 $c_{00}\cap\ell^2_r$ 上有界」：$U_r$ 把 $c_{00}\cap\ell^2_r$ 映到 $c_{00}$（$\mathfrak J^{(r)}_0$ 的核），$\langle u^{(r)},\mathfrak JU_rd\rangle=\langle u|_{\ell^2_r},Wd\rangle=\langle u,Wd\rangle$（$Wd\in\ell^2_r$）✓。

**酉性（Carleman 矩估计）。** $\int s^{2k}|\ell_\infty|^2=\|\ell_\infty\|^2\|J_\infty^ke_0\|^2$；$J_\infty^je_0$ 支撑在 $[0,j]$，其上 $a^\infty_n\le n+1\le j+1$，$\|J_\infty v\|\le(2j+1)\|v\|\le2(j+1)\|v\|$，故 $\|J^k_\infty e_0\|^2\le4^k(k!)^2\le(2k)^{2k}\le(4k+2)^{2k}$ ✓（本人对 $k\le30$ 精确核对）。$w\le(1-2^{-1/2})^{-2}|\ell_\infty|^2$ 给 $m_{2k}(w)^{-1/(2k)}\ge c/(4k+2)$，级数发散 ✓；Carleman ⟹ 矩问题确定 ⟹（M. Riesz）多项式在 $L^2(w)$ 中稠密 ✓；$L_{\mathsf V}$ 在实轴上无零点，$\phi\mapsto\phi/L_{\mathsf V}$ 是 $L^2(ds)\to L^2(w\,ds)$ 的酉映射，故 $\{p_mL_{\mathsf V}\}$ 是 $L^2(ds)$ 的基、$V_{\{2\}}$ 酉 ✓。附注：$\Pi_r=V\mathbf 1_{\ell^2_r}V^*$ 对等距的 $V$ 已是正交投影（$V^*V=1$），所以第 56 行「酉性……与 $\Pi_r$ 为正交投影时用到」不够准确；真正需要满射的是 $P^{\rm seq}_{x_0}$ 为投影、$F_{\mathsf V}$ 可逆与 (iii) 的交换陈述（不影响任何结论，并入 O3SR-02）。

### 3.2 引理 1.1、1.2（第 61–68 行）

**引理 1.1。** $p_m$ 是 $m$ 次实多项式，按 $\{p^\infty_j\}_{j\le m}$（张成 $\le m$ 次多项式）展开 ✓；$t_{jm}$ 实 ✓；$w$、$|\ell_\infty|^2$ 偶，奇偶性不同则 $t_{jm}=0$ ✓。$p_mL_{\mathsf V}=\ell_2\sum_jt_{jm}p^\infty_j\ell_\infty=\ell_2U\chi_m$，即 $\psi_m=E\chi_m$ ✓。$\{\psi_m\}_{m\le M}$ 线性无关，$E\mathcal F^{(M)}_\infty$ 维数 $M+1$，包含关系加维数得等式 ✓。

**引理 1.2。** $F_\infty(i^jh_{2j})=i^j(-i)^{2j}h_{2j}=(-1)^ji^jh_{2j}$ ✓；$\chi_m$ 只含 $j\equiv m$ 项，$E(F_\infty\chi_m)=(-1)^m\psi_m=F_{\mathsf V}\psi_m$ ✓；$\{\chi_m\}_{m\le M}$ 张成 $\mathcal F^{(M)}_\infty$（$E$ 单射）✓。$\Pi_r=\frac12(1+(-1)^rF_{\mathsf V})$ 于 $\mathcal F_{\mathsf V}$ 上 ✓。这与记录 H1 的 $F_{\mathsf V}\eta_{\mathsf V}=\eta_{\mathsf V}F_{e_{\mathbb R}}$ 一致 ✓。数值：两条路线（$\psi$ 系数 $f_m=(L^{\mathsf T}x)_m$ 求和；$E(F_\infty\chi)$ 的 $x$ 图像求和）给出的 $(\Pi_rf)'(x_0)$ 一致到 $3\times10^{-14}$（§4.3 indep2）。

### 3.3 引理 3.1（第 153–166 行）

(a) $\chi=P(x)e^{-\pi x^2}$（$P$ 偶多项式），$|\chi^{(\ell)}(t)|\le C_\ell e^{-\pi t^2/2}$；$x\ge\delta$ 时第 $k$ 项 $\le C_\ell2^{k\ell}e^{-\pi4^k\delta^2/2}$，一致收敛，可逐项求导 ✓；$L^2$ 和与逐点和一致（局部一致收敛）✓。

(b) $k_x=\lfloor\log_2(1/x)\rfloor$；$k>k_x$ 时 $t_n=2^{k_x+1+n}x>2^n$ ✓。$|f|\le(k_x+1)\|\chi\|_\infty+\sum_n\sup_{t\ge2^n}|\chi|$ ✓；$\sum_{k\le k_x}2^k\le2^{k_x+1}\le2/x$，远端 $2^{k_x+1+n}=t_n/x$，得 $|f'|\le x^{-1}(2\|\chi'\|_\infty+\sum_n\sup_{t\ge2^n}t|\chi'|)$ ✓；$\sum_{k\le k_x}4^k\le\frac43x^{-2}$（稿件写 $\le4/x^2$，更松，无碍）✓。数值：$f=Eh_0$、$Eh_4$ 在 $x=2^{-1},\dots,2^{-40}$ 上三个比值都有界（§4.3 indep3 [L31b]）。

(c) $x\partial_x[\chi(2^kx)]=(t\partial_t\chi)(2^kx)$，$S$ 与膨胀交换 ✓；由 O1 定理 A(ii)（(15)：$S(i^jh_{2j})=a^\infty_{j-1}i^{j-1}h_{2j-2}+a^\infty_ji^{j+1}h_{2j+2}$）与 $|\ell_\infty|^2$ 的 Jacobi 系数为 $a^\infty_j$（C-ARCH-JACOBI，或 O1 命题 E 末句），$U(S\chi)=sU\chi$ ✓；$U(Sf)=\ell_2U(S\chi)=sUf$ ✓。$S\psi_m=a_m\psi_{m+1}+a_{m-1}\psi_{m-1}$（$L^2$ 中，再由两边在 $(0,\infty)$ 上连续得逐点）✓。$D=x\partial_x+\frac12$，$D^2g=x^2g''+2xg'+\frac14g=(x^2g')'+\frac14g$ ✓；$D^2\psi_n=-S^2\psi_n=-a_na_{n+1}\psi_{n+2}-(a_n^2+a_{n-1}^2)\psi_n-a_{n-1}a_{n-2}\psi_{n-2}$ ✓；与 O2 (3) 比较 $W^{\mathsf V}\psi_n=D^2\psi_n+(\rho^2n+c)\psi_n$ ✓，(4) ✓。这里只用半局部系数 $a_m$ 的定义（$sp_m=a_mp_{m+1}+a_{m-1}p_{m-1}$），不用其任何渐近 ✓。

### 3.4 引理 3.2 与推论 3.2′（第 168–178 行）

Lagrange 恒等式 $\int_\delta^{x_0}[u(x^2f')'-(x^2u')'f]=[x^2(uf'-u'f)]_\delta^{x_0}$ ✓（$\frac14$ 项相消）。$\delta$ 处：$\delta^2|u(\delta)f'(\delta)|\le C\delta(1+|\log\delta|)$，$\delta^2|u'(\delta)f(\delta)|=\delta\cdot|\delta u'(\delta)|\cdot|f(\delta)|\le C\delta(1+|\log\delta|)^2$，都 $\to0$ ✓；被积函数 $O((1+|\log x|)^2)$ 可积 ✓。$u\equiv1$ 的特例 ✓。

推论 3.2′：由 (4)，$D^2f=W^{\mathsf V}f-\rho^2N_{\mathsf V}f-cf\in L^2$（$D$ 与 $x\mapsto-x$ 交换，$D^2f$ 偶）✓；$\langle g,D^2f\rangle=2\int_0^{x_0}u\overline{D^2f}=2\overline{\int_0^{x_0}\bar uD^2f}$（$D^2$ 实系数）✓；对 $\bar u$ 用 (5) ✓。共轭位置：(6) 中 $2\overline{(\cdots)}$ 的括号内为 $x_0^2[\bar u(x_0)f'(x_0)-\bar u'(x_0)f(x_0)]+\int_0^{x_0}(D^2\bar u)f$，$c$、$\rho^2$ 实，故其余两项在外 ✓。

### 3.5 引理 3.3（第 180–184 行）

$\langle g,N_{\mathsf V}f\rangle=\sum_{m\le M}m\bar f_m\gamma_m$ ✓；Cauchy–Schwarz 给 $\le\|f\|(\sum_{m\le M}m^2|\gamma_m|^2)^{1/2}=M\varepsilon_M\|f\|$ ✓；$\varepsilon_M^2\le M^{-1}\sum_{m\le\sqrt M}|\gamma_m|^2+\sum_{m>\sqrt M}|\gamma_m|^2\to0$ ✓。只用 $\gamma\in\ell^2$（Bessel）✓。

### 3.6 命题 B、命题 C、注 3.4（第 186–196 行）与 §0 第 19 行

**命题 B。** $L_v(\frac12+is)=\overline{L_v(\frac12-is)}$，$e_m(-s)=(-1)^m\overline{e_m(s)}$ ✓；$g$ 实时 $\overline{Ug(s)}=Ug(-s)$ ✓；$\bar z=\int Ug(-s)e_m(s)ds=(-1)^m z$ ✓，故 $i^mz\in\mathbb R$；$u^{(r)}_j=(-1)^ju_{2j+r}\in(-i)^r\mathbb R$ ✓；$\mathfrak J$ 实给最后一句 ✓。（另一推法：由引理 1.1，$\chi_m$ 是 $i^m$ 乘实函数，$E$ 保实性，故 $(-i)^m\psi_m$ 实，结论相同。）

**命题 C。** $(Wb)_m=\sum_nW_{mn}b_n=\langle\mathbf 1,\sum_nW_{nm}\psi_n\rangle=\langle\mathbf 1,W^{\mathsf V}\psi_m\rangle$（$W$ 实对称、有限和）✓；(6) 以 $u\equiv1$ 与 $\langle\mathbf 1,\psi_m\rangle=2\overline{\int_0^{x_0}\psi_m}$ 合并得 $2\overline{x_0^2\psi_m'(x_0)+(\rho^2m+c+\frac14)\int_0^{x_0}\psi_m}$ ✓。第二式：$\psi_m'(x_0)=\sum_k2^k\chi_m'(2^kx_0)$（引理 3.1(a)）；$\int_0^{x_0}\psi_m=\sum_k2^{-k}\int_0^{2^kx_0}\chi_m$（$E$ 级数在 $L^2(0,x_0)\subset L^1(0,x_0)$ 中收敛，可逐项积分；稿件只写「由 (3) 与引理 3.1(a)」，这一步是平凡的）✓。数值：本人以 Gram–Cholesky 数据在 $x_0\in\{1,0.7,2,1.5\}$、两种情形、$m\le1597$ 上复核 (7)，相对误差 $\le9\times10^{-11}$（§4.3）。

**注 3.4。** 阿基米德规范 $\rho^2m+c+\frac14=2\pi\lambda^2(4m+1)$ ✓；$4\pi(2m+\frac12)=2\pi(4m+1)$，积分 Hermite 方程并用 $h_{2m}'(0)=0$ 得所述恒等式 ✓（mpmath $m\le5$ 复核到 $6\times10^{-40}$）；代入得 $(W^\infty b^\infty)_m=2(-i)^m[(x_0^2-\lambda^2)h_{2m}'(x_0)+4\pi^2\lambda^2\int_0^{x_0}x^2h_{2m}]$ ✓；$x_0=\lambda$ 时即 O1 §5 (F) 的 $(-i)^m(2\pi\lambda)^2\int_{-\lambda}^\lambda x^2h_{2m}$ ✓。

**§0 第 19 行的符号。** $W_\lambda=-\partial_x(\lambda^2-x^2)\partial_x+(2\pi\lambda)^2x^2$，$\int_{-x_0}^{x_0}\overline{W\varphi}=-[(\lambda^2-x^2)\bar\varphi']_{-x_0}^{x_0}+\cdots=(x_0^2-\lambda^2)(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)})+\int_{-x_0}^{x_0}(2\pi\lambda)^2x^2\bar\varphi$。第 19 行写成 $(\lambda^2-x_0^2)(\cdots)$，符号反了；与注 3.4 的 $(x_0^2-\lambda^2)$ 也不一致（对偶函数 $\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)}=2\overline{\varphi'(x_0)}$）。本人以非偶的 $\varphi(x)=e^{-\pi(x-0.3)^2}(1+ix/3)$ 数值核对：$x_0=0.7$ 时精确值 $5.2264-0.5839i$ 与 $(x_0^2-\lambda^2)$ 版一致，按第 19 行的符号得 $3.3987-0.4776i$（§4.3 indep3 [S0]）。只影响一句说明（「关于 $\|\varphi\|$ 无界」的结论不变），见 O3SR-01。

### 3.7 引理 4.1（第 202–208 行）

(a) O1 §4.1 (12)：$\xi\varphi_n=\sqrt{\frac{n+1}2}\varphi_{n+1}+\sqrt{\frac n2}\varphi_{n-1}$、$\varphi_n'=\sqrt{\frac n2}\varphi_{n-1}-\sqrt{\frac{n+1}2}\varphi_{n+1}$；代入 $h_n(x)=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}x)$（O1 第 146 行，已核对行号），$xh_n=\frac1{\sqrt{2\pi}}(\sqrt{\frac{n+1}2}h_{n+1}+\sqrt{\frac n2}h_{n-1})=\frac1{2\sqrt\pi}(\sqrt nh_{n-1}+\sqrt{n+1}h_{n+1})$ ✓；$h_n'=\sqrt{2\pi}(\sqrt{\frac n2}h_{n-1}-\sqrt{\frac{n+1}2}h_{n+1})=\sqrt\pi(\sqrt nh_{n-1}-\sqrt{n+1}h_{n+1})$ ✓（与 O1 (14) 一致）。

(d) $|v(x)|^2=-\int_x^\infty(|v|^2)'\le2\int_x^\infty|v||v'|\le2\|v\|_{(x,\infty)}\|v'\|_{(x,\infty)}$ ✓；两侧相加 $2|v(x)|^2\le2\int_{\mathbb R}|v||v'|$，得 $\sup|v|^2\le\|v\|\|v'\|$ ✓（「两式相加」指积分形式相加，无误）。

(b) $\|h_n'\|^2=\langle-h_n'',h_n\rangle\le\langle(-\partial^2+4\pi^2x^2)h_n,h_n\rangle=4\pi(n+\frac12)$ ✓，由 (d) 得 $\sup|h_n|\le(4\pi(n+\frac12))^{1/4}$ ✓。$|h_n'|\le\sqrt\pi(\sqrt n(4\pi(n-\frac12))^{1/4}+\sqrt{n+1}(4\pi(n+\frac32))^{1/4})\le2\sqrt\pi(4\pi)^{1/4}\sqrt{n+1}(n+\frac32)^{1/4}\le C_1(n+2)^{3/4}$ ✓。数值：$n\le400$ 时两比值的最大值为 $0.751$、$0.277$（§4.3 indep3）。

(c) $\|g'\|^2\le\langle\mathbf Hg,g\rangle\le4\pi(L+\frac12)\|g\|^2$ ✓。$xg$ 在 $h_n$ 上的系数 $\frac1{2\sqrt\pi}(\sqrt{n+1}g_{n+1}+\sqrt ng_{n-1})$，两部分的 $\ell^2$ 范数分别 $\le\sqrt L\|g\|$、$\le\sqrt{L+1}\|g\|$，故 $\|xg\|\le\frac{\sqrt L+\sqrt{L+1}}{2\sqrt\pi}\|g\|\le\sqrt{(L+1)/\pi}\|g\|$ ✓；第 $i$ 步把 $H_{L+i-1}$ 映入 $H_{L+i}$，迭代得 $\prod_{i\le j}\sqrt{(L+i)/\pi}\le((L+j)/\pi)^{j/2}$ ✓；Chebyshev 型尾界 ✓。数值：算子范数比 $\le0.980$，$j\le6$ 的乘积比 $\le0.980$，随机 $g$ 的尾界 45 例无违反。

全部初等，只用 O1 的 Hermite 递推与 CLASSIC-HermiteOscillator；没有引用 Plancherel–Rotach 或任何未入单的 Hermite 渐近 ✓。

### 3.8 引理 4.2（第 210–215 行）

(a) 母函数 $\sum_nH_n(\xi)t^n/n!=e^{2\xi t-t^2}$（整函数，绝对收敛）与 $\varphi_n=(2^nn!\sqrt\pi)^{-1/2}H_ne^{-\xi^2/2}$：$\sum_n\frac{\alpha^n}{\sqrt{n!}}h_n=(2\pi)^{1/4}\pi^{-1/4}e^{-\xi^2/2}\sum_n\frac{H_n(\xi)}{n!}(\alpha/\sqrt2)^n=2^{1/4}\exp(-\frac{\xi^2}2+\sqrt2\alpha\xi-\frac{\alpha^2}2)$ ✓。乘 $e^{-|\alpha|^2/2}$：$\alpha^2+|\alpha|^2=2a^2+2iab$，指数 $=-\frac{(\xi-\sqrt2a)^2}2+i\sqrt2b\xi-iab$ ✓，代回 $\xi=\sqrt{2\pi}x$ 得 $\Psi_\alpha$ ✓。$|\Psi_\alpha|$、$\Psi_\alpha'$ ✓。$F_\infty$：$c_n(\alpha)(-i)^n=c_n(-i\alpha)$ ✓（$F_\infty$ 在 $L^2$ 上连续）；偶部 ✓。mpmath 复核：级数与闭式 9 例差 $\le8\times10^{-41}$；$F\Psi_\alpha=\Psi_{-i\alpha}$（CLASSIC-HermiteOscillator 的 Fourier 归一化）6 例差 $\le4\times10^{-41}$。

(b) 比值 $\mu/(n+1)\le\mu/n_0\le1-\epsilon$ ✓；$n!\ge(n/e)^n$ 给 $|c_n|^2\le\exp(-\mu g(n/\mu))$，$g(t)=1-t+t\log t$，$g(1)=0$、$g'=\log t\ge0$（$t\ge1$）✓。数值：480 组 $(\mu,\epsilon)$ 无违反。

这就是稿件所说的「Poisson 尾界」，完整自证 ✓；相干态展开由 O1 采用的母函数定义推出，不依赖未入单输入 ✓。

### 3.9 引理 4.3（第 217–252 行）

设定 $y=2^Kx_0$，$\alpha=\sqrt\pi y(1+i\theta_*)$，$a=\sqrt\pi y$，$b=\sqrt\pi\theta_*y$，$\mu=\pi(1+\theta_*^2)y^2$，$M=\lceil\mu/(2(1-\epsilon))\rceil$，$\chi=\sum_{n\,\text{偶}\le2M}c_nh_n\in\mathcal F^{(M)}_\infty$ ✓，$f=E\chi\in\mathcal F^{(M)}_{\mathsf V}$（引理 1.1）✓。$2M\ge\mu/(1-\epsilon)$ ✓；$M<\frac{\mu}{2(1-\epsilon)}+1$ 给 $\pi y^2>2(1-\epsilon)(M-1)/(1+\theta_*^2)$ ✓。

**(a)** ✓（$\|\chi\|^2\le\sum|c_n|^2=1$；$\|E\|$；$\Pi_r$ 正交投影）。

**尾项。** 由 4.2(b)（$n_0=2M$），$|c_{2M+l}|\le(1-\epsilon)^{l/2}e^{-\gamma_\epsilon\mu/2}$；$(2M+l+2)^{3/4}\le(2M+3)^{3/4}(1+l)^{3/4}$（$l\ge1$）✓，得 $\sup|\tau'|\le\delta_K$ ✓；$\sup|\tau|$ 同理（$(4\pi)^{1/4}(n+\frac12)^{1/4}\le(4\pi)^{1/4}(2M+3)^{1/4}(1+l)^{3/4}$）✓。$\mu\asymp4^K$，$2^K\delta_K$、$K2^K\sup|\tau|\to0$ ✓。$F_\infty\tau$ 同界 ✓。

**(b) 主项。** $a/\sqrt\pi=y$，$2\sqrt\pi b=2\pi\theta_*y$，$\Psi_\alpha'(y)=2\pi i\theta_*y\Psi_\alpha(y)$，$|\Psi_\alpha'(y)|=2^{1/4}2\pi\theta_*y$ ✓；$|\Psi_\alpha'(-y)|=2^{1/4}|4\pi y+2\pi i\theta_*y|e^{-4\pi y^2}\le2^{1/4}2\pi y(2+\theta_*)e^{-4\pi y^2}$ ✓；$(\Psi^{\rm ev}_\alpha)'(y)=\frac12(\Psi_\alpha'(y)-\Psi_\alpha'(-y))$，$|\cdot|\ge2^{1/4}\pi y(\theta_*-3e^{-4\pi y^2})$ ✓；乘 $2^K=y/x_0$ ✓。

**近处拷贝。** $k\le K-1$ 时 $y_k\le y/2$，$k=K+1$ 时 $y_k=2y$，故 $|y_k-y|\ge y/2$、$|y_k+y|\ge y$ ✓；$|\Psi_\alpha'(x)|\le2^{1/4}2\pi(|x-y|+y)e^{-\pi(x-y)^2}$ ✓；$(t+y)e^{-\pi t^2}$ 的导数 $e^{-\pi t^2}(1-2\pi t(t+y))<0$ 当 $t\ge y/2\ge\frac12$（$2\pi\cdot\frac12\cdot\frac32>1$）✓，得 $\le2^{1/4}3\pi ye^{-\pi y^2/4}$ ✓；$\sum_{k\le K+1}2^k<2^{K+2}$ ✓，$\to0$ ✓。

**远处拷贝。** $\chi'\in H_{2M+1}$、$\chi''\in H_{2M+2}$，$\|\chi'\|\le(4\pi(2M+\frac12))^{1/2}\le(8\pi(M+1))^{1/2}$、$\|\chi''\|\le(4\pi(2M+\frac32))^{1/2}\|\chi'\|\le8\pi(M+1)$ ✓。4.1(d) 与 4.1(c)（$j=2M+2$；对 $\chi'$ 是 $(4M+3)/(\pi x^2)$，对 $\chi''$ 是 $(4M+4)/(\pi x^2)$）给 $|\chi'(x)|^2\le2(\frac{4M+4}{\pi x^2})^{2M+2}\|\chi'\|\|\chi''\|$ ✓。$x=y_k$：$\frac{4M+4}{\pi y_k^2}=\frac{4(M+1)}{4^{k-K}\pi y^2}<4^{-(k-K-2)}\frac{(1+\theta_*^2)(M+1)}{8(1-\epsilon)(M-1)}=4^{-(k-K-2)}\cdot\frac12\cdot\frac{1+\theta_*^2}{4(1-\epsilon)}\cdot\frac{M+1}{M-1}$ ✓。**这里正是 $\frac{1+\theta_*^2}{4(1-\epsilon)}<1$ 的用处**：$\theta_*<1$、$\epsilon\le\frac12$ 给 $1+\theta_*^2<2\le4(1-\epsilon)$，严格小于 1，于是 $M$ 充分大时整个因子 $\le\frac12$ ✓（本人数值核对：在 $\theta_*\in(\frac12,1)$、$\epsilon\in(0,\frac12]$ 上上确界为 1，只在被排除的角点 $\theta_*=1$、$\epsilon=\frac12$ 逼近；$\theta_*=\frac34$、$\epsilon=\frac15$ 时为 $0.488$，$M=197$ 时整个因子已是 $0.247$）。$|\chi'(y_k)|\le(2(8\pi(M+1))^{3/2})^{1/2}2^{-(M+1)}4^{-l(M+1)}$（$l=k-K-2$）✓，$\sum_l2^{K+2+l}4^{-l(M+1)}\le2\cdot2^{K+2}$ ✓，$2^K=O(\sqrt M)$，$\to0$ ✓。合起来 $R_K\to0$ ✓。

**(c)** $(\Pi_rf)'(x_0)=\frac12f'(x_0)+\frac{(-1)^r}2(EF_\infty\chi)'(x_0)$ ✓；$F_\infty\chi=\Psi^{\rm ev}_{-i\alpha}-F_\infty\tau$，$-i\alpha=\sqrt\pi y(\theta_*-i)$，中心 $\theta_*y$，$|\Psi'_{-i\alpha}(x)|\le2^{1/4}2\pi(|x-\theta_*y|+y)e^{-\pi(x-\theta_*y)^2}$ ✓。$\nu=\min(\theta_*-\frac12,1-\theta_*)$：$k\le K-1$ 时 $\theta_*y-y_k\ge(\theta_*-\frac12)y$，$k=K$ 时 $(1-\theta_*)y$，$k\ge K+1$ 时 $y_k-\theta_*y\ge(2-\theta_*)y$ ✓；反射点距离 $\ge\theta_*y$ ✓。近处各项 $\le2^{K+2}\cdot\mathrm{poly}(y)e^{-\pi\nu^2y^2}$，远处用同样的有限张成衰减（只用 $F_\infty\chi\in H_{2M}$、$\|F_\infty\chi\|\le1$），尾项用 $2^{K+2}\delta_K$ ✓。

**(d)** 第一项 $\le2^{1/4}$，$(K+2)\sup|\tau|\to0$，近处 Gauss 小，远处用 4.1(d)(c) 于 $\chi\in H_{2M}$（此处无 $2^k$ 权）✓；$(\Pi_rf)(x_0)$ 另一半由 (c) 的估计 ✓。

**(e)** $|(\Pi_rf)'(x_0)|\ge\frac12|2^K(\Psi^{\rm ev}_\alpha)'(y)|-\frac12|R_K|-|R'_K|\ge2^{1/4}\theta_*(1-\epsilon)\frac{M-1}{(1+\theta_*^2)x_0}(1-o(1))-o(1)$ ✓；任意 $c_0<2^{1/4}\theta_*(1-\epsilon)/((1+\theta_*^2)x_0)$ 终将满足 ✓；$|f'(x_0)|\ge2c_0M$ 同理 ✓。

**数值（§4.3）。** $x$ 图像直接构造（自写 Hermite 求值、恒等式 $h_n'=\sqrt{4\pi n}h_{n-1}-2\pi xh_n$）复现作者 [K] 的全部数字，并推进到 $K=7$（$M=50266$）：$|f'(x_0)|/M\to0.9133$、$|(\Pi_rf)'(x_0)|/M\to0.4567$，与预言 $0.91331$、$0.45666$ 一致；另外三组 $(x_0,\theta_*,\epsilon)$ 的比值都收敛到 $1.0000$。$K=3,4$ 时三类误差都在稿件给出的界内；$K=5$ 以 80 位 mpmath 算出 $2^K|\tau'(y)|=2.0\times10^{-30}\le2^K\delta_K=1.9\times10^{-25}$、近处和 $7.0\times10^{-31}\le7.5\times10^{-25}$（双精度在 $K\ge5$ 时只到主项的 $10^{-12}$ 相对精度，不能用来检验这些界）。

**逻辑对照的位置。** 引理 3.1–3.3、3.2′ 在 $E=1$ 时照样成立；全证明中 $E\ne1$ 只在 (b) 的主项（$E\chi$ 的第 $K$ 个膨胀拷贝落在 $x_0$）中用到。$E=1$ 时 $f'(x_0)=\chi'(x_0)$ 是以 $y\gg x_0$ 为中心的波包在 $x_0$ 的值，Gauss 小；阿基米德导数泛函的范数只有 $\asymp M^{3/4}=o(M)$（作者 [D] 与本人 [D′] 一致），与数算子项 $o(M)$ 同级，不产生矛盾。所以 Q-CONTROL 的「必须用到 $E\ne1$」确实成立，且用到之处与稿件所说一致 ✓。

### 3.10 定理 A(i)（第 258–260 行）

设 $b^{(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}$，则 $|\langle b,Wd\rangle|\le C_b\|d\|$（$d\in c_{00}\cap\ell^2_r$；§3.1 的刻画）✓。$\langle b,Wd\rangle=\sum_mb_m\overline{(Wd)_m}=\langle g,V(Wd)\rangle=\langle g,W^{\mathsf V}Vd\rangle$（$Wd\in c_{00}$，有限和；$W^{\mathsf V}Vd=VWd$ 按定义）✓，不需要满射。$Vd:=\Pi_rf_K$：$f_K\in V(\mathrm{span}\{e_0..e_{M_K}\})$，$d=\mathbf 1_{\ell^2_r}V^*f_K\in c_{00}\cap\ell^2_r$，$\|d\|=\|\Pi_rf_K\|\le(1-2^{-1/2})^{-1}$ ✓；$\Pi_rf_K\in\mathcal F^{(M_K)}_{\mathsf V}$ ✓。由 (6)（$u\equiv1$）：$|\langle g,W^{\mathsf V}f\rangle|\ge2x_0^2|f'(x_0)|-\frac12|\int_0^{x_0}f|-|c||\langle g,f\rangle|-\rho^2|\langle g,N_{\mathsf V}f\rangle|$，$\frac12|\int_0^{x_0}f|\le\frac12\sqrt{x_0}\|f\|$ ✓，引理 3.3 ✓。由 4.3(e)，右端 $\ge M_K(2x_0^2c_0-\rho^2(1-2^{-1/2})^{-1}\varepsilon_{M_K}(g))-O(1)\to\infty$ ✓，与 $\le C_b(1-2^{-1/2})^{-1}$ 矛盾 ✓。量词：每个 $x_0>0$、每个 $r$、任意 $\rho^2\ge0$、$c\in\mathbb R$ ✓（$\rho^2<0$ 时以 $|\rho^2|$ 代之亦然，稿件限于 $\rho^2\ge0$ 是保守的）。

数值面（§4.3 indep2）：以 Gram–Cholesky 数据与矩阵 $W$ 直接算 $\langle b,Wd_K\rangle$（不经 (6)），$K=2,3,4$ 时 $|\langle b,Wd_K\rangle|=32.6/171.5/709.5$（链 0），$\|d_K\|=0.70/0.707/0.707$，$|\langle b,Wd_K\rangle|/M_K=0.65/0.87/0.90$，与 $2x_0^2|(\Pi_rf_K)'(x_0)|$ 只差 $6.7\sim9.0$（$K=2$）与约 $7.8$（$K=3,4$），即 $O(1)$ 项与数算子项。

### 3.11 定理 A(ii)（第 262–271 行）

**轨道分类与 $\Theta_{\rm bad}$。** $x_*=\min_{i\in C}x_i$，$x_i=2^{n_i}x_*$ ✓；$\nu_i>0$ ✓。$\theta x_*=2^mx_j$ 在 $[\frac12,1]$ 中对每个 $j$ 至多两个 $m$（相邻 $m$ 差因子 2）✓，$\Theta_{\rm bad}$ 有限 ✓；取 $\theta_*\notin\Theta_{\rm bad}$ 得 $\nu_0>0$ ✓（对 $j\in C$，$\mathrm{dist}(\log_2\theta_*,\mathbb Z)>0$ 因 $\theta_*\in(\frac12,1)$）。

**三类距离。** $i\in C$：$2^kx_i=2^{k+n_i-K}y$，$k\ne K-n_i$ 时 $|2^kx_i-y|\ge y/2$ ✓。$i\notin C$：指数离整数至少 $\nu_i$，比值落在 $(0,2^{-\nu_i}]\cup[2^{\nu_i},\infty)$，距离 $\ge\min(1-2^{-\nu_i},2^{\nu_i}-1)y=(1-2^{-\nu_i})y$ ✓。一切 $j$：$|2^kx_j-\theta_*y|\ge(1-2^{-\nu_0})\theta_*y$ ✓。权的处理（$2^kx_i\le4y\Rightarrow2^k\le4y/x_i$，其外用有限张成衰减）✓。

**主项。** $x_i^2\cdot2^{K-n_i}=x_i\cdot2^{n_i}x_*\cdot2^{K-n_i}=x_iy$ ✓，故 $\sum_ia_ix_i^2(\Pi_rf)'(x_i)=\frac12\mathfrak m_Cy(\Psi^{\rm ev}_\alpha)'(y)+o(1)$ ✓；由 (6) 逐项求和，其余项如 (i) ✓；$|\mathfrak m_C|2^{1/4}\pi\theta_*y^2(1-o(1))-o(M)-O(1)\to\infty$ ✓（$y^2\asymp M$）。附注：定理没有说 $a_i$ 是实数还是复数；(6) 实际给出的是 $\sum_ia_i\overline{x_i^2(\Pi_rf)'(x_i)}$，第 268 行的式子按字面对实 $a_i$ 准确，对复 $a_i$ 只差一个共轭，模不变，结论不受影响。

**逆向刻画。** $\theta_{\mathsf V}\mathbf 1_{[-x,x]}=\mathbf 1_{[-x,x]}-\frac12\mathbf 1_{[-2x,2x]}$，轨道矩 $0$ ✓。反之 $\beta_n=2^{-n}\sum_{n_0\le m\le n}2^ma_m$，$\beta_{n_1}=0$ 恰由轨道矩为零 ✓，$\beta_n-\frac12\beta_{n-1}=a_n$（含 $n=n_1$：$-\frac12\beta_{n_1-1}=a_{n_1}$；$n=n_1+1$：$0$）✓，原像是有限阶跃函数 ✓。

**数值（§4.3）。** Gram–Cholesky 路线复现作者 [O] 的全部数字；另加两组对抗性组合：$\mathbf 1_{[-1,1]}-2^{-1/2}\mathbf 1_{[-\sqrt2,\sqrt2]}$（两类的轨道矩为 $1,-1$，**总**矩为 0）仍按 $1.94M^{5/4}$ 增长——判据是逐类的，不是总矩；$\mathbf 1_{[-1,1]}+\mathbf 1_{[-1.5,1.5]}-\frac12\mathbf 1_{[-3,3]}$ 与 $\mathbf 1_{[-1,1]}$ 的增长系数之比 $1.009$。检验函数配对的直接核对：类 $\{1\}$ 上的检验函数给出的 $|\langle V^*g,Wd_K\rangle|$ 与 $\mathfrak m_C$ 成比例（比值 $0.500$、$2.000$、$0.000$）。**$\Theta_{\rm bad}$ 的必要性**：对 $\{1,\sqrt2\}$，$\Theta_{\rm bad}=\{2^{-1/2}\}$；取 $\theta_*=2^{-1/2}$ 时，类 $\{1\}$ 的检验函数在 $\sqrt2$ 处的 $|(\Pi_0f)'(\sqrt2)|/M$ 恒为 $0.317$（不趋于零：Fourier 侧波包落在 $\sqrt2$ 的轨道上），取 $\theta_*=0.75$（$\nu_0=0.085$）时为 $0.21,0.069,8\times10^{-4},2\times10^{-11}$（$K=3..6$），取 $\theta_*=0.6$（$\nu_0=0.237$）衰减更快。这说明稿件排除 $\Theta_{\rm bad}$ 是必要的、处理是正确的；也说明 $o(1)$ 的出现依赖 $(1-2^{-\nu_0})\theta_*y$ 足够大，是渐近陈述（稿件的表述正是如此）。

### 3.12 定理 A(iii)、注 5.1–5.3、推论 D（第 273–289 行）

**(iii)。** $u=E\chi_u$，引理 3.1(b) 给 $u,xu',x^2u''$ 的界、$D^2u\in L^2(0,x_0)$、$g\in L^2_+$ ✓；(6) 的下界逐项 ✓（$|\int_0^{x_0}(D^2\bar u)f|\le\|D^2u\|_{L^2(0,x_0)}\|f\|$）；4.3(d)(e) 与引理 3.3 ✓。$\psi_0=p_0E(U^{-1}\ell_\infty)=2\sqrt\pi p_0\sum_ke^{-\pi4^kx^2}$ ✓（$U^{-1}\ell_\infty=2^{3/4}\pi^{1/2}h_0=2\sqrt\pi e^{-\pi x^2}$；mpmath 逆 Mellin 三点复核到 $10^{-22}$；$\int|\ell_\infty|^2=2^{3/2}\pi$ 亦复核）。$V^*(\mathbf 1\psi_0)=P^{\rm seq}_{x_0}e_0$ ✓，$e_0\in c_{00}\subset\mathrm{Dom}(T_0)$ ✓。交换：$T=T^*\subset T_0^*=T_{\max}$，$P^{\rm seq}T\subset TP^{\rm seq}$ 给 $P^{\rm seq}\mathrm{Dom}(T)\subset\mathrm{Dom}(T)$，而 $e_0\in\mathrm{Dom}(T)$ ✓，矛盾 ✓。$\Gamma T_0\Gamma=T_0$（O2 引理 3.1(ii)）✓，$(\Gamma P\Gamma)T\subset T(\Gamma P\Gamma)\iff P(\Gamma T\Gamma)\subset(\Gamma T\Gamma)P$ ✓。$V\Gamma P^{\rm seq}\Gamma V^*=F_{\mathsf V}P^{\mathsf V}F_{\mathsf V}$（用满射）✓。若 $T_0$ 本身自伴（两链都是 $(0,0)$），陈述仍成立（$T=T_0$ 不交换）。

**注 5.1、5.2** 准确（引理 D4 的前提要求 $b^{(r)}\in\mathrm{Dom}\,\mathfrak J^{(r)}_{\max}\setminus\mathrm{Dom}\,\mathfrak J^{(r)}_0$）✓。

**注 5.3。** $g_\eta=\sum_k\mathbf 1_{[-2^{-k}\lambda,2^{-k}\lambda]}$（$L^2$ 收敛）✓；$\langle g_\eta,D^2f\rangle$ 可逐项 ✓。本人重新分组：$\sum_{k\ge0}(2^{-k}\lambda)^2f'(2^{-k}\lambda)=\lambda^2\sum_{l\in\mathbb Z}2^l\chi'(2^l\lambda)\sum_{k\ge\max(0,-l)}2^{-k}=2\lambda^2f'(\lambda)+2\lambda^2\sum_{l<0}4^l\chi'(2^l\lambda)$，与稿件的「$j-k=K$ 项合计 $2\lambda y\chi'(y)$；$j<k$ 项 Gauss 小；其余与 4.3(b) 相同、多因子 2」完全一致 ✓。以 $\Pi_rf_K$ 代入，主项的模为 $2\lambda y|(\Psi^{\rm ev}_\alpha)'(y)|(1-o(1))\ge2\lambda\cdot2^{1/4}\pi\theta_*y^2(1-o(1))$；稿件写 $\ge\lambda\cdot2^{1/4}\pi\theta_*y^2$，少一个因子 2，仍是正确的下界 ✓。各点 $2^l\lambda$ 与 $\theta_*y$ 的距离 $\ge\nu y$ ✓。

**推论 D。** (a)(b)(c) 分别是定理 A(i)+注 5.2、5.3，定理 A(iii)，定理 A(ii)+§8 ✓。
- (b) 的「(M2) 以 CM22-T1.6(iii) 的形式……不可能成立」准确，限定语「以……的形式」恰当（其它形式的刻画原则未被排除）✓。
- (c) 的「在阶跃函数层面能通过放大检验的恰是 $\theta_{\mathsf V}$ 的像」：严格内容是「轨道矩非零 ⟹ 不在定义域；全部轨道矩为零 ⟺ $\theta_{\mathsf V}$ 像」；对 $\theta_{\mathsf V}$ 像，引理 4.3 的检验函数只是失去 $\asymp M$ 的主项，并没有证明它们「通过」了任何定义域检验（剩余项可能仍发散，观察 E 的数值正是如此）。「通过放大检验」不是已定义的概念，作为推论陈述易被误读（O3SR-05）。
- (d)：$b^{(r)}\in\mathrm{Dom}\,\mathfrak J_{\max}\setminus\mathrm{Dom}\,\mathfrak J_0$ ⟹ 链 $r$ 不是 $(0,0)$（否则 $\mathfrak J_0$ 自伴、$=\mathfrak J_{\max}$）⟹ $(1,1)$（O2 引理 3.1(iv)）✓。O3B 引理 D4 的证明用 (9)、命题 D1(iv)、定理 D2(iii)，最后一句还用命题 D1(iii)(v) 与 (11)；这些都在 O3B 注 5.2 所列「命题 D1 的 (i)(iii)–(vi) 与定理 D2」之内，在标架图卡下对一切极限圆链成立 ✓（列举不全，并入 O3SR-02）。「无须 $(\mathrm S_{\mathcal P,\sigma})$」准确 ✓。
- (e)：A-NO-COMMUTATION 的对象是 $W_{\lambda,\mathsf V}=-\mathsf G^2+\lambda^2N_{\mathsf V}$（每个 $\lambda$ 配自己的截断），Cor E1 的结论「存在 $\lambda$ 使 $[W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]\ne0$」，前提为两条非 THM 输入——稿件转述准确。「强形式否定由定理 A(iii) 在极大定义域层面无条件地给出」：定理 A(iii) 对每个截断点、任意 $(\rho^2,c)$ 给出 $P^{\rm seq}e_0\notin\mathrm{Dom}(T_{\max})$，从而弱意义下的交换关系（$P\xi\in\mathrm{Dom}\,W_{\max}$ 且 $W_{\max}P\xi=PW\xi$）对 $\xi=\psi_0$ 失败，且任何自伴延拓都不交换；这比 Cor E1 的「存在 $\lambda$」更强，限定语「在极大定义域层面」把两种交换概念（该记录 Lemma C 用核／分布意义）区分开了。表述准确；只是该记录另含 $\{2,3\}$，稿件已限定「在 $\mathcal P=\{2\}$」✓。

### 3.13 命题 7.1、观察 E、§8（第 295–316 行）

**命题 7.1。** $\langle\theta_{\mathsf V}g,\psi_m\rangle=\langle(E^*)^{-1}g,E\chi_m\rangle=\langle g,\chi_m\rangle=\sum_jt_{jm}\langle g,i^jh_{2j}\rangle$ ✓（$t$ 实）。$W^{\mathsf V}\psi_m=(D^2+\rho^2m+c)E\chi_m=E(D^2+\rho^2m+c)\chi_m$ ✓；$(Wb_\theta)_m=\langle g,W^\infty\chi_m\rangle+\rho^2\langle g,(m-N_\infty)\chi_m\rangle$ ✓；展开得两式（$[N,T^{\mathsf T}]_{mj}=(m-j)t_{jm}$）✓。$T=V_\infty^*E^{-1}V_{\{2\}}$（矩阵元 $\langle E^{-1}\psi_m,i^jh_{2j}\rangle=t_{jm}$）✓，$\|T^{\mathsf T}\|=\|T\|\le1+2^{-1/2}$ ✓；行有限，形式作用与有界算子一致 ✓。$W^\infty b^\infty\in\ell^2$（O1 定理 C）给「当且仅当」✓（$\rho^2=8\pi\lambda^2>0$）。数值：两式在 $m\le1595$ 上的相对残差 $4\times10^{-16}$、$2.4\times10^{-9}$；$\|T^{\mathsf T}\|_{1601\times1601}=1.690<1.7071$。另：Gram–Cholesky 给 $T^{\mathsf T}=L^{-1}$，与 A-GRAM/A-TAIL-DET 的结构相符。

**观察 E** 的全部数字由本人独立路线逐位复现（§4.3）。读法「来源是命题 7.1 的缺陷项」由命题 7.1 与 $T^{\mathsf T}W^\infty b^\infty\in\ell^2$ 逻辑上推出 ✓；「强烈提示，但不是证明」的定位恰当，标 `NUM`、不承重 ✓。

**§8。** 以 $\mathbf 1_{p^k\mathbb Z_p}$ 的 Fourier 变换 $p^{-k}\mathbf 1_{p^{-k}\mathbb Z_p}$ 符号计算：$\widehat{\sigma_p}=\sigma_p$ ✓；$\int\sigma_p|x|_p^zd^*x=1-p^{z-1}$，$z=\frac12-is$ 处为 $1-p^{-1/2-is}=m_{\mathsf V}(s)$ ✓。CCM24-T4.6 的转述 ✓。「轨道矩为零即被局部 Sonin 因子整除」「Sonin 路线只告诉我们去哪一类里找」是解释，标为不承重 ✓。第一条中「能通过放大检验」与推论 D(c) 同一措辞问题（O3SR-05）。

### 3.14 路线比较、Q 检验、§10 模板、范围与提示词合规

**路线表（第 127–137 行）。** 七条路线都写了机制与准确输入；audit_two、audit_three、audit_five、audit_seven 写了域条件与参数损失，audit_one、audit_four、audit_six 的域条件（audit_one 还有参数损失）为「—」。逐条判断：
- audit_three（选择）：输入 (1)(2)(3)、O1 的 Hermite 递推与母函数、CLASSIC-HermiteOscillator；域条件只用 $\mathcal F_{\mathsf V}\subset\mathrm{Dom}(T_0)$ 与系数平方可和；损失「只判定轨道矩非零者」——与 §3.9–§3.11 的核对完全一致 ✓。
- audit_two：$W^{\mathsf V}=EAE^{-1}$、$A=W^\infty+\rho^2(N_G-N_\infty)$（$N_G:=E^{-1}N_{\mathsf V}E$）✓；$(EAE^{-1})^*=\theta_{\mathsf V}A^*\theta_{\mathsf V}^{-1}$，故 $\mathrm{Dom}(W^{\mathsf V}_{\max})=\theta_{\mathsf V}\mathrm{Dom}(A^*)$ ✓；「$N_G-N_\infty$ 无界、与 $N$ 同阶……本文件不证明」如实标注 ✓。§10 audit_two 下一步中的 $GD-D^\dagger G=[N_\infty,G]$（由 $GN_G=E^*N_{\mathsf V}E$ 自伴）与 $[\mathbf H,D_2^k]=((1-4^{-k})(-\partial^2)+(1-4^k)4\pi^2x^2)D_2^k$ 本人逐项推出 ✓（不承重）。
- audit_one：所需输入（半局部基在固定点的 Plancherel–Rotach 型渐近）不可得，稿件判为阻断，理由引 A-SEMILOCAL-HAS-BANDS（`NUM`）与 CCM24-GAP-ANS 的 note。用 `NUM` 记录说明路线选择不违规，但第 129 行把「半局部链没有 Plancherel–Rotach 渐近」写成事实，应注明这是 `NUM` 证据支持的判断。
- audit_four（解释性）、audit_five（依赖 audit_one，条件式）、audit_six（局部参数，不选）、audit_seven（Friedrichs 不适用：$W_{m,m}=\rho^2m+c-a_m^2-a_{m-1}^2\to-\infty$ 只需 $a_m\sim m$）判断都对。
- **计数。** 第 137 行说「机制不同的适用路线有三条：audit_one、audit_two、audit_three」。audit_one 的输入不可得，按共同执行规则「适用路线较少时说明原因，不凑数」，准确的说法是两条适用（audit_two、audit_three）加一条解释性的 audit_four，audit_one 是自然但被阻断的路线（理由已写）。这是措辞问题，不影响路线选择（O3SR-03）。

**Q 检验（第 139–149 行）。**
- Q-CONTROL：逻辑对照成立且定位准确（§3.9 末）；数值对照的四项都能在作者输出与本人独立路线中找到 ✓。
- Q-INDEP：证明只用字典、$E$ 的显式式、Hermite 代数、Poisson 尾界、系数平方可和；不用半局部链或半局部基的任何渐近、不用 `CONJ`／`NUM`、不用 $(\mathrm S_{\mathcal P,\sigma})$ ✓（本人逐条核对）。
- Q-CIRCULAR：候选由截断直接定义，检验函数显式，结论不以任何延拓的存在或性质为前提 ✓。
- Q-EQUIVARIANT：$\Gamma$／$F_{\mathsf V}$ 逐链（引理 1.2）✓；$E$、$\theta_{\mathsf V}$ 是 $s$ 的乘子，与酉膨胀 $U_{2^k}$（乘以 $2^{iks}$）交换 ✓；复共轭（命题 B）✓；参数 ✓。

**§10 与替代路线库 §8 模板。** 有：原目标及精确量词、断点与最强严格结论、障碍类型及证据强度、audit_three（路线 A）、audit_two（路线 B，写了与 audit_three 的机制差异）、audit_one/audit_five/audit_four/audit_six、尚未解决的最小断点。缺或不全：
- 「原目标是否结清」一项没有（§0 第 38 行有「O3 保持 `partially_proved`」，但模板要求在 §10 写明「否」）；此前各轮冻结稿（O3B、O3C）都有这一行；
- 排除路线 audit_seven（Friedrichs）只在 §2，§10 未列；
- 「本次记录选择继续的路线与依据」「本次记录实际完成的证明及其文件位置」没有单独成行（内容散见 §2 与 §10）；
- 「建议下一项研究任务」写「见 §11 末与处置文件 §5」，而 §11 现为占位、处置文件尚不存在，冻结稿中这一指向是空的（O3B、O3C 的冻结稿在 §10 直接写了候选）。
这些合为 O3SR-03。

**范围。** $\mathcal P=\{2\}$、$\sigma=\frac12$、一切 $\lambda>0$、任意 $\rho^2\ge0$、$c\in\mathbb R$ ✓；$|\mathcal P|\ge2$、$\sigma\ne\frac12$ 未做 ✓（注 6.2 的说明合理：$|\mathcal P|\ge2$ 时膨胀点是 $\mathcal P$-单位的倍数，近处拷贝与 Fourier 侧波包的分离都要另行控制）。注 6.2 说证明「对任意单个素数 $\mathcal P=\{p\}$ 逐字成立」：本人核对了关键处——$Eg=\sum_kg(p^kx)$、$\|E\|=(1-p^{-1/2})^{-1}$、引理 3.1(b) 的对数界、引理 4.3 中近处拷贝 $y_k\le y/p\le y/2$、远处拷贝 $y_k\ge p^2y\ge4y$（因子 $\frac{4M+4}{\pi y_k^2}$ 更小）、$\nu=\min(\theta_*-\frac12,1-\theta_*)$ 照用、$\theta_{\mathsf V}g=g-p^{-1}g(\cdot/p)$ 与逆向刻画（$\beta_n-p^{-1}\beta_{n-1}=a_n$）——确实逐字成立。但它既不在 §1.3「证明」清单，也不在「不证明」清单，§0、§10 的范围又只写 $\{2\}$，状态不清（可选 O3SR-07）。

**本次记录提示词逐项。**

| 提示词要求 | 稿件的回答与位置 | 判断 |
|---|---|---|
| 用字典与模图把 $P^{\mathsf V}_\lambda$ 拉回 $\ell^2$，写出 $b^{\{2\}}$ 的系数，至少给出可计算的表示 | $b^{(x_0)}=V^*_{\{2\}}\mathbf 1_{[-x_0,x_0]}$（§0、§1.1）；$b_m=2\overline{\int_0^{x_0}\psi_m}$ 只在命题 C 的证明中出现；结合 (3)(7) 可得 $b_m=2\sum_{j\le m}t_{jm}(-i)^j\sum_k2^{-k}\int_0^{2^kx_0}h_{2j}$，而 $t_{jm}$ 的可计算性（Gram–Cholesky：$T^{\mathsf T}=L^{-1}$）只在 audit_two、§7 的解释里点到 | 实质具备，但没有作为显式公式单列（O3SR-04） |
| 判定 $b^{\{2\}}\in\mathrm{Dom}(T_{\max})$（半局部情形另找机制） | 否：定理 A(i)；机制为 $D^2$ 部分的 Green 恒等式（$-\mathsf G^2$ 在 $\mathcal F_{\mathsf V}$ 上就是微分式）加数算子项 $o(M)$ 加膨胀放大 | ✓，严格 |
| 判定两条链分量是否为实向量乘常数 | 是：命题 B，$(V^*g)^{(r)}\in(-i)^r\mathbb R^{\mathbb N_0}$ | ✓ |
| 判定是否逐链不在 $\mathrm{Dom}(T_0)$ 中 | 由定理 A(i) 平凡成立，问题不再出现（注 5.2、推论 D(a)） | ✓ |
| 三者成立时用 O3B 引理 D4 | 不成立，引理 D4 不适用 | ✓ |
| 如实标注 $(\mathrm S^0)$／$(\mathrm S)$ 的条件性 | 推论 D(d)（(M1) ⟹ 两链极限圆，无须 $(\mathrm S)$；引理 D4 在标架图卡下成立）、audit_five（$(\mathrm S^0_{\{2\},1/2})$）、§10（实际链亏指数以 $(\mathrm S)$ 为条件） | 内容正确；未点名 O3B 推论 8.1（O3SR-02 第 8 项） |
| 至少三种机制不同的适用路线、准确输入／域条件／参数损失／断点 | §2 七条 | 计数含被阻断的 audit_one，部分格为「—」（O3SR-03） |
| 未入单经典结果须自证或单列不承重 | 相干态、Poisson 尾界、Sobolev 型不等式自证；Plancherel–Rotach、Mehler 不用 | ✓ |
| 双向无界不擅用 Friedrichs | 不用（audit_seven） | ✓ |
| 较弱接口与数值单列；O3 保持 `partially_proved` | 观察 E 标 `NUM`；命题 7.1 单列为恒等式；O3 `partially_proved`；UNVER-C-PROLATE-REALIZATION 仍 `OPEN` | ✓ |
| Q-CONTROL／Q-INDEP／Q-CIRCULAR／Q-EQUIVARIANT | 四项俱在 | ✓ |
| §10 按替代路线库 §8 模板 | 缺若干项 | O3SR-03 |

### 3.15 对 O1、O2、O3B 的引用对照

| 稿件位置 | 引用 | 原文 | 判断 |
|---|---|---|---|
| 第 54、77、106、166 行 | O1 定理 A（$S$ 在 $\{i^mh_{2m}\}$ 下的矩阵为 $J_\infty$） | O1 定理 A(ii) 与 (15) | ✓ |
| 第 50、54、77 行 | O1 命题 E（$U(i^jh_{2j})=p^\infty_j\ell_\infty$） | 命题 E 原文是 $\mathcal VVe_m=p_m$（$dm$ 归一化），需加 Gamma 积分与归一化换算（稿件第 54 行写了 Gamma 积分；换算见 §3.1） | ✓ |
| 第 77、§9 [C] | O1 (8)(11) | O1 (8) $b_m=(-i)^m\kappa_m$、(11) 递推 | ✓ |
| 第 19、77、141、301 行 | O1 定理 C | $\beta\in\mathrm{Dom}(W^+_{\max})$ 在其证明第 1 步，$b\in\mathrm{Dom}(T_{sa})\subset\mathrm{Dom}(T_{\max})$ 在陈述 (9) | ✓ |
| 第 27、142、196 行，§9 | O1 §5 (F) | $594.50\to613.53$ | ✓ |
| 第 77、106、208、360 行 | O1 §(12)–(14) | O1 §4.1 的 (12)–(14)（写法混用节号与式号） | 实质 ✓ |
| 第 208 行 | O1 第 146 行 | 确为 $h_n=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}x)$ | ✓ |
| 第 11、44、52、105 行 | O2 §1.1 的 (1)(2)(3) | 一致 | ✓ |
| 第 46 行 | O2 引理 3.1(i) | $T_0^*=T_{\max}$，论证与 $\rho^2,c$ 无关 | ✓ |
| 第 277 行 | $\Gamma T_0\Gamma=T_0$ | O2 引理 3.1(ii) | ✓ |
| 第 289 行 | O2 引理 3.1（每链 $(0,0)$ 或 $(1,1)$） | 引理 3.1(iv) | ✓ |
| 第 118、135 行 | O2 §1.2 所引 C-PRIME2 记录 | O2 §1.2 并列 GRAM-RESPONSE 与 INVERSE-GRAM-LIMIT；稿件只列前者 | 不全（O3SR-02） |
| 第 11、46、75、104 行 | O3B §1.1 | 一致 | ✓ |
| 第 23、33、75、281、289 行 | O3B 引理 D4 | 前提与结论一致 | ✓ |
| 第 33、75、289 行 | O3B 注 5.2 | 「命题 D1 的 (i)(iii)–(vi) 与定理 D2 的证明只用每链 $(1,1)$ 与 $z=0$ 两实解」 | ✓ |
| 第 289 行 | 「引理 D4 只用 (9)、D1(iv)、D2(iii)」 | 另用 D1(iii)(v) 与 (11)，都在注 5.2 范围内 | 列举不全（O3SR-02） |
| 第 31、75 行 | O3B §8.2 (M1)(M2) | 引文省略「把 $\mathbf 1_{(0,\lambda]}$ 经该字典送回 $\ell^2$」 | 实质 ✓（O3SR-02） |
| 第 135 行 | O3B 命题 D3(e) | 「同其论证」，用法正确（实际链不知是否满足 (L)） | ✓ |
| 第 293 行 | O3B (M4) | 一致 | ✓ |
| 第 75 行 | O3B 命题 F、引理 7.1–7.3「只在路线比较中作对照」 | 全文未出现 | ✗（O3SR-02） |
| 第 133、381 行 | 「O3C 引理 3.1」「O3U」 | 未在记号约定与输入表中引入（O3C 引理 3.1 在类 (L) 下成立，与 audit_five 的「类 (L)」相符） | 不全（O3SR-02） |

## §4 证据

### 4.1 原样复跑

- 把 `library/evidence/route-c-o3-stv-check.py`（sha256 `9d91b42e3d0f437db39041558850e82289e5cdb92d36bb0b8c246713713e4efc`）复制到草稿区，逐行审读后以 `python3 -I` 原样运行。脚本只用 numpy，不读任何文件，只写 stdout。
- 用时 57.5 秒（real 0m57.466s），与稿件「约 1 分钟」相符；stderr 为空。
- 输出 `rerun-route-c-o3-stv-check.out.txt` 的 sha256 为 `ab956e932f9172b39d2c408634ae820449e56fa81e3bc0bb673cb70912471c98`，与库内 `route-c-o3-stv-check.out.txt` **逐字节一致**（`cmp`）。
- 审读所见：谱侧均匀网格 $h=0.05$、$|s|\le2.6N+80=4240$（169 601 个节点），长双精度离散 Stieltjes；$b_m=\int U(\mathbf 1_{[-x_0,x_0]})\overline{e_m}\,ds$ 以 $U\mathbf 1_{[-x_0,x_0]}(s)=\pi^{-1/2}x_0^{1/2-is}/(\frac12-is)$ 计算，$\psi_m'(x_0)$ 以逆 Mellin 的导数核计算——不依赖引理 1.1 的 $E\chi_m$ 结构，所以作者数据与本人以引理 1.1 为基础的 Gram–Cholesky 数据相互独立；[K] 的检验函数在谱侧构造（$U(E\chi)=\ell_2U\chi$）。[A] 的第三个窗口是 $[1000,1600)$，而 A-JACOBI-RESONANCE 记录的是 $[1000,2000]$（O3SR-02 第 7 项）。

### 4.2 §9 表、注 4.4 与观察 E 的逐项比对

| 组 | 稿件所述 | 复跑输出 | 判断 |
|---|---|---|---|
| [C] | $3.3\times10^{-15}$；$1.8\times10^{-12}$；$594.50,603.56,609.38,613.53$；$M=1590$ 为 $618.46$ | 同 | 一致 |
| [A] | $0.6779,0.6669,0.6600$（记录 $0.678,0.667,0.660$） | 同 | 数值一致；窗口差别未注明 |
| [R] | $\le1.5\times10^{-15}$；$\le6.1\times10^{-13}$（相对） | $8.0,6.1,6.5\times10^{-16}$、$1.5\times10^{-15}$；$6.1\times10^{-13}$、$1.5\times10^{-13}$ | 一致 |
| [I] | 相对 $\le4.2\times10^{-12}$ | $4.2,2.0\times10^{-12}$、$6.5,5.7\times10^{-14}$ | 一致 |
| [D] | 阿基米德 $/M^{3/4}=2.53\sim2.62$；半局部 $/M^{5/4}=0.65\sim0.73$（$x_0=1$）、$0.93\sim1.05$（$x_0=0.7$） | $2.531\sim2.620$；$0.648\sim0.727$；$0.931\sim1.047$ | 一致 |
| [K] | $\Vert f\Vert =0.990,1.000,1.000$；$K=3,4$ 与主项相对差 $7.4\times10^{-4}$、$5.9\times10^{-10}$；$\vert f'\vert /M=0.921,0.910,0.913$；系数在 $M$ 外相对 $\le1.2\times10^{-14}$；链分量 $0.5002/0.4998$、$0.5000/0.5000$（$K=2$：$0.427/0.573$）；$D^2$ 部分 $1434.63$、数算子部分 $15.6$ | 同（$K=4$：$\vert D^2\text{ part}\vert =1434.63$、$\vert N\text{ part}\vert =15.56$） | 一致 |
| [S] | 阿基米德 $x_0=1$ 为 $0.099$，其余 $0.99\sim41$；半局部 $0.354\sim4.23$，除以 $x_0$ 为 $1.22\sim1.44$ | $0.0988$；$0.993\sim41$；$0.354\sim4.23$；$1.22\sim1.44$ | 一致（比值的离散约 $\pm8\%$，「$\propto x_0$」只是粗略读法，标为 `NUM` 无碍） |
| [O] | $1.298,0.655,2.589,0.098$；比值 $0.504$、$1.994$；最后一项 $/M^{3/4}=3.92$ | $1.2981,0.6546,2.5887,0.0983$；$0.504$、$1.994$；$3.918$ | 一致 |
| [N] | $0.104,0.079,0.066,0.054,0.045,0.038$ | $0.1044,0.0789,0.0661,0.0541,0.0445,0.0379$ | 一致 |
| [P] | 三点一致到 $10^{-10}$ | 十位小数相同 | 一致 |
| 注 4.4 | $K=3,4$ 相差 $<0.1\%$；$\vert f'\vert /M=0.910$、$0.913$（预言 $0.913$）；$\Vert f\Vert =1.000$；链分量比 $0.5000$ | 同（$K=3$ 的链分量为 $0.5002/0.4998$） | 一致 |
| 观察 E | 均方根 $4.83/4.74/4.79$、$4.84/4.75/4.78$；最大 $6.93/6.84/6.80$、$6.94/6.87/6.81$；累积 $4.43,3.97,3.93,3.92$；$\mathbf 1_{[-1,1]}$ 按 $1.3M^{5/4}$；$b^\infty$ 收敛到 $24.87$ | 同；$\sqrt{618.46}=24.869$ | 一致 |
| §9 末的探查 | $\psi_{300}$ 在 $[0.6,1.4]$ 上：阿基米德单一波数 $86.7$（预言 $86.6$）；半局部同时含 $86.7$、$\approx172$、$\approx332$、$\approx568$，「即 $2^k\kappa(2^k\cdot1)$（$k=0,\dots,3$）——命题 C 中膨胀拷贝的直接可见形式」 | 不在脚本中；本人独立复算（indep4）：阿基米德 $86.5$；半局部 $[0.6,1.4]$ 上的峰 $43.4(0.99)$、$86.5(1.00)$、$171.8(1.00)$、$332.2(0.95)$、$571.1(0.57)$，$[0.8,1.2]$ 上 $43.9(0.90)$、$86.0(0.90)$、$171.8(0.89)$、$332.4(0.90)$、$567.7(1.00)$ | 所列四个峰都在，但**漏了同样强的 $\approx43.4$ 峰**（$k=-1$：$\frac12\kappa(x/2)$），它来自 $\chi_{300}$ 自身（$t_{j,300}$ 在 $j\approx76\sim98$ 处有显著项，$j<100$ 占能量 $8.3\%$），不是 (7) 中 $k\ge0$ 的膨胀拷贝（O3SR-06） |

正文中其余数字（第 21 行、第 36 行、第 142 行的 $2.59M^{3/4}$、第 254 行）也都能在复跑输出中找到。

### 4.3 独立核验脚本

均由本复核人编写，不与作者脚本共享代码，以 `python3 -I` 运行；stderr 全部为空。共同的 Hermite 求值器是本人写的对数缩放三项递推（$h_0=2^{1/4}e^{-\pi x^2}$ 起步，每超过 $10^{150}$ 重标一次），导数一律用恒等式 $h_n'=\sqrt{4\pi n}\,h_{n-1}-2\pi xh_n$（与稿件引理 4.1(a) 的形式不同）。

| 脚本（用时） | 与作者方法的差异 | 关键结果 |
|---|---|---|
| `rev_check_inputs.py`（约 1 s） | — | §2 的全部机械核对 |
| `rev_indep1_gram_cholesky.py`（23.7 s，$N=1600$） | **(a) 不用谱侧求积**：半局部 Gram 矩阵 $G_{ij}=2i^{j-i}\sum_{k\in\mathbb Z}2^{-\vert k\vert /2}\langle h_{2i},U_{2^k}h_{2j}\rangle$（A-GRAM-IS-INVERSE-MULTIPLIER），膨胀矩阵元以**精确 Gauss–Hermite 求积**（3201 个节点，Golub–Welsch 加 Newton，缩放权 $1/(n\phi_{n-1}^2)$；被积函数是 $\le4N$ 次多项式乘 Gauss 因子）；前向 Cholesky 给 $a_n=a^\infty_nL_{n+1,n+1}/L_{nn}$（A-TAIL-DET-IDENTITY Thm 3）与 $t_{jm}=(L^{-1})_{mj}$；$b^{(x_0)}=L^{-1}\beta$，$\beta_j=(-i)^j\sum_k2^{-k}\int_{-2^kx_0}^{2^kx_0}h_{2j}$（复合 Gauss–Legendre）；$\psi_m'(x_0)=(L^{-1}\delta)_m$ | 求积精确性对照 $\max\vert \langle h_{2i},h_{2j}\rangle-\delta_{ij}\vert =4.6\times10^{-13}$；$G$ 的奇偶块外元素 $\le5\times10^{-14}$，谱在 $[0.350,10.11]\subset[0.343,11.66]$。**复现作者的全部数字到所印位数**：[A] $0.6779,0.6669,0.6600$；[C] $594.50\ldots618.46$；[D] 全部 24 个数；[S] 全部 18 个数；[O] 全部；[N]；观察 E 全部。命题 B：$i^mb_m$ 的虚部相对 $\le7\times10^{-15}$。命题 C：$x_0\in\{1,0.7,2,1.5\}$、两种情形、$m\le1597$，相对 $\le9\times10^{-11}$。命题 7.1：两式残差 $4\times10^{-16}$、$2.4\times10^{-9}$；$\Vert T^{\mathsf T}\Vert =1.690\le1.7071$。**(c) 轨道矩律的对抗组合**：$\mathbf 1_{[-1,1]}-2^{-1/2}\mathbf 1_{[-\sqrt2,\sqrt2]}$（两类矩 $\pm1$，总矩 0）仍按 $1.94M^{5/4}$ 增长；$\mathbf 1_{[-1,1]}+\mathbf 1_{[-1.5,1.5]}-\frac12\mathbf 1_{[-3,3]}$ 的系数比 $1.009$；$\mathbf 1_{[-1.5,1.5]}-\frac12\mathbf 1_{[-3,3]}$（矩 0）相对值 $0.84\to0.35\to0.17$ 递减 |
| `rev_indep2_testfunction.py`（67 s） | **(b) 检验函数在 $x$ 图像中直接构造**：$\chi=\sum c_nh_n$ 逐点求和、对膨胀拷贝求和得 $f'(x_0)$；链分量走两条路线（$E(F_\infty\chi)$ 的 $x$ 图像求和；Cholesky 系数 $f_m=(L^{\mathsf T}x)_m$ 乘 $\psi_m'(x_0)$）；定理 A(i) 的配对以矩阵 $W$ 直接算 | 复现 [K] 的全部数字（$K=2,3,4$）并推进到 $K=7$（$M=50266$）：$\vert f'\vert /M\to0.9133$、$\vert (\Pi_rf)'\vert /M\to0.4567$（预言 $0.91331$、$0.45666$）；$(x_0,\theta_*,\epsilon)=(0.7,0.6,0.5),(\sqrt2,0.9,0.1),(3,0.75,0.2),(0.3,0.55,0.3)$ 的比值都收敛到 $1.0000$；$\vert f(x_0)\vert \approx0.595$ 有界。引理 1.2 的两条路线一致到 $3\times10^{-14}$。定理 A(i) 的数值面：$\vert \langle b,Wd_K\rangle\vert =32.6,171.5,709.5$（$K=2,3,4$），$\Vert d_K\Vert \approx0.707$，与 $2x_0^2\vert (\Pi_rf_K)'(x_0)\vert $ 只差 $6.7\sim9.0$（$K=2$）与约 $7.8$（$K=3,4$）。引理 4.3(b) 三类误差：$K=3,4$ 都在稿件的界内（远处界 $1.3\times10^{-55}$、$3.7\times10^{-232}$）；$K=5$ 以 80 位 mpmath 算出 $2^K\vert \tau'(y)\vert =2.0\times10^{-30}\le1.9\times10^{-25}$、近处 $7.0\times10^{-31}\le7.5\times10^{-25}$ |
| `rev_indep3_constants.py`（76 s） | (d) 常数与不等式抽查（numpy／mpmath 40 位／sympy） | 引理 4.1(b)：$n\le400$ 两比值 $\le0.751$、$0.277$；(c)：算子范数比 $\le0.980$，尾界 45 例无违反；(d) 成立（在 $x=0.5,1.2$ 处几乎取等）。引理 4.2：级数＝闭式（$8\times10^{-41}$），$F\Psi_\alpha=\Psi_{-i\alpha}$（$4\times10^{-41}$），Poisson 界 480 例无违反。引理 3.1(b)：$Eh_0$、$Eh_4$ 的三个比值到 $x=2^{-40}$ 有界。$U(h_0)$、(1)、(2) 中 $E$ 与 $\theta_{\mathsf V}$、$\vert L_{\mathsf V}\vert ^2=w$、$\int\vert \ell_\infty\vert ^2=2^{3/2}\pi$、$\psi_0$ 显式式（逆 Mellin 三点 $10^{-22}$）全真。注 3.4 的 Hermite 恒等式（$6\times10^{-40}$）。**§0 第 19 行的符号**：非偶检验函数下精确值与 $(x_0^2-\lambda^2)$ 版一致，与第 19 行的 $(\lambda^2-x_0^2)$ 版不符（$x_0=0.7$：$5.2264-0.5839i$ 对 $3.3987-0.4776i$；$x_0=1.6$：$9.7084-2.1724i$ 对 $9.8348-2.2343i$）。酉性矩估计 $k\le30$ 成立。$\sigma_p$ 自反、Mellin 为 $1-p^{z-1}$（符号计算）。$\frac{1+\theta_*^2}{4(1-\epsilon)}$ 的上确界 1 只在被排除的角点逼近 |
| `rev_indep4_wavenumber_probe.py`（2.8 s） | §9 末探查的独立复算（用 indep1 的 $L$） | 见 §4.2 末行：多出一个与其它峰同样强的 $\approx43.4$ 峰（$k=-1$）；$\chi_{300}$（只取 $k=0$ 拷贝）本身就有 $44.3$ 与 $86.3$ 两峰 |
| `rev_indep5_orbit_face.py`（13 s） | (c) 定理 A(ii) 第 268 行机制的直接核对：类 $\{1\}$ 上的检验函数与各 $V^*g$ 的配对；$\Theta_{\rm bad}$ 的作用 | 配对与轨道矩成比例：$\mathfrak m_C=\frac12,2,0$ 时比值 $0.500,2.000,0.000$（$K=3,4$，两链）。**$\Theta_{\rm bad}$ 的必要性**：$\{1,\sqrt2\}$ 时 $\Theta_{\rm bad}=\{2^{-1/2}\}$，取 $\theta_*=2^{-1/2}$ 则 $\vert (\Pi_0f)'(\sqrt2)\vert /M\equiv0.317$（另一类在 $M$ 阶上出现），取 $\theta_*=0.75$（$\nu_0=0.085$）为 $0.21,0.069,8\times10^{-4},2\times10^{-11}$（$K=3..6$），$\theta_*=0.6$（$\nu_0=0.237$）衰减更快；$K=3,4$、$\theta_*=0.75$ 时 $\mathbf 1_{[-\sqrt2,\sqrt2]}$ 的配对 $157$、$215$ 来自 $D^2$ 部分（即这一慢速分离），数算子部分只有 $7.7$、$2.6$ |
| `rev_debug_l41d.py` | 引理 4.1(d) 数值核对的调试（以精确导数代替 `np.gradient`） | 四点都成立；indep3 已改用精确导数 |

数值只作对照，不承担任何结论；本报告对每个严格结论的判断都基于 §3 的手推。数值与稿件的严格陈述没有任何矛盾；与稿件文字不符的只有两处说明性内容：§0 第 19 行边界项的符号（O3SR-01，另有手推）与 §9 末不承重探查的描述（O3SR-06）。

### 4.4 复核人文件清单（`/home/user/work/o3d-review/reviewer-scratch/`）

（sha256 见下表；本报告自身的 sha256 见最终回复。）

| 文件 | 说明 | sha256 |
|---|---|---|
| `route-c-o3-stv-check.py` | 作者脚本的原样副本（只读） | `9d91b42e3d0f437db39041558850e82289e5cdb92d36bb0b8c246713713e4efc` |
| `rerun-route-c-o3-stv-check.out.txt` | 复跑输出（与库内逐字节一致） | `ab956e932f9172b39d2c408634ae820449e56fa81e3bc0bb673cb70912471c98` |
| `rerun-route-c-o3-stv-check.err.txt` | 复跑 stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rerun-time.txt` | 复跑用时 | `31c678b65d9da2e848699df9c9e4e71092484ec6b5fd296c47cca30eec8bf414` |
| `rev_check_inputs.py` | §2 机械核对脚本 | `05bf4de1842e203ee31ab9318bb232399686b6407ff609a7ad7ea4f38a4f31b8` |
| `rev_check_inputs.out.txt` | 其输出 | `365737df367c117a6a021f15262ae991485734d28304864d7da23b55e4bf2e6a` |
| `rev_check_inputs.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rev_indep1_gram_cholesky.py` | (a)(c) Gram–Cholesky 独立路线 | `3e406e445f5b45dfcb5d923cc91a2195eebc9e33cb4e6de200a4a82c99e1497b` |
| `rev_indep1_gram_cholesky.out.txt` | 其输出（N=1600） | `43e40ef00f2fb60e67f39bd1345859a87678911ec5df4ff6583d01af1763f8e6` |
| `rev_indep1_gram_cholesky.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rev_indep1_time.txt` | 用时 | `fe104f4b0ef38e209cafc049a8afb37da8a27d818bd4c7096c4fdc749f7f3c09` |
| `rev_indep1_L.npy` | indep1 生成的 Cholesky 因子 L（1601×1601） | `3c764e9ddd17a7b38c201b8a64aaf33f29c61aac273a6ec5feca6e800bc8217e` |
| `rev_indep1_a.npy` | indep1 生成的半局部 a_0..a_1599 | `7e089c9fce5f9c654b634b10eaf8ecb7d1067182bc838999bf9f07d3e05c30f2` |
| `rev_indep2_testfunction.py` | (b) x 图像中的检验函数 | `cfd419a4d83903a8edfecb83138295a542f8a88f3eca3df9282e63a41c79a69f` |
| `rev_indep2_testfunction.out.txt` | 其输出 | `bf5e07423c545ffb38946be137a83cd64f8f90a7934d50e81969c149f82b4431` |
| `rev_indep2_testfunction.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rev_indep2_time.txt` | 用时 | `1f3ecf44da62bb5953a08315a5f2cef8f0a201180887025b12d3a69203ffcd62` |
| `rev_indep3_constants.py` | (d) 常数与不等式抽查 | `eee024bd39f24f18789a6991d7949f978a423976648875baa44742d9a7442e99` |
| `rev_indep3_constants.out.txt` | 其输出 | `f66520a11e306a559fdbc0aa0cbe24b98ef5529d28953b2ecd591fe6e5bf48fb` |
| `rev_indep3_constants.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rev_indep3_time.txt` | 用时 | `87e0f43e67427d166b6bba00da7c281fb4aa3caeb99c6ceb5d36258254c8b664` |
| `rev_indep4_wavenumber_probe.py` | §9 末探查的独立复算 | `b61ebf21ea1a64d2a8fe8c569f32055a9a4faea87426b43b759ae7ee64ec2760` |
| `rev_indep4_wavenumber_probe.out.txt` | 其输出 | `a9a49cfc792272a4d342814cdd9e708992d99d17de4dd43f71b5f4ee976425c2` |
| `rev_indep4_wavenumber_probe.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rev_indep4_time.txt` | 用时 | `24b2a85d5d575dc2b1155ff4a409670aaf8c6bbc3e25d3905f0145ce5472794f` |
| `rev_indep5_orbit_face.py` | (c) 定理 A(ii) 机制与 Θ_bad | `c60930457227dd7a15a70d475fe53bf62728b0c097d658c88181db1a33751730` |
| `rev_indep5_orbit_face.out.txt` | 其输出 | `7975235cb32e75c3847bdce7191f1e1f6d2e8c26548c09e90ddc372f6fba9bcb` |
| `rev_indep5_orbit_face.err.txt` | stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `rev_indep5_time.txt` | 用时 | `1d0a07227747dfab5e4af577df464f794e777a8b4decdd414bf935731f8c3a31` |
| `rev_debug_l41d.py` | 引理 4.1(d) 数值核对的调试脚本 | `4ae51e1970550c9a690fe95958fb79aca96fb86a2afd1a7c9c8d075f3a948665` |
| `rerun-check/rev_indep1_gram_cholesky.out.txt` | 五个独立脚本的整体重跑输出（除计时行外与上列输出相同） | `92804ce862e4468d81a5df15f319db032630365fa4bfe9adbe0effd3957b16fc` |
| `rerun-check/rev_indep2_testfunction.out.txt` | 同上 | `ee79ce203d9447ac960c2a5576f20388f3e93842cf3f0fe20bbebf9b32a50a31` |
| `rerun-check/rev_indep3_constants.out.txt` | 同上 | `7d81795dce1cd23ef0fb7d207f20bf4a9e4c94be349129fa57dadee2f17f157f` |
| `rerun-check/rev_indep4_wavenumber_probe.out.txt` | 同上 | `a9a49cfc792272a4d342814cdd9e708992d99d17de4dd43f71b5f4ee976425c2` |
| `rerun-check/rev_indep5_orbit_face.out.txt` | 同上 | `7975235cb32e75c3847bdce7191f1e1f6d2e8c26548c09e90ddc372f6fba9bcb` |

## §5 逐条发现

没有 BLOCKER，没有 MAJOR。六条 MINOR、一条可选。

### O3SR-01（MINOR）§0 中阿基米德边界项的符号写反

**位置：** 第 19 行（「$\langle\mathbf 1_{[-x_0,x_0]},W\varphi\rangle$ 含边界项 $(\lambda^2-x_0^2)(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)})$」）。

**问题：** 对 $W_\lambda=-\partial_x(\lambda^2-x^2)\partial_x+(2\pi\lambda)^2x^2$，$\int_{-x_0}^{x_0}\overline{W\varphi}=-[(\lambda^2-x^2)\bar\varphi']_{-x_0}^{x_0}+\cdots$，边界项是 $(x_0^2-\lambda^2)(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)})$。第 19 行的符号与此相反，也与注 3.4（第 196 行）的 $(x_0^2-\lambda^2)h_{2m}'(x_0)$ 不一致。本人以非偶检验函数数值核对，精确值与 $(x_0^2-\lambda^2)$ 版一致，与第 19 行的版本不符（§4.3 indep3 [S0]）。

**为何是问题：** 文内前后不一致；不影响「$x_0\ne\lambda$ 时关于 $\|\varphi\|$ 无界」与任何定理。

**建议的最小修改：** 第 19 行改为「含边界项 $(x_0^2-\lambda^2)(\overline{\varphi'(x_0)}-\overline{\varphi'(-x_0)})$」。

### O3SR-02（MINOR）输入转述、引用与承载清单的若干不精确处（均不承重）

**位置与问题：**
1. 第 75 行：「（O3B 的）命题 F 与引理 7.1–7.3 只在路线比较中作对照」，但 §2 路线表与全文都没有出现它们。
2. 第 133 行「O3C 引理 3.1」、第 381 行「O3U」：这两个简称没有在记号约定（第 7 行）引入，相应文件也不在 §1.2、§1.4 的输入表中（O3C 即 `route-c-o3-canonical-boundary-parameter.md`，其引理 3.1 在类 (L) 下，与 audit_five 的「类 (L)」相符；O3U 即 `route-c-o3-unified-chain-averaging.md`）。
3. 第 118、135 行把「实际链 $a_m/\alpha_m\to1$」只归于 C-PRIME2-GRAM-RESPONSE；该记录只给比值公式，$d_n\to d_\infty>0$ 需要 C-PRIME2-INVERSE-GRAM-LIMIT（O2 §1.2 两者并列）。
4. 第 289 行：「O3B 引理 D4 的证明只用 O3B (9)、命题 D1(iv)、定理 D2(iii)」；该证明末句还用命题 D1(iii)(v) 与 (11)。都在 O3B 注 5.2 的范围内，结论不变。
5. 第 75 行引 O3B §8.2 时以省略号略去「把 $\mathbf 1_{(0,\lambda]}$ 经该字典送回 $\ell^2$ 即得候选」，全文也没有说明 O3B 的 $\mathbf 1_{(0,\lambda]}$（半直线 $x$ 图像，$\iota^*\mathbf 1_{(0,\lambda]}=\mathbf 1_I/\sqrt2$）就是本稿 $\mathbf 1_{[-\lambda,\lambda]}$ 的常数倍；按模图字面读，$\mathbf 1_{(0,\lambda]}\notin L^2(d^*u)$。读者需自行完成这一识别（§3.1）。
6. 第 77、106、208、360 行「O1 §(12)–(14)」混用节号与式号（应为「O1 §4.1 的 (12)–(14)」）。
7. 第 325 行（§9 [A]）说复现 A-JACOBI-RESONANCE 的 $0.678,0.667,0.660$，但记录的第三窗口是 $[1000,2000]$，脚本用 $[1000,1600)$；数值相容，窗口差别未注明。
8. 本次记录提示词要求如实标注实际链的边界图卡以 $(\mathrm S^0)$／$(\mathrm S)$ 为条件；稿件的内容正确（audit_five、§10、推论 D(d)），但 §1.2、§1.4 都没有点名出处 O3B 推论 8.1（及 O3U 推论 8.1(a)）。
9. 措辞：第 54 行 $p^\infty_j$ 的定义未写「首项系数为正」（等式 $U(i^jh_{2j})=p^\infty_j\ell_\infty$ 的符号依赖这一约定）；第 56 行「酉性只在……$\Pi_r$ 为正交投影时用到」不准确（$V$ 等距时 $\Pi_r=V\mathbf 1_{\ell^2_r}V^*$ 已是正交投影，真正用到满射的是 $P^{\rm seq}_{x_0}$ 为投影、$F_{\mathsf V}$ 可逆与 (iii) 的交换陈述）；第 123 行的背景清单漏了推论 D(d) 所用的 von Neumann 事实（亏指数 $(0,0)$ 的闭对称算子自伴）与 Gamma 积分。
10. 第 117 行：该行承重标为「否」，括注称推论 D(d)「只用后两者的『至多 1』」；实际只用 CLASSIC-JacobiDeficiency（经 O2 引理 3.1(iv)），S-HERMITE-DEFICIENCY 与此无关；推论 D(d) 是严格结论，CLASSIC-JacobiDeficiency 经 O2 承重。

**为何是问题：** §1.2、§1.4 的作用正是给出准确承载；本次记录提示词要求核对转述与出处。全部不承重，没有任何结论依赖这些措辞。

**建议的最小修改：** 1 删去该句或改为「不使用」；2 在记号约定中引入 O3C、O3U（附文件名），并在 §1.4 加一行「O3C 引理 3.1、O3U 推论 8.1(a)｜本地 reviewed｜只在 audit_five 与 §10」；3 §1.4 该行补 C-PRIME2-INVERSE-GRAM-LIMIT（仍「否」）；4 改为「只用 O3B (9)、(11)、命题 D1(iii)–(v)、定理 D2(iii)，均在注 5.2 的范围内」；5 在 §1.1「半局部基」段或 §1.2 加一句识别说明；6 统一为「O1 §4.1 的 (12)–(14)」；7 [A] 注明「记录用 $n\le2000$、第三窗口 $[1000,2000]$，本表取其子窗口 $[1000,1600)$」；8 §1.2 的 O3B 条目补「推论 8.1（实际链图卡的条件性）」；9 第 54 行补「首项系数为正」，第 56 行改为「满射只在 $P^{\rm seq}_{x_0}$ 为投影、$F_{\mathsf V}$ 可逆与定理 A(iii) 的交换陈述中用到」，第 123 行补「von Neumann 亏指数理论的基本事实、Gamma 积分」；10 第 117 行改为「部分（CLASSIC-JacobiDeficiency 经 O2 引理 3.1(iv) 承担推论 D(d) 的『每链至多 1』；其余只作阿基米德对照）」。

### O3SR-03（MINOR）路线计数与 §10 模板

**位置：** 第 137 行（「机制不同的适用路线有三条：直接渐近（audit_one）、……」）；第 129 行（audit_one 的阻断理由）；第 129、132、134 行的「—」格；§10（第 338–383 行），尤其第 383 行与 §11（第 385–387 行）。

**问题：**
1. audit_one 的准确输入（半局部基在固定点的 Plancherel–Rotach 型渐近）不可得，稿件自己判为阻断；把它算作三条「适用」路线之一，与共同执行规则「适用路线较少时说明原因，不凑数」不合。准确的说法是：适用的有 audit_two、audit_three（加解释性的 audit_four），audit_one 是自然但被阻断的路线。第 129 行把「半局部链没有 Plancherel–Rotach 渐近」写成事实，其依据 A-SEMILOCAL-HAS-BANDS 是 `NUM`，应注明。audit_one、audit_four、audit_six 的域条件（audit_one 还有参数损失）为「—」，可补「不适用／无」等明确字样。
2. §10 缺替代路线库 §8 模板的「原目标是否结清：否」一行（此前各轮冻结稿都有）；排除路线 audit_seven 未在 §10 列出；「本次记录选择继续的路线与依据」「本次记录实际完成的证明或反证及其文件位置」未单独成行；「建议下一项研究任务」指向的 §11 末与处置文件 §5 在冻结稿中都还不存在。

**为何是问题：** 本次记录提示词与共同执行规则对路线比较与障碍记录有明确格式要求；不影响任何数学结论与路线选择。

**建议的最小修改：** 第 137 行改为「机制不同且适用的路线有两条：阿基米德坐标中的算子共轭（audit_two）与对偶加旗内检验函数（audit_three）；audit_four 是解释性的；直接渐近（audit_one）是自然的第三条，但其输入不可得（A-SEMILOCAL-HAS-BANDS、CCM24-GAP-ANS，`NUM` 证据），audit_five 依赖 audit_one……」；第 129 行补「（`NUM` 证据）」；§10 补「**原目标是否结清.** 否。O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`」，补「**路线 audit_seven（排除）.** Friedrichs：$T_0$ 不下有界，不适用」，并把「建议下一项研究任务」写成具体候选（例如 $\theta_{\mathsf V}$ 像的定义域归属、$|\mathcal P|\ge2$ 的放大定理），提示词留待处置文件。

### O3SR-04（MINOR）$b^{\{2\}}$ 的系数没有以显式的可计算表示单列

**位置：** 第 11–12 行（定义）、第 192–194 行（命题 C 及其证明）、第 62 行 (3)；第 130、297–303 行（$t_{jm}$ 的 Cholesky 结构只在 audit_two、§7 出现）。

**问题：** 本次记录提示词第一项要求「写出向量 $b^{\{2\}}$ 的系数，至少给出可计算的表示」。稿件把 $b^{(x_0)}$ 定义为 $V_{\{2\}}^*\mathbf 1_{[-x_0,x_0]}$；系数公式 $b_m=2\overline{\int_0^{x_0}\psi_m}$ 只在命题 C 的证明中出现，与 (3)、(7) 第二式合起来才得到 $b^{(x_0)}_m=2\sum_{j\le m}t_{jm}(-i)^j\sum_{k\ge0}2^{-k}\int_0^{2^kx_0}h_{2j}$；$t_{jm}$ 的可计算性（Gram–Cholesky：$G=|\ell_2(\mathsf G)|^2=LL^{\mathsf T}$，$t_{jm}=(L^{-1})_{mj}$；或谱侧 $b_m=\pi^{-1/2}\int x_0^{1/2-is}(\frac12-is)^{-1}\overline{p_m(s)L_{\mathsf V}(s)}\,ds$）只在 audit_two、§7 的解释与 §9 脚本里。内容实质具备（本人的独立核验正是按这一表示计算的，结果与作者的谱侧计算逐位一致），但没有作为答复写出。

**为何是问题：** 提示词逐项合规；读者需要从三处拼出系数表示。

**建议的最小修改：** 在命题 B 或命题 C 后加一条「系数表示」：写出上面两种等价公式，并注明 $t_{jm}=(L^{-1})_{mj}$（A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY 的 Cholesky 结构；只作计算用，不承重）。

### O3SR-05（MINOR）「能通过放大检验的恰是 $\theta_{\mathsf V}$ 的像」是未定义的说法

**位置：** 第 32 行（推论 D(c)）、第 289 行（其证明「(c) 是定理 A(ii) 与 §8」）、第 314 行（§8 第一条）。

**问题：** 定理 A(ii) 的严格内容是：轨道矩非零 ⟹ 两链分量都不在极大定义域中；有限阶跃函数中全部轨道矩为零 ⟺ 属于 $\theta_{\mathsf V}$ 的像。对 $\theta_{\mathsf V}$ 像，引理 4.3 的检验函数只是失去 $\asymp M$ 的主项；稿件并没有（也不能）证明它们「通过」任何定义域检验——剩余项可能仍发散，观察 E 的数值正提示如此。「通过放大检验」不是已定义的概念，放在推论（严格结论）中容易被读成关于定义域的肯定陈述。

**为何是问题：** 推论 D 列在「本文件证明」清单中；措辞应与严格内容一致。

**建议的最小修改：** 第 32 行改为「(c) 在阶跃函数层面，定理 A(ii) 的判据不能排除的恰是 $\theta_{\mathsf V}$ 的像（全部轨道矩为零）；$\theta_{\mathsf V}$ 正是……的映射（§8）」；第 314 行相应改为「Sonin 路线产生的候选正是放大判据不能排除的那一类」。

### O3SR-06（MINOR）§9 末探查的描述漏了一个同样强的波数

**位置：** 第 336 行；第 129 行（audit_one 引用「§9 的探查」）。

**问题：** 稿件说半局部 $\psi_{300}$ 在 $[0.6,1.4]$ 上「同时含 $86.7$、$\approx172$、$\approx332$、$\approx568$，即 $2^k\kappa(2^k\cdot1)$（$k=0,\dots,3$）——命题 C 中膨胀拷贝的直接可见形式」。本人独立复算（`rev_indep4_wavenumber_probe.py`，用 Gram–Cholesky 的 $t_{j,300}$）得到这四个峰，另有一个与之同样强的 $\approx43.4$ 峰（$[0.6,1.4]$ 上相对高度 $0.99$；$[0.8,1.2]$ 上 $0.90$），恰是 $k=-1$ 的 $\frac12\kappa(x/2)=43.4$。它来自 $\chi_{300}=E^{-1}\psi_{300}$ 自身（只取 $k=0$ 拷贝时已有 $44.3$、$86.3$ 两峰；$t_{j,300}$ 在 $j\approx76\sim98$ 处有显著项，$j<100$ 占能量 $8.3\%$），不是 (7) 中 $k\ge0$ 的膨胀拷贝。这与稿件 audit_two 中「$T$ 在指标上按倍数窗口扩散」的说法相符，但与第 336 行「即 $k=0,\dots,3$」的归因不符。

**为何是问题：** 该探查「不入脚本、不承重」，但它是正文中的数值陈述，且被 audit_one 引为理由；描述应与可复现的计算一致。不影响任何结论（audit_one「$\psi_m$ 在 $x_0$ 附近含多个波数」仍成立）。

**建议的最小修改：** 第 336 行改为「半局部同时含 $\approx43$、$86.7$、$\approx172$、$\approx332$、$\approx568$，即 $2^k\kappa(2^k\cdot1)$（$k=-1,0,\dots,3$）；$k\ge0$ 的四个来自 (7) 的膨胀拷贝，$k=-1$ 的一个来自 $\chi_{300}$ 自身（$T$ 的倍数窗口扩散）」，并说明探查的计算方法（或把它并入脚本）。

### O3SR-07（可选）范围与几处表述的改进

1. **注 6.2 的状态。** 注 6.2（第 293 行）说证明对任意单个素数「逐字成立」。本人核对了关键处（§3.14），确实成立；但它既不在 §1.3 的「证明」清单，也不在「不证明」清单，§0、§10 的范围又只写 $\{2\}$。建议明确：或把单素数情形列为注记（未经复核、不入结论），或纳入范围并写出所需的几处改动（膨胀比 $p$、$\|E\|=(1-p^{-1/2})^{-1}$、$\theta_{\mathsf V}g=g-p^{-1}g(\cdot/p)$、逆向刻画的 $\beta_n=p^{-n}\sum_{m\le n}p^ma_m$）。
2. **定理 A(ii) 的系数。** 注明 $a_i\in\mathbb R$，或把第 268 行写成 $\sum_ia_i\overline{x_i^2(\Pi_rf)'(x_i)}$（复系数时模不变，结论不受影响）。
3. **渐近的起始。** 定理 A(ii) 中 $o(1)$ 的出现依赖 $(1-2^{-\nu_0})\theta_*y\to\infty$；$\nu_0$ 小时起始很慢（本人数值：$\{1,\sqrt2\}$、$\theta_*=0.75$、$\nu_0=0.085$ 时 $K=3,4$ 另一类仍有 $0.21M$、$0.069M$ 的贡献，$\theta_*=2^{-1/2}\in\Theta_{\rm bad}$ 时恒为 $0.317M$）。可在证明后加一句说明 $\Theta_{\rm bad}$ 的排除是必要的，并可把这组数值放进 §9。
4. **小处。** 注 5.3 的主项下界可写成 $2\lambda\cdot2^{1/4}\pi\theta_*y^2$（稿件的 $\lambda\cdot\ldots$ 也对，只是松了因子 2）；引理 3.1(b) 中 $\sum_{k\le k_x}4^k\le\frac43x^{-2}$（稿件写 $4/x^2$，也对）；§9 [S] 的「系数 $\propto x_0$」离散约 $\pm8\%$，可写「近似」。

## §6 结论与对后续的建议（只作建议，不改稿）

### 6.1 认可的已证范围

在 $\mathcal P=\{2\}$、$\sigma=\frac12$、一切 $\lambda>0$、任意 $\rho^2\ge0$、$c\in\mathbb R$ 下，以下结论的证明经逐步核对成立；所用输入只有本地 reviewed 的 O1、O2、O3B，THM 记录 A-CHAIN-IS-CCM24-27、CCM24-T1-S4、C-ARCH-JACOBI，经典清单 CLASSIC-HermiteOscillator、CLASSIC-CarlemanDeterminacy、CLASSIC-MRieszDensity（CLASSIC-JacobiDeficiency 经 O2），与背景分析：
- **字典**（§1.1、引理 1.1、1.2）：$V_{\{2\}}$ 是 A-CHAIN-IS-CCM24-27 的字典在 $x$ 图像中的忠实写法（无 $s\mapsto-s$、相位 $i^m$、$u^{1/2}$ 扭转与测度换算都对，模图截断即乘以 $\mathbf 1_{[-x_0,x_0]}$）；$V_{\{2\}}$ 酉；$\psi_m=E\chi_m$、$\mathcal F^{(M)}_{\mathsf V}=E\mathcal F^{(M)}_\infty$、$F_{\mathsf V}E=EF_\infty$。
- **函数侧形式作用**（引理 3.1–3.3、推论 3.2′）：$W^{\mathsf V}=D^2+\rho^2N_{\mathsf V}+c$ 在 $\mathcal F_{\mathsf V}$ 上逐点成立，Green 恒等式在 $0$ 处无边界项，数算子项在 $\mathcal F^{(M)}_{\mathsf V}$ 上为 $o(M)$。
- **命题 B**（实性）与**命题 C**（形式作用的精确式 (7)）；注 3.4 的阿基米德对照。
- **引理 4.1–4.3**：全部初等、自证；膨胀放大 $|(\Pi_rf_K)'(x_0)|\ge c_0M$、$\|f_K\|\le(1-2^{-1/2})^{-1}$，常数与 $\frac{1+\theta_*^2}{4(1-\epsilon)}<1$ 的使用正确。
- **定理 A**：(i) 每个截断向量 $b^{(x_0)}$（含候选 (M1) 的 $b^{\{2\}}$）两条链分量都不在相应链的极大定义域中；(ii) 有限阶跃组合只要某一 $2^{\mathbb Z}$ 轨道类的轨道矩非零即同样不在其中，全部轨道矩为零者恰为 $\theta_{\mathsf V}$ 的像；(iii) $\mathbf 1_{[-x_0,x_0]}u$（$u\in V_{\{2\}}(c_{00})$，$u(x_0)\ne0$）不在其中，CM22-L1.3 的半局部类比不成立，$T_0$ 的任何自伴延拓都不与 $P^{\rm seq}_{x_0}$ 或其 Fourier 共轭交换。
- **注 5.3**（$\eta_{\mathsf V}$ 传输 $E\mathbf 1_{[-\lambda,\lambda]}$ 同样被排除）、**推论 D**（(c) 的措辞见 O3SR-05）、**命题 7.1**（$\theta_{\mathsf V}$ 像的精确恒等式）。

逻辑对照成立：定理在阿基米德情形为假（O1 定理 C），证明中 $E\ne1$ 恰在引理 4.3 的主项（$E\chi$ 的第 $K$ 个膨胀拷贝）处用到；没有暗用半局部链或半局部基的渐近，没有未声明地使用 $V_{\{2\}}$ 的满射，没有把阿基米德论证不加说明地搬到半局部（$0$ 处的对数奇性由引理 3.1(b) 单独处理）。上述认可不依赖 §5 的修正：六条 MINOR 都只需文字修正。

### 6.2 未证范围（稿件如实列出，复核同意）

- $\theta_{\mathsf V}$ 像（轨道矩为零的候选，包括 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 与注 6.1 的传输 Sonin 向量）的定义域归属：观察 E 是 `NUM`，命题 7.1 把它归结为 $[N,T^{\mathsf T}]b^\infty\in\ell^2$。
- (M1) 的其它来源；(M3)、(M4)；实际链的亏指数（仍以 $(\mathrm S_{\mathcal P,\sigma})$ 为条件）与带渐近意义的边界图卡（以 $(\mathrm S^0_{\mathcal P,\sigma})$ 为条件，O3B 推论 8.1）。
- $|\mathcal P|\ge2$、$\sigma\ne\frac12$；O4 的后续子命题；Z1。

### 6.3 对 O3 状态的意见

O3 保持 `partially_proved` 是正确的；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i)（亏指数）的覆盖不变。本子命题是一个严格的否定结论：候选 (M1) 的自然来源（模图截断及其 $\eta_{\mathsf V}$ 传输、一切轨道矩非零的阶跃组合）被排除，(M2) 的 CM22-T1.6(iii) 形式在 $\mathcal P=\{2\}$ 不可能成立。经文字处置后可按 Library 惯例记为本地 reviewed 的子成果。

### 6.4 建议

1. 按 §5 作文字处置（O3SR-01–06）；处置不改数学内容，按 Library 惯例由处置人决定是否安排最终增量复核。O3SR-07 可酌情采纳。
2. 后续研究（只作建议）：
   - $\theta_{\mathsf V}$ 像的判定是 (M1) 在阶跃函数层面剩下的唯一缺口。路线 audit_two 的具体化：用 Gram–Cholesky 结构（本人的独立核验显示 $T^{\mathsf T}=L^{-1}$ 可在双精度下稳定算到 $N=1600$，且 $t_{j,m}$ 在 $j\approx m/4$ 处有显著项，见 O3SR-06）分析 $[N,T^{\mathsf T}]b^\infty$。注意任何放大型检验在这里都失效：对 $g=\theta_{\mathsf V}\mathbf 1_{[-x,x]}$ 与任意 $f=E\chi\in\mathcal F_{\mathsf V}$，(6) 的边界项是 $x^2(f'(x)-2f'(2x))=x^2\chi'(x)$（因 $f(x)-f(2x)=\chi(x)$），恰为阿基米德导数泛函——这正是命题 7.1 的内容；所以判定必须来自数算子项（缺陷项 $\rho^2[N,T^{\mathsf T}]b^\infty$）在 $M^{3/4}$ 尺度上的结构，而不是新的检验函数。
   - $|\mathcal P|\ge2$：近处拷贝的分离可考虑 $\mathcal P$-单位相邻间隙的下界（Baker 型，CLASSIC-BakerLinearForms 已入单），Fourier 侧波包的避让则需在每个 $K$ 处重新选 $\theta_*$ 并控制其离开 $\Theta_{\rm bad}$ 的距离（定理 A(ii) 的数值说明 $\nu_0$ 小时起始很慢）。
   - 推论 D(d) 指出：任何满足 (M1) 的向量都会给出两链极限圆（无须 $(\mathrm S)$）。若后续找到别的 (M1) 来源，它同时推进 UNVER-C-PROLATE-REALIZATION 子问题 (i)。
