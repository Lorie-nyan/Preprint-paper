---
rev: 10
route: A
area: uv
records: [A-C3-PASSES, A-COMPRESSION-CALKIN-SCALAR, A-COMPRESSION-CESARO-STATES, A-COMPRESSION-KANTOROVICH, A-COMPRESSION-REDUCTION, UNVER-LIPSCHITZ-COMPARISON]
supersedes: []
outcome: ADVANCE
summary: C-3 通过：压缩后的算子系统不退化为标量（`A-C3-PASSES`）；E2 的第一步化为压缩换位子的有界性（`A-COMPRESSION-REDUCTION`）；Cesàro 态（`A-COMPRESSION-CESARO-STATES`，前件 `UNVER-PROLATE-UNIFORM-ASYMPTOTICS`）与 Kantorovich 型比较（`A-COMPRESSION-KANTOROVICH`，前件 `UNVER-LIPSCHITZ-COMPARISON`）。「Calkin 像是 $\mathbb C$」一条已撤回（`A-COMPRESSION-CALKIN-SCALAR`），像与 $\mathcal A$ 等距，见 `route-a/legacy/attempts/uv/compression-calkin-faithful.md`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：负谱压缩的精确酉三元组及仅需压缩半幂换位子；Liouville 变量上的 Cesaro 平均态与显式椭圆积分测度；Kantorovich 距离估计与待证 Lipschitz 比较；须由 compression-calkin-faithful 更正的原标量 Calkin 推论及来源事实 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# `E2` · C-3：**通过**——压缩后的算子系统不退化为标量；并算出它究竟是什么（$y$-测地变量上的 Cesàro 平均），以及 E2 真正需要的只是**压缩后的**换位子

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-C3-PASSES` `THM`
> - `A-COMPRESSION-CALKIN-SCALAR` `WARN`；角色由 `A-COMPRESSION-CALKIN-FAITHFUL` 接替
> - `A-COMPRESSION-CESARO-STATES` `THM-COND`；前提 `CM22-PROLATE-AMPLITUDE-LAW` `THM-COND`、`UNVER-PROLATE-UNIFORM-ASYMPTOTICS` `OPEN`
> - `A-COMPRESSION-KANTOROVICH` `THM-COND`；前提 `UNVER-LIPSCHITZ-COMPARISON` `OPEN`
> - `A-COMPRESSION-REDUCTION` `THM`
> - `UNVER-LIPSCHITZ-COMPARISON` `OPEN`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `CM22-PROLATE-AMPLITUDE-LAW` `THM-COND`；前提 `UNVER-PROLATE-UNIFORM-ASYMPTOTICS` `OPEN`（正文标作 `THM`）
> - `UNVER-LIT-UNIFORM-ASYMPTOTICS` `RETIRED` → `UNVER-PROLATE-UNIFORM-ASYMPTOTICS`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - CLAIM B、HYP 中 H4 之后一条、DEP、§3 首段与 §7.1 C-2 行中的「`A-PR-ARCHIMEDEAN` 定理 D2」「`A-PR-ARCHIMEDEAN` 命题 D1」：命题 D1（Liouville 形式）与定理 D2（$J$ 的闭式）在 `route-a/legacy/attempts/uv/multiplication-boundedness.md` §7，登记在 `CM22-PROLATE-AMPLITUDE-LAW` 名下；二者精确、初等，不依赖该记录的前提 `UNVER-PROLATE-UNIFORM-ASYMPTOTICS`。`A-PR-ARCHIMEDEAN` 是阿基米德 Jacobi 链的离散 WKB（`route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md`），与此无关；DEP 中的这一项同样应读作 `CM22-PROLATE-AMPLITUDE-LAW`。
> - §9 缺陷表第一行的「$\Leftarrow$」仍对、「$\Rightarrow$」不对，及 §2 推论 A.1 的「原版是充分不必要」：方向标反了。对整个 $\not D_w$，$[\,|W|^{1/2},a]$ 是酉模型中 $[\not D_w,\pi(a)]$ 的一个非对角块，所以「$[\not D_w,\pi(a)]$ 有界 $\Rightarrow[\,|W|^{1/2},a]$ 有界」成立；「$\Leftarrow$」还需另一个非对角块 $[\mathrm{sgn}(W)|W|^{1/2},a]$ 有界，未证。定理 A 说明的是另一件事：E2 的需求是压缩版，$[\,|W|^{1/2},a]$ 有界是它的充分条件；压缩版有界能否推出它未证，所以「不必要」只能读作「E2 不要求」。
> - GOAL 行所执行的「NEXT 第 1 条」：本文执行的是 `route-a/legacy/attempts/uv/multiplication-boundedness.md` §13 NEXT 中「跑 E2 自己的 C-3」那一项；那里排在首位的是「证明或否证 $[\,|W|^{1/2},a]$ 有界」。
> - CLAIM A 末段、§2 推论 A.1 的 ⚠️ 段与 §8 (1) 中关于 `route-a/legacy/attempts/uv/multiplication-boundedness.md` §8 N4 的说法（「本来就在测压缩版」「本文件扩到 19 个态」），及 §6.0 (i) 与表 C2 中的「13 阶」：§8 N4 的矩阵确实只取 $\mu,\nu<0$，是压缩版的截断；但本文的矩阵不是它的延伸：检验函数不同（N4 的 $a'$ 是 $[2,4]$ 上归一化的 bump $e^{-1/((x-2)(4-x))}$，本文的 $a$ 是 $s((x-2)/2)$，$s(t)=e^{-1/t}/(e^{-1/t}+e^{-1/(1-t)})$；两者 $\sup$ 差 $0.059$，最大斜率 $0.83$ 对 $1.00$；脚本 `route-a/legacy/attempts/uv/compression-triple--c3-compression.py` 注释中称其为前一次的检验函数，不对），run 2 的本征基又多出最低本征值 $\mu_1$。同一组本征值 $\mu_1,\dots,\mu_{13}$ 上，N4 的检验函数给 $2.9649$、本文的给 $3.2118$；$\mu_1,\dots,\mu_{19}$ 上为 $3.1424$ 对 $3.5099$（`route-a/legacy/attempts/uv/multiplication-boundedness--commutator-scan.out.txt`、`route-a/legacy/attempts/uv/compression-triple--c3-run2.out.txt`）。另：表 C2 与 §6.0 (i) 的 $3.2371$ 是 run 1 全部 18 个态（缺 $\mu_1$）上的范数，不是 13 阶截断（脚本以全部 $N=18$ 个态建矩阵，输出中的「13x13」标签有误）；它与 run 2 的 13 阶值 $3.2118$ 不是同一截断。两组截断范数都与对数增长分不开（`A-COMPRESSION-REDUCTION` 的 `note`）。
> - §0 CLAIM C 的「⚠️ 但它渐近地退化」一项与 §4 的 (C-3.c)：「$\mathcal S$ 在 Calkin 代数中的像是 $\mathbb C$：无穷远处只有一个点」「不要期待 E2 交付 $[\lambda,\infty)$ 的几何」：结论为假（`A-COMPRESSION-CALKIN-SCALAR` `WARN`，角色由 `A-COMPRESSION-CALKIN-FAITHFUL` 接替）。推论 B.2 只给出本征向量态 $\omega_\mu$ 的极限；由它得到的是本征基下 $P_-aP_--a(\infty)P_-$ 的矩阵元逐个趋零，而这对任何有界算子都成立，推不出紧。正确的是：$\|P_-(a-\alpha)P_-+\mathcal K\|=\sup_{[\lambda,\infty)}|a-\alpha|$，故对非常数的 $a$，$P_-aP_--a(\infty)P_-$ 不紧；$\mathcal S$ 的 Calkin 像与 $(\mathcal A,\|\cdot\|_\infty)$ 等距，闭包作为 Banach 空间是 $C([\lambda,+\infty])$；波包态收敛到任意 $x_0\in(\lambda,\infty)$ 处的赋值（`route-a/legacy/attempts/uv/compression-calkin-faithful.md` 定理 1、推论 2、命题 3）。操作后果相反：若压缩换位子有界，E2 交付的正是 $[\lambda,+\infty]$ 的拓扑。
> - §3 推论 B.2 末「$\big(P_-aP_-\big)_{\mu\mu}\to a(\infty)$……非对角元同样趋零」：这两句只说到本征向量态与固定位置的矩阵元：对任何有界算子，本征基下每一行、每一列的矩阵元都自动趋零，推不出 $P_-aP_--a(\infty)P_-$ 紧（反例与正确陈述见 `route-a/legacy/attempts/uv/compression-calkin-faithful.md` §4）。推论 B.2 不描述算子系统 $\mathcal S$；在 $\mathcal S$ 上，波包态收敛到任意 $x_0$ 处的赋值（`A-COMPRESSION-CALKIN-FAITHFUL`）。
> - §7.1 表 C-6 行的 (i)（「Calkin 像退化为一个点」）、C-3 行的附带限定与 §7.2 状态表中 C-3.c 一行：C-3.c 为假（`A-COMPRESSION-CALKIN-SCALAR` `WARN`）：Calkin 像与 $(\mathcal A,\|\cdot\|_\infty)$ 等距（`A-COMPRESSION-CALKIN-FAITHFUL` `THM`）。所以 C-6 所说的与 CM22 §6A 字面几何读法的冲突不存在：压缩后的算子系统在 Calkin 层面保留 $[\lambda,+\infty]$ 上的全部连续函数。状态表中 C-3.c 一行不是定理。
> - §8 (2)「但即使做成，E2 交付的不是半线的几何」、(3) 末「（虽然是退化到一点的）」与 (4) 的反目标：(2) 为假：$\mathcal S\cap\mathcal K=\{0\}$，$\mathcal S/(\mathcal S\cap\mathcal K)\cong\mathbb C$ 不成立，Calkin 像与 $\mathcal A$ 等距（`A-COMPRESSION-CALKIN-FAITHFUL`）；若压缩换位子有界，E2 交付的是 $[\lambda,+\infty]$ 的拓扑。「只以 $1/\log$ 的速度保留」「足够大的 $\mu$ 之间不可分辨」只对本征向量态成立，不对算子系统成立。(3) 中的度量空间不退化到一点。(4) 以 C-3.c 为前提，前提不成立。
> - §8 NEXT 中关于 `UNVER-LIPSCHITZ-COMPARISON` 的一项（「$P_-$ 的压缩会杀掉高频……所以这条很可能是假的，应先找反例」）：理由不成立：$\mathcal H^{<0}$ 在每个 $x_0\in(\lambda,\infty)$ 处都含任意高频、定位于 $x_0$ 的波包（`A-COMPRESSION-CALKIN-FAITHFUL`）；「中心落在所有态都没有质量处则 $L\to0$」是只用前若干个态的截断的性质。该缺口的默认预期是成立，状态为 `UNVER-LIPSCHITZ-COMPARISON` `OPEN`；与主符号合起来，波包启发 $L(a)\ge\mathrm{Lip}_y(\tilde a)$。表 M1 末列的上升见本文件 §5 与表 M1 的更正。
> - §5 末「诚实记下两处」的 (i) 与 §6 表 M1 下的 ⚠️（「$\mathrm{Lip}/L$ 从 $0.72$ 升到 $3.88$」「这组数只支持推论 D.1 的结论，不支持它的前提」）：$0.72\to3.88$ 的上升是只用 19 个态的截断假象：截断到前 $n$ 个态只会压低 $L$，窄过渡要很多态才分辨。复算（`route-a/legacy/attempts/uv/compression-triple--m1-recheck.py`，`NUM`，截断模型 $X=10$ 与 $X=40$）：计入 $\tau\le316$ 的全部负谱态，在这些态能分辨的宽度 $w\ge0.25$ 上 $\mathrm{Lip}/L=0.71$–$0.99$；$w=0.15$ 在 $\tau\le632$ 时为 $1.00$；只用前 19 个态时同一族在 $w=0.10$ 处升到 $3.5$–$3.7$。这组数支持比较不等式本身（常数约为 $1$），不证明它。
> - 附件 `route-a/legacy/attempts/uv/compression-triple--update-index.py`：该脚本直接改写 `records/audit_thirty/records.jsonl`（绕过 `history/corpus-audit_thirty/toolchain/tools/record.py`）：整条覆盖 `A-COMPRESSION-REDUCTION`、`A-COMPRESSION-CESARO-STATES`、`A-C3-PASSES`、`A-COMPRESSION-CALKIN-SCALAR`、`A-COMPRESSION-KANTOROVICH`（连同已退役的日期字段），改写 `A-HALFPOWER-COMMUTATOR` 的状态与 concl，并向 `A-HALFPOWER-COMMUTATOR`、`CM22-GAP-TRUNC`、`CM22-PROLATE-AMPLITUDE-LAW` 的 note 追加段落。其中的文字——Calkin 像是 $\mathbb C$、定理 B 的精确等式、LCNO 端偏置、「预期判否」——是错的。不得重跑；这些记录的现行文字以 `records/audit_thirty/records.jsonl` 为准。
> - HYP 的 H2「（经 …）」与 §9 末「本文未核对任何一手文献」一句：所引的是 CM22 命题 4.3 证明末的内积句，已按出版版 PDF 第 6 页的 500 dpi 页面图像逐字核对（`CM22-P4.3` 的 `src`；`sources/audit_thirty/literature-ledger/cm22.jsonl#Q-A03`；读的是页面图像，不是纸本）。CM22 §6A 的措辞同样按出版版 PDF 核对过（`sources/audit_thirty/literature-ledger/cm22.jsonl#CM22-GAP-TRUNC`）。
> - §0 CLAIM B、HYP 的 H4 与 §3 定理 B（「$\omega_\mu(a)=\int_0^\infty\tilde a\,d\nu_\mu$」）：振幅律（H4；`CM22-PROLATE-AMPLITUDE-LAW` 的定理 D3）只在 $(1+o(1))$ 意义下给出局部平均：$\mu\to-\infty$ 时 $|\psi_\mu|^2$ 的局部平均是 $\frac{1+o(1)}{J(\mu)\Omega_\mu}$。所以定理 B 是渐近式 $\omega_\mu(a)=\int_0^\infty\tilde a\,d\nu_\mu+o(1)$，不是对每个 $\mu$ 的等式；推论 B.2 的陈述已带 $(1+o(1))$，在局部平均的这一精度下照样成立（$\mathcal I(a)=0$ 时读作 $o(1/\log|\mu|)$）。记录见 `A-COMPRESSION-CESARO-STATES` `THM-COND`。
> - §3 定理 B 下的「数值核实」、§6 表 C1 与表下关于平台的 ⚠️ 段（「$5\times10^{-3}$ 是平台，不是尾巴」「LCNO 正则奇性……贡献一个 $|\mu|$-无关的偏置」）：表 C1 的实测对角 $G_{\mu\mu}=\int_0^{Y_{\rm END}}\tilde a\,\psi_\mu^{2}dy$ 只积到 $x\le700$，而 $\psi_\mu$ 按全长（含 $x>700$ 的解析尾项）归一；检验函数在 $x>700$ 上为 $1$，所以漏掉了尾部质量 $t_\mu\approx1/(KJ(\mu)X)$（$K=2\pi\lambda$，$X=700$），LG 预言却积的是整条半线。$4.7$–$5.2\times10^{-3}$ 的平台就是 $t_\mu/P_\mu$（$4.1$–$5.1\times10^{-3}$）加上一个随 $|\mu|$ 下降的差。补上尾部质量后，run 1 的 18 个本征值上相对差从 $-1.08\times10^{-3}$（$\mu=-94.3$）降到 $-7.4\times10^{-5}$（$\mu=-1432.7$），$|\mu|$ 乘相对差在 $-0.14$ 与 $-0.10$ 之间；基态为 $-1.5\times10^{-3}$；在更大的 $|\mu|$ 上继续下降（正则解，$\mu=-2\times10^{4}$ 处 $-2.4\times10^{-6}$）。数值上看不到 $|\mu|$-无关的偏置，LCNO 端的诊断不成立：平台已由漏算的尾部质量解释。复算：`route-a/legacy/attempts/uv/compression-triple--c1-tail.py`（原样载入 run 1 的脚本，逐位复现表 C1）。
> - §7.1 表 C-2 行、§7.2 状态表中定理 B 一行的「数值另有独立核实到 $5\times10^{-3}$」与 §9 表中 `CM22-PROLATE-AMPLITUDE-LAW` 一行：「吻合到 $5\times10^{-3}$」是漏算尾部质量时的数（见本文件表 C1 的更正）；计入尾部质量后，相对差在 18 个本征值上是 $1.1\times10^{-3}$ 到 $7.4\times10^{-5}$，随 $|\mu|$ 下降。§9 所说的 LCNO 端 $|\mu|$-无关偏置不存在；`CM22-PROLATE-AMPLITUDE-LAW` 的 note 记的是计入尾部质量后的数。
> - §0 CLAIM（终稿）D 项（「由 B 与 Kantorovich–Rubinstein … 故 Connes 距离有限只差一条」）、§5 标题、§5 命题 D 与推论 D.1，§7.2 状态表中命题 D、推论 D.1 两行，及 §8 (3) 中「若 `UNVER-LIPSCHITZ-COMPARISON` 的比较能证，则 Connes 距离被一个显式的一维输运距离控制」：命题 D 对测度态 $\bar\omega_\mu(a)=\int\tilde a\,d\nu_\mu$ 是初等的输运界（一维分部积分）；用于本征向量态时经定理 B（`A-COMPRESSION-CESARO-STATES` `THM-COND`）只是渐近式。推论 D.1 的现行记录 `A-COMPRESSION-KANTOROVICH` `THM-COND`（前件 `UNVER-LIPSCHITZ-COMPARISON`）只对测度态断言；本征向量态的 Connes 距离另差定理 B 的误差对 $a$ 的一致性，未证。
> - §5 推论 D.1 的「即压缩后的算子系统给出一个非退化的度量结构，C-3 在最强的读法下也通过」：在比较 `UNVER-LIPSCHITZ-COMPARISON` `OPEN` 之下只得到测度态之间由输运距离给出的有限上界 $d\le C\,W_1$（`A-COMPRESSION-KANTOROVICH` `THM-COND`）；非退化（不同的态距离为正）需要下界，以压缩换位子有界（`CM22-GAP-TRUNC` `OPEN`）为前提，未证。「C-3 在最强的读法下也通过」应读作：度量读法下只有这一上界；C-3 的判定（§4）不用推论 D.1。
> - §6 表 M2 下「它成立是自动的（命题 D 是定理，本表只核实实现无误）」：表 M2 的左端是本征向量态 $\omega_\mu(a)=\langle\xi_\mu,a\xi_\mu\rangle$（`route-a/legacy/attempts/uv/compression-triple--c3-metric.py` 第 73 行，由射击本征函数装配），不是命题 D 的测度态；对本征向量态，输运界不是定理（定理 B 只是渐近式，误差对 $a$ 的一致性未证），零违反只是 19 个态上的数值观察。对测度态，输运界是 `A-COMPRESSION-KANTOROVICH` 的定理，不需要数值；以测度态复算的最大比值为 $0.0357/0.0949/0.2098$（$w=0.15/0.40/0.90$，`route-a/legacy/attempts/uv/compression-triple--m2-measure.py`）。
> - §3 推论 B.1 的「实测 $\langle y\rangle_{\nu_\mu}$」、§5 命题 D 的「实测 $W_1(\nu_\mu,\nu_1)$」与 §6 表 M0 及其读法：这些是显式测度的积分，不是测量；脚本在 $x\le700$ 处截断（一阶矩只积到截断点、$W_1$ 用截断点处重新归一的分布函数），尾质量 $1.4$–$2.5\times10^{-3}$。$(0,\infty)$ 上：$\langle y\rangle=1.2022,1.3379,1.4486,1.5296,1.5820$，$W_1(\nu_\mu,\nu_{\mu_1})=0,0.1357,0.2465,0.3274,0.3799$，重心只移 $0.380$（`route-a/legacy/attempts/uv/compression-triple--m0-exact.py`）。表 M1 第六列与表 M2 的 $W_1$ 同为截断值。定性结论（$W_1$ 严格增、重心比平台迟钝）不变。

