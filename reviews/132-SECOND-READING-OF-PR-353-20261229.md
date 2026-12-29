# Second reading of YM4-BOX-R132 (note of 28 December 2026, corrected 29 December)

> **How this reading was made.** The repository owner asked on 29 December 2026 for an agent as second reader. The agent got a clean copy of commit `ab1ee0c8`, not the author's
> working files, and was asked for its own derivations and for a computation that could contradict the bounds. It is the same kind of model as the author. The text below is its
> report, unchanged except for the location of its programs, which were kept outside the repository because they use floating point. Section and line numbers refer to the second
> version. The repairs it asks for (F1 to F8) are carried out in the [note](../docs/certificate-atlas/NOTE-YM4-BOX-R132-20261228.md), sections 4, 6 and 11.

The reader is an AI (Claude), the same kind of model as the author. This is not an external review and not a human review. Shared blind spots are possible.

## Verdict

**Correct after listed repairs**

One inconsistency in the argument (F1) and one missing small allowance (F2), both in section 4 of the note. F1 needs two exponents changed (32 to 96, 16 to 48). I ran the whole cover with the changed exponents: both ranges, both limits, the numbers of cells and both ratios stay the same. The other findings concern text or missing reasons.

| Largest cell value of e(2) | As published | With F1 repaired | Limit |
|---|---|---|---|
| 0 < β ≤ 0.92 (91 cells) | 0.0357501 | 0.0357506 | 0.0359 |
| 0.92 ≤ β ≤ 0.93 (14 cells) | 0.0421655 | 0.0421675 | 0.0425 |

## Coverage

"Re-derived" is used only where I did the derivation myself.

| Item | Part | Mark |
|---|---|---|
| 1 | Review 82 Lemmas 1, 2, 3; one round; doublings; all sectors in the trace; positivity of T; limit 425/10000 with ratio 95/100 | re-derived and agrees |
| 1 | rounds.py line by line; own 50-digit evaluation gives n = 63 and n = 97 | re-derived and agrees |
| 2 | W_0t with d_p^(1/2), sign eps, W_st, multiplicities 4, 4, 4, 8 and d_p = 4, 4, 4, 3 | re-derived and agrees; also checked numerically |
| 2 | Face element with (−1)^n, 6j and 9j phases, fusion coefficients | checked numerically only |
| 3 | Pairs left out (tau, tau0, near and far pairs of Z_3) | re-derived and agrees |
| 3 | Cut of the labels above 9, exponents 32 and 16 | re-derived and **does not agree** (F1) |
| 3 | Labels from 24 on | re-derived and agrees; one small gap in the reason (F8) |
| 3 | States with E ≥ 12 in the column | re-derived and agrees |
| 3 | Insertions (18, 424, c1, c2) | re-derived and agrees, except the cut of the inserted weight (F2) |
| 3 | Error constants of layer.c and `errors` in overlap.c (2800, 11210, 802, 120, FERR, 27) | re-derived and agrees |
| 3 | "Rounding of the products" (7, 15, 112, 2496, 274, 8964, 325, 302, 17 and the forms in Z_3, overlaps, column, blocks, int W²), and that the programs use them | re-derived and agrees; nothing else of this kind found |
| 4 | Lemma E as used | re-derived and agrees |
| 4 | Lemma P with the symmetrisation step | re-derived and agrees; fields tested |
| 4 | Lemma D, including chains of even length | re-derived and agrees; fields tested |
| 4 | Numbers of states, label sets, states per sector, sums of suprema for E = 4 to 12 | checked numerically only (own programs): identical |
| 4 | Tail from E = 14 | re-derived and agrees |
| 5 | Temple with mu = \|J\|; rest of the trace; flux blocks | re-derived and agrees |
| 5 | Kernel bound of the 2×2 layer | re-derived and agrees |
| 5 | Doubling formula with twists | re-derived and agrees; checked numerically |
| 5 | Lower half: shifted couplings, trial vector, 256, 256, 64, 16, 4 and 24, 6, 16, 32, 192, 1536; hypercube, cube, ring, ladder, torus | re-derived and agrees |
| 5 | Between the couplings: chord, slope, monotonicity | re-derived and agrees (reason for monotonicity missing in the note, F3) |
| 6 | final.py, sums.py, cover.py, params.py, overlap.c, square.c, states.c, graphs.py, rat.py, weights.py: roundings and gates | read line by line against my derivation, agrees, except F1 and F2 |
| 6 | layer.c, sup2d.py | read; results checked numerically |
| 6 | sixj.py | read but not re-derived; used results checked numerically |
| 7 | Replay | done: identical (see below) |
| 8 | Independent computation | done (see below) |

