---
name: research/leads/congruent_triangle_counts
title: Counts of Congruent Dissections of a Triangle
desc: |
  Proof sketch for Problem 634. The cited classification reduces the
  question to the classical counts and thirteen rows with count form D t^2.
  Seven rows have a constructive tail for every tile; five have one only
  in recorded ranges, and the double-angle row has no known every-integer
  tail. Exact scale spectra remain unresolved.
  Boundary rigidity for small inflations survives the structural attack,
  but mixed seams and the missing extraction theorem leave the main gap.
problems:
- 634
research_state: blocked
review_status: unreviewed
created: 2026-10-22T19:30:00Z
updated: 2026-11-29T01:44:01Z
---

# Counts of Congruent Dissections of a Triangle

[[research/leads/_index|..]]

[[research/leads/congruent_triangle_counts/evidence/_index|evidence/]]: Checks of the row formulas and short Group-1 edge arithmetic, exact
verification of the 224-tile seam counterexample, and regeneration of
two reflected partial collars. Formula angles use numerical checks;
witness geometry and edge relations use exact rational arithmetic.

[[research/leads/congruent_triangle_counts/group1_small_scales|group1_small_scales]]: The attack on the small scales of the W and beta rows: the statement
to prove, the edge arithmetic of the tile, the one-side results it must
go beyond, computations on the first open instances, and a two-side
attempt at the scale f-1 with its post-mortem, including the scale-two
instances where a forced side word makes the search decisive.

[[research/leads/congruent_triangle_counts/inflation_boundary|inflation_boundary]]: Boundary rigidity of Group-1 inflations at integer scale k at most f:
pure a and b sides and single corner tiles. The boundary words below f,
the slot dichotomy, the strip induction and the containment kill are in
Bonfioli's companion paper. New here are the gamma-corner endpoint count
at k = f, the grid range k at most e, and reflected partial collars that
locate the gap to a structure theorem.

[[research/leads/congruent_triangle_counts/prime_case_reading|prime_case_reading]]: A proof reading of the 2026 prime-count chain: the scale-one beta and W
exclusions of Beeson and Roșu (version 2), checked step by step with no gap
found; the count forms that settle the other rows; the cited
classification inputs; and one harmless misattribution.

[[research/leads/congruent_triangle_counts/row_ledger|row_ledger]]: The thirteen rows of non-classical tilings, each with its target shape,
primitive tile parametrization, target sides at scale t, count form D t^2,
constructions and known small-scale exclusions, with the standing of each
source.

[[research/leads/congruent_triangle_counts/size_bound|size_bound]]: Bonfioli's conjectured size bound (a tiled target has a side at least c^2
long): its consequences row by row, the cases where it is proved, a
search for counterexamples among the small targets it forbids, why the
character identities of the current fall short of it, a false
strengthening, and the post-mortem of the attempt to prove it.

[[research/leads/congruent_triangle_counts/structural_postmortems|structural_postmortems]]: An exact 224-tile counterexample to forcing a pure b/c seam from a
beta-plus-three-gamma vertex, and the surviving boundary and grid
lemmas of the inflation route. The remaining global gaps and the
distinction between convex and arbitrary pure islands are explicit.

***

This lead's deductions that are not drawn from a cited source are Plasma
AI's, credited to Plasma AI. Nothing on this page is independently reviewed.
Most inputs are unrefereed 2026 manuscripts; each is cited with the standing
its source gives it.

## Target

[[problems/discrete_geometry/E0634/_index|Problem 634]] asks for the set

$$
\mathcal S=\{N\ge1:\ \text{some triangle is cut into }N\text{ congruent
triangles}\}.
$$

A tiling is a finite family of congruent closed triangles with disjoint
interiors whose union is the target; reflections and T-junctions are allowed.
A full solution is a set or criterion $C$ with proofs of both directions:
every $N\in C$ has a tiling, and for every $N\notin C$ every tile and every
target fail. The problem page records the status open, with eleven partial
claims. Its search scope ends in early October 2026; the literature read for
this lead goes further and is listed in
[the row ledger](row_ledger.md), section "Sources". No source read claims a
complete classification, and the erdosproblems.com page (read 2026-10-27)
still presents the full classification as open. The result of this lead
is partial; it supplies neither a complete proof nor a complete disproof.

The set $\mathcal S$ is closed under multiplication by squares: subdividing
each tile by the parallel grid turns an $N$-tiling into an $Nq^2$-tiling.

## Proof sketch

