# 完整算子、谱底与指定向量

本专题以完整半局部 Weil 算子为对象。固定 $a>0$，令 $\lambda=e^a$，在 $L^2(-a,a)$ 上使用零延拓闭型；阿基米德项、所有有效素数幂和两个极点项必须一起保留。共同型域、算子域和内部光滑型核是不同概念。对象与域的规范定义见 [ground-parity](papers/ground-parity-noncrossing.tex) 第 2 节、[PF](papers/polefree-weil-form.md) 的 PF-DECOMP/PF-REALIZE，强作用与型对偶接口见 [complete-form](supplements/complete-semilocal-weil-form.md)。

## 重数与 GAP1 的逻辑位置

记完整算子为 $A_a=M_a^+\oplus M_a^-$，两个扇区谱底为 $\epsilon_\pm(a)$。[MT](papers/multiplicity-regularity.tex) 的原函数秩二对易式和正则子空间重数转移证明了：固定参数处，完整谱底单重当且仅当 $\epsilon_+(a)\ne\epsilon_-(a)$；完整谱底单偶当且仅当 $\epsilon_+(a)<\epsilon_-(a)$。正则子空间要求零延拓属于 $H^1(\mathbb R)$，且导数属于完整型域；内部形式微分不能替代这些条件。

NX 的全参数量词为所有实 $a>0$。对真实素数全族，参数连续性和小参数偶基态锚点把 NX、全参数谱底单重和 GAP1 连接为等价。该全族结论不自动适用于任意尾区间、选定序列或任意有限原子控制模型。当前研究方向是 Weil–Sonin 直接证明 GAP1；等价和既有结构保留，不再以证明 NX 的 J/K/T 预算组织研究。

## 去极点结论与完整谱序

PF 的 PF-GROUND 给出去极点对象的单重、严格正且偶基态。完整极点在两扇区符号相反，该结论不能直接转移到 $A_a$。[ground-parity](papers/ground-parity-noncrossing.tex) 第 3 节给出负秩一和正秩一的完整端点分类、Birman–Schwinger 判据及其前件。盲超平面判据中的偶第二能级前提不能省略；第一层比较失效也不等于单重性失效。

同一论文第 5 节保留真实候选的域、完整作用、反射尾、除数恒等式、全补空间 Schur 与残差接口。有限压缩的第二本征值是上界，不能据此排除完整补空间中的更低方向。SRB 的完整强残差论文与 PL 继续独立保留；这里的条件接口不恢复已经停止的 KT 路线。

## 首次接触使用整个底本征空间

首次接触不是任意挑选两个本征向量的问题。设 $P_\pm$ 是接触处整个底本征空间的谱投影，$\alpha=\|P_+1\|$、$\beta=\|P_-r_a\|$。已证结构给出 $\alpha\beta=0<\alpha+\beta$ 的二择一；真实素数对象的两种退化分支尚未由该恒等式排除。

完整响应恒等式、坍缩尺度、模长收缩范围、投影符号条件及证书见 [ground-parity](papers/ground-parity-noncrossing.tex) 第 6 节的 contact 标签。响应不爆破只给出其中一个投影非零的充分条件，不能省略另一个分支。两个抽象无限维分支均能实现的完整模型见 [contact countermodels](supplements/limit/primitive-commutator.md)。Mellin 边界论证及其修正另见 [边界补证](supplements/limit/boundary-rank-one.md)；一般余维结论不自动证明端点系数刻画 $G_{\rm reg}=\ker\kappa$。

## 实零点与 GAP2 是不同输出

[RZ](papers/real-zeros-simplicity.md) 保留有限型 (5.2) 的完整铅笔、交错和无宇称实零点定理，以及无限型核极限与有限重退化情形的精确条件。[连续卷积核补证](supplements/object/real-zeros-unconditional.md)给出非零、单重、极端特征值版本的完整证明。一般对象类中的单重孤立假设是该定理的假设；把定理应用于真实对象时，仍须实际验证该假设。

型 Galerkin 的整个谱簇投影收敛、归一化选择分母和反向传递反例见 [谱投影补证](supplements/spectral-bottom-multiplicity-and-projections.md)。有限截断各自单偶不能反推出无限极限单偶；范数预解收敛也不自行给出有效速率或指定簇内方向。

GAP2 还要求沿同一真实基态序列完成指定归一化和复域局部一致收敛，目标见 gap2/problem.md。实零点结果、候选变换、近零簇和实际方向识别分别保留；完整 critical-pole 与 capacity 保存为候选，尚未选定新 GAP2 方法。

## 独立补证与来源边界

补证还保留零点侧半直线分解和显式公式、有限 Hankel 相位见证、有限窗口证书、对数 Laplacian 控制模型、半局部 Jacobi/Toeplitz 结构与压缩算子结果。它们按各自对象使用，不把控制模型或有限扫描外推为真实算术族定理。详细保留范围见 [补证索引](supplements/README.md) 和 [sources.json](sources.json)。

2026-10-25 的整理检查针对来源身份、文件覆盖、链接与状态一致性；它不是这些数学证明的独立复核。旧复核仅覆盖原记录列出的版本与范围，新增派生论证仍保留待复核身份。
