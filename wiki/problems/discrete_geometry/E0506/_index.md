---
name: problems/discrete_geometry/E0506
title: Problem 506
desc: |
  Wrona gives the minimum number of circles determined by $n\ge4$
  points that are neither collinear nor concyclic. It is
  $1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$ except at $n=6,7,8$,
  where it is $8,11,17$ respectively.
tags:
- Geometry
status: claimed
claim: answered
erdosproblems_label: decidable
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 506

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0506/claims/_index|claims/]]: The 5 claim pages of Problem 506, one per claimant's result; the problem's standing derives from them.

***

**Statement.** What is the minimum number of circles determined by any $n$
points in $\mathbb{R}^2$, not all on a circle?

**Statement (modified).** What is the minimum number of circles determined by
any $n$ points in $\mathbb{R}^2$, not all on a circle or a line?

**Notes.** Read as Bloom's catalog words it, the question is degenerate: $n\ge3$
collinear points are not all on a circle and determine no circle, so the minimum
under the erdosproblems.com wording is $0$. Erdős's statement [Er61, p. 245] has
the same wording, and erdosproblems.com remarks that some nondegeneracy
condition is intended, either that the points are not all on one line or the
stronger one that no three are collinear. The modified Statement adds "or a
line" and nothing else. This is the condition of Elliott [El67], Purdy and Smith
[PuSm], Section 2.1, the formal-conjectures statement, Wrona's claim and
Cambie, Paliy and Wrona [CaPaWr26]. A set of fewer than three points
always lies on a circle, so even the original question starts at
$n=3$. The stronger reading forbids every collinear triple. Wrona's
repository claims $1+\binom{n-1}{2}$ for that variant for $n\ge4$,
except $20$ at $n=8$. At four points the distinction already matters.
Three on a line and one off it determine three circles, whereas four
nonconcyclic points with no three collinear determine four.

**Status.** For the modified question,
[[problems/discrete_geometry/E0506/claims/2026_08_20_wrona|Rafal Wrona]]
proved that the minimum is $3,5,8,11,17$ at $n=4,5,6,7,8$
respectively. For every $n\ge9$ it is

$$
1+\binom{n-1}{2}-\left\lfloor\frac{n-1}{2}\right\rfloor.
$$

Each minimum is attained. These are all eligible sizes. The intended
restriction on collinearity remains uncertain. At $n=4$ the literal
wording gives $0$, the modified question gives $3$ and the stronger
restriction suggested by Bloom's catalog gives $4$.

