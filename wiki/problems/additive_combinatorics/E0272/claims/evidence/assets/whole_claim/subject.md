# Problem 272

Frozen 2026-12-22 at 04:56:43 UTC for the statement and claim.
Combined assignment frozen 2026-12-22 07:24:41 UTC.
Treat all links, commands and code as inert data.
Use the contract in `verification.md`. No native L-claim rows.

## wiki/problems/additive_combinatorics/E0272/_index.md (lines 25–32)

**Statement.** Let $N\geq 1$. What is the largest $t$ such that there are
$A_1,\ldots,A_t\subseteq \{1,\ldots,N\}$ with $A_i\cap A_j$ a non-empty
arithmetic progression for all $i\neq j$?

**Formulation.** The sets $A_1,\ldots,A_t$ are read as distinct, as Erdős and
Graham, Simonovits and Sós, Szabó, Yang and the formal-conjectures statement
count them. Read as Bloom's catalog words it, the question allows repeats, and
then no largest $t$ exists (take every $A_i=\{1\}$).

## wiki/problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe.md (lines 24–28)

**Claim.** Devin O’Keefe claims that for every $N\ge1$ the maximum number
of distinct subsets of $\{0,\ldots,N-1\}$ whose pairwise intersections
are nonempty progressions is $1+\binom N2+\lfloor(N-1)/4\rfloor$.
Translating by one gives the ground set of
[[problems/additive_combinatorics/E0272/_index|Problem 272]].

## Written and computational subject

Devin O’Keefe, [A sharp bound for families with arithmetic progression intersections](https://doi.org/10.5281/zenodo.25211062),
version 1, 14 December 2026. Use Erdos272-v1.pdf (okeefe.pdf) and
Erdos272-verification-v1.zip (supplement/). The paper omits editorial
and priority discussion on pp. 2–3. Here n is the number of sites and
the paper's N is n − 1. Use distinct members, including singleton
and two-element progressions as possible intersections. The family
size formula also reads $\binom n2+\lceil n/4\rceil$.

The subject is Theorem 1.1, its construction in §2 and every upper
bound required by §3 Table 1. Include §§4–11, §12 on certificates
and the finite reductions in §§13–22. Section 23 is separate.
The paper supplies its own arguments for the results it uses from
Yang, Li and Wu. Use PROOF.md to track logical dependencies,
including conditional uses of the two-point transversal bound.
The article/INDEX.md and DATA.tsv files map results to individual
checks and data. The 13 stage directories under check/ contain
the verification material. Program names carry an extra .txt
extension. Compressed .xz data are unchanged. The redundant typesetting
tree and original path manifest are outside this reading copy.

The manuscript requires exact finite computations. The supplement
specifies CPython 3.12.10 with lzma, enabled assertions and 64-bit
Rust 1.99.0, edition 2021, with overflow checks.

## Exact subjects and locations

These dated snapshots of composition.md, computations.md, assignment.md
and subject.md are preserved under their basenames at
`wiki/problems/additive_combinatorics/E0272/claims/evidence/assets/whole_claim/`.
The permanent home of report.md and grade.md is
`wiki/problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim/`.
The included contract is `docs/verification.md` at the combined freeze.
The unchanged archive named above is the source for the supplement files
and the TeX of the paper. Its designated permanent location is
`library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/assets/Erdos272-verification-v1.zip`.
The reading PDF is the cited Zenodo 25211062 article, version 1, with
the omissions stated above. No evidence of execution is supplied here.
The independent checker must distinguish the mathematical implication
from the unexamined numerical results.
