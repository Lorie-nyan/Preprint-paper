---
rev: 10
route: A
area: semilocal
records: [A-CLOSURE-DEFECT, A-NO-PEARSON, A-NO-PRECURSIVE-COND, A-RESONANCE-FREQ-ARITH, BLOCKED-A-PEARSON-CLOSURE]
supersedes: []
outcome: DEAD-END
summary: 半局部权在变量 $s$ 中没有任何 Pearson 方程（`A-NO-PEARSON`）；闭合缺陷 $\delta_n\asymp n^{3/2}$（`A-CLOSURE-DEFECT`）；共振频率的算术（`A-RESONANCE-FREQ-ARITH`）；选择规则：单素数只共振于 $\gamma=p$，两素数共振于逆权支撑与最佳有理逼近列——为半局部权找 Pearson／P-递归闭合的路线判否（`BLOCKED-A-PEARSON-CLOSURE`）；条件式 `A-NO-PRECURSIVE-COND`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：半局部权不满足有理 Pearson、移位或标准闭合的证明；频率 arctan(gamma) 的 Q 线性独立论证；共振下 n^(3/2) 闭合缺陷及条件性非 P-递归定理；具体有限阶闭合搜索及选择规则数值 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# B1.3 闭合判定：半局部 Jacobi 系数没有 Pearson 型闭合，闭合缺陷 $\delta^{\mathsf V}_n\asymp n^{3/2}$，共振律的选择规则

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-CLOSURE-DEFECT` `NUM`
> - `A-NO-PEARSON` `THM`
> - `A-NO-PRECURSIVE-COND` `THM-COND`；前提 `A-JACOBI-RESONANCE` `CONJ`、`UNVER-RESONANCE-SUPPORT-INFINITE` `OPEN`
> - `A-RESONANCE-FREQ-ARITH` `THM`
> - `BLOCKED-A-PEARSON-CLOSURE` `WARN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - CLAIM 6 与 §6 定理 C 的前提 (H2)、「适用范围」一段：(H2) 只需「支撑 $\{\gamma>1:C_\gamma\ne0\}$ 无穷」：$\gamma>1$ 的频率 $\Omega_\gamma\in(0,\pi)$ 因 $\arctan$ 是单射而两两不同，证明最后一步用到的只是 $\hat f$ 在无穷多个不同频率处非零，不用 $\mathbb Q$-线性无关。按 $\mathbb Q$-无关写的 (H2) 在 $\{2,3\}$ 上为假：$\Omega_2+\Omega_3=\pi$（命题 B(a)、推论 2.1），而 §4 表中 $C_2$、$C_3$ 都非零；凡支撑含 $2$ 与 $3$ 的 $\mathsf V\supseteq\{2,3\}$ 都是如此（另有 $\Omega_{4/3}=\Omega_3-\Omega_2$）。「适用范围」一段的高斯范数因此与定理 C 无关。前提的写法以 `A-NO-PRECURSIVE-COND` 与 `UNVER-RESONANCE-SUPPORT-INFINITE` 为准。
> - §1 命题 A 的证明 (ii) 末段「但 $\Phi$ 非常数：取 $s_j=2\pi j/\log p_2$ … 使 $x_{p_2}=\dots=1$ 固定」：$r\ge3$ 时取 $s_j=2\pi j/\log p_2$ 只使 $x_{p_2}=1$，其余 $x_p$（$p\ne p_1,p_2$）不固定，原论证只对 $r\le2$ 成立。改为：$\log p_1,\dots,\log p_r$ 在 $\mathbb Q$ 上线性无关（唯一分解），由 `CLASSIC-KroneckerWeyl`，$s\mapsto(x_{p_1},\dots,x_{p_r})$ 的轨道在 $\mathbb T^r$ 中稠密；$\tilde\Phi(x)=\prod_iF_{p_i}(x_i)$ 在 $\mathbb T^r$ 上连续（$F_p$ 在单位圆上无极点），若 $\Phi$ 在 $\mathbb R$ 上为常数则 $\tilde\Phi$ 在稠密集上取常值，因而处处为常数；令 $x_{p_i}=1$（$i\ge2$，$F_p(1)\ne0$）得 $F_{p_1}$ 在单位圆上为常数，与它的零点 $x=p_1^{1/2}$ 不被分母抵消（$k\ne0$）矛盾。命题 A 的结论不变；索引 `A-NO-PEARSON` 的 `hyp` 已点名稳定名（⑭-1，P7R14-1-05 与范围外第 2 条）。
> - HYP 的 H4「（标准）」与 §6 定理 C 证明中「由 H4 其渐近展开是有限和……（驻相）……」：H4 不按标准结果处理，语料不使用 P-递归序列的一般渐近展开（Birkhoff–Trjitzinsky；Wimp–Zeilberger）。定理 C 只需它的一个推论：P-递归序列 $u_nn^{-3/2}$ 的 Fourier–Bohr 系数（存在时）只在 $(0,\pi)$ 中有限个频率处非零。这一步由 `A-PRECURSIVE-FINITE-FREQUENCIES`（`route-a/legacy/attempts/semilocal/precursive-finite-frequencies.md` 定理 1：非零系数只出现在递推特征多项式的单位圆根处）在语料内证出，不经渐近展开，证明中的「驻相」一步不再需要。$n^{1/2}$ 项在 $\Omega\in(0,\pi)$ 处贡献 $0$ 的理由：$\sum_{n\le N}n^{1/2}e^{-in\Omega}=O(N^{1/2})$（分部求和）。所以 CLAIM 6、§6 的前提与 §7 表只列 (H1)(H2) 是对的（(H2) 的写法见本文件关于 (H2) 的另一条更正）；记录见 `A-NO-PRECURSIVE-COND`。

