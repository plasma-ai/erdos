---
name: ramsey_theory/he_2026_erdos_lean/erdos_1199
title: Erdos1199.erdos_1199_pos
desc: |
  HongJin HE formalizes the claim that any two-coloring of the natural
  numbers has an infinite set of positive integers whose sums, doubles
  included, all have one color.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** HongJin HE, [[ramsey_theory/he_2026_erdos_lean/_index|erdos-lean]],
[ErdosLean/Erdos1199](https://github.com/hongjin-he/erdos-lean/tree/a48f5d530cc28e50f8580ad17826cb8f89b7d0e3/ErdosLean/Erdos1199),
18 September 2026, identified in
[the prize submission](https://github.com/TheJustinSunPrize/awards/pull/1201).
The repository license is Apache 2.0 (LICENSE, read 2026-12-20).
HE credits Claude with assistance.

**Statement.** For each $c:\mathbb N\to\{0,1\}$ there is an infinite set
$A$ of positive integers with $c$ constant on $\{x+y:x,y\in A\}$.
The theorem `erdos_1199_pos` in `Main.lean` uses the positive-set
definition in `Statement.lean`. Dropping the positivity clause gives
`erdos_1199`.

**Proof pointer.** HE follows §3 of Huang, Lian, Shao, Xiao, Xu and Zhang's
[[ramsey_theory/huang_2026_affirmative_answer_owings_sumset_question/theorem_1_1|two-color theorem]].
In `owings_bool` a counterexample would give a minimal subsystem
disjoint from its color reversal. Separating the two sets on finitely
many coordinates yields another counterexample with a thick color class,
contrary to the Hindman theorem in `Parts/HindmanThick.lean`.

**Read status.** Claims checked. Both definitions and the assembly in
`Main.lean` were read on 2026-12-20. The supporting lemmas were
not verified and the proof was not built or replayed here.

**Bears on.** [[../wiki/problems/ramsey_theory/E1199/_index|Problem 1199]]
includes all doubles, as does this sumset.
