---
name: problems/integer_sequences/E0796
title: Problem 796
desc: |
  Gajjala proves $g_3(n)=n\log\log n/\log n+(c+o(1))n/\log n$ for
  some real $c$. Here $g_3(n)$ is the maximum size of a subset of
  $\{1,\ldots,n\}$ in which every product has at most two representations
  by strictly increasing pairs.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:58:01Z
---

# Problem 796

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0796/claims/_index|claims/]]: The 2 claim pages of Problem 796, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $k\geq 2$ and let $g_k(n)$ be the largest possible size of
$A\subseteq \{1,\ldots,n\}$ such that every $m$ has $<k$ solutions to $m=a_1a_2$
with $a_1<a_2\in A$.

Is it true that

$$
g_3(n)=\frac{\log\log n}{\log n}n+(c+o(1))\frac{n}{\log n}
$$

for some constant $c$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-18 (page last
edited 16 January 2026). A representation is an unordered pair $a_1<a_2$ of
distinct members with $a_1a_2=m$; squares $a^2$ are not representations.
This excludes the pair $(a,a)$. Distinct factors of a square still count.
In Erdős's 1964 paper the threshold $u_l(n)$ is the least $t$ such that every
$t$-set in $[1,n]$ has some $m$ with at least $l$ solutions of $m=b_ib_j$, so
$g_k(n)=u_k(n)-1$ whenever the two ways of counting representations agree; the
1964 page does not say whether $i=j$ is allowed. The erdosproblems.com
commentary records Erdős's asymptotic
$g_k(n)\sim(\log\log n)^{r-1}n/((r-1)!\log n)$ for $2^{r-1}<k\le2^r$, the count
of integers up to $n$ with $r$ distinct prime factors; the question is the
second-order term for $k=3$, where the leading term is $n\log\log n/\log n$.
erdosproblems.com says the question is only implicit in Erdős's 1969 remark that
his second-order bounds for $u_3(n)$ might be sharpened, and that Erdős printed
those bounds, and so the question, with the denominator $(\log n)^2$ in the
second term; erdosproblems.com prints $\log n$, reading the printed $(\log n)^2$
as a typo repeated through the display. Both printed forms are recorded below.

**Status.** Yes.
[[problems/integer_sequences/E0796/claims/2026_07_15_gajjala|Rishikesh Gajjala]]
proved that the error after subtracting $n\log\log n/\log n$,
divided by $n/\log n$, converges to a real constant. This establishes
existence. The formula and bounds Gajjala claims for the constant
go beyond the question.

