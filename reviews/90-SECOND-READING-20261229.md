# Second reading of YM4-BOX-R90 (transfer gap for 16/25 ≤ β ≤ 33/50)

> **How this reading was made.** The repository owner asked on 29 December 2026 for one separate agent for each of Reviews 88, 90, 91 and 93. Each agent got a clean copy of commit `a7fe433c`, not the author's working
> files, and was asked to try to break the proof with its own derivations and its own programs. It is the same kind of model as the author. The text below is its report, unchanged. Its programs use floating point and
> stay outside the repository. The repairs it asks for are carried out in the [note](../docs/certificate-atlas/NOTE-YM4-BOX-R90-20261223.md), section 8, except the optional check F5.

Date: 29 December 2026. Read at repository commit `a7fe433c`.

**1. Who read this.** I am an AI of the same kind as the author. This is not an external review and not a human review. Shared blind spots are possible.

## 2. Verdict

**Correct**, on condition that the statements of Review 88 listed below hold. I found no error in Lemma C, in the constants, in the programs or in the claimed range. The findings in section 4 are gaps in the text and dated sentences. None of them changes a number.

**Statements of Review 88 on which this verdict depends:**

| Label | Statement | Where Review 90 uses it |
|---|---|---|
| S1 | Lemma A, no plaquette contains d, c = 0, 1, 2 | Q₄, the block, M₂, the kinked loops |
| S2 | Lemma A, one plaquette contains d | the block |
| S3 | The remainder of Lemma A for one plaquette | flux-free weight of (4,2,2,2) |
| S4 | The two-dimensional values m, Nᵢ, Lᵢ, with crossing lines and tails | everything in S1 to S3 |
| S5 | The block of the 54 states, the row M₂, the split 32 + 32 of lines against kinked loops | x and y₁ |
| S6 | Lemma B on the 2³ slice and on the 2² slice | k₀ and k_e in x, y₁, y₂, y₃ and in W₀, w₁, w₂ |
| S7 | Section 4: x, y₁, y₂, y₃, ϱ, and W₀, w₁, w₂ at β and at 2β | upper bound of Z(2;4,4,4), M, and v in Lemma C |
| S8 | The changed kernel is at most b₁u away from the constant | step 3 of Lemma C |

- Lemma C itself needs only S7 (through v) and S8. I proved S8 again. With the older weights of Review 85 in v, Lemma C gives 1.0183227 instead of 1.0183249. So Lemma C hardly depends on Review 88. The box number does.
- These statements have no upper limit on β. Their numerical side conditions (b₁ is the largest entry, u ≤ 1/2 at β and 2β, the tails) are checked by the programs in every cell. So using them above 13/20 is allowed.
- For my own use I went through the proofs of S1, S2, S3, S6, S7 and S8 and found no error. That is not the review of Review 88. Another agent does that.

## 3. Coverage

| Item | Mark |
|---|---|
| Lemma C, step 1: twists, trial vector F^{1/2}, 48 plaquette states with κ = u⁴, Jensen | derived again, agrees |
| Counts 48 = 16 + 32 plaquettes, 16 and 256 cubes, weight 4u⁶ of a cube | derived again, agrees |
| "64 of 256 cubes before, all 256 now", to leading order | derived again, agrees; ratio 0.99992 at β = 0.1 |
| w for the torus (4,2,2) | derived again, agrees |
| Step 2: F̄ ≤ v and the four charge terms of v | derived again, agrees (reason missing in the text, F2) |
| Step 3: neutral part, value 2a₁(1−E₁)⁴ | derived again, agrees (reason missing in the text, F2) |
| Step 3: charged part b₁u³k²ef₂² | derived again, agrees |
| Step 4: main term (2a₁−α′)(1−E₁)³, c², d², δ², ε², the 15 patterns | derived again, agrees |
| Use of N[∅] of (4,4,2,2) in the doubling step | derived again, agrees |
| Doubling step (Review 82, section 3) | derived again, agrees |
| Exponents 256, 256, 64, 16, 4 of the lower bound of Z(4⁴) (Review 85) | derived again, agrees |
| Slab and ring (Review 85) | numbers computed again, agree; proof read only |
| Review 82: Lemma 1, and the order of the steps in one round | derived again, agrees |
| Review 82: Lemmas 2 and 3 | read, and checked numerically on 100000 random spectra, no violation |
| Rounds to n = 63 and n = 124, factor 11/5, induction by doubling | derived again, agrees (F6 on 123 and 124) |
| Census of states with E = 2 and E = 4 on the 2² and 2³ slices | derived again by enumeration, agrees |
| Statements S1, S2, S3, S6, S7, S8 of Review 88 | derived again for my own use, agrees |
| Values of S4 and S5 | computed again from the text, agree to 9 digits (kinked loops: see section 5) |
| `reach90.py`: formulas, direction of rounding, cell ends, tails, positivity checks | read line by line, agrees with the note |
| `recon90.py` | read, agrees with the note; replayed |
| Sampled values in section 5 of the note | sampled again; see F1 |
| Counts c(6), c(10), c(12) and the example 32u¹⁶ against 16u¹⁶ | derived again, agrees |
| Section 6: contents of outside papers and dates | read only, not checked |

