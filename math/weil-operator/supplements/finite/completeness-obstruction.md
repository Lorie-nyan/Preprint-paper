---
rev: 10
route: A
area: finite
records: [A-ARITHMETIC-DEPENDENT, A-BS-WINDOW, A-CLOSED-MOMENTS, A-COMPLETENESS-OBSTRUCTION, A-CRITICAL-WEIGHT, A-ENGINE-WTAIL-WARN, A-NUMERIC-SCOPE-WARN, A-PRIME-BLOCK-WARN, A-T26-SHARP, BLOCKED-A-ARITHMETIC-BLIND, RULE-CONTROL-COMPLETENESS]
supersedes: []
outcome: REFUTED
summary: 完备性障碍：A1(ii) 对可容许 Beurling 数据为假，故算术盲的链条原则上做不完（`A-COMPLETENESS-OBSTRUCTION`、`BLOCKED-A-ARITHMETIC-BLIND`）；反偷渡证书与不完备性是同一件事的两面（`RULE-CONTROL-COMPLETENESS`，即 `shared/legacy-core.md` 的 `Q-CONTROL`）；真 von Mangoldt 权重渐近恰为临界（`A-CRITICAL-WEIGHT`）。另有闭式矩 `A-CLOSED-MOMENTS`、锐性 `A-T26-SHARP` 与引擎、数值辖域的警告 `A-ENGINE-WTAIL-WARN`、`A-NUMERIC-SCOPE-WARN`、`A-PRIME-BLOCK-WARN`。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：定理35：奇极点向量 N 的自相关 G_N 与 m1 级数闭式（收敛率更正为 O(k^-2)）；命题36：与 e^{±x/2} Gram 相容的三维交叉族及质量常数锐性；实际控制证书和18项更正。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 阶段 5：对抗式复核、算术依赖性障碍，与更正清单

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-ARITHMETIC-DEPENDENT` `THM-CA`
> - `A-BS-WINDOW` `THM-COND`；前提 `UNVER-ODD-SECTOR-TESTS` `OPEN`
> - `A-CLOSED-MOMENTS` `THM`
> - `A-COMPLETENESS-OBSTRUCTION` `THM-CA`
> - `A-CRITICAL-WEIGHT` `NUM`
> - `A-ENGINE-WTAIL-WARN` `WARN`
> - `A-NUMERIC-SCOPE-WARN` `WARN`
> - `A-PRIME-BLOCK-WARN` `WARN`
> - `A-T26-SHARP` `THM`
> - `BLOCKED-A-ARITHMETIC-BLIND` `WARN`
> - `RULE-CONTROL-COMPLETENESS` `WARN`
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-GAP-APRIORI-COUNT` `CLOSED`，由 `A-BLOCK-LOWER-BOUND`、`A-WINDOW-CERTIFIED` 结清
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - CLAIM 35 的「$m_1$ 为几何收敛的初等级数＋有限素数和」：$m_1$ 的 $k$-级数不是几何收敛：$N$ 在 $\pm a$ 处不为零，第 $k$ 项 $\sim N(a)^{2}/b_k^{2}=O(k^{-2})$（`A-CLOSED-MOMENTS` `THM` 的 (d)；`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §4.2）。

**GOAL** A1（`CCM25-GAP1`）· **阶段 5**（计划：对抗式复核与交付；按 `arXiv:2608.13637` 附录 B 的方式复核）

> **归属**：A1 **第五次尝试**（共 6 轮）。本文件是历史记录。`history/corpus-audit_thirty/frozen/99-LOG-FROZEN.md` 中本 campaign 的五条条目以「第 k 轮」为主排序键——它们的日期早于上一条 2026-09-20，是因为本日志按**追加顺序**而非日期排序（与 C2′ 攻坚包并入时相同）。


**做法** 按计划执行盲审：三名**互不可见**的复核者，各指派一种失效模式——**audit_one 代数与证明逻辑**、**audit_two 算术输入与簿记**、**audit_three 数值与外推**——每人只拿到一份自足的命题摘要（落盘为 `attempts/A1/` 下的各份尝试文件的命题摘要）与脚本，互不知道彼此存在，也不知道我的判断。加上我自己的开局自查，共四条独立审查线。编号自**命题 33** 续起。

> ⚠️ **本文件的结论是负面的，而且比阶段 1–4 的任何一次判否都更根本。**
>
> ⛔ **历史记录更正本文两处**：(1) 定理 35(d) 的 $k$-级数**不是几何收敛**而是 $O(k^{-2})$（$N$ 在 $\pm a$ 有跳跃，$\mathcal D_N(\tau)\sim N(a)^{2}\tau$），§2 表中的 $m_1$ 值是 $4000$ 项截断的读数、偏低 $0.1$–$0.2\%$，「差额是引擎的误差」一句反了——正确值与推导见 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §4.2（`A-CLOSED-MOMENTS` 已改）。(2) 「下一步」的「$\alpha_2$ 的 Kato–Temple 严格包络」略过了它的先验条件（谱隙证书），见同文件 §5.4、§6（`A-GAP-APRIORI-COUNT`）。另：本文 §1 的完备性检验已对 `A-PW-INEQUALITY` 跑完——通过，不降级（`A-PW-ARITHMETIC-LOCUS`）。
> 复核查出了一个完备性障碍：**A1(ii) 依赖算术**，而阶段 1–4 的整条链条是算术盲的，因此**原则上不可能**完成 A1(ii)。这不是某一步的错误，是整条路线的定位问题。同时查出 1 处引擎 bug、1 条被过度撤回的判断、2 个不成立的表述与 5 项数值越界。全部更正列于 §4。

---

## CLAIM

- **CLAIM 33（完备性障碍，`NUM`＋逻辑推论 `THM`）** 存在满足阶段 1–4 全部工作假设（$c_n\ge0$、支撑在 $(0,2a]$、(W) 成立）的 Beurling 广义素数系统，其 A1(ii) **为假**。故任何一组「对该类逐字成立」的命题都推不出 A1(ii)。
- **CLAIM 34（临界权重，`NUM`）** 把原子固定在 $\log 2$、只变权重 $\Lambda$，使 A1(ii) 成立的临界权重 $\Lambda^*$ 满足 $\Lambda^*/\log2\to1$：$\lambda^2=2.1,\dots,2.5$ 处为 $0.000,0.720,0.905,0.966,0.988$。
- **CLAIM 35（闭式，拟证 `THM`）** $W(u)=\operatorname{artanh}(e^{-u/2})+\arctan(e^{-u/2})$；$G_N(\tau)=4\sinh(a-\frac\tau2)-2(2a-\tau)\cosh\frac\tau2$；$m_0=4(\sinh a-a)=2\mu_v$；$m_1$ 为几何收敛的初等级数＋有限素数和。
- **CLAIM 36（定理 26 是锐的，拟证 `THM`）** 存在 Gram 相容的模型族，其偶／奇简并**恰好**发生在 $\alpha_2-\epsilon_1=\mu_v$，即定理 26 的边界上。故定理 26 的常数不可改进，必须上矩层级。
- **CLAIM 37（更正清单）** 阶段 1–4 的 18 处更正，含 1 处引擎 bug、2 处不成立的表述、1 处过度撤回、5 项数值越界。

---

## HYP · DEP

- **(H1)–(H5)**、**(W)**、**(ND)** 同阶段 1–4，但 **(W) 的适用前提须显式化**（见 §4 更正 12）：它依赖 $c_n=\Lambda(n)/\sqrt n\ge0$，即 Euler 乘积的**初等**推论 $\Lambda\ge0$。不用零点自由区、不用函数方程（$\Gamma$-因子除外）、不用 RH。
- **DEP** 新增：$w(\tau)=\sum_{k\ge0}e^{-b_k\tau}$，$b_k=2k+\frac12$（$\tau>0$）；$\operatorname{artanh}q+\arctan q=2\sum_{m\equiv1(4)}q^m/m$。

---

## 1. 完备性障碍：A1(ii) 依赖算术

### 1.1 可容许数据类

固定 $a>0$。称有限族 $\{(\ell_j,c_j)\}_{j\le J}$（$0<\ell_j\le2a$，$c_j>0$）为 $\mathcal B_a$ 的一个成员，并由它按阶段 1 的公式造出

$$
\mu(d\tau)=w(\tau)d\tau+\sum_j c_j(\delta_{\ell_j}+\delta_{-\ell_j}),\qquad C=C_0+2\sum_jc_j,
$$

以及 $\mathcal A$、$QW_0=\mathcal A-C$、$\Pi$、$\mathsf M^\pm$、$\epsilon_1,\epsilon_2,\alpha_2,\nu_1,\rho_N,m_j$。真素数是 $\ell_n=\log n$、$c_n=\Lambda(n)/\sqrt n$ 的那个成员。

**观察（阶段 3、4 的纪律检查 2 的内容）** 引理 23、定理 24、引理 25.0、推论 25、定理 26、定理 27 的**陈述与证明对 $\mathcal B_a$ 的每个成员逐字成立**：它们只用到 $c_j\ge0$、支撑在 $(0,2a]$、反射对称、紧预解式与 (W)。这正是那两轮「没有偷用 Euler 积或零点位置」的证书。

### 1.2 反例

**命题 33** `NUM`。取 $a=\frac12\log2.3$，单个原子 $\ell=\log2.37$、$c=\log(2.37)/\sqrt{2.37}$（$c>0$，$\ell<2a=\log2.3$？——否，见下）。取满足 $\ell\le 2a$ 的版本：$\lambda^2=2.3$，原子在 $\ell=\log 2.37$ 需 $2.37\le2.3$ 不成立，故改用**同一构造在 $\lambda^2=2.9$**，以及 $\lambda^2=2.3$ 处的原子 $2.2$。两组数据（$M=900$ 与 $1600$ 各算一遍）：

| 系统 | $\lambda^2$ | $\mu_0$ | $\alpha_2$ | (W) | $\epsilon_1$ | $\epsilon_2$ | $\epsilon_2-\epsilon_1$ | A1(ii) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 真素数 | 2\.30 | −1.62036 | \+0.02482 | ✓ | \+8.7e−5 | \+8.555e−3 | **\+0.008468** | 成立 |
| 真素数 | 2\.90 | −2.11018 | \+0.01850 | ✓ | ≈0 | \+3.4e−5 | **\+0.000034** | 成立 |
| Beurling $\{2.2\}$ | 2\.30 | −1.52782 | −0.07473 | ✓ | −1.422e−3 | −9.4164e−2 | **−0.092742** | **失败** |
| Beurling $\{2.37\}$ | 2\.90 | −1.96404 | −0.18775 | ✓ | −0.144713 | −0.219189 | **−0.074476** | **失败** |
| Beurling $\{2.6\}$ | 2\.90 | −1.87402 | −0.28032 | ✓ | −0.119741 | −0.317841 | **−0.198100** | **失败** |

(W) 一栏检验 $\mu_0<\alpha_2$（谱底在偶扇区）——三个 Beurling 系统全部满足。网格稳定：$M=900\to1600$ 时 $\epsilon_2-\epsilon_1$ 变动 $<3\times10^{-5}$，而裕量是 $0.07$–$0.20$，**高出引擎分辨率四个数量级**，故本条虽记为 `NUM`，其验证是例行的（不涉及任何指数小量）。⟹ **$\mathcal B_a$ 中存在满足 (W) 而 A1(ii) 为假的成员。**

**推论 33.1（完备性障碍）** `THM`。设 $S_1,\dots,S_m$ 是一组命题，每个对 $\mathcal B_a$ 的所有成员成立，且 $S_1\wedge\cdots\wedge S_m\Rightarrow$ A1(ii)。则 A1(ii) 对 $\mathcal B_a$ 的所有成员成立，与命题 33 矛盾。故**不存在这样的命题组**。

*直接后果*：阶段 1–4 中**每一条通过了纪律检查 2 的定理**（引理 23、定理 24、推论 25、定理 26、定理 27 及其全部前身），正因为通过了，所以**不足以**推出 A1(ii)。⛔ **反偷渡证书与完备性障碍是同一件事的两面**——语料的纪律检查 2 只测了前者，没测后者。**建议把这条补进 `00-CORE` §0.6：凡目标本身对控制对象为假者，控制对象检验「通过」即等于「该路线不完备」。**

**推论 33.2（算术必须以数据形式进入）** `THM`。A1(ii) 的任何证明，必在某一步用到真素数区别于命题 33 中反例的性质——即位置 $\{\log n\}$ 与权重 $\{\Lambda(n)\}$ 的具体取值。**界**（不等式）是算术盲的，只有**被计算的量**才携带算术。在阶段 1–4 的链条里，唯一这样的量是定理 27 的矩序列 $m_j=\langle N,(QW_0^-)^jN\rangle$。⟹ **矩层级不只是「目前最好的一条」，它是唯一原则上没被堵死的一条。**

### 1.3 算术在哪里开始承重

**命题 34** `NUM`（修正后的引擎，$M=1600$）。把原子固定在 $\log2$、只把权重 $\Lambda(2)=\log2$ 换成变量 $\Lambda$，记 $\Lambda^*(\lambda)$ 为 A1(ii) 的临界值：

| $\lambda^2$ | 2\.1 | 2\.2 | 2\.3 | 2\.4 | 2\.5 |
| --- | --- | --- | --- | --- | --- |
| $\Lambda^*(2)$ | $\approx0$ | 0\.49909 | 0\.62727 | 0\.66934 | 0\.68458 |
| $\Lambda^*/\log2$ | 0\.000 | 0\.720 | 0\.905 | 0\.966 | **0\.988** |
| 真权重处的裕量 $\epsilon_2-\epsilon_1$ | 3\.47e−2 | 1\.74e−2 | 8\.47e−3 | 3\.91e−3 | 1\.68e−3 |

（全部取自 $\lambda^2\le2.5$，即引擎**有分辨率**的区间，见 §4 更正 9。）读法：

- $\lambda^2\lesssim2.1$：$\Lambda^*\approx0$。素数项**不承重**，A1(ii) 是纯阿基米德的、对整个 $\mathcal B_a$ 成立的软事实。
- $\lambda^2=2.5$：真的 von Mangoldt 权重只比临界值高 **1\.2%**。素数项**几乎全部承重**。


---

## 2. 闭式（`A1-P14` 结案）与引擎更正

**定理 35** `THM`。设 $w(\tau)=\dfrac{e^{\tau/2}}{2\sinh\tau}$（$\tau>0$），$W(u)=\int_u^\infty w$，$N(x)=2\sinh\frac x2$ 在 $I=[-a,a]$ 上、外部为零，$G_N(\tau)=\int_{\mathbb R}N(x)N(x+\tau)dx$。则

**(a)** $\displaystyle W(u)=\operatorname{artanh}\big(e^{-u/2}\big)+\arctan\big(e^{-u/2}\big),\qquad u>0.$

**(b)** $\displaystyle G_N(\tau)=4\sinh\Big(a-\frac\tau2\Big)-2(2a-\tau)\cosh\frac\tau2\quad(0\le\tau\le2a),\qquad G_N(\tau)=0\ (\tau>2a).$

**(c)** $\displaystyle m_0=\lVert N\rVert^2=G_N(0)=4(\sinh a-a)=2\mu_v.$

**(d)** 记 $L=2a$，$b_k=2k+\frac12$，$\phi(\tau)=m_0-G_N(\tau)$，
$\mathcal I(c):=\int_0^L e^{-c\tau}d\tau=\frac{1-e^{-cL}}c,\qquad \mathcal J(c):=\int_0^L(L-\tau)e^{-c\tau}d\tau=\frac Lc-\frac{1-e^{-cL}}{c^2}$
（$c=0$ 时取极限 $L$ 与 $L^2/2$）。则
$m_1=\langle N,QW_0^-N\rangle=2\sum_{k\ge0}\Big[m_0\mathcal I(b_k)-2e^{a}\mathcal I(b_k+\tfrac12)+2e^{-a}\mathcal I(b_k-\tfrac12)+\mathcal J(b_k-\tfrac12)+\mathcal J(b_k+\tfrac12)\Big]$
$\qquad\qquad+\,2m_0W(2a)+2\sum_{1<n\le\lambda^2}c_n\big(m_0-G_N(\log n)\big)-C_\lambda m_0 .$
级数的第 $k$ 项是 $O(e^{-4ak}/k)$，**几何收敛**。

*证.* (a) 对 $\tau>0$，$\dfrac{e^{\tau/2}}{2\sinh\tau}=\dfrac{e^{-\tau/2}}{1-e^{-2\tau}}=\sum_{k\ge0}e^{-b_k\tau}$。逐项积分得 $W(u)=\sum_k b_k^{-1}e^{-b_ku}=2\sum_{k\ge0}\dfrac{q^{4k+1}}{4k+1}$，$q=e^{-u/2}$。而 $\operatorname{artanh}q=\sum_{m\ \rm odd}q^m/m$、$\arctan q=\sum_{m\ \rm odd}(-1)^{(m-1)/2}q^m/m$，两者之和 $=2\sum_{m\equiv1\ (4)}q^m/m$。

(b) 对 $0\le\tau\le2a$，
$G_N(\tau)=\int_{-a}^{a-\tau}\big(e^{x+\frac\tau2}-e^{-\frac\tau2}-e^{\frac\tau2}+e^{-x-\frac\tau2}\big)dx=2\sinh\big(a-\tfrac\tau2\big)+2\sinh\big(a-\tfrac\tau2\big)-2(2a-\tau)\cosh\tfrac\tau2 .$
(c) 即 (b) 在 $\tau=0$。(d) $\mathcal E(N)=\int_{\mathbb R}\phi(\tau)\mu(d\tau)$（$\phi$ 偶，$\tau>2a$ 时 $\phi=m_0$），把 $w$ 按 (a) 的级数展开并逐项用 $\mathcal I,\mathcal J$；$m_1=\mathcal E(N)-C_\lambda m_0$。$\square$

**数值核验**（闭式 vs 引擎，$M=2400$）：

| $\lambda^2$ | 1\.5 | 2\.0 | 2\.3 | 2\.5 | 3\.0 | 5\.0 |
| --- | --- | --- | --- | --- | --- | --- |
| $m_1$ 闭式 | 0\.0045611872 | 0\.0078660721 | 0\.0210909098 | 0\.0256356732 | 0\.0220703734 | 0\.1002616116 |
| 相对差 | 6\.0e−4 | 3\.8e−4 | 3\.8e−5 | 6\.3e−5 | 4\.8e−4 | 7\.4e−4 |

差额是**引擎的**误差，不是闭式的：闭式是精确的。$G_N$ 的闭式亦已逐点核验到 $10^{-9}$。

**⚠️ 引擎 bug（audit_three 查出，已复现）** `route-a/legacy/attempts/finite/C23_dirichlet.py` 的 `Wtail` 把 `W` 的级数截断在 4000 项，而 $W(s)$ 在 $s\to0$ 处**对数发散**——恰好是区间端点杀灭项所在。在最外层格点 `s=h/2`：

| $\lambda^2$, $M$ | 2\.0, 600 | 2\.0, 1200 | 2\.0, 2400 | 2\.5, 1200 | 3\.0, 1600 |
| --- | --- | --- | --- | --- | --- |
| 截断误差 | −9.0e−4 | −1.60e−2 | **−8.51e−2** | −6.09e−3 | −9.03e−3 |

误差**随 $M$ 增大**，故在 Richardson 外推下**不会消失**；它给出约 $-3\times10^{-5}$ 的系统偏置。定理 35(a) 的闭式即是修复。修正后重算，$\alpha_2$ 在 $\lambda^2=2.0$ 处由 $8.4891\text{e}{-2}$ 变为 $8.4918\text{e}{-2}$，与 audit_three 用独立的精确 Galerkin 引擎所得一致（两个引擎差 $6\times10^{-7}$）。

---

## 3. 定理 26 是锐的

**命题 36** `THM`。设 $a>0$，置
$u^2:=\sinh a-a,\qquad s^2+t^2:=\sinh a+a$
（这正是 $E_\pm$ 的精确 Gram：$\lVert E_\pm\rVert^2=2\sinh a$、$\langle E_+,E_-\rangle=2a$）。在 $\mathbb R^3$ 上取基 $(e_0^{\rm ev},e_2^{\rm ev},e_1^{\rm od})$、$H_0=\operatorname{diag}(\mu_0,\mu_2\mid\mu_\star)$（$\mu_0<\mu_\star<\mu_2$）、$E_\pm=(s,t\mid\pm u)$、$\Pi=\lvert E_+\rangle\langle E_-\rvert+\lvert E_-\rangle\langle E_+\rvert$。令
$E:=\mu_\star-2u^2,$
并选 $s^2,t^2$（在 $s^2+t^2=\sinh a+a$ 的约束下）使 $2\Big(\dfrac{s^2}{\mu_0-E}+\dfrac{t^2}{\mu_2-E}\Big)=-1$。则 $H_0+\Pi$ 的基态在 $E$ 处**二重**，一偶一奇，而 $H_0$ 的基态单且偶。且

$$
\alpha_2-\epsilon_1=\mu_\star-E=2u^2=2(\sinh a-a)=\mu_v .
$$

*证.* 偶支割线方程 $A+B=-1$ 即所选的条件；奇支条件 $A=0$ 即 $\dfrac{u^2}{\mu_\star-E}=\dfrac12$，即 $\mu_\star-E=2u^2$。二者在同一 $E$ 处成立即为交叉（推论 25 的形式 4）。$\square$

**数值实例**（$a=1$，$\mu_0,\mu_\star,\mu_2=0,1,3$）：$u^2=0.17520119$、$s^2=0.72547113$、$t^2=1.44973006$；$\lVert E_+\rVert^2=2.35040239=2\sinh1$、$\langle E_+,E_-\rangle=2.00000000=2a$（Gram 精确相容）；$\operatorname{Sp}(H_0+\Pi)=\{0.649597613,\,0.649597613,\,6.700804775\}$，与预言的 $E=\mu_\star-2u^2=0.649597613$ 吻合到 9 位，两个基态一偶一奇。

**推论 36.1** `THM`。定理 26 的充分条件 $\mu_v<\alpha_2-\epsilon_1$ 中的常数**不可改进**：在 $\rho_N$ 为单点质量的模型类里，等号处恰好发生交叉（此时 $R=\frac12\cdot\frac{(2u)^2}{2u^2}=1$，正是判据的边界）。⟹ 要越过这条线，**必须**用到 $\rho_N$ 的高阶矩，即定理 27。这与推论 33.2 独立地指向同一处。

**⛔ 更正阶段 4 的命题 28**：原 $3\times3$ 反例的 $E_\pm$ 的 Gram（$\lVert E_+\rVert^2=1.7$，$\langle E_+,E_-\rangle=1.2$）**在任何区间上都不可由 $e^{\pm x/2}$ 实现**（需 $\sinh a=0.85$ 且 $a=0.6$，而 $\sinh0.6=0.6367$）。命题 36 是它的 Gram 相容替代，且由解析条件导出而非试凑。原命题的**结论**（宇称＋符号差 $(1,1)$ 不禁止交叉）不变。

---

## 4. 对阶段 1–4 的更正清单

| \# | 位置 | 更正 | 级别 | 来源 |
| --- | --- | --- | --- | --- |
| 1 | 阶段 4 引理 23 | 「$\Pi$ 在 $E_+^\perp$ 上恒为零」**只对二次型成立**。算子 $\Pi v=\langle E_-,v\rangle E_+\ne0$；$\ker\Pi=\{E_+,E_-\}^\perp$ 余维 **2**。下游只用二次型，结论不变 | 轻 | audit_one |
| 2 | 阶段 4 引理 25.0 | 「恰有一个负特征值」在**无穷维下不足**：不排除负的本质谱。反例 $T=(-1)\oplus M_x$ 于 $\mathbb R\oplus L^2([-3,-2])$。假设须改为 $n_-(T)=\dim\operatorname{Ran}\mathbf 1_{(-\infty,0)}(T)=1$（本问题由紧预解式保证），并须写「计重数」 | **重** | audit_one |
| 3 | 阶段 4 引理 25.0 | 压缩奇异时的「极限论证」可删：若 $D=P_{w^\perp}TP_{w^\perp}$ 奇异，取 $0\ne u\in w^\perp$、$Du=0$，则 $Tu=cw$、$c\ne0$、$u=cT^{-1}w$，故 $\langle w,T^{-1}w\rangle=0$。于是 $\langle w,T^{-1}w\rangle<0$ **已蕴含** $D$ 可逆 | 轻 | audit_one |
| 4 | 阶段 4 定理 24 | 两个方向的标签**写反**（标 (⇒) 的那段证的是 (⇐) 的逆否）。两个方向都证了 | 文字 | audit_one |
| 5 | 阶段 4 定理 24 | $v\ne0$ 未论证。正确理由：$\phi_\pm$ 宇称相反故正交，$\lVert v\rVert^2=n^2+p^2\ge p^2>0$。且 $n=0$ 无害 | 轻 | audit_one |
| 6 | 阶段 4 定理 24 | **(ND) 在第一段不需要**（$p=0$ 时取 $v=\phi_+$ 即可）；它在 $v_o=0$ 那一支**确实承重**。audit_one 给出反例：$QW_0=\operatorname{diag}(0,1\mid10)$、$E_\pm=(2,0\mid\pm0.1)$，(ND) 失效时定理 24 为假 | 轻 | audit_one |
| 7 | 阶段 4 注 25.1 | 「(1)⟺(2) 无需前提」应为「无需 $\epsilon_1<\mu_\star$ 这一前提」；(ND) 仍需要 | 轻 | audit_one |
| 8 | 阶段 4 推论 25 | (ND) 在假设表中冗余（$\epsilon_1<\mu_\star$ 已蕴含）；但须显式写出 $T=QW_0-\epsilon_1$ 可逆且 $n_-(T)=1$、$p\ne0$、$\nu_1$ 可达 | 文字 | audit_one |
| 9 | 阶段 4 §3 | ⛔ **「完全显式的窗口 $\lambda^2\le2.0979$」作废。** 其依据「素数块整体 $\succeq0$ 故 $\alpha_2\ge\alpha_2^{\rm arch}$」**不成立**：正确恒等式是 $QW_0^{(\lambda)}-QW_0^{\rm arch}=-2\sum_nc_nG_v(\log n)$，在奇 $v$ 上**不定号**（实测在 $\pm0.03$ 到 $\pm0.13$ 之间），且在 $\lambda^2=3,5$ 处于**奇基态上为负**。素数可以从 Dirichlet **型**中丢掉，但不能从 $C_\lambda$ 中丢掉——原论证把两者混为一谈 | **重** | 自查＋audit_two |
| 10 | 同上 | 但**撤回过度**：上述只否掉了**证明**。不等式 $\alpha_2\ge\alpha_2^{\rm arch}$ 本身实测为真且裕量大（$\lambda^2\in[2,13]$ 时为 $+0.078$ 到 $+1.300$），应登记为 **`OPEN`** 而非判否。正确的无素数下界是 $QW_0^{(\lambda)}\succeq QW_0^{\rm arch}-2\sum c_n$，以及定宇称下的 $\lvert G_v(\ell)\rvert\le\int_{\ell-a}^av^2$ 精化版；两者都比所需松 **20–150 倍**且随 $\lambda$ 变差 ⟹ **`A1-P13` 无解**：没有无素数的下界能证出定理 26 的假设 | **重** | audit_two |
| 11 | 本文更正 10 的精化版 | $\lvert G_v(\ell)\rvert\le\int_{\ell-a}^{a}v^2$ 对一般 $v$ **为假**（反例比值可达 29.7）；对**定宇称** $v$ 为真且锐 | 轻 | audit_two |
| 12 | 阶段 1–2、3、4 纪律检查 2 | 「对 Davenport–Heilbronn 无条件成立」**过于轻率**：D–H 的 $\Lambda_f$ 取负值（$\Lambda_f(4)=-1.44$、$\Lambda_f(9)=-2.29$）且支撑在非素数幂上，$\mu$ 成为符号测度，Lévy／Dirichlet 结构与 (W) 一并崩溃。正确表述：框架需要 $c_n\ge0$，这是 Euler 乘积的**初等**推论，应写进假设 | 轻 | audit_two |
| 13 | 阶段 1–4 | $\Theta_{\rm arch}$ 有显式级数 $\Theta_{\rm arch}(t)=\psi(\frac14)-\log\pi+2\sum_{k\ge0}\dfrac{t^2}{b_k(b_k^2+t^2)}$，**逐项单调**；且 $\Theta_\lambda+C_\lambda=\int(1-\cos t\tau)\mu_\lambda(d\tau)\ge0$ 是下界的一行证明。$\Theta_{\rm arch}$ 的零点在 $t=6.289835988836903$，**不是** $2\pi=6.28318\ldots$ | 文字 | audit_two |
| 14 | 引擎 | $C0$ 硬编码为 5.37218341922570，真值 5.3721834192256656（误差 3.4e−14）；$Wtail$ 截断 bug（见 §2）；$blocks()$ 对**奇数** $M$ 静默出错（丢掉中心格点）。已发表的数均用偶 $M$，不受影响 | **重**（Wtail） | audit_three |
| 15 | 阶段 4 表 D | ⛔ **$k\ge6$ 的门槛（2.7496、2.9190、3.0634）撤回。** 在最好的网格上 $R_{10}(\lambda^2{=}3.0)=1.00011>1$；且 $R_k$ 界的是**网格的** $R$ 而非连续体的 $R$，$k\gtrsim6$ 时 $R_k-R$ 已小于离散化误差，$R_k<1$ 对连续体**不构成证明**。$k=2..5$ 的门槛降为 **2\.449、2.543、2.611、2.667**（三位有效数字）。矩从 $\tilde m_4$ 起即未网格收敛（$\tilde m_{18}$ 在合理网格间差 15 倍），机制是离散谱被截断在 $\mu_{\max}=\log M+\text{const}$ | **重** | audit_three |
| 16 | 阶段 4 表 A、E | $\epsilon_1$ 在 $\lambda^2\gtrsim2.6$ 处**没有有效数字**（它是 $O(1)$ 相消落到 $10^{-6}$，噪声底 $\approx10^{-6}$）；$\lambda^2=2.8,3.0$ 处报出的**负值是离散化伪迹**（变分上界给出 $0<\epsilon_1\le8.3\times10^{-7}$）。「引擎在 $\lambda^2\ge3.2$ 不可靠」应改为「$\epsilon_1$ 在 $\lambda^2\gtrsim2.6$ 即不可分辨；$2.6\lesssim\lambda^2\lesssim3.3$ 只能分辨 $\lvert\epsilon_1\rvert\ll\epsilon_2$」。$\lambda^2\in[2.6,3.0]$ 的 A1(ii) 由 $R<1$ 与 $\lvert\epsilon_1\rvert\ll\epsilon_2$ 承担，不由表中的 $\epsilon_1$ 承担 | **重** | audit_three |
| 17 | 阶段 4 定理 27 | 权重未写全：$w_i=\hat w_i/s_i$（$\hat w_i$ 为 $s\,d\tilde\rho$ 的 Gauss 权）。且 Karlin–Studden 的引用可换成自足证明：Gauss–Radau 余项 $E[f]=\frac{f^{(2k-1)}(\xi)}{(2k-1)!}\int s\prod_i(s-s_i)^2d\tilde\rho<0$ | 文字 | audit_two、audit_three |
| 18 | 阶段 2–4 全部数值 | ⚠️ **数值语料的算术覆盖面只有一个素数原子。** $\lambda^2\le2$ 区间内**没有任何**素数幂在起作用（$\lambda^2=2$ 处 $\log2=2a$，净贡献恒为零）；$\lambda^2\le3$ 只激活 $n=2$（$\lambda^2=3$ 处 $\log3=2a$ 同样净零）。特别地，**塑性数窗口 $\lambda^2\le\rho=1.3247$ 是纯阿基米德结论，不含任何算术**，不得引为素数项的证据 | **重** | audit_two |

**复核者未查出的项**（三人各自明确报告「无缺陷」）：定理 1 的结构分解与 $C_\lambda$ 的两种写法；符号 $\Theta_\lambda$ 与 Lévy 测度的一致性（阿基米德片与素数片分别核到 $10^{-23}$、$10^{-31}$）；$\lVert P\rVert^2=2\mu_u$、$\lVert N\rVert^2=2\mu_v$（40 位）；反射恒等式与 $\gamma=\frac12$ 的割线方程；推论 25 的五路等价（$1.8\times10^4$ 个随机结构化模型零失败）；Gauss–Radau 的算术本身（节点实、权全正、$R_1\ge\cdots\ge R_{10}$、dps 150 足以吸收 $\operatorname{cond}(H)=2.9\times10^{16}$）；定理 26 的推导。

---

## 5. 修正后的结论

**窗口。** 定理 26 的门槛（修正引擎，$M=1600$）：

$$
\lambda^2\le 2.30506\quad\Longrightarrow\quad\text{A1(ii)}\qquad(\text{阶段 4 报 }2.3050;\ \text{audit_three 独立得 }2.3051)
$$

矩层级 $k\le5$：$\lambda^2\le2.667$（原报 2.6864）。$k\ge6$ 撤回。故按阶段 3 定理 18，

$$
\boxed{\lambda_c\ \ge\ \sqrt{2.667}\ =\ 1.633}\qquad(\text{阶段 2：}\sqrt\rho=1.151;\ \text{阶段 4 曾报 }1.639)
$$

——阶段 4 的窗口推进**基本站住**（$1.151\to1.633$），但最后两位数字与 $k\ge6$ 的外推撤回。

**`A1-P13` 结案（判否）。** 「$\alpha_2$ 的严格下界（保留素数项）」不可能由无素数的解析界给出：最好的两条（$QW_0\succeq QW_0^{\rm arch}-2\sum c_n$；定宇称精化版）比所需松 20–150 倍且随 $\lambda$ 变差。剩下的唯一途径是**验证式数值**（Kato–Temple／Lehmann–Maehly 型的严格包络）。这与推论 33.2 一致：$\alpha_2$ 是算术量，只能算不能界。

**`A1-P14` 结案（证成）。** 定理 35 给出 `W`、$G_N$、$m_0$、$m_1$ 的闭式。于是矩层级的 $k=1$ 层**输入已全部闭式化**（$m_0=2\mu_v$），$k=2$ 层只差 $m_2=\lVert QW_0^-N\rVert^2$。这正面回应了更正 15：矩必须**算**出来，不能从网格上读。

---

