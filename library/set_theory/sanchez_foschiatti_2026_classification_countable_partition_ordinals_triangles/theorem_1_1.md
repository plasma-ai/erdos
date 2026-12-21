---
name: set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1
title: Theorem 1.1 on countable partition ordinals for triangles
desc: |
  The draft claims that in the three-term case the partition relation
  holds exactly when each Cantor summand is one or an epsilon number.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/_index|The 15 December draft]],
`english/partition-ordinals.tex`, §1, Theorem 1.1, and
`lean/nucleo/Nucleo592.lean`, `Erdos592.erdos_592`.

**Statement.** For countable $\beta$ the draft claims that
$\omega^\beta\to(\omega^\beta,3)^2$ holds precisely in the following
cases, answering [[../wiki/problems/set_theory/E0592/_index|Problem 592]].

- $\beta\le 2$.
- $\beta=\omega^\gamma$ and $\gamma$ has one or two terms in expanded
  Cantor normal form.
- $\beta=\omega^\gamma$ and $\gamma$ has three such terms, each equal to
  $1$ or to some $\varepsilon$ with $\omega^\varepsilon=\varepsilon$.

The terms are powers of $\omega$ in nonincreasing order, repeated according
to their coefficients. The Lean definition checks the exponents of the
three terms for zero or a fixed point. This gives the same test since
$\omega^\xi=1$ exactly for $\xi=0$, and strict increase gives
$\omega^{\omega^\xi}=\omega^\xi$ exactly when $\omega^\xi=\xi$.

**Proof pointer.** Sections 2–3 use interlacing and the order of branching
points to force a blue edge in every full copy without a blue triangle
when one exponent satisfies $0<\xi<\omega^\xi$. Sections 4–10 use finite
records to coordinate three plays and extract a red copy in the remaining
three-term cases. The bound of 15 on coordination cost in §4 is the subject
of the certificate argument in §11.

**Read status.** Claims checked on 2026-12-20 against the source TeX, the
Lean answer and theorem and the predicate printed in `teorema.txt`.
The proof outline and the finite lemma were read. No proof, certificate
or replay was checked here.
