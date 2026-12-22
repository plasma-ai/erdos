# Mathematical subject for Problem 592

Frozen 2026-12-22T06:14:01Z. The guide is docs/verification.md as read on 22 December 2026.

Source JoaFoschiatti/erdos-592-palomar at
61f09883ff124fd1f89a752eedf6a4b7effb2203. Project root ., toolchain
leanprover/lean4:v4.37.0. The comparison files are Challenge.lean
and comparator.json at the root.

The declaration Erdos592.erdos_592 is in Challenge.lean, lines
62–64, and in Solution.lean, lines 30–31. The predicate is in
Challenge.lean and Ordinal592/Ramsey.lean. The answer is in
Challenge.lean and Solution.lean.

Source wiki/problems/set_theory/E0592/_index.md lines 25–27
and the reading in lines 29–31 up to the parenthesis.

**Statement.** Determine which countable ordinals $\beta$ have the property
that, if $\alpha=\omega^{^\beta}$, then in any red/blue colouring of the edges
of $K_\alpha$ there is either a red $K_\alpha$ or a blue $K_3$.

**Formulation.** The erdosproblems.com statement, reproduced above, prints the
exponent of $\alpha$ as `\omega^{^\beta}`, a typo: the erdosproblems.com
commentary reads the question with $\alpha=\omega^\beta$.

Source wiki/problems/set_theory/E0592/claims/2026_12_15_sanchez_foschiatti.md lines 34–39

**Claim.** For countable $\beta$, the draft claims
$\omega^\beta\to(\omega^\beta,3)^2$ exactly when $\beta\le2$ or
$\beta=\omega^\gamma$ with one or two Cantor terms in $\gamma$, or
three terms each equal to $1$ or an epsilon number. Multiplicity counts.
This answers [[problems/set_theory/E0592/_index|Problem 592]] in
the reading $\alpha=\omega^\beta$.

Source library/set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1.md
lines 18–29 through the convention on multiplicity.

**Statement.** For countable $\beta$ the draft claims that
$\omega^\beta\to(\omega^\beta,3)^2$ holds precisely in the following
cases, answering [[../wiki/problems/set_theory/E0592/_index|Problem 592]].

- $\beta\le 2$.
- $\beta=\omega^\gamma$ and $\gamma$ has one or two terms in expanded
  Cantor normal form.
- $\beta=\omega^\gamma$ and $\gamma$ has three such terms, each equal to
  $1$ or to some $\varepsilon$ with $\omega^\varepsilon=\varepsilon$.

The terms are powers of $\omega$ in nonincreasing order, repeated according
to their coefficients.
