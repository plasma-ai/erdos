---
name: graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/lemma_8
title: "Lemma 8 (p. 11): the first t steps of FIX can be reconstructed from the starting coloring, the coloring after step t, the flaw and the log"
desc: |
  The reconstruction lemma of Molloy's entropy-compression proof, with the
  definition of the log it rests on: the log records the coloring each step
  erases as an index among the assignments from the current lists for which
  the flaw holds; read in arXiv v2.
created: 2026-11-29T21:55:05Z
updated: 2026-11-29T21:55:05Z
---

***

## Statement

The setting is Section 3 of the paper: a triangle-free graph of maximum degree
$\Delta$, partial list colorings with the color Blank, the lists $L_u$, the
flaws $B_v$ and $Z_v$ and the algorithm FIX, as the
[[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/_index|source digest]]
describes them.

**The log** (p. 10). For a vertex $v$, the vertices within distance 3 of $v$,
fewer than $\Delta^3$ of them, are listed in the order of their labels, and
$\omega(\ell,v)$ is the $\ell$-th. For a collection
$\mathcal L=\{L_u:u\in N(v)\}$ of lists for the neighbors of $v$, let
$\mathcal B(\mathcal L)$ and $\mathcal Z(\mathcal L)$ be the sets of color
assignments from these lists for which $B_v$, respectively $Z_v$, holds, and
let $\beta(\ell,\mathcal L)$ be the $\ell$-th member of
$\mathcal B(\mathcal L)\cup\mathcal Z(\mathcal L)$ in a fixed order. The
paper's Lemma 7 gives that each of $|\mathcal B(\mathcal L)|$ and
$|\mathcal Z(\mathcal L)|$ is less than $\Delta^{-4}\prod_{u\in N(v)}|L_u|$.
A call FIX$(f,\sigma)$ first writes "COLOURS $=\ell$", where
$\beta(\ell,\mathcal L)$ is the coloring of the neighborhood of the vertex of
$f$ as it stands before the call recolors it and $\mathcal L$ is the collection
of that neighborhood's current lists. For each recursive call on a flaw $g$ it
writes "FIX (B,$\ell$)" or "FIX (Z,$\ell$)", according to the kind of $g$,
where the vertex of $g$ is $\omega(\ell,v)$ for the vertex $v$ of $f$. When it
returns it writes "Return". For a run started on a coloring $\sigma_0$ with a
flaw $f$, $\sigma_t$ is the coloring after the $t$-th recoloring and $H_t$ is
what has been written by then.

**Lemma 8** (p. 11). Given $\sigma_0$, $\sigma_t$, $f$ and $H_t$, the first $t$
steps of FIX can be reconstructed.

**Source.** M. Molloy, *The list chromatic number of graphs with small clique
number*, J. Combin. Theory Ser. B 134 (2019), 264--284; the log on p. 10 and
Lemma 8 with its proof on p. 11 of arXiv:1701.09133v2, read on the page images
of that version, which is the one the card names.

**Read depth.** The definition of the log and the statement were read clause
by clause, and the proof was read and followed. Nothing here is independently
reviewed.

## Proof pointer

P. 11, as followed. First the flaws $f_1,\dots,f_t$ addressed by the $t$
recolorings are found from $\sigma_0$, $f$ and $H_t$, by induction: the
"Return" lines show which earlier call made the $i$-th call, and its "FIX" line
names the vertex of $f_i$ among those within distance 3 of that call's vertex,
and the kind of $f_i$. Then the colorings are found backwards. The colorings
$\sigma_{t-1}$ and $\sigma_t$ agree outside the neighborhood $N(v)$ of the
vertex $v$ of $f_t$. Because the graph is triangle-free, no list $L_u$ with
$u\in N(v)$ changes during the step, so the collection $\mathcal L$ can be read
from $\sigma_t$, and the $t$-th "COLOURS $=\ell$" line gives $\sigma_{t-1}$ on
$N(v)$ as $\beta(\ell,\mathcal L)$. The colors chosen in the step are those of
$\sigma_t$ on $N(v)$. Repeating this gives every coloring and every random
choice of the run.

Two things the argument uses, noted here as filing remarks. First, the
"COLOURS" line can be written only if the coloring on $N(v)$ before the step
is a member of $\mathcal B(\mathcal L)\cup\mathcal Z(\mathcal L)$: it must be
an assignment from the lists $\mathcal L$, and the flaw must hold. In the
paper's setting it is such an assignment, since in a partial list coloring a
colored vertex $u$ has a color that no neighbor has, which is a color of
$L_u$. Remark (1) on p. 7 says that the probability lemma is applied to the
coloring that was on $N(v)$ before the recoloring. Second, the count in Lemma 9
(pp. 11--12) rests on the "COLOURS" line of the $i$-th step taking fewer than
$2\Delta^{-4}\Lambda_i$ values, where $\Lambda_i=\prod_{u\in N(v)}|L_u|$ is the
number of ways the step can recolor, so that each step's lines cost about
$\log_2\Delta$ bits less than the random choices it makes.

## Dependencies

The paper's Lemma 7 for the sizes of $\mathcal B(\mathcal L)$ and
$\mathcal Z(\mathcal L)$; the definitions of Section 3.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0610/_index|Problem 610]]: the
  lemma that Joret, Micek, Reed and Smid take over, as their Lemma 7, with the
  lists $L_u$ replaced by lists $L^v_u$. Their paper checks that the new lists
  do not change during a step and does not check that the coloring before the
  step is an assignment from them; the problem page writes out a run in which
  it is not.
