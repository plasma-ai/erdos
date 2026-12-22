---
name: problems/unit_fractions/E0302
title: Problem 302
desc: |
  Asks for estimates of $f(N)$, the size of the largest
  $A\subseteq\{1,\ldots,N\}$ with no distinct $a,b,c\in A$ satisfying
  $1/a=1/b+1/c$, and whether $f(N)=(\frac{1}{2}+o(1))N$.
tags:
- Number theory
- Unit fractions
status: solved
claim: disproved
erdosproblems_label: open
parts: [one_half]
created: 2026-09-04T09:17:27Z
updated: 2026-10-08T02:16:54Z
---

# Problem 302

[[problems/unit_fractions/_index|..]]

[[problems/unit_fractions/E0302/claims/_index|claims/]]: The 5 claim pages of Problem 302, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(N)$ be the size of the largest $A\subseteq \{1,\ldots,N\}$
such that there are no solutions to

$$
\frac{1}{a}= \frac{1}{b}+\frac{1}{c}
$$

with distinct $a,b,c\in A$?

Estimate $f(N)$. In particular, is $f(N)=(\tfrac{1}{2}+o(1))N$?

**Formulation.** The erdosproblems.com wording on 2026-09-17 (the page shows no
last-edited date). The forbidden relation is the two-term one with $a,b,c$
distinct elements of $A$; since $\frac1a=\frac1b+\frac1c$ forces $a<b$ and
$a<c$, distinctness only excludes $b=c$, that is, the pairs $\{n,2n\}$. The
all-length relation is
[[problems/unit_fractions/E0301/_index|Problem 301]] ($f_{301}(N)\le f_{302}(N)$),
and the coloring version is [[problems/unit_fractions/E0303/_index|Problem 303]].
$f(N)$ is OEIS A390395 ($1,2,3,4,5,5,6,\ldots$, to $N=731$). The statement
asks for an estimate without specifying a target. Its one definite question
is whether $f(N)=(1/2+o(1))N$.

**Status.** No.
[[problems/unit_fractions/E0302/claims/2025_03_25_cambie|Stijn Cambie]]
proved $\liminf_{N\to\infty} f(N)/N\ge5/8$, so $f(N)/N$ cannot tend to $1/2$.
The broader estimation question remains open. In particular, the bounds
below do not determine whether $f(N)/N$ converges.