**GOAL** `E2`（`CM22-GAP-TRUNC`）。执行 2026-09-13 定下的 NEXT 第 1 条（也是 `04-PROBLEMS` E2 卡片的第一步）：
**在存活的读法 (iii) 下跑 C-3**。判据取自 `CM22-GAP-TRUNC` 的 `concl` 原话：
> *「The cheapest falsification is check C-3: compute that compressed operator system for small $\lambda$ and see whether it **degenerates to the scalars**, in which case E2's target is empty.」*

**遵守**：`ANTI-DIRECT-RHHARD`；`RULE-STATUS-PROP`（§7 给非 `THM` 输入清单）；`SPEC-TWO`（$\lambda^2=2$ 只作簿记）；
`A-JORDAN-DECOUPLED`（**E2 与零点之间没有通路**；本文出现的 $\log|\mu|$ 一律只是谱参数，不得读成关于零点的话）。

---

## CLAIM（终稿）

- **A（约化，新）** `THM`：在读法 (iii)（$\pi(a)=a\oplus\Phi^{-1}a\Phi$，`A-MULT-NOT-SYMMETRIC` 判定的唯一存活读法）下，
  经 `CM22-DIRAC-NORMAL` 推论 C.1 的酉模型 $1\oplus\Phi$：**$\pi(a)$ 变成对角的 $a\oplus a$**，$\mathcal K^-=\mathcal H^{<0}\oplus\mathcal H^{<0}$，
  $P_{\mathcal K^-}=P_-\oplus P_-$，于是压缩后的三元组**精确地**是
  $$\big(\mathcal S,\ \mathcal H^{<0}\otimes\mathbb C^2,\ T\otimes i\sigma_2\big),\qquad \mathcal S=P_-\mathcal AP_-,\quad T=|W_-|^{1/2},$$
  且 $\big\|[\not D^-,\pi_-(a)]\big\|=\big\|[T,P_-aP_-]\big\|=\big\|P_-[\,|W|^{1/2},a]P_-\big\|$。
  ⟹ ★ **E2 需要的只是 `A-HALFPOWER-COMMUTATOR` 的压缩版本，不是整个 $[\,|W|^{1/2},a]$**——严格更弱。
  ⚠️ **归属**：「$\pi(a)$ 对角、压缩可能平凡」这一观察 09-13 已写在该记录的 `note` 里（本人所写）；本文新增的只是等式本身
  与由它判定的「该记录 `concl` 的 OBS C.0 与其 `note` 不一致」（§9 缺陷 #1）。
  而 2026-09-13 数值上测的那个矩阵（元 $(\tau_\nu-\tau_\mu)\langle\xi_\nu,a\xi_\mu\rangle$，$\mu,\nu<0$）**本来就是压缩版**，
  故那条 `NUM` 证据（截断范数稳定于 $\approx3.2$）针对的正是 E2 的真实需求。
