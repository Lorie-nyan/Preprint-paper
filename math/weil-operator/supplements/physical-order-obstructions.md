# 完整 Weil 型的保序、极化及函数路径反例

2026-10-25 整理。保留 PS-A、PS-C—PS-F 的完整证明。奇块结论仅否定所有充分小正时刻的保正性；极化与变号路径不是基态反例。删去从 NX 推物理不变号的当前计划包装。

本文件保存 2026-10-16／17 会话作者稿中的数学单元。原文“本次记录”“下一步”描述历史语境，不是现行研究指令。各结果保持作者证明、作者自查完成但未经独立复核的状态；本次按价值与依赖选取，没有重新独立认证每条估计。

当前依赖：

- [ground-space-division.md](ground-space-division.md)
- [eigenfunction-regularity-and-mobius-source.md](eigenfunction-regularity-and-mobius-source.md)
- [polefree-weil-form.md](../papers/polefree-weil-form.md)


## 来源单元：nx-physical-sign.md，原第 7—44 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

## 1. 规范与可以无条件支付的小窗口锚点

令 \(a=\log\lambda\)，\(I_a=(-a,a)\)，完整算子为 \(A_a\)。记

\[
j(r)=\frac{e^{-|r|/2}}{1-e^{-2|r|}},\qquad
c(x)=\cosh(x/2),\qquad s(x)=\sinh(x/2).
\]

令 \(H_a\) 为**删去完整极点项**后的真实算子，仍包含全部素数幂。则

\[
A_a=H_a+2|c\rangle\langle c|-2|s\rangle\langle s|.
\tag{PS1}
\]

仓库 `history/audit_thirty-sources/originals/polefree-weil-ground-state.md` 已给 \(H_a\) 的 positivity-improving 半群及正、单、偶的谱底向量。以下不把此性质移植给 \(A_a\)。audit_two 的 GC-A/GC-B 已另行支付真实本征函数的有界性及连续零边界。

令 \(p>1\) 是 \(p^3-p-1=0\) 的唯一正根，并令

\[
a_0=\frac12\log p.
\tag{PS2}
\]

**命题 PS-A（一个明确的小窗口正性锚点）。** 对 \(0<a\le a_0\)，完整 \(A_a\) 的谱底单重，真实基态可取实、非负、偶，并且几乎处处严格正。

证明：\(2a\le\log p<\log2\)，所以没有有效素数幂。对 \(0<r\le2a\)，

\[
j(r)\ge2\cosh(r/2)
\quad\Longleftrightarrow\quad e^{3r}\le e^r+1.
\]

于是完整非对角负跳跃密度 \(j(r)-2\cosh(r/2)\) 在实际差区间内非负，且除可能的最大距离端点外严格为正。对角项不影响取模比较；因此 \(q_a[|f|]\le q_a[f]\)，非零集合上相位不一致时严格不等。严格正跳跃连接所有正测度子集，所以对应半群不可约，谱底向量几乎处处正。紧预解和上述严格取模比较给单性，反射不变性给偶性。证毕。

这是实际完整算子的锚点，不是删极点结论。它只覆盖小窗口；当距离超过 \(\log p\) 时，光滑非对角项已经改变符号。


## 来源单元：nx-physical-sign.md，原第 54—55 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

令 \(\beta_0<\beta_1\) 为 \(H_a\) 最低和次低的**全空间**特征值，\(\phi_0>0\) 为其单位底向量，\(P_0=|\phi_0\rangle\langle\phi_0|\)、\(Q_0=I-P_0\)。


## 来源单元：nx-physical-sign.md，原第 107—200 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

### 2.2 整个正锥上的 anti-maximum 原理在这里确实不成立

**命题 PS-C（真实 pole-free resolvent 不是反保序算子）。** 固定 \(a\) 及任意 \(\beta_0<z<\beta_1\)。存在非负 \(f\in C_c^\infty(I_a)\)，使

\[
\langle f,(H_a-z)^{-1}f\rangle>0.
\tag{PS8}
\]

