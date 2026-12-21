---
name: factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/erdos_700_parts_ii
title: Erdos700.erdos_700.parts.ii
desc: |
  The Lean theorem asserts that infinitely many composite integers satisfy
  $f(n)^2>n$ for the minimum gcd of the problem.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/_index|The Lean development]],
`Solution.lean`, `Erdos700.erdos_700.parts.ii`.

**Statement.** Let $f(n)$ be the infimum in the natural numbers of the
values $\gcd(n,\binom nk)$ with $1<k\le\lfloor n/2\rfloor$. Infinitely
many nonprime natural numbers $n>1$ have $f(n)^2>n$. For these $n$ the
range of $k$ is nonempty and this infimum is the minimum.

**Proof pointer.** `Erdos700/Main.lean` combines `gcd_bound` in `Gcd.lean`
with `exists_triple` in `Primes.lean`. For primes $p<q<r$ with
$q-p<r-q$ and $2(r-p)^2<p$ the digit argument bounds every gcd from
below by $pq$ even for $0<k\le pqr/2$. The construction of arbitrarily
large triples uses a lower bound on the least common multiple of the first
integers, pigeonholing and halving gaps. The proof uses only a lower bound
on $f(pqr)$.

**Read status.** Claims checked against the definitions, theorem and
assembly in `Main.lean` on 2026-12-20. No Lean build was made here.

**Bears on.**
[[../wiki/problems/factorials_binomials/E0700/_index|Problem 700]],
an affirmative answer to the second question.
