---
rev: 10
route: A
area: finite
records: [A-BLIND-HYPERPLANE, A-BS-WINDOW, A-GAP-ND, A-MOMENT-HIERARCHY, A-SINGLE-POLE-CRITERION]
supersedes: []
outcome: ADVANCE
summary: 极点项的盲平面：$\Pi$ 的二次型在 $(u^{1/2})^\perp$ 上恒为零，故 A1(ii) $\iff\epsilon_1<\nu_1$（`A-BLIND-HYPERPLANE`）；Birman–Schwinger 窗口（`A-BS-WINDOW`）、单极点判据（`A-SINGLE-POLE-CRITERION`）与无固定损失的矩层级（`A-MOMENT-HIERARCHY`）。其中的部分读法由 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 复核改定，见横幅。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：定理27′在矩问题确定性下的全阶收敛/完备性及相关前提；(SUF) 与 Grönwall 的数值诊断、经更正的各阶阈值和实际旧矩表。新稿明确只证明有限阶充分证书。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# A1 阶段 4：极点项的盲平面、单极点判据，与矩层级

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 10，其中的状态标注与此不同时以此为准）
>
> - `A-BLIND-HYPERPLANE` `THM`
> - `A-BS-WINDOW` `THM-COND`；前提 `UNVER-ODD-SECTOR-TESTS` `OPEN`
> - `A-GAP-ND` `OPEN`
> - `A-MOMENT-HIERARCHY` `THM-COND`；前提 `UNVER-ODD-SECTOR-TESTS` `OPEN`
> - `A-SINGLE-POLE-CRITERION` `THM-COND`；前提 `A-GAP-ND-INFDIM` `OPEN`

**GOAL** A1（`CCM25-GAP1`）· **阶段 4**（计划：从「对一个 $\lambda$」到「对一切 $\lambda$」，含 P4.1–P4.4；并执行阶段 3 结尾登记的两条入口）


> ⛔⛔ **本文件已被 历史记录的对抗式复核部分推翻。读本文前先读 `route-a/legacy/attempts/finite/completeness-obstruction.md` §4 的更正清单。** 摘要：
>
> 1. ⛔ **§3 的「完全显式窗口 $\lambda^{2}\le2.0979$」作废**——其依据「素数块整体 $\succeq0$ 故 $\alpha_2\ge\alpha_2^{\rm arch}$」不成立（素数可以从 Dirichlet **型**中丢掉，但不能从 $C_\lambda$ 中丢掉）。不等式本身实测为真，状态改 `OPEN`。
> 2. ⛔ **表 D 的 $k\ge6$ 门槛（2.7496、2.9190、3.0634）撤回**；$k=2..5$ 降为 2.449、2.543、2.611、2.667（三位有效数字）。**因此本文 §7 的 $\lambda_c\ge\sqrt{2.6864}=1.6390$ 应读作 $\lambda_c\ge\sqrt{2.667}=1.633$。**
> 3. ⛔ **命题 28 的 $3\times3$ 模型 Gram 不相容**（$E_\pm$ 的 Gram 在任何区间上都不可由 $e^{\pm x/2}$ 实现），由 历史记录的命题 36 替代；**结论不变**。
> 4. ⚠️ **引理 23 的「$\Pi$ 在 $E_+^{\perp}$ 上恒为零」只对二次型成立**（算子 $\Pi v=\langle E_-,v\rangle E_+\ne0$，$\ker\Pi$ 余维 2）。下游只用二次型，结论不变。
> 5. ⚠️ **引理 25.0 的假设在无穷维下不足**，须改为 $n_-(T)=1$（本问题由紧预解式保证）。
> 6. ⚠️ **全部数值受引擎 bug 影响**（`Wtail` 截断在 4000 项，而 $W$ 在 $s\to0$ 对数发散，误差随网格加密而**增大**）。修正后 $T26$ 门槛为 $\lambda^{2}\le2.30506$（原报 2.3050，基本不变）；$\epsilon_1$ 在 $\lambda^{2}\gtrsim2.6$ 处**没有有效数字**，表 A、E 中该段的 $\epsilon_1$ 不可引用。
> 7. ⚠️ **最重要**：本文全部定理都通过了控制对象检验，而 历史记录证明**这恰恰意味着它们不足以做完 A1(ii)**（完备性障碍）。`A1-P13` 已判否。
> 8. ⭐ **`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md`**：推论 25 的**形式 5（Birman–Schwinger）不需要 (W)、(ND) 或 $\epsilon_1<\mu_\star$**——对每个 $\lambda$，A1(ii) $\iff[\epsilon_1<\alpha_2\wedge\tfrac12\langle N,(QW_0^{-}-\epsilon_1)^{-1}N\rangle<1]$，证明只用奇扇区的一维久期方程（`A-BS-UNCONDITIONAL`）；经形式 2–4 导出它是弯路。于是定理 26、27 的蕴含式**无条件**。(ND)（`A1-P11`）只在形式 2–4 里承重，且**不能**由 (W)＋割线单调性得出（audit_one 的反模型）。`A1-P14` 的闭式见历史记录，但其 $m_1$ 表值偏低 $0.1$–$0.2\%$（`route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` 更正）。

> **归属**：A1 **第五次尝试**（共 6 轮）。本文件是历史记录。`history/corpus-audit_thirty/frozen/99-LOG-FROZEN.md` 中本 campaign 的五条条目以「第 k 轮」为主排序键——它们的日期早于上一条 2026-09-20，是因为本日志按**追加顺序**而非日期排序（与 C2′ 攻坚包并入时相同）。


⚠️ **记号**：本文的 $\mu_0<\mu_\star$ 指 $QW_0$ 的（**全宇称**）最低两个特征值，$\mu_\star=\min(\lambda_1(QW_0^+),\alpha_2)$；这与阶段 1–2 表 F、阶段 3 表 E 中按**奇扇区**编号的 $\mu_k$ 不是同一套记号。$\alpha_2=\min\operatorname{Sp}QW_0^-$ 两处一致。

**承接** 阶段 1–2（定理 1–14：Lévy–Dirichlet 结构、塑性数窗口、割线归约）；阶段 3（引理 15–推论 22：扇区单调性与连续性、无交叉归约、导数双射与 (PW) 不等式）。编号自**引理 23** 续起。

---

## CLAIM

