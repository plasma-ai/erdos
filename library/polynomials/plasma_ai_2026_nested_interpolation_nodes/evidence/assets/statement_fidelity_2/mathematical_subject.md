# Mathematical subject

Frozen 2026-12-06T06:59:01Z.

## wiki/problems/polynomials/E1132/_index.md

**Statement.** For $x_1,\ldots,x_n\in [-1,1]$ let

$$
l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},
$$

which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$.

Let $x_1,x_2,\ldots\in [-1,1]$ be an infinite sequence, and let

$$
L_n(x) = \sum_{1\leq k\leq n}\lvert l_k(x)\rvert,
$$

where each $l_k(x)$ is defined above with respect to $x_1,\ldots,x_n$.

Must there exist $x\in (-1,1)$ such that

$$
L_n(x) >\frac{2}{\pi}\log n-O(1)
$$

for infinitely many $n$?

Is it true that

$$
\limsup_{n\to \infty}\frac{L_n(x)}{\log n}\geq \frac{2}{\pi}
$$

for almost all $x\in (-1,1)$?

**Formulation.** The Statement does not say whether the constant in the
$O(1)$ term may depend on $x$ or on the sequence, a gap Tao [Ta26b, Remark
1.12] notes. Erdős's sources read it as one absolute constant. The booklet
[Va99, 2.43] asks for the bound "with some absolute constant $c$", and
[Er67, p. 68] writes an unadorned $c$, as for the absolute constants
$c_1,\ldots,c_4$ of pp. 66-67. This page reads the first question so: is
there an absolute $c$ such that every sequence has a point $x\in(-1,1)$ with
$L_n(x)>\frac2\pi\log n-c$ for infinitely many $n$? Both sources pose the
question for an arbitrary triangular array, of which the Statement's single
sequence is a special case; for non-nested arrays Gu's companion note claims
the answer no.

## wiki/problems/polynomials/E1132/claims/2026_09_05_gu.md

**Claim.** Let $x_{1,n}<\cdots<x_{n,n}$ be any triangular array of distinct
nodes in $[-1,1]$, with rows that need not be nested, and let
$\lambda_n(x)=\sum_k\lvert\ell_{k,n}(x)\rvert$ be its Lebesgue function. The
$L_n$ of [[problems/polynomials/E1132/_index|Problem 1132]] is the Lebesgue
function of the nested rows $x_1,\ldots,x_n$ of one infinite sequence, a
special case of such an array. The write-up *Sharp pointwise bounds for
Lebesgue functions* (Zenodo; the link above is version 9 of 2026-09-07,
under the concept record 10.5281/zenodo.22322281, which lists its creator as
anonymous) states as Theorem 1 that, for every such array, (i) the set of
$x\in(-1,1)$ for which some finite constant $C(x)$ gives

$$
\lambda_n(x)>\frac2\pi\log n-C(x)
$$

for infinitely many $n$ is dense in $(-1,1)$, and (ii) for Lebesgue almost
every $x\in(-1,1)$,

$$
\limsup_{n\to\infty}\frac{\lambda_n(x)}{\log n}\ge\frac2\pi .
$$

Both parts apply to the Statement's setting, since a sequence is a special
array. Part (ii) is the second question of the problem as asked. Part (i)
answers the first question in the reading where the $O(1)$ term may depend on
the point $x$ and on the array; the write-up says so in its introduction, and
the notes of the forum submission say the same. The same record carries a
companion note by the claimant, *Nonuniform additive constants for Lebesgue
functions*, whose Theorem 1 concerns triangular arrays whose rows are not
nested, Erdős's question for every point group in [Er67]: for every $M>0$ there
is such an array with $\lambda_n(x)\le\frac2\pi\log n-M$ for all large $n$ at
every fixed $x\in(-1,1)$, the threshold depending on $x$, and the array can be
chosen so that for every finite $C$ the set of points where the bound with $C$
holds infinitely often is not dense. Its Section 4 builds row $n$ from the $n$
roots of a polynomial whose parameter changes along a sequence of thresholds, so
consecutive rows share no nodes and the construction is not a single sequence.
So, as claimed, the first question has the answer yes with a point-dependent
constant; for non-nested arrays no constant independent of the array can
serve; and for a single sequence, as the Statement poses the question, the
uniform reading is not settled by either document. The Statement does not fix
the dependence, a gap Tao [Ta26b] had already pointed out, and a comment on
the forum claim of 2026-09-05 objects that the claim answers only the weaker,
point-dependent variant and that the stronger one remains open. The claimant
posted the claim as a full one, treating the point-dependent reading as the
question. In the reading the problem page's Formulation records, it would
settle the second question only, so this page records it as partial. The proof
of (ii) is described as self-contained, through cancellation in positive
Cauchy transforms and a harmonic-measure identity; the proof of (i) applies
the local estimates of Tao's local Bernstein theory ([Ta26b], card
[[../library/polynomials/tao_2026_local_bernstein_theory_lower_bounds_lebesgue/_index|tao_2026_local_bernstein_theory_lower_bounds_lebesgue]])
with Riesz's differentiation formula, a Riesz energy bound and Baire's
theorem. The write-up places itself after Erdős's dense-set statement in his
Mathematica (Cluj) paper (erdosproblems.com's [Er67], p. 68; erdosproblems.com
credits the density to Bernstein [Be31]), Erdős's $O(1)$ bound for the maximum
of $L_n$ [Er61c], the almost-everywhere positive coefficient of Erdős and
Vértesi, and Tao's Corollary 1.11, which gives a dense set with any loss
$\omega(n)\to\infty$ in place of a constant.

**Covers.** The second question: $\limsup_n L_n(x)/\log n\ge2/\pi$ for
almost every $x\in(-1,1)$. It does not cover the first question as the
problem page's Formulation reads it, with one absolute constant; Theorem
1(i) gives only the variant whose constant depends on the point and the
sequence.
