---
name: problems/additive_combinatorics/E0875/claims/2026_11_18_howe_huffman_kohlmeyer_kruer
title: "Howe, Huffman, Kohlmeyer and Kruer on optimal gap and term exponents"
desc: |
  Determines the joint growth and gap exponents of an infinite admissible
  sequence and proves that the sharp gap bound holds from the first index.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: answered
scope: full
evidence:
- reviewed
published: 2026-11-18
submitted: null
links:
- url: https://hexagonmath.org/abs/2611.00581v1
  kind: preprint
  date: 2026-11-18
- url: https://github.com/ChanTinPing/Erdos_875_Lean/blob/efeb2bbcef57ae089828784bdc5700d366cc72f5/upstream/Jsp000726Verified.lean
  kind: formalization
  date: 2026-11-19
- url: https://github.com/TheJustinSunPrize/awards/pull/5606
  kind: record
  date: 2026-11-19
- url: https://github.com/ChanTinPing/Erdos_875_Lean/actions/runs/44484956551
  kind: record
  date: 2026-11-19
created: 2026-12-20T02:33:13Z
updated: 2026-12-22T05:01:40Z
---

***

**Claim.** Let $A=\{a_1<a_2<\cdots\}$ be an infinite set of positive
integers in which finite subsets with equal sums have equal sizes.
Put $\Delta_n=a_{n+1}-a_n$, $c_0=(5+\sqrt{17})/2$ and $p_*=2+2\sqrt2$.
Howe, Huffman, Kohlmeyer and Kruer prove that for real $p,c$ there
exists such a sequence satisfying both $a_n=O(n^p)$ and
$\Delta_n=O(n^c)$ exactly when

$$
c\ge c_0,\qquad
p\ge\begin{cases}
8c/(c-2)^2 & c_0\le c\le p_*,\\
p_* & c\ge p_*.
\end{cases}
$$

For each feasible pair they attain $a_n=o(n^p)$ and
$\Delta_n=o(n^c)$ together with $\Delta_n\le n^c$ at every $n\ge1$.
Thus $c\ge c_0$ is necessary and sufficient under both the eventual
and all-index readings of
[[problems/additive_combinatorics/E0875/_index|Problem 875]].
The greatest $\alpha$ allowing $|A\cap[1,x]|\gg x^\alpha$ for every
sufficiently large $x$ is $1/p_*=(\sqrt2-1)/2$. In the other direction
one can exceed any prescribed sequence of finite targets term by term.

Every admissible sequence has $\Delta_j>\frac14\sum_{i\le j-3}a_i$ for
infinitely many $j$, and its consecutive ratios cannot tend to one.
Both $a_n/n^2$ and $\Delta_n$ tend to infinity. The least possible
values of $\liminf\log a_n/\log n$ and $\liminf\log\Delta_n/\log n$
are $2$ and $0$, attained together.

**Depends on.**
[[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/theorem_1_1|Theorem 1.1 and its growth consequences]],
[[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1|Lemma 2.1 on large gaps]]
and
[[../library/additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/pointwise_growth|§7 on pointwise growth]].
The necessity proof in §4 uses
[[../library/integer_sequences/szemeredi_2005_long_arithmetic_progressions_sumsets_thresholds_bounds/theorem_7_1|Szemerédi and Vu's Theorem 7.1]]
at $d=5$. The restricted-sum statement was checked in arXiv
math/0507539v2 and its application verified. Its proof is taken
from the literature. Section 7 gives an independent tail argument
and cites Wang and Yang for comparison.

**Acceptance.** Plasma AI accepted the written proof in
[Hexagon 2611.00581v1](https://hexagonmath.org/pdf/2611.00581v1)
on 22 December 2026 UTC. An independent mathematical reviewer (GPT-6)
returned **refutation-failed** in the
[[problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/report|whole-claim review]].
A distinct mathematical grader (GPT-6) upheld that verdict and
[[problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/grade|graded the report]] **PASS**.
Both worked in fresh contexts that day. The review covers the full
argument and the transfer to both conventions. The
[[problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/_index|review record]]
identifies the source extracts and the two arithmetic checks. The
answer leaves finer nonpolynomial rates unspecified.

**Authorship.** The four authors acknowledge AI assistance with
developing and checking the arguments and drafting the paper. The
Hexagon record reports no part understood by a human.

**Formalization.** Chan Tin Ping, with AI assistance, submitted
`Jsp000726.erdos_875` and `Jsp000726.erdos_875_eventual` for the two
gap conventions. Both give the same closed half-line with no additional
hypothesis. The file uses zero-based enumeration, so index $n\ge1$
compares terms numbered $n+1$ and $n$ here. The proof adapts
`Erdos587.CFP.exists_delta_dyadic_full_width` from
[plby/lean-proofs](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos587/HooleyDyadicModel.lean)
for the progression step. The submitted conclusions do not include the
joint term bounds. Chan reports a successful replay on 19 November
with only `propext`, `Classical.choice` and `Quot.sound`. The
[toolchain](https://github.com/ChanTinPing/Erdos_875_Lean/blob/efeb2bbcef57ae089828784bdc5700d366cc72f5/lean-toolchain)
is Lean 4.34.1. No independent replay or formalized evidence is
recorded here.

**Dating.** Hexagon published v1 on 18 November 2026 at 06:41 UTC. The
manuscript bears the preceding day's date. The Justin Sun Prize submission
for the Lean proof opened on 19 November.
