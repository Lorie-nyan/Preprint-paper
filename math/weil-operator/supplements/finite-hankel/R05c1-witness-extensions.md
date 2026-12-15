> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five continuation 1 — conditioning-free grouping and larger orbital witness classes

**Status:** `proved_pending_review`. This is an out-of-corpus research addendum. The exact rational examples in section 6 are explicitly computer-assisted author certificates, not `NUM` and not formally admitted `THM-CA` records. No independent review has occurred. **Overall audit_five remains partial.**

Repository: `Lorie-nyan/RH`; branch: `codex/rh-nx-audit_four-sequential`. Opening research SHA: `60df8186125247beca67fcaa9197eaba6123ce14`; opening main SHA: `eef2e8b550fe530c1e494fe51a2998bf520510e2`. The sole plan is `route-a/rh-nx/PLAN.md`. Original audit_four/audit_five manuscripts are unchanged. Source, proof-status and verification records are under `route-a/rh-nx/evidence/R05C1`.

## 0. Scope and what is new

This continuation addresses all reachable residual L6/L7 components rather than repeating L5 or recurrence. It supplies: a normalized pairing bound independent of internal frequency gaps; a second-moment witness replacing the earlier first-moment loss; an exact whole-cluster gluing theorem with no internal simplicity hypothesis; a fully explicit small-damping theorem including tied maximal weights; rigorously certified intermediate-coupling examples and open neighborhoods; and an exact obstruction to a proposed boundary-only sign argument. The finite-case transfer is assembled in `route-a/rh-nx/rounds/R05c1-finite-addendum.md`.

None of these statements proves positive orbital witnesses for every odd-relation configuration. In particular, damping is part of a given configuration and cannot be reduced at will when applying a theorem to zeta. The negative odd-trace mean from audit_five is not reopened. audit_five L5 and L8 remain available with their pending-review status.

## 1. Object, source conventions and reused inputs

For finite K>=1, delta>0, distinct positive frequencies gamma_q, and positive integer weights m_q, work on real L2(0,infinity) with

\[
H(a)(u)=2\operatorname{Re}\sum_qm_qe^{2i\gamma_q a}
 \left(\int_0^\infty u(t)e^{-(\delta+i\gamma_q)t}\,dt\right)^2,
\quad h(a)=\lambda_{\max}(H(a))+\lambda_{\min}(H(a)).
\tag{1.1}
\]

The kernel is

\[
k_a(x+y)=2e^{-\delta(x+y)}\sum_qm_q\cos(\gamma_q(2a-x-y)).
\tag{1.2}
\]

The full-space extremes include the zero spectrum on the orthogonal complement of the finite exponential span. Each nonempty quartet family has both signs, so this zero does not change its extremes. All comparisons below are between operators on the same real Hilbert space or between explicitly similar finite representations.

The complex inner product is conjugate-linear in the first entry. A star denotes its adjoint. Matrix norms are induced Euclidean/Hilbert norms. Differentiation is used only on finite exponential spans, where evaluation at zero is bounded. The analogous real conventions are used on real spans.

audit_four supplies the exact metric and the square-root/block comparison, including its stated hypotheses. In the present notation, a consequence of its proof, explicitly extended to arbitrary real symmetric R in audit_five section 3, is

\[
L=(I+R)^{1/2}Q(I+R)^{1/2}=Q+P+E,
\quad P=(RQ+QR)/2,
\]
\[
\|P\|\le s\eta,\qquad \|E\|\le s\eta^2
\quad\text{if }\|Q\|\le s,\ \|R\|=\eta\le1/2.
\tag{1.3}
\]

The elementary extremal block estimate is: if a diagonal block has spectral maximum a, the complementary maximum is at most a-d, and the off-diagonal norm is b, then the full maximum lies in [a,a+b^2/d]. This follows by bounding the Rayleigh quotient with the 2-by-2 matrix having diagonals a,a-d and off-diagonal b. There is a corresponding minimum estimate. These tools give two-sided comparisons; no two unrelated trial-function upper bounds are subtracted.

## 2. C1 — pairing and angle bounds without internal separation

### Lemma C1.1 — Numerical range of differentiation

Let J consist of n distinct positive frequencies, and let

\[
W_J=\operatorname{span}_{\mathbb C}\{e^{(-\delta+i\gamma)t}:\gamma\in J\}.
\]

