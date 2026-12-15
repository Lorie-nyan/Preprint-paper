> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_four — Exact Hankel structure and quantitative first-order theory

**Status:** `proved_pending_review` for the propositions and proofs below; computations are `NUM`. This is an out-of-corpus research manuscript, not a formal `THM` record. Independent review and formal admission have not occurred.


## 0. Scope, provenance, and results

The task is the complete audit_four scope A–D, namely the detour's L1–L4, not a general HPL proof. The starting definitions and candidate formulas are in `route-a/rh-nx/rounds/audit_two-hpl-detour-notes.md`, sections 1–4. The admitted interface is `route-a/legacy/attempts/limit/offline-leading-order.md`, section III.0.2, Lemma C1, Corollary ASY.2, and Corollary ASY.3(a). That source identifies the same real-linear map Phi and the same signs and multiplicities used here. Its finite-case implication still has HPL as a premise.

The new material is the exact normalized metric, a self-contained orbit-closure proof, explicit perturbation bounds, a retained-splitting cluster formula, and lossless block-conditioning estimates. The one-quartet formula is reused and checked, not claimed as a new theorem. No claim is made about the sign of h at a new orbital witness.

| Task | Local result | Status |
|---|---|---|
| A / L1 | Exact coordinates, norm, normalized pairing, complex structure, contraction criteria | `proved_pending_review`, sections 1–3 |
| B / L2 | Flip, diagonal-circle mean, orbit closure, relation classes and exact reductions | `proved_pending_review`, section 4 |
| C / L3 | Explicit norm and operator remainders; simple-top and top-cluster bounds; gap-free fallback | `proved_pending_review`, sections 5–7 |
| C / L4 | Dimension-explicit conditioning and exact block grouping; spectral-cluster selection | `proved_pending_review`, section 8 |
| D | Eight historical configurations, two numerical assemblies, high-precision spot checks, author audit | `NUM` / author checks, section 10 and linked records |

The formal states remain `A-NX-IMPLIES-RH: CONJ`, `A-STAR-SIMPLE-INF: OPEN`, and `UNVER-OFFLINE-FIRST-ORDER: OPEN` in its already narrowed finite-window scope. The infinite off-line case is outside audit_four.

## 1. Object and conventions

Fix a finite integer K >= 1, delta > 0, distinct frequencies

\[
0<\gamma_1<\cdots<\gamma_K,
\]

and multiplicities m_q in the positive integers. The proofs also hold for positive real m_q, but the intended zero multiplicities are integers. Work on the real Hilbert space L^2(0,infinity), with inner product the integral of the product. On C^K considered as a real Hilbert space use

\[
(x,y)_{\mathbb R}=\operatorname{Re}(x^*y).
\]

Complex conjugation, transpose, and conjugate transpose are denoted by a bar, T, and *. Operator norms are induced by the indicated Hilbert norm. All square roots of positive Hermitian or real self-adjoint operators are the positive square roots.

Put

\[
\kappa_q(t)=e^{-(\delta+i\gamma_q)t},\quad
F_q(u)=\int_0^\infty u(t)\kappa_q(t)\,dt,\quad
D_\theta=\operatorname{diag}(m_qe^{i\theta_q}),
\]

\[
\mathcal H_\theta(u)=2\operatorname{Re}\sum_qm_qe^{i\theta_q}F_q(u)^2,
\qquad h(\theta)=\lambda_{\max}(\mathcal H_\theta)+\lambda_{\min}(\mathcal H_\theta).
\tag{1.1}
\]

The same symbol denotes the bounded real self-adjoint operator associated to the form. Define

\[
V=\operatorname{span}_{\mathbb R}\{\operatorname{Re}\kappa_q,
\operatorname{Im}\kappa_q:1\le q\le K\}.
\]

The range of H_theta is in V and it vanishes on V-perp. The construction of J below is on V, not on the whole semilocal Weil operator domain. A real top-layer pair (gamma = 0) is not included in this even-dimensional complex structure. The admitted ASY.2 interface treats that additional positive rank-one term separately by monotonicity of both spectral extremes.

## 2. L1: exact coordinates and exact metric

### Proposition L1.1 — Coordinates and normalized pairing

The map Phi: V -> C^K, u -> z = (F_q(u)), is a real-linear bijection. Every u in V has a unique representation

\[
u=\operatorname{Re}\sum_pw_p\overline{\kappa_p},\qquad w\in\mathbb C^K.
\]

With

\[
A_{qp}=\frac1{2\delta+i(\gamma_q-\gamma_p)},\qquad
B_{qp}=\frac1{2\delta+i(\gamma_q+\gamma_p)},
\tag{2.1}
\]

A is Hermitian positive definite, B is complex symmetric, and

