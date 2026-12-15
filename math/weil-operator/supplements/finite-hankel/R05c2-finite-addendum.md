> 2026-10-25 按数学成果整理的派生正文。保留依据：保留有限Hankel轨道、有限见证的完整独立结果和实际前提；仍为proved_pending_review，不恢复NX接续计划。 原始来源及原指纹见 [sources.json](../../sources.json)；迁移不是新的独立数学复核。编号和原状态仅描述固定来源。

# audit_five continuation 02 — enlarged finite off-line exclusion

**Status: `proved_pending_review`.** This is an analytic finite-case addendum, not unrestricted finite theorem A. Existing computer-assisted subclasses retain that method dependency separately. No formal theorem status changes or independent review occur here.

## 1. Inputs, domains and source versions

Use the formal audit_thirty source `route-a/legacy/attempts/limit/offline-leading-order.md` at opening research `c04afe4145f4c5c42f01e4e7ad44445908b37d4d`, Git blob `e82dec0d78b00e045c22ee864747fa457010dd95`. The consumed inputs are III.0.1–III.0.2, C1, ASY.2, ASY-prime, and I.2 contact, with the complete half-line variational identification. They are existing corpus inputs; this round does not revalidate the whole archive or historical proof suite.

Retain (Z1) |Im z|<=1/2, (Z2) multiplicity invariance under z->-z and conjugation, (Z3) the real portion's unit-window counting bound with constant A, and (Z4) a nonempty finite off-line portion. For real w in BV[0,a],

\[
\widehat w(z)=\int_0^a w(x)e^{izx}\,dx,
\quad\mathsf Q_Z^\pm(w)=\sum_zm_z\Re[\widehat w(-z)\widehat w(z)\pm\widehat w(z)^2],
\]
\[
\epsilon_Z^\pm(a)=\inf_{w\ne0}\mathsf Q_Z^\pm(w)/\|w\|^2,
\qquad D^Z=\epsilon_Z^- -\epsilon_Z^+.
\]

The representative/multiplicity convention is the source's: do not count a repeated representative and multiply again. Let Theta>0 be the maximal off-line displacement and Theta'<Theta the next distinct one, or zero if absent. The maximal quartet layer uses delta=Theta, positive distinct frequencies gamma_q and positive integer multiplicities. It may also have a real pair giving a nonnegative rank-one term.

## 2. Covered class with both C1 records distinguished

Let Good-C2-analytic be the union of these analytically proved sufficient classes:

1. Original audit_five Good and the published RC1 `route-a/rh-nx/rounds/R05c1-finite-addendum.md` Good_analytic (not its computer-assisted extension).
2. The recovered LC1 `audit_five-theorem-A-addendum-01.md` Good-C1, preserved under `route-a/rh-nx/archive/r05c1-recovery-local/`. This is a distinct source, not a replacement of RC1.
3. Theorem W1 of `route-a/rh-nx/rounds/R05c2-delayed-carrier-witnesses.md`, including its complete offset/phase/threshold conditions applied to the actual maximal layer.
4. Theorem W2 of that manuscript, with the actual layer equal to delta(tau^2,tau^2+tau), tau>=2048; both positive weights arbitrary.
5. Corollary T1, or a one-step LC1 C4.3 transfer whose reference has an explicitly proved real witness and positive margin from items 1–4 and whose explicit fixed-phase error is smaller than that margin.

There is no circular closure in item 5: the reference belongs to an earlier item and its margin is supplied by a named proof, not by numerics. W1's threshold may be evaluated by any verified upper/lower bounds in the safe directions. A syntactic representation of gamma in its family form is not verification of the threshold.

The published RC1 computer-assisted boxes remain covered as before. Call the additional certificate-dependent classes Good-C2-CA; the total covered union is Good-C2. A later transfer consuming a computer-assisted reference must retain that method dependency; it is not relabelled analytic. No new computer-assisted base witness is needed for the R05C2 theorems.