Write D_J for differentiation in any orthonormal basis of W_J and e_J for the evaluation vector, so f(0)=<e_J,f>. Then

\[
D_J+D_J^*=-e_Je_J^*,\quad \|e_J\|^2=2n\delta,
\tag{2.1}
\]

and for every unit v,

\[
\min J-(n-1)\delta\le
 \operatorname{Im}\langle v,D_Jv\rangle
 \le\max J+(n-1)\delta.
\tag{2.2}
\]

**Proof.** Integration by parts gives the first identity. The eigenvalues of D_J are -delta+i gamma, so taking real traces gives the second. Unitary triangularization can be obtained by choosing a unit eigenvector and inducting on its orthogonal complement; apply it to D_J. Its diagonal entries are -delta+i gamma_j. In this basis, (2.1) implies |(e_J)_j|^2=2delta and, for i<j, (D_J)_{ij}=-(e_J)_i conjugate((e_J)_j), with modulus 2delta. The Hermitian imaginary part (D_J-D_J*)/(2i) therefore differs from diag(gamma_j) by a Hermitian matrix whose absolute row sums are at most (n-1)delta. For a Hermitian matrix its quadratic form is bounded by that row bound, using 2|v_i v_j|<=|v_i|^2+|v_j|^2. This proves (2.2). No lower bound on an internal frequency difference was used. QED.

### Lemma C1.2 — Two subspace angles

For two groups J,L of sizes n,l, let alpha_JL be the norm of the overlap matrix between orthonormal bases of W_J and W_L. Suppose J is below L and

\[
d_-:=\min L-\max J-(n+l-2)\delta>0.
\]

Then

\[
\alpha_{JL}\le\frac{2\delta\sqrt{nl}}{d_-}.
\tag{2.3}
\]

For the conjugate-space estimate, J and L may coincide. Let zeta_JL be the corresponding overlap norm between W_J and conjugate(W_L). If

\[
d_+:=\min J+\min L-(n+l-2)\delta>0,
\]

then

\[
\zeta_{JL}\le\frac{2\delta\sqrt{nl}}{d_+}.
\tag{2.4}
\]

**Proof.** For the overlap matrix C, integration by parts gives

\[
D_J^*C+CD_L=-e_Je_L^*.
\tag{2.5}
\]

Choose unit top singular vectors Cv=alpha u and C*u=alpha v. Multiplying (2.5) by u* and v and taking imaginary parts gives alpha times the difference of the two numerical-range imaginary parts. Its absolute value is at most ||e_J|| ||e_L||=2delta sqrt(nl). Equation (2.2) separates these ranges by at least d_-, proving (2.3). For conjugate(W_L), the derivative spectrum and its numerical-range interval have the opposite imaginary signs. Their separation is at least d_+, giving (2.4). The zero-overlap case is immediate. QED.

### Theorem C1.3 — Intrinsic pairing bound and real cluster coupling

The normalized bilinear pairing norm on W_J is the audit_four quantity beta_J for that group. If min J>(n-1)delta, then

\[
\boxed{\beta_J\le
 \frac{n\delta}{\min J-(n-1)\delta}.}
\tag{2.6}
\]

In particular, for the entire K-frequency configuration,

\[
\boxed{\beta\le
 \frac{K\delta}{\gamma_{\min}-(K-1)\delta}}
\quad(\gamma_{\min}>(K-1)\delta).
\tag{2.7}
\]

These upper bounds need not be less than one; the already proved beta<1 is still only pointwise. A useful strict bound in (2.7) is obtained, for example, when gamma_min>(2K-1)delta. There is no condition-number or internal-gap factor.

Let V_J=Re(W_J). The norm rho_JL of the real overlap matrix between orthonormal bases of V_J,V_L satisfies

\[
\rho_{JL}\le
 \frac{\alpha_{JL}+\zeta_{JL}}
 {\sqrt{(1-\beta_J)(1-\beta_L)}}.
\tag{2.8}
\]

Any verified upper bounds beta_J<=b_J<1 may replace beta_J in this denominator. If the entire family is partitioned into groups, the normalized off-block real Gram norm obeys

\[
\eta\le\max_J\sum_{L\ne J}\rho_{JL}.
\tag{2.9}
\]

