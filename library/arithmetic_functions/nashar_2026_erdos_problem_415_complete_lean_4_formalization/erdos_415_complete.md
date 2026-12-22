---
name: arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete
title: Nashar's theorem Erdos415.erdos_415_complete
desc: |
  The two strict thresholds have the same two-term expansion but differ
  at $826$. Both strict orders of an adjacent pair have density $1/2$,
  and the natural weak order has density zero.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T15:17:49Z
---

***

**Source.**
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/_index|Nashar]],
[`Erdos415.erdos_415_complete`](https://github.com/midhatn/jsp-000342-erdos415-lean/blob/97ec99b1de98660944c625dbc999b3eb895364a8/Erdos415.lean#L81-L119)
with the
[definitions](https://github.com/midhatn/jsp-000342-erdos415-lean/blob/97ec99b1de98660944c625dbc999b3eb895364a8/Erdos415/Defs.lean#L21-L91)
in `Erdos415/Defs.lean`.

**Statement.** In consecutive blocks of $\phi(1),\ldots,\phi(x)$ let $F$
be the largest length for which every strict ranking occurs and $D$ the
largest length of a strictly decreasing block. Write $L_j$ for the $j$-fold
iterated natural logarithm of $x$, $\gamma$ for Euler's constant and
$\alpha=\sum_p p^{-1}\log((1-1/p)^{-1})$ over primes. As the integer $x$
tends to infinity both $F(x)$ and $D(x)$ have expansion

$$
\frac{L_3}{L_6}+(\alpha-\gamma+o(1))\frac{L_3}{L_6^2}.
$$

Both are asymptotic to $L_3/L_6$, so $F(x)/L_3$ tends to zero and has no
positive limit. The formula $F(x)=(c+o(1))L_3$ holds for $c=0$.
Every fixed strict ranking occurs at infinitely many starting positions.

At $x=826$, $F(x)=3$. There is a strictly decreasing block of length
four and no strictly increasing one. Thus at the first length $F(x)+1$
where some pattern is missing, the decreasing pattern can occur.

Among pairs $\phi(m),\phi(m+1)$ with $1\le m\le x$, the proportions of
increases, decreases and ties tend respectively to $1/2,1/2,0$.
Equality is the natural weak order at length two. It has no positive
limiting density, and both alternatives are more frequent.

**Proof pointer.** The upper bound in
[`UpperBound.lean`](https://github.com/midhatn/jsp-000342-erdos415-lean/blob/97ec99b1de98660944c625dbc999b3eb895364a8/Erdos415/UpperBound.lean#L227-L235)
controls $D(x)$ using prime divisor estimates and Mertens's theorem.
For the lower bound on $F(x)$,
[`Asymptotic.lean`](https://github.com/midhatn/jsp-000342-erdos415-lean/blob/97ec99b1de98660944c625dbc999b3eb895364a8/Erdos415/Asymptotic.lean#L717-L723)
assigns disjoint sets of primes to positions and uses the Chinese
remainder theorem to realize prescribed ranks in the upper half of
$[1,x]$. Since $F(x)\le D(x)$, the bounds give both expansions. Any
shorter permutation extends by appending higher ranks. Taking prefixes
recovers it, proving recurrence as the starting positions grow.

[`Finite826.lean`](https://github.com/midhatn/jsp-000342-erdos415-lean/blob/97ec99b1de98660944c625dbc999b3eb895364a8/Erdos415/Finite826.lean#L144-L296)
proves the totient evaluator correct up to $960$ and checks the absence
of an increasing quadruple by kernel reduction over all possible starts.
It supplies all six strict triples and a decreasing quadruple ending at
$826$. The prefix argument makes four the first incomplete length.

[`DensityTwo.lean`](https://github.com/midhatn/jsp-000342-erdos415-lean/blob/97ec99b1de98660944c625dbc999b3eb895364a8/Erdos415/DensityTwo.lean#L6-L27)
truncates the prime sum for $\log(m/\phi(m))$. Modulo the product $M$
of the retained primes, $r\mapsto M-1-r$ exchanges the two signs of
the consecutive difference. To recover $\log(\phi(m+1)/\phi(m))$ one
adds the difference of the discarded sums and $\log(1+1/m)$. Bounds on
near ties and on these corrections transfer the symmetry to the limiting
frequencies. The pair starting at $m$ has block index $m-1$ in the weak
ordering counts.

**Read status.** Proof verified for the combined theorem on 22 December
2026 by
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/replay_receipt|kernel replay]]
and
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/statement_fidelity/grade|graded statement review]].
The
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/statement_fidelity/report|review]]
covers all three answers with ties preserved in the natural order.
The conjunction does not specify the four totient values or count
the $15$ patterns reported in the manuscript.
The separate `totient_witness_823_826` was not a comparison target.

**Bears on.**
[[../wiki/problems/arithmetic_functions/E0415/_index|Problem 415]],
the first two questions and the weak-order reading of the third.
