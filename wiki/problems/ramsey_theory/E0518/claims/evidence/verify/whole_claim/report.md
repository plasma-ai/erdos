---
name: problems/ramsey_theory/E0518/claims/evidence/verify/whole_claim/report
title: "Problem 518 · Independent review of the written argument"
desc: |
  The review of 22 December 2026 returned refutation-failed for Theorem
  1.5. It gives direct proofs for the two uses affected by source errors.
created: 2026-12-22T03:50:42Z
updated: 2026-12-22T03:50:42Z
---

# Problem 518 · Independent review of the written argument

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), charged to refute the
whole claim or find an unsupported essential deduction. The freeze is
2026-12-22 03:38:26 UTC. I examined it on 2026-12-22, including the source and
proof checks at 03:39–03:44 UTC. The subject is the all-order bound with
intersecting paths and singletons, including its identification with the
problem.

**Frozen subject.** The repository locators below identify the supplied
excerpts. All library paths in this report are relative to
`library/ramsey_theory/`.

- `wiki/problems/ramsey_theory/E0518/_index.md`, Statement and Formulation,
  lines 26–43, and
  `wiki/problems/ramsey_theory/E0518/claims/2026_07_24_chen_chen.md`, lines
  32–39 and 42–50.
- `chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/_index.md`,
  lines 62–72, and its `theorem_1_5.md`, lines 17–23, 43–49 and 53–59. The
  proof is Chen and Chen, *On monochromatic path covers conjecture of
  Erdős–Gyárfás*, arXiv:2607.21915v1, 24 July 2026, Theorem 1.5 and
  conventions on p. 2, §2 on pp. 2–3 and §3 on pp. 3–13. Page, equation, Claim
  and Lemma numbers below refer to that version unless qualified.
- The source cards and exact extracts for all five external lemmas are
  identified under Premises. The independent derivations are in this report.
  No code or computational inputs support the verdict.

**Isolation.** I received a fresh assignment with no role in constructing the
argument, no previous work based on it and no other review or grading context.
I read the entire permitted frozen set of `docs/verification.md`, the frozen
extracts (including the original TeX passages and premise extracts), all 14
pages of Chen and Chen's arXiv v1 PDF as layout-preserving text, and the six
scan extracts named below. I used the supplied text unchanged. I did not
consult the working tree, live links, outside sources or standing records. No
private advocacy, prior verdict, excluded communication or search result
reached me. I rely on the supplied freeze identification for provenance. The
source versions and printed locators identify the mathematics independently.

## Restatement

For each integer $n\ge1$ and each assignment of red or blue to every edge of
the simple complete graph on $n$ vertices, one can choose **one** of the
colors and at most $\lfloor\sqrt n\rfloor$ simple paths of that color whose
union of vertex sets is the whole graph. Edges outside the paths are
unrestricted. Different paths may share vertices. A vertex alone counts as a
path in either color. The color may depend on the coloring.

This is precisely the upper bound in the frozen Formulation. In Erdős–Gyárfás,
p. 10, Problem 2 changes the constant in Corollary 2, which says “no more
than” and whose proof uses single vertices. An integer upper bound by
$\sqrt n$ is the floor even at nonsquares. Theorem 1.5 has that quantifier and
those conventions. No optimality, disjointness, prescribed color or threshold
on $n$ is required.

## Checklist

1. **Quantifiers and scope — sustained.** Minimality is over all positive
   orders, including $1$. The square remainder runs from $0$ through $2c$. The
   exhaustive integer splits and the small orders are checked below. No
   exception, density argument or limiting quantifier occurs.
2. **Circularity — absent.** Equation (1) is used on a strictly smaller
   nonempty induced complete graph only. Empty complements are handled
   directly. Existence of the two paths used in Lemma 3.1 is a hypothesis
   there. Later uses supply them. Theorem 1.4 plays no role.
3. **Model and convention changes — sustained.** Cross-edge paths are actual
   paths of the original color. The hypergraph records sufficient witnesses,
   with no converse needed. Reuse is between paths only. No relaxation,
   averaged system or unproved equivalence of model classes is used.
4. **Finite and statistical overreach — absent.** The three small values of
   $c$ exhaust the complement of a symbolic argument for $c\ge4$. No heuristic
   averaging, sampling or independence assumption occurs.
