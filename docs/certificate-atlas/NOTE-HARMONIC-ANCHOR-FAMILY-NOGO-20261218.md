# The all-anchor family cannot certify C = 11 (Claude review 56, repository verifier)

**Provenance.** Written by Claude (AI) on 18 December 2026, after ChatGPT's Review 104. This is AI work, not human review.

Labels used here:
- **proved:** checked by integer arithmetic only, in this pull request;
- **measured:** floating-point search, kept outside the proof and not trusted;
- **believed:** a judgment.

## Result

**Theorem (proved).** Take review 53's rational momentum k_q, with tan(k_j/2) = 5404/3839, −6785/3664, −1123/1805 and 494/1405. Define on the 240-dimensional VOL14-C block basis:
- H(k), the flat curl symbol;
- M_{p,r}(k) = −(i/2)Ω_{p,r}(k), the magnetic symbol of plane p whose plaquette edge sequence starts at corner r = 0, 1, 2, 3.

Suppose Hermitian Y_1, …, Y_6 satisfy Y_p ⪰ M_{p,r}(k_q) and Y_p ⪰ −M_{p,r}(k_q) for every plane p and every anchor r, and Σ_p Y_p ⪯ t·H(k_q). Then

**t ≥ 11.0054250145… > 11.**

**What follows.**
- Review 75 states the reduced 40-block system as "Y_p ≥ ±M_{p,k} for every k and sum Y_p ≤ 11H". Any certificate of that system, with any support, optimizer or step rule, gives such matrices at k_q. **So the reduced all-anchor system cannot certify C = 11.**
- The negative deficits that Reviews 95–104 recorded for the reduced system are consistent with this: no feasible point exists at 11.
- The best measured primal, an approximately feasible family from compressed splitting, is about 11.0065. The family's value at k_q therefore lies between 11.00543 (proved) and about 11.0065 (measured). The interior-point value 11.005563 is on the dual side: it is the unrounded value of the certificate checked here, not an upper bound. Other momenta can only raise the requirement.

**What it does not say.**
- It does not refute C_h ≤ 11 itself.
- It does not touch the original-anchor (r = 0) system on its own. At the nearby floating-point momentum k\*, that system needs only about 10.37 (measured, review 53). Whether the D3 estimate needs only one anchor or all four decides whether this result blocks that route. That question is open.
- Review 53's proved lower bound C_h ≥ 10.3106 stands.

## Proof (weak duality, all checked in integers)

The certificate holds:
- Gaussian-integer matrices F_{p,r,s} (s = +, −), 339 columns in all;
- a rank-20 matrix G;
- an integer η > 0.

Put P_{p,r,s} = F F\*, S_p = Σ_{r,s} P_{p,r,s} and Z = S_0 + G G\* + η I.

1. Every P and Z is positive semidefinite, being a Gram matrix (plus η I).
2. Z − S_p is positive definite for all six planes. The verifier proves this with a rounded integer Cholesky factor L of A·4^k − τI, where A = Z − S_p, k = 24 and τ = η·2^{2k−1}. It then checks the exact residual E = A·4^k − τI − LL\*, whose largest Gershgorin row sum (|Re| + |Im| per entry, 2^57 at most) is below τ (2^89 or more).
3. Y_p ⪰ 0, because 2Y_p = (Y_p − M) + (Y_p + M). With step 2, tr(Z Y_p) ≥ tr(S_p Y_p).
4. Summing tr(P_{p,r,+}(Y_p − M_{p,r})) ≥ 0 and tr(P_{p,r,−}(Y_p + M_{p,r})) ≥ 0 over r gives tr(S_p Y_p) ≥ Σ_r tr((P_{p,r,+} − P_{p,r,−}) M_{p,r}).
5. tr(Z(tH − Σ_p Y_p)) ≥ 0.

So t·tr(Z H) ≥ V. Here D = Π_j (a_j² + b_j²), a 29-digit integer, V = Σ Re tr((P_+ − P_−)·D M) and Q = Re tr(Z·D H). The verifier checks Q > 0 and V > 11Q.

## The verifier: `tests/ym4_anchor_family_nogo.py`

It uses pure Python integers only: no float, no fractions, no true division and no matrix library. It passes the no-float gate with no listed rows. Runtime is about 22 seconds on one core.

1. **Rebuilds the symbols from the VOL14-C path definition.** It constructs:
   - the 80-link tree;
   - the 240 basis vectors (136 interior links, plus 26 face differences per direction);
   - the 10473 coarse-link paths over 46656;
   - the constrained rows 46656·h − R(L h).

   The plane forms are folded onto the 33 block offsets by exact packed products, and every phase is a Gaussian rational num(d)/D. All four anchors use the sign rule of `tests/ym4_anchor_family.py`.
2. **Reads and pins the certificate.** The file is `HARMONIC-ANCHOR-FAMILY-NOGO-CERTIFICATE-20261218.txt.gz` (683 KB, SHA-256 `812e7da1…b7a95b`), a strict text format of decimal integers.
3. **Checks controls.** These cover the packed decoder, the Gram rows, and the positive-definiteness test on an identity matrix (accepted), a negative pivot (rejected) and a singular pair (rejected).
4. **Checks the dual certificate.** It checks Hermitian symmetry of every matrix, the six positive-definiteness proofs, Q > 0, and V > 11Q.

## Checks made while building it (measured locally; not part of the receipt)

- **Independent symbol agreement.** The verifier's rebuilt D·H and all 24 D·M_{p,r} equal, entry for entry, 1/729 of the integer data behind Review 56's first certificate. That data was computed by a different code path: review 53's sparse construction and Review 54's anchor lifts. The 729 = 27² is the projector normalisation, and it cancels in V/Q.
- **Tampering.** Two altered certificates, with their pins updated, are both rejected:
  - η set to 1: the positive-definiteness check fails at pivot 20 of plane 01;
  - the + and − factors of plane 02, anchor 1 swapped: V/Q falls to 9.977 and the verdict is FAIL.
- **Earlier version.** Review 56's first certificate used full-rank 240 × 240 multipliers, 44 MB, checked by C programs. It proved t ≥ 11.00527. The low-rank certificate here comes from the refined 20-direction interior-point duals and gives 11.00543.

## How the certificate was found (search side, untrusted, kept in the project)

1. **Splitting.** Douglas–Rachford splitting for min t, in whitened coordinates.
2. **Compression.** The dual lives in about 15 directions. Compressed duals lift to dual-feasible points of the full problem. Clarabel was run on a 20-direction subspace taken from a 40-direction splitting run, giving 11.005563.
3. **Rounding.**
   - Low-rank factors F = L^{−\*} U √w, dropping eigenvalues below 10⁻⁶ of the largest.
   - Gaussian integers at scale 2^36.
   - A rank-20 G that dominates the plane excesses over plane 0.
   - The margin η ≈ 2^42.

Nothing in the proof depends on how the integers were found.

## Receipt

`docs/certificate-atlas/EXPECTED-HARMONIC-ANCHOR-FAMILY-NOGO-20261218.hbp`. The workflow `ym4-harmonic-anchor-family-nogo.yml` reruns the verifier and compares byte for byte. Hosted behaviour: NOT_MEASURED until the pull request runs it.
