---
name: problems/divisors/E0143
title: Problem 143
desc: |
  Asks whether a countably infinite set $A\subset(1,\infty)$ with
  $\lvert kx-y\rvert\ge1$ for all distinct $x,y\in A$ and all integers $k\ge1$
  must be sparse. Its logarithmic density is zero, but even a rational
  set can have divergent $\sum_{x\in A}1/(x\log x)$.
tags:
- Primitive sets
status: solved
claim: answered
parts: [convergence, log_density]
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 143

[[problems/divisors/_index|..]]

[[problems/divisors/E0143/claims/_index|claims/]]: The 2 claim pages of Problem 143, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A\subset (1,\infty)$ be a countably infinite set such that
for all $x\neq y\in A$ and integers $k\geq 1$ we have

$$
\lvert kx -y\rvert \geq 1.
$$

Does this imply that $A$ is sparse? In particular, does this imply that

$$
\sum_{x\in A}\frac{1}{x\log x}<\infty
$$

or

$$
\sum_{\substack{x <n\\ x\in A}}\frac{1}{x}=o(\log n)?
$$

**Formulation.** The two displayed assertions are read as two questions, as
erdosproblems.com and the literature read them: erdosproblems.com credits the
$o(\log n)$ theorem as a partial resolution and attaches its prize to resolving
the questions of the statement, and Koukoulopoulos, Lamzouri and Lichtman treat
Erdős's 1948 conditions, divergence of $\sum1/(\alpha\log\alpha)$ and positive
upper logarithmic density, separately and resolve the second. The word "or"
therefore does not form a disjunction, which the $o(\log n)$ theorem alone would
answer yes. Read as $\lvert A\cap[1,x]\rvert/x\to0$, "sparse" would fail
outright by Besicovitch's sets (see The logarithmic-density theorem below), so
that reading adds no open question. The page's parts are `convergence`, the
first displayed assertion, and `log_density`, the second.

**Status.** No to convergence, yes to the $o(\log n)$ bound.
[[problems/divisors/E0143/claims/2026_10_02_apicella|Mattia Apicella]]
constructs a rational set for which $\sum_{x\in A}1/(x\log x)$ diverges.
[[problems/divisors/E0143/claims/2025_02_13_koukoulopoulos_lamzouri_lichtman|Koukoulopoulos, Lamzouri and Lichtman]]
prove that every set satisfying the hypothesis has zero upper logarithmic
density.

**Source.** [erdosproblems.com/143](https://www.erdosproblems.com/143), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #143,
https://www.erdosproblems.com/143.

**References.**

- [Be35] Behrend, F., On sequences of numbers not divisible by another. London
  Math. Soc. Journal (1935), 42-45.
- [ESS67] Erdős, P. and Sárközy, A. and Szemerédi, E., On a theorem of Behrend.
  J. Austral. Math. Soc. (1967), 9-16.
- [Er35] Erdős, Paul, Note on Sequences of Integers No One of Which is Divisible
  By Any Other. J. London Math. Soc. (1935), 126-128.
- [Er73] Erdős, P., Problems and results on combinatorial number theory. A
  survey of combinatorial theory (Proc. Internat. Sympos., Colorado State Univ.,
  Fort Collins, Colo., 1971) (1973), 117-138.
- [Er77c] Erdős, Paul, Problems and results on combinatorial number theory. III.
  Number theory day (Proc. Conf., Rockefeller Univ., New York, 1976) (1977),
  43-72.
- [Er97c] Erdős, Paul, Some of my favorite problems and results. The mathematics
  of Paul Erdős, I, Algorithms Combin. 13, Springer (1997), 47--67; display
  (2.20) and its question, printed pp. 57--58, with the prize offer; the
  printed question asks whether (2.20) forces the two sums to diverge, the
  reverse of the statement's signs, recorded on the result page.
  Library home:
  [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/_index|erdos_1997_some_my_favorite_problems_results]];
  paged at [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/display_2_20|display_2_20]].
- [KLL25] D. Koukoulopoulos, Y. Lamzouri, and J. D. Lichtman, Erdős's integer
  dilation approximation problem and GCD graphs. arXiv:2502.09539 (2025).

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/143.lean),
in two parts, `erdos_143.parts.i`, the vanishing of the lower asymptotic
density, and `erdos_143.parts.ii`, the convergence of $\sum 1/(x\log x)$,
both `research open` in the file at the linked commit of 18 September 2026
(accessed 2026-10-07); the $o(\log n)$ assertion is left there as a comment. The
[[problems/divisors/E0143/claims/2026_10_02_apicella|claim page for Apicella]]
links his Lean project for the rational counterexample. It has not been
built or audited here.

## Current assessment

