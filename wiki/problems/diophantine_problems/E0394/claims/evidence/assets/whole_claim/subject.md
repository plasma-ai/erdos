# Problem 394

Frozen 2026-12-22 04:58:19 UTC. No native L-claims are consumed.

## wiki/problems/diophantine_problems/E0394/_index.md

**Statement.** Let $t_k(n)$ denote the least $m$ such that

$$
n\mid m(m+1)(m+2)\cdots (m+k-1).
$$

Is it true that

$$
\sum_{n\leq x}t_2(n)\ll \frac{x^2}{(\log x)^c}
$$

for some $c>0$?

Is it true that, for $k\geq 2$,

$$
\sum_{n\leq x}t_{k+1}(n) =o\left(\sum_{n\leq x}t_k(n)\right)?
$$

## wiki/problems/diophantine_problems/E0394/claims/2026_12_12_koch.md

**Claim.** For $t_k(n)$ the least positive starting point in
[[problems/diophantine_problems/E0394/_index|Problem 394]], Koch claims

$$
S_k(x)=\sum_{n\le x}t_k(n)\asymp_k x^2(\log x)^{1/k-1}
$$

for every fixed integer $k\ge2$. At $k=2$ this gives the first bound with
$c=1/2$ and rules out any larger $c$. The ratio $S_{k+1}(x)/S_k(x)$ has
order $(\log x)^{-1/(k(k+1))}$, which tends to zero as required.

## Written proof

Bennet Luis Koch, [12 December 2026](https://doi.org/10.5281/zenodo.25129805),
Koch-394-source.zip, main.tex, supplied as koch.tex. The subject is
Theorem 1 for every fixed k ≥ 2 and both implications for the question.
Take positive starting points. The fourth moment and progression sieve
are proved in the manuscript. The supplementary examples are outside
the proof. No leading constant is requested.

[Villarino v3](https://arxiv.org/abs/math/0504289v3), mertens.pdf p. 4,
Theorems 3–4, states the reciprocal prime sum estimate. [Thorner and Zaman v3](https://arxiv.org/abs/1803.02823v3),
prime-counting.pdf p. 1, (1.1)–(1.2), supplies the unconditional
Chebotarev estimate. For the prime number theorem take the trivial
extension of the rationals. For a fixed extension the possible exceptional
term with a fixed exponent below 1 is absorbed for sufficiently large x.
Use the unconditional formula only.
The uniformity needed when the endpoints depend on the modulus
remains part of the proof.
