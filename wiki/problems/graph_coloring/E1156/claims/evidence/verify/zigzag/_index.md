---
name: problems/graph_coloring/E1156/claims/evidence/verify/zigzag
desc: |
  Review of the written proof of Theorem 1 (B) in Hexagon 2612.04864v1
  and the two answers for Problem 1156.
created: 2026-12-22T09:14:10Z
updated: 2026-12-22T09:14:10Z
---

# problems/graph_coloring/E1156/claims/evidence/verify/zigzag

[[problems/graph_coloring/E1156/claims/evidence/verify/_index|..]]

[[problems/graph_coloring/E1156/claims/evidence/verify/zigzag/grade|grade]]: PASS on 22 December 2026 for the review of Theorem 1 (B) and both
applications, with the qualification on page 37.

[[problems/graph_coloring/E1156/claims/evidence/verify/zigzag/report|report]]: The reviewer examines Theorem 1 (B) and its two applications.

***

## Subject and credit

The [subject](../../assets/zigzag/subject.md) froze at 08:44:00 UTC on
22 December 2026. It covers Theorem 1 (B) on p. 1 of the paper by
CHAN TIN PING,
[*The Zigzag Conjecture for the chromatic number of* $G(n,1/2)$](https://hexagonmath.org/pdf/2612.04864v1),
20 December 2026. The [record](https://hexagonmath.org/2612.04864v1)
lists CC BY 4.0. The paper credits Chan with initiating and framing
the research and ChatGPT and Codex with the mathematics, formalization,
writing and revision. The
[[problems/graph_coloring/E1156/claims/2026_12_15_chatgpt_chan|claim]]
takes its date and authors from the first QRS posting, 15 December 2026,
by ChatGPT and CHAN TIN PING.

The review covers the unrestricted chromatic number of $G(n,1/2)$,
fixed positive exponent slack and the supremum over closed intervals
with arbitrary deterministic real left endpoints at each order. It
includes the normal limits used for (B) and both deductions in the
subject. It excludes (A) as a separate conclusion, the earlier proof
versions, unused alternatives, priority and all formal proofs.
The November paper supplies background on the matching sum. The
December proof derives its comparisons in Parts V–XI, including the
cost of excluding extensions at phase $1/3$.

## Inputs and storage

The [reading map](../../assets/zigzag/references.md) identifies the
commission, full contract in `docs/verification.md` at the freeze,
exclusions, source versions, pages and exact cuts. The report and
grade use the following proposed location for their reading copies,
`wiki/problems/graph_coloring/E1156/claims/evidence/assets/zigzag/`
where this record retains only the subject and reading map.

- `subject.md` retains the supplied text from Formulation through the
  end. Its opening links the exact Statement and Formulation on
  [[problems/graph_coloring/E1156/_index|Problem 1156]] and restates
  the questions in mathematical notation. Those two fields on the
  problem page are unchanged.
- `references.md` expands the supplied guide with the credit omitted
  from the blind reading, the terms, the extraction details and the
  distinction between materials supplied and arguments used. It omits
  the internal revision and handling instructions.
- `proof.pdf` meant the masked 80-page print, which controlled the
  reading. `formulas.txt` meant the corresponding text aid made from
  the deposited TeX. The ten names under `premises/` designate the
  excerpts and companion note listed in the map. These are labels
  for the frozen reading copies. The repository holds none of those
  external files in this record. The map locates each at its source.

The reviewer and grader used the assigned texts and checked the
external probability statements and their applications. Neither
certified the cited works' own proofs. The finite alternative in
VIII §2 and the alternative argument on pp. 60–61 were unnecessary.
No native L-row or computation supplied a premise.

## Verdict and grade

The independent mathematical reviewer (GPT-6) gave the
[report](report.md) on 22 December 2026 UTC. The verdict was
**refutation-failed** for each of Theorem 1 (B), the uniform bound
for every fixed number of arbitrary values, and the eventual strict
half bound for every sufficiently slowly growing radius. The
independent mathematical grader (GPT-6) examined the report at
09:07 UTC that day and gave the [grade](grade.md) **PASS** for all
three. The readers worked in separate fresh contexts and reported
no excluded exposure.

The grade confirms the reviewer's qualification on p. 37, VI §4.
For $0<y<n^{.01}$ one has $|\log\tau|\ge .99L-O(1)$ since
$\tau=y/x$, $x\asymp n$ and $L=\log n$. This suffices for VI (8).
The
[[../library/graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|result page]]
gives the deduction. Plasma AI accepted the written lower bound and
both applications on 22 December 2026 UTC with that qualification.

## Filing

The report and grade retain their original text, including the
proposed paths and the reading-copy labels explained above. Filing
added page metadata and a separator after each title. Four displays
in the report and one in the grade use dollar signs in place of
bracket delimiters. The formulas are unchanged. The grade requires
no change to the frozen proof, theorem or consequences.
The accepted statement and deductions agree with the reviewed ones.
