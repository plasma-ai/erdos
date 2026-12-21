---
name: problems/discrepancy/E0176/claims
desc: |
  The 6 claim pages of Problem 176, one per claimant's result.
  The problem's standing derives from them.
tags: []
sources: []
created: 2026-10-07T07:13:08Z
updated: 2026-12-20T02:33:13Z
---

# problems/discrepancy/E0176/claims

[[problems/discrepancy/E0176/_index|..]]

[[problems/discrepancy/E0176/claims/2026_06_21_kitamura|2026_06_21_kitamura]]: Kenta Kitamura's Lean 4 development, prepared with Codex and ChatGPT, proves
$N(k,2)\le\lfloor 2(k^2-1)(k-1)(2k+1)/(k-3)\rfloor+1$ for every $k\ge5$. So
$N(k,2)=O(k^3)$, and the displayed question $N(k,2)\le C^k$ has the answer
yes.

[[problems/discrepancy/E0176/claims/2026_06_23_kitamura|2026_06_23_kitamura]]: Kenta Kitamura's Lean 4 development, prepared with Codex and ChatGPT, proves
$N(k,\sqrt k)\le\lfloor\frac43(k^2-k+1)(k-1)(k(k-1)+1)\rfloor+1$ for every
$k\ge2$. So $N(k,\sqrt k)=O(k^5)$, and the displayed question
$N(k,\sqrt k)\le C^k$ has the answer yes.

[[problems/discrepancy/E0176/claims/2026_09_30_aitobit|2026_09_30_aitobit]]: AItoBit claims $N(k,2)\le50k^3$ for all $k\ge2$ and a cubic bound at
every fixed fraction $0\le c<1$ of the square-root threshold.

[[problems/discrepancy/E0176/claims/2026_10_06_openai|2026_10_06_openai]]: The superexponential lower bound for van der Waerden numbers in the OpenAI
release, read through erdosproblems.com's identity $N(k,k)=W(k)$, makes the
first displayed question false at $c=1$, and so answers it no as stated. The
bound is accepted on Problem 138; the identity follows from the definition and
was checked by Plasma AI; the claim stays claimed until Plasma AI signs off.

[[problems/discrepancy/E0176/claims/2026_12_12_cowgill|2026_12_12_cowgill]]: Bo Cowgill claims $N(k,\sqrt k)\le64k^5$ by choosing a fraction
depending on $k$ in AItoBit's cubic bound and using integrality.

[[problems/discrepancy/E0176/claims/2026_12_12_openai_codex|2026_12_12_openai_codex]]: OpenAI Codex claims that $N(k,ck)^{1/k}$ tends to infinity
for every fixed $0<c<1$.

***
