---
name: primes/lee_2026_erdos_problem_1139_unbounded_gaps
desc: |
  Bruce Lee's Lean development claims an infinite limsup for the gaps
  between consecutive integers with at most two prime factors, divided by
  the logarithm of the index. It uses a sieve and the Chinese remainder
  theorem.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# primes/lee_2026_erdos_problem_1139_unbounded_gaps

[[primes/_index|..]]

[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|erdos_1139]]: States that the gaps in the sequence of positive integers with at most
two prime factors exceed every fixed multiple of the logarithm of the
index infinitely often.

***

Bruce Lee, *Erdős Problem 1139: unbounded gaps between integers with at most
two prime factors*,
[Lean development](https://github.com/BruceLoveLee000/erdos-lean-proofs/tree/f63ced2fab6b2d90dd3cca59f0efad7f7208c702/palomar/erdos1139),
version registered as
[PALOMAR-2026-11-24-000011](https://palomar-registry.org/entry?id=PALOMAR-2026-11-24-000011&version=1)
on 24 November 2026. This is the Mathlib port in Lean 4.35.0.

**License.** Apache-2.0 in the repository's `LICENSE` and the header of
`Erdos1139/Proof.lean`, read on 20 December 2026. No file is held.

**Digest.** For
[[../wiki/problems/primes/E1139/_index|Problem 1139]],
[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|erdos_1139]]
claims the full gap result. Lee's construction forces two prime factors in
a proper divisor of each integer in a long interval. It averages the small
prime assignments and uses second moments for groups of larger primes.
The metadata credits Liam Price's earlier posting of the result.

**Read status.** Claims checked. The theorem, its challenge, the last step
of the proof and the account of the construction were read on 20 December
2026. The development was not built or replayed here.
