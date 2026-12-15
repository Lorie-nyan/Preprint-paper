---
rev: 10
route: A
area: semilocal
records: [A-CHAIN-IS-CCM24-27, A-CM22-EIGVEC-IS-POLYSOL, A-DEFICIENCY-NUM, A-JACOBI-RESONANCE, A-TAIL-FLOOR, A-THM31-PHASE, A-WEAK-SONIN-PHASE, UNVER-LIMIT-CIRCLE-EXTENSION]
supersedes: []
outcome: PARTIAL
summary: 候选在谱图像里是 Jacobi 链，阿基米德链逐项等于 CCM24 (27)（`A-CHAIN-IS-CCM24-27`）；$a^{\mathsf V}_n-a^\infty_n$ 的 $\sqrt n$-振荡是猜测（`A-JACOBI-RESONANCE`；数值 `A-RESONANCE-SPECTRUM`），若成立则不能走扰动论；CM22 的负本征向量是链的多项式解（`A-CM22-EIGVEC-IS-POLYSOL`）；截断判据无效（`A-TAIL-FLOOR`），改为极限圆边界相位判据（`A-WEAK-SONIN-PHASE`，前提 `UNVER-LIMIT-CIRCLE-EXTENSION`），弱形式仍开放，障碍定量化；档案定理 3.1(ii) 的相位转录有误（`A-THM31-PHASE`）；亏量的数值 `A-DEFICIENCY-NUM`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：谱模型字典、双奇偶 Jacobi 链与亏指数判据；CM22 负本征向量的链多项式解精确刻画；截断统计量的 N^-1/4 下限与二次型发散；无穷远边界相位条件与半局部数据精度障碍 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# B1.4(iii)→(ii)：半局部候选的自伴延拓与 Sonin 约束的弱形式

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-CHAIN-IS-CCM24-27` `THM`
> - `A-CM22-EIGVEC-IS-POLYSOL` `THM`
> - `A-DEFICIENCY-NUM` `NUM`
> - `A-JACOBI-RESONANCE` `CONJ`
> - `A-TAIL-FLOOR` `THM`
> - `A-THM31-PHASE` `THM`
> - `A-WEAK-SONIN-PHASE` `THM-COND`；前提 `UNVER-LIMIT-CIRCLE-EXTENSION` `OPEN`
> - `UNVER-LIMIT-CIRCLE-EXTENSION` `OPEN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §5.5：灵敏度的符号记反了：$t(-39.0)-t(-40.0)=-0.1505$，即 $dt/d\mu\approx-0.15$（`route-a/legacy/attempts/semilocal/sonin-weak-form--boundary-phase.py`）。相位一致到 $\Delta\mu\approx0.02$ 的读数只用它的绝对值，不受影响。
> - 正文（含表格与列表）中为下列记录所标的状态：这些记录的现行状态与正文所标不同，以此为准：`A-NV-NONLOCAL` `NUM`（正文写作 `THM-CA`）。
> - §3 引理 3.1 的边界项（「$\to+\infty$」）与其后「后果」一段中 (E) 的读法：边界项的符号记反了。§0 的链 $J_{n,n+1}=-a_{2n}a_{2n+1}\approx-4n^2$，尾 $c_n\approx(-1)^nn^{-3/4}A(n)$ 给 $c_Mc_{M+1}\approx-M^{-3/2}A(M)A(M+1)$，所以边界项 $-J_{M,M+1}c_Mc_{M+1}\approx-4M^{1/2}\lvert A(M)\rvert^2$：它只压低 $q$，在 $\lvert A(M)\rvert$ 不趋于零处趋于 $-\infty$，不会趋于 $+\infty$。截断二次型照样不收敛于 $\langle g,c\rangle$，但符号检验是单边的：边界项只会把正号压成负号，不会造出正号，所以负号不带信息，正号也不是边界项造成的。数值核对（`route-a/legacy/attempts/semilocal/sonin-weak-form--tail-floor-sign.py`）：阿基米德偶链上单位范数的多项式解（$\mu=-39.383383$ 等五个值，$10^3\le M<10^6$），$b_M=-J_{M,M+1}u_Mu_{M+1}$ 下探到 $-6.8\sqrt M$ 至 $-9.4\sqrt M$，最大值不超过 $+1.7$ 且随 $M$ 下降（$M\ge10^5$ 上不超过 $+0.19$），与 $-4M^{1/2}\lvert A(M)\rvert^2$ 的偏差在 $M\ge10^5$ 上不到其幅度的 $0.3\%$。因此「半局部 $5/13,8/28,9/44$ 个正方向是边界项的噪声」这一解释不成立；这些正方向也不当作 Sonin 信息读：(E) 的检验向量 $\theta_{\mathsf V}(f_i)$ 是控制组有限截断矩阵负本征向量的像，不是 Sonin 向量。(N1′) 的撤回不变（控制组的「$0$ 个正方向」仍是循环论证）。记录见 `A-TAIL-FLOOR` `THM`（结论只对满足尾律的向量陈述；链本征向量满足尾律，阿基米德链由 `A-PR-ARCHIMEDEAN-WKB` `THM-COND` 与数值，半局部链只有数值）。
> - CLAIM (iii) 的「其频率集恰是 $\{\Omega_\gamma=4\arctan\gamma-\pi:\gamma\in\Gamma_+\}$」与 §4.2 定理 4.2 的求和范围及推导第 (1) 步：求和范围过宽：选择规则（`A-CLOSURE-DEFECT` `NUM`）下 $C_\gamma\ne0$ 的只是一小部分 $\gamma$——单素数只有 $\gamma=p$（另有 $O(1)$ 阶的谐波 $2\Omega_p$，`A-RESONANCE-SPECTRUM` `NUM`），两素数是 $\mathrm{sf}(\Gamma_+)$ 加最佳有理逼近列 $p^a/q^b\to1$。推导第 (1) 步取的扰动 $\lvert L_{\mathsf V,f}\rvert^2=1/T$ 的支撑是全部 $\Gamma_+$，承载 $d_n$ 的却是 $T=\lvert m_{\mathsf V}\rvert^2$（支撑 $\mathrm{sf}(\Gamma_+)$；`A-TWO-CYCLIC-VECTORS`、`A-TAIL-DET-IDENTITY`）；频率律 $\Omega_\gamma=4\arctan\gamma-\pi$ 本身不受影响。现行陈述见 `A-JACOBI-RESONANCE` `CONJ` 的 note。
> - CLAIM (d) 的「判定需要半局部链系数到 $n\sim10^5$–$10^6$」与 §5.7 的可行替代 (α)、(β)：(α) 不存在：半局部链有禁带，阿基米德的带边渐近不是它的零阶近似，边界相位的加速不传递（`A-SEMILOCAL-HAS-BANDS` `NUM`；`BLOCKED-A-SEMILOCAL-PR`）。替代的 Floquet 块转移亦判否：真链上没有可用块长，且有一条与块长无关的拍（`A-FLOQUET-NO-BLOCK`、`A-FLOQUET-BEAT-FLOOR`；`BLOCKED-A-FLOQUET-BLOCK`）。(β) 同样要半局部链的渐近。B1.4(ii) 因此改判为「需要新工具」：要绕开，必须换掉「共同边界相位」这个可观测量本身（`A-WEAK-SONIN-PHASE` 的 note）。
> - §5.4 命题 5.6：结论要加一个非退化条件。证明给出的是 $\theta_{\mathsf V}\xi_j$ 的边界值 $\beta(c):=([c,v]_\infty,[c,w]_\infty)$ 趋向 $J_t$ 的那条线：$\beta(e_j)$ 在线上（(H\*)），$\beta(f_j)\to0$（有限维上连续）。$t(\theta_{\mathsf V}\xi_j)$ 是 $\beta$ 两个分量之比，所以「$t(\theta_{\mathsf V}\xi_j)\to t$」只在 $\beta(\theta_{\mathsf V}\xi_j)$ 不趋于零的子列上成立；(H\*)(H\*\*) 并不排除 $\beta(e_j)\to0$（例如 $e_j$ 趋近 $\mathrm{Dom}(J_{\min})$），那时比值是两个趋零量之比，可以趋于任何值。记录已按这一形式陈述：`A-WEAK-SONIN-PHASE` `THM-COND`。

**承接** `route-a/legacy/attempts/semilocal/moments-and-integrality.md`（B1.4(i) 强形式已判否：`A-NV-NONLOCAL`、`A-NO-COMMUTATION`）。本文做 (iii)（$J^{\mathsf V,\pm}$ 的亏指数与自伴延拓）与 (ii)（弱形式：某个自伴延拓的负谱子空间是否与 $\mathcal{So}_\lambda(X_{\mathsf V},\alpha)$ 至多差有限维）。

