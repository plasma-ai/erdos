---
name: graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number
desc: |
  Molloy's entropy-compression proof that every triangle-free graph of large
  maximum degree Δ has list chromatic number at most (1 + ε)Δ/ln Δ, with the
  bound 200rΔ ln ln Δ/ln Δ for K_r-free graphs; the proof that the paper on
  the clique chromatic number behind Problem 610 adapts.
license: reserved
created: 2026-11-29T21:55:05Z
updated: 2026-11-29T21:56:51Z
---

# graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number

[[graph_coloring/_index|..]]

[[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/lemma_8|lemma_8]]: The reconstruction lemma of Molloy's entropy-compression proof, with the
definition of the log it rests on: the log records the coloring each step
erases as an index among the assignments from the current lists for which
the flaw holds; read in arXiv v2.

[[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/theorem_1|theorem_1]]: Molloy's bound on the list chromatic number of triangle-free graphs, proved
by entropy compression; the theorem that Joret, Micek, Reed and Smid quote
as their Theorem 3 and whose proof theirs adapts; read in arXiv v2.

***

Michael Molloy, *The list chromatic number of graphs with small clique number*,
Journal of Combinatorial Theory, Series B 134 (2019), 264--284; DOI
10.1016/j.jctb.2018.06.007 (the Crossref record, read 2026-11-29, gives the
volume, the pages and the date January 2019, and lists no update). The arXiv
version is 1701.09133: v1 of 31 January 2017 and v2 of 29 June 2018, whose
arXiv comment reads "Revised according to referee reports" (the arXiv record,
read 2026-11-29).

