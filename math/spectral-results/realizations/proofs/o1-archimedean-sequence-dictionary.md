# O1：阿基米德序列模型（P=∅、σ=1/2）与 CM22 指定实现 W_sa 的偶扇区字典

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 8，均已处置，见 §7）；最终独立增量复核 PASS。

本地子命题 O1-ARCH-SEQUENCE-DICTIONARY。正式基线 audit_twenty_seven。只处理原 UNVER-C-PROLATE-REALIZATION 子问题 (ii)（P=∅、σ=1/2 时，序列模型与 CM22-T1.6 的 W_sa 经 CCM24 酉变换的对应），不处理 (i) 一般有限 P、σ>0 的亏指数，也不处理 (iii) 原截断 E_NWE_N 的强预解行为。复用正式 THM：CCM24-ALG-N、CCM24-T3.1、CCM24-P2.1、C-ARCH-JACOBI、CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY 与经典清单条目 CLASSIC-HermiteOscillator、CLASSIC-JacobiDeficiency，不重证它们；T1–T11、V1–V3、J1–J3 不涉及也不重证。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

## 1. 目标与范围

### 1.1 原对象：序列模型

Hilbert 空间 $\ell^2=\ell^2(\mathbb N_0)$，标准基 $e_m$（$m\ge0$），$c_{00}$ 为有限支撑序列；内积在第一变量线性。固定 $\lambda>0$（C 路线取 $\lambda>1$；本文件全部结论对一切 $\lambda>0$ 成立，常数只经 $\rho^2$、$c$ 依赖 $\lambda$）。04-ROUTE-C.md §C.1–§C.2 在 $\mathcal P=\varnothing$、$\sigma=\tfrac12$ 的对象：权
$$
w(t):=w_{\varnothing,1/2}(t)=\bigl|\pi^{-(1/2+it)/2}\Gamma\bigl(\tfrac{1/2+it}{2}\bigr)\bigr|^2=\pi^{-1/2}\bigl|\Gamma\bigl(\tfrac14+\tfrac{it}{2}\bigr)\bigr|^2,\qquad t\in\mathbb R,
\tag{1}
$$
$p_m(t)$ 为 $w(t)\,dt$ 的实正交归一多项式，首项系数为正；$J:=J_{1/2}$ 为乘法算子 $t$ 在基 $\{p_m\}$ 下的 Jacobi 矩阵：$J_{m,m+1}=J_{m+1,m}=a_m:=\int t\,p_mp_{m+1}\,w\,dt>0$，对角元为 $0$（$w$ 为偶函数）。C-ARCH-JACOBI（THM）给
$$
a_m^2=(m+1)\bigl(m+\tfrac12\bigr)\qquad(m\ge0),\qquad a_{-1}:=0.
\tag{2}
$$
$Ne_m=me_m$。原辅助参数规范（§C.2 阿基米德、$\sigma=\tfrac12$ 的标准归一化；本册的辅助变形保持 $\rho,c$ 不随 $\sigma$ 变）：
$$
\rho^2:=8\pi\lambda^2,\qquad c:=2\pi\lambda^2-\tfrac14 .
\tag{3}
$$
形式 prolate 矩阵
$$
W:=W_{\rho,1/2}=-J^2+\rho^2N+cI
\tag{4}
$$
看作 $c_{00}$ 上的算子。由 (2)(3)，$W$ 的非零矩阵元恰为
$$
W_{m,m}=-(a_{m-1}^2+a_m^2)+\rho^2m+c=-2m^2+(8\pi\lambda^2-1)m+2\pi\lambda^2-\tfrac34,\qquad
W_{m,m+2}=W_{m+2,m}=-a_ma_{m+1},
\tag{5}
$$
$W_{m,m\pm1}=0$（$J$ 的对角元为零）。记 $T_0$ 为 $W|_{c_{00}}$ 在 $\ell^2$ 中的闭包（$W$ 在 $c_{00}$ 上对称，故可闭）；$T_{\max}$ 为形式作用 $c\mapsto Wc$（每行有限和）限制在 $\mathrm{Dom}(T_{\max}):=\{c\in\ell^2:\ Wc\in\ell^2\}$ 上的算子。$\Gamma:=(-1)^N$（偶权循环对的分次 $\gamma=\exp(i\pi N)$，CCM24-P2.1）；$\ell^2=\ell^2_{0}\oplus\ell^2_{1}$ 按指标 $m$ 的奇偶分解，$\ell^2_r:=\overline{\mathrm{span}}\{e_{2j+r}:j\ge0\}$。

### 1.2 CM22 一侧

$W_\lambda:=-\partial_x(\lambda^2-x^2)\partial_x+(2\pi\lambda)^2x^2$ 作用在 $L^2(\mathbb R)$ 上（CM22-(1)、CM22-(3)：$W=\partial_xp\partial_x+q$，$p=x^2-\lambda^2$，$q=(2\pi\lambda)^2x^2$）。$W_{\min}$ 为 $W_\lambda$ 以 $\mathcal S(\mathbb R)$ 为核的图范数闭包，$W_{\max}=W_{\min}^*$，$\mathrm{Dom}(W_{\max})=\{\xi\in L^2:\ W_\lambda\xi\in L^2\}$（分布意义，CM22-(4)，cm22.txt:153–157）；$\mathrm{Dom}(W_{\min})$、$\mathrm{Dom}(W_{\max})$ 在 Fourier 变换 $\mathcal F f(y)=\int f(x)e^{-2\pi ixy}dx$ 下不变，$W_{\min}$、$W_{\max}$ 与 $\mathcal F$ 交换（cm22.txt:253–255）。宇称 $Rf(x)=f(-x)$，$L^2=L^2_+\oplus L^2_-$；CM22 写出分裂 $W=W^+\oplus W^-$、$E=E^+\oplus E^-$（cm22.txt:366–368）。本文件引用的 cm22.txt 是出版版 PDF 的 pdftotext 默认模式抽取（1232 行，sha256 以 85f9b467 起），行号与语料台账 sources/audit_thirty/literature-ledger/cm22.jsonl 的一致；CM22 的式号一律写作 CM22-(n)；本文件自编的式号为 (1)–(16) 与 (19)–(21)，(17)(18) 空置以免与 CM22-(17)(18) 混淆。CM22-L1.1（THM）：$W_{\min}$ 的亏指数为 $(4,4)$。$W_{sa}$：$W_{\max}$ 到 $L_\beta$ 的限制，$L_\beta=\mathrm{Dom}(W_{sa})$ 由 $\xi\in\mathrm{Dom}(W_{\max})$ 加边界条件 CM22-(17)（于 $\pm\lambda$）、CM22-(18)（偶部 $\xi^+$ 于 $\pm\infty$）、CM22-(19)（奇部 $\xi^-$ 于 $\pm\infty$）给出（cm22.txt:479–508）：
$$
\lim_{x\to\pm\lambda}(\lambda^2-x^2)\partial_x\xi(x)=0,
\tag{CM22-17}
$$
$$
\lim_{x\to\pm\infty}\Bigl[x\sin(2\pi\lambda x)\,\partial_x\xi^+(x)-\bigl(2\pi\lambda x\cos(2\pi\lambda x)-\sin(2\pi\lambda x)\bigr)\xi^+(x)\Bigr]=0 .
\tag{CM22-18}
$$
CM22-T1.6（THM）：(i) $W_{sa}$ 自伴且与 $\mathcal F$ 交换，$L_\beta$ 按构造 $\mathcal F$-不变；(iii) $W_{sa}$ 是 $W_{\min}$ 的（与 $P_\lambda$、$\widehat P_\lambda$ 都交换的唯一）自伴延拓。

Hermite 函数 $h_n$ 按 CLASSIC-HermiteOscillator：$h_n(x)=c_nH_n(\sqrt{2\pi}\,x)e^{-\pi x^2}$，$c_n>0$，$\{h_n\}$ 是 $L^2(\mathbb R)$ 的规范正交基，$(-\partial_x^2+4\pi^2x^2)h_n=4\pi(n+\tfrac12)h_n$，$\mathcal Fh_n=(-i)^nh_n$；$Rh_n=(-1)^nh_n$（$H_n$ 的奇偶性）。$h_0=2^{1/4}e^{-\pi x^2}$（CCM24 mainc2m24fine.tex:461–463；与 $c_0>0$ 及归一化一致）。$S:=-i(x\partial_x+\tfrac12)$，$N_Hh_n=nh_n$。CCM24-ALG-N（THM）：微分表达式的精确恒等式
$$
W_\lambda=-S^2+4\pi\lambda^2\bigl(N_H+\tfrac12\bigr)-\tfrac14 .
\tag{6}
$$

### 1.3 本次记录要证的命题

