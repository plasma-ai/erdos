---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results
title: "Epoch AI: LeanOpenProblems results"
desc: |
  Epoch AI collects Lean submissions for FrontierMath Erdős and OEIS Open.
  Its December experiments report proofs on logarithmic representation
  counts, lines, unit circles and infinite graphs, and disproofs on extremal
  numbers and Sidon subsets of squares.
license: unstated
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

# Epoch AI: LeanOpenProblems results

[[discrete_geometry/_index|..]]

[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_101|erdos_101]]: Epoch AI reports a Lean proof by GPT-6.2 Astra of the subquadratic
bound for four-point lines when no five points are collinear.

[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_104|erdos_104]]: Epoch AI reports a Lean proof that the maximum number of unit circles
through at least three points of an $n$-point planar set is $o(n^2)$.

[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_595|erdos_595]]: Epoch AI reports a Lean proof that some infinite graph with no four-clique
forces a monochromatic triangle in every countable edge coloring.

[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_66_gpt_6_2_astra|erdos_66_gpt_6_2_astra]]: Two Lean submissions in Epoch AI's GPT-6.2 Astra evaluation claim a set
whose ordered count of two summands is asymptotic to $(\log n)/4$.

[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_66_gpt_6_3_astra|erdos_66_gpt_6_3_astra]]: A Lean submission in Epoch AI's GPT-6.3 Astra evaluation claims a set
whose ordered count of representations as a sum of two terms is
asymptotic to $\log n$.

[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_713|erdos_713]]: Epoch AI reports a Lean disproof of the pure-power asymptotic for
bipartite graphs with at least two edges, using a graph on 735 vertices.

[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_773|erdos_773]]: Epoch AI reports a disproof of the assertion that the first N squares
have Sidon subsets of size at least N to the power 1 minus epsilon for
every fixed positive epsilon and all sufficiently large N.

***

Epoch AI,
[*LeanOpenProblems-results*](https://github.com/epoch-research/LeanOpenProblems-results)
(2026). The FrontierMath Erdős benchmark uses 68 problems selected by Thomas
Bloom. Tom Adamczewski's Epoch AI report
[*Testing the limits of inference scaling for research mathematics*](https://epoch.ai/publications/inference-scaling-research-mathematics)
(16 December 2026, Figure 7) singles out six problems or parts. The Lean
files below have no personal byline.

**Versions.** The Internet Archive
[records access on 9 December](https://web.archive.org/web/20261209001913/https://github.com/epoch-research/LeanOpenProblems-results/blob/f02efd9a8c5fc6a735d2a90c33e24f7278ce0ffc/runs/bloom68-ultima-e1dhs43ykrmakree/Erdos1.erdos_1/Submission/Spec.lean)
to a file in the public repository. The GitHub
[activity log](https://github.com/epoch-research/LeanOpenProblems-results/activity)
records that `tadamcz` pushed
[`bc034f99`](https://github.com/epoch-research/LeanOpenProblems-results/tree/bc034f995df7176a1a44199f665f936b18ea0d17)
on 10 December 2026 at 17:35:22 UTC. A
[13 December archive capture](https://web.archive.org/web/20261213043607/https://github.com/epoch-research/LeanOpenProblems-results/tree/main/runs/oeis-full-50usd-ant-j0j0g4uzligm1k41/oeis_179537_conjecture_sun_part2a_mod_n)
shows that revision at the head of the default branch. The log dates the
force push of
[`9f7bce57`](https://github.com/epoch-research/LeanOpenProblems-results/tree/9f7bce5769f3c52be76f6c16f649bb44257c601e)
to 15 December at 16:59:57 UTC. In each of the six GPT-6.2 Astra folders
below, only `info.json` differs between these revisions. The submission and
verifier files are unchanged, including at the
[15 December merge](https://github.com/epoch-research/LeanOpenProblems-results/tree/92d87bf2d98fbdde7027ff6ad7e0bdaddcd1a4fb)
at 17:54:26 UTC, which also carries GPT-6.3 Astra submissions.

**The submissions.** The README groups the GPT-6.2 Astra experiments under
`runs/bloom68-gpt62astra-…`. In each example `Spec.lean` states the question
and its negation. One direction has a proof term and the other a `sorry`
placeholder. The 10 December posting records a pass from Epoch's verifier
for each of these GPT-6.2 Astra submissions.

- In `swarm32`, members 9 and 19 claim a set whose ordered count of
  representations of $n$ as a sum of two elements, divided by $\log n$,
  tends to $1/4$ in [[../wiki/problems/additive_bases/E0066/_index|Problem 66]].
  The separate GPT-6.3 Astra submission of 15 December claims the limit $1$.
- In `long-trajectory`, the two plane geometry submissions claim $o(n^2)$
  bounds for the number of four-point lines when no five points are
  collinear ([[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]])
  and of unit circles through at least three points
  ([[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]]).
- In `attempts`, attempt 1 claims an infinite $K_4$-free graph whose edges
  cannot be covered by countably many triangle-free subgraphs
  ([[../wiki/problems/set_theory/E0595/_index|Problem 595]]).
- In `attempts`, attempt 15 claims a 735-vertex bipartite counterexample to
  the pure-power asymptotic in
  [[../wiki/problems/extremal_graph_theory/E0713/_index|Problem 713, part (i)]].
  This leaves the rationality question aside.
- In `swarm32`, member 25 claims a disproof of the $N^{1-o(1)}$ estimate
  for the largest Sidon subset of the first $N$ positive squares in
  [[../wiki/problems/additive_bases/E0773/_index|Problem 773]].

**License.** The repository root has no license file at the versions above.
The README and `Spec.lean` files read on 2026-12-20 give no terms for the
submissions. The report's metadata, read the same day, gives CC BY 4.0
for the report. No file of this source is held.

**Read status.** Claims checked against the eight `Spec.lean` files on
2026-12-20. The top-level proof terms, the README, the six GPT-6.2 Astra
verdicts, the version records and the report's account of these problems
were read. The imported proofs were not verified. Nothing was built or
replayed here.
