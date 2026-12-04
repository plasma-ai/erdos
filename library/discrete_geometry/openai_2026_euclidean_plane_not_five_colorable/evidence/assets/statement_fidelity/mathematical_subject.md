# Mathematical subject

Frozen 2026-12-04T05:14:07Z.

## wiki/problems/discrete_geometry/E0508/_index.md

**Statement.** What is the chromatic number of the plane? That is, what is the
smallest number of colours required to colour $\mathbb{R}^2$ such that no two
points of the same colour are distance $1$ apart?

## wiki/problems/discrete_geometry/E0508/claims/2026_09_23_openai.md

**Claim.** OpenAI, *The Euclidean plane is not five-colorable*, OpenAI Math
Release preprint, 23 September 2026, linked above at the pinned revision and
carded in the library
([[../library/discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/_index|card]]).
A proper $k$-coloring of the plane is a map $c:\mathbb R^2\to\{1,\dots,k\}$
with $c(x)\ne c(y)$ whenever $\|x-y\|=1$, with no restriction on the color
classes, and the chromatic number $\chi(\mathbb R^2)$ asked for by
[[problems/discrete_geometry/E0508/_index|Problem 508]] is the least $k$ for
which one exists. The paper's Theorem 1.1 states that the plane has no
proper five-coloring, even when arbitrary color classes are allowed, so that

$$
6\le\chi(\mathbb R^2)\le7.
$$

The upper bound is the classical seven-coloring by the hexagons of a
triangular lattice, which the paper writes out with every boundary point
assigned to an incident hexagon. The lower bound has two parts, both proved
in ZFC. Theorem 1.3, the transfer theorem, states that for every positive
integer $k$ a proper $k$-coloring exists exactly when a weak measurable
$k$-coloring exists: a Lebesgue measurable coloring whose same-color unit
pairs form a null set of the product of the plane with the unit circle
(Definition 1.2). Its forward direction restricts a proper coloring to the
plane of real algebraic numbers, averages its translates and rotations into
an invariant probability law on labelings, and applies a Haar rigidity
theorem for rotation-invariant measures on the character group of the
algebraic plane (Theorem 2.3) to discard the part of each label that
correlates with no continuous character, which keeps the zero unit-pair
correlations and yields measurable fields on the plane. Theorem 1.4 states
that no weak measurable five-coloring exists; its proof constructs the
connected interfaces between color regions that a planar-map argument would
assume and ends at a placement the Moser spindle forbids. The paper
contrasts this with the measurable problem, where Falconer's bound of five
for measurable classes does not by itself say anything about arbitrary
colorings. Corollary 1.5 gives a positive lower bound on the fraction of
monochromatic unit pairs in every five-coloring; its proof obtains from
Theorem 1.1 and the de Bruijn–Erdős compactness theorem a finite
unit-distance graph that is not five-colorable, which is existential and
not exhibited.

**Covers.** Bounds only, not the value. No coloring of the plane with at
most five colors, with arbitrary color classes, avoids two same-colored
points at distance $1$, so $\chi(\mathbb R^2)\ge6$, which raises the lower
bound from de Grey's five
([[problems/discrete_geometry/E0508/claims/2018_04_08_de_grey|claim page]]).
The hexagonal seven-coloring gives Isbell's classical bound
$\chi(\mathbb R^2)\le7$. The two bounds are separate theorems on two models
of the plane related by an isometry. Whether $\chi$ is six or seven is open.

## library/discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/theorem_1_1.md

## Statement

A proper $k$-coloring of the plane is a map $c:\mathbb R^2\to\{1,\ldots,k\}$
with $c(x)\ne c(y)$ whenever $\|x-y\|=1$; $\chi(\mathbb R^2)$ is the least
$k$ for which one exists, with no measurability, continuity or regularity
imposed on the color classes (p. 1). **Theorem 1.1** (p. 2). The plane has no
proper five-coloring, "even when arbitrary color classes are allowed", and
consequently

$$
6\le\chi(\mathbb R^2)\le7.
$$

The manuscript states that it works "throughout in ZFC" (p. 2) and that
the alternatives six and seven remain unresolved. The upper bound is the
classical hexagonal seven-coloring, reproved with boundary points included;
the new content is the lower bound.
