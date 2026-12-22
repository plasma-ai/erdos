---
name: problems/unit_fractions/E0327
title: Problem 327
desc: |
  Sets avoiding $a+b\mid ab$ for distinct members can beat the
  number of odds by a positive proportion of $N$. Sets avoiding
  $a+b\mid2ab$ can also have size at least $cN$ for a fixed $c>0$.
tags:
- Number theory
- Unit fractions
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 327

[[problems/unit_fractions/_index|..]]

[[problems/unit_fractions/E0327/claims/_index|claims/]]: The 2 claim pages of Problem 327, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Suppose $A\subseteq \{1,\ldots,N\}$ is such that if $a,b\in A$
and $a\neq b$ then $a+b\nmid ab$. Can $A$ be 'substantially more' than the odd
numbers?

What if $a,b\in A$ with $a\neq b$ implies $a+b\nmid 2ab$? Must $\lvert
A\rvert=o(N)$?

**Formulation.** The erdosproblems.com wording (the page shows no last-edited
date), with erdosproblems.com's quotation marks. The page holds two questions,
tracked separately here. Writing $f_k(N)$ for the largest $|A|$ with
$A\subseteq\{1,\ldots,N\}$ and $a+b\nmid kab$ for all distinct $a,b\in A$,
the first question asks whether $f_1(N)$ can exceed the odd numbers' $\lceil
N/2\rceil$ by a positive proportion of $N$, and the second whether
$f_2(N)=o(N)$. The link to unit fractions: $a+b\mid ab$ exactly when
$\frac1a+\frac1b$ is a unit fraction (erdosproblems.com commentary), and
$a+b\mid2ab$ exactly when the average $\frac12(\frac1a+\frac1b)$ is a unit
fraction ([Sa26], p. 1). The first condition is stronger than the freedom from
two-term relations of [[problems/unit_fractions/E0302/_index|Problem 302]],
since here the third denominator $ab/(a+b)$ need not lie in $A$. $f_1(N)$ is
OEIS A384927 ($1,2,3,4,5,5,6,\ldots$, to $N=5000$).

**Status.** Yes to the first question and no to the second.
[[problems/unit_fractions/E0327/claims/2026_07_29_della_pietra|Donald Della Pietra]]
proves that some fixed $\varepsilon,c>0$ give
$f_1(N)\ge(1/2+\varepsilon)N$ and $f_2(N)\ge cN$ for every
sufficiently large integer $N$. The second conclusion also appears
in the earlier preprint of
[[problems/unit_fractions/E0327/claims/2026_07_16_sawin|Will Sawin]].

**Source.** [erdosproblems.com/327](https://www.erdosproblems.com/327),
accessed 2026-09-17. The problem page (source key [ErGr80], no last-edited
date shown) marks the question as beyond finite computation. See its
eleven-comment discussion thread (22 August 2025 to 2 July 2026) and its
proof-claim tab with one partial and one full claim (18 and 29 July 2026).
erdosproblems.com thanks Wouter van Doorn. Cite as: T. F. Bloom, Erdős Problem
#327, https://www.erdosproblems.com/327, accessed 2026-09-17.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results
  in combinatorial number theory. Monographies de L'Enseignement
  Mathématique 28, Université de Genève (1980), p. 37 (erdosproblems.com gives
  no page; Sawin and Della Pietra cite p. 37). Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [Sa26] Sawin, W., Sets of unit fractions without two members whose
  average is a unit fraction. arXiv:2607.15419v1 (16 July 2026, the only
  version, 9 pages); preprint, no journal record. Theorem 1,
  p. 1; the AI-use declaration, p. 2. Library home:
  [[../library/unit_fractions/sawin_2026_sets_unit_fractions_without_two_members_average_unit_fraction/_index|sawin_2026_sets_unit_fractions_without_two_members_average_unit_fraction]].
- [vD25] van Doorn, W., Two-colouring and density lead to many solutions
  of $1/x+1/y=1/z$. Undated GitHub note (2025); Theorem 2, p. 3. Library
  home:
  [[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/_index|doorn_2025_two_coloring_density_solutions_unit_fraction_equation]].
- [Li26] Liu, Yu Leon, Upper bounds for Erdős Problem #327 and its
  $k$-variant. Public four-page manuscript (PDF dated 19 May 2026) linked
  from the erdosproblems.com thread (comment of 13 May 2026; the certificate
  script `erdos327_cert.py` was committed 20 May 2026 per the GitHub API);
  unrefereed; not filed in the library. Theorem 6,
  p. 2; Table 1 and the AI-use acknowledgment, p. 4.
- [DP26a] Della Pietra, D., A positive-density improvement over the odd
  numbers in Erdős Problem 327. The
  [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/_index|library card]]
  identifies the 14-page release of 29 July 2026 and the 15-page
  revision of 30 July used here. See
  [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1|Theorem 1.1]]
  (p. 1),
  [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|Theorem 1.2]]
  (p. 2) and
  [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3|Corollary 4.3]]
  (p. 8).
