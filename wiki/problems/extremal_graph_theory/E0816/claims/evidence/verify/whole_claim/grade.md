---
name: problems/extremal_graph_theory/E0816/claims/evidence/verify/whole_claim/grade
title: "Problem 816 · Grade of the written Theorem 1.3 review"
desc: |
  Grade for Problem 816. The written proof with local corrections gives the
  unique extremal graph for every n at least 2.
created: 2026-12-22T03:56:45Z
updated: 2026-12-22T03:56:45Z
---

# Problem 816 · Grade of the written Theorem 1.3 review

***

**PASS.** I accept the independent reviewer's **refutation-failed** verdict
for Liu and Zeng's odd-order classification and its consequence for the
modified Statement. The report identifies genuine defects in intermediate
lines and proves the local corrections needed at their uses. The theorem
and its hypotheses require no change.

## Record and independence

The independent grader (GPT-6) examined the adjacent [report](report.md)
on 2026-12-22 UTC. The independent reviewer (GPT-6) and grader worked in
separate fresh contexts. I had no role in constructing the proof or writing
the report. My mathematical inputs were confined to the frozen statement
and premise extracts, the verification guide, the two supplied prints and
the completed report. I received no prior assessments, advocacy or outside
mathematical guidance. The reviewer's account identifies the refutation
charge, permitted and actual reading, unchanged inputs, separation from
authorship and absence of excluded exposure. The packet supports that
account. I found no independence defect.

The subject frozen on 2026-12-22 at 03:43:20 UTC is the Claim in
`wiki/problems/extremal_graph_theory/E0816/claims/2025_05_01_liu_zeng.md`
against the modified Statement in
`wiki/problems/extremal_graph_theory/E0816/_index.md`.
I checked the report's source locations and deductions against Liu and
Zeng, arXiv:2505.00523v2, Theorem 1.3 and §2, pp. 1–6, and Chen and Ma,
arXiv:2503.19569v1, §2 through Lemma 5, pp. 2–7. The report's subject
block identifies the repository paths and the exact cut of the extracts.

The report meets the whole-claim contract. It restates the quantifiers and
conventions, addresses all ten checklist items, rederives three vulnerable
parts, retains explicit attacks and witnesses, and records each premise's
scope and reading depth. The reasoning is mathematical throughout. There
is no computational evidence to rerun, native claim to check for standing,
or batch dependency. Chen and Ma's Theorem 2 supplies context only.

## Checks on the argument

1. **Missing edges and equality.** In the report's notation the count
   after Liu and Zeng (1) omits the missing pairs inside each private
   set. The nine-vertex example indeed gives 26 missing pairs against
   24 counted. Replacing that equality and its substitution in (2) by
   lower bounds preserves the inequality direction in (5). I checked
   the possible loss of equality separately. For $t=d-\gamma$ the two
   bounds on missing edges in $D$ and across $B,D$ sum to
   $$
   \binom{\gamma}{2}+xt-\binom{t+1}{2}
     =\binom d2+(x-d)t.
   $$
   Thus for $c\ge1$ the total lower bound is
   $n^2+c^2-c-h+2(c+1)(m-x)+(2c+1)t$. With $h=0$, the cap
   $n^2$ forces $c=1$, empty private sets and $t=0$. Both component
   bounds must be attained. All $B,D$ pairs are edges and $D$ is
   independent, including when $d=0$. This proves completeness across
   the two parts. With $h=1$, repeated degrees in $B$ give a forbidden
   path through $uv$. For $\beta\ge n+1$ this leaves $c=0$ and one
   occurrence of every $D$-degree from $0$ to $d$. The bound
   $n^2+2n-x-2$ leaves only $x=n=2$, where the displayed four distinct
   vertices in the report give the contradiction.

2. **Range of the borrowed lemma.** Chen and Ma assume $n\ge600$.
   The report checks $\beta\ge\Delta-1$ or $\Delta\le n+1$ for $n\ge5$.
   Suppose both fail. Write $M=\Delta$, $q=2n-M$, $S=2e(G)$ and
   $T=2n(n+1)$. Among the $M$ neighbors of the maximum-degree
   vertex, let $b$ count those of degree at most $q+2$. The neighborhood
   argument gives $b\ge q+3$. The relaxed lists contain every actual
   degree list, with multiplicity. In the first case the distinct list
   can take all values from $\beta$ through $M-1$. In the second, all
   $2n-b$ entries fit strictly above $\beta$. In the third, the number
   of such values satisfies $M-b\le M-1-\beta<2n-b$, so the claimed
   allocation and filling by $\beta$ are feasible. No graphical
   realization or uniqueness of an optimizer is needed.

   I recomputed the first two upper bounds on $S-T$ as
   $q(\beta-M+2)+3-n$ and $2(M-n-2)(M-2n)+3-n$. Both are negative.
   In the third case with nonnegative coefficient of $b$, the convex
   quadratic at $q+2$ gives the second bound again. Its value at 2
   has discriminant $33/4-2n$ as a quadratic in $M$.
   For the negative coefficient of $b$, maximizing (16) over integer
   arguments gives the report's quadratic in $M$. Its upper root
   exceeds $2n$. The lower root comparison in the print would fail
   at 5 since $249<16^2$. Yet $(87-\sqrt{249})/10<8$, forcing
   $M\le7$ there. For $n\ge6$ the comparison follows from
   $4n-87/4>0$. This suffices for $M-2<2q+3/2$ and hence (17), whose
   discriminant $25-8n$ is negative. The integer endpoint check
   repairs the extension without changing the maximization argument.
   The report also correctly distinguishes the printed $\beta\ge0$
   from the transcription. The degree sum forces $\beta\ge2$ here.

3. **Degree caps and small orders.** The report's bipartite example
   has left degrees $7,6,5,4$ and right degrees 3 or 2. It gives
   $44>43$ as claimed. Both graph examples testing the faulty counts
   are explicitly below the density threshold. They test the proposed
   inferences alone. For $\beta\le n$ and $M=n+1$, uniqueness of the
   maximum gives the sufficient bound $S\le 2n^2+n+1<T$. This uses
   the same degree count as the authors' small-order conclusion.

   I checked the two alternatives in Lemma 2.4, including the matching
   left by removing the universal vertex at order five. Lemma 2.5
   needs path exclusion, as $K_4$ shows. Lemma 2.6 uses the preceding
   reduction to $\beta\le n$, as $K_{2,3}$ shows. Both conditions hold
   at the applications. For the near-universal vertex, choosing its
   sole nonneighbor first if present in the triple ensures the other
   two are available as endpoints. At most one coincides with the
   chosen common neighbor. This justifies (*) with distinct vertices.
   The resulting sums 21 and 36 fall short of 24 and 40. The remaining
   case $n=4,M=6$ gives at most 39. These are local choices of labels
   and working hypotheses already available in §2.

## Scope of acceptance

For every integer $n\ge2$, among finite simple undirected graphs on
$2n+1$ vertices with at least $n^2+n$ edges, the sole avoiding graph up
to isomorphism is $K_{n,n+1}$. It has $n(n+1)$ edges and odd paths
cross between sides of unequal degrees. Every larger edge count therefore
forces a three-edge path on four distinct vertices whose endpoints have
equal degrees in the full graph. Chords are allowed. This includes the exact
count in the modified Statement without assuming edge monotonicity.
The unrestricted wording fails at $n=1$ on $K_3$.

Acceptance covers the written argument with the report's stated local
repairs. It excludes the faulty intermediate assertions read literally,
the rest of Chen and Ma's classification proof, the even-order result and
any formalization. This grade assigns no native claim tier.
