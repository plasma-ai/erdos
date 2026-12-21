---
name: problems/extremal_graph_theory/E0805/claims/2026_11_26_balogh_bucic_luo_methuku
title: Balogh, Bucić, Luo and Methuku on the local Ramsey threshold
desc: |
  The authors claim that the cubic logarithm does not suffice. They give
  upper and lower bounds for the threshold, with a December strengthening
  that would exclude every fixed power of the logarithm.
authors:
- József Balogh
- Matija Bucić
- Haoran Luo
- Abhishek Methuku
status: claimed
claim: disproved
scope: partial
published: 2026-11-26
submitted: 2026-11-26
links:
- url: https://github.com/methuku-git-hub/locally-ramsey-lean/tree/c0e129b37ab3fc891b2fb7b7dda9583b2b2530b9
  kind: formalization
  date: 2026-11-26
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000030&version=1
  kind: record
  date: 2026-11-26
- url: https://github.com/methuku-git-hub/locally-ramsey-lean/tree/8b73c26e8647dc9347a6f5165e4deb59e7c8128d
  kind: formalization
  date: 2026-12-14
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000030&version=2
  kind: record
  date: 2026-12-18
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Put $L=\log_2 n$. Write $m(n)$ for the least $m$ for which
some $n$-vertex graph has a clique and an independent set of order
$\lceil L\rceil$ in every $m$-vertex subset. Balogh, Bucić, Luo and
Methuku claim $m(n)>\lceil L^3\rceil$ for all large $n$, giving a negative
answer to the particular question of
[[problems/extremal_graph_theory/E0805/_index|Problem 805]]. In December they
claim the stronger lower bound $\ln m(n)\ge c(\ln\ln n)^2/\ln\ln\ln n$
for some absolute $c>0$, along with $\ln m(n)\le C(\ln\ln n)^2$ for an
absolute $C>0$.

**Submission note.** The
[Palomar v1 entry](https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000030&version=1)
of 26 November 2026 names Abhishek Methuku. Its abstract reads

> With logarithms to base two, let m(n) be the least m for which some n-vertex
> graph contains both a clique and an independent set of order ⌈log n⌉ in every
> set of m vertices. In 1991 Erdős asked whether m(n) ≤ ⌈(log n)^3⌉ for
> arbitrarily large n. We answer this question negatively by proving that m(n) >
> (log n)^(7/2)/(log log n)^24 for all sufficiently large n, improving a bound
> of Alon and Sudakov (2007). We also give a simple construction that improves
> the upper bound of Alon, Bucić and Sudakov (2021) from 2^(2^((log log
> n)^(1/2+o(1)))) to 2^((9/2+o(1))(log log n)^2). Both bounds are formalized in
> Lean 4.

The
[v2 entry](https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000030&version=2)
of 18 December 2026, also under Methuku's name, gives this abstract.

> Let $m(n)$ be the least $m$ for which there is a graph on $n$ vertices
> in which every set of $m$ vertices contains both a clique and an independent
> set of order $\lceil\log_2 n\rceil$. We prove that there are absolute
> constants $c,C>0$ such that, for all sufficiently large $n$,
>
> $$
> c\,\frac{(\ln\ln n)^2}{\ln\ln\ln n} \le \ln m(n) \le C(\ln\ln n)^2.
> $$
>
> Thus the upper and lower bounds on $\ln m(n)$ differ by a factor of
> order $\ln\ln\ln n$. In particular, $m(n)$ grows faster than every fixed
> power of $\log n$. This gives negative answers to a question of Erdős
> (1991) and a question of Alon and Sudakov (2007).

**Covers.** The November lower bound exceeds the cube of the base-two
logarithm eventually. The December corollaries also exclude the cubic
case for natural logarithms. The upper bounds give sufficient subset
sizes. The full characterization of $g$ remains open.

**Depends on.**
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_november|Theorem 1 of the November draft]],
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december|Theorem 1 of the December draft]]
and the corollaries
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/erdos|erdos]]
and
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/alon_sudakov|alon_sudakov]],
read in the Lean statements and final declarations. The November upper
bound has the explicit coefficient $9/2+\epsilon$ in front of
$(\log_2 L)^2$ in the exponent of two.

**Formalization.** The project credits OpenAI Codex under Methuku's
direction, naming GPT-6.2-Sol for November and GPT-6 for December.
Palomar reports checks by nanoda and con-ron on 26 November for
`lower_bound` and `upper_bound` and on 14 December for
`locally_ramsey_bounds`. The two corollaries are outside the latter
comparison. The repository's December axiom log lists only `propext`,
`Classical.choice` and `Quot.sound` for the theorem and both corollaries.

**Dating.** The first registration was on 26 November 2026. Palomar
records verification of the December version on 14 December at 15:43 UTC
and registration on 18 December at 08:45 UTC. The dates of the drafts
alone do not establish when they became public.

**Standing.** Claimed. The manuscripts were not read here. The Lean
proofs were not rebuilt or replayed here.
