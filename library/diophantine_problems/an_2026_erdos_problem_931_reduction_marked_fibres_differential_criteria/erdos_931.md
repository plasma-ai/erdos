---
name: diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/erdos_931
title: An's Lean theorem on equal sets of prime factors
desc: |
  The Lean theorem claims finiteness for every fixed pair of lengths
  $k_1\ge k_2\ge3$, permitting adjacent blocks.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/_index|An's Lean development]],
`JSP773.erdos_931` in `JSP773/Solution.lean` states that for all natural
$k_1,k_2$ with $3\le k_2\le k_1$, only finitely many pairs of natural
numbers $(n_1,n_2)$ satisfy $n_1+k_1\le n_2$ and equality of the sets of
prime divisors of $\prod_{i=1}^{k_1}(n_1+i)$ and
$\prod_{j=1}^{k_2}(n_2+j)$. Zero is allowed as an index $n_i$.

**Proof pointer.** The final declaration uses `erdos931_of_halves`,
which combines the equal-length and unequal-length exclusions.
`JSP773/Unconditional.lean` invokes OpenAI's linear forms, function
field and height results. The target itself takes no conjecture or finite
certificate as a hypothesis.

**Read status.** Claims checked. The target and its use in
`verification/Original.lean` were compared on 2026-12-20 with the main
question in formal-conjectures. The imported proofs were not audited or
replayed here.
