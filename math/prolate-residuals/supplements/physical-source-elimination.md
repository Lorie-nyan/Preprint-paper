# 原薄层强纠正的逆前消元与源预算




完整证明与必要作者自查已完成，状态为 `proved_pending_review`、`proof_completion: complete`、`audit_status: author_self_checked`；辅助作者参与证明构造，不属于独立数学复核。[版本记录](../reviews/source-review-provenance.json)与[作者自查](../reviews/source-review-provenance.json)记录实际贡献、来源和边界。



## A. 原强纠正的显式、逆前消元

### A.1 对象与精确陈述

保持原完整偶算子 $A$、原普通单位 $0/4$ 候选 $b=q/\|q\|_2$、$a=\log\lambda$、$c=2\pi\lambda^2$、$r=(A-\rho)b$、$R=\|r\|_2$、$M=C_{\rm RB}\lambda^{29/6}e^{-c}$。以下 $E$ 是 H-GAP1 下的真实完整单偶底，允许 $E<0$。令 $Q=I-|b\rangle\langle b|$、$\mathcal D=(A-E)_{b^\perp}$，按原限制闭型实现。

唯一残差 TeX 的 `sharp:normalized-input`、`corr:source-and-correction`、`corr:uncentered-identity` 给实际对象

$$
 \gamma_{\rm src}=\alpha/\beta_{\rm src},\qquad
 \beta_b=\beta_{\rm src}/\|q\|_2,
$$

$$
 d=P_+A h_{p^\flat_\lambda}
        +\gamma_{\rm src}P_+A h_{j_\lambda},\quad
 Y=P_+\mathcal X\mathcal S_\lambda r_\lambda,
 \quad Ab=\beta_b(Y+d).
$$

这里 $Y$ 包括原阿基米德外作用、全部外部素数幂和两个带原负号的外部极点；$r_\lambda$ 内部也保留 $p^\flat,j$ 两个原源纠正。定义**已知强向量**


$$
 \delta=\beta_bP_+(h_{p^\flat_\lambda}
                         +\gamma_{\rm src}h_{j_\lambda}),
 \quad \eta=\langle b,\delta\rangle,
 \quad \gamma_0=1-\eta,
 \quad \zeta=\gamma_0^{-1}Q\delta.
$$

$A\delta=\beta_bd$，且 $b-\delta=P_+h_{v^\flat}/\|q\|_2$ 是实际完成两个端点／原点纠正后的源像；
$\gamma_0=\langle b,b-\delta\rangle$，不是新归一化或未知底重叠。

对全部充分大实参数，$\gamma_0\ge1/2$、$\zeta\in D(\mathcal D)$，并且


$$
 \boxed{r-\mathcal D\zeta
 =g_{\rm ext}:=\gamma_0^{-1}
      \{\beta_bQY+E Q\delta\}.}
$$

以下实际薄层估计本身不需要 Quasi-RH：


$$
 \|\delta\|_2+\|\zeta\|_2
       \le C\beta_b\lambda^{-3/2}\sqrt a,
 \quad
 \|\delta\|_B+\|\zeta\|_B
       \le C\beta_b\lambda^{-3/2}a,
$$

固定 $\varepsilon=1/1024$。再使用 audit_four 的 000007（因此使用用户允许的 Quasi-RH），得到


$$
 \frac{\|\zeta\|_2}{R}
       \le C\lambda^{-\varepsilon/4}a^{-1},\qquad
 \frac{\|\zeta\|_B}{R}
       \le C\lambda^{-\varepsilon/4}a^{-1/2}.
$$

在原 Sonin 迹空间 $\mathcal T_b=(\mathcal Q_a^+\cap b^\perp,B)$ 上，仍用原 $C_b\ge0,j_b,\ell=j_b^*(r/R)$。令

$$
 \ell_{\rm ext}=j_b^*(g_{\rm ext}/R).
$$

则完整强方程与定义给


