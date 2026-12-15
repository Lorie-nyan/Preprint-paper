# R05C2 author audit and dispositions

**Role:** author self-check only. All new proofs remain `proved_pending_review`; neither hashing, a second matrix assembly, nor a high-precision repeat is independent mathematical review.

## Source reconciliation

The current branch at c04afe4145f4c5c42f01e4e7ad44445908b37d4d already contains a C1 addendum that is different from the accompanying recovery package. Both were read, and neither was substituted for the other. The new manuscript calls them RC1 (published) and LC1 (recovered). Current navigation is archived before replacement. The recovered original manuscript and finite addendum are imported unchanged into a distinct archive namespace; its audit, source/proof records and the entire original ZIP are retained in the recovery package and persistent Library. Its old failed-publication receipt is not silently rewritten.

The old E1.2 preparation prompt is a historical source for the earlier prompt revision, not authority to stop this explicitly requested proof round or switch to unconditional NX. Current standing rules and the user request govern this continuation; the sole mathematical plan is unchanged.

## Mathematical audit

| Item | Check and disposition |
|---|---|
| Object and scale | Exact real half-line Hankel form and full multiplicities retained. The unitary x=delta t change gives h=delta^(-1) times the normalized h, with a normalized to delta a. |
| Actual phase | alpha=pi/4+pi n and a=alpha/(delta tau^2) produce every phase through the actual frequency vector. No common ambient phase is presumed accessible. |
| Offset quantifiers | Fixed distinct nonnegative offsets and positive weights precede T(c,m). Given zeta data cannot be modified to satisfy the threshold. |
| Rotated basis | Ordering all cosines before all sines gives audit_one=[[0,Z],[-Z,0]], Z skew; all factors 2 and 4 in the Gram/form normalization are checked. |
| Gram integrals | Difference-frequency C/T expansions retain the exact zero-difference diagonal. Sum-frequency expansions use sin(2alpha)=1, cos(2alpha)=0. Explicit bounds apply for epsilon<=1; no unstated small alpha*c*epsilon hypothesis is needed. |
| Cubic row bound | Each cosine and sine block remainder contributes its product-to-sum factor two. D_c,D_s at zero are bookkeeping values for the exact zero-difference term, not singular limits. |
| Square root | Scalar third derivative with the spectral theorem controls the error on ||R||<=1/2. All replacement errors in R and R^2 and both cubic product terms are included. |
| Orthogonal generator | B=(SZ-ZS)/2 and Y=B/(s_p+s_q) are symmetric. K0 is skew, [Q,K0]=-P, so the first-order off-block term cancels. Denominators are positive weight sums, never small internal weight gaps. |
| Second-order sign | F+[P,K0]/2 gives diag(C+V0,-C+V0), with the correct sign of ZSZ and the BY+YB correction. These terms are not thrown into a crude O(eta^2) loss. |
| Conjugation error | Orthogonal conjugation is norm-preserving. Integral Taylor remainders give exactly 4sk^3/3, 2pk^2 and 2kf; no uncontrolled commutator series or exponential amplification is used. |
| Positive blocks | epsilon^2 E2<=s_min/2 ensures the two reference positive matrices really are positive. The reference full extreme sum is then a difference of positive-block maxima. |
| Nonnegative vector | Off-diagonal nonnegativity of C-V0 permits absolute-value replacement in a top Rayleigh vector. Diagonal entries need not be nonnegative. V0 has all positive entries and diagonal >=s_min. |
| Delay | C_alpha,ij=C_base,ij+alpha(s_i+s_j) off diagonal. The conservative integer n rule and alpha-1/2>=n imply the required entrywise inequality. C_base uses alpha=0 only algebraically, not as an admissible Gram expansion. |
| Gap-free internal spectrum | Entire K-dimensional positive and negative blocks are retained. W1 does not divide by differences between positive eigenvalues or weights. |
| Uniform K2 bounds | a1=2,a2<8,a3<48 follow from alpha<4/5. C*/s<350, safely bounded by360, E2/s<12. Balanced ratios make tau=2048 sufficient for every epsilon restriction. |
| Heavy upper-frequency block | The recovered invariant allows relabelling. r_p can exceed 1/2 but is <=33/64; using 1/2 there would be an unjustified simplification. The new numerator lower bound is 57/200 and normalized ratio 3800/15123>1/5. |
| Full ratio coverage | The balanced closed interval and strictly unbalanced complement exhaust all positive weight pairs. Equal weights are handled analytically without the recovered unique-weight hypothesis. |
| Vanishing undelayed margin | The exact partial-tie example has C_J diagonal entries equal, off diagonal 1+pi/2-800/63<-1; both extreme compressed values coincide. This rejects a positive-leading-margin shortcut, not HPL. |
| Limit proof scope | Compression to the maximal unperturbed weight set is used only for the fixed-weight asymptotic O1. Its fixed gap is not imported into W1. |
| Group transfer | Actual/centroid operators act on the same full L2 space. A rank change is harmless with the stated norm error. Comparison is only at the chosen phase; recurrence is for the actual data. |
| Group resonance | The displayed four-frequency example has the exact integer relation in the manuscript, of odd coefficient sum 204799999. Choosing equal micro-splittings instead would accidentally put that example in a flip-accessible class; the final example uses unequal splitting sizes 1e-6 and 2e-6. |
| Complete-Weil interface | Existing recurrence, two-sided ASY-prime, full half-line identification and anchor/contact are reused with their exact domains, thresholds and counting dependencies. All archimedean, prime-power and pole contributions remain present. |
| Real pair and multiplicity | Positive rank-one comparison handles a real top pair. Only ground multiplicity at least two at contact is concluded; no new complete-Weil simplicity obligation is added. |
| Review/method status | New results are analytic pending review. RC1 computer-assisted boxes retain their method category when included in the previous union. No new formal THM or THM-CA record is created. |