**Proof.** Apply (2.4) with L=J, giving (2.6). In an orthonormal basis of W_J the bilinear Gram matrix has the same norm as the overlap with conjugate(W_J). Orthonormalizing the basis exp(-(delta-i gamma)t) with audit_four's Hermitian A gives the complex conjugate of its symmetric matrix E; hence the norms agree with beta_J. This checks the connection to the exact audit_four convention rather than defining a different pairing.

The map f->Re f is a real-linear bijection from W_J to V_J, because positive and negative frequency exponentials are independent. Moreover

\[
\|\operatorname{Re}f\|^2
 =\tfrac12(\|f\|^2+\operatorname{Re}\int f^2)
 \ge\tfrac12(1-\beta_J)\|f\|^2.
\]

For f in W_J,g in W_L,

\[
|\langle\operatorname{Re}f,\operatorname{Re}g\rangle|
\le\tfrac12(\alpha_{JL}+\zeta_{JL})\|f\|\|g\|.
\]

Combining gives (2.8). For (2.9), bound each real block output by rho_JL times the input block norm and use the row bound on the resulting nonnegative symmetric scalar matrix. QED.

**Scope.** Close frequencies within a group are kept exactly. No frequency is collapsed and no multiplicity is altered. This removes one conditioning loss from the detour, but does not supply a spectral sign: audit_four's first-order sign criteria still require their complementary gaps and positive margins. The estimate also grows with the number of frequencies; it is not a uniform infinite-family theorem.

## 3. C2 — a variance witness with cancellation of the linear error

Define the weighted center and second moment

\[
M=\sum_qm_q,\qquad g=M^{-1}\sum_qm_q\gamma_q,\qquad
S_2=\sum_qm_q(\gamma_q-g)^2,
\quad a_g=\frac{\arctan(g/\delta)}{2g}.
\]

### Theorem C2.1 — Second-moment narrow-band criterion

For every such configuration,

\[
\boxed{h(a_g)\ge
 \frac{M}{\sqrt{\delta^2+g^2}}
 -\frac{\sqrt{30}}{2\delta^3}S_2.}
\tag{3.1}
\]

Thus HPL holds when

\[
\boxed{\frac{S_2}{M} <
 \frac{2\delta^3}{\sqrt{30}\sqrt{\delta^2+g^2}}.}
\tag{3.2}
\]

No internal spectral gap or Gram-conditioning condition is required. The frequencies remain distinct; the comparison operator below is only a reference on the same Hilbert space.

**Proof.** Compare H(a_g) with the one-frequency reference of frequency g and weight M. Write r=x+y and b=2a_g-r. Taylor's theorem for cos gives

\[
|\cos((g+v)b)-\cos(gb)+vb\sin(gb)|\le v^2b^2/2.
\]

Since sum m_q(gamma_q-g)=0, the linear term cancels after summation. The difference of kernels therefore has modulus at most S_2 exp(-delta r)(2a_g-r)^2. Consequently

\[
\|H(a)-H_{\rm ref}(a)\|\le S_2\sqrt{I_{4,\delta}(a)},
\]
\[
I_{4,\delta}(a)=\int_0^\infty r e^{-2\delta r}(r-2a)^4\,dr
 =\frac{4a^4}{\delta^2}-\frac{8a^3}{\delta^3}
 +\frac{9a^2}{\delta^4}-\frac{6a}{\delta^5}+\frac{15}{8\delta^6}.
\tag{3.3}
\]

Here the integral over the quadrant of a function of x+y is the integral against r dr. At a=a_g, x=delta a lies in (0,1/2), because arctan y<y. The derivative of 4x^4-8x^3+9x^2-6x+15/8, upon setting x=1/2-y, is -1-6y-16y^3<0. Thus I_4<=15/(8delta^6) and

\[
\|H(a_g)-H_{\rm ref}(a_g)\|\le \frac{\sqrt{30}}{4\delta^3}S_2.
\tag{3.4}
\]

The reference has extreme sum M/sqrt(delta^2+g^2), with its full multiplicity. Each extreme changes by at most the operator norm difference. This proves (3.1). QED.

This is stronger than the earlier first-moment estimate for sufficiently narrow bands: its loss is quadratic in the band width. It does not claim the width restriction is necessary or uniform in a. Large positive parameters are obtained by audit_five L8.1 for the actual frequency vector, not by extrapolating the coalescent reference.

