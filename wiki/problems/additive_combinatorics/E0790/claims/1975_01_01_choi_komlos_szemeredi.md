---
name: problems/additive_combinatorics/E0790/claims/1975_01_01_choi_komlos_szemeredi
title: Choi, Komlós and Szemerédi's bounds on sum-free subsequences
desc: |
  Choi, Komlós and Szemerédi prove
  $(n\log n/\log\log n)^{1/2}\ll l(n)\ll n/\log n$. Their lower bound
  answers the first question affirmatively. The upper bound also has a Lean
  proof.
authors:
- S. L. G. Choi
- J. Komlós
- E. Szemerédi
status: accepted
claim: proved
scope: partial
evidence:
- refereed
- formalized
published: 1975
submitted: null
links:
- url: https://doi.org/10.1090/S0002-9947-1975-0376594-1
  kind: paper
- url: https://www.erdosproblems.com/790
  kind: discussion
- url: https://github.com/lefttosolve2/open-math-agents/pull/204382
  kind: formalization
- url: https://github.com/lefttosolve2/open-math-agents/blob/b30a2461d03f943f0c574537237cf39e61aa3a4e/proofs/Erdos790.erdos_790.variants.upper_bound.lean
  kind: formalization
  date: 2026-12-22
created: 2026-10-07T08:21:23Z
updated: 2026-12-22T04:57:53Z
---

***

**Claim.** Every sequence of $n$ distinct integers has a sum-free
subsequence, one in which no term is the sum of distinct other terms, of at
least $c\,(n\log n/\log\log n)^{1/2}$ terms, and some sequence of $n$
distinct integers has no sum-free subsequence of more than $Cn/\log n$
terms: in the notation of
[[problems/additive_combinatorics/E0790/_index|Problem 790]],

$$
\Bigl(\frac{n\log n}{\log\log n}\Bigr)^{1/2}\ll l(n)\ll\frac{n}{\log n}
$$

(the Theorem, display (1.1), printed p. 307). S. L. G. Choi, J. Komlós and E.
Szemerédi, *On sum-free subsequences*, Trans. Amer. Math. Soc. 212 (1975),
307--313, cited as [CKS75] on the problem page. Library home
[[../library/additive_combinatorics/choi_1975_sum_free_subsequences/_index|choi_1975_sum_free_subsequences]];
result page
[[../library/additive_combinatorics/choi_1975_sum_free_subsequences/theorem|Theorem]].
The paper's $f(n)$ is erdosproblems.com's $l(n)$, and its sum-free condition is
the problem's. The lower bound answers the first displayed question:
$l(n)n^{-1/2}$ tends to infinity. The upper bound shows that no subset of
linear size is guaranteed, which also answers item 1.22 b) of the 1999 booklet
in the negative, as Choi's paper in Proc. Amer. Math. Soc. 41 (December 1973)
had already done with $l(n)\ll n(\log\log n)^{-1/2}$. The upper bound is
witnessed by the explicit set $A_0\cup\dots\cup A_{s+1}$ with $A_i=2^i[t,2t)$
for $i\le s$, $A_{s+1}$ any $n-t(s+1)$ further integers, and $t=[n(\log
n/3)^{-1}]$, through a lemma on sequences with few distinct pairwise sums; the
lower bound extracts subsequences with monotone gaps and proves a proposition
by induction over blocks. The paper's closing remark expects that iterating
the lower-bound argument gives $n^{1/2+\epsilon}$ and finds it conceivable
that $l(n)>n^{1-\epsilon}$ for every $\epsilon>0$ and all large $n$.

**Covers.** Both 1975 bounds and the affirmative answer to the first
displayed question. The second question, whether $l(n)<n^{1-c}$ for
some $c>0$ and all large $n$, has a negative answer by
[[problems/additive_combinatorics/E0790/claims/2026_09_13_korsky|Korsky's stronger lower bound]].

**Depends on.** No page of this wiki. The upper bound's proof is
self-contained; the lower bound uses a theorem of Chvátal and Komlós on
monotone consecutive differences (the paper's reference [5], Theorem 4; Canad.
Math. Bull. 14 (1971), 151--157).

**Acceptance.** Refereed: the paper is the publisher's version of record in
Transactions of the American Mathematical Society, as its Crossref record gives
it. The volume carries no publication day, so this page is named by the first
day of its year. Thomas F. Bloom credited both bounds to the
authors in the erdosproblems.com commentary after a 30 October 2025
thread comment drew attention to the paper. The erdosproblems.com
label was OPEN through 6 October 2026. Only the upper bound also has
`formalized` evidence.

**Formalization.** On 21 December 2026 Left to Solve merged the
upper proof by `caa1982`. On 22 December Plasma AI rebuilt the
[[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790|upper bound in that day's revision]]
offline with Lean `v4.33.1`. Comparator accepted `OMA.E790.main`.
The [[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/replay_receipt|kernel replay]]
checked its entire proof from an empty environment. Its type and all
definitions in the statement matched. The only axioms were `propext`,
`Classical.choice` and `Quot.sound`.

**Read status.** Proof verified for the Lean upper bound. On
22 December 2026 a fresh GPT-6 reviewer
[[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/statement_fidelity/report|checked the statement]]
and a separate GPT-6 grader in a fresh context
[[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/statement_fidelity/grade|passed the review]].
Ordering a set of distinct integers preserves its admissible subsets.
Changing the logarithm from base two to base $e$ changes only the
implied constant. Claims checked for the paper's Theorem (1.1) on
p. 307. The stronger 2026 lower bound implies the lower estimate in
(1.1). The replay covered only the upper estimate in (1.1). The
paper's two written proofs were outside the check.
