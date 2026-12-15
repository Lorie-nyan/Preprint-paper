---
rev: 14
route: A
area: object
records: [A-PF-FARIS-IN-CORPUS, A-PF-WEAK-VARIANT, UNVER-LIT-PERRON-FROBENIUS]
supersedes: []
outcome: ADVANCE
summary: `A-PF-WEAK-VARIANT` 所用的经典输入在语料内证出（`A-PF-FARIS-IN-CORPUS`）：对跳跃密度在 $(-2a,2a)\setminus\{0\}$ 上处处为正的杀死型对称跳跃型（允许非负原子），Markov 性给正性保持，Dyson 展开给遍历，Perron–Frobenius 给谱底单重、严格正、偶；`UNVER-LIT-PERRON-FROBENIUS` 由此结清。
---

> 2026-10-25 按数学成果整理的派生正文。保留依据：对任意满足(W1)–(W3)的跳跃密度和非负原子（不限固定阿基米德密度）的闭性、保正、Dyson两步遍历及PF定理的自足证明。指定PF论文中实际族定理只覆盖其特化，不重印这一通用证明。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# 杀死型跳跃 Dirichlet 型的 Perron–Frobenius：`A-PF-WEAK-VARIANT` 三条经典输入的语料内证明

> **原固定语料状态**（据 `records/audit_thirty/records.jsonl`；正文写于 rev 14，其中的状态标注与此不同时以此为准）
>
> - `A-PF-FARIS-IN-CORPUS` `THM`
> - `A-PF-WEAK-VARIANT` `THM`
> - `UNVER-LIT-PERRON-FROBENIUS` `CLOSED`，由 `A-PF-FARIS-IN-CORPUS` 结清

