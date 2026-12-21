---
name: polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction
desc: |
  A Lean development by peilinliu66-dev claims the qualitative obstruction
  to robust polynomial interpolation for arbitrary indexed nodes, using a
  finite obstruction for entire functions.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction

[[polynomials/_index|..]]

[[polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction/erdos_1133|erdos_1133]]: The Lean theorem states that for every norm bound, some bounded labels
force every polynomial matching almost all indices to exceed the bound
if its degree is below $(1+\epsilon)n$.

***

Account peilinliu66-dev, *JSP-000940 / Erdős 1133*, Lean 4.33.0,
[the version submitted](https://github.com/peilinliu66-dev/jsp940-erdos1133-formalization/tree/83ab7d38a4abbdfc1c9509cfbb7b49514cca217e)
in
[Justin Sun Prize submission 4589](https://github.com/TheJustinSunPrize/awards/pull/4589)
on 28 September 2026. The README credits the account with the formalization
and Codex with assistance. The repository's `LICENSE` gives Apache-2.0
(read 20 December 2026). No file of this source is held.

The development states the qualitative result in
[[../wiki/problems/polynomials/E1133/_index|Problem 1133]] as
[[polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction/erdos_1133|Erdos1133.erdos_1133]].
It credits the April note posted by Chojecki (Theorem 1.1 and Proposition
3.1) and Yang's manuscript (Lemma 3.2 and Section 4). The proof guide
describes a finite interpolation obstruction following Olevskii and
Ulanovskii. It uses Fourier estimates and localized entire functions from
the same account's Problem 1152 formalization, included here under
`Erdos1152/V5/`.

**Read status.** Claims checked. The final statement and proof steps, the
README and the proof guide were read. The README reports a successful
build and axiom check on 28 September 2026. No proof was built or replayed
here.
