# The shadow state is local: interface decay at M = 4, the floor's band and patch structure, and locality set by the margin to the floor

**Provenance:** written by Claude (AI) on 30 Nov 2026, following review 24. This is AI research. All numbers are floating point on the M = 4 torus (12⁴ sites, 256 blocks) and are **not certificates**. §5 is a short exact argument.

**Question (review 24 §4).** The interface route needs the "global state of the last slice" to be quasi-local. That state is the Schur complement, or value function, of A = H_aug − c·H_ref on the block-face (crossing) layer. Its locality is the decay of A⁻¹. M = 2 cannot measure this, since every block is within one step of every other in each direction. Does A⁻¹ decay at a hard non-Abelian background, how fast, and what controls the rate?

## 1. Summary

1. **At c = ½ the augmented inverse decays like the flat one.** At the hardest known field, tiled to M = 4 (θ_max = 0.0333, stationary to |∇J| = 1.1×10⁻⁸), a unit load on one link spreads as:

   | fitted decay over coarse l1 distances 3–8 (e-folds per cell) | flat H₀ | H_ref (hard field) | A, c = ½ |
   |---|---|---|---|
   | load on a crossing (face) link | 1.50 | 1.50 | 1.48 |
   | load on an internal link | 1.38 | 1.38 | 1.33 |

   The covariant reference is as local as the flat operator: its profile matches H₀⁻¹ to within 3–15% at every distance. The background costs the augmented operator 0.02–0.05 e-folds per cell. From the source block to the antipodal block (l1 distance 8), the augmented response falls by 7×10⁴ (crossing load) and 1.5×10⁵ (internal load).
2. **The floor at M = 4 equals the M = 2 floor, and its band is narrow.** The lowest generalized eigenvalue of H_aug y = λ H_ref y on the 12⁴ torus is **0.77103**, the same as at M = 2. Its eigenvector has nearly equal norm on every block (max/min 1.15).
   - The lowest two M = 4 eigenvalues, 0.77103 and 0.77199, are exactly the M = 2 (zero-momentum) pair.
   - The next two, 0.77389 and 0.77421, come from period-4 modulations that M = 2 cannot hold. They lie below the third zero-momentum eigenvalue, 0.78372.

   The period-4 modulations of the weak mode seen here cost only about 0.003 above the floor.
3. **Locality is set by the margin to the floor.** Moving c towards the floor slows the decay. Near the floor the rate follows the band-edge law rate ≈ 6·√(floor − c):

   | c | margin floor − c | rate, crossing load | rate, internal load | rate/√margin (crossing / internal) | CG iterations |
   |---|---|---|---|---|---|
   | 0.5 | 0.271 | 1.48 | 1.33 | 2.84 / 2.56 | 26 / 24 |
   | 0.65 | 0.121 | 1.43 | 1.27 | 4.12 / 3.65 | 32 / 31 |
   | 0.74 | 0.031 | 1.05 | 1.00 | 5.94 / 5.69 | 55 / 53 |
   | 0.765 | 0.006 | 0.52 | 0.48 | 6.66 / 6.21 | 110 / 103 |

   Far from the floor the rate saturates at the flat value, limited by the rest of the spectrum. The proof target c = ½ sits 0.27 below the worst known floor, deep in the saturated regime.
4. **Consequence for the interface certificate (§5).** Locality is *downstream* of a floor margin. A Combes–Thomas argument turns a certified margin into a certified decay rate, as D3L/D3M already did for H_ref. So the route is: local floor margins → glued global margin → quasi-local interface potentials → the next continuity step. The data show that the margin available at c = ½ buys essentially flat locality. Certified rates can be far slower and still be useful: D3L certified ln(257/256) ≈ 0.0039 per cell for H_ref, against the measured 1.38–1.50.
5. **The weak modes are not block-local (§4).** Dirichlet floors on patches are upper bounds for the global floor 0.771. They are 0.940 on a single block, 0.822 on a 2⁴-block patch and 0.795 on a 3⁴-block patch. The gap falls like 0.2/ℓ² for patch side ℓ (in blocks; gap·ℓ² = 0.17, 0.21, 0.22), the confinement cost of a smooth mode spread over several blocks. A localized certificate must therefore use patches of several blocks. Its gluing loss is expected at the same 1/ℓ² scale and must fit inside the margin of 0.27 at c = ½.