## 3. Proposition FA-C2.1 — abstract negative parity gap

Under (Z1)–(Z4), suppose the maximal quartet layer is nonempty and in one of the above covered classes, or the maximal layer contains only a real pair. Then there exist a_n->+infinity and c>0 such that

\[
D^Z(a_n)\le-c e^{2\Theta a_n}<0
\]

for all sufficiently large n. The proof method inherits the selected witness's analytic or computer-assisted dependency.

**Proof.** The selected theorem gives an actual positive quartet value. For grouped transfers it is a value of the original, unchanged frequency vector at the same real parameter, not the reference's large-time orbit. Apply the already proved audit_five L8.1 recurrence to this fixed actual configuration; it gives h(2gamma a_n)>=h_0>0 on an unbounded sequence.

An added real pair is nonnegative rank one. By full-space variational monotonicity, neither spectral extreme decreases, so the same h_0 remains valid. A real-only maximal layer has h=m/(2Theta)>0 by source C1(iv), and any unbounded sequence suffices.

The admitted ASY-prime supplies a_** and C' such that, for a>=a_**,

\[
|D^Z(a)+e^{2\Theta a}h(\theta(a))|
 \le2C'(a+e^{2\Theta'a}).
\]

The threshold depends on the fixed finite off-line configuration; C' also depends on A. Divide by e^(2Theta a). Since Theta>0 and Theta'<Theta, the upper bound tends to zero. On sufficiently late returns it is at most h_0/2; take c=h_0/2. QED.

This is a two-sided statement about actual variational bottoms. It is not obtained by comparing two independent upper bounds. No positive small-scale anchor is asserted for an arbitrary artificial Z and no abstract contact follows without one. There is no growing-configuration or infinite-family uniformity claim.

## 4. Theorem FA-C2.2 — contact for the complete Weil family

Suppose zeta's off-critical-line zeros are nonempty and finite, and the maximal quartet layer belongs to the covered union, or the maximal layer has only a real pair. Then there is lambda_*>1 such that

\[
\epsilon_+(\lambda_*)=\epsilon_-(\lambda_*).
\]

Consequently NX fails in each such case.

**Proof.** The actual zeta multiset satisfies the source's (Z1)–(Z3); its (Z4) is the stated case assumption. The complete explicit-formula/half-line identification equates the zero-side infima with the even/odd sector bottoms at lambda=e^a. The archimedean contribution, all effective prime powers and both pole terms are included in this equality. No truncation of the complete Weil operator is being substituted for it.

FA-C2.1 gives a large positive a with D(a)<0. The existing `A-NO-CROSSING` theorem, using sector continuity and the positive plastic-number anchor, gives a_* between (log varrho)/2 and a with D(a_*)=0. Put lambda_*=e^(a_*). Both parities occur in the full ground eigenspace, whose dimension is at least two. Neither exact dimension two nor a separate simplicity hypothesis is required. QED.

## 5. Corollary FA-C2.3 and remaining scope

With pending-review dependencies preserved, NX implies RH, or infinitely many off-line zeros, or a nonempty finite off-line set with at least two maximal-layer quartets, an odd-sum integer relation, and maximal data outside the enlarged covered union.

The last alternative is not removed. In particular the actual zeta maximal layer is not known here to satisfy tau>=T(c,m), the two-frequency geometry, or a reference-transfer margin. Failure of these sufficient conditions does not imply failure of HPL. Formal `A-NX-IMPLIES-RH`, NX and the remaining finite-window accuracy requirement retain their previous statuses. audit_six and WP-INF have not been started.

New dependencies: N1/N2 -> W1; W1 -> W2a; recovered LC1 C3.2 -> W2b; W2a/W2b -> W2; W1 or W2a plus recovered LC1 C4.1 -> T1. These feed the already established audit_five recurrence, admitted ASY-prime, and admitted complete-Weil/contact chain. No floating-point check is a premise of the new analytic branch. Independent review and formal admission remain separate.