## Findings

### F1. The cut weight w′ is not one and the same operator (section 4, "Labels above 9 in a face"; final.py lines 202 and 311)
**Kind: error in the argument. Repairable. The numbers change by 2·10⁻⁶.**

- The note cuts only the 4 + 4 horizontal faces of a slice and says that all statements are made for this cut weight.
- "Horizontal" depends on the axis chosen as vertical. `Sums.column` and `Sums.block` rename the axes for every class of states, so different entries W_0t and W_st belong to different cut weights W′. The Z lines use one fixed axis.
- Temple's inequality, \|c\|², \|J\|² and the bound of the rest need all entries from one operator. As written they mix up to three operators that differ by relative amounts of order x, about 4·10⁻⁹.

**Repair.** Cut all 24 faces of the slice at label 9.

1. This weight W″ is symmetric under the renaming.
2. All pairs summed explicitly have labels of at most 5, so the K_I in the program are already those of W″.
3. The bounds for the missing pairs only use K″_I ≤ K_I.
4. The comparison with the true weight then involves 4·24 faces in Z(4;2,2,2) and 2·24 in ∫W²: exponents **96 and 48** instead of 32 and 16.

**Effect.** At β = 0.93, x = 3.88·10⁻⁹ and e(2) goes from 0.040500192 to 0.040502178. The largest cells are in the table above.

### F2. The inserted weights s·w and s²·w are cut after the insertion (weights.py `rows`, used by layer.c)
**Kind: missing allowance. Repairable. The effect is negligible.**

- The rows for one and two insertions hold the coefficients of s·w up to label 9. For the operator with the cut weight one needs s·w′, which differs in labels 9 and 10.
- The difference is at most 1.5·10⁻⁸ in the supremum norm per face, about 4·10⁻⁸ relative to the weight. The note has no allowance for it.
- It enters only through the trial vector, with α ≤ 0.0019. My crude bound for the effect on e(2) is 1.3·10⁻⁶ at β = 0.93.
- F1 and F2 together are below 4·10⁻⁶. The margins are 1.5·10⁻⁴ and 3.3·10⁻⁴.

**Repair:** one sentence and one added term, or this estimate in the note.

### F3. "The normalised Z increases with β" has no reason in the note (section 6)
**Kind: text only.** The statement is true, but single terms of the character expansion in four dimensions need not be positive, so it is not obvious. Reason: take a direction as time. K has eigenvalues Π aₙ(β), which increase in the couplings of the planes containing that direction, so all eigenvalues of W^½KW^½ increase. Raise the couplings direction by direction.

### F4. "About 130" is not the value used (section 4, Insertions)
**Kind: text only.** The factor c in `params.py` is 180.5 at β = 0.93 and 484 at β = 0.5. The needed values are 22/β + 16u = 27.2 and 46.0, so the program is on the safe side.

### F5. The constant 27 in overlap.c (`xerr`) is not tested
**Kind: text or program hygiene.** It bounds sup V = (e^β/c₀)⁴ = 26.979 at β = 0.93. It fails just above that, with 27.83 at β = 0.94, the coupling used in one control. No claimed number is affected: the largest entry of the closed table is 1.23, and the claimed range ends at 0.93. A test in the program would be better.

