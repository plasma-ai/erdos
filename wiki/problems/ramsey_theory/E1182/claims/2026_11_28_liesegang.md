---
name: problems/ramsey_theory/E1182/claims/2026_11_28_liesegang
title: Liesegang's Lean proof claim for both edge thresholds
desc: |
  Liesegang claims a Lean proof that $f(n)=\Theta(n^{3/2}\sqrt{\log n})$
  and $F(n)=\Theta(n)$, so $F(n)/n$ does not tend to infinity.
authors: []
status: claimed
claim: answered
scope: full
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
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** The account Liesegang claims both orders of magnitude in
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

**Covers.** As for
[[problems/ramsey_theory/E1182/claims/2026_09_10_gu|Gu's earlier claim]],
estimates are read as orders of magnitude. The cap $q\le\binom n2$ in
the formal definition of $F$ affects no asymptotic question.

**Depends on.** The development supplies the
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|order of the maximum]],
the
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|order of the threshold]]
and the
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|negative answer]].
Its README credits the strategy for $f(n)$ to the September preprint
but reports deriving the concentration estimates within Lean.

**Dating.** The public fork and Palomar registration both date from
28 November 2026. Palomar lists only the handle Liesegang.

**Standing.** Claimed. Palomar records a check with nanoda and con-ron
on 28 November 2026. On 29 November the account raunak2007 reported a
clean build, the three standard axioms and a statement comparison.
The README credits Claude Fable 5.2 and reports no human review of the
mathematics. No build or kernel replay was performed here.
