---
name: problems/extremal_graph_theory/E0082/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: A Lean proof claim for regular induced subgraphs
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim that $F(n)/\log n$ tends to
  infinity. Conjectures.io reports a Lean kernel check of this limit.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://conjectures.io/results/d1dfe82e-e8ad-4fa3-bee6-52bcfd23b73e
  kind: record
  date: 2026-12-12
- url: https://conjectures.io/results/d1dfe82e-e8ad-4fa3-bee6-52bcfd23b73e/solution
  kind: formalization
- url: https://conjectures.io/problems/erdos82-erdos-82
  kind: record
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** For every $C>0$ and all sufficiently large $n$, every graph on
$n$ vertices has a regular induced subgraph on more than $C\log n$ vertices.
This is the full limit in
[[problems/extremal_graph_theory/E0082/_index|Problem 82]].
The header of `Main.lean` names the four authors and credits assistance
from OpenAI systems. JenW1N submitted the proof to Conjectures.io.

**Depends on.** The
[[../library/extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order/bounty_target|formal limit statement]]
uses the same maximum over guaranteed orders as the problem. The proof
incorporates code from the polynomial Freiman–Ruzsa formalization for an
entropy estimate. Only the statement has been checked here.

**Dating.** The
[record](https://conjectures.io/results/d1dfe82e-e8ad-4fa3-bee6-52bcfd23b73e)
dates verification to 12 December 2026 at 17:11:13 UTC. The
[public listing](https://conjectures.io/results) on 20 December showed
verified submissions with their targets and dates even before review.
The date here infers publication of the result from that practice. No
copy of the listing from 12 December was available. The record dates
approval to 15 December and certification to 17 December. It does not say
which of those days the proof and author list became public.

**Standing.** Claimed. Conjectures.io reports that the Lean kernel checked
`Bounty.target` with only `propext`, `Quot.sound` and `Classical.choice`,
without placeholders or native evaluation. Its report says the second
kernel, Nanoda, was not used. The proof has not been rebuilt or replayed
here.
