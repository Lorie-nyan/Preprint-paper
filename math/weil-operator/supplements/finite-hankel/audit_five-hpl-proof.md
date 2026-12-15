> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five — Orbital nonvanishing, positive witnesses, and recurrence

**Status:** new proofs are `proved_pending_review`. Independent review and formal admission have not occurred. **Overall audit_five:** partial; L5 and L8 are complete as drafts, L6–L7 have explicit proved subclasses, and unrestricted class C remains open. This is not a proof of general HPL, NX, or RH.

**Sole plan:** `route-a/rh-nx/PLAN.md`. **Branch:** `codex/rh-nx-audit_four-sequential`. **Opening research commit:** `17901c7d9be45f9d68f668b999c88318332a2fd8`. **Opening main:** `2e6908c433bd8be9438fc332ddd519b25496f39b`. Source and dependency records are in `route-a/rh-nx/evidence/audit_five`.

## 0. Scope and source distinction

The executed request is the full audit_five work package L5–L8. The starting point is the actual audit_four manuscript, read in full, with its author audit, numerical report, proof ledger and source map. audit_four supplies exact coordinates, the relation-lattice criterion, and conditional perturbation estimates; it does not supply a universal positive witness. Its `proved_pending_review` status is retained wherever consumed here.

The determinant argument below is new work in this round, not an assertion found in audit_four or the detour. It proves the nonvanishing needed by **all** of L5, without a smallness or spectral-gap hypothesis. The class-C results are restricted: a separated dominant block and an explicitly narrow frequency band. The latter uses a proved operator error estimate for a coalescent reference; no replacement of the actual frequencies is made. Recurrence and restricted finite-case assembly are completed. The general class-C positive-witness problem is not closed.

| Work item | Actual result | Boundary |
|---|---|---|
| L5 | Nonvanishing on every orbit; HPL in all flip-accessible classes A/B | No separation, small beta, or multiplicity inequality required |
| L6 | Explicit dominant-block orbital witness | Quantitative dominance and inter-block conditions in section 4 |
| L7 | Explicit narrow-band witness for arbitrary multiplicities, including ties; stability and contact structure | Does not cover every tied or ill-conditioned class-C configuration |
| L8 | Qualitative recurrence of a fixed positive witness | No uniform return time for growing configurations |
| WP-FIN interface | Restricted finite exclusion | See `route-a/rh-nx/rounds/audit_five-theorem-A.md`; unrestricted finite exclusion remains open |

All hypotheses below concern the finite auxiliary Hankel family. They are not asserted to hold for the actual zeta ordinates unless justified by the stated case assumption. The formal records `A-NX-IMPLIES-RH`, `A-STAR-SIMPLE-INF`, and `UNVER-OFFLINE-FIRST-ORDER` are unchanged.

## 1. Exact object and notation

Fix an integer K>=1, delta>0, distinct positive real numbers gamma_1<...<gamma_K, and positive integers m_q. The proofs also permit positive real weights. On real L^2(0,infinity), put

\[
F_q(u)=\int_0^\infty u(t)e^{-(\delta+i\gamma_q)t}\,dt,
\quad
\mathcal H_\theta(u)=2\operatorname{Re}\sum_{q=1}^K m_qe^{i\theta_q}F_q(u)^2,
\]
\[
H(a)=\mathcal H_{\theta(a)},\qquad
\theta(a)=(2\gamma_q a)_q\pmod{2\pi},\qquad
h(a)=\lambda_{\max}(H(a))+\lambda_{\min}(H(a)).
\tag{1.1}
\]

The associated real self-adjoint operator has kernel

\[
k_a(x+y)=2\sum_qm_qe^{-\delta(x+y)}
\cos\bigl(2\gamma_q a-\gamma_q(x+y)\bigr).
\tag{1.2}
\]

