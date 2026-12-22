---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/review
title: "Independent review of the written characterization for Problem 335"
desc: |
  The independent written review of the full characterization,
  both exact tests and the application to Problem 335.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Independent review of the written characterization for Problem 335

***

## Subject

I am an independent mathematical reviewer (GPT-6) charged to refute the entire
written proof and its application. I had a fresh context, no part in the
construction and no prior work based on this argument. This examination on
2026-12-22 04:54 UTC concerns the extraction frozen 2026-12-22 04:37:38 UTC.

- The exact targets are the Statement in
  `wiki/problems/additive_combinatorics/E0335/_index.md`
  and Claim in `wiki/problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md`
  as reproduced in `../../assets/whole_claim/subject.md`. I use the theorem of
  `notes/FULL_CANDIDATE_PERIODIC_FORM_20261111T0010Z.md`, including both
  directions and both literal tests, with positive integers and ordinary
  prefix densities. The earlier theorem has different alternatives.
- The external written source is the
  [dated paper packet](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper)
  identified in the extraction. The filenames below identify the mathematical
  copies actually examined. My independent deductions and witnesses are in
  this report. The proof and review are noncomputational. There are no
  programs, numerical certificates or rerun steps.

## Independence and read set

I read only the permitted frozen materials for this review, without editing
them. I used `../../assets/whole_claim/subject.md` and `docs/verification.md`,
the entire target above,
`gluing-details.md`, and all of the following under `notes/`.

- `FULL_CANDIDATE_20261110T2357Z.md`
- `common_asymptotic_period_20261110T2349Z.md`
- `irrational_input_classification_20261110T2322Z.md`
- `irregular_residue_equality_20261110T2244Z.md`
- `lemmas_20261110T2006Z.md`
- `lemmas_20261110T2218Z.md`
- `local_deficit_compensation_20261110T2246Z.md`
- `local_inverse_gluing_20261110T2312Z.md`
- `one_buck_regular_summand_20261110T2342Z.md`
- `periodic_summand_exact_reduction_20261110T2330Z.md`
- `periodic_summand_global_gluing_20261111T0007Z.md`
- `residue_density_compact_transfer_20261110T2227Z.md`

I also read the supplied PDF excerpts, with the reading depth specified
below. I had no exposure to private reasoning about the result, other
verdicts, review discussions or outside search results. I did not consult
the live repository, links, formalizations or omitted status and diagnostic
material. I rely on the supplied identification of the extraction. I did
not authenticate it against a remote copy.

## Restatement

For **every** pair of subsets $A,B$ of the positive integers with
existing positive ordinary densities $\alpha,\beta$, write $C=A+B$,
$s=\alpha+\beta$. Write $R_m(E)$ for all residues hit even once and
$b^*(E)=\inf_{m\ge1}|R_m(E)|/m$. Set $\gamma=b^*(C)$. The assertion
is that $|C\cap[1,N]|/N$ tends to $s$ precisely if $\gamma=s$, or
$\gamma>s$ and at least one of the following descriptions holds.

1. For some integer $h\ge1$ the literal masks $S=R_h(A),T=R_h(B)$
   have distinguished $i,j$ respectively, every other occupied class
   on either side is full except for a set of density zero,
   $|S+T|=|S|+|T|-1$, and $i+j$ is represented only by $(i,j)$.
   The sections at $i,j$, indexed in increasing order within the ambient
   progressions, lie **literally** in the preimages of two closed circle
   arcs under a single irrational rotation $n\mapsto n\theta$. They miss
   only density zero of those preimages. Both arc lengths are positive
   and their sum is less than one.
2. For some $q\ge1$ each input differs by density zero from the union of
   the classes of a mask $S,T$, respectively. With
   $W=(R_q(A)+T)\cup(S+R_q(B))$ one has $|W|=|S|+|T|$.
   For each $w\notin W$ collect the run sums of the actual off-mask
   sections for every $r\notin S,t\notin T$ with $r+t=w\bmod q$.
   Their packing test below must hold.
3. Use the same finite conditions as in 1. In either order the rescaled
   distinguished sections are a nonempty density-zero set $U$ and a set
   $V$ of ordinary density $x\in(0,1)$. Put $D=U-\min U$. A singleton
   $U$ suffices. Otherwise $g=\gcd D>0$ and $V\triangle(V+g)$ must have
   density zero. For infinite $U$ also test in **every** residue modulo
   $g$ the run sums of its section of $V$ with $D/g$, intersected
   with the complementary runs of that same section of $V$.

In both tests take maximal intervals of consecutive occupied indices,
including singletons and possible infinite tails. For each pair take the
interval between the endpoint sums, with the fixed carry for the output
residue. For example, in coordinates $qk+r$, $0\le r<q$, the carry is
$\lfloor(r+t)/q\rfloor$. Keep actual indices, including any initial
exceptions. Clip to the first $N$ indices. For each tested residue the
maximum total number of integer points in a disjoint subfamily must be
$o(N)$. Changes of origin in indexing require the corresponding carry
change. No ordinary limits at individual residues are required beyond those
in the conditions. If $\gamma<s$, equality is impossible.

This is a criterion on the two inputs. The last tests can still require
examining sums of arbitrarily many runs. It neither gives a finite decision
algorithm nor describes every solution by rotations.

## Premises and scope of reliance

I found no native ledger claim used as a premise, including in the
consequences. There is no pending standing, conditional native assumption
or batch order to settle. The following external interfaces are **claims
checked** against the named versions. I rely on their statements. I do
not certify the external proofs. Page numbers are printed numbers.

- `ackelsberg-richter.pdf`, arXiv:2604.12864v1. Theorem 1.3, p. 4, for
  nonempty subsets of the positive integers gives a sum of lower densities
  as lower bound on the lower sumset density or a sumset periodic up to
  finitely many elements. Only this implication is used. The subsequent
  printed identity repeats $A+H$ and is unsafe. For example $A=3\mathbb N$,
  $B=3\mathbb N\cup(3\mathbb N-1)$ have sumset density $2/3$, whereas the
  repeated term with $H=3\mathbb N$ gives $1/3$. No appeal to the
  alternative uncopied integer reference is needed.