\[
z=\tfrac12(Aw+B\bar w),\qquad
\|u\|^2=\tfrac12\{w^*Aw+\operatorname{Re}(w^T\bar B w)\}
       =\operatorname{Re}(w^*z).
\tag{2.2}
\]

Set

\[
E=A^{-1/2}B\overline{A^{-1/2}},\quad
T y=E\bar y,\quad I_0y=iy,\quad \beta=\|E\|.
\tag{2.3}
\]

Here T is a real-linear self-adjoint operator, T I_0 = -I_0 T, and

\[
\|T\|=\beta<1.
\tag{2.4}
\]

For y = A^{-1/2}z, the exact induced norm is

\[
\boxed{N(z)=\|\Phi^{-1}z\|^2
       =2\,(y,(1+T)^{-1}y)_{\mathbb R}.}
\tag{2.5}
\]

In particular,

\[
\frac{2}{1+\beta}|y|^2\le N(z)\le\frac{2}{1-\beta}|y|^2.
\tag{2.6}
\]

**Proof.** The 2K exponentials with exponents -delta +/- i gamma_q are linearly independent. Indeed, an a.e. vanishing finite exponential sum is everywhere zero by continuity; its derivatives of orders 0 through 2K-1 at zero yield a Vandermonde system with distinct exponents. Taking conjugate pairs gives real dimension 2K and uniqueness of the representation in w. If Phi(u) = 0, u is orthogonal to both real and imaginary parts of every kappa_q, hence to V; since u belongs to V it is zero. Equality of real dimensions proves surjectivity. This is exactly the Phi of corpus Lemma C1(iii), restricted to the quartet-only case.

Direct integration gives (2.1). The integral of the squared modulus of sum w_p conjugate(kappa_p) is w* A w; independence gives positive definiteness. Expanding u and u^2 gives both identities in (2.2). In particular, the real part of w* B conjugate(w) equals that of w^T conjugate(B) w; no transpose can be omitted.

E is symmetric because A^{-1/2} is Hermitian and B^T = B. Thus T is self-adjoint for the real inner product. Conjugation is an isometry, so ||T|| = ||E||. The identity T(iy) = -iTy gives spectral symmetry of T about zero.

For x = A^{1/2}w and y = A^{-1/2}z, (2.2) becomes

\[
2y=x+T x,\qquad \|u\|^2=\tfrac12(x,(1+T)x)_{\mathbb R}.
\]

The last quadratic form is positive definite because w -> u is injective. Consequently 1+T is positive definite. The spectrum of T is symmetric, so positivity implies both endpoints lie strictly between -1 and 1; hence beta < 1. Substituting x = 2(1+T)^{-1}y into Re(w* z) proves (2.5), and (2.6) follows from the spectral theorem. QED.

The inequality beta < 1 is pointwise for each fixed finite configuration. It is not a configuration-uniform separation from 1.

### Proposition L1.2 — Exact self-adjoint spectral model

Define the complex symmetric matrix and real self-adjoint operator

\[
C_\theta=(A^{1/2})^T D_\theta A^{1/2},\qquad
Q_\theta y=\overline{C_\theta}\,\bar y.
\tag{2.7}
\]

Then (y,Q_theta y)_R = Re(y^T C_theta y), Q_theta I_0 = -I_0 Q_theta, and its real eigenvalues are

\[
\sigma_1\ge\cdots\ge\sigma_K>0> -\sigma_K\ge\cdots\ge-\sigma_1,
\]

where the sigma_j are the singular values of C_theta. Put

\[
W=(1+T)^{1/2},\qquad L_\theta=WQ_\theta W.
\tag{2.8}
\]

The nonzero spectrum of H_theta is exactly the spectrum of L_theta, including multiplicities; consequently h(theta) = lambda_max(L_theta) + lambda_min(L_theta). Both have inertia (K,K).

**Proof.** Re(y^T C y) is represented by conjugate(C) conjugate(y), not by C conjugate(y). Symmetry of C establishes real self-adjointness. Also Q^2 = conjugate(C) C = C* C, while anticommutation with I_0 pairs positive and negative eigenvalues. C is invertible because A and D are invertible, which gives the asserted singular values and nonzero inertia without invoking a separate Takagi-factorization theorem.

The numerator H_theta is 2(y,Qy)_R, and its norm denominator is (2.5). The generalized equation is Q y = lambda (1+T)^{-1}y. Substitution y = W x gives L x = lambda x. Congruence preserves inertia. The zero eigenvalue from V-perp does not change either extreme because both signs already occur on V. QED.

For numerical checking, in coordinates y = a+ib the real matrices are

\[
T=\begin{pmatrix}\operatorname{Re}E&\operatorname{Im}E\\
\operatorname{Im}E&-\operatorname{Re}E\end{pmatrix},\qquad
Q=\begin{pmatrix}\operatorname{Re}C&-\operatorname{Im}C\\
-\operatorname{Im}C&-\operatorname{Re}C\end{pmatrix}.
\tag{2.9}
\]

