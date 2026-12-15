# 稠密标度作用下的凸函数与 Radon 测度

以下结果是关于 $(0,\infty)$ 及其标度作用的独立分析命题。把它们解释成某一 ringed topos 的结构层，还需要另行构造比较；这里不采用这种未证识别。

## 凸函数的分类

设 $p,q>1$ 且 $\log p/\log q\notin\mathbb Q$。有限凸函数 $G:(0,\infty)\to\mathbb R$ 满足
\[
G(p\lambda)=p(G(\lambda)+d_p\lambda),\qquad G(q\lambda)=q(G(\lambda)+d_q\lambda).
\]
则恰有 $c\ge0,a\in\mathbb R$ 使
\[
G(\lambda)=c\lambda\log\lambda+a\lambda,\quad d_p=c\log p,\quad d_q=c\log q.
\]
特别地，若 $G$ 局部分片仿射，则 $c=0$。若另要求整数斜率，则 $a\in\mathbb Z$。

**证明。** 右导数存在且不减。对 $\Gamma=\langle p,q\rangle$，两种标度的迭代和逆向方程给
$G'_+(\gamma\lambda)=G'_+(\lambda)+\delta(\gamma)$，其中 $\delta$ 为群同态，且 $\gamma>1$ 时 $\delta(\gamma)\ge0$。

在稠密加法群 $L=\log\Gamma$ 上，对应同态 $h$ 保序。固定 $u>0$ 属 $L$；若 $v>0$ 属 $L$，令 $m=\lfloor nv/u\rfloor$，则 $mu\le nv<(m+1)u$，所以 $mh(u)\le nh(v)\le(m+1)h(u)$。除以 $n$ 令 $n\to\infty$，得到 $h(v)=h(u)v/u=cv$，$c\ge0$；负数由奇性处理。

取 $\lambda<\lambda'$，从上下用 $\gamma\lambda\to\lambda'$ 逼近，右导数的单调性给 $G'_+(\lambda')-G'_+(\lambda)=c\log(\lambda'/\lambda)$。因此右导数实际上连续，积分得 $G=c\lambda\log\lambda+a\lambda+b$。代回任一标度关系得 $b=0$；反向直接代入。局部分片仿射要求导数局部为阶梯函数，故 $c=0$；整数斜率再给 $a\in\mathbb Z$。

## 不变测度和指定主除子群

设 $\Gamma\subset\mathbb R_+^\times$ 稠密。局部有限的 $\Gamma$ 不变离散除子只能为零；每个 $\Gamma$ 不变符号 Radon 测度恰为 $c\,d\lambda/\lambda$，$c\in\mathbb R$。

**证明。** 非零离散支撑含一条稠密轨道，与局部有限性矛盾。对 Radon 测度，换坐标 $u=\log\lambda$。对任意 $\varphi\in C_c^\infty(\mathbb R)$，函数 $t\mapsto\int\varphi(u-t)d\nu(u)$ 连续：紧参数区间内支撑含于固定紧集，积分差由该紧集上的总变差控制。它在稠密群 $\log\Gamma$ 上不变，故对全部 $t$ 不变。求导得到 $\nu'=0$ 于分布意义，因而 $\nu=c\,du$。这里不需要缓增假设，回到乘法坐标即得结论。

对 $\Gamma=\mathbb Q_{>0}$，该测度在 $[1,n)$ 上的质量为 $c\log n$。若 $G''=c/\lambda$ 且 $G(n\lambda)=n(G(\lambda)+d_n\lambda)$，积分与代回给 $G=c\lambda\log\lambda+a\lambda$、$d_n=c\log n$。

如果“有理函数”被指定为连续且二阶导为 Radon 测度、满足**无扭化**关系 $h(n\lambda)=nh(\lambda)$ 的函数，则 $h=a\lambda$，主除子群为零；相应的商 $\operatorname{Div}/P\cong\mathbb R$ 依赖这个指定。允许上面的扭化关系后，每个 $c\,d\lambda/\lambda$ 都是主除子，商变为零，不能把前一个商称为不依赖选择的几何不变量。

这些证明对任意稠密乘法群成立；它们本身没有区分素数，也不证明某个算术载体不存在。

## 来源

完整分类据旧 scaling-site-curve 的定理 7 和 11(i)–(v) 重组，旧“有限维资料不能承载零点”的启发性判断不作为定理保留。提取与原指纹见 [sources.json](../sources.json)。
