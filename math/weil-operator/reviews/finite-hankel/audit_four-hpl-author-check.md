# audit_four author audit and dispositions

**Reviewer role: author self-check only.** No independent mathematical reviewer or subagent was used. New propositions remain `proved_pending_review`. This record does not retroactively alter the scope or wording of historical reviews.

## Mathematical and computational checks

| Check | Topic | Check and disposition | Location |
|---|---|---|---|
| A1 | Coordinate bijection | V has real dimension 2K by a distinct-exponent Vandermonde argument; Phi is injective by orthogonality, hence onto. The map is the quartet restriction of corpus C1(iii). | L1.1 |
| A2 | Conjugations and factors | A is Hermitian; B and E are symmetric. Checked z=(Aw+B conjugate(w))/2, the two equivalent norm expressions, Q=conjugate(C) conjugation, and the factor 2 in numerator and norm. | L1.1-L1.2 |
| A3 | Metric and beta | Positive definiteness of the real Gram gives I+T>0; anticommutation supplies both spectral endpoints and beta<1. This does not prove a uniform margin below 1. | L1.1 |
| A4 | J domain and signs | J is defined on V only, not the full Weil domain or a quartet-plus-real-pair odd-dimensional space. Bottom/top contraction implications use the correct Rayleigh directions and no simplicity assumption. | L1.3 |
| A5 | Multiplicity and K1 | The existing trace formula retains m. At theta=arctan(gamma/delta), T=(beta/sigma)Q and the bottom contraction ratio is (1-beta)/(1+beta), giving an explicit consistency check. | section 3 |
| B1 | Actual orbit | The orbit is continuous time. The relation lattice uses n dot gamma=0, not an integer congruence for discrete time. The Fejer proof of the annihilator identity is supplied locally. | L2.2 |
| B2 | Symmetry and nonvanishing | Flip and diagonal mean are exact. Zero mean alone does not imply a positive value, and an inaccessible ambient phase cannot be used. Classes A/B still require nonvanishing; C has no guaranteed flip. | L2.1-L2.3 |
| C1 | Remainder estimate | Used exact inverse and square-root identities. Checked every term in WQW, beta<=1/2 simplification 57/64 beta^2, and the factor 2 for the two extremes. No infinite perturbation series is invoked. | L3.1-L3.2 |
| C2 | Simple gap | The hypothesis beta<=g/(4 sigma) ensures g-2 sigma beta>=g/2. The block Rayleigh estimate is proved, and produces the explicit conservative constant 6. K1 can use the exact trace formula outside this regime. | L3.3-L3.4 |
| C3 | Cluster gap | The cluster retains D_r and P_r=(Z_rD_r+D_rZ_r)/2. Only separation to the complementary spectrum is required. At r=K, sigma_(K+1)=0 is a conservative bound on the negative complement. | L3.5 |
| C4 | Near-degeneracy | The exact-degenerate scalar formula is valid. Flattening a nearly tied cluster can omit an O(beta) term; an abstract exact example is provided with its restricted scope. It does not refute the exponential HPL. | section 7 |
| C5 | Conditioning | The proved row estimate has an explicit K factor. A tighter factor-free theorem is neither claimed nor ruled out. Sufficient upper bounds can be useless even if exact beta is small. | L4.1 |
| C6 | Grouping | Block whitening is lossless. eta<1 is a stated condition; merging all blocks merely recovers exact beta. No frequency is collapsed and no effective multiplicity is substituted. Spectral and frequency grouping are distinct. | L4.2 |
| D1 | Numerical independence | Analytic complex whitening is compared to numerically integrated real Galerkin coefficients, and selected 80-digit analytic real-Gram calculations. Historical scripts remain unchanged; new reconstruction is labelled. | numerical report |
| D2 | Warnings and precision | Four roundoff warnings in the K4 quadrature are preserved. Near-zero absolute errors, refinement differences, and 80-digit discrepancies are reported. No interval certification is claimed. | numerical report |
| D3 | Complete operator interface | The auxiliary top Hankel form is connected only by the admitted fixed-finite-configuration asymptotic and complete half-line/explicit-formula interface. No nonscalar common term is cancelled after separate minimizations. | section 9 |
| E1 | Statuses and review | All new propositions are proved_pending_review. Author checking, second assembly, high precision, and hashing are not independent adversarial review. Formal statuses and archive remain unchanged. | all files |
| E2 | audit_five entry | No universal positive witness, uniform conditioning, finite HPL assembly, or infinite-case theorem is assumed. audit_five receives explicit sufficient criteria and must prove a witness or delimit a precise partial theorem. | NEXT-PROMPT.md |

## Changes relative to the detour

The exact A/B coordinate identities, S, and the conjugated Hermitian square root in C were verified, not silently replaced. The principal refinements are: an exact metric with beta<1; explicit constants and smallness hypotheses; retained internal splitting for near-degenerate clusters; dimension-explicit conditioning; and lossless block grouping. The detour is a preparatory note, not an admitted theorem, so qualifying a proposed estimate is not a retraction of a corpus result.

The near-degenerate scalar shortcut is rejected only when read as a quadratic-error approximation without a cluster-width hypothesis. Its exactly degenerate version is retained. Frequency merging as an approximation is not performed; the present replacement keeps the full finite-dimensional object.

## Actual verification scope

Read and pinned the branch/main references, current navigation, standing prompts, active PLAN, relevant detour/control sources, historical numerical scripts and output, and the corpus sections supplying Phi, K1, the asymptotic and finite-contact interface. The formal corpus banner and hypotheses were checked in the actual source. The complete index, archive/member digests, historical validation suite, and all earlier reviews were not rerun. Binary acquisition was unavailable in this execution environment; no metadata hash is presented as a freshly verified archive checksum.

The two numerical scripts were run; all applicable sampled bounds passed. The compact summary and raw output files were inspected. Twenty-four 80-digit spot checks were run. A full independent review remains necessary before any formal admission.

## Unresolved mathematics

audit_five must establish h nonzero on each flip-accessible orbit closure, and a positive value in the odd-relation case. The audit_four perturbative bounds are not uniform sign results: beta/g may be too large and a positive margin may fail to exceed the error. The exact representation and gap-free fallback remain available without asserting their sign. Recurrence, finite-case assembly, the infinite case, and the overall finite-window gap remain outside the new conclusions.

## Preservation and publication

No historical proof, review, numerical script, or formal record is edited. The opening STATUS and NEXT-PROMPT blobs are preserved in `route-a/rh-nx/archive/audit_four-opening/` when the GitHub tree is published, with identical Git object IDs. The new STATUS links the complete historical ledger and adds the audit_four record. This is navigation/history preservation, not a formal theorem-status change. The final delivery receipt separately records Library storage and verified GitHub publication.
