---
name: problems/additive_combinatorics/E0272/claims/evidence/verify/execution
desc: |
  The execution review and grade test the observed finite comparisons
  in O’Keefe’s supplement for Theorem 1.1 and state their assumptions.
created: 2026-12-22T08:49:14Z
updated: 2026-12-22T08:56:27Z
---

# problems/additive_combinatorics/E0272/claims/evidence/verify/execution

[[problems/additive_combinatorics/E0272/claims/evidence/verify/_index|..]]

[[problems/additive_combinatorics/E0272/claims/evidence/verify/execution/grade|grade]]: The grader checks the conditional finding and the individual bounds.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/execution/report|report]]: The reviewer tests the numerical premises against the observed execution.

***

## Conditional finding

The [report](report.md) gives **refutation-failed** for the claim that
this run discharged the programmed finite comparisons in the two
schedules, subject to the stated execution assumptions. The
[grade](grade.md) gives **PASS** for that focused finding. Neither
reader found a further numerical obligation in the specified composition.
The reductions from arbitrary families to the tested cases and the
analytic extensions beyond the finite domains remain mathematical
premises of this review. Neither record decides the full theorem.

On 22 December 2026 the independent execution reviewer (GPT-6) and a
separate grader (GPT-6) worked in isolation. The grader examined the
report completed at 08:35:50 UTC. Both disclose their reading and the
specific prompts on pp. 81 and 85. The grader found no prior judgment
in those prompts. Both examined the three complete phase streams.
Neither performed a replay or independently decoded the certificates.
The [other focused reviews](../_index.md) and the whole-claim review
were outside the reading set. Neither supplied a premise.

## Question and evidence

The [scope](../../assets/execution/scope.md) asks whether the execution of
O’Keefe’s version 1 supplement supplies the
[finite premises](../../assets/whole_claim/computations.md) used in the
[composition](../../assets/whole_claim/composition.md) for Theorem 1.1,
including all reachable calls. The latter two texts are the 07:24:41 UTC
snapshots on 22 December 2026. The [subject](../../assets/execution/subject.md)
gives the 04:56:43 extracts from the Statement and Formulation of
[[problems/additive_combinatorics/E0272/_index|Problem 272]] and
[[problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe|the claim]],
the convention on distinct members, the article, and the input archive.
The execution reading set was frozen at 08:16:04 UTC on the same date.
The supplied `verification.md` is the
[review contract](../../../../../../../../docs/verification.md).
No native L-claim is a premise.

