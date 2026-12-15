> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five — Restricted finite off-line exclusion

**Status:** `proved_pending_review`; no formal admission or independent review. This is a restricted version of PLAN's finite theorem A. The unrestricted finite theorem is not claimed. The new witness inputs are in `route-a/rh-nx/rounds/audit_five-hpl-proof.md`.

## 1. Sources, domains and unchanged conventions

The source is `route-a/legacy/attempts/limit/offline-leading-order.md` at research commit `17901c7d9be45f9d68f668b999c88318332a2fd8`: III.0.1–III.0.2, Lemma C1, ASY.2, ASY-prime, and the contact theorem in I.2. The source banner identifies `A-OFFLINE-LEADING-ORDER`, `A-HALFLINE-ZERO-SIDE`, and `A-NO-CROSSING` as THM. Those existing inputs are reused within their stated hypotheses. audit_four/audit_five dependencies remain pending review.

Let Z be the source's countable zero-parameter multiset, with multiplicities, satisfying:

- (Z1) |Im z|<=1/2.
- (Z2) multiplicity is invariant under z->-z and z->conjugate(z).
- (Z3) the real portion has the source's unit-window bound n(T)<=A log(|T|+3) for some finite constant A.
- (Z4) Z_off=Z minus R is nonempty and finite.

For real w in BV[0,a], use exactly

\[
\widehat w(z)=\int_0^a w(x)e^{izx}\,dx,
\quad
\mathsf Q_Z^\pm(w)=\sum_{z\in Z}m_z\operatorname{Re}
[\widehat w(-z)\widehat w(z)\pm\widehat w(z)^2],
\]
\[
\epsilon_Z^\pm(a)=\inf_{0\ne w\in BV[0,a]}
\frac{\mathsf Q_Z^\pm(w)}{\|w\|^2},\qquad
D^Z(a)=\epsilon_Z^-(a)-\epsilon_Z^+(a).
\tag{1.1}
\]

Sums are counted once with their multiplicities, not once per repeated representative and again with a multiplicity factor. The source provides convergence and the variational interface.

Let Theta be the largest off-line displacement, and Theta'<Theta the next distinct displacement, or zero if no lower layer exists. The maximal layer has positive-height quartets with ordinates gamma_q>0 and multiplicities m_q, and may also contain one real pair. Its quartet Hankel form is the audit_five form with delta=Theta. The possible real-pair term is m_beta F_beta^2>=0. These definitions are the source's, not a redefinition of the complete Weil form.

## 2. The covered condition

For the quartet portion of the maximal layer, define Good to mean at least one of:

**F:** every integer relation n dot gamma=0 has even coefficient sum (classes A/B).

**D:** the explicit dominant-block conditions (4.3) of `route-a/rh-nx/rounds/audit_five-hpl-proof.md` hold for some q_*, with delta=Theta. The row bound (4.6) may replace the exact eta.

**B:** there is g>0 such that

\[
\frac{\sum_qm_q|\gamma_q-g|}{\sum_qm_q}
<\frac{\Theta^2}{\sqrt6\sqrt{\Theta^2+g^2}}.
\tag{2.1}
\]

No assertion is made that all actual zeta configurations satisfy Good. The condition includes all one-quartet maximal layers. It also includes arbitrary numbers of quartets in classes A/B, and genuine class-C examples with unique or tied multiplicities. A maximal layer with no quartets is treated separately, without a complex structure.

## 3. Abstract spectral consequence

### Proposition FA.1

Under (Z1)–(Z4), if the quartet maximal layer is nonempty and Good, or if the maximal layer consists only of the real pair, then there are a_n->+infinity and c>0 for which

\[
D^Z(a_n)\le-c e^{2\Theta a_n}<0
\]

for all sufficiently large n.

**Proof.** If the quartet layer is Good, audit_five L5.4, L6.1, or L7.1 supplies a real orbital parameter with strictly positive quartet extreme sum. audit_five L8.1 supplies an unbounded sequence on which that sum is at least some h_0>0. If a real-pair term is also present, adding its nonnegative rank-one operator cannot decrease either spectral extreme: this is the full-Hilbert-space variational comparison, and it is exactly the source's ASY.2 argument. Thus the full maximal-layer h is also at least h_0 on the same sequence. No extension of J to an odd-dimensional space is made.

