---
name: diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples
desc: |
  Roy van Rijn claims a uniform bound of $O_\varepsilon(X^\varepsilon)$
  for the number of ordered pairs of positive powerful integers at most
  $X$ with prescribed positive sum or difference.
license: CC-BY-4.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples

[[diophantine_problems/_index|..]]

[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943|erdos_943]]: Van Rijn's Lean theorem claims that the ordered representation count
including zero is bounded by $n^{o(1)}$.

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

The
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/theorem_1_1|pointwise estimate]]
uses OpenAI's joint radical bound on products of marked projective
lines for the pairs with large squarefree factors. A determinant
argument treats the rest. Taking the height equal to the target sum
gives [[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

The
[Lean development](https://github.com/royvanrijn/jacobian-research/tree/6f4b70168ca5613fe06c02062d35f09acc12c220),
registered as
[PALOMAR-2026-12-18-000012, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000012&version=1),
states the
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943|formal-conjectures bound]]
including zero. This record concerns the pair count. It does not
assess the paper's asymptotics for triples.

**License.** On 2026-12-20 the Hexagon record gave CC BY 4.0 for the
preprint and Palomar gave Apache-2.0 for the registered code. No file of
this source is held.

**Read status.** Claims checked. The Hexagon abstract and attribution,
the statement and proof of Theorem 1.1 in the TeX manuscript, and the
registered Lean statements and selected proof steps were read. The
proofs were not independently verified.

Source: <https://hexagonmath.org/abs/2612.02061v1>.
