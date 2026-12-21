---
name: additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes/oma_disproof
title: OMA.disproof on logarithmic complements of the primes
desc: |
  States in Lean that no set with $O(\log N)$ positive elements up to $N$
  represents every sufficiently large integer when added to the primes.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes/_index|The two versions by ovolee37]],
`OMA.disproof` at lines 5749–5750 of the November file and lines 5752–5753
of the December file.

**Statement.** The formalization claims that there is no $A\subseteq\mathbb N$
with both of the following properties.

- For every sufficiently large $n$ there are a prime $p$ and $a\in A$ with
  $n=p+a$.
- $\lvert A\cap[1,N]\rvert=O(\log N)$ as $N\to\infty$.

**Which type is negated.** The November file takes the type of
`Erdos32.erdos_32.variants.log_bound` from formal-conjectures. In the
[14 October version](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b91bfbd0ab620215163e6c488bbb916d5/FormalConjectures/ErdosProblems/32.lean)
this asserts existence, as the first step of `disproof_of_lem_translate`
requires. The
[11 December version](https://github.com/google-deepmind/formal-conjectures/blob/4bf4d85a756709d06bf2d0d5f8e89fd61110901d/FormalConjectures/ErdosProblems/32.lean)
already negates existence. Negating that type again would reverse the answer.
The imported revision was not established. In the Goldbach file the definition
`Erdos32.LogBound` asserts existence explicitly.

**Proof pointer.** The last line of `OMA.disproof` supplies
`OMA32Rad2.lem_translate` to `OMA32Rad.disproof_of_lem_translate`. The latter
applies `thm_block_one` to produce an integer in $[\lfloor X/2\rfloor,X]$
missed by every translate once $\lvert A\cap[0,X]\rvert+1$ falls below a fixed
positive multiple of $\log X\log\log X$. An eventual logarithmic upper bound
permits arbitrarily large such $X$. The Goldbach file then refutes the
conjunction of the three proposed answers using its second conjunct alone.

**Read status.** Claims checked on 2026-12-20. The two declarations, both
versions of the imported statement, the local definitions and the closing
deduction were read. The sieve proof was not checked or replayed.

**Bears on.**

- [[../wiki/problems/additive_bases/E0032/_index|Problem 32]], part `log`.