### F6. Facts used without being stated
**Kind: text only.** I checked each of them.

- J ≥ 0 is needed for Σ_{i≥2} λᵢ² ≤ \|J\|² + \|c\|⁴/a² and for the split of ⟨c,Jc⟩ in `ladder` and `torus`. It holds because T ≥ 0.
- ∫W² for a twisted weight is at most the untwisted value. This is used for all 8 twists. It follows by choosing the vertical axis suitably.
- `ladder` uses 48 = 16·3 for the states of energy 6. There are exactly 16 (own enumeration), and the factor 3 is safe because 1 + 3a₂(2β) < 1.4.

### F7. Coupling of the ladder tail
**Kind: text only.** `ladder` bounds the rungs with the larger coupling s in the tail. This is correct because s ≥ w; the reason stands only in a comment.

### F8. Steps with label 12 or more in the ring sums
**Kind: text only.** The program covers them by 2⁻¹⁰⁰, but the stated test concerns labels from 24 on. They enter with a₁₂⁴, about 7·10⁻⁵⁶, so the cover is ample.

## Replay

| What | Result |
|---|---|
| `tests/test_ym4_review132.py` | output byte-identical to the frozen test receipt |
| `cover.py`, all 20 couplings, in four parts | all 20 NODE lines identical to the frozen receipt |
| Cells, with `cover.cover` and `rounds.rounds` on a second run of all sums (not `--full` in one piece) | 91 cells, 0.0357501, n = 63; 14 cells, 0.0421655, n = 97: as in the receipt |
| Same with exponents 96 and 48 | 91 cells, 0.0357506; 14 cells, 0.0421675 |

## My independent numbers

Floating point, support only. The Monte Carlo program was first tested on two-dimensional tori (plain and twisted) and on the free cube, where the exact answer is known. log Z comes from integrating ⟨S⟩ over β, so the values at 0.5, 0.75 and 0.93 of one lattice are correlated. Errors are one standard deviation.

### Box quantities

| Quantity | β | Certified | Measured | Distance |
|---|---|---|---|---|
| log Z(2;4,4,4) | 0.5 | ≤ 0.0074617 | 0.00757(29) | 0.4σ above the bound, not significant |
| | 0.75 | ≤ 0.0804563 | 0.0786(4) | right side, 0.0018 |
| | 0.93 | ≤ 0.2861730 | 0.2695(5) | right side, 0.0167 |
| log Z(4;4,4,4) | 0.5 | ≥ 0.0147164 | 0.0143(3) | 1.5σ below the bound, not significant |
| | 0.75 | ≥ 0.1564111 | 0.1551(11) | 1.2σ below the bound, not significant |
| | 0.93 | ≥ 0.5318456 | 0.5353(14) | right side, 0.0034 (2.5σ) |
| e(2) | 0.93 | ≤ 0.0405002 | 0.0037(17) | right side, 0.037 |

The leading strong-coupling term 4096u⁶ of log Z(4;4,4,4) is 0.014688 at β = 0.5, close to the certified lower bound 0.014716. The bounds are tight there, and Monte Carlo of this size cannot separate them from the true value.

### Z(4;2,2,2) by number of twists

| β | Twists | log of the certified bound | Measured | Estimate from below, from the repository's sums |
|---|---|---|---|---|
| 0.93 | 0 | 0.13519 | 0.13341(14) | 0.13104 |
| 0.93 | 1 | 0.09097 | 0.08889(28) | 0.08736 |
| 0.93 | 2 | 0.04786 | 0.04626(15) | 0.04474 |
| 0.93 | 3 | 0.00579 | 0.00455(28) | 0.00314 |
| 0.75 | 0 | 0.04770 | 0.04777(10) | 0.04731 |
| 0.75 | 2 | 0.01046 | 0.01058(10) | 0.01025 |
| 0.5 | 0 | 0.007511 | 0.007585(59) | 0.007493 |
| 0.5 | 2 | −0.000035 | 0.000018(66) | −0.000046 |