- **B（压缩看到的是什么，新）** `THM`（经 `CM22-PROLATE-AMPLITUDE-LAW`）＋`NUM`（$5\times10^{-3}$ 核实）：向量态的值是一个**显式概率测度上的平均**
  $$\omega_\mu(a):=\langle\xi_\mu,a\xi_\mu\rangle=\int_0^\infty \tilde a(y)\,d\nu_\mu(y),\qquad
  d\nu_\mu=\frac{dy}{J(\mu)\,\Omega_\mu(y)},\quad \Omega_\mu=\sqrt{c^2\cosh^2y+|\mu|},$$
  其中 $y=\mathrm{arccosh}(x/\lambda)$ 是 Liouville（测地）变量，$\tilde a(y)=a(\lambda\cosh y)$，$J(\mu)=\int_0^\infty\Omega_\mu^{-1}dy$ 有闭式（`A-PR-ARCHIMEDEAN` 定理 D2）。
  $\nu_\mu$ 近似均匀地铺在 $y\lesssim Y_\mu:=\mathrm{arccosh}(\tau_\mu/c)=\tfrac12\log|\mu|+O(1)$ 上，其余指数衰减。
  ⟹ **压缩后的态不是取点值，是在测地变量上做 Cesàro 型平均**；「位置坐标」是 $Y_\mu\approx\tfrac12\log|\mu|$。
- **C（C-3 的判定）**：**通过——不退化为标量。** 三条，前两条无条件：
  1. $\mathcal S\ne\mathbb C P_-$：对角非常数（$0.3306\to0.4868$，19 个态），非对角最大 $0.3128$。
  2. $\ker L\ne\mathcal A$（$L(a):=\|P_-[\,|W|^{1/2},a]P_-\|$）：$L(a)=0\iff P_-aP_-$ 在 $\{\xi_\mu\}$ 中对角 $\iff[W_-,P_-aP_-]=0$，而测试函数给 $L=3.51$。
  3. ⚠️ **但它渐近地退化**：对**固定**的 $a$，$\omega_\mu(a)\to a(\infty)$，速率 $O(1/\log|\mu|)$，常数显式
     $$\omega_\mu(a)-a(\infty)=\frac{\mathcal I(a)}{\log(4\tau_\mu/c)}\big(1+o(1)\big),\qquad \mathcal I(a):=\int_0^\infty\big(\tilde a(y)-a(\infty)\big)dy<\infty .$$
     ⟹ $P_-aP_--a(\infty)P_-$ 的矩阵元逐个趋零，**$\mathcal S$ 在 Calkin 代数中的像是 $\mathbb C$：无穷远处只有一个点。**
     **E2 即使全部做成，交付的也不是 $[\lambda,\infty)$ 的几何**，而是「一个点 ＋ 一族平均态」。这一条此前没有任何记录写下。
- **D（度量，部分开放）** `NUM`＋一条待证的比较：由 B 与 Kantorovich–Rubinstein，
  $$|\omega_\mu(a)-\omega_\nu(a)|\ \le\ \mathrm{Lip}_y(\tilde a)\cdot W_1(\nu_\mu,\nu_\nu),\qquad W_1<\infty ,$$
  **数值上 361 组 $(\mu,\nu)$ 零违反**（最大比值 $0.06$–$0.21$）。故 Connes 距离有限**只差一条**：$\mathrm{Lip}_y(\tilde a)\le C\,L(a)$。
  符号层面有理由（$\partial_\eta\sqrt{\eta^2-Q}\ge1$），**本文不证**；登记 `theorem_fifty`。
  在可分辨的检验函数族上直接测：$\max_{\mu\nu}|\omega_\mu(a)-\omega_\nu(a)|/L(a)$ 在 $\mathrm{Lip}$ 变化 $13$ 倍时只在 $0.030$–$0.066$ 间——**无发散迹象**。
- **E（对 E2 的后果）**：**C-3 不关闭 E2。** 于是 E2 的唯一剩余问题回到（压缩版的）$[\,|W|^{1/2},a]$ 有界性，
  且本文把它**削弱了一档**（A）并给出了它所度量的几何（B）。方向 E **不结案**。

## HYP

