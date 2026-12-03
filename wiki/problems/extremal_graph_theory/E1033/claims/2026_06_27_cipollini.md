---
name: problems/extremal_graph_theory/E1033/claims/2026_06_27_cipollini
title: The original butterfly counterexample reported by Ricky Cipollini
desc: Ricky Cipollini (account rickyc) reported the butterfly counterexample to the proposed constant; a reviewed rational certificate verifies that consequence, while the actual asymptotic constant remains open.
authors:
- Ricky Cipollini
status: claimed
claim: disproved
scope: partial
settles: [conjectured_bound]
published: 2026-06-27
submitted: 2026-06-27
links:
- url: https://www.erdosproblems.com/forum/thread/1033#post-7244
  kind: discussion
  date: 2026-06-27
created: 2026-10-21T16:09:59Z
updated: 2026-11-29T00:43:37Z
---

***

**Claim.** The proposed lower bound
$h(n)\ge(2(\sqrt3-1)-o(1))n$ in
[[problems/extremal_graph_theory/E1033/_index|Problem 1033]] is false.
Ricky Cipollini (account rickyc) reported a counterexample on 27 June 2026,
crediting the construction to GPT-5.5 Pro and linking a chat transcript. The
transcript is not a source used here.

**Submission note.** Posted to the erdosproblems.com forum by Ricky Cipollini
(account rickyc) at 16:51 on 27 June 2026 (the thread's time stamp), as the
thread read when accessed on 18 September 2026; its "here" links the chat
transcript:

> GPT-5.5 Pro claims to disprove the proposed lower bound with an explicit
> construction here.

**Covers.** The proposed asymptotic lower bound only. The main question, to
determine the actual asymptotic constant of $h(n)$, remains open.

**Depends on.** Nothing in this wiki for the original claim. The local
verification below supplies a separate exact certificate of its consequence.

**Credit and refinement.** The
[[problems/extremal_graph_theory/E1033/claims/2026_07_27_wouter_cvb|write-up by Wouter CvB]]
credits the butterfly template to rickyc and ChatGPT. Wouter CvB optimized its
parameters and supplied the three-page write-up of 27 July 2026, claiming the
sharper bound $1.463878\,n$. That refinement has its own claim page; it is not
the original announcement of the counterexample.

**Local verification.** Plasma AI's
[[theory/combinatorics/L113_butterfly_triangle_degree_sum/_index|rational butterfly certificate L113]]
rounds the parameters in Wouter CvB's write-up and proves the weaker bound
$h(n)<183n/125$ for every $n\ge10^{13}$. Its deterministic bipartite residue
graphs and isolated-vertex padding verify the negative answer to the proposed
constant. The certificate is the subject of the separate
[[problems/extremal_graph_theory/E1033/claims/2026_10_19_plasma_ai|Plasma AI claim]].

The certificate has an independent
[[research/graph_ramsey_interfaces/butterfly_degree_sum_certificate/evidence/verify/whole_conclusion/report|whole-conclusion examination]]
and a
[[research/graph_ramsey_interfaces/butterfly_degree_sum_certificate/evidence/verify/whole_conclusion/grade|separate passing grade]],
which warrant L113's tier 1. Their scope includes finite realization, exact
arithmetic, all-order padding and the negative answer to the proposed constant.
The fixed-input checker limitations and isolation-record qualifications remain
on L113 and its verification record. This coverage does not certify Wouter
CvB's sharper value or the original transcript, and supplies no asymptotic
constant.

**Standing.** Claimed, with the local verification described above; acceptance
of this problem-level claim remains pending. Acceptance would settle only the
proposed bound, not Problem 1033's main question.
