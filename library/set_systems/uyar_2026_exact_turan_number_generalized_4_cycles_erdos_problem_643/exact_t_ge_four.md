---
name: set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/exact_t_ge_four
title: The exact extremal number for uniformity at least four
desc: |
  The Lean target states an eventual maximum of
  $\binom{n-1}{t-1}+\lfloor(n-1)/t\rfloor$ edges without a repeated
  disjoint union, for each fixed $t\ge4$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/_index|Uyar]],
abstract and Section 1.1 (p. 1), and the archived
`lean/Erdos643.erdos_643.variants.exact_t_ge_four.lean`, `OMA.solution`.

**Statement.** For each fixed $t\ge4$ and every sufficiently large $n$,
the target states that the largest family of $t$-sets on $n$ points
avoiding four distinct members $A,B,C,D$ with $A\cup B=C\cup D$ and
$A\cap B=C\cap D=\emptyset$ has size
$\binom{n-1}{t-1}+\lfloor(n-1)/t\rfloor$.

**Proof pointer.** The lower construction adds a maximum matching on
the remaining vertices to a full star. `OMA.solution` takes the type of
`Erdos643.erdos_643.variants.exact_t_ge_four` from formal-conjectures.
It applies `Exact.main` to a stability argument, a bound on missing
star edges and an incidence count outside the star.

**Read status.** Claims checked on p. 1 and against the statement in
`FormalConjectures/ErdosProblems/643.lean`. The final assembly was read,
without a build or a check of its inputs.

## Bears on

- [[../wiki/problems/set_systems/E0643/_index|Problem 643]].
  Adding one gives the claimed eventual
  forcing threshold for $t\ge4$.