**The question.** The erdosproblems.com formulation quoted above (page last
edited 24 April 2026, accessed 2026-10-07) takes a countably infinite
$A\subset(1,\infty)$ in which every element stays at distance at least $1$ from
every positive integer multiple of every other element, asks whether such a set
must be sparse, and names two senses: the convergence of
$\sum_{x\in A}1/(x\log x)$ and the estimate $\sum_{x<n,\,x\in A}1/x=o(\log n)$.
Apicella's manuscript traces the question to problem II of Erdős's 1948 Bulletin
paper on the density of sequences of integers, and the prize offer is display
(2.20) of [Er97c], whose printed signs the result page records. For a set of
integers the hypothesis is primitivity, and there both senses are classical: the
first sum converges by Erdős's theorem of 1935 [Er35], and
$\sum_{a<n,\,a\in A}1/a=O(\log n/\sqrt{\log\log n})$ by Behrend's theorem of
1935 [Be35], which is already $o(\log n)$; Erdős, Sárközy and Szemerédi [ESS67]
improved Behrend's bound to $o(\log n/\sqrt{\log\log n})$. Erdős reported in
[Er73] and [Er77c] an unpublished argument of Haight giving
$\lvert A\cap[1,x]\rvert/x\to0$ when $A$ is linearly independent over
$\mathbb{Q}$, and in later papers asked for quantitative forms, down to
Behrend's rate.

**The logarithmic-density theorem.** In
[[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_1|Theorem 1]]
of [KLL25], Koukoulopoulos, Lamzouri and Lichtman show that if a discrete set of
positive reals has positive upper logarithmic density, then for every
$\varepsilon>0$ there are distinct $\alpha,\beta$ in the set and a
positive integer $n$ with $\lvert n\alpha-\beta\rvert<\varepsilon$. Here $k=1$
makes $A$ discrete and tolerance $1$ is forbidden. Thus

$$
\limsup_{x\to\infty}\frac1{\log x}
\sum_{a\in A\cap[1,x]}\frac1a=0.
$$

The strict cutoff in the question only decreases the sum. Partial
summation also gives $\liminf_{x\to\infty}\lvert A\cap[1,x]\rvert/x=0$,
since a positive lower density would force reciprocal mass of order
$\log x$. The full density need not tend to $0$ without Haight's
linear independence hypothesis. Every primitive set of integers above
$1$ satisfies the spacing condition. Besicovitch (Math. Ann. 110
(1934), 336--341) constructed
primitive sets of upper density above $1/2-\epsilon$ for every $\epsilon>0$, as
the Koukoulopoulos--Lamzouri--Lichtman introduction and Erdős's note [Er35]
recall.

**The rational counterexample.**
[[problems/divisors/E0143/claims/2026_10_02_apicella|Apicella's Theorem 1.2]]
gives a countably infinite $A\subset\mathbb Q\cap[2,\infty)$ with no
finite accumulation point. Each member has the form $m+\eta$ for an
integer $m$ and $0<\eta\le m^{-12}/2$. Apicella selects finite primitive
sets of integers in allowed residue classes and shifts their multiples
slightly to the right. The choice of shift preserves the required gap
for both orders of each pair and every multiplier. After $R$ rounds
the finite set $F_R$ has

$$
\sum_{a\in F_R}\frac{1}{a\log a}\ge \frac{R}{576}.
$$

Each round keeps every earlier point. The sum therefore diverges on
their union, even though this same set obeys the $o(\log n)$ bound.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/erdos_1935_note_sequences_integers_no_one_which/_index|erdos_1935_note_sequences_integers_no_one_which]]
- [[../library/divisors/erdos_1935_note_sequences_integers_no_one_which/theorem_p126|erdos_1935_note_sequences_integers_no_one_which / theorem_p126]]
- [[../library/divisors/erdos_1967_theorem_behrend/_index|erdos_1967_theorem_behrend]]
- [[../library/divisors/erdos_1967_theorem_behrend/theorem_1|erdos_1967_theorem_behrend / theorem_1]]
- [[../library/divisors/erdos_1967_theorem_behrend/theorem_2|erdos_1967_theorem_behrend / theorem_2]]
- [[../library/divisors/erdos_1967_theorem_behrend/theorem_3|erdos_1967_theorem_behrend / theorem_3]]
- [[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/_index|koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem]]
- [[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_1|koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem / theorem_1]]
- [[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_4_1|koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem / theorem_4_1]]
- [[../library/integer_sequences/besicovitch_1935_density_certain_sequences_integers/_index|besicovitch_1935_density_certain_sequences_integers]]
- [[../library/integer_sequences/besicovitch_1935_density_certain_sequences_integers/construction_p340|besicovitch_1935_density_certain_sequences_integers / construction_p340]]
- [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/_index|erdos_1997_some_my_favorite_problems_results]]
- [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/display_2_20|erdos_1997_some_my_favorite_problems_results / display_2_20]]

<!-- END problem library links -->