**Rounding.** In `insertions` the main terms use lower values (`lo_mu`, `lo_nu`, `lo.u`) and the remainders use upper values. `rest` subtracts a floor from an upper bound, so it stays an upper bound. In `lo_free4`, w and the gain are rounded down and the divisors `c1.s4` and v are rounded up. All directions are right.

**Replay.** `reach90.py`, `recon90.py` and `surfaces90.py`, normal and with `-O`: all six outputs are byte-identical to the frozen receipts. All pins agree. I did not run `test_ym4_review90.py` as one job because of the time limit. I ran its Z₂ part (288 insertions, no violation, 144 violations without the twist factors) and five of its six program damages for Review 90. All five were refused with the expected message. The sixth (rate 87/100) I checked only with my own rounds: it fails at n = 99, the step that the test expects. I did not run the parts for Review 89.

## 4. Findings

No finding changes a number or the claimed range.

**F1. The sampled values are compared with a slightly different quantity.**
- Place: section 5, "Sampling".
- What: p_a and p_b bound |E Fχ₁(p)|, which is not divided by E F. The note compares them with means of χ₁(p), which are divided by F̄ = E F.
- How I know: my own normalised means at β = 0.66 are 0.32251 (short plane) and 0.32455 (long side). Scaled with u to β = 0.65 they are 0.3178 and 0.3198, the numbers of the note. I am sure.
- Effect: none on the proof. F̄ lies between 0.9977 and 1.0048 over the twists at 0.66. The correct comparison at 0.66 still holds: 0.3218 against 0.3188 and 0.3238 against 0.3216.
- Repair: multiply the means by F̄, or say that F̄ is within 0.5 % of 1.

**F2. Two steps of Lemma C have no reason in the text. Both are right.**
- Step 2, "Removing twists does not decrease a partition function". It does not follow from N[f] ≥ 0, because fluxes whose planes share no direction can be negative. Reason: Tr(C·Tⁿ) ≤ Tr(Tⁿ) removes the twists in the planes that contain one direction. Then take another direction as time.
- Step 3, ⟨1|G|1⟩ ≥ (E F₂)⁴. Reason: K1 = 1, so ⟨1|G|1⟩ = ⟨1|A⁴|1⟩ with A = K^{1/2}F₂K^{1/2} ≥ 0. Jensen's inequality for the spectral measure of A gives ⟨1|A|1⟩⁴.
- Repair: add one sentence for each.

**F3. The lemma does not say what p_a and p_b are.** The reader has to guess that |E Fχ₁(p)| ≥ p_a for the 16 plaquettes of the short plane and ≥ p_b for the 32 others, for every twist. Repair: add this sentence to the statement.

**F4. The symbols W₀, w₁, w₂ are ambiguous.** Reviews 82, 85 and 88 give three different values for them. The programs use those of Review 88. Effect: 2·10⁻⁶ in Lemma C. Repair: say "from section 4 of Review 88".

**F5. The programs do not notice a lower bound that is too good.**
- Dropping the remainder ϱ_a is accepted by `reach90.py`; the last cell then reads 0.041480 instead of 0.041521. Only the frozen receipt and the second program would show it. This is a limit of the tests, not an error of the proof.
- A cheap extra check exists. When I doubled the counts 16 and 32, the false lower bound (1.0316) passed the program's own upper bound of the same weight (about 1.0259). The bound of a non-negative weight then became negative and was squared. The program refused the cell, but only by luck.
- In all eight real cells the bounds are consistent: the smallest bound is positive, and each lower bound is below its upper bound.
- Repair (optional): require in `double` that no bound is negative.