**承接** `route-a/legacy/attempts/semilocal/moments-and-integrality.md`（B1.3 的卡片：闭合缺陷 $\delta^{\mathsf V}_n:=(a^{\mathsf V}_n)^2-(a^{\mathsf V}_{n-1})^2-2n-\tfrac12$ 的结构；Lambert／Catalan 是否给出任何唯一定出 $a^{\mathsf V}_n$ 的代数条件）与 `route-a/legacy/attempts/semilocal/sonin-weak-form.md` §4.2（共振律 `A-JACOBI-RESONANCE`）。B1.4 一轮已把卡片原定的判否手段（$\delta_n$ 的多项式拟合）判否；本文把 B1.3 做完：**能证的证成定理，不能证的给出定量的数值判据与精确的边界。**

⚠️ **一手来源**：`history/corpus-audit_thirty/frozen/99-ARCHIVE.tex` CCM24 节 (P5)(P6)、定理 3.1、命题 3.3–3.5；`A-MOMENTS-LATTICE`（矩的格和形式）。标准结果（不重证）见 HYP。**脚本**：`route-a/legacy/attempts/semilocal/no-pearson-closure--numerics.py`（谐波分析、$\delta_n$；输出 `route-a/legacy/attempts/semilocal/no-pearson-closure.out.txt`）、`route-a/legacy/attempts/semilocal/no-pearson-closure--precurs.py`＋`route-a/legacy/attempts/semilocal/no-pearson-closure--precurs2.py`（80 位 $a^{\{2\}}_n$、P-递归与代数闭合搜索；输出 `route-a/legacy/attempts/semilocal/no-pearson-closure--precurs.out.txt`，数据 `route-a/legacy/attempts/semilocal/no-pearson-closure--b1.3-a-n-p2-dps2300.txt`）。theorem_forty 的核验另见 `route-a/legacy/attempts/semilocal/archimedean-integrality.md`。

---

## CLAIM

1. **命题 A（`THM`）**：$\mathsf V_f\ne\emptyset$ 时权 $w_{\mathsf V}(s)=|L_{\mathsf V}(\tfrac12-is)|^2$ 在变量 $s$ 中**不满足任何 Pearson 方程**：$w'/w\notin\mathbb C(s)$；对一切 $\tau\ne0$，$w(s+\tau)/w(s)\notin\mathbb C(s)$，也 $\notin\mathbb C(p_1^{is},\dots,p_r^{is})$；它满足**混合** Pearson 方程 $w(s+\tau)/w(s)\in\mathbb C(s,p_1^{is},\dots,p_r^{is})$ 当且仅当 $\tau\in2i\mathbb Z$。故半经典／Askey 格式／Laguerre–Freud 型闭合的**全部标准机制在变量 $s$ 中不可用**；混合结构里多出来的变量 $p^{is}$ 在正交多项式基上是伸缩 $e^{i\log p\,\mathsf G}$（无限带宽），不产生有限闭合。
2. **命题 B（`THM`）**：共振频率 $\Omega_\gamma=4\arctan\gamma-\pi$ 是**算术的**：$e^{i\Omega_\gamma}=-\dfrac{(1+i\gamma)^4}{(1+\gamma^2)^2}\in\mathbb Q(i)$，$(\cos\Omega_\gamma,\sin\Omega_\gamma)=\Bigl(\dfrac{4\gamma^2-(1-\gamma^2)^2}{(1+\gamma^2)^2},\dfrac{4\gamma(\gamma^2-1)}{(1+\gamma^2)^2}\Bigr)$（$\gamma=2$：$(\tfrac7{25},\tfrac{24}{25})$）；对任一素数 $p$，$\{\pi\}\cup\{\Omega_{p^m}\}_{m\ge1}$ 在 $\mathbb Q$ 上线性无关（Zsigmondy ＋ $\mathbb Z[i]$ 唯一分解）。
3. **闭合缺陷（`NUM`，公式为 `THM` 给定共振律）**：$\delta^{\mathsf V}_n=-4C_\gamma\sin\tfrac{\Omega_\gamma}2\,n^{3/2}\sin(\Omega_\gamma n+\varphi_\gamma-\tfrac{\Omega_\gamma}2)+O(n)$（单素数），振幅公式核到 $10^{-3}$；**$\delta_n$ 不是小量、不是多项式、甚至不是 $O(n)$**——卡片 (c) 的「闭合」在任何多项式意义下判否。
4. **选择规则（`NUM`，新）**：$\sqrt n$-共振的支撑不是全部 $\Gamma_+$：单素数 $\{p\}$ **只有** $\gamma=p$（$C_{p^m}<10^{-4}$，$m\ge2$）；两素数 $\{p,q\}$：**主集** $\{p,q,pq,q/p\}$（＝逆权 $\prod|1-p^{-1/2+is}|^2$ 的 Fourier 支撑）加上**Diophantine 列** $p^a/q^b\to1$（$\log q/\log p$ 的连分数渐近分数与中间分数：$\{2,3\}$：$\tfrac32,\tfrac43,\tfrac98,\tfrac{32}{27}$，振幅 $0.265,0.170,0.045,0.016$），其余（素数幂、$12,18,\tfrac94,\tfrac{27}{16},\dots$）$<0.002$。**权的一阶扰动论判否**（它预言 $C_{p^2}\approx C_p$）。
5. **闭合搜索（`NUM`）**：$\{2\}$ 的 $a_n^2$（80 位，$n\le218$）不满足任何阶 $\le8$、系数次数 $\le10$ 的线性递归，也不满足任何阶 $\le3$、次数 $\le3$ 的代数（离散 Painlevé 型）递归：奇异值比 $10^{-6}$–$10^{-16}$ 平滑下降，对照阿基米德 $10^{-62}$。
6. **定理 C（`THM-COND`）**：若共振律成立且 $\sqrt n$-支撑含无穷多个 $\mathbb Q$-线性无关（模 $\pi$）的频率，则 $(a^{\mathsf V}_n)^2$ 不是 P-递归的。**对单素数它不适用**（支撑只有一个频率，定理 C 的前提为假）；对两素数，前提由 Diophantine 列（`NUM`）支持而未证。
7. **判定**：B1.3 在「Pearson／半经典／Askey／Laguerre–Freud」类中**判否（`THM`）**，在「P-递归、低阶代数递归」类中**判否（`NUM`）**；「任何代数条件」不是数学命题，不再追问。取代闭合的结构是共振律及其选择规则；可行的下一步是经 $SU(1,1)$ 离散序列的 Bargmann 矩阵元把单素数共振律证成定理（§7）。

