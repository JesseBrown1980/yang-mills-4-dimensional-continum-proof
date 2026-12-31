# Review 138: a second program for the box number, 0 < β ≤ 93/100

Date: 2026-12-30, **corrected 2026-12-31 after a second reading** (section 9). It is one more check of the node YM4-BOX-R132, which keeps its status **DRAFT_CHECKED** and its class **PROOF CANDIDATE** (homogeneous SU(2) Wilson action, fixed lattice spacing). No node is added.

**What this is.** [Review 132](NOTE-YM4-BOX-R132-20261228.md) had one chain of programs. This is a second one. It uses integers only, is written anew and gives the same result:

| Range | Box number, second program | First program | Limit | λ₁/λ₀ on every even cubic slice of side ≥ 4 |
|---|---|---|---|---|
| 0 < β ≤ 23/25 | e(2) ≤ 0.0356154 | 0.0357507 | 359/10000 | ≤ 835/1000 |
| 23/25 ≤ β ≤ 93/100 | e(2) ≤ 0.0424182 | 0.0421676 | 425/10000 | ≤ 950/1000 |

**What it is not.** It is not an outside review, and it is not a second proof. Author of both programs: the same AI (Claude), working for Jesse Daniel Brown. The inequalities are those of Review 132, so an error in them would hit both. Programs test arithmetic. **No external review exists.** YM4-27S, YM4-27, YM4-Q10 and the continuum stay OPEN.

## 1. What is shared and what is not

| | First program (Review 132) | Second program |
|---|---|---|
| Plaquette weight | cut above label 9 in all 24 faces, with allowances | true weight, no cut |
| Sum between the even and the odd faces of a layer | row by row, finite because of the cut | all states to energy 20; the rest from completeness (section 2) |
| Insertions of S | tables cut after the multiplication, own allowance | exact coefficients, no such allowance |
| Errors | added in the final program | added state by state inside the sums, which are printed as upper bounds |
| 9j symbols | rows, 6j table with 2⁻⁶⁰ | columns, own 6j table with 2⁻⁶², exact orthogonality test |
| Suprema (Lemma P) | average over permutations of the strands | no average: a permutation only renames the pairings at one end of a link |
| Label sets on even subgraphs | list of subgraphs | sum over signs at the sites (characters of the cycle space) |
| Same sum along other axes | not compared | compared, 5,688 times per coupling (section 5) |
| Remaining eigenvalues | \|J\|² + \|c\|⁴/a² | \|J\|² (section 4) |
| Cells between the couplings | fixed list of widths, 105 cells | halving, 85 cells |
| Rounds | integer roots | interval logarithm and exponential |

**Shared:** the formula for W₀ₜ (Review 132, section 3), Temple's inequality, Lemmas E, P and D, the doubling, the open boxes, and Lemmas 1 to 3 of [Review 82](NOTE-YM4-BOX-R82-20261223.md) with the condition 121·rₙ ≤ xⁿ. The basis of the layer is also the same, because the plaquettes choose it: the couplings of neighbouring legs. The author wrote both programs and had read the first one again on the same day. So the two are independent in their code and in the points of the table, not in their authorship; the assembly and the lower half follow the same formulas in the same order. Nine short lines are the same in both directories (the list of couplings, the triangle condition of three spins, a loop over the axes, file handling); the test lists them and refuses any other. By the measure of [CHECKS-BY-METHOD](CHECKS-BY-METHOD.hbp) (runs of 15 words, names left out) the two have 10 percent of their pieces in common, Python and C alike; the limit there is 40.

## 2. The table of a layer without a cut in the labels

V = V_e V_o is the product of the two even and the two odd plaquette weights of a layer. Let P project on the label sets with energy ≤ 20 (21 for the odd kind). P is diagonal in the labels, so it commutes with the recoupling at the sites. For unit vectors d, a

 |⟨d|V|a⟩ − ⟨d|V_e P V_o|a⟩| ≤ ‖(1−P)V_e d‖·‖(1−P)V_o a‖,  ‖(1−P)V_o a‖² = ⟨a|V_o²|a⟩ − ‖P V_o a‖².

V_o² is the product of the same two faces with the weight w² = (c₀(2β)/c₀(β)²)·w_{2β}. Its diagonal elements are finite sums over the character label n, because two labels k ≤ 10 couple only to n ≤ 20. So the lost norm is known, not estimated. V_o keeps the couplings in its own tree, so for all unit vectors with the same labels the largest lost norm of the basis states is a bound.

