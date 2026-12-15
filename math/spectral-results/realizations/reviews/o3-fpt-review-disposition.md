# O3 第五子命题复核处置：一切有限 P、σ=1/2 的半局部截断向量——不相容定理的推广（候选 (G)）

当前状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 6＋可选 1，均已文字处置）；最终独立增量复核 PASS（BLOCKER 0／MAJOR 0／MINOR 3＋可选 4＋信息 1，均已文字处置，§4）。

## 1. 复核概况

- **被审对象.** 冻结稿 `route-c/evidence/route-c-o3-fpt-audited-draft.md`（sha256 8744a7121792cb014af1a76683efdb0b2c07d181f8f1dd4557604abf7827d9c4，551 行）；处置后正文为 `route-c/proofs/route-c-o3-finite-p-truncation-obstruction.md`。
- **复核人与工作区.** 第 1 位代理在专属只读工作区 `/home/user/work/o3e-review/full-review/` 上完成完整复核，只在草稿区 `/home/user/work/o3e-review/reviewer-scratch/` 写文件。工作区内容：
  - 冻结稿；
  - Library 快照，与轮前清单 `route-c/evidence/route-c-o3-fpt-prior-artifacts.json` 的 452 条全部一致，只多出本次记录 7 个文件；
  - audit_twenty_seven 新鲜解包（内部 MANIFEST 2468 条全部一致，zip 的 2469 个成员与解包逐字节相同）与 `NCG-RH-audit_twenty_seven.zip`（sha256 8971315472dd4b73c02f67da51c0d9493d50de06e00a6c7a38c1c9f5b4bd933e）；
  - `route-c/HANDOFF.md` 的副本、git 头与状态。