The copy read for this card is
[arXiv:1701.09133v2](https://arxiv.org/abs/1701.09133v2), 21 letter-size pages
with a text layer, dated "July 2, 2018" on its first page; page references are
that version's. The arXiv record names arXiv's non-exclusive distribution
license for it (read 2026-11-29), which is not an open license. No file of this
source is held in the library; the card cites the edition named here. The
journal's text was not read, and its pages and lines may differ from those of
the version read.

Read status: claims checked for Theorem 1 (p. 1) and Theorem 2 (p. 2), read
clause by clause on the page images. Of the proof of Theorem 1 (Section 3, pp.
4--13), these parts were read and followed: the definitions and the two flaws
(pp. 4--5), Lemma 5 with its proof (pp. 5--6), the algorithm FIX and
Observation 6 (pp. 6--7), the statement of Lemma 7 with its Remarks (p. 7), the
log and Lemma 8 with its proof (pp. 9--11), and Lemma 9 with its proof (pp.
11--12). The proof of Lemma 7 (pp. 8--9) and Lemma 3 (pp. 3--4) were read for
structure and not checked. Section 4, on $K_r$-free graphs (from p. 13), was
not read beyond its first page. Nothing here is independently reviewed.

## Contents

- Theorem 1 (p. 1): for every $\varepsilon>0$ there is $\Delta_\varepsilon$
  such that every triangle-free graph with maximum degree
  $\Delta\ge\Delta_\varepsilon$ has list chromatic number at most
  $(1+\varepsilon)\Delta/\ln\Delta$. The paper recalls (p. 1) Johansson's bound
  $9\Delta/\ln\Delta$ and a later improvement of the constant to 4, and
  describes its proofs as new, shorter proofs of two results of Johansson by
  entropy compression. Paged at
  [[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/theorem_1|theorem_1]].
- Theorem 2 (p. 2): for any $r\ge4$, every $K_r$-free graph with maximum degree
  $\Delta$ has list chromatic number at most
  $200r\Delta\ln\ln\Delta/\ln\Delta$. The paper notes (p. 2) that Johansson's
  two results were never published and that the conjecture that $K_r$-free
  graphs have chromatic number $O(\Delta/\ln\Delta)$ is long-standing.
- Section 2 (pp. 3--4): the Local Lemma and Lemma 3, a Chernoff-type bound for
  sums of boolean variables that are negatively correlated.
- Section 3 (pp. 4--13), the proof of Theorem 1. Every vertex has a list of
  $q=(1+\varepsilon)\Delta/\ln\Delta$ colors; uncolored vertices carry the
  color Blank, the only color two neighbors may share (p. 5). For a partial
  coloring, $L_v$ is Blank together with the colors of $v$'s list not appearing
  on $N(v)$, and $T_{v,c}$ is the set of Blank neighbors $u$ of $v$ with
  $c\in L_u$. With $L=\Delta^{\varepsilon/2}$ the two flaws at $v$ are $B_v$,
  that $|L_v|<L$, and $Z_v$, that
  $\sum_{c\in L_v}|T_{v,c}|>\frac1{10}L\,|L_v|$ (p. 5).
  - Lemma 5 (pp. 5--6): a partial list coloring with no flaw extends to a list
    coloring, by the Local Lemma.
  - The recursive algorithm FIX$(f,\sigma)$ (p. 6) takes the vertex $v$ of the
    flaw $f$, gives each $u\in N(v)$ a uniformly random color from $L_u$, and
    then, while some flaw $B_w$ with $w$ within distance 2 of $v$ or $Z_w$ with
    $w$ within distance 3 holds, calls itself on the least such flaw. The
    flaws are ordered with every $B$ before every $Z$, and within each kind by
    the labels of their vertices. Observation 6 (pp. 6--7): the coloring that
    FIX returns does not have the flaw $f$ and has no flaw that the coloring it
    started from lacked.
  - Lemma 7 (p. 7): if each $u\in N(v)$ has a list $L_u$ containing Blank and
    takes a uniform color from it independently, then each of $B_v$ and $Z_v$
    has probability less than $\Delta^{-4}$. Remark (1) after it says that the
    lemma is used to count the flawed colorings that were on $N(v)$ before a
    recoloring, and that this matters to anyone who adapts the proof with a
    different recoloring procedure.
  - Section 3.3 (pp. 9--12): the log that FIX writes; Lemma 8, that a run can
    be reconstructed from it, paged at
    [[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/lemma_8|lemma_8]];
    and Lemma 9, that a call of FIX makes at least $2n$ recolorings with
    probability at most $\Delta^{-n/2}$ on a graph with $n$ vertices.
  - Section 3.4 (p. 13): starting from the all-Blank coloring, at most $2n$
    calls of FIX give a coloring with no flaw with positive probability, and
    Lemma 5 completes it.
- Section 4 (from p. 13): $K_r$-free graphs, with a larger list size, simpler
  flaws and a more complicated recoloring step. Not read.

## Compiled scope

Theorem 1 is compiled as a statement at claims-checked depth. Lemma 8 is
compiled with the definition of the log it rests on and with its proof
followed. Lemma 7's proof was not checked, and Theorem 2 has no result page.

**Bears on.** [[../wiki/problems/extremal_graph_theory/E0610/_index|#610]]: the
proof of Theorem 1 of Joret, Micek, Reed and Smid, from which the bound cited
for the problem is derived, is Section 3 of this paper with the lists changed
([[extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/theorem_1|their Theorem 1]]).
The log and Lemma 8 are the step at which that adaptation has the gap the
problem page records
([[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/lemma_8|lemma_8]],
[[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/theorem_1|theorem_1]]).

**Results.**

- [[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/theorem_1|Theorem 1]]
  (p. 1): for every $\varepsilon>0$ there is $\Delta_\varepsilon$ such that
  every triangle-free graph with maximum degree $\Delta\ge\Delta_\varepsilon$
  has list chromatic number at most $(1+\varepsilon)\Delta/\ln\Delta$.
- [[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/lemma_8|Lemma 8]]
  (p. 11): the first $t$ recoloring steps of a run of FIX can be reconstructed
  from the coloring it started from, the coloring after step $t$, the flaw it
  was called on and the log.
