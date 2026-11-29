# Review 19 source inventory

Independent research review by Claude (AI), 29 November 2026, ahead of VOL14-D3I. It has three parts:
- a verified ball-arithmetic check of the D3I target on all 256 charged sectors at both D3F fixtures;
- a Krawczyk proof of an exact constrained stationary point next to each fixture, with the second variation certified there on all charged and neutral sectors;
- the Matrix Laws least-action ternary jump in Schur-complement form, which gives the bound on 12³ × 3L tori for every temporal length L.

The scripts (python-flint/Arb ball arithmetic plus floating point with explicit rounding bounds) and the result files are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 19-VERIFIED-SECTORS-EXACT-STATIONARY-POINT-AND-LEAST-ACTION-JUMP-2026-11-29.md | 175c7ec41028bd90ba69a329309ed6b9cef29b49a8a8fee0b18be61fb05f5853 |
| 19-ver_sectors.py | 3d464cfdeab578fa43cd9f15f34906b4debb71a050e36995e9a108ae735dc792 |
| 19-vs_lib.py | 9212b7e5d783a52aa866045ade385e736582b92bc971ebfe7d96a85803a234e6 |
| 19-la_newton.py | 47cbe17b3a51cedfcf2a43cfdfe9e4dafbcb947e0c36b61939876d2bc79880b8 |
| 19-la_cert.py | 9930f4a66a9dabfd0b21f4502acc32cfe2ab5b227d9966588d389f1b10904af3 |
| 19-la_jump.py | c294376a95ce3bd7806ff022a3eea28368db453d6a3d0dff08f58a3a9e66b594 |
| 19-fast_vs_arb.py | 01074e49c1d141d94b5b88725526e03c0b01d6ea6507c388ad16077546ada14e |
| 19-results.json | bd3b27903fe88537a0cb8c2c15dfe5e4b36867921473168fc5f73c39cd643a3d |
| 19-sector-data.json | 6d35c398e720d3624c260a5fc8804d90af540b04243bd7fb16dfa3bde6fd8f93 |

Requirements: python-flint ≥ 0.9, NumPy and SciPy, plus `18-d3h_float.py` (geometry). The D3F fixture enters as `rat_fixture.txt`, with one line per δ in D3F's seal format.

These are verified numerics, rigorous given the bilinear-form formulas that review 18 validated. They are not integer certificates. Only the review text and this inventory are committed.
