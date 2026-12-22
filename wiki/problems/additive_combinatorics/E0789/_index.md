---
name: problems/additive_combinatorics/E0789
title: Problem 789
desc: |
  The largest admissible subset guaranteed in every set of $n$ integers
  has size $h(n)=n^{1/2+o(1)}$. Korsky's lower bound and Straus's upper
  bound differ by a factor of order $\sqrt{\log n/\log\log n}$.
tags:
- Additive combinatorics
status: claimed
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 789

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0789/claims/_index|claims/]]: The 4 claim pages of Problem 789, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $h(n)$ be maximal such that if $A\subseteq \mathbb{Z}$ with
$\lvert A\rvert=n$ then there is $B\subseteq A$ with $\lvert B\rvert \geq h(n)$
such that if $a_1+\cdots+a_r=b_1+\cdots+b_s$ with $a_i,b_i\in B$ then $r=s$.

Estimate $h(n)$.

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (the page
showed no last-edited date). The condition on $B$ is Straus's admissibility: two
sums of distinct elements of $B$ with different numbers of summands never
coincide (Erdős 1962, condition (1'); Erdős, Nicolas and Sárközy 1991, p. 55;
Deshouillers and Freiman 1999, p. 141), which erdosproblems.com's Problem 874
states for subsets of $\{1,\ldots,N\}$ and Problem 875 for infinite sets. Two
conventions are implicit. The summands are distinct elements of $B$ (the
sources' sums run over subsets, and the formal-conjectures statement takes
subsets $T,S\subseteq B$); a reading with repeated summands would forbid more
(for instance $x$ and $2x$ together) and is not the sources'. The empty subset
is excluded by the formal-conjectures statement (both subsets nonempty); for
sets of positive integers this changes nothing, but erdosproblems.com allows
$A\subseteq\mathbb Z$, where an empty sum $0$ could coincide with a nonempty
one. Erdős states the problem for $n$ real numbers (1965, p. 188, with the
notational slip of defining $k(n)$ and writing $h(n)$ in the display) and for
$n$ integers (1973, p. 130); the lower-bound constructions work for arbitrary
reals and the upper-bound witness is $\{1,\ldots,n\}$, so the sources do not
separate the integer and positive-integer cases.

**Status.** Samuel Korsky's
[[problems/additive_combinatorics/E0789/claims/2026_09_12_korsky|lower bound]]
and
[[problems/additive_combinatorics/E0789/claims/1966_01_01_straus|Straus's upper bound]]
give

$$
\sqrt{\frac{n\log\log n}{\log n}}\ll h(n)\ll\sqrt n.
$$

Thus $h(n)=n^{1/2+o(1)}$. The question does not specify whether the
exponent alone suffices. The bounds differ by an unbounded factor of
order $\sqrt{\log n/\log\log n}$, leaving the order of growth open.
In particular, they do not decide whether $h(n)=o(\sqrt n)$.

**Source.** [erdosproblems.com/789](https://www.erdosproblems.com/789),
accessed 2026-09-18: the problem page (OPEN, with the erdosproblems.com note
that no finite computation can resolve it; no last-edited date; source keys
[Er65], [Er73]; commentary citing [Er62c], [St66], [Ch74b], cross-references to
Problems 186 and 874; a thanks line naming one contributor; indicators
"Formalised statement? Yes" and the OEIS indicator "Possible"), its empty
discussion thread and its proof-claim tab with one full claim (submitted
2026-09-12 08:15:09; five comments, summarized on its claim page). Cite as: T.
F. Bloom, Erdős Problem #789, https://www.erdosproblems.com/789, accessed
2026-09-18.

**References.**

- [Er62c] Erdős, P., Számelméleti megjegyzések, III. Néhány additív számelméleti
  problémáról (Remarks on number theory III). Mat. Lapok 13 (1962), 28--38
  (Hungarian, with Russian and English summaries; Zbl 0123.25503, zbMATH
  record). Condition (1') and Theorem IV, printed p. 34; the proof pp. 35--36;
  the English summary p. 38. Library home:
  [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/_index|erdos_1962_szamelmeleti_megjegyzesek]];
  result page
  [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_iv|Theorem IV]].
- [St66] Straus, E. G., On a problem in combinatorial number theory. J. Math.
  Sci. 1 (1966), 77--80 (the zbMATH record gives this citation; no DOI; a
  Crossref bibliographic query on 2026-09-18 returned no record). Not
  held. Its Theorems 2 and 4 are quoted, with a proof of the second from the
  first, in [ENS91], pp. 56--57, and its results are reported in [DeFr99],
  p. 141.
- [Ch74b] Choi, S. L. G., On an extremal problem in number theory. J. Number
  Theory 6 (1974), no. 2, 105--111, doi:10.1016/0022-314X(74)90048-1 (Crossref
  record; the record carries the publisher's open-archive license dated 2013).
  The definition of $h(n)$ for $n$ nonzero integers and the estimate (1),
  $h(n)\gg n^{1/3}(\log n)^{1/3}$, printed p. 105 (PDF p. 1 of the publisher's
  open-archive scan); the proof pp. 109--111 (PDF pp. 5--7). Library home:
  [[../library/additive_combinatorics/choi_1974_extremal_problem_number_theory/_index|choi_1974_extremal_problem_number_theory]];
  result page
  [[../library/additive_combinatorics/choi_1974_extremal_problem_number_theory/estimate_1|Estimate (1)]].
- [Er65] Erdős, P., Extremal problems in number theory. Proc. Sympos. Pure
  Math. VIII, Amer. Math. Soc. (1965), 181--189; displays (29)--(31) on
  printed p. 188 and the later "Additions" on printed p. 190. Library home:
  [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/_index|erdos_1965_extremal_problems_number_theory]];
  result page
  [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/inequality_31|Inequality (31)]].
- [Er73] Erdős, P., Problems and results on combinatorial number theory. A
  survey of combinatorial theory (Fort Collins, 1971), North-Holland (1973),
  117--138; Section 9, printed p. 130. Library home:
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]];
  result page
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/section_9|Section 9]].
- [ENS91] Erdős, P., Nicolas, J.-L. and Sárközy, A., Sommes de
  sous-ensembles. Sém. Théor. Nombres Bordeaux (2) 3 (1991), no. 1, 55--72,
  doi:10.5802/jtnb.42. Lemme 1 and Lemme 2, pp. 56--57. Library home:
  [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/_index|erdos_1991_sommes_de_sous_ensembles]];
  result page
  [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/lemme_2|Lemme 2]].
