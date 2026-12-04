---
name: problems/integer_sequences/E0983
title: Problem 983
desc: |
  Asks for estimates of the least $r=f(k,n)$ such that every $k$-element subset
  of $\{1,\ldots,n\}$ has more than $r$ members divisible only by primes from
  some set of $r$ primes, and whether $2\pi(n^{1/2})-f(\pi(n)+1,n)\to\infty$.
tags:
- Number theory
status: solved
claim: disproved
parts: [divergence]
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T21:44:44Z
---

# Problem 983

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0983/claims/_index|claims/]]: The 2 claim pages of Problem 983, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $n\geq 2$ and $\pi(n)<k\leq n$. Let $f(k,n)$ be the smallest
integer $r$ such that in any $A\subseteq \{1,\ldots,n\}$ of size $\lvert
A\rvert=k$ there exist primes $p_1,\ldots,p_r$ such that $>r$ many $a\in A$ are
only divisible by primes from $\{p_1,\ldots,p_r\}$.

Is it true that

$$
2\pi(n^{1/2})-f(\pi(n)+1,n)\to \infty
$$

as $n\to \infty$?

In general, estimate $f(k,n)$, particularly when $\pi(n)+1<k=o(n)$.

**Formulation.** The first question is the part `divergence`. The second asks for an estimate of $f(k,n)$ with no target rather
than a definite question, so it is open-ended: it is not a part, and it never blocks the standing.

**Status.** Solved: an accepted partial claim settles the definite first part
in the negative, and the open-ended second question does not block the
standing. The erdosproblems.com label was OPEN (page last edited 18 January
2026, accessed 2026-09-04). Pomerance answered the first question no in 1979
([[problems/integer_sequences/E0983/claims/1979_01_01_pomerance|Pomerance's disproof]],
an accepted partial claim on its refereed publication). A disproof posted in
the thread on 30 April 2026 reaches the same answer from the same theorem on
the primes and is pending
([[problems/integer_sequences/E0983/claims/2026_04_30_price|claim page]]).

**Source.** [erdosproblems.com/983](https://www.erdosproblems.com/983), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #983,
https://www.erdosproblems.com/983.

**References.**

- [Er70b] Erdős, P., Some applications of graph theory to number theory. Proc.
  Second Chapel Hill Conf. on Combinatorial Mathematics and its Applications
  (Univ. North Carolina, Chapel Hill, N.C., 1970) (1970), 136-145.
- [Po79] Pomerance, Carl,
  [[../library/primes/pomerance_1979_prime_number_graph/_index|The prime number graph]].
  Math. Comp. 33 (1979), no. 145, 399--408, DOI
  10.1090/S0025-5718-1979-0514836-7. Not an erdosproblems.com reference; added
  for the answer to the first question.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/481e61e870cb9f023794083070c7023229c4c069/FormalConjectures/ErdosProblems/983.lean)
(pinned at the repository's commit of 2026-11-11; the file was added on
2026-10-29), which states the two questions as the theorems
`erdos_983.parts.i` and `erdos_983.parts.ii`, each with proof `sorry`: that
$2\pi(n^{1/2})-f(\pi(n)+1,n)$ does not tend to infinity, tagged research solved,
and an asymptotic formula for $f(k,n)$ for every $k=k(n)$ with
$\pi(n)+1<k(n)=o(n)$, tagged research open.

## Current assessment

The Statement defines $f(k,n)$, for $\pi(n)<k\le n$, as the least $r$ such
that every $k$-element subset of $\{1,\ldots,n\}$ has more than $r$ members
divisible only by primes from some set of $r$ primes, and asks whether
$2\pi(n^{1/2})-f(\pi(n)+1,n)\to\infty$. Erdős gives a proof, due to him and
Straus, of $f(\pi(n)+1,n)\le2\pi(n^{1/2})+1$, display (14) of [Er70b]
(p. 139). He states that the prime number theorem with an error term turns
their proof into $f(\pi(n)+1,n)=2\pi(n^{1/2})+o(n^{1/2}/(\log n)^A)$ for
every $A$ (p. 140), which was not checked here, and he states their
conjecture of the divergence, display (18) (p. 140)
([[../library/integer_sequences/erdos_1970_applications_graph_theory_number_theory/_index|card]]).

The answer to the first question is no, by Pomerance in 1979 [Po79, p. 407].
For every $m\ge3$ with $p_m^2>p_{m-i}p_{m+i}$ for all $0<i<m$, which his
Corollary to Theorem 2.2 gives for infinitely many $m$, the integer
$n=p_m^2-1$ has $f(\pi(n)+1,n)=2\pi(n^{1/2})+1$, so the expression equals
$-1$ on an unbounded set of $n$. The lower bound behind this is Erdős's
display (17) [Er70b, p. 140] in the form Pomerance quotes, with three steps
that neither paper prints and this corpus supplies. Pomerance's $f$ excludes
$1$ from the sets and counts at most $r$ primes;
[[problems/integer_sequences/E0983/claims/1979_01_01_pomerance|the claim page]]
names those steps and reads the result against the Statement clause by
clause, and neither difference affects the answer. Pomerance conjectures on
the same page that the expression is unbounded, and says that he cannot show
this. Bloom's catalog
labeled the problem OPEN on the erdosproblems.com page accessed 2026-09-04,
and the remarks there credit the bounds to Erdős and Straus. Liam Price's
argument of 30 April 2026, pending on
[[problems/integer_sequences/E0983/claims/2026_04_30_price|its claim page]],
reaches the same equality from the same theorem on the primes, with a
different extremal set.

The second question, to estimate $f(k,n)$, particularly when
$\pi(n)+1<k=o(n)$, is open-ended: it is not a part, and it does not block the
standing. The results on it recorded here are those of [Er70b] that the
erdosproblems.com remarks state: the asymptotic at $k=\pi(n)+1$ above and
$f(cn,n)=\log\log n+(c_1+o(1))\sqrt{2\log\log n}$ for constant $0<c<1$,
with $c_1$ fixed by $c$, which the print credits to Erdős alone (p. 138). In
the thread, Wouter van Doorn's post of 8 October 2025 extends the value
$(4+o(1))n^{1/2}/\log n$ to $\pi(n)<k<(\frac32+o(1))n/\log n$, by a variant
of the Erdős–Straus construction and the monotonicity of $f$ in $k$; it is
not reviewed here.

Scope: the erdosproblems.com page (accessed 2026-09-04) and its thread
(accessed 2026-10-13), pp. 138--141 of [Er70b] and pp. 399, 400, 407 and 408
of [Po79], read on the page images of the prints. [Po79] was found through
the note results/0983 of Gupta's *Erdős problem notes*
([[../library/number_theory/gupta_2026_erdos_problem_notes/_index|card]]),
which points to it for the answer to the first question. Sources between
1979 and 2026 were not searched, for either question. As cached, neither the
erdosproblems.com page (accessed 2026-09-04) nor its thread (accessed
2026-10-13) says that Pomerance's paper answers the first question; the
thread cites it only for the inequality $p_{N-i}p_{N+i}<p_N^2$, in a reply of
30 April 2026. The project's own check of the answer is reported on the
claim page and is not a filed review; no proof is formalized.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/erdos_1970_applications_graph_theory_number_theory/_index|erdos_1970_applications_graph_theory_number_theory]]
- [[../library/primes/pomerance_1979_prime_number_graph/_index|pomerance_1979_prime_number_graph]]
- [[../library/primes/pomerance_1979_prime_number_graph/theorem_p407|pomerance_1979_prime_number_graph / theorem_p407]]

<!-- END problem library links -->