Insertions: with S = S_e + S_o on the layer, SV = (S_eV_e)V_o + V_e(S_oV_o), and the second insertion has three terms with factors 1, 2, 1. Each term has its own lost norms, from the coefficients of sᵐw² up to m = 4.

**One face.** Multiplication by χₙ round a face is the product with the closed state that has label n on the four links. So faces and products of states use the same function, a unitary 9j symbol per pair of legs and (Π(k+1)(k′+1)/(k″+1))^½ for the links. The sign of that closed state against χₙ is fixed by χ₁χₙ = χₙ₊₁ + χₙ₋₁. The one sign left over, χ₁ → −χ₁ in all horizontal faces at once, is the substitution U → −U on one row of links in each layer and changes no sum of squares.

## 3. Pairs that are left out

For a function a of a layer with outer spins p let n[a] = ∫V²|a|², with the twist of the layer in V if there is one. It is read from the same table at 2β. The table gives the parts with even and with odd characters round one face; n[a] is taken as the sum of their absolute values, which covers both cases. The odd part can be negative: for two crossing lines coupled to outer spin 2 the twisted value is larger than the untwisted one by a factor up to 1.54. The pairs (I,I′) with E_I + E_I′ ≤ e are summed, e = 10, 9, 10, 10. For the others Σ K_IK_I′x² ≤ n[a]·Θ with

 Θ = u^(e+2)·(Σ_{E′≤6} ϱ_I′ + Σ_{E≤6} ϱ_I) + u^m·Σ_{E′≥8} K_I′ϱ_I′,  m = 8 (7 for the odd kind).

- I′ up to 6: for fixed I′ completeness in I gives Σ_I x² ≤ n[a]·sup|φ_I′|².
- I up to 6: for fixed I completeness in I′ gives Σ_I′ x² ≤ n[a]·sup Σ_m|φ_{I,m}|²/d_p. By the argument of Lemma D the sum over all I with the same labels is at most Π(n+1)·min over the two classes of sites of Π dim·(p+1), divided by d_p.
- Both larger: K_I ≤ u^m and the first item again.

With one insertion K_IK_I′ gets the factor E/β + 16u, and the horizontal faces cost 2·4·Θ, since |S| ≤ 4 on a layer. An overlap is then wrong by at most (d_pτ_aτ_b)^½, τ_a = n[a]·Θ. For products s·a in the blocks n[a] is multiplied by sup|s|².

In ∫W, ∫WS, ∫WS² and ∫W² the pairs with a layer state above energy 10 are bounded in the same way. The factor of the second insertion is κ² + 16κ + 80, because I″/I ≤ 1 + (ν/β)² gives at most (E/β + 16u)² + 16 for the vertical faces.

## 4. From the slice to the box

- **Top eigenvalue.** Temple with v = 1 + α·Σχ₁(p), one fixed α near 2.3·u⁵ for each coupling. (T−λ₁)(T−μ) ≥ 0 on the spectrum if μ ≥ λ₂, and λ₂ ≤ |J| by the min-max principle.
- **The other eigenvalues.** T ≥ 0 gives T² ≤ λ₁T, so λ₁ ≥ ⟨1,T²1⟩/⟨1,T1⟩ = (a² + c²)/a with a = ⟨1,T1⟩ and c² the rest of |T1|². Hence Σ_{i≥2}λᵢ² = a² + 2c² + |J|² − λ₁² ≤ |J|² and Σ_{i≥2}λᵢ⁴ ≤ |J|⁴. The first program carries |c|⁴/a² in addition, which is not needed.
- **Flux sectors.** With A the 4×4 block of the straight lines, B the block to the rest and D the rest, Tr T⁴ ≤ (‖A²‖+‖B‖²)² + 2‖B‖²(‖A‖+‖D‖)² + (‖B‖²+‖D‖²)².
- **Lower half, cover, rounds:** written again from the formulas of Review 132, section 6, and Review 82, section 2. In a cell the chord minus 768·log c₀ is concave and is replaced by its tangent at the left end; (log c₀)′ = I₂/I₁.

## 5. Tests built into the programs

