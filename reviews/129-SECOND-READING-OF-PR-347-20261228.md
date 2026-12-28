# Second reading of Yang–Mills 4D PR #347

28 December 2026 · Review 129 · [Submitted commit](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/5a463283ab80a443248aee34683ca1a4ee16b12e) · [Proof note](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/5a463283ab80a443248aee34683ca1a4ee16b12e/docs/certificate-atlas/NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md) · [Hosted replay](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/actions/runs/52180392568)

**Recommendation.** Merge the submitted $1/100$ result with the second AI reading recorded. I found no blocking mathematical error in Sections 2–5. I also contributed to the earlier Review 128 locality argument, so this reading supplies a second check of Review 129 only. Human and external review remain open, including the D3M face estimate. The last section of this report gives a separate proposed extension. It has its own arithmetic check and still needs a second reader.

## What the submitted argument establishes

Use the side-three VOL14-C blocking map, the four-corner reference energy and the block-local Coulomb slice of [Review 128](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/5a463283ab80a443248aee34683ca1a4ee16b12e/docs/certificate-atlas/NOTE-YM4-COULOMB-LOCALITY-20261227.md). Work on the compatible periodic tori there, with even coarse side at least four. Write $a=Tz$ with $La=0$ and $G_U^*u=0$. The bound on the fine plaquette angles is pointwise.

| Result at $\delta\le 1/100$ | Scope |
|---|---|
| $F^2(a)\ge \frac15\|a\|^2$ | All admissible backgrounds and variations on the constrained slice |
| $\langle z,H_{\rm aug}z\rangle\ge \frac25 F^2(a)+\frac{249}{10000}\|a\|^2$ | Constrained stationary backgrounds |
| $\|(H_{\rm aug}^{-1})_{XY}\|\le 1000(640/641)^{\mathrm{dist}(X,Y)}$ | Same stationary setting, by Review 128, Result B |

The first two lines also give $H_{\rm aug}\succeq(1049/10000)T^*T$. The angle test does not supply a probability estimate at any Wilson coupling. The $1/30$ target, YM4-27S, all-scale iteration and the continuum gap remain open. The checked endpoint $\beta\le 17/50$ is unchanged.

## Reading of Sections 2–5

### 2. Wilson second variation

In the terminal frame, write the loop as $P\prod_i\exp(sv_i)$ with the orientation signs included in $v_i$. The quaternion product rule gives the diagonal scalar term $-\|\sum v_i\|^2$ and the ordered vector term $2\sum_{i<j}v_i\times v_j$. For $P=\cos\theta+n\sin\theta$, this gives precisely the real second derivative in the note.

Changing the start by a cut conjugates the moved prefix velocities by $P$ after identifying frames at the unvaried background. The operator norm of $\mathrm{Ad}(P)-I$ is $2\sin\theta$. A pair at separation $h$ is split by $h$ cuts out of four, leaving coefficient $1-h/2$ and the stated rotation error. The four neighbour products sum to at most the sum of the four squared norms. The maximum row sum of the pair weights $|i-j|$ is six, so their weighted product sum is at most three times the squared norm. Summing over the six plaquettes per link yields

$$
D^2S(a,a)\ge(1-\delta^2/2)F^2(a)-(6\delta+18\delta^2)\|a\|^2.
$$

**Wording for the PR.** The displayed inequality is the actual statement of W. The short description drops the factor $1-\delta^2/2$. The program includes it. Quote the display in the summary so it matches the submitted argument. A separate derivation below also justifies a purely additive bound.

### 3. Testing stationarity on a single face

Here stationarity means $DS=\sum_f\mu_f\cdot Dg_f$ in all link directions, with $g_f=\mathrm{Im}(C_f^{-1}V_f)$ and $C_f$ fixed in differentiation. Each path crosses exactly one link on its designated face. Test only that face using $a_e=\mathrm{Ad}(s_0(v))Y$ at each of its 27 target sites. All other face derivatives vanish.