⚠️ **一手来源**：`history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` CCM24 节（行 6420–7045）：(P3)(P5)(P6)(P10)–(P13)、定理 1（命题 4.1/4.2）、定理 3.1、命题 3.3/3.5（式 (27)(28)）、定理 4.1、命题 4.6/4.7、定理 4.6、命题 2.4（式 (12)(13)）；CM22 节：定理 1.6、引理 2.1／推论 2.2、边界条件 (17)(18)（经 `route-a/legacy/attempts/uv/eigenvector-collision-refuted.md` 的转录与 ODE 机器，其本征值为 `NUM`）。CCMq24 不用。
**脚本与输出**（全部在本目录）：`route-a/legacy/attempts/semilocal/sonin-weak-form--numerics.py`（A–C）、`route-a/legacy/attempts/semilocal/sonin-weak-form--numerics-1b.py`（B′ C′；存 `B1.4-a_n-3000.npy`）、`route-a/legacy/attempts/semilocal/sonin-weak-form--numerics-ii.py`（D E）、`route-a/legacy/attempts/semilocal/sonin-weak-form--numerics-iii.py`（$\rho^{(N)}$）、`route-a/legacy/attempts/semilocal/sonin-weak-form--numerics-iv.py`（ODE 本征函数 vs 链解；Gibbs 定标）、`route-a/legacy/attempts/semilocal/sonin-weak-form--numerics-v.py`（边界相位，$N=10^6$）、`route-a/legacy/attempts/semilocal/sonin-weak-form--numerics-vi.py`（传输 Sonin 向量的边界相位）；输出 `route-a/legacy/attempts/semilocal/sonin-weak-form.out.txt`、`route-a/legacy/attempts/semilocal/sonin-weak-form--1b.out.txt`、`route-a/legacy/attempts/semilocal/sonin-weak-form--ii.out.txt`、`route-a/legacy/attempts/semilocal/sonin-weak-form--iii.out.txt`、`route-a/legacy/attempts/semilocal/sonin-weak-form--iv.out.txt`、`route-a/legacy/attempts/semilocal/sonin-weak-form--v.out.txt`、`route-a/legacy/attempts/semilocal/sonin-weak-form--vi.out.txt`。

---

## CLAIM（终稿）

**(iii)** 半局部候选 $\omega_{\mathsf V}=-\mathsf G^2+\lambda_{\rm a}^2N_{\mathsf V}+c_\lambda$（$\lambda_{\rm a}^2=8\pi\lambda^2$，$c_\lambda=2\pi\lambda^2-\tfrac14$，`CCM24-ALG-N`）在每个宇称扇区上是一条 Jacobi 链 $J^{\mathsf V,\pm}$，亏指数 $(d,d)$、$d\in\{0,1\}$（引理 2）。阿基米德链 $d=1$（`S-HERMITE-DEFICIENCY`），且其 $H^+$ 链**逐项等于** CCM24 式 (27)（引理 5.1）。**半局部情形 $d$ 不能由扰动论继承**：$d_n:=a^{\mathsf V}_n-a^\infty_n$ 不是 $O(1/n)$ 而是振幅 $\asymp\sqrt n$ 的振荡，其频率集恰是 $\{\Omega_\gamma=4\arctan\gamma-\pi:\gamma\in\Gamma_+\}$（定理 4.2，`CONJ`＋四位有效数字的数值支持）。两条半局部链在 $n\le10^3$ 上与阿基米德链同样是极限圆（包络指数 $\kappa\approx-\tfrac34$；命题 4.3，`NUM`）。**无证明。**

**(ii)** 弱形式**没有被判定**，但本文件把问题放到了正确的位置上：
(a) 谱图像字典（引理 1）与 CM22 本征向量的链刻画（定理 5.2，`THM`）：CM22 典范延拓 $W_{sa}$ 的负本征向量**恰是**阿基米德链在其本征值处的多项式解；数值到 $10^{-12}$，并且这些本征值在链上的无穷远边界参数相同到 $10^{-3}$（命题 5.5，`NUM`）。
(b) **本文件先前设计的三条可跑判据 (N1′)(N2′)(N2″) 全部无效**（引理 3.1、3.2，`THM`；定标 §5.3，`NUM`）：链解的 $\ell^2$ 尾 $|u_n|\asymp n^{-3/4}$ 使任何截断型统计量有 $\asymp N^{-1/4}$ 的下限（Gibbs），截断二次型发散如 $M^{1/2}$；控制组在精确 Sonin 本征值处的截断统计量（$0.11$）反而**大于**一般点（$0.04$）。§5.3 撤回 (D)(E)(iii) 三组数值的原读法。
(c) 正确的必要条件是**极限圆理论的边界相位条件**（命题 5.6，`THM-COND`，前提 (H\*)(H\*\*) 见 §5.4）；工具在控制组上验证有效（(a)），但半局部链系数只能算到 $n\lesssim10^3$，边界参数的误差 $\pm0.1$–$0.3$（§5.6 定标），传输 Sonin 向量 $\theta_{\mathsf V}(\xi_j)$ 的相位在该误差内**与「共同相位」相容**（`NUM`，不结论）。
(d) 上一稿「预期弱形式对 CCM24 候选也不成立」**撤回**：它的依据是 (D)，而 (D) 的半局部残差 $0.32$ 由 $E_{\mathsf V}$ 的压缩结构解释（引理 1.3(ii)），与 Sonin 无关。**B1.4(ii) 维持 `OPEN`**，障碍是定量的：判定需要半局部链系数到 $n\sim10^5$–$10^6$（§5.7）。

## HYP

- **H1** `CCM24-T1-S4`（`THM`）：$U_{\mathsf V}\eta_{\mathsf V}(f)=\prod_{p\in\mathsf V_f}L_p(\tfrac12-is)\,Uf$；$F_{\mathsf V}\eta_{\mathsf V}=\eta_{\mathsf V}F_{e_{\mathbb R}}$；$U_{\mathsf V}\xi_{\mathsf V}=L_{\mathsf V}(s):=\prod_{v\in\mathsf V}L_v(\tfrac12-is)$（常数略）；$(\mathsf G,\xi_{\mathsf V})$ 偶，$\mathsf G\leftrightarrow$ 乘以 $s$；$w_{\mathsf V}\eta_{\mathsf V}(f)(u)=u^{1/2}\sum_{\gamma\in\Gamma_+\cap\mathbb Z}f(\gamma u)$（式 (45)(46)）。
- **H2** 命题 4.6(ii)、4.7（`THM`）：$U_{\mathsf V}\theta_{\mathsf V}(f)=m_{\mathsf V}(s)\,Uf$，$m_{\mathsf V}(s):=\prod_{p\in\mathsf V_f}(1-p^{-1/2-is})$；$F_{\mathsf V}\theta_{\mathsf V}=\theta_{\mathsf V}F_{e_{\mathbb R}}$；$\langle\theta_{\mathsf V}f\mid\eta_{\mathsf V}g\rangle=\langle f\mid g\rangle$。
- **H3** `CCM24-T4.6`（`THM`）：$\theta_{\mathsf V}:\mathcal{So}_\lambda(\mathbb R,e_\infty)\to\mathcal{So}_\lambda(X_{\mathsf V},\alpha)$ 是拓扑同构（满射）。
- **H4** `CCM24-P2.4`（`THM`）：$\omega=-D^2+\lambda_{\rm a}^2N$ 在 $\mathcal H^\pm$ 上的 Jacobi 矩阵 (12)(13)；`CCM24-ALG-N`：$W_\lambda=-S^2+8\pi\lambda^2N+2\pi\lambda^2-\tfrac14$，$N$ 为正交多项式基的**全指标**（$P_n\mapsto n$，$=h_{2n}$ 的半指标）。
- **H5** `S-HERMITE-DEFICIENCY`（`THM`）：阿基米德链亏指数每链 $(1,1)$。
- **H6** 标准结果（不重证）：Jacobi 矩阵亏指数 $\le1$，$=1$ 当且仅当多项式解 $u_n(z)$ 对某个（等价地每个）非实 $z$ 平方可和；$(1,1)$ 时（极限圆，LC）自伴延拓 $\{J_t\}_{t\in\mathbb R\cup\{\infty\}}$ 是一参数族，每个实 $\mu$ 恰是**一个** $J_t$ 的本征值，本征向量为多项式解 $u(\mu)$；$c\in\mathrm{Dom}(J_{\max})$ 与 $\mu_0$ 处实解 $z$ 的边界形式 $[c,z]_n:=J_{n,n+1}(c_{n+1}z_n-c_nz_{n+1})$ 收敛，$\mathrm{Dom}(J_t)=\{c:[c,z_t]_\infty=0\}$，$\mathrm{Dom}(J_{\max})=\mathrm{Dom}(J_t)\oplus\mathbb C\phi_0$。
- **H7**（数值）$a^{\mathsf V}_n$ 由带权多项式 $\tilde p_n=p_n|L_{\mathsf V}|$ 的离散 Stieltjes 递推（longdouble）算出，节点：复合 Gauss–Legendre（$n\le2000$）或均匀网格 $h=0.05$（FFT 用）；权在 $|\Im s|<\tfrac12$ 解析，梯形／GL 误差 $\lesssim e^{-2\pi\cdot0.5/h}$；控制组与 $\sqrt{(n+\tfrac12)(n+1)}$ 相对误差 $2\times10^{-15}$（$n<2000$）。
- **H8** CM22 边界条件（档案行 6017–6060 的转录，见 E2 文件 §1）：$W'^{sa}_+$ 是 $W=\partial(x^2-\lambda^2)\partial+(2\pi\lambda)^2x^2$ 在 $(\lambda,\infty)$ 上带 (17) $p\xi'\to0$（$x\to\lambda^+$）与 (18) $x^2(\theta\xi'-\theta'\xi)\to0$（$\theta=\sin(2\pi\lambda x)/x$）的自伴延拓（`CM22-WPRIME-PLUS`）；其本征值 $\mu_1..\mu_5=-39.383383,-94.281165,-152.570089,-214.007552,-278.402747$ 为 `NUM`（E2，经 $\chi_0(4\pi)$ 核对到 $6\times10^{-6}$）。
- **H9**（标准）Freud 型权 $e^{-2Q}$、$Q(s)=\pi|s|/4$ 的 Mhaskar–Rakhmanov–Saff 数为 $2n$，正交多项式在 $[-2n,2n]$ 上的 Plancherel–Rotach 型渐近，Ullman 密度 $v_1(x)=\frac1\pi\log\frac{1+\sqrt{1-x^2}}{|x|}$。

