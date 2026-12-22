---
name: problems/set_systems/E0701/claims/evidence/verify/whole_claim/report
title: "Problem 701 — review of the spectral proof"
desc: |
  Review for Problem 701. The proof covers the finite modified statement with
  a nonempty ambient set. Intersections include each member paired with
  itself.
created: 2026-12-22T02:43:23Z
updated: 2026-12-22T02:43:23Z
---

# Problem 701 — review of the spectral proof

***

## Subject and independence

I examined the extraction frozen on 2026-12-22 at 02:32:25 UTC on
2026-12-22 at 02:33 UTC. I was the independent mathematical reviewer
(GPT-6), charged to refute the argument. I had no role in constructing
the proof and had never worked from it. The subject comprises

- `wiki/problems/set_systems/E0701/_index.md`, modified Statement,
  Formulation and the nonempty ground set and intersection conventions.
- `wiki/problems/set_systems/E0701/claims/2026_09_23_ellis_filmus_friedgut.md`,
  Claim, including the spectral inequalities.
- The full section “Reconstruction of the spectral argument” in the
  Problem 701 extraction, following the Claim. The extraction gives this
  section no separate repository path.

I read exactly the two supplied `subject.md` files for Problems 701 and
769 and the two corresponding `verification.md` contracts. Those were
the only allowed readings. The other problem supplies no premise. I
worked in a fresh context from the fixed excerpts throughout, with no
change to the subject, access to a working tree, outside search,
authorship discussion, prior review or standing information. No excluded
material reached me. The derivations below contain the independent checks.
There are no computational inputs or programs.

## Restatement

For every nonempty finite ground set $V$ and every downward closed
$D\subseteq 2^V$, there is one $i\in V$ such that every $I\subseteq D$
with $A\cap B\ne\varnothing$ for **all** $A,B\in I$, even equal ones,
satisfies $|I|\le |S_i|$, where $S_i=\{A\in D:i\in A\}$. Therefore the
maximum intersecting size is attained by a star. There is no assertion
that every maximizer is a star.

For each such $I$, the intermediate claims concern the principal
submatrix indexed by $D$ of the Fourier representation of multiplication
by $h=1_U-1_U(\,\cdot\,^c)$ on the full cube. Here $U$ is the full upset
of $I$. The multiplicities at $+1$ and $-1$ are each at least $|I|$.
The sum of squares of the matrix entries lies between $2|I|$ and the
largest overlap of $D$ with a nontrivial symmetric-difference translate,
which is at most twice the largest star size.

## Weakest steps

1. **Which eigenvectors survive projection?** Let $W$ be the span of the
   characters indexed by $D$. For $A\in I$ the two functions
   $$
   f_A(X)=2^{-|A|}\prod_{i\in A}(1-\chi_{\{i\}}(X)),\qquad
   g_A(X)=2^{-|A|}\prod_{i\in A}(1+\chi_{\{i\}}(X))
   $$
   indicate $A\subseteq X$ and $A\subseteq V\setminus X$, respectively.
   Both products expand on subsets of $A$, so both belong to $W$. This
   uses downward closure and requires no closure of $D$ under complements.
   If $X$ and its complement both lay in $U$, the witnessing members of
   $I$ would be disjoint. Thus $hf_A=f_A$ and $hg_A=-g_A$, already
   in $W$. Projecting back to $W$ preserves both identities, even if
   multiplication takes other vectors outside $W$.

2. **Multiplicity and the factor two.** In a nonzero linear relation
   among the $f_A$, evaluating at an inclusion-minimal index with
   nonzero coefficient leaves just that coefficient. This is impossible.
   The bijection $X\mapsto X^c$ carries this independent list to the
   $g_A$. The two spans are orthogonal by disjoint support. Choose
   orthonormal bases of both and complete to one of $W$. In that basis
   the sum of squared image norms of the compressed operator is at least
   $2|I|$. This sum is the trace of $H^*H$, equal to the trace of $H^2$
   because multiplication by a real function and its orthogonal
   compression are self-adjoint. This avoids counting nonorthogonal
   eigenvectors as if they already formed an orthonormal list.

