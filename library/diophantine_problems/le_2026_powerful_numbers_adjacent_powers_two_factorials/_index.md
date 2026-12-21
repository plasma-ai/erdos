---
name: diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials
desc: |
  Hieu Le's Lean development claims the four finiteness statements of
  Problem 936 via an integer inequality derived from OpenAI's abc proof.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials

[[diophantine_problems/_index|..]]

[[diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials/erdos_936|erdos_936]]: Le claims eventual failure of powerfulness for $2^n\pm1$ and $n!\pm1$
by bounding a number with a powerful neighbor in terms of its radical.

***

Hieu Le, *Powerful numbers adjacent to powers of two and factorials
(Erdős 936)*,
[Lean 4.36.0 development](https://github.com/hieu-lee/erdos-936/tree/1893707fcb3da1fa864d958aeed722134f4b2e5e),
revision dated 14 December 2026 and registered on 18 December as
[PALOMAR-2026-12-18-000095, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000095&version=1).

The
[[diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials/erdos_936|four theorems]]
apply the same inequality to the neighbors of powers of two and of
factorials in
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].
The README credits Kearney's earlier release. Le obtains the constant
form of abc through
[legendre-conjecture](https://github.com/hieu-lee/legendre-conjecture/tree/1680a3e1309e6916de330abef9c2d8221d79ec18)
and
[Mark Vladimir Prizmic's port](https://github.com/markprizmic1-source/openai-math-lean436/tree/0a39fb52b8a2f36603dd3e776b2a05e86658d0e1)
of OpenAI's Lean development.

**License.** The repository's `LICENSE` and README, read on 2026-12-20,
give Apache-2.0. No file of this source is held.

**Read status.** Claims checked in `Solution.lean`. The import and the
theorem in `CheckedAbc.lean` were read. The port was not examined and no
Lean proof was built or replayed here.

Source: <https://github.com/hieu-lee/erdos-936>.