## DEP

| 记录 | 状态 | 用于 |
|---|---|---|
| `CCM24-T1-S4`、`CCM24-T4.6`、`CCM24-P4.5`、`CCM24-P2.4`、`CCM24-ALG-N`、`CCM24-ALG` | `THM` | 引理 1、2、5.1 |
| `S-HERMITE-DEFICIENCY`、`S-FINITESECTION-FLOW` | `THM`／`NUM` | 控制组；「截断长度就是延拓相位」 |
| `CM22-T1.6`、`CM22-L1.1`、`CM22-C2.2`、`CM22-COMMUTE`、`CM22-WPRIME-PLUS` | `THM` | 定理 5.2、命题 5.4 |
| `CM22-NUM-ZERO-NOT-EIGENVALUE`（E2 的 ODE 机器与本征值） | `NUM` | 命题 5.5、§5.6（只作数值输入） |
| `A-MOMENTS-LATTICE`、`A-NV-NONLOCAL`、`A-NO-COMMUTATION` | `THM`／`THM-CA`／`THM-COND` | 前置 |
| `CCM24-GAP-ANS` | `OPEN` | 被判定对象 |

非 `THM` 输入：定理 5.2、引理 3.1/3.2、命题 5.4 只用 `THM` 输入；命题 5.5、§4、§5.3、§5.6 的数值结论各自标 `NUM`；命题 5.6 标 `THM-COND`（前提 (H\*)(H\*\*)）。**不使用 `A-LOCAL-N-IS-MP`（`CONJ`）。**

---

## 0. 记号

同前文。$\lambda=\sqrt2$（`SPEC-TWO` 只作簿记；本文一切结论对 $\lambda>0$ 一般成立处均注明）。$\lambda_{\rm a}^2:=8\pi\lambda^2$，$c_\lambda:=2\pi\lambda^2-\tfrac14$；$L_{\mathsf V,f}(s):=\prod_{p\in\mathsf V_f}(1-p^{-1/2+is})^{-1}$；$m_{\mathsf V}(s):=\prod_p(1-p^{-1/2-is})=1/\overline{L_{\mathsf V,f}}$，~~$\prod_p(1+p^{-1/2})^{-1}\le|m_{\mathsf V}|\le\prod_p(1-p^{-1/2})^{-1}$（$p=2$：$[0.29,3.41]$~~——**不是**小扰动，但有界可逆）。
> ⛔ **勘误（`shared/legacy/attempts/dependency-audit.md` §10 缺陷 2）**：上面划去的界**写错了对象**。正确的是 $\prod_p(1-p^{-1/2})\le|m_{\mathsf V}|\le\prod_p(1+p^{-1/2})$，$p=2$ 时 $[0.2929,1.7071]$（数值复核）；划去的**公式**是 $|L_{\mathsf V,f}|$ 的界（$p=2$：$[0.5858,3.4142]$，与 `05-MECHANISMS` M11 第 3 条一致），而划去的**数值** $[0.29,3.41]$ 把 $|m_{\mathsf V}|$ 的下界与 $|L_{\mathsf V,f}|$ 的上界拼在一起，两者都不是。**结论「有界可逆、不是小扰动」不变，本文其余部分不受影响。**$e_k:=P^{\mathsf V}_kL_{\mathsf V}$（$P^{\mathsf V}_k$ 为 $dm_{\mathsf V}=|L_{\mathsf V}|^2ds$ 的正交归一多项式，首项系数正）；$\mathcal H^+=\overline{\mathrm{span}}\{e_{2n}\}$，$\mathcal H^-=\overline{\mathrm{span}}\{e_{2n+1}\}$。链（H4 加常数）：
$$J^{\mathsf V,+}_{n,n}=-a_{2n}^2-a_{2n-1}^2+2n\lambda_{\rm a}^2+c_\lambda,\quad J^{\mathsf V,+}_{n,n+1}=-a_{2n}a_{2n+1};\qquad J^{\mathsf V,-}_{n,n}=-a_{2n}^2-a_{2n+1}^2+(2n+1)\lambda_{\rm a}^2+c_\lambda,\quad J^{\mathsf V,-}_{n,n+1}=-a_{2n+1}a_{2n+2}.$$
$h_m$：$-h''+(2\pi x)^2h=2\pi(2m+1)h$ 的归一化 Hermite 函数（(P5)）。$\xi_j$：$W'^{sa}_+$ 在 $\mu_j$ 处的本征函数（H8），以 $0$ 延拓到 $[0,\lambda)$、偶延拓到 $\mathbb R$。

---

## 1. 引理 1（谱图像字典）`THM`

在 $U_{\mathsf V}:L^2(X_{\mathsf V})^{K_{\mathsf V}}\xrightarrow{\sim}L^2(\mathbb R,ds)$ 下：

| 对象 | 谱图像 |
|---|---|
| $\mathsf G$ | 乘以 $s$ |
| $\xi_{\mathsf V}$；$e_k=P^{\mathsf V}_k(\mathsf G)\xi_{\mathsf V}$ | $L_{\mathsf V}(s)$；$P^{\mathsf V}_k(s)L_{\mathsf V}(s)$（正交归一基） |
| $N_{\mathsf V}$ | $\sum_kk\,|e_k\rangle\langle e_k|$ |
| $\eta_{\mathsf V}(f)$、$\theta_{\mathsf V}(f)$ | $L_{\mathsf V,f}\cdot Uf$、$m_{\mathsf V}\cdot Uf$ |
| $F_{\mathsf V}$ | $e_k\mapsto(-1)^ke_k$ |
| $\mathcal{So}_\lambda(X_{\mathsf V},\alpha)$ | $m_{\mathsf V}\cdot U\bigl(\mathcal{So}_\lambda(\mathbb R,e_\infty)\bigr)$ |
| $\mathcal{So}_\lambda(X_{\mathsf V},\alpha)^\perp$ | $L_{\mathsf V,f}\cdot U\bigl(\mathcal{So}_\lambda(\mathbb R,e_\infty)^\perp\bigr)=\overline{\eta_{\mathsf V}(P_\lambda L^2+\widehat P_\lambda L^2)}$ |
| 模图像 $w_{\mathsf V}$ | $\phi\mapsto\Psi_\phi(u)=\frac1{2\pi}\int\phi(s)u^{is}ds$；$P^{\mathsf V}_\lambda=\mathbf 1_{u\le\lambda}$ |

