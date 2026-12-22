---
name: problems/graph_coloring/E1156/claims/evidence/verify/whole_claim
desc: |
  Independent assessment of the conditional moment estimate in Hexagon
  2611.00582v1.
created: 2026-12-22T05:17:13Z
updated: 2026-12-22T09:29:10Z
---

# problems/graph_coloring/E1156/claims/evidence/verify/whole_claim

[[problems/graph_coloring/E1156/claims/evidence/verify/_index|..]]

[[problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1156. The single weighted mean on p. 9 is incorrect.
The finding concerns the November proof.

[[problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1156. The single weighted mean on p. 9 is incorrect.
The finding concerns the November proof.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) identifies the
extracts, manuscript and four outside readings supplied with the
[verification contract](../../../../../../../../docs/verification.md).
The extracts were frozen at 03:46:11 UTC on 22 December 2026. Both readers
used [Hexagon 2611.00582v1](https://hexagonmath.org/pdf/2611.00582v1),
pp. 1–16, dated 17 November 2026 and deposited on 18 November.

## Finding

On 22 December 2026 UTC an independent GPT-6 reviewer charged to refute the
argument returned **proof defective; statement unresolved**. A second
GPT-6 reader in a fresh context graded the [report](report.md) **PASS**.
The [grade](grade.md) independently checks the decisive estimate against
the same material. Each reader records the limits of the examination.

Conditioning on the exact family of independent sets of size $b$ excludes
every new one. On p. 9 the proof omits the cost of excluding extensions
of color classes of size $b-1$. The report bounds the conditional mean in
(A), with the overlap estimates in (B) and the subsequent comparison of
avoidance probabilities. The grade confirms that the error invalidates
the normalization on pp. 9–10. It gives no counterexample to Theorem 1.1.
The [[problems/graph_coloring/E1156/claims/evidence/verify/zigzag/_index|December proof]]
establishes the bound separately and gives both consequences.

## Filing

The subject record omits the private revision and handling instructions.
It gives the freeze time, contract and source locators in their place.
The supplied `proof.pdf`, `premises/hp.pdf`, `premises/agg.pdf`,
`premises/hoeffding.pdf` and `premises/heckel.png` are identified by
edition and page in place of copies. Three filenames are set in code
type. The manuscript and profile file descriptions use past tense.
Library links in the extracts are relative to the wiki root. The lists
of outside results are set as paragraphs with separate displays.

Filing added page metadata and a separator below each title in the report
and grade, wrapped prose and adjusted whitespace around and inside
displays. The wording, formulas and verdicts are unchanged.
