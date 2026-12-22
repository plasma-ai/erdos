---
name: problems/additive_combinatorics/E0788
title: Problem 788
desc: |
  Wang proved that Choi's interval function satisfies $f(n)=n^{1/2+o(1)}$
  by constructing a set of sums that meets the distinct-pair sums of
  every sufficiently large subset of the interval.
tags:
- Additive combinatorics
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 788

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0788/claims/_index|claims/]]: The 3 claim pages of Problem 788, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(n)$ be maximal such that if $B\subset (2n,4n)\cap
\mathbb{N}$ there exists some $C\subset (n,2n)\cap \mathbb{N}$ such that
$c_1+c_2\not\in B$ for all $c_1\neq c_2\in C$ and $\lvert C\rvert+\lvert B\rvert
\geq f(n)$.

Estimate $f(n)$. In particular is it true that $f(n)\leq n^{1/2+o(1)}$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-18 (page last
edited 26 January 2026). Equivalently $f(n)$ is the minimum over
$B\subset(2n,4n)\cap\mathbb N$ of $|B|$ plus the largest size of a
$B$-admissible $C\subset(n,2n)\cap\mathbb N$ (a set whose sums of two
distinct elements avoid $B$), which is how Erdős states Choi's problem in
1973 ("$f(n)=\min_B(|C|+|B|)$", printed p. 130) and how the sources cited
below define it. Baltz, Schoen and Srivastav use the half-open intervals
$[2n,4n)$ and $[n,2n)$ and Erdős and erdosproblems.com the open ones; the
conventions differ by at most one element in each interval and the asymptotic
statements are unaffected. The erdosproblems.com source key is [Er73].

**Status.** Yes.
[[problems/additive_combinatorics/E0788/claims/2026_07_19_wang|Shouqiao Wang]]
proved that for some absolute $c,K>0$ and every sufficiently large $n$,

$$
c\sqrt{n\log n}\le f(n)\le
n^{1/2+K(\log\log n/\log n)^{1/3}}.
$$

Thus $f(n)=n^{1/2+o(1)}$. The bounds determine the exponent but leave
the finer order of growth open.

**Source.** [erdosproblems.com/788](https://www.erdosproblems.com/788),
accessed 2026-09-18. The page then carried the label OPEN and a last
edit date of 26 January 2026. It gave the source key [Er73] and cited
[Ch71], [BSS00], [AlPh25] and two thread contributors. It thanked four
contributors and displayed "Formalised statement? No" and the OEIS
indicator "Possible". Its discussion thread had fourteen comments
(24 August 2025 to 22 January 2026) and its proof-claim tab had one
full claim (19 July 2026). T. F. Bloom, Erdős Problem #788,
https://www.erdosproblems.com/788, accessed 2026-09-18.

**References.**

- [Er73] Erdős, P., Problems and results on combinatorial number theory. A
  survey of combinatorial theory (Proc. Internat. Sympos., Colorado State
  Univ., Fort Collins, Colo., 1971), North-Holland (1973), 117--138;
  Section 9, Choi's problem, printed p. 130. Library home:
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]];
  result page
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/section_9|Section 9]].
- [Ch71] Choi, S. L. G., On a combinatorial problem in number theory. Proc.
  London Math. Soc. (3) 23 (1971), no. 4, 629--642, DOI
  10.1112/plms/s3-23.4.629 (Crossref record accessed 2026-09-18). Not held;
  its bound $f(n)=O(n^{3/4})$ and its conjecture are quoted from [Er73] and
  [BSS00], p. 172.
- [BSS00] Baltz, A., Schoen, T. and Srivastav, A., Probabilistic
  construction of small strongly sum-free sets via large Sidon sets.
  Colloq. Math. 86 (2000), no. 2, 171--176, DOI 10.4064/cm-86-2-171-176
  (Crossref record accessed 2026-09-18; received 4 May 1999, revised 1
  December 1999). Theorem 2, printed p. 173; the greedy lower bound and
  Choi's bounds, p. 172.
  Library home:
  [[../library/additive_combinatorics/baltz_2000_probabilistic_construction_small_strongly_sum_free/_index|baltz_2000_probabilistic_construction_small_strongly_sum_free]];
  result page
  [[../library/additive_combinatorics/baltz_2000_probabilistic_construction_small_strongly_sum_free/theorem_2|Theorem 2]].
