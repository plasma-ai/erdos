---
name: ramsey_theory/howe_et_al_2026_size_ramsey_numbers_high_average_degree
desc: |
  Claims that the ratio of the two-color size Ramsey number to the edge
  count grows faster than linearly in the density, uniformly over finite
  graphs of positive order.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# ramsey_theory/howe_et_al_2026_size_ramsey_numbers_high_average_degree

[[ramsey_theory/_index|..]]

[[ramsey_theory/howe_et_al_2026_size_ramsey_numbers_high_average_degree/theorem_1_1|theorem_1_1]]: Claims a function $f$ with $f(C)/C\to\infty$ such that
$\hat R(G)>f(C)e(G)$ whenever $C$ is sufficiently large and
$e(G)\ge Cv(G)>0$.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Size Ramsey
numbers at high average degree*,
[Hexagon 2611.00762v1](https://hexagonmath.org/2611.00762v1),
21 November 2026. The
[authors' repository](https://github.com/Ghuffy1/erdos911-lean)
includes the paper and a Lean development. The acknowledgments credit
OpenAI's ChatGPT and Codex with assistance.

**License.** The Hexagon record, read 2026-12-20, lists CC BY 4.0.
No general license for the authors' Lean code was found. The copied
size Ramsey definition carries an Apache-2.0 header. No file of this
source is held.

**Digest.**
[[ramsey_theory/howe_et_al_2026_size_ramsey_numbers_high_average_degree/theorem_1_1|Theorem 1.1]]
claims a uniform lower bound answering
[[../wiki/problems/ramsey_theory/E0911/_index|Problem 911]] affirmatively.
The proof separates degree ranges and uses the diversity of connected
components to handle targets with many different component types.

**Read status.** Claims checked. The statement, parts of the proof in
Section 9 and the top-level Lean declarations were read on 2026-12-20.
The proof was not independently verified and the code was not built.
