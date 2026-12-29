<!-- Copy of the second AI's reading, received from the operator on 28 December 2026. Everything below this comment is that text, unchanged. An AI review is not an external review. -->

# A second reading of the block-frame proposal for YM4-27S

28 December 2026 · SU(2) Wilson action · AI research note for independent review

**Recommendation.** Rerun the two-block search at $\delta=1/40$ with the corrected charges before freezing a certificate. Aim for $\rho=1/10$ on the original covariant slice. At $1/40$ the sufficient test in §1 below is especially simple. The supplied table has no $1/40$ row. Its positive entries at $1/39$ and $1/42$ are motivation for a run.

| Requested check | Finding |
|---|---|
| Invariance and return | The fixed augmented Hessian is unchanged. The squared reference energy has a mixed term on return. |
| Choice of midpoint and $\kappa$ | For §2's specified convention, $\kappa=89/100$ works through $1/40$ and $113/100$ works through $1/30$. These are upper bounds. |
| Supplied §3 on the pair error | The scalar sign and the combined insertion map are correct. Orthogonality removes the normalization issue. The proposed link remainder fails on a zero-allowance row. §§5–7 give a replacement. |

**Status.** A separate AI reader examined the supplied frame note and the subsequently supplied §3. We compared derivations of the return, swap and scalar estimates. The complete replacement estimates and the accompanying program are research proposals. No independent human review, hosted acceptance or new positive window certificate is claimed. The registered $2/5$ result through $1/90$ is unchanged. YM4-27S remains open.

**Setting.** Use [VOL14-C](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/515c1677c6f090625196535ef42b691de33cb861/docs/certificate-atlas/NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md) with side three and the right velocities, four-corner reference and block-local Coulomb slice of [Review 128](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/515c1677c6f090625196535ef42b691de33cb861/docs/certificate-atlas/NOTE-YM4-COULOMB-LOCALITY-20261227.md). The coarse torus has even side at least four. The two-block window of [Review 129](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/515c1677c6f090625196535ef42b691de33cb861/docs/certificate-atlas/NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md) uses the shortened words of [Review 130](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/515c1677c6f090625196535ef42b691de33cb861/docs/certificate-atlas/NOTE-YM4-ANGLE-ONE-NINETIETH-R130-20261228.md). All angles are fine plaquette angles in radians. The two frames below serve different purposes. The slice uses one frame for each block, while the estimates for a given face use one frame for its two-block window.

## 1. Invariance and the actual cost of returning

Fix reference values and multipliers in $\mathcal L=S-\sum_f\mu_f\cdot g_f$. For each generator $\omega$ vanishing at block centres, the full gauge field $D_U\omega$ differentiates a transformation that fixes every centre-to-centre path product. Thus $L_U D_U\omega=0$ and $D\mathcal L_U[D_U\omega]=0$ identically. Differentiate the latter identity in an arbitrary direction $b$. At a constrained stationary point $D\mathcal L_U=0$, so the derivative of the vector field drops out. This leaves

$$
H(b,D_U\omega)=0,\qquad H=D^2\mathcal L(U).
$$

In particular $H(a,a)=H(a',a')$ for $a'=a+D_U\omega$. Move **all** links here, including links crossing faces. Only the equations determining the slice use internal links alone. The conclusion applies to the exact augmented form. Bounds using link norms, separation of terms or redistribution between windows have to be set up on the stated slice.

Let $\mathcal C a$ collect the four corner derivatives with weight $1/2$ on each, so $F(a)=\|\mathcal C a\|$. At a corner $c$ the gauge derivative is a commutator of the plaquette with $\omega_c$, of norm at most $2\delta|\omega_c|$. Each vertex occurs at 24 plaquette corners. Hence

$$
F(D_U\omega)^2\le24\delta^2\|\omega\|^2,\qquad
F(a)^2=F(a')^2-2\langle\mathcal C a',\mathcal C D_U\omega\rangle+F(D_U\omega)^2 .
$$

The first bound alone misses the mixed term. From §2, put $b=a'_{\rm int}$ and $\gamma=\sqrt{24}\,\delta\kappa$. Then $F(a)\le F(a')+\gamma\|b\|$. For $r>\rho$, Cauchy–Schwarz shows it suffices to certify on the frame slice

