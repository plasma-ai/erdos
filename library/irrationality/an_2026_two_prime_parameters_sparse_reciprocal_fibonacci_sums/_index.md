---
name: irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums
title: Two prime parameters for sparse reciprocal Fibonacci sums
desc: |
  Xiru An claims irrationality under any fixed multiplicative gap greater than
  one between consecutive Fibonacci indices. The paper also classifies the sums
  in $\mathbb Q(\sqrt5)$.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# Two prime parameters for sparse reciprocal Fibonacci sums

[[irrationality/_index|..]]

[[irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_1|theorem_1]]: An claims that $\sum_i1/F_{n_i}$ is irrational for every positive integer
sequence with $n_{i+1}\ge c n_i$ for some fixed $c>1$.

[[irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_2|theorem_2]]: An claims a classification of the sparse sums in $\mathbb Q(\sqrt5)$ by finite
unions of doubling orbits.

***

Xiru An, *Two prime parameters for sparse reciprocal Fibonacci sums*,
[manuscript](https://github.com/dawncx0825/jsp-000230-erdos-267/blob/9d132a24bbcba79abcd94dad715edd1ee8cae14c/paper/Erdos267.pdf),
4 pages, dated 18 December 2026, and the accompanying
[Lean development](https://github.com/dawncx0825/jsp-000230-erdos-267/blob/6191fbdde64e0ac722a6505a7454d3a26bc1bdb6/JSP230.lean).
The public posting of 17 December 2026 UTC identifies these revisions.
No license was found in the paper, the Lean files read or the repository
root on 2026-12-20. No file of this source is held.

**Digest.** The argument uses two primes to isolate a discrepancy between
blocks of coefficients of a signed Lambert series. It then removes
orbits of the doubling map. The printed
[[irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_1|irrationality theorem]]
has a Lean counterpart. The
[[irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_2|quadratic-field classification]]
goes further than the formal proof. Section 5 credits OpenAI Codex with
the arguments, implementation and manuscript under An's direction.

**Read status.** Claims checked. Both printed statements, selected proof
steps and the main Lean declarations were read. No proof was verified.

**Bears on.**

- [[../wiki/problems/irrationality/E0267/_index|Problem 267]] asks for
  irrationality over this full range of gaps.
