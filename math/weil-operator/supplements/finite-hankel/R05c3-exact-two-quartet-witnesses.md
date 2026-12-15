> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five continuation 03 — exact zero-phase witnesses beyond carrier thresholds

**Status: `proved_pending_review`.** The new results are analytic drafts, including explicitly displayed finite rational identities. Symbolic and floating-point checks are author checks, not independent review or formal admission. The general class-C HPL problem remains unresolved, and audit_five remains partial. No audit_six/WP-INF work is undertaken.

Repository: `Lorie-nyan/RH`. Research branch: `codex/rh-nx-audit_four-sequential`. Opening research SHA: `c91e599014e063df5850bc2f957c7f263db586e6`. Opening main: `d4f2bd3b965df64ea12ed56bf273449147c93bc0`. Sole plan: `route-a/rh-nx/PLAN.md`.

## 0. Scope, source reconciliation, and result map

The previous C2 manuscript explicitly left the general equal-weight two-quartet zero-phase candidate unproved. The principal new theorem below establishes it for **every positive damping and every two distinct positive frequencies**, without carrier, separation, or perturbative hypotheses. A computable positive margin enables unequal-weight and higher-rank grouped extensions. A different exact positive/negative decomposition covers arbitrary rank in a weighted low-frequency region. An exact integer-weight example shows why the equal-weight theorem cannot simply be extended by adding positive-gap summands.

The two C1 records remain distinct: **LC1** is `route-a/rh-nx/archive/r05c1-recovery-local/audit_five-hpl-continuation-01.md`; **RC1** is `route-a/rh-nx/rounds/R05c1-witness-extensions.md`. The new four-dimensional argument uses LC1's extremal invariant with an exact characteristic-polynomial anchor; it does not use either C1 small-damping bound or C2's carrier expansion. The grouping step uses LC1 C4.1 at the single parameter a=0. All pending-review dependencies retain that status. RC1's computer-assisted boxes remain separate prior subclasses; none is a premise of the new analytic branch.

| Result | New content | Boundary |
|---|---|---|
| S1 | Four-dimensional root-anchor sign test, with explicit margin | Exact coefficient conditions, not an orbital-existence assertion by itself |
| E1 | Two positive polynomial identities for equal weights at zero phase | Exactly two frequencies and equal weights |
| E2 | h(0)>0 for every equal-weight two-quartet configuration | No restriction on damping, frequency ratio, spacing, or relation lattice |
| B1 | Explicit neighborhood in unequal weights | Imbalance must satisfy the displayed inequality |
| L1–L2 | Arbitrary-rank rational trial/negative-part criterion; low-carrier and weighted-tail families | Sufficient weighted-frequency conditions |
| G1 | Two-centroid-group witness without a carrier or one-dominant-group premise | Explicit quadratic within-group error |
| O1 | Exact negative h(0) for weights (3,1), and failure of addition of positive-gap witnesses | Not an HPL counterexample |
| Finite addendum | Enlarged covered maximal-layer union | Unrestricted finite exclusion is not claimed |

audit_five L5 and L8 are reused, not restarted. In particular, no claim that nonvanishing selects a sign in class C is needed for the new witnesses: their actual parameter is explicitly a=0. This parameter belongs to the auxiliary Hankel orbit; it is **not** asserted to be a contact of the complete Weil operator at lambda=1. Recurrence supplies the large positive parameters used in finite assembly.

## 1. Exact object, real Gram representation, and normalization

For finite K, delta>0, positive distinct frequencies gamma_q, and positive weights m_q, work on real L2(0,infinity) with

\[
F_q(u)=\int_0^\infty u(t)e^{-(\delta+i\gamma_q)t}\,dt,
\quad H_\theta(u)=2\Re\sum_qm_qe^{i\theta_q}F_q(u)^2,
\quad h(\theta)=\lambda_{\max}(H_\theta)+\lambda_{\min}(H_\theta).
\tag{1.1}
\]

Use H(a)=H_(2gamma a) and h(a)=h(2gamma a). The kernel is

\[
k_a(t+s)=2e^{-\delta(t+s)}\sum_qm_q\cos(\gamma_q(2a-t-s)).
\tag{1.2}
\]

Integer weights are intended, but the analytic inequalities also permit positive real weights. The finite exponential span has dimension 2K and inertia (K,K), by the existing real-coordinate bijection. Zero eigenvalues on its orthogonal complement do not change either extreme. No full-Weil term is omitted by studying this auxiliary finite-rank operator.

