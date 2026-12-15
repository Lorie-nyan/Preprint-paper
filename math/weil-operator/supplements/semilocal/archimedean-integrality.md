---
rev: 10
route: A
area: semilocal
records: []
supersedes: []
outcome: ADVANCE
summary: 阿基米德整性：语料的秩一结构自证所需的恒等式，逐子集整性 $c_{n,I}\in\mathbb Z[1/\sqrt2]$ 由分圆论证逐系数证出（精确核验），`A-INTEGRALITY-ARCHIMEDEAN` 据此成立并替换原有的有误论证。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：c_(n,I)∈Z[1/sqrt2] 的分圆整数交域逐系数证明；原 Cauchy–Binet 整性论证的奇分母缺口及修复；328 个精确系数核验与引理 5.5 所需状态 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# theorem_forty 核验：CCMq24 §5 的式 (53)、引理 5.5、定理 5.6 与「逐子集整性」

> **现行状态**：本文件头部未列索引记录（正文写于 rev 10）。
>
> **正文提到的其它记录**（已退役、已结清、已被取代，或正文所标状态与索引不同的）
>
> - `A-INTEGRALITY-ARCHIMEDEAN` `THM`（正文标作 `THM-COND`）
>
> **更正与补注**（登记于 `records/audit_thirty/corrections.jsonl`；正文不改）
>
> - §2(c) 的前提与 §3 判定的前两条（引理 5.5(iii) 作为剩余的文献依赖）：引理 5.5 的三部分已在语料内证明，(iii) 对一切 $\ell,m$ 成立：`A-SIGMA-INTEGRALITY` `THM`（Legendre 公式的四行论证，对一切素数成立）。`A-INTEGRALITY-ARCHIMEDEAN` 的前提是它，不是 `CCMq24-L5.5`；(c) 的逐子集整性因此不再有文献依赖。

**对象** `99-LOG-FROZEN` §3 `theorem_forty`：`A-INTEGRALITY-ARCHIMEDEAN`（`THM-COND`）中「$c_{n,I}\in\mathbb Z[1/\sqrt2]$」一句承重于工具摘录的 CCMq24 式 (53) 与「定理 5.6 的证明是否逐 $\ell$」。任务：核验，并按结果改判。
**方法（如实记）**：排版版 PDF 仍未能人工翻阅（本会话的网页工具拒绝逐字转录）；做了两件可核的事：(1) 第二次独立的工具摘录（针对性提问，非整段转录）；(2) **把所有承重的公式在本语料内重推或精确复算**，使结论不再依赖摘录的字面。脚本 `route-a/legacy/attempts/semilocal/no-pearson-closure--theorem_forty-exact.py`，输出 `route-a/legacy/attempts/semilocal/no-pearson-closure--theorem_forty.out.txt`。

## 1. 第二次摘录得到的内容（与第一次一致）

