# O2 证明稿完整独立对抗复核报告：调制 prolate 链的二阶平均与极限圆判定

- 被审稿件：`/home/user/work/o2-review/full-review/proof.md`。sha256 核对为 `79043acffa852bbe593bf368a5efa1257c863a1807942b6a4d47e0067ca53055`，与指定值一致。Library 中的 `route-c/proofs/route-c-o2-modulated-chain-averaging.md` 与 `route-c/evidence/route-c-o2-averaging-audited-draft.md` 哈希相同，三份逐字一致。
- 语料：新解包 audit_twenty_seven 副本中 `records/audit_thirty/records.jsonl` 的 sha256 为 `27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5`，与证据包 `route-c-o2-averaging-input-excerpts.json` 记载的索引哈希一致。证据包摘录的 16 条记录与新索引逐字段一致（`check_excerpts2.py`）。A 路线数据 `single-prime-resonance--sp-cache-a2.npy` 的 sha256 为 `7c3ce2ff…0b232`，与证据包一致。
- 复核方式：逐步手推，sympy／mpmath 做符号与高精度核验，再独立编写链递推数值（与作者脚本无代码共享）。作者证据脚本另在 scratch 原样复跑。工作区全程只读，只在 `reviewer-scratch/` 写文件；未做 git 操作，未运行 session_open.py 或任何改语料的工具，未联网；读取语料与数据时一律用 `python3 -I`。

## 1. 总结论

**PASS**：BLOCKER 0／MAJOR 0／MINOR 14。

稿件的承重数学链全部逐步核过，未发现错误或不可修补的缺口。这条链是：引理 3.1 → §4 演算 → 定理 A 的第 0 步到第 6 步 → 引理 6.1–6.3 → (31)(32) 的 Nil(H) 剪切 → 常数 c_B、c_* → 定理 B → 引理 7.1 → 命题 7.2 → 推论 8.1、8.2、8.3。

- **Kapitza 抵消确实成立。** 一阶均值移位 −4C²sin²(Ω/2)/κ 与剪切带来的 K²/2 精确相消，独立数值以转角法测得 k=1.0000（4 位有效数字）。
- **增长率无隐患。** 定理 A 中所有 O(1/j) 的二阶均值项只通过精确行列式影响增长；只要主部是椭圆型，就不存在可改变增长率的遗漏项。
- **状态声明合规。** 稿件没有声称 O2 已完成，没有改变正式状态；THM-COND（推论 8.2）显式列出了输入 (S)。

14 条 MINOR 均为承载精度、措辞或量词、记号、格式与数值表述问题，以及三条可选增强（O2R-06、O2R-08、O2R-10），都不改变任何结论。其中两条值得优先处理：

- **O2R-04（A 路线记录与 J2 的不相容线索）。** A-JACOBI-RESONANCE 的 note (d) 字面上没有常数项，而稿件 §8.2 的严格附注推出常数项必为 C²/4。审稿人对同一缓存数据的拟合支持后者：加常数后残差 rms 从 0.107 降到 0.0136。
- **O2R-10（数值旁证）。** 与慢 WKB 相位共振的有界无结构余项能把包络指数抬高 sup|e^sm|/2，并能使链成为极限点。这从数值上支持 §8.2 的 HEUR 判断，也说明定理 B 中 c_*η 的损失并非空泛。

## 2. 核对清单 A–J

### A. 准确承载

**做了什么。**
- 用 `get_records.py` 从新解包的 `records/audit_thirty/records.jsonl` 逐条取出以下记录，与稿件 §0、§1.2、§2、§8 的引述逐句对照：A-CHAIN-IS-CCM24-27、C-PRIME2-GRAM-RESPONSE、C-PRIME2-INVERSE-GRAM-LIMIT、C-PRIME2-RESPONSE-DECAY、C-ARCH-JACOBI、S-HERMITE-DEFICIENCY、CM22-L1.1、A-JACOBI-RESONANCE、UNVER-RESONANCE-LAST-STEP、A-FREQ-IS-GUDERMANN、A-DEFICIENCY-NUM、A-DEFICIENCY-NOT-PREASYMPTOTIC、A-SEMILOCAL-HAS-BANDS、UNVER-C-PROLATE-REALIZATION、UNVER-DISCRETE-WKB-ERROR。
- CLASSIC-JacobiDeficiency 取自 `sources/audit_thirty/README.md` 第 190 行。
- 通读 `route-c/overview.md` 的 §C.0–§C.3 与 §C.6–§C.8。
- 另读 A 路线原稿 `route-a/legacy/attempts/semilocal/single-prime-resonance.md` §7.1（A-JACOBI-RESONANCE note (d) 的出处）。

**结果。**
- 所有状态标注正确：THM×8，CONJ×1（A-JACOBI-RESONANCE），NUM×3，OPEN×3；另有经典清单条目 CLASSIC-JacobiDeficiency。稿件没有把任何 CONJ、NUM 或 OPEN 记录当 THM 使用。
- 对象定义与 §C.1–§C.2 一致。
  - 权 (1)：$|\pi^{-s/2}|^2=\pi^{-1/2}$，$|(1-2^{-1/2-it})^{-1}|^2=1/(1-2q\cos(t\log2)+q^2)$；Stirling 衰减 $|t|^{-1/2}e^{-\pi|t|/2}$ 正确。
  - 参数 (2)：ρ²=8πλ²，c=2πλ²−1/4，与 §C.2 的阿基米德规范及 A-CHAIN-IS-CCM24-27 的 λ_a²、c_λ 相同。
  - 矩阵元 (3)：由 $(J^2)_{mm}=a_m^2+a_{m-1}^2$、$(J^2)_{m,m+2}=a_ma_{m+1}$ 直接得到。