- Theorem 1.4, p. 5, takes $d(A)>0,\ d(A)+d(B)<1$, $B$ meeting every
  $a\mathbb N+b$ for positive $a,b$, and a sequence tending to infinity
  with sumset density along it equal to that sum. The first input lies in
  one shifted $h\mathbb N$. After offsets in $0,\ldots,h-1$, both
  inside sections are contained in parallel irrational closed-arc
  preimages with ordinary zero-density omissions and the second outside
  background is full in density, or the second inside section has zero
  density along the sequence, the second outside background is full along
  it and the sets are invariant in that density under shifts in
  $h\mathbb N$. Only the case forced to $h=1$ with positive second
  density is used to infer arcs.
- Definition 8.6 and Theorem 8.7, pp. 54–55, for $f:\mathbb N\to[0,1]$
  and $1\prec K^-\prec K^+\preceq N$ permit a subsequence and bounds
  $K^-\preceq H^-\prec H^+\preceq K^+$ for which **every**
  $H^-\prec H\prec H^+$ gives a $U^2$ good scale. I read the strict
  scale separations in the ratio sense used in the notes. Theorem 9.1,
  p. 62, uses positive density on the window side, a good
  $1\prec H\prec N$ and $N_{k-1}/N_k\to0$. For each external sequence
  of subsets of $[H_k]$, outside $o(N_k)$ starts in the current block
  the two inputs can be trimmed by at most $\epsilon_k Q_n$ each.
  The modular sum misses containment in the corresponding actual sum
  window by at most $\epsilon_k Q_n$, with $H_k\le Q_n\le(1+\epsilon_k)H_k$,
  $\epsilon_k\to0$, and least nondivisor tending to infinity.
  Clauses I–III suffice. No use of IV for an obstructed input.
- Theorem 1.1, pp. 2–3, gives the compact Borel sum inequality or literal
  periodicity at finite index with the enlarged-set mass identity. The
  stronger measurability interface actually needed for extensions comes
  from the following source. Example 1.6, p. 6, is a check on the
  numerical branch. Proposition 15.1, p. 107, gives examples of any
  density in $(0,1)$ preserved on adding a residue-complete set. Its
  construction motivates an example only.
- `griesmer-compact.pdf`, arXiv:1112.6403v3, pp. 1–4. Proposition 1.1
  for measurable sets in a locally compact abelian group under strict
  deficiency of inner sum measure gives a compact open essential
  stabilizer $K$, literal invariance of the sum under $K$, and
  $m(A+B)=m(A+K)+m(B+K)-m(K)$. Theorem 1.3 for compact abelian groups,
  positive measurable inputs and inner sum measure equal to the sum of
  measures gives at least one of the following. Both sets agree in measure
  with their own compact open subgroup enlargements, or measurable
  supersets increase total mass while preserving inner sum measure, or
  the sets are contained with equal masses in translated parallel interval
  preimages under a continuous circle surjection on a compact open
  subgroup, or the pair splits over such a subgroup into full-in-measure
  backgrounds and one nonempty separate coset section each. In the split
  case at least one background is nonempty, the active output coset has
  unique expression and the active inner sum measure is additive.
- `griesmer-loeb.pdf`, arXiv:1807.01694v3, pp. 1–7, 24–26, 32–33.
  Section 10 uses an ultraproduct of compact abelian groups with Haar
  probabilities, a nonprincipal ultrafilter and Loeb measure. Proposition
  10.2, p. 25, needs positive measurable inputs and exact additivity of
  inner sum measure. For some internal finite-index subgroup the sum is
  equivalent in measure to its enlargement, or it is inequivalent and
  the pair is quasi-periodic as in Definition 1.14 with a background on
  at least one side and exact active additivity, or it is inequivalent
  and the sets are contained with equal masses in translates of parallel
  Bohr intervals in the subgroup (Definition 1.4). Remark 10.3 and
  Corollary 10.4 give uniqueness and the enlargement measure identity
  $m(A+B+K)=m(A+K)+m(B+K)-m(K)$ in the second case. Lemma 10.14,
  p. 32, combines a second such split of two nonnull active pieces into a
  split at the finer subgroup with the last active pieces. I also derive
  the composition below.
- I used finite Kneser in the exact stabilizer form supplied in
  `../../assets/whole_claim/subject.md`. Standard background includes bounded
  martingale
  convergence, Haar regularity and uniqueness, measurability of analytic
  sets in completed finite Borel measures on compact metric spaces,
  translation continuity in $L^1$, Loeb counting measure on internal
  sets, Lebesgue differentiation and integration for Lipschitz functions,
  Fubini and equidistribution of an irrational rotation. No nontrivial
  distribution hypothesis about the original sets is implicit here.
  I did not verify priority, uncopied references or formalizations.

## Direct deductions and finite reductions

**Numerical branch.** Literal supports add exactly. The periodic covers at
factorial moduli decrease in $\Omega=\widehat{\mathbb Z}$ to the literal
closure $F_E$, and refine every fixed modulus. Thus
$\mu(F_E)=b^*(E)\ge\overline d(E)$, without an assumption that a minimum
exists. Compactness and density give $F_C=F_A+F_B$. If a tail of $C$
is periodic with $k$ occupied classes mod $q$ and there are $m$
exceptions, the support fractions at $q\ell$ lie between $k/q$ and
$k/q+m/(q\ell)$. Thus the lower density then equals $\gamma$.
Integer Kneser rules out $\underline d(C)<s=\gamma$. For
$\gamma<s$ the upper bound already excludes equality, in particular for
$s>1$. At $s=1$ equality requires and suffices that every residue
be met for every modulus. A missing $g\bmod q$ makes $R_q(A)$
disjoint from $g-R_q(B)$. Their capacities sum to at least $q$, so
they partition the quotient and both inputs are full in their masks.
Each represented sum class is cofinite there by complementary-pair
counting on the rescaled progressions. Another missing residue $u$
is equivalent to $u-R_q(A)=g-R_q(A)$, giving precisely one omitted
coset of the stabilizer. This also verifies the complementary boundary
description and excludes irrational input densities from that failure.

