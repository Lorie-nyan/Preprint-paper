# O2：调制 prolate 链的二阶平均与极限圆判定；实际 P={2}、σ=1/2 的条件式归约

状态：完整独立对抗复核 PASS（BLOCKER 0／MAJOR 0／MINOR 14，均已处置，见 §11）；最终独立增量复核 PASS。

本地子命题 O2-MODULATED-CHAIN-AVERAGING。正式基线 audit_twenty_seven。本文件只处理原 UNVER-C-PROLATE-REALIZATION 子问题 (i) 中的 O2 部分：实际 $\mathcal P=\{2\}$、$\sigma=\tfrac12$ 的原有限支撑序列算子 $W=-J^2+\rho^2N+cI$ 的极小算子沿两条 Fourier 子扇区链的亏指数。不处理一般有限 $\mathcal P$、$\sigma>0$（O3），不处理原截断 $E_NWE_N$ 的强预解行为（O4），不执行 Z1。复用正式 THM：A-CHAIN-IS-CCM24-27、C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT、C-PRIME2-RESPONSE-DECAY、C-ARCH-JACOBI、S-HERMITE-DEFICIENCY、CM22-L1.1 与经典清单条目 CLASSIC-JacobiDeficiency，不重证它们；T1–T11、V1–V3、J1–J3 与 O1 已审成果不重证。本次记录不运行 session_open.py、不分配 rev、不改正式语料、不提交、不推送、不创建 PR；只写仓库根目录 Library。

## 0. 结论一览（准确量词）

1. **Γ 约化在 P={2} 下成立（核对，已被覆盖）。** 引理 3.1：权 $w_{\{2\},1/2}$ 为偶函数，$J$ 的对角元为零，$\Gamma=(-1)^N$ 与 $W|_{c_{00}}$ 交换；闭包 $T_0=T^{0}\oplus T^{1}$，两条链都是正非对角元的 Jacobi 矩阵，每条亏指数为 $(0,0)$ 或 $(1,1)$，$T_0$ 的亏指数为两者之和。这是 A-CHAIN-IS-CCM24-27 的「每链至多 1」与 CLASSIC-JacobiDeficiency 的直接组合，本文件只补写证明细节，不作为新成果。
2. **定理 A（抽象二阶平均，本地新证）。** 一类 $2\times2$ 一阶递推 $W_{j+1}=M_jW_j$，其系数含 $O(1)$ 的快振荡幂零项、$O(j^{-1/2})$ 的振荡生成元、$O(j^{-1})$ 的三角符号项、$O(j^{-1})$ 的无结构小项与可和项；在非共振条件下，经精确剪切与两次显式平均变换，一切解满足 $|W_n|\le K n^{-\beta+c_Au+\tau}$。证明自足，只用初等差分演算与 Gronwall 型乘积估计，不引外部渐近定理。
3. **定理 B（调制 prolate 链的极限圆判定，本地新证）。** 设 $a_m>0$，且对大 $m$ 有 $a_m=\alpha_m+C\sqrt m\cos(\Omega m+\varphi)+e_m+t_m$，其中 $\alpha_m=\sqrt{(m+1)(m+\frac12)}$、$4\Omega\notin2\pi\mathbb Z$、$e$ 为有限频率三角符号列加上确界不超过 $\eta$ 的无结构列、$\sum m^{-1/2}|t_m|<\infty$。则对一切 $\lambda>0$、一切 $z\in\mathbb C$ 与两条链，每个解满足 $|u_j|\le K_\tau j^{-3/4+c_*\eta+\tau}$，$c_*=8\bigl(1+|C|/(\lambda\sqrt{2\pi})\bigr)^3$。$\eta=0$ 时 $|u_j|\le Kj^{-3/4}$。当 $c_*\eta<\frac14$ 时两条链都是极限圆，$T_0$ 的亏指数为 $(2,2)=(1,1)+(1,1)$。机制：一阶平均给出均值移位 $-4C^2\sin^2(\Omega/2)/\kappa$，二阶（Kapitza）平均给出 $+4C^2\sin^2(\Omega/2)/\kappa$，二者**精确抵消**，有效刚度恒为 1，与 $C$、$\lambda$ 无关。
4. **命题 7.2（共振边界，本地新证）。** 交错调制 $a_m=\alpha_m\exp(C(-1)^m m^{-1/2})$（$\Omega=\pi$，非共振条件失效）满足 $a_m/\alpha_m-1=O(m^{-1/2})$ 与 $\sum\log(a_m/\alpha_m)$ 收敛，且链势为 $Q_j=(\kappa-8C^2)j+O(\sqrt j)$：$C^2>2\pi\lambda^2$ 时两条链都是极限点（亏指数 $(0,0)$），$C^2<2\pi\lambda^2$ 时都是极限圆。故定理 B 的非共振条件不可整体删去。
5. **推论 8.1（代理链，本地新证）。** A-DEFICIENCY-NOT-PREASYMPTOTIC 所用的单频代理链 $a_m=\alpha_m+C\sqrt m\cos(\Omega_2m)$（$|C|<\sqrt2$）对一切 $\lambda>0$ 的两条链都是极限圆。该记录对代理链的数值保护结论在代理链上升为定理；对真链不作结论。
6. **推论 8.2（实际 P={2} 的条件式，THM-COND）。** 若实际 $a_m=a_m(\{2\},\tfrac12)$ 满足结构化共振输入 (S)（§8.2，定理 B 的假设，可含无穷多弱谱线的一致逼近形式），则对一切 $\lambda>0$，原有限支撑极小算子 $T_0$ 的亏指数为 $(2,2)$，每条 Fourier 子扇区链为 $(1,1)$。(S) 未证；它强于 A-JACOBI-RESONANCE（CONJ）concl 的「$+O(1)$」形式（后者不足以代入定理 B），但与该记录 note (d) 登记的 `NUM` 余项形状补上常数项与 $\Omega_2$ 处的 $O(1)$ 谱线后相容，见 §8.2。
7. **推论 8.3（路线 O-C 的阻断，本地新证）。** 只用不含显式速率与常数的定性渐近信息 (I)，即「$a_m/\alpha_m=1+O(m^{-1/2})$、$\sum\log(a_m/\alpha_m)$ 收敛（等价于 $d_n\to d_\infty\in(0,\infty)$）、σ 响应趋零、偶性与正性」，不能判定链的亏指数：对每个 $\lambda>0$，满足全部这些信息的正序列中既有两链都极限圆者，也有两链都极限点者。J1–J3 的正式结论（按索引所载）在 $\sigma=\frac12$ 处给出的定性渐近信息不超出 (I)；其中的正下界与导数界可通过修改有限多项满足而不改变亏指数，显式速率阶梯不在 (I) 中（§8.3）。因此只用这些定性结论、不增加显式速率与振荡结构的比较路线不能承担 O2。

**文献定位。** 「本地新证」指本文件给出的完整证明，不主张文献优先权（与 04-ROUTE-C 的口径一致，对外写「据我们所知」）。定理 A 属于离散 Harris–Lutz／Benzaid–Lutz 型渐近积分与平均化方法；Jacobi 矩阵双根（Jordan 盒）情形的广义本征向量渐近另有文献。复核人提示的文献线索未经直读，本文件不引用它们，证明也不依赖它们。

**未证断点。** 输入 (S) 本身。O2 保持 `partially_proved`；正式 audit_twenty_seven 中 UNVER-C-PROLATE-REALIZATION 仍为 `OPEN`。

## 1. 目标、对象与范围

### 1.1 原对象

按 04-ROUTE-C.md §C.1–§C.2，$\mathcal L_{\{2\}}(s)=\pi^{-s/2}\Gamma(s/2)(1-2^{-s})^{-1}$，权
$$
w(t):=w_{\{2\},1/2}(t)=|\mathcal L_{\{2\}}(\tfrac12+it)|^2
=\frac{\pi^{-1/2}\,|\Gamma(\frac14+\frac{it}2)|^2}{1-2q\cos(\omega t)+q^2},\qquad q=2^{-1/2},\ \omega=\log2 .
\tag{1}
$$
$w$ 为正的偶函数；分母介于 $(1-q)^2$ 与 $(1+q)^2$ 之间，分子按 $|t|^{-1/2}e^{-\pi|t|/2}$ 衰减（Stirling），故各阶矩有限。$p_n$ 为 $w(t)\,dt$ 的实正交归一多项式（首项系数为正），$J$ 为乘法算子 $t$ 在基 $\{p_n\}$ 下的 Jacobi 矩阵：$J_{n,n+1}=J_{n+1,n}=a_n:=a_n(\{2\},\tfrac12)>0$，对角元 $b_n=0$（偶权）。阿基米德参照 $a_n(\varnothing,\frac12)=\alpha_n:=\sqrt{(n+1)(n+\frac12)}$（C-ARCH-JACOBI）。$Ne_n=ne_n$。参数保持阿基米德规范（§C.2）：
$$
\rho^2:=8\pi\lambda^2,\qquad c:=2\pi\lambda^2-\tfrac14,\qquad \kappa:=2\rho^2=16\pi\lambda^2,\qquad \lambda>0 .
\tag{2}
$$
$W:=-J^2+\rho^2N+cI$ 作用在 $c_{00}$ 上，非零矩阵元为
$$
W_{m,m}=\rho^2m+c-a_m^2-a_{m-1}^2,\qquad W_{m,m+2}=W_{m+2,m}=-a_ma_{m+1}\qquad(a_{-1}:=0).
\tag{3}
$$
$T_0$ 为 $W|_{c_{00}}$ 的闭包（原有限支撑序列上的极小算子），$T_{\max}$ 为形式矩阵作用在 $\{u\in\ell^2:Wu\in\ell^2\}$ 上。O2 的目标：$T_0$ 沿两条 Fourier 子扇区链的亏指数。

### 1.2 已覆盖与准确承载

- A-CHAIN-IS-CCM24-27（THM）：两条链的矩阵、每链亏指数至多 1；Kato 稳定性论证不可用（Jordan 盒临界情形，$O(n)$ 的系数扰动已不相对有界）；「半局部亏指数须从 $a_n$ 的渐近读出」。
- C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT、C-PRIME2-RESPONSE-DECAY（THM）在 $\sigma\in[\frac14,\frac34]$ 上给：$a_n(\{2\},\sigma)/a_n(\varnothing,\sigma)=\sqrt{d_n/d_{n+1}}$，$d_n=((I-K_n)^{-1})_{nn}$ 有效 $C^1$ 趋于 $d_\infty>0$（可计算单调阶梯 $b_n\to0$），原响应 $\rho_n\to0$。04-ROUTE-C.md §C.3 明写「主尺度和振荡展开不在该结论内」。本文件只在 §8.2 的相容性附注与 §8.3 使用这些结论在 $\sigma=\frac12$ 处推出的两条渐近信息（比值公式与 $\sum\log$ 收敛），并在 §8.3 证明这类定性信息不足以判定亏指数。
- A-JACOBI-RESONANCE（CONJ）：concl 为 $a_n-\alpha_n=\sqrt n\sum C_\gamma\cos(\Omega_\gamma n+\varphi_\gamma)+O(1)$，$\{2\}$ 时主频 $\Omega_2=4\arctan2-\pi$；$C_2\approx0.650$（只含 $\sqrt n$ 列的拟合设计）或 $\approx0.669$（每频三幂设计），哪一种估计振幅未定（note (c)；UNVER-C2-CONSTANT-SPLIT，OPEN）。note (d)（`NUM`）登记：concl 中的 $O(1)$ 含二次谐波 $B_p\cos(2\Omega_pn+\psi_p)$，$B_2=0.188$，其余为 $O(n^{-1/2})$；字面上未列常数项（与 §8.2 相容性附注的关系见该处）。UNVER-RESONANCE-LAST-STEP（OPEN）为 concl 单素数情形的剩余一步。A-FREQ-IS-GUDERMANN（THM）只关于驱动项 $\mathcal C^{(k)}_{nn}$。
- A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC（NUM）：真链在 $n\le10^3$、代理链到 $m=10^6$ 的数值极限圆迹象；A-SEMILOCAL-HAS-BANDS（NUM）是调制使链出现禁带的直接测量，其保护性检验在 A-DEFICIENCY-NOT-PREASYMPTOTIC。A-DEFICIENCY-NUM 的 concl 写明「NOT A PROOF: a proof needs the second-order (averaged) effect of the oscillatory perturbation on the Jordan-box discrete WKB asymptotics」。定理 A、B 正是这一二阶平均的严格版本，但只对满足结构假设的序列。
- UNVER-DISCRETE-WKB-ERROR（OPEN）：其所指的 Plancherel–Rotach 型带内渐近误差，本文件不处理；定理 A 只给链端的上界，不给振荡相位的渐近。

### 1.3 本文件证明什么、不证明什么

证明：引理 3.1（核对）；定理 A；定理 B；引理 7.1；命题 7.2；推论 8.1、8.3；推论 8.2 作为以 (S) 为显式输入的条件式。不证明：(S)；任何关于实际 $a_m(\{2\},\frac12)$ 的新渐近；$\sigma\ne\frac12$ 或 $\mathcal P\ne\{2\}$；自伴延拓的选择与原截断行为。数值（§9）只作对照，不承担任何结论。

### 1.4 输入表

「承重」指本文件某个严格结论的证明依赖它；其余只用于定位或数值对照。