- [AlPh25] Alon, N. and Pham, H. T., Random Cayley graphs and random
  sumsets. arXiv:2509.02561v1 (2 September 2025; 19 pages; the only
  version on 2026-09-18; no journal record). Theorem 4 (the independence
  number) and Theorem 5 (Green's non-sumset function, a different
  function also written $f(n)$), p. 3; Conjecture 2, p. 2. Library home:
  [[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/_index|alon_2025_random_cayley_graphs_random_sumsets]];
  result page
  [[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/theorem_4|Theorem 4]].
- [Wa26] Wang, S., A Proposed Solution to Erdős Problem 788. Manuscript,
  15 pages, in the author's public repository (`788/paper.pdf`, PDF
  metadata dated 22 July 2026, at the repository's head commit of 2 August
  2026, to which the claim page's links are pinned). Library home:
  [[../library/additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/_index|wang_2026_proposed_solution_erdos_problem_788]];
  result page
  [[../library/additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/theorem_1_1|Theorem 1.1]].

**Formalization.** Wang posted a
[Lean development](https://github.com/ShouqiaoW/erdos/tree/d28713ac8245ca86a686b8c67370a8d19d81b242/788/lean)
for both inequalities and the upper-bound question. The result above
rests on the written proof. The formal-conjectures collection had no
file for Problem 788 on 7 October 2026.

## Current assessment

For each $B$, join two distinct integers in $(n,2n)$ if their sum
belongs to $B$. The largest admissible $C$ is a maximum independent
set in this graph $G_B$. Thus

$$
f(n)=\min_B\bigl(|B|+\alpha(G_B)\bigr).
$$

**Lower bound.** Write $N=n-1$ and $b=|B|$. Each sum gives a matching,
so the maximum degree is at most $b$. The three sums on a triangle
determine its vertices. Hence there are at most $\binom b3$ triangles.
After removing at most half the vertices, each remaining neighborhood
spans at most $b^3/N$ edges. For $N^{1/4}\le b<\sqrt{N\log N}$ the
coloring theorem of Alon, Krivelevich and Sudakov gives an independent
set of size $\gg(N/b)\log N$. Adding $b$ gives the desired bound.
For smaller $b$ a greedy coloring suffices, and for larger $b$ the
sums alone suffice.

**Upper bound.** In
[[../library/additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/theorem_1_1|Theorem 1.1]],
Wang constructs one set of forbidden sums for each sufficiently large
$n$. Over $\mathbb F_p^{2r}$ the forbidden sums form a union of kernels
of surjective linear maps to $\mathbb F_p^r$, with $p$ odd. Under
each map an admissible set misses at least one member of every pair
$z,-z$ with $z\ne0$. Wang chooses the maps so that every sufficiently
large set has a nearly uniform image distribution under some map.
Missing almost half the possible values contradicts this property.

Writing vectors as base-$p$ integers introduces at most $2^{2r}$
ordinary sums per forbidden vector sum. Restricting to the first $N$
integers and translating back preserves all required edges. Wang
balances the cost of the maps and the carries to obtain the displayed
exponent for every sufficiently large length.

## Earlier results

**The origin.** [Er73], printed p. 130: "In Choi's paper the following
interesting problem is raised: A set $C$ of natural numbers is said to be
admissible relative to a set of natural numbers $B$ if the sum of two distinct
elements of $C$ is always outside $B$. Let $B$ be any set of integers in
$(2n,4n)$ and let $C$ be a maximal admissible subset of $(n,2n)$ relative to
$B$. Put $f(n)=\min_B(|C|+|B|)$. Choi conjectures
$f(n)<n^{\frac12+\varepsilon}$, but can only show $f(n)<cn^{\frac34}$. Choi's
conjecture perhaps could be proved by probabilistic arguments, but I have not
succeeded in this." The passage proves nothing, and [Ch71] itself is not held.
[BSS00], p. 172, restates the problem in the same words with half-open intervals
and adds: "For an upper bound Choi proved that $f(n)=O(n^{3/4})$ and conjectured
$f(n)=O(n^{1/2+\varepsilon})$."

**Earlier lower bounds.** [BSS00], p. 172:
"It is easy to see that $f(n)\ge\sqrt n$:
Given $|S|<\sqrt n$ one can construct an admissible set $A$ by successively
selecting $a_i\in[n,2n)\setminus D_i$, where $D_1:=\emptyset$ and
$D_{i+1}:=-a_i+S$", each step removing at most $|S|$ elements, so the
procedure runs at least $n/|S|>\sqrt n$ times (the argument is complete as
printed). The erdosproblems.com commentary credits Adenwalla with
a construction in the thread (24 August 2025) giving $f(n)\gg n^{1/2}$. For
$B=\{b_1<\dots<b_t\}\subset(2n,4n)$ with $b_0=2n$ and $b_{t+1}=4n$ some gap
$b_{i+1}-b_i$ is at least $2n/(t+1)$, and $C=(b_i/2,b_{i+1}/2)\cap\mathbb N$
is admissible, giving $|B|+|C|\ge t+n/(t+1)-1\ge2\sqrt n-2$; recorded as
erdosproblems.com's account and not independently reviewed.

**Earlier upper bounds.**
[[../library/additive_combinatorics/baltz_2000_probabilistic_construction_small_strongly_sum_free/theorem_2|Theorem 2]]
of [BSS00], printed p. 173: "$f(n)=O(n^{2/3}\ln^{2/3}n)$", by a random
$S\subseteq[2n,4n)$ of density $((\ln^2n)/n)^{1/3}$ against the Sidon subsets of
size $r=\lceil2(n\ln n)^{1/3}\rceil$ of $[n,2n)$, with the
Komlós--Sulyok--Szemerédi theorem (Lemma 1) that every finite set of positive
integers contains a Sidon set of size $\gg|A|^{1/2}$; the one-page proof is not
reviewed in this corpus. This is the best refereed bound found.
The erdosproblems.com commentary credits Hunter with a sketch of
the bound $n^{2/3+o(1)}$ in the thread on 24 August 2025. The same
reduction gives $n^{3/5+o(1)}$ using
[[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/theorem_4|Theorem 4]]
of [AlPh25], p. 3: "Let $G$ be an abelian group of size $n$ and let $p\le1/2$.
Then the independence number of the random Cayley graph $G(p)$ and the random
Cayley sum graph $G^+(p)$ is at most $\tilde O(p^{-3/2})$ whp", the first
improvement in the exponent over the first author's $O(p^{-2}(\log n)^2)$
(Theorem 1), derived from the paper's key structural covering result (Theorem
6); the paper's Conjecture 2 is $\tilde O(p^{-1})$. Balancing $|B|\approx pn$
against $p^{-3/2}$ gives $p\approx n^{-2/5}$ and $n^{3/5+o(1)}$, as
erdosproblems.com's author explains in the thread. The paper does not mention
this problem; its Theorem 5, "$f(n)\le \tilde O(n^{3/5})$", concerns Green's
function, the largest $f(n)$ such that every subset of $\mathbb Z_n$ of size
more than $n-f(n)$ is a sumset $A+A$, which is a different function that happens
to share the letter and the exponent. The reduction itself is a thread argument
adopted by the erdosproblems.com commentary; no paper states it, and it is
quoted here as erdosproblems.com's account. [AlPh25] is a preprint with one
version and no journal record (Crossref bibliographic query, 2026-09-18); four
2026 preprints cite it (Semantic Scholar), none a review. Theorems 1, 4 and 5
and Conjecture 2 are stated from the paper; no proof is reviewed in this corpus.

