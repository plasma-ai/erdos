---
name: problems/extremal_graph_theory/E0816/claims/evidence/verify/whole_claim/report
title: "Problem 816 · Review of the written proof of Theorem 1.3"
desc: |
  Review for Problem 816. The written proof with local corrections gives the
  unique extremal graph for every n at least 2.
created: 2026-12-22T03:56:45Z
updated: 2026-12-22T03:56:45Z
---

# Problem 816 · Review of the written proof of Theorem 1.3

***

## Subject and independence

The independent mathematical reviewer (GPT-6) examined the frozen subject
on 2026-12-22 UTC. The freeze time was 2026-12-22 03:43:20 UTC.
The charge was to refute the entire odd-order claim, including uniqueness
and its consequence for the modified question. I had a fresh context,
took no part in constructing the argument, and had no prior work relying
on it. I read only the supplied frozen extraction and its review rules.
No prior assessment, private rationale, other reviewer, outside search
or substantive communication informed this review. I made no changes to
the inputs. The derivations and test graphs below are the independent
evidence. No computation, code or other input is needed.

The following paths identify the frozen material. I read the supplied
statement, formulation, claim and premise extracts, and checked the proof
against the primary texts.

- `wiki/problems/extremal_graph_theory/E0816/_index.md`, lines 25–31 and
  the supplied part of 62–73, and
  `wiki/problems/extremal_graph_theory/E0816/claims/2025_05_01_liu_zeng.md`,
  Claim, lines 31–37 as supplied.
