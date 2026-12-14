# CIPC140 — original correction rule authentication and weighted geometry
2026-12-10. Independent connector-side integer/byte diagnostics; not native Rust acceptance or full matrix replay.

## Data authentication
Pinned D3P source commit 345692617afd06ce856dfc96dc8d6d3f3c812e8f; rule blob 4cc098ab40a403311a2d481105e66fe43450e01f. Independent base64 decoding, SHA-256 (abc known-answer control), DEFLATE decoding and CRC-32 yielded:
- compressed bytes 18739465; SHA256 d81d13cb6c66a555dddd091ac7cbc034cf84b07512cfd9b0701786bfa043f545 (matches original checker)
- uncompressed bytes 41846691; SHA256 931c0d2091ebf62e33fb9baa3c24de6166dc910b40e397cf77dcc4672451d759
- 653 DEFLATE blocks; CRC32 9cd3701a; gzip ISIZE agrees
- header t=21/20, m=1/300, scale=2^30, sref=3/10, basis=D2S, nz=240, lines=175
- all 175 matrix records have correct lengths: 23 symmetric triangles of 28920, 64 full matrices of 57600, 88 antisymmetric strict triangles of 28680; 6875400 integer tokens, max absolute coefficient 212698992; no invalid tokens.
No local materialization of these bytes; no evaluation of all weighted correction entries.

## Geometry and original receipt inventory
Independent enumeration of the side-two four-dimensional coarse torus:
- 24576 centre/square/ordered-corner-pair weight exponent comparisons, zero failures.
- 64 oriented positive-direction faces, each exactly six incident squares, direction slots agree with independent grouping; 1024 centre/face comparisons of all six edge weights, zero failures.
- each block occurs in exactly 24 square corners.
- original expected receipt blob be0ab52b828884a081a61c5cf04c8a03cb56321c: 480 distinct block/plane/pattern keys, no missing, 480 distinct SHA256 strings, all n=2880, all least_slack_bits=62. This is inventory of expected receipts, not verification of the matrix bytes or of historical execution.

## Conditional strengthening from recorded slack
For a symmetric exact piece M and stored rounded integer matrix AQ at scale 2^48, assume the original row-error radii bound holds and the original Cholesky residual test has independently verified least slack >=2^61 at scale 2^80 (bit length >=62). Let S=2^32, tau=2^30, L the integer Cholesky factor. The test gives AQ*S-LL^T >= diag(S*rr+S*tau+2^61), by symmetric diagonal dominance. Subtract the row-error allowance and divide by 2^80: M >= (2^-18+2^-19) I_euclidean = 3*2^-19 I_euclidean. No extra sigma shift is counted. The 24 corner appearances per block and fixed coordinate metric G0<=27 I imply sum M >= 24*(3*2^-19)/27 G_global = (1/196608) G_global. If all original weighted pieces, interval radii and cancellations are replayed, the reference-field floor is therefore at least 1/300+1/196608=16409/4915200 in the original metric. This is a conditional algebraic consequence, not an independently accepted stronger floor or a new neighborhood radius.

## Open
Native Rust 1.81 independent acceptance; full transported augmented square, fitted correction assembly, CHQ1 byte reproduction and Cholesky verification; independent all-480 fan-in; background-uniform rule and continuum obligations. Next independently reproduce one square and its five frozen digests, then expand. No change to original certificate or atlas status.