The route is the classification route used by every recent source: reduce
to finitely many target shapes per tile, write the count of each shape as
$D\,t^2$ with an integer scale $t$, and decide which scales occur. Its
links are the following.

**1. The classical counts.** The set
$C_0=\{r^2,\ r^2+s^2,\ 3r^2,\ 6r^2\}$ (with $2r^2=r^2+r^2$) is contained in
$\mathcal S$ by explicit tilings: grid subdivision, the altitude of a right
triangle with legs in ratio $r:s$ (Snover, Waiveris and Williams), the
three-tile cut of the $30$-$60$-$90$ triangle, and the six-tile cut of the
equilateral triangle. *Held* (classical constructions).

**2. Reduction to thirteen rows.** If a tiling of $T$ by a tile $R$ has a
count outside $C_0$, then $R$ has a primitive integer side triple and
$(T,R)$ lies in one of thirteen rows: five Group-1 shapes
($3\alpha+2\beta=\pi$), the double-angle isosceles shape ($\gamma=2\alpha$),
the equilateral targets of tiles with an angle $\pi/3$ and of tiles with an
angle $2\pi/3$ (two rows), and
five further targets of tiles with an angle $2\pi/3$. Reptilings,
commensurable angles and right-angled tiles give only counts in $C_0$. The
inputs are Laczkovich's classification (1995, Theorems 4.1, 5.1 and 5.3;
2012, Theorem 3.3), its isosceles specialization (Beeson, Tilings of an
isosceles triangle, Theorem 3.1), the right-tile count theorem of the same
paper, and the rationality theorem of Beeson and Zhang (arXiv:2604.01314,
Theorem 1.2). The list is assembled in Paliy's uniform-reduction note and
in the main paper of Bonfioli. *Provisional premise*: the inputs are
refereed (Laczkovich) or preprints (Beeson; Beeson and Zhang), and the
assembled list is unrefereed.

**3. Count forms.** In each row the target sides are $t$ times a fixed
integral triple, not necessarily primitive, and the count is $N=D\,t^2$
with $D$ an explicit polynomial in the tile parameters. The two
signed-direction characters supply the needed divisibility of the scale
in the theta, alpha,
double-angle, equilateral, F1 and I120 rows (Paliy; Bonfioli); primitivity
of the side triple supplies it in the others (Beeson and Roșu, Theorems 5
to 9 in the numbering of version 2). The
[row ledger](row_ledger.md) lists every row. *Held* at author-recorded
standing; the [evidence](evidence/main.py) checks every side triple and
count form exactly for a range of tiles.

**4. Large scales.** In seven rows, the five Group-1 rows and the two
equilateral rows, every primitive tile has a tiling at every sufficiently
large integer scale, with constructive thresholds. In the five further rows
of tiles with an angle $2\pi/3$ the [row ledger](row_ledger.md) records
less: for F1, counts for $a<b$ through the equilateral row with the same
coefficient, and nothing about F1 targets; for F2 and F3, every scale, or
every scale from $2$, only in stated ranges of $a/b$; for F4, every scale
for $a<b$ and partial constructions for $a>b$; for I120, constructions
with no stated scope. In the double-angle row only
Laczkovich's existence of one tiling (and its grid refinements) is known;
an every-integer tail is not established. Sources: Paliy's collar,
cap and seed constructions and his universal annulus theorem, formalized
for the W and beta rows by Bonfioli; Zhang's ideal trapezoids for the
equilateral row. *Held* at author-recorded standing in the seven rows and
in the recorded ranges of the others; no tail for every tile is known in
F1, I120, F2, F3, F4 or the double-angle row.

**5. Exact scale spectra (the hard link).** For every row and every
primitive tile, decide exactly which scales have a tiling. In the seven
rows with a tail for every tile only the scales below the constructive
threshold remain; in F1, I120, F2, F3 and F4 the scales outside the recorded
ranges are open as well, and the double-angle row lacks a tail theorem.
Then

$$
\mathcal S=C_0\ \cup\bigcup_{\text{rows }\rho}\ \bigcup_{\text{tiles }R}
\{D_\rho(R)\,t^2:\ t\in\Lambda_\rho(R)\},
$$

where $\Lambda_\rho(R)$ is the set of scales with a tiling, closed under
multiplication. *Gap.* It is open in every row except the Group-1 scalene
row QP, where every scale has a tiling, and it is settled for finitely
many tiles of the other rows; the
[row ledger](row_ledger.md) states what is known row by row.