## 3. HPL.2: complex structure and contraction criteria

### Proposition L1.3 — The phase-independent complex structure

On V define J = Phi^{-1} I_0 Phi. Then J is real-linear, independent of theta, J^2 = -1, and

\[
\mathcal H_\theta(Ju)=-\mathcal H_\theta(u).
\tag{3.1}
\]

Its exact norm is

\[
\boxed{\|J\|^2=\frac{1+\beta}{1-\beta}.}
\tag{3.2}
\]

If v is a bottom eigenvector and ||Jv|| < ||v||, then h(theta) > 0. If u is a top eigenvector and ||Ju|| < ||u||, then h(theta) < 0. These implications do not require simplicity of either extreme.

**Proof.** The algebraic identities follow from multiplication by i in the z coordinates. A^{1/2} commutes with I_0, so in y coordinates the same complex multiplication represents J. Anticommutation gives

\[
N(i z)=2(y,(1-T)^{-1}y)_{\mathbb R}.
\]

The two metric operators are functions of T, so the maximal squared norm ratio is max over t in Sp(T) of (1+t)/(1-t). The endpoint beta is attained in finite dimension and gives (3.2).

Write b = lambda_min(H_theta) < 0. A bottom eigenvector v satisfies H_theta(Jv) = -b ||v||^2. Hence lambda_max is at least -b ||v||^2/||Jv||^2. Strict contraction makes this strictly greater than -b. For a top eigenvector with eigenvalue a > 0, lambda_min is at most -a ||u||^2/||Ju||^2, strictly less than -a under contraction. QED.

If B = 0 in an abstract coordinate model satisfying L1.1, then T = 0, J is orthogonal, and the spectrum is symmetric: h is identically zero. Conversely J is orthogonal in this model only when beta = 0. In the actual exponential family, B_qq = 1/(2delta+2i gamma_q) is nonzero, so B = 0 is an abstract benchmark, not an attainable finite configuration. Nonzero B alone does not prove nonvanishing of the extreme sum on the required orbit.

### The already admitted K = 1 check

For K = 1 the corpus formula is

\[
h(\theta)=m\frac{\delta\cos\theta+\gamma\sin\theta}{\delta^2+\gamma^2}.
\tag{3.3}
\]

Here C = m e^{i theta}/(2delta), E = delta/(delta+i gamma), and sigma_1 = m/(2delta). Choosing the unit positive Q-eigenvector y = exp(-i theta/2) gives

\[
2\sigma_1(y,Ty)_{\mathbb R}
=\frac m\delta\operatorname{Re}(Ee^{i\theta})
=m\frac{\delta\cos\theta+\gamma\sin\theta}{\delta^2+\gamma^2}.
\tag{3.4}
\]

It is exact, not merely asymptotic, because trace(L) = trace(Q(1+T)) = trace(QT) in real dimension two. For an explicit contraction check take phi = arctan(gamma/delta) and theta = phi. Then E = beta exp(-i phi) and Q = sigma_1 exp(-i phi) conjugation, so T = (beta/sigma_1)Q. A negative Q-eigenvector is also an eigenvector of L and T, with T-eigenvalue -beta. Its corresponding bottom vector v therefore satisfies

\[
\frac{\|Jv\|^2}{\|v\|^2}=\frac{1-\beta}{1+\beta}<1,
\qquad h=2\sigma_1\beta>0.
\]

Thus the entered formula and the J criterion agree at a concrete positive phase. The general criterion is only a sufficient test; no equivalence is asserted in higher rank. The multiplicity m remains in every formula.

## 4. L2: exact symmetry and the actual orbit

### Proposition L2.1 — Flip and diagonal-circle mean

For every theta,

\[
\mathcal H_{\theta+\pi\mathbf1}=-\mathcal H_\theta,\qquad
h(\theta+\pi\mathbf1)=-h(\theta).
\tag{4.1}
\]

The function h is continuous and

\[
\int_0^{2\pi}h(\theta+s\mathbf1)\,ds=0.
\tag{4.2}
\]

Equivalently the detour's integral from 0 to pi of h(theta+2phi 1) is zero.

**Proof.** D changes sign under the flip. Eigenvalue extremes change sign and interchange, proving (4.1). Continuity follows from the finite-dimensional self-adjoint representation (2.8) and the variational bound |lambda_ext(X)-lambda_ext(Y)| <= ||X-Y||. Split the integral into intervals of length pi and use (4.1). QED.

### Proposition L2.2 — Orbit closure, proved here without a new CLASSIC input

Let

\[
\theta(a)=(2\gamma_q a)_q\pmod{2\pi},\quad
\Omega=\overline{\{\theta(a):a\in\mathbb R\}},\quad
\Lambda=\{n\in\mathbb Z^K:n\cdot\gamma=0\}.
\]

