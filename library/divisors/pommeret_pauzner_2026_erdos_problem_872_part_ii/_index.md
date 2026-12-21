---
name: divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii
desc: |
  A Lean formalization of the odd-center strategy claims that with
  Prolonger first, the minimax length is at most the ceiling of n/2
  minus the floor of n/48.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii

[[divisors/_index|..]]

[[divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii/l_upper_bound|l_upper_bound]]: The formalization claims a saving of at least the integer part of n/48
over the static upper bound for the primitive set game, for every
integer $n\ge48$ with Prolonger first.

***

Pommeret and Ilia Pauzner, formalization of Erdős Problem 872, part (ii),
[`FormalConjectures/ErdosProblems/872.lean`](https://github.com/ilpauzner/formal-conjectures/blob/d9299da16287d2347e375d9eec253eec455bae75/FormalConjectures/ErdosProblems/872.lean),
revision dated 11 October 2026. The file credits Pommeret with the
argument for plays respecting a restriction on Shortener's choices,
using Aristotle and Claude Opus 4.7. It credits Pauzner with extending
that argument to the minimax value with the help of Gemini 4 Argon.

**Digest.** The
[[divisors/pommeret_pauzner_2026_erdos_problem_872_part_ii/l_upper_bound|bound for the full game]]
would disprove the second proposed threshold of
[[../wiki/problems/divisors/E0872/_index|Problem 872]]
with Prolonger first. The file gives no proof for the first threshold.

**License.** The Lean header, read on 2026-12-20, gives Apache-2.0.
No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in the Lean file. Selected
proof steps were read. The development was not built or replayed here.
