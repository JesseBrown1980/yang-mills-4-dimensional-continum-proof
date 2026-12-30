# Second reading of YM4-BOX-R88 (transfer gap for 14/25 ≤ β ≤ 13/20)

> **How this reading was made.** The repository owner asked on 29 December 2026 for one separate agent for each of Reviews 88, 90, 91 and 93. Each agent got a clean copy of commit `a7fe433c`, not the author's working
> files, and was asked to try to break the proof with its own derivations and its own programs. It is the same kind of model as the author. The text below is its report, unchanged. Its programs use floating point and
> stay outside the repository. The repairs it asks for are carried out in the [note](../docs/certificate-atlas/NOTE-YM4-BOX-R88-20261223.md), section 9.

Date: 2026-12-29. Repository state read: main, a7fe433c.

## 1. Who read this

I am an AI of the same kind as the author. This is not an external review and not a human review. Shared blind spots are possible.

## 2. Verdict

**Correct after listed repairs.**

- One sentence in the proof of Lemma A is false, and the definition of m in that lemma is wrong when curves cross (F1). The repair is a change of wording.
- The programs do not use the false sentence. They use another estimate, which is valid.
- **No number changes. The range 14/25 ≤ β ≤ 13/20 and both gap bounds stand.** They rest on Reviews 82 and 85, whose statements I took as given.
- I found no error in a constant, a rounding direction, a count or a cell.

## 3. Coverage

Labels: **A** = derived again, agrees. **X** = derived again, does not agree. **N** = checked numerically only. **R** = read only.

| Item | Label | Remark |
|---|---|---|
| Lemma A, trace formula for E F g, role of twists | A | |
| Lemma A, both states constant, curves in one direction | A | all terms are ≥ 0 |
| Lemma A, both states constant, crossing curves | **X** | F1 |
| Lemma A, exactly one state constant: 2u⁴N, 2u²N, 2u⁴N | A | |
| Lemma A, none constant: u²kN | A | |
| Lemma A, sharper form (u⁴ + 2u⁶)√(L₀L₁) + u⁴kN | A | s and t have equal charge because g₀ is neutral |
| Lemma A, tilted plaquette: bₙ, b₀ = 2u, b₁ = (1+3a₂)/2, bₙ ≤ (1+u²)uⁿ⁻¹ | A | needs only u ≤ 1 |
| Lemma A, tilted plaquette: three remainders, b₁u largest for E ≥ 2 | A | the program checks b₁ ≥ (1+u²)u² and b₁ ≥ 2u² |
| Two-dimensional sums over region labels, plaquette factor ĥ | A | |
| Weight of F₂² (coupling 2β, factor z(2β)/z(β)²) | A | |
| Tail for labels ≥ 25 | A | |
| Crossing curves: supremum, Cauchy–Schwarz, commutator bound | A | valid for every twist |
| Line and kinked loop, same plane, areas 1 and 3 | A | one region is a disc; see G1 |
| Line and kinked loop, different planes | A | |
| Diagonal of the block (χ₁², χ₂²), 24 + 12 + 12 + 6 terms | A | |
| States: 54 neutral, 4 lines, 16 kinked loops, 32 + 32 pairs | A | by hand and by own enumeration |
| Lemma B, centre average, charged sectors | A | |
| Lemma B, black sites, Hölder on white sites and over σ | A | |
| Lemma B, cosh step, convexity, 4/3 powers | A | |
| Lemma B on the 2² slice | A | exponent 1 there |
| Walk moments and their tail | A | |
| Section 4: x, y₁, y₂, y₃, ϱ, k₀, k_e | A | |
| Section 4: −1 in 2u⁶(M − 1) | A | needs the flux-free 2³ weight ≥ 1 from Review 82; used correctly |
| 2³ torus weights with 84, 16, 80 | A | |
| Flux-free lower bounds with the new remainder, condition p > 0 | A | the program checks p > 0 |
| Doubling step with the lower bounds of the new tori | A | right torus at each step |
| Lower bound of the 4⁴ torus | A for its use, R for its proof | Review 85 |
| Rounds to n = 63 and n = 124, factor 11/5 | A for its use, N for the radii | Review 82 |
| `reach88.py` line by line against the note | A | formulas, roundings, cell ends, tails |
| `recon88.py` | A for formulas, R for the flood fill | shares no code with `reach88.py`, but uses the same inequalities |
| Exact Z₂ model in the test | N | rerun |
| Sampling table of section 6 | N | F2 |
| Proofs of Reviews 82 and 85 | R | outside this task |