There are 54 plaquettes meeting the face once, each contributing at most $\delta\|Y\|$. For a double incidence use the word $U_e L_t U_{e'}^{-1}L_s^{-1}$. A common transport leaves the norm of $\mathrm{Ad}(L_t^{-1})a_e-a_{e'}$. Moving the transverse letter through the later tree letters costs at most $k$ swaps, hence at most $2k\delta\|Y\|$ after the adjoint. Taking the real derivative contributes another $\sin\theta\le\delta$. Counting the 54 double incidences gives $\sum 2k=72,108,144,180$ for the four axes. As a count check, $54+2\cdot54=27\cdot6$.

I rederived the part of [D3M](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/5a463283ab80a443248aee34683ca1a4ee16b12e/docs/certificate-atlas/NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md) needed for this test. Let $C^{-1}P=a_0+b$ with $b$ imaginary and $O=\mathrm{Ad}(s^{-1}s_0)$. Write $n,u$ for the full and suffix filling costs. The mean real part is $r=|V|\ge 1-\delta^2 E n^2/2$, and $E|b|^2\le1-r^2\le\delta^2 E n^2$. For unit $Y$,

$$
Y\cdot \mathrm{Im}((a_0+b) OY)
\ge a_0-2\delta^2 u^2-2\delta u |b|.
$$

Indeed $1-Y\cdot OY=\|OY-Y\|^2/2$ and $Y\cdot(b\times Y)=0$. Average and apply Cauchy–Schwarz. I obtained $E n^2=4438/81$ and the four suffix second moments with numerators $496512,359424,249984,168192$ over $46656$. Thus the raw face map has smallest singular value at least
$1-\tfrac12\delta^2(15/2+2\cdot 10/3)^2=1-7225\delta^2/72$.
The transpose has the same lower bound. This yields the multiplier bound in Section 3 with no additional normalization factor. This use of tree transports does not require the variation to vanish on tree links.

### 4. Window estimates

**Frame and curl.** To compare the two base-point families, use the base farther from the vertex along axis zero. For vertices to the left, multiply both families on the left by the inverse middle link. For vertices to the right use the original frame. After an immediate cancellation if needed, both families consist of shortest products from that common base. There are at most three axial letters and three distinct transverse letters. At most $3\cdot3+3=12$ unequal-letter swaps suffice.

Marking one occurrence uniformly on the longer word and deleting it leaves the uniform shorter word. This holds also for a repeated axial letter because inserting a marked letter has the same number of possible slots for every shorter word. The expected number of other-axis letters passed is half their count. After averaging the bases, $d_\ell\le9/4$. If $r_0=1-72\delta^2$ and the stretch factor is $s$, the following sufficient test covers normalization and the chord-to-angle conversion using $2\arcsin(x/2)\le x/\sqrt{1-x^2/4}$.

$$
s^2\big[r_0^2-(9\delta/8)^2\big]\ge1.
$$

It holds for $s=126/125$ at $1/100$. For the path mean in the frame with $P_0=1$, the identity $|V-1|^2=(1-|V|)^2+|V|\,|C-1|^2$ gives $|C-1|\le\bar n s\delta$ since $s^2(1-E n^2\,\delta^2/2)\ge1$ and $\bar n=20/3$. The change of frame is fixed during differentiation. At the centres it rotates $C^{-1}V$ and the multiplier together, preserving the pairing.

The midpoint velocity is common to the two traversal directions up to sign. Carrying to a chosen corner costs one half-link for incident edges and a half-link plus the entire intervening edge for far edges. The four opposite corners enumerate the same four choices. Young’s inequality gives the note’s factor $(1-\eta)$ and penalty $(1/\eta-1)$. The divergence row uses internal edges only and excludes the centre.

**First and second derivatives of the mean.** Since $La=0$, $Z=DV[a]=yC$ with real $y$. Writing $DP=Pv_P$ gives $y=-E\,\mathrm{Im}(C^{-1}P)\cdot v_P$. The imaginary part of $Z$ therefore costs at most the second, quadratic term in the mean-row bound. For the first term, telescope the two partial products directly or conjugate the insertion toward the closer endpoint and use $|P-1|\le n_P\delta$.

For two positions $i<j$, the prefix costs are nondecreasing and suffix costs nonincreasing. Ties can go to prefixes. With imaginary insertions $X,Y$, the three possible products are

$$
(\mathrm{Ad}(p_i)X)(\mathrm{Ad}(p_j)Y)P,\qquad
P(\mathrm{Ad}(S_i^{-1})X)(\mathrm{Ad}(S_j^{-1})Y),\qquad
(\mathrm{Ad}(p_i)X)P(\mathrm{Ad}(S_j^{-1})Y).
$$

