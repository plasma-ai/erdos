---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_706/grade
title: "Problem 706 — statement fidelity grade"
desc: |
  Grade for Problem 706. The result disproves a polynomial bound. It leaves
  the broader estimate of the growth rate unspecified.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 706 — statement fidelity grade

***

**PASS.** I accept the **refutation-failed** verdict in `report.md`.
`Erdos706.erdos_706` matches the library statement and gives a full
negative answer to the polynomial question. It addresses only part of
the request to estimate $L(r)$.

## Independence and contract

I am the independent grader (GPT-6), examining the report on 2026-12-22
UTC in a fresh context, separate from the authors and reviewer. I checked
`report.md` against `verification.md`, the extracts identified in
`subject.md` and `Challenge.lean` (registry
`PALOMAR-2026-12-09-000020-v1`), frozen on 2026-12-22 at 00:32 UTC.
My reading was confined to these four files for each assigned problem.

The reviewer (GPT-6) records isolation from authorship, a fresh context,
the unchanged inputs and no excluded exposure. The separate assignment
on Problem 1199 supplies no premise or verdict here. I find no breach.
The report gives the complete restatement and all ten Erdős checklist
findings. Its three derivations and its attack on the meaning of a
polynomial bound test the essential clauses. It identifies the assumed
Mathlib conventions and uses no local claim or external theorem. Its
comparison with the exponential claim is conditional. All checks are
deductive, so there is no computation to reproduce.

## Mathematical check

For example, take three vertices at $(0,0),(3,0),(0,4)$ and distances
$\{3,5,9\}$. The inherited Euclidean metric and the adjacency field
force precisely the edges of lengths $3$ and $5$. The unused $9$ still
counts toward $r$. This tests both directions of adjacency and confirms
that the set size counts allowed distances. Coloring vertices separately
bounds the chromatic number by a finite integer.

I checked the boundary in the report's square coloring. Along a coordinate
where equal residues have distinct indices, an index gap of three leaves
two whole intervening intervals of length $d/2$. Attaining separation
$d$ would require the excluded right endpoint of the earlier interval.
Along that coordinate the gap therefore exceeds $d$. A single square
has diameter at most $d/\sqrt2$. Taking all color coordinates together
gives a finite bound $9^r$, so the least bound is well defined.

Negating the eventual inequality produces, for **each** $C$ and cutoff
$R$, some $r\ge R$ and admissible graph with $\chi>r^C$. This defeats
any eventual upper bound $K r^\alpha$ with fixed $K>0$ by taking a
natural $C>\alpha$ and $R$ large enough that $R^{C-\alpha}>K$.
Conversely, an eventual bound $r^C$ is itself polynomial. This rules out
a polynomial bound even for the least admissible $L$. It supplies no
exponential rate, integer witnesses for every $r$, or $7^r$ upper bound.

This grade concerns the supplied statements only. It certifies no proof,
build, replay or claim tier.
