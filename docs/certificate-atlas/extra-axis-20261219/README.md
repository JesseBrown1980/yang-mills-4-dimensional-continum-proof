# Review 61 addendum | The curl minimum and one extra axis

**19 December 2026 · AI-generated derivation and integer computations. Independent mathematical review remains welcome.**

The search uses the original plaquette starting corner and the 240-dimensional constrained VOL14-C basis. The normalization multiplies the raw source Gram matrices by $729/10^{12}$. The following claims have different domains.

| Domain | Result | Evidence |
|---|---|---|
| All momenta | The smallest eigenvalue of H attains its global minimum at $(\pi,\pi,\pi,\pi)$. It lies strictly between 0.054471800523 and 0.054471800524. | [Full lift](minimum.hbp) and [shorter bound](curl.hbp) |
| Nested 256-point grid | With mode 111011 the optimum satisfies $10.388898 < C_* \le 10.51$. | [Dual](lower.hbp) and [explicit table](upper.hbp) |
| Conditional extension | Feasibility at 10.51 on a regular product grid with 187 values on each axis suffices for a polynomial of degree at most 185 in each retained variable at C below 11. | [Filter constants](range.hbp) |

The sampled value 0.0567 from Review 61 overstated the minimum. The all-π upper witness uses every one of the 486 plaquettes. The 256-point comparison improves on the [original plane-only lower bound](../plane-locality-20261218/README.md) by more than 0.241733. The dense-grid premise of the last row is open. Neither an all-momentum majorant under 11 nor a continuum mass gap follows from these results.

## 1. The minimum over all momenta

Write $D=46656$ and divide the constrained source rows by D. Denote the resulting curl matrix by $A(z)$, where $z_j=e^{ik_j}$. In search units $H=(729 D^2/10^{12})A^*A$. The rows are the signed sum of four consecutive edges with signs $+,+,-,-$. The original tree, paths and constrained rows are rebuilt by [vol14c.py](vol14c.py), pinned to the [source in PR 291](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/c73128d0c8553d60cf66377e7e15623665fd7e63/tests/ym4_anchor_family_nogo.py). The four-anchor theorem in that file is separate.

### Exact 550-dimensional representation

[minimum.py](minimum.py) gives each shifted term an auxiliary scalar. A term $z_i b x$ goes directly into its curl row. For a term $z_i z_j b x$ the first scalar $z_i b x$ feeds the input of the shift by $z_j$ in the same row. The 310 auxiliary scalars include 54 such first shifts. Thus for $f=(x,y)$ there are real matrices Z and B with

$$
y=\operatorname{diag}(z_i)Bf,\qquad A(z)x=Zf.
$$

Here the diagonal repeats each phase for all scalars shifted on its axis. Write $B=[B_x,B_y]$. The coefficient arrays in the code carry the common denominator D. The matrix $B_y$ is a partial permutation with $B_y^2=0$, so these equations determine y. Let P project onto y and X onto x. For any real symmetric T with four independent blocks matching the four phase groups, put

$$
G(t,T)=Z^*Z+B^*TB-P^*TP-t X^*X.
$$

On a lifted vector, $f^*G(t,T)f=\|A(z)x\|^2-t\|x\|^2$, because T commutes with the diagonal phases. This identity holds for complex x and every momentum. At the all-π corner write $F=[I;E]$ for the vertical stack giving the lift, so $E=-(I+B_y)^{-1}B_x$. Then $F^*G(t,T)F=A(-1)^*A(-1)-tI$ identically in T.

### Why the check locates the minimum exactly

The [integer witness](stationary.txt.gz) stores a nonzero vector and four symmetric matrices. Write u for the unit normalization of the vector, T for the matrices divided by $2^{112}$, and μ for the rounded-up Rayleigh quotient of $A(-1)^*A(-1)$ at u. Set $e=(u,0)$, $\delta=10^{-24}$ and $\gamma=10^{-5}$. The verifier checks, after clearing denominators,

$$
G(\mu,T)+ee^* \succ \gamma I,\quad
\|G(\mu,T)Fu\|<\delta,\quad
\|G(\mu,T)\|<10000,\quad
\|F\|<20,\quad \|B\|<20.
$$

Each block of Eu has norm greater than 0.4. The matrix norm estimates use sums of squares. The strict positivity test builds an integer triangular factor L for a scaled matrix A minus $\tau I$ and checks the exact absolute row sums of $A-\tau I-LL^*$ are below τ. The Hermitian residual estimate gives $A\succ0$. No eigensolver enters this check.

