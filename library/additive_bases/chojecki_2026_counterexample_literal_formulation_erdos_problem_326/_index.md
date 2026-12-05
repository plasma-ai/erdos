---
name: additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326
title: A counterexample to the literal formulation of Erdős Problem #326
desc: |
  Shows that the positive integers with ternary digits 0 and 1 form a basis of
  order 2 every sub-basis of which has b_k/k^2 tending to 0, answering no the
  erdosproblems.com wording that Problem 326 had until April 2026.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# A counterexample to the literal formulation of Erdős Problem

[[additive_bases/_index|..]]

[[additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/theorem_1|theorem_1]]: The note's theorem that the positive integers whose ternary digits are all 0
or 1 form a basis of order 2 such that every sub-basis B has b_k/k^2 tending
to 0, so no sub-basis lacks a limit of b_k/k^2.

***

*A counterexample to the literal formulation of Erdős Problem #326*. Preprint
note, three pages, hosted at https://www.ulam.ai/research/erdos326.pdf (read
2026-12-05); the file's metadata date it 16 April 2026. The PDF prints no
author's name; the attribution rests on the erdosproblems.com forum thread of
Problem 326, where Przemek Chojecki posted the note on 16 April 2026 as a
counterexample given by GPT-5.4. No copyright or license line is printed in
the file; ulam.ai, which hosts it (https://www.ulam.ai/, read 2026-12-05),
carries the footer "© 2017-2026 ULAM" and no license or terms-of-use
statement, every other right reserved.

The note reads "additive basis of order 2" as erdosproblems.com then defined
it, a set $A\subseteq\mathbb N$ such that every sufficiently large integer is a
sum of at most two elements of $A$ (p. 1), and refutes the statement that
every such basis has a sub-basis $B=\{b_1<b_2<\cdots\}$ for which
$\lim b_k/k^2$ does not exist. Its basis $A$ is the set of positive integers
whose ternary digits are all $0$ or $1$. Lemma 1 (p. 1) splits each digit $2$
of $n$ to write $n$ as a sum of at most two elements of $A$. Lemma 2 (p. 2)
shows, by induction on the ternary digits, that $x+y=2c$ with $x$, $y$, $c$ of
this digit type forces $x=y=c$. Lemma 3 (p. 2) deduces that a sub-basis $B$
omits only finitely many elements of $A$, since each omitted $c$ leaves $2c$
unrepresented. Lemma 4 (p. 2) counts $2^m-1$ elements below $3^m$, so
$a_k/k^2\to0$, and Theorem 1 (pp. 2--3) concludes. A remark (p. 3) adapts the
example to sums of exactly two positive elements by using $1+C$, where $C$ is
$A$ together with $0$.

**Read status.** Claims checked: the whole note was read on the print, and
its short proofs were read through step by step; nothing here is
independently reviewed.

**Results.**

- [[additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/theorem_1|Theorem 1]]
  (p. 2; proof pp. 2--3): the ternary-digit basis $A$ has $b_k/k^2\to0$ for
  every sub-basis $B$.

**Bears on.** [[../wiki/problems/additive_bases/E0326/_index|#326]]:
[[additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/theorem_1|Theorem 1]]
answers no the wording the problem had on erdosproblems.com until April 2026,
Erdős and Graham's "another way of stating the problem" read with a limit $0$
allowed. It says nothing about minimal bases with $a_k/k^2\to c\ne0$, the
problem's present Statement.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
