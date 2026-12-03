---
name: primes/mccorvie_2026_lean_formalization_masullo_music_primes
title: "mccorvie/riemann-masullo (2026): a community Lean formalization of Masullo's The Music of the Primes"
desc: |
  An unrefereed community Lean 4 formalization of Masullo's manuscript, read
  at one commit and not built here. Its main claim rests on a statement it
  leaves unproved and is not used. The library cites two definitions as
  statements (the Riemann hypothesis for Dedekind zeta functions and for
  unitary Hecke L-functions) and one theorem with a Lean proof in the
  development: the rational primes splitting completely in a number field
  have Dirichlet density 1/[L:Q], L its normal closure.
tags: []
sources: []
license: Apache-2.0
created: 2026-11-25T15:10:31Z
updated: 2026-11-26T00:14:25Z
---

# mccorvie/riemann-masullo (2026): a community Lean formalization of Masullo's The Music of the Primes

[[primes/_index|..]]

[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|dedekind_zeta_zeros_on_line]]: A Lean definition, stated and not proved: for every number field K, every
zero with 0 < Re s < 1 of any meromorphic continuation of the Dedekind zeta
function of K has real part 1/2. The development derives it only from a
statement it leaves unproved; the library cites only the definition, as a
reference form of a hypothesis.

[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/hecke_l_zeros_on_line|hecke_l_zeros_on_line]]: A Lean definition, stated and not proved: for every number field K and
every unitary Hecke character chi of K, every zero with 0 < Re s < 1 of any
meromorphic continuation of L(s, chi) has real part 1/2. The development
derives it only from a statement it leaves unproved; the library cites
only the definition, as a reference form of a hypothesis.

[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/tendsto_split_prime_ideal_zeta_sum_div|tendsto_split_prime_ideal_zeta_sum_div]]: For every number field F with normal closure L over Q, the rational primes
that split completely in F have Dirichlet density 1/[L:Q], and by the
companion theorem there are infinitely many. The development contains a
Lean proof of both, independent of its main claim; it was read as text
with its import closure and not built here.

***

A community Lean 4 formalization of Alessandro Maria Masullo's manuscript
*The Music of the Primes*, public at
<https://github.com/mccorvie/riemann-masullo> and read at its commit
`72a10ffc48c00276d45acb98b24a10816b253c54` of 2026-11-25. It is an outside
development, unrefereed, and nothing of it was built here. Its main claim,
the generalized Riemann hypothesis for the Hecke $L$-functions of every
number field, rests on one statement that the development leaves unproved;
this library does not use that claim or anything derived from it. The
library cites two of the development's definitions as statements, not as
theorems, and one theorem as a Lean proof that the development contains,
read as text and not built here.

## Source and version

**Authorship.** The README names no author of the formalization as a whole;
its Acknowledgments credit individual contributions. It calls the
repository "A Lean 4 formalization of Alessandro Maria Masullo's *The Music
of the Primes* (940 pp.), built in the open by people and their coding
agents", says that about ninety people have had pull requests merged, and
says that "The pull requests and issues show who stated, proved and reported
what." Of Masullo it says that he "wrote the manuscript and asked readers to
check and formalize it." The `LICENSE` file carries no copyright notice
beyond the license's unfilled template line. The
repository is hosted under the GitHub account `mccorvie`, after which this
card's folder is named.

**The manuscript.** The README describes the manuscript as an unrefereed
draft that claims the generalized Riemann hypothesis for the Hecke
$L$-functions of every number field, and says that its author calls it
unfinished. The manuscript is held in the repository's `paper/` folder; it
was not read for this card.

**The commit and its pins.** Every citation on this card and its result
pages names a file and a declaration at commit
`72a10ffc48c00276d45acb98b24a10816b253c54`; the repository changes, and later
commits may differ. At that commit `lean-toolchain` pins Lean `v4.36.0`, the
lake manifest pins Mathlib at the tag `v4.36.0`, and the README says
"Pinned to Lean `v4.36.0` / Mathlib `v4.36.0`." Mathlib definitions named on
the result pages were read at the revision the manifest pins.

