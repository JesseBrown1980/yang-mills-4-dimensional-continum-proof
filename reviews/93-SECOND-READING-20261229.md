# Second reading of YM4-BOX-R93 (17/25 ≤ β ≤ 59/80)

> **How this reading was made.** The repository owner asked on 29 December 2026 for one separate agent for each of Reviews 88, 90, 91 and 93. Each agent got a clean copy of commit `a7fe433c`, not the author's working
> files, and was asked to try to break the proof with its own derivations and its own programs. It is the same kind of model as the author. The text below is its report, unchanged. Its programs use floating point and
> stay outside the repository. The repairs it asks for are carried out in the [note](../docs/certificate-atlas/NOTE-YM4-BOX-R93-20261224.md), section 9.

Date: 29 December 2026. Read at commit a7fe433c.

## 1. Who read this

I am an AI of the same kind as the author. This is not an external review and not a human review. Shared blind spots are possible.

## 2. Verdict

**Correct.** I found no error that changes a number, a cell or the claimed range. I found gaps in the text (F1 to F5). In each case the result is right, and I give the missing step. The repairs are to the text only. No program needs a change.

The verdict holds only if these borrowed statements hold. I checked that Review 93 uses them correctly and under their hypotheses. I did not review those notes as a whole.

| Review | Statements used |
|---|---|
| 88 | Lemma A (bounds of single matrix elements, with one steep plaquette and with the sharper neutral form), used in the block L×L, in the lines-with-lines sum, in lines with kinked loops, and in the remainder of the plaquette insertion. The two-dimensional sums over regions. Lemma B (kernel of one charge sector) on the 2³ slice at β and on the 2² slice at 2β. The split of the weights W₀, w₁, w₂ of the 2³ torus at β and 2β. The old bounds of y₁, y₂, y₃, which are used only as a second choice in a minimum |
| 90 | Lemma C (flux-free weight of the torus (4,4,2,2) from below). Its conditions p_a, p_b > 0 are tested by the program in every cell |
| 91 | Lemma D (peeling). The upper bound of A₄. The lower bounds B₀ to B₃. The bounds of E F_j² for j = 1, 2, 3. Lemma B with open directions (k_j). The statement that Lemma A stays valid on slices with open directions |

Reviews 82 and 85 are used too (criterion, rounds, doubling, lower bound of the 4⁴ torus). They already had a second reader.

## 3. Coverage table

| Item | Mark |
|---|---|
| Section 1: table, rates 0.18 and 0.094, join with the earlier ranges | derived again, agrees |
| Section 2: size of the waste (90 % at β = 0.72) | checked numerically only: 91 % |
| **Lemma E**, all three terms, and why κ ≤ u⁶ and u⁸κ may be used | derived again, agrees |
| Lemma E in Z₂, all twists, 0 to 3 open directions, four activities | checked numerically only (exact model) |
| F² = φⁿ·G with twist | derived again, agrees |
| Lemma F, step 1 (two layers, Cauchy–Schwarz, sign on charged states) | derived again, agrees |
| Lemma F, step 2 (formula of T(g), all charges, all factors 2) | derived again, agrees |
| Lemma F, step 3 (open direction between the layers) | derived again, agrees; one line is missing (F4) |
| Lemma F, step 4 (open direction inside a layer) | derived again, agrees; the text is too short (F4) |
| h₀₀, h₁₀, h₁₁ | derived again, agrees |
| Exact two-dimensional sums for a line and for a plaquette | derived again with another method (integration over conjugacy classes), agrees |
| Disk or annulus bound Σ(m+1)²a_m⁴ | derived again, agrees |
| Crossing bound with (Σ_{m≥1}(m+1)²a_m²)²·‖ψ′‖ | derived again, agrees |
| Moments 2, 14, 4, 196, 20/9, 22 of the inserted functions | derived again, agrees; the last one is 21.78 exactly |
| Charged weights y₁, y₂, y₃ | derived again, agrees |
| κ = a₂² for a line in the label 2 | derived again, agrees |
| **Section 4**: all counts, neutral with 0 to 3 open directions and all charges | derived again by my own enumeration, agrees |
| **Section 4**: 4^c, 12, 16/3, 36, 16 and all C₆ | derived again, agrees; the text has gaps (F1, F2) |
| Peeling formula for x (Review 91), as used here | derived again, agrees; also checked by sampling |
| Lemmas A and B of Review 88, as used here | derived again, agrees |
| Lemma C of Review 90 | read only; its numbers were evaluated again |
| Program `reach93.py` against the note: formulas, rounding directions, tails, counts, cell ends | derived again, agrees |
| Program `recon93.py` | read and replayed; not checked line by line for every rounding |
| All 59 cells | recomputed with my own code, agrees |
| Rounds to all even sides (Review 82, sections 2 and 8) | derived again, agrees |
| Numbers quoted for β = 0.73 (old and new) | computed again, agrees |
| "All 5 refused" in section 6 | not checked (section 6 below) |

