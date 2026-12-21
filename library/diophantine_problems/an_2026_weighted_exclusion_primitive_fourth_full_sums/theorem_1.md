---
name: diophantine_problems/an_2026_weighted_exclusion_primitive_fourth_full_sums/theorem_1
title: Theorem 1 and Erdos939.existenceClassification
desc: |
  The Lean classification states that the required set exists exactly
  for $r\ge5$ among integers $r\ge4$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/an_2026_weighted_exclusion_primitive_fourth_full_sums/_index|An's companion]],
Theorem 1 (p. 1), let $S_r$ consist of sets of $r-2$ distinct positive
$r$-full integers of gcd one whose sum is $r$-full. For every $r\ge4$,
$S_r$ is nonempty exactly when $r\ge5$, and infinite when $r\ge6$.
For $r\ge4$ no two positive coprime $r$-full numbers have $r$-full sum,
even allowing equal summands.

`Statement780.lean` gives the classification and pair exclusion as
`Erdos939.existenceClassification` and `Erdos939.noPrimitivePair`.
`Original.lean` spells out the failure of universal existence and the
four-full exclusion with the prime-factor predicate. The definitions and
infinitude for $r\ge6$ come from Eonwoo Yoo's modules under
`Erdos939PowerfulSums/`. These conclusions do not include the quantitative
count in An's earlier Theorem 2.

**Proof.** `Height780.lean` applies OpenAI's
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|cyclic height inequality]]
through `rationalBounds` to get the cutoff $2^{74}$. The README describes
a reduction to fourteen types of odd sums and a finite sieve.
`Classification780.lean` combines the exclusion with Cambie's example
and the binomial construction.

**Read status.** Claims checked against p. 1, `Defs.lean` and the two entry
files. The height and classification steps were read, without checking
the sieve or replaying the proof.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  still asks for finiteness at $r=5$.
