# Problem 522

Frozen 2026-12-22 04:57:19 UTC. The subject is the written proof
of Theorem 1.1 and its application. No native L-claims are consumed.
Formal replay is outside scope.

## wiki/problems/polynomials/E0522/_index.md

**Statement.** Let $f(z)=\sum_{0\leq k\leq n} \epsilon_k z^k$ be a random
polynomial, where $\epsilon_k\in \{-1,1\}$ independently uniformly at random for
$0\leq k\leq n$.

Is it true that, if $R_n$ is the number of roots of $f(z)$ in $\{ z\in
\mathbb{C} : \lvert z\rvert \leq 1\}$, then

$$
\frac{R_n}{n/2}\to 1
$$

almost surely?

## wiki/problems/polynomials/E0522/claims/2026_04_20_chojecki.md

**Claim.** For independent uniform signs $\epsilon_k\in\{-1,1\}$ and $R_n$
the number of zeros of $P_n(z)=\sum_{k\le n}\epsilon_kz^k$ in the closed
unit disk, counted with multiplicity,

$$
R_n=\frac{n}{2}+O_\omega\bigl(n^{399/400}\bigr)
$$

almost surely, so $R_n/(n/2)\to1$ almost surely, which answers
[[problems/polynomials/E0522/_index|Problem 522]] in the affirmative.

## Written scope and premises

`chojecki.pdf` was Przemek Chojecki, *A strong law for the roots of
random Littlewood polynomials*,
[revision posted 27 April 2026](https://www.ulam.ai/research/erdos522-final.pdf),
all ten pages. The earlier 20 April version is outside scope.
Theorem 1.1 includes the stated exponent, one sequence of independent
signs shared across degrees, multiplicities and boundary roots.

`nns.pdf` was Fedor Nazarov, Alon Nishry and Mikhail Sodin,
*Log-integrability of Rademacher Fourier series, with applications
to random analytic functions*,
[arXiv:1301.0529v1](https://arxiv.org/abs/1301.0529v1),
3 January 2013, pp. 1–3. The review uses the definitions and
Corollary 1.2 at statement depth for Chojecki's Theorem 4.1.
For a Rademacher Fourier series of unit product $L^2$ norm on the
sign space times the normalized circle, the absolute moment of order
$p\ge1$ of the log modulus is at most $(Cp)^{6p}$ for an absolute $C$.

The Lindeberg estimate and integrated Jensen argument are in the
assigned proof. The first Borel–Cantelli implication uses summability
of the exceptional probabilities.
