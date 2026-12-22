# Problem 1087

Frozen 2026-12-22 UTC at 03:47:28.
The subject is the written argument for the strict eventual bound and
the logarithmic limit, including Lemma 2.1, the grid lower bound and
Theorem 2. There are no native L-claim premises or computational inputs.
The review used `docs/verification.md` as `verification.md`.

## wiki/problems/distance_problems/E1087/_index.md

**Statement.** Let $f(n)$ be minimal such that every set of $n$ points in
$\mathbb{R}^2$ contains at most $f(n)$ many sets of four points which are
'degenerate' in the sense that some pair are the same distance apart. Estimate
$f(n)$ - in particular, is it true that $f(n)\leq n^{3+o(1)}$?

## wiki/problems/distance_problems/E1087/claims/2026_12_12_howe_et_al.md

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
claim $f(n)<n^{3+\varepsilon}$ for every $\varepsilon>0$ and all
$n\ge N(\varepsilon)$ in
[[problems/distance_problems/E1087/_index|Problem 1087]]. A four-point
subset counts once if its six lengths include a repetition, even between
two pairs sharing a vertex. No position restriction is imposed. The
authors claim $\log f(n)/\log n\to3$ and leave open whether
$f(n)\ll n^3\log n$.

## Local result statements

The following excerpts are from
`library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/`.
They are part of the subject. None is an assumed theorem.

### theorem_1.md

**Statement.** For $P\subset\mathbb R^2$ finite, count once each four-element
subset with fewer than six distinct distances. Equal lengths on two
different pairs with a common endpoint qualify. Let $f(n)$ be the maximum
count over all $n$-point sets. For every $\varepsilon>0$ the authors claim
there is $N(\varepsilon)$ such that

$$
f(n)<n^{3+\varepsilon}\quad(n\ge N(\varepsilon)),\qquad
\lim_{n\to\infty}\frac{\log f(n)}{\log n}=3.
$$

This answers the exponent question in
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]].

### lemma_2_1.md

**Statement.** For $n$ planar points let $M(n)$ maximize the number of
triples $(x,\{y,z\})$ of distinct points with $|x-y|=|x-z|$, and let
$f(n)$ maximize the number of four-element subsets with a repeated
distance, as in
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]].
For $n\ge4$ the paper states

$$
\frac{n-3}{12}M(n)\le f(n)\le (n-3)M(n)+n\big(2M(n)+n(n-1)\big).
$$

It also claims $M(n)\gg n^2\log n$ as $n\to\infty$.

### theorem_2.md

**Statement.** For $n$ distinct points in the Euclidean plane, count
$(x,\{y,z\})$ with three different points and $|x-y|=|x-z|$. The base
is unordered and the apex is marked, so an equilateral triangle contributes
three and a collinear triple with a midpoint contributes one. The maximum
$M(n)$ over such point sets is claimed to satisfy

$$
M(n)\ll_\varepsilon n^{2+\varepsilon}
\qquad\text{for every }\varepsilon>0.
$$

This is the triple estimate used in the paper's answer to
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]].