因此不能对第一个谱隙中的 resolvent 使用“每个非负源都被送到非正函数”的统一 anti-maximum 结论。

证明：取内部中心和一个非负 \(L^2\) 单位小包 \(f_\varepsilon(x)=\varepsilon^{-1/2}\eta((x-x_0)/\varepsilon)\)。pole-free 基态 \(\phi_0\) 有界，故 \(|\langle\phi_0,f_\varepsilon\rangle|^2=O(\varepsilon)\)。小包直径小于 \(\log2\) 时，全部非零素数移位的自身相关都为零；阿基米德伸缩给
\(q_{H_a}[f_\varepsilon]=\log(1/\varepsilon)+O(1)\)。

在 \(Q_0\) 上，\(H_a-z\) 严格正。对它及其逆使用 Cauchy–Schwarz，得到

\[
\langle Q_0f_\varepsilon,(H_a-z)^{-1}Q_0f_\varepsilon\rangle
\ge\frac{\|Q_0f_\varepsilon\|^4}
{q_{H_a}[Q_0f_\varepsilon]-z\|Q_0f_\varepsilon\|^2}
\ge\frac{1-O(\varepsilon)}{\log(1/\varepsilon)+C}.
\]

负的底空间贡献只有 \(-O(\varepsilon)/(z-\beta_0)\)。前者严格支配它，给 (PS8)。证毕。

这没有排除**固定特定源 \(c\)** 的 anti-maximum 区间；它排除的是未经证明用正锥级结论一次性支付 (PS6)。对特定源仍需真正的边界比值／Green 函数估计。

### 2.3 奇块的顺序保持也在真素数原子处失效

**定理 PS-D（真实奇扇区不形成保持半区间正锥的半群）。** 若 \(a>\tfrac12\log2\)，把奇函数与 \(L^2(0,a)\) 以标准奇延拓等距同一，则存在固定的非负光滑不交测试 \(u,v\) 及 \(t_0>0\)，使
\(\langle u,e^{-tA_a^-}v\rangle<0\) 对每个 \(0<t<t_0\) 成立。因此该半群在任意小正时刻失去保正性。相同结论对 \(H_a^-\) 也成立。本定理不排除某个较大时刻的算子保正，也不排除最终保正性。

证明：半区间核是 \(\mathcal W(x-y)-\mathcal W(x+y)\)。n=2 原子在
\(x+y=\ell:=\log2\) 上产生**正**耦合 \(w\delta_{x+y=\ell}\)，其中 \(w=\Lambda(2)/\sqrt2>0\)。选不同中心 \(x_0,y_0\in(0,a)\)，满足 \(x_0+y_0=\ell\)；可令 \(|x_0-y_0|<\ell\)。以宽度 \(\varepsilon\) 的非负光滑单位小包 \(u_\varepsilon,v_\varepsilon\) 分别放在这两点，且互为关于 \(\ell/2\) 的镜像。

充分小 \(\varepsilon\) 时它们支撑互不相交，所有直接素数位移均不连接这两个包，其他反射原子也不连接。目标原子的交叉型量恰为 \(w\)。其余跨包的阿基米德核和极点核在这些固定不同点附近光滑，交叉量为 \(O(\varepsilon)\)。故

\[
q_a^-(u_\varepsilon,v_\varepsilon)=w+O(\varepsilon)>0.
\tag{PS9}
\]

固定充分小的 \(\varepsilon\)，令 \(u=u_\varepsilon,v=v_\varepsilon\)。因二者支撑不交，\(\langle u,v\rangle=0\)；两个光滑测试向量在算子域，故
\(\langle u,e^{-tA_a^-}v\rangle=-tq_a^-(u,v)+o(t)<0\)
对所有充分小的正 t 成立。这排除的是整个半群的保正性质，没有给出较大时刻的符号。删除极点只改变 \(O(\varepsilon)\) 项，故 pole-free 奇块同样在充分小正时刻失效。证毕。