- 逐字核对的引述：A-CHAIN-IS-CCM24-27 的「每链至多 1」、Kato 不可用与「须从 a_n 渐近读出」；§C.3 的「主尺度和振荡展开不在该结论内」；UNVER-RESONANCE-LAST-STEP 的「三条齐备 ⟹ +O(1)」；A-FREQ-IS-GUDERMANN 只关于 $\mathcal C^{(k)}_{nn}$；A-DEFICIENCY-NOT-PREASYMPTOTIC 的代理链（C=0.335、0.670，φ=0）及 LIMIT 栏。均准确。
- 发现三处承载不精确，均为 MINOR：O2R-02（J1–J3 的使用位置自述不全）、O2R-03（出处字段与 C₂ 值）、O2R-04（未承载 A-JACOBI-RESONANCE 的 note (d)）。
- 未发现夸大范围或状态。

### B. 引理 3.1

**做了什么。**
- 逐行复核 (i)–(iv)。(i) 中内积按第一变量线性的约定，$\langle u,We_k\rangle=(Wu)_k$ 成立。
- sympy 验证 (5) 与 Sturm 形式等价、(6) 恒等成立（`rv_symbolic.py`）。
- 核对符号共轭：$\langle e_{m_{j+1}},We_{m_j}\rangle=-a_{m_j}a_{m_j+1}$，乘以 $(-1)^j(-1)^{j+1}=-1$ 后得正非对角元。j=0 时取 $a_{-1}=0$，$B_0=c-a_0^2$（r=0）或 $\rho^2+c-a_1^2-a_0^2$（r=1）。
- 核对与 A-CHAIN-IS-CCM24-27 链公式 $J^{\mathsf V,+}_{n,n}=-a_{2n}^2-a_{2n-1}^2+2n\lambda_a^2+c_\lambda$ 逐项一致。
- 对照 O1 §4.4 (a)(d)：其分链论证只用到 W 五对角、实对称、$(m,m\pm1)$ 元为零（即 $b_n=0$），所以「逐字成立」属实。O1 的 (e)（亏指数 (1,1)）不转移，稿件也没有声称它转移。
- 数值核对 $\mathcal Q(\alpha)_{100}=1.0000$。

**结果。** 全部成立，无问题。T₀*=T_max 的两个方向论证完整；Γ 约化使亏子空间正交分解。

### C. §4 演算

**做了什么。**
- 逐条核对定义 4.1、4.2 与引理 4.3–4.5 的证明：
  - Leibniz 迭代 $\Delta^i(fg)=\sum\binom il(\Delta^lf)(S^l\Delta^{i-l}g)$；
  - 差分中值公式；
  - 引理 4.3(c) 的 C¹ 复合；
  - 积的频率相加，以及 λ∈{0,π} 时系数为实；
  - 引理 4.4 的 $\Delta(c_je^{i\nu j})$ 公式与实性；
  - 引理 4.5 的 $\Delta_j=(S_m+I)\Delta_m$。
- 专门核对差分阶数 k 的记账，以及指标加倍后频率的归属。

**结果。**
- **k 记账自洽。** e^str 取 $\mathcal T^0_3$ 恰好够用：$\gamma^0=\alpha_m(\Delta^2c_{m-1}+\Delta^2c_{m-2})+(\alpha_m-\alpha_{m-1})\Delta c_{m-2}$ 要用到 $\Delta^3c$ 才属于 $\mathcal S^{-1}_1$；$\gamma^\pi\in\mathcal S^0_2$。两个分解式均已用 sympy 验证。此后 $\mathcal Q^{\rm low}$、ρ、E、G′、Y、E″、Z、V 只需 k≥1，处处满足。
- **频率归属正确。** 变量 m 中频率 ν 与 ν+π 加倍后合并为同一 2ν，实性保持。落入链变量均值的恰是 m-频率 {0, π}，没有其他。
- **均值的表示依赖。** 稿件以「固定表示」处理，逻辑上足够。审稿人补证：对 k≥1 的类，窗口平均（L≍√j）可把均值确定到 $O(j^{\mu-1/2})$，所以 (A2) 中的 k∞ 与表示无关。建议作为可选补注，见 O2R-06。
- 结论：引理 4.3–4.5 成立。

### D. 定理 A

**做了什么。**
- sympy 验证 (10)、(11)、(12)，$\Pi_{j+1}^2$ 的显式展开，$L_j^{-1}=I+\mathrm{Nil}(\Pi_j)$，$\|I+\mathrm{Nil}(a)\|=(|a|+\sqrt{a^2+4})/2$（mpmath 数值复核），第 4 步的判别式与 $(\omega/\varepsilon)^2$ 公式，特征向量，$V_\infty^*V_\infty$ 的特征值 {2, 2k}，$\det V_\infty=-2i\sqrt k$，以及第 5 步的 $\det(\Lambda+P)=\det\Lambda+\mathrm{tr}(\mathrm{adj}\Lambda\,P)+\det P$。
- 手推第 2、3 步的全部展开项。
- 构造对抗数值（见 §4）。

**结果。**
- (13) 需要 ⟨Π⟩=0（要求 θ∉2πℤ）和 ⟨Π²⟩=K²/2（要求 2θ∉2πℤ，即 θ∉πℤ），与 (A1) 一致。
- **第 2 步余项全部可和。** 逐项为 $\varepsilon\mathfrak r$、$(\Delta\varepsilon)Y$、$\varepsilon E'Y$、$\varepsilon U'Y$、$\varepsilon R'Y$、$\varepsilon_{j+1}YE'$、$\varepsilon_{j+1}YU'$、$O(\varepsilon^2)\cdot\varepsilon N$、$(\varepsilon_j\varepsilon_{j+1}-\varepsilon_j^2)YN$，量级分别为 $O(j^{-3/2})$、$O(uj^{-3/2})$、$O(j^{-2})$ 或 $O(\|R'\|)$。E″ 的公式与 (14) 一致。E″ 为实，元素属于 $\mathcal T^{-1}_1$。
- **第 3 步余项全部可和。** 逐项为 $O(\varepsilon/j)$、$\mathfrak s=O(j^{-2})$、$O(u/j^2)$、$O(\|R''\|/j)$。U′ 原样保留。
- **第 4 步。** 判别式等于 $-4k_\infty\varepsilon^2(1+O(j^{-1/2}))$。Λ 为实，特征值共轭，因而 $|\lambda^\pm|=(\det\Lambda)^{1/2}$ 且 det Λ>0。$V_j\in V_\infty+\mathcal S^{-1/2}_1$（引理 4.3(c) 用于开方与求倒数），$\sum\|\Delta V\|\lesssim\sum j^{-3/2}$。条件数 $\max(\sqrt k,1/\sqrt k)$ 正确。
- **第 5 步。** 不等式方向正确：$\det\Lambda\le|\det M^{(3)}|+2\|\mathrm{adj}\Lambda\|\|P\|+\|P\|^2\le|\det M^{(3)}|(1+(2+\delta)\|P\|)$。telescoping 中 $\det\mathcal K_j\to1$（det L=1）。
- **第 6 步。** 指数为 $-\beta+(1+\delta)(1+|K|)^2u+(1+\delta)^2\mathrm{cond}(1+|K|)^2u$，与 c_A 一致。u=0 时所有修正项可和，δ 确可去掉。
- **对抗尝试。** 让 ρ 带 O(1) 振荡且频率与 θ、2θ 重合，在 Ω 接近 π/2 与很小 Ω 下测试，并加入随机 U 与可和 R。这些只产生 O(1/j) 的二阶均值，而在主部为椭圆型时，O(1/j) 项只经 det Λ 影响模长，det 已由 (A6) 精确记账。所以不存在会改变增长的遗漏项。未找到反例。
- 结论：定理 A 正确。

