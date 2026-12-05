---
name: integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/theorem_1
title: "Theorem 1 (p. 2): the mean squared gap of the A-free integers tends to 1 + 2 Σ q_A(h) in [0,+∞]"
desc: |
  For A with |A∩[1,x]| = o(x^{1/2}), states that the density q_A(h) of
  windows of h consecutive integers free of A-free integers exists, and that
  the mean squared gap of the A-free integers below x tends to
  1 + 2 Σ q_A(h), possibly +∞.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Theorem 1, p. 2, of *Erdős Problem #489: An extended-limit
theorem, a finiteness criterion, and broad positive results*, the unsigned
note identified on the
[[integer_sequences/chojecki_2026_erdos_problem_489_extended_limit_theorem/_index|source card]];
proof pp. 2--6.

## Statement

Setting (p. 2). $A\subseteq\{2,3,\ldots\}$ satisfies
$A(x)=|A\cap[1,x]|=o(x^{1/2})$, and
$F_A=\{n\ge1:a\nmid n\text{ for every }a\in A\}=\{b_1<b_2<\cdots\}$, so
$b_1=1$. For $h\ge1$, $E_h(x)$ is the number of $n\le x$ for which
$[n,n+h-1]\cap F_A=\emptyset$.

**Theorem 1** (p. 2), as the note states it.

1. For every fixed $h\ge1$ the limit $q_A(h)=\lim_{x\to\infty}E_h(x)/x$
   exists.
2. The limit
   $L_A=\lim_{x\to\infty}\frac1x\sum_{b_i<x}(b_{i+1}-b_i)^2$ exists in
   $[0,+\infty]$ and equals $1+2\sum_{h\ge1}q_A(h)$; in particular
   $L_A<\infty$ exactly when $\sum_hq_A(h)<\infty$.

**Read status: claims checked.** The statement was read clause by clause and
the proof step by step on the PDF on 2026-12-05. The proof was not
independently reviewed, and the step described under "A gap in the proof"
below was found unsupported.

## Proof pointer

The note's route. Lemma 3 (p. 2): from $A(a_n)=n=o(a_n^{1/2})$, the members of
$A$ satisfy $a_n/n^2\to\infty$, so $\sum_{a\in A}1/a<\infty$. Proposition 4
and Corollary 5 (p. 3), cited as classical: $F_A$ has a positive density
$\rho_A$. Lemma 6 (p. 3): sieving by the members of $A$ up to $Y$ gives a
periodic set, whose pattern frequencies differ from those of $F_A$ by at most
the length of the pattern times $\sum_{a>Y}1/a$; letting $Y\to\infty$ gives
part 1. Proposition 8 (p. 4): inside a gap of length $G$ after $b_i=u$, the
truncated sieve leaves at least a fixed multiple of $G$ integers, and those
not removed by members of $A$ up to $G$ must each be removed by a different
member of $A$ in $(G,u+G]$, so $A(u+G)\gg G$ and $G=o(u^{1/2})$; hence the
overshoot $r(x)$ from $x$ to the next member of $F_A$ satisfies $r(x)^2/x\to0$.
Lemma 9 (p. 5): a gap of length $g$ contains $\binom g2$ empty windows, which
gives the exact identity

$$
\sum_{b_i<x}(b_{i+1}-b_i)^2=x-1+r(x)^2+2\sum_{h\ge1}E_h(x).
$$

Dividing by $x$ gives the mean squared gap as $1+2\sum_h\nu_h(x)+o(1)$ with
$\nu_h(x)=E_h(x)/x$ (pp. 5--6). Since $\nu_h(x)\ge0$, the limit inferior is at
least $1+2\sum_{h\le H}q_A(h)$ for every $H$, which gives the value $+\infty$
when $\sum_hq_A(h)$ diverges.

## A gap in the proof

For summable $q_A$ the note bounds $\sum_{h>H}\nu_h(x)$ by
$H\sum_{m\ge0}2^m\nu_{2^mH}(x)$ and then takes the limit superior in $x$ term
by term in $m$, using only that $\nu_{2^mH}(x)\to q_A(2^mH)$ for each fixed
$m$ (p. 5). For a given $x$ the sum runs over $m$ up to the logarithm of the
longest gap below $x$, which grows with $x$, and the note gives no bound on
$\nu_h(x)$ uniform in $x$. Without one, the interchange of the limit
superior and the sum is not justified: it is exactly the claim that no positive
share of the squared gaps escapes into gaps whose length grows with $x$, which
is the substance of the finiteness question. What the rest of the argument
gives, if its steps hold, is

$$
\liminf_{x\to\infty}\frac1x\sum_{b_i<x}(b_{i+1}-b_i)^2\ge1+2\sum_{h\ge1}q_A(h),
$$

so the limit exists and is $+\infty$ when $\sum_hq_A(h)=\infty$. The
assertion that the limit exists and equals $1+2\sum_hq_A(h)$ when the sum
converges rests on the unsupported step. This reading was made on 2026-12-05
and is not a refereed objection.

## Dependencies

The classical existence and positivity of the density of $F_A$ for
$\sum_{a\in A}1/a<\infty$ and $1\notin A$ (Proposition 4, p. 3, cited to
Pollack and Sanna, arXiv:1211.0189, Lemma 5, and to R. R. Hall, *Sets of
Multiples*, Chapter 0); neither citation was checked here.

## Bears on

- [[../wiki/problems/integer_sequences/E0489/_index|Problem 489]]: the
  theorem would settle the problem's existence question once $+\infty$ is
  allowed and reduce finiteness to the summability of $q_A(h)$. As read here,
  the existence of the $q_A(h)$, the bound $o(b_i^{1/2})$ on the gaps and the
  case of divergent $\sum_hq_A(h)$ follow from the note's argument, while the
  convergent case depends on the step described above.