Then

\[
\boxed{\Omega=\Lambda^\perp
=\{x\in\mathbb T^K:e^{i n\cdot x}=1\text{ for all }n\in\Lambda\}.}
\tag{4.3}
\]

**Proof.** Omega is a closed subgroup of the torus, being the closure of a subgroup. Every character indexed by Lambda is one on the orbit and hence on its closure, giving one inclusion.

For the reverse inclusion use the translation-invariant metric on the torus and f(x) = distance(x,Omega). This is continuous and invariant under all translations in Omega. Its Fourier coefficients satisfy, for every real a,

\[
\widehat f(n)=e^{2ia n\cdot\gamma}\widehat f(n).
\]

Thus a coefficient can be nonzero only if n lies in Lambda. Approximate f uniformly by its tensor Fejer sums. For completeness the one-variable kernels are

\[
F_N(t)=\frac1N\left|\sum_{j=0}^{N-1}e^{ijt}\right|^2.
\]

They are nonnegative, have normalized integral one, are trigonometric polynomials, and their normalized integral outside any fixed neighborhood of zero tends to zero: away from zero the geometric-sum formula bounds F_N by a constant times 1/N. Uniform continuity then shows that convolution with the product of these kernels converges uniformly to f. These convolutions have Fourier support in Lambda. For x in Lambda-perp each such trigonometric polynomial takes the same value at x and zero. Passing to the uniform limit gives f(x)=f(0)=0, so x lies in Omega. QED.

This establishes the needed Kronecker-type statement inside the local manuscript. No unadmitted Pontryagin-duality or Kronecker–Weyl assertion is used as a hidden premise. The background operations are finite Fourier sums, integration of continuous functions on a compact torus, and uniform continuity. Independent review of this proof remains pending.

### Corollary L2.3 — Relation classes and the exact reduction

The orbit closure contains the flip pi 1 exactly when every n in Lambda has even coefficient sum. It contains the entire diagonal circle {s 1} exactly when every such coefficient sum is zero. These follow by substituting x = pi 1 or s 1 in (4.3).

There are three exhaustive classes:

* **A:** every relation has sum zero; Omega contains the diagonal circle.
* **B:** every relation has even sum, and some has nonzero sum; Omega contains the flip but not the whole diagonal circle.
* **C:** some relation has odd sum; Omega does not contain the flip.

In A and B, existence of an orbital positive value is equivalent to h not being identically zero on Omega. Indeed a nonzero value and its flipped value have opposite signs, and continuity/density converts any positive value on Omega into one at an actual theta(a). In C this argument is unavailable. Zero mean along a diagonal circle outside Omega cannot be used to force an orbital positive value. Even in A and B, proving nonvanishing remains a separate audit_five task.

For a continuous-time orbit the relation is n dot gamma = 0 exactly, not an integer congruence appropriate to a discrete-time orbit. No independence hypothesis on zeta-zero ordinates has been introduced.

## 5. L3: first-order term and explicit operator remainder

In this and the next sections theta is fixed unless a uniformity is explicitly stated. Abbreviate Q_theta to Q, sigma_1 to sigma, and set

\[
P=\tfrac12(TQ+QT).
\tag{5.1}
\]

P is real self-adjoint, ||P|| <= sigma beta, and P commutes with I_0 because both factors anticommute with I_0.

### Proposition L3.1 — Exact norm remainder

With S = conjugate(A^{-1}) conjugate(B) A^{-1},

\[
N(z)=2z^*A^{-1}z-2\operatorname{Re}(z^TSz)+R_N(z),
\quad 0\le R_N(z)\le\frac{2\beta^2}{1-\beta}|A^{-1/2}z|^2.
\tag{5.2}
\]

**Proof.** The exact resolvent identity

\[
(1+T)^{-1}=1-T+T^2(1+T)^{-1}
\]

gives the formula and bounds by the spectral theorem. The middle term satisfies

\[
(y,Ty)_{\mathbb R}
=\operatorname{Re}(z^T\overline{A^{-1}}\bar B A^{-1}z).
\]

The factor T^2(1+T)^{-1} is positive semidefinite. This is an identity with a bounded remainder, not an uncontrolled power series. QED.

### Proposition L3.2 — Square-root remainder and a gap-free approximation

For 0 <= beta < 1 define

\[
r_\beta=\frac{\beta^2}{2(1+\sqrt{1-\beta})^2},\quad
b_\beta=\frac{\beta^2}{4}+2(1+\beta/2)r_\beta+r_\beta^2.
\tag{5.3}
\]

Then

\[
\boxed{\|L-Q-P\|\le\sigma b_\beta.}
\tag{5.4}
\]