## Written proof

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*Repeated distances in planar four-point sets*, 12 December 2026,
[Ghuffy1/erdos-1087, paper/Proof.tex](https://github.com/Ghuffy1/erdos-1087/blob/f71c1c7f6772d55f3c9d67a0206aa3445d3d70fc/paper/Proof.tex)
and [paper/Proof.pdf](https://github.com/Ghuffy1/erdos-1087/blob/f71c1c7f6772d55f3c9d67a0206aa3445d3d70fc/paper/Proof.pdf)
at that revision.

`howe.tex` consists of the authors' TeX lines 8–25, 52–56, 58–72,
75–81, 90–94, 96–694 and 724–727. The reviewers read the text, including the
macros, definitions and both theorem statements (p. 1), the multiplicity
identity and parameter convention (p. 2), the written proofs through
the end of §10 (pp. 2–16) and reference [5]. The counting inequalities,
grid construction and deduction of Theorem 1 are on pp. 2–3. The
argument for Theorem 2 runs from §3 on p. 3 through §10 on p. 16.
The labels in the TeX refer to the following numbered statements.

| TeX label | Printed locator |
| --- | --- |
| thm:main, thm:wedges | Theorems 1 and 2, p. 1 |
| lem:count | Lemma 2.1, p. 2 |
| lem:overlap | Lemma 4.1, p. 6 |
| prop:tilt | Proposition 5.1, p. 7 |
| prop:small | Proposition 6.1, p. 9 |
| lem:variance | Lemma 8.1, p. 12 |
| lem:central | Lemma 9.1, p. 12 |

## External mathematical sources

The links identify editions accessed 2026-12-22 UTC. Short filenames
identify the readings supplied for review. This record gives their
locators and summarizes the results used.

- Reference [5] is OpenAI, *The weak pinned planar distance theorem*,
  23 September 2026, [paper.pdf at the cited revision](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf).
  `openai.pdf` is that PDF, also
  `library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/openai_2026_weak_pinned_planar_distance_theorem.pdf`.
  Theorem 1.1 on p. 2 concerns the frequency of ordered pairs of
  high multiplicity. Sections 3–7 (pp. 8–26) give the arithmetic
  partitions, complementary levels, variance, transport and limiting
  maps cited in the paper. The weighted assertions in §§4–10 of
  Howe et al. are part of the proof to examine.
- For the series evaluation in Lemma 2.1, see the NIST *Digital Library
  of Mathematical Functions*, [25.2.1](https://dlmf.nist.gov/25.2.E1)
  and [25.6.1](https://dlmf.nist.gov/25.6.E1), second value,
  `25.2.E1.tex` and `25.6.E1b.tex`. The series for $\Re s>1$
  specializes to $\zeta(2)=\pi^2/6$.
- For real closed fields in §3, see S. Kuhlmann, [Real Algebraic Geometry
  Lecture Notes, lecture 09](https://www.math.uni-konstanz.de/algebra/WS0910/Notes09.pdf),
  17 November 2009, Theorems 3.1 and 4.1 on p. 3, `kuhlmann-3.pdf`.
  A finite system of polynomial equations and inequalities over an
  ordered field has a solution in one real closed ordered extension
  exactly when it has one in another. The fields in question are the
  real numbers and the real algebraic numbers over $\mathbb Q$.
- For the product formula in §4, see J. S. Milne,
  [Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANTc.pdf),
  version 3.08, 19 July 2020. `milne.pdf` contains printed pp. 111–112
  and 137–138 (original PDF pages 113–114 and 139–140).
  Lemma 7.16(a) gives finiteness above each rational prime.
  Theorems 7.14, 7.15 and 8.8 give the places and product formula
  $\prod_v\|z\|_v=1$ for nonzero $z$ in a number field. Lemma 8.6
  specifies the normalized value for a finite separable extension of
  local fields. Compare the paper's degree weights, complex modulus
  and absolute values extending $|p|_p=1/p$.
- For interpolation in §7.1, see O. Tamuz et al.,
  [Graduate Real Analysis A Lecture Notes](https://www.tamuz.caltech.edu/teaching/ma110a/lecture_notes.pdf),
  Caltech, 2023, §5.3 by E. Ma and Z. Chen, Theorem 5.13 on p. 71,
  `tamuz-71.pdf`. Riesz–Thorin gives a geometric mean bound on operator
  norms at interpolated reciprocal exponents on sigma-finite measure
  spaces. The endpoint pairs for the finite probability space here
  are $(1,1)$ and $(p_0,p_0')$ in the paper's notation.
- For §10, see O. van Gaans, [Probability measures on metric spaces](https://pub.math.leidenuniv.nl/~gaansowvan/jancol1.pdf),
  Delft seminar notes, winter 2002–2003. `van-gaans.pdf` contains
  pp. 7, 9, 10 and 15. Theorem 3.2(d) gives the open-set inequality
  $\liminf_i\mu_i(U)\ge\mu(U)$ under weak convergence of Borel
  probabilities. Theorems 4.1 and 4.2 give the Prokhorov metric
  and its convergence criterion on separable metric spaces.
  Proposition 5.3 gives compactness for probability measures over a
  compact metric space. The spaces used include the Riemann sphere
  $S$ and $S^4\times\mathcal P(S)^2$.

Kuhlmann, Milne and van Gaans are references [9], [11] and [14] of
the OpenAI preprint. The DLMF and Caltech notes supply statements
for results used without a bibliographic citation.
