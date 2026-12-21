---
name: integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708_sharp
title: Flanagan's proposed second term
desc: |
  States that the difference between 2n and the least sufficient budget,
  divided by the square root of n, tends to the square root of six.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Let $g(n)$ be the least budget for the modified Statement of
[[../wiki/problems/integer_sequences/E0708/_index|Problem 708]].
Flanagan claims

$$
\lim_{n\to\infty}\frac{2n-g(n)}{\sqrt n}=\sqrt6.
$$

**Source.**
[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/_index|Flanagan]],
*The sharp second-order asymptotic for the Erdős–Surányi interval product
problem*, 13 December 2026, p. 1, proposed theorem, in
[sharp/Sharp708.pdf](https://github.com/mfflanag1/erdos-708/blob/b89ca0eb87e87c4386e7d0cec8fff8c5a0e04f53/sharp/Sharp708.pdf).
The Lean statement is `Sharp708.erdos708_sharp` in
[SharpFinal.lean](https://github.com/mfflanag1/erdos-708/blob/b89ca0eb87e87c4386e7d0cec8fff8c5a0e04f53/eventual/proof/SharpFinal.lean).

**Proof pointer.** The construction with two ranges of primes supplies
the lower bound for $g$. For the upper bound the author applies the
comparison from
[[integer_sequences/paliy_2026_erdos_problem_708/unrestricted|Paliy's argument]]
to force almost all inputs in a putative counterexample to be products of
two primes. The graph on primes in Section 1 controls the resulting count.

**Read status.** Claims checked in the print and the concluding Lean
statement. The argument and imported modules were not verified.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], the leading
  constant in the saving from $2n$.
