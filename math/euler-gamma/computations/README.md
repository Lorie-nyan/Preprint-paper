# Euler–Gamma 有限响应计算

## 用途和边界

本目录保存 F3 附录的 C++/Python 源码、固定参数和浮点数据。它用于复现有限 Gram 矩阵、逆角、回归和显式 Gamma 系数，不承担完整 Weil 型的严格证明。当前记录没有为递推、Cholesky、线性求解、回归或特殊函数浮点评估提供向外舍入证书，也没有由有限计算推出 `n→∞` 尾界。

## 复跑顺序

在本目录执行：

```bash
g++ -O3 -std=c++17 eg_f3_gram.cpp -o eg_f3_gram
./eg_f3_gram 4096 0.5 110 eg-f3-n4096
OPENBLAS_NUM_THREADS=1 python eg_f3_analyze.py 4096 eg-f3-n4096
OPENBLAS_NUM_THREADS=1 python eg_f3_fit.py eg-f3-n4096-results.json eg-f3-fit-results.json
python eg_f3_coefficients.py eg-f3-coefficients.json
```

`N=4096` 表示次数 `0,…,4096` 的 Gram 矩阵；`M=110` 是正频率截断。第一步写入原生 double 二进制块，第二步按同一格式读取，因此应尽量固定平台、编译器、BLAS 和线程数。

## 源码入口

- `eg_f3_gram.cpp`：生成奇偶 Gram 块。
- `eg_f3_analyze.py`：计算领先逆角和相邻响应。
- `eg_f3_fit.py`：执行固定回归与相位平均。
- `eg_f3_coefficients.py`：以工作精度评估显式 Gamma 系数。

目录内 JSON 数据的字节指纹只确认输入和输出身份；不能替代解析误差证明。数学解释见 [F3 与固定多个素数](../research/f3-and-multiple-primes.md)，固定参数证明见 [规范论文](../papers/euler-gamma.tex)。
