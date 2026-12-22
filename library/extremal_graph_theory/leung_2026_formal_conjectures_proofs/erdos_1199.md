---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1199
title: Erdos1199.erdos_1199
desc: |
  Mira Leung formalizes the two-color theorem of Huang, Lian, Shao, Xiao,
  Xu and Zhang on infinite sumsets with repetitions.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T00:51:15Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[erdos-1199](https://github.com/miraleung/formal-conjectures-proofs/tree/fe89b6601e7a779f9a0a9832644ef2b1dbdcad17/erdos-1199),
version registered on 9 December 2026 in
[Palomar PALOMAR-2026-12-09-000064](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000064&version=1).
The solution header and formalization metadata give Apache 2.0
(read 2026-12-20). The metadata credits Gemini with assistance. The
registered metadata gives different first names for the last three
authors of the cited preprint. Its title page names Rongzhong Xiao,
Leiye Xu and Shuhao Zhang.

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

**Read status.** Proof verified for `Erdos1199.erdos_1199` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|kernel replay]]
and a
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_1199/report|statement review]]
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_1199/grade|graded independently]]
on 2026-12-22. The final proof steps were also read. The reviewed theorem
covers $A+A$ with repetitions. It makes no assertion about arbitrary
weights or three summands.

**Bears on.** This covers
[[../wiki/problems/ramsey_theory/E1199/_index|Problem 1199]].
A coloring of the positive integers extends arbitrarily to zero, and
discarding zero from $A$ preserves infinitude and the sumset condition.
