# O1 子命题（阿基米德序列模型与 W_sa 偶扇区字典）独立对抗复核报告

**总结论：PASS。** BLOCKER 0 个；MAJOR 0 个；MINOR 8 个（N-01～N-08，均为措辞、引用定位、可选加固与入库准备事项，不影响任何结论的成立）。定理 A、命题 E、定理 B、定理 C、推论 D、命题 F 的每一步都经我独立重算或重推，与原文（CM22 PDF 抽取、CCM24 TeX 源）及 audit_twenty_seven 正式记录一致；没有发现循环引用、未声明前提、与正式记录冲突或措辞超出已证范围之处。定标提案与 90-INDEX-SCHEMA.md §1.3 相容。

## §1 独立性与输入身份

**重算的 sha256（均在只读工作区内由我自己计算）：**

| 文件 | sha256 |
|---|---|
| proof.md | d7c82febc023c7d21ea559d4e4cb31ea5a57a1821935ab55cd45eb8ed3274d1e（与任务给定值一致；与 Library/proofs/route-c-o1-archimedean-sequence-dictionary.md、Library/evidence/route-c-o1-dictionary-audited-draft.md 逐字节相同） |
| input-corpus/90-INDEX.jsonl | 27860187ea8dc712640daefb8ca7e71799dca2d75960de84c80611aa52949fa5（与 MANIFEST.json 内登记值一致；911 行记录） |
| input-corpus/MANIFEST.json | 99c73a343f088560e7a92b058604b45c00d4aa9696ad9ca636a345f0371c6031（rev=27） |
| sources/cm22-default-mode.txt | 85f9b467996407a9a39033715916cb968649148107b193d1f931c9d6932d6af6（1232 行，与证明所称「以 85f9b467 起」一致） |
| sources/cm22-layout-mode.txt | 7fa77fb374bab2952eae0daeac23da04fc55c3a77878f4ea46419e1cfdb19648 |
| sources/ccm24-mainc2m24fine.tex | e0f4b59aef7b4b79366d51fbb81ce18b93bff49aa9e2b63c55b968c470426fcb（1474 行） |

**我读了：** proof.md 全文（300 行）；HANDOFF.md；90-INDEX.jsonl 中的记录 UNVER-C-PROLATE-REALIZATION、CCM24-ALG-N、CCM24-ALG、CCM24-T3.1、CCM24-P2.1、CCM24-P2.4、C-ARCH-JACOBI、C-JACOBI-RESPONSE、CM22-L1.1、CM22-L1.3、CM22-T1.6、CM22-P3.2、S-HERMITE-DEFICIENCY、S-FINITESECTION-FLOW、S-CONST-WSA、C-BRIDGE-SCOPE、CCMq24-P3.1（状态核对）；04-ROUTE-C.md §C.0–§C.3、§C.6–§C.8；91-SOURCES.md §C.1 的 CLASSIC-HermiteOscillator、CLASSIC-JacobiDeficiency、CLASSIC-MeixnerPollaczek 条目；shared/legacy/attempts/extension-flow.md §3；shared/legacy/attempts/prolate-restriction.md §2；route-c/legacy/attempts/variation/weight-variation.md §1、§5–§7（去 CR 后读）；00-CORE.md §0；00-PROTOCOL-WRITE.md §3、§6、§9、§11；90-INDEX-SCHEMA.md §1.3；cm22-default-mode.txt 第 142–160、178–275、283–372、372–480、480–600 行；ccm24-mainc2m24fine.tex 第 195–215、285–305、400–440、445–615 行；Library/route-c-plan.md 的 O1 行、Library/proofs/README.md、Library/route-c-progress.json（O1 条目与原目标条目）、Library/route-c-alternatives.md §7、Library/route-c-prompts.md 的 O1 段。

**独立性约束的执行：** Library/reviews/route-c-o1-dictionary-route-analysis.md 与 Library/evidence/route-c-o1-dictionary-check.py／.out.txt 在我完成全部数学判断与自己的数值复算之后才打开，只作对照（见 §5 末）；它们不是本报告任何判断的依据。

**我没有读：** 原 PDF 本身（未重新 pdftotext；行号核对全部对 sources/cm22-default-mode.txt 进行，该抽取的 sha256 与证明所称一致）；cm22-layout-mode.txt 的正文（只算哈希）；98-SOURCES/literature-ledger 的台账行；Library 中 J1–J3、T1–T11、V1–V3 的证明与复核；04-ROUTE-C.md §C.4–§C.5；语料的其它册子。

## §2 逐条判断表

