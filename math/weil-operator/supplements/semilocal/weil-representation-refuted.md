---
rev: 10
route: A
area: semilocal
records: [A-WEILREP-NO-PADIC-LIE, A-WEILREP-ONLY-POLY-G, BLOCKED-A-WEIL-REPRESENTATION]
supersedes: []
outcome: REFUTED
summary: $\mathrm{SL}_2(\mathbb A_{\mathsf V})$ 的 Weil 表示的包络代数与单个群元在半局部舞台上只贡献 $\mathbb C[\mathsf G]$（`A-WEILREP-ONLY-POLY-G`、`A-WEILREP-NO-PADIC-LIE`），$\lambda^2X$ 在其中没有来源（`BLOCKED-A-WEIL-REPRESENTATION`）；附属于该表示的算子见 `route-a/legacy/attempts/semilocal/adelic-heun-candidate.md`。
---

> 2026-10-25：为 adelic-Heun 与有限位下降论证保留本稿的独有代数证明。顶部后续更正限定包络代数及单群元的像；不排除附属算子构造。原登记与本次复核是两件事，本次仅迁移，未独立认证全部证明。

# `B2` · `theorem_forty_six`（前提 S）的核验：$\mathrm{SL}_2(\mathbb A_{\mathsf V})$ 的 Weil 表示在半局部舞台上只能贡献 $G$ 的多项式

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-WEILREP-NO-PADIC-LIE` `THM`
> - `A-WEILREP-ONLY-POLY-G` `THM`
> - `BLOCKED-A-WEIL-REPRESENTATION` `WARN`
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - CLAIM C4 与 §4 判定的第 2 点：「$\lambda^2X$ 这一项在该表示里没有来源」只对 $U(\mathfrak{sl}_2(\mathbb R))$ 的像与单个群元成立，即定理 2、推论 2.2 的范围（§7 已限定为「一条具体路径」）。附属于该表示所生成的 von Neumann 代数的算子不在此列：乘以 $\lvert x\rvert^2_{\mathsf V}$ 附属于幂幺根的像，因乘积公式而 $\Gamma$-不变，落到舞台上（`A-ADELIC-HEUN-CANDIDATE`），这是 §5.3 的 (1) 的一个无界版本；该候选另因禁带与非局部性判否（`BLOCKED-A-ADELIC-HEUN`）。

**动作**：写出 $\mathrm{SL}_2(\mathbb A_{\mathsf V})$ Weil 表示的 $\mathfrak{sl}_2$ 生成元在 $K_{\mathsf V}$-不变部分 $L^2(\mathbb R_+^\times,d^\ast u)$ 上的形式，判定前提 S。

---

## CLAIM

- **C1**（定理 1）：$\mathrm{SL}_2(\mathbb A_{\mathsf V})$ 作为实李群的李代数**就是** $\mathfrak{sl}_2(\mathbb R)$——有限位因子全不连通，且在任何光滑表示上 $\mathfrak{sl}_2(\mathbb Q_p)$ 的导出作用**恒为零**。故 $\omega(k)=\varpi_\infty(k)\otimes 1$：**椭圆生成元不含任何有限位信息**，$\omega(\mathfrak h^2+4\pi\lambda^2k-\tfrac14)=W^{(\infty)}_\lambda\otimes1$。
- **C2**（定理 2）：造出舞台的两道手续——对 $\Gamma=\mathrm{GL}_1(\mathbb Q_{\mathsf V})$ 取商、对 $K_{\mathsf V}$ 取不变部分——在 $\mathrm{SL}_2$ 内部**都是对角环面元素**（$m(q)$、$m(u)$）。故能落到舞台上的包络代数元恰是 $U(\mathfrak{sl}_2)^{\mathrm{Ad}\,T}=\mathbb C[h,C]$，而 Weil 表示里 Casimir 是标量 $-\tfrac34$，于是**像恰为 $\mathbb C[G]$**。
- **C3**（定理 3）：循环对 $(\mathsf G,\xi)$ 的数算子 $N_\xi$ **不是 $\mathsf G$ 的任何 Borel 函数**（$\mathsf G$ 在舞台上谱单且纯绝对连续，故 $f(\mathsf G)$ 的本征空间维数只能是 $0$ 或 $\infty$，永不为 $1$）。
- **C4（判定）**：**前提 S 假。** 且假得比「形状不对」更彻底：$-\mathsf G^2$ 这一项**是**该表示给的（$h^2\in\mathbb C[h]$，这就是「$h$ 仍是 $\mathsf G$」的理由），而 $\lambda^2X$ 这一项**在该表示里没有来源**。
- **C5（分界线）**：$\mathrm{Ad}(m(q))k=k\iff q^2=1$。$\mathsf V_f=\emptyset$ 时 $\Gamma=\{\pm1\}$ 而 $m(-1)=-1$ **中心**，约束是空的——这就是 `CCM24-P5.1` 在阿基米德位成立的全部理由；**加进第一个有限位，$\Gamma$ 就含无穷阶元，约束立刻生效**。P5.1 是一个**单位点现象**。
- **C6（机制）**：Euler 因子 $L_p$ 正是沿 $p^{\mathbb Z}$ 方向的求和 $\int_{\mathbb Z_p\setminus0}|x|_p^{z}d^\ast x=\sum_{n\ge0}p^{-nz}=(1-p^{-z})^{-1}$，而把该方向折进 $\mathbb R_+^\times$ 的正是 $\Gamma\ni p$——**同一个元素 $m(p)$，一边生出局部因子，一边杀死椭圆生成元**。

## HYP

- **(H1)** 记号与舞台取自档案 (P10)(P11)(P14)：$\mathbb A_{\mathsf V}=\prod_{v\in\mathsf V}\mathbb Q_v$，$\Gamma=\mathrm{GL}_1(\mathbb Q_{\mathsf V})$（$\mathsf V$-单位），$X_{\mathsf V}=\mathbb A_{\mathsf V}/\Gamma$，$C_{\mathsf V}\cong\mathbb R_+^\times\times K_{\mathsf V}$，$L^2(X_{\mathsf V})^{K_{\mathsf V}}\cong L^2(\mathbb R_+^\times,d^\ast u)$；$\varpi(h)=x\partial_x+\tfrac12$、$\varpi(e_+)=i\pi x^2$、$\varpi(e_-)=\tfrac i{4\pi}\partial_x^2$、$k=i(e_--e_+)$。这些是**定义**，不是待证之物。
- **(H2)** Weil 表示的标准局部公式 $\omega(m(a))f(x)=\chi(a)|a|^{1/2}f(ax)$。论证**只用到 $\mathrm{Ad}$**，故其中的标量特征 $\chi$ 是否平凡**不承重**（共轭时相消）。
- **(H3)** 所核的是**前提 S 的字面内容**：「`CCM24-GAP-WEILREP` 所许诺的第二候选在 $K_{\mathsf V}$-不变部分上具形状 $-\mathsf G^2+\lambda^2X$，即它是 `CCM24-P5.1` 的半局部照搬」。⛔ **本文没有、也不可能读到那篇尚未写出的论文**；本文证的是「照搬不可能」，不是「作者将写的东西必然失败」。§5.3 列出本文**不**排除的构造。

## DEP

`CCM24-P5.1`、`CCM24-GAP-WEILREP`、`CCM24-T1-S4`、`A-ANSATZ-LOCALITY-GENERAL`、`A-NO-COMMUTATION`、`A-LOCAL-N-IS-MP`、`B-LEVEL-MISMATCH`；登记项 `theorem_forty_six`（前提 S）、`theorem_forty_two`（前提 R）。

---

## §0 舞台：两道手续，都是环面

由 (P10)：$\mathbb A_{\mathsf V}=\prod_{v\in\mathsf V}\mathbb Q_v$，$\Gamma=\{\pm p_1^{n_1}\cdots p_k^{n_k}\}$ 是 $\mathsf V$-单位群。由乘积公式，$q\in\Gamma\Rightarrow|q|_{\mathsf V}=1$，故 $\Gamma\subset\ker(\mathrm{Mod}_{\mathsf V})$，且
$$C_{\mathsf V}=\mathrm{GL}_1(\mathbb A_{\mathsf V})/\Gamma\;\cong\;\mathbb R_+^\times\times K_{\mathsf V},\qquad K_{\mathsf V}=\{\pm1\}\times\prod_{p\in\mathsf V_f}\mathbb Z_p^\times .$$
于是 $L^2(X_{\mathsf V})^{K_{\mathsf V}}\cong L^2(\mathbb R_+^\times,d^\ast u)$——**这就是问题里那个舞台**，而它是两道手续的产物：

| 手续 | 在 $\mathrm{SL}_2(\mathbb A_{\mathsf V})$ 内部是什么 |
|---|---|
| (a) 对 $\Gamma$ 取商 | 由 (H2)，$\omega(m(q))f(x)=\chi(q)f(qx)$（$|q|_{\mathsf V}=1$），即 $\Gamma$-作用**就是**环面元素 $m(q)=\mathrm{diag}(q,q^{-1})$ 的像 |
| (b) 对 $K_{\mathsf V}$ 取不变部分 | 同理是环面元素 $m(u)$，$u\in K_{\mathsf V}$ 的像 |

**两道手续都住在对角环面 $T(\mathbb A_{\mathsf V})$ 里。** 整篇文章就是这一句的后果。

⚠️ 顺带记明一处常见误读：$\mathbb R_+^\times$ 只经**阿基米德分量**嵌入 $\mathbb A_{\mathsf V}^\times$（正实数不能乘 $\mathbb Q_p$），故 $\mathsf G$ 的单参数群是阿基米德标度；是 $\Gamma$ 把 $p$-进标度与它认同起来的。**没有 $\Gamma$，$L^2(\mathbb A_{\mathsf V})^{K_{\mathsf V}}\cong L^2(\mathbb R_+^\times)\otimes\ell^2(\mathbb Z)^{\otimes r}$，多出一个 $\ell^2(\mathbb Z^r)$ 因子。**

## §1 定理 1：椭圆生成元不含任何有限位信息

**定理 1.** $\mathrm{SL}_2(\mathbb A_{\mathsf V})=\mathrm{SL}_2(\mathbb R)\times\prod_{p\in\mathsf V_f}\mathrm{SL}_2(\mathbb Q_p)$ 作为实李群的李代数是 $\mathfrak{sl}_2(\mathbb R)$。故在 Weil 表示 $\omega$（metaplectic 覆叠上）中
$$\omega(h)=\varpi_\infty(h)\otimes1=iS_\infty\otimes1,\qquad \omega(k)=\varpi_\infty(k)\otimes1=\Bigl(\pi x^2-\tfrac1{4\pi}\partial_x^2\Bigr)\otimes1,$$
从而
$$\omega\bigl(h^2+4\pi\lambda^2k-\tfrac14\bigr)=W^{(\infty)}_\lambda\otimes 1 .$$

*证明.* 两条独立的理由，结论相同。
**(i) 拓扑**：$\mathrm{SL}_2(\mathbb Q_p)$ 全不连通，单位连通分支平凡，作为实李群维数为 $0$；乘积的实李代数因此只有阿基米德一份。metaplectic 覆叠是中心扩张，不改变连通性与李代数。
**(ii) 表示论**（更强，且不依赖把哪个域当系数域）：$\omega_p$ 在稠密的 Bruhat–Schwartz 向量上是**光滑**表示，每个向量被某开紧子群固定，故 $t\mapsto\omega_p(\exp(tX))v$ 在 $t=0$ 附近**局部常值**，导出作用 $\equiv0$。$L^2(\mathbb Q_p)$ 是复 Hilbert 空间，没有 $\mathbb Q_p$-结构，$\mathfrak{sl}_2(\mathbb Q_p)\otimes_{\mathbb Q_p}\mathbb C$ 无从作用。$\blacksquare$

**推论 1.1（有限位的「椭圆方向」是有限循环群）.** 与 $\infty$ 处圆周 $\mathrm{SO}(2)$ 对应的，是 Weyl 元 $w\in\mathrm{SL}_2(\mathbb Z_p)$，$\omega_p(w)=\gamma_p\cdot F_p$。有 $F_p^2=$ 宇称、$F_p^4=1$；而在 $\mathbb Z_p^\times$-不变部分上宇称是恒等（$-1\in\mathbb Z_p^\times$），故
$$\bigl(F_p\bigr|_{L^2(\mathbb Q_p)^{\mathbb Z_p^\times}}\bigr)^2=1 .$$
**即：在 $K_p$-不变部分上，椭圆方向给出的是 $\mathbb Z/2$ 分次，本征值只有 $\pm1$、各具无穷重数。** 数算子需要 $\mathbb N$ 分次且本征值单——$p$-进侧供不出。
（数值：$p=2,3,5$ 的有限模型 $\mathbb Z/p^L$，$F$ 保持不变部分、其上平方为 $1$、本征值集恰 $\{\pm1\}$——见 `route-a/legacy/attempts/semilocal/weil-representation.out.txt` 第 [5] 段。）

> ★ **对比 $\infty$**：$F_\infty$ 在偶部分上同样是对合。差别不在 $F$，而在**它是否坐在一个连续单参数群里**：$\infty$ 处 $F_\infty=\varpi(r_{\pi/2})$，$r_\theta$ 是圆周，其生成元就是谱为 $\{n+\tfrac12\}$ 的 Hermite 算子；$p$ 处 $w$ 生成有限循环群，**「对数」不定**（任何分支都可给每个本征空间任意加整数），而那些本征空间是无穷维的。

**推论 1.2（与辛空间大小无关）.** 定理 1 只用到「有限位不贡献实李代数」，故换成 $\mathrm{Sp}_{2n}(\mathbb A_{\mathsf V})$、或对偶对 $(\mathrm{SL}_2,O(V))$ 取 $\dim V=n>1$，结论**逐字不变**：椭圆生成元仍只是阿基米德的 $n$ 维谐振子 $\otimes\,1$。这与 `B-LEVEL-MISMATCH` 的「半局部化不改变辛秩」是同一件事的两种说法。

## §2 定理 2：只有 $\mathbb C[\mathsf G]$ 落到舞台上

算子 $A$ 在 $L^2(\mathbb A_{\mathsf V})$ 上诱导 $L^2(X_{\mathsf V})$ 上的算子，当且仅当其核是 $\Gamma$-不变的，即 $[A,\omega(m(q))]=0$ 对一切 $q\in\Gamma$；再保持 $K_{\mathsf V}$-不变部分需 $[A,\omega(m(u))]=0$。对 $A=\omega(Y)$、$Y\in U(\mathfrak{sl}_2(\mathbb R))$，由 $\omega(m(a))\omega(Y)\omega(m(a))^{-1}=\omega(\mathrm{Ad}(m(a))Y)$（标量特征相消，故 (H2) 不承重），条件即 $\mathrm{Ad}$-不变性。

**引理 2.1.** $\mathrm{Ad}(m(a))h=h$，$\mathrm{Ad}(m(a))e_\pm=a^{\pm2}e_\pm$，故在 PBW 基上 $\mathrm{Ad}(m(a))\,e_+^ih^je_-^l=a^{2(i-l)}e_+^ih^je_-^l$。
**(α)** $u\in K_{\mathsf V}$ 的阿基米德分量是 $\pm1$，故 $\mathrm{Ad}(m(u))|_{\mathfrak{sl}_2(\mathbb R)}=\mathrm{id}$：**手续 (b) 对 $U(\mathfrak{sl}_2(\mathbb R))$ 不加任何条件。**
**(β)** $q\in\Gamma$ 的阿基米德分量是有理数 $q$。若 $\mathsf V_f=\emptyset$ 则 $q=\pm1$，$q^2=1$，同样无条件——**这就是 P5.1 成立的理由**。若 $\mathsf V_f\ne\emptyset$ 则 $\Gamma\ni p$ 无穷阶，$p^{2(i-l)}=1\Rightarrow i=l$。

**定理 2.** 设 $\mathsf V_f\ne\emptyset$。则
$$\{\,Y\in U(\mathfrak{sl}_2(\mathbb R)):\omega(Y)\ \text{落到}\ L^2(X_{\mathsf V})^{K_{\mathsf V}}\,\}=U(\mathfrak{sl}_2)^{\mathrm{Ad}\,T}=\mathbb C[h,C],$$
（零权空间 $=$ Cartan 的中心化子 $=\mathbb C[h,C]$，Harish-Chandra；$e_+e_-=\tfrac14(C-h^2+2h)$），而 Weil 表示中 $\varpi(C)=-\tfrac34$ 是**标量**。故
$$\boxed{\ \omega\bigl(U(\mathfrak{sl}_2(\mathbb R))\bigr)\cap\{\text{落到舞台的算子}\}=\mathbb C[\mathsf G].\ }$$
（数值核验：$\varpi(C)+\tfrac34$ 在 $400$ 维 Hermite 截断上 $\le5\times10^{-11}$；$e_+e_-=\tfrac14(C-h^2+2h)$ 成立；$\|[D_q,\varpi(k)]\|$ 在前六个 Hermite 模上对 $q=2,3$ 分别为 $3.419$、$3.450$，$q=1$ 为 $0$——`route-a/legacy/attempts/semilocal/weil-representation.out.txt` 第 [2][3] 段。）

**推论 2.2（群元素也不多给）.** 对 $g\in\mathrm{SL}_2(\mathbb A_{\mathsf V})$，$\omega(g)$ 落到舞台需 $g$ 中心化 $m(q)$（模中心）。$q\ne\pm1$ 时 $m(q)$ 正则半单，其中心化子是 $T(\mathbb A_{\mathsf V})$（$g m(q)g^{-1}=-m(q)=m(-q)$ 不可能：本征值 $\{q,q^{-1}\}\ne\{-q,-q^{-1}\}$）。而 $T(\mathbb A_{\mathsf V})$ 在舞台上的像，经 (a)(b) 两道手续恰塌成 $\mathbb R_+^\times$，即 $\mathsf G$ 的单参数群。**群元素路线与李代数路线给出同一个答案。**

## §3 定理 3：数算子不是 $\mathsf G$ 的函数

**定理 3.** 在 $L^2(\mathbb R_+^\times,d^\ast u)$ 上，$\mathsf G=-iu\partial_u$ 经 Mellin 变换酉等价于 $L^2(\mathbb R,ds)$ 上的乘以 $s$，谱**单且纯绝对连续**。故对任何 Borel 函数 $f$，$f(\mathsf G)$ 在 $c$ 处的本征空间是 $\mathbf 1_{f^{-1}(c)}(\mathsf G)\mathcal H$，维数为 $0$（当 $|f^{-1}(c)|=0$）或 $\infty$（当 $|f^{-1}(c)|>0$），**永不为 $1$**。而循环对 $(\mathsf G,\xi)$ 的数算子 $N_\xi$ 的本征值 $0,1,2,\dots$ 各**单**。⟹ $N_\xi$ 不是 $\mathsf G$ 的任何 Borel 函数，特别地 $N_\xi\notin\mathbb C[\mathsf G]$。$\blacksquare$

## §4 判定：前提 S 假

把三条合起来：

1. **$-\mathsf G^2$ 这一项确实来自该表示**：$h^2\in\mathbb C[h]$，而 $h$ 张成对角环面的李代数——**唯一同时通过两道手续的方向**。这就是「$h$ 应仍是 $\mathsf G$」的确切理由，问题里的这半句**是对的**。
2. **$\lambda^2X$ 这一项没有来源**：由定理 2 能落到舞台的只有 $\mathbb C[\mathsf G]$，由定理 3 数算子不在其中。
3. **不取商也不行**：若拒绝手续 (a)(b)、留在 $L^2(\mathbb A_{\mathsf V})$ 上，则由定理 1 该表示给出的恰是 $W^{(\infty)}_\lambda\otimes1$，**$\mathsf V_f$ 完全不出现**；且那里 $\mathsf G=S_\infty\otimes1$ 的谱重数为 $\infty$（$\otimes_p L^2(\mathbb Q_p)$ 原封未动），**没有循环向量，循环对根本不存在**。

> ⛔ **前提 S 假。** 而且假的方式值得记清楚：**不是「候选的形状不是 $-\mathsf G^2+\lambda^2X$」，而是「该表示在那个舞台上除了 $\mathsf G$ 的多项式什么也给不出」。** S 的两半里，对的那半和错的那半**出于同一个理由**：能通过两道环面手续的只有环面方向。

★ **分界线（推论 C5）**：$\mathrm{Ad}(m(q))k=k\iff q^2=1$。$\mathsf V=\{\infty\}$ 时 $\Gamma=\{\pm1\}$，$m(-1)=-1$ 是 $\mathrm{SL}_2$ 的**中心**，约束空；**第一个有限位一进来，$\Gamma$ 就含无穷阶元，椭圆生成元立刻失去不变性。** `CCM24-P5.1` 之所以在阿基米德位是一条干净的包络代数恒等式，正因为那里 $\Gamma$ 是中心的。**P5.1 是单位点现象，而 B2 要的恰是多位点。**

★ **机制（C6）**：局部因子从哪来？
$$\int_{\mathbb Z_p\setminus\{0\}}|x|_p^{z}\,d^\ast x=\sum_{n\ge0}p^{-nz}=(1-p^{-z})^{-1}=L_p(z),\qquad z=\tfrac12+is,$$
即 $L_p$ 是沿 $p^{\mathbb Z}$（赋值）方向的生成函数；而把该方向折进 $\mathbb R_+^\times$、使 $\mathsf G$ 的谱测度变成 $dm_{\mathsf V}=|\prod_vL_v(\tfrac12-is)|^2ds$（`CCM24-T1-S4`）的，正是 $\Gamma\ni p$。**同一个元素 $m(p)$：一边生出 Euler 因子，一边杀死椭圆生成元。** 这不是巧合，是同一个环面方向的两种用法——而 B2 想让它同时做两件相反的事。

## §5 对 B2 与语料的后果

### 5.1 好消息（用户预判的那一侧，成立）

前提 S 假 ⟹ `A-ANSATZ-LOCALITY-GENERAL` 的命题 C **不适用于 B2 的候选**。故：

- **B2 强形式的先验判否撤销。**
- `04-PROBLEMS` B1 卡片拆分段的 (β)「换 ansatz（B2）」**恢复为出路**（就命题 C 而言）。
- B2 的 CRUX 不必添「同一即坏消息」那句。
- 「B1.4 对强形式可以免试」撤销：**B1.4 重新是 B2 的验收**。

### 5.2 坏消息（不在那个二分里，须与好消息分开记）

S 之所以假，**不是因为候选另有更好的形状，而是因为被点名的构造在那个舞台上造不出任何东西**。故：

- `CCM24-GAP-WEILREP` 应由「宣告了、未按字面兑现」**锐化**为「宣告了；**字面照搬不可能**；缺的是 $\lambda^2X$ 这一项的来源」。
- **B2 的可行性下调，不是上调。** 判否被撤销与构造被堵死是两件不同的事，二者同时发生。
- 方向 B 的依赖图应改：B2 现在**不**能仅凭「Weil 表示会给出第二候选」而被计为活路；它需要先交付一个**新的**局部因子来源。

⚠️ **不要读反，也不要读过头**：用户的提醒是「S 假对 B2 有利」——就命题 C 而言确实如此，§5.1 照实记。但把 §5.1 单独抽出来当成「B2 前景转好」是错的：§5.2 是同一次计算的另一半。

### 5.3 本文**不**排除的构造（B2 若要活，必须走其中之一，且都要先交付一个新对象）

1. **不用李代数、用有限位的群元素／Hecke 代数携带局部因子。** 推论 2.2 说单个 $\omega(g)$ 不行；但**对 $\mathrm{SL}_2(\mathbb A_{\mathsf V})$ 上的测度积分** $\omega(\varphi)=\int\varphi(g)\omega(g)dg$、且 $\varphi$ 在 $m(\Gamma)$-共轭下不变，本文未逐一排除。**第一交付物**：这样一个 $\varphi$，及其 $\omega(\varphi)$ 在舞台上不落在 $\mathbb C[\mathsf G]$ 里的证明。
2. **换舞台**：放弃 $\Gamma$-商或 $K_{\mathsf V}$-不变。代价由定理 1 与 §4(3) 给出：那里没有 Euler 因子，也没有循环对。**第一交付物**：一个既保留 $\mathrm{SL}_2(\mathbb A_{\mathsf V})$ 作用、又使 $\mathsf G$ 谱单的空间。本文认为这两条互斥，但未证。
3. **改 $-\mathsf G^2$ 这一项**。这是 `A-ANSATZ-LOCALITY-GENERAL` 命题 C 早就指出的那条真出路，与 B2 无关。
4. **加性 $\Theta$ 方向**：$\mathrm{SL}_2(\mathbb Q_{\mathsf V})$ 的 Weil 表示保持泛函 $\Theta(\varphi)=\sum_{q\in\mathbb Q_{\mathsf V}}\varphi(q)$（Poisson 求和），这是**加性**格，与本文处理的**乘性** $\Gamma$-商是不同的结构。本文**未**分析这条路线。⚠️ 但注意 `B-COKER-MISLOCATED` 与 `C98-GAP-GTF` 已经在加性侧留下账，不要以为那边是空地。

## §6 索引与卡片改动

| 动作 | 记录 |
|---|---|
| **新建** | `A-WEILREP-NO-PADIC-LIE` `THM`（定理 1 ＋ 推论 1.1／1.2）；`A-WEILREP-ONLY-POLY-G` `THM`（定理 2 ＋ 定理 3 ＋ 判定 S 假） |
| **改 `hyp` ＋ 改名 ＋ 缩范围** | `A-ANSATZ-LOCALITY-GENERAL`：删前提 S；名称里「hence B2's strong-form reading is refuted a priori」**删**；三条「CONSEQUENCES FOR THE CARDS」**撤销**。命题 C 本身在前提 R 下存活，但**现在没有已知实例**（除 CCM24 自己的 $W_{\lambda,\mathsf V}$，那已是 `A-NO-COMMUTATION`），价值相应下调 |
| **锐化** | `CCM24-GAP-WEILREP`（`OPEN`）：缺的不是「还没写」，是「$\lambda^2X$ 的来源」 |
| **改 `note`** | `CCM24-P5.1`（单位点现象，$\Gamma$ 中心）；`A-NO-COMMUTATION`（其出路 (β) 的措辞「让 $p$-adic Weil 表示承载局部因子」已被本文判否）；`CCM24-T1-S4`（Euler 因子来自 $\Gamma$-折叠，与杀死 $k$ 是同一操作） |
| **登记簿** | `theorem_forty_six` 划删除线结案（判定：**S 假**） |

## §7 本文未做、且不得由本文推出

- ⛔ **不判否 B2 的目标。** B2 要的是「内蕴的表示论定义」；本文证的是**一条具体路径**（$\mathrm{SL}_2(\mathbb A_{\mathsf V})$ 的李代数／包络代数，在 $K_{\mathsf V}$-不变舞台上）不通。§5.3 的四条未被排除。
- ⛔ **不读那篇未写出的论文。** (H3)。作者可能做的是别的事。
- ⛔ **不得由「S 假」推出「B2 强形式成立」**。撤销一条判否不是证明它的反面：强形式仍未决，且现在**连候选都没有**。
- ⛔ **不触碰 `UNVER-PEETRE-LOCALITY`（前提 R）**。命题 C 仍挂在它上面。
- ⛔ 本文全部结论**不使用任何关于零点位置的知识**，也不产生任何关于 RH 的断言。合规声明：依赖链上非 `THM` 输入为空（定理 1–3 的输入只有 (P10)(P11)(P14) 的定义与标准的 Weil 表示公式）。