Its range is the 2K-dimensional real exponential span V. It is zero on V-perp. On V its inertia is (K,K), by corpus Lemma C1(iii), or audit_four L1.1–L1.2. Thus both spectral extremes in (1.1) are nonzero and belong to the restriction to V. Real inner products are used throughout. Complexification below is an algebraic device; no self-adjoint ordering is used at a nonreal parameter.

Let

\[
\Lambda=\{n\in\mathbb Z^K:n\cdot\gamma=0\},\qquad
\Omega=\overline{\{\theta(a):a\in\mathbb R\}}=\Lambda^\perp.
\tag{1.3}
\]

The last equality and the classification A/B/C are audit_four L2.2–L2.3, still pending review. Classes A/B are exactly those for which every relation has even coefficient sum. Class A has all those sums zero; class B has a nonzero even sum. Class C has a relation with odd sum. The identity

\[
\mathcal H_{\theta+\pi\mathbf1}=-\mathcal H_\theta
\tag{1.4}
\]

is exact. In A/B the flip belongs to Omega; in C it does not.

## 2. L5: nonvanishing by complex-parameter spectral separation

### Lemma L5.1 — Cauchy representation and nonzero minors

List the signed frequencies in increasing order,

\[
\nu_1<\cdots<\nu_N,\qquad
\{\nu_j\}=\{-\gamma_K,\ldots,-\gamma_1,\gamma_1,\ldots,\gamma_K\},
\quad N=2K.
\]

Write s_j=delta+i nu_j and assign c_j=m_q when nu_j=+/-gamma_q. More generally, a fixed initial phase theta^0 is permitted by taking c_{+gamma_q}=m_q exp(i theta_q^0) and c_{-gamma_q}=m_q exp(-i theta_q^0). Define

\[
G_{ij}=\frac1{s_i+s_j},\qquad
D(a)=\operatorname{diag}(c_j e^{2i\nu_j a}),\qquad M(a)=D(a)G.
\tag{2.1}
\]

For real a, M(a) represents the complexification of H(a), with the indicated initial phase, on V_C. Every principal minor of G is nonzero, and M(a) is invertible for every complex a.

**Proof.** The functions f_j(t)=exp(-s_j t) are complex-linearly independent: derivatives at zero give a Vandermonde system with distinct s_j. Expanding (1.2) as a sum of complex exponentials gives

\[
H(a)f_j=\sum_i c_i e^{2i\nu_i a}f_i\int_0^\infty f_i(t)f_j(t)\,dt,
\]

which is (2.1). The integral is bilinear, not sesquilinear: G is a complex symmetric Cauchy matrix, not a positive Hermitian Gram matrix.

For a subset I, Cauchy's determinant identity gives

\[
\det G[I,I]=
\frac{\prod_{i<j,\ i,j\in I}(s_j-s_i)^2}
{\prod_{i\in I}2s_i\,
 \prod_{i<j,\ i,j\in I}(s_i+s_j)^2}\ne0.
\tag{2.2}
\]

Here no denominator vanishes because all s_i have positive real part; no numerator vanishes because they are distinct. For completeness, the general Cauchy identity follows by multiplying det(1/(x_i+y_j)) by the product of its denominators. The resulting polynomial is alternating separately in the x's and y's, hence divisible by the two Vandermonde products. Its degree equals theirs, so the quotient is constant. Evaluating a residue at x_N=-y_N reduces that constant to the size N-1 case, starting with 1 at N=1. Substituting x_i=y_i=s_i yields (2.2). Since all c_j are nonzero, invertibility of M(a) follows. QED.

### Lemma L5.2 — Exponentially separated characteristic roots

Let G be any complex N-by-N matrix whose leading principal minors Delta_j=det G[1:j,1:j] are nonzero; set Delta_0=1. Let r_1>...>r_N be real and c_j nonzero complex numbers. For

\[
M_t=\operatorname{diag}(c_j e^{r_jt})G,
\]

the N eigenvalues can be labelled, for sufficiently large real t, so that