| 定位 | 判断 | 依据或反例 |
|---|---|---|
| 1. 定理 A(ii)：(12) 两条梯算子关系（§4.1） | 正确 | 由母函数两次微分：$\xi\varphi_n=\sqrt{(n+1)/2}\varphi_{n+1}+\sqrt{n/2}\varphi_{n-1}$，$\varphi_n'=\sqrt{n/2}\varphi_{n-1}-\sqrt{(n+1)/2}\varphi_{n+1}$，标准；数值核 (13)(14) 在 $n\le7$、三个 $x$ 点上残差 $\le8\times10^{-31}$ |
| 1. (13)：$(x\partial_x+\tfrac12)h_n=\tfrac12\sqrt{n(n-1)}h_{n-2}-\tfrac12\sqrt{(n+1)(n+2)}h_{n+2}$ | 正确 | 手算 $\xi\partial_\xi\varphi_n$ 的 $\varphi_n$ 系数为 $n/2-(n+1)/2=-\tfrac12$，与 $+\tfrac12$ 相消；$a_m=\tfrac12\sqrt{(2m+1)(2m+2)}=\sqrt{(m+1)(m+\tfrac12)}$ 与 (2) 一致；与 CCM24 (basiceq)（tex:546–548）一致；$h_n=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}x)$ 的归一化与 $h_0=2^{1/4}e^{-\pi x^2}$（tex:463）一致 |
| 1. $S$ 的 Hermite 矩阵元与相位（(15)） | 正确 | 我用求积独立算出 $\langle Sh_{2m},h_{2m'}\rangle$（$m,m'\le4$）：纯虚，$(m,m+1)$ 元 $=+ia_m$，$(m,m-1)$ 元 $=-ia_{m-1}$（$0.7071i,1.7321i,2.7386i,3.7417i$）；经相位 $i^m$ 后 $V^*SV$ 为实对称三对角、非对角 $a_m=\sqrt{(m+1)(m+\tfrac12)}$，残差 $8\times10^{-35}$。$SVe_m=a_{m-1}Ve_{m-1}+a_mVe_{m+1}=V(Je_m)$ 的推演逐项核对无误 |
| 1. 定理 A(iii)：(6) 的使用范围与 $\rho^2,c$ | 正确 | 我独立验证微分表达式恒等式：$\partial x^2\partial=x^2\partial^2+2x\partial$，$S^2=-(x^2\partial^2+2x\partial+\tfrac14)$，故 $W_\lambda=-S^2-\tfrac14+\lambda^2(-\partial^2+4\pi^2x^2)=-S^2+4\pi\lambda^2(N_H+\tfrac12)-\tfrac14$ 对一切 $C^2$ 函数成立；在 $D_0\subset\mathcal S$ 上使用合法。$V^*N_HV=2N$ 给 $\rho^2=8\pi\lambda^2$、$c=2\pi\lambda^2-\tfrac14$，与 04-ROUTE-C.md §C.2（「阿基米德、σ=1/2 的标准归一化下 ρ²=8πλ²、c=2πλ²−1/4」）及 CCM24 式 (2)（tex:204）$-S^2+2\pi\lambda^2(4N+1)-\tfrac14$（$N_H=2N$）一致。(5) 的对角闭式 $-2m^2+(8\pi\lambda^2-1)m+2\pi\lambda^2-\tfrac34$ 手算核对（$a_{m-1}^2+a_m^2=2m^2+m+\tfrac12$）；数值：$\lambda=1,\sqrt2$，$m,m'\le4$，$\lvert V^*W_\lambda V-(5)\rvert\le6.3\times10^{-30}$ |
| 1. 注（基的相位）：未加相位基下 $(m,m+2)$ 元变号 | 结论正确，公式印误 | $\langle W_\lambda h_{2m},h_{2m'}\rangle=i^{m'-m}W_{m',m}$，故 $(m,m+2)$ 元 $=+a_ma_{m+1}$；数值 $\langle W_\lambda h_0,h_4\rangle=+\sqrt{3/2}$、$\langle W_\lambda h_2,h_6\rangle=+\tfrac14\sqrt{3\cdot4\cdot5\cdot6}$，与 CCM24 (explicitjac1)(explicitjac2)（tex:604–609）相符。原文第 176 行的公式含「$\overline{\cdots}$」，排版残缺（N-01） |
| 2. 命题 E：(basicpols) 的首项系数 (16) | 正确 | tex:518–520 的式子与证明转录逐字一致；$x^m$ 系数只来自 $k=m$ 项，$\prod_{j<m}(j-\tfrac{ix}2+\tfrac14)$ 首项 $(-\tfrac i2)^mx^m$，得 $\sqrt{(2m)!}(-1)^m2^{2m}(-i/2)^m/(2m)!=i^m2^m/\sqrt{(2m)!}$。数值（$m\le5$）：$1,\ 1.41421i,\ -0.81650,\ -0.29814i,\ 0.079682,\ 0.016798i$，与闭式一致 |
| 2. $\mathcal P_1,\mathcal P_2$ 显式值 | 正确 | 手算 $m=1$：$\sqrt2[\tfrac12+(-4)(-\tfrac{ix}2+\tfrac14)/2]=\sqrt2\,ix=i\sqrt2x$，与 CCM24 tex:555 自己写的 $\mathcal P_1=i\sqrt2x$ 一致；由此 $\int x^2dm=\tfrac12=a_0^2$ 自洽。$\mathcal P_2(1)=-0.40825=-p_2(1)$，即 $\mathcal P_2=i^2p_2$ |
| 2. $\mathcal P_m=i^mp_m$、$\mathcal Vh_{2m}=(-i)^mp_m$、$\mathcal VVe_m=p_m$ | 正确 | 相位唯一性引理的证明无误（支撑无限的正测度上非零多项式范数为正；$q'-\tfrac{\mathrm{lead}(q')}{\mathrm{lead}(q)}q$ 次数 $<m$ 且与自身正交）。我另由 (gammafunct)（tex:531）与 (hermfunctions)（tex:495）直接推出 $\mathcal V(\pi^kx^{2k}e^{-\pi x^2})=2^{-1/4}\prod_{j<k}(j+\tfrac14-\tfrac{is}2)$，从而 $\mathcal Vh_{2n}=(-1)^n\mathcal P_n$ 逐项成立，不只依赖记录。数值：$\lvert\mathcal P_m-i^mp_m\rvert\le1.2\times10^{-28}$（$m\le5$，$p_m$ 由我对 $dm$ 作 Stieltjes 正交化独立生成），$p_m$ 的递推系数与 $\sqrt{(m+1)(m+\tfrac12)}$ 到 12 位一致；$\int w\,dt=8.885765876=2^{3/2}\pi$，$\int dm=1$。与 CCM24 Prop (fourierfmuall)(ii) 的 $\alpha_n=\tfrac i2\sqrt{(2n+1)(2n+2)}$ 相容：$x\mathcal P_n$ 在 $\mathcal P_{n+1}$ 上的分量为 $-ia_n=\overline{\alpha_n}$ |
| 2. 与 CCM24-T3.1 记录措辞「$h_{2n}\to(-1)^nP_n$」的关系 | 只是相位读法差别 | 记录的 $P_n$ 即 CCM24 的复多项式 $\mathcal P_n=i^np_n$；$(-1)^ni^n=(-i)^n$，两种写法同一事实。证明把它定位为「补注」而非更正，恰当 |
| 3. 定理 B(c)：Hermite 系数速降 | 正确 | $c_m=(4\pi(2m+\tfrac12))^{-k}\langle\mathbf H^kf,h_{2m}\rangle$，$\lvert c_m\rvert\le\lVert\mathbf H^kf\rVert(4\pi(2m+\tfrac12))^{-k}$，$\mathbf H$ 在 $\mathcal S$ 上对称且保持 $\mathcal S$ |
| 3. 定理 B(c)：$W_\lambda$ 在 $\mathcal S$ 上对称、$V^*(W_\lambda f)=W\tilde c$ | 正确 | 分部积分无边界项（cm22.txt:154「real, symmetric」）；$\langle f,V(We_{m'})\rangle=\sum_mW_{m,m'}\langle f,Ve_m\rangle$ 用到 $W$ 实对称，核对无误 |
| 3. 定理 B(c)：截断误差估计 | 正确 | $W(\tilde c-\tilde c^{(K)})$ 只在 $m'\ge K-1$ 非零（带宽 2），$\lvert W_{m',m}\rvert\le C(m'+3)^2$，速降给 $\ell^2$ 范数 $\to0$；由此 $\mathcal S\cap L^2_+\subset\mathrm{Dom}(A)$ |
| 3. 定理 B(c)：宇称投影一步 | 正确 | $P_+=\tfrac12(1+R)$ 有界、保持 $\mathcal S$、与 $W_\lambda$ 交换；$\xi$ 偶且 $R$ 与 $W_{\min}$ 交换给 $W_{\min}\xi$ 偶，故 $P_+g_k\to\xi$、$W_\lambda P_+g_k\to W_{\min}\xi$，$A$ 闭 |
| 3. 定理 B(a)：$T_0^*=T_{\max}$ 的带状论证 | 正确 | $\langle We_m,d\rangle=\sum_kW_{k,m}\overline{d_k}=\overline{(Wd)_m}$（实对称、每行有限），$\langle e_m,g\rangle=\overline{g_m}$，故 $g=Wd$；逆向亦然 |
| 3. 定理 B(e)：没有把 (4,4) 赋给子扇区 | 正确 | 证明的计数是 $(4,4)=(2,2)_{\rm even}+(2,2)_{\rm odd}$，$(2,2)_{\rm even}=(1,1)+(1,1)$，与 §C.7、HANDOFF、route-c-plan O1 行的禁令一致；与 CM22 引理 1.5（$\dim E^+=4$）相容 |
| 3. S-HERMITE-DEFICIENCY (b) 的使用范围 | 在已证范围内 | 索引记录 (b) 的 concl 以演绎方向写出：$(4,4)$（CM22-L1.1）＋每条链 $(0,0)$ 或 $(1,1)$（CLASSIC-JacobiDeficiency）＋「Hermite 张成上的闭包是 $W_{\min}$」$\Rightarrow$ 四条链各 $(1,1)$；hyp 正是这两条，状态 THM。我核验该演绎有效（图范数受 $\lVert(N_H+1)^2\cdot\rVert$ 控制、偶奇两半同一论证、直和的亏指数相加）。注意 shared/legacy/attempts/extension-flow.md §3.2 把「每条链不定」标为 NUM（数值方向），证明消费的是记录的演绎方向而非该数值表（N-05）。链系数 (7) 与 extension-flow.md §3.1 的 $d_k,e_k$（$n=r+4k$）一致 |
| 4(a). 定理 C 第 0 步 | 正确 | CM22-T1.6(i)（cm22.txt:512–513、525–526）给自伴与 $\mathcal F$ 交换，$R=\mathcal F^2$ 交换 $\Rightarrow L^2_+$ 约化；(iii)（:520–521）含 $W_{sa}\supset W_{\min}$；$W_{sa}\subset W_{\max}$ 按定义（:479）；偶函数的 (19) 空置 |
| 4(b). $\beta=\mathbf 1_I\in\mathrm{Dom}(W_{\max})$ 的分布计算 | 正确 | $\partial_x\mathbf 1_I=\delta_{-\lambda}-\delta_\lambda$，$(\lambda^2-x^2)\delta_{\pm\lambda}=0$，故 $W_\lambda\beta=q\beta\in L^2$；与 CM22-L1.3 证明（:184–225，$f\equiv1$）及 CM22 自己的「$\beta_+=\mathbf 1_I$ belongs to $P_\lambda\mathcal S(\mathbb R)$ and hence to $\mathrm{Dom}W_{\max}$」（:432–434）一致。(17)(18) 对 $\beta$ 平凡 |
| 4(b). $\widehat\beta=\sin(2\pi\lambda y)/(\pi y)$ 满足 (18) 恒等式 | 正确（我重算） | $\xi'=2\lambda\cos/x-\sin/(\pi x^2)$；$x\sin\xi'=2\lambda\sin\cos-\sin^2/(\pi x)$，$(2\pi\lambda x\cos-\sin)\xi=2\lambda\cos\sin-\sin^2/(\pi x)$，差恒为零；数值在 $x=0.37,2.9,17.3,-5.1$ 处 $\le9\times10^{-30}$。$\mathcal F\mathbf 1_I$ 的式子与 cm22.txt:418–419 一致；$\widehat\beta\in L_\beta$ 亦由 :526 的 $\mathcal F$-不变得出 |
| 4(c). Green 公式 (19)(20) | 正确 | 两次分部积分：$\int_a^b((W\xi)\bar\eta-\xi\overline{W\eta})=[p(\xi'\bar\eta-\xi\bar\eta')]_a^b$，$q$ 项与 $\int p\xi'\bar\eta'$ 相消；与 CM22 (8)(9)(10)（:322–323、:360）一致；(20) 的三区间相加合法（被积函数 $L^1$，奇点测度零，$W_\lambda\alpha$、$W_\lambda\beta$ 在 $\pm\lambda$ 无奇异部分） |
| 4(c). $\alpha\in\mathrm{Dom}(W_{\max}^+)$ | 正确 | $\pm\lambda$ 附近 $p\alpha'=2x$、$(p\alpha')'=2$，$q\alpha\in L^2_{\rm loc}$，紧支撑；CM22 的 $\alpha_+$ 定义（:429–431）与证明转述一致 |
| 4(c). $i\Omega(\alpha,\beta)=4\lambda$ | 正确（我重算） | 解析：$[\alpha,\beta]=p\alpha'\beta$，$x\uparrow\lambda$ 为 $2\lambda$、$x\downarrow-\lambda$ 为 $-2\lambda$（$p\alpha'$ 奇），外区间为 0，和为 $4\lambda$。数值（具体光滑截断 $\alpha$，$\lambda=1$ 与 $1.3$）：$4.0$、$5.2$，分别等于 $4\lambda$ |
| 4(c). $i\Omega(\alpha,\widehat\beta)=0$ | 正确（我重算） | $p\alpha\to0$、$p\alpha'\to2x$ 使 $[\alpha,\widehat\beta]$ 在 $\pm\lambda$ 两侧极限相同（$\pm2\lambda\widehat\beta(\pm\lambda)$），(20) 中相消；数值 $\lambda=1$：$-1.7\times10^{-32}$；$\lambda=1.3$（$\widehat\beta(\lambda)\ne0$，非退化）：$7.9\times10^{-33}$，两侧极限 $-0.59189$、$-0.59193\to2\lambda\widehat\beta(\lambda)=-0.59191$ |
| 4(c). 无关性论证中 $\Omega$ 的共轭线性与 $\mathcal F$-不变性 | 正确 | $\Omega(\alpha,u\beta+v\widehat\beta)=\bar u\Omega(\alpha,\beta)+\bar v\Omega(\alpha,\widehat\beta)$；$\eta\in\mathrm{Dom}(W_{\min})$ 时 $\langle W_{\max}\xi,\eta\rangle=\langle\xi,W_{\min}\eta\rangle$；$\mathcal F\widehat\beta=R\beta=\beta$，$\mathrm{Dom}(W_{\min})$ 的 $\mathcal F$-不变（:253–255）把 $v\widehat\beta$ 换成 $v\beta$，再用 $\Omega(\alpha,\beta)\ne0$。无缺口 |
| 4(d). 余维计数 | 正确 | von Neumann：$(n,n)$ 时自伴延拓的定义域在 $\mathrm{Dom}(T)$ 上余维 $n$；$W_{\min}^+$ 为 $(2,2)$（定理 B），$\mathrm{Dom}(W_{\min}^+)\dotplus\mathrm{span}\{\beta,\widehat\beta\}$ 已是余维 2 的子空间，故相等 |
| 4(e). 拉回与 $V^*\widehat\beta=\Gamma b$ | 正确 | $V^*\mathcal F\beta=V^*\mathcal FVV^*\beta=\Gamma b$（$VV^*=P_{L^2_+}$，$\beta\in L^2_+$）；$b_m=\langle\beta,Ve_m\rangle=(-i)^m\kappa_m$；$\mathrm{span}\{b,\Gamma b\}=\mathrm{span}\{b^{(0)},b^{(1)}\}$；$\mathrm{Dom}(T_{sa})\cap\ell^2_r=\mathrm{Dom}(T_0^{(r)})\dotplus\mathbb Cb^{(r)}$ 由 $P_rb=b^{(r)}$、$P_r\Gamma b=(-1)^rb^{(r)}$ 得出；$b^{(r)}\notin\mathrm{Dom}(T_0^{(r)})$ 的反证正确；核的三句正确。数值：$(Wb)_m=(-i)^m(2\pi\lambda)^2\int x^2h_{2m}$ 残差 $\le5\times10^{-30}$；$\sum_{m<M}\lvert(Wb)_m\rvert^2$ 在 $M=50,100,200,400$ 为 $594.497,603.559,609.379,613.532$（$\lambda=1$，收敛），不带相位的 $b'$ 给 $1.06\times10^5,2.13\times10^6,2.80\times10^7,3.50\times10^8$（发散）——相位选择经此得到独立确认 |
| 5. 推论 D：套叠和 (21) | 正确 | 逐项展开：$(Tc)_j\bar d_j-c_j\overline{(Td)_j}=\mathcal W_j-\mathcal W_{j-1}$（$D_j,E_j$ 实），$\mathcal W_{-1}=0$；左端对 $c,d\in\mathrm{Dom}(T_{\max}^{(r)})$ 绝对收敛 |
| 5. 推论 D：「对 $d\in\mathrm{Dom}(T_0)$ 自动成立」 | 正确 | $T_{\max}=T_0^*$ 给 $\langle T_{\max}c,d\rangle=\langle c,T_0d\rangle$；$\mathrm{Dom}(T_{sa}^*)$ 的刻画 $\{c\in\mathrm{Dom}(T_{\max}):\langle T_{\max}c,d\rangle=\langle c,T_{\max}d\rangle\ \forall d\in\mathrm{Dom}(T_{sa})\}$ 正确（两个方向我都核了）；由 (9) 与对 $d$ 的共轭线性归结为 $d=b^{(r)}$ |
| 6. 命题 F：(11) | 正确（我重算） | (14) 取 $n+1=2m$ 在 $[0,\lambda]$ 积分，$h_{2m-1}(0)=0$（奇），$\sqrt{2/(2m)}/\sqrt{2\pi}=1/\sqrt{2\pi m}$；$I_0=2^{1/4}\operatorname{erf}(\sqrt\pi\lambda)/2$。数值：$\kappa_m$（求积）与 $2I_m$（递推）$m<12$ 残差 $\le10^{-31}$ |
| 7. 范围：只宣称 (ii) | 是 | §1、§1.3 末段、§2、§8 三处明确 (i)(iii) 未触及，且不给谱底、符号、单性、最低向量、RH 的任何结论 |
| 7. 形式作用 vs 闭实现 | 分得清 | 定理 A 限于 $c_{00}$；定理 B 识别闭包为 $W_{\min}^+$；定理 C 识别指定延拓；§2 明说「其闭包是 $W_{\min}$ 的偶部，不是 $W_{sa}$ 的偶部」 |
| 7. 全空间亏指数、公共稠密域是否当核 | 均未犯 | 见上；定理 C 后果明写 $c_{00}$ 不是 $T_{sa}$ 的核并给出真正的核 $c_{00}+\mathrm{span}\{b^{(0)},b^{(1)}\}$，与 HANDOFF「公共稠密域不自动是指定延拓的算子核」一致 |
| 7. 定标提案与 §1.3 | 相容 | 所有点名输入（CCM24-ALG-N、C-ARCH-JACOBI、CM22-L1.1、CM22-L1.3、CM22-T1.6、S-HERMITE-DEFICIENCY、CCM24-T3.1、CCM24-P2.1）在 audit_twenty_seven 索引中均为 THM，CLASSIC-* 为清单条目，von Neumann 延拓理论按 00-PROTOCOL-WRITE.md §11 为背景；按政策 1 (iv) 可标 THM。CM22-T1.6 收窄掉的「(with possibly finitely many exceptions)」未被使用（证明已声明）。「本地 reviewed 不自动成为正式 THM」（route-c-prompts.md）证明亦遵守 |
| 7. 文献行号抽查（≥6 处） | 全部一致 | cm22.txt:153–157（Dom $W_{\max}$ 在 :157）✓；:181–183（Lemma 1.3）✓；:253–255（$\mathcal F$-不变，:254–255）✓；:256–265（Lemma 1.1）✓；:285–363（Ω :285、Wronskian :322、Green :323、(10) :360）✓；:366–368（分裂 :366–368）✓；:479–508（定义 :479、(17) :486、(18) :499、(19) :508）✓；:512–534（Thm 1.6 :512–524，证明 (i)(ii) :525–534；(iii) 的证明在 :535–540，N-03）✓；:525–526 ✓；tex:293–300（Prop 2.1 :293）✓；:420–434（Thm 3.1 :420）✓；:452–455（$\mathcal U$ :452）✓；:461–463（$h_0$ :463）✓；:471–487（Prop httransfo :475）✓；:518–520（basicpols :518）✓；:546–548（basiceq :546）✓；:604–609（explicitjac）✓ |
| 8. 逻辑漏洞／循环／未声明前提 | 未发现 | 定理 A 不依赖 CCM24-T3.1（只在命题 E 用）；定理 B(c) 自含；定理 C 只用 CM22 的 THM 记录与定理 B；推论 D、命题 F 只用前文。4.0 中「闭对称算子与酉算子交换则谱投影约化」在所用情形（$U^2=1$）平凡成立，一般情形亦成立（强极限） |

