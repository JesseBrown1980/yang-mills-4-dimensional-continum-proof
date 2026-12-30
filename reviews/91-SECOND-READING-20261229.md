# Second reading of Review 91 (YM4-BOX-R91, 13/20 ≤ β ≤ 17/25)

> **How this reading was made.** The repository owner asked on 29 December 2026 for one separate agent for each of Reviews 88, 90, 91 and 93. Each agent got a clean copy of commit `a7fe433c`, not the author's working
> files, and was asked to try to break the proof with its own derivations and its own programs. It is the same kind of model as the author. The text below is its report, unchanged. Its programs use floating point and
> stay outside the repository. The repairs it asks for are carried out in the [note](../docs/certificate-atlas/NOTE-YM4-BOX-R91-20261224.md), section 8.

**1. Who reads.** I am an AI of the same kind as the author. This is not an external review and not a human review. Shared blind spots are possible.

Read: the note, `reach91.py`, `recon91.py`, the replay test, the targets file, and the notes and programs of Reviews 82, 85, 88 and 90 as far as Review 91 uses them. Repository state: main, a7fe433c. Nothing in the repository was changed.

## 2. Verdict

**Correct after listed repairs.** The repairs are in the text only. One short argument is missing in section 4 (G1), and three quoted figures or descriptions are wrong or not labelled correctly (F1 to F3). No program, no certified number and no claimed range changes.

**The verdict is conditional.** It holds if these statements are right. Other readers examine them.

| From | Statement used by Review 91 | Used where |
|---|---|---|
| Review 88, section 2 | Lemma A, all six cases, with the two-dimensional values m, N, L (also for crossing lines) | Block_j for j = 0 to 3; the weight y₁; the remainder of the plaquette insertion |
| Review 88, section 2 | List of the 54 states; the diagonal elements by χ₁² = 1 + χ₂ and χ₂² = 1 + χ₂ + χ₄; the lines against kinked loops | Block_j, y₁ |
| Review 88, section 3 | Lemma B on the 2² and the 2³ slice, and its proof (Review 91 extends the proof) | k_j, k₀, k_e |
| Review 88, section 4 | W₀, w₁, w₂ of the 2³ torus at β and at 2β; the bounds of y₁, y₂, y₃; the sharper remainder in the lower bound for the torus (4,2,2,2) | v, M₀, the doubling step |
| Review 90, section 3 | Lemma C (lower bound for the torus (4,4,2,2)), with p_a > 0 and p_b > 0 | the second doubling |

Review 88's own bound of x is **not** used. Lemma C is essential: without it my calculation passes 0.0408 just above β = 0.67.

Review 91 uses Reviews 88 and 90 above the ranges where those notes ran them (0.65 and 0.66). This is allowed. Their side conditions are tested by the programs in every cell. I tested them again at four cells (section 5, last table).

## 3. Coverage

| Item | Mark |
|---|---|
| Lemma D: A_j = 2A_{j+1} − ⟨(E F_j)²⟩ + R_j, and the sum with 16, 8, 4, 2, 1 | derived again, agrees |
| The averages over twists match from one level to the next | derived again, agrees |
| Leading order 128 − 16 − 16 − 16 − 16 = 64 cubes | derived again, agrees |
| A₄ from above; C and C₁ as sums; only six faces with E = 4 | derived again, agrees |
| Lower bounds B₃, B₂, B₁, B₀ | derived again, agrees |
| R_j ≤ u⁸·Block_j + min(2u⁶M_jk_j, 2n_ju¹⁰M_j + u⁶M_jk_j) | derived again, agrees |
| n_j = 492, 328, 172, 24; states 54, 36, 20, 6; plaquettes 24, 16, 10, 6; links 24, 20, 16, 12 | derived again, agrees (enumerated) |
| No neutral state below E = 4 and none with E = 5, on all four slices | derived again, agrees (enumerated) |
| Lemma A of Review 88, all six cases | derived again, agrees |
| Lemma A on partly open slices, d periodic and d open, all charges | derived again, agrees |
| Diagonal elements on partly open slices | derived again, agrees; the text lacks an argument (G1) |
| M₁, M₂, M₃ and the powers 24, 16, 10, 6 of z(2β)/z(β)² | derived again, agrees; short gap in the text for M₁ (G2) |
| Lemma B with open directions; H(a,b); the powers 24 − 4j and 2^{3−j} | derived again, agrees |
| Series for H(a,b), its moments, its tail | derived again, agrees |
| Tails of the tube, the cube, the cube with one face | derived again, agrees |
| Rounding directions, cell ends, cover of [13/20, 17/25] in `reach91.py` | derived again, agrees |
| x, y₁, y₂, y₃, both lower bounds, the 4⁴ box, exp e(2) in all 30 cells of both programs | own program, agrees (numerically) |
| Doubling step as used here (Review 82, section 7) | derived again, agrees |
| Review 82, section 8: the rounds and the factor 11/5 | own program, agrees |
| Review 82, Lemmas 1 to 3 | proofs read; checked numerically only (random attack) |
| Bounds y₁, y₂, y₃ and W₀, w₁, w₂ of Review 88 | main terms derived again; the counts 64, 80, 288 read only |
| Lemma C of Review 90 | formula programmed on its own; proof read only |
| Lower bound of the 4⁴ torus (Review 85) | formula programmed on its own; proof read only |
| Sections 1 and 7: "0.002 in β", "0.70", "0.9", "1.3" | read only |

