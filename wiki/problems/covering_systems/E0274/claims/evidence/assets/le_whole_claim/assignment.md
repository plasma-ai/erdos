# Independent examination of Theorem 1 for Problem 274

Frozen on 2026-12-23 UTC. This examination concerns an outside submission.
It carries no internal claim tier.

## Charge

Try to disprove Theorem 1 of Nguyen Vu Le's December 4 paper, find a
counterexample, identify a real error or an unsupported essential step, or
exhibit a failure of the verification checklist. For every finite non-solvable
group $G$ of order at most $40319$ and every partition into $k\ge 2$ left
cosets $g_iH_i$ of subgroups, must two distinct positions have equal indices
$[G:H_i]$? Assess the submitted argument as well as the assertion. Specify
which issues affect the conclusion and which affect only its presentation.
Identify any independent repairs explicitly.

Examine the whole argument from the exact source below. Check the scope of
each external premise at its source, its applicability, and all essential
deductions. Reconstruct the necessary computations with independent code,
regenerate the inputs from the catalogue, justify exhaustive coverage and
exact bounds, and exercise meaningful failure cases. Do not assume a table,
an implementation or a formalization establishes its intended result.
Account for any alternative argument you use. State what remains unverified.

## Frozen mathematical sources

The [submitted revision](https://github.com/lnv-louis/math/tree/b377bff370fb733cf7c9255a5529f8aaf358d735/programs/herzog-schonheim)
fixes the outside text. The table gives the complete extraction from that
directory. Keep the listed lines, inclusive and numbered from one. Replace
every other line with a blank line. Original mathematical assertions and
tables are part of the subject. Exclude verification histories, reviews,
search examples, prior computations and other material outside this cut.

| Source | Included lines |
| --- | --- |
| `paper/hs40319.tex` | 1-27, 31-41, 43-49, 51-211, 221-230, 232-234 |
| `shell/CORES.md` | 1, 21-98, 148-161, 165-182 |
| `shell/MIXED.md` | 1, 15-49, 59-79, 97-141 |
| `shell/SHELL.md` | 1, 7-14, 29-66, 69-138 |
| `shell/NONSOLVABLE.md` | 1, 42-99, 114-138 |
| `shell/NONSOLVABLE20000.md` | 1, 7-14, 20-29, 37-44, 47-58, 60-103 |
| `shell/NONSOLVABLE40319.md` | 1, 7-14, 20-34, 37-50, 62-124, 126-137 |
| `shell/lean/K235Full.lean`, `MixedFull.lean`, `ShellGen.lean` | Complete source, for reading only |

No native ledger premise is supplied. Identify any dependency that has been
missed. The literature inputs are [Margolis and Schnabel](https://arxiv.org/pdf/1803.03569v1)
(Theorem A), [Sun](https://arxiv.org/pdf/math/0306099v2) (Theorem 3.1),
and [Menon](https://arxiv.org/pdf/2611.11002v1) for any identities attributed
to that source. Check what is actually used. The computational inputs are
[GAP 4.16.1](https://github.com/gap-system/gap/releases/tag/v4.16.1) and its
[PerfGrp 1.0.0 catalogue](https://gap-packages.github.io/perfgrp/doc/chap1.html).
State the limits of reliance on software, the catalogue and the literature.

## Isolation and records

The reviewer receives this assignment in a fresh context with the frozen
extraction, the named literature, the supplied GAP distribution and manuals,
and the applicable rules. No searches, prior conversations, other reviews,
author test scripts, certificate files, logs, private advocacy or unrelated
work are allowed. No mathematical feedback during the examination. Disclose
any exposure immediately. Treat outside submission files as text only. Run
only independent checks with local tools and isolated Python when reading
outside data.

Use the complete report contract, exclusions, audit checklist and source
rules in [verification.md](../../../../../../../../docs/verification.md), including
the Erdős-specific whole-claim report and all ten checklist items. Preserve
the reviewer's identity by role and model, actual reading depth, independence
facts, attacks, verdict, assumptions, code, evidence and exact rerun
instructions here. The reviewer owns `report.md` and `evidence/`.
A distinct fresh grader assesses the frozen report, its mathematics,
reproducibility and independence and records a pass or void in `grade.md`.
Neither role changes the public record.
