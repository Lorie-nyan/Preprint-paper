# 有限型与松弛 Picard 对象的有效性

这里区分完整 Arakelov 度、只含有限位的松弛除子和 Abel–Jacobi 像。0–1 律只排除测度严格介于零与一之间的饱和 Borel 集，不排除零测的真子集或满测度的真子集。旧稿中据此宣布 theta 除子不存在的段落不再采用。

## 定义与有限型计算

$\mathrm{Div}:=\mathrm{Div}(\mathrm{Spec}\,\mathbb Z)$ 是函数 $D:p\mapsto n_p\in\mathbb Z\cup\{+\infty\}$ 之集，满足 $n_p\ge0$ 对几乎所有 $p$。

> **引理 0.** 该条件恰是 $L(D):=\{q\in\mathbb Q: v_p(q)\ge -n_p\ \forall p\}$ 为秩一子群的充要条件。
> *证明.* 若 $F:=\{p:n_p<0\}$ 有限，令 $m=\prod_{p\in F}p^{-n_p}\in\mathbb Z_{>0}$；对 $p\in F$ 有 $v_p(m)=-n_p$，对 $p\notin F$ 有 $v_p(m)=0\ge-n_p$，故 $m\in L(D)\setminus\{0\}$，$L(D)$ 秩一。反之若 $n_p<0$ 对无穷多 $p$ 成立，则任何 $q\in L(D)$ 满足 $v_p(q)\ge1$ 对无穷多 $p$ 成立，故 $q=0$。$\square$

$\overline{\mathrm{Div}}:=\mathrm{Div}\times(\mathbb R\cup\{+\infty\})$，记 $D=((n_p)_p,\,n_\infty)$。主除子
$$\mathrm{div}(q):=\bigl((v_p(q))_p,\ -\log|q|_\infty\bigr),\qquad q\in\mathbb Q^\times .$$
线性等价 $D\sim D'\iff D'=D+\mathrm{div}(q)$。度 $\deg D:=\sum_p n_p\log p+n_\infty$（H4）。由乘积公式 $\log|q|_\infty=\sum_p v_p(q)\log p$ 得 $\deg\mathrm{div}(q)=0$，故 $\deg$ 在有限型类上良定义。

$$H^0(D):=\{q\in\mathbb Q^\times:\ \mathrm{div}(q)+D\ge0\}\cup\{0\}=\{q:\ v_p(q)\ge-n_p\ \forall p,\ |q|_\infty\le e^{n_\infty}\}.$$

**有限型**：$n_p\in\mathbb Z$ 对一切 $p$，$n_p=0$ 对几乎所有 $p$，$n_\infty\in\mathbb R$。写 $\overline{\mathrm{Pic}}^{\mathrm{ft}}$ 为有限型类之集。

### 3.1 精确计数