**Terms.** The README, section "License", says: "The Lean code and
everything else written for this project is released under the Apache
License 2.0, the license of Mathlib. The manuscript in `paper/` belongs to
its author and is not covered by it. Code vendored under
`RiemannMasullo/External/` keeps its own license and notices." The root
`LICENSE` file is the text of the Apache License 2.0, and `lakefile.toml`
declares `license = "Apache-2.0"`. The term recorded is `Apache-2.0`, for the
code written for the project. The docstring of `Statements.lean` says that
its first four definitions are "copied verbatim" from the Comparator setup
for Alpoge's formalization, naming the repository `Deicyde/riemann-hypothesis`
and its file `src/Statements.lean`; the README's license does not establish
terms for them, and this library does not quote them. The result pages quote,
with attribution, the two definitions of `Statements.lean` that the
docstring does not say were copied, and the statements of two theorems of a
module outside `RiemannMasullo/External/` that the repository's attribution
file for adapted material, `RiemannMasullo/External/ATTRIBUTION.md`, does not
list.

No file of this source is held. The Apache License 2.0 that the README and
the `LICENSE` file state is open, but no file is held, and the card cites the
commit it names above.

## Standing

**The main claim is not used.** The README, section "Status", says that the
paper's main claim and the theorems for Dedekind zeta functions, Dirichlet
$L$-functions and the Riemann zeta function derived from it "use exactly one
statement that has no proof: the cancellation of the zeros outside the
strip in Theorem 12.5.1.1." Its table of the route names that statement
`traceFormula_exteriorZeros`, in `RiemannMasullo/Ch12_TraceGeometric/Sec5.lean`,
where its proof at the commit read is `sorry` (read at that declaration
only). Of that statement the README says: "It is proved in Lean that this
cancellation, for every width, is equivalent to the main claim, so nothing
weaker can supply it." `Main.lean` states seven target theorems, among them
`dedekindZeta_zeros_re` and `heckeLFunction_zeros_re`, each obtained in one
line from the development's library, and the README says that Comparator
rejects them with "Illegal axiom detected: 'sorryAx'". The README also says
that Chapter 13 of the manuscript, which should deduce the hypothesis from
the trace formula, "does not yet state its main theorem", and that concerns
about gaps in the proof of the main theorem were raised outside the project.
No page of this library may take any of these targets as proved.

**Two definitions, stated.** `DedekindZetaZerosOnLine` and
`HeckeLZerosOnLine` are definitions of propositions in `Statements.lean`, a
file that imports only Mathlib. They are statements, not theorems, and the
library cites them only as reference Lean forms of hypotheses that results
elsewhere in the library assume. The restriction of
`DedekindZetaZerosOnLine` to number fields abelian over $\mathbb Q$ follows
from the Riemann hypothesis for Dirichlet $L$-functions, a theorem of
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
through the classical factorization of their zeta functions into Dirichlet
$L$-functions; for a Hecke $L$-function, that theorem places all its zeros
with $0<\operatorname{Re}s<1$ on $\operatorname{Re}s=1/2$ only where it is,
up to finitely many Euler factors and a shift of $s$ by a real multiple of
$i$, a product of Dirichlet $L$-functions. Beyond those cases both
definitions remain hypotheses.

**One theorem with a Lean proof in the development, not built here.** For
`RiemannMasullo.tendsto_split_primeIdealZetaSum_div` and its companion
`RiemannMasullo.infinite_rational_primes_splitting_completely`, the
development contains a proof. Its import closure inside the repository, three
modules, was read as text and scanned for the escape hatches listed on the
result page; nothing was built here, no kernel check or axiom report was
made, and the closure does not reach the unproved statement above. The
library cites the theorem as an outside Lean proof read statically; it
confers no tier and supports no claim.

**Read status: claims checked.** The two definitions were read against
Mathlib's definitions of `NumberField.dedekindZeta`,
`NumberField.HeckeCharacter`, `NumberField.HeckeCharacter.LSeries` and
`meromorphicOrderAt`, and the two theorems against
`NumberField.Set.primeIdealZetaSum` and
`NumberField.Set.HasDirichletDensity`, at the Mathlib revision the manifest
pins. The plain readings on the result pages are this library's own. The
three modules of the theorem's closure were read in full as text, but no
step of their proof was checked here. The README was read in full, with the
`LICENSE` file, `lean-toolchain`, the lake manifest, `lakefile.toml`,
`Statements.lean`, `Challenge.lean`, `Main.lean` and the attribution file
named above.

## The cited declarations

- [[primes/mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|DedekindZetaZerosOnLine]]
  (stated): for every number field $K$, every zero with
  $0<\operatorname{Re}s<1$ of a meromorphic continuation of $\zeta_K$ has
  real part $1/2$.
- [[primes/mccorvie_2026_lean_formalization_masullo_music_primes/hecke_l_zeros_on_line|HeckeLZerosOnLine]]
  (stated): the same for the $L$-series of every unitary Hecke character of
  every number field.
