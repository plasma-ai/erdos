---
name: problems/additive_combinatorics/E0197
title: Problem 197
desc: |
  In every split of the positive integers into two sets, any choice of
  listings forces a monotone three-term arithmetic progression in at
  least one listing.
tags:
- Arithmetic progressions
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:43:40Z
---

# Problem 197

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0197/claims/_index|claims/]]: The 2 claim pages of Problem 197, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Can $\mathbb{N}$ be partitioned into two sets, each of which can
be permuted to avoid monotone 3-term arithmetic progressions?

**Formulation.** The question is that of Davis, Entringer, Graham and Simmons
[DEGS77, Concluding remark 3, p. 89], repeated by Erdős and Graham [ErGr79,
p. 338; ErGr80, p. 22], for the positive integers. A set is permuted by
listing it as a sequence $a_1,a_2,\ldots$ that contains each element once (a
permutation of order type $\omega$, the papers' singly infinite permutation),
and the sequence contains a monotone 3-term arithmetic progression when it has
indices $i<j<k$ such that $a_i,a_j,a_k$ is an increasing or a decreasing
arithmetic progression. Whether $\mathbb N$ contains $0$ does not matter:
deleting $0$ from a sequence creates no progression, and the shift
$n\mapsto n-1$ carries a split of the positive integers to one of
$\{0,1,2,\ldots\}$. Neither part of a split that works can be finite: the
other part would then contain every integer $n\ge N$ for some $N$, and the
terms of its sequence that are at least $N$, in the order they appear, would
list $\{N,N+1,\ldots\}$, a shifted copy of the positive integers, which Fact 3
of [DEGS77] forbids (below). The same question for all of $\mathbb Z$, which
Erdős and Graham called uninvestigated [ErGr80, p. 22], is a different
problem.

**Status.** No. The
[[problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia|written argument published by humanfia]]
rules out every two-set split. It covers both conventions on zero and
also excludes a finite part. The indices $i<j<k$ need not be equally
spaced. The arithmetic progression is in the values at those indices.

Davis, Entringer, Graham and Simmons, who posed the question, proved
that the positive integers cannot be permuted in this way and split
them into three sets that can [DEGS77].
LeSaulnier and Vijay remarked that a split into two such sets needs the
largest possible upper and lower densities of such a set to sum to at least
$1$, and conjectured values that fail this test [LV11]; Geneson's 2026
preprint states a construction that refutes the conjectured upper density
[Ge26]. Kasel's 2026 preprint states that the natural dyadic split fails
([[problems/additive_combinatorics/E0197/claims/2026_08_25_kasel|claim page]]).

**Source.** [erdosproblems.com/197](https://www.erdosproblems.com/197), as
saved on 2026-12-05: the problem page (source keys [ErGr79] and [ErGr80]; the
tag arithmetic progressions; the remark that the split is possible with three
sets; a formalized statement), its forum thread, whose one comment is
Kasel's of 26 August 2026, and its empty proof-claim tab. Bloom's catalog
labeled the problem OPEN, noting that it cannot be resolved with a finite
computation (the page as saved on 2026-09-05). Cite as: T. F. Bloom, Erdős
Problem #197, https://www.erdosproblems.com/197, accessed 2026-12-05.

**References.**

- [DEGS77] Davis, J. A., Entringer, R. C., Graham, R. L. and Simmons, G. J.,
  On permutations containing no long arithmetic progressions. Acta Arith. 34
  (1977/78), 81--90, DOI 10.4064/aa-34-1-81-90; Fact 3, p. 83; Concluding
  remarks 3 and 4, p. 89. Library home:
  [[../library/additive_combinatorics/davis_nd_permutations_containing_no_long_arithmetic_progressions/_index|davis_nd_permutations_containing_no_long_arithmetic_progressions]].
- [ErGr79] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory: van der Waerden's theorem and related topics.
  Enseign. Math. (2) 25 (1979), 325--344; p. 338. Library home:
  [[../library/additive_combinatorics/erdos_1979_old_new_problems_results_combinatorial_number/_index|erdos_1979_old_new_problems_results_combinatorial_number]].
- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique 28,
  Université de Genève, 1980; p. 22. Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [LV11] LeSaulnier, T. D. and Vijay, S., On permutations avoiding arithmetic
  progressions. Discrete Math. 311 (2011), 205--207, DOI
  10.1016/j.disc.2010.10.006; read as arXiv:1004.1740v1, Theorem 3, p. 3, and
  the closing paragraph, p. 4. Library home:
  [[../library/additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/_index|lesaulnier_2011_permutations_avoiding_arithmetic_progressions]];
  result page
  [[../library/additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3|Theorem 3]].
- [Ge19] Geneson, J., Forbidden arithmetic progressions in permutations of
  subsets of the integers. Discrete Math. 342 (2019), 1489--1491; read as
  arXiv:1803.06334v1, Proposition 11 and the remarks after it, p. 7. Library
  home:
  [[../library/additive_combinatorics/geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers/_index|geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers]];
  result page
  [[../library/additive_combinatorics/geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers/proposition_11|Proposition 11]].
- [Ad24] Adenwalla, S., Avoiding monotone arithmetic progressions in
  permutations of integers. Discrete Math. 347 (2024), 114183, DOI
  10.1016/j.disc.2024.114183; read as arXiv:2211.04451v7, Question 3, p. 15,
  and Question 6 with the remarks after it, p. 16. Library home:
  [[../library/additive_combinatorics/adenwalla_2022_avoiding_monotone_arithmetic_progressions_permutations_integers/_index|adenwalla_2022_avoiding_monotone_arithmetic_progressions_permutations_integers]].
- [Ge26] Geneson, J., Density bounds for permutations avoiding monotone
  arithmetic progressions. arXiv:2608.12604v1 (12 August 2026), a preprint;
  Theorem 1.1, p. 2, proved for the positive integers in Section 3,
  pp. 4--5. Library home:
  [[../library/additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/_index|geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions]];
  result page
  [[../library/additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1|Theorem 1.1]].
- [Ka26] Kasel, W., Structural rigidity in the Erdős–Graham two-set
  permutation problem. arXiv:2609.02939v1 (31 August 2026), a preprint;
  introduction, pp. 1--3; Theorem 16, p. 8; Theorems 21 and 22, p. 10;
  Remark 30, p. 14. Library home:
  [[../library/additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/_index|kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem]];
  result page
  [[../library/additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/theorem_21|Theorem 21]].
- [hf26] The GitHub account `humanfia`, the Lean 4 development
  [`erdos/erdos_197`](https://github.com/humanfia/math/tree/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197)
  of the repository `humanfia/math`, added on 3 December 2026; the theorem
  `erdos_197` in `Solution.lean`, line 8, and the
  [[../library/additive_combinatorics/humanfia_2026_erdos_197/_index|written proof and corrections]]
  in `reference/`.

**Formalization.** The formal-conjectures statement
[`Erdos197.erdos_197`](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b91bfbd0ab620215163e6c488bbb916d5/FormalConjectures/ErdosProblems/197.lean#L37),
read on 2026-12-05 at the file's last change, of 14 October 2026, states the
answer yes and is tagged `research open`: there are complementary sets
$A,B\subseteq\mathbb N$ with bijections $\mathbb N\to A$ and $\mathbb N\to B$
whose sequences have no monotone 3-term arithmetic progression. The `humanfia`
development states its negation, with the same definitions, as `erdos_197`
[hf26]; its proof has not been built or replayed here, and
[[problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia|the claim page]]
records the comparison of the two statements.

## Current assessment

**The question.** Can the positive integers be split into two sets, each of
which has a listing $a_1,a_2,\ldots$ with no indices $i<j<k$ such that
$a_i,a_j,a_k$ is an increasing or a decreasing arithmetic progression? One set
is not enough. Davis, Entringer, Graham and Simmons proved that every listing
of the positive integers contains an increasing 3-term progression [DEGS77,
Fact 3, p. 83]: if $a_i$ is the first term larger than $a_1$, then
$2a_i-a_1$ comes after $a_i$. Three sets are enough. They cut the positive
integers into consecutive intervals $A_k$, with $A_1=[1,100]$ and
$|A_{k+1}|=\lfloor\frac32|A_k|\rfloor$, listed each $A_k$ without 3-term
progressions, and joined the lists of the $A_k$ with $k$ in one residue class
modulo $3$ in increasing order, a construction they call easily checked
(Concluding remark 3, p. 89). They said that whether two sets suffice was not
known, and Erdős and Graham repeated the question as "a very annoying
question" [ErGr79, p. 338; ErGr80, p. 22].

**Why two sets fail.** In the
[[../library/additive_combinatorics/humanfia_2026_erdos_197/main_theorem|written proof]]
the key restriction is on the position of a midpoint. For three
equally spaced values in one part, the midpoint must occur before
both endpoints or after both. In particular, fix an entry $a$ and
take a sufficiently large entry $n$ of that part. If $2n-a$ belongs
to it too, then $2n-a$ must precede $n$.

The proof encodes the two orders by weighted ranks at growing scales.
A limit keeps both ordinary residues and additional phase coordinates.
The midpoint restriction forces each color to occupy a positive
proportion of every sufficiently wide interval at large scales, also
in fixed arithmetic progressions. When the ranks of both colors are
fixed by the ordinary residue on a wide band, a count of the positions
where the color can change contradicts these lower bounds.

A dilation-invariant average forces both color weights to have mean
one half almost everywhere over the ordinary residues. If neither
color has a common rank there, the resulting complementary half-arcs
violate the midpoint restriction. If just one does, the width of a
half-arc along a phase line must double under dilation while keeping
the same probability law. No positive finite width can do so.
The [[problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia|claim page]]
records the precise reading of §2 and the §4 error bounds.

**The density test.** Let $\alpha(3)$ and $\beta(3)$ be the suprema of the
upper and lower densities of sets of positive integers that have such a
listing, the quantities Davis, Entringer, Graham and Simmons asked for
(Concluding remark 4, p. 89). In a split into $A$ and $B$ the upper density
of $A$ and the lower density of $B$ sum to $1$, so a yes answer needs
$\alpha(3)+\beta(3)\ge1$. LeSaulnier and Vijay made this remark, proved
$\alpha(3)\ge\frac12$ and $\beta(3)\ge\frac14$ with one union of intervals
growing by a factor $3$, and conjectured both bounds sharp, which would answer
the question no
([[../library/additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3|LV11, Theorem 3 and p. 4]]).
Geneson extended their bounds to progressions $a,a+rd,a+(r+s)d$ with $r,s$
odd and noted the same consequence
([[../library/additive_combinatorics/geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers/proposition_11|Ge19, Proposition 11]]).
Geneson's 2026 preprint states $\alpha(3)\ge\frac23$, refuting the first
conjectured value
([[../library/additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1|Ge26, Theorem 1.1]]).
Its set is a union of blocks, each a run of upper parts of doubling intervals
$[L4^j+M,2L4^j]$ placed far enough apart that no 3-term progression meets two
blocks, listed block by block. With $\beta(3)\ge\frac14$ still the best lower
bound, the bounds give only $\alpha(3)+\beta(3)\ge\frac{11}{12}$, and no upper
bound below $1$ is known for either quantity ([LV11, p. 4]; [Ad24, Question
3, p. 15]; [Ge26, p. 2]), so the test decides nothing.

**The dyadic split.** The natural candidate puts the blocks $(2^{k-1},2^k]$
with $k$ even in one set $S_A$ and the rest in the other. Each set then
consists of doubling blocks, together with $1$ and $2$ for the second, and the
completion $2y-x$ of two values $x<y$ of one block, when it leaves the block
upward, lands in the other set. Each set has upper density $\frac23$ and lower
density $\frac13$ ([Ka26, p. 2]), so the dyadic split, if it worked, would
give $\alpha(3)\ge\frac23$ and $\beta(3)\ge\frac13$. Kasel's preprint states
that $S_A$ has no listing free of monotone 3-term progressions
([[../library/additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/theorem_21|Ka26, Theorem 21]]),
so the dyadic split does not answer the question yes. The proof reduces this
to showing that, for infinitely many $M=2^{2t-1}$, no order of the block
$(M,2M]$ without monotone 3-term progressions meets fifteen precedence
conditions forced by the values $15$ and $16$ (Theorem 16, p. 8), and proves
by hand that three of those conditions already cannot be met for any
$M\equiv0\pmod8$ with $M\ge16$ (Theorem 22, pp. 10--14). The paper says that
SAT solvers found the reduction and the three conditions but that the proof
rests on no solver verdict, and it records the problem as open (Remark 30,
p. 14). The result is recorded as a partial claim on
[[problems/additive_combinatorics/E0197/claims/2026_08_25_kasel|its claim page]].

**The integers.** For all of $\mathbb Z$, Adenwalla splits the integers into
three sets that can each be listed without monotone 3-term progressions and
notes the analogous density test [Ad24, p. 16]. This answers nothing about
the positive integers.

**Scope.** The negative answer does not determine the two density
suprema. The bounds cited here put $\alpha(3)$ in $[\frac23,1]$
and $\beta(3)$ in $[\frac14,1]$. The argument concerns the natural
numbers and makes no assertion about a two-set partition of $\mathbb Z$.

The status search of 2026-12-05 covered the erdosproblems.com problem page,
thread and proof-claim tab as saved that day (with the copies saved on
2026-09-04, 2026-09-05 and 2026-12-04), the erdosproblems.ai discussion record
of the problem (no claims or comments beyond this corpus's own claim pages),
arXiv searches and listings on permutations avoiding arithmetic progressions,
the citations of [LV11] in Semantic Scholar, two zbMATH Open searches, a
general web search,
the formal-conjectures file history, the community database
[teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/a3a50107c64d70acc03ff720250062c25a785cd0/data/problems.yaml#L3661)
(open, last updated 31 August 2025, at its version of 3 December 2026) and the
history of the `humanfia` repository (one commit on the development), and not
MathSciNet, Google Scholar, journals' contents pages or X; it found no work on
the question beyond those cited. Read depth: [DEGS77] Fact 3 and Concluding
remarks 3 and 4, [ErGr79, p. 338] and [ErGr80, p. 22] on the page images; the
statements of [LV11] Theorem 3, [Ge26] Theorem 1.1 and [Ka26] Theorems 16, 21
and 22 and Remark 30 checked clause by clause in the arXiv text layers, the
proofs for the density bounds of [LV11] and of [Ge26] on the positive
integers read through, the proof of [Ka26] Theorem 22 not read; the
`humanfia` Lean theorem statement read. The independent review on
22 December 2026 covers the opening and §§1–11 of the written proof,
the mathematical correction notes and the application to this question.
It excludes the Lean development.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/adenwalla_2022_avoiding_monotone_arithmetic_progressions_permutations_integers/_index|adenwalla_2022_avoiding_monotone_arithmetic_progressions_permutations_integers]]
- [[../library/additive_combinatorics/adenwalla_2023_generalisation_result_monotone_arithmetic_progressions_permutations/_index|adenwalla_2023_generalisation_result_monotone_arithmetic_progressions_permutations]]
- [[../library/additive_combinatorics/erdos_1979_old_new_problems_results_combinatorial_number/_index|erdos_1979_old_new_problems_results_combinatorial_number]]
- [[../library/additive_combinatorics/geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers/_index|geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers]]
- [[../library/additive_combinatorics/geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers/proposition_11|geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers / proposition_11]]
- [[../library/additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/_index|geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions]]
- [[../library/additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1|geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions / theorem_1_1]]
- [[../library/additive_combinatorics/humanfia_2026_erdos_197/_index|humanfia_2026_erdos_197]]
- [[../library/additive_combinatorics/humanfia_2026_erdos_197/main_theorem|humanfia_2026_erdos_197 / main_theorem]]
- [[../library/additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/_index|kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem]]
- [[../library/additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/theorem_21|kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem / theorem_21]]
- [[../library/additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/_index|lesaulnier_2011_permutations_avoiding_arithmetic_progressions]]
- [[../library/additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3|lesaulnier_2011_permutations_avoiding_arithmetic_progressions / theorem_3]]

<!-- END problem library links -->
