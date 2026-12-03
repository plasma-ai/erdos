---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/width_classification
title: The density criterion for clustering under growing widths
desc: |
  A nonnegative function clusters, in the growing-width reading of Problem
  122, exactly when for every count bound some fixed minimum width and scale
  give an obstruction set of positive upper density; stated and proved in the
  separate Lean formalization.
created: 2026-12-02T23:15:00Z
updated: 2026-12-03T00:08:46Z
---

***

## Statement

Let $f$ be a real-valued function on the positive integers with $f(n)\ge0$ for
every $n\ge1$.

**Hits.** For real $x$ and $h$, $Q_f(x,h)$ is the number of integers $n\ge1$
with $x<n+f(n)<x+h$. Each $n$ counts once, even when several have the same
value $n+f(n)$.

**Density zero.** A set $S$ of natural numbers has natural density zero if for
every $k$ there is $N$ with $k\,\lvert S\cap[0,n)\rvert\le n$ for every
$n\ge N$.

**Admissible widths.** $F:\mathbb R\to\mathbb R$ is admissible for $f$ if
$F(x)>0$ for every $x>0$; for every $L$ there is $N$ with $F(x)\ge L$ for every
real $x\ge N$; and there is one set $S$ of natural density zero such that for
every natural number $m$ there is $N$ with $mF(u)\le f(u)$ for every integer
$u\ge N$ outside $S$.

**Clustering.** $f$ clusters if for every admissible $F$ and all natural
numbers $C$ and $N$ there is a real $x\ge N$ with $Q_f(x,F(x))>C\,F(x)$.

**The criterion.** For natural numbers $C$, $L$ and $m$ let $E(C,L,m)$ be the
set of natural numbers $u$ such that every natural number $w$ with $L\le w$
and $mw\le f(u)$ has $Q_f(u,w)>Cw$. A $u$ with no such $w$ belongs to
$E(C,L,m)$.

**Theorem.** $f$ clusters if and only if for every $C\ge2$ there are
$L,m\ge1$ such that $E(C,L,m)$ does not have natural density zero.

When no width is admissible for $f$, as when $f$ is bounded, $f$ clusters
vacuously, and the theorem then says that the criterion holds.

**Source.** The separate formalization identified on the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/_index|source card]]:
`Solution.lean` exports `Erdos122.width_classification`, with the definitions
`DensityZero`, `hits`, `Admissible`, `Clustering`, `obstructions` and
`Criterion` of `Challenge.lean`. There $f$ is a function on the natural
numbers and the hypothesis is $f(n)\ge0$ for $n>0$; the value $f(0)$ does not
enter the count of hits and enters $E$ only through the one element $u=0$,
which does not affect density. `hits` searches the indices up to
$\lceil x+h\rceil$, which contain every hit when $f$ is nonnegative.

**Proof pointer.** `Erdos122/Rounding.lean` and `Erdos122/Extension.lean` show
that clustering fails exactly when an integer counterexample exists: integer
widths at integer starts that grow, are small against $f$ off a set of density
zero and give at most $C$ hits per unit of width. `Erdos122/Necessity.lean`
shows that such a counterexample defeats the criterion, and
`Erdos122/Diagonal.lean` and `Erdos122/Selection.lean` build one when the
criterion fails. `Erdos122/Classification.lean` assembles the equivalence.
Sections 1 to 4 of the project's `blueprint/proof.md` give the prose proof.

**Read depth.** Claims checked: the target statement and the six definitions
were read clause by clause in `Challenge.lean` on 2026-12-02 against the
Statement above. The proof was not read line by line. The
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure. The
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-03. Together they support acceptance of
this external result, with no numerical tier.

**Bears on.**

- [[../wiki/problems/arithmetic_functions/E0122/_index|Problem 122]]: a
  necessary and sufficient condition for the property of the modified
  Statement, in the reading with real locations and one exceptional set of
  density zero. It does not address the erdosproblems.com wording.
