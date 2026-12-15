> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five continuation 02 — delayed orbital witnesses with a cubic remainder

**Status: `proved_pending_review`.** All new results here are analytic drafts; independent review and formal admission have not occurred. The numerical checks are not premises. **audit_five remains partial:** the explicit family thresholds below are not proved to cover every class-C configuration. No statement about the infinite off-line case, unconditional NX, or RH is made.

**Sole plan:** `route-a/rh-nx/PLAN.md`. **Opening research head:** `c04afe4145f4c5c42f01e4e7ad44445908b37d4d`. **Opening main:** `d4f2bd3b965df64ea12ed56bf273449147c93bc0`. The research branch remains `codex/rh-nx-audit_four-sequential`.

## 0. Source reconciliation and result map

Two distinct C1 records were present at opening. They must not be confused merely because both call themselves continuation 1.

- **LC1:** the recovered attachment `RH-NX-R05C1-2026-10-15.zip`, whose principal manuscript is `audit_five-hpl-continuation-01.md`. It contains the exact pairing determinant, the four-dimensional invariant, and the general weighted-centroid transfer. The original principal files are preserved under `route-a/rh-nx/archive/r05c1-recovery-local`. Its old failed-publication receipt remains historical, not a statement about this turn's operations.
- **RC1:** the already published `route-a/rh-nx/rounds/R05c1-witness-extensions.md` at the opening research head. It contains group-angle bounds, whole-group gluing, an alternative small-damping threshold, two exact-rational computer-assisted boxes, and a masked-contact example. It is not a byte-identical publication of LC1. It and its evidence are unchanged.

The recovered ZIP's CRC check and all 31 manifest entries passed. These are research-package checks, not audit_thirty archive verification. Current main contains RC1 and differs from the opening research head only outside `rh-nx` and the formal baseline, according to the opening comparison. No merge or reset is used. The old E1.2 preparation prompt does not replace the explicit current NX-implies-RH task or its full-round workflow.

The new work develops a second-order block representation with an explicit cubic operator error. A delay by an integer number of carrier periods makes the relevant comparison matrix have nonnegative off-diagonal entries. This proves a family theorem for arbitrary fixed finite offsets and positive weights, including exact ties, without an internal spectral-gap hypothesis. Combining a uniform two-frequency specialization with LC1's invariant also removes the earlier factor-two multiplicity restriction for an explicit intermediate family.

| Local result | Content | Mathematical boundary |
|---|---|---|
| N1 | Exact rotated Gram representation and explicit cubic Gram error | Fixed offsets; constants stated |
| N2 | Orthogonal second-order block reduction and explicit cubic operator error | Keeps entire positive and negative blocks |
| W1 | Delayed-phase witness for every fixed finite offset/weight family at an explicit sufficiently large carrier | Threshold depends on offsets and weights |
| W2a–W2 | Balanced and unbalanced two-frequency results; all positive weight ratios for tau >= 2048 | Specific intermediate-scale family |
| O1 | Exact zero of the undelayed second-order margin for a partially tied configuration | Not a counterexample to HPL |
| T1 | Controlled transfer to internally close groups around the new reference families | Explicit fixed-phase variance error |
| Finite addendum | Complete-Weil contact for the enlarged union | Unrestricted finite exclusion remains open |

audit_five L5 and L8 are reused with pending-review status, not restarted. RC1's masked-contact obstruction remains in force. In particular this paper does not assume that every opposite-extreme contact changes sign.

## 1. Exact object and scaling

For real L2(0,infinity), distinct positive frequencies gamma_q, damping delta>0, and positive integer multiplicities m_q, retain

\[
F_q(u)=\int_0^\infty u(t)e^{-(\delta+i\gamma_q)t}\,dt,
\qquad H_\theta(u)=2\Re\sum_qm_qe^{i\theta_q}F_q(u)^2,
\]
\[
h(\theta)=\lambda_{\max}(H_\theta)+\lambda_{\min}(H_\theta),
\quad H(a)=H_{(2\gamma_q a)_q}.
\tag{1.1}
\]

The associated real symmetric kernel is

\[
k_a(x+y)=2e^{-\delta(x+y)}\sum_qm_q\cos(\gamma_q(2a-x-y)).
\tag{1.2}
\]