## 4. C3 — gluing an entire dominant cluster, including internal ties

Partition the positive frequencies into at least two nonempty groups. Let G be the real cosine/sine Gram matrix, G_0 its group-block diagonal part, and

\[
R=G_0^{-1/2}(G-G_0)G_0^{-1/2},\qquad \eta=\|R\|.
\]

At a fixed actual orbital parameter a_0, let H_J be the exact Hankel operator for group J. Put p_J=lambda_max(H_J)>0 and n_J=-lambda_min(H_J)>0. Choose J_* and define

\[
d=\min\{p_{J_*}-\max_{J\ne J_*}p_J,
          n_{J_*}-\max_{J\ne J_*}n_J\},
\quad s=\max_J\|H_J\|.
\]

### Theorem C3.1 — Whole-cluster witness transfer

If d>0 and eta<=d/(4s), then

\[
\boxed{|h(a_0)-h_{J_*}(a_0)|
 \le2s\eta^2+\frac{2s^2\eta^2}{d-2s\eta}
 \le\frac{6s^2\eta^2}{d}.}
\tag{4.1}
\]

In particular h_J*(a_0)>6s^2 eta^2/d proves HPL. The extremes within J_* may be multiple or arbitrarily close to other eigenvalues of the same group. No internal cluster splitting is deleted.

**Proof.** If M_theta is the real block coefficient matrix, the exact finite spectrum is that of M_theta G, similar to (I+R)^(1/2) Q_0(I+R)^(1/2), where Q_0=G_0^(1/2) M_theta G_0^(1/2). The latter is an orthogonal direct sum of the exact group spectra. Equation (1.3) applies: d<s and eta<=d/(4s)<=1/4. Since R has zero group diagonal blocks and Q_0 is group block diagonal, P has zero group diagonal blocks as well.

Apply the extremal block comparison to Q_0+P using the *entire* J_* space as the first block. Its compression is unchanged, even if its top or bottom is multiple. The complementary maximum can move by at most s eta, and its off-block norm is at most s eta. The separation is at least d-s eta, hence also at least d-2s eta. The same argument applies at the bottom. Their total error is at most 2s^2 eta^2/(d-2s eta). The remainder E changes the two extremes by at most 2s eta^2. The final simplification uses d<=s and d-2s eta>=d/2. QED.

Use (2.8)–(2.9) to certify eta without dividing by internal frequency gaps. Verified lower bounds for d and upper bounds for s,eta may replace the exact quantities throughout; the resulting conditions are sufficient, not necessary.

### An analytic separated-tie example outside the earlier classes

Take

\[
\delta=1/10,\quad\gamma=(99.999,100.001,400),\quad m=(1,1,1),
\quad J_* =\{99.999,100.001\},\quad a_0=\arctan(1000)/200.
\]

The relation (400000,0,-99999) has zero frequency sum and odd coefficient sum 300001. All multiplicities are tied, so audit_five's singleton dominance condition fails. The global first-moment narrow-band condition also fails; it cannot approximate these widely separated frequencies by one narrow band.

For J_*, g=100, M=2, S_2=2*10^(-6). Using sqrt(30)<5.5, (3.4) bounds its operator deviation from the reference by less than .00275. The reference positive and negative magnitudes lie between 9.99 and 10.01, by the entered one-quartet formula. Hence p_J*,n_J*>9.98725 and ||H_J*||<10.01275. The single 400-frequency block has norm below 5.00125. One may take d_0=4.98 and s_0=10.014.

The pairing bounds give beta_J*<.00201 and beta_{400}<.00025. Equations (2.3)–(2.8), with differences 299.899 and 499.899 in their denominators, give eta<.00152. These estimates follow directly from sqrt(2)<1.415 and squaring the positive rational denominator bounds. They imply eta<d_0/(4s_0),

\[
\frac{6s_0^2(.00152)^2}{d_0}<.00028,
\qquad h_{J_*}(a_0)>.019999-.0055=.014499.
\]

Therefore **h(a_0)>.0142**. No numerical eigensolver is needed for these elementary inequalities. Distinct close frequencies and the distant block are all retained. This is a new separated tied-group case, not an assertion about every tied configuration.

## 5. C4 — an explicit fixed-frequency small-damping theorem

