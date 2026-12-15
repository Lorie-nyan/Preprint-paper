# 经典域上的 E 映射、Mellin 字典与秩二极点缺陷

来源为 Chen Guo 手稿包中的 `e-map-properties.md`，固定版本见[原文件](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/history/audit_thirty-sources/originals/e-map-properties.md)。本稿提取其 §§1、3–7、10.2–10.4、11.2 和 §13 的经典域内容，补齐复数对角值和双侧尾的适用边界。保留的是这些陈述及其证明；没有接收旧 84 页稿 §§7–8 的谱簇识别、计数或基态结论。旧记录 `UNVER-GUO26-INPUT-43` 曾标明 A′ 未经独立复核；本次编辑不冒充新增独立复核。

## 1. 约定与对象

取加法 Fourier 变换
\[
\mathcal Ff(\xi)=\int_{\mathbb R}f(x)e^{-2\pi ix\xi}\,dx,
\qquad
\mathcal S^{\rm ev}_0=\{f\in\mathcal S(\mathbb R):f\text{ 偶},\ f(0)=\mathcal Ff(0)=0\}.
\]
函数可以取复值。乘性群上用 \(d^*u=du/u\)，置
\[
(Ef)(u)=u^{1/2}\sum_{n\ge1}f(nu),\quad
(JF)(u)=F(u^{-1}),\quad
\mathsf MF(s)=\int_0^\infty F(u)u^{1/2-s}\,d^*u,
\quad m_f(\sigma)=\int_0^\infty f(u)u^{\sigma-1}\,du.
\]
令 \(\mathcal T\) 为对数坐标下连同全部导数均超指数衰减的光滑函数：
\[
F\in\mathcal T\iff
\sup_x e^{N|x|}|\partial_x^jF(e^x)|<\infty
\quad\text{对所有 }N,j\ge0.
\]
记 \(\widehat F(t)=\mathsf MF(1/2+it)\)，
\(F^*(u)=\overline{F(u^{-1})}\)。对 \(G=F_1^**F_2\)，变换约定给出
\[
\mathsf MG(s)=\overline{\mathsf MF_1(1-\bar s)}\,\mathsf MF_2(s). \tag{E-MPAIR}
\]
这由卷积变换乘法及变量替换 \(u\mapsto u^{-1}\) 直接得到。

令
\[
2\theta'(t)=\Re\psi(1/4+it/2)-\log\pi,
\]
\[
Q_\infty(F_1,F_2)=\frac1{2\pi}\int_{\mathbb R}
\overline{\widehat F_1(t)}\widehat F_2(t)\,2\theta'(t)\,dt,
\]
\[
\Pi(F_1,F_2)=\overline{\mathsf MF_1(0)}\mathsf MF_2(1)
+\overline{\mathsf MF_1(1)}\mathsf MF_2(0),
\]
\[
Q_p(F_1,F_2)=-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
\bigl(G(n)+G(n^{-1})\bigr),
\qquad W=Q_\infty+\Pi+Q_p,\quad W^{\rm pr}=W-\Pi.
\]
以上配对第一变元反线性。\(W\) 是完整全局型；\(W^{\rm pr}\) 不含极点项。它们在 \(\mathcal T\) 上有定义，不能未经定义域论证便当成整个 \(L^2(d^*u)\) 上的有界算子。

## 2. Poisson、衰减和 Mellin 乘子

**E-POISSON。** 对偶 Schwartz 函数，Poisson 求和给
\[
\sum_{n\ge1}f(nu)=\frac{\mathcal Ff(0)}{2u}-\frac{f(0)}2
+\frac1u\sum_{m\ge1}\mathcal Ff(m/u).
\]
因而在 \(\mathcal S^{\rm ev}_0\) 上有 \(JEf=E\mathcal Ff\)。证明是消去前两项，再乘 \(u^{1/2}\)；Fourier 变换交换两个域条件并在偶函数上为对合。

