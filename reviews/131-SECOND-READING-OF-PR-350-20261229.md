# Second reading of Review 131 (Theorem U40, fine angles up to 1/40, floor 1/10)

> **How this reading was made.** The repository owner asked on 29 December 2026 for an agent as second reader of [PR #350](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/350). The agent got a clean copy of commit `fd091920`,
> not the author's working files, and was asked for its own derivations and for a test that could break the proof. It is the same kind of model as the author. The text below is its report, unchanged except for the location of its programs.
> Section and program names refer to the first version. The repair it asks for is carried out in the [note](../docs/certificate-atlas/NOTE-YM4-ANGLE-ONE-FORTIETH-R131-20261228.md), section 9.

29 December 2026. **I am an AI, the same kind of model as the author. This is not an external review and not a human review.**

## Verdict

**Correct after listed repairs**

One estimate in section 4 is false as written: the bound for squares across two faces. Both programs use it. The defect is 1.4 per cent of one charge, and the surplus already in the certificate covers it. After a one-line repair the proof stands, given the stated dependencies. I found no other mathematical error.

## Coverage

| Item | Status |
|---|---|
| 1a Squares, curl | re-derived and agrees; also checked numerically |
| 1b Pair term | re-derived and agrees; also checked numerically |
| 1c Squares across two faces | re-derived and **does not agree**; explicit counterexample to the estimate (Finding 1) |
| 1d Multiplier | re-derived and agrees; also checked numerically |
| 1e Mean condition | re-derived and agrees; also checked numerically |
| 1f Block condition | re-derived and agrees; the list in ε_e is complete; also checked numerically |
| 1g Corner bound | re-derived and agrees; also checked numerically |
| 2 Change of slice, (1), m | re-derived and agrees |
| 2 κ = 89/100 | projection argument re-derived; ‖E(fu)‖ ≤ 3.06δ read but not re-derived; all constants recomputed in floating point |
| 3 Gluing, facts 1 to 3, (3) ⇒ (2) ⇒ (1) | re-derived and agrees; counts also computed on the coarse torus of side four |
| 4 Programs | window131.py read in full; recon131.py read, less closely; final matrix and all splittings rebuilt with my own code |
| 5 Replay | done, in parts (see below) |
| 6 Own test | done |

## Findings

### Finding 1. The bound for squares across two faces is false. Repairable; the theorem survives

**Place.** Section 4, "Squares across two faces", and `put(i, s.delta, c, 1)` in `Model.charges` of `window131.py`. `Proof.rest` in `recon131.py` has the same charge.

**Claim in the note.** `(2 − cos θ)D²S_p = F_p² + J − (1 − cos θ)²Σ|v|²`, `J` with absolute row sums at most `sin θ`, hence `D²S_p − rF_p² ≥ −δΣ|a_ℓ|²`.

**My derivation.** On the components orthogonal to `n`, with `c = cos θ`, `s = sin θ`, `h = j − i`, the matrix of `D²S_p` has diagonal `c` and entries `e^{−iθ}` above it. That of `F_p²` has diagonal 1 and entries `1 − h/4 + (h/4)e^{−2iθ}`. So `J` has zero diagonal and, above it,

    J_ij = e^{−iθ}[ 2(1 − c) − i(1 − h/2)s ].

The real part `2(1 − c)` was lost. Each row sum is `2√(4(1−c)² + s²/4) + 2(1−c)`, about `θ + θ²`. At `θ = 1/40` it is `1.02625 sin θ`.

**The inequality itself fails, not only its proof.** The lowest eigenvalue of `D²S_p − (11/100)F_p²` at `θ = 1/40` is `−1.013865 δ`, about `−(δ + 0.555δ²)`. Explicit case: `U₁ = exp(e₃/40)`, `U₂ = U₃ = U₄ = 1`, signed velocities (complex, orthogonal to `e₃`) near `(0.5, 0.00625 − 0.49996i, −0.49984 − 0.0125i, −0.01875 + 0.49965i)`. Exact group elements and finite differences with 60 digits give `(D²S_p − 0.11F_p²)/Σ|a|² = −1.01386542 δ`.

**Repair.** Use Theorem W⁺ of Review 130 for one square. I re-derived it: `D²S_p ≥ F_p² − (θ + 2θ²)Σ|a|²`. Hence

    D²S_p − rF_p² ≥ −(δ + 2δ²) Σ_{ℓ∈p}|a_ℓ|².

**Effect on the certificate.**

* No new certificate is needed. A crossing link lies in exactly one window and in at most three such squares, so the extra charge is at most `3·2δ² = 3/800` per `|ã_ℓ|²`. The certified surplus is `1/50`. What is left is `13/800 > 0`.
* I also changed the charge to `δ + 2δ²` in a copy of `window131.py` and ran its integer window test with the same table. It still passes with the full surplus `1/50`. The splittings do not depend on this charge.
* The sentence "with `(1/50)Σ|ã|²` to spare" is not proved by the frozen programs as they stand. It is once the programs carry the corrected charge.

### Finding 2. The second program does not check the allowances. Text only

`recon131.py` derives the first-order matrices independently, but it takes every second-order allowance from the same formulas of the note. Its docstring says so. Finding 1 is a case where this made both programs wrong together. Section 6 should say plainly that agreement of the programs is no evidence for the allowances of section 4.

### Finding 3. A remark in section 6 is not reproduced. Text only

The note says the whole of (2) "stayed above 0.15 per `|ã|²`" on fields pushed towards the worst case. I computed the exact left side of the window inequality as a quadratic form, including link shares, return charge and the two-face charge `δ`. The search brought its lowest eigenvalue down to **0.084**. Without those three terms it is still 0.108. The expression (2) also subtracts the errors, so it is smaller. This is not used in the proof. The sentence should be corrected, or say which quantity and which variations were meant.

### Finding 4. Small points. Text only

* **`(13/50)h(σ_x² + σ_y²)`** needs `1 − Re S_v ≤ (13/25)σ_v²`, so `Re S_v > 0` and small `σ_v`. This is not stated, and the programs test only `ρ < 1/2`. It holds: `σ_v ≤ 0.062`.
* **Corner bound across the middle.** The note uses the smaller sum at the inner and outer corner. The programs use the sum through the corner itself, plus `g_p`, at all four corners. That is valid, since each corner is a middle corner for one of the two bases, and it is never smaller. The note and the program should state the same bound.
* **The mean `E n_P = 20/3`** in the bound for `|v|` is hard-coded in both programs, which check only the second moment. The value is right; I recomputed it.

## What I derived for the other items, in short

* **1a.** In the average over corners the rotation of `ã_i` is `½(η_{i−1} − η_{i+1})`, where `η` is the signed logarithm of the link. The terms in `h_i` cancel, so only `E_j`, `E_k` enter, with factor ½. The remainder is `½(2|x| + 2|y|)²`, which gives exactly `[…]Δ²/128`. Dropping `|X_c + Y_c|²` is safe because its coefficient is not negative.
* **1b.** Three cuts give `Φ·(v_i×v_{i+1})` at the common corner. The fourth gives its negative turned by the loop, which costs `δ²` after averaging. The half links cost `δΔ(d_i + d_{i+1})` and the change from `Φ` to `F_p` costs `δΔφ_i`. For opposite links the cuts are two and two, which leaves `2δ²`.
* **1d.** `⟨Cμ, V⟩ = 0` justifies replacing the scalar inside the pairing. The four errors are complete. The test in the tree with the face normal first gives 54 single and 54 double squares, `Σ2k = 72`, and mean square suffix cost `10.64 ≤ (10/3)²`.
* **1e.** `Im(V̄Z) = 0` gives `Z⃗ − v×Z⃗ = Z₀v`. `|(1 − v×)x|² = |x|² + |v×x|²`. `Re(pãS) = −ã·Im(Sp)`, with `|Im(Sp)| = |Im P| ≤ min(n_Pδ, D_PΔ)`.
* **1f.** At the wrong corner the difference is `−a⁻¹Ed⁻¹`, so the cost is `d_A + d_D`. Marking and moving axis letters leaves the uniform law. The formula for `2 Im M` and the bound `ρ²/2 + ρ³/7` hold.
* **Item 3.** On the torus of coarse side four, with random orientation of every window:
  * window maps are injective;
  * inner squares lie in 8 windows and one-face squares in 1, with shares adding to 1;
  * 54 squares per block are in no window (the two-face squares);
  * inner links lie in 8 windows, so `m/8` is right;
  * link shares add to 0, and the lent forms add to 0 (1e−17).
* **Item 4.**
  * The allowances, signs, class counts, `μ̄`, `δ`, `Δ`, `m` and `f` are those of the note, apart from the corner bound across the middle (Finding 4), where the program's value is the larger.
  * Roundings are in the safe direction or far below the eigenvalue reserves.
  * The positivity tests are sound: twice the reserve is taken off the diagonal, and the off-diagonal remainder is bounded by one reserve per row.
  * Shares, lending, positive amplitudes and symmetry of the tables are checked by the program. Everything else read from the table is a free parameter.

## Replay

| Run | Result |
|---|---|
| `window131.py` | receipt reproduced byte for byte (6 min 18 s) |
| `window131.py -O` | receipt reproduced byte for byte |
| `recon131.py` | receipt reproduced byte for byte (9 min 40 s) |
| 12 mutations, 2 damaged tables | 14 of 14 rejected, each with the expected message |

I did not run `test_ym4_review131.py` as one command, because of the ten-minute limit per run. I ran its parts with its own functions and lists. All pinned digests agree with the files. The checkout is unchanged.

## Numerical comparison

My window code is written from the notes and shares no code with the repository. Tables, strips and allowances were exported from the certificate as numbers. I recomputed the strips, their costs, `E_ℓ`, `ε_e`, `z_e`, the path vectors and `μ̄`, and they agree to rounding. My code was first tested against finite differences: `D²S_p` to 2e−9, `F_p²` to 7e−10, first and second variation of the path mean to 2e−10 or better.

Fields have largest plaquette angle exactly 1/40: noise, constant non-Abelian curvature, turning curvature, and fields pushed by conditional-gradient ascent on every class of link, site, square and corner (222 targets). The path terms were evaluated on the resulting fields and on 13 fresh ones, not pushed separately.

| Allowance | Largest true error / allowance |
|---|---:|
| Frame, `|h_ℓ| ≤ d_ℓΔ` | 0.990 |
| Strips, `E_ℓ` | 0.540 |
| Corner bound, section 3 | 0.909 |
| Curl, `c_i` | 0.930 |
| Pair term, neighbours | 0.745 |
| Pair term, opposite links | 1.000 (equality `sin²θ = δ²` to first order) |
| **Squares across two faces, `δ`** | **1.0139 (violated)** |
| Same, repaired `δ + 2δ²` | 0.966 |
| Strips from the block centre, `κ_v δΔ` | 0.547 |
| Block condition, `ε_e` | 0.602 |
| Block condition, `z_e` | 0.977 |
| Mean condition, row error | 0.891 |
| Mean condition, `|Z₀|` | 0.998 |
| Mean condition, `|v|` | 0.676 |
| Multiplier, all second-order errors together | 0.090 |
| Return, true `‖ω‖/‖b‖` against 0.89 (45 fields) | 0.656 against 0.89 |

**Whole window.** `X(U, μ)` is the exact form on the left of the window inequality, for all 1377 variations at once, with `|μ| = μ̄` turned to the worst direction. The smallest eigenvalue of `X − G` found is **+0.0463**. No violation.

**First-order part.** The derivative of `X` at the trivial field equals `Σ_pF_pA^p` of the certificate to 1.5e−7 or better (size up to 18) on three fields. This confirms the relative sign of curl and pair term.

**Splittings.** `G` rebuilt from the note's formulas agrees with the program's to 1.5e−11 in every entry, smallest eigenvalue 0.02112. All 15 `S^p`, all 15 `T^p` and `S^M` pass a floating-point eigenvalue test. The moved forms pass on samples.

## Programs, kept outside this repository because they use floating point

| File | SHA-256 |
|---|---|
| `ym.py` geometry, frames, path words | `34b77937c79093c9939879e204fc8a793fb70fdc5f9ac05e4df08b6d7ad1466f` |
| `exact.py` exact window form | `1475dfff317031deb2464fd1a9fd71522384fd3b7eb1643bf0156cf014955156` |
| `t1.py` finite-difference tests | `9c48bffbf626712ef7879b8f051734a19cd46135f07e1df02af4a19cf247b78f` |
| `t3d.py` first-order test | `9a09f7fe520a7d1fedc1d7483eed419886d53c86896d703e18d29e666187ded8` |
| `strips_own.py` strips and costs | `7af7d21cdecd8f618572e45697309a0b85c0d3090bfb7dc8f42886887b740deb` |
| `ownG.py` rebuild of `G`, splittings | `ee70e841edaeb6acab1383bb91432306f762ad1782f14dc4ab651e8ca008f980` |
| `allow.py` allowances against exact errors | `3009b5a68d4403932cfa2ddb1ce1a757bf8780f2c070cbfea049651377277f46` |
| `adv.py` adversarial search, allowances | `71aa0aaeb0824978e76541af97f1a9d5497dbaba913d0aebdd925906cce0a591` |
| `advwin.py` adversarial search, whole window | `16651f996969e7e727fbd3ff02a6a674184b0affd8e8bf81125a4f645236813e` |
| `final_ratios.py` table above, explicit counterexample | `c871480090d6e5f12624edd84d4e9c50a189ff11fdb90c71c8644ac90d64a16e` |
| `twoface.py` 4×4 matrices of Finding 1 | `d2c520a9b058ec48151491751ee167881fb9aefefc35406378391023fef24fe7` |
| `kappa.py` return constant | `be6448f498afdd07e747009ce706341159ef3559f3e1d37021ae3be0aa6a8370` |
| `glue.py` gluing on the torus | `e47397beb7391763a925bb7c0585829d7e5eedd064c8ab96949d8e361fc9e1b6` |
| `rest.py` images, face test, counts | `883a68b3e117f4525b269ac78e5df977bb02e8edba776e4ec9c9b8b04df52da9` |
| `window131_repaired.py` copy with the corrected charge | `41e757158a19c9836e13467968940e92648c748d92236dcfb9a5c94d976378ce` |

Seeds 11 and 12 of `adv.py` were run before I added an optional argument to it. The first round of `advwin.py` (seed 21) used a search gradient that lacked two small terms from the multiplier. The gradient only steers the search; the second round (seed 22) had it corrected and gave the same minimum. A third run of `adv.py` (seed 13) hit its time limit and gave no output; I replaced it by a run over the targets not yet covered.

## Not checked, and what remains assumed

* **D3M face estimate.** I re-derived the short argument given in the second reading of Review 129 and recomputed its two second moments. I did not review the D3M note as a whole.
* **Parts marked [S].**
  * Re-derived: the frame radius and `E_ℓ` for links that do not cross the face.
  * Read and checked numerically only: `E_ℓ` for crossing links.
  * `κ`: as in the coverage table.
* **Review 128, Result B** (the consequence with `4000 t^(−dist)`): only the arithmetic `N = 1265` was checked.
* **VOL14-C** was taken as described in the notes.
* **No constrained stationary background was simulated.** The window test uses arbitrary fields and multipliers with `|μ| ≤ μ̄`, which is more than the proof needs.
* The remark that the older bound for `ε_e` is "about three times larger", and section 8, were not checked.
* My numerical work is floating point. It is a search for counterexamples, not evidence for the theorem.