- **H1** `A-MULT-NOT-SYMMETRIC` `THM`：读法 (i) 字面乘法非 $*$-表示、(ii) 对称化不保乘性，**只剩 (iii) 搬运**。
- **H2** `CM22-DIRAC-NORMAL` 推论 C.1 `THM`（经 `theorem_thirty_eight`）：$\Phi=\mathrm{sgn}(W)|W|^{-1/2}(\nabla+w)$ 酉，$\not D_w\cong\begin{pmatrix}0&\mathrm{sgn}(W)|W|^{1/2}\\|W|^{1/2}&0\end{pmatrix}$。
- **H3** `A-NEGATIVE-SUBSPACE-REDUCES` `THM`：$P_\pm$ 是 $W'^{sa}_+$ 的谱投影，**纯谱定义**（不经 Sonin 空间，故不引入 `CM22-NUM-ALLNEG` 这条 `NUM`）。
- **H4** `CM22-PROLATE-AMPLITUDE-LAW` `THM`（前提 `UNVER-LIT-UNIFORM-ASYMPTOTICS`）：$|\psi_\mu|^2$ 的局部平均是 $\tfrac{A^2}{2}\Omega_\mu^{-1}$，$\tfrac{A^2}2=1/J(\mu)$；
  `A-PR-ARCHIMEDEAN` 定理 D2 给 $J$ 的闭式。**定理 B 的解析形式承重于它**（数值另有独立核实）。
- **H5** `CM22-T1.6` `THM`：$\mathrm{Sp}\,W'^{sa}_+$ 离散且单，$\{\xi_\mu\}$ 是 $\mathcal H_+$ 的标准正交基。
- **H6** 数值：本征值由 Liouville 形式的射击＋解析尾项定出（E2 与 α 两轮的同一机器），$X=700$；前五个复现 `CM22-NUM-ZERO-NOT-EIGENVALUE`／B1.4 H8 的 $-39.383383,-94.281165,-152.570089,-214.007552,-278.402747$ **到 $1.5\times10^{-3}$**（差额随 $|\mu|$ 单调增大，见 §6.0(ii)）。⚠️ run 1 因括号网格右端为 $-42$ 而**漏掉基态**，只有 18 个态；run 2 加种子补全为 19（§6.0(i)）。**两轮同名量以 run 2 为准。**

## DEP

`CM22-GAP-TRUNC`、`A-MULT-NOT-SYMMETRIC`、`A-MULT-BOUNDED`、`A-HALFPOWER-COMMUTATOR`、`CM22-DIRAC-NORMAL`、
`A-NEGATIVE-SUBSPACE-REDUCES`、`A-SUMMABILITY-ONEPLUS`、`A-JORDAN-DECOUPLED`、`CM22-T1.6`、`CM22-WPRIME-PLUS`、
`CM22-COMMUTE`、`CM22-NUM-ZERO-NOT-EIGENVALUE`、`CM22-PROLATE-AMPLITUDE-LAW`、`A-PR-ARCHIMEDEAN`、`A-CHAIN-BOUNDARY-PHASE`。

---

## 1. C-3 在这里到底问什么

`07-UPGRADE` §（六项检验）把 C-3 写成「**是否被平凡对象满足？**」，`CM22-GAP-TRUNC` 给了 E2 的专用形式：
把乘法代数压缩到 $\mathcal K^-$，**看它是否退化为标量**；若是，E2 的目标为空。

⚠️ **先把对象钉死**（两处此前的措辞都不对）：
- **不是 Sonin 空间**：`A-NEGATIVE-SUBSPACE-REDUCES` 已判定舞台是谱子空间 $\mathcal H^{<0}$；Sonin 读法要 `CM22-NUM-ALLNEG`（`NUM`）。
- **不是字面乘法**：`A-MULT-NOT-SYMMETRIC` 判否了 CM22 §6A 的字面读法（乘法在 $\widetilde{\mathcal H}_+$ 的内积下不对称，
  且使 $\not D_w$ 斜自伴的内积唯一）。**存活的只有读法 (iii)：搬运表示 $\pi(a)=a\oplus\Phi^{-1}a\Phi$。**

## 2. 定理 A：约化——压缩后的三元组是什么 `THM`

> **定理 A.** 用酉算子 $1\oplus\Phi$ 把 $\mathcal H_+\oplus\widetilde{\mathcal H}_+$ 等同为 $\mathcal H_+\oplus\mathcal H_+$。则
> $$(1\oplus\Phi)\,\pi(a)\,(1\oplus\Phi)^{-1}=a\oplus a,\qquad
> (1\oplus\Phi)\not D_w(1\oplus\Phi)^{-1}=\begin{pmatrix}0&\mathrm{sgn}(W)|W|^{1/2}\\|W|^{1/2}&0\end{pmatrix},$$
> $\mathcal K^-=\mathcal H^{<0}\oplus\mathcal H^{<0}$，$P_{\mathcal K^-}=P_-\oplus P_-$，$\mathrm{sgn}(W)|_{\mathcal H^{<0}}=-1$。于是
> $$\pi_-(a):=P_{\mathcal K^-}\pi(a)P_{\mathcal K^-}=b\otimes1,\quad b:=P_-aP_-;\qquad
> \not D^-=T\otimes i\sigma_2,\quad T:=|W_-|^{1/2}=P_-|W|^{1/2}P_-\ge0,$$
> 故 $[\not D^-,\pi_-(a)]=[T,b]\otimes i\sigma_2$ 与
> $$\boxed{\ \big\|[\not D^-,\pi_-(a)]\big\|=\big\|[T,P_-aP_-]\big\|=\big\|P_-[\,|W|^{1/2},a]\,P_-\big\|\ }$$
> （末一步：$P_-$ 与 $|W|^{1/2}$ 交换，故 $[T,P_-aP_-]=P_-\big(|W|^{1/2}a-a|W|^{1/2}\big)P_-$）。

> ★ **推论 A.1（E2 的要求被削弱一档）** `THM`。E2 需要的是**压缩后的**换位子有界，
> 而压缩只会减小范数：$\|P_-[\,|W|^{1/2},a]P_-\|\le\|[\,|W|^{1/2},a]\|$。
> ⟹ `A-HALFPOWER-COMMUTATOR` 的目标陈述应改为压缩版；原版是充分不必要。
> ⚠️ 且 **2026-09-13 的数值本来就在测压缩版**：那里的矩阵元是 $(\tau_\nu-\tau_\mu)\langle\xi_\nu,a\xi_\mu\rangle$ 且所用的 13 个 $\mu$ 全为负，
> 即 $P_-[\,|W|^{1/2},a]P_-$ 的截断。本文件扩到 19 个态，范数 $1.67/2.43/2.91/3.21/3.40/3.51$（截断 $4/7/10/13/16/19$），
> 增量 $0.76/0.48/0.31/0.19/0.11$ 逐次约 $\times0.62$，外推 $\approx3.7$。

> **推论 A.2（$\mathbb C^2$ 是装饰）** `THM`。整个 E2 三元组等价于「半个」资料 $(\mathcal S,\mathcal H^{<0},T)$，$T\ge0$；
> 张量 $\mathbb C^2$ 与 $i\sigma_2$ 只是把自伴的 $T$ 做成斜自伴的 $\not D^-$，谱由 $\{t\}$ 变成 $\{\pm it\}$。
> ⚠️ 这解释了 `A-SUMMABILITY-ONEPLUS` 为什么只看得见计数函数：**三元组的全部度量内容都在 $(\mathcal S,T)$ 里。**

## 3. 定理 B：压缩看到的是 $y$-测地变量上的平均 `THM`＋`NUM`

Liouville 变换 $Vf(y)=\lambda^{1/2}f(\lambda\cosh y)(\sinh y)^{1/2}$ 是酉的（`A-PR-ARCHIMEDEAN` 命题 D1），把 $(\lambda,\infty)$ 变成 $(0,\infty)$，
把乘以 $a$ 变成乘以 $\tilde a(y)=a(\lambda\cosh y)$，且 $\int_\lambda^\infty a|\xi_\mu|^2dx=\int_0^\infty\tilde a|\psi_\mu|^2dy$。

> **定理 B.** 由 H4（振幅律），$|\psi_\mu|^2$ 的局部平均是 $\dfrac{1}{J(\mu)\,\Omega_\mu(y)}$，且它是 $(0,\infty)$ 上的**概率密度**。故
> $$\omega_\mu(a)=\int_0^\infty\tilde a\,d\nu_\mu,\qquad d\nu_\mu:=\frac{dy}{J(\mu)\Omega_\mu(y)},\qquad
> \Omega_\mu=\sqrt{c^2\cosh^2y+|\mu|},\quad c=2\pi\lambda^2 .$$
> **数值核实**（§6 表 C1，19 个本征值）：预测对实测的相对误差在 $4.7\times10^{-3}$–$5.2\times10^{-3}$，**且随 $\mu$ 平稳**（不是拟合，是无参数预测）。