**定理 A（酉字典与公共核上的形式作用）.** 令 $V:\ell^2\to L^2_+$，$Ve_m:=i^mh_{2m}$。则
(i) $V$ 是到 $L^2_+=L^2(\mathbb R)^{\rm ev}$ 上的酉算子，$Vc_{00}=\mathrm{span}\{h_{2m}\}=:D_0\subset\mathcal S(\mathbb R)$，$V^*\mathcal FV=\Gamma$；$V\ell^2_0=\{f\in L^2_+:\mathcal Ff=f\}$，$V\ell^2_1=\{f\in L^2_+:\mathcal Ff=-f\}$。
(ii) 对 $c\in c_{00}$：$S(Vc)\in D_0$ 且 $V^*SVc=Jc$；$V^*N_HVc=2Nc$。
(iii) 对 $c\in c_{00}$：$W_\lambda(Vc)\in D_0$ 且 $V^*W_\lambda Vc=Wc$，$\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-\tfrac14$ 如 (3)。即微分算子 $W_\lambda$ 在 $L^2_+$ 的规范正交基 $\{i^mh_{2m}\}$ 下的矩阵恰是 C 路线的形式矩阵 (5)。

**命题 E（CCM24 酉字典的实际输入）.** 设 $\mathcal V=\mathcal M\circ\mathcal U:L^2_+\to L^2(\mathbb R,dm)$ 为 CCM24-T3.1 的 Hardy–Titchmarsh 酉变换，$dm(s)=(2\pi)^{-3/2}|\Gamma(\tfrac14+\tfrac{is}2)|^2ds$，$\mathcal P_m$ 为 CCM24 式 (basicpols) 的多项式，$\mathcal Vh_{2m}=(-1)^m\mathcal P_m$，$\mathcal VS\mathcal V^*=M_s$（乘以 $s$）。则 $\mathcal P_m=i^mp_m$，其中 $p_m$ 是 $dm$（等价地 (1) 的 $w$，二者只差正常数 $dm=2^{-3/2}\pi^{-1}w(s)ds$）的首项系数为正的实正交归一多项式；于是 $\mathcal V\,Ve_m=p_m$，多项式在 $L^2(dm)$ 中稠密，而 $M_s$ 在基 $\{p_m\}$ 下的矩阵等于 $S$ 在基 $\{Ve_m\}$ 下的矩阵 $J$。CCM24-T3.1(ii) 的「$h_{2n}\to(-1)^n\mathcal P_n$」按实正交归一多项式读作 $h_{2n}\mapsto(-i)^np_n$。

**定理 B（极小闭包、子扇区与亏指数）.** (i) $VT_0V^*=W_{\min}^+$（$W_{\min}$ 在 $L^2_+$ 上的约化部分），$VT_{\max}V^*=W_{\max}^+$，且 $T_0^*=T_{\max}$。(ii) $\Gamma$ 约化 $T_0$ 与 $T_{\max}$：$T_0=T_0^{(0)}\oplus T_0^{(1)}$，$T_0^{(r)}$ 是 $W$ 限制到 $c_{00}\cap\ell^2_r$ 的闭包，在子指标 $j$（$m=2j+r$）下是三对角 Jacobi 矩阵，系数
$$
D^{(0)}_j=-8j^2+(16\pi\lambda^2-2)j+2\pi\lambda^2-\tfrac34,\quad E^{(0)}_j=-\tfrac14\sqrt{(4j+1)(4j+2)(4j+3)(4j+4)},
$$
$$
D^{(1)}_j=-8j^2+(16\pi\lambda^2-10)j+10\pi\lambda^2-\tfrac{15}4,\quad E^{(1)}_j=-\tfrac14\sqrt{(4j+3)(4j+4)(4j+5)(4j+6)},
\tag{7}
$$
$D^{(r)}_j=W_{2j+r,2j+r}$、$E^{(r)}_j=W_{2j+r,2j+r+2}$。$V\ell^2_0$、$V\ell^2_1$ 分别是 S-HERMITE-DEFICIENCY 的 $r=0$、$r=2$ 两条链。(iii) $T_0^{(0)}$、$T_0^{(1)}$ 的亏指数各为 $(1,1)$，$T_0$ 的亏指数为 $(2,2)$，$\dim\mathrm{Dom}(T_{\max})/\mathrm{Dom}(T_0)=4$。全空间的 $(4,4)$ 不赋给任何子扇区：$(4,4)=(2,2)_{\rm even}+(2,2)_{\rm odd}$，$(2,2)_{\rm even}=(1,1)_{\mathcal F=+1}+(1,1)_{\mathcal F=-1}$。

**定理 C（指定延拓 $W_{sa}$ 的序列刻画）.** 令 $\beta:=\mathbf 1_{I}$（$I=[-\lambda,\lambda]$），$\widehat\beta:=\mathcal F\beta=\sin(2\pi\lambda y)/(\pi y)$，
$$
b:=V^*\beta,\qquad b_m=(-i)^m\kappa_m,\qquad \kappa_m:=\int_{-\lambda}^{\lambda}h_{2m}(x)\,dx\in\mathbb R,
\tag{8}
$$
$b^{(0)}:=(b_{2j})_j\in\ell^2_0$、$b^{(1)}:=(b_{2j+1})_j\in\ell^2_1$。则 $W_{sa}$ 被 $L^2_+$ 约化，$W_{sa}^+$ 在 $L^2_+$ 上自伴，$\mathrm{Dom}(W_{sa}^+)=\mathrm{Dom}(W_{\min}^+)\dotplus\mathrm{span}\{\beta,\widehat\beta\}$；$T_{sa}:=V^*W_{sa}^+V$ 是 $\ell^2$ 上的自伴算子，$T_0\subsetneq T_{sa}\subsetneq T_{\max}$，
$$
\mathrm{Dom}(T_{sa})=\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b,\Gamma b\}
=\bigl(\mathrm{Dom}(T_0^{(0)})\dotplus\mathbb Cb^{(0)}\bigr)\oplus\bigl(\mathrm{Dom}(T_0^{(1)})\dotplus\mathbb Cb^{(1)}\bigr),\qquad T_{sa}c=Wc .
\tag{9}
$$
$T_{sa}$ 与 $\Gamma$ 交换，$T_{sa}=T_{sa}^{(0)}\oplus T_{sa}^{(1)}$，每个 $T_{sa}^{(r)}$ 是亏指数 $(1,1)$ 的 $T_0^{(r)}$ 的自伴延拓，由唯一的 von Neumann 参数 $\theta_r\in U(1)$ 确定（相对于 $\ker(T^{(r)}_{\max}\mp i)$ 中一组固定归一化的单位向量）。后果：$c_{00}$（以及 $\mathrm{Dom}(T_0)$ 的任何子空间）不是 $T_{sa}$ 的核；$c_{00}+\mathrm{span}\{b^{(0)},b^{(1)}\}$ 是 $T_{sa}$ 的核；$D_0=\mathrm{span}\{h_{2m}\}$ 不是 $W_{sa}^+$ 的核，$D_0+\mathrm{span}\{\beta,\widehat\beta\}$ 是。

**推论 D（边界条件的序列形式）.** 对 $r\in\{0,1\}$，在链坐标 $c_j:=c_{2j+r}$ 下令 $\mathcal W^{(r)}_j(c,d):=E^{(r)}_j\bigl(c_{j+1}\overline{d_j}-c_j\overline{d_{j+1}}\bigr)$。对 $c,d\in\mathrm{Dom}(T^{(r)}_{\max})$，$\lim_j\mathcal W^{(r)}_j(c,d)$ 存在且等于 $\langle T_{\max}c,d\rangle-\langle c,T_{\max}d\rangle$，并且
$$
\mathrm{Dom}(T_{sa}^{(r)})=\Bigl\{c\in\mathrm{Dom}(T^{(r)}_{\max}):\ \lim_{j\to\infty}\mathcal W^{(r)}_j\bigl(c,b^{(r)}\bigr)=0\Bigr\}.
\tag{10}
$$
这是 CM22 边界条件 CM22-(17)+CM22-(18) 在偶扇区的序列形式：$\xi\in\mathrm{Dom}(W_{\max}^+)$ 满足 CM22-(17)(18) $\iff$ $c=V^*\xi$ 的两条链分量满足 (10)。

**命题 F（边界向量的显式计算）.** $\kappa_m=2I_m$，$I_0=2^{1/4}\operatorname{erf}(\sqrt\pi\,\lambda)/2$，
$$
I_m=\sqrt{\tfrac{2m-1}{2m}}\,I_{m-1}-\frac{h_{2m-1}(\lambda)}{\sqrt{2\pi m}}\qquad(m\ge1).
\tag{11}
$$

这些命题只建立 $\mathcal P=\varnothing$、$\sigma=\tfrac12$ 的字典；它们不给一般 $\mathcal P$ 的亏指数，不给原截断的强预解行为，也不给谱底、符号、单性、最低向量或 RH 的任何结论。

## 2. 结论与状态