## 4. Findings

### F1. A false sentence in the proof of Lemma A (crossing curves)

**Place.** Section 2. The definition "m = E F₂g₀ · E F₂g₁, both without twist", and the proof line "A twist only changes signs of terms that are ≥ 0 without it."

**What is wrong.** This holds for plaquettes and for curves in one direction. It is false when two lines of different directions cross in one slice. Take one line P and one line Q in the two directions. Then

E F₂χ_a(P)χ_b(Q) = Σₙ (±1)ⁿ (n+1)aₙ⁴ · c(a,b,n), with c(a,b,n) = ∫∫χ_a(P)χ_b(Q)χₙ([P,Q]).

For a = b = 2 and n = 1 one finds c = −1/6. So the term is negative. Without twist the mean is −2.17·10⁻⁴ at β = 13/20. With a twist of the slice plane it is +2.17·10⁻⁴. A twist can therefore make the value larger than m, and m itself can be negative.

**How I know.** Three ways.
1. By hand: ½Tr[P,Q] = 1 − 2 sin²p sin²q sin²θ. This gives −(8/3)·(1/4)² = −1/6.
2. By quadrature: −0.1666667.
3. By sampling the real element ⟨χ₂(P)|F|χ₂(Q)⟩ on the 2³ slice, averaged over 24 pairs: about −2.6·10⁻⁴ ± 0.4·10⁻⁴ without twist and +1.9·10⁻⁴ ± 0.6·10⁻⁴ with twist.

I am sure.

**Effect.** None on the numbers. Crossing curves in one slice occur in 246 of the 1431 pairs. There the programs do not use m. They use Cauchy–Schwarz with F₂, or ∫φ∫ψ + sup φ · sup ψ · Σ(n+1)²aₙ⁴. Both hold for every twist, because the twisted weight is still positive. The programs' value for this example is 2.3·10⁻², far above 2.2·10⁻⁴. I found no case where the final table of Lemma A fails, but the written proof does not cover it with the literal m.

**Repair.** Let m be any upper bound of |E F₂g₀| · |E F₂g₁| that is valid for every twist. Then say: for curves in one direction all terms are ≥ 0, so the untwisted value serves. For crossing curves use the two estimates that the note already gives below the table, and say that they hold for every twist because F₂ stays positive.

**Why the tests missed it.** The Z₂ model is abelian. There [P,Q] = 1 and the sign cannot appear.

### F2. Two small points in the sampling table (section 6)

- "Lines against kinked loops: bound 1.28" is the value of `recon88.py`. The certificate `reach88.py` uses 1.435. Both are valid. The table should say which one it shows, or give both.
- Three sampled sums have no error bars and are 1 to 2 percent too high: 2.58, 4.10 and 0.89. I get 2.539, 4.069 and 0.872, with errors below 0.001. Squares of noisy means are biased upwards; that may be the reason. No conclusion depends on this.

### F3. "This version of the estimates stops there" is not exact (section 5)

The unchanged program also accepts the next two cells, [2080,2081]/3200 and [2081,2082]/3200, with 0.041264 and 0.041540. It refuses [2082,2083]/3200. At the point β = 13/20 the value is 0.0404. The thin margin 0.041630 against 0.041643 comes from the width of the last cell. **Repair:** "the last cell is chosen wide; cells of width 1/3200 pass up to 1041/1600 = 0.650625".

### F4. Outdated status lines

- "The checked homogeneous endpoint stays at β ≤ 17/50". The repository moved this range to 93/100 on 29 December 2026.
- "No second AI reviewer" and the matching label in the test output are now out of date.

### Gaps in the text whose result is right