The finite exponential span V has dimension 2K, and the restriction has inertia (K,K), by the existing corpus C1 / audit_four exact-coordinate result. The full-space zero spectrum on V-perp changes neither extreme. All norms of finite matrices below are Euclidean operator norms, unless explicitly identified otherwise. Transposes are real transposes in the new block construction.

Fix distinct offsets and positive weights

\[
0=c_1<c_2<\cdots<c_K,\qquad m_q>0.
\]

The new family is

\[
\boxed{\gamma_q=\delta(\tau^2+c_q\tau),\qquad \varepsilon=1/\tau.}
\tag{1.3}
\]

Integer weights are the intended application; the analytic arguments also allow positive real weights. The offsets and weights are fixed before a threshold in tau is selected. For any integer n>=0 put

\[
\alpha=\pi/4+\pi n,\qquad a=\alpha/(\delta\tau^2).
\tag{1.4}
\]

This is an actual real orbital parameter. The phase of the lowest frequency is pi/2 modulo 2pi; the other phases are pi/2+2alpha c_q/ tau modulo 2pi. They are not independently prescribed ambient-torus phases.

The unitary scaling v(x)=delta^(-1/2)u(x/delta) gives

\[
\boxed{h_{\delta,\gamma}(a)=\delta^{-1}h_{1,\gamma/\delta}(\delta a).}
\tag{1.5}
\]

Indeed each F_q scales by delta^(-1/2), and the norm is unchanged. We therefore prove the block estimates for delta=1. Let kappa_q=epsilon^(-2)+c_q epsilon^(-1), a=alpha epsilon^2, and s_q=m_q/2. Write S=diag(s_q), s=max s_q and s_0=min s_q>0. The symbols S, s and s_0 in this manuscript are not the formal corpus's zero layers.

## 2. N1: exact rotated Gram model and its cubic error

Use the real functions

\[
f_{q,c}(t)=e^{-t}\cos(\kappa_q(t-\alpha\varepsilon^2)),
\quad f_{q,s}(t)=e^{-t}\sin(\kappa_q(t-\alpha\varepsilon^2)),
\]

ordered with all cosine functions first and all sine functions second. If G is their real Gram matrix, the moment-coordinate form matrix is diag(2m_q,-2m_q). Thus the exact finite spectrum is that of

\[
L=(I+R)^{1/2}Q(I+R)^{1/2},\qquad
R=4G-I,\quad Q=\begin{pmatrix}S&0\\0&-S\end{pmatrix}.
\tag{2.1}
\]

This follows by the same Gram similarity used in audit_four/audit_five: the coefficient-space spectrum is M G, with M=4Q, similar to (4G)^(1/2)Q(4G)^(1/2). No change to the underlying Hankel form is made.

Let U be the K-by-K all-ones matrix, and define real matrices

\[
Z_{pq}=\frac{2}{c_q-c_p}\ (p\ne q),\quad Z_{pp}=0,
\]
\[
(X_\alpha)_{pq}=\frac4{(c_p-c_q)^2}+2\alpha\ (p\ne q),
\quad (X_\alpha)_{pp}=0.
\tag{2.2}
\]

Here Z is skew-symmetric and X_alpha is symmetric. Put

\[
R_1=\begin{pmatrix}0&Z\\-Z&0\end{pmatrix},\qquad
R_2=\begin{pmatrix}X_\alpha+U&0\\0&X_\alpha-U\end{pmatrix}.
\tag{2.3}
\]

The following constants depend only on the fixed offsets and alpha:

\[
a_1=\max_p\sum_{q\ne p}\frac2{|c_q-c_p|},\qquad
a_2=K+\max_p\sum_{q\ne p}\left(\frac4{(c_q-c_p)^2}+2\alpha\right).
\tag{2.4}
\]

For nonzero d and z>=0 define

\[
D_c(d)=\alpha^2+\alpha^3d^2/6+8/d^4+4\alpha/d^2,
\quad D_s(d)=\alpha^2|d|/2+2\alpha/|d|+4/|d|^3,
\]
\[
S_c(z)=z/4+\alpha^2z^2/4+\alpha z/2+1/2,
\quad S_s(z)=\alpha z/2+1/2.
\tag{2.5}
\]

Use D_c(0)=D_s(0)=0 solely to simplify the finite sums below, not as limits of these functions. Set

