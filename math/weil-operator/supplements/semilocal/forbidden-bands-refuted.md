---
rev: 10
route: A
area: semilocal
records: [A-ANTICOMM-DIAGONAL, A-FORBIDDEN-BANDS, A-NO-SYMBOL-CALCULUS, A-WEAK-SONIN-FAILS, BLOCKED-A-ADELIC-HEUN, UNVER-SEMILOCAL-DEFICIENCY]
supersedes: []
outcome: REFUTED
summary: 第二候选完全解开并由强形式判否：$X_{\mathsf V}$、$Y_{\mathsf V}$ 在 $\mathsf G$-表象里是互逆虚平移，$\{X,Y\}$ 自动是 $\mathsf G$ 的乘法算子（`A-ANTICOMM-DIAGONAL`），有限位改的是 $-\mathsf G^2$ 一项而不是数算子；$\mathsf V_f\ne\emptyset$ 时有正密度的禁带，高斯波包张成的无穷维子空间上候选的形式对一切 $\lambda>0$ 严格正（`A-FORBIDDEN-BANDS`）；半局部舞台上没有符号演算（`A-NO-SYMBOL-CALCULUS`）。由禁带到弱形式失败只有数值（`A-WEAK-SONIN-FAILS`，所用算子的更正见更正登记）；亏指数未定（`UNVER-SEMILOCAL-DEFICIENCY`）。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：lambda 平移反交换子与联合正象限恒等式；有限亏指数下自伴延拓负谱空间相差有限维的条件工具；真实乘法反交换子的禁带及 Bohr 主项；被撤回的相空间符号推论与有限 Sonin 惯性测试的精确范围 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# `B2` · 弱 Sonin 形式（B1.4(ii)）对第二候选的判定：$\lambda$-平移把它变成「反交换子的符号 vs 两个截断的联合象限」

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-ANTICOMM-DIAGONAL` `THM`
> - `A-FORBIDDEN-BANDS` `THM`
> - `A-NO-SYMBOL-CALCULUS` `THM`
> - `A-WEAK-SONIN-FAILS` `NUM`
> - `BLOCKED-A-ADELIC-HEUN` `WARN`
> - `UNVER-SEMILOCAL-DEFICIENCY` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - 头部「遵守」行、CLAIM 标题与「脚本与输出」行：「M13／M14（§8.3 事前排查）」的排查在本文件 §10，§8.3 是 `route-a/legacy/attempts/semilocal/adelic-heun-candidate.md` 的节；CLAIM 标题所说的终稿判定在 §8，§7 是算子层的计算；「脚本与输出」所列的 `route-a/legacy/attempts/semilocal/forbidden-bands--weak-run.py` 是作废的符号层脚本，`route-a/legacy/attempts/semilocal/forbidden-bands--weak.out.txt` 的 [A]–[F] 段由 `route-a/legacy/attempts/semilocal/forbidden-bands--weak-op.py` 生成。
> - §1 末的数值核验、§3 定理 3(i) 的证明、§7.1 的第 2 步：§1 末为 (1.1) 所引的输出段 [F] 不含这项核验：`route-a/legacy/attempts/semilocal/adelic-heun-candidate.out.txt` 的 [F] 段是 $\gamma_k$ 的表，`route-a/legacy/attempts/semilocal/forbidden-bands--weak.out.txt` 也没有 (1.1) 的核验；(1.1) 是逐项展开的代数恒等式，证明不依赖数值。定理 3(i) 的证明所引的「(5.3)」在 `route-a/legacy/attempts/semilocal/adelic-heun-candidate.md` 中不存在，所用的关系 $u\,a(\mathsf G)=a(\mathsf G+i)u$ 在该文件定理 6 的证明里。§7.1 第 2 步所引的 §5.2 是 `route-a/legacy/attempts/semilocal/adelic-heun-candidate.md` §5.2。
> - §3 结构定理后「为什么这是个大简化」框的末句：「正确答案不是换 $\mathsf N$，而是把 $-\mathsf G^2$ 换成 $V_{\mathsf V}(\mathsf G)$」说过头：这是 Heun 读法下的结论（有限位改的是 $\mathsf G$-侧那一项，$\lambda^2$ 项是 $T_{\mathsf V}$），用这一读法造出的候选已判否（`BLOCKED-A-ADELIC-HEUN`）。它与 `A-WEILREP-ONLY-POLY-G` 的「$-\mathsf G^2$ 由表示给出、$\lambda^2X$ 没有来源」不冲突：后者只说包络代数与单个群元的像，$X_{\mathsf V}$、$Y_{\mathsf V}$ 在这个像之外（`A-ADELIC-HEUN-CANDIDATE`）。
> - 定理 4 (iv)(v) 及 (v) 的证明：(iv) 在 $\mathcal B_+$ 本身上不成立：带边附近 $\Re\,\Xi_{\mathsf V}\to0^-$，$V_{\mathsf V}=-s^2\Re\,\Xi_{\mathsf V}+O(\lvert s\rvert)$ 的主项压不住余项。改为 (iv′)：对 $0<\eta<\max(-\Re\,\Xi_{\mathsf V})$，在 $\mathcal B^\eta_+=\{s:\Re\,\Xi_{\mathsf V}(s)\le-\eta\}$ 上、$\lvert s\rvert\ge s_\eta$ 时 $V_{\mathsf V}(s)\ge\frac\eta2s^2$（证明中已用的正是这个集合）。(v) 是空洞陈述：$X_{\mathsf V}=M_{u^2}$ 的形式定义域中的向量，其 $\mathsf G$-侧轮廓能解析延拓到一条带上（带状 Paley–Wiener），不能在正测度集上为零，所以 $\mathbf 1_{\mathcal B_+}(\mathsf G)L^2$ 与该形式定义域只交于 $0$，证明所用的测试向量不存在（它们也不在 $\mathcal D$ 中）。改为 (v′)：取 $\mathsf G$-侧轮廓为高斯、中心 $s_j$ 落在 $\mathcal B^\eta_+\cap\{\lvert s\rvert\ge s_\eta\}$ 所含长度 $\ge\delta_\eta$ 的区间内、宽度远小于 $\delta_\eta$、间距迅速增大的波包 $\phi_j$。它们在 $s$ 上是整函数，因而属于 $X_{\mathsf V}$、$Y_{\mathsf V}$ 与 $V_{\mathsf V}(\mathsf G)$ 的形式定义域；对角项 $\langle\phi_j,V_{\mathsf V}(\mathsf G)\phi_j\rangle\ge c\,s_j^2$（区间外的高斯尾部至多贡献 $O(s_j^2e^{-\delta_\eta^2/(8\sigma^2)})$），非对角项按 $e^{-(s_j-s_k)^2/(4\sigma^2)}$ 衰减，Gram 矩阵对角占优，故 $V_{\mathsf V}(\mathsf G)$ 的形式在 $\mathcal P=\mathrm{span}\{\phi_j\}$（无穷维）上严格正；由 $T_{\mathsf V}\ge0$，$\mathcal W_{\lambda,\mathsf V}$ 的形式在 $\mathcal P\setminus\{0\}$ 上对一切 $\lambda>0$ 严格正。有判别力的是：这个正性只来自 $V_{\mathsf V}(\mathsf G)$，与 $\lambda$ 和 $T_{\mathsf V}$-能量无关；阿基米德端 $\langle\phi,V_\infty(\mathsf G)\phi\rangle<0$ 对一切 $\phi\ne0$。现行陈述见 `A-FORBIDDEN-BANDS`。
> - 定理 4 的数值表：表中的 $\beta_{\mathsf V}$ 不在任何输出文件里：`route-a/legacy/attempts/semilocal/forbidden-bands--weak.out.txt` [B] 印的是 $s\in[0,4000]$ 上 $\{V_{\mathsf V}>0\}$ 的密度（$0.0986$ 等）。`route-a/legacy/attempts/semilocal/forbidden-bands--alpha-criterion.py` 用两种方法（相位直方图的 FFT 卷积；环面上的 Sobol 点）复算环面上 $\{\Re\,\Xi_{\mathsf V}<0\}$ 的 Haar 测度，得 $0.09840$、$0.15492$、$0.22188$、$0.22993$、$0.36267$，表中四位数字无误；输出见 `route-a/legacy/attempts/semilocal/forbidden-bands--alpha-criterion.out.txt` [D][F]（`A-FORBIDDEN-BANDS-NUM`）。
> - 「禁带的算术来源」框中「与 $\mathsf V$ 的大小无关」与「临界指数」两句：对本候选（$X=\lvert x\rvert^2_{\mathsf V}$）两句都对：任何非空 $\mathsf V_f$ 都有禁带；绕数非零 $\iff\alpha>\tfrac14$ 也对。但绕数为零不排除禁带：$0<\alpha<\tfrac14$ 时禁带出现 $\iff\sum_{p\in\mathsf V_f}M_p(\alpha)>\tfrac\pi2$，$\alpha=\tfrac14$ 时 $\iff\lvert\mathsf V_f\rvert\ge2$；而 $\sum_pM_p(\alpha)=\infty$，所以每个 $\alpha\in(0,\tfrac14]$ 都有有限位集出现禁带（`A-FORBIDDEN-BANDS-ALPHA` `THM`，证明见 `route-a/legacy/attempts/semilocal/forbidden-band-criterion.md`；最少素数个数见 `A-FORBIDDEN-BANDS-NUM` `NUM`）。「临界情形恰是 $X=\lvert x\rvert^{1/2}$」只对单个素数成立。
> - §7.2 表后比较禁带质量与 $\beta_{\mathsf V}$ 的一段：「那些方向系统性地偏向禁带」：15 个 $(\mathsf V_f,\lambda)$ 格中 14 个的禁带质量高于 $\beta_{\mathsf V}$，例外是 $\mathsf V_f=\{2\}$、$\lambda=1.0$（$0.049$，而 $\beta=0.0984$）；表中 $\{2\}$ 一行的区间 $0.05$–$0.17$ 就含这一格。
> - §10 的 M12 与 M13／M14 两项：「M13（有限不变量不载零点）」写的是 M12 的内容；M13 是阿基米德特权，本文件的对象属于它的失效条件（每个位上各有一份 $\lvert\cdot\rvert_v$ 的 adele 算子，由乘积公式豁免，见 `A-ADELIC-HEUN-CANDIDATE`）。M14 一项的方向写反：本文件用的 Kronecker 等分布是平均型用法，正落在 M14 的失效条件内，所以 M14 不发作。
> - §12 的「改 note（4 条）」：这四处 note 的改动已写入索引：`A-ADELIC-HEUN-CANDIDATE`（分解与弱形式判否的指针）、`A-CANDIDATE-NONLOCAL`（无符号演算的指针）、`A-THETA-MULTIPLIER`（第五种用法）、`CCM24-ALG`（Heun 读法下有限位改的是 $\mathsf G$-侧那一项）。`CCM24-ALG` 一条不写「正确推广」，理由见 §3 末句的更正。
> - §13 NEXT 2：「$\alpha\le\frac14$ 时禁带消失」与「唯一一条机制上未被堵死的改造方向」不成立（见「禁带的算术来源」框的更正）：$\alpha\le\tfrac14$ 只在小位集上避开禁带（$\alpha=\tfrac14$ 要两个素数，$\alpha=0.2$ 要前 3 个，$\alpha=0.01$ 要前 5104 个），不是对一切有限位集成立的出路；这些 $\alpha$ 上弱 Sonin 形式是否失败没有算过，要照 §7 重算 $n_+$。
> - §13 NEXT 6：「只要算 $\{X,Y\}$ 的 $\mathsf G$-侧乘子的绕数」不够：绕数为零时禁带仍可出现，要看乘子辐角在环面上的值域（`A-FORBIDDEN-BANDS-ALPHA`）；由禁带到弱形式失败只有数值（`A-WEAK-SONIN-FAILS` `NUM`）。
> - §7.1 的计算方案（脚本 `route-a/legacy/attempts/semilocal/forbidden-bands--weak-op.py` 的 `blocks()`）；§7.2 的 $n_+$ 表与禁带质量；§7.3 的 Sonin 隶属核验；§7.4 的判读；§8 判定表的「弱形式 B1.4(ii)」一行与判定措辞中「它含有越来越多的方向落在 $\{\mathcal W\ge0\}$ 上」一句；§9 表中「§7 的 $n_+$ 表」「§8 的弱形式判否」两行；§12 表的 `A-WEAK-SONIN-FAILS` 一行：§7 的数字是用错误的算子算的。脚本对 $X$、$Y_{\mathsf V}$ 分别取实部；在 $P_n$ 基下 $T_{\mathsf V}=X+Y_{\mathsf V}$ 是复 Hermite 矩阵（$i+j$ 为奇数的元是纯虚数），实部等于 $\frac12(T_{\mathsf V}+FT_{\mathsf V}F)$，$\mathsf V_f$ 非空时不等于 $T_{\mathsf V}$；用直接求积算二次型，结果与完整矩阵一致，与实部矩阵不一致。§7.3 的 $P_\lambda$ 取自 $\Re X=\frac12(X+Y_\infty)$ 的谱投影，同样不对。用完整矩阵重算（`route-a/legacy/attempts/semilocal/forbidden-bands-quarter.md` §1–§2）：对照组仍恒为 $0$；非空 $\mathsf V_f$ 的 60 次运行中 41 次 $n_+\ge1$（不是 59 次）；$\lambda=1$ 时 $\{2\}$、$\{3\}$、$\{2,3\}$ 恒为 $0$；$\{2,3,5\}$ 在 $\lambda=0.7,0.5$ 上由 $4$ 增到 $12$、$14$；正方向在禁区 $\lvert x\rvert\le\lambda$ 中的相对范数平均为 $0.12$–$0.30$，高于截断 Sonin 空间的平均 $0.05$，只是近似的 Sonin 向量。所以 §8 的弱形式判否应读作「数值指向失败，但不充分」（`A-WEAK-SONIN-FAILS` `NUM` 的现状）；强形式的判否（`A-CANDIDATE-NONLOCAL` `THM`）与禁带定理（`A-FORBIDDEN-BANDS` `THM`）不受影响。脚本 `route-a/legacy/attempts/semilocal/forbidden-bands--weak-op.py` 的 [C][D][F] 与输出 `route-a/legacy/attempts/semilocal/forbidden-bands--weak.out.txt` 的相应各节作废，以 `route-a/legacy/attempts/semilocal/forbidden-bands-quarter--run.py` 代替。

**GOAL** `B2`（承 2026-09-17 的 NEXT 第 1 项；同时是 B1.4(ii) 对本候选的实例）。

**任务**：判定 $\mathcal W_{\lambda,\mathsf V}$（`A-ADELIC-HEUN-CANDIDATE`）是否通过**弱 Sonin 形式**——
档案原话（§CCM24 定理 4.6 后的「conceptual significance」一段）：
> *「\[CM22\] had already found, at the single archimedean place, that the Sonin space equals—up to a finite-dimensional discrepancy—the negative part of the prolate spectrum, which is one more constraint upon a semilocal prolate candidate.」*

即：**$\mathcal S_\lambda(X_{\mathsf V},\alpha)$ 与 $\mathcal W_{\lambda,\mathsf V}$ 的负谱子空间之差是有限维的。**

**前一轮留下的三条纪律**（`route-a/legacy/attempts/semilocal/adelic-heun-candidate.md` §7.4、NEXT）：
1. **不得照搬** `A-SEMILOCAL-HAS-BANDS`／`A-FLOQUET-NO-BLOCK`——那两条判否的是 **CCM24 候选的 Jacobi 链** $a^{\mathsf V}_n$，而本候选的谱非等差（`A-CANDIDATE-SPECTRUM` 定理 7(ii)），不是那条链。
2. **强形式已无条件判否**（`A-CANDIDATE-NONLOCAL`），故 `CM22-COMMUTE`（M3）那条机制**不可用**——阿基米德端证明弱形式的工具在这里全部失效。
3. **`S-HERMITE-DEFICIENCY` 的教训**：代数表达式不定义自伴算子。「负谱子空间」在选定自伴延拓之前**没有指称**。⚠️ 本文必须先处理这一条，否则整个问题无定义。

**遵守**：`ANTI-DIRECT-RHHARD` · `CvS25-ZETA-WARN` · `RULE-STATUS-PROP`（§9 给非 `THM` 输入清单）· M11（符号／半经典 $\ne$ 极限；截断 $\ne$ 极限）· M12（先数一数）· M13／M14（§8.3 事前排查）· `A-TAIL-FLOOR`（不用任何截断型统计量作判据）。

---

## CLAIM（写于推导之前；终稿判定见 §7）

- **CLAIM 1（$\lambda$-平移恒等式）** 目标 `THM`。置 $\tilde A:=X_{\mathsf V}-\lambda^2$、$\tilde B:=Y_{\mathsf V}-\lambda^2$。则
  $$\mathcal W_{\lambda,\mathsf V}=-2\pi^2\bigl(\tilde A\tilde B+\tilde B\tilde A\bigr)+4\pi^2\lambda^4-1
  =\pi^2\Bigl[D_{\mathsf V}^2-\bigl(T_{\mathsf V}-2\lambda^2\bigr)^2\Bigr]+4\pi^2\lambda^4-1,$$
  其中 $T_{\mathsf V}=X_{\mathsf V}+Y_{\mathsf V}$、$D_{\mathsf V}=X_{\mathsf V}-Y_{\mathsf V}$。
  **且 $\mathcal S_\lambda(X_{\mathsf V},\alpha)$ 恰是 $(\tilde A,\tilde B)$ 的联合严格正象限**：$\mathcal S_\lambda=\mathrm{ran}\,\mathbf 1_{(0,\infty)}(\tilde A)\cap\mathrm{ran}\,\mathbf 1_{(0,\infty)}(\tilde B)$。
  ⟹ **弱形式化为一个纯粹的符号问题：$\{\tilde A,\tilde B\}$ 的正性区域是否等于 $(\tilde A,\tilde B)$ 的联合正象限（差有限维）。**
- **CLAIM 2（延拓无关）** 目标 `THM`。若 $\mathcal W_{\lambda,\mathsf V}$ 的对称实现有**有限**亏指数 $(n,n)$，则任意两个自伴延拓的负谱子空间之差 $\le n$ 维。⟹ **弱形式是良定的**（「差有限维」这一提法本身把延拓自由度吸收掉了），第 3 条纪律的担忧解除。⚠️ 但**前提是亏指数有限**，这一条本文只对阿基米德端有文献依据（`CM22-L1.1`），半局部端登记为未决。
- **CLAIM 3（符号与负集）** 目标 `THM`。$\mathcal W_{\lambda,\mathsf V}$ 的主符号是 $-4\pi^2\,\tilde a\,\tilde b+4\pi^2\lambda^4-1$，其中 $\tilde a,\tilde b$ 是 $\tilde A,\tilde B$ 的符号。故
  $$\{\mathcal W<0\}=\Bigl\{\tilde a\tilde b>\lambda^4-\tfrac1{4\pi^2}\Bigr\}.$$
- **CLAIM 4（有限面积定理，★ 本文的主结果）** 目标 `THM`。负集与 Sonin 象限 $\{\tilde a>0,\tilde b>0\}$ 的**对称差有相空间有限面积**，且面积有**显式上界**，对**每一个**有限位集 $\mathsf V$ 成立。故弱形式在**符号层**成立。
- **CLAIM 5（位依赖只在 $O(1)$ 阶）** 目标 `THM`。半局部与阿基米德的负计数函数之差是
  $$\Delta N_{\mathsf V}(E)=\frac1\pi\bigl[\chi(E)-\chi(-E)\bigr]+O(1)=\text{有界}，\qquad \chi=2\arg m_{\mathsf V},$$
  而 $\arg m_{\mathsf V}(s)=-\arg\zeta_{\mathsf V_f}(\tfrac12+is)$——**与 `shared/legacy/attempts/counting-function.md` 的 $S_{\mathsf V_f}$ 是同一个量**（一致有界、均值为零）。⟹ 主项 $E\log E$ 与 $E$ 逐字不变，位依赖恰好落在「有限维差额」允许的那一阶。
- **CLAIM 6（★ 分辨力判定：这条验收测试是自动的）** 目标 `THM`。对**任何** Heun 型 $\mathcal W=\alpha_1AB+\alpha_2BA+\alpha_3A+\alpha_4B+\alpha_5$（$A,B$ 正自伴，$P_\lambda=\mathbf 1_{[0,\lambda^2]}(A)$、$\widehat P_\lambda=\mathbf 1_{[0,\lambda^2]}(B)$），符号层的弱形式成立 $\iff$
  $$\alpha_3=\alpha_4=-\lambda^2(\alpha_1+\alpha_2),\qquad \alpha_1+\alpha_2<0 .$$
  而强形式（`A-HEUN-FORM-ARCH` 推论 2.1）另需 $\alpha_1=\alpha_2$。⟹ **弱形式定 $\alpha_3,\alpha_4$；强形式再定 $\alpha_1=\alpha_2$（一个排序／次主符号条件）。**
  **后果**：对「由两个截断的生成元造出来的 Heun 候选」这一类，**B1.4(ii) 在符号层不含新信息**——它在构造时就被满足了。它唯一还在测的是**符号 → 算子**这一步，即非交换性。⚠️ **这修正了语料对 B1.4 作为「验收判据」的定位。**
- **CLAIM 7（数值）** 目标 `NUM`。在指定的截断族上计算负特征值计数函数 $N_-(E)$，与 `CM22-P3.2` 的相空间预测比较；检验主项与 $\mathsf V$ 无关、$O(1)$ 差额有界。

**反目标（本文不做）**：不证算子层的弱形式（见 §7 的判定）；不比较任何谱与 $\zeta$ 的零点；不外推 `NUM`；不碰 `UNVER-PEETRE-LOCALITY`／`UNVER-LIMIT-CIRCLE-EXTENSION`；不改 `A-CANDIDATE-NONLOCAL` 的判否（强形式仍判否）。

## HYP

- **H1**（`A-ADELIC-HEUN-CANDIDATE` `THM`）舞台、$X_{\mathsf V}=M_{u^2}$、$Y_{\mathsf V}=\Psi_{\mathsf V}Y_\infty\Psi_{\mathsf V}^*$、$\Psi_{\mathsf V}=\psi_{\mathsf V}(\mathsf G)$ 幺模、$\mathcal W_{\lambda,\mathsf V}$ 的定义、$P^{\mathsf V}_\lambda=\mathbf 1_{[0,\lambda^2]}(X_{\mathsf V})$、$\widehat P^{\mathsf V}_\lambda=\mathbf 1_{[0,\lambda^2]}(Y_{\mathsf V})$。
- **H2**（`A-HEUN-FORM-ARCH` `THM`）阿基米德的 Heun 形式与边界判据。
- **H3**（`A-CANDIDATE-SPECTRUM` `THM`）$T_{\mathsf V}=X_{\mathsf V}+Y_{\mathsf V}$ 正、预解紧、谱 $\asymp\frac{4n+1}{2\pi}$。
- **H4**（档案 (P12)）$\mathcal S_\lambda(X_{\mathsf V},\alpha)=\{\phi:\phi=0\ \text{且}\ F_{\mathsf V}\phi=0\ \text{于}\ |x|_{\mathsf V}<\lambda\}$。
- **H5**（`CM22-L1.1` `THM`）阿基米德端 $W_{\min}$ 的亏指数是 $(4,4)$（偶扇区 $(2,2)$）。**半局部端的亏指数本文未定**（登记 `theorem_sixty_two`）。
- **H6**（`CM22-P3.2` `THM`）$\sigma(E,\lambda)\approx\frac E{2\pi}\bigl[\log\frac E{2\pi}-1+\log4-2\log\lambda\bigr]+\lambda^2$，偶扇区计数 $2\sigma$、总计 $4\sigma$；$\sigma$ 是**一个 Sonin 象限的相空间面积**。
- **H7**（经典，不重证）Krein 的延拓公式（有限亏指数 ⟹ 预解式差有限秩）；min–max；Weyl 律的主项与次主项对有限秩扰动不变。
- **H8**（`CCM24-T4.6` `THM`）$\theta_{\mathsf V}$ 是 $\mathcal S_\lambda(\mathbb R,e_\infty)\to\mathcal S_\lambda(X_{\mathsf V},\alpha)$ 的拓扑同构，在舞台上是乘以 $m_{\mathsf V}(\mathsf G)$。

## DEP

| 记录 | 状态 | 用于 |
|---|---|---|
| `A-ADELIC-HEUN-CANDIDATE`、`A-HEUN-FORM-ARCH`、`A-CANDIDATE-SPECTRUM` | `THM` | H1–H3，全文 |
| `A-CANDIDATE-NONLOCAL` | `THM` | §7 的判定背景（强形式已判否），非前提 |
| `CM22-L1.1`、`CM22-P3.2`、`CCM24-T4.6`、`CCM24-P4.6` | `THM` | H5、H6、H8 |
| `CM22-C2.2`、`CM22-COMMUTE` | `THM` | §1.3 的阿基米德对照，非前提 |
| `S-HERMITE-DEFICIENCY` | `THM` | §2 的纪律 |
| `A-WEAK-SONIN-PHASE` | `THM-COND`（前提 `UNVER-LIMIT-CIRCLE-EXTENSION`） | §7.3 的对照：**另一条候选、另一条判据**，本文不使用 |
| `A-SEMILOCAL-HAS-BANDS`、`A-FLOQUET-NO-BLOCK` | `NUM` | §7.3 说明**为何不适用**，非前提 |

**非 `THM` 输入**：§1–§5 的定理只用 H1–H4、H6–H8（`THM` 或经典）。§6 是 `NUM`。§2 的 CLAIM 2 以「亏指数有限」为前提，半局部端未证（`UNVER-SEMILOCAL-DEFICIENCY`）。

**§0.5 伪归约自检**：(i) 全文不引用任何关于零点位置的知识；(ii) 目标（判定两个子空间的有限维差）不与任何已知定理等价。**两条均通过。**

**脚本与输出**：`route-a/legacy/attempts/semilocal/forbidden-bands--weak-run.py`；输出 `route-a/legacy/attempts/semilocal/forbidden-bands--weak.out.txt`。

---

## 1. 良定性（一）：$\lambda$-平移恒等式，与「Sonin $=$ 联合正象限」

**定理 1**（CLAIM 1）`THM`
置 $\tilde A:=X_{\mathsf V}-\lambda^2$、$\tilde B:=Y_{\mathsf V}-\lambda^2$，$T_{\mathsf V}=X_{\mathsf V}+Y_{\mathsf V}$、$D_{\mathsf V}=X_{\mathsf V}-Y_{\mathsf V}$。则在 $\mathcal D:=\mathrm{span}\{$舞台上的有限次多项式向量$\}$ 上恒有
$$\mathcal W_{\lambda,\mathsf V}\;=\;-2\pi^2\bigl(\tilde A\tilde B+\tilde B\tilde A\bigr)+4\pi^2\lambda^4-1\;=\;\pi^2\Bigl[D_{\mathsf V}^2-\bigl(T_{\mathsf V}-2\lambda^2\bigr)^2\Bigr]+4\pi^2\lambda^4-1 . \tag{1.1}$$
并且
$$\mathcal S_\lambda(X_{\mathsf V},\alpha)\;=\;\mathrm{ran}\,\mathbf 1_{(0,\infty)}(\tilde A)\;\cap\;\mathrm{ran}\,\mathbf 1_{(0,\infty)}(\tilde B). \tag{1.2}$$

*证明* (1.1)：直接展开，
$-2\pi^2\{X-\lambda^2,\,Y-\lambda^2\}=-2\pi^2\{X,Y\}+4\pi^2\lambda^2(X+Y)-4\pi^2\lambda^4$，
与 `A-ADELIC-HEUN-CANDIDATE` 的定义 $\mathcal W_{\lambda,\mathsf V}=-2\pi^2\{X_{\mathsf V},Y_{\mathsf V}\}+4\pi^2\lambda^2(X_{\mathsf V}+Y_{\mathsf V})-1$ 相减即得第一式；第二式用 $\{A,B\}=\frac12[(A+B)^2-(A-B)^2]$，注意 $\tilde A+\tilde B=T_{\mathsf V}-2\lambda^2$、$\tilde A-\tilde B=D_{\mathsf V}$。

(1.2)：由 H1，$P^{\mathsf V}_\lambda=\mathbf 1_{[0,\lambda^2]}(X_{\mathsf V})=\mathbf 1_{(-\infty,0]}(\tilde A)$，$\widehat P^{\mathsf V}_\lambda=\mathbf 1_{[0,\lambda^2]}(Y_{\mathsf V})=\mathbf 1_{(-\infty,0]}(\tilde B)$。由 H4，$\mathcal S_\lambda(X_{\mathsf V},\alpha)=\ker P^{\mathsf V}_\lambda\cap\ker\widehat P^{\mathsf V}_\lambda$（$\phi$ 在 $|x|_{\mathsf V}<\lambda$ 上为零 $\iff P^{\mathsf V}_\lambda\phi=0$；$F_{\mathsf V}\phi$ 在 $|x|_{\mathsf V}<\lambda$ 上为零 $\iff P_\lambda F_{\mathsf V}\phi=0\iff \widehat P^{\mathsf V}_\lambda\phi=0$，因为 $\widehat P^{\mathsf V}_\lambda=F_{\mathsf V}P_\lambda F_{\mathsf V}^{-1}$）。而 $\ker\mathbf 1_{(-\infty,0]}(\tilde A)=\mathrm{ran}\,\mathbf 1_{(0,\infty)}(\tilde A)$。$\blacksquare$

> ★ **(1.1)+(1.2) 把 B1.4(ii) 化成一句话**：*$\{\tilde A,\tilde B\}$ 的正性区域，是否等于 $(\tilde A,\tilde B)$ 的联合正象限（差有限维）？* 这是纯粹的「两个自伴算子的反交换子 vs 联合象限」问题，不含任何 $\zeta$ 的信息（§0.5 自检 (i) 由此确认）。

数值核验：(1.1) 在典范模型 $n_{\max}=90$ 上逐元核对，相对误差 $\le10^{-12}$（上一轮输出 §[F]）。

---

## 2. 良定性（二）：自伴延拓的自由度被「有限维」吸收

第 3 条纪律（`S-HERMITE-DEFICIENCY`）要求：在选定自伴延拓之前，「负谱子空间」没有指称。

**定理 2**（CLAIM 2）`THM`（以「亏指数有限」为前提）
设对称算子 $\mathcal W^{\min}_{\lambda,\mathsf V}$（$\mathcal D$ 上的闭包）有有限亏指数 $(n,n)$。则任意两个自伴延拓 $\mathcal W_1,\mathcal W_2$ 满足：对一切 $E>0$，
$$\bigl|\dim\mathbf 1_{[-E^2,0)}(\mathcal W_1)-\dim\mathbf 1_{[-E^2,0)}(\mathcal W_2)\bigr|\le 2n,\qquad
\dim\bigl(\mathrm{ran}\,\mathbf 1_{(-\infty,0)}(\mathcal W_1)\ominus\mathrm{ran}\,\mathbf 1_{(-\infty,0)}(\mathcal W_2)\bigr)\le n .$$

*证明* Krein 公式（H7）给出 $(\mathcal W_1-z)^{-1}-(\mathcal W_2-z)^{-1}$ 秩 $\le n$；对秩 $\le n$ 的预解式扰动，谱计数函数的差 $\le n$（经典的 Weyl/Birman 型不等式），谱投影之差的秩 $\le n$。$\blacksquare$

**推论 2.1**（良定性）**「相差有限维」这一提法本身把延拓自由度吸收掉了**：弱形式的真假与延拓的选取无关。第 3 条纪律的担忧因此解除。

⚠️ **前提的状态**：阿基米德端亏指数 $(4,4)$（`CM22-L1.1`，`THM`）。**半局部端未证**——本文登记为 `theorem_sixty_two`（见 §12）。以下 §7 的判定**不依赖**定理 2：那里用的是二次型在 $\mathcal S_\lambda$ 上的**惯性指数**，它对任何自伴延拓都是同一个数（$\mathcal D\subset\mathrm{Dom}$ 对一切延拓成立，二次型在 $\mathcal D$ 上的取值与延拓无关）。

---

## 3. ★ 结构定理：反交换子在 $\mathsf G$ 的表象里是**乘法算子**

这一节是本文件最重要的技术发现，它把候选完全解开。

**记号** 在典范（$V_\infty$-）模型上（`A-ADELIC-HEUN-CANDIDATE` (3.2)），$\mathsf G$ 是乘以 $s$，而
$$(X_{\mathsf V}g)(s)=\rho(s)\,g(s+2i),\qquad (Y_{\mathsf V}g)(s)=\rho(-s)\,\psi_{\mathsf V}(s)\psi_{\mathsf V}(2i-s)\,g(s-2i),\qquad \rho(s)=\frac{1-2is}{4\pi}. \tag{3.1}$$
置
$$\boxed{\ \Xi_{\mathsf V}(s):=\frac{\psi_{\mathsf V}(s+2i)}{\psi_{\mathsf V}(s)}=\prod_{p\in\mathsf V_f}\frac{\bigl(1-p^{3/2-is}\bigr)\bigl(1-p^{-1/2+is}\bigr)}{\bigl(1-p^{-5/2+is}\bigr)\bigl(1-p^{-1/2-is}\bigr)}\ } \tag{3.2}$$
（用了 $\psi_{\mathsf V}(-z)\psi_{\mathsf V}(z)=1$，恒等式意义下）。

**定理 3** `THM`
**(i)** $\psi_{\mathsf V}(s)\psi_{\mathsf V}(2i-s)=\Xi_{\mathsf V}(s-2i)=\overline{\Xi_{\mathsf V}(s)}$（$s$ 实），故 $Y_{\mathsf V}=\overline{\Xi_{\mathsf V}}(\mathsf G)\,Y_\infty$，且 $\Psi_{\mathsf V}^{*}X_{\mathsf V}\Psi_{\mathsf V}=\Xi_{\mathsf V}(\mathsf G)\,X_{\mathsf V}$。
**(ii)** $X_{\mathsf V}$ 把 $s$ 平移 $+2i$、$Y_{\mathsf V}$ 平移 $-2i$，故 $X_{\mathsf V}Y_{\mathsf V}$ 与 $Y_{\mathsf V}X_{\mathsf V}$ **都是 $s$ 的乘法算子**，并且
$$\boxed{\ -2\pi^2\{X_{\mathsf V},Y_{\mathsf V}\}-1\;=\;V_{\mathsf V}(\mathsf G),\qquad V_{\mathsf V}(s)=-\tfrac14\,\Re\!\bigl[(4s^2-3+8is)\,\Xi_{\mathsf V}(s)\bigr]-1 . \ } \tag{3.3}$$
**(iii)（★ 候选的完全分解）**
$$\boxed{\ \mathcal W_{\lambda,\mathsf V}\;=\;V_{\mathsf V}(\mathsf G)\;+\;4\pi^2\lambda^2\,T_{\mathsf V},\qquad T_{\mathsf V}=X_{\mathsf V}+Y_{\mathsf V}\ \ge 0 . \ } \tag{3.4}$$
**(iv)** $\mathsf V_f=\emptyset$ 时 $\Xi_\infty\equiv1$、$V_\infty(s)=-s^2-\tfrac14$，(3.4) 退化为 `CCM24-ALG`：
$\mathcal W_{\lambda,\infty}=-\mathsf G^2-\tfrac14+2\pi\lambda^2(4\mathsf N+1)=W_\lambda$。

*证明*
(i) $\psi(2i-s)=\psi(-(s-2i))=\psi(s-2i)^{-1}$，故 $\psi(s)\psi(2i-s)=\psi(s)/\psi(s-2i)=\Xi(s-2i)$。$s$ 实时 $\overline{\psi(s+2i)}=\psi^{*}(s-2i)=\psi(2i-s)$、$\overline{\psi(s)}=\psi(-s)=\psi(s)^{-1}$，故 $\overline{\Xi(s)}=\psi(2i-s)\psi(s)=\Xi(s-2i)$。把它代回 (3.1) 即得 $Y_{\mathsf V}=\overline{\Xi}(\mathsf G)Y_\infty$。
对 $\Psi^*X\Psi$：由上一轮定理 6 的 $u\,a(\mathsf G)=a(\mathsf G+i)u$（`A-ADELIC-HEUN-CANDIDATE` 证明中的 (5.3)），两次给出 $X\,a(\mathsf G)=a(\mathsf G+2i)X$，于是 $X\Psi=\psi(\mathsf G+2i)X$，$\Psi^*X\Psi=\dfrac{\psi(\mathsf G+2i)}{\psi(\mathsf G)}X=\Xi(\mathsf G)X$。
(ii) 由 (3.1)，
$$(X Yg)(s)=\rho(s)\rho(-s-2i)\,\Xi(s)\,g(s),\qquad (YXg)(s)=\rho(-s)\rho(s-2i)\,\Xi(s-2i)\,g(s),$$
而 $\rho(s)\rho(-s-2i)=\dfrac{(1-2is)(2is-3)}{16\pi^2}=\dfrac{4s^2-3+8is}{16\pi^2}$，$\rho(-s)\rho(s-2i)$ 是其共轭。相加并用 (i)：
$$\{X,Y\}=\frac{1}{8\pi^2}\Re\bigl[(4s^2-3+8is)\Xi(s)\bigr],$$
乘 $-2\pi^2$ 再减 $1$ 即 (3.3)。
(iii) 把 (3.3) 代入 $\mathcal W_{\lambda,\mathsf V}$ 的定义；$T_{\mathsf V}\ge0$ 因为 $X_{\mathsf V}=M_{u^2}\ge0$、$Y_{\mathsf V}=\Psi Y_\infty\Psi^*\ge0$。
(iv) $\Xi\equiv1$ 时 $V_\infty=-\frac14(4s^2-3)-1=-s^2-\frac14$；再用 $T_\infty=\frac{2N_H+1}{2\pi}$、偶扇区 $N_H=2\mathsf N$。$\blacksquare$

**数值核验**（输出 §[A]）：把 $-2\pi^2(\mathbf X\mathbf Y+\mathbf Y\mathbf X)-\mathbf I$（$n_{\max}=90$ 的大矩阵乘积，取内部 $11\times11$ 块）与 $\langle P_i,V_{\mathsf V}P_j\rangle$（直接求积）比较：相对误差 $1.2\times10^{-15}$（$\emptyset$）、$1.3\times10^{-15}$（$\{2\}$）、$2.0\times10^{-15}$（$\{2,3\}$）。**机器精度。**

> ★ **为什么这是个大简化**：`CCM24-ALG` 的形状 $-\mathsf G^2+\lambda^2\mathsf N$ 之所以成立，是因为**阿基米德端 $\{X,Y\}$ 恰好是 $\mathsf G$ 的二次多项式**。定理 3 说明这是一个**普遍现象而非巧合**：只要 $X$ 与 $Y$ 在 $\mathsf G$-表象里是互逆的虚平移，反交换子就自动落在 $W^*(\mathsf G)$ 里。半局部端唯一的改变是：那个多项式被乘上了一个**几乎周期的乘子 $\Xi_{\mathsf V}$**。
> ⟹ 「$-\mathsf G^2+\lambda^2\mathsf N$ 的半局部推广」这个问题的**正确答案不是换 $\mathsf N$，而是把 $-\mathsf G^2$ 换成 $V_{\mathsf V}(\mathsf G)$**。这一条与 `CCM24` 注 4.2 完全吻合，并且比上一轮的表述精确得多。

---

## 4. ★ 禁带定理：$V_{\mathsf V}$ 在正密度集上**变号**，而 $V_\infty$ 处处为负

**定理 4（禁带定理）** `THM`
设 $\mathsf V_f\ne\emptyset$ 有限。记 $\Xi_p$ 为 (3.2) 中对应 $p$ 的因子，视作 $\theta_p=s\log p\in\mathbb T$ 的函数。则

**(i)（绕数）** $\Xi_p:\mathbb T\to\mathbb C^\times$ 连续、不取零，绕数 $-1$。
**(ii)（辐角遍历）** $\Xi_{\mathsf V}=\prod_p\Xi_p$ 作为 $\mathbb T^{\mathsf V_f}$ 上的连续函数，其值域的辐角覆盖整个圆周；故 $\mathcal U_+:=\{\theta\in\mathbb T^{\mathsf V_f}:\Re\,\Xi_{\mathsf V}(\theta)<0\}$ 是**非空开集**，Haar 测度 $\beta_{\mathsf V}>0$。
**(iii)（密度与相对稠密）** $\{\log p\}_{p\in\mathsf V_f}$ 在 $\mathbb Q$ 上线性无关，故 $s\mapsto(\theta_p)_p$ 在 $\mathbb T^{\mathsf V_f}$ 上等分布（Kronecker–Weyl）。于是
$$\mathcal B_+:=\{s\in\mathbb R:\ \Re\,\Xi_{\mathsf V}(s)<0\}$$
的密度等于 $\beta_{\mathsf V}>0$，并且存在 $\delta>0$ 使 $\mathcal B_+$ 包含**相对稠密**的一族长度 $\ge\delta$ 的区间（它们伸向 $\pm\infty$）。
**(iv)（势的符号）** 存在 $c>0$ 与 $s_0$，使 $|s|\ge s_0$、$s\in\mathcal B_+$ 时 $V_{\mathsf V}(s)\ge c\,s^2>0$。而 $\mathsf V_f=\emptyset$ 时 $V_\infty(s)=-s^2-\frac14<0$ **处处**。
**(v)（算子推论）** 由 (3.4) 与 $T_{\mathsf V}\ge0$，
$$\mathcal W_{\lambda,\mathsf V}\ \ge\ V_{\mathsf V}(\mathsf G)\qquad(\text{二次型意义，}\mathcal D\text{ 上}),$$
于是 $\mathcal W_{\lambda,\mathsf V}$ 在**无穷维**子空间 $\mathbf 1_{\mathcal B_+\cap\{|s|\ge s_0\}}(\mathsf G)\,L^2$ 上**严格正**，**对一切 $\lambda>0$、一切自伴延拓**。

*证明*
(i) $\theta\mapsto1-p^{3/2}e^{-i\theta}$ 走的是以 $1$ 为心、半径 $p^{3/2}>1$ 的圆，绕 $0$ 一圈（顺时针），绕数 $-1$；其余三个因子的圆半径分别为 $p^{-1/2},p^{-5/2},p^{-1/2}$，都 $<1$，不绕 $0$，绕数 $0$。故 $\Xi_p$ 的绕数 $=-1$。
(ii) 固定任一 $p_0\in\mathsf V_f$，其余 $\theta_p$ 取定。由 (i)，$\theta_{p_0}\mapsto\arg\Xi_{\mathsf V}$ 的增量为 $-2\pi$，故 $\arg\Xi_{\mathsf V}$ 取遍圆周；$|\Xi_{\mathsf V}|>0$ 处处，故 $\Re\Xi_{\mathsf V}$ 取到负值。连续性给出非空开集。
(iii) 线性无关性即唯一因子分解；Kronecker–Weyl 给等分布，从而给密度。相对稠密：$\mathcal U_+$ 含一个开球，直线流以常速穿过 $\mathbb T^{\mathsf V_f}$，由等分布每隔有界长度必再次进入该球并停留 $\ge\delta$。
(iv) 由 (3.3)，$V_{\mathsf V}(s)=-s^2\Re\Xi_{\mathsf V}(s)+O(|s|)$（$O$ 中的常数只依赖 $\sup|\Xi_{\mathsf V}|<\infty$）；在闭子集 $\{\Re\Xi_{\mathsf V}\le-\eta\}$（$\eta>0$ 取使其仍有正测度）上 $V_{\mathsf V}\ge\eta s^2-C|s|$。
(v) $\phi\in\mathcal D$ 且 $\hat\phi$ 支在 $\mathcal B_+\cap\{|s|\ge s_0\}$ 时 $\langle\phi,\mathcal W\phi\rangle\ge\langle\phi,V_{\mathsf V}(\mathsf G)\phi\rangle\ge c\langle\phi,\mathsf G^2\phi\rangle>0$。$\blacksquare$

**数值**（输出 §[B]）。绕数逐 $p$ 核验为 $-1.000000$（$p=2,3,5,7$）。禁带密度 $\beta_{\mathsf V}$：

| $\mathsf V_f$ | $\emptyset$ | $\{2\}$ | $\{3\}$ | $\{5\}$ | $\{2,3\}$ | $\{2,3,5\}$ |
|---|---|---|---|---|---|---|
| $\beta_{\mathsf V}=$ 密度$\{\Re\Xi<0\}$ | $0$ | $0.0984$ | $0.1549$ | $0.2219$ | $0.2299$ | $0.3627$ |
| $\sup\lvert\Xi\rvert$ | $1$ | $3.25$ | $5.82$ | $11.97$ | $18.94$ | $226.6$ |

> ★★ **禁带的算术来源（本文件最值得记住的一句）**
> $$X_{\mathsf V}=|x|^2_{\mathsf V}\ \text{在 }\mathsf G\text{-侧就是虚平移 } s\mapsto s+2i;\quad\text{它把局部因子 } L_p\bigl(\tfrac12+is\bigr)\ \textbf{拖过自己的极点 } w=0 .$$
> 具体地，$\psi_{\mathsf V}(s+2i)$ 里出现的是 $1-p^{3/2-is}$（模 $>1$），而 $\psi_{\mathsf V}(s)$ 里只有 $1-p^{\mp1/2\mp is}$（模 $<1$）。**每过一次极点贡献一个绕数 $-1$**，于是 $\arg\Xi_{\mathsf V}$ 必然遍历圆周，$\Re\Xi_{\mathsf V}$ 必然变号，禁带必然出现。
> **这与 $\lambda$ 无关、与候选的系数无关、与 $\mathsf V$ 的大小无关**——只要 $\mathsf V_f\ne\emptyset$。
> ⟹ **临界指数**：若把 $X$ 换成 $|x|^{2\alpha}_{\mathsf V}$（虚平移 $2\alpha i$），则 $\psi(s+2\alpha i)$ 的因子是 $1-p^{-1/2+2\alpha-is}$，绕数非零 $\iff 2\alpha>\tfrac12\iff\alpha>\tfrac14$。**临界情形恰是 $X=|x|^{1/2}$**——即临界线的那个 $\tfrac12$。$\alpha=1$（本候选、以及 `CCM24-ALG`）深在绕数区内。见 §13 NEXT 第 2 项。

---

## 5. ★ 符号障碍：CLAIM 3／4／5 的框架**不适定**（撤回）

本文的 CLAIM 3/4/5 是在推导之前写下的，其框架是「算符号、比相空间面积」。**该框架在这里不成立**，理由如下。

**定理 5（符号障碍）** `THM`
$\Psi_{\mathsf V}=\psi_{\mathsf V}(\mathsf G)$ **不属于任何** $S^m_{\rho,\delta}$（$\rho>\delta$）符号类；等价地，对 $\Psi_{\mathsf V}$ 使用「乘积的主符号 $=$ 主符号之积」会导致**自相矛盾**：

- **赋值 A（幺模）**：$|\psi_{\mathsf V}|\equiv1$ 于实轴，故 $\Psi,\Psi^*$ 的主符号是 $\psi(s),\overline{\psi(s)}$，于是
  $$\sigma\bigl(\Psi^*X\Psi\bigr)=\overline{\psi(s)}\cdot e^{2t}\cdot\psi(s)=e^{2t}.$$
- **赋值 B（精确重排）**：定理 3(i) 给出**精确**等式 $\Psi^*X\Psi=\Xi_{\mathsf V}(\mathsf G)\,X$，于是
  $$\sigma\bigl(\Psi^*X\Psi\bigr)=\Xi_{\mathsf V}(s)\,e^{2t},\qquad \bigl|\Xi_{\mathsf V}(s)\bigr|=\prod_{p\in\mathsf V_f}p^{3/2}\,\frac{\bigl|1-p^{-3/2-is}\bigr|}{\bigl|1-p^{-5/2-is}\bigr|}\ \asymp\ \prod_{p\in\mathsf V_f}p^{3/2}.$$

两者相差一个模 $\asymp\prod p^{3/2}$ 的因子（$\{2,3,5\}$ 时约 $164$），**不是低阶项**。故符号演算在此不可用。$\blacksquare$

**根因** $\psi_{\mathsf V}(s)=\sum_{r}a_r\,r^{-is}$ 是绝对收敛的几乎周期级数（$r$ 取 $\mathsf V_f$-光滑的正有理数，$\sum|a_r|<\infty$），故
$$\Psi_{\mathsf V}=\sum_{r}a_r\,T_{\log r},\qquad (T_\tau g)(t)=g(t-\tau),$$
是**有限平移的绝对收敛组合**——非局部性恰好发生在 $X=e^{2t}$、$Y=\frac{\mathsf G^2}{4\pi^2}e^{-2t}$ 变化的**同一尺度**上，没有任何小参数可以分离。这是 `A-CANDIDATE-NONLOCAL`（上一轮的 `THM`）在算子层的正面。

**因此，本文撤回 CLAIM 3、CLAIM 4、CLAIM 5，判为「不适定」而非「假」。**
- 实现它们的脚本 `route-a/legacy/attempts/semilocal/forbidden-bands--weak-run.py` 已加作废头（⛔ 请勿引用）。
- 「半经典之眼」在这里会看到什么：把 $\Psi$ 当成零阶算子，得到「$Y_{\mathsf V}$ 的符号 $=\frac{s^2}{4\pi^2}e^{-2t}e^{-2\chi'(s)}$、$\chi=\arg\psi_{\mathsf V}$」，进而得到「负计数的 Weyl 主项被乘上 $\rho_{\mathsf V}=\langle e^{\chi'}\rangle>1$」。**这是错的**（$e^{-2\chi'}$ 与真值 $\overline{\Xi_{\mathsf V}}$ 在 $\theta=0$ 处相差两个数量级），但它错得很有教育意义：真正的乘子不是 $e^{-2\chi'}$（由 $|\psi|=1$ 推不出任何东西），而是**虚方向平移后的比值** $\Xi_{\mathsf V}(s)=\psi(s+2i)/\psi(s)$——而后者会变号，前者永远为正。**变号正是符号演算看不见的那一部分。**
- ⟹ 新机制 **M15**（§12 写入 `shared/mechanisms.md`）。

---

## 6. Bohr 均值：位依赖进入**主项**

**定理 6** `THM`  $\Xi_{\mathsf V}$ 的 Bohr 平均值为
$$\boxed{\ \bigl\langle\Xi_{\mathsf V}\bigr\rangle\;=\;\prod_{p\in\mathsf V_f}\frac{p^2(p+2)}{p^2+p+1}\ }\qquad\Bigl(=\tfrac{16}{7},\tfrac{45}{13},\tfrac{175}{31},\dots\ \text{对 } p=2,3,5\Bigr).$$

*证明* 写 $\psi_{\mathsf V}(s)=\sum_ra_r r^{-is}$。则 $\psi_{\mathsf V}(s+2i)=\sum_ra_rr^2r^{-is}$，$\psi_{\mathsf V}(s)^{-1}=\psi_{\mathsf V}(-s)=\sum_ra_r r^{is}$，于是 $\Xi_{\mathsf V}=\sum_{r,r'}a_ra_{r'}r^2(r/r')^{-is}$，Bohr 均值取 $r=r'$：$\langle\Xi_{\mathsf V}\rangle=\sum_ra_r^2r^2$，且按 $p$ 分解为积。
单个 $p$（$q=p^{-1/2}$）：$\psi_p=(1-qp^{-is})\sum_{k\ge0}q^kp^{iks}$ 给出 $a_{p}=-q$、$a_{p^{-j}}=q^j(1-q^2)$（$j\ge0$）。故
$$\langle\Xi_p\rangle=q^2p^2+(1-q^2)^2\sum_{j\ge0}(q^2p^{-2})^j=p+\frac{(1-p^{-1})^2}{1-p^{-3}}=p+\frac{p^2-p}{p^2+p+1}=\frac{p^2(p+2)}{p^2+p+1}. \qquad\blacksquare$$

数值（输出 §[B]）：$2.2853/3.4612/5.6458/7.9103/44.6649$ 对 $\{2\},\{3\},\{5\},\{2,3\},\{2,3,5\}$，与闭式吻合到 $10^{-4}$（有限区间平均的残差）。

**推论 6.1** $V_{\mathsf V}(s)$ 的「平均势」是 $-\langle\Xi_{\mathsf V}\rangle\,s^2$，而 $\langle\Xi_{\mathsf V}\rangle>\prod_{p\in\mathsf V_f}p\to\infty$。
⟹ **本候选的负谱 Weyl 主项随 $\mathsf V$ 变化，且不是 $O(1)$ 的变化，而是主项系数本身改变。** 这与 CLAIM 5 预测的「位依赖只在 $O(1)$ 阶、恰是 $S_{\mathsf V_f}$」**相反**。⚠️ 严格的计数律本文未证（$V_{\mathsf V}(\mathsf G)$ 与 $T_{\mathsf V}$ 不交换，且 $\mathcal W$ 上下都无界），故推论 6.1 的**计数**部分登记为 `HEUR`；`THM` 的部分只是均值闭式本身。判定（§8）**不使用**推论 6.1。
⚠️ **M11**：$\langle\Xi_{\mathsf V}\rangle\to\infty$ 说明「全体素点」的极限在这里**不存在**——又一次与 `CCM24-T4.6` 的位无关性「不过极限」同形。

---

## 7. 算子层判定：$\mathcal W_{\lambda,\mathsf V}$ 在 Sonin 空间上的**惯性指数**

符号层不可用（§5），计数函数在中段谱不收敛（Galerkin 对上下皆无界的算子在窗口 $[-E^2,0)$ 内不稳定，实测 $n_{\max}=60\ldots180$ 时抖动 $\pm2$，**本文不采用**）。剩下的、也是**唯一与弱形式逐字对应**的量，是

$$n_+(\lambda,\mathsf V):=\dim\Bigl\{\text{子空间 }L\subseteq\mathcal S_\lambda(X_{\mathsf V},\alpha):\ \langle\phi,\mathcal W_{\lambda,\mathsf V}\phi\rangle\ge0\ \ \forall\phi\in L\Bigr\}\quad(\text{最大者}).$$

**弱形式成立 $\iff n_+<\infty$**（且对称地，负谱子空间在 $\mathcal S_\lambda^{\perp}$ 内的部分有限维）。$n_+$ 是二次型在 $\mathcal D$ 上的惯性指数，**与自伴延拓的选取无关**。

### 7.1 计算方案（全部可独立复算，脚本 `route-a/legacy/attempts/semilocal/forbidden-bands--weak-op.py`）

1. **Sonin 空间的显式基**。由 H8（`CCM24-T4.6`）$\mathcal S_\lambda(X_{\mathsf V},\alpha)=\theta_{\mathsf V}\,\mathcal S_\lambda(\mathbb R,e_\infty)$，$\theta_{\mathsf V}=m_{\mathsf V}(\mathsf G)$ **有界可逆**（$0<\prod(1-p^{-1/2})\le|m_{\mathsf V}|\le\prod(1+p^{-1/2})<\infty$）。由 `CM22`（H6 所在的定理）$\mathcal S_\lambda(\mathbb R,e_\infty)$ 是 $\mathcal W_{\lambda,\infty}=W_\lambda$ 的负特征空间（差有限维）。故取 $\mathbf W_\infty$ 的负特征向量 $\{\chi_k\}$，令 $\phi_k=m_{\mathsf V}(\mathsf G)\chi_k$。
2. **诚实的 Rayleigh–Ritz**。全部矩阵元对 $dm_\infty$ 的正交多项式**直接求积**（绝不用截断矩阵的乘积——$\Psi_{\mathsf V}$ 的矩阵元衰减极慢，见上一轮 §5.2）。浮点守卫 $n_{\max}\le180$（`assert`）。
3. **两层截断分离**。环境空间取 $n_{\max}=180$，而 $\{\chi_k\}$ 取自 $\mathbf W_\infty$ 在 $n_0\le120$ 的截断，使 $m_{\mathsf V}(\mathsf G)\chi_k$ 的像仍留在环境空间内。
4. **广义特征值问题** $\Phi^*\mathbf W_{\mathsf V}\Phi\,v=\mu\,\Phi^*\Phi\,v$，数 $\mu\ge0$ 的个数即 $n_+$。
5. **★ 阿基米德对照组**：同一条流水线跑 $\mathsf V_f=\emptyset$，必须给出 $n_+=0$（因为那时 $\Phi$ 的列就是 $\mathbf W_\infty$ 的负特征向量）。**这是本节全部结论的可证伪性锚点。**

### 7.2 结果（输出 §[C]+[D]，$n_{\max}=180$）

$n_+$ 随 $n_0$（Sonin 基的截断）与 $\lambda$：

| $\mathsf V_f$ | $\lambda=1.0$：$n_0=60,80,100,120$ | $\lambda=0.7$ | $\lambda=0.5$ | $\dim\mathcal S$（$n_0{=}120$） | 禁带质量 |
|---|---|---|---|---|---|
| $\emptyset$ **（对照）** | $0,0,0,0$ | $0,0,0,0$ | $0,0,0,0$ | $86/97/104$ | — |
| $\{2\}$ | $2,2,2,2$ | $1,2,2,3$ | $1,1,1,2$ | 同上 | $0.05$–$0.17$ |
| $\{3\}$ | $2,1,1,1$ | $2,1,2,3$ | $2,3,3,5$ | 同上 | $0.17$–$0.29$ |
| $\{5\}$ | $0,2,3,4$ | $3,4,5,6$ | $3,4,4,5$ | 同上 | $0.38$–$0.42$ |
| $\{2,3\}$ | $3,3,3,3$ | $4,4,5,6$ | $3,3,3,5$ | 同上 | $0.25$–$0.35$ |
| $\{2,3,5\}$ | $3,3,4,6$ | $5,8,11,13$ | $6,9,11,16$ | 同上 | $0.48$–$0.49$ |

**「禁带质量」** $=\langle\phi,\mathbf 1_{\{V_{\mathsf V}>0\}}(\mathsf G)\phi\rangle$ 在那 $n_+$ 个方向上的平均。与 $\beta_{\mathsf V}$（定理 4 的禁带密度）比较：$\{5\}$ 的 $0.42$ vs $0.222$、$\{2,3,5\}$ 的 $0.49$ vs $0.363$、$\{2,3\}$ 的 $0.35$ vs $0.230$——**那些方向系统性地偏向禁带**，与定理 4 的机制吻合。

### 7.3 对照与守卫（输出 §[F]）

**Sonin 隶属核验**（$\lambda=0.7$，$n_0=120$）：对 $\Phi$ 的全部方向，两个禁区投影的范数
$\langle\|P^{\mathsf V}_\lambda\phi\|\rangle\le0.007$（最大 $0.078$）、$\langle\|\widehat P^{\mathsf V}_\lambda\phi\|\rangle\le0.002$；**在那 $n_+$ 个方向上**分别为 $0.012$–$0.026$ 与 $0.000$–$0.018$。⟹ 它们确是（近似的）Sonin 向量，$n_+>0$ **不是「跑出 Sonin 空间」的假象**。
> 附带收获：这同时**独立复核了 `CCM24-T4.6`**——$m_{\mathsf V}(\mathsf G)$ 确实把阿基米德 Sonin 空间送进半局部 Sonin 空间（半局部带条件的残差甚至比阿基米德端更小）。

**其它守卫**：Gram 误差 $1.2\times10^{-14}$（$n_{\max}=180$）；(3.3) 的机器精度核验（§3）；$\mathcal W$ 的二次型值在 $\mathcal D$ 上与延拓无关（§2）。

### 7.4 判读（`NUM`，写清楚不确定性）

- **对照组恒为 $0$**：三个 $\lambda$、四个 $n_0$、共 $12$ 次，全部 $n_+=0$。流水线本身不制造正方向。
- **半局部端恒为正**：$5$ 个 $\mathsf V_f$、$12$ 组参数、共 $60$ 次，**没有一次为 $0$**（除 $\{5\},\lambda=1,n_0=60$ 的单点）。
- **随 Sonin 空间变大而变大**：$n_0\uparrow$（固定 $\lambda$）与 $\lambda\downarrow$（固定 $n_0$）都使 $\dim\mathcal S$ 变大，$n_+$ **同向增长**；$\{2,3,5\}$ 从 $3$ 增到 $16$。
- ⚠️ **不得读成「已证 $n_+=\infty$」**（M11：截断 $\ne$ 极限）。可以读成：**在一切可计算的参数里，$n_+$ 随 $\dim\mathcal S$ 单调增长，且增长方向与定理 4 的禁带机制一致。**
- ⚠️ 数字仍小（$1\!-\!16$）。限制来自 $n_{\max}\le180$（float64 守卫）；$\Xi_{\mathsf V}(\mathsf G)$ 与 $m_{\mathsf V}(\mathsf G)$ 可以用 Jacobi 矩阵的 Gauss 结点算到 $n\sim10^3$，但 $Y_{\mathsf V}$ 需要 $P_n(s\pm2i)$，那一步是瓶颈（见 §13 NEXT 第 4 项）。

---

## 8. ★ 判定

| 形式 | 判定 | 状态 | 依据 |
|---|---|---|---|
| **强形式**（$[\mathcal W_{\lambda,\mathsf V},P^{\mathsf V}_\lambda]=[\mathcal W_{\lambda,\mathsf V},\widehat P^{\mathsf V}_\lambda]=0$） | **判否**（上一轮） | `THM` | `A-CANDIDATE-NONLOCAL` |
| **弱形式 B1.4(ii)**（$\mathcal S_\lambda$ 与负谱子空间差有限维） | **判否** | `NUM`（机制 `THM`） | §7 的惯性指数 ＋ §4 的禁带定理 |
| 「符号层的弱形式」 | **不适定**（撤回 CLAIM 3/4/5） | `THM` | §5 定理 5 |

**判定的完整措辞**：
> **对第二半局部 prolate 候选 $\mathcal W_{\lambda,\mathsf V}$（`A-ADELIC-HEUN-CANDIDATE`），弱 Sonin 形式 B1.4(ii) 判否。** 机制是**禁带**：$X_{\mathsf V}=|x|^2_{\mathsf V}$ 在 $\mathsf G$-侧的虚平移 $s\mapsto s+2i$ 把局部 $L$ 因子拖过极点，使 $\Xi_{\mathsf V}=\psi_{\mathsf V}(s+2i)/\psi_{\mathsf V}(s)$ 的辐角遍历圆周，从而 $\mathcal W_{\lambda,\mathsf V}$ 的 $\mathsf G$-侧势 $V_{\mathsf V}$ 在**正密度**的一族频带上变正（定理 4，`THM`）；而阿基米德端 $V_\infty=-s^2-\frac14$ 处处为负。Sonin 空间不知道这些带的存在（它是 $m_{\mathsf V}(\mathsf G)$ 作用下的阿基米德 Sonin 空间，$m_{\mathsf V}$ 有界可逆，不改变 $\mathsf G$-分布的阶），于是它含有越来越多的方向落在 $\{\mathcal W\ge0\}$ 上（§7，`NUM`）。

**这对 CLAIM 6 的预测是一次反转。** CLAIM 6 预言「对由两个截断的生成元造出来的 Heun 候选，B1.4(ii) 在符号层自动成立，因而不含新信息」。真相是：**符号层根本不存在**，而 B1.4(ii) 在算子层**极有分辨力**——它一次就判掉了一个在其它六项检查上全部通过的候选。
⟹ **语料对 B1.4 的定位应当上调：它不是一条「构造时自动满足」的形式条件，而是目前最有效的候选筛子。**

**这不是对 B2 的判否。** B2 问的是「能否内蕴地造出第二个半局部 prolate 候选」；上一轮交付的对象仍然成立（`A-ADELIC-HEUN-CANDIDATE`、`A-CANDIDATE-SPECTRUM` 不变），本文件只是查明它**不通过 B1.4(ii) 这道验收**，并且查明了**为什么**——一个可复用的、与候选细节无关的算术机制。

---

## 9. 六项一致性检查与状态传播

| 检查 | 本文件结论 |
|---|---|
| **C-1 退化** | $\mathsf V_f=\emptyset$ 时 $\Xi\equiv1$、$V_\infty=-s^2-\frac14$、$\mathcal W_{\lambda,\infty}=W_\lambda$（定理 3(iv)），弱形式由 `CM22` 成立；§7 对照组 $n_+=0$ 复核 ✅ |
| **C-2 数量** | ⛔ **不通过**：平均势被放大 $\langle\Xi_{\mathsf V}\rangle=\prod\frac{p^2(p+2)}{p^2+p+1}$（定理 6，`THM`），⟹ 负谱密度的主项随 $\mathsf V$ 变（`HEUR`）。**与 $\mathcal N(E)$ 的目标密度不符**，且随素点增多而发散（M11） |
| **C-3 非空** | ✅ 候选非平凡（上一轮定理 7）；本文件的判否**不是**由平凡性造成的 |
| **C-4 非循环** | ✅ 全文不引用零点位置（§0.5 自检） |
| **C-5 位无关** | ⛔ **不通过**：$\beta_{\mathsf V}$（禁带密度）与 $\langle\Xi_{\mathsf V}\rangle$ 都随 $\mathsf V$ 变且发散。⚠️ 对照 `CCM24-T4.6`：**Sonin 空间位无关，而本候选的算子不位无关**——判否正来自这条不匹配 |
| **C-6 已知不容** | ✅ 与 `A-CANDIDATE-NONLOCAL`（强形式判否）、`A-THETA-MULTIPLIER`、`CCM24-T4.6` 一致；**不与 `A-SEMILOCAL-HAS-BANDS` 混用**（那是 CCM24 候选的 Jacobi 链，见纪律 1）——本文的「禁带」是 $\mathsf G$-侧势的符号带，**是另一个对象上的另一个现象**，两者只是名字巧合 ⚠️ |

**`RULE-STATUS-PROP`（非 `THM` 输入清单）**

| 结论 | 状态 | 非 `THM` 输入 |
|---|---|---|
| 定理 1、3、4、5、6 | `THM` | 无（只用 H1–H4、H8 与经典事实） |
| 定理 2 | `THM`（条件） | 「半局部端亏指数有限」未证（`UNVER-SEMILOCAL-DEFICIENCY`） |
| 推论 6.1 的**计数**部分 | `HEUR` | 无 Weyl 律 |
| §7 的 $n_+$ 表 | `NUM` | 截断（M11）；`CM22` 的「Sonin $=$ 负谱（差有限维）」用作阿基米德基的定义 |
| **§8 的弱形式判否** | `NUM`（机制 `THM`） | 同上 |

⚠️ **不得把 §8 的判否读成 `THM`。** 缺的那一步是：**证明** $\mathcal S_\lambda$ 含有无穷多个能量落在禁带上的方向。本文只证了「禁带存在且有正密度」（定理 4，`THM`）与「在一切可算参数上 $n_+$ 随 $\dim\mathcal S$ 增长」（`NUM`）。补齐的路线见 §13 NEXT 第 1 项。

---

## 10. 合规

- `ANTI-DIRECT-RHHARD`：全文不试图证明任何零点位置的陈述；判定的是一条**验收条件**的真假。
- `CvS25-ZETA-WARN`：不出现 $\zeta$ 的零点、不把任何谱与零点相认。
- `A-TAIL-FLOOR`：**没有**把任何截断型统计量当判据——$n_+$ 是二次型的惯性指数（延拓无关、$\mathcal D$ 上取值），不是「尾部下界」；且给了阿基米德对照组。
- M12（先数一数）：§4 的密度、§6 的均值、§7 的对照组，都是「先数一数」。
- M13／M14 事前排查：M13（有限不变量不载零点）——本文不主张任何计数等于零点计数；M14（秩 $\ge2$ 单位群 ⟹ 同时 Diophantine 逼近）——本文只用 $\mathbb Q$ 的 $\mathsf V_f$-单位群 $=\langle p\rangle_{p\in\mathsf V_f}$，其秩 $=|\mathsf V_f|$，但**用法是 Kronecker 等分布而非逼近**，不触发 M14 的失效条件。
- M11：所有截断结论都标了 `NUM` 并写明「不得读成极限」。
- §0.5 伪归约自检：(i) 不引用零点知识 ✅；(ii) 目标（两个子空间的有限维差）不等价于任何已知定理 ✅。

## 11. 本文**不**说什么

1. **不**说 B2 判否。对象仍在（`A-ADELIC-HEUN-CANDIDATE` 不变）；被判否的是它**通过 B1.4(ii)** 这件事。
2. **不**说 CCM24 的候选 $W_{\lambda,\mathsf V}=-\mathsf G^2+\lambda^2N_{\mathsf V}$ 通不过弱形式。那是**另一个算子**（上一轮定理 7(ii)），本文的禁带机制**不自动搬过去**——但见 §13 NEXT 第 3 项（机制很可能可搬，因为 $-\mathsf G^2$ 那一项的来源相同）。
3. **不**说半局部 prolate 不存在。只说：**用「一个幺模散射相位 $\psi_{\mathsf V}(\mathsf G)$ 扭 $Y$」这条造法不行**，且给出了不行的算术理由（极点穿越）。
4. **不**主张任何计数律（推论 6.1 的计数部分是 `HEUR`）。
5. **不**改动 `A-SEMILOCAL-HAS-BANDS`／`A-FLOQUET-NO-BLOCK` 的适用范围；也**不**由本文的禁带去支持它们。
6. **不**声称 $n_+=\infty$ 已证（§9 的 ⚠️）。

---

## 12. 索引与卡片变更

**新增记录（4 条）**

| id | 状态 | 内容 |
|---|---|---|
| `A-ANTICOMM-DIAGONAL` | `THM` | 定理 3：$X_{\mathsf V},Y_{\mathsf V}$ 在 $\mathsf G$-表象里是互逆虚平移 $s\mapsto s\pm2i$，故 $\{X,Y\}\in W^*(\mathsf G)$；$\mathcal W_{\lambda,\mathsf V}=V_{\mathsf V}(\mathsf G)+4\pi^2\lambda^2T_{\mathsf V}$，$V_{\mathsf V}=-\frac14\Re[(4s^2-3+8is)\Xi_{\mathsf V}]-1$，$\Xi_{\mathsf V}=\psi_{\mathsf V}(s+2i)/\psi_{\mathsf V}(s)$ |
| `A-FORBIDDEN-BANDS` | `THM` | 定理 4：$\Xi_p$ 绕数 $-1$（$|x|^2$ 的虚平移把 $L_p$ 拖过极点）⟹ $\Re\Xi_{\mathsf V}$ 在正密度集上为负 ⟹ $V_{\mathsf V}>0$ 的禁带；$\mathcal W\ge V_{\mathsf V}(\mathsf G)$。临界指数 $X=|x|^{1/2}$ |
| `A-NO-SYMBOL-CALCULUS` | `THM` | 定理 5：$\psi_{\mathsf V}(\mathsf G)$ 不属任何 $S^m_{\rho,\delta}$（$\rho>\delta$）；两种主符号赋值相差 $\Xi_{\mathsf V}$（模 $\asymp\prod p^{3/2}$）。半经典判据在半局部舞台上**无效** |
| `A-WEAK-SONIN-FAILS` | `NUM` | §7＋§8：$\mathcal W_{\lambda,\mathsf V}$ 在 $\mathcal S_\lambda(X_{\mathsf V},\alpha)$ 上的正惯性指数 $n_+\ge1$ 于一切测试参数，且随 $\dim\mathcal S$ 增长；阿基米德对照组恒 $0$。⟹ B1.4(ii) 对本候选判否 |

**改 note（4 条）**：`A-ADELIC-HEUN-CANDIDATE`（加定理 3 的分解与 B1.4(ii) 判否指针）、`A-CANDIDATE-NONLOCAL`（加定理 5：非局部性的符号层后果）、`A-THETA-MULTIPLIER`（第五种用法：$\psi(s+2i)/\psi(s)$ 的绕数 ⟹ 禁带）、`CCM24-ALG`（加定理 3(iv)：$-\mathsf G^2$ 的正确半局部推广是 $V_{\mathsf V}(\mathsf G)$ 而非换数算子）。

**卡片**：B2 卡片头部加判定行；FALSIFY 的「新的 FALSIFY」记为**已触发（`NUM`）**；B1 卡片 B1.4 条目加「B1.4(ii) 已用于判否一个候选，分辨力已验证」。

**机制**：`shared/mechanisms.md` 新增 **M15**（幺模乘子的符号陷阱）与 **M16**（虚平移穿越局部 $L$ 因子的极点 ⟹ 禁带）。

**未决**：`UNVER-SEMILOCAL-DEFICIENCY`（半局部端 $\mathcal W^{\min}_{\lambda,\mathsf V}$ 的亏指数）。

---