## 2. Setup

- **Background.** The review 16 covariant-worst field `nl_covthree_last_U` (M = 2, θ_max = 0.0333, covariant floor 0.7710), tiled with period 2 blocks to the 12⁴ torus. The multipliers tile with it. The tiled field is again a constrained stationary point: the augmented gradient is 1.1×10⁻⁸.
- **Operators (NumPy, matrix-free, any M).**
  - H_ref(z) = restrict(T_U Pᵀ d_Uᵀ d_U T_U P embed z), with the covariant curl (d_U a)_p = Σ_i s_i Ad(G_i) a_{ℓ_i} built from the plaquette slot data.
  - H_aug(z) = restrict(T_U Pᵀ · ∂g_J · T_U P embed z), using review 12's G-chart central difference, vectorized over connector permutations.
  - **Validation at M = 2** against the JAX operators of reviews 15/16: H_ref agrees to 1.5×10⁻¹⁵ relative and H_aug to 3×10⁻⁹ (the central-difference error). The vectorized multiplier gradient agrees with review 12's loop version to 8×10⁻¹⁶ and is 7.5× faster. At M = 4 one H_aug matvec takes about 3–4 s; H_ref takes 0.26 s.
- **Decay test.** Solve A y = f by conjugate gradients preconditioned with the exact flat H₀⁻¹ (FFT), to relative residual 10⁻⁹. f is the Z-restriction of a unit load on one link of block 0, either a crossing link or an internal non-tree link. The profile reports, for each coarse l1 distance r = 0…8 on the 4⁴ coarse torus, the largest block norm of y. The fitted rate is ln(profile(3)/profile(8))/5.
- **Floor.** LOBPCG on H_aug y = λ H_ref y (block 4, H₀⁻¹ preconditioner). The two lowest pairs have relative residuals 3.7×10⁻⁷ and 3.2×10⁻⁷; the next two have 3.8×10⁻⁶ and 5.7×10⁻⁶.
- **Operator versions.** The c = ½ solves used review 12's loop version of the multiplier gradient. All other solves, the floor and the patch floors used the vectorized version.

## 3. Profiles

Largest block norm of the response at each coarse l1 distance r:

| load / operator | r = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| crossing / H₀ | 2.42 | 1.75 | 0.550 | 4.95e-2 | 8.80e-3 | 1.96e-3 | 3.76e-4 | 9.76e-5 | 2.68e-5 |
| crossing / H_ref | 2.36 | 1.70 | 0.531 | 4.89e-2 | 9.20e-3 | 1.93e-3 | 3.79e-4 | 9.56e-5 | 2.67e-5 |
| crossing / A, c = ½ | 5.32 | 3.86 | 1.23 | 0.122 | 2.19e-2 | 5.25e-3 | 1.04e-3 | 2.55e-4 | 7.47e-5 |
| crossing / A, c = 0.65 | 8.83 | 6.46 | 2.12 | 0.246 | 4.56e-2 | 1.17e-2 | 4.10e-3 | 8.26e-4 | 1.91e-4 |
| crossing / A, c = 0.74 | 17.1 | 12.8 | 4.41 | 0.816 | 0.247 | 9.13e-2 | 3.73e-2 | 9.44e-3 | 4.35e-3 |
| crossing / A, c = 0.765 | 27.4 | 21.1 | 7.59 | 3.51 | 1.86 | 1.09 | 0.596 | 0.369 | 0.264 |
| internal / H₀ | 1.10 | 0.329 | 1.51e-2 | 4.35e-3 | 1.52e-3 | 2.97e-4 | 4.79e-5 | 1.37e-5 | 4.41e-6 |
| internal / H_ref | 1.07 | 0.317 | 1.75e-2 | 4.82e-3 | 1.56e-3 | 3.20e-4 | 5.35e-5 | 1.42e-5 | 4.77e-6 |
| internal / A, c = ½ | 2.42 | 0.747 | 3.50e-2 | 1.27e-2 | 4.47e-3 | 1.19e-3 | 1.71e-4 | 4.53e-5 | 1.64e-5 |
| internal / A, c = 0.65 | 4.02 | 1.31 | 7.06e-2 | 3.08e-2 | 1.12e-2 | 3.71e-3 | 6.10e-4 | 1.50e-4 | 5.34e-5 |
| internal / A, c = 0.74 | 7.89 | 2.79 | 0.363 | 0.149 | 5.04e-2 | 2.08e-2 | 8.65e-3 | 2.09e-3 | 9.91e-4 |
| internal / A, c = 0.765 | 12.6 | 4.67 | 1.68 | 0.848 | 0.500 | 0.277 | 0.173 | 9.55e-2 | 7.59e-2 |

