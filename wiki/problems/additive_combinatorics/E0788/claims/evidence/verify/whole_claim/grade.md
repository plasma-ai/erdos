---
name: problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim/grade
title: "Problem 788 — grade of the written-proof review"
desc: |
  Grade of the written review of both bounds and the deduction for
  Problem 788.
created: 2026-12-22T04:35:17Z
updated: 2026-12-22T04:35:17Z
---

# Problem 788 — grade of the written-proof review

***

**PASS.** I accept **refutation-failed** in `report.md` for both inequalities of
Theorem 1.1, the quantitative exponent and the application to the frozen
problem. I found no unsupported essential step. There is no required
mathematical correction.

**Grader.** Independent mathematical grader (GPT-6), 2026-12-22 04:29:37 UTC. I
had a fresh grading assignment and no role in writing the proof or producing the
independent review. The reviewer was a separate independent mathematical
reviewer (GPT-6).

## Subject and independence

I read the supplied `report.md`, `subject.md`, `verification.md`, all 15 pages
of `wang.pdf` and pages 1–2 of `aks.pdf`. This was my entire mathematical read
set. The extraction in `subject.md` fixes the following texts at 2026-12-22
04:22:45 UTC.

- `wiki/problems/additive_combinatorics/E0788/_index.md`, Statement and
  question.
- `wiki/problems/additive_combinatorics/E0788/claims/2026_07_19_wang.md`, Claim
  through its concluding sentence.
- Wang, *A Proposed Solution to Erdős Problem 788*, the pinned `788/paper.pdf`
  edition identified in `subject.md`, including the preliminary bounds and the
  translation back to the original intervals.

The report dates its examination 2026-12-22 04:24–04:27 UTC. It records a fresh
assignment, no role in constructing or building on the subject, an unchanged
extraction, the permitted and actual materials, and no excluded communications
or searches. The supplied materials contain mathematical inputs and no sibling
verdict or advocacy. The report's attacks are traceable to these inputs or
independent deductions. I find no evidence of excluded exposure. I relied on
that isolation record and the supplied provenance. I did not independently
inspect other contexts, a checkout or remote originals.

## Contract and coverage

The report restates the two-sided bound with absolute constants, positive
integer argument, natural logarithms, open intervals, distinct summands and the
order of choices of the two sets. It checks the claim's consequences separately.
Its three rederivations and the attack on predictor dependence are substantive.
In particular, it exhibits a row attaining the overlap allowance and checks the
disjoint final row. It also tests loss of maximum degree, nonuniform sources,
deficient seeds and carry propagation.

The itemized verdicts cover the canonical failure modes and the Erdos checklist,
including exceptional sets, termination, circularity, averaging, transfer,
finite evidence, uniformity, extremal units, carried hypotheses, composition and
fidelity. The exclusions for axiom extensions, verifier quotations, numerical
enclosures, reruns, harnesses and caches fit these materials. There is no
verification by computation, batch dependency or second-cycle claim. The proof
and its consequences consume no native L-claim. There is no conditional
antecedent or pending premise standing to resolve.

## Mathematical checks

1. **Optimization and lower estimate (Wang pp. 1–5).** For fixed $B$ the optimal
   score is $|B|+\alpha(G_B)$, including the empty palette on the full vertex
   set. The minimum over $B$ therefore represents the universal threshold. With
   $N=n-1\ge2$ the distinct sums are exactly $1,\ldots,2N-3$ after
   normalization, and the translation adds $2n+2$. Requiring proper subsets also
   gives the same eventual minimum. Edgeless choices would then cost at least
   $N-1$, while the single sum $N-1$ gives $1+\lceil N/2\rceil\le N-1$ for
   $N\ge4$. The critical-subgraph argument and nearest-integer maximization of
   $q(t-2q)$ at $t=\lceil\sqrt{8N}\rceil$ establish the elementary lower bound
   without claiming sharpness for the graphs.

   A triple of sums determines its triangle. For $b$ selected sums, the total
   number of neighborhood edges counted over vertices is thus at most $3\binom
   b3\le b^3/2$. At least $N/2$ vertices remain at threshold $b^3/N$, and taking
   the induced graph cannot increase any local count. For $2\le b\le N/2$,
   $F=\min(b^2,N/b)$ gives $2\le F\le b^2$ and $b^3/N\le b^2/F$. A disjoint star
   gives maximum degree exactly $b$ without worsening the neighborhood bound.
   The largest color class therefore supplies $\alpha\gg (N/b)\log F$. In
   $N^{1/4}\le b<\sqrt{N\log N}$ one has $\log F\ge(\log N)/3$ eventually.
   Minimizing the resulting sum with $b$ gives the required scale. Greedy
   coloring below this range and the palette size above it cover every other
   $b$.

