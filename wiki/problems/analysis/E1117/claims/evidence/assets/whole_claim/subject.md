# Problem 1117

Frozen 2026-12-22 at 04:21:45 UTC. The contract was
`docs/verification.md`. There were no native claim premises.
Line numbers identify the source pages at the time of extraction.
The first excerpt from a claim page supplied the assertion only.

## wiki/problems/analysis/E1117/_index.md (lines 25–40)

**Statement.** Let $f(z)$ be an entire function which is not a monomial. Let
$\nu(r)$ count the number of $z$ with $\lvert z\rvert=r$ such that $\lvert
f(z)\rvert=\max_{\lvert z\rvert=r}\lvert f(z)\rvert$. (This is a finite quantity
if $f$ is not a monomial.)

Is it possible for

$$
\limsup \nu(r)=\infty?
$$

Is it possible for

$$
\liminf \nu(r)=\infty?
$$

## wiki/problems/analysis/E1117/claims/1968_01_01_herzog_piranian.md (lines 29–33)

Herzog and Piranian answer the first question of
[[problems/analysis/E1117/_index|Problem 1117]] affirmatively: there is an
entire function $f$, not a monomial, for which the number $\nu(r)$ of points
on $|z|=r$ where $|f|$ attains its maximum modulus satisfies
$\limsup_{r\to\infty}\nu(r)=\infty$.

## wiki/problems/analysis/E1117/claims/2026_09_05_gu.md (lines 32–47)

**Claim.** Let $f$ be a nonzero entire function that is not a monomial, and
write

$$
f(z)=z^m\bigl(c_0+c_kz^k+O(z^{k+1})\bigr),\qquad m\ge0,\ k\ge1,\ c_0c_k\ne0,
$$

so that $k$ is the gap between the exponents of the first two nonzero terms.
Theorem 1.1 of the manuscript *A negative answer to a question of Erdős on
maximum modulus points* asserts that there is a countable set
$E\subset(0,\infty)$ with $\nu(r)\le2k$ for every $r\notin E$, where
$\nu(r)$ counts the points of $|z|=r$ at which $|f|$ attains its maximum
modulus as on [[problems/analysis/E1117/_index|Problem 1117]]. Hence
$\liminf_{r\to\infty}\nu(r)\le2k<\infty$: no non-monomial entire function
has $\nu(r)\to\infty$, which is a negative answer to the problem's second
question.

## Written subjects

Both limits are at positive infinity and concern distinct exact
maximizers on each circle of positive radius for one fixed nonzero
entire function. Constants and scalar multiples of nonnegative
integral powers count as monomials.

The short filenames in both reports denote the following reading
copies. The links identify the source editions. The reports specify
the actual reading depth for each theorem.

### First question

- `ps.pdf`. Leticia Pardo-Simón and David J. Sixsmith,
  [A finite-order answer to a problem of Erdős on maximum modulus points](https://arxiv.org/pdf/2607.09462v1),
  arXiv:2607.09462v1, 10 July 2026, 27 pages. The copy omits
  historical discussion on pp. 1–2. Equation (1.1) defines the
  maximum modulus set. Theorem 1.1 on p. 2 asserts the existence
  of an example of finite order in the Eremenko–Lyubich class
  $\mathcal B$. Only existence of a nonmonomial entire function
  with unbounded exact counts along escaping radii was at issue.
  The historical proof, attribution, interpolation and finite
  order are outside the review.
- The construction uses §§2 and 4, including Theorem 2.2, (2.3)
  on p. 3, Observation 2.3 on p. 4, Lemma 2.6 on p. 6,
  Corollary 4.6 on p. 25 and the conclusion on p. 26.
  Observation 3.1 and Proposition 3.3 supply shared comparisons.
  The general error bound in (2.3) fails. The review supplies the
  specialization and continuity for the domains used in §4.
- `rem.pdf`. Lasse Rempe-Gillen,
  [Hyperbolic entire functions with full hyperbolic dimension and approximation by Eremenko–Lyubich functions](https://arxiv.org/pdf/1106.3439v3),
  arXiv:1106.3439v3, 36 pages. The reading concerned Definition 1.6,
  Theorems 1.7 and 2.1, Proposition 3.1, Theorem 3.4 and the
  construction around Corollary 4.5 through Remark 4.6. It includes
  the symmetry and normalization of the Cauchy integral. Under the
  classical kernel theorem a fixed interior point and positive
  derivative identify kernel convergence with locally uniform
  convergence of the normalized maps. The review verifies the
  change from the end normalization separately.
- `ps20.pdf`. Pardo-Simón and Sixsmith,
  [Variations on a theme of Hardy concerning the maximum modulus](https://arxiv.org/pdf/1911.05408v2),
  arXiv:1911.05408v2, 16 pages. See (3.1), Theorem 5.1, (5.2),
  Observation 5.2 and the second crosscut claim following (5.3)
  in the proof of Theorem 1.3, p. 14. The review extends that
  proof to every required vertical cut of the strip. The Ahlfors,
  Beardon–Minda and Pommerenke originals were not supplied.

### Second question

- `gu.pdf`. Anonymous, [Zenodo 22548958 v6](https://doi.org/10.5281/zenodo.22548958),
  *A bound for the number of maximum modulus points*, 6 September
  2026. The [seven-page manuscript](https://zenodo.org/records/22548958/files/erdos-1117-maximum-modulus-points.pdf)
  has the title in the local claim. The selection omits historical
  discussion on p. 1 and the software and AI declarations on p. 7.
  Theorem 1.1 and footnote 1 are on p. 1. The proof uses §§2–5,
  in particular Lemma 3.1 on pp. 3–4, Lemma 4.1 and Proposition
  4.2 on p. 5 and the deduction on p. 6. The charge included
  continuation on each component, properness, the generic degree
  bound and countability of the exceptional radii. Remark 5.1 on
  sharpness was optional and is outside the verdict.
- `gross.pdf`. A. Eremenko, [Singularities of implicit functions](https://www.math.purdue.edu/~eremenko/dvi/gross2.pdf),
  4 April 2015, p. 1. The Iversen property attributed to Stoïlow
  supplies Lemma 2.1. The question about rays is separate.
  Stoïlow's 1936 original was not supplied.
- `brs.pdf`. W. Bergweiler, P. J. Rippon and G. M. Stallard,
  [Dynamics of meromorphic functions with direct or logarithmic singularities](https://arxiv.org/pdf/0704.2712v2),
  arXiv:0704.2712v2, pp. 3–5. See Definition 2.1, (2.3) and
  Theorem 2.1, (2.4), for direct-tract growth in Lemma 2.2.
- `ag.pdf`. J.-P. Demailly,
  [Complex Analytic and Differential Geometry](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf),
  21 June 2012, Chapter II, pp. 113–119. See (7.7), (7.9),
  (7.12), (8.1) and (8.8) for normal curves, normalization, finite
  maps and proper images. The review separately checks the covering
  and total degree argument.

The readings were assembled on 22 December 2026 UTC. Both main
papers carry [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The sources are identified here by their editions and mathematical
content. No reading copy is included.