Let K>=2, m_*=max m_q, r=#{q:m_q=m_*}, and let m_next be the largest strictly smaller weight, or zero when all weights equal m_*. Put

\[
\Delta_m=m_*-m_{\rm next}>0,
\quad d_0=\min\{2\gamma_{\min},\min_{p\ne q}|\gamma_p-\gamma_q|\},
\quad a_0=1/(4\gamma_{\max}).
\]

### Theorem C4.1 — Arbitrary fixed distinct frequencies, ties allowed

If

\[
\boxed{0<\delta\le\delta_0:={\Delta_m r a_0 d_0^2\over96m_*K^2}
 ={\Delta_m r d_0^2\over384m_*K^2\gamma_{\max}},}
\tag{5.1}
\]

then

\[
\boxed{h(a_0)\ge m_*r a_0>0.}
\tag{5.2}
\]

This includes all relation classes and all patterns of integer multiplicities. The damping bound depends on the minimum internal frequency gap squared. It is not a uniform bound over coalescing configurations, and does not assert that the displacement of an actual zeta configuration satisfies (5.1).

**Proof.** Let G_R be the real cosine/sine Gram and write G_R=(I+R)/(4delta). Product-to-sum integrals show that a diagonal 2-by-2 block of R has norm delta/sqrt(delta^2+gamma_q^2)<=2delta/d_0. Each off-diagonal block has norm at most

\[
2\delta\left({1\over|\gamma_p-\gamma_q|}
             +{1\over\gamma_p+\gamma_q}\right)\le4\delta/d_0.
\]

Thus eta=||R||<=4Kdelta/d_0. Let Q_0=M_theta/(4delta). Its positive and negative eigenvalues are +/-m_q/(2delta). The maximal positive and negative clusters both have dimension r, s=||Q_0||=m_*/(2delta), and a conservative separation to their complements is g_0=Delta_m/(2delta). If all weights tie, the true complementary eigenvalues have opposite sign; the convention m_next=0 is conservative.

Apply (1.3) and the extremal block bound at both r-dimensional clusters, retaining the compressed first-order matrices. When eta<=g_0/(4s), the sum of their compressed extremes, denoted h_eff, has error

\[
|h-h_{\rm eff}|\le {6s^2\eta^2\over g_0}
 \le {48m_*^2K^2\delta\over\Delta_m d_0^2}.
\tag{5.3}
\]

For q among the maximal weights, rotate its plus/minus eigenvectors to cos(gamma_q(t-a_0)) and sin(gamma_q(t-a_0)) in coefficient space. Define the real symmetric r-by-r matrices X,Y by

\[
X_{pp}=0,\quad X_{pq}=C_\delta(\gamma_p-\gamma_q,a_0)\ (p\ne q),
\quad Y_{pq}=C_\delta(\gamma_p+\gamma_q,a_0),
\]
\[
C_\delta(\omega,a)={2\delta\cos(\omega a)+\omega\sin(\omega a)
                         \over4\delta^2+\omega^2}.
\]

The positive compression of Q_0+P is sI+m_*(X+Y), and the negative compression is -sI-m_*(X-Y). These follow by the product-to-sum identities; the zero-frequency integral 1/(2delta) cancels the identity in R on each diagonal. Therefore

\[
h_{\rm eff}=m_*[\lambda_{\max}(X+Y)-\lambda_{\max}(X-Y)].
\tag{5.4}
\]

All nonzero frequencies in these matrices have modulus at least d_0 and at most 2gamma_max, so |omega a_0|<=1/2. From |sin x-x|<=|x|^3/6 and |sin x|,|cos x|<=1,

\[
|C_\delta(\omega,a_0)-a_0|
\le a_0/24+2\delta/d_0^2+4\delta^2/d_0^3.
\tag{5.5}
\]

Hypothesis (5.1) implies delta<=a_0d_0^2/96 and delta/d_0<=1/192 because a_0d_0<=1/2. The right side of (5.5) is then at most 7a_0/96<a_0/12. Consequently X is within r a_0/12 in norm of a_0(11^T-I), and Y is within r a_0/12 of a_0 11^T. Applying the extremal variational bound to (5.4) gives

\[
h_{\rm eff}\ge m_*[2r a_0-r a_0/3]={5\over3}m_*r a_0.
\tag{5.6}
\]