\[
\lambda_j(t)=c_j\frac{\Delta_j}{\Delta_{j-1}}
 e^{r_jt}(1+o(1)),\qquad 1\le j\le N.
\tag{2.3}
\]

In particular their absolute values are pairwise distinct for all sufficiently large t.

**Proof.** Put S_j=r_1+...+r_j, a_j=Delta_j product_{i<=j} c_i, with S_0=0 and a_0=1. The coefficient e_j(t) in

\[
p_t(x)=\det(xI-M_t)=\sum_{j=0}^N(-1)^j e_j(t)x^{N-j}
\]

is the sum of principal j-minors. The subset {1,...,j} has uniquely largest sum of r_i. Its coefficient is nonzero; consequently

\[
e_j(t)=a_j e^{S_jt}(1+o(1)).
\tag{2.4}
\]

Fix j and substitute x=e^{r_jt}z. Divide the polynomial by exp((S_{j-1}+(N-j+1)r_j)t). The terms indexed j-1 and j have the same largest exponential order. Every other term is smaller: the difference is a sum of strict differences r_i-r_j. Uniformly on compact sets of z the normalized polynomial therefore tends to

\[
(-1)^{j-1}z^{N-j}(a_{j-1}z-a_j).
\tag{2.5}
\]

Choose a small disk around a_j/a_{j-1} whose closure excludes zero. The limiting polynomial has one simple zero in this disk and no boundary zeros. For sufficiently large t the normalized polynomial has the same number of zeros there. This last elementary root-persistence fact follows from the argument principle: the straight-line homotopy between the two boundary functions avoids zero once the uniform error is smaller than the limiting boundary modulus, so its integer winding number is unchanged. Taking successively smaller disks gives a root with the asserted relative asymptotic. The N disks in the original x-plane are disjoint for large t because r_i are distinct. They therefore account for all N roots. Their absolute ratios tend to infinity or zero. QED.

This uses elementary finite polynomial algebra and a one-contour argument principle, not a perturbation theorem for Hermitian matrices at complex t. Constants and the onset of the asymptotic depend on the fixed configuration. No uniform statement at coalescing frequencies is implied.

### Theorem L5.3 — No persistent opposite spectral pair on an orbit

For every configuration in section 1 and every fixed initial phase, the set

\[
\{a\in\mathbb R:\lambda_{\max}(H(a))+\lambda_{\min}(H(a))=0\}
\]

is locally finite. In particular h is not identically zero on any nonempty real interval, and is not identically zero on the actual orbit or its closure.

**Proof.** Use (2.1) at a=it with t tending to positive infinity. Its exponential rates are r_j=-2 nu_j, strictly decreasing. Lemmas L5.1–L5.2 apply. Thus, for large t, the eigenvalues of M(it) are nonzero and have pairwise different absolute values; no two are opposite.

Consider the entire function

\[
\mathscr R(a)=\det\bigl(M(a)\otimes I_N+I_N\otimes M(a)\bigr).
\tag{2.6}
\]

At the above imaginary parameters the eigenvalues are distinct, so M(it) is diagonalizable. Its Kronecker sum has eigenvalues lambda_i+lambda_j, all nonzero. Hence the entire function R is not identically zero.

If h(a)=0 at a real parameter, the self-adjoint restriction has nonzero eigenvalues +r and -r. The tensor product of corresponding complexified eigenvectors is in the kernel of the Kronecker sum, so R(a)=0. Zeros of a nonzero entire function are isolated and finite in every compact set. The zero set of h is a subset of them. QED.

This statement is about the auxiliary finite-rank family, not a new simplicity obligation or a simplicity theorem for the complete semilocal Weil operator. The analytic continuation is used only to prove nonidentity of (2.6), not to transfer a nonreal phase to the real orbit.

### Theorem L5.4 — HPL for all classes A and B