### E. 定理 B

**做了什么与结果。**

1. **P^lead 与 χ**（sympy + mpmath）：
   - $\chi=(e^{i\Omega}-1)(1-e^{-2i\Omega})=-4e^{-i\Omega/2}\sin\frac\Omega2\sin\Omega$；
   - $\mathrm{Re}(Ce^{i\varphi}e^{i\Omega m}\chi)$ 恰为 (23)；
   - m 从 10³ 到 10⁷，$|\Phi(\alpha,\delta)-P^{\rm lead}|/\sqrt m$ 始终有界（≤2.86），即余项为 $\mathcal T^{1/2}$ 级。
2. **$\Phi(\delta,\delta)$**：
   - Φ(Z, Z̄) 与 Φ(Z, Z) 的显式式按 mpmath 复核，误差 ≤2e-34；
   - $\mathrm{Re}\,\Phi(Z,\bar Z)/m\to-4\sin^2(\Omega/2)$，常数项为 $1-\cos\Omega$；
   - $\Phi(\delta,\delta)+2C^2\sin^2\frac\Omega2\,m-q^{\delta\delta}$ 收敛到常数 $C^2\sin^2(\Omega/2)$。实测为 1.44（C=2, Ω₂）与 0.33557（C=0.65, Ω=2.2），与理论值相符。
3. **e^str 的 ν 分类**：
   - ν∉{0,π} 时 $\Phi(\alpha,e^\nu)$ 为 O(m)，频率 2ν≠0，进入 q^{αe}；
   - ν∈{0,π} 时只有 O(1/m) 或 O(1)，进入 $\mathcal Q^{\rm low}$；
   - 分解式经 sympy 验证。
4. **零频 O(j) 贡献是否漏项（穷举）。** Q(a) 中 O(m) 及更高阶的项只有三类：P^lead（m-频率 ±Ω）；Φ(δ,δ)（m-频率 0、±2Ω）；ν∉{0,π} 时的 Φ(α, e^ν)。按 C 项，落入链变量均值的 m-频率只有 0 与 π。4Ω∉2πℤ 蕴含 Ω、2Ω 都不在 {0, π} 中，所以唯一的零频 O(j) 项是 $-2C^2\sin^2(\Omega/2)m_j$。δ 与 e^str 的交叉项只有 O(√m)；即使频率组合 Ω±ν∈{0, π}，对 ⟨ρ⟩ 的贡献也只有 $O(j^{-1/2})$。
   - 数值：窗口 [10⁵, 1.2×10⁵) 内 ⟨ρ⟩ 与 $-4C^2\sin^2(\Omega/2)/\kappa$ 之差为 −3.0e-4、2.6e-7、−1.6e-4，后两者分别对应 e^str 取 ν=π/2 与「混叠」情形 ν=π−Ω（`rv_expansion.py`）。
   - 结论：(26) 与引理 6.2 没有漏项。
5. **Kapitza 常数**：$B=4\sqrt2C\sin\frac\Omega2\sin\Omega/\sqrt\kappa$，$K=2\sqrt2C\sin\frac\Omega2/\sqrt\kappa$，$K^2/2=4C^2\sin^2\frac\Omega2/\kappa$，(25) 的 $\hat\pi$ 公式与 $\rho^2m_j+c-\kappa j=\kappa r/2+c$ 均经 sympy 验证。抵消精确，$k_\infty=1$。
6. **引理 6.3**：
   - (1,1) 元的系数 $-\varepsilon_j\pi_j$ 由 $P^{\rm lead}/A=\hat\pi\cdot s/A\approx\varepsilon\pi$ 得出，正好是定理 A 中 $G_{11}=-\pi_j$ 所需，剪切 (12) 因此有效。
   - mpmath 直接构造 $\widetilde M_j-I-\mathrm{Nil}(-\pi_j)-\varepsilon_jG_j$（其中 $\rho_j:=(Q_j-\kappa j-P^{\rm lead})/(\kappa j)$），j 从 10³ 到 10⁶ 时各元乘以 j 始终有界（≤3.7）。覆盖 r=0、1，z=i，以及 e^str 取 ν=π/2 的情形。
   - t 项：Φ(α,t)/s_j 的可和性恰好需要 $\sum m^{-1/2}|t_m|<\infty$；其余 t 项的界正确。
   - e^sm 项：$\Phi(\alpha,e^{\rm sm})_{m_j}=\alpha_{m_j}g_{j+1}-\alpha_{m_j-1}g_j$，它与 ΔH 之差为 $O(\eta j^{-3/2})$。
   - (30) 三个界逐项重算：$\alpha_k\le k+3/4$（差值为 1/16），$|g|\le2\eta$，$|\Phi(\alpha,e^{\rm sm})|\le2\eta(2m+1)$，$|\Phi(\delta,e^{\rm sm})|,|\Phi(e^{\rm sm},\delta)|\le4|C|\eta\sqrt{m+1}$。结论正确。
