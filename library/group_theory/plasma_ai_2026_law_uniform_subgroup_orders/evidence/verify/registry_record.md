---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/registry_record
title: Palomar verification of the Problem 1163 targets
desc: |
  The Palomar registry's sandboxed build and Comparator check of the seven
  Problem 1163 targets at the pinned commit, accepted by the Lean and nanoda
  kernels with the three standard axioms permitted, and by con-ron; it and the
  authors' own Comparator runs are reported, not counted.
created: 2026-12-05T13:04:29Z
updated: 2026-12-05T13:04:29Z
---

***

## The registry run

**Subject.** The seven theorems of
[plasma-ai/erdos-1163](https://github.com/plasma-ai/erdos-1163) that its
`comparator.json` selects, `Erdos1163.uniform_subgroup_order`,
`Erdos1163.uniform_subgroup_prime_factors`,
`Erdos1163.uniform_subgroup_exponent_gaussian`,
`Erdos1163.uniform_subgroup_order_total_variation_model`,
`Erdos1163.distinct_order_count_lower`,
`Erdos1163.distinct_order_count_upper` and
`Erdos1163.distinct_order_count_upper_explicit`, against the statements in
`Challenge.lean`, with permitted axioms `propext`, `Quot.sound` and
`Classical.choice`, at commit `2ab8c143282e1bd8b0487968a7ecc90e951d66dd`.
That tree is the [held archive](../assets/erdos_1163_formalization.tar.gz).

**Record.** Palomar registry entry
[PALOMAR-2026-12-05-000046, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000046&version=1),
registered on 2026-12-05 at 11:00:51 UTC, and its verification run,
[PalomarRegistry/PalomarSubmission run 47505168213](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/47505168213),
which started on 2026-12-05 at 09:37:02 UTC and succeeded; its report records
the check at 10:29:18 UTC. Copies of the entry's [record](registry/entry.json)
and of the run's [mechanical report](registry/mechanical_report.json), both
read on 2026-12-05, are filed beside this page.

**What the run checked.** The registry's own workflow fetched the source at
that commit, and the dependencies at the revisions its `lake-manifest.json`
pins, with Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679`. It built
`Solution` and its imports, the vendored Problem 1162 modules among them, 5,358
build jobs, on `leanprover/lean4:v4.35.0` in a bubblewrap sandbox, and ran
Comparator against `Challenge.lean` with the theorems and axioms of the tree's
`comparator.json`. The report's Comparator log ends with the nanoda kernel and
then Lean's default kernel each accepting the solution, and "Your solution is
okay!"; its status is `pass`. The registry also ran the con-ron kernel, with a
30-minute budget; the report records that attempt as accepted and complete, in
con-ron's words "accepted 96889 declarations (--verified)". No kernel attempt
was declined. The report's lists of warnings and errors are empty; the end of
the build log that it keeps shows deprecation warnings in two of the vendored
Problem 1162 modules and no other warning. The registry's trust level for the
challenge is `high`: its only dependency is Mathlib, which the registry
allowlists, and it names no untrusted source. The run checked the module header
and 10,000-line limits on all 1,199 source files.

**Correspondence with the reviewed inputs.** The report's SHA-256 digests of
`Challenge.lean`, `Solution.lean` and `comparator.json`, and the entry's
digests of the first two, equal those of the retained
[`Challenge.lean`](../assets/statement_fidelity/Challenge.lean) and of the
files at those three paths in the held archive; this was checked on 2026-12-05.
The statement review read the tree at an earlier commit of the same repository,
`80c3d80830119affc30399d66dcc2e5b91eec7b9`. Compared path by path on
2026-12-05, that tree and the held one have the same 1,214 paths and differ only
in `README.md`, `blueprint/proof.md` and `formalization.yaml`: their 1,199 Lean
files and their `comparator.json` are identical. So the statements the review
found faithful are the statements Comparator compared.

**Standing.** Reported, not counted. This run is the registry's fact, not
acceptance evidence here: under `docs/verification.md` "Review and acceptance",
acceptance rests on this repository's own build, Comparator check and kernel
replay of the same commit, which the
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/replay_receipt|build and replay receipt]]
records, and on the
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade|graded statement review]].

## Reported, not counted

The source's `formalization.yaml` records the authors' own checks: a full build
of the development, the vendored library included, on Lean `v4.35.0` whose only
`sorry` warnings are the seven deliberate ones in `Challenge.lean`, an axiom
closure of `propext`, `Classical.choice` and `Quot.sound` for the seven
theorems, and Comparator's acceptance of all seven against `Challenge.lean` in
its paranoid mode, with Lean's default and paranoid kernels, lean4lean, NanoDa,
con-leche and con-ron, the declarations exported on macOS with its sandbox
disabled. It gives its review status as self-assessed, with no reviewers. These
are the authors' reports and are not acceptance evidence here. The registry's
own automated review of the entry, with outcome `neutral`, is likewise the
registry's fact.
