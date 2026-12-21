---
name: problems/factorials_binomials/E0398/claims/2026_12_16_tavolieri
title: "Tavolieri's separation theorem and the Brocard pairs"
desc: |
  Chris Tavolieri claims that $(4,5),(5,11),(7,71)$ are the only nonnegative
  solutions of $n!+1=m^2$.
authors:
- Chris Tavolieri
status: claimed
claim: proved
scope: full
published: 2026-12-16
submitted: 2026-12-16
links:
- url: https://github.com/CTTerrapin/factorial-separation/tree/6269aa133644e92ec1bb3859acfc8478b3d9b086
  kind: formalization
  date: 2026-12-16
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49876124696
  kind: record
  date: 2026-12-16
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000203&version=1
  kind: record
  date: 2026-12-19
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000203-v1.json
  kind: record
  date: 2026-12-19
created: 2026-12-20T03:10:41Z
updated: 2026-12-20T03:10:41Z
---

***

**Claim.** Tavolieri claims the complete list of Brocard pairs for
[[problems/factorials_binomials/E0398/_index|Problem 398]]. The Lean
statement allows zero for either variable and gives precisely
$(4,5),(5,11),(7,71)$ as solutions.

**Submission note.** Palomar registered `PALOMAR-2026-12-19-000203`,
version 1, on 19 December 2026. It identifies the submitter as a
maintainer and gives no account name. The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49876124696)
for submission `ne54qzonejo2` started on 16 December. The registry
gives this abstract.

> For all integers n ≥ 8 and m, k ≥ 2, the closed interval from n! − n to n! +
> n contains no perfect power m^k. This proves Krasniqi's conjectured
> inequality. The proof separates prime exponents into three ranges and
> combines a signed height estimate with finite certificates. It gives the
> complete list of nonnegative pairs satisfying n! + 1 = m² as (4, 5), (5,
> 11), and (7, 71).

**Covers.** The stronger separation statement excludes both signs of
every shift of size at most $n$ for $n\ge8$. Taking a square one above
$n!$ leaves only $0\le n\le7$ to check. The author credits Berish and
cites Hotta's paper for the same separation bound.

**Depends on.** The Lean results
[[../library/factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/brocard_pairs|brocard_pairs]]
and [[../library/factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/separation|separation]].

**Dating.** GitHub's [public events](https://api.github.com/repos/CTTerrapin/factorial-separation/events)
show the repository becoming public on 16 December 2026 at 18:17 UTC.
The [activity log](https://api.github.com/repos/CTTerrapin/factorial-separation/activity)
puts the registered commit on the main branch that minute. The entry
and its pinned source credit Chris Tavolieri. The reading copy uses
C. T. Terrapin.
The `submitted` date uses the start of the matching Palomar workflow as
an upper bound. The registry gives no separate submission timestamp.

**Standing.** Claimed. The author credits OpenAI Codex and makes no
priority claim. Palomar reports verification on 16 December. The
declarations were compared as text without replaying the proof.
