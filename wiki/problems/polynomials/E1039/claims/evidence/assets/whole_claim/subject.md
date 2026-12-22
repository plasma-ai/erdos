# Problem 1039

Frozen on 22 December 2026 at 04:37:38 UTC. The contract was
`docs/verification.md`. The Statement and Claim extracts follow.
The argument has no native claim as a premise.

## wiki/problems/polynomials/E1039/_index.md

**Statement.** Let $f(z)=\prod_{i=1}^n(z-z_i)\in \mathbb{C}[z]$ with $\lvert
z_i\rvert \leq 1$ for all $i$. Let $\rho(f)$ be the radius of the largest disc
which is contained in $\{z: \lvert f(z)\rvert< 1\}$.

Determine the behaviour of $\rho(f)$. In particular, is it always true that
$\rho(f)\gg 1/n$?

## wiki/problems/polynomials/E1039/claims/2026_09_06_geng_qiu.md

**Claim.** Let $R_n$ be the infimum of $\rho(p)$ over monic polynomials
$p$ of degree $n$ with all zeros in the closed unit disk, where $\rho(p)$
is the inradius of $\{z:\lvert p(z)\rvert<1\}$ as in
[[problems/polynomials/E1039/_index|Problem 1039]]. Then

$$
nR_n\to\frac{\pi}{2},
$$

so $R_n=(\pi/2+o(1))/n$, with $p(z)=z^n-1$ supplying the matching upper
bound that Erdős, Herzog and Piranian noted.

## Written proof and premises

YuJian Geng and Dong Qiu, *From log 2 to π/2: the sharp asymptotic
inradius of polynomial lemniscates*,
[arXiv:2609.06461v1](https://arxiv.org/pdf/2609.06461v1),
6 September 2026. The supplied `geng-qiu.pdf` had 17 pages with
original numbering. It included the title, byline and §1 on p. 1,
pp. 2–15, the conclusion before Declarations on p. 16 and references
[1]–[8] on p. 17. The abstract, formal verification discussion on
p. 1, declarations, acknowledgments and formalizations were excluded.

- Theorem 1.1, p. 2, gives the sharp asymptotic for the infimum of
  the inradius with unrestricted centers. The application includes
  the lower bound of inverse-degree order in every positive degree.
- Section 2, pp. 2–5, includes the product proof. Proposition 2.3
  and Corollary 2.4 on p. 4 give (2.6) and the exact radius for
  disks centered at zeros.
- Sections 3–4, pp. 5–9, give the radial and reciprocal moment
  estimates (3.6), (3.7), (3.9) and control of the logarithm in (4.3).
- Section 5, pp. 10–12, gives the first limit, uniform strip bounds,
  reflection identity and Lemma 5.4 on transferring a fixed disk.
  Section 6, pp. 12–14, includes Theorem 6.2 and the strict margin
  in (6.7). Section 7, pp. 14–15, gives the uniform conclusion and
  the matching upper example. Page 16 specifies the order of limits.

The following six analytic statements were supplied at statement
depth. A nonnegative harmonic function in a disk of radius R
at distance r from its center is bounded above and below by its
central value times (R+r)/(R−r) and its reciprocal, respectively.
For a holomorphic function bounded by M on that disk the kth Taylor
coefficient is at most M/R^k in modulus. A zero of order at least m
at the center gives the bound M(r/R)^m by Schwarz. Locally bounded
holomorphic families admit subsequences converging uniformly on
compact sets to holomorphic limits. A holomorphic function on a
connected domain with zeros accumulating inside vanishes identically.
For a bounded holomorphic function on a vertical strip continuous
up to its edges, the supremum of the modulus on each vertical line
is bounded by the geometric interpolation of the edge suprema.