The same hypothesis ensures

\[
\eta\le {\Delta_m r a_0d_0\over24m_*K}
 \le {\Delta_m\over48m_*}< {g_0\over4s},
\]

so all previous perturbation hypotheses hold. The error in (5.3) is at most m_*r a_0/2. Combining with (5.6) proves a stronger lower bound (7/6)m_*r a_0 and hence (5.2). QED.

**Relation to the historical failed arc.** The parameter a_0 happens to lie on a short positive-time interval, but the previously rejected claim of uniform positivity on such an arc is not reinstated. Here the allowed delta shrinks quadratically with the minimum frequency gap, and every inter-block first-order term is retained. The missing error estimate in the old argument is supplied only under the explicit new restriction (5.1).

**Example.** For delta=.01, gamma=(100,200,300), m=(1,1,1), one has r=3, d_0=100, Delta_m=m_*=1 and delta_0=25/864>.01. The relation (2,-1,0) has sum one, so this is class C. The theorem gives h(1/1200)>=1/400=.0025. Singleton dominance fails for tied weights, and the configuration is not globally narrow. This example is proved by (5.1), not by numerical sampling.

## 6. C5 — exact certificates in the intermediate regime and open boxes

This section has a deliberately separate proof-method status: the verifier lemma and continuity estimate are analytic; the two base examples are **computer-assisted exact rational author certificates**, pending review and not formal `THM-CA` admissions. No other analytic theorem here depends on these computations.

### Lemma C5.1 — A finite rational certificate for a spectral sign

At rational delta,gamma,a, the real cosine/sine Gram G is rational and positive definite. Let M_theta be the real coefficient matrix and K_theta=G M_theta G. Let r,b be positive rationals and v a nonzero rational coefficient vector. If rigorous entrywise intervals for K_theta establish

\[
K_\theta+rG>0,\qquad
v^T[K_\theta-(r+b)G]v>0,
\tag{6.1}
\]

then lambda_min(H)>-r, lambda_max(H)>r+b, and h(a)>b.

**Proof.** In the real exponential coefficient basis the norm is x^TGx and the form is x^TK_theta x. Positive definiteness in (6.1) proves the lower spectral bound for every coefficient vector; the second inequality proves a strictly larger upper extreme by one Rayleigh quotient. The zero spectrum outside the span is greater than -r. This proves the claim. For a symmetric real matrix, positivity of its leading principal minors is equivalent to positive definiteness: elimination gives positive LDL pivots as consecutive determinant ratios and a congruence to their positive diagonal. This also supplies a second certificate test by directly bounded LDL elimination. QED.

The verifier `route-a/rh-nx/rounds/R05c1-rational-certificates.py` uses only exact `Fraction` arithmetic. At the rational phase angles it encloses cos and sin using their Taylor polynomials of degrees 40 and 41 with the remainder |x|^(n+1)/(n+1)!, then rounds outward to a rational 10^(-35) grid. All interval products, determinant expansions, LDL operations and Rayleigh signs remain rational. The full output is `R05c1-rational-certificates.json`; the displayed intervals are further rounded outward. No floating eigenvalue is a premise of the verification.

### Computer-assisted base certificates

For delta=1/10, gamma=(100,103), and a=1/128:

| weights | r | rational Rayleigh vector v | certified conclusion |
|---|---|---|---|
| (2,1) | 499/50 | (1,9923/10000,292/10000,-145/10000) | h(1/128)>1/100 |
| (1,1) | 501/100 | (-4719/5000,-1,-19669/20000,-95653/100000) | h(1/128)>1/100 |

All four leading principal minors of K+rG have strictly positive lower endpoints in each case. Independent interval LDL elimination has four strictly positive pivot lower bounds as well. The rational Rayleigh excess has lower bound greater than .0289 in the unique case and .0831 in the tied case. Exact fractions, not these rounded decimal summaries, are retained in the transcript.

These are genuine class-C configurations: (103,-100) is an odd-sum relation. The gap 3 is of the scale sqrt(delta gamma_min)=sqrt(10), unlike the separated-block examples. The old global first-moment criterion cannot hold for any reference g: its left side has minimum at least 1 while its right side is at most delta/sqrt(6)<.05. Singleton dominance fails in the tied case. In the unique case the normalized off-block norm exceeds .06: the real cos/sin cross entry exceeds .16 and the product of the corresponding norms is below 2.6. Since d<5, s>10 and p<.02, the old error 6s^2 eta^2/d exceeds .432>p. Thus these examples are outside both original analytic sufficient classes, not just outside one chosen row estimate.

