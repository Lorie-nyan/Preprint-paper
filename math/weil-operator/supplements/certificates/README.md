# 有限 Hankel 模型证书

本目录保存有限 Hankel 模型的程序和 JSON 输出，服务于 [有限 Hankel 符号反例](../finite-hankel-sign-counterexamples.md)。这些材料只验证有限维有理计算、参数输入和输出一致性，不是实际 zeta 零点数据，也不证明无限维完整 Weil 谱。

## 文件用途

运行前请阅读对应脚本开头的输入说明和 [符号反例](../finite-hankel-sign-counterexamples.md) 中的命题。脚本使用 Python 标准库和本地 JSON；输出应写入临时工作目录，避免覆盖仓库中的原始证书。

- 第一个脚本生成正权有限 Hankel 证书；
- 第二个脚本生成同级的另一组有限模型输出；
- JSON 文件是随来源保存的原作者输出，不能称为本次重新运行或独立认证。

有限模型的正性、符号和递推结论只对文件中明确给出的维数、矩阵和参数成立。要回到完整 Weil 算子，请阅读 [专题主线](../../README.md)、[完整型补证](../complete-semilocal-weil-form.md) 和 [来源/复核记录](../../reviews/README.md)。