At a=0, take the real basis c_q(t)=e^(-delta t)cos(gamma_q t), s_q(t)=e^(-delta t)sin(gamma_q t), in paired order. Its positive definite Gram matrix G is given by

\[
I_\delta(w)=\frac{2\delta}{4\delta^2+w^2},\qquad
J_\delta(w)=\frac{w}{4\delta^2+w^2},
\]
\[
G_{c_pc_q}=\tfrac12[I_\delta(\gamma_p-\gamma_q)+I_\delta(\gamma_p+\gamma_q)],
\]
\[
G_{s_ps_q}=\tfrac12[I_\delta(\gamma_p-\gamma_q)-I_\delta(\gamma_p+\gamma_q)],
\quad
G_{c_ps_q}=\tfrac12[J_\delta(\gamma_p+\gamma_q)-J_\delta(\gamma_p-\gamma_q)].
\tag{1.3}
\]

The moment-form matrix is M=diag(2m_1,-2m_1,...,2m_K,-2m_K). The spectrum on the span is that of MG, which is similar to the real self-adjoint matrix G^(1/2)MG^(1/2). In particular its characteristic polynomial is real-rooted even though MG need not be symmetric.

The unitary damping rescaling gives

\[
h_{\delta,\gamma,m}(0)=\delta^{-1}h_{1,\gamma/\delta,m}(0).
\tag{1.4}
\]

For equal weights m in a two-frequency configuration there is also the factor m. Each unit-weight summand has norm at most 1/delta: Cauchy–Schwarz gives |F_q(u)|^2<=||u||^2/(2delta). Thus, in the normalized two-frequency unit-weight problem,

\[
\|H(0)\|\le2.
\tag{1.5}
\]

This is a norm bound only, not an assertion that extreme sums are additive.

## 2. S1: exact spectral anchoring, not a perturbative approximation

Write the four nonzero eigenvalues of a real self-adjoint operator of inertia (2,2) as

\[
A\ge C>0>-D\ge-B,\qquad B\ge D>0.
\]

Put t=Tr H, let e_j be its elementary symmetric coefficients, and write

\[
p(z)=z^4-tz^3+e_2z^2-e_3z+e_4.
\]

### Lemma S1 — Root-anchor sign test and margin

Suppose t>0, ||H||<=M_0, and sigma>0 satisfies

\[
p(\sigma)\le0\quad\hbox{or}\quad p'(\sigma)<0,
\qquad \chi_\sigma=e_3+t\sigma^2>0.
\tag{2.1}
\]

Then A>=sigma and

\[
\boxed{h=A-B\ge
\min\left\{\frac\sigma2,\frac{\chi_\sigma}{2\sigma t},
                         \frac{\chi_\sigma}{2M_0^2}\right\}>0.}
\tag{2.2}
\]

**Proof.** If all four eigenvalues are strictly below sigma, every factor of p(sigma) is positive and p'(sigma), the sum of the four products of three factors, is positive. If the maximum equals sigma, it is already an adequate anchor. This proves A>=sigma from either test, without a simplicity assumption.

Set u=AB and v=CD. Direct expansion gives the LC1 invariant

\[
e_3+ut=(u-v)(A-B),\qquad u\ge v.
\tag{2.3}
\]

Let eta=min(sigma/2,chi_sigma/(2sigma t)). If B<=sigma-eta, then A-B>=eta. Otherwise u>=sigma B>sigma^2-sigma eta, so

\[
e_3+ut\ge\chi_\sigma-\sigma\eta t\ge\chi_\sigma/2>0.
\]

Equation (2.3) forces u-v>0 and h>0. Also u-v<=u<=M_0^2, giving h>=chi_sigma/(2M_0^2). Taking the weaker of the two case bounds proves (2.2). QED.

At a specified actual phase this is a nonasymptotic finite coefficient test. At a=0 with rational normalized frequencies and weights it consists of rational inequalities when sigma is rational. It does not assert that every unequal-weight configuration passes at a=0 or that every orbit supplies a passing phase.

## 3. E1–E2: arbitrary equal-weight two-quartet configurations

Normalize delta=m=1 and put

\[
x=\gamma_1/\delta>0,\quad y=\gamma_2/\delta>0,\quad x\ne y,
\qquad X=x^2,\quad Y=y^2,
\]
\[
Q=(1+X)(1+Y),\qquad W=(X-Y)^2+8(X+Y)+16.
\tag{3.1}
\]

