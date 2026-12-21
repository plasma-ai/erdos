---
name: problems/additive_bases/E0354/claims/2026_10_11_kohlmeyer
title: A recurrence counterexample to the every-base reading
desc: |
  Jensen Kohlmeyer claims an explicit base between one and two at which
  an irrational ratio of the coefficients allows two all-even sequences.
authors:
- Jensen Kohlmeyer
status: claimed
claim: disproved
scope: partial
published: 2026-10-11
submitted: null
links:
- url: https://github.com/JENW1N/complete-math-solutions/blob/af9feb6c310f5cea035e4ec34400c43fec01817e/proofs/erdos354/PROOF.md
  kind: preprint
  date: 2026-10-11
- url: https://github.com/JENW1N/complete-math-solutions/blob/af9feb6c310f5cea035e4ec34400c43fec01817e/proofs/erdos354/FullSolution.lean
  kind: formalization
  date: 2026-10-11
- url: https://github.com/JENW1N/complete-math-solutions/blob/af9feb6c310f5cea035e4ec34400c43fec01817e/proofs/erdos354/ParameterExistence.lean
  kind: formalization
  date: 2026-10-11
- url: https://github.com/TheJustinSunPrize/awards/pull/5000
  kind: discussion
  date: 2026-10-11
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Kohlmeyer claims that for some $1<\gamma<2$ and positive
$\alpha,\beta$ of irrational ratio, every $\lfloor\alpha\gamma^n\rfloor$
and $\lfloor\beta\gamma^n\rfloor$ with $n\ge0$ is even. Thus sums of
distinct indexed occurrences miss all odd integers.

**Covers.** This would answer the second question of
[[problems/additive_bases/E0354/_index|Problem 354]] negatively under the
every-base reading. It gives another example after
[[problems/additive_bases/E0354/claims/2026_09_20_geneson|Geneson's]].
The package credits the base-two result to Kohlmeyer and Kruer and the
some-base result to Kitamura.

**Depends on.** The
[[../library/additive_bases/kohlmeyer_2026_mathematical_scope_proof_erdos_354/universal_counterexample|recurrence construction]]
uses a root of $x^6-x^5-x^4-x^3-x^2-x-1$ to force the parity obstruction.
Kohlmeyer credits Codex with assistance.

**Dating.** The note is dated 10 October 2026. The public prize submission
linking the construction and Lean files was posted on 11 October UTC.

**Standing.** The author's verification record of 11 October reports a
successful Lean check. The statement and argument were read here without
independent verification or replay.