Let λ be the bottom eigenvalue of $A(-1)^*A(-1)$. By the Rayleigh principle $\lambda\le\mu$. The first inequality restricted to $F x$ with $x\perp u$ gives a second eigenvalue at least $\mu+\gamma$. The corner residual at u has norm at most $20\delta$. Consequently

$$
\mu-20\delta\le\lambda\le\mu,\qquad
\|w-u\|\le40\delta/\gamma
$$

for a real unit bottom eigenvector w with the closer sign. Indeed the distance to the spectrum is at most the residual norm, and the component orthogonal to w has norm at most $20\delta/\gamma$.

One more step removes the rounding error at the corner. Write $y=Ew$, $r=P G(\mu,T)Fw$. The verifier checks bounds implying each block of y has norm above 0.3 and

$$
\|r\|\le (1+10000\cdot20\cdot40/\gamma)\delta.
$$

Set $b=(I-B_y^*)r$. In each block choose the symmetric correction

$$
\Delta T_i=\frac{b_i y_i^*+y_i b_i^*}{\|y_i\|^2}
-\frac{(b_i^*y_i)y_i y_i^*}{\|y_i\|^4}.
$$

It sends $y_i$ to $b_i$ and has norm at most $3\|b_i\|/\|y_i\|$. Since $BFw=-y$ and $(B_y^*)^2=0$, the auxiliary part of $G(\lambda,T+\Delta T)Fw$ vanishes. Its projection by $F^*$ is also zero by the corner eigenvector equation, so the full vector is zero. Meanwhile

$$
(\|B\|^2+1)\|\Delta T\| \le 401\cdot 3\cdot 2 \|r\|/0.3 <\gamma.
$$

Decreasing μ to λ adds a positive semidefinite term. Thus $G(\lambda,T+\Delta T)+ee^*$ is positive definite. Removing a rank-one term leaves at most one nonpositive eigenvalue. The exhibited kernel accounts for it, so $G(\lambda,T+\Delta T)\succeq0$. Restricting to the lifted vectors proves the all-π minimum. This argument does not claim uniqueness of the minimizing momentum.

The final rational bounds use the slightly looser lower value $\mu-40\delta$ and restore the factor $729 D^2/10^{12}$.

### Shorter independent inequality using the same rows

[curl.py](curl.py) drops 54 nonnegative squared terms crossing both directions. The 432 remaining rows are 284 constant rows and 148 single-shift rows. Write their constant matrix as C and the shifted coefficients as $E_i$. Write $C_s$ for C restricted to shifted rows in axis order. On $y_i=z_iE_i x$ the quadratic form of

$$
\begin{pmatrix}
C^*C+\sum_i E_i^*(I-W_i)E_i & C_s^*\\
C_s & \operatorname{diag}(W_i)
\end{pmatrix}
$$

equals the retained squared norm. The symmetric weights come from a rounded proposal. The 388-dimensional integer test proves a separate lower bound of 0.054439335058. The all-π Rayleigh test in this script uses the full rows.


## 2. Exact finite-grid result for 111011

Use the earlier four choices per axis, the tangent-half-angle reference from [Review 59](../plane-locality-20261218/README.md) plus exact quarter turns. With zero-based axes, the extra axes are fixed as follows.

| Plane | Added | Omitted |
|---|---:|---:|
| 01 | 3 | 2 |
| 02 | 3 | 1 |
| 03 | 2 | 1 |
| 12 | 0 | 3 |
| 13 | 2 | 0 |
| 23 | 1 | 0 |

Each table key q is the plane followed by its two angle indices and the added index. Each key occurs exactly four times. The six original-corner symbols $M_p=-i\Omega_{p,0}/2$ still depend on two momenta. We require $Y_q\succeq\pm M_p$ and $\sum_p Y_{q_p(k)}\preceq C H(k)$.

[verify.py](verify.py) rebuilds the signed rows and checks a dual witness. At site k use four Gaussian-integer columns $B_k$. Concatenate those at the four sites over q into $X_q$. The supplied Hermitian $J_q$ has norm at most $s=2^{40}$, checked by absolute row sums of its square. The weights $X_q(I\pm J_q/s)X_q^*/2$ are positive semidefinite. Pair the sign constraints with them and each budget with $B_k B_k^*$. The two weights sum to $X_qX_q^*$, so the unknown tables cancel. After rational phase denominators cancel, the check gives

$$
C\ \ge\ \frac{\sum_q\operatorname{tr}(J_q X_q^* M_p X_q)}{s\sum_k\operatorname{tr}(B_k^*H(k)B_k)}
\ >\ 10.388898391166.
$$