**E-DECAY。** \(E\mathcal S^{\rm ev}_0\subset\mathcal T\)。当 \(u\ge1\)，Schwartz 估计给
\[
\left|\sum_{n\ge1}f(nu)\right|\le C_M\zeta(M)u^{-M},\qquad M>1.
\]
当 \(0<u\le1\)，上式的 Poisson 表达给 \(C_M\zeta(M)u^{M-1}\)。乘以 \(u^{1/2}\) 后两端均可取任意幂；对数导数逐项求导后同样估计成立。这也证明相关级数在紧集上可以逐项求导。

**E-MELLIN。** \(m_f\) 在 \(\Re\sigma>-2\) 全纯，\(m_f(1)=0\)，而
\[
\mathsf M(Ef)(s)=\zeta(1-s)m_f(1-s),\qquad \Re s<3. \tag{E-MULTIPLIER}
\]
右端在 \(s=0\) 的奇点可去；左端实际上是整函数，并在每个竖带上快速衰减。

证明：偶性和 \(f(0)=0\) 给 \(f(u)=O(u^2)\)，故上述 Mellin 积分在 \(\Re\sigma>-2\) 全纯。\(m_f(1)=\mathcal Ff(0)/2=0\)。先在 \(\Re\sigma>1\) 绝对交换积分与求和，得到
\[
\int_0^\infty\sum_{n\ge1}f(nu)u^{\sigma-1}\,du=\zeta(\sigma)m_f(\sigma).
\]
衰减结论使左端整；右端的 \(\sigma=1\) 极点被 \(m_f(1)=0\) 消去，故解析延拓得到所述范围。整性及竖带衰减也可直接在对数坐标中用指数加权可积性和任意次分部积分证明。

两个附带字典是
\[
E[f(a\cdot)]=a^{-1/2}(Ef)(a\cdot),\qquad
\|Ef\|_{L^2(d^*u)}^2=\frac1{2\pi}\int_{\mathbb R}
|\zeta(1/2-it)|^2|m_f(1/2-it)|^2\,dt. \tag{E-DICTIONARY}
\]
第一式直接换元，第二式为 Mellin–Plancherel。若 \(Ef=0\)，则 \(\zeta(\sigma)m_f(\sigma)=0\) 于 \(\Re\sigma>1\)；在此半平面 \(\zeta\ne0\)，故由解析唯一性和 Mellin 反演 \(f=0\)。这证明经典域上的单射性，不证明任意压缩 \(P_IE\) 的单射性或谱簇识别。

## 3. 完整型的 radical 包含关系

**E-RADICAL。** 对 \(f\in\mathcal S^{\rm ev}_0\)、\(h\in\mathcal T\)，
\[
W(Ef,h)=0.
\]
证明使用标准 Weil 显式公式，在上述约定下其配对形式为
\[
W(F_1,F_2)=\sum_\rho
\overline{\mathsf MF_1(1-\bar\rho)}\mathsf MF_2(\rho), \tag{E-EF}
\]
其中非平凡零点按重数计。

先核容许性：对数超指数衰减类在卷积和求导下封闭，其 Mellin 变换整且在任何固定竖带快速衰减；因此极点值有限，阿基米德积分和素数和绝对收敛。零点计数 \(N(T)=O(T\log(T+2))\) 与任意幂竖带衰减保证零点和绝对收敛。显式公式因此可逐项使用。

由函数方程和共轭对称性，\(1-\rho\)、\(\bar\rho\)、\(1-\bar\rho\) 仍为非平凡零点；Mellin 乘子式在临界带给
\(\mathsf M(Ef)(\rho)=\zeta(1-\rho)m_f(1-\rho)=0\)。把 \(F_1=Ef,F_2=h\) 代入 E-EF，各项均为零。重数只是和式中的权，不要求额外导数消失。

结论是 \(\operatorname{ran}E\subseteq\operatorname{rad}W\)，不把它改成集合等式，不推出 Weil 正性，也不推出压缩完整型 \(QW_\lambda\) 有非零 radical。CC21 与 CCM25 引言的 *contains the range* 正对应这一方向。

