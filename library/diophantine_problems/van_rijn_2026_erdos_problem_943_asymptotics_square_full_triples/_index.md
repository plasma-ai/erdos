---
name: diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples
desc: |
  Roy van Rijn proves the $n^{o(1)}$ upper bound for sums of two
  powerful numbers in Lean. His manuscript also claims a uniform
  bound for differences.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:14:38Z
---

# diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples

[[diophantine_problems/_index|..]]

[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943|erdos_943]]: Van Rijn proves in Lean that the number of ordered representations of
$n$ as a sum of two powerful numbers, including zero, is at most $n^{o(1)}$.

[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 943.

[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/theorem_1_1|theorem_1_1]]: Van Rijn claims a bound uniform in the target $N$ for both signs of
$a\pm b=N$ with positive powerful $a,b\le X$.

***

Roy van Rijn, *Erdős Problem 943 and the Asymptotics of Square-Full
Triples*, [Hexagon 2612.02061v1](https://hexagonmath.org/abs/2612.02061v1),
14 December 2026. Hexagon names van Rijn as contributor and credits
OpenAI ChatGPT and Codex with assistance. The
[TeX manuscript](https://github.com/royvanrijn/jacobian-research/blob/7afa479e065ce9614531b2d6dc581cc9b652db44/unpublished/square-full-sums-and-triples/main.tex)
of 13 December bears the title *Square-full sums, differences and additive
triples*. The two abstracts state the same bound. The theorem number and
proof below refer to the TeX manuscript.

The manuscript's
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/theorem_1_1|pointwise estimate]]
uses OpenAI's joint radical bound on products of marked projective
lines for the pairs with large squarefree factors. A determinant
argument treats the rest. Taking the height equal to the target sum
gives [[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

Van Rijn's
[Lean development](https://github.com/royvanrijn/jacobian-research/tree/6f4b70168ca5613fe06c02062d35f09acc12c220),
registered as
[PALOMAR-2026-12-18-000012, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000012&version=1),
proves the
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943|formal-conjectures bound]]
for sums, including zero. The README credits ChatGPT and Codex with
writing the Lean code under van Rijn's direction.

**Held source.** The
[archive](evidence/assets/erdos_943_formalization.tar.gz) contains the
entire tree of `royvanrijn/jacobian-research` at
`6f4b70168ca5613fe06c02062d35f09acc12c220`, including `LICENSE`
(Apache-2.0, read 2026-12-22). The
[replay script](evidence/util/replay.sh) fetches the dependencies at
the manifest revisions and checks the proof offline. The Hexagon
record gave CC BY 4.0 for the preprint on 2026-12-20. No copy of the
preprint is held.

**Read status.** Claims checked against the Hexagon abstract and
attribution, Theorem 1.1 and its proof in the TeX manuscript, and the
registered Lean files. The
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/verify/replay_receipt|kernel replay]]
and
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish the registered sum bound. Their conclusions
do not extend to the difference or fixed-dimension estimates or to
the asymptotics for triples.

Source: <https://hexagonmath.org/abs/2612.02061v1>.