If every n in Lambda has even coefficient sum, then there is a real a_0 with h(a_0)>0. There is also a real parameter with h<0. This holds for arbitrary finite K, delta>0, distinct positive frequencies, and positive integer multiplicities, without a quantitative separation or small-beta assumption.

**Proof.** Theorem L5.3 gives an actual orbit point with h nonzero. If its value is positive there is nothing to prove. If it is negative, add pi times the all-ones vector to its phase. audit_four L2.3 puts this translated phase in Omega, and (1.4) gives a positive value there. By continuity there is a relatively open positive neighborhood in Omega. Density of the actual orbit gives an actual real parameter in that neighborhood. Interchanging signs gives the negative point. QED.

This completes the requested L5 draft. It avoids the detour's need to find a dominant perturbative block for A/B. For class C, L5.3 alone supplies nonvanishing, not a positive sign; it is not silently promoted to HPL there.

## 3. A bound that does not divide by internal gaps

The audit_four estimates remain available exactly under their hypotheses. In particular its retained-splitting cluster expression is

\[
h_r=\lambda_{\max}(D_r+P_r)-\lambda_{\max}(D_r-P_r),
\]

not the exactly degenerate simplification unless all retained singular values really coincide. No change to audit_four is required for the results below.

We will also use this consequence of the proof of audit_four L3.2. If Q and R are arbitrary real symmetric matrices, ||Q||<=s and ||R||=eta<=1/2, then

\[
L=(I+R)^{1/2}Q(I+R)^{1/2}=Q+P+E,
\quad P=(RQ+QR)/2,
\]
\[
\|P\|\le s\eta,\qquad \|E\|\le s\eta^2.
\tag{3.1}
\]

Anticommutation with a complex structure is not required for this particular estimate. To make the extension explicit, write (I+R)^(1/2)=I+R/2+S. The scalar identity used in audit_four gives ||S||<=eta^2/4 for eta<=1/2. Multiplying the finite product gives the norm bound (57/64)s eta^2<=s eta^2, exactly as in audit_four. This is an extension of that proof, not an application of a theorem with an unstated anticommutation hypothesis.

If the top and bottom eigenvalues of Q are simple, separated from their respective complementary spectra by at least d>0, and their normalized eigenvectors have zero P expectation, the same elementary two-by-two block estimate used in audit_four L3.3 gives

\[
|h(L)-h(Q)|\le
2s\eta^2+\frac{2s^2\eta^2}{d-2s\eta}
\le\frac{6s^2\eta^2}{d},
\tag{3.2}
\]

provided d<=s and eta<=d/(4s). Indeed each eigenvalue of Q+P differs from its unperturbed value by at most (s eta)^2/(d-2s eta); (3.1) adds s eta^2 at each end. These are two-sided extremal comparisons, not two unrelated trial-function upper bounds.

## 4. L6: an explicit separated dominant-block witness

Use the real basis phi_{q,c}(t)=exp(-delta t)cos(gamma_q t), phi_{q,s}(t)=exp(-delta t)sin(gamma_q t). Let G_R be its real positive Gram matrix and G_0 its block-diagonal part with 2-by-2 diagonal blocks. Put

\[
R=G_0^{-1/2}(G_R-G_0)G_0^{-1/2},\qquad \eta=\|R\|.
\tag{4.1}
\]

Define scalar bounds

\[
b_q=\frac{\delta}{\sqrt{\delta^2+\gamma_q^2}},\qquad
s_q=\frac{m_q}{2\delta}.
\]

For a chosen index q_* let

\[
d=s_{q_*}(1-b_{q_*})-
       \max_{q\ne q_*}s_q(1+b_q),
\quad s=s_{q_*}(1+b_{q_*}),
\quad p=\frac{m_{q_*}}{\sqrt{\delta^2+\gamma_{q_*}^2}}.
\tag{4.2}
\]

### Theorem L6.1 — Dominant-block sufficient conditions

For K>=2, suppose

\[
d>0,\qquad \eta\le\frac{d}{4s},\qquad
p>\frac{6s^2\eta^2}{d}.
\tag{4.3}
\]