$$
 \boxed{\ell-\ell_{\rm ext}=R^{-1}C_b\zeta.}
$$

对任意 $0<h<1$，令 $F_h=\mathbf1_{[0,h)}(C_b)$、$F_h^+=\mathbf1_{(0,h)}(C_b)$。无论有无零模，


$$
 \|F_h(\ell-\ell_{\rm ext})\|_B
 \le C h\lambda^{-\varepsilon/4}a^{-1/2},
$$


$$
 \left\|M j_b C_b^{-1}F_h^+
                (\ell-\ell_{\rm ext})\right\|_2
 \le C M\lambda^{-\varepsilon/4}a^{-1/2}.
$$


在原可见分支上，完整普通输出还满足


$$
 \left\|M\mathcal D^{-1}(r/R)
       -\frac M R\mathcal D^{-1}g_{\rm ext}\right\|_2
 =\frac M R\|\zeta\|_2
 \le C M\lambda^{-\varepsilon/4}a^{-1}.
$$

### A.2 完整证明

原 TeX 的 `corr:layers` 给互不相交薄层。将 $u=me^x$ 代入，各层平方积分为

$$
 \int|h_m(x)|^2dx
 =\frac1m\int_{[\lambda-\lambda^{-3},\lambda]
                   \cap[m/\lambda,m\lambda]}|p(u)|^2du.
$$

由 `corr:source-square`，全和至多


$$
 \frac4{63}\lambda^{-3}\sum_{m<\lambda^2}\frac1m
 \le C\lambda^{-3}a.
$$

偶化不增普通范数。原 `corr:archimedean` 给

$$
\|A_{\infty,\lambda}h_{p^\flat}\|_2
\le C\lambda^{-3/2}a^{3/2}.
$$

完整窗边原子已包含其中。固定 Sonin 参考的强实现是

$$
\mathfrak B_a=A_{\infty,\lambda}+P_a(h*\widetilde{\cdot}),
$$

后项普通范数至多 $\|h\|_1$。因此


$$
 \|\mathfrak B_aP_+h_{p^\flat}\|_2
       \le C\lambda^{-3/2}a^{3/2},\qquad
 B[P_+h_{p^\flat}]
       \le C\lambda^{-3}a^2.
$$

这里使用普通 Cauchy–Schwarz 估计
$B[u]=\langle u,\mathfrak B_a u\rangle$，没有假设完整 $A$ 正性。

原 `eq:fixed-image-norms`、`eq:fixed-image-bv` 以及固定纠正强作用证明给


$$
 \|P_+h_j\|_2\le4\sqrt\lambda,
 \quad \|A_{\infty,\lambda}P_+h_j\|_2\le C\lambda^{3/2},
 \quad \|P_+h_j\|_B\le C\lambda.
$$

上述强域资格来自 `lem:strong-domain`、`eq:reflection` 与原层引理，不能只凭普通范数替代。乘上原
$\lvert\gamma_{\rm src}\rvert\le C\lambda^{9/2}e^{-c}$

$$
|\eta|\le\|\delta\|_2\to0,
$$


$$
 R\ge c_1\beta_b\lambda^{-3/2}a^{3/2}
                         \lambda^{\varepsilon/4}
$$


为核对符号，先写**未省略投影反馈**的恒等式


$$
 \mathcal D(Q\delta)
 =Q(A-E)(\delta-\eta b)
 =\beta_bQd-EQ\delta-\eta r.
$$

由于 $\gamma_0+\eta=1$ 且 $r=\beta_bQ(Y+d)$，

$$
 \gamma_0r-\mathcal D(Q\delta)
 =r-\beta_bQd+EQ\delta
 =\beta_bQY+EQ\delta.
$$


$$
B(u,C_b\zeta)=\langle u,\mathcal D\zeta\rangle
$$


$$
 Mj_bC_b^{-1}F_h^+(\ell-\ell_{\rm ext})
      =\frac M Rj_bF_h^+\zeta.
$$