**证明**。前五行是 H1、H2 与 $F_{e_{\mathbb R}}h_0=h_0$、$F\mathsf GF^{-1}=-\mathsf G$（故 $F_{\mathsf V}e_k=\eta_{\mathsf V}(P^{\mathsf V}_k(-\mathsf G)h_0)=(-1)^ke_k$，$P_k$ 有宇称 $k$）。Sonin 行：H3 给 $\theta_{\mathsf V}$ 是到 $\mathcal{So}_\lambda(X_{\mathsf V},\alpha)$ 的满射，H2 给它的谱图像是乘以 $m_{\mathsf V}$。正交补行：由 H2 的对偶 $\langle\theta f\mid\eta g\rangle=\langle f\mid g\rangle$，$\theta_{\mathsf V}(f)\perp\eta_{\mathsf V}(g)\iff f\perp g$；又 $\eta_{\mathsf V}(P_\lambda L^2)=P^{\mathsf V}_\lambda L^2$ 精确成立（$\subset$ 是 H3 的证明成分；$\supset$：$\eta_{\mathsf V}$ 在模图像中是 $E_{\mathsf V}$，其逆是有限 Möbius 和 $E_{\mathsf V}^{-1}\phi(u)=\sum_{d\mid P_{\mathsf V}}\mu(d)d^{-1/2}\phi(du)$——乘子 $\prod_p(1-p^{-1/2+is})=\sum_d\mu(d)d^{-1/2+is}$ 与 $F_\mu(\phi(d\,\cdot))=d^{is}F_\mu\phi$——它把支在 $u\le\lambda$ 的函数送到支在 $u\le\lambda$ 的函数）；$\widehat P$ 同理（H1 的 $F_{\mathsf V}\eta_{\mathsf V}=\eta_{\mathsf V}F$）。模图像行：(P10) 的 $w_{\mathsf V}$ 幺正到 $L^2(C_{\mathsf V})$，$K_{\mathsf V}$-不变部分是 $L^2(\mathbb R_+^\times,d^*u)$，$U_{\mathsf V}=F_\mu\circ w_{\mathsf V}$ 是其上的 Mellin 变换，(P12) 的 Sonin 条件按模 $|x|_{\mathsf V}<\lambda$ 表述。∎

**推论 1.1**（Sonin 判据，模图像）：$v=\sum_jv_je_j\in\mathcal{So}_\lambda(X_{\mathsf V},\alpha)$ 当且仅当
$$\Psi^{\rm ev}_v(u):=\sum_mv_{2m}\psi_{2m}(u)=0\ \text{与}\ \Psi^{\rm odd}_v(u):=\sum_mv_{2m+1}\psi_{2m+1}(u)=0\quad(0<u\le\lambda),$$
其中 $\psi_j:=w_{\mathsf V}(e_j)=\frac1{2\pi}\int P^{\mathsf V}_j(s)L_{\mathsf V}(s)u^{is}ds$。（证：$v\in\mathcal{So}\iff\mathbf 1_{u\le\lambda}w_{\mathsf V}v=0$ 且 $\mathbf 1_{u\le\lambda}w_{\mathsf V}F_{\mathsf V}v=0$；$F_{\mathsf V}$ 按 $(-1)^j$ 作用，两式相加减即得。）由 H3 这与「$\Psi_{v/m_{\mathsf V}}$ 在 $(0,\lambda]$ 为零」等价——两者互推是显式的：$1/m_{\mathsf V}=\sum_{m\in\langle\mathsf V_f\rangle}m^{-1/2}m^{-is}$ 给 $\Psi_{v/m}(u)=\sum_mm^{-1/2}\Psi_v(u/m)$（伸缩到更小的 $u$，保持在 $(0,\lambda]$ 为零），反向是 Möbius 和。∎

**注 1.2（定理 3.1(ii) 的相位；档案转录的一处不一致）**。档案把 CCM24 定理 3.1(ii) 记为 $U(h_{2n})=(-1)^nP_nU(h_0)$，同时把命题 3.3 记为「$S$ 的上对角元 $\alpha_n=\tfrac i2\sqrt{(2n+1)(2n+2)}$」。两者不能同时按字面成立：$V$ 幺正、$P_n$ 实、$VSV^*=s$ 实对称，则 $\langle h_{2n+2},Sh_{2n}\rangle=\langle Vh_{2n+2},sVh_{2n}\rangle$ 必为实数，而直接计算 $S=-\tfrac i2(a^2-a^{\dagger2})$（$a=\tfrac1{\sqrt2}(y+\partial_y)$，$y=\sqrt{2\pi}x$）给 $\langle h_{m+2},Sh_m\rangle=\tfrac i2\sqrt{(m+1)(m+2)}$，纯虚。故 $U(h_{2n})=\epsilon_nP_nU(h_0)$ 的相位满足 $\epsilon_{n+1}\bar\epsilon_n=\pm i$，即 $\epsilon_n=(\pm i)^n$；直接算 $U(h_2)\propto(4z-1)L_\infty$、$z=\tfrac14-\tfrac{is}2$，得 $U(h_2)\propto-2is\,L_\infty$，确认 $\epsilon_1$ 纯虚。命题 3.3 的「在基 $\{P_n\}$ 中」应读作「在基 $\{h_{2n}\}$ 中」。**对本文的后果**：在 $\mathcal H^+$ 上 $\epsilon_{2n}=(-1)^n$，于是链向量 $v=\sum v_ne_{2n}$ 的模图像是
$$\Psi_v(u)=c\,u^{1/2}\sum_n(-1)^nv_n\,h_{4n}(u)\qquad(\mathsf V_f=\emptyset,\ c>0),$$
不是 $c\,u^{1/2}\sum v_nh_{4n}$。式 (12) 本身对此不敏感（$(-1)^n$ 是对角幺正），但**任何把链向量翻译回 $x$-图像的计算都敏感**；定理 5.2 的数值核对（$c_{4n}=(-1)^nu_n$ 到 $10^{-12}$）就是这一相位的直接证据。已登记 `theorem_forty_three`。

**引理 1.3（模图像的两条结构性事实）**。(i) $\mathsf V_f=\emptyset$：$\psi_{2n}=(-1)^nc\,u^{1/2}h_{4n}$，$\|\Psi_v\|^2_{L^2(d^*u)}=c^2\int_0^\infty|\sum(-1)^nv_nh_{4n}|^2dx$；$\mathcal{So}\cap\mathcal H^+=\{\phi\in L^2(\mathbb R)^{\rm ev}:\hat\phi=\phi,\ \phi|_{[-\lambda,\lambda]}=0\}$。(ii) 一般 $\mathsf V$：$\psi^{\mathsf V}_{2n}=E_{\mathsf V}(\phi^{\mathsf V}_{2n})$，$\phi^{\mathsf V}_{2n}:=$ $P^{\mathsf V}_{2n}L_\infty$ 的逆 Mellin $=u^{1/2}P^{\mathsf V}_{2n}(S)h_0\in u^{1/2}\mathrm{span}\{h_{4k}:k\le n\}$，即 $\Psi^{\mathsf V}_v(u)=u^{1/2}\sum_{m\in\langle\mathsf V_f\rangle}\Phi_v(mu)$，$\Phi_v$ 为偶 Schwartz 函数的 $\ell^2$-极限。**压缩效应**：$\Phi(mu)$ 在 $L^2(du)$ 中权重 $1/m$、支撑压缩 $m$ 倍；若 $\Phi$ 的质量分布在 $|x|\lesssim R$，则 $\Psi_v$ 落入 $u\le\lambda$ 的质量比约为 $\sum_m m^{-1}\min(1,m\lambda/R)/\sum_mm^{-1}$，对 $\mathsf V_f=\{2\}$、$R\approx16$（$n\approx200$ 的模）约 $0.24$，即 $r\approx0.5$。（证：(i) 是 H1 与 (P5)(P6) 加注 1.2；(ii) 是 H1 的 $w_{\mathsf V}\eta_{\mathsf V}=E_{\mathsf V}$ 与 $L_{\mathsf V,f}=\sum_mm^{-1/2+is}$。）∎

## 2. 引理 2（Jacobi 链与亏指数的判据）`THM`

(a) $\omega_{\mathsf V}$ 在 $\mathcal D_0=\mathrm{span}\{e_k\}$ 上对称，与 $F_{\mathsf V}$ 交换，在 $\mathcal H^\pm$ 上是 §0 的 Jacobi 矩阵 $J^{\mathsf V,\pm}$（$sP^{\mathsf V}_n=a_nP_{n+1}+a_{n-1}P_{n-1}$）。
(b) 每链亏指数 $d^\pm\in\{0,1\}$；$d^\pm=1\iff\sum_n|u^\pm_n(i)|^2<\infty$（H6）。
(c) $d^\pm=1$ 时自伴延拓是一参数族 $\{J^{\mathsf V,\pm}_t\}$，任两者预解式差秩一，谱离散、双向无界（对角元 $\sim-8n^2$）且交错。
(d) **稳定性失效**：若 $a^{\mathsf V}_n-a^\infty_n\ne O(1/n)$，则 $J^{\mathsf V,\pm}-J^{\infty,\pm}$ 无界；且即便它的元只有 $O(n)$，它也**不**相对 $J^{\infty,\pm}$ 有界（Jordan-箱临界：$J^\infty$ 的符号 $-8n^2-8n^2\cos\vartheta$ 在 $\vartheta=\pi$ 消失；取 $u_n=(-1)^n\phi(n/M)$ 得 $\|J^\infty u\|=O(\|\phi\|)$ 而 $\|Nu\|\asymp M\|\phi\|$）。故 $d^\pm$ 不能由 Kato 型稳定性从阿基米德情形继承，必须从 $a^{\mathsf V}_n$ 的渐近判定。
(e) **控制组的显式链**（引理 5.1）：$a^\infty_k=\sqrt{(k+\tfrac12)(k+1)}$ 代入 §0 得 $J^{\infty,+}_{n,n}=-8n^2-2n-\tfrac34+2\pi\lambda^2(8n+1)$、$J^{\infty,+}_{n,n+1}=-\tfrac14\sqrt{(4n+1)(4n+2)(4n+3)(4n+4)}$——逐项等于 CCM24 命题 3.5 式 (27)（次对角差一个由 $(-1)^n$ 实现的幺正等价）；奇链同理对 (28)。

