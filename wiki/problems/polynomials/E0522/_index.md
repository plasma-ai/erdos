---
name: problems/polynomials/E0522
title: Problem 522
desc: |
  For successive polynomials from one sequence of independent uniform signs,
  Chojecki proves that almost surely the closed unit disk contains
  $n/2+O_\omega(n^{399/400})$ roots counted with multiplicity.
tags:
- Analysis
- Polynomials
- Probability
status: claimed
claim: proved
erdosproblems_label: open (Lean)
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 522

[[problems/polynomials/_index|..]]

[[problems/polynomials/E0522/claims/_index|claims/]]: The 5 claim pages of Problem 522, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(z)=\sum_{0\leq k\leq n} \epsilon_k z^k$ be a random
polynomial, where $\epsilon_k\in \{-1,1\}$ independently uniformly at random for
$0\leq k\leq n$.

Is it true that, if $R_n$ is the number of roots of $f(z)$ in $\{ z\in
\mathbb{C} : \lvert z\rvert \leq 1\}$, then

$$
\frac{R_n}{n/2}\to 1
$$

almost surely?

**Status.** For partial sums of one sequence of independent uniform signs,
[[problems/polynomials/E0522/claims/2026_04_20_chojecki|Przemek Chojecki]]
proves the strong law in the revision posted on 27 April 2026.
Counting roots with multiplicity, including those on the unit circle,
he obtains $R_n=n/2+O_\omega(n^{399/400})$ almost surely. The question
specifies the law at each degree but leaves open how the coefficients
at different degrees are related. The proof uses the same first $n+1$
signs at degree $n$ and every higher degree.

