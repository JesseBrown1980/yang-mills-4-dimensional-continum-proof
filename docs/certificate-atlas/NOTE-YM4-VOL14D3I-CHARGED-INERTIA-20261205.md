# VOL14-D3I — charged inertia at the D3F fixtures: H_aug ≻ ½·H_ref on all 256 charged sectors

**Status:** AI-authored integer certificate (Claude, proof seat, December 5). Local replay of all 256 sectors PASS. The hosted replay is this PR's 32-cell workflow plus fan-in. Independent mathematical review is pending.

**Scope:** the two D3F rational Abelian fixtures (δ = 1/36 and 1/30) and the charged sectors only. The neutral sectors are D3G's. Nothing here is uniform over backgrounds, and there is no continuum or mass-gap statement.

## 1. Statement

For each D3F fixture and each of the 128 translation characters k of the primitive cell (3, 6, 3, 3), let V_k be the space of charged sector fields w (character −k on the e₋ slot, D3H's convention) that vanish on the 160 tree links and satisfy the eight e₋ face constraints. V_k has complex dimension 480 and contains the charged tangent space T_k, which both constraint families cut out.

**Theorem (checked).** For every k and both fixtures, the Hermitian form of 2·H_aug − H_ref is positive definite on V_k. In the free coordinates of §4 it is at least 2⁻⁷ = 1/128 times the identity. Hence H_aug − ½·H_ref ≻ 0 on every charged tangent space T_k.

The neutral–charged cross terms vanish identically. The global U(1) conjugation that rotates j and k by π fixes the Abelian fixture, the coarse target and the neutral multipliers, and reverses the sign of every charged coordinate (D3G §4). So H_aug, H_ref and the constraint set are block diagonal in the neutral/charged split. Together with the neutral bound H_aug ⪰ (1739/1800)·H_ref that D3H derives from D3G-A at the same fixtures, the second variation at both fixtures satisfies H_aug ⪰ ½·H_ref on the whole tangent space of the constrained, gauge-fixed problem. This is D3H's next gate 2: "certify all 256 charged representatives at c = 1/2", here with an exact positive-definite factorization, a certified residual and explicit coefficient enclosures.

## 2. What is assembled

Everything follows D3H's conventions, which D3H checks modulo two primes against explicit path enumeration. It is the same Bloch form that review 18 validated in floating point.
- **Links.** The 648 links are D3F's stereographic rationals ((D² − n²) ∓ 2Dn·I)/(D² + n²) with D = 2⁴⁰, in D3H's split representation (e₊ upper-right 1, e₋ lower-left −4).
- **H_ref.** Each of the 972 oriented positive plaquettes adds its curl pairing −s·t/2.
- **H_aug.** Each plaquette adds its mixed Wilson Hessian −(c + d)/2.
- **Multiplier term.** Each of the 8 coarse faces adds −μ·(a·h − b·g)/(2I). The coefficients come from the face's 10,473 ordered path pairs, and μ is the face gradient divided by |V|².
- **Bloch fold.** Every coefficient is stored with the cell offset d between its two covering links, and M_k = Σ_d T_d·χ_k(d), with χ_k(d) = I^(d₀k₀ + 2d₁k₁ + d₂k₂ + d₃k₃).
- **Size.** At δ = 1/36 there are 12,312 H_ref and 251,704 H_aug offset coefficients; at δ = 1/30, the same counts.

## 3. Arithmetic

Every quantity is a complex ball (x, y, r) of Python integers at scale 2^P, P = 80. The true value lies within r·2^−P, in modulus, of (x + I·y)·2^−P. The rules:
- **Inputs.** Link values are rounded down componentwise, r = 2.
- **Products.** |ab − âb̂| ≤ (|x̂_a| + |ŷ_a|)·r_b + (|x̂_b| + |ŷ_b|)·r_a + r_a·r_b. This is rounded up, and 2 is added for the two componentwise floor roundings.
- **Rational rescaling by num/den.** The radius becomes |num|·r/den rounded up, plus 2.
- **Inverses (8 face norms, 8 pivots per sector).** With m = ⌊√(x² + y²)⌋ > r, the error is |1/b − 1/b̂| ≤ r·2^{2P}/((m − r)·m) ulps, plus 3.
- **Exact steps.** Sums and the phases ±1, ±I are exact.
- **Rounding to the certificate.** The Hermitian part is rounded to scale 2^Q, Q = 48, with the radius rounded up plus one.
- **Sizes reached.** The largest coefficient radius after assembly is 192,142 ulps at 2⁻⁸⁰, about 1.6·10⁻¹⁹. The largest row radius sum of a certified 960 × 960 matrix is 1920 ulps at 2⁻⁴⁸, about 6.8·10⁻¹².

## 4. Tangent coordinates

Tree links carry zero by the gauge. For each face, the pivot is the crossing link with the largest e₋ constraint coefficient at character −k. The checker requires:
- no other face's e₋ row has the pivot in its support (a structural zero; D3H's face-support property);
- the pivot coefficient's ball excludes 0.

It then eliminates w_piv = X·w_free with X = −(row)/(pivot coefficient). This leaves 480 free coordinates out of the 488 non-tree links.

Only the e₋ family is used. Review 19 checked in ball arithmetic that the e₊ family is implied by the e₋ family, but a ball test cannot prove an exact identity. D3I does not need it: V_k ⊇ T_k, and positivity on V_k implies positivity on T_k.

## 5. Certificate