For beta <= 1/2 one may use the simpler bound b_beta <= beta^2. Consequently, for

\[
h_{\rm full}=\lambda_{\max}(Q+P)+\lambda_{\min}(Q+P),
\]

\[
\boxed{|h-h_{\rm full}|\le2\sigma b_\beta,
\quad\text{in particular }|h-h_{\rm full}|\le2\sigma\beta^2
\text{ if }\beta\le\tfrac12.}
\tag{5.5}
\]

This is a full 2K-dimensional approximation and requires no spectral gap.

**Proof.** Write W = 1 + T/2 + R. The scalar identity

\[
\sqrt{1+t}-1-t/2=-\frac{t^2}{2(1+\sqrt{1+t})^2}
\]

and the spectral theorem give ||R|| <= r_beta. Expanding the finite product WQW, not an infinite series, gives

\[
L-Q-P=\tfrac14TQT+(1+T/2)QR+RQ(1+T/2)+RQR.
\]

Taking norms proves (5.4). If beta <= 1/2, r_beta <= beta^2/4; hence

\[
b_\beta\le\beta^2\{1/4+5/8+1/64\}
=\tfrac{57}{64}\beta^2\le\beta^2.
\]

The variational eigenvalue bound applied at each extreme gives (5.5). QED.

### The first-order expression

If sigma is a simple positive eigenvalue of Q and y_+ is a real-unit eigenvector, define

\[
\boxed{h_1=2\sigma(y_+,Ty_+)_{\mathbb R}
=2\sigma\frac{\operatorname{Re}(z_+^TSz_+)}{z_+^*A^{-1}z_+},
\qquad z_+=A^{1/2}y_+.}
\tag{5.6}
\]

Indeed the P expectation at y_+ is sigma(y_+,Ty_+). Its expectation at I_0 y_+, the negative partner, is the same, since P commutes with I_0. Thus the two first-order shifts add, not subtract. This recovers the detour's formula from the exact metric. No global continuous choice of a simple eigenvector is required. At a tie, (5.6) with an arbitrary chosen top vector is not a valid substitute for the cluster theorem below.

## 6. Explicit block comparison and the simple-top theorem

### Lemma L3.3 — An elementary extremal block bound

Let a real self-adjoint matrix Y, in an orthogonal decomposition, have blocks A_0, B_0, D_0. If

\[
a=\lambda_{\max}(A_0)>d=\lambda_{\max}(D_0),\qquad \|B_0\|\le b,
\]

then

\[
0\le\lambda_{\max}(Y)-a\le\frac{b^2}{a-d}.
\tag{6.1}
\]

**Proof.** A top vector in the first block gives the lower bound. For arbitrary unit (x,y), its quadratic form is at most a|x|^2+2b|x||y|+d|y|^2. The larger eigenvalue of the 2 by 2 matrix with entries a,b,b,d is at most a+b^2/(a-d), using sqrt(s^2+4b^2) <= s+2b^2/s for s=a-d>0. The bottom version follows by replacing Y by -Y. QED.

### Theorem L3.4 — Simple top, explicit constant

For K >= 2 let g = sigma_1-sigma_2 > 0. For K = 1 use g = sigma_1, a conservative separation from the complementary negative eigenvalue. If

\[
\boxed{\beta\le\frac{g}{4\sigma_1},}
\tag{6.2}
\]

then

\[
\boxed{|h-h_1|\le
2\sigma_1\beta^2+
\frac{2\sigma_1^2\beta^2}{g-2\sigma_1\beta}
\le\frac{6\sigma_1^2\beta^2}{g}.}
\tag{6.3}
\]

This supplies the detour's proposed order with explicit constant C = 6 and an explicit admissibility condition. Constants are dimension-independent once sigma_1, beta, and g are specified. No condition on delta/|gamma_p-gamma_q| is hidden in this statement; such spacings can affect beta and g through the exact matrices.

**Proof.** Set eta = sigma_1 beta. The condition implies beta <= 1/4, since g <= sigma_1. Apply Lemma L3.3 to Q+P relative to its unperturbed one-dimensional positive top subspace. Its compressed top value is sigma_1+(y_+,Py_+); its distance from the complementary top is at least g-2eta, while the off-diagonal block norm is at most eta. The error at this extreme is between zero and eta^2/(g-2eta). Apply the same argument to -(Q+P) with the negative partner. Summing absolute errors bounds the difference of the two extremes from h_1 by 2eta^2/(g-2eta). Equation (5.4) adds at most 2sigma_1 beta^2. Finally g-2eta >= g/2 and g <= sigma_1 give (6.3). QED.

The sum-of-errors estimate is deliberately conservative. In K = 1, equation (3.4) gives the stronger exact equality h = h_1 even outside (6.2).

## 7. Cluster theorem: retain the internal splitting