- **CLAIM 23（极点项的双曲结构，拟证 `THM`）** 秩二极点项 $\Pi$ 等于 $\lvert E_+\rangle\langle E_-\rvert+\lvert E_-\rangle\langle E_+\rvert$，其中 $E_\pm(x)=e^{\pm x/2}$（乘法变量下即 $u^{\pm1/2}$）。因此 $\langle v,\Pi v\rangle=2\langle E_+,v\rangle\langle E_-,v\rangle$，**$\Pi$ 在余维一的超平面 $E_+^{\perp}$ 上恒为零**。
- **CLAIM 24（单极点判据，拟证 `THM`）** 记 $\nu_1:=\inf\{\mathcal R_{QW_\lambda}[v]:0\ne v\perp E_+\}$。则 A1(ii) $\iff\epsilon_1<\nu_1$。
- **CLAIM 25（四个等价形式，拟证 `THM`）** 在 $\epsilon_1<\mu_\star$ 时，上式又等价于 $QW_0-\epsilon_1\succ0$ 于 $E_+^\perp$；等价于 $A(\epsilon_1):=\langle E_+,(QW_0-\epsilon_1)^{-1}E_+\rangle<0$；等价于 Birman–Schwinger 数 $\tfrac12\langle N,(QW_0^--\epsilon_1)^{-1}N\rangle<1$。
- **CLAIM 26（Birman–Schwinger 窗口，拟证 `THM`）** 若 $\mu_v<\alpha_2-\epsilon_1$（$\mu_v=\tfrac12\lVert N\rVert^2$ 为 W-b 的量）则 A1(ii)。
- **CLAIM 27（矩层级，拟证 `THM`＋`THM-CA`）** 由 $\rho_N$ 的低阶矩与 $\alpha_2$ 的下界可构造一列 Gauss–Radau 上界 $R_1\ge R_2\ge\cdots$，$R_k<1\Rightarrow$ A1(ii)；且该判别法**无固定损失**（$R_k\downarrow$ 真值）。
- **CLAIM 28（三项判否）** (a) Poincaré 型充分条件 (SUF) 在 $\lambda^2\ge2.2$ 处**为假**；(b) 对 $\Theta=1-R$ 的 Grönwall 路线**结构上不成立**；(c) 阶段 3 入口 2 所设想的「软性排除交叉」**被一个 $3\times3$ 反例判否**。

---

## HYP · DEP

- **(H1)–(H5)** 同阶段 1–3。
- **(W)** 弱化变体（用户历史记录指示：当定理）。$QW_0=\mathcal A_\lambda-C_\lambda$ 是**不可约** Dirichlet 型减常数，故其谱底 $\mu_0$ **单**，本征函数 $\psi_0>0$ a.e.（从而是偶的）。本阶段只用这两条定性结论，不用任何定量间隙。
- **(ND)**（新登记，`A1-P11`）$\epsilon_1<\lambda_1(QW_0^+)$，即极点秩一项把偶扇区谱底抬高不足一整级。实测余量为 $10^3$ 倍以上（表 A），且它等价于「$\mathsf M^+$ 的基态不与 $P$ 正交」。
- **DEP** `CCM25-T3.6` `THM`（预解紧、谱离散，故 $\nu_1$、$\epsilon_j$ 均可达）；Haynsworth 惯性可加性（标准）；Markov–Krein 主表示定理（Karlin–Studden, *Tchebycheff Systems*, Ch. III–IV）。
- **本阶段不用**：$\kappa$ 的符号条件、Perron–Frobenius 作用在 $QW_\lambda$ 上、任何 $N$-截断、任何 $\lambda\to\infty$ 的交换。

---

## 1. 极点项是双曲的，并且有一张盲平面

**引理 23** `THM`。在加性变量下记 $E_\pm(x)=e^{\pm x/2}$，$P=E_++E_-=2\cosh\frac x2$，$N=E_+-E_-=2\sinh\frac x2$。则

$$
\Pi:=\tfrac12\lvert P\rangle\langle P\rvert-\tfrac12\lvert N\rangle\langle N\rvert=\lvert E_+\rangle\langle E_-\rvert+\lvert E_-\rangle\langle E_+\rvert,
$$

其积分核为 $2\cosh\frac{x-y}2$。因此对实值 $v$

$$
\langle v,\Pi v\rangle=2\,\langle E_+,v\rangle\,\langle E_-,v\rangle,
$$

并且

1. $\Pi$ 的符号差为 $(1,1)$（特征值 $\pm\lVert E_+\rVert\lVert E_-\rVert$ 乘以相应因子），既非正也非负；
2. $\Pi$ 的**零锥**恰是两张超平面之并 $E_+^\perp\cup E_-^\perp$；
3. 特别地，$QW_\lambda$ 与 $QW_0$ 在 $E_+^\perp$ 上**逐点相等**。

*证.* 直接展开：$\tfrac12(E_++E_-)(E_++E_-)^{*}-\tfrac12(E_+-E_-)(E_+-E_-)^{*}=E_+E_-^{*}+E_-E_+^{*}$。核为 $e^{x/2}e^{-y/2}+e^{-x/2}e^{y/2}=2\cosh\frac{x-y}2$。其余各条即二次型 $2st$（$s=\langle E_+,v\rangle$，$t=\langle E_-,v\rangle$）的初等性质。$\square$

**这是本阶段的枢纽。** 语料把「秩二极点项」列为 A1 的难点，理由是它破坏正性：核 $2\cosh\frac{x-y}2>0$ 与 Dirichlet 型的负离对角核相消，$\kappa$ 在 $\lvert\tau\rvert>\log\rho$ 处变号，Perron–Frobenius 随之失效（阶段 2 的塑性数窗口即止于此）。引理 23 给出一个**不同的读法**：难点的来源是符号差 $(1,1)$，但正因为符号差是 $(1,1)$ 且两条迷向方向是**显式的** $u^{\pm1/2}$，$\Pi$ 被一张显式的余维一超平面**完全抹掉**。于是极点项根本不需要被估计——只需要把它关在超平面之外。

**定义.** 设

$$
\nu_1(\lambda):=\inf\Big\{\frac{\langle v,QW_\lambda v\rangle}{\lVert v\rVert^2}\ :\ 0\ne v\in L^2(I_\lambda),\ \langle E_+,v\rangle=0\Big\}.
$$

由引理 23(3)，用 $QW_0$ 代 $QW_\lambda$ 得同一个数。由 `CCM25-T3.6`（预解紧）下确界可达。由 Courant–Fischer（一条线性约束）

$$
\lambda_0(QW_\lambda)\ \le\ \nu_1\ \le\ \lambda_1(QW_\lambda),\qquad \mu_0\le\nu_1\le\mu_\star,
$$

其中 $\lambda_0\le\lambda_1$ 是 $QW_\lambda$ 最低的两个特征值，$\mu_0\le\mu_\star$ 是 $QW_0$ 的。

---

## 2. 单极点判据