- [DP26b] Della Pietra, D., Admissibility variants of Erdős Problem
  327: the multipliers $k\ge2$. Companion manuscript of 30 July
  2026, 16 pages, linked on
  [[problems/unit_fractions/E0327/claims/2026_07_29_della_pietra|Della Pietra's claim page]].
- [Ko26] Korsky, S., Large sets of integers with no harmonic triples.
  arXiv:2607.05823v1 (7 July 2026); [Sa26] says its construction answers
  Korsky's Question 1.2. Not held.
- [OEIS] Xie, Y., Sequence A384927, The On-Line Encyclopedia of Integer
  Sequences (2025; entry last modified 21 January 2026, server time):
  $f_1(n)$ for $n\le5000$ (b-file by S. Kesarwani), with a comment
  conjecturing that $a(n)/n\to1/2$; accessed 2026-09-17.

**Formalization.** On 7 October 2026 Formal Conjectures had no
`ErdosProblems/327.lean`. Section 8 of [DP26a] reports the author's
own Lean development for the first release. The
[[problems/unit_fractions/E0327/claims/2026_07_29_della_pietra|claim page]]
records its scope. The proof considered here is the written revision.

## Current assessment

**How the two bounds fit together.** The odd numbers work for the
first question because their pairwise sums are even and their
products odd. Another way to make a set for the first question is
to double every member of a set for the second. Indeed
$2b+2d\mid4bd$ is equivalent to $b+d\mid2bd$, as Adenwalla
observed in the discussion on 22 August 2025. The difficulty in
combining the two sets is to keep enough odds when some conflict
with the new even members.

Della Pietra's
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3|Corollary 4.3]]
gives a set $B\subseteq[N/2,N]$ with at least $cN$ members and no
pair of distinct members $b,d$ with $b+d\mid2bd$. This alone
refutes $f_2(N)=o(N)$. The construction starts with integers
having no small prime factor and bounds how many prime factors
they have up to each cutoff. Write $\Omega$ for the number of
prime factors counted with multiplicity. Delete $b$ if it conflicts
with any other $d\le N$ having $\Omega(d)\le\Omega(b)$. Every
forbidden pair loses at least one endpoint.

For [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|Theorem 1.2]]
one needs the location and prime-factor bounds of these survivors.
An odd $a\le2N$ conflicts with $2b$ precisely when $a+2b\mid ab$.
Separate prime-factor bounds on $a$ and $b$ allow a sieve estimate
on the number of such pairs. With $L$ a sufficiently large fixed
lower cutoff on the prime factors of $B$ and
$\rho=\prod_{p<L}(1-1/p)$ over primes, at least $N\rho/8$ even
members are gained. At most $N\rho/32$ odds fail their prime-factor
bound and at most another $N\rho/32$ are removed for mixed conflicts.
This leaves at least $(1+\rho/16)N$ members up to $2N$. Applying
this construction at $\lfloor X/2\rfloor$ gives
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1|Theorem 1.1]]
for every sufficiently large $X$. The gain over $\lceil X/2\rceil$
is a positive proportion of $X$ even when $X$ is odd.

**Origin.** Printed p. 37 of the 1980 monograph, right after the questions of
Problems 301 and 302: "Of course, $\frac1t=\frac1x+\frac1y$ holds if and only if
$x+y\mid xy$. Suppose $X\subseteq\{1,2,\ldots,n\}$ so that $x,y\in X$ implies
$x+y\nmid xy$. Can $X$ be substantially more than the odd numbers? What if
$x,y\in X$, $x\ne y$, implies $x+y\nmid2xy$? Must we have $|X|=o(n)$ in this
case?" The erdosproblems.com statement is the passage with $a\ne b$ made
explicit in the first condition, which the passage states only for the second.
Read as the passage words it, with $x=y$ allowed, the first condition would
exclude every even $x$, since $2x\mid x^2$, so the first question would be
trivially no; erdosproblems.com, Sawin and Della Pietra read both conditions for
distinct pairs.

