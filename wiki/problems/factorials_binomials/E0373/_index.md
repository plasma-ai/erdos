---
name: problems/factorials_binomials/E0373
title: Problem 373
desc: |
  Asks whether $n!=a_1!a_2!\cdots a_k!$ with
  $n-1>a_1\ge a_2\ge\cdots\ge a_k\ge2$ has only finitely many solutions.
tags:
- Number theory
- Factorials
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T03:10:22Z
---

# Problem 373

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0373/claims/_index|claims/]]: The 5 claim pages of Problem 373, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Show that the equation

$$
n! = a_1!a_2!\cdots a_k!,
$$

with $n-1>a_1\geq a_2\geq \cdots \geq a_k\geq 2$, has only finitely many
solutions.

**Status.** Claimed. Two pending claims of 12 December 2026 assert the
statement, and neither is accepted:
[[problems/factorials_binomials/E0373/claims/2026_12_12_prizmic|Mark Vladimir Prizmic's]]
Zenodo record and repository and
[[problems/factorials_binomials/E0373/claims/2026_12_12_guillabert|Max Guillabert's]]
repository each state finiteness as a Lean theorem with no hypothesis,
derived from the Lean proof of the abc conjecture in OpenAI's repository.
That proof is not refereed, and neither development was built here. The
erdosproblems.com label was OPEN when read on 2026-10-07, which
erdosproblems.com explained as open and not resolvable by a finite
computation. Its page, last edited 15 December 2026 and read again on
2026-12-18, cites Prizmic's Palomar registry entry for finiteness, which it
calls unconditional since the formalized proof of the abc conjecture, and
cites a
[result on Conjectures.io](https://conjectures.io/results/c1396222-cbee-4182-84ea-46fb6d67d88b)
that claims Hickerson's stronger conjecture; its list of proof claims was
empty. Conjectures.io shows that result as accepted by Lean on 15 December
2026 and not yet reviewed; its proof was not read, and it has no claim page
here.
Luca's finiteness result under the abc conjecture
([[problems/factorials_binomials/E0373/claims/2007_11_01_luca|claim page]]) is
conditional and settles no standing.
[[problems/factorials_binomials/E0373/claims/2026_12_16_mahajan|Mahajan]]
claims the exact two-factor solution $6!\,7!=10!$ in Lean.
[[problems/factorials_binomials/E0373/claims/2026_12_18_hartley|Hartley's preprint]]
of 18 December 2026 claims finiteness for two factorials
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|its Corollary 8.7]])
by a route that does not pass through abc. Plasma AI accepted the Lean
proof for two factors. The preprint is unrefereed.
The Current assessment records these, the other conditional
reduction and the unconditional results.

**Source.** [erdosproblems.com/373](https://www.erdosproblems.com/373), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #373,
https://www.erdosproblems.com/373.

**References.**

- [BhRa10] Bhat, K. Dzh. and Ramachandra, K., A remark on factorials that are
  products of factorials. Mat. Zametki 88 (2010), no. 3, 350-354.
- [Ca94] C. Caldwell, The Diophantine equation $A!B!=C!$. J. Recreat. Math.
  (1994), 128-133.
- [Er76d] Erdős, P., Problems and results on number theoretic properties of
  consecutive integers and related questions. Proceedings of the Fifth Manitoba
  Conference on Numerical Mathematics (Univ. Manitoba, Winnipeg, Man., 1975)
  (1976), 25-44.
- [Er93] Erdős, Paul, Some of my favorite solved and unsolved problems in graph
  theory. Quaestiones Math. 16 (1993), 333--350,
  doi:10.1080/16073606.1993.9631741. The erdosproblems.com key for this problem,
  which locates nothing in this source: the survey restricts itself to graph
  theory (abstract, printed p. 333) and contains no passage on factorials or on
  this equation, so the erdosproblems.com key attaches to this paper a result it
  does not hold, and the paper carrying the bound the commentary credits under
  it is not identified here. Library home:
  [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]].
- [Gu04] Guy, Richard K., Unsolved problems in number theory. Third edition,
  Problem Books in Mathematics, Springer, New York (2004), xviii+437 pp.;
  doi:10.1007/978-0-387-26677-0. Section B23 "Equal products of factorials",
  printed p. 123, where the book states the equation, the trivial family,
  Hickerson's nontrivial solutions, the searches to 18160 and $10^6$, and
  Erdős's observation that $P(n(n+1))/\log n\to\infty$ would leave only finitely
  many nontrivial solutions. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].
- [Ha19] Habsieger, Laurent, Explicit bounds for the Diophantine equation
  $A!B!=C!$. Fibonacci Quart. (2019), 21-28.
- [Lu07b] Luca, Florian, On factorials which are products of factorials. Math.
  Proc. Cambridge Philos. Soc. 143 (2007), no. 3, 533-542,
  doi:10.1017/S0305004107000308.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/373.lean),
pinned to the repository's revision of 2026-10-06, where `erdos_373`, the
finiteness of the set of nontrivial solutions, is tagged open and carries no
formal proof. The file also states, as variants without proof, the two
implications from the hypotheses $P(n(n+1))/\log n\to\infty$ and
$P(n(n-1))>4\log n$ for all large $n$, tagged solved as literature results,
and, tagged open, Hickerson's conjecture that $16!=14!\,5!\,2!$ is the
largest solution and Surányi's conjecture for $k=2$. The community database
lists the problem as unformalized. A statement file is not a formalization.

## Current assessment

The standing judges the erdosproblems.com formulation of 2026-09-04 above: the
nontrivial solutions of $n!=a_1!\cdots a_k!$ are finitely many, where the
condition $a_1<n-1$ excludes the trivial solutions in which $n=a_2!\cdots a_k!$
and $a_1=n-1$. The frontmatter standing derives from the claim pages: the
problem is `claimed`, on the two pending full claims of December 2026. No
full claim is accepted. Luca's accepted claim is conditional. Hartley's
accepted result and Mahajan's pending claim cover two factorials only.

Conditional results. Luca [Lu07b] proved finiteness under the abc
conjecture, a refereed result recorded as an accepted conditional claim on
[[problems/factorials_binomials/E0373/claims/2007_11_01_luca|its claim page]],
which settles no standing. Erdős [Er76d] proved (Theorem 2 of that paper)
that if $P(n(n-1))>4\log n$ for all large $n$, where $P(m)$ is the largest
prime factor of $m$, then for all large $n$ the equation has only trivial
solutions, so finiteness follows; the erdosproblems.com commentary also records
that $P(n(n+1))/\log n\to\infty$ would suffice, an observation Guy's section B23
[Gu04] attributes to Erdős, and the growth of $P(n(n+1))$ is
[[problems/arithmetic_functions/E0368/_index|Problem 368]]. Erdős's
reduction gets no claim page: it is a conditional theorem whose hypothesis
is itself open, it decides nothing unconditionally, and its source is a
conference proceedings paper with no refereeing evidence while Bloom's catalog
labeled the problem OPEN, so a page would carry no acceptance evidence; the
reduction is recorded here instead.

Unconditional results. Luca [Lu07b] proved that the set of $n$ with a
nontrivial solution has asymptotic density zero; the erdosproblems.com
commentary states the bound $\exp(f(x)\log x/\log\log x)$ on the number of such
$n\le x$ for any $f(x)\to\infty$. erdosproblems.com credits Erdős, under its key
[Er93], with the bound $a_1\ge n-5\log\log n$ for $k=2$ and with the wish
for $a_1\ge n-o(\log\log n)$; the erdosproblems.com reference record resolves
that key to the 1993 graph-theory survey, which contains no such passage (see
References), so the paper holding the bound is not identified here. Bhat and
Ramachandra [BhRa10] replace the $5$ by $(1+o(1))/\log2$ and prove the bound
for every $k\ge2$
([[../library/factorials_binomials/bhat_2010_remark_factorials_that_are_products_factorials/_index|card]]).
Hickerson's conjecture, reported in [Er76d], is that the only nontrivial
solutions are $9!=2!\,3!\,3!\,7!$, $10!=6!\,7!$, $10!=3!\,5!\,7!$ and
$16!=14!\,5!\,2!$; Surányi conjectured earlier that $6!\,7!=10!$ is the
only nontrivial solution with $k=2$. The computations of Caldwell [Ca94] and
Habsieger [Ha19]
([[../library/factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/_index|card]])
find no solution of $n!=a_1!\,a_2!$ other than $10!=6!\,7!$ for
$n\le10^{3000}$, as the erdosproblems.com commentary records; Habsieger's
[[../library/factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/theorem_1_4|Theorem 1.4]]
states the stronger form, that every other solution has $a_1\ge10^{3000}$.
Guy's section B23 [Gu04] states the equation, Hickerson's solutions and the
searches to 18160 and $10^6$.

The developments of December 2026. OpenAI's public repository has held a Lean
proof of the abc conjecture since a merge dated 12 December 2026; under abc,
Luca's theorem gives finiteness for every $k$
([[../library/diophantine_problems/openai_2026_abc_conjecture_lean/_index|card]]).
Two public records state that they derive the whole problem in Lean on that
plan, and each has a claim page.
[[problems/factorials_binomials/E0373/claims/2026_12_12_prizmic|Prizmic's]]
Zenodo record, created on 12 December 2026 (19:51 UTC), and its repository
apply his own Lean proof of the implication, registered in the Palomar
registry on 10 December 2026 as a conditional theorem, to OpenAI's theorem
([[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|card]]).
[[problems/factorials_binomials/E0373/claims/2026_12_12_guillabert|Guillabert's]]
repository, whose first commit is dated the same day (21:02 UTC), does the
same with a different Lean proof of the implication and the constant form of
OpenAI's theorem; its default branch lacks two of OpenAI's modules that the
proof imports, and a second branch holds them
([[../library/factorials_binomials/guillabert_2026_crx_erdos_373/_index|card]]).
The Palomar registry, read on 2026-12-19, lists a theorem
`Erdos373.erdos_373` from each, as its entries `PALOMAR-2026-12-15-000022`
(Prizmic) and `PALOMAR-2026-12-15-000036` (Guillabert, from the second
branch), both registered on 15 December 2026 and each recorded there as
checked by two kernels; neither check was replayed here. The other records
were read on 2026-12-18; the Lean files were read as text and nothing was
built. Both rest on OpenAI's proof of abc, which is not refereed, and neither
gives a bound on the solutions. The Conjectures.io result that
erdosproblems.com cites states such a bound: its formal statement is that
$16!=14!\,5!\,2!$ is a solution and that every solution has $n\le16$, which
is the Formal Conjectures form of Hickerson's conjecture; his list of four
solutions would follow from it with a finite check of $n\le16$. Its page,
read on 2026-12-19, credits it to the solver name "good dragon"; its proof
was not read.

[[problems/factorials_binomials/E0373/claims/2026_12_16_mahajan|Mahajan's repository]]
of 16 December 2026 claims the exact solution for $k=2$
([[../library/factorials_binomials/mahajan_2026_suranyi_conjecture/suranyi|Surányi's conjecture]]).
Palomar registered `PALOMAR-2026-12-19-000145` on 19 December and reports
verification by two kernels on 17 December. This would imply finiteness
for $k=2$. The argument does not address any larger $k$. The proof was
not replayed here.
[[problems/factorials_binomials/E0373/claims/2026_12_18_hartley|Hartley's preprint]]
of 18 December 2026 credits Prizmic and Guillabert. From a height
inequality in OpenAI's Lean development for Beal's conjecture it claims
that $a!\,b!=c!$ has finitely many solutions with $2\le a\le b\le c-2$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|its Corollary 8.7]]),
with no explicit bound, and that $(6,7,10)$ is the only one with $c-b\le4$.
The preprint is unrefereed. Palomar registered a later revision on 20
December 2026 with the same statements. Plasma AI accepted the two corollaries
after the [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|offline replay]]
of 21 December 2026. The graded review of 20 December found that the
two Lean statements give
finiteness for two factorials and force $(6,7,10)$ on a solution with
$c-b\le4$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/grade|grade]]).
The paper's Proposition 9.3, which claims $P(n(n+1))\ge0.1596\log n-6.32$ for
$n\ge e^{27}$, does not reach the sufficient conditions above.

Search scope: the erdosproblems.com problem page and commentary, its discussion
thread and its proof-claims tab, which carried no claim; the community
database's entry; the formal-conjectures statement file at the pinned
revision; the publisher's record of Luca's paper; and the library cards for
[Er76d], [Er93], [Gu04], [BhRa10] and [Ha19]. On 2026-10-07 none of the others
showed another claim on the problem. On 2026-12-18 the search also covered
the erdosproblems.com problem page again, arXiv, Zenodo and the public
repositories named above, and on 2026-12-19 the Palomar registry and the
Conjectures.io page that erdosproblems.com cites. Mahajan's repository
and the corresponding registry entry were read on 2026-12-20.
Nothing on this page is independently reviewed.

## Finite reductions and uniformity requirements

The short-tail theorem of
[[../library/factorials_binomials/bhat_2010_remark_factorials_that_are_products_factorials/_index|Bhat–Ramachandra]]
sharpens the sufficient largest-prime-factor condition. For a solution put
$r=n-a_1\ge2$ and $T=n!/(n-r)!=\prod_{i=2}^k a_i!$. The inspected theorem gives
$r<(1+\epsilon)\log\log n/\log2$ eventually, uniformly in the number of
factors. Since $n(n-1)\mid T$, all its prime factors are at most $a_2$.
Legendre's formula, with binary digit sum $s_2$, gives

$$
a_2-s_2(a_2)\le v_2(T)
 =r-s_2(n)+s_2(n-r)\le r+\lfloor\log_2 n\rfloor.
$$

First using $s_2(a_2)\le\log_2 a_2+1$ and $a_2\le n$ gives $a_2=O(\log n)$.
Substituting back yields

$$
P^+(n(n-1))\le a_2
 \le\log_2 n+(2+\epsilon)\log_2\log n+O_\epsilon(1).
$$

An eventual lower bound $P^+(n(n-1))\ge(1/\log2+\eta)\log n$ for any fixed
$\eta>0$ would therefore imply finiteness. Bounded $n$ leaves only finitely
many tuples, since every factorial factor is at least two. This completed
author implication sharpens the numerical sufficient interface; it does not
prove the required eventual prime-factor estimate. The source proof was read,
without independent review. Density-one or subsequence estimates do not
suffice.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/erdos_1976_problems_results_number_theoretic_properties_consecutive/_index|erdos_1976_problems_results_number_theoretic_properties_consecutive]]
- [[../library/diophantine_problems/erdos_1976_problems_results_number_theoretic_properties_consecutive/theorem_2|erdos_1976_problems_results_number_theoretic_properties_consecutive / theorem_2]]
- [[../library/diophantine_problems/luca_2014_squares_factorials_products_factorials/_index|luca_2014_squares_factorials_products_factorials]]
- [[../library/diophantine_problems/luca_2014_squares_factorials_products_factorials/theorem_3|luca_2014_squares_factorials_products_factorials / theorem_3]]
- [[../library/diophantine_problems/luca_2014_squares_factorials_products_factorials/theorem_4|luca_2014_squares_factorials_products_factorials / theorem_4]]
- [[../library/diophantine_problems/openai_2026_abc_conjecture_lean/_index|openai_2026_abc_conjecture_lean]]
- [[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|openai_2026_abc_conjecture_lean / abc]]
- [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]]
- [[../library/factorials_binomials/bhat_2010_remark_factorials_that_are_products_factorials/_index|bhat_2010_remark_factorials_that_are_products_factorials]]
- [[../library/factorials_binomials/bhat_2010_remark_factorials_that_are_products_factorials/theorem_p350|bhat_2010_remark_factorials_that_are_products_factorials / theorem_p350]]
- [[../library/factorials_binomials/guillabert_2026_crx_erdos_373/_index|guillabert_2026_crx_erdos_373]]
- [[../library/factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|guillabert_2026_crx_erdos_373 / erdos_373]]
- [[../library/factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/_index|habsieger_2019_explicit_bounds_diophantine_equation]]
- [[../library/factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/theorem_1_1|habsieger_2019_explicit_bounds_diophantine_equation / theorem_1_1]]
- [[../library/factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/theorem_1_2|habsieger_2019_explicit_bounds_diophantine_equation / theorem_1_2]]
- [[../library/factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/theorem_1_3|habsieger_2019_explicit_bounds_diophantine_equation / theorem_1_3]]
- [[../library/factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/theorem_1_4|habsieger_2019_explicit_bounds_diophantine_equation / theorem_1_4]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / corollary_8_7]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_d]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_j]]
- [[../library/factorials_binomials/mahajan_2026_suranyi_conjecture/_index|mahajan_2026_suranyi_conjecture]]
- [[../library/factorials_binomials/mahajan_2026_suranyi_conjecture/suranyi|mahajan_2026_suranyi_conjecture / suranyi]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|prizmic_2026_erdos_problem_373_abc_consequences_lean]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_373|prizmic_2026_erdos_problem_373_abc_consequences_lean / erdos_373]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]

<!-- END problem library links -->