**F6. Small remarks, no error.**
- Rounds: with the exact value of exp(408/10000) the single rounds stop at n = 123. The programs use a slightly larger upper value and stop at 124. Both are valid.
- The method has slack. My point values stay below exp(408/10000) − 1 up to β = 0.664 (0.04145 against 0.04164). The rate 90/100 would also pass for the second range (513 single rounds). These are floating-point remarks, not claims.

**F7. Dated sentences.** The note says that the checked endpoint stays at 17/50. The README of this commit says that the owner moved the checked range to 93/100 on 29 December. The list of outside claims is also older than the README. Repair: add a dated line.

## 5. My own computations (floating point, support only)

**Box number.** My program is written from the notes. It keeps class functions as values on a grid and not as character coefficients. Walk moments are integrals and not series.

| Cell (over 3200) | Lemma C − 1, mine | receipt | exp e(2) − 1, mine | receipt |
|---|---|---|---|---|
| 2048 to 2060 | 0.015293 | 0.015292 | 0.0338504 | 0.033851 |
| 2060 to 2069 (worst, first range) | 0.015832 | 0.015831 | 0.0339202 | 0.033921 |
| 2069 to 2075 | 0.016251 | 0.016251 | 0.0333563 | 0.033357 |
| 2075 to 2080 | 0.016529 | 0.016529 | 0.0337908 | 0.033791 |
| 2080 to 2092 | 0.016714 | 0.016714 | 0.0410268 | 0.041027 |
| 2092 to 2101 | 0.017293 | 0.017293 | 0.0413488 | 0.041349 |
| 2101 to 2107 | 0.017744 | 0.017744 | 0.0408738 | 0.040874 |
| 2107 to 2112 (worst, second range) | 0.018043 | 0.018042 | 0.0415213 | 0.041522 |

- Every receipt value is my value rounded in the safe direction.
- Worst cells of `recon90.py`: 0.03299074 against 0.03298997, and 0.04077055 against 0.04076955. The program is a little sharper there because it uses a better sum for the kinked loops and more states in the hypercube.
- Point β = 33/50: 0.01832487 and 0.00464872 for the new and the old weight, as in the receipt. x, y₂, y₃, Q₄, the block, M₂ and k₀ agree with `recon88.py` to 9 digits. The kink sum is 1.3554 (mine, cruder) against 1.3447.
- The point bound increases with β on 41 points of [0.64, 0.66].

**Lemma C in Z₂ gauge theory,** in the link basis, not in the chain basis of the repository test. No violation in 5 × 96 insertions at t = 0.05, 0.16, 0.25, 0.33, 0.40. At 0.40 both bounds are negative, so they say nothing there.

| t | Short plane: bound, exact minimum | Long side: bound, exact minimum |
|---|---|---|
| 0.16 | 0.15505, 0.15582 | 0.15951, 0.15981 |
| 0.25 | 0.22337, 0.23384 | 0.24295, 0.24851 |
| 0.33 | 0.21367, 0.29276 | 0.26336, 0.32489 |

The bounds w and v hold at all five values. The whole reduction one dimension lower, for the torus (4,4,2), also holds against the exact flux-free weight: 5.3696·10⁻⁴ ≤ 5.4461·10⁻⁴ at t = 0.16 and 0.13638 ≤ 0.16149 at t = 0.40.

**SU(2) sampling at β = 33/50,** which could have contradicted the bounds. 57 050 000 sweeps in 22 runs. All 22 are complete. One link is integrated exactly in each estimate. The logarithms come from two values of β and a two-point rule. The error bars are statistical only.

| Quantity | Sampled | Bound |
|---|---|---|
| E Fχ₁(p), short plane, smallest of 8 twists | 0.3218 ± 0.0002 | ≥ 0.3188 |
| E Fχ₁(p), long side, smallest of 8 twists | 0.3238 ± 0.0002 | ≥ 0.3216 |
| F̄ over the 8 twists, largest | 1.0048 ± 0.0004 | ≤ 1.0051 |
| log flux-free weight (4,2,2) | 0.00127 ± 0.00005 | ≥ 0.00116 |
| **log flux-free weight (4,4,2,2)** | **0.01857 ± 0.00034** | **≥ 0.01816** |
| log flux-free weight (4,2,2,2) | 0.00943 ± 0.00026 | ≥ 0.00880 |
| log flux-free weight (2,2,2,2) | 0.00488 ± 0.00011 | ≤ 0.00626 |
| One plane of flux on 2⁴ | 0.0024 ± 0.0003 | ≤ 0.0043 |
| log Z(4;4,4,4) | 0.0728 ± 0.0015 | ≥ 0.0700 |
| log Z(2;4,4,4) | 0.0387 ± 0.0008 | ≤ 0.0536 |
| e(2) | 0.005 ± 0.002 | ≤ 0.0373 |

