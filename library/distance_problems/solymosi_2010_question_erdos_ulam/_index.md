---
name: distance_problems/solymosi_2010_question_erdos_ulam
desc: |
  Shows lines and circles are the only irreducible real algebraic curves
  containing an infinite set of points with all pairwise distances rational.
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-12-22T15:45:14Z
---

# distance_problems/solymosi_2010_question_erdos_ulam

[[distance_problems/_index|..]]

[[distance_problems/solymosi_2010_question_erdos_ulam/corollary_2_3|corollary_2_3]]: Every infinite rational set with no three points on a line and no four on a
circle contains an infinite subset of which no algebraic curve of degree d
contains more than d(d+3)/2 points.

[[distance_problems/solymosi_2010_question_erdos_ulam/genus_p7|genus_p7]]: For a monic sextic $f$ with six distinct roots, the smooth projective
model of $y^2=f(t)$ has genus two.

[[distance_problems/solymosi_2010_question_erdos_ulam/theorem_2_1|theorem_2_1]]: Solymosi and de Zeeuw's main theorem: every planar point set with all
pairwise distances rational has only finitely many points on an algebraic
curve defined over the reals, unless the curve has a line or a circle as a
component.

[[distance_problems/solymosi_2010_question_erdos_ulam/theorem_2_2|theorem_2_2]]: Solymosi and de Zeeuw's theorem that a rational set with infinitely many
points on a line has at most 4 points off that line, and one with
infinitely many points on a circle has at most 3 points off that circle;
both numbers are attained.

[[distance_problems/solymosi_2010_question_erdos_ulam/theorem_faltings|theorem_faltings]]: A smooth projective geometrically integral curve of genus at least
two over a number field has finitely many points over that field.

***

Solymosi, Jozsef and de Zeeuw, Frank, On a question of Erdős and Ulam.
Discrete Comput. Geom. 43 (2010), no. 2, 393-401. DOI
10.1007/s00454-009-9179-x. The copy read for this card is the arXiv preprint
arXiv:0806.3095v2 (14 January 2009); its labels and pages are the ones cited
here.

A rational set is a planar point set all of whose pairwise distances are
rational, and Ulam asked in 1945 whether an everywhere dense rational set
exists (p. 1). Theorem 2.1 (p. 2) proves that a rational set meets a real
algebraic curve in only finitely many points unless the curve has a line or a
circle as a component, so no irreducible algebraic curve other than a line or
a circle contains an infinite rational set; the paper presents this as proving,
for algebraic curves, Erdős' conjecture that a set with a dense rational
subset should be very special (abstract). Theorem 2.2 (p. 2) treats the two
exceptional cases: a rational set with infinitely many points on a line has at
most 4 points off that line, and one with infinitely many points on a circle
has at most 3 points off that circle, which the paper says answers questions
of Guy (Problem D20) and of Pach (Section 5.11 of Brass, Moser and Pach); a
remark after the theorem notes that both bounds are attained, the line case by
a construction of Huff and the circle case from it by inversion. Corollary 2.3
(p. 2) restates Theorem 2.1 in terms of curve-general position: every infinite
rational set in general position (no 3 points on a line, no 4 on a circle)
contains an infinite subset no curve of degree d meets in more than d(d+3)/2
points. The proof applies Faltings' theorem: points of a rational set are
almost rational after a similarity (Lemma 3.4, p. 3), which settles curves of
genus at least 2; on curves of genus 1, and of genus 0 and degree at least 4,
they lift to points of an auxiliary space curve of genus at least 2; genus 0
curves of degree 2 or 3 are handled by inversion and by a hyperelliptic curve
of genus 3 (Section 3.7, pp. 4-6). For Erdős problem 212 on dense
rational-distance sets in the plane, the two theorems together imply (the
paper does not draw this out) that a dense rational set would meet every real
algebraic curve in only finitely many points; the paper does not settle the
problem.

Source: <https://arxiv.org/abs/0806.3095v2>. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:0806.3095), every other right
reserved.

**Bears on.** [[../wiki/problems/distance_problems/E0212/_index|#212]]:
Theorems 2.1 and 2.2 (p. 2) together show that a dense rational set, if one
exists, has only finitely many points on each real algebraic curve, lines and
circles included; this constrains a positive answer but does not settle the
problem, and the paper does not draw the consequence out.

**Results.** Labels and pages are those of arXiv:0806.3095v2.

- [[distance_problems/solymosi_2010_question_erdos_ulam/theorem_2_1|Theorem 2.1]]
  (p. 2): a rational set meets a real algebraic curve finitely often unless
  the curve has a line or circle component.
- [[distance_problems/solymosi_2010_question_erdos_ulam/theorem_2_2|Theorem 2.2]]
  (p. 2): a rational set with infinitely many points on a line or a circle has
  at most 4, resp. 3, points off it.
- [[distance_problems/solymosi_2010_question_erdos_ulam/corollary_2_3|Corollary 2.3]]
  (p. 2): an infinite rational set in general position has an infinite subset
  in curve-general position.

For [[../wiki/problems/diophantine_problems/E0782/_index|Problem 782]],
Kitamura uses two ingredients also stated in this paper. The
[[distance_problems/solymosi_2010_question_erdos_ulam/genus_p7|six-root criterion]]
(p. 7) gives genus two for each curve in his finite family, and
[[distance_problems/solymosi_2010_question_erdos_ulam/theorem_faltings|Faltings's theorem]]
(p. 2) gives finitely many rational points on each.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