记 $\epsilon_1=\min\mathrm{Sp}\,\mathsf M^+$，$\epsilon_2=\min\mathrm{Sp}\,\mathsf M^-$，$\alpha_2=\min\mathrm{Sp}\,QW_0^-$，$q_0(v)=\langle v,QW_0v\rangle$，$\mu_\star=\min\big(\lambda_1(QW_0^+),\alpha_2\big)$。

**引理 24.0** `THM`。在 (W) 下 $\mu_0<\epsilon_1$。

*证.* 设 $\phi$ 为 $\mathsf M^+$ 的规范化基态。$\epsilon_1=q_0(\phi)+\tfrac12\langle P,\phi\rangle^2\ge\mu_0+\tfrac12\langle P,\phi\rangle^2$。若 $\epsilon_1=\mu_0$ 则 $\langle P,\phi\rangle=0$ 且 $q_0(\phi)=\mu_0$，故 $\phi=\pm\psi_0$；但 $P>0$、$\psi_0>0$ 给出 $\langle P,\psi_0\rangle>0$，矛盾。$\square$

**定理 24（单极点判据）** `THM`。在 (W)、(ND) 下

$$
\boxed{\ \epsilon_1<\epsilon_2\quad\Longleftrightarrow\quad \epsilon_1<\nu_1\ }
$$

*证.* 两个方向都用同一条**相消恒等式**：在 $E_+^\perp$ 上 $\Pi$ 消失（引理 23），于是偶、奇两块上的两个秩一项**互相抵销**。

**(⇒ 的逆否)** 设 $\epsilon_2\le\epsilon_1$。取 $\mathsf M^\pm$ 的规范化基态 $\phi_+$（偶）、$\phi_-$（奇），置 $p:=\langle P,\phi_+\rangle$、$n:=\langle N,\phi_-\rangle$。由 (ND)，$p\ne0$：否则 $\mathsf M^+\phi_+=\epsilon_1\phi_+$ 化为 $QW_0\phi_+=\epsilon_1\phi_+$，即 $\epsilon_1\in\mathrm{Sp}\,QW_0^+$，结合引理 24.0 的 $\epsilon_1>\mu_0$ 得 $\epsilon_1\ge\lambda_1(QW_0^+)$，与 (ND) 冲突。令

$$
v:=n\,\phi_+-p\,\phi_-\ (\ne0).
$$

因 $\langle E_+,\phi_+\rangle=\tfrac12\langle P,\phi_+\rangle=\tfrac p2$、$\langle E_+,\phi_-\rangle=\tfrac12\langle N,\phi_-\rangle=\tfrac n2$，得 $\langle E_+,v\rangle=\tfrac{np}2-\tfrac{pn}2=0$，故 $v\perp E_+$。又由宇称正交性

$$
q_0(v)=n^2q_0(\phi_+)+p^2q_0(\phi_-)=n^2\big(\epsilon_1-\tfrac12p^2\big)+p^2\big(\epsilon_2+\tfrac12n^2\big)=\epsilon_1n^2+\epsilon_2p^2 ,
$$

而 $\lVert v\rVert^2=n^2+p^2$。于是 $\mathcal R_{QW_0}[v]=\dfrac{\epsilon_1n^2+\epsilon_2p^2}{n^2+p^2}\le\epsilon_1$，即 $\nu_1\le\epsilon_1$。

**(⇐ 的逆否)** 设 $\nu_1\le\epsilon_1$，取规范化的极小元 $v\perp E_+$，$q_0(v)=\nu_1$。按宇称分解 $v=v_e+v_o$。约束 $\langle E_+,v\rangle=0$ 写开即

$$
\tfrac12\langle P,v_e\rangle+\tfrac12\langle N,v_o\rangle=0\ \Longrightarrow\ \langle P,v_e\rangle^2=\langle N,v_o\rangle^2 .
$$

于是两个秩一项精确相消：

$$
\langle v_e,\mathsf M^+v_e\rangle+\langle v_o,\mathsf M^-v_o\rangle=q_0(v_e)+\tfrac12\langle P,v_e\rangle^2+q_0(v_o)-\tfrac12\langle N,v_o\rangle^2=q_0(v)=\nu_1\le\epsilon_1 .
$$

左端 $\ge\epsilon_1\lVert v_e\rVert^2+\epsilon_2\lVert v_o\rVert^2$，而右端 $\le\epsilon_1(\lVert v_e\rVert^2+\lVert v_o\rVert^2)$，故 $\epsilon_2\lVert v_o\rVert^2\le\epsilon_1\lVert v_o\rVert^2$。若 $v_o\ne0$ 即得 $\epsilon_2\le\epsilon_1$。若 $v_o=0$，则 $v$ 偶且 $\langle P,v\rangle=0$，于是 $\langle v,\mathsf M^+v\rangle=q_0(v)\le\epsilon_1$，$v$ 是 $\mathsf M^+$ 的基态且 $\langle P,v\rangle=0$，同上推出 $\epsilon_1\ge\lambda_1(QW_0^+)$，与 (ND) 冲突。$\square$

**注 24.1（为什么这是一步实质的简化）** 定理 24 把 A1(ii) 的**两扇区比较**换成了**一个扇区与一张超平面的比较**。代价为零：$\nu_1$ 与 $\epsilon_2$ 一样是一个极小值，但它的约束是**一条显式的线性条件** $\int_{\lambda^{-1}}^{\lambda}v(u)u^{1/2}\frac{du}u=0$，而不是宇称。特别地，**宇称分解在 A1(ii) 中可以完全取消**：$\nu_1$ 是一个无宇称的量。这与阶段 3 的无交叉归约相容且互补——定理 18 说失败必以偶／奇简并出现，定理 24 说该简并等价于超平面 $E_+^\perp$ 触到 $QW_\lambda-\epsilon_1$ 的负锥。

**引理 25.0（Haynsworth 惯性）** `THM`。设 $T$ 自伴、可逆、恰有一个负特征值（计重数），$w\ne0$。则

$$
\langle w,T^{-1}w\rangle<0\iff T\restriction_{w^\perp}\succ0 .
$$

*证.* 在 $\mathcal H=\mathbb C w\oplus w^\perp$ 下写 $T=\begin{pmatrix}\alpha&\beta^{*}\\ \beta&D\end{pmatrix}$，$D=T\restriction_{w^\perp}$。若 $D$ 可逆，Haynsworth 惯性可加性给 $\mathrm{In}(T)=\mathrm{In}(D)+\mathrm{In}(s)$，$s=\alpha-\beta^{*}D^{-1}\beta$ 为 Schur 补；而 $T^{-1}$ 的 $(1,1)$ 元恰为 $s^{-1}$，即 $\langle w,T^{-1}w\rangle=\lVert w\rVert^2/s$。由 $n_-(T)=1$：$s<0\iff n_-(D)=0\iff D\succ0$。$D$ 不可逆的情形由 $T\rightsquigarrow T-\delta$（$\delta\downarrow0$）取极限。$\square$