2. **Code, design and strong extraction (pp. 5–11).** The divergence of the
   one-heavy-symbol law reduces to binary divergence with second derivative at
   least four. This gives a lower bound of $2\tau^2$ with natural logs. The
   generating-function bound for the Hamming ball holds at the real radius used,
   including rounding down the number of errors. The strict power-of-two length
   gives total failure probability below $1/p$ over nonzero inputs and length at
   most $8m\log p/\eta^4$. Excluding zero images gives injectivity. The simplex
   inner products give mutual correlation at most $\gamma^2/2$ and projection
   above $\gamma$, hence the uniform list bound for every received word.

   For each earlier row the description costs one field symbol when disjoint and
   two when the overlap is one bit. Within a block the excess is at most the
   local index, bounded by the number of later rows. The total cost is at most
   $r-1$, even at the end. Affine graphs, disjoint block universes and geometric
   halving give $D=O(\ell\sqrt r+\ell^2\log(\ell+1))$ with an absolute constant.
   Coincident singleton restrictions would still obey the intersection bound.

   The hybrid chooses one index and predictor for the law. An excess in joint
   variation gives prediction success above $1/p+h$, hence source mass above
   $h/2$ on points with seed success above $1/p+h/2$. A point-specific outside
   fixing is charged in the count. Once it and all earlier tables are specified,
   the predictor's full seed is known for each free coordinate. At most
   $2^{D-\ell}p^{r-1}\le p^{d+r-1}$ words suffice. The list and point-mass
   bounds give mass at most $Jp^{d-s-1}\le h/(4p^3)$, a contradiction. This
   holds for arbitrary eligible input laws independent of the seed.

   With $u=\log(pr)$ and $\lambda=\log p$, the assumed growth bound makes both
   $u/(\lambda\sqrt r)$ and $u^2\log(2+u)/(r\lambda)$ vanish. Thus $d,s=o(r)$
   and the full uniform source qualifies before filtering. A deficient seed
   costs variation at least $2/3$ on this source. Removing at most $3/40$ of the
   indices, preserving multiplicities, leaves mean variation at most $2/37<1/3$
   for every eligible source.

3. **Kernels, carries and all lengths (pp. 12–15).** The kernel union has size
   at most $p^{r+d}$. Each retained map sends an independent set to at most one
   member per nonzero antipodal pair, plus possibly zero. Odd characteristic
   ensures opposite nonzero images have distinct preimages. A single zero-fibre
   point is allowed. The missing support forces variation at least
   $(p^r-1)/(2p^r)\ge1/3$ for every retained seed, ruling out size at least
   $p^{r+s}$. The report also supplies the lower estimates needed for the
   abstract's two-sided group exponents.

   For fixed digit residues the unreduced digit sums have at most two choices
   each. Their weighted sum determines the integer sum including the top carry,
   so the factor $2^{2r}$ suffices. Every group edge survives in the integer
   graph on the retained vertices. Extra edges can only reduce independence.
   Trimming to the distinct-pair range preserves this inclusion even for $N=M$.

   For $L=\log N$, $w=\log L$ the prime choice gives $\lambda=(L/w)^{1/3}+O(1)$
   for every large $N$. The ceiling yields $L/2\le r\lambda<L/2+\lambda$. Here
   $u=O(\lambda)$ and $u^2\log(2+u)=O(L^{2/3}w^{1/3})=o(r\lambda)$. The design
   cost $\sqrt{L\lambda}+\lambda^2\log\lambda$, the overheads
   $d\lambda,s\lambda$ and the carry cost $2r\log2$ are all $O(L^{2/3}w^{1/3})$
   uniformly. Adding the bounds costs at most another $\log 2$ in the logarithm.
   The upper envelope increases eventually, so replacing $N$ by $n$ is safe. The
   lower scale transfers by $N\log N\sim n\log n$. These estimates yield
   $c\sqrt{n\log n}\le f(n)\le n^{1/2+C(\log\log n/\log n)^{1/3}}$ for absolute
   positive $c,C$. One palette works against all admissible sets at each
   sufficiently large $n$, and $\log f(n)/\log n\to1/2$. The review correctly
   distinguishes this qualitative consequence from a converse to the
   quantitative rate in Remark 1.2.

## External boundaries and limits

I checked Alon, Krivelevich and Sudakov, *Coloring graphs with sparse
neighborhoods*, the supplied `logf4.pdf` edition, Theorem 1.1 on p. 1 with the
admissible-range discussion on p. 2. The displayed theorem omits an explicit
range for $F$. The review uses only the conservative range above. Halving
$F=b^2$ at large $b$ loses at most a factor two in the logarithm, and bounded
cases allow greedy coloring. Independently, p. 2, Theorem 2.1 with
$\epsilon=1/28$ suffices in the essential middle range since $b^{8/7}\le N$
eventually. These are statement-level checks. No proof of the coloring results
was audited.

The supplied Pinsker convention and the ball inequality are justified directly
for the needed cases. Both uses of Bertrand's postulate have integer arguments
greater than one and require only the supplied strict interval. I did not verify
the books [9]–[10]. Wang pp. 1–2 and reference [3] on p. 15 support the Choi
attribution at secondary-source depth only. No historical estimate enters the
proof.

This grade covers the private frozen written-proof review alone. It makes no
finding about a formalization, later text, primary historical sources or durable
filing in a repository. The report is named relative to this packet. No
repository standing has been edited.
