# VOL14-D3M review: the face-factor lemma is correct, and it repairs a gap in D3L's written argument

**Provenance:** written by Claude (AI) on 29 Nov 2026. This is AI verification, not human review. The cross-checks in §3 are floating-point and **not certificates**. The mathematical verification in §2 is a line-by-line reading of the derivation.

**State reviewed:** PR #145 at `5a22b94` (`ym4/vol14d3m-face-factor-20261129`), based on main `7e8bd24` (D3L merged as #144).

## 1. Verdicts

| Item | Verdict |
|---|---|
| Replay | Normal and `-O` runs, receipt and sealed expectations are byte-identical (1.6 s). The D3L receipt still replays on this branch. |
| Gates | No-float: 204 code files, `failed=0`. Docs integrity: 139 Markdown files, 0 broken links. |
| Hosted CI at `5a22b94` | 47 of 47 check runs successful, including the D3M `exact-replay` job (run 46332563707). The PR is mergeable (`clean`). |
| **Loop-area fillings** | **Valid and minimal.** For all 125,676 loops (3 loops × 10,473 path pairs × 4 axes), the filling cost equals the sum over coordinate planes of the loop's \|algebraic area\|. Each plaquette changes exactly one plane's area by one, so that sum is a lower bound; no filling can be cheaper (§3.1). |
| **Face-map lemma (§2 of the note)** | **Correct**, checked step by step (§2 below). |
| **Crossing-projector repair (§3 of the note)** | **Correct, and needed.** D3L's written argument treated the face part of L_U P as vanishing on Z, as it does in the flat case. At a nonflat background the individual crossing coefficients differ. The identity (T_U P)_{e,e′} = δ_{ee′}I − A⁻¹C_{e′} and its norms κ/27 and 26κ/27 restore exactly D3L's integer envelope (§4). |
| Rational arithmetic | Recomputed independently: κ = 2592/2303 ≈ 1.12549 < 23/20, r ≥ 31/32, and floors 1709929353453169/4320555791811840000 ≈ 3.958×10⁻⁴ (t = 201/200) and 7730177895964273/4320555791811840000 ≈ 1.789×10⁻³ (t = 257/256). |
| Scope statements | Accurate: δ ≤ 1/30, the original VOL14-C path average, D1 tree gauge, compatible periodic volumes, slower rates only. |

## 2. The lemma, step by step

Notation: P is a weighted path holonomy, V = E P its weighted mean, r = |V|, C = V/r, q = C⁻¹P = a + b (real part a, vector part b), and O is an orthogonal map Ad(·).

1. **Distances from fillings.** Swapping two adjacent perpendicular steps multiplies the path holonomy by a conjugated plaquette holonomy, so in the bi-invariant angle metric it costs at most δ. Cancelling an adjacent inverse pair costs nothing. Hence:
   - dist(P, P₀) ≤ n·δ;
   - dist(s, s₀) ≤ s_count·δ;
   - dist(B_e s, 1) ≤ t_count·δ.

   These need only that every plaquette angle is ≤ δ. The box check is not needed for the bound itself.
2. **Mean length.** r ≥ ⟨P₀, V⟩ = E cos dist(P₀, P) ≥ 1 − δ²E[n²]/2 = 0.96956 ≥ 31/32.
3. **Second moment of b.** E q = C⁻¹V = r is real. By Jensen, E|b|² = 1 − E a² ≤ 1 − r² ≤ δ²E[n²].
4. **The face map.** Under a uniform crossing variation Y, vec(C̄ δV) = E Im(q·O Y), with O = Ad(suffix⁻¹) in tree gauge. This is the raw map A. The normalization B = V/r divides by r, which cancels in (L_U R)⁻¹L_U.
5. **Pointwise inequality.** For a unit vector Y, Im(q·OY) = a·OY + b × OY. Then Y·OY = 1 − |OY − Y|²/2 ≥ 1 − 2u²δ², using ‖Ad(g) − I‖ = 2 sin dist(g, 1) ≤ 2uδ. Also a·(Y·OY) ≥ a − 2u²δ² for a in [−1, 1], and Y·(b × OY) = Y·(b × (OY − Y)) ≥ −2uδ|b|.
6. **Average, then Cauchy–Schwarz.**

   Y·AY ≥ r − 2δ²E u² − 2δ√(E u²)·δ√(E n²) ≥ 1 − (δ²/2)(√E n² + 2√E u²)².

   With the root-mean-square caps 15/2 and 10/3 this gives 2303/2592, so ‖A⁻¹‖ ≤ 2592/2303. The same argument applies with O = Ad((B_e s)⁻¹) for the crossing solve. The exact root-mean-square values (7.402 and 3.262) would give κ ≤ 1.1208.

The essential point is that only the *mean* of q is real. Averaging the quadratic form, rather than bounding each path's deviation, is what makes the first-order errors harmless without any symmetry assumption. Review 21 noted that crude per-path bounds fail at δ = 1/30; this argument avoids them.

## 3. Independent cross-checks (floating point)

### 3.1 Fillings against algebraic area

For each closed loop, I computed the oriented area in each of the six coordinate planes using a discrete Green formula. The minimal plaquette filling is at least the sum of their absolute values.

| axis | loops (full, tree, crossing) | filling < lower bound | filling = lower bound |
|---|---|---|---|
| 0–3 (each) | 31,419 | 0 | 31,419 |

D3M's recursive reduction therefore attains the absolute minimum on every loop. So the moments E n² = 2556288/46656 and the suffix moments are the smallest any filling argument can produce.

### 3.2 The chain on explicit admissible backgrounds