> **命题 1** `THM`（初等，自足）。设 $D$ 有限型。则
> $$\boxed{\ \#H^0(D)=2\bigl\lfloor e^{\deg D}\bigr\rfloor+1\ }$$
> 特别地 $H^0(D)\ne\{0\}\iff\deg D\ge0$，且 $D$ 的类含有效除子 $\iff\deg D\ge0$。

*证明.* 令 $N=\prod_p p^{n_p}\in\mathbb Q_{>0}$（有限乘积）。条件 $v_p(q)\ge-n_p$ 对一切 $p$ 等价于 $v_p(N)+v_p(q)\ge0$ 对一切 $p$，即 $Nq\in\mathbb Z$。写 $q=m/N$，$m\in\mathbb Z$；剩下的条件是 $|m|\le N e^{n_\infty}=e^{\log N+n_\infty}=e^{\deg D}$。故 $\#H^0(D)=\#\bigl(\mathbb Z\cap[-e^{\deg D},e^{\deg D}]\bigr)=2\lfloor e^{\deg D}\rfloor+1$。

「类含有效除子」：若 $q\in H^0(D)\setminus\{0\}$ 则 $D+\mathrm{div}(q)\ge0$ 有效；反之若 $D+\mathrm{div}(q)\ge0$ 则 $q\in H^0(D)$。故等价于 $H^0(D)\ne\{0\}$，即 $\lfloor e^{\deg D}\rfloor\ge1$，即 $\deg D\ge0$。$\square$

> **引理 2** `THM`。$\deg:\overline{\mathrm{Pic}}^{\mathrm{ft}}\to\mathbb R$ 是群同构。
>
> *证明.* 同态与满射显然（取 $D=((0),t)$）。单射：设 $\deg D=0$，取 $q=N^{-1}$，$N=\prod p^{n_p}$。则 $\bigl(D+\mathrm{div}(q)\bigr)_p=n_p+v_p(N^{-1})=n_p-n_p=0$，而其阿基米德分量为 $n_\infty-\log|N^{-1}|=n_\infty+\log N=\deg D=0$。故 $D\sim0$。$\square$

### 3.2 推论：**有限型舞台上不存在 $\theta$ 除子**

> **命题 3** `THM`。对每个 $t\in\mathbb R$，纤维 $\deg^{-1}(t)\subset\overline{\mathrm{Pic}}^{\mathrm{ft}}$ 是**单点**。因此其中的「有效轨迹」只能是全体或空，由 $\mathrm{sign}(t)$ 决定（命题 1）。**$\overline{\mathrm{Pic}}^{\mathrm{ft}}(\mathrm{Spec}\,\mathbb Z)^0=\{0\}$，Arakelov Jacobian 是一个点，故不存在 $\theta$ 除子。**

这不是偶然，而是 $\mathbb Q$ 的算术退化：对一般数域 $K$，Dirichlet 单位定理给出正合列
$$0\to\bigl(\mathbb R^{r_1+r_2}\bigr)^{\deg=0}\big/\Lambda_K\ \to\ \overline{\mathrm{Pic}}^0(\mathcal O_K)\ \to\ Cl(K)\to0,\qquad \Lambda_K=\log|\mathcal O_K^\times|\ \text{秩}\ r_1+r_2-1,$$
故 $\overline{\mathrm{Pic}}^0(\mathcal O_K)$ 是维数 $r_1+r_2-1$ 的紧群乘以类群。**van der Geer–Schoof 的 $\theta$ 除子正是这个紧群上一个非常值实解析函数（「有效性」）的退化轨迹。** 对 $K=\mathbb Q$：$r_1+r_2-1=0$ 且 $h=1$，紧群塌缩为一个点，有效性函数是常数。


## 松弛对象的饱和 Borel 集

取 $\Omega=\prod_p\mathbb Z_{\ge0}$，配乘积概率测度 $\mu=\bigotimes_p\mu_p$，其中 $\mu_p(\{k\})=2^{-k-1}$。这里不带阿基米德坐标，主除子仅为 $(v_p(q))_p$。

**命题。** 两点线性等价当且仅当只有有限多个坐标不同。每个饱和 Borel 集测度为零或一；每个不变实值 Borel 函数几乎处处为常数。

**证明。** $q\in\mathbb Q^\times$ 的赋值只有有限支撑；反过来有限支撑整数族 $(c_p)$ 来自 $q=\prod p^{c_p}$。饱和 Borel 集 $A$ 不依赖任意固定有限坐标：固定这些坐标为零得到其 Borel 截面，故 $A$ 属每个尾坐标 sigma 代数。Kolmogorov 0–1 律给出结论。对不变实值函数 $f$，所有有理 $t$ 的下水平集 $\{f<t\}$ 的测度均为零或一；其分布集中于一个实数，故 $f$ 几乎处处常数。这个结论不禁止在零测集合上变化的 Borel 函数。

若某坐标取 $+\infty$ 的概率严格在零与一之间，则 $\{n_p=+\infty\}$ 是测度严格在零与一之间的不变集合，因此该测度不遍历。任何遍历测度下，每个坐标的无穷模式几乎处处固定；素数可数，所以整个模式几乎处处固定。

## 两种有效性与幂等类

任一合法松弛除子只有有限多个负系数。取 $q=\prod_{n_p<0}p^{-n_p}$ 即使 $D+\operatorname{div}(q)$ 全部系数非负，所以只含有限位的每个类都有有效代表。这一操作在完整 Arakelov 对象中会改变阿基米德分量，不能据此删除度条件。

记 $D_S=\sum_{p\in S}\infty[p]$，$\theta(S)=[D_S]$。采用 Connes–Consani 的 Abel–Jacobi 定义，像为 Picard 幺半群的幂等类。直接计算给出：

1. $[D]$ 幂等当且仅当 $n_p\in\{0,+\infty\}$ 对几乎所有 $p$ 成立。
2. 幂等类严格少于全部类，且在上述 $\Omega$ 中零测。
3. $[D_S]=[D_{S'}]$ 当且仅当 $S=S'$；幂等类由素数集合的幂集参数化。
4. 有限个 $\theta(p)$ 之和的并只可数；采用有限整数重数的有限支撑除子则全部为主除子。

**证明。** 幂等性等价于 $2n_p=n_p+v_p(q)$。无穷坐标自动满足，有限非零坐标只能有有限个；反过来对这些坐标取 $q=\prod p^{n_p}$。取全部 $n_p=1$ 得合法非幂等类。在 $\Omega$ 内，幂等类要求有限支撑；每个固定支撑的补集全部为零的概率为无穷乘积 $\prod\frac12=0$，对有限支撑取可数并仍零测。加有限赋值不能改变无穷坐标的位置，故等价当且仅当 $S=S'$。有限素数集只有可数个；其幂集有连续统基数。有限整数重数的有限支撑除子是相应有理数的主除子，证明最后一项。

所以 Abel–Jacobi 满射到全部 Picard 类这个特定陈述为假；“所有有限位类有有效代表”则为真。二者不能作为同一句有效性命题使用。

## 来源与状态

本稿完整重写旧 C1 的定义、命题 1–3、6–9 的有效部分并在正文应用已登记更正。外部几何识别采用 Connes–Consani, arXiv:2602.15941，定义 2.12–2.14、定理 2.16、3.4。上述群、尾事件、幂等和计数的证明已展开；本次只做整理，不增加独立复核声明。
