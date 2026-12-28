# Review 130 — the uniform floor at fine angles up to 1/90

**Class: written proof with an exact integer certificate.** Proposed by the operator's AI on 28 December 2026, in the last sections of its
[second reading of Review 129](../../reviews/129-SECOND-READING-OF-PR-347-20261228.md). Read and recomputed the same day by the AI that
wrote Review 129, which found no error. **No human review and no external review.**
[Replay targets](TARGETS-YM4-R130-20261228.md), frozen before the programs.

**What it does not do.** `YM4-27S` asks for a uniform floor at angles up to `1/30` and stays OPEN. The reference floor `1/5` of Review 129 is
not extended and stays at `1/100`. No endpoint moves from `β ≤ 17/50`, no node is added or changes status, and the continuum mass gap stays
OPEN.

## 1. Statements

Notation and hypotheses are those of [Review 129](NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md).

**Theorem U90.** On the block-local Coulomb slice, at every constrained stationary background with fine plaquette angles at most `1/90`,

    H_aug ⪰ (2/5) H_ref + (1/9000) T*T.

So Result B of [Review 128](NOTE-YM4-COULOMB-LOCALITY-20261227.md) holds without its hypothesis up to `1/90`, on even coarse sides of at least four:
the inverse of `H_aug` between blocks `Y` and `X` has norm at most `1000 (640/641)^dist(X,Y)`.

**Theorem W⁺.** At every background with fine angles at most `δ`, and for every variation `a`,

    D²S(a,a) ≥ F²(a) − (6δ + 12δ²)|a|².

W⁺ is sharper than Theorem W of Review 129. The certificate below does not use it.

## 2. Cancelling retraced links

Some sampled paths pass a link and at once return over it, where a connector meets the straight middle part. Such a pair contributes
`U_ℓ exp(s a_ℓ) · exp(−s a_ℓ) U_ℓ⁻¹ = 1` for every `s`, and the same in the other order. Deleting it leaves the path product unchanged as a function
of `s`, so its value and its first two derivatives are unchanged. Delete such pairs until none is left. The result has these properties.

* The mean row `E Σ σ_i ã_i` and the antisymmetric pair form `M` are the same as before. Both programs check this exactly.
* The bounds of Section 4 of Review 129 were derived for any word with the given product. They apply to the shorter word, with its own sums
  of deviations `D_P`, `|p_i|`, `|S_i|` and its own list of links.
* The number of squares `n_P` bounds `|P − 1|` for the product `P`, which has not changed. The old values are kept. The weights of the paths are also
  kept.
* Each path still crosses the face exactly once, and Section 3 of Review 129, the bound on the multiplier, is untouched.

Of the 10473 words 2618 change, and 5236 passages are deleted. No error coefficient grows. The total of the pair error falls by about a
tenth.

## 3. The certificate

Take `δ = 1/90`. The frame constant `126/125` of Review 129 is too small at this angle and is replaced by `101/100`. The two inequalities it must satisfy
are checked. The square shares and the values of `η` are those of Review 129. The mean penalty, the divergence penalties and the link shares
are new, and are listed in [the program](../../tests/review130/window130.py). They came from a numerical search, on which nothing depends.

The link shares add up to at least `690/10000`, and

    690/10000 − (6/90 + 18/90²) = 1/9000,

which is the extra term in the statement. The matrix of the window is positive definite with its error terms and the multiplier bound at `δ = 1/90`,
and those constants cover every smaller angle. Summing the windows as in Section 5 of Review 129 proves Theorem U90. ∎

With the same parameters the certificate fails if the retraced links are kept, if the mean condition is dropped, or if `ρ` is raised to `9/20`. These are
failures of this certificate, not of the statements.

## 4. Theorem W⁺

Fix one plaquette, `P = cos θ + n sin θ`, and write `c = cos θ`, `s = sin θ`. Use the terminal frame of the first starting corner, and complex
coordinates `ζ_j` for the components of `v_j` orthogonal to `n`.

By Section 2 of Review 129, `D²S_p = c|Σζ_j|² + 2s Σ_{i<j} Im(ζ̄_iζ_j)` on these components. Its Hermitian matrix has diagonal `c` and entries
`c − is = e^{−iθ}` above it. In `F_p²` the pair `i < j`, with `h = j − i`, is separated by `h` of the four cuts, and then the phase of its first member
is turned by `2θ`. So the matrix of `F_p²` has diagonal 1 and entries `1 − h/4 + (h/4)e^{−2iθ}` above it. The difference has diagonal
`−(1 − c)` and, above it,

    e^{−iθ} − 1 + h/4 − (h/4)e^{−2iθ} = e^{−iθ}[1 − c − i(1 − h/2)s].

For each row the three values of `|1 − h/2|` add up to 1. The absolute row sums are therefore at most `4(1 − c) + s ≤ 2θ² + θ`, which bounds the
norm of the difference. On the components along `n` the difference is `−(1 − c)` times the matrix of ones, with norm `4(1 − c)`. Hence
`D²S_p ≥ F_p² − (θ + 2θ²)Σ_{ℓ∈p}|a_ℓ|²`. If `s = 0` choose any `n`. Every link lies in six plaquettes. ∎

## 5. How it was checked

| Part | Check |
|---|---|
| The argument of Sections 2 to 4 | read and rederived by the AI that wrote Review 129; no error found |
| Matrix inequality at `1/90` | [window130.py](../../tests/review130/window130.py): the program of Review 129 with the cancellation, 459 pivots in eight parity classes |
| The same matrix, rebuilt | [full130.py](../../tests/review130/full130.py): end points, explicit cancellations, one elimination of size 459 on the full space, no shared code |
| Both matrices of Review 129 | rebuilt and tested by `full130.py` in the same way |
| Digests of all three rounded matrices | equal to those the proposer had recorded in its own program, before these programs were written |
| Theorem W⁺ | 4000 exact integer instances, no violation |
| Ten damaged programs, one damaged receipt | [replay test](../../tests/test_ym4_review130.py), all rejected |

`full130.py` follows the proposer's method. It was rewritten because the original uses a rational-number library that the integer-only gate does not
admit. A mistake in the written argument would not be caught by any of these programs.

Outside the repository, in floating point, the shortened error bounds were compared with the actual quantities at window fields with angles up to
`1/90`. None was exceeded. This is not evidence for the theorem.

**Dependencies.** Review 129, and through it the D3M face estimate, whose human review is pending, and VOL14-C.
