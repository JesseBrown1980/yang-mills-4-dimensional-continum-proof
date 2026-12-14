# WILSON-SHELL:CIPC189 — product heat-bath Gram witnesses and interaction-order guard

2026-12-14. Source inheritance: historical PR113 at 672ce2ba84806029143368460423266ff9806568; VOL21 original shell, VOL22 Dirichlet Gram, VOL23/24 independent four-link and center-even controls, VOL25 exact 13-feature one-link covariance, VOL26 genuine centered plaquette predictor and harmonic tail. This is a supplemental analytic candidate with executed integer geometry and continuous-Haar moment controls. It does not evaluate a positive-beta centered physical predictor or promote any continuum gate.

## 1. Exact independent color classes of the original shell

On the even periodic lattice color the positively anchored link (x,mu) by (mu, sum_{j != mu} x_j mod 2). There are eight classes. Every elementary plaquette has four distinct colors: different directions separate adjacent edges, and the parallel opposite edges have transverse parity changed by one. Even side length makes parity consistent across periodic seams. Restrict this coloring to R_r, the actual exterior-link support of the inner mixed plaquettes from VOL21; R_r lies inside T_(r+1) outside T_r. Thus for each class C, conditional on all original links except C (sigma-field A_C), the original Wilson measure on C is exactly a product of true six-staple one-link SU(2) heat baths. No independence of distinct color classes is asserted. The four VOL26 witness links are in one class.

Executed original geometry at r=1,2,3,4:
r=1: 648 shell links; 1944 touching plaquettes.
r=2: 3400 shell links; 9240 touching plaquettes.
r=3: 9800 shell links; 25368 touching plaquettes.
r=4: 21384 shell links; 53784 touching plaquettes.
Total 35232 shell-link entries, 90336 touching plaquette entries (counts summed across radii, not distinct links across all radii). All 8 classes at each radius, exact VOL21 formula 24b(3b^2+b-3), no shared plaquette in a color, four witness links in same color: PASS.

## 2. Conditional joint feature theorem (arbitrary finite beta)

Write f_i = E_mu[F_i | E_r], where F_i are bounded interior gauge-invariant physical sources. For a fixed class C, E_(r+1) is contained in A_C. The tower law gives the matrix inequality D >= E_mu Cov(f | A_C), in the Loewner order. For each e in C, use VOL25's 13 adapted feature coordinates centered under its true conditional heat bath, denoted h_e, with positive definite conditional covariance K_e. For nonempty S subset C let h_S = tensor_{e in S} h_e, K_S = tensor_{e in S} K_e. Under the conditional product measure, these feature spaces are centered, mutually orthogonal for different S, and have covariance K_S. Write V_S = E[h_S f^T | A_C], a matrix with source columns. For any family J of distinct nonempty subsets, the exact orthogonal projection theorem implies

    D >= W_C(J) := E_mu sum_{S in J} V_S^T K_S^(-1) V_S.

Proof: apply conditional least-squares orthogonal projection to every scalar combination a^T f, then take expectation. Thus D >= convex combination of the eight W_C, and for a single source D >= max_C W_C. Do not sum the eight bounds without weights. For |S|=1 use VOL25's two 2x2 inversions and tensor blocks; for |S|=2 the feature bank has 169 coordinates and inverse K_e^(-1) tensor K_j^(-1). Higher harmonic coordinates may be added with their true conditional covariance. Tensorization is an algebraic construction, not a claim of compression, feasible exhaustive enumeration or a lower bound on actual source overlap. The required physical certificate is W_C(J) >= k G (or a convex combination), for G the actual source covariance from VOL22, with k physical-scale sufficient.

## 3. Why summing one-link losses is invalid

At each fixed A_C, decompose f into its orthogonal product-measure Hoeffding/ANOVA components f_S, S subset C. Then Var_C(f)=sum_{S nonempty} ||f_S||^2. For e in C, E_C Var(f | all class links except e)=sum_{S containing e} ||f_S||^2. Hence their sum is sum_S |S| ||f_S||^2, not Var_C(f). For degree/order <=d it is at most d Var_C(f); without a tail or degree bound a direct sum cannot lower-bound shell loss.

Use two of VOL23's disjoint native six-link loops at beta=0, with scalar parts x,y. Conditional on the rest, x,y are independent Haar scalar coordinates, E x=E y=0, E x^2=E y^2=1/4. The genuine gauge-invariant boundary function f=xy has Var_C f=1/16, zero single-link additive-feature overlap (indeed for any univariate feature), pair witness 1/16, but summed individual conditional losses 1/8. The original loop support is inherited from VOL23; the local checker verifies same-color witness geometry and exact continuous-Haar scalar moments, not a new source-loop gauge proof. This red is a boundary observable, not the centered interior plaquette predictor. A mixed control 2x-3y+5xy has exact variance 77/16, recovered by the three orthogonal features. The distinction between one-link witness conditioned on all others and an additive witness conditioned only on the complement of a whole color is essential.

## 4. Source-predictor replica interface: no wrong conditioning shortcut

The actual predictor is VOL26's phi_r(eta)=E[F | E_r](eta). It is not a boundary loop surrogate. In particular A_C contains the interior links; F itself is A_C-measurable. Replacing phi_r with F in Cov(phi_r,h_S | A_C) would incorrectly give zero. To compute V_S exactly without that mistake, on the augmented space draw an independent interior replica U_T' from the original conditional Gibbs measure given the exterior eta of each sampled color configuration. Then E[F(U_T',eta) | original full configuration]=phi_r(eta). Thus V_S=E[h_S F(U_T',eta)^T | A_C]. For the quadratic witness take two independent color draws given A_C and an independent interior replica for each resulting exterior. The conditional expectation of F_1 F_2^T times h_S^(1)^T K_S^(-1) h_S^(2) is V_S^T K_S^(-1) V_S. The integrand may have either sign; only its integrated expectation is PSD. Exact sampling is a specification, not an implemented high-beta simulator or an error-certified quadrature. This supplies a source-correct evaluation interface compatible with the original Gibbs law and existing VOL25 feature bank.

## 5. Receipts and limits

Local integer Python arithmetic and exact rational Haar moments; no float. [Replay](checkpoints/2026-12-14/cipc189_shell_product_gram.py), SHA256 b10df1697896b2b3bcbcaa4bd75e70b88567218d62762fb4cc6b4db556d5690d. [Rows](checkpoints/2026-12-14/CIPC189-SHELL-PRODUCT-ROWS.hbp), SHA256 83331265019a2fd3b013c2f184e599bff183a1813eb083571d248178b5285ba1. Run python3 replay.py with no arguments. Native Rust and hosted acceptance not performed. The conditional product theorem and replica interface need independent mathematical review. High-beta centered predictor moments, uniform positive relative witness, scale setting, all-sector transfer and continuum remain OPEN. Next: start from actual VOL26 source and evaluate source-dependent V_S and G with controlled errors; first benchmark singleton/pair overlap on the original conditional measure, not another independent toy loop experiment. Do not relaunch existing D3Q or PR214 workloads.
