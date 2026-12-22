---
name: problems/unit_fractions/E0289
title: Problem 289
desc: |
  For every sufficiently large $k$, Cambie, Land and Tang construct $k$
  separated intervals of two to four integers with reciprocal sum one.
tags:
- Number theory
- Unit fractions
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:32:36Z
---

# Problem 289

[[problems/unit_fractions/_index|..]]

[[problems/unit_fractions/E0289/claims/_index|claims/]]: The 5 claim pages of Problem 289, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is it true that, for all sufficiently large $k$, there exist
finite intervals $I_1,\ldots,I_k\subset \mathbb{N}$, distinct, not overlapping
or adjacent, with $\lvert I_i\rvert \geq 2$ for $1\leq i\leq k$ such that

$$
1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}?
$$

**Formulation.** The erdosproblems.com wording, accessed 2026-09-17 (page last
edited 22 September 2025). An interval is a set of consecutive positive integers
$\{a,a+1,\ldots,b\}$, and $|I_i|\ge2$ means $b>a$; two intervals are adjacent
when their union is again an interval, so "distinct, not overlapping or
adjacent" asks for $k$ blocks separated by at least one integer. The question is
for all sufficiently large $k$. The monograph [ErGr80, p. 34] requires
length at least two and omits the separation condition. The Statement
includes it.

**Status.** Yes.
[[problems/unit_fractions/E0289/claims/2026_09_13_cambie_land_tang|Cambie, Land and Tang]]
prove the separated form [CLT26, Theorem 1]. They use intervals with
two, three or four elements. All intervals of size three or four come
from a single finite set independent of $k$.