The erdosproblems.com label was OPEN (LEAN) on 6 October 2026. The
community database recorded
[[problems/polynomials/E0522/claims/2026_09_25_kawada|Kawada's formalization]]
on 26 September (pull request 448 of teorth/erdosproblems), leaving
the informal status open pending human review. This was the sole claim
on the erdosproblems.com proof-claims tab.

**Source.** [erdosproblems.com/522](https://www.erdosproblems.com/522), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #522,
https://www.erdosproblems.com/522.

**References.**

- [EO56] Erdős, Paul and Offord, A. C., On the number of real roots of a random
  algebraic equation. Proc. London Math. Soc. (3) (1956), 139-160.
- [Er61] Erdős, Paul, Some unsolved problems. Magyar Tud. Akad. Mat. Kutató Int.
  Közl. (1961), 221-254.
- [Ha67] Hayman, W. K., Research problems in function theory. (1967), vii+56.
- [Ya21] Yakir, Oren, Approximately half of the roots of a random Littlewood
  polynomial are inside the disk. Studia Math. (2021), 227-240.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/fddbdb3641ce7350bf6bd3e862210bd121bd05d6/FormalConjectures/ErdosProblems/522.lean)
(pinned at the file's last change, 2026-09-29), where `erdos_522` and its
`{0,1}` variant have been tagged `research solved`
since 2026-09-28 (pull request 6608), linking Kitamura's Lean proof of both
statements and, since 2026-09-29, two revisions of Kawada's repository; the
formal-conjectures catalog links, it does not referee. The two developments are
recorded at their pinned revisions on the Kitamura and Kawada claim pages.
Nothing was built or fidelity-audited here.

## Current assessment

The erdosproblems.com discussion reads [Er61, p. 252] as asking separately
for almost-sure convergence and for convergence in probability. Yakir
[Ya21] proved the latter. In (V.2.2) Erdős counts roots of successive
partial sums of one series. He introduces $\epsilon_k=\pm1$ but also
uses $\epsilon_k(t)$ for the digits of a binary expansion. As for
Problem 521, the erdosproblems.com remarks note the ambiguity between
$\{-1,1\}$ and $\{0,1\}$. The statement above specifies $\{-1,1\}$.
The written review leaves the $\{0,1\}$ variant, other ways of
coupling the degrees and counts of distinct locations outside its scope.

**From sparse degrees to all degrees.** In
[[../library/polynomials/chojecki_2026_strong_law_roots_random_littlewood_polynomials/theorem_1_1|Theorem 1.1]],
Chojecki controls smooth angular averages by a Gaussian comparison
at degrees $m=j^4$. The exceptional probabilities are summable over
$j$. Sharing the signs on the first $m+1$ coefficients then gives a
deterministic estimate throughout $m\le n<(j+1)^4$. The logarithmic
moment bound of Nazarov, Nishry and Sodin, checked at statement depth,
controls the error from removing a smooth cutoff.

The resulting logarithmic means at radii $1-n^{-401/400}$, $1$ and
$(1-n^{-401/400})^{-1}$ give lower and upper bounds by Jensen's
formula. A root on the unit circle contributes to the right derivative
at log radius zero. This is why the reciprocal polynomial counts only
strictly interior roots in the upper bound. On one event of probability
one the relative error is $O_\omega(n^{-1/400})$ for all sufficiently
large degrees.

**Other routes.** Kwon and Zou use a fourth moment of logarithmic
integrals. Kawada's September preprint uses concentration along $j^8$
and Rouché's theorem between these degrees. The October arXiv version
uses logarithmic integrability for the radial law and a tail bound
from the argument principle for the question here. In Theorem 1.6
Kawada claims that $\lvert R_n-n/2\rvert>An^{3/4}\sqrt{\log(n+2)}$
has probability $O(n^{-3})$ for some constant $A$. Summing over
all degrees would give the strong law for any dependence between
degrees, including fresh independent signs at each degree.

The Lean developments of Kitamura and Snyder have no accompanying
manuscript. Kitamura's README gives an AI-generated proof outline.
Snyder's closing theorem uses a moment bound for radial cosine sums.
These four claims have no part in the review of Chojecki's proof.

**Search scope.** The October 2026 search covered the erdosproblems.com
problem page (last edited 6 December 2025), discussion thread (25 comments,
read 7 October) and proof-claims tab. It included the community database
entry of 26 September, the formal-conjectures file and two pull requests,
the GitHub repositories and notes linked from the thread, and the index
of the lean-proofs repository. In April 2026 Brayden Letwin announced
more general work and mentioned work by Marcus Michelen and Oren Yakir.
An arXiv author search found neither paper. A search for “Erdős” over
arXiv submissions from 25 September found Kawada's revised preprint.
No OpenAI release item named this problem. The search did not cover
MathSciNet, zbMATH or X. The independent written review of 22 December
2026 covers Chojecki's revision alone.

## Known Results

- [[../library/polynomials/yakir_2021_approximately_half_roots_random_littlewood_polynomial/theorem_1|Yakir]] [Ya21]
  counts $m$ coefficients in degree $m-1$. Theorem 1 puts the disk
  count within $m^{9/10}$ of $m/2$ with probability tending to one.
  Taking $m=n+1$ gives convergence in probability, the weaker question
  also recorded in Hayman's collection [Ha67]. For an open-disk count
  one can pass to the closed disk by subtracting the open-disk count
  of the reversed polynomial from $n$. The signs have the same law in
  reverse order at each fixed degree.
- [[problems/polynomials/E0522/claims/2026_04_20_chojecki|Chojecki 2026]]
  proves $R_n=n/2+O_\omega(n^{399/400})$ almost surely for the
  successive partial sums of one sign sequence.
- The erdosproblems.com remarks and discussion record no earlier result
  on the almost-sure question before April 2026.

### Other claims

- [[problems/polynomials/E0522/claims/2026_04_28_kwon_zou|Kwon–Zou 2026]]
  claim $R_n=n/2+O(n^{7/8+\delta})$ almost surely for every $\delta>0$.
- [[problems/polynomials/E0522/claims/2026_07_23_snyder|Snyder 2026]]
  is a Lean proof credited to Colin Snyder of Star Fleet Math, hosted
  on 23 July 2026.
- [[problems/polynomials/E0522/claims/2026_09_25_kawada|Kawada 2026]]
  claims the radial law $\nu_n(1+x/n)/n\to\frac12(1+\coth x-1/x)$
  uniformly on compact sets, with the continuous value at zero and
  count error $O(n/\log n)$ there. The preprint reports formalization
  in Lean, including results for Steinhaus, Gaussian and bounded
  symmetric coefficients. The revised arXiv version gives rate
  $O_A(n^{-1/34}(\log n)^{7/2})$ on each interval $\lvert x\rvert\le A$,
  uniform convergence on the whole line with no rate, and
  $\nu_n(1)=n/2+O(n^{3/4}\sqrt{\log n})$ for signs.
- [[problems/polynomials/E0522/claims/2026_09_25_kitamura|Kitamura 2026]]
  gives a Lean development also covering the $\{0,1\}$ reading.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/polynomials/chojecki_2026_strong_law_roots_random_littlewood_polynomials/_index|chojecki_2026_strong_law_roots_random_littlewood_polynomials]]
- [[../library/polynomials/chojecki_2026_strong_law_roots_random_littlewood_polynomials/theorem_1_1|chojecki_2026_strong_law_roots_random_littlewood_polynomials / theorem_1_1]]
- [[../library/polynomials/hayman_lingham_2018_research_problems_function_theory/_index|hayman_lingham_2018_research_problems_function_theory]]
- [[../library/polynomials/hayman_lingham_2018_research_problems_function_theory/problem_4_15|hayman_lingham_2018_research_problems_function_theory / problem_4_15]]
- [[../library/polynomials/yakir_2021_approximately_half_roots_random_littlewood_polynomial/_index|yakir_2021_approximately_half_roots_random_littlewood_polynomial]]
- [[../library/polynomials/yakir_2021_approximately_half_roots_random_littlewood_polynomial/lemma_1_3|yakir_2021_approximately_half_roots_random_littlewood_polynomial / lemma_1_3]]
- [[../library/polynomials/yakir_2021_approximately_half_roots_random_littlewood_polynomial/theorem_1|yakir_2021_approximately_half_roots_random_littlewood_polynomial / theorem_1]]

<!-- END problem library links -->
