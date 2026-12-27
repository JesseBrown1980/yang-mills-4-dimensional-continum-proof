# Bałaban's Theorem 2 against YM4-27 — the comparison, 27 December 2026

**This is documentation, not a certificate.** No program, no receipt, no atlas node. Nothing in the proof
chain depends on it, and no node changes status. It supersedes
[the 26 December assessment](BALABAN-OBLIGATION-ASSESSMENT-20261226.md), which recorded only that the
paper could not be read.

**Source.** Tadeusz Bałaban, *Renormalization group approach to lattice gauge field theories. I. Generation
of effective actions in a small field approximation and a coupling constant renormalization in four
dimensions*, Commun. Math. Phys. **109**, 249–301 (1987), doi
[10.1007/BF01215223](https://doi.org/10.1007/BF01215223). The operator supplied the paper on 27 December
2026. Theorem 2 is on p. 259. Statements below are paraphrases, not quotations.

## 1. What the paper actually proves

The paper carries three numbered results, and the division between them is the whole story.

**Theorem 1 (p. 259) is conditional.** *If* the sequence of effective coupling constants lies in an
interval `]0, γ]` for a sufficiently small positive γ, *then* the small-field effective actions have the
stated localised form with irrelevant remainders. **Theorem 3 (§1) is the precise version of Theorem 1,
and is what the rest of the paper proves.**

So the small-interval hypothesis is real and is assumed, exactly as the Liu preprint reported. That part
of the preprint's account is now confirmed from the primary source.

**Theorem 2 (p. 259) is what would supply the hypothesis — and it is not proved here.** For `d = 4` and
`G = SU(2)`, given small γ and small g, it asserts that a bare coupling `g₀ = g₀(ε, g)` *exists* such that
the whole sequence `g_k` stays inside `]0, γ]` and lands on `g_K = g` at the unit lattice, obeying the
two-sided logarithmic law (0.31):

```
1/g²  +  β·log(1/(Lᵏε))   ≤   1/g_k²   ≤   1/g²  +  β'·log(1/(Lᵏε))        0 < β ≤ β'
```

Immediately after the statement the paper says its proof, resting on perturbative calculations,
"will be given in a separate paper". **That deferral is Bałaban's own, in his own paper.** Whether such
a paper ever appeared is a separate question this note does not settle; the Liu preprint asserts it did
not, and that assertion remains single-source and unverified here.

**Why three dimensions is done and four is not — in the paper's own terms.** In `d = 3` no β-functions
are needed at all: the effective couplings are given by the closed formula `g_k² = g²Lᵏε`, so the
hypothesis of Theorem 1 holds outright for small g. In `d = 4` there is no such formula, and whether the
hypothesis holds is precisely what Theorem 2 is for. The gap between the dimensions is a single
undischarged theorem, not a difference of technique.

**One more restriction, stated in the title and the abstract: small field approximation.** Everything
here is the small-field part of the renormalisation transformation. Large-field regions are a separate
problem handled elsewhere in the series. Theorem 1 and Theorem 2 together would still not be ultraviolet
stability.

## 2. Our YM4-27, stated exactly

From the atlas card: **`YM4-27` · Weak-coupling all-scale RG: multiscale iteration · OPEN** — iterate the
single-step contraction (`YM4-27S`) over all scales, with summable cross-cutoff errors and UV tuning.
`YM4-27S`, the uniform relative floor for one blocking step, is separately OPEN.

## 3. The comparison

| | Bałaban, Theorem 2 | `YM4-27` |
|---|---|---|
| Regime | weak coupling, every `g_k ≤ γ ≪ 1` | weak coupling, by its own title |
| Quantifier | **existence** of a tuned bare coupling `g₀(ε, g)` | iteration of a contraction already in hand |
| What is controlled | the **coupling constants** alone | the **single-step contraction**, over all scales |
| Cross-scale errors | not addressed | summability required |
| UV tuning | supplied, with a two-sided logarithmic law | named as a requirement, not supplied |
| Threshold | γ "sufficiently small", never computed | — |
| Field regime | small field only | — |
| Status | **proof deferred by the author** | **OPEN** |

**They are not the same statement.** Theorem 2 is the *coupling-constant half* of what `YM4-27` needs,
and it is the half `YM4-27` states only as the two words "UV tuning". Everything else `YM4-27` asks for —
the single-step contraction and the summability of cross-cutoff errors — is outside Theorem 2 entirely.

Two consequences, and they point the same way:

1. **Theorem 2, even if granted, would not close `YM4-27`.** It supplies the tuning and nothing else.
2. **Theorem 2 cannot be granted as a citable result**, because the paper that states it does not prove it.

## 4. The finding that matters more: the regimes do not overlap

Bałaban's action (0.2) uses the normalised trace (`tr 1 = 1`), and the effective action (0.22) carries the
coupling as `1/g_k²` multiplying it. For SU(2) the normalised trace is `½Tr`, so his `1/g_k²` occupies
exactly the position our Wilson `β` occupies in `exp(β·½Tr U)`. Up to the fixed normalisation factor
between his `g` and the textbook `g` — a factor this note does not pin down and does not need —

```
small g   ⟺   large 1/g²   ⟺   large Wilson β   ⟺   WEAK coupling
```

His whole trajectory sits at `1/g_k² ≥ 1/γ²`, with γ small: **Wilson β enormous, at every scale.**

**Our certified endpoint is β ≤ 17/50.** That is the opposite end of the coupling axis. No factor of 2 or
4 in the normalisation can bridge it; the two regions are disjoint by orders of magnitude, not by a
constant.

So:

- **Nothing in this paper can be imported to strengthen the strong-coupling certificates.** It is not
  about that region.
- **Nothing in the strong-coupling certificates can be fed into this machinery.** It does not accept
  input there.
- The project's own node names the gap precisely. `YM4-27` is *Weak-coupling* all-scale RG; every exact
  certificate in this repository is strong-coupling. That is the distance still to be covered, and it is
  the same distance Review 124 measured when it found the checked endpoint 17/50
  inadmissible on every slice of the per-excitation window.

## 5. Disposition

- **The obligation is discharged as matched, not used.** The precise theorems have been read and compared.
  The conclusion is that they cannot be used: Theorem 2's proof is deferred by its author, Theorem 1 and
  Theorem 3 are conditional and small-field only, and the coupling regime is disjoint from ours.
- **Nothing is imported.** No result, constant or estimate from this paper enters any node, and the Liu
  preprint remains not imported — single-author, not peer-reviewed, and not read in full.
- **No status moves.** `YM4-27` and `YM4-27S` stay OPEN. `YM4-Q10` and the continuum stay OPEN.
  `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL. The checked homogeneous endpoint stays
  `β ≤ 17/50`.

## 6. A third incompatibility: the blocking factor

Bałaban fixes his lattice scales on p. 251 by taking `L` to be an **odd positive integer greater than
11**. That is his renormalisation group's blocking factor, and every estimate in the paper is written
for it.

This project blocks at **side 2** (`YM4-FOUR-R109`) and **side 3** (`YM4-SHARP-R111`, `YM4-27S`,
`YM4-22` and the VOL14 family). Both are far below 11, and 2 is even. **Verified directly against
the paper supplied on 27 December 2026.**

So the incompatibility is not only in the coupling regime. Even inside the weak-coupling region, the
estimates could not be quoted at the blocking factor this project uses without redoing them, because the
paper states them only for `L > 11`. Page 251 gives that condition without a reason. *(Corrected 27
December 2026: an earlier version said the bound is there because the constants need it, which the page
does not say.)*

## 7. Reported but not verified here

The operator reports that **Theorem 1 of Bałaban's 1989 "Large Field Renormalization II", p. 355,
retains the small-coupling hypothesis and states there that the second-order calculation was still
unpublished**, and that a search of later indexed publications, including alternative spellings, found
no matching proof. **That paper has not been read here.** If it holds, it closes the question this note
left open in the next section: the deferral was not merely a forward reference but persisted for at
least two years. It is recorded as reported, not as established, and nothing depends on it.

## 8. What is still unknown

- Whether the deferred paper proving Theorem 2 was ever published. See section 7: the 1989 paper is
  reported to still carry the hypothesis, which this note has not checked for itself.
- Whether γ can be computed. The paper leaves it as one of several constants fixed by the proof of
  Theorem 3; no value is given, and without one there is no numerical target to aim a certificate at.
- Whether the large-field analysis elsewhere in the series changes any of the above. It is not read here.