Then the actual orbital parameter

\[
a_* =\frac{\arctan(\gamma_{q_*}/\delta)}{2\gamma_{q_*}}
\tag{4.4}
\]

satisfies

\[
h(a_*)\ge p-\frac{6s^2\eta^2}{d}>0.
\tag{4.5}
\]

An entirely explicit sufficient upper bound for eta is

\[
\bar\eta=\max_p\sum_{q\ne p}
\frac{2\delta}{\sqrt{(1-b_p)(1-b_q)}}
\left(
\frac1{\sqrt{4\delta^2+(\gamma_p-\gamma_q)^2}}+
\frac1{\sqrt{4\delta^2+(\gamma_p+\gamma_q)^2}}
\right).
\tag{4.6}
\]

Replacing eta by bar-eta in (4.3)–(4.5) is permitted. No relation-lattice condition is needed, so the theorem also covers genuine class-C configurations.

**Proof.** The real coefficient matrix of the quadratic form in moment coordinates is the block diagonal matrix

\[
M_\theta=\operatorname{diag}_q
2m_q\begin{pmatrix}\cos\theta_q&\sin\theta_q\\
\sin\theta_q&-\cos\theta_q\end{pmatrix}.
\]

The nonzero spectrum is that of M_theta G_R. With Q_0=G_0^(1/2) M_theta G_0^(1/2), this is similar to Q_0(I+R), and hence to (I+R)^(1/2)Q_0(I+R)^(1/2). No commutation of M_theta and G_0 is assumed.

Q_0 is an orthogonal direct sum of the exact one-quartet spectral blocks. The admitted one-quartet formula implies that the positive eigenvalue and the magnitude of the negative eigenvalue of block q both lie in

\[
[s_q(1-b_q),\ s_q(1+b_q)].
\tag{4.7}
\]

For example their product is s_q^2(1-b_q^2), their signed sum lies in [-2s_q b_q,2s_q b_q], and the quadratic formula gives precisely these bounds. The first condition in (4.3) makes both extremes of Q_0 belong to block q_*, with gaps at least d and norm at most s, uniformly in all phases. In particular d<s.

Every diagonal block of R is zero. Since Q_0 is block diagonal, P=(RQ_0+Q_0R)/2 also has zero diagonal blocks. Its expectation at both extremal vectors of the q_* block is therefore zero. Apply (3.2). At the phase (4.4), the signed sum for this block is exactly p, with its full multiplicity. This proves (4.5).

The least eigenvalue of G_R[q,q] is (1-b_q)/(4delta). Product-to-sum formulas bound the norm of its off-diagonal p,q block by one half the sum of the two reciprocals inside parentheses in (4.6). After normalization this gives the corresponding term of (4.6). The block norm matrix is real symmetric and nonnegative; its largest row sum bounds its operator norm. Thus eta<=bar-eta. QED.

**Actual class-C example, checked by elementary inequalities.** Take delta=1/10, gamma=(100,400), m=(2,1), q_*=1. The relation (4,-1) has sum 3. Here b_1<1/1000, b_2<1/4000, s<10.01, d>4.98, bar-eta<0.00107, and p>0.01999. These inequalities give 6s^2 bar-eta^2/d<0.00014, so h(a_*)>0.01985. The numerical report checks the example, but the displayed rational bounds, not floating-point sampling, establish its membership in the theorem.

This does not prove every unique-multiplicity class-C configuration. In particular the criterion can be inconclusive in the intermediate separation region. A largest multiplicity alone is not identified with a separated top singular value.

## 5. L7: narrow bands, ties, and continuity without Gram inversion

### Theorem L7.1 — A quantitative narrow-band orbital witness

Let g>0 be a reference frequency, M=sum_q m_q, and

\[
S_1=\sum_qm_q|\gamma_q-g|,\qquad
r_g=\sqrt{\delta^2+g^2},\qquad
 a_g=\frac{\arctan(g/\delta)}{2g}.
\]