## 4. Findings

**No finding changes a number or the range.**

**F1. Section 4, bound 4^c: the reason does not cover chains of three lines.** The text says that a closed loop touching the rest at one site gives a factor at most 4. In a chain of three lines the middle line is touched at two different sites. After the end lines are replaced by their largest value, the sign is lost and the same step cannot be repeated. This concerns 8 label sets with one charge and 24 with three charges.
- *How I know:* my own enumeration with the touching sites, and the derivation by hand.
- *Effect:* none. The bound 64 is right.
- *Repair:* bound the two end lines by 4 each. For the middle line use Cauchy–Schwarz: ∫|2χ₁·2χ₁| ≤ ∫(2χ₁)² = 4.
- *Sure:* yes. Review 132 names section 4 as a source, so the line should be added.

**F2. Section 4: the suprema 12, 16/3, 36 and 16 are stated without proof.** The terms 1584ϱ² and 64ϱ₃ are not explained at all.
- *Effect:* none. All are right.
- *Repair:*
  - Theta graph: a unit invariant times √(2·2·3), so |s|² ≤ 12.
  - Two lines joined by a link of label 2: s = c·**a**·R**b**. The mean of (**a**·R**b**)² is (3/4)²/3 = 3/16, so c² = 16/3 and |**a**|, |**b**| ≤ 1.
  - A line of label 2 and a line of label 1: at most 9·4 = 36. There are 44 such sets, and 44·36 = 1584.
  - A line of label 3: 16. There are 4 of them.

**F3. Lemma F: the couplings are not stated.** In h, in B and in "the numbers in T(g)", a₂, a_m and B belong to the coupling 2β. E A² needs the coupling 4β with the factor (z(4β)/z(2β)²)⁴. The text defines only v = a₁(2β).
- *How I know:* the proof needs 2β, and the program uses 2β and 4β.
- *Effect:* none on the numbers. If a₂ and B in h were read at β, T(1) at β = 59/80 would come out as 1.517 instead of 1.572. The proof would not support that number.
- *Repair:* one sentence.

**F4. Lemma F, steps 3 and 4: short steps are missing.**
- Step 3 says "below the same bound". This needs √((a²+2v⁴n)(b²+2v⁴m)) ≥ ab + 2v⁴√(nm).
- Step 4 speaks only of sums with terms ≥ 0. It should also say three things. The suprema h run over fewer states. The disk and crossing bounds stay valid, because a removed plaquette keeps only the label 0. The factor z(4β)/z(2β)² is at least 1, so fewer plaquettes give a smaller factor.
- *Effect:* none.

**F5. Lemma E is stated for neutral states only but is used for charged ones.** Section 3 uses it for y₁, y₂, y₃, and Review 132 uses it in every flux sector.
- *How I know:* the proof uses only Bessel's inequality, the symmetry of the absolute matrix elements, and κ ≤ u⁶ on H. So it holds in every sector, if the states below H are kept apart. For one charge the four lines with E = 2 must be kept apart first. The note does this correctly.
- *Effect:* none.
- *Repair:* state the lemma for any charge sector.

**F6. Text that is out of date.**
- The note says twice that the checked endpoint stays at 17/50 (in the header and in section 7). The scope line of the test says it too. The repository now says 93/100, for Reviews 82 and 132.
- Section 8 says the route through lattices of side 2 ends near β = 0.9 even with perfect weights. Review 132 uses such lattices too, with other lower bounds, and claims 0.93. The sentence should be limited to the estimates of this note.

**Remark 1: a sampled value.** Section 6 gives x = 0.00938 ± 0.00018 by sampling at β = 59/80. I get 0.00900 ± 0.00004. The difference is 2.0 standard errors. Both are below the bound 0.01007. It is not part of the proof.

**Remark 2: where a mistake could still hide.** Several bounds are far above the true values, so sampling cannot find a small mistake in them. See the last column of table 5b. For y₂ and y₃ I rely on the derivation, the exact Z₂ test and the limit of small coupling.

## 5. Independent computations

All of this is my own code. It is floating point and is support only, except where the model is exact.

### 5a. Replays

| Program | Mode | Result |
|---|---|---|
| `reach93.py` | normal, `-O` | byte-identical to the receipt (SHA-256 1c42a8cc…) |
| `recon93.py` | normal, `-O` | byte-identical to the receipt (SHA-256 ab477e36…) |
| Hosted test, in parts | pins, Z₂ part, all 6 program mutations | pins right; Z₂ ratios inside the stated limits; all 6 refused with the expected message |

