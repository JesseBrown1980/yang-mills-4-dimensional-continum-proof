# Exact continuous SU(2) Haar quadrature through degree 11

An independent integer-pair moment enumeration verifies the 120-point 600-cell rule. This is an exact finite-degree integration result, not a dynamical finite-group replacement or a weak-coupling continuum certificate.

Represent every coordinate by (a+b phi)/2, phi^2=phi+1. The nodes are the eight signed coordinate axes, the sixteen half-sign vectors, and the 96 even permutations of (0, +/-1, +/-phi, +/-(phi-1))/2. Check all squared norms and node uniqueness exactly. For a multi-index e with any odd component, its uniform S^3 moment vanishes. For e=2k it equals prod_i (2k_i-1)!! / prod_{j=0}^{|k|-1}(4+2j), with empty products equal to one. The checker verifies all 1365 coordinate monomials of total degree <=11 by integer cross multiplication. It rejects 84 degree-12 monomials, including (0,0,0,12), as negative controls. Linearity extends the accepted rule to every polynomial of total degree <=11.

For each conditioned Haar integration, bound the degree of every individual free link after substitutions. A beta expansion of total degree 11 does not automatically establish that bound if the blocking substitution duplicates variables in a plaquette word; audit multiplicities and periodic degeneracies first. Do not use the quadrature as a fixed dynamical finite gauge group.

For arbitrary degree, direct Haar moments remain exact and avoid a fixed spherical-design ceiling. The present checker is a reusable coefficient-level certificate. The broader cumulant engine, Lean formalization, and weak-coupling renormalization remain separate obligations.

Local equivalent integer-pair enumeration produced 120 unique unit nodes, 1365/1365 accepted moments and 84 degree-12 mismatches. Hosted acceptance of this repository version remains pending. Reference: https://web.maths.unsw.edu.au/~rsw/Sphere/EffSphDes/S3SD.html .