已证（完整独立对抗复核 PASS，BLOCKER 0／MAJOR 0／MINOR 8，MINOR 均已处置，见 §7）：定理 A、命题 E、定理 B、定理 C、推论 D、命题 F。合起来：C 路线的阿基米德序列模型在 $c_{00}$ 上就是 CM22 的微分算子 $W_\lambda$ 在基 $\{i^mh_{2m}\}$ 下的矩阵；其闭包是 $W_{\min}$ 的偶部，不是 $W_{sa}$ 的偶部；$W_{sa}$ 的偶部在序列侧由两个显式向量 $b^{(0)}$、$b^{(1)}$ 挂到极小闭包上，边界条件为 (10)。闭实现由此在偶扇区被识别为 $T_{sa}=T_{\max}|_{\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b^{(0)},b^{(1)}\}}$。没有宣称：$\mathrm{Dom}(T_0)$ 的逐项渐近刻画、von Neumann 参数 $\theta_r$ 的值、$\kappa_m$ 的渐近、原截断 $E_NWE_N$ 的预解极限、素数 $\mathcal P\ne\varnothing$ 的任何结论。

拟定标（仅提案，不改正式语料）：定理 A–D 合为一条自产 THM 记录（空间字典），命题 E 作为对 CCM24-T3.1 的补注（$\mathcal P_m=i^mp_m$ 的相位读法），命题 F 作为工具。完整独立复核认可定理 A–D 完整覆盖子问题 (ii)：O1 本地 reviewed（$\mathcal P=\varnothing$、$\sigma=\tfrac12$ 的完整字典），原 UNVER-C-PROLATE-REALIZATION 的子问题 (ii) 本地 resolved，(i)(iii) 仍 unresolved；正式 audit_twenty_seven 索引不变，本地 reviewed 不自动成为正式 THM。

## 3. 输入表

| 输入 | 正式状态 | 位置 | 本次记录准确消费范围 |
|---|---|---|---|
| CCM24-ALG-N | THM | shared/legacy/attempts/prolate-restriction.md §2；CM22-(1) | 恒等式 (6)，作为微分表达式对 $C^2$ 函数成立，用于 $D_0\subset\mathcal S$ |
| CLASSIC-HermiteOscillator | 清单 | 91-SOURCES.md §C.1 | $\{h_n\}$ 规范正交基、振子本征值、$\mathcal Fh_n=(-i)^nh_n$、$h_n=c_nH_n(\sqrt{2\pi}x)e^{-\pi x^2}$ |
| Hermite 多项式的两条递推 | 背景 | 由母函数 $e^{2\xi t-t^2}$ 两行推出，§4.1 | 梯算子关系 (12)(13)，交叉核 CCM24 (basiceq) mainc2m24fine.tex:546–548 |
| C-ARCH-JACOBI | THM | route-c/legacy/attempts/variation/weight-variation.md §6 | $a_m^2=(m+1)(m+\tfrac12)$，即 (2)；只用 $\sigma=\tfrac12$ |
| CCM24-T3.1、CCM24 Prop. (fourierfmuall) | THM | mainc2m24fine.tex:420–434、452–455、471–487、518–576 | $\mathcal V$ 酉、$\mathcal Vh_{2m}=(-1)^m\mathcal P_m$、$\mathcal VS\mathcal V^*=M_s$、$\mathcal P_m$ 的显式式与正交归一；只用于命题 E 与交叉核对，定理 A–D 不依赖它 |
| CCM24-P2.1 | THM | mainc2m24fine.tex:293–300 | 偶循环对的分次 $\gamma=\exp(i\pi N)$，只作 $\Gamma$ 的命名依据 |
| CM22 定义与式 CM22-(3)(4)(6)–(10)(17)–(19) | 文献原文 | cm22.txt:142–157、253–255、285–363、366–368、479–508 | $W$、$W_{\min}$、$W_{\max}$、Lagrange 括号与 $\Omega$、宇称分裂、$W_{sa}$ 的定义域 |
| CM22-L1.1 | THM | cm22.txt:256–265 | $(4,4)$，只经 S-HERMITE-DEFICIENCY 间接使用，并作一致性核对 |
| CM22-L1.3 | THM | cm22.txt:181–183（证明文本在默认模式抽取中交错于 184–225 与 267–275）| $P_\lambda f\in\mathrm{Dom}(W_{\max})$、$W(P_\lambda f)=P_\lambda Wf$（$f$ 在 $I$ 的邻域上光滑）；§4.5 另给 $f\equiv1$ 的直接验证 |
| CM22-T1.6 | THM | cm22.txt:512–540（陈述 512–524，(i)(ii) 的证明 525–534，(iii) 的证明 535–540）| (i) $W_{sa}$ 自伴、与 $\mathcal F$ 交换、$L_\beta$ 的 $\mathcal F$-不变；(iii) $W_{sa}\supset W_{\min}$；定义 $W_{sa}=W_{\max}|_{L_\beta}$ |
| S-HERMITE-DEFICIENCY | THM | shared/legacy/attempts/extension-flow.md §3 | (a) 四条 $n\bmod4$ 链是 $\mathcal F$ 的本征空间；(b) 每条链亏指数 $(1,1)$（计数：$(4,4)$ 配 CLASSIC-JacobiDeficiency）；(b) 中「Hermite 张成上的闭包是 $W_{\min}$」在 §4.4 另给自含证明 |
| CLASSIC-JacobiDeficiency | 清单 | 91-SOURCES.md §C.1 | 只经 S-HERMITE-DEFICIENCY (b) 使用 |
| von Neumann 延拓理论 | 背景 | 00-PROTOCOL-WRITE.md §11 列为背景 | 闭对称算子 $T$ 亏指数 $(n,n)$：$\dim\mathrm{Dom}(T^*)/\mathrm{Dom}(T)=2n$，自伴延拓的定义域在 $\mathrm{Dom}(T)$ 上余维 $n$，$(1,1)$ 时自伴延拓由 $U(1)$ 参数化；约化子空间与伴随的相容 |
| 04-ROUTE-C.md §C.1–§C.2、UNVER-C-PROLATE-REALIZATION | 现行册子、OPEN | audit_twenty_seven | 原对象 (1)–(4) 与子问题 (ii) 的验收 |

没有 OPEN、NUM、THM-COND 或未核文献输入承重。CM22-T1.6 的 concl 中收窄的「(with possibly finitely many exceptions)」一句不被使用。

## 4. 完整证明

### 4.0 约定与背景事实

$\langle f,g\rangle=\int f\bar g\,dx$，$\langle c,d\rangle=\sum c_m\overline{d_m}$。约化：若自伴（或闭对称）算子 $A$ 与酉算子 $U$ 交换（$U\mathrm{Dom}(A)=\mathrm{Dom}(A)$ 且 $UA=AU$），则 $U$ 的每个谱投影约化 $A$，特别地 $U^2$ 的本征空间约化 $A$，$A$ 在约化子空间上的部分 $A^+$ 仍闭对称（自伴），且 $(A^+)^*=(A^*)^+$。von Neumann：闭对称 $T$ 亏指数 $(n_+,n_-)$ 时 $\mathrm{Dom}(T^*)=\mathrm{Dom}(T)\dotplus\ker(T^*-i)\dotplus\ker(T^*+i)$；$n_+=n_-=n$ 时自伴延拓 $\widetilde T$ 满足 $\mathrm{Dom}(\widetilde T)=\mathrm{Dom}(T)\dotplus\{u+\Theta u:u\in\ker(T^*-i)\}$，$\Theta:\ker(T^*-i)\to\ker(T^*+i)$ 酉，故 $\dim\mathrm{Dom}(\widetilde T)/\mathrm{Dom}(T)=n$，$n=1$ 时 $\Theta\in U(1)$；正交直和的亏指数相加；酉等价保持亏指数。

### 4.1 Hermite 梯算子关系（自含）