- [DeFr99] Deshouillers, J.-M. and Freiman, G. A., On an additive problem
  of Erdős and Straus, 2. Astérisque 258 (1999), 141--148; the account of
  Straus's bound, p. 141; Theorem 1, p. 142. Library home:
  [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/_index|deshouillers_1999_additive_problem_erdos_straus]];
  result page
  [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/theorem_1|Theorem 1]].
- [CFP23], [PhZa24] Conlon, D., Fox, J. and Pham, H. T., Homogeneous
  structures in subset sums and non-averaging sets, arXiv:2311.01416v1
  (2023), and Pham, H. T. and Zakharov, D., Sharp bound for the
  Erdős--Straus non-averaging set problem, Geom. Funct. Anal. 35 (2025),
  1712--1738: the sources of the erdosproblems.com cross-reference [186], on
  non-averaging sets, a different problem; neither states a bound for this
  $h(n)$. Library homes:
  [[../library/additive_combinatorics/conlon_2023_homogeneous_structures_subset_sums_non_averaging/_index|conlon_2023_homogeneous_structures_subset_sums_non_averaging]],
  [[../library/additive_combinatorics/pham_2024_sharp_bound_erdos_straus_non_averaging/_index|pham_2024_sharp_bound_erdos_straus_non_averaging]].

