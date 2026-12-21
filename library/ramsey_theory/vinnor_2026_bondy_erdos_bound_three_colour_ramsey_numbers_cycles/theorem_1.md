---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1
title: Theorem 1 on monochromatic cycles
desc: |
  The account vinnor claims that every three-coloring of the edges of
  $K_{4n-3}$ has a monochromatic simple $n$-cycle for every $n\ge4$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/_index|vinnor]],
`erdos-556.pdf`, §1, Theorem 1 (proposed), p. 1. The formal statement
appears in `lean/Erdos556/Spec.lean` and the conclusion in
`lean/Erdos556/Main.lean` as `Erdos556.erdos_556`.

**Statement.** For each integer $n\ge4$ and every symmetric map from
ordered pairs of the $4n-3$ vertices to three colors, the author claims
there is an injective cyclic list of $n$ vertices whose successive pairs,
including the closing pair, all have the same color. There is no condition
on chords, on the diagonal or on use of all three colors.

**Proof pointer.** In `StitchFull.lean` the even cases split at $14$ and
$50$, with shorter lengths treated separately. The odd cases include a
separate length-nine estimate on $33$ vertices. The remaining argument
`assemble_with_five` takes the five-cycle case as a premise. The main
file supplies it from `FiveFinish.ramsey_five` in `C5Replay.lean`, a
refutation certificate for order $17$.

**Read status.** Claims checked. The printed theorem and the formalization
from the symmetry and injectivity definitions through the final statement
were compared. The proof steps and certificate were not verified.
