# Review 59 addendum | Plane locality at the original plaquette anchor

**18 December 2026 · Four-dimensional Yang–Mills · VOL14-C**

**Yes, C = 11 works at all 256 sampled momenta with the original anchor.** A single table shared across the grid already works at 269/25 = 10.76. The dual certificate forces C > 10.751733 on this grid. The extension to every momentum remains open.

## Certified results

Let the optimum be the infimum of the feasible constants for each row. Lower endpoints are strict and upper endpoints are feasible. Every upper test uses a 240 by 240 Hermitian matrix.

| System | Momenta | Matrices stored | Lower bound | Feasible C | Sign tests | Sum tests |
|---|---:|---:|---:|---:|---:|---:|
| Separate matrices at each momentum | 16 | 96 | — | 52/5 = 10.40 | 192 | 16 |
| Shared by plane | 16 | 24 | > 10.621082 | 85/8 = 10.625 | 48 | 16 |
| Shared by plane | 256 | 96 | > 10.751733 | 269/25 = 10.76 | 192 | 256 |

Two effects can now be distinguished.

- **Sharing across momenta costs more than 0.221082** on the 16-point grid. Subtract the feasible independent value 10.40 from the lower bound 10.621082.
- **Refining the shared grid costs more than 0.126733.** Subtract the feasible coarse value 10.625 from the finer lower bound 10.751733. The 16 original points occur at even indices on the finer grid.

The widths of the two shared intervals are below 0.003918 and 0.008267. The difference 11 − 10.76 = 0.24 is a budget in units of C. A uniform eigenvalue margin would require an additional bound on H.

## Which problem was checked?

Use the 240-dimensional constrained basis and the six coordinate planes of VOL14-C. Fix the four half-angle tangents of $k_q$ to $(5404/3839,-6785/3664,-1123/1805,494/1405)$. For $G=2,4$, let $k=k_q+2\pi t/G$ with $t\in\{0,\ldots,G-1\}^4$ modulo $2\pi$. For each plane $p=(i,j)$ define $q_p(k)=(p,t_i,t_j)$. A single Hermitian matrix $Y_q$ must work at all $G^2$ full momenta with the same plane coordinates.

Write $M_q=-i\Omega_{p,0}/2$ for the magnetic symbol with the original edge order and $H(k)=\sum_p H_p(k)$ for the curl Gram matrix. The inequalities are

$$
Y_q-M_q\succeq0,\qquad Y_q+M_q\succeq0,\qquad
C H(k)-\sum_p Y_{q_p(k)}\succeq0.
$$

Since $H(k)\succeq0$, the same tables work at every larger C. For the pointwise comparison, all six matrices may depend on the full momentum. The sampled tables impose no polynomial degree, spatial support or Gram ansatz.

