# T16 来源与依赖

本次记录按当前文件 T13 的路线 B 剩余命题推进，同时读取当前 SB-prompt(2) 的范围要求和 T15 的后续结果。固定 main 为 `434f3e868dd84d15331d039f3f2e16a2eb70d82b`，研究分支为 `codex/sb-b3-route-b-20261017`。来源文件身份与指纹见 [sources.json](https://github.com/Lorie-nyan/RH/blob/bb5ccff426ac5f69a8af71fdc871ccf005cd7d6a/route-c/sb/evidence/sb-b3-route-b-sources.json)。这里只核验实际使用的材料，不称为全仓核验。

| 输入 | 实际使用位置与用途 |
|---|---|
| T2 | 真实 C/H 非 Hilbert–Schmidt；证明紧支撑 Cauchy 模型与固定核心不匹配 |
| T9 | 连续严格参数单调与逐层共振局部有限；核对其没有提供定量重数/谱距结论 |
| T10 / T13 AB2 | 外窗误差预算；把严格计数比较转为中心份额并控制 k 增长 |
| T12 / T13 AB3–AB5 | 有限 Euler 惯性与精确重数等价；辨别精度提升不能删除真实零质量 |
| T13 AB11–AB24 | 真实 Hankel 关系、伸缩修正、有限余维滤波、阶乘修正界；本次记录直接承重输入 |
| T13 AB27–AB32 | 原窗口、跨层比较、当前目标及最终计数/能量接口 |
| T14 | 原点内窗弱极限已证，不能控制本次记录随层缩小的集合；保留全部结论 |
| T15 | 真实中心通道三惯性归约与未决正惯性；用于检查 Cartan 补块假设和替代入口 |

外部文献均只用于核对潜在闭合机制，T16 的新估计和等价命题有正文直接证明：

1. Yattselev，JOT 61(2) (2009), 239–251，Theorems 2.1–2.2，pp.243–244，[原文](https://jot.theta.ro/jot/archive/2009-061-002/2009-061-002-002.pdf)。紧支撑 Cauchy 符号模型的重数结论；本次记录另证该直接模型为 HS，不能酉等价于本题对象。
2. Brudnyi，arXiv:math/9908105v1，1999-08-19，[原文](https://arxiv.org/pdf/math/9908105)。Theorems 1.1、1.9，Proposition 1.7、Remark 2.2，§4 Corollary 1.10 的证明。解析小值集所需跨层复杂度与非零基准尚未取得。
3. Jitomirskaya–Liu–Shi，arXiv:1908.03805，[原文](https://arxiv.org/pdf/1908.03805)。预印本 Lemma 3.4、Appendix A；发表版对应 Lemma 3.5。共同复域、大可逆补块、初始坏集三类输入未在实际中心矩阵上匹配。

文献代理只检索和报告原始来源；作者已亲自读取所列定理位置。引用核验不计为独立数学复核。没有引入未取得全文的定理作承重输入。