- 命题 5.2：$\mathcal A^\pm_n=\sum_{\ell\ge0}\alpha_\ell\,\dfrac{q^{2\ell+1}}{1-q^{2\ell+1}}\,T^\pm_\ell$，$\alpha_\ell=(-4)^{-\ell}\binom{2\ell}\ell$（式 (20)），$T^\pm_\ell=\pm2^{3/2}|\eta^\pm_\ell\rangle\langle\eta^\pm_\ell|$（式 (41)），$\eta_\ell(m)=2^{-m}\sqrt{\binom{2m}m}\,p_\ell(m)$（式 (54)）。
- 式 (53)：$\gamma_{ij}(q)=\sum_\ell(-1)^{j+\ell}2^{3/2-2\ell-i-j}\sqrt{\sigma(\ell,i)\sigma(\ell,j)}\,\dfrac{q^{2\ell+1}}{1-q^{2\ell+1}}$，$\sigma(\ell,m)=\binom{2\ell}\ell\binom{2m}m\,p_\ell(m)^2$（式 (51)）。
- 引理 5.5：(i) $\binom{2k}k\mid\binom{2a}a\binom ak$；(ii) $\binom{2\ell}\ell p_\ell(m)\in\mathbb Z$；(iii) $\sigma(\ell,m)\in\mathbb Z$；证明经 Catalan 数 $2^{2k-1}\binom{1/2}{k}=(-1)^{k-1}C_{k-1}$。
- 定理 5.6：(i) 矩阵元 $\gamma_{ij}$ 的 $q$-展开系数在 $\mathbb Z^{\rm cyc}[\tfrac12]$（分圆整数）；(ii) $\mathrm{Tr}\wedge^m\mathcal A^\pm_n$ 的 $q$-展开系数在 $\mathbb Z[1/\sqrt2]$；(iii) $\Delta_n(q)=D_n(q)/D_n(0)$ 的 $q$-展开系数在 $\mathbb Z[1/\sqrt2]$。**证明结构**：$q^N$ 的系数是 $2\ell+1\mid N$ 的诸 $\ell$-项之和，每项 $\in\mathbb Z^{\rm cyc}[\tfrac12]$，和落在 $\mathbb Z^{\rm cyc}[\tfrac12]\cap\mathbb Q(\sqrt2)=\mathbb Z[1/\sqrt2]$——**整性是对 $\ell$ 求和之后才落进 $\mathbb Z[1/\sqrt2]$ 的**；单个 $\ell$-项一般不在 $\mathbb Q(\sqrt2)$ 内（含 $\sqrt{\sigma(\ell,i)\sigma(\ell,j)}$）。
- 推论 4.2：$a_n^2(q)=(n+\tfrac12)(n+1)\Delta_{n-1}\Delta_{n+1}/\Delta_n^2$。

## 2. 语料内重推与复算

**(a) 式 (53) 的形状是本语料秩一结构的推论（`THM`）**。由 `A-INTEGRALITY-ARCHIMEDEAN` 的秩一分解（$\mathsf V$ 一般），$\ell$-块在阿基米德正交归一基上的矩阵元是 $\pm2\sqrt2\,\alpha_\ell\,\eta_\ell(i)\eta_\ell(j)$，$\eta_\ell(m)=\mathcal P_m(i(2\ell+\tfrac12))$（$\sqrt2$ 来自矩的公共因子 $g(0)=2^{-1/2}$，$2$ 来自 $\gamma\gtrless1$ 的两半）。代入 $\eta_\ell(m)=2^{-m}\sqrt{\binom{2m}m}p_\ell(m)$ 得 $\pm2^{3/2-2\ell-i-j}\sqrt{\sigma(\ell,i)\sigma(\ell,j)}$——**恰为 (53)**。故 (53) 不再是文献依赖。

**(b) 引理 5.5(ii)(iii) 的精确复核**。用 $\mathcal P_m=\tilde P_m/\sqrt{h_m}$（$\tilde P_m$ 首一，$h_m=(2m)!/4^m$）与 $p_\ell(m)=2^m\tilde P_m(i(2\ell+\tfrac12))/(2m-1)!!$（因 $h_m\binom{2m}m=((2m-1)!!)^2$），精确有理数验证：**$\sigma(\ell,m)\in\mathbb Z$ 与 $\binom{2\ell}\ell p_\ell(m)\in\mathbb Z$ 对一切 $\ell,m\le12$ 成立**；样例 $\sigma(0,m)=\binom{2m}m$，$\sigma(1,\cdot)=2,100,972,6760,\dots$，且 $\sigma(\ell,m)=\sigma(m,\ell)$（对称，摘录未提，是复算的额外一致性）。

