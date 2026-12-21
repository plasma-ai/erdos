---
name: set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges
desc: |
  Liu claims the asymptotic threshold for two disjoint pairs of edges
  with equal unions for all fixed uniformities at least three, with
  an exact formula from uniformity four onward for large ground sets.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges

[[set_systems/_index|..]]

[[set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges/theorem_1|theorem_1]]: Liu claims at most $\binom n2$ triples in an avoiding family, and an
eventual maximum of $\binom{n-1}{r-1}+\lfloor(n-1)/r\rfloor$ for
each fixed $r\ge4$.

***

Yilin Liu,
[Extremal Uniform Hypergraphs with Distinct Unions of Disjoint Edges](https://github.com/icekylinx/jsp-000523-proof/blob/264a53c8375af72b34a14d808593b07a9830287e/paper/proof.pdf),
47 pages, dated 27 September 2026. The
[public submission](https://github.com/TheJustinSunPrize/awards/pull/4609)
of 29 September links the manuscript and Lean development in
[icekylinx/jsp-000523-proof](https://github.com/icekylinx/jsp-000523-proof)
at `264a53c8375af72b34a14d808593b07a9830287e`. The
[Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-11-23-000012&version=1)
of 23 November 2026 identifies the port at
`59d41a6a1f3b8f99f148fa21b21e834525eed3a5`. Liu credits OpenAI Codex
with assistance on the mathematics, manuscript and Lean proof
(`CONTRIBUTIONS.md`).

**Digest.** In
[[set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges/theorem_1|Theorem 1]]
Liu bounds the number of triples in a family avoiding repeated unions.
For larger uniformities Liu compares the number of edges missing from
a star to the number of edges outside it. The extremal count gives the
forcing threshold by adding one.

**License.** The September repository has no license file at its root.
The November README expressly releases that snapshot and the manuscript
under Apache 2.0 (`LICENSE` and README, read 2026-12-20). The PDF is
identical in the two revisions. No file is held.

**Read status.** Claims checked on the printed first page, with the
equality cases on pp. 30 and 34. The definitions, main declarations and
the proof's final steps in Lean were read. The argument was not checked
throughout and neither version was built here.

**Bears on.** The coefficient of the binomial term in
[[../wiki/problems/set_systems/E0643/_index|Problem 643]] is claimed to
be one for both triples and larger edges.