以 $e^{2\xi t-t^2}=\sum_nH_n(\xi)t^n/n!$ 定义 $H_n$。对 $t$ 微分得 $H_{n+1}=2\xi H_n-2nH_{n-1}$；对 $\xi$ 微分得 $H_n'=2nH_{n-1}$。令 $\varphi_n(\xi):=(2^nn!\sqrt\pi)^{-1/2}H_n(\xi)e^{-\xi^2/2}$，代入即得
$$
\xi\varphi_n=\sqrt{\tfrac{n+1}2}\,\varphi_{n+1}+\sqrt{\tfrac n2}\,\varphi_{n-1},\qquad
\varphi_n'=\sqrt{\tfrac n2}\,\varphi_{n-1}-\sqrt{\tfrac{n+1}2}\,\varphi_{n+1}.
\tag{12}
$$
由 CLASSIC-HermiteOscillator 的定义与归一化，$h_n(x)=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}\,x)$（$\int h_n^2dx=(2\pi)^{1/2}\int\varphi_n^2d\xi/\sqrt{2\pi}=1$，常数为正）。因 $x\partial_x=\xi\partial_\xi$（$\xi=\sqrt{2\pi}x$），由 (12) 两次得 $\xi\partial_\xi\varphi_n=-\tfrac12\varphi_n+\tfrac12\sqrt{n(n-1)}\varphi_{n-2}-\tfrac12\sqrt{(n+1)(n+2)}\varphi_{n+2}$，故
$$
\bigl(x\partial_x+\tfrac12\bigr)h_n=\tfrac12\sqrt{n(n-1)}\,h_{n-2}-\tfrac12\sqrt{(n+1)(n+2)}\,h_{n+2},
\qquad
\bigl(x\partial_x+\tfrac12\bigr)h_{2m}=a_{m-1}h_{2m-2}-a_mh_{2m+2},
\tag{13}
$$
其中 $a_m=\tfrac12\sqrt{(2m+1)(2m+2)}=\sqrt{(m+\tfrac12)(m+1)}$ 与 (2) 一致。(13) 的第二式即 CCM24 (basiceq)：$\langle(H+\tfrac12)h_{2n},h_{2n+2}\rangle=-\tfrac12\sqrt{(2n+1)(2n+2)}$（mainc2m24fine.tex:546–548）。另由 (12)，$h_n'=\sqrt{2\pi}\bigl(\sqrt{\tfrac n2}h_{n-1}-\sqrt{\tfrac{n+1}2}h_{n+1}\bigr)$，即
$$
h_{n+1}=\sqrt{\tfrac n{n+1}}\,h_{n-1}-\sqrt{\tfrac2{n+1}}\,\frac{h_n'}{\sqrt{2\pi}} .
\tag{14}
$$

### 4.2 定理 A 的证明

(i) $\{h_n\}$ 是规范正交基且 $Rh_n=(-1)^nh_n$，故 $\{h_{2m}\}$ 是 $L^2_+$ 的规范正交基；$V$ 把规范正交基映到规范正交基，是到 $L^2_+$ 上的酉算子，$Vc_{00}=D_0\subset\mathcal S(\mathbb R)$。$\mathcal FVe_m=i^m(-i)^{2m}h_{2m}=(-1)^mVe_m$，$\mathcal F$ 保持 $L^2_+$（$\mathcal F^2=R$），故 $V^*\mathcal FV=\Gamma$，并且 $V\ell^2_0$、$V\ell^2_1$ 是 $\mathcal F|_{L^2_+}$ 的本征值 $+1$、$-1$ 的本征空间。

(ii) 由 (13)，$Sh_{2m}=-i\,a_{m-1}h_{2m-2}+i\,a_mh_{2m+2}$，于是
$$
SVe_m=i^m\bigl(-ia_{m-1}h_{2m-2}+ia_mh_{2m+2}\bigr)=a_{m-1}\,i^{m-1}h_{2m-2}+a_m\,i^{m+1}h_{2m+2}=V(Je_m).
\tag{15}
$$
线性延拓到 $c_{00}$：$SVc=VJc$，特别 $S(Vc)\in D_0$。$N_HVe_m=2mVe_m=V(2Ne_m)$。

(iii) $D_0\subset\mathcal S(\mathbb R)$，(6) 作为微分表达式的恒等式对其成员成立。对 $c\in c_{00}$：$Jc\in c_{00}$，由 (15) 两次 $S^2Vc=SVJc=VJ^2c$；故
$$
W_\lambda Vc=V\bigl(-J^2c\bigr)+4\pi\lambda^2\bigl(V(2Nc)+\tfrac12Vc\bigr)-\tfrac14Vc=V\bigl[(-J^2+8\pi\lambda^2N+2\pi\lambda^2-\tfrac14)c\bigr]=V(Wc),
$$
最后一步是 (3)(4)。因此 $W_\lambda(Vc)\in D_0$ 且 $V^*W_\lambda Vc=Wc$。$\square$

注（基的相位）。在未加相位的基 $\{h_{2m}\}$ 下 $W_\lambda$ 的矩阵为 $\langle W_\lambda h_{2m},h_{2m'}\rangle=i^{\,m'-m}\,W_{m',m}$（$W_{m',m}$ 为 (5) 的矩阵元），即对角元与 (5) 相同、$(m,m+2)$ 元变号为 $+a_ma_{m+1}$（例如 $\langle W_\lambda h_0,h_4\rangle=+\sqrt{3/2}$）；CCM24 (explicitjac1)(explicitjac2) 写出的正非对角元 $\sqrt{3/2},\sqrt{105},\dots$ 正是这一基下 $\mathcal F=\pm1$ 两个子扇区的矩阵（见 §5 (G)）。符号差只是对角酉变换 $\mathrm{diag}(i^m)$，不改变谱、亏指数或任何本文件的结论。

### 4.3 命题 E 的证明

记号取 CCM24：$\mathcal U(f)(s)=\pi^{-1/2}\int_0^\infty f(v)v^{1/2-is}d^*v$，$\mathcal M(f)(s)=\mathcal U(h_0)(s)^{-1}f(s)$，$\mathcal V=\mathcal M\circ\mathcal U:L^2_+\to L^2(\mathbb R,dm)$ 酉（CCM24-T3.1(iii)(iv)），$\mathcal Vh_{2m}=(-1)^m\mathcal P_m$（(ii)），$\mathcal VS\mathcal V^*=M_s$（(iv)），$\mathcal P_m$ 由 mainc2m24fine.tex:518–520 的
$$
\mathcal P_m(x)=\sqrt{(2m)!}\sum_{k=0}^m(-1)^k2^{3k-m}\frac{\prod_{j=0}^{k-1}\bigl(j-\tfrac{ix}2+\tfrac14\bigr)}{(2k)!\,(m-k)!}
$$
给出，次数为 $m$，关于概率测度 $dm$ 正交归一（Prop. (fourierfmuall)(i)）。

引理（相位唯一性）。设 $\mu$ 是支撑无限的正测度，$q,q'$ 是 $L^2(\mu)$ 中次数为 $m$、范数为 $1$、与一切次数 $<m$ 的多项式正交的多项式。则 $q'=\zeta q$，$|\zeta|=1$。证：$q'-\frac{\mathrm{lead}(q')}{\mathrm{lead}(q)}q$ 次数 $<m$ 且与一切次数 $<m$ 的多项式正交，故与自身正交，于是为零（支撑无限时非零多项式范数为正）；由归一化 $|\mathrm{lead}(q')/\mathrm{lead}(q)|=1$。

$\mathcal P_0,\dots,\mathcal P_{m-1}$ 张成次数 $<m$ 的多项式，故 $\mathcal P_m$ 与它们正交。$\mathcal P_m$ 的 $x^m$ 系数只来自 $k=m$ 项：$\prod_{j<m}(j-\tfrac{ix}2+\tfrac14)$ 的首项是 $(-\tfrac i2)^mx^m$，故
$$
\mathrm{lead}(\mathcal P_m)=\sqrt{(2m)!}\,(-1)^m2^{2m}\frac{(-i/2)^m}{(2m)!}=\frac{i^m2^m}{\sqrt{(2m)!}} .
\tag{16}
$$
按引理，$\mathcal P_m=\zeta_mp_m$，$|\zeta_m|=1$，$\zeta_m\kappa'_m=i^m2^m/\sqrt{(2m)!}$（$\kappa'_m>0$ 为 $p_m$ 的首项系数），故 $\zeta_m=i^m$、$\kappa'_m=2^m/\sqrt{(2m)!}$。于是 $\mathcal Vh_{2m}=(-1)^mi^mp_m=(-i)^mp_m$，$\mathcal VVe_m=i^m(-i)^mp_m=p_m$。因 $\mathcal V$ 是到 $L^2(dm)$ 上的酉算子而 $\{h_{2m}\}$ 是基，$\{p_m\}$ 是 $L^2(dm)$ 的规范正交基，多项式稠密；$dm$ 与 (1) 的 $w\,ds$ 只差正常数 $2^{-3/2}\pi^{-1}$（§5 (D) 核得 $\int w\,dt=2^{3/2}\pi$），正交归一多项式只差同一正常数的平方根，Jacobi 矩阵相同。最后 $M_s=\mathcal VS\mathcal V^*$ 在基 $\{p_m\}=\{\mathcal VVe_m\}$ 下的矩阵等于 $S$ 在基 $\{Ve_m\}$ 下的矩阵，由定理 A(ii) 为 $J$；这与 C-ARCH-JACOBI（$M_s$ 的 Jacobi 矩阵的非对角元 $a_m$）相容，也与 CCM24 Prop. (fourierfmuall)(ii)（在基 $\{\mathcal P_m\}=\{i^mp_m\}$ 下 $M_x$ 的矩阵为 $\mathrm{diag}(i^m)J\,\mathrm{diag}(i^m)^*$，上对角元 $\mp ia_m$）相容。$\square$

### 4.4 定理 B 的证明

(a) $T_0^*=T_{\max}$。$d\in\mathrm{Dom}(T_0^*)$ 当且仅当存在 $g\in\ell^2$ 使 $\langle We_m,d\rangle=\langle e_m,g\rangle$ 对一切 $m$。$W$ 实对称且每行有限，$\langle We_m,d\rangle=\sum_kW_{k,m}\overline{d_k}=\overline{(Wd)_m}$，故 $g=Wd$（形式作用），条件即 $Wd\in\ell^2$。

(b) 宇称约化。$W_\lambda$ 在 $\mathcal S(\mathbb R)$ 上与 $R$ 交换，$R\mathcal S=\mathcal S$，$R$ 酉，故 $R$ 保持 $\mathrm{Dom}(W_{\min})$ 并与 $W_{\min}$ 交换；$L^2_\pm$ 约化 $W_{\min}$，$W_{\min}=W_{\min}^+\oplus W_{\min}^-$，取伴随得 $W_{\max}=W_{\max}^+\oplus W_{\max}^-$，$(W_{\min}^\pm)^*=W_{\max}^\pm$。

(c) $VT_0V^*=W_{\min}^+$。令 $A$ 为 $W_\lambda|_{D_0}$ 在 $L^2_+$ 中的闭包；由定理 A(iii) 与 $V$ 的酉性，$VT_0V^*=A$。$D_0\subset\mathcal S(\mathbb R)\cap L^2_+$，故 $A\subset W_{\min}^+$。反向：设 $f\in\mathcal S(\mathbb R)\cap L^2_+$，$f=\sum_mc_mh_{2m}$，$c_m=\langle f,h_{2m}\rangle$。记 $\mathbf H=-\partial_x^2+4\pi^2x^2$，它在 $\mathcal S$ 上对称并保持 $\mathcal S$，故对每个 $k$，$c_m=(4\pi(2m+\tfrac12))^{-k}\langle\mathbf H^kf,h_{2m}\rangle$，$|c_m|\le C_k(2m+\tfrac12)^{-k}$：Hermite 系数速降。$W_\lambda$ 在 $\mathcal S$ 上对称（CM22：real, symmetric），故 $W_\lambda f$ 的系数为 $\langle W_\lambda f,i^{m'}h_{2m'}\rangle=\langle f,W_\lambda(i^{m'}h_{2m'})\rangle=\langle f,V(We_{m'})\rangle=\sum_mW_{m,m'}\langle f,Ve_m\rangle=(W\tilde c)_{m'}$，其中 $\tilde c:=V^*f=(i^{-m}c_m)_m$ 也速降，即 $V^*(W_\lambda f)=W\tilde c$。令 $f_K:=V\tilde c^{(K)}$（$\tilde c$ 截到 $m\le K$）$\in D_0$。则 $f_K\to f$，而 $\|W_\lambda f-W_\lambda f_K\|=\|W\tilde c-W\tilde c^{(K)}\|$；由 (5)，$|(W\tilde c-W\tilde c^{(K)})_{m'}|$ 只在 $m'\ge K-1$ 处非零且 $\le C(m'+1)^2\sum_{|m-m'|\le2}|\tilde c_m|$，速降性给 $\to0$。故 $f\in\mathrm{Dom}(A)$ 且 $Af=W_\lambda f$，$A\supset W_\lambda|_{\mathcal S\cap L^2_+}$。最后，$\xi\in\mathrm{Dom}(W_{\min}^+)$ 时存在 $g_k\in\mathcal S$ 以图范数趋于 $\xi$；$P_+:=\tfrac12(1+R)$ 保持 $\mathcal S$、与 $W_\lambda$ 交换，$P_+g_k\in\mathcal S\cap L^2_+$ 以图范数趋于 $P_+\xi=\xi$，故 $\xi\in\mathrm{Dom}(A)$，$A\xi=W_{\min}\xi$。因此 $A=W_{\min}^+$。取伴随并用 (a)(b)：$VT_{\max}V^*=VT_0^*V^*=(VT_0V^*)^*=(W_{\min}^+)^*=W_{\max}^+$。（S-HERMITE-DEFICIENCY (b) 对全部 $n$ 的 Hermite 张成断言同一事实，此处的自含论证不依赖它。）

(d) 子扇区。由 (5)，$W$ 只连接 $m\leftrightarrow m,m\pm2$，故 $W$ 保持 $c_{00}\cap\ell^2_r$（$r=0,1$），与酉算子 $\Gamma$ 在 $c_{00}$ 上交换；取闭包，$\Gamma$ 约化 $T_0$，$T_0=T_0^{(0)}\oplus T_0^{(1)}$，$T_0^{(r)}$ 为 $W|_{c_{00}\cap\ell^2_r}$ 的闭包，同理 $\Gamma$ 约化 $T_{\max}=T_0^*$。在子指标 $j$ 下 $W|_{\ell^2_r}$ 是三对角矩阵，对角 $D^{(r)}_j=W_{2j+r,2j+r}$，非对角 $E^{(r)}_j=W_{2j+r,2j+r+2}=-a_{2j+r}a_{2j+r+1}$；代入 (2)(5)：$m=2j$ 时 $W_{m,m}=-8j^2+(16\pi\lambda^2-2)j+2\pi\lambda^2-\tfrac34$，$a_{2j}a_{2j+1}=\tfrac14\sqrt{(4j+1)(4j+2)(4j+3)(4j+4)}$；$m=2j+1$ 时 $W_{m,m}=-8j^2+(16\pi\lambda^2-10)j+10\pi\lambda^2-\tfrac{15}4$，$a_{2j+1}a_{2j+2}=\tfrac14\sqrt{(4j+3)(4j+4)(4j+5)(4j+6)}$，即 (7)。由定理 A(i)，$V\ell^2_0=\overline{\mathrm{span}}\{h_{4j}\}$、$V\ell^2_1=\overline{\mathrm{span}}\{h_{4j+2}\}$，正是 S-HERMITE-DEFICIENCY (a) 的 $n\equiv0$、$n\equiv2\pmod4$ 两条链。

(e) 亏指数。S-HERMITE-DEFICIENCY (b)（THM）：每条 $n\bmod4$ 链上 $W_\lambda$ 的闭包亏指数为 $(1,1)$（$(4,4)$ 由 CM22-L1.1，四条链各为 $(0,0)$ 或 $(1,1)$ 由 CLASSIC-JacobiDeficiency）。这里消费的是该记录 concl (b) 的演绎读法——$(4,4)$、四条链各为 $(0,0)$ 或 $(1,1)$、全指标 Hermite 张成上的闭包等于 $W_{\min}$ 三者合起来逼出四条链各 $(1,1)$——而不是其来源文件 shared/legacy/attempts/extension-flow.md §3.2 的数值表；其中「闭包等于 $W_{\min}$」的偶扇区一半即 (c)，奇扇区一半由 (c) 的同一论证把 $h_{2m}$ 换成 $h_{2m+1}$ 得到，故除 CM22-L1.1 外各环节自含。$T_0^{(r)}$ 与相应链上的闭包酉等价（$V$ 与 (c) 的论证限制到链上），故 $T_0^{(0)}$、$T_0^{(1)}$ 亏指数各 $(1,1)$，$T_0$ 为 $(2,2)$，$\dim\mathrm{Dom}(T_{\max})/\mathrm{Dom}(T_0)=4$。一致性：$W_{\min}^+$ 亏指数 $(2,2)$ 给 $\dim E^+=4$，与 CM22 引理 1.5 的四元基（CM22-T1.6 note (b)）及 $(4,4)=(2,2)+(2,2)$ 相符。$\square$

### 4.5 定理 C 的证明

第 0 步（约化）。CM22-T1.6(i)：$W_{sa}$ 自伴且与 $\mathcal F$ 交换，故与 $R=\mathcal F^2$ 交换，$L^2_+$ 约化 $W_{sa}$：$W_{sa}=W_{sa}^+\oplus W_{sa}^-$，$W_{sa}^+$ 在 $L^2_+$ 上自伴。CM22-T1.6(iii)：$W_{sa}\supset W_{\min}$；按定义 $W_{sa}\subset W_{\max}$。取偶部：$W_{\min}^+\subset W_{sa}^+\subset W_{\max}^+$，$\mathrm{Dom}(W_{sa}^+)=\{\xi\in\mathrm{Dom}(W_{\max}^+):\text{CM22-(17),(18)}\}$。

第 1 步（$\beta,\widehat\beta\in\mathrm{Dom}(W_{sa}^+)$）。$\beta=\mathbf 1_I$ 偶。分布意义下 $\partial_x\beta=\delta_{-\lambda}-\delta_\lambda$，而 $(\lambda^2-x^2)\delta_{\pm\lambda}=0$（系数在支撑点为零），故 $-\partial_x\bigl((\lambda^2-x^2)\partial_x\beta\bigr)=0$，$W_\lambda\beta=q\beta=(2\pi\lambda)^2x^2\mathbf 1_I\in L^2$：$\beta\in\mathrm{Dom}(W_{\max}^+)$，$W_{\max}\beta=(2\pi\lambda)^2x^2\mathbf 1_I$（这是 CM22-L1.3 证明中 $f\equiv1$ 的情形：$W(P_\lambda f)=P_\lambda Wf$）。CM22-(17)：在 $x\ne\pm\lambda$ 处 $\partial_x\beta=0$，极限为 $0$。CM22-(18)：$\beta$ 在 $|x|>\lambda$ 上为零，极限为 $0$。故 $\beta\in\mathrm{Dom}(W_{sa}^+)$。$\widehat\beta=\mathcal F\beta$：$L_\beta$ 按构造 $\mathcal F$-不变（CM22-T1.6(i) 的证明，cm22.txt:525–526），故 $\widehat\beta\in\mathrm{Dom}(W_{sa})$，又偶，故 $\in\mathrm{Dom}(W_{sa}^+)$。直接核对亦可：$\widehat\beta(y)=\sin(2\pi\lambda y)/(\pi y)$ 实解析（紧支撑 $L^1$ 函数的 Fourier 变换），CM22-(17) 中 $(\lambda^2-x^2)\partial_x\widehat\beta\to0$；CM22-(18) 中以 $\xi=\widehat\beta$，$\partial_x\xi=2\lambda\cos(2\pi\lambda x)/x-\sin(2\pi\lambda x)/(\pi x^2)$，
$$
x\sin(2\pi\lambda x)\partial_x\xi-\bigl(2\pi\lambda x\cos(2\pi\lambda x)-\sin(2\pi\lambda x)\bigr)\xi
=\Bigl(2\lambda\sin\cos-\frac{\sin^2}{\pi x}\Bigr)-\Bigl(2\lambda\cos\sin-\frac{\sin^2}{\pi x}\Bigr)=0
$$
对一切 $x\ne0$ 恒成立（辐角 $2\pi\lambda x$ 略去）。另按 CM22 的原始定义 $L_\beta=\bigcap_\pm\ker L_{\beta\pm}\cap\bigcap_\pm\ker L_{\widehat\beta\pm}$（$L_{\beta\pm}(\xi)=i\Omega(\xi,\beta_\pm)$、$L_{\widehat\beta\pm}(\xi)=i\Omega(\xi,\widehat\beta_\pm)$，CM22-(11)；$\Omega$ 见第 2 步）可以不经显式边界条件直接核：偶函数与奇函数的 $\Omega$ 配对为零（$\Omega=\Omega^+\oplus\Omega^-$，因 $W_{\max}$ 保持宇称），故只需 $\Omega(\beta,\beta)=\Omega(\beta,\widehat\beta)=\Omega(\widehat\beta,\beta)=\Omega(\widehat\beta,\widehat\beta)=0$：$\Omega(\beta,\beta)=\tfrac1i\bigl(\langle q\beta,\beta\rangle-\langle\beta,q\beta\rangle\bigr)=0$（实值）；$\Omega(\beta,\widehat\beta)=\tfrac1i\bigl(\langle q\beta,\widehat\beta\rangle-\langle\beta,\mathcal F(q\beta)\rangle\bigr)=\tfrac1i\bigl(\langle q\beta,\widehat\beta\rangle-\overline{\langle q\beta,\widehat\beta\rangle}\bigr)=0$（$W_{\max}$ 与 $\mathcal F$ 交换给 $W_{\max}\widehat\beta=\mathcal F(q\beta)$；$\mathcal F$ 酉且 $\mathcal F^{-1}\beta=\mathcal F^{-1}R\beta=\mathcal F\beta=\widehat\beta$（$\beta$ 偶、$\mathcal F^2=R$），故 $\langle\beta,\mathcal F(q\beta)\rangle=\langle\widehat\beta,q\beta\rangle$；$q\beta$ 为实偶函数、$\widehat\beta$ 实值，使内积为实）；$\Omega(\widehat\beta,\beta)=\overline{\Omega(\beta,\widehat\beta)}=0$，$\Omega(\widehat\beta,\widehat\beta)=0$（$\widehat\beta$ 与 $W_{\max}\widehat\beta=\mathcal F(q\beta)$ 均实值）。故 $\beta,\widehat\beta\in L_\beta$ 也可由定义直接得出。

第 2 步（$\beta,\widehat\beta$ 模 $\mathrm{Dom}(W_{\min}^+)$ 线性无关）。对 $\xi,\eta\in\mathrm{Dom}(W_{\max})$ 令 $\Omega(\xi,\eta):=\tfrac1i\bigl(\langle W_{\max}\xi,\eta\rangle-\langle\xi,W_{\max}\eta\rangle\bigr)$（CM22-(6)），它在第一变量线性、第二变量共轭线性；若 $\eta\in\mathrm{Dom}(W_{\min})=\mathrm{Dom}(W_{\max}^*)$ 则 $\langle W_{\max}\xi,\eta\rangle=\langle\xi,W_{\min}\eta\rangle$，故 $\Omega(\xi,\eta)=0$。括号 $[\xi,\eta]:=-p(\xi\eta'-\eta\xi')$，$p=x^2-\lambda^2$（CM22-(8)）。对在 $[a,b]\subset\mathbb R\setminus\{\pm\lambda\}$ 上 $C^2$ 的 $\xi,\eta$，分部积分两次给
$$
\int_a^b\bigl((W_\lambda\xi)\bar\eta-\xi\,\overline{W_\lambda\eta}\bigr)dx=\bigl[p(\xi'\bar\eta-\xi\bar\eta')\bigr]_a^b=[\xi,\bar\eta]\big|_a^b
\tag{19}
$$
（$q$ 项相消，$\int p\xi'\bar\eta'$ 两次出现相消；这是 CM22-(9)）。取 CM22 的偶函数 $\alpha:=\alpha_+$：在 $\tfrac34\lambda\le|x|\le\tfrac54\lambda$ 上 $\alpha=\log|\lambda^2-x^2|$，支撑在 $\tfrac12\lambda<|x|<\tfrac32\lambda$ 内，在 $\pm\lambda$ 之外光滑。$\alpha\in\mathrm{Dom}(W_{\max}^+)$：在 $\pm\lambda$ 附近 $p\alpha'=(x^2-\lambda^2)\cdot\frac{-2x}{\lambda^2-x^2}=2x$，$\partial_x(p\alpha')=2$，$q\alpha\in L^2_{\rm loc}$，故 $W_\lambda\alpha\in L^2$。对 $\eta\in\{\beta,\widehat\beta\}$（均实值），在三个开区间 $(-\infty,-\lambda)$、$(-\lambda,\lambda)$、$(\lambda,\infty)$ 上 $\alpha,\eta$ 都 $C^2$，对 (19) 取 $a,b$ 趋于端点（被积函数在 $\mathbb R$ 上绝对可积，因 $W_\lambda\alpha,\eta,\alpha,W_\lambda\eta\in L^2$）并相加，得 CM22-(10)：
$$
i\,\Omega(\alpha,\eta)=[\alpha,\eta]\big|_{-\infty}^{-\lambda}+[\alpha,\eta]\big|_{-\lambda}^{\lambda}+[\alpha,\eta]\big|_{\lambda}^{\infty},
\tag{20}
$$
其中 $[\cdot]|_a^b=\lim_{x\uparrow b}-\lim_{x\downarrow a}$，各侧极限下面逐个算出。
($\eta=\beta$) 在开区间上 $\beta'=0$，$[\alpha,\beta]=p\beta\alpha'=2x\beta(x)$：$|x|<\lambda$ 时为 $2x$，$|x|>\lambda$ 时为 $0$。侧极限：$x\uparrow\lambda$ 为 $2\lambda$，$x\downarrow-\lambda$ 为 $-2\lambda$，$x\downarrow\lambda$、$x\uparrow-\lambda$ 与 $\pm\infty$ 为 $0$（$\alpha$ 紧支撑）。故 $i\Omega(\alpha,\beta)=0+(2\lambda+2\lambda)+0=4\lambda\ne0$。
($\eta=\widehat\beta$) $[\alpha,\widehat\beta]=-p\alpha\widehat\beta'+\widehat\beta\,p\alpha'$；在 $\pm\lambda$ 附近 $p\alpha=(x^2-\lambda^2)\log|\lambda^2-x^2|\to0$，$p\alpha'=2x$，故 $x\to\lambda^\pm$ 的两侧极限都等于 $2\lambda\widehat\beta(\lambda)$，$x\to-\lambda^\pm$ 的两侧极限都等于 $-2\lambda\widehat\beta(-\lambda)$；$\pm\infty$ 处为 $0$。代入 (20)：$i\Omega(\alpha,\widehat\beta)=\bigl(-2\lambda\widehat\beta(-\lambda)-0\bigr)+\bigl(2\lambda\widehat\beta(\lambda)+2\lambda\widehat\beta(-\lambda)\bigr)+\bigl(0-2\lambda\widehat\beta(\lambda)\bigr)=0$。
设 $u\beta+v\widehat\beta\in\mathrm{Dom}(W_{\min}^+)$。则 $0=\Omega(\alpha,u\beta+v\widehat\beta)=\bar u\,\Omega(\alpha,\beta)+\bar v\,\Omega(\alpha,\widehat\beta)=\bar u\cdot4\lambda/i$，故 $u=0$；于是 $v\widehat\beta\in\mathrm{Dom}(W_{\min})$，由 $\mathrm{Dom}(W_{\min})$ 的 $\mathcal F$-不变性及 $\mathcal F\widehat\beta=\mathcal F^2\beta=R\beta=\beta$ 得 $v\beta\in\mathrm{Dom}(W_{\min})$，再由 $\Omega(\alpha,\beta)\ne0$ 得 $v=0$。

第 3 步（定义域）。$W_{sa}^+$ 是闭对称算子 $W_{\min}^+$ 的自伴延拓，后者亏指数 $(2,2)$（定理 B(iii)），故 $\dim\mathrm{Dom}(W_{sa}^+)/\mathrm{Dom}(W_{\min}^+)=2$。第 1、2 步给出余维为 $2$ 的子空间 $\mathrm{Dom}(W_{\min}^+)\dotplus\mathrm{span}\{\beta,\widehat\beta\}\subset\mathrm{Dom}(W_{sa}^+)$，故二者相等。

第 4 步（拉回）。$T_{sa}:=V^*W_{sa}^+V$ 自伴；由定理 B(i) 与第 0 步，$T_0\subset T_{sa}\subset T_{\max}$，$T_{sa}c=T_{\max}c=Wc$。$\mathrm{Dom}(T_{sa})=V^*\mathrm{Dom}(W_{sa}^+)=\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{V^*\beta,V^*\widehat\beta\}$，而 $V^*\widehat\beta=V^*\mathcal FVV^*\beta=\Gamma b$（定理 A(i)）。坐标：$b_m=\langle\beta,Ve_m\rangle=\int_{-\lambda}^{\lambda}\overline{i^mh_{2m}}\,dx=(-i)^m\kappa_m$，即 (8)；$(\Gamma b)_m=(-1)^mb_m$，故 $\mathrm{span}\{b,\Gamma b\}=\mathrm{span}\{b^{(0)},b^{(1)}\}$（$b=b^{(0)}+b^{(1)}$，$\Gamma b=b^{(0)}-b^{(1)}$）。$W_{sa}$ 与 $\mathcal F$ 交换且 $L^2_+$ 为 $\mathcal F$-不变，故 $W_{sa}^+$ 与 $\mathcal F|_{L^2_+}$ 交换，$T_{sa}$ 与 $\Gamma=V^*\mathcal FV$ 交换；$\Gamma$ 约化 $T_{sa}$，$T_{sa}=T_{sa}^{(0)}\oplus T_{sa}^{(1)}$，而 $\mathrm{Dom}(T_{sa})\cap\ell^2_r=\mathrm{Dom}(T_0^{(r)})\dotplus\mathbb Cb^{(r)}$，得 (9)。$b^{(r)}\notin\mathrm{Dom}(T_0^{(r)})$：若 $b^{(0)}\in\mathrm{Dom}(T_0^{(0)})$，则 $\tfrac12(b+\Gamma b)\in\mathrm{Dom}(T_0)$，即 $\tfrac12(\beta+\widehat\beta)\in\mathrm{Dom}(W_{\min}^+)$，与第 2 步矛盾；$b^{(1)}$ 同理。每个 $T_{sa}^{(r)}$ 是自伴的且延拓亏指数 $(1,1)$ 的 $T_0^{(r)}$，由 von Neumann 理论对应唯一的 $\theta_r\in U(1)$（相对于 $\ker(T^{(r)}_{\max}\mp i)$ 中固定归一化的单位向量）。严格包含：$T_0$ 不自伴（亏指数非零）故 $T_0\ne T_{sa}$；$T_{sa}$ 自伴而 $T_{\max}$ 不对称（$T_{\max}^*=T_0\ne T_{\max}$）故 $T_{sa}\ne T_{\max}$。核：$T_{sa}|_{c_{00}}$ 的闭包是 $T_0\ne T_{sa}$，故 $c_{00}$ 不是核，$\mathrm{Dom}(T_0)$ 的子空间也都不是；$c_{00}+\mathrm{span}\{b^{(0)},b^{(1)}\}$ 上 $T_{sa}$ 的图闭包包含 $\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b^{(0)},b^{(1)}\}=\mathrm{Dom}(T_{sa})$，是核；经 $V$ 转到 $W_{sa}^+$ 即得关于 $D_0$ 的两句。$\square$

