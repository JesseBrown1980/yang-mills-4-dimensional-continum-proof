# CIPC174 and CIPC175 local exact checkpoints — December 14, 2026

Status: **LOCAL_REPLAY / RESTRICTED / ARCHIVED**. This commit preserves byte-identical executable research bundles. It does not promote native Rust acceptance, the pending CIPC172 floor, full-field stationarity, a background-uniform estimate, or the continuum gap. The main-branch graph's previous accepted-node census is unchanged.

## Permanent archives

| Archive | SHA-256 |
| --- | --- |
| [CIPC174](CIPC174-local-checkpoint.zip) | `8e253733d2547dbbca542298c5c2570112ad8a3cba102281b2c30e66dbca69ee` |
| [CIPC175](CIPC175-signed-block-checkpoint.zip) | `8e1fc228170ed4f4a0e6447a36bc1104b32a00c4376e9ae807abbee8a97ef16f` |

The binary Git blob identities are respectively `07366435806cda7cf7adff42eb4e61a6bac8b269` and `4efb332934d51d0e200f9d672b31e2af04a0d6b8`, matched independently to the local archive bytes before creating the commit. Both ZIPs include the original CIPC170 field archive, source code, explanatory README, exact output rows, graded axes and internal SHA256SUMS. CIPC174 also contains FACE-BOUNDS and AXES. Original CIPC170 artifact 16772602096, original checkout fa47bd51b383ce263e3d9b10ce950a242c590b01, field SHA-256 47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1. Source chart and derivative contracts are pinned to [d4424bb0db7973661eeb2e56f0a6b93a861ffc75](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/d4424bb0db7973661eeb2e56f0a6b93a861ffc75), which is a separate research lineage, not incorporated by this archive commit.

## Replay in a temporary directory

From this directory (requires Python 3, unzip and sha256sum; exact legacy Python integer/rational verification, not a Rust port):
```sh
set -eu
sha256sum -c SHA256SUMS
archive="$PWD"
work="$(mktemp -d)"
mkdir "$work/174" "$work/175"
unzip -q "$archive/CIPC174-local-checkpoint.zip" -d "$work/174"
unzip -q "$archive/CIPC175-signed-block-checkpoint.zip" -d "$work/175"
(cd "$work/174" && sha256sum -c SHA256SUMS && python3 -B audit.py INPUT-CIPC170.zip > replay.hbp && cmp ROWS.hbp replay.hbp && sha256sum -c SHA256SUMS)
(cd "$work/175" && sha256sum -c SHA256SUMS && python3 -B signed_slice.py INPUT-CIPC170.zip GRADED-AXES.hbp > replay.hbp && cmp ROWS.hbp replay.hbp)
cmp "$work/174/GRADED-AXES.hbp" "$work/175/GRADED-AXES.hbp"
```

## Mathematical scope

- CIPC174: 5184 links, 7776 plaquettes and 64 face correction matrices. Conservative admissible chart radius 1/198744; refined graded ellipsoid passes all plaquette and positive-face checks. Conditional analytic variation bound 365341 (old 2700000); not enough for CIPC173 at the inherited residual.
- CIPC175: pair 253,257 in one crossing face, opposite coordinate displacement, physical chart metric 2I. Signed second and third derivatives enclosed over the three-dimensional box with axes 1/600000. Six symmetric Hessian entries and ten third-derivative entries. Restricted Hessian floor 7696048720723/2^40, restricted normalized mixed variation at most 1. Strict radial gate yields a unique restricted block minimum with physical chart-coordinate distance at most 35470388/2^60. Not the distance of actual corrected gauge links and not full-field stationarity.
- The 64-face isolation test and 108 affected plaquettes support this block only. The full 11520-dimensional tree-zero, zero-crossing-mean chart requires control of mixed off-block couplings and the correct Gram metric. No extrapolation from this block to the complete constrained Hessian.
- Native Rust port and hosted independent replay remain pending. Archived exact source is intentionally unchanged; preserve the original evidence even if later review finds a gap.

See [scope ledger](LOCAL-CERTIFICATES.hbp) and each archive's internal README for the complete original assumptions and replay details.