- At β = 0.93 all four bounds are on the right side, by 4 to 13σ.
- At β = 0.5 and 0.75 the measured values for 0 and 2 twists lie 0.7 to 1.2σ above the bounds. That is compatible with bounds that are nearly exact there. The first, shorter run for 2 twists at β = 0.5 was 2.3σ above; the longer run removed this.
- The remaining values at β = 0.5 and 0.75 come from the shorter runs only. One twist: 0.00359(15) against 0.00373 and 0.02854(22) against 0.02899. Three twists: −0.00357(16) against −0.00380 and −0.00755(25) against −0.00787, both above the bound by 1.3 to 1.4σ.
- My leading series for 2 twists, −8u⁴ + 512u⁶, gives −0.0000382 at β = 0.5, consistent with the certified value.
- Doubling formula at β = 0.93 with the measured z: 0.2794(12), which is above the measured 0.2695(5), as it must be.

### The slice and the overlaps

| Check | Result |
|---|---|
| log of ∫W, 4 twist classes, three couplings | all within 1.8σ, errors 3 to 5·10⁻⁵ |
| ⟨S⟩ at β = 0.93, 4 twist classes | agree within 2σ (about 10⁻⁴ relative) |
| Sums of K_sK_tW_st² over all 54×54 neutral states of energy 4, 21 classes, no twist | ratio measured/repository between 0.998 and 1.004 |
| Same with 1, 2 and 3 twists | classes above 10⁻⁵ agree to 0.12 %, those between 10⁻⁷ and 10⁻⁵ to 0.4 %, smaller ones within noise |
| 128 loops with 2+2+2 links, Σ K W² | 1.5712·10⁻⁴ against 1.5695·10⁻⁴; twisted values also within 0.12 % |
| One time step, log Z | 0.0534(1) against 0.0533648 from the column sums |
| ∫W² at β = 0.93 | 152.53(6), certified ≤ 153.393 |
| Z(2;2,2,2), 0 and 3 twists | consistent with the two-sided bounds from the sums (largest deviation 2σ) |
| Renaming of the axes: states with vertical links (px, py, pd, p2) against states without (c) | 240 block identities and all column identities hold; largest difference 1/280 of the stated error. p2 carries 75 % of class (4,0,2), so a wrong d_p there would show |
| Closed table at β = 0.93 | asymmetry 6·10⁻¹⁶ (allowed 10⁻⁸); eigenvalues within the range of V |

### Lower half, uniform coupling 0.93

| Piece | Repository | Measured |
|---|---|---|
| Hypercube with free ends, log Z | ≥ 0.004131 | 0.004111(20), 1.0σ below; the leading term 32u⁶ = 0.004102 |
| Ring | 0.002055 | 0.002019(42) |
| Ladder (I,4,4) | ≤ 0.008264 | 0.00823(14) |
| Torus 4³ | ≤ 0.033984 | 0.0331(3) |

The first, shorter run for the hypercube was 2.3σ below the bound; the longer run gives the value in the table. Every kept term of that lower bound is positive, so the bound does not depend on this measurement.

### States, suprema, rounds

- **States:** own enumeration for E = 2 to 12 in all eight sectors gives the same label sets and states, including 54, 368, 6423, 74712 and 6,946,688, and the pair counts 492, 5616, 336.
- **Suprema:** own program for Lemmas P and D: all 166 classes for E = 4 to 12 agree with `states.c`, relative difference at most 3·10⁻¹³.
- **Fields:** 390 label sets with energy 4 to 12, random fields and ascent: no violation, and equality is reached. The layer states up to energy 6 also show none (sum of suprema 1861, as in the program).
- **Rounds:** 400,000 random spectra drawn, those with radius up to 1/4 tested against Lemmas 2 and 3: no violation. In the two-dimensional Ising model the predicted bounds hold at five couplings, as long as the radius stays below 1/4.