**Box number, all 59 cells, my own code.** The receipt is never below my value. It is above by at most 3.5·10⁻⁹ in x, 10⁻⁹ in y₁, y₂, y₃ and R₀, and about one printed unit (10⁻⁶) in the last columns. This is what outward rounding gives.

| Cell (/12800) | x mine / receipt (10⁻⁹) | R₀ | exp e(2) − 1 (10⁻⁶) | Allowed |
|---|---|---|---|---|
| 9333–9336 | 9373977 / 9373979 | 388934 / 388935 | 35996.1 / 35997 | 36552 |
| 9429–9432 | 10034688 / 10034691 | 459051 / 459052 | 41323.2 / 41324 | 41643 |
| 9439–9440 | 10074545 / 10074548 | 464558 / 464559 | 40954.6 / 40955 | 41643 |

With cells of width zero my evaluation would reach β = 0.7320 for the first limit and 0.7389 for the second. So the claimed ends 0.73 and 0.7375 are inside.

**States.** 2636 label sets and 3364 states of energy 6. All counts of section 4 agree, also for 1, 2 and 3 open directions. C₆ agrees in all four rows. The suprema were compared with sampled values for each of the 25 types. None is exceeded beyond the sampling error.

**Rounds.** Seeds 0.018282 and 0.020831. Every step stays below 0.835ⁿ and 0.91ⁿ. The largest ratio is 0.036. My exact seed stops at n = 63 and n = 123. The program says 63 and 124, because it rounds outwards. The factor 11/5 is right for r ≤ 1/24.

### 5b. Sampling at β = 59/80 that could contradict a bound

| Quantity | Sampled | Bound | Bound / sampled |
|---|---|---|---|
| x | 0.009005 ± 0.000041 | 0.010066 | 1.12 |
| y₁ (four classes of twists, largest) | 0.00448 | 0.00628 | 1.4 |
| y₂ (largest) | 4.1·10⁻⁵ | 1.96·10⁻³ | 47 |
| y₃ (largest) | 8·10⁻⁷ | 3.09·10⁻⁴ | about 400 |
| R₀ | 6.8·10⁻⁵ | 4.64·10⁻⁴ | 6.8 |
| R₁ | 4.31·10⁻⁵ | 1.46·10⁻⁴ | 3.4 |
| R₂ | 2.22·10⁻⁵ | 4.64·10⁻⁵ | 2.1 |
| R₃ | 0.92·10⁻⁵ | 1.28·10⁻⁵ | 1.4 |
| L×L part of R₀ | 6.82·10⁻⁵ | 1.95·10⁻⁴ | 2.9 |
| Lines with lines, u⁴M₂ | 0.00437 | 0.00465 | 1.06 |
| E G (Lemma F, g = 1) | 1.158 ± 0.004 | 1.572 | 1.36 |
| E G·χ₁(p)² | 1.465 | 2.467 | 1.7 |
| E G for two neighbouring lines | 1.274 | 2.352 | 1.8 |
| E G·χ₂(l)², χ₁(l)², χ₁(loop)² | 1.195, 1.196, 1.172 | 2.193, 1.923, 2.176 | 1.6 to 1.9 |
| E G, crossing pair, two states | 1.219, 1.163 | 2.920, 2.276 | 2.0 to 2.4 |
| Kernel B of the layer at 2β, field = 1 | 2.34 ± 0.05 | 2.353 | 1.0 (the bound is reached there) |

Second route to x: Lemma D with exact sums and my sampled R_j gives 0.00675 ≤ x ≤ 0.00928. This contains the direct value. So the peeling identity is confirmed too.

Test of my sampler: for the 2² layer it gives 1.0011391 ± 0.0000126 where the exact sum with the sampled small rest gives 1.00114, and 1.0011051 ± 0.0000126 where that gives 1.00109.

Every single number that enters T(g) was also compared with a direct average over the group. The exact sums agree within 1.9 standard errors. No bound is exceeded.

### 5c. Samples behind each number

Some of my runs were stopped by accident when another reader on the same machine ended its own scripts by name. **Only complete runs are used.** My program writes its output after the last sample, so a run that is cut off leaves an empty file. I checked the last line of every file. Repeat runs that I had planned for x were dropped, so each twist rests on one run.

| Number | Samples |
|---|---|
| x, y₁, y₂, y₃, R₀ | one run for each of 4 classes of twists: 500,000 pairs of slices, 2 × 50 site rotations per pair |
| E F of the slice, used in x | one run for each of 2 twists of the layer: 2,500,000 pairs, 2 × 50 rotations |
| R₁, R₂, R₃ | one run each: 60,000 pairs, 2 × 400 rotations; E F from 4,000,000 random fields |
| L×L part, lines with lines | 60,000 pairs at each of β = 0.2, 0.45, 0.7375 |
| E G and all insertions | 40,000 pairs without twist, 20,000 with twist, 2 × 1000 rotations |
| Numbers inside T(g) | 6,000,000 random fields |