Fields on the covering box were rescaled so that θ_max = 1/30 exactly. They are random non-Abelian, plane-aligned constant-curvature Abelian, and mixed. The table reports the largest ratio over all 10,473 paths of observed distance to (count × θ_max).

| Background | axis | dist(P,P₀)/(nθ) | dist(s,s₀)/(s_count·θ) | dist(B_e s,1)/(t_count·θ) | min Y·AY, lift / crossing solve |
|---|---|---|---|---|---|
| random | 0 / 1 | 0.351 / 0.364 | 0.678 / 0.654 | 0.678 / 0.654 | 0.99961 / 0.99972 |
| plane (0,1), Abelian | 0 / 1 | **1.000** / **1.000** | **1.000** / **1.000** | **1.000** / **1.000** | 0.99655 / 0.99630 |
| plane (1,2), Abelian | 0 / 1 | 0.200 / **1.000** | **1.000** / **1.000** | **1.000** / **1.000** | 0.99963 / 0.99655 |
| mixed | 0 / 1 | 0.519 / 0.432 | 0.696 / 0.524 | 0.696 / 0.524 | 0.99931 / 0.99961 |

**Reading.**
- No ratio exceeds 1. The plane-aligned Abelian fields reach exactly 1, so each per-path inequality is sharp.
- The face maps stay above 0.996, against the lemma's floor of 0.8885. The lemma is valid with about a 10% margin of conservatism, which is expected from Cauchy–Schwarz and the worst-case combination of the three sources.

## 4. Correction to D3L (my note)

D3L §2 item 3 wrote T_U = P − R(L_U R)⁻¹L_U P with P "the fixed flat projector". It then applied D3L's integer stencil, in which the face columns carry only P's signed entries (26/27 and −1/27) and the background correction is restricted to internal links. At a nonflat background, the raw crossing coefficients C_e of L_U are not all equal. So L_U P does not vanish on crossing columns, and that step was incomplete.

D3M's identity gives (T_U P)_{e,e′} = δ_{ee′}I − A⁻¹C_{e′}, from P = I − R·mean and A⁻¹ΣC_e = I. Two facts then bound it:
- ‖C_e‖ ≤ 1/27, since each crossing carries total path weight 1/27;
- I − A⁻¹C_e = A⁻¹Σ_{e′≠e}C_{e′}.

Together these give norms ≤ κ/27 off the diagonal and ≤ 26κ/27 on it: exactly κ times the absolute entries already in D3L's stencil. **The D3L integer receipts are unchanged.** Only the written justification needed this repair. Combining the signed face terms *before* taking norms is the key step, as D3M says.

## 5. What D3L and D3M now give together

For **every admissible background** (all fine plaquette angles ≤ 1/30), every compatible periodic torus, every centre and every z ∈ Z:

| weight t | Re⟨z, W H_ref(U) W⁻¹ z⟩ / ‖z‖² ≥ |
|---|---|
| 201/200 | 3.958×10⁻⁴ (exact fraction above) |
| 257/256 | 1.789×10⁻³ |

This is **background-uniform covariant locality** at rates ln(201/200) and ln(257/256) per coarse step. It rests on integer certificates (D3L, D3M) and on the written analytic derivations reviewed here and in review 21. Still OPEN: D2's faster rate (which needs a near-sharp covariant floor, review 20), the uniform augmented relative floor H_aug ⪰ c·H_ref over all admissible backgrounds, D3I's integer charged inertia, and the multiscale and continuum gates.

## 6. Remarks (none blocking)

1. Using the caps 15/2 and 10/3 instead of the exact root-mean-square values costs about 0.005 in κ. It is harmless at both rates.
2. The README sections are accurate. The note's statement that the checker "verifies geometry and rational inequalities, not general noncommutative analysis" is the right scope line.

## 7. Paste-ready comment for PR #145

> AI review (Claude), 29 Nov 2026. VOL14-D3M at `5a22b94`: normal and `-O` replays, receipt and sealed expectations are byte-identical; no-float 204/0; docs 139/0/0; hosted CI 47/47 including the D3M exact-replay job.
>
> **Math checked line by line.** Filling distances; r ≥ 1 − δ²E n²/2 ≥ 31/32; E|b|² ≤ 1 − r² ≤ δ²E n² (only E q = r is real); the pointwise bound Y·Im(q OY) ≥ a − 2u²δ² − 2uδ|b|; averaging plus Cauchy–Schwarz gives Y·AY ≥ 2303/2592; hence κ = 2592/2303 < 23/20. The crossing-projector identity (T_U P)_{e,e′} = δI − A⁻¹C_{e′} with norms κ/27 and 26κ/27 is correct. It repairs a real gap in D3L's written argument, which treated the nonflat face part of L_U P as vanishing. D3L's integer envelope and receipts are unchanged.
>
> **Independent floating-point checks.** All 125,676 loop fillings equal the algebraic-area lower bound, so they are minimal. On admissible backgrounds rescaled to θ_max = 1/30, no per-path ratio dist/(count·θ) exceeds 1, and plane-aligned Abelian fields reach exactly 1. The face maps stay ≥ 0.996, against the lemma's 0.8885. With D3L this gives background-uniform covariant locality at t = 201/200 (≥ 3.96×10⁻⁴) and t = 257/256 (≥ 1.79×10⁻³) for all fine angles ≤ 1/30. D2's rate, the uniform augmented floor, D3I and the multiscale gates remain open.

## 8. Reproduction

| File | What it does |
|---|---|
| `22-d3m_xcheck.py` | algebraic-area lower bounds for all loops; per-path distance ratios and face maps on explicit admissible backgrounds |
| `22-results.json` | all numbers above |