### A.3 核、临界输入和未解决项

算子 $\mathcal D,C_b$ 未变，故全部原独立零模原样保留；特别地

$$
 \mathbf1_{\{0\}}(C_b)\ell
 =\mathbf1_{\{0\}}(C_b)\ell_{\rm ext}=0.
$$


$$
 \|F_h\ell_{\rm ext}\|_B
 \le C a^{-1/2}
       +C M\lambda^{-\varepsilon/4}a^{-3/4}.
$$


不得删除 $E Q\delta$。仅凭旧粗界 $|E|\le C\lambda$，该项除以 $R$ 后甚至只得 $O(\lambda^{1-\varepsilon/4}/a)$，不能称为小源，更不能估计其未知逆后作用。也不能称



## 定向阅读与作者自查

本次记录亲读并实际使用原 TeX 的 `eq:reflection`、`sharp:normalized-input`、`corr:source-and-correction`、`corr:uncentered-identity`、`corr:four-channels`、`prop:fixed-corrections`、`eq:fixed-image-norms`、`eq:fixed-image-bv`、`corr:layers`、`corr:source-square`、`corr:archimedean` 的陈述和证明；同版本 audit_three 固定参考、原完整 C_b、核与逆响应证明继承；audit_four 000007 的实际幂下界、000009 原普通投影在 B 中的稳定界及 000010 临界定义已定向核对。


## B. 辅助输入：真实参考的第一、第二逆矩及实际谱尺度

本节是同一原源的辅助定量输入，不另计主要命题，不宣称改善原临界逆界。

### B.1 陈述

此部分不需要 H-GAP1；采用 audit_four 的实际残差幂下界时使用 Quasi-RH。令 $f=r/R$，仍是原普通单位向量 $f\perp b$。令 $\mathfrak B_{a,b}$ 是 $B$ 在普通 $b^\perp$ 上限制闭型的正自伴实现。

它的实际逆向量正是原迹源的普通像：

$$
 u:=\mathfrak B_{a,b}^{-1}f=j_b\ell.
$$

存在固定 $0<c_*,C_*<\infty$，使全部充分大的实参数上


$$
 \boxed{
  \frac{c_*}{a}\le\langle f,\mathfrak B_{a,b}^{-1}f\rangle
      =\|\ell\|_B^2\le\frac{C_*}{a},\qquad
  \frac{c_*}{a}\le\|\mathfrak B_{a,b}^{-1}f\|_2
      \le\frac{C_*}{a}.}
$$

换言之，**同一个实际单位源**的真实参考第一逆矩为 $\asymp a^{-1}$，第二逆矩为 $\asymp a^{-2}$。旧 000008 只给第一逆矩的 $O(a^{-1})$ 上界；用统一参考下界再转普通只能给第二逆矩 $O(a^{-1})$。这里第二逆矩有真正的一阶改善。

记 $\nu_\lambda$ 是 $\mathfrak B_{a,b}$ 对 $f$ 的概率谱测度。另有


$$
 \int s\,d\nu_\lambda(s)=B[f]\le C_*a.
$$

从而任意固定 $\eta>0$，存在事先固定 $0<c_\eta<C_\eta<\infty$，使共同最终范围内


$$
 \boxed{\nu_\lambda([c_\eta a,C_\eta a])\ge1-\eta.}
$$

这是**实际窗口、实际普通约束**参考谱的尺度定位；不等同全线 Fourier 带，更不等同 $C_b$ 或完整 $A$ 的谱带。不声称常数为 $4$ 或任何确定的单一频率。

### B.2 真实参考与正周期对角的统一有界差

在完整偶周期 Fourier 基 $\eta_0=(2a)^{-1/2}$、$\eta_n=a^{-1/2}\cos(\pi nx/a)$ 上定义

$$
 D_{\beta,a}\eta_n=\beta_{\rm S}(\pi n/a)\eta_n.
$$

由 000006，$D_{\beta,a}\ge b_{\rm S}I$。原 `fourier-high.md` F1—F2 给

