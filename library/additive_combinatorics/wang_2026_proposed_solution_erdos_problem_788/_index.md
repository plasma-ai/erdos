---
name: additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788
desc: |
  Wang proves that the exponent of Choi's interval function is one
  half, with a quantitative upper bound and a lower bound of order
  $\sqrt{n\log n}$.
license: MIT
created: 2026-09-04T09:21:15Z
updated: 2026-12-22T15:45:14Z
---

# additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/theorem_1_1|theorem_1_1]]: Wang proves $f(n)\gg\sqrt{n\log n}$ and the upper bound
$f(n)\le n^{1/2+O((\log\log n/\log n)^{1/3})}$ for all sufficiently
large integers $n$.

***

Shouqiao Wang, *A Proposed Solution to Erdős Problem 788*,
[revision of 2 August 2026](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/788/paper.pdf).
The [held PDF](wang_2026_proposed_solution_erdos_problem_788.pdf)
is byte-identical to `788/paper.pdf` in that revision. It has 15 pages
and metadata dated 22 July 2026. Wang's
[submission](https://www.erdosproblems.com/forum/thread/788/proof-claims#proof-claim-89)
dates to 19 July 2026. The manuscript names Wang alone and credits
GPT-5 with finding the solution. The submission specifies GPT-5.6 Sol.

**Result.** For a set $B$ of integers in $(2n,4n)$, let $C$ be a
largest set of integers in $(n,2n)$ whose sums of distinct pairs
avoid $B$. The minimum $f(n)$ of $|B|+|C|$ over $B$ satisfies

$$
c\sqrt{n\log n}\le f(n)\le n^{1/2+K(\log\log n/\log n)^{1/3}}
$$

for absolute $c,K>0$ and every sufficiently large $n$.
[[additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/theorem_1_1|Theorem 1.1]]
therefore gives the exponent $1/2$ attributed to Choi by Wang.
The lower bound uses a coloring theorem for graphs with sparse
neighborhoods. For the upper bound Wang constructs a family of linear
maps, takes the union of their kernels and accounts for carries in
passing from vector sums to integer sums.

**Read status.** Proof verified for both written bounds and their
application to
[[../wiki/problems/additive_combinatorics/E0788/_index|Problem 788]].
The
[[../wiki/problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim/_index|graded review]]
of 22 December 2026 covers the full manuscript. The coloring theorems
were checked at statement depth. The reviewers did not read Choi's
paper or the textbooks cited as [9] and [10].

**Formalization.** The repository also contains the Lake project
`788/lean` on Lean and Mathlib 4.27.0. The root imports 43 modules.
`Erdos788/FinalTheorem.lean` states `erdos788 : MainTheorem`. The
definitions use open intervals and distinct summands. The
`erdos788-lean.yml` workflow checks for proof placeholders and builds
the project. GitHub listed one successful run at an earlier revision
on 23 July 2026. The README reports checks with AI assistance. The
16 files examined on 18 September were read as text only. No local
build or replay supports this entry.

**License.** The repository carries an MIT license, read on 2 October
2026. The manuscript has no separate notice on pp. 1–2 or 14–15.
The author does not specify whether the license covers the PDF.

Source: <https://github.com/ShouqiaoW/erdos/tree/main/788>.
