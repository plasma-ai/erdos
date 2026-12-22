---
name: integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth
desc: |
  Proves in Lean that every good sequence eventually exceeds every fixed
  power of its index, a negative answer to Problem 1101, part one.
license: reserved
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:39:11Z
---

# integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth

[[integer_sequences/_index|..]]

[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/_index|evidence/]]: Reproduction files and review records for the polynomial question of Problem
1101.

[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|superpolynomial]]: For each good sequence and each natural k, the nth modulus eventually
exceeds the kth power of n.

***

JenW1N, *Erdős 1101, part one. Good sieves require superpolynomial growth*,
[Conjectures.io result](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d),
submitted and verified on 13 December 2026. Conjectures.io credits only
the account. The
[[../wiki/problems/integer_sequences/E1101/claims/2026_12_13_kruer_kohlmeyer|claim page]]
explains the attribution to Liam Kruer and Jensen Kohlmeyer.

**Digest.** The
[Lean solution](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution)
uses Fourier estimates and a lattice argument to locate long blocks of
excluded integers if $u_n\le n^k$ infinitely often. The
[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|growth theorem]]
rules this out for every good sequence.

**License.** No license appears in the Lean file read on 2026-12-20.
The
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|Conjectures.io card]]
records the [terms](https://conjectures.io/terms) read on 2026-10-14.
They license the submission to Conjectures.io alone. No copy of the
submission is held. The separate
[comparison statements](evidence/assets/comparator/Challenge.lean)
use definitions from formal-conjectures under the accompanying
[Apache License 2.0](evidence/assets/comparator/LICENSE), read 2026-12-22.

**Reproduction.** Plasma AI checked the
[solution file](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution/download)
retrieved on 20 December 2026 (13,439 lines, 592,275 bytes). A fresh
request on 22 December returned HTTP 522. The
[replay script](evidence/util/replay.sh) requires the download to be
available again. Its [assembler](evidence/util/assemble.py) wraps the
file unchanged in the task's namespace and prepares a reduced project
on the task's Lean `v4.35.0-rc2`.

**Read status.** Proof verified for the growth theorem and the negative
answer. The
[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/replay_receipt|kernel replays]]
and
[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 cover both declarations.

**Bears on.** The result answers the first question of
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]] in the
negative, even for polynomial bounds along a subsequence.
