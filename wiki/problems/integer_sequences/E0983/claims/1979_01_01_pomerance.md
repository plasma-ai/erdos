---
name: problems/integer_sequences/E0983/claims/1979_01_01_pomerance
title: Pomerance's disproof of the divergence conjecture
desc: |
  Pomerance's refereed 1979 paper proves on p. 407 that
  $f(\pi(x)+1,x)=2\pi(\sqrt x)+1$ for an unbounded set of $x$, from its
  theorem that infinitely many $n$ have $p_n^2>p_{n-i}p_{n+i}$ for all
  $0<i<n$ and a lower bound of Erdős. So the answer to the first question is
  no.
authors:
- Carl Pomerance
status: accepted
claim: disproved
scope: partial
settles: [divergence]
evidence:
- refereed
published: 1979-01
submitted: null
links:
- url: https://doi.org/10.1090/S0025-5718-1979-0514836-7
  kind: paper
  date: 1979-01
created: 2026-11-26T01:02:13Z
updated: 2026-11-26T02:28:19Z
---

***

**Claim.** Carl Pomerance, *The prime number graph*, Math. Comp. 33 (1979),
no. 145, 399--408
([[../library/primes/pomerance_1979_prime_number_graph/_index|library card]]),
proves on p. 407
([[../library/primes/pomerance_1979_prime_number_graph/theorem_p407|result page]])
that the conjecture of Erdős and Straus
$2\pi(\sqrt x)-f(\pi(x)+1,x)\to\infty$, the paper's (5.7), is false. The
paper's $f(k,x)$ is Erdős's: the least integer $r$ such that whenever
$1<a_1<\cdots<a_k\le x$ are integers, some $r+1$ of the $a$'s are composed of
at most $r$ different primes. Let $n$ satisfy the paper's (1.1),
$p_n^2>p_{n-i}p_{n+i}$ for every $0<i<n$, and let $x=p_n^2-1$. Pomerance
shows $f(\pi(x)+1,x)\ge2n-1=2\pi(\sqrt x)+1$, so that the Erdős–Straus bound
$f(\pi(x)+1,x)\le2\pi(\sqrt x)+1$, the paper's (5.6), holds with equality. The
lower bound is one that Pomerance quotes from [Er70b], the paper's [3],
without a display number; it is Erdős's display (17), p. 140
([[../library/integer_sequences/erdos_1970_applications_graph_theory_number_theory/_index|library card]]),
which Pomerance states with $t$ the largest integer such that every product
$p_ip_j$ with $i+j=t+2$ and $i\ne j$ is at most $x$; at this $x$, (1.1) gives
$t\ge2n-2$. The paper's Corollary to Theorem 2.2 (p. 400) gives infinitely
many such $n$, so equality holds for an unbounded set of $x$. Pomerance
conjectures on the same page that the expression in (5.7) is unbounded, and
says that he cannot show this.

**Covers.** The first question of
[[problems/integer_sequences/E0983/_index|Problem 983]], the part
`divergence`, answered no: $2\pi(n^{1/2})-f(\pi(n)+1,n)=-1$ for infinitely
many $n$. Not covered: the open-ended second question, to estimate $f(k,n)$,
on which the paper says nothing beyond (5.6) and the asymptotic it cites.

