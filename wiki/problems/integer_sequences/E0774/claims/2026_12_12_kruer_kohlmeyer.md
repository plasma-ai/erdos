---
name: problems/integer_sequences/E0774/claims/2026_12_12_kruer_kohlmeyer
title: Kruer and Kohlmeyer's uniform coloring theorem
desc: |
  Claims that a fixed positive extraction fraction gives a uniform bound
  on the number of dissociated sets needed to cover a subset of the
  natural numbers.
authors:
- Liam Kruer
- Jensen Kohlmeyer
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738
  kind: record
  date: 2026-12-12
- url: https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738/solution
  kind: formalization
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** For every $c>0$, Liam Kruer and Jensen Kohlmeyer claim one
finite number of colors suffices for all subsets $A$ of the natural numbers
in which each finite $B\subseteq A$ contains a dissociated subset of size
at least $c|B|$. Each color class is dissociated. In particular, any
infinite such $A$ is a finite union as in
[[problems/integer_sequences/E0774/_index|Problem 774]].

**Depends on.** The
[[../library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/erdos774_uniform|Lean coloring theorem]]
uses weighted extraction and a finite coloring estimate. The final proof
of `Original` takes the family of color classes.

**Credit.** Conjectures.io gives only the handle JenW1N, identified with
the two authors on the
[[problems/divisors/E0018/claims/2026_09_16_jenw1n|Problem 18 page]].
The
[[problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|Problem 624 submission]]
names four contributors. Whether others contributed here is unknown.

**Dating.** The record dates receipt to 17:51:19 UTC on 12 December 2026,
before [[problems/integer_sequences/E0774/claims/2026_12_12_yu|Yu's deposit]]
the same day. The verification date is used here. The time the solution
file became public is unknown.

**Standing.** Claimed. Conjectures.io reports Lean kernel verification at
17:54:43 UTC on 12 December 2026, permitting only `propext`, `Quot.sound`
and `Classical.choice`, and review approval on 15 December. It reports no
second kernel check. The file has not been replayed here.