**Formalization.** In a fork of Formal Conjectures, Moritz Firsching
proves
[[../library/additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789|Korsky's lower bound]]
for integer sets and nonempty sums. The
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/e04cc601840dd7a37f89b821a67f3a9e3c38d9c3/FormalConjectures/ErdosProblems/789.lean)
of 29 September 2026 treats the lower bound as a variant. Its main
question asks for the stronger determination of the order of growth.

## Current assessment

**Precision of the estimate.** The wording asks for an estimate without
specifying an error or a comparison function. The upper and lower bounds
have the same exponent, since taking logarithms gives
$\log h(n)=\tfrac12\log n+O(\log\log n)$. A bound of order $\sqrt n$
would also require a positive constant lower bound on $h(n)/\sqrt n$.
Korsky's lower bound on this ratio, $c\sqrt{\log\log n/\log n}$,
tends to zero. In the erdosproblems.com discussion of 12 September
2026 Thomas F. Bloom asked whether the ratio itself tends to zero.
The erdosproblems.com label was OPEN through 6 October 2026.

**The origin.** [Er65], p. 188, defines the function in Erdős's words: "Denote
by $k(n)$ the largest integer $k$ so that from $n$ real numbers $a_1,\cdots,a_n$
one can always find $k$ of them $a_{i_1},\cdots,a_{i_k}$ so that two sums (29)
$\sum_{j=1}^{l_1}a_{i_j}=\sum_{s=1}^{l_2}a_{i_s}$ can hold only if $l_1=l_2$."
The paper then states, by the method of its Theorem 2, the two displays "(30)
$g(n)\ge\sqrt{n/2}$ and (31) $h(n)\ge n^{1/3}$", and describes the sets $I_r$
used in each proof: for (31), the $\alpha$ for which $a_r\alpha\pmod1$ lies
within $\tfrac12n^{-2/3}$ of $n^{-1/3}$. It calls (30) and (31) probably far
from best possible, cites the known $h(n)<c_8n^{5/6}$ from its reference [5],
and adds that "by complicated arguments we can show that $g(n)=o(n)$, very
likely $g(n)<n^{1-c_9}$ for some $c_9>0$" (p. 188). (The function defined as
$k(n)$ is written $h(n)$ in (31) and after it; $g(n)$ is the function of
Problem 790.) The interval in (31) is erdosproblems.com's
$n^{-1/3}+\tfrac12(-n^{-2/3},n^{-2/3})$, and the method is the measure argument
on $a\alpha\pmod1$ of the paper's Theorem 2, so the erdosproblems.com remark
that Erdős noted the bound $h(n)\gg n^{1/3}$ refers to this display. The paper's
later "Additions" (p. 190, a layer added after 1965, referring to 1976 papers)
report that Choi improved (31) to $h(n)>cn^{1/3}\log n$ and that Straus proved
$h(n)<c\sqrt n$, with Choi's 1974 paper and Straus's 1966 paper in the list that
follows. [Er73], p. 130, restates the definition: "Denote by $h(n)$ the largest
integer so that from any set of $n$ integers one can always find a subset of
$h(n)$ integers with the property that any two sums formed from the elements of
the subset are equal only if they have the same number of summands", states
$c_1n^{1/3}<h(n)<c_2n^{1/2}$, credits the upper bound to Straus (1966) and
reports Choi's then-unpublished $h(n)>c(n\log n)^{1/3}$. The two reports of
Choi's bound differ ($cn^{1/3}\log n$ against $c(n\log n)^{1/3}$);
erdosproblems.com and the formal-conjectures file follow the 1973 form, and
Choi's paper prints the 1973 form: its estimate (1), p. 105, is
$h(n)\gg n^{1/3}(\log n)^{1/3}$, so the Additions' $cn^{1/3}\log n$ is not what
the paper states or proves.

**Upper bounds.** Straus's square-root bound is available in the form
[[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/lemme_2|Lemme 2]]
of [ENS91] (p. 57): the largest admissible subset of $\{1,\ldots,N\}$ has fewer
than $\frac4{\sqrt3}N^{1/2}+1$ elements, proved there from Straus's counting
lemma $P(\mathcal A,k)\ge k(|\mathcal A|-k)+1$ (Lemme 1, stated with a pointer
to Straus's Theorem 2). Since every admissible subset of $A=\{1,\ldots,n\}$ has
at most that many elements, $h(n)<\frac4{\sqrt3}n^{1/2}+1$, a one-line deduction
made here; [DeFr99], p. 141, attests Straus's $(4/\sqrt3+o(1))\sqrt N$
independently. The sharpest bound is
[[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/theorem_1|Theorem 1]]
of [DeFr99] (p. 142): there is an effectively computable $N_0$ such that for
$N\ge N_0$ every admissible subset of $[1,N]$ has at most $2\sqrt{N+1/4}-1$
elements, so with the same witness $h(n)\le2\sqrt{n+1/4}-1$ for all $n\ge N_0$
(the same one-line deduction; the paper does not make $N_0$ explicit), while
$\frac4{\sqrt3}n^{1/2}+1$ holds for every $n$. The weaker bound is
[[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_iv|Theorem IV]]
of [Er62c] (p. 34): a sequence in which two sums of distinct terms with
different numbers of summands never coincide has $A(x)<Cx^{5/6}$ for every $x$,
proved with Rényi's form of the large sieve; its proof concerns the terms up to
$N$ only and applies to a finite admissible subset of $\{1,\ldots,N\}$, which is
how Erdős's 1965 survey reads it ("It is known that $h(n)<c_8n^{5/6}$ [5]",
[Er65], p. 188) and how erdosproblems.com states it.