## 4. Findings

### F1. A quoted upper bound is too small (section 5)
- **Place.** "`reach91.py` gives 0.006873 on its last cell."
- **What is wrong.** The receipt gives 6886540·10⁻⁹ on the last cell [4350, 4352]/6400. That is 0.006887.
- **How I know.** Replay of the program and my own program both give 0.0068865. The value 0.006873 belongs to the narrower cell [4351, 4352]/6400, which the program does not run.
- **Not new.** Review 117 already recorded this point. The note itself was not corrected.
- **Effect.** None on the result. The program uses the correct larger value.
- **Repair.** Write 0.006887. Certain.

### F2. The 24,579 comparisons are mostly not on partly open slices (section 6)
- **Place.** "Matrix elements on the partly open slices, Z₂, exact, all twists: 24,579 comparisons."
- **What is wrong.** The number contains the closed slice. For one activity there are 7224 elements on the closed slice and 812 + 136 + 21 = 969 on the partly open ones. The sum is 8193, and 3 · 8193 = 24,579. So only 2907 comparisons test the new statement.
- **How I know.** My own exact program finds the same total. The composition follows from the counts of states and twists. I infer that the author counted the same way, because the total agrees exactly.
- **Effect.** None on the result. The evidence for the new step is smaller than the text says. All 2907 comparisons hold.
- **Repair.** "24,579 comparisons on the closed and the partly open slices, 2907 of them on the partly open ones."

### F3. The table "At β = 13/20" does not show values at 13/20 (section 5)
- **What is wrong.** At the point β = 13/20 the program gives x ≤ 0.004958 and, for the old bound, 0.005600. The table has 0.00498 and 0.00561. My value for the cell [4158, 4160]/6400 is 0.004977, so 0.00498 probably comes from a narrow cell. The sampled number 0.00433 is log(1 + x), not x (Review 88 labels it as a logarithm).
- **Effect.** None. Both quoted bounds are larger than the true program values, so they are valid.
- **Repair.** Give the cell, or use 0.00496 and 0.00560.

### Gaps in the text; the result is still right

**G1. The constant part of the diagonal elements (section 4, Block_j).** Review 88 bounds the constant part of ⟨s|F|s⟩ by v = W₀ + 3w₁ + 4w₂. That is a bound of E F on the *closed* slice. Section 4 speaks only about the terms of Lemma A. It does not say why E F_j ≤ v on the partly open slices. The program uses v for all four slices. *Repair, one line:* twists do not increase E F_j, and for a periodic direction as time Tr((FK)²) ≥ Σₛκₛ⟨s|F|1⟩² = ⟨1|FKF|1⟩, so opening a direction does not increase the untwisted mean. Hence E F_j ≤ E F₀ ≤ v. Leading-order values at 17/25: 1.0053, 1.0019, 1.0002, 1.0001 against v = 1.0076.

**G2. M₁ for the twisted slice (section 4).** The formula ends with u⁶(ef₂ − 1). With the twist, E F₂ = E₀ − E₁ can be below 1, so the step "minus the constant part is at least 1" fails there. Review 85 had to close the same gap for its slab. *Repair:* the twisted mean is at most the untwisted one, and there (E₀ + E₁)² ≥ 1.

**G3. Removed plaquettes in N and L (section 4).** The text says that the coefficients are replaced by those of the constant 1. In N and L the weight is f², whose constant coefficient is z(2β)/z(β)². One needs z(2β) ≥ z(β)². It is true, because E f² ≥ (E f)² = 1. One clause is enough.

