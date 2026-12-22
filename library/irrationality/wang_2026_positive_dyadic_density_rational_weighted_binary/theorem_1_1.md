---
name: irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/theorem_1_1
title: "Theorem 1.1 (v3): positive dyadic density"
desc: |
  Han Wang proves that if a weighted binary expansion on an infinite
  support is rational, the support occupies a fixed positive fraction
  of every sufficiently large dyadic block. The fraction depends only
  on the reduced denominator.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Han Wang, *Positive dyadic density for rational weighted
binary expansions*, [arXiv:2606.24972v3](https://arxiv.org/pdf/2606.24972v3),
17 July 2026, Theorem 1.1 on p. 2. The
[[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/_index|source card]]
distinguishes this edition from the joint first posting.

## Statement

For each positive integer $Q$ there exists $c_Q>0$ with the following
property. Let $S$ be an infinite set of positive integers and suppose

$$
\sum_{a\in S}a2^{-a}=P/Q,\qquad P\in\mathbb Z,\quad (P,Q)=1.
$$

Write $A_S(x)=\#(S\cap[1,x])$. For all sufficiently large positive
integers $L$, with $X=2^L$,

$$
A_S(2X)-A_S(X)\ge c_QX.
$$

The left side counts $(X,2X]\cap S$. The constant is independent of
the numerator, support and scale. The onset may depend on the support.

## Proof pointer

Sections 3–8, ending on p. 24, with Appendices A–D. For $d_n=1_S(n)$
the scaled tails

$$
R_x=Q\sum_{j\ge1}(x+j)d_{x+j}2^{-j}
    =2^xP-Q\sum_{n\le x}nd_n2^{x-n}
$$

are integers for $x=0,1,\ldots$ and satisfy
$1\le R_x\le Q(x+2)$. Across a gap of length $g$ after $x\in S$ the
update is $R_{x+g}=2^g R_x-Q(x+g)$. Before the next support point one
has $2^{g-1}\le Q(x+g+1)$, giving the gap bound of Lemma 3.2.

Proposition 4.2 shows that a sparse block forces a large integrated
excess. Each window of $m=1+\lfloor\kappa L\rfloor$ consecutive gaps
contributes the positive part of its span minus $T+\varepsilon L$,
integrated over $T\in I_L$. For each position in the window the sum of
the gaps over the anchors is at least $X-O_Q(mL)$, including the windows
crossing either cut. Thus the lower bound is a fixed positive multiple
of $mX|I_L|$ when the block has sufficiently few points.

Proposition 8.1 partitions the window–threshold pairs. Bounded excess
is controlled by the number of anchors, and rare initial gap patterns
contribute $o(mX|I_L|)$. A frequent initial pattern of span $G$ puts
the corresponding carry states on a line. The determinant of two
differences is divisible by $2^G$ and bounded by $O_Q(X^2)$, forcing
it to vanish for the chosen prefix length (Lemma 5.4).

- In the interior case, reduced fractions with odd denominator and
  a common continuation determine the line of a retained block
  (Lemmas 6.6–6.7). Its start and offset recover the anchor. The
  weights assigned to the retained blocks add back to the original
  excess. The resulting bound in Theorem 6.9, divided by $mX|I_L|$,
  tends to zero as the excess cutoff grows.
- In the exterior case, keep the initial prefix index even when two
  geometric lines agree. For a fixed prefix, exit data and subsequent
  word of span $G$, the number of parameters is at most
  $1+O_Q(X2^{-G})$ (Proposition 7.3, p. 21, and Appendix C.5).
  A span exceeding $\Gamma L$ with $\Gamma>1$ suffices. Counting
  these labels gives $o(mX|I_L|)$ in Theorem 7.5.

Proposition 8.2 combines the upper bounds. Wang chooses the cutoff
before $c_Q$, and both before the numerator or support. The upper
bound contradicts Proposition 4.2 on any sufficiently late block with
fewer than $c_QX$ points.

**Read status.** Proof verified for Theorem 1.1 in v3. The independent
[[../wiki/problems/irrationality/E0260/claims/evidence/verify/whole_claim/report|review]]
and its
[[../wiki/problems/irrationality/E0260/claims/evidence/verify/whole_claim/grade|grade]]
cover §§1–9 and Appendices A–E. Appendix E is illustrative. No
external literature theorem or computation is needed. The historical
comparisons, other weights and bases, and formalizations are outside
the review.

## Bears on

- For [[../wiki/problems/irrationality/E0260/_index|Problem 260]], the
  support of the sequence has $o(X)$ points in $(X,2X]$. This gives
  [[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/corollary_1_2|Corollary 1.2]].
