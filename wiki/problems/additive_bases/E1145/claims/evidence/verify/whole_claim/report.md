---
name: problems/additive_bases/E1145/claims/evidence/verify/whole_claim/report
title: "Problem 1145 — independent review of the written proof"
desc: |
  Review for Problem 1145. The same two positive sequences meet all three
  bounds. The argument covers the ordered count.
created: 2026-12-22T04:27:39Z
updated: 2026-12-22T04:27:39Z
---

# Problem 1145 — independent review of the written proof

***

## Subject and independence

The reviewer is a fresh, isolated mathematical reviewer (GPT-6), with no role in
authorship or construction and no prior work using this argument. The subject
was frozen on 2026-12-22 at 04:22:08 UTC. I examined it on 2026-12-22 at
04:24:23 UTC. The exact subjects in the supplied extraction are

- `wiki/problems/additive_bases/E1145/_index.md`, Statement and Formulation,
  as reproduced in `subject.md`, lines 6–19.
- `wiki/problems/additive_bases/E1145/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md`,
  Claim, as reproduced in `subject.md`, lines 21–28.
- *Balanced additive complements with bounded representation functions*,
  November 2026, `paper/erdos1145.tex` at the external version specified in
  `subject.md`, lines 30–37, supplied as `howe.tex`. The subject is Theorem
  1.1, lines 86–95, all its proof in §§2–6 and its application to the ordered
  count in lines 68–82. Section 7 is context.

The allowed material was confined to the supplied review directory. I read
`subject.md`, `howe.tex` (all 601 lines) and `verification.md`. I read the
extraction as supplied and observed no change to it. The input modification
times agreed with the freeze. I had no exposure to the author's working
context, private advocacy, other reviews or excluded standing text. I did
not access the repository, linked sources or outside research. The link in
`subject.md` identifies the supplied edition. I did not independently check
the extraction against its origin. All mathematical inputs are in the
extraction and all independent derivations are below. No software, data
files or computational certificates enter the proof.

## Restatement

There are infinite sets $A,B$ of strictly positive integers with all of
the following properties. In their strictly
increasing listings starting at index 1, every pair of equal ranks obeys
$|a_i-b_i|\le 5\sqrt{b_i}$. For each integer $n$, let $r(n)$ count all
$(a,b)\in A\times B$ summing to $n$, with the first and second coordinates
distinguished. Then $r(n)\le47005$ for every integer and $r(n)\ge1$ for
every integer $n\ge16384$. Thus the answer to the extracted question is
**no**. These listings have ratio tending to one and the sumset contains
a full tail, yet the upper limit of the counts is finite.

## Checklist

1. **Quantifiers and scope — survives.** Every rank, including the first,
   is covered by the order argument. Both ends of every scale interval are
   included. There is no almost-all substitution or exceptional set dropped
   from a density argument. The upper bound includes small and nonpositive
   targets. It controls the limsup.
2. **Circularity — survives.** Neither the claim nor an equivalent is an
   input. The recursion advances from the empty prefix by choices among
   finite nonempty families. No induction presupposes termination. Block
   nonemptiness follows from coverage after selection.
3. **Model and convention changes — survives.** The construction retains
   actual integers. The residue argument produces exact sums, and the
   bijection implies an estimate on the actual sorted lists. No convergence
   in a relaxed or averaged system is used. Model-class classification is
   inapplicable. Entailment of the negative answer follows directly from
   the extracted ordered-pair definition.
4. **Finite and statistical overreach — survives.** No finite verification
   is extrapolated. Exclusions are bounded by cardinality even under
   arbitrary overlap. There are no probabilistic or averaging heuristics,
   samples or independence assumptions.
5. **Uniformity — survives.** The residue cap is uniform over all earlier
   blocks together, for every permitted choice at every stage. The bound
   of five possible maximal indices is uniform in the target. No constants
   depend on a cutoff or on finitely tested instances. No exchange of
   infinite sums or limits is needed.
6. **Extremal conclusions — survives.** The proof bounds the actual
   ordered count and the actual rank error divided by $\sqrt{b_i}$.
   Eventually $1\le r(n)\le47005$, so the tail suprema exist and decrease
   to a finite number in this interval. No best constant, attainment of
   47005 or minimal threshold is claimed.
7. **Consequences and composition — survives.** The inventory of safe
   candidates meets both mandatory counts simultaneously. Every required
   summand survives. Neither selection nor the representation bound assumes
   that differently indexed blocks are ordered by value. The ratio and
   negative answer are checked separately below. No missing premise in
   the composition was found.
8. **Computation — inapplicable.** All arithmetic is exact and checked
   below. No numerical enclosures, iteration caps, failure exits or
   harness legs requiring failing inputs occur.
9. **Reproduction — inapplicable to software.** There are no rerun claims,
   cached gates or computational coverage claims. Independent mathematical
   checks are given below.