5. **Uniformity — sustained.** Every estimate is exact at the specified finite
   parameters. The polynomial lower bounds used for $c\ge4$ are nonnegative at
   $4$ and nondecreasing thereafter. No limit or interchange is invoked.
6. **Extrema — sustained.** Singletons make each cover minimum attainable, and
   the coloring set, paths and subsequent nonempty vertex sets are finite. The
   comparison is in numbers of paths. There is no assertion that the bound is
   attained for every order.
7. **Consequences and composition — sustained for the target.** The
   constructions below check vertex inventories, overlap, inequalities and the
   cited conclusions. Two defects in ancillary source material are isolated
   below with direct checks of the needed results. Neither defective assertion
   is required.
8. **Computation — inapplicable.** All counts are proved symbolically or by
   exact case splits. There are no numerical enclosures, caps, empirical
   checks, test harnesses or exit codes.
9. **Reproduction — inapplicable.** No claim depends on generated data,
   commands, cached results or gates. The mathematical witnesses are given
   here.
10. **Source and verdict fidelity — sustained within the supplied editions.**
    I checked the quoted statement, conventions, end of §3, references and
    uses against the print and the supplied source excerpts. The distinction
    between the source statement and proof of the blue bound matters below. No
    earlier ruling was supplied for quotation checking. The verdict is spelled
    out in full. Comparison with the journal text of reference [10] is outside
    the supplied material.

## Weakest steps

### 1. How the intersection obstruction becomes a path construction

On pp. 3–5 set $c=\lfloor\sqrt n\rfloor$ and $r=n-c^2$. For two opposite-color
paths sharing at least $r+1$ vertices, deleting their intersection leaves at
most $c^2-1$ vertices. If none remain, a path already spans. Otherwise (1)
supplies at most $c-1$ paths, and the original path in their color restores
the deleted set even if it also meets the remaining cover. This proves Lemma
3.1, including $r=0$.

Take a globally longest monochromatic path $Q=v_1\ldots v_\ell$, choosing one
that closes in its own color if possible, then name its color blue. Write
$X=V(Q)$, $Y=V(G)\setminus X$ and $w=|Y|$. Adding singletons gives $w\ge c$ in
a counterexample. Lemma 2.2 gives $\ell>2n/3$, so $\ell>2w$ and in particular
$\ell\ge3$. If $Q$ closes, a blue cross edge extends it by starting outside
and traversing the cycle from the incident vertex. With only red cross edges,
divide $X$ into groups of size $w+1$ except possibly the last. The first full
group exists and alternates with all of $Y$. The others use the necessary
subsets of $Y$ again. The number of groups is at most $c$ because

$$
c(w+1)-|X|=(c+1)(w-c)+2c-r\ge0.
$$

This also excludes $Y_1=\varnothing$, where $Y_1$ comprises vertices of $Y$
with a blue neighbor on $Q$. In the noncut case $w<\lceil\ell/2\rceil$ gives
the strict branch of Lemma 2.1. Its red path meets $Q$ at least $w+2$ times,
so $w\le r-2$. For $Y_0=Y\setminus Y_1$ and $a_i=|Y_i|$, Lemma 2.5 forces
$a_0+\lceil a_1/2\rceil=\lceil(w+a_0)/2\rceil\ge c$, giving
$a_0\ge2c-1-w\ge1$. These are all bounds of Lemma 3.2.

For $y\in Y_1$, let $I(y)$ index its blue neighbors on $Q$. An endpoint
neighbor would extend $Q$ and consecutive neighbors would allow insertion. For
$i<j$ in $I(y)$ a blue edge between the predecessors gives disjoint blocks of
indices
$[1,i-1],[j-1,\ldots,i],y,[j,\ell]$
in that order, the middle block reversed. A blue edge from $v_{i-1}$ to
$v_\ell$ gives the prefix followed by the reversed suffix and $y$. Both
contain all $X$ and one more vertex. Thus $S_y$, the predecessors together
with $v_\ell$, is a red clique of size $\sigma+1$ for $\sigma=|I(y)|$. Lemma
3.1 gives $\sigma\le r-1$. At equality at least $c^2-w\ge(c-1)^2+1$ vertices
of $X$ remain outside it. Appending one through a vertex of $Y_0$ violates
Lemma 3.1. Hence $1\le\mu=\max_{Y_1}|I(y)|\le r-2$.

