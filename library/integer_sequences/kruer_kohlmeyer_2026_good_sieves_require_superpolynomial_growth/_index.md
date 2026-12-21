---
name: integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth
desc: |
  States in Lean that every good sequence eventually exceeds every fixed
  power of its index, a negative answer to Problem 1101, part one.
license: reserved
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth

[[integer_sequences/_index|..]]

[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|superpolynomial]]: For each good sequence and each natural k, the nth modulus eventually
exceeds the kth power of n.

***

Liam Kruer and Jensen Kohlmeyer (account JenW1N), *Erdős 1101, part one.
Good sieves require superpolynomial growth*,
[Conjectures.io result](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d),
13 December 2026. The record credits only the account.

The
[Lean solution](https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution)
uses Fourier estimates to locate long blocks of excluded integers if
$u_n\le n^k$ infinitely often. The
[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|growth theorem]]
implies the negative answer to the first question of
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]].

**License.** No license appears in the Lean file read on 2026-12-20.
The
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|Conjectures.io card]]
records the site's [terms](https://conjectures.io/terms) as read on
2026-10-14. They license the file to the site alone. No file of this
source is held.

**Read status.** Claims checked in the solution, with its opening definitions
and concluding argument. The site's check and review were read. The proof
was not rebuilt or replayed.
