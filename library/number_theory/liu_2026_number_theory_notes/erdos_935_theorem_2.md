---
name: number_theory/liu_2026_number_theory_notes/erdos_935_theorem_2
title: "JSP-000777, Theorem 2: a uniform bound for varying shifts"
desc: |
  Liu claims an upper bound of $n^{2+\varepsilon}$ for the powerful part
  of a product over a fixed number of distinct shifts of subpower size.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu,
[*The powerful part of a product of consecutive integers*](https://github.com/peilinliu66-dev/number-theory-notes/blob/4cb58e7851bf3262696d54c3daea908f8d9c63c4/JSP-000777.md),
version 1, 13 December 2026, Section 2, Theorem 2, in the
[[number_theory/liu_2026_number_theory_notes/_index|collection]].
The note gives no license.

For any integer $k\ge2$ and real $\varepsilon>0$, Liu claims there are
$A,B>0$ depending only on $k,\varepsilon$ such that for integers $n\ge2$
and $0\le a_1<\cdots<a_k\le H\le n$,

$$
Q_2(M)\le A n^{2+\varepsilon/2}(1+H)^B,\qquad M=\prod_{i=1}^k(n+a_i).
$$

Here $Q_2(M)$ is the largest powerful divisor of $M$. If
$\log(1+H)=o(\log n)$, the right side is eventually less than
$n^{2+\varepsilon}$ uniformly in the shifts.

## Proof pointer

Liu applies Theorem B of
[OpenAI's unrefereed $abc$ manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L167-L197)
over $\mathbb Q$ to $Y\prod_i(X+a_iY)$ at $(n:1)$. With
$\eta=\varepsilon/4$, he obtains

$$
\log\operatorname{rad}(M)
\ge(k-1-\eta)\log n-C_{1,k+1,\eta}(1+k\log(1+H)).
$$

The bound follows in the note from $M\le(2n)^k$ and
$Q_2(M)\le(M/\operatorname{rad}(M))^2$.

**Read status.** Claims checked. Section 2 was read on 2026-12-20. The
argument and its input were not independently verified here.

## Bears on

- The shifts $0,\ldots,\ell$ give the upper bound of
  [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] in
  [[number_theory/liu_2026_number_theory_notes/erdos_935|Theorem 1]].
