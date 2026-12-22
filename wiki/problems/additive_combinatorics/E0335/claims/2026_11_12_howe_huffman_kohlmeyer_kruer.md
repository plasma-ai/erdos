---
name: problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer
title: "Howe, Huffman, Kohlmeyer and Kruer on equality of sumset densities"
desc: |
  Proposed characterization of all positive-density pairs by a modular
  infimum and three alternatives, two of which test densities of
  exceptional sums.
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
- url: https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper
  kind: preprint
  date: 2026-11-12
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
updated: 2026-12-22T15:17:39Z
---

***

**Claim.** For any two sets of positive integers with positive natural
densities put $s=d(A)+d(B)$ and let $\gamma$ be the infimum over $q\ge1$
of the fraction of residues modulo $q$ met by $A+B$. Then $A+B$ has
density $s$ if and only if $\gamma=s$, or $s<\gamma$ and one of the
three alternatives holds. These describe parallel circle intervals with
full background classes, two periodic sets up to density zero, or a
sparse exceptional section. In the last two cases the interval tests
are equivalent to density zero of specified exceptional sums.

**Covers.** The proposed criterion answers
[[problems/additive_combinatorics/E0335/_index|Problem 335]]
for all pairs, including those where neither summand meets every
residue class. The infimum uses actual supports, including isolated
elements. No existence of densities on individual classes is assumed.
The criterion leaves density tests in some cases.

**Depends on.** The proof of
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1|Theorem 1.1 and the exact tests in Sections 2–3]]
uses the periodic form of the characterization in the authors'
[November proof notes](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper).
The authors claim that if $d(A+B)=s<\gamma$ and the circle case
fails, at least one summand agrees with a fixed periodic set up to
density zero. The earlier argument allowed the pattern to change
between ranges.

**Scale premise.** The argument uses Theorem 8.7 of Ackelsberg and
Richter, arXiv:2604.12864v1, with the
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/review|independent proof in Part I of the supplementary review]].
The
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/grade|supplementary grade]]
confirms that the ordering in (8.14) on p. 56 can fail even for rapidly
growing prefixes. It checks the replacement for the full statement and
passes its application in Part II. The argument takes a common scale
for both indicators and every fixed positive integer multiple of the
prefix length. The local cyclic estimates use the opposite initial
segment fixed before choosing good starts. They need no uniformity
over subsets chosen after those starts.

**Standing.** Claimed. The modular bound rules out equality for
$\gamma<s$, and $\gamma=s$ implies equality. For $\gamma>s$ the
three alternatives each suffice. Both packing tests are exact.
Necessity for $\gamma>s$ still depends on two inputs from
Ackelsberg and Richter checked here at statement depth.

In both orders of the summands the argument needs Theorem 9.1,
clauses I–III, for a fixed opposite prefix. The derivation in §9.5
uses Theorem 9.9 as an external premise. Theorem 1.4 must also give
actual containment of the two positive distinguished sections in
parallel arc preimages with omissions of density zero. Independent
verification of these two special cases or of the full classification
would settle the remaining question of necessity.

**Review.** Plasma AI's
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/review|whole-claim review]]
of 22 December 2026 UTC returned **refutation-failed** for both
directions, both exact tests and the application. A separate
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/grade|grade of PASS]]
upholds that finding at the stated depth for external theorems.
The
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/_index|supplementary examination]]
supplies the proof of the scale theorem used here. Each review and
grade was by an independent mathematical reader (GPT-6) in a fresh
context. The
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/_index|source record]]
identifies the remaining external statements checked in application.
This does not grade the separate Ackelsberg–Richter claim.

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

The Hexagon record reports no part understood by a human. The
written reviews do not certify the Lean development or repeat the
authors' replay.