Then

\[
\boxed{h(a_g)\ge\frac{M}{r_g}-\frac{\sqrt6}{\delta^2}S_1.}
\tag{5.1}
\]

Consequently S_1/M<delta^2/(sqrt(6) r_g) proves HPL. It suffices that every |gamma_q-g| be strictly below this bound. The conclusion allows arbitrary positive integer multiplicities, including all equal multiplicities, arbitrarily small distinct frequency gaps, and every relation class.

**Proof.** On the same real L^2 space compare the actual H(a_g) with the single-frequency reference H_ref whose frequency is g and multiplicity is M. Its extreme sum is exactly M/r_g by the one-quartet formula. This reference can have lower rank; no inverse Gram matrix is used.

The elementary inequality |cos u-cos v|<=|u-v| gives, with r=x+y,

\[
|k_{a_g}(r)-k^{\rm ref}_{a_g}(r)|
\le2S_1 e^{-\delta r}|2a_g-r|.
\]

Since integral over x,y>=0 of f(x+y) is integral_0^infinity r f(r)dr,

\[
\|H(a_g)-H_{\rm ref}(a_g)\|\le
2S_1\sqrt{J_\delta(a_g)},
\quad
J_\delta(a)=\frac{a^2}{\delta^2}-\frac a{\delta^3}
                  +\frac{3}{8\delta^4}.
\tag{5.2}
\]

This is a Hilbert–Schmidt bound obtained by integrating r exp(-2delta r)(2a-r)^2. Now 0<delta a_g<1/2, because arctan x<x for x>0. Thus J_delta(a_g)<=3/(8delta^4). The variational bound at each spectral extreme gives |h-h_ref|<=2||H-H_ref||. Inserting (5.2) yields (5.1). QED.

The actual frequencies are never identified with g. The rank-two comparison is accompanied by its explicit operator-norm error. It is made at a single fixed a_g; it is not extrapolated to arbitrarily large a. Recurrence below concerns the actual, unaltered frequency vector. This distinction avoids an interchange of coalescence and large-scale limits.

**Actual tied class-C example.** Take delta=1/10, gamma=(100,100+10^(-6),100+2*10^(-6)), and m=(1,1,1). Multiplication by 10^6 gives integer frequencies (10^8,10^8+1,10^8+2), and the relation (10^8+1,-10^8,0) has sum 1. Thus this is class C, not a hidden flip-accessible example. Choose g=100. Then S_1=3*10^(-6), M=3, and (5.1), using sqrt(6)<5/2, gives h(a_g)>0.0292. No conditioning bound or spectral-gap assumption is involved.

### Proposition L7.2 — Stability and the remaining exceptional set

At a fixed real a, two frequency vectors with the same delta and weights satisfy

\[
|h_\gamma(a)-h_{\widetilde\gamma}(a)|
\le4\sqrt{J_\delta(a)}\sum_qm_q|\gamma_q-\widetilde\gamma_q|.
\tag{5.3}
\]

The proof is the same kernel comparison as (5.2). Therefore, for fixed K, delta and weights, the set of ordered distinct positive frequency vectors satisfying HPL is open. By L5.4 it contains every rationally independent vector, and hence is dense. Its complement is relatively closed and is contained in the countable union of hyperplanes n dot gamma=0 with odd sum of coefficients.

For density, choose a vector v whose coordinates are rationally independent. On a sufficiently short line gamma+t v in the ordered chamber, each nonzero integer relation excludes at most one value of t. Avoiding this countable set gives rationally independent vectors arbitrarily close to gamma. The usual countability argument supplies such v, for example powers of a transcendental real number.

This is a geometric statement about parameter space, not a probability argument about the actual zeta ordinates. Density or openness does not make the exceptional set empty. The perturbation radius is controlled by an actual positive witness and need not be uniform.

