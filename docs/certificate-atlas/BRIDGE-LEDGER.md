## December 29 — Review 131: a floor 1/10 up to fine angle 1/40 (219 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 and YM4-BRIDGE-R89 stay **CONDITIONAL**. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-FORTIETH-R131 | On the block-local Coulomb slice, at every constrained stationary background with fine angles at most 1/40, `H_aug ⪰ (1/10) H_ref` | [written proof](NOTE-YM4-ANGLE-ONE-FORTIETH-R131-20261228.md), one integer matrix inequality with 1/50 to spare on every link, two programs; [read by a separate AI agent](../../reviews/131-SECOND-READING-OF-PR-350-20261229.md) | DRAFT_CHECKED; no human or external review |

**What the reading changed.** The first version charged a square across two faces with `δ`. The right value is `δ + 2δ²`, from Theorem W⁺ of Review 130. The mistake was in the note and in both programs, so the agreement of the programs had not shown it. The repaired certificate uses the same table and passes.

**What is still missing for YM4-27S.** The range from 1/40 to 1/30.

## December 29 — Review 132: a seventh proof candidate up to β = 93/100, and nodes for Reviews 128 to 130 (218 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 and YM4-BRIDGE-R89 stay **CONDITIONAL**. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOX-R132 | On every periodic slice (2n)³, n ≥ 2, at fixed spacing: λ₁ ≤ (835/1000)·λ₀ for 0 < β ≤ 23/25 and λ₁ ≤ (95/100)·λ₀ for 23/25 ≤ β ≤ 93/100 | `cover.py` with four C programs, integers only: 20 couplings, 105 cells, the rounds to all even sides; eight corruptions refused, 213 data lines removed in turn, six sums recomputed with exact integers; written proof in the [note](NOTE-YM4-BOX-R132-20261228.md). One chain of programs | DRAFT_CHECKED, **proof candidate**, read by a second AI, checked by the owner (29 December), who moved the checked range to 93/100; no external review |
| YM4-COULOMB-R128 | Locality of the reference form on the block-local Coulomb slice at fine angles up to 1/30 | [note](NOTE-YM4-COULOMB-LOCALITY-20261227.md), integer certificate replayed in CI; read by a second AI, no human review | DRAFT_CHECKED |
| YM4-FLOOR-R129 | A uniform floor for the full second variation at fine angles up to 1/100 | [note](NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md), integer certificate replayed in CI; read by a second AI, no human review | DRAFT_CHECKED |
| YM4-ANGLE-R130 | The uniform floor 2/5 at fine angles up to 1/90 | [note](NOTE-YM4-ANGLE-ONE-NINETIETH-R130-20261228.md), integer certificate replayed in CI; read by a second AI, no human review | DRAFT_CHECKED |

**Correction inside Review 132.** Its first version gave fixed allowances for the rounding of products, which is right only when the other factor is about one; in the blocks it reaches 4.1. The largest factors are now measured and used. No range, limit or ratio changed. The first receipt is kept and superseded.

**Second correction inside Review 132, the same day.** The tables with insertions are cut after the multiplication, which had no allowance (named by an outside AI, found independently by the second reader). And only 8 of the 24 faces of a slice were cut, although the axis called vertical changes from one class of states to the next, so the entries did not belong to one operator (found by the second reader). All 24 faces are cut now. The bounds rose by at most 2.1·10⁻⁶; no range, limit or ratio changed. The second receipt is kept and superseded.

**Largest range known to us.** On 29 December 2026 we know of no larger explicit range for this action; the next is 0.91, elsewhere, with the same box. Neither is refereed, and no record is claimed.

**What it does not do.** It is strong coupling at a fixed spacing. It does not shorten the window to weak coupling in any useful way, and it discharges no obligation.

## December 24 to 27 — Reviews 104 to 127, entered on 29 December (214 nodes)

These nodes were in the index and were missing in this ledger. **Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 and YM4-BRIDGE-R89 stay **CONDITIONAL**.

| Node | What it is |
|---|---|
| [YM4-WEAKER-R104](NOTE-YM4-WEAKER-R104-20261224.md) | CORRECTION AND WEAKENING: Corollary H2 of YM4-BOUND-R101 is withdrawn and the hypothesis of its theorems is weaker than it was stated to be |
| [YM4-CLUSTER-R105](NOTE-YM4-CLUSTER-R105-20261224.md) | REPLACEMENT OF AN ESTIMATE: the triangle inequality over the time slice is replaced by a sum over excitation levels |
| [YM4-LEVELS-R106](NOTE-YM4-LEVELS-R106-20261224.md) | PROOF OF A HYPOTHESIS: the per-excitation bound left open by YM4-CLUSTER-R105 is proved from locality in the level |
| [YM4-CHARS-R107](NOTE-YM4-CHARS-R107-20261224.md) | DISCHARGE OF STRUCTURAL HYPOTHESES: the grading of YM4-LEVELS-R106 is the character grading of SU(2), and its hypotheses hold |
| [YM4-BLOCK-R108](NOTE-YM4-BLOCK-R108-20261224.md) | COMPUTATION OF THE LAST INPUT: the one-plaquette departure left open by YM4-CHARS-R107, computed exactly |
| [YM4-FOUR-R109](NOTE-YM4-FOUR-R109-20261224.md) | THE FOUR-DIMENSIONAL COMPUTATION: the departure of YM4-BLOCK-R108 computed for the four-dimensional blocking |
| [YM4-CLOSE-R110](NOTE-YM4-CLOSE-R110-20261224.md) | CORRECTION AND COMPOSITION: the threshold of YM4-CLUSTER-R105 to YM4-FOUR-R109 corrected, the region proved absorbing, and the chain composed under one hypothesis |
| [YM4-SHARP-R111](NOTE-YM4-SHARP-R111-20261225.md) | CONVENTION REPAIR AND TWO NEGATIVE RESULTS: the blocking carried to side three, and two routes to a wider radius closed off |
| [YM4-CORRECT-R112](NOTE-YM4-CORRECT-R112-20261225.md) | CORRECTION: the coupling convention of Corollary B4 of YM4-SHARP-R111, and Lemma B1 repaired |
| [YM4-CONTROLS-R113](NOTE-YM4-CONTROLS-R113-20261225.md) | AUDIT RESULT: seven controls across four reviews fire on untampered input, and five are replaced |
| [YM4-REPAIRS-R114](NOTE-YM4-REPAIRS-R114-20261225.md) | FOUR REPAIRS: Theorem Z3 composed, Theorem L given its anchor, Lemma 3 repaired, and the laws scoped to the exponents actually used |
| [YM4-BLIND-R115](NOTE-YM4-BLIND-R115-20261226.md) | AUDIT RESULT: two certificates are blind to what they claim to witness, and a determinant is made load-bearing |
| [YM4-BUDGET-R116](NOTE-YM4-BUDGET-R116-20261226.md) | CORRECTION: Lemma V1 of YM4-LEVELS-R106 solved its two sides at different values, and the factor of about 340 becomes about 77 |
| [YM4-STALE-R117](NOTE-YM4-STALE-R117-20261226.md) | HOUSEKEEPING CORRECTION: four receipts say something their results do not support, and this is the last of the audit open items |
| [YM4-BAND-R118](NOTE-YM4-BAND-R118-20261226.md) | CORRECTION WITH A STRUCTURAL LIMIT: the band of YM4-CHARS-R107 is a factorial, the levels stop at six, and the volume comes back as its square root |
| [YM4-CHAIN-R119](NOTE-YM4-CHAIN-R119-20261226.md) | REPAIR THAT CLOSES A HOLE: YM4-LEVELS-R106 applied its Theorem V0 twice with the second hypothesis assumed, and the chaining is closed here by a bootstrap |
| [YM4-VOLUME-R120](NOTE-YM4-VOLUME-R120-20261226.md) | CORRECTION OF A HEADLINE: the requirement of YM4-CLUSTER-R105 still carries the volume, as its inverse square root, and the budget empties at 3780 plaquettes |
| [YM4-LEDGER-R121](NOTE-YM4-LEDGER-R121-20261226.md) | CORRECTION OF THIS AUTHOR OWN ARITHMETIC: YM4-BAND-R118 miscounted the audit serious items by one, in the review whose subject was a miscount |
| [YM4-TAIL-R122](NOTE-YM4-TAIL-R122-20261226.md) | CORRECTION PLUS A CLOSED OPEN ITEM: YM4-BAND-R118 over-corrected the allowance, and the level sum it worried about does not need the grading it lost |
| [YM4-ROUTES-R123](NOTE-YM4-ROUTES-R123-20261226.md) | COMPARISON OF THE TWO ROUTES: the per-excitation route stops at box-number scale five, and the coupling it needs grows as the three-halves power of the scale |
| [YM4-WINDOW-R124](NOTE-YM4-WINDOW-R124-20261226.md) | NEGATIVE RESULT ABOUT A ROUTES RANGE AND A WITHDRAWAL: the per-excitation coupling window narrows as the slice grows and never reaches the couplings where the project results live |
| [YM4-CORE-R125](NOTE-YM4-CORE-R125-20261226.md) | INDEPENDENT RE-DERIVATION OF AN ANALYTIC CORE PLUS A MARGIN MAP: the combinatorics of YM4-BOX-R82 and YM4-BOX-R85 rebuilt from scratch, and the published margins located cell by cell |
| [YM4-DISK-R126](NOTE-YM4-DISK-R126-20261227.md) | THE DISK FACTOR IS ONE OVER d TO THE AREA MINUS ONE, NOT ONE OVER d TO THE INTERNAL LINKS: the leading blocked coefficient of three reviews corrected, and two decade constants of Review 110 withdrawn |
| [YM4-WHOLE-R127](NOTE-YM4-WHOLE-R127-20261227.md) | The whole blocked weight at strong coupling, a limit on Review 112, and corrections to Review 126 |

## December 28 — Direction for the range from 1/90 to 1/30, and five scope answers (documentation only)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 and YM4-BRIDGE-R89 stay **CONDITIONAL**. No node was added or changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

