---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/statement_fidelity/report
title: "Problem 117 statement fidelity"
desc: |
  Review for Problem 117. The four statements together give the full claimed
  logarithmic estimate and root limit for the unrestricted group class,
  including infinite groups. The auxiliary statements give the least universal
  bound and its independence of the universe. Optimality of the error and
  exact values for general indices fall outside the grade.
created: 2026-12-22T04:11:14Z
updated: 2026-12-22T04:11:14Z
---

# Problem 117 statement fidelity

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the frozen statements
on 2026-12-22 at 03:54 UTC. The freeze was 2026-12-22T03:50:33Z. The question
is whether all four selected types, with their definitions, give the stated
estimate and limit for the least universal Abelian subgroup cover bound.

I had a fresh context, no role in authorship and no prior work on the subject.
I read only the supplied extraction, unchanged, including the mathematical
excerpts, the challenge, the configuration, the verification guide
(`docs/verification.md`) and the license heading. No excluded communications,
other reviews, outside search or working tree material entered this review.
The analysis below is mathematical and uses no computational evidence.

The card directory is
`library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/`.
The examined files there are `evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`. I compared them with the
following frozen excerpts.

- `wiki/problems/group_theory/E0117/_index.md`, lines 25–29, and
  `wiki/problems/group_theory/E0117/claims/2026_08_18_lecomte.md`, lines
  51–62 through the first sentence of line 62.
- `erdos_117_sharp_asymptotic.md`, lines 13–24, and
  `erdos_117_root_limit.md`, lines 13–18, relative to the card.

The source locators supplied for `haoruilee/jsp-000125-lean` at the revision
identified in `Challenge.lean` lines 18–20 are `JSP000125/Defs.lean` lines
44–45, 100–101, 109–111 and 172–174, `JSP000125/Main.lean` lines 1382–1384,
1428–1432 and 1472–1474, and `JSP000125/FiniteReduction.lean` line 798.
I assessed the challenge text, without independently reading those originals.

## Restatement and clause checks

`comparator.json` lines 2–10 select `Challenge` against `JSP000125.Main`
and name exactly the four theorems below in namespace `JSP000125`. The
explicit definition list is empty. I traced the definitions used in their
types directly in `Challenge.lean`.

**Admissible groups.** At lines 29–30, `Erdos117Property` needs only a
multiplication. Lines 39–41 and 55–57 supply it from each quantified group
structure on each type in universe $u$. For every subset $S$, its extended
natural cardinality must exceed $n$ to trigger the condition. This includes
infinite sets, whose cardinality here is $\top$. Both witnesses belong to
$S$, differ and commute. Negating gives exactly a pairwise noncommuting set
of size greater than $n$. Even an infinite witness contains $n+1$ such
elements. For an admissible group the attainable sizes include 1 and are
bounded by $n$, so a largest size exists. This justifies $\omega(G)\le n$
without assuming a maximum for arbitrary infinite groups.

**Covers.** Lines 32–37 require actual subgroups whose elements commute in
the given group. For some natural $m\le k$, a family indexed by
`Fin m` covers each group element by at least one member. Overlaps are
allowed. Repetitions can be discarded, and any cover of at most $k$ members
can be enumerated this way. The whole group is allowed as a subgroup. The
family can depend on the group, while $k$ bounds every admissible group.

**Least bound and universe.** Write $B_u(n)$ for the set of such natural
bounds at lines 39–41 and $h_u(n)$ for `erdos117H`, its infimum in the
naturals. For every $u$ and every natural $n$, `erdos117H_isLeast`
(55–57) asserts both membership in $B_u(n)$ and comparison with every
member. `erdos117H_univ_eq` (60) gives $h_u(n)=h_0(n)$ for all the same
parameters. There are no finiteness or size hypotheses beyond universe
membership.

**Estimate.** In each universe `erdos_117_sharp_asymptotic` (43–47)
asserts that some real $C>0$ works for all natural $n\ge1$ in