- **原报告.** [完整独立对抗复核原报告](o3-fpt-adversarial-review.md)，sha256 5533868f0b8d458b1ae24e13f46a7d874a93f846156502439af5b910e5e52c58（474 行），按字节保存，未作任何改动。
- **复核人自述的操作情况（报告 §0）.** 只在草稿区写文件；作者脚本先复制到草稿区再运行；`input-corpus/` 中的脚本一律未执行。后台命令的标准输出日志由工具记录在它自己的任务目录中，不是复核人脚本写入，不涉及工作区与语料。
- **结论.** PASS；BLOCKER 0／MAJOR 0／MINOR 6（O3FR-01–O3FR-06）＋可选 1（O3FR-07）。
  - **逐步手推核过的严格结论：** 字典 (1)(2)、$\kappa_{\mathcal P}$、$\|E_{\mathcal P}^{\pm1}\|$、计数界与 $V_{\mathcal P}$ 的酉性；引理 1.1–1.3、3.1–3.3、(5)–(7)、命题 B、C、注 3.4；引理 4.3 (a)–(e)；定理 A (i)(ii)(iii)；引理 5.1–5.3；注 5.4、5.5；推论 D (a)–(f)；命题 7.1。关键环节包括：
    - 字典与 A-CHAIN-IS-CCM24-27 一致：sonin-weak-form H1 的求和集正是 $\Gamma_+\cap\mathbb Z=\mathbb N_{\mathcal P}$；(5) 对一般 $\mathcal P$ 成立只因它只用三项递推（$b_m=0$）与 $S$ 和膨胀的交换性；
    - 引理 1.3 中 CLASSIC-BakerLinearForms 的前提（非零代数数、实对数为定分支、$B\ge\max(2,\max|b_j|)$、常数只依赖 $n$ 与 $\alpha_j$）逐项满足；
    - 引理 4.3 的坏集测度只要求 $r_N<y/10$（与 $\Xi$ 无关）；远处因子 $\frac{1+\theta^2}{8(1-\epsilon)}\le\frac{1.81}4<\frac12$（$M\ge21$ 时一致成立）；全部误差界只经区间依赖 $\theta$，故沿 $N_K$ 重选 $\theta_K$ 合法；
    - 引理 5.1–5.3 与定理 A(ii)：Laurent 环中 $1-X_p$ 两两不相伴的素元、按类分解、部分矩的极小元论证、引理 5.3 的断言 1、2 与组合论证都正确；复核人构造的对抗 $\beta$（含 Liouville 型）都不能使 $H$ 余有限；(ii)(d) 恰为 (b) 的补；
    - 逻辑对照成立：定理在阿基米德情形为假（O1 定理 C），证明恰在引理 4.3 主项的因子 $N$ 处用到 $E_{\mathcal P}\ne1$；没有暗用半局部链或半局部基的渐近；凡写「与 O3S 逐字相同」处，O3S 的原论证不依赖 $\mathcal P=\{2\}$，O3S 中依赖 $\{2\}$ 的步骤都在本稿中重写。
  - **引用与承重：** 没有 `NUM`、`CONJ`、`OPEN`、`THM-COND` 记录进入严格证明；Størmer／Pólya 型 $S$-单位间隙定理、Plancherel–Rotach 渐近、Mehler 核都没有使用（91-SOURCES 中也无这些条目）；excerpts 的 27 条记录与 audit_twenty_seven 索引逐键逐值相同，91-SOURCES 五行、sonin-weak-form 第 52–124 行、04-ROUTE-C 第 384 行逐字相同；不使用 Friedrichs 延拓。
  - **证据复跑：** 作者脚本原样复跑，输出逐字节一致（97.2 秒）；§9 表、注 4.4 与观察 E 的数字全部对得上，两处陈述与脚本不符（O3FR-02）。
  - **独立核验：** 与作者脚本不共享代码的脚本：
    - Gram–Cholesky 路线（$x$ 图像格和加 Gauss–Hermite 精确求积），在 $M\le400$ 上逐位复现 [S][O][TH][N][D][P]，命题 C 的相对残差 $2.6\times10^{-11}$，命题 7.1 两式 $1.0\times10^{-15}$、$2.9\times10^{-10}$；
    - mpmath 在 $x$ 图像中直接构造引理 4.3 的检验函数（$N\le96$），核对主项、$|f'|/M$、链分量与注 5.5 一般 $x_*$ 的公式，并演示固定代数 $\theta$ 同样可行（O3FR-01）；
    - 部分矩律的多类与非平凡基点组合；
    - 引理 1.3 型间隙、常数与不等式；
    - 引理 5.3 的数值对抗：没有找到反例；两个 Liouville 型类合起来能挡住一段长的有限高度，与 (ii)(d) 的未判定说明一致。
  - **认可范围：** 复核人认可报告 §6.1 所列的已证范围，同意 O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`，其子问题 (i)（亏指数）的覆盖不变。

## 2. 逐条处置

| 编号 | 复核意见摘要 | 处置 | 正文位置 |
|---|---|---|---|
| O3FR-01 | 注 5.5 末句「必须对每个 $N$ 重选 $\theta$」言过其实：对单个跳点与只含代数比值类的组合，固定一个代数数 $\theta$ 由引理 1.3(c) 即可（复核人数值证实） | 接受。末句改为：固定的 $\theta$ 不能像 O3S 那样自动避开；本文件对每个 $N$ 在坏集外重选 $\theta$（只需计数与测度，也适用于超越比值类）；对单个跳点或只含代数比值类的组合，也可固定一个代数数 $\theta\in[\frac35,\frac9{10}]$，使对一切 $\xi\in\Xi$ 有 $\beta_\xi=\xi/(\theta x_*)\notin\Gamma_{\mathcal P}$，此时 $\vert n\xi-\theta y\vert=\theta y\vert\gamma\beta_\xi-1\vert$，由引理 1.3(c) 与直接侧代数比值类同样处理 | 注 5.5 末句 |
| O3FR-02 | (1) 注 4.4 说 $\theta$「按坏集外的最大间隙规则选取」，但所用 $N=27$–$96$ 处 $r_N>y/10$，$\mathfrak B_N$ 是整个 $[\frac35,\frac9{10}]$；(2) §9 [A] 称 $\{2,3\}$ 的三个数是「同一量」，实际脚本按 $\sqrt{n+1}$ 归一化（按 $\sqrt n$ 第一窗口为 $1.3210$） | 接受。<br>(1) 注 4.4 改为「按最大间隙规则选取」，写明规则（$\theta y$ 取 $[0.6y,0.9y]$ 被 $\mathbb N_{\mathcal P}x_*$ 点（连同两端点）分成的子区间中最长者的中点；按增量复核 O3FI-03 改正）、这些 $N$ 在引理 4.3 的渐近区之前（$\mathfrak B_N$ 覆盖整个区间）、近拷贝的最小间距（直接侧 $3\sim12$、Fourier 侧 $3\sim5$）因 Gauss 宽度为 $O(1)$ 而可忽略，并写明数值演示的是机制而非引理 4.3 的定量结论、$5.6\times10^{-12}$ 是 float64 的舍入水平；§9 [K] 的对象栏同步加注。<br>(2) §9 [A] 与 §2 Q-CONTROL 改为 $\sqrt{n+1}$，并注明输出标签仍写 `/sqrt n`、按 $\sqrt n$ 的第一窗口值 $1.3210$（复核人独立值）。脚本与输出不改（§3） | 注 4.4；§9 [A][K]；§2 Q-CONTROL |
| O3FR-03 | (1) 第 38 行换基点的因子应在 $\Gamma_{\mathcal P}$ 而非 $\mathbb N_{\mathcal P}$；(2) 注 6.1「全部部分矩为零」应为「除 $N=1$ 外」；可选：补「部分矩是 $G_C/\Pi$ 的系数，$G_C\in(\Pi)$ 当且仅当它们只在有限个 $N$ 上非零」 | 接受，含可选部分。<br>(1) 改为「$\gamma\in\Gamma_{\mathcal P}$（与上述分量最小的基点相比时 $\gamma\in\mathbb N_{\mathcal P}$）；它是 Laurent 多项式环的单位，比值 $x_{C'}/x_C$ 也只差 $\Gamma_{\mathcal P}$ 中的因子，故下列各条不变」。<br>(2) 注 6.1 改为「部分矩除 $N=1$ 外全为零（一般地，被 $\Pi$ 整除的类的部分矩只在有限个 $N$ 上非零）」，并把放大判据写成「只在大高度 $N$ 检测跳点处的导数项」。<br>(3) 引理 5.2 的例子后新增一段：$\mathfrak m_C(N)=x_C[G_C\cdot\prod_p(1-X_p)^{-1}]_{e(N)}$（形式幂级数的系数），故 $G_C\in(\Pi)$ 当且仅当 $\mathfrak m_C$ 只在有限个 $N$ 上非零；§1.3 的证明清单同步 | 定理 A(ii) 陈述；注 6.1；引理 5.2 后；§1.3 |
| O3FR-04 | 路线比较遗漏 O3S 注 6.2 与 §10 点名的「更窄的波包」路线，「适用路线不足三条」的说明不完整 | 接受。路线表新增 audit_seven（更窄的压缩波包）：以局部化代替间隙；同类拷贝的整数间隙与有理比值类的间隙 $\ge x_C/b$ 已足够；Fourier 侧不需坏集（量级估计，未证）；准确输入为压缩态在 Hermite 基下的尾界（需新证）；损失为无理代数比值类与超越比值类仍需引理 1.3(c) 或引理 5.3 型论证；未执行。路线计数改为三条（audit_one、audit_two、audit_seven），删去「不足三条」一句；选 audit_one 的理由补 audit_seven 的比较；§10 新增路线 audit_seven 条目，「本次记录选择」一条补 audit_two、audit_seven 所需的新估计 | §2 路线表与其后两段；§10 |
| O3FR-05 | 五处不精确：(1) §1.2 复用清单误列 O3S 注 3.4、漏列注 3.5、引理 4.3 证明中的尾项一致界与推论 D(d)(e)；(2) 推论 D(e)「两种交换概念的区分同 O3S 推论 D(e)」的引用对象不准；(3) Q-CONTROL「空集附近的有限集」；(4) 第 69、497 行把只对阿基米德规范下 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 成立的归结与数值推广到整个像；(5) 第 14、42 行缺「在 (ii)(b) 的范围内」 | 接受，逐项改写。<br>(1) §1.2 改列注 3.5（系数表示），补「引理 4.3 证明中的尾项一致界（只用其引理 4.1(b)、4.2(b)，与 $\theta$、$\mathcal P$ 无关）」与「推论 D(d)(e) 的论证」，「重写」一句注明尾项一致界除外；§1.4 的 O3S 行同步。<br>(2) 直接写出：这里是自伴延拓与有界算子 $P^{\rm seq}_\lambda$ 的交换（$P^{\rm seq}_\lambda T\subset TP^{\rm seq}_\lambda$），A-NO-COMMUTATION 引理 C 是核（分布）意义下的交换子；限定语「极大定义域层面」即为区分两者（O3S 推论 D(e) 用同一限定语，其含义见 O3S 完整复核 §3.12）。<br>(3) 改为「$\vert\mathcal P\vert=1$ 时证明与 O3S 的结构相同：间隙由 $p^{\mathbb Z}$ 的离散性自动成立，$\mathfrak B_N$ 至多是 $\vert\Xi\vert$ 个长 $2r_N/y$ 的区间之并（$\Xi=\{x_*\}$ 时 $N$ 大则为空集）；O3S 用的是固定的 $\theta_*$ 与 $y/2$ 的间隙」。<br>(4) 两处都限定为「对阿基米德规范下的 $\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$」。<br>(5) 两处补范围限定 | §1.2；§1.4；推论 D(e) 的证明；§2 Q-CONTROL；§0 未证断点；§10 断点；导言；定理 A(ii)(c) |
| O3FR-06 | 注 5.4 的精确项写成对一切 $n$ 求和，而引理 4.3(c) 的近似只对 $n\le N^3$ 使用；按字面 $n>N^3$ 的精确项被计了两次 | 接受。改为对 $n\le N^3$ 求和：$\frac12\lambda y(\Psi^{\rm ev}_\alpha)'(y)\sum_{n\le N^3}n^{-1}=\frac12\lambda\zeta_{\mathcal P}(1)y(\Psi^{\rm ev}_\alpha)'(y)+O(y^2N^{-3}(\log N)^{\vert\mathcal P\vert})$，并注明 $n>N^3$ 的精确项含在第三条的粗界中。结论与主项常数不变 | 注 5.4 |
| O3FR-07（可选） | (1) §9 [S]「稳定」宜作「不衰减」，[B] 的第一个数来自 $3^{12}$ 与 $2^{19}$；(2) 注 5.5 一般 $x_*$ 的数值；(3) 缩小 (ii)(d) 的另一思路：换用更多的高度族；(4) audit_six 说明中的主部式只在 $x>0$ 一侧准确 | 全部采纳。<br>(1) 两处照改。<br>(2) 注 5.5 写明一般 $x_*$ 的比值公式由完整复核以独立代码在 $x_*=0.7,0.9$ 核对（到 $10^{-6}$）。<br>(3) 注 6.2 改为「audit_two 的相位去相关，以及换用更多的高度族（一切使 $[G_C\prod_p(1-X_p)^{-1}]_{e(N)}\ne0$ 的 $N$，不限于 $p^Kc$ 一族，并在不同的 $p$ 之间切换），都可能进一步缩小这一部分；本文件不做」；§10 audit_one 的「下一步」同步。<br>(4) 改为「在 $x\approx\pm y$ 处 $x\partial_x\Psi^{\rm ev}_\alpha\approx2\pi i\theta y^2\Psi^{\rm ev}_\alpha$，故 $S\chi_N$ 的主部为 $2\pi\theta y^2\Psi^{\rm ev}_\alpha$，范数 $\asymp y^2\asymp M_N$」 | §9 [S][B]；注 5.5；注 6.2；§10；§2 audit_six 说明 |

除上表外，状态行、§10 audit_one 的「已检验到哪步」与 §11 写入复核与处置的摘要。处置不改任何定理、引理、命题、推论的结论，也不改式号 (1)–(10)。新增的数学内容有以下四处（此外，O3FR-03(1)(2)、O3FR-05(3)、O3FR-07(4) 更正了定理 A(ii) 的基点括注、注 6.1、Q-CONTROL 与 audit_six 的说明，均不改结论；其中 audit_six 说明的括注「$x\approx y$ 处……由偶性同号」与 Q-CONTROL 的括注「引理 1.3 平凡：$|\log\gamma|\ge\log p$」未在上表中逐字写出，见增量复核 O3FI-07）：
- 引理 5.2 后的部分矩刻画（形式幂级数系数；$G_C\in(\Pi)$ 当且仅当部分矩只在有限个 $N$ 上非零），证明写在正文中；
- 注 5.5 的固定代数 $\theta$ 的替代做法（由引理 1.3(c)）；
- 注 5.4 精确项的求和范围及其 $O(y^2N^{-3}(\log N)^{|\mathcal P|})$ 误差；
- 路线表的 audit_seven 行，只作路线比较，不承重，其中的量级估计标明「未证」。

已证结论无一削弱，未加入未证断言。处置以逐条精确替换实现（会话草稿区的 `apply_disposition.py` 与替换表 `disposition_pairs.txt`）：共 29 处替换，每处断言恰好出现一次，并先断言输入就是冻结稿。处置后正文相对冻结稿有 33 处改动，最小改动行数为 90（`difflib.SequenceMatcher`，`autojunk=False`）；处置后正文 sha256 8357ed515bd717ac4c62f53c6fbe29a47aeed5de1de728c67f9ef2b22335c698（577 行）。

## 3. 不改动的部分与理由

- **数学内容.** 复核人逐步核对了全部严格结论，确认成立；六条 MINOR 都是措辞、量词、引用、证据描述或簿记层面的问题。全部结论与证明保持原样，新增的数学内容只有 §2 末段所列的四处。
- **作者脚本与输出.** O3FR-02 只改正文的描述，不改脚本与输出：
  - 脚本文档串中 [K] 的「theta outside the bad set」一语，由注 4.4 与 §9 [K] 的改写取代；
  - [A] 输出标签中 $\{2,3\}$ 一行的 `/sqrt n`，由 §9 [A] 的注明取代。

  这样 §9 表的数字仍与库内输出逐字节对应，复核人的复跑结论（逐字节一致）继续有效。复核人的独立脚本与输出的 sha256 见其报告 §4.4，未存入 Library。
- **输入摘录与轮前快照.** `route-c/evidence/route-c-o3-fpt-input-excerpts.json`（sha256 1d651ecfcc0c3475cd549786ee760a4292b6987b96a89246ccee75c9fd5660a0）、prior-artifacts 与 prior-metadata 都不改。
- **复核报告中的附带观察与建议.** 以下内容复核人明言是附带观察或下一步建议，稿件不需要，因此不写入正文：
  - 引理 5.3 的证明实际给出更强的游程结构（$H$ 的密度为零）；
  - audit_two 的 Paley–Zygmund 型论证草图；
  - 压缩波包路线的细节估计（正文 audit_seven 行只写机制、输入、损失，量级估计标明未证）。

## 4. 最终独立增量复核

- **复核人与工作区.** 第 2 位代理在专属只读快照 `/home/user/work/o3e-review/incremental-review/` 上复核，只在草稿区 `/home/user/work/o3e-review/incremental-scratch/` 写文件。快照内容：
  - 处置后的 Library（正文 sha256 8357ed515bd717ac4c62f53c6fbe29a47aeed5de1de728c67f9ef2b22335c698，本处置文件 sha256 d096a2efa8b932913d756dfe0a42542c3055c3964c3d8dcac047e08b4ea6c1cd，预增量校验 PASS）；
  - audit_twenty_seven 新鲜解包与 zip；`route-c/HANDOFF.md` 的副本、git 头与状态；
  - 完整复核人草稿区的只读副本；
  - 处置所用的脚本与替换表（`apply_disposition.py`、`disposition_pairs.txt`、台账与校验脚本）。
- **原报告.** [最终独立增量复核原报告](o3-fpt-incremental-review.md)，sha256 6f69f33e023fab5c76d7ab2bd0515bfe82ad1d7d8ddc2fb8c2bef2d6c38cb4a6（370 行），按字节保存，未作任何改动。
- **复核人自述的操作情况（报告 §0）.** 只在草稿区写文件；处置脚本中会写 `/home/user/RH` 的一律未运行，替换表由其只读脚本在内存中复算；作者脚本只在复制到草稿区后运行；复跑以后台命令运行，工具在它自己的任务目录中另记了一行用时的终端日志。不涉及语料、Library 或被审文件。
- **结论.** PASS；BLOCKER 0／MAJOR 0／MINOR 3＋可选 4＋信息 1。复核人判断无需再做增量复核。
  - **范围：** 相对轮前 452 个文件只改了 `README.md`、`route-c/proofs/README.md`、`route-c/route-c-progress.json`，新增的 10 个文件都是本次记录文件；两份 README 的旧文本是新文本的精确后缀；history 由 82 条增至 83 条，前 82 条不变；其余任务、原目标与顶层键未改。
  - **差异：** 处置后正文相对冻结稿 33 处改动、最小改动行数 90，与申报一致；替换表 29 对在内存中复算得到逐字节相同的正文；每一处都对应 O3FR 处置或回填；式号、28 个显示公式与全部陈述标题不变；只有两个正确的说明性括注未逐字申报（O3FI-07）。
  - **数学：** 新增或改写的数学内容独立重推都成立：部分矩刻画、注 5.5 的固定代数 $\theta$（条件对每个 $\xi$ 都不可省）、注 5.4 的新求和范围与误差、定理 A(ii) 的基点括注、注 6.1、Q-CONTROL、audit_six 的主部、audit_seven 的表述。
  - **证据：** 作者脚本以 `python3 -I` 复跑，输出逐字节一致（95.0 秒）；独立 Lanczos 复算 [A] 得 $/\sqrt n$ 为 $1.3210$、$/\sqrt{n+1}$ 为 $1.3186$。
  - **提示词：** §5 推荐提示词中的 19 个记录 ID 与 3 个 CLASSIC 名都存在；对现状与 (b′) 背景的转述与原文一致、状态标注准确；约束段与本次记录提示词逐行相同，只改了「较弱接口」的例子。

### 4.1 增量复核意见的处置

| 编号 | 复核意见摘要 | 处置 | 位置 |
|---|---|---|---|
| O3FI-01（MINOR） | 台账 `scope`／`resolved_scope` 第 (2)(c) 项「差额由部分矩排除」缺「在 (b) 的范围内」（O3FR-05(5) 未同步）；`history[82]` 同句 | 接受。两处补范围限定；`history[82]` 按只追加的规则不改，新增的 history 条目写明这一更正 | 台账 |
| O3FI-02（MINOR） | 本文件 §5 理由与台账 `remaining_gap`、`next_task_reason` 把 O3U 引理 8.2 的推论写成只需「无穷多条非零」，漏了振幅绝对可和与「$a_m-\alpha_m$ 与全部谱线之和的差在尾部有界」（A-JACOBI-RESONANCE 的「$+O(1)$」形式，`CONJ`，未证）两个前提；来源标注不一 | 接受。三处补全前提并标注状态，来源统一为「A-CLOSURE-DEFECT（`NUM`；A-JACOBI-RESONANCE 的 note 与 ⛔ 更正转引）」；台账 `z1_followups` 中 O3U 轮写入的同类简写一条顺带补全 | 本文件 §5；台账 |
| O3FI-03（MINOR） | 注 4.4 与本文件 §2 对最大间隙规则的描述在 $N=48$ 与脚本不符（脚本把两端点也作为分点） | 接受。两处改为「$\theta y$ 取 $[0.6y,0.9y]$ 被 $\mathbb N_{\mathcal P}x_*$ 点（连同两端点）分成的子区间中最长者的中点」 | 注 4.4；本文件 §2 |
| O3FI-04（可选） | 推荐提示词要求「说明」精确共振对怎样进入有效常数，未提 O3U 推论 7.3（有限谱线时这类关系不产生额外均值） | 采纳。改为核对 O3U 推论 7.3 的结论在可数谱线下是否保持、以及它们是否进入有效常数；并补：近 1 族的频率聚集于 $0$（第一次平均在那里没有小除数，O3U §9 [D]），接近 $\pi$ 的和频关系是加法关系，不由引理 1.3 控制 | 本文件 §5 |
| O3FI-05（可选） | 台账与 README 中观察 E 与 (θ) 未注明阿基米德规范与 $\lambda=1$；`next_action` 漏「除 $O(j^{-1/2})$ 外」；`z1_followups` 一条的「同源」比推论 D(f) 说得强 | 采纳。照改（「同源」改为「可比，都涉及 $\Gamma_{\mathcal P}$ 上的乘积序；推论 D(f)，不承重」） | 台账；`README.md` |
| O3FI-06（可选） | Q-CONTROL 中「至多 $\vert\Xi\vert$ 个区间」宜补「$N$ 充分大时」；§10 audit_seven 的「不用 Baker」应限定于同类与有理比值类 | 采纳。照改 | 正文 §2 Q-CONTROL；§10 audit_seven |
| O3FI-07（可选） | 本文件 §2 末段与 §3 对数学改动的自述偏窄 | 采纳。§2 末段改为列出新增的四处，并注明 O3FR-03(1)(2)、O3FR-05(3)、O3FR-07(4) 的更正与两个未逐字申报的括注；§3 改为「全部结论与证明保持原样」 | 本文件 §2、§3 |
| O3FI-08（信息） | (1) 注 5.5「到 $10^{-6}$」的实际最大偏差为 $1.9\times10^{-6}$；(2) 固定代数 $\theta$ 的存在性未写；(3) 回填宜一并处理原目标的 `audit_files` 与正文 §10 audit_one，并在本节列明台账的回填字段；(4) 本次记录提示词「逐字相同」与停止钩子提示的拒绝无法从快照核实 | (1) 改为「到 $2\times10^{-6}$」；(2) 补一句：取次数大于 $[\mathbb Q(\xi/x_*:\xi\in\Xi):\mathbb Q]$ 的代数数 $\theta$ 即可；(3) 照办，台账回填字段列于下文；(4) 本人从本会话记录核对：用户的本次记录消息与 O3S 处置 §5 的代码块逐字相同（3583 个字符）；会话中出现的停止钩子提示都在聊天中按用户指示拒绝 | 注 5.5；正文 §10 audit_one；台账；本节 |

台账回填（会话草稿区 `update_progress.py after_incremental_review`）：
- O3 任务级 `incremental_audit_result` 换为本增量复核的结果（原为上一子命题 O3SI 的值）；
- 本子命题条目补 `incremental_audit_file` 与 `incremental_audit_result`；
- 任务 `audit_files` 与原目标 UNVER-C-PROLATE-REALIZATION 的 `audit_files` 追加增量复核报告，任务 `evidence_files` 追加最终校验；
- `local_research.incremental_review` 由「未运行」占位改为 PASS；
- `scope`、`resolved_scope`、`remaining_gap`、`next_action`、`next_task_reason`、`numerical_conjecture` 与 `z1_followups` 按 O3FI-01、O3FI-02、O3FI-05 改写；
- history 追加 1 条（第 84 条），前 83 条不变。

正文、本文件与两份 README 首段中的占位由本节与相应的状态句取代。这些修正不改任何定理、引理、命题、推论的陈述或证明的数学内容，不改式号与证据输出；按复核人的判断，无需再做增量复核。回填后以最终机械校验（`route-c/evidence/route-c-o3-fpt-final-validation.json`）核对以下各项：
- 哈希；
- 相对增量复核快照的改动只落在正文、本文件、两份 README 与台账，新增的只有增量复核报告与最终校验；
- 未完成标记清零（正文、本文件、两份 README 的新首段，以及台账的 O3 条目与 `local_research`）；
- history 前 82 条（轮前）不变，相对增量复核快照前 83 条不变、只追加 1 条；
- 其它任务、其它原目标与其它已审文件逐字节不变。

## 5. 下一项研究提示词

下一项研究由用户决定。按本次记录结果，推荐继续 O3 的候选 (b′)，即 O3U 定理 B′ 的无穷谱线版本。理由如下：
- 截断路线在 $\sigma=\frac12$ 的阶跃层面已基本走完：本次记录把定理 A 推广到一切有限 $\mathcal P$，只剩 $\theta_{\mathsf V}$ 像与 O3F 定理 A(ii)(d)；
- 子问题 (i) 对 $|\mathcal P|\ge2$ 的条件式以有限谱线输入 $(\mathrm S_{\mathcal P,\sigma})$ 为前提。A 路线对 $\{2,3\}$ 登记了近 1 族 $p^a/q^b\to1$（A-CLOSURE-DEFECT，`NUM`；A-JACOBI-RESONANCE 的 note 与 ⛔ 更正转引）。若其中有无穷多条振幅非零且振幅绝对可和，并且 $a_m-\alpha_m$ 与全部谱线之和的差在尾部有界（A-JACOBI-RESONANCE 的「$+O(1)$」形式，`CONJ`，未证），则由 O3U 引理 8.2，这一前提不成立，O3U 推论 8.1 不适用；语料没有判定是哪一种（O3U §8）；
- O3U §10 已有路线 (b′) 的草图；本次记录引理 1.3 的 Baker 型间隙正是其第二次平均在近 1 族内所需的那类分离：$\gamma,\gamma'$ 在有界范围内时，$|\Omega_\gamma-\Omega_{\gamma'}|$ 与 $|\log(\gamma/\gamma')|$ 同阶（对一般可数谱线，接近 $\pi$ 的和频关系是加法关系，不由引理 1.3 控制）。

备选：
- (θ)：$\theta_{\mathsf V}\mathbf 1_{[-\lambda,\lambda]}$ 的定义域归属；
- 缩小 O3F 定理 A(ii)(d)，或用压缩波包给出定理 A(i)(iii) 不依赖 Baker 的证明；
- (d) 临界情形；
- 实际链输入 $(\mathrm S_{\mathcal P,\sigma})$，若以结清子问题 (i) 为先。

执行提示已移交本地材料；研究问题与证明状态以本稿及所属计划为准。

## 6. 本次记录约束

- **启动.** 本次记录由用户在聊天中发送的提示词启动，即 O3 第四轮处置 §5 的候选 (G) 提示词（逐字相同）。
- **范围.** 正式基线保持 audit_twenty_seven；全部文件只写仓库根目录 Library。未改正式语料，未运行 session_open.py，未分配 rev；未提交、未推送、未创建 PR。会话中出现要求提交与推送的停止钩子提示，均按用户指示拒绝。
- **代理.** 本用户回合使用的代理每位一次任务，使用专属只读副本：
  - 第 1 位代理做完整独立对抗复核；
  - 第 2 位代理做最终独立增量复核（§4）。

  复核人只在各自的草稿区写文件。
- **状态.** 正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`；O3 记为 `partially_proved`；O4 保持 `partially_proved`；Z1 未执行。