| Test | What it would show |
|---|---|
| Orthogonality of the 6j symbols, exact fractions, 3,724 sums | a wrong symbol |
| Every recoupling matrix orthogonal; every face matrix symmetric | wrong phases or factors at a site or a link |
| ⟨d\|V\|a⟩ = ⟨a\|V\|d⟩ within the allowance (closed table), for no, one and two insertions, two twists | wrong recoupling, or a lost norm that is too small: the two are different sums |
| First element: Σaₙ⁴ and its first two derivatives, with and without twist | wrong weights or insertions |
| **The same class of states seen along other axes:** intervals (sum ± allowance) must meet. Per coupling 3,456 comparisons of a sum with vertical links against one without, and 2,232 others with another vertical axis. At β = 0.93 sums above 2⁻²⁰ differ by at most 7.5·10⁻⁵, smaller ones by at most 1.1·10⁻², always inside the allowance | a wrong factor d_p^½, a wrong product, a wrong sign, a wrong multiplicity |
| Numbers of states and of pairs in every column and block | a missing class |
| Every 9j error below a fixed bound, every sum below 2⁶² | rounding or overflow |
| No lost norm negative, box number not negative | a wrong sign in the recoupling, a lower bound that is too large |

The fifth line tests the point that Review 132 names first under "where a reader should push": the same number is found once with vertical links and once without.

## 6. Rounding

Unit 2⁻⁵⁴, products in 128 bits. A 6j symbol is wrong by less than 2⁻⁶², a unitary 9j by at most 96 units (tested for each value). The error of an element of a face matrix is summed up along with it. An entry of the table is wrong by at most

 8·9·[R²·(4·(2ME+4) + 4M²(4·96+8) + 4) + Y(2ME+4) + 4R + 64] + 8(v+1)(4·96+8) + 64 units,

E, M, R = largest error, entry and absolute column sum of the face matrices, Y = largest absolute sum of an intermediate vector, v = largest entry of the table. The program measures them. At β = 0.93 this is 1.1·10⁻⁸ for the closed table. The sums over pairs get 20u² + 2u + 2 units per pair (u = largest overlap factor), with one insertion 200u² + 45uu₁ + 8(u+u₁) + 8.

While this program was written, its first version had six allowances that were too small (a maximum that was not carried over, a running bound for the 9j symbols, a factor for the higher orders, the rounding of the lost norm, a₀ stored one unit too low, an unsafe cache for two threads). The author found them on reading the code again on the same day, before the freeze. The bounds did not move by more than 10⁻⁵ through them.

## 7. Result

| β | log Z(2;4,4,4) ≤, second | first | log Z(4;4,4,4) ≥, second | first | e(2) ≤, second | first |
|---|---|---|---|---|---|---|
| 500/1000 | 0.0074482 | 0.0074617 | 0.0147164 | 0.0147164 | 0.0001800 | 0.0002070 |
| 560/1000 | 0.0145335 | 0.0145493 | 0.0286290 | 0.0286290 | 0.0004378 | 0.0004696 |
| 610/1000 | 0.0240301 | 0.0240478 | 0.0472012 | 0.0472012 | 0.0008589 | 0.0008944 |
| 650/1000 | 0.0348744 | 0.0348932 | 0.0683289 | 0.0683289 | 0.0014198 | 0.0014573 |
| 690/1000 | 0.0494578 | 0.0494765 | 0.0966315 | 0.0966315 | 0.0022841 | 0.0023214 |
| 720/1000 | 0.0634085 | 0.0634256 | 0.1236030 | 0.1236030 | 0.0032139 | 0.0032482 |
| 750/1000 | 0.0804429 | 0.0804564 | 0.1564111 | 0.1564111 | 0.0044746 | 0.0045016 |
| 775/1000 | 0.0973619 | 0.0974480 | 0.1888649 | 0.1888649 | 0.0058589 | 0.0060310 |
| 800/1000 | 0.1171097 | 0.1171940 | 0.2265746 | 0.2265746 | 0.0076448 | 0.0078133 |
| 820/1000 | 0.1351950 | 0.1352755 | 0.2609346 | 0.2609347 | 0.0094552 | 0.0096162 |
| 840/1000 | 0.1555505 | 0.1556250 | 0.2993746 | 0.2993747 | 0.0117263 | 0.0118752 |
| 860/1000 | 0.1784427 | 0.1785086 | 0.3422320 | 0.3422321 | 0.0146532 | 0.0147850 |
| 875/1000 | 0.1974841 | 0.1975424 | 0.3774797 | 0.3774799 | 0.0174884 | 0.0176048 |
| 890/1000 | 0.2183598 | 0.2184102 | 0.4155472 | 0.4155475 | 0.0211723 | 0.0212729 |
| 900/1000 | 0.2334465 | 0.2334921 | 0.4425602 | 0.4425605 | 0.0243326 | 0.0244235 |
| 910/1000 | 0.2496242 | 0.2496659 | 0.4709255 | 0.4709259 | 0.0283228 | 0.0284058 |
| 915/1000 | 0.2581810 | 0.2582212 | 0.4856262 | 0.4856266 | 0.0307356 | 0.0308156 |
| 920/1000 | 0.2670909 | 0.2671298 | 0.5006775 | 0.5006779 | 0.0335042 | 0.0335816 |
| 925/1000 | 0.2763934 | 0.2764315 | 0.5160828 | 0.5160833 | 0.0367040 | 0.0367797 |
| 930/1000 | 0.2861368 | 0.2861740 | 0.5318451 | 0.5318456 | 0.0404283 | 0.0405023 |