3. **Upper bound in star units.** Under uniform measure, products of
   characters correspond to symmetric differences. Every nonconstant
   character has mean zero by toggling one of its coordinates. This
   gives a full orthonormal basis by dimension, and the matrix entry
   is $\mathbb E[h\chi_{A\triangle B}]$. Hence Parseval gives total
   squared Fourier mass $\mathbb E h^2\le1$. The constant coefficient
   vanishes because complement reverses the sign. For fixed
   $T\ne\varnothing$, every ordered pair with difference $T$ is
   determined by its first set in $D\cap(D\triangle T)$, writing
   $D\triangle T$ for translation. The swap involution has no fixed
   point. For any fixed $i\in T$ each orbit selects a distinct first
   set containing $i$. Thus the number of ordered pairs is at most
   $2|S_i|$. Summing with weights $\widehat h(T)^2$ first bounds the
   trace by the maximum overlap, then by $2\max_i|S_i|$. The index
   used within a translate may depend on $T$. The final maximum depends
   only on $D$ and $V$.

## Strongest attack

I tested whether the negative part of the multiplier could refer just
to complements of members of $I$. Take $V=\{1,2\}$,
$D=\{\varnothing,\{1\}\}$ and $I=\{\{1\}\}$. Under that reading the
values at $\varnothing,\{1\},\{2\},V$ would be $0,1,-1,1$. The compressed
matrix would have diagonal $1/4$ and off-diagonal $-3/4$, with eigenvalues
$1,-1/2$ and trace of its square $5/4<2$. Thus this reading really does
break the proof. The reconstruction explicitly takes complements of
all members of $U$, giving $-1,1,-1,1$ instead. The matrix then has
diagonal zero and off-diagonal $-1$. The attack fails against the
specified formula. Likewise the word “restricted” in the Claim is
justified as taking the principal submatrix, as the reconstruction
specifies. The argument never requires invariance of the whole span.

## Checklist

- **Quantifiers and scope — satisfied.** The proof applies to every
  admissible $I$ without an exceptional set. A maximizing index exists
  even for $D=\varnothing$ or $D=\{\varnothing\}$. Then only $I=\varnothing$
  qualifies and every star has size zero. Allowing a vacuously
  intersecting singleton $\{\varnothing\}$ would refute the latter
  case, and an empty ground set would preclude choosing an index. Both
  are excluded. A one-element ground set poses no exception.
- **Circularity — absent.** Neither the eigenvectors nor the orbit count
  assumes star optimality. No induction or termination assumption occurs.
- **Model and convention changes — satisfied.** The full cube is the
  function domain and $D$ indexes the compressed basis. The product
  expansion proves the transfer for actual sets. There is no replacement
  by a relaxed model, convergence argument or axiom-class comparison.
- **Finite and statistical overreach — absent.** The expectations are
  exact finite sums. No heuristic, correlated sampling, density
  argument or extrapolation from examples enters.
- **Uniformity — satisfied.** The bounds $1$ for squared mass and $2$
  for ordered pairs per orbit hold for every finite dimension and every
  family. There is no exchange of infinite sums or limits.
- **Extremal conclusions — satisfied.** Each star is intersecting,
  including the empty star. The bound for every $I$ and attainment by
  the maximizing star establish equality of the two maxima in cardinality.
- **Consequences and composition — satisfied.** Both multiplicities,
  the lower trace bound, both upper inequalities and the final common
  choice of center follow separately above. No additional realizability
  or boundedness assumption is needed beyond finiteness and heredity.
- **Computation — inapplicable.** No numerical enclosure, stopping cap,
  test harness or machine certificate is used.
- **Reproduction — inapplicable to code.** There are no rerun claims,
  generator outputs or caches. The test matrix and symbolic checks are
  given here.
- **Source and verdict fidelity — mathematical comparison satisfied,
  external attribution unchecked.** The stated conventions and
  inequalities were checked against the supplied reconstruction. No
  verifier ruling was supplied or used. The source boundary below
  applies. The verdict is spelled out in full.

## Premises and limits

No native result or ledger row is consumed. The finite character
calculation, trace identity and elementary dimension arguments suffice.
The convention attributed to Chvátal, *Intersecting families of edges in
hypergraphs having the hereditary property* (1974), §2, is explicit in
the Formulation. I used it as a definition. That source is **unread**.

The Claim attributes the maximum-star theorem and spectral argument to
Ellis, Filmus and Friedgut, *Chvátal's conjecture: a proof from The Book*,
arXiv:2609.28404v2, Theorem 1. That version is **unread**. I checked the
entire provided reconstruction, without using the cited theorem as a
premise. The attribution, precise wording in that version and agreement
of its proof with this reconstruction remain unchecked. No verdict on
the original paper or on a different formulation follows.

## Verdict

**refutation-failed** for the supplied mathematical reconstruction,
its spectral bounds and its resolution of the modified Statement under
the specified conventions. The external source attributions remain open.
This is a mathematical review only.