For Lemma 3.4 (p. 6), put $a=r-\sigma\ge2$ and $W=X\setminus S_y$. End a red
ordering of $S_y$ at $v_\ell$, which sees every vertex of $Y$ in red. Append
distinct $Y$ vertices alternating with distinct vertices of $W$, using $a$ of
each, starting in $Y$. This meets $Q$ in exactly $\sigma+1+a=r+1$ vertices.
The vertex $y$ itself is allowed among the chosen $Y$ vertices because it is
outside $S_y$. For greedy selection, a set of size at least $j$ at step $j$
suffices since only $j-1$ vertices have been used. In particular, $a-1$
common-neighbor sets of size at least $a-1$, followed by one set of size at
least $a$, suffice even with complete overlap.

### 2. Residual capacity and the two large-case uses

In Lemma 3.5 (pp. 6–7) a red path can take up to $a_0+1$ vertices of
$D\subseteq X$ via $Y_0$. This covers $d=|D|$ within $h\ge1$ paths when
$p=d-h(a_0+1)\le0$, including empty $D$. For $0<p\le h$ and $2p\le d-\mu$, one
fixed $z\in Y_1$ sees $2p$ distinct red neighbors in $D$. Place a pair around
$z$ on each of $p$ paths. The remaining slots total $pa_0+(h-p)(a_0+1)=d-2p$
and all use universal connectors in $Y_0$.

For (iii), split $p$ into $q=\min(p,h)$ positive list sizes bounded by $a_1$,
possible exactly because $q\le p\le qa_1$. Use distinct $Y_1$ vertices within
each list. The $p-q$ gaps between consecutive vertices have at least
$d-2\mu\ge p-q$ choices each in $D$. Fill them first. The $2q$ end slots each
have at least $d-\mu\ge p+q$ choices, so even the last has a new vertex. A
list of length one needs two distinct ends and no gap. Extending all $q$ paths
by $a_0$ more vertices of $D$ each through $Y_0$ leaves exactly $(h-q)(a_0+1)$
vertices for the other paths. Reusing connectors between lists or with the
original covering path cannot cause a repetition within one path.

For $c\ge4$ write $h=c-1$. In both applications a first path covers $Y$ and
leaves $D$. For $0<p\le h$ the margin $d-\mu-2p$ is at least $ha_0-\mu$. For
$p>h$ the three margins in (iii), in order, are

$$
h(w+1)-d,\qquad h(a_0+2)-2\mu,\qquad ha_0-\mu.
$$

- Claim 1 (pp. 7–8). The integer $t=1+\lceil a_1/2\rceil+a_0-c$ is positive.
  If $t\ge2$, then $w+a_0\ge2c+1$, so $a_0\ge3$ and $w\ge c+1$. The degree
  margin $|X|-w-2\mu\ge c^2-3r+8\ge(c-2)(c-4)$ allows equality in Lemma 2.3.
  Its path leaves $d=c^2+r-2w\le c^2-2$. The first margin is at least $c$ and
  the last two are each at least $h(a_0-2)$ because $\mu\le2h$. Thus all $p$
  lead to covers, forcing $t=1$ and (3).
- Subcase 1 (pp. 8–9). For $2\mu\le r$ take $z$ attaining $\mu$ and $a=r-\mu$.
  In $W=X\setminus S_z$ each single red neighborhood exceeds $a$ by at least
  $c^2-3c+1$ and a pair's common neighborhood exceeds $a-1$ by at least
  $c^2-4c+2$, by subtracting at most $\mu$ and $2\mu$ respectively from $|W|$.
  If $a\le w$, Lemma 3.4 applies. Otherwise $\mu\le r-w-1$, so
  $a_0-\mu\ge2c-r\ge0$. For all $w$ vertices of $Y$ in any order, choose $w-1$
  internal connectors from sets of size at least $w$, then two distinct ends
  from sets of size at least $w+2$. This leaves $d=c^2+r-2w-1\le c^2-1$. The
  first margin is at least $(c-1)(c+1)-(c^2-1)=0$. The other two are
  nonnegative by $a_0\ge\mu$ and $h\ge3$. With $p\le0$ already covered, there
  is no uncovered parameter range.

### 3. High vertices and the last possible triples