- `library/extremal_graph_theory/liu_2025_complement_erdos_hajnal_problem_paths_equal_degree/theorem_1_3.md`,
  lines 17–26, and the Theorem 1.3 and §2 extracts in
  the supplied transcription, lines 23, 43–51, 167–169 and 189–191.
  The primary source is
  [Liu and Zeng's print](https://arxiv.org/pdf/2505.00523v2)
  (Liu and Zeng, arXiv:2505.00523v2, 4 August 2025, abbreviated LZ).
  I checked Problem 1.1 and Theorem 1.3 on p. 1, the notation on p. 2
  and the complete §2 proof through the top of p. 6.
- `wiki/problems/extremal_graph_theory/E0816/claims/2025_03_25_chen_ma.md`,
  Claim extract, and the premise extracts in
  `library/extremal_graph_theory/chen_2025_problem_erdos_hajnal_paths_equal_degree/theorem_2.md` and
  the supplied transcription, lines 39, 45–49, 61 and 67.
  The primary source is
  [Chen and Ma's print](https://arxiv.org/pdf/2503.19569v1)
  (Chen and Ma, arXiv:2503.19569v1, 25 March 2025, abbreviated CM).
  I checked pp. 2–7 through the end of Lemma 5. The dependency review
  below gives the exact scope.

The review concerns finite simple undirected graphs of order $2n+1$ with
$n\ge2$ integral and at least $n^2+n$ edges. Degrees are in the whole
graph. A three-edge path uses four distinct vertices and may have chords.
I did not assess the even-order results, subsequent parts of either paper,
formalizations or other assessments. I check the consequence attributed in
the extract to the concluding remarks directly from Theorem 1.3. I make no
separate finding about the text of those remarks.

## Restatement

For each such $n$, a graph meeting the order and edge bound avoids every
three-edge path between distinct equal-degree vertices if and only if it is
isomorphic to $K_{n,n+1}$. Thus every graph of this order with at least
$n^2+n+1$ edges has the required path, in particular every graph with
exactly that many edges. This answers the modified question. The wording
without the restriction $n\ge2$ fails for $n=1$, since $K_3$ has three
edges and too few vertices for a path.

## Checklist

1. **Quantifiers and scope.** All integers $n\ge2$ are covered. LZ
   Lemma 2.2 works down to 2. The CM argument extends down to 5 with the
   endpoint check below. LZ handle 2, 3 and 4 separately. There is no
   density exception, asymptotic quantifier or limiting assertion.
2. **Circularity.** None. The contradiction in CM Lemma 5 assumes the
   negation of its disjunction. It uses neither CM Theorem 2 nor the
   desired classification. There is no induction or termination issue.
3. **Model and convention changes.** All paths used have distinct
   vertices. Counts of missing edges between sets use disjoint sets.
   CM's relaxed degree sequences furnish upper bounds by inclusion of
   each actual sequence. Realizability of the maximizers is unnecessary.
   There is no transfer from an averaged system or axiom classification.
4. **Finite and statistical overreach.** None. The degree average is an
   exact handshaking bound. Small cases are separate deductions. No
   sampling, independence assumption or statistical inference occurs.
5. **Uniformity.** The quadratic estimates below hold over the indicated
   integer ranges. CM's comparison after (16) needs separate care at 5.
   No exchange of limits or infinite sums occurs.
6. **Extremal conclusions.** The edge maximum among avoiding graphs is
   $n(n+1)$, attained uniquely up to isomorphism. The family is finite
   on a fixed labeled vertex set. In $K_{n,n+1}$ the degrees on the two
   sides are $n+1$ and $n$. Odd paths end on opposite sides, proving
   avoidance and attainment in the claimed units.
7. **Consequences and composition.** The identification of the extremizer
   excludes *every* larger edge count. Specialization to equality needs
   no edge deletion. Deletion would be unsafe. For instance $P_4$ with
   an isolated vertex has the desired path and can be extended to
   $K_{2,3}$ by keeping the alternating sides and placing the isolate on
   the larger side. The premise and equality checks below account for
   all hypotheses actually used.
8. **Computation.** Inapplicable. The proof uses finite sums and exact
   inequalities. There are no numerical enclosures, caps or test
   harnesses requiring a failure input or exit status.
9. **Reproduction.** Inapplicable. No rerun, coverage count, generator
   or cache is evidence for this verdict.
10. **Source and verdict fidelity.** Theorem 1.3 matches the claim.
    CM's printed range is $n\ge600$. The extension is a deduction from
    its proof. The transcription and scope qualifications below matter
    when quoting intermediate results. No other reviewer's ruling is
    part of this subject. The verdict is written in full.

## Weakest steps

### 1. Missing edges and equality in LZ (1)–(5), pp. 2–4

Some degree repeats since $0$ and $2n$ cannot both occur on $2n+1$
vertices. Take $u,v$ of largest repeated degree $\beta$. In LZ's notation
put $h=\mathbf1_{uv}$, $m=\beta-h$, $c=m-n$, $x=|B|$ and $d=|D|$.
The common neighbors form $B$. The private sets $A_u,A_v$ each have
size $a=m-x$, so $d=2n-1-2a-x=x-2c-1$. Write $\bar e$ for missing
edges. In total $\bar e(G)\le n^2$.

Each edge forbidden by (1) would supply the middle edge of a path
from $u$ to $v$, with distinct internal vertices outside $\{u,v\}$.
Counting unordered pairs outside $D$ gives
$$
 \bar e(V\setminus D)=
 2a+a^2+2ax+\binom{x}{2}+1-h+\bar e(A_u)+\bar e(A_v).
$$
The equality after (1) omits the last two terms. They are nonnegative,
so the printed count is a lower bound. For a check on this inference,
take $n=4$, two nonadjacent centers with three common neighbors and two
private leaves each, and only the incident edges described. The centers
have degree 5 and there is no forbidden path by bipartition. With $D$
empty, there are 26 missing edges, whereas the printed expression gives
24. This tests the count from (1), outside the overall edge threshold.
Adding $2d$ missing pairs to the centers and the missing pairs on $B,D$
and inside $D$ gives exactly the lower bound needed in (2),
$$
 \bar e(G)\ge(m-1)^2+4n-\binom{x+1}{2}-2-h+\bar e(B,D)+\bar e(D).
$$

For $c\ge1$, $x\ge d+3$. A vertex of $B$ has degree 2 plus its
$D$-degree. Among the $d+1$ possible $D$-degrees let $\gamma$ be
the largest repeated one. For two attaining it, let $y$ be the size
of their common neighborhood in $D$. The same middle-edge exclusion
forces at least
$$
 (\gamma-y)^2+2y(\gamma-y)+\binom y2
 =\gamma^2-\binom{y+1}2\ge\binom\gamma2
$$
missing edges in $D$, proving (3). Each positive excess above $\gamma$
in $B$ occurs at most once. With $t=d-\gamma$ their sum is at most
$t(t+1)/2$. Hence
$$
 \bar e(B,D)\ge xt-\binom{t+1}2
 =\binom{x+1}2-\binom\gamma2+2c^2+3c+1-2(c+1)x
   +(2c+1)(d-\gamma).
$$
This is (4) with its discarded term restored. Combining the bounds gives
$$
 \bar e(G)\ge n^2+c^2-c-h+
 2(c+1)(m-x)+(2c+1)(d-\gamma).
$$
Thus (5) and Lemma 2.1 survive the counting correction.

For $\beta\ge n+1$ and $h=0$, only $c=1$ survives. Both displayed
remainders vanish, so $x=n+1$, $a=0$ and $\gamma=d=n-2$. Equality
throughout forces $\bar e(B,D)=0$ and $\bar e(D)=\binom d2$. Merely
knowing that two vertices attain $\gamma=d$ would not give completeness.
Now $B$ is independent, $D\cup\{u,v\}$ is independent, and every
cross edge is present. This also works at $d=0$.

Still assuming $\beta\ge n+1$, if $h=1$ then $c\ge0$. Equal-degree
$b,b'\in B$ would give $buvb'$, excluding
$c\ge1$. For $c=0$, $x=d+1$ and the $D$-degrees in $B$ run once
through $0,\ldots,d$. Thus $\bar e(B,D)=\binom x2$ and (2) gives
$\bar e(G)\ge n^2+2n-x-2$. Since $x\le n$, only $n=x=2$ is possible.
Here $a=0$, $d=1$, and the two common neighbors $b_2,b_3$ have degrees
2 and 3. The path $b_3vb_2u$ has both ends of degree 3. This closes
Lemma 2.2, including the adjacent case.

### 2. The degree maximization behind LZ Lemma 2.3

I checked CM Lemma 5, pp. 3–7, in the full range LZ need. Use CM's
sets here, independent of the preceding partition. Write $M=\Delta$,
$q=2n-M$, $S=2e(G)$ and $T=2n^2+2n$. Assume $M\ge n+2$ and
$\beta\le M-2$. CM (1) holds since $\beta\le1$ would give
$S\le 1+\sum_{k=1}^{2n} k=2n^2+n+1<T$. The maximum vertex $v_0$
is unique. A neighbor in $A$ has degree at least $q+3$ and can have
at most $q+1$ neighbors outside $N(v_0)$. By CM Lemma 4 its degree is
unique in that neighborhood. There are $M-q-3$ available degrees up
to $M-1$. Consequently the remaining neighbors $B$ have count
$b\ge q+3$ and degrees at most $q+2$, giving CM (2).

The $M-b$ degrees in $A$ are distinct positive integers below $M$.
The $q$ nonneighbors of $v_0$ have degrees in $[0,M-1]$. Together
these sequences have length $2n-b$, counting multiplicities, and no
entry above $\beta$ repeats. Their relaxed maximum sum $\lambda$ gives
$S\le M+b(q+2)+\lambda$. In the second sequence entries below $\beta$
can be raised to $\beta$. The following cases exhaust the integers.

- **CM (3)–(6), pp. 4–5, $b\le\beta$.** There is room in the first
  sequence for $\beta,\ldots,M-1$. If one is missing, replace an entry
  below $\beta$ by it, changing its occurrence in the second sequence
  to $\beta$ if necessary. The net gain is positive. The remaining
  first entries take the largest available distinct values, and
  $\lambda=\sum_{k=b}^{M-1}k+q\beta$. The bound on $S$ changes by
  $q+2-b$ when $b$ increases by one, so evaluate at $q+3$. This gives
  $S-T\le q(\beta-M+2)+3-n<0$, including $q=0$.
- **CM (7)–(11), pp. 5–6, $b\ge\beta+1$, $b-q\ge\beta+1$.**
  The top $2n-b$ values $b-q,\ldots,M-1$ are all above $\beta$.
  They are feasible in the relaxation and dominate every other sorted
  list. The bound becomes
  $$
   -b^2/2+(2q+5/2)b-2n^2+2nM-n+M.
  $$
  Its integer maximum over all $b$ is attained at $2q+2$ and $2q+3$.
  Subtracting $T$ yields
  $S-T\le 2(M-n-2)(M-2n)+3-n<0$ on $[n+2,2n]$.
  This checks both ends of the root comparison in (11).
- **CM (12)–(17), pp. 6–7, $b\ge\beta+1$, $b-q\le\beta$.**
  There are $M-1-\beta$ values strictly above $\beta$, enough for
  the first sequence and fewer than the combined length. Assign all
  of them once, putting $M-b$ in the first sequence, and fill the
  remaining $q+1-b+\beta$ slots with $\beta$. This attains the upper
  bound obtained by counting each positive excess once. It suffices
  that one such maximizer exists. Formula (13) follows,
  $$
   S\le M+\sum_{k=\beta+1}^{M-1}k+(q+1+\beta)\beta+b(q+2-\beta).
  $$
  With nonnegative last coefficient replace $b$ by $M$. This yields
  the convex polynomial in (14),
  $$
   f_3(z)=z^2/2+(2n-2M+1/2)z+2nM-M^2/2+5M/2
  $$
  at $z=\beta\in[2,q+2]$. The endpoint $f_3(2)-T$ as a quadratic in
  $M$ has leading coefficient $-1/2$ and discriminant $33/4-2n<0$.
  The other endpoint $f_3(q+2)-T$ is the preceding case's negative
  bound. The discriminant check applies down to $n=5$.

  For negative coefficient replace $b$ by $\beta+1$. This gives (16),
  $$
   f_4(z)=-z^2/2+(2q+3/2)z+2n+M^2/2-M/2+2.
  $$
  Its integer maximum occurs at $2q+1$ and $2q+2$. Thus $S\ge T$
  requires
  $$
   0\le 5M^2/2-(8n+7/2)M+6n^2+6n+3.
  $$
  The root check in **Strongest attack** below yields
  $M-2<2q+3/2$. The parabola $f_4$ is increasing through $M-2$.
  Hence
  $$
   0\le S-T\le f_4(M-2)-T
   =-2M^2+(4n+7)M-2n^2-8n-3.
  $$
  This is (17), impossible since its discriminant is $25-8n<0$.
  This finishes the disjunction for every $n\ge5$.

### 3. Using the disjunction and exhausting the small orders

The average is at least $T/(2n+1)>n$, so $M\ge n+1$. For $n\ge5$
and $\beta\le n$, LZ Lemma 2.3 forces $M=n+1$. This maximum occurs
once. The other $2n$ degrees are at most $n$, giving
$S\le 2n^2+n+1<T$. Together with Lemma 2.2 this proves the large
orders.

The p. 4 bound $S\le2n\beta+M$ is too strong as a degree inference.
Degrees strictly between $\beta$ and $M$ may occur once. For example,
take a bipartite graph with left vertices $a,b,c,d$ and nine right
vertices with neighborhoods
$abc,abd,acd,bcd,ab,ab,ac,ac,bd$.
Here $n=6$, left degrees are $7,6,5,4$, right degrees are 2 or 3,
and odd paths cannot have equal-degree ends. Yet $S=44>43=2n\beta+M$.
This tests the inference from the degree restrictions, below the
theorem's edge threshold. Using $n$ in that bound as on p. 5 suffices.

For $n=2,3,4$ the opening of LZ p. 5 reduces the task to $\beta\le n$.
This restriction is essential in reading what follows.

- **Lemma 2.4.** If $\beta\le2$, degrees $3,\ldots,2n$ occur at
  most once each. If either top degree is missing, the largest sum is
  at most $8+\sum_{k=3}^{2n}k-(2n-1)=2n^2-n+6$, below $T$ for
  $n\ge3$. At 2 equality requires $(4,2,2,2,2)$. Removing the center
  leaves two matching edges, so one edge followed by the center and
  an endpoint of the other gives the forbidden path. If both top
  degrees occur, the universal vertex and the vertex missing just one
  neighbor are adjacent. Of two degree-$\beta$ vertices at least one
  sees the latter. Put it at that end of the central edge and the other
  at the universal end. Thus $\beta\ge3$, already ruling out $n=2$
  under the reduction.
- **Lemmas 2.5–2.6.** The neighborhood rule is verified below. Under
  $\beta\le n$, $M\ge2n-1$ would give a unique maximum $v_0$. For
  $M=2n$, both repeated degree-$\beta$ vertices lie in $N(v_0)$,
  each with at least two neighbors there, impossible. For $M=2n-1$
  write $v_1$ for the sole nonneighbor. If $d(v_1)=\beta$, choose
  another such vertex $v_2\in N(v_0)$ and a neighbor $v_3$ of $v_1$
  distinct from $v_2$. All neighbors of $v_1$ lie in $N(v_0)$.
  Then $v_1v_3v_0v_2$ contradicts avoidance.
- For (*) on p. 5, if three vertices share a degree at least 3, choose
  $v_2$ from them to be $v_1$ if it occurs, and otherwise any one.
  The other two lie in $N(v_0)$. At most two neighbors of $v_2$ can
  lie outside $N(v_0)$, so take a common neighbor $x$ of $v_2,v_0$.
  At least one of the other two differs from $x$ and completes the
  path $v_2xv_0$ to a distinct equal-degree endpoint. This choice of
  order handles the possible nonneighbor in the triple. Thus degrees
  from 3 to $n$ occur at most twice, and those above $n$ at most
  once. For $n=4$ the sum is at most $7+6+5+8+6+4=36<40$ and for
  $n=3$ at most $5+4+6+6=21<24$.
- **Conclusion, pp. 5–6.** Thus $M\le2n-2$ in the reduced case.
  If $M\le n+1$, the same $2n^2+n+1$ bound applies. The only
  remaining case is $n=4,M=6$. Degrees 6 and 5 occur at most once
  each, so $S\le6+5+7\cdot4=39<40$.

## Strongest attack

I tested whether the large-order assumption in CM conceals a failure
at the first order needed by LZ. On CM p. 7, Case 3, Subcase 2, after
(16), the roots are
$$
 r_\pm=\frac{8n+7/2\ \pm\sqrt{4n^2-4n-71/4}}{5}.
$$
For $n\ge5$, the radicand exceeds $(2n-7/2)^2$ by $10n-30$, so
$r_+>2n$. Since $M\le2n$, the quadratic requires $M\le r_-$.
The printed comparison $r_-<6n/5+11/10$ needs the radicand to exceed
$(2n-2)^2$. The difference is $4n-87/4$, positive for $n\ge6$
but negative at 5. In fact
$$
 71/10 < r_-=(87-\sqrt{249})/10<8\qquad(n=5).
$$
This identifies a false comparison if carried verbatim to 5. It is valid
in CM's own range. At 5 the integer $M$ is at most 7, hence still below
$71/10$. For every $n\ge5$ we therefore have $3M<4n+7/2$, giving
the monotonicity condition used before (17). The attack breaks the
literal extension of that comparison but leaves the required lemma
intact. No new graph argument is needed.

Two other literal readings fail even more directly. LZ Lemma 2.5
taken for arbitrary graphs fails on $K_4$, where each pair of neighbors
has equal degree and two common neighbors. It requires the standing
path exclusion. LZ Lemma 2.6 taken without the p. 5 reduction fails
on $K_{2,3}$ itself, with $n=2$ and $M=3>2n-2$. Here $\beta=3$,
so Lemma 2.2 already covers it. Neither unrestricted assertion is used.

## Premises

No native claim or pending ledger row is consumed. There is no batch
acceptance order. The argument uses elementary finite counting, degree
sums and quadratic inequalities. The source interfaces are recorded below.

- **CM Lemma 4, p. 3, used as LZ Lemma 2.5 and inside CM Lemma 5.
  Proof verified.** In a graph avoiding the indicated paths, if
  $u\in N(v)$ has at least two neighbors in $N(v)$, then
  $d(u)\ne d(w)$ for all $w\in N(v)\setminus\{u\}$. Choose such a
  neighbor $z\ne w$. The four vertices of $uzvw$ are distinct. This
  verifies the rule without restrictions on order or density.
- **CM Lemma 5, pp. 3–7, used as LZ Lemma 2.3, p. 4. Proof verified
  in its printed range and checked through the extension above.**
  Under CM's p. 2 setup of order $2n+1$, at least $n^2+n$ edges,
  path exclusion and $n\ge600$, with the contrary assumption that the
  graph is not $K_{n,n+1}$, it gives $\beta\ge\Delta-1$ or
  $\Delta\le n+1$. The proof needs no exclusion of $K_{n,n+1}$ and
  that graph itself has $\Delta=n+1$. The full proof above establishes
  the required $n\ge5$ interface. CM p. 3 defines $\beta\ge0$, where
  the supplied transcription has $\beta>0$. Existence follows by
  repetition and (1) then gives $\beta\ge2$. CM's triangle observation
  and Mantel citation play no role in these lemmas.
- **CM Theorem 2, p. 2. Statement checked only.** Its classification
  for $n\ge600$ is context. I used neither that classification nor any
  later CM lemma as a premise.

## Verdict and limits

**refutation-failed** for LZ Theorem 1.3 and the stronger edge-count
answer to the modified question. The written argument survives with
local corrections. Count omitted nonedges as nonnegative in (2), use
$n$ for the nonmaximum degree cap on p. 4, retain the working hypotheses
of Lemmas 2.5–2.6 and use integrality at 5 in CM's root estimate. These
changes preserve the authors' deductions needed for the theorem, including
the equality case. The record does not endorse the incorrect intermediate
formulas or unrestricted lemma readings. It concerns the written odd-order
proof alone and assigns no grade or tier.