### Theorem L3.5 — Separated top cluster

Let E_+ be the positive spectral subspace of Q for sigma_1,...,sigma_r, where 1 <= r <= K and

\[
g_r=\sigma_r-\sigma_{r+1}>0,\qquad \sigma_{K+1}:=0.
\]

Choose an orthonormal real eigenbasis U of E_+ and write

\[
D_r=\operatorname{diag}(\sigma_1,\ldots,\sigma_r),\quad
Z_r=U^T T U,\quad
P_r=U^T P U=\tfrac12(Z_rD_r+D_rZ_r).
\tag{7.1}
\]

Define the retained-splitting quantity

\[
\boxed{h_r=\lambda_{\max}(D_r+P_r)
                 -\lambda_{\max}(D_r-P_r).}
\tag{7.2}
\]

If beta <= g_r/(4sigma_1), then

\[
\boxed{|h-h_r|\le
2\sigma_1\beta^2+
\frac{2\sigma_1^2\beta^2}{g_r-2\sigma_1\beta}
\le\frac{6\sigma_1^2\beta^2}{g_r}.}
\tag{7.3}
\]

No lower bound is required for any of the internal spacings sigma_j-sigma_{j+1}, j<r. Exact ties and near-ties within the cluster are allowed.

**Proof.** I_0 identifies E_+ with the negative partner E_-. Under this identification Q restricts to -D_r and P restricts to P_r, since P commutes with I_0. Thus the sum of the compressed positive maximum and negative minimum is

\[
\lambda_{\max}(D_r+P_r)+\lambda_{\min}(-D_r+P_r)=h_r.
\]

The complementary positive top is bounded above by sigma_{r+1}+eta; for r=K the true complement is negative and the bound 0+eta is conservative. The first-block top is at least sigma_r-eta, so Lemma L3.3 applies with separation at least g_r-2eta. Apply it also to the negative partner, then add the square-root remainder exactly as in Theorem L3.4. QED.

For an exactly degenerate top cluster D_r = sigma_1 times the identity, the formula reduces to

\[
h_r=\sigma_1\{\lambda_{\max}(Z_r)+\lambda_{\min}(Z_r)\},
\tag{7.4}
\]

which agrees with the detour's compressed R_theta formula, including its normalization. For a nearly degenerate cluster one must use (7.1)–(7.2), not simply replace every sigma_j by sigma_1.

### Proposition L3.6 — Why flattening a near-cluster is not justified

In the abstract normalized model take 0 < b < 1/3,

\[
D=\operatorname{diag}(1,1-3b),\quad Z=\operatorname{diag}(-b,b),\quad
Q=\operatorname{diag}(D,-D),\quad T=\operatorname{diag}(Z,-Z).
\]

The standard complex structure pairs the two blocks. T and Q anticommute with it, beta=b, and 1+T is positive. Since T and Q commute, L=Q+P exactly. Its extremes have sum -2b: the positive maximum is 1-b, and the negative minimum is -(1+b). But the unjustified flattened expression sigma_1(lambda_max(Z)+lambda_min(Z)) is zero. The error is order beta, not order beta^2. Formula (7.2) is exact in this example.

This is an exact counterexample to an unrestricted *abstract perturbative simplification*. It is not asserted to arise from the Cauchy Gram matrices (2.1), and it is not a counterexample to HPL. It shows why a proof for the exponential family cannot discard internal splitting without an additional justified estimate.

### Gap-free fallback and cluster choice

Start with r=1 and enlarge the positive top cluster until g_r >= 4sigma_1 beta. Never split an exact tie at its boundary. If such r exists, apply (7.3). If no such r exists, use the full 2K-dimensional formula (5.5); do not divide by a vanishing gap or declare an unverified cluster estimate uniform. If beta > 1/2, use the exact b_beta in (5.3), or simply the exact operator L. A valid error bound need not be small enough to decide a sign.

## 8. L4: conditioning and lossless frequency grouping

### Proposition L4.1 — Dimension-explicit bounds

Let a_min = lambda_min(A), a_max = lambda_max(A), epsilon_B = delta/gamma_1, and kappa(A) = a_max/a_min. Define

\[
b_* =\max_q\sum_p\frac1{\sqrt{4\delta^2+(\gamma_q+\gamma_p)^2}}.
\]

Then

\[
\boxed{\beta\le\frac{\|B\|}{a_{\min}}
\le\frac{b_*}{a_{\min}}
\le\frac{K}{2\gamma_1a_{\min}}
=\frac{K\varepsilon_B\kappa(A)}{2\delta a_{\max}}
\le K\varepsilon_B\kappa(A).}
\tag{8.1}
\]

If

\[
\alpha=\max_q\sum_{p\ne q}
\frac{2\delta}{\sqrt{4\delta^2+(\gamma_q-\gamma_p)^2}}<1,
\]

