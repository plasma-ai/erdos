---
name: problems/graph_coloring/E0075/claims/2014_01_01_avart_luczak_rodl
title: Avart, Łuczak and Rödl on the near-linear question
desc: |
  Avart, Łuczak and Rödl's results on triples give a graph of order and
  chromatic number $\aleph_1$ with independence number at least
  $n/(2\log_2(3n))$ on every $n$-vertex subgraph for $n\ge2$.
authors:
- Christian Avart
- Tomasz Łuczak
- Vojtěch Rödl
status: claimed
claim: proved
scope: partial
settles:
- near_linear
published: 2014
submitted: null
links:
- url: https://doi.org/10.4064/fm226-2-6
  kind: paper
  date: 2014
- url: https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/226/2/88526/on-generalized-shift-graphs
  kind: record
  date: 2014
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** The results of Avart, Łuczak and Rödl answer the first question
of [[problems/graph_coloring/E0075/_index|Problem 75]] yes. Their graph of type
$112122$ on the triples of $\omega_1$ has order and chromatic number
$\aleph_1$. Any $n$ of its vertices use at most $3n$ ordinals. Relabel
these in increasing order inside $[3n]$. For $n\ge2$ at most
$2\log_2(3n)$ colors suffice, so a largest color class has size at least
$n/(2\log_2(3n))$. This exceeds $n^{1-\epsilon}$ for each fixed
$\epsilon>0$ and all sufficiently large $n$.

**Covers.** The estimate gives the near-linear bound. It gives no fixed
positive fraction.

**Depends on.**
[[../library/graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/theorem_2_3|Theorem 2.3(i)]]
for the two infinite cardinals and
[[../library/graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/lemma_3_8|Lemma 3.8]]
for the coloring. The deduction uses the latter directly because the
display in Theorem 2.3(ii) uses the size of the infinite graph.

**Dating.** The journal issue and Crossref record give only the year 2014.

**Standing.** Claimed. The coloring results appeared in a refereed journal.
The independent-set conclusion is the deduction above. The proofs have
not been independently checked here.
