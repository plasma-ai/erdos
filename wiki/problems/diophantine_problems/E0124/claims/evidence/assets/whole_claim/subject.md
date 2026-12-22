# Written mathematical subject for Problem 124

Frozen on 22 December 2026 at 04:52:30 UTC. Neither proof uses
a native claim as a premise. Plasma AI prepared the written
deduction at cutoff zero from the cited Aristotle proof posted
by Alexeev.

## wiki/problems/diophantine_problems/E0124/_index.md

**Statement.** For any $d\geq 1$ and $k\geq 0$ let $P(d,k)$ be the set of
integers which are the sum of distinct powers $d^i$ with $i\geq k$. Let $3\leq
d_1<d_2<\cdots <d_r$ be integers such that

$$
\sum_{1\leq i\leq r}\frac{1}{d_r-1}\geq 1.
$$

Can all sufficiently large integers be written as a sum of the shape $\sum_i
c_ia_i$ where $c_i\in \{0,1\}$ and $a_i\in P(d_i,0)$?

If we further have $\mathrm{gcd}(d_1,\ldots,d_r)=1$ then, for any $k\geq 1$, can
all sufficiently large integers be written as a sum of the shape $\sum_i c_ia_i$
where $c_i\in \{0,1\}$ and $a_i\in P(d_i,k)$?

**Statement (modified).** For any $d\geq 1$ and $k\geq 0$ let $P(d,k)$ be the
set of integers which are the sum of distinct powers $d^i$ with $i\geq k$. Let
$3\leq d_1<d_2<\cdots <d_r$ be integers such that

$$
\sum_{1\leq i\leq r}\frac{1}{d_i-1}\geq 1.
$$

Can all sufficiently large integers be written as a sum of the shape $\sum_i
c_ia_i$ where $c_i\in \{0,1\}$ and $a_i\in P(d_i,0)$?

If we further have $\mathrm{gcd}(d_1,\ldots,d_r)=1$ then, for any $k\geq 1$, can
all sufficiently large integers be written as a sum of the shape $\sum_i c_ia_i$
where $c_i\in \{0,1\}$ and $a_i\in P(d_i,k)$?

## wiki/problems/diophantine_problems/E0124/claims/2025_11_29_alexeev.md

**Claim.** Let $d_1,\ldots,d_r\ge2$ be integers, repetition allowed, with
$\sum_i1/(d_i-1)\ge1$. Then every nonnegative integer is $a_1+\cdots+a_r$,
where each $a_i$ has only the digits $0$ and $1$ in base $d_i$, that is
$a_i\in P(d_i,0)$ in the notation of
[[problems/diophantine_problems/E0124/_index|Problem 124]], with $a_i=0$
allowed.

## wiki/problems/diophantine_problems/E0124/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md

**Claim.** For a finite set $D$ of integers at least three with $\gcd D=1$
and $\sum_{d\in D}1/(d-1)\ge1$, Howe, Huffman, Kohlmeyer and Kruer claim
that the subset sums of the powers $d^j$, $d\in D$, $j\ge0$, contain every
sufficiently large integer even after any finite deletion of pairs $(d,j)$.

## Combined subject

Use the modified statement for both substantive questions. The literal
version would require $r/(d_r-1)\ge1$ with $d_r\ge r+2$. In both
parts equal powers from different rows have separate labels.

### Cutoff zero

