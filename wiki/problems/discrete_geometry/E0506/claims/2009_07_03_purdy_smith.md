---
name: problems/discrete_geometry/E0506/claims/2009_07_03_purdy_smith
title: The corrected Elliott bound, sharp for n at least 394
desc: |
  Purdy and Smith correct Elliott's 1967 theorem. For $n>393$, $n$ points not
  all on one circle or line determine at least
  $1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$ circles, and the bound is attained,
  leaving only finitely many $n$ outside their range.
authors:
- George B. Purdy
- Justin W. Smith
status: accepted
claim: decidable
scope: partial
evidence:
- refereed
published: 2009-07-03
submitted: null
links:
- url: https://doi.org/10.1007/s00454-010-9270-3
  kind: paper
- url: https://arxiv.org/abs/0907.0724
  kind: preprint
  date: 2009-07-03
- url: https://www.erdosproblems.com/506
  kind: discussion
created: 2026-10-07T05:51:48Z
updated: 2026-12-22T05:14:03Z
---

***

**Claim.** George B. Purdy and Justin W. Smith, *Lines, circles, planes and
spheres*, Discrete Comput. Geom. 44 (2010), no. 4, 860–882; posted as
arXiv:0907.0724 on 3 July 2009; carded at
[[../library/discrete_geometry/purdy_2009_lines_circles_planes_spheres/_index|purdy_2009_lines_circles_planes_spheres]].
Write $f(n)$ for the least number of circles determined by $n$ points of
the plane that do not all lie on one circle or one line, a circle being
determined when it passes through at least three of the points. Elliott's
1967 theorem
([[problems/discrete_geometry/E0506/claims/1967_03_01_elliott|its claim page]])
asserted $f(n)\ge\binom{n-1}{2}$ for $n>393$. Section 2.1 of the paper
observes that this is wrong: $n-1$ points on a circle and one point $p$ off
it, placed so that $p$ lies on $\lfloor(n-1)/2\rfloor$ lines through two of
the circle points, determine only

$$
1+\binom{n-1}{2}-\Bigl\lfloor\frac{n-1}{2}\Bigr\rfloor
$$

circles, and asserts that Elliott's proof can easily be modified to give
exactly this lower bound for the same range $n\ge394$. Neither Purdy and
Smith nor the other sources cited here print the modification.
The circle-and-point configuration attains the bound. The paper
records that Bálintová and Bálint had printed the corrected bound
in 1994 without explanation
([[problems/discrete_geometry/E0506/claims/1994_09_01_balintova_balint|their claim page]]),
which the authors and Elliott had taken for a misprint, and that Segre's
eight-point counterexample to Elliott's bound, the projection of a cube, had
not revealed the general construction. The same section proves a further
bound, Corollary 2.6, for sets with at most $n-k$ points on any line or
circle, which is not part of this claim.

**Covers.** The value of $f(n)$ for every $n\ge394$ in the modified
Statement of [[problems/discrete_geometry/E0506/_index|Problem 506]].
The finite range $4\le n\le393$ lies outside this result.
[[problems/discrete_geometry/E0506/claims/2026_08_20_wrona|Wrona's theorem]]
covers all $n\ge4$ under the same condition, with the same formula
from $n=9$ on.

**Depends on.** No page of this wiki.

**Acceptance.** The result is refereed, since Discrete and Computational
Geometry published the paper. Its Section 2.1 asserts the modification of
Elliott's argument without printing it. The refereed text therefore vouches for
the counterexample and for that assertion. Thomas Bloom, the erdosproblems.com
curator, labeled the problem DECIDABLE. The curator credits Purdy and Smith with
observing the error in Elliott's proof and the corrected bound, best possible
for all $n>393$ (problem page last edited 1 February 2026). The label DECIDABLE
does not settle the problem, so the curator's credit is context and not
acceptance evidence.
