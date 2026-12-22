---
name: problems/factorials_binomials/E0373
title: Problem 373
desc: |
  The equation $n!=a_1!a_2!\cdots a_k!$ with
  $n-1>a_1\ge a_2\ge\cdots\ge a_k\ge2$ has only finitely many solutions.
tags:
- Number theory
- Factorials
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:46:57Z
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

**Status.**
[[problems/factorials_binomials/E0373/claims/2026_12_12_guillabert|Max Guillabert's Lean proof]]
establishes finiteness for all lengths $k$ together. It combines a
derivation of finiteness from abc with OpenAI's Lean proof of abc.
It gives no explicit upper bound for $n$.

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

**Formalization.** Guillabert proves
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|Erdos373.erdos_373]]
in the form stated in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/373.lean),
pinned to the repository's revision of 2026-10-06, where `erdos_373`, the
finiteness of the set of nontrivial solutions, is tagged open and carries no
formal proof. The file also states, as variants without proof, the two
implications from the hypotheses $P(n(n+1))/\log n\to\infty$ and
$P(n(n-1))>4\log n$ for all large $n$, tagged solved as literature results,
and, tagged open, Hickerson's conjecture that $16!=14!\,5!\,2!$ is the
largest solution and Surányi's conjecture for $k=2$.

## Current assessment

The strict inequality $a_1<n-1$ excludes the trivial family with
$a_1=n-1$ and $n=a_2!\cdots a_k!$. A single factor cannot work since
$2\le a_1\le n-2$ implies $a_1!<n!$. Put $a=a_1$ and $d=n-a\ge2$.
In a solution the product of the $d$ consecutive integers
in $(a,n]$ equals $a_2!\cdots a_k!$, so all its prime factors are at
most $a_2$. Guillabert's
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|argument]]
counts powers of two to bound $d$ by $4(\log a)^2$ when $a_2$ is
sufficiently large. Applying abc to the $d-1$ consecutive pairs bounds
$a$. For smaller $a_2$ a single application to $(n-1)+1=n$ bounds $n$.
Once $n$ is bounded, so are the length and entries of the tuple, since
each factorial on the right is at least two.

**Conditional results.**
[[problems/factorials_binomials/E0373/claims/2007_11_01_luca|Luca]]
[Lu07b] proved that abc implies finiteness. Erdős [Er76d] proved (Theorem 2)
that if $P(n(n-1))>4\log n$ for all large $n$, where $P(m)$ is the largest
prime factor of $m$, then for all large $n$ the equation has only trivial
solutions, so finiteness follows; the erdosproblems.com commentary also records
that $P(n(n+1))/\log n\to\infty$ would suffice, an observation Guy's section B23
[Gu04] attributes to Erdős, and the growth of $P(n(n+1))$ is
[[problems/arithmetic_functions/E0368/_index|Problem 368]].

**Earlier unconditional results.** Luca [Lu07b] proved that the set of $n$
with a nontrivial solution has asymptotic density zero. The erdosproblems.com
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

**Lean proofs and claims.** OpenAI's repository includes a
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/_index|Lean proof of abc]]
from a merge dated 12 December 2026.
[[problems/factorials_binomials/E0373/claims/2026_12_12_prizmic|Mark Vladimir Prizmic's]]
Zenodo record, created that day at 19:51 UTC, claims finiteness by
applying his
[[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_373|Lean proof of the implication]]
to the finite-set form of abc. Palomar registered his conditional
theorem on 10 December. The erdosproblems.com page, last edited on
15 December and read on 18 December, cites his unconditional result.
[[problems/factorials_binomials/E0373/claims/2026_12_12_guillabert|Guillabert's]]
repository, first public on 12 December at 21:05 UTC, proves finiteness
by a different argument using the constant form of abc
([[../library/factorials_binomials/guillabert_2026_crx_erdos_373/_index|card]]).
Palomar registered both unconditional statements on 15 December. Neither
work gives an explicit upper bound for $n$.

**Stronger questions.** A
[result on Conjectures.io](https://conjectures.io/results/c1396222-cbee-4182-84ea-46fb6d67d88b)
cited by erdosproblems.com claims that
$16!=14!\,5!\,2!$ is a solution and that every solution has $n\le16$, which
is the Formal Conjectures form of Hickerson's conjecture. His list of four
solutions would follow from it with a finite check of $n\le16$. Its page,
read on 2026-12-19, credits it to the solver name "good dragon" and
reports a Lean check of 15 December with review pending. Its proof was
not read.

[[problems/factorials_binomials/E0373/claims/2026_12_16_mahajan|Mahajan's repository]]
of 16 December 2026 claims the exact solution for $k=2$
([[../library/factorials_binomials/mahajan_2026_suranyi_conjecture/suranyi|Surányi's conjecture]]).
Palomar registered `PALOMAR-2026-12-19-000145` on 19 December and reports
verification by two kernels on 17 December. The argument does not
address any larger $k$.

[[problems/factorials_binomials/E0373/claims/2026_12_18_hartley|Hartley's Lean proof]]
uses a height inequality from OpenAI's development for Beal's conjecture
to prove that $a!\,b!=c!$ has finitely many solutions with
$2\le a\le b\le c-2$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|its Corollary 8.7]]),
without using abc or giving an explicit bound. A solution with
$c-b\le4$ must be $(6,7,10)$. Hartley's unrefereed preprint of
18 December 2026 credits Prizmic and Guillabert.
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
