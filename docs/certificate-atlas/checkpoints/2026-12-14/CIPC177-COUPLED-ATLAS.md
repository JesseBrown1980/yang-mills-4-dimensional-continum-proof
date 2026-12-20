# CIPC177 — coupled spherical dependency atlas and six-dimensional signed pilot

Status: LOCAL_REPLAY_PASS. Finite CIPC158 chart, original CIPC170 field, CIPC174 admissibility, CIPC175 signed jets. Parent CIPC176 research branch, not main. No change to strict source policy. Native/hosted acceptance pending.

## Structural certificate

The original tree gauge and crossing census give 2176 noncrossing free links and 64 faces with 27 crossing links and a zero-mean constraint. On each face choose integer Helmert columns v_k with k entries +1 and the next entry -k, k=1..26. These columns span the zero-sum subspace over the reals (not an integer unimodular basis). Their physical coordinate Gram diagonal is k(k+1), tensored with I3. The internal links have Gram I3. Thus 3840 groups, 11520 coordinates, 20800 exact orthogonality checks; no irrational normalization is required. The first two columns on the selected face are group 338: (253:+1,257:-1), group 339: (253:+1,257:+1,201:-2).

Enumerate the exact link support of every blocking path, then the tentative-group support and the implicit face correction support. Each plaquette summand depends only on the union of the corrected supports of its four links. Where the chart exists, any mixed derivative involving distinct groups that never co-occur in a summand is identically zero. No claim is made that the remaining support entries are nonzero. This applies to higher mixed derivatives as well, with joint hyperedge membership rather than graph cliques alone.

The 7776 plaquettes yield 3616 distinct support masks; face support size 298. The tentative direct graph has 350599 distinct off-diagonal possible pairs, corrected chart 3782272, and 3588608 structural zero pairs of 7370880. A single group has at most 2327 possible neighbors. For group 338, 1503 possible neighbors and 2336 zeros. The atlas is conservative, not the minimal graph and not a matrix positivity proof.

## Coupled signed pilot

The two groups on face 13 have coordinate metric diag(2I,6I). For 6 coordinate components bounded by 1/2400000, tentative link vectors are u+w, -u+w, -2w. The integer ellipsoid test uses the inherited authenticated graded axes. The checker independently encloses the constrained face correction determinant and 21 signed Hessian entries, including all 9 cross-group entries, using diagonal directional contractions and polarization on an enclosing link-coordinate box. The inherited source reconstructs the 108 affected plaquettes and all relevant face terms. The test uses generalized Gershgorin in the diagonal physical Gram metric, proving H >= (6214490015238/2^40) G in the six-coordinate box. The physical cross-block operator norm is at most 23753254596/2^40 (Frobenius bound with metric factor sqrt(12)). All nine cross entries exclude zero. No claim of six-dimensional stationarity or of positivity of the full field; only two groups have been coupled numerically.

## Replay

Use the CIPC174/175 extraction procedure in [README.md](README.md), including authenticated original input archive and graded axes. From that setup:
```sh
mkdir "$work/177"
python3 -E -s -B "$src/cipc177_atlas.py" "$work/177" > "$work/replay/177.hbp"
cmp "$src/CIPC177-ROWS.hbp" "$work/replay/177.hbp"
python3 -E -s -B "$src/cipc177_coupled.py" "$work/input" "$work/original174/INPUT-CIPC170.zip" "$work/replay/GRADED-AXES.hbp" > "$work/replay/177-coupled-full.hbp"
grep '^CIPC177_COUPLED' "$work/replay/177-coupled-full.hbp" > "$work/replay/177-coupled.hbp"
cmp "$src/CIPC177-COUPLED-ROWS.hbp" "$work/replay/177-coupled.hbp"
```
Both local replays matched byte-for-byte. Geometry output digests for GROUPS.hbp, SUPPORTS.hbp and ADJACENCY.hbp are in CIPC177-ROWS.hbp; the full masks are generated deterministically rather than tracked. Source pins: atlas SHA256 9dc2dc0e844e7980e34c96415413e6a4d7902353afcaafe2a8c555d5b3971c1a; coupled SHA256 448ecc9b012b43c043f52fa854dc880b10d6bc4b9967599fa24c374f5f144c2e; atlas receipt SHA256 50d43eacab2366713c4d1d097752b587fdafdc010c561ccb0f47eacf108460c8; coupled receipt SHA256 a566c80fd9ae956798df6ddcc75ecee199015b9e35f89863045322d8e68cd4a6.

Next: aggregate same-face and internal link support families, build interval block operators and signed Schur complement certificates. Dense graph materialization alone does not control the remaining mixed interactions or full stationarity.