This justifies taking the shorter transport for *each* insertion in the same estimate. A diagonal insertion squares to a scalar. Off diagonal, twice the ordered cross product is encoded by the two skew entries. I checked all 10,473 weighted words against explicit adjacent commutations and cancellations. Exactly 2,618 words revisit a bond. The submitted program counts the positions first, so a repeated bond retains both error contributions even when its skew contributions cancel.

**Colour.** For $n$ on the third axis, let $\zeta=x+iy$ in the transverse plane. The skew form gives $\zeta^*(-iM)\zeta=x^TMy-y^TMx$. Complex conjugation supplies the opposite sign, and convexity covers every multiplier magnitude up to its bound. The parallel component sees $X$ alone.

### 5. Summation and positive definiteness

Per block, 432 covered plaquettes each receive total weight one, and 54 two-face plaquettes lose only the nonnegative curl contribution. All six incidences per link remain in the Wilson loss. The individual link shares can be negative. The frame preserves link norms, so only their sums over windows matter. All 324 links per block have total debit $867/10000$ for the augmented test and $2000/10000$ for the reference test. At $1/100$ the Wilson debit is $618/10000$, leaving $249/10000$. Both constraint penalties are nonpositive on their constrained inputs and enter with nonnegative weights.

For the mean inequality I used the rounded positive coefficients $g_\ell$ and $t_\ell=g_\ell/3$ on crossings, $g_\ell$ elsewhere. The squared estimate has diagonal coefficients $t_\ell\sum_j g_j^2/t_j$. For the pair error I independently accumulated $(Bt)_\ell/t_\ell$ with $t=2$ on crossings and $1$ elsewhere. These are distinct uses of weighted Cauchy–Schwarz.

## Replay and independent check

The hosted Review 129 job passed. I ran the submitted test in a scratch copy of the pinned files and compared its complete output byte for byte with the expected test receipt. Both supplied programs agreed in normal and optimized mode. The test rejected the twelve source mutations and one damaged receipt.

The accompanying checker reads only the two literal parameter dictionaries from the pinned source using Python’s syntax tree. It reconstructs the lattice from edge endpoints, obtains filling costs from actual reductions of closed words, and assembles two exact rational matrices. Both real and imaginary components of both rounded matrices matched the submission entry for entry. The checker includes digests of those arrays for repeatability. The positivity check starts from the rational matrices before rounding to the submission’s grid.

The submission subtracts $459$ units of $10^{-7}$ per diagonal after nearest rounding, enough to cover both components. The eight reflection spaces span the full space. The conjugation signs in the Hermitian elimination are consistent. I used a different check without reflections. I kept the entire upper triangle in units of $2^{-48}$, completed it by conjugation, and bounded the error after each Schur complement. With $m$ rows left, rounding moves each entry by less than two units in modulus. Subtracting $2m$ units from the diagonal yields a lower matrix by the maximum absolute row sum bound. If its first pivot is positive and the same test succeeds on its Schur complement, the unrounded matrix is positive definite by induction.

| Matrix | Positive pivots | Least pivot in units of $2^{-48}$ |
|---|---:|---:|
| Submitted augmented comparison, $1/100$ | 459 | 8,116,057,932,459 |
| Submitted reference floor, $1/100$ | 459 | 3,895,892,043,869 |
| Separate augmented comparison, $1/90$ | 459 | 11,724,277,586,427 |

These pivots depend on the elimination order. They do not measure the spectral floor.

Run the checker from the root of the pinned checkout, using Python 3.10 or later. Substitute the location of the downloaded checker if it is elsewhere.

~~~sh
python3 -I -B r129_second_reader.py
python3 -I -B -O r129_second_reader.py
~~~

Alternatively pass the local path to the pinned [window129.py](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/5a463283ab80a443248aee34683ca1a4ee16b12e/tests/review129/window129.py) as the only argument. Both modes produced identical output here. The checker uses the standard library only. It requires source SHA-256 3f06e2df04a80e61c1d400460f602c1b500708f961cfabcb101c0a23365cee74.

