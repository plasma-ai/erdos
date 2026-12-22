---
name: problems/integer_sequences/E0710/claims/evidence/verify/whole_claim/grade
title: "Grade of the written review of Problem 710"
desc: |
  Grade for the review of Howe, Huffman, Kohlmeyer and Kruer's asymptotic formula.
created: 2026-12-22T05:16:41Z
updated: 2026-12-22T05:16:41Z
---

# Grade of the written review of Problem 710

***

**PASS.** I accept the **refutation-failed** verdict in the adjacent
`report.md` for the full open-interval asymptotic
$f(n)\sim(\sqrt{2}/e)n\sqrt{\log n}$ along all positive integers.

## Subject and independence

Independent grader (GPT-6), examined 2026-12-22 05:10:09 UTC. I had no role in
authorship or review. My only task inputs in this fresh context were the
assignment, frozen subject and sources, verification contract and report.
The independent reviewer (GPT-6) records a separate fresh refutation assignment,
the unchanged read set, exclusions and no exposure. The supplied extraction
contains the mathematical question, the proposed answer, the written proof and
the external premises. I found no advocacy, prior verdict or other excluded
material bearing on the review.

The freeze is 2026-12-22 05:02:08 UTC. I checked the Statement and Formulation
of `wiki/problems/integer_sequences/E0710/_index.md` and the Claim of
`wiki/problems/integer_sequences/E0710/claims/2026_09_23_turturean.md` as
supplied. The proof is Howe et al., Hexagon 2611.00754v1, Theorem 1.1 and the
written argument through §10, pp. 1–10. The claim excerpt identifies the
answer. The submission's own proof, historical metadata, formalization and any
external certification are outside this grade.

## Contract and premises

The report identifies the subject and independent evidence, restates the integer
minimum with both strict endpoints and the full limit, and addresses all ten
Erdős items, seven canonical modes and twelve named patterns. Its three
rederivations cover both bounds and their application to the finite problem.
The strongest attack has an explicit witness. No proof computation, reproduction
leg, native premise, pending standing, batch order or unstated conjecture enters.

I checked the external statements and their applications. Hall (1935), §2,
pp. 26–27, Theorem 1 permits repeated sets at distinct indices. Summing the
row inequalities on any subset and the column inequalities over its neighbors
gives exactly the required union bound. Johnston–Yang, arXiv:2204.01980v2,
pp. 1–2, gives $\vartheta(x)=x+o(x)$ via (1.8), or via (1.3) since the higher
prime powers contribute at most $\sqrt{x}\log x$. The anomalous (1.9) is
irrelevant. The report correctly includes the moving interval in §10 beyond
the two uses listed in the subject summary. These external sources were checked
at statement level. Their proofs are outside this grade.

## Independent checks

- **Lower bound.** For an active edge $m=iq$, the sum of the square roots of
  the prime factors of $q$ above 3, with repetitions, is at most $\sqrt q$.
  Hence the scalar profile comparison applies with $rt=q/y<1$, including
  shared factors. The irrational rotation estimate is uniform in phase.
  Subtracting the lattice expansions for $t=L-U$ and $t+s$ on $U\le\theta L$
  costs $o(L)$ beyond $ts/(AD)$. The other event costs
  $O(L^2e^{-c\sqrt L})$ in expectation. Keeping the exact truncated slope
  $W$ gives an absolute $o(W)$ error even on the growing windows. Subtraction
  controls every half-open subinterval, so integration by layers counts $n$
  only on the source side. The two continuous profile losses total at most
  $3/2+1/2=2$ in units of $W$. The limiting window difference $\log(\beta/\kappa^2)>2$
  excludes the matching for each fixed $0<\kappa<\sqrt2/e$.
- **Upper bound.** Maximizing (7.1) and integrating gives
  $\log((\sqrt2/e)/b)+\sqrt2 b-b^2/4$ after adding $1/2$. This leaves
  strict slack for every fixed $c>\sqrt2/e$. In log coordinates the row
  substitution has slope $D_k$ and the column map has slope $1-D_k$,
  with $m_k C_k=\tau(1-D_k)$ even for an empty bin. The endpoint inequalities
  give both full row coverage and the strict target support. With the mesh
  fixed before taking the limit, row and column quadrature allowances are
  $2Kh(Nh+B)$ and $2KhB$ in the limit. Removing a single prime copy changes
  just one bin. Summing the stability errors costs at most
  $BC_0\log(VL)/(Lh)=o(1)$ by the full valuation budget.
- **Attack and composition.** In the reviewer's prime-power example,
  $k\log p\sim p/H$ and $T/i\sim3p/2$. The extra weight tends to
  $4\gamma/(3H)$, so convergence of the full row sum would fail. On p. 10
  the displayed lower bound is the quantity to which the prime number theorem
  applies. It tends uniformly to $\gamma$ since $T/i\ge T/I\to\infty$.
  This suffices, and (10.5) charges the full multiplicities. Choosing $s_0$
  small also ensures $Iq<n$. The large targets are disjoint from the other
  two ranges, whose combined column bound is strictly below one by (10.1).
  Hall thus gives a matching for every sufficiently large $n$. Finally
  $f(n)=M(n)-n+1$, so the endpoint shift and floors vanish on division by
  $n\sqrt{\log n}$. The two one-sided bounds yield exactly the frozen claim.
