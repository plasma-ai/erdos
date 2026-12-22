---
name: number_theory/liu_2026_number_theory_notes/erdos_323_lean
title: JSP269.erdos_323
desc: |
  Liu proves both lower bounds for distinct sums of nonnegative
  powers with fixed parameters, using a sieve and a multiplicity bound.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T04:33:25Z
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

For $2\le m\le k$, `bounded_good_boxes` combines `sieve323` with
`Vertical.level_bound`. The sieve selects $\gg P^{m-\eta}$ tuples
of positive bases $v_i\le P$ by excluding short nonzero integer
relations among the $v_i^{k-1}$. A rank argument bounds the number of
selected tuples giving any one sum, independently of $P$ and the sum.
It uses the arithmetic Jacobian bound from OpenAI's Vojta development
(`JSP269/LargePower.lean`, lines 20–24).

Taking the largest integer $P$ with $mP^k\le x$ gives
$P\asymp_{k,m}x^{1/k}$. Dividing the number of tuples by the
multiplicity bound gives $\gg x^{(m-\eta)/k}$ distinct values.
In `JSP269/FinalTransferDot.lean` the choice $\eta=\min(1,k\epsilon)$
gives $(k-\eta)/k\ge1-\epsilon$ at $m=k$. For $m<k$ the sieve allows
$\eta=0$. The proof treats single summands separately.

**Read status.** Proof verified for `JSP269.erdos_323` by the
[[number_theory/liu_2026_number_theory_notes/evidence/verify/replay_receipt|kernel replay]]
and the
[[number_theory/liu_2026_number_theory_notes/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The proof dependencies include the arithmetic
Jacobian argument. The separate restatement `original323` in
`VerifyFinal.lean`, described in
[submission 5832](https://github.com/TheJustinSunPrize/awards/pull/5832),
was read on 20 December and lay outside the replay.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0323/_index|#323]] asks for
  these two lower bounds. The bounds extend to real cutoffs by flooring,
  as explained on the
  [[../wiki/problems/diophantine_problems/E0323/claims/2026_12_12_liu|claim page]].
  The sharper asymptotic in
  [[number_theory/liu_2026_number_theory_notes/erdos_323|Theorem 2]]
  and the density-zero variant for $m=k>2$ lie outside the Lean theorem.
