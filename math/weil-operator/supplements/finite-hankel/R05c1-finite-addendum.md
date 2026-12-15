> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five continuation 1 — expanded finite off-line exclusion

**Status:** `proved_pending_review`; independent review and formal admission are pending. The analytic and computer-assisted branches below are distinguished. This is an addendum to `route-a/rh-nx/rounds/audit_five-theorem-A.md`, which remains unchanged. It does not assert unrestricted finite exclusion or general NX implies RH.

## 1. Inputs and conventions

Use the exact zero-parameter multiset, Fourier convention, real BV form core, and variational bottoms from the original audit_five finite manuscript and the pinned formal source `route-a/legacy/attempts/limit/offline-leading-order.md` at `60df8186125247beca67fcaa9197eaba6123ce14`.

The hypotheses are (Z1) strip |Im z|<=1/2; (Z2) multiplicities invariant under z->-z and conjugation; (Z3) unit-window counting for the real portion with constant A; (Z4) a nonempty finite off-line portion. Let Theta>0 be its maximal displacement and Theta'<Theta the next distinct displacement, or zero when none exists. The quartet maximal-layer data are delta=Theta, positive frequencies gamma_q, and integer multiplicities m_q. A possible real top pair contributes a nonnegative rank-one term.

The admitted ASY-prime states, for a>=a_**,

\[
|D^Z(a)+e^{2\Theta a}h(\theta(a))|
 \le2C'(a+e^{2\Theta'a}),
\quad D^Z=\epsilon_Z^- -\epsilon_Z^+.
\tag{1.1}
\]

a_** depends on the fixed finite off-line configuration. C' also depends on its counting constant A. The existing complete half-line identification applies to the actual zeta/Weil family; the admitted contact theorem then converts a negative parity gap into equality of the sector bottoms. These inputs are reused, not reproved.

## 2. Enlarged covered classes

Define Good_analytic to be the union of the original audit_five Good class and the following new sufficient conditions in `route-a/rh-nx/rounds/R05c1-witness-extensions.md`:

- **Variance:** C2.1's weighted-variance inequality (3.2).
- **Whole cluster:** at an actual orbital a_0, C3.1's exact group dominance, smallness and positive-margin conditions, with all group signs established analytically. C1's intrinsic pairing/angle bounds may supply the coupling estimate.
- **Small damping:** C4.1's explicit threshold (5.1), using the actual delta and actual distinct frequencies.

The original Good class consists of all flip-accessible A/B configurations, audit_five L6.1's singleton-dominance class, and audit_five L7.1's first-moment narrow-band class. None of those inputs is silently assumed for a residual configuration. K=1 is already covered.

Define Good_CA additionally to include the two parameter boxes C5.2, with weights (2,1) or (1,1). This branch consumes the exact rational base certificates and is explicitly computer-assisted. It does not change their status into NUM or formally admitted THM-CA. Any future use of a computer-assisted sign inside the whole-cluster condition must likewise carry that method dependency rather than enter Good_analytic by relabelling.

A maximal layer containing only a real pair is still covered separately by source C1(iv). A real pair added to a covered quartet layer can only increase each full-space spectral extreme.

## 3. Proposition FC.1 — negative gap for the enlarged abstract classes

Under (Z1)–(Z4), suppose the nonempty quartet maximal layer belongs to Good_analytic or Good_CA, or the maximal layer consists only of a real pair. Then there are a_n->+infinity and c>0 such that

\[
D^Z(a_n)\le-c e^{2\Theta a_n}<0
\]

for all sufficiently large n. The result is analytic pending review on Good_analytic and computer-assisted pending review on Good_CA.

**Proof.** The invoked witness theorem or certificate supplies an actual positive quartet value. audit_five L8.1, already proved pending review, supplies unbounded returns with a fixed margin h_0>0. For an additional real pair, the positive rank-one comparison in source ASY.2 preserves that lower margin. For a real-only layer, h is the positive constant m/(2Theta).

Divide the error in (1.1) by exp(2Theta a). The resulting bound 2C'[a exp(-2Theta a)+exp(-2(Theta-Theta')a)] tends to zero. Thus on sufficiently late returns, all source thresholds hold and the normalized error is at most h_0/2. The conclusion follows with c=h_0/2. No uniform return time or expanding-configuration estimate is asserted. QED.

This uses a two-sided theorem about the actual variational bottoms, not a difference of trial-function upper bounds. For an artificial zero set, no small-scale anchor has been assumed, so FC.1 alone does not assert a contact.

## 4. Theorem FC.2 — complete-Weil contact for the enlarged classes

Suppose zeta's nontrivial off-critical-line zero set is nonempty and finite. If its maximal layer has a quartet portion in Good_analytic or Good_CA, or consists only of a real pair, then some real lambda_*>1 satisfies

\[
\epsilon_+(\lambda_*)=\epsilon_-(\lambda_*).
\]

Hence NX fails under these precisely stated case assumptions. The proof-method distinction from FC.1 is inherited.

**Proof.** The formal source verifies (Z1)–(Z3) for zeta and identifies epsilon_Z^+(a), epsilon_Z^-(a) with the even and odd bottoms at lambda=exp(a). This equality includes the archimedean contribution, every effective prime power, and both poles. The assumed finite nonempty off-line set gives (Z4). FC.1 supplies a large positive a with negative D. The admitted continuity/positive-anchor/contact theorem gives lambda_* between sqrt(varrho) and exp(a), with both parities present in the ground eigenspace and dimension at least two. Neither exact multiplicity two nor a separate sector-simplicity assumption is needed. QED.

## 5. Residual alternative and logical limits

Under NX, either RH holds, or there are infinitely many off-line zeros, or a nonempty finite off-line configuration remains whose maximal quartet layer has at least two positive frequencies, has an odd-sum relation, and lies outside the enlarged covered union. The third alternative is not eliminated. Failure of a sufficient test is not failure of HPL.

For actual zeta zeros, delta is the given maximal displacement; it cannot be replaced by a smaller value merely to satisfy C4.1. No unproved zero-spacing, ordinate-independence, genericity or positivity assertion is used to establish any criterion. The finite results do not extend to an infinite maximal layer or an unattained maximal displacement. The formal states remain `A-NX-IMPLIES-RH: CONJ`, `A-STAR-SIMPLE-INF: OPEN`, and `UNVER-OFFLINE-FIRST-ORDER: OPEN` in its already narrowed finite-window scope.

Dependencies: original audit_five FA definitions and source interfaces; the new C2/C3/C4 analytic witnesses, or C5 exact certificates with their analytic verifier; existing audit_five L8.1 recurrence; admitted ASY-prime; admitted complete half-line identification and contact. All new/pending inputs keep their status. No numerical mechanism check is a premise of the analytic branch. Independent review and any formal registration are separate, not performed here. The next work unit remains audit_five continuation.
