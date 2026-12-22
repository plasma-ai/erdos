---
name: problems/ramsey_theory/E1183/claims/2026_09_30_bhattacharjee_mandal_bhattacharya
title: Bhattacharjee, Mandal and Bhattacharya prove both Erdős–Ulam conjectures on F(n)
desc: |
  Bhattacharjee, Mandal and Bhattacharya prove superpolynomial and
  subexponential growth of $F_k(n)$ for every fixed $k\ge2$. Plasma AI
  accepted the written proofs in arXiv:2610.02833v1. The upper bound uses
  the finite Sauer–Shelah theorem.
authors:
- Deep Bhattacharjee
- Priyabrata Mandal
- Ushashi Bhattacharya
status: accepted
claim: proved
scope: partial
settles: [superpolynomial, subexponential]
evidence:
- reviewed
published: 2026-09-30
submitted: 2026-10-05
links:
- url: https://doi.org/10.5281/zenodo.23050879
  kind: preprint
  date: 2026-09-30
- url: https://arxiv.org/abs/2610.02833v1
  kind: preprint
  date: 2026-10-02
- url: https://github.com/creelie/Erdos-1183/tree/582c64e2714d3da520c1cd21340e1e27122a72f3
  kind: formalization
  date: 2026-10-06
- url: https://www.erdosproblems.com/forum/thread/1183
  kind: discussion
  date: 2026-10-05
- url: https://www.erdosproblems.com/forum/thread/1183/proof-claims#proof-claim-391
  kind: discussion
  date: 2026-10-05
- url: https://doi.org/10.5281/zenodo.23374973
  kind: preprint
  date: 2026-10-14
- url: https://www.erdosproblems.com/1183
  kind: discussion
created: 2026-10-07T05:19:29Z
updated: 2026-12-22T00:40:59Z
---

***

**Claim.** In the notation of
[[problems/ramsey_theory/E1183/_index|Problem 1183]], the two conjectures
Erdős printed in 1978 hold: $F(n)\ge n^{\omega(n)}$ for some
$\omega(n)\to\infty$, and $F(n)<(1+\varepsilon(n))^n$ for some
$\varepsilon(n)\to0$. Theorems 1.1 and 1.2 and Corollary 1.3 of
[[../library/ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/_index|arXiv:2610.02833v1]]
give the following bounds. For integers $k\ge2$, $t\ge1$ and $n\ge1$, the
corresponding guarantee $F_k(n)$ for $k$ colors satisfies
$n^{t+1}\le k^{2^t+1}t^t(4M^2)^{t+1}F_k(n)$, where $M=t^2k^{2^t}$.
In particular $F(n)=F_2(n)\ge n^t$ once $n\ge2^{(t+2)^2 2^t}$.
For every integer $d\ge1$ with $2^d>nd+2$,
$F(n)\le\sum_{j<d}\binom nj$. For $n\ge2$ these estimates give

$$
n^{\ell-2\log_2(\ell+2)-1}\le F(n)
\le(\log_2n+\log_2\log_2n+3)\,n^{\log_2n+\log_2\log_2n+2},
\qquad \ell=\log_2\log_2n.
$$

**Submission note.** Posted to erdosproblems.com as a proof claim by Deep
Bhattacharjee, Priyabrata Mandal, Ushashi Bhattacharya (account creelie) on 5
October 2026, giving "Claude Code" as the AI used:

> We prove both Erdős-Ulam conjectures on monochromatic union-closed families.
> Every two-colouring of the subsets of a finite set contains a monochromatic
> union-closed family whose size grows faster than any fixed power of the size
> of the set, while suitable colourings admit no monochromatic union-closed
> family of exponential size. Both results hold for any number of colours and
> are verified in Lean.

**Covers.** Both "in particular" questions have the answer yes, for two
colors and for each fixed $k\ge2$. The growth conclusion assumes $k$ fixed
as $n$ tends to infinity. The exact orders of $F(n)$ and $f(n)$ remain open.

**Depends on.** The upper bound uses the finite Sauer–Shelah theorem,
[Lemma 5.1(c)](../evidence/assets/union_closed/subject/upper_proof.tex.txt)
of the preprint. A family on $[n]$ shattering no $d$-set has at most
$\sum_{j<d}\binom nj$ members. The authors apply it at dimension at most
$d-1$ after excluding a monochromatic system of $2^d-1$ distinct unions.
The lower bound has no such premise.

**Other reported results.** The authors' README reports, for the lattice
function,

