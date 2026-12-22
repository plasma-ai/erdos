---
name: primes/lee_2026_erdos_problem_1139_unbounded_gaps
desc: |
  Bruce Lee's Lean proof gives an infinite limsup for the gaps between
  consecutive positive integers with at most two prime factors counted
  with multiplicity, divided by the logarithm of the index.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:05:59Z
---

# primes/lee_2026_erdos_problem_1139_unbounded_gaps

[[primes/_index|..]]

[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|erdos_1139]]: For every $B>0$ infinitely many consecutive gaps in the sequence of
positive integers with at most two prime factors counted with
multiplicity exceed $B$ times the logarithm of the index.

[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1139.

***

Bruce Lee, *Erdős Problem 1139: unbounded gaps between integers with at most
two prime factors*,
[Lean development](https://github.com/BruceLoveLee000/erdos-lean-proofs/tree/f63ced2fab6b2d90dd3cca59f0efad7f7208c702/palomar/erdos1139),
version registered as
[PALOMAR-2026-11-24-000011](https://palomar-registry.org/entry?id=PALOMAR-2026-11-24-000011&version=1)
on 24 November 2026. This is the Mathlib port in Lean 4.35.0.
The metadata credits GPT-6.2-sol with the argument and Claude with the
statement comparison, ports and documentation.

**Held source.** The
[archive](evidence/assets/erdos_1139_formalization.tar.gz) holds the full
tree of `BruceLoveLee000/erdos-lean-proofs` at
`f63ced2fab6b2d90dd3cca59f0efad7f7208c702`. The registered project is
in `palomar/erdos1139/`. The repository's `LICENSE` and the header of
`Erdos1139/Proof.lean` give Apache-2.0 (read 20 December 2026). The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the port offline.

**Digest.** For
[[../wiki/problems/primes/E1139/_index|Problem 1139]],
[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|erdos_1139]]
proves the full gap result. Lee's construction forces two prime factors in
a proper divisor of each integer in a long interval. It averages the small
prime assignments and uses second moments for groups of larger primes.
The metadata credits Liam Price's earlier posting of the result.

**Read status.** Proof verified for the registered theorem. The
[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/verify/replay_receipt|kernel replay]]
and
[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the unconditional result with multiplicity.
The separate version on Lean 4.33.1 was outside the check.
