# Problem 727, two fixed values only

Frozen 2026-12-22 06:20:45 UTC. The review contract was
`docs/verification.md`.

## wiki/problems/factorials_binomials/E0727/_index.md

**Statement.** Let $k\geq 2$. Does

$$
(n+k)!^2 \mid (2n)!
$$

for infinitely many $n$?

## wiki/problems/factorials_binomials/E0727/claims/2026_09_07_land.md

**Claim.** For $k=3$ the answer to
[[problems/factorials_binomials/E0727/_index|Problem 727]] is yes: there are
infinitely many $n$ with $(n+3)!^2\mid(2n)!$. Since $(n+2)!^2$ divides
$(n+3)!^2$, the same $n$ give the case $k=2$.

**Covers.** The cases $k=2$ and $k=3$. The proof does not cover $k\ge4$.

## Written subject

Johan Land, [A carry-counting approach to the k = 3 case of Erdős
Problem 727](https://github.com/beetree/math_erdos_727/blob/2c0f2bbbbba46f82011a232233bd0c852c197439/erdos_727_partial_proof.pdf), dated 6 September 2026, posted 7 September.
The review covers the written argument for the infinitude assertions at
these two values, including the application of Theorem 1.1 and Corollary
1.2. The page-level scope is partial. Other values of $k$, separate
quantitative claims and formalizations are outside the review.

The extract `Land.pdf` contains the mathematical text, pp. 1–7. The status paragraph
is removed. Page 8 contains a development note, credits and references.
`Land.tex.txt` contains the corresponding [source](https://github.com/beetree/math_erdos_727/blob/2c0f2bbbbba46f82011a232233bd0c852c197439/erdos_727_partial_proof.tex) through
line 591 with the status lines blanked to maintain numbering.
The author credits gpt-6-astra, fable 5.1 and gemini-3.8 on p. 8.

## Premises

`NIST.md` supplies the classical prime number theorem in arithmetic
progressions, cited in §3. Standard elementary results may be used.
No native L-claim, outside computation or formal result is supplied
as a premise. No other argument is part of the subject.

## Prime number theorem in arithmetic progressions

NIST Digital Library of Mathematical Functions, version 1.2.9,
15 December 2026, read 22 December 2026 UTC. The following are
the formulas and conditions of Land's reference [2]. The source
is supplied at statement depth.

For positive integer modulus $m$ and integer $a$ relatively prime
to $m$, the number of primes $p\le x$ congruent to $a$ modulo $m$
is given by [§27.12, (27.12.8)](https://dlmf.nist.gov/27.12#E8),

$$
\frac{\operatorname{li}(x)}{\phi(m)}
 +O\!\left(x\exp\left(-\lambda(\alpha)(\ln x)^{1/2}\right)\right),
 \qquad m\le(\ln x)^\alpha,\quad \alpha>0.
$$

Here $\phi$ denotes Euler's totient and the positive constant
$\lambda(\alpha)$ depends only on $\alpha$. Only fixed moduli
are used in the manuscript.

For the count $\pi(x)$ of all primes up to $x$,
[§27.12, (27.12.5)](https://dlmf.nist.gov/27.12#E5) gives, for
some positive constant $c$,

$$
|\pi(x)-\operatorname{li}(x)|
 =O\!\left(x\exp\left(-c(\ln x)^{1/2}\right)\right).
$$

[§6.2, (6.2.8)](https://dlmf.nist.gov/6.2#E8) defines the logarithmic
integral as $\operatorname{li}(x)=\operatorname{PV}\int_0^x dt/\ln t
=\operatorname{Ei}(\ln x)$. Land uses $\operatorname{Li}(x)=
\int_2^x dt/\log t$.
