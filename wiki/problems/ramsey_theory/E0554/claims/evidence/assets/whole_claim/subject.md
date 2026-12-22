# Problem 554

Frozen on 22 December 2026 at 05:00:27 UTC. The contract was
`docs/verification.md`. The filenames below name supplied
extracts and the page numbers refer to the original works.
No native claim is a premise.

## wiki/problems/ramsey_theory/E0554/_index.md

**Statement.** Let $R_k(G)$ denote the minimal $m$ such that if the edges of
$K_m$ are $k$-coloured then there is a monochromatic copy of $G$. Show that

$$
\lim_{k\to \infty}\frac{R_k(C_{2n+1})}{R_k(K_3)}=0
$$

for any $n\geq 2$.

**Formulation.** The erdosproblems.com wording of 2026-09-17 (page last edited 8
February 2026). $R_k(G)$ is the least forcing order and a $k$-coloring need not
use every color; $R_k(K_3)=R_k(C_3)$ is the $k$-color Ramsey number of the
triangle, written $R(3;k)$ on the page of
[[problems/ramsey_theory/E0183/_index|Problem 183]]. The question fixes
$n\ge2$ and lets the number of colors grow; the regime of fixed $k$ and
growing cycle length is a different question, settled by Jenssen and Skokan.
Erdős and Graham's 1975 paper writes $r(C_{2n+1};k)$ with the same convention;
Erdős's 1981 survey writes $r(C_{2n+1},k)$ for the largest order that admits a
good coloring, one less, which does not affect the ratio.

## wiki/problems/ramsey_theory/E0554/claims/2026_09_20_mills.md

**Claim.** C. Lando Mills claims that for every fixed integer $n\ge1$,
the ratio $R_k(C_{2n+1})/R_k(K_3)$ is at most $(2n+1)(2/3.199)^k$ for
all sufficiently large $k$ and hence tends to zero. This includes every
$n\ge2$ in [[problems/ramsey_theory/E0554/_index|Problem 554]].

## Written proof

C. Lando Mills, *The Multicolour Ratio $R_k(C_{2n+1})/R_k(K_3)$
Vanishes*, [Zenodo v2](https://doi.org/10.5281/zenodo.22883486),
deposited 21 September 2026, manuscript dated 11 August 2026.
`mills.pdf` contains §§1–2, pp. 1–2, and the bibliography on p. 3.
Examine Theorem 2.1, Corollary 2.2 and the application to the stated
problem. Keep the scope of the source and the scope of the question
distinct.

## External premises

- The numerator estimate invoked in §1 is
  $R_k(C_{2n+1})\le(2n+1)2^k$ for fixed $n$ and sufficiently large $k$.
  Mills cites Bondy and Erdős. Use `bondy.pdf`, §4, p. 53 of
  [Ramsey numbers for cycles in graphs](https://doi.org/10.1016/S0095-8956(73)80005-X),
  J. Combin. Theory Ser. B 14 (1973), pp. 46–54.
- The denominator estimate invoked in §1 is $R_k(K_3)\ge c^k$ for
  some $c>3.199$ and all sufficiently large $k$. The accompanying
  statement for this premise is Ageron et al.,
  [arXiv:2112.03175v2](https://arxiv.org/abs/2112.03175v2),
  4 April 2022, p. 7, Corollary 2.9 and its proof, in `ageron.pdf`.
  Its $S(n)$ is the largest $N$ for which $[1,N]$ can be partitioned
  into $n$ sum-free classes, and $R_n(3)$ is the multicolor triangle
  Ramsey number. This source is supplied separately from Mills's
  bibliography.