**Reading against the Statement.** This corpus's reading, clause by clause.
Erdős's own definition ([Er70b], p. 138) puts no lower bound on the $a$'s and
asks for $r$ primes with more than $r$ of the $a$'s of the form
$\prod_{i=1}^rp_i^{\alpha_i}$, as the Statement does; Pomerance's
restatement differs from the Statement's $f$ in two ways. First, its integers
exceed $1$, while the Statement's sets $A\subseteq\{1,\ldots,n\}$ may contain
$1$. Admitting more sets can only raise $f$, since $f$ must serve every
admitted set, so the lower bound carries over: the set behind it, Erdős's or
the one the result page uses, contains no $1$ and is one of the Statement's
sets. For $k<n$ the two
functions are in fact equal, since putting an integer $b\ge2$ outside $A$ in
place of $1$ never lets a set of primes compose more members. Second, the
paper asks for $r+1$ of the $a$'s "composed of at most $r$ different primes",
the Statement for primes $p_1,\ldots,p_r$ with more than $r$ members divisible
only by primes among them. "Composed of" and "divisible only by" are the
same condition, $r+1$ members are more than $r$, and in both the primes may
depend on the set. In that set no set of $r\le t$ primes, distinct or not,
composes more than $r$ members, so the lower bound holds whether the
Statement's $r$ primes are read as distinct or not. The Statement's $n$ is an
integer at least $2$, and so is $x=p_n^2-1$, with $\pi(x)<\pi(x)+1\le x$.
Since $p_{n-1}^2<x<p_n^2$, $\pi(\sqrt x)=n-1$. The inequality (1.1) is
strict, so each $p_{n-i}p_{n+i}$ with $0<i<n$ is at most $p_n^2-1=x$, and
these are all the products $p_ip_j$ with $i+j=2n$ and $i\ne j$; so
Pomerance's $t$ is at least $2n-2$. [Er70b] outlines a proof of (17) for the
primes up to $(2-\epsilon)\sqrt x$ and all large $x$, from a set whose
members include $3p_{t+1}$, which Pomerance's condition on $t$ does not
bound. The result page records how Pomerance's $t$ maps to it, with three
steps that neither paper prints and this corpus supplies: a cycle through
$p_1,\ldots,p_t$ within Pomerance's condition, the prime $p_{t+1}$ in place
of $3p_{t+1}$, and the proof of the step that [Er70b] calls clear. With them
$f(\pi(x)+1,x)\ge t+1$ holds under Pomerance's condition as he states it,
for every $t\ge3$, and so at $x=p_n^2-1$ for every $n\ge3$ satisfying (1.1).

So for every $n\ge3$ satisfying (1.1), of which there are infinitely many,
the Statement's $f(\pi(x)+1,x)$ is at least $2\pi(\sqrt x)+1$ at
$x=p_n^2-1$, and $2\pi(\sqrt x)-f(\pi(x)+1,x)\le-1$ on an unbounded set of
integers $x$. The expression does not tend to infinity, and the answer to the
first question is no; this needs only the lower bound. The upper bound (14)
of [Er70b] (p. 139), the paper's (5.6), also holds for the Statement's $f$,
so the expression equals $-1$ at these $x$. Write $s=\pi(\sqrt x)$ and $v$
for the number of primes above $\sqrt x$ that divide two or more members of
$A$; each member has at most one prime factor above $\sqrt x$. When $v>s$,
the proof of (14) gives $2s+1$ primes composing at least $2s+2$ members.
Otherwise it gives the $s$ primes up to $\sqrt x$ and those $v$ primes,
$s+v\le2s$ in all, composing more than $s+v$ members. Adding the other
primes up to $x$ one at a time, first those that divide a member, keeps more
members composed than primes used: each of the first kind divides exactly
one member, whose other prime factors are below $\sqrt x$, so it composes
exactly one more; each of the second kind lowers the surplus by one, and
when all are added the surplus is $\pi(x)+1-\pi(x)=1$. At these $x$,
$2s+1=2n-1\le\pi(x)$, so every $A$ has a set of exactly $2s+1$ primes that
composes more than $2s+1$ of its members.

**Depends on.**
[[../library/primes/pomerance_1979_prime_number_graph/theorem_p407|Pomerance 1979, the result on p. 407]],
the statement this page records; its inputs are the paper's Corollary to
Theorem 2.2 and display (17) of [Er70b].

**Acceptance.** Refereed: Mathematics of Computation 33 (1979), no. 145,
399--408, received April 28, 1978, revised June 12, 1978, as the first page
prints (`refereed`). The result is proved by its author in that paper; the
reading against the Statement above is this corpus's. `reviewed` is not
listed: Bloom's catalog labeled the problem OPEN (the erdosproblems.com page,
accessed 2026-09-04), and its remarks credit no answer to the first question.
`formalized` is not listed: no Lean statement or proof of the result is
recorded. Read depth: for this page, this corpus read pp. 399, 400, 407 and
408 of the paper and pp. 138--141 of [Er70b] on the page images of the
prints. Coverage: three readers of this project checked the result on 26
November 2026, the page's writer and two readers who each derived the
argument from the prints before reading this page. Each read pp. 399, 400
and 407 of the paper and pp. 138--141 of [Er70b] on page images, read the
argument clause by clause against the Statement, and checked the deduction
on p. 407, the covering step and the step above that carries (14) to the
Statement's $f$; the two later readers also checked the cycle and the set
with $p_{t+1}$ that the result page uses, by computations of their own. All
three found every clause to hold. The proof of the Corollary to Theorem 2.2
was read but not checked. The check was not graded and is not a filed
review; the acceptance rests on the refereed publication.

**Date.** The paper appeared in the January 1979 issue, as its first page
prints; the page name uses the first day of that month for want of a day.