### Proposition C5.2 — Open parameter boxes with the same certified sign

For either weight vector above, all parameters satisfying

\[
|\delta-1/10|\le10^{-6},\quad |\gamma_1-100|\le10^{-6},
\quad |\gamma_2-103|\le10^{-6}
\tag{6.2}
\]

satisfy h(1/128)>1/125. Frequencies remain ordered and positive. This includes class-C points but does not impose a relation on every point of the box.

**Proof.** For two configurations with the same weights and dampings at least d>0, the kernel mean-value bound and the earlier fixed-phase frequency bound yield

\[
|h_{\delta,\gamma}(a)-h_{\widetilde\delta,\widetilde\gamma}(a)|
\le {M\sqrt6\over d^2}|\delta-\widetilde\delta|
 +4\sqrt{J_d(a)}\sum_qm_q|\gamma_q-\widetilde\gamma_q|,
\tag{6.3}
\]

where J_d(a)=a^2/d^2-a/d^3+3/(8d^4). For the damping part, the kernel difference is bounded by 2M|delta-delta_tilde| r exp(-dr); its Hilbert-Schmidt norm is M sqrt(6)|delta-delta_tilde|/(2d^2), and the two extremes contribute twice that norm. The frequency part follows from |cos x-cos y|<=|x-y|. Use the intermediate configuration with the target damping and reference frequencies, so each comparison is on the same Hilbert space.

Take d=9/100, M<=3, a=1/128. Exact rational arithmetic gives J_d(a)<76^2 and sqrt(6)<5/2. The total loss in (6.3) is at most

\[
{6203\over3375000}<.002,
\qquad {1\over100}-{6203\over3375000}>{1\over125}.
\]

Combine with the base certificates. The openness assertion may use strict inequalities in (6.2); the same bound actually covers the displayed closed boxes. QED.

The box theorem inherits the computer-assisted base dependency. It is not relabelled as a purely analytic base-witness theorem or as proof of every intermediate configuration.

## 7. C6 — a boundary-only contact argument has a genuine obstruction

audit_five L7.3 leaves exceptional multiple contacts. It would be tempting to claim that the common-damping differentiation identities alone make every extreme contact sign-changing. The following exact construction disproves that stronger claim. Its positive weights are real but not all integer, and its initial phases are not the zero-phase orbit; those limits are essential.

Set delta=1 and

\[
e=(0,2,0,2)^T,\quad H_0=\operatorname{diag}(1,-1,-1,1/5),
\]
\[
D=\begin{pmatrix}
0&2&\sqrt5&0\\
-2&-2&0&-5\\
-\sqrt5&0&0&0\\
0&1&0&-2
\end{pmatrix},\qquad H(a)=e^{-2(D+I)a}H_0.
\tag{7.1}
\]

### Proposition C6.1 — A masked, non-sign-changing extreme contact

This family is real symmetric, has constant inertia (2,2), and obeys

\[
D+D^T=-ee^T,\qquad DH=HD^T,\qquad H'=-2(D+I)H.
\]

Its differentiation eigenvalues are -1+/-2i and -1+/-2sqrt(2)i. At a=0 its extreme sum is zero, but for every sufficiently small nonzero real a its extreme sum is strictly negative.

**Proof.** Direct multiplication verifies D+D^T=-ee^T and DH_0=H_0D^T. The characteristic polynomial of D is (z^2+2z+5)(z^2+2z+9). The intertwining identity shows H(a)=e^{-(D+I)a}H_0e^{-(D^T+I)a}, proving symmetry and inertia, as well as the differential identities.

The positive top eigenvalue is simple at zero. Taylor substitution in the characteristic polynomial gives its analytic branch

\[
\lambda_p(a)=1-2a+2a^2+4a^3+O(a^4).
\]

The negative double eigenvalue has distinct first-order slopes -2,+2, obtained by compressing H'(0). The branch with slope +2 is

\[
\lambda_{n,\mathrm{in}}(a)=-1+2a-2a^2+\tfrac43a^3+O(a^4).
\]