因此 (PS7) 的正自伴逆不是已有的 pointwise positive Green 算子。用 \(\psi/m=-\partial_x(A_a^--\theta)^{-1}r_a\) 推物理正性时，既不能跳过这个顺序障碍，也仍需证明该 resolvent 像的单调性。

## 3. 机制二：偏移反射和极化的完整型缺陷

阿基米德光滑核 \(-j(r)\) 随距离增加；完整光滑项

\[
2\cosh(r/2)-j(r),\qquad r>0,
\]

也严格随距离增加。这使通常的短距极化直觉看起来有利。但是负的素数原子集中在特殊距离上，反射会失去这些相关。

**定理 PS-E（真实完整型不满足一般极化下降）。** 对每个 \(a>\tfrac12\log2\)，存在非负 \(f\in C_c^\infty(I_a)\) 及一个保持支撑于 \(I_a\) 的两点极化 \(P\)，使

\[
\|Pf\|_2=\|f\|_2,
\qquad q_a[Pf]>q_a[f].
\tag{PS10}
\]

证明：设 \(\ell=\log2\)，选固定 \(0<d<\min(\ell,2a-\ell)\) 及允许的小偏移 \(s\)。关于 \(x=s\) 反射，令

\[
x=s-(\ell+d)/2,\qquad
y=s-(\ell-d)/2,\qquad
y'=2s-y=s+(\ell-d)/2.
\]

这些点和所需镜像均可放在窗口内。取相同宽度 \(\varepsilon\) 的非负单位包 \(\eta_{\varepsilon,z}\)，定义

