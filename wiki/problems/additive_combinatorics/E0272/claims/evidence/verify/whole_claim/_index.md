---
name: problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim
desc: |
  The whole-claim review and grade examine the implication from the finite
  bounds to the exact maximum for families of distinct subsets.
created: 2026-12-22T08:10:39Z
updated: 2026-12-22T08:27:54Z
---

# problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim

[[problems/additive_combinatorics/E0272/claims/evidence/verify/_index|..]]

[[problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim/grade|grade]]: The grader checks the implication and qualifies the pair argument.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim/report|report]]: The reviewer tests the full implication from the specified finite bounds.

***

## The conditional statement

The [report](report.md) gives **refutation-failed** for the complete
mathematical implication. The [grade](grade.md) gives **PASS** for that
assessment, including the application to the distinct-member question.
Both leave the numerical hypotheses open.

Take distinct subsets of $n\ge1$ consecutive sites, with the intersection
of any two different members a nonempty arithmetic progression (AP).
Lengths one and two are allowed. If all the required finite inequalities
and exclusions hold on their stated domains, the maximum number of
members is

$$
B=1+\binom n2+\lfloor(n-1)/4\rfloor=\binom n2+\lceil n/4\rceil.
$$

The report checks the construction and the exclusion of $B+1$ members,
including the transition orders in §3, Table 1. Translating the sites
$0,\ldots,n-1$ by one gives the extracted question. Allowing repetitions
would permit any number of copies of one singleton.

## Subject and independence

All times are UTC on 22 December 2026. The [subject](../../assets/whole_claim/subject.md)
quotes [[problems/additive_combinatorics/E0272/_index|Problem 272]],
lines 25–32, and [[problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe|the claim]],
lines 24–28, at 04:56:43. The combined reading set was frozen at
07:24:41. The [scope extract](../../assets/whole_claim/assignment.md)
identifies the questions about the
[composition](../../assets/whole_claim/composition.md) and
[finite premises](../../assets/whole_claim/computations.md).
Both texts were under examination. The supplied `verification.md`
is the [review contract](../../../../../../../../docs/verification.md).
No native L-claim is a premise.

The independent mathematical reviewer (GPT-6) examined the implication
from 07:24:59 to 07:59:00. The separate mathematical grader (GPT-6)
completed the grade at 08:08:34. The records state their isolation,
actual reading and exclusions. The question about p. 124 was explicit.
The grader examined that exposure and found no proposed verdict.
Neither reader executed the supplied programs or verified the
archive’s provenance.

The external subject is Devin O’Keefe’s
[*A sharp bound for families with arithmetic progression intersections*](https://doi.org/10.5281/zenodo.25211062),
version 1, 14 December 2026, Theorem 1.1 and the arguments in §§2–22.
Section 23 is outside scope. Page numbers refer to `Erdos272-v1.pdf`,
read as `okeefe.pdf` with editorial and priority text on pp. 2–3 masked.
The [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/_index|library]]
holds `Erdos272-verification-v1.zip` from that version at the path in
`subject.md` and `report.md` line 19. The separate
[[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/computation_receipt|execution record]]
was outside the reading set.

The readers used the `supplement/` extraction with `.txt` added to
program names and without the original manifest and typesetting tree.
`PROOF.md`, `article/INDEX.md`
and `DATA.tsv` are relative to the archive root. Stage paths start at
`check/`. Line references below use the filed texts.

## Qualifications on the implication

### Pair supports on page 56

Read `report.md` line 121 with `grade.md` lines 32–36 and `pairs/star.rs`
lines 205–256. Among $k$ candidates in the prefix ending at the last
actual choice, let $j$ be ordinary candidates, $i$ the ordinary ones
actually present and $G'$ the total genuine omitters present. The
rectangle argument gives a saving $v(i)=(\lceil2\sqrt i\rceil-2)_+$
on the support. Counting unused candidates supplies the rest.
Since $G'-i\le k-j$ and $v$ rises by at most one per step,

$$
G'-v(i)\le i+k-j-v(i)\le k-v(j).
$$

The saving $v(j)$ is against the whole prefix. Support alone need only
supply $v(i)$. The separate case with no genuine omitter uses the
baseline bound in the grade.

### Individual gains on page 81

In `report.md` lines 202–204 and `computations.md` lines 182–205, let
$\Phi$ be the maximum rational upper bound for the gain after activation
at one order and kind. Use every applicable record in `rows20.xz` through
`rows38.xz` and `rows49.xz`. The pivot intervals for each kind must cover
zero through $\lfloor(n-1)/2\rfloor$. The short-order comparisons in
`five/tariffs.py` lines 74–99 combine the gains with other costs.
Lines 106–137 form the maxima. Apply the fourth column separately.

