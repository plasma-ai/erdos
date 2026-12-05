---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/registry_record
title: Palomar verification of the Problem 1162 targets
desc: |
  The Palomar registry's sandboxed build and Comparator check of the seven
  Problem 1162 targets at the pinned commit, accepted by the Lean and nanoda
  kernels with the three standard axioms permitted, and by con-ron; it and the
  authors' own Comparator runs are reported, not counted.
created: 2026-12-05T10:40:20Z
updated: 2026-12-05T10:40:20Z
---

***

## The registry run

**Subject.** The seven theorems of
[plasma-ai/erdos-1162](https://github.com/plasma-ai/erdos-1162) that its
`comparator.json` selects, `Erdos1162.subgroup_count_asymptotic`,
`Erdos1162.subgroup_order_gaussian`,
`Erdos1162.subgroup_count_benchmark_lower`,
`Erdos1162.subgroup_order_count_lower`,
`Erdos1162.subgroup_order_gaussian_of_counting_asymptotic`,
`Erdos1162.subgroup_order_concentration_count_lower` and
`Erdos1162.subgroup_order_concentration_of_counting_asymptotic`, against the
statements in `Challenge.lean`, with permitted axioms `propext`, `Quot.sound`
and `Classical.choice`, at commit `06da04c85f98077d6ae3e5393f5b7a9915169efa`.
That tree is the [held archive](../assets/erdos_1162_formalization.tar.gz).

**Record.** Palomar registry entry
[PALOMAR-2026-12-05-000037, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000037&version=1),
registered on 2026-12-05 at 09:11:44 UTC, and its verification run,
[PalomarRegistry/PalomarSubmission run 47489068237](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/47489068237),
which started on 2026-12-05 at 06:28:03 UTC and succeeded; its report records
the check at 07:14:53 UTC. Copies of the entry's [record](registry/entry.json)
and of the run's [mechanical report](registry/mechanical_report.json), both
read on 2026-12-05, are filed beside this page.

**What the run checked.** The registry's own workflow fetched the source at
that commit, and the dependencies at the revisions its `lake-manifest.json`
pins, with Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679`. It built
`Solution` and its imports, 5,270 build jobs, on `leanprover/lean4:v4.35.0` in
a bubblewrap sandbox, and ran Comparator against `Challenge.lean` with the
theorems and axioms of the tree's `comparator.json`. The report's Comparator
log ends with the nanoda kernel and then Lean's default kernel each accepting
the solution, and "Your solution is okay!"; its status is `pass`. The registry
also ran the con-ron kernel, with a 30-minute budget; the report records that
attempt as accepted and complete, in con-ron's words "accepted 95262
declarations (--verified)". No kernel attempt was declined, and the report
lists no warnings and no errors. The registry's trust level for the challenge
is `high`: its only dependency is Mathlib, which the registry allowlists, and
it names no untrusted source. The run checked the module header and
10,000-line limits on all 1,140 source files.

**Correspondence with the reviewed inputs.** The report's SHA-256 digests of
`Challenge.lean`, `Solution.lean` and `comparator.json`, and the entry's
digests of the first two, equal those of the retained
[`Challenge.lean`](../assets/statement_fidelity/Challenge.lean) and of the
files at those three paths in the held archive, which the statement review
read; this was checked on 2026-12-05. So the statements the review found
faithful are the statements Comparator compared.

**Standing.** Reported, not counted. This run is the registry's fact, not
acceptance evidence here: under `docs/verification.md` "Review and acceptance",
acceptance rests on this repository's own build, Comparator check and kernel
replay of the same commit, which the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt|build and replay receipt]]
records, and on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade|graded statement review]].

## Reported, not counted

The source's `formalization.yaml` records the authors' own checks: a full build
on Lean `v4.35.0` whose only `sorry` warnings are the seven deliberate ones in
`Challenge.lean`, an axiom closure of `propext`, `Classical.choice` and
`Quot.sound` for the seven theorems, and Comparator's acceptance of all seven
against `Challenge.lean` in its paranoid mode, with Lean's default and paranoid
kernels, lean4lean, NanoDa, con-leche and con-ron, the declarations exported on
macOS with its sandbox disabled. It gives its review status as self-assessed,
with no reviewers. These are the authors' reports and are not acceptance
evidence here. The registry's own automated review of the entry, with outcome
`neutral`, is likewise the registry's fact.
