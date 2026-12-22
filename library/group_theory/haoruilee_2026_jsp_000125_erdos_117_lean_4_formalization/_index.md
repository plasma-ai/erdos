---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization
title: "JSP-000125 (Erdős Problem #117) — Lean 4 Formalization"
desc: |
  The account haoruilee formalizes Guillaume Lecomte's estimate for
  Abelian covers in Lean. The proof gives the exponential base $\sqrt2$
  for all groups, finite or infinite.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T04:33:25Z
---

# JSP-000125 (Erdős Problem #117) — Lean 4 Formalization

[[group_theory/_index|..]]

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_is_least|erdos117_h_is_least]]: The infimum defining $h(n)$ is itself a valid universal bound
on the number of Abelian subgroups needed for a cover.

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_univ_eq|erdos117_h_univ_eq]]: The universal Abelian covering number has the same value in every
Lean universe, even when the groups are infinite.

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit|erdos_117_root_limit]]: The Lean proof shows that the $n$th root of the universal Abelian
covering number tends to $\sqrt2$.

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|erdos_117_sharp_asymptotic]]: The Lean proof bounds $|\log_2 h(n)-n/2|$ by a constant times
$\sqrt n\,(\log_2(n+2))^3$ for every integer $n\ge1$.

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 117.

***

The account haoruilee,
[JSP-000125](https://github.com/haoruilee/jsp-000125-lean/tree/ca62cb920c4a51497adeec564af638ab44616fb9),
Lean 4.34.1, as linked by the
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5818)
of 14 December 2026. The
[formalization metadata](https://github.com/haoruilee/jsp-000125-lean/blob/717fd3a8716e3e853f0637217368984ce554594b/formalization.yaml)
credits Guillaume Lecomte for the mathematical result and records the
use of AI coding agents under haoruilee's direction.

**Results.** The
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|logarithmic estimate]]
and
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit|root limit]]
are the two conclusions of Theorem 2.2 on page 3 of
[Lecomte's August preprint](https://arxiv.org/abs/2608.20507v1).
The README and the comments in `JSP000125/Main.lean` call them Theorem
1.1 and Corollary 1.2. The
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_is_least|least-bound theorem]]
and
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_univ_eq|equality across universes]]
identify the function being estimated with the one in
[[../wiki/problems/group_theory/E0117/_index|Problem 117]].

**Held source.** The
[archive](evidence/assets/erdos_117_formalization.tar.gz) contains the
complete [18 December 2026 revision](https://github.com/haoruilee/jsp-000125-lean/tree/717fd3a8716e3e853f0637217368984ce554594b)
of `haoruilee/jsp-000125-lean`. It retains all 21 files of the proof
revision `ca62cb920c4a51497adeec564af638ab44616fb9` unchanged and adds
`formalization.yaml`, a verification workflow and a verification report.
The
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/_index|reproduction instructions]]
describe the comparison statements and offline checks.

**License.** The archive includes five unchanged algebra modules from
[OpenAI's Lean library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI),
the source notices and `THIRD_PARTY.md`. The repository `LICENSE`, the
header of `JSP000125/Main.lean` and the
[OpenAI license](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/LICENSE)
give Apache-2.0 (read 22 December 2026).

**Read status.** Proof verified for `erdos_117_sharp_asymptotic`,
`erdos_117_root_limit`, `erdos117H_isLeast` and `erdos117H_univ_eq` in
`JSP000125` by the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.34.1` and the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. Three of the five OpenAI modules entered the
solution build. The lower bound `erdos117H_lower_bound` occurs as a
proof dependency. Its statement had no separate comparison. The checks
cover the estimate for the unrestricted group class. They leave the
best error term and exact values for general $n$ unresolved.
