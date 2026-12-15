# PL 三版本合并核对

日期：2026-10-25；这是版本与证明归属核对，不是新增独立数学复核。

| 输入 | 行数 | SHA-256 |
|---|---:|---|
| 用户附件 / nx-kt-dir 版（字节相同） | 1339 | `8e059ae822cfbef2af1751ff44c6802fd3bccd7909a7b27d7bda40fd9825676e` |
| route-c 现行版 | 1385 | `42e7925a9473cc9c450748c78f54ac352341debe59344102f464b3afe5f94487` |

逐段差分覆盖全部 357 行 unified diff。机械比较确认：全部 42 个 theorem / lemma / proposition / corollary / definition 陈述块逐字相同，全部 `label` 集合相同。合稿及表述校准如下。

1. **摘要。** 采用附件全文。它准确写出对称区间内总计数、整个试探空间上的残差与维数保留；替换旧 “on both sides of zero” 措辞。
2. **共同分析证明。** 采用 route-c 版的稳定 SRB 标签引用，包括强域、BV、Poisson、全局消去、外部作用与尾空间。附件中的相应证明没有新的定理陈述或独有适用范围；共同证明完整保存在 SRB。route-c 独有的共享输入说明、最后偶投影前身份、全部双矩源资格、λ>1 变差范围及原 PL 常数全部保留。
3. **SRB 书目。** 保留 route-c 新增条目，将 TeX/PDF 链接改为同目录 `strong-residual.tex` / `strong-residual.pdf`。
4. **引言的计数范围。** route-c 正文两处仍写 “on both sides of zero”；按实际定理改为对称区间内的总计数，并明确不保证正负两侧分别非空。附件新摘要与定理原陈述一致。

除上述摘要、两处引言和书目链接外，PL 正文保持 route-c 版本，未改写定理、参数、常数或证明状态。SRB 原 TeX 全文字节保持。原始三版本身份记于 [sources.json](../sources.json)，当前产物指纹与构建结果另列。未发现需要在两种不同定理结论间取舍的冲突。