$$
 A_{\infty,a}^+=D_{\infty,a}+T_a^+,
 \quad D_{\infty,a}\eta_n=m_\infty(\pi n/a)\eta_n,
 \quad\|T_a^+\|\le K_T
$$

对所有 $a\ge a_0>0$ 一致成立。设 $H(t)=\int h(s)e^{-its}ds$，

$$
 H_a^{\rm win}v=P_a(h*\widetilde v),\qquad
 H_a^{\rm per}\eta_n=H(\pi n/a)\eta_n.
$$

Young 与 $|H(t)|\le\|h\|_1$ 分别给这两个算子范数至多 $\|h\|_1$。因而原真实参考有**强算子**恒等式


$$
 \boxed{\mathfrak B_a=D_{\beta,a}+V_a^{\rm ref},
 \quad V_a^{\rm ref}=T_a^++H_a^{\rm win}-H_a^{\rm per},
 \quad \|V_a^{\rm ref}\|\le K_T+2\|h\|_1=:K_0.}
$$




$$
 \boxed{\mathfrak B_a^{-1}f
   =(I-\mathfrak B_a^{-1}V_a^{\rm ref})D_{\beta,a}^{-1}f.}
$$

它没有将真实窗口压缩逆认作全线 Fourier 乘子。

### B.3 原低频系数到周期负阶源

000006 的完整外部四通道系数结论、000008 的强纠正系数和原中心共同给，对于 $|t|\le\lambda$，

$$
 |\widehat{\widetilde r}(t)|
 \le C\beta_b\lambda^{-3/2}
       +C|\rho|\sqrt a.
$$

后一项用 $\|b\|_1\le\sqrt{2a}$，没有将中心删掉。除以 000007 的实际下界，并用原 $|\rho|\le C\lambda^{12}e^{-2c}$、$\beta_b\asymp\lambda^5e^{-c}$，最终得到点态界


$$
 \sup_{|t|\le\lambda}|\widehat{\widetilde f}(t)|
       \le C a^{-3/2}\lambda^{-\varepsilon/4}.
$$


$$
 |\langle\eta_n,f\rangle|
 =\sqrt{2\pi/a}\,|\widehat{\widetilde f}(\pi n/a)|,
$$

而 $n=0$ 的因子为 $\sqrt{\pi/a}$。所以


$$
 \|P_N f\|_2
       \le C a^{-3/2}\lambda^{-\varepsilon/8}.
$$

在 $n>N$ 上，$\pi n/a>T$，且固定符号
$\beta_{\rm S}(t)=\log|t|+O(1)$，因此最终

$$
 \beta_{\rm S}(\pi n/a)\ge(\varepsilon/8)a.
$$

将真正周期正交分解代入其对角逆，得


$$
 \|D_{\beta,a}^{-1}f\|_2
 \le b_{\rm S}^{-1}\|P_Nf\|_2+\frac8{\varepsilon a}\|Q_Nf\|_2
 \le C/a.
$$



$$
 F:=\mathfrak B_a^{-1}f,\qquad \|F\|_2\le C/a.
$$

### B.4 原普通约束不能省略

采用 000009 的实际 $w=\mathfrak B_a^{-1}b$、$q_a=\langle b,w\rangle\ge q_*/2>0$、$c_a=\langle b,F\rangle$。原精确约束公式为


$$
 j_b\ell=F-(c_a/q_a)w.
$$



$$
 \|j_b\ell\|_2\le C/a.
$$


### B.5 正参考能量和两边下界

原完整残差 SA22 给

$$
 \|\widetilde r\|_{H^{1/4}(\mathbb R)}
       \le C\lambda^{15}e^{-c}.
$$

同一个实际下界 $R\ge c\lambda^{7/2+\varepsilon/4}a^{3/2}e^{-c}$ 因而给


$$
 \|\widetilde f\|_{H^{1/4}}
       \le C\lambda^{23/2-\varepsilon/4}a^{-3/2}.
