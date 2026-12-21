---
name: problems/irrationality/E0267/claims/2026_12_17_an
title: An's two-prime argument for all index ratios
desc: |
  Xiru An claims an alternative proof, with Lean files, of irrationality for
  every fixed ratio bound $c>1$.
authors:
- Xiru An
status: claimed
claim: proved
scope: full
published: 2026-12-17
submitted: null
links:
- url: https://github.com/dawncx0825/jsp-000230-erdos-267/blob/9d132a24bbcba79abcd94dad715edd1ee8cae14c/paper/Erdos267.pdf
  kind: preprint
  date: 2026-12-17
- url: https://github.com/dawncx0825/jsp-000230-erdos-267/blob/6191fbdde64e0ac722a6505a7454d3a26bc1bdb6/JSP230.lean
  kind: formalization
  date: 2026-12-17
- url: https://github.com/TheJustinSunPrize/awards/pull/5853
  kind: discussion
  date: 2026-12-17
- url: https://github.com/TheJustinSunPrize/awards/pull/5854
  kind: discussion
  date: 2026-12-17
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Xiru An's Theorem 1 states that $\sum_i1/F_{n_i}$ is
irrational for any increasing sequence of positive integers satisfying
$n_{i+1}\ge c n_i$ for every $i$ and some real $c>1$. This covers all of
[[problems/irrationality/E0267/_index|Problem 267]], including $1<c<2$.

**Depends on.** The
[[../library/irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_1|paper and Lean proof of Theorem 1]].
The selected Lean development uses Mathlib. The author's `ATTRIBUTION.md`
credits
[[problems/irrationality/E0267/claims/2026_07_15_snyder|Snyder's earlier work]]
for the signed expansion and norm argument, and OpenAI Codex for the
alternative arguments, Lean modules and paper. An claims no priority.

**Formalization.** `JSP230.real_gap` states the real version and
`JSP230.erdos_267` uses the equivalent rational quotient condition.
The paper's stronger
[[../library/irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_2|orbit classification]]
is not claimed as formalized.

**Dating.** The two public Justin Sun Prize discussions opened at 16:54
and 18:28 UTC on 17 December 2026. The second identifies the selected
Lean revision. The manuscript is dated 18 December in Singapore.

**Standing.** Claimed. The repository's `VERIFICATION.md` reports a build
with Lean 4.31.0 and a successful LeanChecker replay on 18 December 2026
Singapore time, listing only `propext`, `Classical.choice` and `Quot.sound`
for the main results. No independent review or local replay is recorded.