## §3 意见清单

- **N-01（MINOR，排版）** §4.2 注（基的相位）第 176 行：公式「$\langle W_\lambda h_{2m},h_{2m'}\rangle=\overline{i^{m'}}\,i^{m}\,\overline{\cdots}$」残缺。建议改为 $\langle W_\lambda h_{2m},h_{2m'}\rangle=i^{m'-m}W_{m',m}$，并写明 $(m,m+2)$ 元为 $+a_ma_{m+1}$（我核得 $\langle W_\lambda h_0,h_4\rangle=+\sqrt{3/2}$）。
- **N-02（MINOR，式号）** §1.2 第 41 行以「(19)（奇部 $\xi^-$ 于 $\pm\infty$）」指 CM22 的 (19)，而本文件自编的 (19) 是 Green 公式（§4.5）；§1.2 末句虽声明只有 (17)(18) 沿用 CM22 编号，但 (19) 以及 §4.5 中的「CM22 式 (6)(8)(9)(10)」与本文件的 (6)(8)(9)(10) 同号并存。建议对 CM22 的式号一律写成「CM22-(19)」之类的带前缀形式。
- **N-03（MINOR，引用定位）** 输入表「CM22-T1.6 | cm22.txt:512–534 | … (iii) $W_{sa}\supset W_{\min}$」：(iii) 的陈述在 :520–521，证明在 :535–540，范围 512–534 不含后者；若要引 (iii) 的论证，补 :535–540。输入表「CM22-L1.3 … 证明 184–275」承自正式记录，在默认模式抽取里该证明文本交错在 :184–225 与 :267–270（:256–265 是 Lemma 1.1），不算错，但可注明「抽取交错」。
- **N-04（MINOR，可选加固）** 定理 C 第 1 步经 CM22「Explicitly, its domain …」的 (17)(18) 判定 $\beta\in\mathrm{Dom}(W_{sa})$。按 CM22 的原始定义 $L_\beta=\bigcap\ker L_{\beta\pm}\cap\bigcap\ker L_{\widehat\beta\pm}$，可一行直接核：$\Omega(\beta,\beta)=0$（$\beta$、$W_{\max}\beta$ 实），$\Omega(\beta,\widehat\beta)=\tfrac1i(\langle q\beta,\widehat\beta\rangle-\langle\beta,\mathcal F(q\beta)\rangle)=\tfrac1i(\langle q\beta,\widehat\beta\rangle-\overline{\langle q\beta,\widehat\beta\rangle})=0$（$W_{\max}$ 与 $\mathcal F$ 交换、$\widehat\beta$ 偶、$\langle q\beta,\widehat\beta\rangle$ 实）。加上这一行后第 1 步不再依赖显式边界条件描述的「例行验证」地位。
- **N-05（MINOR，措辞）** 定理 B(e) 消费 S-HERMITE-DEFICIENCY (b) 的演绎方向（(4,4)＋CLASSIC-JacobiDeficiency＋全指标 Hermite 张成上的闭包＝$W_{\min}$）。其来源文件 extension-flow.md §3.2 把「每条链不定」标为 NUM。建议在 (e) 中加一句：所用的是记录 concl (b) 的演绎读法，奇扇区一半的闭包识别由 §4.4(c) 的同一论证（把 $h_{2m}$ 换成 $h_{2m+1}$）得到，从而 $(4,4)\Rightarrow(1,1)^{\times4}$ 的全部环节除 CM22-L1.1 外自含。
- **N-06（MINOR，证据复现）** §5 (F) 的 $M=400$ 部分和：我以 30 位与 40 位两种精度复算均得 $613.5317$，证据文件为 $613.5278$（$M=50,100,200$ 三处到 8 位一致）；差异在第五位有效数字，应是末端求和范围约定不同。不承重，但建议脚本注明 $M$ 处所用的 $b_m$ 截止。
- **N-07（MINOR，入库准备）** 文本含读者层禁用的相对时间词与编号词（「本次记录」「本文件」「待复核」「首个」等，00-PROTOCOL-WRITE.md §6 的 T-RELTIME／T-ROUND）；在 Library 内无妨，但日后按 §3 写成 attempt 文件与 THM 记录时须改写，并补 attempt 头部。命题 E 作为 CCM24-T3.1 的「补注」要按 §11 L-DIRECT 追加台账行（定位 tex:518–520、555）。
- **N-08（MINOR，措辞）** 定理 C 陈述「由唯一的 von Neumann 参数 $\theta_r\in U(1)$ 确定」：$\theta_r$ 的取值依赖 $\ker(T^*\mp i)$ 中单位向量的归一化选择；证明未声称其值，故无实害，但建议注明「相对于一组固定的归一化亏向量」。

## §4 覆盖判断

定理 A（公共核 $c_{00}\leftrightarrow D_0$ 上形式作用逐元相等，相位 $i^m$ 明确）、命题 E（$V$ 与 CCM24 的 $\mathcal V$ 的精确关系 $\mathcal VVe_m=p_m$，即 C 路线的实多项式基正是 CCM24 规范形的基）、定理 B（公共核的闭包是 $W_{\min}^+$，不是 $W_{sa}^+$；子扇区亏指数 $(1,1)+(1,1)$）、定理 C 与推论 D（$W_{sa}^+$ 的定义域在序列侧为 $\mathrm{Dom}(T_0)\dotplus\mathrm{span}\{b^{(0)},b^{(1)}\}$，边界条件 (10)）合起来**完整覆盖** UNVER-C-PROLATE-REALIZATION 子问题 (ii) 所要求的「$\mathcal P=\varnothing$、$\sigma=\tfrac12$ 时经 CCM24 酉变换与 CM22-T1.6 的 $W_{sa}$ 对应」，并且按 HANDOFF 的要求分清了全 $L^2$、偶扇区、Fourier 子扇区，以及公共稠密域与延拓核的区别。(ii) 字面的「在公共核上对应」被证明精确化为：$c_{00}$ 上形式对应（定理 A），而 $c_{00}$ 不是 $T_{sa}$ 的核，$T_{sa}$ 的核是 $c_{00}+\mathrm{span}\{b^{(0)},b^{(1)}\}$——这是对 (ii) 的完整回答而非收窄。

**建议定标：O1 本地 reviewed**（$\mathcal P=\varnothing$、$\sigma=\tfrac12$ 的完整偶扇区字典），子问题 (ii) 本地 resolved；(i)（一般有限 $\mathcal P$、$\sigma>0$ 的亏指数）与 (iii)（原截断 $E_NWE_N$ 的强预解行为）仍 unresolved，正式 audit_twenty_seven 索引不变。若主线程采纳 N-01～N-05 的文字修改，属非实质修改，不需增量复核；若改动第 1 步或 (e) 的论证结构（N-04、N-05 为可选），按规则做一次增量复核即可。

**仍未证（证明自己已声明、本复核确认不属 (ii) 的验收条件）：** von Neumann 参数 $\theta_r$ 的值；$\kappa_m$ 与 $(Wb)_m$ 的渐近（数值上 $\lvert(Wb)_m\rvert m^{3/4}$ 有界，未证）；$\mathrm{Dom}(T_0)$ 的逐项渐近刻画；奇扇区的对应字典（不在 (ii) 范围内，但 O3 可能需要）。

## §5 独立计算记录

脚本均在 /home/user/work/o1-review/reviewer-scratch/（check_o1.py、check_o1b.py、check_o1c.py、check_o1d.py、chain_lc.py、showrec.py），mpmath 30 位（check_o1d.py 为 40 位），Hermite 函数由 $\varphi_n$ 的三项递推与 $h_n=(2\pi)^{1/4}\varphi_n(\sqrt{2\pi}x)$ 独立生成，不复用证据脚本的任何代码。

1. $\{h_n\}$ 规范正交（$n,k<7$）残差 $1.2\times10^{-34}$；(13) 残差 $7.9\times10^{-31}$；(14) 残差 $2.0\times10^{-31}$。
2. $\langle Sh_{2m},h_{2m'}\rangle$（$m,m'\le4$，求积）：纯虚三对角，$(m,m+1)$ 元 $+ia_m$；$V^*SV$ 与实 $J$（$a_m=\sqrt{(m+1)(m+\tfrac12)}$）残差 $8.2\times10^{-35}$。
3. $\langle W_\lambda h_{2m},h_{2m'}\rangle$（$\lambda=1,\sqrt2$，$m,m'\le4$）经相位后与 (5) 残差 $6.3\times10^{-30}$；对角闭式残差同量级；未加相位时 $(0,2)$ 元 $=+1.2247=\sqrt{3/2}$、$(1,3)$ 元 $=+4.7434=\tfrac14\sqrt{360}$、$(0,0)$ 元 $=2\pi\lambda^2-\tfrac34$、$(1,1)$ 元 $=10\pi\lambda^2-\tfrac{15}4$，与 CCM24 (explicitjac1)(explicitjac2) 一致。
4. $\int w\,dt=8.88576587631673=2^{3/2}\pi$；$\int dm=1$；对 $dm$ 的 Stieltjes 正交化得 $a_m$ 与 $\sqrt{(m+1)(m+\tfrac12)}$ 到 12 位一致（$m\le5$）；$\lvert\mathcal P_m^{\rm CCM24}-i^mp_m\rvert\le1.2\times10^{-28}$；$\mathcal P_m$ 关于 $dm$ 的正交归一残差 $1.7\times10^{-29}$；首项系数与 (16) 一致（$m\le5$）；$\mathcal P_1(1)=1.41421i$。
5. $\Omega$ 配对（具体光滑截断 $\alpha$：在 $[\tfrac34\lambda,\tfrac54\lambda]$ 上恰为 $\log\lvert\lambda^2-x^2\rvert$，支撑在 $(\tfrac12\lambda,\tfrac32\lambda)$，该段用 $(p\alpha')'=2$ 精确、其余段数值微分）：$\lambda=1$：$i\Omega(\alpha,\beta)=4.0$，$i\Omega(\alpha,\widehat\beta)=-1.7\times10^{-32}$；$\lambda=1.3$：$5.2$、$7.9\times10^{-33}$，$[\alpha,\widehat\beta]$ 在 $\lambda\pm10^{-6}$ 两侧 $-0.591893$、$-0.591935$，极限 $2\lambda\widehat\beta(\lambda)=-0.591914$。
6. (18) 对 $\widehat\beta$ 在四个点上 $\le9\times10^{-30}$。
7. $\kappa_m$（求积）vs $2I_m$（递推 (11)）$m<12$：残差 $9.9\times10^{-32}$；$\kappa_{0..3}=1.174712,0.685293,0.192076,-0.186632$（$\lambda=1$）。
8. $(Wb)_m$ 恒等式残差 $4.7\times10^{-30}$（30 位）／$1.7\times10^{-39}$（40 位）；$\sum_{m<M}\lvert(Wb)_m\rvert^2$：$594.49701,603.55855,609.37864,613.53172$；无相位 $b'$：$1.06\times10^5,2.13\times10^6,2.80\times10^7,3.50\times10^8$。
9. 非承重的一致性旁证：两条偶扇区链在 $z=i$ 的正交多项式平方和（$\lambda=1$，双精度递推至 $2\times10^6$ 项）收敛：$r=0$ 链 $16578.5\to17175.7$，$r=1$ 链 $5220.9\to5409.1$，$\lvert P_K(i)\rvert\to0$，与 S-HERMITE-DEFICIENCY 的「每条链极限圆 $(1,1)$」一致。
10. 判断形成后对照主线程证据文件：(A)–(G) 各项结论与我的计算一致（(F) 的 $M=400$ 见 N-06）；route-c-o1-dictionary-route-analysis.md 的机制选择与范围核读与证明正文一致，未发现证明依赖该分析中未写入证明的任何断言。

除本报告（/home/user/work/o1-review/full-review-report.md）与 /home/user/work/o1-review/reviewer-scratch/ 下的复核脚本外，我没有写入其它任何文件；只读工作区 /home/user/work/o1-review/full-review/ 未被修改。