7. **(31)(32)**：sympy 验证三重乘积等于 $I+\mathrm{Nil}(-\pi)$，以及附加项 $[[-H_j,0],[-H_{j+1}(\pi_j+H_j),H_{j+1}]]$；$\varepsilon H_{j+1}H_j$、E、𝒰、R 的修正均可和。
8. **常数**：
   - $\|U\|\le(1+\delta)(\eta/j)(4+4\sqrt2|C|/\sqrt\kappa+|B|)\le(1+\delta)c_B\eta/j$，其中 $c_B=4(1+|C|/(\lambda\sqrt{2\pi}))$；
   - $2\sqrt2/\sqrt\kappa=1/(\lambda\sqrt{2\pi})$；
   - $c_Au\le2(1+x)^2\cdot4(1+x)\eta=c_*\eta$；
   - 每个不等式方向正确。
9. **(A1)–(A6)**：θ=2Ω∉πℤ；ρ∈𝒯⁰₁，$k_j-1\in\mathcal S^{-1/2}_1$；E 为实且属于 $\mathcal T^{-1}_1$；u=(1+δ)c_Bη；$\widehat R\in\ell^1$；$\det=(1-1/j)^{3/2}$，β=3/4。全部真实成立，z 只进入可和项 R。

结论：定理 B 正确。

### F. 引理 7.1、推论 7.1′、命题 7.2

**做了什么。**
- 逐行复核引理 7.1：$Q(i)\in\ell^2$ 的论证（$g=(H-i)^{-1}e_0$，$w=g-Q(i)$ 满足第 0 行，故 $w=w_0P(i)$），Wronski 量恒等于 1，常数变易只在 $j\ge N+2$ 各行成立（与稿件所写一致），Cauchy–Schwarz 吸收，N 先于 α、β 选定。
- 用随机 Jacobi 矩阵做 mpmath 数值核验：Wronski 量偏差 ≤1.3e-43，变易公式残差 ≤1.3e-39（`rv_lemma71.py`）。
- 命题 7.2：sympy 验证 ê 的显式分解（奇偶两种 m）与 (34)，展开系数为 4m−2；手推 (b) 各 Φ 项的阶，其中 χ(π)=0 使 Φ(α,δ) 只有 O(√m)；核查 (c) 的单调非 ℓ² 解与 (d) 对定理 A 的套用（B=0，u=0）。
- 独立数值：λ=1、C=2.4 时实测 k=0.0831／0.0835，理论值 1−8C²/κ=0.0833，包络有界（极限圆）；C=2.6（C²>2π）时两链均溢出（极限点）。

**结果。**
- 引理 7.1 正确：这是经典结论的自含证明，von Neumann 延拓存在性作背景，与语料口径一致。推论 7.1′ 正确。
- 命题 7.2 的 (a)–(d) 全部正确。注 7.3 在 Ω=π/2 处的表述不完整，见 O2R-08（可选）。

### G. 推论 8.1、8.2、8.3

