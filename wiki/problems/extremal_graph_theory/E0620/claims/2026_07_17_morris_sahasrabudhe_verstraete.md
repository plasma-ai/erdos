---
name: problems/extremal_graph_theory/E0620/claims/2026_07_17_morris_sahasrabudhe_verstraete
title: Morris, Sahasrabudhe and Verstraëte's determination of the order
desc: |
  Morris, Sahasrabudhe and Verstraëte's arXiv preprint of 17 July 2026 claims
  that the Erdős–Rogers function $f_{s,s+1}(n)$ has order $\sqrt{n\log n}$ for
  every $s\ge2$, which at $s=3$ would determine the order of $f(n)$ up to
  constants. It is unrefereed, so it remains a claim.
authors:
- Robert Morris
- Julian Sahasrabudhe
- Jacques Verstraëte
status: claimed
claim: answered
scope: full
published: 2026-07-17
submitted: 2026-12-10
links:
- url: https://arxiv.org/abs/2607.16118
  kind: preprint
  date: 2026-07-17
- url: https://www.erdosproblems.com/forum/thread/620
  kind: discussion
  date: 2026-09-07
- url: https://github.com/miraleung/formal-conjectures-proofs/tree/685fd7877cffea5a0bbdba88015276fabf0b84c0/erdos-620
  kind: formalization
  date: 2026-12-10
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000002&version=1
  kind: record
  date: 2026-12-10
- url: https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/620.lean
  kind: record
  date: 2026-12-10
created: 2026-10-07T06:54:28Z
updated: 2026-11-29T21:56:47Z
---

***

**Claim.** The Erdős–Rogers function satisfies
$f_{s,s+1}(n)=\Theta(\sqrt{n\log n})$ for every $s\ge2$; at $s=3$ this is
$f(n)=\Theta(\sqrt{n\log n})$ for the function of
[[problems/extremal_graph_theory/E0620/_index|Problem 620]], which answers
the question of how large a triangle-free induced subgraph a $K_4$-free
graph on $n$ vertices must contain with the order $\sqrt{n\log n}$, up to
constant factors. The source is Robert Morris, Julian Sahasrabudhe and
Jacques Verstraëte, *On the Erdős-Rogers function*, arXiv:2607.16118, v1 of
17 July 2026 (the claim's date), 22 pages, no journal reference on the arXiv
record (2026-12-20). By the abstract, the
upper bound comes from a construction: a $K_{s+1}$-free graph on $n$ vertices
in which every set of at least $C(s)\sqrt{n\log n}$ vertices contains a copy
of $K_s$, for a constant $C(s)$; the matching lower bound is deduced from the
theorem of Joret, Micek, Reed and Smid on the clique chromatic number
(Electron. J. Combin. 28 (2021), P3.51, the source of Problem 610's
resolution). The abstract's $f_{s,s+1}$ is the function defined through
induced subgraphs, as on the problem page. The erdosproblems.com discussion
thread carries a comment of 7 September 2026 reporting the preprint as a
solution.

**Submission note.** The submission date is that of Mira Leung's
formalization for $s=3$. Palomar registered it on 10 December 2026 as
PALOMAR-2026-12-10-000002, version 1, with Leung's description below.

> Unconditional Lean 4 proof of Erdos620.erdos_620 from
> google-deepmind/formal-conjectures determining the order of growth of the
> Erdős–Rogers function f_{3,4}(n) = Theta(sqrt(n log n)) with witness
> erdos_620.answer n = Real.sqrt (n * Real.log n), combining the K_4-free
> upper-bound graph construction of Morris, Sahasrabudhe, and Verstraëte
> (arXiv:2607.16118) with a finite-sum formalization of the logarithmic
> independence bound for clique-free graphs (OpenAI, September 2026; settling
> the Ajtai–Erdős–Komlós–Szemerédi 1981 conjecture).

**Depends on.**
[[problems/extremal_graph_theory/E0610/claims/2020_06_19_joret_micek_reed_smid|the Joret–Micek–Reed–Smid theorem]]
for the preprint's lower bound.
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_620|Leung's Lean theorem]]
states both bounds for $s=3$ with a different lower-bound argument.

The lower half of the claim is the preprint's deduction from that refereed
theorem, filed in the library under
[[../library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/_index|its card]];
in a $K_4$-free graph every triangle is a maximal clique, so each color class
of a clique coloring is triangle-free. The published proof of Theorem 1 of
that paper, from which its coloring bound follows, has a gap, written out on
[[problems/extremal_graph_theory/E0610/_index|Problem 610]]'s page, and that
theorem's claim is pending there; a thread post of 26 August 2026 on Problem
610 names this preprint among the works using the bound. The lower bound
itself does not rest on that paper alone: at $s=3$ it also follows from the
theorem accepted on Problem 802, as
[[problems/extremal_graph_theory/E0620/_index|the problem page]] records. The
new part of the claim is the upper bound.

**Formalization.** Leung's `Erdos620.erdos_620` states the order for the
induced-subgraph function without hypotheses. It adapts the authors'
construction for the upper bound and OpenAI's independence argument for
the lower bound. Palomar reports verification on 9 December 2026 with
`con-ron` and `nanoda`. Its automated editorial review was neutral.

**Dating.** The arXiv record gives 17 July 2026 for v1. Leung's repository
history dates the first `erdos-620` commit to 5 December but does not show
when it became public. The links use the registration day.

**Standing.** Claimed. The preprint is unrefereed. This account of the
paper rests on the arXiv abstract. The Lean statement and the assembly of
the bounds were read here without checking the proof or replaying it.
