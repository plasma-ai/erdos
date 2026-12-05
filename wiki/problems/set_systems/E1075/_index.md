---
name: problems/set_systems/E1075
title: Problem 1075
desc: |
  Asks whether each $r\ge3$ has some $c_r>r^{-r}$ such that, for every
  $\epsilon>0$ and large $n$, every $r$-uniform hypergraph on $n$ vertices with
  at least $(1+\epsilon)(n/r)^r$ edges has subgraphs on $m\to\infty$ vertices
  with at least $c_rm^r$ edges.
tags:
- Hypergraphs
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T02:37:01Z
---

# Problem 1075

[[problems/set_systems/_index|..]]

[[problems/set_systems/E1075/claims/_index|claims/]]: The 1 claim page of Problem 1075, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $r\geq 3$. There exists $c_r>r^{-r}$ such that, for any
$\epsilon>0$, if $n$ is sufficiently large, the following holds.

Any $r$-uniform hypergraph on $n$ vertices with at least $(1+\epsilon)(n/r)^r$
many edges contains a subgraph on $m$ vertices with at least $c_rm^r$ edges,
where $m=m(n)\to \infty$ as $n\to \infty$.

**Formulation.** The Statement asserts its conclusion for every $r\ge3$, each
$r$ with its own constant $c_r$, and the formal-conjectures statement below
quantifies over all $r\ge3$ in the same way. A counterexample at one value of
$r$ therefore refutes the Statement, while the question at each other $r$
remains a question of its own. Erdős posed the conjecture in [Er74c, pp.
79--80] and restated it in [Er90b, p. 15] as the weakest form of his jumping
constant conjecture; the Current assessment gives that reading.

**Status.** Claimed: Qiyuan Gu's pending full claim, recorded on
[[problems/set_systems/E1075/claims/2026_09_05_gu|its claim page]], states
counterexamples for every $r\ge5$, which would refute the Statement. The
manuscript builds explicit $5$-uniform hypergraphs whose Lagrangians exceed
$5^{-5}$ by margins tending to $0$, takes their blow-ups, and lifts them to
every larger $r$; it leaves $r=3$ and $r=4$ open. It is not refereed and was
not checked here. What is proved is Erdős's theorem [Er64f] that $\epsilon n^r$
edges already force subgraphs on $m\to\infty$ vertices with $(m/r)^r$ edges,
so $c_r=r^{-r}$ is attained even under that weaker hypothesis. The question is
whether the
threshold $(1+\epsilon)(n/r)^r$ forces a constant above $r^{-r}$. This is
Erdős's question whether the density $r!/r^r$ is a jump for $r$-uniform
hypergraphs, which the refereed literature leaves open for every $r\ge3$. The
smallest proved non-jumps lie at twice that density or a little above
[Sh26], and jumps are known just above $3!/3^3=2/9$ [BT11].