- **8.1。** $\alpha_m\ge m+\tfrac12$（差值为 m/2+1/4）；$(m+\tfrac12)/\sqrt m$ 在 m=1/2 处取最小值 √2；m=0 时 $a_0=\alpha_0>0$。arctan 2=1.1071487…，所以 $4\Omega_2=5.1480088\in(5.146,5.150)\subset(0,2\pi)$。全部正确。
- **8.2。** (S) 与定理 B 的 (H2)–(H4) 匹配，只有量词顺序与实性的措辞问题，见 O2R-09。证明中先选 η 使 $c_*\eta<\min(1/4,\delta'/2)$ 正确，c_* 只依赖 C 与 λ。
  - J2 相容性附注已核：sympy 级数验证 $\log(a/\alpha)=Cm^{-1/2}\cos+(e-\tfrac{C^2}2\cos^2)/m+O(m^{-3/2})$；振荡部分用引理 4.4 分部求和；$\sum|t|/m<\infty$；由此 $\bar e=C^2/4$。论证严格。
  - 附注实际只需 $e^{\rm sm}\to0$ 或 $\sum e^{\rm sm}_m/m$ 收敛，不必 (S₀)。
  - 「数值相容」一句措辞偏松，见 O2R-11。
- **8.3。** 关于信息 (I) 的二择一正确：(i) 交错例满足 (I) 的每一项；(ii) 指数型例的 e^str 频率为 {0, ±Ω, ±2Ω, ±3Ω}，$|t_m|=O(1/m)$，定理 B 以 η=0 适用。作者数值与审稿人数值均得 k≈1。§0 第 7 条及 §8.3 末段把结论外推到「J1–J3 的正式结论」时，范围需补两句才严密，见 O2R-12。不构成对 J1–J3 的过度断言：稿件已限定在「渐近信息」，且写明「速率未定」与「不排除 Gram 结构本身」。

### H. §2 路线比较

**做了什么。** 对照替代路线库 §1、§7、§8 模板与 O2 单元提示词，逐行核查 audit_one–audit_ten。

**结果。**
- **满足「至少三种机制不同路线」。** O-B 平均（audit_one–audit_three）、O-C 比较（audit_four–audit_seven）、O-D Weyl／边界（audit_eight、audit_nine）。所选 audit_three 的四栏（准确输入、域条件、参数损失、断点）齐全；其余路线写了失效或阻断理由。
- **排除理由基本正确。**
  - audit_one 与 audit_five：O(1) 的 Nil 项不可和。
  - audit_two：独立数值确认一阶预言错误，C=2 时预言 −1.865，实测 1.0000。
  - audit_four：引 A-CHAIN-IS-CCM24-27 的「O(n) 扰动不相对有界」。
  - audit_seven：主计划禁止以权可比推出亏指数不变。
  - audit_eight：Weyl 圆半径判据等价于 Σ|P|²，需要同样的尾界。
  - 例外是 audit_nine 的「没有微分实现」措辞（O2R-05）与 audit_six 的阻断范围（O2R-12）。
- **未见遗漏的更强路线。** 双根（Jordan 盒）情形的离散 Levinson 型文献结果，因主部含 O(1) 振荡幂零项，与 audit_one 的失效理由相同，不能直接套用。真正推进 (S) 的路线是 A 路线的 Gram/Bargmann 结构（A-GRAM-IS-INVERSE-MULTIPLIER、A-TAIL-DET-IDENTITY、UNVER-RESONANCE-LAST-STEP），稿件 §10 已把它列为 (S1)。可补一句 (S2) 也应走这条结构路线，并承载 note (d)，见 O2R-04。

### I. 数值

- **作者脚本可复现。** 把 `route-c/evidence/route-c-o2-averaging-check.py` 复制到 scratch（sha256 相同），用 `python3 -I` 复跑，输出与 `route-c-o2-averaging-check.out.txt` **逐字节一致**（`author_check_rerun.out.txt`，diff 为空）。
- **§9 表与 out.txt 逐行对照一致。** [S]、[K] 三组斜率与预言值、[A]、[P]、[F] 的全部数字都在输出中。三处小问题：[A] 行未注明 φ=0.3 与小 m 截断；[S] 行称核验了 (13)，实际核的是 det/tr；阳性对照的指数区间略宽。见 O2R-13。
- **独立数值**（与作者脚本无共享代码；转角法精度约 1e-4，过零计数约 1e-2），详见 §4 表：
  - 代理链关键组（λ=0.2，C=2、5）测得 k=1.0000、1.0000／1.0001，$|W|j^{3/4}$ 无正漂移；
  - 对抗组全部 k=1.0000、包络有界，包括 e^str 取 ν=π、π/2、π−Ω 与常数线，Ω=1.45、0.4，z=i，随机 e^sm（η=0.5），可和 t；
  - 交错链与命题 7.2 一致；
  - [F] 拟合完全复现，另见 O2R-04、O2R-11。
- 数值只作旁证，结论不依赖它们。

### J. 规则

- **完成声明。** 没有任何地方声称 O2 完成。§0 写明「O2 保持 partially_proved；正式 audit_twenty_seven … 仍为 OPEN」，§10 同。没有改正式状态，没有分配 rev，也没有提交或推送的表述。
- **THM-COND。** 推论 8.2 显式标为 THM-COND 并列出输入 (S)，(S) 有完整定义。启发性陈述标为 HEUR，数值标为 NUM。
- **时间相对词。** 有「本次记录」「下一步」「目前」等词，出自模板，按任务约定不计。
- **其余与规则相关的问题。**
  - 「新」字标签未经优先权核查（O2R-01）。
  - 证明保存规范要求的输入表与下一项研究提示词缺失（O2R-14）。
  - 均为 MINOR，未发现其他违规内容。

## 3. 发现列表

> 严重度：BLOCKER＝结论错误或证明不可修补；MAJOR＝需实质修改的证明缺口或过度声称；MINOR＝表述、常数小误或可直接补的细节。标「可选」者不影响任何结论。

### O2R-01（MINOR）「新」标签未经优先权核查
- **位置**：§0 第 2–5、7 条标题中的「新」。
- **问题**：
  - 定理 A、B，命题 7.2，推论 8.1、8.3 都标为「新」，但没有做文献优先权检索。
  - 定理 A 属于离散 Harris–Lutz／Benzaid–Lutz 型渐近积分与平均化技术的变体。Jacobi 矩阵「双根／临界（Jordan 盒）」情形的广义本征向量渐近也有成体系的文献。审稿人记忆中的线索如下，**未逐条核对原文，按语料文献政策须直读后方可引用**：Janas–Naboko–Sheronova（双根情形）；Naboko–Simonov（临界双根双曲情形）；Damanik–Naboko（临界耦合的无界 Jacobi 矩阵）；Świderski–Trojan（周期调制无界 Jacobi 矩阵）。
  - 语料口径：04-ROUTE-C 写「本册不主张文献优先权」；A-JACOBI-RESONANCE 的优先权核查写「对外写'据我们所知'」。
- **建议**：改为「本地新证（未作优先权检索）」或「据我们所知」，并在 §2 或 §10 加一句文献定位。数学不变。

### O2R-02（MINOR）J1–J3 的使用位置自述不全
- **位置**：§1.2 第 2 条，「本文件只在 §8.3 使用这些结论…」。
- **问题**：§8.2 的「与 J2 的相容性附注」也用了 C-PRIME2-GRAM-RESPONSE 的比值公式与 C-PRIME2-INVERSE-GRAM-LIMIT 的 $d_n\to d_\infty\in(0,\infty)$，所以自述的用途范围不完整。
- **建议**：改为「只在 §8.2 的附注与 §8.3 使用」。

### O2R-03（MINOR）出处字段与 C₂ 承载不精确
- **位置**：§1.2 第 3、4 条；§2 末段「A-DEFICIENCY-NUM 的 note 指出…」。
- **问题**：
  1. 所引「证明需要振荡扰动对 Jordan 盒离散 WKB 渐近的二阶（平均）效应」出自该记录的 **concl**（"NOT A PROOF: a proof needs the second-order (averaged) effect…"），不是 note。
  2. A-SEMILOCAL-HAS-BANDS 是禁带比例的直接测量与 T1 α3 的判否，本身不是「数值极限圆迹象」；保护性检验在 A-DEFICIENCY-NOT-PREASYMPTOTIC。
  3. 「C₂≈0.650」取自 concl，但同一记录的 note (c) 已登记两种拟合设计给出 0.650 与 0.669 的分歧，并挂了 UNVER-C2-CONSTANT-SPLIT。
- **建议**：改正出处字段；把 A-SEMILOCAL-HAS-BANDS 的作用改述为「调制使带隙振荡并出现禁带（NUM）」；C₂ 写成「≈0.650（只含 √n 列的设计）或 ≈0.669（三幂设计），见 UNVER-C2-CONSTANT-SPLIT」。

### O2R-04（MINOR）未承载 A-JACOBI-RESONANCE 的 note (d)
- **位置**：§1.2 的 A-JACOBI-RESONANCE 条；§8.2「与已有记录的关系」；§10 的 (S2)。
- **问题**：该记录 note (d) 及其出处 `route-a/legacy/attempts/semilocal/single-prime-resonance.md` §7.1 已登记（NUM）一个结构化余项：O(1) 部分含二次谐波 $B_p\cos(2\Omega_pn+\psi_p)$，$B_2=0.188$，其余为 $O(n^{-1/2})$。稿件没有承载这一条，因而漏说两件事：
  1. **(S) 与 A 路线已测结构的距离比稿件所述更近。** 若该形式（补上常数项与 Ω₂ 处的 O(1) 线）成立，则 (S)（不是 S₀）成立，因为无结构的 $O(n^{-1/2})$ 尾可以在 $m\ge m_0(\eta)=(K/\eta)^2$ 上放进 e^sm。所以「(S) 强于 A-JACOBI-RESONANCE」只相对其 concl 成立。
  2. **note (d) 的字面形式与 J2 不相容。** note (d) 没有常数项，而 §8.2 的严格附注在 (S)/(S₀) 型前提下推出 $\langle e^{\rm str}\rangle\to C^2/4\approx0.106\ne0$。审稿人用同一缓存数据拟合 [500,1000)：「√m 主线 + Ω₂ 线 + 2Ω₂ 线、无常数」残差 rms 为 0.1068，加常数后降为 0.0136，常数为 0.1059，二次谐波 0.188 复现（`rv_actual.out.txt`）。由此可见，note (d) 与 §7.1 的字面式在 (S) 型前提下与 C-PRIME2-INVERSE-GRAM-LIMIT（THM）不相容，应作为 A 路线记录的勘误线索登记（不在本次记录改语料）。
- **建议**：在 §1.2 与 §8.2 补上 note (d) 的承载和上面两点；§10 的 (S2) 改写为「把 note (d) 所测的二次谐波、J2 强制的常数 C²/4 与小尾一起升为定理」。

### O2R-05（MINOR）audit_nine 的否定性断言过强
- **位置**：§2 表 audit_nine。
- **问题**：「P={2} 时 N 是非经典权的次数算子，没有微分实现」是不加限定的否定性断言，本文与语料都没有证明微分实现不存在。
- **建议**：改为「没有已知的微分实现（本文件不证明不存在）」。

### O2R-06（MINOR，可选）补一句均值与表示无关
- **位置**：§4 定义 4.2 末句。
- **问题**：均值依赖表示。稿件以「固定表示」回避，逻辑上足够，但 (A2) 的 k∞>0 若看似依赖表示，会让读者生疑。
- **审稿人补证**：k≥1 时，若 $\sum_\nu g^\nu_je^{i\nu j}\equiv0$ 且 $g^\nu\in\mathcal S^\mu_1$，取窗口长 $L\asymp\sqrt j$ 平均可得 $g^0_j=O(j^{\mu-1/2})$。所以均值在 $\mathcal S^{\mu-1/2}$ 精度内与表示无关，k∞ 唯一。
- **建议**：加一句注。

### O2R-07（MINOR）记号冲突与对应关系不明
- **位置**：§6.3–§6.5 的记号；引理 6.3(ii)。
- **问题**：
  1. δ 同时表示调制序列 $\delta_m$ 与小正数（(30)(33) 的 (1+δ) 及定理 B 的指数），例如「Φ(δ,δ)」与「(1+δ)」并存。
  2. 引理 6.3 证明中 $T_0:=\sup|t|$ 与极小算子 $T_0$ 同名。
  3. ρ 有三义：ρ² 为 prolate 参数，ρ_n 为 J3 响应，ρ_j 为定理 A 的刚度扰动；K 也有多义：定理 A 的振幅、通用常数、§1.2 的压缩 K_n。
  4. 引理 6.3(ii)「Φ(t,α)、Φ(δ,t)、Φ(t,δ)、Φ(e,t)、Φ(t,e)、Φ(t,t) 的界分别为」之后只列了三个界，对应关系要读者自行配对。
- **建议**：小正数改记 δ′ 或 ϵ₀；sup|t| 改记 τ₀；定理 A 的 ρ 改记 ϱ；把三组对应写明。

### O2R-08（MINOR，可选）注 7.3 在 Ω=π/2 处的表述不完整
- **位置**：注 7.3 末句。
- **问题**：稿件说 Ω∈{π/2, 3π/2} 时 Π² 与 q^{δδ} 产生依赖相位的额外均值，本文件不处理。审稿人计算如下：
  - θ=π 时 $\Pi_j=-(B/2)(-1)^j\cos\psi$，所以 $\langle\Pi^2\rangle=(2C^2/\kappa)(1+(-1)^r\sin2\varphi)$；
  - q^{δδ} 在链变量中为零频，均值为 $-2C^2(-1)^r\sin(2\varphi)/\kappa$；
  - 一阶均值为 $-2C^2/\kappa$；
  - 三者相加得 $k_\infty=1$，相位依赖部分**精确抵消**。
- **数值**：λ=0.3，C=1.5，Ω=π/2，φ 取 0 与 π/4，两条链的 k 都是 1.0000，包络无漂移（`rv_chain_Om_pi2_*.out.txt`）。
- **判断**：注 7.3 不算错，但不完整；非共振条件很可能可以放宽为 Ω∉πℤ，需要把定理 A 第 0 步改写到 θ=π 的情形。
- **建议**：补一句「二者的相位依赖部分相消（NUM，未严格写出）」，或另立子命题做推广。

### O2R-09（MINOR）(S) 的量词顺序与实性
- **位置**：§8.2 的输入 (S)；§10「尚未解决的最小断点」。
- **问题**：
  1. 「存在 C, φ, Ω 与 m₀，使对每个 η>0 …」与括注「三者及 m₀ 都可随 η 变」量词顺序矛盾。
  2. 没有写 e^sm、t 为实。定理 B 的 (H3)(H4) 要求实序列；取实部不会损失，但应写明。
  3. §10 说 (S) 是「𝒯⁰₃ 的一致闭包加 ℓ¹ 型余项」不准确：余项条件是有界且带权 $\sum m^{-1/2}|t_m|<\infty$，闭包是尾部一致的。
- **建议**：改为「存在 C, φ, Ω（4Ω∉2πℤ），使对每个 η>0 存在 m₀(η) 与实序列分解 e^str+e^sm+t，满足…」，§10 相应改措辞。

### O2R-10（MINOR，可选增强）把 §8.2 的 HEUR 升为 NUM
- **位置**：§8.2「无结构的 O(1) 余项是否真能改变亏指数，本文件不判定（启发…HEUR）」。
- **审稿人数值支持该 HEUR，并可量化**：
  - 取 λ=0.5，C=0 或 1.5，$e^{\rm sm}_m=(A/2)(-1)^m\cos(2\sqrt\kappa\sqrt{m/2})$。它有界，但不属于 $\mathcal T^0_3$。
  - 机制：$g_j=\pm A\cos(2\Theta_j)$ 与转角共振，U 中 $\varepsilon_jH_j$ 项给出挤压率 A/4。
  - 实测包络漂移指数在 A=0.5、1、2、3 时为 0.124、0.249、0.499、0.748，与 A/4 吻合（`rv_chain3_*.out.txt`）。
  - A=2（sup|e^sm|=1）时 Σ|u|² 按 $j^{1/2}$ 发散，即极限点；A=1 时按对数发散，处于临界（`rv_chain4.out.txt`）。
- **推论**：
  1. 定理 B 中 c_*η 的损失在线性阶上是真实的：实测系数约 1/2，定理给出 c_*≥8，偏保守。
  2. 即使 $a_m-\alpha_m=O(1)$（C=0）且满足 (I)，链也可以是极限点。这比推论 8.3(i) 的交错例更强（交错例需要 C²>2πλ² 的 √m 调制），而且不依赖 J 记录未给出的速率常数。
- **建议**：把 HEUR 升为 NUM 并附脚本。若要升为 THM，需要一个「慢相位共振」版本的定理 A，可另立子命题。

### O2R-11（MINOR）「数值相容」应量化
- **位置**：§8.2 相容性附注末句；§9 [F] 行。
- **问题**：「C²/4∈[0.106,0.111]（按拟合设计），数值相容」措辞偏松。附注中的 $\bar e=C^2/4$ 在其前提下是严格结论。审稿人拟合的情况是：
  - 常数项在所有设计下稳定在 0.1059–0.1065；
  - C 却随设计在 0.651–0.670 之间变化；
  - 含同频多幂次列的设计给出 C²/4=0.111–0.112，与常数项相差约 5%；
  - 只有只含 √n 列的设计（C=0.651）满足 C²/4 与常数项相差约 0.5%（`rv_actual.out.txt`）。
  这种差距既可能是同频不同幂次列的设计偏差（与 UNVER-C2-CONSTANT-SPLIT 同源），也可能提示 (S₀) 型前提不精确。
- **建议**：改写为「常数项 0.106 稳定；C²/4 依设计为 0.106–0.112，最大差约 5%，与 UNVER-C2-CONSTANT-SPLIT 的设计分歧同源；若接受严格关系 ē=C²/4，数据倾向只含 √n 列设计的 C≈0.651（NUM）」。

### O2R-12（MINOR）信息 (I) 的措辞与 audit_six 的阻断范围
- **位置**：§8.3 信息 (I) 的括注；§0 第 7 条与 §8.3 末段关于 J1–J3 的断言；§2 表 audit_six 与 §10 的「严格阻断」。
- **问题**：
  1. 「（等价地 $d_n\to d_\infty\in(0,\infty)$，且 $|d_n-d_\infty|=O(n^{-1/2})$）」中，速率条件是附加条件，不是等价条件。
  2. J1–J3 的正式结论除定性渐近外，还含全 n 的一致界，如 $d_n\ge(1+\theta)^{-1}$、显式常数 C_ρ、可计算阶梯 b_n 与阈值 N_k。推论 8.3 本身（关于 (I)）正确，但「只用这些结论的比较路线不能承担 O2」要补两句才严密：
     - 全 n 一致界可以通过修改有限多项来满足，亏指数不变；
     - 若将来 b_n 有显式速率与常数（例如 $|a_n/\alpha_n-1|\le Bn^{-1/2}$），交错例需要 $C>\sqrt{2\pi}\lambda$，在大 λ 处可能被排除，届时应改用 O2R-10 那种 O(1) 余项的例子（目前只有 NUM）。
- **建议**：把「等价地…且…」拆开；把阻断范围明确限定为「不含显式速率与常数的信息」，并补上有限修改一句。

### O2R-13（MINOR）§9 表的可复现细节
- **位置**：§9 表。
- **问题**：
  1. [A] 行没有写脚本实际用的相位 φ=0.3 与小 m 截断 $m_0=\lfloor4C^2\rfloor+2$。C=2、5 超过推论 8.1 的 √2，不截断时 $a_m$ 可能非正；而推论 8.1 引用的记录代理链是 φ=0。
  2. [S] 行称核验了 (13)，脚本实际核的是 det G′=k 与 tr G′=0，不是均值恒等式 (13)。(13) 依赖 ⟨Π⟩=0 与 ⟨Π²⟩=K²/2，审稿人已另行核验成立。
  3. 阳性对照包络指数实测为 −0.7509～−0.7524，表中写 −0.751～−0.753，无碍。
- **建议**：补上参数，改 [S] 行措辞。

### O2R-14（MINOR）缺输入表与下一项研究提示词
- **位置**：全文结构。
- **问题**：`route-c/proofs/README.md` 要求「输入表（逐项 HYP/DEP、原记录状态、原文位置、适用性）」与「下一项研究提示词」。本稿 §1.2 是叙述式承载，没有 ref 或原文位置列；§10 只写了「下一步：(S)」。
- **建议**：补一张输入表（id、状态、ref、所用部分、是否承重），并补下一项研究提示词（可放在处置文件中）。

## 4. 独立验证的关键计算

所有脚本与输出位于 `/home/user/work/o2-review/reviewer-scratch/`，均用 `python3 -I` 运行。

| 脚本 | 内容 | 关键结果 |
|---|---|---|
| `get_records.py`、`dump_progress.py`、`dump_task.py`、`grep_terms.py` | 按 id 取索引记录、读进度台账中的 O2 条目、检索状态与新颖性字样 | 状态全部正确；进度台账中 O2 为 not_started，稿件建议 partially_proved，未改正式语料 |
| `check_excerpts.py`、`check_excerpts2.py` | 证据包摘录与新解包语料逐字段比对 | 16 条一致；索引 sha256 一致 |
| `rv_symbolic.py`（.out.txt） | sympy 核验 (5)(6)(10)(11)(12)(21)(22)、Π² 展开、判别式、$(\omega/\varepsilon)^2$、特征向量、cond(V∞)、$\det(\Lambda+P)$、χ、(23)、$\mathrm{Re}\,\Phi(Z,\bar Z)$ 的首项与常数项、γ⁰/γ^π/γ^ν、K、B、K²/2、(25)、$\kappa j/s_j=\varepsilon_j$、(31)、三重剪切、(34)、ê、推论 8.1 的界、8.2 的对数展开 | 全部为真；三项因 sympy 分支问题显示 False，见下一行 |
| `rv_symbolic_fix.py`（.out.txt） | mpmath 复核 $\|I+\mathrm{Nil}(a)\|$、Φ(Z,Z̄)、Φ(Z,Z) 的显式式 | 误差 ≤2e-34，成立 |
| `rv_expansion.py`（.out.txt） | 引理 6.1(b)(c) 的余项阶；引理 6.3 的 $j\cdot\lvert\widetilde M-I-\mathrm{Nil}(-\pi)-\varepsilon G\rvert$；⟨ρ⟩ 的窗口均值 | 余项有界（≤2.86、≤3.7）；常数项 1.44 与 0.3356 符合 C²sin²(Ω/2)；⟨ρ⟩ 偏差 ≤3e-4 |
| `rv_lemma71.py`（.out.txt） | 随机 Jacobi 矩阵上的 Wronski 量与常数变易公式 | 偏差 1e-43、残差 1e-39 |
| `rv_chain.py`、`rv_chain2.py`（各 .out.txt） | 独立链递推：剪切后向量 $L_jW_j$ 的展开转角测 k，$\lvert W\rvert j^{3/4}$ 的漂移指数，过零计数 | 见下表 |
| `rv_chain3.py`、`rv_chain4.py` | 与慢相位共振的无结构 e^sm；Σ\|u\|² 部分和 | 漂移指数 ≈A/4；sup\|e^sm\|=1 时 Σ\|u\|² 发散 |
| `rv_actual.py`（.out.txt） | 实际 $a_n(\{2\},\tfrac12)$（n<1000）的拟合 | 复现 [F]；无常数模型 rms 0.107，加常数 0.0136；常数 0.106 稳定；C 依设计为 0.651–0.670 |
| `author_check_copy.py` → `author_check_rerun.out.txt` | 作者证据脚本原样复跑 | 与存档 .out.txt 逐字节一致 |

独立链数值结果。k 由剪切后的转角在 [10⁵,10⁶] 上测得；漂移为 $\log(\lvert W\rvert j^{3/4})$ 的末段斜率，按定理 B 应趋于 0。

| 情形 | λ | 调制 | 附加项 | 一阶预言 k | 实测 k（r=0／1） | 漂移 |
|---|---|---|---|---|---|---|
| 关键组 | 0.2 | C=2，Ω₂，φ=0.3 | — | −1.865 | 1.0000／1.0000 | −0.0015 |
| 关键组 | 0.2 | C=5，Ω₂ | — | −16.905 | 1.0000／1.0001 | −0.0072（趋于 0） |
| 记录相位 | 0.2 | C=1，Ω₂，φ=0 | — | 0.284 | 1.0000／1.0000 | −0.0007 |
| 其他频率 | 1 | C=2，Ω=2.2 | — | 0.747 | 1.0000／1.0000 | −0.0013 |
| 复 z | 0.2 | C=2，Ω₂ | z=i | −1.865 | 1.0000／1.0000 | −0.0006 |
| e^str 对抗 | 0.5 | C=1.5，Ω=2.2 | E=2 的线，ν=π、π/2、π−Ω，或常数 3 | 0.431 | 均为 1.0000 | 约 −0.0009 |
| Ω 接近 π/2 | 0.3 | C=1.5，Ω=1.45 | — | 0.125 | 1.0000／1.0000 | −0.0008 |
| Ω=π/2（排除值） | 0.3 | C=1.5，φ=0、π/4 | — | 0.005 | 1.0000（两链） | ≤0.0008 |
| 小 Ω | 0.2 | C=2，Ω=0.4 | — | 0.686 | 1.0000／1.0000 | −0.0008 |
| 随机 e^sm | 0.5 | C=1，Ω₂ | η=0.5 均匀噪声 | 0.885 | 1.0000／1.0000 | −0.0004 |
| 可和 t | 0.5 | C=1，Ω₂ | t=±m^{−0.55} | 0.885 | 1.0000／1.0000 | −0.0004 |
| 交错链 | 1 | C=2.4（C²<2π） | — | 0.0833 | 0.0831／0.0835 | ≈0（极限圆） |
| 交错链 | 1 | C=2.6（C²>2π） | — | −0.076 | 溢出 | 极限点 |
| 共振无结构 e^sm | 0.5 | C=0 或 1.5 | (A/2)(−1)^m cos(2√κ√(m/2))，A=0.5、1、2、3 | — | 1.0000 | +0.124、+0.249、+0.499、+0.748 |

结论：数值全面支持定理 A、B，命题 7.2 与推论 8.1、8.3(ii)。另外两项旁证：与慢相位共振的无结构 O(1) 余项确能移动包络指数（O2R-10）；Ω=π/2 处的抵消依然成立（O2R-08）。