- **G1.** The region sum is explained for parallel lines, which bound two annuli. A line and a kinked loop of the same plane share a link, and one of the two regions is a disc. The formula still holds. Write P = AB and C = AB′ with the shared link A. The disc gives Σ(n+1)hₙχₙ(B′⁻¹B) = Σ(n+1)hₙχₙ(C⁻¹P). Projection of the class functions of P and C gives Σ hₙhₘ³⟨n|φ|m⟩⟨m|ψ|n⟩.
- **G2.** The note does not say why N and L may be taken without twist. For curves in one direction all coefficients are ≥ 0. For crossing curves the supremum is taken first, and the twisted F₂² is still positive.
- **G3.** On the 2³ torus the program uses 2u⁶(ef₂ − 1). The note gives the reason only for the 2⁴ torus. The reason here: the mean of (E F₂)² over the slice twist is E₀² + E₁² ≥ 1.

## 5. Independent computations

All of this is my own code in floating point. **It is support only, not proof.**

**Replay.** Both programs give their frozen receipts byte for byte, in normal mode and with `-O`.

**Whole chain from the text.** I wrote the full chain from the three notes: states, Lemma A, Lemma B, weights, doubling, lower bounds.

| Quantity | Mine | Claimed |
|---|---|---|
| exp e(2) − 1, worst cell up to 16/25 | 0.0351877 | 0.035188 |
| exp e(2) − 1, worst cell up to 13/20 | 0.0416299 | 0.041630 |
| All 17 cells: x, y₁, y₂, y₃, block, upper, lower, box number | equal | to the last printed digit (one unit of rounding) |
| Row, block, lines at 13/20 | 2.702032, 164.05021, 4.198111 | 2.702032, 164.050214, 4.198112 |
| Kinked loops at 13/20 | 1.43495 | 1.435 |
| K₀ − 1 and B₃ − 1 at 13/20 | 0.51759, 3.9246 | 0.52, 3.93 |
| 492·M | 7829.8 | about 7800 |

Points inside the cells give smaller values than their cells. The cells cover [14/25, 13/20] without a gap.

**Rounds, 60 digits.** The first box number gives n = 63. The second gives n = 123. The program says 124, because it rounds exp upwards. With its rounding I also get 124. No radius comes near the limit.

**Tests that could contradict a bound.** SU(2) heat bath on the 2³ slice at β = 13/20, about 25 million fields.

| Quantity | Sampled | Bound |
|---|---|---|
| 12320 single elements (55 × 55 states, 8 twists) | none above | largest ratio 0.998 (E F itself) |
| Constant against 54 states | 2.539 ± 0.001 | 2.702 |
| Block | 64.58 ± 0.01 | 164.05 |
| Lines | 4.069 ± 0.001 | 4.198 |
| Lines against kinked loops | 0.872 ± 0.001 | 1.435 |
| Line and loop, same plane / different planes, largest | 0.1653 / 0.0099 | 0.1876 / 0.0982 |
| Smallest inserted plaquette over all twists | 0.3159 | ≥ 0.3098 |
| Flux-free weight, 2³ torus | 1.00055 ± 0.00005 | 1.00062 |
| One plane, 2³ torus | 0.00129 ± 0.00003 | 0.00173 |

- Without the remainder of Lemma A, 3117 of the 12320 elements lie above by more than five errors. So the test is sensitive.
- At β = 1 none of the 12320 elements exceeds its bound either. The largest ratio is 0.962.
- A first, less exact run gave 1.0008 ± 0.0005 for the flux-free 2³ weight, above its bound. The sharper run in the table removed this.

**2⁴ torus at β = 13/20, all 64 twists in 11 classes.**

| Weight | Sampled | Bound |
|---|---|---|
| Flux-free, minus 1 | 0.00425 ± 0.00015 | 0.00560 |
| One plane | 0.00264 ± 0.00005 | 0.00385 |
| Other nine classes | zero within errors | respected |

**Lemma B.**
- SU(2), β = 13/20: neutral kernel 1.3882 ± 0.0008 at the trivial field, smaller at 8 other fields. Largest charged value 0.605. Bound 1.5176.
- SU(2), β = 1.3: 53.5 ± 0.3 against 95.2.
- Gauge group Q₈, complete sums, four couplings, 241 fields each: no violation. At β = 0.65 the largest value is 1.734 and the bound is 2.125.