- [[primes/mccorvie_2026_lean_formalization_masullo_music_primes/tendsto_split_prime_ideal_zeta_sum_div|tendsto_split_primeIdealZetaSum_div]]
  (the development contains a Lean proof; not built here): for every number
  field
  $F$ with normal closure $L$ over $\mathbb Q$, the rational primes that split
  completely in $F$ have Dirichlet density $1/[L:\mathbb Q]$, and by its
  companion there are infinitely many.

## Bears on

Each row says what the cited declaration gives the page it names. The
development is unrefereed and was not built here, and its main claim rests on
a statement it leaves unproved. The two definitions are cited as reference
Lean forms of hypotheses, statements and not proved results, and the theorem
as a Lean proof that the development contains, read as text and not built
here. Where a row says which hypothesis a page needs or what a statement
gives it, that is this library's reading, not independently reviewed; the
result pages give the reasons. No claim's tier and no problem's standing
rests on this card.

- [[../wiki/problems/factorials_binomials/E0478/_index|Problem 478]]:
  [[factorials_binomials/klurman_2017_distribution_factorials_modulo/theorem_3_2|Klurman and Munsch's Theorem 3.2]]
  and
  [[factorials_binomials/klurman_2017_distribution_factorials_modulo/corollary_3_3|Corollary 3.3]],
  which the paper says it directly implies, assume GRH, which the proof uses
  for the error term of the prime ideal theorem in the fields $K_n$ generated
  by a root of $f_n(t)=t(t+1)\cdots(t+n-1)-1$, and the restriction of
  `DedekindZetaZerosOnLine` to the $K_n$ gives that error term. The paper's
  bound (2), a third conditional result, uses the GRH error term in
  Chebotarev's theorem in the splitting fields of the $f_n$, which the
  restriction to those fields gives. Neither family is abelian over
  $\mathbb Q$ in general, so all three results stay conditional, and their
  bounds are far below the roughly $p/e$ missed classes the problem's
  asymptotic predicts.
- [[../wiki/problems/diophantine_problems/E0940/_index|Problem 940]]:
  [[diophantine_problems/wang_2021_sums_cubes_ratios_conjectures/theorem_1_3|Wang's Theorem 1.3]]
  assumes his Conjecture 1.2 for each $L$-function of his list (1.7),
  automorphy and, in clause (2), no zeros in $\operatorname{Re}s>1/2$,
  together with his Conjectures 1.4 and 1.5. For $\zeta(s)$, clause (2) is
  the Riemann hypothesis, a theorem here; for $L(s,V)$, which for the
  diagonal $F$ of the theorem is, up to finitely many Euler factors, a
  product of $L$-functions of unitary Hecke characters of
  $\mathbb Q(\zeta_3)$, among them one of infinite order,
  `HeckeLZerosOnLine` with the classical nonvanishing on
  $\operatorname{Re}s\ge1$ gives it. Nothing on this card reaches
  $L(s,V_{\mathbf c})$, its tensor, symmetric and exterior squares,
  automorphy or Conjectures 1.4 and 1.5, so the theorem stays conditional.
  On
  [[../wiki/research/erdos_940/cubic_split_prime_counts|the research page on split prime factors of typical cubic outputs]],
  `tendsto_split_primeIdealZetaSum_div` gives the completely split primes of
  the splitting field of $T^3-2$ Dirichlet density $1/6$: less than the
  page's $\frac16\log\log Z+O(1)$ for their sum of $1/p$, which needs
  Chebotarev's theorem with an error term, but enough for its conclusion
  (1).
- [[../wiki/problems/integer_sequences/E0980/_index|Problem 980]]: the page
  records, as background,
  [[number_theory/openai_2026_deterministic_polynomial_factorization_over_prime_fields/proposition_11_3|Proposition 11.3 of the release manuscript on polynomial factorization]],
  conditional on that manuscript's Theorem 11.1, a zero-free strip cited
  from its companion manuscript: no zero in $\operatorname{Re}s>1-10^{-6}$
  for any finite-order Hecke $L$-function of a cyclotomic field containing
  the twelfth roots of unity. `HeckeLZerosOnLine`, with the classical
  nonvanishing on $\operatorname{Re}s\ge1$, gives that strip and is a
  stronger hypothesis; the Riemann hypothesis for Dirichlet $L$-functions
  gives it only for the characters whose $L$-functions are products of
  Dirichlet $L$-functions. The problem is solved by Elliott's accepted full
  claim, and the proposition concerns individual primes, so nothing about the
  problem changes.
