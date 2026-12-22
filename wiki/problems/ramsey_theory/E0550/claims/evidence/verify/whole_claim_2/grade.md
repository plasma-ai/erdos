---
name: problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_2/grade
title: "Problem 550 combined written proof"
desc: |
  VOID on 22 December 2026. The subject of the combined proof lacked
  a repository-relative path for the replacement.
created: 2026-12-22T05:15:50Z
updated: 2026-12-22T05:15:50Z
---

# Problem 550 combined written proof

***

**Grade for `report.md` — VOID.** The required repository-relative path
for the replacement proof is missing. The mathematical argument survived
my checks. The defect concerns identification of the subject in the record.

## Scope and independence

Graded 2026-12-22 at 05:00:43 UTC by an independent grader (GPT-6) in a fresh
context, distinct from the proof author and the independent reviewer
(GPT-6). I had no part in constructing the proof or writing the report.
I read only `subject.md`, `verification.md`, `report.md`, `embedding.md`
and the five supplied source extracts identified below. The reviewer
records a fresh refutation assignment, separation from authorship, the
allowed and actual reading, unchanged copies and no excluded exposure.
The supplied material is consistent with that account. I found no
independence breach.

The problem and claim were extracted at 04:36:30 UTC on 2026-12-22 from
`wiki/problems/ramsey_theory/E0550/_index.md` (Statement and Formulation)
and `wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li.md` (Claim).
The combined subject was frozen at 04:50:57 UTC that day. It uses Li,
arXiv:2606.23659v1, `li.pdf` §§1–9 and `references.pdf`, with
`embedding.md` lines 1–220 replacing the appeal to Lemma 3.1. The target
is Theorem 1.1 for fixed $k\ge2$ and fixed positive nondecreasing part sizes,
eventually for every tree of order $n$, with ordinary subgraph copies.
The asserted bound is $R(T,K_{m_1,\ldots,m_k})\le (k-1)(R(T,K_{m_1,m_2})-1)+m_1$.

## Contract ruling

The subject block in `report.md` expressly identifies `embedding.md` as
a filename within the private freeze and says no repository-relative
asset path was supplied. Neither of the two native paths above identifies
this proof. The citation to Li v1 also cannot identify the replacement.
The assignment and report do not name a preserved snapshot of it.
This matters because the unrestricted implication that the replacement
avoids is false on the supplied text.

Under “Independence and the assignment” item 3, “Exact subjects and
durable evidence” and the opening subject requirement in “Report
contract” of `verification.md`, a private filename and freeze time alone
do not identify this essential proof in an ordinary clone. “Grading and
claim standing” disallows accepting an unresolved subject defect. This
is a missing required path in the supplied record, independent of
whether an identical copy may exist elsewhere. A valid record needs the
exact replacement identified by its repository-relative path, with a
preserved snapshot under the owning page's `evidence/assets/` if it was
never on the default branch, and the relation to Li §3 made explicit.

The remaining report parts are substantive. The restatement preserves the
quantifiers, color symmetry and exact constant. The seven failure modes,
twelve named patterns and ten problem-specific items have individual
rulings. The weakest steps, attacks, external interfaces, reading depths
and limitations are present. No native premise, computational leg or
batch ordering is involved. The reviewer's mathematical verdict is
**refutation-failed** for the combined proof. I found no mathematical
reason to overturn that finding.

## Independent checks

- In `efrs.pdf` pp. 311 and 316 the fixed-graph corollary applies to
  $H=K_{a,b}$ and large trees without isolates. With $a=m_1$, $b=m_2$,
  $q=k-1$, it gives $r=R(T,H)=n+o(n)$ uniformly, so
  $N=q(r-1)+a=qn+o(n)$. In `furedi.pdf` v1 p. 2, (1) with $p=1$
  gives the bipartite extremal estimate. In (2) use $p=q$ and forbid
  $F=K_{m_1,\ldots,m_k}$. The two density baselines differ by $O_q(N)$,
  absorbed by any fixed positive tolerance. In `hladky-piguet.pdf` v5
  pp. 5, 12–13, 18–20, the degree divides the retained cut by $s$,
  and Theorem 5.11 with one preclass supplies the bounded number of
  clusters and the per-cluster irregularity bound. I checked these
  statement interfaces. I did not verify the external theorem proofs.
- The dictionary for Lemma 5.13 uses full heads, the disjoint matching,
  empty auxiliary family and submatching, and only the first $X$ family
  active among the three. This leaves the two balanced portions and
  the margins for nonempty families. The report's star witnesses
  **refuted-as-stated** for the unrestricted printed implications there
  and in Li Lemma 3.1. The cut leaves are allowed by Definition 5.2
  with $\tau=1$, and the lone end shrub is attached to the center.
  The only required margin is $1+1001s\le1002s$. Every nonhead vertex
  has degree at most $2s$, and the heads have maximum degree $1003s$.
  The star needs degree $1003s+1$. This witness violates the restricted
  cut count asymptotics.