### Programs (kept outside the repository)

| Program | Purpose | SHA-256 |
|---|---|---|
| mc.c | Monte Carlo, general box, twists | e4ee785d214a31e399cf116480d349c6ac258d82c384996273e47ec39f25472f |
| obs.c | matrix elements on the slice | e001566eee9206bef1fcee019bc7f998e5951887015a4183ec90f1bb9169b4db |
| count.c | count of states | 0446ab934ca20b454a1575ea97a32fa4aa8d06aba6da293db87f9d251a7594ee |
| sup_own.cpp | Lemmas P and D | 4ae927e48e9bc4d42df1d7ec82b289f2aa78f4fad92c58b3dbd564c6c7ed77e6 |
| fields.py | random fields | 0f7ce6855c56833d8ea86dcfdb69e0b925d2fa7a23a58ef302f9384f3f48d95e |
| rounds_own.py | rounds | ee6599aa15540ba747b690e0a5d84baaf43a80e6e6163b7dd9b780fa1cf1ec26 |
| lemmas_seq.py | Lemmas 2 and 3, Ising | ab53999f6089dca83cbc29ab487aa0854920705c37868ff0bf35707bcd13f8f5 |
| integ.py | integration over β | 264ff0568df2bac7808fd65e15ace2074d899bbc84344ac41343d529a1282232 |
| combine.py | joint fits | 8cbe1563ec3840cd5f159c3b63b0bd5ea1561785c535c2ecb7a7a10ae82df2e4 |
| known.py | test of mc.c on exact cases | 7fa67dd1c6a360d33dc85408f016f5f0bd66a5bf414fea34e36b8aa1dd8c802e |
| gcheck.py | ∫W² | f8ede4897cc508185cfb49f691551d8850978ecbadd7888859c1acb2f86dd685 |
| small_graphs.py | ladder and torus states | 5c97d9357ac43ab39cc0c35380f4722c78016a59797bfd81185f22806e502017 |
| axes.py | renaming of axes, reads overlap.c output | b839413cc6923ab4caf8c67fceff689b8be1cebb04018c2fe9da6762f1cf9e1d |
| layer_sup.py | layer suprema, compares with sup2d.py | f80e8453e94e41b8c12a36be3ee3d7dae9ee2bccc7f832f8827a674c59b97621 |
| dual.py | replay with both sets of exponents, uses the repository's code | 1d74dc64daaf7a7f345266597c34914c61d46220b32ae5d0adf6fa9454ec0b11 |
| final96.py | final.py with exponents 96 and 48 | 55d9f1218b0df53ed6d1c37352f0d3f2799d89320a946d56a3d41cc78b6bd26e |

The first twelve share no code with the repository. `axes.py` has its own code but reads repository output; the last three use repository code.

## What I could not check, and what stays assumed

- **Phases of the 6j and 9j formulas:** not derived on paper. The support is numerical: my slice measurements, the renaming of axes, the symmetry of the table.
- **Column classes with E = 8 and 10, and blocks with E = 6 and 8:** no direct measurement of their own. They are covered by the renaming identities, the counts and the sums Z(I×2³) and Z(2;2,2,2).
- **Tight region:** at β = 0.5 and 0.75 my statistical errors are larger than the distance between bound and true value for several quantities. There I can only say that nothing contradicts the bounds.
- **Monte Carlo** is a search for a counterexample, not a proof.
- **Trusted:** the C compiler, 64/128-bit integers, Python integers.
- **Not used and not checked:** the outside program named in the note, and the parts of Reviews 82, 85 and 93 on which this note does not rely.
- **Checkout:** no file of the repository was changed; all 14 program hashes match the pins. A folder `tests/review132/__pycache__` with four compiled files appeared there at 11:37:50 during my session. I cannot say which process wrote it, and I left it in place.
