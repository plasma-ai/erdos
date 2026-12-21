---
name: integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635
desc: |
  Arun claims a subexponential saving in the error term for the half-density
  bound in Problem 635 and reports exact values for the case t = 2.
license: CC-BY-4.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635

[[integer_sequences/_index|..]]

[[integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/section_7_item_3|section_7_item_3]]: Reports the exact maximum for every N from 2 through 10,000 and for three
further values through one million.

[[integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/theorem_1|theorem_1]]: States a uniform upper bound with an explicit threshold and an error of
order at most N exp(−0.57 sqrt(log N)) for fixed t.

***

Rohan Arun, *An Elementary Subexponential Quantitative Upper Bound for Erdős
Problem #635*, December 2026, 8 pp., with Lean, Python and C++ files.
[Release v1.0.0](https://github.com/rohanarun/erdos-635-sharper-bound/releases/tag/v1.0.0),
4 December 2026.

**The argument.** A forbidden pair is an edge in a graph on the first $N$
positive integers. An admissible set meets each clique in at most one point.
Arun assigns weights to cliques centered at odd numbers and estimates the
cost of covering the remaining vertices. He claims an error smaller than
$N/(\log N)^k$ for every fixed $k>0$ in
[[integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/theorem_1|Theorem 1]].
For $t=2$ he also reports
[[integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/section_7_item_3|exact finite values]]
using integral covers and separate computations.

**License.** The release's `CITATION.cff` and `.zenodo.json` list CC BY 4.0
for the preprint, read 2026-12-20. No file of this source is held.

**Read status.** Claims checked in the release PDF, pp. 1–2 and 7. The proof
outline, selected Lean declarations and the C++ checks were read for their
scope. No proof was verified or computation repeated.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0635/_index|#635]] asks for the
  maximum and a half-density bound. The theorem addresses the second
  question and the computations concern particular maxima.
