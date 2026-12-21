---
name: additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes
title: Disproof of the logarithmic bound for additive complements to the primes
desc: |
  Two versions of a Lean formalization by ovolee37 of Radomskii's negative
  answer to the second question of Problem 32. Both claim that a complement
  of the primes cannot have counting function $O(\log N)$.
license: unstated
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# Disproof of the logarithmic bound for additive complements to the primes

[[additive_bases/_index|..]]

[[additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes/oma_disproof|oma_disproof]]: States in Lean that no set with $O(\log N)$ positive elements up to $N$
represents every sufficiently large integer when added to the primes.

***

The account ovolee37, *Disproof of the O(log N) bound for additive complements
to the primes (Erdős Problem 32)*. The two postings of the Lean proof cite
Artyom Radomskii, [arXiv:2610.14127](https://arxiv.org/abs/2610.14127).
Neither names a human author.

- [open-math-agents](https://github.com/lefttosolve2/open-math-agents/blob/f8bdecfd0389c8c274781f08cbf6b5fc3ba678cf/proofs/Erdos32.erdos_32.variants.log_bound.lean),
  commit dated 28 November 2026. The theorem negates the type of a declaration
  imported from formal-conjectures.
- [Goldbach Research](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8bf800a0b1c037d2f42eb4e520d2fd48e4015666/lean/Conjectures/Cuts/Refuted7a1545e802587f6f53de3e5.lean),
  task `L-erdos-p32-v2`, commit dated 3 December 2026. Its header identifies
  the first file as its source. This adaptation defines the question locally
  and imports only Mathlib.

**Result.**
[[additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes/oma_disproof|OMA.disproof]]
uses a sieve to find an integer missed by all the proposed translates of the
primes.

**License.** Read on 2026-12-20. The first file has no license notice. The
second file's header gives Apache-2.0 for the original and for the definition
from formal-conjectures. The repository licenses were not read. No file of
this source is held.

**Read status.** Claims checked. The declarations, relevant definitions and
final proof steps were read in the two files. Neither version was built.

**Bears on.**

- [[../wiki/problems/additive_bases/E0032/_index|Problem 32]], the proposed
  logarithmic bound.