\[
f_\varepsilon=(\eta_{\varepsilon,x}+\eta_{\varepsilon,y'})/\sqrt2,
\qquad
Pf_\varepsilon=(\eta_{\varepsilon,x}+\eta_{\varepsilon,y})/\sqrt2.
\]

这正是把每对反射点中的较大值放到 \(x<s\) 一侧的极化。前者两包距离为 \(\ell\)，后者为 \(d<\log2\)。各单包自身型值因完整平移不变而完全抵消。原有 n=2 相关给 \(-w\)，极化后没有素数相关；其余跨包平滑型量为 \(O(\varepsilon)\)。于是

\[
q_a[Pf_\varepsilon]-q_a[f_\varepsilon]
=w+O(\varepsilon)>0.
\tag{PS11}
\]

全部有效素数幂均已纳入：充分窄的包只连接所指定的 n=2 距离，其余项精确为零。证毕。

这不是实际基态的反例。它证明了，不能仅由完整平移不变性、偶性及光滑部分的距离单调性，调用一个全局极化下降定理来强迫物理符号。若极化路线仍要成功，必须证明**真实极小向量特有的**素数相关补偿，而不是忽略反射后的原子失配。


## 来源单元：nx-physical-sign.md，原第 226—286 行

固定版本原文。数学来源基线为 ec90440859af849f3bae114ef99c3a91bfc1e312；归档文件读取于 bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a。

### 4.1 在真实算子域内移动第一 Fourier 根

**定理 PS-F（保持全部相关函数性质的变号路径及其精确代价）。** 固定一个 PS-A 范围内的真实单位基态 \(\psi\)，令 \(F=\widehat\psi\)，\(r>0\) 为第一正实根。存在 \(h\in H^2(\mathbb R)\)，支于同一窗口，使

\[
\widehat h(z)=\frac{F(z)}{z^2-r^2}.
\]

对 \(0<s\le r\)，令

\[
\psi_s=\psi+(r^2-s^2)h,
\qquad
F_s(z)=F(z)\frac{z^2-s^2}{z^2-r^2}.
\tag{PS13}
\]

则整条路径位于同一个**真实完整算子域**，实、偶，Fourier 变换全部零点简单且实，并且

\[
\int\psi_s=\frac{s^2}{r^2}\int\psi>0.
\tag{PS14}
\]

它在物理 \(C^0\) 中连续，却对所有充分小的正 \(s\) 变号。它们不是同一算子的基态：若 \(b=q_a-\theta_a\|\cdot\|^2\)，则

\[
\boxed{\quad
q_a[\psi_s]-\theta_a\|\psi_s\|^2
=(r^2-s^2)^2 b[h]>0\quad(s<r).
\quad}\tag{PS15}
\]

**证明。** 小窗口真基态单、偶，既有 `real-zeros-simplicity.md` 的 RZ-C 给 F 的零点全实；本次记录 `research/positive-direction-selection.md` 的 P-H（亦见 `research/ground-space-division.md` 的 GS-1 在底空间维数为一时）再给实根单重。后一个单根结论不由 RZ-C 单独供给。均值为正；非零 \(PW_a\cap L^2\) 函数不可能只有有限个零点，故存在第一正根。两次合法除零给所示 h；实轴高频多出的 \(t^{-2}\) 衰减说明 \(h\in H^2(\mathbb R)\)，Paley–Wiener 保持支撑。因此 h 在完整算子域，且连续零边界。

当 \(0<s<r\) 时，只把首对根 \(\pm r\) 换成 \(\pm s\)，没有与其他根重合，所以全部根仍简单且实。代入 z=0 得 (PS14)。GC-B 给原基态连续，h 也连续，故路径在 \(C^0\) 连续。

当 \(s\downarrow0\) 时，极限变换为 \(z^2F(z)/(z^2-r^2)\)，不是零函数；其物理函数却均值为零，因此连续实函数的该极限同时有正值和负值。充分小的正 s 保留这些严格正、负值。沿路径因此出现内部零点，同时 (PS14) 仍严格为正、Fourier 全部根仍简单实。

最后，\(b[\psi,h]=0\) 因真实基态弱方程；展开得到 (PS15)。\(b[h]>0\)，否则 h 也在简单底空间，而 \(\widehat h/F=1/(z^2-r^2)\) 不是常数。证毕。

这条路径没有被冒充为不同窗口上的真实基态。它说明全实简单 Fourier 根、实偶、正均值、真算子域、连续零边界和连续延拓这些属性，本身都允许内部节点。真正阻止该路径成为固定窗口基态的是严格变分成本 (PS15)。若要利用全部 a 的 NX 排除类似事件，必须比较窗口扩张所获得的能量与这一成本，不能只依靠分支连续性。

### 4.2 首次接触处的本征方程不自动给强最大值矛盾

假设某临界窗口的真实基态非负并在内部为零。仅有 GC-B 的连续性不保证点态 singular integral 处处存在；不能未经 Dini 正则性就把本征方程代入该点。即使另外支付足够正则性，在偶基态的零点 \(x_0\) 处得到的也只是

\[
\int_{I_a}j(x_0-y)\psi(y)dy
+\sum_{n}\frac{\Lambda(n)}{\sqrt n}
\bigl(\psi(x_0+\log n)+\psi(x_0-\log n)\bigr)
=2c(x_0)\langle c,\psi\rangle.
\tag{PS16}
\]

两边都非负，极点提供了正的右端，故不存在 pole-free 强最小值原理的直接矛盾。这里式子只在已支付点态积分合法性时使用；一般情形应保持弱式或黏性不等式。

正性甚至不能只由连续分支的“首个零”拓扑论证得到：所有真实本征函数在移动端点恒为零，正锥在普通 \(C^0\) 范数中没有保持严格正性的统一余量。NX 的 \(F(iy)/F(0)>0\) 确实排除了一个最终恒负的完整边界层，但不能未经额外边界渐近和变分估计，排除靠近边界形成的负岛或内部接触。

原始 regularity 文献也不允许自动提升所需的点态正则性：Chang-Lara–Saldaña [arXiv:2208.12841v3](https://arxiv.org/pdf/2208.12841)，Theorem 1.1（PDF第3页）要求具有额外 log-Hölder 控制的右端，才取得足够计算 singular integral 的更高内正则；当前有限移位右端从 GC-B 只直接获得连续性。本文不将该附加假设省掉。