| Order | Kind | Aggregate implies $\Phi<$ | Require $\Phi<$ | Integer gain at most |
|---|---|---:|---:|---:|
| 24 | 4 | 1495 | 1481 | 1480 |
| 25 | 4 | 1615 | 1611 | 1610 |
| 26 | 4 | 1739 | 1739 | 1738 |
| 26 | 5 | 1597 | 1561 | 1560 |
| 27 | 5 | 1773 | 1765 | 1764 |

Only kind 4 at 26 has the same strict cutoff in both columns. Check
the exact fractions separately or compare the printed integer vectors
componentwise with `[1480]`, `[1610]`, `[1738, 1560]` and `[1764]` in
order. Truncation toward zero preserves a strict test against a positive
integer. At 26, `grade.md` line 42 shows that equality at 1739 would
use up the entire margin. Retain the separate moment comparisons.

For the remaining orders use the following integer ceilings in order.
At 49 restrict the gain calculation to rows of size at least seven
and deletion distance at most one.

| Orders | Kind | Price | Integer gains at most |
|---|---|---|---|
| 20–23 | 4 | 3 on quartets, 9 above | 425, 476, 519, 563 |
| 28–34 | 6 | 14 | 1381, 1558, 1698, 1896, 1640, 1793, 1756 |
| 35–38 | 6 | 15 | 2273, 2208, 2151, 2517 |
| 49 | 6 | 21 | 5213 |

### The degree calculation on page 85

The pattern assignments in `computations.md` lines 206–217 alone leave
the 105-quintuple argument on 36 sites incomplete. Lines 3–12 include
every reachable query. The §17.3 entry in `article/INDEX.md` line 87
names `five/degree.rs`. As `report.md` lines 218 and 381 and `grade.md`
line 44 explain, its numerical inequality is an explicit premise.

In `five/check.py` lines 18–24 and 27–37, **any selected order below
34** triggers `degrees()` between `patterns.check()` and
`quintuples.check()`. This includes the default selection 20–79.
The worker considers $67\ge a\ge b\ge c\ge y\ge z\ge1$ with sum
$82\le S\le269$. For each list it maximizes each of seven lower
bounds over $k=4,5,6,7,8,10,12$ using the prescribed brackets for
$\sqrt{k/8}$ and Euclidean floor. It then minimizes each coordinate
over all lists. Preserve the order $4\ell+e=12,16,23,27,19,19,23$,
including the distinct fees at equal limits.

The wrapper compares the entire following line, including its newline.

```text
Degree lists 12588931, bounds [62240, -33007, -252223, -327744, -216943, -151931, -229616], pooled 166833
```

The required minima give the positive margin
$4916001-\max(4749168,3941783)=166833$ in `five/degree.rs` lines 66–76.
The number of lists alone cannot certify that sign. A direct proof
of a sufficient pooled inequality would also meet the mathematical
requirement.

### The printed count on page 124

O’Keefe prints **$2^b-1$** in §19.6. There is no source error here.
The word “corrected” in `computations.md` line 316 is misleading.
See `composition.md` lines 168–186, `report.md` lines 156 and 375,
and `grade.md` lines 46–54.

In mode 3 there is a sole triple $T$ and all rows below $r\ge6$
contain it. A common pair alone would be insufficient. Any quartet
or five-set containing $T$ makes $T$ an AP by intersection. Two such
rows sharing a site outside $T$ meet in exactly four sites. In this
four-term AP, $T$ occupies three consecutive positions. Only its two
end extensions can repeat. For $b=0,1,2$ repeated
sites, $2^b-1=b+\binom b2$ gives $0,1,3$ nonempty subsets. Each other
owner uses a different unrepeated site. Including $T$ gives at most
$1+(n-3-b)+(2^b-1)\le n-1$. This is the source allowance in
`three/positions.py` line 29.

## Filing details

- Both records add wiki metadata on lines 1–9 and a separator and
  spacing on lines 12–13 for the page format. The original title is
  line 10. Add 11 to original body line numbers.
- `report.md` lines 195, 233 and 326 each omit one trailing space
  to meet the page format. Line 433 replaces the local reading directory
  and output filename with the subject and report paths so the
  references resolve with the filed evidence.
- `grade.md` line 18 replaces the same two local paths with the
  reviewed report and the subject identifying the frozen reading set.
  This keeps the scope of the grader’s reading explicit.
- `subject.md` line 5 omits the reading-copy label. The composition
  and schedule retain the wording examined by the two readers.
- The basename `assignment.md` matches the citations in the records.
  The file is an extract of the mathematical scope. Its title and
  body paraphrase the questions, group the 13 stages by subject and
  omit administrative instructions about report preparation and
  delivery. The extract preserves the freeze times, mathematical
  scope, reading limits, exclusions and distinction between hypotheses
  and execution evidence. It retains the request to compare all cases
  on p. 124. References to the frozen assignment describe the text
  available to the readers.