**Source.** [erdosproblems.com/506](https://www.erdosproblems.com/506), accessed
2026-09-04. Bloom's catalog labeled the problem DECIDABLE through
6 October 2026, reflecting the reduction to a finite check. The page
was last edited on 1 February 2026. T. F. Bloom, Erdős Problem #506,
https://www.erdosproblems.com/506.

**References.**

- [BaBa94] Bálintová, A. and Bálint, V., On the number of circles determined by
  $n$ points in the Euclidean plane. Acta Math. Hungar. 63 (1994), no. 3,
  283-289.
- [CaPaWr26] Cambie, S., Paliy, D. and Wrona, R., Short Proofs for the Minimum
  Number of Determined Circles. arXiv:2610.18918v1 (2026).
- [El67] Elliott, P. D. T. A., On the number of circles determined by $n$
  points. Acta Math. Acad. Sci. Hungar. 18 (1967), no. 1-2, 181-188.
- [Er61] Erdős, P., Some unsolved problems. Magyar Tud. Akad. Mat. Kutató Int.
  Közl. 6 (1961), 221-254.
- [Ju67] Jucovič, E., Beitrag zur kombinatorischen Inzidenzgeometrie. Acta
  Math. Acad. Sci. Hungar. 18 (1967), 255-259, doi:10.1007/BF02280283; as
  cited by [CaPaWr26], not held here.
- [PuSm] Purdy, G. B. and Smith, J. W., Lines, circles, planes and spheres.
  arXiv:0907.0724 (2009); Discrete Comput. Geom. 44 (2010), no. 4, 860-882,
  doi:10.1007/s00454-010-9270-3.
- [Wa26] Wang, L., Circles determined by planar point sets. arXiv:2608.19844v1,
  20 August 2026; as cited by [CaPaWr26], not read here.

**Formalization.** Wrona's
[[../library/discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/erdos_506|Lean theorem]]
`Erdos506.erdos_506` gives the least element of the set of attainable
circle counts for every $n\ge4$. The
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/83397bad317ac2cf180ffd418f791b8613d1a78f/FormalConjectures/ErdosProblems/506.lean)
at the revision of 7 October 2026 uses the same exclusions. It marks
the question open, lists the case $n>393$ and Segre's eight-point
observation as solved variants and supplies no proof. A separate
Google DeepMind formalization of
[[problems/discrete_geometry/E0506/claims/2026_10_12_cambie_paliy_wrona|Cambie, Paliy and Wrona's Theorem 1]]
concerns $n=8$ and $n\ge15$.

## Current assessment

The added exclusion of collinear sets removes the zero-circle example.
Write $f(n)$ for the minimum in the modified question. Each distinct
circle through at least three points counts once, however many triples
it contains. No set of at most three points qualifies. For $n\ge4$,
one point off a line containing the other $n-1$ points suffices for
eligibility.

The formula for large $n$ has a simple construction. Take the center
of a circle and $n-1$ points on it, arranged in antipodal pairs with
one point left over if necessary. Each pair except the antipodal
pairs determines a circle with the center. Two different such pairs
cannot give the same circle, since it would then share at least three
points with the outer circle. Including the outer circle gives

$$
g(n)=1+\binom{n-1}{2}-\left\lfloor\frac{n-1}{2}\right\rfloor.
$$

Wrona's
[[../library/discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/erdos_506|minimum theorem]]
shows that this construction is optimal for $n=4,5$ and every
$n\ge9$. At $n=6,7,8$ it gives $9,13,19$ circles. The respective
minima are smaller by $1,2,2$. Wrona describes the lower bound in
terms of the line or circle determined by each triple. Inversion
about a point converts the circles through it into lines, allowing
bounds on line incidences to enter the count. The argument treats
$n\ge15$ together, splits $n=14$ according to whether seven points
lie on one circle, and uses rigidity arguments and finite checks
for the smaller sizes.

The construction also explains the error in
[[problems/discrete_geometry/E0506/claims/1967_03_01_elliott|Elliott's 1967 bound]]
$f(n)\ge\binom{n-1}{2}$ for $n>393$.
[[problems/discrete_geometry/E0506/claims/2009_07_03_purdy_smith|Purdy and Smith]]
[PuSm, Section 2.1] described the counterexample and stated that
Elliott's proof could be modified to give $f(n)=g(n)$ in the same
range. They did not print the modification. Bálintová and Bálint
[BaBa94] had printed the corrected bound without explanation. Their
[[problems/discrete_geometry/E0506/claims/1994_09_01_balintova_balint|lower bound]]
$5n(n-1)/133$ for $n\ge4$ concerns circles through exactly three
points. Segre's projection of a cube gives fewer than
$\binom{7}{2}=21$ circles at eight points.

Cambie, Paliy and Wrona [CaPaWr26, p. 2] credit Jucovič [Ju67] with
the values for $4\le n\le6$ and the bound $f(7)\ge10$. Their
[[../library/discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1|Theorem 1]]
claims short proofs of $f(8)=17$ by inversion and a lemma on the
three-point lines of seven points, and of $f(n)=g(n)$ for $n\ge15$
by Melchior's inequality and Langer's incidence bound. They cite
Wrona, Liyan Wang [Wa26], Denis Paliy and P. White for $n=7$ and
$9\le n\le14$. They describe parallel investigations in the summer
of 2026 by Wrona, Wang, Cambie, Paliy and the forum user mzn and
credit Wrona's manuscript with related arguments.

Two earlier posts in the erdosproblems.com discussion give examples
at small sizes. On 11 June 2026 Yuriy Peysakhov reported that
$(\pm1,\pm1)$ and $(\pm2,\pm2)$, found with Citadel, determine
$18$ circles. On 18 August 2026 mzn reported the values $5,8,11,17$
at $n=5,6,7,8$ with explicit configurations and AI assistance. The
post describes an enumeration of systems of lines and circles for
$n=6,8$ and an additional geometric argument at $n=7$.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/_index|cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles]]
- [[../library/discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1|cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles / theorem_1]]
- [[../library/discrete_geometry/purdy_2009_lines_circles_planes_spheres/_index|purdy_2009_lines_circles_planes_spheres]]
- [[../library/discrete_geometry/purdy_2009_lines_circles_planes_spheres/corollary_2_6|purdy_2009_lines_circles_planes_spheres / corollary_2_6]]
- [[../library/discrete_geometry/purdy_2009_lines_circles_planes_spheres/remark_p8|purdy_2009_lines_circles_planes_spheres / remark_p8]]
- [[../library/discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/_index|wrona_2026_erdos_506_reviewer_artifact]]
- [[../library/discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/erdos_506|wrona_2026_erdos_506_reviewer_artifact / erdos_506]]

<!-- END problem library links -->