$$

在概率密度 $|\widehat{\widetilde f}(t)|^2dt$ 下使用凹函数 $\log$ 的 Jensen 不等式，

$$
 \int\log(1+t^2)|\widehat{\widetilde f}(t)|^2dt
 \le4\log\int(1+t^2)^{1/4}|\widehat{\widetilde f}(t)|^2dt
 \le Ca.
$$

固定符号满足 $\beta_{\rm S}(t)\le C_0+\tfrac12\log(1+t^2)$（必要时增大 $C_0$），故


$$
 B[f]\le Ca.
$$

特别地 $f\in\mathcal T_b$；事实上 $H^{1/4}$ 还保证强参考域资格，因为 $\beta^2$ 被固定 Sobolev 权控制，但变分下界只需要型域。

Riesz 恒等式以及普通 $\|f\|_2=1$ 给

$$
 1=B(f,\ell)\le\sqrt{B[f]}\,\|\ell\|_B,
 \qquad
 \|\ell\|_B^2=\langle f,j_b\ell\rangle
                     \le\|j_b\ell\|_2.
$$



$$
 \nu_\lambda((0,da))
 \le d^2a^2\int s^{-2}d\nu_\lambda(s)\le C d^2.
$$


$$
 \nu_\lambda((Da,\infty))
       \le(Da)^{-1}\int s\,d\nu_\lambda(s)\le C/D.
$$


### B.6 与实际临界源的精确接口及边界

结果不是仅换一个记号：在原 $\mathcal T_b$ 上设 $G=j_b^*j_b$，则


$$
 \langle\ell,G\ell\rangle_B
    =\|j_b\ell\|_2^2\asymp a^{-2},\qquad
 \|\ell\|_B^2\asymp a^{-1}.
$$

即原实际源的普通 Gram／迹范数平方比为 $\asymp a^{-1}$。这个事实可与任何保持原 $C_b$ 的源消去或普通重建结合，不能以粗界 $G\le b_{\rm S}^{-1}I$ 替代它而丢失一阶。

对任何原 $C_b$ 的谱投影 $F$（特别可取包含全部核的临界 $F_h$），记
$\ell_{\rm in}=F\ell$、$\ell_{\rm out}=(I-F)\ell$。保留普通交叉 Gram，得到新的实际预算


$$
 \|j_b\ell_{\rm in}\|_2^2
 +\|j_b\ell_{\rm out}\|_2^2
 +2\Re\langle j_b\ell_{\rm in},j_b\ell_{\rm out}\rangle
       \asymp a^{-2}.
$$

因此


$$
 \|j_bF\ell\|_2
 \le C/a+b_{\rm S}^{-1/2}\|(I-F)\ell\|_B.
$$




## 定向阅读与必要作者自查


本次记录定向亲读：

- 仓库 `AGENTS.md`；本地 audit_five 提示词第 0—3 节（承接原读取，四项配额、原对象、允许前提、只作者自查）。
- `reduction/strong-correction-frequency.md` 第 1—7 节中的实际系数、完整强修正和组合下界；`reduction/candidate-reference-geometry.md` 第 1—2 节以及原约束、$q_a,w_a$ 证明（同版本完整阅读继承）。
- `reduction/sonin-source-localization.md` 原完整四通道系数、严格参考下界和实际源定位；证明为 audit_three 已完整阅读并参与构造，本文重新定位陈述。
- `reduction/fourier-high.md` F1—F3 的正角与自然对角实际证明；`reduction/fourier-regularity.md` SA18—SA23 的全残差、零延拓 $H^{1/4}$ 与周期/连续区别。
- `reduction/sonin-source-gain.md` 固定 $h\in L^1$、强压缩、
  $\beta=m_\infty+H$、对数增长及完整 $C_b$ 定义。
