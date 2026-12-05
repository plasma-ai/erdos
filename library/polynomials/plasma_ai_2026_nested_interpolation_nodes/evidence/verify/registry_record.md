---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/registry_record
title: Palomar verification of the Problem 1132 target
desc: |
  The Palomar registry's sandboxed rebuild and Comparator check of
  Erdos1132.nested_unbounded_excess at the pinned commit, accepted by the Lean
  and nanoda kernels with the three standard axioms; it and the authors' own
  Comparator runs are reported, not counted.
tags: []
sources: []
created: 2026-12-05T10:40:20Z
updated: 2026-12-05T10:40:20Z
---

***

## The registry run

**Subject.** The theorem `Erdos1132.nested_unbounded_excess` of
[plasma-ai/erdos-1132](https://github.com/plasma-ai/erdos-1132), selected by
its `comparator.json` against the statement in `Challenge.lean`, with permitted
axioms `propext`, `Quot.sound` and `Classical.choice`, at commit
62bb47d2a37462e6416a67465f900bfda8cbbb60. That tree is the
[held archive](../assets/erdos_1132_formalization.tar.gz).
`Erdos1132.nested_sharp_limsup` is outside the run's Comparator selection.

**Record.** Palomar registry entry
[PALOMAR-2026-12-03-000010, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000010&version=1),
registered on 2026-12-03, and its verification run,
[PalomarRegistry/PalomarSubmission run 46759644462](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/46759644462),
which ran on 2026-12-01 from 22:26:00 to 22:33:23 UTC. Copies of the entry's
[record](registry/entry.json) and of the run's
[mechanical report](registry/mechanical_report.json), both read on 2026-12-05,
are filed beside this page.

**What the run checked.** The registry's own workflow fetched the source at
that commit, and the dependencies at the revisions its `lake-manifest.json`
pins, with Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679`. It built the
whole project, the vendored library included, on `leanprover/lean4:v4.35.0` in
a bubblewrap sandbox, and ran Comparator against `Challenge.lean`. The report's
Comparator log ends with the nanoda kernel and then Lean's default kernel each
accepting the solution, and "Your solution is okay!"; its status is `pass`. The
registry also ran the con-ron kernel, which accepted 54,400 declarations within
its 30-minute budget; the report records that attempt as accepted. The
registry's trust level for the challenge is `high`: its only dependency is
Mathlib. The run checked the module header and 10,000-line limits on all 121
source files.

**Correspondence with the reviewed inputs.** The report's SHA-256 digests of
`Challenge.lean`, `Solution.lean` and `comparator.json` equal those of the
files at those paths in the held archive, from which the statement review read
`Solution.lean`, and its digest of `Challenge.lean` equals that of the
retained [`Challenge.lean`](../assets/statement_fidelity/Challenge.lean) that
the review read. The entry gives the same digests of `Challenge.lean` and
`Solution.lean` as the report, and the report's digests of
`formalization.yaml`, `lake-manifest.json`, `lakefile.toml` and `LICENSE` equal
those of the archive's files. This was checked on 2026-12-05. So the statement
the review found faithful is the statement Comparator compared.

**Standing.** Reported, not counted. This run is the registry's fact, not
acceptance evidence here: under `docs/verification.md` "Review and acceptance",
acceptance rests on this repository's own rebuild, Comparator check and kernel
replay of the same commit, which the
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt|replay receipt]]
records, and on the
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade|graded statement review]].

## Reported, not counted

The source's `formalization.yaml` at that commit records the authors' own
checks: a full build, the vendored library included, on Lean `v4.35.0`; an
axiom closure of `propext`, `Classical.choice` and `Quot.sound` for
`Erdos1132.nested_unbounded_excess` and `Erdos1132.nested_sharp_limsup`; and
Comparator's acceptance of the first against `Challenge.lean` in its paranoid
mode, with Lean's default and paranoid kernels, lean4lean, NanoDa, con-leche
and con-ron, on macOS without its bwrap sandbox. Its review status is
`self-assessed`. These are the authors' reports and are not acceptance
evidence here. The registry's own automated review of the entry, with outcome
`neutral`, is likewise the registry's fact.
