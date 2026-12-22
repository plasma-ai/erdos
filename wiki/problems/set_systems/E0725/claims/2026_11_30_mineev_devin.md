---
name: problems/set_systems/E0725/claims/2026_11_30_mineev_devin
title: Mineev and Devin's formula for all Latin rectangles
desc: |
  Daniel Alex Mineev and Devin prove a uniform asymptotic count of Latin
  rectangles for every $0\le k\le n$, including Latin squares via the
  unique completion of a rectangle with one missing row.
authors:
- Daniel Alex Mineev
- Devin
status: accepted
claim: answered
scope: full
evidence:
- formalized
published: 2026-11-30
submitted: 2026-12-01
claim_id: 01M8SEV9KV6XWS5JGSK193DS82
links:
- url: https://github.com/MrMineev/erdos725/tree/fa44e05554fb3265ffb2c5d6a93f7c4fc98aa65f
  kind: formalization
  date: 2026-11-30
- url: https://mrmineev.com/articles/erdos725/erdos725.pdf
  kind: preprint
  date: 2026-11
- url: https://erdosproblems.ai/problems/725#claim-01M8SEV9KV6XWS5JGSK193DS82
  kind: discussion
  date: 2026-12-01
- url: https://www.erdosproblemaday.com/day/725-latin-squares-asymptotic-count-lean-proof-checked
  kind: discussion
  date: 2026-12-02
- url: https://github.com/MrMineev/erdos725/tree/0f1d00c1d0d34ea2a5dfd5a6c66296522272620c
  kind: formalization
  date: 2026-12-06
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-06-000074&version=1
  kind: record
  date: 2026-12-06
created: 2026-12-20T02:33:13Z
updated: 2026-12-22T02:46:57Z
---

***

**Claim.** Mineev and Devin prove that for every $0\le k=k(n)\le n$,
$L_{k,n}\sim\Phi(\min(k,n-1),n)$ as $n\to\infty$, with $\Phi$ as in
the submission below. This covers all labeled rectangles in
[[problems/set_systems/E0725/_index|Problem 725]]. At $k=n$ the missing
symbol in each column determines the last row, so the formula is taken
at $n-1$.

**Submission note.** Daniel Mineev posted “Resolution of Erdős Problem
725” to erdosproblems.ai on 1 December 2026. The tools list is empty.

> For $0 \le k \le n$, define
> $$
> \Phi(k,n) = \frac{(n!)^k \left(\frac{n!}{(n-k)!}\right)^{2n} ((n-k)n)!}
> {(n^2)!} \exp\left(-\frac{k}{2} + \frac{k}{3n}\right).
> $$
> As $n \to \infty$, uniformly for $0 \le k \le n - 1$,
> $$
> L(k,n) \sim \Phi(k,n).
> $$
> In particular, for Latin squares ($k = n$), since $L(n,n) = L(n-1,n)$,
> $$
> L(n,n) \sim \Phi(n-1,n) \sim e^{5/6 - n/2} \frac{(n!)^{3n}}{(n^2)!}.
> $$
>
> The full theorem (`Erdos725Proof.erdos725_statement`) is formally verified in
> Lean 4 with zero `sorry`s and depends only on the standard axioms (`propext`,
> `Classical.choice`, `Quot.sound`), directly instantiating the problem
> definition `Erdos725.L` from `google-deepmind/formal-conjectures`
> (`FormalConjectures/ErdosProblems/725.lean`). The proof and Lean formalization
> were developed using AI agents (Devin) directed by the author.

Palomar entry PALOMAR-2026-12-06-000074, version 1, published 6 December
2026, names Daniel Alex Mineev and links the repository of MrMineev.
Its abstract reads

> Let L(k,n) be the number of k × n Latin rectangles. For every function k =
> k(n) ≤ n we prove L(k,n) ~ (n!)^k (n!/(n-k)!)^(2n) ((n-k)n)!/(n^2)! ·
> exp(-k/2 + k/(3n)) for k < n, with L(n,n) = L(n-1,n). In particular the
> number of Latin squares of order n satisfies L(n,n) ~ exp(5/6 - n/2)
> (n!)^(3n)/(n^2)!. This answers Erdős Problem 725 for the statement of the
> Formal Conjectures library, whose definitions of Latin rectangle and of
> L(k,n) are used unchanged. The
> proof combines exact switching identities, a spectral argument for rectangles
> with n - k ≥ n^0.55 missing rows, a flatness theorem, and the asymptotic
> number of d-regular bipartite graphs on n + n vertices, proved here for 1 ≤ d
> ≤ ⌈n^(11/20)⌉. The flatness theorem concerns the dense complement Bᶜ of a
> sparse d-regular bipartite graph B, 1 ≤ d ≤ ⌈n^(11/20)⌉: the number of ordered
> decompositions of Bᶜ into n - d perfect matchings (these are the (n-d) × n
> Latin rectangles that leave exactly B unused) is the same for all such B up to
> a factor 1 + o(1).

**Depends on.**
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1|Theorem 1.1]]
and
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2|Corollary 1.2]]
of *Resolving Erdős Problem 725* give the rectangle and square formulas.
The registered Lean development proves the regular bipartite graph count
needed for near-squares. The November version imported a theorem from
Goel and Sah's Lean library for this step.

**Dating.** The README and p. 2 of the December paper date the public
release of the proof to 30 November 2026. The
[GitHub activity log](https://api.github.com/repos/MrMineev/erdos725/activity)
dates the push of the first complete proof to that day and the push of the
registered version to 6 December. The erdosproblems.ai submission is dated
1 December. The authors credit
[Mejia](https://doi.org/10.5281/zenodo.24596541)
with the earlier linear range and with stating the
[square conjecture](https://doi.org/10.5281/zenodo.24620696).

**Attribution.** The paper lists Devin, an AI system, as coauthor.
Mineev's `formalization.yaml` credits Devin with the proof, Lean code and
paper under Mineev's direction and review.

**Sources examined.** The search covered erdosproblems.com, the community
database, formal-conjectures, OEIS, Crossref, Li's arXiv record and
repository, Mejia's Zenodo records, Mineev and Devin's paper and
repository, erdosproblems.ai, Palomar and Erdős Problem a Day. On
2 December 2026 Erdős Problem a Day reported that it rebuilt the November
development on Lean 4.33.1, checked the statement against formal-conjectures
and replayed 275 modules and 44 of Goel and Sah's with `leanchecker`.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
source offline on Lean `v4.36.0`. Comparator accepted both targets against
`Challenge.lean`. The
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay from an empty environment of all 56,376
constants for `Erdos725Target.erdos_725` and 56,364 for
`Erdos725Target.latinSquares`. Each target type matched the challenge
and all 2,211 constants in each statement passed comparison. The only
axioms were `propext`, `Classical.choice` and `Quot.sound`.

A fresh GPT-6 reviewer
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/statement_fidelity/report|checked both targets against the stated asymptotics]]
(**refutation-failed**). A distinct GPT-6 grader in a fresh context
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The review derives uniformity by choosing a height of
maximal relative error for each $n$. It proves $L_{n,n}=L_{n-1,n}$ for
$n\ge1$ separately by unique completion. Neither target states that
identity or an explicit error rate.