For the strict case put $\Delta=\gamma-s>0$ and
$\delta_E=b^*(E)-d(E)$ for $E=A,B$. In a limit of counts on common
windows of length tending to infinity, including prefixes, the following
arguments use only the totals $\alpha,\beta,s$, actual residue supports
and fixed translates. A fixed shift costs at most twice its magnitude in
endpoint losses. Use whole-window mass unless a relative within-class
fraction is specified. A class of mass $1/q$ fills every fixed finer
class inside it in that limit, so its **literal** closure contains the
whole coset.

**Completion.** For nonempty finite masks $P,Q$, $V=P+Q\subset U$
and $|U|<|P|+|Q|$, write $l=|\operatorname{Stab} V|$. Finite Kneser
and divisibility by $l$ give equality in its lower bound. If $p,q'$
are the missing counts in the two stabilizer enlargements, the deficit
is $e=l-p-q'>0$. Every represented output has at least $e$
expressions by intersecting complementary fibers in one representing
coset pair. Adding a new first-side quotient class must enlarge the
aperiodic quotient sum by Kneser. Translating $Q$ by such an element
would therefore put at least $l-q'\ge e$ points outside $V$, more than
$|U\setminus V|$. Thus the completion $\{x:x+Q\subset U\}$ lies in
the first enlargement and the other completion lies in the second.
Their sum is inside $V$. Strictness is essential, as the example mod
5 in the note with masks $\{0,1\},\{0,2\}$ shows by completing with
3 and 1.

**Periodic input.** Suppose $B$ has a zero-or-one profile with full
mask $T\bmod q$. Its baseline $R_q(A)+T$ fills by fixed shifts. If its
mass is below $s$, its size is below $|R_q(A)|+|T|$. Quotient by its
stabilizer to modulus $h$, writing $S=R_h(A),T_1$ for the projected
masks and $W=S+T_1$. The preceding equality gives
$|W|=|S|+|T_1|-1$. The whole coarse base fills. There must be a literal
extra output $u=i+j$ as $\gamma>s$. Here $j\notin T_1$.
All classes in $S$ have mass at least $x=\alpha-(|S|-1)/h>0$, since
$s>|W|/h,\ \beta\le |T_1|/h$. A fixed $B$ element in $j$ gives

$$
 s\ge |W|/h+x=\alpha+|T_1|/h\ge s.
$$

This forces the $B$ mask to be full on $T_1$ and zero elsewhere.
The only extra output is $u$, of mass $x<1/h$ by the strict gap.
The $A$ class $i$ has mass exactly $x$, all others in $S$ are full
and none of them can represent $u$. Every extra literal $B$ class
must enlarge the aperiodic base by Kneser, so $j$ is the only one.
This gives the required literal size identity and unique expression.

The active output agrees on the window in measure with the active
$A$ section translated by **each fixed** such $B$ element, by
containment up to endpoint loss and equality of masses. Its closure
contains a translate of the active $A$ closure. Subtracting equal
active masses after removing full backgrounds gives
$\delta_A\le\Delta$, and $\delta_B\le1/h$. The same argument with
prefix liminf bounds and the exact total gives ordinary section limits
when $B$ is globally periodic in density.

**Periodic output.** If $C$ is periodic in profile with mask $U$,
let $P,Q$ be positive input supports in that profile. Fixed translates
give

$$
 (P+R_q(B))\cup(R_q(A)+Q)\subset U,\qquad
 |P|+|Q|\ge qs=|U|.
$$

Strictness of the latter would put all literal sums in $U$ by
completion, contradicting $\gamma>s$. Thus both inputs fill their
masks and the union equals $U$ by the same test on a smaller union.
This also works globally with supports of positive *upper* density,
since each offending translate would have positive upper density off
$U$. Simultaneous maxima of those upper densities are unnecessary.

A saturated baseline, say $P+R_q(B)=U$, determines $Q$ uniquely.
Enlarging $Q$ to all $v$ with $R_q(A)+v\subset U$ would give the
same strict completion contradiction if it added even one class. Every
periodic mask with saturated baseline thus forces the other periodic
mask, even when no periodicity of that other input was assumed. When
both baselines saturate, the two completions are stable under the
stabilizer of $U$. Coarsen by it. At the resulting $h$, Kneser on
each aperiodic baseline allows at most one literal class beyond each
mask. Each must have one, or all literal sums lie in $U$. Their sum
is outside $U$. The closure of the sum in this class contains a
translate of each extra carrier, giving
$\max(\delta_A,\delta_B)\le\Delta\le1/h$.
If a baseline is smaller, the preceding strict argument applies.
In particular **any** periodic input or output profile on common windows
with the three totals implies $\min(\delta_A,\delta_B)\le\Delta$.

Finally, two periodic input profiles cannot both have smaller baselines.
If $B$'s is smaller, the strict argument gives the coarse form above.
At a common refinement each class in $S$ contains a full fine $A$
class and literal $B$ meets every fine class above $T_1$. Thus the
$A$ baseline covers the entire coarse base. One literal $j$ shift
of the full fine $A$ classes over $i$ adds mass $x$ outside it,
forcing saturation. Refinement preserves baseline mass since a full
mask lifts completely and the opposite support projects onto its
literal coarse support.

## Weakest steps independently rederived

### 1. From subsequential measures to a periodic summand at zero input gap

Suppose $\delta_A=0$. Along a subsequence with all residue counts
convergent, conditional masses on the $n!$ partitions give bounded
martingales on $\Omega$, with values equal to the count limits times
$n!$. Their limit densities lie in $[0,1]$ and vanish off the
corresponding closed carriers. The $A$ density must be $1_{F_A}$
almost everywhere by its total mass, independently of the subsequence.
Write $b,c$ for the other two.

