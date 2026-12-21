---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization
title: "JSP-000125 (Erdős Problem #117) — Lean 4 Formalization"
desc: |
  The account haoruilee gives a Lean development of Lecomte's sharp
  growth estimate for the Abelian covering number.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# JSP-000125 (Erdős Problem #117) — Lean 4 Formalization

[[group_theory/_index|..]]

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit|erdos_117_root_limit]]: The development states that the $n$th root of the universal Abelian
covering number tends to $\sqrt2$.

[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|erdos_117_sharp_asymptotic]]: The Lean development states an error bound for $\log_2 h(n)-n/2$
uniform in positive integers $n$.

***

The account haoruilee,
[JSP-000125](https://github.com/haoruilee/jsp-000125-lean/tree/ca62cb920c4a51497adeec564af638ab44616fb9),
Lean 4.34.1, as linked by the
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5818)
of 14 December 2026. The README credits Lecomte's
[August preprint](https://arxiv.org/abs/2608.20507v1)
and identifies reused components of OpenAI's algebra development.
The project's
[formalization metadata](https://github.com/haoruilee/jsp-000125-lean/blob/717fd3a8716e3e853f0637217368984ce554594b/formalization.yaml)
notes the use of AI coding agents.

The development states both
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|the logarithmic estimate]]
and
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit|the root limit]]
for [[../wiki/problems/group_theory/E0117/_index|Problem 117]].

**License.** The repository LICENSE and the header of `JSP000125/Main.lean`
give Apache-2.0, read 20 December 2026. No file of this source is held.

**Read status.** Claims checked on 20 December 2026 against the definitions
and main theorems. Only the final deductions were read for the argument.
No proof was verified or replayed here.