- 唯一残差 TeX：`eq:reflection`、`eq:correction-polynomials`、`sharp:normalized-input` 至 `sharp:target-corrections`，`corr:source-and-correction` 至 `corr:four-channels`，`prop:fixed-corrections`／`eq:fixed-image-norms`／`eq:fixed-image-bv` 的证明，`corr:layers`／`corr:source-square`／`corr:archimedean` 及完整层作用收尾。

作者自查完成：

2. 所有 $p^\flat,j$ 的原源纠正、所有四个外部通道、窗端迹和全部素数幂均留在实际等式中。
5. 周期采样系数区分 $n=0$ 与 $n\ge1$ 的 $\sqrt2$ 因子；使用点态 Fourier 界，不错误调用连续 $L^2$ 到采样。

## C. 辅助障碍证明：完整范数与导数预算

以下不另计主要命题。它说明为什么完整扰动范数和带导数预算的素数消去不能直接替代实际临界源估计。

### C.1. 原对象和准确问题

令 a = log λ、I_a = (−a,a)，目标测度保持 dx。原完整偶算子和固定 Sonin 参考满足


$$
A=A_{\infty,a}-\mathbf W_a+\mathbf\Pi_a,
\qquad
\mathsf B=A_{\infty,a}+\mathbf E_{20,a},
\qquad
F_{0,a}=\mathsf B-A=\mathbf E_{20,a}+\mathbf W_a-\mathbf\Pi_a.
$$

这里

$$
(\mathbf W_a u)(x)=\sum_{2\le n<\lambda^2}
\frac{\Lambda(n)}{\sqrt n}
\{\widetilde u(x-\log n)+\widetilde u(x+\log n)\},
$$

$$
(\mathbf\Pi_a u)(x)=\int_{I_a}
\{e^{(x-y)/2}+e^{-(x-y)/2}\}u(y)\,dy.
$$

边界 n = λ² 的平移压缩为零；所有有效素数幂和两个极点保持。原单位候选 b 属于 D(A)=D(𝔅)，原普通约束为 b⊥，原真实偶底 E 允许为负。audit_four 已证 ∥E_{20,a}∥ ≤ 8 C_F、∥F_{0,a}∥ ≤ C λ。

本候选原拟把后一个 O(λ) 改成 O(λ^{3/4+δ})，再改进 audit_four 临界 Gram。本节首先说明：若要求整个原普通约束上的有界扰动范数，这一改进不成立；若只要求实际临界向量，其真假仍开放。

### C.2. 完整有界扰动的 Θ(λ) 是真实障碍

**断言。** 存在固定 c₀,C₀,λ₀ > 0，使全部实 λ ≥ λ₀ 上


$$
c_0\lambda\le
\|Q_b F_{0,a}Q_b\|_{b^\perp\to b^\perp}
\le\|F_{0,a}\|\le C_0\lambda,
\qquad Q_b=I-|b\rangle\langle b|.
$$

下界不使用 Quasi-RH、H-GAP1、RH 或 Weil 正性；只用既有普通 PNT。特别，保留两个极点并施加原普通 b⊥ 约束，仍不能把整个扰动范数降到 o(λ)。

**证明。** 固定实非负 g ∈ C_c^∞((1,2))，∥g∥₂ = 1。对 a > 4 置


$$
f_a(x)=2^{-1/2}\{g(a-x)+g(a+x)\}.
$$

两支撑不交，故 f_a 为原窗内实偶单位向量。记 C_a(s) = ∫ f_a(x) f_a(x−s) dx。对 2 < z < 4，右端支撑向左端支撑的唯一交叉给

$$
C_a(2a-z)=\frac12(g*g)(z).
$$

所有其他 C_a(s) 亦非负。因此完整素数型满足


$$
\langle f_a,\mathbf W_a f_a\rangle
\ge \sum_{\lambda^2e^{-4}<n<\lambda^2e^{-2}}
\frac{\Lambda(n)}{\sqrt n}(g*g)(2a-\log n).
$$

普通 PNT 在该固定比例区间上对固定光滑权分部积分，给