> **推论 B.1（态的位置）** `THM`。$\nu_\mu$ 在 $y\lesssim Y_\mu:=\mathrm{arccosh}(\tau_\mu/c)$ 上近似均匀（密度 $\approx1/(J\tau_\mu)$），之后按 $e^{-y}$ 衰减；
> $Y_\mu=\log(2\tau_\mu/c)+O(\tau_\mu^{-2})=\tfrac12\log|\mu|+\log\tfrac2c+O(\cdot)$。实测 $\langle y\rangle_{\nu_\mu}$：$1.1914\to1.5624$（$\mu=-39.4\to-1432.7$）。
> ⟹ **压缩后的态是「在测地半线的前 $Y_\mu$ 段上取平均」**，而 $Y_\mu$ 只以 $\log$ 的速度增长。

> **推论 B.2（渐近退化，带常数）** `THM`。对固定的 $a\in\mathcal A$（在 $\infty$ 附近取常值 $a(\infty)$，故 $\tilde a-a(\infty)$ 紧支），
> $$\omega_\mu(a)-a(\infty)=\frac{1}{J(\mu)}\int_0^\infty\frac{\tilde a-a(\infty)}{\Omega_\mu}\,dy
> \ \xrightarrow[\ \tau_\mu\gg c\ ]{}\ \frac{\mathcal I(a)}{\log(4\tau_\mu/c)},\qquad \mathcal I(a)=\int_0^\infty(\tilde a-a(\infty))dy .$$
> ⟹ $\big(P_-aP_-\big)_{\mu\mu}\to a(\infty)$，速率 $O(1/\log|\mu|)$；非对角元同样趋零。
> ⚠️ **收敛极慢，且 $\tau_\mu\le c$ 时上式不适用**（$\lambda^2=2$ 时 $c=4\pi=12.566$，即 $|\mu|\le c^2=157.9$；实测**前三个**本征值 $\tau=6.28,\,9.71,\,12.35$ 都落在那里，$Y_\mu$ 在那里无定义）。

## 4. C-3 的判定

> **判定：通过。压缩后的算子系统不退化为标量，E2 的目标不空。** 三条：

**(C-3.a) $\mathcal S\ne\mathbb CP_-$。** 取 $a=0$（$x\le2$）、$=1$（$x\ge4$）、中间 $C^\infty$ 过渡。对角 $\omega_\mu(a)$ 从 $0.3306$ 单调升到 $0.4868$（19 个态），
非对角元最大 $0.3128$。**非常数、非对角，故不是标量。** ✅

**(C-3.b) $L$ 不恒为零。** $L(a):=\|P_-[\,|W|^{1/2},a]P_-\|$；由定理 A 与恒等式（`A-HALFPOWER-COMMUTATOR` 定理 C）
$$\big(P_-[\,|W|^{1/2},a]P_-\big)_{\nu\mu}=(\tau_\nu-\tau_\mu)\,\langle\xi_\nu,a\xi_\mu\rangle\qquad(\mu,\nu<0),$$
故 $L(a)=0\iff P_-aP_-$ 在 $\{\xi_\mu\}_{\mu<0}$ 中对角 $\iff[W_-,P_-aP_-]=0$。上述 $a$ 给 $L=3.51$（19 阶截断）。✅
⚠️ 「$\ker L\cap\mathcal A=\mathbb C$」本文**未证**，只证「$\ker L\ne\mathcal A$」——而 C-3 字面只要后者。

**(C-3.c) 但它渐近地退化，这一条必须记下。** 由推论 B.2，$\mathcal S\subseteq\mathbb CP_-+\{\text{元逐个趋零的算子}\}$，
其在 Calkin 代数中的像是 $\mathbb C$。⟹ **无穷远处只有一个点。**
★ **操作后果**：**不要期待 E2 交付 $[\lambda,\infty)$ 的几何。** 它交付的是「一个无穷远点 ＋ 一族 Cesàro 平均态，位置坐标 $Y_\mu\approx\tfrac12\log|\mu|$」。
CM22 §6A 的措辞（「$[\lambda,\infty)$ 上光滑函数的作用」）会让人以为压缩保留了那条半线上的信息；**它只以 $1/\log$ 的速度保留**。

## 5. 度量：Kantorovich 界成立，只差一条比较

> **命题 D（Kantorovich）** `THM`（由定理 B）。$|\omega_\mu(a)-\omega_\nu(a)|\le\mathrm{Lip}_y(\tilde a)\cdot W_1(\nu_\mu,\nu_\nu)$，
> 且 $W_1(\nu_\mu,\nu_\nu)=\int_0^\infty|F_\mu-F_\nu|\,dy<\infty$（$F$ 为分布函数；两测度都有有限一阶矩，密度尾 $\asymp e^{-y}$）。
> **数值**（§6 表 M2）：三个宽度上共 $3\times361$ 组配对，**零违反**，最大比值 $0.0607/0.1031/0.2125$。实测 $W_1(\nu_\mu,\nu_1)$：$0\to0.3733$。

> **推论 D.1.** 若存在 $C$ 使 $\mathrm{Lip}_y(\tilde a)\le C\,L(a)$ 对一切 $a\in\mathcal A$ 成立，则 Connes 距离
> $$d(\omega_\mu,\omega_\nu)\le C\,W_1(\nu_\mu,\nu_\nu)<\infty,$$
> 即压缩后的算子系统给出一个**非退化的度量结构**，C-3 在最强的读法下也通过。
> **该比较本文未证**（登记 `theorem_fifty`）。符号层面的理由：在 Liouville 图像中 $-W=-\partial_y^2-Q$，$T=(-\partial_y^2-Q)^{1/2}$ 的主符号是 $\sqrt{\eta^2-Q}$，
> 而 $[T,\tilde a]$ 的主符号是 $-i\,\partial_\eta\sqrt{\eta^2-Q}\cdot\tilde a'=-i\,\tfrac{\eta}{\sqrt{\eta^2-Q}}\tilde a'$，其模 $\ge|\tilde a'|$（$Q>0$）。

**可分辨族上的直接测量**（§6 表 M1）。检验函数 $a_w$：过渡中心固定在 $y_0=0.9$、宽度 $w$；$\mathrm{Lip}_y\propto1/w$。
$w$ 从 $1.30$ 到 $0.10$ 时 $\mathrm{Lip}$ 变化 $13$ 倍，而
$$\frac{\max_{\mu\nu}|\omega_\mu(a_w)-\omega_\nu(a_w)|}{L(a_w)}=0.0662,\,0.0519,\,0.0404,\,0.0337,\,0.0311,\,0.0305,\,0.0301$$
——**有界，且随 $\mathrm{Lip}$ 增大而下降。无发散迹象。**
⚠️ **诚实记下两处**：(i) $L$ 是 $19$ 阶截断，**窄过渡被截断压低**（$\mathrm{Lip}/L$ 由 $0.72$ 升到 $3.88$），故这组数据不能证 $\mathrm{Lip}\lesssim L$；
(ii) 本文**第一版**的检验族（把过渡放在 $y\in[0,Y]$、$Y$ 增到 $32$）**测量不结论**：那些 $a_Y$ 的过渡落在 $y\gtrsim2$，
而现有 19 个态的质量都在 $y\lesssim2$，于是 $L$ 由截断边缘效应主导（$L\cdot Y$ 先从 $2.56$ 涨到 $15.65$，再在 $Y=32$ 处塌为 $0$——两段都不是 $1/Y$ 律）。**该版已作废，全表与失败分析见 §6 表 C3，原始输出保留在 `route-a/legacy/attempts/uv/compression-triple--c3-run1.out.txt`。**

---

## 6. 数值

两轮，脚本与输出都在同目录：

| 轮 | 脚本 | 输出 | 用途 |
|---|---|---|---|
| run 1 | `route-a/legacy/attempts/uv/compression-triple--c3-compression.py` | `route-a/legacy/attempts/uv/compression-triple--c3-run1.out.txt` | 建机器；表 C1（定理 B 的核实）、C2（C-3.a／b）；表 C3 的检验族**作废**（见 §5 ⚠️(ii)） |
| run 2 | `route-a/legacy/attempts/uv/compression-triple--c3-metric.py` | `route-a/legacy/attempts/uv/compression-triple--c3-run2.out.txt` | 表 M0（测度）、**M1（判定性测量）**、M2（Kantorovich）、M3（截断依赖） |

**机器**（与 09-13、α 两轮同一台）：Liouville 形式 $VWV^{-1}=\partial_y^2+Q$，$Q=c^2\cosh^2y+\tfrac14\coth^2y-\tfrac12$，
自 $y_0=10^{-7}$ 起以 LCNO 主解 $\psi\sim y^{1/2}$ 射击（DOP853，`rtol`$=10^{-11}$，`atol`$=10^{-13}$），在 $x=X$ 处用解析尾项
$\Delta(\mu,X)=-K\beta+(\mu-\lambda^2K^2)\alpha/(2X)$ 定零点。**两段**：先在 $X=150$ 上取括号，再在 $X=700$ 上 `brentq` 精化——
⚠️ 单段在小 $X$ 上会坏（尾项 $|\mu|/(2KX)$ 趋 1，统计量从 $0.99$ 漂到 $0.50$），这是 09-13 已记下的陷阱。
$\lambda^2=2$（`SPEC-TWO`：只作簿记，不承载任何结构）。实测 $\max|\beta/\alpha|=1.28\times10^{-1}$——
⚠️ **这不是误差，是尾项本身的大小**：$|\mu|/(2KX)$ 在 $\mu=-1432.7$、$X=700$ 处正是 $0.115$。真正的精度见下条。