$$
\left|\log_2 h_u(n)-n/2\right|
  \le C\sqrt n\, (\log_2(n+2))^3 .
$$

The argument of each logarithm and the division by two are real. This
includes every positive integer, even odd $n$. The cube applies to the
second logarithm. This matches the result page and implies the claim's
big-O estimate, since changing the fixed log base in the error costs a
constant factor.

**Limit.** In each universe `erdos_117_root_limit` (50–52) asserts
$h_u(n)^{1/n}\to\sqrt 2$ along all naturals tending to infinity.
The exponent of the real power is the real reciprocal of $n$. Totalized
division at zero affects only the initial term, which `Filter.atTop`
ignores.

## Strongest attack and critical implications

1. **An empty set of bounds could give a misleading number.** The natural
   infimum of the empty set defaults to zero. Even the totalized logarithm
   at zero would be a real value. The definition alone would therefore
   leave a gap. The membership half of `erdos117H_isLeast` excludes this
   failure. For $n\ge1$ the trivial group qualifies and no group admits
   an empty cover, so $h_u(n)\ge1$. At $n=1$ every pair must commute,
   so the least cover has size one. At $n=0$ the singleton containing
   the identity violates the condition for every group. All bounds work,
   the least is zero and the estimate excludes that index.
2. **A universal minimum might differ from the supremum in the claim.**
   For $n\ge1$, membership gives each admissible group a finite cover,
   hence a least cover size $a(G)\le h_u(n)$. Minimality means the bound
   $h_u(n)-1$ fails for some admissible group. Its $a(G)$ must equal
   $h_u(n)$, proving the supremum comparison in both directions. By
   `erdos117H_univ_eq`, the universe-zero value works in every universe,
   and a smaller value fails already in universe zero. This transfers
   the same constant $C$ from universe zero even though the existential
   binder lies inside each universe instance.
3. **The advertised consequence might exceed the estimate.** For positive
   $n$, dividing the error by $n$ leaves at most
   $C(\log_2(n+2))^3/\sqrt n$, which tends to zero by exponential
   domination of a cubic after setting $t=\log_2(n+2)$. Thus
   $\log_2 h_u(n)/n\to1/2$. Exponentiating continuously in base two gives
   precisely the asserted root limit. The limit alone would leave the error
   rate unspecified.

## Checklist and premises

- **Quantifiers, scope and uniformity.** They match, including infinite
  groups, the strict threshold, all positive indices and one constant
  independent of the index. There are no exceptional sets.
- **Model, conventions and extrema.** The group property, cover count,
  minimum and supremum agree by the translations above. No relaxation or
  averaging enters the limit.
- **Composition and circularity.** The two auxiliary statements supply
  the minimum and its universe independence. The estimate and limit concern
  that same function. No target assumes another as a hypothesis. The
  consequence was checked separately above. Proof dependencies and
  induction are outside this statement review.
- **Finite and statistical evidence, computation and reproduction.**
  Inapplicable. The boundary examples test interpretations only. No
  enumeration, probabilistic argument, numerical enclosure, harness,
  cached result or rerun assertion underlies this reading.
- **Source and verdict fidelity.** The comparison is to the excerpts
  listed above. No earlier verdict or external proof is a premise. I used
  the ordinary Lean and Mathlib meanings of the imported notation. No
  local claim standing or literature theorem is needed for this comparison.

## Verdict and limits

**Verdict on statement fidelity — refutation-failed.** Together the four targets
give the full stated asymptotic result for Problem 117 on its unrestricted
group class. They determine the leading exponential growth rate. The open
wording “as well as possible” supplies no criterion for an optimal error
term. Neither optimality of the remainder nor exact values for general
$n$ follow from these statements.

The challenge contains proof placeholders. This review establishes no
proof validity, agreement of the external solution's definitions or types
with the challenge, build result, kernel replay, grade or tier.
