---
name: problems/additive_bases/E0326/claims/evidence/verify/whole_claim/grade
title: "Grade of the written review for Problem 326"
desc: |
  The grader gave the review a PASS for Theorem 1.1 and its application
  to Problem 326, subject to the integer choices and probability bounds.
created: 2026-12-22T03:49:40Z
updated: 2026-12-22T03:49:40Z
---

# Grade of the written review for Problem 326

***

**PASS.** I uphold the verdict **refutation-failed** in [report.md](report.md)
for Theorem 1.1, its enumeration consequence and the affirmative answer to
the frozen Statement. The review meets the whole-claim contract. The
integer choices and exact finite probability bounds in the report are
essential qualifications to this finding.

## Subject and independence

On 2026-12-22 UTC I graded the final report saved at 03:43:30 UTC.
I am the independent mathematical grader (GPT-6), in a fresh context,
distinct from the author and the reviewer. I had no part in the
construction or review. I read only this report and the packet frozen
at 03:38:05 UTC on that date. I examined these materials directly.

- [subject.md](../../assets/whole_claim/subject.md) gives the Statement
  and Formulation of
  **wiki/problems/additive_bases/E0326/_index.md**, the Claim extract of
  **wiki/problems/additive_bases/E0326/claims/2026_05_20_bhalla.md** and
  the source excerpts from **theorem_1_1.md** and **_index.md** in the
  directory **bhalla_2026_regularly_thin_minimal_asymptotic_basis_order**
  under **library/additive_bases/**.
- The supplied PDF is the full 17-page manuscript linked on
  14 June 2026. I also checked the two historical extracts on p. 47
  and p. 48 and the contract in
  [verification.md](../../../../../../../../docs/verification.md).

The reviewer (GPT-6) records an isolated assignment to refute the whole
claim, no role in its construction or prior use, the unchanged extraction
read and no excluded exposure. The packet contains the mathematical
subject and its provenance. I found no indication of a prior verdict,
private advocacy or outside input directing the attacks. I accept that
independence record on the evidence supplied. I received no such material
myself.

## Contract and scope

The restatement preserves eventual coverage by two positive integers in
the set, repetitions allowed, minimality against every proper subset,
the bounded error for all large real arguments and the full positive
limit. The two historical extracts support the reported distinction
between the earlier question about every integer and the minimal-basis
question. The subset consequence follows under the stated asymptotic
convention. No assertion about all small sums is needed.

The report addresses each of the ten problem-specific checklist items,
the canonical modes and the named patterns. It gives three independent
derivations, a strongest attack with an exact witness, and the remaining
induction and consequences. I find the stated exclusions justified.
The construction uses elementary finite counting and probability, with
no computations to rerun. The proof and its consequences consume no
native claims, pending premises or external theorems. The manuscript is
the proof under examination. Its historical citations supply no step.

## Independent checks of the deductions

1. **Protected sums, pp. 2–7.** All subsets as layers suffice in Lemma 2.1.
   For each new offset, at most two forbidden intervals per earlier
   offset and protected value account for both orientations. Spacing
   costs one further interval per earlier offset. Once offsets are fixed,
   the same-side equations have coefficients $\pm2$ in the separation
   parameter, including on the diagonal. For odd $N$ the two same-side
   centres sum to $N-1$ or $N+1$, which translates the respective
   forbidden intervals without changing their lengths. The ranges on
   p. 4 leave slack proportional to $L$ against a bounded number of
   rounding losses. All these exclusions hold before the shifts are
   chosen.

   A surviving protected sum would have two surviving labels. Only
   opposite sides in one copy remain possible. Even for an external
   protected value below $N$, reduction modulo $p$ forces the residue
   and then the diagonal. That pair lost a label in the same copy.
   Conversely a required target shares both indices with no protected
   value, so the layer conditions to save its two labels are compatible.
   This resolves collisions of integer values across copies.

2. **Lattice and probability, pp. 6–8.** The report's odd-$N$ example
   really has bad shifts 0 and 1 among $2m+1$ choices. The printed
   denominator is too large. With the exact count
   $2\lfloor\tau L\rfloor+1$, the failure bound per target is at most
   $(2C_F\sqrt L/(2\lfloor\tau L\rfloor+1))^4$. Summing over the block
   gives $O_{C_F,\tau}(L^{-1})$.

   At $T=(200m+1)^2$ the report's fixed $\delta=1/200$ leaves
   $3\delta T$ nonintegral. For any large integer $T$, put
   $h=\lfloor T/200\rfloor$, use $A=3h$, $G=100$ and $\gamma=10^{-6}$.
   Then $h\ge T/400$ and $(4G+10)H<h$. With $p^2\le4H$, all lower
   points lie between $T-4h-4H$ and $T-2h+(4G+4)H$, strictly inside
   $(T/2,T)$. All upper points lie between $T+2h-(4G+1)H$ and
   $T+4h+4H$, strictly inside $(T,2T)$. The opposite integer shifts
   cancel exactly. Division of $0\le t<2H$ by $p$ gives a permitted
   diagonal $d=\lfloor t/p\rfloor-(t\bmod p)$. Each pair fails in all
   copies with probability at most $(C_F\sqrt T/(2h+1))^4$, and there
   are $O(T)$ pairs. Only independence across copies for a fixed pair
   is used. The spacings $p,p+1$ give the required per-shell bound,
   uniformly in $C_F$. Even fixed $\delta$ suffices for the theorem
   by choosing the allowed square heights as in the report.

3. **Capacity, pp. 9–16.** I checked the risk that the minimum block
   length might require a future choice to change an earlier height.
   For $W=X_{j-1}$, $X=X_j$ and $u=\min(N-2W,H_j)$, the merged length
   lies between $\mu u/20$ and $\mu u$. The minimum $u$ is
   $H_{j-1}$, so one fixed lower bound on $X_0$ works throughout.
   The strict slack in $D\mu<1/100$ absorbs the half-unit centre error.
   At a fixed point $x$ the uncapped starts have $N-2W$ in a ratio
   at most $51/49$ and increase geometrically. The capped centres are
   separated by at least $\mu H_j/40$. A window hitting shell $r$
   has $L\gg r^2$ since $W=O_\gamma(H_{j-1})$ and $X=O_\gamma(H_j)$.
   Thus a large shell meets only windows containing its first or last
   integer. Pointwise overlap and (B5) now bound the entire contribution.

   Square heights prevent a shell from straddling a closure. Only the
   preceding upper seam can carry over, with at most one initial point
   at $X_0$ in the first boundary shell. Upper points lie below $2X$,
   below the following height. The resulting forced bound precedes the
   choice of density. Under the ensuing shell cap $C^*$, any interval
   of length $Y\ge1$ meets at most $2+\sqrt Y$ positive square shells
   after clipping. This gives the required forbidden-set bounds before
   each insertion and costs at most $C^*(2+\sqrt{2r+1})$ reflected
   points in smoothing. Occupied points, the midpoint and the frozen
   boundary still leave a choice for every unfilled slot at large $r$.
   Updating after each addition covers pairs spanning distinct shells.
   Thus no estimate assumes future placement success.

4. **Composition, pp. 13–17.** The old maximum is below $X/10$.
   Property (B2) prevents two points of the new block from summing to
   $X$. Properties (B3) and (B6) prevent a new point and an existing
   point from doing so. Lower seam points exceed $X/2$ and avoid old
   partners. The new release $b=X-a>9X/10$ forces partner $a$.
   Smoothing preserves this unordered representation, and every later
   point exceeds $X$. The ordinary and seam intervals join exactly at
   $2X-H$ and the next ordinary interval starts at $2X+H$. Release
   restores the sole omitted value. The growing union covers the tail.
   Each permanent list index recurs in arbitrarily late triangular rows,
   giving unbounded distinct witnesses for every omitted element.

   With $R=\lfloor\sqrt x\rfloor$, the complete large shells contribute
   $\lfloor CR\rfloor-\lfloor Cr_*\rfloor$. The partial shell costs at
   most $\lceil C\rceil$, even at a square. Substitution at $a_k$ gives
   $a_k=C^{-2}k^2+O(k)$ and hence the requested limit.

## Limits of the finding

The report correctly rejects the abstract's general converse. Its
alternative integer targets add one point on each square-indexed shell,
preserve the uniform capacity margins and accumulate $\sqrt R+O(1)$
additional points. The enumeration limit survives that unbounded error.
The p. 9 smoothing lemma also needs occupancy at most the target. The
report's four-point example shows why the abbreviated source summary
alone would be insufficient. The construction proves the missing
condition before using it. Only positive large shell indices are needed.

This pass covers the written theorem and its application with the
reported justifications. It does not endorse the incorrect intermediate
formulas, assert public acceptance or certify a formalization. The PDF
and image paths supplied to me are packet aliases. Their mapping to durable
repository assets and any standing text outside the extraction were
outside this assignment. I assign no native claim tier.