（证明：(a)(b)(c) 是 H4、H6 的直接应用；(d) 反例向量如上；(e) 直接计算：$a_{2n}^2+a_{2n-1}^2=(4n^2+3n+\tfrac12)+(4n^2-n)=8n^2+2n+\tfrac12$，加 $2n\lambda_{\rm a}^2+c_\lambda=16\pi\lambda^2n+2\pi\lambda^2-\tfrac14$。∎）

## 3. 引理 3（弱形式的必要条件；先前可跑形式的失效）

设 $J_t$ 是某个自伴延拓，$\mathcal N_t$ 其负谱子空间，$E^t_-$ 相应投影。若 $\mathcal N_t\doteq\mathcal{So}_\lambda(X_{\mathsf V},\alpha)$（相等至多差有限维），则
- **(N2)** $J_t$ 的负本征向量 $u(\mu_k)$ 满足：$\|(1-\Pi_{\mathcal{So}})u(\mu_k)\|\to0$（$k\to\infty$），其中 $\Pi_{\mathcal{So}}$ 为 Sonin 投影；等价地 $\Pi_{\mathcal{So}}-E^t_-$ 是有限秩算子。
- **(N1)**（修正后的表述）对 $v\in\mathcal{So}\cap\mathrm{Dom}(J_t)$ 的一个有限余维子空间，$\langle J_tv\mid v\rangle\le0$。

证：(N2) 可通约 $\iff$ 投影之差有限秩（$P_M-P_N=P_{M\ominus M\cap N}-P_{N\ominus M\cap N}$），有限秩算子把弱零序列送到范数零序列。(N1) 由 $\mathcal{So}\cap\mathcal N_t$ 有限余维。∎

上一稿给了三条「可跑形式」：(N1′) 二次型 $q$ 在截断的近似 Sonin 向量上的符号；(N2′) 有限截断 $J_M$ 的负本征向量在 $u\le\lambda$ 上的质量比 $r$；(N2″) 多项式解 $u(\mu)$ 截断到 $N$ 项后的质量比 $\rho^{(N)}(\mu)$。**三条全部无效**，原因如下。

**引理 3.1（截断二次型发散）`THM`**。设 $c\in\mathrm{Dom}(J_{\max})$，$g:=J_{\max}c$，$c^{(M)}$ 为截断。则
$$q(c^{(M)}):=\sum_{n,m\le M}J_{nm}c_nc_m=\sum_{n\le M}g_nc_n-J_{M,M+1}c_Mc_{M+1}.$$
对任何具有一般 $\ell^2$-尾 $c_n\approx(-1)^nn^{-3/4}A(n)$（$A$ 缓变、不恒零）的向量，边界项 $-J_{M,M+1}c_Mc_{M+1}\approx4M^2\cdot M^{-3/2}|A(M)|^2=4M^{1/2}|A(M)|^2\to+\infty$。因此 $q(c^{(M)})$ 不收敛于 $\langle g,c\rangle$，而是发散到 $+\infty$——**对 $J_t$ 自己的本征向量也是如此**。（证：逐项。∎）
后果：(N1′) 撤回。(E) 中控制组「$0$ 个正方向」是循环论证（所用 $f_i$ 是同一截断矩阵的精确本征向量，无尾）；半局部 $5/13,8/28,9/44$ 个正方向是边界项的噪声，不是关于 Sonin 的信息。所有链的本征向量都在 $\mathrm{Dom}(J_{\max})$ 而不在 $\sum n^2|c_n|^2<\infty$ 之内：$q$ 在 Sonin 向量上**只能经算子定义**。

**引理 3.2（截断统计量的尾下限）`THM`**。设 $\Psi=w(c)$，$\tau_N:=\|c_{>N}\|^2/\|c\|^2$。任何形如 $\rho^{(N)}:=\|\mathbf 1_{u\le\lambda}w(c^{(N)})\|/\|w(c)\|$ 的统计量满足 $|\rho^{(N)}-\rho|\le\sqrt{\tau_N}$，其中 $\rho:=\|\mathbf 1_{u\le\lambda}\Psi\|/\|\Psi\|$ 是真值；这是最优阶：若 $\Psi$ 在 $u=\lambda$ 有跳跃（Sonin 本征向量恰如此，命题 5.4），则 $w(c^{(N)})-\Psi$ 的质量集中在 $u=\lambda$ 两侧宽 $O(N^{-1/2})$ 的 Gibbs 区，约各半，故 $\rho^{(N)}\asymp\sqrt{\tau_N/2}$ 即使 $\rho=0$。链解的 $|c_n|\asymp n^{-3/4}$ 给 $\tau_N\asymp N^{-1/2}$，**下限 $\asymp N^{-1/4}$**。（证：限制是压缩，第一句；第二句是跳跃函数 Hermite 展开的 Gibbs 现象：$h_{4n}$ 在 $x\approx\lambda$ 的局部波数 $\sqrt{2\pi(8n+1)}$，截断在 $4N$ 阶的 Gibbs 区宽 $\asymp N^{-1/2}$、高 $O(1)$。∎）
后果：(N2′)(N2″) 无法分辨「$\rho=0$」与「$\rho\approx0.1$」；§5.3 的定标显示它们在实际范围内甚至**反向**。

## 4. (iii) 的结果

### 4.1 阿基米德链的精确性与一次已更正的失误 `NUM`
控制组 Stieltjes 与 $a^\infty_n=\sqrt{(n+\tfrac12)(n+1)}$ 相对误差 $1.8\times10^{-15}$（$n<2000$，带权多项式、longdouble、$L=2.6n_{\max}+80$）。**失误记录**：第一版取 $L=1.4n_{\max}$，$n>150$ 后误差达 $20\%$；原因是权 $e^{-\pi|s|/2}$ 的 MRS 数是 $2n$（H9），$p_n$ 的有效支撑是 $[-2n,2n]$，与直觉「$\Gamma$ 因子衰减快」相反。第二版改用 scipy `roots_legendre` 复合面板（numpy `leggauss` 在阶 $>100$ 不可靠），第三版改为带权多项式递推（消除 $p_n$ 与 $w$ 各自的溢出／下溢）。

