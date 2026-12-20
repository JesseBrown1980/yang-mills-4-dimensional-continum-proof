# CIPC156 — signed relative-pencil pilot, no whitening

Candidate based on CIPC154 corrected outward-rounding research stack. CIPC155 is already merged on main; no previous receipt is edited. This pilot uses the original D3P rational gopt_v4 field and share-driven correction data; neither exact stationarity nor uniform background coverage is claimed.

## Exact reduction

For one coarse square s let G_s^aug be its original Wilson Hessian and four gradient-attributed face shares, and let G_s^ref be the Gram of the first derivatives of its 81 ordered plaquette products. Multiplication of a unit quaternion is orthogonal, so the R^4 derivative Gram equals the covariant curl Gram. Summing over all 96 squares of the period-two coarse field gives H_aug and H_ref respectively.

D3P's share-driven correction consists of colour-diagonal base matrices D_s and signed share-dependent terms E_s(U). The exact remainders of the base matrices satisfy sum D_s=-m G, m=1/300, where G is the Euclidean basis metric. The share-dependent terms sum to zero by the six-share centering and edge/corner remainder identities; these are the same identities as the original D3P construction.

For integer p,q with 0<=p<q, use

    M_s(p,q) = q G_s^aug - p G_s^ref + (q-p) D_s + q E_s(U).

The key is to scale the base correction and the share-dependent correction differently. Then

    sum_s M_s(p,q) = q H_aug - p H_ref - (q-p)m G.

If every square matrix is PSD, summation proves H_aug >= (p/q)H_ref + ((q-p)/q)m I in Euclidean Z. For p=2,q=5 this would give the relative floor 2/5 plus 1/500 at this specific tiled background. These are sufficient local conditions, not necessary ones. A failure of a piece does not refute global relative coercivity.

This avoids the large norm losses of CIPC155 and the nonlocal square-root whitening in review 32, retaining signs in both the actual Wilson curvature and face-multiplier matrices. No correction parameters are refitted.

## First gate

One authenticated square, block (1,0,0,1), plane (0,1), already used in CIPC153. First reconstruct its 324 scalar derivative rows and the full reference Gram (4,148,640 upper-triangle entries). Test rho=0,1/5,2/5 with the same denominator 5 and original correction data, in the unweighted pattern. Affinity of the local pencil permits interpolation between successful endpoints. Native independent Rust residual certification, corrected interval primitives, original fixture and share assembly. Source code also checks the identity-field signed derivative Gram and rejects an inverse-link sign mutation. It counts plaquettes whose angle <=1/30 is certified by rational cosine bounds; inconclusive entries are not treated as admissible.

If successful, the next gate is all 96 squares and independent source reconstruction. If a target piece fails, inspect the failing pencil or refit only corrections with exact zero sums. For uniformity, ultimately verify the signed piece inequalities over the whole admissible local background family, including proper gauge and holonomy handling. The original-domain uniform relative floor, stationary-point transfer, multiscale and continuum remain OPEN.

No matrix positivity is claimed before the actual hosted result.