- For $q\ge2$, (4) gives mean at least $n+2\delta N+o(N)$. Deletions
  cost at most $(4\varepsilon+1/m_0+d)N$. An independent set of
  $p\ge\eta\ell$ clusters has fewer than $p^2/(4q)$ irregular pairs,
  forcing a regular $(q+1)$-clique since $p>4q$. The union bound
  $e(F)d<1$ on uniformly sampled class images contradicts red
  $F$-freeness. Thus the at least $20\eta\ell$ high-degree clusters
  contain an edge. A maximal matching off that edge omits fewer than
  $\eta\ell$ other clusters, leaving each head degree at least
  $n+78\eta N$ into the matching.
- The postorder charges are disjoint. Cutting also at branch points
  of the paths to marks precludes two first lower contacts in one
  component. Removing the inside neighbors of $Y$ endpoints leaves
  only $X$ contacts on the remaining connecting paths. Detached
  branches add only to the $X$ end mass. This gives at most
  $6(n/(\tau+1)+1)=o(s)$ cuts and a unique earlier neighbor at each
  nonroot cut. The split is feasible by
  $(n+40\eta N)/(n+78\eta N)<1$ when both totals are positive.
  Giving everything to a sole active family suffices. With identical
  slice sizes across all clusters, each initial sum $\sum p h$ is
  directly the respective rounded fraction times the full matching
  degree. Rounding costs at most $N/s=O(1)$. The report's separate
  sampling estimate is also valid by nonpositive inclusion covariances.
- On a pair with two positive sides, the free-count imbalance $z$
  changes to $|z-w|$ for shrub imbalance $w\le\tau$ in a small
  batch. Its net increase over a run is at most $\tau$. With one
  positive side $p\le1$ suffices. In a large batch the two conserved
  linear quantities have coefficient rows $1$ and the signed class
  imbalance. A null direction exists whenever three variables remain
  fractional. Final rounding adds at most two roots and $2\tau$ load
  per side, with zero-density orientations fixed. Thus with $B$ large
  batches the excess loss per pair through any completed prefix is
  at most $(5B+1)\tau$. Both $B\le n/(\gamma s)$ and $\ell$ are
  bounded for the fixed parameters. The remaining linear slack after
  dropping at most $4\beta N$ covers the $\ell\tau$ packing waste.
- Typicality applies to the actual current free sets. The exclusions
  at each head cost at most $(\varepsilon/\beta+\varepsilon)s+o(s)$
  against $(\eta-\varepsilon)s$ candidates. Root reservations fit by
  $(\eta\beta-5\varepsilon)s>3$. The unreserved sets still have size
  at least $\beta s/2$. Small batches use less than $\gamma s$ of
  the original free neighborhood. Nonroot choices exceed
  $2\varepsilon s$ after losing at most $\tau$ since the parent's
  test. The two $X$ contacts imply the terminal is on the same
  positive side as the root, so typicality into the next head can
  be required too. This proves the needed embedding without assuming
  either general matching implication.
- Taking the contrapositive for every fixed density tolerance gives
  red near-extremality. Stability and the sum of squared part-size
  deviations give parts of size $n+o(n)$ and $o(n^2)$ blue crossings.
  Both cleanings cost $o(n)$ vertices by degree sums. A red $H$ after
  the first cleaning extends using one remaining class per other part.
  For the profile, removing a centroid bounds component sizes by $n/2$.
  A unique overloaded bin leaves fewer than $\kappa n$ components
  outside against at least $3\omega n/4$ slots. Moving one component
  reduces the maximum. The resulting forests fit greedily even with
  roots prescribed. Hence the normalized blue sum is at most $1+o(1)$.
- The two red intersection bounds follow by successive class extension
  from an exceptional $a$-set or a minimal witness for $H$. Each step
  retains a fixed positive fraction less $o(n)$ vertices if the bound
  fails. Minimality gives rank at most $a+b$. In the countable limit
  every nonhome probability is at least $1/2$, so the product bound
  gives $\sum e(x)\le2^{q-1}(a-1)$. The sum of probabilities of
  noncanonical outcomes is at most twice this. The signed count is
  integrable and has nonpositive expectation, giving a simultaneous
  coloring after at most $a-1$ deletions. Finite incidence laws have
  consistent limits and minimizing homes stabilize on fixed prefixes.
  Ordering forces the minimum probability at divergent positions to
  vanish. For a violating edge, divergent positions have actual home
  equal to its color. Their bounded number therefore costs $o(1)$
  in any other blocking coordinate. If no labels stabilized, the
  intersection indexed by the empty set would have probability one,
  so a nonempty forbidden shadow survives. This proves transfer, including fixed labels above
  the chosen prefix. Bounded orders instead admit constant hypergraphs.
- The $q$ resulting sets are red $H$-free by minimality, hence each has
  size at most $r-1$. They cover at least $q(r-1)+1$ vertices, a
  contradiction. For $k=2$ the bound is immediate. The excess over the
  canonical lower bound is at most $q(r-n)$ and the all-unit case gives the clique value. The
  canonical coloring applies for $n\ge a$. The report correctly flags
  the failure of the lower bound at $n=1<a$ if read outside this
  problem's eventual range.

This assessment covers only the frozen combination. It gives no finding
on Li v2, a different edition of the cited matching lemma, or an
unrestricted proof using Li v1 alone.