## HYP

- **H1** `CCM24-T1-S4`、`A-MOMENTS-LATTICE`（`THM`）：$w_{\mathsf V}=w_\infty\prod_p|1-p^{-1/2+is}|^{-2}$，$w_\infty=\pi^{-1/2}\Gamma(\tfrac14+\tfrac{is}2)\Gamma(\tfrac14-\tfrac{is}2)$；矩的格和形式。
- **H2**（标准）$\Gamma(z+1)=z\Gamma(z)$；$\Gamma$ 无零点、极点在 $-\mathbb N$；有理函数在 $\mathbb R$ 上有界则在 $\pm\infty$ 有相等极限；Bohr 几乎周期函数在 $+\infty$ 有极限则为常数；实指数、多项式系数的指数多项式在 $\mathbb R$ 上只有有限个零点；$s,e^{is\log p_1},\dots,e^{is\log p_r}$（$\log p_j$ 线性无关）作为 $\mathbb R$ 上的函数代数无关。
- **H3**（标准）Zsigmondy：$a>b\ge1$ 互素，$n\ge2$，$a^n+b^n$ 有本原素因子，唯一例外 $2^3+1^3$；$\mathbb Z[i]$ 是 UFD，$r\equiv1\bmod4$ 分裂。
- **H4**（标准）P-递归序列的渐近展开（Birkhoff–Trjitzinsky；Wimp–Zeilberger）：有限和 $\sum_j\rho_j^n n^{\alpha_j}(\log n)^{k_j}e^{Q_j(n^{1/r})}\times$（$n^{-1/r}$ 的形式幂级数）。
- **H5**（数值）$a^{\mathsf V}_n$：$\{2\},\{3\},\{2,3\}$ 取 `B1.4-a_n-3000.npy`（$n<2000$，$10^{-15}$）；$\{5\},\{2,5\}$ 本文算到 $n<1500$；$\{2\}$ 另由精确矩＋Chebyshev 算法（mpmath 1800／2300 位两次一致）得 80 位、$n\le218$，与 Stieltjes 相对差 $3\times10^{-15}$。
- **H6** `A-JACOBI-RESONANCE`（`CONJ`）：只在定理 C 与 §3 的振幅公式中作前提，各处注明。

## DEP

| 记录 | 状态 | 用于 |
|---|---|---|
| `CCM24-T1-S4`、`CCM24-ALG-N`、`A-MOMENTS-LATTICE`、`A-CHAIN-IS-CCM24-27` | `THM` | 命题 A，记号 |
| `A-JACOBI-RESONANCE` | `CONJ` | 定理 C 的前提；§3 公式 |
| `A-LOCAL-N-IS-MP` | `CONJ` | **不用**（卡片先验的旧依据，本文用定理取代） |
| `A-NO-Q-EXPANSION`、`A-INTEGRALITY-ARCHIMEDEAN` | `THM`／`THM-COND` | 背景（B1.1、B1.2） |