### 4.6 推论 D 的证明

在链坐标下 $(Tc)_j=E_{j-1}c_{j-1}+D_jc_j+E_jc_{j+1}$（$E_{-1}:=0$），$D_j$ 实，$E_j$ 实非零。直接计算
$$
\sum_{j=0}^{n}\bigl[(Tc)_j\overline{d_j}-c_j\overline{(Td)_j}\bigr]
=\sum_{j=0}^{n}\bigl[E_j(c_{j+1}\overline{d_j}-c_j\overline{d_{j+1}})-E_{j-1}(c_j\overline{d_{j-1}}-c_{j-1}\overline{d_j})\bigr]
=\mathcal W_n(c,d),
\tag{21}
$$
对角项相消，其余项套叠。对 $c,d\in\mathrm{Dom}(T^{(r)}_{\max})$ 左端收敛到 $\langle T_{\max}c,d\rangle-\langle c,T_{\max}d\rangle$，故 $\lim_n\mathcal W_n(c,d)$ 存在并等于它。$T_{sa}^{(r)}$ 自伴，$T_{sa}^{(r)}\subset(T_{sa}^{(r)})^*\subset(T_0^{(r)})^*=T_{\max}^{(r)}$，于是
$$
\mathrm{Dom}(T_{sa}^{(r)})=\mathrm{Dom}\bigl((T_{sa}^{(r)})^*\bigr)=\bigl\{c\in\mathrm{Dom}(T^{(r)}_{\max}):\ \langle T_{\max}c,d\rangle=\langle c,T_{\max}d\rangle\ \ \forall d\in\mathrm{Dom}(T^{(r)}_{sa})\bigr\}.
$$
对 $d\in\mathrm{Dom}(T_0^{(r)})=\mathrm{Dom}((T^{(r)}_{\max})^*)$ 该等式自动成立；由 (9) 与对 $d$ 的共轭线性，条件归结为 $d=b^{(r)}$，即 $\lim_n\mathcal W_n(c,b^{(r)})=0$，得 (10)。最后一句是 (10) 与第 0 步 $\mathrm{Dom}(W_{sa}^+)=\{\xi\in\mathrm{Dom}(W_{\max}^+):\text{CM22-(17),(18)}\}$ 经 $V$ 的直接转写。$\square$

