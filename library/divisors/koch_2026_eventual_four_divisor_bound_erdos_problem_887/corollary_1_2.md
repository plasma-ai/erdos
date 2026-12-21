---
name: divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/corollary_1_2
title: Corollary 1.2
desc: |
  Koch claims that for every fixed $C>0$ all sufficiently large $n$ have
  at most four divisors in the open fourth-root interval.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/_index|Koch]],
Section 1.1, p. 4, and Section 21, Corollary 1.2, pp. 116–117.

**Statement.** Koch claims that for every $C>0$ there exists $N(C)$ such
that, for every integer $n\ge N(C)$, the number of divisors $d$ of $n$
satisfying $\sqrt n<d<\sqrt n+Cn^{1/4}$ is at most four.

**Proof pointer.** The final argument invokes Theorem 3.48 to construct a
normalized configuration from an unbounded sequence with at least five
divisors. Theorem 1.1 is invoked to exclude it by way of Theorem 20.3.

**Formalization.** In `Erdos887/Formalization.lean`,
`Paper_Corollary_1_2_Final` of release 1.0.0 takes an
`ExternalReconstructionSource`. The same hypothesis occurs in the
[release 1.1.0 file](https://github.com/jarekkoch-hub/erdos887-lean/blob/v1.1.0/Erdos887/Formalization.lean)
in `erdos_887_parts_i_answer_four` and `erdos_887_parts_ii`. It packages
the extraction and reconstruction steps. The latter theorem chooses four
for the existential bound.

**Read status.** Claims checked. Read the statement, the final
contradiction and these Lean declarations on 2026-12-20. The
reconstruction and obstruction arguments were not verified here.

**Bears on.** The manuscript claims the whole of
[[../wiki/problems/divisors/E0887/_index|Problem 887]]. The Lean implication
alone does not give that conclusion.