All numbers: [`EXPECTED-YM4-R138-SECOND-20261230.hbp`](EXPECTED-YM4-R138-SECOND-20261230.hbp). The second program needs about seven minutes on two processors for everything; the output does not depend on the number of threads (tested with 1, 2 and 4).

## 8. Checks from outside the program

- **Against the first program:** every coupling, the numbers of states, the suprema class by class (166 classes to energy 12; the second bound is never larger, up to its rounding, and in ten classes of energy 12 smaller, because Lemma P is evaluated where the first program falls back on Lemma D), the ranges, and the rounds for seven pairs of box number and rate, three of them impossible.
- **Damaged copies:** `tests/test_ym4_review138.py` changes one line at a time, in 22 copies, and asks for β = 47/50 and for three rates or box numbers that are too good. All are noticed. 15 copies are refused by a test inside the program or miss the limit. 7 are seen only because the result differs from that of the first program by more than the allowances explain: they concern the lower half, the suprema, the tails, the allowances and Temple's inequality. **The tests inside the program are strong for the overlaps, the products and the counts, and say little about the inequalities.** Five damages of the second reader's list passed even this comparison; one is refused now (a wrong sign in the 9j sum), the other four drop or shrink small allowances by hand and move the bound by less than 2·10⁻⁵. Only reading finds such an error. The [targets](TARGETS-YM4-R138-REV3-20261231.md) were frozen before the changed programs were imported.
- **The measured values of 29 December** (Monte Carlo, floating point, support only): log Z(2;4,4,4) = 0.2695(5) at β = 0.93, below this bound as it must be.

## 9. Review

Written by an AI (Claude) at the direction of Jesse Daniel Brown. **No external review, and no human review of this program is recorded.** The checked range 0 < β ≤ 93/100 rests on Review 132 and the owner's check of it, not on this note.

**Second reader, 31 December 2026** ([report](../../reviews/138-SECOND-READING-20261231.md)): a separate AI agent of the same kind as the author, with its own derivations and its own programs, asked for by the owner. Verdict: *correct after the listed repairs; no printed number of the receipt is wrong*. What it found and what was done:

| Finding | Repair |
|---|---|
| n[a] came from the table without twist also for a twisted layer. That needs an odd part that is not negative. The note did not say so and the program did not test it. It holds for all basis states used, at all 20 couplings, but not for every state | the sum of the absolute values is used; all sums are byte-identical |
| A negative lost norm was set to zero silently | refused now; never happened in the undamaged program |
| The comparisons along other axes were counted as 11,568. That number contains comparisons of an entry with itself and of mirror images | only comparisons with another vertical axis and another entry are counted: 3,456 + 2,232 |
| One of the thirteen controls stopped at a typing error of the test and was counted as noticed | repaired; a copy that stops without a refusal is an error of the test now |
| The controls did not touch the lower half, the suprema, the tails and the allowances | nine damages of the reader added; the suprema are compared in both directions |
| Four false statements of fact in the first version of the [paper](../../paper/su2-gap-093/paper.pdf) (level 12, the 166 classes, the comparisons, the thirteen copies) | corrected in the paper; none was used in the proof |

The repaired text and programs were not read again.