**Reading.**
- **Amplitude against rate.** At c = ½ the ratio A⁻¹/H₀⁻¹ grows only from 2.2 (source block) to 2.8 (crossing load) or 3.7 (internal load) at the antipode, where 2 is the flat value 1/(1 − c). The background changes the amplitude, not the decay.
- **Near the floor.** At c = 0.765 the profile flattens at large r. On a finite torus the near-floor band mode is close to uniform and adds a nearly constant offset, so the M = 4 rate there is an effective rate. The √margin law is the expected band-edge behaviour, with rate → 0 as c → floor.
- **Wraparound.** On the 4⁴ coarse torus each direction has distance at most 2, so r = 5–8 mixes directions and includes images. The rates are representative, not asymptotic.

## 4. How local is the floor? Dirichlet patch floors

For a box of blocks, restrict H_aug y = λ H_ref y to Z-vectors supported on that box, with all other Z-coordinates zero. The lowest eigenvalue is an upper bound for the global floor, because the restricted vectors form a subspace. The gap to 0.77103 is the cost of confining the weak mode to the box. Because the background has period 2, two box offsets are inequivalent (offset 0 and offset 1 in every direction).

| box side ℓ (blocks) | blocks | Z-dimension | floor, offset 0 | floor, offset 1 | gap to 0.77103 | gap·ℓ² |
|---|---|---|---|---|---|---|
| 1 | 1 | 720 | 0.94094 | 0.94028 | 0.169 | 0.17 |
| 2 | 16 | 11,520 | 0.82244 | 0.82231 | 0.051 | 0.21 |
| 3 | 81 | 58,320 | 0.79546 | — | 0.024 | 0.22 |

LOBPCG with block size 3 and H₀⁻¹ preconditioning. Final relative residuals are ≤ 3×10⁻⁴ for ℓ ≤ 2 and 2.6×10⁻³ for ℓ = 3. The ℓ = 3 value is a Ritz value, so it is still an upper bound. On the 4⁴ coarse torus a side-3 box leaves a single layer outside it.

**Reading.**
1. **The weak mode is a several-block object.** A single block costs 0.17 above the floor, and a 2⁴ box still costs 0.05. The gap behaves like ≈ 0.2/ℓ² at ℓ = 1, 2, 3, the kinetic cost of confining a smooth envelope. The two offsets agree to 7×10⁻⁴, so the cost is set by the box size, not by its position on the background pattern.
2. **This is consistent with the narrow band.** A smooth envelope on top of a local profile costs little to modulate (0.003 at wavelength 4) but a lot to truncate sharply.
3. **What a localized certificate must pay.** IMS or tent localization writes A = Σ_j χ_j A χ_j + E with Σ_j χ_j² = 1. For block-scalar χ_j, E has blocks ½Σ_j(χ_j(X) − χ_j(Y))²·A_{XY}. That is O(R²/ℓ²) for tents of width ℓ, and the same holds for the matching term E_ref of H_ref. The bound then reads ⟨z, H_aug z⟩ ≥ Σ_j f_j⟨χ_j z, H_ref χ_j z⟩ + (localization terms), where each f_j is a patch floor of the local background. On this field the patch floors already exceed ½ + 0.3 at ℓ = 2. So the c = ½ target leaves a budget of about 0.3 for the localization terms and for the spread over local backgrounds. The localization loss is expected at the same 1/ℓ² scale as the Dirichlet gap. The next quantitative step is the constant in E for the VOL14-C range, on an M ≥ 6 torus where tents of width ≥ 2 fit.