For each sector, H = N^H·(2M_aug − M_ref)·N is formed in balls, with N = [I; X]. Its Hermitian part R + I·J is embedded as the real symmetric matrix [[R, −J], [J, R]] of size 960. For w = x + I·y this gives w^H·H·w = [x; y]ᵀ·[[R, −J], [J, R]]·[x; y].

Let A be the rounded integer midpoint and ρ_ij the entry radii, both at scale 2^Q. The checker:
1. factors A − σI with σ = 2^Q/64 as a fixed-point Cholesky L, using S = 2^32 (isqrt and floor division);
2. requires, in every row i, R_ii − Σ_{j≠i} |R_ij| ≥ S·(Σ_j ρ_ij + τ), where R = A·S − L·Lᵀ and τ = 2^Q/128.

**Lemma.** Let Ã be any symmetric matrix with |Ã_ij − A_ij| ≤ ρ_ij. Then (Ã − τI)·S − L·Lᵀ = R + (Ã − A)·S − τ·S·I. Its diagonal is at least R_ii − S·ρ_ii − τ·S, and each off-diagonal entry is at most |R_ij| + S·ρ_ij in absolute value. So it is diagonally dominant with a nonnegative diagonal, hence positive semidefinite (Gershgorin). Therefore Ã ⪰ τ·I + L·Lᵀ/S ⪰ τ·I.

The true embedded matrix lies in the enclosure, so 2H_aug − H_ref ⪰ 2⁻⁷ in the free coordinates.

## 6. Results

| | δ = 1/36 | δ = 1/30 |
|---|---|---|
| charged sectors certified | **128 / 128** | **128 / 128** |
| complex / real dimension | 480 / 960 | 480 / 960 |
| certified margin of 2H_aug − H_ref | 1/128 | 1/128 |
| H_ref / H_aug offset coefficients | 12,312 / 251,704 | 12,312 / 251,704 |
| largest coefficient radius after assembly (ulps at 2⁻⁸⁰) | 192,096 | 192,142 |
| largest row radius sum at 2⁻⁴⁸ | 1920 | 1920 |
| least diagonal slack (units of 2⁻⁸⁰) | 9,444,729,121,873,585,113,677 at k = (2,0,2,2) | 9,444,729,099,522,611,876,243 at k = (2,1,2,2) |

Each sector takes about 35 s in pure Python, almost all of it in the Cholesky. The hosted workflow splits the 256 sectors over 32 cells. Each cell takes 4 sectors from each fixture and re-assembles both fixtures. The fan-in requires every cell's assembly rows to equal the frozen expectations, each of the 256 (fixture, character) keys exactly once, every row PASS, and the frozen matrix digest of every one of the 256 sectors (the expectation file pins all 256 SHA-256 digests of the rounded integer matrices A, so the hosted run is an exact reproduction, not a sampled one).

The slack is dominated by the gap between the Cholesky shift and the certified margin: (σ − τ)·S = 2⁷³ = 9,444,732,965,739,290,427,392 in these units. The rounding residual of L·Lᵀ, its off-diagonal sum and the enclosure radii use at most 3.87·10¹⁵ of it, about 4·10⁻⁷ of the gap. So the arithmetic is far from tight. What fixes the margin 1/128 is the choice of σ and τ, not the precision.

**Cross-check (not part of the certificate).** In a floating-point eigensolve of the integer midpoints, λ_min(2H_aug − H_ref) is 0.084105 at k = (0,0,0,0) and 0.106164 at (1,1,0,0) for δ = 1/36. Review 19's ball computation gives 0.084104 and 0.106179 (4× its certified lower bound for H_aug − ½·H_ref, whose shift was half the estimate). The weakest sectors of the generalized pencil, (1,1,0,0) and (3,1,0,0), are review 18's.

## 7. What this closes and what stays open

**Closed:**
- D3H's next gate 2 at both fixtures: all 256 charged representatives at c = ½, by exact positive-definite factorization with certified residual and enclosures.
- With D3G, the fixture second variation dominates ½·H_ref on the full tangent space.

**Open:**
- **The transfer to the exact stationary point.** The rational fixture is stationary only to about 10⁻¹¹. Review 19 proves an exact stationary point within about 3·10⁻¹² in ball arithmetic; an integer Krawczyk (D3J) is still to do.
- **Uniformity over admissible backgrounds.** This is the D3 relative floor H_aug ⪰ ρ·H_ref with ρ > 0 (D3N: any ρ > 0 suffices). D3I certifies it only at two fields.
- **Sharper constants.** The certificate is not sharp in c: review 19 reaches c = 899/1024 and 918/1024 in ball arithmetic. An integer version would need smaller σ and τ and more bits.
- **Non-Abelian coercivity, multiscale and continuum.**

## Files and replay

- Checker: `tests/ym4_vol14d3i_charged_inertia.py`. It imports D3H's geometry; integers only.
- Fan-in: `tests/ym4_vol14d3i_fan_in.py`.
- Workflow: `.github/workflows/ym4-vol14d3i-charged-inertia.yml`.
- Expectations: `EXPECTED-YM4-VOL14D3I-CHARGED-INERTIA-20261205.hbp` (assembly rows and anchor digests).
- Input: D3F's fixture, SHA-256 305b5acb…ec54, pinned by D3H's FIX.

Local replay: `python3 -E -s -B tests/ym4_vol14d3i_charged_inertia.py FIXTURE CELL CELLS` for every cell, then the fan-in on the sorted rows.