The separate documentation patch records this reading and clarifies occurrence counting, the two insertions, signed link allocations and the scope of locality. I applied it in a scratch copy, checked reverse application, and verified that the tests, workflows, frozen targets and receipts were unchanged. Its scope ends at $1/100$.

## Additional Wilson calculation

This supplies a direct additive loss bound for the wording in the PR description. It is separate from the original proof and from the extension below.

Put $c=\cos\theta$, $s=\sin\theta$ for one plaquette. Use complex coordinates for the velocity components perpendicular to the holonomy axis. In the frame of the first cut, the Hermitian Wilson matrix has diagonal $c$ and upper entries $c-is$. This follows by expanding $c|\sum_j\zeta_j|^2+2s\sum_{i<j}\mathrm{Im}(\bar\zeta_i\zeta_j)$. The averaged reference matrix has diagonal one. For $h=j-i$, its upper entries are

$$
1-h/4+(h/4)e^{-2i\theta}.
$$

Indeed the first velocity of the pair is multiplied by $e^{2i\theta}$ exactly when the cut separates them. The upper entries of the difference are therefore

$$
e^{-i\theta}\big[1-c-i(1-h/2)s\big].
$$

The sum of $|1-h/2|$ over the three off-diagonal neighbours of any row is one. Thus the row sum of absolute differences is at most $4(1-c)+s\le2\theta^2+\theta$. On the longitudinal axis the difference is $(c-1)$ times the all-ones matrix, bounded by the same amount. The limiting central holonomies follow by continuity. Six incidences per link now give

$$
D^2S(a,a)\ge F^2(a)-(6\delta+12\delta^2)\|a\|^2.
$$

## Separate follow-up at $1/90$

**Status.** This is a new AI-written proof candidate with local exact arithmetic. It has no hosted acceptance or second reading. The claim concerns the augmented comparison only. The $1/5$ reference floor in this report remains at $1/100$.

The following changes preserve the original two-block proof, including its original Theorem W and the original multiplier estimate.

1. In each path, cancel adjacent inverse occurrences of the same link before forming any transport error bound. For every variation parameter $t$, $U_\ell(t)U_\ell(t)^{-1}=1$ exactly, also in the reverse order. This preserves the path holonomy and its first two derivatives. Keep the original path weights, multiplicities and filling costs. The latter are still upper bounds since the products agree. Across the 10,473 unweighted words this removes 5,236 occurrences from 2,618 words. The signed mean and skew matrix agree exactly before and after cancellation. The absolute error terms can now be smaller.
2. Take $\delta=1/90$ and the stretch $s=101/100$. The two scalar tests in the frame paragraph pass in rationals. The old stretch $126/125$ fails the first test at this angle.
3. Keep the submitted augmented square allocations and $\eta$ values. Set the mean penalty to $744/100$. For each old divergence numerator $v$ replace it by $\lfloor(9v+5)/10\rfloor$, keeping denominator 100. The link numerators in sorted key order, over 10,000, are given below and in the checker’s alternative function.

~~~text
691 691 691 691 2237 2157 2652 3256 -2080 -3033 -4289
-494 537 429 398 -1089 -1345 -1768 -526 -52 -403
~~~

These parameters came from numerical search. The evidence is the exact verification. The minimum link sum is $690/10000$ on the 216 internal links. The 108 crossing links have $691/10000$. The available uniform surplus is

$$
\frac{690}{10000}-\left(\frac6{90}+\frac{18}{90^2}\right)=\frac1{9000}.
$$

The new matrix passes the full-space integer test in the table above. I also applied the replacements to a scratch copy of the repository routine. The eight parity checks passed, and the rounded arrays matched the independent calculation. As negative controls, the original stretch and an overstated share requirement were rejected. Leaving inverse pairs in the estimates or removing the mean penalty also failed the full-matrix check with these parameters. These failures concern this certificate only.

Under the same hypotheses, summing the windows therefore gives the candidate

$$
\langle z,H_{\rm aug} z\rangle\ \ge\
\frac25\langle z,H_{\rm ref}z\rangle+\frac1{9000}\|Tz\|^2,
\qquad \max_p\theta_p\le 1/90.
$$

The check uses the endpoint constants for all smaller angles. It shows why testing the original table at $1/90$ can fail while a changed estimate succeeds. This angle is still only one third of the $1/30$ target.