## 6. Further class-C structure: the boundary identity

This section investigates PLAN's exact translation/compression alternative. It supplies an obstruction to non-sign-changing contacts, not an additional global positive-witness theorem.

### Proposition L7.3 — Opposite extremes cannot both have nonzero boundary projection

Let D_0:V->V be differentiation, and let e in V represent evaluation at zero: u(0)=<e,u>. Then

\[
D_0+D_0^*=-e\otimes e,\quad
D_0 H(a)=H(a)D_0^*,\quad
H'(a)=-2(D_0+\delta I)H(a).
\tag{6.1}
\]

For any r>0 such that +r and -r are eigenvalues, let E_+, E_- be their real eigenspaces and e_+, e_- the orthogonal projections of e. Exactly one of e_+, e_- is nonzero. If both extreme eigenvalues at an h=0 contact are simple, then the contact is transversal:

\[
h'(a)=r(\|e_+\|^2-\|e_-\|^2)\ne0.
\tag{6.2}
\]

**Proof.** All functions in V are smooth and exponentially decaying. Integration by parts gives <D_0u,v>+<u,D_0v>=-u(0)v(0), proving the first identity. Differentiation preserves V and has eigenvalues -delta+/-i gamma_q, all with negative real part.

The Hankel kernel identity gives D_0H+HD_0=-k_a tensor e. On V, k_a=He: testing against f gives <He,f>=(Hf)(0)=<k_a,f>. Combining this with D_0^*=-D_0-e tensor e proves the second identity. Direct differentiation of (1.2) proves the third.

If u in E_+ and v in E_-, the second identity implies <u,(D_0+D_0^*)v>=0. The first then gives u(0)v(0)=0, for all such u,v. Thus e_+ tensor e_-=0. If both projections vanished, the anticommutator identity would map E_+ into E_- and E_- into E_+. Their nonzero direct sum would be invariant under D_0, and D_0 restricted to it would be skew-adjoint. It would have a purely imaginary eigenvalue, contradicting the already known spectrum of D_0. Hence exactly one projection is nonzero.

For a simple normalized eigenvector u with eigenvalue lambda, differentiating the Rayleigh quotient and using (6.1) gives lambda'=lambda(|u(0)|^2-2delta). Add this at +r and -r to obtain (6.2). QED.

**Multiplicity information.** If e_+=0 and e_-!=0, differentiation maps E_+ injectively into E_- and maps E_- intersect e-perp injectively into E_+. Hence dim E_+<=dim E_-<=dim E_++1. The reversed inequalities hold if e_+!=0. Injectivity follows because zero is not an eigenvalue of D_0.

**Necessary form of a contact under failure of HPL.** Suppose h(a)<=0 for all a. At a contact the positive projection cannot be nonzero: the right derivative of the top positive eigenvalue is r||e_+||^2-2delta r, while the negative cluster has derivative 2delta r, giving a positive right derivative for h. If e_-!=0 and dim E_-=1, the left derivative of h is -r||e_-||^2, giving h>0 just to the left. Thus any such contact must have e_+=0 and dim E_->=2, with dim E_- equal to dim E_+ or dim E_++1.

The one-sided derivative assertions follow by compressing H'(a) to the isolated +r and -r spectral clusters. The off-cluster effect is O(t^2) by the same block estimate as audit_four L3.3; within a cluster the first-order slopes are the eigenvalues of that compression. No simplicity is assumed in this last necessary-condition statement.

These identities hold as well on every translated trajectory theta^0+2 gamma a, for theta^0 in Omega. Thus failure of HPL still permits two possibilities not excluded here: strict negative h on the orbit closure, or zeros in that closure with the exceptional multiplicity just described. A closure zero need not itself be attained by the original real orbit. The identities alone do not prove that a contact exists or that a class-C positive phase exists. No conclusion about simplicity of the complete Weil spectrum is inferred.

## 7. L8: recurrence with a fixed positive margin