The scalar polynomials Q,W here are not operators or zero layers. Define two explicitly positive polynomials:

\[
\begin{aligned}
\mathcal S(X,Y)={}&5(X-Y)^2(X^2+14XY+Y^2)
 +56(X^3+Y^3)+72XY(X+Y)\\
&+224(X^2+Y^2)+320XY+384(X+Y)+256,
\end{aligned}
\tag{3.2}
\]
\[
\begin{aligned}
\mathcal R(X,Y)={}&272XY(X^3+Y^3)+496X^2Y^2(X+Y)\\
&+72(X^4+Y^4)+1600XY(X^2+Y^2)+3312X^2Y^2\\
&+704(X^3+Y^3)+5184XY(X+Y)\\
&+2240(X^2+Y^2)+6272XY+2560(X+Y)+1024.
\end{aligned}
\tag{3.3}
\]

Both are strictly positive for X,Y>=0. In (3.2) this follows from the squared factor and the positive remaining terms, not from expanding that square into coefficients of mixed sign.

### Lemma E1 — Two exact characteristic identities

For the normalized unit-weight two-frequency H(0),

\[
\boxed{t=\frac{X+Y+2}{Q},\qquad
 e_3+\frac t4=\frac{\mathcal S(X,Y)}{2QW^2}>0,}
\tag{3.4}
\]
\[
\boxed{-p'(1/2)-4(X+Y)p(1/2)=\frac{\mathcal R(X,Y)}{4QW^2}>0.}
\tag{3.5}
\]

**Proof and a direct expansion certificate.** Use the Gram entries (1.3) with delta=1 and M=diag(2,-2,2,-2). The trace gives t. To check the remaining coefficients without any eigensolver, write P=X+Y, d=(X-Y)^2, and

\[
J_2(w)=\frac{4-w^2}{(4+w^2)^2}.
\]

Integration of r k_0(r)^2, or direct multiplication of MG, gives

\[
\operatorname{Tr}H^2=1+2J_2(2x)+2J_2(2y)
                         +4J_2(x-y)+4J_2(x+y),
\qquad e_2=\tfrac12(t^2-\operatorname{Tr}H^2).
\tag{3.6}
\]

The four three-by-three principal Cauchy minors, equivalently Newton's identity for Tr H^3 applied to (1.3), and the determinant give

\[
e_3=-\frac{d[(P+32)d-24P^2+16P]}{4QW^2},
\qquad e_4=\frac{XYd^2}{16QW^2}.
\tag{3.7}
\]

These are finite rational identities: W=[(x-y)^2+4][(x+y)^2+4], and all displayed denominators are positive. Substitute (3.6)–(3.7) in p. Bringing e_3+t/4 to denominator 2QW^2 gives exactly (3.2). Bringing -p'(1/2)-4Pp(1/2) to denominator 4QW^2 gives exactly (3.3). This proves both identities. The source Gram, the coefficient formulas and both numerator polynomials are all displayed, so the expansion can be checked independently of the supplied symbolic script. QED.

### Theorem E2 — Unrestricted equal-weight two-quartet zero-phase witness

For every delta>0, positive distinct gamma_1,gamma_2, and common positive weight m,

\[
\boxed{h(0)\ge\frac m\delta\,
\ell(\gamma_1/\delta,\gamma_2/\delta)>0,}
\tag{3.8}
\]

where the explicit function is

\[
\boxed{\ell(x,y)=\min\left\{\frac14,
                         \frac{\mathcal S(x^2,y^2)}{16QW^2}\right\}.}
\tag{3.9}
\]

There is no carrier threshold, frequency-ratio restriction, spacing hypothesis, relation-lattice hypothesis, or spectral-simplicity hypothesis.

**Proof.** In the normalized problem, if p(1/2)<0 the first root-anchor alternative holds. If p(1/2)>=0, (3.5) implies p'(1/2)<0, so the other alternative holds. Thus A>=1/2; in fact A>1/2 because at a largest root equal to 1/2 the derivative cannot be negative. By (3.4), chi=e_3+t/4>0. Also 0<t<=2 and ||H||<=2. Lemma S1 gives

\[
h(0)\ge\min\{1/4,\chi/t,\chi/8\}
       =\min\{1/4,\chi/8\}=\ell(x,y)>0,
\]

where chi/t>=chi/2>=chi/8 was used. Rescale using (1.4) and the common multiplicity m. QED.

The parameter a=0 is always in the actual orbit, including class C. The theorem is not asserted on every initial-phase coset: a global phase flip changes the sign. It settles the precise equal-weight K2 candidate left open in C2, not its higher-rank or unequal-weight extrapolation. The bound is conservative and can be much smaller than the actual gap.

## 4. B1: explicit unequal-weight neighborhood for arbitrary geometry

Let mu=(m_1+m_2)/2 and Delta=|m_1-m_2|. Comparison with the equal-weight reference at the same frequencies gives

\[
\boxed{h_{m_1,m_2}(0)\ge\frac1\delta
 [\mu\ell(\gamma_1/\delta,\gamma_2/\delta)-2\Delta].}
\tag{4.1}
\]

### Corollary B1

A strictly positive right side in (4.1) proves HPL. Equivalently it suffices that

\[
\frac{|m_1-m_2|}{m_1+m_2}<\frac{\ell(\gamma_1/\delta,\gamma_2/\delta)}4.
\tag{4.2}
\]

**Proof.** The two coefficient changes have absolute sum Delta. By the single-summand norm bound, the operator difference is at most Delta/delta. Each spectral extreme is one-Lipschitz in the operator norm, so their sum changes by at most 2Delta/delta. Apply E2 to the reference. QED.

The reference may have noninteger mu; E2 explicitly allows it. The actual weights remain their given positive integers. This is an explicit unequal-weight region at every two-frequency geometry, not a uniform result for all weight ratios. Neither continuity nor this bound proves the general unequal-weight orbital target.

For example, at delta=1 and (gamma_1,gamma_2)=(1,2),

\[
\ell(1,2)=15629/676000.
\]

Weights (1000,1001) therefore have h(0)>21 by (4.1). The odd relation (2,-1) has coefficient sum one. This example is analytic rational arithmetic, not a sampled eigenvalue certificate.

## 5. L1–L2: low/moderate carriers and arbitrary interacting rank

The next criterion uses an exact positive/negative decomposition, not a small-pairing expansion. At a=0,

\[
H(0)=2\sum_qm_q(c_q\otimes c_q-s_q\otimes s_q).
\]

Here (f tensor f)u=<f,u>f. The first sum is positive semidefinite and

\[
\lambda_{\min}(H(0))\ge
 -2\sum_qm_q\|s_q\|^2
 =-\sum_q\frac{m_q\gamma_q^2}{2\delta(\delta^2+\gamma_q^2)}.
\tag{5.1}
\]

### Theorem L1 — A one-variable rational sufficient witness test

For every beta_0>0 (a trial-function decay, unrelated to audit_four's pairing beta),

\[
\boxed{h(0)\ge
4\beta_0\sum_qm_q
 \frac{(\delta+\beta_0)^2-\gamma_q^2}
 {[(\delta+\beta_0)^2+\gamma_q^2]^2}
-\sum_q\frac{m_q\gamma_q^2}{2\delta(\delta^2+\gamma_q^2)}.}
\tag{5.2}
\]

A strictly positive right side proves HPL, for arbitrary K and weights.

**Proof.** Use the normalized trial u(t)=sqrt(2beta_0)e^(-beta_0 t). Its exact Rayleigh value is the first sum, because F_q(u)=sqrt(2beta_0)/(delta+beta_0+i gamma_q). This is a lower bound for lambda_max. Equation (5.1) is a lower bound for lambda_min obtained by positivity and a trace upper bound on the negative part. Adding them gives a lower bound for h. In particular, two upper bounds are not being subtracted. Every frequency and interaction remains in H; no off-block norm or spectral gap is assumed. QED.

### Corollary L2 — Dimension-free low-carrier and weighted-tail regions

Set

\[
f(z)=\frac{4(4-z)}{(4+z)^2}-\frac z{2(1+z)}.
\]

Choosing beta_0=delta gives

\[
h(0)\ge\delta^{-1}\sum_qm_q f((\gamma_q/\delta)^2).
\tag{5.3}
\]

If every gamma_q<=delta and M=sum m_q, then

\[
\boxed{h(0)\ge\frac{23M}{100\delta}>0.}
\tag{5.4}
\]

More generally let M_L be the total weight with gamma_q<=delta and M_H the total weight of the remaining frequencies. Then

\[
\boxed{h(0)\ge\delta^{-1}
 \left(\frac{23}{100}M_L-\frac58 M_H\right).}
\tag{5.5}
\]

Thus M_H/M_L<46/125 is sufficient when M_L>0; the high frequencies themselves need not be bounded.

**Proof.** On 0<=z<=1,

\[
f'(z)=\frac{4(z-12)}{(4+z)^3}-\frac1{2(1+z)^2}<0,
\]

so f(z)>=f(1)=23/100. For all z>=0, the first term has minimum -1/8 at z=12 and the second term is at least -1/2. Hence f(z)>=-5/8. Insert these bounds in (5.3). QED.

These are genuine arbitrary-rank class-C families, for example delta=1, gamma=(.1,.2,.5,.9), m=(1,3,2,1). The relation (2,-1,0,0) is odd-sum and (5.4) gives h(0)>=161/100. A tail example is delta=1, gamma=(.1,.5,10,100), m=(5,5,1,1); (5.5) gives h(0)>=21/20. Neither example needs an eigensolver. No applicability to an unknown zeta maximal layer is inferred: its actual frequency/damping data must satisfy a stated condition. In particular a low-frequency criterion is not automatically relevant to the high-ordinate regime.

## 6. G1: arbitrary two-centroid geometries and higher rank

Partition any actual finite frequency set into two nonempty groups I_1,I_2 with equal total weight mu>0. Let

\[
g_j=\mu^{-1}\sum_{q\in I_j}m_q\gamma_q,
\qquad V_2=\sum_{j=1}^2\sum_{q\in I_j}m_q(\gamma_q-g_j)^2,
\qquad g_1\ne g_2.
\]

### Theorem G1 — Two-group zero-phase transfer, without dominance or carrier restrictions

For this actual, unchanged configuration,

\[
\boxed{h(0)\ge\frac\mu\delta\ell(g_1/\delta,g_2/\delta)
                       -\sqrt{15/2}\,\frac{V_2}{\delta^3}.}
\tag{6.1}
\]

A positive right side proves HPL. In particular

\[
V_2\le\frac{\mu\delta^2\ell(g_1/\delta,g_2/\delta)}{2\sqrt{15/2}}
\quad\Longrightarrow\quad
h(0)\ge\frac\mu{2\delta}\ell(g_1/\delta,g_2/\delta)>0.
\tag{6.2}
\]

**Proof.** The reference consists of the two centroids with weights (mu,mu), so E2 supplies its margin. LC1 C4.1 at a=0 gives the comparison error in (6.1). Explicitly, weighted first derivatives of cos(gamma r) cancel at each centroid, giving |k_0(r)-k_ref(r)|<=V_2 e^(-delta r)r^2. Its Hilbert–Schmidt norm is at most sqrt(15/8)V_2/delta^3; two spectral extremes give the factor sqrt(15/2). This comparison is on the same full Hilbert space, so the estimate remains valid when the reference rank changes. Subtraction proves the result. QED.

There is no one-dominant-group or internal simplicity requirement, and no restriction on the two centroid frequencies beyond positivity and distinctness. The within-group variance condition remains essential. If centroids coincide, combine them exactly and use the existing one-quartet reference instead. If group total weights are unequal but satisfy B1, its margin can replace E2's in the same proof; that extension retains B1's imbalance restriction.

For an explicit moderate-carrier example, take delta=1, four unit weights, and

\[
\gamma=(.99,1.01,1.98,2.02).
\]

The centroids are (1,2), mu=2, V_2=1/1000, and relation (2,0,-1,0) has odd sum. Since sqrt(15/2)<2.74,

\[
h(0)\ge\frac{15629}{338000}-\frac{\sqrt{15/2}}{1000}>.043.
\tag{6.3}
\]

This is a rigorous rational-plus-square-root lower bound. The global one-centroid quadratic bound is negative for this example, and neither a large-carrier hypothesis nor exact rank equality is used. Once an actual witness is obtained, recurrence uses the original four frequencies, not a reference trajectory at large a.

## 7. O1: equal-weight witnesses cannot simply be added

### Proposition O1 — Exact unequal-weight negative zero phase

For delta=1, gamma=(30,40), and weights (3,1),

\[
\boxed{h(0)<-1/500.}
\tag{7.1}
\]

This is an actual class-C configuration: (4,-3) is an odd-sum relation. It does not assert h<=0 along the orbit and is not a counterexample to HPL.

**Proof by displayed finite rational algebra.** The exact matrix (1.3) gives

\[
p(z)=z^4-\frac{5704}{1442501}z^3
-\frac{223781347946050}{91605969747461}z^2
+\frac{6442888265625}{366423878989844}z
+\frac{47480712890625}{91605969747461}.
\tag{7.2}
\]

At r=297/200, the coefficients of p(r+w), in ascending powers of w, are

| Power | Exact coefficient |
|---|---|
| 0 | 1087366936946313725541 / 146569551595937600000000 |
| 1 | 1069067297702941538253 / 183211939494922000000 |
| 2 | 1160794770572305391 / 107771729114660000 |
| 3 | 428137597 / 72125050 |
| 4 | 1 |

Every coefficient is strictly positive, so p has no real root >=r. The positive extreme A is therefore less than r. On the other hand direct substitution gives

\[
p(-1487/1000)=
-\frac{2966602418169490924599}{414506650441000000000000}<0.
\tag{7.3}
\]

Since p(z) tends to positive infinity as z tends to negative infinity, there is a negative root below -1487/1000. Thus B>1487/1000 and A-B<297/200-1487/1000=-1/500. All identities are rational substitutions in the displayed polynomial. QED.

### Consequence for a tempting assembly rule

At the same phase and frequencies,

\[
H_{(3,1)}(0)=H_{(1,1)}(0)+2H_{(1,0)}(0).
\]

The first summand has positive extreme sum by E2. The second has positive extreme sum 2/(1+30^2)=2/901 by the entered one-quartet formula. Their sum nevertheless has negative extreme sum by O1. Thus adding positive-gap Hankel summands does not preserve a positive gap, even with positive integer coefficients in the actual zero-phase family. The decomposition does not turn a desired sign into a monotone or superadditive functional. Quantitative group or operator comparisons are necessary.

The exact proof above is ordinary finite rational algebra displayed in the text, with a redundant checker. It is not a floating-point observation or an undisclosed large computer-assisted search. The numerical discovery and a sampled positive value at another actual phase are diagnostics only; neither is a premise of (7.1).

## 8. Full-round disposition, failed extensions, and finite assembly

The exact equal-weight K2 theorem is the principal new result. It covers general frequency geometry and damping where C2's explicit carrier thresholds need not hold. B1 handles an explicit unequal-weight neighborhood. L1/L2 address arbitrary-rank low-carrier and weighted-tail regions. G1 provides higher-rank references with two interacting centroids and no single dominant group. The finite addendum uses the completed recurrence and the admitted complete-Weil interfaces for their expanded union.

The following questions remain unresolved: arbitrary unequal-weight K2 **orbital** positivity outside the old/new criteria; higher-rank interactions outside the low-carrier or controlled-reference conditions; strict negative dominance on an uncovered orbit closure; and exceptional closure-only contacts. E2 does not address arbitrary phases or K>=3. O1 disproves extending it to every weight vector at zero phase and rules out naive addition of positive-gap pieces, not the original orbital target.

A first exploratory resultant calculation was not used as a root-location proof. A sign convention in its scratch expression was corrected: an opposite pair with squared magnitude r^2=-e_3/t leads to e_3^2-t e_2e_3+t^2e_4, not a plus sign in the middle term. Even the corrected resultant alone does not identify whether an opposite pair is outermost. The finalized root-anchor proof avoids that gap and supplies both exact positivity identities. No historical result was changed.

The prior equal-weight numerical pattern is now replaced by an analytic proof only in its precise two-frequency, zero-phase scope. A broad fresh-seed exploratory sample of unequal weights had negative zero-phase values; the concrete O1 example above makes the relevant failed extrapolation rigorous. Nothing is inferred from inaccessible torus phases or genericity. The rejected all-odd-trace-means assertion and RC1's masked-contact obstruction are not reused as positive inputs or reopened.

The source basis is the current pinned branch, the checked C2 recovery package, the distinct LC1/RC1 references, and the consumed formal asymptotic/contact text. A focused primary-source search on finite-rank Hankel inertia supplied context only, not an extreme-sign theorem or a proof premise. No priority or exhaustive-literature claim is made.

Numerical checks, exact author algebra checks, and independent review are distinguished in the accompanying report and audit. All new analytic conclusions remain pending review. The next task is a full audit_five continuation, not audit_six.
