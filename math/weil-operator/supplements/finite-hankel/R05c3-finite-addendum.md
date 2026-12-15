> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five continuation 03 — equal-weight two-quartet finite exclusion and enlarged classes

**Status: `proved_pending_review`.** New analytic witnesses and their finite consequences remain pending independent review. Existing computer-assisted subclasses retain their method dependency. The unrestricted finite theorem, infinite case, and general NX implies RH remain unresolved; formal statuses are unchanged.

Opening research: `c91e599014e063df5850bc2f957c7f263db586e6`. Opening main: `d4f2bd3b965df64ea12ed56bf273449147c93bc0`. Sole plan: `route-a/rh-nx/PLAN.md`. This addendum preserves the original audit_five/C1/C2 manuscripts and their executed prompts.

## 1. Source hypotheses and complete-operator interface

Use the formal audit_thirty text `route-a/legacy/attempts/limit/offline-leading-order.md`, blob `e82dec0d78b00e045c22ee864747fa457010dd95`, at the opening research SHA. The consumed statements are the exact half-line variational identification, maximal-layer C1, ASY.2/ASY-prime, and I.2's positive anchor/contact result. This is focused reuse, not fresh verification of all formal archive/member hashes or the historical suite.

Retain the original audit_five finite theorem's hypotheses: (Z1) the zero-parameter multiset lies in |Im z|<=1/2; (Z2) multiplicities are invariant under z->-z and conjugation; (Z3) the real portion has the stated unit-window counting bound, with constant A; (Z4) the off-line portion is nonempty and finite. For real w in BV[0,a], retain

\[
\widehat w(z)=\int_0^a w(x)e^{izx}\,dx,\quad
\mathsf Q_Z^\pm(w)=\sum_zm_z\Re[\widehat w(-z)\widehat w(z)\pm\widehat w(z)^2],
\]
\[
\epsilon_Z^\pm(a)=\inf_{0\ne w\in BV[0,a]}\mathsf Q_Z^\pm(w)/\|w\|^2,
\qquad D^Z(a)=\epsilon_Z^-(a)-\epsilon_Z^+(a).
\tag{1.1}
\]

The source's representative convention is retained; repeated representatives are not counted again in addition to their multiplicities. Let Theta>0 be the largest off-line displacement and Theta'<Theta the next distinct displacement, or zero when absent. The maximal quartet layer has delta=Theta, distinct positive gamma_q and positive integer multiplicities m_q. An additional real pair contributes a nonnegative rank-one term.

The admitted two-sided asymptotic states that there exist a_** and C' such that

\[
|D^Z(a)+e^{2\Theta a}h(2\gamma a)|
\le2C'(a+e^{2\Theta'a}),\qquad a\ge a_{**}.
\tag{1.2}
\]

The threshold depends on the fixed finite off-line configuration. C' also depends on A. No growing-family or infinite-set uniformity is inferred.

## 2. Enlarged covered union

Define **Good-C3-analytic** to include Good-C2-analytic from `route-a/rh-nx/rounds/R05c2-finite-addendum.md` and the following sufficient classes from `route-a/rh-nx/rounds/R05c3-exact-two-quartet-witnesses.md`:

1. **E2:** exactly two quartets with equal multiplicities. There is no restriction on their positive frequencies or on delta>0.
2. **S1/B1:** an actual phase satisfying the exact root-anchor criterion S1, or a two-quartet zero-phase configuration satisfying the explicit B1 imbalance inequality. A numerical sign is not sufficient to verify S1.
3. **L1/L2:** an arbitrary finite configuration for which the one-variable rational lower bound in L1 is strictly positive, including the stated low-carrier and weighted-tail subclasses.
4. **G1:** two equal-mass centroid groups with distinct positive centroids and the stated strictly positive reference-minus-variance margin. Unequal group masses may use B1's proved positive reference margin, with its own hypotheses and the same explicit variance error.
5. A one-step fixed-phase LC1 C4.3 transfer from a proved reference in the earlier union or items 1–4, with a named analytic witness and margin exceeding the complete comparison error.

Item 5 is noncircular: the reference comes from an earlier item, not from the item being proved. It does not permit replacing a reference theorem by a sampled eigenvalue. Quantitative verification by a proof-bearing interval computation, if used in a future application, must carry that computer-assisted dependency instead of entering the analytic class by relabelling.

The earlier RC1 exact rational boxes remain in **Good-C3-CA**, inheriting their proof-method status from the prior union. The total union is Good-C3. No new computer-assisted base witness is required by E2, B1, L1/L2, or G1. The explicit O1 rational example is a limitation of zero-phase extension, not an additional positive class.

## 3. Proposition FA-C3.1 — negative parity-gap sequence

