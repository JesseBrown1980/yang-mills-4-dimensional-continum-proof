# Review 57 — one-inequality six-plane harmonic inverse envelope and regional certificate
2026-12-16. Stacked draft PR248. Leading-order constant-field magnetic symbol only. No proof-node promotion.

For each plane choose a fixed positive Hermitian D_p and a Hermitian K_p >= D_p^-1. Then
Y_p(k)=(D_p+M_p(k)K_p M_p(k))/2 >= +/- M_p(k).
Indeed D_p+M_p D_p^-1 M_p +/-2M_p = (D_p +/- M_p) D_p^-1 (D_p +/- M_p). Thus the Review53 spin-1 plane lemma follows from the single inequality Q(k)=22H0(k)-sum_p[D_p+M_p(k)K_pM_p(k)] >= 0, covering all independent colour assignments. Also Q is separately matrix concave in the phase pairs, since the original symbol is multiaffine and X K X is matrix convex for Hermitian X, K>=0. Therefore testing Q at all rational triangle-product vertices suffices, without twelve extra plane PSD tests per vertex. Fixed D is sufficient, not necessary; failure does not refute C=11.

## Exact local verification
Inherit Review56's full original stencil archive and six dyadic auxiliary matrices D (scale 2^30). Generate fixed-point inverse candidates (scale U=2^44) using integer square roots and triangular integer solves. Verify independently D>=I/8192 by shifted Cholesky plus exact Hermitian diagonally dominant residual. For Hermitian approximate K0, ||D^-1-K0|| <= 8192||I-D K0||; use max of absolute row and column sums (real plus imaginary absolute values) as norm bound, add upward rounded scalar correction to K0. All six checks PASS. Replayed Review56 original 13 positivity inequalities byte-for-byte. Products use arbitrary-precision signed packed rows with explicit width derived from max-entry bound. No floating arithmetic in this new local verification.

At exact unit-circle centre tan(k_j/2)=(5404/3839,-6785/3664,-1123/1805,494/1405), evaluate H0 and M_p by exact Gaussian rational phases, floor Hermitian entries to dyadic scale U with error <=2N/U in norm, N=240. Account for 22H error, product error ||K|| (2||M_rounded|| e+e^2), and final entry rounding. Verify positive residual of Q_lower against shifted fixed-point factor L. Obtain approximate triangular inverse V with ||V L-I||<1/200, hence V Q(center) V* >= (199/200)^2 I >99/100 I. Congruence is injective because VL is invertible.

For angular displacement max_j |theta_j|<=r, original 33 offsets satisfy |exp(i a.theta)-1-i a.theta| <= |a|_1^2 r^2/2. For each symbol bound the second-order Taylor remainder by row/column sum of absolute integer coefficients with those weights, producing R_H=46 and R_M=(41,40,36,40,36,35). Directly reconstruct the signed first derivatives of Q in the fixed preconditioner V, include exact dyadic error budgets. Bounds by coordinate (142,633,419,484), sum L=1678. V norm<=91; K norms <=(162,196,255,184,253,541); norms of V M_p(center)K_p <=(122,61,108,70,97,94); sums of ||V d_j M_p|| <=(216,213,132,209,132,122). Expansion of the full quadratic product gives
||V(Q(k+theta)-Q(k))V*|| <= L r+12186356 r^2+sum_p K_norm_p (B_p r+91 R_M_p r^2)^2.
The coefficient 12186356 includes the 22H remainder and the two cross terms with the base M. At r=1/16384 the rational loss bound is 21790077246470063/72057594037927936 <99/100. Thus Q>=0 and the two-sided C=11 estimate hold on this continuous four-dimensional angular cube for every color assignment. Only local coverage; this radius is too small for efficient full torus tiling. The trial cell with tan-half-angle radius 1/256 failed at vertex 0022; the acceptance run stopped on rejection. No 81-vertex pass claimed.

## Reproducibility
Full independently replayable local bundle ym4_harmonic_regional_certificate.zip, SHA256 8c1bebe5e29516b6c3fdbe1a9b27d2f439e64a326cd077832d1fa56e80430775, supplied with the research conversation. Includes original source and stencil, dyadic D/factor archive, inverse archive, four new Python integer-only scripts, all receipts and the failed-cell log. New source/data files remain in the supplied bundle, NOT tracked in GitHub in this commit:
- ym4_region_inverse.py 80e298f89d4ef3d5a8d89f93288bb832fca472809664180b483bf4d42bdc4584
- ym4_harmonic_region.py c42e5ecca211d57d165c1833eca7174ec1e1ac67a4bbe21975869824c54e9d1d
- ym4_region_cell_run.py 4c14337f4acf940e17aeb5dc107ab553c9dbc83e8f93ba6a6b1f8f0c2f653780
- ym4_region_analytic.py e7669b11f5c71efb9e17a9199735c92466fb40636b01e8ff7bebe92c27997e3d
- inverse gzip c35236b63c63c82c927300c1cb98d4e498f3261d2395e222ab06a12ee3db8b68
- analytic receipt 5e180c6233f9bc4883ce2a3afe9a626df35bf278d616ad6551ba2222af78fbd0

Hosted status checked for preceding PR247 head 6b78c1ea1bfc43336d783be8412c6d6fcc6d1ada and PR248 head 2033203a4352eb2aa2339dc8286864294a3280f0: nine workflows each, all completed success, including no-float source and compiled-level checks. New regional certificate local Python only; native Rust and hosted acceptance pending. Next target use region-dependent D_p or finite-range matrix SOS corrections, retaining one-inequality reduction, rather than tile torus at tiny certified radius. All-momentum C<=11, nonharmonic and nonlinear remainder, YM4-27S, YM4-27, Q07/Q08/Q10 remain open. No main merge.
