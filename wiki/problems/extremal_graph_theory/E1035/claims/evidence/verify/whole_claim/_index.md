---
name: problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim
desc: |
  Review of the spanning hypercube argument by Howe, Huffman, Kohlmeyer and
  Kruer.
created: 2026-12-22T04:31:40Z
updated: 2026-12-22T04:46:47Z
---

# problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim

[[problems/extremal_graph_theory/E1035/claims/evidence/verify/_index|..]]

[[problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1035. The dimension is arbitrary. The host is a simple
undirected graph and the copy may have extra edges in the host.

[[problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1035. The dimension is arbitrary. The host is a simple
undirected graph and the copy may have extra edges in the host.

***

## Review inputs

The [frozen subject](../../assets/whole_claim/subject.md) preserves
the problem and claim statements examined on 22 December 2026 UTC.
The line numbers match the 04:22:45 UTC extraction. The contract
`verification.md` was `docs/verification.md` as read that day.

- `Spanning_Hypercubes.tex.txt` comprised lines 1–470 and 474–506
  of the [12 December 2026 source](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.tex).
  The 503-line extract omits the acknowledgments. Theorem 1 is at
  lines 51–57 and Theorem 2 at lines 77–82. Lines 84–94 reduce the
  first theorem to the second and treat small dimensions. Sections
  3–10, lines 97–470, prove Theorem 2.
- `hall.pdf` comprised printed pp. 26–27 of P. Hall,
  [On Representatives of Subsets](https://doi.org/10.1112/jlms/s1-10.37.26),
  1935, pages 1–2 of the [scan](https://math.dartmouth.edu/archive/m38s12/public_html/sources/Hall1935.pdf).
  The reading covers the definitions and Theorem 1 at statement depth.
  The reviewer independently proves the finite case used twice.

The extracts are identified by source in place of local copies.
The [review](report.md) returned **refutation-failed** for both
theorems and the affirmative answer to Problem 1035. The separate
[grade](grade.md) was **PASS**. The verdict covers simple undirected
graphs and ordinary subgraph containment. The separate Davis argument
and formal proofs are outside the review.

## Filing

The subject omits a local revision identifier and replaces handling
instructions with the contract path and descriptions of the supplied
texts. The report and grade have page metadata, a separator below the
title and wiki math delimiters. The grade omits one adjective describing
the circulation of the proof. No check, date, scope or verdict changed.
