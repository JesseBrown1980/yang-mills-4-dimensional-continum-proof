# Imported strong-end chain (ranks 2–3 and the revised comparison)

Byte-identical copies from [Metatagging-data-for-a-Quantum-universe](https://github.com/JesseBrown1980/Metatagging-data-for-a-Quantum-universe) main `5a23dc59e7cbf11c65de2e78e9da448bf7ac4c0b`. In each source PR the replication targets were frozen before the import, and each records its post-exploration origin.

| File | Source PR | Role |
|---|---|---|
| `ym4_rank2.py` | #20 | second exact decimation, β ≤ 13/40 |
| `ym4_followup69.py`, `ym4_projection_lift.py` | #21 | individual density costs (β ≤ 163/500) and the conditional-variance lift |
| `ym4_rank3.py` | #22 | direct third elimination, β ≤ 1/3 |
| `pr22.py` | #22 | byte-identical copy of `ym4_rank3.py` under the module name the cross-checks import |
| `ym4_range71.py` | #23 | revised comparison, β ≤ 17/50 |
| `ym4_bridge72.py` | #23 | independent orbit construction, with no project imports, plus the signed-time rows |
| `compare72.py`, `spacetime72.py` | #23 | cross-checks: 253 472 matrix entries; 182 272 physical time-weighted rows |

`tests/test_ym4_strong_end_chain.py` replays all of them and checks them against the receipts in `docs/certificate-atlas/`. The written analysis and its review status are in [the note](../../docs/certificate-atlas/NOTE-YM4-STRONG-END-CHAIN-20261222.md). These are fixed-lattice, strong-coupling results; the continuum mass gap is OPEN.