**Lower bounds.** Erdős's $h(n)\ge n^{1/3}$ is display (31) of [Er65] above,
stated with the construction and "the same method as we used in the proof of
Theorem 2" (p. 188); the page carries no further proof, and the passage is
recorded on the library's
[[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/inequality_31|Inequality (31)]]
page (the 1973 restatement on its
[[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/section_9|Section 9]]
page). Choi's improvement is the
[[../library/additive_combinatorics/choi_1974_extremal_problem_number_theory/estimate_1|estimate (1)]]
of [Ch74b] (p. 105), $h(n)\gg n^{1/3}(\log n)^{1/3}$ for sets of $n$ nonzero
integers, proved on pp. 109--111 by splitting the set by the exact power of a
prime $p\asymp(n\log n)^{1/3}$ dividing each element and, when no residue class
is large and there are few classes, extracting from each large class of order
$\log n$ integers with distinct subset sums modulo $p$ (the Lemma of p. 108);
the proof is not reviewed in this corpus. A set of $n$ integers containing $0$
has $n-1$ nonzero elements, so the bound holds for erdosproblems.com's
$A\subseteq\mathbb Z$ with the same order. [Er73], p. 130, and the Additions of
[Er65] (in the form $n^{1/3}\log n$) report the same result second-hand. Choi's
paper cites only [Er65] for $h(n)\gg n^{1/3}$ and [St66] for $h(n)\ll n^{1/2}$,
and the erdosproblems.com attribution of the improvement also to [Er62c] is not
supported by that paper: its eleven pages contain Theorem IV (the $5/6$ upper
bound) and the construction of an infinite admissible sequence of unspecified
polynomial growth, and no statement of the form $h(n)\gg(n\log n)^{1/3}$.

**Korsky's bound.** Start from a largest admissible subset after
removing zero. Relations with this subset allow many elements to be
mapped to bounded integers while preserving short relations. Counting
prime divisibilities of the images bounds the original set's size in
terms of the size of the admissible subset. Firsching's
[[../library/additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789|formal proof]]
works with signed relations and applies Chebyshev's estimates on
intervals $(y,16y]$. It supplies the lower estimate alone. The upper
estimate uses the positive interval, on which allowing the empty
sum cannot change admissibility.

**Neighbors.** [[problems/additive_combinatorics/E0874/_index|Problem 874]] is the
same condition for the largest admissible subset of $\{1,\ldots,N\}$
(solved: $k(N)\sim2N^{1/2}$), which is the witness behind both upper
bounds here; [[problems/additive_combinatorics/E0875/_index|Problem 875]] is the
infinite version; [[problems/additive_combinatorics/E0186/_index|Problem 186]]
(non-averaging sets), erdosproblems.com's other cross-reference, shares the
subset-sum methods of [CFP23] and [PhZa24] but concerns a different
function.

**Sources and limits.** The 2026 search covered
erdosproblems.com, the community database, Formal Conjectures, the
primary sources above, zbMATH Open, Crossref and an arXiv search for
admissible sets and subset sums. Straus's original paper was
unavailable. The upper bound uses the 1991 reproof and 1999 account.
The 22 December 2026 Lean check covers Korsky's lower estimate only.
The precise order remains undetermined by these results.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/choi_1974_extremal_problem_number_theory/_index|choi_1974_extremal_problem_number_theory]]
- [[../library/additive_combinatorics/choi_1974_extremal_problem_number_theory/estimate_1|choi_1974_extremal_problem_number_theory / estimate_1]]
- [[../library/additive_combinatorics/conlon_2023_homogeneous_structures_subset_sums_non_averaging/_index|conlon_2023_homogeneous_structures_subset_sums_non_averaging]]
- [[../library/additive_combinatorics/conlon_2023_homogeneous_structures_subset_sums_non_averaging/theorem_1_6|conlon_2023_homogeneous_structures_subset_sums_non_averaging / theorem_1_6]]
- [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/_index|deshouillers_1999_additive_problem_erdos_straus]]
- [[../library/additive_combinatorics/deshouillers_1999_additive_problem_erdos_straus/theorem_1|deshouillers_1999_additive_problem_erdos_straus / theorem_1]]
- [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/_index|erdos_1962_szamelmeleti_megjegyzesek]]
- [[../library/additive_combinatorics/erdos_1962_szamelmeleti_megjegyzesek/theorem_iv|erdos_1962_szamelmeleti_megjegyzesek / theorem_iv]]
- [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/_index|erdos_1965_extremal_problems_number_theory]]
- [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/inequality_31|erdos_1965_extremal_problems_number_theory / inequality_31]]
- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]]
- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/section_9|erdos_1973_problems_results_combinatorial_number_theory / section_9]]
- [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/_index|erdos_1991_sommes_de_sous_ensembles]]
- [[../library/additive_combinatorics/erdos_1991_sommes_de_sous_ensembles/lemme_2|erdos_1991_sommes_de_sous_ensembles / lemme_2]]
- [[../library/additive_combinatorics/firsching_2026_erdos_789_lean/_index|firsching_2026_erdos_789_lean]]
- [[../library/additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789|firsching_2026_erdos_789_lean / erdos_789]]
- [[../library/additive_combinatorics/pham_2024_sharp_bound_erdos_straus_non_averaging/_index|pham_2024_sharp_bound_erdos_straus_non_averaging]]

<!-- END problem library links -->
