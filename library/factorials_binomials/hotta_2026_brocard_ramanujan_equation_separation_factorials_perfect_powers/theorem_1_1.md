---
name: factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_1
title: "Theorem 1.1: n! + 1 = m^2 only for n = 4, 5 and 7"
desc: |
  States that the only positive integer solutions of n! + 1 = m^2 are (4, 5),
  (5, 11) and (7, 71), deduced on paper from a cyclic height inequality taken
  from OpenAI's Lean development for Beal's conjecture for n at least 8000,
  and from an integer square-root test below 8000.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

**Theorem 1.1** (p. 1). In positive integers $n,m$, the equation $n!+1=m^2$
has exactly three solutions: $(n,m)=(4,5)$, $(5,11)$ and $(7,71)$.

This is the statement of
[[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] with the
answer yes. The problem's page gives no range for $n$; the theorem takes $n$
positive, and $n=0$ gives $0!+1=2$, which is not a square, so the two
statements agree. The paper presents the theorem as proved again without
inter-universal Teichmüller theory; the earlier preprints it refers to were
not read, as the
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|card]]
records.

**Source.** K. Z.-U. Hotta, *The Brocard–Ramanujan Equation and the
Separation of Factorials from Perfect Powers*, preprint dated 15 December 2026,
13 pp.; Theorem 1.1, p. 1; proof, p. 9, with Sections 2 to 5, pp. 3--8, and
the square-root test of Section 8, p. 12. The
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|card]]
names the edition read.

**Read status.** Claims checked: the statement was read clause by clause on
the Hexagon PDF and its TeX source. The proof was read for its structure; no
constant was recomputed, the square-root test was not rerun, and nothing was
built or run. The result is recorded as stated, not as verified here.

## Proof pointer

*The reduction* (p. 2). For $n\ge4$ the number $m$ is odd, and $u=(m-1)/2$
satisfies $u(u+1)=n!/4$. The multiplicity of each prime in this product is
known; how the primes split between $u$ and $u+1$ is not.

*Large $n$* (p. 9). For $n\ge8000$ take $B=u$, $C=u+1$, so $A=1$ and
$P=n!/4$. Consecutive integers have $\max\{B,C\}\le\sqrt{2P}$, so
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2|Proposition 4.2]]
applies and gives $0.069(\log n!-\log4)<W_E(n!/4)+20$. The weight of $n!/4$ is
at most $F_E(n)+0.736\log4$, where
$F_E(n)=\sum_{p\le n}E_{\lfloor n/p\rfloor}\log p$, and Lemma 5.1 (p. 8)
states the reverse inequality for all $n\ge8000$, from the bounds of Rosser
and Schoenfeld for Chebyshev's $\theta$.

*Small $n$* (Section 8, p. 12). For $1\le n<8000$ the paper tests whether
$\lfloor\sqrt z\rfloor^2=z$ at $z=n!+1$ and reports that only $n=4,5,7$ pass.
It says that the programs are not part of the Hexagon deposit; they were not
found or read.

*OpenAI's development.* The proof uses it only through Theorem 2.1, the
cyclic height inequality, which Proposition 4.2 applies twice. The paper has
no Lean proof of the theorem.

## Dependencies

Theorem 2.1 of the paper, its specialization of the Lean statement
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|Cyclic.Global]]
of OpenAI's development at commit `d8a83e95f2784780115951f4e26343f0de305676`;
neither the manuscript nor the development is refereed, and the
specialization was not checked against the Lean source.
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2|Proposition 4.2]]
and, behind it, the weights of Lemma 4.1 and the local estimates of Section 3.
Lemma 5.1, with the bounds for $\theta$ of Rosser and Schoenfeld as the paper
cites them. The square-root test below $8000$, a computation the paper
reports.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  theorem is the problem's statement with the answer yes.