## 5. Why locality follows from a floor margin (Combes–Thomas)

**Setup.**
- A is symmetric on Z, with finite coarse range R: the block A_{XY} = 0 when the coarse distance d(X, Y) > R.
- N is a block-diagonal positive reference, and Ã = N^{−½}AN^{−½}.
- **Margin:** A ⪰ γ·N.
- **Row sum:** Λ = max_X Σ_Y ‖Ã_{XY}‖.
- **Weight:** W_t multiplies block X by e^{t·d(X, X₀)}.

**Bound.** (W_t A W_t⁻¹ − A)_{XY} = (e^{t(d(X,X₀) − d(Y,X₀))} − 1)·A_{XY}, and |d(X,X₀) − d(Y,X₀)| ≤ d(X, Y) ≤ R. The Schur test then gives

  ‖N^{−½}(W_t A W_t⁻¹ − A)N^{−½}‖ ≤ (e^{tR} − 1)·Λ.

**Consequence.** Suppose (e^{tR} − 1)Λ ≤ γ/2. Then Re⟨z, W_t A W_t⁻¹ z⟩ ≥ (γ/2)‖N^{½}z‖², so ‖N^{½} W_t A⁻¹ W_t⁻¹ N^{½}‖ ≤ 2/γ. Equivalently, ‖N^{½}(A⁻¹)_{X₀Y}N^{½}‖ ≤ (2/γ)·e^{−t·d(X₀,Y)}, which is decay at rate t = ln(1 + γ/(2Λ))/R ≈ γ/(2ΛR).

- **This is exactly D3L/D3M's structure for H_ref**: their weighted floors at t = 201/200 and 257/256 are W_t-conjugated coercivity bounds, certified with integer envelopes.
- **For A = H_aug − c·H_ref the same machinery applies once a margin γ is certified.** Locality of the interface potentials is therefore not an extra hypothesis. It is a consequence of a floor margin, with a rate that degrades like the margin. The measured √margin law (§1.3) is the sharp version, and the Combes–Thomas rate is linear in γ.
- **Bootstrap order.** Step 4 of review 24 §4 should read:
  1. a local margin on patches;
  2. gluing (D3F's tent compensation) gives a global margin γ;
  3. Combes–Thomas gives quasi-local interface potentials;
  4. these make the local certificates at the next point of the continuity path depend only on nearby background.

  Only steps 1–2 consume margin (the spread over local backgrounds and the gluing loss). Step 3 needs only a positive margin. At c = ½ the margin is 0.27 at the worst known field.

## 6. Limits

1. **One background.** The tiled covariant-worst field, which has period 2. A non-periodic field could have a localized weak mode, or a lower floor. Nothing here is uniform over backgrounds.
2. **M = 4 is small for decay.** Distances 5–8 include torus images. M = 6 (1,296 blocks, about 930k Z-coordinates) is feasible with the vectorized operator, at about 15 s per H_aug matvec.
3. **Floating point.** The CG solves are converged to 10⁻⁹. The floor eigenpairs are accurate to about 10⁻⁶. Nothing here is certified.

## 7. Reproduction

| File | What it does |
|---|---|
| `25-iface.py` | NumPy H_ref and H_aug at any M; M = 2 validation; tiling to M = 4; CG decay profiles for H₀, H_ref and A = H_aug − c·H_ref |
| `25-aug_fast.py` | vectorized multiplier gradient (same formulas as review 12's `aug.py`, 7.5× faster); self-test against the loop version |
| `25-iface_floor.py` | LOBPCG floor of H_aug y = λ H_ref y at the tiled M = 4 field |
| `25-iface_patch.py` | Dirichlet patch floors (box side ℓ, offsets) |
| `25-results.json` | all profiles, fitted rates, floors and patch floors |

The scripts use the review 10/12/15/16 modules (`common`, `bgH`, `aug`, `jaug`, `jcov`) and the field `nl_covthree_last_U.npy` from review 16. Run with `YM_MC=2` for validation and `YM_MC=4` otherwise.