### 6.0 ⚠️ 两处必须先说的实现缺陷

**(i) run 1 漏掉了基态。** run 1 的括号网格是 `np.arange(-1500.0,-25.0,18.0)`，其**末点是 $-42$**，
而基态 $\mu_1=-39.383$ 落在 $-42$ 与 $-25$ 之间——**在网格之外**。于是 run 1 只找到 **18** 个本征值，最小的是 $-94.281$。
run 2 改为按语料 H8 的值加种子精化（$\pm1.5$ 括号），得 **19** 个。
⟹ **凡 run 1 与 run 2 的同名量有出入，一律以 run 2 为准**（典型：对角下端 $0.3479$ vs $0.3306$、$\|[T,P_-aP_-]\|$ 的 13 阶值 $3.2371$ vs $3.2118$）。
本文正文引用的对角范围 $[0.3306,0.4868]$ 与 $L=3.51$ 都取自 run 2。
★ 教训：**「网格步长够小」不蕴含「网格覆盖够宽」**；$\mathrm{arange}$ 的右端是开的，而谱的下端离 0 最近的那个态恰恰最重要（它的 $\tau<c$，是唯一不服从渐近律的区域）。

**(ii) 本征值精度只有 $10^{-3}$ 量级，且随 $|\mu|$ 变差。** run 2 对语料 H8：

| | $\mu_1$ | $\mu_2$ | $\mu_3$ | $\mu_4$ | $\mu_5$ |
|---|---|---|---|---|---|
| 本文件 | $-39.38324$ | $-94.28088$ | $-152.56956$ | $-214.00665$ | $-278.40128$ |
| H8 | $-39.383383$ | $-94.281165$ | $-152.570089$ | $-214.007552$ | $-278.402747$ |
| 差 | $1.4\times10^{-4}$ | $2.9\times10^{-4}$ | $5.3\times10^{-4}$ | $9.0\times10^{-4}$ | $1.5\times10^{-3}$ |

差额随 $|\mu|$ 单调增大，量级与尾项的下一阶 $O((|\mu|/KX)^2)$ 一致。
⟹ **不得声称本文件本征值「复现到 $10^{-4}$」**；正确的说法是「到 $1.5\times10^{-3}$，且系统性偏高」。
所有以本征值为输入的量（$\tau_\mu$、$Y_\mu$、$J(\mu)$）继承这个精度；对本文的结论无影响（判定 §4 只用符号与非零性），
但**对 §5、§6 的比值型量，第三位小数不可信**。

### 表 C1（run 1）——定理 B 的核实

检验函数 $a$：$a=0$（$x\le2$）、$a=1$（$x\ge4$）、中间 $C^\infty$ 过渡，$a\in\mathcal A$。
把实测对角 $\langle\xi_\mu,a\xi_\mu\rangle$ 与 LG 预言 $\frac1{J(\mu)}\int_0^\infty\tilde a\,\Omega_\mu^{-1}dy$ 对表（18 行，摘首末与中段）：

| $\mu$ | $\langle\xi_\mu,a\xi_\mu\rangle$ | LG 预言 | 相对误差 | $Y_\mu$ |
|---|---|---|---|---|
| $-94.281$ | $0.347938$ | $0.349764$ | $5.22\times10^{-3}$ | n/a（$\tau<c$） |
| $-152.570$ | $0.363118$ | $0.364927$ | $4.96\times10^{-3}$ | n/a（$\tau<c$） |
| $-214.007$ | $0.376564$ | $0.378397$ | $4.84\times10^{-3}$ | $0.565$ |
| $-415.468$ | $0.409526$ | $0.411473$ | $4.73\times10^{-3}$ | $1.064$ |
| $-885.516$ | $0.455423$ | $0.457659$ | $4.89\times10^{-3}$ | $1.507$ |
| $-1432.705$ | $0.486840$ | $0.489359$ | $5.15\times10^{-3}$ | $1.767$ |

- **相对误差全程 $4.73\times10^{-3}$–$5.22\times10^{-3}$，18 个本征值上无系统漂移**（先降后升，极小值在 $\mu\approx-415$）。
  这是定理 B 的独立数值核实：解析侧承重于 `CM22-PROLATE-AMPLITUDE-LAW`，数值侧是射击本征函数，两者不共享输入。
- ⚠️ **误差不随 $|\mu|$ 减小——$5\times10^{-3}$ 是平台，不是尾巴。** $\tfrac14\coth^2y$ 在 $y\to0$ 的 LCNO 正则奇性在 LG 近似里没被处理，
  它贡献一个 $|\mu|$-无关的偏置。故这组数只支持「定理 B 对到 $5\times10^{-3}$」，**不支持**任何更精细的断言。已写入 `CM22-PROLATE-AMPLITUDE-LAW` 的 `note`。
- ⚠️ **$Y_\mu=\mathrm{arccosh}(\tau_\mu/c)$ 对前三个本征值无定义**（$\tau<c=4\pi=12.566$：$\tau_1=6.28$、$\tau_2=9.71$、$\tau_3=12.35$）。
  推论 B.2 的 $1/\log(4\tau_\mu/c)$ 在那里同样不适用。**「位置坐标 $Y_\mu$」只对 $|\mu|>c^2=158$ 的态有意义**，本文件 19 个态里有 3 个不在其中。

### 表 C2（run 1）——C-3.a 与 C-3.b

| 量 | 值 |
|---|---|
| $\max$ 非对角元 $|(P_-aP_-)_{\nu\mu}|$ | $0.3128$（run 2 复现同值） |
| $\|[T,P_-aP_-]\|_2$（13 阶截断，18 态基） | $3.2371$（run 2 的 19 态基给 $3.2118$） |
| $\|P_-aP_-\|_2$（18 阶） | $1.0000$ |

$\Rightarrow$ $P_-aP_-$ 非对角 $\Rightarrow$ $[T,P_-aP_-]\ne0$ $\Rightarrow$ $L(a)\ne0$，且 $\mathcal S\ne\mathbb CP_-$。**C-3.a、C-3.b 成立。**
（$\|P_-aP_-\|_2\to1.0000$ 与 $0\le a\le1$ 一致：压缩的范数 $\le\|a\|_\infty=1$，并在截断增大时饱和。）

### 表 C3（run 1）——**作废的检验族**，保留以记失败

慢坡族 $a_Y$：过渡铺在 $y\in[0,Y]$，$\mathrm{Lip}_y\propto1/Y$。

| $Y$ | $\mathrm{Lip}_y$ | $L(a_Y)$ | $D$ | $D/L$ | $L\cdot Y$ |
|---|---|---|---|---|---|
| $1$ | $2.35294$ | $2.561282$ | $0.092270$ | $0.0360$ | $2.5613$ |
| $2$ | $1.17647$ | $1.726925$ | $0.132242$ | $0.0766$ | $3.4539$ |
| $4$ | $0.58824$ | $1.992249$ | $0.089743$ | $0.0450$ | $7.9690$ |
| $8$ | $0.29412$ | $1.956751$ | $0.016701$ | $0.0085$ | $15.6540$ |
| $16$ | $0.12241$ | $0.111977$ | $0.000420$ | $0.0037$ | $1.7916$ |
| $32$ | $0.00004$ | $0.000000$ | $0.000000$ | $0.0035$ | $0.0000$ |

⛔ **这组数不结论，原因不是噪声而是设计错误**：$a_Y$ 的过渡中心在 $y\approx Y/2$，$Y\ge4$ 时已越出全部 19 个态的质量支撑（$y\lesssim2$），
于是 $L$ 测的是**截断边缘效应**而非换位子——$L\cdot Y$ 若过渡在窗口内应近似常数，实测却先涨 $2.56\to15.65$（$Y=1\to8$）再塌到 $0$（$Y=32$ 时 $a_Y$ 在整个窗口内恒为 $0$，故 $L$ 与 $D$ 精确为零，$D/L$ 的 $0.0035$ 是 $0/0$ 的数值残渣）。
run 1 的脚本在此处还抛了一次 `invalid value encountered in divide`（光滑阶跃在 $t$ 越界时的 $0/0$），已由 `np.where` 兜住但值不可用。
★ **教训**：检验函数族必须落在**现有态能分辨的窗口**内；否则测到的是截断而不是被测量的算子。run 2 据此把过渡中心固定在 $y_0=0.9$。

### 表 M0（run 2）——$\nu_\mu$ 确实在动

| $\mu$ | $\langle y\rangle_{\nu_\mu}$ | $Y_\mu$ | $W_1(\nu_\mu,\nu_{\mu_1})$ |
|---|---|---|---|
| $-39.38$ | $1.1914$ | n/a | $0.0000$ |
| $-278.40$ | $1.3246$ | $0.789$ | $0.1338$ |
| $-640.08$ | $1.4328$ | $1.325$ | $0.2426$ |
| $-1059.88$ | $1.5115$ | $1.606$ | $0.3219$ |
| $-1432.71$ | $1.5624$ | $1.767$ | $0.3733$ |

