> 2026-10-25 按数学成果整理的派生正文。保留依据：仅保留恢复稿独有有限见证补证，非整体保留archive。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five finite theorem A — addendum 01

**Status:** `proved_pending_review`. This extends the covered maximal-layer classes in `audit_five-theorem-A.md`; it does not replace or edit that historical manuscript. Unrestricted finite exclusion and general NX implies RH remain unproved.

**Source head:** `60df8186125247beca67fcaa9197eaba6123ce14`. The complete-form interface is the same formal audit_thirty `route-a/legacy/attempts/limit/offline-leading-order.md`: III.0.1–III.0.2, C1, ASY.2, ASY-prime, and I.2. Those source statements, not just the historical planning schedule, govern the hypotheses.

## 1. Enlarged covered class

Retain (Z1)–(Z4), multiplicity conventions, Fourier transform, BV variational domain, and actual-zeta identification from sections 1–2 of the original audit_five theorem A. In particular Z_off is nonempty and finite, Theta>0 is its largest displacement, and Theta'<Theta is the next distinct displacement (zero if absent). The quartet maximal layer has delta=Theta, positive distinct gamma_q and positive integer m_q.

Call that quartet layer **Good-C1** when at least one of the following has a proved witness:

1. It is Good in original audit_five section 2: all relations have even coefficient sum, or audit_five L6.1's dominant criterion, or audit_five L7.1's linear narrow-band criterion.
2. It satisfies C2 (3.5) of `route-a/rh-nx/archive/r05c1-recovery-local/audit_five-hpl-continuation-01.md`. Corollary C2a is an explicit sufficient specialization.
3. It has two quartets and satisfies C3.2's invariant criterion (4.4), with eta<1 and Bcal>0. Corollary C3.3 is a proved intermediate-scale specialization, not an additional assumption.
4. It satisfies the quadratic centroid inequality (5.5) with a strictly positive right side.
5. Its weighted-centroid grouping has a reference from items 1–4, with an explicitly proved real witness a_0 and margin c>0, and the C4.3 error 2V_2 sqrt(K_Theta(a_0)) is strictly less than c.

The last item is a one-step, noncircular transfer. A numerical reference value does not qualify as c. A/B may supply an existential c after selecting its proved witness; no computational return-time bound is inferred. Further finite iterated transfers could be justified one at a time, but are not silently included as a self-referential definition.

This definition does not claim every zeta maximal layer is Good-C1. A statement about sufficiently small delta for fixed frequencies is applied only after verifying delta=Theta meets its stated threshold. The exact pairing determinant C1 is a tool, not on its own a Good-C1 sign condition.

## 2. Extended abstract conclusion

### Proposition FA-C1.1

For an abstract multiset satisfying (Z1)–(Z4), if its quartet maximal layer is nonempty and Good-C1, or its maximal layer consists only of a real pair, then there are a_n tending to positive infinity and c_0>0 such that

\[
 D^Z(a_n)\le-c_0 e^{2\Theta a_n}<0
\]

for all sufficiently large n.

**Proof.** Each Good-C1 item supplies an actual positive orbital witness. For item 5, C4.3 compares two full-space bounded Hankel operators at a single real a_0; it proves positivity for the *actual*, unchanged frequency vector. Apply original audit_five L8.1 to that actual vector. It gives h(2 gamma a_n)>=h_0>0 along an unbounded sequence, with fixed h_0 depending on this configuration.

If a real top-layer pair is also present, its operator m_beta F_beta² is nonnegative rank one. Both full-space spectral extremes are monotone under its addition; thus h for the complete maximal layer stays at least h_0. If there are no quartets, C1(iv) of the formal source gives h=m_beta/(2Theta)>0, and any unbounded sequence suffices.

The admitted ASY-prime gives a_** and C' such that

\[
 |D^Z(a)+e^{2\Theta a}h(\theta(a))|
 \le2C'(a+e^{2\Theta'a})\quad(a\ge a_{**}).
\]

Here a_** depends on the fixed finite off-line configuration and C' also on the on-line counting constant A. Since

\[
 2C'[a e^{-2\Theta a}+e^{-2(\Theta-\Theta')a}]\longrightarrow0,
\]

eventually the error is at most h_0 e^(2Theta a_n)/2. Take c_0=h_0/2. QED.

This uses the actual two-sided variational-bottom theorem. No abstract positive anchor is assumed for an artificial Z, and no contact is asserted for such Z without a separately justified anchor. There is no uniformity assertion for expanding truncations or infinite off-line families.

## 3. Extended complete-Weil exclusion

### Theorem FA-C1.2

Suppose zeta's off-critical-line zero set is nonempty and finite, and its quartet maximal-displacement layer is Good-C1 or its maximal layer has only a real pair. Then there exists lambda_*>1 with

\[
 \epsilon_+(\lambda_*)=\epsilon_-(\lambda_*).
\]

Consequently NX fails in every such case.

**Proof.** Use the source's complete half-line explicit-formula identification of the actual zero-side BV infima with the even/odd spectral bottoms. The archimedean term, all effective prime powers and both poles are included in this equality; none is discarded. FA-C1.1 gives an a_n>0 with D(a_n)<0. Source I.2, carried by `A-NO-CROSSING`, combines continuity with the positive plastic-number anchor and supplies a_* in (log(varrho)/2,a_n) with D(a_*)=0. Set lambda_*=exp(a_*). The ground space contains both parities and has dimension at least two. Exact dimension two and a separate simplicity premise are unnecessary. QED.

### Corollary FA-C1.3 — Updated residual alternative

Subject to the pending-review status of the new proofs, NX implies RH, or infinitely many off-line zeros, or a nonempty finite off-line set whose maximal quartet layer has an odd-sum relation and is not Good-C1. Such a residual layer contains at least two quartets. An additional real pair is not excluded in that residual alternative.

The complement of Good-C1 is merely the remaining region not covered by these sufficient criteria. It is not a class of counterexamples to HPL. The infinite case, general NX implies RH, and the separate finite-window accuracy requirement in UNVER-OFFLINE-FIRST-ORDER remain outside the conclusions.

## 4. Dependencies and review

The new sign inputs are C2/C2a, C3.1–C3.3, C4.1–C4.3, with the pending-review audit_four/audit_five inputs explicitly identified in the continuation manuscript. audit_five L8.1 is reused as `proved_pending_review`. The formal ASY-prime, complete half-line identification and contact statements are existing THM inputs, reused within their hypotheses. No numerical check is a premise. No theorem record is promoted or allocated, and no formal corpus file is changed.
