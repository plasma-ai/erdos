---
name: integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/main_result
title: Equal pairwise least common multiples in dense sets
desc: |
  For every fixed positive density, the claimed result forces an lcm
  triangle in every sufficiently long initial interval at that density.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.**
[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/_index|Wijaya]],
`Erdos536_paper.tex`, Main Result, lines 27–33. For every real
$\varepsilon>0$ and all sufficiently large integers $N$, each subset
$A\subseteq\{1,\ldots,N\}$ of size at least $\varepsilon N$ contains
three distinct elements $a,b,c$ with
$$
\operatorname{lcm}(a,b)=\operatorname{lcm}(b,c)=\operatorname{lcm}(a,c).
$$
This is $f(N)=o(N)$ in
[[../wiki/problems/integer_sequences/E0536/_index|Problem 536]].

**Proof pointer.** In `Erdos536.erdos_536.lean`, lines 3009–3011,
`OMA.solution` applies the
[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/r1_main|discrete reduction]].
The first input comes from `E536.second_moment` on prime labelings,
`E536.local_lemma` controlling the mass at each vertex, and `E536.cover`
combining the local distributions by tensor products. The second input
is `roth_bound`.

**Read status.** Claims checked on 2026-12-20 against the TeX statement,
the closing application in Lean and the
[formal-conjectures declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/536.lean).
The proof was not checked in full or replayed.
