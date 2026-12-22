---
name: problems/set_theory/E0597/claims/2026_11_12_howe_huffman_kohlmeyer_kruer
title: An uncountable counterexample and independence for finite graphs
desc: |
  Howe, Huffman, Kohlmeyer and Kruer give a ZFC counterexample and,
  assuming ZFC is consistent, prove independence both for the universal
  finite assertion and for one fixed finite graph.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: answered
scope: full
evidence:
- reviewed
published: 2026-11-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-597/blob/279825a39739918a2553880a32ec9ab1dee1f780/paper/Erdos_597_Proof.pdf
  kind: preprint
  date: 2026-11-12
- url: https://github.com/Ghuffy1/erdos-597/tree/279825a39739918a2553880a32ec9ab1dee1f780
  kind: formalization
  date: 2026-11-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5572
  kind: discussion
  date: 2026-11-12
- url: https://hexagonmath.org/abs/2611.00783v1
  kind: preprint
  date: 2026-11-21
created: 2026-12-20T02:33:13Z
updated: 2026-12-22T05:01:40Z
---

***

**Claim.** Howe, Huffman, Kohlmeyer and Kruer claim a negative answer in
ZFC to the first question of [[problems/set_theory/E0597/_index|Problem 597]].
Some connected bipartite graph on $\aleph_1$ vertices with diameter at most
three and no $K_{\aleph_0,\aleph_0}$ fails the relation. Assuming ZFC is
consistent, they claim independence from ZFC both for the universal finite
question and for one fixed finite $K_4$-free target. The authors credit
ChatGPT with assistance in proof development, checking and exposition.

**Depends on.**
[[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1|Theorem 1.1]]
gives the uncountable target without assuming Baumgartner's negative
relation.
[[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2|Theorem 1.2]]
uses the continuum hypothesis for the negative finite case and Martin's
axiom for $\aleph_1$ dense sets for the positive one.
[[../library/set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3|Corollary 1.3]]
combines the two cases assuming consistency of ZFC. No native claim is
used.

The positive implication uses
[[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/main_theorem|Baumgartner's partition theorem]]
for $\omega_1\omega$ and every natural $n$, as stated in Chen, Garti
and Weinert, arXiv:1801.00238v1, p. 5, with [989Ba] identified on
p. 25. The original chapter and the label Theorem 3.5(a) cited in §7
were unavailable for checking. Neeman's Math 223S notes, Spring 2011,
pp. 16, 26 and 29, supply the two relative consistency implications
and the definition of Martin's axiom for unrestricted posets with
the countable chain condition.

**Acceptance.** Plasma AI accepted the written proof on 22 December 2026
UTC. An independent mathematical reviewer (GPT-6) found
**refutation-failed** for all five conclusions in the
[[problems/set_theory/E0597/claims/evidence/verify/whole_claim/report|whole-claim review]].
A distinct mathematical grader (GPT-6) upheld every verdict and
[[problems/set_theory/E0597/claims/evidence/verify/whole_claim/grade|graded each conclusion]]
**PASS**. They worked in separate fresh contexts, with no excluded
exposure reported. The
[[problems/set_theory/E0597/claims/evidence/verify/whole_claim/_index|review record]]
identifies the 12 November TeX source and the excerpts checked. The
external proofs and any formalizations are outside this acceptance.

The review covers the ZFC counterexample, failure for a fixed finite
$K_4$-free graph $H_0$ under the continuum hypothesis, success for
every finite graph under $\mathrm{MA}_{\aleph_1}$ and, relative to
consistency of ZFC, independence of the universal finite assertion
and the assertion for $H_0$ separately. The reviewer gives a finite
bound in the ordering argument that lets one choose $H_0$ in ZFC
before assuming the continuum hypothesis.

**Formalization.** The authors' Lean entry points are
`unrestricted_clause_false` and `finite_clause_independent` in
`Erdos597Object.Solution`. The latter treats the universal finite
sentence. The manuscript invokes Baumgartner's theorem for the positive
direction, while the Lean files give their own argument from Martin's
axiom. A separate
[formalization in lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents/blob/4e348fb43bba33a0838f31d80f2b32f9b7ff3e33/proofs/Erdos597.erdos_597.lean)
credits the four authors and states the negation of the first assertion
as `OMA.disproof`. It uses the tree before the two extra vertices are
added.
[Stone Mele's README](https://github.com/ssmele/erdos597-baumgartner-independence)
attributes that proof to Cameron Lyons. Its first public date is unclear.

**Dating.** The authors' prize submission of 12 November 2026 at 21:03 UTC
links the manuscript and formalization and describes both conclusions.
The Hexagon record dates version 1 to 21 November.

**Authors' checks.** The
[authors' verification report](https://github.com/Ghuffy1/erdos-597/blob/e7b37b80fd6d630aca52a22534276877444086b9/verification/report.md)
describes their own checks and an internal AI-assisted comparison of
statements. The paper is unrefereed and the formalization has not been
rebuilt or replayed here.
