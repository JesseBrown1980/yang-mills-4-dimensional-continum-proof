# The Bałaban obligation, assessed — 26 December 2026

> **Superseded, 27 December 2026.** The operator supplied the paper the next day. Theorem 2 has now
> been read and compared: [the comparison](BALABAN-THEOREM-2-COMPARISON-20261227.md). This note is kept
> because it records what was tried and what was unreachable; its open questions are answered there.

**This is documentation, not a certificate.** It carries no program, no receipt and no atlas node, because
what it records is a reading of outside literature and not a computation. Nothing in the proof chain
depends on it.

## The obligation

[`PROOF_OBLIGATIONS.md`](PROOF_OBLIGATIONS.md) has carried, under *Starting primary sources*:

> Historical constructive RG direction: Balaban, four-dimensional lattice gauge fields; **precise theorems
> to be matched before use.**

Nothing in this repository had matched them. This note records an attempt, and its limits.

## Why it matters here

Hypothesis **(H)** — node `YM4-27`, OPEN and untouched — says that finitely many blocking steps from the
bare coupling reach `rho <= 1/55`. That is a statement about where the sequence of **effective couplings**
goes under the renormalisation group.

The listing page of Bałaban's 1987 paper describes the same object: a *small field approximation*, a
construction of **β-functions**, and a **coupling constant renormalisation defined by a recursive system
of renormalisation group equations** — that is, the sequence of effective coupling constants `g_k`
generated from the bare coupling.

So (H) and that paper are about the same thing. Whether they are the *same statement* is the question
this note set out to settle, and **could not**.

## What the search establishes

**Three dimensions is done; four is not in the same state.** A 2026 paper on the two-dimensional
Yang–Mills–Higgs measure states that in the 1984–85 series Bałaban proves uniform estimates on the
effective theories as the spacing goes to zero — ultraviolet stability — and then says only that in the
later works he **"made progress towards"** proving ultraviolet stability in four dimensions. The change of
verb is the whole point.

**There is a named reason for it.** Two versions of a preprint by Dylan Z. Liu (Zenodo, 2026) state:

> In Bałaban's renormalization group analysis of four-dimensional SU(2) lattice gauge theory the
> ultraviolet stability bounds are proved **under the assumption that all effective coupling constants lie
> in a small interval**. The theorem that removes this assumption, **Theorem 2 of Bałaban's 1987 paper** on
> the generation of effective actions, **rests on a second-order perturbative computation that has not
> been published.**

The preprint argues Theorem 2 follows from the inductive assumptions of that paper, with the key condition
that a cumulative one-loop coefficient stay within a bounded distance of `b_0 k log L`, and computes
`b_0 = 11/(3 pi^2)` in Bałaban's normalisation.

## What could NOT be established, and why

**The statement of Theorem 2 was not read.** Three routes were tried and all failed:

| route | outcome |
|---|---|
| Project Euclid PDF of CMP **109**, 249–301 | refused automated fetch (bot protection) |
| Zenodo preprint PDF | returned as binary; not readable by the fetch tool |
| direct download of either | `zenodo.org` is not an allowed host from this workspace |

So the following are **open questions, not findings**:

- whether Theorem 2 asserts that the flow *stays* in a controlled range or that it *reaches* one;
- whether (H) is literally Theorem 2, a corollary of it, or merely a neighbour;
- whether the unpublished computation is load-bearing for what (H) would need.

**The "unpublished computation" claim rests on one author**, in two versions of one preprint. What
corroborates it independently is only the weaker "made progress towards" phrasing from a separate paper.
Treat it as the working picture, not as established.

## Disposition

- The obligation is **assessed, not resolved**. It stays open, now with a record of what was looked for.
- **The preprint is not imported.** It is a single-author, non-peer-reviewed document that was not read in
  full. It must not become a dependency of anything.
- **No node, no status, no claim moves.** `YM4-27` stays OPEN. `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay
  CONDITIONAL. The checked homogeneous endpoint stays at `beta <= 17/50`.

## What would close it

Access to two documents, either of which a reader with a library or an unrestricted network could supply:

1. **Bałaban, CMP 109 (1987) 249–301** — the statement of Theorem 2 and its hypotheses.
2. **The Liu preprint in full** — to see what is actually proved and what is assumed.

With the first alone, (H) can be compared line by line against Theorem 2, which is the comparison this
note was meant to make.