[PR #291](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/291) uses **all four anchors simultaneously**. Its [integer check](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/50376879365/job/155418105310) gives $C\ge 11.0054250145$ at $k_q$ for that stronger family. It is consistent with the feasible original-anchor tables here.

## Why the lower certificates work

At momentum k the witness supplies a Gaussian-integer matrix $B_k$ with r columns. Concatenate all $B_k$ over a fixed plane point q to form $X_q$. The checker verifies that each Hermitian integer $J_q$ satisfies $\|J_q\|\le s$, where $s=2^{40}$. It bounds every absolute row sum of $J_q^2$ by $s^2$, using the sum of absolute real and imaginary parts as an upper bound for a complex modulus.

Then $P_{q,\pm}=X_q(I\pm J_q/s)X_q^*/2$ are positive semidefinite and their sum is $\sum_{k\text{ over }q} B_k B_k^*$. Pair the sign inequalities with these two matrices and pair each budget inequality with $B_kB_k^*$. Adding cancels the unknown Y terms and gives

$$
C \ge \frac{V}{Q} =
\frac{\sum_q \operatorname{tr}(J_q X_q^* M_q X_q)}
{s\sum_k \operatorname{tr}(B_k^* H(k) B_k)}.
$$

For $a/b=\tan(k_{q,j}/2)$, the unit phase is $(b^2-a^2+2abi)/(a^2+b^2)$. Only quarter-turns are needed. With $D=\prod_j(a_j^2+b_j^2)$ the direct row evaluation multiplies both numerator and denominator by $D^2$. Each ordered magnetic contribution uses twice the imaginary part of the next edge paired with the preceding sum through J. Each curl contribution is the squared norm of the four signed edges added together. The verifier checks Q positive and compares integers by cross multiplication. The entries below are truncated for display.

| Source | G | r | V/Q to 12 places |
|---|---:|---:|---:|
| Gitram-3, six retained directions | 2 | 6 | 10.428475349841 |
| Optimized factors | 2 | 8 | 10.621082809396 |
| Finer grid, initial factors | 4 | 2 | 10.749745234001 |
| Finer grid, expanded factors | 4 | 4 | 10.751733127149 |

[Exact quotients and integer surpluses](receipts/lower.hbp)

## Why the upper certificates work

The checker rebuilds the tree, coarse paths and constrained rows, folds the 33 possible offsets and checks every sign and every budget. Blocks outside the two plane coordinates are rejected. The data consist of one exact fixed-point Y per allowed index, with unit $2^{-34}$ after a common rescaling of the source forms by $729/10^{12}$.

Round the real and imaginary components of each scaled $M_q$ and $C H_p$ to the nearest integer. The absolute error of each complex entry is at most one unit. The checker therefore subtracts 240 diagonal units for each sign test and 1,440 for each six-plane budget. This covers the corresponding Hermitian error in operator norm.

For every resulting integer matrix A, an integer triangular factor L must satisfy

$$
E=2^{48}A-2^{60}I-LL^*,\qquad
\max_i\sum_j (|\Re E_{ij}|+|\Im E_{ij}|)<2^{60}.
$$

This gives strict positivity of A and hence the required inequalities for the original rational forms. Both verification paths share the source rows. The lower path contracts them directly and the upper path folds the symbols.

[Pointwise receipt](receipts/point16.hbp) · [16 shared](receipts/upper16.hbp) · [256 shared](receipts/polish256.hbp) · [Kernel controls](receipts/native.hbp)

## Reproduction

From this directory on little-endian Linux with Python 3.12, a C++17 compiler supporting signed 128-bit integers, and standard shell tools, run

~~~sh
sh replay.sh
~~~

The script checks SHA-256 hashes, compiles the optional integer kernel in a temporary directory, exercises rejection controls, replays four lower witnesses and three upper tables, and compares results byte for byte with the recorded receipts. The full calculation requires no network or external solver. For the standard-library Python matrix checker, use

~~~sh
sh replay.sh --python
~~~

To check only the strongest lower results, run

~~~sh
python3 -I -B proof/verify.py refined16 fine4
~~~

The lowercase i64 files are gzip streams of signed little-endian 64-bit integers. The first three integers are G, r and s, followed by B in order [real/imaginary, site, column, component] and J in order [plane point, real/imaginary, row, column]. The upper tables store each lower triangle row with real entries through the diagonal followed by strictly lower imaginary entries. Plane and grid indices use lexicographic order, with the plane first for shared tables and site first for the pointwise table.

## Provenance and next test

[Gitram-3 run 50393076417](https://github.com/JesseBrown1980/Gitram-3/actions/runs/50393076417) preserved [the search summary](https://github.com/JesseBrown1980/Gitram-3/blob/e4a67747097bf365a78e593d858e837734b827ac/search/plane_locality/results/SUMMARY.md). Twenty of its 22 compute jobs succeeded, as did the collector. The two largest searches stopped with exit 143. The retained results at sizes 3, 4 and 6 were approximately 10.384, 10.401 and 10.428. The new lower replay uses a fresh integer rounding of the saved size-six result.

The follow-up search freed the directions of the factors and optimized small compressed matrices. To obtain upper tables it adjusted positive weights along directions with excessive budget and then mixed pairs of rank-one factors while preserving their signed difference. Only the integer witnesses enter the verification. The shared [VOL14-C source](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/c73128d0c8553d60cf66377e7e15623665fd7e63/tests/ym4_anchor_family_nogo.py) is pinned byte for byte. Its original four-anchor entry point is unused.

Every globally feasible plane-local family restricts to the finer grid, so it inherits the lower bound. The upper tables cover the sampled momenta only. The next test should couple new angles to existing plane pairs, or prove uniform sign and budget inequalities for an explicit two-angle extension. The global harmonic bound, the nonlinear estimates and the continuum mass gap remain open.
