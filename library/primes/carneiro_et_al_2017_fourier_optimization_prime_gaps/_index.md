---
name: primes/carneiro_et_al_2017_fourier_optimization_prime_gaps
title: "Carneiro, Milinovich and Soundararajan: Fourier optimization and prime gaps"
desc: |
  Studies two extremal problems in Fourier analysis and, under the Riemann
  hypothesis, bounds prime gaps through them: a prime in
  [x, x + (22/25) sqrt(x) log x] for every x >= 4 (Theorem 5), and
  limsup (p_{n+1} - p_n)/(sqrt(p_n) log p_n) < 21/25.
license: reserved
created: 2026-11-25T11:40:54Z
updated: 2026-11-25T11:40:54Z
---

# Carneiro, Milinovich and Soundararajan: Fourier optimization and prime gaps

[[primes/_index|..]]

[[primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|theorem_5]]: If the Riemann hypothesis holds, then for every real x >= 4 the interval
[x, x + (22/25) sqrt(x) log x] contains a prime; for x <= 4*10^18 the paper
rests this on the prime-gap computation of Oliveira e Silva, Herzog and
Pardi.

***

The copy read for this card is the HTML rendering of
[arXiv:1708.04122v2](https://arxiv.org/abs/1708.04122v2) (14 September 2018),
whose comment reads "Minor revisions in version 2; to appear in Comment. Math.
Helv."; version 1 (14 August 2017) was not read. The arXiv record names
arXiv's non-exclusive distribution license (arXiv:1708.04122), every other
right reserved.

Emanuel Carneiro, Micah B. Milinovich, Kannan Soundararajan, "Fourier
optimization and prime gaps," arXiv:1708.04122 (2017); published in Comment.
Math. Helv. 94 (2019), no. 3, 533--568, doi:10.4171/CMH/467 (the arXiv
record's journal reference, and the publisher's page of that DOI). The
publisher's text needs a subscription and was not compared. The labels and
sections on this card are those of the arXiv v2 copy read.

## Overview

The paper studies two Fourier extremal problems. For $1\le A\le\infty$,
$\mathcal C(A)$ (1.1)--(1.2) is the supremum of
$\bigl(|F(0)|-A\int_{[-1,1]^c}|\widehat F|\bigr)/\|F\|_1$ over continuous
integrable $F$, and $\mathcal C^+(A)$ (1.3)--(1.4) the analogue for even real
$F$ with $(\widehat F)_+$ in place of $|\widehat F|$. Theorems 1 and 2 prove
that extremizers exist for $A>1$, that those for $\mathcal C(\infty)$ are
unique up to a constant factor, and that
$\mathcal C(1)=\mathcal C^+(1)=2$ with no extremizer, and they bound the
constants, with $1.08185\ldots\le\mathcal C(\infty)\le1.09769\ldots$ (1.5)
and the numerical lower bound $\mathcal C^+(36/11)>25/21$ (1.9).

The link to primes runs through the explicit formula (Lemma 6, the
Guinand--Weil formula), the Brun--Titchmarsh constant $\mathbf B$ of (1.11),
which (1.12) places in $[1,36/11]$, the upper end from Iwaniec's work, and
these extremal problems.
Under the Riemann hypothesis, Theorem 3 (§1.2, proved in §5) bounds the
infimum of the $c>0$ with
$\liminf_{x\to\infty}(\pi(x+c\sqrt x\log x)-\pi(x))/\sqrt x>\alpha$ by
$(1+2\alpha)/\mathcal C^+(\mathbf B)$ for every $\alpha\ge0$, and Corollary 4
gives

$$
\limsup_{n\to\infty}\frac{p_{n+1}-p_n}{\sqrt{p_n}\log p_n}
\le\frac{1}{\mathcal C^+(\mathbf B)}<\frac{21}{25},
$$

improving Dudek's constant $1$.

Theorem 5 (§1.2, proved in §6) is the explicit version: under the Riemann
hypothesis, every interval $[x,x+\frac{22}{25}\sqrt x\log x]$ with $x\ge4$
contains a prime. For $x\le4\cdot10^{18}$ it rests on the prime-gap
computation of Oliveira e Silva, Herzog and Pardi, quoted as (1.15). For
larger $x$, §6 uses a Mellin-transform form of the explicit formula
(Lemma 7), Trudgian's explicit bound for the number of zeros of $\zeta$ up
to height $T$ (Lemma 9), Montgomery and Vaughan's explicit Brun--Titchmarsh
inequality (6.10), and the test function $H(x/0.9)$ with
$H(x)=\cos(2\pi x)/(1-16x^2)$ (1.7). Section 7 discusses related extremal
problems, among them the existence of extremizers for the Cohn--Elkies
problem.

The Riemann hypothesis is a theorem
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), so Theorem 3, Corollary 4 and
Theorem 5 hold unconditionally.

**Read status.** Claims checked for Theorem 5, the one result the corpus
consumes, as its result page records; the rest of §1 was read for this card
at v2, and nothing else is consumed.

**Results.**
[[primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|Theorem 5]]
(§1.2): under the Riemann hypothesis, a prime in
$[x,x+\frac{22}{25}\sqrt x\log x]$ for every real $x\ge4$.

**Bears on.**
[[../wiki/problems/factorials_binomials/E0683/_index|#683]]:
[[primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|Theorem 5]]
puts a prime in the block $n-k+1,\ldots,n$ when
$1+\frac{22}{25}\sqrt n\log n\le k\le n/2$, and such a prime exceeds $k$
and so divides $\binom nk$; the problem's inequality holds at those pairs for
every $c>0$. Smaller $k$ are not covered, and the problem is not decided.

No file of this source is held: no license on record permits its redistribution,
and the card cites the versions it names above.
