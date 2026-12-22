---
name: diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/theorem_1
title: Theorem 1 excluding perfect powers in primitive progressions
desc: |
  An claims that for coprime positive $a,d$, the product of $k\ge4$ terms
  beginning with $a$ and increasing by $d$ cannot be a perfect power.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T15:17:49Z
---

***

**Theorem 1.** On p. 1 of
[[diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/_index|version 1]],
An claims that for all positive integers $a,d,k,y,\ell$ with
$\gcd(a,d)=1$, $k\ge4$ and $\ell\ge2$,

$$
\prod_{i=0}^{k-1}(a+id)\ne y^\ell.
$$

**Read status.** Proof verified for the written argument in §§1–4,
pp. 1–4, relative to the literature results below. The
[[../wiki/problems/diophantine_problems/E0672/claims/evidence/verify/whole_claim/report|whole review]]
and [[../wiki/problems/diophantine_problems/E0672/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 include two independent rational checks.
The [[../wiki/problems/diophantine_problems/E0672/claims/evidence/verify/spectral_estimates/report|focused review]]
and [[../wiki/problems/diophantine_problems/E0672/claims/evidence/verify/spectral_estimates/grade|grade]]
of the same day cover the spectral deduction assuming §1.

## Classical inputs

The review records the reading depth for all four sources as
claims checked.

- For $d=1$ take $N=a-1\ge0$ in
  [[diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/theorem_1|Erdős–Selfridge, Theorem 1]],
  p. 292. For $4\le k\le34$ use
  [[diophantine_problems/gyory_2009_perfect_powers_products_consecutive_terms_arithmetic_progression/theorem_1_1|Győry–Hajdu–Pintér, Theorem 1.1]],
  pp. 846–847.
- For $d\ge2$, $\ell=2$ and $35\le k\le100$ use Hirata-Kohno,
  Laishram, Shorey and Tijdeman,
  [An extension of a theorem of Euler](https://www.isid.ac.in/~shanta/PAPERS/Eulerextn.pdf),
  (1) and Theorem 1 on p. 1 of the undated 29-page author copy
  retrieved on 22 December 2026. The theorem covers lengths 4
  through 109 with coprime first term and step both at least two.
  If $a=1$, discard that factor. The length is then 34 through 99
  and the first term is $1+d$.
- For the remaining lengths use Shorey and Tijdeman,
  [Prime factors of arithmetic progressions and binomial coefficients](https://pub.math.leidenuniv.nl/~tijdemanr/shoretij.pdf),
  2007, pp. 1 and 6, §2.1. The survey attributes to [ST90b] the
  existence of a prime divisor $p>k$ for $a>0$, $d\ge2$,
  $\gcd(a,d)=1$, $k\ge3$, except at $(a,d,k)=(2,7,3)$. Only
  the survey was checked. Deleting a leading unit would still give
  $p>k-1$. For $d=2$ the survey's Sylvester bound applies when
  $a\ge k+2$. Otherwise an odd prime in $(k,2k)$ from Bertrand's
  postulate belongs to the progression of odd terms.

## Proof sketch

Suppose the product is $y^\ell$. Put $n=k-1$, $s=\sqrt n$,
$X_i=a+id$, $H=\log X_n$ and $m_p=\max_i v_p(X_i)$. The prime
$p>n$ divides just one term, so $H>\ell\log n$. At any prime,
removing a term of maximum valuation leaves total valuation at
most $v_p(n!)$ by counting the indices in each congruence class
modulo $p^r$. Write

$$
Z=(n-4)H-n\log n-\sum_{7<p\le n}\log p,\qquad
\mathcal P=\{p>7:m_p\ge2\}.
$$

For $\ell\ge3$, $n\ge34$ take $c=0.44$. For $\ell=2$,
$n\ge100$ take $c=0.36$. The valuation count, the bound
$X_i\ge iX_n/n$ and the estimate $\prod_{p\le n}p\le4^n$ give

$$
\sum_{p\in\mathcal P}
  \left(\sqrt{m_p^2-1}-m_p/2\right)\log p\ge cZ,\qquad Z>0.3nH.
$$

In the first range $m_p=2$ forces $p\le n$, so the subtraction in
$Z$ leaves only one unit of valuation to cover.

### Spectral input

Use OpenAI,
[Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
Theorem 2.1 on p. 9, with the data in §2, pp. 7–14. This
unrefereed preprint of 14 December 2026 is an external premise
at claims checked depth. Take $E=\mathbb Q$, mark $P=[a:d]$
of order two on $[1,T)$ for $T=4s$, and $R=2(1-1/T)$. Use
the determinant-one map
$(x,y)\mapsto((x+by)/\sqrt b,\sqrt b\,y)$ with $b=n/2$.
At $p\in\mathcal P$ choose a maximizing index $i$ and give
$\alpha_p=(-i,1)$ weight $w_p=\sqrt{m_p^2-1}\log p/(2s)$.
Use weight zero elsewhere. Each row completes to an integral
basis with $(1,0)$. Every line carries at most half the total
mass $R+\sum_p w_p$, as required for stability.

With weighted pivot sum $D_p^0$, scalar term
$C_p=4\log p\sum_{h\ge1}(p^{-h}-1/T)_+$ and archimedean
term $A$ including the negative reflection term, the inequality is

$$
\sum_p(D_p^0-C_p/2-w_ph(\alpha_p))\le Rh(P)+A/2.
$$

Lemma 2.2, pp. 10–11, supplies existence, order independence
and continuous extension of the pivot sum. At unused primes
$D_p^0=C_p$. For the other primes use (2.7) as a lower bound
and Lemma 2.4 on isolated layers. For the evaluation ring,
kernel and bracket calculations see also OpenAI,
[The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf),
14 December 2026, §§2.1–2.3, pp. 7–12, Lemmas 2.3 and 2.7
over $\mathbb Q_p$. The first inequality in (3.10) of the
height paper, $\sum_p C_p\le A+2R\log T$, uses a separate test
at equality in the half-mass condition.

The reviews check these applications. Their coverage of the
global proof of Theorem 2.1 is partial, in particular for the
calibration, joint window estimate and geometric construction.
The separate deduction from a Lean premise and the weighted
variant in the focused review play no part here.

### Contradiction

Retaining the scalar contributions at $2,3,5,7$ gives
$cZ/s<RH-7.3$. In the opposite direction, §4 bounds
$cZ/s-RH+7.3$ below by a function increasing on each of
four ranges. At the left endpoints $n=34,43$ for $\ell\ge3$
and $n=100,120$ for squares, the independent rational check
gives strict lower bounds $0.15448$, $0.22947$, $0.63215$ and
$0.68732$ respectively. Assuming Theorem 2.1, this rules out all
remaining lengths.

## Bears on

- The claim would answer
  [[../wiki/problems/diophantine_problems/E0672/_index|Problem 672]]
  in the negative for positive common difference. Allowing $d=0$
  would admit the constant progression of ones.