$$
\left\lceil\frac{n+1+\lfloor(n+1)/12\rfloor}2\right\rceil\le f(n)\le\min\bigl(n^2+n+1,\,(2+o(1))n\log_2n\bigr),
$$

with $f(n)>\lceil(n+1)/2\rceil$ for odd $n\ge11$ and for all $n\ge23$.
It also reports a formalization of Howorka's theorem for colorings constant
on each size class. It puts $\log F(n)/\log n$ between
$(1-o(1))\log_2\log_2n$ and $(1+o(1))\log_2n$ and $f(n)$ between $13n/24$
and $(2+o(1))n\log_2n$.
The authors claim $f(n)\ge11n/20$ in
[[../library/ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/theorem_7_6|Theorem 7.6 of Zenodo v5]].
Its finite calculation is outside the reported Lean proof.

**Formalization.** The README quotes, as the statements of the two conjectures in
`Main.lean` of the Lean development (Lean 4.34.1 with Mathlib, eighteen
modules),

```lean
def FirstConjecture : Prop :=
  ∃ ω : ℕ → ℝ, Tendsto ω atTop atTop ∧ ∀ n : ℕ, (n : ℝ) ^ ω n ≤ bigF n

def SecondConjecture : Prop :=
  ∃ ε : ℕ → ℝ, Tendsto ε atTop (𝓝 0) ∧ ∀ n : ℕ, 1 ≤ n → (bigF n : ℝ) < (1 + ε n) ^ n
```

and names `erdos_1183 : FirstConjecture ∧ SecondConjecture` as the theorem
proving both; it describes these as stated in the form of the problem page,
a correspondence that is unchecked. The quotation above is the README's. The
deposit is under CC BY 4.0: the repository's citation file `CITATION.cff`
gives `license: CC-BY-4.0` and its Zenodo record `.zenodo.json` gives
`"license": "cc-by-4.0"`; the README's own License section says "Paper: CC BY
4.0." The README says that every statement it
lists is proved without `sorry` and that `Check.lean` prints the axioms of
51 theorems, each using only `propext`, `Classical.choice` and
`Quot.sound`; the Zenodo deposit v2.1.0 says that every theorem,
proposition and corollary of the paper, and every lemma except Lemmas 7.3
and 7.4, is checked in Lean, a kernel-evaluated finite check standing in
for those two lemmas in the proof of Lemma 7.1.

**Dating.** The 30 September posting gives the date for the two union
bounds. The $11n/20$ bound appears in Zenodo v5 of 14 October 2026.

**Acceptance.** On 22 December 2026 Plasma AI accepted the written proof of
both growth assertions for each fixed $k\ge2$. An independent reviewer and a
distinct grader, each using model gpt-6-astra in a fresh context, examined
the [arXiv v1 extracts](../evidence/assets/union_closed/subject/manifest.json)
on 15 October 2026. The
[whole-proof examination](../evidence/verify/union_closed/report.md) returned
**refutation-failed** and the [grade](../evidence/verify/union_closed/grade.md)
was **PASS** for all eight conclusions of Theorems 1.1 and 1.2 and
Corollary 1.3, including small cases, strict inequalities and the
fixed-color quantifiers. The complete
[verification record](../evidence/verify/union_closed/_index.md) retains the
examined source text and independent derivations.

The lower bounds have no unread external theorem premise. The upper bounds
and all their consequences rely on the finite Sauer–Shelah theorem stated
above. The review checked the supplied statement and its application. Neither
reviewer nor grader read the original proofs by Sauer and Shelah. The $f$
results, other source versions, original-PDF fidelity and all Lean claims
are outside this examination. Nothing was built or kernel-checked here.

The first posting is the Zenodo deposit's v1.0.0 of 30 September 2026; the
examined mathematical text is arXiv:2610.02833v1, not the initial Zenodo
23050880. Related Zenodo 23067141 and the repository's later formalization
claims remain separately identified. The paper's CC BY 4.0 license is recorded
in the retained source attribution. Source theorem and proof credit remains
with Bhattacharjee, Mandal and Bhattacharya; the source's coding-assistance
provenance is not proof evidence. Plasma AI receives the extraction and
independent-derivation credit.

The earlier partial claim
[[problems/ramsey_theory/E1183/claims/2026_03_18_chojecki|Chojecki 2026]]
covers the subexponential half by a similar random-coloring argument; this
examination does not rest on it and does not review that separate manuscript.
No external acceptance or verification of the authors' formalization is
inferred from the graded mathematical record.
