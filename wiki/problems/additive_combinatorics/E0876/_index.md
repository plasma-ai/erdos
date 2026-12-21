---
name: problems/additive_combinatorics/E0876
title: Problem 876
desc: |
  Asks how small the gaps of an infinite sum-free set of naturals can be, and
  whether the $n$th gap can stay below $n$.
tags:
- Additive combinatorics
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 876

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0876/claims/_index|claims/]]: The 2 claim pages of Problem 876, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A=\{a_1<a_2<\cdots\}\subset \mathbb{N}$ be an infinite
sum-free set - that is, there are no solutions to

$$
a=b_1+\cdots+b_r
$$

with $b_1<\cdots<b_r<a\in A$. How small can $a_{n+1}-a_n$ be? Is it possible
that $a_{n+1}-a_n<n$?

**Formulation.** The erdosproblems.com wording on 2026-09-18 (the page shows no
last-edited date). "Sum-free" here means that no element is a sum of two or
more distinct smaller elements (with $r=1$ the equation $a=b_1<a$ has no
solution, so $r\ge2$ is forced); this is Erdős's 1962 condition (1),
$a_k=a_{i_1}+\cdots+a_{i_r}$ with $i_1<\cdots<i_r<k$ unsolvable, and Łuczak
and Schoen's $A\cap\mathcal P'(A)=\emptyset$. It is also the condition of
[[problems/additive_combinatorics/E0790/_index|Problem 790]], the
erdosproblems.com cross-reference [790], there for finite sets of integers (no
element is the sum of two or more other distinct elements), and it differs from
the two-term conditions of
[[problems/additive_combinatorics/E0787/_index|Problem 787]] (no sum of two
distinct elements of the chosen subset lies in the given set) and
[[problems/additive_combinatorics/E0792/_index|Problem 792]] (no $a+b=c$ in
the set). The statement poses two questions: how small the gaps
$a_{n+1}-a_n$ can be, and whether $a_{n+1}-a_n<n$ is possible (for all $n$,
or for all large $n$; erdosproblems.com does not say). The maximum of
$\sum_{n\in A}1/n$ over all such sets, which the commentary raises from
[Er75b] and [Er77c], is a related question outside the statement. The
counting function is written $A(x)=|A\cap[1,x]|$.

**Status.** Liam Price claims that for every infinite sum-free sequence,
$\limsup(a_{n+1}-a_n)/n=\infty$. This would rule out gaps eventually
below $n$. Samuel Korsky claims a criterion for gaps $O(nF(n))$ when
$F\ge1$ is nondecreasing and slowly varying. Such a sequence would exist
exactly when $\int^\infty dx/(xF(x))$ converges. With the extra condition
of infinitely many bounded gaps, Korsky claims the least exponent in
an upper bound $O(n^c)$ is $(1+\sqrt{13})/2$.

The refereed sources give the following. Erdős (1962, Theorems I--III and the
construction) shows that a sum-free set has density zero, $\sum1/a_i<103$ and
$\liminf A(x)x^{-(\sqrt5-1)/2}<\infty$, and that some sum-free set has
$A(x)>cx^{2/7}$. Łuczak and Schoen (2000) show that a sum-free set has
$A(n)\le403\sqrt{n\log n}$ for infinitely many $n$, and that for every
$\varepsilon>0$ some sum-free set has
$A(n)\ge n^{1/2}(\log n)^{-1/2-\varepsilon}$ for all large $n$. The reciprocal
sum is below an absolute constant that the authors say "seems certain" to be
below $10$ (Benkoski and Erdős 1974). It is below $100$ by Erdős's 1977
restatement, and below $4$ by Sullivan, who conjectured a maximum "only a little
greater than $2$" (Erdős 1977, the erdosproblems.com figures; Sullivan's work is
not held). None of these decides the gap questions. erdosproblems.com's
near-linear gap statement $a_{n+1}-a_n<n^{1+o(1)}$ (Graham, as reported by
Erdős 1998) and the $a_n\sim n^{3+o(1)}$ construction (Deshouillers, Erdős and
Melfi 1999) rest on papers not held and are reported from erdosproblems.com.

The specific inequality already fails at $n=1$, since the first gap is
a positive integer. The substantive question is whether it could hold
for all sufficiently large $n$.