\[
a_3=2\max_p\sum_q\big[D_c(c_q-c_p)+D_s(c_q-c_p)
                      +S_c(c_p+c_q)+S_s(c_p+c_q)\big].
\tag{2.6}
\]

### Lemma N1 — Cubic Gram remainder

For 0<epsilon<=1 and alpha as in (1.4),

\[
\boxed{\|R_1\|\le a_1,\quad\|R_2\|\le a_2,\quad
\|R-\varepsilon R_1-\varepsilon^2R_2\|\le a_3\varepsilon^3.}
\tag{2.7}
\]

**Proof.** Direct integration gives

\[
C(w,a)=\int_0^\infty e^{-2t}\cos(w(t-a))dt
       =\frac{2\cos(wa)+w\sin(wa)}{4+w^2},
\]
\[
T(w,a)=\int_0^\infty e^{-2t}\sin(w(t-a))dt
       =\frac{w\cos(wa)-2\sin(wa)}{4+w^2}.
\tag{2.8}
\]

For a difference frequency w=d/epsilon, a=alpha epsilon^2, the inequalities |sin x-x|<=|x|^3/6, |cos x-1|<=x^2/2 and |sin x|<=|x| show

\[
|C(d/\varepsilon,a)-\varepsilon^2(2/d^2+\alpha)|
 \le D_c(d)\varepsilon^4,
\]
\[
|T(d/\varepsilon,a)-\varepsilon/d|
 \le D_s(d)\varepsilon^3.
\tag{2.9}
\]

For clarity, subtract the leading numerator 2+alpha d^2 in C. Its trigonometric error divided by d^2 is at most (alpha^2+alpha^3 d^2/6)epsilon^2; changing 1/(d^2+4epsilon^2) to 1/d^2 contributes at most (8/d^4+4alpha/d^2)epsilon^2. This proves the first bound with its outside factor epsilon^2. The second bound follows by separating the cosine error, the denominator error and the sine term, giving respectively alpha^2|d|/2, 4/|d|^3 and 2alpha/|d|.

For a sum frequency w=(2+z epsilon)/epsilon^2, write b=2+z epsilon>=2. Since cos(2alpha)=0 and sin(2alpha)=1,

\[
C(w,a)=\frac{\varepsilon^2 b\cos(\alpha z\varepsilon)
                   -2\varepsilon^4\sin(\alpha z\varepsilon)}{b^2+4\varepsilon^4},
\]
\[
T(w,a)=\frac{-\varepsilon^2 b\sin(\alpha z\varepsilon)
                   -2\varepsilon^4\cos(\alpha z\varepsilon)}{b^2+4\varepsilon^4}.
\]

It follows that

\[
|C(w,a)-\varepsilon^2/2|\le
 z\varepsilon^3/4+\alpha^2z^2\varepsilon^4/4
                  +\alpha z\varepsilon^5/2+\varepsilon^6/2
 \le S_c(z)\varepsilon^3,
\]
\[
|T(w,a)|\le\alpha z\varepsilon^3/2+\varepsilon^4/2
 \le S_s(z)\varepsilon^3.
\tag{2.10}
\]

The zero difference frequency has C(0,a)=1/2 and T(0,a)=0 exactly. Product-to-sum gives 4G_cc=2(C_diff+C_sum), 4G_ss=2(C_diff-C_sum), and 4G_cs=2(T_sum+T_(q-p)). Inserting (2.9)–(2.10) yields (2.3). The maximum absolute row sum of the symmetric remainder is at most a_3 epsilon^3. The same row argument bounds R_1 and R_2. QED.

## 3. N2: second-order block reduction with no internal gap

Define

\[
B=\tfrac12(SZ-ZS),\qquad
Y_{pq}=B_{pq}/(s_p+s_q),\qquad
K_0=\begin{pmatrix}0&-Y\\Y&0\end{pmatrix}.
\tag{3.1}
\]

B and Y are symmetric; K_0 is skew-symmetric. Only the strictly positive sums s_p+s_q occur as denominators, never differences of two weights. Let

\[
V_0=\tfrac12(SU+US),
\]
\[
C_\alpha=\tfrac12(SX_\alpha+X_\alpha S)
 +\tfrac14 ZSZ+\tfrac18(Z^2S+SZ^2)+\tfrac12(BY+YB).
\tag{3.2}
\]

