# O3-LC-BOUNDARY-DATA 完整独立对抗复核报告

被审本地子命题：O3-LC-BOUNDARY-DATA（Route C 计划 O3 候选 (c)：η=0 有限谱线链的极限圆边界数据、边界辛型与自伴延拓）。正式基线 audit_twenty_seven 不变；本报告只做复核，不修改被审文件。

## 0. 被审对象、哈希、复核方式与操作边界

**被审对象。** 冻结稿 `/home/user/work/o3b-review/full-review/proof.md`（416 行，94 317 字节），实测 sha256 `2be671b31c7729b1b24df75a6ba661e182664e8c9423d131c9252204b911bd75`，与要求一致；它与 `library/proofs/route-c-o3-lc-boundary-data.md`、`library/evidence/route-c-o3-lcbd-audited-draft.md` 逐字节相同（`cmp`）。下文「第 N 行」指冻结稿的行号。

**复核方式。**
1. 核对哈希与输入：冻结稿、轮前快照清单、O1/O2/O3U 三个已审文件、正式语料解包、20 条输入记录、91-SOURCES 的 CLASSIC 行、04-ROUTE-C 第 113–125 行与第 384 行，以及稿件对它们的转述与承重标注。
2. 逐条手推每个严格结论：定义 3.1 与 (K1)–(K5)、引理 3.2、定理 C、引理 3.4、推论 3.5、命题 D1、定理 D2、注 5.2、定义 5.3 与命题 D3、引理 D4、定理 E、引理 7.1–7.3、命题 F、注 7.4、推论 8.1 与 §8.2；对每处 O1/O2/O3U 引用对照原文（式号、步骤、量词）。
3. 证据：把证据脚本复制到 reviewer-scratch 原样复跑，逐字节比对输出，再逐项核对 §9 表。
4. 另写五个与作者脚本不共享代码的独立核验脚本（见 §4.3）。

**操作边界（已遵守）。** 只在 `/home/user/work/o3b-review/reviewer-scratch/` 写文件；未写 `/home/user/RH` 或工作区其它位置；未做任何 git 操作；未运行 session_open.py；未联网；所有 Python 均以 `python3 -I` 运行（numpy、sympy、mpmath）。本报告不引用、也不依赖任何未经直读的文献；用到的经典事实只有 91-SOURCES 清单条目与 00-PROTOCOL-WRITE「背景与外部定理的界线」所列的背景事实（von Neumann 扩张理论、谱定理、Hilbert–Schmidt 核等）。

## 1. 总体结论

**PASS。BLOCKER 0／MAJOR 0／MINOR 7／可选 1。**

全部严格结论的证明都逐步核对成立，手推的符号、常数与相位约定（$(-i)^m$、$i^m$、$U_r$ 的 $(-1)^j$、$w_*=2\sqrt{\kappa k_\infty}$、$C'_\sigma$、$\lambda^{2\sigma}$ 等）都正确。对 O1、O2、O3U 的引用在实质上准确，没有扩大使用。没有 `NUM`、`CONJ`、`OPEN` 或 `THM-COND` 记录作承重输入。实际 $(\mathcal P,\sigma)$ 只给出条件式（推论 8.1 标 `THM-COND`）。猜想 6.2 标为 `NUM`，没有被任何证明使用。$\sigma\ne\frac12$ 的 $T_{sa}(\sigma)$ 在 §0 第 6 条、命题 F(e) 与 §10 都明确标为「提议选择」。全文没有调用 Friedrichs 延拓。证据脚本复跑的输出逐字节一致，独立脚本从不同方法确认了 $w_*$（含 $k_\infty<1$）、复 $z$ 处的渐近式、命题 F(b) 的逐链值 $\lambda^{2\sigma}$ 与 $⟦a,\Gamma b⟧=0$，并由边界条件求根重现了 CM22 的五个本征值。

七条 MINOR 都在数学内容之外：
- 一处证据描述错误：[Z] 的衰减律是 $j^{-1/2}$，不是 $j^{-1}$；
- 一处与 O1 的记号冲突；
- 两处记录转述不精确（CM22-T1.6 的重数、A-CHAIN-BOUNDARY-PHASE 的相位等同）；
- 一组引用位置不精确；
- 一组否定性或「严格」措辞过强；
- §10 的模板项不全。

## 2. 哈希与输入核对

| 项目 | 结果 |
|---|---|
| 冻结稿 sha256 | `2be671b3…bd75`，一致 |
| `route-c-o3-lcbd-prior-artifacts.json`（401 条） | 401 条与 library 快照全部一致（0 差异、0 缺失）；快照比清单只多出本次记录 7 个文件（proofs/route-c-o3-lc-boundary-data.md 与 evidence/route-c-o3-lcbd-* 六个） |
| O1 `route-c/proofs/route-c-o1-archimedean-sequence-dictionary.md` | `114b4979…8a1e`，与清单一致 |
| O2 `route-c/proofs/route-c-o2-modulated-chain-averaging.md` | `3bed2e43…d93d`，与清单一致 |
| O3U `route-c/proofs/route-c-o3-unified-chain-averaging.md` | `091d1b7b…feba`，与清单一致 |
| `route-c/route-c-alternatives.md` | `399cb3e0…9a40`，与清单一致 |
| input-corpus 解包 | 内部 MANIFEST.json 的 2468 条全部 sha256 一致；`records/audit_thirty/records.jsonl` 的 sha256 `27860187…9fa5` 与 excerpts JSON 记载一致。zip 文件本身不在工作区，无法直接核对 zip 的 sha256 `89713154…033e`；能核的只有「解包与其内部清单一致」 |
| 20 条记录（excerpts JSON） | 与 90-INDEX.jsonl 中唯一对应的记录逐键逐字一致，`missing_records` 为空 |
| 91-SOURCES 的 CLASSIC 行 | HermiteOscillator（第 189 行）、JacobiDeficiency（190）、MRieszDensity（191）、CarlemanDeterminacy（192）、MeixnerPollaczek（195）逐字一致 |
| 04-ROUTE-C | 第 113–125 行与第 384 行逐字一致 |

**20 条记录的状态：**
- THM：C-ARCH-JACOBI、CM22-T1.6、CM22-L1.1、CM22-L1.3、S-HERMITE-DEFICIENCY、A-CHAIN-IS-CCM24-27、A-CM22-EIGVEC-IS-POLYSOL、A-PR-ARCHIMEDEAN、CCM24-T4.6、CCM24-P4.5；
- NUM：A-CHAIN-BOUNDARY-PHASE、S-FINITESECTION-FLOW、A-SEMILOCAL-HAS-BANDS；
- THM-COND：A-PR-ARCHIMEDEAN-WKB、A-WEAK-SONIN-PHASE、S-CONST-NOT-QUANTIZED；
- OPEN：UNVER-DISCRETE-WKB-ERROR、UNVER-LIMIT-CIRCLE-EXTENSION、S-CONST-WSA、UNVER-C-PROLATE-REALIZATION。

稿件输入表 §1.4 中的状态、ref 与这些原文全部一致。

**承重核对。** 承重的只有以下几类，均合规：
- O1、O2、O3U（本地 reviewed）；
- C-ARCH-JACOBI（THM）；
- CLASSIC-JacobiDeficiency、CarlemanDeterminacy、MRieszDensity（清单）；
- von Neumann 扩张理论与初等分析（背景，符合 00-PROTOCOL-WRITE 的界线）。

所有 `NUM`、`THM-COND`、`OPEN` 记录，以及 A-CM22-EIGVEC-IS-POLYSOL 的 `NUM` note，只出现在以下非承重位置：§1.2 的比较、推论 3.5 后的比较、注 5.2、注 6.1、猜想 6.2、§8.2、§9。