**Source.** [erdosproblems.com/302](https://www.erdosproblems.com/302),
accessed 2026-09-17: the problem page (OPEN, with the erdosproblems.com note
that no finite computation can resolve the problem; source keys [ErGr80] and
[BrRo91]; no last-edited date shown), its discussion thread (two comments, of 5
July and 25 September 2026, accessed 2026-10-07) and its proof-claim tab with
two partial claims (20 July and 13 September 2026). erdosproblems.com thanks
Stijn Cambie, Zachary Hunter, Mehtaab Sawhney and Wouter van Doorn. Cite as: T.
F. Bloom, Erdős Problem #302, https://www.erdosproblems.com/302, accessed
2026-09-17.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève (1980), p. 37 (erdosproblems.com gives no page).
  Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [BrRo91] Brown, Tom C. and Rödl, Vojtěch, Monochromatic solutions to
  equations with unit fractions. Bull. Austral. Math. Soc. 43 (1991),
  no. 3, 387--392, DOI 10.1017/S0004972700029221. Corollary 2.3 proves the
  coloring version (Problem 303) and gives no density bound here. Library
  home:
  [[../library/unit_fractions/brown_1991_monochromatic_solutions_equations_unit_fractions/_index|brown_1991_monochromatic_solutions_equations_unit_fractions]].
- [vD25] van Doorn, W., Two-colouring and density lead to many solutions
  of $1/x+1/y=1/z$. Undated four-page note in the author's GitHub
  repository `Woett/Mathematical-shorts` (PDF created 31 July 2025;
  committed 11 August 2025 per the GitHub API); the note the erdosproblems.com
  commentary links and the formal-conjectures file cites as [va25]; unrefereed.
  Theorem 2, p. 3. Library home:
  [[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/_index|doorn_2025_two_coloring_density_solutions_unit_fraction_equation]].
- [OEIS] Raza, H., Sequence A390395, The On-Line Encyclopedia of Integer
  Sequences (2025; entry last modified 30 November 2025, server time):
  $f(n)$ for $n\le731$ (b-file by C. W. Wu and S. Kesarwani); read
  2026-09-17.
- The erdosproblems.com commentary attributes the $5/8$ construction and the
  non-distinct $2/3$ remark to Stijn Cambie; neither has a written source
  beyond erdosproblems.com.

**Formalization.** The file
[`ErdosProblems/302.lean`](https://github.com/google-deepmind/formal-conjectures/blob/cbee53b0ccb3bacf2d9e9b2bf2eea493a373b22c/FormalConjectures/ErdosProblems/302.lean)
of formal-conjectures at the linked commit (main, fetched 2026-09-17)
defines the extremal function through `NoUnitFractionTriple` and
`IsMaxNoTripleCard` and declares `erdos_302.parts.i` (the limit of $f(N)/N$,
`answer(sorry)`, `category research open`), `erdos_302.parts.ii` (that
$f(N)/N$ does not tend to $1/2$, `category research solved`, with the
docstring "This is false: it is contradicted by Cambie's lower bound"), and
the variants `lower_half`, `lower_five_eighths` and `upper_nine_tenths` (the
last citing [va25]), all with proof `sorry`. The
[same file at the commit of 27 September 2026](https://github.com/google-deepmind/formal-conjectures/blob/3324bc500b87ea07802c8bbfe97ae716dfe93406/FormalConjectures/ErdosProblems/302.lean)
adds the variant `erdos_302.variants.upper_0_8461739827964010`, also with
proof `sorry`, with a `formal_proof` annotation pointing at Kitamura's
repository, which is linked on
[[problems/unit_fractions/E0302/claims/2026_09_25_kitamura|the claim page]].
The community database (fetched 2026-09-17) lists the statement as
formalized, as of its last update of 5 August 2026, and no formal proof.
No Lean proof was built or audited here.

## Current assessment

**The half-density question.** Cambie's set $A_0$ consists of the odd
integers up to $N/4$ and all integers in $[N/2,N]$. The two pieces contribute
$\lfloor(N+4)/8\rfloor$ and $\lfloor N/2\rfloor+1$ elements, respectively.
For a solution with $b<c$, the equation forces $b<2a<c$. Thus $a\ge N/2$
is impossible. If $a\le N/4$ is odd, then $(b-a)(c-a)=a^2$ is odd, so
$b$ and $c$ are even. Both would be at least $N/2$, contradicting
$b<2a\le N/2$. This proves the lower bound without assuming a limit.

**Origin.** Printed p. 37 of the 1980 monograph, after the $S_n^*$ question
of Problem 301 and Szemerédi's variant: "In fact, is it true that if
$S\subseteq\{1,2,\ldots,n\}$ with $|S|>cn$ then $S$ contains $t$, $x$ and
$y$ with $\frac1t=\frac1x+\frac1y$", followed by "Of course,
$\frac1t=\frac1x+\frac1y$ holds if and only if $x+y\mid xy$" and the
divisibility questions of Problem 327. The book asks for which $c$ this
holds; erdosproblems.com asks whether $\frac12$ is the threshold.

**Upper bounds.** Wouter van Doorn's
[[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/theorem_2|Theorem 2]]
(p. 3) states that every $S\subseteq\{1,\ldots,n\}$ with
$|S|\ge9n/10+\log(n)^3+1$ contains distinct $x,y,z$ with $1/x+1/y=1/z$,
giving $f(N)<9N/10+(\log N)^3+1$. The argument counts disjoint dilates
of the triples $\{2,3,6\}$ and $\{4,5,20\}$, each of which a solution-free
set must miss in one element. A sharper estimate comes from van Doorn's
$25/28$ argument in the erdosproblems.com commentary on
[[problems/unit_fractions/E0301/_index|Problem 301]], recorded on
[[problems/unit_fractions/E0301/claims/2025_09_16_van_doorn|its claim page]].
The argument transfers because $D=\{2,3,4,6,12\}$ contains the two-term
relations $\frac12=\frac13+\frac16$, $\frac13=\frac14+\frac1{12}$ and
$\frac14=\frac16+\frac1{12}$. Every four-element subset of $D$ contains one
of these three, and $\{2,3,4,6\}$ contains the first. Thus the same disjoint
dilates with multipliers of density $3/7$ give $f(N)\le(25/28+o(1))N$ here.
Khanukov's manuscript (Section 1) and Schuh's text both cite this bound.

**Repeated denominators.** The erdosproblems.com commentary also credits
Cambie with the observation that allowing $b=c$ makes every pair $\{n,2n\}$
a solution, since $1/n=1/(2n)+1/(2n)$. It gives $2/3$ as the largest
asymptotic density of a set avoiding such pairs. This is a different
question.

**Further estimates.** The following claims concern the open-ended estimate
of $f(N)$.

- Discussion, account SamKorsky, 21:11 on 5 July 2026: a claimed
  improvement of Cambie's construction to
  $f(N)\ge5N/8+N/(\log N)^{\beta+o(1)}$ with
  $\beta=1-(1+\log\log3)/\log3\approx0.00415$, by adjoining to $A_0$ the
  products $mp$ with $m$ odd and all consecutive divisor ratios of $m$ at
  least $2$ (a counting result the comment cites for such $m$),
  $m\le N^{1/2}/10$ and $p$ prime in $(N/(4m),N/(2m))$; not checked and
  not accepted by erdosproblems.com. A thread comment without a manuscript,
  so it has no page.
- [[problems/unit_fractions/E0302/claims/2026_07_20_schuh|Robert Schuh, 20 July 2026]]:
  the partial claim filed by the account 15Redstones, naming the systems
  GPT 5.6 and Kimi 2.6, with no summary and a single link to an unsigned text
  on a paste site that states $f(N)\le(373/420+o(1))N\approx0.888N$ by a tile
  of powers of $2$ and $3$; read at statement level, not checked.
- [[problems/unit_fractions/E0302/claims/2026_08_16_khanukov|Dmitry Khanukov, first released 16 August 2026]]:
  the partial claim filed on 13 September 2026, naming the systems GPT-6 Astra
  and GPT-5.6 Sol: a lower bound $(5/8+\delta)N$ for some $\delta>0$, obtained
  by padding the set of Della Pietra's pending Problem 301 claim with the odd
  integers up to $N/4$, and an upper bound $140803024/163562355\approx0.86085$
  from a finite exact certificate, with Lean 4 formalizations the claimant
  reports; the repository `khanukov/erdos302` is linked at the release's
  commit. The lower bound depends on the unrefereed Problem 301 manuscript
  recorded on
  [[problems/unit_fractions/E0301/claims/2026_07_30_della_pietra|its claim page]].
- [[problems/unit_fractions/E0302/claims/2026_09_25_kitamura|Kenta Kitamura, 25 September 2026]]:
  the second thread comment, announcing, with ChatGPT and OpenAI Codex using
  GPT-6 Astra and Claude Code using Claude Opus 5.5, a Lean 4 development that
  declares $\limsup f(N)/N\le0.8461739827964010$, the smallest claimed
  constant; formal-conjectures added the variant with a `formal_proof`
  annotation pointing at it on 27 September 2026. Not built here.

**Search scope (2026-09-17 UTC).** The erdosproblems.com problem, discussion and
proof-claim pages; the community database record; the formal-conjectures
file at the pinned commit; the GitHub API for the commit history of the
note's file in `Woett/Mathematical-shorts` (one commit, 11 August 2025) and
for the head of `khanukov/erdos302`; arXiv API searches for abstracts on
unit-fraction-free sets or unit fractions with positive density (one
unrelated record), on unit fractions and averages (Sawin's preprint on
Problem 327 and one unrelated record) and for "Erdős problem" with unit
fractions (none); OEIS A390395; the primary sources [vD25], [BrRo91] (its
card and Corollary 2.3 page) and [ErGr80] read as stated. Not searched:
MathSciNet, zbMATH, Google Scholar, X. Nothing found is refereed or
determines the constant.

**Proof coverage.** The counting facts for the $25/28$ argument are
checked on the Problem 301 page. Van Doorn's Theorem 2 was read for
structure without rechecking the inequalities of Lemma 4. Only the
statements of the further estimates above were consulted. No upper bound
or improvement on $5/8$ has independent verification here.

## Progress and known results

[[problems/unit_fractions/E0302/claims/2025_03_25_cambie|Cambie's lower bound]]
of $5/8$ rules out half density. The $25/28$ argument for
[[problems/unit_fractions/E0301/_index|Problem 301]] sharpens
[[problems/unit_fractions/E0302/claims/2025_08_11_van_doorn|van Doorn's]]
estimate of $9/10$. Further claims include $373/420$
([[problems/unit_fractions/E0302/claims/2026_07_20_schuh|Schuh]]),
$5/8+\delta$ and about $0.86085$
([[problems/unit_fractions/E0302/claims/2026_08_16_khanukov|Khanukov]]),
about $0.8462$, the smallest claimed upper bound
([[problems/unit_fractions/E0302/claims/2026_09_25_kitamura|Kitamura]]), and
the $N/(\log N)^{\beta+o(1)}$ gain (forum, 5 July 2026). The coloring version
is [[problems/unit_fractions/E0303/_index|Problem 303]], proved by Brown and
Rödl's
[[../library/unit_fractions/brown_1991_monochromatic_solutions_equations_unit_fractions/corollary_2_3|Corollary 2.3]]
(with $n=2$, $a=1$), a partition-regularity statement that yields no
density bound here; the all-length relation is
[[problems/unit_fractions/E0301/_index|Problem 301]], and the divisibility form of
the pair relation is [[problems/unit_fractions/E0327/_index|Problem 327]].
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]
- [[../library/unit_fractions/brown_1991_monochromatic_solutions_equations_unit_fractions/_index|brown_1991_monochromatic_solutions_equations_unit_fractions]]
- [[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/_index|doorn_2025_two_coloring_density_solutions_unit_fraction_equation]]
- [[../library/unit_fractions/doorn_2025_two_coloring_density_solutions_unit_fraction_equation/theorem_2|doorn_2025_two_coloring_density_solutions_unit_fraction_equation / theorem_2]]

<!-- END problem library links -->