$\Rightarrow$ 这族态**不是同一个态**：$W_1$ 严格单调增，$0\to0.3733$。
⚠️ 但 $\langle y\rangle$ 只移了 $0.371$，而 $Y_\mu$ 移了至少 $0.98$：$\nu_\mu$ 的重心比它的支撑边缘迟钝得多——
密度 $\propto\Omega_\mu^{-1}$ 在 $y\lesssim Y_\mu$ 上近乎平坦，右移的是**平台长度**而非**重心**，$\langle y\rangle\sim\tfrac12Y_\mu+O(1)$。
这正是「Cesàro 平均」的内容；**不要读成「态在向无穷远平移」**。

### 表 M1（run 2）——**判定性测量**：$D/L$ 是否有界

检验族 $a_w$：过渡中心固定在 $y_0=0.9$（**在现有 19 个态都有质量的窗口内**），宽度 $w$；$\mathrm{Lip}_y(\tilde a_w)=2/w$。
$D:=\max_{\mu\nu}|\omega_\mu(a_w)-\omega_\nu(a_w)|$，$L:=L(a_w)=\|P_-[\,|W|^{1/2},a_w]P_-\|_2$（19 阶截断）。

| $w$ | $\mathrm{Lip}_y$ | $L(a_w)$ | $D$ | $D/L$ | $D/(\mathrm{Lip}\cdot W_1^{\max})$ | $\mathrm{Lip}/L$ |
|---|---|---|---|---|---|---|
| $0.10$ | $20.0000$ | $5.15114$ | $0.15493$ | $0.0301$ | $0.02075$ | $3.8826$ |
| $0.15$ | $13.3333$ | $5.04678$ | $0.15388$ | $0.0305$ | $0.03092$ | $2.6419$ |
| $0.25$ | $8.0000$ | $4.79634$ | $0.14899$ | $0.0311$ | $0.04989$ | $1.6679$ |
| $0.40$ | $5.0000$ | $4.30673$ | $0.14520$ | $0.0337$ | $0.07780$ | $1.1610$ |
| $0.60$ | $3.3333$ | $3.60782$ | $0.14573$ | $0.0404$ | $0.11713$ | $0.9239$ |
| $0.90$ | $2.2222$ | $2.78062$ | $0.14423$ | $0.0519$ | $0.17387$ | $0.7992$ |
| $1.30$ | $1.5385$ | $2.14073$ | $0.14164$ | $0.0662$ | $0.24665$ | $0.7187$ |

**读法**：$\mathrm{Lip}$ 变化 $13$ 倍，$D$ 几乎不动（$0.1416$–$0.1549$，全程振幅 $9\%$；因为压缩只看 $\tilde a$ 在 $\nu_\mu$ 下的平均，过渡再陡也只是把同一段质量搬过去），
而 $L$ 只从 $2.14$ 涨到 $5.15$。**$D/L\in[0.0301,0.0662]$，且随 $\mathrm{Lip}$ 增大而单调下降——无发散迹象。**
⚠️ **这不证 $\mathrm{Lip}_y(\tilde a)\le C\,L(a)$**（`UNVER-LIPSCHITZ-COMPARISON` 仍开）：末列 $\mathrm{Lip}/L$ 从 $0.72$ 升到 $3.88$，即 $L$ 在窄过渡上被 19 阶截断**压低**了；
真正的 $L$（无截断）应继续涨。这组数只支持**推论 D.1 的结论**（$D$ 有界于 $L$ 的常数倍），不支持它的**前提**。
（第六列 $D/(\mathrm{Lip}\cdot W_1^{\max})$ 是 Kantorovich 界的饱和度：从 $0.021$ 升到 $0.247$，即窄过渡处该界松了一个数量级。）

### 表 M2（run 2）——Kantorovich 界

对 $w=0.15,\,0.40,\,0.90$ 各检 $19\times19=361$ 组 $(\mu,\nu)$：

| $w$ | 违反数 | $\max\ \mathrm{lhs}/\mathrm{rhs}$ |
|---|---|---|
| $0.15$ | $0/361$ | $0.0607$ |
| $0.40$ | $0/361$ | $0.1031$ |
| $0.90$ | $0/361$ | $0.2125$ |

**零违反。** 但比值最大只到 $0.21$，说明 Kantorovich 界**很松**——它成立是自动的（命题 D 是定理，本表只核实实现无误），
真正的信息在「$W_1$ 有限且可算」，不在这张表。

### 表 M3（run 2）——截断依赖，与 `CvS25-A4`

| 截断 $n$ | $\|P_-[\,|W|^{1/2},a]P_-\|_2$ | 增量 | $\|P_-aP_-\|_2$ | 对角范围 |
|---|---|---|---|---|
| $4$ | $1.6717$ | — | $0.9146$ | $[0.3306,\,0.3766]$ |
| $7$ | $2.4271$ | $0.7554$ | $0.9867$ | $[0.3306,\,0.4095]$ |
| $10$ | $2.9061$ | $0.4790$ | $0.9949$ | $[0.3306,\,0.4349]$ |
| $13$ | $3.2118$ | $0.3057$ | $0.9998$ | $[0.3306,\,0.4554]$ |
| $16$ | $3.4037$ | $0.1919$ | $1.0000$ | $[0.3306,\,0.4724]$ |
| $19$ | $3.5099$ | $0.1062$ | $1.0000$ | $[0.3306,\,0.4868]$ |

增量比 $0.634,\,0.638,\,0.628,\,0.553$（近似几何，公比 $\approx0.6$），几何外推给 $3.51+0.106\cdot\tfrac{0.6}{0.4}\approx3.67$。
⚠️ ⛔ **`CvS25-A4` 合规声明**：本表**不得**读成「$P_-[\,|W|^{1/2},a]P_-$ 有界」。
几何型增量与 $\log n$ 型增长在这段数据上**定量地等好**：$\log19/\log4=2.124$，而实测 $3.5099/1.6717=2.100$（差 $1\%$）。
两个模型对同一组六个点给出同样的拟合质量，而它们的极限一个有限、一个无穷。**本表状态 `NUM`，且不进入任何结论**——
§4 的 C-3 判定只用「$L\ne0$」，那是符号性的，与截断无关。
（对角下端恒为 $0.3306$：那是基态，截断只从上端加态；上端随截断单增，与推论 B.2 的 $\omega_\mu\to a(\infty)=1$ 一致。）


---

## 7. 六项一致性检验、状态表、RH 合规

### 7.1 六项一致性检验（`shared/conjecture-development.md`）

| 检验 | 结果 |
|---|---|
| **C-1 退化** | **不适用**。E2 是纯算子论对象（$W'^{sa}_+$ 的谱压缩），函数域侧没有对应物可退化。`07-UPGRADE` 对 `CCM24-HEUR-SONIN-H1` 一系已注明 C-1 不可跑；本文继承该判断，不假装跑过 |
| **C-2 数量** | **通过**。定理 B 的 LG 预言与实测对角在 18 个本征值上吻合到 $5\times10^{-3}$（表 C1），且用的是**独立**机器（射击本征函数）对**独立**的解析式（`CM22-PROLATE-AMPLITUDE-LAW` ＋ `A-PR-ARCHIMEDEAN` 定理 D2 的 $J$ 闭式）。此外前五个本征值复现语料 H8 到 $1.5\times10^{-3}$（⚠️ 差额随 $|\mu|$ 单调增大，见 §6.0(ii)；**不是** $10^{-4}$） |
| **C-3 非空** | **本文即是 C-3**。判定：**通过**（§4）。但附带一条此前无人写下的限定：**渐近退化**，Calkin 像 $=\mathbb C$（C-3.c） |
| **C-4 非循环** | **通过**。全部论证只用：$W'^{sa}_+$ 的自伴性与谱离散单（`CM22-T1.6`）、$\Phi$ 的酉性（`CM22-DIRAC-NORMAL`）、Liouville 变换、LG 振幅律、Kantorovich–Rubinstein 对偶。**不引用零点集，不引用 $\zeta$ 的任何解析性质，不引用 Weil 正性**。$\log|\mu|$ 只是谱参数——`A-JORDAN-DECOUPLED` 要求的隔离在此处成立 |
| **C-5 位无关** | **不适用**（单个阿基米德位；$W'^{sa}_+$ 无有限位对应物） |
| **C-6 已知不容** | **有两处，都已在正文点名**：(i) 与 CM22 §6A 的**字面几何读法**冲突（C-3.c：「$[\lambda,\infty)$ 上光滑函数的作用」在压缩后只以 $1/\log$ 的速度保留信息，Calkin 像退化为一个点）；(ii) 与 `A-HALFPOWER-COMMUTATOR` 的**目标陈述**不容——定理 A 说 E2 只需要压缩版，原记录把目标写强了。两处都不是矛盾，是**修正**，已写入索引。与 `A-MULT-NOT-SYMMETRIC`、`CM22-DIRAC-NORMAL`、`A-SUMMABILITY-ONEPLUS` 不冲突。`SPEC-TWO` 遵守。`CvS25-A4` 遵守（表 M3 明标 `NUM` 且不用于任何结论） |

### 7.2 状态表