**用途**。`A-PF-WEAK-VARIANT`（`route-a/legacy/attempts/object/levy-dirichlet-form.md` 定理 4）的证明链写在 `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §4.1，其中三步引用了经典结果：Beurling–Deny 判据（Markov 型 ⟹ 正性保持）、不变集的型刻画（不可约）、Perron–Frobenius–Faris（正性改进 ⟹ 谱底单且本征向量严格正）。对应原件（Reed–Simon IV、Fukushima–Oshima–Takeda、Faris 1972、Simon 1973）本语料不持有。按 `WRITE-RULES.md` §11 的 `L-NOREG`，本文件在语料内证明这三步，**只针对语料用到的那一类型**。不变集的型刻画不再需要：遍历性由 Dyson 展开直接得到。

所用背景只有：谱定理；闭的非负对称型与自伴算子一一对应（型的表示定理）；有界扰动的 Duhamel 公式；Fatou 引理、Fubini 定理、$L^{2}$ 中平移的连续性。

---

## CLAIM

> **定理 PF**（拟证 `THM`）。设 $a>0$，$I=(-a,a)$，$H=L^{2}(I)$（实）。设 $\mu$ 是 $\mathbb R$ 上的对称测度
> $$\mu(d\tau)=w(\tau)\,d\tau+\sum_{j=1}^{m}c_j\bigl(\delta_{\ell_j}+\delta_{-\ell_j}\bigr),$$
> 满足
> **(W1)** $w$ 偶、可测，且 $w(\tau)>0$ 对一切 $0<|\tau|<2a$；
> **(W2)** $\int\min(1,\tau^{2})\,w(\tau)\,d\tau<\infty$；对每个 $\varepsilon>0$，$w$ 在 $\{\varepsilon<|\tau|<2a\}$ 上有界，且 $\int_{|\tau|>\varepsilon}w<\infty$；
> **(W3)** 原子有限个，$c_j\ge0$，$\ell_j>0$。
> 对 $v\in H$ 记 $\tilde v$ 为零延拓，$\mathcal D_v(\tau):=\tfrac12\int_{\mathbb R}(\tilde v(x+\tau)-\tilde v(x))^{2}dx$，
> $$\mathcal E(v):=\int_{\mathbb R}\mathcal D_v(\tau)\,\mu(d\tau)\in[0,\infty],\qquad\mathcal F:=\{v\in H:\mathcal E(v)<\infty\}.$$
> 则：
> **(i)** $\mathcal E$ 是 $H$ 上稠定、闭、非负的对称型；记其自伴算子为 $\mathcal A\ge0$。
> **(ii)**（Markov ⟹ 正性保持）对一切 $\alpha>0$、$t>0$，$(\mathcal A+\alpha)^{-1}$ 与 $e^{-t\mathcal A}$ 正性保持。
> **(iii)**（遍历）对任意不几乎处处为零的 $f,g\ge0$，存在 $t_0>0$ 使 $\langle f,e^{-t\mathcal A}g\rangle>0$ 对一切 $0<t<t_0$ 成立。
> **(iv)**（Perron–Frobenius）若 $E_0=\min\mathrm{Sp}\,\mathcal A$ 是特征值，则它是**单**特征值，本征向量可取为几乎处处 $>0$；又 $\mu$ 对称，故反射 $R:v(x)\mapsto v(-x)$ 与 $\mathcal A$ 交换，该本征向量**偶**。对 $\mathcal A-C$（$C$ 为常数）同样成立。

> **推论**（`A-PF-WEAK-VARIANT` 的证明补全）。对 $\lambda>1$、$a=\log\lambda$，`A-LEVY-DIRICHLET` 的 $\mu_\lambda$（$w(\tau)=\frac{e^{|\tau|/2}}{2|\sinh\tau|}$，原子 $c_n=\Lambda(n)/\sqrt n$ 位于 $\pm\log n$，$1<n\le\lambda^{2}$）满足 (W1)–(W3)；Beurling 类 $\mathcal B_a$（原子位于任意 $\ell_j>0$、权 $c_j\ge0$）亦然。$QW_0=\mathcal A_\lambda-C_\lambda$ 的谱底是特征值（`CCM25-T3.6`：$QW_\lambda$ 预解紧，$QW_0=QW_\lambda-\Pi$ 与之差一个秩二有界算子，故 $QW_0$ 亦预解紧）。由定理 PF(iv)：谱底单，本征向量 $\psi_0>0$ 几乎处处且偶。

## HYP

- **(H1)** 型与算子的对应：闭的非负对称型 $\mathfrak q$ 唯一决定自伴算子 $T\ge0$，$\mathrm{Dom}(T)\subset\mathrm{Dom}[\mathfrak q]$，且 $\mathfrak q(u,\varphi)=\langle Tu,\varphi\rangle$ 对 $u\in\mathrm{Dom}(T)$、$\varphi\in\mathrm{Dom}[\mathfrak q]$。两个闭型之差若是有界型，则定义域相同，算子之差是相应的有界算子。
- **(H2)** 谱定理（函数演算与控制收敛）。
- **(H3)** 对推论：`A-LEVY-DIRICHLET`（$\mu_\lambda$ 的显式形式；$\mathcal E_\lambda$ 的定义域就是 $\{v:\int|\hat v|^{2}\log(2+|t|)dt<\infty\}$，因 Lévy 指数 $\Psi_\lambda(t)\sim\log|t|$）与 `CCM25-T3.6`（预解紧）。

## DEP

| 记录 | 状态 | 用途 | 非 `THM`？ |
| --- | --- | --- | --- |
| `A-LEVY-DIRICHLET` | `THM` | 推论：$\mu_\lambda$ 的形式与 (W1)–(W3) | — |
| `CCM25-T3.6` | `THM` | 推论：谱底是特征值 | — |

定理 PF 本身不依赖任何记录。

---

## 1. 型的基本性质

**引理 1**（`THM`）。$\mathcal E$ 在 $H$ 上下半连续，故闭；$C_c^{\infty}(I)\subset\mathcal F$，故稠定。

*证.* 对固定 $\tau$，$\mathcal D_v(\tau)=\|v\|^{2}-\int\tilde v(x)\tilde v(x+\tau)dx$ 是 $v$ 的 $L^{2}$-连续函数。若 $v_n\to v$，则 $\mathcal D_{v_n}(\tau)\to\mathcal D_v(\tau)$ 逐点成立，Fatou 引理给 $\mathcal E(v)\le\liminf\mathcal E(v_n)$。非负二次型下半连续即闭。对 $v\in C_c^{\infty}(I)$，$\tilde v\in C_c^{\infty}(\mathbb R)$，$\mathcal D_v(\tau)\le\min(2\|v\|^{2},\tfrac12\tau^{2}\|v'\|^{2})$，由 (W2)(W3) 可积。$\square$

**引理 2**（Markov 恒等式，`THM`）。对 $v\in\mathcal F$：$|v|\in\mathcal F$，且
$$\mathcal E(v)-\mathcal E(|v|)=2\int_{\mathbb R}\mu(d\tau)\int_{\mathbb R}\bigl(\tilde v(x)\tilde v(x+\tau)\bigr)^{-}dx\ \ge0,\qquad s^{-}:=\max(-s,0).$$

*证.* $(a-b)^{2}-(|a|-|b|)^{2}=2(|ab|-ab)=4(ab)^{-}$，代入 $\mathcal D$ 的定义并对 $\mu$ 积分。$\square$

## 2. 正性保持（取代 Beurling–Deny 判据）

**引理 3**（`THM`）。设 $\mathfrak q$ 是 $H$ 上闭的非负对称型，满足：$v\in\mathrm{Dom}[\mathfrak q]\Rightarrow|v|\in\mathrm{Dom}[\mathfrak q]$ 且 $\mathfrak q(|v|)\le\mathfrak q(v)$。记 $T$ 为其算子。则对一切 $\alpha>0$、$t>0$，$(T+\alpha)^{-1}$ 与 $e^{-tT}$ 正性保持。

*证.* 取 $f\in H$，令 $J(v):=\mathfrak q(v)+\alpha\|v\|^{2}-2\langle f,v\rangle$（$v\in\mathrm{Dom}[\mathfrak q]$），$u:=(T+\alpha)^{-1}f$。由 (H1)，对 $v\in\mathrm{Dom}[\mathfrak q]$，
$$J(v)-J(u)=\mathfrak q(v-u)+\alpha\|v-u\|^{2}+2\langle(T+\alpha)u-f,\,v-u\rangle=\mathfrak q(v-u)+\alpha\|v-u\|^{2}\ \ge\ \alpha\|v-u\|^{2}.$$
故 $u$ 是 $J$ 的唯一极小元。若 $f\ge0$：$\||u|\|=\|u\|$，$\langle f,|u|\rangle\ge\langle f,u\rangle$，$\mathfrak q(|u|)\le\mathfrak q(u)$，故 $J(|u|)\le J(u)$，从而 $\alpha\||u|-u\|^{2}\le J(|u|)-J(u)\le0$，$u=|u|\ge0$。半群：由 (H2)，$(1+\tfrac tnx)^{-n}\to e^{-tx}$ 在 $[0,\infty)$ 上逐点成立且被 $1$ 控制，故 $(1+\tfrac tnT)^{-n}f\to e^{-tT}f$ 于 $H$；每个因子 $(1+\tfrac tnT)^{-1}=\tfrac nt(T+\tfrac nt)^{-1}$ 正性保持，非负函数锥在 $H$ 中闭。$\square$

由引理 1–3，$e^{-t\mathcal A}$ 正性保持（定理 PF(ii)）。

## 3. 遍历性（取代不变集刻画与「遍历 ⟺ 正性改进」）

**引理 4**（分解，`THM`）。取 $0<\varepsilon<a/2$。令
$$\mathcal E_\varepsilon(v):=\int_{|\tau|\le\varepsilon}\mathcal D_v(\tau)w(\tau)d\tau+\sum_jc_j\,2\mathcal D_v(\ell_j),\qquad\omega_\varepsilon:=\int_{|\tau|>\varepsilon}w,$$
$$(K_\varepsilon v)(x):=\int_Ik_\varepsilon(x,y)v(y)\,dy,\qquad k_\varepsilon(x,y):=w(x-y)\mathbf 1_{|x-y|>\varepsilon}\quad(x,y\in I).$$
则 $\mathcal E(v)=\mathcal E_\varepsilon(v)+\omega_\varepsilon\|v\|^{2}-\langle v,K_\varepsilon v\rangle$；$K_\varepsilon$ 有界、自伴、正性保持；$\mathcal E_\varepsilon$ 闭、定义域为 $\mathcal F$，且满足引理 3 的 Markov 条件。记 $B_\varepsilon$ 为 $\mathcal E_\varepsilon+\omega_\varepsilon\|\cdot\|^{2}$ 的算子，则 $\mathcal A=B_\varepsilon-K_\varepsilon$，$\mathrm{Dom}(\mathcal A)=\mathrm{Dom}(B_\varepsilon)$，$B_\varepsilon\ge0$，$e^{-tB_\varepsilon}$ 正性保持。

*证.* 对 $|\tau|>\varepsilon$，$\mathcal D_v(\tau)=\|v\|^{2}-\int\tilde v(x)\tilde v(x+\tau)dx$。对 $w\,\mathbf 1_{|\tau|>\varepsilon}$ 积分并换元 $y=x+\tau$：因 $\tilde v$ 在 $I$ 外为零，只剩 $x,y\in I$，此时 $|x-y|<2a$，由 (W2) 被积函数 $|v(x)v(y)|w(x-y)\mathbf 1_{|x-y|>\varepsilon}$ 可积，Fubini 给 $\int_{|\tau|>\varepsilon}\mathcal D_vw=\omega_\varepsilon\|v\|^{2}-\langle v,K_\varepsilon v\rangle$。$k_\varepsilon$ 在 $I\times I$ 上有界且对称非负，故 $K_\varepsilon$ 为 Hilbert–Schmidt、自伴、正性保持。$0\le\mathcal E_\varepsilon\le\mathcal E\le\mathcal E_\varepsilon+2\omega_\varepsilon\|\cdot\|^{2}$（因 $\mathcal D_v(\tau)\le2\|v\|^{2}$），故二者定义域相同；$\mathcal E_\varepsilon$ 是闭型 $\mathcal E$ 加有界型，闭。Markov 条件：引理 2 的计算对测度 $w\mathbf 1_{|\tau|\le\varepsilon}d\tau+\sum c_j(\delta_{\ell_j}+\delta_{-\ell_j})$ 逐字成立。算子等式由 (H1)；$e^{-tB_\varepsilon}=e^{-t\omega_\varepsilon}e^{-tB'_\varepsilon}$（$B'_\varepsilon$ 为 $\mathcal E_\varepsilon$ 的算子）由引理 3 正性保持。$\square$

**引理 5**（Dyson 展开，`THM`）。记 $B=B_\varepsilon$，$K=K_\varepsilon$，$\mathcal A=B-K$。
**(a)** $e^{-t\mathcal A}=\sum_{n\ge0}D_n(t)$（按算子范数收敛），$D_0(t)=e^{-tB}$，$D_n(t)=\int_0^{t}e^{-(t-s)B}K\,D_{n-1}(s)\,ds$；每个 $D_n(t)$ 正性保持。
**(b)** 对不几乎处处为零的 $f,g\ge0$：$\lim_{t\to0^{+}}t^{-2}\langle f,D_2(t)g\rangle=\tfrac12\langle f,K^{2}g\rangle>0$。
故 $\langle f,e^{-t\mathcal A}g\rangle\ge\langle f,D_2(t)g\rangle>0$ 对充分小的 $t>0$——即定理 PF(iii)。

*证.* (a) 对 $\varphi\in\mathrm{Dom}(\mathcal A)=\mathrm{Dom}(B)$，$s\mapsto e^{-(t-s)B}e^{-s\mathcal A}\varphi$ 在 $[0,t]$ 上强可微，导数 $e^{-(t-s)B}(B-\mathcal A)e^{-s\mathcal A}\varphi=e^{-(t-s)B}Ke^{-s\mathcal A}\varphi$；积分得 Duhamel 公式 $e^{-t\mathcal A}=e^{-tB}+\int_0^{t}e^{-(t-s)B}Ke^{-s\mathcal A}ds$（先对稠密集，再由一致有界性延拓）。迭代 $N$ 次，余项范数 $\le\|K\|^{N+1}t^{N+1}/(N+1)!$（$\|e^{-sB}\|,\|e^{-s\mathcal A}\|\le1$，因 $B,\mathcal A\ge0$），趋于 $0$。$D_n(t)$ 是单纯形上正性保持算子之积的强积分：对 $f,g\ge0$，$\langle f,D_n(t)g\rangle$ 是非负被积函数的积分，故 $D_n(t)g\ge0$。
(b) 代换 $s_i=t\sigma_i$：
$$t^{-2}\langle f,D_2(t)g\rangle=\int_{0<\sigma_1<\sigma_2<1}\bigl\langle e^{-t(1-\sigma_2)B}f,\ Ke^{-t(\sigma_2-\sigma_1)B}Ke^{-t\sigma_1B}g\bigr\rangle\,d\sigma .$$
$t\to0^{+}$ 时被积函数逐点趋于 $\langle f,K^{2}g\rangle$（半群在 $0$ 处强连续、$K$ 有界），并被 $\|f\|\|K\|^{2}\|g\|$ 控制；单纯形面积 $\tfrac12$。$K^{2}$ 的核 $k_2(x,z)=\int_Ik_\varepsilon(x,y)k_\varepsilon(y,z)dy$：对 $x,z\in I$，集合 $\{y\in I:|y-x|>\varepsilon,\ |y-z|>\varepsilon\}$ 的测度 $\ge2a-4\varepsilon>0$，其上被积函数 $=w(x-y)w(y-z)>0$（(W1)，$|x-y|,|y-z|<2a$）。故 $k_2>0$ 于 $I\times I$，$\langle f,K^{2}g\rangle=\iint f(x)k_2(x,z)g(z)\,dx\,dz>0$。$\square$

## 4. Perron–Frobenius（取代 Reed–Simon IV 定理 XIII.43–44）

**引理 6**（`THM`）。设 $T\ge0$ 为 $H$ 上的实自伴算子，$e^{-tT}$ 对一切 $t>0$ 正性保持，且遍历（对不几乎处处为零的 $f,g\ge0$ 存在 $t>0$ 使 $\langle f,e^{-tT}g\rangle>0$）。若 $E_0=\min\mathrm{Sp}\,T$ 是特征值，则它单，本征向量可取为几乎处处 $>0$。

*证.* $T$ 实，故本征空间由实向量张成。取实本征向量 $\psi$，记 $S_t=e^{-tT}$，$\|S_t\|=e^{-tE_0}=\max\mathrm{Sp}\,S_t$。正性保持给 $|S_t\psi|\le S_t|\psi|$ 逐点，于是
$$e^{-tE_0}\|\psi\|^{2}=\langle\psi,S_t\psi\rangle\le\langle|\psi|,S_t|\psi|\rangle\le e^{-tE_0}\||\psi|\|^{2}.$$
等号成立；由 $e^{-tE_0}-S_t\ge0$ 得 $(e^{-tE_0}-S_t)^{1/2}|\psi|=0$，即 $S_t|\psi|=e^{-tE_0}|\psi|$，由谱定理 $T|\psi|=E_0|\psi|$。于是 $\psi_\pm:=\frac12(|\psi|\pm\psi)\ge0$ 都在本征空间内且支撑不交：$\langle\psi_+,S_t\psi_-\rangle=e^{-tE_0}\langle\psi_+,\psi_-\rangle=0$ 对一切 $t$。由遍历性 $\psi_+=0$ 或 $\psi_-=0$：$\psi$ 定号，不妨 $\psi\ge0$。严格正：令 $Z=\{\psi=0\}$，$g=\mathbf 1_Z$，$\langle g,S_t\psi\rangle=e^{-tE_0}\langle g,\psi\rangle=0$ 对一切 $t$，由遍历性 $|Z|=0$。单：若本征空间维数 $\ge2$，取两个正交的实本征向量，二者都几乎处处严格定号，内积不能为零。矛盾。$\square$

**引理 7**（偶性，`THM`）。$\mu$ 对称 ⟹ $\mathcal D_{Rv}(\tau)=\mathcal D_v(-\tau)$，$\mathcal E(Rv)=\mathcal E(v)$，$R$ 与 $\mathcal A$ 交换。$R\psi_0$ 是正的基态，由单性 $R\psi_0=c\psi_0$，$c>0$，$c^{2}=1$，故 $R\psi_0=\psi_0$。$\square$

定理 PF 由引理 1–7 得出；对 $\mathcal A-C$ 只需注意 $e^{-t(\mathcal A-C)}=e^{tC}e^{-t\mathcal A}$。$\square$

## 5. 推论的核对

1. **(W1)**：$w(\tau)=\frac{e^{|\tau|/2}}{2|\sinh\tau|}>0$ 对一切 $\tau\ne0$。
2. **(W2)**：$w(\tau)\sim\frac1{2|\tau|}$（$\tau\to0$），$w(\tau)\sim e^{-|\tau|/2}$（$|\tau|\to\infty$），在 $\{\varepsilon<|\tau|<2a\}$ 上连续有界（`A-LEVY-DIRICHLET` 的 Lévy 性证明）。
3. **(W3)**：素数原子 $c_n=\Lambda(n)/\sqrt n\ge0$，有限个；Beurling 类的原子权同样非负。
4. `A-LEVY-DIRICHLET` 的 $\mathcal E_\lambda$ 就是本文的 $\mathcal E$（该记录的第二个等式 $\mathcal E_\lambda=\int\mathcal D_v\,d\mu_\lambda$），其定义域与 $QW_\lambda$ 的型定义域一致。
5. `route-a/legacy/attempts/finite/recheck-pw-nd-alpha2.md` §4.1 第 3 步用的「不变集的型刻画」不再需要：遍历性由引理 5 直接给出；第 3 步中「支撑不交的 $u,v\ge0$ 有 $\mathcal E(u,v)<0$」这一观察与引理 5(b) 的 $K_\varepsilon^{2}$ 核严格正是同一件事的两种写法。

