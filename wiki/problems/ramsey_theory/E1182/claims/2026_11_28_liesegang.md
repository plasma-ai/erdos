---
name: problems/ramsey_theory/E1182/claims/2026_11_28_liesegang
title: Liesegang's Lean proof for both edge thresholds
desc: |
  Liesegang proves in Lean that $f(n)=\Theta(n^{3/2}\sqrt{\log n})$
  and $F(n)=\Theta(n)$, so $F(n)/n$ does not tend to infinity.
authors: []
status: accepted
claim: answered
scope: full
evidence:
- formalized
published: 2026-11-28
submitted: 2026-11-28
links:
- url: https://github.com/Liesegang/formal-conjectures/tree/540887d930a6aa7f8ecc111839955ba18de6327a/Attempts/Erdos1182
  kind: formalization
  date: 2026-11-28
- url: https://github.com/Liesegang/erdos-1182-lean/tree/92fa79dc1e872d725aa07c13b507c7f217a1b64a
  kind: formalization
  date: 2026-11-28
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-28-000021&version=1
  kind: record
  date: 2026-11-28
- url: https://github.com/google-deepmind/formal-conjectures/pull/8530#issuecomment-7249149602
  kind: discussion
  date: 2026-11-29
created: 2026-12-20T02:39:15Z
updated: 2026-12-22T02:46:57Z
---

***

**Claim.** Liesegang proves both orders of magnitude in
[[problems/ramsey_theory/E1182/_index|Problem 1182]], namely
$f(n)=\Theta(n^{3/2}\sqrt{\log n})$ and $F(n)=\Theta(n)$. The latter
rules out $F(n)/n\to\infty$.

**Submission note.** Liesegang registered the following title and abstract
with Palomar on 28 November 2026.

> Erdős Problem 1182: f(n) = Θ(n^{3/2} (log n)^{1/2}) and F(n) = Θ(n)
>
> A connected graph G on n vertices is 3-good if its Ramsey number against the
> triangle, R(K_3, G), equals 2n - 1, the smallest possible value. Following
> Burr, Erdős, Faudree, Rousseau and Schelp, let f(n) be the largest number of
> edges of a connected 3-good graph on n vertices, and let F(n) be the largest q
> such that every connected graph on n vertices with at most q edges is 3-good.
> Erdős Problem 1182 asks to estimate f(n) and F(n) and whether F(n)/n tends to
> infinity. This formalization proves, for the statements of the problem in
> Formal Conjectures, that f(n) = Θ(n^{3/2} (log n)^{1/2}), that F(n) = Θ(n),
> and that F(n)/n does not tend to infinity, together with five supporting
> statements (the trivial bound R(K_3, G) ≥ 2n - 1, Chvátal's theorem for trees
> and K_3, F(n) ≥ n - 1, and the two bounds for f(n) of Burr, Erdős, Faudree,
> Rousseau and Schelp). The lower bound for f(n) and all results about F(n) are
> known. The upper bound f(n) = O(n^{3/2} (log n)^{1/2}) was not in the refereed
> literature when the proof was written; the best published bound was O(n^{3/2}
> log n), from a theorem of Sudakov. It is proved by following the triangle-free
> process on K_N for about N^{3/2} (log N)^{1/2} steps, with all concentration
> estimates proved in Lean. The proofs were produced by an AI system and have
> not been reviewed by a human.

**Covers.** All three questions, reading “estimate” as asking for the
order of magnitude. Each estimate gives upper and lower bounds with
fixed positive constants for all sufficiently large $n$. Neither gives
a leading constant. The third conclusion rules out divergence to
$+\infty$ and leaves convergence to a finite limit undecided.

The cap $q\le\binom n2$ gives $F(1)=0$ and $F(2)=1$ where the uncapped
maximum would not exist. For $n\ge3$, color the edges of a cycle on
$2n-1$ vertices red and the remaining pairs blue. There is no red
triangle and a blue clique has at most $n-1$ vertices. Thus $K_n$ is
not $3$-good, so the cap is redundant throughout this range.

**Depends on.** The development supplies the
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|order of the maximum]],
the
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|order of the threshold]]
and the
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|negative answer]].
The sharp upper order for $f$ is in `parts.i`. The separate
`variants.f_upper` gives only $O(n^{5/3}(\log n)^{2/3})$.

**Attribution.** The README credits the triangle-free process strategy
to the September preprint in
[[problems/ramsey_theory/E1182/claims/2026_09_10_gu|Gu's earlier claim]].
Liesegang proves the required concentration estimates in Lean. The
registered targets do not include Gu's general bound for graphs of a
given size. The README credits Claude Fable 5.2 with the proofs, code
and text and reports no human review of the mathematics.

**Dating.** The proof in the public Formal Conjectures fork, the standalone
source commit and the Palomar registration all date to 28 November 2026 UTC.
Both `formalization.yaml` and Palomar give only the handle Liesegang.

**Outside checks.** Palomar records a check with nanoda and con-ron on
28 November 2026. On 29 November the account raunak2007 reported a
clean build, the three standard axioms and a comparison with the Formal
Conjectures statements. Both checks used Lean `v4.35.0-rc2`.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the
registered source offline on Lean `v4.35.0-rc2`. Comparator accepted
the three parts and five supporting statements against `Challenge.lean`.
The
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of each full dependency closure into an
empty environment. The only axioms were `propext`, `Classical.choice`
and `Quot.sound`. All eight target types and their statement closures
passed comparison.

A fresh GPT-6 reviewer found
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/statement_fidelity/report|the three statements faithful]]
to the full answer (**refutation-failed**). A distinct GPT-6 grader
working in a fresh context
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The review compared the five supporting statements with
their descriptions in `Challenge.lean`.
