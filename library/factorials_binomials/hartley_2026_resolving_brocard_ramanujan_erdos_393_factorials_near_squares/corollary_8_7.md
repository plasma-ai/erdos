---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7
title: "Corollary 8.7: a! b! = c! has finitely many solutions with 2 <= a <= b <= c - 2"
desc: |
  States that the equation a! b! = c! has only finitely many solutions in
  integers with 2 <= a <= b <= c - 2, the case of two factorials of Problem
  373, with no explicit bound; deduced from the paper's upper bound for the
  gap n - f(n) of Problem 393.
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:22Z
---

***

## Statement

**Corollary 8.7** (p. 16). Only finitely many triples of integers with
$2\le a\le b\le c-2$ satisfy $a!\,b!=c!$. No bound on them is given.

**Corollary E** (p. 3) is a separate statement on the same equation: among
the triples with $1\le a\le b\le c-2$ and $c-b\le4$, the only solution is
$(a,b,c)=(6,7,10)$.

Corollary 8.7 is the case $k=2$ of
[[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]], which asks
for finiteness of $n!=a_1!\cdots a_k!$ with $n-1>a_1\ge\cdots\ge a_k\ge2$ for
every number of factors. The paper says (p. 16) that the problem with three or
more factorials on the right does not reduce to a single window in this way,
and that the corollary gives no usable explicit bound, since its Theorem J(b)
has no threshold. It does not present the result as first: it says that
Prizmic and max-otc have derived all of Problem 373 in Lean from the proof of
the abc conjecture in OpenAI's development, through Luca's deduction.

**Source.** J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers*, preprint dated 17
December 2026, 23 pp.; Corollary 8.7 with its proof, p. 16; Corollary E, p. 3,
with its proof on p. 8. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]]
names the edition read.

**Read status.** Claims checked: the statements of Corollaries 8.7 and E were
read clause by clause on the print. The card records how far the proofs were
read and why the results are recorded as stated, not as verified here.

## Proof pointer

*Corollary 8.7* (p. 16). A solution with $k=c-b\ge2$ writes $a!$ as the
product of the $k$ consecutive integers $b+1,\ldots,b+k$, a window of width
$k-1$, so $f(a)\le k-1$ for the $f$ of Problem 393. A comparison of sizes
shows $k<a$ and $2^k\,k!\le a!\le k!\,a^{a-k}$, hence $k\le(a-k)\log_2a$.
In the other direction,
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|Theorem J(b)]]
bounds $a-k\le a-f(a)-1$ by less than $3\log_2a$ once $a$ is large. The two
give $a<3(\log_2a)^2+3\log_2a$, which leaves finitely many $a$; and
$b+1\le a!$ with $c<b+a$ leaves finitely many $b$ and $c$ for each. The
finiteness is of all solutions; what is missing is an explicit bound, since
Theorem J(b) has no threshold.

*Corollary E* (p. 8). A solution with $c-b=k$ has $a!=(b+1)\cdots(b+k)$. For
$k=2$ and $k=3$ the paper's Theorems B and C list the products of two and of
three consecutive integers that are factorials, and only $6!=8\cdot9\cdot10$
has $b\ge a$. For $k=4$, $(b+1)(b+2)(b+3)(b+4)+1=(b^2+5b+5)^2$, so
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|Theorem A]]
leaves $a\in\{4,5,7\}$, each with $b<a$.

*In Lean.* The target `factorial_mul_factorial_finite` of the tree's
`Challenge.lean` states Corollary 8.7 as the finiteness of a set of triples
of natural numbers. `factorial_mul_factorial_near` states Corollary E for
natural numbers with $a\le b$ and $b+2\le c\le b+4$, so it also covers $a=0$,
where there is no solution. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
holds the Lean tree. In the Linux replay of 2026-12-21 both targets passed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|receipt]]).
A graded statement review of 20 December found both targets faithful to the
two corollaries, and noted that `factorial_mul_factorial_near` states only
that a solution must be $(6,7,10)$: that the triple is a solution is the
direct check $8\cdot9\cdot10=6!$
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/grade|grade]]).

## Dependencies

For Corollary 8.7:
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|Theorem J(b)]]
of the paper with what it depends on. For Corollary E:
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|Theorem A]]
and Theorems B and C of the paper, with what they depend on.

## Bears on

- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]:
  Corollary 8.7 is the case of two factorials, without an explicit bound, and
  says nothing for three or more. Corollary E identifies the one solution
  with $c-b\le4$.