**转述核对。** 以下转述与原文一致：
- S-HERMITE-DEFICIENCY concl (c)（逐字）；
- A-CHAIN-BOUNDARY-PHASE 的 OBS 5、note 与 ⚠️ 2026-09-14；
- A-PR-ARCHIMEDEAN-WKB 推论 4.2：$\rho_m^2\sim\frac c{8\sqrt P}m^{-3/2}$，其中 $m$ 是链指标，与稿件的 $w_*=8\sqrt P$ 一致；
- UNVER-DISCRETE-WKB-ERROR 的 (a)(b)；
- A-WEAK-SONIN-PHASE 的 $t(c)$ 与 (H\*)(H\*\*)；
- S-FINITESECTION-FLOW 的「截断长度就是延拓相位」；
- A-CHAIN-IS-CCM24-27 的模图截断 $P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$；
- UNVER-C-PROLATE-REALIZATION 与第 384 行；
- O3U §9 [M] 的「有交错线时按 $J^{-1/2}$」（(M3) 所引）。

两处例外见 O3BR-03、O3BR-04。

**主计划与提示词。** 主计划 O3 行（`route-c/route-c-plan.md` 第 115 行）与 O3U 处置 §5 的本次记录提示词核对如下：
- 被逐项回应的要求：Levinson 渐近、边界值、辛型、$U(2)$／$U(1)^2$ 参数化、与 O1 的 $W_{sa}$ 对照、对一般 $(\mathcal P,\sigma)$「提出并证明明确选择，或严格说明缺少什么输入」、至少三种机制不同的路线、不擅用 Friedrichs、较弱接口单列。
- 范围：只覆盖 η=0 类与 $\mathcal P=\varnothing$，已如实单列，O3 保持 `partially_proved`。

## 3. 逐条数学核对（要点与手推）

### 3.1 式 (1) 与定义 3.1

由 O2 (22)，$\widetilde M_j(z)=\begin{pmatrix}1-(Q_j-z)/A_j&s_{j-1}/A_j\\-(Q_j-z)/s_j&s_{j-1}/s_j\end{pmatrix}$。

由此 $\widetilde M_j(z)-\widetilde M_j(0)=z\begin{pmatrix}A_j^{-1}&0\\s_j^{-1}&0\end{pmatrix}=z\mathfrak n_j$，$\|\mathfrak n_j\|=O(j^{-3/2})$，且 $\det\widetilde M_j(z)=s_{j-1}/s_j$ 与 $z$ 无关。$W_j=(u_j,y_{j-1}/s_{j-1})$ 与 O2 §6.2 一致。

(K1)–(K5) 自洽。$z$ 无关是定义的一部分，这正是 (4) 能跨 $z$ 成立的原因。

### 3.2 引理 3.2

- $\mathfrak r_j=\Phi_{j+1}^{-1}P_j\Phi_j$，且 $\Phi_{j+1}=D_j\Phi_j$，故 $(\mathfrak r_j)_{ab}=(P_j)_{ab}(\Phi_j)_{bb}/((D_j)_{aa}(\Phi_j)_{aa})$。两个对角元模相同，所以 $|(\mathfrak r_j)_{ab}|\le\|P_j\|/|\lambda_j|$。
- 有界性与收敛：$|y_j|\le e^s|y_{j_*}|$。
- 下界：$1-\frac12e^{1/2}=0.1756>0.17$。
- 单射：$I+\mathfrak r_j$ 可逆，故单射成立。

结论成立。

### 3.3 定理 C(a)（图卡存在）