I tried letting the null exceptional set in the translate inequality
depend on the representation of a profinite sum. For each literal
$a\in A$, $b(\cdot-a)\le c$ almost everywhere by all clopen count
inequalities. The positive-part integral is continuous in $a$ by
$L^1$ translation continuity, so it vanishes separately for every
$a\in F_A$. The opposite inequality with shifted $1_{F_A}$ holds
for every shift in $F_B$. Averaging on a whole clopen coset now
gives inequalities at **every** point for **each** shift. Thus for
each $\xi=x+y$ in the carriers where the output averages converge,
the limit dominates both input heights at $x,y$, simultaneously for
all representations. Take height 1 on $F_A$ only at points with
conditional averages tending to 1 and height zero elsewhere. Take the
other limit on $F_B$ where it exists and zero otherwise. These Borel
versions retain their integrals. The maximum is the height sum capped
at one because the first height is binary.

In $\Omega\times\mathbb T$ the closed vertical arcs from zero to these
heights over **all** carrier points give Borel sets of masses
$\alpha,\beta$, including singleton fibers at zero height. Their sum
is analytic, measurable for completed Haar and has inner measure equal
to its measure. Each fiber is a nested union of arcs with length bounded
by the output height almost everywhere. Endpoint attainment is immaterial.
Its projection is exactly $F_C$. Every open subgroup of the product
contains the connected circle and is $h\Omega\times\mathbb T$ by
projection to a finite cyclic quotient. Strict compact Kneser would
therefore force mass at least $\gamma>s$ if the sum had mass below
$s$. So equality holds.

A larger pair preserving inner sum measure gives the same contradiction
by strict Kneser, even without knowing measurability of that enlarged
sum in advance. In the periodic alternative all occupied cosets fill,
so their sums fill in measure, also impossible. A continuous circle
surjection on the open subgroup must act nontrivially on the vertical
circle. A continuous image of the profinite factor in the circle is
finite since the preimage of a short arc about zero contains an open
subgroup mapping to zero. Nontrivial action on the circle is onto.
A proper interval cannot contain the image of a whole vertical fiber,
which exists over a positive-measure set on the first side.

Thus the split alternative applies. The active pieces are exact
restrictions by disjointness from enlarged backgrounds. Translate
horizontally and identify $h\Omega$ with $\Omega$ by division by
$h$. The restricted models are still vertical, the first binary, and
remain measurable. Every other occupied output coset is full in measure
by a nonempty section plus a full background. Its projection fills the
closed carrier coset. The unique active output absorbs the entire
difference between projection and sum masses, now multiplied by $h$
under normalized restriction. Active additivity is preserved. Each
split has $h\ge2$. The product of the successive indices is at most
$1/\Delta$, so a zero active mass must occur before another split
would exceed this bound. The zero side then has a periodic indicator
profile in the original subsequence. If it can be $A$, uniqueness of
the $A$ limits gives ordinary periodicity in density. Otherwise every
prefix subsequence has a refinement giving one of finitely many periodic
$B$ indicators at a common multiple of the bounded indices. Vanishing
successive prefix increments force a single limit as detailed in step 3.

The broader compact-transfer note uses a different inequality when
both inputs have all ordinary residue limits. At a fixed level the
rescaled sections $X,Y$ are nonempty, with densities the two
conditional counts. A subsequential output count dominates
$\min(d(X)+d(Y),b^*(X+Y))$ by integer Kneser and the tail argument.
A zero input density also causes no problem by a fixed translate.
The Buck term dominates each relative carrier fraction by a fixed
translate and the homeomorphism onto the open coset. A positive
assigned height requires its carrier fraction to tend to one. This
gives the same fiber bound, without importing the sectionwise argument
to arbitrary subsequences. In equality the output fiber lengths agree
almost everywhere with any output limit by equality of integrals, hence
all output residue limits are unique. In that broader interval case
the nontrivial vertical character gives constant positive fiber measure
on the whole coset, forcing the closed projections to fill it.
In the split case the unique active section has additive actual density
by subtraction, and multiplying an irrational density by the index
and subtracting an integer cannot give zero. These restricted results
do not supply an extra assumption on the general pair.

### 2. From cyclic windows to literal positive sections or a periodic local input

Assume both input gaps are positive. From any macro prefix sequence
choose $N_k$ growing with $N_{k-1}/N_k\to0$. The maximum absolute
prefix error up to $3N_k$ for the three ordinary totals is $o(N_k)$
by separating a fixed initial interval and applying the definition of
density to the rest. A lower scale such as the rounded geometric mean
of $N_k$ and one plus that error tends to infinity, dominates the error
and is $o(N_k)$. Apply Theorem 8.7 to the two indicators with nested
bounds, as justified more generally in step 3. For the common intermediate
$H_k$, subtracting prefix counts gives the three totals uniformly
on windows of length $(1+o(1))H_k$. In each orientation Theorem 9.1
uses the **fixed** opposite prefix for that $k$. Intersect the two
good sets, losing $o(N_k)$ starts including the old block. The
cyclic lengths need not coincide. Changing them to the common length for
actual counts costs $o(H_k)$.

Keep an initial segment of the literal prefix of length tending to
infinity but $o(H_k)$ in addition to the trimmed prefix. All new
wrapping sums land within that many initial residues, irrespective of
the number of representations. The cyclic sum still has one-sided error
$o(H_k)$. If the cyclic length equals $H_k$, its endpoint represents
zero and creates no identification of two distinct prefix entries.
Every fixed modulus divides the lengths eventually, and each literal
prefix residue is present eventually. Add the start back in the window
and output labels.

