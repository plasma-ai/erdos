---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1
title: Theorem 1 on monochromatic cycles
desc: |
  For each $n\ge4$, every three-coloring of the edges of $K_{4n-3}$
  has a monochromatic simple $n$-cycle.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.**
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/_index|vinnor]],
`erdos-556.pdf`, §1, Theorem 1 (proposed), p. 1. The Lean proof of the
bound is `Erdos556.erdos_556` in
[Main.lean](https://github.com/vinnor/proof-ledger/blob/76eb2acc6d9888f388fe8d6e65523c21ba123f00/erdos/erdos-556/lean/Erdos556/Main.lean#L6-L9).

**Statement.** For each integer $n\ge4$ and every symmetric map from
ordered pairs of the $4n-3$ vertices to three colors,
there is an injective cyclic list of $n$ vertices whose successive pairs,
including the closing pair, all have the same color. There is no condition
on chords, on the diagonal or on use of all three colors.

**Formulation.** In
[Spec.lean](https://github.com/vinnor/proof-ledger/blob/76eb2acc6d9888f388fe8d6e65523c21ba123f00/erdos/erdos-556/lean/Erdos556/Spec.lean#L10-L36),
`Statement` requires `RamseyCycle n (4 * n - 3)` for every natural
$n\ge4$. Any edge coloring of $K_m$ gives a `Coloring m` by labeling its
vertices with `Fin m`, using `Fin 3` for the colors and filling the
diagonal arbitrarily. Symmetry recovers a well-defined edge coloring in
the reverse direction. In `HasMonoCycle` the injective map from `Fin n`
lists the vertices of a simple cycle. Its successor map adds one modulo
$n$, so the single color must work on the closing edge too.

**Proof pointer.**
[StitchFull.lean](https://github.com/vinnor/proof-ledger/blob/76eb2acc6d9888f388fe8d6e65523c21ba123f00/erdos/erdos-556/lean/Erdos556/StitchFull.lean#L18-L67)
combines separate even cases through $12$, the range $14$ to $48$ and
the range from $50$ onward. The odd cases from $7$ to $19$ are separate,
including the length-nine estimate on $33$ vertices. The next two
arguments cover $21$ and $23$ together and all odd $n\ge25$.

The remaining premise of `assemble_with_five` is `RamseyCycle 5 17`.
In
[C5Replay.lean](https://github.com/vinnor/proof-ledger/blob/76eb2acc6d9888f388fe8d6e65523c21ba123f00/erdos/erdos-556/lean/Erdos556/C5Replay.lean#L5-L10),
`RupTest.unsat` completes a refutation of the propositional formula
encoding the obstruction. The lemma `numeric_suffices` converts that
refutation into `FiveFinish.ramsey_five`. The main theorem supplies
this proof to `assemble_with_five`, leaving no five-cycle hypothesis.

**Bears on.** Forcing at order $4n-3$ makes the set of forcing orders
nonempty and bounds its least member by $4n-3$. Conversely, if that
least member is $r\le4n-3$, restrict any coloring to $r$ vertices.
The resulting cycle persists in the full graph. Thus this is precisely
the modified Statement of
[[../wiki/problems/ramsey_theory/E0556/_index|Problem 556]].
It gives the upper bound alone and excludes $n=3$.

**Read status.** Proof verified for `Erdos556.erdos_556` on 22 December
2026. The
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/replay_receipt|kernel replay]]
included the five-cycle proof terms. The
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/statement_fidelity/grade|graded statement review]]
found a full match to the modified Statement. The auxiliary integer and
witness theorems were outside the comparison.