Under (Z1)–(Z4), suppose the quartet maximal layer is nonempty and belongs to Good-C3, or the maximal layer consists only of a real pair. Then there exist a_n tending to positive infinity and c>0 such that

\[
D^Z(a_n)\le-c e^{2\Theta a_n}<0
\]

for every sufficiently large n. The proof-method status inherits the selected witness's analytic or computer-assisted dependency.

**Proof.** Each selected theorem supplies a positive value of the actual quartet extreme sum. The new E2/B1/L1/L2/G1 witnesses occur at a=0. That is a legitimate point of the auxiliary Hankel orbit: audit_five L8.1 applies to any real initial parameter, including zero. It gives a sequence tending to positive infinity with h(2gamma a_n)>=h_0>0. For a reference transfer the witness and recurrence are for the actual frequency vector, not the reference's orbit at unbounded parameters.

An added real top pair is nonnegative rank one; the full-space variational principle makes both spectral extremes nondecreasing under its addition. Hence the same h_0 remains a lower margin for the whole maximal layer. In the real-only case the source gives the positive constant h=m/(2Theta).

Divide (1.2) by exp(2Theta a). Since Theta>0 and Theta'<Theta,

\[
2C'[a e^{-2\Theta a}+e^{-2(\Theta-\Theta')a}]\longrightarrow0.
\]

On all sufficiently late returns, the source threshold holds and this expression is at most h_0/2. Take c=h_0/2. QED.

No anchor is asserted for an artificial Z, and no abstract contact follows without one. The two-sided asymptotic is about actual variational bottoms; it is not a subtraction of two unrelated trial-function upper bounds.

## 4. Theorem FA-C3.2 — complete-Weil contact, including every equal-weight two-quartet top layer

Suppose zeta's off-critical-line zero set is nonempty and finite. If its maximal quartet layer belongs to Good-C3, or the maximal layer has only a real pair, there is a real lambda_*>1 such that

\[
\epsilon_+(\lambda_*)=\epsilon_-(\lambda_*).
\]

In particular this conclusion holds whenever the maximal layer has exactly two positive-height quartet orbits with equal multiplicities, regardless of their distinct positive heights, displacement, or integer relations. Lower off-line layers may be arbitrary finite layers under the source hypotheses. An additional real top pair is permitted.

**Proof.** The actual zeta multiset satisfies the source's first three hypotheses, and finiteness/nonemptiness supplies (Z4). The complete explicit-formula/half-line equality identifies the zero-side infima with the even/odd sector bottoms at lambda=e^a. Its archimedean contribution, all effective prime powers and both pole terms remain present. FA-C3.1 gives a large positive a with D(a)<0. The existing I.2 contact theorem (`A-NO-CROSSING`, with sector continuity and the positive plastic-number anchor) gives a_* between (log varrho)/2 and a with D(a_*)=0. Set lambda_*=e^(a_*).

At contact both parities occur in the ground eigenspace and its dimension is at least two. Exact multiplicity two and a separate simplicity premise are unnecessary. The E2 witness at auxiliary a=0 is not misidentified with this later complete-Weil contact. QED.

## 5. Corollary FA-C3.3 — refined residual alternative under NX

With the pending-review dependencies retained, NX implies RH, or infinitely many off-line zeros, or a nonempty finite off-line configuration whose maximal quartet layer lies outside Good-C3 and has an odd-sum relation. Such a residual layer has at least two quartets; **if it has exactly two, their multiplicities must be unequal**. In particular a two-quartet maximal layer with both quartets of multiplicity one is excluded.

This is a restriction on any remaining finite alternative, not a statement that actual zeta maximal layers must have equal multiplicities. For two unequal quartets, O1 shows that a=0 need not be a positive witness; it does not refute positivity elsewhere on the orbit. For three or more quartets, equal multiplicities alone are not covered by E2. No simplicity theorem for zeta zeros, ordinate independence, genericity, or extra arithmetic restriction has been assumed.

The general class-C problem, unrestricted finite exclusion, infinite case, and the remaining finite-window accuracy requirement remain unresolved. Formal `A-NX-IMPLIES-RH: CONJ`, `A-STAR-SIMPLE-INF: OPEN`, and `UNVER-OFFLINE-FIRST-ORDER: OPEN` are not changed. No audit_six/WP-INF work is undertaken.

Dependencies: S1/E1 -> E2 -> B1/G1; direct L1 -> L2; LC1 C4.1 for fixed-phase variance transfer; original audit_five L8.1 (pending review); admitted ASY-prime; admitted complete half-line identification and contact. Floating-point tests are not premises of the new analytic branch. All new mathematical claims and their pending-review ancestors remain pending independent review.
