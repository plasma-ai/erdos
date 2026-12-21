---
name: integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/erdos774_uniform
title: Uniform coloring by dissociated sets
desc: |
  States that one finite palette suffices for all sets of natural numbers
  with the same positive extraction fraction.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.** In the
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/_index|JenW1N solution]],
`Erdos774.erdos774_uniform`, lines 5424–5425, states that for every real
$c>0$ there is $k\in\mathbb N$ with the following property. Suppose every
finite $B\subseteq A\subseteq\mathbb N$ contains a set $D$ of size at
least $c|B|$ whose finite subsets all have distinct sums. There is a map
$\mathbb N\to\{0,\ldots,k-1\}$ whose fibers restricted to $A$ each have
distinct finite subset sums. Taking the family of fibers gives the finite
union for infinite $A$ in
[[../wiki/problems/integer_sequences/E0774/_index|Problem 774]].

**Proof pointer.** The proof of `uniform_of_finite_estimates` (line 1852)
uses compactness to turn a failure into finite obstructions for every
number of colors. Weighted extraction and amplification by products lead
to a contradiction with the finite coloring estimate. The inputs in the
final application are `Extraction.extract_weighted` and
`finite_colouring_estimate`.

**Read status.** Claims checked on 2026-12-20 in the definitions from line
1528, the reduction and the final application through `target`. No proof
verification or replay.
