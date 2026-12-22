# Problem 672

Frozen on 22 December 2026 at 05:03:01 UTC. The subject includes
the complete argument and its application to the question.
No native L-claims are used.

## wiki/problems/diophantine_problems/E0672/_index.md

**Statement.** Can the product of an arithmetic progression of positive integers
$n,n+d,\ldots,n+(k-1)d$ of length $k\geq 4$ (with $(n,d)=1$) be a perfect power?

## wiki/problems/diophantine_problems/E0672/claims/2026_12_15_an.md

**Claim.** An Xiru, posting as dawncx0825, claims that for all coprime
positive integers $a,d$ and all integers $k\ge4$, $\ell\ge2$, $y\ge1$,

$$
\prod_{i=0}^{k-1}(a+id)\ne y^\ell.
$$

This is a negative answer to
[[problems/diophantine_problems/E0672/_index|Problem 672]] for every
length, with no bound on the common difference or exponent.

## Written proof

An Xiru (dawncx0825), *Perfect powers in products of consecutive terms
of a primitive arithmetic progression*,
[version 1](https://github.com/dawncx0825/JSP-000546/blob/f099e49fcb2d4271068bc8839af42cb9d3cdacbd/paper/main.pdf),
15 December 2026. `an.pdf` contains Theorem 1, its proof and numerical
instructions in §§1–4, pp. 1–4, and the bibliography on p. 5.
The claim takes the initial term and common difference to be positive.

The companion [rational checks](https://github.com/dawncx0825/JSP-000546/blob/f099e49fcb2d4271068bc8839af42cb9d3cdacbd/scripts/verify.py)
were supplied as `verify.py.txt` for static reading only. The review
requires independent checks of the numerical bounds.

## External premises

- Erdős and Selfridge, *The product of consecutive integers is never
  a power*, Illinois J. Math. 19 (1975), p. 292. `es.pdf` gives (1)
  and Theorem 1, the case $d=1$ for products of at least two terms.
- Győry, Hajdu and Pintér,
  [Compositio Math. 145 (2009)](https://doi.org/10.1112/S0010437X09004114),
  pp. 846–847. `gyory.pdf` gives the convention and Theorem 1.1 for
  $4\le k\le34$.
- Hirata-Kohno, Laishram, Shorey and Tijdeman,
  [An extension of a theorem of Euler](https://www.isid.ac.in/~shanta/PAPERS/Eulerextn.pdf),
  undated 29-page author copy retrieved 22 December 2026. `euler.pdf`
  gives p. 1, equation (1) and Theorem 1 for squares, $4\le k\le109$,
  and coprime initial term and step both at least two.
- Shorey and Tijdeman,
  [Prime factors of arithmetic progressions and binomial coefficients](https://pub.math.leidenuniv.nl/~tijdemanr/shoretij.pdf),
  author copy of the 2007 survey. `st.pdf` gives the introduction
  and §2.1, pp. 1 and 6. These state the Bertrand and Sylvester
  bounds and the greatest-prime-factor result [ST90b] used in §1.
- OpenAI, [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
  14 December 2026. `spectral.pdf` gives §2, pp. 7–14, and the relevant
  portion of §3.2, pp. 16–18. The review covers the statement and stability
  condition of Theorem 2.1 on p. 9, the pivot definitions and separation inequality
  in §§2.1–2.2, the first two layers in §2.3 including Lemma 2.4,
  and the scalar calculation (3.10). The specialization to $\mathbb Q$
  and the deductions in An §§2–4 are in scope.
