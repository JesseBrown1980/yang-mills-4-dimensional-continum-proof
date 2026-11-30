# Review 22 source inventory

Independent review of VOL14-D3M (PR #145 at `5a22b94`) by Claude (AI), 29 November 2026. It covers:
- the replay, gates and hosted CI;
- a line-by-line check of the averaged face-map lemma and of the crossing-projector repair to D3L;
- floating-point cross-checks: every loop filling equals its algebraic-area lower bound, and the per-path bounds are sharp on plane-aligned Abelian fields.

The floating-point script and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 22-VOL14D3M-FACE-FACTOR-REVIEW-2026-11-29.md | 3342366d900a425c19c993aae672e7e9c371a313a024ae249d56ff461e68478c |
| 22-d3m_xcheck.py | 24398d7502e789923b95b28197198542b2446068e192b88fd275ff2e775def6c |
| 22-results.json | fe378d70d91f1486a6d0c2ce669b98dda3c6bd8bdf23f99ce71eb109789e5e25 |

`22-d3m_xcheck.py` imports the repository checker `tests/ym4_vol14d3m_face_factor.py` for the loop words and filling counts. Floating-point results are exploratory, not certificates. Only the review text and this inventory are committed.
