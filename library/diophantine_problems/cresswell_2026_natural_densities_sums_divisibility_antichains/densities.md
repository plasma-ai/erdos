---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities
title: ErdosLewin.densities
desc: |
  Cresswell's registered Lean theorem states the two complementary
  natural densities of represented and non-represented integers.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/_index|Cresswell's Lean project]],
[`Solution.lean`, lines 30–47](https://github.com/ben-cresswell4-crypto/erdos-1110/blob/25c1ef556d896db530e0aec65791ab985abbfff1/Solution.lean#L30),
let $p,q\ge2$ be coprime natural numbers. An integer is represented
if it is the sum of a finite subset of $\{p^iq^j:i,j\ge0\}$ that is an
antichain for divisibility. Among $1,\ldots,N$ the proportions of
represented and non-represented integers tend to $d$ and $1-d$,
respectively. The value of $d$ is $1$ for the unordered pairs
$\{2,3\},\{2,5\},\{3,5\}$, is $1/2,3/4,1/3$ for
$\{2,7\},\{2,9\},\{3,4\}$ respectively and is zero otherwise.

**Proof.** The term pairs `Erdos1110.density_classification` with
`Erdos1110.nonrepresentable_density`, matching the two limits in the
[[diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/theorem|density preprint]].

**Read status.** Claims checked against the complete entry file. The
[Palomar record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000016&version=1)
reports a comparator check on 12 December 2026 by `con-ron` and `nanoda`
with `propext`, `Classical.choice` and `Quot.sound` permitted. No build
or replay was made here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  asks for the second limit. This declaration gives no coprime family.