### Theorem L8.1 — Arbitrarily large returns, without independence

Let omega be any vector in R^K and f a continuous real function on the closure of t->omega t modulo 2pi. If f(omega a_0)=c>0, then there are a_n tending to positive infinity with f(omega a_n)>=c/2.

**Proof.** Compactness gives a strictly increasing integer sequence n_j such that omega n_j modulo 2pi converges. Pass to a subsequence with n_{j+1}-n_j tending to infinity. Put q_j=n_{j+1}-n_j. In the compact torus group, omega q_j tends to zero, while q_j tends to positive infinity. Therefore omega(a_0+q_j) tends to omega a_0. Continuity gives f(omega(a_0+q_j))>=c/2 for all sufficiently large j. QED.

A witness initially obtained in the closure is first moved to an actual orbit point by continuity and density, as in L5.4. Apply the theorem with omega=2 gamma and f=h. This is a fixed finite configuration result. It does not bound the first return time, the gap between returns, or any dependence on a growing frequency set. The earlier Library recurrence note is not used as an admitted theorem; the proof is supplied here.

## 8. Assembly interface and exact remaining task

Let Good(delta,gamma,m) mean that at least one of the following explicitly proved conditions holds: (i) every integer relation has even coefficient sum; (ii) L6.1's dominant-block inequalities; (iii) L7.1's narrow-band inequality. K=1 is included in (i). An additional real top-layer pair is handled by the already admitted positive rank-one comparison, not by extending J.

For a nonempty finite off-line set with a Good quartet top layer, L5.4, L6.1 or L7.1 gives a positive witness, and L8.1 gives unbounded positive-margin returns. `route-a/rh-nx/rounds/audit_five-theorem-A.md` supplies the complete restricted finite exclusion using the actual corpus asymptotic and contact theorem.

Unrestricted class C remains open in this round, including unique and tied regimes outside these sufficient conditions. No theorem is inferred from small delta/gamma, an inaccessible phase, a flattened near-cluster, or positive numerical samples. The failure of a sufficient bound is not a counterexample to HPL.

The next research request is an **audit_five continuation**, not audit_six. It must address that residual class-C sign problem and expand the finite theorem only when justified. L5 and recurrence should not be restarted without a concrete defect or review issue.

## 9. Checks and external context

The numerical report and scripts test (2.3), real spectral assemblies, the prescribed class-C witnesses, the boundary identities, and a proposed odd-trace averaging shortcut.

**Odd-trace candidate tested and rejected.** PLAN proposes investigating odd traces, but does not assert nonnegativity of their orbital means. A stronger candidate examined here was that every odd power has nonnegative orbital mean for every positive-weight exponential family. For delta=1/10, gamma=(1,3,4), m=(2,1,5), two exact-integer algorithms give

\[
\frac1\pi\int_0^\pi\operatorname{Tr}H(a)^7\,da
=-\frac{39602485162078264783998481681816761437151439215770850681811718750}
{114078420446485683284977440864257850949136380707285812200757}<0.
\]

One algorithm extracts a Laurent coefficient by matrix-polynomial multiplication; the other independently sums the 13,804 zero-frequency cyclic words. A 90-digit real-Gram/64-phase comparison agrees. The finite-arithmetic transcript is an author check, not a formal THM-CA admission. It rejects only this stronger sufficient averaging candidate, not all uses of odd traces, not HPL, and not NX. None of L5-L8 or the finite-exclusion results uses this calculation as a premise.
 All floating-point outputs are `NUM`. They are not needed for L5.1–L8.1 or the analytic parameter inequalities in the examples.

A focused external search located Yafaev's *On finite rank Hankel operators* (arXiv:1304.2677), whose abstract concerns counts of positive and negative eigenvalues. No extreme-sum or orbital sign theorem was imported from it. The new arguments above are written out; audit_four's orbit and variational interfaces retain pending-review status. The search does not establish novelty or exhaust the literature.