The prime part of the question is settled by this route as far as the cited
inputs go: in every row other than beta and W the count form is composite,
and in those two rows a prime count forces scale one, where Beeson and Roșu
(version 2), Bonfioli (Lean) and Paliy (candidate) exclude a tiling. The
[prime-case reading](prime_case_reading.md) checks the first of these proofs
step by step and finds no gap.

The formula above leaves twelve general row spectra unresolved. Exact
spectra include every Group-1 row for the tile $(2,3,4)$, the W members
$(1,f)$ and $(f-1,f)$, the whole QP row and the full-scale sectors in F2,
F3 and F4 listed in the ledger, as well as individual tiles in other
rows. Separately, the counts $N\le200$ are classified by an exhaustive
search reported by Bonfioli's Lean development (state of 18 October
2026): $N\le200$ lies in
$\mathcal S$ exactly when $N$ is $k^2$, $3k^2$, $6k^2$, $k^2(a^2+b^2)$,
$7m^2$ or $11m^2$ with $m\ge2$, or $k^2s$ with
$s\in\{77,84,88,126,143,189\}$. Its exclusions are reported as kernel-checked
search certificates; they have not been rebuilt or independently audited
for this lead.

**Auxiliary result from the structure route.** For a Group-1 tile,
every tiled integer inflation with $1\le k\le f$ has single corner
tiles, pure $a$- and $b$-sides, and a $c$-side with counts
$(n_a,n_b,n_c)=(fq,0,k-eq)$, with $eq\le k-2$ if $k\ge2$.
Both short-side supporting rows are fixed. Every such tiling is the
ordinary grid when $k\le\max\{e,\lceil f/e\rceil\}$, in particular
for all $k\le f$ when $e=1$. For $k<f$ the pure sides, the junction
dichotomy, the strip induction and the containment kill for $Me<f$ are in
Bonfioli's companion paper; new here are the endpoint count at the
$\gamma$-corner for $k=f$ and the grid range $k\le e$. The full proof is on
[the inflation page](inflation_boundary.md), at author-recorded
standing. This does not decide a new nonclassical count: extracting the
required inflated region from a W or beta tiling is a separate open
step.

The [structural post-mortems](structural_postmortems.md) also retain an
exact positive witness against the proposed implication that a
$\beta+3\gamma$ vertex forces a pure $b/c$ seam. The $224$-tiling has
one such vertex and no such seam. The evidence verifies this entire
tiling and regenerates two nonstandard partial collars with unchanged
outer words; neither collar is asserted to extend to a full tiling.

## Why the hard link is hard

The difficulty is uniform in the tile. Each row has infinitely many
primitive tiles, and the least scale with a tiling grows with the tile. In
the W row it is conjectured to be exactly $f$ for the tile
$(ef,f^2-e^2,f^2)$, and the counts $Q\,t^2$ with $t<f$ are realized in no
other row for infinitely many tiles (Paliy's W-only family $14t^2$ shows
that the row cannot be discarded). So no finite list of exceptions can
replace a uniform theorem.

Three classes of method are known to fail below the threshold:

