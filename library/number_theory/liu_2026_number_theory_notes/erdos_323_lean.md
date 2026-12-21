---
name: number_theory/liu_2026_number_theory_notes/erdos_323_lean
title: JSP269.erdos_323
desc: |
  Liu's Lean theorem states both lower bounds on the number of distinct
  sums of nonnegative powers, using a sieve and a multiplicity bound.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu,
[`Erdos323/JSP269/Solution.lean`, lines 31–50](https://github.com/peilinliu66-dev/number-theory-notes/blob/4806cba98f15e64781335a06422da12e14761411/Erdos323/JSP269/Solution.lean#L31-L50),
15 December 2026, in the
[[number_theory/liu_2026_number_theory_notes/_index|collection]]. The
README credits OpenAI Dot with additional formalization. The development's
`LICENSE` gives Apache-2.0, read 2026-12-20.

By `JSP269/Targets.lean`, lines 20–21, $f(k,m,x)$ counts the natural numbers
$n\le x$ for which some $v:\{1,\ldots,m\}\to\mathbb N$ gives
$n=\sum_i v(i)^k$, allowing zeros and repetitions. The theorem
`JSP269.erdos_323` states both of the following as $x$ tends to infinity
through the natural numbers, with no additional hypothesis.

- For every integer $k\ge1$ and real $\epsilon>0$,
  $x^{1-\epsilon}=O(f(k,k,x))$.
- For all integers $1\le m<k$, $x^{m/k}=O(f(k,m,x))$.

## Proof pointer

`bounded_good_boxes` combines `sieve323` with `Vertical.level_bound`.
The first selects tuples with restricted short relations. The second
bounds their multiplicity at each sum, using a rank argument with the
arithmetic Jacobian input from OpenAI's Vojta development
(`JSP269/LargePower.lean`, lines 20–24). The sieve allows an arbitrarily
small loss in the exponent at $m=k$ and takes zero loss for $m<k$.
The proof handles single summands separately.

**Read status.** Claims checked on 2026-12-20 against the definition,
the final theorem and the restatement `original323` in `VerifyFinal.lean`.
The proof structure was read in the source and
[submission 5832](https://github.com/TheJustinSunPrize/awards/pull/5832).
No build, replay or proof verification here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0323/_index|#323]] is the
  conjunction stated here. The sharper asymptotic in
  [[number_theory/liu_2026_number_theory_notes/erdos_323|Theorem 2]]
  is outside the Lean statement.