The earlier estimates of
[[problems/additive_combinatorics/E0788/claims/1971_12_01_choi|Choi]]
and
[[problems/additive_combinatorics/E0788/claims/2000_01_01_baltz_schoen_srivastav|Baltz, Schoen and Srivastav]]
and the random Cayley graph argument are independent of Wang's proof.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/_index|alon_2025_random_cayley_graphs_random_sumsets]]
- [[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/conjecture_2|alon_2025_random_cayley_graphs_random_sumsets / conjecture_2]]
- [[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/theorem_4|alon_2025_random_cayley_graphs_random_sumsets / theorem_4]]
- [[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/theorem_5|alon_2025_random_cayley_graphs_random_sumsets / theorem_5]]
- [[../library/additive_combinatorics/alon_2025_random_cayley_graphs_random_sumsets/theorem_6|alon_2025_random_cayley_graphs_random_sumsets / theorem_6]]
- [[../library/additive_combinatorics/baltz_2000_probabilistic_construction_small_strongly_sum_free/_index|baltz_2000_probabilistic_construction_small_strongly_sum_free]]
- [[../library/additive_combinatorics/baltz_2000_probabilistic_construction_small_strongly_sum_free/theorem_2|baltz_2000_probabilistic_construction_small_strongly_sum_free / theorem_2]]
- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]]
- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/section_9|erdos_1973_problems_results_combinatorial_number_theory / section_9]]
- [[../library/additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/_index|wang_2026_proposed_solution_erdos_problem_788]]
- [[../library/additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/theorem_1_1|wang_2026_proposed_solution_erdos_problem_788 / theorem_1_1]]

<!-- END problem library links -->
