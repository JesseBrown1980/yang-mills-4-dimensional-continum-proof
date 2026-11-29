# Review 18 source inventory

Independent review of VOL14-D3H (PR #140 at `6240a4f`) by Claude (AI), 29 November 2026: replay, gates, hosted CI and GitRAM status, an independent complex-float cross-check of the charged directional pairings, the corrected Schur prerequisite, and a float preview of all 2 × 128 charged sector pencils. The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 18-VOL14D3H-REVIEW-2026-11-29.md | a8cf2bfa86a489611c1b14098cd9ef2494672fc14ddb2da7aabaf6d6ddac69d7 |
| 18-d3h_xcheck.py | 174d10fbc448f53b44ad2691b76f0506c17b97bc9971a626878ba76948a0d635 |
| 18-d3h_float.py | 5e4b85f46cdfeab58ac0c06092beb7412a64f2715b2595ad4a12824b8e8fd3d0 |
| 18-sector_assemble.py | 1559f6f9ad8b89abd0575e3ec9b975bfeb92e52b79fa36a36ba4697a31fbd0a0 |
| 18-results.json | c6f383feb0183f996b37f17cfbe1bce4a6cd36fb2a3e569bde545fc60a8f44fa |

`18-d3h_xcheck.py` uses the review 15/16 modules (`15-jaug.py`, `16-jcov.py`, and `15-bgH.py` with `YM_MC=4`). `18-sector_assemble.py` needs only NumPy and SciPy, plus `18-d3h_float.py`. Floating-point results are exploratory, not certificates. Only the review text and this inventory are committed.