**Sawin's earlier construction.** In
[[../library/unit_fractions/sawin_2026_sets_unit_fractions_without_two_members_average_unit_fraction/theorem_1|Theorem 1]]
of [Sa26], Sawin claims that the deletion rule above, applied to
the whole interval $[1,N]$, leaves more than $cN$ integers for
some $c>0$ and all large $N$. The preprint uses a method it credits
to Stef's 1992 thesis and a mean-value bound of de la Bretèche and
Tenenbaum. It gives no improvement on the odd numbers for the first
question. Della Pietra uses Sawin's ordering and proves the needed
bounds independently. Sawin's own proof remains unverified.

**Upper bounds.** A set with $a+b\nmid ab$ for distinct members
cannot contain a triple of distinct members $x,y,z$ with
$1/x+1/y=1/z$. Thus van Doorn's
[[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/theorem_2|Theorem 2]]
gives $f_1(N)<9N/10+(\log N)^3+1$. The sharper bound
$f_1(N)\le(25/28+o(1))N$, credited to van Doorn by erdosproblems.com,
follows from the count on
[[problems/unit_fractions/E0301/_index|Problem 301]].
For each $a$, the set $\{2a,3a,4a,6a,12a\}$ contains the
forbidden pairs $\{3a,6a\}$, $\{6a,12a\}$ and $\{4a,12a\}$.
At most three members can be chosen from the whole set and at
most three when $12a$ is omitted. These are the counts needed
there to force at least $(3/28-o(1))N$ omissions.

Yu Leon Liu [Li26, Theorem 6] claims
$\limsup f_1(N)/N\le0.7769$ and $\limsup f_2(N)/N\le0.7630$.
His argument reduces the estimates to a finite computation on
integers up to 2000 with prime factors in $\{2,3,5,7,11,13\}$
(Table 1, p. 4). He credits AI assistance with computation and
drafting. These upper bounds have not been independently checked.

**Finite data.** Cambie reported a largest set of size 350 at
$N=500$ for the second question on 5 September 2025. Tao and Bloom
suggested sending the data for the first question to the OEIS.
On 25 November 2025 Sharvil Kesarwani reported computations by
satisfiability and integer programming. The least ratios
were $3521/4991$ for $f_1(N)/N$ to $N=5000$ [OEIS] and $679/980$
for $f_2(N)/N$ to $N=1000$. On 2 July 2026 Sawin reported an
AI-assisted greedy computation for the second question giving a
set of density $0.6508$ at $N=5000$. The first bound in [DP26a]
rules out the conjectured limit $1/2$ in the OEIS comment.

**Further questions.** The two lower bounds leave the optimal
densities undetermined. They give sets for each large finite
interval, without asserting a single infinite set of positive
density. The companion [DP26b] claims
$f_k(N)\ge(1/2+\varepsilon_k)N$ for odd $k$ and $f_k(N)\ge c_kN$
for every fixed positive $k$. It leaves a gain over $1/2$ for
$k=2$ unresolved. Those general claims have not been verified.
The two-term relation inside a set is the subject of
[[problems/unit_fractions/E0302/_index|Problem 302]], the all-length
relation that of [[problems/unit_fractions/E0301/_index|Problem 301]].
Korsky [Ko26] asks about sets of unit fractions without three-term
arithmetic progressions.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]
- [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/_index|della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327]]
- [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3|della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327 / corollary_4_3]]
- [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/_index|della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327 / evidence/verify/whole_claim/_index]]
- [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1|della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327 / theorem_1_1]]
- [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327 / theorem_1_2]]
- [[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/_index|doorn_2025_two_coloring_density_solutions_unit_fraction_equation]]
- [[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/theorem_2|doorn_2025_two_coloring_density_solutions_unit_fraction_equation / theorem_2]]
- [[../library/unit_fractions/sawin_2026_sets_unit_fractions_without_two_members_average_unit_fraction/_index|sawin_2026_sets_unit_fractions_without_two_members_average_unit_fraction]]
- [[../library/unit_fractions/sawin_2026_sets_unit_fractions_without_two_members_average_unit_fraction/theorem_1|sawin_2026_sets_unit_fractions_without_two_members_average_unit_fraction / theorem_1]]

<!-- END problem library links -->
