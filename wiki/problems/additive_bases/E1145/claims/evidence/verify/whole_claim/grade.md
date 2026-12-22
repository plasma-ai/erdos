---
name: problems/additive_bases/E1145/claims/evidence/verify/whole_claim/grade
title: "Problem 1145 — grade of the written-proof review"
desc: |
  Grade for Problem 1145. The same two positive sequences meet all three
  bounds. The argument covers the ordered count.
created: 2026-12-22T04:27:39Z
updated: 2026-12-22T04:27:39Z
---

# Problem 1145 — grade of the written-proof review

***

**PASS** for the independence and whole-claim report contract of
`report.md` (2026-12-22 at 04:24:42 UTC). The reviewer examined the
subject on 2026-12-22 at 04:24:23 UTC. I accept **refutation-failed** for
Theorem 1.1 and its negative answer to the extracted question. The three
bounds hold simultaneously for the same two sets.

Graded at 2026-12-22 04:26:07 UTC by a fresh, isolated mathematical grader
(GPT-6), distinct from the reviewer (GPT-6) and the authors. I took no
part in constructing the subject or writing the review.

## Subject and independence

All packet paths here are relative to this grade. I used only
`verification.md`, `subject.md`, `howe.tex` and `report.md`. I checked the
report against the following material frozen on 2026-12-22 at 04:22:08 UTC.

- `wiki/problems/additive_bases/E1145/_index.md`, Statement and Formulation,
  reproduced in `subject.md` lines 6–19.
- `wiki/problems/additive_bases/E1145/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md`,
  Claim, reproduced in `subject.md` lines 21–28.
- *Balanced additive complements with bounded representation functions*,
  November 2026, `paper/erdos1145.tex` at the edition identified in
  `subject.md` lines 30–37, supplied as `howe.tex`. The ordered count and
  question are at lines 68–82, the theorem at 86–95 and its proof at
  105–541.

The reviewer records fresh isolation, no authorship, construction or
prior use, and reading just the three supplied inputs before writing
the report. The reviewer reports no excluded communication, outside
search or change to the subject. The three input modification times
agree with the freeze. Their contents separate the question, claim,
source proof and rules from standing text, private advocacy and sibling
findings. The report's locators agree with the packet. Its attacks
arise directly from the proof. I find no evidence of contamination or
missing subject matter. This finding relies on the reviewer's account
and the packet. Neither outside activity nor fidelity to a remote copy
can be independently established from file times.

## Contract and dependencies

The restatement preserves infinitude, positivity, increasing order,
the direction of the square-root bound, the closed threshold and the
integer domain for the ordered count. The report gives all ten verdicts
required by the Erdos checklist at lines 45–90. It tests the quantifiers,
induction, passage from residues to integers, uniformity, bounds in the
claimed units, composition and source fidelity. There is no statistical
inference, finite extrapolation, software computation, gate or rerun
claim. The report explains those exclusions. Its three derivations at
lines 94–209 cover the essential deductions, and lines 211–225 give an
independent attempt to defeat coverage after selection.

I checked the theorem, proof and consequence for premises. Theorem 1.1
is the source result applied directly, with no input hypotheses. The
review reaches **proof verified** for that theorem in this edition.
The references at lines 83–84 and 97–103 supply background only. No
native claim, pending standing, external mathematical lemma requiring
source verification, or dependency order enters the argument. There
is no computational reproduction or second-cycle claim to grade.

## Mathematical checks

1. **Scales and separation.** At $k=3$ the pair $(p,q)$ is $(32,27)$.
   Minimality and parity give $p/2<q<p$. Since $p<3q<4p$, the next
   scales are $dp,3q$ with $d\in\{2,4\}$. Nested divisibility removes
   both long progression terms in a collision modulo the earlier $p_j$
   on side $A$, or $q_j$ on side $B$. The offset ranges span whole
   periods. The nine and four shift comparisons per earlier block
   exclude fractions at most $9(2/32)=9/16$ and $4(3/2)/27=2/9$,
   respectively. These are separate choices. Coprimality distinguishes
   the shifts within each side. The candidate maxima are bounded by
   $p^2+261pq+2q-1$ and $p^2+261pq+p-1$, both below $263p^2$.
   The minimum is at least $p^2$.