### Remarks, not errors
- "It enters e(2) about sixteen times" is the leading order. At the certified values the derivative of the bound is 19.3 (β = 0.675) and 19.6 (β = 0.68).
- With exact numbers the second round stops at n = 123. The program says 124, because it rounds its starting radius up. Both are right.
- `reach91.py` and `recon91.py` use the same inequalities. Their agreement cannot show a wrong inequality. That part rests on the derivation.
- The threshold test alone does not detect lost terms. If all R_j are dropped (a false bound), the bound of exp e(2) − 1 falls to 0.0128 and the test passes.

## 5. My own computations

All are floating point except the Z₂ model. They support the reading. They are not a proof.

**Replay.** Both receipts are byte-identical. The hosted test gives its frozen output byte for byte.

**The whole chain, own code.** The two-dimensional sums use quadrature over the class angle, not character algebra.

| Quantity | Mine | Claimed |
|---|---|---|
| Largest exp e(2) − 1, `reach91`, first part | 0.036430158 | 0.036431 |
| the same, second part | 0.041589845 | 0.041590 |
| Largest, `recon91` cells, first part | 0.036239207 | 0.036227491 |
| the same, second part | 0.040718356 | 0.040701468 |
| x at β = 17/25 | 0.006859234 | 0.006859235 (`recon91`) |
| R₀ to R₃ at 17/25 | 7.3720·10⁻⁴, 1.4437·10⁻⁴, 3.937·10⁻⁵, 7.980·10⁻⁶ | 7.37203·10⁻⁴, 1.44367·10⁻⁴, 3.9370·10⁻⁵, 7.981·10⁻⁶ |
| Rounds | 63 and 123 (124 with the program's start value) | 63 and 124 |

I compared x, upper, lower and exp e(2) in all 15 cells of `reach91.py` by program: 60 printed values, no difference. The `recon91` maxima are slightly smaller than mine because that program has sharper kinked-loop sums (Review 88 says so).

**Exact Z₂ gauge theory, own code, activities 1/20, 4/25, 1/4.**
- Lemma D holds exactly at all four levels. A₁, A₂, A₃ are equal on two different routes.
- Each R_j is positive and below its bound. The closest case is 99.5 % of the bound (R₃ at activity 1/20). At activity 1/4, R₀ = 8.85·10⁻⁴ against 2.71·10⁻³.
- 24,579 matrix elements: none above the bound. Without the remainder of Lemma A 13,830 are above it, so the test is sensitive.
- With the wrong weights 8, 8, 8, 8 the sum formula fails.

**SU(2) sampling at β = 17/25, the largest coupling.** These tests could have contradicted a bound.

| Quantity | Sampled | Bound |
|---|---|---|
| 7817 matrix elements ⟨s\|F_j\|t⟩, j = 0 to 3, one twist of each class | none above; the closest is 10.8 standard errors below | Lemma A |
| Block₀, worst twist class | 66.3 | 180.0 |
| Block₁, worst of both twists | 41.8 | 83.8 |
| Block₂ | 22.5 | 28.3 |
| Block₃ | 7.07 | 8.09 |
| R₀ | (3.4 ± 0.1)·10⁻⁵ | 7.4·10⁻⁴ |
| R₁ | (2.2 ± 0.1)·10⁻⁵ | 1.4·10⁻⁴ |
| R₂ | (1.25 ± 0.09)·10⁻⁵ | 3.9·10⁻⁵ |
| R₃ | (4.6 ± 0.7)·10⁻⁶ | 8.0·10⁻⁶ |
| 1 + k_j, largest of 20 fields for each j | 1.487, 1.282, 1.133, 1.021 | 1.651, 1.370, 1.174, 1.038 |
| E F₀² | 14.963 ± 0.007 | 22.415 |
| E F₁² | 5.881 ± 0.002 | 5.904 |
| H(a,b), five pairs | within 0.06 % of the series | |
| x on the 2⁴ torus | **0.00584 ± 0.00007** | **0.00686** |

- Lemma D with my sampled R_j in place of their bounds gives x ≈ 0.00578. This agrees with the direct sample. So the formula is also tested in SU(2).
- Calibration of the R_j estimator on a case with a known value: 6.24·10⁻⁴ ± 0.06·10⁻⁴ (last three runs) against 6.20·10⁻⁴. Two shorter runs before that were 1.6 standard errors low.
- The first three runs for x reached their time limit or were stopped, and gave no output. They were repeated with fewer sweeps and other seeds. No result was left out.

**Damaged ingredients at β = 17/25 (allowed 0.041644).**

| Change | exp e(2) − 1 |
|---|---|
| none | 0.036915 |
| Block_j doubled | 0.043396, refused |
| tails doubled | 0.056563, refused |
| B₀ = 1 or B₃ = 1 | 0.0665, refused |
| weights 8, 8, 8, 8 | 0.197, refused |

**How much a repair in Review 88 or 90 could cost.** At a single point the slack in log exp e(2) is 0.0038 at β = 0.675 and 0.0045 at β = 0.68. So with finer cells x may grow by about 3 %, y₁ by about 45 %, y₂ by about 90 %. With the cells as printed the slack is much smaller (0.036431 against 0.036552).

**Side conditions of the borrowed lemmas.**

| Cell | p (Review 85/88) | p_a, p_b (Review 90) | b₁ against 2u² |
|---|---|---|---|
| [4160, 4178]/6400 | 0.309 | 0.314, 0.317 | 0.526 > 0.052 |
| [4350, 4352]/6400 | 0.322 | 0.327, 0.330 | 0.528 > 0.056 |

All must be positive, and they are. aₘ ≤ uᵐ holds at β, 2β and 4β.

## 6. What I could not check

- The full proofs of Lemma C (Review 90) and of the bounds y₁, y₂, y₃ (Review 88). Others read them.
- The supremum over all fields in Lemma B. I tried 20 fields for each slice, one of them by hill climbing. The proof covers all fields.
- The two parts of the tail in R_j one by one. I tested only the whole R_j.
- The statements about reach in sections 1 and 7 (0.002, 0.70, 0.9, 1.3). The note gives no program for them. A rough check fits the first one: with y₂ = y₃ = 0 the point limit moves from about 0.6847 to about 0.688.
- The sampled value at β = 13/20. I sampled at 17/25 instead.
- That the outputs were frozen before the import in the source repository.
- My own numbers have no interval arithmetic. The certified numbers rest on the integer programs, whose rounding I read line by line.

## 7. My programs

| File | Purpose | SHA-256 |
|---|---|---|
| `own_bounds.py` | states, Lemma A, Lemma B, peeling | `0552c787652e93e8e8a23c3dcbcfca0768f28ef6afbdccac049d1b887cf0da1b` |
| `own_chain.py` | y₁ to y₃, Lemma C, doubling, box, all cells | `7e1ae2fc5d1e1a5c1a89254b283ca8db5071d9790fd4cbe2c01bc6f997f92d65` |
| `compare.py` | own cells against the replayed receipt | `0db5ecaa178367fa71cc4f92e1098083843bbb4e4fdcc78dc1d2e724e89ea4cd` |
| `own_rounds.py` | rounds, Lemmas 1 to 3 | `a6e323149e879826d2a178537185a98fa91803acad89333c7f6d6c5652f844f8` |
| `z2model.py` | exact Z₂ checks | `5217352ce752948f3486a8a727f6c6dd3bbe0817130a757b25c5680f59392ab6` |
| `mc.c` | heat bath: matrix elements, mean action | `b6cbbefb71cf1ec8130d981dec9198f83d132a9e8e21a44fc54649eb050a5ad6` |
| `mc2.c` | the same with the direct estimator of R_j | `c69759e4765fd161ebe20e19936fff0307f654d9aaaa5cf243f83dfb934df96d` |
| `elements.py` | matrix elements against bounds | `0e6367670446a86366bcf2ce4ddfd488134b86c834316594396f1b7a09abbc1a` |
| `kernel.py` | neutral kernel at 20 fields, H(a,b) | `389879e09721c20e410980b8b7b7bcada1daea9a5691e5806f0f811878fdcd24` |
| `x4d.py` | x from the 4D samples | `66af7bb42420503feb362d2f97757b93e21a36e9fd5a5d0db3299b6b71d6a772` |
| `sens.py` | E F_j², sensitivity, run without Lemma C | `1daaa06dbdb9501383069f7a8686a61db29ca09194b2848a6dbf10a8095a7f7a` |
| `texts.py` | origin of quoted numbers, damaged ingredients | `449314ca90f67e3df58b0cdaf6e6b6ad47064beb1ddc293b60d3ded5f3328d18` |
| `hypotheses.py` | low states, side conditions | `4392497423a8bdb8ea9b11aae7f1ca260f8cfe8d87ec5f54f19da4dee772baf2` |
| `probe.py` | prints intermediate values of the author's program (imports it) | `31e3a054b4dc0b26591334d64806966145f7ff1136c116fd2c659bb3c5fc533e` |
| `run4d.sh` | first 4D runs (stopped, replaced) | `f7b30c525a403b2c6a3e6de169866f3d2ab7d7061aff6f46babfb647d6610225` |
| `runr.sh` | runs for R_j | `bc5ba1f64fd2473a4e676c8df2556f1c54a8f74f7f41088fd2e02b90641e892c` |