Consider the forward orientation in an arbitrary common good-start
ultralimit. A positive limiting deficit gives a finite stabilizer index
$h\le1/\eta$ along the ultrafilter for a fixed deficit fraction
$\eta>0$, by finite Kneser. Fix its value and masks there. Write $S$
for the trimmed window support and $T=R_h(B)$. The cyclic core fills
$S+T$ of mass $(|S|+|T|-1)/h<s$, up to negligible losses in the
actual output. There is a literal extra residue, so a fixed $A$
element translates the corresponding actual $B$ window section to
give the further lower bound $\beta-(|T|-1)/h$. Hence
$s\ge |S|/h+\beta\ge s$. This makes the actual $A$ window periodic.
The extra mass is positive and unique by the total, strictly below
$1/h$ by $\gamma>s$. The contributing $B$ class uses the whole
deficiency from fullness of $T$. Its uniqueness and the expression
count from completion give exactly one extra literal $A$ class. The
argument exchanges the inputs in reverse.

Otherwise the modular sum mass tends in the ultralimit to $s$ by
the one-sided upper bound. That bound and equal masses give symmetric
difference zero in the limit with the actual window. In the ultraproduct
of finite cyclic groups the trimmed, augmented inputs and **their exact
sum** are internal. Component witnesses to membership in a sum can be
chosen coordinate by coordinate. Their Loeb masses are the ultralimits
of normalized sizes. The subgroup of fixed index $h$ supplied by
Proposition 10.2 is internal. Subgroup laws and the existence of exactly
$h$ cosets hold in the factors on an ultrafilter-large set by finite
witnesses, so it is the residue subgroup there. Active restrictions
are internal intersections with cosets because enlarged backgrounds
are disjoint from the exceptional pieces. Translation into the subgroup
and normalization multiply masses by $h$, exactly the Loeb probabilities
for the finite subgroups, also for active sums.

Type I therefore gives a periodic actual $C$ profile. In type II every
occupied output but the active one fills by one fixed subgroup translate
of a full background. Any alternative expression there would fill the
active coset too, contradicting inequivalence to the enlargement. The
active relative mass is $z=x+y<1$ for the two relative input masses
$x,y$. Comparing totals gives the finite identity
$|W|=|S|+|T|-1$. Reapply the theorem only to positive active masses.
A new split preserves the old backgrounds on all finer classes and
leaves just the last active sum uniquely represented. This also checks
the hypotheses of the combination lemma. A periodic inner output gives
a periodic whole profile. A type III inner result concentrates the
active pieces in one finer coset each. It may be absorbed in the same
description, allowing empty backgrounds when type III occurs first.
Every split at least doubles the composite index. At every such
description $T$ is the **whole** literal prefix-side support and
$\beta=(|T|-1+y)/h$. Hence
$\delta_B\le(1-y)/h\le1/h$, so iteration cannot continue indefinitely.
In the separate two-irrational argument $x,y>0$ throughout and the
bound $h<1/\Delta$ also follows from the next capacity argument
already at each split.

At a positive circle terminal the measurable surjection stays onto on
each fixed finite-index subgroup, since a finite quotient of the divisible
circle is trivial. Normalized restricted measure pushes to Haar by
translation invariance. The two interval fillings have the same fractions
$x,y$ in every refinement. Their sum lies in the preimage of the sum
arc and fills it in measure by exact additivity and $z<1$. The actual
$B$ **window** has relative mass at least $y$ in each literal
$T$ class by total capacity. Thus fixed $A$ shifts give
$R_h(A)+T=W=S+T$. All refinements in $W$ are literally met by $C$
and all in $S,T$ by the indicated local inputs. Consequently

$$
 \Delta=(1-x-y)/h,\qquad
 \delta_A\ge(1-x)/h>\Delta,\qquad
 \delta_B=(1-y)/h>\Delta .
$$

This uses only the lower bound for the possibly incomplete window
support. A zero window terminal is periodic in profile. A zero prefix
terminal gives a periodic **prefix** profile on $[1,H_k]$, since the
trim and augmentation have negligible size.

If both input gaps exceed $\Delta$, the finite periodic argument rules
out even a single zero prefix terminal. Apply it directly to the three
actual prefixes of length $H_k$, which have the requisite totals.
I also checked the longer mixed-orientation exclusion. The finer positive
partial output coset has to lie inside the zero-terminal partial coset,
by comparing profiles at a common refinement. The positive prefix on
the opposite side forces positive actual window mass in every literal
fine class by capacity, so even the coarse window support there is exact.
The reverse active sum has positive deficit against coarse relative
capacity $x$ because the reverse prefix has at least $x$ and the
other window has positive active mass (else periodic). Its bounded-index
periodic core already has capacity at least $x$ by one translate of
the trimmed prefix. Equality would make the actual active output periodic
in profile, contradicting the strictly partial fine class on all
refinements. In particular the smaller-core case in the longer proof
cannot save a mixed pair.

In the two positive orientations, the actual $C$ profiles at the
least common multiple identify the same single partial coset, hence
the same modulus and output residue. A window support is included in
the opposite prefix support and both sizes are the ceiling of the
same scaled input density. They coincide, and unique expression fixes
the active inputs. Diagonalize the two actual $H_k$ prefix profiles
at every fixed modulus before selecting starts. Their partial cosets
then prescribe the same templates at every good-start ultralimit.
A fixed discrepancy along any sequence of good starts would persist
in an ultralimit, so convergence is uniform there for each fixed
modulus. Averaging fixed-length counts costs $O(H_k/N_k)+o(1)$
including endpoints and bad starts. The macro prefix profiles therefore
have these same limits. There are finitely many possibilities at a
common multiple of the bounded $h$'s. The small-increment argument
below fixes a single profile there. Its partial cosets recover the
template, so every further fixed modulus has the corresponding ordinary
limit by repeating the subsequence argument.

Thus the positive active integer sets meet every progression, even
after any finite initial cutoff. Their literal sum gives the unique
active output up to a fixed carry. They have ordinary densities $x,y$
and sum density $x+y<1$. Theorem 1.4 with the full prefix sequence
forces its internal modulus to be 1 since the first active input hits
every class. The zero-second-density option is impossible. This gives
actual containment and ordinary zero-density omissions. A profile
alone would not exclude individual outliers.

