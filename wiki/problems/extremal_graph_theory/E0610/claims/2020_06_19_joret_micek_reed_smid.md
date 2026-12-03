---
name: problems/extremal_graph_theory/E0610/claims/2020_06_19_joret_micek_reed_smid
title: Clique transversals from the Joret–Micek–Reed–Smid coloring bound
desc: |
  Corollary 2 of Joret, Micek, Reed and Smid (2021), which bounds the clique
  chromatic number by $O(\sqrt{n/\log n})$, would give
  $\tau(G)\le n-c\sqrt{n\log n}$ through the largest color class and so answer
  both questions. The paper is refereed, but the published proof of its Theorem
  1 has a gap, so the claim is pending.
authors:
- Gwenaël Joret
- Piotr Micek
- Bruce Reed
- Michiel Smid
status: claimed
claim: proved
scope: full
published: 2020-06-19
submitted: null
links:
- url: https://doi.org/10.37236/9659
  kind: paper
  date: 2021-09-10
- url: https://arxiv.org/abs/2006.11353v1
  kind: preprint
  date: 2020-06-19
- url: https://www.erdosproblems.com/610
  kind: discussion
created: 2026-10-07T06:54:14Z
updated: 2026-11-29T23:13:01Z
---

***

**Claim.** The paper's Corollary 2 states that the clique chromatic number of
every $n$-vertex graph is $O(\sqrt{n/\log n})$: for $n$ large, every graph on
$n$ vertices has a clique coloring with at most $A\sqrt{n/\log n}$ colors for
an absolute constant $A$. Taking the complement of a largest color class, the
elementary transfer that the erdosproblems.com curator and the problem page both
write out, this would give an absolute constant $c>0$ such that every graph $G$
on $n$ vertices, $n$ large, has a clique transversal of size

$$
\tau(G)\le n-c\sqrt{n\log n},
$$

so both displayed questions of
[[problems/extremal_graph_theory/E0610/_index|Problem 610]] would have the
answer yes, the first with $\omega(n)=c\sqrt{\log n}$. With Kim's triangle-free
graphs the bound would be sharp up to the constant, so
$T(n)=\max\{\tau(G):|V(G)|=n\}=n-\Theta(\sqrt{n\log n})$.

**The result.** G. Joret, P. Micek, B. Reed and M. Smid, *Tight bounds on the
clique chromatic number*, Electron. J. Combin. 28 (2021), no. 3, Paper No.
P3.51, doi:10.37236/9659 (submitted 19 June 2020, accepted 21 July 2021,
published 10 September 2021); arXiv:2006.11353 (v1 19 June 2020).
[[../library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/corollary_2|Corollary 2]]
(p. 2) states that the clique chromatic number of an $n$-vertex graph is
$O(\sqrt{n/\log n})$: there are $A$ and $n_0$ such that every graph on
$n\ge n_0$ vertices has a coloring with at most $A\sqrt{n/\log n}$ colors in
which no inclusion-maximal clique of size at least two is monochromatic. It
is derived on pp. 2--3 from
[[../library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/theorem_1|Theorem 1]],
the degree form $(1+\varepsilon)\Delta/\log\Delta$ for large maximum degree
$\Delta$, by stripping vertices of large degree together with their
neighborhoods. The paper does not mention clique transversals. The transfer
is one line, written out on the problem page as an authored deduction: in a
clique coloring with $q$ colors some class has at least $\lceil n/q\rceil$
vertices, every clique meets two classes and so has a vertex outside the
largest one, hence the complement of a largest class is a clique transversal
and $\tau(G)\le n-\lceil n/q\rceil\le n-\frac1A\sqrt{n\log n}$ for $n\ge n_0$.
The erdosproblems.com commentary states the same step, and so does Lemma 2 of
the unrefereed 2026 note recorded on
[[problems/extremal_graph_theory/E0610/claims/2026_04_21_przemek_chojecki|its claim page]];
the deduction is elementary and carries no independent review. The constant
$A$ is not explicit, so no value of $c$ is recorded. The lower bound
$T(n)\ge n-9\sqrt{n\log n}$ for large $n$ is
[[../library/ramsey_theory/kim_1995_ramsey_number_has_order_magnitude/theorem_1_1|Kim's Theorem 1.1]]
(1995, refereed) with Lemma 1(b) of Erdős, Gallai and Tuza (1992): in a
triangle-free graph the cliques are the edges, so $\tau(G)=n-\alpha(G)$. Read
depth, as the problem page records: claims checked for Theorem 1 and
Corollary 2; Corollary 2's half-page derivation followed; of Theorem 1's proof
(pp. 3--7, an adaptation of the proof of Molloy's list-coloring theorem for
triangle-free graphs), the reconstruction step checked and found unjustified,
the rest read for structure only.

**Depends on.** Nothing in this wiki; the lower bound is Kim's theorem, a
library result.

**Standing.** Claimed. The paper is refereed: the Electronic Journal of
Combinatorics is a refereed journal, the paper's first page records its
acceptance on 21 July 2021 and publication on 10 September 2021, and the
Crossref record, read 2026-11-29, lists no correction. The erdosproblems.com
curator, Thomas Bloom, labeled the problem PROVED (LEAN), and in the problem's
commentary (the page, read 2026-09-19, was last edited 28 May 2026) he derives
the inequality $\tau(G)\le n-c\sqrt{n\log n}$ from this paper's clique-coloring
bound, by taking the complement of the largest color class. The community
database, read 2026-11-29, lists the problem as proved (Lean), as of its
record's last update of 7 June 2026. The suffix of the erdosproblems.com label
rests on the separate pending claim recorded on its own page, not on this
paper. Neither the refereeing nor the label is counted as acceptance here,
because the published proof of Theorem 1, on which Corollary 2 rests entirely,
is incomplete at the step the next paragraph describes. The claim stays pending
until a correction or repair of that proof, or another proof of Corollary 2, is
published and its acceptance documented.

**The gap.** The proof of Theorem 1 adapts Molloy's proof for triangle-free
graphs, changing the lists from which a neighborhood is recolored. Molloy's
proof that the algorithm stops records the coloring each step erases as an
index into the assignments from the current lists for which the flaw holds. The
paper checks that its changed lists do not change during a step, but not that
the erased coloring is an assignment from them, and an explicit run shows that
it need not be: many runs then leave the same record, so the reconstruction
lemma (Lemma 7, p. 6) fails as written and the count in Lemma 8 is not
justified. The run is written out on
[[problems/extremal_graph_theory/E0610/_index|the problem page]]. The written
argument for the gap and the explicit run are Ivan Melnyk's, from his
unpublished two-page note *A gap in the proof of Theorem 1 of "Tight Bounds on
the Clique Chromatic Number"*, sent to the maintainers of this corpus: the
note's text names no author, the attribution is the author's own as given to
the maintainers, and the note says that it does not claim Theorem 1 false. The
problem page's account was reviewed on 2026-11-29 by a reviewer and a distinct
grader, both Claude Opus 5.5 agents working from fresh contexts, with a charge
to refute it: the verdict was refutation-failed and the grade pass
([[../library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/_index|the record]]).
This is the project's own check of an outside proof, reported here as coverage:
it covers the one step and warrants no tier. The gap is in the proof and does
not refute Theorem 1; no correction has been published, no repair or second
proof is known, and no published source examines the gap. Earlier, a thread
post of 26 August 2026 reported that an AI system claimed a gap in this proof,
with no argument on the page, and named two later papers whose proofs use the
paper's bounds; the thread records only that the authors were contacted.
