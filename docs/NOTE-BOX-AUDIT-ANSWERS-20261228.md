# Five scope questions about the box arguments, answered from the repository (28 December 2026)

The questions came from an audit of the proof candidates [R82](certificate-atlas/NOTE-YM4-BOX-R82-20261223.md),
[R85](certificate-atlas/NOTE-YM4-BOX-R85-20261223.md), [R88](certificate-atlas/NOTE-YM4-BOX-R88-20261223.md),
[R90](certificate-atlas/NOTE-YM4-BOX-R90-20261223.md), [R91](certificate-atlas/NOTE-YM4-BOX-R91-20261224.md) and
[R93](certificate-atlas/NOTE-YM4-BOX-R93-20261224.md), which together claim a transfer gap for `0 < β ≤ 59/80` on every even cubic slice.

**What this page is.** It says where the notes and programs already answer each question. It proves nothing new and is not a
review. The six results stay proof candidates with no external review. The checked homogeneous endpoint stays at `β ≤ 17/50`.

| Question | Answer | Where |
|---|---|---|
| 1. Are all eight flux sectors of the slice covered? | Yes. The gap is stated on all gauge-invariant functions of the slice, winding sectors included. The charges are the sets of directions that contain a winding, eight on a three-dimensional slice | R82, sections 1 and 3 |
| 2. Only volumes that are powers of two? | No. Every even cubic side `L ≥ 4`: the rounds go from side `2n` to `2n + 2`. Odd sides, slices that are not cubes, and other boundary conditions are **not** claimed | R82, sections 2 and 8; the later notes reuse the rounds |
| 3. Is floating point used anywhere? | Not in the programs in this repository. They use integers with directed rounding, and the no-float gate of this repository passes on them | `tests/review82` to `tests/review93`, `scripts/no_float_gate.py` |
| 4. Are winding lines in the adjoint representation counted? | Yes. The 12 lines `χ₂(P)` of the `2³` slice are listed among the neutral states with `E = 4`, and the 4 lines of the `2²` slice likewise. R93 uses their own kernel eigenvalue `a₂²` in place of the weaker bound `u⁴` | R82, section 4; R85, section 2; R93, "Smaller point" |
| 5. Do the programs refuse wrong input? | Yes. The continuous-integration tests must refuse 7, 10, 10, 10, 8 and 8 altered inputs for R82, R85, R88, R90, R91 and R93. Each result also has a second program, `recon*.py` | `tests/test_ym4_review82.py` to `tests/test_ym4_review93.py` |

**Hosted runs.** On 24 December 2026, the last time they ran on `main`, all six workflows succeeded.

**What the answers do not settle.**

- Tamper controls and second programs test the arithmetic. They do not test the written lemmas: the kernel bound, the insertion
  bounds, the flux argument for weights of unknown sign, and the remainder lemmas of R91 and R93. Those need a human reader.
- The copies of the programs in the companion repository are not under a no-float gate. A scan of them with this gate gives 42
  static warnings about forms of code that the gate forbids. The programs in this repository are the ones that count.
- An outside AI reports that it replayed all six programs and their controls. That report is recorded as an AI report. It is not
  an external review.