The symbol V_0 is a K-by-K comparison matrix, not the exponential span V. Every entry of V_0 is positive: (V_0)_pq=(s_p+s_q)/2.

Here is a completely explicit error budget. Define

\[
v=a_1+2,\quad w_1=a_1/2,\quad w_2=a_2/2+a_1^2/8,
\]
\[
w_3=a_3/2+(a_2+a_3)(v+a_1)/8+v^3/2,
\]
\[
\ell_3=s(3w_3+2w_1w_2+w_2^2),\quad
k=a_1/2,\quad p=sa_1,\quad f=s(a_2+a_1^2/2),
\]
\[
\boxed{C_*=\ell_3+\tfrac43 sk^3+2k^2p+2kf,\qquad E_2=f+pk.}
\tag{3.3}
\]

Let

\[
\varepsilon_{\rm aux}=\min\left\{1,\frac1{1+a_2},\frac1{\sqrt{1+a_3}},
\frac1{2v},\frac1{4(1+w_1)},\frac1{2\sqrt{1+w_2}}\right\}.
\tag{3.4}
\]

### Lemma N2 — Exact spectrum within a cubic error of two retained blocks

For 0<epsilon<=epsilon_aux, the orthogonal matrix O=exp(epsilon K_0) satisfies

\[
\boxed{O^TLO=
\begin{pmatrix}
S+\varepsilon^2(C_\alpha+V_0)&0\\
0&-S+\varepsilon^2(-C_\alpha+V_0)
\end{pmatrix}+E_3,
\qquad\|E_3\|\le C_*\varepsilon^3.}
\tag{3.5}
\]

Furthermore ||C_alpha+V_0|| and ||C_alpha-V_0|| are at most E_2.

**Proof, square root.** The first four restrictions in (3.4) and N1 imply ||R||<=v epsilon<=1/2: epsilon a_2<=1 and epsilon^2 a_3<=1. The scalar third-order Taylor bound for sqrt(1+x) on |x|<=1/2 has remainder at most |x|^3/2. By the finite self-adjoint spectral theorem,

\[
W=(I+R)^{1/2}=I+\varepsilon W_1+\varepsilon^2W_2+\Delta W,
\]
\[
W_1=R_1/2,\quad W_2=R_2/2-R_1^2/8,
\quad\|\Delta W\|\le w_3\varepsilon^3.
\tag{3.6}
\]

Indeed ||R-epsilon R_1||<=epsilon^2(a_2+a_3), while ||R||+epsilon||R_1||<=epsilon(v+a_1); their product bounds ||R^2-epsilon^2R_1^2||. The error from R/2 contributes a_3/2, this squared term contributes (a_2+a_3)(v+a_1)/8, and the scalar Taylor remainder contributes v^3/2. Also ||W_i||<=w_i. The last two restrictions of (3.4) give ||I+epsilon W_1+epsilon^2W_2||<=3/2; ||W||<=sqrt(3/2)<3/2. Comparing the finite products WQW and the corresponding truncated product therefore gives

\[
L=Q+\varepsilon P+\varepsilon^2F+E_L,
\quad\|E_L\|\le\ell_3\varepsilon^3,
\]
\[
P=\tfrac12(R_1Q+QR_1),\qquad
F=\tfrac12(R_2Q+QR_2)+\tfrac14R_1QR_1
                   -\tfrac18(R_1^2Q+QR_1^2).
\tag{3.7}
\]

The two omitted cubic cross products have total bound 2s w_1w_2 epsilon^3, and the quartic product is bounded by s w_2^2 epsilon^3. This explains every term of ell_3. In particular ||P||<=p and ||F||<=f.

**Proof, orthogonal conjugation.** Direct multiplication gives

\[
P=\begin{pmatrix}0&B\\B&0\end{pmatrix},\qquad [Q,K_0]=-P.
\tag{3.8}
\]

Since |Y_pq|<=|Z_pq|/2, ||K_0||<=k. Conjugation by exp(tK_0) is an isometry on operator norms. Taylor's theorem with an integral remainder for A -> exp(-tK_0)A exp(tK_0) gives the following errors: at order two for Q, at most (4/3)sk^3 epsilon^3; at order one for epsilon P, at most 2pk^2 epsilon^3; at order zero for epsilon^2 F, at most 2kf epsilon^3. This follows from ||[A,K_0]||<=2k||A|| and the integral factors 1/6, 1/2 and 1. No uncontrolled infinite commutator series is used.

