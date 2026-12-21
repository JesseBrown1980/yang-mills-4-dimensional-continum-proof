# Imported strong-end certificates (rank 0 and rank 1)

Imported from [Metatagging-data-for-a-Quantum-universe](https://github.com/JesseBrown1980/Metatagging-data-for-a-Quantum-universe) at `main` commit `ff2fa5e4e442d3ace6819830038c33233b6363b6`.

- The unit tests and predictions are byte-identical copies.
- The two certificate modules are integer-only ports with seven listed edits: six powers `base ** exp` become `int_power(base, exp)`, and `need()` is defined locally rather than imported from `frame_matrix_exact`. The reason is that this repository's no-float gate refuses powers whose exponent it cannot prove non-negative, and the source helper module imports `dataclasses`.
- [`tests/test_ym4_strong_end_import.py`](../test_ym4_strong_end_import.py) pins every file by SHA-256. It undoes the seven edits and checks the SHA-256 of each source file, replays both checkers against the frozen receipts (byte-identical to the source receipts), and adds independent checks.

| File here | Source path | Role |
|---|---|---|
| `strong_end_dobrushin_exact.py` | `strong_end_dobrushin_exact.py` | rank 0: α ≤ 9β, mixing for β < 1/9 (source PR #13, predictions frozen at `3a8c73d`) |
| `strong_end_decimation_exact.py` | `strong_end_decimation_exact.py` | rank 1: exact quarter decimation, mixing for β ≤ 23/125 (source PR #15, predictions frozen at `bef01a5`) |
| `tests/test_strong_end_*.py` | `tests/test_strong_end_*.py` | the source repository's 22 unit tests, adversarial controls included |
| `PREDICTION-DOBRUSHIN-V1.hbp`, `PREDICTION-DECIMATION-V1.hbp` | `docs/STRONG-END-*-V1-PREDICTION.hbp` | the predictions frozen before each implementation |

The receipts are `docs/certificate-atlas/EXPECTED-YM4-STRONG-END-DOBRUSHIN-V1-20261220.hbp` and `EXPECTED-YM4-STRONG-END-DECIMATION-V1-20261220.hbp`. The note is [NOTE-YM4-STRONG-END-RANK0-RANK1-20261221.md](../../docs/certificate-atlas/NOTE-YM4-STRONG-END-RANK0-RANK1-20261221.md).

Do not edit these files here. A change belongs in the source repository first, then a new port with new pins and edits.
