---
name: polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/verify/statement_fidelity/grade
title: "Problem 509 · Grade of the disk-cover statement review"
desc: |
  Grade for Problem 509. The targets cover closed disks. The report separates
  the literal reading with circumferences.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 509 · Grade of the disk-cover statement review

***

**PASS** for the [statement-fidelity report](report.md). Its
**refutation-failed** verdict covers all three targets under the Claim's
closed-disk convention. The targets fully cover that Claim and the
question read in that sense. The report correctly limits its
**refuted-as-stated** verdict to the proposed identification with a
cover by positive-radius circumferences.

## Subject and independence

I graded the report on 2026-12-22 at 02:30 UTC as an independent
mathematical grader (GPT-6), distinct from the author and the independent
reviewer (GPT-6). I had a fresh, isolated context and no role in making
the subject or the report. The reviewer describes a separate fresh
context and unchanged extracts. I find no indication of excluded input
or a conflict of roles.

The allowed and actual reading was the supplied `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 132,
509 and 510. The subject here is the Problem 509 report and the
2026-12-22 02:23 UTC freeze, registry PALOMAR-2026-12-19-000181-v1,
archive member `Challenge.lean` lines 27–63, Statement, Claim,
`erdos_509_finite` and `erdos_509_sharp`. No other problem, prior ruling,
proof, build or outside source supplies a premise.

## Checks on the report

- **Domain and cover.** A monic polynomial of nonzero natural degree is
  exactly a nonconstant monic polynomial here. The complex norm gives
  modulus. The sublevel condition and each ball use weak inequalities,
  so boundary points count on both sides. In `BoundedDiscCover` one
  family is fixed before testing points. Its fields impose coverage,
  summability, the budget and strict positivity simultaneously.
- **`Erdos509.erdos_509`.** Existence of an inhabitant of the structure
  supplies all these data at budget two. This answers the closed-disk
  question. The principal target alone supplies neither the degree bound
  nor sharpness. The report correctly distinguishes this target from the
  two named results.
- **`Erdos509.erdos_509_finite`.** The finite index type can be
  enumerated and any list of $k$ disks can be indexed by its $k$ slots.
  The cardinality bound is $k\le\deg f$. Every slot contributes its
  radius once, and the covering index can vary with the point.
  The result matches the finite claim and implies the principal target
  since a finite sum agrees with the summable family total. An empty
  family cannot give a spurious cover. The report's minimum argument
  works because growth at infinity gives a global minimum of the modulus,
  and the first nonconstant Taylor term can strictly decrease any
  positive minimum in a suitable direction.
- **`Erdos509.erdos_509_sharp`.** For each real $b<2$ the polynomial
  is chosen before the excluded family. The explicit summability field
  prevents a divergent family from meeting the budget by a default sum.
  For $b\ge0$ and any positive integer $m$, at most $\lfloor mb\rfloor$
  indices can have radius at least $1/m$, since each finite subsum is
  bounded by the total. Positivity exhausts the indices by these finite
  sets. Reindexing by a subset of the naturals preserves the union and
  all finite subsums, hence the total. The index universe thus loses no
  arbitrary family. For $b\le0$ even the unit disk cannot be covered.
  The two quantitative targets establish that two is the least universal
  budget. They require no single extremal polynomial.
- **Meaning of “circles”.** For $f(z)=z$ the required set contains
  $[-1,1]$. The same countability argument applies at budget two.
  Each circumference meets the real line at most twice. Their union
  misses points of the interval, whereas one filled unit disk suffices.
  This checks the report's distinction independently. Permitting
  arbitrary zero-radius singletons would remove the countability
  argument and is outside the Claim.

The report gives a substantive test of the wording and justifies the
finite and arbitrary-index transfers. The supplied Statement alone does
not establish historical intent. The grade covers statement fidelity
only and makes no finding on proof correctness, replay or tier.
