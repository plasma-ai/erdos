---
name: problems/additive_combinatorics/E0272/claims/evidence
desc: |
  Reviews of the exact maximum in Problem 272, the reductions in
  O’Keefe’s proof and the finite checks they require.
created: 2026-12-22T08:27:54Z
updated: 2026-12-22T15:17:39Z
---

# problems/additive_combinatorics/E0272/claims/evidence

[[problems/additive_combinatorics/E0272/claims/_index|..]]

[[problems/additive_combinatorics/E0272/claims/evidence/verify/_index|verify/]]: Reviews of O’Keefe’s proof for Problem 272 cover the mathematical
implication, the individual reductions and the finite comparisons.

***

## From the finite checks to Problem 272

The [[problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe|pending claim]]
is O’Keefe’s Theorem 1.1 for distinct subsets, translated by one.
With $n$ sites, Szabó’s family attains $B=\binom n2+\lceil n/4\rceil$.
To prove optimality one must exclude a subfamily of $B+1$ members.
The three records below support this exclusion subject to one check.
The transcript does not establish that the driver received every
worker result needed for the finite bounds.

1. The [[problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim/_index|whole proof review]]
   checks the [deduction](assets/whole_claim/composition.md) for all $n$,
   conditional on the [finite bounds](assets/whole_claim/computations.md).
   It includes the reductions to the tested domains, all transition
   orders and the analytic estimates beyond them.
   [[problems/additive_combinatorics/E0272/claims/evidence/verify/_index|Eleven focused reviews]]
   test individual arguments and the correspondence with the code.
2. The [[problems/additive_combinatorics/E0272/claims/evidence/verify/execution/_index|execution review]]
   takes those reductions as premises. It checks that the observed
   comparisons supply the required bounds, including the calls reached
   within each stage. The reader and grader examined the programs
   and the three complete output streams. The
   [tables](assets/execution/finite_observations.json) retain selected
   observations with line numbers. The two reviews address the same
   schedules, frozen at 07:24:41 UTC on 22 December 2026. Each has
   a separate passing grade.
3. The [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/computation_receipt|operator’s record]]
   confirms execution on the unchanged
   [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/_index|version 1 supplement]].
   All 246 files in the reading copy matched their archive members.
   The clean, read-only extraction contained all 303 files, including
   the inventory. The driver checked all 302 entries before and after
   the run. The probe, driver and transcript check exited zero, with
   matching streamed and saved copies. All 13 stages passed. The 93
   receipts cover 92 distinct compressed files because `L13.xz` occurs
   twice. The controller and launcher, including the outside audit,
   exited zero. A later poll returned 137 for the disposable machine
   after explicit termination, once the checks had finished.

## Qualifications needed in the deduction

- **Page 56.** In the pair argument, take the prefix of length $k$
  ending at the last actual choice. Let $i$ of its $j$ ordinary
  candidates occur among the $G'$ genuine omitters. The support
  saving is $v(i)=(\lceil2\sqrt i\rceil-2)_+$.
  Since $G'-i\le k-j$ and $v$ increases by at most one per step,
  $G'-v(i)\le k-v(j)$. Unused candidates account for the difference.
- **Page 81.** Driver lines 32, 34, 36 and 38 give truncated gains
  `[1480]`, `[1610]`, `[1738, 1560]` and `[1764]` at orders 24–27.
  Thus the rational maxima are strictly below $1481,1611,1739$
  for kind 4 at 24–26 and $1561,1765$ for kind 5 at 26–27. The
  aggregate test alone implies only the kind-4 cutoff at 26.
  The execution grade checks the separate moment caps $579,604,578,841$.
- **Page 85.** The 105 quintuples at order 36 require the degree
  calculation as well as the patterns. Any selected order below 34
  triggers `degrees()` in `five/check.py`, including in the full run.
  For 12,588,931 lists, driver line 73 gives all seven minima from
  `five/degree.rs` in order,
  `[62240, -33007, -252223, -327744, -216943, -151931, -229616]`.
  They give $4916001-\max(4749168,3941783)=166833>0$.
- **Page 124.** O’Keefe correctly prints $2^b-1$. Contrary to the
  suggestion in the schedules and some focused records, no source
  correction is needed. In mode 3 the sole triple belongs to every
  quartet and five-set. Only its two end extensions can recur, so
  $b=0,1,2$ give $0,1,3$ nonempty subsets of the repeated sites.
  The count is $1+(n-3-b)+(2^b-1)\le n-1$.

The [[problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim/_index|proof review notes]]
give the detailed comparisons. The focused grades also qualify the
use of shared routines. In particular, all 234 `coverage.short` cases
at 50–79 in `six/check.py` must close without the area refinement.

## Limits

The reproduction used the author’s checker on isolated 64-bit Linux,
with Python assertions and Rust overflow checks enabled. The two copies
of each stream share an observer. Stage text merges output and errors
and does not expose every worker exchange. The transcript check alone
can miss required comparisons. The review relies on faithful execution,
the archive, platform, interpreter, compiler, libraries and worker
communication. Independent hand arguments, code review and comparisons
supplement the run. There was no second implementation. The conclusion
covers one outside theorem and its application. It leaves §23,
priority and Jain’s separate proof outside scope.