1. **起点。** O3U 引理 6.3′ 取 $e^{\rm sm}\equiv0$，得 $H\equiv0$、$\mathcal U\equiv0$，于是 $\widetilde M_j(0)=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+R^0_j$。按 (1)，$R_j(z)=R^0_j+z\mathfrak n_j$。
2. **$\mathcal K_j$ 的第一行。** O2 §5 明确 $\mathrm{Nil}(a)=\begin{pmatrix}0&0\\a&0\end{pmatrix}$（下三角）。因此 $L_j^{-1}=I+\mathrm{Nil}(\Pi_j)$ 的第一行恰为 $(1,0)$。这是 (K3)「$\mathcal K_j$ 第一行 $\to(1,0)$」成立的关键：若 Nil 是上三角，$\Pi_j=O(1)$ 振荡，第一行不会收敛。原文确为下三角。
3. **实性与 $z$ 无关。**
   - $L,T^{(1)}=I+\varepsilon Y,T^{(2)}=I+Z,\Lambda$ 只由实序列 $\Pi,\varrho,E$ 及同调解 $Y,Z$ 构成（O2 引理 4.4 的原函数是实的），所以都是实的，且与 $z$ 无关。
   - O2 第 2–4 步的门槛 $j_1$（$\varepsilon\|Y\|\le\frac12$）、$T^{(2)}$ 可逆门槛与判别式门槛 $j_2$ 也与 $z$ 无关。
   - $z$ 只经 $R(z)$ 进入，$R'''(z)$ = $R(z)$ 的有界共轭 + 与 $z$ 无关的可和结构余项。
4. **逐条核对 (K1)–(K5)。**
   - (K1)(K2) 即 O3U 第 4 步：$V_\infty=\begin{pmatrix}1&1\\-\mu_\infty+i\sqrt{k_\infty}&-\mu_\infty-i\sqrt{k_\infty}\end{pmatrix}$，$\det V_\infty=-2i\sqrt{k_\infty}$。
   - (K4)：$\arg\lambda^+_j\ge\frac13\sqrt{k_\infty}\varepsilon_j$，而 $\sum\varepsilon_j=\infty$。

成立。

### 3.4 定理 C(b)

1. **(5)。** 以 $u_n=u_{n+1}-y_n(u)/A_n$ 代入，得 $\mathfrak W_n=u_{n+1}y_n(v)-y_n(u)v_{n+1}=s_n\det[W_{n+1}(u)|W_{n+1}(v)]$。
2. **(6)。** $W=\mathcal KV\Phi y$，$\det\Phi=\mathfrak p^2$。
3. **第 3 步（振幅）。** 由 $1=\mathfrak W_n(P,Q)$ 得 $s_n\mathfrak p_{n+1}^2\to L=(-2i\sqrt{k_\infty}\det[y_\infty(P)|y_\infty(Q)])^{-1}$。左端为正，故 $L>0$；$\mathfrak p_\infty=(L/2\sqrt\kappa)^{1/2}$。这一步巧妙地免去了对 $\prod\det\Lambda_k$ 的直接估计；与 $\det\widetilde M=(1-\frac1j)^{3/2}$、$\det\mathcal K\to1$ 也相容。
4. **第 4 步（渐近式与唯一性）。** 渐近式 (3)、唯一性（$\Theta_j\bmod2\pi$ 稠密）均成立。
5. **双射。** 矩阵 $\mathfrak p_\infty\begin{pmatrix}1&1\\i&-i\end{pmatrix}$ 可逆。
6. **实性。** $V_j^{-1}w=(\xi,\bar\xi)$ 推出 $y^-=\overline{y^+}$，于是 $\mathcal A=2\mathfrak p_\infty\mathrm{Re}\,y^+$，$\mathcal B=-2\mathfrak p_\infty\mathrm{Im}\,y^+$。
7. **共轭。** $V(\bar\zeta,\bar\xi)^{\mathsf T}=\overline{V(\xi,\zeta)^{\mathsf T}}$。

全部成立。

### 3.5 定理 C(c)

- 由定义，$y^\pm_\infty=(\mathcal A\mp i\mathcal B)/(2\mathfrak p_\infty)$。
- 于是 $\det[y(u)|y(v)]=i(\mathcal A_u\mathcal B_v-\mathcal B_u\mathcal A_v)/(2\mathfrak p_\infty^2)$。
- 代入 (6) 的极限：$2\sqrt\kappa\,\mathfrak p_\infty^2\cdot(-2i\sqrt{k_\infty})\cdot i(\cdots)/(2\mathfrak p_\infty^2)=2\sqrt{\kappa k_\infty}(\cdots)$。
- 另有 $2\sqrt\kappa=8\lambda\sqrt\pi$。

(4) 成立，常数正确。$k_\infty$ 与 $r$ 无关，所以两链的 $w_*$ 相同（定理 D2(i) 需要这一点）。

### 3.6 引理 3.4

- **展开。** $Q_j=\kappa j+q_0+\mathcal S^{-1}_\infty$，$A_j=4j^2(1+\mathcal S^{-1}_\infty)$。由此 $\mathrm{tr}=2-(\frac\kappa4+\frac32)j^{-1}+O(j^{-2})$，$4\det=4-6j^{-1}+O(j^{-2})$，故 $4\det-\mathrm{tr}^2=\kappa/j+O(j^{-2})$。
- **振幅。** $|\lambda^+|^2=\det=(1-\frac1j)^{3/2}$，套叠得 $\mathfrak p_n=((j_*-1)/(n-1))^{3/4}$。
- **相位。** $\arg\lambda^+=\frac{\sqrt\kappa}2j^{-1/2}+O(j^{-3/2})$，故 $\Theta_n=\sqrt{\kappa n}+\Theta_\infty+O(n^{-1/2})$。
- **特征向量。** $v_j$ 是特征向量，由特征多项式直接验证；且 $(v_j)_2\to i$。

成立。独立数值见 §4.3 [audit_three]：$|\lambda^+_j|^2/(1-1/j)^{3/2}-1\le6.7\times10^{-16}$；$\sqrt n(\Theta_n-\sqrt{\kappa n}-\Theta_\infty)$ 为常数；$|(v_j)_2-i|\propto j^{-1/2}$。

### 3.7 推论 3.5

- (i)(ii) 成立：$R_{-\pi/2}(\cos\theta,\sin\theta)=(\sin\theta,-\cos\theta)$，$\mathfrak W=-w_*\rho_u^2$。
- 与 A-PR-ARCHIMEDEAN-WKB 推论 4.2 的「形式一致」属实：$A_m\sin\theta_m\sim4m^2\cdot2\sqrt Pm^{-1/2}=8\sqrt Pm^{3/2}$，记录中的 $m$ 是链指标。
- 「不结清 UNVER-DISCRETE-WKB-ERROR (a)(b)」的限定准确。

### 3.8 命题 D1

- **(10)。** 用 $\mathfrak W_{-1}=0$ 套叠，成立。
- **(iv)。**
  - $\mathfrak J_0$ 闭，故 $\mathrm{Dom}\,\mathfrak J_0=\mathrm{Dom}\,\mathfrak J_{\max}^*$；
  - $\langle\mathfrak J_0u,\bar v\rangle=\langle u,\mathfrak J_{\max}\bar v\rangle$，给出 $[u,v]=0$；
  - 商空间维数为 2（von Neumann，背景）；
  - $[\psi^{\rm c},\psi^{\rm s}]=w_*$，故直和分解成立；核与满射随之成立。
- **(vii) 手推。** 设 $c_{2j+r}=(-1)^jc^{(r)}_j$，$E^{(r)}_j=-A_j$（O1 (7)）。则 O1 的 $\mathcal W^{(r)}_j(c,d)=E_j(c_{2j+2+r}\bar d_{2j+r}-c_{2j+r}\bar d_{2j+2+r})=-A_j(c^{(r)}_j\bar d^{(r)}_{j+1}-c^{(r)}_{j+1}\bar d^{(r)}_j)=-\mathfrak W_j(c^{(r)},\overline{d^{(r)}})$。这与 O1 的「极限等于 $\langle T_{\max}c,d\rangle-\langle c,T_{\max}d\rangle$」及 (9) 相容。

成立。

### 3.9 定理 D2

- **(ii) 第 1 步（Lagrange 子空间与自伴延拓）。** 论证完整。
- **(ii) 第 2 步（Cayley 代数，手推）。** $\langle\mathbf b+i\mathbf a,\mathbf b'+i\mathbf a'\rangle-\langle\mathbf b-i\mathbf a,\mathbf b'-i\mathbf a'\rangle=-2i(\langle\mathbf b,\mathbf a'\rangle-\langle\mathbf a,\mathbf b'\rangle)=-2i\omega/w_*$。
- **(iii)。**
  - $J\mathsf UJ=\mathsf U$ 当且仅当 $\mathsf U$ 对角；
  - $(\mathcal B-i\mathcal A)/(\mathcal B+i\mathcal A)=(-ie^{i\theta})/(ie^{-i\theta})=-e^{2i\theta}$；
  - 单个线性方程的解集是 $\mathbb C(\cos\theta,\sin\theta)$。
- **(iv) Green 核（逐行手推）。**
  - 第 $j\ge1$ 行：用 $\psi_{j+1}\mathfrak a_{j+1}+\phi_{j+1}\mathfrak b_{j+1}=\psi_{j+1}\mathfrak a_j+\phi_{j+1}\mathfrak b_j$ 与 $\mathfrak W_{j-1}(\phi,\psi)=\mathrm W$。
  - 第 $0$ 行：$\mathrm W=A_0\psi_1+(B_0-z)\psi_0$，用到 $\phi$ 满足第 $0$ 行。
  - Hilbert–Schmidt 界：$2\|\phi\|^2\|\psi\|^2/|\mathrm W|^2$。
  - $g$ 的边界值：$h=\alpha\psi+\beta\phi$，$\mathfrak W_n(h,s)=\alpha_n\mathfrak W_n(\psi,s)+\beta_n\mathfrak W_n(\phi,s)\to0$。
  - 本征值单重；$(\mathcal A,\mathcal B)(P(\mu))\ne0$，因为 $[P(\mu),Q(\mu)]=1$。
  - 「一个 HS 预解推出全部预解为 HS」由预解恒等式即得（背景）。

全部成立。

### 3.10 注 5.2

- 标架图卡 $(\mathcal A_F,\mathcal B_F)=([u,Q(0)],-[u,P(0)])$。由 $[P,Q]=1$ 得 $[u,v]=\mathcal A_F\mathcal B_F'-\mathcal B_F\mathcal A_F'$。
- 解空间上的单射性论证正确。
- 因此 D2(ii)–(iv) 对一切实的极限圆 Jacobi 链成立；对 O3U 推论 8.1(a) 的条件式实际链（$C_\pi^2<2\pi\lambda^2$）亦然。

### 3.11 定义 5.3 与命题 D3

- **(a)。** 旋转 $R_c$ 的计算正确。
- **(b)。** 先由 $1=|\alpha|^2+|\beta|^2+2\mathrm{Re}(\alpha\bar\beta e^{2i\Theta'})+o(1)$ 得 $\alpha\bar\beta=0$，再用格点论证排除 $\alpha=0$。正确。
- **(c)。** $\mathcal A'\sin(\theta+c)-\mathcal B'\cos(\theta+c)=\mathcal A\sin\theta-\mathcal B\cos\theta$（线性恒等式），故 $T_\theta[\Theta]=T_{\theta+c}[\Theta']$。「渐近数据不选延拓」在稿件给定的意义下（相位只定到常数）严格成立。
- **(e)。**
  - 不下有界：$B_j=-8j^2+O(j^{3/2})$。
  - 阿基米德链不上有界：鼓包试验向量给出 $\langle\mathfrak Ju,u\rangle/\|u\|^2\ge\kappa j_0-O(j_0^{3/4})$。独立数值 [audit_four] 中比值 $\to1$。
  - 稿件只对阿基米德链声称不上有界，这样限定是对的：对强剪切调制链，$Q_j/(\kappa j)$ 的均值为 $1-\langle\Pi^2\rangle$，可以为负，朴素鼓包论证不能照搬。全文不用 Friedrichs，故此处无影响。

### 3.12 引理 D4

- $⟦b,b⟧=2iw_*\mathrm{Im}(\mathcal B\bar{\mathcal A})=0$，推出 $(\mathcal A,\mathcal B)\in\mathbb C\cdot\mathbb R^2$。
- 唯一性：由 $\Gamma$ 不变性得 $b|_{\ell^2_r}\in\mathrm{Dom}\,T$，再由 D2(iii)。
- 定义域：余维 1。
- 最后一式 $[u,\overline{b^{(r)}}]=w_*\bar\zeta(\mathcal A\sin\theta_r-\mathcal B\cos\theta_r)$。

成立。

### 3.13 定理 E

- **(i) 相位换算。** 按稿件 §1.1 的约定 $u^{(r)}:=U_r(u|_{\ell^2_r})$，$b^{(r)}_j=(-1)^j(-i)^{2j+r}\kappa_{2j+r}=(-i)^r\kappa^{(r)}_j$，因为 $(-i)^{2j}=(-1)^j$。正确；但与 O1 记号冲突，见 O3BR-02。
- **$b|_{\ell^2_r}\notin\mathrm{Dom}\,T_0$。** 出自 O1 §4.5 第 4 步。
- **(ii)。** 定义域相等（O1 (9)），两者都是 $T_{\max}$ 的限制，故相等。
- **(iii)。** 「链 $r$ 即 $\mathcal F=(-1)^r$」：由 O1 定理 A(i)，$V\Gamma V^*=\mathcal F|_{L^2_+}$。
- **独立数值。** §4.3 脚本 3 用求根重现了五个本征值。

### 3.14 引理 7.1

- **(a)。** 由母函数推出 (audit_one)（$(1-t)^2\partial_tG=((\nu+1)(1-t)-u)G$）、(audit_two)、Laguerre 方程；正交关系在 $|s|,|t|<\frac13$ 时的控制收敛 $\frac{|s|}{1-|s|}+\frac{|t|}{1-|t|}<1$ 成立。逐一手推，正确。
- **(b)。**
  - Carleman 界 $m_{2n}^{1/(2n)}\le Cn$；
  - CLASSIC-CarlemanDeterminacy（Hamburger 确定）推出 CLASSIC-MRieszDensity（多项式稠密）；两条清单条目的陈述与此处用法逐字相符；
  - 换元：$x^{2\sigma-1}dx=(2\pi)^{-\sigma}u^\nu du/2$，与稿件的 $(2\pi)^{1-\sigma}(4\pi)^{-1}$ 相同。
- **(c)。** $c_m^2=2(2\pi)^\sigma m!/\Gamma(m+\sigma)$，正确。
- **(d) 手推。**
  - 梯算子：$(x\partial_x+\sigma)F_m=(m+1)F_{m+1}-(m+\nu)F_{m-1}$，系数比 $c_m/c_{m+1}=\sqrt{(m+\sigma)/(m+1)}$，给出 $a_m$。
  - $H_\sigma$ 的本征关系：$H_\sigma=\frac{2\pi}y(-4D_y^2-4\nu D_y)+2\pi y$，用 Laguerre 方程得 $4\pi(2m+\sigma)$。
  - $W^{\rm rad}_\sigma=\lambda^2H_\sigma-S_\sigma^2-\sigma^2$。
- **(e)。** $C'_\sigma=c-4\pi\lambda^2\sigma+\sigma^2$；$\sigma=\frac12$ 时为 $0$。
- **(f)。** 测度 $e^{-2\pi u}u^{-1/2}du/2$ 满足 O1 §4.3 相位唯一性引理的前提；首项系数符号（$h_{2m}$ 为正，$L_m$ 为 $(-1)^m/m!$）给出 $\iota h_{2m}=(-1)^m\varphi^{1/2}_m$，于是 $\iota\circ V=V_{1/2}$。

全部成立。独立数值见 [L2]（$6.7\times10^{-16}$）与 [L3]。

### 3.15 引理 7.2

- **(a)。**
  - $\nu>-\frac12$：Poisson 积分给出 $|j_\nu^{(k)}|\le1/\Gamma(\nu+1)$。
  - $-1<\nu\le-\frac12$：用递推 $j_\nu=(\nu+1)j_{\nu+1}+\frac t2j'_{\nu+1}$（逐系数验证），要用到 $j_{\nu+1}$ 三阶以内导数有界，这一点成立。
- **(b) Weber 积分。** 正确。
- **(c)。**
  - 母函数：$e^{-\pi x^2}\sum t^mL_m(2\pi x^2)=(1-t)^{-\sigma}e^{-\pi s_tx^2}$，$s_t=\frac{1+t}{1-t}$；
  - 控制：$|L_m(u)|\le L_m(-u)$ 给出可积控制 $\exp(-\pi x^2\frac{1-3|t|}{1-|t|})$；
  - 计算：$(1-t)^{-\sigma}s_t^{-\sigma}e^{-\pi y^2/s_t}=(1+t)^{-\sigma}e^{-\pi y^2(1-t)/(1+t)}$，即 (12) 取 $-t$。
- **(d)。** 成立。$L^1$ 假设对紧支撑的 $f\in\mathfrak h_\sigma$ 是自动的，冗余无害。

独立数值：[L1] 用 `mpmath.besselj` 构造核，四个 $\sigma$（含 $\sigma=0.2<\frac12$），误差 $1.5\times10^{-10}$。

### 3.16 引理 7.3

- (b) 中 $\epsilon\to0$ 的边界项为 $O(\epsilon^{2\sigma})$，这正是 $\sigma>0$ 被使用之处。
- $W^{\rm rad}f$ 近 $0$ 的逐点式有界。
- 第三个断言由 $\{p(x^2)e^{-\pi x^2/2}\}$ 的稠密性得出。

成立。

### 3.17 命题 F

- **(15)。** $(b_\sigma)_m=\langle\beta,(-i)^m\varphi_m\rangle=i^m\mathfrak k_m$；$b^{(r)}_{\sigma,j}=(-1)^ji^{2j+r}\mathfrak k_{2j+r}=i^r\mathfrak k^{(r)}_j$。
- **(a)。** $-[\mathsf p\bar\phi']_0^\lambda=0$：$\mathsf p(\lambda)=0$，$0$ 处为 $O(x^{2\sigma})$。
- **(b) 第 1 步（$a_\sigma\in\mathrm{Dom}\,T_{\max}$）。**
  - $\mathsf p\zeta'=-2x^{2\sigma}$ 跨 $\lambda$ 连续，$\mathsf p\zeta=O(|x-\lambda|\log|x-\lambda|)$；
  - 两侧在 $\lambda$ 处的边界项 $\mp2\lambda^{2\sigma}\bar\phi(\lambda)$ 相消；
  - 核心区间上 $-x^{1-2\sigma}(\mathsf p\zeta')'=4\sigma$。
- **(b) 第 2 步。** $⟦a,b⟧=-\lim_{x\uparrow\lambda}\mathsf p\zeta'=2\lambda^{2\sigma}$。
- **(b) 第 3 步（$⟦a,\Gamma b⟧=0$）。** 局部化论证完整：$\eta=\mathcal H_\sigma\zeta=\mathsf E(x^2)$ 为实整函数；$\eta_1$ 的边界项 $-[\mathsf p\eta_1']_0^\lambda=0$；$\eta_2$ 与 $\beta$ 支撑不交。
- **(b) 第 4 步。** 系数为实，所以逐链值都是 $\lambda^{2\sigma}$。
- **(c)。** 阿基米德链满足 (L)，$\langle\mathfrak J\mathfrak k,\mathfrak k\rangle\in\mathbb R$，引理 D4 适用；良定义。
- **(d)。** $b_{1/2}=V^*\iota^*\mathbf 1_{(0,\lambda]}=b/\sqrt2$。

全部成立。独立的序列侧数值见 [F1]–[F3]：
- 逐链 $-\mathfrak W_n(\alpha^{(r)},\mathfrak k^{(r)})\to\lambda^{2\sigma}$，三组参数的相对差 $\le7.3\times10^{-5}$；
- 两链之差在 $n=3.2\times10^4$ 处 $\le1.1\times10^{-9}$；
- 截断到 $m\le1.2\times10^5$ 的交错和（即 $⟦a,\Gamma b⟧$）$\le2\times10^{-9}$。

### 3.18 注 7.4 的 (16)（不承重，复核人重推）

- 记 $I_m:=\int_0^YL_me^{-u/2}u^\nu du$。由所给导数恒等式，$mI_m+(m+\nu)I_{m-1}=2Y^\sigma e^{-Y/2}L^{(\sigma)}_{m-1}(Y)$（$\sigma>0$ 保证 $0$ 处的项为零）。
- 换成归一化系数即得 (16)，其中 $c'_\sigma=((2\pi)^{-\sigma}/2)^{1/2}$，$\mathfrak k_0=c'_\sigma2^\sigma\gamma(\sigma,Y/2)/\sqrt{\Gamma(\sigma)}$。
- $\sigma=\frac12$ 时 $\kappa_m=\sqrt2(-1)^m\mathfrak k_m$，与 O1 (11) 一致。

[F0] 中，对 $m\le1.2\times10^5$ 的直接求积与重推的递推相差 $\le1.4\times10^{-11}$。

### 3.19 推论 8.1 与 §8.2

- (a) 成立。
- (b) 的数学成立，措辞见 O3BR-06。
- (M1)–(M4) 是准确的缺口描述；(M3) 所引 O3U §9 [M] 属实。

### 3.20 范围与量词

- 「η=0 有限谱线类」的定义准确：(H1′)–(H4′)、$e^{\rm sm}\equiv0$、$C_\pi^2<2\pi\lambda^2$，允许可和的 $t$ 与结构项 $e^{\rm str}$。它包含 §0 所列的三类链（O3U 推论 7.1、7.2(b)、7.3）。
- 没有把局部、条件或数值结果写成一般结论，两处措辞例外见 O3BR-06。
- **Q 检验名副其实。**
  - Q-CONTROL：阳性对照与阴性对照都在；[W] 的 $k_\infty<1$ 案例能把 $2\sqrt{\kappa k_\infty}$ 与 $2\sqrt\kappa$ 区分开（13.002 对 14.180）。
  - Q-INDEP、Q-CIRCULAR、Q-EQUIVARIANT 的陈述与证明结构一致。
- **路线比较。** 至少三种机制：抽象算子论 audit_one/audit_two/audit_five、渐近分析 audit_three、ODE 字典 audit_six。排除理由充分。

## 4. 证据：复跑与独立核验

### 4.1 原样复跑

- 把 `library/evidence/route-c-o3-lcbd-check.py`（sha256 `951f119e…a7ae2`）复制到 reviewer-scratch，以 `python3 -I` 运行。
- 用时 99 秒（real 1m39s），stderr 为空。
- 输出 `rerun-route-c-o3-lcbd-check.out.txt` 的 sha256 为 `607dd275294ad86743c9d987caae5cb5725e0d3ea32e72eaefa7854c5fd69e42`，与库内 `.out.txt` **逐字节一致**（`cmp`）。

### 4.2 §9 表逐项比对

**一致的数字：**
- [S] sympy 全为真；S7 $\le4.0\times10^{-15}$；S8 $3.8\times10^{-16}$；
- [H] $\le2.7\times10^{-16}$；
- [W] 的预言值与 $9\times10^5$ 处的读数；
- [C] 的 $5.196156$、$-28.068\ldots-27.729$（按 $n^{-1/2}$，差比 3.17、3.16）与 Plücker 的 $20.0503445$ 对 $20.0503456$；
- [Q] 的相位差 $\le3.66\times10^{-5}$，一般 $\mu$ 处 $0.257\sim1.31$，规范参数 $1.570793$，模 $0.211895$；
- [B] 的递推误差 $\le6.6\times10^{-15}$，对 O1 $8.2\times10^{-16}$，模的相对差 $\le3.3\times10^{-5}$（$\sigma=3.7$ 为 $1.6\times10^{-3}$），参数差 $\le3.0\times10^{-6}$（$\sigma=3.7$ 为 $2.5\times10^{-5}$）。

**不一致之处：**
- [Z] 的衰减律（O3BR-01）；
- 几处截位：[Z] 上端 $7.95\times10^{-3}$ 写作「7.9」，$3.65\times10^{-4}$ 写作「3.6」；[Q] 外推 Wronski 比的最大值 $3.03\times10^{-5}$ 写作「$\le3\times10^{-5}$」；
- 脚本 docstring 写「about 3-5 minutes」，与 §9「约 100 秒」及实测 99 秒不符。

### 4.3 独立核验脚本（均不与作者脚本共享代码；输出存于 reviewer-scratch）

| 脚本 | 方法差异 | 关键结果 |
|---|---|---|
| `indep1_chain_wronskian.py` [audit_one] | 用 O2 (21) 的一阶 $(x,y)$ 形式推进链（作者用三项递推），$Q_j$ 由 $\mathcal Q(a)$ 直接算；两个**不用图卡**的 $w_*$ 估计量：(a) 包络 $\max j^{3/4}|f|$（$f\in\{u,v,u\pm v\}$）推出 $|\det M|$；(b) 曲线 $j^{3/4}(u_j,v_j)$ 的整圈数：$w=2\pi k/\sum(j(j+1))^{3/4}/A_j$ | 共六类链：阿基米德 $\sigma\in\{0.15,0.5,1.7\}$；交错 $C_\pi=0.8$ 加 $\Omega=\frac\pi2$ 线（$k_\infty=0.7921$，作者未测）；交错 $C_\pi=1$ 加 $\Omega_2$；三线无 $\pi$ 线（$\sigma=2.5$）。旋转估计与 $2\sqrt{\kappa k_\infty}$ 的相对差：阿基米德 $\le3.2\times10^{-6}$，全部 $\le3\times10^{-4}$；包络估计按 $j^{-1/2}$ 收敛，$(10^5,5\times10^5)$ 两点外推后相对差 $\le9\times10^{-5}$。Wronski 量的常值性 $\le10^{-13}$ |
| 同上 [audit_two] | 复测 [Z]：$z=7.5$ 与 $z=0$ 的同相解 | 实测 $D(j)$ 与 $\frac{z}{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 三位一致，例如阿基米德：$4.612/4.606\times10^{-3}$、$2.374/2.371\times10^{-3}$、$9.898/9.898\times10^{-4}$、$2.830/2.828\times10^{-4}$；$D(3\times10^4)/D(10^4)=0.515$，而 $j^{-1}$ 律应为 $0.333$。见 O3BR-01 |
| 同上 [audit_three][audit_four] | 自行实现引理 3.4 的显式图卡；鼓包 Rayleigh 商 | $|\lambda^+|^2$ 精确到 $6.7\times10^{-16}$；$\Theta_n-\sqrt{\kappa n}$ 的余项为 $O(n^{-1/2})$；Rayleigh 商 $/(\kappa j_0)=0.9922,0.9976,0.9992,0.99976$ |
| `indep2_laguerre_propF.py` | Bessel 核用 `mpmath.besselj`；Laguerre 函数在固定节点上做三项递推；分级 Gauss–Legendre 处理对数奇点；用 $W$ 的行作用做**序列侧**核对 | [L1] Hankel–Laguerre $1.5\times10^{-10}$（$\sigma\in\{0.2,0.5,1.3,2.7\}$）；[L2] $\iota h_{2m}=(-1)^m\varphi^{1/2}_m$ $6.7\times10^{-16}$；[L3] 正交归一与梯算子；[F0] (16) 对求积 $\le1.4\times10^{-11}$；[F1] 命题 F(a) $\le3\times10^{-11}$；[F2] 跨对数奇点的分部积分（$4\sigma$ 项）$\le1.1\times10^{-10}$；[F3] $(\lambda,\sigma)\in\{(1,0.3),(0.8,1.6),(1.2,0.5)\}$，两链 $-\mathfrak W_n\to\lambda^{2\sigma}$，相对差 $4.7\times10^{-5}$、$2.2\times10^{-6}$、$7.3\times10^{-5}$，两链之差在 $n=3.2\times10^4$ 处 $\le1.1\times10^{-9}$，交错和（截断到 $m\le1.2\times10^5$）$\le2\times10^{-9}$；[F4] 引理 7.2(d) $\le3.6\times10^{-8}$ |
| `indep3_quantization.py` | 定理 E(iii) 与命题 F(d)：对 $\mu\mapsto\lim_n\mathfrak W_n(P^{(r)}(\mu),\mathfrak k^{1/2,(r)})$ 做割线法求根（$N=2.1\times10^6$，三级 Richardson），不预设本征值 | 每个 NUM 本征值两侧 $\pm0.4$ 处都变号；根分别为 $-39.383225$、$-152.569451$、$-278.400866$（$r=0$），$-94.280831$、$-214.006421$（$r=1$），与参考值之差 $+1.6\times10^{-4}\ldots+1.9\times10^{-3}$（相对 $\le7\times10^{-6}$），在参考计算的精度内（见 O3BR-08） |
| `indep4_complex_z.py` | 定理 C(b)(c) 在**复** $z$（$5+3i$、$-20+0.5i$）、不用图卡：$\alpha=[u,q]/[p,q]$、$\beta=-[u,p]/[p,q]$ | $j^{3/4}|u-\alpha p-\beta q|/\text{包络}$ 从 $9\times10^{-3}$ 降到 $4.7\times10^{-4}$（$z=5+3i$），从 $3\times10^{-2}$ 降到 $1.6\times10^{-3}$（$z=-20+0.5i$），按 $j^{-1/2}$；阿基米德链与交错链都成立 |
| `indep5_conj62.py`、`indep5b_conj62_sigma37.py` | 猜想 6.2 复测：$p,q$ 自 $j=1$ 起算（作者在 $10^4$ 处播种），$\mathfrak k$ 的边界值用 Plücker 组合 | Plücker 关系 $\le2\times10^{-6}$；规范参数与 $(2\sigma+1)\pi/4$ 之差 $\le3.6\times10^{-7}$（$\sigma\in\{0.3,0.5,1.6,2.4\}$）、$3.6\times10^{-5}$（$\sigma=3.7$）；模的相对差 $\le3.2\times10^{-5}$，$\sigma=3.7$ 为 $6.7\times10^{-5}$（作者为 $1.6\times10^{-3}$） |
| `check_prior.py`、`check_inputs.py` | 清单、解包、记录逐字核对 | 见 §2 |

## 5. 逐条发现

### O3BR-01（MINOR）[Z] 的衰减律描述错误：应为 $j^{-1/2}$，不是 $j^{-1}$

**位置：** 注 3.3（第 168 行）「同相两解之差的相对大小按 $j^{-1}$ 衰减」；§9 表 [Z] 行（第 391 行）「（按 $j^{-1}$）」。

**问题：** 稿件自己的输出给出 $4.73\times10^{-3}$、$1.14\times10^{-3}$、$2.19\times10^{-4}$（$j=10^4,10^5,5\times10^5$）。从 $10^4$ 到 $10^5$ 的比值为 4.15，不是 $j^{-1}$ 应有的 10。复核脚本 [audit_two] 表明，8 个读数全部与下式三位一致：
$$D(j)\approx\frac{z}{2\sqrt{\kappa k_\infty}}\bigl(j^{-1/2}-N^{-1/2}\bigr),$$
其中 $N^{-1/2}$ 来自在 $n=N$ 处用 Wronski 量配平相位。以阿基米德 $\lambda=1$ 为例，$0.529\times(0.01-0.001)=4.8\times10^{-3}$。

**理由：** 理论上也应如此。在显式图卡中，$zV^{-1}\mathfrak n_jV$ 的对角元为 $(A_j^{-1}\mp is_j^{-1})z/2$，不带 $e^{\pm2i\Theta_j}$ 振荡因子，所以尾和为 $\sum_{k\ge j}z/(4\sqrt\kappa k^{3/2})=\frac z{2\sqrt\kappa}j^{-1/2}$。这只影响数值证据的描述与注 3.3 的说明，不影响任何严格结论；[Z] 仍然有效地证实了相位与 $z$ 无关。

**建议修正：**
- 注 3.3 与 §9 改为「按 $j^{-1/2}$ 衰减（以 $n=N$ 处的 Wronski 匹配为基准时与 $\frac z{2\sqrt{\kappa k_\infty}}(j^{-1/2}-N^{-1/2})$ 相符），这是 $z\mathfrak n_j$ 非振荡对角部分的尾和量级」；
- 范围写作 $4.7\sim8.0\times10^{-3}$、$1.1\sim1.9\times10^{-3}$、$2.2\sim3.7\times10^{-4}$；
- 顺带：[Q] 的「外推的 Wronski 比 $\le3\times10^{-5}$」改为「$\le3.1\times10^{-5}$」；脚本 docstring 的「3-5 minutes」改为与 §9 一致。

### O3BR-02（MINOR）$b^{(r)}$ 与 O1 记号冲突

**位置：** §1.2 O1 条（第 45 行）；定理 E(i) 与证明（第 250、258 行）；注 6.1(a)（第 260 行）。

**问题：**
- O1 (8) 与 §4.5 第 4 步把 $b^{(r)}:=(b_{2j+r})_j$ 定义为 $b|_{\ell^2_r}$，不含 $(-1)^j$，满足 $b=b^{(0)}+b^{(1)}$。
- 本稿按 §1.1 约定，$b^{(r)}:=U_r(b|_{\ell^2_r})=((-1)^jb_{2j+r})_j$。
- §1.2 的「$\mathrm{span}\{b^{(0)},b^{(1)}\}$、$b^{(r)}\notin\mathrm{Dom}(T_0^{(r)})$」用的是 O1 的含义。
- 定理 E(i) 的 $b^{(r)}=(-i)^r\kappa^{(r)}$ 只在本稿含义下成立；按 O1 的含义，链上第 $j$ 项是 $(-1)^j(-i)^r\kappa_{2j+r}$。
- 注 6.1(a) 一句之内两种含义并用：「$\lim\mathcal W(c,b^{(r)})=0$ ……即 $[c^{(r)},\overline{b^{(r)}}]=0$」。

**理由：** 证明本身一致地使用本稿约定（定理 E 证明明写 $b^{(r)}_j=(-1)^jb_{2j+r}$），所以结论无误。但读者把 O1 的 $b^{(r)}$ 代入定理 E(i)，会得到差一个 $(-1)^j$ 的错误式子，而这一换算正是本次记录要求核对的「相位换算」。

**建议修正：** 在 §1.2 与注 6.1(a) 中把 O1 的向量写作 $b|_{\ell^2_r}$（并注明「O1 记作 $b^{(r)}$」）；在定理 E 前加一句「本文件的 $b^{(r)}:=U_r(b|_{\ell^2_r})=((-1)^jb_{2j+r})_j$，与 O1 的 $b^{(r)}=b|_{\ell^2_r}$ 相差 $(-1)^j$」。

### O3BR-03（MINOR）注 6.1(b) 对 CM22-T1.6 重数的转述过宽

**位置：** 注 6.1(b)（第 260 行）「正本征值在 $L^2(\mathbb R)$ 上二重（prolate 本征函数与其 Fourier 像），落在偶扇区的两条链上各一重」。

**问题：**
- 记录原文是「the positive eigenvalues coming from the prolate eigenfunctions of $P_\lambda W_{sa}$ and their Fourier transforms have multiplicity 2」。
- (iv) 中「possibly finitely many exceptions」一句已被记录收窄排除；记录并未断言每个正本征值都是这一类。
- 只有**偶**的 prolate 本征函数 $\psi$ 给出的二维本征空间 $\mathrm{span}\{\psi,\mathcal F\psi\}$ 落在偶扇区，并分裂为 $\psi\pm\mathcal F\psi$，即 $\mathcal F=\pm1$ 两条链上各一维；**奇**的落在奇扇区，不在本稿范围内。

**理由：** 这是对正式记录的转述，属非承重的相容性说明，但量词扩大了。

**建议修正：** 改为「来自 $P_\lambda W_{sa}$ 的 prolate 本征函数及其 Fourier 像的正本征值重数为 2；其中偶 prolate 本征函数对应的二维本征空间在偶扇区分裂为两条链上各一维，奇的属于奇扇区；与 (iii) 的『每链单重』相容」。

### O3BR-04（MINOR）$\theta^{\rm can}=\frac\pi2$ 与 A-CHAIN-BOUNDARY-PHASE 的 $\Theta\equiv\frac\pi2$ 被直接等同

**位置：** §0 第 7 条（第 29 行）「即 A-CHAIN-BOUNDARY-PHASE 的 $\Theta\equiv\frac\pi2$」；猜想 6.2（第 262–264 行）；§10 登记事项（第 410 行）「其『proof needs the limit-circle boundary form』的前一半已由定理 E 给出」。

**问题：**
1. **定义不同。** 记录的 $\Theta$ 由 Prüfer 相位定义：$u=\rho\cos\Psi_M$，$\Psi_M=4\lambda\sqrt{\pi M}+\Theta+\cdots$。本稿的 $\theta^{\rm can}$ 由 $P_n\approx\rho n^{-3/4}\cos(\sqrt{\kappa n}-\theta^{\rm can})$ 定义。两者符号约定相反：若两种读数都成立，则 $\theta^{\rm can}\equiv-\Theta\pmod\pi$。$\frac\pi2$ 对符号不敏感，但猜想 6.2 对一般 $\sigma$ 的值 $(2\sigma+1)\pi/4$ 若与 Prüfer 型读数比较，需要变号。
2. **自相矛盾。** 注 6.1(c) 自己说「Prüfer（WKB）相位 $\Psi_M$ 与 $\Theta^{\rm can}$ 的关系不在本文件内」；记录的 ⚠️ 2026-09-14 也警告「任何替代量都必须重新定标，照搬 $\pi/2$ 会得到无意义的判据」。所以「即」字断言了本稿未证的等同。
3. **相位不同。** 定理 E 给出的是图卡相位或渐近相位下的边界型，不是该 note 所说「in the chain's Prüfer phase」的表达。

**理由：** 猜想 6.2 是 `NUM`、不承重，不影响结论，但这是对正式记录的不精确比对，且进入了拟议的 Z1 登记文字。

**建议修正：**
- §0 与猜想 6.2 改为「与 A-CHAIN-BOUNDARY-PHASE（`NUM`）在 $4\lambda\sqrt{\pi M}$ 规范下的读数 $\Theta\equiv\frac\pi2$ 数值一致（两种相位规范的等同本文件未证；按记录 $u=\rho\cos\Psi$ 的约定，对应关系为 $\theta^{\rm can}\equiv-\Theta\pmod\pi$）」；
- Z1 一句改为「定理 E 以图卡／渐近相位（而非 Prüfer 相位）给出该 note 所需边界型表达的严格形式」。

### O3BR-05（MINOR）对 O2、O3U 的引用位置不精确

**位置：** §1.2 O2 条（第 44 行）与输入表 O2 行（第 67 行）；定理 C(a) 证明（第 148 行）；定理 C(b) 第 3 步（第 160 行）与定理 D2(iv) 证明（第 212 行）；输入表与「只经 O1」的列举（第 5、66–74 行）。

**问题：**
1. **步骤列举。** §1.2 与输入表只列「O2 定理 A 证明第 2–4 步（(14)(15)(17)）」，但定理 C(a) 实际使用第 1–4 步，包括 O2 (11)(12)(13)，经 O3U 第 1 步的 (10) 进入。它还使用 O2 第 5 步（以及 O3U 定理 A″(ii) 证明）中的 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$ 与 $M^{(3)}_j=\mathcal K_{j+1}^{-1}M_j\mathcal K_j$。定理 C(a) 证明自己写的是「第 1–4 步」，与 §1.2 不一致。
2. **Wronski 量的适用点。** 「由 O2 引理 7.1 的证明，$\mathfrak W_n(P,Q)=1$」：O2 原文只在 $z=i$ 写出。本稿在 $z=0$（定理 C(b) 第 3 步）与 $z=\mu$（D2(iv)）使用。推广是一行验证（$\mathfrak W_0=A_0(P_0Q_1-P_1Q_0)=1$，第 $j\ge1$ 行给常值性），但应写明。
3. **行列式出处。** (K3) 的「$\det V_\infty=-2i\sqrt{k_\infty}$（O3U §5 定理 A″ 的陈述）」：$V_\infty$ 在陈述中，行列式在证明第 4 步（O3U 第 235 行）。
4. **遗漏的清单条目。** 引理 7.1(f) 经 O1 用到 CLASSIC-HermiteOscillator（$\{h_n\}$ 为规范正交基，$c_n>0$），而「只经 O1 进入」的列举未提它（它在 excerpts JSON 中）。

**理由：** 被引内容在实质上都正确，属引用精度问题。

**建议修正：** 按上述四点改正出处与列举。

### O3BR-06（MINOR）§8 与 §0 第 8 条的否定性或「严格」措辞过强

**位置：** 推论 8.1(b)（第 367 行）「但没有带渐近意义的边界值」；§0 第 8 条（第 31 行）「只有 $(\mathrm S_{\mathcal P,\sigma})$ 时只有标架图卡」；§8.2 末段（第 378 行）「严格说明的是：所缺输入为 (M1)+(M2)（或 (M3) 加理由）」。

**问题：**
- 前两处读起来像「不存在」的断言，实际只是本稿不提供。
- 第三处把 (M1)–(M4) 的必要性说成「严格说明」，但本稿并未证明这些输入是必要的。严格成立的只有两点：渐近数据不选延拓（命题 D3(c)），以及满足 (M1) 的任一向量经引理 D4 给出唯一的、与 $\Gamma$ 交换的延拓（充分性）。

**理由：** 量词或断言强度超出了已证内容；不影响任何定理。

**建议修正：**
- 改为「本文件不给出带渐近意义的边界值」「本文件只给出标架图卡」；
- §8.2 改为「严格成立的是命题 D3(c) 与引理 D4（(M1) 的充分性）；(M1)–(M4) 是对所缺输入的准确描述，不是被证明的必要条件」。

### O3BR-07（MINOR）§10 障碍记录未逐项满足替代路线库 §8 模板

**位置：** §10（第 401–405 行）。

**问题：** `route-c/route-c-alternatives.md` §8 模板对每条路线要求六项：关键引理、输入、损失、是否换对象、已检验到哪步、下一步。缺项如下：

| 路线 | 缺项 |
|---|---|
| audit_three | 下一步 |
| audit_six | 是否换对象、已检验到哪步、下一步 |
| audit_two | 关键引理、输入、损失、是否换对象、已检验到哪步 |
| (M1) | 损失、下一步 |
| 猜想 6.2 渐近传递 | 损失、是否换对象、已检验到哪步 |

此外，「障碍类型及证据强度」一栏没有按模板的「严格／条件／数值／猜测」分类显式标注；O3U §10 的先例是逐项写全的。

**理由：** 属模板完整性问题。

**建议修正：** 逐项补全。例如 audit_two：关键引理为注 5.2、命题 D1(i)；输入为每链 $(1,1)$；损失为无渐近意义、标架相差 $GL(2,\mathbb R)$；不换对象；已完成参数化；下一步见正文。

### O3BR-08（可选）[Q][B] 证据的精度说明

**位置：** §9 表 [Q]、[B] 行（第 393–394 行）；Q-CONTROL（第 101 行）。

**内容：**
1. **[Q] 残差受参考值精度限制。** [Q] 的相位残差 $-1.8\times10^{-6}\ldots-3.7\times10^{-5}$ 同号，且随 $|\mu|$ 增大。按 $d\theta/d\mu\approx0.025\sim0.029$ 换算，对应 $\Delta\mu\approx+6\times10^{-5}\ldots+1.5\times10^{-3}$。复核人独立求根（脚本 3，$N=2.1\times10^6$，三级 Richardson）也得到同号、同量级的偏移 $+1.6\times10^{-4}\ldots+1.9\times10^{-3}$（相对 $\le7\times10^{-6}$）。这与参考本征值的计算精度一致：CM22-NUM-ZERO-NOT-EIGENVALUE 的验证为 $6\times10^{-6}$ 相对；CM22-NUM-LOWLYING 只给三位小数。所以阳性对照的残差由参考输入的精度决定，不是理论或外推的问题。
2. **[B] $\sigma=3.7$ 的模偏差是方法伪影。** [B] 在 $\sigma=3.7$ 的模偏差 $1.6\times10^{-3}$ 来自作者的方法：复核人用自 $j=1$ 起算的解加 Plücker 组合（脚本 5b），同一 $(\lambda,\sigma)$ 下模的相对差只有 $6.7\times10^{-5}/3.0\times10^{-5}$；相位残差 $\pm3.6\times10^{-5}$ 与作者的 $\pm2.5\times10^{-5}$ 同量级。

**建议：** 在 §9 写明这两点，并把 [Q] 的残差同时以 $\mu$ 为单位给出。不影响任何结论。

## 6. 认可的已证范围与未证范围

### 认可的已证范围

均为本地严格结论，复核后可记 reviewed；正式 audit_twenty_seven 不变。

1. **定理 C 及其配套。** 在设定 (L) 下，对一切 $\sigma>0$、$\lambda>0$、$r\in\{0,1\}$：
   - 可容许图卡存在（由 O3U 定理 A″ 的构造在 $\mathfrak u=0$ 时给出）；
   - Levinson 型渐近 (3) 成立，相位与 $z$ 无关；
   - 边界值映射是线性双射，有实性与共轭性；
   - 跨 $z$ 的 Wronski 极限 (4) 成立，$w_*=2\sqrt{\kappa k_\infty}$；
   - 引理 3.2、引理 3.4（阿基米德显式图卡，$\Theta_n=\sqrt{\kappa n}+\Theta_\infty+O(n^{-1/2})$）与推论 3.5（振幅律，图卡相位）成立。

   设定 (L) 即 (H1′)–(H4′)、$e^{\rm sm}\equiv0$、$C_\pi^2<2\pi\lambda^2$，含阿基米德 σ 链、O3U 推论 7.3 的多谱线代理链与推论 7.2(b) 的交错链。
2. **命题 D1。** 边界值、Plücker 关系、核与满射、边界辛型 (9)，以及与 O1 推论 D 的规范换算。
3. **定理 D2。** $U(2)$ 参数化；与 $\Gamma$ 交换者为 $U(1)^2$（对角 $\mathsf U$）；(11)；Hilbert–Schmidt 预解；谱单重，本征向量为 $P(\mu)$。
4. **注 5.2。** 在实标架图卡下，D2(ii)–(iv) 对一切实的极限圆 Jacobi 链成立，含 $c_*\eta<\frac14$ 的链与条件式实际链；不带渐近意义。
5. **命题 D3。** 渐近相位只差常数，参数平移，「渐近数据（相位只定到常数、振幅归一、$w_*$）不选延拓」；$T_0^{(r)}$ 不下有界；阿基米德链不上有界。
6. **引理 D4 与定理 E。** 由一个向量选延拓；$\mathcal P=\varnothing$、$\sigma=\frac12$ 时 O1 的 $T_{sa}=T^{(0)}_{\theta^{sa}_0}\oplus T^{(1)}_{\theta^{sa}_1}$，并有量子化条件 $\lim\mathfrak W_n(P^{(r)}(\mu),\kappa^{(r)})=0$（参数只定义到渐近相位的常数平移）。
7. **引理 7.1–7.3 与命题 F。** Laguerre 字典 $V_\sigma$（$V_{1/2}=\iota\circ V$）；Hankel 变换与 $\Gamma$ 的识别；$b_\sigma\in\mathrm{Dom}\,T_{\max}$；逐链 $⟦a_\sigma,b_\sigma|_{\ell^2_r}⟧=\lambda^{2\sigma}$；$\mathcal P=\varnothing$、一切 $\sigma>0$ 的良定义选择 $T_{sa}(\sigma)$，即与 $\Gamma$ 交换且定义域含 $V_\sigma^*\mathbf 1_{(0,\lambda]}$ 的唯一自伴延拓，且 $T_{sa}(\frac12)$ 等于 O1 的 $T_{sa}$。
8. **推论 8.1。** `THM-COND`，以 $(\mathrm S^0_{\mathcal P,\sigma})$ 或 $(\mathrm S_{\mathcal P,\sigma})$ 为显式输入。

### 未证范围（稿件如实列出，复核同意）

- 猜想 6.2（`NUM`，复核人的独立复测也支持，但未证）；
- $\eta>0$ 时的 Levinson 渐近与带渐近意义的边界值；
- 临界情形 $C_\pi^2=2\pi\lambda^2$；无穷谱线；
- 输入 $(\mathrm S_{\mathcal P,\sigma})$ 与 $(\mathrm S^0_{\mathcal P,\sigma})$ 本身；
- $\mathcal P\ne\varnothing$ 时的明确选择（(M1)–(M4)）；
- $\sigma\ne\frac12$ 时 $T_{sa}(\sigma)$ 的任何刻画（CM22-T1.6(iii) 型唯一性），以及它与任何几何或半局部构造的对应；
- 图卡相位与 Prüfer（WKB）相位 $\Psi_M$ 的关系；UNVER-DISCRETE-WKB-ERROR 的 (a)(b)；
- 调制链上 $T_0$ 是否上有界（未声称；不影响「不使用 Friedrichs」）；
- 原截断 $E_NWE_N$ 的行为（O4）。

O3 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

**处置建议：** 七条 MINOR 都是文字、引用、证据描述层面的修正，不需改动任何定理陈述或证明。按惯例，处置后做一次增量复核即可。

## 7. 复核人文件清单（`/home/user/work/o3b-review/reviewer-scratch/`）

| 文件 | sha256 |
|---|---|
| route-c-o3-lcbd-check.py（作者脚本的原样副本） | 951f119e33167f7803358227363cb29d81249ecc2185c423899e01c8ad9a7ae2 |
| rerun-route-c-o3-lcbd-check.out.txt（复跑输出，与库内逐字节一致） | 607dd275294ad86743c9d987caae5cb5725e0d3ea32e72eaefa7854c5fd69e42 |
| check_prior.py ／ check_prior.out.txt | b109aa0fab383f40709f81b573eb4066c7cd7598d666a3f976ec9b02bd2d23d8 ／ 2c098a161ee6f84a278f94a3b44fa68c11209d78d233cbc22745a36c0e5a860f |
| check_inputs.py ／ check_inputs.out.txt | e43d5a75de4dffeb797e061886ace857eb668e7d13f4a60e21c3e231020aa096 ／ f35c44e837ff12350d0b1d8a0f4c29846d85e443ea1bc0b37fb9a5e333d03f69 |
| indep1_chain_wronskian.py ／ .out.txt | 2daa4164da654e42d09621e2a33b7868a192e1f6360554c459a4a74db431685b ／ c941ccf9fed44e9f306c4376f5344b1988704b3aa4927c23ac4a0b746134d0b3 |
| indep2_laguerre_propF.py ／ .out.txt | 7b080b5e89e62f19874dddb9a928a6387248b4706f507f42b828f6c1afbbc762 ／ ed4a95b2522941e613fcf0390a5a9c509154aa81b32b06753331e47526799b60 |
| indep3_quantization.py ／ .out.txt | 4bed95b1bc5f5a616f3cee687eeada3bb8590d112a7417398b3af22df13ef399 ／ 7858b79cee48f8a01f902f44eb76c63df8e3c003332676c67afa6946b4eb9d20 |
| indep4_complex_z.py ／ .out.txt | aee695dc24acd8d391ffbd2a8f60d0c63f75dab85407b68420ffffea3ddfd091 ／ 72dea9ea32bdb5d58912a053c06e91babd1d993cd41c2cd16e0aedcaed4f7b3f |
| indep5_conj62.py ／ .out.txt | 308158ee7ed6b92d28c111e4b8400f6d3d039ca16098ac7717e6a05c382863b6 ／ 4508da12236a81b4eaf6f7f180985d1b9d43f55c7ba2eb25eab3050a5f450b41 |
| indep5b_conj62_sigma37.py ／ .out.txt | 6d0b26a08f72401dfea3177dffad2902deb2b432e33eb64b7b989812e56f3550 ／ 0fc3f8e2211b91334d0290155f6134631f89eca3c28910aca24e3c2d6ce38bde |

全部脚本以 `python3 -I` 运行，只读取 `full-review/` 下的文件（`check_*`），其余脚本不读任何文件。