2. **Induction and matching.** A parent of size at most $1567$ cannot
   hold two children of size at least $785$. A safe child starts with
   at most $784$ points. Its parent receives at most $3\cdot261=783$
   candidates on side $A$ or $2\cdot261=522$ on side $B$, since each
   shift traverses each parent residue exactly $261$ times. Hence every
   retained subset of safe candidates preserves the bound for the full
   prefix. Unsafe children receive nothing. The half-open $y$ intervals
   have length $p/q\in(1,2)$ and partition $[0,p)$, so their integer
   counts $h$ are one or two. The shifts give at least two safe
   $A$ points per stock and at least one safe $B$ point per $y$. The
   larger mandatory count is at most $h$ and fits on both sides, even
   when both $B$ points with shift zero must survive. Unique division
   of the progression indices prevents reuse between stocks. From the
   empty prefix all choices can thus be made in advance of the target.

3. **Exact coverage and the attack.** The two inverse congruences fix
   $x,y$ in the required ranges and make $n-S$ divisible by $pq$ for
   $S=U+V+px+qy$. The excess $S-2p^2$ lies in $[0,2pq-2]$. Thus for
   $16p^2\le n\le256p^2$,
   $$
   12<14p/q-2+2/(pq)\le R=(n-S)/(pq)\le254p/q<508.
   $$
   The weaker integral range $12\le R\le507$ gives at least thirteen
   splits, since the count is $1+\min(R,520-R)$. Both indices stay
   in range and the unshifted summands add to $n$. The parent classes
   are fixed and the child steps $p,-q$ are units modulo $3,d$.
   In thirteen positions at most $5+7$ are lost. I also checked the
   reviewer's stronger adversarial test. In $3d$ consecutive positions
   every residue pair occurs once by coprimality. Removing one row and
   one column leaves at least $2(d-1)$ pairs, two or six. Both periods
   fit. Every surviving coordinate is mandatory in its own stock.
   The two coordinates need not be matched to each other. This rules
   out the proposed obstruction even at an interval endpoint.
   Nonemptiness and disjointness give infinitude on each side. The
   next left endpoint is at most $256p^2$, with equality for $d=4$.
   The scales diverge, so every integer from $16\cdot32^2=16384$
   onward is covered.

4. **Ordered representations.** The maximal block index $\ell$ of a
   representation satisfies $p_\ell^2\le n\le526p_\ell^2$. Six such
   indices would require $4^5=1024\le526$. For each of at most five
   indices the mixed cases use three earlier $B$ residues modulo
   $p_\ell$ and two earlier $A$ residues modulo $q_\ell$. Each earlier
   partner fixes the other summand. This uses the cap for the entire
   prefix exactly once per residue. In the same block each of six
   shift pairs permits at most $261$ choices, since distinct solutions
   have $X$ separated by at least $q$ in a span $261q-1$. These cases
   exhaust ordered pairs even if the sets intersect. The bound is
   $5(3\cdot1567+2\cdot1567+6\cdot261)=5\cdot9401=47005$.
   Nonpositive targets have no representations.

5. **Ranks and consequence.** Cancellation of $pqt$ and
   $0\le qy-px<p$ give matched distance at most
   $(p-1)+(p-1)+2q+p<5p$. Both coordinates are at least $p^2$.
   The block bijections therefore give a global bijection bounding the
   distance by five times either square root. Applying the increasing
   function $z+5\sqrt z$ to bounds for the first $i$ images and inverse
   images yields $b_i\le a_i+5\sqrt{a_i}$ and $a_i\le b_i+5\sqrt{b_i}$.
   Splitting according to their order gives $|a_i-b_i|\le5\sqrt{b_i}$
   for every $i\ge1$ without any ordering assumption on blocks.
   Since $b_i\ge i$, the ratio error is at most $5/\sqrt i$. The
   ordered count has limsup in $[1,47005]$, contradicting the proposed
   implication exactly as formulated.

I found no unsupported essential deduction. Section 7 is context only.
Its finite extension check is consistent, including the eventual
interpretation of the ratio when both first terms are zero. This
grade covers the written mathematics as supplied. It does not
establish historical priority, website wording, another edition, formal
verification, durable repository filing or a native claim tier.
