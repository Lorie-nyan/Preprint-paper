# R05C3 author audit and dispositions

**Role: author self-check only.** All new results and pending-review dependencies remain `proved_pending_review`. Exact symbolic checks, floating-point agreement, fingerprint checks, and this audit are not independent mathematical review. No collaborator, formal admission, or theorem-status promotion is claimed.

## Source and preservation checks

Opening research was `c91e599014e063df5850bc2f957c7f263db586e6`; opening main was `d4f2bd3b965df64ea12ed56bf273449147c93bc0`. Both match the preceding handoff. Their common base is the published RC1 commit; the research branch has its one C2 commit while main has 24 intervening commits. No main changes were merged or overwritten. The C2 input ZIP passed its CRC and all 27 manifest checks in this turn. The current standing rules and active WP-HPL/WP-FIN plan govern this work, not the historical unconditional-NX E1.2 attachment.

LC1 is the archived recovered source; RC1 is the different published C1 addendum. They are not merged or renumbered. Their original files and all audit_four/audit_five/C2 manuscripts remain unchanged. Current STATUS and NEXT are preserved byte-for-byte under `archive/r05c3-opening/` before updates. The source map records which text was freshly fetched, recovered, or reused from fully visible prior source content.

## Mathematical checks

| Topic | Check and disposition |
|---|---|
| Object | Exact real-L2 Hankel family, all positive multiplicities, and phases 2gamma a retained. Every new witness in E2/B1/L1/L2/G1 is at actual a=0, not an inaccessible phase. |
| Complete-Weil distinction | Auxiliary a=0 is not a contact at lambda=1. Existing recurrence first supplies large positive a, then the admitted asymptotic/contact interfaces are applied. |
| Gram signs | The cosine/sine cross entry is [J(sum)-J(p-q)]/2. The nonsymmetric MG has the same spectrum as G^(1/2)MG^(1/2); it is real-rooted and has the required inertia. |
| Norm and scaling | Unit-weight summand norm is <=1/delta from Cauchy-Schwarz. Equal K2 unit normalized norm <=2. Damping scales h by 1/delta and a common multiplicity by m. |
| S1 root anchor | If all roots are below sigma then p(sigma)>0 and p'(sigma)>0. The disjunction is therefore sufficient for A>=sigma, including multiple roots. No converse is assumed. |
| S1 invariant | e3+AB*t=(AB-CD)(A-B), with AB>=CD by ordering. Positivity forces a nonzero denominator. The proof uses a lower bound for AB only in the case where B is sufficiently large; it does not insert an unknown approximate product. |
| S1 margin | The two cases yield eta=min(sigma/2,chi/(2sigma*t)) or chi/(2M0^2). The non-strict margin stated is weaker than the strict inequalities where needed and remains positive. |
| E1 coefficients | t, Tr H^2, e2, e3 and e4 are evaluated from the exact real Gram and checked by symbolic traces/determinants. The displayed denominator W equals [(x-y)^2+4][(x+y)^2+4]. |
| Polynomial positivity | S is positive by a squared factor and explicitly positive remainder, not by falsely asserting positive expanded coefficients. R has positive terms. Q and W are strictly positive. |
| E2 anchor and lower bound | Either p(1/2)<0 or its nonnegative value forces p'(1/2)<0 by the R identity. Set sigma=1/2, t<=2, M0=2 in S1; ell=min(1/4,S/(16QW^2)) follows with the correct factors. |
| Equal-weight scope | Positive real common m is permitted. Distinct positive frequencies, any delta>0, no relation/spacings/carrier hypothesis. The theorem is at zero phase and exactly K2; it is not extended to every initial-phase coset or K>=3. |
| B1 imbalance | The sum of absolute coefficient differences from mu is Delta, so the operator loss is Delta/delta and the extreme-sum loss 2Delta/delta. The ratio condition is Delta/(m1+m2)<ell/4. |
| L1 spectral directions | The exact negative sine part has trace giving a lower bound for lambda_min; the normalized exponential trial gives a lower bound for lambda_max. Their sum is a valid lower bound, not two upper bounds. |
| L2 regions | f decreases on [0,1], f(1)=23/100; its first term has global minimum -1/8 and the second is >=-1/2. The weighted-tail coefficient -5/8 is conservative. No actual zeta applicability is inferred from a low-frequency example. |
| G1 grouping | Weighted first derivatives cancel; Hilbert-Schmidt integration uses r dr and the fourth moment 15/(8delta^6). Comparing two extremes gives sqrt(15/2)V2/delta^3. Both ranks live on the same full Hilbert space. |
| Reference multiplicities | Equal group totals give an E2 reference; unequal totals need B1 or another named proved margin. Actual frequencies are not collapsed. Comparison is at one real parameter and recurrence uses the actual vector. |
| O1 exact sign | The displayed quartic agrees with the real Gram determinant. Every coefficient of p(297/200+w) is positive, excluding all roots there and to the right. A negative endpoint value produces a root below -1487/1000. This gives h<-1/500 without numerical roots. |
| O1 scope | The frequencies/weights are actual positive integers with an odd-sum relation. Only zero-phase positivity and additive assembly are refuted. A positive diagnostic at another phase is NUM, not a theorem consumed here. |
| Non-superadditivity | Both pieces H(1,1) and 2H(1,0) have positive h at zero, while their sum H(3,1) is negative by O1. Positive coefficients do not make h additive, monotone, or superadditive. |
| Finite assembly | Fixed-finite (Z1)-(Z4), source Fourier/BV conventions, thresholds and counting dependence retained. Extra real pairs use positive rank-one monotonicity. Artificial Z is not given an unproved anchor. |
| Actual zeta conclusion | The complete half-line equality retains archimedean terms, every effective prime power and both poles. The contact theorem yields dimension >=2 with both parities, not an exact dimension or a separate simplicity obligation. |
| Residual alternative | A residual K2 top layer must have unequal multiplicities; no claim is made that actual zeta has equal multiplicities or that higher-rank equal weights are excluded. General class C remains unresolved. |