- **Target, set by the operator:** `H_aug ⪰ (1/10) H_ref` at angles up to 1/30, with the divergence and mean conditions first. `ρ = 2/5` becomes a secondary goal. Details in the [obligations ledger](../PROOF_OBLIGATIONS.md#direction-of-28-december-2026-the-range-from-190-to-130).
- **Locality baseline:** for `ρ = 1/10`, the inverse bound 4000 at `t = 1266/1265` (Review 128, Result B), conditional on the open comparison. A better constant was proposed and is not registered.
- **Box arguments:** [five scope questions](../NOTE-BOX-AUDIT-ANSWERS-20261228.md) answered from the notes and programs already here. They stay proof candidates.
- **Outside claims:** one more range, β ≤ 0.51, added to the [list](../NOTE-OUTSIDE-RESULTS-AND-MEASUREMENTS-20261223.md). Claimed, not checked here.

## December 28 — Review 130: the uniform floor carried to angles up to 1/90 (node added on 29 December)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 and YM4-BRIDGE-R89 stay **CONDITIONAL**. No node was added or changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Result | Statement | Evidence | Standing |
|---|---|---|---|
| U90 | On the block-local Coulomb slice, at every constrained stationary background with fine angles at most 1/90, `H_aug ⪰ (2/5) H_ref + (1/9000) T*T` | [written proof](NOTE-YM4-ANGLE-ONE-NINETIETH-R130-20261228.md), one exact matrix inequality tested by two programs with no shared code | proposed by one AI, read by another; no human or external review |
| W⁺ | At any background with fine angles at most `δ`, `D²S(a,a) ≥ F²(a) − (6δ + 12δ²)\|a\|²` | the same note, 4000 exact integer instances | the same |

**What changed since Review 129.** Paths that retrace a link are shortened before the error bounds are applied. The mean, the pair form and the multiplier bound do not change.

**What is still missing for YM4-27S.** The range from 1/90 to 1/30. The next step named by the operator is a four-block window that keeps the signs of the two losses.

## December 27 — Review 129: a uniform floor for the augmented form at angles up to 1/100 (node added on 29 December)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 and YM4-BRIDGE-R89 stay **CONDITIONAL**. No node was added or changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Result | Statement | Evidence | Standing |
|---|---|---|---|
| W | At any background with fine angles at most `δ`, `D²S(a,a) ≥ (1 − δ²/2)F²(a) − (6δ + 18δ²)\|a\|²`, with `F²` the four-corner averaged curl energy | [written proof](NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md), 4000 exact integer instances | [read by a second AI](../../reviews/129-SECOND-READING-OF-PR-347-20261228.md); no human or external review |
| U | On the block-local Coulomb slice, at every constrained stationary background with fine angles at most 1/100, `H_aug ⪰ (2/5) H_ref` | the same note, one exact matrix inequality on two neighbouring blocks, rebuilt independently by the second reader | read by a second AI; no human or external review |

**What it settles.** Result B of Review 128 becomes unconditional for angles up to 1/100: the inverse of the augmented form decays exponentially, uniformly in the background and the volume, on even coarse sides of at least four. The previous uniform domain was 1/150000, in the tree slice.

**What is still missing for YM4-27S.** The range from 1/100 to 1/30. The argument discards all signs, and at leading order that alone nearly exhausts the room at 1/30.

## December 27 — Review 128: locality of the reference form on the Coulomb slice (node added on 29 December)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 and YM4-BRIDGE-R89 stay **CONDITIONAL**. No node was added or changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Result | Statement | Evidence | Standing |
|---|---|---|---|
| A | For every background with all fine plaquette angles at most 1/30, on an even coarse side of at least four, the four-corner averaged reference form in the block-local Coulomb slice is at least 1/106, and at least 1/400 with weights `t^dist` at `t = 201/200` | [written proof](NOTE-YM4-COULOMB-LOCALITY-20261227.md); two integer programs with no shared code | AI-written, AI-read; no human or external review |
| B | If `H_aug ⪰ ρ H_ref` at constrained stationary backgrounds, the weighted augmented form is at least `ρ/400` for `t = 1 + 1/N`, `N² ≥ 160000/ρ` | the same note | conditional on the open comparison |

**What it settles.** The reference half of the D3 locality argument can be carried from the tree slice to the Coulomb slice, where the leading-order slope is smaller (22/5 against 11). It also removes the second open input of D3N, the bound on the off-diagonal part of `H_aug − H_ref`.

**What is still missing for YM4-27S.** One inequality: `H_aug ⪰ ρ H_ref` on this slice, uniformly at fine angles up to 1/30, for some `ρ > 0`, including the signed multiplier term and the nonlinear remainder. The working target is `ρ = 2/5`.

**Where this sits.** The [coverage map](../PROOF_OBLIGATIONS.md#coverage-map-between-the-two-ends-27-december-2026) lists what is proved, claimed or only estimated between weak and strong coupling.

## December 24 — Review 103: the sharpening and one hypothesis discharged (190 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 stays **CONDITIONAL**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-SHARP-R103 | **Lemma K:** `S₂` is at most the lower root of `u S₂² − 2 S₂ + u ≥ 0`, not `u`. **Theorem L:** if the fine weight is reflection positive and the blocking kernel is a product over sites, the blocked weight is reflection positive | 224 certified instances for Lemma K, sharper than YM4-TIGHT-R102 in 217; 96 for Theorem L, none broken; the blocked weight computed by its exact transfer-matrix form, checked against brute force; 6 controls in the program, 9 in the test | DRAFT_CHECKED, **sharpening and positivity** |

**What is discharged.** Reviews 101 and 102 both assumed the coarse transfer operator is positive. Theorem L removes that assumption: the kernel being a product over sites lets the half-space sum factorise, and reflection positivity of the fine weight carries over. **One of the two hypotheses carried since Review 94 is gone.**

**What still stands.** The other one: that the blocked weight is a product over time slices, so that it has a transfer operator at all. That is a property of the blocking one chooses, and it holds for one smearing step per blocking step. Theorem L also assumes the fine weight is reflection positive — classical for the Wilson action about a plane of sites, and not reproved here.

**What the sharpening is worth.** Seventeen per cent, not a hundredfold: the admissible relative distance moves from 0.52 to 0.64 and the per-plaquette requirement from `2.2 × 10⁻³` to `2.6 × 10⁻³`. The factor of two in `S₂` becomes `√2` in `r` and less in `d`. Worth having; not the thing that is still missing.

**What is still missing.** The triangle inequality over the slice, which assumes 192 local terms add coherently. A cluster expansion pays far less. Everything else in this chain is now either proved or reduced to that one estimate.

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review.

## December 24 — Review 102: the error made multiplicative (189 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 stays **CONDITIONAL**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-TIGHT-R102 | Theorem J: if `(1−d) B ⪯ A ⪯ (1+d) B` and `r = (1+d)/(1−d)` then `exp(e_A) ≤ (1 + r²(exp(e_B) − 1))²` | 851 certified integer instances over two families, the smallest admissible distance found first; Lemma J0 checked as log-convexity of the trace sequence; **no eigenvalues computed**; 6 controls in the program, 8 in the test | DRAFT_CHECKED, **multiplicative bound** |

**What it buys.** Theorem H of YM4-BOUND-R101 is additive: `8d/(1−d)`. Theorem J is multiplicative, so the admissible relative distance **grows** as the model's box number falls. For the threshold `1/25` and a model box number of `0.002`, the admissible `d` moves from `0.0050` to `0.52`. Through the triangle inequality over a slice of 192 plaquettes that moves the per-plaquette requirement on the unexplained part of the blocked action from `2.6 × 10⁻⁵` to about `2.2 × 10⁻³` — inside the range the blocking measurements show for the fitted extra couplings at weak smearing. It is a requirement, not a result: nobody has bounded the unexplained part.

**What it is not.** **Theorem J does not supersede Theorem H.** Both are proved and both are checked on every instance here. On generic matrices, where the box number is of order `log 2`, Theorem H is the tighter three times in four; restricted to instances whose box number is genuinely small, Theorem J wins in 313 of 377. Which to use depends on the regime, and the atlas test requires the node's scope to say so.

**Unchanged.** The two hypotheses of YM4-LANDING-R94 — the time-local transfer representation and positivity of the transfer operator — and the one open quantity, the operator norm on a time slice of what the fit does not explain.

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review.

## December 24 — Review 101: the box-number error bounded (188 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 stays **CONDITIONAL**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOUND-R101 | Theorem H: if `(1−d) B ⪯ A ⪯ (1+d) B` in the order of quadratic forms then `r⁻⁴ exp(e_B) ≤ exp(e_A) ≤ r⁴ exp(e_B)` with `r = (1+d)/(1−d)`, so the box numbers differ by at most `8d/(1−d)` | 168 certified integer instances over sizes 2 to 6, the smallest admissible `d` found first on an exact rational grid; 672 trace bounds; 6 controls in the program, 8 in the test; the order of quadratic forms certified by the decomposition of YM4-LAWS-R98, **no eigenvalues computed** | DRAFT_CHECKED, **error bound** |

**What it settles.** YM4-MODEL-R100 ended with one question: how far the box number of a fitted model can be from the box number of the weight it was fitted to. The answer is `8d/(1−d)` in the relative operator distance, and **the bound carries no factor of the volume**. The reason is structural: for a time-local weight the box number is `(Tr A²)² / Tr A⁴`, in which the scale of `A` cancels. That cancellation *is* the cancellation of the bulk — exact, with no expansion and no estimate — which is why a fit error proportional to the volume could never have mattered and why the quantity that does matter is relative.

**What it does not settle.** Three things. The time-local transfer representation and the positivity of the transfer operator are both hypotheses of YM4-LANDING-R94 and are not established for the real blocking. And the live one: **a bound on the operator norm, on one time slice, of the part of the blocked action the fit does not explain.** By the crude triangle inequality over a slice of 192 plaquettes, the budget `397/10⁴` would need about `2.5 × 10⁻⁵` per plaquette. The note states this and does **not** claim it is attainable; a cluster expansion would pay far less than the triangle inequality, and that is the same tool the other route needs.

**Also recorded.** `(Tr A²)² ≥ Tr A⁴` for every symmetric `A`, so every box number is at least zero — the transfer-operator form of the purity step YM4-BOX-R82 proves by hand.

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review.

## December 24 — Review 100: a correction to Review 99 (187 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 stays **CONDITIONAL**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-MODEL-R100 | Theorem G: for every reference and every model, `E(γ) + 2 log ⟨exp Δ₂⟩₂ − log ⟨exp Δ₄⟩₄ = e_M`, the box number of the fitted model, **exactly**, and the left side does not depend on the reference | 432 exact integer model cases, unmoved across 288 changes of reference; 6 controls in the program, 8 in the test | DRAFT_CHECKED, **correction** |

**What is withdrawn.** Corollary F2 of YM4-CORRECTION-R99 — that the box number is not identified. The fitted weight of Review 97 is a local weight with **no constant term**, and a constant added to a local action is a constant per site, so it is proportional to the volume and hence to the torus height, and it cancels from `2 log Z(2) − log Z(4)`. There was never a free constant. Theorem F of that node is a true statement about a rescaling nobody performed; it stands as stated.

**What stays withdrawn.** The landing reading of YM4-LANDING-COST-R97 — but now for a sharper reason. The error of the procedure is `e(2b) − e_M`, the model's own box-number error. A fit error proportional to the volume cancels; only the part that is not survives, and that part is the finite-size structure the fit never looked at. Nothing bounds it.

**Why the distinction matters.** Under Review 99 the measurement was worthless and no fitted action could ever be used, which would have ruled out the blocking approach to the landing step. Under Theorem G it is a precise statement about an explicit coarse model, and the gap is one quantity that can be hoped for. The route is alive and needs an error bound it has never had.

**How large the error is.** In the ring the blocked weight is not pairwise, so a pairwise model is a genuine truncation. Fitted on a local expectation the way the real procedure fits, **16 of 36 fits are off by more than one per cent** in the box number — already a quarter of the budget `397/10⁴` that YM4-BOX-R93 allows.

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review. Both errors in this chain — the overclaim of Review 97 and the overcorrection of Review 99 — were the same author's, and both were found by following up a computation. That is this record's strongest argument for an independent reader.

## December 24 — Review 99: a correction to Review 97 (186 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 stays **CONDITIONAL**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-CORRECTION-R99 | Theorem F: a coarse action known only up to an additive constant on each torus gives the box number of the **fitted model**, not of the fine theory, and the difference is exactly `log n₄ − 2 log n₂` | 480 exact integer model cases; across 384 pairs of normalisations the measured box number moved in **all 384** while the loss was identical in all 384. 6 controls in the program, 9 in the test | DRAFT_CHECKED, **correction** |

**What is withdrawn.** Sections 5 and 6 of the YM4-LANDING-COST-R97 note fitted the coarse action by score matching, which fixes an action only up to an additive constant. The box number is built out of exactly those constants. So the reading that the right-hand side of Theorem D lands below `1/25` at β = 2.20 and β = 2.30 and fails at β = 2.40 **does not follow**, and is withdrawn. The scope and result of that node are amended and its note carries a banner.

**What stands.** Theorem E of YM4-LANDING-COST-R97, which is proved and uses no measurement. And, by Corollary F1, **every loss** recorded in YM4-LANDING-R94 and YM4-LANDING-COST-R97: the constant shifts both terms of the loss equally and cancels in the difference.

**What this is not.** It is not a finding that the box inequality fails. It is a finding that the measurement did not test it.

**A second reason to doubt the blocking family**, measured and outside the certificate path: three blocking steps on `32⁴` at β = 2.45 and β = 2.50, reaching nearly the physical coarse spacing that two steps at β = 2.30 reach, give a fitted coarse plaquette coupling of −0.0017 ± 0.0053 and −0.0045 ± 0.0043 against 0.0407 ± 0.0018 for two steps. The coarse coupling of this kernel is set by the number of steps taken, not by the spacing reached — the opposite of a blocking near a fixed point.

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review. The error corrected here was the same author's, and was found by following up a measurement rather than by review.

## December 24 — Review 98: the three laws of Review 96 closed (185 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 stays **CONDITIONAL**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-LAWS-R98 | The power-sum law M3, the Hölder step M4 and the trace convexity step M5 that YM4-MATRIX-R96 records as checked on instances only | M5 **proved**: the sum of the squares of the entries of `X = T^m C T^(p−m) − T^(p−m) C T^m` equals `2 Tr(C T^g C T^(2p−g)) − 2 Tr(C T^p C T^p)` with `g = 2m`. M3 and M4 proved in the note, carried by per-instance integer certificates over 1600 instances; 7 controls in the program, 11 in the test | DRAFT_CHECKED, **laws closed** |

**What it settles.** The scope line of YM4-MATRIX-R96 said that instances are not a proof of a general law. These three are now proofs. The convexity law is the strongest of the three: the identity uses only symmetry and the cyclic property of the trace, so it holds for **every real symmetric T** and the positive semidefiniteness Review 96 assumed can be dropped.

**What it does not do.** An **odd first exponent** of the convexity law is not covered: `X` has to be a polynomial in `T`, and the odd case needs a square root. The scope of YM4-MATRIX-R96 is **not rewritten** — it is the record of what Review 96 itself established. Theorem B of YM4-BRIDGE-R89 as a whole, the estimates of YM4-BOX-R85, -R88, -R90, -R91 and -R93, Theorem D of YM4-LANDING-R94 and the measurement of YM4-LANDING-COST-R97 are all untouched. **No status promotion.**

**A tool worth reusing.** `N P = sum_k c_k u_k u_k^T` with `N` and every `c_k` a positive integer, built by symmetric elimination with the pivot kept as a factor instead of divided out. It signs `Tr(P Q)` for positive semidefinite `P` and `Q` with no division, no solver and no square root.

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review.

## December 24 — Review 97: the exact cost of the landing step (184 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. YM4-LANDING-R94 stays **CONDITIONAL**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-LANDING-COST-R97 | Theorem E: the amount by which the right-hand side of Theorem D of YM4-LANDING-R94 exceeds the true box number is exactly `log ⟨exp Δ₄⟩₄ − ⟨Δ₄⟩₄`, the gap between the arithmetic and the geometric mean of `W₄ / R₄` in the reference measure on the four-slice torus, and nothing else | Proved, with three corollaries: the two-slice torus is used exactly and costs nothing; adding a constant to `Δ`, the constant `c_T` of Review 94, cannot move the loss; the loss vanishes exactly when the weight ratio is constant. `gap97.py`: 96 exact integer model cases, the loss reached by two routes that agree, 8 shift cases, 12 degenerate cases, 6 controls; replayed by `tests/test_ym4_review97.py` with eleven | DRAFT_CHECKED, **landing cost** |

**What it settles.** Review 94 recorded a Jensen cost of 0.953 against a budget of 0.035 and read it as the method missing by a large factor. Theorem E locates that cost exactly, and it is not where the outside audit of Review 94 placed it: the two-slice torus contributes nothing, and the whole loss is the four-slice mean gap. Because the gap grows steeply with the coarse coupling, while the first cell of `half82.py` of YM4-BOX-R82 already bounds the reference term by `436/10⁶` for every coupling at most `1/4`, a weaker blocking moves the whole budget to where the gap is small.

**Measured, outside the certificate path.** On `16⁴` lattices blocked twice to `4⁴`, the right-hand side of Theorem D is `0.0067 ± 0.0031` at β = 2.20 and `0.0146 ± 0.0051` at β = 2.30, against the threshold `1/25`, and **fails at β = 2.40**. The exact term is consistent with zero at every blocking and every spacing tried, which is the identity behind Theorem E holding on the real four-dimensional theory, and which also says that what fails at β = 2.40 is the reference, not the physics.

**What it does not do.** The hypothesis of Theorem B of YM4-BRIDGE-R89 is the box inequality at one physical size for **every** small spacing. The measurements keep the number of blocking steps fixed, so they test three box sizes at three spacings, not one box size as the spacing falls. Nothing is proved about the real blocking: the coarse action is fitted in a finite operator basis, positivity of `W_T` for that kernel is not established, and the whole measurement is floating point. **No status promotion.**

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review.

## December 24 — Review 96: the matrix laws around the lemmas (183 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-MATRIX-R96 | Six steps about matrices and operators used by YM4-BOX-R82, YM4-BRIDGE-R89 and YM4-BOX-R93: Gram positivity, Bessel, Cauchy–Schwarz for traces, power sums, Hölder, and the convexity step of Theorem B | `matrix96.py`: 4664 exact integer instances, positive definiteness by Sylvester's criterion with fraction-free determinants, six controls; replayed by `tests/test_ym4_review96.py` with ten more | DRAFT_CHECKED, **matrix laws** |

**What it covers.** Three laws are certified per instance by an integer positivity test: every Gram matrix is positive semidefinite, Bessel with the denominators cleared, and Cauchy–Schwarz for traces as a 2×2 Gram determinant. The arithmetic–geometric mean step, which is both the core of the convexity law and the pairing step of Lemma E, is certified as a polynomial identity.

**What it does not cover.** Power sums, the Hölder step and the trace convexity law are **checked on instances only and are not proved here**; their proofs are in the notes. **Instances are not a proof of a general law.** Theorem B of YM4-BRIDGE-R89 as a whole, the estimates of YM4-BOX-R85, -R88, -R90, -R91 and -R93, and Theorem D of YM4-LANDING-R94 are outside this node. **No status promotion.**

**Method.** Integer certificates, no floating point, no division, no solver, following [The matrix law essentials](https://github.com/JesseBrown1980/The-matrix-law-essentials). The integer-only auditor of that repository, written for another project, reports 0 violations across the ten programs of this chain. That checks arithmetic discipline, not mathematics.

**Review.** Written and checked by the same AI. No second reviewer, no human review and no external review.

## December 24 — Review 95: certificates for the core inequalities (182 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-CERT-R95 | The polynomial cores of Lemmas 1, 2 and 3 of YM4-BOX-R82, and of Lemma 4 and the sum in Theorem A of YM4-BRIDGE-R89 | `certify95.py`: two identities over ℤ, two Bernstein certificates on a box, one telescoping identity; integer arithmetic, no solver, eight controls; replayed by `tests/test_ym4_review95.py` with nine more | DRAFT_CHECKED, **certificates** |

**What it covers.** The cores and nothing else. Lemma 1 of YM4-BOX-R82 is the statement every proof candidate rests on, and its whole content is one identity, now checked exactly. Lemma 2 has 0.25 % of its scale to spare and Lemma 4 has 2.4 %, which is why they are worth certifying rather than reading by eye.

**What it does not cover.** The reduction of each lemma to its core, Theorem B of YM4-BRIDGE-R89, and the estimates of YM4-BOX-R85, -R88, -R90, -R91 and -R93. Three facts about logarithms are taken as hypotheses and are not certified. **No status promotion.**

**Review.** Written and checked by the same AI. A Lean 4 formalization was attempted first and the toolchain could not be installed in the workspace. A decision procedure for real closed fields agrees on all five statements, outside this repository and not part of the certificate. No second reviewer, no human review and no external review.

## December 24 — Review 94: the landing criterion, CONDITIONAL (181 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-LANDING-R94 | Lemma 1: a nonnegative normalised blocking kernel keeps every partition function, so the box number of a fine lattice is the same expression built from the blocked weights on a lattice with 4 sites per side. Theorem D: there it is at most E(γ) + 2 log⟨exp Δ₂⟩₂ − ⟨Δ₄⟩₄ for any coarse coupling γ ≤ 59/80 | `land94.py`: both statements exactly in an Ising ring (96, 192 and 144 cases) with six controls; written proof in the [note](NOTE-YM4-LANDING-R94-20261224.md) | **CONDITIONAL**, hypothesis OPEN |

**What it does not do.** It proves no case of the hypothesis H(ℓ) of YM4-BRIDGE-R89 and no mass gap. No node may depend on it, and the atlas test enforces that. The exact form of the criterion is an **identity** and proves nothing by itself; the open work is a convergent expansion for the ratio it contains. Measured outside this repository: the criterion in its stated form, by Jensen's inequality, misses the budget by a factor of about 27.

**What it does do.** It gives the proof candidates YM4-BOX-R82 to -R93 a defined role: blocking a lattice at β = 2.25 to 2.35 down to 4 sites per side lands at an effective coupling of 0.31 to 0.63, inside their range, and at γ = 3/5 they leave about 0.036 of the 1/25 budget for the error.

**Review.** Written and checked by the same AI. One outside AI read sections 2 and 4 and supplied two clarifications, which are included. No human review and no external review are recorded.

## December 24 — Review 93: a sixth proof candidate up to β = 59/80 (180 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOX-R93 | On every periodic slice (2n)³, n ≥ 2, at fixed spacing: λ₁ ≤ (835/1000)·λ₀ for 17/25 ≤ β ≤ 73/100 and λ₁ ≤ (91/100)·λ₀ for 73/100 ≤ β ≤ 59/80 | `reach93.py`: the box number on 59 cells and the rounds to all even sides; `recon93.py`: the same numbers from separate code on 46 other cells; the remainder lemma exact in Z₂ gauge theory; written proof in the [note](NOTE-YM4-BOX-R93-20261224.md) | DRAFT_CHECKED, **proof candidate** |

**What it does not do.** The route through lattices of side 2 ends near β = 0.9 even with perfect weights (measured); the size-2 box number itself stays below its threshold up to about β = 1.3 (measured). Older notes confused the two; corrected here. The bridge YM4-BRIDGE-R89 needs one box inequality at small spacing, and this node says nothing about that. A further extension of the range at fixed spacing is not planned.

**Review.** Written and checked by the same AI. The owner reports that he reviewed it himself (24 December 2026). No second reviewer of the lemmas and no external review are recorded. The reported reading of Reviews 88 to 90 does not cover it.

## December 24 — Reviews 91 and 92: a fifth proof candidate up to β = 17/25, and the bridge read against the existence proof (179 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOX-R91 | On every periodic slice (2n)³, n ≥ 2, at fixed spacing: λ₁ ≤ (835/1000)·λ₀ for 13/20 ≤ β ≤ 27/40 and λ₁ ≤ (91/100)·λ₀ for 27/40 ≤ β ≤ 17/25 | `reach91.py`: the box number on 15 cells and the rounds to all even sides; `recon91.py`: the same numbers from separate code on 15 other cells; the new lemma and the bounds of its remainders exact in Z₂ gauge theory; written proof in the [note](NOTE-YM4-BOX-R91-20261224.md) | DRAFT_CHECKED, **proof candidate** |

**Review 92.** [Section 8](NOTE-YM4-BRIDGE-R89-20261223.md) of the note for YM4-BRIDGE-R89 compares its assumptions with the source of the outside construction (`OpenAI-YM-20261028` at `3456e5e`, read and not compiled). They match, including time reflection, which the short public theorem does not state. Two features need care: the coupling depends on the volume, and the limit is an average over phases. The conditional statement covers both. **The box inequality at small spacing stays OPEN.** The node keeps its status CONDITIONAL, and no node may depend on it.

**Review.** Written and checked by the same AI. No second reviewer, no owner read and no external review of Reviews 91 and 92 are recorded.

## December 23 — Reviews 89 and 90: a conditional bridge, and a fourth proof candidate up to β = 33/50 (178 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOX-R90 | On every periodic slice (2n)³, n ≥ 2, at fixed spacing: λ₁ ≤ (835/1000)·λ₀ for 16/25 ≤ β ≤ 13/20 and λ₁ ≤ (91/100)·λ₀ for 13/20 ≤ β ≤ 33/50 | `reach90.py`: the box number on 8 cells and the rounds to all even sides; `recon90.py`: the same numbers from separate code on 10 cells; the new lemma exact in Z₂ gauge theory; written proof in the [note](NOTE-YM4-BOX-R90-20261223.md) | DRAFT_CHECKED, **proof candidate** |
| YM4-BRIDGE-R89 | If e(s) ≤ 1/25 for one box of fixed physical size ℓ at all small spacings, every continuum limit has a unique vacuum and a mass gap of at least 1/(5ℓ) | `bridge89.py`: the constants; trace estimates on 2000 integer examples; written proof in the [note](NOTE-YM4-BRIDGE-R89-20261223.md) | **CONDITIONAL**, hypothesis OPEN |

**What the bridge changes for the open gates.** It gives one more sufficient condition for YM4-Q10, in the form of one inequality between partition functions. It does not make that inequality easier at small spacing, and similar reductions exist outside this repository. Pushing β up step by step at fixed box size never reaches the hypothesis by itself.

**Corrected comparison.** Outside claims go up to 0.79. That text is not supported as it stands (section 6 of the note for YM4-BOX-R90).

**Review.** Both were written and checked by the same AI. No second reviewer, no owner read and no external review are recorded.

## December 23 — Review 88: a third proof candidate, up to β = 13/20 (176 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOX-R88 | On every periodic slice (2n)³, n ≥ 2, at fixed spacing: λ₁ ≤ (835/1000)·λ₀ for 14/25 ≤ β ≤ 16/25 and λ₁ ≤ (91/100)·λ₀ for 16/25 ≤ β ≤ 13/20 | `reach88.py`: the box number on 17 cells and the rounds to all even sides; `recon88.py`: the same numbers from separate code on 18 cells, with states and regions derived; both lemmas exact in Z₂ gauge theory; written proof in the [note](NOTE-YM4-BOX-R88-20261223.md) | DRAFT_CHECKED, **proof candidate** |

**What it does not do.** Periodic cubic slices only, strong coupling at fixed spacing. The margin at 13/20 is thin and this version of the estimates stops there. It builds on YM4-BOX-R82 and YM4-BOX-R85; no other node depends on them.

**Review.** Written by an AI. At the owner's request the same AI re-derived every step, wrote a second program and tested both lemmas in an exactly solvable model. That is a self-check. No second reviewer, no owner read and no external review of Review 88 are recorded.

## December 23 — Review 85: a second proof candidate, up to β = 57/100 (175 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOX-R85 | On every periodic slice (2n)³, n ≥ 2, at fixed spacing: λ₁ ≤ (835/1000)·λ₀ for 1/2 ≤ β ≤ 14/25 and λ₁ ≤ (91/100)·λ₀ for 14/25 ≤ β ≤ 57/100 | `reach85.py`: the box number on 18 cells and the rounds to all even sides; `recon85.py`: the same numbers from separate code on 20 cells, with the state sums derived; the three new steps exact in 3D Z₂ gauge theory; written proof in the [note](NOTE-YM4-BOX-R85-20261223.md) | DRAFT_CHECKED, **proof candidate** |

**What it does not do.** Periodic cubic slices only, strong coupling at fixed spacing. The margin at 57/100 is thin and this version of the estimates stops there. It builds on YM4-BOX-R82; no other node depends on either.

**Review.** Written by an AI. A second AI reviewer that started without knowledge of the work re-derived every inequality and found three small gaps, all closed; no number changed (project review 86). The repository owner reviewed project reviews 85 and 86 on 23 December 2026 and agrees. No external review.

## December 23 — Review 82: a proof candidate for the homogeneous action (174 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The checked homogeneous endpoint stays at β ≤ 17/50.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-BOX-R82 | λ₁ ≤ (835/1000)·λ₀ for 0 < β ≤ 1/2 on every periodic slice (2n)³, n ≥ 2, at fixed spacing | `half82.py`: e(2) ≤ 359/10000 on 23 cells and the rounds to all even sides; `recon82.py`: the same number from separate code on 30 cells; doubling step exact in 3D Z₂ gauge theory; written proof in the [note](NOTE-YM4-BOX-R82-20261223.md) | DRAFT_CHECKED, **proof candidate** |

**What it does not do.** It covers periodic cubic slices only, it is strong coupling at fixed spacing, and it stops near β = 0.54 unless Z(4;4,4,4) gets a better lower bound than 1. No other node depends on it.

**Review.** Written by an AI; re-derived by a second AI reviewer that started without knowledge of the work (project reviews 82 to 84). No owner read of Review 82 was recorded then; the owner's check is recorded since 29 December 2026. No external review.

## December 23 — Review 76: two more special periodic models and a wall diagnostic (173 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The homogeneous volume-uniform record stays at β ≤ 17/50.

**Special periodic models (separate class, not homogeneous Yang–Mills)**

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-PERIODIC-R76 | A: β = 5/2 on 4,096 of 7,776 plaquettes per 6⁴ period, 1/1600 on the rest. B: 4,256 and 1/3500. Transfer norm ≤ 2/3 per three layers, m ≥ log(3/2)/3 > 2/15 at fixed spacing | `cells76.py`, `physical76.py` (metatagging PR #28): row maxima below 0.955523 (A) and 0.970505 (B) with time weight 3/2; 433,440 and 401,472 rows, 0 mismatches | DRAFT_CHECKED |

Closed cells per period: 192 (A) and 384 (B) of 5,184 unit cubes, 32 and 64 of 1,296 unit 4-cubes. The gain over YM4-PERIODIC-R75 comes from averaging the weak plaquettes over hidden variables; without that rule both comparisons fail. Raising the small coupling to 5/2, a factor of 4,000 or 8,750, is not justified by anything here.

**Local diagnostic, no node.** One wall between two 3×3 panels at β = 5/2, 27 links integrated, prescribed exterior ([note](NOTE-YM4-R76-WALL-DIAGNOSTIC-20261223.md)): with an aligned exterior the contrast is at least 0.102737 for middle links and 0.518768 at the junction. It does not bound the contrast over all exteriors.

**Review.** AI-audited (project review 76). No owner read of Review 76 is recorded. No external review.

## December 23 — Review 75: a special periodic model and two homogeneous results (172 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status. The homogeneous volume-uniform record stays at β ≤ 17/50.

**Special periodic model (separate class, not homogeneous Yang–Mills)**

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-PERIODIC-R75 | β = 5/2 on 246 of 486 plaquettes per 3⁴ cell, 1/5000 on 240: transfer norm ≤ 2/3 per three layers, m ≥ log(3/2)/3 > 2/15 at fixed spacing | `periodic75.py`, `physical75.py` (metatagging PR #27): row maxima 0.964415 untilted, ≤ 0.984101 tilted; 147,258 rows, 0 mismatches; fails at γ = 1/4000 | DRAFT_CHECKED |

The strong plaquettes close 0 of 26,244 unit cubes and 324 of 324 aligned side-3 cubes. With the small coupling off, an interacting coarse four-dimensional theory remains, deep in strong coupling. Raising the small coupling to 5/2, a factor of 12,500, is not justified by anything here.

**Homogeneous action**

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-FRAME-L2-R75 | spatial 2³ torus: 0.005369 < λ₁/λ₀ < 0.037444 at β = 17/50; informative through 11/20; one volume only | `transfer75.py`: integer intervals; inside the YM4-FRAME-L2 window at 1/10 | DRAFT_CHECKED |
| YM4-CURVATURE-R75 | Bakry–Émery quotient exactly 2 − 16β at the all-negative field: everywhere-positive curvature fails for β > 1/8 | `transfer75.py` on sides 2, 4, 6, 8; second representation in `tests/test_ym4_review75.py` | DRAFT_CHECKED |

**Review.** AI-audited (project reviews 75 and 76). No owner read of Review 75 is recorded. No external review.

## December 22 — strong end to β ≤ 17/50, a lattice transfer bound and the Wilson frame (169 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-STRONG-R2 | second exact decimation (10 more link types per 64 sites, 182 survivors): Wilson mixing for β ≤ 13/40 | `ym4_rank2.py` (metatagging PR #20): weighted maximum 0.9969605 < 997/1000 with 182 positive integer weights; 198,744 count entries rebuilt on an 8⁴ torus, 0 mismatches | DRAFT_CHECKED |
| YM4-STRONG-R69 | individual density costs and a conditional-variance lift: mixing for β ≤ 163/500; heat-bath gap > 1/274 at 13/40 | `ym4_followup69.py`, `ym4_projection_lift.py` (PR #21): maximum < 0.998186767 at 163/500; uniform-cost control obstructed (1.00397) | DRAFT_CHECKED |
| YM4-STRONG-R3 | direct third elimination (178 survivors): mixing for β ≤ 1/3; heat-bath gap > 1/47 at 13/40, > 1/522 at 1/3 | `ym4_rank3.py` (PR #22): maxima 0.936668669 → 0.994660854; ablations above 1; unwrapped and physical rechecks, 0 mismatches | DRAFT_CHECKED |
| YM4-STRONG-R72 | revised comparison: mixing for β ≤ 17/50; heat-bath gap > 1/32 at 13/40, > 1/1648 at 17/50 | `ym4_range71.py`, `ym4_bridge72.py`, `compare72.py` (PR #23): designated-cut maximum 0.998257728 at 17/50 (other four cuts fail); independent orbit construction reproduces 253,472 entries; controls 1.0086 and 1.0362 | DRAFT_CHECKED |
| YM4-TRANSFER-R72 | m_lat ≥ log z > 2(z−1)/(z+1): 2/3, 14/27, 2/7, 2/21 at β = 13/40, 1/3, 169/500, 17/50; fixed spacing, uniform in spatial volume | `ym4_bridge72.py` (signed legs, z and 1/z), `spacetime72.py` (182,272 physical rows, 0 mismatches); unsigned control 1.0366; spectral step via Lüscher 1977 (YM4-04) | DRAFT_CHECKED |
| YM4-FRAME-L2 | Wilson frame on the spatial 2³ torus: e^(−48β)κ₁² ≤ λ₁/λ₀ ≤ e^(24β)κ₁²; consistent with 9β and 18β; no preferred time axis | `wilson_frame_exact.py` (metatagging PR #26, prospective predictions), `tests/test_ym4_wilson_frame.py` (independent termwise proof of κ₁ < β/4; 4⁴ symmetry in a second representation) | DRAFT_CHECKED |

**Review.** Analysis AI-audited (project reviews 68–72). The repository owner read the rank-2 analysis and the Review 72 note and agrees. No external review.

**Correction.** Page 6 of the Review 72 note writes the remainder coefficient as 125t²/384; since |P₀ + w| ≤ 6 it should be 150t²/384. Recomputed exactly, the variance budget is 0.0046712, 0.0049174, 0.0050611 and 0.0051240 at the four endpoints, all below the 0.0052 used, so no conclusion changes. `tests/test_ym4_strong_end_chain.py` prints the recomputed values. The outside AI's [corrected edition](YM4-COMPARISON72-CORRECTED-20261222.pdf) uses 150; its `verify_page6.py` and the corrected range checker are replayed in CI with expected outputs frozen first ([targets](TARGETS-YM4-STRONG-R72-PAGE6-20261222.md)), and only the four variance ceilings change.

**Scope.** Strong coupling at fixed lattice spacing. β ≤ 17/50 is 7.4 times below β = 5/2, where the measured gap sits. The physical gap m(β)/a along a → 0 needs β → ∞, which nothing here controls.

## December 21 — strong end ranks 0 and 1, and the averaged harmonic form (163 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-STRONG-R0 | Wilson Dobrushin coefficient α ≤ 9β, so mixing for β < 1/9 (classical: 18β, β < 1/18) | integer certificate from Metatagging-data-for-a-Quantum-universe (PR #13, predictions frozen first), ported integer-only (six powers rewritten as loops; the test rebuilds the source file and checks its SHA-256), replayed in this repository by `tests/test_ym4_strong_end_import.py` with independent geometry and Lemma A checks | DRAFT_CHECKED |
| YM4-STRONG-R1 | after one exact quarter decimation, mixing for β ≤ 23/125 | imported integer certificate (PR #15, predictions frozen first): perfect plaquette cover, exact single-link integration, Lemmas H1/H2; bound ≤ 0.9955 at 23/125 and ≥ 1.0112 at 37/200, both rederived independently here | DRAFT_CHECKED |
| YM4-HARM-COUL-AVG | four-corner averaged form in the block-local Coulomb slice: 4.1442992 < C_h ≤ 22/5 | upper: integer Gram certificate (GitRAM 3 `certificates/review65/avg`); lower: exact independent-colour witness at k = (0,0,0,π) (GitRAM 3 `certificates/review65/colour`) | DRAFT_CHECKED |

**Correction.** The earlier lower bounds in the Coulomb slice used aligned colours f_p = σ_p n. C_h is the supremum over independent unit colour vectors, one per plane. With independent colours the corner-0 form gives C_h > 4.5897872 (aligned: 4.46813), and the average gives C_h > 4.1442992 (aligned: 3.64293). Both are recorded on YM4-HARM-COUL-LOWER and YM4-HARM-COUL-AVG.

**Scope.** β ≤ 23/125 is strong coupling, about 14 times below β = 5/2 where the measured gap sits. The averaged harmonic bracket is leading order in one slice, and the chain in that slice is OPEN.

**Inventory:** 163 nodes, 1289 pinned resources (adds the files changed on main since d7aa374, the strong-end import and the GitRAM 3 avg and colour folders) and 280 PR events (#293 added; #213 and #290 closed unmerged as superseded; drafts closed on 14 December and merge commits of earlier PRs recorded from GitHub).

## December 20 — harmonic coefficient in the block-local Coulomb slice (160 nodes)

**Gate status, unchanged:** YM4-27S, YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**. No node changed status.

**Why a second slice.** The magnetic form is not gauge invariant on the constrained space, so the harmonic coefficient C_h depends on the gauge slice; H0 and the full Hessian are the same in every slice, only the reference form changes. In review 53's coordinate-ordered tree slice the worst mode is almost pure gauge (96.8% in L², measured). A symmetric block-local Coulomb slice (inner-link divergence zero at the 80 non-centre sites of each block, Dirichlet at the centre) removes most of that.

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-HARM-COUL-LOWER | C_h ≥ 4.46813 in the block-local Coulomb slice | frozen integer witness at a rational momentum, exact Rayleigh quotient 4.4681301739… in Python integers; threshold 446814/100000 and a flipped colour sign both rejected; GitRAM 3 `certificates/review65` | DRAFT_CHECKED |
| YM4-HARM-COUL-UPPER | C_h ≤ 5 at every momentum in the same slice | plane-local integer Gram certificate (six 960×960 plane blocks, 2640×2640 residual) against the exact integer Coulomb-slice symbol; independent checker PASS, clean-folder replay, three tamper controls rejected; GitRAM 3 `certificates/review65` | DRAFT_CHECKED |

Consequence at leading order, if the chain can be run in this slice: harmonic floor 1 − 5/30 = 5/6 at δ = 1/30, against 19/30 in the tree slice. **Open:** redoing D1/D2 locality and D3L covariant locality in the new slice, the non-harmonic term there (three fixtures measured, slopes 2.1–3.0), the nonlinear remainder and uniformity over backgrounds.

**Inventory:** 160 nodes, 1248 pinned resources (adds the files changed on main since 133629e and the GitRAM 3 review65 folder) and 279 PR events (#292 added; #207, #210 and #211 recorded as closed, #208, #288, #289 and #291 as merged).


## December 19 — atlas reconciliation: harmonic coefficient bracketed, December 14–19 lanes registered (158 nodes)

**Gate status, unchanged:** existence is imported (YM4-29, YM4-Q09 EXTERNAL); the single step YM4-27S, the multiscale iteration YM4-27, YM4-28 and the critical gates YM4-Q07, YM4-Q08 and YM4-Q10 remain **OPEN**; YM4-Q01–Q06 remain the optional finite-volume route; YM4-Q11 stays retired. No node changed status.

**What is new for YM4-27S.** The harmonic (constant-field) coefficient of the one-step floor is bracketed at every momentum:

| Node | Statement | Evidence | Status |
|---|---|---|---|
| YM4-HARM-LOWER | C_h ≥ 10.310612 | in-tree integer checker (Review 53) | DRAFT_CHECKED |
| YM4-HARM-UPPER | C_h ≤ 11 (also ≤ 23/2, 12 and 13) at every momentum | integer Gram certificates: one extra axis per plane at C = 11 (1920×1920 plane blocks, 3600×3600 residual); plane-local at 23/2, 12, 13 (960×960, 2640×2640); two separate integer checkers; data on GitRAM 3, not yet repository CI | DRAFT_CHECKED |
| YM4-HARM-FAMILY-NOGO | the all-anchor family needs C > 11.0054 | pure-Python integer verifier, PR #291 (merged into main, a2be7d1) | DRAFT_CHECKED |
| YM4-HARM-PLANE-BRACKET | plane-local format: (10.621, 10.625] on 16 momenta, (10.7517, 10.760] on 256, > 10.826 on 4096 | integer duals and tables | DRAFT_CHECKED |
| YM4-HARM-EXTRA-AXIS | one-extra-axis format: (10.3889, 10.51] on 256 momenta | integer dual and tables | DRAFT_CHECKED |
| YM4-HARM-CURL-MIN | min over k of λ_min(H(k)) in (0.054471800523, 0.054471800524), at all-π | 550-dimensional lifted integer proof | DRAFT_CHECKED |
| YM4-HARM-SYM-SPECTRUM | integer spectrum of H(k) at the 16 symmetric momenta | exact characteristic polynomials | DRAFT_CHECKED |
| YM4-HARM-REGIONS, YM4-HARM-GRAM | scoped C = 11 cells; joint Gram controls (Reviews 58–99) | merged notes and receipts | DRAFT_CHECKED |

Consequence at leading order: floor 1 − C_h·δ ≥ 19/30 ≈ 0.633 at δ = 1/30 from the harmonic part alone. Still OPEN inside YM4-27S: the non-harmonic part (measured joint slopes 3.7–5.4), the nonlinear remainder, the decomposition that preserves the angle budget (with C_h = 12, additive splitting gives total C ≈ 17.4 and floor 0.42, quadratic splitting C ≈ 13.2 and floor 0.56; see project Review 64), and a uniform floor over backgrounds.

**Also registered:** YM4-VOL14-D3Q (corrected census, 32/32 cells, 960/960 pieces, hosted candidate completion), YM4-CIPC-STAT (CIPC141–195 stationarity and residual descent), YM4-SLAB-15 (CIPC196–209 physical slab and transfer complement) and YM4-WSHELL-15 (December 15 Wilson source-shell and Gaussian covariance candidates), each DRAFT_CHECKED and serving YM4-27S or YM4-Q08.

**Outside sources (CANDIDATE, not checked here):** Shen–Zhu–Zhu strong-coupling gap ([arXiv 2204.12737](https://arxiv.org/abs/2204.12737)); anisotropic semi-strong couplings ([arXiv 2611.39042](https://arxiv.org/abs/2611.39042)); tensor-RG roadmap ([arXiv 2612.06189](https://arxiv.org/abs/2612.06189)); reduction of the gap to one finite-torus inequality, proved to β_W = 0.3626, local criterion failing from β_W = 1.205 ([preprint](https://doi.org/10.20944/preprints202611.1282.v4), not peer reviewed). The working group's assessment and nLab's status page of 30 November both list the mass gap as open. OpenAI's exotic 4-sphere construction (announced 4 December) concerns the smooth structure of S⁴ and is not an input to any gate.

**Inventory:** 158 nodes, 1206 pinned resources (every file added or changed on main since f81373a, plus PR #291, two research branches and three GitRAM 3 certificate folders) and 278 PR events (#180–#291 added).


## December 16 — harmonic coercivity research and reconciliation

[Scoped harmonic certificate register](NOTE-HARMONIC-RESEARCH-RECONCILIATION-20261216.md). Reviews 52–57 and exact radius-budget refinement: independent signed path census; formal harmonic lower bound C_h >= 10.310612; exact N=32 compensated-grid obstruction; 1,070,640 regenerated integer stencil coefficients; 13/13 local all-colour inequalities at one rational vertex; six reusable inverse enclosures and a continuous angular cube at C_h=11. Inheriting Review 57's local constants, the certified sup-norm angular radius improves from 1/16384 to 1/8267 by exact monotone integer budget search. These are leading-order harmonic and restricted-domain research results, not a background-uniform nonlinear coercivity theorem. Regional binary factors and full regional scripts remain separately supplied, not yet tracked. Full momentum coverage, realizability/finite-angle transfer, non-harmonic control, YM4-27S, YM4-27, Q07/Q08 and Q10 remain OPEN. Original 141 proof nodes unchanged. [PR #247](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/247) merged after 9/9 hosted checks, including both no-float gates. [PR #248](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/248) carries the harmonic supplement; prior head 86a4f514 passed 9/9 hosted checks, not a replay of the external regional factors.


## December 15 — current acceptance and research navigation

[Corrected hardest-cell PASS](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/49413817347): 30/30 pieces, 6/6 squares, minimum slack bit length 62. [Remaining cells](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/49523375359) submitted; no all-960 frozen acceptance yet. [CIPC189–195 source-specific research](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/7ed665da816306e6d821fd150b5bef725cbd9940/docs/certificate-atlas/FEDERATED-RESEARCH-INDEX.json) remains separately scoped; actual Gibbs source overlap and equilibrium certification OPEN. CIPC170–177 merged at 3a8bd121fbb2f94c9f09d19609e9a83a3f72c94f; no proof-node promotion.

## December 14 — CIPC174/175 local checkpoint archive (no graph promotion)

## December 14 — federated research index and corrected frontier

[Atlas-wide review](ATLAS-WIDE-FRONTIER-AUDIT-20261214.md) · [Machine-readable federated research index](FEDERATED-RESEARCH-INDEX.json) · [Formula codebook](COLLECTIVE-FORMULA-CODEBOOK.md). The federation indexes 36 historical VOL12–35 notes and 169 related source files by immutable blob and commit, with 38 entries in their original candidate map. The historical WILSON-SHELL namespace is distinct from BLOCKING:VOL14. PR113 and PR121 are closed unmerged, not rejected mathematically. Current proof atlas stays 141 nodes, with all statuses unchanged. CIPC155 conditional off-block envelope and CIPC156 one-square limits are recovered. The original D3Q bootstrap used legacy rounding and remains on hold; [corrected source branch](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/622cfc5b65887e4ee211893ac36956694aeefc3b) inherits CIPC154 and has a mandatory arithmetic preflight. The corrected hardest cell passed (run 49413817347); remaining 31 cells submitted (run 49523375359), candidate-only pending frozen replay. The merged 600-cell degree-11 Haar coefficient certificate and historical full excited transfer complement lemma are indexed. Critical missing results: uniform background floor, genuine physical Gibbs shell loss, scale iteration and full excited-space control. No continuum promotion.

[Source bundles and exact replay](checkpoints/2026-12-14/README.md). CIPC174: independent field geometry and conditional L<=365341. CIPC175: restricted three-dimensional signed block, uniform lower Hessian bound 7696048720723/2^40, mixed variation <=1, unique restricted minimum. Status LOCAL_REPLAY / RESTRICTED; native acceptance, full-field stationarity, cross-block Hessian control, uniformity and continuum gap OPEN. These archive records do not increment the accepted atlas node count.


Original ZIPs are pinned to the [evidence commit](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/f66344613bd0b7d740273f09c050c79da4b75603/docs/certificate-atlas/checkpoints/2026-12-14); readable integer-only replay sources and locally byte-matched receipts are in the checkpoint directory. Hosted acceptance is pending; no source-gate exception is used.

## December 9 — VOL14-D3P registered (141 nodes)

The first non-Abelian member of the weighted-floor family joins the VOL14 line: DRAFT_CHECKED, hosted replay PASS, independent review pending.

| Node | Statement | Inputs | PR |
|---|---|---|---|
| YM4-VOL14-D3P | At the rational, exactly unitary gopt_v4 field (review 46's minimizer, 6⁴ torus) and every centre: Re(W H W⁻¹) ⪰ 1/300 at t = 21/20 for the augmented Hessian in D3K's transported coordinates, so ‖W H⁻¹ W⁻¹‖ ≤ 300 | D3O, D3K, D2S | #179 |

D3P is the integer version of AI research review 48, which is indexed together with reviews 46 and 47. It uses exact non-Abelian square forms with gradient-attributed shares. Its corrections come from review 48's share-driven rule, fitted to this field's 16 blocks, and its Cholesky step runs in a Rust integer certifier. YM4-27S, the single background-uniform step, stays OPEN. Its text now records D3P as one background at a slower rate, with corrections fitted to that field.

**Not claimed:** other backgrounds (the rule does not yet transfer to nl_covrand7), the rate t = 11/10 at non-Abelian fields, anything uniform over backgrounds, the exact stationary point, the multiscale step or the mass gap. The gate counts are unchanged: 3 critical OPEN, 6 optional OPEN, 1 external import, 1 retired.

## December 6 — VOL14-D3K and VOL14-D3O registered (140 nodes)

Two fixture-level integer certificates join the VOL14 line, both DRAFT_CHECKED, hosted replay PASS, independent review pending:

| Node | Statement (both D3F fixtures, t = 11/10, every torus the fixture tiles, every centre) | Inputs | PR |
|---|---|---|---|
| YM4-VOL14-D3K | Re(W H_ref W⁻¹) ⪰ 1/150, so ‖W H_ref⁻¹ W⁻¹‖ ≤ 150 | D2S, D3L, D3F | #172 |
| YM4-VOL14-D3O | Re(W H_aug W⁻¹) ⪰ 1/150 for D3I's augmented Hessian, so ‖W H_aug⁻¹ W⁻¹‖ ≤ 150 | D3K, D3I, D3F | #174 |

D3O is the exact version of AI research review 44, which is indexed too. It rests on two ingredients. First, each square carries the face-multiplier share its own plaquettes generate. Second, the charged corrections include a Hermitian part that is odd in the flux, indexed by block class. YM4-27S, the single background-uniform step, is unchanged in status (OPEN). Its text now records the fixture-level floors and review 44's finding that a uniform statement needs corrections whose odd part follows the flux.

**Not claimed:** anything uniform over backgrounds, the exact stationary point (D3J), the multiscale step or the mass gap. The gate counts are unchanged: 3 critical OPEN, 6 optional OPEN, 1 external import, 1 retired.

## December 5 — gate rebaseline after the external existence assessment · VOL14-D3I registered (138 nodes)

**Existence is an external import, not a result of this repository.** The Yang–Mills working group's [assessment of OpenAI's 27 October submission](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/README.md) (dated 10 November 2026, pinned at `319ecd5`) states: "this submission proves that a relativistic quantum field theory satisfying the Wightman axioms can be constructed as a scaling limit of four-dimensional Wilson lattice gauge theory for any simple compact gauge group. It does not prove that the infinite-volume limit is unique or that there is a mass gap." The committee was chosen by OpenAI, the 1,147-page informal manuscript is unpublished, and nothing here has replayed the Lean package or matched its theorem statements to this repository's SU(2) Wilson target. The atlas records the import and keeps that check visible.

| Node | Before | Now | Why |
|---|---|---|---|
| YM4-29, YM4-Q09 | OPEN | **EXTERNAL** (import) | existence assessed externally; specification match is EXT-OPENAI-VERIFY (still CANDIDATE) |
| EXT-OPENAI-LEAN | CANDIDATE | **EXTERNAL** | assessed by the working group; source pinned |
| YM4-Q10 | OPEN | **OPEN — the MG target** | restated as uniform exponential clustering along the tuned Wilson sequence, uniform in spacing and volume; passed to every subsequential limit it gives a spectral gap |
| YM4-Q07, YM4-Q08 | OPEN | OPEN, **critical** | volume-uniform mixing and the RG contraction along the tuning are what MG needs |
| YM4-Q01–Q06 | OPEN | OPEN, **optional route** | finite-volume transfer and spectral tools; the MG target does not require them |
| YM4-Q11 | OPEN | **RETIRED** | even with an explicit isometry the 07C transfer gives only conditional visibility of one finite source, which implies no continuum gap |
| YM4-27 | OPEN | split: **YM4-27S** (single background-uniform step, OPEN) and YM4-27 (multiscale iteration, OPEN) | the VOL14 line works on the single step; its open input is the uniform relative floor |

**New certificate node.** [VOL14-D3I](NOTE-YM4-VOL14D3I-CHARGED-INERTIA-20261205.md), DRAFT_CHECKED: an exact integer certificate that 2H_aug − H_ref ⪰ 1/128 on all 256 charged sectors at both D3F fixtures, so H_aug ⪰ ½·H_ref on the whole tangent space there (PR #168, hosted replay PASS, no independent review yet). The transfer to the exact stationary point and the uniform floor over backgrounds (YM4-27S) are OPEN. Floating-point reviews 39, 41 and 42 are indexed as research records, not certificates.

**Still OPEN:** the mass gap (YM4-Q10) and its critical inputs YM4-Q07, YM4-Q08, YM4-27S and YM4-27; external human review of every VOL14 note; and this repository's own replay of the imported existence statement (EXT-OPENAI-VERIFY).

## December 4 — VOL14 blocking line registered (16 nodes) · multiscale gates unchanged

Notes: [VOL14-A](NOTE-YM4-VOL14-GAUSSIAN-BLOCKING-20261124.md) · [VOL14-C](NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md) · [D1](NOTE-YM4-VOL14D1-TREE-GAUGE-20261124.md) · [D2](NOTE-YM4-VOL14D2-WEIGHTED-LOCALITY-20261125.md) · [D2S](NOTE-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.md) · [D3A](NOTE-YM4-VOL14D3A-COVARIANT-FACE-20261126.md)–[D3H](NOTE-YM4-VOL14D3H-COVARIANT-CHARGED-REPLAY-20261129.md) · [D3L](NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md) · [D3M](NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md) · [D3N](NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md). Merged through PRs #122–#162; reviews 06–38 in [`reviews/`](../../reviews/).

The sixteen nodes YM4-VOL14-A … YM4-VOL14-D3N are indexed in all twelve camera views and the four overview panels. They supply **single-scale ingredients** for one blocking step of the multiscale program behind the OPEN nodes YM4-27 (weak-coupling all-scale RG) and YM4-Q08 (physical-cube RG contraction along the tuning):

| Ingredient | Status in the atlas | What is still missing |
|---|---|---|
| Nonlinear blocking map (VOL14-C) with scale-zero VOL12 calibration | DRAFT_CHECKED (AI review 06) | identification with Bałaban's averaging; site reflection positivity; effective-action recursion |
| Flat tree-gauge floors and locality: D1 (1/105), D2 (rate ln(65/64)), D2S (1/40; rate ln(11/10)) | DRAFT_CHECKED (D2S: no independent review yet) | these are flat-operator results; the background versions are the D3 rows below |
| Covariant D3 interface (D3A–D3H) | DRAFT_CHECKED (AI reviews 10–18) | charged-sector inertia; uniform non-Abelian coercivity |
| Background-uniform covariant locality of H_ref at plaquette angle ≤ 1/30 (D3L + D3M, κ ≤ 2592/2303, weighted floor > 1/3000) | DRAFT_CHECKED (AI reviews 21–22) | external human review |
| Relative-floor transfer: any uniform ρ > 0 gives locality of H_aug (D3N) | CONDITIONAL | the uniform relative floor H_aug ⪰ ρ·H_ref and the off-block bound β (both OPEN) |

Floating-point research in reviews 23–38 (localized relative floor, square certificates at backgrounds, the residual-gauge-covariant transport rule) is exploratory and is **not** registered as certificates. External human mathematical review of every VOL14 note, the uniform relative floor, a signed background-uniform locality rate, the multiscale RG, and all eleven continuum gates (YM4-Q01–YM4-Q11) remain **OPEN** (as of December 4; see the December 5 rebaseline above). Pinned source commit: [`54a5015`](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/54a5015ad005ef841b418a27bb3d58894f660170).

## November 24 — VOL12 unconditional periodic bad-star and island bound

[Proof](NOTE-YM4-VOL12-CHESSBOARD-BAD-STAR-CLUSTERS-20261124.md) · [checker](../../tests/ym4_su2_vol12_chessboard_clusters.py) · [prediction](PREDICT-YM4-VOL12-CHESSBOARD-CLUSTERS-20261124.hbp) · [receipt](YM4-VOL12-CHESSBOARD-CLUSTERS-20261124.hbp) · [merged PR #119](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/119).

VOL12-A–E are indexed in all twelve camera views and four overview panels. The original SU(2) equilibrium bound holds on even periodic L >= 4 at one lattice scale: arbitrary-set probability <= rho_star^|S|; rooted island probability <= 72^(m-1) rho_star^m. The VOL10 conditional joint input is now supplied in this regime. Arbitrary-boundary conditioned control, odd L, external human mathematical review and all eleven continuum gates remain OPEN. Atlas coordinates are navigation only.

## November 22 — VOL11 original SU2 separated plaquettes: exact conditional product and exponential Haar tail

[Source-pinned theorem](NOTE-YM4-VOL11-SEPARATED-DEFECTS-20261122.md) · [independent analytic reconstruction](../../reviews/YM4-VOL11-HAAR-JOINT-INDEPENDENT-AUDIT-20261122.md) · [integer original 4D graph and rate checker](../../tests/ym4_su2_vol11_separated_defects.py) · [frozen receipt](YM4-VOL11-SEPARATED-DEFECTS-20261122.hbp) · [PR #111](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/111).

**Exact original continuous-SU2 input:** An independent set S of original positively oriented links sharing no plaquette makes the full Wilson Gibbs conditional density factor over selected links when the original complement is fixed. Every original six-staple gauge-invariant good-star exterior is measurable under that complement. A genuine normalized **continuous SU2 Haar** cap integration gives a defect tail $q_\beta\le\min(1,324\beta^2e^{-45\beta/64})$ on each $\epsilon=1/16$ good exterior for original marked Wilson defect $W\le 1/2$. Exact rational twelve-term Taylor at $\beta=81$ gives $q<10^{-6}$. The actual Gibbs joint event (all r selected marked Wilson defects AND all r good exteriors) is $\le q^r$, with $r=4$ giving $<10^{-24}$ at $\beta=81$.

**Sharpened Wilson bad-star budget:** Pointwise \(\mathbf1_{G^c}\le(2/\epsilon)\sum_{p\ni e}(1-W_p)\), hence periodic \(p_\star\le12R/\epsilon\). At \(\beta=9^8\), \(\epsilon=1/16\), this is **11,456/43,046,721**; a factor-two improvement over the earlier union-bound ceiling.

**Boundary term:** The unconditional joint marked-plaquette probability is <=(q^{r-t}+r p_star/(t+1)), where the known VOL09 single-star bound controls (p_star), while their **joint** exterior law remains unrestricted. This explicitly prevents promoting the result to VOL10-JOINT. A counterexample with perfectly correlated exterior labels ensures a small marginal cannot be treated as exponential cluster activity.

**Next exact acceptance:** a two-/four-star **joint bad-exterior** Wilson Gibbs bound with source-conditioned repairs, or a multiscale gauge-invariant block activity that controls correlated bad-exterior islands and feeds VOL10 and VOL07. The physical-size SU2 cube and all eleven original continuum gates remain OPEN.

## November 22 — VOL10 original Wilson four-to-one defect budget and conditional island activity

[New analytic source](NOTE-YM4-VOL10-BAD-ISLAND-CRITERION-20261122.md) · [independent proof reconstruction](../../reviews/YM4-VOL10-ORIGINAL-SU2-BOX-ISLAND-AUDIT-20261122.md) · [exact integer original link graph](../../tests/ym4_su2_vol10_bad_island.py) · [receipt](YM4-VOL10-BAD-ISLAND-20261122.hbp) · [PR #110](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/110).

The accepted VOL09 original periodic SU2 marginal now implies a finite-volume **specified $b^4$ vertex-box** bad-star count bound $P(N_Q\ge r)\le 4b^4p_{\beta,\epsilon}/r$, uniform in surrounding periodic lattice size. The first exact example ($\beta=9^{12}$, $b=27$, $\epsilon=1/2$) gives $P(N_Q\ge 1)\le 16064/531441$. A new pointwise **four-to-one Wilson defect budget** asserts every bad link star demands at least one incident defective Wilson plaquette and a defective plaquette can account for at most four bad stars. For connected $m$-islands, at least $\lceil m/4\rceil$ distinct Wilson plaquette defects are necessary.

The original four-dimensional link-sharing graph has degree 18, and an exact connected-root animal and independent-set extraction argument gives a **conditional** exponential bad-island theorem once a uniform *joint* independent-star probability $\rho^{|S|}$ is certified under the original SU2 Gibbs law. At $\rho\le 18^{-57}$, the rooted tail is at most $18^{-m-2}$. A perfectly correlated label model explicitly rejects inferring that joint probability from the one-point VOL09 upper bound. The next real SU2 computation is a two-star or finite-packet multi-Wilson-plaquette defect probability (preferably a block-conditional bound) and then all-center-sector physical-block acceptance, followed by continuum sources and OS reconstruction. **All eleven original continuum proof gates remain OPEN.**

## November 22 — VOL09 volume-uniform original continuous SU2 good-star probability

[Source-pinned theorem](NOTE-YM4-VOL09-PERIODIC-GOOD-STAR-FREQUENCY-20261122.md) · [independent relative-entropy review](../../reviews/YM4-VOL09-KL-PERIODIC-GOOD-STAR-AUDIT-20261122.md) · [exact integer ternary replay](../../tests/ym4_su2_vol09_periodic_good_star.py) · [HBP](YM4-VOL09-PERIODIC-GOOD-STAR-20261122.hbp) · [PR #109](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/109).

A *constructive original Wilson step* now bounds the equilibrium Gibbs frequency of the fifteen-loop gauge-invariant bad-star event **uniformly in all periodic L^4**, L>=3. The exact theorem states `E(1-W_p)<=1/beta+[4/(3beta)]log(1536 beta^(3/2))` and `P(G_epsilon^c)<=24 E(1-W_p)/epsilon`. An exact rational upper envelope at beta=9^k is `8(35+18k)/(epsilon*9^k)`. The k=5 epsilon=1/2 ceiling is **2000/59049** and the k=8 shrinking epsilon=1/81 ceiling is **1432/531441**. A separate entropy audit checks the same 4D source normalization. The open continuation is now the **conditional physical-size cube**, gauge-invariant bad-island cluster estimates, and all-sector block coupling, followed by the VOL07 spectral-root and continuum OS/source obligations.

## November 22 — VOL08 original continuous SU2 Wilson gauge-invariant boundary acceptance

[Source-pinned VOL08 note](NOTE-YM4-VOL08-ORIGINAL-SU2-WILSON-STAR-20261122.md) · [independent continuous Haar audit](../../reviews/YM4-VOL08-HAAR-BY-PARTS-INDEPENDENT-AUDIT-20261122.md) · [integer Q8 noncommutative gauge checker](../../tests/ym4_su2_vol08_wilson_star.py) · [HBP source receipt](YM4-VOL08-WILSON-STAR-20261122.hbp) · [draft PR #108](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/108).

**Constructive input:** the original SU2 six-staple Haar tilt and gauge-invariant 15-loop good-star conditions give exact local plaquette concentration at weak bare coupling. At beta=81, epsilon=1/81, the conditional bad-plaquette probability is <=401/8640 and the six-plaquette union <=401/1440. **Adversarial boundary:** two realizable original Wilson exteriors differing in precisely one original link shift the same gauge-invariant plaquette's conditional law from tilt 2beta to Haar; its total variation is >=29/36 at beta=81 and tends to one along beta=k². This establishes that a uniform worst-case original one-link **total-variation** mixing coefficient is unsuitable along weak-coupling tuning. The coefficient is distinct from separately specified gauge-fixed Kantorovich metrics.

**VOL09 target:** quantitatively control the probability or weighted influence of **bad gauge-invariant physical-size blocks** under original conditional SU2 Gibbs laws, retain Gauss sectors, and use VOL07's proven conditional spectral-root passage. The external [one-cube v7](https://hexagonmath.org/2610.00341v7) is a relevant attributed route; its gauge and action normalization must be matched. Physical-size block influence, positive continuum Wilson source, OS reconstruction and all eleven continuum proof gates remain **OPEN**.

## November 22 — VOL07 one-cube physical-scale acceptance and linked theorem inputs

The [VOL07 conditional mathematical note](NOTE-YM4-VOL07-PHYSICAL-BLOCK-GAP-CRITERION-20261122.md), [SHA receipt](YM4-VOL07-PHYSICAL-BLOCK-RATE-20261122.hbp), [exact integer rate controls](../../tests/ym4_su2_vol07_block_rate.py), and [PR #106](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/106) define a general positive-transfer spectral-root implication over blocks of b(a) lattice time steps. If *every* bounded physical Gauss-invariant slice observable has covariance C(nb) <= M_f q(a)^n, then whole-spectrum ratio <=q(a)^(1/b(a)), giving physical gap >=-log(q)/(a b). Exact ternary toy rates and a failing quadratic rate are checked without floating point. The original SU2 weak-coupling one-cube estimate remains OPEN.

The external [November 2026 one-cube paper, 2610.00341v6](https://hexagonmath.org/pdf/2610.00341v6) is an attributed mathematical reference. Its stated continuum obligations include a cube Dobrushin–Shlosman bound along the tuning, nonzero source/slice normalization and higher Schwinger-function tree controls. The external paper's finite lattice results and conditional continuum implications are distinct from a completed SU2 Yang–Mills continuum mass-gap proof. Next acceptance: source-pinned original-SU2 block measure and a finite rational influence calculation with all-center-sector witness, prior to any global or continuum promotion.

## November 22 — VOL06 full Gauss-physical strong-coupling gap candidate (external analytic signoff pending)

[Original candidate theorem](NOTE-YM4-VOL06-FULL-PHYSICAL-STRONG-COUPLING-GAP-20261122.md) · [source pin](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/105) · [HBP](YM4-VOL06-FULL-PHYSICAL-GAP-20261122.hbp) · [integer checker](../../tests/ym4_su2_vol06_full_spectrum.py).

New bridge: the Rebeschini–van Handel linkwise Dobrushin covariance inequality for bounded arbitrary gauge-invariant spatial-slice observables, combined with the original positive spatial-symmetric Wilson transfer, extends the **candidate** 18 beta Wilson-visible support from VOL05 to every nonvacuum physical eigenvector. The vacuum eigenfunction is continuous strictly positive, each nonzero transfer eigenfunction continuous, and its ratio to the vacuum a bounded slice observable. The covariance time moment then equals the eigenvalue ratio raised to n. Taking n-th roots eliminates the L-dependent finite support prefactor. At beta=1/1000 this predicts an all-sector physical transfer eigenvalue ratio <=9/500 for every L>=3, in lattice-time units.

**Independent mathematical audit:** [source-linked proof reconstruction](../../reviews/YM4-VOL06-INDEPENDENT-ANALYTIC-AUDIT-20261122.md) checks the complete TV/tilt/transfer/spectral-root chain under the named published theorems. **Acceptance boundary:** CONDITIONAL, with external peer review and formalization outstanding of the exact cited comparison theorem, normalization of the time-slice transfer and reflection-positivity construction, positivity improvement and insertion of general spatial-slice observables. The integer checker tests discrete 4D incidence, separation and a negative-control spectral ratio; it cannot independently establish those analytic premises. VOL04 fourth-order coefficient 7/48 and VOL05 local Wilson variance >0 remain separate complementary inputs. The original eleven continuum obligations and beta(a)->infinity scaling stay OPEN; no 4D continuum mass gap is claimed.


## November 22 — VOL05 strong-coupling original SU2 all-volume local Wilson spectral support

**Analytic certificate:** [VOL05 proof note](NOTE-YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122.md), [frozen rational HBP](YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122.hbp), [independent 4D link-geometry/negative controls](../../tests/ym4_su2_vol05_wilson_spectral_support.py). At every finite spatial L and strong beta<1/18, genuine original SU2 Dobrushin connected-correlation decay and the positive original Wilson transfer imply a Wilson-visible transfer ratio <=18beta. The exact single-link SU2 Haar conditional density bound gives total centered Wilson spectral weight >=(1−12beta)/4. At beta=1/1000, ratio <=9/500 and total weight >=247/1000, uniformly in L.

**Theorem dependencies:** [YM4-04B original local connected-correlation certificate](../NOTE-YM4-04B-LOCAL-CLUSTER-20261107.md) uses a named published Rebeschini–van Handel Dobrushin comparison theorem. The positive SU2 Wilson physical temporal transfer supplies the nonnegative spectral measure. Those steps are stated in full in VOL05 and remain attributed mathematical prerequisites rather than claims of new Lean formalization.

**Acceptance scope:** fixed strong bare coupling, **center-neutral local Wilson-visible spectral support and its summed weight**. The full first physical excitation, uniform weak-coupling/renormalization bridge and 4D continuum Yang–Mills mass gap are OPEN. VOL04's full fourth-order physical coefficient norm 7/48 and the volume-robust Wilson-support result are independent complementary research tracks.

## November 22 — VOL04 complete physical fourth-order coefficient and next uniform-volume gate

**Exact original continuous-SU2 fourth coefficient:** [complete derivation](NOTE-YM4-VOL04-COMPLETE-FOURTH-SCHUR-20261122.md), [HBP physical source receipt](YM4-VOL04-COMPLETE-FOURTH-SCHUR-20261122.hbp), [independent exhaustive quartic parity receipt](YM4-VOL04-INDEPENDENT-QUARTIC-PARITY-20261122.hbp) and [original code](../../tests/ym4_su2_vol04_full_fourth_schur.py). For every fixed L>=3, genuine-vacuum-normalized plaquette-band transfer has coefficient **Q4=23I/384+(A_cube+A_edge)/256** and **||Q4||=7/48 independently of spatial volume**. Both the six-face cube Haar contribution and complete leading S6 electric tail are included. The extensive all-pair vacuum contributions cancel exactly.

**Independent falsifier:** all 3,240 unordered L3 plaquette pairs and all four L4/L5 geometric classes satisfy the classified fourth-order parity-word count: 12N−16 disconnected repeated-face words plus 24 per common cube. The L-independent coefficient norm is genuine, while the remaining **O_L(beta5)** Taylor error is still volume-dependent.

**Next mathematical acceptance:** derive a uniform volume independent connected high-order Schur/polymer remainder at common positive beta, preserving all center sectors, physical Gauss constraints and the infinite-spin tail. Certify a vacuum-to-band/connected-Wilson correlation gap instead of assuming a single momentum eigenmode has L-independent spacing and local spectral weight. The original eleven 4D continuum acceptance gates remain OPEN.

## November 22, 2026 — VOL03 cube Haar and pinned Navier formalization interfaces

**Additional exact local bound:** every plaquette is contained in two elementary cubes and has exactly ten other faces in those cube boundaries. Thus the isolated raw cube-only fourth-order matrix is 10-regular with exact operator norm **5/128 uniformly for L>=3**. This does not yet bound the complete physical fourth-order Feshbach operator.

**Original SU2 exact local certificate:** [full mathematical note](NOTE-YM4-VOL03-CUBE-HAAR-NAVIER-CERTIFICATE-20261122.md), [frozen HBP](YM4-VOL03-CUBE-HAAR-TREE-20261122.hbp), [integer-only source](../../tests/ym4_su2_vol03_cube_haar_cell_tree.py). The six-face genuine Haar integral is 1/16 and one selected raw fourth-order normalized-Wilson cube term is 1/256. Physical vacuum-subtracted Schur terms and volume-uniform spectral estimates remain OPEN.

**Attribution and methodological links:** [Navier upstream README](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/README.md), [Lean proof organization](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/README.md), [cell-layer statement interface](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/CellLayerChallenge.lean), [cell-form predicates](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/Breakdown/CertCell/CellCalculusStatements.lean), [Lean theorem comparator](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/comparator-cell-layer.json), and [conditional proof assembly](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/Breakdown/Cert/Assembly.lean). These are pinned external methodology. Numerical certificate: UNAVAILABLE. 128-bit interval verification: UNAVAILABLE. Patched Lean release rebuild: NOT REPORTED.

**Next:** compute the complete connected fourth-order SU2 physical kernel, certify cell lower bounds and cross-cell couplings, then test L-independent spectral bounds. Eleven original continuum obligations remain OPEN.

# Cross-repository Certificate Match & Open-Obligation Ledger

**VOL02:** [Five-plaquette parity and fourth-order threshold](NOTE-YM4-VOL02-THIRD-MAGNETIC-SELECTION-20261122.md) follows the first- and second-order VOL01 scalar results. It proves the third-order single-plaquette-band matrix vanishes for every L>=3 and identifies fourth order as the first possible nonscalar coefficient. Hosted replay is archived independently; the volume-uniform mass gap remains OPEN.

## November 22, 2026 — 4D atlas full original Wilson evidence reconciliation

The [machine-readable atlas](certificates.json), [exact HBP index](ATLAS-INDEX.hbp), [live 12-view clickable graph](index.html) and [four-panel overview](overview.svg) now carry **93 nodes, 504 indexed evidence resources and 94 repository PR records**. They add the complete original SU2 local Wilson WT01/WC01/WV01 and WG01–WG09 result family, three separately replayed WG09 coefficient/audit stages, all original acceptance receipts, and their dependency links. All prior 76 nodes and all eleven YM4-Q open continuum gates are preserved.

The accepted **WG09 fixed-spatial-L=2** first neutral individual eigenmode certificate holds for 0<beta<=10^-12. It pairs strict third-order order with a fourth-order full physical infinite-tail bound and true-vacuum centered Wilson squared weight >1/289. The full physical first excited state remains charged. [WG09 full proof](../NOTE-YM4-WG09-FINITE-BETA-ORDER-CERT-20261121.md), [source audit run PASS](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/44956744803), [immutable proof receipt](YM4-WG09-FULL-OPERATOR-FINITE-BETA-20261121.hbp).

Next result [YM4-VOL01](NOTE-YM4-VOL01-VOLUME-SLOPE-OBSTRUCTION-20261122.md): for every spatial L>=3, distinct plaquettes share at most one link, so the four-fundamental neutral **single-plaquette** band has zero first magnetic variation. This documents the geometric barrier to transferring the special L2 six-block mechanism unchanged. Next acceptance target: exact third-order connected SU2 plaquette matrix elements with a volume-uniform cluster-resolvent bound; 4D continuum Yang-Mills existence and mass gap remain OPEN.


## WG09 first center-neutral physical Wilson eigenmode ordered — 21 November 2026

**Accepted internally checked exact finite-L theorem:** [full-operator remainder and independent audit](../NOTE-YM4-WG09-FINITE-BETA-ORDER-CERT-20261121.md) · [hosted audit PASS](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/44956744803) · [SHA-256 full-operator HBP](YM4-WG09-FULL-OPERATOR-FINITE-BETA-20261121.hbp).

Original continuous SU2, original 24-link 3D spatial slice, Gauss projection, all 24 spatial plaquettes and all higher Peter–Weyl representations. Independent Haar and Schur source calculations reproduce WG09's third-order symmetry splitting. The complete vacuum, 12 spin-one and full higher-spin complement are bounded at fourth order. The resulting true physical first **center-neutral** excited eigenvector is the fully spatial-symmetric WG08 Wilson-coupled mode for (0<\beta\le10^{-12}), with original physical spectral spacing (>e^{-24\beta}\kappa_1^4(21/320)\beta^3) to the next neutral level and true-vacuum local Wilson squared weight (>1/289). The first full physical excited level remains center-charged with zero local contractible Wilson overlap.

**Acceptance boundary:** exact arithmetic and hosted source checks passed for the fixed L=2 strong-coupling theorem; external peer review remains a separate step. Q05 first-neutral Wilson weight advances to a concrete individually ordered physical eigenmode at this fixed lattice/coupling. The original eleven large-volume, weak-coupling, continuum and physical-spacing obligations remain OPEN.


**Round-two extension (November 21, 2026):** [Nine additional exact source/DOI matches and the new spectral-window dual](EXTERNAL-SEARCH-ROUND2-20261121.md) are connected directly to the existing eleven OPEN gates. The 4D graph now has **22 externally attributed candidate nodes** and [YM4-SW01](NOTE-SPECTRAL-WINDOW-DUAL-20261121.md) for exact low-energy Wilson spectral-window bounds. The strong-coupling U(n), 3D U(1), O(N)/RG and generic spectral methods remain scoped as written in their original proofs.



**Date:** 2026-11-21. **Project:** original four-dimensional continuous SU(2) Wilson lattice, positive OS transfer, physical gauge projection and physically normalized spectral quantities. The source files listed below are *pointers* to other authors' original work; no external result is rebranded as an internally proved continuum certificate.

## Matching standard: when an existing certificate can be reused

An external candidate becomes an accepted mathematical input only after recording and checking:

1. **Model identity:** continuous SU(2) (or explicitly proved compact-group extension), lattice dimension, periodic/open boundary, plaquette action, link and time conventions.
2. **Physical space and observables:** exact gauge projector/Gauss law, Wilson normalized trace, spatial-slice source, vacuum and time normalization.
3. **Proof form and assumptions:** unconditional finite lemma versus conditional implication, Lean kernel replay versus paper argument versus float experiment; exact rational/interval receipt where claimed.
4. **Scale of conclusion:** one link, one cube, finite lattice, infinite volume, physical spacing or continuum; theorems are carried only across *proved* maps.
5. **Provenance:** immutable source SHA, exact toolchain inputs, license and the verification result or explicit HOLD.

These checks implement the same independent provenance principle as the finite S₃ certificate atlas.

## Original SU2 symmetry-selected individual physical Wilson eigenvector — 21 November 2026

**[YM4-WG08 exact full interacting original SU2 rank-one symmetry eigenvector](../NOTE-YM4-WG08-SYMMETRIC-WILSON-EIGENMODE-20261121.md)** · [prediction frozen before source](PREDICT-YM4-WG08-SYMMETRIC-WILSON-EIGENMODE-20261121.hbp) · [canonical hosted HBP](YM4-WG08-HOSTED-SYMMETRIC-RANKONE-RECEIPT-20261121.hbp) · [SHA-verified acceptance](YM4-WG08-ACCEPTANCE-20261121.hbp).

The original continuous-SU2 full physical Wilson transfer at spatial L=2 commutes with the original finite **48-element spatial symmetry group** of eight translations and six coordinate permutations. In the original WG06 42-dimensional neutral spin-network basis, that group permutes all 42 basis functions and preserves the first magnetic adjacency; its six positive-slope \(K_{4,2}\) blocks form **one transitive orbit**. The electric six-slope cluster's fully symmetric space has exact rank one. The exact original local Wilson halftrace has symmetry-averaged positive-slope squared weight **1/192**, certified by the integer plaquette sum \(\sum_{p,q}(A^2)_{pq}=192\) and the 24-plaquette orbit, each plaquette reached twice among 48 group operations.

WG07's **actual full interacting physical rank-six neutral projector** is invariant under those original Wilson symmetries and lies within operator-norm distance \(23250\beta\) of the electric six-slope projector. For 0<β≤1/1000000 this distance is below one, preserving the invariant subspace rank: the **actual full SU2 physical six-state neutral cluster has exactly one fully spatial-symmetric rank-one invariant eigenspace**. As it commutes with the physical transfer, this yields a genuinely **individual symmetry-resolved physical transfer eigenvector** among neutral indices 2–7. The true interacting-vacuum centered local Wilson source has squared overlap **strictly >1/289** with that **identified single eigenvector**, combining the exact 1/192 electric source with the WG07 projector and WG05 vacuum errors.

**Q05 advancement:** an individually identified symmetry-resolved original continuous SU2 physical eigenvector now has certified positive local Wilson spectral weight at fixed spatial size and small coupling. The order of that eigenvalue against the remaining five actual neutral cluster levels remains OPEN, so **first individual neutral eigenlevel** acceptance is still pending. The full physical first nonvacuum excitation remains center charged and local-Wilson-decoupled by WG03. All eleven larger-volume/continuum obligations preserve their existing scope.

**Next:** compute the 6×6 symmetry-resolved effective second-order SU2 magnetic/Feshbach coefficient matrix using the true 24-point fourth-Haar rule from WG07, determine the invariant rank-one mode's ordering, and certify the first neutral physical excitation's Wilson weight if its spectral ordering closes.

## Original continuous-SU2 full physical six-mode Feshbach and positive true-vacuum Wilson source — 21 November 2026

**[YM4-WG07 original physical rank-six Schur–Feshbach theorem](../NOTE-YM4-WG07-SU2-SIX-FESHBACH-20261121.md)** · [frozen prediction](PREDICT-YM4-WG07-FESHBACH-SIX-20261121.hbp) · [canonical hosted HBP](YM4-WG07-HOSTED-SIX-FESHBACH-RECEIPT-20261121.hbp) · [SHA-backed acceptance](YM4-WG07-ACCEPTANCE-20261121.hbp).

The previous WG06 original continuous-SU2 electric 42×42 magnetic Gram has a sixfold positive first magnetic slope. WG07 transfers that perturbative evidence to an **actual isolated rank-six spectral projector of the complete interacting, Gauss-projected physical SU2 Wilson transfer** on the original periodic spatial L=2 lattice, for **all 0<β≤1/10000**. It uses the original 24-plaquette magnetic Wilson multiplier and all 24 temporal SU2 Haar convolution links. In the isospectral positive transfer \(J=K^{1/2}e^{\beta V}K^{1/2}\), exact magnetic Taylor and *both* full vacuum and full infinite-dimensional neutral electric tail Schur bounds give an effective 42×42 remainder **strictly below \(1500\beta^2t\)**, smaller than the first magnetic slope threshold gap \(t\beta/6\). A signed inertia count isolates precisely **six interacting neutral physical eigenvalues, neutral indices 2–7**, with their true physical spectral projector carried by the polar unitary to the original transfer.

**Positive source weight in the true interacting six-mode cluster:** for **all 0<β≤1/1000000**, the projector-angle bound \(\|\Pi_6-P_+\|\le23250\beta\), true original centered-vacuum source distance \(\|u-W\|\le148\beta\), and WG06's exact first-slope source projection \(\|P_+W\|^2=1/32\) prove the original physical squared Wilson weight **\(\|\Pi_6u\|^2>9/400\)**. At least **one genuine SU2 physical eigenvector** in the six-state neutral cluster has squared local Wilson overlap **>3/800**. The first individual leading neutral eigenlevel's source amplitude remains OPEN; the WG03 first full physical level is still charged and Wilson-decoupled at this small coupling.

**New exact Haar source primitive:** a uniform 24-Hurwitz-quaternion design reproduces every degree-four coordinate moment of *continuous SU2 Haar*, including \(E[q_0^4]=1/8\) and \(E[q_0^2q_1^2]=1/24\), with the original plaquette \(\langle\chi_1,W_p^2\chi_1\rangle=1/2\). The Q8 fourth-order negative control is rejected. The full explicitly enumerated 42×42 magnetic second derivative can now be constructed if needed to resolve residual individual-mode splitting.

**Q05 queue:** first full physical excited level Wilson weight is zero by WG03; a true six-dimensional *leading neutral* interacting spectral cluster now has positive local Wilson weight with exact rational bounds at the stated small coupling. The first **individual center-neutral eigenlevel** Wilson weight and larger-volume/weak-coupling/continuum gap obligations retain OPEN status. All eleven original continuum obligation identifiers remain in place.

## Original SU(2) source-sensitive magnetic 42×42 Gram and quantitative Wilson moments — 21 November 2026

**[YM4-WG06 original continuous-SU2 first magnetic 42×42 Gram](../NOTE-YM4-WG06-FIRST-MAGNETIC-42GRAM-20261121.md)** · [pre-code freeze](PREDICT-YM4-WG06-42GRAM-MAGNETIC-SLOPE-20261121.hbp) · [original HBP](YM4-WG06-HOSTED-42GRAM-RECEIPT-20261121.hbp) · [SHA-pinned acceptance](YM4-WG06-ACCEPTANCE-20261121.hbp).

WG04's original physical SU2 neutral electric rank42 spin-network basis (24 plaquette traces and 18 double winding products) has exact normalized Haar Gram **G42=I**. The derivative of the original complete magnetic Wilson multiplier B(β)=exp(−24β)exp(βΣ W_p), after subtracting its common scalar −24I shift and compression to the electric 42-band, has **48 exact off-diagonal SU2 Haar matrix elements, each +1/8**. The exact integration uses quaternion degree-two coordinates, for which an eight-point Q8 cubature reproduces the genuine continuous SU2 normalized Haar moments **exactly**. The **physical link fields remain continuous SU2**. The integer rescaling A=8M obeys A³=8A, trace A²=96, and decomposes into **six K4,2 components and six isolates**. Its positive, zero and negative relative magnetic first-slope multiplicities are **6,30,6**, respectively; original local plaquette W has electric first-order positive-slope six-dimensional squared projection **1/32**. The first-order sixfold degeneracy is a separate perturbative object; the *true interacting full transfer* finite-β top-six projector awaits complementary Feshbach/resolvent bounds.

Combining WG05's original **true physical interacting vacuum-centered local Wilson band weight >1/5** with WG04's isolated physical band eigenvalue lower bound >β⁴/500 and the original transfer vacuum λ0≤1 proves a new **strict quantitative original normalized Wilson moment lower certificate** for the same full original SU2 operator throughout **0<β≤1/10000**:

    C2 > β^8/1250000,
    C4 > β^16/312500000000.

These close the prior lower-bound-zero rows of WG01 *at the stated couplings* without claiming an individual first-neutral eigenvalue weight. The first full physical excited level remains center charged and Wilson-decoupled by WG03; original WG06 identifies a candidate **positive six-state first magnetic-slope cluster** and mathematically positive Wilson moments, while the actual first-neutral eigenspace and the continuum mass-gap/volume scaling remain OPEN.

## Original SU(2) Wilson positive true-vacuum neutral 42-band spectral weight — 21 November 2026

**[YM4-WG05 original interacting physical Wilson positive 42-band source](../NOTE-YM4-WG05-POSITIVE-42BAND-WILSON-WEIGHT-20261121.md)** · [prediction-first HBP](PREDICT-YM4-WG05-WILSON-42BAND-POSITIVE-20261121.hbp) · [hosted byte-identical source](YM4-WG05-HOSTED-WILSON-WEIGHT-RECEIPT-20261121.hbp) · [SHA-pinned acceptance](YM4-WG05-ACCEPTANCE-20261121.hbp).

The full original continuous-SU2 **3+1D Wilson physical transfer** at fixed spatial L=2, with all 24 magnetic spatial plaquettes, all 24 normalized temporal Wilson convolution factors and complete Gauss projection, now has a rigorous **positive source-sensitive spectral weight** in the 42-dimensional *interacting* center-neutral physical eigenspace already isolated by WG04. A new original-vacuum rank-one transfer decomposition and strict L² perturbation bound control the true normalized positive Wilson vacuum Ω and centered local contractible plaquette source u=(W−<Ω,WΩ>)Ω. Combining its exact electric-band Rayleigh lower with WG04's full-interaction rank42 band/tail separation gives an **unconditional exact rational physical Wilson-band weight >1/5 for all 0<β≤1/10000**. The independently hosted rational producer yields stronger weight lower bounds >0.216614782357 at β=1/10000 and >0.246642122314 at β=1/100000.

**Individual physical source mode existence:** since the actual interacting center-neutral isolated band has exact rank 42, at least one *genuine original SU2 physical transfer eigenvector* in that band has squared Wilson overlap **>1/210** throughout the stated interval (stronger >1/200 and >1/175 at the two benchmark couplings). The first full physical excited eigenspace remains **center-charged with local Wilson weight zero**, by WG03. An individual **first center-neutral Wilson-visible eigenprojection** and its positive overlap have **not** been isolated; Q05's all-coupling/full-continuum objective remains PARTIAL.

**Next acceptance:** compute source-adapted 42×42 original gauge spin-network transfer/Gram with an exact Feshbach complement bounding all non-band states, then isolate at least a smaller leading center-neutral eigenspace and preserve a certified part of the >1/5 Wilson weight. Weak-coupling/volume-uniform continuum mass gap and all original eleven obligations remain OPEN.

## Original SU(2) full physical 42-dimensional neutral Wilson spectral band — 21 November 2026

**[YM4-WG04 full-original interacting SU2 neutral rank42 physical band](../NOTE-YM4-WG04-NEUTRAL-42-WILSON-BAND-20261121.md)** · [frozen predictions](PREDICT-YM4-WG04-NEUTRAL-42-BAND-20261121.hbp) · [exact HBP](YM4-WG04-HOSTED-42BAND-RECEIPT-20261121.hbp) · [SHA-pinned acceptance](YM4-WG04-ACCEPTANCE-20261121.hbp).

The source-authenticated original 2³ spatial SU2 link graph has 24 positive links; out of 10,626 four-link subsets, **42 exactly gauge-invariant center-neutral four-fundamental supports** are identified, comprising **24 fundamental spatial plaquette Wilson loops plus 18 products of two distinct winding loops in the same direction**. They have unique singlet intertwiners and constitute the complete **neutral electric K eigenband** at eigenvalue κ₁⁴; the normalized local Wilson halftrace belongs exactly to this electric subspace. The all-representation neutral electric complement is certified at most β⁴/[576(1−β²/4)²] and includes every two-link higher-spin network and all states with five or more occupied links. No arbitrary Fourier cutoff is used.

The original **24-spatial-magnetic-plaquette B multiplier** and full SU2 Gauss projection preserve center charge. Positive-operator min–max therefore proves that the **original complete physical transfer** has a genuine interacting spectral projector of rank **42**, with every one of its neutral eigenvalues **>β⁴/500** and every further neutral nonvacuum eigenvalue **<β⁴/550** throughout 0<β≤1/100. Counting its vacuum as the first neutral eigenvalue, the band is **neutral indices 2 through 43** and the remaining tail begins at index **44**. The normalized transfer / vacuum and Wilson-source amplitude remain separate recorded obligations.

**Q05 advancement:** an original physical rank-42 neutral eigenspace is now isolated with certified complement, and the actual local Wilson source is an explicit electric band trial vector. The follow-on **YM4-WG05** physical source calculation now certifies full-interaction Wilson-band weight >1/5 at 0<β≤1/10000; the individual **first neutral** eigenlevel projector weight remains OPEN. WG03's full first excited physical eigenspace is already charged and local-Wilson-decoupled in the accepted small-beta interval. This is a fixed-L, original SU2 theorem and preserves the full eleven continuum-obligation scopes.

## Original continuous-SU(2) first physical excited level centre ordering — 21 November 2026

**[YM4-WG03 full original SU2 Wilson first-level physical min–max theorem](../NOTE-YM4-WG03-FIRST-SU2-CENTER-CHARGED-ENERGY-ORDER-20261121.md)** · [frozen source predictions](PREDICT-YM4-WG03-FIRST-EXCITED-CENTER-ORDER-20261121.hbp) · [canonical hosted first-level HBP](YM4-WG03-HOSTED-FIRST-CENTER-ORDER-RECEIPT-20261121.hbp) · [SHA acceptance](YM4-WG03-ACCEPTANCE-20261121.hbp).

**Original fixed-L spectral conclusion:** on the 2³ periodic spatial lattice with the full original continuous-SU2 physical Gauss-projected Wilson transfer, **for all 0<β≤1/100** the first nonvacuum eigenvalue belongs to a **charged spatial centre sector**. The source-specific proof uses the original full 24-link Peter–Weyl Wilson temporal convolution; the exact 276-pair graph classification (12 Gauss-admissible fundamental two-link pairs, all centre charged); an all-representation Haar-character estimate; and the complete 24-spatial-magnetic-plaquette min–max comparison.

The rigorous uniform fixed-L estimates are

    charged nonvacuum physical eigenvalue > 13 beta² / 625
    second neutral-sector physical eigenvalue < beta³ / 27.

Their charged-to-neutral separation exceeds 56 for every accepted coupling. The original positive simple vacuum is centre-neutral, and WG02 proves the centered *local contractible* Wilson source is also centre-neutral. Thus its **complete first physical nonvacuum eigenspace Wilson spectral weight equals exactly zero** in that fixed-L small-beta regime, including degeneracies among charged sectors. This refines WG01's previous generic moment-only HOLD with an independent **physical sector-ordering theorem**.

**Queue impact:** Q05 gains an accepted **first physical state individual/degenerate-projector zero-weight theorem** for the original SU2 model at L=2 and β≤1/100. The **first Wilson-visible centre-neutral level, positive source overlap, useful larger-beta/larger-volume physical eigenprojector and continuum tuning** remain OPEN; Q05's broader original target remains therefore PARTIAL. The new proof is a full continuous-SU2 fixed-spatial-lattice result, independently of the finite S3 source. Q07–Q10's large-volume/weak-coupling continuum and positive physical mass-gap obligations remain OPEN, and the complete original eleven-continuum-obligation set retains its scope.

**Next evidence producer:** build a centre-neutral physically gauge-invariant sparse Wilson-network trial family and exact Gram/residual Schur–Feshbach isolation, then compare its leading eigenvalue to the proved charged first level. Use a source-sensitive positive lower connected moment to identify the *first Wilson-visible* excitation; do not equate that with the already isolated charged-first full physical excitation.

## Internal original SU(2) eight centre-flux physical projectors — 21 November 2026

**[YM4-WG02 exact continuous-SU(2) centre-sector physical projector theorem](../NOTE-YM4-WG02-SU2-CENTER-FLUX-WILSON-PROJECTORS-20261121.md)** · [original frozen predictions](PREDICT-YM4-WG02-SU2-CENTER-SECTORS-20261121.hbp) · [canonical independent HBP](YM4-WG02-HOSTED-CENTER-SECTOR-RECEIPT-20261121.hbp) · [acceptance/sha provenance](YM4-WG02-ACCEPTANCE-20261121.hbp).

The full original SU(2) Wilson action on periodic spatial L=2 carries three mutually commuting spatial electric-centre involutions. Their eight exact orthogonal self-adjoint projectors sum to the identity on the *physical Gauss-invariant Hilbert space*, and **all eight sectors are nonzero**, witnessed by the original gauge-invariant Wilson loops winding the three spatial torus directions and their products. Each transformation commutes with the original 24-spatial-link Wilson temporal convolution, local continuous-SU2 Gauss averaging, the full 24-magnetic-plaquette multiplier and the positive transfer operator. A source-authenticated verifier checks all 480 original 4D plaquettes, all 320 link candidates and rational noncommuting SU2 gauge configurations, together with the exact integer group-algebra projectors.

**New source-sensitive Q05 acceptance:** the normalized original local *contractible* Wilson plaquette source, including the true centered source vector after removing its vacuum expectation, belongs entirely to centre-charge (+++). Its overlap with any physical eigenstate in the other seven charge sectors is exactly **zero**, at each fixed β>0. The follow-on WG03 original full-transfer min–max theorem now orders the first physical nonvacuum eigenspace **charged** at L=2 and 0<β≤1/100, so local contractible Wilson overlap with the full first physical level is exactly zero there; sector ordering at other couplings and spatial volumes remains **OPEN**. The first charged eigenspace, if it is the lowest nonvacuum level, has exactly zero local Wilson weight; establishing a positive first-state overlap requires isolation of a neutral first physical eigenspace and its source amplitude.

**Research route:** combine the WG01 quantitative even-time physical Wilson Gram with WG02's symmetry projection, construct the full centre-neutral original SU2 Wilson-network transfer and a certified Schur/Feshbach complement, and compare it to charged-sector first energy bounds. This reduces the relevant spectral search by exact symmetry rather than an unproved finite-group map. The eight centre-charge sectors here are different from the finite S3 model's eight-flat-sector construction. The weak-coupling, larger-volume and physical continuum gap requirements remain OPEN.

## Internal first-Wilson-state physical projector/Gram gate — 21 November 2026

[**YM4-WG01 original full-SU(2) physical Wilson even-time Gram**](../NOTE-YM4-WG01-FIRST-WILSON-GRAM-PROJECTOR-20261121.md) · [prediction before source](PREDICT-YM4-WG01-FIRST-WILSON-PROJECTOR-20261121.hbp) · [exact hosted receipt](YM4-WG01-HOSTED-GRAM-RECEIPT-20261121.hbp) · [SHA-backed acceptance and HOLD](YM4-WG01-ACCEPTANCE-20261121.hbp).

**Accepted at the original fixed spatial volume:** the exact physical gauge-projected Wilson positive spectral measure satisfies C0*C4−C2²≥0 and C4≤(24β)^4 C0. At β=1/10000, the new conservative certified C4 cap is 8295202979139/10^24; at β=1/100000 it is 829440077/10^24. The exact source-derived caps are slightly stronger and are recorded in the HBP receipt. Original Wilson excitation spectral weight is strictly positive on some nonvacuum physical modes because the full transfer is injective and the accepted vacuum C0>0.

**State-isolation falsifier:** two exact positive spectral measures with the same excited eigenratios, same C0,C2,C4 and satisfying the complete WV01 moment/trace/eigenratio enclosures have *different first-eigenstate Wilson overlaps*, 0 and 21/4000. Therefore even exact knowledge of these three moments, together with the existing global excited-mode bound, cannot identify a first-state overlap. A separately verified rank-one spectral projector, complement bound and positive source moment lower bound are required; the conditional exact isolated-first dual algebra is checked on an independent fixture with lower bound 1/20. The **original first physical excited Wilson weight remains HOLD**. This is a productive source-sensitive Q05 falsification gate, while all full continuum Q01–Q11 obligations retain their original scope.

**Next task:** construct a genuine gauge-invariant Wilson-network source trial/Gram and full first-mode physical Schur/Feshbach complement isolation, preferably starting at a tractable strong-coupling L=2 and proceeding to volume/coupling-uniform certificates. Bounds in the current two small-beta examples are upper-only for C2/C4 and therefore require independent numerical lower-moment input for a first-projector positivity certificate.

## Internal original 4D physical-vacuum Wilson C0/C2/C4 — 21 November 2026

**[YM4-WV01 physical Gauss-projected Wilson transfer/trace](../NOTE-YM4-WV01-WILSON-PHYSICAL-VACUUM-TRACE-20261121.md)** · [Prediction frozen before code](PREDICT-YM4-WV01-WILSON-VACUUM-TRACE-20261121.hbp) · [SHA-frozen hosted vacuum receipt](YM4-WV01-HOSTED-VACUUM-RECEIPT-20261121.hbp) · [Acceptance and source scope](YM4-WV01-ACCEPTANCE-20261121.hbp).

This is a genuinely **original full 3+1D SU(2) Wilson physical-transfer, Gauss-projected, fixed-spatial-lattice vacuum source** certificate, built from YM4-02c/02d, the Wilson/Haar character ratio WT01 and the complete interacting 480-plaquette WC01 finite-periodic Euclidean Wilson source. The periodic-to-vacuum bridge controls every excited physical transfer eigenmode via the full Hilbert–Schmidt trace. It includes 24 spatial links, 24 spatial magnetic plaquettes, the continuous SU(2) local gauge projector and all timelike plaquette factors, at fixed L=2. A positive spectral measure gives vacuum Wilson C2,C4 lower bounds zero, while the full-action WC01 enclosures and the new explicit trace tail give exact rational physical-vacuum C0,C2,C4 bounds at β=1/10000 and β=1/100000.

The new trace certificate bounds |C_T(4)−C_vac(4)| below 10^-12 and 10^-17 respectively, with even smaller time-zero corrections. The source's normalized physical spectral gap at fixed β is already guaranteed by YM4-02d; first individual Wilson-excited-state overlap is **OPEN** and no physical continuum uniformity follows from this fixed-L calculation.

**Queue impact:** YM4-Q04 now has an **accepted small-beta original 4D fixed-L vacuum C0,C2,C4 exact-rational benchmark** and quantitative thermal-to-vacuum source transport. The original broader requirement of *usable Wilson couplings and spatial volumes*, efficient relative physical character/network truncation, an independent first-state projector and the continuum scale family are still **OPEN**. Q05 (first physical Wilson excited weight) and Q07–Q10 (weak-coupling volume-uniform continuum and mass gap) are **OPEN**. This certificate uses no finite-S3 source-to-SU2 physical transport and preserves all eleven original continuum-obligation identifiers.

## Internal original full-4D Wilson cylinder C0/C2/C4 — 21 November 2026

**[YM4-WC01 original complete Wilson 4D cylinder](../NOTE-YM4-WC01-ORIGINAL-4D-WILSON-CYLINDER-20261121.md)** · [Original prediction freeze](PREDICT-YM4-WC01-4D-WILSON-CYLINDER-20261121.hbp) · [Exact hosted frame receipt](YM4-WC01-HOSTED-RECEIPT-20261121.hbp) · [SHA-pinned acceptance](YM4-WC01-ACCEPTANCE-20261121.hbp).

This is an internally hosted exact-rational, 480-plaquette **continuous-SU(2) original 4D Wilson-action finite Euclidean cylinder** certificate, extending the source scope of earlier one-link WT01. All 240 spatial and 240 timelike plaquettes on the periodic 2³×10 torus are present. Haar/centre parity, actual SU(2) gauge covariance, the first three full-action Taylor coefficients and an explicit bounded remainder give strict enclosed finite-periodic connected source correlations C_T(0), C_T(2), C_T(4), at Wilson beta=1/10000 and 1/100000. The connected order-beta² term cancels under correct one-point subtraction. The hosted verifier additionally checks independent entire-lattice incidence and adversarial missing-time, orientation and duplicated-plaquette source variants.

**Queue impact:** YM4-Q04 gains an independently checkable **original full-interacting finite-periodic Wilson source** at a fixed nonzero coupling with exact rational finite-time C0/C2/C4 bounds. This is stronger model alignment than the preceding one-link WT01. The later YM4-WV01 physical-transfer trace calculation now supplies that finite-T-to-vacuum error bound at the two small beta values and L=2. The original broader Q04 practical coupling/volume benchmark remains OPEN. YM4-Q01–Q03 and Q05–Q11 also remain OPEN at their own prescribed 4D/continuum acceptance scopes. No cross-repository finite-S3 spectral-number transport has been used.

**Follow-on producer (completed at fixed L and small beta):** YM4-WV01 bounded the trace/T=10 to vacuum limit using the YM4-02c physical Wilson transfer, YM4-02d finite-scale spectral ratio and a complete physical-transfer Hilbert–Schmidt/trace envelope. Require exact positive normalization and volume/coupling parameters. The bound must compare the same observable and time convention and must quantify any magnetic/spatial potential multipliers, rather than importing single-link spectra as the entire multi-link theory.

## Internal original-SU(2) Wilson local-transfer acceptance — 21 November 2026

[YM4-SU2-WT01 exact Wilson local transfer](../NOTE-YM4-SU2-WILSON-LOCAL-TRANSFER-20261121.md) has a committed [pre-implementation prediction](PREDICT-YM4-WILSON-SU2-LOCAL-TRANSFER-20261121.hbp), [hosted independent exact acceptance](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/44917457160) and [cryptographic receipt pointer](YM4-WT01-ACCEPTANCE-20261121.hbp). It derives the *Wilson-action*, rather than ad hoc, one-link continuous-SU(2) Haar-convolution transfer, with conjugation-Gauss projection on the one-link spatial circle. It certifies exact rational \(I_2/I_1\) and Wilson \(C_0,C_2,C_4\) enclosures at \(\beta=1,4\), each with a uniform single-kernel character tail below \(10^{-12}\). A separate original 4D six-aligned-staple conditional one-link Haar expectation matches its coupling normalization at local \(\beta=1/6,2/3\).

**Queue impact:** YM4-Q02 gains an accepted *single-link* character-coefficient and tail benchmark; YM4-Q03 gains a checked conjugation/Gauss projector for that minimal spatial circle; YM4-Q04 gains actual Wilson moments **in the minimal Wilson one-link model**. The subsequent original 4D WC01/WV01 sources now include all spatial magnetic plaquettes and the complete Gauss-projected transfer at L=2 with certified small-beta vacuum moments; the full interacting large-volume character/network construction and useful-coupling Q02/Q03/Q04 target remain **OPEN**. Q05–Q11 remain OPEN. The certificate is scoped to a local exact calculation and supplies no nonperturbative all-volume continuum gap.

## Explicit OPEN certificate queue

| ID | Needed certificate | Existing source investigated | Match verdict / acceptance gate |
|---|---|---|---|
| YM4-Q01 | Practical **gauge-invariant character/spin-network sparse evaluator** with exact algebra and Gauss-law basis | Anaxia's [character-basis exploratory calculation](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/scripts/check_isotropic_plaquette.py) | **Optional route since Dec 5 (not required by MG).** **PARTIAL / LEAD**: numerical one-plaquette class model; original interacting 4D physical tensor basis and exact source operator remain OPEN |
| YM4-Q02 | **Exact SU(2) Haar/recoupling coefficients** (integer/rational or certified algebraic), source moments and tail | 4D [existing Haar lemma](../LEMMA-0002-HAAR-MOMENTS.md), [Peter–Weyl bounds](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/79) (draft PR #79, not on `main`), Anaxia [Lean one-cube](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/YangMills/OneCube/LemmaW.lean) | **Optional route since Dec 5 (not required by MG).** **PARTIAL**: low-degree Haar / conditional representation identities available; general physical Wilson-network sparse production OPEN |
| YM4-Q03 | Exact **Gauss-law projection / forest-gauge comparison** between source basis and original physical Wilson transfer | Anaxia [GaugeFix Lean](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/YangMills/StrongCoupling/GaugeFix.lean) and [independent verification](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/VERIFICATION.md) | **Optional route since Dec 5 (not required by MG).** **FOUND finite/conditional**; requires map from forest-gauge/single cube to periodic 4D spatial-slice physical Hilbert space |
| YM4-Q04 | Certified **original 4D Wilson Gram and normalized transfer moments** at usable beta and volumes | Internal PR #78–#80, original [transfer theorem](../LEMMA-0004-REFLECTION-TRANSFER.md), new [WV01 exact fixed-L vacuum moment acceptance](YM4-WV01-ACCEPTANCE-20261121.hbp) | **Optional route since Dec 5 (not required by MG).** **PARTIAL / FIXED-L ACCEPTED:** actual original SU2 physical-vacuum C0,C2,C4 intervals at beta=1/10000,1/100000 on L=2, with full Gauss/magnetic source and thermal trace error; usable larger beta/volumes, residual spectral projector and independent first-level weight OPEN |
| YM4-Q05 | Actual **first excited physical Wilson spectral weight**, isolated and certified | [WG08 original SU2 rank-one symmetry-selected interacting eigenmode Wilson weight >1/289](YM4-WG08-ACCEPTANCE-20261121.hbp), [WG07 actual physical six-mode Feshbach Wilson weight >9/400](YM4-WG07-ACCEPTANCE-20261121.hbp), [WG06 original magnetic 42Gram](YM4-WG06-ACCEPTANCE-20261121.hbp), [WG03 charged-first full physical Wilson weight zero](YM4-WG03-ACCEPTANCE-20261121.hbp) | **Optional route since Dec 5 (not required by MG).** **PARTIAL / INDIVIDUAL PHYSICAL EIGENVECTOR IDENTIFIED:** actual continuous SU2 fixed-L six-neutral-mode cluster contains an exact rank-one fully spatial-symmetric physical transfer eigenvector with true centered local Wilson squared weight >1/289 for β≤1/1000000. Its energy ordering against the remaining five neutral levels and larger-volume/weak-coupling/continuum first-level extension remain OPEN |
| YM4-Q06 | **Relative**, usable beta/volume character truncation and sparse physically normalized projector error | Internal PR #79–#80 and external [one-cube character inputs](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/YangMills/OneCube/Constants.lean) | **Optional route since Dec 5 (not required by MG).** **PARTIAL**: exact existence/error cutoff at fixed finite beta, but rank enormous; efficient relative certificate OPEN |
| YM4-Q07 | **Volume-uniform** mixing/physical energy gap along beta(a), large volumes | Anaxia [forest-gauge / Dobrushin finite strong-coupling certificates](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/YangMills/StrongCoupling/GaugeFix.lean); [published 2026 lattice theorem](https://hexagonmath.org/2610.00341v4) | **FOUND strong-coupling scope**; finite bare-beta ceiling does not establish weak-coupling continuum trajectory |
| YM4-Q08 | A **one physical-size cube** or multiscale RG contraction held *uniformly along tuning* | [Anaxia one-cube conditional theorem](https://hexagonmath.org/2610.00341v4) and [first scale certificates](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/YangMills/StrongCoupling/CubeOpen.lean) | **CONDITIONAL/OPEN**: paper explicitly says one-cube estimate along the whole continuum tuning remains OPEN |
| YM4-Q09 | Verified **UV continuum, nontriviality and OS/Wightman reconstruction** without assuming desired gap | [Formalized construction from certified assumptions](https://hexagonmath.org/2611.00492v1), [source repository](https://github.com/yang-mills-group/YM), and Balaban RG literature | **EXTERNAL import since Dec 5**: the working group's [assessment](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/README.md) states existence of a Wightman QFT as a scaling limit of 4D Wilson lattice gauge theory for every simple compact group, without uniqueness or mass gap. The theorem-specification match to the original SU(2) Wilson target (EXT-OPENAI-VERIFY) is not done here. The Hexagon 2611.00492 construction from 16 external assumptions remains a separate conditional source |
| YM4-Q10 | **Uniform physical exponential clustering** / positive continuum **full-spectrum mass gap** | [Conditional MG uniform-rate theorem](https://hexagonmath.org/2611.00492v1), [Clay problem status](https://www.claymath.org/millennium-problems/) | **OPEN — the MG target since Dec 5**: uniform exponential clustering along the tuned Wilson sequence, uniform in spacing and volume; the existence import does not address it, and no source-verified accepted full result was found |
| YM4-Q11 | **Source-to-source certificate transport** between finite S₃, original continuous SU(2), and external forest gauge | [finite atlas](https://raw.githack.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/main/docs/certificate-atlas/atlas-current-20261120.html), original [4D conditional bridge](../NOTE-YM4-07C-WILSON-SOURCE-PROJECTION-BRIDGE-20261120.md) | **RETIRED Dec 5**: even with a proved intertwiner, the 07C transfer gives only conditional spectral visibility of one finite source, which implies no continuum gap; not used by the MG target |

## Existing certificates that we can use now

### 1. Anaxia 4Y-M: exact finite-gauge and one-cube verification references

- **Verified as a public source:** [Lean gauge fixing](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/YangMills/StrongCoupling/GaugeFix.lean), [Lemma W](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/YangMills/OneCube/LemmaW.lean), [exact rational line-field certificate producer](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/julia/onecube/be_certificates.jl), [independent verification report](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/VERIFICATION.md). The linked repository is MIT-licensed; preserve its attribution and theorem scope.
- **Reuse:** explicit lattice incidence/four-dimensional graph topology controls; exact rational constants, coefficient normalization, and independent gauge-fixing checks. A small exact rational source-envelope from their [single-cube certificate script](https://github.com/anaxia-research/4Y-M/blob/df315270aafd456068783359cf0d07e6f3d76de8/scripts/single_cube_constants.py) is suitable for a checker-to-checker replay, *with the finite-constants-only scope*.
- **Not automatically promoted:** floating-point character plots and sample eigenvalues, finite-strong-coupling bulk gap as continuum proof, one-cube conditional hypothesis without verification along the entire weak-coupling tuning.

### 2. Independent Lean construction with certified assumptions

- [November 2026 formal construction and validation report](https://hexagonmath.org/2611.00492v1) and [source repository](https://github.com/yang-mills-group/YM).
- **Reusable now:** theorem statement and proof *conditional on its sixteen registered analytic inputs*, checker/toolchain provenance, and the crucial **countermodel** showing the inputs allow an OS theory with no mass gap.
- **Required before importing into an SU(2) proof:** match all RG/UV/PH/AN/Y/B/C assumptions to our original Wilson action and actual verified inputs. The paper says the complete mass gap is equivalent to an additional uniform exponential rate (MG), still OPEN.

### 3. Finite S₃ companion Atlas

- [Original finite first-Wilson certificate](https://github.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/blob/main/docs/certificate-atlas/WILSON-FORMAL-ACCEPTANCE-20261120.md) and [live 3D graph](https://raw.githack.com/JesseBrown1980/Finite-universe-Yang-mills-existence-and-mass-gap-using-HEB-C/main/docs/certificate-atlas/atlas-current-20261120.html).
- **Reusable now:** SHA/HBP freeze, independent Feshbach Schur–Gram certificate architecture, original-source raw dual verifier methods, and fail-closed proof-object schema.
- The finite `3×4 S₃,r=9` physical Wilson first-weight theorem is **about finite S₃**, and the atlas correctly keeps it separate from the continuous SU(2) physical mass-gap requirement.

### 4. Other public proof candidates

A search located several 2026 works claiming stronger continuum results (published papers, Zenodo and preprints). These are **research leads**, not accepted imports. To upgrade any to a proof input, require an openly inspectable certificate or complete original derivation, verify all renormalization hypotheses and observables, and obtain independent reproduction. The Clay Mathematics Institute continues to list the full continuum Yang–Mills mass gap as unsolved.

## Prioritized producer order

**First:** use Anaxia finite exact lattice incidence and SU(2) one-cube identities as independent unit tests for our sparse transfer code; preserve the original continuous SU(2) Wilson transfer and our integer-only proof receipt. **Second:** compute a real normalized Wilson Gram and two-step/four-step transfer moment at a tractable spatial size with certified representation tails. **Third:** isolate the actual first Wilson-excited state and source spectral weight in that same physical sector. **Fourth:** tackle cross-volume weak-coupling and physical-size cube RG estimates, connecting to the externally formalized conditional OS construction.

Each subgate on the 3D graph points here, to its parent obligation and to candidate outside sources. **Import status at this checkpoint: mathematical references and exact finite constants available; the continuum mass-gap certificate remains OPEN.**


## November 21 external certificate verification expansion — 11 additional sources

Each source below was checked against an existing public GitHub repository or scholarly article on November 21, 2026. The graph now links each source as an attributed **CANDIDATE** node, with its precise proof tier and an arrow to the relevant RED OPEN acceptance gate. Existing atlas entries for the first Anaxia/Lean references remain unchanged.

| Graph ID | Source and pinned evidence | Direct use now | Still required before the 4D gate passes |
|---|---|---|---|
| **EXT-OPENAI-LEAN** | [OpenAI Wilson construction](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/README.md) | Compare the existing Lean construction's Wilson scaling-limit claims with our 4D OS/Wightman target, and check its exact theorem quantifiers | Theorem specification equivalence, actual original SU2 Wilson family and physical spectral gap; mass gap is outside its submitted conclusion |
| **EXT-OPENAI-VERIFY** | [VerifyJoint kernel replay](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/VerifyJoint.lean) | Independent challenge/solution type comparison and axiom/source-hash verification design; published log reports 100,168 reachable declarations | Reproduce pinned Lean 4/Mathlib toolchain, statement identity and external assumptions in our research target |
| **EXT-INFORMAL** | [Armstrong's 32-unit dependency graph](https://github.com/scottnarmstrong/yang-mills-informalization/blob/86d5be312abafa24eef6d92c90ed0e7599a17c0c/outline/units.md) | Route cross-collection dependencies and avoid reconstructing the formal proof's layout by hand | Human outline is explanatory, not independent kernel verification; connect each unit to the underlying formal theorem |
| **EXT-OS-LEAN** | [Xi Yin revised OS package](https://github.com/xiyin137/OSreconstruction/blob/cf0904e34a7c146a9f312f601e3707dca4a87697/os-reconstruction/README.md) | Formal OS-to-Wightman reconstruction interface for a completed set of Schwinger functions | Establish every OS axiom, growth condition and spectral-support requirement for our interacting 4D SU2 Wilson continuum sequence; use **subDir=os-reconstruction** and revised specification |
| **EXT-GFF** | [Douglas dimension-generic free-field OS](https://github.com/mrdouglasny/OSforGFF/blob/fef84a82937dfd2bb7f672108a72da329d3ef0fd/README.md) | Independent reflection-positivity and free-field baseline; test whether a continuum proof actually establishes **interactions** | Gaussian free fields do not establish non-Abelian Yang–Mills dynamics or its unique vacuum |
| **EXT-BALABAN** | [Armstrong O(N) RG formalization status](https://github.com/scottnarmstrong/balaban-lean/blob/493e9eb97292ebf6070c1c217a09bcf1adc23857/docs/PROGRESS.md) | Reuse mathematically analogous block/forest/polymer proof interfaces | It targets **O(N) spins**, not SU2 gauge transport, and its two main theorems remain unproved; requires an original gauge-covariant, weak-coupling RG theorem |
| **EXT-JACOBIAN** | [Jacobian exact quaternion plaquette code](https://github.com/morluto/jacobian/blob/f693b76a600f8ee0d95a4e429a53bb576e9aeac1/benchmarks/datasets/conjecture-probes-v1/yang-mills-gauge-invariance-certificate/solution/solve.py) | **Integrated** clean-room rational SU2 four-link gauge/holonomy checker (see [exact algebra note](EXACT-SU2-WILSON-ALGEBRA.md)) | Extend to general 4D gauge-invariant character-sparse basis and actual Gibbs transfer moments; Jacobian issue #1866 is closed, but this fixture proves only finite lattice algebra |
| **EXT-LOOP** | [Kazakov–Zheng, arXiv:2404.16925](https://arxiv.org/abs/2404.16925) | **Integrated** exact normalized SU2 trace closure \(a(U)a(V)=[a(UV)+a(UV^{-1})]/2\); aligns source polynomials across Wilson loops | Infinite loop-family closure truncation error, physical reflection-positive transfer, and independent *exact* dual certificates for any SDP spectral exclusion |
| **EXT-STATEMENT** | [Lean Millennium Yang–Mills statement warning](https://github.com/lean-dojo/LeanMillenniumPrizeProblems/blob/603053dc267cf3efe422f438eb78098c0ececd6/Problems/YangMills/Millennium.lean) | Add negative controls against a decoupled Hamiltonian, missing curvature bracket, toy model or vacuous nontriviality | Yang–Mills prize statement is marked **statement_incomplete** in source; no automatic target or solution import |
| **EXT-CFT-DUAL** | [Langhoff CFT dual certificate architecture](https://github.com/Kevin-Langhoff/cft-gap/blob/30c5483861be8dc71b37e22e79325c6bc9a3572e/dual/README.md) | Separate heuristic primal spectral search from certified dual infeasibility and exact postchecks | It bounds **2D CFT** spectra and uses high-precision SDP; 4D SU2 physical Hamiltonian, moment matrix and exact dual error still need construction |
| **EXT-ANAXIA-D4** | [Anaxia companion certificate scope](https://github.com/anaxia-research/anaxia-certificates/blob/1c49a75d8d45a6499e3a71e78655e2f4d4d8f280/PROOF-SCOPE.md) | Reuse exact rational/Lean provenance and fail-closed certificate schema | Its D4 root/packing polynomial claims are unrelated to Wilson gauge theory; **not** a source of 4D mass-gap estimates |

### Mathematically executable integration already added

The atlas's pure-integer checker now independently performs (1) the Anaxia finite rational one-cube constant controls, (2) **four-link SU2 rational unit-quaternion gauge conjugacy** and (3) the **exact Kazakov–Zheng normalized Wilson-trace product identity**, including a wrong-orientation rejection. Their original repositories are linked but not executed or silently trusted. This gives a real algebraic bridge for **YM4-Q02**, while the full sparse physical-character evaluator and first Wilson spectral weight remain **OPEN**.

### Highest-value source ordering

1. **Jacobian plus Kazakov–Zheng** for exact Wilson-source algebra and gauge-transport tests (local algebraic integration performed).
2. **October Wilson Lean construction plus its verifier and Armstrong's dependency map** for the 4D existence/OS statement, with mass gap still independent.
3. **Xi Yin OS reconstruction**, with the revised growth/spectral condition, to cross-check continuum OS assumptions.
4. **LeanMillenniumPrizeProblems** anti-vacuity checks and **CFT dual exclusion architecture** for future physical spectral-weight certification.
5. **Balaban O(N)** as an RG design reference; the actual weak-SU2 gauge polymer and uniform physical size cube remain mathematical research obligations.

All source nodes are shown with **gold candidate rings**, visually distinct from red OPEN gates and blue draft-checked internal results. The atlas never represents a found repository as a solved missing certificate merely by topic similarity.

