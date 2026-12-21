---
name: problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer
title: "Howe, Huffman, Kohlmeyer and Kruer on equality of sumset densities"
desc: |
  Claims an unrestricted criterion using a modular infimum and three
  alternatives, two of which test densities of exceptional sums.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: answered
scope: full
published: 2026-11-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689
  kind: formalization
  date: 2026-11-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5574
  kind: record
  date: 2026-11-12
- url: https://hexagonmath.org/abs/2611.00773v1
  kind: preprint
  date: 2026-11-21
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** For any two sets of positive integers with positive natural
densities put $s=d(A)+d(B)$ and let $\gamma$ be the infimum over $q\ge1$
of the fraction of residues modulo $q$ met by $A+B$. The authors claim
that $A+B$ has density $s$ if and only if $\gamma=s$, or $s<\gamma$ and
one of their three alternatives holds. These describe parallel circle
intervals with full background classes, two periodic sets up to density
zero, or a sparse exceptional section. In the last two cases their
interval tests are equivalent to density zero of specified exceptional
sums. Thus the criterion covers every pair, but it does not reduce every
case to a construction by rotations.

**Depends on.**
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1|Theorem 1.1 and the exact tests in Sections 2–3]].

**Credit.** The authors credit
[White and Claude](https://www.erdosproblemaday.com/report/335)
with the earlier ultimately periodic criterion.

**Formalization.** The authors credit OpenAI Codex with assistance. In
their 12 November submission they report an axiom audit and kernel replay
for the development containing
`Erdos335.Proposed.full_periodic_classification`, with only
`propext`, `Classical.choice` and `Quot.sound`.

**Dating.** The Justin Sun Prize submission opened on 12 November 2026
at 23:46 UTC and linked the release. Hexagon posted the overview on
21 November.

**Standing.** Claimed. The Hexagon record reports no part understood by
a human. The authors' checks were not repeated here and the mathematical
proof was not independently reviewed.