Call $s\in Y_1$ high when $2\mu_s=2|I(s)|\ge r+1$. For $2\mu\ge r+1$ at least
one exists. On p. 9 an ordered witness $u,x,y$ for a triple of distinct
vertices of $Y_1$ has $\alpha\in I(u)$, $\beta,\gamma\in I(x)$ and
$\delta\in I(y)$ with $\alpha\le\beta<\gamma\le\delta$. Its blue path goes
from $u$ to $x$ and then to $y$ through two disjoint intervals
$[\alpha,\beta]$ and $[\gamma,\delta]$ of $Q$. Either may be a singleton and
$\beta<\gamma$ prevents a repeated vertex. The three outside vertices are
distinct. A pair with a common neighbor just uses that one neighbor. Retain
$Q$ and $a_0$ singletons. For odd $a_1$ one triple plus pairs costs
$1+(a_1-3)/2$ more paths. For even $a_1$ two disjoint triples plus pairs cost
$2+(a_1-6)/2$. Each saves exactly one from $\lceil a_1/2\rceil$, a
contradiction by (3). Thus (6) and (7) hold even though the paths witnessing
different triples might meet on $Q$.

I check the interval estimate of Claim 2 separately under Strongest attack.
Its right side for any high $s$ satisfies
$r-\mu_s\le\lfloor(r-1)/2\rfloor\le c-1$. For $a_1=1$, $a_0=c-1$. For
$a_1\ge2$, (3) gives $w=c+\lfloor a_1/2\rfloor$, so $w-2\ge c-1$. In either
case Claim 2 forbids $Y_1$ itself being triple-free. Consequently $a_1$ is
even and at least four.