### 4.7 命题 F 的证明

$\int_0^\lambda2^{1/4}e^{-\pi x^2}dx=2^{1/4}\operatorname{erf}(\sqrt\pi\lambda)/2$ 给 $I_0$。在 (14) 中取 $n+1=2m$ 并在 $[0,\lambda]$ 上积分：$\int_0^\lambda h_{2m}=\sqrt{\tfrac{2m-1}{2m}}\int_0^\lambda h_{2m-2}-\sqrt{\tfrac2{2m}}\,\frac{h_{2m-1}(\lambda)-h_{2m-1}(0)}{\sqrt{2\pi}}$，而 $h_{2m-1}(0)=0$（奇函数），即 (11)；$h_{2m}$ 偶给 $\kappa_m=2I_m$。$\square$

## 5. 核验与证据

脚本 `route-c/evidence/route-c-o1-dictionary-check.py`，输出 `route-c/evidence/route-c-o1-dictionary-check.out.txt`（mpmath，40 位十进制；全部为数值证据，不承重）。复跑：`python3 -I route-c-o1-dictionary-check.py > route-c-o1-dictionary-check.out.txt`。

| 项 | 核什么 | 结果 |
|---|---|---|
| (A) | $\{h_n\}$ 的规范正交性（Gauss 矩精确求和）、CCM24 (hermfunctions) 的显式式、值递推与多项式表示一致 | 最大残差 $\le6.7\times10^{-39}$ |
| (B) | $\langle h_{2m'},W_\lambda h_{2m}\rangle$（对显式多项式乘 Gauss 因子作精确微分与矩求和）与 (5) 经相位 $i^m$ 后逐元比对，$m,m'\le12$，$\lambda\in\{1,\sqrt2,2.5\}$；对角闭式 | 最大残差 $\le2.1\times10^{-28}$ |
| (C) | (13)：$(x\partial_x+\tfrac12)h_{2m}$ 的展开系数 | 最大残差 $3.2\times10^{-32}$ |
| (D) | $\mathcal P_m^{\rm CCM24}(x)-i^mp_m(x)$（$m\le8$）、首项系数 (16)、$p_m$ 关于 $dm$ 的正交归一（求积）、$\int w\,dt=2^{3/2}\pi$、Stieltjes 求积复算 $a_m$ | 残差 $\le1.4\times10^{-38}$，$a_m$ 精确相符 |
| (E) | $\mathcal Fh_n=(-i)^nh_n$（求积） | 残差 $4.6\times10^{-41}$ |
| (F) | $\kappa_m$ 的递推 (11) 对求积；恒等式 $(Wb)_m=(-i)^m(2\pi\lambda)^2\int_{-\lambda}^{\lambda}x^2h_{2m}$（即 $W_{\max}\beta=q\beta$ 经 $V^*$）；$\sum_{m<M}|(Wb)_m|^2$ 在 $M=50,100,200,400$（$m=0,\dots,M-1$）收敛（$\lambda=1$：$594.50\to613.53$），而去掉相位 $i^m$ 的 $b'=(\kappa_m)$ 的同一和发散（$1.1\times10^5\to3.5\times10^8$）；$\widehat\beta$ 对 CM22-(18) 的表达式恒为零；$M=400$ 的部分和为 $m=0,\dots,399$ 之和 $613.53$ | 恒等式残差 $\le2.2\times10^{-36}$；相位对比如述 |
| (G) | (7) 对 CCM24 (explicitjac1)(explicitjac2)（Hermite 基的正号约定） | 残差 $5.9\times10^{-39}$ |

(F) 的相位对比直接检验定理 A 的相位选择：$b=V^*\beta\in\mathrm{Dom}(T_{\max})$ 是定理（CM22-L1.3 经字典），而不带相位的 $b'$ 的形式像不在 $\ell^2$。

## 6. 障碍与替代路线

本次记录没有未解障碍。按 route-c-alternatives.md §7 比较了三种机制不同的适用路线，前两种被采用、第三种作为推论得到：

| 机制 | 准确输入 | 域条件与参数依赖 | 损失 | 未证断点 |
|---|---|---|---|---|
| M1 显式酉字典＋公共核（定理 A、B） | (6)、(13)、(2)、CLASSIC-HermiteOscillator；S-HERMITE-DEFICIENCY (b) 只用于亏指数 | $c_{00}\leftrightarrow D_0$；一切 $\lambda>0$ | 只到极小闭包 $T_0=V^*W_{\min}^+V$，不到任何自伴延拓 | 无 |
| M2 边界型／延拓参数经 CM22 的 Lagrange 子空间（定理 C、推论 D） | CM22-(6)–(10)、CM22-(17)(18)、Lemma 1.3、Thm 1.6(i)(iii)、$\dim E^+=4$ | $\mathrm{Dom}(W_{sa}^+)=\mathrm{Dom}(W_{\min}^+)\dotplus\mathrm{span}\{\beta,\widehat\beta\}$；Wronskian 条件 (10) | von Neumann 参数 $\theta_r$ 与亏向量 $(P^{(r)}_j(\pm i))_j$ 未算出（识别不需要）；CM22-(12)–(14) 的显式边界泛函未用，只用 $\Omega$ 的配对值 | 无（$\theta_r$ 的值与 $\kappa_m$ 的渐近是可选后续） |
| M3 图范数核逼近（定理 C 的推论） | 定理 C | $c_{00}+\mathrm{span}\{b^{(0)},b^{(1)}\}$ 是 $T_{sa}$ 的核；$D_0+\mathrm{span}\{\beta,\widehat\beta\}$ 是 $W_{sa}^+$ 的核 | 不给 $\mathrm{Dom}(T_0)$ 的逐项渐近刻画 | 无 |
| M4 经亏向量的 von Neumann 参数化（未用） | 两条链的正交多项式 $P^{(r)}_j(\pm i)$（CLASSIC-JacobiDeficiency 判据） | 需要 $V\sum_jP_j(\pm i)e_{2j+r}$ 在 $\pm\lambda$、$\infty$ 处的边界行为 | 需逐点渐近，不是本次记录所需 | 若要 $\theta_r$ 的值须另证 |
| M5 Weyl 圆／ODE 的 Liouville 形式（S-CONST-WSA 的路线 (i)，未用） | CM22 半直线算子与 CM22-(17)(18) | 在 ODE 侧工作，再经字典转回 | 绕开序列模型，对 O1 不必要 | — |

区分：定理 B 是「公共稠密域的闭包」的识别；定理 C 是「指定延拓」的识别；二者不同（$T_0\ne T_{sa}$），这正是 UNVER-C-PROLATE-REALIZATION (ii) 要分清的两件事。没有改对象：$\beta,\widehat\beta$ 是 CM22 自己的基向量，$b$ 由原酉字典拉回，不是新的截断或新的边界。

## 7. 独立复核及处置

完整独立对抗复核：PASS（BLOCKER 0／MAJOR 0／MINOR 8），原报告 `route-c/reviews/route-c-o1-dictionary-adversarial-review.md`（sha256 7e365418b82a8c20cca756ee74c7aef070478519968ab8947b43e58683919847，按字节保存）；复核认可定理 A–D 完整覆盖子问题 (ii)。MINOR N-01～N-08 的逐项处置见 `route-c/reviews/route-c-o1-dictionary-review-disposition.md`：处置只改 §4.2 注的公式印残（N-01）、CM22 式号的前缀（N-02）、引用定位（N-03）、§4.5 第 1 步末的一段可选加固（N-04）、§4.4(e) 的一句说明（N-05）、证据脚本的求和范围标注（N-06）与 $\theta_r$ 的归一化说明（N-08），不改任何论证结构或结论；N-07 是入库准备事项，记入处置文件。冻结的完整审稿原件在 `route-c/evidence/route-c-o1-dictionary-audited-draft.md`（sha256 d7c82febc023c7d21ea559d4e4cb31ea5a57a1821935ab55cd45eb8ed3274d1e）。最终独立增量复核（第 2 位代理，专属只读快照）：PASS; BLOCKER 0 / MAJOR 0 / MINOR 5 + 2 info (M-01 citation 267-275, M-02 residual CM22 式 (1), M-03 post-disposition hashes to be recorded in final validation, M-04 trailing newline of progress JSON, M-05 parentheticals in the N-04 paragraph; I-01 pending statuses backfilled, I-02 partially_resolved defined); all disposed textually, no mathematical change；原报告 `route-c/reviews/route-c-o1-dictionary-incremental-review.md`（sha256 869c4d6f3a5de577f50a385071595774982a5af2ccbdf370a365e903d50978b0，按字节保存）。

## 8. 原目标覆盖与下一项研究

| UNVER-C-PROLATE-REALIZATION 的子问题 | 本次记录覆盖 |
|---|---|
| (ii) $\mathcal P=\varnothing$、$\sigma=\tfrac12$：公共核上与 CM22-T1.6 的 $W_{sa}$ 经 CCM24 酉变换对应 | 定理 A（公共核 $c_{00}\leftrightarrow D_0$ 上形式作用相等，酉变换 $V$ 与 CCM24 的 $\mathcal V$ 的关系在命题 E）、定理 B（公共核的闭包是 $W_{\min}^+$，亏指数按子扇区 $(1,1)+(1,1)$）、定理 C 与推论 D（$W_{sa}^+$ 的定义域与边界条件的序列形式，$T_{sa}=T_{\max}|_{\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b^{(0)},b^{(1)}\}}$） |
| (i) 一般有限 $\mathcal P$、$\sigma>0$ 的极小算子亏指数 | 未触及（O2、O3） |
| (iii) 选定自伴实现下截断 $E_NWE_N$ 的强预解收敛与余项 | 未触及（O4）；本次记录给出 O4 的精确对象：$T_{sa}$ 的定义域 (9) 与条件 (10) |

可复用：$V$、(5)(7)、$b$ 的显式递推 (11)、Wronskian 判据 (10)。O1 剩余的可选项：$\kappa_m$ 的渐近（数值上 $|(Wb)_m|m^{3/4}$ 有界，见 §5 (F)，未证）与 $\theta_r$ 的值；二者不是 (ii) 的验收条件。

下一项研究建议 O2（实际 $\mathcal P=\{2\}$、$\sigma=\tfrac12$ 的极小算子亏指数）；历史任务已导出本地；数学问题及当时处置见处置文件 §5。
