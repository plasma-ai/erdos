---
name: analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture
desc: |
  Astra 6.2 and Shengtong Zhang claim arbitrarily large sets of positive
  integers whose cosine sums have negative excursions arbitrarily small
  relative to the square root of the set size. The manuscript and its Lean
  formalization appear together in Zhang's repository.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture

[[analysis/_index|..]]

[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/erdos_510|erdos_510]]: Negates in Lean a uniform square-root bound on the minimum cosine sum
even when it need hold only for sufficiently large sets.

[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/theorem_1|theorem_1]]: Claims that for every $\varepsilon>0$ there are arbitrarily large finite
sets $A$ of positive integers with $\sum_{a\in A}\cos(2\pi at)$ above
$-\varepsilon\sqrt{|A|}$ throughout the circle.

***

*A prime-square counterexample to Chowla's cosine conjecture*, six-page
[manuscript](https://github.com/shengtongz/chowla-cosine-counterexample/blob/23b05e1a1668ee82b595de99a9e870db95adb927/manuscript/chowla_prime_square.pdf)
in Shengtong Zhang's
[A counterexample to Chowla's cosine conjecture](https://github.com/shengtongz/chowla-cosine-counterexample/tree/23b05e1a1668ee82b595de99a9e870db95adb927),
the Lean 4 development registered on 26 November 2026 as
[PALOMAR-2026-11-26-000032 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000032&version=1).
The manuscript itself has no byline or date. The README and the entry credit
Astra 6.2, prompted by Zhang, with the argument and manuscript, and Claude
Opus 5.5 in Cursor with the Lean code under Zhang's direction. The registry
lists Zhang as author.

**License.** Apache-2.0 in the repository's `LICENSE`, read 2026-12-20 at
the revision above. The README explicitly includes the manuscript, code and
documentation. No file of this source is held.

**Digest.** The construction in
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/theorem_1|Theorem 1]]
starts from slices of an annulus and uses characters modulo a prime square
to construct weights with a uniform lower bound on their cosine sum.
Discrepancy estimates control the change on rounding to a set. The Lean
theorem `cosine_counterexample` states the qualitative conclusion. Its
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/erdos_510|consequence for large sizes]]
negates even the eventual formulation of
[[../wiki/problems/analysis/E0510/_index|Problem 510]].

**Read status.** Claims checked against p. 1, the closing argument in §6
and the top-level Lean statements and their assembly. The individual Lean
proofs were not checked and the development was not built here.