The first-order term cancels. The second-order term is F+[P,K_0]/2. Multiplication using (2.3) gives exactly diag(C_alpha+V_0,-C_alpha+V_0), with C_alpha as in (3.2). Its norm is at most f+pk=E_2. The unchanged norm of the conjugated E_L plus the three Taylor errors gives C_* and (3.5). QED.

All K positive and K negative coordinates are retained. In particular a small gap or an exact tie between two positive eigenvalues is not replaced by an assumed gap or by flattening the true perturbed spectrum.

## 4. W1: delayed carrier phase proves a positive margin

Define C_base by the algebraic formula (3.2) with X_0, that is, with its 2alpha off-diagonal contribution set to zero. This is only a definition of an auxiliary matrix; N1 is not asserted at the inadmissible physical phase alpha=0. For p!=q,

\[
(C_\alpha)_{pq}=(C_{\rm base})_{pq}+\alpha(s_p+s_q).
\tag{4.1}
\]

Choose any integer

\[
\boxed{n\ge \max\left\{0,\max_{p\ne q}
       \frac{-(C_{\rm base})_{pq}}{s_p+s_q}\right\},
\qquad \alpha=\pi/4+\pi n.}
\tag{4.2}
\]

All constants in sections 2–3 are now evaluated at this alpha. Define

\[
\boxed{\varepsilon_0=
\min\left\{\varepsilon_{\rm aux},\sqrt{\frac{s_0}{2E_2}},
                                  \frac{s_0}{2C_*}\right\}>0,
\qquad T(c,m)=\varepsilon_0^{-1}.}
\tag{4.3}
\]

### Theorem W1 — Arbitrary fixed finite intermediate-offset families

For every fixed K>=2, offsets 0=c_1<...<c_K, and positive weights m_q, with n, alpha and T as above, every delta>0 and every real tau>=T(c,m) satisfy

\[
\boxed{
 h_{\delta,\,\delta(\tau^2+c\tau)}
    \left(\frac{\alpha}{\delta\tau^2}\right)
 \ge\frac{m_{\min}}{2\delta\tau^2}>0.}
\tag{4.4}
\]

There is no relation-lattice, unique-weight, internal spectral-gap, or one-dominant-group hypothesis. T is explicit and finite; it may be large and depends on the offsets and weights. A common positive rescaling of all weights does not change T.

**Proof.** Since pi/4-1/2>0 and pi n>=n, (4.2) implies

\[
(C_\alpha-V_0)_{pq}=(C_{\rm base})_{pq}
              +(\alpha-1/2)(s_p+s_q)\ge0\quad(p\ne q).
\tag{4.5}
\]

Put A_minus=S+epsilon^2(C_alpha-V_0) and A_plus=S+epsilon^2(C_alpha+V_0). The E_2 bound and (4.3) make both positive definite, with least eigenvalue at least s_0/2. Thus the sum of extremes of the block matrix in (3.5) is lambda_max(A_plus)-lambda_max(A_minus).

A real symmetric matrix with nonnegative off-diagonal entries has a componentwise nonnegative unit top eigenvector. To see this without a separate Perron theorem, take a maximizing unit Rayleigh vector x; replacing it by |x| does not decrease any off-diagonal contribution and preserves diagonal contributions and norm. The resulting maximizer v>=0 is a top eigenvector by the finite spectral theorem. For this v of A_minus,

\[
v^TV_0v\ge\sum_qs_qv_q^2\ge s_0.
\]

The Rayleigh principle therefore gives

\[
\lambda_{\max}(A_{\rm plus})-\lambda_{\max}(A_{\rm minus})
\ge2\varepsilon^2v^TV_0v\ge2s_0\varepsilon^2.
\tag{4.6}
\]

Changing each extreme by at most ||E_3||, (3.5) gives h>=2s_0 epsilon^2-2C_* epsilon^3>=s_0 epsilon^2. Scaling (1.5) proves (4.4). All comparisons are two-sided where required; no two trial-function upper bounds have been subtracted. QED.

