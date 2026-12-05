---
name: arithmetic_functions/erdos_1959_remarks_number_theory_ii_problems_sigma_function/question_p172
title: "Question (p. 172): do the coprime solutions of sigma(a) = sigma(b) up to x outnumber x?"
desc: |
  Erdős asks whether the number g(x) of solutions of sigma(a) = sigma(b) with
  (a,b) = 1 satisfies g(x)/x -> infinity; Pollack and Pomerance proved it in
  2016 with more than x^1.4 such pairs.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

The last of three problems that Erdős says were, as far as he knew,
unsolved (p. 172): is it true that the number $g(x)$ of solutions of

$$
\sigma(a)=\sigma(b),\qquad(a,b)=1
$$

(display (4)) satisfies $g(x)/x\to\infty$? The page gives no range for
$a$ and $b$; read with the range of the solutions counted earlier on the same
page, $g(x)$ counts the pairs $a<b\le x$. Erdős's 1974 restatement takes
$a<b<x$ and names the count $h(x)$.

**Source.** P. Erdős, *Remarks on number theory II. Some problems on the
$\sigma$ function*, Acta Arith. 5 (1959), 171--177, p. 172, as identified on
the
[[arithmetic_functions/erdos_1959_remarks_number_theory_ii_problems_sigma_function/_index|source card]].

**Read status.** Claims checked: the question was read on the page image of
printed p. 172 of the Rényi archive scan.

## Answer

Pollack and Pomerance proved that the coprime pairs $a<b\le x$ with
$\sigma(a)=\sigma(b)$ number more than $x^{1.4}$ for all large $x$
([[arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/theorem_p24|their Section 6 result]]),
which answers the question yes. Erdős himself sketched only
$\limsup h(x)/x=\infty$ in 1974.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]]: the
  question from which the problem descends; the problem asks for the
  stronger $h(x)>x^{2-o(1)}$, which Erdős stated as his belief in 1974.