## Drafting corrections and unsuccessful paths

The exploratory opposite-pair resultant initially had an incorrect plus sign in its middle term. The correct expression is e3^2-t*e2*e3+t^2*e4. This scratch sign error was not a historical result and is not a delivered premise. More importantly, even the corrected resultant alone cannot distinguish an inner opposite pair from the extreme pair. The final S1 proof instead establishes an actual largest-root anchor and a strict invariant margin.

The prior equal-weight zero-phase candidate is now proved only for exactly two quartets. It is not extrapolated to unequal weights: O1 disproves that extrapolation at zero. A proposed decomposition into positive-gap pieces also fails by the same exact example. These obstructions are documented rather than hidden in an error term. The old all-odd-trace-means route and RC1 masked-contact obstruction are not reopened.

No mathematical defect was found in the prior interfaces actually consumed. This is a focused author assessment, not a fresh independent review of all prior manuscripts. E2 is a new proof of a previously unproved candidate, not a correction of a prior theorem. The conservative positive margin is much smaller than many observed gaps; it is not advertised as sharp.

## Computational checks actually performed

The finalized NUM script was run at 100 digits for thirteen zero-phase configurations and one additional nonzero actual-phase diagnostic. Seven zero-phase cases had a separate numerical quadrature assembly. Two cases were repeated at 150 digits. No applicable sampled bound failure or quadrature warning occurred. Explicit omissions of quadrature are retained. The exact symbolic script passed 23 assertions, including coefficient identities, all O1 rational signs and displayed illustrative constants.

NUM outputs are not proof certificates. The analytic manuscript displays the finite identities and rational polynomial signs used as proof; the symbolic checker redundantly verifies those identities. The earlier RC1 proof-bearing rational interval certificates remain a separate method dependency and are not relabelled here.

## Open mathematics and verification limits

The general unequal-weight two-quartet orbital witness, arbitrary higher-rank class C outside the sufficient criteria, strict negative dominance, and exceptional closure-only contacts remain unresolved. S1 is an exact test at a given phase, not an existence theorem for every orbit. Grouping requires a proved margin greater than its variance loss. audit_five therefore remains partial and the next prompt stays in audit_five.

Formal audit_thirty archive/member hashes, the complete formal index and the historical validation suite were not recomputed. Research ZIP and payload integrity are separate checks. No main write, merge, reset, force-push, PR, formal session, revision allocation, or WP-INF work is authorized or performed. Final Library and GitHub outcomes are reported in DELIVERY.md after the actual operations and read-back checks.
