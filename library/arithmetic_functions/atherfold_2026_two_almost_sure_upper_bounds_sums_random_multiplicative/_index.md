---
name: arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative
desc: |
  Unrefereed arXiv preprint proving almost sure upper bounds with exponent
  1/4 + epsilon on the iterated logarithm for the partial sums of the
  completely multiplicative Rademacher model and for the weighted sums of the
  squarefree one; it supersedes arXiv:2501.11076v4.
license: CC-BY-4.0
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/corollary_1|corollary_1]]: Atherfold's corollary that, with Gou and Xu's lower bound, the largest
values of the completely multiplicative Rademacher partial sums have
iterated-logarithm exponent exactly 1/4 almost surely.

[[arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1|theorem_1]]: Atherfold's almost sure upper bound sqrt(x)(log log x)^(1/4+epsilon) for
the partial sums of a random completely multiplicative sign function.

***

Christopher Atherfold, Two almost sure upper bounds for sums of random
multiplicative functions. arXiv preprint (2026). arXiv:2611.24847,
doi:10.48550/arXiv.2611.24847; v1 posted 18 November 2026, the only version
listed when read, with the comment "This supersedes 2501.11076v4, and
significantly improves and streamlines that paper. 26 pages". No journal
reference is listed. The arXiv record (https://arxiv.org/abs/2611.24847, read
2026-12-05) names the Creative Commons Attribution 4.0 license. The copy read
for this card is arXiv:2611.24847v1, 26 pages. No file of this source is held.

The paper writes $f$ for the Rademacher random multiplicative function
supported on squarefree integers and $g$ for the extended one, the signs at the
primes extended completely multiplicatively. Theorem 1 (p. 2) proves that for
every $\varepsilon>0$, almost surely
$\sum_{n\le x}g(n)\ll\sqrt x(\log\log x)^{1/4+\varepsilon}$; Theorem 2 (p. 3)
proves the same exponent for the weighted squarefree sums
$\sum_{n\le x}f(n)/\sqrt n$; Theorem 3 (p. 3) deduces from Harper's theorem
large values $(\log\log x)^{1/4}/V(x)$ of the weighted squarefree sums.
Corollary 1 (p. 3) combines Theorem 1 with the lower bound of Gou and Xu
(arXiv:2609.12940, Theorem 1.1) to determine the iterated-logarithm exponent
$1/4$ of the largest values of $|\sum_{n\le x}g(n)|$. The method follows Caich
and Durkan and Pearce-Crump, through an Azuma–Hoeffding inequality for
martingale differences (abstract). The introduction (p. 2) reports that
Atherfold, Gerspach and Hamdan (arXiv:2611.05492) found
$\mathbb E|\sum_{n\le x}g(n)|\asymp\sqrt x(\log\log x)^{3/4}$.

The earlier preprint is carded at
[[arithmetic_functions/atherfold_2025_almost_sure_bounds_weighted_sums_rademacher/_index|atherfold_2025_almost_sure_bounds_weighted_sums_rademacher]];
its arXiv record (read 2026-12-05) still lists v4 as current and carries no note
that it is superseded.

**Read status.** Claims checked for Theorems 1 to 3 and Corollary 1 (pp. 1--3,
on the text layer and the page image of p. 3), with the proofs of Theorem 3 and
Corollary 1 read through; the proof of Theorem 1 (Sections 2 onward) was not
read. Nothing here is independently reviewed.

**Results.**

- [[arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1|Theorem 1]]
  (p. 2): almost surely
  $\sum_{n\le x}g(n)\ll\sqrt x(\log\log x)^{1/4+\varepsilon}$.
- [[arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/corollary_1|Corollary 1]]
  (p. 3): almost surely
  $\limsup_{x\to\infty}\log(1+|\sum_{n\le x}g(n)|/\sqrt x)/\log\log\log x=1/4$.

**Bears on.** [[../wiki/problems/arithmetic_functions/E1144/_index|#1144]]:
Theorem 1 is the matching upper bound to the lower bound that answers the
question; it does not itself answer it.