$$
\begin{aligned}
\text{右端}
&=\lambda\int_2^4 e^{-z/2}(g*g)(z)\,dz+o(\lambda)\\
&=\lambda\left(\int_1^2e^{-u/2}g(u)\,du\right)^2+o(\lambda).
\end{aligned}
$$

括号固定且严格正。这里 PNT 正是唯一残差 TeX 的 npf 算术平均证明已使用的 Ψ(x)=x+o(x)，不是新假设。

现先固定 λ，故有效素数集合有限。有限维环面的同时逼近给趋于无穷的 t_j，使对每个 n < λ²，e^{it_j log n} → 1。可直接用抽屉原理：对有限多个素数的 log p/(2π)，每个 N 有整数 q_N ∈ [1,N^m] 使全部距离整数 ≤ 1/N；若所选 q_N 无界即取子列，若有固定非零 q 沿子列重复则它是精确共同周期，其倍数给所需序列。素数幂及一般 n 的结论由有限乘法关系得到。

令 v_j(x) = √2 f_a(x) cos(t_j x)。Riemann–Lebesgue 给 ∥v_j∥₂ → 1、v_j ⇀ 0。对每个固定 s，积化和差给


$$
\langle v_j,\widetilde v_j(\cdot-s)\rangle
=\cos(t_js)C_a(s)
+\int \cos(2t_jx-t_js)f_a(x)f_a(x-s)\,dx.
$$

第二项趋零；有限素数和与同时逼近遂给
⟨v_j,W_a v_j⟩ → ⟨f_a,W_a f_a⟩。
双极点是固定 λ 上的有限秩算子，E_{20,a} 是固定 λ 上的 Hilbert–Schmidt 算子；由弱收敛，二者的 v_j 二次型均趋零。故


$$
\langle v_j,F_{0,a}v_j\rangle
\longrightarrow \langle f_a,\mathbf W_a f_a\rangle.
$$

最后按原候选施加普通约束：w_j = Q_b v_j/∥Q_b v_j∥₂。由于 ⟨b,v_j⟩ → 0，分母趋一，∥w_j−v_j∥₂ → 0。对固定 λ，F_{0,a} 有界，所以同一极限保持。结合 (5) 得约束压缩的范数下界，再与已有上界合成 (2)。证毕。



$$
\frac{B(w_j,C_bw_j)}{B[w_j]}
=1-\frac{\langle w_j,(F_{0,a}+E)w_j\rangle}{B[w_j]}
\longrightarrow1.
$$

任意固定 h < 1 的实际 C_b 临界谱空间，其 Rayleigh 商 ≤ h；故本序列最终不属于它。式 (2) 只否定通过全有界扰动范数来改进 Gram 的路线，不否定临界 Gram 本身可能更小。

### C.3. Quasi-RH 下确实成立的完整 prime–pole 取消

以下使用 000007 §3.1 已完成的明确后果


$$
\Psi(x)=x+O(x^{7/8}\log^2x),\qquad x\ge2.
$$

这里消费 OpenAI 已证明的无条件 Quasi-RH 定理；本稿不重证该外部定理。令 s ≥ 0，定义实际加权计数差


$$
F(s)=\sum_{2\le n\le e^s}\frac{\Lambda(n)}{\sqrt n}
-\int_0^s e^{v/2}\,dv
=\sum_{2\le n\le e^s}\frac{\Lambda(n)}{\sqrt n}
-2(e^{s/2}-1).
$$

原完整素数移位与双极点的差，恰好是这个测度差减去一个固定可积核。具体地，置


$$
G_a(s)=\operatorname{sgn}(s)F(|s|)\mathbf1_{\{|s|<2a\}},
\qquad k_0(s)=e^{-|s|/2}.
$$

若 u∈H¹(I_a)，保留其原端点值，零延拓的分布导数为

$$
D\widetilde u=\mathbf1_{I_a}u'
+u(-a)\delta_{-a}-u(a)\delta_a.
$$