---

## 0. 记号

$\mathsf V_f=\{p_1,\dots,p_r\}$，$x_j:=p_j^{is}$，$\Gamma_+$ 同前。$w_p(s):=|1-p^{-1/2+is}|^{-2}=\bigl(1+p^{-1}-2p^{-1/2}\cos(s\log p)\bigr)^{-1}$；$w_{\mathsf V}=w_\infty\prod_pw_p$。$a_n=a^{\mathsf V}_n$ 为 $dm_{\mathsf V}=w_{\mathsf V}ds$ 的正交归一多项式的递推系数（$sP_n=a_nP_{n+1}+a_{n-1}P_{n-1}$），$a^\infty_n=\sqrt{(n+\tfrac12)(n+1)}$（Meixner–Pollaczek，$\lambda=\tfrac14$、$\phi=\tfrac\pi2$、变量 $x=s/2$），$d_n:=a_n-a^\infty_n$，$\delta_n:=a_n^2-a_{n-1}^2-2n-\tfrac12$（阿基米德时 $\equiv0$）。$\Omega_\gamma:=4\arctan\gamma-\pi$。

## 1. 命题 A（无 Pearson 方程）`THM`

设 $\mathsf V_f\ne\emptyset$。
(i) $\dfrac{d}{ds}\log w_{\mathsf V}\notin\mathbb C(s)$。
(ii) 对每个 $\tau\in\mathbb C\setminus\{0\}$，$R_\tau(s):=w_{\mathsf V}(s+\tau)/w_{\mathsf V}(s)\notin\mathbb C(s)$。
(iii) 对每个 $\tau\ne0$，$R_\tau\notin\mathbb C(x_1,\dots,x_r)$。
(iv) $R_\tau\in\mathbb C(s,x_1,\dots,x_r)$ 当且仅当 $\tau\in2i\mathbb Z$；此时
$$R_{2ik}(s)=\prod_{j=0}^{|k|-1}\frac{\tfrac14-\tfrac{is}2\mp j}{\tfrac14+\tfrac{is}2\mp(j+1)}\;\cdot\;\prod_{p}\frac{(1-p^{-1/2}x_p)(1-p^{-1/2}x_p^{-1})}{(1-p^{-1/2\mp2k}x_p)(1-p^{-1/2\pm2k}x_p^{-1})}\quad(\text{符号按 }k\gtrless0).$$

**证明**。记 $z=\tfrac14+\tfrac{is}2$，$w_\infty=\pi^{-1/2}\Gamma(z)\Gamma(\bar z)$（$\bar z=\tfrac14-\tfrac{is}2$，作为 $s$ 的解析函数）。
(i) $\frac{d}{ds}\log w_\infty=\frac i2[\psi(z)-\psi(\bar z)]$ 在 $s=i(2k+\tfrac12)$ 有单极点（$\psi$ 在 $-\mathbb N$ 的极点），$k\in\mathbb N$；$\frac{d}{ds}\log w_p=-\frac{d}{ds}\log(1-p^{-1/2+is})-\frac{d}{ds}\log(1-p^{-1/2-is})$ 在 $s=\pm\tfrac i2+\tfrac{2\pi m}{\log p}$（$m\in\mathbb Z$）有留数 $-1$ 的单极点。在直线 $\Im s=\tfrac12$ 上，$m\ne0$ 的极点只来自 $w_p$，留数 $-1\ne0$，无穷多个；有理函数只有有限个极点。∎(i)
(ii) 先看 $\tau\notin2i\mathbb Z$：$R^\infty_\tau:=w_\infty(s+\tau)/w_\infty(s)=\dfrac{\Gamma(z+c)\Gamma(\bar z-c)}{\Gamma(z)\Gamma(\bar z)}$，$c=\tfrac{i\tau}2\notin\mathbb Z$。分子在 $z+c\in-\mathbb N$ 处有极点，$\Gamma$ 无零点，分母的极点（$z\in-\mathbb N$ 或 $\bar z\in-\mathbb N$）与之不重合（$c\notin\mathbb Z$），故 $R^\infty_\tau$ 有无穷多个极点，排在 $s=-2ic-i(2k+\tfrac12)$，$k\in\mathbb N$——一条**竖直**等差列。而 $\prod_pF_p(x_p)$（$F_p$ 为 (iv) 中的有理函数）在任一竖直线 $s=s_0+iy$ 上是 $y$ 的实指数、多项式系数的指数多项式之比，零点与极点有限（H2）。若 $R_\tau\in\mathbb C(s)$，则 $R^\infty_\tau=R_\tau/\prod_pF_p$ 在该竖直线上只有有限个极点，矛盾。再看 $\tau=2ik\ne0$：$R^\infty_\tau\in\mathbb C(s)$ 非常数（(iv) 的第一个乘积），若 $R_\tau\in\mathbb C(s)$ 则 $\Phi:=\prod_pF_p(x_p)=R_\tau/R^\infty_\tau\in\mathbb C(s)$；$\Phi$ 在 $\mathbb R$ 上有界且远离 $0$（$|1-p^{-1/2}x|\in[1-p^{-1/2},1+p^{-1/2}]$，分母同理），故作为有理函数在 $\pm\infty$ 有相等极限；$\Phi$ 又是 Bohr 几乎周期的（$x_p=e^{is\log p}$ 的有理函数，无实极点），有极限即常数。但 $\Phi$ 非常数：取 $s_j=2\pi j/\log p_2$（$r\ge2$ 时；$r=1$ 直接看）使 $x_{p_2}=\dots=1$ 固定而 $x_{p_1}$ 按 Kronecker 稠密于单位圆，$F_{p_1}$ 在单位圆稠密子集上取常值则处处常值，而 $F_{p_1}$ 有零点 $x=p_1^{1/2}$ 且分母零点 $x=p_1^{1/2\pm2k}$ 不与之相消（$k\ne0$）。矛盾。∎(ii)
(iii) 若 $R_\tau\in\mathbb C(x)$，则 $R^\infty_\tau=R_\tau/\prod F_p\in\mathbb C(x)$。$\tau\notin2i\mathbb Z$：同 (ii)，竖直线上的极点计数矛盾。$\tau=2ik\ne0$：$R^\infty_\tau$ 是 $s$ 的非常数有理函数、无实极点、在 $\pm\infty$ 有相等极限；$\mathbb C(x)$ 的元在实轴上（无实极点时）是几乎周期的，有极限即常数，矛盾。∎(iii)
(iv) $\Leftarrow$：$\Gamma(z+k)/\Gamma(z)=(z)_k$，$\Gamma(\bar z-k)/\Gamma(\bar z)=1/(\bar z-k)_k$，给第一个乘积；$w_p(s+2ik)$ 把 $x_p$ 换成 $p^{\mp2k}x_p$，给第二个。$\Rightarrow$：若 $\tau\notin2i\mathbb Z$ 而 $R_\tau\in\mathbb C(s,x)$，写 $R_\tau=A/Q$，$A,Q\in\mathbb C[s,x]$；在 (ii) 的竖直线上 $A,Q$ 限制为 $y$ 的指数多项式（实指数），零点有限，而 $R^\infty_\tau=R_\tau/\prod F_p$ 在该线上极点无穷，矛盾。∎