**推论 25（四个等价形式）** `THM`。在 (W)、(ND) 下，且设 $\epsilon_1<\mu_\star$，则下列等价：

1. **A1(ii)**：$\epsilon_1<\epsilon_2$；
2. $\epsilon_1<\nu_1$；
3. $QW_0-\epsilon_1\succ0$ 于 $E_+^\perp$；
4. $A(\epsilon_1):=\langle E_+,(QW_0-\epsilon_1)^{-1}E_+\rangle<0$；
5. **Birman–Schwinger 形式**：$\ \tfrac12\big\langle N,(QW_0^--\epsilon_1)^{-1}N\big\rangle<1$。

*证.* 1$\\\\iff$2 是定理 24；2$\\\\iff$3 是 $\nu_1$ 的定义；3$\\\\iff$4 是引理 25.0（由引理 24.0 与 $\epsilon_1<\mu_\star$ 知 $T=QW_0-\epsilon_1$ 可逆且 $n_-(T)=1$）。4$\\\\iff$5：因 $QW_0$ 与反射交换且 $RE_+=E_-$，令 $A=\langle E_+,T^{-1}E_+\rangle$、$B=\langle E_+,T^{-1}E_-\rangle$，则

$$
\langle P,T^{-1}P\rangle=2(A+B),\qquad \langle N,T^{-1}N\rangle=2(A-B).
$$

$\epsilon_1$ 的偶扇区割线方程 $1+\tfrac12\langle P,(QW_0^+-\epsilon_1)^{-1}P\rangle=0$ 即 $A+B=-1$；代入得 $\tfrac12\langle N,T^{-1}N\rangle=A-B=2A+1$，故 5 $\iff A<0$ $\iff$ 4。$\square$

**注 25.1** 若 $\epsilon_1\ge\alpha_2$，则由 $\mathsf M^-\preceq QW_0^-$ 得 $\epsilon_2\le\alpha_2\le\epsilon_1$，A1(ii) 失败；同时 $\nu_1\le\mu_\star\le\alpha_2\le\epsilon_1$，形式 2 亦失败。故 1$\\\\iff$2 **无需** $\epsilon_1<\mu_\star$ 的前提（定理 24 的证明本来也没用到它）；只有 3–5 需要。

**注 25.2（与登记项的关系）** 形式 5 与阶段 1–2 的精确割线归约／W-d 的 $R<1$ 是同一条不等式（$R=1+2A(\epsilon_1)$，见表 B），但形式 2 是**变分的**：它是两个极小值之比较，因而允许试验函数、约束松弛、Courant–Fischer 等工具；而 $R<1$ 只是「一个 $O(1)$ 的数小于 1」。这一改写正是下面两节得以推进窗口的原因。

---

## 3. 无条件窗口的推进

### 3.1 一阶：Birman–Schwinger 窗口

**定理 26** `THM`。在 (W)、(ND) 下，若

$$
\boxed{\ \mu_v\ <\ \alpha_2-\epsilon_1\ },\qquad \mu_v=(\lambda-\lambda^{-1})-2\log\lambda=2(\sinh a-a)=\tfrac12\lVert N\rVert^2,
$$

则 A1(ii) 成立。

*证.* 假设蕴含 $\epsilon_1<\alpha_2$，故 $QW_0^--\epsilon_1\succeq\alpha_2-\epsilon_1>0$，于是

$$
\tfrac12\langle N,(QW_0^--\epsilon_1)^{-1}N\rangle\le\frac{\lVert N\rVert^2}{2(\alpha_2-\epsilon_1)}=\frac{\mu_v}{\alpha_2-\epsilon_1}<1 ,
$$

再用推论 25 的形式 5。（$\epsilon_1<\mu_\star$：$\epsilon_1<\alpha_2$ 已得，$\epsilon_1<\lambda_1(QW_0^+)$ 即 (ND)。）$\square$

**注 26.1** $\lVert P\rVert^2=2\mu_u$、$\lVert N\rVert^2=2\mu_v$——W-b 中出现的那两个闭式常数，原来就是两条极点向量的 $L^2$ 范数平方的一半。定理 26 因此把 A1(ii) 的一阶充分条件写成了\*\*「$N$ 的范数小于奇扇区的谱裕量」\*\*。

**数值门槛（表 C）**：$\mu_v<\alpha_2-\epsilon_1$ 在 $\lambda^2\le2.3050$ 成立，$\lambda^2\ge2.4$ 失败。对照阶段 2 的塑性数窗口 $\lambda^2\le\rho=1.3247179572$：**门槛提高了约 $0.98$**，且**完全不用 $\kappa$ 的符号条件**。按阶段 3 定理 18，这直接给出 $\lambda_c\ge\sqrt{2.3050}=1.5182$（原为 $\sqrt\rho=1.1510$）。

### 3.2 任意阶：矩层级

定理 26 的唯一损失在于把 $N$ 的**全部**奇谱质量都压到谱底 $\alpha_2$ 上。真实的分布可以用矩来限制。

**定义.** 设 $\rho_N$ 为 $N$ 关于 $QW_0^-$ 的谱测度，$\mathrm{supp}\,\rho_N\subset[\alpha_2,\infty)$，

$$
m_j:=\langle N,(QW_0^-)^jN\rangle=\int\mu^j\,d\rho_N(\mu),\qquad m_0=\lVert N\rVert^2=2\mu_v .
$$

给定 $\underline\alpha\le\alpha_2$ 与 $\bar\epsilon\ge\epsilon_1$，$c:=\underline\alpha-\bar\epsilon>0$，令 $\tilde m_j:=\sum_{i}\binom ji(-\underline\alpha)^{j-i}m_i$ 为平移后的矩（支撑于 $[0,\infty)$）。

**定理 27（矩层级）** `THM`。对每个 $k\ge1$，设 $\{(s_i,w_i)\}_{i=0}^{k-1}$ 是由 $\tilde m_0,\dots,\tilde m_{2k-2}$ 决定、节点钉在 $s_0=0$ 的 Gauss–Radau 求积（即：$s_1,\dots,s_{k-1}$ 是测度 $s\,d\tilde\rho$ 的 $(k-1)$ 点 Gauss 节点，权 $w_i$ 由矩匹配确定，$w_0=\tilde m_0-\sum_{i\ge1}w_i\ge0$），并置

$$
R_k:=\frac12\sum_{i=0}^{k-1}\frac{w_i}{s_i+c}.
$$

则