10. **Source and verdict fidelity — survives within the extraction.** The
    theorem and the claim use the same three bounds, domains and orientation
    of the rank inequality. No verifier ruling is quoted in the subject.
    Standing prose is outside this review. The mathematical verdict is
    written in full.

## Weakest steps and independent deductions

### 1. Constructing one block without exhausting the available points

I checked §§2–3 (lines 105–332) allowing the earlier blocks to be as
concentrated as the invariant permits. For $k\ge3$, set $q=3^k$ and take
$p$ to be the least power of two above $q$. Then $p/2<q$ by parity and
minimality, so $q<p<2q$.
Since $p<3q<4p$, the next $p$ is $dp$ for $d=2$ or $4$. The two sequences
are each nested by divisibility and every cross pair is coprime. At
$k=3$ we have $(p,q)=(32,27)$.

The ranges of blocks can overlap substantially. To test collisions, reduce
a candidate equality with an old block $j$ modulo $p_j$ on side $A$ and
$q_j$ on side $B$. All long progression terms vanish. For each pair of
shifts, precisely one residue of the new offset would allow the equality
modulo that modulus. Whole periods fit in the offset ranges. At most
$9\sum_{h\ge0}1/(32\cdot2^h)=9/16$ of the first range and
$4\sum_{h\ge0}1/(27\cdot3^h)=2/9$ of the second can be excluded.
The choices are separate. No condition across components is needed.
Within one block reduction modulo $p$ distinguishes the three shifts
$sq$ and reduction modulo $q$ distinguishes the two shifts $up$.
Then the progression index is unique. The least possible candidate is
at least $p^2$. Substituting the largest allowed indices gives upper
bounds $p^2+261pq+2q-1$ and $p^2+261pq+p-1$, both below $263p^2$.

On the other moduli, each old parent has at most $1567$ points.
Two unsafe children would need at least $2\cdot785=1570$. For each
fixed shift, the $261q$ choices of $X$ run through every residue of
$U+pX+sq$ modulo $q$ exactly $261$ times. Likewise the $261p$ choices
of $Y$ give $261$ per residue modulo $p$. Thus even if several stocks
fill the same child, their combined contribution is at most $783$ on
side $A$ or $522$ on side $B$. A safe child can go from $784$ to at most
$1567$. An unsafe child receives nothing. This proves the next invariant
for the whole prefix.

Division with remainder recovers $(x,t)$ from $X$ and $(y,t)$ from $Y$,
with $0\le t\le260$. The integer $y$ falls in exactly one group, indexed
by $\lfloor qy/p\rfloor$. Each half-open group interval has length
strictly between one and two, contains its left endpoint rounded up, and
contains at most two integers. The last interval excludes $p$.
Write $h=|Y_x|\in\{1,2\}$. The three $A$ shifts visit distinct children
modulo $3q$. For each $y$, the two $B$ shifts visit distinct children
modulo $dp$, including for $d=4$. Even if one child is unsafe in every
parent, the available counts are at least $2$ and $h$. The mandatory
counts are at most $1$ and $h$. Thus the larger mandatory count fits on
both sides. This includes the case of two mandatory $B$ points and only
two safe $A$ points, and permits an empty choice if both mandatory counts
vanish. Uniqueness prevents reuse across groups. This verifies both
preservation of every safe unshifted point and bijectivity within the
block. Starting with empty prefixes, one can always take the first valid
finite choices in lexicographic order. No future information is needed.

### 2. Exact coverage despite simultaneous exclusions

For lines 334–425, fix the already chosen offsets and an integer in the
closed interval $[16p^2,256p^2]$. Reducing $n-U-V$ modulo $q$ determines
$x$ in $[0,q)$ after multiplying by the inverse of $p$. Reduction modulo
$p$ determines $y$ in $[0,p)$ using the inverse of $q$. The remainder
after subtracting $px+qy$ is a multiple of $pq$ by coprimality. With
$S=U+V+px+qy$, the largest possible excess over $2p^2$ is
$(p-1)+(q-1)+p(q-1)+q(p-1)=2pq-2$. Hence
$$
 12<14p/q-2+2/(pq)\le R=(n-S)/(pq)\le254p/q<508.
$$
This suffices for the stated weaker range $12\le R\le507$. The possible
splits $R=t+(R-t)$ with both parts in $[0,260]$ form a consecutive
integer interval of size $\min(R,520-R)+1$. Even at the stated extremes
the sizes are 13 and 14. The two resulting progression indices are at
most $261q-1$ and $261p-1$, respectively. The sum is exactly $n$.

The child indices vary with $t$ by steps $p\bmod3$ and $-q\bmod d$,
both units. The parent classes stay fixed. Hence one forbidden residue
modulo each period is the worst possible loss. In a chosen window of
13 positions, at most $\lceil13/3\rceil+\lceil13/d\rceil\le12$ positions
are lost. The bound is per window. Both surviving summands are mandatory
in their own stocks. Their stock indices need not coincide, since
coverage uses the whole product $A_k\times B_k$.