**Interpretation.** The delay n is a whole number of periods in the lowest orbital phase. It changes the beneficial difference-frequency part of C_alpha while retaining the positive sum-frequency matrix V_0. It is not a diagonal-circle translation assumed to be in a class-C closure. The actual parameter (1.4) generates all phases simultaneously.

For rational fixed offsets, this theorem includes infinitely many genuinely odd-relation configurations. For example with c=(0,1), every integer tau has the relation (tau+1,-tau), of coefficient sum one. With several arbitrary fixed offsets the theorem does not require checking any relation at all.

## 5. W2: all weight ratios in the two-frequency intermediate family

### Corollary W2a — Balanced weights, uniform carrier threshold

If K=2, c=(0,1), min(m_1,m_2)/max(m_1,m_2)>=1/2 and tau>=2048, then n=0 is permitted and

\[
h\left(\frac{\pi}{4\delta\tau^2}\right)
\ge\frac{m_{\min}}{2\delta\tau^2}>0.
\tag{5.1}
\]

The bound is uniform in the weight ratio over this closed interval and in their common scale, including equality of the weights.

**Proof.** In dimension two, ZSZ, Z^2S+SZ^2 and BY+YB are diagonal. Hence

\[
(C_\alpha-V_0)_{12}
=\frac{s_1+s_2}{2}(4+2\alpha-1)>0
\]

at alpha=pi/4, so n=0 works. Using alpha<4/5 in the explicit constants,

\[
a_1=2,\quad a_2<8,\quad
 a_3\le59/2+18\alpha+(11/2)\alpha^2+\alpha^3/3<48.
\]

Thus v=4, w_1=1, w_2<9/2, w_3<98, and

\[
\ell_3/s<323.25,\quad k=1,\quad p/s=2,\quad f/s<10,
\quad C_*/s<350<360,\quad E_2/s<12.
\]

Because s_0/s>=1/2, the most restrictive margin condition is certainly met by epsilon<=1/1440. The six auxiliary restrictions and the positive-block restriction are also met at epsilon<=1/2048: their respective lower bounds include 1/9, 1/7, 1/8, 1/8, 1/(2sqrt(11/2)) and 1/sqrt(48), in addition to 1. Apply the proof of W1. QED.

### Lemma W2b — Strongly unequal weights, either assignment

For c=(0,1), tau>=32 and m_high>=2 m_low>0, the orbital phase

\[
a_* =\frac{\arctan(\gamma_{\rm high}/\delta)}{2\gamma_{\rm high}}
\]

satisfies

\[
\boxed{h(a_*)>\frac15\frac{m_{\rm high}}
                           {\sqrt{\delta^2+\gamma_{\rm high}^2}}.}
\tag{5.2}
\]

Here “high” denotes the larger weight, not necessarily the larger frequency.

**Proof.** Use LC1 C3.2, whose exact four-dimensional identity, Cauchy-minor expression and positive-trace argument allow relabelling the larger weight as index 1. To specify every consumed condition, set r_m=m_low/m_high<=1/2 and r_p=p_low/p_high, with p_q=m_q/sqrt(delta^2+gamma_q^2). If the larger weight is on the upper frequency, r_p<= (1+1/tau)/2<=33/64; if on the lower frequency, r_p<=1/2. The normalized real-Gram deviation eta has the same bound eta<=2/tau+2/tau^2<13/200.

For the two minor factors X=(1-w)^(-2), direct substitution gives |w|<=4/tau<=1/8 for either ordering. Indeed |w|<=4(tau^2+tau+1)/(tau^2(2tau+1))<=4/tau. Therefore the LC1 errors z_qr obey

\[
z_{qr}\le17/49+64/(49\tau^4)<7/20.
\]

Its sufficient numerator is

\[
\mathcal B=1-r_m^2-r_m^2z_{12}-r_pz_{21}
                 -(2\eta-\eta^2)(1+r_p).
\]

The stated bounds give

\[
\mathcal B>\frac34-\frac7{80}-\frac{33}{64}\frac7{20}
                         -\frac{13}{100}\frac{97}{64}
=\frac{57}{200}.
\]

Consequently Bcal/(1+eta)^2>3800/15123>1/5, and LC1 C3.2 proves (5.2). This extends the already proved lower-frequency-heavy family to either assignment; it does not require re-proving the invariant. Its pending-review dependency is retained. QED.

### Theorem W2 — Every positive weight ratio, uniformly

