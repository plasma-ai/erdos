---
name: problems/integer_sequences/E1205
title: Problem 1205
desc: |
  Asks for estimates of $F(x)$, the largest $F$ such that some choice of one
  class $a_n\pmod n$ for each $n\le x$ makes every $m\le x$ satisfy at least $F$
  of the congruences. Bloom's argument with Plasma AI's rounding correction
  and details of the lower bound gives $F(x)\sim\log x$.
tags:
- Number theory
status: solved
claim: answered
erdosproblems_label: solved
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:40:59Z
---

# Problem 1205

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E1205/claims/_index|claims/]]: The 1 claim page of Problem 1205, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $F(x)$ be maximal such that there exists, for all $n\leq x$,
a congruence class $a_n\pmod{n}$ such that every $m\leq x$ satisfies at least
$F(x)$ of these congruences.

Estimate $F(x)$.

**Formulation.** The erdosproblems.com wording (page last edited 8 April 2026).
Both $m$ and $n$ range over the positive integers through $x$. One residue
class is chosen for each $n$, and $F(x)$ is the largest multiplicity that
some choice guarantees for every $m$. The class modulo $1$ is satisfied
by every $m$, so $F(x)\ge1$. Erdős's 1980 survey (printed p. 108) defines
the function right after the prime-modulus
version that is Problem 689: "Denote by $F(x)$ the largest integer for which there
is a system of congruences $a_n\pmod n$ (8) (where $n$ runs through the
integers not exceeding $x$) so that every integer $t\le x$ satisfies at
least $F(x)$ of the congruences (8). Now it is a simple exercise to prove
that $F(x)\to\infty$ as $x\to\infty$. The only problem is to determine or
estimate how fast $F(x)$ tends to infinity." The erdosproblems.com statement is
this question with $m$ for $t$.

**Status.** The first-order estimate is $F(x)\sim\log x$.
[[problems/integer_sequences/E1205/claims/2026_04_08_bloom|Bloom's argument]],
with Plasma AI's rounding correction to the upper bound and completion of
the lower bound, gives

$$
\log x-O\bigl(\sqrt{\log x\log\log x}\bigr)\le F(x)\le\log x+O(1).
$$

**Source.** [erdosproblems.com/1205](https://www.erdosproblems.com/1205),
accessed 2026-09-18 at 10:27 UTC: the problem page (SOLVED, with
the erdosproblems.com gloss that the resolution is by some means other than a
proof or disproof; last edited 8 April 2026; source key [Er80, p. 108]; an OEIS
indicator reading possible), its empty
discussion thread and its empty proof-claim tab. Cite as: T. F. Bloom,
Erdős Problem #1205, https://www.erdosproblems.com/1205, accessed
2026-09-18.

**References.**

- [Er80] Erdős, P., A survey of problems in combinatorial number theory.
  Ann. Discrete Math. 6 (1980), 89--115; item 6 of Section 6, printed
  p. 108. Library home:
  [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]].

**Formalization.** None found on 2026-09-18: there was no
`ErdosProblems/1205.lean` in google-deepmind/formal-conjectures, and the problem
page showed no formalized statement. The community database
(teorth/erdosproblems, read 2026-09-18) records the problem solved (record last
updated 4 April 2026), the statement not formalized, `formal_status`
unformalized and no formal-proof URL.

## Current assessment

**The question.** The erdosproblems.com commentary (accessed 2026-09-18)
gives a first-order estimate for the largest guaranteed multiplicity,
$F(x)\sim\log x$. Bloom credits the comments on the prime-modulus
analogue, Problem 689, for the idea. Its claims remain pending. The
[[problems/integer_sequences/E1205/claims/2026_04_08_bloom|claim page]]
distinguishes Bloom's argument from Plasma AI's rounding correction and
details of the lower bound.

**The origin.** Item 6 of Section 6, "Some
problems on sieve methods", of the survey, printed p. 108, quoted under
Formulation. It follows the prime-modulus function of Problem 689 ("Let
$f(x)$ be the largest integer for which there is a system of congruences
$a_p\pmod p$ ... so that every integer $n<x$ should satisfy at least $f(x)$
of the congruences ... I can not even prove that $f(x)\ge2$ for $x>x_0$"),
and Erdős asserts $F(x)\to\infty$ as an exercise without an argument or a
rate.

**Upper bound.** Write $N=\lfloor x\rfloor$ and $H_N=\sum_{n=1}^N1/n$.
The erdosproblems.com inequality $F(x)\le H_N$ fails at $x=3$. The classes
$0\bmod 1$, $1\bmod 2$ and $2\bmod 3$ cover each of $1,2,3$ twice, whereas
$H_3=11/6$. A class modulo $n$ covers at most $\lceil N/n\rceil$ of the
$N$ integers, so averaging gives

$$
F(x)\le\frac1N\sum_{n=1}^N\left\lceil\frac Nn\right\rceil
\le H_N+1=\log x+O(1).
$$

**Lower bound.** Choose independent uniform classes for $n\le x/2$.
Every fixed $m\le x$ has mean coverage $\log x+O(1)$ from these classes.
A Chernoff bound and linearity of expectation give a choice for which
only $O(x/(\log x)^2)$ integers have coverage below
$\log x-O(\sqrt{\log x\log\log x})$. Each remaining modulus $x/2<n\le x$
can cover any one prescribed exception. There are enough such moduli to
cover each exception $\gg(\log x)^2$ times, giving the same lower bound
throughout the range.

**Context, not consumed.** Sun's 1999 theorem on the covering multiplicity
of a finite system of residue classes
([[../library/covering_systems/sun_1999_covering_multiplicity/_index|card]])
concerns systems covering every integer at least $m$ times and relates $m$
to sums of the reciprocal moduli; the present question restricts the
covered integers to $m\le x$ and chooses the classes, so the theorem does
not apply to it as stated and is not cited as a result here.

**Search scope (2026-09-18 UTC).** None of the routes below found a
published proof of $F(x)\sim\log x$, a sharper estimate of the second-order
term, or a dispute of erdosproblems.com's argument.

- erdosproblems.com: problem page, discussion thread and proof-claim tab; the
  formal-conjectures directory listing and tree (no file); the community
  database.
- arXiv: the API query
  `abs:"congruence" AND abs:"covering" AND abs:"multiplicity"` (twenty
  records, none on this function); the API searches titles and abstracts
  only, so this zero is weak.
- The primary source: [Er80] p. 108.

Not searched: MathSciNet, zbMATH, Google Scholar, X.

**Remaining gap.** The bounds leave the second-order term open.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/covering_systems/sun_1999_covering_multiplicity/_index|sun_1999_covering_multiplicity]]
- [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]]

<!-- END problem library links -->