**注 1.1（这为什么是「闭合」的判据）**。半经典权（$D$-、$\Delta$-或 $q$-Pearson 方程，比值在**多项式所在的变量**里有理）的正交多项式满足二阶（$D$-、$\Delta$-或 $q$-）微分／差分方程，其递推系数满足 Laguerre–Freud 型有限阶代数递推——Askey 格式与离散 Painlevé 方程都由此来。阿基米德权是 $\Delta$-半经典的（$\tau=2i$，命题 A(iv) 第一个乘积是一次／一次有理函数，正是 Meixner–Pollaczek 的 Pearson 方程），这就是 $a^\infty_n$ 有闭形式的机制。命题 A 说：加入任何有限素数后，**在变量 $s$ 中这一机制消失**；剩下的混合方程 (iv) 中，$x_p=p^{is}$ 作用在 $\{P_n\}$ 上是 $e^{i\log p\,\mathsf G}$——$SU(1,1)$ 离散序列里的双曲元，其矩阵是满的（Bargmann 函数），把有限带宽的 Laguerre–Freud 计算变成无限阶。这不是「闭合不存在」的证明（没有「闭合 $\Rightarrow$ Pearson」的一般定理），而是**已知机制的穷尽**；§5 用数值补上「未知机制」的一段。

## 2. 命题 B（频率的算术性与 $\mathbb Q$-秩）`THM`

(a) $e^{i\Omega_\gamma}=-\Bigl(\dfrac{1+i\gamma}{1-i\gamma}\Bigr)^2=-\dfrac{(1+i\gamma)^4}{(1+\gamma^2)^2}$，故对 $\gamma\in\mathbb Q$ 有 $e^{i\Omega_\gamma}\in\mathbb Q(i)$，$\cos\Omega_\gamma=\dfrac{4\gamma^2-(1-\gamma^2)^2}{(1+\gamma^2)^2}$，$\sin\Omega_\gamma=\dfrac{4\gamma(\gamma^2-1)}{(1+\gamma^2)^2}$。
(b) 设 $p$ 素数。则 $\pi,\Omega_p,\Omega_{p^2},\Omega_{p^3},\dots$ 在 $\mathbb Q$ 上线性无关。特别地 $\{\Omega_\gamma:\gamma\in\Gamma_+\}$ 模 $\pi$ 的 $\mathbb Q$-秩无穷。