- *Additive and group-valued invariants.* For the W and beta rows, the
  target at every scale is a signed union of scaled tiles (Bonfioli's main
  paper, Proposition 7.4(a)), so every quantity additive over tiles, and every
  invariant valued in a group, takes the value of a tiled region at every
  scale; periodic and polynomial invariants cannot separate a scale below $f$
  from the scales above it (Bonfioli's main paper, Proposition 7.7). Paliy
  shows that
  the full directed-edge signature is met by a formal inventory for the F3
  candidate $4830$ (since tiled) and that, for every fixed degree, position
  moments are matched by overlapping placements.
- *One-side word arguments.* Bonfioli's runs-on-a-side theorem forces $f$
  consecutive equal tiles with their longest side on a side whose corners
  are $\beta,\beta$ or $\alpha+\beta,\beta$, and counting edges modulo $f$
  then excludes $W_M$ when $Me<f$ or $M(f-e)\le e$ and $T_M$ when $2Me<f$. A
  word count for $f\le40$ shows these are the limits of one-side arguments:
  beyond them every side admits a word with $f$ consecutive long edges.
- *Fixed macro partitions.* Paliy shows that each staircase or gamma
  remainder used in the F3 constructions fails to tile at every scale up to
  any bound for infinitely many tiles, while the full target tiles by
  another route; so necessity of a fixed partition is false.

An exclusion below the threshold therefore needs an argument that uses two
sides together or the interior of the target: a forced-patch or wall
theorem, or a normal form for tilings below the scale at which the tile's
edge relations can be exchanged.

## Remaining questions and tests

1. **The W row.** By Bonfioli's strip proposition, for each member
   $(e,f)$ with $2\le e\le f-2$ the whole threshold statement is equivalent
   to the single exclusion of $W_{f-1}(e,f)$. A uniform proof of that
   exclusion would settle the row exactly: $W$ contributes the counts
   $(2f^2-e^2)t^2$ with $t\ge f$. The first instances are $W_4(2,5)$ with
   $736$ tiles and $W_4(3,5)$ with $656$. The attack is recorded on
   [the Group-1 small-scale page](group1_small_scales.md), with the
   post-mortem of a two-side attempt: at $M=f-1$ no side word is forced
   (a census over $f\le40$ finds every side admitting at least $f$ edges $c$
   in every instance at that scale), and the lattice patches forced above
   runs are small and unpinned. Where the word on $AQ$ is forced, which
   happens in 205 instances with $f\le40$, all below $f-1$, the search refuted
   the instances tried, $W_2(4,7)$ and $W_2(5,8)$ (exploratory floating-point
   verdicts, conditional on Bonfioli's corner-run proposition).
2. **The beta row for $e=1$.** By Bonfioli's layer proposition, the
   threshold statement for the member $(1,f)$ is equivalent to the exclusion
   of $T_{f-1}(1,f)$; the first instance is $T_3(1,4)$, with $423$ tiles of
   $(4,15,16)$.
3. **A uniform lower bound.** Bonfioli's size conjecture states that if a
   tile with coprime integer sides $(a,b,c)$, $c$ the longest, an angle that
   is an irrational multiple of $\pi$ and no right angle tiles a triangle not
   similar to it, then the longest side of the triangle is at least $c^2$.
   It holds in every known tiling, with equality in the threshold tilings
   with $28$, $234$ and $752$ tiles, and it would give the lower half of the
   W and thin beta thresholds at once (see
   [the Group-1 page](group1_small_scales.md)), the bound $t\ge4$ for the
   equilateral target of $(3,5,7)$, which is exact, and lower bounds in
   every other row. It is the most promising uniform statement for the
   exclusion half of link 5; it is not sufficient alone, since it is not
   sharp in every row (it allows the theta target of $(2,3,4)$ at $t=3$,
   which has no tiling). [The size-bound page](size_bound.md) tabulates its
   consequences, records a search for counterexamples among the targets it
   forbids (none found), shows that the character identities of the current
   give only $L\ge c+|a-b|$ on equilateral targets, refutes a count
   strengthening, and ends with the post-mortem of an attempt to prove it.
4. **A counterexample search.** A tiling of any of these instances would
   refute the conjectured thresholds and change the shape of the answer.
   No exploratory search run for this lead found one; at the sizes of the
   open instances these searches are too weak for a failure to find a
   tiling to carry information, except where a rigid side word reduces the
   search.
5. **A structure theorem.** The constructions of the Group-1 tilings at
   the scales $M\ge f$ (Beeson's seed, Paliy's collars and seeds,
   Bonfioli's strips and layers) assemble lattice pieces along long walls.
   A theorem describing every tiling of $W_M$ or $T_M$ as such an assembly
   would make the threshold a question about assemblies. It must allow more
   than the known constructions: the tiling of $W_4(2,3)$ with $224$ tiles
   found by Bonfioli's search has no straight wall across the target other
   than those cutting off a corner tile or a corner copy of the tile at
   scale $2$, and its run of tiles laying $c$ at the corner $A$ has length
   $3$, less than the $b=5$ of the seed's configuration there; the tilings
   with $143$ and $240$ tiles of $(3,5,7)$ have no straight wall across the
   target at all (an author check of the sources' exact data, not retained).

A positive outcome of the first attack would complete one of the twelve
open rows; it would not by itself classify $\mathcal S$, since the
equilateral, F1, isosceles, F2, F3, F4, theta, alpha and double-angle rows
keep their own small-scale questions.

The structural continuation is blocked at two specified prerequisites:
controlling a reflected row gap beyond the proved grid range, and
extracting the needed inflated triangular region from an arbitrary W or
beta tiling. A protected $a$-mismatch path from the first reflected gap
is a concrete next object to study, but its turns are not controlled by
the current argument. The initial short seam cannot close; that does
not prevent the path from turning and reaching a longer mixed seam.
No uniform repair is supplied here. The post-mortems distinguish this
gap from the false pure-$b/c$ strengthening and from the independent
open questions in the other rows. In particular, the F3 cone extends to
$2725/1139$, as the ledger records, but the F3-only count $14430$
remains undecided.
