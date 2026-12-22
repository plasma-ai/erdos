---
name: arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/theorem_1_1
title: Theorem 1.1 on additive functions with sparse decreases
desc: |
  If a real additive function decreases at only $o(X)$ positive
  integers up to $X$, then $f(n)=c\log n$ everywhere with $c\ge0$.
created: 2026-12-22T04:37:48Z
updated: 2026-12-22T04:37:48Z
---

***

**Source.** [[arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/_index|Almost everywhere monotone additive functions]],
Zenodo v2, Theorem 1.1 on p. 1, proof in §§2–6 on pp. 2–8.

**Statement.** Let $f$ take real values on the positive integers,
with $f(ab)=f(a)+f(b)$ for every coprime pair $a,b$. Suppose

$$
\lim_{X\to\infty}\frac1X\#\{1\le n\le X:f(n+1)<f(n)\}=0.
$$

There is a constant $c\ge0$ such that $f(n)=c\log n$ for all $n$.
There is no restriction on ties or on growth at prime powers.

**Prime criterion.** The required condition is that some real $c$
satisfy

$$
\sum_p \frac{\min\{1,(f(p)-c\log p)^2\}}{p}<\infty.
$$

Finite concentration means that some interval of fixed finite length
contains at least $dX$ of the values up to $X$, for a fixed $d>0$
and arbitrarily large $X$. The interval may move. For the equivalence
with the prime criterion, the forward statement of
[[arithmetic_functions/erdos_1946_distribution_function_additive_functions/theorem_5|Erdős's Theorem V]]
prints a square on the denominator. That sum always converges by
truncation. The converse has the required single power of $p$.
The review proves both directions independently. A centered second
moment and summable exceptions give concentration. In the reverse
direction, triangular Fourier averaging gives large means of the
multiplicative phases for a positive measure of frequencies along
subsequences. An inverse estimate for these means gives bounded
slopes. Uniqueness and additivity force a linear slope, and integration
over a neighborhood of zero gives the truncated sum.

**Proof of the criterion under the density hypothesis.** Suppose the
prime sum diverges for every slope. Lemma 4.1 applies directly. Scale
$f$ by $1/s_X$ and subtract $c_X\log$ so that the truncated prime
mass up to $X$, plus $c_X^2$, has a prescribed small value $M$ at
its minimizing slope. Then $s_X\to\infty$ and $c_X\to0$. Write
$u_p=f(p)/s_X-c_X\log p$. Clip each $u_p$ to $[-K,K]$ to get $v_p$
and put $z(n)=\sum_{p\mid n}v_p$. Let $V_X$ be its mean square about
$\sum_{p\le X}v_p/p$.

Lemma 5.2 gives $\liminf V_X\ge c_0M-C_0K^2M^2$. The review also
proves this directly. In prime coordinates with masses $1/p$, the
second moment is $\|v\|^2-\langle v,Hv\rangle+o(1)$ for the kernel
$H(p,q)=\mathbf1_{pq>X}$. Its squared Hilbert–Schmidt norm tends
to $\sum_{j\ge1}j^{-2}<2$, and its diagonal entry along the unit
logarithm tends to one. The compression to the orthogonal complement
therefore has norm bounded strictly below one. Stationarity bounds
the squared logarithmic projection by $O(K^2M^2)+o(1)$.

Clipping the centered function itself bounds the cost of each decrease
by $2K$. The total variation is $o(X)$, so for each fixed window
length its values approach their backward averages in mean square.
Lemma 5.1 controls the error of replacing this clipping by the sum
of clipped prime contributions with the same centering. Lemma 3.1
bounds the cost of exceptional primes, and summability of $p^{-k}$
for $k\ge2$ handles the prime powers. Lemma 2.1 controls the window
averages as their length tends to infinity after $X$. Hence

$$
\limsup V_X\le C_1\bigl(M/K^2+M^2\log(2/M)+K^2M^2\bigr).
$$

The constants are absolute. Choosing $K$ large and then $M$ small
contradicts the lower bound.

**Rigidity.** Write $h=f-c\log$ for the slope in the prime criterion.
Exact valuations of $n,n+1$ at any finite set of primes give joint
frequencies by the Chinese remainder theorem. For the remaining
primes the large values and higher powers form a set of vanishing
upper density as the cutoff grows. A second moment with the same
center for both shifts controls the remaining difference. Restoring
$c\log$ changes the differences by a quantity tending to zero.
The limiting characteristic function is the product of the factors

$$
L_p(t)=1-\frac2p+2(1-1/p)\sum_{k\ge1}p^{-k}\cos(t h(p^k)).
$$

The prime criterion gives uniform convergence on compact intervals.
The limiting law is symmetric and the decrease hypothesis gives the
open negative half-line zero mass. Thus the law is concentrated at
zero. The product is identically one, so every continuous real factor
of modulus at most one starting at one is identically one. The positive
weights force $h(p^k)=0$ for every prime power. Additivity gives the
formula everywhere, and a negative slope would give a strict decrease
at every integer.

**External estimates.** The proof uses
[[arithmetic_functions/mangerel_2022_additive_functions_short_intervals_gaps_conjecture/_index|Mangerel v1]],
Theorem 1.1, Lemma 2.2 and the Chebyshev bound on p. 7,
[Elliott, Theorem 1](https://doi.org/10.4153/CJM-1980-068-0)
at exponent four and
[Villarino v3, Theorem 3](https://arxiv.org/abs/math/0504289v3).
The review checks their statements, centers, parameter ranges and
uniformity, extending the second moment below $X=3$. It gives an
alternative derivation of the law from
[Klurman v1, Theorem 1.3](https://arxiv.org/abs/1603.08453v1)
with the defining local correlation.

**Read status.** Proof verified for
[[../wiki/problems/arithmetic_functions/E1122/_index|Problem 1122]]
with the independent arguments in the
[[../wiki/problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim/report|report]]
and [[../wiki/problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim/grade|grade]].
The external proofs, original Ruzsa and Hildebrand citations and
any formalization are outside that verification.
