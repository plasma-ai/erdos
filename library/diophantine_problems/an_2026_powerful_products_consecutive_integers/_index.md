---
name: diophantine_problems/an_2026_powerful_products_consecutive_integers
title: Powerful products of consecutive integers
desc: |
  An claims that every product of at least three consecutive positive
  integers has a prime factor of multiplicity one. A companion manuscript
  follows the Lean development, which treats lengths 13 through 17 by a
  different argument.
license: unstated
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Powerful products of consecutive integers

[[diophantine_problems/_index|..]]

[[diophantine_problems/an_2026_powerful_products_consecutive_integers/erdos_137|erdos_137]]: The Lean statement excludes a powerful product on every interval
$(n,n+k]$ of natural numbers with $k\ge3$, including $n=0$.

[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|theorem_1]]: An claims that every block of at least three consecutive positive
integers has a product divisible by some prime but not its square.

[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|theorem_2]]: An claims that $2,3,49$ are the only centers of triples of consecutive
positive integers whose product has no prime greater than three occurring
exactly once.

***

Xiru An,
[Powerful products of consecutive integers](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/fa8a96390240e6954f7cbcb3d6704800e3310b6e/Erdos-137.pdf),
15 December 2026, with
[Lean development](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/440bfff66c97b0fa8dfd8b6299a359ba4e201a54/Lean/src/UpFinalSolution.lean)
and companion
[A prime of multiplicity one in every product of three or more consecutive positive integers](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/8503677c251b82f2405a250deede49ae3e8b813a/Lean/Erdos-137-Lean.pdf),
17 December 2026. An credits OpenAI Codex with assistance on the proofs,
computations and writing, and Antigravity agents with contributions to the
final Lean construction and checks.

**Holding terms.** No project license was stated at the repository root
on 2026-12-20. `Lean/LICENSE-OAI` gives Apache 2.0 for the bundled OpenAI
files. No file of this source is held.

**Digest.** The manuscript's
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|Theorem 2]]
classifies triples whose only possible prime factors of multiplicity one
are $2$ and $3$. This is the short-block step in
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|Theorem 1]],
which claims a negative answer to
[[../wiki/problems/diophantine_problems/E0137/_index|Problem 137]].
The
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/erdos_137|Lean theorem]]
and companion give the same conclusion and use a comparison on the whole
block starting at length $13$.

**Read status.** Claims checked. The first paper's statements, selected
proof passages, the companion's opening sections, the Lean definitions,
entry theorems and author's audit were read on 2026-12-20. Neither proof
was verified here.
