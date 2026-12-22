---
name: diophantine_problems/an_2026_powerful_products_consecutive_integers
title: Powerful products of consecutive integers
desc: |
  An claims that every product of at least three consecutive positive
  integers has a prime factor of multiplicity one, using spectral height
  inequalities and finite searches.
license: unstated
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T15:17:49Z
---

# Powerful products of consecutive integers

[[diophantine_problems/_index|..]]

[[diophantine_problems/an_2026_powerful_products_consecutive_integers/erdos_137|erdos_137]]: The Lean statement excludes a powerful product on every interval
$(n,n+k]$ of natural numbers with $k\ge3$, including $n=0$.

[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|theorem_1]]: An claims that every product of at least three consecutive positive
integers has a prime factor of multiplicity one.

[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|theorem_2]]: An claims that the only centers of triples of consecutive positive
integers whose product has no prime greater than three occurring
exactly once are $2,3,49$.

***

Xiru An,
[Powerful products of consecutive integers](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/fa8a96390240e6954f7cbcb3d6704800e3310b6e/Erdos-137.pdf),
15 December 2026, with
[Lean development](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/440bfff66c97b0fa8dfd8b6299a359ba4e201a54/Lean/src/UpFinalSolution.lean)
and companion
[A prime of multiplicity one in every product of three or more consecutive positive integers](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/8503677c251b82f2405a250deede49ae3e8b813a/Lean/Erdos-137-Lean.pdf),
17 December 2026. Page 10 of the first paper credits An with direction
and earlier work and OpenAI Codex and parallel agents with developing
the argument, writing and running the computations, checking the work
and drafting the paper. The companion also credits Antigravity agents
with contributions to the final Lean construction and checks.

**Holding terms.** No project license was stated at the repository root
on 2026-12-20. `Lean/LICENSE-OAI` gives Apache 2.0 for the bundled OpenAI
files. The manuscript and programs are not held. The
[reproduction archive](../../../wiki/problems/diophantine_problems/E0137/claims/evidence/assets/whole_claim/checks.tar.gz)
contains the reviewer's programs and three numerical tables from the
first edition for comparison.

**Digest.** The manuscript's
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|Theorem 2]]
claims a classification of triples whose only possible prime factors
of multiplicity one are $2$ and $3$. This is the short-block step in
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|Theorem 1]],
which would give a negative answer to
[[../wiki/problems/diophantine_problems/E0137/_index|Problem 137]].
The
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/erdos_137|Lean theorem]]
and companion state the same conclusion and use a comparison on the whole
block starting at length $13$.

**Read status.** Proof verified for the first paper on the stated
external premises. The
[[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/_index|whole review]]
of 22 December 2026 UTC includes independent finite calculations.
The [[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/_index|focused review]]
checks the use of both OpenAI preprints of 14 December. The claim
rests on Theorems 2.1 and 10.2 of the spectral height preprint.
The reviews verify only parts of their proofs, leaving the
simultaneous calibration and underlying tensor inequalities
unverified. The companion and Lean proof have separate limits.
