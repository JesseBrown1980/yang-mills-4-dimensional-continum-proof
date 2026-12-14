# VOL14-D3Q — one correction rule, two non-Abelian backgrounds: Re(W H W⁻¹) ⪰ 1/300 at t = 21/20 at gopt_v4 and nl_covrand7

**Status:** AI-authored integer certificate (Claude, proof seat). Work in progress: the hosted 32-cell replay produces the expected receipt, and this note is completed when the receipt is frozen. Independent mathematical review is pending.

**Scope.** This is the augmented Hessian H_aug at both of review 46's non-Abelian minimizers, gopt_v4 and nl_covrand7. Each is on its own 6⁴ torus (coarse torus 2⁴, 16 blocks) and rounded to exactly unitary stereographic rationals. Both fields use the **same** correction data, one rule fitted to all 32 blocks (review 49). It extends VOL14-D3P, whose corrections were fitted to gopt_v4 alone, from one background to two. Nothing here is uniform over all admissible backgrounds, uses an exact stationary point, or concerns the continuum or the mass gap.

## 1. Statement

For each field U ∈ {gopt_v4, nl_covrand7} of the fixtures, let H be H_aug(U) written in D3K's block coordinates z ∈ Z and transported along the coarse links, exactly as in [VOL14-D3P](NOTE-YM4-VOL14D3P-NONABELIAN-HAUG-FLOOR-20261208.md) §1. Let W = t^dist(·, y).

**Theorem (checked).** For t = 21/20, m = 1/300, both fields and every centre y,

  Re(W H W⁻¹) − m·I ⪰ 0 on Z,

so ‖W H⁻¹ W⁻¹‖ ≤ 300 at both backgrounds. The correction data are the same at both.

## 2. What is shared with D3P and what is new

**Unchanged:** the square split with exact gradient-attributed shares, the face checks, the share-driven correction form with exact remainders, the weights, the rounding, the certifier and the flat self-test. The checker `tests/ym4_vol14d3q_two_background_haug_floor.py` imports D3P's checker and uses its functions as they are. It adds only its own input readers and loop.

**New:**
- **The nl_covrand7 field fixture.** It is in the same format as D3P's fixture, and its header names the field.
- **One rule data file** for both fields. The rule is review 47's form, fitted to the 32 blocks of both minimizers together (review 49). It is mapped to D2S's integer basis at 2³⁰, and its header records the digest of the fit. The remainders (the sixth slot of each direction group, the 24th corner) are formed in the checker, so the torus cancellations are integer identities for each field separately.

The correction formulas read only the square's own shares and the shares of the six squares at each face. So the same data define a correction field on each torus, and on each the corrections cancel in the sum over squares.

## 3. Certificate

There are 2 fields × 16 blocks × 6 planes × 5 patterns = 960 pieces, each 2880 × 2880. Each is rounded to 2^Q (Q = 48) with row radii and proved by D3K/D3O's fixed-point Cholesky of A − 2⁻¹⁷ I with a diagonally dominant residual (slack S·(row radius + 2⁻¹⁸)). The proof runs in `tests/ym4_vol14d3p_cholesky.rs`. The workflow runs 32 cells, one (field, base block) each; cell 0 also runs the flat self-test.

## 4. Results

Pending the hosted replay. A local run of the hardest cell certified all 30 of its pieces (least slack 62 bits). That cell is nl_covrand7 block 11, the block with the smallest floating-point margin, +3.92·10⁻⁵.

## 5. What this closes and what stays open

**Closed.** The floor of D3P holds at a second, independent non-Abelian minimizer with one shared set of correction data. This is the first statement in this line where the corrections are not fitted to a single field.

**Open:**
- **Every other background, and uniformity (YM4-27S).** Two fields are not a uniform statement. The rule was trained on both fields, so this is not a transfer test. A uniform statement needs a rule shown to close on all admissible backgrounds, with a continuity lemma.
- **The rate t = 11/10 and the floor 1/150 at non-Abelian fields.**
- **The exact stationary point.** Both fields are rounded numerical minimizers.
- **The multiscale step (YM4-27) and the continuum.**

## Files and replay

- **Checker:** `tests/ym4_vol14d3q_two_background_haug_floor.py`. It imports `tests/ym4_vol14d3p_nonabelian_haug_floor.py` and `tests/ym4_vol14d3p_exact.py`, and uses the certifier `tests/ym4_vol14d3p_cholesky.rs`. Run `rustc +1.81.0 --edition 2021 -O -C overflow-checks=on -o d3q-chol tests/ym4_vol14d3p_cholesky.rs`, then `python3 -E -s -B tests/ym4_vol14d3q_two_background_haug_floor.py ./d3q-chol CELL 32`.
- **Fan-in:** `tests/ym4_vol14d3q_fan_in.py`.
- **Workflow:** `.github/workflows/ym4-vol14d3q-two-background-haug-floor.yml`, with 32 cells, a fan-in and a weekly schedule.
- **Fields:** `FIXTURE-YM4-VOL14D3P-GOPT-V4-RATIONAL-20261208.txt` (D3P's, unchanged) and `FIXTURE-YM4-VOL14D3Q-NL-COVRAND7-RATIONAL-20261211.txt`.
- **Rule data:** `DATA-YM4-VOL14D3Q-RULE-T21-20-20261211.txt.gz`, SHA-256 30e2066b2329cf7d6fb8a04fef7ffe7a57dc0c13fb32d33560c09aaf0a2278f0.
- **Expected receipt:** `EXPECTED-YM4-VOL14D3Q-TWO-BACKGROUND-HAUG-FLOOR-20261211.hbp`.

## December 14 arithmetic hold and repair

The original PR #213 head imports legacy arithmetic blob 4616046ba6f2558ce72fb90776e39e3f49db70d6. At scale S=2^80, scalar balls (1,1) and (S-1,0) give center 0 and legacy radius 1, but the upper endpoint is 2(S-1)/S>1 in scaled units. CIPC154 already repairs this class of error. This separate branch inherits corrected blob e7504e649a6e3c484727cc266ee952858cea7044 and original CIPC154 controls from PR214 head. A mandatory preflight precedes any new matrix cells. Preserve the old queued bootstrap as diagnostic, not accepted evidence; do not reuse its digests as corrected predictions. This branch is not dispatched; all 960 corrected pieces, frozen-receipt replay, and independent review are still required. The theorem and Closed wording above describe the proposed target, not an accepted two-background proof.