If instead $0<\min(\delta_A,\delta_B)\le\Delta$, positive terminals
are excluded. If neither window input were periodic, both orientations
would have to end with zero prefix pieces and positive partial window
pieces. Each prefix is then periodic and has a strictly smaller
baseline on the common prefixes. Indeed at its terminal index $h$,
$hs$ is an integer plus a fraction strictly between zero and one,
whereas $h$ times its baseline mass is integral and at most $hs$.
At a common refinement this contradicts the two-periodic-profile
saturation argument above. At least one actual window input is periodic
at every such limit.

### 3. From a periodic side on each window to one periodic side in ordinary density

Use the degenerate positive-gap case just obtained. The strict reduction
bounds the coarse index by $1/\delta_{\rm periodic}$, and the
both-saturated case bounds it by $1/\Delta$. Use $M$ divisible by
all integers through the ceiling of the largest reciprocal. For each
$M$-profile the entries are relative fractions, with whole masses
given by their mean. Label by a periodic mask with smaller baseline
and its side, or by both periodic masks when both baselines saturate.
Saturation forces a unique opposite periodic mask and two smaller
baselines cannot coexist. Thus these labels are finite and disjoint
even when a smaller-baseline label leaves the opposite vector variable.

Start with any macro subsequence and extract rapid growth and local
uniform limits of the counts in each residue scaled by $M/N_k$ up
to $\lfloor tN_k\rfloor$. The increment bound $t'-t+O(M/N_k)$
for $t'\ge t$ gives compact convergence by a countable dense set.
The limits start at zero, are nondecreasing and 1-Lipschitz. Their
derivative vectors $a(t),b(t),c(t)$ have the prescribed means almost
everywhere by the ordinary totals.

Take a slowly growing compact cutoff with maximum approximation error
$\epsilon_k=o(1)$ there. A lower bound of order
$N_k\sqrt{\epsilon_k+1/N_k}$ dominates the absolute count errors.
Starting with upper bound $N_k$, nest Theorem 8.7 for each indicator
and each sequence $L N_k$ with fixed positive integral $L$. At the
$k$-th diagonal choice take an index so late that an intermediate
integer $H_k$ separates the first $k$ inherited pairs of bounds by
ratios at least $k$ on both sides. Each earlier stage admits extension
of this choice to its omitted indices by intermediate values. Its
universal theorem then applies to the extended sequence. Restriction
retains the same decomposition, nonnegative structured part, mean,
approximations, frequencies and coefficient constancy and separation
limits, and the auxiliary smaller scale with vanishing uniform norm
from Definition 8.6. No good scale for one $L$ is assumed good for
a different $L$ without this step.

Theorem 9.1 now gives common starts with $o(N_k)$ exceptions on
each fixed compact range. Thin to make these exceptional proportions
summable for each integer $L$. Almost every $t>0$ eventually gives a
good $\lfloor tN_k\rfloor$ by summability of the preimage lengths.
At common Lebesgue points, actual relative section counts converge to
the derivatives even for windows of length $H_k+o(H_k)$ starting
within $O(H_k)$ of $tN_k$. Indeed the two endpoint errors divided by
$H_k$ vanish. The limiting derivative deviation integral is bounded
by the absolute deviation over a centered interval of comparable length
by differentiation. This works for variable offsets. The central
windows thus give an admissible label at almost every $t$.

For almost every pair $t,u>0$, the same facts hold at $t,u,t+u$
by Fubini. If $a_r(t),b_v(u)>0$, pick an actual point of residue $v$
in the $u$ window and translate the whole $r$-section of the $t$
window. The containing output window has length $H_k$ and starts
within $O(H_k)$ of $(t+u)N_k$. Reverse roles to obtain

$$
 c_{r+v}(t+u)\ \ge\ \max(a_r(t),b_v(u)).
$$

The containing windows may differ. The preceding derivative argument
works for both. Treating the selected points as fixed shifts of one
central window would be invalid.

## Strongest attack

I tried to make the periodic side alternate on different macroscopic
regions, with a nonperiodic average in both inputs. The difficult case
is two source times of one label and a target $t+u$ with a different
strict $B$ label $Q$. Use the target's coarse notation from the
strict reduction. The $B$ vector at $u$ must give positive mass to
its literal extra $j$, since otherwise capacity forces precisely the
mask $Q$ and its strict label. Choose a positive fine $v$ over
$j$. Because the two source labels agree, either $A$ at $t$ or
$B$ at $u$ is periodic. Every positive $a_r(t)$ over $i$ thus
forces a **full** fine output entry $r+v$. If there are $p$ such
entries, the source active mass is at least $x$ by literal support
and at most $p/M$. The target active class has mass $x$, so
$x\le p/M\le x$. All those source entries equal one and the remaining
backgrounds fill by the total. The target active $C$ profile is also
the shift of its own active $A$ profile by any fixed literal $B$
element in $v$, by equal active masses in the strict reduction. Such
an element exists by the positive source count. Hence source and target
share a periodic $A$ mask. In the target that mask must be saturated,
so it determines $Q$ at the source too. This contradicts the proposed
switch. Exchanging sides and source times covers strict $A$ targets.

For a both-saturated target, absence of mass in either corresponding
source extra forces the matching target mask by total capacity and
then the full label by saturation. Otherwise the two positive extras
force positive mass in the forbidden target output class. This rules
out the other switch.

Consequently each label is closed under addition for almost every
pair of its times. The summary sentences about addition and containing
a tail must be read modulo null sets, as in the detailed proof. A
bounded positive-measure subset of a label has continuous indicator
self-convolution of positive integral. By change of variables and
Fubini it vanishes almost everywhere off the label. Some interval
$(a,b)$, $0<a<b$, therefore belongs to the label up to a null set.
Convolving with this interval inductively gives the same for
$(ka,kb)$ since the overlap length is positive in the interior.
These intervals eventually overlap consecutively. Two positive-measure
labels would then each occupy almost the entire same tail. One label
holds almost everywhere, so integrating on $[0,1]$ fixes a periodic
mask for at least one side in this macro prefix limit.