则原窗内强意义下


$$
(\mathbf W_a-\mathbf\Pi_a)u
=P_a(G_a*D\widetilde u)-P_a(k_0*\widetilde u).
$$

**身份证明。** 正侧 dF 是全部加权素数原子减去 e^{s/2}ds；负侧由 G_a 的奇延拓给对应负移位。端点截断在 DG_a 中附加 −F(2a)(δ_{2a}+δ_{−2a})，其对原窗零延拓的平移压缩均为零，故没有丢弃有效项。另一方面，两个原极点的核准确为

$$
e^{(x-y)/2}+e^{-(x-y)/2}
=e^{|x-y|/2}+e^{-|x-y|/2}.
$$

第一项与连续素数主项相消，第二项就是保留的 k₀。分布卷积中 DG_a*ũ=G_a*Dũ，得到 (12)。右边由下列界属于 L²，故也是强算子身份。

由 (9) 和 Stieltjes 分部积分，所有 s ≥ 0 上


$$
|F(s)|\le C e^{3s/8}(1+s)^2.
$$

例如令 R(x)=Ψ(x)−x，则加权积分的端点项为 e^{−s/2}R(e^s)，内部项为 (1/2)∫₁^{e^s}R(x)x^{−3/2}dx；x∈[1,2] 的常数另吸收。两项分别不超过 Ce^{3s/8}(1+s)²。因此


$$
\|G_a\|_1+\|G_a\|_2
\le C\lambda^{3/4}(1+a)^2.
$$

Young 不等式与端点原子的实际卷积遂给


$$
\boxed{\quad
\|(\mathbf W_a-\mathbf\Pi_a)u\|_2
\le4\|u\|_2
+C\lambda^{3/4}(1+a)^2
\{\|u'\|_2+|u(-a)|+|u(a)|\}.
\quad}
$$

若 u∈H₀¹(I_a)，两个端点项严格为零。加入 E_{20,a} 只再加 8 C_F∥u∥₂。常数只依 PNT 后果的固定常数；对全部实 λ 最终成立，不要求避开 λ² 为整数或近整数的参数。


audit_four 的含核临界空间 X_h = Ran 1_[0,h)(C_b) 只已知属于共同对数型域；不能由 B[x] 有限推出一阶导数属于 L²，更不能推出 (15) 所需的统一预算。原普通源 b 的已证 BV 上端为 Cλ⁴，直接代入反而超过既有 O(λ)；000009 的 ∥𝔅b∥=O(1) 是对数强图控制，也不是一阶导数控制。

若另给某方向 x 的一阶导数预算，(15) 可以正确估计完整强作用；但这不能被写成已经对实际临界空间成立。更进一步，若假设整临界空间都有很小的 H¹/普通范数比，β_S 的对数增长本身即会给更好的 B/普通范数比，故仅引入这项强附加正则性并不构成新的临界机制。

已尝试的不同机制如下。

| 机制 | 严格所得 | 当前断点 |
|---|---|---|
| 直接用 PNT 累积差代替素数全变差 | (10)—(15)，保留完整双极点后强作用只消耗 λ^{3/4}a² 的导数预算 | 对数型域不控制一阶导数 |
| 对完整有界扰动求统一更小范数 | (2) 给真实原偶空间及 b⊥ 上 Θ(λ) 下界 | 该路线不能得到 o(λ) |
| 把高载波反例解释为临界障碍 | (8) 反而证明该序列的 C_b 商趋一 | 不能据此否定更好的实际临界 Gram |
| 将原候选已有参考强图界代入导数估计 | ∥𝔅b∥=O(1) 的身份仍有效 | 对数强图与 H¹ 不可互换；没有新的原源幂增益 |

实际主线仍需一个同时利用原 C_b 临界关系和原源相位/空间结构的估计；本文没有关闭这一步。本文没有调用未知全逆范数、未假定 E 非负，也没有删去素数、原窗或任一极点。