**(c) 逐子集整性（`THM`，给定引理 5.5(iii)）**。写 $\Delta^{\mathsf V}_n=\sum_Ic_{n,I}\prod_{\ell\in I}L^{\mathsf V}_\ell$。**断言**：$c_{n,I}\in\mathbb Z[1/\sqrt2]$ 对每个 $I$ 单独成立。**证明**（CCMq24 的分圆论证逐系数化）：$c_{n,I}$ 是 $\det(1+\sum_{\ell\in I}L_\ell B_\ell)$ 中 $\prod_{\ell\in I}L_\ell$ 的系数，即 $B_\ell$（$\ell\in I$）矩阵元的多项式，每个矩阵元 $=\pm2^{3/2-2\ell-i-j}\sqrt{\sigma\sigma'}\in\mathbb Z^{\rm cyc}[1/\sqrt2]$（$\sigma\in\mathbb Z$ ⟹ $\sqrt\sigma$ 是分圆域中的代数整数），故 $c_{n,I}\in\mathbb Z^{\rm cyc}[1/\sqrt2]$。另一方面 Gram 公式 $c_{n,I}=\prod_{\ell\in I}(\pm2\sqrt2\alpha_\ell)\det[\langle\eta_\ell,\eta_{\ell'}\rangle_n]_{I\times I}$ 中 $\langle\eta_\ell,\eta_{\ell'}\rangle_n=\sum_{m\le n}\tilde P_m(x_\ell)\tilde P_m(x_{\ell'})/h_m\in\mathbb Q$，故 $c_{n,I}\in2^{|I|/2}\mathbb Q\subset\mathbb Q(\sqrt2)$。交：$\mathbb Z^{\rm cyc}[1/\sqrt2]\cap\mathbb Q(\sqrt2)=\mathbb Z[\sqrt2][1/\sqrt2]=\mathbb Z[1/\sqrt2]$（$\mathbb Z[\sqrt2]$ 整闭）。∎
**精确验证**：偶／奇扇区，Hankel 块 $2..5$，$|I|\le3$，$\ell\le5$，共 $2\times4\times41=328$ 个 $c_{n,I}$，**分母全是 $2$ 的幂**；由此拼出的 $q^N$ 系数（$N\le11$）分母亦全是 $2$ 的幂（与定理 5.6(iii) 相符）。

**(d) 语料原论证有误（已替换）**。`route-a/legacy/attempts/semilocal/moments-and-integrality.md` §3.3 用「Cauchy–Binet 各小行列式共有同一组 $\sqrt{\binom{2\ell}\ell}\sqrt{\binom{2j}j}$ 因子，平方后成整数，其余 $\in\mathbb Z[\tfrac12]$」——最后一步不成立：由引理 5.5(ii) 只能控制到 $\det[p_\ell(j)]_{I\times J}\in\prod_{\ell\in I}\binom{2\ell}\ell^{-1}\mathbb Z$，平方后分母 $\prod\binom{2\ell}\ell^2$，而 $\prod\alpha_\ell$ 只补一个 $\prod\binom{2\ell}\ell$，**奇分母未被排除**。（本文件第一版数值因 $\sqrt2$ 归一化错误还「看到」了奇分母 $23,115,1753,\dots$，改正后全部消失——两次失误都留档。）正确的论证是 (c)。

## 3. 判定

- **`theorem_forty` 结案**：(53) 已由语料自证；引理 5.5(ii)(iii) 精确复核到 $\ell,m\le12$；定理 5.6 的证明结构经第二次摘录确认；逐子集整性由 (c) 证成并精确验证。**剩余的文献依赖只有引理 5.5(iii) 的一般 $\ell,m$**（登记为新记录 `CCMq24-L5.5`，`THM`，note 注明「两次工具摘录＋精确复核到 12，排版版未翻阅」）。
- **`A-INTEGRALITY-ARCHIMEDEAN`**：`THM-COND` → **`THM`**（前提由 `theorem_forty` 换成 `CCMq24-L5.5`），concl 中 §3.3 的论证替换为 (c)；并加强为逐子集整性（比定理 5.6 字面更强的陈述，本语料证明）。
- **数学上没有变化的**：整性是阿基米德的（`theorem_eleven` 判否的理由）、$r\ge2$ 无 $q$-展开——均不依赖 theorem_forty。