**Source.** [erdosproblems.com/1075](https://www.erdosproblems.com/1075),
accessed 2026-12-05: the problem page (last edited 5 October 2025; header
[Er74c, p. 80]; commentary crediting [Er64f] with the case $c_r=r^{-r}$ for
hypergraphs with at least $\epsilon n^r$ edges), its three-comment thread (18
October 2025 and 11 July 2026) and its proof-claims tab, which carries Gu's
claim of 5 September 2026. Bloom's catalog labeled the problem OPEN, with the
note that it cannot be resolved by a finite computation. Cite as: T. F.
Bloom, Erdős Problem #1075, https://www.erdosproblems.com/1075, accessed
2026-12-05.

**References.**

- [Er64f] Erdős, P., On extremal problems of graphs and generalized graphs.
  Israel J. Math. 2 (1964), 183--190; Theorem 1, p. 185; display (18'),
  p. 188, with p. 189's remark that it follows from the upper bound of
  Theorem 1. Library home:
  [[../library/extremal_graph_theory/erdos_1964_extremal_problems_graphs_generalized_graphs/_index|erdos_1964_extremal_problems_graphs_generalized_graphs]];
  result page
  [[../library/extremal_graph_theory/erdos_1964_extremal_problems_graphs_generalized_graphs/theorem_1|Theorem 1]].
- [Er74c] Erdős, P., Extremal problems on graphs and hypergraphs. In
  Hypergraph Seminar, Lecture Notes in Math. 411, Springer (1974), 75--84,
  DOI 10.1007/BFb0066181; the conjecture, pp. 79--80. Library home:
  [[../library/extremal_graph_theory/erdos_1974_extremal_problems_graphs_hypergraphs/_index|erdos_1974_extremal_problems_graphs_hypergraphs]].
- [Er90b] Erdős, P., Problems and results on graphs and hypergraphs:
  similarities and differences. In Mathematics of Ramsey Theory, Algorithms
  and Combinatorics 5, Springer (1990), 12--28; Section 2, the jumping
  constant conjecture, pp. 15--16. Library home:
  [[../library/ramsey_theory/erdos_1990_problems_results_graphs_hypergraphs_similarities_differences/_index|erdos_1990_problems_results_graphs_hypergraphs_similarities_differences]].
- [FR84] Frankl, P. and Rödl, V., Hypergraphs do not jump. Combinatorica 4
  (1984), 149--159, DOI 10.1007/BF02579215. Not read here; its non-jumps and
  its criterion are cited as [Er90b, pp. 15--16] and [BT11, pp. 1--2] state
  them.
- [Pe09] Peng, Y., On jumping densities of hypergraphs. Graphs Combin. 25
  (2009), 759--766. Not read here; its lifting theorem is cited as [Sh26,
  Theorem 1.1] states it.
- [BT11] Baber, R. and Talbot, J., Hypergraphs do jump. Combin. Probab.
  Comput. 20 (2011), 161--171, DOI 10.1017/S0963548310000222; read as
  arXiv:1004.3733v2: Theorem 1.1, p. 2; Theorem 1.2 (the Frankl--Rödl
  criterion), p. 2; the account of the case $2/9$, pp. 2--3. Library home:
  [[../library/set_systems/baber_talbot_2011_hypergraphs_do_jump/_index|baber_talbot_2011_hypergraphs_do_jump]];
  result page
  [[../library/set_systems/baber_talbot_2011_hypergraphs_do_jump/theorem_1_1|Theorem 1.1]].
- [Ko25] Komorech, V., Non-jumping densities of 3-uniform hypergraphs.
  arXiv:2511.07715v2 (2026); Proposition 1.4 and the survey of jumps, p. 2.
  Library home:
  [[../library/set_systems/komorech_2025_non_jumping_densities_3_uniform_hypergraphs/_index|komorech_2025_non_jumping_densities_3_uniform_hypergraphs]];
  result page
  [[../library/set_systems/komorech_2025_non_jumping_densities_3_uniform_hypergraphs/proposition_1_4|Proposition 1.4]].
- [Sh26] Shaw, B. R., Minimal hypergraph non-jumps. European J. Combin. 137
  (2026), 104400, DOI 10.1016/j.ejc.2026.104400; read as arXiv:2506.09620v1:
  Theorems 1.2 and 1.3, p. 2; Theorem 4.3, p. 13; the closing remarks,
  p. 14. Library
  home:
  [[../library/set_systems/shaw_2026_minimal_hypergraph_non_jumps/_index|shaw_2026_minimal_hypergraph_non_jumps]];
  result pages
  [[../library/set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_1_2|Theorem 1.2]]
  and
  [[../library/set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_4_3|Theorem 4.3]].
- [LM26] Liu, X. and Mubayi, D., The number $4/9$ is a non-jump for
  $3$-graphs. arXiv:2605.13567v1 (2026), preprint; Theorem 1.1, p. 2;
  Conjecture 1.2, p. 3. Library home:
  [[../library/set_systems/liu_2026_number_4_9_is_non_jump/_index|liu_2026_number_4_9_is_non_jump]].
- [Gu26] Counterexamples to Erdős Problem 1075. Zenodo record 22667633
  (version v7 of concept DOI 10.5281/zenodo.22367904, published 8 September
  2026, creator given as Anonymous), the file
  `erdos-1075-counterexample.pdf` (9 pages), read 2026-12-05; Theorem 1 and
  Proposition 2, p. 2; Lemma 6, p. 5; Corollary 7, p. 7. Not refereed; the
  claim and its provenance are on
  [[problems/set_systems/E1075/claims/2026_09_05_gu|its claim page]].

**Formalization.** The formal-conjectures file
[FormalConjectures/ErdosProblems/1075.lean](https://github.com/google-deepmind/formal-conjectures/blob/83397bad317ac2cf180ffd418f791b8613d1a78f/FormalConjectures/ErdosProblems/1075.lean),
added on 2026-10-07 and unchanged when read on 2026-12-05, states `erdos_1075`
as research open, for all $r\ge3$ at once and with subgraphs of exactly
$m(n)$ vertices, with no proof. The claimant's Lean archive is described on
the claim page; it has not been built here.

## Current assessment

**The question.** Measure an $r$-uniform hypergraph's density as its number of
edges divided by $\binom{v}{r}$. Then $(1+\epsilon)(n/r)^r$ edges is density
at least $r!/r^r$ plus a fixed amount for large $n$, and $c_rm^r$ edges with
$c_r>r^{-r}$ is density at least $r!/r^r$ plus a fixed amount once $m$ is
large. A density $\alpha$ is a *jump* for $r$ when some $c>0$ makes every
large $r$-graph of density at least $\alpha+\epsilon$ contain subgraphs of
every fixed order with density at least $\alpha+c$ ([Ko25, Proposition 1.4];
[BT11, p. 1]). Problem 1075 at a given $r$ asks exactly whether $r!/r^r$ is a
jump for $r$: subgraphs of fixed order $t$ follow from subgraphs on $m\ge t$
vertices by averaging over their $t$-subsets, and subgraphs on $m(n)\to\infty$
vertices follow from the fixed-order form by letting the order grow slowly
with $n$. This translation is routine and is made here; Gu's manuscript states
it too (p. 1). Erdős called the conjecture the weakest form of his jumping
constant conjecture and wrote: "This modest looking conjecture seems to
present great difficulties and it is not even known for $r = 3$" [Er90b,
p. 15].

**What is proved.** Erdős [Er64f, display (18'), p. 188] proved that every
$r$-graph on $n$ vertices with at least $\epsilon n^r$ edges contains a
complete $r$-partite $r$-graph with $l=\lfloor c(\log n)^{1/(r-1)}\rfloor$
vertices in each class, for a small $c$ depending on $\epsilon$ and $r$; on
$m=rl$ vertices it has $(m/r)^r$ edges. In the language of jumps, every
$\alpha<r!/r^r$ is a jump ([BT11, p. 2] derives this from the Frankl--Rödl
criterion with a single edge, whose Lagrangian is $r!/r^r$). Erdős also
conjectured that every $\alpha\in[0,1)$ is a jump; Frankl and Rödl [FR84]
disproved this with non-jumps for every $r\ge3$ ([Er90b, pp. 15--16]; [BT11,
p. 2]). The refereed bounds around the endpoint are the following. Shaw
[Sh26, Theorem 1.2] proved that $2\cdot r!/r^r$ is a non-jump for every
$r\ge4$ and [Sh26, Theorem 1.3] that $\frac6{121}(5\sqrt5-2)=0.4552\ldots$ is
one for $r=3$, and showed that the finite-pattern
form of the Frankl--Rödl method can prove no smaller non-jump [Sh26, Theorem
4.3]. Baber and Talbot [BT11, Theorem 1.1] proved by flag algebras that every
density in $[0.2299,0.2316)$ is a jump for $r=3$, the first jumps at or above
$r!/r^r$ for any $r\ge3$. They also showed that the family of $3$-graphs Erdős
had suggested for proving $2/9$ a jump fails, and reported numerical evidence
that a jump at $2/9$, if there is one, has size at most $0.00009254$ (pp.
2--3). Shaw's closing remark (p. 14) says that deciding whether $2/9$ is a jump
"will require new techniques". By Peng's lifting theorem [Pe09], as [Sh26,
Theorem 1.1] states it, a non-jump $\alpha\,r!/r^r$ for $r$-graphs gives the
non-jump $\alpha\,s!/s^s$ for every $s\ge r$; so a negative answer at $r=3$
would give one at every $r$, but a negative answer at larger $r$ says nothing
about smaller $r$. Among unrefereed work, Liu and Mubayi's preprint [LM26]
states that $4/9=2\cdot3!/3^3$ is a non-jump for $3$-graphs and conjectures
that every number in $[0,4/9)$ is a jump, which would answer the case $r=3$
in the affirmative.

**The pending claim.** Gu's manuscript [Gu26] claims a negative answer for
every $r\ge5$. Its Theorem 1 (p. 2) states that for every $\gamma>5^{-5}$
there are $\epsilon>0$ and arbitrarily large $5$-uniform hypergraphs $H$ with
$e(H)\ge(1+\epsilon)(v(H)/5)^5$ and $e(H[S])<\gamma|S|^5$ for every nonempty
$S\subseteq V(H)$; Corollary 7 (p. 7) states the same for every $r\ge5$, with
$r^{-r}$ and $(v(H)/r)^r$. The base objects are explicit $5$-uniform
hypergraphs $G_n$ on $2n+7$ vertices, built by coupling two cubic forms
around a cycle, whose Lagrangians (without the factor $r!$) are claimed to
satisfy $5^{-5}(1+1/(4(3n)^3))\le\lambda(G_n)\le5^{-5}+1/(4!\,n)$
(Proposition 2, p. 2). The lower bound comes from an explicit weighting. The
upper bound rests on Lemma 6 (p. 5), that the open path obtained by cutting
the cycle has Lagrangian exactly $5^{-5}$. Balanced blow-ups of $G_n$ are the
hosts, and every induced subgraph of a blow-up has at most $\lambda(G_n)$
times $|S|^5$ edges. Adjoining $r-5$ common vertices to every edge lifts the
construction to uniformity $r$. If correct, this shows that $r!/r^r$ is a
non-jump for every $r\ge5$. That lies below Shaw's barrier, which concerns a
single finite pattern, whereas the claim uses the growing sequence $G_n$. The
manuscript's concluding remarks say that the template fails at $r=4$ and does
not exist at $r=3$. The manuscript declares that an AI system proposed the
construction and the estimates. The claim is not refereed, and this
repository has not checked its proof or built its Lean archive.

**The erdosproblems.com thread.** Two comments of 18 October 2025, by Zach
Hunter, say that the condition $m(n)\to\infty$ can be dropped, by a
supersaturation argument, and propose a route: it would suffice that the
family of $r$-graphs formed by $K^{(r)}_{r,\dots,r}$ and one further edge has
Turán number $(r^{-r}+o(1))n^r$. A comment of 11 July 2026, by Johan Land, relaying
the AI system Opus 4.8, states that this fails for $r=3$: the balanced
blow-up of the $2$-$(6,3,2)$ design contains no member of that family and has
$\frac5{108}n^3>\frac1{27}n^3$ edges. That would rule out the proposed route,
not answer the problem; the freeness claim was not checked here.

**What remains open.** For $r=3$ and $r=4$ the question is open on every source
read, the case $r=3$ being Erdős's question whether $2/9$ is a jump. For
$r\ge5$ it is open in the refereed literature and turns on Gu's pending
claim; if that claim holds, the Statement as posed is false, while the cases
$r=3$ and $r=4$ remain open.

**Search scope and read depth.** On 2026-12-05: the erdosproblems.com problem
page, thread and proof-claims tab as saved that day, with the saved copy of
5 September 2026 for the label; the erdosproblems.ai discussion endpoint for
the problem (no claims); the formal-conjectures file and its history; the
Zenodo record [Gu26] and its manuscript; the arXiv records and texts of
[Sh26] and [BT11] and the Crossref record of [Sh26]; web searches for
non-jump and jump results at $r!/r^r$ and for the question at $2/9$, which
found nothing later than [LM26]; and the library's cards for [Er64f],
[Er74c], [Er90b], [Ko25] and [LM26]. Not searched: MathSciNet, zbMATH,
Google Scholar, X, and the arXiv listing search, which was rate-limited.
Read depth: the statements cited from [Er64f], [Er74c], [Ko25], [Sh26] and
[BT11] are checked clause by clause on their cards or result pages, and
[Er90b, p. 15] was read on the page image for this account; their proofs were
read for structure at most. [FR84] and [Pe09] were not read. [Gu26] was read
in full, but its proofs were not checked, and nothing on this page is
independently reviewed.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/erdos_1964_extremal_problems_graphs_generalized_graphs/_index|erdos_1964_extremal_problems_graphs_generalized_graphs]]
- [[../library/extremal_graph_theory/erdos_1974_extremal_problems_graphs_hypergraphs/_index|erdos_1974_extremal_problems_graphs_hypergraphs]]
- [[../library/set_systems/baber_talbot_2011_hypergraphs_do_jump/_index|baber_talbot_2011_hypergraphs_do_jump]]
- [[../library/set_systems/baber_talbot_2011_hypergraphs_do_jump/theorem_1_1|baber_talbot_2011_hypergraphs_do_jump / theorem_1_1]]
- [[../library/set_systems/shaw_2026_minimal_hypergraph_non_jumps/_index|shaw_2026_minimal_hypergraph_non_jumps]]
- [[../library/set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_1_2|shaw_2026_minimal_hypergraph_non_jumps / theorem_1_2]]
- [[../library/set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_4_3|shaw_2026_minimal_hypergraph_non_jumps / theorem_4_3]]

<!-- END problem library links -->