There is still a possible switch between different macro subsequences.
The joint prefix cluster set lies in finitely many closed slices for
the strict masks and singletons for the saturated pairs. Strict slices
of opposite sides cannot intersect by the two-periodic-profile argument
on the actual prefixes with their ordinary output total. All remaining
distinct slices are disjoint by their mask conditions. Distinct
nonempty compact slices would have positive separation. Every late
term approaches their union by compactness, and successive increments
$O(M/N)$ cannot cross between separated neighborhoods. Thus only one
slice occurs. The corresponding input converges at $M$ to a fixed
indicator. Summing its finitely many missing and off-mask fractions
gives ordinary symmetric difference of density zero. This defeats the
alternation attack without claiming convergence of the other input.

## Exact tests, converse and application

The strict possibilities above exhaust the signs and equality cases
of the two nonnegative input gaps. A global periodic input gives the
strict finite reduction or a periodic output and hence two periodic
inputs. In the latter case fixed shifts fill the union $W$ of the
two baselines. Exactly

$$
 C\setminus P_q(W)=
 ((A\setminus P_q(S))+(B\setminus P_q(T)))\setminus P_q(W).
$$

If $|W|>|S|+|T|$ the filled part is already too large. If smaller,
completion puts all sums inside $W$, giving too small a density.
At equality of sizes the escaping set must and need only have upper
density zero.

In the strict smaller-baseline case the active sum is a fixed translate
of $V+D\supset V$. The nonactive outputs fill in density. The finite
identity therefore requires and suffices that $(V+D)\setminus V$
have upper density zero. Then each $V+d,\ d\in D$, has symmetric
difference of density zero with $V$, since the two equal-density
sets are contained in a set of the same density. Fixed shifts preserving
this equivalence form a subgroup of $\mathbb Z$ by translation and
the triangle inequality, ignoring bounded initial losses. It contains
the gcd, generated by a finite subcollection even for infinite $D$.
For finite $D$ the converse follows by finite union, with $D=\{0\}$
automatic. For infinite $D$ the full test is needed.

For each pair of exact runs, every integer between the endpoint sums
has a representation because the first run intersects the reflected
second run there. This remains true for unbounded endpoints. In case
2 adding the carry gives precisely the indicated block indices outside
$W$. In case 3 adding $D$ preserves residues mod $g$ and in each
section becomes addition by $D/g$, including 0. Intersecting with
the complementary runs keeps exactly the escaped indices. Clipping
makes each family finite because only bounded nonnegative source
indices can contribute. A longest-remaining greedy choice discards
intersecting intervals of at most its length, all contained in its
enlargement by that length on each end. Thus packing length lies
between one third of union size and union size. The tests in the
two cases are separately equivalent to the required upper density
zero by finite residue splitting. This argument never sums the
densities of infinitely many translates.

In case 1 equidistribution on each progression gives the active input
densities and infinitely many hits in each class even after deleting
density zero. Literal arc containment bounds the sum above by the sum
of lengths, since that sum is below one. A lower deficit would imply
an ultimately periodic sum of density below one, missing a literal
residue after refinement, impossible. In cases 1 and 3 the other
outputs each fill by a full background plus one actual element.
For active densities $x,y$, allowing one zero, recombination gives
$(|S+T|-1+x+y)/h=(|S|+|T|-2+x+y)/h=s$. In case 2 the density is
$|W|/q=s$. All these are ordinary prefix limits. This answers the
specified question under its convention, including the possibility
that a pair failing the criterion has no output density.

## Other checks and reading limits

- The earlier candidate instead separates a singleton terminal and a
  common-shift mask case. With both gaps positive and small minimum,
  the local strict branch gives invariance on the two inputs and output
  by $hg$ from differences of fixed sparse shifts, where the sparse
  carrier has positive Buck mass and hence at least two points. The
  saturated branch uses $h$. Take a common multiple over the finitely
  many bounded $h$'s and literal section choices. A discrepancy along
  any sequence of common good starts would survive an ultralimit.
  Averaging thus gives ordinary shift equivalence. One literal
  representative per class at each bounded modulus fills the baselines
  and the one remaining active mass in the strict case. The same
  uniformity and averaging give a finite union of translates agreeing
  with $C$ in density. At zero gap the global periodic reduction
  gives this directly, with a singleton terminal handled separately.
  Replacing representatives by others in their common-period classes
  costs density zero by fixed-shift equivalence. Block masks change
  sublinearly since each change uses a discrepancy. Fixed block offsets
  and carries therefore give exactly the earlier same-time mask union
  up to density zero. Its literal excess test uses the same interval
  argument with target runs of the paired masks. Conversely sublinear
  transitions alone put that union inside $C$ up to density zero,
  and the packing bound controls the other direction. This weaker
  theorem alone would not establish the periodic-summand conclusion.
- The two-irrational proof also excludes periodic local output directly
  by strict capacity at rational moduli and completion. Both active
  masses stay irrational at every split. In the earlier local inverse
  note, coarsening when $W$ is proper and $R\supsetneq S$ works
  because the two quotient size equalities give identical enlarged
  $R,S$, with $m-1$ holes in the two enlargements for stabilizer
  size $m$. One hole outside the active classes leaves active deficiency
  at most $m-x-y<m$ in fine units, forcing full coarse output by
  complementary counting. Under literal support equality, a full prefix
  background and a positive window class fill the corresponding output.
  The reversed use of a single chosen reference window for all other
  starts takes a fixed external sequence, losing $o(N_k)$ starts
  for its shift $o(N_k)$. An active excess above $x$ produces a
  bounded-index deficit core of capacity at most $z=x+y$. The extra
  literal active class exists since its Buck fraction exceeds $z$.
  Compensation gives the lower bound $|S_2|/d+y>z$. The opposite
  bound uses the other actual prefix and the same argument.
