# Second reading of Review 138 (second program for the box number, 0 < β ≤ 93/100) and of the paper

> **How this reading was made.** The repository owner asked for it on 31 December 2026. The agent got a clean copy of the repository at commit `f76f965d`, was asked for its own derivations before the programs, for its own programs, for damages of its own, and to read the note and the paper sentence by sentence.
> It is the same kind of model as the author. This is not a human review and not an external review. The text below is its report, unchanged except for this heading and a last remark about its computer. Its programs are kept outside this repository.
> "The note", "the paper" and the line numbers are the versions before the repairs. The repairs are listed in section 9 of the [note](../docs/certificate-atlas/NOTE-YM4-SECOND-PROGRAM-R138-20261230.md). The repaired texts and programs were not read again.

## The report

Date: 31 December 2026. Repository commit f76f965d. **The reader is an AI of the same kind as the author (Claude). This is not a human review and not an external review. Shared blind spots are possible.**

Labels: **[D]** derived again by me, **[E]** recomputed exactly (integers, or 30 to 50 digits), **[F]** tested in floating point or by sampling (no proof), **[R]** only read.

## 1. Verdict

**Overall: correct after the listed repairs. I found no error that makes a printed number of the receipt wrong. Given the written inequalities, plus one condition that the note does not state and the program does not test (finding 1), the numbers in `EXPECTED-YM4-R138-SECOND-20261230.hbp` are valid upper bounds. I tested that condition at all 20 couplings and it holds [F, from the program's own integer tables]. The repair is one small change and gives byte-identical sums at all 20 couplings.**

**The theorem of the paper and its number tables are not touched. Four sentences of the paper are false as facts (findings 2 to 5). None of them is used in the proof.**

| Part | Verdict |
|---|---|
| (a) completeness bound for the cut of intermediate states, insertions, maximum over the basis | correct [D] |
| (b) overlaps W₀ₜ, W_st and d_p^½ | correct [D], tested state by state [F] |
| (c) bound Θ for omitted pairs | correct [D] for a layer without the xy twist; with the xy twist **correct after repair 1** |
| (d) tails of ∫W, ∫WS, ∫WS², ∫W²; κ²+16κ+80 | correct [D]; the two first tails use the same condition as Θ under the xy twist |
| (e) Temple, μ ≥ λ₂, Σ_{i≥2}λᵢ² ≤ \|J\|², flux blocks, doubling with twists | correct [D] |
| (f) cover, tangent, monotonicity, rounds, end of the rounds | correct [D], recomputed [E] |
| `num.py`, `six.py`, `graph2.py`, `low2.py`, `chain2.py`, `box2.py` | correct [D/R] |
| `coef.py` | correct; odd kind (9, 7) and factor (15/14)^E are right [D] |
| `sup2.c` | correct [D]; leaving out the average over permutations is justified; the cap on the work can only make a bound larger |
| `sums2.c` | correct after repair 1; repair 6 recommended |
| `test_ym4_review138.py` | passes; one control does not test what it says (finding 5); controls cover only part of the chain (finding 7) |
| Paper, sections 1 to 8 as mathematics | no false step found [D]; four false statements of fact |

## 2. Findings, by weight

### Finding 1. n[a] is taken from the untwisted table also when the layer is twisted. Gap in the note and in `sums2.c`; no effect on the numbers.

- **Place:** note, section 3 ("let n[a] = ∫V²|a|². It is read from the same table at 2β"); `tests/review138/sums2.c`, line 204 (`nc[a]`, `zt`) and line 210 (`sn[a]`).
- **What is wrong.** For the twist in the plane xy the weight of the layer is V_tw, so Bessel's inequality gives Σ x² ≤ ∫V_tw²|a|²·sup ϱ. The program uses ∫V²|a|² = y₀ + y₁ (even plus odd part) for both twists. The twisted value is y₀ − y₁. So the program needs y₁ ≥ 0. Neither the note nor the program says so.
- **It is not true for every state** [D, F]. Take two crossing lines A, B coupled to outer spin 2, state a ∝ **a** × **b** (vector parts of A and B). Then ½Tr[A,B] = 1 − 2|**a**×**b**|², and its mean with the weight |**a**×**b**|² is −1/9. The leading odd part is 2·b₁⁴·(−2/9) = −0.01253 at β = 0.93 (b₁ = I₂/I₁ at 2β). The program's table gives −0.012529 for this vector. In 48 of 1,907 label sets some unit state has a negative odd part. The worst case is energy 8, labels 1111,1111: 1.379 without and 2.124 with the twist, a factor 1.54.
- **Why the numbers survive.** The program uses n[a] only for its own basis states (coupling scheme (RU)(LD) or (UL)(DR)), which are mixtures. For all of them (2,093 + 776 + 360 + 207 per coupling) and all 20 couplings the odd part is positive; the smallest is 1.4·10⁻³ [F, read from the integer tables]. The products s·a are bounded by sup|s|²·n[a] with a basis state a, so they are covered too.
- **The first program is right here:** `tests/review132/overlap.c`, line 29, adds the absolute values of both parts.
- **The same mistake was corrected once before:** `docs/PROOF_OBLIGATIONS.md`, entry of 29 December, Review 88 ("a centre twist can make an insertion larger when two lines of different directions cross").
- **Repair.** In lines 204 and 210 use `ab(even)+ab(odd)`. I made the change in a copy (together with the repair of finding 6) and ran all 20 couplings: byte-identical sums. Add one sentence to the note.

### Finding 2. False sentence in the paper: level 12 is not what makes β = 0.93 possible.

- **Place:** `paper/su2-gap-093/paper.tex`, section 5, last sentence: "Level $12$ is what makes $\beta=0.93$ possible." The same in note R132, section 5: "Level 12 decides 0.93."
- **Fact** [E, with the authors' programs]. Levels only to 10, the rest by the tail of the same lemmas:

| β = 0.93 | levels to 12 | levels to 10 | levels to 8 | limit |
|---|---|---|---|---|
| first program, e(2) ≤ | 0.0405023 | **0.0408702** | 0.0486081 | 0.0425 |
| second program, e(2) ≤ | 0.0404283 | **0.0408** | – | 0.0425 |

- The cover works too: with the levels to 10 only, the second program closes [0.91, 0.92] with 12 cells (e(2) ≤ 0.0358252, limit 0.0359) and [0.92, 0.93] with 15 cells (e(2) ≤ 0.0424715, limit 0.0425). Below 0.91 I did not run it; the margin is larger there.
- So level 10 is needed and level 12 is not. The value 0.0476 in note R132 is from a "first exploration" and does not describe the programs that are published. The theorem is not affected.

### Finding 3. False sentence in the paper: the suprema of the 166 classes do not all agree.

- **Place:** paper, section 8: "The numbers of states, the suprema of all $166$ classes up to energy $12$ and the numbers of rounds agree."
- **Fact** [E]. 156 classes agree to 10⁻⁵. In 10 classes, all at energy 12, the second program is smaller, by up to 84 percent. Example: labels 1⁴,3,5 with one flux, 48 states: 18,432 against 2,867.2. The note says this correctly ("in some classes smaller"); the paper does not.
- The smaller values are right: for 14 label sets of these classes my own pairing sum gives the same number as the program (or a larger one, where the program uses Lemma D), and the largest ϱ that I found at random fields never exceeds the bound [E, F].

### Finding 4. False sentences in the paper and the note: the 11,568 comparisons.

- **Place:** paper, section 8, third item; note, section 5, fifth line.
- **Claims:** "The same class of states is computed along different axes, once with and once without vertical links. The two intervals must meet; there are 11 568 such comparisons for each coupling. At β = 0.93 the sums differ by a relative 7·10⁻⁵ at most".
- **Fact** [E], by my own classification of the comparisons in `box2.py`:

| Comparison | Number | Largest relative difference at β = 0.93 |
|---|---|---|
| one with, one without vertical links | **3,456** | 7.4·10⁻⁵ for sums above 2⁻²⁰, **1.0·10⁻²** below |
| other axis, both with vertical links | 1,584 | 3.0·10⁻⁵, below 2⁻²⁰: 2.2·10⁻⁴ |
| other axis, none with vertical links | 648 | 7.3·10⁻⁶, below 2⁻²⁰: 1.6·10⁻⁴ |
| same vertical axis, x and y exchanged | 4,680 | 0 |
| **one table entry against itself** | **1,200** | 0 |

- Half of the comparisons (5,880) cannot see an error of the vertical links. The number 7·10⁻⁵ holds only for sums above 2⁻²⁰ ≈ 10⁻⁶ (`box2.py`, line 81, `if r > 1 << 34`). In 768 comparisons the two allowances together are wider than the sum itself.
- The 3,456 real comparisons are a strong test. They do find a wrong d_p (my damage A12). The text should give the right number.

### Finding 5. One of the thirteen controls tests nothing: the damaged line itself crashes in Python.

- **Place:** `tests/test_ym4_review138.py`, CONTROLS, ninth entry ("first derivative of the vertical weights 1 % too large"): `[x*101 .by(100) for x in w.a1]`.
- `101 .by(100)` asks the integer 101 for a method `by`. The copy stops with `AttributeError: 'int' object has no attribute 'by'` before any sum is made. The test counts this as "REJECTED" because `attempt()` accepts every non-zero exit code.
- **Consequence:** "A test changes one line of the second program at a time, in thirteen copies; all of them are noticed" (paper, section 8) is false as it stands: twelve were noticed, one crashed.
- **Repair:** `[(x*101).by(100) for x in w.a1]`. I ran it: it **is** refused by the program ("first element"). Also let `attempt()` accept only errors that contain "REJECTED". After that the sentence is true.

### Finding 6. A negative lost norm is silently set to zero.

- **Place:** `sums2.c`, line 118: `lost[...]=q<0?0:q;`
- q is a square norm plus positive allowances, so q < 0 means that something is wrong. The program then sets the allowance to **zero**, the worst possible reaction.
- **It can happen:** if the sign (−1)^y in the 9j sum is dropped (my damage A15), the diagonal of V_o² becomes negative for the odd kind, all lost norms of this kind become 0, no test notices, and the bound gets smaller (0.0404275 instead of 0.0404283).
- In the undamaged program q < 0 never occurs at the 20 couplings. **Repair:** `if(q<0)stop("lost norm negative");`. With it, A15 is refused and all 20 outputs are byte-identical.

### Finding 7. The controls cover the overlaps, not the lower half, the suprema, the tails, the cover, or any allowance except the lost norm.

- None of the thirteen controls touches `low2.py`, `sup2.c`, `graph2.py`, `num.py` or `between()`.
- 14 of my 20 damages pass unnoticed by the program (section 5). One of them gives **e(2) ≤ −0.754** and is accepted, although e(2) ≥ 0 always.
- `suprema()` in the test checks only that the second bound is *not larger* than the first. The dangerous direction is a bound that is too small. With (n+1) instead of (n+1)² for a closed chain the function still prints PASS.
- The program is protected against these damages only by the comparison with the first receipt. That comparison refuses 9 of the 14 and lets 5 pass (A7, A8, A9, A15, A19).
- **Repair:** refuse e(2) < 0; add controls in the four files; compare the suprema in both directions (equal, or on a list of the ten classes with a reason); say in the text what the controls cover.

### Finding 8. Small points of text and program. No effect on a number.

1. Note, section 3: "An overlap is then wrong by at most (τ_aτ_b)^½." The factor d_p^½ is missing. The program has it (it multiplies by dp at the end).
2. Paper, section 8: "V_o² is the same product of plaquettes at coupling 2β" lacks the factor (c₀(2β)/c₀(β)²)². The note has it.
3. Paper, section 8: the cut is "energy 20"; it is 21 for the odd kind (the note says so).
4. Note, section 5, third line: the test ⟨d\|V\|a⟩ = ⟨a\|V\|d⟩ is made for the closed table only, not for the three tables with outer spins.
5. `sums2.c`, comment before `T.rho` and note, section 6: the factor 8 in 8(v+1)(4·96+8) is explained by "a unit vector". The sum there runs over the entries of the table, not over a unit vector. At most 16 components occur, so the safe term is 16v(4·96+8) instead of 8(v+1)(4·96+8). At v = 3.6 the difference is 8·10³ units, against a total of 2·10⁸. It is covered, because the main term uses 96 units for a 9j symbol and the program finds at most 74. Repair: write 16(v+1).
6. The control "intermediate states only up to energy 12" is refused by an *overflow* in the table at 4β (line 204), not because the allowance becomes too large. The same happens with 14 and 16; 18 runs and gives log Z(2;4,4,4) ≤ 0.2872040.
7. Paper: "Nothing of the first is called or copied." The note and the test list nine common lines, among them the list of couplings.

## 3. My derivations in short form [D]

**(a) Cut between V_e and V_o.** P is diagonal in the labels, so ⟨d\|V_e V_o\|a⟩ − ⟨d\|V_e P V_o\|a⟩ = ⟨(1−P)V_e d, (1−P)V_o a⟩; use Cauchy. ‖(1−P)V_o a‖² = ⟨a\|V_o²\|a⟩ − ‖PV_o a‖². V_o does not change the couplings (j, j′)p of its own tree at any site. For one label set and a = Σ c_j a_j the vectors (1−P)V_o a_j for different j are orthogonal, so the loss is Σ\|c_j\|²·loss_j ≤ max_j loss_j. With S = S_e + S_o: S^o V = Σ_h C(o,h)(S_e^h V_e)(S_o^{o−h}V_o), and every S_o^h V_o keeps the couplings as well. ⟨a\|(S_o^m V_o)²\|a⟩ = Σ_k C(2m,k)·(face 1 with s^k w²)(face 2 with s^{2m−k}w²): this is `B4` = 1,4,6,4,1. A twist only changes signs by parity of labels, so the lost norms are the same.

**(b) Overlap.** Π(n+1)χₙ(U_l A_y U′_l⁻¹A_x⁻¹) = Σ_I Σ_{mm′} φ_{I,m}(U)D^q_{mm′}(A)φ̄_{I,m′}(U′). Bond without labels: q = 0, I′ closed. Other bond: q = p and 1/d_p. The norm of t is d_p^(−½). The two layer integrals give d_p·x each. Total d_p^(−½−1+2) = d_p^½. The product rule of states needs no extra phase, because the phase of ε⊗ε under the coupling cancels at both ends of a link. The sign of the closed loop with label n against χₙ is σ₁ⁿ, since a loop of eight ε gives ((−1)ⁿ)^r with r independent of n; so `SG[i]=SG[i−2]` beyond the enumerated labels is right.

**(c) Θ.** Omitted pairs have E + E′ ≥ e + 2 (parity). I′ ≤ 6: Bessel in I. I ≤ 6: Bessel in I′ for the invariant function Σ_m a_m φ̄_{I,m}/d_p and Cauchy in m give n[a]·sup Σ_m\|φ_{I,m}\|²/d_p. The sum over I with the same labels is Π(n+1) times the squared Hilbert–Schmidt norm of a block of a unitary matrix with Π_even dim(p+1) rows and Π_odd dim(p+1) columns. Both larger: K_I ≤ u^m. The first energy above 6 is 7 for the kind with neighbouring spins, 8 otherwise. One insertion: the factor is E/β + 16u, decreasing against u^E, and 2·4·Θ from the two layers. **V must be the weight that is really used, twist included** (finding 1). For s·a: ∫V²\|s\|²\|a\|² ≤ sup\|s\|²·n[a].

**(d) Tails.** One state above 10: 2u¹²ΣK_I n[I]; both above: u¹²·ΣK_I′ϱ_I′·∫V². For f = I_ν/β: f″/f = 1 + ν²/β² − 3I′_ν/(βI_ν) + 2/β² ≤ 1 + (ν−1)(ν−2)/β² ≤ 1 + (n/β)², n = ν − 1. So the second insertion in 16 vertical faces is at most κ² + 16. Mixed term 2κ·8, horizontal term 64. Total κ² + 16κ + 80.

**(e) Slice.** (T−λ₁)(T−μ) ≥ 0 if λ₂ ≤ μ ≤ λ₁, which gives Temple; the bound decreases in r and increases in μ, so the directions of rounding are right. λ₂ ≤ sup over the complement of the constant = ‖J‖ ≤ \|J\|. T² ≤ λ₁T gives λ₁ ≥ (a²+c²)/a and λ₁² ≥ a²+2c², so Σ_{i≥2}λᵢ² ≤ \|J\|²; the first program's extra term is not needed. The flux block bound is the block form of ‖T²‖²_HS. Doubling twice (directions 1, 2) with Parseval and dropping the twists in planes with direction 0 gives ½Σ_k(¼Σ_{ij}z²)².

**(f) Cover and rounds.** log Z + 768 log c₀ is convex; chord − 768 log c₀ is concave; (log c₀)′ = I₂/I₁. Monotonicity: K rises eigenvalue by eigenvalue, W stays; one direction after the other. Lemmas 1 to 3 of Review 82: derived again line by line. End of the rounds: r_{qn} ≤ (11rₙ)^q ≤ (θⁿ/11)^q and 121·r₂ₙ ≤ (121rₙ)² ≤ θ²ⁿ.

**Lemma P without the average:** permuting the strands inside a link at one end is a bijection of the pairings of that site, also for a link with both ends at one site, and the excluded pairs (inside one end) stay excluded. So the sum of 4^loops is the same for every permutation.

**Lower half:** the exponents 256, 256, 64, 16, 4 and all shifts of the couplings; the pieces (cube, loops on the open 4-cube 6, 12, 4+6, 6, 3; ring; ladder; torus) derived again.

## 4. My own programs

They are kept outside this repository: own code, and a harness (copies of the author's C program with added print lines, used as the object under test).

| Test | Result | Allowed / printed | Label |
|---|---|---|---|
| Products of states, faces with χ₁ to χ₃, recouplings, as identities between explicit functions (Clebsch–Gordan tensors, Wigner matrices) at random fields: 240 + 240 + 160 cases | largest deviation 3·10⁻¹⁵, all signs right | – | [F] |
| 3,000 unitary 9j symbols, by rows, 50 digits | largest error 8.7 units | 96 | [E] |
| Single overlaps W₀ₜ, 36 explicit states × 3 twist classes, 3·10⁵ fields, β = 0.93 | χ²/n = 0.81, 0.65, 1.24; largest pull 2.8 | – | [F] |
| The same: factor sampled/program for d_p = 4 (neighbours), 4 (diagonal), 3 | 1.0025(15), 1.008(5), 0.995(12) | 1 | [F] |
| Σ KW₀ₜ² at E = 4, 1.2·10⁷ fields, no twist | 0.01359412(35) | ≤ 0.0136068 (raw 0.0135964) | [F] |
| The same, twists xy and yz | 0.01239783(30) | ≤ 0.0124089 (raw 0.0123997) | [F] |
| Block (4,4), neutral, two twist classes | 5.339(3)·10⁻⁴, 4.790(3)·10⁻⁴ | ≤ 5.366·10⁻⁴, 4.811·10⁻⁴ | [F] |
| ⟨S⟩ − 24u on the slice, twists 0, 2, 3 | 0.09166(14), 0.00337(13), −0.03789(17) | 0.09157, 0.00331, −0.03774 | [F] |
| log ∫W, no twist and three twists | 0.02008(11), −0.01121(11) | 0.02006, −0.01132 | [F] |
| log Z of the slice at 2β (from ∫W²) | 0.4042(4) | ≤ 0.41095 | [F] |
| log Z(4;2,2,2), 0, 1, 2, 3 twists | 0.1333(5), 0.0893(5), 0.0460(5), 0.0033(5) | ≤ 0.13517, 0.09096, 0.04785, 0.00580 | [F] |
| log Z(2;4,4,4), β = 0.93 | 0.2717(8) and 0.2699(8), mean 0.2708(6) | ≤ 0.2861368 | [F] |
| log Z(4;4,4,4), β = 0.93, sampled | 0.5368(16) | ≥ 0.5318451 | [F] |
| log Z(4;4,4,4), finite boxes (cubes, pairs, 4-cube) | ≈ 0.536, next order about 10⁻³ or less | ≥ 0.5318451 | [F] |
| log Z(4,4,4) at β + 2δ (used with minus sign) | 0.0350(5) | ≤ 0.034989 | [F], no resolution |
| Θ: computed pairs above every lower cut (2 to 8, odd 3 to 7) against Θ of that cut, four kinds, β = 0.5 and 0.93, without and with insertion | at most 0.3 % of n[a]·Θ | ≤ 1 | [F] |
| Lost norms from closed sums: vacuum, plaquette; β = 0.5, 0.93 | 3.80399·10⁻⁴, 2.637510·10⁻³ at 0.93 | 3.80429·10⁻⁴, 2.637516·10⁻³ | [E] |
| Suprema, 122 label sets of the layer to energy 6, search over fields | no violation, 114 reached at the trivial field | ≤ 1 | [F] |
| Suprema, 14 label sets of the slice at energy 12 | own pairing sum equal; no violation | ≤ 1 | [E], [F] |
| Rounding of K, K′, K″ for pairs | 2.2, 17.5, 72 units | 20, 200, 6000 | [E] |
| Lower half at β = 0.5, 0.75, 0.86, 0.92, 0.93, own program | equal to the 7 printed digits | – | [E] |
| Cover, own program | 72 and 13 cells, 0.0356155 and 0.0424184 (input rounded up) | 0.0356154, 0.0424182 | [E] |
| 25 random couplings in [0.5, 0.93] | pointwise bound below the limit | – | [E] |
| Rounds, own program | stop at n = 63 and 97 | 63, 97 | [E] |
| Lemmas 1 to 3 (2.7·10⁵ random spectra); Temple, Σλᵢ² ≤ \|J\|², flux block (2·10⁴ random positive matrices) | no violation | – | [F] |
| Numbers of states by flux | 54, 368, 6,423, 74,712 neutral | as in the paper | [E] |
| Tables of the paper (20 rows) and the note (20 rows) against the receipts | no difference | – | [E] |
| Share of common pieces with the first program | 10.8 % for Python and for C | "10 percent" | [E] |

**Replay.** `test_ym4_review138.py`: PASS, 9 min 16 s. `--full`: PASS, byte-identical receipt, 13 min 22 s on the shared machine. The output is the same with 1, 2 and 3 threads. A run with the address and undefined-behaviour sanitizers at β = 0.93 is clean and gives the same sums.

## 5. My damages (β = 93/100; the author did not list them)

"Unnoticed" means that `chain2.py` finishes with a bound below 0.0425. "Not justified" means that the printed number is no longer proved, not that it is known to be false. The last column says whether the tolerances of `receipts()` against the first receipt would refuse the result.

| | Damage | Result | First receipt |
|---|---|---|---|
| A1 | lower half: 14 instead of 12 loops round two faces | **unnoticed**, 0.0396597 (not justified) | refuses |
| A2 | lower half: open cube at β+2δ instead of β+3δ | **unnoticed**, e(2) ≤ −0.7535547 | refuses |
| A3 | closed chain (n+1) instead of (n+1)² | **unnoticed**, 0.0330100 (not justified) | refuses |
| A4 | Lemma P without Π(n+1) | **unnoticed**, 0.0325288 (not justified) | refuses |
| A5 | all tails of `graph2.tail` zero | **unnoticed**, 0.0394287 | refuses |
| A6 | Θ = 0 | **unnoticed**, 0.0399589 | refuses |
| A7 | tail of ∫W dropped at the lower end | **unnoticed**, 0.0404241 | passes |
| A8 | 8Θ for the horizontal insertion dropped | **unnoticed**, 0.0404195 | passes |
| A9 | sup\|s\| dropped from the norm of s·a | **unnoticed**, 0.0404246 | passes |
| A10 | Temple: linear term halved | misses the limit (0.58) | refuses |
| A11 | Temple: μ = \|J\|² | **unnoticed**, 0.0382645 (not justified) | refuses |
| A12 | d_p = 2 for a single link of label 2 | refused, axes | – |
| A13 | mirror image without exchange of the twists | refused, axes | – |
| A14 | twist bits xz, yz exchanged | refused, axes | – |
| A15 | sign (−1)^y in the 9j sum dropped | **unnoticed**, 0.0404275 (finding 6) | passes |
| A16 | \|B\|² without energy 6 | **unnoticed**, 0.0401395 (not justified) | refuses |
| A17 | factor 2 for i ≠ j dropped | refused, numbers | – |
| A18 | multiplicity 2 for the diagonal kind | refused, numbers | – |
| A19 | second derivative a″ 1 % smaller everywhere | **unnoticed**, 0.0404457 | passes |
| A20 | a′ and a″ 1 % smaller everywhere | **unnoticed**, 0.0415292 | refuses |

**Do they matter?** Not for the result: I checked each of these places in the undamaged program by derivation or by a program of my own. They matter for what may be said about the controls. The built-in tests are strong for the overlaps, products, multiplicities and twists. Except for the lost norm, they say nothing about allowances, and nothing about the inequalities, the suprema and the lower half.

## 6. Sentences to change

**Paper (all four are false as facts; the theorem does not use them):**

1. Section 5: "Level $12$ is what makes $\beta=0.93$ possible." → "The levels up to $10$ are needed for $\beta=0.93$; level $12$ lowers the bound at $\beta=0.93$ only from $0.0409$ to $0.0405$."
2. Section 8: "The numbers of states, the suprema of all $166$ classes up to energy $12$ and the numbers of rounds agree." → "The numbers of states and the numbers of rounds agree. Of the suprema of the $166$ classes up to energy $12$, $156$ agree; in ten classes of energy $12$ the second program has a smaller bound, because it evaluates Lemma~\ref{l6} where the first one falls back on Lemma~\ref{l7}."
3. Section 8: "The same class of states is computed along different axes, once with and once without vertical links. The two intervals must meet; there are $11\,568$ such comparisons for each coupling. At $\beta=0.93$ the sums differ by a relative $7\cdot10^{-5}$ at most, inside the allowance." → "The same class of states is computed along different axes, and the two intervals must meet. For each coupling there are $3\,456$ comparisons of a sum with vertical links against one without, and $2\,232$ others along different axes. At $\beta=0.93$ sums above $10^{-6}$ differ by a relative $7\cdot10^{-5}$ at most, smaller ones by up to about $1$ percent, always inside the allowance."
4. Section 8: "A test changes one line of the second program at a time, in thirteen copies; all of them are noticed." → after the repair of the ninth control: "A test changes one line of the second program at a time, in thirteen copies; all of them are refused. These controls concern the overlaps and the counts. They do not cover the lower half, the suprema or the allowance for omitted pairs." Before the repair the true number is twelve.

**Paper, for precision:**

5. Section 8: "where $V_{\mathrm o}^2$ is the same product of plaquettes at coupling $2\beta$." → "where $V_{\mathrm o}^2$ is $(c_0(2\beta)/c_0(\beta)^2)^2$ times the same product of plaquettes at coupling $2\beta$."
6. Section 8: "are cut at energy $20$ instead" → "are cut at energy $20$ ($21$ for the kind with odd energies) instead".
7. Section 8: "Nothing of the first is called or copied" → "Nothing of the first is called; nine short lines (the list of couplings, the triangle condition and similar) are the same".
8. Section 7: "with $\int V^2|a|^2$ from the same table at coupling $2\beta$" → add "(for a twisted layer the parts with odd characters are taken with their absolute value)".

**Note R138:**

9. Section 3: "let n[a] = ∫V²|a|². It is read from the same table at 2β." → add: "V includes the twist of the layer. The table gives the parts with even and odd characters; the sum of their absolute values covers both twists. The odd part can be negative for a general state, for example for two crossing lines coupled to outer spin 2."
10. Section 3: "An overlap is then wrong by at most (τ_aτ_b)^½." → "… at most (d_pτ_aτ_b)^½."
11. Section 5, third line: add "(closed table)".
12. Section 5, fifth line: "11,568 pairs per coupling; the largest relative difference at β = 0.93 is 7·10⁻⁵" → the numbers of finding 4.
13. Section 8, damaged copies: name the repair of the ninth control, and that no control touches the lower half, the suprema, the tails and the cover.
14. Section 9: this reading, with its label.

**Note R132, section 5:** "Level 12 decides 0.93." → as in item 1.

The words "separate" (paper, abstract) and "independent in their code … not in their authorship" (note) are fair as they stand. I found no overclaim about review: the paper says plainly that nobody outside has refereed it.

## 7. What I did not check

- The first program (Review 132), except the diagonal at 2β, the suprema and one run at β = 0.93. My verdict does not cover it.
- Condition y₁ ≥ 0 of finding 1: tested on the integer tables of the 20 couplings, not proved for other couplings. With repair 1 no proof is needed.
- Overlaps of energy 10 one by one; blocks with E = 6 and 8 only through the program's own comparison of axes and the counts. Sampling has no resolution there.
- log Z(4,4,4) and the ladder in the lower half: derived and recomputed; sampling is too coarse to test the upper bounds sharply.
- Suprema of all label sets of the slice: 14 at energy 12 only; the rest by comparison of the two programs.
- The compiler, Python and the 64/128-bit arithmetic.
- Statements about other people's work, priority, the owner's check and the history of the program (for example "six allowances that were too small", "did not move by more than 10⁻⁵"): [R].
- The outside literature: not opened.

I opened the earlier reading of Review 132 at no time.