**证明**。(a) $\arctan\gamma=\arg(1+i\gamma)$，$e^{2i\arctan\gamma}=\frac{1+i\gamma}{1-i\gamma}$，$e^{i\Omega_\gamma}=e^{4i\arctan\gamma}e^{-i\pi}$；展开 $(1+i\gamma)^4=(1-\gamma^2)^2-4\gamma^2+4i\gamma(1-\gamma^2)$。
(b) 记 $z_m=1+ip^m\in\mathbb Z[i]$，$N(z_m)=1+p^{2m}$。设 $n_0\pi+\sum_{m\in F}n_m\Omega_{p^m}=0$，$F$ 有限非空、$n_m\in\mathbb Z\setminus\{0\}$。由 $\Omega_{p^m}=4\arg z_m-\pi$ 得 $\sum_{m\in F}n_m\arg z_m\in\tfrac\pi4\mathbb Z$，于是 $\prod_{m\in F}z_m^{8n_m}$ 是正实数，等于自己的共轭：$\prod z_m^{8n_m}=\prod\bar z_m^{8n_m}$。令 $M=\max F$。由 Zsigmondy（$a=p,b=1,n=2M$；例外 $2^3+1$ 不是 $2M$ 型）$p^{2M}+1$ 有本原素因子 $r$：$r\nmid p^j+1$（$j<2M$），特别 $r\nmid N(z_m)$（$m<M$）；$r$ 奇且 $r\equiv1\pmod4$（整除两互素平方和），$r=\varpi\bar\varpi$ 分裂。$z_M$ 本原（$\gcd(1,p^M)=1$），故 $\varpi,\bar\varpi$ 恰有一个整除 $z_M$，记为 $\varpi$；$\varpi\nmid\bar z_M$；对 $m\in F\setminus\{M\}$，$\varpi\nmid z_m,\bar z_m$（否则 $r|N(z_m)$）。比较等式两边的 $\varpi$-进赋值：左 $=8n_Mv_\varpi(z_M)\ne0$，右 $=0$。矛盾。∎

**推论 2.1**。$\gamma=2$ 的共振模是 Pythagoras 点 $(\tfrac7{25},\tfrac{24}{25})$；$\gamma=3$：$(-\tfrac{7}{25},\tfrac{24}{25})$（故 $\Omega_2+\Omega_3=\pi$：$\cos(\Omega_3 n)=(-1)^n\cos(\Omega_2n)$，两模只差符号交替）；$\gamma=5$：$(\tfrac{-119}{169},\tfrac{120}{169})$；$\gamma=6$：$(-\tfrac{1081}{1369},\tfrac{840}{1369})$；$\gamma=\tfrac32$：$(\tfrac{119}{169},\tfrac{120}{169})$（与 $\gamma=5$ 的 $(-\tfrac{119}{169},\tfrac{120}{169})$ 互为 $\pi-\Omega$：$\Omega_5+\Omega_{3/2}=\pi$，因 $(1+5i)(2+3i)=-13+13i$）。**含义**：若 $(a^{\mathsf V}_n)^2$ 竟是（$\mathbb Q$ 上的）P-递归序列，其特征根 $e^{\pm i\Omega_\gamma}$ 必须是代数数——(a) 说它们恰恰是 $\mathbb Q(i)$ 中的单位圆点，**算术上没有障碍**；这使 §5 的搜索不是走过场。

## 3. 闭合缺陷 $\delta_n$ 的结构

**恒等式（`THM`）**：$\delta_n=2a^\infty_nd_n+d_n^2-2a^\infty_{n-1}d_{n-1}-d_{n-1}^2$（数值核到 $10^{-9}$，`route-a/legacy/attempts/semilocal/no-pearson-closure.out.txt`）。
**振幅公式（`THM` 给定共振律 H6）**：若 $d_n=\sqrt n\,C\cos(\Omega n+\varphi)+O(1)$，则
$$\delta_n=-4C\sin\tfrac\Omega2\;n^{3/2}\sin\bigl(\Omega n+\varphi-\tfrac\Omega2\bigr)+O(n).$$
（$2a^\infty_n\approx2n+\tfrac32$，$\cos(\Omega n+\varphi)-\cos(\Omega(n-1)+\varphi)=-2\sin\tfrac\Omega2\sin(\Omega n+\varphi-\tfrac\Omega2)$。）
**数值**：$\max|\delta_n|/n^{3/2}$ 在 $[1200,2000]$：$\{2\}$ $1.564$（公式 $4\cdot0.650\sin(0.6435)=1.561$）、$\{3\}$ $1.594$（$1.593$）、$\{5\}$ $1.173$（$1.173$）；两素数 $\{2,3\}$ $3.50$、$\{2,5\}$ $3.16$（多频叠加，公式只给主频项 $1.37$、$1.50$）；$\delta_n/n^{3/2}$ 的主频与 $d_n$ 相同（到 $10^{-4}$）；控制组 $|\delta_n|<2\times10^{-8}$。
**结论**：闭合缺陷的量级是 $n^{3/2}$，比「闭合」项 $2n+\tfrac12$ 本身还大一个 $\sqrt n$；它没有多项式渐近（振荡），也没有任何 $O(n)$ 意义下的「小修正」。卡片 (c) 的 FALSIFY（「$\delta_n$ 对 $n$ 多项式拟合」）由此**彻底判否**。

