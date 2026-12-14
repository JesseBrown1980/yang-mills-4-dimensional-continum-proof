# CIPC174/175 — original archive and readable exact replay (December 14, 2026)

**Scope: LOCAL_REPLAY / RESTRICTED / HOSTED ACCEPTANCE PENDING.** No promotion of full-field stationarity, CIPC172, background uniformity or continuum mass gap. The original complete archives are retained at the immutable [preservation commit](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/f66344613bd0b7d740273f09c050c79da4b75603/docs/certificate-atlas/checkpoints/2026-12-14) and on [evidence/cipc174-175-original-zips-20261214](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/evidence/cipc174-175-original-zips-20261214/docs/certificate-atlas/checkpoints/2026-12-14). Do not import archived Python into the current tracked tree: the existing source gate correctly rejects it. No gate or allowlist is modified.

The readable replacement checkers below use signed integer interval arithmetic and explicit reduced integer pairs. The original CIPC174 rational-library operations were replaced by integer-pair operations, and both checkers now read externally extracted input members, authenticate the original input ZIP as bytes, verify the pinned manifest digest and all seven named member hashes, and bind the CIPC170 source receipt. No nested ZIP is tracked on this branch. The checkers are independent Python controls, not a native Rust port. Local normal-mode runs reproduced both original ROWS.hbp files and all three CIPC174 generated outputs byte-for-byte. This is not a hosted gate result.

## Source and output

- [audit.py](audit.py) — CIPC174 field, geometry, admissibility and conditional variation calculation.
- [signed_slice.py](signed_slice.py) — CIPC175 signed directional and mixed derivatives on the restricted crossing-pair block.
- [CIPC174-ROWS.hbp](CIPC174-ROWS.hbp), [CIPC175-ROWS.hbp](CIPC175-ROWS.hbp), [FACE-BOUNDS.hbp](FACE-BOUNDS.hbp), [replay digests](REPLAY-SHA256SUMS), [original archive digests](SHA256SUMS).
- [Scope record](LOCAL-CERTIFICATES.hbp). Original CIPC170 field SHA-256 47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1; checkout fa47bd51b383ce263e3d9b10ce950a242c590b01; source chart [d4424bb0db7973661eeb2e56f0a6b93a861ffc75](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/d4424bb0db7973661eeb2e56f0a6b93a861ffc75).

## Reproduce outside the tracked tree

Run from the repository root, with the preservation commit available (fetch its evidence branch if needed). Extract only after checking the original archive hashes.

```sh
set -eu
repo="$PWD"
src="$repo/docs/certificate-atlas/checkpoints/2026-12-14"
work="$(mktemp -d)"
git show f66344613bd0b7d740273f09c050c79da4b75603:docs/certificate-atlas/checkpoints/2026-12-14/CIPC174-local-checkpoint.zip > "$work/CIPC174-local-checkpoint.zip"
git show f66344613bd0b7d740273f09c050c79da4b75603:docs/certificate-atlas/checkpoints/2026-12-14/CIPC175-signed-block-checkpoint.zip > "$work/CIPC175-signed-block-checkpoint.zip"
(cd "$work" && sha256sum -c "$src/SHA256SUMS")
mkdir "$work/input" "$work/replay" "$work/original174" "$work/original175"
unzip -q "$work/CIPC174-local-checkpoint.zip" -d "$work/original174"
unzip -q "$work/CIPC175-signed-block-checkpoint.zip" -d "$work/original175"
(cd "$work/original174" && sha256sum -c SHA256SUMS)
(cd "$work/original175" && sha256sum -c SHA256SUMS)
unzip -q "$work/original174/INPUT-CIPC170.zip" -d "$work/input"
python3 -E -s -B "$src/audit.py" "$work/input" "$work/original174/INPUT-CIPC170.zip" "$work/replay" > "$work/replay/174.hbp"
cmp "$src/CIPC174-ROWS.hbp" "$work/replay/174.hbp"
cmp "$work/original174/ROWS.hbp" "$work/replay/174.hbp"
for f in AXES.hbp GRADED-AXES.hbp FACE-BOUNDS.hbp; do
  cmp "$work/original174/$f" "$work/replay/$f"
done
cmp "$src/FACE-BOUNDS.hbp" "$work/replay/FACE-BOUNDS.hbp"
python3 -E -s -B "$src/signed_slice.py" "$work/input" "$work/original174/INPUT-CIPC170.zip" "$work/replay/GRADED-AXES.hbp" > "$work/replay/175.hbp"
cmp "$src/CIPC175-ROWS.hbp" "$work/replay/175.hbp"
cmp "$work/original175/ROWS.hbp" "$work/replay/175.hbp"
(cd "$src" && sha256sum -c REPLAY-SHA256SUMS)
```

## Mathematical limitations

CIPC174 independently audits 5,184 links, 7,776 plaquettes and 64 crossing face matrices. Conservative radius 1/198744; graded region certified for the original fixture; conditional variation envelope 365341. CIPC175 certifies a three-dimensional block, crossing pair 253 and 257, with metric 2I, box coordinate bound 1/600000, Hessian lower bound 7696048720723/2^40 and normalized mixed variation bound at most 1. Its unique restricted minimum has physical chart-coordinate distance at most 35470388/2^60. The remaining 11,517 directions and off-block couplings are not certified by this result. Native Rust, full local existence and continuum obligations remain open.