$$
H(a',a')\ \ge\ r F(a')^2 + m\|b\|^2,\qquad
m\ \ge\ \frac{\rho r}{r-\rho}\,\gamma^2.
$$

Indeed $(F(a')+\gamma\|b\|)^2\le(1/r+\gamma^2/m)(rF(a')^2+m\|b\|^2)$. The exact uniform coefficient on the original slice is at least $(1/r+\gamma^2/m)^{-1}$ under this hypothesis. The surplus need only apply to the internal links.

| Angle cap | $\kappa$ | Young parameter for §2 | Sufficient $m$ at $r=11/100,\ \rho=1/10$ |
|---|---:|---:|---:|
| $1/42$ | $86/100$ | $12/100$ | $20339/1837500$ |
| $1/40$ | $89/100$ | $13/100$ | $261393/20000000=0.01306965$ |
| $1/39$ | $91/100$ | $14/100$ | $539/37500$ |
| $1/30$ | $113/100$ | $23/100$ | $140459/3750000$ |

Use these as **one** sufficient split. Optimize $r$ if needed. Replace any existing return charge with this test to avoid counting it twice. A margin measured at $r=1/10$ cannot simply be substituted at $r=11/100$.

## 2. A midpoint convention and a uniform return bound

For each site $v$ of a single block let $M_v$ be the quaternion mean of shortest paths from its centre and $Q_v=M_v/|M_v|$. For the positive internal edge $e=(x,y)$ use

$$
q_e=Q_xU_e Q_y^{-1},\qquad T_e a_e=\operatorname{Ad}(q_e^{1/2}Q_y)a_e .
$$

Use the principal square root. This prescription normalizes the endpoint means before taking the link midpoint. A different convention requires a comparison with this one. Express site generators in the $Q_v$ frames, and write $B w=(w_x-w_y)_e$ for the flat gradient with the centre grounded. In midpoint coordinates the internal gauge gradient is

$$
(Gw)_e=\operatorname{Ad}(q_e^{-1/2})w_x-\operatorname{Ad}(q_e^{1/2})w_y,\qquad E=G-B .
$$

The new condition is $B^*b=0$. The original one is $G^*(b-Gw)=0$. The site rotation preserves $\|w\|=\|\omega\|$. We show $B^*G$ is invertible and give a uniform $\|w\|\le\kappa\|b\|$.

### Scalar input and angular errors

On the grounded $3^4$ block let $f$ be the positive unit ground eigenvector of $B^*B$, with scalar eigenvalue $\lambda$. The next eigenvalue is at least one by interlacing with the whole block, whose one-dimensional path eigenvalues are $0,1,3$. By symmetry $f$ is constant on sites with $j$ nonzero coordinates. Start with $f_0=0, f_1=1$ before normalization and use

$$
2(4-j)f_{j+1}=(8-j-\lambda)f_j-j f_{j-1},\qquad
(4-\lambda)f_4=4 f_3.
$$

The final residual changes sign between $8521/10^5$ and $8522/10^5$ and all four shells are positive. The integer program checks the bracket. Each shortest word has at most four distinct letters. The mean of the squared swap distance of two independent uniform words is at most $67/6$. An adjacent swap changes the product by at most $\delta$. The identity $1-|M|^2=\mathbb E|P-P'|^2/2$ gives $|M_v|\ge r_0=249/250$ through $1/30$.

Orient the edge temporarily towards the farther site $z$ of shell $j$. Let $H_i$ be the mean conditioned on last axis $i$. Moving that letter to the end costs $(j-1)/2$ swaps on average, so $|H_i-M_z|\le(j-1)\delta/2$. Normalizing two nonzero vectors costs at most the reciprocal of their smaller norm. Each half-link adjoint differs from identity in operator norm by $|q_e-1|\le |H_i-M_z|/r_0$.

Let $J$ have edge weight $(j-1)/2$ at both endpoints. Then $|Ew|\le(\delta/r_0)J|w|$ componentwise. On the four shells the positive vector $(1,9,24,32)$ obeys $J^*Jv\le(63/4)v$, hence $\|E\|\le4\delta$. Since $4/30<\sqrt\lambda$, the form of $B^*G$ on any nonzero $w$ is at least $\|Bw\|(\|Bw\|-4\delta\|w\|)>0$. Thus the gauge equation on the 80 noncentral sites is solvable.

### The improved estimate on the lowest mode

At a fixed site write $H_i-M_z=\sum_{l\ne i}c_{il}$ by grouping the swaps that move $i$ to the end according to the crossed letter $l$. The swapped word with prefix of length $k$ has $k+1$ preimages in either direction. Reversing that swap changes the sign of the exact product difference, so $c_{il}=-c_{li}$. The probability of crossing $l$ is $1/2$ and $|c_{il}|\le\delta/2$. The oriented incidence matrix of the complete graph on $j$ axes has squared norm $j$ on the mean-zero subspace, by its Laplacian $jI-\mathbf1\mathbf1^T$. Thus

$$
\sum_i|H_i-M_z|^2\le j\sum_{i<l}|c_{il}|^2\le j^2(j-1)\delta^2/8 .
$$

With $n_j=8,24,32,16$ for $j=1,2,3,4$, the ratio

$$
\frac{\sum_{j=1}^4 n_j j^2(j-1)(f_{j-1}+f_j)^2/8}{\sum_{j=1}^4 n_j f_j^2}
<9.28
$$

by interval substitution. Consequently $\|E(fu)\|\le3.06\delta |u|$ for a colour vector $u$. Moreover the projection of $G(fu)$ onto $Bf\otimes\mathbb R^3$ has squared norm at least $0.0849|u|^2$. Test along $Bf\otimes u$. The two opposite rotations have the same component along $u$ and their cosines are at least $1-(3\delta/(2r_0))^2/2$. Squaring this factor and multiplying by $\lambda$ gives the stated bound.

### Using the projection

Take a unit generator $w=fu+h$ with $h$ perpendicular to $f$ in each colour, $x=|u|$, $t=\|h\|$, $x^2+t^2=1$. Let $v$ be any unit link vector in $\ker B^*$. Set $R=1/(2\kappa)$. Both $Bh$ and $v$ are orthogonal to $Bf\otimes\mathbb R^3$, and $Bh\perp v$, $\|Bh\|\ge t$. Split off $Eh$ last. Since $R>3.06\delta$ in the table, the reverse triangle inequality in the perpendicular space gives

$$
\|Gw-Rv\|\ge
\sqrt{0.0849x^2+\left(\sqrt{t^2+R^2}-3.06\delta x\right)^2}-4\delta t .
$$

For the table's Young parameter $p$ let $A=0.0849+(1-1/p)(3.06\delta)^2$, $L=1-p-A-16\delta^2$, $C_0=A-pR^2$. Applying $2ab\le pa^2+b^2/p$ inside the radical reduces the bound $\|Gw-Rv\|\ge R$ to $Lt^2-8R\delta t+C_0\ge0$. The checker verifies $L,C_0>0$ and $LC_0>(4R\delta)^2$ at each cap. The original norm estimate is monotone in the error allowances, so each fixed $\kappa$ holds down to zero angle. No proportional interpolation in $\delta$ is assumed.

Expand the squared distance. This gives $\langle Gw,v\rangle\le\kappa\|Gw\|^2$ for unit $w$. For the actual solution $\langle Gw,b\rangle=\|Gw\|^2$. Normalize $w,b$ to apply the preceding inequality, obtaining $\|w\|\le\kappa\|b\|$, with zero cases immediate. This also holds on the direct sum of blocks.

## 3. Scalar sign, common insertion map and a closed Taylor remainder

Use the notation supplied in §3 of the previous note. Put $B_0=\mathbb E|W|^2$, $V$ the **unnormalized** path mean in the window frame, $C=V/|V|$, and $\mu$ imaginary. Use the real Euclidean quaternion pairing. In the second derivative $Q(0)$ the scalar is $-B_0$. The proposed sign is correct because

$$
\langle C\mu,-B_0\rangle=B_0\,\operatorname{Im}C\cdot\mu.
$$

There is a way to avoid expanding the normalization altogether. Since $\langle C\mu,V\rangle=0$, the scalar can be replaced **inside this pairing** by $B_0(V-1)$. Keep the same $C\mu$ throughout. With signed mean coefficients $m_\ell$ and the original insertion maps $Y_\ell$, use

$$
Z_\ell h=Y_\ell h+B_0m_\ell h.
$$

For a shortened word let $D_P=\sum_i d_{\ell_i}$ and $|h_\ell|\le d_\ell\Delta$. Differentiating the product of $\exp(t\sigma_i h_{\ell_i})$ twice costs at most $D_P^2\Delta^2$ on the entire interval $0\le t\le1$. Therefore

$$
\left|V-1-\sum_\ell m_\ell h_\ell\right|\le \frac{\Delta^2}2\mathbb E D_P^2
=\frac{2942}{81}\Delta^2 .
$$

The exact coefficient uses 10,473 words with total weight 46,656 and 5,236 deleted occurrences. The rounded allowance 36.33 is safe for this scalar step. There is no outstanding cubic from $C$ in this formulation. The original remainder of $Q$ must still be paid. Retain the rotated multiplier on the flat skew term if other signs depend on it.

For a shared variable $F_p$ with $|F_p|\le\delta$ and $|h_\ell-\sum_p s_{\ell p}F_p|\le E_\ell$, a sufficient total charge in addition to the flat skew term is

$$
\bar\mu\left[
\frac{2942}{81}B_0\Delta^2
+\delta\sum_p\left\|\sum_\ell s_{\ell p}Z_\ell\right\|_{\rm op}
+\sum_\ell E_\ell\|Z_\ell\|_{\rm op}
+\frac{\Delta^2}{2}\mathbb E\left[D_P^2\left(\sum_i|X_i|\right)^2\right]
\right].
$$

The $Z_\ell$ act from three real coordinates into four. Triangle inequality and $\sum_p |s_{\ell p}|=d_\ell$ justify the gain at first order. The substitution error attaches to the **combined** map. Discarding the scalar component of a four-dimensional insertion before pairing requires a separate argument.

## 4. The zero-allowance counterexample

Work in the two-block window with bases $b_1=(1,0,0,0)$ and $b_2=(2,0,0,0)$. On the plaquette extending from the base link by $+e_1$, set only the opposite positive longitudinal link to $U=\exp(\alpha n)$ with $|n|=1$, $0<\alpha\le1/30$. All other links are identity. This is a small-angle test of the claimed geometric estimate. No stationarity is assumed for that estimate.

At the two top vertices the unnormalized frame means are $(3+U^{-1})/4$ and $(3+U)/4$. Write $\phi=\arg(3+e^{i\alpha})$. The top link in the frame has log $(\alpha-2\phi)n$, and the left ascending link has log $\phi n$. Both use only swaps of two-letter words. The sum of deviations of the other letters is zero on both rows. The same plaquette occurs with coefficients $-1/2$ and $-1/4$ in the positive curl convention, so zero error would require $\alpha-2\phi=2\phi$. Yet

$$
\operatorname{Im}\big(e^{-i\alpha/4}(3+e^{i\alpha})\big)
=-4\sin^3(\alpha/4)<0 .
$$

Thus $\phi<\alpha/4$. No common plaquette vector makes these two zero-error equations true. The error here is cubic. A fixed percentage surcharge on a zero row still assigns zero. This example refutes the stated allowance as a geometric identity. It says nothing adverse about the curvature inequality at stationary fields.

## 5. Repairing the conversion to plaquette variables

Use the positive window links on $\{-1,\ldots,4\}\times\{-1,0,1\}^3$. Write $m=(3/2,0,0,0)$, $d_\ell=\frac12\sum_{j\ne i}|x_j-m_j|$ for $\ell=(x,i)$ and $\Delta=(101/100)\delta$ in this section. The site mean of Review 129 has length $r_x$. After the site-frame change it is real positive and the central base link is identity.

**A window radius valid up to $1/30$.** At a site $v$ let $n$ be its distance along axis 0 to the nearer base, and $s$ its number of nonzero transverse coordinates. Prepend the central longitudinal step to words from the nearer base so all start at the farther one. This adds an identity link in the frame. Pair equally labelled steps in order. The number of adjacent unlike-letter swaps to reorder two sampled words is their inversion distance. For two independent draws let $q_v$ be its mean square. The twelve $(n,s)$ classes give $\max q_v=33787/1200$ by integer enumeration. Hence

$$
r_v^2\ge1-q_v\delta^2/2,\quad r_v\ge r_*=124/125,\quad
1-r_v\le k_v\delta^2,\qquad k_v=125q_v/498 .
$$

A uniformly marked step moved to the end of a uniform word to the farther endpoint leaves a uniform word to the nearer endpoint. Its expected number of transverse swaps, averaged over both bases, is $d_\ell$. Thus $|U'_\ell-1|\le d_\ell\delta/r_*$. Since $d_\ell\le9/4$ and $(101/100)^2(r_*^2-(9/240)^2)>1$, the chord-to-angle inequality $2\arcsin(u/2)\le u/\sqrt{1-u^2/4}$ gives $|h_\ell|\le d_\ell\Delta$.

**Choice of a common strip variable.** For a square with axes $i<j$, use the difference of products on its two outward two-step paths, first $i$ then $j$ minus first $j$ then $i$. Orient by multiplying by the two step signs. Take its imaginary part. The quaternion difference has norm at most $\delta$ since multiplying by the inverse of the second path gives the plaquette minus identity. For squares away from the central strip the outward directions in their plane agree for both bases. This gives one common vector $F_p$.

For a middle square crossing from coordinate 1 to 2, use the **average of the two signed open differences** before taking the imaginary part. With lower and upper positive longitudinal links $A,D$ and outward transverse links $B,C$ on the left and right, the two differences, up to the common transverse sign, are

$$
E_1=AC-BD,\qquad E_2=CD^{-1}-A^{-1}B=A^{-1}E_1D^{-1}.
$$

Thus each differs from the average by at most $g_p\Delta\delta$, where $g_p=(d_A+d_D)/2$. Set $g_p=0$ off the middle strip. This construction keeps $|F_p|\le\delta$.

**Swap weights.** From each base independently sample a shortest word to the farther endpoint, mark a uniformly chosen occurrence of the link direction, then move it to the end. For each swap let $c$ be the sum of deviations of the prefix and suffix **excluding the two exchanged letters**. Weight by the word, the mark and the $1/2$ base probability. Define

$$
u_\ell=\mathbb E\sum_{\rm swaps} c,\qquad
v_\ell=\mathbb E\sum_{\rm swaps}(c+g_p).
$$

For each swap of marked $i$ past direction $j$ with step sign $\tau_j$, contribute $\tau_j$ times its weight if $j<i$, and $-\tau_j$ times its weight if $j>i$, to $s_{\ell p}$. These are signs for the positive target link. The checker independently differentiates the site means and finds the same linear row for every link. The absolute row sums equal $d_\ell$.

**Noncrossing links.** Use the orientation from the nearer vertex $x$ to the farther $y$, reversing the sign of the final log if needed. Subtract the two site means as $r_x U'_\ell-r_y$. The telescoping differences have the form prefix times open difference times suffix. Removing the prefix and suffix costs at most $c\Delta\delta$ by unitarity. Switching to the middle average costs $g_p\Delta\delta$. The imaginary part on the left is $r_x\operatorname{sinc}(\theta)h_\ell$, $\theta=|h_\ell|$. For the remaining conversion use $1-\operatorname{sinc}(\theta)\le\theta^2/6$.

**Crossing links.** For $x_0=1$, $y=x+e_0$, denote the two separate site means in the frame by $M_v^+,M_v^-$, and write $U'=e^h$. Use the exact difference

$$
\frac12\big[(M_x^+U'-M_y^+)e^{-h/2}-(M_y^-U'^{-1}-M_x^-)e^{h/2}\big]
=r_x e^{h/2}-r_y e^{-h/2}.
$$

The imaginary part has coefficient $(r_x+r_y)\operatorname{sinc}(\theta/2)/2$ on $h$. Drop the prefix and suffix as above. Reflection of the marked words gives equal signed weights for each of the two diagonals of a middle square, which the checker verifies. Replacing the paired terms $(E_1e^{-h/2}+E_2e^{h/2})/2$ by their plain average costs at most

$$
\delta\left(1-\cos(\theta/2)+g_p\Delta\sin(\theta/2)\right)\le g_p\Delta\delta .
$$

Here $g_p\ge1/4$, $d_\ell\le3/2$, $d_\ell^2\Delta\le1$ and $\sin(\theta/2)\le1/2$. Thus the same allowance $v_\ell$ covers the extra half-links.

**Final per-link charge.** Let $a_*=101/100$. For a noncrossing link use $k=k_x$ at the nearer endpoint and $j=6$. For a crossing link use $k=(k_x+k_y)/2$ and $j=24$. The result is

$$
\boxed{
E_\ell=v_\ell\Delta\delta
+a_* d_\ell\left(k+\frac{a_*^2d_\ell^2}{j}\right)\delta^3 .
}
$$

| Quantity over the 459 positive links | Maximum | Mean |
|---|---:|---:|
| Outside letters $u_\ell$ | $1529/240$ | $8761/4590$ |
| With the two diagonals $v_\ell$ | $3097/480$ | $18773/9180$ |
| Complete $E_\ell/\delta^2$ through $1/40$, rounded up | 6.704588 | 2.119275 |
| Complete $E_\ell/\delta^2$ through $1/30$, rounded up | 6.767249 | 2.137221 |

These are geometric coefficients. Their averages cannot be inserted as uniform bounds on an optimized form.

**If the optimizer uses corner holonomies.** The vector above is tied to the open differences. To use a fixed-corner imaginary plaquette instead, pay the transport or keep the difference explicit. A safe additional allowance per swap is $\delta\Delta$ times the sum of the two largest $d$ values on its square. Indeed, to express the oriented loop minus identity, multiply the open difference by the two inverse letters of one path on the right, on the left, or split between the sides at a middle corner, with sign chosen for the orientation. Each such operation changes it by at most that allowance. Averaging the two diagonals preserves the bound. A log in place of the imaginary part costs at most $\delta^3/6$ more per swap. The table uses the open variables only. To make a joint signed estimate with Wilson terms, use the same variables consistently or charge these differences.

## 6. A second-order bound for moving the divergence rows

The following gives a way to replace a mean-length heuristic with a moment estimate. All paths in this section start at the **block centre** and are expressed in the two-block window frame. At site $v$ let $N_v$ be the mean of these shortest path products, $S_v=N_v/|N_v|$, and $\nu_v$ the mean of the signed sums of their link logs. For each internal edge $(x,y)$ write $\widehat U=S_x e^h S_y^{-1}$. Its window midpoint velocity is carried to the block midpoint by the adjoint of

$$
R=\widehat U^{1/2}S_y e^{-h/2}
=\frac{M}{|M|},\qquad M=(S_x e^{h/2}+S_y e^{-h/2})/2 .
$$

This follows from the principal-root formula $\sqrt q=(1+q)/|1+q|$ for unit quaternions away from $-1$. The rotation of site coordinates at the block centre is common to every row of that block and is immaterial to the homogeneous divergence condition.

Let $\widetilde M$ use $N_x,N_y$ in place of $S_x,S_y$. Choose an endpoint uniformly and take a uniform shortest path to it. Define $D$ as the sum of the window deviations on that path plus $d_e/2$. Let $p_v$ be the mean squared permutation distance for two block words to $v$, divided by $2(1+r_0)$. Thus $1-|N_v|\le p_v\delta^2$. Write $d_e^b$ for half the number of nonzero transverse coordinates relative to this block's centre. For imaginary $A$,

$$
\left|\operatorname{Ad}(R)A-A-(\nu_x+\nu_y)\times A\right|
\le T_e^{\rm err}\delta^2|A|,
$$

$$
T_e^{\rm err}=a_*^2\big(\mathbb E D^2+(\mathbb E D)^2\big)
+p_x+p_y+\left(\frac{d_e^b}{2r_0}\right)^2 .
$$

To see this, scale the window logs by $t$ in $\widetilde M$. The first derivative at zero is $(\nu_x+\nu_y)/2$ because the half-link terms cancel. On the whole interval its norm is at most $\Delta\mathbb ED$, and the second derivative has norm at most $\Delta^2\mathbb E D^2$. Taylor's formula on $\widetilde M A\overline{\widetilde M}$ gives the first two moments in the bound. Replacing $\widetilde M$ by $M$ costs at most $2|M-\widetilde M||A|$. The final normalization costs $(1-|M|^2)|A|=|\widehat U-1|^2|A|/4$. Section 2 bounds that chord.

This charges the error **per internal edge**. Retain the same error vector with opposite incidence signs at its endpoints if the optimization permits cancellation. If $\nu$ is then expressed using the shared plaquettes, the uncertainty on $\nu_x+\nu_y$ is at most the sum of the absolute linear coefficients times $E_\ell$ from §5. Apply the appropriate operator norms for all free multipliers and all lent terms. The estimate by itself supplies no window margin.

## 7. Why the flat one-face test has minimum 54

For the linearized VOL14-C map $L_0$, the connector corrections are a coarse gradient. Applying the coarse curl cancels them. Thus each coarse curl is the average, over 81 offsets, of the sum of the nine fine curls in its translated $3\times3$ patch.

For a fixed orientation and offset the patches tile their coordinate planes. A given fine square belongs to exactly nine patches when all coarse positions and offsets are counted. The two transverse offsets are forced by its transverse coordinates modulo three. The two longitudinal offsets have three choices each. Consequently

$$
\|d_{\rm coarse} L_0 a\|_{1}\le \frac9{81}\|d_{\rm fine}a\|_1,
$$

where the norm sums the magnitudes over oriented squares, counting each positive orientation once. A unit value on one coarse link with zero on all other links has six unit incident curls. This forces a fine cost at least 54. Taking unit velocity on the 27 crossing links of that face and zero elsewhere gives exactly that mean. Its 54 single incidences cost one each, and its double incidences cancel. The inequality is sharp on every compatible periodic torus. This conclusion concerns the specified linear test with the full sum of absolute curls. Extra stationarity information, sign correlations and nonlinear multiplier bounds are separate questions.

## 8. Replay and handoff

The source note has SHA-256 <code>1883b2d8ec553853e276b90292c027d898c4279ab86b6255620e0bf13eb5b18c</code>. The prior note's §3 was supplied separately in the conversation. Repository conventions are pinned to [515c1677](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/515c1677c6f090625196535ef42b691de33cb861). The checker uses the standard library and integers.

~~~sh
python3 -I -B ym4_frame_review.py
python3 -I -B -O ym4_frame_review.py
python3 -I -B ym4_frame_review.py --links
python3 -I -B ym4_frame_review.py --strips
python3 -I -B ym4_frame_review.py --rotations
~~~

| Output | Meaning |
|---|---|
| checks.txt | Finite checks, including the four exact positive determinants and required surpluses |
| links.tsv | Positive link, $d_\ell$, numerator of $m_\ell$ over 46,656, $u_\ell,v_\ell$, coefficient of $\delta^3$ in §5, then complete bounds on $E_\ell/\delta^2$ rounded up in millionths |
| strips.tsv | Coefficients $s_{\ell p}$ over 17,280. The square is identified by its lowest coordinate and its increasing pair of axes. Use the open variables of §5. The five identically zero axial rows are omitted. |
| rotations.tsv | The 432 internal rows. Each coefficient of the input log in $\nu_x+\nu_y$ is a signed numerator over 24. The repeated $T$ value is $T_e^{\rm err}$ for the whole output row, counted once. |
| controls.txt | Twelve deliberately altered versions rejected in local tests |

The four output modes reproduced the same bytes with and without optimization. The pinned 4D arithmetic scanner reported zero findings on the new checker. These checks validate finite arithmetic, signed rows and geometry. They do not test the optimizer's unseen matrix, the effects of every shared form, or the all-field conclusion. The original numerical margins should be replaced by a new calculation with explicit higher-order bounds. A blanket 15% allowance needs a termwise justification.
