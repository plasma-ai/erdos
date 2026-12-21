---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/proposition_9_3
title: "Proposition 9.3: the largest prime factor of n(n+1) is at least 0.1596 log n - 6.32"
desc: |
  States that for every n at least e^27 the radical of n(n+1) has logarithm at
  least 0.1596 log n - 6.31 and the largest prime factor of n(n+1) is at least
  0.1596 log n - 6.32; deduced on paper from a height inequality taken from
  OpenAI's Lean development for Beal's conjecture.
created: 2026-12-18T22:31:35Z
updated: 2026-12-19T00:25:48Z
---

***

## Statement

Write $F(n)$ for the largest prime factor of $n(n+1)$, the quantity of
[[../wiki/problems/arithmetic_functions/E0368/_index|Problem 368]].

**Proposition 9.3** (p. 20) gives two explicit lower bounds, valid for every
$n\ge e^{27}$: one for the radical and one for $F$,

$$\log\operatorname{rad}\bigl(n(n+1)\bigr)\ge0.1596\log n-6.31,\qquad
F(n)\ge0.1596\log n-6.32.$$

The paper says (p. 20) that the bound is effective, that it improves the
earlier effective bound of order $(\log\log n)^2/\log\log\log n$ to order
$\log n$, and that the proof of the abc conjecture in OpenAI's development
gives the stronger $F(n)\ge(1-o(1))\log n$ with a constant that is only
existential. Neither reaches the conjectured order $(\log n)^2$. The paper
does not mention the effective estimate with an explicit height threshold
that the same release holds, `log_radical_bound` in
`OAI/NumberTheory/ABC/Effective/Main.lean`.

**Source.** J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers*, preprint dated 17
December 2026, 23 pp.; Proposition 9.3 with its proof, p. 20. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]]
names the edition read.

**Read status.** Claims checked: the statement was read clause by clause on
the print, and the arithmetic of its short proof was redone here from Lemma
3.1 as stated: $\tfrac{300}{476}\cdot\tfrac{38}{150}=0.15966\ldots$ and
$\tfrac{300}{476}\cdot10=6.302\ldots$. Lemma 3.1 rests on Proposition 2.1,
which was not checked here. The card records why the result is recorded as
stated, not as verified here.

## Proof pointer

The paper's Lemma 3.1 (p. 5) states, for an integer $X$ with $\log|X|\ge27$
and $\log|X-1|\ge27$ and $k_p=v_p(X(X-1))$,

$$\tfrac{19}{150}\log|X(X-1)|\le10+\sum_p\Delta(k_p)\log p,$$

where $\Delta(0)=0$ and $\Delta(k)\le476/300$ for every $k$. With $X=n+1$ the
right side is at most $10+\tfrac{476}{300}\log\operatorname{rad}(n(n+1))$, and
$\log(n(n+1))>2\log n$, so
$\log\operatorname{rad}(n(n+1))\ge\tfrac{300}{476}(\tfrac{38}{150}\log n-10)$,
which rounds down to the first bound. Every prime factor of $n(n+1)$ is at
most $F(n)$, so
$\log\operatorname{rad}(n(n+1))\le\theta(F(n))\le(1+2\cdot10^{-8})F(n)$; the
second bound comes from the unrounded first one, whose slope is
$0.15966\ldots$, not from its rounded form.

The paper's Appendix A (p. 22) lists Proposition 9.3 among the results proved
on paper only: it rests on Proposition 2.1, the inequality the paper takes
from Berish's note, and has no Lean statement in the tree.

## Dependencies

Lemma 3.1 of the paper and, through it, Proposition 2.1, which the paper cites
as Proposition 2 of A. Berish, *A proof of the Brocard–Ramanujan conjecture*
(Azerite Labs AZL-2026-002, version 2, 15 December 2026), derived there from
the height inequality of OpenAI's Lean development for Beal's conjecture.
Neither is refereed. Berish's proposition has
[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|its own page]]
and OpenAI's inequality
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|its own page]];
the OpenAI files that the paper's tree vendors are inside the card's evidence
archive. The bound $\theta(x)\le(1+2\cdot10^{-8})x$ of
Broadbent, Kadiri, Lumley, Ng and Wilk, as the paper cites it.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0368/_index|Problem 368]]: a
  claimed lower bound $F(n)\gg\log n$ with explicit constants, where the
  refereed record is Pasten's $F(n)\gg(\log\log n)^2/\log\log\log n$. It does
  not determine the order of $F(n)$.
