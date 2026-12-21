---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1199
title: Erdos1199.erdos_1199
desc: |
  Mira Leung formalizes the two-color claim of Huang, Lian, Shao, Xiao,
  Xu and Zhang on infinite sumsets with repetitions.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[erdos-1199](https://github.com/miraleung/formal-conjectures-proofs/tree/fe89b6601e7a779f9a0a9832644ef2b1dbdcad17/erdos-1199),
version registered on 9 December 2026 in
[Palomar PALOMAR-2026-12-09-000064](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000064&version=1).
The solution header and formalization metadata give Apache 2.0
(read 2026-12-20). The metadata credits Gemini with assistance.

**Statement.** In `Solution.lean`, for every map from the nonnegative
integers to two colors there is an infinite subset $A$ such that any two
members of $A+A$ have the same color. Here $A+A$ includes $2a$ for each
$a\in A$.

**Proof pointer.** The solution invokes `erdos_1199_proof` at the end
of `Erdos1199/Proof.lean`. It converts the colors to Booleans. The
preceding argument uses an ultrafilter identity to transfer a hypothetical
counterexample to a coloring with a thick color class and then applies the
thick-class case. Leung credits the argument of
[[ramsey_theory/huang_2026_affirmative_answer_owings_sumset_question/theorem_1_1|Huang et al., Theorem 1.1]].

**Read status.** Claims checked. The theorem and final proof steps were read
on 2026-12-20. No build, kernel replay or verification of the supporting
lemmas was performed here.

**Bears on.** This covers
[[../wiki/problems/ramsey_theory/E1199/_index|Problem 1199]].
A coloring of the positive integers extends arbitrarily to zero, and
discarding zero from $A$ preserves infinitude and the sumset condition.