## Attempted routes and corrections

A preliminary equal-weight K2 scan suggested positive h(0), but the symbolic attempt did not prove an arbitrary-pair theorem. That candidate is left unproved. The finalized K2 result is instead the explicit intermediate family W2. No numerical pattern is used to fill that gap.

The first candidate undelayed higher-rank positive margin was not assumed: the partially tied four-offset example gives zero in its exact second-order limit. Keeping the full quadratic terms and choosing a delayed carrier resolves that example at a sufficiently large carrier. RC1's broader masked-contact counterexample still blocks a proof based only on universal local transversality.

During manuscript construction a nonprinting DEL character in one auxiliary-epsilon command was removed before publication. This was a typesetting correction to the new draft, not a mathematical change to a historical file. The operator/Gram formulas were checked against the independent unrotated real and signed-Cauchy assemblies. No defect was found in the prior interfaces actually consumed; this is not a fresh independent audit of every prior theorem.

## Computational scope

The finalized portable check script was executed with 100-digit mpmath arithmetic for 12 block-model cases, two unbalanced assignments and one grouped case; the delayed partial tie also had a 150-digit repeat. Seven model cases meet the general theorem threshold. The lower-carrier and undelayed tests are explicitly outside that assertion. Three two-frequency cases use a further quadrature assembly. No warning occurred in those three quadrature checks. Rounded-output agreement is not claimed as accuracy beyond saved precision.

A few exact rational constants are checked using standard-library Fraction arithmetic, as redundant author arithmetic for inequalities already displayed in the proof. No analytic witness depends on an eigensolver or a sampled phase, and no computer-assisted sign certificate is newly claimed.

## Remaining task

The union is not exhaustive. General class C at insufficient carrier, general two-frequency geometries, and arbitrary higher-rank interacting bands remain unresolved. The input-dependent T(c,m) can be large. Rewriting a given gamma vector in carrier coordinates does not establish its inequality. Strict negative dominance and closure-only masked contacts in an uncovered configuration still require another argument. Therefore audit_five remains partial and the next prompt stays within its full remaining scope.

## Verification limits

Focused pinned repository reads and research-ZIP manifest checks were performed. The formal audit_thirty binary archive, all its member hashes, full formal index and historical validation suite were not revalidated. No main write, merge, reset, force-push, PR, formal session, revision allocation or WP-INF work was performed. The final delivery receipt separately records the actual Library and expected-head GitHub outcomes.
