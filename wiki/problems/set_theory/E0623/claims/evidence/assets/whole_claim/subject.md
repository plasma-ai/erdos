# Mathematical subject for Problem 623

Frozen 2026-12-22T02:32:00Z.

## wiki/problems/set_theory/E0623/_index.md lines 25–28

**Statement.** Let $X$ be a set of cardinality $\aleph_\omega$ and $f$ be a
function from the finite subsets of $X$ to $X$ such that $f(A)\not\in A$ for all
$A$. Must there exist an infinite $Y\subseteq X$ that is independent - that is,
for all finite $B\subset Y$ we have $f(B)\not\in Y$?

## wiki/problems/set_theory/E0623/claims/2026_06_04_lee.md lines 49–62

**Claim.** Write $\mathrm{E623}$ for the positive answer to
[[problems/set_theory/E0623/_index|Problem 623]]: every $f$ from the finite
subsets of a set $X$ of size $\aleph_\omega$ to $X$ with $f(A)\notin A$ has an
infinite independent set. The claim is that $\mathrm{E623}$ is independent of
ZFC, with the two sides of different strength: ZFC $+\,\mathrm{E623}$ is
consistent if and only if ZFC plus a measurable cardinal is consistent, and
ZFC $+\,\neg\mathrm{E623}$ is consistent if and only if ZFC is. The route is
a chain of equivalences proved in ZFC,
$\mathrm{E623}\Leftrightarrow\mathrm{FS}_1(\aleph_\omega,\omega)
\Leftrightarrow\mathrm{FS}_\omega(\aleph_\omega,\omega)
\Leftrightarrow\mathrm{Fr}_\omega(\aleph_\omega,\omega)$, from the problem
through free-set properties for maps with singleton and then countable
forbidden sets to Koepke's free-subset property for structures with countably
many symbols.

Sungchul Lee, 4 June 2026. https://github.com/lsngchl/Erdos623/blob/fabea68c8296ce1f538e88bf5c8d4a302dc39c32/main.pdf

## Proof read

The proof is [Lee's manuscript](https://github.com/lsngchl/Erdos623/blob/fabea68c8296ce1f538e88bf5c8d4a302dc39c32/main.pdf),
Theorem 1.1, Sections 2–5 and references 4 and 5. The comparison uses
[Koepke's paper](https://doi.org/10.2307/2274272), the definitions on
page 1198 and Theorems 2.2 and 4.4 on pages 1201 and 1204.

- `library/set_theory/lee_2026_erdos_problem_623_free_subset_property/lee_2026_erdos_problem_623_free_subset_property.md`, lines 13–15
- `library/set_theory/lee_2026_erdos_problem_623_free_subset_property/lee_2026_erdos_problem_623_free_subset_property.md`, lines 29–300
- `library/set_theory/lee_2026_erdos_problem_623_free_subset_property/lee_2026_erdos_problem_623_free_subset_property.md`, lines 314–316
- `library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_2_2.md`, lines 15–26
- `library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_4_4.md`, lines 15–25

Standard inputs include Scott [5] (a measurable cardinal implies $V\ne L$) and Gödel’s constructibility theorem ($L$ is an inner model of ZFC satisfying $V=L$, contained in every inner model with all ordinals). In particular $\mathrm{Con}(\mathrm{ZFC})$ implies $\mathrm{Con}(\mathrm{ZFC}+V=L)$. The independence assertion assumes consistency of ZFC with a measurable cardinal.