In Claim 3 (p. 11), if a triple $T$ held every high vertex, choose any high
$s'\in T$ and put $a'=r-|I(s')|$. The $w-3=c+a_1/2-3\ge c-1$ remaining
vertices of $Y$ have blue degrees into $X$ at most $\eta=\lfloor r/2\rfloor$.
In $X\setminus S_{s'}$ the single and pair margins over $a'$ and $a'-1$ are at
least $c^2-w-\eta-1$ and $c^2-w-2\eta$, respectively. Both are nonnegative by
$w\le2c-2$ and $\eta\le c$. Lemma 3.4 now contradicts this possibility.

For any triple $T$, the remainder $Y'=Y_1\setminus T$ is triple-free by (7)
and contains a high vertex by Claim 3. Maximize $\mu_s=|I(s)|$ on this
remainder. For $a_1\ge8$, $a_0+|Y'|-2=c+a_1/2-5\ge c-1$, contradicting Claim
2. Thus $a_1=2\lambda$ with $\lambda=2,3$. Put $b=r-\mu_s$, so $b\le c-1$,
$a_0=c-\lambda$ and $w=c+\lambda$. If $a_0\ge b$, universal vertices suffice
as $|W|-b=c^2-c-\lambda-1\ge0$ for $W=X\setminus S_s$. Otherwise take all
$Y_0$ and $b-a_0\le\lambda-1\le2\lambda-3=|Y'|$ vertices of $Y'$. Even two can
be separated by the available $a_0\ge1$ universal vertices. Thus each pair and
the last vertex lose at most $\mu_s$ choices, and
$|W|-\mu_s-b\ge c^2-3c-\lambda+1\ge0$. Only vertices from the remainder need
its local maximum. This checks the final greedy step on pp. 11–12.

## Strongest attack

I tried to defeat Claim 2 (pp. 9–10) by letting a single vertex witness both
sides of a forbidden triple, then pushing the resulting interval against an
endpoint of $Q$. Losing one more available connector would matter at
$2\mu_s=r+1$.

Write $m=\mu_s$ and $0=k_0<k_1<\cdots<k_m<k_{m+1}=\ell+1$, using $I(s)$
between the two sentinels. In the triple-free set $Y'\subseteq Y_1$ containing
the high vertex $s$, let $M_i$ consist of those $y\ne s$ with
$\min I(y)\le k_i$ and $N_j$ of those $y\ne s$ with $\max I(y)\ge k_j$. For
$1\le i<j\le m$, distinct members on opposite sides give a triple through $s$.
A single common member would not. Choose the last $e\le m-1$ with $|M_e|\le1$,
possible from $M_0=\varnothing$. If $e<m-1$, at least two members of $M_{e+1}$
force $N_{e+2}$ empty because one would differ from any right witness. For
$e=m-1$ the right sentinel already forces emptiness.

After removing $s$ and $M_e$, the set $J$ has size at least $\max(|Y'|-2,0)$.
All its blue neighbor indices lie strictly between $k_e$ and $k_{e+2}$. If $J$
is empty, all of $F=W=X\setminus S_s$ is usable against $Y_0$, and
$|W|-(r-m)=c^2-w-1\ge(c-1)^2$. Otherwise represent the clique by the indices
$k_i-1$ for $1\le i\le m+1$, including $\ell$. Every gap, including the two
boundary gaps, is at least two. Exactly the two predecessors indexed by
$i=e+1,e+2$ fall in the open interval. This remains true when $e=0$ or
$e=m-1$. Deleting the interval and clique therefore leaves

$$
|F|=\ell-(m+1)-(k_{e+2}-k_e-1)+2
\ge\ell-m+2-\bigl(\ell+1-2(m-1)\bigr)=m-1.
$$

Here the other $m-1$ gaps were each charged two. Even at the tight high
threshold this is at least $r-m$. All cross edges from $J\cup Y_0$ into $F$
are red. If $a_0+\max(|Y'|-2,0)\ge r-m$, taking $r-m$ vertices on each side
gives Lemma 3.4. This proves the strict inequality in Claim 2.

## Remaining orders

Equations (9)–(10), pp. 12–13, imply $c+2\le r\le2c$, excluding $c=1$.
Directly, $K_1$ has a singleton cover, $K_2$ an edge and $K_3$ two incident
edges of one color.

- For $c=2$, only $r=4,w=2,a_0=a_1=1$ remain, with $|X|=6$. For the unique
  $z\in Y_1$, $\mu=2$ leaves three vertices of $W$, at least one red to $z$.
  Use it before the universal $y_0$ and a different one after. For $\mu=1$,
  choose $x_1$ red to $z$ and any different $x_2\in X$. At least three
  vertices of $W$ are red to $z$, so a new $x_0$ exists for $x_0zx_1y_0x_2$.
  The three remaining vertices of $X$ have $h=p=1$, $d-\mu=2$, exactly enough
  for Lemma 3.5(ii).
- For $c=3$, possible $(w,r)$ are $(3,5),(3,6),(4,6)$. At $w=3$, $a_0=2$ and
  $a_1=1$. The application of Lemma 2.4 is checked directly below. At $w=4$,
  $|X|=11$ and $|W|=10-\mu$ for a maximizing $z$. When $\mu=4$, the order
  $z,y_0$ in $Y$ has at least two choices for its connector and six candidates
  for its end before excluding the chosen connector. When $\mu=3$, insert any
  third vertex of $Y$ between them. The successive choice sets have sizes at
  least $1,4,7$. Both orders meet Lemma 3.4. When $\mu\le2$, degree at least
  $9>15/2$ permits Lemma 2.3. The eight-vertex path has a $Y$ end with at
  least five unused red neighbors in $X$. Prepending one leaves $d=6$ and
  $h=2$. Then $p=4-2a_0$ is nonpositive or $2$, and in the latter case
  $d-\mu\ge4$. Lemma 3.5(i) or (ii) finishes the cover.

## Premises

I found no native L-claim dependency in the statement, constructions or
conclusions. No live standing, pending promotion, batch order or conditional
antecedent is needed. The external mathematical uses are the following five.
The six uses of the last three count Lemma 2.3 on pp. 7 and 13, Lemma 2.4 on
pp. 12–13 once, and Lemma 2.5 on pp. 5, 7 and 9, including repeated use of the
same bound on $Q$.

### Lemma 2.1

Erdős and Gyárfás, *Vertex covering with monochromatic paths*, Math. Pannon. 6
(1995), 7–10, `erdos_1995_vertex_covering_monochromatic_paths/_index.md`. I
read the three scan extracts on pp. 8–10. The cut definition and first branch
of the Lemma on p. 8, with colors exchanged, give a red path through $B$ and
$|B|+2$ vertices of a longest blue path on $A$ when the coloring is noncut,
$A\cap B=\varnothing$ and $|B|<\lceil|A|/2\rceil$. I checked the statement and
inspected the proof on pp. 8–9 for the strict branch. The even equality branch
is unused.

**Boundary defect.** With singletons and no loops, the unrestricted wording of
Chen and Chen's Lemma 2.1 admits $n=1$, $A=V(K_1)$, $B=\varnothing$. It is
noncut and $0<1$, yet $A$ cannot supply two vertices. On p. 4 the invocation
has $B=Y$, $w\ge c\ge1$ and $\ell\ge2w+1$. The defect cannot occur there.

**Independent check in the consumed range.** The printed argument names a
second alternating path without repeating the opposite-endpoint condition. I
checked that both paths can be chosen balanced. Write $B$ of size $u\ge1$
outside $Q$, $\ell\ge2u+1$. By maximality both endpoints see all $B$ in red,
and by the noncut assumption their joining edge is red. Each vertex of $B$
sees at least one red neighbor in every consecutive pair of internal vertices
of $Q$. Otherwise insert it into $Q$.

When $\ell=2u+1$, some red edge joins $B$ to an even-indexed vertex. Otherwise
every vertex of $B$ sees every even index in blue, hence all odd indices in
red by the insertion test. Alternating the odd indices with $B$ and closing by
the endpoint edge makes a red cycle of order $\ell$, a cut. Choose a longest
red alternating path between the internal vertices and $B$ with ends on
opposite sides, requiring such an even-indexed edge in this tight case. It
exists, since for $\ell\ge2u+2$ an internal consecutive pair exists. If $B$
remains uncovered, choose a longest disjoint second path with opposite-side
ends.

Indeed, whenever the paths so far cover fewer than $u$ vertices of $B$, they
use at most $u-1$ internal vertices. The unused interior contains a
consecutive pair. For $\ell-2\ge2u$ this follows by taking $u$ disjoint pairs.
At $\ell-2=2u-1$ the only way to leave at least $u$ nonconsecutive interior
vertices is to leave every even index, precluded by the first path. Hence the
second path can start if needed. If a vertex of $B$ still remains, it and the
two $B$ ends each see red into such a pair. Two share a red neighbor. An end
and the uncovered vertex extend that path by two vertices. If the two ends
share it, the first path could have used that neighbor and the second end
before choosing the second path. Both alternatives contradict maximality. Join
the two $B$ ends through $v_1v_\ell$, or append $v_1v_\ell$ if only one path
is needed. The count is exactly $u+2$ in $X$.

### Lemma 2.2

Gerencsér and Gyárfás, *On Ramsey-type problems*, Ann. Univ. Sci. Budapest.
Eötvös Sect. Math. 10 (1967), 167–170,
`gerencser_1967_ramsey_type_problems/_index.md` and `theorem_1.md` lines 17–33
there. I checked the three scan extracts on pp. 167–168, conventions and
Theorem 1, (1). The source proof was not supplied. For $k\ge l\ge1$, the least
order forcing a $k$-edge path in a graph or an $l$-edge path in its complement
is $k+\lfloor(l+1)/2\rfloor$. Take the red graph and blue complement. For
$n=3p,3p+1,3p+2$ with $n\ge2$, $k=l=\lfloor2n/3\rfloor$ gives thresholds
$3p,3p,3p+2$ respectively. This supplies $k+1$ vertices, as also stated in
Erdős–Gyárfás (1995), Corollary 1 on p. 9. The singleton handles $n=1$.

The diagonal lower bound on path order also follows directly from the
preceding construction. If $\ell\le2n/3$, there are at least
$\lceil\ell/2\rceil$ outside vertices. Orders $n\le3$ are immediate, and for
larger $n$ a triangle gives $\ell\ge3$. In the cut case the red cross edges
give a longer alternating path. Otherwise take $u=\lceil\ell/2\rceil-1$
outside vertices. The constructed path has $2u+2$ vertices, already longer for
odd $\ell$. For even $\ell$ insert a spare outside vertex into its red edge
$v_1v_\ell$. This checks the needed consequence independently of the
uninspected general theorem proof.

### Lemmas 2.3–2.5

Pokrovskiy, Versteegen and Williams, *A proof of a conjecture of Erdős and
Gyárfás on monochromatic path covers*, arXiv:2409.03623v2, 7 October 2025,
`pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/_index.md`.
I read the supplied `exact.tex` excerpts, lines 54, 56, 113–115, 127–136,
151–173, 177 and 255–270. The p. 2 conventions permit overlap and singletons.
Reference [10] on Chen and Chen p. 14 names J. Combin. Theory Ser. B 176
(2026), 551–560. My checks of numbering and proof concern arXiv v2 only.

**Lemma 2.3 from their Lemma 2.2, pp. 2–3.** Proof verified for the nonempty
$Y$ used here. In a bipartite graph with parts $X,Y$, minimum degree on $Y$ at
least $(|X|+|Y|)/2$ gives a path of order $2|Y|$. Start with an edge. Each new
$Y$ vertex and the current $Y$ end have at least $|Y|$ common neighbors in
$X$, more than the number used so far. Extend by an unused one and the new
vertex. Both applications have the degree bounds checked above and use only
red cross edges. No convention on zero-vertex paths is needed.

**Lemma 2.4 from their Lemma 2.4, pp. 3–4.** Statement checked, proof
inspected with the counting defect below, and the specialization proved
directly. With $X_0,Y_0$ universal to the opposite part and $X_1,Y_1$ their
respective complements, the hypotheses are $Y_0\ne\varnothing$, $|X|>|Y|$ and
either $X_1=Y_1=\varnothing$ or $|X_0|/|Y_1|>2|X_1|/|Y_0|$. The conclusion is
a cover by at most $\lceil|X|/(|Y|+1)\rceil$ paths.

On pp. 12–13 the red cross graph has $|Y_0|=2$, $|Y_1|=1$, $|X|=11$ or $12$,
$|X_1|=\mu\le4$. Thus $|X_0|\ge7>|X_1|$ gives the strict ratio and the ceiling
equals three. Directly, the unique $z\in Y_1$ has at least seven red
neighbors. Choose six, two for each of three groups, and distribute the
remaining vertices of $X$ to make group sizes $4,4,3$ or $4,4,4$. Put $z$
between the designated pair in each group, then alternate the other vertices
with distinct members of $Y_0$. The full groups cover all of $Y$. This proves
the complete interface needed here.

In the source's final induction branch (arXiv v2, p. 4, `exact.tex` line 172),
a path $Q'$ of length $2s$ for $s=|X_1'|$ uses $2s+1$ vertices. The displayed
remaining part sizes together remove only $2s$. This case is reachable. Take
initial part counts $(|X_0|,|X_1|,|Y_0|,|Y_1|)=(3,4,3,1)$, omitting exactly
$X_1\times Y_1$. Then $7>4$ and $3>8/3$. The first path removes two $X_0$ and
three $X_1$, leaving $|X'|=2$, $s=1$ when $Y$ is reused. A two-edge path
through the remaining $X_1$ between two universal $Y$ vertices leaves two $Y$
vertices, whereas the text gives three. Taking a path on $2s$ vertices
instead, alternating $X_1'$ with $s$ vertices of $Y_0'$ and ending in $Y_0'$,
gives the stated counts and can connect to an $X_0'$ end. The target uses only
the direct three-group case above.

**Lemma 2.5 from their Lemma 3.3, p. 6, notation p. 4.** Proof verified for
the blue construction. For any blue $P$, let $Y$ be its complement and $Y_0$
those with no blue neighbor on $P$. Their display bounds the minimum over
either common color by $1+\lceil|Y\setminus Y_0|/2\rceil+|Y_0|$, strictly
below $2+(|Y|+|Y_0|)/2$. The minimum alone would not guarantee blue. Their
proof constructs blue paths by pairing the remaining vertices through subpaths
of $P$, with a two-edge path for equal attachment points and a singleton for
an odd leftover. Including $P$ and singletons for $Y_0$ gives the claimed
color and count. The strict inequality follows from
$\lceil j/2\rceil-j/2\le1/2$. This checks every use with $P=Q$.

## Verdict and limitations

**refutation-failed** for the frozen all-order statement and the written proof
of Theorem 1.5. The contradiction covers each possible minimal order and gives
the full affirmative answer to Problem 518 under its stated conventions. The
unrestricted one-vertex reading of Lemma 2.1 and the auxiliary path-length
count in the supplied arXiv proof of the bipartite cover lemma are defective.
Neither affects a required inference. The checks above establish the exact
specializations independently. I make no claim of full proof coverage for the
external papers, edition identity for [10], formal verification, or coverage
of any later edit. Grading and standing are separate decisions.
