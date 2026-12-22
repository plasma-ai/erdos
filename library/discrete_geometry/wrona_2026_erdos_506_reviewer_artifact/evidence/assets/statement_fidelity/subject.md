# Mathematical subject for Problem 506

Packet frozen 2026-12-22T04:24:08Z.
The guide is docs/verification.md as read at that time.

Source repository rafalwronapl/erdos506-review-package-2026-08-16 at
f647646e77e48c10cf7928d5203214b520537506.
Project root formalization, solution module Erdos506.Canonical,
toolchain leanprover/lean4:v4.30.0. The comparison inputs are
evidence/assets/comparator/Challenge.lean and
evidence/assets/comparator/comparator.json relative to the source card.
The challenge contains proof placeholders.

Erdos506.erdos_506

Erdos506/Canonical.lean, lines 233–238.

## Definitions in the source project

- Erdos506/V4/Model.lean, lines 17
- Erdos506/Targets.lean, lines 16–17, 35–39
- Erdos506/Canonical.lean, lines 18–19

Source wiki/problems/discrete_geometry/E0506/_index.md lines 25–29

**Statement.** What is the minimum number of circles determined by any $n$
points in $\mathbb{R}^2$, not all on a circle?

**Statement (modified).** What is the minimum number of circles determined by
any $n$ points in $\mathbb{R}^2$, not all on a circle or a line?

Source wiki/problems/discrete_geometry/E0506/_index.md lines 31–37

**Notes.** Read as Bloom's catalog words it, the question is degenerate: $n\ge3$
collinear points are not all on a circle and determine no circle, so the minimum
under the erdosproblems.com wording is $0$. Erdős's statement [Er61, p. 245] has
the same wording, and erdosproblems.com remarks that some nondegeneracy
condition is intended, either that the points are not all on one line or the
stronger one that no three are collinear. The modified Statement adds "or a
line" and nothing else

Source wiki/problems/discrete_geometry/E0506/claims/2026_08_20_wrona.md lines 41–51

Write $f(n)$ for the least number of circles through
at least three of $n$ points of the plane that are neither all collinear nor
all concyclic. The claim is that

$$
f(4)=3,\quad f(5)=5,\quad f(6)=8,\quad f(7)=11,\quad f(8)=17,
\qquad\text{and}\qquad
f(n)=1+\binom{n-1}{2}-\Bigl\lfloor\frac{n-1}{2}\Bigr\rfloor\ \ (n\ge9),
$$

with explicit configurations attaining every value.

## Proposed result statement

library/discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/erdos_506.md

For every integer $n\ge4$, take the set of numbers of distinct circles
through at least three points of an $n$-point set in the real plane,
as the set varies over those neither collinear nor concyclic. Its
least element is $8$, $11$ or $17$ at $n=6,7,8$, respectively, and
$1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$ otherwise.