### 4.2 定理（$d_n=a^{\mathsf V}_n-a^\infty_n$ 的共振律）`CONJ`，数值支持到四位有效数字
对 $\mathsf V_f$ 有限、$\Gamma_+=\{$分子分母素因子都在 $\mathsf V_f$ 的正有理数 $\}$：
$$d_n=\sqrt n\sum_{\gamma\in\Gamma_+,\ \gamma>1}C_\gamma\cos(\Omega_\gamma n+\varphi_\gamma)+O(1),\qquad\Omega_\gamma=4\arctan\gamma-\pi\in(0,\pi).$$
**推导（启发式，两步）**。(1) 权的扰动是 $|L_{\mathsf V,f}|^2=\prod_p|1-p^{-1/2+is}|^{-2}=\sum_{\gamma\in\Gamma_+}b_\gamma\cos(s\log\gamma)$（$b_1=\zeta_{\mathsf V}(1)$，$b_\gamma>0$），频率恰是 $\log\gamma$。(2) 一阶扰动 $\delta\log a_n=\tfrac12\int\epsilon(s)(p_{n+1}^2-p_n^2)\,dm$ 与 Plancherel–Rotach 相位 $2\theta_n(s)$（H9：$\theta_n(s)\approx n\pi\int_{s/2n}^1v_1$，故 $\theta_n'(s)=-\tfrac\pi2v_1(s/2n)=-\tfrac12\log\frac{1+\sqrt{1-x^2}}{|x|}$，$x=s/2n$）对 $e^{is\log\gamma}$ 做驻相：$2\theta_n'(s)+\log\gamma=0\iff\frac{1+\sqrt{1-x^2}}{x}=\gamma\iff x=x_\gamma:=\frac{2\gamma}{\gamma^2+1}$，即 $s=\pm2nx_\gamma$；驻相点的总相位是 $2\theta_n+s\log\gamma=n[\pi-2I(x_\gamma)+2x_\gamma\log\gamma]$，$I(x):=\int_0^x\log\frac{1+\sqrt{1-t^2}}{t}dt$、$I(1)=\tfrac\pi2$；由恒等式 $I(x)=x\log\frac{1+\sqrt{1-x^2}}{x}+\arcsin x$ 与 $\arcsin x_\gamma=2\arctan(1/\gamma)$ 得 $n[\pi-4\arctan(1/\gamma)]=n[4\arctan\gamma-\pi]=n\,\Omega_\gamma$，不需折叠。（脚本 脚本 -1b 用的是等价形式 $\pi+2I-2x_\gamma\log\gamma\equiv-\Omega_\gamma\pmod{2\pi}$，再折到 $[0,\pi]$。）驻相宽度 $\asymp\sqrt n$、被积函数 $\asymp1/n$，给 $\delta\log a_n\asymp n^{-1/2}$，即 $d_n\asymp\sqrt n$。（一阶扰动在 $\epsilon=2p^{-1/2}$ 处不小，故振幅律与常数 $C_\gamma$ 只作 `NUM`；频率律是运动学的。）
**数值**（$n\le2000$，脚本 -1b）：$\{2\}$：$\max|d_n|/\sqrt n$ 在 $[100,300],[300,1000],[1000,2000]$ 上 $=0.678,0.667,0.660$；主频 $1.2870$，预测 $\Omega_2=4\arctan2-\pi=1.2870$；用预测频率（不调频）的最小二乘残差 rms $0.75$ 对 rms$(d)=15.3$，$C_2=0.650$。$\{3\}$：$0.508,0.503,0.501$；主频 $1.8546=\Omega_3$；残差 $0.33$ 对 $11.7$，$C_3=0.498$。$\{2,3\}$：四个主频 $1.2870,1.8546,2.4810,0.7896$ 对 $\Omega_2,\Omega_3,\Omega_6=2.4809,\Omega_{3/2}=0.7895$（$\gamma=6,\tfrac32$ 来自交叉项 $2^{is}3^{\pm is}$）；恒等式 $\Omega_2+\Omega_3=\pi$（$\arctan2+\arctan3=\tfrac{3\pi}4$）在数据中成立到 $10^{-4}$。
**这不是本文的目标，但它是 (iii) 不能走扰动论的定量原因**（引理 2(d)），也是 B1.3「闭合缺陷 $\delta^{\mathsf V}_n$ 的多项式拟合」的判否：$d_n$ 无多项式渐近。

### 4.3 命题（亏指数的数值判定）`NUM`
(J-i)u=0 的多项式解的包络指数 $\kappa$（对振荡取滑动最大）：阿基米德链用精确 $a_n$ 到 $n=2\times10^6$：$\kappa=-0.7497,-0.7480,-0.7494$（$H^+$；十倍区间 $[10^3,10^4],[10^4,10^5],[10^5,10^6]$）、$-0.7480,-0.7500,-0.7501$（$H^-$）；$\sum|u_n|^2$ 收敛（$H^+$：$1.6068,1.6641,1.6821,1.6878\times10^7$ 于 $n=10^3,10^4,10^5,2\times10^6$）——与 `S-HERMITE-DEFICIENCY` 一致，且给出精确指数 $-\tfrac34$（$\ell^2$ 尾 $\sum_{n>N}\asymp N^{-1/2}$，引理 3.2 的输入）。半局部链（$a^{\mathsf V}_n$ 到 $n<2000$，链长 $999$）：$[400,999]$ 上 $\kappa=-0.764/-0.752$（$\{2\}$，$H^\pm$）、$-0.759/-0.769$（$\{3\}$）、$-0.790/-0.754$（$\{2,3\}$）；同区间控制组 $-0.773/-0.771$。**结论**：在可及范围内两条半局部链与阿基米德链同型，极限圆（$d=1$），$\sqrt n$-振荡的 $d_n$ 没有改变尾指数。**不是证明**：证明需要振荡扰动对 Jordan-箱离散 WKB 的二阶平均效应，本文不做；`S-FINITESECTION-FLOW` 的「截断长度＝延拓相位」在半局部链上同样成立（§5.3 的 (D) 数据随 $M$ 单调，与相位缓慢旋转相容）。

## 5. (ii) 的结果

### 5.1 引理（链恒等式）`THM`
$J^{\infty,+}$ 逐项等于 CCM24 (27)，$J^{\infty,-}$ 逐项等于 (28)（引理 2(e)）。故本文的链**就是** CM22 的 $W_\lambda$ 在 Hermite 基 $\{h_{4n}\}$、$\{h_{4n+2}\}$ 上的矩阵（相差对角幺正 $(-1)^n$，注 1.2）。∎

### 5.2 定理（CM22 的负本征向量是链的多项式解）`THM`
设 $J_{\min}$ 为 $W_\lambda$ 在有限 Hermite 和上的闭包（四条链之和），$J_{\max}=J_{\min}^*$（逐坐标作用）。则 (i) $J_{\min}\subset W_{sa}\subset J_{\max}$；(ii) $W_{sa}$ 的每个本征向量 $\xi$（本征值 $\mu$）分解为 $F$-宇称分量后，每个非零分量是相应链在 $\mu$ 处的多项式解（$u_0=1$，$u_{-1}=0$）的倍数；负本征值单重（`CM22-T1.6`），故 $\xi$ 本身落在某一条链上。
**证明**。(i) $W_{sa}$ 与 $P_\lambda$ 交换（`CM22-T1.6`），故 $h_m\in\mathrm{Dom}(W_{sa})$ 当且仅当 $P_\lambda h_m$ 与 $(1-P_\lambda)h_m$ 都在定义域内；在 $(\lambda,\infty)$ 上定义域由 (17)(18) 刻画（`CM22-WPRIME-PLUS`、H8），$h_m$ 光滑且 Gauss 衰减，$p h_m'\to0$ 于 $\lambda^+$、$x^2(\theta h_m'-\theta'h_m)\to0$ 于 $\infty$，两条件平凡成立；$[-\lambda,\lambda]$ 上 $W$ 的限制是有界光滑函数上的正算子（`CM22-WPRIME-PLUS`），$h_m$ 在其定义域内。于是 $W_{sa}h_m=Wh_m$（分段微分表达式，$h_m$ 跨 $\pm\lambda$ 光滑），$J_{\min}\subset W_{sa}$；取伴随得 $W_{sa}=W_{sa}^*\subset J_{\min}^*=J_{\max}$。(ii) $\xi\in\ker(J_{\max}-\mu)$，即 $\xi$ 的坐标满足三项递推；$J_{\max}$ 与 $F$ 交换（$F$ 在 $e_k$ 上对角），分量各自满足递推；每条链上 $\ker(J_{\max}-\mu)$ 由多项式解张成（H6）。∎
**数值核对**（脚本 -iv）：用 H8 的 ODE 解 $\xi_j$ 算 Hermite 系数 $c_m=2\int_\lambda^\infty\xi_jh_m$：$\mu_1,\mu_3,\mu_5$ 的 $c_{4n+2}$ 与 $\mu_2,\mu_4$ 的 $c_{4n}$ 为 $10^{-3}$ 量级以下（$F$-宇称交错），非零子列与链多项式解满足 $c_{4n}=(-1)^nu_n(\mu_j)$，相对偏差 $10^{-12}$–$10^{-9}$（$n\le150$）。这同时是 H8 的 (17)(18) 转录、E2 本征值、链常数 $c_\lambda$ 与注 1.2 相位的联合核对。`NUM`。