The bound of Lemma C is only 1.2 standard errors below the sampled value. The sampling agrees with it but does not test it sharply. The leading term 1024u⁶ is 0.01857.

**Rounds.** Start radii 0.0182822 and 0.0208309. Rate 87/100 fails at n = 99, as in the repository test.

**Surfaces.** I counted sets of up to four unit cubes and took boundaries. This gives c(6) = 4, c(10) = 60, c(12) = 320, and 79 cubes that share a link with one cube. All agree. I stopped at four cubes, so my count alone is a lower bound for c(12). It equals the full search of the note.

**Census.** 2² slice: 10 neutral, 4 for one direction, 12 for two. 2³ slice: 54, 16, 32 and 0. These agree with the numbers behind 84, 16, 80 and 492, 64, 288.

**How much the new bound matters at 33/50.** With the old weight, exp e(2) − 1 would be 0.0502 and the cell would fail. A value of Lemma C as low as 1.0130 would still pass at that point. So a small error in Lemma C would not break the range.

## 6. What I could not check

- The statements of Review 88 as a whole. I list what I need from them in section 2.
- The outside papers, their dates and the audit that section 6 of the note describes. I made no web search.
- That the programs are byte-identical to the source repository named in the note. I checked only the pins inside this repository.
- The proofs of Lemmas 2 and 3 of Review 82 and of the slab bound of Review 85 line by line. They already had a second reader.
- The test file as one job, and its parts for Review 89.
- An exact test of Lemma C in a non-abelian group. I replaced it by SU(2) sampling.

## 7. My programs

| Program | What it does | SHA-256 |
|---|---|---|
| `box_own.py` | box number from the notes, points and cells of `reach90.py` | `508b7558b83210fcc85afb6f86b6ded04fbdcce4f267c6618a70e1619a394e34` |
| `box_cells2.py` | cells of `recon90.py`, scan in β | `190a04f33b676d7a12c7d269de3c53762630eaa847d8a48cbd20e17e63dd6fae` |
| `extra_own.py` | share of each ingredient at 33/50 | `4ef4acf0d9d14adc48cd3565cb56863d59e12dfc0eef6575d12e82f599d7bbb4` |
| `nonneg.py` | consistency of lower and upper bounds in the eight cells | `6f9e718baf047b585855407ce7bd241ab7898d66172c2f365fa96dcefe22d5f3` |
| `consist.py` | the same at the point 33/50 | `1f32dc2b606316000d9647d116dfe5cfa0d7e67992077519abee48a57d5e491e` |
| `odd.py` | reaction to a false lower bound | `eb4d9b37fcd449837da64ca9a03a9a8a37f1d5fce50d1aca132223ec64dc4248` |
| `z2_own.py` | exact Z₂ checks | `93e4b68fd6fc0aefd48445c93b0acd1e3da1d746335ce648cf534b58ab6b06d7` |
| `mc_own.c` | SU(2) sampler | `b6d9a713749d01b7de071f24d4655aa1edca45ca40ea855934936afcef7e8dce` |
| `mc_read.py` | reads the sampler logs | `94afb382a69c54115564a051f854bd7b1f08de043e48644dbc065f05ecf368ce` |
| `rounds_own.py` | rounds, random spectra, census, small β | `5cfe2c7236105cb871f7af5597d6878a257ffc051ca2e103989375e07c2e7d63` |
| `surf_own.py` | counts of closed surfaces | `0cb612fda9f484a7accdc992f27b0bd2c0d64bc5911852c4a8efed4e348ac478` |
| `cmp_recon.py` | intermediate values of `recon88.py` | `da9dbbf8c66d88cb545f86c5c92f943129d97387988495b28e606904656ed1fc` |
| `controls.py` | damages of the repository test and four of my own | `73903ae6c20f4d71ac33bc667c0c8e41ff3f45822fad082978b121a39c244cce` |
| `controls2.py` | damages that make the bound too good | `10aa4d66522347ac3842b85a5f513628ce07fba6ecfd4052f77ac4211a992fb3` |