[upper.py](upper.py) uses the explicit fixed-point tables at $C=1051/100$. It checks 768 sign inequalities, 256 sums and every table reuse count. Source forms use the factor $729/10^{12}$ and table units are $2^{-34}$. Integer rounding of the two components costs at most one unit per complex entry. The checker reserves 240 diagonal units per sign and 1,440 per sum before testing positivity by a shifted integer triangular factor and a residual row bound. The file layout is identical to the [earlier upper tables](../plane-locality-20261218/README.md), with a separate file for each plane. The lower file contains B in real then imaginary order, by site, column and coordinate, followed by each J in real then imaginary order, by row and column. Integers are signed 64-bit little-endian inside gzip.

The [Gitram-3 search](https://github.com/JesseBrown1980/Gitram-3/actions/runs/50482165631) uses rational intermediate angles for its larger grid. Its 400-step numerical objectives are candidate lower bounds. They provide no upper certificate. The range lemma below uses equally spaced angles.

## 3. A conditional finite-range construction

This construction needs no smooth numerical selection. Suppose a table with bound $C_0<11$ exists on a regular product grid with G equally spaced points per axis. Let $r=G-2$. Use a nonnegative kernel in each retained variable,

$$
K_r(t)=\left|\sum_{j=0}^r a_j e^{ijt}\right|^2,\qquad
a_j=\sqrt{2/(r+2)}\sin((j+1)\pi/(r+2)).
$$

These coefficients have squared norm one and adjacent product sum $\alpha=\cos(\pi/(r+2))$ by the sine addition formula. Weights $K_r(t-t_\ell)/G$ sum to one. They send a grid harmonic of order ±1 to α times the same harmonic at t, since $r+1<G$ rules out aliasing. Their product on four axes defines a positive averaging map L. Applied to a table entry, the unused axis sums out exactly. Hence LY is a three-variable trigonometric polynomial, each retained frequency bounded in magnitude by r.

Each signed edge row only uses offset vectors d with entries 0 or 1 on its two plane axes. For each plaquette and offset d, write $a_{l,d}$ for the four signed edge coefficients at d, $c_d=\sum_l a_{l,d}$, and $m_d=\sum_f\|d-f\|_1$ over the active offsets of this plaquette. Define constant positive error matrices in the source normalization by

$$
R_H=\sum_{x,p,d}m_d c_d^*c_d,\qquad
R_{M,p}=\sum_{x,d}3m_d\sum_l a_{l,d}^*a_{l,d}.
$$

For two offsets d and f the filter multiplies their cross term by $\alpha^{\|d-f\|_1}$. Its discrepancy is at most $(1-\alpha)\|d-f\|_1$. Applying $2|uv|\le |u|^2+|v|^2$ to each pair bounds the H discrepancy in both signs by $(1-\alpha)R_H$. The corresponding magnetic form has one term for each distinct ordered edge pair, so each edge has three partners. This gives the two-sided bound $(1-\alpha)R_{M,p}$ on its discrepancy.

[range_bound.py](range_bound.py) checks $C_0R_H+\sum_p R_{M,p}\preceq K H(z)$ for every momentum using the 388-dimensional lift above. In particular $K=3418$ works for $C_0=10.51$ and $K=3540$ works for every $0\le C_0\le11$. Add $(1-\alpha)R_{M,p}$ to each averaged table. This restores both original sign inequalities, while the sum is bounded by

$$
\big(C_0+(1-\alpha)K\big)H(z)
\ \preceq\ \big(C_0+5K/G^2\big)H(z),
$$

using $1-\cos t\le t^2/2$ and $\pi^2<10$. The output is Hermitian and supported on the retained coordinate slab. If real Fourier coefficients are required, average the result with its conjugate at reversed momentum. The two sign constraints are exchanged under that operation.

| Assumed feasible input | Sufficient G | Degree per retained variable |
|---:|---:|---:|
| 10.51 | 187 | 185 |
| 10.60 | 211 | 209 |
| 10.90 | 421 | 419 |

These are sufficient ranges under stated assumptions. No optimal range is claimed. The first premise alone involves $187^4$ momenta. A promising alternative is a direct low-degree positive Gram construction. If a uniform strictly feasible choice on all momenta is ever established, restriction to a suitable regular grid already supplies the premise.

## Reproduction

On little-endian Linux with Python 3.12 and a C++17 compiler supporting signed 128-bit integers, run the following commands from this directory.

~~~sh
sh replay.sh
~~~

The script checks hashes, builds the optional native kernel in a temporary directory, runs controls and compares each receipt byte for byte. For standard-library integer arithmetic throughout, use the slower option.

~~~sh
sh replay.sh --python
~~~

To verify only the global minimum, use this standalone command.

~~~sh
python3 -I -B minimum.py
~~~

Only the integer witness files and source rows enter the replay. The numerical search is outside the Yang–Mills repository.

