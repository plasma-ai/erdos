---
name: additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i
title: A Lean refutation of Erdős Problem 876 (i)
desc: |
  A Lean development by the account ssmele claims the impossibility of
  eventual gaps below the index, following Korsky's linear case.
license: unstated
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# A Lean refutation of Erdős Problem 876 (i)

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i/erdos_876_parts_i_disproved|erdos_876_parts_i_disproved]]: The Lean submission negates the existence of an infinite sum-free set
whose $n$th gap stays below $n$ for all large $n$.

***

**Source.** GitHub account `ssmele`,
[A Lean refutation of Erdős Problem 876 (i)](https://github.com/ssmele/learning_on_lean/tree/5bd1e1c612a67b3aaabf3350d77df310c6860367/erdos876-disproof),
revision dated 1 December 2026. The
[submission](https://github.com/lefttosolve2/open-math-agents/pull/174677)
also appears as a
[single Lean file](https://github.com/lefttosolve2/open-math-agents/blob/a243d5d/proofs/Erdos876.erdos_876.parts.i.lean).
The README credits Claude with writing the Lean code.

**Digest.** The
[[additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i/erdos_876_parts_i_disproved|final theorem]]
specializes Korsky's argument to $F=1$ and uses the completeness theorem
of Bergelson and Simmons. The README describes two changes to the
divisibility argument it calls Proposition 3.3, applying it to the terms
$a_{4n}$ themselves and using $n=d+d\lfloor d/(16K)\rfloor$ in place of
$n=d^2$. These remarks refer to the manuscript the README cites.
[[additive_combinatorics/korsky_2026_integral_criterion_gaps_sum_free_sequences/_index|Hexagon v1]]
has a different argument at Lemma 3.2, p. 4, using $n=4w_d$.

**License.** The submission retains Will Blair's MIT notice for the
adapted Problem 254 material. No general license for the new work was
found in the README or submission header on 20 December 2026. No file
is held.

**Read status.** Claims checked on 20 December 2026 against the submission
and the formal-conjectures statement it negates. The README, header and
final proof were read for dependencies. The earlier manuscript was not
compared and no proof was verified or built here.

**Bears on.** This addresses the second question of
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]]
for all sufficiently large indices.