**Source.** [erdosproblems.com/289](https://www.erdosproblems.com/289),
accessed 2026-09-17: the problem page (OPEN, marked as not resolvable by a
finite computation; source key [ErGr80]; last edited 22 September 2025), its
four-comment discussion thread (9 August 2025 to 18 December 2025) and its
proof-claim tab with two full-proof claims (4 and 7 September 2026); the tab
later listed a third claim (26 September 2026) and comments under the claims.
erdosproblems.com thanks Vjekoslav Kovač. Cite as: T. F. Bloom, Erdős Problem
#289, https://www.erdosproblems.com/289, accessed 2026-09-17.

**References.**

- [CLT26] S. Cambie, J. Land and Y. Tang,
  [[../library/unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/_index|Separated intervals with reciprocal sum one]],
  manuscript in [Zenodo release v2.0-clt-certificate](https://doi.org/10.5281/zenodo.22731916),
  13 September 2026, Theorem 1, p. 1.
- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results
  in combinatorial number theory. Monographies de L'Enseignement
  Mathématique 28, Université de Genève (1980), p. 34 (erdosproblems.com gives
  no page number). Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [Hah78] Hahn, L.-S., Problem E2689. Amer. Math. Monthly 85 (1978),
  p. 47 (the monograph's [Hah (78)]). Not held in the library; the
  problem's text is reprinted at the head of the solution [Mon79], p. 224.
- [Mon79] Montgomery, P., Solution to Problem E2689. Amer. Math. Monthly
  86 (1979), no. 3, 224 (the monograph's [Mon (79)]; DOI 10.2307/2321534;
  erdosproblems.com credits the solution to Hickerson and Montgomery). The
  reprinted problem, the two sets and the note on Hickerson are on
  p. 224. Library home:
  [[../library/unit_fractions/montgomery_1979_solution_problem_e2689_egyptian_fractions/_index|montgomery_1979_solution_problem_e2689_egyptian_fractions]].
- The
  [[../library/additive_combinatorics/erdos_1979_old_new_problems_results_combinatorial_number/_index|1979 advance chapter]]
  of the monograph (library card) is the van der Waerden chapter and
  contains no unit-fraction passage; the passage is in the 1980 monograph.

**Formalization.** The file
[`ErdosProblems/289.lean`](https://github.com/google-deepmind/formal-conjectures/blob/cbee53b0ccb3bacf2d9e9b2bf2eea493a373b22c/FormalConjectures/ErdosProblems/289.lean)
of formal-conjectures at the linked commit (main on 2026-09-17) declares
`erdos_289 : answer(sorry) ↔ (∀ᶠ k : ℕ in atTop, ∃ I : Fin k → ℕ × ℕ, (∀ i, (I
i).1 < (I i).2) ∧ (∀ i j, i ≠ j → (I i).2 + 1 < (I j).1 ∨ (I j).2 + 1 < (I
i).1) ∧ ∑ i, ∑ n ∈ .Icc (I i).1 (I i).2, (n⁻¹ : ℚ) = 1)` under `category
research open`, with proof `sorry`; its docstring explains the non-adjacency
clause. This is the restricted form (the thread's comment of 18 December 2025
had asked for the change from the unrestricted one). The community database
(accessed 2026-09-17) records the statement as formalized since 31 August 2025
and no formal proof. A commit of 7 October 2026 (pull request 6781, opened 1
October 2026) changed the file's category to `research solved` with
`answer(True)` and added a `formal_proof` attribute pointing to
[[problems/unit_fractions/E0289/claims/2026_10_01_leap|LEAP's claimed Lean proof]]
in a fork. The docstring describes it as independent of the forum
solutions. The release containing [CLT26] lists separate formalizations
of Land's individual result and the joint theorem. The answer here
rests on the written joint proof.

## Current assessment

**The separated construction.** In
[[../library/unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/theorem_1|Theorem 1]]
the authors prescribe both the number of intervals and the fractional
part of the sum. They begin with a finite family of choices. Extending
certain pairs to triples adjusts the sum without changing the count.
At each subsequent prime power they add only pairs of consecutive
integers. Some pairs adjust the residue and others extend the range
of counts. The ranges overlap and their right endpoints tend to
infinity. At every sufficiently large count the construction can
therefore realize residue zero while keeping the sum strictly between
zero and two. This forces the sum to be one. A missing integer between
successive blocks gives exactly the separation required here.

**The question (erdosproblems.com formulation, accessed 2026-09-17).** The
catalog labeled the problem OPEN up to 6 October 2026. The commentary says that
the monograph posed the question without requiring the intervals to be distinct,
non-overlapping and non-adjacent, that Kovač's comment gives a short argument
for that unrestricted form, and that the restriction was most likely intended
and omitted by oversight; as an example for the integer $2$ rather than $1$ it
gives $2=\sum_{i=1}^5\sum_{n\in I_i}1/n$ with $I_1=[2,7]$, $I_2=[9,10]$,
$I_3=[17,18]$, $I_4=[34,35]$ and $I_5=[84,85]$, from Hickerson and
Montgomery's solution of Hahn's Monthly problem E2689. The thread
(four comments): 9 August 2025, a comment relating the problem to
[[problems/unit_fractions/E0288/_index|Problem 288]] as its dual; 29 August
2025, a comment noting the monograph's observation that the intervals of a
solution cannot all coincide; 22 September 2025, Kovač's argument for the
unrestricted formulation and their doubt about the intended reading (below); 18
December 2025, Kovač's request that the Lean statement adopt the
non-overlapping, non-adjacent form. The community
database (accessed 2026-09-17) records open, formalized statement, no OEIS
entry, no formal proof.

**Origin.** Printed p. 34 of the 1980 monograph, with $\sum_{a,b}=\sum_{i=0}^{b-a}1/(a+i)$:
"Perhaps for each $k$, $\sum_{i=1}^k\sum_{a_i,b_i}$ can be an integer only
finitely often. It seems likely that for large $k$, we can always write
$1=\sum_{i=1}^k\sum_{a_i,b_i}$ with $b_i>a_i$ (e.g., see [Hah (78)]). An
example [Mon (79)] of such a representation for $2$ is given by taking the
denominators $\{2,3,4,5,6,7,9,10,17,18,34,35,84,85\}$." The bibliography
(printed pp. 116 and 118) resolves the keys to
Hahn's Problem E2689 (Monthly 85 (1978), p. 47) and Montgomery's solution
(Monthly 86 (1979), 224). The monograph asks only for $k$ blocks of length
at least two; erdosproblems.com's separation conditions are a strengthening it
explains in its commentary. The preceding sentence, that the sum of $k$
blocks "can be an integer only finitely often" for each $k$, is the
$k$-interval form of [[problems/unit_fractions/E0288/_index|Problem 288]].

**The unrestricted variant (erdosproblems.com commentary; not the problem).**
Kovač's comment of 22 September 2025 gives an affirmative argument for the
formulation in which intervals may repeat or overlap: a lemma splits a multiset
supported on four consecutive integers with multiplicities $m_1,\ldots,m_4$
satisfying $m_2\ge m_1$, $m_3\ge m_4$ and $m_1+m_4\ge\max\{m_2,m_3\}$ into any
number between $\max\{m_2,m_3\}$ and $m_1+m_4$ of intervals of length at least
$2$ (the comment writes the count as $m_1+m_4-u$ for
$0\le u\le m_1+m_4-\max\{m_2,m_3\}$); four multisets of this kind whose
reciprocal sums total $1$ are built from four large primes by the Chinese
remainder theorem, and the adjustable counts cover every large $k$. The
erdosproblems.com commentary adopts this argument and thanks its author; the
argument is not independently checked, and it says nothing about the restricted
question, for which Kovač's comment says they have no approach.

**The example for $2$.** The
five separated intervals $[2,7]$, $[9,10]$, $[17,18]$, $[34,35]$, $[84,85]$
of erdosproblems.com and the fourteen denominators of the monograph are the same
set, its reciprocals sum to exactly $2$ (exact rational arithmetic),
and the intervals are pairwise non-adjacent. So the restricted form of the
question has an instance for the integer $2$ with $k=5$; it says nothing
about $1$ or about all large $k$. The solution itself is
[[../library/unit_fractions/montgomery_1979_solution_problem_e2689_egyptian_fractions/solution_p224|Monthly 86 (1979), p. 224]].
Hahn's problem, reprinted at the
head of the solution, asks for a nonempty finite set $S$ of positive
integers in which every $n\in S$ has $n-1$ or $n+1$ in $S$ and whose
reciprocals sum to an integer; that is the separated-block condition of
the erdosproblems.com formulation with the number of blocks free, and any
integer is allowed, as Kovač's comment reports. The solution is Montgomery's and
gives two sets with reciprocal sum $2$: the fourteen denominators above,
and $\{1,2,7,8,13,14,39,40,76,77,285,286\}$, six blocks of length two
(both sums recomputed). A note on the page says that the second
example printed, the fourteen-denominator set erdosproblems.com quotes, was also
found by Hickerson; this is why erdosproblems.com credits the example to
Hickerson and Montgomery and why Kovač's comment names Montgomery as its finder
with Hickerson as an independent one, while the monograph credits the solution
as a whole. No derivation of the sets is printed.
Hahn's original proposal (Monthly 85 (1978), p. 47) is not held in the
library; its text is known as reprinted with the solution.

**Other results claimed.** Before the joint release,
[[problems/unit_fractions/E0289/claims/2026_09_04_land|Johan Land]]
and [[problems/unit_fractions/E0289/claims/2026_09_07_tang|Yuren Tang]]
posted individual claims on 4 and 7 September 2026 respectively.
Tang reports completing the manuscript in mid-August. Both claim that
sizes two and three alone suffice. Land also requires all denominators
to lie in $[1,20k]$. The joint paper credits GPT-6 with simplifying
these two arguments. Its theorem allows size four and supplies no
$20k$ bound. On 26 September
[[problems/unit_fractions/E0289/claims/2026_09_26_budden|David Budden with PingYou]]
claimed a result for every positive rational with intervals of size
two or three and prescribed lower bounds on placement and separation.

**Small counts.** The sum of the reciprocals of two or more
consecutive integers is never an integer (the monograph, p. 33, citing
Theisinger, Kürschák and Erdős), so $k\ge2$ is forced. The two-interval
integrality question is [[problems/unit_fractions/E0288/_index|Problem 288]].
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]
- [[../library/unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/_index|cambie_2026_separated_intervals_with_reciprocal_sum_one]]
- [[../library/unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/theorem_1|cambie_2026_separated_intervals_with_reciprocal_sum_one / theorem_1]]
- [[../library/unit_fractions/montgomery_1979_solution_problem_e2689_egyptian_fractions/_index|montgomery_1979_solution_problem_e2689_egyptian_fractions]]
- [[../library/unit_fractions/montgomery_1979_solution_problem_e2689_egyptian_fractions/solution_p224|montgomery_1979_solution_problem_e2689_egyptian_fractions / solution_p224]]

<!-- END problem library links -->
