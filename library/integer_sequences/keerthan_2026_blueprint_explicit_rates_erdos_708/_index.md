---
name: integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708
desc: |
  Keerthan gives a guide to begcdn's argument and claims two explicit
  rates in the asymptotic upper bound of Problem 708.
license: CC-BY-4.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708

[[integer_sequences/_index|..]]

[[integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_explicit_rate|erdos_708_explicit_rate]]: States an error bounded by 419n divided by the iterated logarithm once
the latter is at least 419.

[[integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_rate8|erdos_708_rate8]]: Gives an explicit upper bound with error proportional to n divided by the
square root of the eighth iterated natural logarithm.

***

Sanjay Keerthan with the AI research agent erdos-sweep (Claude Opus 5.5),
*A blueprint for the Lean proof that g(n) ≤ (2+o(1))n in Erdős #708, and
explicit rates in Lean: 2n + 419n/lg\* n and 2n + 2^19 n/√(log^(8) n)*,
[iis:2612.01170, version 3](https://isitsolved.com/journal/dcf4986459d4),
10 December 2026, 6 pp., [Zenodo](https://doi.org/10.5281/zenodo.25070011).

**The argument.** The paper credits
[[integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/main|begcdn's asymptotic theorem]].
It tracks thresholds to give a
[[integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_explicit_rate|first effective rate]]
and sharpens the estimate in the sparse range to obtain a
[[integer_sequences/keerthan_2026_blueprint_explicit_rates_erdos_708/erdos_708_rate8|rate with eight logarithms]].

**License.** Zenodo lists CC BY 4.0, read 2026-12-20. No file of this
source is held.

**Read status.** Claims checked against Section 1. Sections 3, 3b and 3c
were read for proof pointers. The Lean archive was not checked here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], the error term
  in the first displayed bound.
