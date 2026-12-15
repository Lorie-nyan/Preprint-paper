# 完整谱底随窗口严格递减

来源：已删除的 GAP2 历史来源，固定 main `a7396fd6e5de7fe451e34c4b843916a690f7f3cd` 第 457–572 行。2026-10-25 提取；对象、定理及完整证明保持，路径改为新位置。

状态：原 results.json 的 DOM-E 单元为 `proved` / `reviewed`；DOM-E1 是不使用 H-GAP1 的结构定理。既有非作者独立报告为 已删除的 GAP2 历史来源，2026-10-21，批准所绑定 DOM-E1–8 版本；后续 DOM-E8 的变化不在本提取范围。本次提取不新增独立复核，也不把旧整单元哈希冒充本文件指纹。

### 完整谱底对窗口严格递减

#### 对象与完整型

令

$$
\vartheta_0(\lambda):=\min\sigma A_\lambda,\qquad
a=\log\lambda,\qquad I_a=(-a,a),\qquad \lambda>1.
$$

此处暂不假定 H-GAP1，也不先选择偶扇区。完整对象 的完整实现为

$$
\mathfrak w_\lambda[f]
=\int_{\mathbb R}\Theta_\lambda(t)
       |\mathscr F\widetilde f(t)|^2\,dt
 +\langle f,K_{\mathrm{pole},\lambda}f\rangle,
$$

$$
\Theta_\lambda(t)=\Theta_\infty(t)
-2\sum_{2\le n\le\lambda^2}\frac{\Lambda(n)}{\sqrt n}
          \cos(t\log n),
\qquad
K_{\mathrm{pole},\lambda}
=|E_+\rangle\langle E_-|+|E_-\rangle\langle E_+|,
\quad E_\pm(x)=e^{\pm x/2}.
$$

内积对第二变元线性。完整型域为零延拓 Fourier 的对数加权空间

$$
\mathcal V_a=\left\{f\in L^2(I_a):
 \int_{\mathbb R}\log(2+|t|)|\mathscr F\widetilde f(t)|^2dt<\infty
 \right\}.
$$

[重数转移论文](../papers/multiplicity-regularity.tex) 的 `eq:form`、`eq:form-domain` 及其紧嵌入证明给完整算子下半有界、紧预解、底本征值达到且重数有限；其 `lem:cores` 给内部光滑型核。没有用有限矩阵单性替代这些完整空间事实。

**命题 DOM-E1。** 对真实素数族的每对实参数 $1<\lambda_1<\lambda_2$，有

<a id="eq-DOM-E1"></a>

$$
\boxed{\vartheta_0(\lambda_2)<\vartheta_0(\lambda_1).}
\tag{DOM-E1}
$$

#### 完整证明

令 $a_i=\log\lambda_i$，取小窗单位完整底向量 $f$。将其零延拓到全实轴，并取
$0<\delta<a_2-a_1$。对每个 $|h|<\delta$，定义

$$
(T_hf)(x)=\widetilde f(x-h),\qquad x\in I_{a_2}.
$$

其支持包含在 $[h-a_1,h+a_1]\subset I_{a_2}$，普通范数为一。下面逐项核对

$$
\mathfrak w_{\lambda_2}[T_hf]
=\mathfrak w_{\lambda_1}[f]
=\vartheta_0(\lambda_1).
$$

首先，$\mathscr F(T_hf)(t)=e^{-ith}\mathscr F\widetilde f(t)$，所以对数型域范数不变，阿基米德积分也不变。这只先断言 $T_hf\in\mathcal V_{a_2}$，不提前断言其属于大窗强算子域。

其次，每个已在小窗列表中的素数项是零延拓的平移相关；对任意长度 $\ell$，

$$
\int_{\mathbb R}\overline{T_hf(x)}T_hf(x-\ell)\,dx
=\int_{\mathbb R}\overline{\widetilde f(u)}\widetilde f(u-\ell)\,du.
$$

因此原列表中两方向的相关均保持。大窗新增的素数幂满足
$\log n>2a_1$，相关的两支持不相交，故配对为零。即使在端点 $\log n=2a_1$，两闭支持也只可能在一个点相接，作为普通 Lebesgue 的 $L^2$ 配对仍为零。这同时说明 $n=\lambda_1^2$ 或 $n=\lambda_2^2$ 的阈值约定不造成例外；不需要避开素数幂阈值。

最后，设 $c_\pm(f)=\langle E_\pm,f\rangle$。直接换元得到

$$
c_+(T_hf)=e^{h/2}c_+(f),\qquad
c_-(T_hf)=e^{-h/2}c_-(f).
$$

完整双极点型为

$$
\overline{c_+(f)}c_-(f)+\overline{c_-(f)}c_+(f).
$$

平移后每项中的两个实指数因子恰相消。因此保留两个极点的完整型不变；不是删除负极点，也不是使用单独偶极点的平移不变性。上述完整平移型恒等式得证。

变分原理先给 $\vartheta_0(\lambda_2)\le\vartheta_0(\lambda_1)$。反设等号成立。大窗算子

$$
B=A_{\lambda_2}-\vartheta_0(\lambda_2)I\succeq0
$$

的闭型在每个 $T_hf$ 上等于零，故
$\|B^{1/2}T_hf\|^2=0$。谱定理给
$T_hf\in\ker B\subset D(A_{\lambda_2})$。至此才取得算子定义域条件。

任取有限个不同平移 $h_1,\ldots,h_N\in(-\delta,\delta)$。若
$\sum_j c_jT_{h_j}f=0$，则 Fourier 变换给

$$
\mathscr F\widetilde f(t)\sum_{j=1}^Nc_je^{-ith_j}=0
\quad\text{几乎处处}.
$$

紧支持 $L^2$ 向量属于 $L^1$，故其 Fourier 变换连续；$f\ne0$ 使它在某个非空实开区间不为零。指数多项式因而在该区间几乎处处为零，由连续性处处为零，再由解析性恒等为零。在任一点对第 $0,1,\ldots,N-1$ 阶导数列方程得到不同 $h_j$ 的 Vandermonde 系统，所以所有 $c_j=0$。因此任意有限个不同的小平移都线性独立。

所有这些平移又都属于大窗底核，使该核维数任意大，与紧预解给出的有限底重数矛盾。于是严格不等式成立。证毕。

该证明用于完整底，未证明无偶优先前件时两个扇区的底分别严格递减。现有重数转移论文的 `prop:sector-continuity` 的两扇区非增与连续性保持原范围。只有在 H-GAP1，或已核全参数 H-NX 恢复 H-GAP1 后，才写 $\vartheta_0=E_*^+=E_*$。

