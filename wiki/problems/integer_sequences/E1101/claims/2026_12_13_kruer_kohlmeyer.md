---
name: problems/integer_sequences/E1101/claims/2026_12_13_kruer_kohlmeyer
title: Kruer and Kohlmeyer on the growth of good sequences
desc: |
  The JenW1N submission claims that no good sequence is polynomially
  bounded, answering the first question of Problem 1101 in the negative.
authors:
- Liam Kruer
- Jensen Kohlmeyer
status: claimed
claim: disproved
scope: partial
settles: [polynomial]
published: 2026-12-13
submitted: null
links:
- url: https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d
  kind: record
  date: 2026-12-13
- url: https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution
  kind: formalization
- url: https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution/download
  kind: formalization
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Liam Kruer and Jensen Kohlmeyer claim that every good sequence
in [[problems/integer_sequences/E1101/_index|Problem 1101]] eventually
satisfies $u_n>n^k$ for each fixed $k\in\mathbb N$. In particular, no
such sequence has $u_n=O(n^k)$ for any $k$.

**Covers.** The polynomial question in full. Superpolynomial growth is
compatible with the subexponential growth of the second question.

**Depends on.** The
[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|Lean theorem on growth]]
excludes a polynomial bound even on an unbounded set of indices. The target
negates the equivalence of `True` with the existence of a polynomially
bounded good sequence.

**Credit.** Conjectures.io credits only JenW1N. The
[[problems/divisors/E0018/claims/2026_09_16_jenw1n|Problem 18 record]]
identifies the account with Kruer and Kohlmeyer. Their
[[problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|Problem 624 submission]]
names additional contributors. No further names are given for this result.

**Dating.** Conjectures.io records receipt at 03:26:45 UTC on 13 December
2026. The date is the site's submission and verification day. The date it
made the solution file public is unknown.

**Standing.** Claimed. Conjectures.io reports Lean kernel verification at
03:34:22 UTC on 13 December and approval on 15 December 2026. Its permitted
axioms were `propext`, `Quot.sound` and `Classical.choice`. No local build
or replay was made.
