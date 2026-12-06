---
name: discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1
title: "Theorem 1 (p. 1): f(8) = 17 and f(n) = g(n) for every n >= 15"
desc: |
  Eight points of the plane, not all collinear and not all concyclic,
  determine at least 17 circles, a number some configuration attains, and
  n >= 15 such points determine at least 1 + C(n-1,2) - floor((n-1)/2), the
  count of n-1 points on a circle with its center.
created: 2026-12-05T22:05:47Z
updated: 2026-12-05T22:05:47Z
---

***

## Statement

Call a finite set $P$ of points of the plane admissible when its points are
neither all on one line nor all on one circle. A circle is determined by $P$
when it passes through at least three points of $P$; write $C(P)$ for the
number of distinct circles that $P$ determines, each counted once whatever the
number of points of $P$ on it, and for $n\ge4$ let

$$
f(n)=\min\{C(P):\ |P|=n,\ P\text{ admissible}\},\qquad
g(n)=1+\binom{n-1}{2}-\Bigl\lfloor\frac{n-1}{2}\Bigr\rfloor.
$$

**Theorem 1** (p. 1). $f(8)=17$, and $f(n)=g(n)$ for every $n\ge15$.

The upper bound $f(n)\le g(n)$ for every $n\ge4$ is display (1) (p. 1):
$n-1$ points on a circle $\Gamma$ in $\lfloor(n-1)/2\rfloor$ antipodal pairs,
with one point unmatched when $n$ is even, together with the center $O$ of
$\Gamma$, determine $\Gamma$ and one circle through $O$ for each nonantipodal
pair. Since $g(8)=19$, the value at $n=8$ lies below it.

**Source.** Stijn Cambie, Denis Paliy and Rafał Wrona, arXiv:2610.18918v1, as
identified on the
[[discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/_index|source card]];
statement p. 1, the case $n=8$ Section 2, pp. 3--4, the case $n\ge15$
Section 3, pp. 4--6.

**Read status.** Claims checked: the definitions of Section 1 and the theorem
were read clause by clause in v1, and the proofs of Sections 2 and 3 were read
through, not step by step; nothing here is independently reviewed. The Lean
formalization of the theorem in the formal-papers collection, described on the
source card, was not built or replayed here.

## Proof pointer

*The case $n=8$* (Section 2). Lemma 1 (p. 3): seven points of the plane with
no four collinear span at most six three-point lines, since pair counting
gives $t_2+3t_3=21$ and the Sylvester--Gallai theorem, which the paper proves
in a few lines, gives $t_2>0$; with six, every point outside the set lies on
at most one ordinary line and at most one three-point line. For an admissible
eight-point set $P$, a line or circle carrying $k\ge5$ points gives at least
$19$ circles by the carrier estimate (3),
$C\ge1+r\bigl(\binom{k}{2}-\lfloor k/2\rfloor\bigr)-\binom{r}{2}\lfloor k/2\rfloor$
with $r=8-k$. Otherwise every block, the set of points of $P$ on a line or
circle through at least three of them, has at most four points, and counting
triples gives $C=56-3b-L$, with $b$ the number of four-point blocks and $L$
the number of line blocks. Inverting the other seven points about $p\in P$
turns the four-point blocks through $p$ into three-point lines of a set with
no four collinear, so Lemma 1 gives $r_p\le6$ for the number $r_p$ of such
blocks, and $r_p+s_p\le8$ with $s_p$ the number of line blocks through $p$.
Summing, $4b\le48$ and $4b+3L\le64$, whence $C\ge17$ when $b\le11$, and
$C=20-L\ge17$ when $b=12$, since then $L\le3$. Sharpness (p. 4) is an explicit
set of eight points with coordinates in $\mathbb{Q}(\sqrt7)$, with six
collinear triples, eleven four-point circles and six three-point circles.

*The case $n\ge15$* (Section 3). Lemma 2 (p. 5): for a noncollinear set $Q$
of $m$ points, a point $o\notin Q$ and $j_\ell=|\ell\cap Q|$ on the lines
$\ell$ spanned by $Q$,

$$
\sum_{\ell\not\ni o}\frac{1}{j_\ell+1}\ \ge\ \frac{1}{12}\sum_{\ell}j_\ell-\frac{m}{9}+\frac{1}{2},
$$

from Melchior's inequality $\sum_j(3-j)t_j\ge3$ applied to $Q$ and to
$Q\cup\{o\}$. If a line or circle carries $k>n/2$ points of $P$, the carrier
estimate (8) and concavity in $k$ give $C(P)\ge g(n)$, the endpoint
$k=(n+1)/2$ needing $n\ge15$. Otherwise inversion about each $p\in P$ gives a
noncollinear set $Q_p$ of $m=n-1$ points with at most $n/2-1\le2m/3$ on any
line, and the lines of $Q_p$ avoiding $p$ that carry $j$ points are the
circles through $p$ that carry $j+1$, so $C(P)$ is the sum over $p$ of the
left side of Lemma 2. Langer's bound $\sum_j jt_j\ge\lceil m(m+3)/3\rceil$,
as stated in de Zeeuw's Theorem 1.1, then gives
$C(P)\ge\frac{n}{36}\bigl(3\lceil(n-1)(n+2)/3\rceil-4n+22\bigr)$, which is
$505/6>84=g(15)-1$ at $n=15$ and exceeds $g(n)$ for $n\ge16$.

## Dependencies

Melchior's inequality (E. Melchior, 1941) and Langer's incidence bound
(A. Langer, 2003, in the form of F. de Zeeuw's Theorem 1.1, arXiv:1802.08015),
both cited from the literature; the Sylvester--Gallai theorem, proved in the
paper; and inversion. No other result of the paper or of this library.

## Bears on

- [[../wiki/problems/discrete_geometry/E0506/_index|Problem 506]]: $f$ here
  is the problem's $f$ under its modified Statement; the theorem claims its
  value at $n=8$ and for every $n\ge15$, the range $n\ge394$ being already the
  corrected Elliott bound of Purdy and Smith. Recorded on
  [[../wiki/problems/discrete_geometry/E0506/claims/2026_10_12_cambie_paliy_wrona|Cambie, Paliy and Wrona's claim page]].