For a<0 this is the bottom branch; for a>0 the branch with slope -2 is the bottom. It follows that

\[
h(a)=\tfrac{16}{3}a^3+O(a^4)<0\quad(a<0),
\qquad h(a)=-4a+O(a^2)<0\quad(a>0).
\tag{7.2}
\]

To make the finite algebra checkable without an eigenvalue heuristic, write det(lambda I-H)=lambda^4-e_1lambda^3+e_2lambda^2-e_3lambda+e_4. The Taylor coefficients through order four are

\[
e_1=-\tfrac45-\tfrac85a+\tfrac{32}5a^2+\tfrac{128}5a^3-\tfrac{128}{15}a^4+O(a^5),
\]
\[
e_2=-\tfrac65+\tfrac{16}5a-\tfrac{48}5a^2+\tfrac{64}5a^4+O(a^5),
\]
\[
e_3=\tfrac45-\tfrac85a-\tfrac{32}5a^2+\tfrac{64}5a^3+\tfrac{128}{15}a^4+O(a^5),\qquad e_4=1/5.
\]

They follow by inserting the finite matrix-exponential Taylor polynomial and the Newton identities. The usual implicit-function argument applies at the simple positive root. At the negative root substitute lambda=-1+a mu and divide the characteristic polynomial by a^2. At a=0 the two roots in mu are distinct (+/-2), so the same argument gives the two analytic branches. Substituting their series yields (7.2). These exact algebraic identities, reproduced by the supplied symbolic check, establish the local signs without using floating-point samples. QED.

### Exact Hankel realization and its limits

The map v->u_v(t)=e^T exp(Dt)v is an isometry from R^4 into real L2(0,infinity): integrating the derivative of exp(D^T t)exp(Dt) and using stability gives integral exp(D^T t)ee^T exp(Dt)dt=I. Its image is the real exponential span with frequencies 2 and 2sqrt(2). On this span, (7.1) is the Hankel operator with initial kernel k(r)=e^T exp(Dr)H_0e. At parameter a its kernel is exp(-2a)k(r-2a), by the intertwining identity, so the whole family has the required oscillatory translation form. Its Laplace transform at a=0 is

\[
 e^T(zI-D)^{-1}H_0e
 =-{8z\over z^2+2z+9}+{8(3z-5)\over5(z^2+2z+5)}.
\tag{7.3}
\]

At poles -1+2i and -1+2sqrt(2)i, the residues are respectively 12/5+16i/5 and -4-i sqrt(2), with moduli 4 and 3sqrt(2). Thus this is a positive-real-weight two-frequency exponential Hankel family with an initial phase. The two frequencies are rationally independent, so that phase lies in their full torus orbit closure. It does not give failure of HPL: that closure also contains positive phases. The weights cannot both be made integers by one common positive rescaling.

**Conclusion of this route check.** A proof using only the rank-one boundary identities, common damping and finite rank cannot dismiss all multiple contacts as transversal. The example is not a counterexample to the integer-multiplicity HPL target, nor to audit_five L7.3. It shows that the exceptional local geometry retained there is real, and that strict negative dominance and/or these masked contacts require another argument for the residual class C.

## 8. Mathematical outcome and remaining task

The analytic covered class is enlarged by (3.2), (4.1) with verified group data, and (5.1). The optional computer-assisted covered class includes (6.2). These are unions with the existing A/B, singleton-dominant and first-moment narrow-band classes; no previous theorem is narrowed or overwritten. The finite addendum preserves this analytic/computer-assisted distinction in the complete-Weil transfer.

The new intrinsic beta estimate removes an internal-spacing conditioning loss, but small beta is not a sign theorem and does not replace a complementary spectral gap. The variance and gluing theorems cover close/tied groups quantitatively. The small-damping theorem covers every fixed distinct frequency vector only below its configuration-dependent threshold. The exact boxes address two genuine intermediate regimes, not the whole intermediate parameter space. The boundary example prevents an unjustified universal crossing assertion.

General class-C positivity outside this enlarged union remains unproved. Therefore unrestricted finite theorem A, the infinite case, and general NX implies RH are not established. audit_five remains partial and the next request must be an audit_five continuation. L5 and L8 should not be restarted without a concrete defect or review issue.