### 5.3 截断型判据的定标与撤回 `NUM`
- **(N2″)**（脚本 -iii，$N=1000$，$\mu\in[-3998,-2]$ 步长 $2$）：控制组 $\rho^{(N)}$ 的极小 $0.039$、中位 $0.051$，18 个「伪极小」（$-64.5,-192.0,-334.3,\dots$）**都不在** CM22 本征值处；在精确 Sonin 本征值处 $\rho^{(N)}(\mu_1,\mu_3,\mu_5)=0.1145,0.1129,0.1076$，且随 $N=125,250,500,1000$ 几乎不降（$0.139\to0.115$）——正是引理 3.2 的 Gibbs 下限（尾占比 $0.054$，$\sqrt{\tau/2}=0.16$ 同阶）。半局部：$\{2\}$ 极小 $0.317$、中位 $0.347$；$\{3\}$ $0.319/0.365$；$\{2,3\}$ $0.384/0.446$；链长 $250\to1000$ 变化 $\le0.03$。**这些数字不含 Sonin 信息**：真 Sonin 本征值处该统计量是 $0.11$ 而非极小。
- **(N2′)**（脚本 -ii，Dirichlet 截断 $M=30..200$，最低十个负本征向量）：控制组 $r=0.074\to0.013$（$\asymp M^{-0.9}$），$\{2\}$：$0.51\to0.32$，$\{3\}$：$0.52\to0.32$，比值 $7\to25$。**读法更正**：截断矩阵最低本征向量是链末端 $n\approx M$ 的边缘态、本征值 $|\mu|\approx8M^2$（Gershgorin），其模图像是指标 $\sim4M$ 的高 Hermite 模，落入 $[0,\lambda]$ 的比例 $\asymp\lambda/\sqrt M\asymp|\mu|^{-1/4}$——控制组的下降是平凡的；半局部的 $0.32$ 由引理 1.3(ii) 的 $E_{\mathsf V}$ 压缩解释（估计 $0.5$，同阶）。两者都与 Sonin 无关。
- **(N1′)**：引理 3.1，撤回；控制组结果循环。
- **上一稿的预期「弱形式也不成立」撤回**：其唯一依据是 (N2′) 的比值 $25$。

### 5.4 边界相位：正确的必要条件
**定义**。链 $J$ 极限圆。固定 $\mu_0=0$ 处两个实解 $v$（多项式解）、$w$（在 $n_0$ 处播种、只用尾部：$w_{n_0}=0,w_{n_0+1}=1$）；对 $c\in\mathrm{Dom}(J_{\max})$ 令 $t(c):=\lim_n[c,v]_n/[c,w]_n$（H6 保证极限存在；$t$ 依赖于 $(v,w)$ 的规范，但**相等关系**不依赖）。$J_t:=\{c\in\mathrm{Dom}(J_{\max}):t(c)=t\}$ 上的限制是全部自伴延拓（$t\in\mathbb R\cup\{\infty\}$）。对多项式解 $c=u(\mu)$：$[u(\mu),v]_n=\mu\sum_{k\le n}u_kv_k$，收敛速率 $O(|\mu|\,n^{-1/2})$。

**命题 5.4（控制组：Sonin $\iff$ 纯跳跃）`THM`**。$\mu<0$，$\phi=w(u(\mu))$ 为 $\mathcal H^+$ 链多项式解的 $x$-图像。下列等价：(a) $\phi\in\mathcal{So}$；(b) $\phi|_{(0,\lambda)}=0$；(c) $\phi$ 在 $\lambda^+$ 无对数奇性。且此时 $\phi(\lambda^+)\ne0$（跳跃）。
证：(a)⟺(b) 由 $\hat\phi=\phi$（$\mathcal H^+$）。$\mathrm{Dom}(J_{\max})=\mathrm{Dom}(W_{\max})$（定理 5.2 (i) 的论证），而 $\phi\in\mathrm{Dom}(W_{\max})$ 迫使 $\lambda$ 两侧的对数系数相等：$\phi\sim b_\pm\log|x-\lambda|$ 给 $(\lambda^2-x^2)\phi'\to-2\lambda b_\pm$，其导数含 $-2\lambda(b_+-b_-)\delta_\lambda$，在 $L^2$ 中当且仅当 $b_+=b_-$（跳跃本身无害：$(\lambda^2-x^2)[\phi]\delta_\lambda=0$）。(b)⟹$b_-=0$⟹$b_+=0$⟹(c)。(c)⟹$b_-=0$；$(0,\lambda)$ 上的偶解在 $\mu<0$ 时必有 $b_-\ne0$（否则 $\mu$ 是区间 prolate 算子——正算子，$\langle W\phi,\phi\rangle=\int(\lambda^2-x^2)|\phi'|^2+(2\pi\lambda x)^2|\phi|^2>0$——的本征值），故内部振幅 $A=0$，(b)。跳跃：正则解在 $\lambda$ 解析，$\phi(\lambda)=0$ 与正则性一起迫使 $\phi\equiv0$（Frobenius 指数 $0,0$）。∎
推论：CM22 延拓在 $\mathcal H^+$ 上的边界参数 $t^*_+$ 是「纯跳跃相位」——$h_{4n}$-系数在 $n\to\infty$ 的振荡相位由 $\lambda$ 处奇性的类型（跳跃 vs 对数，二者 Fourier 变换相差 $i\,\mathrm{sgn}k$，即 $90^\circ$）决定；$t^*$ 原则上可由阶跃函数的 Hermite 渐近独立算出（本文未做）。

**命题 5.6（弱形式 ⟹ 共同边界相位）`THM-COND`**。设 $J^{\mathsf V}_t$ 满足弱形式，$\mathcal F$ 为有限维差额，$E_-:=E^t_-$。前提：**(H\*)** $E_-\cap\mathrm{Dom}(J_{\max})\subset\mathrm{Dom}(J_t)$（等价：亏向量 $\phi_0$ 的正谱部分不在 $\mathrm{Dom}(J_t)$ 内）；**(H\*\*)** $\mathcal F\subset\mathrm{Dom}(J_{\max})$，且 $\theta_{\mathsf V}(\xi_j)\in\mathrm{Dom}(J^{\mathsf V}_{\max})$。则 $t(\theta_{\mathsf V}\xi_j)\to t$（$j\to\infty$）。
证：$\theta_{\mathsf V}\xi_j=e_j+f_j$，$e_j\in E_-\cap\mathcal{So}$，$f_j\in\mathcal F$；$\{\theta_{\mathsf V}\xi_j\}$ 是 $\mathcal{So}_{\mathsf V}$ 的 Riesz 基（H3）而 $\{\xi_j\}$ 正交，故弱零，$\|f_j\|\to0$；边界形式在有限维 $\mathcal F$ 上是线性泛函，连续，$[f_j,\cdot]_\infty\to0$；$e_j\in E_-\cap\mathrm{Dom}(J_{\max})\subset\mathrm{Dom}(J_t)$（H\*），$[e_j,z_t]_\infty=0$。∎
注：没有 (H\*) 结论可以失败于一维的例外方向；(H\*) 对 CM22 延拓在控制组上与命题 5.5 的数据相容。两条前提是精确陈述，登记在 `A-WEAK-SONIN-PHASE` 的 note 中，**不是** `NUM`。

### 5.5 命题（控制组的边界相位）`NUM`
（脚本 -v 与其 Richardson 版本，$N=2\times10^6$，$n_0=10^4$，规范 $v=u(0)$、$w$ 尾播种并按 $[n_0,n_0+2000]$ 上振幅归一。）以 $t_N$ 记在 $[0.9N,N]$ 上平均的比值，Richardson $2t_N-t_{N/4}$（$N^{-1/2}$ 律）：
- $\mathcal H^+$：$\mu_1,\mu_3,\mu_5$ 给 $-2.4856,-2.4848,-2.4827$（原始 $t_N$：$-2.493,-2.515,-2.539$）；一般点 $\mu=-64.5,-100,-192$：$-1.044,-0.249,-0.812$。
- $\mathcal H^-$：$\mu_2,\mu_4$ 给 $-0.9140,-0.9129$；一般点：$+2.244,-0.396,+5.54$。
$t(\mu)$ 对 $\mu$ 的灵敏度约 $0.15$ 每单位 $\mu$（$t(-39.0)-t(-40.0)=0.15$），故三个 CM22 本征值的相位一致到 $\Delta\mu\approx0.02$，与它们的 $10^{-6}$ 精度相容，且 Richardson 后一致性随 $N$ 改善。**这是定理 5.2 之外的第二个独立核对**（用到无穷远，而 5.2 的数值只到 $n=150$）；也说明 (H\*) 在控制组不与数据冲突。⚠️ 第一版取 $w$ 为 $n=0$ 处播种的第二解，结果 $t(\mu)\equiv9.635989$ 对一切 $\mu$——因为经过禁区后 $w\propto v$ 到 $10^{-7}$，比值退化；这是一次已更正的规范失误，记在此处以免重犯。