| # | 结论 | 状态 | 依赖链上的非 `THM` 输入 |
|---|---|---|---|
| 1 | **定理 A**（约化）：读法 (iii) 下压缩三元组 $=(\mathcal S,\mathcal H^{<0}\otimes\mathbb C^2,T\otimes i\sigma_2)$，且 $\|[\not D^-,\pi_-(a)]\|=\|P_-[\,|W|^{1/2},a]P_-\|$ | `THM` | 无（经 H1、H2、H3，皆 `THM`） |
| 2 | **推论 A.1**：E2 只需压缩换位子——`A-HALFPOWER-COMMUTATOR` 的目标严格削弱一档 | `THM` | 无 |
| 3 | **定理 B**（压缩看到什么）：$\omega_\mu(a)=\int\tilde a\,d\nu_\mu$，$d\nu_\mu=dy/(J\Omega_\mu)$ | `THM` | **H4**（`CM22-PROLATE-AMPLITUDE-LAW`，其自身经 `UNVER-LIT-UNIFORM-ASYMPTOTICS`）。数值另有独立核实到 $5\times10^{-3}$，故即便 H4 失效，本条仍有 `NUM` 强度 |
| 4 | **推论 B.2**：$\omega_\mu(a)\to a(\infty)$，速率 $\mathcal I(a)/\log(4\tau_\mu/c)$ | `THM` | 同上（H4） |
| 5 | **C-3.a**（$\mathcal S\ne\mathbb CP_-$） | `THM`＋`NUM` 见证 | 结论本身无条件（只需存在一个 $a$ 使 $P_-aP_-$ 非标量，而 $\{\xi_\mu\}$ 是 ONB 且 $a$ 非常数 ⟹ 由 H5 立得）；表 C2 是**见证**不是**依据** |
| 6 | **C-3.b**（$\ker L\ne\mathcal A$）；等价刻画 $L(a)=0\iff[W_-,P_-aP_-]=0$ | `THM` | 无（经 `A-HALFPOWER-COMMUTATOR` 定理 C 的恒等式，`THM`） |
| 7 | **C-3.c**（渐近退化，Calkin 像 $=\mathbb C$） | `THM` | H4（经第 4 条） |
| 8 | **命题 D**（Kantorovich 界）＋ $W_1<\infty$ | `THM` | H4（$\nu_\mu$ 的形式）；对偶本身无条件 |
| 9 | **推论 D.1**（Connes 距离有限） | **条件性** | **待证的比较 $\mathrm{Lip}_y(\tilde a)\le C\,L(a)$，登记 `theorem_fifty`**。⚠️ 表 M1 支持结论不支持前提 |
| 10 | $\|P_-[\,|W|^{1/2},a]P_-\|$ 有界 | **`NUM`** | 表 M3；**与 $\log$ 增长不可区分**，不得升格 |
| 11 | $\ker L\cap\mathcal A=\mathbb C$（比 C-3.b 强） | **未判定** | 本文不主张 |

### 7.3 关于 RH 的声明（`RULE-STATUS-PROP` 合规）

**本文不产生任何关于 RH 的结论，也不缩短任何一条通往 RH 的链。**
理由三条，缺一不可：
1. E2 的目标（`CM22-GAP-TRUNC`）只是把 $2\not D$ 做成谱三元组。语料中**没有任何一条记录**把该三元组的逐个本征值认同为逐个零点——
   只有 `CM22-T5.1` `THM` 的**计数函数前两项**吻合，而 `CM22-NUM-LOWLYING` `NUM` 显示低位**不**逐个吻合。
2. `A-JORDAN-DECOUPLED` `THM`：E2 与零点之间**没有通路**。本文全程遵守，$\log|\mu|$ 一律只是谱参数。
3. 本文自身的依赖链上有非 `THM` 输入（第 3、4、7、8 条经 H4；第 9 条条件性；第 10 条 `NUM`）。
**上述清单非空，故本文不是 RH 的证明，也不是任何条件性证明的一环。**

---

## 8. 对 E2 的后果

**C-3 不关闭 E2。** 但它改变了 E2 剩下要做的事，以及它做成之后能交付什么：

**(1) 剩余问题只有一条，且比原来弱。** 由定理 A，E2 现在的唯一未决项是
$$\sup_{a\in\mathcal A,\ \|a\|_\infty\le1}\big\|P_-[\,|W|^{1/2},a]P_-\big\|<\infty\ ?$$
——**压缩版**，不是 `A-HALFPOWER-COMMUTATOR` 原来写的整个 $[\,|W|^{1/2},a]$。这是严格更弱的命题（$P_-$ 是压缩），
且 09-13 那轮数值**本来测的就是它**（矩阵元 $(\tau_\nu-\tau_\mu)\langle\xi_\nu,a\xi_\mu\rangle$ 只跑 $\mu,\nu<0$）。
该记录的 `concl` 与 `open` 已按此改写。

**(2) 但即使做成，E2 交付的不是半线的几何。** 由 C-3.c，
$$\mathcal S\subseteq\mathbb C P_-+\mathcal K_{\text{元逐个趋零}},\qquad \mathcal S/(\mathcal S\cap\mathcal K)\cong\mathbb C .$$
一个谱三元组的「无穷远处的几何」由 Calkin 像决定；这里是一个点。
★ 故：**不要把 E2 当成「把 $[\lambda,\infty)$ 装进 NCG」**。它装进去的是「一个无穷远点 ＋ 一族 Cesàro 平均态 $\{\omega_\mu\}$，
其位置坐标是 $Y_\mu=\mathrm{arccosh}(\tau_\mu/c)=\tfrac12\log|\mu|+O(1)$」。
CM22 §6A 的措辞会让人以为压缩保留了半线上的逐点信息；**它以 $1/\log$ 的速度保留**，即在任何有限精度下，
足够大的 $\mu$ 之间**不可分辨**。这一条此前语料里没有。

**(3) 一条真正的机会**：$\{\omega_\mu\}$ 带一个**显式**的 $W_1$ 几何（命题 D），而 $Y_\mu\approx\tfrac12\log|\mu|$ 说明
这族态在 $y$ 轴上是**对数分布**的。若 `UNVER-LIPSCHITZ-COMPARISON` 的比较能证，则 Connes 距离被一个显式的一维输运距离控制，
E2 就交付一个**可算的**度量空间（虽然是退化到一点的）。这是本文认为 E2 唯一还值得投入的方向。

**(4) 反目标（不要做的）**：不要试图通过换 $\mathcal A$ 的定义（例如允许 $a$ 在无穷远振荡）来绕开 C-3.c。
$a$ 若在 $x\to\infty$ 无极限，则 $\tilde a$ 在 $\nu_\mu$ 下的 Cesàro 平均一般不收敛，$\mathcal S$ 会变大——但那时
$[\not D,\pi(a)]$ 的有界性**先崩**（$\mathrm{Lip}_y(\tilde a)$ 无界）。这两件事是同一个权衡的两端，不能只取一端。

## 9. 本文查出的语料缺陷

| # | 位置 | 问题 | 处理 |
|---|---|---|---|
| 1 | `A-HALFPOWER-COMMUTATOR` | **记录自相矛盾**：`concl` 的 OBS C.0 写「$[\not D_w,\pi(a)]$ 有界 $\iff$ $[\,|W|^{1/2},a]$ 有界」（**未压缩**），而同一记录的 `note` 已写「读法 (iii) 下 $\pi(a)$ 对角，到 $\mathcal K^-$ 的压缩可能平凡」。两句不能同时对：若只看 $\mathcal K^-$，右边必须是压缩版。定理 A 判定 `note` 对、OBS C.0 的「$\iff$」写强了（「$\Leftarrow$」仍对，「$\Rightarrow$」不对）。⚠️ 两句都是 09-13 本人所写，**这是本文自己上一轮的缺陷，不是他人的** | 已改写 `concl`／`open`（目标改为压缩版），加 `note` 指向本文定理 A |
| 2 | `CM22-GAP-TRUNC` | `open` 里 C-3 仍列为未跑 | 已改：C-3 已跑，判定通过，附 C-3.c 的限定 |
| 3 | **`04-PROBLEMS.md` 的 E2 卡片** | 「第一步」自 2026-09-11 起已被改写五次，卡片仍停在旧表述 | 已更新为定理 A 之后的形式（压缩换位子有界性），并把 C-3 标为已完成 |
| 4 | **全语料** | 没有任何一条记录写下「压缩后的算子系统在 Calkin 代数中的像是 $\mathbb C$」。这是对 E2 交付物的**关键限制**，缺了它，读 CM22 §6A 的人会高估 E2 | 新增 `THM` 记录 `A-COMPRESSION-CALKIN-SCALAR` |
| 5 | `CM22-PROLATE-AMPLITUDE-LAW` | `note` 里未说明该律在 $y\to0$（LCNO 端）的偏置。表 C1 显示这是一个 $|\mu|$-无关的 $5\times10^{-3}$ 平台，不是尾巴 | 已补 `note` |

⚠️ **本文未核对任何一手文献**。CM22 §6A 的措辞按 `theorem_thirty_eight` 的现有强度引用（两源工具摘录，未人工翻阅）。

---

