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
status: accepted
claim: proved
scope: partial
settles:
- near_linear
evidence:
- reviewed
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
updated: 2026-12-22T04:46:47Z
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
at $k=3$ and $\kappa=\omega_1$ for the order and chromatic number and
[[../library/graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/lemma_3_8|Lemma 3.8]]
for the coloring. The deduction uses the latter directly because the
display in Theorem 2.3(ii) uses the size of the infinite graph.

**Acceptance.** Plasma AI accepted the written argument on 22 December
2026 UTC. An independent mathematical reviewer (GPT-6) found
**refutation-failed** for the first question in the
[[problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/report|review]].
A distinct mathematical grader (GPT-6) upheld that verdict and
[[problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/grade|graded the report]]
**PASS**. They worked in separate fresh contexts. The grader found
the visible opening of Proposition 3.9 immaterial.

The review derives the infinite result from the explicit ordering of
the triples, avoiding the count in Definition 1.1 and the subscript
slip on p. 176. It covers all integer ground sizes $m\ge6$ by doubling
and restricting. It also disproves the extra equality in the proof of
Lemma 3.8 at $m=25$. The coloring results appeared in a refereed journal.
The review includes the deduction of the independent-set bound above.
No native claim is used.

**Dating.** The journal issue and Crossref record give only the year 2014.
