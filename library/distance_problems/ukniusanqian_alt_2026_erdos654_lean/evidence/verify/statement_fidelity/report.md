---
name: distance_problems/ukniusanqian_alt_2026_erdos654_lean/evidence/verify/statement_fidelity/report
title: "Problem 654 — Statement fidelity of the plane distance bounds"
desc: |
  Review for Problem 654. The two targets disprove the near-linear estimate
  via orders divisible by four. They do not address the separate one-third
  bound.
created: 2026-12-22T03:10:26Z
updated: 2026-12-22T03:10:26Z
---

# Problem 654 — Statement fidelity of the plane distance bounds

***

## Subject and independence

**Verdict — refutation-failed on statement fidelity.** The two targets cover
the existential construction and the negative answer to the first question.
This is a partial answer to Problem 654. The types leave the weaker lower
bound and the general estimate open. They also leave the coordinates of the
witness unspecified.

The independent statement reviewer (GPT-6) worked in a fresh context, with
no role in constructing the subject or previously building on it. The
extraction was frozen at 02:38:58 UTC and examined at 02:40:37 UTC on
2026-12-22. The allowed and actual reading was `verification.md`,
`subject.md` and `Challenge.lean` for each of Problems 654, 1033 and 1139.
Only the unchanged Problem 654 extracts enter this comparison. There was
no outside search or exposure to author deliberations, proof material or
other verdicts.

The mathematical inputs were the following frozen sections and declarations.

- `wiki/problems/distance_problems/E0654/_index.md`, lines 28–43, and
  `wiki/problems/distance_problems/E0654/claims/2026_01_29_feng.md`,
  lines 69–71 and 88–89.
- `library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3.md`,
  lines 26–40, and
  `library/distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_654.md`,
  lines 25–30.
- Archive member `Challenge.lean`, registry `PALOMAR-2026-11-03-000009-v1`.
  In namespace `Erdos654` the definitions are `NoFourConcyclic` and
  `distinctDistancesFrom`. The targets are `Erdos654.erdos_654.variants.feng`
  and `Erdos654.erdos_654.parts.i`.

## Restatement

For every integer $m\ge10$, the first type requires a finite set $A$ of
exactly $4m$ distinct Euclidean plane points. Every four-element subset
fails to lie on a circle. For each $x\in A$, the number $D_A(x)$ of distinct
distances from $x$ to $A\setminus\{x\}$ is strictly less than $3m$.

The second type negates an eventual guarantee. Equivalently, some fixed
real $\varepsilon>0$ works for every natural cutoff $N$ in the following
sense. There exist $n\ge N$ and an admissible $n$-point set $A$ for which
every $x\in A$ satisfies $D_A(x)\le(1-\varepsilon)n$.

## Weakest links and strongest attack

**Geometry and counting.** The local plane uses the Euclidean norm on two
real coordinates. In that space a common sphere through four distinct
points has positive radius and is an ordinary circle. A line intersects
it in at most two points. Interpreting a line as a circle would exclude
the many collinear points in the displayed construction. The predicate
permits those lines. Coercing the finite set to a set preserves its
elements, and all its subsets are finite. Thus `ncard = 4` tests exactly
quadruples of distinct points. Erasing the center before taking the
distance image removes self-distance. Image cardinality counts a distance
shared by several points only once. Even if the problem's list notation
permits repetitions, any finite set here can be listed without repetitions
and still defeats the universal guarantee.

**Strongest attack — could the sparse orders or strict inequalities save
the asymptotic bound?** For any cutoff choose $m\ge\max(10,N)$ and take
$n=4m$. The largest distance count on the witness is at most $3m-1$.
Every guarantee $f(n)$, in particular the largest possible one, is at
most this maximum. Hence $f(4m)<3n/4$ at every indicated order.
Taking $\varepsilon=1/4$ contradicts even a non-strict eventual guarantee
at that threshold. A vanishing error must eventually be smaller than
$1/4$. More generally a non-strict bound for every positive error implies
the strict version at positive orders by halving the error. Neither the
strict sign nor the choice of a subsequence changes the negative answer.

**Witness specificity.** The source fixes $K=\{10,\ldots,m+9\}$ and the
signed powers of three and two on the two axes. Its Lemma 3 and Theorem 3
would supply both required properties of that set. The existential type
would also accept a translated witness. Translation preserves distances
and circles, but need not preserve the specified set. The type therefore
does not certify those assertions about the particular coordinates.
The second type alone also gives no particular orders or fraction.

## Checklist

- **Quantifiers and scope — matched.** The first target includes $m=10$.
  The second negates a universal statement with a cutoff depending on the
  error alone. Small or empty sets cannot defeat eventuality.
- **Circularity — absent in the transfer.** The bound on $f$ follows from
  the witness maximum without assuming either asymptotic answer. No
  induction or termination argument enters.
- **Model and conventions — matched.** The finite-set model, Euclidean
  circles and distinct distance counts give the objects checked above.
- **Finite and statistical overreach — absent.** The argument uses every
  $m\ge10$, with no sampling or density assumption.
- **Uniformity — matched.** The same error $1/4$ suffices beyond any
  cutoff. There is no claim of counterexamples at every large order.
- **Extremal conclusions — matched.** For $n\ge1$ admissible sets exist
  on a line. Their maximum counts range over a nonempty subset of
  $\{0,\ldots,n-1\}$, so the best guarantee is an attained minimum.
  The witness upper bound makes no assertion of sharpness.
- **Consequences and composition — limited as above.** Both targets match
  the Lean result page. They give the selected claim's two consequences.
  The bound $3n/4$ cannot rule out a lower bound of $(1/3+c)n$ for some
  small $c>0$.
- **Computation — inapplicable.** The checks use exact inequalities.
- **Reproduction — inapplicable.** No numerical run or cached result
  supports the comparison.
- **Source and verdict fidelity — matched within the extracts.** The
  coordinate-specific result and the existential result have different
  scopes. No prior ruling was used.

## Premises and limits

The comparison takes the usual mathematical meanings of the imported
Euclidean and finite-set operations and the natural-number tail filter.
It consumes no local theorem or external proof as established. The section
on the explicit construction was read at statement depth only. All
deductions above concern what the target types entail. The supplied
declarations have placeholder bodies. No solution, imported source,
toolchain, elaboration or kernel replay was examined.