## 4. 去极点型上的缺陷

置
\[
A(f)=m_f(0),\qquad B(f)=m_f'(1).
\]
由 E-MULTIPLIER，在 \(s=1\) 使用 \(\zeta(0)=-1/2\)，在 \(s=0\) 使用 \(m_f(1)=0\) 及 \(\zeta(1-s)=-1/s+O(1)\)，得到
\[
\mathsf M(Ef)(1)=-A(f)/2,\qquad \mathsf M(Ef)(0)=B(f). \tag{E-POLES}
\]
以 \(a(u)=u^{1/2}, b(u)=u^{-1/2}\) 记极点泛函，则
\(\Pi=|a\rangle\langle b|+|b\rangle\langle a|\)。由 E-RADICAL，作为试探类上的分布，
\[
W^{\rm pr}Ef=-\Pi Ef=\tfrac12A(f)a-B(f)b. \tag{E-DEFECT}
\]
\(a,b\) 不属于全局 \(L^2(d^*u)\)，所以这个公式是配对/分布恒等式；压缩到有界乘性区间后才成为通常的有限秩算子式。

其通用对角值为
\[
W^{\rm pr}(Ef,Ef)=\Re\bigl(\overline{A(f)}B(f)\bigr),
\]
仅当 \(f\) 为实函数时化为 \(A(f)B(f)\)。缺陷为零当且仅当 \(A(f)=B(f)=0\)。由 \(JE=E\mathcal F\)，
\[
A(\mathcal Ff)=-2B(f),\qquad B(\mathcal Ff)=-A(f)/2,
\]
故双极点消失的经典子空间为 Fourier 不变。它与 CC20 的紧支撑试探空间共享两个消失条件，但二者不是同一空间。

## 5. 压缩时须保留双侧尾

令 \(I=[\lambda^{-1},\lambda]\)，\(P_I\) 为乘 \(\mathbf1_I\)，\(Q_I=1-P_I\)。在紧支撑光滑试探函数上，相关函数的乘性支撑在 \([\lambda^{-2},\lambda^2]\)，故 \(n>\lambda^2\) 的素数项恰为零。因此压缩完整型是 \(QW_\lambda\)，压缩去极点型是 \(QW_\lambda-\Pi\)；两者不能互换。

对经典域的 \(F=Ef,H=Eg\)，可将 E-RADICAL 延伸到 \(P_IF,Q_IF\) 等分段光滑、超指数衰减的函数：其 Mellin 变换在竖带为 \(O((1+|t|)^{-1})\)，两个因子之积满足显式公式的 \(O((1+|t|)^{-2})\) 界；交叉项的一侧仍快速衰减。相关函数保持超指数尾，所以素数和绝对收敛；阿基米德部分由 \(\log(2+|t|)/(1+t^2)\) 可积控制。展开 \(P_I=1-Q_I\) 并消去含完整 \(Ef\) 或 \(Eg\) 的项，得到
\[
QW_\lambda(P_IEf,P_IEg)=W(Q_IEf,Q_IEg). \tag{E-TWO-TAILS}
\]
此式右端是完整的双侧尾。一般经典 Schwartz 输入并不满足 \(Ef=0\) 于 \((0,\lambda^{-1})\)，所以旧稿 §13 的进一步替换 \(Q_I\mapsto\mathbf1_{u>\lambda}\) 不能在这些假设下使用。只有另有带限支撑及合法 Poisson 求和证明时，才可以讨论左尾消失；那些证明由相应 SRB/PL 规范论文负责。

## 6. 未随提取接收的旧内容

旧稿 §11.3 的加权稠密性论证需要另行给出完整逼近证明，本文不使用它。§§12.3、14–16 把经典恒等式接到旧 PDF 的带限延拓、谱簇计数、co-radical、\(\kappa\) 律和楔系数估计；这些下游输入没有由以上经典证明支付，故不随本次提取接收。分布对易恒等式也不能替代压缩定义域和边界项的核验。