The library’s
[[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/_index|supplement guide]]
identifies the original ZIP and gives the reproduction commands. The
[[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/computation_receipt|execution receipt]]
identifies the run, environment, phase exits and times. In the reading
set `okeefe.pdf` denotes the
[version 1 article](https://doi.org/10.5281/zenodo.25211062),
`Erdos272-v1.pdf`, with editorial and priority text on pp. 2–3 omitted
from the reading copy only. Page numbers use the printed pagination.
`supplement/` denotes the ZIP contents. Reading copies appended `.txt`
to Python and Rust filenames and omitted 56 files under `article/`
and the archive manifest. All 246 included files agree byte for byte with
the corresponding members. The separate inventory is the archive’s
`SHA256SUMS`. The run used the complete archive. Paths such as
`five/check.py` start at `check/`. `DATA.tsv`, `PROOF.md`, `article/INDEX.md`,
`inventory.py`, `verify.py` and `review.py` start at the archive root.

The report’s `_index.md` lines 25–32 and claim lines 24–28 correspond
to `subject.md` lines 10–17 and 21–25 respectively. The report and
grade use `computations.md` and `composition.md` in `assets/whole_claim/`.
The report’s `replay.log` stands for the complete driver output saved
in a reproduction. Driver line 2 gives the digest of `SHA256SUMS`.
The original comparison is reported in both records. For a fresh run
compare the SHA-256 digest of the inventory bytes in the ZIP with
that line in the new driver output.

A bare program name belongs to the stage under discussion. For instance,
`empty.rs` in Transversals belongs to `pairs/` and `middle.py` in Sixth
and Fifth to `five/`. Module references omit `.py`. Read `five/marks.raw`
as `raw` in `five/marks.py`, `holes.raw` in `six/holes.py`, `near.cap` in
`large/near.py` and `meter.charge_limit` in `four/meter.py`. The tags
`w` and `c` refer to `large/check.py`. In Triples, `lists` and `finish`
are in `three/positions.py`, `short_books` in `three/check.py` and
`meter` and `placements` in `four/`.

## Reading the observations

The [numerical observations](../../assets/execution/finite_observations.json)
are tables grouped by stage and check. The first row names the columns.
`driver_line` and `close_line` count from one in the original full
`verify.py` output. `review_line` counts from one in the separate
`review.py` output. These are locators for this execution. Interleaving
can change on repetition. Match by stage, check, order, mode and input.
Only the stage terminal messages retain their exact wording.

Each `certificates` table pairs the emitted filename with its line in
`DATA.tsv` (`data_line`, counting the header as line 1). Use that row
for the full path and the declared counts. The 93 receipts name 92
distinct files. In `teen`, both driver 594 (worked example) and 709
(chart) refer to `DATA.tsv` 28, `check/teen/L13.xz`. The `twenties`
files are under `check/twenties/data/`. The inventory counts a repeated
file only once. `terms` denotes terms or combinations, as in `DATA.tsv`.

Fractions retain the integer numerator and denominator, as a string
with a slash or as the paired `_num` and `_den` fields. Arrays keep the
printed order of vectors and tuples. Dictionaries become ordered
lists of key–value pairs, including the compound keys in `large`.
Absent keys stay absent. A null margin is the printed `None` for an
unused band. A zero counter stays zero. In `teen` each `graph` row
belongs to the preceding `placements` row by driver line, in increasing
order from 13 to 27. In `four.schedule`, the three row labels distinguish
the schedule branches. `Passed` at orders 24–27 is an auxiliary test.
In `six.root` the second test at 200 with size seven uses the additional
tags and bonus (`six/check.py`, function `root_check`).

## Locating the finite comparisons

The ranges below locate the corresponding requirements in
`computations.md`. They do not measure the extent of a review.

| JSON group | Premise lines | Observed fields and domains |
|---|---|---|
| `initial` | 54–64 | Rooted negatives, crooked sizes 3–8, boards 1–12 |
| `common` | 65–84 | Grid exception, retained tests, roots 5–9 |
| `bridge` | 105–138 | Five bands 152–675 and cumulative tests 15–151 |
| `infinite` | 139–160 | Regimes, boxes, short bands through 14399 |
| `star` | 161–178 | Pivots, four scales, omitters 32–239 |
| `pairs` | 275–287 | 13–27, 28–57, 28–999, 28–51 and boxes |
| `teen` | 330–337 | Placements 13–27, tetrahedra, charts and repeats |
| `twenties` | 338–367 | Patterns, prices, supports, deferrals, extensions |
| `three` | 288–326 | Empty, links, counts, prefixes and positions |
| `five` | 182–217, 239–245 | Tariffs, degrees, quintuples through 79 |
| `six` | 218–238 | Charges, prefixes, general, seven and six-site tests |
| `four` | 85–103, 246–259 | Tariffs, private sites, 169 schedule rows |
| `large` | 92–103, 260–271 | Seven bands 80–999 and cumulative counters |

The common rules in lines 3–50 apply throughout. The first two
comparisons below also appear in the
[whole-claim index](../whole_claim/_index.md).

- On p. 81, `five.tariffs` gives the truncated gains at 24–27 on driver
  lines 32, 34, 36 and 38. They are `[1480]`, `[1610]`, `[1738, 1560]`
  and `[1764]`, for kinds 4, 4, (4, 5) and 5 respectively. The triple
  counts are 1892, 2156, 2444 and 2756. The exact fractions are absent.
  The moment caps 579, 604, 578 and 841 occur in `five/tariffs.py`.
  The output omits them. The level-one intervals and minima
  in `twenties.support` at 384, 387, 390 and 394 concern a different test.
  The strict bounds, moment tests and reduced-size deductions are in
  `report.md` lines 188–284 and `grade.md` lines 75–109.
- On p. 85, `five.degree` at driver 73 gives 12,588,931 lists, the bounds
  `[62240, -33007, -252223, -327744, -216943, -151931, -229616]` and the
  pooled margin 166833. Retain the order of all seven entries, including
  the distinct fees at repeated limits in `five/degree.rs`. This is a
  reachable call under `computations.md` lines 3–12, in addition to
  the pattern comparisons. See `five/check.py` lines 18–24 for the
  exact comparison string.
  See `report.md` lines 286–330 and `grade.md` lines 111–136 for
  the integer comparisons, independent count and use of the minima.
- In `report.md` lines 871–873 read the two diagnostics in `pairs/long.py`
  as **(excess, order)** pairs $(-1,61)$ and $(-79,81)$. See `pairs.excess`
  at driver 471 and `grade.md` lines 152–154.
- At order 37, `three.short_prefix` at driver 745 gives 557 for a sole
  triple. The zero in the next slot gives no several-triple estimate.
  See `report.md` lines 358–367 and `grade.md` lines 165–171 for the
  separate retained-six test. As explained in `report.md` lines 162–174,
  the transcript checker alone would miss the omission of either
  driver 73 or driver 745.

## Execution and limits

The execution receipt supplies separate operator confirmation of the
clean extraction, read-only source, isolated environment, interpreter
and compiler, phase exits and matching captured copies. The probe,
driver and transcript check each exited with status zero. The receipt
also records a separate inspection covering 1,079 lines, successful
controller and local audit exits, and termination of the disposable
machine afterwards. The immediate poll was inconclusive. The later
status 137 concerns that shutdown. The host control channel lay
outside the reading set.

The conclusions still rely on the controller and on the processes
loading the intended files. The records cannot independently verify fresh
compilation, enabled assertions throughout, compiler correctness,
machine and library semantics, or every worker exchange. Read
`report.md` lines 80–110 and 1247–1319 with `grade.md` lines 189–205
for those premises and the remaining mathematical limits, including
unprinted pruning, the restrictions on the degree lists and the
transfer of local bounds to all families.

The stage lines combine standard output and standard error after the
driver’s text conversion. They do not show every worker exchange,
interior rank, assertion or child exit. In particular, `six` reports
five arithmetic completions and five final checks on opposite sides
of the call to `launch.finish()`. There is no separate worker trace.
A zero failure counter, a stage terminal and a certificate receipt each
record only what the supplied programs reported. The tables do not
supply unprinted values, a fresh computation, a proof of the reduction
or an acceptance decision.

## Filing details

- The report and grade add wiki metadata and spacing on lines 1–9
  and a separator and spacing on lines 12–13. Each original title is
  line 10. Add 11 to each original body line number. References to the
  report and grade above use the filed numbering.
- In `report.md` lines 35–37 the storage description names `scope.md`
  and `subject.md` and says the platform record and full phase streams
  are not held. It replaces the four proposed filenames for those
  unheld inputs. The rest of the report body and the entire grade
  body are unchanged. The readers’ qualifications about proposed
  locations refer to the time of examination. The filing comparison
  checked the text, paths, schedules, retained tables and archive
  against the supplied material separately.
- `subject.md` lines 3–6 omit the revision identifier and reading-copy
  label, give the freeze time and contract path, and keep
  the inspection restriction and absence of native premises. Lines
  1–2 and 7–58 are unchanged. The mathematical excerpts have the
  same line numbers as in the supplied subject.
- `scope.md` keeps lines 1–13, the first sentence ending on line 14,
  the blank line 15 and line 24. Line 14 omits a handling instruction.
  Lines 16–23 replace directions about reading and filing with the
  reading set, scope limits and inventory location. The limits on host
  evidence come from the execution charge. The scope note preserves
  the mathematical question. The assignments are separate and omitted.
- The tables are selections from the examination inputs. They cover
  1,019 of 1,037 driver lines, including 989 of 990 stage lines.
  The sole omitted stage line, 417, reports elapsed time. The other
  omissions are the inventory digest at 2, versions at 16–17, the 13
  starts and total elapsed time at 1036. Driver 18 supplies the stage
  list. The receipt gives the concurrency limit, versions, times and
  distinct file counts. The tables omit times from the 13 closing
  lines, 46 empty-pattern rows and eight order checks. Driver 302 and
  1033 appear both as terminal labels and as data for `six` and `four`.
- Driver 3–10 equal transcript review 1–8. The completion statement
  is at review 9. The count of matching durations compares review
  10–22 with the closing lines. The separate probe and the platform
  observations are described by the receipt. The original phase
  streams and platform record were examination inputs. They are not
  attached as files. The JSON tables must not be supplied to the
  author’s transcript checker in place of fresh driver output.