If the maximal layer has only the real pair, its full-space spectral minimum is zero and maximum is m_beta/(2Theta)>0, by source C1(iv). Its h is a positive constant; any sequence tending to infinity can be used.

The admitted ASY-prime gives constants a_**, C' such that

\[
|D^Z(a)+e^{2\Theta a}h(\theta(a))|
\le2C'(a+e^{2\Theta'a})\qquad(a\ge a_{**}).
\tag{3.1}
\]

Here a_** depends on the fixed finite off-line configuration; C' also depends on the counting constant A. Since Theta>0 and Theta'<Theta,

\[
2C'\bigl(a e^{-2\Theta a}+e^{-2(\Theta-\Theta')a}\bigr)\longrightarrow0.
\]

For large n this is at most h_0/2, and a_n>=a_**. Combining with (3.1) gives the result with c=h_0/2. QED.

The proposition uses a two-sided theorem about actual variational bottoms. It is not obtained from comparing two unrelated trial-function upper bounds. It makes no uniform claim over an expanding finite truncation or an infinite off-line family. No positive small-scale anchor has been assumed for an arbitrary artificial Z, so an abstract contact conclusion is not asserted here.

## 4. The complete zeta/Weil conclusion

### Theorem FA.2 — Restricted finite theorem A

Suppose the nontrivial off-critical-line zero set of zeta is nonempty and finite. If its quartet maximal-displacement layer is Good, or if that layer contains only a real pair, then there is a real lambda_*>1 such that

\[
\epsilon_+(\lambda_*)=\epsilon_-(\lambda_*).
\tag{4.1}
\]

The quantities are the even and odd sector bottoms of the complete semilocal Weil operator. Hence NX fails in every such case.

**Proof.** For the actual zeta multiset, the source verifies (Z1)–(Z3) using its admitted/classical inputs; (Z4) is the present case assumption. The complete half-line explicit-formula interface identifies epsilon_Z^+(a)=epsilon_+(e^a) and epsilon_Z^-(a)=epsilon_-(e^a). It is an equality of the full forms and their variational bottoms, not a deletion of the archimedean contribution, any effective prime powers, or either pole term.

Proposition FA.1 gives a real a_n>0 with epsilon_-(e^{a_n})<epsilon_+(e^{a_n}). The admitted `A-NO-CROSSING` contact theorem, using sector continuity and the positive plastic-number anchor, gives lambda_* in (sqrt(varrho),e^{a_n}) with equality (4.1). The full ground eigenspace then contains nonzero vectors of both parities and has dimension at least two. Exact dimension two or a separate sector-simplicity assumption is not needed. QED.

### Corollary FA.3 — A sharpened residual alternative under NX

Subject to the pending-review status of the new proofs, NX implies at least one of the following:

1. RH holds.
2. There are infinitely many off-line zeros.
3. The off-line zeros are nonempty and finite; their maximal layer has at least two positive-height quartets, has an odd-sum integer relation, and satisfies neither the dominant-block criterion nor the narrow-band criterion above.

A possible real pair in the third alternative is not excluded. The third alternative is an overestimate of the remaining cases: the failure of these sufficient tests does not assert failure of HPL. This corollary is weaker than the unrestricted finite exclusion, and much weaker than the full NX implies RH target.

## 5. Dependency and status boundary

The new chain is:

`audit_five L5.1-L5.3 + audit_four L2 -> L5.4`, or `audit_five L6.1`, or `audit_five L7.1`

`positive witness + audit_five L8.1 + admitted ASY-prime -> FA.1`

`FA.1 + admitted complete half-line identification + admitted contact -> FA.2`.

All new links remain `proved_pending_review`. L6.1 explicitly extends the algebraic proof of audit_four's square-root/block bounds; it does not remove audit_four's gap conditions from any claim that uses them. No numerical experiment is a premise of FA.1–FA.3. No formal theorem ID is created or promoted, and no formal revision is allocated.

Full class-C HPL remains the finite branch's missing mathematical input. The infinite off-line case, overall finite-window accuracy requirement, and formal admission remain outside this round's conclusions. The next research unit is an audit_five continuation.