### 5.6 半局部：传输 Sonin 向量的边界相位 `NUM`（不结论）
（脚本 -vi：$\xi_j$ 的 Mellin 变换经零填充 FFT（$d\tau=5\times10^{-5}$，$2.5\times10^6$ 点，$s$ 步长 $h=0.05$），链系数 $C_n=\int m_{\mathsf V}U\xi_j\,\overline{e^{\mathsf V}_{2n}}\,ds$ 到 $n<1000$，边界参数按 §5.4 但只能在 $N\le1000$ 处估计。）
- **管线核对**：$\mathsf V_f=\emptyset$ 时 $C_n$ 与链多项式解 $u_n(\mu_j)$ 的相对偏差 $4$–$6\times10^{-4}$（两条链、五个 $j$）；Mellin 归一（Plancherel）到 $2\times10^{-3}$；(18) 的 $\beta/\alpha$ 在 $[300,400]$ 上 $3$–$7\times10^{-2}$（$X=400$ 处的 $O(1/X)$ 尾）。
- **定标（同一管线、控制组、$N=1000$）**：$\mathcal H^+$ 的 $\mu_1,\mu_3,\mu_5$：$t_N=1.138,1.219,1.363$，Richardson $1.129,1.157,1.082$；$\mathcal H^-$ 的 $\mu_2,\mu_4$：$t_N=0.529,0.782$，Richardson $0.454,0.544$。真值相同，故**此精度下的误差为 $\pm0.1$（Richardson）至 $\pm0.25$（原始）**，且偏差随 $|\mu|$ 单调（$O(|\mu|N^{-1/2})$）。
- **半局部**（同规范）：$\mathcal H^+$：$\{2\}$：$t_N=1.196,1.606,2.382$，Richardson $1.251,1.368,(0.345)$；$\{3\}$：$t_N=0.709,0.574,0.287$，Richardson $0.770,0.778,(1.362)$。$\mathcal H^-$：$\{2\}$：$t_N=-0.577,-0.444$，Richardson $-0.595,-0.580$；$\{3\}$：$t_N=0.969,1.235$，Richardson $0.803,0.852$。括号内为 Richardson 不稳定者（$t_{N/4}$ 远离渐近区）。
- **读法**：凡 Richardson 稳定处，同一链上不同 $j$ 的值之差（$0.12$、$0.008$、$0.015$、$0.05$）与控制组自身的散布（$0.08$、$0.09$）同阶——**与「共同相位」相容，也与差 $\lesssim0.2$ 的不同相位相容**。传输向量的递推残差 $0.93$–$0.96$（它们不是任何 $\mu$ 的本征向量，符合预期），尾 $|C_n|^2n^{3/2}$ 在末 100 项近常数（$n^{-3/4}$ 型尾，与 (H\*\*) 相容但不证明它）。**不能结论。**

### 5.7 障碍的定量形式与下一步
边界形式的收敛是 $O(|\mu|N^{-1/2})$（多项式解）或 $O(\|g_{>N}\|N^{-1/4})$（一般 $\mathrm{Dom}(J_{\max})$ 向量）；要把相位判到 $\pm0.01$ 需 $N\gtrsim10^5$。半局部链系数目前由 $O(N\cdot S)$、$S\asymp4N$ 的离散 Stieltjes 得到，$N=10^5$ 是 $10^{11}$ 次 longdouble 运算——不可行；`A-MOMENTS-LATTICE` 的精确矩走修正 Chebyshev 算法则病态（需 $O(N)$ 位精度）。**可行的替代**：(α) 半局部链的 Plancherel–Rotach 渐近（含 $\sqrt n$-调制，定理 4.2 的逆问题）——有了它，边界形式可解析加速；(β) 投影判据 (N2)：$\|(1-E^t_-)\theta_{\mathsf V}\xi_j\|$ 只用 $\ell^2$ 内积（绝对收敛，无 Gibbs），但需要 $J^{\mathsf V}_t$ 的本征值即 $t_{\mathsf V}(\mu)$，同样受 (α) 制约。**在 (α) 之前 B1.4(ii) 不可判。**

## 6. 结果汇总

| 编号 | 陈述 | 状态 | 记录 |
|---|---|---|---|
| 引理 1、1.3 | 谱图像字典；模图像与 $E_{\mathsf V}$ 压缩 | `THM` | （并入 `A-CHAIN-IS-CCM24-27` note） |
| 注 1.2 | 定理 3.1(ii) 的相位是 $(\pm i)^n$，档案「$(-1)^n$」与命题 3.3 不相容；$\mathcal H^+$ 上为 $(-1)^n$ | `THM`（勘误） | `A-THM31-PHASE`，`theorem_forty_three` |
| 引理 2、5.1 | 链 $=$ CCM24 (27)(28)；亏指数 $\le1$；Kato 稳定性不适用 | `THM` | `A-CHAIN-IS-CCM24-27` |
| 定理 4.2 | $d_n\asymp\sqrt n$，频率 $\Omega_\gamma=4\arctan\gamma-\pi$ | `CONJ`（频率律启发式推导＋数值四位） | `A-JACOBI-RESONANCE` |
| 命题 4.3 | 半局部链极限圆，$\kappa\approx-\tfrac34$（$n\le10^3$） | `NUM` | `A-DEFICIENCY-NUM` |
| 定理 5.2 | CM22 负本征向量 $=$ 链多项式解 | `THM` | `A-CM22-EIGVEC-IS-POLYSOL` |
| 引理 3.1、3.2 | 截断二次型发散；截断统计量下限 $N^{-1/4}$ | `THM` | `A-TAIL-FLOOR` |
| §5.3 | (N1′)(N2′)(N2″) 撤回；(D)(E)(iii) 数据的正确读法 | `NUM` | 同上 note |
| 命题 5.4 | 控制组 Sonin $\iff$ 纯跳跃 | `THM` | `A-CM22-EIGVEC-IS-POLYSOL` |
| 命题 5.5 | CM22 本征值共同边界相位到 $10^{-3}$ | `NUM` | 同上 |
| 命题 5.6 | 弱形式 ⟹ 共同相位（前提 (H\*)(H\*\*)） | `THM-COND` | `A-WEAK-SONIN-PHASE` |
| §5.6 | 半局部相位数据，误差 $\pm0.1$–$0.3$，相容、不结论 | `NUM` | 同上 |
| B1.4(ii) | 弱形式 | **`OPEN`**（障碍定量化，§5.7） | `CCM24-GAP-ANS` note |
| B1.4(iii) | 亏指数 | 结构 `THM`，判定 `NUM`，无证明 | `A-DEFICIENCY-NUM` |

**本文件查出并更正的错误**（按 00-CORE 输出约定列出）：(1) 本文第一版 Stieltjes 的 $L$-范围（§4.1）；(2) 本文上一稿的三条可跑判据与其「预期判否」（§3、§5.3）；(3) 边界相位第一版的规范退化（§5.5）；(4) 档案 CCM24 定理 3.1(ii) 转录的相位（注 1.2，`theorem_forty_three`）；(5) `04-PROBLEMS` B1.4 卡片 FALSIFY 栏原写的「测 $\|P^{\mathsf V}_\lambda v\|/\|v\|$ 随截断趋零」——按引理 3.2 这个测试对任何截断都不趋零，须改为 §5.4 的相位判据。

**未做／不得推出**：弱形式未判；半局部亏指数无证明；$C_\gamma$ 无公式；$t^*$ 的「纯跳跃」独立计算未做；奇链 $\mathcal H^-$ 的 (N2) 未单独讨论（结构同偶链）。

---

## 附录 A · 数值方法与可复现性
- Stieltjes：$\tilde p_n=p_n|L_{\mathsf V}|$，$q=s\tilde p_n-a_{n-1}\tilde p_{n-1}$，$a_n=\|q\|$；longdouble；GL 节点每单位 24 点、$L=2.6n_{\max}+80$（脚本 -1b），或均匀 $h=0.05$、$S=4400$（脚本 -iii、脚本 -vi；两者 $a_n$ 相对差 $2$–$5\times10^{-15}$）。
- 逆 Mellin：$\Psi(\tau_k)=\frac h{2\pi}e^{-iS\tau_k}N_S\,\mathrm{ifft}(Q)[k]$，$\tau_k=2\pi k/(N_Sh)$；控制组 $\psi_0=2u^{1/2}e^{-\pi u^2}/\sqrt{m_0}$ 核到 $7.6\times10^{-9}$，$m_0=2\sqrt2\pi$。
- Mellin（脚本 -vi）：$\tau$ 零填充到 $2\pi/h$，FFT，$U\xi(s_k)=\pi^{-1/2}d\tau\,e^{-is_k\tau_0}F_k$；$X=400$，尾 $O(X^{-3/2}/K)$ 略去。
- ODE：DOP853，rtol $10^{-12}$，正则初值 $\xi=1$、$p\xi'=(\mu-q(\lambda))s_0$ 于 $\lambda+10^{-9}$（E2 机器）。
- 边界相位：$[c,z]_n=J_{n,n+1}(c_{n+1}z_n-c_nz_{n+1})$，$[0.8N,N]$ 或 $[0.9N,N]$ 上平均，Richardson $2t_N-t_{N/4}$。
- 运行时间：脚本 -1b 4 min；脚本 -ii 40 s；脚本 -iii 70 s；脚本 -iv 60 s；脚本 -v 6 min；脚本 -vi 2 min。