$$
\tfrac12\big\langle N,(QW_0^--\epsilon_1)^{-1}N\big\rangle\ \le\ R_k,\qquad R_1\ge R_2\ge R_3\ge\cdots
$$

特别地 **$R_k<1\Rightarrow$ A1(ii)**；$k=1$ 时 $R_1=\mu_v/c$，即定理 26。

*证.* 待估的量是 $\tfrac12\int\frac{d\tilde\rho(s)}{s+c'}$，$c'=\alpha_2-\epsilon_1\ge c$，故以 $c$ 代 $c'$ 只放大。函数 $s\mapsto(s+c)^{-1}$ 在 $[0,\infty)$ 上完全单调，特别地其 $(2k-1)$ 阶导数符号使它落入 Markov–Krein 定理的可用类；在所有支撑于 $[0,\infty)$、具有给定矩 $\tilde m_0,\dots,\tilde m_{2k-2}$ 的正测度中，$\int f\,d\tilde\rho$ 的**最大值**由**下主表示**（即在左端点 $s=0$ 带节点的那一个，亦即 Gauss–Radau 规则）达到（Karlin–Studden, *Tchebycheff Systems*, Thm III.4.1；亦见 Shohat–Tamarkin §1.4）。单调性 $R_k\ge R_{k+1}$ 由主表示随矩条件增加而收紧得到。$\square$

**定理 27′（完备性）** 若 $\underline\alpha=\alpha_2$、$\bar\epsilon=\epsilon_1$，且 $\rho_N$ 的 Stieltjes 矩问题**确定**，则 $R_k\downarrow\tfrac12\langle N,(QW_0^--\epsilon_1)^{-1}N\rangle$。于是：**只要 A1(ii) 在某个 $\lambda$ 处成立（且 $\epsilon_1<\alpha_2$），就存在 $k$ 使第 $k$ 阶判别法在该 $\lambda$ 处成功。**

*证.* 主表示的上下界随 $k$ 单调逼近，且在矩问题确定时收敛到真值（同上文献）。确定性由 Carleman 条件 $\sum_j\tilde m_{2j}^{-1/(2j)}=\infty$ 保证。$\square$

**注 27.1（确定性的依据，`A1-P12`）** $QW_0$ 的符号在大频处为 $\Psi_{\rm arch}(t)\sim\log\lvert t\rvert$，故 $\mu_j\sim\log j$；$N$ 延拓到 $\mathbb R$ 时在 $\pm a$ 处有跳跃，故 $\lvert\langle N,\psi_j\rangle\rvert^2\asymp j^{-2}$。两者给出 $\tilde m_j\asymp\int_1^\infty(\log t)^jt^{-2}dt=j!$，而 $\sum_j (2j)!^{-1/(2j)}\asymp\sum_j j^{-1/2}\cdot e=\infty$，Carleman 条件成立。⚠️ 此处的两条渐近是启发性的；表 E 的数值与 $\tilde m_j\asymp j!$ 相符，但严格证明未做，登记为 `A1-P12`。**注意：定理 27 的充分性方向不依赖确定性**，只有完备性（定理 27′）依赖它。

**数值门槛（表 D）**

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1(ii) 已证至 $\lambda^2\le$ | 2\.3050 | 2\.4511 | 2\.5510 | 2\.6275 | 2\.6864 | 2\.7496 | 2\.9190 | 3\.0634 |

门槛**持续上升且不饱和**（每阶约 $+0.07$），与定理 27′ 相符。⛔ **历史记录更正：$k\ge6$ 的三个门槛（2.7496、2.9190、3.0634）撤回**，见本文件开头的更正横幅第 2 条（历史记录）。⚠️ $k\ge6$ 的高阶矩在现有双精度实空间引擎下尚未网格收敛（表 E），故 $k\le5$ 的门槛 $\lambda^2\le2.6864$ 是本文件可复核的读数，$k=8,10$ 仅作趋势。

**注 27.2（这是本研究中第一条无固定损失的路线）** 阶段 1–3 的每一条比较路线最终都归结为两个 $O(1)$ 量之差指数地小，故任何带 $O(1)$ 松弛的估计都失效（阶段 3 §6）。矩层级**没有**这个缺陷：$R_k$ 在矩的 $2k-2$ 阶上是**精确**的，误差只来自未约束的高阶矩，并随 $k$ 单调消失。换言之，A1(ii) 对每个 $\lambda$ 都是一个**有限可判定**的问题，其输入只有

- $m_j=\langle N,(QW_0^-)^jN\rangle$（显式的有限重积分＋有限素数和），
- $\alpha_2$ 的一个下界，$\epsilon_1$ 的一个上界（后者由任意偶试验函数给出）。

**推论 27.3（对 $\lambda$ 的形状）** 结合阶段 3 定理 16、18：由定理 26／27 在 $(1,\Lambda^*]$ 上证得 A1(ii)，即得 $\lambda_c\ge\sqrt{\Lambda^*}$。本文件 $\Lambda^*=2.6864$，故 **$\lambda_c\ge1.6390$**（阶段 2 为 $1.1510$）。

**⚠️ 严格化的瓶颈（`A1-P13`）** 上表用的 $\alpha_2$、$\epsilon_1$ 取自数值引擎，故门槛是 `THM-CA`。把它升格为 `THM` 只差一件事：$\alpha_2=\min\mathrm{Sp}\,QW_0^-$ 的一个**严格下界**。可用的显式下界是「整块丢掉素数项」（素数项作为整体 $2\sum_nc_n(\lVert v\rVert^2-\langle v,\tau_{\log n}v\rangle)\succeq0$）：

$$
\alpha_2\ \ge\ \alpha_2^{\rm arch}:=\min\mathrm{Sp}\big(\mathcal A^{{\rm arch},-}_\lambda\big)-C_0,\qquad C_0=-\psi(\tfrac14)+\log\pi,
$$

它把 A1(ii) 的窗口推到 $\lambda^2\le2.0979$（表 C），但在第一个素数原子进入区间（$\lambda^2>2$）后迅速崩溃——$\alpha_2^{\rm arch}$ 在 $\lambda^2\approx2.1$ 处变号。故**阶段 5 的第一件事**应是：给 $\alpha_2$ 一个**保留素数项**的严格下界。注意

$$
\alpha_2^{\rm arch}=\min\Big\{\int_{\mathbb R}\Theta_{\rm arch}(t)\lvert F(t)\rvert^2dt\ :\ F\in PW_a\ \text{奇},\ \lVert F\rVert_2=1\Big\},\quad\Theta_{\rm arch}(t)=\mathrm{Re}\,\psi(\tfrac14+\tfrac{it}2)-\log\pi,
$$

即又是一个纯 Paley–Wiener 的极值问题——与阶段 3 的 (PW) 不等式同一形状。两条线在这里合流。

---

## 4. 三项判否

### 4.1 判否 (SUF)：ground-state transform ＋ Poincaré 的路线死了

把 $QW_0-\mu_0$ 做基态变换（$v=u\psi_0$，$d\pi=\psi_0^2dx$），得非负 Dirichlet 型 $\tilde{\mathcal E}$，核为常数。此时

$$
\epsilon_1-\mu_0=\frac{2p_0^2}{1+2\Sigma_{\rm ev}}\le 2p_0^2,\qquad p_0:=\langle E_+,\psi_0\rangle=\tfrac12\langle P,\psi_0\rangle,
$$

而 $\nu_1-\mu_0$ 是 $\tilde{\mathcal E}$ 关于测度 $d\sigma=\psi_0e^{x/2}dx$ 取零均值的 **Poincaré 常数**。于是有自然的充分条件

$$
\textbf{(SUF)}\qquad \nu_1-\mu_0\ >\ 2p_0^2=\tfrac12\Big(\int_{I}P\psi_0\Big)^2 .
$$

**判否** `THM`（数值，表 F）。(SUF) 在 $\lambda^2\le2.0$ 成立，在 $\lambda^2\ge2.2$ **为假**（比值 $0.967,0.981,0.976$），而 A1(ii) 在这些点仍成立。原因：被丢掉的因子 $1+2\Sigma_{\rm ev}\in[1.02,1.06]$ 虽小却是**必需**的——在 $\lambda^2=2.5$ 处，$(\nu_1-\mu_0)(1+2\Sigma_{\rm ev})/(2p_0^2)=1.0009$。⟹ **「基态变换＋显式常数的 Poincaré 不等式」是一条死路**，因为它一开始就丢掉了恰好等于全部裕量的那一项。

### 4.2 判否 Grönwall 路线

记 $\Theta(\lambda):=1-R=-2A(\epsilon_1)\in(0,1]$，A1(ii) $\iff\Theta>0$。自然的想法是找一个微分不等式 $\frac{d}{da}\log\Theta\ge-C(a)$ 使 $\Theta$ 永不为零。**判否**（表 G）：$\lvert d\log\Theta/da\rvert$ 从 $a=0.091$ 处的 $0.025$ 增长到 $a=0.497$ 处的 $55.7$，无一致界。更根本地：数值显示 $\Theta\to0$，故 $\int^{\infty}\lvert d\log\Theta/da\rvert\,da=+\infty$ **必然**发散，任何「$C$ 在无穷远可积」的 Grönwall 论证都不可能存在。⟹ 正确的目标不是微分不等式，而是**显式下界** $\Theta(a)\ge\theta_0(a)>0$；矩层级（§3.2）正是这种形式。

### 4.3 判否阶段 3 的入口 2：交叉没有软性障碍

阶段 3 §7 提出：交叉处基态二维，$\phi_+\pm\phi_-$ 无宇称，而 (W) 说 $QW_0$ 的基态必单且偶；问「符号差 $(1,1)$ 的秩二扰动能否把『单且偶』变成『二重且含奇』」。**答案是能**，故此路不通。

**命题 28** `THM`（显式反例）。取 $\mathcal H=\mathbb R^3$，基 $(e_0^{\rm ev},e_2^{\rm ev},e_1^{\rm od})$，

$$
H_0=\mathrm{diag}(0,\ 3\ \vert\ 1),\qquad E_+=\big(\sqrt{0.45},\,1\ \vert\ \tfrac12\big),\quad E_-=\big(\sqrt{0.45},\,1\ \vert\ -\tfrac12\big)=RE_+,
$$

$\Pi=\lvert E_+\rangle\langle E_-\rvert+\lvert E_-\rangle\langle E_+\rvert$。则 $H_0$ 的基态 $0$ **单且偶**，而 $H_0+\Pi$ 的谱为 $\{\tfrac12,\tfrac12,\tfrac{27}5\}$，两个基态一偶一奇。

*证.* 直接计算（数值到机器精度，见表 H）；或按推论 25 的割线方程构造：偶支 $A+B=-1$ 与 $A=0$ 在 $E=\tfrac12$ 处同时成立，即 $\frac{p_1^2}{\mu_\star-E}=\frac12$ 与 $\frac{p_0^2}{\mu_0-E}+\frac{p_2^2}{\mu_2-E}=-\frac12$，代入所取的数即得。$\square$

⟹ **排除交叉必须用 $\mu_\lambda$ 的具体性质（正性、单调性、$E_\pm=u^{\pm1/2}$ 的具体形状），不能只用宇称＋符号差。** 阶段 3 登记的 `A1-P7` 据此重写：软性论证已被排除，剩下的是定量问题，而定理 27 给出了它的定量形式。

---

## 5. $\lambda$-一致性审计（P4.1–P4.4）

**命题 29（P4.1：M11／`CvS25-A4` 不适用）** `THM`。阶段 1–4 的每一个对象都是 $L^2(I_\lambda)$（无穷维）上的二次型或其自伴表示算子：$\mathcal A_\lambda$、$C_\lambda$、$\Pi$、$QW_0$、$QW_\lambda$、$\mathsf M^\pm$、$\epsilon_j$、$\nu_1$、$\alpha_2$、$\rho_N$、$m_j$。由 `CCM25-T3.6`（预解紧、谱离散）各极值均**存在且可达**，所有极小化都在固定的无穷维空间上进行。全部证明中**没有出现任何有限截断 $N$，因而没有任何 $N\to\infty$ 的交换**。⟹ 失效模式 M11（「由截断的单性推断极限的单性」）在本链条中**无处生效**。这与用户历史记录的裁定一致，并把它变成一段可登记的论证，而不是一个默认读法。$\square$

**命题 30（P4.3：$N\to\infty$ 与 `O(1/N)` 底）** `THM`。本阶段的数值引擎是实空间中点网格（参数 $M$），它是 $L^2(I_\lambda)$ 的**离散化**，不是语料中 $QW_\lambda^N$ 的 Hermite 截断 $N$；两者不是同一条极限。阶段 2 §1.2 记录的「奇扇区 `O(1/N)` 底」是 Hermite 截断的数值伪迹，与本链条无关。本阶段所有数值量均做了 $M$-收敛审计（表 E）：$\alpha_2$、$R$ 在 $\lambda^2\le3.0$ 上稳定到 $5$–$6$ 位；$\epsilon_1$ 在 $\lambda^2\ge2.7$ 处低于引擎分辨率（$\sim10^{-6}$），但它只经 $\alpha_2-\epsilon_1$ 进入门槛，相对影响 $<10^{-4}$。$\lambda^2\ge3.2$ 的读数**作废**。$\square$

**命题 31（P4.2：逐 $\lambda$ 的读法）** `THM`。定理 24、推论 25 是**对每个固定 $\lambda>1$ 的等价命题**，不含任何 $\lambda$-一致常数；定理 26、27 给出的是形如 $\lambda^2\le\Lambda^*$ 的**有界窗口**。`CCM25-T5.10`(iii) 与 `CvS25-T6.1` 所需的输入都是逐 $\lambda$ 的（见 `99-LOG-FROZEN` 2026-09-09 条目对 theorem_eight 的分析第 (4) 点），故这种读法被接受。注意 A1 卡片 GOAL 写的是「对充分大的 $\lambda$」，而用户历史记录的更正（Connes 的实零点定理要求**对每个 $\lambda>1$**）才是最终目标；**阶段 3 定理 18 正是把「小 $\lambda$ 窗口」变得有意义的那一步**——它说首次失败必是交叉，故窗口的右端就是 $\lambda_c$ 的下界。$\square$

**命题 32（P4.4：theorem_eight 回跑）** `THM`。⚠️ 计划要求：若阶段 3／4 的论证含 $\lambda$-一致的谱隙下界，立刻回跑已判否的 `theorem_eight`（其 $\lambda$-一致形式蕴含 RH）。逐条核对：

- 定理 24、推论 25 是**等价命题**，两端都含未知的 $\epsilon_j$，不给任何一个的符号，更不给下界。
- 定理 26、27 的结论是 $\epsilon_1<\epsilon_2$，且只在 $\lambda^2\le\Lambda^*$ 的**有界**窗口内；$\Lambda^*$ 有限，不产生 $\lambda$-一致陈述。
- §4.1 判否的 (SUF) **恰好是**一个看起来 $\lambda$-一致的强化（「Poincaré 常数 $>$ 显式常数」）；它在 $\lambda^2\ge2.2$ 处**为假**。这是一次有效的健康检查：本阶段唯一一条有 $\lambda$-一致外观的命题被数值否掉了。
- 由 $\Theta\to0$（表 G）可知，任何形如 $\epsilon_2-\epsilon_1\ge c\,\epsilon_1$（$c>0$ 一致）的结论都与本阶段数值**矛盾**，故本阶段不可能复活 theorem_eight。$\square$

**纪律检查 1（「证明过多」）** 引理 23 是恒等式。定理 24、推论 25 是等价重述（两端都含 $\epsilon_j$）。定理 26、27 的结论是**两个谱底的相对位置**，不给 $\epsilon_\lambda$ 的符号；特别地，即使把窗口推到一切 $\lambda$，得到的也是 $\epsilon_1<\epsilon_2$ 而**不是** $\epsilon_1\ge0$。⟹ 无一条蕴含 RH。✓

**纪律检查 2（控制对象）** 引理 23 只用 $P,N$ 的定义；定理 24 只用宇称对称、相消恒等式与极值可达；引理 25.0 是线性代数；定理 26、27 只用「素数块整体 $\succeq0$」与谱测度的矩。**四者对 Beurling 广义素数系统逐字成立**（含可植入线外零点者），对 Davenport–Heilbronn（无素数项）亦成立。⟹ 本文没有偷用 Euler 积或零点位置。✓

---

## 6. 数值

引擎：阶段 1–2 建立的实空间 Dirichlet 引擎（$M=900$–$2000$ 中点网格，双精度）＋ mpmath（dps 150）做 Gauss–Radau。脚本已交付。

**表 A — 判据与恒等式的核验**（$M=1200$）

| $\lambda^2$ | $\mu_0$ | $\mu_\star$ | $\epsilon_1$ | $\epsilon_2$ | $A(\epsilon_1)$ | $\nu_1$ | $\epsilon_1<\nu_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1\.2000 | 1\.693e-01 | 1\.423e\+00 | 5\.200e-01 | 1\.423e\+00 | −4.999e-01 | 1\.4226e\+00 | ✓ |
| 1\.3247 | −2.875e-01 | 9\.900e-01 | 2\.516e-01 | 9\.892e-01 | −4.994e-01 | 9\.8802e-01 | ✓ |
| 1\.5000 | −6.829e-01 | 6\.235e-01 | 9\.026e-02 | 6\.211e-01 | −4.977e-01 | 6\.1931e-01 | ✓ |
| 1\.8000 | −1.097e\+00 | 2\.508e-01 | 9\.388e-03 | 2\.436e-01 | −4.846e-01 | 2\.4190e-01 | ✓ |
| 2\.0000 | −1.286e\+00 | 8\.489e-02 | 1\.329e-03 | 7\.306e-02 | −4.284e-01 | 7\.2275e-02 | ✓ |
| 2\.2000 | −1.512e\+00 | 3\.257e-02 | 2\.304e-04 | 1\.761e-02 | −2.675e-01 | 1\.7383e-02 | ✓ |
| 2\.5000 | −1.813e\+00 | 2\.009e-02 | 9\.915e-06 | 1\.688e-03 | −4.103e-02 | 1\.6626e-03 | ✓ |
| 3\.0000 | −2.171e\+00 | 9\.435e-04 | ≈0 ⚠️ | 1\.399e-05 | −3.219e-04 | 1\.3749e-05 | ✓ |

(ND) 的余量：$\mu_\star/\epsilon_1$ 从 $2.7$ 增至 $2\times10^3$（$\lambda^2=2.5$）。

**表 B — 两条代数恒等式**（全部到 $10^{-14}$）

| $\lambda^2$ | $R=2\Sigma_{\rm od}$ | $1+2A(\epsilon_1)$ | 差 | $\epsilon_1-\mu_0$ | $2p_0^2/(1+2\Sigma_{\rm ev})$ | 差 |
| --- | --- | --- | --- | --- | --- | --- |
| 1\.5000 | 0\.004677149 | 0\.004677149 | 4\.3e-15 | 7\.731503e-01 | 7\.731503e-01 | 5\.0e-15 |
| 2\.0000 | 0\.143193611 | 0\.143193611 | 2\.3e-15 | 1\.287130e\+00 | 1\.287130e\+00 | 8\.9e-15 |
| 2\.5000 | 0\.917948717 | 0\.917948717 | 7\.9e-16 | 1\.813006e\+00 | 1\.813006e\+00 | 2\.4e-15 |
| 3\.0000 | 0\.999356289 | 0\.999356289 | 8\.1e-15 | 2\.170630e\+00 | 2\.170630e\+00 | 1\.6e-14 |

**表 B′ — 盲平面与相消恒等式的独立核验**（$M=900$，随机试验向量）

| $\lambda^2$ | $\max\lvert\langle v,\Pi v\rangle\rvert$ 于 $E_+^\perp$ | $\nu_1$（直接约束特征解） | $\nu_1$（$A(E)=0$ 的根） | 相对差 | 相消恒等式残差 |
| --- | --- | --- | --- | --- | --- |
| 1\.500 | 1\.0e-18 | 6\.192962e-01 | 6\.192962e-01 | 9\.7e-15 | 4\.4e-16 |
| 2\.000 | 4\.2e-18 | 7\.226085e-02 | 7\.226085e-02 | 7\.0e-14 | 1\.8e-15 |
| 2\.500 | 8\.3e-18 | 1\.661702e-03 | 1\.661702e-03 | 2\.5e-12 | 0 |
| 3\.000 | 1\.7e-17 | 1\.318768e-05 | 1\.318768e-05 | 2\.1e-10 | 1\.8e-15 |

且 $\max\lvert QW_\lambda-QW_0-\Pi\rvert=7.6\times10^{-16}$，确认 $\Pi=\lvert E_+\rangle\langle E_-\rvert+\lvert E_-\rangle\langle E_+\rvert$。

**表 C — 定理 26 的窗口**

| $\lambda^2$ | $\mu_v=2(\sinh a-a)$ | $\alpha_2-\epsilon_1$ | (G)? | $\alpha_2^{\rm arch}-\bar\epsilon_1$ | 显式版? |
| --- | --- | --- | --- | --- | --- |
| 1\.3247 | 9\.273e-04 | 7\.384e-01 | ✓ | 7\.383e-01 | ✓ |
| 1\.8000 | 8\.498e-03 | 2\.415e-01 | ✓ | 2\.414e-01 | ✓ |
| 2\.0000 | 1\.396e-02 | 8\.356e-02 | ✓ | 8\.356e-02 | ✓ |
| 2\.1000 | 1\.713e-02 | 4\.827e-02 | ✓ | 1\.570e-02 | ✗ |
| 2\.3000 | 2\.429e-02 | 2\.473e-02 | ✓ | −1.007e-01 | ✗ |
| 2\.4000 | 2\.823e-02 | 2\.134e-02 | ✗ | — | ✗ |

门槛：$\Lambda^*_{\rm(G)}=2.3050$；纯显式（丢素数块）$\Lambda^*_{\rm expl}=2.0979$；对照 $\rho=1.3247$。

**表 D — 矩层级 $R_k$**（node 钉在 $\alpha_2$）

| $\lambda^2$ | $R$（真值） | $R_1$ | $R_2$ | $R_3$ | $R_5$ | $R_8$ | $R_{10}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2\.500 | 0\.9179487 | 1\.613215 | 1\.086792 | 0\.951516 | 0\.919874 | 0\.917977 | 0\.917950 |
| 2\.800 | 0\.9961652 | 2\.359095 | 1\.760847 | 1\.340709 | 1\.034515 | 0\.996496 | 0\.996176 |
| 3\.000 | 0\.9993563 | 3\.723637 | 3\.165370 | 2\.624577 | 1\.357308 | 1\.005422 | 0\.999475 |
| 3\.200 | 0\.9999351 | 10\.41448 | 8\.641954 | 7\.773960 | 3\.903307 | 1\.087086 | 1\.001119 |

$R_k$ 逐 $k$ 严格下降且始终 $\ge R$，与定理 27 一致。

**表 E — 网格收敛审计**

| $\lambda^2$ | $M$ | $\alpha_2$ | $\epsilon_1$ | $R$ | $\tilde m_9$ |
| --- | --- | --- | --- | --- | --- |
| 2\.5 | 800 | 2\.008711e-02 | 9\.109e-06 | 0\.917991643 | 1\.459e\+02 |
| 2\.5 | 1200 | 2\.008941e-02 | 9\.915e-06 | 0\.917948717 | 1\.851e\+02 |
| 2\.5 | 1600 | 2\.008974e-02 | 1\.004e-05 | 0\.917930760 | 2\.103e\+02 |
| 3\.0 | 800 | 1\.505487e-02 | −2.5e-06 ⚠️ | 0\.999324624 | 1\.655e\+02 |
| 3\.0 | 1600 | 1\.506600e-02 | −3.0e-07 ⚠️ | 0\.999334520 | 2\.542e\+02 |

⟹ $\alpha_2$、$R$ 稳定；$\epsilon_1$ 在 $\lambda^2\ge2.7$ 处不可分辨（但只经 $\alpha_2-\epsilon_1$ 进入）；**高阶矩 $\tilde m_9$ 未收敛**，故 $k\ge6$ 的门槛仅作趋势。$\tilde m_j$ 的增长与 $j!$ 相符（注 27.1）。

**表 F — (SUF) 的判否**

| $\lambda^2$ | $\nu_1-\mu_0$ | $2p_0^2$ | 比值 | $1+2\Sigma_{\rm ev}$ | (SUF)? |
| --- | --- | --- | --- | --- | --- |
| 1\.5000 | 1\.302196e\+00 | 7\.883740e-01 | 1\.6517 | 1\.0197 | ✓ |
| 2\.0000 | 1\.358076e\+00 | 1\.357594e\+00 | 1\.0004 | 1\.0547 | ✓ |
| 2\.2000 | 1\.528973e\+00 | 1\.580553e\+00 | 0\.9674 | 1\.0455 | ✗ |
| 2\.5000 | 1\.814658e\+00 | 1\.850184e\+00 | 0\.9808 | 1\.0205 | ✗ |
| 3\.0000 | 2\.170644e\+00 | 2\.224792e\+00 | 0\.9757 | 1\.0250 | ✗ |

**表 G — $\Theta=1-R$ 与其对数导数**

| $\lambda^2$ | 1\.2 | 1\.6 | 2\.0 | 2\.2 | 2\.4 | 2\.5 | 2\.6 | 2\.7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\Theta$ | 9\.997e-01 | 9\.910e-01 | 8\.568e-01 | 5\.350e-01 | 1\.813e-01 | 8\.206e-02 | 3\.217e-02 | 1\.124e-02 |
| $d\log\Theta/da$（区间） | −0.025 | −0.377 | −7.257 | −20.40 | −38.84 | −47.75 | −55.73 | — |

**表 H — 命题 28 的 $3\times3$ 反例**

$H_0=\mathrm{diag}(0,3\,\vert\,1)$，$E_+=(0.6708204,\,1\,\vert\,0.5)$：$\mathrm{Sp}(H_0+\Pi)=\{0.5,\ 0.5,\ 5.4\}$，基态一偶一奇（数值到 $10^{-15}$）。

---