**Source.** [erdosproblems.com/876](https://www.erdosproblems.com/876),
accessed 2026-09-18: the problem page (OPEN, with
the erdosproblems.com note that no finite computation can settle it; no
last-edited date; source keys [Er75b], [Er77c], [Er98]; commentary citing
[Er62c], [DEM99], [LuSc00] and pointing to Problem 790; no formalized statement
indicated), its one-comment discussion thread (23 June 2026) and its
proof-claim tab (on 2026-10-06), with two claims: a partial claim
submitted 2026-07-18 (seven comments) and a full claim submitted
2026-09-22 (no comments). Cite as: T. F. Bloom, Erdős Problem
#876, https://www.erdosproblems.com/876, accessed 2026-09-18.

**References.**

- [Er62c] Erdős, P., Számelméleti megjegyzések, III. Néhány additív
  számelméleti problémáról. Mat. Lapok 13 (1962), 28--38 (Hungarian; Zbl
  0123.25503). Theorems I--III, printed pp. 28--31, and the construction,
  pp. 32--33. Library home:
  [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/_index|erdos_1962_szamelmeleti_megjegyzesek]];
  result page
  [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_i_iii|Theorems I--III]].
- [Er75b] Erdős, P., Problems and results in combinatorial number theory.
  Journées Arithmétiques de Bordeaux (1974), Astérisque 24--25 (1975),
  295--310; Chapter II, printed p. 302. Library home:
  [[../library/additive_combinatorics/erdos_1975_problems_results_combinatorial_number_theory/_index|erdos_1975_problems_results_combinatorial_number_theory]].
- [Er77c] Erdős, P., Problems and results on combinatorial number theory.
  III. Number theory day (Rockefeller Univ., 1976), Lecture Notes in Math.
  626, Springer (1977), 43--72; Section 4, printed p. 52. Library home:
  [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]].
- [Er98] Erdős, P., Some of my new and almost new problems and results in
  combinatorial number theory. Number theory (Eger, 1996), de Gruyter
  (1998), 169--180. Not held; Graham's and Melfi's gap results are reported
  from erdosproblems.com.
