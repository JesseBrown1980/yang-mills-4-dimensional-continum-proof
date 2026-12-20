# Review 103 — Fourier-preserving directions and the limits of witness control

## Exact finite experiment

The input is the protected eighth-sweep candidate with SHA-256 6705c4f27dc1da8a2d0767a5ed196cab4482b11c64b31ac2dac43991e748a8d4. There are 16 fixed vectors from the local audit of the six-plane sums. Any positive semidefinite lift decoded by positive compression or averaging has a positive semidefinite image. Replicating the original indefinite sums with 3, 9, 27 or 81 labels therefore cannot solve their positivity problem.

For each of 81 auxiliary labels, take two raw coordinates with the same physical index and different exponents. Expand their covectors in the 16 reflection characters. In each group form the difference of their rank-one outer products. The integer checker reconstructs each raw vector at scale 16 and verifies that the folded coefficients of the two masked products agree exactly. This uses the coefficient map directly. The auxiliary labels index independently weighted corrections, without assuming any arithmetic tensor geometry theorem.

For a normalized character basis row of squared original norm n, the corresponding expansion coefficient gets a factor sqrt(n)/16. The checker bounds every square root using isqrt at scale 2^96. The response matrix measures changes in the 16 fixed real Rayleigh quotients. For each minor M and proposed rational inverse U it verifies an infinity norm bound on I−UM strictly below one. This proves nonsingularity. The tested nested sets of 3, 9, 27 and 81 directions have ranks 3, 9, 16 and 16. The latter two therefore span every response on these fixed vectors. There is no claim that 27 is minimal.

A common improving combination was found for 9, 27 and 81 directions. Doubling the 81-label combination makes all 16 supplied six-plane quotients positive. The base quotient values are inputs from the local audit. The hosted checker verifies the change and comparison with these inputs. The full numerical candidate deteriorates to −1.6030 and is rejected. This illustrates why finite witness control alone is insufficient.

## Full-matrix search

Let W be the inverse of the normalized character basis. Define L by sending a symmetric raw matrix whose entries sum to zero in each coefficient slot to the character diagonal blocks of Wᵀ B W. The adjoint of this restricted map on a group gradient A is the per-slot mean subtraction applied to W A Wᵀ. The code checks the identity ⟨A,LL* A⟩ = ‖L* A‖² numerically and normalizes the resulting direction by its one-dimensional least-squares coefficient. It also directly measures the folded change. The six-plane gradient minus its plane average supplies the complementary zero-sum direction. Three steps of length two improved every guarded metric with the residual arrays unchanged.

The local integer factor and exact dyadic checks give a minimum in [−0.115725997, −0.115560642], with sufficient grid margin −0.115728. All 24 imaginary arrays match the earlier verified maps byte for byte. The shared real map was recomputed. The resulting SHA-256 is 6efb7a3f6af7f7f49eea20a079a3d678560d5a4559ab4fe06ff2b05a36d01cc9. All 16 newly measured magnetic sums still have a negative direction. Joint positivity, the global coefficient-11 inequality and the continuum problem remain open.

[Reviews 104–105](NOTE-HARMONIC-TAGGED-WIDTHS-20261218.md) examine the independent matrix directions and verify full tagged ranks for four widths.