**Source.** [erdosproblems.com/796](https://www.erdosproblems.com/796),
accessed 2026-09-18T05:33Z: the problem page (labeled OPEN, with the
erdosproblems.com note that no finite computation can resolve it; last edited 16
January 2026; source key [Er69, p. 80]; commentary citing [Er64d], [Er69b],
[Er69] and Problem 425), its four-comment discussion thread (27 October 2025 to
9 January 2026) and its proof-claim tab with two full claims (15 July 2026).
Cite as: T. F. Bloom, Erdős Problem #796, https://www.erdosproblems.com/796,
accessed 2026-09-18.

**References.**

- [Er64d] Erdős, P., On the multiplicative representation of integers.
  Israel J. Math. 2 (1964), no. 4, 251--261 (received 17 December 1964);
  Theorem 3, printed p. 252, and the closing remark, p. 261. Library home:
  [[../library/integer_sequences/erdos_1964_multiplicative_representation_integers/_index|erdos_1964_multiplicative_representation_integers]];
  result pages
  [[../library/integer_sequences/erdos_1964_multiplicative_representation_integers/theorem_3|Theorem 3]]
  and
  [[../library/integer_sequences/erdos_1964_multiplicative_representation_integers/theorem_1|Theorem 1]].
- [Er69] Erdős, Paul, Some applications of graph theory to number theory.
  The Many Facets of Graph Theory (Kalamazoo 1968), Springer (1969), 77--82;
  equation (9) and display (10), printed p. 80. Library home:
  [[../library/integer_sequences/erdos_1969_applications_graph_theory_number_theory/_index|erdos_1969_applications_graph_theory_number_theory]];
  result pages
  [[../library/integer_sequences/erdos_1969_applications_graph_theory_number_theory/equation_9|equation (9)]]
  and
  [[../library/integer_sequences/erdos_1969_applications_graph_theory_number_theory/inequality_10|inequality (10)]].
- [Er69b] Erdős, P., Problems and results in chromatic graph theory. Proof
  Techniques in Graph Theory (Proc. Second Ann Arbor Graph Theory Conf.,
  1968), Academic Press (1969), 27--35. Library home:
  [[../library/graph_coloring/erdos_1969_problems_results_chromatic_graph_theory/_index|erdos_1969_problems_results_chromatic_graph_theory]]
  (the card's row for this problem records that the passage erdosproblems.com
  cites was not located in the paper's nine pages; below).
- [Ta26] Tang, Q., On Erdős Problem 796. Note (PDF and TeX source) in the
  [repository QuanyuTang/erdos-problem-796-note](https://github.com/QuanyuTang/erdos-problem-796-note/tree/a8a68df5cb745541c9b995e3aa4a8dcbacf056fb),
  linked at its commit of 9 January 2026 and linked from the thread;
  Proposition 2.1 (its section 2). Not a refereed source.
- [Ga26] Gajjala, R., On Erdős's multiplicative representation problem.
  Manuscript and Lean development in the
  [repository rishigajjala/erdos-796-lean](https://github.com/rishigajjala/erdos-796-lean/tree/37f72e245ffec2bc31326d2388547f05ab02f13c),
  linked at its commit of 15 July 2026 and linked from the proof-claim tab;
  see the
  [[../library/integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/_index|source card]]
  and
  [[../library/integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/erdos_problem_796|existence theorem]].

**Formalization.** Gajjala's Lean 4.30.0 theorem
`Erdos796.erdosProblem796` gives the existential statement.
The
[`ErdosProblems/796.lean` file](https://github.com/google-deepmind/formal-conjectures/blob/d5ba143cc2fafd48cc6d5b6320a3aab287c38df7/FormalConjectures/ErdosProblems/796.lean)
in formal-conjectures, read 18 September 2026, uses the same strict
pair convention. Its `research solved` category differed from the
OPEN label in Bloom's catalog. Its `formal_proof` attribute points
to a different development, described on
[[problems/integer_sequences/E0796/claims/2026_07_15_snyder|Snyder's page]].

## Current assessment

**The second-order term.** Erdős's leading asymptotic allows an error
larger than $n/\log n$. Gajjala [Ga26] proves the stronger conclusion

$$
\lim_{n\to\infty}
\frac{g_3(n)-n\log\log n/\log n}{n/\log n}=c
$$

for some real $c$. Since the denominator is positive for $n>1$, this
is equivalent to the expansion in the question. Gajjala combines a
count of primes and semiprimes with a structural reduction that
expresses the remaining contribution through an optimization over
families of cofactors. Convergence of this contribution at the same
scale yields the limit. The printed 1969 bounds would force $c=0$
under the same convention. Existence alone does not decide those bounds.

**The historical question.** The erdosproblems.com commentary records
the following account.
Erdős [Er64d] proved that if $2^{r-1}<k\le2^r$ then
$g_k(n)\sim(\log\log n)^{r-1}n/((r-1)!\log n)$, the asymptotic count of
the integers up to $n$ with $r$ distinct prime factors; Erdős discussed
the second-order terms in [Er69b], where erdosproblems.com finds this question
implicit, in contrast with Problem 425, which he asked explicitly more
than once; in [Er69] the question appears with the denominator
$(\log n)^2$ in the second term, and for $k=3$ Erdős states, as something
he could prove, the two-sided bounds
$n\log\log n/\log n+c_1n/(\log n)^2\le g_3(n)\le n\log\log n/\log n+c_2n/(\log n)^2$;
erdosproblems.com finds this strange, since the upper- and lower-bound
techniques of [Er64d] prove the same bounds with $\log n$ in place of
$(\log n)^2$, and its best guess is that the squared denominator is a typo
repeated through the reported bounds and the question, so that $\log n$ was
meant throughout; erdosproblems.com credits the correction to Tang, who
independently noted the improved lower bound (with a better constant $c_1$) in
the comments, and refers the case $k=2$ to Problem 425. The thread, oldest
first: a comment of 27 October 2025 (the account TerenceTao) that on p. 80
of [Er69] the second part of the question concerns only $k=3$ and that the
formulation is implicit, Erdős remarking only that it is unclear whether
the bound he could prove can be sharpened; the maintainer's reply of the
same day that $g_k$ in the second part was a typo for $g_3$ and that
Erdős never posed this explicitly as a problem; a comment of 9 January
2026 (the account Quanyu Tang) linking a note claiming
$g_3(n)\ge n\log\log n/\log n+(M+1+o(1))n/\log n$ with $M$ the
Meissel--Mertens constant, which would exclude every asymptotic with
$(\log n)^2$ in the second term, posing the revised question whether
$g_3(n)\le n\log\log n/\log n+cn/\log n$, and reporting that [Er64d] yields
an upper bound with second term $O(n/(\log n)^{1+\delta})$; and the
maintainer's reply of the same day that the construction is essentially
Erdős's own from [Er64d] (products of two primes $p<q$ with
$n/\log n<pq<n$, $(\log n)^2<p<q^{1/4}$), whose count is classically
$n\log\log n/\log n+(M+o(1))n/\log n$, so that Erdős's own construction
had already refuted the $(\log n)^2$ form, and, after an edit, that
Erdős's upper-bound proof in fact gives a second term $O(n/\log n)$, so
that the smaller term claimed on the paper's last page is wrong and
describes only the error after primes and near-primes are pruned from
$A$. The proof-claim tab holds two full claims of 15 July 2026 (below).

**The sources.** [Er64d], Theorem 3 (p. 252),
for $2^{k-1}<l\le2^k$:
$u_l(n)=(1+o(1))\,n(\log\log n)^{k-1}/((k-1)!\log n)$, where $u_l(n)$ is
the least size forcing some $m$ with $g(m)\ge l$; with $l=3$
(erdosproblems.com's $k$) and Erdős's $k=2$ (erdosproblems.com's $r$):
$u_3(n)=(1+o(1))n\log\log n/\log n$, erdosproblems.com's leading term. The
closing remark (p. 261) says that for $2^{k-1}<l\le2^k$ "Theorem 3 could be
sharpened to" a second term $O(n/(\log n)^{1+c})$ "where $c>0$ is a
suitable positive constant. But at present I can not prove for $l>2$ a
result as sharp as (4) and (5)." [Er69], p. 80: equation (9), the same
asymptotic for $u_p(n)$, $2^{r-1}<p\le2^r$, equal to $(1+o(1))\Pi_r(n)$,
and display (10), the two-sided bound
$n\log\log n/\log n+c_9\,n/(\log n)^2<u_3(n)<n\log\log n/\log n+c_{10}\,n/(\log n)^2$,
introduced by "For $p>2$ I cannot at present get a result which is as sharp
as (4). I just want to state without proof a special result in this
direction" and followed by "It is not clear whether (10) can be sharpened."
The result pages transcribe the displays as printed. The denominators
$(\log n)^2$ are as printed, as erdosproblems.com says. [Er69b] does not carry
the discussion of second-order terms that erdosproblems.com places there: its
nine pages (printed pp. 27--35) say nothing on sequences of integers, products
or representations, and its number-theoretic content is Turán's hypergraph
problem, the $n^{3/2}$ extremal problems and clique sizes, with nothing on
$g_k(n)$ or $u_l(n)$. The second-order discussion erdosproblems.com describes is
display (10) of [Er69]; the card's row for this problem records the [Er69b]
key as unlocated.

**What is known, and the printed tension.** The asymptotic
$g_3(n)=(1+o(1))n\log\log n/\log n$ rests on
[[../library/integer_sequences/erdos_1964_multiplicative_representation_integers/theorem_3|Theorem 3]]
of [Er64d] (claims checked; the proof on pp. 255--261 unverified).
Erdős's
[[../library/integer_sequences/erdos_1969_applications_graph_theory_number_theory/inequality_10|display (10)]]
is "without proof", and his p. 261 remark is a claim of what "could be"
proved. The two printed claims are consistent with each other: display (10)
of 1969, a second term between $c_9n/(\log n)^2$ and $c_{10}n/(\log n)^2$, is
the sharper form of the 1964 remark and implies it with $c=1$. Both are
refuted, if Tang's Proposition 2.1 is
right, by $g_3(n)\ge n\log\log n/\log n+(M+1+o(1))n/\log n$, since the
products of two primes alone already contribute a second term of order
$n/\log n$; the erdosproblems.com page adopts this reading and prints $\log n$
in the question. If Tang's bound holds, taking the limit gives
$c\ge M+1$. The maintainer reads Erdős's upper bound as giving an
error of order $O(n/\log n)$. Even two-sided bounds on this scale
with distinct constants would not imply convergence.

**The value of the constant.** Gajjala's README gives $c=1+M+\Gamma$
with $\Gamma$ defined by an optimization over compatible cofactors.
It claims $4/15\le\Gamma<13$, $M<933/1000$ and $1+M+\Gamma<15$.
Gajjala's forum submission places $c$ between $1$ and $15$.
[[problems/integer_sequences/E0796/claims/2026_07_15_snyder|Colin Snyder]]
also claims existence and writes $c$ as the Mertens constant plus
the limit of a variational sequence. Neither expression follows from
the existence statement alone. No comparison of the two expressions
is recorded. The two submissions date to 15 July 2026.

**Search scope.** The routes below, as they stood on 2026-09-18, showed no
refereed publication or independent review of either claim, no published
second-order asymptotic and not the passage erdosproblems.com attributes to
[Er69b].

- erdosproblems.com: problem page, discussion thread and proof-claim tab as
  accessed 2026-09-18; formal-conjectures `796.lean` at the commit linked above;
  the community database, read 2026-09-18.
- Tang's note (TeX source), Gajjala's README, `Statement.lean` and
  `AUDIT.md`, and the 44 files of the `williamjblair/lean-proofs`
  development linked on Snyder's page.
- arXiv: the API query `abs:"multiplicative representation" OR abs:"multiplicative representations"`
  sorted by date (25 records, none on this problem; the phrase is common
  in other fields, so this zero is weak).
- The primary sources: [Er64d] pp. 251--252 and 261; [Er69] p. 80; [Er69b]
  pp. 33--35 in full and pp. 27--35 for the topic.

Not searched: MathSciNet, zbMATH, Google Scholar, X. Unverified: the
manuscripts of the two proof claims; the proof of [Er64d]'s Theorem 3.

**Historical conventions.** Neither [Er64d] nor [Er69] settles
whether Erdős counted $i=j$. The formulation above fixes this by
requiring $a_1<a_2$. The source of the reference to [Er69b] remains
unclear.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/erdos_1969_problems_results_chromatic_graph_theory/_index|erdos_1969_problems_results_chromatic_graph_theory]]
- [[../library/integer_sequences/erdos_1964_multiplicative_representation_integers/_index|erdos_1964_multiplicative_representation_integers]]
- [[../library/integer_sequences/erdos_1964_multiplicative_representation_integers/theorem_1|erdos_1964_multiplicative_representation_integers / theorem_1]]
- [[../library/integer_sequences/erdos_1964_multiplicative_representation_integers/theorem_3|erdos_1964_multiplicative_representation_integers / theorem_3]]
- [[../library/integer_sequences/erdos_1969_applications_graph_theory_number_theory/_index|erdos_1969_applications_graph_theory_number_theory]]
- [[../library/integer_sequences/erdos_1969_applications_graph_theory_number_theory/equation_9|erdos_1969_applications_graph_theory_number_theory / equation_9]]
- [[../library/integer_sequences/erdos_1969_applications_graph_theory_number_theory/inequality_10|erdos_1969_applications_graph_theory_number_theory / inequality_10]]
- [[../library/integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/_index|gajjala_2026_erdos_multiplicative_representation_problem]]
- [[../library/integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/erdos_problem_796|gajjala_2026_erdos_multiplicative_representation_problem / erdos_problem_796]]

<!-- END problem library links -->