- [DEM99] Deshouillers, J.-M., Erdős, P. and Melfi, G., On a question about
  sum-free sequences. Discrete Math. 200 (1999), no. 1--3, 49--54,
  doi:10.1016/S0012-365X(98)00322-7 (its Crossref record, read 2026-09-18,
  carries the publisher's open-archive license dated 2013). Not held; its
  construction is reported from erdosproblems.com and described by [LuSc00], p.
  228, as a perturbation of the cubes.
- [LuSc00] Łuczak, T. and Schoen, T., On the maximal density of sum-free
  sets. Acta Arith. 95 (2000), no. 3, 225--229, doi:10.4064/aa-95-3-225-229
  (Crossref record read 2026-09-18). Theorem 3, p. 226; Section 3,
  pp. 227--229. Library home:
  [[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/_index|luczak_2000_maximal_density_sum_free_sets]];
  result pages
  [[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/theorem_3|Theorem 3]]
  and
  [[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/construction_section_3|the Section 3 construction]].
- [BeEr74] Benkoski, S. J. and Erdős, P., On weird and pseudoperfect
  numbers. Math. Comp. 28 (1974), 617--623; Theorem 2, p. 619. Library
  home:
  [[../library/divisors/benkoski_1974_weird_pseudoperfect_numbers/_index|benkoski_1974_weird_pseudoperfect_numbers]];
  result page
  [[../library/divisors/benkoski_1974_weird_pseudoperfect_numbers/theorem_2|Theorem 2]].
- [Fa26] Fan, S., Strongly complete sets and a conjecture of Erdős.
  arXiv:2607.14071 (v1 15 July 2026; v5 16 September 2026; 35 pp.; arXiv
  API record read 2026-09-18). The preprint the tab's claim invokes for
  its Corollary 1.2 (the claim calls it a resolution of Problem 254); its
  own claim page is
  [[problems/integer_sequences/E0254/claims/2026_07_15_fan|Fan's claim on Problem 254]],
  claimed. Library home:
  [[../library/additive_bases/fan_2026_strongly_complete_sets_conjecture_erdos/_index|fan_2026_strongly_complete_sets_conjecture_erdos]]
  (read status: claims checked for Corollary 1.2, p. 4; the rest at
  statement level).

**Formalization.** In
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6ea45416de5d24565d8ba203f89b5fbad4c092a9/FormalConjectures/ErdosProblems/876.lean),
`erdos_876.parts.i` is the negative answer to the eventual gap question.
It links
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_876_parts_i|Mira Leung's Lean proof]].
The
[[../library/additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i/erdos_876_parts_i_disproved|proof by ssmele]]
negates the existence statement in the October version, so the two
conclusions agree. The development by `jackanderson123456` states
[[../library/additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_linear|Price's unbounded ratio]]
and
[[../library/additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_integral_criterion|Korsky's integral criterion]].
The reciprocal-sum question, `parts.ii` in formal-conjectures, lies
outside the Statement.

## Current assessment

**The question (erdosproblems.com formulation of 2026-09-18).** The statement
above; OPEN; no last-edited date. The erdosproblems.com commentary cites six
items, rendered here in the corpus's words: from [Er98], a sequence of Graham's
with $a_{n+1}-a_n<n^{1+o(1)}$, which Erdős there calls recent, and a weaker
gap result of Melfi; from [Er62c], that a sum-free set has density zero;
from [DEM99], a sum-free set whose $n$th term is $n^{3+o(1)}$ (the
asymptotic sign is erdosproblems.com's); from [LuSc00], an upper bound of order
$(N\log N)^{1/2}$ on $|A\cap[1,N]|$ for every sum-free $A$ and all large
$N$, with a sum-free set reaching order $N^{1/2}(\log N)^{-1/2-o(1)}$ for
all large $N$; and from [Er75b] and [Er77c], the question of the largest
value $\sum_{n\in A}1/n$ can take, with Erdős's bound $100$, Sullivan's
bound $4$ and Sullivan's guess of a maximum a little above $2$. It also
points to Problem 790. The thread has one comment (below); the tab has two
claims (below). The community database says open.

**The origin.** [Er62c] (Hungarian, rendered here in the corpus's words)
proves
[[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_i_iii|Theorems I--III]]:
a sequence in which no term is a sum of distinct other terms has density
$0$ (p. 28); its reciprocal sum converges and is less than $103$ (p. 30;
after the proof, p. 31, Erdős adds that $103$ could easily be lowered a
good deal but that he cannot find the exact constant); $\liminf A(x)x^{-(\sqrt5-1)/2}<\infty$ (p. 31);
and the recursive construction (16) on pp. 32--33 gives such a sequence
with $A(x)>cx^{2/7}$ for every $x$, so the supremum $\beta$ of the growth
exponents satisfies $2/7\le\beta\le(\sqrt5-1)/2$ (p. 33). [Er75b], p. 302,
restates the theorem for an infinite sequence of integers no term of which
is a distinct sum of other terms, $\sum_ia_i^{-1}<103$, citing the 1962
paper and announcing an English version in the joint paper with Benkoski;
Erdős adds, "I heard at the last meeting of the Amer. Soc. (april [sic]
1974) that 103 can in fact be replaced by 5, but that the result does not
hold with 2", that he does not remember who proved these results, and that
a maximum of $\sum_ia_i^{-1}$ not much above $2$ was suggested. [Er77c],
p. 52: "An infinite sequence $1\le a_1<\ldots$ of integers is
called an $A$ sequence if no $a_i$ is the distinct sum of other $a$'s. I
proved that for every $A$ sequence $\sum1/a_i<100$. Sullivan obtained a
very substantial improvement, he proved $\sum1/a_i<4$. It would be
interesting to determine $\max\sum1/a_i$ where the maximum is extended
over all $A$ sequences. Sullivan conjectures that this maximum is only a
little greater than $2$." The same page asks for necessary and sufficient
conditions on a sequence $b_1<b_2<\ldots$ for an $A$ sequence with
$a_n<cb_n$ to exist (Erdős's "problem (I)"), the growth question in
another form, and reports Levine's proof of Erdős's conjecture
$\sum1/a_i<\log2+\varepsilon_n$ for $A$ sequences with $a_1\ge n$. The
English outline of the 1962 reciprocal-sum theorem is
[[../library/divisors/benkoski_1974_weird_pseudoperfect_numbers/theorem_2|Theorem 2]]
of [BeEr74] (pp. 619--620): $\sum1/a_i<C$ for an absolute constant $C$,
which the paper says "seems certain" to be below $10$ (p. 620). The
constant is thus $103$ in 1962 and 1975, $100$ in 1977 (the erdosproblems.com
figure) and unspecified in 1974; the improvements to $5$ and to $4$ and the
conjecture near $2$ are second-hand through Erdős.

**Density.**
[[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/theorem_3|Theorem 3]]
of [LuSc00] (p. 226): if $A\subseteq\mathbb N$ is sum-free then for each
$n_0$ there is $n\ge n_0$ with $A(n)\le403\sqrt{n\log n}$; the paper
presents it as a strengthening of Erdős's density-zero and liminf results
and derives it in a paragraph from its Theorem 2 (a set with
$A(n)>402\sqrt{n\log n}$ for all large $n$ has all multiples of some $d'$
among its subset sums), whose proof uses Sárközy's finite addition theorem
and Folkman's theorem (not held). erdosproblems.com's bound for all large $N$
asserts more than the theorem, which is a statement about infinitely many $n$,
and in that form it is false: Erdős's remark after Theorem I of [Er62c] (pp.
29--30, recorded on the
[[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_i_iii|Theorems I--III page]])
gives, for every $f(x)\to\infty$, a sequence with (1) unsolvable and
$A(x)>x/f(x)$ for infinitely many $x$, so no bound
$A(N)\ll(N\log N)^{1/2}$ holds for every sum-free set and all large $N$.
The
[[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/construction_section_3|Section 3 construction]]
(pp. 227--229) gives, for every $\varepsilon>0$, a sum-free set with
$A(n)\ge n^{1/2}(\log n)^{-1/2-\varepsilon}$ for all large $n$, by taking in
each interval $[i^3,(i+1)^3)$ the integers $n$ whose fractional part
$\{\alpha n\}$, $\alpha=(\sqrt5-1)/2$, lies in a window of width about
$i^{-3/2}(\log i)^{-1/2-\varepsilon}$, a method the paper attributes to
[DEM99]'s perturbation of the cubes; erdosproblems.com's single set with
exponent $1/2+o(1)$ is a paraphrase of this family. Read depth: claims checked
for Theorems 2 and 3 and the construction; the proof of Theorem 3 from Theorem 2
read, the rest for structure.

**Gaps (the questions; nothing settled).** The density statements bound
the gaps only on average: from the construction, $a_m\ll m^2(\log m)^{1+2\varepsilon}$
along its elements (an inversion made on this page), and from Theorem 3, no
sum-free set can keep $A(n)$ above $403\sqrt{n\log n}$ for all large $n$.
Neither excludes $a_{n+1}-a_n<n$ for all large $n$, which would give
$a_n\le n^2/2+O(1)$ and $A(x)\ge\sqrt{2x}-O(1)$ for all large $x$, below the
theorem's threshold; so the second question is open on the refereed
sources. The gap results erdosproblems.com reports are second-hand: Graham's
sequence with $a_{n+1}-a_n<n^{1+o(1)}$ and Melfi's weaker result, quoted by
Erdős in [Er98] (not held), and the [DEM99] construction with
$a_n\sim n^{3+o(1)}$ (not held; the asymptotic sign is the erdosproblems.com
wording). The 1962 paper's question on p. 33, whether for every sequence
$b_1<b_2<\ldots$ with $kB(x)<c_1x$ whenever $b_1+\cdots+b_k\le x$ there is a
sum-free sequence with $a_r<c_2b_r$ for all $r$, is an early form of the gap
question; Erdős writes there that he expects a negative answer.

**The gap claims.** Write $\Delta_n=a_{n+1}-a_n$.

- [[problems/additive_combinatorics/E0876/claims/2026_07_18_price|Price's claim]]
  of 18 July 2026 uses Fan's Corollary 1.2 [Fa26] to rule out a uniform
  bound $\Delta_n=O(n)$. Leung's argument for the weaker conclusion
  that $\Delta_n<n$ fails infinitely often also uses methods of Fan.
- [[problems/additive_combinatorics/E0876/claims/2026_09_22_korsky|Korsky's claim]]
  of 22 September includes Price's conclusion by taking $F=1$ in
  [[../library/additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_1|Theorem 1.1]].
  Its divergent case uses the completeness theorem of Bergelson and
  Simmons. It would even rule out $O(n\log n)$ gaps. In the convergent
  case a rotation construction would give $\Delta_n\asymp nF(n)$,
  for example with $F(n)=(\log n)^{1+\epsilon}$ for any $\epsilon>0$.
  For gaps that are bounded infinitely often,
  [[../library/additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_2|Theorem 1.2]]
  claims a sharp power bound attained with infinitely many gaps of one.
- The thread, 23 June 2026, a comment by Korsky: a sketch of a log-free
  form of Theorem 3, $\liminf_{x\to\infty}A(x)/\sqrt x\le C$ for an
  absolute $C$, obtained by inserting Theorem 1.9 of a Conlon--Fox--Pham
  paper on subset sums into the proof of Szemerédi and Vu's Corollary 1.4
  (so that a set with $X(x)\ge C\sqrt x$ eventually has a tail $\{dm:m\ge M\}$
  of multiples among its subset sums) and then splitting a dense sum-free
  set as in the proof of Theorem 3; the comment credits GPT-5.5 with
  finding the connection without human involvement. The sketch is
  unreviewed; if right it sharpens the density bound and still does not
  decide the gap questions.

**Search scope.** The literature search below found no refereed decision
of either gap question, copy of [Er98] or [DEM99], or determination of
the reciprocal-sum maximum.

- erdosproblems.com: problem page, discussion thread and proof-claim tab on
  2026-09-18; the community database record; the formal-conjectures
  main branch on 2026-09-18 (no file).
- The primary sources: [Er62c] pp. 28--34 and 38, [Er75b] p. 302, [Er77c]
  p. 52, [BeEr74] pp. 619--620, [LuSc00] pp. 225--229.
- Crossref: the records of [LuSc00], [DEM99] and [BeEr74]. OpenAlex: the
  15 works citing [LuSc00] (titles read: papers on arithmetic progressions
  in sumsets and subset sums, on $(k,l)$-sum-free subsets of groups and on
  signed sums; none on the gaps of sum-free sequences). arXiv API: the
  record of 2607.14071 (versions and title); the search `abs:"sum-free"
  AND (abs:sequence OR abs:sequences OR abs:"distinct summands")` sorted
  by date (23 records, none on this problem).

Not searched: MathSciNet, zbMATH for this page, Google Scholar, X. Not
held: [Er98], [DEM99], Sullivan's paper, Levine and Sullivan's Acta
Arithmetica paper (as cited in [Er77c]), Graham's and Melfi's results.

The formal-conjectures file, read 20 December 2026, cites Levine and
O'Sullivan and Abbott via [DEM99, p. 50] for the bounds $2.064<R<4$
on the reciprocal-sum supremum $R$. These are second-hand here.

The comparison on 20 December also covered Korsky's Hexagon v1 and the
three Lean developments above at statement depth. It did not verify the
proofs or replay Lean. Price's manuscript remains unread. The proofs of
Theorems I–III of [Er62c] and Theorem 2 of [LuSc00] were read for
structure only.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/_index|erdos_1962_szamelmeleti_megjegyzesek]]
- [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_i_iii|erdos_1962_szamelmeleti_megjegyzesek / theorem_i_iii]]
- [[../library/additive_combinatorics/erdos_1975_problems_results_combinatorial_number_theory/_index|erdos_1975_problems_results_combinatorial_number_theory]]
- [[../library/additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/_index|jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences]]
- [[../library/additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_integral_criterion|jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences / erdos876_integral_criterion]]
- [[../library/additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_linear|jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences / erdos876_linear]]
- [[../library/additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/integral_gap_construction|jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences / integral_gap_construction]]
- [[../library/additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/_index|korsky_2026_integral_criterion_gaps_sum_free_sequences]]
- [[../library/additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_1|korsky_2026_integral_criterion_gaps_sum_free_sequences / theorem_1_1]]
- [[../library/additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/theorem_1_2|korsky_2026_integral_criterion_gaps_sum_free_sequences / theorem_1_2]]
- [[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/_index|luczak_2000_maximal_density_sum_free_sets]]
- [[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/construction_section_3|luczak_2000_maximal_density_sum_free_sets / construction_section_3]]
- [[../library/additive_combinatorics/luczak_2000_maximal_density_sum_free_sets/theorem_3|luczak_2000_maximal_density_sum_free_sets / theorem_3]]
- [[../library/additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i/_index|ssmele_2026_lean_refutation_erdos_problem_876_i]]
- [[../library/additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i/erdos_876_parts_i_disproved|ssmele_2026_lean_refutation_erdos_problem_876_i / erdos_876_parts_i_disproved]]
- [[../library/diophantine_problems/melfi_2004_certain_positive_integer_sequences/_index|melfi_2004_certain_positive_integer_sequences]]
- [[../library/divisors/benkoski_1974_weird_pseudoperfect_numbers/_index|benkoski_1974_weird_pseudoperfect_numbers]]
- [[../library/divisors/benkoski_1974_weird_pseudoperfect_numbers/theorem_2|benkoski_1974_weird_pseudoperfect_numbers / theorem_2]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_876_parts_i|leung_2026_formal_conjectures_proofs / erdos_876_parts_i]]
- [[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|erdos_1977_problems_results_combinatorial_number_theory_iii]]

<!-- END problem library links -->