## 4. 选择规则（`NUM`，新结构）

谐波分析（$n\in[200,N]$，$y_n=d_n/\sqrt n$ 的谱；多频最小二乘用预测频率、$\sqrt n$ 调制，$\gamma=a/b$ 遍历 $\max(a,b)\le400$）：

| $\mathsf V_f$ | $\sqrt n$-支撑（振幅 $C_\gamma$） | 缺席（$C<0.002$） |
|---|---|---|
| $\{2\}$ | $2$ (0.650) | $4,8,16,\dots$（$<10^{-4}$）；仅 $2\Omega_2$ 处有 $O(1)$ 谐波（振幅 $0.006$） |
| $\{3\}$ | $3$ (0.498) | $9,27$ |
| $\{5\}$ | $5$ (0.318) | $25$ |
| $\{2,3\}$ | $2$ (0.570)、$3$ (0.280)、$6$ (0.267)、$\tfrac32$ (0.265)、$\tfrac43$ (0.170)、$\tfrac98$ (0.045)、$\tfrac{32}{27}$ (0.016) | $4,8,9,12,18,\tfrac94,\tfrac{16}9,\tfrac{27}{16},\tfrac83,\tfrac{16}3,\dots$ |
| $\{2,5\}$ | $2$ (0.627)、$5$ (0.170)、$10$ (0.161)、$\tfrac52$ (0.134)、$\tfrac54$ (0.118)、$\tfrac85$ (0.107)、$\tfrac{32}{25}$ (0.018) | $4,8,25,20,\tfrac{16}5,\tfrac{25}{16},\dots$ |

（表中略去 $\Omega\to\pi$ 的伪项：$\gamma\ge162$ 的列在最小二乘里与 $(-1)^n$ 近共线，是病态，不是共振。）包络指数 $\beta$（$d_n\sim n^\beta$，主频）：$0.500\pm0.002$（单素数）、$0.48$–$0.53$（两素数，多频干扰）。

**读法**。(i) 单素数只有一个 $\sqrt n$-频率。(ii) 两素数的支撑 $=$ **主集** $\{p,q,pq,q/p\}$ $\cup$ **Diophantine 列**。主集恰是**逆权** $\prod_p|1-p^{-1/2+is}|^2=\prod_p(1+p^{-1}-2p^{-1/2}\cos(s\log p))$（三角多项式）的 Fourier 支撑；Diophantine 列恰是 $2^a\approx3^b$（$\{2,3\}$）、$2^a\approx5^b$（$\{2,5\}$）的最佳有理逼近——$\log_23=[1;1,1,2,2,3,\dots]$ 的渐近分数与中间分数 $\tfrac11,\tfrac21,\tfrac32,\tfrac53,\dots$ 对应 $\tfrac32,\tfrac43,\tfrac98,\tfrac{32}{27}$；$\log_25=[2;3,9,\dots]$ 的 $\tfrac21,\tfrac31,\tfrac52$（中间分数）对应 $\tfrac54,\tfrac85,\tfrac{32}{25}$；振幅随高度递减。(iii) **权的一阶扰动论判否**：权 $|L_{\mathsf V,f}|^2=\sum_\gamma b_\gamma\cos(s\log\gamma)$ 的 Fourier 系数 $b_{p^2}$ 与 $b_p$ 同阶（$\{2\}$：$2$ 对 $2.83$），一阶驻相预言 $C_4\approx C_2$，实测 $C_4<10^{-4}$。B1.4 §4.2 的推导只对**频率**正确（运动学），对振幅错误——已在 `A-JACOBI-RESONANCE` 的 note 中改标。(iv) Diophantine 列不是主集的非线性谐波：$\Omega_{9/8}=4\arg(8+9i)-\pi$，$8+9i=(2+i)(5+2i)$ 含新的高斯素数（范数 $29$），不在主集频率与 $\pi$ 的 $\mathbb Q$-张成内（命题 B 的论证）；而 $\Omega_{4/3}=\Omega_3-\Omega_2$（$3+4i=(2+i)^2$）**是**主集的差频——它同时是 Diophantine 列的一员，两种读法在此重合。

## 5. 闭合搜索（`NUM`）