then also

\[
\beta\le\frac{2\delta b_*}{1-\alpha}
\le\frac{K\varepsilon_B}{1-\alpha}.
\tag{8.2}
\]

**Proof.** Submultiplicativity gives the first bound. Symmetry of the matrix of absolute values gives ||B|| <= sqrt(||B||_1 ||B||_infinity) = b_*. Every absolute entry is at most 1/(2gamma_1). Also a_max >= A_qq = 1/(2delta). This proves (8.1). The Hermitian off-diagonal row bound for 2delta A gives a_min >= (1-alpha)/(2delta), proving (8.2). These row bounds follow directly by bounding cross terms with 2|x_p x_q| <= |x_p|^2+|x_q|^2. QED.

The factor K has not been suppressed. This is a rigorous replacement of the detour's informal “epsilon_B times condition number” description, not a proof that a sharper factor-free estimate is impossible. Exact beta may be much smaller than these sufficient upper bounds. A small epsilon_B by itself does not verify any of the gap/smallness hypotheses used above.

### Proposition L4.2 — Exact block preconditioning

Partition the frequency indices into nonempty blocks I_1,...,I_s. Let A_j = A[I_j,I_j] and A_0 = diag(A_1,...,A_s), and put

\[
R=A_0^{-1/2}(A-A_0)A_0^{-1/2},\quad
E_0=A_0^{-1/2}B\overline{A_0^{-1/2}},\quad \eta=\|R\|.
\]

If eta < 1, then

\[
\boxed{\beta\le\frac{\|E_0\|}{1-\eta}.}
\tag{8.3}
\]

For entirely explicit block bounds, set

\[
a_{jk}=\|A_j^{-1/2}A[I_j,I_k]A_k^{-1/2}\|\quad(j\ne k),
\]

\[
b_{jk}=\|A_j^{-1/2}B[I_j,I_k]\overline{A_k^{-1/2}}\|,
\quad \beta_j=b_{jj}.
\]

Then

\[
\eta\le\max_j\sum_{k\ne j}a_{jk},\qquad
\|E_0\|\le\max_j\left(\beta_j+\sum_{k\ne j}b_{jk}\right).
\tag{8.4}
\]

**Proof.** From A >= (1-eta)A_0 obtain ||A^{-1/2}A_0^{1/2}|| <= (1-eta)^{-1/2}. With M = A^{-1/2}A_0^{1/2}, E = M E_0 M^T, proving (8.3). For (8.4), bound each block output norm by the corresponding nonnegative scalar matrix acting on the vector of input block norms. The scalar matrices are symmetric because A is Hermitian and B is symmetric; their operator norms are bounded by maximum row sum. QED.

This grouping is lossless: all distinct frequencies, all multiplicities, and all inter-block entries remain. Near frequencies may be grouped and orthonormalized internally; they are **not** replaced by a common frequency or an added “effective multiplicity.” Any such approximation would require a separate error theorem. Merging all frequency blocks makes eta=0 but leaves beta unchanged; it does not guarantee beta is small. Frequency grouping for A is also different from selecting a spectral top cluster of Q in section 7.

Ill-conditioning therefore has an explicit place in the estimates, and a usable block formulation is available, but no configuration-uniform conditioning theorem has been asserted.

## 9. What these results do and do not supply to audit_five

For a point theta in Omega, any of the following is a sufficient *checked inequality* for a positive witness:

\[
h_1(\theta)>\frac{6\sigma_1(\theta)^2\beta^2}{g(\theta)}
\quad\text{under (6.2)},
\]

or h_r(theta) greater than the sharper right side of (7.3) under its hypotheses, or h_full(theta) > 2sigma_1(theta)b_beta. A bottom-eigenvector contraction in Proposition L1.3 is an exact alternative. These are conditional witness criteria; audit_four proves no assertion that some accessible point satisfies them for every configuration.

For A/B relations, audit_five must establish h not identically zero on Omega. For C relations, it must establish an actual positive witness without invoking an unavailable flip. At near-ties it must use retained splitting; outside useful perturbative regimes it must use the exact representation or another proved argument. Uniformity over phases follows only when the phase-dependent gap conditions hold throughout the phase set in question.

The established finite leading asymptotic remains

