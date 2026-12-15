# 原 Route C J/V 证明的现行覆盖

核对基线：`bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a`。规范正文为 [euler-gamma.tex](../papers/euler-gamma.tex)，数学字节与该基线现行 EG 论文相同。本表核对旧稿主要陈述、对象/量词、关键证明机制与实际参数预算的承载位置，不把“同题”或目录名称当作去重依据，也不声称旧稿与论文逐字相同。

| 原 `route-c/proofs/` 文件 | 现行证明与预算 | 处置 |
|---|---|---|
| `route-c-v1-logarithmic-projection-bound.md` | §4 `prop:graph`、`eq:constP`：最大乘法域、原投影图界、原非概率权及全部 N；零延拓 H² 消费见 §6 | 原特殊参数是一般命题的特例。原绝对型域等式及图范数表述的直接推导另列[输入字典](../foundations/notation-and-inputs.md)，旧全文可去重 |
| `route-c-v2-actual-sobolev-projection-tail.md` | §5 `lem:secondorder`、`prop:tail`、`eq:BlP`、`eq:tail`；§6 `thm:reconstruction` | 原 λ=3/2、P={2} 的常数是现行一般常数的精确特例；4N+5、完整频率质量、原最佳逼近和零延拓假设保留，旧全文可去重 |
| `route-c-v3-fixed-parameter-reconstruction.md` | §§4—6 `prop:graph`、`prop:tail`、`thm:reconstruction`、`cor:threshold` | 一般固定 λ/P、允许空集的范围、有效素数要求、极点保留及完整型装配均已承载，旧全文可去重 |
| `route-c-j1-differentiable-gram-response.md` | §7 `prop:gramidentity`、`lem:neumanntail`；§8 `prop:strongC1`、`cor:Kderivative` | 原有限 Gram 身份、真实基底微分、Neumann 函数值/导数尾保留，旧全文可去重 |
| `route-c-j2-diagonal-c1-decay.md` | §8 `prop:cauchy`；§9 `prop:neardiagonal`、`cor:diagonal` | 实际 Fourier 系数、全 Euler 频率和参数微分均在同一原对象上处理，旧全文可去重 |
| `route-c-j2-growing-boundary-band.md` | §9 `prop:neardiagonal` 及近角带估计；§10 `prop:shiftcolumn` | 旧增长带是原有限边界比较的中间估计；不另存其逐轮调度，现行完整证明保留相关索引与频率损失 |
| `route-c-j2-uniform-c1-euler-tail.md` | §8 `prop:connection`、`prop:strongC1`、`cor:Kderivative`；§9 全 Euler 尾 | 保留固定 Hilbert 空间中的真实导数及 n 一致的谐波截断尾，旧全文可去重 |
| `route-c-j2-finite-projection-c1-limit.md` | §10 `lem:localcomparison`、`lem:sharpcutoff`、`prop:shiftcolumn`；§11 `prop:wordC1`、`cor:loworders` | 二次原有限压缩是保留次序及实际中间投影的固定词结论；不是无限乘子平方，旧全文可去重 |
| `route-c-j2-cubic-compression-c1-limit.md` | §11 `prop:wordlimit`、`prop:wordC1`、`cor:loworders` | 三次式、零后缀和非零后缀分别保留，通用有限词预算承载完整误差，旧全文可去重 |
| `route-c-j2-fixed-length-c1-limit.md` | §11 `prop:wordlimit`、`lem:parameters`、`thm:fixedlength`、`eq:fixedlengthbudget` | 逐层 Bernstein 逼近、原全部频率、真实导数、固定词长以及按幂阶可和主控保留；不允许直接代入增长词长，旧全文可去重 |
| `route-c-j2-inverse-gram-c1-limit.md` | §12 `eq:dinfty`、`eq:assembly` 与 `thm:arcsine` 的证明 | 两侧尾的因子2、先截词长再令次数增长、有效选择阈值和统一正下界保留，旧全文可去重 |
| `route-c-j3-prime2-response-decay.md` | §12 `thm:response` 的证明；精确 Gram 身份 `prop:gramidentity` | 原全序列响应的趋零与有效商估计保留；一般固定单素数结论另见§13，不能用其定性推广替代原p=2有效范围。旧全文可去重 |

旧逐轮稿中的历史停止命令、重复复核摘要、改进路线叙述和既有命题重述不作为第二套正文保留。旧证明与审核原版本仍由固定 Git 提交追溯。论文的实际独立审核范围另见 `PAPER-REFERENCES.json` 和版本绑定报告；本表不是对论文全部章节的新独立数学审核。

原 J 系稿采用其各自声明的内积线性约定；现行论文与 EG-DINF 稿声明第一变量线性。这里核对结果和原对象的对应，不批量修改公式以强行统一历史记号。