For every delta>0, real tau>=2048 and positive integer m_1,m_2, the two-quartet family

\[
\boxed{\gamma_1=\delta\tau^2,\qquad
       \gamma_2=\delta(\tau^2+\tau)}
\tag{5.3}
\]

has a positive actual orbital witness. Use (5.1) when m_min/m_max>=1/2, and (5.2) otherwise. The proof is the exhaustive two-case division just given. The same result holds for positive real weights. For every integer tau>=2048 the frequency relation (tau+1,-tau) has sum one, so the theorem explicitly covers class C. Also (gamma_2-gamma_1)^2=delta gamma_1: this is the intermediate scale, not the separated-frequency limit of the old small-damping estimate.

The constant 2048 is a sufficient universal constant for this family, not asserted optimal. The theorem does not cover every pair of frequencies: it imposes the exact relation (5.3), although controlled perturbations can be transferred as below.

## 6. O1: why the undelayed higher-rank second-order margin can vanish

This exact limitation explains why the phase choice in W1 is substantive. For a fixed alpha=pi/4+pi n, let J be the indices of the largest s_q=s_*. The block reduction implies

\[
\lim_{\tau\to\infty}\delta\tau^2h\left(\frac{\alpha}{\delta\tau^2}\right)
=\lambda_{\max}((C_\alpha)_{JJ}+s_*U_J)
 -\lambda_{\max}((C_\alpha)_{JJ}-s_*U_J).
\tag{6.1}
\]

To justify this formula, if there are smaller weights they have a fixed positive gap from s_*. In the K-dimensional positive block the off-J coupling is O(epsilon^2), so the elementary extremal block estimate gives an O(epsilon^4) error after compression to J. If every weight is maximal the compression is the full block. The O(epsilon^3) error from N2 becomes O(epsilon) after division by epsilon^2. No uniform statement as a nonzero weight gap tends to zero is used for this limit, and W1 itself does not rely on the limit.

### Proposition O1 — An exact zero leading margin for a partial tie

Take

\[
c=(0,1/10,21/10,22/10),\quad m=(1,2,2,1),\quad \alpha=\pi/4.
\tag{6.2}
\]

Then the right side of (6.1) is exactly zero.

**Proof.** Here J={2,3} and s_*=1. For i,j in J, direct simplification of (3.2) gives

\[
(C_\alpha)_{ij}=s_*(X_\alpha)_{ij}
 +\sum_k\frac{s_*s_k}{s_*+s_k}Z_{ik}Z_{kj}.
\tag{6.3}
\]

Reflection of the offset list about 11/10 leaves the weights fixed, so the two diagonal entries of this J block agree; call them d_*. Its off-diagonal entry is

\[
b=1+\pi/2-\frac{800}{63}<-1.
\]

Indeed each outer index contributes -4/[3(1/10)(21/10)], and their sum is -800/63. Since V_0 restricted to J is U_J, the maxima of C_J+U_J and C_J-U_J both equal d_*-b: their off-diagonal entries b+1 and b-1 are negative. This proves the asserted equality. QED.

Thus a universal strictly positive lower bound for the *undelayed second-order margin* is false, even with integer weights. This is not a proof that h at a finite tau is zero or nonpositive, and not a counterexample to HPL. Numerical negative values at some undelayed parameters are separately recorded as NUM. Delaying the orbital phase as in W1 makes the full C_alpha-V_0 off-diagonal nonnegative and supplies a positive margin for sufficiently large tau. RC1's separate exact masked-contact construction concerns another local spectral question and remains unchanged.

## 7. T1: transfer to separated groups without one dominant group

LC1 C4.1 compares actual frequencies to their weighted group centroids at the same real parameter:

\[
|h(a)-h_{\rm ref}(a)|\le2V_2\sqrt{K_\delta(a)},\quad
V_2=\sum_j\sum_{q\in I_j}m_q(\gamma_q-g_j)^2,
\]
\[
K_\delta(a)=\int_0^\infty r e^{-2\delta r}(r-2a)^4dr.
\tag{7.1}
\]

For 0<=delta a<=1/2 its bound is sqrt(15/2)V_2/delta^3. This equality of first moments and explicit second-moment error, not uncontrolled frequency collapse, is the input.

### Corollary T1 — New reference families and close internal splittings