**Damaged inputs.**
- Five changed copies of `reach88.py` are refused: late start of the cover, old block bound, kernel of all charges, coarse remainder, kinked loops by supremum.
- In the exact Z₂ model Lemma A has 0 violations in 3932 elements at each of three activities. With its one-constant term halved it has 84. Without the b₁ term it has 192.
- With 12 instead of 25 labels the two-dimensional sums change by 6·10⁻¹⁹, upwards as they should.

## 6. What I could not check

- The proofs of Reviews 82 and 85. I used their statements and checked only their use here.
- The largest value of the neutral kernel over all SU(2) fields. I sampled a few fields only. Lemma B itself I derived again.
- A complete exact test of Lemma A in a non-abelian model. For SU(2) I have samples only.
- The repository test as one run. It is longer than my time limit. I ran its replays, its Z₂ part and five of its eight program changes separately.
- Independence of the two programs in the inequalities. They share no code, but both use the same formulas. My chain uses them too. Only the derivation and the sampling test the formulas themselves.
- One of my sampling jobs ran over the limit of 8 minutes. I stopped it and used its complete blocks. An error in my own flux sampler (a zero staple at the start) gave false values at first; I repaired it and repeated the runs.

## 7. My programs

| File | Purpose | SHA-256 |
|---|---|---|
| `own_chain.py` | whole chain from the text of the notes, 17 cells | `ac0728bfedcf60914084328ef23aaf4d77aa7540f908a69a5a8793c3762627d2` |
| `replay.sh` | replay and comparison with the receipts | `504a469450d75eff0f0f55f5853b613ad1bdc402d6ec372093ab8968bf13ac54` |
| `mc3.c` | heat bath on the 2³ slice, all elements, 8 twists | `e0c94cdf6f712a21852932212fa0f1ac74cfaa5fba18f6f9212f3ec66c80dc26` |
| `haar3.c` | plain average of the slice weight | `e0eaf1dfa5e59ac565b12d133d004461f94863122288a87ac84e12a99976b992` |
| `cmp3.py` | elements against bounds, β = 13/20 | `33f1a8c4d80b3c7abb4114a4771980821668e0f50a00a325baee13ae0de3eed5` |
| `cmp1.py` | the same at a second coupling, and without the remainder | `68d4993f053bde161d3405eed28d0d45c079b61a9e5b4f61b6f8fec8e9a5bffc` |
| `sums.py` | four sums with jackknife errors | `b2f1e277738b34f22e5b4b9d2b8f1a69391a367eb9ac555c23fd423774580eef` |
| `flux.c` | flux weights of the 2³ and 2⁴ torus by integration in β | `d8d7449d741f6d244f8df15a4f7742c79e68dc5fa2915bc86e618df1e8d601ab` |
| `flux4.py` | 64 twists in 11 classes | `b1b7798bd26d2b5d78b62de740ec039bed20798d5f47e96e4c344b22f6367abd` |
| `kern.c` | Lemma B, SU(2) | `6386efbb1c42fb156aa0089fcaad782a5bc9c308ef97872290645d4c6f3f3b81` |
| `q8.py` | Lemma B, gauge group Q₈, complete sums | `f2b7e8716c9b8d3b5380061183f5a5415afaa39c504db04d367eb7520833c027` |
| `cross.py` | crossing curves, finding F1 | `f9899f2954a1ed502867d555f5a53eba30221ae4c4c54492e1fd9a6396df4112` |
| `rounds.py` | rounds of Review 82, 60 digits | `22a6f4a0ecfe82291589556ee127e82b821df7acf187c2f01ca466d859225f2c` |
| `inner.py` | points inside the cells | `056c3ef0b281238645e04ba3d5de3cb6ffb2a52cc6cb16cfb98f0a0f5333cbca` |
| `probe.py` | values of the author's program at 13/20, two damages | `fc4311d6e223ed39fc0659430ace049c508734e62daf50904ba1cb9723d532ca` |
| `stop.py` | cells beyond 13/20 | `1011f65aa0ab579c7f5af6d9c67ec5b24c30f4bfd1e5c84493ef8aab6d9a28d5` |
| `damage.py` | five changed copies of the program | `973bb627455f54cf8aad56291aee5276cb92be2ec1753a146e8eb1d6729e48ca` |
| `z2model.py` | exact Z₂ part of the test, two damages | `44a8ec4705483d0bdfd1f8a773d2e82934a39d94e89483031135bbd408ec805b` |