Boris Alexeev posted the Aristotle result on 29 November 2025.
The following written deduction follows the gap criterion in the
[29 November source](https://github.com/plby/lean-proofs/blob/ef4bce912a4098eac267f6370b0d30030cb10d62/src/v4.24.0/ErdosProblems/Erdos124.lean),
algebraic_gap, browns_criterion, u_seq_gap and erdos_124. The
deduction itself is assigned. The formal file is outside scope.

Start every row at exponent zero. Take a least remaining power $m$,
breaking ties by row index, and advance that row one exponent. Just
before this step, if the next powers are $y_i$, the total already
taken is
$$
S=\sum_i (y_i-1)/(d_i-1)\ge(m-1)\sum_i1/(d_i-1)\ge m-1.
$$
Initially the empty sum covers $[0,0]$. If all integers from zero to
$S$ are attainable then adding the current label as an option also
covers $[m,m+S]$. There is no gap. Each step increases the total by
at least one, so every nonnegative integer occurs after finitely many
steps. The different exponents used in each row give its required
digits. This also treats repeated bases with distinct row labels.

### Positive cutoff

[Howe, Huffman, Kohlmeyer and Kruer, 12 December 2026](https://github.com/Ghuffy1/erdos-124/tree/aed32fe1e1c16954c178fa384f08855624f92984).
Read 124.pdf pp. 1–85 including Theorem 1, the deduction for fixed
cutoffs, both exceptional triples and the appendix. The table inputs
are preserved as tables.tex.txt (Powers.tex through the appendix),
check-compare.py.txt and check-finite.py.txt (the two files in checks/).
The scripts are optional checks. Establish all indispensable numerical
comparisons independently. The alternate Elias route is outside scope.

### Positive-cutoff premises

Page numbers below count original PDF pages.

- corso.pdf, Corso–Shmerkin, arXiv:2409.04608v1, pp. 1–7, 20–24,
  37–39, Theorem 1.9, Proposition 3.2 and Theorem 5.4.
- bugeaud.pdf, Bugeaud–Mignotte–Siksek, arXiv:math/0403046v1,
  pp. 15–16, Theorem 9.4, the multiplicative Matveev bound. For a
  real linear form $u$ in logarithms of positive rationals, if
  $0<|u|\le1$ use $|e^u-1|\le e|u|$ and $e^u\ne1$. Include the
  dependence on any varying rational height.
- evertse.pdf, Evertse–Ferretti, arXiv:1008.2340v1 pp. 1–9,
  Theorem 1.2 and (1.7), including the exceptional subspace.
- shmerkin.pdf, Shmerkin, arXiv:2308.09846v3 pp. 1–4, Theorem 1.2.
- wu.pdf, Wu, arXiv:2503.21923v2 pp. 1–5 and 15–19, Theorem 1.5
  and Proposition 4.4. Include the CP-distribution and direction
  hypotheses and any passage between notions of dimension.
- The paper states the affine Bézout estimate and its reduction to
  hypersurface intersection, and the degree and constant-function
  facts for divisors on smooth complete curves. Check those uses at
  their statements in the paper. Other completeness results in its
  introduction are outside scope.

## Source locators

The names in the review and grade designate these reading copies.
The three table and program extracts refer to the same version
as the manuscript.

- [124.pdf](https://github.com/Ghuffy1/erdos-124/blob/aed32fe1e1c16954c178fa384f08855624f92984/paper/Powers.pdf), pp. 1–85.
- [tables.tex.txt](https://github.com/Ghuffy1/erdos-124/blob/aed32fe1e1c16954c178fa384f08855624f92984/paper/Powers.tex#L1-L3147), lines 1–3147.
- [check-compare.py.txt](https://github.com/Ghuffy1/erdos-124/blob/aed32fe1e1c16954c178fa384f08855624f92984/checks/compare.py).
- [check-finite.py.txt](https://github.com/Ghuffy1/erdos-124/blob/aed32fe1e1c16954c178fa384f08855624f92984/checks/finite.py).
- [corso.pdf](https://arxiv.org/pdf/2409.04608v1).
- [bugeaud.pdf](https://arxiv.org/pdf/math/0403046v1).
- [evertse.pdf](https://arxiv.org/pdf/1008.2340v1).
- [shmerkin.pdf](https://arxiv.org/pdf/2308.09846v3).
- [wu.pdf](https://arxiv.org/pdf/2503.21923v2).

The manuscript and optional programs are external. The independent
check and all of its numerical inputs are in the
[review appendix](../../verify/whole_claim/report.md).