| 记录 | 正式状态 | ref（原文位置） | 本文件所用部分 | 承重 |
|---|---|---|---|---|
| CLASSIC-JacobiDeficiency | 经典清单 | 91-SOURCES.md；Akhiezer 第 1、4 章；Schmüdgen 第 6 章 | 亏指数为 $(0,0)$ 或 $(1,1)$；$(1,1)$ 当且仅当 $\sum\lvert P_k(i)\rvert ^2<\infty$ | 是（引理 3.1(iv)、定理 B(ii)、引理 7.1、命题 7.2） |
| von Neumann 延拓理论 | 背景 | — | 亏指数相等时存在自伴延拓 | 是（只在引理 7.1） |
| C-ARCH-JACOBI | THM | [Gamma／Jacobi 输入](../inputs/classical-inputs.md) §2（`C-ARCH-JACOBI`） | $a_n(\varnothing,\frac12)^2=(n+1)(n+\frac12)$，即 $\alpha_n$ | 是（§8.2 相容性附注与 §8.3 把 C-PRIME2 的比值读成 $a_n/\alpha_n$） |
| C-PRIME2-GRAM-RESPONSE | THM | [Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `prop:gramidentity`、`eq:gramidentity` | 比值公式 $a_n(\{2\})/a_n(\varnothing)=\sqrt{d_n/d_{n+1}}$ | 只承重 §8.2 的相容性附注 |
| C-PRIME2-INVERSE-GRAM-LIMIT | THM | [Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `thm:arcsine`（§12 完整证明） | $d_n\to d_\infty>0$ | 只承重 §8.2 的相容性附注 |
| C-PRIME2-RESPONSE-DECAY | THM | [Euler–Gamma 论文](../../../euler-gamma/papers/euler-gamma.tex) `thm:response`（§12 完整证明） | 原响应趋零（作为 (I) 的定性信息） | 否（§8.3 只说明其信息不超出 (I)） |
| A-CHAIN-IS-CCM24-27 | THM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Lemma 1、1.3、2、5.1 | 链公式、每链至多 1、Kato 不可用、$\Gamma=F_{\mathsf V}$ | 否（引理 3.1 另有自含证明） |
| S-HERMITE-DEFICIENCY、CM22-L1.1 | THM | shared/legacy/attempts/extension-flow.md Sec 3；CM22 Lemma 1.1 | 阿基米德链极限圆 | 否（定理 B 的 $C=0$ 情形独立给出） |
| A-JACOBI-RESONANCE | CONJ | route-a/legacy/attempts/semilocal/sonin-weak-form.md Thm 4.2；note (c)(d) 出自 route-a/legacy/attempts/semilocal/single-prime-resonance.md §7.1、§7.4 | 共振律 concl、两种 $C_2$ 拟合值、二次谐波 | 否（只界定 (S) 与已有猜想的关系） |
| UNVER-RESONANCE-LAST-STEP | OPEN | route-a/legacy/attempts/semilocal/single-prime-resonance.md §6、§7.2、§7.3 | 共振律剩余一步 (a)(b)(c) | 否 |
| UNVER-C2-CONSTANT-SPLIT | OPEN | route-a/legacy/attempts/semilocal/single-prime-resonance.md §7.4 | $C_2$ 的设计分歧 | 否（§8.2 数值附注） |
| A-FREQ-IS-GUDERMANN | THM | route-a/legacy/attempts/semilocal/single-prime-resonance.md Thm 5、Cor 5.1–5.2 | 只关于驱动项 $\mathcal C^{(k)}_{nn}$ | 否 |
| A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-SEMILOCAL-HAS-BANDS | NUM | route-a/legacy/attempts/semilocal/sonin-weak-form.md Prop 4.3；route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md Prop 8、Thm 9、Cor 9.1–9.2、Prop 10 | 数值迹象与代理链参数 | 否（推论 8.1 把代理链结论升为定理，不使用其数值） |
| UNVER-DISCRETE-WKB-ERROR | OPEN | route-a/legacy/attempts/semilocal/plancherel-rotach-bands.md H5、观察 6 | 本文件不处理 | 否 |
| UNVER-C-PROLATE-REALIZATION | OPEN | route-c/legacy/attempts/variation/weight-variation.md §7；04-ROUTE-C.md §C.2、§C.7 | 原目标；O2 为子问题 (i) 的一部分 | 目标，不是输入 |
| 04-ROUTE-C.md §C.1–§C.3 | 正文 | 第 18–26、113–125、163–167 行 | 权 (1)、参数 (2)、「主尺度和振荡展开不在该结论内」 | 是（对象定义） |

## 2. 路线比较

记号见 §5–§6：链的标度一阶系统 $\widetilde M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+\cdots$，$\varepsilon_j\asymp j^{-1/2}$，$\pi_j$ 是 $O(1)$ 的快振荡项（来自 $a_m-\alpha_m$ 的 $\sqrt m$ 调制，在链势 $Q_j$ 中贡献 $O(j^{3/2})$）。

| 路线 | 机制 | 准确输入 | 域条件 | 参数损失 | 未证断点／结论 |
|---|---|---|---|---|---|
| audit_one：O-B 直接 Levinson | 标度系统主部对角化、余项 $\ell^1$ | $a_m$ 的渐近；CLASSIC-JacobiDeficiency | 链闭包，$T^*=T_{\max}$ | — | **失效**：$\mathrm{Nil}(-\pi_j)$ 为 $O(1)$ 且不可和，不是 $I$ 的小扰动；没有可对角化的主部 |
| audit_two：O-B 一阶平均 | 去掉 $O(1)$ 振荡后只保留一阶均值 | 同上 | 同上 | — | **给出错误有效刚度** $1-4C^2\sin^2(\Omega/2)/\kappa$：$4C^2\sin^2(\Omega/2)>\kappa$ 时预言双曲（极限点）。§9 的数值反例（$\lambda=0.2$、$C=2,5$ 时一阶预言 $-1.9$、$-16.9$，实测有效刚度 $1.00$）排除此路线 |
| audit_three：O-B 精确剪切加二阶平均（**选择**） | 精确幂零剪切 $L_j$ 吸收 $O(1)$ 项；两次显式 Harris–Lutz 型变换；对椭圆主部对角化；行列式记账 | (S)：$a_m$ 的结构化渐近；CLASSIC-JacobiDeficiency；冯·诺伊曼延拓存在性（引理 7.1，背景） | 链闭包；$T^*=T_{\max}$（引理 3.1 证出） | 非共振 $4\Omega\notin2\pi\mathbb Z$；无结构余项的指数损失 $c_*\eta$；对 $\lambda>0$ 无损失 | 定理 A、B 严格成立；对实际链只得条件式，断点为 (S) |
| audit_four：O-C Kato 相对有界 | 与 $\mathcal P=\varnothing$ 链比较 | A-CHAIN-IS-CCM24-27 | — | — | **不可用**（该记录已证 Jordan 盒中 $O(n)$ 系数扰动不相对有界；此处扰动为 $O(n^{3/2})$） |
| audit_five：O-C 传递矩阵 $\ell^1$ 比较 | 两条链的标度传递矩阵之差可和 | — | — | — | **失效**：差为 $\mathrm{Nil}(-\pi_j)+O(j^{-1/2})$，不可和；化归 audit_three |
| audit_six：O-C 经 J1–J3 的逆 Gram／响应极限 | 用 $a_n/\alpha_n=\sqrt{d_n/d_{n+1}}$、$d_n\to d_\infty$、$\rho_n\to0$ 比较 | C-PRIME2-GRAM-RESPONSE、-INVERSE-GRAM-LIMIT、-RESPONSE-DECAY（准确范围见 §1.2） | — | — | **严格阻断**（推论 8.3，限于不含显式速率与常数的定性渐近信息）：这些信息与两链极限点、两链极限圆都相容 |
| audit_seven：权可比 | $w_{\{2\}}/w_\varnothing\in[(1+q)^{-2},(1-q)^{-2}]$ | — | — | — | 主计划明文禁止以权可比推亏指数不变；prolate 链不是权的 Jacobi 矩阵，Carleman 对 $J$ 成立也不决定 $W$。不采用 |
| audit_eight：O-D Weyl 圆／$m$ 函数 | Weyl 圆半径 $\asymp(\sum_{k\le n}\lvert P_k(z)\rvert ^2)^{-1}$ | 同 audit_three | — | — | 与 $\sum\lvert P_k(z)\rvert ^2$ 判据等价，需要同样的尾界；化归 audit_three |
| audit_nine：O-D 边界三元组 | 用已知微分实现的边界向量（O1 的 $b=V^*\mathbf 1_I$） | O1 字典 | — | — | 只在 $\mathcal P=\varnothing$ 可用；$\mathcal P=\{2\}$ 时 $N$ 是非经典权的次数算子，没有已知的微分实现（本文件不证明其不存在）；CCM24 半局部 prolate 即由这两条链定义（A-CHAIN-IS-CCM24-27），用它取边界数据是循环的 |
| audit_ten：有限截断／数值 $\sum\lvert P\rvert ^2$ | 数值 | A-DEFICIENCY-NUM | — | — | 只有 `NUM`，不能代替结论 |

选择 audit_three 的依据：A-DEFICIENCY-NUM 的 concl 指出缺的正是二阶平均效应；audit_two 的失败（数值上一阶预言与实测相反）说明二阶项不可省；audit_four–audit_seven 被已核记录或本文件推论 8.3 阻断；audit_eight–audit_nine 化归或循环。audit_three 可以在不依赖实际链的任何亏指数信息的前提下证明一个关于一类序列的无条件定理，再把实际链归约到一个内容明确的输入。推进该输入 (S) 的路线在 A 路线的 Gram／Bargmann 结构（A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY、UNVER-RESONANCE-LAST-STEP）与 J2 的逆 Gram 表示，见 §10。

**Q 检验。** 对照组（Q-CONTROL）：§9 用阿基米德链 $C=0$ 作阳性对照，一阶平均预言作阴性对照，交错调制作共振对照。独立性（Q-INDEP）：定理 A、B 的证明不使用实际链 $a_m(\{2\},\frac12)$ 的任何性质，也不使用 A-DEFICIENCY-NUM。循环性（Q-CIRCULAR）：推论 8.2 的输入 (S) 只涉及 $a_m$ 的渐近，不含任何亏指数或自伴实现的信息。等变性（Q-EQUIVARIANT）：$\Gamma$ 约化在 §3 核对；两条链 $r=0,1$ 以同一论证处理，定理的常数不依赖 $r$。

## 3. Γ 约化与分链（P={2} 核对）

**引理 3.1。** 设 $(a_m)_{m\ge0}$ 为正数列，$J$ 为对角元为零、非对角元为 $a_m$ 的 Jacobi 矩阵，$W$ 按 (3) 定义在 $c_{00}$ 上。则：

(i) $W$ 把 $c_{00}$ 映入 $c_{00}$，实且对称，故可闭；$T_0^*=T_{\max}$。

(ii) $\Gamma=(-1)^N$ 在 $c_{00}$ 上与 $W$ 交换。记 $\ell^2_r=\overline{\mathrm{span}}\{e_{2j+r}:j\ge0\}$（$r=0,1$），则 $T_0=T^0\oplus T^1$，$T^r$ 为 $W|_{c_{00}\cap\ell^2_r}$ 的闭包，$\mathrm{def}(T_0)=\mathrm{def}(T^0)+\mathrm{def}(T^1)$。

(iii) 酉映射 $U_r:\ell^2_r\to\ell^2(\mathbb N_0)$，$e_{2j+r}\mapsto(-1)^jf_j$，把 $T^r$ 变为 Jacobi 矩阵 $\mathfrak J^{(r)}$ 在 $c_{00}$ 上的闭包，其中
$$
\mathfrak J^{(r)}_{j,j+1}=\mathfrak J^{(r)}_{j+1,j}=A_j:=a_{m_j}a_{m_j+1}>0,\qquad
\mathfrak J^{(r)}_{j,j}=B_j:=\rho^2m_j+c-a_{m_j}^2-a_{m_j-1}^2,\qquad m_j:=2j+r .
\tag{4}
$$

(iv) $\mathrm{def}(T^r)\in\{(0,0),(1,1)\}$，且为 $(1,1)$ 当且仅当 $\sum_j|P^{(r)}_j(i)|^2<\infty$，$P^{(r)}_j$ 为 $\mathfrak J^{(r)}$ 的正交多项式（CLASSIC-JacobiDeficiency）。

*证明。* (i) $W$ 为五对角实对称矩阵。设 $u\in\mathrm{Dom}(T_0^*)$，则对每个 $k$，$(T_0^*u)_k=\langle T_0^*u,e_k\rangle=\langle u,We_k\rangle=(Wu)_k$（$We_k$ 有限支撑、实），故 $T_0^*u=Wu\in\ell^2$；反之若 $u,Wu\in\ell^2$，则对 $v\in c_{00}$ 有 $\langle u,Wv\rangle=\langle Wu,v\rangle$（有限和交换），由闭包得 $u\in\mathrm{Dom}(T_0^*)$。(ii) 由 (3)，$W$ 的非零矩阵元只连接同奇偶的指标，故 $W\Gamma=\Gamma W$ 于 $c_{00}$，$c_{00}=(c_{00}\cap\ell^2_0)\oplus(c_{00}\cap\ell^2_1)$，闭包按正交和分解，亏子空间也按正交和分解。(iii) 在 $\ell^2_r$ 内，$W$ 的矩阵元 $\langle e_{m_j},We_{m_j}\rangle=B_j$、$\langle e_{m_{j+1}},We_{m_j}\rangle=-a_{m_j}a_{m_j+1}=-A_j$；与对角符号阵 $(-1)^j$ 共轭把非对角元变号，得 (4)。$A_j>0$ 因 $a_m>0$。(iv) 由 (iii) 与 CLASSIC-JacobiDeficiency。$\square$

对实际 $\mathcal P=\{2\}$、$\sigma=\frac12$：$w$ 为偶函数，故 $b_n=0$、$a_n>0$，引理 3.1 适用。这与 A-CHAIN-IS-CCM24-27 的链公式（$J^{\mathsf V,+}_{n,n}=-a_{2n}^2-a_{2n-1}^2+2n\lambda_a^2+c_\lambda$，$\lambda_a^2=8\pi\lambda^2$）逐项一致；该记录还把 $\Gamma$ 认同为半局部 Fourier 变换 $F_{\mathsf V}$（$F_{\mathsf V}e_k=(-1)^ke_k$），故两条链即两条 Fourier 子扇区链。本节不提供新内容，只确认 O1 中对 $\mathcal P=\varnothing$ 写出的分链论证在 $\mathcal P=\{2\}$ 下逐字成立：该论证只用了 $b_n=0$ 与 $a_n>0$。

**链方程。** 对 $z\in\mathbb C$，链 $r$ 的形式本征方程（$\mathfrak J^{(r)}$ 的第 $j\ge1$ 行）为
$$
A_{j-1}u_{j-1}+B_ju_j+A_ju_{j+1}=zu_j\qquad(j\ge1).
\tag{5}
$$
令 $Q_j:=B_j+A_j+A_{j-1}$（$j\ge1$）。由 (4)，
$$
Q_j=\rho^2m_j+c+\mathcal Q(a)_{m_j},\qquad \mathcal Q(a)_m:=a_m(a_{m+1}-a_m)-a_{m-1}(a_{m-1}-a_{m-2}),
\tag{6}
$$
且 (5) 等价于 $A_j(u_{j+1}-u_j)-A_{j-1}(u_j-u_{j-1})+(Q_j-z)u_j=0$。阿基米德情形 $\mathcal Q(\alpha)_m=1+O(m^{-1})$，$Q_j=\kappa j+O(1)$，$A_j\sim4j^2$：这是 Jordan 盒临界情形，$B_j$ 与 $-(A_j+A_{j-1})$ 的 $O(j^2)$ 部分相消，剩下 $O(j)$ 的「势」$Q_j$ 与 $O(j^2)$ 的「动能」竞争。

## 4. 符号类、三角类与差分演算

序列都定义在某个 $j\ge j_0$ 上（$j_0\ge2$ 可随时增大；有限个初项与尾部估计无关）。$\Delta f_j:=f_{j+1}-f_j$，$(Sf)_j:=f_{j+1}$，$\Delta^i$ 为迭代。矩阵范数 $\|\cdot\|$ 为 $\mathbb C^2$ 上的算子范数；$\|X\|\le\sum_{a,b}|X_{ab}|$。

**定义 4.1（符号类）。** 对 $\mu\in\mathbb R$、$k\in\mathbb N_0$，$\mathcal S^\mu_k$ 为满足「存在 $K$ 使 $|\Delta^if_j|\le Kj^{\mu-i}$（$0\le i\le k$，$j\ge j_0$）」的复序列全体；$\mathcal S^\mu_\infty:=\bigcap_k\mathcal S^\mu_k$。矩阵逐元素理解。

**定义 4.2（三角类）。** $\mathbb T:=\mathbb R/2\pi\mathbb Z$。频率集指有限集 $F\subset\mathbb T$，$F=-F$。$\mathcal T^\mu_k(F)$ 为带有**表示** $f_j=\sum_{\nu\in F}c^\nu_je^{i\nu j}$ 的实序列，其中 $c^\nu\in\mathcal S^\mu_k$，$c^{-\nu}=\overline{c^\nu}$（$\nu\in\{0,\pi\}$ 时 $c^\nu$ 为实）。每个元素总连同一个固定的表示使用；和、积、平移的表示取自然诱导的表示（同频系数相加）。**均值** $\langle f\rangle:=c^0$（$0\notin F$ 时为 $0$），是实的 $\mathcal S^\mu_k$ 序列；**振荡部** $f^{\rm osc}:=f-\langle f\rangle$。$\mathcal T^\mu_k:=\bigcup_F\mathcal T^\mu_k(F)$。以下所有均值都对文中显式构造的表示取，不依赖表示的唯一性。

**注 4.2′（均值在主阶上与表示无关；不承重）。** 设 $g^\nu\in\mathcal S^\mu_1$（$\nu\in F$），$\sum_\nu g^\nu_je^{i\nu j}\equiv0$。在窗口 $[j,j+L)$（$L\le j$）上平均：窗口内 $g^\nu_l=g^\nu_j+O(Lj^{\mu-1})$，$\nu\ne0$ 时 $|\frac1L\sum_le^{i\nu l}|\le\frac2{L|e^{i\nu}-1|}$，得 $|g^0_j|\le K(j^\mu/L+Lj^{\mu-1})$；取 $L\asymp\sqrt j$ 得 $g^0_j=O(j^{\mu-1/2})$。把同一实序列的两个表示相减（缺失频率的系数记为 0），可知两者的均值相差 $O(j^{\mu-1/2})$。特别地，定理 A 的 (A2) 中 $k_\infty$ 与 $\varrho$ 的表示无关。

**引理 4.3（演算）。**
(a) $\mathcal S^\mu_k\cdot\mathcal S^\eta_k\subset\mathcal S^{\mu+\eta}_k$；$S$ 保持 $\mathcal S^\mu_k$；$\mu\le\mu'$ 时 $\mathcal S^\mu_k\subset\mathcal S^{\mu'}_k$；$\Delta(\mathcal S^\mu_k)\subset\mathcal S^{\mu-1}_{k-1}$。
(b) 若 $g$ 在 $[x_1,\infty)$ 上光滑且对每个 $i$ 有 $g^{(i)}(x)=O(x^{s-i})$，则 $(g(j))_j\in\mathcal S^s_\infty$。特别地，$j^s$、$m^sh(1/m)$（$h$ 在 $0$ 附近解析）都是相应的光滑符号。
(c) 若 $f\in\mathcal S^{-\eta}_1$（$\eta>0$）且 $h$ 在 $x_0$ 的邻域内 $C^1$，则对大 $j$，$h(x_0+f_j)-h(x_0)\in\mathcal S^{-\eta}_1$。
(d) $\mathcal T^\mu_k(F)\cdot\mathcal T^\eta_k(G)\subset\mathcal T^{\mu+\eta}_k(F+G)$，$\langle fg\rangle=\sum_{\nu+\nu'=0}c^\nu d^{\nu'}$；$S$ 把 $\mathcal T^\mu_k(F)$ 映入自身（系数 $c^\nu_{j+1}e^{i\nu}$）；$|f_j|\le|F|Kj^\mu$。

*证明。* (a) Leibniz 型公式 $\Delta(fg)=(\Delta f)g+(Sf)(\Delta g)$ 迭代，$(j+1)^{s}\asymp j^s$。(b) 差分中值公式 $\Delta^ig(j)=g^{(i)}(\xi)$，$\xi\in(j,j+i)$。(c) $|h(x_0+f)-h(x_0)|\le\sup|h'||f|$，$|\Delta h(x_0+f)|\le\sup|h'||\Delta f|$。(d) 由 (a)。$\square$

**引理 4.4（同调方程）。** 设 $f\in\mathcal T^\mu_1(F)$，$d_F:=\min\{|e^{i\nu}-1|:\nu\in F\setminus\{0\}\}>0$。令
$$
\Big(\textstyle\int f^{\rm osc}\Big)_j:=\sum_{\nu\in F\setminus\{0\}}\frac{c^\nu_j\,e^{i\nu j}}{e^{i\nu}-1}.
\tag{7}
$$
则 $\int f^{\rm osc}\in\mathcal T^\mu_1(F)$ 为实序列，均值为 $0$，且 $\Delta\bigl(\int f^{\rm osc}\bigr)_j=f^{\rm osc}_j+r_j$，$r_j=\sum_{\nu\ne0}\frac{\Delta c^\nu_j\,e^{i\nu(j+1)}}{e^{i\nu}-1}$，$|r_j|\le|F|Kd_F^{-1}j^{\mu-1}$。

*证明。* $\Delta(c_je^{i\nu j})=c_je^{i\nu j}(e^{i\nu}-1)+\Delta c_j\,e^{i\nu(j+1)}$。$-\nu$ 处的系数为 $\overline{c^\nu}/(e^{-i\nu}-1)=\overline{c^\nu/(e^{i\nu}-1)}$，故实。$\square$

**引理 4.5（指标加倍）。** 固定 $r\in\{0,1\}$，$m_j=2j+r$。若 $f\in\mathcal S^\mu_k$（变量 $m$），则 $(f_{m_j})_j\in\mathcal S^\mu_k$（变量 $j$）；若 $f\in\mathcal T^\mu_k(F)$（变量 $m$），则 $(f_{m_j})_j\in\mathcal T^\mu_k(2F)$，频率 $2\nu$ 处的系数为 $c^\nu_{m_j}e^{i\nu r}$（同为 $2\nu$ 的频率合并）。特别地，变量 $m$ 中频率 $0$ 与 $\pi$ 的分量都落到变量 $j$ 的均值。

*证明。* $\Delta_j=S_m^2-I=(S_m+I)\Delta_m$，故 $\Delta_j^i=(S_m+I)^i\Delta_m^i$，各项在 $m\asymp2j$ 处取值。$\square$

## 5. 定理 A：抽象二阶平均

记 $\mathrm{Nil}(a):=\begin{pmatrix}0&0\\a&0\end{pmatrix}$，$N_k:=\begin{pmatrix}0&1\\-k&0\end{pmatrix}$，$\varepsilon_j:=c_\varepsilon j^{-1/2}$（$c_\varepsilon>0$ 常数）。注意 $\mathrm{Nil}(a)\mathrm{Nil}(b)=0$，$I+\mathrm{Nil}(a)$ 与 $\mathrm{Nil}(b)$ 交换，$\|I+\mathrm{Nil}(a)\|=\frac{|a|+\sqrt{a^2+4}}2\le1+|a|$。

**定理 A。** 设 $W_{j+1}=M_jW_j$（$j\ge j_0$，$W_j\in\mathbb C^2$），
$$
M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+U_j+R_j ,
\tag{8}
$$
并设：

(A1) $\pi_j=-B\cos(\theta j+\psi)$，$B,\theta,\psi\in\mathbb R$；或者 $B=0$，或者 $\theta\notin\pi\mathbb Z$。

(A2) $G_j=\begin{pmatrix}-\pi_j&1\\-(1+\varrho_j)&0\end{pmatrix}$，$\varrho\in\mathcal T^0_1$。令 $\varpi:=B/(2\sin(\theta/2))$（$B=0$ 时 $\varpi:=0$），$k_j:=1+\langle\varrho\rangle_j+\varpi^2/2$。存在常数 $k_\infty>0$ 使 $k_j-k_\infty\in\mathcal S^{-1/2}_1$。

(A3) $E_j$ 为实矩阵，元素属于 $\mathcal T^{-1}_1$。

(A4) $\|U_j\|\le u/j$（$j\ge j_0$），$u\ge0$ 常数；$U_j$ 无结构，可为复。

(A5) $\sum_j\|R_j\|<\infty$，$R_j$ 可为复。

(A6) 存在 $\beta\in\mathbb R$、$K_0$，使对一切 $j_0\le j'<n$，$\prod_{k=j'}^{n-1}|\det M_k|\le K_0(n/j')^{-2\beta}$。

令 $c_A:=\bigl(1+\max(\sqrt{k_\infty},1/\sqrt{k_\infty})\bigr)(1+|\varpi|)^2$。则对每个 $\tau>0$ 存在 $K_\tau$，使 (8) 的每个解满足
$$
|W_n|\le K_\tau\,|W_{j_0}|\,n^{-\beta+c_Au+\tau}\qquad(n>j_0);
\tag{9}
$$
$u=0$ 时可取 $\tau=0$：$|W_n|\le K|W_{j_0}|n^{-\beta}$。

*证明。* 记 $\theta$ 只在 $B\ne0$ 时出现；$B=0$ 时下文的 $\Pi\equiv0$、$L_j=I$，相关步骤平凡。

**第 0 步（精确原函数）。** 令 $\Pi_j:=\varpi\sin(\theta j+\psi-\theta/2)$。由和差化积，
$$
\Pi_{j+1}-\Pi_j=2\varpi\sin(\theta/2)\cos(\theta j+\psi)=B\cos(\theta j+\psi)=-\pi_j
\tag{10}
$$
**精确成立**，且 $|\Pi_j|\le|\varpi|$。$\Pi\in\mathcal T^0_\infty(\{\pm\theta\})$，$\langle\Pi\rangle=0$（$\theta\notin2\pi\mathbb Z$）。又 $\Pi_{j+1}^2=\frac{\varpi^2}2-\frac{\varpi^2}2\cos(2\theta(j+1)+2\psi-\theta)\in\mathcal T^0_\infty(\{0,\pm2\theta\})$，因 $2\theta\notin2\pi\mathbb Z$（即 $\theta\notin\pi\mathbb Z$），$\langle\Pi^2_{j+1}\rangle=\varpi^2/2$。

**第 1 步（精确剪切）。** $L_j:=I+\mathrm{Nil}(-\Pi_j)$，$L_j^{-1}=I+\mathrm{Nil}(\Pi_j)$，$\|L_j^{\pm1}\|\le1+|\varpi|$。由 (10) 与幂零性，
$$
L_{j+1}\bigl(I+\mathrm{Nil}(-\pi_j)\bigr)L_j^{-1}=I+\mathrm{Nil}(-\Pi_{j+1}-\pi_j+\Pi_j)=I .
\tag{11}
$$
直接相乘（并用 $\Pi_j-\pi_j=\Pi_{j+1}$）得
$$
G'_j:=L_{j+1}G_jL_j^{-1}=\begin{pmatrix}\Pi_{j+1}&1\\-(1+\varrho_j+\Pi_{j+1}^2)&-\Pi_{j+1}\end{pmatrix}.
\tag{12}
$$
故 $W^{(1)}_j:=L_jW_j$ 满足 $W^{(1)}_{j+1}=M^{(1)}_jW^{(1)}_j$，$M^{(1)}_j=I+\varepsilon_jG'_j+E'_j+U'_j+R'_j$，其中 $E'_j:=L_{j+1}E_jL_j^{-1}$ 为实且元素属于 $\mathcal T^{-1}_1$（$L$ 的元素属于 $\mathcal T^0_\infty$），$U'_j:=L_{j+1}U_jL_j^{-1}$，$\|U'_j\|\le(1+|\varpi|)^2u/j$，$R'_j:=L_{j+1}R_jL_j^{-1}\in\ell^1$。$G'$ 的元素属于 $\mathcal T^0_1$，由第 0 步，
$$
\langle G'\rangle_j=\begin{pmatrix}0&1\\-(1+\langle\varrho\rangle_j+\varpi^2/2)&0\end{pmatrix}=N_{k_j}.
\tag{13}
$$
（(13) 是 Kapitza 机制：振荡剪切把 $\Pi^2$ 的均值加入刚度。）

**第 2 步（第一次平均）。** 令 $Y:=\int(G'-\langle G'\rangle)$（逐元素用 (7)），$Y\in\mathcal T^0_1$ 实，$\Delta Y_j=G'_j-N_{k_j}+\mathfrak r_j$，$\|\mathfrak r_j\|=O(j^{-1})$。取 $j_1$ 使 $j\ge j_1$ 时 $\varepsilon_j\|Y_j\|\le\frac12$，令 $T^{(1)}_j:=I+\varepsilon_jY_j$。记 $X_j:=M^{(1)}_j-I$。则
$$
(T^{(1)}_{j+1})^{-1}M^{(1)}_jT^{(1)}_j=I+(T^{(1)}_{j+1})^{-1}\bigl[X_jT^{(1)}_j-(T^{(1)}_{j+1}-T^{(1)}_j)\bigr],
$$
$T^{(1)}_{j+1}-T^{(1)}_j=\varepsilon_j(G'_j-N_{k_j})+\varepsilon_j\mathfrak r_j+(\Delta\varepsilon_j)Y_{j+1}$，后两项为 $O(j^{-3/2})$。$X_jT^{(1)}_j=X_j+\varepsilon_j^2G'_jY_j+O(\varepsilon_j/j+\varepsilon_j\|U'_j\|+\|R'_j\|)$。$(T^{(1)}_{j+1})^{-1}=I-\varepsilon_{j+1}Y_{j+1}+O(\varepsilon_j^2)$。展开并把一切 $O(j^{-3/2})$、$O(\varepsilon_ju/j)$、$O(\|R'_j\|)$ 项并入 $R''_j$，得
$$
M^{(2)}_j:=(T^{(1)}_{j+1})^{-1}M^{(1)}_jT^{(1)}_j=I+\varepsilon_jN_{k_j}+E''_j+U'_j+R''_j,\qquad
E''_j:=E'_j+\varepsilon_j^2\bigl(G'_jY_j-Y_{j+1}N_{k_j}\bigr),
\tag{14}
$$
$\sum\|R''_j\|<\infty$。由引理 4.3，$E''$ 为实且元素属于 $\mathcal T^{-1}_1$（$\varepsilon^2=c_\varepsilon^2j^{-1}\in\mathcal S^{-1}_\infty$；$\varepsilon_j\varepsilon_{j+1}-\varepsilon_j^2=O(j^{-2})$ 已并入 $R''$）。

**第 3 步（第二次平均）。** 令 $Z:=\int(E''-\langle E''\rangle)\in\mathcal T^{-1}_1$，$\Delta Z_j=E''_j-\langle E''\rangle_j+\mathfrak s_j$，$\|\mathfrak s_j\|=O(j^{-2})$；$T^{(2)}_j:=I+Z_j$（大 $j$ 可逆）。同样展开（$(T^{(2)}_{j+1})^{-1}=I+O(j^{-1})$，交叉项 $O(\varepsilon_j/j)$、$O(j^{-2})$、$O(u/j^2)$ 可和）：
$$
M^{(3)}_j:=(T^{(2)}_{j+1})^{-1}M^{(2)}_jT^{(2)}_j=\Lambda_j+U'_j+R'''_j,\qquad
\Lambda_j:=I+\varepsilon_jN_{k_j}+\langle E''\rangle_j,
\tag{15}
$$
$\sum\|R'''_j\|<\infty$。

**第 4 步（椭圆主部的对角化）。** 写 $\Lambda_j=I+\varepsilon_jN_{k_\infty}+D_j$，$D_j:=\varepsilon_j(N_{k_j}-N_{k_\infty})+\langle E''\rangle_j$，为实矩阵，元素属于 $\mathcal S^{-1}_1$（$\varepsilon(k_j-k_\infty)\in\mathcal S^{-1/2}_\infty\cdot\mathcal S^{-1/2}_1$）。记 $D=(d_{ab})$，$X:=\varepsilon N_{k_\infty}+D$。其判别式
$$
(d_{11}-d_{22})^2+4(\varepsilon+d_{12})(-k_\infty\varepsilon+d_{21})=-4k_\infty\varepsilon_j^2\bigl(1+O(j^{-1/2})\bigr)<0\qquad(j\ge j_2),
$$
故 $X$ 的特征值 $\mu^\pm_j=\frac{d_{11}+d_{22}}2\pm i\omega_j$ 共轭（$X$ 为实），$\omega_j>0$；$\Lambda_j$ 的特征值 $\lambda^\pm_j=1+\mu^\pm_j$ 满足
$$
|\lambda^+_j|=|\lambda^-_j|=(\det\Lambda_j)^{1/2}.
\tag{16}
$$
取特征向量 $v^\pm_j:=\bigl(1,\ (\mu^\pm_j-d_{11})/(\varepsilon_j+d_{12})\bigr)^{\mathsf T}$。因 $d/\varepsilon\in\mathcal S^{-1/2}_1$，且
$\omega_j/\varepsilon_j=\bigl(k_\infty-(d_{21}-k_\infty d_{12})/\varepsilon_j-((d_{11}-d_{22})^2+4d_{12}d_{21})/(4\varepsilon_j^2)\bigr)^{1/2}\in\sqrt{k_\infty}+\mathcal S^{-1/2}_1$（引理 4.3(c)），得
$V_j:=[v^+_j,v^-_j]=V_\infty+\mathcal S^{-1/2}_1$，$V_\infty=\begin{pmatrix}1&1\\i\sqrt{k_\infty}&-i\sqrt{k_\infty}\end{pmatrix}$，$\det V_\infty=-2i\sqrt{k_\infty}\ne0$，$\sum_j\|V_{j+1}-V_j\|\le\sum Kj^{-3/2}<\infty$。$V_\infty$ 的条件数为 $\max(\sqrt{k_\infty},1/\sqrt{k_\infty})$（$V_\infty^*V_\infty$ 的特征值为 $2$、$2k_\infty$）。令 $z_j:=V_j^{-1}W^{(3)}_j$。由 $\Lambda_jV_j=V_j\mathrm{diag}(\lambda^\pm_j)$，
$$
z_{j+1}=\bigl(\mathrm{diag}(\lambda^+_j,\lambda^-_j)+U^\sharp_j+R^\sharp_j\bigr)z_j,\quad
U^\sharp_j:=V_{j+1}^{-1}U'_jV_j,\quad
R^\sharp_j:=V_{j+1}^{-1}(V_j-V_{j+1})\mathrm{diag}(\lambda^\pm_j)+V_{j+1}^{-1}R'''_jV_j ,
\tag{17}
$$
$\sum\|R^\sharp_j\|<\infty$；对每个 $\tau>0$，大 $j$ 时 $\|U^\sharp_j\|\le(1+\tau)\max(\sqrt{k_\infty},1/\sqrt{k_\infty})(1+|\varpi|)^2u/j$。

**第 5 步（行列式记账）。** 令 $\mathcal K_j:=L_j^{-1}T^{(1)}_jT^{(2)}_j$，则 $W_j=\mathcal K_jW^{(3)}_j$，$M^{(3)}_j=\mathcal K_{j+1}^{-1}M_j\mathcal K_j$，$\det M^{(3)}_j=\det M_j\cdot\det\mathcal K_j/\det\mathcal K_{j+1}$，且 $\det\mathcal K_j=\det T^{(1)}_j\det T^{(2)}_j\to1$。由 (A6)，对固定的大 $j_3$ 与 $n>j_3$，$\prod_{k=j_3}^{n-1}|\det M^{(3)}_k|\le K_1n^{-2\beta}$。对 $2\times2$ 矩阵，$\det(\Lambda+P)=\det\Lambda+\mathrm{tr}(\mathrm{adj}(\Lambda)P)+\det P$，$|\mathrm{tr}\,Y|\le2\|Y\|$，$|\det P|\le\|P\|^2$；$\Lambda_k\to I$。取 $P_k:=U'_k+R'''_k$，得大 $k$ 时 $\det\Lambda_k\le|\det M^{(3)}_k|\bigl(1+(2+\tau)\|P_k\|\bigr)$，于是
$$
\prod_{k=j_3}^{n-1}|\lambda^\pm_k|=\Bigl(\prod_{k=j_3}^{n-1}\det\Lambda_k\Bigr)^{1/2}\le K_2\,n^{-\beta+(1+\tau)(1+|\varpi|)^2u}.
\tag{18}
$$

**第 6 步（乘积估计）。** 由 (17)、(16)，$\|\mathrm{diag}(\lambda^\pm_k)\|=|\lambda^\pm_k|$，故
$|z_{k+1}|\le(|\lambda^\pm_k|+\|U^\sharp_k\|+\|R^\sharp_k\|)|z_k|$，
$$
|z_n|\le|z_{j_3}|\prod_{k=j_3}^{n-1}|\lambda^\pm_k|\cdot\exp\Bigl(\sum_{k<n}\frac{\|U^\sharp_k\|+\|R^\sharp_k\|}{|\lambda^\pm_k|}\Bigr)
\le K_3|z_{j_3}|\,n^{-\beta+(1+\tau)^2(1+\max(\sqrt{k_\infty},1/\sqrt{k_\infty}))(1+|\varpi|)^2u}.
$$
最后 $|W_n|\le\|\mathcal K_n\|\|V_n\||z_n|$，$\|\mathcal K_n\|\le(1+\tau)(1+|\varpi|)$，$\|V_n\|\to\|V_\infty\|$；$|z_{j_3}|\le\|V_{j_3}^{-1}\|\|\mathcal K_{j_3}^{-1}\|\prod_{k<j_3}\|M_k\||W_{j_0}|$。$\tau$ 任意，得 (9)。$u=0$ 时上述指数中不含 $\tau$。$\square$

**注 5.1。** (A2) 中 $k_\infty>0$ 是全部机制所在：$\langle G'\rangle$ 的刚度是 $1+\langle\varrho\rangle+\varpi^2/2$，而不是一阶平均给出的 $1+\langle\varrho\rangle$。若 $k_\infty<0$，$\Lambda$ 为双曲型，定理 A 不适用（链的情形见命题 7.2）。定理 A 只给上界，不给相位渐近；这正是判定极限圆所需的全部。

## 6. 定理 B：调制 prolate 链

### 6.1 假设与陈述

对正数列 $(a_m)_{m\ge0}$ 设：

(H1) $a_m>0$（$m\ge0$）。

(H2) 存在 $C,\varphi,\Omega\in\mathbb R$，$4\Omega\notin2\pi\mathbb Z$，与 $m_0\ge2$，使 $m\ge m_0$ 时
$$
a_m=\alpha_m+\delta_m+e_m+t_m,\qquad \alpha_m=\sqrt{(m+1)(m+\tfrac12)},\qquad \delta_m=C\sqrt m\cos(\Omega m+\varphi).
\tag{19}
$$

(H3) $e=e^{\rm str}+e^{\rm sm}$：$e^{\rm str}\in\mathcal T^0_3(F)$（变量 $m$，有限频率集 $F$）；$e^{\rm sm}$ 为实序列，$\sup_m|e^{\rm sm}_m|\le\eta$。

(H4) $t$ 为实有界序列，$\sum_m m^{-1/2}|t_m|<\infty$。

**定理 B。** 设 (H1)–(H4)。固定 $\lambda>0$，按 (2) 取 $\rho^2,c,\kappa$，$W=-J^2+\rho^2N+cI$（$J$ 由 $a_m$、$b_m=0$ 给出）。令
$$
c_*:=8\Bigl(1+\frac{|C|}{\lambda\sqrt{2\pi}}\Bigr)^3 .
\tag{20}
$$
(i) 对 $r\in\{0,1\}$、$z\in\mathbb C$ 与每个 $\tau>0$，链方程 (5) 的每个解满足 $|u_j|\le K_\tau j^{-3/4+c_*\eta+\tau}$；$\eta=0$ 时 $|u_j|\le Kj^{-3/4}$。

(ii) 若 $c_*\eta<\frac14$（特别地 $\eta=0$），则 (5) 的一切解属于 $\ell^2$，两条链都是极限圆：$\mathrm{def}(T^0)=\mathrm{def}(T^1)=(1,1)$，$\mathrm{def}(T_0)=(2,2)$。

(ii) 由 (i) 与引理 3.1(iv) 直接得出：$\sum_jj^{-3/2+2c_*\eta+2\tau}<\infty$，正交多项式 $P^{(r)}_j(i)$ 是 (5) 的解。以下证明 (i)。

### 6.2 一阶系统与标度

对链 $r$，令 $x_j:=u_j$，$y_j:=A_j(u_{j+1}-u_j)$。(5) 等价于 $y_j-y_{j-1}=-(Q_j-z)x_j$、$x_{j+1}=x_j+y_j/A_j$，即
$$
\begin{pmatrix}x_{j+1}\\y_j\end{pmatrix}=\begin{pmatrix}1-\widetilde Q_j/A_j&1/A_j\\-\widetilde Q_j&1\end{pmatrix}\begin{pmatrix}x_j\\y_{j-1}\end{pmatrix},\qquad \widetilde Q_j:=Q_j-z,
\tag{21}
$$
矩阵行列式为 1。令 $s_j:=2\sqrt\kappa\,j^{3/2}$、$\varepsilon_j:=\frac{\sqrt\kappa}2j^{-1/2}$（故 $\kappa j/s_j=\varepsilon_j$），$W_j:=(x_j,\ y_{j-1}/s_{j-1})^{\mathsf T}$（$j\ge2$）。则 $W_{j+1}=\widetilde M_jW_j$，
$$
\widetilde M_j=\begin{pmatrix}1-\widetilde Q_j/A_j&s_{j-1}/A_j\\-\widetilde Q_j/s_j&s_{j-1}/s_j\end{pmatrix},\qquad \det\widetilde M_j=\frac{s_{j-1}}{s_j}=\Bigl(1-\frac1j\Bigr)^{3/2}.
\tag{22}
$$
故 $\prod_{k=j'}^{n-1}\det\widetilde M_k=((j'-1)/(n-1))^{3/2}$，(A6) 以 $\beta=\frac34$ 成立。$W_j$ 的第一分量即 $u_j$。

### 6.3 Φ 演算与链势的分解

对序列 $f,g$（变量 $m$）定义实双线性型 $\Phi(f,g)_m:=f_m\Delta g_m-f_{m-1}\Delta g_{m-2}$。则 $\mathcal Q(a)=\Phi(a,a)$，并且 $|\Phi(f,g)_m|\le|f_m||\Delta g_m|+|f_{m-1}||\Delta g_{m-2}|$。令 $Z_m:=Ce^{i\varphi}\sqrt m\,e^{i\Omega m}$，$\delta=\mathrm{Re}\,Z$。

**引理 6.1（结构部分）。** 设 $F_\delta=\{\pm\Omega\}$。对大 $m$：

(a) $\Phi(\alpha,\alpha)\in\mathcal S^0_\infty$。

(b) $\Phi(\alpha,\delta)=P^{\rm lead}+\mathcal T^{1/2}_\infty(F_\delta)$，
$$
P^{\rm lead}_m:=-4C\sin\tfrac\Omega2\sin\Omega\;m^{3/2}\cos\bigl(\Omega m+\varphi-\tfrac\Omega2\bigr);
\tag{23}
$$
$\Phi(\delta,\alpha)\in\mathcal T^{1/2}_\infty(F_\delta)$。

(c) $\Phi(\delta,\delta)=-2C^2\sin^2\tfrac\Omega2\;m+q^{\delta\delta}+\mathcal S^0_\infty$，$q^{\delta\delta}:=\frac12\mathrm{Re}\,\Phi(Z,Z)\in\mathcal T^1_\infty(\{\pm2\Omega\})$。

(d) 对 $\nu\in F$，$e^\nu_m:=c^\nu_me^{i\nu m}$：$\Phi(\alpha,e^\nu)=e^{i\nu m}\gamma^\nu_m$，$\gamma^\nu\in\mathcal S^1_3$；$\nu=0$ 时 $\gamma^0\in\mathcal S^{-1}_1$，$\nu=\pi$ 时 $\gamma^\pi\in\mathcal S^0_2$。$\Phi(e^{\rm str},\alpha),\Phi(e^{\rm str},e^{\rm str})\in\mathcal T^0_3$；$\Phi(\delta,e^{\rm str}),\Phi(e^{\rm str},\delta)\in\mathcal T^{1/2}_3$。

*证明。* (a) $\alpha_m=m+\frac34+h(1/m)/m$ 型光滑符号（$\alpha_m=m\sqrt{1+\frac3{2m}+\frac1{2m^2}}$），引理 4.3(b)。
(b) $\Phi$ 对第二变量实线性，$\alpha$ 实，故 $\Phi(\alpha,\delta)=\mathrm{Re}\,\Phi(\alpha,Z)=\mathrm{Re}\bigl(Ce^{i\varphi}e^{i\Omega m}\beta(m)\bigr)$，
$$
\beta(m)=\alpha_m\bigl(\sqrt{m+1}\,e^{i\Omega}-\sqrt m\bigr)-\alpha_{m-1}\bigl(\sqrt{m-1}\,e^{-i\Omega}-\sqrt{m-2}\,e^{-2i\Omega}\bigr).
$$
$\beta(m)=m^{1/2}\bigl[\alpha_m((1+\tfrac1m)^{1/2}e^{i\Omega}-1)-\alpha_{m-1}((1-\tfrac1m)^{1/2}e^{-i\Omega}-(1-\tfrac2m)^{1/2}e^{-2i\Omega})\bigr]$ 是 $m^{3/2}h(1/m)$ 型光滑符号，首项 $m^{3/2}\chi$，
$$
\chi=(e^{i\Omega}-1)-(e^{-i\Omega}-e^{-2i\Omega})=(e^{i\Omega}-1)(1-e^{-2i\Omega})=-4e^{-i\Omega/2}\sin\tfrac\Omega2\sin\Omega ,
$$
次项为 $O(m^{1/2})$（因各因子的修正都相对 $O(1/m)$，$\alpha_m-m=O(1)$）。故 $\beta-\chi m^{3/2}\in\mathcal S^{1/2}_\infty$，$\mathrm{Re}(Ce^{i\varphi}e^{i\Omega m}\chi m^{3/2})=P^{\rm lead}_m$。$\Phi(\delta,\alpha)_m=\delta_m\Delta\alpha_m-\delta_{m-1}\Delta\alpha_{m-2}$，$\Delta\alpha\in1+\mathcal S^{-2}_\infty$，$\delta\in\mathcal T^{1/2}_\infty(F_\delta)$。
(c) $\delta=\frac12(Z+\bar Z)$ 且 $\Phi(\bar f,\bar g)=\overline{\Phi(f,g)}$，故 $\Phi(\delta,\delta)=\frac12\mathrm{Re}\,\Phi(Z,\bar Z)+\frac12\mathrm{Re}\,\Phi(Z,Z)$。直接计算
$$
\Phi(Z,\bar Z)_m=C^2\Bigl[\sqrt{m(m+1)}\,e^{-i\Omega}-m-(m-1)+\sqrt{(m-1)(m-2)}\,e^{i\Omega}\Bigr],
$$
其实部为 $C^2[(\sqrt{m(m+1)}+\sqrt{(m-1)(m-2)})\cos\Omega-2m+1]=C^2(2m-1)(\cos\Omega-1)+O(m^{-1})$（光滑符号），故 $\frac12\mathrm{Re}\,\Phi(Z,\bar Z)=-2C^2\sin^2\frac\Omega2\,m+\mathcal S^0_\infty$。$\Phi(Z,Z)_m=C^2e^{2i\varphi}e^{2i\Omega m}\,b(m)$，$b$ 为 $m\,h(1/m)$ 型光滑符号，故 $q^{\delta\delta}\in\mathcal T^1_\infty(\{\pm2\Omega\})$。
(d) $\gamma^\nu_m=\alpha_m(c^\nu_{m+1}e^{i\nu}-c^\nu_m)-\alpha_{m-1}(c^\nu_{m-1}e^{-i\nu}-c^\nu_{m-2}e^{-2i\nu})$，为 $\mathcal S^1_\infty$ 乘以 $c^\nu$ 的平移之和，属于 $\mathcal S^1_3$。$\nu=0$：$\gamma^0=\alpha_m(\Delta^2c^0_{m-1}+\Delta^2c^0_{m-2})+(\alpha_m-\alpha_{m-1})\Delta c^0_{m-2}$，$\Delta^2c^0\in\mathcal S^{-2}_1$、$\Delta c^0\in\mathcal S^{-1}_2$、$\alpha_m-\alpha_{m-1}\in1+\mathcal S^{-2}_\infty$，得 $\gamma^0\in\mathcal S^{-1}_1$。$\nu=\pi$：$\gamma^\pi=-[\alpha_m(c_{m+1}+c_m)-\alpha_{m-1}(c_{m-1}+c_{m-2})]$，把 $c_{m+1}+c_m=2c_m+\Delta c_m$、$c_{m-1}+c_{m-2}=2c_{m-2}+\Delta c_{m-2}$ 代入，得 $\gamma^\pi=-[2\alpha_m(\Delta c_{m-1}+\Delta c_{m-2})+2c_{m-2}(\alpha_m-\alpha_{m-1})+\alpha_m\Delta c_m-\alpha_{m-1}\Delta c_{m-2}]\in\mathcal S^0_2$。其余由引理 4.3。$\square$

**结构分解。** 令 $\mathcal Q^{\rm str}:=\sum_{f,g\in\{\alpha,\delta,e^{\rm str}\}}\Phi(f,g)$，$\mathcal Q^{\rm sm}$ 为至少含一个 $e^{\rm sm}$ 而不含 $t$ 的各项之和，$\mathcal Q^t$ 为至少含一个 $t$ 的各项之和；$\mathcal Q(a)=\mathcal Q^{\rm str}+\mathcal Q^{\rm sm}+\mathcal Q^t$。由引理 6.1，
$$
\mathcal Q^{\rm str}=P^{\rm lead}-2C^2\sin^2\tfrac\Omega2\,m+q^{\delta\delta}+q^{\alpha e}+\mathcal Q^{\rm low},
\qquad q^{\alpha e}:=\sum_{\nu\in F\setminus\{0,\pi\}}e^{i\nu m}\gamma^\nu\in\mathcal T^1_3,
\tag{24}
$$
$\mathcal Q^{\rm low}\in\mathcal T^{1/2}_1$ 收集其余各项（$\Phi(\alpha,\alpha)$、$\Phi(\alpha,\delta)-P^{\rm lead}$、$\Phi(\delta,\alpha)$、$\Phi(\delta,\delta)$ 的 $\mathcal S^0_\infty$ 部分、$\nu\in\{0,\pi\}$ 的 $\Phi(\alpha,e^\nu)$、$\Phi(e^{\rm str},\alpha)$、$\Phi(\delta,e^{\rm str})$、$\Phi(e^{\rm str},\delta)$、$\Phi(e^{\rm str},e^{\rm str})$）。

**转到链变量。** 由引理 4.5，代入 $m=m_j=2j+r$：$P^{\rm lead}_{m_j}=-4C\sin\frac\Omega2\sin\Omega\,(2j+r)^{3/2}\cos(\theta j+\psi)$，其中
$$
\theta:=2\Omega,\qquad \psi:=\Omega r+\varphi-\tfrac\Omega2,\qquad B:=\frac{4\sqrt2\,C\sin\frac\Omega2\sin\Omega}{\sqrt\kappa},\qquad \pi_j:=-B\cos(\theta j+\psi).
\tag{25}
$$
$\hat\pi_j:=P^{\rm lead}_{m_j}/s_j=-B(1+\frac r{2j})^{3/2}\cos(\theta j+\psi)$，$\hat\pi-\pi\in\mathcal T^{-1}_\infty$。令
$$
\varrho_j:=\frac{-2C^2\sin^2\frac\Omega2\,m_j+q^{\delta\delta}_{m_j}+q^{\alpha e}_{m_j}+\mathcal Q^{\rm low}_{m_j}+\frac\kappa2r+c}{\kappa j}\in\mathcal T^0_1 .
\tag{26}
$$
因 $\rho^2m_j+c-\kappa j=\frac\kappa2r+c$，由 (6)，
$$
Q_j=\kappa j+P^{\rm lead}_{m_j}+\kappa j\varrho_j+\mathcal Q^{\rm sm}_{m_j}+\mathcal Q^t_{m_j}.
\tag{27}
$$

**引理 6.2（Kapitza 抵消）。** 在 (25)(26) 下，$4\Omega\notin2\pi\mathbb Z$ 蕴含 $\theta\notin\pi\mathbb Z$、$\sin\Omega\ne0$，$\varpi=B/(2\sin(\theta/2))=2\sqrt2\,C\sin\frac\Omega2/\sqrt\kappa$，且
$$
\langle\varrho\rangle_j=-\frac{4C^2\sin^2\frac\Omega2}{\kappa}+\mathcal S^{-1/2}_1,\qquad
\frac{\varpi^2}2=\frac{4C^2\sin^2\frac\Omega2}{\kappa},\qquad
k_j=1+\langle\varrho\rangle_j+\frac{\varpi^2}2\in1+\mathcal S^{-1/2}_1 .
\tag{28}
$$
*证明。* $4\Omega\notin2\pi\mathbb Z$ 即 $2\Omega\notin\pi\mathbb Z$，故 $\Omega\notin\frac\pi2\mathbb Z$。$\sin(\theta/2)=\sin\Omega$，$\varpi=\frac{4\sqrt2C\sin\frac\Omega2\sin\Omega}{2\sqrt\kappa\sin\Omega}$。在链变量中，$q^{\delta\delta}$ 的频率为 $\pm4\Omega\ne0$（mod $2\pi$）；$q^{\alpha e}$ 的频率为 $2\nu$，$\nu\in F\setminus\{0,\pi\}$，故 $2\nu\ne0$；二者均值为零。于是 $\langle\varrho\rangle_j=\bigl(-2C^2\sin^2\frac\Omega2(2j+r)+\langle\mathcal Q^{\rm low}_{m_\cdot}\rangle_j+\frac\kappa2r+c\bigr)/(\kappa j)$，$\langle\mathcal Q^{\rm low}\rangle\in\mathcal S^{1/2}_1$。$\square$

一阶平均只看到 $1+\langle\varrho\rangle=1-4C^2\sin^2\frac\Omega2/\kappa$，可以为负；Kapitza 项 $\varpi^2/2$ 恰好补回，$k_\infty=1$，与 $C$、$\lambda$、$\varphi$、$r$ 无关。

### 6.4 矩阵元的展开

**引理 6.3。** 在 (H1)–(H4) 下，对大 $j$，
$$
\widetilde M_j=I+\mathrm{Nil}(-\pi_j-\Delta H_j)+\varepsilon_jG_j+E_j+\mathcal U_j+R_j ,
\tag{29}
$$
其中 $G_j=\begin{pmatrix}-\pi_j&1\\-(1+\varrho_j)&0\end{pmatrix}$；$E_j$ 为实矩阵，元素属于 $\mathcal T^{-1}_1$；$\sum\|R_j\|<\infty$；$H_j:=\alpha_{m_j-1}g_j/s_{j-1}$，$g_j:=e^{\rm sm}_{m_j-1}-e^{\rm sm}_{m_j-2}$；$\mathcal U_j=\begin{pmatrix}-\mathcal Q^{\rm sm}_{m_j}/A_j&0\\-\mathcal Q^{\rm sm,2}_{m_j}/s_j&0\end{pmatrix}$，$\mathcal Q^{\rm sm,2}:=\mathcal Q^{\rm sm}-\Phi(\alpha,e^{\rm sm})$。并且对每个 $\tau>0$，大 $j$ 时
$$
|H_j|\le(1+\tau)\frac{4\eta}{\kappa}\varepsilon_j,\qquad
|\mathcal Q^{\rm sm}_{m_j}|/A_j\le(1+\tau)\frac{2\eta}j,\qquad
|\mathcal Q^{\rm sm,2}_{m_j}|/s_j\le(1+\tau)\frac{4\sqrt2|C|}{\sqrt\kappa}\frac\eta j .
\tag{30}
$$

*证明。* 记 $e_*:=\sup|e^{\rm str}|$、$t_*:=\sup|t|$。

*(i) $A_j$。* $A_j=A^{\rm str}_j+A^{\rm r}_j$，$A^{\rm str}_j:=(\alpha+\delta+e^{\rm str})_{m_j}(\alpha+\delta+e^{\rm str})_{m_j+1}=\alpha_{m_j}\alpha_{m_j+1}(1+X_j)$，$X_j=\frac{(\delta+e^{\rm str})_{m_j+1}}{\alpha_{m_j+1}}+\frac{(\delta+e^{\rm str})_{m_j}}{\alpha_{m_j}}+\frac{(\delta+e^{\rm str})_{m_j}(\delta+e^{\rm str})_{m_j+1}}{\alpha_{m_j}\alpha_{m_j+1}}\in\mathcal T^{-1/2}_3$；$|A^{\rm r}_j|\le K(\eta+|t_{m_j}|+|t_{m_j+1}|)j$。$\alpha_{m_j}\alpha_{m_j+1}=4j^2(1+\mathcal S^{-1}_\infty)$，$s_{j-1}/(\alpha_{m_j}\alpha_{m_j+1})=\varepsilon_j(1+\mathcal S^{-1}_\infty)$。$(1+X)^{-1}=1-X+X^2-X^3(1+X)^{-1}$。故
$s_{j-1}/A^{\rm str}_j=\varepsilon_j+\mathcal T^{-1}_1+O(j^{-2})$，且 $|s_{j-1}/A_j-s_{j-1}/A^{\rm str}_j|\le Kj^{-3/2}(\eta+|t_{m_j}|+|t_{m_j+1}|)$，可和（$t$ 有界）。所以 $(\widetilde M_j)_{12}=\varepsilon_j+\mathcal T^{-1}_1+\ell^1$。

*(ii) $(2,1)$ 元。* 由 (27)，$-\widetilde Q_j/s_j=-\varepsilon_j-\hat\pi_j-\varepsilon_j\varrho_j-\mathcal Q^{\rm sm}_{m_j}/s_j-\mathcal Q^t_{m_j}/s_j+z/s_j$。$\hat\pi-\pi\in\mathcal T^{-1}_\infty$；$z/s_j$ 可和。$t$ 项：$|\Phi(\alpha,t)_m|\le(m+1)(|t_{m+1}|+|t_m|)+m(|t_{m-1}|+|t_{m-2}|)$，除以 $s_j\asymp j^{3/2}$ 后对 $j$ 求和被 $K\sum_mm^{-1/2}|t_m|$ 控制；其余各项：$|\Phi(t,\alpha)_m|\le K(|t_m|+|t_{m-1}|)$；$|\Phi(\delta,t)_m|,|\Phi(t,\delta)_m|\le K\sqrt m\sum_{|k-m|\le2}|t_k|$；$|\Phi(e,t)_m|,|\Phi(t,e)_m|,|\Phi(t,t)_m|\le K\sum_{|k-m|\le2}|t_k|$（$e$、$t$ 有界）。除以 $s_j$ 后同样可和（$\sum_m|t_m|/m\le\sum_mm^{-1/2}|t_m|$）。$e^{\rm sm}$ 项：$\Phi(\alpha,e^{\rm sm})_{m_j}=\alpha_{m_j}g_{j+1}-\alpha_{m_j-1}g_j$（因 $\Delta e^{\rm sm}_{m_j}=g_{j+1}$、$\Delta e^{\rm sm}_{m_j-2}=g_j$），而
$$
\frac{\Phi(\alpha,e^{\rm sm})_{m_j}}{s_j}-(H_{j+1}-H_j)=\frac{(\alpha_{m_j}-\alpha_{m_j+1})g_{j+1}}{s_j}+\alpha_{m_j-1}g_j\Bigl(\frac1{s_{j-1}}-\frac1{s_j}\Bigr)=O(\eta j^{-3/2}),
$$
可和。于是 $(\widetilde M_j)_{21}=-\pi_j-\Delta H_j-\varepsilon_j(1+\varrho_j)+\mathcal T^{-1}_\infty-\mathcal Q^{\rm sm,2}_{m_j}/s_j+\ell^1$。

*(iii) $(1,1)$ 元。* $\widetilde Q_j/A_j$：结构部分 $Q^{\rm s}_j:=\kappa j+P^{\rm lead}_{m_j}+\kappa j\varrho_j=O(j^{3/2})$ 满足 $|Q^{\rm s}_j/A_j-Q^{\rm s}_j/A^{\rm str}_j|\le Kj^{-3/2}(\eta+|t_{m_j}|+|t_{m_j+1}|)$，可和。$\kappa j(1+\varrho_j)/A^{\rm str}_j\in\mathcal T^{-1}_1+\ell^1$。$P^{\rm lead}_{m_j}/A^{\rm str}_j=\hat\pi_j\frac{s_j}{s_{j-1}}\frac{s_{j-1}}{A^{\rm str}_j}=(\pi_j+\mathcal T^{-1}_\infty)(1+\mathcal S^{-1}_\infty)(\varepsilon_j+\mathcal T^{-1}_1+O(j^{-2}))=\varepsilon_j\pi_j+\mathcal T^{-1}_1+\ell^1$。$\mathcal Q^t/A$、$z/A$ 可和。于是 $(\widetilde M_j)_{11}=1-\varepsilon_j\pi_j+\mathcal T^{-1}_1-\mathcal Q^{\rm sm}_{m_j}/A_j+\ell^1$。

*(iv) $(2,2)$ 元。* $s_{j-1}/s_j=(1-1/j)^{3/2}\in1+\mathcal S^{-1}_\infty$。

合并 (i)–(iv) 得 (29)。

*(v) 界 (30)。* $\alpha_k\le k+\frac34$（因 $(k+1)(k+\frac12)\le(k+\frac34)^2$），$|g_j|\le2\eta$，$s_{j-1}=2\sqrt\kappa(j-1)^{3/2}$：$|H_j|\le2\eta(2j+r+\frac34)/(2\sqrt\kappa(j-1)^{3/2})\le(1+\tau)\frac{2\eta}{\sqrt\kappa}j^{-1/2}=(1+\tau)\frac{4\eta}\kappa\varepsilon_j$。逐项：$|\Phi(\alpha,e^{\rm sm})_m|\le2\eta(\alpha_m+\alpha_{m-1})\le2\eta(2m+1)$；$|\Phi(\delta,e^{\rm sm})_m|\le2\eta|C|(\sqrt m+\sqrt{m-1})\le4|C|\eta\sqrt m$；$|\Delta\delta_k|\le|C|(\sqrt{k+1}+\sqrt k)$，故 $|\Phi(e^{\rm sm},\delta)_m|\le4|C|\eta\sqrt{m+1}$；$|\Phi(e^{\rm sm},\alpha)|+|\Phi(e^{\rm str},e^{\rm sm})|+|\Phi(e^{\rm sm},e^{\rm str})|+|\Phi(e^{\rm sm},e^{\rm sm})|\le K\eta$。于是 $|\mathcal Q^{\rm sm,2}_m|\le8|C|\eta\sqrt{m+1}+K\eta$，$|\mathcal Q^{\rm sm}_m|\le4\eta m+8|C|\eta\sqrt{m+1}+K\eta$。又 $A_j=4j^2(1+O(j^{-1/2}))$、$m_j=2j+r$、$s_j=2\sqrt\kappa j^{3/2}$，得 (30)。$\square$

### 6.5 定理 B (i) 的证明

令 $\widehat W_j:=(I+\mathrm{Nil}(H_j))W_j$（第一分量仍为 $u_j$），$\widehat M_j:=(I+\mathrm{Nil}(H_{j+1}))\widetilde M_j(I-\mathrm{Nil}(H_j))$，$\det\widehat M_j=\det\widetilde M_j$。因 $I+\mathrm{Nil}(\cdot)$ 与 $\mathrm{Nil}(\cdot)$ 交换，
$(I+\mathrm{Nil}(H_{j+1}))(I+\mathrm{Nil}(-\pi_j-\Delta H_j))(I-\mathrm{Nil}(H_j))=I+\mathrm{Nil}(-\pi_j)$。对 $\varepsilon_jG_j$ 直接相乘得
$$
(I+\mathrm{Nil}(H_{j+1}))\,\varepsilon_jG_j\,(I-\mathrm{Nil}(H_j))-\varepsilon_jG_j=\varepsilon_j\begin{pmatrix}-H_j&0\\-H_{j+1}(\pi_j+H_j)&H_{j+1}\end{pmatrix};
\tag{31}
$$
对 $E_j$、$\mathcal U_j$、$R_j$ 的相应修正分别为 $O(|H|/j)=O(\eta j^{-3/2})$、$O(|H|\eta/j)$、$O(\|R_j\|)$，可和；$\varepsilon_jH_{j+1}H_j=O(\eta^2j^{-3/2})$ 可和。故
$$
\widehat M_j=I+\mathrm{Nil}(-\pi_j)+\varepsilon_jG_j+E_j+U_j+\widehat R_j,\qquad U_j:=\mathcal U_j+\varepsilon_j\begin{pmatrix}-H_j&0\\-H_{j+1}\pi_j&H_{j+1}\end{pmatrix},
\tag{32}
$$
$\sum\|\widehat R_j\|<\infty$。由 (30)，$\varepsilon_j|H_j|,\varepsilon_j|H_{j+1}|\le(1+\tau)\frac{4\eta}\kappa\varepsilon_j^2=(1+\tau)\frac\eta j$，$|\pi_j|\le|B|\le4\sqrt2|C|/\sqrt\kappa$，于是（算子范数不超过元素绝对值之和）
$$
\|U_j\|\le(1+\tau)\frac\eta j\Bigl(2+\frac{4\sqrt2|C|}{\sqrt\kappa}+2+|B|\Bigr)\le(1+\tau)\frac{c_B\eta}j,\qquad c_B:=4\Bigl(1+\frac{2\sqrt2|C|}{\sqrt\kappa}\Bigr)=4\Bigl(1+\frac{|C|}{\lambda\sqrt{2\pi}}\Bigr).
\tag{33}
$$
（$\sqrt\kappa=4\lambda\sqrt\pi$，$2\sqrt2/\sqrt\kappa=1/(\lambda\sqrt{2\pi})$。）现在验证定理 A 的假设：(A1) 由 (25) 与引理 6.2（$\theta=2\Omega\notin\pi\mathbb Z$）；(A2) 由 (26) 与引理 6.2，$k_\infty=1$；(A3) 由引理 6.3；(A4) 以 $u=(1+\tau)c_B\eta$；(A5) 由 (32)；(A6) 由 (22)，$\beta=\frac34$。$k_\infty=1$ 时 $\max(\sqrt{k_\infty},1/\sqrt{k_\infty})=1$，$|\varpi|=2\sqrt2|C||\sin\frac\Omega2|/\sqrt\kappa\le|C|/(\lambda\sqrt{2\pi})$，故
$$
c_A\,u\le2\Bigl(1+\frac{|C|}{\lambda\sqrt{2\pi}}\Bigr)^2\cdot(1+\tau)\,4\Bigl(1+\frac{|C|}{\lambda\sqrt{2\pi}}\Bigr)\eta=(1+\tau)c_*\eta .
$$
定理 A 给 $|\widehat W_n|\le K_\tau n^{-3/4+(1+\tau)c_*\eta+\tau}$；$\tau$ 任意，$|u_n|\le|\widehat W_n|$，得 (i)。$\eta=0$ 时 $u=0$，(9) 不含 $\tau$。$z$ 只进入可和项 $R$，故结论对一切 $z\in\mathbb C$ 成立，常数可依赖 $z$。$\square$

## 7. 共振边界：交错调制

### 7.1 极限圆在一切 z 的传递

**引理 7.1。** 设 $\mathfrak J$ 为 Jacobi 矩阵（$A_j>0$、$B_j\in\mathbb R$），其在 $c_{00}$ 上的闭包 $T$ 的亏指数为 $(1,1)$。则对每个 $z\in\mathbb C$，方程 (5)（$j\ge1$ 各行）的每个解都属于 $\ell^2$。

*证明。* 令 $P(z)$ 为满足 $P_0=1$ 与全部行（含第 $0$ 行 $B_0P_0+A_0P_1=zP_0$）的解，$Q(z)$ 为满足 $Q_0=0$、$Q_1=1/A_0$ 与第 $j\ge1$ 行的解；第 $0$ 行给 $(\mathfrak JQ)_0-zQ_0=A_0Q_1=1$。
(1) $z=i$：由 CLASSIC-JacobiDeficiency，$P(i)\in\ell^2$。$T^*$ 为形式矩阵在 $\{u\in\ell^2:\mathfrak Ju\in\ell^2\}$ 上的作用（同引理 3.1(i) 的论证）。亏指数相等，故存在自伴延拓 $H$，$T\subset H\subset T^*$（von Neumann 延拓理论，背景）。令 $g:=(H-i)^{-1}e_0\in\mathrm{Dom}(H)\subset\mathrm{Dom}(T^*)$，则逐行 $(\mathfrak J-i)g=e_0$。于是 $w:=g-Q(i)$ 逐行满足 $(\mathfrak J-i)w=0$（含第 $0$ 行），由第 $0$ 行与递推，$w=w_0P(i)$。故 $Q(i)=g-w_0P(i)\in\ell^2$。$P(i)$、$Q(i)$ 线性无关（$Q_0=0\ne Q_1$），所以 $z=i$ 时 (5) 的一切解属于 $\ell^2$。
(2) 一般 $z$：记 $\phi=P(i)$、$\psi=Q(i)$，Wronski 量 $A_j(\phi_j\psi_{j+1}-\phi_{j+1}\psi_j)$ 与 $j$ 无关且等于 $A_0(P_0Q_1-P_1Q_0)=1$。设 $u$ 在 $z$ 处满足 (5)，则 $(\mathfrak J-i)u=(z-i)u=:f$（$j\ge1$ 各行）。取 $N\ge1$，令 $v_j:=\sum_{k=N+1}^{j-1}(\phi_k\psi_j-\psi_k\phi_j)f_k$（$j\ge N+1$）。对固定 $k$，$j\mapsto\phi_k\psi_j-\psi_k\phi_j$ 是 $z=i$ 处的解且在 $j=k$ 为 $0$，在 $j=k+1$ 为 Wronski 量除以 $A_k$；逐项代入得 $v$ 在 $j\ge N+2$ 各行满足 $(\mathfrak J-i)v=f$。故 $u-v$ 在这些行满足齐次方程，$u-v=\alpha\phi+\beta\psi$（$j\ge N+1$）。由 Cauchy–Schwarz，对 $M>N+1$，
$$
\|u\|_{[N+1,M)}\le|\alpha|\|\phi\|_{[N+1,\infty)}+|\beta|\|\psi\|_{[N+1,\infty)}+2|z-i|\,\|\phi\|_{[N+1,\infty)}\|\psi\|_{[N+1,\infty)}\|u\|_{[N+1,M)} .
$$
取 $N$ 使 $2|z-i|\|\phi\|_{[N+1,\infty)}\|\psi\|_{[N+1,\infty)}\le\frac12$，得 $\|u\|_{[N+1,M)}$ 关于 $M$ 一致有界。$\square$

**推论 7.1′。** 若对某个 $z_0\in\mathbb C$（可为实数），(5) 有一个不属于 $\ell^2$ 的解，则 $\mathrm{def}(T)=(0,0)$（引理 7.1 与 CLASSIC-JacobiDeficiency 的二择一）。

### 7.2 交错调制

**命题 7.2。** 设 $C\in\mathbb R$，$a_0:=\alpha_0$，$a_m:=\alpha_m\exp\bigl(C(-1)^mm^{-1/2}\bigr)$（$m\ge1$）。则：

(a) $a_m>0$；$a_m/\alpha_m-1=O(m^{-1/2})$；$\sum_{m\ge1}\log(a_m/\alpha_m)=\sum_{m\ge1}C(-1)^mm^{-1/2}$ 收敛。于是 $d_n:=\prod_{k<n}(\alpha_k/a_k)^2$ 满足 $a_n/\alpha_n=\sqrt{d_n/d_{n+1}}$、$d_n\to d_\infty\in(0,\infty)$、$|d_n-d_\infty|=O(n^{-1/2})$；若把 $a_m$ 看作与 $\sigma$ 无关的因子乘在阿基米德族上，$\partial_\sigma\log(a_n/\alpha_n)=0$。

(b) 对一切 $\lambda>0$ 与 $r\in\{0,1\}$，$Q_j=(\kappa-8C^2)j+O(\sqrt j)$。

(c) 若 $C^2>2\pi\lambda^2$，两条链都是极限点：$\mathrm{def}(T^0)=\mathrm{def}(T^1)=(0,0)$，$T_0$ 本质自伴。

(d) 若 $C^2<2\pi\lambda^2$，两条链都是极限圆，(5) 的一切解为 $O(j^{-3/4})$，$\mathrm{def}(T_0)=(2,2)$。

*证明。* (a) 交错级数收敛，余项 $O(n^{-1/2})$；$a_n/\alpha_n=\sqrt{d_n/d_{n+1}}$ 由定义。
(b) 令 $x_m:=C(-1)^mm^{-1/2}$，$\delta_m:=C(-1)^m\sqrt m$（即 (19) 中 $\Omega=\pi$、$\varphi=0$），$\hat e_m:=a_m-\alpha_m-\delta_m=C(-1)^mm^{-1/2}(\alpha_m-m)+\alpha_m(\cosh(Cm^{-1/2})-1)+(-1)^m\alpha_m(\sinh(Cm^{-1/2})-Cm^{-1/2})$。由引理 4.3(b)，$\hat e\in\mathcal T^0_\infty(\{0,\pi\})$，$\hat e^0=\frac{C^2}2+\mathcal S^{-1}_\infty$，$\hat e^\pi\in\mathcal S^{-1/2}_\infty$。逐项：$\Phi(\alpha,\alpha)=O(1)$；引理 6.1(b) 中 $\chi=(e^{i\pi}-1)(1-e^{-2i\pi})=0$，故 $\Phi(\alpha,\delta)=\mathrm{Re}(Ce^{i\pi m}\beta(m))$，$\beta\in\mathcal S^{1/2}_\infty$，为 $O(\sqrt m)$；$\Phi(\delta,\alpha)=O(\sqrt m)$；直接计算
$$
\Phi(\delta,\delta)_m=-C^2\bigl[\sqrt{m(m+1)}+m+(m-1)+\sqrt{(m-1)(m-2)}\bigr]=-4C^2m+2C^2+O(m^{-1});
\tag{34}
$$
由引理 6.1(d) 的 $\nu\in\{0,\pi\}$ 情形，$\Phi(\alpha,\hat e)=O(1)$；$\Phi(\hat e,\alpha)=O(m^{-1/2})$；$\Phi(\delta,\hat e)=O(1)$；$\Phi(\hat e,\delta)=\hat e_m(\Delta\delta_m-\Delta\delta_{m-2})+(\hat e_m-\hat e_{m-1})\Delta\delta_{m-2}=O(1)$（$\Delta\delta_m-\Delta\delta_{m-2}=O(m^{-1/2})$，$\hat e_m-\hat e_{m-1}=O(m^{-1/2})$）；$\Phi(\hat e,\hat e)=O(1)$。故 $\mathcal Q(a)_m=-4C^2m+O(\sqrt m)$，由 (6)，$Q_j=\frac\kappa2(2j+r)+c-4C^2(2j+r)+O(\sqrt j)=(\kappa-8C^2)j+O(\sqrt j)$。
(c) $\kappa-8C^2=8(2\pi\lambda^2-C^2)<0$，故存在 $j_1$ 使 $j\ge j_1$ 时 $Q_j<0$。取 $z=0$，令 $u_{j_1-1}=u_{j_1}=1$，用 (5) 向两侧延拓（$A_j>0$）。则 $y_{j_1-1}=0$，归纳地 $y_j=y_{j-1}-Q_jx_j>y_{j-1}\ge0$、$x_{j+1}=x_j+y_j/A_j\ge x_j\ge1$。这个解不在 $\ell^2$，由推论 7.1′，$\mathrm{def}(T^r)=(0,0)$。
(d) 令 $\kappa':=\kappa-8C^2>0$，$s'_j:=2\sqrt{\kappa'}j^{3/2}$，$\varepsilon'_j:=\frac{\sqrt{\kappa'}}2j^{-1/2}$，按 §6.2 作标度。在链变量中，$(-1)^{m_j}=(-1)^r$，(b) 中各项都是 $m_j$ 的光滑函数（乘以常数 $(-1)^r$），由引理 4.3(b)、4.5 为光滑符号，故 $Q_j-\kappa'j\in\mathcal S^{1/2}_1$；$A_j=\alpha_{m_j}\alpha_{m_j+1}\exp\bigl(C(-1)^r(m_j^{-1/2}-(m_j+1)^{-1/2})\bigr)=4j^2(1+\mathcal S^{-1}_\infty)$。于是标度矩阵为 $I+\varepsilon'_jG_j+E_j+R_j$，$G_j=N_{1+\varrho'_j}$，$\varrho'_j:=(Q_j-\kappa'j)/(\kappa'j)\in\mathcal S^{-1/2}_1$，$E\in\mathcal S^{-1}_1$，$R\in\ell^1$，$\det=(1-1/j)^{3/2}$。定理 A 以 $B=0$、$k_\infty=1$、$u=0$、$\beta=\frac34$ 适用。$\square$

**注 7.3。** 命题 7.2(d) 的有效刚度是 $1-8C^2/\kappa$，而非定理 B 中的 $1$：$\Omega=\pi$ 时 $P^{\rm lead}\equiv0$（$\sin\Omega=0$），没有快振荡剪切，也就没有 Kapitza 项；同时 $\Phi(\delta,\delta)$ 中通常振荡的 $\pm2\Omega$ 分量在链变量里变为均值，把一阶均值移位从 $-2C^2\sin^2\frac\Omega2\,m$ 加倍为 $-4C^2m$。当 $\Omega\to\pi$（$\Omega\ne\pi$）时定理 B 仍给 $k_\infty=1$；有效刚度在 $\Omega=\pi$ 处不连续，这是共振现象。$\Omega\in\{\frac\pi2,\frac{3\pi}2\}$ 时 $\Pi^2$ 与 $q^{\delta\delta}$ 产生依赖相位的额外均值，定理 B 不覆盖这一情形。按复核意见 O2R-08（作者核对了首项）：$\Omega=\frac\pi2$ 时 $\theta=\pi$，$\Pi_j=-\frac B2(-1)^j\cos\psi$，$\Pi^2$ 为常数 $\frac{B^2}4\cos^2\psi=\frac{2C^2}\kappa(1+(-1)^r\sin2\varphi)$；$q^{\delta\delta}$ 在链变量中为零频，以 $\kappa j$ 归一后均值首项为 $-\frac{2C^2}\kappa(-1)^r\sin2\varphi$；一阶均值为 $-\frac{2C^2}\kappa$。三者之和为零，刚度仍为 1（复核人数值 $k=1.0000$）。定理 A 的证明在 $\theta\notin2\pi\mathbb Z$ 时只在 $\langle\Pi^2_{j+1}\rangle=\varpi^2/2$ 一处用到 $\theta\notin\pi\mathbb Z$，把它换成 $\langle\Pi^2_{j+1}\rangle$ 并在引理 6.2 中计入 $q^{\delta\delta}$ 的零频项，即可望把非共振条件放宽为 $\Omega\notin\pi\mathbb Z$。本文件不把这一推广写成定理，留作后续候选。

## 8. 推论

### 8.1 代理链

**推论 8.1。** 设 $|C|<\sqrt2$，$\varphi\in\mathbb R$，$4\Omega\notin2\pi\mathbb Z$，$a_m:=\alpha_m+C\sqrt m\cos(\Omega m+\varphi)$。则对一切 $\lambda>0$，两条链的一切解为 $O(j^{-3/4})$，两条链都是极限圆。特别地，A-DEFICIENCY-NOT-PREASYMPTOTIC 的代理链（$\Omega=\Omega_2=4\arctan2-\pi$，$\varphi=0$，$C=0.335,0.670$）是极限圆。

*证明。* $\alpha_m\ge m+\frac12$，$\min_{m\ge0}(m+\frac12)/\sqrt m=\sqrt2$，故 $a_m>0$。取 $e=t=0$、$\eta=0$，用定理 B。$4\Omega_2\notin2\pi\mathbb Z$：$1.1071<\arctan2<1.1072$，故 $4\Omega_2=16\arctan2-4\pi\in(5.146,5.150)\subset(0,2\pi)$。$\square$

这把 A-DEFICIENCY-NOT-PREASYMPTOTIC 对代理链的数值保护结论升为代理链本身的定理（一切 $\lambda>0$、一切 $|C|<\sqrt2$，不只是两个振幅与有限窗口）；该记录 LIMIT 栏所说「代理链不是真链」仍然成立，本推论对真链不作结论。

### 8.2 实际 P={2}、σ=1/2 的条件式

**输入 (S)（结构化共振律；本地命名，未证）。** 实际 $a_m:=a_m(\{2\},\tfrac12)$ 满足：存在 $C,\varphi\in\mathbb R$ 与 $\Omega$（$4\Omega\notin2\pi\mathbb Z$），使对每个 $\eta>0$ 存在 $m_0(\eta)$ 与实序列分解 $a_m-\alpha_m-C\sqrt m\cos(\Omega m+\varphi)=e^{\rm str}_m+e^{\rm sm}_m+t_m$（$m\ge m_0(\eta)$），其中 $e^{\rm str}\in\mathcal T^0_3$（有限频率集），$\sup|e^{\rm sm}|\le\eta$，$t$ 有界且 $\sum m^{-1/2}|t_m|<\infty$；分解随 $\eta$ 变。（强形式 (S$_0$)：某个分解可取 $e^{\rm sm}=0$。）

**推论 8.2（THM-COND，输入 (S)）。** 在 (S) 下，对一切 $\lambda>0$，实际原有限支撑极小算子 $T_0$（$W=-J_{1/2}^2+\rho^2N+cI$，$\mathcal P=\{2\}$）的亏指数为 $(2,2)$，两条 Fourier 子扇区链各为 $(1,1)$；(5) 的一切解为 $O(j^{-3/4+\tau'})$（任意 $\tau'>0$；在 (S$_0$) 下为 $O(j^{-3/4})$）。

*证明。* 引理 3.1 适用。对给定 $\lambda$，取 $\eta>0$ 使 $c_*\eta<\min(\frac14,\frac{\tau'}2)$（$c_*$ 由 (20)，只依赖 $C$、$\lambda$），再用定理 B。$\square$

**与已有记录的关系。** (S) 推出 A-JACOBI-RESONANCE concl 的单素数形式（频率与振幅不限定，余项 $O(1)$）；反之不然：「$+O(1)$」不含结构，而定理 B 的证明在 $O(j^{-1})$ 层面用到结构（无结构的 $O(\eta/j)$ 项只允许小 $\eta$）。另一方面，该记录 note (d)（`NUM`）登记的余项形状是：$O(1)$ 部分为二次谐波 $B_2\cos(2\Omega_2n+\psi_2)$，其余 $O(n^{-1/2})$。这一形状补上常数项与 $\Omega_2$ 处的 $O(1)$ 谱线后若成立，则 (S) 成立：有限频率部分进 $e^{\rm str}$，满足 $|\varsigma_m|\le Km^{-1/2}$ 的无结构尾在 $m\ge m_0(\eta)=(K/\eta)^2$ 上进 $e^{\rm sm}$（一般不满足 (S$_0$)）。所以 (S) 离 A 路线已测结构比离 concl 更近。UNVER-RESONANCE-LAST-STEP 的 (a)(b)(c) 只给 concl 的「$+O(1)$」形式；(S) 另需余项的结构化展开（第二阶共振律）。

**结构不是可省的技术条件（`NUM`，复核意见 O2R-10，作者独立复现）。** 取 $\lambda=0.5$、$C\in\{0,1.5\}$（主线相位 $0.3$）、$e_m=\frac A2(-1)^m\cos(2\sqrt\kappa\sqrt{m/2})$。$e$ 有界，$\sup|e|=A/2$，它与慢 WKB 相位 $\Theta_j\approx\sqrt\kappa\sqrt j$ 的二倍共振；其振幅 $\cos(2\sqrt\kappa\sqrt{m/2})$ 的差分为 $O(m^{-1/2})$，不是符号，所以它不是 (S) 中的有限频率结构项，在定理 B 里只能作为 $e^{\rm sm}$，而此时 $\eta=A/2$ 不小。两条链上 $|u_j|j^{3/4}$ 的包络漂移指数在 $A=0.5,1,2,3$ 时为 $0.11\sim0.12$、$0.247\sim0.249$、$0.499\sim0.500$、$0.749\sim0.750$，即约 $A/4=\sup|e|/2$；$A=2$ 时 $\sum|u|^2$ 按 $j^{1/2}$ 增长（极限点迹象），$C=0$ 时亦然；$A=1$ 时按对数增长（临界）。脚本 `route-c/evidence/route-c-o2-averaging-resonant-remainder-check.py`。所以 (S) 中的结构不是可省的技术条件，定理 B 中 $c_*\eta$ 的损失在线性阶上真实存在（实测系数约 $1/2$，$c_*\ge8$ 偏保守）。$C=0$ 的例子满足 §8.3 的 (I)，给出「$a_m-\alpha_m=O(1)$ 而链为极限点」的数值迹象；把它升为定理需要慢相位共振版本的定理 A，本文件不做。A-JACOBI-RESONANCE 预言的 $\Omega=\Omega_2$ 满足 $4\Omega_2\notin2\pi\mathbb Z$（推论 8.1 的证明）。

**与 J2 的相容性（附注，严格）。** 若 (S) 成立，且某个分解满足：$\langle e^{\rm str}\rangle$（变量 $m$ 的频率 $0$ 系数）收敛到 $\bar e$，$\sum_me^{\rm sm}_m/m$ 收敛（例如 (S$_0$)，或 $e^{\rm sm}_m=O(m^{-\upsilon_0})$，$\upsilon_0>0$），则 C-PRIME2-INVERSE-GRAM-LIMIT 推出 $\bar e=C^2/4$。理由：$d_n\to d_\infty\in(0,\infty)$ 且 $a_n/\alpha_n=\sqrt{d_n/d_{n+1}}$，故 $\sum_m\log(a_m/\alpha_m)$ 收敛；另一方面
$\log(a_m/\alpha_m)=Cm^{-1/2}\cos(\Omega m+\varphi)+\bigl(e^{\rm str}_m+e^{\rm sm}_m-\frac{C^2}2\cos^2(\Omega m+\varphi)\bigr)/m+O(m^{-3/2})+O(|t_m|/m)$，其中振荡部分（频率 $\pm\Omega$、$\pm2\Omega$ 及 $F\setminus\{0\}$，均 $\ne0$）的级数由引理 4.4 的分部求和收敛，$\sum|t_m|/m<\infty$，$\sum e^{\rm sm}_m/m$ 按前提收敛，于是 $\sum_m(\langle e^{\rm str}\rangle_m-\frac{C^2}4)/m$ 收敛，迫使 $\bar e=\frac{C^2}4$。数值（`NUM`）：常数项在各拟合设计下稳定于 $0.1059\sim0.1065$；$C^2/4$ 随设计为 $0.106\sim0.112$，相对常数项最大差约 $6\%$，与 UNVER-C2-CONSTANT-SPLIT 的设计分歧同源。若接受严格关系 $\bar e=C^2/4$，数据倾向只含 $\sqrt n$ 列设计的 $C\approx0.651$。去掉常数项时残差 rms 由 $0.0136$ 升至 $0.107$（`route-c/evidence/route-c-o2-averaging-fit-designs.py`，复核人独立拟合一致），数值与此一致。由本附注，note (d) 的字面式（$\bar e=0$）在 (S) 型前提下与 C-PRIME2-INVERSE-GRAM-LIMIT 不相容。这登记为 A 路线记录的勘误线索，留 Z1 处理，本次记录不改语料。

### 8.3 路线 O-C 的阻断

**推论 8.3。** 记信息 (I)：$a_m>0$，$b_m=0$；$a_m/\alpha_m=1+O(m^{-1/2})$；$\sum\log(a_m/\alpha_m)$ 收敛（等价地 $d_n:=\prod_{k<n}(\alpha_k/a_k)^2\to d_\infty\in(0,\infty)$）；另外 $|d_n-d_\infty|=O(n^{-1/2})$；把 $a_m/\alpha_m$ 作为 σ 无关因子时 σ 响应为零。(I) 不含显式速率常数或阈值。则对每个 $\lambda>0$：
(i) 存在满足 (I) 的序列使两条链都是极限点（命题 7.2，$C^2>2\pi\lambda^2$）；
(ii) 存在满足 (I) 的序列使两条链都是极限圆：$a_m=\alpha_m$；或 $a_m=\alpha_m\exp(Cm^{-1/2}\cos(\Omega m+\varphi))$（任意 $C$，$4\Omega\notin2\pi\mathbb Z$）。
故任何只从 (I) 出发、与 $\mathcal P=\varnothing$ 比较的论证都不能判定 O2 的亏指数。

*证明。* (i) 见命题 7.2(a)(c)。(ii) 第一例为 S-HERMITE-DEFICIENCY／CM22-L1.1（亦为定理 B 的 $C=0$ 情形）。第二例：$\log(a_m/\alpha_m)=x_m:=Cm^{-1/2}\cos(\Omega m+\varphi)$，级数由分部求和收敛，余项 $O(n^{-1/2})$；$a_m=\alpha_m+\alpha_mx_m+\alpha_m\frac{x_m^2}2+\alpha_m\frac{x_m^3}6+t_m$，$|t_m|\le K\alpha_m|x_m|^4=O(m^{-1})$，$\sum m^{-1/2}|t_m|<\infty$；$\alpha_mx_m=\delta_m+C\cos(\Omega m+\varphi)m^{-1/2}(\alpha_m-m)$；令 $e^{\rm str}:=(\alpha_mx_m-\delta_m)+\alpha_mx_m^2/2+\alpha_mx_m^3/6\in\mathcal T^0_\infty$（频率 $0,\pm\Omega,\pm2\Omega,\pm3\Omega$；定理 B 对 $F$ 无限制）。取 $a_0:=\alpha_0$；$a_m>0$ 由指数形式自动成立。$|e^x-1-x-\frac{x^2}2-\frac{x^3}6|\le\frac{x^4}{24}e^{|x|}$ 给出 $t$ 的界。定理 B 以 $\eta=0$ 适用。$\square$

对实际链，J1–J3 的正式结论在 $\sigma=\frac12$ 处给出的定性渐近信息不超过 (I) 中「比值趋 1、$d_n$ 收敛到正极限（阶梯 $b_n\to0$，速率未定）、响应趋零」；(I) 中 $O(m^{-1/2})$ 的比值速率甚至不是这些记录给出的。这些记录另含全 $n$ 一致界（如 $d_n\ge(1+\theta_{\rm J})^{-1}$、导数界 $A_*^{\rm J}$、常数 $C_\rho^{\rm J}$、阈值 $N_k^{\rm J}$；上标 J 表示 C-PRIME2 记录中的常数，与正文同名记号无关）。其中下界可通过修改有限多个 $a_m$ 满足（这把 $d_n$ 整体乘以常数）；σ 无关因子的 σ 导数为零；由引理 7.1 与推论 7.1′，亏指数只依赖链方程的尾部各行，修改有限项不改变它。可计算阶梯 $b_n$ 的显式速率不在 (I) 中。故 audit_six（O-C 经 J2 的逆 Gram／响应极限）在不增加显式速率与振荡结构信息的前提下被严格阻断。若将来得到显式速率与常数（例如 $|a_n/\alpha_n-1|\le Bn^{-1/2}$），交错例需要 $C>\sqrt{2\pi}\lambda$，可能在大 $\lambda$ 处被排除，届时需改用 §8.2 那类 $O(1)$ 余项的例子（目前只有 `NUM`）。这不排除使用 Gram 结构本身更多信息的比较论证。

## 9. 数值对照（`NUM`，不承担结论）

脚本 `route-c/evidence/route-c-o2-averaging-check.py`，输出 `route-c/evidence/route-c-o2-averaging-check.out.txt`；[U] 行另见 `route-c/evidence/route-c-o2-averaging-resonant-remainder-check.py` 与其输出，[F] 行的拟合设计另见 `route-c/evidence/route-c-o2-averaging-fit-designs.py` 与其输出。证据脚本与输出沿用处置前的记号：K 即正文的 $\varpi$，rho 即 $\varrho$（与 $\rho^2$ 无关）。[A] 组代理链的相位取 $\varphi=0.3$（推论 8.1 引用的记录代理链取 $\varphi=0$，复核人另算 $\varphi=0$ 亦得 $k=1.0000$）。链方程用 §6.2 的 $(x,y)$ 一阶形式在双精度下推进到 $j=10^6$，$z=0$，初值 $x_1=1$、$y_0=0$。$k_{\rm meas}$ 由区间内 $u_j$ 的变号数与 $k=1$ 时的预言转角 $\sqrt\kappa(\sqrt{j_2}-\sqrt{j_1})/\pi$ 之比的平方得到。

| 组 | 对象 | 一阶平均预言 | 实测 | 判读 |
|---|---|---|---|---|
| [S] | (10)(11)(12)(28)(31)、$\det G'=k$ 与 $\mathrm{tr}\,G'=0$、$\chi$、$\Phi(Z,\bar Z)$ 首项 | — | sympy 全部为真 | 代数恒等式核对；(13) 由第 0 步的 $\langle\Pi\rangle=0$、$\langle\Pi^2\rangle=\varpi^2/2$ 与 (12) 推出，复核人另行核验 |
| [K] | $Q_j-\kappa j-P^{\rm lead}$ 的斜率 | $-4C^2\sin^2\frac\Omega2$：$-0.6084$、$-5.7600$、$-3.1770$ | $-0.601\sim-0.612$、$-5.70\sim-5.76$、$-3.175\sim-3.178$ | 引理 6.1(c)、6.2 的均值移位；$\max\lvert \hat\pi\rvert =\lvert B\rvert $ |
| [A] 阳性对照 | 阿基米德 $C=0$，$\lambda=1,0.2$ | $k=1$ | 包络指数 $-0.751\sim-0.753$（$[10^5,10^6]$），$k_{\rm meas}=1.00$，$\sum\lvert u\rvert ^2$ 收敛 | 与 S-HERMITE-DEFICIENCY 一致 |
| [A] 关键检验 | 代理链 $\Omega=\Omega_2$、相位 $\varphi=0.3$，$\lambda=0.2$，$C=2,5$（$m<\lfloor4C^2\rfloor+2$ 处取 $\alpha_m$ 以保正性） | $k=-1.865$、$-16.905$（预言双曲、极限点） | 包络指数 $-0.753\sim-0.758$（$[10^5,10^6]$），$k_{\rm meas}=0.996\sim1.003$（$[10^5,10^6]$），$\sum\lvert u\rvert ^2$ 收敛 | 一阶预言被否定；Kapitza 抵消（$k_\infty=1$）与实测一致 |
| [A] | 指数型代理链（推论 8.3(ii)），$\lambda=0.2$，$C=2$ | — | 包络 $-0.754$，$k_{\rm meas}\approx1$ | 极限圆 |
| [U] 无结构余项对照 | $\lambda=0.5$，$C=0,1.5$，$e_m=\frac A2(-1)^m\cos(2\sqrt\kappa\sqrt{m/2})$ | 定理 B 只允许小 $\eta=A/2$ | 包络漂移约 $A/4$；$A=2$ 时 $\sum\lvert u\rvert ^2\propto j^{1/2}$ | §8.2：结构不可省（`route-c/evidence/route-c-o2-averaging-resonant-remainder-check.py`） |
| [P] 共振对照 | 交错链 $\lambda=1$，$C=1,2$ | $1-8C^2/\kappa=0.8408$、$0.3634$ | $Q_j/(\kappa j)$ 尾均值 $0.8408$、$0.3633\sim0.3635$；$k_{\rm meas}=0.839\sim0.843$、$0.363\sim0.364$ | 命题 7.2(b)(d) |
| [P] | 交错链 $\lambda=1$，$C=3$（$C^2>2\pi$） | $1-8C^2/\kappa=-0.432$ | $\lvert u\rvert $ 在 $j=10^4$ 达 $10^{200}$，约 $j\approx2.2\times10^4$ 溢出 | 命题 7.2(c) 的极限点 |
| [F] | 实际 $a_n(\{2\},\frac12)$，$n<1000$（A 路线缓存） | — | 主线加常数加 $O(1)$ 谱线 $\{\Omega_2,2\Omega_2\}$ 在 $[500,1000)$ 的残差 rms $0.0136$（最大 $0.053$）；改用两条随机频率时 rms 中位数 $0.296$；再加 $\Omega_4,\Omega_8,3\Omega_2$ 不降低残差；常数项 $0.106$，$C^2/4=0.106\sim0.112$（含三幂设计）；去掉常数项时 rms 升至 $0.107$（`route-c/evidence/route-c-o2-averaging-fit-designs.py`） | 与 (S) 的有限频率形式及 §8.2 的 J2 相容性附注一致；窗口短，只是 `NUM` |

## 10. 障碍记录（替代路线库 §8 模板）

- **原目标及精确量词。** 实际 $\mathcal P=\{2\}$、$\sigma=\frac12$、给定 $\lambda>0$：$W=-J^2+\rho^2N+cI$ 在 $c_{00}$ 上的闭包 $T_0$ 沿两条 Fourier 子扇区链的亏指数。
- **断点位置与目前最强的严格结论。** 无条件：引理 3.1（每链 $(0,0)$ 或 $(1,1)$，$T_0$ 为两者之和）；定理 B（满足 (H1)–(H4) 的一切序列两链极限圆）；命题 7.2（共振时可为极限点）；推论 8.3（渐近信息 (I) 不决定亏指数）。条件：(S) ⟹ $(2,2)$。断点：(S)。
- **障碍类型及证据强度。** 条件式；(S) 的证据为数值（§9 [F]，$n<1000$；A-JACOBI-RESONANCE 的 $n\le2000$ 数值）与 A 路线的 `CONJ`／`OPEN` 结构。
- **路线 audit_three（选择）。** 关键引理：定理 A、引理 6.1–6.3；输入 (S)；损失：非共振条件、无结构余项的指数损失 $c_*\eta$；不换对象；已完成到条件式；下一步：(S)。
- **路线 audit_six（O-C 经 J1–J3）。** 与 audit_three 的机制差异：比较而非渐近积分；已被推论 8.3 严格阻断（限于不含显式速率与常数的定性渐近信息）；加入显式速率与常数，或加入 Gram 结构的振荡信息后，须重新评估（前一种情形目前只有 §8.2 的 `NUM` 迹象，后一种等于证明 (S) 的一部分）。
- **路线 audit_eight／audit_nine（O-D）。** Weyl 圆化归 audit_three；边界三元组在 $\mathcal P=\{2\}$ 没有已知的微分实现（本文件不证明其不存在），用半局部 prolate 取边界数据是循环的。排除理由见 §2。
- **本次记录选择继续的路线与依据。** audit_three：唯一能给出不依赖目标链亏指数信息的严格定理的路线；audit_two 的数值反例说明二阶项必需。
- **本次记录实际完成的证明或反证及其文件位置。** 本文件 §3–§8。
- **尚未解决的最小断点。** (S)：对每个 $\eta>0$，实际 $a_m(\{2\},\frac12)-\alpha_m-C\sqrt m\cos(\Omega m+\varphi)$ 在尾部可分解为有限频率三角符号列、上确界不超过 $\eta$ 的实序列与有界带权可和列（$\sum m^{-1/2}|t_m|<\infty$）之和。可分为 (S1) $\sqrt m$ 主线：UNVER-RESONANCE-LAST-STEP (a)(b)(c)；(S2) 把 A-JACOBI-RESONANCE note (d) 所测的二次谐波、J2 强制的常数 $C^2/4$、$\Omega_2$ 处的 $O(1)$ 谱线与 $O(n^{-1/2})$ 小尾一起升为定理。推进路线在 A 路线的 Gram／Bargmann 结构（A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY）与 J2 的逆 Gram 表示。
- **原目标是否结清。** 否。O2 保持 `partially_proved`；原 prolate 目标仍为 `partially_resolved`；正式 audit_twenty_seven `OPEN`。
- **建议下一项研究任务及可直接发送的提示词。** 按用户决定，下一项研究开展 O3（一般有限 $\mathcal P$、$\sigma>0$）；历史任务原文已导出本地；数学问题及当时处置见处置文件 §5。O2 的断点 (S) 保留在进度台账，O2 保持 `partially_proved`。

## 11. 独立复核及处置

完整独立对抗复核（第 1 位代理，专属只读工作区）：PASS；BLOCKER 0／MAJOR 0／MINOR 14（O2R-01–O2R-14，其中 O2R-06、O2R-08、O2R-10 为可选增强），均已处置；原报告 `route-c/reviews/route-c-o2-averaging-adversarial-review.md`（sha256 43fb90f883016731c66dc186276c27a4a0a18ea734ae27b81d20b577970e61a0，按字节保存）；逐条处置见 `route-c/reviews/route-c-o2-averaging-review-disposition.md`。作者自查 SF-01（(S) 的量词顺序）与 O2R-09(1) 相同，一并处置。处置改动表述、承载、记号与数值说明，加入不承重的注 4.2′、注 7.3 的补充与 §8.2 的数值段。定理 A、B、命题 7.2 与推论 8.1、8.3 的陈述与证明不变（记号改名除外）；推论 8.2 的输入 (S) 按 O2R-09 更正了量词与实性，J2 相容性附注的前提放宽，引理 6.3(ii) 逐项写明各界，均不改变结论。

最终独立增量复核（第 2 位代理，专属只读快照）：PASS; BLOCKER 0 / MAJOR 0 / MINOR 9 (O2I-01..O2I-09) + 2 info, all disposed textually after the review: §10 audit_six/audit_eight-audit_nine scope and wording, quantifiers in navigation and O3 prompt, progress-ledger sync, stored fit-design evidence and §9 [F] sync, summary of non-rename changes, preincremental self-hash note, excerpts and refs, notation collisions and table bars; the reviewer judged no further incremental review necessary; no further mathematical change；原报告 `route-c/reviews/route-c-o2-averaging-incremental-review.md`（sha256 38cc335843ef29c7d2c8f91b59f09a9ec7809c2a296172b73998e5b71d86bcd6，按字节保存）。