Each interval contains an integer, so both selected blocks are nonempty
at every stage. Disjointness on each side gives two infinite positive
sets. At the largest jump $d=4$ the next left endpoint is exactly the
current right endpoint. At $d=2$ the intervals overlap further. As
$p_k\to\infty$, this covers every integer from $16\cdot32^2=16384$
onward.

### 3. Passing to the infinite unions and the sorted indices

For lines 427–498, I tried to accumulate a contribution from arbitrarily
many smaller blocks. A positive target with maximal block index $\ell$
lies between $p_\ell^2$ and $2\cdot263p_\ell^2$. Six possible indices
would force a ratio of squared scales at least $4^5=1024$ within a
factor of $526$. Thus at most five are possible. For one such index,
a current $A$ point restricts its earlier $B$ partner to one of three
residues modulo $p_\ell$. Each partner determines exactly one possible
first coordinate by subtraction. The entire earlier union supplies at
most $3K$ partners. Reversing the roles gives $2K$ modulo $q_\ell$.
Within the current block, solutions at fixed shifts differ by
$(\Delta X,\Delta Y)=(qz,-pz)$ for integral $z$. The span of $X$ is
$261q-1$, so at most $261$ solutions fit. There are six shift pairs.
These cases exhaust ordered pairs, even when $A$ intersects $B$. The
bound is $5(4701+3134+1566)=47005$. For $n\le0$ there are no pairs.

For lines 500–541, cancellation of $pqt$ leaves
$\alpha-\beta+(px-qy)+sq-up$. The four terms have absolute values
bounded by $p-1,p-1,2q,p$, respectively. This gives the asserted
$5p$ bound for any within-group matching. Both endpoints are at least
$p^2$, so the same estimate holds with $5$ times either endpoint's
square root. The disjoint unions of the bijections define a bijection
in both directions. If $a_i>b_i+5\sqrt{b_i}$, all first $i$ points of
$B$ have distinct inverse images strictly below $a_i$, impossible.
Likewise $b_i>a_i+5\sqrt{a_i}$ is impossible using images. When
$b_i\ge a_i$ the latter bound implies $b_i-a_i\le5\sqrt{b_i}$.
This rank estimate holds even if matched pairs cross in the ordering.
Finally $b_i\ge i$ gives $|a_i/b_i-1|\le5/\sqrt i\to0$. Since for
each positive $n$ there are at most $n-1$ possible first coordinates,
unboundedness could only occur along targets tending to infinity.
The uniform bound precludes it and disproves the implication.

## Strongest attack

I allowed each of the two relevant parents to place its one unsafe child
adversarially after the target was fixed. I also allowed selection to
discard every nonmandatory point whenever possible. An obstruction would
have to remove every feasible split or make a surviving unshifted pair
incompatible with matching. Independently of the count over 13 positions,
in any $3d$ consecutive splits, two equal residue pairs modulo $3$ and $d$
would differ by a multiple of $3d$, impossible for distinct positions.
Thus every residue pair occurs. Even for $d=2$ at least two pairs survive
in a full period, and for $d=4$ at least six survive. Both periods fit
in the shortest stated window. Each surviving coordinate must be retained
by the capacity argument in step 1, including when only the other side
of its group has spare points. This attack fails even with the extra
freedom given to the exclusions.

## Premises and limits

No native claim, standing row, pending promotion, batch ordering or
conditional mathematical premise is required. I checked the proof and
the consequence for such uses. The citation of related constructions
at lines 97–103 imports no result. The elementary congruences, finite
cardinalities and order arguments above suffice. The external theorem
used by the extracted claim is Theorem 1.1 of the supplied November
edition, **proof verified** for the full scope restated above. It has no
input hypotheses and applies directly to the formulation in the
extraction. The historical and problem-site references and the cited
research notes are unread beyond their descriptions here. I make no
claim about historical priority, site wording beyond the extraction,
or the contents of any other edition.

Section 7 is outside the verdict. As a contextual check, cofinite $B$
would put the complements of any fixed 47006 distinct $A$ points in
$B$ for one sufficiently large common target, a contradiction. Both
sets omit zero. One can fill all $m$ omissions of $A$ in $[0,16384)$
and add $m$ missing elements to $B$ including zero. They supply $n+0$
for $0\le n<16384$, add at most $2m$ pairs per target and shift both listings
by $m$ eventually. The ratio there is a tail limit, since both first
entries are zero. The positive-integer theorem needs no such convention.

## Verdict and grading

**refutation-failed** for the supplied proof of Theorem 1.1, all three
quantitative conclusions together and the negative answer to the precise
extracted Problem 1145. I found no unsupported essential step. This is
a review of the written mathematics only. Grading of the report and
independence remains with a distinct grader.
