---
name: diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/erdos_943
title: "Erdos943.erdos_943: the formal-conjectures upper bound"
desc: |
  Loveday claims the eventual upper bound $n^{o(1)}$ for the number of
  ordered pairs of powerful natural numbers summing to $n$, including
  pairs with a zero entry.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

In
[[diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/_index|Loveday's Lean development]],
`E943/Catalogue.lean`, lines 103–105, `Erdos943.erdos_943` states that
some real function $e$ on the natural numbers tends to zero and satisfies

$$
\operatorname{sumRep}(\operatorname{Nat.Powerful},n)\le n^{e(n)}
$$

for every sufficiently large $n$. The left side counts ordered pairs
of powerful natural numbers summing to $n$, as in the formal-conjectures
version of [[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

## Proof pointer

In the same file, `sumRep_le_orderedPairs_add_two` bounds the extra
contribution from $(0,n)$ and $(n,0)$ by two. The lemma
`catalogue_of_ordered_bound` applies to the case $u=v=1$ of the
[[diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/weighted|weighted theorem]].
Step ⟨1⟩4 of the manuscript uses the positive count with exponent
$\varepsilon/2$ to absorb the two endpoints into $n^\varepsilon$.

**Read status.** Claims checked. The definitions and final theorem in
`E943/Catalogue.lean` and the recovery of the upper bound in the
manuscript were read on 2026-12-20. The proof was not replayed.
