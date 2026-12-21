---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d
title: "Theorem D: f(n) = 1 exactly for n = 2, 3 and f(n) = 2 exactly for n = 4, 5, 6, 7"
desc: |
  States that the least spread f(n) of Problem 393 equals 1 exactly for n = 2
  and 3 and equals 2 exactly for n = 4, 5, 6 and 7, so that f(n) is at least 3
  for every n from 8 on; deduced from the paper's Theorems A, B and C.
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:22Z
---

***

## Statement

**Definition** (p. 3). For $n\ge2$, $f(n)$ is the least $m\ge1$ such that $n!$
is a product of distinct positive integers whose least and greatest differ by
$m$. This is the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]. The paper
writes the definition with integers and for $n\ge1$; no such product exists
for $n=1$.

**Theorem D** (p. 3) lists the two lowest levels of $f$. The value $1$ is
taken exactly at $n=2$ and $n=3$, and the value $2$ exactly at $n=4,5,6,7$;
so $f(n)\ge3$ from $n=8$ on.

It rests on three classifications stated on the same page:

- **Theorem A**: $n!+1=m^2$ with $n,m\ge0$ only for $(n,m)=(4,5)$, $(5,11)$,
  $(7,71)$
  ([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|result page]]).
- **Theorem B**: $n!=x(x+1)$ with $n,x\ge1$ only for $2!=1\cdot2$ and
  $3!=2\cdot3$.
- **Theorem C**: $n!=x(x+1)(x+2)$ with $n,x\ge1$ only for $3!=1\cdot2\cdot3$,
  $4!=2\cdot3\cdot4$, $5!=4\cdot5\cdot6$ and $6!=8\cdot9\cdot10$.

The level $f(n)=1$ is the question of Erdős and Graham whether a factorial is
the product of two consecutive integers infinitely often; Theorem B's answer
is no. **Theorem G** (p. 3) continues the list to level $5$: the values $3$
and $5$ are never taken, and the value $4$ only at $n=8$, so $f(n)\ge6$ from
$n=9$ on.

**Source.** J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers*, preprint dated 17
December 2026, 23 pp.; Theorems A to D, p. 3; proofs, pp. 7--8; Theorem G,
p. 3, with its proof on pp. 9--10. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]]
names the edition read.

**Read status.** Claims checked: the statements of Theorems A, B, C, D and G
and the definition of $f$ were read clause by clause on the print. The card
records how far the proofs were read and why the results are recorded as
stated, not as verified here.

## Proof pointer

*Theorem B* (p. 7). If $n!=x(x+1)$, take $X=x+1$ in the paper's Lemma 3.1, so
that $X(X-1)=n!$ and the loss is the sum $S(n)$ of its Lemma 4.1. For
$n\ge7{,}982$ this contradicts Proposition 4.2(2). Below that the paper
reports a check that $4\cdot n!+1$ is a quadratic non-residue modulo some
prime $p>n$ for every $n\le7{,}981$ other than $2$ and $3$ (p. 7).

*Theorem C* (p. 8). If $n!=x(x+1)(x+2)$, take $X=(x+1)^2$, so that
$X-1=x(x+2)$ and $X(X-1)=n!\,(x+1)$. A prime dividing $x+1$ has its
multiplicity in $n!$ doubled, the others keep theirs, and the loss is at most
the sum $S_3(n)$ with the weights $\max(\Delta(j),\Delta(2j))$. For
$n\ge26{,}054$ this contradicts Proposition 4.2(3). Below that the paper
reports a check of the values of $z^3-z$ modulo primes above $26{,}100$ that
leaves $n=3,4,5,6$ (p. 7).

*Theorem D* (p. 8). $f(n)=1$ means $n!=a(a+1)$, which is Theorem B. If
$f(n)=2$ the factors are $\{a,a+2\}$, which is $n!+1=(a+1)^2$ and Theorem A,
or $\{a,a+1,a+2\}$, which is Theorem C. Removing $n=3$ leaves
$\{4,5,6,7\}$, and $4!=4\cdot6$, $5!=10\cdot12$, $6!=8\cdot9\cdot10$,
$7!=70\cdot72$ show that each has $f(n)=2$.

*Theorem G* (pp. 9--10). The windows of width $3$, $4$ and $5$ are taken by
their sets of offsets. Four consecutive integers go straight to Theorem A,
since their product plus $1$ is a square. Most other cases are reduced, by
residue classes of $a$, to disjoint pairs of consecutive integers or to a
square with its two neighbors, to which Lemma 7.1 applies with a smaller
share of $\log n!$. The two shapes $\{0,2,5\}$ and $\{0,3,5\}$ of width $5$
need the three-term bound of Proposition 8.1 in one residue class each. The
cutoffs reach $1{,}869{,}618{,}073$, and the ranges below them are cleared by
residue sieves that the paper reports, the last over $8\le n\le2\cdot10^9$.
The paper's Appendix A lists Theorem G among the results proved on paper
only, with searches that no kernel checked.

*In Lean.* The targets of the tree's `Challenge.lean` speak of a set of at
least two distinct natural numbers inside an interval. `spread_one` states
that such a set in an interval of length $1$ has product $n!$ exactly for
$n=2,3$, and `spread_two` that one in an interval of length $2$ exists exactly
for $2\le n\le7$; Theorem D's second level is the difference of the two.
`factorial_eq_two_consecutive` and `factorial_eq_three_consecutive` state
Theorems B and C. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
holds the Lean tree. In the Linux replay of 2026-12-21 the four targets passed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|receipt]]).
A graded statement review of 20 December found the four targets faithful,
the second level following from the two width targets together
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/grade|grade]]).
Its verdict on the Problem 393 targets as a whole, refuted-as-stated, rests on
two other targets, those for Theorem J(b) and Proposition 8.3, which state
weaker bounds than the paper's.
A second graded review, to which those two targets were put in their weaker
forms, found all ten faithful, with the verdict refutation-failed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/grade|grade]]).

## Dependencies

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|Theorem A]]
with what it depends on; Theorems B and C, Lemmas 3.1, 4.1 and 7.1 and
Propositions 4.2 and 8.1 of the paper, which have no pages here; and the
computations the paper reports for the ranges below its cutoffs.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: the
  theorem lists every $n$ with $f(n)\le2$, and with Theorem G every $n$ with
  $f(n)\le5$, namely $2\le n\le8$. Theorem B answers with no the question
  whether $f(n)=1$ infinitely often.
- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]:
  Theorems A, B and C give Corollary E (p. 3; proof, p. 8), that the only
  solution of $a!\,b!=c!$ with $1\le a\le b\le c-2$ and $c-b\le4$ is
  $6!\,7!=10!$.