The errors treat the pairs as independent. Three heat-bath sweeps lie between two pairs. I did not measure the remaining correlation. R₁, R₂ and R₃ were sampled without twist only.

### 5d. Exact model Z₂ (my own code, all twists)

| Activity | Neutral, bound / exact | One charge | Two charges | Three charges | E G ≤ T(1) |
|---|---|---|---|---|---|
| 0.05 | 1.005 | 1.000 | 1.055 | 1.044 | 1.00060 ≤ 1.00081 |
| 0.16 | 1.073 to 1.080 | 1.004 | 1.62 to 1.78 | 1.47 to 1.59 | 1.0757 ≤ 1.1045 |
| 0.25 | 1.30 to 1.59 | 1.05 to 1.12 | 2.7 to 5.0 | 2.2 to 3.6 | 1.779 ≤ 2.072 |
| 0.35 | 1.99 to 6.9 | 1.43 to 5.4 | 4.2 to 21 | 3.0 to 9.5 | 8.05 ≤ 10.42 |

The table is for the closed slice. With 1, 2 or 3 open directions the bounds hold as well. The project had tested only the neutral case. The charged ones and Lemma F are new here.

**Damaged on purpose.** With the sums for two and three charges halved, the bound falls to 0.52 of the exact value, so the test sees it. With the mixed term of Lemma E halved, the test does not fail at activity 0.05. So the factor 2 there rests on the derivation.

**Limit of small coupling.** x/(256u⁶) → 1.000, y₁/(4u⁴) → 1.000, y₂/(32u⁸) → 1.03 at β = 0.02. These are the right leading terms (64 cubes, 4 lines, 32 states).

## 6. What I could not check

- Reviews 88, 90 and 91 as a whole. Lemma C of Review 90 was only read and evaluated.
- The full hosted test in one run. It is longer than my time limit for one job. I ran its parts one by one and did not reproduce its own receipt.
- The row "all 5 refused" in section 6 of the note. The list (larger kernel, larger means) is not the one in the hosted test, and I found no program for it.
- The rounding of every line of `recon93.py`.
- The true size of Z(2;4,4,4) and Z(4;4,4,4). I did not sample these larger lattices.
- The statements "measured" in section 8 (ends near 0.9, threshold near 1.3).

## 7. My programs

| Program | Purpose | SHA-256 |
|---|---|---|
| `my_census.py` | states of energy 2, 4, 6; C₆; test of the suprema | ed36570cfc4dd2cd04b5804418802f3798ce31e20b3b7854b13892a9747ab4c2 |
| `my_box.py` | whole box number, own code | a363bbd5871be16fb4a7710bde8b1a645b30f37b93ee8cf4d8d1ccbb892b0b48 |
| `my_mc.c` | sampling of traces, remainders and means | 3e5048d58bd5b43176f6ab17452aaf924fca07c3ad78660dfe8ebd806d62257c |
| `my_pieces.py` | every number inside T(g); kernel bounds | cc317bd0d3437193215e12330b9b7b4ff17b7d01a745b4e167f5940944c72fc9 |
| `my_z2.py` | exact Z₂ model, all charges and twists | 4394f82eb1bc177251094281b0091982a2112bb3b1e1a9d6d0e894844ff94824 |
| `my_rounds.py` | rounds to all even sides, 60 digits | 74d44b5f0eeac5fcc2800ad6312d507ab5851035e9f0f95a6baa4cb1e4cf25e4 |
| `my_chain.py` | chain of three lines, theta, bridge, small coupling, end of the range | c4154083d14957c66d5b6971eb06ddff034b85f63c757f96ca50f2d995d25c31 |
| `my_oldnew.py` | numbers quoted in the text (calls the programs of the repository) | 5b564bb5a794e5934842e7d545ad1e841e925bc9fc01db24904629efce61ddc3 |
| `my_controls.py` | pins, Z₂ part and four mutations of the hosted test | 092cd1f79d5c48c78f8860d78da2ff83da27733799b5a446a0d1ad712570b2a0 |
| `my_controls2.py` | all 59 cells against my values; the other two mutations | d248cec34c3fae80d7846d54b1726adfc80b7162d7a8d45c7e095b275cf91450 |
| `my_x.py` | x and the flux weights from the complete runs | ccb7d14d1392e5cf849d7e0609f29f4dcdfe947e24e78c8afece876fc1725021 |
| `my_x2.py` | second route to x | fe24fefd4801022aa66df57e1540cdbd208d44378aa5c6d3eea1d72ccdc51df3 |

The run for "E G and all insertions" used a first version of `my_mc.c`. The later version only prints more lines and can take E F as an input.