- I could not verify the separate attribution in
  `local_inverse_gluing_20261110T2312Z.md`, lines 9 and 51, to equation
  (9.5) and uniform removal. That proof page is absent. Theorem 9.1
  alone gives good starts for each external sequence, which does not
  imply a single set of starts good for every adaptively selected
  external input. The target uses the fixed prefixes. Even the
  missing-refinement attack in that earlier note can be checked
  independently. If one refinement of the output class modulo $hd$
  is literally absent, use two actual windows of common length a multiple
  of $hd$ within $O(hd)$ of $H_k$. Reduce their sums modulo that
  length. Wrapping cannot change the forbidden residue mod $hd$.
  Hence inside the coarse class the modular sum has capacity at most
  $1-1/d$. If the second relative mass were at least $1-x$, bounded
  stabilizer index would follow from the fixed deficit. At that fixed
  index the two rational capacities strictly exceed irrational $x,1-x$,
  forcing a full quotient sum. So the second mass is below $1-x$.
  With $R\supsetneq S$ the representation count gives another
  expression and the other second class has mass above $x+y$ by
  capacity, impossible by a fixed translate. No uniform selection is
  needed for that conclusion. I read that note's unresolved possibilities
  as limits of its method. I found no such example in the target.
- There is an external proof caveat in the supplied p. 56 of
  `ackelsberg-richter.pdf`. On the ratio interpretation of scale
  separation, the displayed ordering (8.14) does not follow as printed.
  Take rapidly growing $N$, $K^+=N,\ K^-=\lfloor N/\log N\rfloor$.
  The displayed scales for lexicographically ordered
  $(1/4,1/2)<(1/2,0)$ are asymptotic to $N/(\log N)^{1/4}$
  and $N/(\log N)^{1/2}$, in the reverse size order. The excerpt
  does not include the complete proof or separate scale notation page.
  This observation concerns the interpolation. I found no
  counterexample to the stated universal good-scale theorem. Theorem
  8.7 **as stated** is an essential external premise here. I do not
  establish its proof or a repair.
- For the digital family, the disjoint binary positions give unique
  decompositions. Decreasing weights of total $N+1$ and maximum
  $O(\sqrt N)$ give weighted density $\tau$ by summation by parts
  against prefix errors $o(j+1)$. Adding the residue-complete set
  of size $O(\sqrt{\log N})$ costs $O(\sqrt{N\log N}+\log N)$
  sums. Modulo $m$ both input masks project to $0,1$ modulo
  $\gcd(q,m)$. Their sum fractions have infimum $3/q$, while the
  ordinary output is $(2+\tau)/q$. Thus even all marginal data leave
  the sparse sum undecided. In the squares example the remainder after
  subtracting $j^2$ from $n-1-k^2$ is $O(\sqrt k)<k$ for the
  indicated floor choice, so even sums are cofinite there despite
  every fixed even shift preserving the profiles. The random even-set
  example hits every even progression almost surely by countably many
  probability-one events, so $\gamma=1/2=s$ almost surely.
- In the oscillation example both densities $1/q,3/(2q)$ are rational.
  At $K_i\le N<K_{i+1}$ small shifts gain at most
  $p_{i-1}(N/t_i+1)=o(N)$ in the current block, and $p_i$ is
  aligned. If $N\ge p_i$, older points contribute at most
  $(i+1)K_i=o(N)$. Otherwise the bound for older gains is
  $iK_{i-1}+p_{i-2}(K_i/t_{i-1}+1)+p_{i-1}=o(N)$ for large $i$.
  This works for both complementary sections. One member of each disjoint
  pair belongs to $V$, while the even section oscillates with the
  last dominating block. Long runs of both parities after rescaling
  give all residue hits. The lift thus has three full carrier cosets,
  ordinary output $5/(2q)$ and the stated oscillating sections.
  This tests the need to avoid assuming section limits.

## Checklist verdicts

- **Quantifiers and scope, almost all versus all, exceptional sets — survives.**
  Good starts are averaged with their discarded proportion. Addition
  of times and the tail conclusion are almost everywhere. Actual
  residues, nonempty null pieces, finite exceptions, $h=1$, the
  boundary $s=1$ and $s>1$ have all been accounted for.
- **Circularity and induction presupposing termination — survives.**
  The two index bounds come from the positive gaps before termination.
  The finite reductions use the totals and support inequalities only.
  No periodic summand is presumed to prove the existence of one.
- **Model and convention changes, relaxed convergence and entailment —
  survives.** The models give count statements through normalized
  restriction, translation, averaging and compactness. The actual
  integer inverse theorem supplies literal arcs. Classification of
  axiom-system extensions is inapplicable.
- **Finite and statistical overreach — survives.** No finite search,
  heuristic average or correlated sample supplies a universal inference.
  The random illustration is dispensable.
- **Uniformity over infinite families — survives at the stated premise
  depth.** The diagonal scale, fixed-modulus ultralimit contradiction,
  bounded list of representatives and variable-offset estimates are
  justified above. The extra uniformity attribution remains unchecked
  and unused. No union of infinitely many negligible errors is declared
  negligible on that basis.
- **Extremal conclusions — survives.** The infimum uses actual fractions,
  with factorial refinements and no attainment assumption. The finite
  packing maximum is in integer lengths and bounds the same clipped
  union in both directions.
- **Consequences, carried hypotheses and composition — survives.** The
  gap cases cover all inputs, the periodic proof preserves literal
  supports, and both escaping tests give exactly the needed residual
  condition. The examples and the older mask theorem do not replace
  necessity for the stronger target.
- **Computation, certified brackets and meaningful failing inputs —
  inapplicable.** There is no computational leg, enclosure or stopping
  cap.
- **Reproduction, rerun claims and cache-only gates — inapplicable.**
  No reported run or cached output bears on the proof.
- **Source and verdict fidelity — survives for the consumed statements.**
  The external reading limits and printed caveats are explicit.
  Verifier quotations are inapplicable to this blind extraction.
  The mathematical verdict is spelled out below.

## Verdict and grading

**refutation-failed** for the periodic-form characterization, both exact
tests and its application to the frozen Problem 335, at the commissioned
external-statement depth. I found no missing essential inference on
those premises. This verdict does not resolve the external proof issue
on p. 56 or certify the older note's attribution to (9.5). It gives no
judgment on any formalization. A distinct grader must assess the report
and independence.
