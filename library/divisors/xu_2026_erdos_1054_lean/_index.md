---
name: divisors/xu_2026_erdos_1054_lean
title: "Erdős 1054: sums of smallest divisors"
desc: |
  Let $f(n)$ be the least positive integer whose first $k$ divisors sum
  to $n$ for some $k\ge1$, or zero if none exists. Linmiao Xu proves
  in Lean that $f(n)/n$ has infinite limsup on every set of natural
  density one.
license: MIT
created: 2026-12-22T03:14:38Z
updated: 2026-12-22T03:14:38Z
---

# Erdős 1054: sums of smallest divisors

[[divisors/_index|..]]

[[divisors/xu_2026_erdos_1054_lean/cofactor_two_lower_density_eq_even_aliquot|cofactor_two_lower_density_eq_even_aliquot]]: Xu proves that aliquot sums of even inputs and even aliquot values
have the same lower densities and the same upper densities.

[[divisors/xu_2026_erdos_1054_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1054.

[[divisors/xu_2026_erdos_1054_lean/frequently_represented_small_ratio|frequently_represented_small_ratio]]: Xu proves that $f(n)/n$ has liminf zero along the represented integers.

[[divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one|limsup_on_every_density_one]]: Xu proves that $f(n)/n$ has infinite limsup on every set of natural
density one, even when restricted to the odd members of that set.

[[divisors/xu_2026_erdos_1054_lean/quantitative_odd_sharp_second_moment_logarithmic_endpoint|quantitative_odd_sharp_second_moment_logarithmic_endpoint]]: For all real $A\ge1$ the odd $n$ with $f(n)>An$ have lower density
at least $c/[A^3(1+\log A)^4]$ with one absolute $c>0$.

[[divisors/xu_2026_erdos_1054_lean/small_ratio_count_le_cubic|small_ratio_count_le_cubic]]: Xu proves a uniform upper bound of $C\delta^3 X$ on the count of
represented $n\le X$ with $f(n)\le\delta n$.

***

Linmiao Xu, *Erdős 1054: sums of smallest divisors*,
[Lean development](https://github.com/linrock/math-proofs/tree/0917cd01090b52088aa82b09c8c84689047b8171/erdos-1054)
registered with Palomar on 5 October 2026 as
[PALOMAR-2026-10-05-000005 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-10-05-000005&version=1).
The project's `formalization.yaml` credits Xu and reports AI assistance
with the proofs, checks and preparation of the submission.

**Held source.** The
[archive](evidence/assets/erdos_1054_formalization.tar.gz) contains the
complete tree of `linrock/math-proofs` at
`0917cd01090b52088aa82b09c8c84689047b8171`. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the 21 registered theorems in `erdos-1054/` offline.

**License.** The root `LICENSE` and `erdos-1054/LICENSE` give the MIT
License for Xu's work. In `erdos-1054/`, `THIRD_PARTY.md` and the four
licenses in `third_party/` record Apache 2.0 for the material from
Formal Conjectures, Principia Math, PrimeNumberTheoremAnd and LeanArchitect.
The header of `Challenge.lean` also gives Apache 2.0. These terms were
read on 22 December 2026. The archive retains the licenses and notices.

**Digest.** For a positive integer $n$, let $f(n)$ be the least positive
$m$ whose increasing list of divisors has a nonempty initial segment of
sum $n$, or zero if there is no such $m$. Xu proves that $f(n)/n$ has
[[divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one|infinite limsup]]
on every set of density one. The proof adapts the divisor sieve and the
proof that almost all even integers are sums of two primes from
[[../wiki/problems/divisors/E1054/claims/2026_06_22_principia_math|Principia Math]].
A second moment estimate bounds the frequency of
[[divisors/xu_2026_erdos_1054_lean/quantitative_odd_sharp_second_moment_logarithmic_endpoint|large ratios]]
from below and of
[[divisors/xu_2026_erdos_1054_lean/small_ratio_count_le_cubic|small positive ratios]]
from above. Other targets give
[[divisors/xu_2026_erdos_1054_lean/frequently_represented_small_ratio|zero liminf]]
on represented inputs and compare the
[[divisors/xu_2026_erdos_1054_lean/cofactor_two_lower_density_eq_even_aliquot|densities of two sets of aliquot sums]].

**Read status.** Proof verified for the 21 targets in `Erdos1054.Palomar`
by the
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.35.0-rc2`. The
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 compares `Challenge.lean` with the problem and claim
extracts. For the additional targets it uses the descriptions in that file.

**Bears on.** [[../wiki/problems/divisors/E1054/_index|Problem 1054]].
The infinite limsup rules out $f(n)=o(n)$ even on a set of density one.