Suppose the group centroids and total group weights M_j satisfy W1, with witness a=alpha/(delta tau^2), and tau^2>=2alpha. If

\[
\boxed{V_2\le\frac{M_{\min}\delta^2}{4\sqrt{15/2}\,\tau^2},}
\tag{7.2}
\]

then the actual, unchanged configuration satisfies

\[
\boxed{h(a)\ge\frac{M_{\min}}{4\delta\tau^2}>0.}
\tag{7.3}
\]

The same statement applies to the balanced W2a reference without its general T(c,m) threshold, since tau>=2048 verifies that specialization. The proof subtracts the (7.1) error, at most half the proved reference margin. There is no one-dominant-group or internal simplicity requirement. General W2b references may also be transferred using their own margin in (7.1), without substituting the different W1 margin.

For an elementary class-C example let delta=1/10, tau=2048, and four weights all equal to one. Use the frequencies

\[
(419430.399999,\ 419430.400001,\ 419635.199998,\ 419635.200002).
\tag{7.4}
\]

Group the first two and the last two. The centroids are delta tau^2 and delta(tau^2+tau), each with weight 2. Their reference is covered by W2a. Here V_2=10^(-11), so its comparison error is less than 3*10^(-8), using sqrt(15/2)<3. The reference margin is 1/(delta tau^2)=10/4194304. Hence the actual h at pi/(4delta tau^2) is greater than 10^(-6). This is certified by the displayed elementary inequalities, not by a sampled eigenvalue.

The integer relation (419635199998,0,-419430399999,0) has frequency sum zero and odd coefficient sum 204799999. Thus the example is genuinely class C. For recurrence and finite assembly one fixes these actual frequencies; the comparison is not extrapolated along unbounded a using the centroids.

## 8. Quantifiers, unresolved regions, and rejected shortcuts

The main theorem fixes (c,m), then gives an explicit T(c,m) and works for all delta>0, tau>=T. This is not the same theorem as sufficiently small delta at fixed gamma. In (1.3) the internal differences grow as delta tau while the carrier grows as delta tau^2; old separate-extreme O(eta^2/delta) errors can remain the same order as the desired parity margin throughout this limit. N2 retains their second-order effect rather than discarding it.

An arbitrary given gamma can be written in the form (1.3) by taking tau=sqrt(gamma_1/delta) and c_q=(gamma_q/delta-tau^2)/tau. That identity does **not** prove tau>=T(c,m). At application to zeta, delta=Theta and all gamma_q are fixed data, not tunable parameters. No universal bound on the needed offsets, their separations, group sizes, or actual zero ordinates is imported.

Accordingly, remaining class C includes configurations failing the new thresholds, general two-quartet geometries not covered by W2 or older tests, and higher-rank interactions not controlled by the new normal form or reference transfer. W1 treats exact ties and arbitrarily close fixed offsets with a potentially large threshold; it gives no uniform limit as offsets collide. Strict negative dominance on an uncovered orbit closure and exceptional closure-only contacts have not been excluded.

An exploratory equal-weight K2 zero-phase scan suggested h(0)>0, but no proof for arbitrary equal-weight pairs was obtained; it is not a theorem in this package. The initial announcement of that candidate did not establish it. The final K2 result is W2 with its actual frequency-family and phase hypotheses. The seventh odd-trace-mean shortcut remains rejected. A proof of unrestricted finite exclusion cannot be inferred from these sufficient families or numerical successes.

## 9. Checks and finite-case handoff

The supplied numerical script checks the exact rotated model against unrotated real-Gram and signed-Cauchy assemblies, the Gram and operator remainders, the analytic phase-selection rule, a large-K partial-tie delay, both unbalanced assignments, and the grouped example. Three two-frequency cases have an additional Fourier-weighted quadrature assembly; one partial-tie case is repeated at 150 digits. These are author diagnostics, not interval certificates or independent review. Their output and limitations are in `route-a/rh-nx/rounds/R05c2-numerical-report.md`.

The finite addendum uses the original audit_five L8 recurrence and the admitted fixed-finite-configuration ASY-prime/contact interfaces. Every contribution to the complete Weil form stays present through those exact interfaces. The new results and all pending-review dependencies remain pending review. The formal corpus and original audit_four/audit_five/RC1 files are unchanged. The next mathematical work remains a full audit_five continuation, not audit_six.