\[
D^Z(a)=-e^{2\Theta a}h(\theta(a))+O(a+e^{2\Theta'a}),\quad\Theta'<\Theta,
\]

with its fixed-configuration hypotheses, thresholds, and constants. Its actual zero-side-to-Weil interface includes the archimedean term, every effective prime power, and both pole terms through the admitted explicit formula and half-line representation. No term of the Weil operator has been discarded here. audit_four studies the auxiliary top Hankel form only; it does not recompute a truncated Weil operator or infer a bottom comparison from two trial-function upper bounds.

Recurrence and finite-case assembly belong to audit_five. The prior Library recurrence note is an author-proved local supplement, not an admitted theorem. Full HPL, the infinite case, overall finite-window closure of UNVER-OFFLINE-FIRST-ORDER, and the final NX-only implication remain outside the conclusions of this manuscript.

## 10. Numerical comparisons — NUM only

Run:

```bash
OPENBLAS_NUM_THREADS=1 python -B route-a/rh-nx/rounds/audit_four-hpl-check.py --out route-a/rh-nx/evidence/audit_four
OPENBLAS_NUM_THREADS=1 python -B route-a/rh-nx/rounds/audit_four-hpl-highprecision.py --out route-a/rh-nx/evidence/audit_four
```

The main script preserves the audit_two seed 41, including the initial random draws, and all eight configurations from the historical script (seven appear in the detour's printed table). It compares: (i) the exact whitened symmetric model L; (ii) a real cosine/sine Galerkin assembly whose integrals are evaluated numerically by Fourier-weighted quadrature, without the closed-form A/B matrices. It also reconstructs the historical w/z pencil and h1 formula, explicitly replacing sqrtm by an eigh-based positive Hermitian square root. This is an adaptation, not a claim to have executed unchanged historical code. The historical files were not edited.

Each configuration has 300 phase samples. Quadrature uses dimensionless cutoffs 40 and 60, i.e. physical cutoffs 20/delta and 30/delta, with two tolerances. QUADPACK error estimates and refinement differences are diagnostics, not certificates. One class of roundoff warnings occurred and is retained in the machine-readable output. Phases are ambient-torus diagnostics; they are not claimed as orbital witnesses.

| Configuration | beta | Simple theorem valid / 300 | Selected top-cluster sizes | Maximum absolute simple-formula error |
|---|---:|---:|---|---:|
| K2 sep, delta=.5 | 4.147605e-2 | 300 | r=1 | 4.945610e-5 |
| K2 sep, delta=.1 | 8.300560e-3 | 300 | r=1 | 1.973616e-6 |
| K2 close | 1.997005e-3 | 300 | r=1 | 2.000401e-8 |
| K2 band | 1.990087e-4 | 300 | r=1 | 2.724525e-11 |
| K3 mixed | 9.979372e-3 | 300 | r=1 | 1.640327e-5 |
| K3 tied | 3.893029e-3 | 0 | r=3 | 8.380790e-3 |
| K4 random with tie | 2.624511e-4 | 0 | r=2 | 1.464625e-3 |
| K2 large gamma | 7.047210e-5 | 300 | r=1 | 2.733393e-13 |

There were no sampled violations of the applicable simple, selected-cluster, or gap-free bounds. The two tied rows demonstrate why the simple theorem's gap condition cannot be omitted. Their largest observed selected-cluster error/bound ratios were approximately 0.05545 and 0.06032, respectively. These are numerical checks of already proved estimates, not proofs by sampling.

The maximum difference between the whitened and quadrature values of h was approximately 1.10e-11. At selected near-zero, small-gap, and largest-discrepancy samples, 80-digit real-Gram calculations found maximum whitened h error 1.10e-11, quadrature h error 2.05e-13, and h1 error 5.99e-11. Near-tied eigenvectors amplify floating-point error in h1. Absolute errors and the minimum |h| are retained; relative errors alone are not used to assert accuracy at zero.

The K=1 check covers multiplicities 1, 3, 7, including a nonperturbative beta approximately .85749. Twenty-four abstract remainder checks cover beta values up to .95. The exact abstract near-cluster example in section 7 was also checked, but its proof does not depend on computation.

Actual environment: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0. This differs from the historical environment. The seven printed-table rows reproduce the historical relative-error pattern; the eighth, very small-error row differs at floating-point-sensitive digits. No bitwise reproduction claim is made.

Detailed outputs and raw samples are retained in the Library recovery package; the research branch carries the manuscripts, executable scripts, compact output and dependency/source records. The scripts regenerate the full JSON outputs from the recorded seed. See `route-a/rh-nx/rounds/audit_four-numerical-report.md` for output inventory and limitations.

## 11. Author-audit disposition and round boundary

The separate author audit checks conjugations and factors, beta < 1, J's domain, multiplicities, actual-orbit accessibility, the explicit remainder constant, the complementary-gap argument, internal splitting, dimension factors, lossless grouping, and the complete-operator interface. It also records numerical warnings and the absence of independent review.

All audit_four A–D interfaces have been drafted and checked within their explicit hypotheses. audit_four is therefore **draft-complete, independent-review-pending**, not formally admitted. No universal perturbative sign or conditioning statement has been inferred. The next research scope is the complete audit_five witness/recurrence/finite-case work, carrying these pending-review dependencies and addressing regimes where the new sufficient inequalities are inconclusive.