$\{2\}$：精确矩 $\mu_{2k}=(-1)^k[g^{(2k)}(0)+2\sum_\ell\alpha_\ell(2\ell+\tfrac12)^{2k}L_\ell]$（$g^{(2k)}(0)=(2k)!\,2^{-1/2}f_k$，$(\cosh u)^{-1/2}=\sum f_ku^{2k}$ 由 Euler 数递推），Chebyshev 算法（mpmath；1800 与 2300 位两次一致到存档的 80 位，$n\le218$；与双精度 Stieltjes 相对差 $3\times10^{-15}$）。
线性搜索 $\sum_{k=0}^rP_k(n)u_{n+k}=0$，$u_n=a_n^2$，$\deg P_k\le D$，列归一化后 $\sigma_{\min}/\sigma_{\max}$：
阿基米德对照 $(1,2)$：$3\times10^{-62}$（找到 $(n+\tfrac32)(n+2)u_n=(n+\tfrac12)(n+1)u_{n+1}$）。
半局部：$(1,2)$ $5\times10^{-4}$；$(2,4)$ $7\times10^{-6}$；$(3,6)$ $4\times10^{-8}$；$(4,8)$ $8\times10^{-10}$；$(6,8)$ $2\times10^{-12}$；$(6,10)$ $3\times10^{-14}$；$(8,10)$ $3\times10^{-16}$——随未知数个数**平滑**下降，无任何一步跌到数据精度（$10^{-55}$）：**这是「越多参数拟合越好」，不是递归。** 加 $10^{-30}$ 相对噪声后比值不变（数据精度不是瓶颈）。
非线性搜索 $\sum c_{j,m}n^j\prod_ku_{n+k}^{m_k}=0$（Laguerre–Freud／离散 Painlevé 型；阶 $r\le3$，总次数 $\le3$，$j\le D\le4$）：$(1,2,2)$ $5\times10^{-6}$ … $(2,3,3)$ $3\times10^{-15}$（80 个未知数）；阿基米德对照 $10^{-62}$。**无代数闭合。**

## 6. 定理 C（共振律下无 P-递归闭合）`THM-COND`

**前提**：(H1) 共振律：$d_n=\sqrt n\,f(n)+O(1)$，$f$ 为 Bohr 几乎周期序列，Fourier–Bohr 系数 $\hat f(\pm\Omega_\gamma)=\tfrac12C_\gamma e^{\pm i\varphi_\gamma}$；(H2) 支撑 $\{\gamma:C_\gamma\ne0\}$ 无穷，且相应的 $\{\Omega_\gamma\}$ 模 $\pi$ 在 $\mathbb Q$ 上线性无关。
**结论**：$u_n=(a^{\mathsf V}_n)^2$ 不满足任何多项式系数的线性递归。
**证明**。$u_n=(n+\tfrac12)(n+1)+2a^\infty_nd_n+d_n^2=n^2+2n^{3/2}f(n)+O(n)$。若 $u$ 是 P-递归的，由 H4 其渐近展开是有限和 $\sum_j\rho_j^nn^{\alpha_j}(\log n)^{k_j}e^{Q_j(n^{1/r})}(\cdots)$；由增长 $|\rho_j|\le1$，且 $|\rho_j|<1$ 的项可弃。把 $u_n/n^{3/2}$ 的 Bohr 系数 $\lim_N\frac1N\sum_{n\le N}e^{-i\Omega n}u_n/n^{3/2}$ 在两边算：左边 $=2\hat f(\Omega)+0$（$n^2/n^{3/2}=n^{1/2}$ 项的 Bohr 系数在 $\Omega\ne0$ 处为 $0$，其余 $O(n^{-1/2})$）；右边：$|\rho_j|=1$ 的项中，带非平凡次指数相位 $e^{iQ_j(n^{1/r})}$（$Q_j$ 非常数）的项 Bohr 系数处处为零（驻相），$Q_j$ 常数的项只在有限个 $\Omega=\arg\rho_j$ 处非零。故 $\hat f$ 只在有限个频率非零，与 (H2) 矛盾。∎
**适用范围（诚实）**：单素数 $\{p\}$：§4 的支撑是**一个**频率，(H2) 假，定理 C **不适用**；对 $\{p\}$ 的「无 P-递归」只有 §5 的有限盒子（`NUM`）。两素数：Diophantine 列给出无穷支撑的**数值**证据（四个成员，振幅递减但非零）与 $\mathbb Q$-无关性的**部分**证据（$\tfrac32,\tfrac98,\tfrac{32}{27}$ 的高斯范数 $13,145=5\cdot29,1753$ 各含新素数；$\tfrac43$ 例外），(H2) 未证。**定理 C 是有条件的，且其条件对单素数情形不成立。**

## 附录 · 数值方法
- 谐波分析：$y_n=d_n/\sqrt n$ 去均值，$|\sum y_ne^{-ifn}|\cdot2/N$ 于 $f\in(0.02,\pi-0.02)$ 的 $2\times10^4$ 点网格；旁瓣（$\pm0.0227k$，振幅 $\propto1/k$）是矩形窗，不是共振。多频最小二乘：列 $\{1,n^{-1/2}\}\cup\{\sqrt n\cos\Omega_\gamma n,\sqrt n\sin\Omega_\gamma n\}$。
- 精确矩与 Chebyshev 算法：`route-a/legacy/attempts/semilocal/no-pearson-closure--precurs.py`（矩 $k\le220$，$\ell$ 到 $4600$／$5800$，30 s；Chebyshev $O(N^2)$）。病态由精度吸收：1800 位与 2300 位结果一致到 80 位。
- 递归搜索：矩阵列 $(n/N)^ju_{n+k}$（线性）或 $(n/N)^j\prod(u_{n+k}/N^2)^{m_k}$（非线性），列归一化，mpmath `svd_r`（60 位）。
